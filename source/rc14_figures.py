"""RC14 reference-family figures.

The four families no longer share one kind of picture. A portfolio of four similar enclosures read as a
hardware catalogue; now each family is shown the way its own reference describes it, in one visual grammar
(navy field, drafting grid, steel line work, signal green for the distinction the family exists to keep,
the same title strip and sheet reference):

  RC-100  reference drawing   orthographic views of the RC-110 arrangement, dimensions deliberately omitted
  RC-200  boundary diagram    original boundary, its extension, and the relationships that cross between them
  RC-300  render              kept: the one physical visualization, interrogated on its own page
  RC-400  context map         one arrangement in three contexts; the common relationship belongs to none of them

write_family_figures() writes the SVGs to public/; family_img(n) returns the <img> for a family.
"""
from html import escape
from pathlib import Path

PUBLIC = Path(__file__).resolve().parents[1] / 'public'
FONT = "Archivo, 'Helvetica Neue', Arial, sans-serif"
NAVY_950, NAVY_900, NAVY_800, NAVY_700 = '#070e14', '#101c25', '#1a2b37', '#2f4a5c'
STEEL_200, STEEL_300, STEEL_400, STEEL_500 = '#cbd6dc', '#a9bcc7', '#8ca8b8', '#7893a4'
SIGNAL_300, SIGNAL_400 = '#b6d47b', '#9fc25a'
W, H = 724, 543

FAMILY = {
    '100': ('rc-100-figure.svg', 'Reference drawing of the RC-110 arrangement in plan, front and side views, with dimension lines but no dimensions',
            'Reference drawing, RC-110 primary arrangement. Dimensions are omitted: they belong to the realization.'),
    '200': ('rc-200-figure.svg', 'Boundary diagram: an original boundary of seven elements, a dashed extension of five, and three relationships crossing an interface between them',
            'Boundary diagram. The original boundary (solid), its extension (dashed) and the relationships that cross between them.'),
    '300': ('rc-300-render.webp', 'Generalized RC-300 assembly',
            'Representative family visualization; arrangement varies by realization.'),
    '400': ('rc-400-figure.svg', 'Context map: three overlapping contexts, each with its own elements, and one relationship running through all three',
            'Context map. One arrangement in three independently characterized contexts; the common relationship is recorded in none of them alone.'),
}


def family_img(n, lazy=True):
    src, alt, _ = FAMILY[n]
    return f'<img src="/assets/{src}" alt="{escape(alt)}" width="{W}" height="{H}"{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}>'


def family_src(n):
    return FAMILY[n][0]


def family_caption(n):
    return FAMILY[n][2]


# --------------------------------------------------------------------------- shared frame
def frame(title, sheet, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">'
            f'<defs><pattern id="g" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M18 0H0V18" fill="none" stroke="{STEEL_500}" stroke-opacity=".11"/></pattern>'
            f'<marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L7 4 L0 7" fill="none" stroke="{STEEL_300}" stroke-width="1.1"/></marker></defs>'
            f'<rect width="{W}" height="{H}" fill="{NAVY_900}"/><rect width="{W}" height="{H}" fill="url(#g)"/>'
            f'<rect x="12.5" y="12.5" width="{W - 25}" height="{H - 25}" fill="none" stroke="{STEEL_500}" stroke-opacity=".45"/>'
            f'<g font-family="{FONT}" font-size="10.5" letter-spacing=".08em" fill="{STEEL_400}">'
            f'<text x="28" y="36">{escape(title)}</text><text x="{W - 28}" y="{H - 24}" text-anchor="end">{escape(sheet)}</text></g>'
            f'{body}</svg>')


def t(x, y, s, size=11, fill=STEEL_300, anchor='start', weight=400, extra=''):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"{extra}>{escape(s)}</text>'


# --------------------------------------------------------------------------- RC-100: reference drawing
def rc100():
    o = []
    L = f'stroke="{STEEL_200}" stroke-width="1.3" fill="none"'
    thin = f'stroke="{STEEL_400}" stroke-width=".8" fill="none"'
    centre = f'stroke="{STEEL_500}" stroke-width=".7" stroke-dasharray="14 3 2 3" fill="none"'
    proj = f'stroke="{STEEL_500}" stroke-width=".6" stroke-dasharray="3 4" stroke-opacity=".8" fill="none"'
    # plan view (top), front elevation (below), side elevation (right): third-angle layout
    px, py, pw, pd = 92, 92, 300, 176
    c = 14  # chamfer
    o.append(f'<path d="M{px + c} {py} H{px + pw - c} L{px + pw} {py + c} V{py + pd - c} L{px + pw - c} {py + pd} H{px + c} L{px} {py + pd - c} V{py + c} Z" {L}/>')
    o.append(f'<rect x="{px + 22}" y="{py + 18}" width="{pw - 44}" height="{pd - 36}" rx="6" {thin}/>')
    for sx, sy in ((px + 22, py + 18), (px + pw - 22, py + 18), (px + 22, py + pd - 18), (px + pw - 22, py + pd - 18)):
        o.append(f'<circle cx="{sx}" cy="{sy}" r="4.2" {thin}/><path d="M{sx - 2.6} {sy} h5.2 M{sx} {sy - 2.6} v5.2" stroke="{STEEL_400}" stroke-width=".6"/>')
    o.append(f'<path d="M{px + pw / 2} {py - 16} V{py + pd + 16} M{px - 16} {py + pd / 2} H{px + pw + 16}" {centre}/>')
    # front elevation
    fy, fh = py + pd + 46, 64
    o.append(f'<path d="M{px} {fy} H{px + pw} V{fy + fh} H{px} Z" {L}/>')
    o.append(f'<path d="M{px + c} {fy} V{fy + fh} M{px + pw - c} {fy} V{fy + fh}" {thin}/>')
    for i in range(9):
        o.append(f'<path d="M{px + 26 + i * 7} {fy + 18} v28" stroke="{STEEL_400}" stroke-width="2.2" stroke-linecap="round" stroke-opacity=".75"/>')
    o.append(f'<circle cx="{px + pw - 34}" cy="{fy + fh / 2}" r="3.6" fill="{SIGNAL_300}"/>')
    for fx in (px + 26, px + pw - 46):
        o.append(f'<rect x="{fx}" y="{fy + fh}" width="20" height="7" {thin}/>')
    o.append(f'<path d="M{px} {py + pd} V{fy} M{px + pw} {py + pd} V{fy}" {proj}/>')
    # side elevation
    sx0 = px + pw + 56
    o.append(f'<path d="M{sx0} {fy} H{sx0 + pd} V{fy + fh} H{sx0} Z" {L}/>')
    for i in range(6):
        o.append(f'<path d="M{sx0 + 30 + i * 22} {fy + 20} h12" stroke="{STEEL_400}" stroke-width="2.2" stroke-linecap="round" stroke-opacity=".75"/>')
        o.append(f'<path d="M{sx0 + 30 + i * 22} {fy + 32} h12" stroke="{STEEL_400}" stroke-width="2.2" stroke-linecap="round" stroke-opacity=".75"/>')
    o.append(f'<path d="M{px + pw} {fy} H{sx0} M{px + pw} {fy + fh} H{sx0}" {proj}/>')
    # dimension lines without values
    def dim(x1, y1, x2, y2, lab, lx, ly, anchor='middle'):
        o.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{STEEL_300}" stroke-width=".8" marker-start="url(#ar)" marker-end="url(#ar)"/>')
        o.append(t(lx, ly, lab, 11, SIGNAL_300, anchor, 600))
    o.append(f'<path d="M{px} {py - 8} V{py - 34} M{px + pw} {py - 8} V{py - 34}" {thin}/>')
    dim(px + 2, py - 26, px + pw - 2, py - 26, 'A', px + pw / 2, py - 32)
    o.append(f'<path d="M{px - 8} {py} H{px - 36} M{px - 8} {py + pd} H{px - 36}" {thin}/>')
    dim(px - 28, py + 2, px - 28, py + pd - 2, 'B', px - 40, py + pd / 2 + 4, 'end')
    o.append(f'<path d="M{sx0 + pd + 8} {fy} H{sx0 + pd + 34} M{sx0 + pd + 8} {fy + fh} H{sx0 + pd + 34}" {thin}/>')
    dim(sx0 + pd + 26, fy + 2, sx0 + pd + 26, fy + fh - 2, 'C', sx0 + pd + 40, fy + fh / 2 + 4, 'start')
    # view labels
    o.append(t(px + 10, py + pd + 26, 'PLAN', 9.5, STEEL_400, extra=' letter-spacing=".14em"'))
    o.append(t(px, fy + fh + 30, 'FRONT', 9.5, STEEL_400, extra=' letter-spacing=".14em"'))
    o.append(t(sx0, fy + fh + 30, 'SIDE', 9.5, STEEL_400, extra=' letter-spacing=".14em"'))
    # notes and title block
    o.append(t(sx0, py + 6, 'NOTES', 9.5, STEEL_400, extra=' letter-spacing=".14em"'))
    for i, line in enumerate(['1. Dimensions A–C are set by the realization', '    and are not part of this reference.', '2. Relationship to the substrate: direct (FS-1).', '3. Single defined boundary.']):
        o.append(t(sx0, py + 26 + i * 17, line, 10.5, STEEL_200))
    bx, by, bw, bh = W - 28 - 262, H - 46 - 74, 262, 74
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{NAVY_950}" fill-opacity=".55" stroke="{STEEL_500}" stroke-width=".8"/>')
    o.append(f'<path d="M{bx} {by + 30} H{bx + bw} M{bx + 150} {by + 30} V{by + bh} M{bx + 150} {by + 52} H{bx + bw}" stroke="{STEEL_500}" stroke-width=".8"/>')
    o.append(t(bx + 10, by + 20, 'DHLAB-RC-110 · Reference drawing', 11.5, STEEL_200, weight=600))
    o.append(t(bx + 10, by + 48, 'Generation 04', 10, STEEL_400))
    o.append(t(bx + 10, by + 64, 'Revision 2.3', 10, STEEL_400))
    o.append(t(bx + 160, by + 45, 'Scale  n/a', 10, STEEL_400))
    o.append(t(bx + 160, by + 67, 'Sheet  1 of 1', 10, STEEL_400))
    return frame('RC-100 / REFERENCE DRAWING', 'GEN 04 / RC-110 / REV 2.3', ''.join(o), FAMILY['100'][1])


# --------------------------------------------------------------------------- RC-200: boundary diagram
def rc200():
    o = []
    left = {'a': (118, 168), 'b': (196, 128), 'c': (178, 238), 'd': (262, 196), 'e': (128, 318), 'f': (236, 334), 'g': (304, 270)}
    right = {'p': (452, 190), 'q': (540, 150), 'r': (520, 262), 's': (612, 228), 't': (574, 344)}
    inner_l = [('a', 'b'), ('a', 'c'), ('b', 'd'), ('c', 'd'), ('c', 'e'), ('e', 'f'), ('f', 'g'), ('d', 'g'), ('c', 'f')]
    inner_r = [('p', 'q'), ('p', 'r'), ('q', 's'), ('r', 's'), ('r', 't'), ('s', 't')]
    cross = [('d', 'p'), ('g', 'r'), ('g', 't')]
    pos = {**left, **right}
    o.append(f'<rect x="78" y="92" width="276" height="292" rx="26" fill="{NAVY_800}" fill-opacity=".55" stroke="{STEEL_300}" stroke-width="1.4"/>')
    o.append(f'<rect x="414" y="108" width="246" height="276" rx="26" fill="{NAVY_800}" fill-opacity=".3" stroke="{SIGNAL_300}" stroke-width="1.4" stroke-dasharray="7 5"/>')
    o.append(f'<rect x="372" y="168" width="24" height="150" rx="4" fill="{NAVY_950}" stroke="{STEEL_400}" stroke-width=".9"/>')
    o.append(t(384, 160, 'IF-R', 10.5, STEEL_200, 'middle', 600))
    for a, b in inner_l + inner_r:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        o.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{STEEL_400}" stroke-width="1.1" stroke-opacity=".8"/>')
    for a, b in cross:
        (x1, y1), (x2, y2) = pos[a], pos[b]
        o.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{SIGNAL_300}" stroke-width="1.8"/>')
    # an inherited dependency: the extension relies on something inside the original boundary
    o.append(f'<path d="M128 318 C 104 486, 604 486, 574 344" fill="none" stroke="{STEEL_300}" stroke-width="1.1" stroke-dasharray="4 4"/>')
    for k, (x, y) in pos.items():
        fill = NAVY_950
        o.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{fill}" stroke="{STEEL_200 if k in left else SIGNAL_300}" stroke-width="1.5"/>')
    o.append(f'<circle cx="128" cy="318" r="14" fill="none" stroke="{STEEL_300}" stroke-width=".8" stroke-dasharray="2 3"/>')
    o.append(t(92, 82, 'B1 · original boundary', 12, STEEL_200, weight=600))
    o.append(t(428, 98, 'B1′ · extension', 12, SIGNAL_300, weight=600))
    o.append(t(428, 402, 'Maintained separately', 10.5, STEEL_400))
    o.append(t(338, 402, 'Recorded before the extension', 10.5, STEEL_400, 'end'))
    o.append(t(352, 470, 'inherited dependency', 10.5, STEEL_300, 'middle'))
    ly = 500
    o.append(f'<path d="M30 {ly} h28" stroke="{STEEL_400}" stroke-width="1.1"/>' + t(66, ly + 4, 'relationship', 10.5, STEEL_400))
    o.append(f'<path d="M168 {ly} h28" stroke="{SIGNAL_300}" stroke-width="1.8"/>' + t(204, ly + 4, 'crossing relationship, recorded at the interface', 10.5, STEEL_400))
    o.append(f'<path d="M30 {ly + 22} h28" stroke="{STEEL_300}" stroke-width="1.1" stroke-dasharray="4 4"/>' + t(66, ly + 26, 'dependency inherited by the extension', 10.5, STEEL_400))
    return frame('RC-200 / BOUNDARY DIAGRAM', 'GEN 04 / RC-210 / REV 3.1', ''.join(o), FAMILY['200'][1])


# --------------------------------------------------------------------------- RC-400: context map
def rc400():
    o = []
    o.append('<g transform="translate(-66 0)">')
    ctx = [(270, 222, 'Context A', 'OE-B'), (446, 222, 'Context B', 'OE-C'), (358, 360, 'Context C', 'OE-X')]
    R = 128
    for cx, cy, name, oe in ctx:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{STEEL_500}" fill-opacity=".09" stroke="{STEEL_300}" stroke-width="1.2"/>')
    o.append(t(186, 106, 'Context A · OE-B', 12, STEEL_200, weight=600))
    o.append(t(530, 106, 'Context B · OE-C', 12, STEEL_200, 'end', 600))
    o.append(t(358, 512, 'Context C · OE-X', 12, STEEL_200, 'middle', 600))
    # each context's own elements and relationships
    groups = [[(196, 186), (238, 150), (214, 248), (268, 206)], [(486, 150), (520, 196), (470, 236), (432, 176)], [(318, 412), (360, 446), (402, 410), (358, 384)]]
    edges = [[(0, 1), (0, 2), (1, 3), (2, 3)], [(0, 1), (1, 2), (2, 3), (3, 0)], [(0, 1), (1, 2), (2, 3), (3, 0), (0, 3)]]
    for g, es in zip(groups, edges):
        for a, b in es:
            (x1, y1), (x2, y2) = g[a], g[b]
            o.append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{STEEL_400}" stroke-width="1.1" stroke-opacity=".8"/>')
        for x, y in g:
            o.append(f'<circle cx="{x}" cy="{y}" r="7.5" fill="{NAVY_950}" stroke="{STEEL_200}" stroke-width="1.3"/>')
    # the common relationship: anchored in one element of each context, running through the shared region
    anchors = [groups[0][3], groups[1][2], groups[2][3]]
    (ax, ay), (bx, by), (cx, cy) = anchors
    o.append(f'<path d="M{ax} {ay} Q 358 236 {bx} {by} Q 392 318 {cx} {cy} Q 318 318 {ax} {ay} Z" fill="{SIGNAL_300}" fill-opacity=".08" stroke="{SIGNAL_300}" stroke-width="1.9"/>')
    for x, y in anchors:
        o.append(f'<circle cx="{x}" cy="{y}" r="8.5" fill="{NAVY_950}" stroke="{SIGNAL_300}" stroke-width="1.9"/>')
    o.append(f'<path d="M362 300 L 612 300" stroke="{STEEL_400}" stroke-width=".8"/>')
    o.append('</g>')
    o.append(t(552, 296, 'R-common', 12, SIGNAL_300, weight=600))
    o.append(t(552, 314, 'held in all three,', 10.5, STEEL_300))
    o.append(t(552, 329, 'recorded in none alone', 10.5, STEEL_300))
    o.append(t(552, 354, 'RC-410 · common', 10.5, STEEL_400))
    o.append(t(552, 369, 'cross-context reference', 10.5, STEEL_400))
    return frame('RC-400 / CONTEXT MAP', 'GEN 04 / RC-410 / REV 1.8', ''.join(o), FAMILY['400'][1])


def write_family_figures():
    for n, fn in (('100', rc100), ('200', rc200), ('400', rc400)):
        (PUBLIC / FAMILY[n][0]).write_text(fn())
