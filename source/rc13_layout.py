"""RC13 layout system: three header modes and the essay layout.

Header modes
  cinematic  section landings (and Heritage): the lead photograph runs the full width of the page
             behind the title, in the homepage's language.
  split      second-level pages: title left, photograph right, overlapping the band (the default).
  doc        controlled documents: no photograph; a drafting-grid band with a document-control strip
             (reference, revision, issue date, status, custodian) parsed from the page deck.
  plain      anything else without a photograph (tools, layer pages, utility pages).

Essay layout (Heritage, What we do, The Convergence Initiative)
  No sidebar. Photographed sections become full-bleed bands with the heading set over the image;
  runs of two or three photographed sections become a diptych/triptych; the four HAVEN generations
  become a timeline; a short standalone question becomes a pull quote.
"""
import re
from html import escape as e

CINEMATIC = {'organization', 'technology', 'applications', 'development', 'resources', 'perspectives',
             'organization/heritage', 'organization/capabilities'}
DOC_PATHS = {'resources/revisions', 'resources/terminology', 'resources/faq', 'resources/precedence',
             'resources/standards'}
ESSAY = {'organization/heritage', 'organization/convergence'}
GEN = re.compile(r'^(First|Second|Third|Fourth) generation\s+—\s+(\d{4})(.*)$')


def head_mode(path, d):
    hero = d.get('hero')
    if hero and path in CINEMATIC:
        return 'cinematic'
    if hero:
        return 'split'
    if d.get('kind') in ('standard', 'archive') or re.match(r'^(DHLAB-|CTR-|RDR-)', d.get('deck', '')) or path in DOC_PATHS:
        return 'doc'
    return 'plain'


def cinematic_media(key):
    from rc10_home import _pic
    return f'<div class="head-media">{_pic(key, "100vw", priority=True)}</div>'


def _label(v):
    if re.match(r'^(DHLAB-|CTR-|RDR-)', v):
        return 'Reference', v
    m = re.match(r'^Revision\s+(.+)$', v)
    if m:
        return 'Revision', m.group(1)
    if re.match(r'^\d{1,2} [A-Z][a-z]+ \d{4}$', v) or re.match(r'^[A-Z][a-z]+ \d{4}$', v):
        return 'Issued', v
    if re.match(r'^\d{4}(–\d{4})?$', v):
        return 'Period', v
    if re.match(r'^[A-Z] — ', v) or re.search(r'\b(record|reference)\b', v, re.I) and len(v) < 40:
        return 'Status', v
    if v.startswith('Generation'):
        return 'Scope', v
    if '&' in v:
        return 'Custodian', v
    if v.startswith('The Data Haven'):
        return 'Issued by', v
    return 'Series', v.rstrip('.')


def doc_control(deck):
    parts = [p.strip() for p in re.split(r'\s+·\s+|\s+/\s+', deck) if p.strip()]
    if len(parts) < 2:
        return ''
    cells = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in map(_label, parts))
    return f'<dl class="doc-control">{cells}</dl>'


def _paras(t, prose_links):
    out = []
    for par in t.split('\n\n'):
        plain = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', par).strip()
        if plain.endswith('?') and len(plain) < 170 and plain.count('. ') == 0:
            out.append(f'<blockquote class="pull"><p>{prose_links(par)}</p></blockquote>')
        else:
            out.append(f'<p>{prose_links(par)}</p>')
    return ''.join(out)


def _caption(key):
    from rc7_editorial import CAPTIONED
    from rc12_photos import PHOTOS
    return f'<figcaption class="band-cap">{e(PHOTOS[key][1])}</figcaption>' if key in CAPTIONED else ''


def render_essay(path, items, prose_links):
    from rc10_home import _pic
    out, i = [], 0
    while i < len(items):
        sid, h, t, key = items[i]
        if GEN.match(h):
            run = []
            while i < len(items) and GEN.match(items[i][1]):
                run.append(items[i]); i += 1
            lis = []
            for rsid, rh, rt, _ in run:
                m = GEN.match(rh)
                lis.append(f'<li><span class="tl-year">{m.group(2)}</span><h3 id="{rsid}">{e(m.group(1))} generation'
                           f'{e(m.group(3)) if m.group(3).strip() else ""}</h3>{_paras(rt, prose_links)}</li>')
            out.append(f'<section class="essay-timeline" aria-label="HAVEN generations"><ol class="timeline">{"".join(lis)}</ol></section>')
            continue
        if key:
            run = [items[i]]
            while i + len(run) < len(items) and items[i + len(run)][3] and len(run) < 3 and not GEN.match(items[i + len(run)][1]):
                run.append(items[i + len(run)])
            if len(run) >= 2 and path == 'organization/capabilities':
                cols = ''.join(f'<div class="multi-item"><figure class="multi-media">{_pic(k, "(max-width: 900px) 100vw, 33vw")}</figure>'
                               f'<h2 id="{s}">{e(hh)}</h2>{_paras(tt, prose_links)}</div>' for s, hh, tt, k in run)
                out.append(f'<section class="essay-multi n{len(run)}">{cols}</section>')
                i += len(run)
                continue
            out.append(f'<section class="essay-band reveal"><figure class="band-media">{_pic(key, "100vw")}{_caption(key)}</figure>'
                       f'<div class="band-head"><div class="wrap"><h2 id="{sid}">{e(h)}</h2></div></div></section>'
                       f'<div class="prose essay-text">{_paras(t, prose_links)}</div>')
            i += 1
            continue
        out.append(f'<section class="prose essay-text"><h2 id="{sid}">{e(h)}</h2>{_paras(t, prose_links)}</section>')
        i += 1
    return ''.join(out)


def breakout(key):
    """A wide photograph that leaves the text column and runs to the right edge of the page."""
    from rc10_home import _pic
    return f'<figure class="breakout reveal">{_pic(key, "(max-width: 800px) 100vw, 75vw")}</figure>'
