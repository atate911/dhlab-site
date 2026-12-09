"""Technical figures for the Data Haven Labs publications (vector, house style).

Each function takes the width it is placed at (one column or the full text width) and returns a ReportLab Drawing laid
out for that width, with type at a fixed, legible size. Keys are listed in internal/technical-briefs.md.
"""
import math
from pathlib import Path

import numpy as np
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon, PolyLine, Group, Circle, Image as RLImage
from reportlab.graphics.charts.lineplots import LinePlot
from reportlab.lib import colors
from reportlab.pdfbase.pdfmetrics import stringWidth

ROOT = Path(__file__).resolve().parents[1]
NAVY = colors.HexColor('#101c25'); STEEL = colors.HexColor('#526f80'); RULE = colors.HexColor('#b6c4cb')
LIGHT = colors.HexColor('#e9eef0'); MID = colors.HexColor('#cdd8de'); GREEN = colors.HexColor('#b6d47b')
INK = colors.HexColor('#1b2a33'); WHITE = colors.white
F, FM, FT = 'Sans', 'SansMed', 'SansTitle'


def _t(x, y, s, size=6.4, font=F, color=INK, anchor='start'):
    return String(x, y, s, fontName=font, fontSize=size, fillColor=color, textAnchor=anchor)


def _box(x, y, w, h, label, sub=None, fill=LIGHT, stroke=STEEL, font=FM, size=6.6, color=NAVY, dash=None):
    g = Group(Rect(x, y, w, h, fillColor=fill, strokeColor=stroke, strokeWidth=0.6, strokeDashArray=dash))
    if sub:
        g.add(_t(x + w / 2, y + h / 2 + 1.2, label, size, font, color, 'middle'))
        g.add(_t(x + w / 2, y + h / 2 - size + 0.6, sub, size - 1.3, F, STEEL, 'middle'))
    else:
        g.add(_t(x + w / 2, y + h / 2 - size * 0.34, label, size, font, color, 'middle'))
    return g


def _arrow(x1, y1, x2, y2, color=STEEL, width=0.6, dash=None, head=4.2):
    g = Group(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=width, strokeDashArray=dash))
    a = math.atan2(y2 - y1, x2 - x1)
    p = [x2, y2, x2 - head * math.cos(a - 0.38), y2 - head * math.sin(a - 0.38),
         x2 - head * math.cos(a + 0.38), y2 - head * math.sin(a + 0.38)]
    g.add(Polygon(p, fillColor=color, strokeColor=color, strokeWidth=0.3))
    return g


def _frame(d, w, h):
    d.add(Rect(0, 0, w, h, fillColor=None, strokeColor=RULE, strokeWidth=0.4))


# ------------------------------------------------------------------------------------------------- documents
def doc_relationships(w):
    h = w * (0.78 if w < 300 else 0.5)
    d = Drawing(w, h); _frame(d, w, h)
    cx, cy, rx, ry = w / 2, h * 0.54, w * 0.36, h * 0.34
    nodes = ['AR-001', 'CTR-004', 'RC-002', 'MD-017', 'MD-025', 'STD-410', 'STD-310', 'STD-210']
    bw, bh = min(56, w * 0.17), 15
    pos = {}
    for i, n in enumerate(nodes):
        a = math.pi / 2 - i * 2 * math.pi / len(nodes)
        pos[n] = (cx + rx * math.cos(a), cy + ry * math.sin(a))
    ax, ay = pos['AR-001']
    for n in nodes[1:]:
        x, y = pos[n]
        dx, dy = ax - x, ay - y; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; ox, oy = -uy * 2.4, ux * 2.4
        d.add(_arrow(x + ux * 12 + ox, y + uy * 9 + oy, ax - ux * 12 + ox, ay - uy * 9 + oy, STEEL, 0.6))
        d.add(_arrow(ax - ux * 12 - ox, ay - uy * 9 - oy, x + ux * 12 - ox, y + uy * 9 - oy, NAVY, 0.5, dash=(2, 1.6)))
    for n in nodes:
        x, y = pos[n]
        d.add(_box(x - bw / 2, y - bh / 2, bw, bh, 'DHLAB-' + n if w > 300 else n,
                   fill=GREEN if n == 'AR-001' else LIGHT, size=6.2))
    ly = 10
    d.add(_arrow(10, ly, 34, ly, STEEL)); d.add(_t(38, ly - 2.2, 'takes as interpretive basis', 6))
    x2 = w * 0.52
    d.add(_arrow(x2, ly, x2 + 24, ly, NAVY, 0.5, dash=(2, 1.6))); d.add(_t(x2 + 28, ly - 2.2, 'normative reference', 6))
    return d


def layer_model(w):
    rows = [('AE', 'Application Environment', 'Uses, users and conditions the arrangement serves'),
            ('ARL', 'Adaptive Realization Layer', 'Change of arrangement vs. change of circumstance'),
            ('SCL', 'Systems Continuity Layer', 'What a comparison preserves: C0 to C3'),
            ('RIC', 'Relational Integration Core', 'Relationships recorded apart from elements'),
            ('FS', 'Foundational substrate', 'Physical, logical or both (FS-1 to FS-3, FS-X)')]
    bh, gap = 22, 13
    h = len(rows) * bh + (len(rows) - 1) * gap + 22
    d = Drawing(w, h)
    wide = w > 320
    barw = w * (0.62 if wide else 0.78)
    for i, (code, name, desc) in enumerate(rows):
        y = h - 10 - (i + 1) * bh - i * gap
        d.add(Rect(0, y, barw, bh, fillColor=GREEN if code == 'SCL' else LIGHT, strokeColor=STEEL, strokeWidth=0.6))
        d.add(_t(6, y + bh / 2 - 2.3, code, 7, FT, NAVY))
        d.add(_t(34, y + bh / 2 - 2.3, name, 6.6, F, INK))
        if wide:
            d.add(_t(barw + 10, y + bh / 2 - 2.2, desc, 6.2, F, STEEL))
        if i < len(rows) - 1:
            yi = y - gap / 2
            d.add(Line(barw * 0.5, y, barw * 0.5, y - gap, strokeColor=STEEL, strokeWidth=0.6))
            d.add(Circle(barw * 0.5, yi, 2.2, fillColor=WHITE, strokeColor=NAVY, strokeWidth=0.6))
            d.add(_t(barw * 0.5 + 6, yi - 2.2, ['IF-A', 'IF-C', 'IF-R', 'IF-S'][i], 5.8, FM, NAVY))
    return d


def continuity_matrix(w):
    labels = ['C0', 'C1', 'C2', 'C3']
    n = 5; cell = min((w - 8) / n, 34)
    gw = cell * n; ox = (w - gw) / 2
    h = gw + 34
    d = Drawing(w, h)
    top = h - 6
    for r in range(n):
        for c in range(n):
            x, y = ox + c * cell, top - (r + 1) * cell
            head = r == 0 or c == 0
            fill = LIGHT if head else (MID if r == c else WHITE)
            d.add(Rect(x, y, cell, cell, fillColor=fill, strokeColor=RULE, strokeWidth=0.4))
            if r == 0 and c > 0:
                d.add(_t(x + cell / 2, y + cell / 2 - 2.4, labels[c - 1], 7, FM, NAVY, 'middle'))
            elif c == 0 and r > 0:
                d.add(_t(x + cell / 2, y + cell / 2 - 2.4, labels[r - 1], 7, FM, NAVY, 'middle'))
            elif r > 0 and c > 0:
                d.add(_t(x + cell / 2, y + cell / 2 - 2.4, '—' if r == c else 'I', 7, F if r == c else FM, STEEL if r == c else NAVY, 'middle'))
    d.add(_t(ox, 14, 'I  the outcome at the row level does not', 6, F, STEEL))
    d.add(_t(ox + 7, 6, 'determine the outcome at the column level', 6, F, STEEL))
    return d


def env_matrix(w):
    g = min(w - 70, 190); h = g + 66
    d = Drawing(w, h)
    ox, oy = (w - g) / 2 + 12, 30
    c = g / 2
    cells = [('OE-A', 0, 0), ('OE-B', 1, 0), ('OE-C', 0, 1), ('OE-D', 1, 1)]
    d.add(Rect(ox - 8, oy - 8, g + 16, g + 16, fillColor=None, strokeColor=NAVY, strokeWidth=0.6, strokeDashArray=(2.5, 2)))
    for name, i, j in cells:
        d.add(Rect(ox + i * c, oy + j * c, c, c, fillColor=GREEN if name == 'OE-D' else LIGHT, strokeColor=STEEL, strokeWidth=0.6))
        d.add(_t(ox + i * c + c / 2, oy + j * c + c / 2 - 2.6, name, 8, FT, NAVY, 'middle'))
    d.add(_t(ox + c / 2, oy - 18, 'limited', 6, F, STEEL, 'middle')); d.add(_t(ox + 1.5 * c, oy - 18, 'extended', 6, F, STEEL, 'middle'))
    d.add(_t(ox + g / 2, oy - 27, 'Structural variability', 6.4, FM, NAVY, 'middle'))
    for k, lab in enumerate(['limited', 'extended']):
        s = _t(0, 0, lab, 6, F, STEEL, 'middle'); gg = Group(s); gg.translate(ox - 16, oy + c / 2 + k * c); gg.rotate(90); d.add(gg)
    s = _t(0, 0, 'Contextual variability', 6.4, FM, NAVY, 'middle'); gg = Group(s); gg.translate(ox - 25, oy + g / 2); gg.rotate(90); d.add(gg)
    d.add(_t(ox - 8, oy + g + 22, 'OE-X (dashed boundary): a single pair of determinations', 5.8, F, NAVY))
    d.add(_t(ox - 8, oy + g + 14, 'is not yet appropriate. It is not a fifth class.', 5.8, F, STEEL))
    return d


def evidence_states(w):
    h = 104
    d = Drawing(w, h)
    names = [('E0', 'Uncharacterized'), ('E1', 'Characterized'), ('E2', 'Assessed'), ('E3', 'Reconciled'), ('E4', 'Established')]
    n = len(names); bw = min(44, (w - 10) / n - 6); step = (w - bw) / (n - 1)
    ytop = 70
    xs = []
    for i, (c, nm) in enumerate(names):
        x = i * step; xs.append(x)
        d.add(_box(x, ytop, bw, 22, c, nm if w > 300 else None, fill=GREEN if c == 'E4' else LIGHT, size=7))
        if i:
            d.add(_arrow(xs[i - 1] + bw + 1, ytop + 11, x - 1, ytop + 11))
    rx = w / 2 - bw / 2
    d.add(_box(rx, 14, bw, 22, 'ER', 'Under reconsideration' if w > 300 else None, fill=WHITE, size=7, dash=(2, 1.5)))
    for i in (1, 2, 3, 4):
        d.add(_arrow(xs[i] + bw / 2, ytop - 1, rx + bw / 2 + (i - 2.5) * 5, 37, NAVY, 0.45, dash=(1.6, 1.4), head=3.4))
    d.add(_arrow(rx, 25, xs[1] + bw / 2 - 6, ytop - 1, STEEL, 0.6))
    d.add(_t(rx - 4, 6, 're-characterization returns to E1', 5.8, F, STEEL, 'end'))
    if w <= 300:
        d.add(_t(0, 99, 'E0 uncharacterized · E1 characterized · E2 assessed · E3 reconciled · E4 established', 5.2, F, STEEL))
    return d


def family_coverage(w):
    fams = [('RC-100', 0, 1), ('RC-200', 1, 2), ('RC-300', 1, 3), ('RC-400', None, None)]
    lab = 40; gw = w - lab - 6; cw = gw / 4; rh = 17
    h = len(fams) * (rh + 6) + 28
    d = Drawing(w, h)
    top = h - 16
    for k, c in enumerate(['C0', 'C1', 'C2', 'C3']):
        d.add(_t(lab + k * cw + cw / 2, top + 4, c, 6.8, FM, NAVY, 'middle'))
        d.add(Line(lab + k * cw, 6, lab + k * cw, top, strokeColor=RULE, strokeWidth=0.3))
    d.add(Line(lab + 4 * cw, 6, lab + 4 * cw, top, strokeColor=RULE, strokeWidth=0.3))
    for i, (f, a, b) in enumerate(fams):
        y = top - (i + 1) * (rh + 6) + 3
        d.add(_t(0, y + rh / 2 - 2.3, f, 6.8, FM, NAVY))
        if a is None:
            d.add(Rect(lab + 2, y, 4 * cw - 4, rh, fillColor=WHITE, strokeColor=STEEL, strokeWidth=0.5, strokeDashArray=(2, 1.6)))
            d.add(_t(lab + 2 * cw, y + rh / 2 - 2.2, 'context-dependent', 6.2, F, STEEL, 'middle'))
        else:
            d.add(Rect(lab + a * cw + 2, y, (b - a + 1) * cw - 4, rh, fillColor=GREEN if f == 'RC-300' else LIGHT, strokeColor=STEEL, strokeWidth=0.5))
    return d


def maturity_profile(w, a=6, c=4, r=2):
    levels = ['Antecedent', 'Formulated', 'Defined', 'Integrated', 'Configured', 'Evaluated', 'Realized', 'Sustained']
    lab = 62; h = 156; base = 30; top = h - 12; step = (top - base) / 7
    d = Drawing(w, h)
    for k, nm in enumerate(levels):
        y = base + k * step
        d.add(Line(lab, y, w - 4, y, strokeColor=RULE, strokeWidth=0.3))
        d.add(_t(lab - 4, y - 2, f'{k}  {nm}', 5.8, F, STEEL, 'end'))
    names = [('Architectural', a), ('Configuration', c), ('Realization', r)]
    gw = w - lab - 8; bw = min(34, gw / 5)
    for i, (nm, v) in enumerate(names):
        x = lab + gw * (i + 0.5) / 3 - bw / 2 + 4
        d.add(Rect(x, base, bw, v * step, fillColor=GREEN if i == 0 else LIGHT, strokeColor=STEEL, strokeWidth=0.6))
        d.add(_t(x + bw / 2, base + v * step + 3, str(v), 7, FT, NAVY, 'middle'))
        d.add(_t(x + bw / 2, base - 10, nm, 6, FM, NAVY, 'middle'))
    y4 = base + 4 * step
    d.add(Line(lab, y4, w - 4, y4, strokeColor=NAVY, strokeWidth=0.6, strokeDashArray=(3, 2)))
    d.add(_t(lab - 56, 2, f'RMC[{a}:{c}:{r}]', 6.4, FM, NAVY))
    d.add(_t(w - 4, 2, f'dashed: mean of the designations ({(a + c + r) / 3:g}), which is not a maturity', 5.4, F, STEEL, 'end'))
    return d


def assessment_flow(w):
    steps = ['1  State the boundary', '2  State the resolution', '3  Select the continuity level',
             '4  Identify material characteristics', '5  Establish the basis of comparison', None,
             '6  Compare and record the finding', '7  Assign the evidence state']
    bw = min(w * 0.68, 190); bh = 17; gap = 9
    h = (len(steps)) * (bh + gap) + 24
    d = Drawing(w, h)
    x = (w - bw) / 2 - 14; y = h - 8 - bh
    ys = []
    for s in steps:
        if s is None:
            dh = 26; cx = x + bw / 2; cy = y + bh - dh / 2
            d.add(Polygon([cx, cy + dh / 2, cx + bw / 2, cy, cx, cy - dh / 2, cx - bw / 2, cy], fillColor=WHITE, strokeColor=NAVY, strokeWidth=0.6))
            d.add(_t(cx, cy + 0.5, 'Basis unchanged since the', 5.8, FM, NAVY, 'middle'))
            d.add(_t(cx, cy - 6.2, 'previous assessment?', 5.8, FM, NAVY, 'middle'))
            ys.append(('dia', cy, dh)); y -= dh + gap - (bh - dh) * 0
        else:
            d.add(_box(x, y, bw, bh, s, fill=GREEN if s.startswith('7') else LIGHT, size=6.2, font=F, color=INK))
            ys.append(('box', y, bh)); y -= bh + gap
    for i in range(len(ys) - 1):
        k, yy, hh = ys[i]
        k2, yy2, hh2 = ys[i + 1]
        y_from = yy if k == 'box' else yy - hh / 2
        y_to = (yy2 + hh2) if k2 == 'box' else yy2 + hh2 / 2
        d.add(_arrow(x + bw / 2, y_from, x + bw / 2, y_to + 0.5, STEEL, 0.6, head=3.4))
    # "no" loop back to step 5, and the outer loop from 7 to 1
    _, cy, dh = ys[5]; _, y5, _ = ys[4]
    rx = x + bw + 12
    d.add(PolyLine([x + bw, cy, rx, cy, rx, y5 + bh / 2], strokeColor=NAVY, strokeWidth=0.6))
    d.add(_arrow(rx, y5 + bh / 2, x + bw + 1, y5 + bh / 2, NAVY, 0.6, head=3.4))
    d.add(_t(rx + 3, cy - 2, 'no', 6, FM, NAVY)); d.add(_t(x + bw / 2 + 4, cy - dh / 2 - 7, 'yes', 6, FM, NAVY))
    _, y7, _ = ys[7]; _, y1, _ = ys[0]
    lx = x - 12
    d.add(PolyLine([x, y7 + bh / 2, lx, y7 + bh / 2, lx, y1 + bh / 2], strokeColor=STEEL, strokeWidth=0.6, strokeDashArray=(2, 1.6)))
    d.add(_arrow(lx, y1 + bh / 2, x - 1, y1 + bh / 2, STEEL, 0.6, dash=(2, 1.6), head=3.4))
    g = Group(_t(0, 0, 'next transition', 5.6, F, STEEL, 'middle')); g.translate(lx - 3, (y1 + y7) / 2 + bh / 2); g.rotate(90); d.add(g)
    return d


def _simulate(tau, seed=4, T=60.0, dt=0.02):
    rng = np.random.default_rng(seed)
    sp = 50.0; Kp, Ki = 2.2, 0.6
    n = int(T / dt); p = sp; m = sp; integ = (sp / 1.05) / Ki; out = []
    for k in range(n):
        t = k * dt
        load = 8.0 if t > 20 else 0.0
        u = Kp * (sp - m) + Ki * integ
        u = min(max(u, 0.0), 100.0)
        p += dt * ((1.05 * u - load - p) / 2.5)
        noise = rng.normal(0, 3.2) + 1.6 * math.sin(2 * math.pi * 1.7 * t)
        meas = p + noise
        m += dt * (meas - m) / tau
        integ += (sp - m) * dt
        if k % 10 == 0:
            out.append((t, u))
    return out


def loop_response(w):
    h = 150
    d = Drawing(w, h)
    lp = LinePlot(); lp.x = 30; lp.y = 26; lp.width = w - 40; lp.height = h - 52
    a = _simulate(1.0); b = _simulate(0.05)
    lp.data = [b, a]
    lp.lines[0].strokeColor = STEEL; lp.lines[0].strokeWidth = 0.45
    lp.lines[1].strokeColor = NAVY; lp.lines[1].strokeWidth = 1.1
    lp.xValueAxis.valueMin = 0; lp.xValueAxis.valueMax = 60; lp.xValueAxis.valueStep = 10
    lp.yValueAxis.valueMin = 0; lp.yValueAxis.valueMax = 100; lp.yValueAxis.valueStep = 25
    for ax in (lp.xValueAxis, lp.yValueAxis):
        ax.labels.fontName = F; ax.labels.fontSize = 5.8; ax.labels.fillColor = STEEL
        ax.strokeColor = STEEL; ax.strokeWidth = 0.5
    lp.yValueAxis.gridStrokeColor = RULE; lp.yValueAxis.gridStrokeWidth = 0.25; lp.yValueAxis.visibleGrid = 1
    d.add(lp)
    d.add(_t(30 + (w - 40) / 2, 4, 'Time (s)', 6, FM, NAVY, 'middle'))
    g = Group(_t(0, 0, 'Valve position (%)', 6, FM, NAVY, 'middle')); g.translate(8, 26 + (h - 52) / 2); g.rotate(90); d.add(g)
    ly = h - 12
    d.add(Line(32, ly + 2, 46, ly + 2, strokeColor=NAVY, strokeWidth=1.1)); d.add(_t(49, ly, 'measurement filtered over 1.0 s', 5.8))
    x2 = 32 + (w - 40) * 0.52
    d.add(Line(x2, ly + 2, x2 + 14, ly + 2, strokeColor=STEEL, strokeWidth=0.45)); d.add(_t(x2 + 17, ly, 'filtered over 0.05 s', 5.8))
    d.add(_t(30 + (w - 40) * (20 / 60) + 2, 30, 'load step', 5.4, F, STEEL))
    return d


def variant_tree(w):
    fams = [('RC-100', ['110', '120']), ('RC-200', ['210', '220', '240']), ('RC-300', ['310', '320', '330', '340']),
            ('RC-400', ['410', '420', '440'])]
    leaves = sum(len(v) for _, v in fams)
    lw = min(30, (w - 8) / leaves - 3); step = (w - 8) / leaves
    h = 112; d = Drawing(w, h)
    root = _box(w / 2 - 60, h - 20, 120, 15, 'Generation 04 reference families', size=6.2)
    d.add(root)
    i = 0
    for f, vs in fams:
        xs = [4 + (i + k) * step + step / 2 for k in range(len(vs))]
        fx = sum(xs) / len(xs)
        d.add(Line(w / 2, h - 20, fx, 74, strokeColor=STEEL, strokeWidth=0.5))
        d.add(_box(fx - 22, 60, 44, 14, f, fill=GREEN if f == 'RC-300' else LIGHT, size=6.4))
        for x, v in zip(xs, vs):
            un = v == '330'
            d.add(Line(fx, 60, x, 40, strokeColor=STEEL if not un else RULE, strokeWidth=0.5, strokeDashArray=(1.6, 1.4) if un else None))
            d.add(_box(x - lw / 2, 26, lw, 14, v, fill=WHITE if un else LIGHT, size=6, font=F, color=STEEL if un else INK, dash=(1.8, 1.4) if un else None))
            if un:
                d.add(_t(x, 18, 'unassigned', 5.2, F, STEEL, 'middle'))
        i += len(vs)
    d.add(_box(4, 2, 70, 12, 'RC-000  null reference', size=5.4, fill=WHITE, dash=(1.8, 1.4), font=F, color=STEEL))
    return d


def requirement_origins(w):
    h = 110; d = Drawing(w, h)
    src = [('RQ-A', 'known before work begins'), ('RQ-D', 'derived'), ('RQ-E', 'emerges in integration'), ('RQ-C', 'comes with the context')]
    bw = min(96, w * 0.42); bh = 18
    for i, (c, s) in enumerate(src):
        y = h - 8 - (i + 1) * (bh + 6)
        d.add(_box(2, y, bw, bh, c, s, size=6.4))
        d.add(_arrow(bw + 4, y + bh / 2, w - bw * 0.85 - 6, h / 2 - 2 + (1.5 - i) * 6))
    sx = w - bw * 0.85 - 4
    d.add(_box(sx, h / 2 - 16, bw * 0.85, 30, 'Requirement set', 'one record', fill=GREEN, size=6.6))
    y_d = h - 8 - 2 * (bh + 6) + bh / 2
    d.add(PolyLine([sx + bw * 0.42, h / 2 + 14, sx + bw * 0.42, h - 6, bw + 14, h - 6, bw + 14, y_d + 4],
                   strokeColor=NAVY, strokeWidth=0.5, strokeDashArray=(2, 1.6)))
    d.add(_arrow(bw + 14, y_d + 4, bw + 2, y_d + 4, NAVY, 0.5, head=3.2))
    d.add(_t((bw + sx) / 2 + 8, h - 3, 'derivation from the set itself', 5.6, F, STEEL, 'middle'))
    return d


def _svg_family(n):
    def make(w):
        from svglib.svglib import svg2rlg
        p = ROOT / 'public' / f'rc-{n}-figure.svg'
        if n == '300' or not p.exists():
            img = ROOT / 'public' / 'rc-300-render.webp'
            from PIL import Image as PI
            im = PI.open(img); iw, ih = im.size; hh = w * ih / iw
            tmp = ROOT / 'source' / '.cache-rc300.png'; im.convert('RGB').save(tmp)
            d = Drawing(w, hh); d.add(RLImage(0, 0, w, hh, str(tmp))); return d
        g = svg2rlg(str(p)); s = w / g.width
        g.scale(s, s); g.width, g.height = w, g.height * s
        return g
    return make


FIGURES = {
    'doc_relationships': doc_relationships, 'layer_model': layer_model, 'continuity_matrix': continuity_matrix,
    'env_matrix': env_matrix, 'evidence_states': evidence_states, 'family_coverage': family_coverage,
    'maturity_profile': maturity_profile, 'assessment_flow': assessment_flow, 'loop_response': loop_response,
    'variant_tree': variant_tree, 'requirement_origins': requirement_origins,
    'rc100': _svg_family('100'), 'rc200': _svg_family('200'), 'rc300': _svg_family('300'), 'rc400': _svg_family('400'),
}


# ================================================================================================= charts
# General charts whose data is supplied by the document. They are used to restate, in graphical form, what a
# document already says in its tables and definitions. ('chart', kind, caption, span, spec) in a content module.
HINK = colors.HexColor('#514d40'); HMID = colors.HexColor('#a39c86'); HLIGHT = colors.HexColor('#e2dccb')


def _pal(spec):
    if spec.get('memo'):
        return dict(ink=HINK, line=HINK, grid=colors.HexColor('#cfc8b4'), fills=[HINK, HMID, HLIGHT, colors.HexColor('#7d7662')])
    return dict(ink=NAVY, line=STEEL, grid=RULE, fills=[NAVY, STEEL, GREEN, MID, colors.HexColor('#8aa3b2')])


def _axes(d, x0, y0, w, h, ymax, step, p, ytitle=None, fmt='{:g}'):
    v = 0.0
    while v <= ymax + 1e-9:
        y = y0 + h * v / ymax
        d.add(Line(x0, y, x0 + w, y, strokeColor=p['grid'], strokeWidth=0.25))
        d.add(_t(x0 - 3, y - 2, fmt.format(v), 5.6, F, p['line'], 'end'))
        v += step
    d.add(Line(x0, y0, x0 + w, y0, strokeColor=p['line'], strokeWidth=0.6))
    d.add(Line(x0, y0, x0, y0 + h, strokeColor=p['line'], strokeWidth=0.6))
    if ytitle:
        g = Group(_t(0, 0, ytitle, 5.8, FM, p['ink'], 'middle')); g.translate(7, y0 + h / 2); g.rotate(90); d.add(g)


def _nice(v, integer=False):
    if v <= 0:
        return 1, 1
    e = 10 ** math.floor(math.log10(v)); m = v / e
    top = (1 if m <= 1 else 2 if m <= 2 else 5 if m <= 5 else 10) * e
    step = top / 4 if top / e in (2, 1, 10) else top / 5
    if integer and step < 1:          # counts are not divided into quarters
        top, step = math.ceil(v) + 1, 1
    return top, step


def _ints(*seqs):
    return all(float(x).is_integer() for s in seqs for x in s)


def chart_bar(w, spec):
    p = _pal(spec); labels = spec['labels']
    series = spec.get('series') or [('', spec['values'])]
    h = spec.get('height', 128); x0, y0 = 30, 26; cw, ch = w - x0 - 6, h - y0 - (18 if len(series) > 1 else 10)
    vmax = spec.get('ymax') or max(max(v) for _, v in series)
    top, step = (spec['ymax'], spec.get('ystep', spec['ymax'] / 4)) if spec.get('ymax') else _nice(vmax, _ints(*[v for _, v in series]))
    d = Drawing(w, h); _axes(d, x0, y0, cw, ch, top, step, p, spec.get('ytitle'))
    n, k = len(labels), len(series); gw = cw / n; bw = min(22, gw * 0.7 / k)
    for i, lab in enumerate(labels):
        gx = x0 + i * gw + (gw - bw * k) / 2
        for j, (_, vals) in enumerate(series):
            v = vals[i]; bh = ch * v / top
            d.add(Rect(gx + j * bw, y0, bw - 0.8, bh, fillColor=p['fills'][j % len(p['fills'])], strokeColor=None))
            if spec.get('show_values', True) and k == 1:
                d.add(_t(gx + j * bw + bw / 2, y0 + bh + 2, f'{v:g}', 5.6, FM, p['ink'], 'middle'))
        for li, part in enumerate(str(lab).split('\n')):
            d.add(_t(x0 + i * gw + gw / 2, y0 - 8 - li * 6.5, part, 5.5, F, p['ink'], 'middle'))
    if spec.get('xtitle'):
        d.add(_t(x0 + cw / 2, 2, spec['xtitle'], 5.8, FM, p['ink'], 'middle'))
    if k > 1:
        lx = x0
        for j, (nm, _) in enumerate(series):
            d.add(Rect(lx, h - 9, 7, 5, fillColor=p['fills'][j % len(p['fills'])], strokeColor=None))
            d.add(_t(lx + 10, h - 8.6, nm, 5.6, F, p['ink'])); lx += 16 + len(nm) * 2.9
    return d


def chart_hbar(w, spec):
    p = _pal(spec); labels, vals = spec['labels'], spec['values']
    need = max(stringWidth(str(l), F, 5.7) for l in labels) + 8
    lab = spec.get('label_width') or min(max(need, 56), w * 0.46); rh = spec.get('row', 11)
    h = len(labels) * rh + 30; d = Drawing(w, h)
    x0, y0 = lab, 18; cw = w - lab - 24
    top, step = (spec['xmax'], spec.get('xstep', spec['xmax'] / 4)) if spec.get('xmax') else _nice(max(vals), _ints(vals))
    v = 0.0
    while v <= top + 1e-9:
        x = x0 + cw * v / top
        d.add(Line(x, y0, x, h - 8, strokeColor=p['grid'], strokeWidth=0.25)); d.add(_t(x, y0 - 8, f'{v:g}', 5.5, F, p['line'], 'middle'))
        v += step
    for i, (l, v) in enumerate(zip(labels, vals)):
        y = h - 10 - (i + 1) * rh + 2
        d.add(_t(x0 - 4, y + 2, str(l), 5.7, F, p['ink'], 'end'))
        d.add(Rect(x0, y, cw * v / top, rh - 3.5, fillColor=p['fills'][1 if i % 2 else 0], strokeColor=None))
        d.add(_t(x0 + cw * v / top + 3, y + 2, f'{v:g}', 5.5, FM, p['ink']))
    if spec.get('xtitle'):
        d.add(_t(x0 + cw / 2, 1, spec['xtitle'], 5.8, FM, p['ink'], 'middle'))
    return d


def chart_line(w, spec):
    p = _pal(spec); h = spec.get('height', 128); x0, y0 = 30, 26; cw, ch = w - x0 - 8, h - y0 - 18
    xs = spec['x']; series = spec['series']
    xmin, xmax = spec.get('xmin', min(xs)), spec.get('xmax', max(xs))
    top, step = (spec['ymax'], spec.get('ystep', spec['ymax'] / 4)) if spec.get('ymax') else _nice(max(max(v) for _, v in series))
    d = Drawing(w, h); _axes(d, x0, y0, cw, ch, top, step, p, spec.get('ytitle'))
    X = lambda x: x0 + cw * (x - xmin) / ((xmax - xmin) or 1); Y = lambda y: y0 + ch * y / top
    for xt in spec.get('xticks', xs):
        d.add(_t(X(xt), y0 - 8, str(spec.get('xlabels', {}).get(xt, xt)), 5.5, F, p['line'], 'middle'))
    for j, (nm, ys) in enumerate(series):
        pts = []
        for i, (x, y) in enumerate(zip(xs, ys)):
            if spec.get('step') and pts:
                pts += [X(x), pts[-1]]
            pts += [X(x), Y(y)]
        col = p['fills'][j % len(p['fills'])]
        d.add(PolyLine(pts, strokeColor=col, strokeWidth=1.0 if j == 0 else 0.7, strokeDashArray=None if j == 0 else (2, 1.5)))
        for i in range(0, len(pts), 2 if not spec.get('step') else 4):
            d.add(Circle(pts[i], pts[i + 1], 1.5, fillColor=col, strokeColor=None))
    lx = x0
    for j, (nm, _) in enumerate(series):
        if nm:
            d.add(Line(lx, h - 7, lx + 10, h - 7, strokeColor=p['fills'][j % len(p['fills'])], strokeWidth=1))
            d.add(_t(lx + 13, h - 9, nm, 5.6, F, p['ink'])); lx += 20 + len(nm) * 2.9
    if spec.get('xtitle'):
        d.add(_t(x0 + cw / 2, 2, spec['xtitle'], 5.8, FM, p['ink'], 'middle'))
    return d


def chart_radar(w, spec):
    p = _pal(spec); axes = spec['axes']; series = spec['series']
    h = spec.get('height', min(w * 0.82, 210)); d = Drawing(w, h)
    cx, cy, r = w / 2, h / 2 + 4, min(w, h) * 0.34; n = len(axes)
    ang = [math.pi / 2 - 2 * math.pi * i / n for i in range(n)]
    for k in range(1, 5):
        pts = []
        for a in ang:
            pts += [cx + r * k / 4 * math.cos(a), cy + r * k / 4 * math.sin(a)]
        d.add(Polygon(pts, fillColor=None, strokeColor=p['grid'], strokeWidth=0.3))
    for a, lab in zip(ang, axes):
        d.add(Line(cx, cy, cx + r * math.cos(a), cy + r * math.sin(a), strokeColor=p['grid'], strokeWidth=0.3))
        anchor = 'middle' if abs(math.cos(a)) < 0.3 else ('start' if math.cos(a) > 0 else 'end')
        d.add(_t(cx + (r + 7) * math.cos(a), cy + (r + 7) * math.sin(a) - 2, lab, 5.6, FM, p['ink'], anchor))
    for j, (nm, vals) in enumerate(series):
        pts = []
        for a, v in zip(ang, vals):
            pts += [cx + r * v * math.cos(a), cy + r * v * math.sin(a)]
        col = p['fills'][j % len(p['fills'])]
        d.add(Polygon(pts, fillColor=None, strokeColor=col, strokeWidth=0.9 if j == 0 else 0.6,
                      strokeDashArray=None if j % 2 == 0 else (2, 1.4)))
    lx = 4
    for j, (nm, _) in enumerate(series):
        d.add(Line(lx, 6, lx + 10, 6, strokeColor=p['fills'][j % len(p['fills'])], strokeWidth=1,
                   strokeDashArray=None if j % 2 == 0 else (2, 1.4)))
        d.add(_t(lx + 13, 4, nm, 5.6, F, p['ink'])); lx += 20 + len(nm) * 2.9
    return d


def chart_heat(w, spec):
    p = _pal(spec); rows, cols, M = spec['rows'], spec['cols'], spec['values']
    lab = spec.get('label_width', 70); top = spec.get('col_label_height', 30)
    cw = (w - lab - 4) / len(cols); rh = spec.get('row', 11)
    h = len(rows) * rh + top + 14; d = Drawing(w, h)
    vmax = max(max(r) for r in M) or 1
    uniform = len({v for r in M for v in r if v}) == 1
    for j, c in enumerate(cols):
        g = Group(_t(0, 0, str(c), 5.4, F, p['ink'])); g.translate(lab + j * cw + cw / 2 + 2, h - top + 3); g.rotate(55); d.add(g)
    for i, (rname, row) in enumerate(zip(rows, M)):
        y = h - top - (i + 1) * rh
        d.add(_t(lab - 4, y + rh / 2 - 2, str(rname), 5.6, F, p['ink'], 'end'))
        for j, v in enumerate(row):
            t = 0 if not v else 0.42 if uniform else 0.16 + 0.69 * v / vmax
            fill = colors.Color(*[a + (b - a) * t for a, b in zip((1, 1, 1), (p['fills'][0].red, p['fills'][0].green, p['fills'][0].blue))])
            d.add(Rect(lab + j * cw, y, cw, rh, fillColor=fill, strokeColor=p['grid'], strokeWidth=0.25))
            if v and spec.get('show_values', True):
                d.add(_t(lab + j * cw + cw / 2, y + rh / 2 - 2, f'{v:g}', 5.2, FM, colors.white if t > 0.55 else p['ink'], 'middle'))
    d.add(_t(lab, 2, spec.get('legend', ''), 5.4, F, p['line']))
    return d


def chart_donut(w, spec):
    p = _pal(spec); labels, vals = spec['labels'], spec['values']
    h = spec.get('height', 120); d = Drawing(w, h)
    cx, cy, r = min(w * 0.3, 70), h / 2, min(h * 0.4, 52); tot = float(sum(vals)) or 1
    a0 = 90.0
    for i, v in enumerate(vals):
        a1 = a0 - 360 * v / tot; pts = [cx, cy]
        steps = max(2, int(abs(a1 - a0) / 4))
        for k in range(steps + 1):
            a = math.radians(a0 + (a1 - a0) * k / steps); pts += [cx + r * math.cos(a), cy + r * math.sin(a)]
        d.add(Polygon(pts, fillColor=p['fills'][i % len(p['fills'])], strokeColor=colors.white, strokeWidth=0.8))
        a0 = a1
    d.add(Circle(cx, cy, r * 0.55, fillColor=colors.white, strokeColor=None))
    d.add(_t(cx, cy - 2, spec.get('center', f'{tot:g}'), 7, FT, p['ink'], 'middle'))
    for i, (l, v) in enumerate(zip(labels, vals)):
        y = h - 18 - i * 12
        d.add(Rect(cx + r + 16, y, 7, 7, fillColor=p['fills'][i % len(p['fills'])], strokeColor=None))
        d.add(_t(cx + r + 27, y + 1, f'{l}  ({v:g}, {100 * v / tot:.0f}%)', 5.8, F, p['ink']))
    return d


def chart_scatter(w, spec):
    p = _pal(spec); h = spec.get('height', 130); x0, y0 = 30, 26; cw, ch = w - x0 - 8, h - y0 - 12
    pts = spec['points']; xmax = spec.get('xmax', max(x for x, _ in pts)); ymax = spec.get('ymax', max(y for _, y in pts))
    d = Drawing(w, h); _axes(d, x0, y0, cw, ch, ymax, spec.get('ystep', ymax / 4), p, spec.get('ytitle'))
    for xt in spec.get('xticks', []):
        d.add(_t(x0 + cw * xt / xmax, y0 - 8, f'{xt:g}', 5.5, F, p['line'], 'middle'))
    for x, y in pts:
        d.add(Circle(x0 + cw * x / xmax, y0 + ch * y / ymax, 1.7, fillColor=p['fills'][0], strokeColor=None))
    if spec.get('fit'):
        a, b = spec['fit']
        d.add(Line(x0, y0 + ch * b / ymax, x0 + cw, y0 + ch * (a * xmax + b) / ymax, strokeColor=p['fills'][2 if not spec.get('memo') else 1], strokeWidth=0.8, strokeDashArray=(3, 2)))
    if spec.get('xtitle'):
        d.add(_t(x0 + cw / 2, 2, spec['xtitle'], 5.8, FM, p['ink'], 'middle'))
    return d


CHARTS = {'bar': chart_bar, 'hbar': chart_hbar, 'line': chart_line, 'radar': chart_radar, 'heat': chart_heat,
          'donut': chart_donut, 'scatter': chart_scatter}
