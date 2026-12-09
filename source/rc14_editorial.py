"""RC14 editorial pass (brief: internal/rc14-editorial.md).

Applied after the RC13 passes. Aims, in the brief's order:
1. Delay explicit acknowledgment of the central ambiguity on the first pathways.
2. Stop the examples converging on one category (identity and records): each accessible page now teaches a
   different principle, and the common thread is the four levels HAVEN already defines (C0 structure,
   C1 relationships, C2 representation, C3 significance in use).
3. Place a few real-principle double takes at intermediate depth, each with an explanation that holds up.
4. Make links say what question they answer; add the engagement pathway.
5. Remove signposting, weak antitheses and unsupported absolutes; let document types sound different.

The suspicion ladder (where the "wait, what?" moments sit, and what restores confidence after each) is
listed in internal/rc14-editorial.md. Every replacement asserts that the text it replaces still exists,
so an upstream edit cannot silently undo this pass.
"""


# Ambiguous design: on three split heads the photograph's own horizontal (a facade ledge, a mortar course, the edge of
# a 1998 monitor's screen) is aligned to the navy/white seam at the 1440px design width. Plausibly meticulous, plausibly
# overdesigned; never broken. Values are vertical nudges as a percentage of the photo's height (scale 1.12 applied).
NOT_FOUND_PHOTO = 'us-pigeonholes'   # an address without a record

SEAM_ALIGN = {'technology/at-a-glance': '1.86%', 'applications/in-practice': '-0.10%', 'organization/history': '1.86%'}


def _find(P, path, heading):
    for i, (h, _) in enumerate(P[path]['sections']):
        if h == heading:
            return i
    raise KeyError(f'{path}: no section "{heading}"')


def edit(P, path, heading, text=None, new_heading=None):
    i = _find(P, path, heading)
    h, t = P[path]['sections'][i]
    P[path]['sections'][i] = (new_heading or h, t if text is None else text)


def drop(P, path, heading):
    del P[path]['sections'][_find(P, path, heading)]


def add(P, path, heading, text, after=None):
    s = P[path]['sections']
    s.insert(len(s) if after is None else _find(P, path, after) + 1, (heading, text))


def sub(P, path, old, new):
    for i, (h, t) in enumerate(P[path]['sections']):
        if old in t:
            P[path]['sections'][i] = (h, t.replace(old, new))
            return
    raise KeyError(f'{path}: text not found: {old[:60]}')


# --------------------------------------------------------------------------- the engagement pathway
ENGAGEMENT_STAGES = [
    ('Initial consideration', 'What is going to change, and what must not', 'Applied Integration', 'Consideration note'),
    ('Characterization', 'Structural and contextual variability; an environment class, or OE-X', 'Applied Integration, with Systems Architecture', 'Environment characterization record'),
    ('Requirements and dependencies', 'Requirements recorded by origin; dependencies inventoried before equipment', 'Systems Architecture', 'Architectural record (draft)'),
    ('Reference selection', 'A family and variant chosen for the distinction that has to be kept', 'Technical Development', 'Reference selection memorandum'),
    ('Development', 'The arrangement developed; each change classified by what it touches', 'Technical Development', 'Configuration record'),
    ('Evaluation', 'Evidence matured from E1 to E4 at a stated continuity level', 'Technical Development', 'Evidence record'),
    ('Acceptance', 'Up to three separate decisions: architectural record, configuration, realization', 'All three domains', 'Acceptance record'),
    ('Continuing operation', 'The relationship maintained; re-characterization if the environment class changes', 'Applied Integration', 'Integration record'),
]

ENGAGEMENT = dict(
    title='Working with Data Haven Labs',
    deck='How an engagement runs, from the first conversation to continuing operation.',
    hero='us-table',
    links=['organization/capabilities', 'technology/configurations/assess', 'development/deliverables', 'organization/correspondence'],
    sections=[
        ('Where an engagement starts', 'Usually with a change that has not happened yet: equipment approaching the end of its service life, a system about to be extended, a requirement about to tighten. The first conversation is between your technical lead and one of our application engineers, and it covers what is going to change and what must not.\n\nIt ends with a recommendation on whether a characterization is worth doing. Sometimes it is not, and the consideration note says why.'),
        ('Stages and records', 'Each stage produces a record that can be accepted on its own, so an engagement can pause or stop between stages without losing its work.'),
        ('What we ask you to bring', 'Drawings and records as they are, not as they should be. The history of earlier changes, including the ones that were reversed. Time with the people who know why the system is the way it is, which is usually the hardest of the three to arrange.\n\nA finished specification is not required. If there is one, we read it, and then we start from the arrangement as it exists.'),
        ('Where an engagement can stop', 'After any stage. An engagement that ends at characterization is complete: its record stays valid until the environment class changes, and later work starts from it rather than repeating it.\n\nSome characterizations conclude that nothing needs to change yet. That is recorded as a result, together with the conditions under which it would stop being true.'),
        ('Supported references', 'A realization is supported against the reference revision it was accepted under. When a later revision of the family supersedes that reference, the acceptance basis does not change; the newer revision applies only if the realization is re-characterized. Superseded references are retained rather than withdrawn, because acceptance records cite them. The [revision register](resources/revisions) shows which revision each record refers to.'),
        ('What we do not do', 'We do not operate realizations on behalf of the organizations that own them, and we do not certify compliance with external standards. Where an environment depends on a property that HAVEN cannot represent, the characterization record says so before a reference is selected. [Technical limitations](technology/limitations) lists the cases we know about.'),
        ('Correspondence', 'Correspondence about an engagement goes to the contact named in its characterization record. Questions about a published reference are covered under [institutional correspondence](organization/correspondence).'),
    ])


# --------------------------------------------------------------------------- HAVEN in practice (rewritten)
IN_PRACTICE_LEVELS = [
    ('Structure (C0)', 'Changed', 'A different instrument, from a different generation.'),
    ('Relationships (C1)', 'Changed', 'The controller relied on a smoothed signal. Nobody had recorded that it did.'),
    ('Representation (C2)', 'Unchanged', 'The loop drawing is identical before and after.'),
    ('Significance in use (C3)', 'Unchanged', 'The station needs the same pressure it always did.'),
]

IN_PRACTICE = [
    ('The replacement', 'A pumping station replaced an ageing pressure transmitter with a current model: more accurate, quicker to respond, the same 4–20 mA output and the same range. It was calibrated, installed and accepted in an afternoon.\n\nWithin a week the control valve it fed was moving almost continuously, and the maintenance team was asking whether the valve was faulty.'),
    ('What had changed', 'Nothing on the drawings. The old transmitter had been slow, and its slowness had been doing a job: it smoothed out the small pressure pulses from the pumps before the controller saw them. The controller had been tuned years earlier around that smoothed signal.\n\nThe new transmitter passed every pulse straight through, and the controller answered each one exactly as it had been set up to. Every component was working as specified, which is why the cause took a week to find.'),
    ('Four levels, one replacement', 'Read at the four levels the [Systems Continuity Layer](technology/haven/scl) distinguishes, the replacement changed two things and left two alone. Checked for structure and representation, it was equivalent: a like-for-like part on an unchanged drawing. The question that mattered was the relationship, and a connection on a drawing does not record what either end expects of the other. That is the job of the [Relational Integration Core](technology/haven/ric).'),
    ('What the record would have said', 'One line: the controller depends on a measurement filtered over roughly a second. With that relationship on record, the replacement would have been assessed against it, and the remedy, a damping setting on the new transmitter, would have been part of the installation.\n\nThe remedy took minutes. Finding the relationship took a week, and in most systems it is never written down until something like this happens.'),
    ('The same pattern elsewhere', 'A demand forecast that performed well in one region loses accuracy in another without a line of it changing, because the data it depends on behaves differently there. A position report that was exact when it was sent can mislead whoever receives it late, without becoming incorrect. A rail line can keep every mile of track and lose the connection that made it useful when the timetable at a junction moves.\n\nIn each case the part that was touched last is working correctly, and replacing it again would not help.'),
    ('Where to start', 'Whether an environment like this needs a reference family at all depends on how much it is expected to change. The [configuration assessment](technology/configurations/assess) asks two questions about that, and a third about what has to survive. [Technical deliverables](development/deliverables) describes what is handed over at the end.'),
]


# --------------------------------------------------------------------------- related-page lines (what each page answers)
ASK = {
    'organization': 'Who we are, how we are organized and what we believe.',
    'organization/capabilities': 'Three areas of development, and the questions each asks of a system.',
    'organization/heritage': 'Five cities, and the problem each one added to the way we work.',
    'organization/convergence': 'The program that brought separate work together, and the questions it left open.',
    'organization/history': 'The short version, from 1998 to the fourth generation.',
    'organization/principles': 'Four principles, with the engineering behind each.',
    'organization/structure': 'Who owns a relationship when two teams each own their part?',
    'organization/framework': 'Why institutional positions are kept apart from procedures.',
    'organization/updates': 'What changed most recently, and which references it affects.',
    'organization/correspondence': 'How to identify a reference so a question reaches the right domain.',
    'technology': 'The architecture, the families and the documents behind them.',
    'technology/at-a-glance': 'Four ways a system can change, and why HAVEN keeps them apart.',
    'technology/haven': 'How five layers divide the questions a change raises.',
    'technology/haven/substrate': 'What can be replaced underneath a relationship, and what cannot.',
    'technology/haven/ric': 'Why a correct connection can still fail to deliver the function.',
    'technology/haven/scl': 'How a system can fail a continuity assessment without changing.',
    'technology/haven/arl': 'When the arrangement stays the same and the requirement moves.',
    'technology/configurations': 'Four families, each built for a different kind of change.',
    'technology/configurations/rc-100': 'For stable environments, where a direct reference is the simplest place to stand.',
    'technology/configurations/rc-200': 'For arrangements that have outgrown their boundary, and what an extension inherits.',
    'technology/configurations/rc-300': 'For requirements that change during development, or after.',
    'technology/configurations/rc-400': 'For one arrangement serving several environments, each for its own reasons.',
    'technology/configurations/compare': 'The four families side by side, column by column.',
    'technology/configurations/assess': 'Two questions place your environment; a third checks the fit.',
    'technology/interoperability': 'Four tests between “connected” and “useful”.',
    'technology/roadmap': 'Where generation 04 goes next, and what does not need a new generation.',
    'technology/limitations': 'Where HAVEN stops, stated plainly.',
    'applications': 'Retained, adaptive and distributed environments, one scenario each.',
    'applications/environments': 'The four environment classes, and the one for when you cannot yet tell.',
    'applications/in-practice': 'A better sensor, an unchanged drawing and a control loop that stopped settling.',
    'applications/distributed': 'Three independently maintained environments, and who keeps their agreement current.',
    'applications/adaptive': 'A new requirement for an unchanged arrangement: change the system, or the test?',
    'applications/infrastructure': 'Why the dependencies you keep matter more than the equipment you add.',
    'development': 'From requirements to acceptance, and what each stage records.',
    'development/methodology': 'Where a requirement came from changes what moves with it.',
    'development/validation': 'How a result can improve in every part and get worse overall.',
    'development/integration': 'Integration as something maintained, from IL-0 to IL-5.',
    'development/configuration': 'How a change is classified by what it touches.',
    'development/maturity': 'Why RMC[6:4:2] does not average out to four.',
    'development/deliverables': 'What is handed over, and the three acceptance decisions behind it.',
    'development/transition-reference': 'One replacement, followed through continuity and acceptance.',
    'development/engagement': 'How an engagement runs, what it records and where it can stop.',
    'resources': 'References, standards, tools and records.',
    'resources/architecture-reference': 'The definitive account of generation 04, with the controlled terminology.',
    'resources/configuration-reference': 'How a reference, a configuration and a realization relate, set out formally.',
    'resources/continuity-methodology': 'How comparisons are made, and how their uncertainty is recorded.',
    'resources/faq': 'Answers grouped by organization, HAVEN, engagements and records.',
    'resources/terminology': 'The agreed definitions, and when each was adopted.',
    'resources/precedence': 'Which document governs when two appear to apply.',
    'resources/revisions': 'What is current, what is retained, and why both are kept.',
    'resources/standards': 'The three standards behind a comparison.',
    'resources/standards/210': 'How to decide which dependencies belong inside a comparison.',
    'resources/standards/310': 'When two representations count as equivalent, and relative to what.',
    'resources/standards/410': 'How an environment is classed by variability rather than by industry.',
    'resources/archive': 'Records from earlier generations, including positions retained after being superseded.',
    'resources/archive/reconciliation': 'The 2019 disagreement about what survives a change.',
    'resources/archive/im-019': 'A memorandum on which earlier records still apply.',
    'resources/archive/im-027': 'How material without a classification was given one.',
    'resources/archive/designations': 'Reserved, unassigned and retained designations, and how they differ.',
    'resources/archive/rc-000': 'A designation for the absence of a configuration.',
    'resources/archive/gen-01': 'What the first generation separated, and where it stopped.',
    'resources/archive/gen-02': 'When two independent records began to disagree.',
    'resources/archive/gen-03': 'A comparison can be correct and still insufficient later.',
    'resources/archive/terminology-history': 'Earlier meanings, kept for reading earlier records.',
    'perspectives': 'Short essays from the technical domains.',
    'perspectives/local-optimization': 'Why a faster stage can leave a line exactly as slow.',
    'perspectives/system-model': 'What a model leaves out, and when that decides the answer.',
    'perspectives/simplification': 'How much explanation a simplified description needs.',
    'perspectives/redundancy': 'When a second component makes the whole less reliable.',
    'perspectives/compatibility': 'Two systems can exchange a number and mean different things by it.',
    'perspectives/technical-completion': 'When is engineering work finished, and who decides?',
}

# Perspectives carry the domain they come from (individual voices within one vocabulary).
PERSPECTIVE_UNITS = {
    'perspectives/local-optimization': 'Technical Development',
    'perspectives/system-model': 'Systems Architecture',
    'perspectives/redundancy': 'Applied Integration',
    'perspectives/compatibility': 'Applied Integration',
    'perspectives/technical-completion': 'Technical Standards & Continuity',
    'perspectives/simplification': 'Office of Institutional Coordination',
}


# --------------------------------------------------------------------------- FAQ, regrouped (a heading starting "§ " is a group)
FAQ = [
    ('§ The organization', ''),
    ('What is Data Haven Labs?', 'A technology development organization, founded in Melbourne, Florida, in 1998. Our work brings systems architecture, technical development and applied integration into one framework. [What we do](organization/capabilities) covers the three areas, and [our heritage](organization/heritage) explains how they came together.'),
    ('How is the organization structured?', 'Three technical domains, Systems Architecture, Technical Development and Applied Integration, each responsible for one stage of the work and for the way it meets the next. Two supporting functions keep conventions and records consistent. The [organizational structure](organization/structure) has the detail.'),
    ('What is the distinction between The Lab and The Labs?', 'The singular designation is retained where the original institutional context is relevant. The plural designation reflects the subsequent institutional framework rather than a numerical characterization of its constituent activities.'),
    ('§ HAVEN', ''),
    ('What is HAVEN?', 'The architecture behind our work. It describes an arrangement at four levels, structure, relationships, representation and significance in use, so that a change at one level is not mistaken for a change at another. It has five layers and is expressed through four reference families. [HAVEN at a glance](technology/at-a-glance) is the short introduction.'),
    ('Is HAVEN hardware or software?', 'It can be either, or both. Physical and logical elements can both take part in HAVEN. The difference starts to matter when a configuration is realized, rather than when its relationships are first defined, and the [foundational substrate](technology/haven/substrate) shows where it enters the architecture.'),
    ('Is HAVEN installed?', 'To the extent that its relationships are realized. Whether a particular realization counts as an installation is a question about acceptance rather than architecture, and [technical deliverables](development/deliverables) takes it from there.'),
    ('Is HAVEN an implementation or an architecture?', 'An architecture. A reference configuration describes one way of expressing it, and a realization is an arrangement considered under its conditions of use. Put another way, the reference families are the expressions of HAVEN that we document, and HAVEN is the architecture they express. The [configuration reference](resources/configuration-reference) distinguishes the three levels.'),
    ('What changed in Generation 04?', 'The separation of integration, continuity and realization became explicit. Earlier representations may remain applicable where their scope does not depend upon this distinction.'),
    ('Is the current architecture complete?', 'Completeness is considered relative to the applicable architectural scope. Completion of a configuration does not establish completion of its realization.'),
    ('§ Working with us', ''),
    ('How does an engagement begin?', 'With a conversation about what is going to change and what must not. Most engagements then move to a characterization of the environment, which ends with an environment class or a record that one cannot yet be assigned. [Working with Data Haven Labs](development/engagement) describes each stage.'),
    ('What does Data Haven Labs actually develop?', 'Architecture, configurations and integration, from the most general to the most specific. Each produces something that can be accepted on its own, which is why the answer to the next question depends on where an engagement stops.'),
    ('What would I receive?', 'Records first: an architectural record, a configuration record with its variant designation, and an evidence record giving each finding’s evidence state and the criteria it was assessed against. Whether an arrangement is handed over as well depends on the acceptance decision reached. [Technical deliverables](development/deliverables) sets out the three decisions.'),
    ('Do you work with equipment from other suppliers?', 'Yes. Retained equipment is described in the same terms as anything we develop, and it often holds the relationships a replacement has to keep. The [infrastructure application note](applications/infrastructure) is an example.'),
    ('Can I see a worked example?', '[HAVEN in practice](applications/in-practice) follows an instrument replacement from installation to diagnosis. For a more formal treatment, AN-052 takes a single replacement through continuity and acceptance.'),
    ('What performance metrics are available?', 'Any metric worth using says what it measures and under which conditions. A jump in local throughput, for instance, can leave total throughput exactly where it was. [Component-level optimization](perspectives/local-optimization) and the [evaluation methodology](development/validation) go deeper.'),
    ('§ Configurations and records', ''),
    ('How do RC-series configurations differ?', 'The RC-100 emphasizes direct substrate relationships; RC-200 extends integration boundaries; RC-300 accommodates contextual change; RC-400 extends characterization across contexts. Their comparative operational significance depends upon the intended environment.'),
    ('Can a reference configuration be operational?', 'A reference may correspond to an operational realization without itself constituting that realization. The designation establishes the basis of comparison rather than operational status.'),
    ('Why is RC-330 absent from the configuration portfolio?', 'RC-330 is unassigned. The [designation register](resources/archive/designations) distinguishes unassigned numbers from reserved ones.'),
    ('Which document should I read first?', 'For the architecture, start with DHLAB-AR-001, revision 4.2. If you want the short version, [HAVEN at a glance](technology/at-a-glance) gets you there faster. Already know your family designation? The configuration register is the quickest route.'),
    ('Where can I find a simplified overview?', '[HAVEN at a glance](technology/at-a-glance) introduces the five layers and four reference families without the controlled terminology. If you are wondering what a shorter description leaves out, our [position on simplification](perspectives/simplification) has the answer.'),
    ('Which document takes precedence?', 'Specific applicability ordinarily takes precedence over general applicability. Where applicability itself is disputed, the documentation precedence framework provides the relevant basis for consideration.'),
    ('Was the Convergence Initiative completed?', 'Its original objectives were substantially realized. The [historical account](organization/convergence) distinguishes completion of the Initiative from completion of the developments it made possible, and lists the questions it left open.'),
    ('Are all frequently referenced topics represented here?', 'This selection covers questions that have an established general answer. Questions whose answers depend on a particular configuration are retained with the relevant configuration documentation.'),
]
FAQ_ANSWER_LINKS = {
    'How do RC-series configurations differ?': 'technology/configurations/compare',
    'What changed in Generation 04?': 'resources/archive/gen-03',
    'Can a reference configuration be operational?': 'resources/configuration-reference',
    'Is the current architecture complete?': 'development/maturity',
    'Which document takes precedence?': 'resources/precedence',
    'What is the distinction between The Lab and The Labs?': 'organization/history',
}


# --------------------------------------------------------------------------- heritage (city sections keep their headings and photos)
HERITAGE = {
    'Beyond geography': 'In 1998, working with someone in another city could mean waiting for a file to arrive over a dial-up connection. The first problem the team wrote down was not speed, though. Two people editing the same document a thousand miles apart kept undoing each other’s corrections. Every copy arrived intact; what did not travel with it was the order in which the changes had been made.\n\nThe note describing that problem is the oldest record we keep, and its conclusion still holds: a record of what changed has to be kept apart from the thing that changed. Our [revision register](resources/revisions) is its direct descendant.',
    'Boston, Massachusetts': 'Boston opened America’s first subway in 1897, and its Green Line trains still run through the original tunnels, built for streetcars. The city later became home to one of the country’s earliest technology corridors, along Route 128.\n\nThe team spent part of its first Boston year on a question the city answers every day: how infrastructure keeps working when almost everything that uses it has changed since it was built. In the cases it studied, the deciding factor was rarely the quality of the original construction. It was whether anyone had written down what the infrastructure was for, as well as what it was. “Preserve intent”, the second of our [principles](organization/principles), comes from that work. Some of the most important results of the period, it turned out, could have happened anywhere.',
    'Little Rock, Arkansas': 'Taking its name from a modest rock outcropping on the southern bank of the Arkansas River, Little Rock grew into a regional center of commerce, transportation and administration.\n\nIn central Arkansas the organization worked on coordination across a regional network, and built something that performed exactly as designed and was hardly used. It could revise a plan every few minutes. The people who supplied its information updated it twice a day, at shift change, because that was when they had it. The capability was sound; it spent most of the day waiting.\n\n“Distinguish capability from value” was first written down in Little Rock. The [Adaptive Realization Layer](technology/haven/arl) can be traced to the same problem: usefulness depends on the conditions of use, and not only on the arrangement.',
    'Jacksonville, Florida': 'The St. Johns River flows north for about 310 miles and falls only around 30 feet on the way to the Atlantic, so gently that tides reach far upstream and the current can reverse. A rising level at a gauge on the river can mean rain upstream or a tide coming in, and the reading alone will not say which.\n\nThe team used that gauge for years to explain a problem it kept meeting elsewhere: the same measurement carrying a different significance under different conditions. In Jacksonville, areas of work that had grown up separately began to look like versions of that one problem, and several ideas from the period found new significance in the [Convergence Initiative](organization/convergence).',
    'Portland, Oregon': 'In 1974, Portland began removing a major waterfront highway to make way for what would become Governor Tom McCall Waterfront Park. The city occupies a landscape shaped by the Willamette and Columbia rivers.\n\nPortland had improved a place by taking something away, once it was clear what the highway had been for and that the purpose could be served another way. The organization’s Pacific Northwest years were spent on a similar exercise with its own work: deciding which parts of a decade of development were still serving a purpose, and which could be retired without losing it. That review became the [Convergence Initiative](organization/convergence).',
    'When knowledge becomes capability': 'By the middle of the 2000s the organization had solved versions of the same problem in eight disciplines, mostly without noticing. A timing constraint worked out for one application turned up, under another name, in a second. Nobody could say how much of what the organization knew would transfer, because it was recorded in the language of the place where it had been learned.',
    'The Convergence Initiative': 'The Initiative set out to make that knowledge usable across the organization without forcing it into one shape. It began with vocabulary rather than technology, and its completion was recorded separately from the questions it left open. The [Convergence Initiative](organization/convergence) page has the fuller account.',
}
HERITAGE_RENAMES = {
    'Different industries. Shared possibilities.': 'Eight disciplines',
    'When knowledge becomes capability': 'An inventory of what we knew',
    'A single source of possibility': 'Where artificial intelligence fits',
}


MILESTONES = [
    ('1998', 'Founded in Melbourne, Florida', 'A small team, then called The Data Haven Lab, starts working on what the early commercial web makes possible.'),
    ('2000s', 'Four more cities', 'Boston, Little Rock, Jacksonville and Portland, and eight disciplines between them.'),
    ('2008', 'The Convergence Initiative', 'Its first year produces no architecture, only a list of terms used in different senses. The organization takes its current name.'),
    ('2012', 'HAVEN, first generation', 'A common architecture for capabilities that had been developed separately.'),
    ('2015', 'Second generation', 'The elements of an arrangement are distinguished from the relationships that give them significance.'),
    ('2017', 'The continuity question', 'Two positions on what survives a change, and no agreed way to choose between them.'),
    ('2019', 'The Architectural Reconciliation', 'The third generation retains elements of both positions. [The 2019 record](resources/archive/reconciliation) sets them side by side.'),
    ('2022', 'Unclassified records classified', 'Records that were never classified are distinguished from records classified as unclassified. [DHLAB-IM-027](resources/archive/im-027).'),
    ('2023', 'Fourth generation', 'Integration, continuity and realization become separate layers.'),
    ('2026', 'Revision 4.2', 'The [General Architecture Overview](resources/architecture-reference) is revised.'),
]

# --------------------------------------------------------------------------- photographs that earn their keep
# Every in-page photograph shows the thing its passage uses as the example, or is one of the few deliberate literal
# devices (bell, fork). Each is art-directed for its job instead of sitting in one uniform box beside the text:
#   plate   a band across the reading measure, under the heading, cropped to the named detail (aspect, focus x, focus y)
#   detail  an upright or small crop set beside the sentence, with the text running round it
ART = {
    'us-traffic': ('plate', 3, 50, 50), 'us-notebook': ('plate', 3, 50, 40), 'us-cranehall': ('plate', 2.4, 50, 30),
    'us-rails': ('plate', 3, 50, 50), 'us-coastline': ('plate', 2.4, 50, 50), 'us-papermap': ('plate', 2.4, 50, 80),
    'us-cabletray': ('plate', 2.4, 50, 35), 'us-parkingmeter': ('plate', 2.4, 50, 55), 'us-valvesign': ('plate', 3, 50, 50),
    'us-marbles': ('plate', 3, 50, 50), 'us-stamp': ('plate', 2.4, 60, 50), 'us-fieldfence': ('plate', 3, 50, 50),
    'us-powerstrip': ('plate', 2.4, 40, 25), 'us-timetable': ('plate', 2.4, 50, 45), 'us-pcb': ('plate', 2.4, 50, 50),
    'us-tape': ('plate', 4, 50, 60), 'us-fork': ('plate', 2.4, 50, 100), 'us-worldclocks': ('pair', 3, 50, 40), 'us-records': ('plate', 3, 50, 45),
    'us-thermometer': ('detail', 0.6, 100, 50), 'us-noticeboard': ('plate', 2.4, 50, 50), 'us-extension': ('detail', 0.6, 50, 50),
    'us-buriedcable': ('detail', 0.6, 22, 50), 'us-keys': ('detail', 0.6, 78, 50), 'us-dish': ('plate', 2.4, 50, 40),
    'us-bell': ('detail', 0.6, 50, 55),
}

# A two-part example gets two photographs, in the order the sentence gives them.
PAIR = {'us-worldclocks': ('us-gears', 50, 50)}   # replace every gear; carry the clock across a time zone


def apply_rc14(P):
    # ---------------------------------------------------------------- new and rewritten pages
    P['development/engagement'] = dict(ENGAGEMENT)
    P['development']['links'] = ['development/engagement'] + P['development']['links']
    add(P, 'development', 'Working with us', 'An engagement runs through eight stages, each with its own record, and it can stop after any of them. [Working with Data Haven Labs](development/engagement) describes what happens at each stage and what we ask you to bring.')
    sub(P, 'development', 'and our [engineering methodology](development/methodology) takes it from there.', 'and the [engineering methodology](development/methodology) records where each requirement came from.')

    ip = P['applications/in-practice']
    ip.update(deck='A better part, an unchanged drawing, and a control loop that stopped settling.', hero='us-gauge',
              sections=list(IN_PRACTICE),
              links=['technology/haven/ric', 'technology/configurations/assess', 'development/transition-reference', 'perspectives/system-model'])

    P['resources/faq']['sections'] = list(FAQ)
    P['resources/faq']['answer_links'] = dict(FAQ_ANSWER_LINKS)
    P['resources/faq']['deck'] = 'Answers to questions about the organization, HAVEN, engagements and records.'

    corr = P['organization/correspondence']
    corr.update(deck='Guidance for correspondence about published references and existing engagements.',
                links=['development/engagement', 'resources/revisions', 'organization/structure'],
                sections=[
                    ('What this page is for', 'This website is a technical reference, and it does not take inquiries. Correspondence about an existing engagement goes to the contact named in its characterization record. Correspondence about a published document is easier to answer when it identifies the document precisely.'),
                    ('Identifying a reference', 'Quote the full identifier and revision, for example DHLAB-RC-002, revision 3.0. A family designation such as RC-300 is less precise than a variant such as RC-320, and a variant is less precise than a realization record. If the question concerns a superseded document, say so: the answer may depend on the [terminology in force when it was written](resources/archive/terminology-history).'),
                    ('Which domain answers', 'Questions about what a relationship is go to Systems Architecture. Questions about how an arrangement is evaluated go to Technical Development, and questions about how it behaves in its environment go to Applied Integration. Where a question belongs to more than one, the Office of Institutional Coordination decides where it goes first.'),
                    ('Starting something new', 'New work begins with a conversation rather than correspondence. [Working with Data Haven Labs](development/engagement) describes what happens before anything is written down.'),
                ])

    # ---------------------------------------------------------------- examples redistributed (identity is now one facet among several)
    edit(P, 'technology/haven', 'What must survive a change?', 'A clockmaker can replace every gear in a long-case clock over a century of repairs, and it will still keep the same time. Carry the same clock across a time zone and it is wrong the moment it arrives, though nothing inside it has been touched. HAVEN is designed to tell those two kinds of change apart, and to say which one a particular change was.')
    sub(P, 'technology/haven', 'Here is where it gets interesting. Replace an element', 'Replace an element')
    drop(P, 'technology/haven', 'Is HAVEN installed?')

    edit(P, 'applications', 'Independent records', 'An instrument upgrade, an unchanged drawing and a control loop that stopped settling. The [worked example](applications/in-practice) follows the investigation from installation to remedy.', 'Unrecorded dependencies')
    edit(P, 'applications', 'Existing infrastructure', 'Swapping out a component is usually easier than swapping out everything that has come to depend on it. The [retained infrastructure scenario](applications/infrastructure) plans for both.')

    # ---------------------------------------------------------------- double takes at intermediate depth (each resolves)
    add(P, 'development/validation', 'Better in every part, worse overall', 'An evaluation can improve in every category and decline overall. Suppose a first round passes 80 of 100 routine cases and 10 of 50 demanding ones: 90 of 150, or 60%. A second round passes 18 of 20 routine cases and 39 of 130 demanding ones. Both rates have improved, to 90% and 30%, and the total has fallen to 57 of 150, or 38%.\n\nNothing was measured wrongly. The mix of cases changed between rounds, and an overall rate cannot be compared across rounds unless the mix is held constant or reported with it. Statisticians call this Simpson’s paradox; in evaluation records it is simply a reason to keep the denominators.', after='Illustrative evaluation')
    edit(P, 'technology/configurations/rc-200', 'What does the extension inherit?', 'Adding a connection can make a network slower. Road engineers know the effect as Braess’s paradox: a new link that each driver finds individually attractive can lengthen everyone’s journey once all of them use it. Extensions to an arrangement can behave the same way, which is why RC-200 records the original boundary before describing the extension. In [AN-046](applications/infrastructure), the dependencies that were kept turn out to matter more than anything that was added.')
    add(P, 'technology/limitations', 'Limits of resolution', 'Measure a coastline with a shorter ruler and it gets longer. Dependency inventories behave in a milder version of the same way: examine an arrangement in more detail and you find more dependencies. A count is meaningful only with the level of detail at which it was made, which is why a continuity finding states its boundary and resolution along with its result.', after='Limits of comparison')
    edit(P, 'technology/limitations', 'Generality has a boundary', 'A model that ignores what a component is made of cannot tell you how strong it is. Whether that matters depends on the question being asked of the model, so the record has to state the question. RC-440 is the most generalized case, and [technical completion](perspectives/technical-completion) explains how limits like these feed into acceptance.')

    # ---------------------------------------------------------------- signposting, weak antitheses, absolutes
    sub(P, 'development/deliverables', "Here's a counterintuitive one: a replacement", 'A replacement')
    sub(P, 'development/deliverables', 'The [worked configuration transition](development/transition-reference) explains how.', 'The [worked configuration transition](development/transition-reference) shows how a removed dependency counts on both sides.')
    add(P, 'development/deliverables', 'What arrives with an accepted output', 'An acceptance record: the criteria applied, the revision of those criteria, the evidence state of each finding, and the continuity level at which each comparison was made. A finding without its criteria is not accepted as evidence, however good the number.', after='What acceptance establishes')
    sub(P, 'organization/structure', 'It is a fair question. Two teams can each own their work completely and still find that nobody owns the way it fits together. Organizing our domains around stages of one shared process is our answer,',
        'Two teams can each own their work completely and still find that nobody owns the way it fits together. We organize the domains around stages of one shared process for that reason,')
    sub(P, 'organization/framework', ' Our [documentation precedence framework](resources/precedence) treats those as two separate decisions, which is usually where the conversation goes next.', ' The [documentation precedence framework](resources/precedence) treats those as two separate decisions.')
    sub(P, 'technology/configurations', 'Maybe less than you think. A configuration built', 'A configuration built')
    sub(P, 'organization/convergence', 'Most systems hold years of good decisions that never made it into a specification.', 'Established systems usually hold years of good decisions that never made it into a specification.')
    sub(P, 'organization/convergence', ' Same foundation, different answers. [Explore the families](technology/configurations).', ' [Explore the families](technology/configurations).')
    add(P, 'organization/convergence', 'Vocabulary first', 'The Initiative’s first year produced no architecture at all. It produced a list of the terms different groups had been using in different senses, beginning with “continuity”, which meant four different things in four parts of the organization. The current [controlled terminology register](resources/terminology) descends from that list, and the four meanings were not reconciled until much later.', after='A common reference')
    add(P, 'organization/convergence', 'Questions it left open', 'Three questions were recorded as open when the Initiative closed, in a document kept separately from its completion record. Does continuity belong to an arrangement, or to the purpose it serves? Can a superseded description still be needed to read an old record? And who owns a relationship between two domains that each own their own work?\n\nThe first two returned during the [Architectural Reconciliation of 2019](resources/archive/reconciliation). The third is the reason the Office of Institutional Coordination exists, as the [organizational structure](organization/structure) explains.', after='The transition')
    sub(P, 'organization/convergence', ' Several of those came back during the [Architectural Reconciliation of 2019](resources/archive/reconciliation).', '')

    lo = 'perspectives/local-optimization'
    sub(P, lo, 'If the resource becomes a bottleneck, delays elsewhere can exceed the local benefit. The process has become more efficient; the system has not.',
        'If the resource becomes a bottleneck, delays elsewhere can exceed the local benefit, and the system as a whole gets slower.')
    sub(P, lo, 'Local capacity has increased; system throughput has not.', 'Sustained throughput stays at 60. The only thing the upgrade has produced is a queue.')
    sub(P, 'perspectives/redundancy', 'Two parallel components, each', 'Redundancy is probably the most over-counted quantity in engineering. Two parallel components, each')
    sub(P, 'applications/infrastructure', 'An unchanged interface can hide a change in behavior, and a redesigned one can carry its meaning through intact. Keeping the interface and keeping the behavior are different goals, as [the system and its representation](perspectives/system-model) explores.',
        'An unchanged interface can hide a change in behavior; a redesigned one can carry its meaning through intact. Decide which of the two the transition has to keep before deciding what to replace. [The system and its representation](perspectives/system-model) explores the gap.')

    # ---------------------------------------------------------------- heritage: concrete episodes, less generic prose
    h = 'organization/heritage'
    for heading, text in HERITAGE.items():
        edit(P, h, heading, text)
    edit(P, h, 'Different industries. Shared possibilities.', None)
    sub(P, h, ' Over time, what appeared to be a diversification of activities was increasingly understood as the emergence of a more unified understanding.', '')
    edit(P, h, 'A single source of possibility', 'Machine learning entered our work the way most technologies have: as a component whose behavior depends on the conditions it is used in. A model trained under one set of conditions and used under another is the clearest current example of a problem HAVEN already had a layer for, and RC-300 is the family usually selected for it.')
    edit(P, h, 'The next chapter', 'The first generation of HAVEN appeared fourteen years after we were founded, and the fourth twenty-five years after. The question the founders asked in 1998 was about distance. The one we work on now is about change, and the [Convergence Initiative](organization/convergence) is where the second took over from the first.')
    for old, new in HERITAGE_RENAMES.items():
        edit(P, h, old, None, new)
    sub(P, h, ' Each generation expanded not only the scope of the architecture but the possibilities that could be considered within it.', '')

    # ---------------------------------------------------------------- trajectories and lateral links
    for path, extra in {
        'technology/configurations': ['development/deliverables'],
        'technology/configurations/compare': ['development/engagement'],
        'technology/configurations/assess': ['development/engagement'],
        'perspectives': ['development/transition-reference'],
        'resources/standards': ['resources/architecture-reference'],
        'applications': ['development/engagement'],
        'organization/capabilities': ['development/engagement'],
        'development/deliverables': ['development/engagement'],
        'resources/terminology': ['resources/archive/reconciliation'],
    }.items():
        P[path]['links'] = list(dict.fromkeys(P[path]['links'] + extra))
    sub(P, 'technology/configurations/assess', 'Will the arrangement itself change? Will the conditions under which it is used change? These two distinctions establish the initial environment class.',
        'Will the arrangement itself change? Will the conditions under which it is used change? These two establish the environment class. A third input, the principal continuity requirement, checks whether the suggested family can keep what has to survive.')
    edit(P, 'technology/configurations/assess', 'Two questions about your environment', None, 'Two questions, and a check')

    # ---------------------------------------------------------------- fewer "X is not Y" headings in a row
    for path, old, new in [('technology/haven/ric', 'Connections are not relationships', 'What a connection leaves out'),
                           ('technology/haven/scl', 'A drawing is not the installation', 'Same schematic, different behavior'),
                           ('organization/framework', 'A position is not a procedure', 'Positions and procedures'),
                           ('development/configuration', 'The reference is not the arrangement', 'Reference and arrangement'),
                           ('technology/interoperability', 'Connected is not the same as useful', 'The Celsius problem')]:
        edit(P, path, old, None, new)
    sub(P, 'resources/faq', 'and [technical deliverables](development/deliverables) takes it from there.', 'and [technical deliverables](development/deliverables) describes the acceptance decisions.')
    sub(P, 'applications/in-practice', 'Finding the relationship took a week, and in most systems it is never written down until something like this happens.',
        'Finding the relationship took a week. Relationships like it are rarely written down until something like this happens.')

    P['technology/at-a-glance']['deck'] = 'The architecture behind our work.'
    P['organization/updates']['sections'].insert(0, ('08 December 2026 · Configuration applicability clarified', 'The [assessment](technology/configurations/assess) now returns OE-X, with no family selected, when either kind of variability is not yet known. It previously suggested RC-400 as a starting point. Assessments made before the change are not affected, because none were recorded.'))
    P['organization/updates']['sections'].insert(0, ('01 December 2026 · Engagement guidance published', 'A new page, [Working with Data Haven Labs](development/engagement), describes each stage of an engagement, the record it produces, and the points at which an engagement can stop.'))

    # ---------------------------------------------------------------- partial resolutions instead of bare deferrals
    sub(P, 'applications/environments', 'That rarely means a new configuration straight away. The [RC-310](technology/configurations/variant-310) and [RC-320](technology/configurations/variant-320) selection principles explain why.',
        'That rarely means a new configuration straight away. What has changed is the test the arrangement has to pass, and the [RC-310](technology/configurations/variant-310) and [RC-320](technology/configurations/variant-320) selection principles begin by asking whether the arrangement needs to follow it.')
    sub(P, 'development/deliverables', 'and the second gets harder when the receiving environment is already established. The [infrastructure application note](applications/infrastructure) shows why.',
        'and the second gets harder when the receiving environment is already established, because the dependencies it keeps have to be accepted along with what is new. The [infrastructure application note](applications/infrastructure) works through one.')
    sub(P, 'technology/configurations/rc-300', "A particular RC-300 exists only as a realization, and realizations are described together with the environment they belong to, which is why you won't find a photograph of one here. [Operational environments](applications/environments) explains why.",
        "A particular RC-300 exists only as a realization, described together with the environment it belongs to. A photograph would show one realization in one environment, and it would be read as the family, which is why you won't find one here. The [environment classes](applications/environments) show how much a realization depends on where it is.")
    sub(P, 'technology/haven/ric', 'They can both be connected networks without having the same direct connections. The [Relational Equivalence Standard](resources/standards/310) shows why the choice of comparison matters.',
        'They can both be connected networks without having the same direct connections, so whether they count as equivalent depends on which of those two properties the comparison records. The [Relational Equivalence Standard](resources/standards/310) sets the rule.')
    sub(P, 'technology/haven/scl', '[The system and its representation](perspectives/system-model) explains why the comparison boundary matters.',
        'Which of the two counts depends on where the comparison stops. [The system and its representation](perspectives/system-model) works through two resistors that agree at DC and part company at high frequency.')

    sub(P, 'organization/structure', 'The Office of Institutional Coordination handles anything that crosses domain lines.',
        'The Office of Institutional Coordination handles anything that crosses domain lines. It was established when the [Convergence Initiative](organization/convergence) closed, to answer one of the questions the Initiative had left open.')

    # ---------------------------------------------------------------- one late reframe, at archive depth (understanding dips near capitulation)
    P['resources/archive/terminology-history']['sections'].insert(0, ('HAVEN', 'In Generation 02 records the name refers to the common reference record that the architecture maintained, not to the architecture itself. A Generation 02 statement that a configuration is “in HAVEN” means that its relationships were entered in the common reference; it says nothing about how the configuration was built. The architectural sense became the only sense in Generation 03, and current documents use no other. Retrospective accounts, including [our heritage](organization/heritage) and the milestones in [our story](organization/history), use the current sense throughout.'))

    # ================================================================ review against the Prime Directive and the timeline
    # Pacing: strong legitimacy triggers must not be reachable in two clicks from the homepage's first-click cards.
    corr = P['organization/correspondence']['sections']
    corr[:] = [c for c in corr if c[0] != 'What this page is for'] + [
        ('Correspondence about an engagement', 'This website is maintained as a technical reference. Correspondence about an existing engagement goes to the contact named in its characterization record, and new work begins with a conversation rather than correspondence.')]
    for i, (h, t) in enumerate(corr):
        if h == 'Starting something new':
            del corr[i]; break
    P['resources']['links'] = ['resources/faq', 'resources/standards', 'resources/configuration-reference', 'resources/terminology']

    # First-click landings: credible, specific, and pointing forward
    P['technology']['sections'] = [
        ('What HAVEN does', 'HAVEN describes an arrangement at four levels, what it is built from, how its parts depend on one another, how it is described and what it is needed for, so that a change at one level is not mistaken for a change at another. [HAVEN at a glance](technology/at-a-glance) is the short introduction.'),
        ('Architecture', 'Five layers keep the underlying environment, the relationships it carries, their continuity and their conditions of use in view at the same time. [See how the layers fit together](technology/haven).'),
        ('Reference families', 'RC-100, RC-200, RC-300 and RC-400 are each built for a different kind of change, and the [side-by-side comparison](technology/configurations/compare) is the quickest way to find the one that fits.'),
        ('Where it stops', 'Generation 04 has limits, and we publish them: what abstraction cannot remove, what a comparison does not cover, and what no reference can promise outside its environment. [Technical limitations](technology/limitations) lists them; [continuing development](technology/roadmap) describes what comes next.'),
        ('Current documentation', 'Revision 4.2 of the [General Architecture Overview](resources/architecture-reference) is the definitive account of the current generation.'),
    ]
    P['technology']['links'] = ['technology/at-a-glance', 'technology/limitations', 'technology/roadmap', 'resources/architecture-reference']
    P['perspectives']['sections'] = [
        ('Selected reading', 'What does a test actually prove? When does a second backup become a liability? Why can a faster stage leave a line exactly as slow as before? Each essay comes from one of our technical domains, works through a real example with the numbers shown, and ends with what it means in practice.'),
        ('Where to start', 'The reliability essay is the most quantitative; the essay on systems and their representations is the most general. [When redundancy introduces new failure modes](perspectives/redundancy) and [The distinction between a system and its representation](perspectives/system-model) are good first reads.'),
    ]

    # Precision and freshness on early reference pages
    edit(P, 'resources/architecture-reference', 'Start here', 'The overview explains why HAVEN describes an arrangement at four levels and separates five architectural layers, and how the reference families express both. Readers new to the technology may prefer [HAVEN at a glance](technology/at-a-glance) before consulting the publication.')
    add(P, 'resources/architecture-reference', 'What revision 4.2 changes', 'Clause 9 now begins from the environment class rather than the reference family. Clause 5 separates a change in requirements from a change in the way they are tested, and a definition of “this document” has been added (3.1.12). Revision 4.1 remains on the [revision register](resources/revisions) for records that cite it.', after='Start here')
    add(P, 'resources/architecture-reference', 'Questions readers bring to it', 'Annex B of the overview lists the questions most often brought to it and where each is addressed, including those addressed by placing them outside its scope.', after='What revision 4.2 changes')
    # The page above promises that revision 4.1 "remains on the revision register"; until now the register did not list it.
    import history
    _i = next(k for k, r in enumerate(history.REVISIONS) if r[:2] == ('AR-001', '4.2'))
    if not any(r[:2] == ('AR-001', '4.1') for r in history.REVISIONS):
        history.REVISIONS.insert(_i, ('AR-001', '4.1', '2025-05-19', 'R', 'Retained for records that cite it.', 'resources/architecture-reference'))
    edit(P, 'technology/configurations/compare', 'Interpretation', 'A difference between two columns is a difference between references. It is not necessarily a difference in what an arrangement would do in service, which depends on its environment.')

    # A repeated example replaced with a different principle
    edit(P, 'technology/haven/arl', 'Which change calls for action?', 'A flow meter accurate to within one per cent is more than adequate for monthly accounting, and it may be inadequate for the dosing loop it is later asked to feed. Nothing about the meter has changed. [AN-034](applications/adaptive) separates the two changes before a reference is assigned.', 'The same accuracy, a different use')

    # Escalation: the roadmap leads back toward the open question about names
    add(P, 'technology/roadmap', 'An open question', 'One question is older than Generation 04: whether the common reference record and the architecture should share a name. Earlier generations used one name for both, and the [historical terminology supplement](resources/archive/terminology-history) records how the distinction was drawn. It has been raised at each revision since and is still open.')
    P['technology/roadmap']['links'] = ['technology/limitations', 'resources/revisions', 'organization/history', 'development/maturity']
    P['technology/limitations']['links'] = list(dict.fromkeys(P['technology/limitations']['links'] + ['technology/roadmap']))

    # Small corrections
    P['organization/principles']['deck'] = 'Four ideas we apply before deciding how anything is built.'
    sub(P, 'organization/structure', ' Where all of these responsibilities meet is set out in the [development framework](development).',
        ' Where these responsibilities meet in practice is shown stage by stage in [Working with Data Haven Labs](development/engagement).')
    terms = P['resources/terminology']['sections']
    i = next(k for k, (h, _) in enumerate(terms) if h == 'Implementation')
    terms.insert(i, ('HAVEN', 'The generalized architecture described in DHLAB-AR-001 and expressed through the RC reference families. Earlier records use the name in a narrower sense; see the [historical terminology supplement](resources/archive/terminology-history).'))

    # ================================================================ visual and template pass
    # Each application note carries its own review record (identical boilerplate across documents read as a template)
    REVIEW = {
        'applications/distributed': [['Characterization', 'E2 · Assessed'], ['Configuration selection', 'RC-220'], ['Acceptance basis', 'Shared meaning, tested at the interface'], ['Open item', 'Maintenance of the common record after an update']],
        'applications/adaptive': [['Characterization', 'E1 · Characterized'], ['Configuration selection', 'RC-310 (provisional)'], ['Acceptance basis', 'Against the new requirement'], ['Open item', 'Whether the arrangement must also change']],
        'applications/infrastructure': [['Characterization', 'E3 · Reconciled'], ['Configuration selection', 'RC-210; RC-410 under review'], ['Acceptance basis', 'Retained dependencies accepted with the extension'], ['Open item', 'Where the old environment ends']],
        'development/transition-reference': [['Characterization', 'E2 · Assessed'], ['Configuration selection', 'RC-320'], ['Acceptance basis', 'C1 continuity; dependency removal shown by difference'], ['Open item', 'C2 and C3 not established']],
    }
    for path, rows in REVIEW.items():
        P[path]['review'] = rows
    # The four layer pages share one head treatment (layer figure, no photograph)
    P['technology/haven/substrate'].pop('hero', None)

    # Presupposed reference (used sparingly: What we do "that reaction", Validation "the Data Haven reference model", and this)
    sub(P, 'development/methodology', 'Reading them as percentages of completion is the most common mistake.',
        'Reading them as percentages of completion is the most common mistake, and it was the one that prompted the 2017 review.')

    # ================================================================ photographs, round two (literal-to-ambiguous imagery)
    SECTION_PHOTOS = {
        'organization/principles': {'Understand the relationship': 'us-traffic', 'Preserve intent': 'us-notebook',
                                    'Distinguish capability from value': 'us-cranehall', 'Make change possible': 'us-rails'},
        'organization/convergence': {'Vocabulary first': 'us-cardfile'},
        'technology/haven/substrate': {'What the medium cannot carry': 'us-papermap'},
        'technology/haven/scl': {'Same schematic, different behavior': 'us-cabletray'},
        'technology/haven/arl': {'When the environment changes': 'us-parkingmeter'},
        'technology/interoperability': {'The Celsius problem': 'us-thermometer'},
        'technology/limitations': {'Limits of resolution': 'us-coastline'},
        'applications/in-practice': {'What the record would have said': 'us-valvesign'},
        'perspectives/system-model': {'A useful counterexample': 'us-pcb'},
        'perspectives/redundancy': {'A common dependency': 'us-powerstrip'},
        'development/deliverables': {'What arrives with an accepted output': 'us-stamp'},
        'development/validation': {'Better in every part, worse overall': 'us-marbles'},
        'development/integration': {'A useful handover': 'us-keys'},
        'organization/structure': {'Who owns a relationship?': 'us-fieldfence'},
        'applications/infrastructure': {'Where does the old environment end?': 'us-extension'},
        'technology/roadmap': {'An open question': 'us-fork'},
        'organization/heritage': {'Beyond geography': 'us-dial'},
        'development/transition-reference': {'A dependency outside the drawing': 'us-buriedcable'},
        'technology/haven': {'What must survive a change?': 'us-worldclocks'},
        'perspectives/technical-completion': {'A verification example': 'us-tape'},
        'applications/distributed': {'Who maintains the common record?': 'us-noticeboard'},
        'organization/correspondence': {'Correspondence about an engagement': 'us-bell'},
        'development/engagement': {'What we ask you to bring': 'us-records'},
        'perspectives/simplification': {'What a shorter description can do': 'us-timetable'},
    }
    P['development/maturity']['hero'] = 'us-seedlings'
    for path, photos in SECTION_PHOTOS.items():
        P[path]['feature'] = True   # photo beside its section (alternating), not a full-width block above short text
        heads = {h for h, _ in P[path]['sections']}
        for h, key in photos.items():
            assert h in heads, (path, h)
            P[path].setdefault('photos', {})[h] = key
    import rc12_photos
    rc12_photos.INTERLUDES['development/engagement'] = ('us-boardroom', 2)
    rc12_photos.INTERLUDES['perspectives/local-optimization'] = ('us-containers', 4)

    # ================================================================ pedantic over-explanation (sincere, formally correct, deep)
    def _term_insert(name, text, before):
        terms = P['resources/terminology']['sections']
        i = next(k for k, (h, _) in enumerate(terms) if h == before)
        terms.insert(i, (name, text))
    _term_insert('Date', 'The date on which a record is recorded as having been issued. It may differ from the date on which the record was issued. See the [revision register](resources/revisions).', 'Developmental maturity')
    _term_insert('Revision', 'An issued version of a document. A version that has not been issued is a draft; every revision was a draft until it was issued, and remains a revision after it is superseded.', 'Substrate')
    _term_insert('Unchanged', 'A characterization indicating that no change was identified at the level assessed. It does not establish that nothing changed, and it is recorded with the level at which it was made. See the [Systems Continuity Layer](technology/haven/scl).', 'Validity')
    faq = P['resources/faq']['sections']
    i = next(k for k, (h, _) in enumerate(faq) if h == 'Are all frequently referenced topics represented here?')
    faq.insert(i, ('Is a copy of a reference also a reference?', 'A copy of a reference is a reference to the extent that it is identical to it. Where a copy and the reference differ, the reference applies, including where the copy is more recent. Printed copies are uncontrolled from the moment they are printed.'))

    # ================================================================ photographs: the passage names what the photo shows
    sub(P, 'organization/structure', 'still find that nobody owns the way it fits together.',
        'still find that nobody owns the way it fits together, in the way two neighbors can each own a field and neither own the fence.')
    sub(P, 'organization/principles', 'Capability only matters in the conditions where it can make a difference.',
        'Capability only matters in the conditions where it can make a difference. A crane rated for forty tonnes lifts nothing in an empty hall.')

    # ================================================================ assessment: the OE-X outcome, and no repeated disclaimer
    P['technology/configurations/assess']['cites'] = ['resources/archive/rc-000']   # the OE-X result links it from site.js
    sub(P, 'technology/configurations/assess', 'It does not establish suitability.',
        'It does not establish suitability. If either answer is not yet known, the result is OE-X and no family is selected.')
    sub(P, 'technology/configurations/assess', 'The result identifies a reference family for the choices entered, not an operating recommendation. ', '')

    # ================================================================ simplification: the numbers shown (the hub promises them)
    # Sincere arithmetic whose result is mildly absurd: the summary grows to three pages and is, by the position, correct.
    add(P, 'perspectives/simplification', 'The 2021 briefing summary',
        'A one-page summary of the twelve-page [General Architecture Overview](resources/architecture-reference) was prepared for a briefing in 2021. '
        'It left out the distinction between a configuration and its realization, which was accurate for the briefing and would have been misleading almost anywhere else.\n\n'
        'The note stating when the summary could be relied on ran to two pages. The briefing had asked for one page and received three: still a quarter of the original and, by the position below, the correct length.',
        after='When simplification changes the answer')

    # ================================================================ milestones (Our story): the short version, with two quiet oddities
    # The FAQ answer on "The Lab and The Labs" links here, so the singular name and the change to the plural are recorded.
    # 2017 is named for the continuity question, not the "2017 review" that methodology presupposes: the year rings a bell
    # and the entry does not resolve it. 2022 is a records event presented as a company milestone.
    P['organization/history']['sections'].append(('Milestones', 'The record in brief. [Our heritage](organization/heritage) tells the longer story.'))
    P['organization/history']['milestones'] = {'Milestones': MILESTONES}

    # ---------------------------------------------------------------- page metadata used by build.py
    for path, ask in ASK.items():
        if path in P:
            P[path]['ask'] = ask
    for path, unit in PERSPECTIVE_UNITS.items():
        P[path]['unit'] = unit
