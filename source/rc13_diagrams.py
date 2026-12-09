"""RC13 diagrams: the HAVEN architecture illustration and the relational network demonstration.

haven_svg(highlight)   isometric five-layer model; each layer carries its own texture (substrate grid,
                       relationship network, continuity tracks, adaptive contours, application tiles),
                       relationship connectors run between layers, labels give code and full name.
network_figure()       the homepage demonstration: same topology and script hooks as before
                       (data-network buttons, #network-links, #network-groups, #network-explanation,
                       #graph-desc, .local-edge/.primary-edge/.alternate-edge), organic layout.
Colours come from the colour map (source/brand/colors.py).
"""
import math
import random
from pathlib import Path

PUBLIC = Path(__file__).resolve().parents[1] / 'public'
FONT = "Archivo, 'Helvetica Neue', Arial, sans-serif"

NAVY_950, NAVY_900, NAVY_800, NAVY_700 = '#070e14', '#101c25', '#1a2b37', '#2f4a5c'
STEEL_200, STEEL_400, STEEL_500 = '#cbd6dc', '#8ca8b8', '#7893a4'
SIGNAL_300, SIGNAL_400 = '#b6d47b', '#9fc25a'

LAYERS = [  # bottom to top
    ('fs', 'FS', 'Foundational Substrate'),
    ('ric', 'RIC', 'Relational Integration Core'),
    ('scl', 'SCL', 'Systems Continuity Layer'),
    ('arl', 'ARL', 'Adaptive Realization Layer'),
    ('ae', 'AE', 'Application Environment'),
]

W, H = 1000, 760
CX, CY, S, DZ, T = 400, 600, 136, 100, 11
C30, S30 = math.cos(math.radians(30)), math.sin(math.radians(30))


def P(u, v, z):
    """Plate coordinates (u, v in -1..1) at height z to screen."""
    return CX + (u - v) * C30 * S, CY + (u + v) * S30 * S - z


def pts(seq):
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in seq)


def poly_path(seq):
    return 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in seq) + ' Z'


def line(u1, v1, u2, v2, z):
    (a, b), (c, d) = P(u1, v1, z), P(u2, v2, z)
    return f'M{a:.1f} {b:.1f} L{c:.1f} {d:.1f}'


def texture(key, z, rng):
    """Paths for a layer's texture, in plate coordinates, projected."""
    out = []
    if key == 'fs':  # dense substrate grid
        for i in range(-9, 10):
            t = i / 10
            out.append(('l', line(-0.96, t, 0.96, t, z), .32))
            out.append(('l', line(t, -0.96, t, 0.96, z), .32))
    elif key == 'ric':  # relationship network
        nodes = [(rng.uniform(-.85, .85), rng.uniform(-.85, .85)) for _ in range(16)]
        edges = set()
        for i, (a, b) in enumerate(nodes):
            near = sorted(range(len(nodes)), key=lambda j: (nodes[j][0] - a) ** 2 + (nodes[j][1] - b) ** 2)[1:3]
            for j in near:
                edges.add(tuple(sorted((i, j))))
        for i, j in edges:
            out.append(('l', line(*nodes[i], *nodes[j], z), .62))
        for (a, b) in nodes:
            x, y = P(a, b, z)
            out.append(('n', f'{x:.1f},{y:.1f}', 1))
    elif key == 'scl':  # continuity tracks: parallel lines carrying continuous markers
        for k, t in enumerate([-.7, -.42, -.14, .14, .42, .7]):
            out.append(('l', line(-.92, t, .92, t, z), .55 if k != 3 else .95))
            for s in [-.75, -.35, .05, .45, .8]:
                x, y = P(s + (k % 2) * .1, t, z)
                out.append(('d', f'{x:.1f},{y:.1f}', .8))
    elif key == 'arl':  # adaptive contours around an offset centre
        cu, cv = .18, -.12
        for r in [.18, .32, .46, .6, .74, .88]:
            ring = []
            for a in range(0, 361, 8):
                rad = math.radians(a)
                wob = 1 + .07 * math.sin(3 * rad + r * 6)
                u, v = cu + r * wob * math.cos(rad), cv + r * .82 * wob * math.sin(rad)
                if abs(u) < .97 and abs(v) < .97:
                    ring.append(P(u, v, z))
                elif ring:
                    out.append(('p', 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in ring), .5)); ring = []
            if ring:
                out.append(('p', 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in ring), .5))
    elif key == 'ae':  # application tiles
        tiles = [(-.8, -.75, .55, .4), (-.15, -.8, .5, .3), (.45, -.7, .4, .55), (-.82, -.22, .35, .62),
                 (-.35, -.35, .6, .45), (.35, -.05, .5, .38), (-.4, .2, .38, .6), (.08, .45, .55, .35), (.7, .45, .2, .4)]
        for u, v, w, h in tiles:
            corners = [P(u, v, z), P(u + w, v, z), P(u + w, v + h, z), P(u, v + h, z)]
            out.append(('r', poly_path(corners), .7))
    return out


def haven_svg(highlight='scl', title=True):
    rng = random.Random(7)
    uid = highlight or 'none'
    g = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Five-layer generalized architecture of HAVEN">',
         '<defs>',
         f'<radialGradient id="bg-{uid}" cx="40%" cy="55%" r="75%"><stop offset="0" stop-color="#22374a"/><stop offset=".55" stop-color="{NAVY_900}"/><stop offset="1" stop-color="{NAVY_950}"/></radialGradient>',
         f'<pattern id="grid-{uid}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#e9eff2" stroke-opacity=".035"/></pattern>',
         f'<linearGradient id="top-{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#23394a"/><stop offset="1" stop-color="{NAVY_800}"/></linearGradient>',
         f'<linearGradient id="lit-{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2c4a3a"/><stop offset="1" stop-color="#1c3029"/></linearGradient>',
         f'<filter id="glow-{uid}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>',
         '</defs>',
         f'<rect width="{W}" height="{H}" fill="url(#bg-{uid})"/><rect width="{W}" height="{H}" fill="url(#grid-{uid})"/>']
    # floor shadow
    sh = [P(-1.1, -1.1, -18), P(1.1, -1.1, -18), P(1.1, 1.1, -18), P(-1.1, 1.1, -18)]
    g.append(f'<polygon points="{pts(sh)}" fill="#000" opacity=".28" filter="url(#glow-{uid})"/>')
    joints = [(-.62, .5), (.12, .7), (.55, -.32), (-.25, -.6), (.72, .38)]
    for idx, (key, code, name) in enumerate(LAYERS):
        z = idx * DZ
        lit = key == highlight
        edge = SIGNAL_300 if lit else STEEL_400
        dim = '' if (lit or not highlight) else ' opacity=".55"'
        top = [P(-1, -1, z), P(1, -1, z), P(1, 1, z), P(-1, 1, z)]
        left = [P(-1, 1, z), P(1, 1, z), P(1, 1, z - T), P(-1, 1, z - T)]
        right = [P(1, -1, z), P(1, 1, z), P(1, 1, z - T), P(1, -1, z - T)]
        g.append(f'<g{dim}>')
        g.append(f'<polygon points="{pts(left)}" fill="#0f1b23" stroke="{edge}" stroke-opacity=".5" stroke-width="1"/>')
        g.append(f'<polygon points="{pts(right)}" fill="#14232d" stroke="{edge}" stroke-opacity=".5" stroke-width="1"/>')
        g.append(f'<polygon points="{pts(top)}" fill="url(#{"lit" if lit else "top"}-{uid})" fill-opacity=".97" stroke="{edge}" stroke-width="{1.6 if lit else 1.1}"/>')
        tcol = SIGNAL_300 if lit else STEEL_500
        for kind, d, op in texture(key, z, rng):
            if kind in ('l', 'p'):
                g.append(f'<path d="{d}" fill="none" stroke="{tcol}" stroke-opacity="{op * (1 if lit else .75):.2f}" stroke-width="1"/>')
            elif kind == 'r':
                g.append(f'<path d="{d}" fill="{tcol}" fill-opacity="{.10 if lit else .07}" stroke="{tcol}" stroke-opacity="{op:.2f}" stroke-width="1"/>')
            elif kind in ('n', 'd'):
                x, y = map(float, d.split(','))
                r = 3.4 if kind == 'n' else 1.8
                g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{SIGNAL_300 if lit else STEEL_200}" fill-opacity="{.95 if lit else .7}"/>')
        # label with leader
        rx, ry = P(1, -1, z)
        lx = 760
        g.append(f'<path d="M{rx + 6:.1f} {ry:.1f} H{lx - 10}" stroke="{edge}" stroke-opacity="{.9 if lit else .45}" stroke-width="1"/>')
        g.append(f'<circle cx="{rx + 6:.1f}" cy="{ry:.1f}" r="2.5" fill="{edge}"/>')
        g.append(f'<text x="{lx}" y="{ry - 2:.1f}" font-family="{FONT}" font-size="17" font-weight="700" fill="{SIGNAL_300 if lit else "#e9eff2"}">{code}</text>')
        g.append(f'<text x="{lx}" y="{ry + 16:.1f}" font-family="{FONT}" font-size="12.5" fill="{SIGNAL_300 if lit else STEEL_400}">{name}</text>')
        g.append('</g>')
        # connectors up to the next layer
        if idx < len(LAYERS) - 1:
            for (u, v) in joints:
                x1, y1 = P(u, v, z)
                x2, y2 = P(u, v, z + DZ - T)
                nxt = LAYERS[idx + 1][0]
                on = highlight in (key, nxt)
                g.append(f'<path d="M{x1:.1f} {y1:.1f} V{y2:.1f}" stroke="{SIGNAL_300 if on else STEEL_200}" stroke-opacity="{.75 if on else .32}" stroke-width="1" stroke-dasharray="2 4"/>')
                g.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="2.6" fill="{SIGNAL_300 if on else STEEL_200}" fill-opacity="{.9 if on else .55}"/>')
    if title:
        g.append(f'<text x="32" y="44" font-family="{FONT}" font-size="13" fill="{STEEL_400}" letter-spacing=".02em">HAVEN · Generalized architecture</text>')
        g.append(f'<text x="{W - 32}" y="{H - 30}" text-anchor="end" font-family="{FONT}" font-size="12" fill="{STEEL_500}">DHLAB-AR-001 · Generation 04</text>')
    g.append('</svg>')
    return ''.join(g)


def write_haven_svgs():
    (PUBLIC / 'haven-architecture.svg').write_text(haven_svg('scl'))
    (PUBLIC / 'haven-layer-none.svg').write_text(haven_svg(None))
    for key, _, _ in LAYERS:
        (PUBLIC / f'haven-layer-{key}.svg').write_text(haven_svg(key))


# ---------------------------------------------------------------- network demonstration
def _layout():
    """Same topology as the original demo (two groups of 12; ring plus chords), laid out organically
    with a small deterministic force simulation inside each group's field."""
    rng = random.Random(4)
    edges = set()
    for s in (0, 12):
        for i in range(12):
            edges.add(tuple(sorted((s + i, s + (i + 1) % 12))))
            if i % 2 == 0:
                edges.add(tuple(sorted((s + i, s + (i + 4) % 12))))
    centres = {0: (205, 212), 12: (555, 212)}
    pos = {}
    for s in (0, 12):
        cx, cy = centres[s]
        for i in range(12):
            a = 2 * math.pi * i / 12          # node 0 faces right (group A); node 18 = B[6] faces left
            pos[s + i] = [cx + 118 * math.cos(a) + rng.uniform(-10, 10), cy + 104 * math.sin(a) + rng.uniform(-10, 10)]
    for _ in range(260):
        f = {k: [0.0, 0.0] for k in pos}
        for a in pos:
            for b in pos:
                if a >= b or (a < 12) != (b < 12):
                    continue
                dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
                d2 = dx * dx + dy * dy + .01
                rep = 2600 / d2
                f[a][0] += dx * rep / math.sqrt(d2); f[a][1] += dy * rep / math.sqrt(d2)
                f[b][0] -= dx * rep / math.sqrt(d2); f[b][1] -= dy * rep / math.sqrt(d2)
        for a, b in edges:
            dx, dy = pos[b][0] - pos[a][0], pos[b][1] - pos[a][1]
            d = math.hypot(dx, dy) + .01
            k = (d - 70) * .04
            f[a][0] += dx / d * k * d * .02; f[a][1] += dy / d * k * d * .02
            f[b][0] -= dx / d * k * d * .02; f[b][1] -= dy / d * k * d * .02
        for k in pos:
            s = 0 if k < 12 else 12
            cx, cy = centres[s]
            f[k][0] += (cx - pos[k][0]) * .012; f[k][1] += (cy - pos[k][1]) * .016
            pos[k][0] += max(-3, min(3, f[k][0])); pos[k][1] += max(-3, min(3, f[k][1]))
    return pos, sorted(edges)


def _curve(a, b, bend=.12):
    (x1, y1), (x2, y2) = a, b
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    nx, ny = -(y2 - y1) * bend, (x2 - x1) * bend
    return f'M{x1:.1f} {y1:.1f} Q{mx + nx:.1f} {my + ny:.1f} {x2:.1f} {y2:.1f}'


def network_svg():
    pos, edges = _layout()
    g = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 424" role="img" aria-labelledby="graph-title graph-desc">',
         '<title id="graph-title">Two connected networks</title>',
         '<desc id="graph-desc">A model of 24 elements in two internally connected groups, joined by a single connection. Controls can interrupt or reroute that connection.</desc>',
         '<defs><radialGradient id="nf"><stop offset="0" stop-color="#2a4456" stop-opacity=".55"/><stop offset="1" stop-color="#101c25" stop-opacity="0"/></radialGradient>',
         '<pattern id="ng" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#e9eff2" stroke-opacity=".035"/></pattern>',
         '<filter id="nglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>',
         '<rect width="760" height="424" fill="url(#ng)"/>']
    for gid, (cx, cy) in (('a', (205, 212)), ('b', (555, 212))):
        g.append(f'<g class="field field-{gid}"><ellipse cx="{cx}" cy="{cy}" rx="190" ry="170" fill="url(#nf)"/>'
                 f'<ellipse cx="{cx}" cy="{cy}" rx="160" ry="146" fill="none" stroke="#7893a4" stroke-opacity=".22" stroke-dasharray="1 7" stroke-linecap="round"/></g>')
    g.append('<g class="network-edges">')
    for a, b in edges:
        grp = 'a' if a < 12 else 'b'
        g.append(f'<path class="local-edge e-{grp}" d="{_curve(pos[a], pos[b], .1)}" fill="none" stroke="#7fb0c2" stroke-opacity=".55" stroke-width="1.3"/>')
    g.append('</g>')
    g.append(f'<path class="primary-edge" d="{_curve(pos[0], pos[18], -.08)}" fill="none" stroke="{SIGNAL_300}" stroke-width="2.8" filter="url(#nglow)"/>')
    g.append(f'<path class="alternate-edge" d="{_curve(pos[2], pos[16], .08)}" fill="none" stroke="{SIGNAL_300}" stroke-width="2.8" stroke-dasharray="5 5" opacity="0" filter="url(#nglow)"/>')
    for k, (x, y) in pos.items():
        special = k in (0, 18, 2, 16)
        grp = 'a' if k < 12 else 'b'
        r = 9 if special else 6.5
        g.append(f'<g class="node n-{grp}{" n-bridge" if special else ""}"><circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 6}" fill="{"#b6d47b" if special else "#7fb0c2"}" fill-opacity=".09"/>'
                 f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#132430" stroke="{"#c9e19a" if special else "#86b5c6"}" stroke-width="1.4"/>'
                 f'<circle class="core" cx="{x:.1f}" cy="{y:.1f}" r="{3.6 if special else 2.6}" fill="{"#d4ebae" if special else "#a9cbd6"}"/></g>')
    g.append(f'<g font-family="{FONT}" font-size="14" fill="#9fb2be"><text x="38" y="34">Group A</text><text x="38" y="54" font-size="13" fill="#728a9a">12 elements</text>'
             f'<text x="722" y="34" text-anchor="end">Group B</text><text x="722" y="54" text-anchor="end" font-size="13" fill="#728a9a">12 elements</text></g>')
    g.append('</svg>')
    return ''.join(g)


def network_figure():
    return ('<figure class="network-demo" data-state="original"><div class="demo-canvas">' + network_svg() + '</div>'
            '<div class="demo-controls" role="group" aria-label="Network demonstration state">'
            '<button type="button" aria-pressed="true" data-network="original">1 <span>Connected</span></button>'
            '<button type="button" aria-pressed="false" data-network="interrupted">2 <span>Interrupted</span></button>'
            '<button type="button" aria-pressed="false" data-network="reconfigured">3 <span>Rerouted</span></button></div>'
            '<div class="demo-readout"><div><span>Elements</span><strong>24</strong></div><div><span>Connections</span><strong id="network-links">37</strong></div>'
            '<div><span>Connected groups</span><strong id="network-groups">1</strong></div></div>'
            '<figcaption id="network-explanation" aria-live="polite">Two groups share one connection. Interrupt it to see how much depends on a single relationship.</figcaption>'
            '<a class="demo-more" href="/perspectives/redundancy/">The engineering behind the example</a></figure>')


if __name__ == '__main__':
    write_haven_svgs()
    (PUBLIC / 'relational-field.svg').write_text(network_svg())
    print('diagrams written')


# ---------------------------------------------------------------- identity versus record
def identity_svg():
    """Equipment moves rooms. A link keyed to the record (room-based identifier) breaks; a link kept as a
    relationship survives. Light ground, for use in page content."""
    ink, slate, rule, steel, porc = NAVY_900, '#4f606c', '#cbd6dc', STEEL_500, '#e9eff2'
    deep, danger = '#56751c', '#a3412b'
    def room(x, label, active):
        return (f'<rect x="{x}" y="70" width="190" height="150" rx="3" fill="{"#ffffff" if active else porc}" stroke="{rule}" stroke-width="1.5"/>'
                f'<text x="{x + 14}" y="92" font-family="{FONT}" font-size="13" fill="{slate}">{label}</text>')
    def unit(x, y):
        return (f'<g><rect x="{x}" y="{y}" width="64" height="44" rx="4" fill="{NAVY_800}"/>'
                f'<circle cx="{x + 20}" cy="{y + 22}" r="11" fill="none" stroke="{STEEL_200}" stroke-width="2"/>'
                f'<path d="M{x + 38} {y + 14} h16 M{x + 38} {y + 22} h16 M{x + 38} {y + 30} h10" stroke="{STEEL_200}" stroke-width="2"/></g>')
    def tag(x, y, text, strike=False):
        return (f'<g><rect x="{x}" y="{y}" width="112" height="26" rx="13" fill="#ffffff" stroke="{danger if strike else steel}" stroke-width="1.2"/>'
                f'<text x="{x + 56}" y="{y + 17}" text-anchor="middle" font-family="{FONT}" font-size="12" fill="{danger if strike else ink}">{text}</text></g>')
    panel = lambda ox, title: f'<text x="{ox}" y="40" font-family="{FONT}" font-size="15" font-weight="700" fill="{ink}">{title}</text>'
    g = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 336" role="img" aria-labelledby="idt idd">',
         '<title id="idt">A record changes; the relationship does not</title>',
         '<desc id="idd">Before: a pump in room 204 is linked to cooling loop B through its record R204-P17 and through a direct relationship. After the pump moves to room 311, its record becomes R311-P17: the link keyed to the old record breaks, while the direct relationship to cooling loop B is unchanged.</desc>']
    for ox, title, rooms_, tagtxt, after in ((20, 'Before', ('Room 204', 'Room 311'), 'R204-P17', False), (510, 'After the move', ('Room 204', 'Room 311'), 'R311-P17', True)):
        g.append(panel(ox, title))
        g.append(room(ox, rooms_[0], not after)); g.append(room(ox + 210, rooms_[1], after))
        ux = ox + 210 + 63 if after else ox + 63
        g.append(unit(ux, 122))
        g.append(tag(ux - 24, 182, tagtxt))
        # cooling loop B
        lx, ly = (ox + 236, 286) if after else (ox + 150, 286)
        g.append(f'<rect x="{lx}" y="{ly - 18}" width="140" height="30" rx="15" fill="{NAVY_900}"/><text x="{lx + 70}" y="{ly + 2}" text-anchor="middle" font-family="{FONT}" font-size="12.5" fill="#ffffff">Cooling loop B</text>')
        # relationship (survives)
        tx = lx + 126 if after else lx + 112
        g.append(f'<path d="M{ux + 64} 144 C {ux + 116} 144, {tx} 196, {tx} {ly - 18}" fill="none" stroke="{deep}" stroke-width="2.4"/>')
        # record-keyed link
        if after:
            g.append(f'<path d="M{ox + 120} 208 C {ox + 120} 250, {lx + 20} 236, {lx + 20} {ly - 18}" fill="none" stroke="{danger}" stroke-width="2" stroke-dasharray="5 5"/>')
            g.append(f'<g transform="translate({ox + 150} 238)"><circle r="10" fill="#ffffff" stroke="{danger}" stroke-width="1.6"/><path d="M-4 -4 L4 4 M4 -4 L-4 4" stroke="{danger}" stroke-width="2"/></g>')
            g.append(f'<text x="{ox + 4}" y="268" font-family="{FONT}" font-size="12" fill="{danger}">Link keyed to R204-P17</text><text x="{ox + 4}" y="283" font-family="{FONT}" font-size="12" fill="{danger}">no longer resolves</text>')
            g.append(f'<text x="{lx + 70}" y="320" text-anchor="middle" font-family="{FONT}" font-size="12" fill="{deep}">Relationship kept on its own record</text>')
        else:
            g.append(f'<path d="M{ux + 20} 208 C {ux + 20} 240, {lx + 30} 240, {lx + 30} {ly - 18}" fill="none" stroke="{steel}" stroke-width="2"/>')
    g.append(f'<path d="M478 150 h22 m-8 -7 l8 7 l-8 7" fill="none" stroke="{steel}" stroke-width="2"/>')
    g.append('</svg>')
    return ''.join(g)
