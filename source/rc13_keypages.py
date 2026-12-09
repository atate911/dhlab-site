"""Key pages: About Data Haven Labs, What we do, HAVEN at a glance (designed in RC13, revised in RC14).

RC14 (internal/rc14-editorial.md): no identity questions on these first clicks; each page teaches a different
principle; HAVEN at a glance is built on the four levels HAVEN already defines (C0 to C3).

These are the likely first clicks from the homepage, so each is designed rather than generated from the
section template (brief: internal/rc13-key-pages.md). Each page has structured content rendered into
bespoke modules, plus plain-text sections for site search (search_sections).
"""
import re
from html import escape as e

KEY_PAGES = {'organization', 'organization/capabilities', 'technology/at-a-glance'}


def _l(text):
    """Inline [label](path) links to anchors."""
    def sub(m):
        return f'<a href="/{m.group(2)}/">{e(m.group(1))}</a>'
    out, pos = [], 0
    for m in re.finditer(r'\[([^\]]+)\]\(([a-z0-9/-]+)\)', text):
        out.append(e(text[pos:m.start()])); out.append(sub(m)); pos = m.end()
    out.append(e(text[pos:]))
    return ''.join(out)


def _plain(text):
    return re.sub(r'\[([^\]]+)\]\(([a-z0-9/-]+)\)', r'\1', text)


def _pic(key, sizes='(max-width: 900px) 100vw, 50vw'):
    from rc10_home import _pic as pic
    return pic(key, sizes)


def intro(statement, body, links):
    ls = ''.join(f'<li><a href="/{p}/">{e(t)}</a></li>' for t, p in links)
    return (f'<section class="kp-intro"><p class="kp-statement">{e(statement)}</p>'
            f'<div class="kp-intro-body">{"".join(f"<p>{_l(b)}</p>" for b in body)}<ul class="kp-links">{ls}</ul></div></section>')


def figures(items=None, cls=''):
    items = items or [('Founded', '1998', 'A small team in Melbourne, Florida, and the early web.'),
                      ('Cities', '5', 'Melbourne, Boston, Little Rock, Jacksonville and Portland.'),
                      ('Disciplines', '8', 'Aviation, healthcare, transportation, imaging and more.'),
                      ('HAVEN', 'Gen 04', 'Our current architecture, with four reference families.')]
    cells = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd><p>{c}</p></div>' for a, b, c in items)
    return f'<section class="kp-figures{" " + cls if cls else ""}"><dl class="hx-figures">{cells}</dl></section>'


# What we do: the one oddity a skimmer meets on the second phone screen. Numbers are what skimmers read; the zero
# is a principled boast or an admission depending on the reader, and the note points at a record that never appears.
CAP_FIGURES = [('Areas of development', '3', 'Systems architecture, technical development and applied integration.'),
               ('Shared architecture', '1', 'HAVEN, in its fourth generation.'),
               ('Systems replaced', '0', 'Components are counted separately.')]


def heading(h, sub=None, link=None):
    lk = f'<a href="/{link[1]}/">{e(link[0])}</a>' if link else ''
    sb = f'<p>{_l(sub)}</p>' if sub else ''
    sid = re.sub(r'[^a-z0-9]+', '-', h.lower()).strip('-')
    return f'<div class="kp-head"><div><h2 id="{sid}">{e(h)}</h2>{sb}</div>{lk}</div>'


def paths(items, title='Where to go next'):
    cards = ''.join(f'<a class="kp-path" href="/{p}/"><figure>{media}</figure><div><h3>{e(t)}</h3><p>{e(d)}</p></div></a>'
                    for t, d, p, media in items)
    return f'<section class="kp-paths">{heading(title)}<div class="kp-path-grid">{cards}</div></section>'


def quote(text, cite=None, link=None):
    c = f'<footer>{_l(cite)}</footer>' if cite else ''
    return f'<section class="kp-quote"><blockquote><p>{e(text)}</p>{c}</blockquote></section>'


def steps(items, aria, codes=False):
    lis = ''.join(f'<li><span class="kp-step-n" aria-hidden="true">{i + 1}</span><h3>{e(t)}</h3><p>{_l(d)}</p>'
                  f'{"<p class=kp-codes>" + "".join(f"<span>{e(c)}</span>" for c in cs) + "</p>" if (codes and cs) else ""}</li>'
                  for i, (t, d, cs) in enumerate(items))
    return f'<ol class="kp-steps" aria-label="{e(aria)}">{lis}</ol>'


def img_media(src, alt=''):
    return f'<img src="/assets/{src}" alt="{e(alt)}" loading="lazy">'


def photo_media(key):
    return _pic(key, '(max-width: 900px) 100vw, 25vw')


# ================================================================ About Data Haven Labs
ABOUT_ROUTE = [
    ('us-melbourne', 'Melbourne, Florida', '1998', 'The early web, and the first problem we wrote down: changes that arrived intact and out of order.'),
    ('us-boston', 'Boston, Massachusetts', None, 'Infrastructure that outlives its assumptions, and why its purpose has to be written down.'),
    ('us-little-rock', 'Little Rock, Arkansas', None, 'A capability that worked as designed and spent most of the day waiting for its information.'),
    ('us-jacksonville', 'Jacksonville, Florida', None, 'A river gauge whose readings meant different things on different tides.'),
    ('us-portland', 'Portland, Oregon', None, 'Deciding which parts of a decade’s work were still serving a purpose.'),
]

ABOUT_DOMAINS = [
    ('SA', 'Systems Architecture', 'Defines the relationships the technology has to support, and which distinctions hold across every configuration.'),
    ('TD', 'Technical Development', 'Turns those distinctions into arrangements that can be evaluated, and keeps requirements reconciled as they move.'),
    ('AI', 'Applied Integration', 'Takes developed capability into the environments it was meant for, and finds out where it needs more work.'),
]

ABOUT_PRINCIPLES = [
    ('Understand the relationship', 'A faster component rarely makes a faster system on its own. More often it moves the bottleneck somewhere less visible.'),
    ('Preserve intent', 'Before anything is replaced, find out what it was there to do. The purpose can outlast the part, provided someone wrote it down.'),
    ('Distinguish capability from value', 'Capability only matters in the conditions where it can make a difference.'),
    ('Make change possible', 'A railway can renew every rail and keep its route. Close one station and the route changes without a single rail being touched.'),
]


def about(breakout):
    route = ''.join(f'<li><figure>{_pic(k, "(max-width: 900px) 50vw, 20vw")}</figure><h3>{e(c)}{f" <span>{y}</span>" if y else ""}</h3><p>{e(t)}</p></li>'
                    for k, c, y, t in ABOUT_ROUTE)
    doms = ''.join(f'<div class="kp-domain"><span class="kp-mono" aria-hidden="true">{c}</span><h3>{e(n)}</h3><p>{e(t)}</p></div>' for c, n, t in ABOUT_DOMAINS)
    prin = ''.join(f'<div><h3>{e(h)}</h3><p>{e(t)}</p></div>' for h, t in ABOUT_PRINCIPLES)
    return ''.join([
        intro('We help organizations improve the systems they already have.',
              ['Data Haven Labs works where equipment, information and expertise have to keep working together while something changes. For more than twenty-five years our teams have developed the architecture, methods and reference configurations for that moment, when starting over is expensive and getting it wrong is more expensive still.'],
              [('What we do', 'organization/capabilities'), ('HAVEN at a glance', 'technology/at-a-glance')]),
        figures(),
        f'<section class="kp-route">{heading("Our story, briefly", "Five cities and two questions. The first, in 1998, was what people could do together once distance stopped getting in the way. The second took longer to recognize: how to change a system without starting over.", ("Read the full story", "organization/heritage"))}<ol class="kp-route-list">{route}</ol>'
        f'<p class="kp-route-end">The <a href="/organization/convergence/">Convergence Initiative</a> brought that experience into a single development program. HAVEN followed in 2012, and its fourth generation in 2023.</p></section>',
        breakout,
        f'<section class="kp-org">{heading("How we are organized", "Three technical domains, each responsible for its own work and for the way that work meets the others.", ("Organizational structure", "organization/structure"))}'
        f'<div class="kp-domains">{doms}</div><div class="kp-process" aria-hidden="true"><span>Definition</span><span>Development</span><span>Application</span></div>'
        f'<p class="kp-support">Technical Standards &amp; Continuity keeps our conventions consistent, and Configuration &amp; Records Management keeps the records straight. Where a matter extends across the domains, the Office of Institutional Coordination determines which domain it belongs to, including whether it belongs to one.</p></section>',
        f'<section class="kp-principles">{heading("What we believe", None, ("All four principles", "organization/principles"))}<div class="kp-principle-grid">{prin}</div></section>',
        paths([('What we do', 'Three areas of development, one common architecture.', 'organization/capabilities', photo_media('us-controlroom')),
               ('HAVEN at a glance', 'The architecture at the heart of our work, in two minutes.', 'technology/at-a-glance', img_media('haven-layer-none.svg')),
               ('Our heritage', 'From Florida’s Space Coast to the Pacific Northwest.', 'organization/heritage', photo_media('us-oregonmap')),
               ('Working with us', 'How an engagement runs, and where it can stop.', 'development/engagement', photo_media('us-table'))]),
    ])


ABOUT_SEARCH = [
    ('We help organizations improve the systems they already have', 'Data Haven Labs works where equipment, information and expertise have to keep working together while something changes, developing architecture, methods and reference configurations.'),
    ('Our story, briefly', 'Five cities and two questions: what people could do together once distance stopped getting in the way, and how to change a system without starting over. Melbourne, Florida, 1998; Boston; Little Rock; Jacksonville; Portland. The Convergence Initiative, then HAVEN in 2012 and its fourth generation in 2023.'),
    ('How we are organized', 'Systems Architecture, Technical Development and Applied Integration, supported by Technical Standards & Continuity, Configuration & Records Management and the Office of Institutional Coordination.'),
    ('What we believe', 'Understand the relationship. Preserve intent. Distinguish capability from value. Make change possible.'),
]


# ================================================================ What we do
CAPS = [
    ('us-drafthands', 'Systems architecture', 'Find the dependencies before changing the design.',
     'Before a design changes, our architects map what each part relies on and what relies on it, including behavior that only appears under load or during a fault. Decisions about what can change are then made with the whole system in view.',
     ['Which relationships does this system actually depend on?', 'What can change without changing anything else?', 'Where does responsibility for a connection sit?'],
     ('Explore the HAVEN layers', 'technology/haven')),
    ('us-oscillograph', 'Technical development', 'Set the requirements and decide how to test them.',
     'Requirements, reference selection and acceptance each get their own stage, and evidence is recorded as it matures. It keeps testing honest: a result only counts if it answers the requirement that prompted it, under the conditions that matter.',
     ['Which requirement is this test really answering?', 'When is a result evidence, and evidence of what?', 'How far along are we, on each dimension?'],
     ('See how development runs', 'development')),
    ('us-insulators', 'Applied integration', 'Retain useful infrastructure where possible.',
     'If something already works, we start there. We treat integration as a relationship to be maintained, not an event with a date, and the handover record names who keeps the agreement between old and new parts current after the project team has left.',
     ['What should we keep, and why?', 'What does the new part inherit from the old one?', 'Who maintains the agreement after handover?'],
     ('Read the infrastructure example', 'applications/infrastructure')),
]

PROGRAMME = [
    ('Characterize the environment', 'Decide how much the arrangement will change, and how much its conditions of use will. The answer places the environment in one of four classes, or records that it cannot yet be placed.', ['OE-A', 'OE-B', 'OE-C', 'OE-D', 'OE-X']),
    ('Select a reference', 'Choose the reference family built for that kind of change, then the variant that keeps the distinction you need.', ['RC-100', 'RC-200', 'RC-300', 'RC-400']),
    ('Develop and evaluate', 'Build the arrangement and record the evidence as it matures, from characterized to established. Evidence states are not percentages of completion.', ['E0', 'E1', 'E2', 'E3', 'E4']),
    ('Integrate and sustain', 'Establish the relationship in its environment, then keep it maintained. This is the stage that is easiest to leave out of a plan.', ['IL-1', 'IL-2', 'IL-3', 'IL-4', 'IL-5']),
]

SECTORS = [
    ('Aviation', 'When information arrives can matter as much as what it says.'),
    ('Healthcare', 'Records that mean one thing apart can mean something new together.'),
    ('Emergency services', 'Independent capabilities have to work together, unrehearsed.'),
    ('Transportation', 'Continuity across places that are run separately.'),
    ('Digital communications', 'A message can arrive intact and still be misread.'),
    ('Imaging and analysis', 'The gap between information and what it shows.'),
    ('Education', 'Access to knowledge, and the harder work of understanding it.'),
    ('Artificial intelligence', 'Capability that depends on the conditions it is used in.'),
]

MATRIX = [  # (class, structural, contextual, family, gloss)
    ('OE-A', 'Limited', 'Limited', 'RC-100', 'Steady', 'The arrangement and its conditions both hold.'),
    ('OE-B', 'Extended', 'Limited', 'RC-200', 'Growing', 'The arrangement grows; the purpose holds.'),
    ('OE-C', 'Limited', 'Extended', 'RC-300', 'Shifting', 'Same arrangement, changing requirements.'),
    ('OE-D', 'Extended', 'Extended', 'RC-300 / RC-400', 'Moving', 'Both are changing at once.'),
]


def capabilities():
    chapters = []
    for i, (key, title, lead, body, qs, link) in enumerate(CAPS):
        q = ''.join(f'<li>{e(x)}</li>' for x in qs)
        sid = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
        chapters.append(f'<section class="kp-chapter{" flip" if i % 2 else ""}"><figure class="kp-chapter-media reveal">{_pic(key)}</figure>'
                        f'<div class="kp-chapter-text"><h2 id="{sid}">{e(title)}</h2><p class="kp-lead">{e(lead)}</p><p>{e(body)}</p>'
                        f'<h3>Questions we ask</h3><ul class="kp-questions">{q}</ul><a class="kp-more" href="/{link[1]}/">{e(link[0])}</a></div></section>')
    cells = ''.join(f'<a class="kp-cell" href="/technology/configurations/{"rc-" + fam[3:6]}/"><strong>{e(name)}</strong><span>{e(g)}</span><em>Start with {e(fam)}</em><small>{c}</small></a>'
                    for c, s, x, fam, name, g in MATRIX)
    sectors = ''.join(f'<li><h3>{e(n)}</h3><p>{e(t)}</p></li>' for n, t in SECTORS)
    return ''.join([
        intro('Change one part of a complex system and the rest of it notices.',
              ['Our work starts with that reaction and the dependencies behind it. Some are physical and some are about timing. Some exist only in the way an operator has learned to read a gauge, and many were never written into a specification.',
               'Three areas of development share one architecture, [HAVEN](technology/at-a-glance), so what one team learns about a system is recorded in a form the other two can use.'],
              [('HAVEN at a glance', 'technology/at-a-glance'), ('Our principles', 'organization/principles')]),
        figures(CAP_FIGURES, 'kp-figures-3'),
        ''.join(chapters),
        f'<section class="kp-sectors">{heading("Where our experience comes from", "Eight disciplines, five cities and more than twenty-five years of work.", ("Our heritage", "organization/heritage"))}'
        f'<ul class="kp-sector-grid">{sectors}</ul>'
        f'<p class="kp-finding">Across all eight, one thing predicted the right architecture more reliably than the industry did: how the environment changes. So that is how we classify the work.</p></section>',
        f'<section class="kp-matrix">{heading("Where the work applies", "Two kinds of change, four kinds of environment. Each suggests where to start.", ("Operational environments", "applications/environments"))}'
        f'<div class="kp-matrix-wrap"><div class="kp-axis-y"><span>Contextual variability</span><em>Limited → Extended</em></div>'
        f'<div class="kp-grid">{cells}</div><div class="kp-axis-x"><span>Structural variability</span><em>Limited → Extended</em></div></div>'
        f'<p class="kp-note">Not sure which describes yours? Some environments can’t be placed yet, and the <a href="/technology/configurations/assess/">assessment</a> returns that as a result rather than guessing.</p></section>',
        f'<section class="kp-programme">{heading("How a program of work unfolds", "Four stages of the work itself, each with its own record.", ("How an engagement runs", "development/engagement"))}{steps(PROGRAMME, "Programme stages")}</section>',
        f'<section class="kp-feature"><a href="/applications/in-practice/"><figure>{_pic("us-gauge")}</figure><div><span>In practice</span><h2>A better sensor, and a valve that would not settle.</h2>'
        f'<p>A pumping station fitted a more accurate pressure transmitter. It passed every test it was given. Within a week the control valve it fed was moving almost continuously, and nothing was broken.</p><b>Follow the investigation</b></div></a></section>',
        quote('Abstraction is good at removing incidental constraints. It cannot remove a dependency simply by leaving it out of the picture.', 'From [Technical limitations](technology/limitations)'),
        f'<section class="kp-deliver">{heading("What you receive")}'
        f'<div class="kp-deliver-grid"><div><h3>An architectural record</h3><p>The relationships that must be retained, described so they can be assessed without repeating the work.</p></div>'
        f'<div><h3>A configuration</h3><p>An arrangement that expresses those relationships, selected from a reference family.</p></div>'
        f'<div><h3>A realization</h3><p>The arrangement considered in the environment it was intended for, under its conditions of use.</p></div></div>'
        f'<p class="kp-note">Which of them is handed over depends on the stage at which an output is accepted. <a href="/development/deliverables/">Technical deliverables</a> sets out the three acceptance decisions, and <a href="/development/engagement/">Working with us</a> shows where each falls in an engagement.</p></section>',
        f'<section class="kp-cta"><div><h2>Find your starting point</h2><p>Two questions place your environment. A third, about what has to survive, checks the fit.</p></div>'
        f'<div class="hx-actions"><a class="hx-button" href="/technology/configurations/assess/">Assess your environment</a><a class="hx-link" href="/technology/at-a-glance/">HAVEN at a glance</a></div></section>',
    ])


CAP_SEARCH = [
    ('Change one part of a complex system and the rest of it notices', 'Our work starts with that reaction and the dependencies behind it: physical, timing, and the way an operator reads a gauge. Three areas of development share one architecture, HAVEN.'),
    ('In practice: a better sensor, and a valve that would not settle', 'A pumping station fitted a more accurate pressure transmitter. Within a week the control valve it fed was moving almost continuously.'),
] + [(t, f'{lead} {body} Questions we ask: {" ".join(qs)}') for _, t, lead, body, qs, _ in CAPS] + [
    ('How a program of work unfolds', ' '.join(f'{t}. {d}' for t, d, _ in PROGRAMME)),
    ('Where our experience comes from', ' '.join(f'{n}: {t}' for n, t in SECTORS) + ' Across all eight, how the environment changes predicted the right architecture more reliably than the industry.'),
    ('Where the work applies', ' '.join(f'{name} ({c}): {g} Start with {f}.' for c, _, _, f, name, g in MATRIX)),
    ('What you receive', 'An architectural record, a configuration, a realization. Which you receive depends on the stage at which an output is accepted.'),
]


# ================================================================ HAVEN at a glance
LAYERS = [
    ('ae', 'AE', 'Application Environment', 'Where the arrangement does its job: the uses, users and conditions it serves.', 'technology/haven'),
    ('arl', 'ARL', 'Adaptive Realization Layer', 'Separates a change in the arrangement from a change in the circumstances that make it useful.', 'technology/haven/arl'),
    ('scl', 'SCL', 'Systems Continuity Layer', 'Decides what a comparison must preserve: structure, relationships, representation or significance in use.', 'technology/haven/scl'),
    ('ric', 'RIC', 'Relational Integration Core', 'Keeps relationships on their own record, apart from the elements that carry them.', 'technology/haven/ric'),
    ('fs', 'FS', 'Foundational Substrate', 'The underlying environment through which relationships are expressed: physical, logical or both.', 'technology/haven/substrate'),
]

SIGNATURE_LEVELS = [('Structure', 'C0', 'what it is built from'), ('Relationships', 'C1', 'how its parts depend on one another'),
                    ('Representation', 'C2', 'how it is described'), ('Significance', 'C3', 'what it is needed for')]
SIGNATURE = [  # (change, note, [state per level], link)
    ('Renumber every location', 'The records disagree. Nothing has moved.', ['same', 'same', 'changed', 'same'], None),
    ('Fit a faster pressure sensor', 'The drawing is unchanged. The control loop behaves differently.', ['changed', 'changed', 'same', 'same'], 'applications/in-practice'),
    ('Use a demand forecast in a new region', 'Nothing has been edited. Its accuracy can still fall.', ['same', 'same', 'same', 'changed'], None),
]


def signature():
    head = ''.join(f'<th scope="col">{e(n)}<small>{c} · {e(g)}</small></th>' for n, c, g in SIGNATURE_LEVELS)
    rows = ''
    for change, note, states, link in SIGNATURE:
        more = f' <a href="/{link}/">Worked example</a>' if link else ''
        cells = ''.join(f'<td class="sig-{st}" data-level="{e(n)} ({c})">{"Changed" if st == "changed" else "Unchanged"}</td>'
                        for st, (n, c, _) in zip(states, SIGNATURE_LEVELS))
        rows += f'<tr><th scope="row">{e(change)}<small>{e(note)}{more}</small></th>{cells}</tr>'
    return (f'<figure class="kp-figure kp-signature"><div class="sig-wrap"><table class="sig"><thead><tr><th scope="col">Change</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
            f'<figcaption><span>Three ordinary changes, read at four levels. Judged at the wrong level, each one gives the wrong answer. '
            f'The levels are C0 to C3 in the <a href="/technology/haven/scl/">Systems Continuity Layer</a>.</span></figcaption></figure>')


QUESTIONS = [
    ('Which relationships can be carried forward?', 'Integration. When an element is replaced, its relationships are considered separately, so not everything connected to it becomes a new problem.', []),
    ('Which of them survived?', 'Continuity. A change can preserve relationships while altering structure, or the reverse. The comparison says which, at which level.', []),
    ('Which of them still matter?', 'Realization. A relationship that survived intact can still have become irrelevant, because the requirements moved.', []),
]

BENEFITS = [
    ('Change without starting over', 'Replace a part, extend a boundary or meet a new requirement while the relationships that matter carry forward.', 'technology/haven', 'How the layers do it'),
    ('Keep what already works', 'Retained infrastructure stays in the picture, described alongside whatever eventually replaces it.', 'applications/infrastructure', 'The infrastructure example'),
    ('Know what a change changed', 'Every transition is compared at a stated level, so “nothing changed” always says what was checked.', 'technology/haven/scl', 'Systems Continuity Layer'),
]

FAMILIES = [
    ('100', 'Foundational', 'When the environment is stable and the reference should stay direct.'),
    ('200', 'Extended integration', 'When an existing arrangement has outgrown its boundary.'),
    ('300', 'Adaptive realization', 'When requirements change during development, or after.'),
    ('400', 'Multi-context', 'When one arrangement serves several environments, each for its own reasons.'),
]

QA = [
    ('Where does HAVEN fit in a program of work?', 'From the first characterization of an environment to the maintenance of what is handed over. Many engagements use only part of it, and can stop after any stage.', 'development/engagement', 'Working with us'),
    ('Does HAVEN replace existing systems?', 'No. It describes them, including what a replacement would have to keep. Equipment from other suppliers is described in the same terms as anything we develop.', 'applications/infrastructure', 'Infrastructure continuity'),
    ('What changed in Generation 04?', 'The separation of integration, continuity and realization became explicit. Earlier representations remain applicable where their scope does not depend on it.', 'resources/revisions', 'Revision register'),
]


def at_a_glance(doc_card):
    btns = ''.join(f'<li><button type="button" class="kp-layer" data-layer="{k}" aria-pressed="false"><strong>{c}</strong><span>{e(n)}</span></button>'
                   f'<div class="kp-layer-detail" id="layer-{k}" hidden><p>{e(d)}</p><a href="/{p}/">{"About the " + e(n) if p != "technology/haven" else "How the layers work together"}</a></div></li>'
                   for k, c, n, d, p in LAYERS)
    from rc14_figures import family_img
    fams = ''.join(f'<a class="kp-family" href="/technology/configurations/rc-{n}/"><figure>{family_img(n)}</figure>'
                   f'<h3>RC-{n}<span>{e(t)}</span></h3><p>{e(w)}</p></a>' for n, t, w in FAMILIES)
    qa = ''.join(f'<div><h3>{e(q)}</h3><p>{e(a)} <a href="/{p}/">{e(lbl)}</a></p></div>' for q, a, p, lbl in QA)
    bens = ''.join(f'<div><h3>{e(t)}</h3><p>{e(d)}</p><a href="/{p}/">{e(lbl)}</a></div>' for t, d, p, lbl in BENEFITS)
    return ''.join([
        intro('A system can change in four different ways. HAVEN keeps them apart.',
              ['What it is built from, how its parts depend on one another, how it is described, and what it is needed for. Any one of these can change while the others stay put, and each calls for a different response. Renumber every location in a plant and nothing physical has moved. Fit a better part and the drawings may not change at all, while the system around it starts to behave differently.',
               'Telling the four apart sounds straightforward. In a large system with decades of history behind it, it is most of the work.'],
              [('How the layers work together', 'technology/haven'), ('See it in practice', 'applications/in-practice')]),
        signature(),
        f'<section class="kp-benefits">{heading("What HAVEN makes possible")}<div class="kp-benefit-grid">{bens}</div></section>',
        f'<section class="kp-explorer">{heading("Five layers", "Select a layer to see where it sits and what it is responsible for.")}'
        f'<div class="kp-explorer-grid"><ul class="kp-layer-list">{btns}</ul>'
        f'<figure class="kp-explorer-figure"><img id="layer-figure" src="/assets/haven-layer-none.svg" alt="HAVEN five-layer model" width="1000" height="760"><figcaption id="layer-caption">The generalized HAVEN model, generation 04.</figcaption></figure></div></section>',
        f'<section class="kp-programme">{heading("Three decisions in one replacement", "Replace an element just as the requirements change, and three decisions arrive at once. HAVEN gives each its own layer.", ("The RC-300 family handles all three", "technology/configurations/rc-300"))}{steps(QUESTIONS, "Questions raised by a change")}</section>',
        f'<section class="kp-families">{heading("Four reference families", "Each is built for a different kind of change. They aren’t small, medium, large and extra large.", ("Compare them side by side", "technology/configurations/compare"))}<div class="kp-family-grid">{fams}</div></section>',
        f'<section class="kp-qa">{heading("Common questions", None, ("More frequently referenced topics", "resources/faq"))}<div class="kp-qa-grid">{qa}</div></section>',
        f'<section class="kp-sentence"><h2 id="haven-in-one-sentence">HAVEN in one sentence</h2><p>A way of describing a system so that, when something about it changes, you can say what changed, what was kept, and whether what was kept still does its job.</p>'
        f'<p class="kp-note">The complete account, with the controlled terminology, is the <a href="/resources/architecture-reference/">General Architecture Overview</a>.</p></section>',
        f'<section class="kp-docs">{heading("The definitive account")}{doc_card}</section>',
        paths([('HAVEN in practice', 'A better part, an unchanged drawing, and a loop that stopped settling.', 'applications/in-practice', photo_media('us-gauge')),
               ('Inside the architecture', 'How the five layers work together, in detail.', 'technology/haven', photo_media('us-rotunda')),
               ('What we do', 'Three areas of development built on HAVEN.', 'organization/capabilities', photo_media('us-controlroom')),
               ('Assess your environment', 'Two questions place it; a third checks the fit.', 'technology/configurations/assess', photo_media('us-level'))], 'Keep exploring'),
    ])


GLANCE_SEARCH = [
    ('A system can change in four different ways. HAVEN keeps them apart', 'What it is built from, how its parts depend on one another, how it is described, and what it is needed for: structure, relationships, representation and significance in use (C0 to C3). Renumber every location and nothing has moved; fit a faster sensor and the drawing is unchanged while the control loop behaves differently; use a demand forecast in a new region and its accuracy can fall without an edit.'),
    ('What HAVEN makes possible', ' '.join(f'{t}: {d}' for t, d, _, _ in BENEFITS)),
    ('Five layers', ' '.join(f'{c} {n}: {d}' for _, c, n, d, _ in LAYERS)),
    ('Three decisions in one replacement', ' '.join(f'{q} {a}' for q, a, _ in QUESTIONS)),
    ('Four reference families', ' '.join(f'RC-{n} {t}: {w}' for n, t, w in FAMILIES)),
    ('HAVEN in one sentence', 'A way of describing a system so that, when something about it changes, you can say what changed, what was kept, and whether what was kept still does its job.'),
] + [(q, a) for q, a, _, _ in QA]


def apply(P):
    """Set search text for the key pages (rendering happens in build.py via render())."""
    P['organization']['sections'] = ABOUT_SEARCH
    P['organization/capabilities']['sections'] = CAP_SEARCH
    P['technology/at-a-glance']['sections'] = GLANCE_SEARCH
    P['organization/capabilities']['deck'] = 'Three areas of development, one common architecture.'
    P['technology/at-a-glance']['deck'] = 'The architecture behind everything we do.'


def render(path, breakout_html, doc_card_html):
    if path == 'organization':
        return about(breakout_html)
    if path == 'organization/capabilities':
        return capabilities()
    return at_a_glance(doc_card_html)
