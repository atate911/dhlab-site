"""Typesetting engine for the Data Haven Labs technical publications.

Renders a DOC dict (format: internal/technical-briefs.md) as a controlled engineering document: controlled cover,
document-control page, contents with page numbers (and lists of figures and tables), dense justified two-column
clauses with full-width clause headings, figures and tables between column runs, NOTE/EXAMPLE blocks, ISO-style terms,
boxed requirements, numbered equations, normative/informative annexes, an automatic requirements summary, a
bibliography and an index, under running headers with "Page X of Y". Memoranda get a period layout instead.

Headings and captions inside the two-column runs report their page through an onDraw hook (ReportLab's
BalancedColumns does not pass inner flowables to afterFlowable), so the contents and index are exact.
"""
import math
import re
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, NextPageTemplate, KeepTogether, CondPageBreak, Flowable)
from reportlab.platypus.flowables import BalancedColumns
from reportlab.platypus.tableofcontents import TableOfContents, SimpleIndex

ROOT = Path(__file__).resolve().parents[1]
FONTS = Path(__file__).resolve().parent / 'fonts'

NAVY = colors.HexColor('#101c25'); INK = colors.HexColor('#1b2a33'); STEEL = colors.HexColor('#526f80')
SLATE = colors.HexColor('#3d5260'); RULE = colors.HexColor('#b6c4cb'); LIGHT = colors.HexColor('#e9eef0')
PANEL = colors.HexColor('#f2f5f6'); GREEN = colors.HexColor('#b6d47b'); PAPER = colors.HexColor('#f5f2e9')
HINK = colors.HexColor('#514d40')

W, H = 612, 792
ML, MR, MT, MB = 54, 54, 66, 58
TW = W - ML - MR                 # text width 504
GUT = 16
CW = (TW - GUT) / 2              # column width 244

# --------------------------------------------------------------------------------------------------- fonts
for name, file in [('Sans', 'Archivo-Regular'), ('SansMed', 'Archivo-Medium'), ('SansTitle', 'Archivo-Title'),
                   ('SansDisplay', 'Archivo-Display'), ('Serif', 'DataHavenSerif-Regular'),
                   ('SerifSemi', 'DataHavenSerif-Semibold'), ('SerifIt', 'DataHavenSerif-Italic')]:
    pdfmetrics.registerFont(TTFont(name, str(FONTS / f'{file}.ttf')))
_dv = FONTS / 'DejaVuSerif.ttf'
pdfmetrics.registerFont(TTFont('Math', str(_dv if _dv.exists() else '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf')))
pdfmetrics.registerFontFamily('Serif', normal='Serif', bold='SerifSemi', italic='SerifIt', boldItalic='SerifSemi')
pdfmetrics.registerFontFamily('Sans', normal='Sans', bold='SansMed', italic='Sans', boldItalic='SansMed')

MATH = set('Σφψ∈⊆⊂→↦≤≥≠∘∀∃∅ᵢⱼ₀₁₂₃₄√∑∫∧∨¬⇒⇔≡≈∞∩∪ℝℕ′″')
_CMAPS = [set(pdfmetrics.getFont(n).face.charToGlyph) for n in ('Serif', 'SerifIt', 'SerifSemi', 'Sans', 'SansMed')]
_MATHMAP = set(pdfmetrics.getFont('Math').face.charToGlyph)


def _needs_math(c):
    # any glyph one of the text faces lacks is set from the math face, so no character prints as a box
    return c in MATH or (ord(c) > 127 and ord(c) in _MATHMAP and any(ord(c) not in m for m in _CMAPS))


def _style(name, **kw):
    base = dict(fontName='Serif', fontSize=8.9, leading=11.6, textColor=INK, alignment=TA_JUSTIFY,
                hyphenationLang='en_US', embeddedHyphenation=1, uriWasteReduce=0.3, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)


ST = {
    'body': _style('body', firstLineIndent=9, spaceAfter=2.5),
    'bodyL': _style('bodyL', alignment=TA_LEFT),
    'h1': _style('h1', fontName='SansTitle', fontSize=12.5, leading=15, textColor=NAVY, alignment=TA_LEFT,
                 spaceBefore=4, spaceAfter=7, hyphenationLang=None),
    'h2': _style('h2', fontName='SansMed', fontSize=9.6, leading=12, textColor=NAVY, alignment=TA_LEFT,
                 spaceBefore=7, spaceAfter=4, hyphenationLang=None),
    'h3': _style('h3', fontName='SansMed', fontSize=8.8, leading=11, textColor=SLATE, alignment=TA_LEFT,
                 spaceBefore=5, spaceAfter=3, hyphenationLang=None),
    'note': _style('note', fontSize=8, leading=10.4, textColor=SLATE, leftIndent=10, spaceAfter=5),
    'example': _style('example', fontSize=8, leading=10.4, textColor=INK, leftIndent=10, spaceAfter=5),
    'item': _style('item', alignment=TA_LEFT, leftIndent=12, firstLineIndent=-10, spaceAfter=2.5),
    'term_no': _style('term_no', fontName='SansMed', fontSize=8.6, leading=10.6, textColor=NAVY, alignment=TA_LEFT,
                      spaceBefore=5, spaceAfter=0, hyphenationLang=None),
    'term': _style('term', fontName='SerifSemi', fontSize=8.9, leading=11, alignment=TA_LEFT, spaceAfter=1),
    'source': _style('source', fontSize=7.8, leading=10, textColor=STEEL, spaceAfter=5),
    'cap': _style('cap', fontName='SansMed', fontSize=7.8, leading=9.6, textColor=NAVY, alignment=TA_CENTER,
                  spaceBefore=3, spaceAfter=8, hyphenationLang=None),
    'cell': _style('cell', fontName='Sans', fontSize=7.3, leading=9, alignment=TA_LEFT, spaceAfter=0,
                   hyphenationLang='en_US'),
    'cellH': _style('cellH', fontName='SansMed', fontSize=7.1, leading=8.6, textColor=NAVY, alignment=TA_LEFT,
                    spaceAfter=0, hyphenationLang=None),
    'eq': _style('eq', fontName='SerifIt', fontSize=9.4, leading=13, alignment=TA_CENTER, spaceBefore=3,
                 spaceAfter=3, hyphenationLang=None),
    'eqno': _style('eqno', fontName='Serif', fontSize=8.9, leading=13, alignment=TA_RIGHT, hyphenationLang=None),
    'box_t': _style('box_t', fontName='SansMed', fontSize=8.2, leading=10, textColor=NAVY, alignment=TA_LEFT,
                    spaceAfter=3, hyphenationLang=None),
    'small': _style('small', fontName='Sans', fontSize=7.4, leading=9.4, alignment=TA_LEFT, spaceAfter=3,
                    hyphenationLang=None),
    'annex': _style('annex', fontName='SansTitle', fontSize=13, leading=16, textColor=NAVY, alignment=TA_CENTER,
                    spaceAfter=2, hyphenationLang=None),
    'annex_k': _style('annex_k', fontName='Sans', fontSize=8.5, leading=11, textColor=STEEL, alignment=TA_CENTER,
                      spaceAfter=2, hyphenationLang=None),
    'annex_t': _style('annex_t', fontName='SansTitle', fontSize=11.5, leading=14, textColor=NAVY,
                      alignment=TA_CENTER, spaceAfter=12, hyphenationLang=None),
    'front_h': _style('front_h', fontName='SansTitle', fontSize=14, leading=17, textColor=NAVY, alignment=TA_LEFT,
                      spaceAfter=8, hyphenationLang=None),
    'bib': _style('bib', leftIndent=16, firstLineIndent=-16, spaceAfter=4, alignment=TA_LEFT),
}
TOC_STYLES = [
    ParagraphStyle('toc0', fontName='SansMed', fontSize=8.6, leading=12.5, textColor=NAVY, leftIndent=0, spaceBefore=3),
    ParagraphStyle('toc1', fontName='Sans', fontSize=8.1, leading=11, textColor=INK, leftIndent=18),
]
LIST_STYLES = [ParagraphStyle('lof', fontName='Sans', fontSize=8.1, leading=11, textColor=INK, leftIndent=0)]


# --------------------------------------------------------------------------------------------------- inline markup
def inline(text, index_terms=(), base_url='https://www.dhlab.us/'):
    """Escape, then apply *italic*, [text](path) links, math-glyph fallback and index markers."""
    parts, last = [], 0
    for m in re.finditer(r'\[([^\]]+)\]\(([a-z0-9/._-]+)\)', text):
        parts.append(('t', text[last:m.start()])); parts.append(('l', m[1], m[2])); last = m.end()
    parts.append(('t', text[last:]))
    out = []
    for p in parts:
        if p[0] == 't':
            out.append(_fmt(escape(p[1]), index_terms))
        else:
            out.append(f'<a href="{base_url}{p[2].strip("/")}/" color="#24576b">{_fmt(escape(p[1]), ())}</a>')
    return ''.join(out)


def _fmt(s, index_terms):
    s = re.sub(r'\*([^*]+)\*', r'<i>\1</i>', s)
    s = ''.join(f'<font name="Math">{c}</font>' if _needs_math(c) else c for c in s)
    for term in index_terms:
        pat = re.compile(r'(?<![\w-])(' + re.escape(term) + r')(?![\w-])', re.I)
        parts = re.split(r'(<[^>]+>)', s)          # never match inside a tag (or an index marker already placed)
        for i, part in enumerate(parts):
            if part.startswith('<') or not pat.search(part):
                continue
            parts[i] = pat.sub(lambda m: f'<index item="{escape(term)}"/>{m[1]}', part, count=1)
            break
        s = ''.join(parts)
    return s


# --------------------------------------------------------------------------------------------------- canvas
class NumberedCanvas(rl_canvas.Canvas):
    """Defers pages so the running footer can say "Page X of Y"."""
    total = None
    seen = None

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        NumberedCanvas.seen = len(self._saved)     # pages so far; at the next pass's cover, the previous pass's total
        self._startPage()

    def save(self):
        n = len(self._saved)
        NumberedCanvas.total = n
        for state in self._saved:
            self.__dict__.update(state)
            fn = getattr(self, '_dh_footer', None)
            if fn:
                fn(self, n)
            super().showPage()
        super().save()


class Rule(Flowable):
    def __init__(self, width=TW, thick=0.8, color=NAVY, space=(2, 6)):
        super().__init__(); self.width, self.thick, self.color, self.space = width, thick, color, space

    def wrap(self, aw, ah):
        return self.width, self.thick + sum(self.space)

    def draw(self):
        self.canv.setStrokeColor(self.color); self.canv.setLineWidth(self.thick)
        self.canv.line(0, self.space[0], self.width, self.space[0])


# --------------------------------------------------------------------------------------------------- document
class BriefDoc(BaseDocTemplate):
    def __init__(self, path, doc, render_cover, **kw):
        super().__init__(str(path), pagesize=(W, H), leftMargin=ML, rightMargin=MR, topMargin=MT, bottomMargin=MB,
                         title=f"DHLAB-{doc['id']} {doc['title']}", author='Data Haven Labs',
                         subject=doc.get('subtitle', ''), keywords=', '.join(doc.get('keywords', [])),
                         creator='Data Haven Labs Configuration & Records Management', **kw)
        self.d = doc
        memo = doc.get('kind') == 'Internal memorandum'
        frame = Frame(ML, MB, TW, H - MT - MB, id='main', leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        if memo:
            mframe = Frame(ML + 18, MB, TW - 36, H - MT - MB, id='main', leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
            self.addPageTemplates([PageTemplate('memo', [mframe], onPage=self._memo_page)])
        else:
            cframe = Frame(ML, MB, TW, 40, id='cover')
            self.addPageTemplates([PageTemplate('cover', [cframe], onPage=render_cover),
                                   PageTemplate('main', [frame], onPage=self._page)])
        self._seq = 0

    # running header and footer
    def _page(self, canv, doc):
        d = self.d
        canv.saveState()
        canv.setFillColor(NAVY); canv.setFont('SansMed', 6.8)
        canv.drawString(ML, H - 40, 'DATA HAVEN LABS')
        canv.setFillColor(STEEL); canv.setFont('Sans', 6.8)
        canv.drawString(ML + pdfmetrics.stringWidth('DATA HAVEN LABS', 'SansMed', 6.8) + 10, H - 40, f"{d['kind'].upper()}  ·  {d['title']}")
        canv.setFillColor(NAVY); canv.setFont('SansMed', 6.8)
        canv.drawRightString(W - MR, H - 40, f"DHLAB-{d['id']}:{d['date'][-4:]}  ·  Revision {d['rev']}")
        canv.setStrokeColor(NAVY); canv.setLineWidth(0.7); canv.line(ML, H - 46, W - MR, H - 46)
        canv.setStrokeColor(RULE); canv.setLineWidth(0.5); canv.line(ML, 42, W - MR, 42)
        canv.setFillColor(STEEL); canv.setFont('Sans', 6.5)
        canv.drawString(ML, 31, f"© {d['date'][-4:]} Data Haven Labs. Uncontrolled when printed. The controlled copy is the one on www.dhlab.us.")
        canv._dh_footer = self._footer_numbers
        canv.restoreState()

    def _footer_numbers(self, canv, total):
        canv.saveState(); canv.setFillColor(NAVY); canv.setFont('SansMed', 6.8)
        if self.d.get('kind') == 'Internal memorandum':
            canv.setFillColor(HINK); canv.setFont('Serif', 7.5)
            canv.drawRightString(W - MR, 30, f'Page {canv.getPageNumber()} of {total}')
        elif canv.getPageNumber() > 1:
            canv.drawRightString(W - MR, 31, f'Page {canv.getPageNumber()} of {total}')
        canv.restoreState()

    def _memo_page(self, canv, doc):
        d = self.d
        canv.saveState()
        canv.setFillColor(PAPER); canv.rect(0, 0, W, H, fill=1, stroke=0)
        canv.setFillColor(HINK); canv.setFont('SerifSemi', 7.5)
        canv.drawString(ML + 18, H - 40, 'THE DATA HAVEN LAB')
        canv.setFont('Serif', 7.5)
        canv.drawRightString(W - MR - 18, H - 40, f"DHLAB-{d['id']}  ·  Rev. {d['rev']}  ·  {d['date']}")
        canv.setStrokeColor(HINK); canv.setLineWidth(0.6); canv.line(ML + 18, H - 46, W - MR - 18, H - 46)
        canv.line(ML + 18, 42, W - MR - 18, 42)
        canv.setFont('Serif', 7.2)
        canv.drawString(ML + 18, 30, f"Retained record. Status {d.get('status', '')}. Not current guidance; see the revision register.")
        canv._dh_footer = self._footer_numbers
        canv.restoreState()

    # contents / figures / tables / bookmarks, reported at draw time
    def beforePage(self):
        doc = self

        def mark(canv, kind, label):
            kind_, level, text = label.split('|', 2)
            doc._seq += 1
            key = f'k{doc._seq}'
            canv.bookmarkPage(key)
            if kind_ == 'toc':
                doc.notify('TOCEntry', (int(level), text, doc.page, key))
                if int(level) == 0:
                    canv.addOutlineEntry(text, key, 0, closed=True)
            elif kind_ == 'fig':
                doc.notify('LOFEntry', (0, text, doc.page, key))
            elif kind_ == 'tab':
                doc.notify('LOTEntry', (0, text, doc.page, key))
        self.canv.setNamedCB('mark', mark)

    def beforeDocument(self):
        self._seq = 0


def Keep(flowables, width=None):
    """Keep flowables together inside a balanced column run: a borderless one-cell table never splits, so it moves to
    the next column whole. (KeepTogether returns a frame break when it cannot fit, which BalancedColumns cannot take.)"""
    tb = Table([[flowables]], colWidths=[width or CW])
    tb.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                            ('TOPPADDING', (0, 0), (-1, -1), 0), ('BOTTOMPADDING', (0, 0), (-1, -1), 0)]))
    return tb


def _mark(kind, level, text):
    return f'<onDraw name="mark" label="{escape(kind)}|{level}|{escape(text, {chr(34): "&quot;"})}"/>'


# --------------------------------------------------------------------------------------------------- renderer
class Renderer:
    def __init__(self, doc, figures):
        self.d = doc; self.figs = figures
        self.terms = tuple(sorted(doc.get('index', []), key=len, reverse=True))
        self.fig_n = 0; self.tab_n = 0; self.eq_n = 0; self.note_n = 0
        self.reqs = []
        memo = doc.get('kind') == 'Internal memorandum'
        self.colw = TW - 36 if memo else CW       # memoranda are one column, 18 pt inside the margins
        self.fullw = TW - 36 if memo else TW

    def P(self, text, style='body'):
        return Paragraph(inline(text, self.terms), ST[style] if isinstance(style, str) else style)

    # ---- blocks → (flowable, span) pairs, span 'col' or 'full'
    def blocks(self, items, depth=2):
        out = []
        for b in items:
            if isinstance(b, str):
                out.append((self.P(b), 'col')); continue
            t = b[0]
            if t == 'clause':
                _, num, title, sub = b
                self.note_n = 0
                if title:
                    st = 'h2' if depth <= 2 else 'h3'
                    head = Paragraph(_mark('toc', 1, f'{num}  {title}') + f'{escape(num)} {inline(title)}', ST[st]) \
                        if depth == 2 else Paragraph(f'{escape(num)} {inline(title)}', ST[st])
                    inner = self.blocks(sub, depth + 1)
                    first = [f for f, s in inner[:1] if s == 'col']
                    out.append((Keep([head] + first, self.colw), 'col'))
                    out.extend(inner[len(first):])
                else:
                    inner = self.blocks(sub, depth + 1)
                    if inner and inner[0][1] == 'col' and isinstance(inner[0][0], Paragraph):
                        p = inner[0][0]
                        p = Paragraph(f'<font name="SansMed" color="#101c25">{escape(num)}</font> ' + p.text, p.style)
                        inner[0] = (p, 'col')
                    out.extend(inner)
            elif t == 'note':
                self.note_n += 1
                out.append((Paragraph(f'<font name="SansMed" size="7">NOTE {self.note_n}</font> ' + inline(b[1], self.terms), ST['note']), 'col'))
            elif t == 'example':
                out.append((Paragraph('<font name="SansMed" size="7">EXAMPLE</font> ' + inline(b[1], self.terms), ST['example']), 'col'))
            elif t == 'list':
                kind = b[2] if len(b) > 2 else 'dash'
                for i, it in enumerate(b[1]):
                    lab = {'dash': '— ', 'alpha': f'{chr(97 + i)}) ', 'num': f'{i + 1}) ', 'plain': ''}[kind]
                    out.append((Paragraph(lab + inline(it, self.terms), ST['item']), 'col'))
            elif t == 'term':
                _, num, term, defn, notes, src = (list(b) + [None] * 6)[:6]
                fl = [Paragraph(escape(num), ST['term_no']), Paragraph(inline(term), ST['term']),
                      Paragraph(inline(defn, self.terms), ST['bodyL'])]
                for i, n in enumerate(notes or [], 1):
                    fl.append(Paragraph(f'<font name="SansMed" size="7">Note {i} to entry:</font> ' + inline(n, self.terms), ST['note']))
                if src:
                    fl.append(Paragraph(f'[SOURCE: {inline(src)}]', ST['source']))
                out.append((Keep(fl, self.colw), 'col'))
            elif t == 'abbr':
                rows = [[Paragraph(f'<font name="SansMed">{escape(a)}</font>', ST['cell']), Paragraph(inline(x), ST['cell'])] for a, x in b[1]]
                tb = Table(rows, colWidths=[52, self.colw - 52], hAlign='LEFT')
                tb.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0),
                                        ('TOPPADDING', (0, 0), (-1, -1), 1.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 1.5)]))
                out.append((tb, 'col'))
            elif t == 'req':
                _, rid, text, ver = b
                self.reqs.append((rid, text, ver))
                cell = [Paragraph(inline(text, self.terms), ST['bodyL']),
                        Paragraph(f'<font name="SansMed" color="#526f80">Verification:</font> {escape(ver)}', ST['small'])]
                tb = Table([[Paragraph(f'<font name="SansMed" color="#101c25">{escape(rid)}</font>', ST['small']), cell]],
                           colWidths=[58, self.colw - 58])
                tb.setStyle(TableStyle([('BOX', (0, 0), (-1, -1), 0.5, RULE), ('BACKGROUND', (0, 0), (0, 0), LIGHT),
                                        ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 5),
                                        ('RIGHTPADDING', (0, 0), (-1, -1), 5), ('TOPPADDING', (0, 0), (-1, -1), 4),
                                        ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
                out.append((Keep([tb, Spacer(1, 5)], self.colw), 'col'))
            elif t == 'table':
                out.append(self.table(*b[1:]))
            elif t == 'figure':
                out.append(self.figure(*b[1:]))
            elif t == 'chart':
                out.append(self.chart(*b[1:]))
            elif t == 'eq':
                self.eq_n += 1
                eq = Paragraph(inline(b[1]), ST['eq'])
                tb = Table([[eq, Paragraph(f'({self.eq_n})', ST['eqno'])]], colWidths=[self.colw - 30, 30])
                tb.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'MIDDLE'), ('LEFTPADDING', (0, 0), (-1, -1), 0),
                                        ('RIGHTPADDING', (0, 0), (-1, -1), 0)]))
                fl = [tb]
                if len(b) > 2 and b[2]:
                    fl.append(self.P(b[2], 'bodyL'))
                out.append((Keep(fl, self.colw), 'col'))
            elif t == 'box':
                inner = [f for f, s in self.blocks(b[2], depth + 1)]
                tb = Table([[[Paragraph(inline(b[1]), ST['box_t'])] + inner]], colWidths=[self.colw])
                tb.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), PANEL), ('LINEBEFORE', (0, 0), (0, -1), 2, STEEL),
                                        ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 7),
                                        ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 4)]))
                out.append((Keep([tb, Spacer(1, 6)], self.colw), 'col'))
            else:
                raise ValueError(f'unknown block {t!r}')
        return out

    def table(self, caption, header, rows, widths=None, span='col'):
        self.tab_n += 1
        width = self.colw if span == 'col' else self.fullw
        widths = widths or [1 / len(header)] * len(header)
        tot = sum(widths); cw = [width * w / tot for w in widths]
        data = [[Paragraph(inline(h), ST['cellH']) for h in header]]
        for r in rows:
            assert len(r) == len(header), (caption, r)
            data.append([Paragraph(inline(str(c), self.terms), ST['cell']) for c in r])
        tb = Table(data, colWidths=cw, repeatRows=1, hAlign='CENTER')
        tb.setStyle(TableStyle([('LINEABOVE', (0, 0), (-1, 0), 0.9, NAVY), ('LINEBELOW', (0, 0), (-1, 0), 0.5, NAVY),
                                ('LINEBELOW', (0, -1), (-1, -1), 0.9, NAVY), ('LINEBELOW', (0, 1), (-1, -2), 0.25, RULE),
                                ('BACKGROUND', (0, 0), (-1, 0), LIGHT), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                                ('LEFTPADDING', (0, 0), (-1, -1), 3.5), ('RIGHTPADDING', (0, 0), (-1, -1), 3.5),
                                ('TOPPADDING', (0, 0), (-1, -1), 2.6), ('BOTTOMPADDING', (0, 0), (-1, -1), 2.6)]))
        cap = Paragraph(_mark('tab', 0, f'Table {self.tab_n} — {caption}') + f'Table {self.tab_n} — {inline(caption)}', ST['cap'])
        # short tables stay whole; long ones may split across columns and pages (the header row repeats)
        keep = (lambda f: Keep(f, width)) if span == 'col' else KeepTogether
        return (keep([cap, tb, Spacer(1, 8)]) if len(rows) < 14 else [cap, tb, Spacer(1, 8)]), span

    def chart(self, kind, caption, span='col', spec=None):
        from brief_figures import CHARTS
        spec = dict(spec or {})
        if self.d.get('kind') == 'Internal memorandum':
            spec['memo'] = True
        self.fig_n += 1
        width = self.colw if span == 'col' else self.fullw
        drawing = CHARTS[kind](width, spec)
        cap = Paragraph(_mark('fig', 0, f'Figure {self.fig_n} \u2014 {caption}') + f'Figure {self.fig_n} \u2014 {inline(caption)}', ST['cap'])
        return (Keep([Spacer(1, 3), drawing, cap], width) if span == 'col' else KeepTogether([Spacer(1, 3), drawing, cap])), span

    def figure(self, key, caption, span='col'):
        self.fig_n += 1
        width = self.colw if span == 'col' else self.fullw
        drawing = self.figs[key](width)
        cap = Paragraph(_mark('fig', 0, f'Figure {self.fig_n} — {caption}') + f'Figure {self.fig_n} — {inline(caption)}', ST['cap'])
        return (Keep([Spacer(1, 3), drawing, cap], width) if span == 'col' else KeepTogether([Spacer(1, 3), drawing, cap])), span


def flatten(pairs):
    out = []
    for f, s in pairs:
        if isinstance(f, list):
            out.extend((x, s) for x in f)
        else:
            out.append((f, s))
    return out


def _run(items):
    # A run must not begin in a sliver at the foot of a page: if its first kept-together group cannot fit,
    # BalancedColumns shrinks the run instead of moving it. Require room for the first group, or start a new page.
    first = items[0].wrap(CW, 10000)[1] if items else 0
    return [CondPageBreak(min(max(first + 24, 110), 400)), BalancedColumns(items, nCols=2, innerPadding=GUT / 2, spaceAfter=4)]


def columns(pairs):
    """Group consecutive column-span flowables into balanced two-column runs; full-span items stand alone."""
    story, run = [], []
    for f, s in flatten(pairs):
        if s == 'col':
            run.append(f)
        else:
            if run:
                story += _run(run); run = []
            story.append(f)
    if run:
        story += _run(run)
    return story


# --------------------------------------------------------------------------------------------------- full documents
def clause_heading(num, title):
    return [CondPageBreak(170), Rule(thick=0.9, space=(0, 5)),
            Paragraph(_mark('toc', 0, f'{num}  {title}') + f'{escape(num)} {escape(title)}', ST['h1'])]


VERBAL_FORMS = [['Verbal form', 'Indicates', 'Equivalent expressions'],
                ['shall', 'a requirement', 'is to, is required to, has to, it is necessary'],
                ['shall not', 'a prohibition', 'is not allowed, is required to be not, is required not to'],
                ['should', 'a recommendation', 'it is recommended that, ought to'],
                ['may', 'a permission', 'is permitted, is allowed, is permissible'],
                ['can', 'a possibility or a capability', 'be able to, there is a possibility of, it is possible to'],
                ['must', 'not used in this document', 'see shall; external constraints are stated as such']]


def front_matter(r, d):
    s = []
    s.append(Paragraph('Document control', ST['front_h']))
    appr = [['Role', 'Organizational unit', 'Date'],
            ['Prepared', d.get('owner', 'Systems Architecture (SA)'), d['date']],
            ['Checked', 'Technical Standards & Continuity (TSC)', d['date']],
            ['Approved for issue', 'Office of Institutional Coordination (OIC)', d['date']],
            ['Custodian', 'Configuration & Records Management (CRM)', '—']]
    s += [_simple_table(appr, [0.24, 0.52, 0.24], TW), Spacer(1, 10)]
    s.append(Paragraph('Revision history', ST['h2']))
    s += [_simple_table(d['revisions'], [0.12, 0.18, 0.70], TW), Spacer(1, 10)]
    s.append(Paragraph('Verbal forms used in this document', ST['h2']))
    s.append(r.P('The verbal forms below are used with the meanings shown, following the ISO/IEC Directives, Part 2. '
                 'A statement that uses none of them is informative, including where it describes a requirement stated '
                 'elsewhere. Notes, examples and annexes marked informative contain no requirements.', 'bodyL'))
    s += [_simple_table(VERBAL_FORMS, [0.16, 0.30, 0.54], TW), Spacer(1, 10)]
    s.append(Paragraph('Notice', ST['h2']))
    s.append(r.P('This document describes an architecture and the documents through which it is expressed. It does not '
                 'describe a product, and its use does not confer conformance on any arrangement (see the clause on '
                 'conformance, where one is given). Printed and downloaded copies are uncontrolled. The controlled copy is '
                 'the one published at www.dhlab.us; where a printed copy and the controlled copy differ, the controlled '
                 'copy applies, including where the printed copy is more recent.', 'bodyL'))
    s.append(PageBreak())
    s.append(Paragraph('Contents', ST['front_h']))
    toc = TableOfContents(levelStyles=TOC_STYLES, dotsMinLevel=0, notifyKind='TOCEntry')
    s += [toc, Spacer(1, 12)]
    s.append(Paragraph('Figures', ST['h2']))
    s += [TableOfContents(levelStyles=LIST_STYLES, dotsMinLevel=0, notifyKind='LOFEntry'), Spacer(1, 8)]
    s.append(Paragraph('Tables', ST['h2']))
    s += [TableOfContents(levelStyles=LIST_STYLES, dotsMinLevel=0, notifyKind='LOTEntry'), PageBreak()]
    return s


def _simple_table(rows, widths, width):
    cw = [width * w for w in widths]
    data = [[Paragraph(inline(str(c)), ST['cellH' if i == 0 else 'cell']) for c in r] for i, r in enumerate(rows)]
    tb = Table(data, colWidths=cw, hAlign='LEFT', repeatRows=1)
    tb.setStyle(TableStyle([('LINEABOVE', (0, 0), (-1, 0), 0.9, NAVY), ('LINEBELOW', (0, 0), (-1, 0), 0.5, NAVY),
                            ('LINEBELOW', (0, -1), (-1, -1), 0.9, NAVY), ('LINEBELOW', (0, 1), (-1, -2), 0.25, RULE),
                            ('BACKGROUND', (0, 0), (-1, 0), LIGHT), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                            ('LEFTPADDING', (0, 0), (-1, -1), 4), ('TOPPADDING', (0, 0), (-1, -1), 3),
                            ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
    return tb


def build(d, figures, out_path, render_cover):
    r = Renderer(d, figures)
    memo = d.get('kind') == 'Internal memorandum'
    story = []
    index = SimpleIndex(dot=' . ', headers=False)
    if memo:
        story += memo_head(r, d)
        for num, title, items in d['clauses']:
            if title:
                story.append(Paragraph(f'{escape(num)} {escape(title)}', ParagraphStyle('mh', parent=ST['h2'], textColor=HINK, fontName='SerifSemi')))
            story += [f for f, s in flatten(r.blocks(items, depth=3))]
        for a, kind, title, items in d.get('annexes', []):
            story += [Spacer(1, 10), Paragraph(f'Annex {a} ({kind}) — {escape(title)}', ParagraphStyle('ma', parent=ST['h2'], textColor=HINK, fontName='SerifSemi'))]
            story += [f for f, s in flatten(r.blocks(items, depth=3))]
        mh = ParagraphStyle('mr', parent=ST['h2'], textColor=HINK, fontName='SerifSemi')
        if d.get('bibliography'):
            story += [Spacer(1, 8), Paragraph('References', mh)]
            story += [Paragraph(f'[{i}]\u2002' + inline(b), ST['bib']) for i, b in enumerate(d['bibliography'], 1)]
        if d.get('revisions'):
            story += [Spacer(1, 8), Paragraph('Revision record', mh), _simple_table(d['revisions'], [0.12, 0.2, 0.68], TW - 36)]
        story += [Spacer(1, 14), Paragraph('End of memorandum', ParagraphStyle('end', parent=ST['small'], textColor=HINK, alignment=TA_CENTER))]
    else:
        story += [Spacer(1, 1), NextPageTemplate('main'), PageBreak()]
        story += front_matter(r, d)
        if d.get('foreword'):
            story += clause_heading('', 'Foreword')[:-1] + [Paragraph(_mark('toc', 0, 'Foreword') + 'Foreword', ST['h1'])]
            story += columns(r.blocks(d['foreword']))
        if d.get('introduction'):
            story += clause_heading('', 'Introduction')[:-1] + [Paragraph(_mark('toc', 0, 'Introduction') + 'Introduction', ST['h1'])]
            story += columns(r.blocks(d['introduction']))
        for num, title, items in d['clauses']:
            r.note_n = 0
            story += clause_heading(num, title)
            story += columns(r.blocks(items))
        annexes = list(d.get('annexes', []))
        for a, kind, title, items in annexes:
            r.note_n = 0
            story += [PageBreak(), Paragraph(_mark('toc', 0, f'Annex {a} ({kind})  {title}') + f'Annex {a}', ST['annex']),
                      Paragraph(f'({kind})', ST['annex_k']), Paragraph(inline(title), ST['annex_t'])]
            story += columns(r.blocks(items))
        a = chr(ord(annexes[-1][0]) + 1) if annexes else 'A'
        story += [PageBreak(), Paragraph(_mark('toc', 0, f'Annex {a} (informative)  Statistical summary of this document') + f'Annex {a}', ST['annex']),
                  Paragraph('(informative)', ST['annex_k']), Paragraph('Statistical summary of this document', ST['annex_t'])]
        r.note_n = 0
        story += columns(r.blocks(statistics(d, r)))
        a = chr(ord(a) + 1)
        if r.reqs:
            story += [PageBreak(), Paragraph(_mark('toc', 0, f'Annex {a} (informative)  Summary of requirements') + f'Annex {a}', ST['annex']),
                      Paragraph('(informative)', ST['annex_k']), Paragraph('Summary of requirements', ST['annex_t']),
                      r.P(f'This annex reproduces the requirements of this document for convenience. Where this annex and the '
                          f'clause in which a requirement is stated differ, the clause applies. The annex contains no requirement '
                          f'of its own, including this one.', 'body')]
            r.tab_n += 1
            rows = [[Paragraph('Identifier', ST['cellH']), Paragraph('Requirement', ST['cellH']), Paragraph('Verification', ST['cellH'])]]
            rows += [[Paragraph(escape(i), ST['cell']), Paragraph(inline(t), ST['cell']), Paragraph(escape(v), ST['cell'])] for i, t, v in r.reqs]
            tb = Table(rows, colWidths=[70, TW - 160, 90], repeatRows=1)
            tb.setStyle(TableStyle([('LINEABOVE', (0, 0), (-1, 0), 0.9, NAVY), ('LINEBELOW', (0, 0), (-1, 0), 0.5, NAVY),
                                    ('LINEBELOW', (0, 1), (-1, -1), 0.25, RULE), ('BACKGROUND', (0, 0), (-1, 0), LIGHT),
                                    ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 2.6),
                                    ('BOTTOMPADDING', (0, 0), (-1, -1), 2.6)]))
            story += [Paragraph(_mark('tab', 0, f'Table {r.tab_n} — Requirements of this document') + f'Table {r.tab_n} — Requirements of this document', ST['cap']), tb]
        if d.get('bibliography'):
            story += [PageBreak(), Paragraph(_mark('toc', 0, 'Bibliography') + 'Bibliography', ST['h1'])]
            story += columns([(Paragraph(f'[{i}] ' + inline(b), ST['bib']), 'col') for i, b in enumerate(d['bibliography'], 1)])
        if d.get('index'):
            story += [Spacer(1, 14), Rule(thick=0.9, space=(0, 5)), Paragraph(_mark('toc', 0, 'Index') + 'Index', ST['h1']), index]
    doc = BriefDoc(out_path, d, render_cover)
    doc._dh_index = index
    doc.multiBuild(story, canvasmaker=index.getCanvasMaker(NumberedCanvas), maxPasses=12)
    return NumberedCanvas.total


DOC_CODES = ['AR-001', 'RC-002', 'MD-017', 'MD-025', 'CTR-004', 'STD-210', 'STD-310', 'STD-410', 'STD-900', 'IM-019', 'IM-027']


def _texts(blocks):
    for b in blocks:
        if isinstance(b, str):
            yield b
        elif b[0] == 'clause':
            yield from _texts(b[3])
        elif b[0] in ('note', 'example', 'eq'):
            yield b[1]
        elif b[0] == 'list':
            yield from b[1]
        elif b[0] == 'term':
            yield b[2]; yield b[3]; yield from (b[4] or [])
        elif b[0] == 'req':
            yield b[2]
        elif b[0] == 'table':
            for row in b[3]:
                yield from (str(c) for c in row)
        elif b[0] == 'box':
            yield from _texts(b[2])


def _informative(blocks):
    for b in blocks:
        if isinstance(b, str):
            continue
        if b[0] == 'clause':
            yield from _informative(b[3])
        elif b[0] in ('note', 'example'):
            yield b[1]
        elif b[0] == 'box':
            yield from _texts(b[2])


def statistics(d, r):
    """The automatic annex: charts derived from the document itself, introducing nothing it does not contain."""
    clauses = d['clauses']
    words = [sum(len(t.split()) for t in _texts(items)) for _, _, items in clauses]
    labels = [f'{n} {t}' if len(t) < 26 else f'{n} {t[:24]}\u2026' for n, t, _ in clauses]
    out = ['The figures in this annex are derived from this document. They introduce no data that this document does not '
           'contain, and are provided for readers who prefer its content in graphical form. Where a figure and the clause it '
           'summarizes differ, the clause applies, including where the figure is more recent.']
    out.append(('chart', 'hbar', 'Distribution of text by clause (words)', 'col',
                {'labels': labels, 'values': words, 'xtitle': 'Words'}))
    if r.reqs:
        methods = {}
        for _, _, v in r.reqs:
            methods[v] = methods.get(v, 0) + 1
        ms = sorted(methods, key=lambda k: -methods[k])
        out.append(('chart', 'bar', 'Requirements of this document by method of verification', 'col',
                    {'labels': [m.replace(' of ', ' of\n') if len(m) > 12 else m for m in ms], 'values': [methods[m] for m in ms],
                     'ytitle': 'Requirements'}))
    revs = d.get('revisions', [])[1:]
    xs, ys = [], []
    for row in revs:
        try:
            y = int(str(row[1])[:4]); v = float('.'.join(str(row[0]).split('.')[:2]))
        except ValueError:
            continue
        xs.append(y); ys.append(v)
    if len(xs) > 1:
        out.append(('chart', 'line', 'Revision of this document against year of issue', 'col',
                    {'x': xs, 'series': [('revision', ys)], 'step': True, 'ytitle': 'Revision', 'xtitle': 'Year of issue',
                     'xticks': sorted(set(xs)), 'ymax': max(5, math.ceil(max(ys))), 'ystep': 1}))
    allt = [' '.join(_texts(items)) for _, _, items in clauses]
    codes = [c for c in DOC_CODES if c != d['id'] and any(c in t for t in allt)]
    if codes:
        M = [[t.count(c) for c in codes] for t in allt]
        keep = [i for i, row in enumerate(M) if any(row)]
        out.append(('chart', 'heat', 'Citations of other documents by clause', 'col',
                    {'rows': [clauses[i][0] for i in keep], 'cols': codes, 'values': [M[i] for i in keep], 'label_width': 22,
                     'legend': 'Number of citations. Citations of this document are not shown.'}))
    inf = sum(len(t.split()) for _, _, items in clauses for t in _informative(items))
    inf += sum(sum(len(t.split()) for t in _texts(items)) for _, k, _, items in d.get('annexes', []) if k == 'informative')
    norm = sum(words) - sum(len(t.split()) for _, _, items in clauses for t in _informative(items))
    norm += sum(sum(len(t.split()) for t in _texts(items)) for _, k, _, items in d.get('annexes', []) if k == 'normative')
    out.append(('chart', 'donut', 'Normative and informative text (words)', 'col',
                {'labels': ['Normative', 'Informative'], 'values': [norm, inf], 'center': f'{norm + inf:,}'}))
    out.append(('note', 'The counts exclude this annex, which would otherwise be counted in itself.'))
    out.append(('note', 'Error bars are omitted. No figure in this annex is a measurement, and none has an '
                'uncertainty other than that of counting.'))
    out.append(('note', 'Proportions are given to the nearest whole percent, which is more precision than the '
                'classification of text as normative or informative supports.'))
    return out


def memo_head(r, d):
    m = d['memo']
    rows = [['TO', m.get('to', '')], ['FROM', m.get('from', '')], ['COPY', m.get('copy', '')],
            ['DATE', d['date']], ['SUBJECT', m.get('subject', d['title'])], ['FILE', m.get('file', f"DHLAB-{d['id']}")],
            ['REFERENCE', f"DHLAB-{d['id']}, revision {d['rev']}"], ['STATUS', d.get('status', '')]]
    lab = ParagraphStyle('ml', parent=ST['small'], fontName='SerifSemi', textColor=HINK, fontSize=7.6)
    val = ParagraphStyle('mv', parent=ST['small'], fontName='Serif', textColor=INK, fontSize=8.6, leading=11)
    tb = Table([[Paragraph(a, lab), Paragraph(inline(b), val)] for a, b in rows], colWidths=[72, TW - 36 - 72])
    tb.setStyle(TableStyle([('LINEBELOW', (0, 0), (-1, -1), 0.3, colors.HexColor('#c9c2ad')), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                            ('LEFTPADDING', (0, 0), (-1, -1), 0), ('TOPPADDING', (0, 0), (-1, -1), 2.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 2.5)]))
    title = ParagraphStyle('mt', parent=ST['front_h'], fontName='SerifSemi', textColor=HINK, fontSize=15, leading=19)
    kind = ParagraphStyle('mk', parent=ST['small'], fontName='SerifSemi', textColor=HINK, fontSize=8, spaceAfter=6)
    for k in ('body', 'bodyL', 'note', 'example', 'item'):
        ST[k + '_memo'] = ST[k]
    from svglib.svglib import svg2rlg
    mark = svg2rlg(str(ROOT / 'public' / 'heritage-mark.svg')); sc = 34 / mark.height
    mark.scale(sc, sc); mark.width, mark.height = mark.width * sc, 34
    stamp = ParagraphStyle('ms', parent=ST['small'], fontName='SerifSemi', textColor=HINK, fontSize=7.4, leading=9,
                           alignment=TA_RIGHT)
    head = Table([[[Paragraph('INTERNAL MEMORANDUM', kind), Paragraph(escape(d['title']), title)],
                   [mark, Paragraph('THE DATA HAVEN LAB<br/>Historical and retained records', stamp)]]],
                 colWidths=[TW - 36 - 150, 150])
    head.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('ALIGN', (1, 0), (1, 0), 'RIGHT'),
                              ('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0)]))
    return [head, tb, Spacer(1, 14)]
