"""Check every link on the site, in both builds.

site/           served from a web server: root-relative URLs must resolve under site/.
site-portable/  opened from a folder: relative URLs must resolve to real files.
For both: fragment targets must exist on the target page. For the portable copy the
script-generated links (search, registers, assessment) are also collected in a browser.
External links are listed with the pages that use them.
"""
import re
import sys
import json
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
problems, external = [], {}


class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.urls = []; self.ids = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if tag == 'a' and 'name' in a: self.ids.add(a['name'])
        for k in ('href', 'src'):
            if a.get(k): self.urls.append((tag, a[k]))
        if a.get('srcset'):
            self.urls += [(tag, part.strip().split(' ')[0]) for part in a['srcset'].split(',') if part.strip()]


def parse(f):
    p = Links(); p.feed(f.read_text()); return p


def target(base_dir, url, mode, site):
    parts = urlsplit(url); path = unquote(parts.path)
    if mode == 'server':
        if not path.startswith('/'): return None, 'not root-relative'
        t = site / path.lstrip('/')
        if path.endswith('/'): t = t / 'index.html'
    else:
        if path.startswith('/'): return None, 'root-relative URL left in portable copy'
        t = (base_dir / path).resolve() if path else None
        if t is not None and t.is_dir(): return None, 'points at a folder'
    return t, None


def check(site, mode):
    pages = {f: parse(f) for f in site.rglob('*.html')}
    n = 0
    for f, p in pages.items():
        for tag, url in p.urls:
            if url.startswith(('http://', 'https://')):
                if not url.startswith(('https://dhlab.us', 'https://www.dhlab.us')): external.setdefault(url, set()).add(str(f.relative_to(site)))
                continue
            if url.startswith(('mailto:', 'tel:', 'data:', 'javascript:')): continue
            n += 1
            if url.startswith('#'):
                if url[1:] and url[1:] not in p.ids: problems.append(f'{mode}: {f.relative_to(site)}: missing fragment {url}')
                continue
            t, err = target(f.parent, url, mode, site)
            if err: problems.append(f'{mode}: {f.relative_to(site)}: {url}: {err}'); continue
            if t and not t.is_file(): problems.append(f'{mode}: {f.relative_to(site)}: {url}: no such file'); continue
            frag = urlsplit(url).fragment
            if frag and t.suffix == '.html' and frag not in (pages.get(t) or parse(t)).ids:
                problems.append(f'{mode}: {f.relative_to(site)}: {url}: missing fragment')
    return len(pages), n


JS = r"""
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
const root=process.argv[2];const pages=JSON.parse(process.argv[3]);
(async()=>{const b=await chromium.launch();const p=await b.newPage();const out=[];const errs=[];
p.on('pageerror',e=>errs.push(e.message));
for(const [page,act] of pages){await p.goto('file://'+path.join(root,page));await p.waitForTimeout(200);
 if(act==='search'){await p.fill('#query','RC');await p.waitForTimeout(200)}
 if(act==='register'){const b2=await p.$('.show-all');if(b2)await b2.click()}
 if(act==='assess'){for(const s of await p.$$('#assess select')){const o=await s.$$eval('option',x=>x.map(y=>y.value));await s.selectOption(o[o.length-1])}await p.waitForTimeout(200)}
 const hrefs=await p.$$eval('.utility a, #results a, #records a',as=>as.map(a=>a.getAttribute('href')));
 for(const h of hrefs){const t=path.resolve(path.dirname(path.join(root,page)),h.split(/[?#]/)[0]);out.push([page,h,fs.existsSync(t)&&fs.statSync(t).isFile()])}}
console.log(JSON.stringify({out,errs}));await b.close()})();
"""


def check_scripts(site):
    pages = [['search/index.html', 'search'], ['resources/index.html', 'register'], ['resources/archive/index.html', 'register'],
             ['technology/configurations/assess/index.html', 'assess'], ['technology/configurations/compare/index.html', ''],
             ['development/maturity/index.html', '']]
    js = ROOT / 'tests' / '.links.js'; js.write_text(JS)
    try:
        r = subprocess.run(['node', str(js), str(site), json.dumps(pages)], capture_output=True, text=True, timeout=180)
    finally:
        js.unlink()
    if r.returncode: problems.append('browser check failed: ' + r.stderr[-400:]); return 0
    data = json.loads(r.stdout)
    for page, h, ok in data['out']:
        if not ok: problems.append(f'script link: {page}: {h}: no such file')
    for e in data['errs']: problems.append(f'script error: {e}')
    return len(data['out'])


if __name__ == '__main__':
    a = check(ROOT / 'site', 'server')
    b = check(ROOT / 'site-portable', 'portable')
    c = check_scripts(ROOT / 'site-portable')
    print(f'site/: {a[0]} pages, {a[1]} local links checked')
    print(f'site-portable/: {b[0]} pages, {b[1]} local links checked; {c} script-generated links checked')
    print(f'external links: {len(external)}')
    if '-v' in sys.argv:
        for u, used in sorted(external.items()): print('  ', u, '←', ', '.join(sorted(used))[:80])
    if problems:
        print(f'FAIL: {len(problems)} problems'); print('\n'.join(problems[:60])); sys.exit(1)
    print('PASS: no broken local links or fragments')
