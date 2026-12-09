"""RC15 editorial pass: the same deadpan, beyond engineering.

The site's double takes had come almost entirely from engineering practice (drawings, transmitters, document
control). This pass extends them to the other disciplines a visitor is likely to bring: IT and operations,
networking, the hard sciences, and business. Each addition is a sentence or two placed where the page's own
subject already invites it, and each holds up as a sincere, correct statement read literally. The strongest
material is kept for the publications (source/brief_addenda.py); the website gets the milder form of the same idea.

Every replacement asserts that the text it extends still exists, so an upstream edit cannot silently undo it.
"""
import re

from rc14_editorial import _find, sub


def _append(P, path, heading, extra):
    i = _find(P, path, heading)
    h, t = P[path]['sections'][i]
    P[path]['sections'][i] = (h, t.rstrip() + extra)


def _insert_term(P, name, text, before):
    terms = P['resources/terminology']['sections']
    assert all(h != name for h, _ in terms), name
    i = next(k for k, (h, _) in enumerate(terms) if h == before)
    terms.insert(i, (name, text))


FAQ_TECHNOLOGY = [
    ('§ Technology', ''),
    ('Is HAVEN hosted in the cloud?', 'HAVEN is an architecture, and an architecture is not hosted anywhere. An arrangement described with it can run on equipment someone else operates, and its realization record says whose. The architecture is the same either way, which is rather the point of it.'),
    ('Does HAVEN use artificial intelligence?', 'No part of the architecture infers anything. Arrangements described with it often contain components that do, and those are characterized like any other component, at the same four levels. Calling a component intelligent does not change its characterization. [Our heritage](organization/heritage) has a short note on where machine learning fits.'),
    ('Is HAVEN a blockchain?', 'Our records are never edited, each revision refers to the one before it, and superseded revisions stay readable. We have been told this makes HAVEN a blockchain. It makes it a filing system, and the [revision register](resources/revisions) is the ledger.'),
    ('Which programming language is HAVEN written in?', 'English, with US spelling. HAVEN is an architecture, so there is no code to write it in. The people who build arrangements from it use whichever languages their arrangements need.'),
    ('Is HAVEN open source?', 'The architecture is published in full in the [General Architecture Overview](resources/architecture-reference). The licensing question rarely arises for a description that compiles to nothing.'),
    ('What is HAVEN’s uptime?', 'An architecture is not operated, so it has no uptime and no downtime. It has also never had an outage, which follows from the same fact and should not be quoted as a statistic.'),
]

TERMS = [  # (term, definition, insert before)
    ('Backup', 'A copy of a record that has been restored and found identical to the record. A copy that has never been restored has not been shown to be a backup, and is recorded as a copy.', 'Boundary'),
    ('Best practice', 'A practice recorded as best at the date of its recording. It is not reassessed when a better practice is recorded, and the two are retained together.', 'Boundary'),
    ('Legacy', 'In use. An arrangement that is no longer in use is retired rather than legacy, and every arrangement becomes legacy on the day it is accepted.', 'Nominal condition'),
    ('Root cause', 'The cause at which the analysis of a failure stops. Every root cause has a cause of its own; the analysis stops at the first one that can be changed, and the record says why it stopped there.', 'Substrate'),
    ('Single source of truth', 'A record to which other records are reconciled. Each record should have one. An organization usually has several, and [documentation precedence](resources/precedence) says which applies.', 'Substrate'),
    ('Stakeholder', 'A party whose interest in an arrangement is recorded. A party whose interest has not been recorded has not been shown to have none.', 'Substrate'),
    ('Synergy', 'Not a defined term. Where two arrangements together behave differently from the combination of their separate behaviors, the difference is characterized at C1, relationships, and recorded as a dependency.', 'System'),
]


def _date_key(heading):
    m = re.match(r'(\d{2}) (\w+) (\d{4}) ·', heading)
    if not m:
        return None
    months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
              'November', 'December']
    return int(m[3]), months.index(m[2]) + 1, int(m[1])


def apply_rc15(P):
    # ---------------------------------------------------------------- business
    _append(P, 'organization/structure', 'Who owns a relationship?',
            ' Systems tend to copy the communication structure of the organizations that build them, so we settled '
            'ours first: three domains and two supporting functions. HAVEN has five layers.')
    _append(P, 'organization/principles', 'Distinguish capability from value',
            ' The same goes for return on investment, which needs two numbers measured over the same boundary. Most '
            'proposals we are shown contain one of them.')
    _append(P, 'development/methodology', 'Start with the requirement',
            ' A requirement with no origin is a preference. We record those too, against the unit that prefers it, '
            'which usually settles the matter.')
    _append(P, 'perspectives/local-optimization', 'A better objective',
            ' Organizations behave the same way. A department measured on its own throughput will improve its own '
            'throughput, and the measure stops describing the organization at about the moment it starts describing '
            'the department.')
    _append(P, 'technology/roadmap', 'Longer-term direction',
            ' The roadmap carries no dates. A roadmap with dates is a schedule, and schedules are revised when they '
            'are missed.')
    sub(P, 'development/engagement', 'Drawings and records as they are, not as they should be.',
        'Drawings and records as they are, not as they should be. Please do not tidy them first: tidying is a '
        'change, and we would have to assess it.')

    upd = P['organization/updates']['sections']
    upd.insert(0, ('09 December 2026 · Annual review completed',
                   'The annual review found the organization unchanged at C0, C1 and C3. Its representation (C2) '
                   'changed with the publication of [Working with Data Haven Labs](development/engagement). The review '
                   'recommended no change, as it did last year, and the recommendation was found unchanged at all four '
                   'levels.'))
    dated = sorted((s for s in upd if _date_key(s[0])), key=lambda s: _date_key(s[0]), reverse=True)
    upd[:] = dated + [s for s in upd if not _date_key(s[0])]

    # ---------------------------------------------------------------- IT and operations
    _append(P, 'perspectives/redundancy', 'Design implication',
            ' Backups follow the same arithmetic. A second copy on the same disk, in the same building or under the '
            'same account is redundant against the loss of the first copy and very little else, and a backup that '
            'has never been restored is a hypothesis.')
    _append(P, 'organization/heritage', 'Beyond geography',
            '\n\nThe second-oldest record dates from late 1999, when the team checked every file for two-digit years. '
            'Nothing happened on 1 January 2000, which is what the check was for. We have never been able to show '
            'that it was the reason.')
    _append(P, 'perspectives/technical-completion', 'Completion is a decision',
            ' A task reported as ninety percent complete has usually completed the part that was estimated.')

    faq = P['resources/faq']['sections']
    i = next(k for k, (h, _) in enumerate(faq) if h == '§ Working with us')
    faq[i:i] = FAQ_TECHNOLOGY
    i = next(k for k, (h, _) in enumerate(faq) if h == 'What performance metrics are available?')
    faq.insert(i, ('Do you work in sprints?', 'An engagement runs in eight stages, and each ends when its record is '
                   'complete rather than when a fortnight is up. Teams that work in sprints can use our records '
                   'without changing how they work. A sprint is a change of schedule, not of architecture.'))
    P['resources/faq']['deck'] = 'Answers to questions about the organization, HAVEN, technology, engagements and records.'

    for name, text, before in TERMS:
        _insert_term(P, name, text, before)

    # ---------------------------------------------------------------- networking
    _append(P, 'perspectives/compatibility', 'Design implication',
            '\n\nEarly internet engineering advised implementations to be conservative in what they send and liberal '
            'in what they accept. The advice made networks remarkably tolerant. It also let pairs of implementations '
            'agree for years about details neither had specified, until a third arrived and read them differently.')
    _append(P, 'applications/distributed', 'Who maintains the common record?',
            ' Distributed computing has a theorem about this: while the link between two copies is broken, a system '
            'can keep both copies available or keep them consistent, but not both. It was proved for databases. It '
            'applies just as well to two binders in two offices.')

    # ---------------------------------------------------------------- the sciences
    _append(P, 'technology/haven/substrate', 'What the medium cannot carry',
            ' The medium sets limits of its own. None carries a relationship faster than light, which takes about '
            'twenty milliseconds to cross the continental United States in optical fiber. Most delays we are asked '
            'to explain are longer than that, and few of them are the medium’s.')
    _append(P, 'perspectives/system-model', 'Practical implication',
            ' Statisticians keep a maxim that all models are wrong and some are useful. The record of a model should '
            'say what it was found useful for, since the maxim leaves that part to the reader.')
    _append(P, 'development/validation', 'Record of determination',
            ' A result that only the team that produced it can reproduce has been reproduced once.')
