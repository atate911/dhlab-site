"""HAVEN, presupposed: the category drift ledger (applied after RC14).

HAVEN is never defined (internal/editorial.md), and it is not left vague either. Each clause below takes a
different kind of thing for granted without saying so: something looked after, something written to, something
that exists apart from its description, an agent, a channel, a physical installation, a participant, a regime, a
designation. A visitor builds one picture from the pages they happen to read. A persistent visitor finds that the
pictures do not fit together. No single page is wrong, so a credulous reader sees nothing unusual.

Rules, checked by tests/check_haven.py:
- one clause per page, so each page implies one kind of thing at most;
- never in the first two clicks: every page here is at least two clicks from the homepage through page content;
- never a definition: a clause says what HAVEN does, has, or how it is handled, never what it is;
- each reading a visitor might settle on is rewarded on one page and quietly undercut on another (TRAPS).

This module is data only, so the test can read it without running the build.
"""

# page, the reading a suspicious visitor might take from it, the text the clause follows (or replaces), the clause.
LEDGER = [
    dict(page='organization/structure', reading='something the company looks after',
         replace='The team looks after the generalized framework and decides',
         clause='The team looks after HAVEN itself and decides'),
    dict(page='organization/correspondence', reading='someone or something that can be written to',
         after='the Office of Institutional Coordination decides where it goes first.',
         clause='Correspondence addressed to HAVEN is answered by Systems Architecture.'),
    dict(page='organization/updates', reading='something that exists apart from its documents',
         after='sharpens the link between configuration selection and application-facing realization.',
         clause='It changes how HAVEN is described, not HAVEN.'),
    dict(page='development/validation', reading='an agent with rules of its own: software, an AI, a reviewer',
         after='in evaluation records it is simply a reason to keep the denominators.',
         clause='HAVEN will not compare two rounds whose mix differs.'),
    dict(page='technology/interoperability', reading='a channel or protocol',
         after='so neither side has to change its own convention.',
         clause='Values exchanged over HAVEN carry their units, so the receiver does not have to infer them.'),
    dict(page='resources/archive/gen-01', reading='a physical installation, or a set of files',
         after='The procedure was not retained merely because the distinction was.',
         clause='HAVEN’s first-generation cabinets were retired after the 2019 reconciliation; what they held is '
                'retained as this record.'),
    dict(page='applications/infrastructure', reading='a participant: a team, a consultant',
         after='The dependencies tell you more about a transition.',
         clause='HAVEN joins the inventory from the first walkdown.'),
    dict(page='resources/standards/410', reading='a regime, or a jurisdiction',
         after='rather than a change in the environment itself.',
         clause='Classifications made under HAVEN remain under HAVEN after they are revised.'),
    dict(page='resources/archive/designations', reading='a designation, like RC-000',
         row=('HAVEN', 'Retained')),
]

# Each reading is rewarded somewhere and undercut somewhere else. The undercut never contradicts the reward on its
# own page; it only makes the reading harder to hold once both have been read.
TRAPS = [
    ('a framework or method', 'technology, technology/at-a-glance (what HAVEN keeps apart)',
     'organization/updates (a revision changes how HAVEN is described, not HAVEN)'),
    ('software or an AI', 'development/validation (HAVEN will not compare)',
     'resources/standards/410 (classifications are made under it), resources/archive/designations (it is listed '
     'as a designation)'),
    ('a person, team or office', 'organization/correspondence, applications/infrastructure (written to; joins)',
     'technology/interoperability (values are exchanged over it), resources/archive/gen-01 (it had cabinets)'),
    ('hardware', 'resources/archive/gen-01 (cabinets), resources/faq (is it installed?)',
     'organization/correspondence (it is written to), resources/archive/designations (a designation)'),
    ('a system the company maintains', 'organization/structure (looked after by Systems Architecture)',
     'organization/correspondence (it receives letters, which the same team answers)'),
]

TABLE_ROWS = {e['page']: [list(e['row'])] for e in LEDGER if 'row' in e}


def apply(P):
    """Place each clause. Fails loudly if the text a clause depends on has moved."""
    from rc14_editorial import sub
    for e in LEDGER:
        if 'replace' in e:
            sub(P, e['page'], e['replace'], e['clause'])
        elif 'after' in e:
            sub(P, e['page'], e['after'], e['after'] + ' ' + e['clause'])
