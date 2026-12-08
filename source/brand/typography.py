"""Data Haven Labs typography system (RC13).

Single source of truth for type. Writes:
  public/site.css                       token block between /* @type-map */ markers
  internal/brand-typography.html        visual specification (internal, not deployed)

Principles
- Two typefaces and one wordmark. Archivo (variable width and weight) is the institution: interface,
  headings and display. Source Serif 4 is the voice: heritage, archive records, essays, statements,
  quotes. Syncopate exists only inside the outlined wordmark.
- Hierarchy comes from width before weight: display is condensed (72%), titles semi-condensed (86%),
  reading text at normal width. One family therefore yields three distinct registers.
- Twelve sizes, four Archivo weights, two serif weights, three widths, six line-heights. Nothing else.

Run: python3 source/brand/typography.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

SIZES = [  # token, css value, px at 1440 (approx), role
    ('micro', '.8125rem', '13', 'Captions, meta lines, legal, axis labels, code chips'),
    ('small', '.9375rem', '15', 'Secondary text, navigation, tables, buttons, card descriptions'),
    ('body', '1.0625rem', '17', 'Reading text (Archivo)'),
    ('body-serif', '1.15rem', '18.4', 'Reading text (Source Serif): optically matches Archivo 17'),
    ('lead', '1.25rem', '20', 'Lead paragraphs, small titles, decks under titles'),
    ('title', '1.5625rem', '25', 'Card and module titles (h3)'),
    ('h2', 'clamp(1.75rem, 1.35rem + 1.2vw, 2.45rem)', '28–39', 'Content headings (h2)'),
    ('section', 'clamp(2.25rem, 1.5rem + 2.4vw, 3.6rem)', '36–58', 'Section headings on designed pages'),
    ('display', 'clamp(2.8rem, 1.6rem + 4.4vw, 5.2rem)', '45–83', 'Page titles (h1)'),
    ('hero', 'clamp(3.2rem, 1rem + 6.6vw, 7.6rem)', '51–122', 'Homepage headline only'),
    ('statement', 'clamp(1.9rem, 1.1rem + 2.6vw, 3.4rem)', '30–54', 'Positioning statements and pull quotes'),
    ('figure', 'clamp(2.6rem, 1.8rem + 2.6vw, 4.4rem)', '42–70', 'Large numerals: key figures, timeline years, step numbers'),
]
WEIGHTS = [('regular', 400, 'Reading text'), ('medium', 560, 'Interface emphasis: links in lists, labels, buttons'),
           ('semibold', 640, 'Titles (h3, h4), table heads'), ('bold', 700, 'Display: h1, h2, section heads, numerals'),
           ('serif', 400, 'Serif text'), ('serif-display', 540, 'Serif headings and statements')]
WIDTHS = [('text', '100%', 'Reading text and interface'), ('title', '86%', 'Titles, table heads, labels that need presence'),
          ('display', '72%', 'Display sizes: h1, h2, section heads, numerals')]
LEADING = [('display', '.98', 'Display and hero'), ('heading', '1.08', 'h2 and section heads'), ('title', '1.25', 'Titles and statements'),
           ('ui', '1.4', 'Captions, meta, compact interface text'), ('text', '1.6', 'Archivo reading text'), ('serif', '1.7', 'Serif reading text')]
TRACKING = [('display', '-.012em'), ('text', '0'), ('micro', '.01em')]

ROLES = [  # name, family, size, weight, width, leading, example
    ('Homepage headline', 'sans', 'hero', 'bold', 'display', 'display', 'Better systems. Not more systems.'),
    ('Page title (h1)', 'sans', 'display', 'bold', 'display', 'display', 'What we do'),
    ('Section heading', 'sans', 'section', 'bold', 'display', 'heading', 'How a programme of work unfolds'),
    ('Content heading (h2)', 'sans', 'h2', 'bold', 'display', 'heading', 'Separate the parts from their relationships'),
    ('Title (h3)', 'sans', 'title', 'semibold', 'title', 'title', 'Systems architecture'),
    ('Small title (h4)', 'sans', 'lead', 'semibold', 'title', 'title', 'Questions we ask'),
    ('Lead', 'sans', 'lead', 'regular', 'text', 'text', 'Three areas of development, one common architecture.'),
    ('Body', 'sans', 'body', 'regular', 'text', 'text', 'Replace one component and the components around it notice.'),
    ('Secondary', 'sans', 'small', 'regular', 'text', 'text', 'Comparative characterization at the reference-family level.'),
    ('Interface label', 'sans', 'small', 'medium', 'text', 'ui', 'Download PDF'),
    ('Caption / meta', 'sans', 'micro', 'regular', 'text', 'ui', 'DHLAB-AR-001 · Revision 4.2 · 04 November 2026'),
    ('Key figure', 'sans', 'figure', 'bold', 'display', 'display', '1998'),
    ('Serif display', 'serif', 'section', 'serif-display', 'text', 'heading', 'From the early web to HAVEN'),
    ('Statement / quote', 'serif', 'statement', 'serif', 'text', 'title', 'A faster component rarely makes a faster system on its own.'),
    ('Serif body', 'serif', 'body-serif', 'serif', 'text', 'serif', 'In 1998, a group of young technologists in Melbourne began working with the emerging web.'),
]

PAIRING = (
    'Archivo and Source Serif 4 are the two brand typefaces; how they work together is as much the identity as either face. '
    'Archivo, an engineered grotesque with a variable width axis, carries the institution: condensed and bold for statements of fact, '
    'normal width for reading and interface. Source Serif 4 carries the voice: statements, quotes, heritage and essays. '
    'Their x-heights are close, their construction is rational and sharp, and Source Serif is set 8% larger at body sizes so the two read as equals. '
    'The wordmark (Syncopate, outlined) is the deliberate exception: wide, spaced capitals that answer the condensed headlines with the opposite proportion '
    'and the same geometric construction. Alternatives tested: Newsreader (more distinctive, but its small x-height reads small at body sizes) and '
    'Literata (warmer, more bookish). Source Serif 4 was kept for the best balance of complement and readability.'
)

RULES = [
    'Never introduce a third typeface. Variety comes from width (72 / 86 / 100) and from the serif voice.',
    'Display and section headings are condensed and bold; titles semi-condensed and semibold; reading text is never condensed.',
    'The serif is a voice, not decoration: heritage, archive records, essays, statements and quotes. It never appears in interface controls.',
    'Sentence case everywhere. No all-caps labels, no letter-spaced eyebrows. The only capitals are the wordmark and document codes.',
    'Reading measure 60–75 characters (Archivo) and 55–70 (serif). Serif body sets 8% larger than Archivo body to match x-height.',
    'Figures in tables, codes and dates use tabular numerals.',
    'Minimum size 13 px; interface text 15 px; inputs 16 px or larger so phones do not zoom.',
]


def tokens():
    L = ['/* @type-map: generated by source/brand/typography.py; edit there, not here */']
    L.append('  ' + ' '.join(f'--fs-{k}:{v};' for k, v, _, _ in SIZES))
    L.append('  ' + ' '.join(f'--fw-{k}:{v};' for k, v, _ in WEIGHTS))
    L.append('  ' + ' '.join(f'--fx-{k}:{v};' for k, v, _ in WIDTHS))
    L.append('  ' + ' '.join(f'--lh-{k}:{v};' for k, v, _ in LEADING))
    L.append('  ' + ' '.join(f'--tr-{k}:{v};' for k, v in TRACKING))
    L.append('/* @type-map-end */')
    return '\n'.join(L)


def write_css():
    p = ROOT / 'public' / 'site.css'
    s = p.read_text()
    block = tokens()
    if '/* @type-map' in s:
        s = re.sub(r'/\* @type-map:.*?/\* @type-map-end \*/', lambda m: block, s, flags=re.S)
    else:
        s = s.replace('/* @color-map-end */', '/* @color-map-end */\n' + block, 1)
    p.write_text(s)


def write_html():
    sz = {k: v for k, v, _, _ in SIZES}
    wt = {k: v for k, v, _ in WEIGHTS}
    wd = {k: v for k, v, _ in WIDTHS}
    ld = {k: v for k, v, _ in LEADING}
    fam = {'sans': "Archivo, system-ui, sans-serif", 'serif': "'Source Serif', Georgia, serif"}
    rows = ''.join(
        f'<tr><td class="meta"><b>{n}</b><br>{"Archivo" if f == "sans" else "Source Serif 4"} · {next(p for k, v, p, _ in SIZES if k == s)} px · {wt[w]} · {wd[x]} · {ld[l]}</td>'
        f'<td><div style="font-family:{fam[f]};font-size:{sz[s]};font-weight:{wt[w]};font-stretch:{wd[x]};line-height:{ld[l]};'
        f'letter-spacing:{"-.012em" if x == "display" else "0"};color:#101c25;max-width:30ch">{ex}</div></td></tr>'
        for n, f, s, w, x, l, ex in ROLES)
    scale = ''.join(f'<div class="step"><span style="font-size:{v}">Aa</span><b>{k}</b><em>{px} px</em><i>{r}</i></div>' for k, v, px, r in SIZES)
    widths = ''.join(f'<div class="w"><span style="font-stretch:{v};font-weight:{700 if k == "display" else 640 if k == "title" else 400}">Relationships</span><b>{v}</b><i>{r}</i></div>' for k, v, r in WIDTHS)
    rules = ''.join(f'<li>{r}</li>' for r in RULES)
    html = f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Data Haven Labs typography</title>
<style>
@font-face{{font-family:Archivo;src:url(../public/font-archivo.woff2);font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:"Source Serif";src:url(../public/font-source-serif.woff2);font-weight:200 900}}
body{{margin:0;font:16px/1.55 Archivo,system-ui,sans-serif;color:#101c25}}
header{{background:#101c25;color:#c9d6de;padding:48px 6vw 40px}} header h1{{color:#fff;font-stretch:72%;font-weight:700;font-size:64px;line-height:.98;margin:0 0 12px;letter-spacing:-.012em}}
header p{{max-width:66ch;margin:0}} main{{padding:24px 6vw 72px}}
h2{{font-stretch:72%;font-weight:700;font-size:34px;margin:48px 0 16px;letter-spacing:-.012em}}
.fams{{display:grid;grid-template-columns:repeat(3,1fr);gap:4px}} .fam{{background:#e9eff2;padding:24px}} .fam .big{{font-size:64px;line-height:1}}
.fam b{{display:block;margin-top:14px}} .fam p{{margin:4px 0 0;color:#4f606c;font-size:15px}}
table{{border-collapse:collapse;width:100%}} td{{padding:16px 24px 16px 0;border-bottom:1px solid #cbd6dc;vertical-align:middle}} td.meta{{width:280px;font-size:13px;color:#4f606c;line-height:1.5}} td.meta b{{color:#101c25;font-size:15px}}
.scale{{display:grid;grid-template-columns:repeat(6,1fr);gap:4px}} .step{{background:#f5f8fa;padding:14px;min-height:150px;display:flex;flex-direction:column;overflow:hidden}}
.step span{{line-height:1;font-weight:640;font-stretch:86%;flex:1;display:flex;align-items:flex-end}} .step b{{margin-top:8px}} .step em{{font-style:normal;color:#4f606c;font-size:13px}} .step i{{font-style:normal;color:#4f606c;font-size:12px;line-height:1.35;margin-top:4px}}
.widths{{display:grid;grid-template-columns:repeat(3,1fr);gap:4px}} .w{{background:#f5f8fa;padding:20px}} .w span{{font-size:44px;display:block;line-height:1.1}} .w b{{display:block;margin-top:8px}} .w i{{font-style:normal;color:#4f606c;font-size:14px}}
ol{{max-width:90ch}} li{{margin:6px 0}}
@media(max-width:900px){{.fams,.widths{{grid-template-columns:1fr}}.scale{{grid-template-columns:repeat(2,1fr)}}td.meta{{width:140px}}}}
</style>
<header><h1>Typography</h1><p>Data Haven Labs brand standards, edition 0.9 (RC13). Two typefaces and one wordmark; twelve sizes, four weights, three widths. The aim is that nobody notices the type: everything simply looks right.</p></header>
<main>
<h2>Typefaces</h2><div class="fams">
<div class="fam"><div class="big" style="font-stretch:72%;font-weight:700">Aa</div><b>Archivo</b><p>The institution. Interface, headings and display. Variable width 62–125% and weight 100–900; we use three widths and four weights.</p></div>
<div class="fam"><div class="big" style="font-family:'Source Serif',Georgia,serif;font-weight:540">Aa</div><b>Source Serif 4</b><p>The voice. Heritage, archive records, essays, statements and quotes. Two weights.</p></div>
<div class="fam" style="background:#101c25;color:#fff"><img src="../public/wordmark-light.svg" alt="DATA HAVEN LABS" style="height:22px;margin:22px 0 20px"><b>Syncopate (wordmark only)</b><p style="color:#c9d6de">Outlined in the logo files. Never set as live text.</p></div></div>
<h2>The pairing</h2><p style="max-width:80ch">{PAIRING}</p>
<h2>Roles</h2><table>{rows}</table>
<h2>Size scale</h2><div class="scale">{scale}</div>
<h2>Width is hierarchy</h2><div class="widths">{widths}</div>
<h2>Rules</h2><ol>{rules}</ol>
</main></html>'''
    (ROOT / 'internal' / 'brand-typography.html').write_text(html)


if __name__ == '__main__':
    write_css()
    write_html()
    print('typography tokens and specification written')
