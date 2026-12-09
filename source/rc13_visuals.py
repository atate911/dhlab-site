"""RC13 visual pass: generated artwork.

layer_svgs()  writes public/haven-layer-{ae,arl,scl,ric,fs}.svg from haven-architecture.svg, with the
              named layer lit in signal green and the others dimmed. Used on the HAVEN layer pages.
covers()      renders page 1 of each published PDF to public/cover-DHLAB-*.webp (needs pdftoppm; run
              once, the covers are kept in public/). Reads the release PDFs, not the build's regenerated
              ones, because the release PDFs are the published documents.
"""
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'public'

# Layer order in the diagram (top to bottom) and the y-offset of each layer group.
LAYERS = [('ae', 95), ('arl', 173), ('scl', 251), ('ric', 329), ('fs', 407)]
LABELS = {'ae': 'AE', 'arl': 'ARL', 'scl': 'SCL', 'ric': 'RIC', 'fs': 'FS'}
GREEN, STEEL = '#c3dc8c', '#8ca8b8'

LAYER_PAGES = {
    'technology/haven/substrate': ('fs', 'Foundational substrate'),
    'technology/haven/ric': ('ric', 'Relational Integration Core'),
    'technology/haven/scl': ('scl', 'Systems Continuity Layer'),
    'technology/haven/arl': ('arl', 'Adaptive Realization Layer'),
}


def layer_svgs():
    base = (PUBLIC / 'haven-architecture.svg').read_text()
    for target, _ in LAYERS:
        svg = base
        for name, y in LAYERS:
            lit = name == target
            svg = re.sub(rf'<g transform="translate\(0 {y}\)" stroke="[^"]+"',
                         f'<g transform="translate(0 {y})" stroke="{GREEN if lit else STEEL}"'
                         + ('' if lit else ' opacity=".42"'), svg, count=1)
            if lit:  # faint signal-green fill on the lit plane
                i = svg.index(f'<g transform="translate(0 {y})"')
                j = svg.index('fill="#233b48"', i)
                svg = svg[:j] + 'fill="#2f4a3a"' + svg[j + len('fill="#233b48"'):]
            svg = re.sub(rf'(<text [^>]*)fill="[^"]+">{LABELS[name]}</text>',
                         rf'\g<1>fill="{GREEN if lit else STEEL}"' + ('' if lit else ' opacity=".5"') + f'>{LABELS[name]}</text>',
                         svg, count=1)
        (PUBLIC / f'haven-layer-{target}.svg').write_text(svg)


def covers(pdf_dir):
    from PIL import Image
    for pdf in sorted(Path(pdf_dir).glob('DHLAB-*.pdf')):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(['pdftoppm', '-f', '1', '-l', '1', '-r', '96', '-png', str(pdf), f'{tmp}/p'], check=True)
            png = next(Path(tmp).glob('p*.png'))
            im = Image.open(png).convert('RGB')
            im.thumbnail((520, 800), Image.LANCZOS)
            im.save(PUBLIC / f'cover-{pdf.stem}.webp', 'WEBP', quality=88, method=6)


def doc_card(code, title, rev, date, size_kb):
    from html import escape as e
    return (f'<div class="doc-card"><a class="doc-cover" href="/assets/DHLAB-{code}.pdf" download aria-label="Download {e(title)} (PDF)">'
            f'<img src="/assets/cover-DHLAB-{code}.webp" alt="Cover page of DHLAB-{code}, {e(title)}" width="260" height="336" loading="lazy"></a>'
            f'<div class="doc-meta"><small>DHLAB-{code} · Revision {e(rev)} · {e(date)}</small><p class="doc-title">{e(title)}</p>'
            f'<p class="doc-actions"><a class="doc-download" href="/assets/DHLAB-{code}.pdf" download>Download PDF</a><span>{size_kb} KB</span></p></div></div>')


def layer_figure(path):
    from html import escape as e
    key, name = LAYER_PAGES[path]
    return (f'<figure class="layer-figure"><img src="/assets/haven-layer-{key}.svg" alt="HAVEN five-layer model with the {e(name)} highlighted" width="900" height="660">'
            f'<figcaption>Position of the {e(name)} within the generalized model of HAVEN, generation 04.</figcaption></figure>')


if __name__ == '__main__':
    import sys
    layer_svgs()
    if len(sys.argv) > 1:
        covers(sys.argv[1])
    print('done')
