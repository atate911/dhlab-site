#!/usr/bin/env bash
# Data Haven Labs: install or update www.dhlab.us on a Linux server, from zero to a live homepage.
#
# Safe on a shared server: it adds one site to the web server already running (nginx, Apache or Caddy),
# tests every configuration change before reloading, and takes its own change back out if the test fails.
# It never edits another site. Running it again updates the site; earlier releases are kept for rollback.
#
# Usage (as root):
#   sudo bash install-dhlab.sh --email you@example.com      install or update from GitHub, with HTTPS
#   sudo bash install-dhlab.sh --noindex --auth friends    private preview: no indexing, password prompt
#   sudo bash install-dhlab.sh --source ./dhlab-site       deploy from a copy already on the server
#   sudo bash install-dhlab.sh --rollback                  switch back to the previous release
#
# Steps
#   1. installs git, rsync, curl and openssl (and nginx if no web server is present)
#   2. fetches the private repository with a read-only deploy key (it shows you the key to add on GitHub)
#   3. copies the built site (site/) into /var/www/dhlab/releases/<id> and points /var/www/dhlab/current at it
#   4. adds a virtual host for www.dhlab.us, plus a redirect from dhlab.us, to the existing web server
#   5. gets a Let's Encrypt certificate (certbot for nginx and Apache; Caddy does it itself)
#   6. opens ports 80 and 443 if ufw or firewalld is active, then checks that the homepage answers
set -Eeuo pipefail
ORIG_ARGS=("$@")

# ------------------------------------------------------------------------------------------- settings
DOMAIN="${DOMAIN:-www.dhlab.us}"
APEX="${APEX:-dhlab.us}"                       # redirected to DOMAIN; empty to skip
REPO="${REPO:-git@github.com:atate911/dhlab-site.git}"
BRANCH="${BRANCH:-main}"
APP_DIR="${APP_DIR:-/opt/dhlab-site}"          # git checkout (not served)
WEB_ROOT="${WEB_ROOT:-/var/www/dhlab}"         # releases/<id> and current -> releases/<id>
ACME_ROOT="${ACME_ROOT:-/var/www/dhlab-acme}"  # Let's Encrypt HTTP-01 challenge files
LE_LIVE="${LE_LIVE:-/etc/letsencrypt/live}"
DEPLOY_KEY="${DEPLOY_KEY:-/root/.ssh/dhlab_deploy_ed25519}"
KEEP_RELEASES="${KEEP_RELEASES:-5}"
EMAIL="${EMAIL:-}"
SERVER="${SERVER:-auto}"                       # auto | nginx | apache | caddy
SOURCE=""; TLS=1; NOINDEX=0; AUTH_USER=""; ROLLBACK=0; pw=""

usage() { sed -n '2,20p' "$0" | sed 's/^# \{0,1\}//'; cat <<'EOF'
Options
  --email ADDRESS      Let's Encrypt account e-mail for expiry notices (recommended)
  --domain NAME        site hostname (default www.dhlab.us)
  --apex NAME          bare domain redirected to --domain (default dhlab.us; --apex "" to skip)
  --branch NAME        git branch or tag to deploy (default main)
  --repo URL           repository (default git@github.com:atate911/dhlab-site.git)
  --source DIR         deploy from a local copy of the project instead of git (must contain site/)
  --server KIND        use nginx, apache or caddy instead of detecting the running one
  --no-tls             HTTP only (testing, or before DNS points at this server)
  --noindex            ask search engines not to index (X-Robots-Tag header and robots.txt)
  --auth USER          require a username and password (password from AUTH_PASSWORD, or prompted)
  --rollback           point the site at the previous release and stop
EOF
}

while [ $# -gt 0 ]; do
  case "$1" in
    --email) EMAIL="$2"; shift ;;
    --domain) DOMAIN="$2"; shift ;;
    --apex) APEX="$2"; shift ;;
    --branch) BRANCH="$2"; shift ;;
    --repo) REPO="$2"; shift ;;
    --source) SOURCE="$2"; shift ;;
    --server) SERVER="$2"; shift ;;
    --no-tls) TLS=0 ;;
    --noindex) NOINDEX=1 ;;
    --auth) AUTH_USER="$2"; shift ;;
    --rollback) ROLLBACK=1 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1 (try --help)" >&2; exit 2 ;;
  esac
  shift
done

# ------------------------------------------------------------------------------------------- helpers
c() { [ -t 1 ] && printf '\033[%sm' "$1" || true; }
step() { echo; echo "$(c '1;36')==> $*$(c 0)"; }
info() { echo "    $*"; }
warn() { echo "$(c '1;33')    ! $*$(c 0)" >&2; }
die()  { echo "$(c '1;31')ERROR: $*$(c 0)" >&2; exit 1; }
trap 'die "stopped at line $LINENO: $BASH_COMMAND"' ERR
have() { command -v "$1" >/dev/null 2>&1; }
systemd_up() { have systemctl && [ -d /run/systemd/system ]; }
svc_active() { systemd_up && systemctl is-active --quiet "$1" 2>/dev/null; }
reload_svc() {  # reload the unit if it runs, start it if not; without systemd run the fallback command
  local unit="$1"; shift
  if systemd_up; then
    if systemctl is-active --quiet "$unit"; then systemctl reload "$unit"; else systemctl enable --now "$unit" >/dev/null 2>&1; fi
  else "$@"; fi
}

[ "$(id -u)" -eq 0 ] || die "run as root: sudo bash $0"
hostname_ok() { [[ "$1" =~ ^[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?(\.[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?)+$ ]]; }
hostname_ok "$DOMAIN" || die "--domain '$DOMAIN' is not a valid host name"
[ -z "$APEX" ] || hostname_ok "$APEX" || die "--apex '$APEX' is not a valid host name"
[ -z "$AUTH_USER" ] || [[ "$AUTH_USER" =~ ^[A-Za-z0-9._-]+$ ]] || die "--auth user name may use letters, digits, . _ - only"
[ -z "$EMAIL" ] || [[ "$EMAIL" =~ ^[^[:space:]@]+@[^[:space:]@]+$ ]] || die "--email '$EMAIL' is not an e-mail address"
case "$SERVER" in auto|nginx|caddy|apache) ;; *) die "--server must be nginx, apache or caddy";; esac

if have apt-get; then PM=apt; elif have dnf; then PM=dnf; elif have yum; then PM=yum; else PM=""; fi
pkg_install() {
  [ $# -gt 0 ] || return 0
  case "$PM" in
    apt) DEBIAN_FRONTEND=noninteractive apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq "$@" >/dev/null ;;
    dnf|yum) "$PM" install -y -q "$@" >/dev/null ;;
    *) die "no supported package manager; install these first: $*" ;;
  esac
}
releases() { ls -1d "$WEB_ROOT"/releases/*/ 2>/dev/null | sed 's#/$##' | sort || true; }  # oldest first (ids start with a timestamp)
switch_to() { ln -sfn "$1" "$WEB_ROOT/current.tmp" && mv -Tf "$WEB_ROOT/current.tmp" "$WEB_ROOT/current"; }

# ------------------------------------------------------------------------------------------- rollback
if [ "$ROLLBACK" -eq 1 ]; then
  step "Rolling back"
  cur="$(readlink -f "$WEB_ROOT/current" 2>/dev/null || true)"
  prev="$(releases | awk -v cur="$cur" '$0==cur {print p; exit} {p=$0}')"
  [ -n "$prev" ] || die "no release older than ${cur:-the current one} in $WEB_ROOT/releases"
  switch_to "$prev"; info "current -> $prev"; exit 0
fi

# ------------------------------------------------------------------------------------------- 1. packages
step "Checking packages"
need=(); for b in git rsync curl openssl; do have "$b" || need+=("$b"); done
[ "$PM" != apt ] || [ -d /etc/ssl/certs ] || need+=(ca-certificates)
pkg_install "${need[@]}"; info "git, rsync, curl and openssl are present"

# ------------------------------------------------------------------------------------------- 2. web server
step "Finding the web server"
listener() { { have ss && ss -ltnpH "( sport = :$1 )" 2>/dev/null | sed -n 's/.*users:(("\([^"]*\)".*/\1/p' | head -1; } || true; }
if [ "$SERVER" = auto ]; then
  p80="$(listener 80)"; p443="$(listener 443)"
  case "$p80 $p443" in
    *nginx*) SERVER=nginx ;;
    *apache*|*httpd*) SERVER=apache ;;
    *caddy*) SERVER=caddy ;;
    " ") if have nginx; then SERVER=nginx; elif have apache2 || have httpd; then SERVER=apache
         elif have caddy; then SERVER=caddy; else SERVER=nginx; fi ;;
    *) die "ports 80/443 belong to '${p80:-$p443}', which this script does not configure (a container proxy?).
       Either route $DOMAIN to a static file server through that proxy, or rerun with --server nginx|apache|caddy.
       A copy of the built site can be made with: --source, or git clone, then serve its site/ folder." ;;
  esac
  info "detected $SERVER${p80:+ (port 80: $p80)}"
else info "using $SERVER (from --server)"; fi
if [ "$SERVER" = nginx ] && ! have nginx; then info "installing nginx"; pkg_install nginx; fi
if [ "$SERVER" = apache ]; then
  if ! have apache2 && ! have httpd; then info "installing Apache"; if [ "$PM" = apt ]; then pkg_install apache2; else pkg_install httpd mod_ssl; fi
  elif [ "$TLS" -eq 1 ] && have rpm && ! rpm -q mod_ssl >/dev/null 2>&1; then pkg_install mod_ssl; fi
fi
if [ "$SERVER" = caddy ] && ! have caddy; then die "Caddy was chosen but is not installed: https://caddyserver.com/docs/install"; fi
WEB_USER=""; for u in www-data nginx apache caddy; do id -u "$u" >/dev/null 2>&1 && { WEB_USER="$u"; break; }; done

# ------------------------------------------------------------------------------------------- 3. code
step "Fetching the site"
if [ -n "$SOURCE" ]; then
  SRC_DIR="$(cd "$SOURCE" && pwd)"; [ -f "$SRC_DIR/site/index.html" ] || die "$SRC_DIR/site/index.html not found"
  REV="local"; info "using the copy in $SRC_DIR"
else
  export GIT_TERMINAL_PROMPT=0
  if [[ "$REPO" == git@* || "$REPO" == ssh://* ]]; then
    mkdir -p /root/.ssh && chmod 700 /root/.ssh
    [ -f "$DEPLOY_KEY" ] || ssh-keygen -q -t ed25519 -N '' -C "dhlab-deploy@$(hostname)" -f "$DEPLOY_KEY"
    export GIT_SSH_COMMAND="ssh -i $DEPLOY_KEY -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
    until git ls-remote --heads "$REPO" >/dev/null 2>&1; do
      echo
      echo "  This server needs read access to the private repository. On GitHub open"
      echo "  atate911/dhlab-site > Settings > Deploy keys > Add deploy key, leave 'Allow write access'"
      echo "  unticked, and paste this key:"
      echo
      echo "    $(cat "$DEPLOY_KEY.pub")"
      echo
      if [ -t 0 ]; then read -r -p "  Press Enter once the key is saved (Ctrl+C to stop)... " _
      else die "repository not reachable yet: add the deploy key above, then run the script again"; fi
    done
  fi
  if [ -d "$APP_DIR/.git" ]; then
    git -C "$APP_DIR" remote set-url origin "$REPO"
    git -C "$APP_DIR" fetch -q --depth 1 origin "$BRANCH"
    git -C "$APP_DIR" reset -q --hard FETCH_HEAD
    git -C "$APP_DIR" clean -qfdx
  else
    rm -rf "$APP_DIR"; git clone -q --depth 1 --branch "$BRANCH" "$REPO" "$APP_DIR"
  fi
  SRC_DIR="$APP_DIR"; REV="$(git -C "$APP_DIR" rev-parse --short HEAD)"
  [ -f "$SRC_DIR/site/index.html" ] || die "the repository has no built site/ folder"
  info "$BRANCH at $REV"
fi

# ------------------------------------------------------------------------------------------- 4. release
step "Publishing a new release"
RID="$(date +%Y%m%d-%H%M%S)-$REV"; REL="$WEB_ROOT/releases/$RID"
mkdir -p "$WEB_ROOT/releases" "$ACME_ROOT/.well-known/acme-challenge"
chmod 755 "$WEB_ROOT" "$WEB_ROOT/releases" "$ACME_ROOT"
rsync -a --delete --exclude '.git' "$SRC_DIR/site/" "$REL/"
if [ "$NOINDEX" -eq 1 ]; then printf 'User-agent: *\nDisallow: /\n' > "$REL/robots.txt"; info "robots.txt: Disallow /"; fi
chown -R root:root "$REL"; find "$REL" -type d -exec chmod 755 {} +; find "$REL" -type f -exec chmod 644 {} +
PREV_CUR="$(readlink -f "$WEB_ROOT/current" 2>/dev/null || true)"; [ -d "$PREV_CUR" ] || PREV_CUR=""
switch_to "$REL"
old="$(releases | head -n -"$KEEP_RELEASES")"; [ -z "$old" ] || echo "$old" | grep -vxF "$REL" | xargs -r rm -rf
if have selinuxenabled && selinuxenabled; then
  restorecon -RF "$WEB_ROOT" "$ACME_ROOT" 2>/dev/null || chcon -R -t httpd_sys_content_t "$WEB_ROOT" "$ACME_ROOT" 2>/dev/null || true
fi
info "$WEB_ROOT/current -> releases/$RID ($(find "$REL" -name '*.html' | wc -l) pages)"

# ------------------------------------------------------------------------------------------- 5. web server config
# The site loads only its own files. Inline style attributes set photo focal points, hence 'unsafe-inline' for styles.
CSP="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'self'"
HTPASS="/etc/dhlab/htpasswd"
if [ -n "$AUTH_USER" ]; then
  step "Setting the preview password"
  pw="${AUTH_PASSWORD:-}"
  if [ -z "$pw" ] && [ -t 0 ]; then read -r -s -p "    Password for $AUTH_USER: " pw; echo; fi
  [ -n "$pw" ] || die "no password given (set AUTH_PASSWORD or run the script in a terminal)"
  mkdir -p /etc/dhlab
  printf '%s:%s\n' "$AUTH_USER" "$(openssl passwd -apr1 -stdin <<<"$pw")" > "$HTPASS"
  if [ -n "$WEB_USER" ]; then chown root:"$WEB_USER" "$HTPASS"; chmod 640 "$HTPASS"; else chmod 644 "$HTPASS"; fi
  info "user $AUTH_USER saved in $HTPASS"
fi

NAMES="$DOMAIN${APEX:+ $APEX}"
CERT="$LE_LIVE/$DOMAIN/fullchain.pem"; KEY="$LE_LIVE/$DOMAIN/privkey.pem"
cert_ready() { [ -s "$CERT" ] && [ -s "$KEY" ]; }
cert_covers() { cert_ready && openssl x509 -in "$CERT" -noout -text 2>/dev/null | grep -Eq "DNS:$1(,|\$)"; }
IPV6=0; [ -f /proc/net/if_inet6 ] && IPV6=1
listen() { echo -n "listen $1;"; [ "$IPV6" -eq 0 ] || echo -n " listen [::]:$1;"; }  # $1 = "80" or "443 ssl"

nginx_conf() {  # $1 = 1 for HTTPS
  local robots="" auth="" h2="" h2listen="" apex_tls=0
  [ "$NOINDEX" -eq 1 ] && robots='add_header X-Robots-Tag "noindex, nofollow" always;'
  [ -n "$AUTH_USER" ] && auth="auth_basic \"Data Haven Labs preview\"; auth_basic_user_file $HTPASS;"
  # http2: a directive from nginx 1.25.1, a listen flag before that
  local ver; ver="$(nginx -v 2>&1 | sed -n 's#.*nginx/\([0-9.]*\).*#\1#p')"
  if [ "$(printf '%s\n' 1.25.1 "${ver:-0}" | sort -V | head -1)" = 1.25.1 ]; then h2="http2 on;"; else h2listen=" http2"; fi
  [ -n "$APEX" ] && cert_covers "$APEX" && apex_tls=1
  local headers
  headers="
    add_header X-Content-Type-Options nosniff always;
    add_header X-Frame-Options DENY always;
    add_header Referrer-Policy strict-origin-when-cross-origin always;
    add_header Permissions-Policy \"camera=(), microphone=(), geolocation=()\" always;
    add_header Content-Security-Policy \"$CSP\" always;
    $( [ "$1" != 1 ] || echo 'add_header Strict-Transport-Security "max-age=31536000" always;')
    $robots"
  local site
  site="
    root $WEB_ROOT/current;
    index index.html;
    charset utf-8;
    $auth
    $headers
    gzip on;
    gzip_types text/css application/javascript image/svg+xml application/xml text/plain;
    location / { try_files \$uri \$uri/ =404; }
    location /assets/ {
        expires 7d;
        $headers
        try_files \$uri =404;
    }
    location ^~ /.well-known/acme-challenge/ { root $ACME_ROOT; default_type text/plain; auth_basic off; }
    error_page 404 /404.html;
    location = /404.html { internal; auth_basic off; }"
  local acme="location ^~ /.well-known/acme-challenge/ { root $ACME_ROOT; default_type text/plain; }"
  echo "# Data Haven Labs ($DOMAIN). Written by install-dhlab.sh: edits here are replaced on the next run."
  if [ "$1" = 1 ]; then
    cat <<EOF
server {
    $(listen 80)
    server_name $NAMES;
    $acme
    location / { return 301 https://$DOMAIN\$request_uri; }
}
server {
    $(listen "443 ssl$h2listen")
    $h2
    server_name $DOMAIN;
    ssl_certificate $CERT;
    ssl_certificate_key $KEY;
$site
}
EOF
    [ "$apex_tls" = 1 ] && cat <<EOF
server {
    $(listen "443 ssl$h2listen")
    server_name $APEX;
    ssl_certificate $CERT;
    ssl_certificate_key $KEY;
    return 301 https://$DOMAIN\$request_uri;
}
EOF
  else
    cat <<EOF
server {
    $(listen 80)
    server_name $DOMAIN;
$site
}
EOF
    [ -n "$APEX" ] && cat <<EOF
server {
    $(listen 80)
    server_name $APEX;
    $acme
    location / { return 301 http://$DOMAIN\$request_uri; }
}
EOF
  fi
  return 0
}

apache_conf() {  # $1 = 1 for HTTPS
  local robots="" access="Require all granted" apex_tls=0
  [ "$NOINDEX" -eq 1 ] && robots='Header always set X-Robots-Tag "noindex, nofollow"'
  [ -n "$AUTH_USER" ] && access="AuthType Basic
        AuthName \"Data Haven Labs preview\"
        AuthUserFile $HTPASS
        Require valid-user"
  [ -n "$APEX" ] && cert_covers "$APEX" && apex_tls=1
  local acme="Alias /.well-known/acme-challenge/ $ACME_ROOT/.well-known/acme-challenge/
    <Directory $ACME_ROOT>
        Require all granted
    </Directory>"
  local site
  site="
    DocumentRoot $WEB_ROOT/current
    <Directory $WEB_ROOT>
        Options -Indexes +FollowSymLinks
        AllowOverride None
        $access
    </Directory>
    $acme
    ErrorDocument 404 /404.html
    Header always set X-Content-Type-Options nosniff
    Header always set X-Frame-Options DENY
    Header always set Referrer-Policy strict-origin-when-cross-origin
    Header always set Permissions-Policy \"camera=(), microphone=(), geolocation=()\"
    Header always set Content-Security-Policy \"$CSP\"
    $( [ "$1" != 1 ] || echo 'Header always set Strict-Transport-Security "max-age=31536000"')
    $robots
    <LocationMatch \"^/assets/\">
        Header set Cache-Control \"public, max-age=604800\"
    </LocationMatch>"
  echo "# Data Haven Labs ($DOMAIN). Written by install-dhlab.sh: edits here are replaced on the next run."
  if [ "$1" = 1 ]; then
    cat <<EOF
<VirtualHost *:80>
    ServerName $DOMAIN
    ${APEX:+ServerAlias $APEX}
    $acme
    RewriteEngine On
    RewriteCond %{REQUEST_URI} !^/\.well-known/acme-challenge/
    RewriteRule ^ https://$DOMAIN%{REQUEST_URI} [R=301,L]
</VirtualHost>
<VirtualHost *:443>
    ServerName $DOMAIN
    SSLEngine on
    SSLCertificateFile $CERT
    SSLCertificateKeyFile $KEY
$site
</VirtualHost>
EOF
    [ "$apex_tls" = 1 ] && cat <<EOF
<VirtualHost *:443>
    ServerName $APEX
    SSLEngine on
    SSLCertificateFile $CERT
    SSLCertificateKeyFile $KEY
    Redirect permanent / https://$DOMAIN/
</VirtualHost>
EOF
  else
    cat <<EOF
<VirtualHost *:80>
    ServerName $DOMAIN
$site
</VirtualHost>
EOF
    [ -n "$APEX" ] && cat <<EOF
<VirtualHost *:80>
    ServerName $APEX
    $acme
    RewriteEngine On
    RewriteCond %{REQUEST_URI} !^/\.well-known/acme-challenge/
    RewriteRule ^ http://$DOMAIN%{REQUEST_URI} [R=301,L]
</VirtualHost>
EOF
  fi
  return 0
}

caddy_conf() {
  local scheme="" robots="" auth=""
  [ "$TLS" -eq 0 ] && scheme="http://"
  [ "$NOINDEX" -eq 1 ] && robots='X-Robots-Tag "noindex, nofollow"'
  [ -n "$AUTH_USER" ] && auth="basicauth {
        $AUTH_USER $(caddy hash-password --plaintext "$pw")
    }"
  cat <<EOF
# Data Haven Labs ($DOMAIN). Written by install-dhlab.sh: edits here are replaced on the next run.
$scheme$DOMAIN {
    root * $WEB_ROOT/current
    encode zstd gzip
    $auth
    header {
        X-Content-Type-Options nosniff
        X-Frame-Options DENY
        Referrer-Policy strict-origin-when-cross-origin
        Permissions-Policy "camera=(), microphone=(), geolocation=()"
        Content-Security-Policy "$CSP"
        $robots
    }
    @assets path /assets/*
    header @assets Cache-Control "public, max-age=604800"
    file_server
    handle_errors {
        @missing expression {err.status_code} == 404
        handle @missing {
            rewrite * /404.html
            file_server
        }
    }
}
EOF
  [ -n "$APEX" ] && printf '%s%s {\n    redir %s%s{uri} permanent\n}\n' "$scheme" "$APEX" "${scheme:-https://}" "$DOMAIN"
  return 0
}

# install_conf PATH CONTENT CHECK [LINK] [UNDO]: write the file (and optional enabling symlink), run CHECK, and if it
# fails put back exactly what was there before, so the other sites keep working, then stop.
install_conf() {
  local path="$1" content="$2" check="$3" link="${4:-}" undo="${5:-}" bak="" had_link=0 out
  [ -f "$path" ] && { bak="$(mktemp)"; cp -p "$path" "$bak"; }
  [ -n "$link" ] && [ -L "$link" ] && had_link=1
  printf '%s\n' "$content" > "$path"; chmod 644 "$path"
  [ -n "$link" ] && ln -sfn "$path" "$link"
  if ! out="$(bash -c "$check" 2>&1)"; then
    if [ -n "$bak" ]; then cp -p "$bak" "$path"; rm -f "$bak"; else rm -f "$path"; fi
    [ -n "$link" ] && [ "$had_link" -eq 0 ] && rm -f "$link"
    [ -z "$undo" ] || bash -c "$undo"
    [ -z "$PREV_CUR" ] || [ "$PREV_CUR" = "$REL" ] || switch_to "$PREV_CUR"
    echo "$out" | tail -n 20 >&2
    die "the web server rejected the new configuration. The previous configuration${PREV_CUR:+ and release} are back in place; other sites were not touched."
  fi
  [ -z "$bak" ] || rm -f "$bak"
  return 0
}

obtain_cert() {  # certbot in webroot mode: it never edits web server files
  local names=("$DOMAIN"); [ -n "$APEX" ] && names+=("$APEX")
  local missing=0 n; for n in "${names[@]}"; do cert_covers "$n" || missing=1; done
  [ "$missing" -eq 0 ] && { info "certificate already covers ${names[*]}"; return 0; }
  have certbot || { info "installing certbot"; pkg_install certbot || { warn "certbot could not be installed"; return 1; }; }
  local acct=(--register-unsafely-without-email); [ -n "$EMAIL" ] && acct=(--email "$EMAIL")
  local args=(certonly --webroot -w "$ACME_ROOT" --cert-name "$DOMAIN" "${acct[@]}" --agree-tos --non-interactive --expand --keep-until-expiring)
  info "requesting a certificate for ${names[*]}"
  local d=(); for n in "${names[@]}"; do d+=(-d "$n"); done
  certbot "${args[@]}" "${d[@]}" 2>&1 | tail -n 4 | sed 's/^/      /' || true
  if ! cert_covers "$DOMAIN" && [ -n "$APEX" ]; then
    warn "could not include $APEX (is its DNS pointed here?); trying $DOMAIN alone"
    certbot "${args[@]}" -d "$DOMAIN" 2>&1 | tail -n 4 | sed 's/^/      /' || true
  fi
  cert_covers "$DOMAIN" || return 1
  [ -z "$APEX" ] || cert_covers "$APEX" || warn "https://$APEX is not covered yet; http://$APEX still redirects. Run the script again once $APEX points here."
  mkdir -p /etc/letsencrypt/renewal-hooks/deploy
  local hook=/etc/letsencrypt/renewal-hooks/deploy/dhlab-reload.sh
  printf '#!/bin/sh\n# reload the web server after certbot renews the www.dhlab.us certificate\n%s\n' "$RELOAD_CMD" > "$hook"; chmod 755 "$hook"
  # renewal timer: Debian/Ubuntu packages enable certbot.timer; EPEL ships certbot-renew.timer disabled
  if systemd_up && systemctl list-unit-files certbot-renew.timer >/dev/null 2>&1; then systemctl enable --now certbot-renew.timer >/dev/null 2>&1 || true; fi
  return 0
}

step "Configuring $SERVER for $NAMES"
case "$SERVER" in
  nginx)
    if [ -d /etc/nginx/sites-available ]; then CONF=/etc/nginx/sites-available/dhlab.conf; LINK=/etc/nginx/sites-enabled/dhlab.conf
    else CONF=/etc/nginx/conf.d/dhlab.conf; LINK=""; fi
    RELOAD_CMD="systemctl reload nginx 2>/dev/null || nginx -s reload"
    apply() { local conf; conf="$(nginx_conf "$1")"; install_conf "$CONF" "$conf" "nginx -t" "$LINK"; reload_svc nginx sh -c 'nginx -s reload 2>/dev/null || nginx'; } ;;
  apache)
    if [ -d /etc/apache2/sites-available ]; then
      CONF=/etc/apache2/sites-available/dhlab.conf; LINK=/etc/apache2/sites-enabled/dhlab.conf; UNIT=apache2; CTL=apache2ctl
    else CONF=/etc/httpd/conf.d/dhlab.conf; LINK=""; UNIT=httpd; CTL=apachectl; fi
    RELOAD_CMD="systemctl reload $UNIT 2>/dev/null || $CTL graceful"
    apply() {
      local conf; conf="$(apache_conf "$1")"
      if have a2enmod; then a2enmod -q headers rewrite >/dev/null; [ "$1" != 1 ] || a2enmod -q ssl >/dev/null; fi
      install_conf "$CONF" "$conf" "$CTL configtest" "$LINK"; reload_svc "$UNIT" sh -c "$CTL graceful 2>/dev/null || $CTL start"; } ;;
  caddy)
    MAIN=/etc/caddy/Caddyfile; CONF=/etc/caddy/sites/dhlab.caddy; IMPORT='import /etc/caddy/sites/*.caddy'
    apply() {
      local conf undo=""; conf="$(caddy_conf)"; mkdir -p /etc/caddy/sites
      if ! grep -qxF "$IMPORT" "$MAIN" 2>/dev/null; then
        cp -p "$MAIN" "$MAIN.before-dhlab"; printf '\n%s\n' "$IMPORT" >> "$MAIN"; undo="cp -p '$MAIN.before-dhlab' '$MAIN'"
        info "added '$IMPORT' to $MAIN (previous copy: $MAIN.before-dhlab)"
      fi
      install_conf "$CONF" "$conf" "caddy validate --config $MAIN --adapter caddyfile" "" "$undo"
      reload_svc caddy caddy reload --config "$MAIN" --adapter caddyfile
    } ;;
esac

case "$SERVER" in nginx) BASE="nginx -t" ;; apache) BASE="$CTL configtest" ;; caddy) BASE="caddy validate --config $MAIN --adapter caddyfile" ;; esac
if [ ! -f "$CONF" ] && ! out="$(bash -c "$BASE" 2>&1)"; then
  echo "$out" | tail -n 8 >&2
  die "the existing $SERVER configuration already fails its own test ($BASE), before any change by this script.
       Fix that first so this script's test means something; nothing was changed."
fi
if [ "$SERVER" = caddy ]; then
  apply; [ "$TLS" -eq 0 ] || info "Caddy gets and renews the certificate itself once DNS points here"
elif [ "$TLS" -eq 1 ]; then
  if cert_covers "$DOMAIN"; then apply 1; else apply 0; fi           # serve HTTP first so the challenge can be answered
  if obtain_cert; then apply 1; info "HTTPS is on"
  else
    warn "no certificate yet. Check that DNS for $NAMES points at this server and port 80 is open, then run the script again."
    cert_covers "$DOMAIN" || TLS=0
  fi
else apply 0; fi

# ------------------------------------------------------------------------------------------- 6. firewall
if have ufw && ufw status 2>/dev/null | grep -q 'Status: active'; then
  ufw allow 80/tcp >/dev/null; ufw allow 443/tcp >/dev/null; info "ufw: ports 80 and 443 allowed"
elif svc_active firewalld; then
  firewall-cmd -q --permanent --add-service=http --add-service=https && firewall-cmd -q --reload; info "firewalld: http and https allowed"
fi

# ------------------------------------------------------------------------------------------- 7. check
step "Checking the homepage"
if [ "$TLS" -eq 1 ]; then url="https://$DOMAIN/"; port=443; else url="http://$DOMAIN/"; port=80; fi
base=(curl -sk --noproxy '*' --max-time 20 --resolve "$DOMAIN:$port:127.0.0.1")   # -k: a liveness check, not a certificate audit
[ -z "$AUTH_USER" ] || base+=(-u "$AUTH_USER:$pw")
body="$(mktemp)"
ok=0
for _ in 1 2 3 4 5 6 7 8 9 10; do   # a reload takes a moment to reach every worker
  code="$("${base[@]}" -o "$body" -w '%{http_code}' "$url" 2>/dev/null || true)"
  if [ "$code" = 200 ] && grep -q 'Data Haven Labs' "$body"; then ok=1; break; fi
  sleep 1
done
if [ "$ok" = 1 ]; then info "$url answers 200 on this server"
elif [ "$SERVER" = caddy ] && [ "$TLS" -eq 1 ]; then warn "no answer on HTTPS yet (code ${code:-none}); Caddy may still be getting the certificate. Check: journalctl -u caddy"
else warn "the local check got HTTP ${code:-no answer}; see the web server's error log"; fi
rm -f "$body"

echo
echo "$(c '1;32')Done.$(c 0) Data Haven Labs is published at $url"
echo "    release    $WEB_ROOT/current -> releases/$RID"
echo "    config     $CONF"
[ "$NOINDEX" -eq 0 ] || echo "    indexing   off (noindex)"
[ -z "$AUTH_USER" ] || echo "    access     password required (user $AUTH_USER)"
echo "    update     sudo bash $APP_DIR/deployment/install-dhlab.sh ${ORIG_ARGS[*]}"
echo "    roll back  sudo bash $APP_DIR/deployment/install-dhlab.sh --rollback"
