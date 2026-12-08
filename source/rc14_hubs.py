"""RC14 section hubs: Technology, Applications, Development and Perspectives.

The section landings were a cinematic head and a few short paragraphs: the most visited pages after the homepage,
and the least designed. Each is now a hub: a serif statement with a short introduction, then the section's pages
in groups, each card showing the page's own photograph or figure and the line that says what the page answers.
The hub previews the whole section, so the visitor can see how much there is before choosing.
"""
import re
from html import escape as e

HUBS = {
    'technology': dict(
        statement='One architecture, four reference families, and a published account of where both stop.',
        body=['HAVEN describes an arrangement at four levels, what it is built from, how its parts depend on one another, how it is described and what it is needed for, so that a change at one level is not mistaken for a change at another. Five layers carry those distinctions, and four reference families express them.',
              'Revision 4.2 of the [General Architecture Overview](resources/architecture-reference) is the definitive account of the current generation.'],
        links=[('HAVEN at a glance', 'technology/at-a-glance'), ('Compare the families', 'technology/configurations/compare')],
        # Ambiguous design: a "by the numbers" band whose numbers count the organization's own taxonomy.
        figures=[('Layers', '5', 'From the foundational substrate to the application environment.'),
                 ('Levels of comparison', '4', 'Structure, relationships, representation and significance in use.'),
                 ('Reference families', '4', 'Each built for a different kind of change.'),
                 ('Published variants', '11', 'RC-330 is unassigned.')],
        groups=[('The architecture', ['technology/at-a-glance', 'technology/haven', 'technology/haven/substrate', 'technology/haven/ric', 'technology/haven/scl', 'technology/haven/arl']),
                ('Reference families', ['technology/configurations', 'technology/configurations/rc-100', 'technology/configurations/rc-200', 'technology/configurations/rc-300', 'technology/configurations/rc-400', 'technology/configurations/assess']),
                ('Boundaries and direction', ['technology/interoperability', 'technology/limitations', 'technology/roadmap'])]),
    'applications': dict(
        statement='Four kinds of environment, and a worked scenario for each.',
        body=['Application notes are written for engineers deciding where to start. Each opens with a configuration brief, records what the first assessment established, and names the reference family it led to, along with whatever was still open at the time.',
              'Not sure which kind of environment you have? The [assessment](technology/configurations/assess) asks two questions and then checks the fit.'],
        links=[('HAVEN in practice', 'applications/in-practice'), ('Operational environments', 'applications/environments')],
        groups=[('Start here', ['applications/in-practice', 'applications/environments']),
                ('Application notes', ['applications/infrastructure', 'applications/adaptive', 'applications/distributed', 'development/transition-reference'])]),
    'development': dict(
        statement='From requirements to acceptance, with a record at every stage.',
        body=['Every requirement describes a result someone wants. We start by asking what has to be true for that result to be useful, record where each requirement came from, and keep evidence in states rather than percentages.',
              'An engagement can stop after any stage without losing its work. [Working with Data Haven Labs](development/engagement) shows how.'],
        links=[('Working with us', 'development/engagement'), ('Technical deliverables', 'development/deliverables')],
        groups=[('Working with us', ['development/engagement', 'development/deliverables']),
                ('Method and evidence', ['development/methodology', 'development/validation', 'development/maturity']),
                ('Change and integration', ['development/configuration', 'development/integration', 'development/transition-reference'])]),
    'perspectives': dict(
        statement='Short essays from the technical domains, with the numbers shown.',
        body=['What does a test actually prove? When does a second backup become a liability? Why can a faster stage leave a line exactly as slow as before? Each essay works through a real example and ends with what it means in practice.',
              'The reliability essay is the most quantitative; the essay on systems and their representations is the most general.'],
        links=[('When redundancy introduces new failure modes', 'perspectives/redundancy')],
        groups=[('Technical perspectives', ['perspectives/redundancy', 'perspectives/compatibility', 'perspectives/local-optimization', 'perspectives/system-model', 'perspectives/technical-completion']),
                ('Institutional position', ['perspectives/simplification'])]),
}

TILE = {'technology/configurations': 'RC-100 to RC-400', 'technology/configurations/assess': 'OE-A to OE-X',
        'development/maturity': 'RMC[6:4:2]', 'technology/configurations/compare': 'RC-100 to RC-400'}
CODE = re.compile(r'\b(AN-\d{3}|TP-\d{3}|IP-\d{3}|MD-\d{3}|RC-\d00|(?:RIC|SCL|ARL|FS)\b)')


def _media(q, P):
    from rc10_home import _pic
    from rc13_visuals import LAYER_PAGES
    from rc14_figures import family_img
    d = P[q]
    if q in LAYER_PAGES:
        return f'<img src="/assets/haven-layer-{LAYER_PAGES[q][0]}.svg" alt="" loading="lazy">'
    if q.startswith('technology/configurations/rc-'):
        return family_img(q[-3:])
    if q == 'technology/haven':
        return '<img src="/assets/haven-architecture.svg" alt="" loading="lazy">'
    if d.get('hero'):
        return _pic(d['hero'], '(max-width: 600px) 100vw, (max-width: 900px) 50vw, 22vw')
    code = TILE.get(q) or (CODE.search(d['deck'] + ' ' + d['title']) or [None])[0]
    return f'<div class="hub-tile" aria-hidden="true"><span>{e(code or d["title"].split()[0])}</span></div>'


def _label(q, P, section_label):
    d = P[q]
    code = (CODE.search(d['deck']) or [None])[0]
    sec = section_label(q.split('/')[0])
    return f'{sec} · {code}' if code and code not in ('RC-100', 'RC-200', 'RC-300', 'RC-400') else sec


def render_hub(path, P, section_label):
    from rc13_keypages import intro
    h = HUBS[path]
    out = [intro(h['statement'], h['body'], h['links'])]
    if h.get('figures'):
        cells = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd><p>{e(c)}</p></div>' for a, b, c in h['figures'])
        out.append(f'<section class="kp-figures"><dl class="hx-figures">{cells}</dl></section>')
    for title, children in h['groups']:
        cards = ''.join(f'<a class="hub-card" href="/{q}/"><figure>{_media(q, P)}</figure><div><small>{e(_label(q, P, section_label))}</small>'
                        f'<h3>{e(P[q]["title"])}</h3><p>{e(P[q].get("ask") or P[q]["deck"])}</p></div></a>' for q in children)
        sid = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
        out.append(f'<section class="hub-group"><h2 id="{sid}">{e(title)}</h2><div class="hub-grid">{cards}</div></section>')
    return ''.join(out)


def search_sections(path):
    h = HUBS[path]
    return [(h['statement'], ' '.join(re.sub(r'\[([^\]]+)\]\([a-z0-9/-]+\)', r'\1', b) for b in h['body']))]
