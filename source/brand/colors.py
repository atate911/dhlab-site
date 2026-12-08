"""Data Haven Labs corporate colour map (RC13).

Single source of truth. Builds tonal scales from the brand anchors in OKLab (perceptually even steps),
checks WCAG contrast, and writes:
  source/brand/colors.json            machine-readable palette
  public/site.css                     the token block between /* @color-map */ markers
  internal/brand-color-map.html       visual specification (internal, not deployed)

Run: python3 source/brand/colors.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


# ---------------------------------------------------------------- colour maths (OKLab, sRGB)
def _lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _gam(c):
    c = min(max(c, 0.0), 1.0)
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def hex2rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def rgb2hex(rgb):
    return '#' + ''.join(f'{round(_gam(c) * 255) if False else round(c * 255):02x}' for c in rgb)


def to_oklab(h):
    r, g, b = (_lin(c) for c in hex2rgb(h))
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


def from_oklab(L, a, b):
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    rgb = (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
           -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
           -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)
    return '#' + ''.join(f'{round(_gam(c) * 255):02x}' for c in rgb)


def luminance(h):
    r, g, b = (_lin(c) for c in hex2rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# ---------------------------------------------------------------- scales
STEPS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]
LIGHTNESS = {50: .975, 100: .945, 200: .89, 300: .82, 400: .72, 500: .62, 600: .52, 700: .43, 800: .34, 900: .25, 950: .19}


def scale(anchors, chroma_floor=0.25, dark_taper=0.55):
    """anchors: {step: hex}. Lightness is warped piecewise so each anchor lands exactly on its step and every
    other step is spaced like LIGHTNESS between them; hue/chroma are interpolated between anchors. Chroma tapers
    toward both ends so tints stay clean and the darkest tones never go muddy or neon."""
    pts = sorted((st, to_oklab(h)) for st, h in anchors.items())
    for (s1, a1), (s2, a2) in zip(pts, pts[1:]):
        assert a1[0] > a2[0], f'anchor {s1} must be lighter than {s2}'
    out = {}
    for st in STEPS:
        if st in anchors:
            out[st] = anchors[st].lower(); continue
        lower = [p for p in pts if p[0] < st]; upper = [p for p in pts if p[0] > st]
        if lower and upper:
            lo, hi = lower[-1], upper[0]
            t = (LIGHTNESS[lo[0]] - LIGHTNESS[st]) / (LIGHTNESS[lo[0]] - LIGHTNESS[hi[0]])
            L = lo[1][0] + (hi[1][0] - lo[1][0]) * t
            a = lo[1][1] + (hi[1][1] - lo[1][1]) * t; b = lo[1][2] + (hi[1][2] - lo[1][2]) * t
            k = 1.0
        else:
            ref = (upper or lower)[0] if upper else lower[-1]
            L = ref[1][0] + (LIGHTNESS[st] - LIGHTNESS[ref[0]])
            a, b = ref[1][1], ref[1][2]
            k = (chroma_floor + (1 - chroma_floor) * (1 - L) / (1 - ref[1][0])) if L > ref[1][0] else max(dark_taper, L / ref[1][0])
            k = min(k, 1.0)
        out[st] = from_oklab(L, a * k, b * k)
    return out


ANCHORS = {
    'navy':     {900: '#101c25', 800: '#1a2b37', 700: '#2f4a5c', 100: '#e9eff2'},
    'steel':    {700: '#4f606c', 500: '#7893a4', 400: '#8ca8b8', 200: '#cbd6dc', 50: '#f5f8f9'},
    'signal':   {300: '#b6d47b', 700: '#56751c', 400: '#9fc25a'},
    'heritage': {100: '#eeeae0', 300: '#d6cdb9', 700: '#514d40'},
}

FAMILY_ROLE = {
    'navy': ('Primary', 'Institutional ground: page heads, header, footer accents, body text (navy-900).'),
    'steel': ('Secondary neutral', 'Interface neutrals: secondary text (700), rules (200), washes (50–100), diagram strokes (400–500).'),
    'signal': ('Accent', 'Signal green: one accent per view. Light tones (300–400) only on navy; deep tones (700+) for links, focus and text on white.'),
    'heritage': ('Heritage', 'History, archive and the heritage voice: warm paper (50–100) with ink (700).'),
}

FUNCTIONAL = {
    #           surface,    border,     strong (UI),  text on white
    'success': ('#eef4e2', '#b6d47b', '#56751c', '#3f5714'),
    'warning': ('#f7efdc', '#e0c27a', '#a8781c', '#7a5510'),
    'danger':  ('#f7e6e1', '#e0a597', '#a3412b', '#86321f'),
    'info':    ('#e6eef3', '#9fbccd', '#2f6482', '#245069'),
}

DATAVIZ = {
    'categorical': ['#2f6482', '#56751c', '#a8781c', '#7893a4', '#a3412b', '#514d40'],
    'categorical_names': ['Steel blue', 'Signal deep', 'Ochre', 'Steel', 'Brick', 'Heritage ink'],
    'sequential': None,   # navy 100 → 900, filled below
    'diverging': ['#a3412b', '#d99a88', '#f2ebe6', '#e9eff2', '#9fbccd', '#2f6482'],
}

USAGE = [
    ('White and porcelain grounds', 60, '#ffffff'),
    ('Navy', 25, '#101c25'),
    ('Steel neutrals', 10, '#7893a4'),
    ('Signal green', 3, '#b6d47b'),
    ('Heritage', 2, '#d6cdb9'),
]

RULES = [
    'Signal green is an accent, never a ground. Use signal-300/400 only on navy; on white use signal-700 or darker.',
    'Body text is navy-900 on white (17.3:1). Secondary text is steel-700 on white (6.5:1). Never set text in steel-400 or lighter on white.',
    'Heritage colours belong to history, archive and heritage material; do not mix heritage and signal in one component.',
    'Functional colours (success, warning, danger, info) are for interface states only, never decoration or photography.',
    'Data visualization uses the categorical set in order; add the diverging scale only for signed values.',
    'Photography: dominant tones should sit in the navy/steel blues, the heritage warm neutrals, or quiet greys. '
    'Saturated reds, oranges and magentas are tempered by the house grade. Greens and teals are welcome: they sit naturally beside signal green.',
]

# Hue families for photography (OKLab hue angle, degrees). Used by source/tools/photo_grade.py.
PHOTO_HARMONY = {
    'home_hues': [(225, 265, 'navy and steel blues'), (55, 95, 'heritage warm neutrals'), (100, 125, 'signal yellow-green')],
    'tempered_hues': [(0, 50, 'reds and oranges'), (300, 360, 'magentas and pinks')],
}


def build():
    fam = {k: scale(v) for k, v in ANCHORS.items()}
    DATAVIZ['sequential'] = [fam['navy'][s] for s in (100, 200, 300, 400, 500, 600, 700, 800, 900)]
    data = {'families': fam, 'roles': {k: {'role': r, 'use': u} for k, (r, u) in FAMILY_ROLE.items()},
            'functional': {k: dict(zip(('surface', 'border', 'strong', 'text'), v)) for k, v in FUNCTIONAL.items()},
            'dataviz': DATAVIZ, 'usage': USAGE, 'rules': RULES, 'photo_harmony': PHOTO_HARMONY,
            'aliases': {'ink': fam['navy'][900], 'ink-raised': fam['navy'][800], 'porcelain': fam['navy'][100],
                        'signal': fam['signal'][300], 'signal-deep': fam['signal'][700], 'slate': fam['steel'][700],
                        'rule': fam['steel'][200], 'heritage': fam['heritage'][700], 'heritage-paper': fam['heritage'][100]}}
    (ROOT / 'source' / 'brand' / 'colors.json').write_text(json.dumps(data, indent=1))
    return data


def css_tokens(data):
    lines = ['/* @color-map: generated by source/brand/colors.py; edit there, not here */']
    for name, sc in data['families'].items():
        lines.append('  ' + ' '.join(f'--{name}-{st}:{h};' for st, h in sc.items()))
    for name, v in data['functional'].items():
        lines.append('  ' + ' '.join(f'--{name}-{k}:{h};' for k, h in v.items()))
    lines.append('  ' + ' '.join(f'--viz-{i + 1}:{h};' for i, h in enumerate(data['dataviz']['categorical'])))
    lines.append('/* @color-map-end */')
    return '\n'.join(lines)


def write_css(data):
    p = ROOT / 'public' / 'site.css'
    s = p.read_text()
    block = css_tokens(data)
    if '/* @color-map' in s:
        s = re.sub(r'/\* @color-map:.*?/\* @color-map-end \*/', lambda m: block, s, flags=re.S)
    else:
        s = s.replace(':root{\n', ':root{\n' + block + '\n', 1)
    p.write_text(s)


def swatch(h, label, sub='', dark=None):
    dark = luminance(h) < 0.32 if dark is None else dark
    fg = '#ffffff' if dark else '#101c25'
    cw, cb = contrast(h, '#ffffff'), contrast(h, '#101c25')
    return (f'<div class="sw" style="background:{h};color:{fg}"><b>{label}</b><span>{h}</span>'
            f'<em>{cw:.1f} on white · {cb:.1f} on navy</em>{f"<i>{sub}</i>" if sub else ""}</div>')


def write_html(data):
    f = data['families']
    rows = ''.join(
        f'<section><h2>{name.title()} <small>{data["roles"][name]["role"]}</small></h2><p>{data["roles"][name]["use"]}</p>'
        f'<div class="scale">{"".join(swatch(h, str(st), "anchor" if st in ANCHORS[name] else "") for st, h in sc.items())}</div></section>'
        for name, sc in f.items())
    func = ''.join(f'<div class="func"><h3>{k.title()}</h3><div class="fsw" style="background:{v["surface"]};border:2px solid {v["border"]}">'
                   f'<span style="color:{v["text"]}">Message text {v["text"]} · {contrast(v["text"], v["surface"]):.1f}:1</span>'
                   f'<b style="background:{v["strong"]}">Action</b></div></div>' for k, v in data['functional'].items())
    cat = ''.join(f'<div class="viz" style="background:{h}"><span>{n}<br>{h}</span></div>'
                  for h, n in zip(data['dataviz']['categorical'], data['dataviz']['categorical_names']))
    seq = ''.join(f'<div style="background:{h}"></div>' for h in data['dataviz']['sequential'])
    div = ''.join(f'<div style="background:{h}"></div>' for h in data['dataviz']['diverging'])
    usage = ''.join(f'<div style="flex:{p};background:{h};color:{"#fff" if luminance(h) < .3 else "#101c25"};{"border:1px solid #cbd6dc;" if h == "#ffffff" else ""}"><span>{n}<br>{p}%</span></div>' for n, p, h in data['usage'])
    rules = ''.join(f'<li>{r}</li>' for r in data['rules'])
    pairs = [('Body text', f['navy'][900], '#ffffff'), ('Secondary text', f['steel'][700], '#ffffff'), ('Link (deep signal)', f['signal'][700], '#ffffff'),
             ('Text on navy', '#ffffff', f['navy'][900]), ('Lead on navy', '#c9d6de', f['navy'][900]), ('Signal on navy', f['signal'][300], f['navy'][900]),
             ('Heritage ink on paper', f['heritage'][700], f['heritage'][100]), ('Steel-400 on white (avoid for text)', f['steel'][400], '#ffffff')]
    ptable = ''.join(f'<tr><td><span class="chip" style="background:{bg};color:{fg}">Aa</span></td><td>{n}</td><td>{fg} on {bg}</td>'
                     f'<td><b>{contrast(fg, bg):.1f}:1</b></td><td>{"AAA" if contrast(fg, bg) >= 7 else "AA" if contrast(fg, bg) >= 4.5 else "Large text only" if contrast(fg, bg) >= 3 else "Not for text"}</td></tr>'
                     for n, fg, bg in pairs)
    html = f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Data Haven Labs colour map</title>
<style>
@font-face{{font-family:Archivo;src:url(../public/font-archivo.woff2);font-weight:100 900;font-stretch:62% 125%}}
body{{margin:0;font:15px/1.5 Archivo,system-ui,sans-serif;color:#101c25;background:#fff}}
header{{background:#101c25;color:#e9eff2;padding:48px 6vw 40px}} header h1{{font-stretch:70%;font-size:56px;line-height:1;margin:0 0 10px;color:#fff}}
header p{{max-width:62ch;color:#c9d6de;margin:0}} main{{padding:24px 6vw 64px}}
h2{{font-stretch:80%;font-size:28px;margin:40px 0 4px}} h2 small{{font-size:15px;font-stretch:100%;font-weight:500;color:#4f606c;margin-left:8px}}
section>p{{margin:0 0 14px;color:#4f606c;max-width:80ch}}
.scale{{display:grid;grid-template-columns:repeat(11,minmax(0,1fr));gap:4px}}
.sw{{min-height:120px;padding:10px;display:flex;flex-direction:column;gap:2px;font-size:12px;border-radius:2px}}
.sw b{{font-size:15px}} .sw em{{font-style:normal;opacity:.8;margin-top:auto}} .sw i{{font-style:normal;font-size:11px;opacity:.75}}
.funcs{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}} .func h3{{margin:0 0 6px;font-size:15px}}
.fsw{{padding:14px;display:flex;justify-content:space-between;align-items:center;gap:8px;border-radius:2px}} .fsw b{{color:#fff;padding:6px 10px;border-radius:2px;font-size:13px}}
.vizrow{{display:flex;gap:4px}} .viz{{flex:1;height:90px;display:flex;align-items:flex-end;padding:8px;color:#fff;font-size:12px}}
.ramp{{display:flex;height:34px;margin:8px 0 4px}} .ramp div{{flex:1}}
.usage{{display:flex;height:90px;gap:3px}} .usage div{{display:flex;align-items:flex-end;padding:8px;font-size:12px;min-width:0}}
ol{{max-width:90ch}} li{{margin:6px 0}} table{{border-collapse:collapse;width:100%;max-width:900px}} td{{padding:8px 12px 8px 0;border-bottom:1px solid #cbd6dc}}
.chip{{display:inline-grid;place-items:center;width:44px;height:30px;font-weight:700;border:1px solid #cbd6dc}}
@media(max-width:900px){{.scale{{grid-template-columns:repeat(4,1fr)}}.funcs{{grid-template-columns:1fr 1fr}}}}
</style>
<header><h1>Colour map</h1><p>Data Haven Labs brand standards, edition 0.9 (RC13). Four colour families built on perceptually even OKLab steps, with functional, data-visualization and photography guidance. Contrast ratios are WCAG 2.2.</p></header>
<main>
<h2>Proportion <small>how much of each family a typical page shows</small></h2><div class="usage">{usage}</div>
{rows}
<h2>Text pairings <small>contrast checked</small></h2><table>{ptable}</table>
<h2>Functional <small>interface states only</small></h2><div class="funcs">{func}</div>
<h2>Data visualization</h2><p style="color:#4f606c">Categorical, in order of use</p><div class="vizrow">{cat}</div>
<p style="color:#4f606c;margin-top:16px">Sequential (navy 100 to 900)</p><div class="ramp">{seq}</div>
<p style="color:#4f606c">Diverging (brick to steel blue)</p><div class="ramp">{div}</div>
<h2>Rules</h2><ol>{rules}</ol>
</main></html>'''
    (ROOT / 'internal' / 'brand-color-map.html').write_text(html)


if __name__ == '__main__':
    d = build()
    write_css(d)
    write_html(d)
    for name, sc in d['families'].items():
        print(f'{name:9s}', ' '.join(sc.values()))
