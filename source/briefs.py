"""Build the Data Haven Labs technical publications.

  python3 source/briefs.py            all documents with a content module
  python3 source/briefs.py ar001      one document

Content: source/brief_<id>.py (format in internal/technical-briefs.md). Engine: brief_engine.py. Figures:
brief_figures.py. Output: source/release-pdfs/DHLAB-<ID>.pdf, which the site build copies into place.
"""
import importlib
import sys
from pathlib import Path

from PIL import Image as PILImage
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.graphics import renderPDF

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brief_engine as E
from brief_figures import FIGURES

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'source' / 'release-pdfs'
ORDER = ['ar001', 'rc002', 'md017', 'md025', 'im019', 'im027']
COVER_PHOTO = {'AR-001': 'us-spaceframe', 'RC-002': 'us-pcb', 'MD-017': 'us-caliper', 'MD-025': 'us-seedlings'}
_cache = ROOT / 'source' / '.cache-covers'


def _svg(name, height):
    from svglib.svglib import svg2rlg
    g = svg2rlg(str(ROOT / 'public' / name)); s = height / g.height
    g.scale(s, s); g.width, g.height = g.width * s, height
    return g


def _photo(key, w, h):
    """Crop a graded site photograph to the cover band and save it once."""
    _cache.mkdir(exist_ok=True)
    out = _cache / f'{key}-{int(w)}x{int(h)}.jpg'
    if not out.exists():
        im = PILImage.open(ROOT / 'public' / f'photo-{key}.webp').convert('RGB')
        iw, ih = im.size; tr = w / h
        if iw / ih > tr:
            cw = int(ih * tr); x = (iw - cw) // 2; im = im.crop((x, 0, x + cw, ih))
        else:
            ch = int(iw / tr); y = (ih - ch) // 2; im = im.crop((0, y, iw, y + ch))
        im.resize((int(w * 2.5), int(h * 2.5)), PILImage.LANCZOS).save(out, quality=86)
    return str(out)


def cover(d):
    def draw(canv, doc):
        W, H = E.W, E.H
        canv.saveState()
        top = 318
        canv.setFillColor(E.NAVY); canv.rect(0, H - top, W, top, fill=1, stroke=0)
        renderPDF.draw(_svg('brand-mark.svg', 22), canv, E.ML, H - 58)
        renderPDF.draw(_svg('wordmark-light.svg', 9.5), canv, E.ML + 30, H - 51.5)
        canv.setFillColor(E.colors.HexColor('#9fb3bf')); canv.setFont('SansMed', 7)
        canv.drawRightString(W - E.MR, H - 49, 'TECHNICAL REFERENCE SERIES')
        canv.setStrokeColor(E.colors.HexColor('#2c3e4a')); canv.setLineWidth(0.6); canv.line(E.ML, H - 70, W - E.MR, H - 70)
        canv.setFillColor(E.GREEN); canv.setFont('SansMed', 8)
        canv.drawString(E.ML, H - 112, d['kind'].upper())
        canv.setFillColor(E.colors.white); canv.setFont('SansDisplay', 34)
        canv.drawString(E.ML, H - 150, f"DHLAB-{d['id']}")
        tstyle = ParagraphStyle('ct', fontName='SansTitle', fontSize=23, leading=26, textColor=E.colors.white)
        p = Paragraph(d['title'], tstyle); _, ph = p.wrap(430, 120); p.drawOn(canv, E.ML, H - 172 - ph)
        sstyle = ParagraphStyle('cs', fontName='Sans', fontSize=10.5, leading=14, textColor=E.colors.HexColor('#c9d6dd'))
        sp = Paragraph(d.get('subtitle', ''), sstyle); _, sh = sp.wrap(430, 60); sp.drawOn(canv, E.ML, H - 180 - ph - sh)
        canv.setFillColor(E.colors.HexColor('#9fb3bf')); canv.setFont('Sans', 7.5)
        canv.drawString(E.ML, H - top + 18, f"Revision {d['rev']}  ·  {d['date']}  ·  {d['status']}")
        # photograph band
        band = 132
        key = COVER_PHOTO.get(d['id'])
        if key:
            canv.drawImage(_photo(key, W, band), 0, H - top - band, W, band)
            canv.setFillColor(E.NAVY); canv.setFillAlpha(0.18); canv.rect(0, H - top - band, W, band, fill=1, stroke=0); canv.setFillAlpha(1)
        y0 = H - top - band - 30
        # abstract
        canv.setFillColor(E.NAVY); canv.setFont('SansMed', 8.5); canv.drawString(E.ML, y0, 'Abstract')
        ast = ParagraphStyle('ab', fontName='Serif', fontSize=8.9, leading=12, textColor=E.INK, alignment=TA_JUSTIFY,
                             hyphenationLang='en_US')
        ap = Paragraph(E.inline(d.get('abstract', '')), ast); _, ah = ap.wrap(292, 400); ap.drawOn(canv, E.ML, y0 - 8 - ah)
        if d.get('keywords'):
            kst = ParagraphStyle('kw', fontName='Sans', fontSize=7.2, leading=9.6, textColor=E.STEEL)
            kp = Paragraph('<font name="SansMed">Keywords:</font> ' + '; '.join(d['keywords']), kst)
            _, kh = kp.wrap(292, 80); kp.drawOn(canv, E.ML, y0 - 16 - ah - kh)
        # document data
        total = E.NumberedCanvas.seen
        rows = [('Document', f"DHLAB-{d['id']}"), ('Revision', d['rev']), ('Date of issue', d['date']),
                ('Status', d['status']), ('Supersedes', d.get('supersedes', '—')), ('Owner', d.get('owner', '')),
                ('Distribution', 'Unrestricted'), ('Pages', str(total) if total else '—'),
                ('Copy', 'Uncontrolled')]
        cs = ParagraphStyle('cc', fontName='Sans', fontSize=7.4, leading=9.4, textColor=E.INK)
        ch = ParagraphStyle('ch', fontName='SansMed', fontSize=7.1, leading=9.4, textColor=E.STEEL)
        tb = Table([[Paragraph(a, ch), Paragraph(E.inline(b), cs)] for a, b in rows], colWidths=[64, 120])
        tb.setStyle(TableStyle([('LINEABOVE', (0, 0), (-1, 0), 0.9, E.NAVY), ('LINEBELOW', (0, -1), (-1, -1), 0.9, E.NAVY),
                                ('LINEBELOW', (0, 0), (-1, -2), 0.25, E.RULE), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                                ('LEFTPADDING', (0, 0), (-1, -1), 0), ('TOPPADDING', (0, 0), (-1, -1), 2.6),
                                ('BOTTOMPADDING', (0, 0), (-1, -1), 2.6)]))
        _, th = tb.wrap(184, 400); tb.drawOn(canv, W - E.MR - 184, y0 + 4 - th)
        canv.setStrokeColor(E.RULE); canv.setLineWidth(0.5); canv.line(E.ML, 52, W - E.MR, 52)
        canv.setFillColor(E.STEEL); canv.setFont('Sans', 6.6)
        canv.drawString(E.ML, 40, f"© {d['date'][-4:]} Data Haven Labs. This document is uncontrolled when printed or downloaded. "
                                  f"The controlled copy is the one published at www.dhlab.us.")
        canv.restoreState()
    return draw


def main(which=None):
    OUT.mkdir(exist_ok=True)
    for mod in which or ORDER:
        try:
            m = importlib.import_module(f'brief_{mod}')
        except ModuleNotFoundError:
            print('skip', mod); continue
        importlib.reload(m)
        from brief_charts import augment
        d = augment(m.DOC)
        E.NumberedCanvas.total = E.NumberedCanvas.seen = None
        path = OUT / f"DHLAB-{d['id']}.pdf"
        n = E.build(d, FIGURES, path, cover(d))
        print(f"DHLAB-{d['id']}: {n} pages -> {path.relative_to(ROOT)}")


if __name__ == '__main__':
    main(sys.argv[1:] or None)
