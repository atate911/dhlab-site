"""Make site-portable/: a copy of site/ that works without a web server.

The production site uses root-relative URLs (/technology/, /assets/site.css), which need a
server rooted at site/. Opened from a folder or a zip preview, those URLs point at the
filesystem root, so pages load unstyled and links go nowhere. This copy rewrites every local
URL to a relative path with an explicit index.html, and marks <html data-root> so site.js
builds its generated links the same way. Run after build.py.
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC, OUT = ROOT / 'site', ROOT / 'site-portable'


def rel(url, prefix):
    path, sep, rest = re.match(r'([^?#]*)([?#]?)(.*)', url).groups()
    path = path.lstrip('/')
    if path == '' or path.endswith('/'):
        path += 'index.html'
    return prefix + path + (sep + rest if sep else '')


def convert(html, depth):
    prefix = '../' * depth
    html = re.sub(r'(\s(?:href|src))="(/(?!/)[^"]*)"', lambda m: f'{m[1]}="{rel(m[2], prefix)}"', html)
    # srcset lists several URLs, each followed by a width
    html = re.sub(r'(\ssrcset)="([^"]*)"', lambda m: m[1] + '="' + ', '.join(
        (rel(u, prefix) if u.startswith('/') and not u.startswith('//') else u) + (' ' + w if w else '')
        for u, _, w in (c.strip().partition(' ') for c in m[2].split(','))) + '"', html)
    # url(/assets/...) inside inline styles, if any
    html = re.sub(r'url\((/assets/[^)]+)\)', lambda m: f'url({rel(m[1], prefix)})', html)
    return html.replace('<html lang="en">', f'<html lang="en" data-root="{prefix or "./"}">', 1)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(SRC, OUT)
    for f in OUT.rglob('*.html'):
        depth = len(f.relative_to(OUT).parts) - 1
        f.write_text(convert(f.read_text(), depth))
    css = OUT / 'assets' / 'site.css'
    css.write_text(css.read_text().replace('url(/assets/', 'url('))
    print(f'Portable copy: {sum(1 for _ in OUT.rglob("*.html"))} pages in {OUT.name}/')


if __name__ == '__main__':
    main()
