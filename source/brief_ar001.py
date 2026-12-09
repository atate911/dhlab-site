"""DHLAB-AR-001, HAVEN: General Architecture Overview, revision 4.2. Content for source/briefs.py.

The document twenty-nine pages call the definitive account. Format: internal/technical-briefs.md.
"""

DOC = {
    'id': 'AR-001',
    'title': 'HAVEN: General Architecture Overview',
    'subtitle': 'The generalized architecture of generation 04: levels of characterization, architectural layers, '
                'interfaces and the reference families through which the architecture is expressed',
    'kind': 'Technical reference',
    'rev': '4.2', 'date': '04 November 2026', 'status': 'Current',
    'supersedes': 'Revision 4.1 (2025-05-19), except for records that cite it',
    'owner': 'Systems Architecture (SA)',
    'abstract': 'This document describes the generalized architecture of HAVEN, generation 04. It establishes the four '
                'levels at which an arrangement is characterized (structure, relationships, representation and '
                'significance in use), the five architectural layers that keep a change at one level from being '
                'mistaken for a change at another, the interfaces between those layers, and the reference families '
                'through which the architecture is expressed. It states the principles on which the architecture '
                'rests, the requirements that follow from them and the limits within which they hold. It does not '
                'describe a configuration, a realization or an environment, each of which is described with reference '
                'to it, and it is not itself assessed for conformance. Where the reader requires the selection of a '
                'reference, the method of comparison or the acceptance of an output, the documents that address them '
                'are identified, together with the clauses of this document on which they depend.',
    'keywords': ['generalized architecture', 'levels of characterization', 'continuity', 'relational integration',
                 'adaptive realization', 'reference family', 'interface designation', 'generation 04'],
    'revisions': [['Rev.', 'Date', 'Description'],
                  ['1.3', '2012', 'First-generation reference; common architecture established. Superseded.'],
                  ['2.4', '2017', 'Configuration separated from representation. Superseded.'],
                  ['3.6', '2023', 'Continuity dimensions reconciled; retained distinctions annotated. Superseded.'],
                  ['4.0', '2023-09-14', 'Fourth-generation reference. Superseded.'],
                  ['4.1', '2025-05-19', 'Superseded, except for records that cite it.'],
                  ['4.1.1', '2025-06-02', 'Errata to 4.1: issue date corrected to 12 May 2025.'],
                  ['4.2', '2026-11-04', 'Clause 9 begins from the environment class; clause 5 separates a change in '
                                        'requirements from a change in the way they are tested; definition 3.1.12 '
                                        '(this document) added. Current. Dates are recorded as issued; see "Date" in '
                                        'DHLAB-CTR-004.']],
    'foreword': [
        'This fourth-generation reference is issued under the [documentation framework](resources/precedence) by '
        'Systems Architecture (SA), checked by Technical Standards & Continuity (TSC) and approved for issue by the '
        'Office of Institutional Coordination (OIC). Configuration & Records Management (CRM) is its custodian.',
        'This fourth revision of the fourth generation cancels and replaces revision 4.1, which has been technically '
        'revised. Revision 4.1 remains applicable to records that cite it, and errata 4.1.1 remain applicable to '
        'revision 4.1, including to records that cite revision 4.1 without citing its errata.',
        'The main changes compared with the previous revision are as follows:',
        ('list', ['clause 9 now begins from the environment class rather than from the reference family;',
                  'clause 5 separates a change in requirements from a change in the way the requirements are tested;',
                  'a definition of “this document” has been added (3.1.12);',
                  'the annex listing questions that this document does not answer has been extended to reflect the '
                  'questions most often brought to revision 4.1.'], 'dash'),
        'Attention is drawn to the possibility that some of the elements of this document may be the subject of '
        'interpretation under documents that take this document as their interpretive basis. Such interpretation is '
        'outside the scope of this document (see Annex C).',
        'Questions on this document should be directed to the contact named in the relevant characterization record.',
    ],
    'introduction': [
        ('clause', '0.1', 'General', [
            'A clockmaker can replace every gear in a long-case clock over a century of repairs, and it will still keep '
            'the same time. Carry the same clock across a time zone and it is wrong the moment it arrives, though '
            'nothing inside it has been touched. HAVEN is designed to tell those two kinds of change apart, and to say '
            'which one a particular change was.',
            'The architecture does this by describing an arrangement at four levels, so that a change at one level is '
            'not mistaken for a change at another, and by keeping the description of those levels in five layers whose '
            'responsibilities do not overlap. The levels are stated in clause 7 and the layers in clause 6. The '
            'principles from which both follow are stated in clause 5, and should be read first by readers who intend '
            'to read the clauses in the order recommended in 0.3.',
            ('note', 'The example of the clock is informative. It is used throughout this document because it is '
                     'familiar, not because the architecture is limited to arrangements that keep time.'),
        ]),
        ('clause', '0.2', 'Relationship to other documents', [
            'This document is the interpretive basis of the documents that express, compare and classify arrangements '
            'described with HAVEN. Each of those documents is also a normative reference of this document (clause 2). '
            'The relationship is shown in Figure 1.',
            ('figure', 'doc_relationships', 'Relationship of this document to the documents it references and '
                                            'that reference it', 'col'),
            'Where this document and a document that takes it as its interpretive basis appear to differ, the '
            '[documentation framework](resources/precedence) determines which applies. Where the documentation '
            'framework is itself in question, the matter is outside the scope of this document (Annex C, C.6).',
            ('note', 'Figure 1 shows the documents and the direction of reference between them. It does not show an '
                     'order of reading. An order of reading is recommended in 0.3.'),
        ]),
        ('clause', '0.3', 'Reading order', [
            'Clauses 5 to 12 can be read in any order; the order given is recommended. Readers unfamiliar with the '
            'terms should read clause 3 first. Readers new to HAVEN may prefer [HAVEN at a '
            'glance](technology/at-a-glance), which refers to this document for the complete account.',
            'A summary of this document is given in Annex A. The summary is informative and is intended for readers '
            'who have read this document.',
        ]),
        ('clause', '0.4', 'Conventions', [
            'Clauses are numbered in the decimal system. A reference to a clause includes its subclauses unless the '
            'subclause is cited. A reference to this document without a revision is a reference to the revision in '
            'force when the reference is read (3.1.12).',
            'Notes and examples are informative. They do not contain requirements, including where they repeat a '
            'requirement stated elsewhere, in which case the requirement stated elsewhere applies.',
        ]),
    ],
    'clauses': [
        ('1', 'Scope', [
            'This document describes the generalized architecture of HAVEN: the four levels at which an arrangement is '
            'characterized, the five layers that keep those levels apart, the interfaces between the layers, and the '
            'reference families through which the architecture is expressed.',
            'This document specifies principles and requirements for the description of arrangements using the '
            'architecture. It does not specify how an arrangement is built, operated, compared or accepted.',
            'It does not describe a configuration, a realization or an environment. Each of these is described with '
            'reference to this document. Matters outside its scope are listed in Annex C.',
            ('note', 'An arrangement can be physical, logical or both (6.1). Nothing in this clause limits the kinds of '
                     'arrangement to which this document can be applied, and nothing in it establishes that a '
                     'particular arrangement has been described using it.'),
        ]),
        ('2', 'Normative references', [
            'The following documents are referred to in the text in such a way that some or all of their content '
            'constitutes requirements of this document. For dated references, only the revision cited applies. For '
            'undated references, the latest revision of the referenced document applies, including any revision issued '
            'after this document.',
            ('list', ['DHLAB-CTR-004, [Controlled terminology register](resources/terminology)',
                      'DHLAB-RC-002, [Generalized Reference Configuration](resources/configuration-reference)',
                      'DHLAB-MD-017, [Continuity Assessment Methodology](resources/continuity-methodology)',
                      'DHLAB-MD-025, [Realization Maturity Classification](development/maturity)',
                      'DHLAB-STD-210, [Architectural boundary designation](resources/standards/210)',
                      'DHLAB-STD-310, [Relational equivalence](resources/standards/310)',
                      'DHLAB-STD-410, [Operational context classification](resources/standards/410)',
                      'DHLAB-AR-001, revision 4.1, for the interpretation of records that cite it'], 'dash'),
            ('note', 'Each document listed above takes this document as its interpretive basis. The list is therefore '
                     'also a list of the documents in which the meaning of this document is applied.'),
        ]),
        ('3', 'Terms, definitions and abbreviated terms', [
            ('clause', '3.1', 'Terms and definitions', [
                'For the purposes of this document, the terms and definitions given in DHLAB-CTR-004 and the following '
                'apply. Where a term is defined both here and in DHLAB-CTR-004, the definition given here applies to '
                'this document and the definition given in DHLAB-CTR-004 applies to the use of this document.',
                ('term', '3.1.1', 'arrangement', 'elements and the relationships between them, considered together', [], None),
                ('term', '3.1.2', 'element', 'part of an arrangement (3.1.1) that can be replaced without the '
                 'arrangement ceasing to be described', ['Whether the arrangement ceases to be the same arrangement is '
                 'determined at a stated level of characterization (3.1.5) and not by this definition.'], None),
                ('term', '3.1.3', 'relationship', 'dependency of one element (3.1.2) on another, recorded independently '
                 'of either', ['A relationship can be directional, reciprocal or conditional on a third element.'], None),
                ('term', '3.1.4', 'reference', 'description against which an arrangement (3.1.1) can be compared',
                 ['A reference is not an arrangement, although an arrangement can be described as one.'], None),
                ('term', '3.1.5', 'level of characterization', 'one of C0, C1, C2 and C3, at which a comparison of '
                 'two descriptions of an arrangement is made', ['The levels are not rankings (7.2).'], None),
                ('term', '3.1.6', 'transition', 'change from one description of an arrangement to another, considered '
                 'at one or more levels of characterization (3.1.5)', [], 'DHLAB-MD-017, modified'),
                ('term', '3.1.7', 'conditions of use', 'circumstances under which an arrangement is required to be '
                 'useful, including the criteria by which its usefulness is judged', [], None),
                ('term', '3.1.8', 'realization', 'arrangement (3.1.1) considered under its conditions of use (3.1.7)', [], None),
                ('term', '3.1.9', 'substrate', 'underlying environment through which relationships (3.1.3) are '
                 'expressed', ['A substrate can be physical, logical or both. The architecture is not a substrate.'],
                 'DHLAB-CTR-004'),
                ('term', '3.1.10', 'interface designation', 'record of what a boundary between layers does, made '
                 'without regard to what the boundary looks like', [], 'DHLAB-STD-210, modified'),
                ('term', '3.1.11', 'HAVEN', 'see DHLAB-CTR-004', ['DHLAB-CTR-004 gives HAVEN as the subject of '
                 'DHLAB-AR-001.'], None),
                ('term', '3.1.12', 'this document', 'DHLAB-AR-001 at the revision cited or, where no revision is cited, '
                 'at the revision in force when the citation is read', ['A citation of this document made before '
                 'revision 4.2 does not refer to 3.1.12.', 'A citation of this document made after revision 4.2 and '
                 'without a revision refers to 3.1.12 at the revision in force when the citation is read, which need '
                 'not be revision 4.2.'], None),
            ]),
            ('clause', '3.2', 'Abbreviated terms', [
                ('abbr', [('AE', 'Application Environment'), ('ARL', 'Adaptive Realization Layer'),
                          ('C0–C3', 'levels of characterization: structure, relationships, representation, '
                                         'significance in use'),
                          ('CTR', 'controlled terminology register'), ('FS', 'Foundational substrate'),
                          ('IF-A, -C, -R, -S, -X', 'interface designations (6.6)'),
                          ('OE-A to OE-D, OE-X', 'environment classes (DHLAB-STD-410)'),
                          ('RC', 'reference configuration'), ('RIC', 'Relational Integration Core'),
                          ('SCL', 'Systems Continuity Layer')]),
            ]),
        ]),
        ('4', 'Conformance', [
            'Conformance is not assessed against this document. A configuration conforms to its reference family '
            '(DHLAB-RC-002); a realization is accepted against the criteria recorded for it (see [Technical '
            'deliverables](development/deliverables)). This document is the basis on which both are interpreted.',
            'A statement that an arrangement is “HAVEN-compliant” has no defined meaning under this document. '
            'A statement that an arrangement has been described using HAVEN means that its description satisfies the '
            'requirements of this document, which are summarized in the final annex.',
            ('note', 'A description can satisfy the requirements of this document without the arrangement it describes '
                     'being suitable for any purpose. Suitability is a property of a realization (3.1.8).'),
        ]),
        ('5', 'Architectural principles', [
            ('clause', '5.1', 'What must survive a change', [
                'Every change to an arrangement raises the question of what has to survive it. The architecture does '
                'not answer the question. It requires that the question be asked at a stated level, and that the answer '
                'be recorded with the level at which it was given.',
                ('example', 'The gears of the clock in 0.1 are replaced over a century; at C0 the clock has changed '
                            'completely, at C1 not at all. The clock carried across a time zone has not changed at '
                            'C0, C1 or C2, and has changed at C3.'),
                ('req', 'AR1-R-001', 'A description of a transition shall state the level or levels of '
                 'characterization at which it is made.', 'Inspection'),
            ]),
            ('clause', '5.2', 'Separation of elements and relationships', [
                'The Relational Integration Core keeps relationships on their own record, apart from the elements that '
                'carry them. Replace an element and its relationships stay described. Whether they survive the '
                'replacement is a question for the next layer.',
                'Separation does not imply independence. A relationship recorded apart from its elements remains a '
                'relationship between those elements, and a description that records the relationship without '
                'identifying the elements it relates does not describe a relationship within the meaning of 3.1.3.',
                ('req', 'AR1-R-002', 'A description of an arrangement shall record each relationship separately from '
                 'the elements it relates, and shall identify those elements.', 'Inspection'),
            ]),
            ('clause', '5.3', 'Determination of what is retained', [
                'The Systems Continuity Layer asks what a comparison has to preserve: structure, relationships, '
                'representation or significance in use. A change can pass on one count and fail on another, which is '
                'why one assessment rarely tells the whole story of a transition.',
                'Revision 4.2 separates a change in requirements from a change in the way the requirements are tested. '
                'A comparison made against a revised test is not a comparison of the arrangement, even where the '
                'arrangement is unchanged, until the test has itself been compared with the test it replaces.',
                ('req', 'AR1-R-003', 'Where the criteria of a comparison have changed, the description shall record '
                 'the change in criteria separately from any change in the arrangement.', 'Review of record'),
            ]),
            ('clause', '5.4', 'Conditions of use', [
                'Sometimes nothing changes and it still stops working, because the requirements moved. The Adaptive '
                'Realization Layer separates changes to the arrangement from changes to the circumstances that made it '
                'useful.',
                ('note', 'The conditions of use of an arrangement are part of its description and not part of the '
                         'arrangement. An arrangement described without its conditions of use is described, but not '
                         'as a realization (3.1.8).'),
            ]),
            ('clause', '5.5', 'Concurrent decisions', [
                'Replace an element just as the requirements change, and three decisions arrive at once: which '
                'relationships carry forward, which of them survived, and which still matter. The architecture gives '
                'each decision its own layer so that the three can be taken separately, and in an order that the '
                'architecture does not prescribe.',
                ('req', 'AR1-R-004', 'A description of a transition in which an element is replaced and the conditions '
                 'of use change shall record the decisions of integration, continuity and realization separately.',
                 'Inspection'),
                ('note', 'The RC-300 family is the family usually selected where the three decisions arise together '
                         '(clause 9). Its variants differ in which of the decisions can be taken separately.'),
            ]),
        ]),
        ('6', 'Architectural layers and interfaces', [
            'The architecture consists of five layers. Each layer is responsible for one kind of question that a change '
            'raises, and the boundary between two layers is an interface whose designation records what the boundary '
            'does (6.6). The layers and interfaces are shown in Figure 2 and their responsibilities in Table 1.',
            ('figure', 'layer_model', 'The five architectural layers and the interfaces between them', 'full'),
            ('table', 'Responsibilities of the architectural layers',
             ['Layer', 'Question for which the layer is responsible', 'Records', 'Does not record'],
             [['AE Application Environment', 'Where does the arrangement do its job?', 'Uses, users and conditions '
               'served', 'Whether the conditions are appropriate'],
              ['ARL Adaptive Realization Layer', 'Has the arrangement changed, or the circumstances?', 'Changes of '
               'circumstance distinguished from changes of arrangement', 'The circumstances themselves'],
              ['SCL Systems Continuity Layer', 'What does a comparison preserve?', 'Comparisons at C0 to C3 with '
               'boundary and resolution', 'Whether what was preserved still matters'],
              ['RIC Relational Integration Core', 'Which relationships exist?', 'Relationships, apart from the elements '
               'that carry them', 'Whether a relationship survived a change'],
              ['FS Foundational substrate', 'Through what are relationships expressed?', 'The participation of the '
               'substrate (FS-1 to FS-3, FS-X)', 'The quality of the substrate']],
             [0.22, 0.28, 0.27, 0.23], 'full'),
            ('clause', '6.1', 'Foundational substrate (FS)', [
                'Two arrangements can express the same relationship using different underlying elements. Think of a '
                'route shown on paper and on a screen: the material changes, but the route need not. HAVEN uses a '
                'similar distinction between the substrate and the architecture it supports.',
                'FS-1 describes a native relationship to the architecture; FS-2 uses mediation; FS-3 combines substrate '
                'relationships. FS-X is a generalized designation. These are descriptions of how the foundation '
                'participates, not a ranking of its quality.',
                ('table', 'Substrate designations', ['Designation', 'Participation of the substrate'],
                 [['FS-1', 'native: relationships are expressed directly'], ['FS-2', 'mediated: relationships are '
                   'expressed through an intermediate representation'], ['FS-3', 'composite: relationships are expressed '
                   'through more than one substrate'], ['FS-X', 'generalized: the participation is not specified']],
                 [0.3, 0.7], 'col'),
                'Consider two representations of a directed relationship, one expressed by an adjacency matrix and the '
                'other by a list of ordered pairs. The representations differ in storage requirements and access '
                'patterns, yet preserve the same edge set. Preservation is established with respect to specified '
                'characteristics, not every property of the representation.',
                ('note', 'The example does not establish that the relevant characteristics of a particular realization '
                         'are limited to its relational topology. A printed map can describe a route, but it cannot '
                         'report a newly closed road.'),
                ('req', 'AR1-R-005', 'A description shall assign a substrate designation to each substrate through which '
                 'a recorded relationship is expressed, or shall record FS-X.', 'Inspection'),
            ]),
            ('clause', '6.2', 'Relational Integration Core (RIC)', [
                'A connection tells us that two elements can interact. It does not tell us what either expects from the '
                'other. Two interfaces may therefore be connected correctly while the intended function remains absent. '
                'The RIC separates the description of elements from the description of their relationships.',
                'When an element changes, the relationships it participates in can be considered separately. Some may be '
                'retained, others re-established. This makes it possible to evaluate the change without treating every '
                'connected element as a new integration problem.',
                'A relationship may be directional, reciprocal, or conditional upon a third element. The directed '
                'relations A to B and B to A are distinguishable even when the set of participating elements is '
                'unchanged. The integration model preserves this distinction where directionality is significant to '
                'subsequent characterization, and records where it has been judged not to be.',
                ('example', 'A device sends a reading once a second while its receiver expects one every ten '
                            'milliseconds. Both sides function exactly as designed. The relationship between them is '
                            'recorded in the RIC; whether it is satisfied is not.'),
            ]),
            ('clause', '6.3', 'Systems Continuity Layer (SCL)', [
                'A record of unchanged component identifiers is not evidence that the corresponding relationships have '
                'remained intact. Similarly, a change in identifiers need not imply a change in those relationships. '
                'The continuity layer distinguishes the characteristics of a transition from the characteristics used '
                'to assess it.',
                'Let a representation contain a set of relationships R, and let a subsequent representation contain R′. '
                'A mapping between the two may preserve selected relationships without preserving every property of '
                'either representation:',
                ('eq', 'M : R → R′ preserves S ⊆ R if, for every r ∈ S, M(r) is defined and '
                       'has the characteristics of r that are material at the stated level',
                 'where the selection of S is an independent consideration; agreement between the representations '
                 'cannot establish its relevance (DHLAB-MD-017).'),
                'A less obvious case arises when the criteria used to compare the two states have changed. A successful '
                'assessment against the new criteria does not establish that the earlier assessment would have produced '
                'the same result. This was the central distinction addressed during the [2019 Architectural '
                'Reconciliation](resources/archive/reconciliation).',
            ]),
            ('clause', '6.4', 'Adaptive Realization Layer (ARL)', [
                'An arrangement may remain exactly the same while its usefulness changes. A signal that arrives within a '
                '40 millisecond deadline may arrive too late if that deadline becomes 20 milliseconds. A 30 millisecond '
                'signal has not changed, but the timing requirement has. A comparison under the original requirement '
                'still gives the original result; a comparison under the new one need not.',
                'A configuration may be valid with respect to its internal specification while remaining unsuitable for '
                'a context in which the specification is applied. A correctly implemented measurement interface may '
                'provide a quantity that is irrelevant to the decision being made. The realization model distinguishes '
                'internal correspondence from contextual utility without prescribing a single interpretation of utility.',
                ('example', 'A flow meter accurate to within one per cent is more than adequate for monthly accounting, '
                            'and it may be inadequate for the dosing loop it is later asked to feed. Nothing about the '
                            'meter has changed.'),
            ]),
            ('clause', '6.5', 'Application Environment (AE)', [
                'The AE is where the arrangement does its job: the uses, users and conditions it serves. The AE is '
                'described but not specified by the architecture. A description that specified the AE would describe '
                'an environment, which is outside the scope of this document (clause 1).',
                ('note', 'The environment class of an AE is determined under DHLAB-STD-410 and is not a property of the '
                         'layer.'),
            ]),
            ('clause', '6.6', 'Interfaces', [
                'An interface designation records what a boundary does, not what it looks like. The designations are '
                'identified under DHLAB-STD-210 and are listed in Table 3.',
                ('table', 'Interface designations', ['Designation', 'Boundary', 'Function'],
                 [['IF-S', 'FS / RIC', 'faces the substrate'], ['IF-R', 'RIC / SCL', 'relational'],
                  ['IF-C', 'SCL / ARL', 'associated with continuity'], ['IF-A', 'ARL / AE', 'faces the application'],
                  ['IF-X', 'any', 'spans contexts that are characterized separately']], [0.24, 0.26, 0.5], 'col'),
                'When a sender reports Fahrenheit and a receiver needs Celsius, the translation can live at the '
                'interface so that neither side has to change its own convention. Where the translation is recorded is '
                'a matter for DHLAB-STD-210.',
                ('req', 'AR1-R-006', 'Each boundary between layers at which a relationship is recorded shall be given an '
                 'interface designation.', 'Inspection'),
            ]),
        ]),
        ('7', 'Levels of characterization', [
            ('clause', '7.1', 'The four levels', [
                'An arrangement is characterized at four levels: C0 concerns structural characteristics, what it is '
                'built from; C1 concerns relationships, how its parts depend on one another; C2 concerns '
                'representation, how it is described; and C3 concerns significance in use, what it is needed for.',
                'Any one of these can change while the others stay put, and each calls for a different response. '
                'Renumber every location in a plant and nothing physical has moved. Fit a better part and the drawings '
                'may not change at all, while the system around it starts to behave differently. Telling the four apart '
                'sounds straightforward. In a large system with decades of history behind it, it is most of the work.',
            ]),
            ('clause', '7.2', 'Independence of the levels', [
                'The levels are not rankings. A transition can satisfy C1 while failing C0, and the reverse is also '
                'possible. The applicable level depends on the characteristics that must survive the transition, and '
                'not on the characteristics that happen to have been examined. The independence is shown in Figure 3.',
                ('figure', 'continuity_matrix', 'Independence of outcomes between levels of characterization', 'col'),
                ('note', 'Figure 3 shows that no outcome at one level determines the outcome at another. It does not show '
                         'that outcomes at different levels are unrelated. They are often related; the relation is not '
                         'determined by the levels.'),
            ]),
            ('clause', '7.3', 'Three ordinary changes', [
                'Table 4 reads three ordinary changes at the four levels. Judged at the wrong level, each one gives the '
                'wrong answer.',
            ]),
            ('table', 'Three ordinary changes read at four levels of characterization',
             ['Change', 'C0 structure', 'C1 relationships', 'C2 representation', 'C3 significance in use', 'Remark'],
             [['Renumber every location', 'Unchanged', 'Unchanged', 'Changed', 'Unchanged', 'The records disagree. '
               'Nothing has moved.'],
              ['Fit a faster pressure sensor', 'Changed', 'Changed', 'Unchanged', 'Unchanged', 'The drawing is unchanged. '
               'The control loop behaves differently (Annex D).'],
              ['Use a demand forecast in a new region', 'Unchanged', 'Unchanged', 'Unchanged', 'Changed', 'Nothing has '
               'been edited. Its accuracy can still fall.']],
             [0.2, 0.12, 0.13, 0.13, 0.14, 0.28], 'full'),
            ('clause', '7.4', 'Unchanged', [
                'A finding of “unchanged” indicates that no change was identified at the level assessed. It does '
                'not establish that nothing changed, and it is recorded with the level at which it was made '
                '(DHLAB-CTR-004).',
                ('req', 'AR1-R-007', 'A finding that an arrangement is unchanged shall state the level, boundary and '
                 'resolution at which it was made.', 'Review of record'),
                ('req', 'AR1-R-008', 'A finding at one level shall not be presented as a finding at another.', 'Review of record'),
            ]),
        ]),
        ('8', 'Interoperability', [
            ('clause', '8.1', 'Compatibility and interoperability', [
                'Compatibility establishes coexistence. Interoperability concerns functional relationships. Two systems '
                'can exchange a number perfectly and still mean different things by it. Send 20 degrees Celsius to a '
                'system that reads Fahrenheit and the connection works while the result does not.',
                ('table', 'Four things to check', ['Question', 'Interoperability'],
                 [['Can the elements connect?', 'structural'], ['Do they share a representation?', 'representational'],
                  ['Do they read the relationship the same way?', 'relational'],
                  ['Is the relationship still useful under present conditions?', 'contextual']], [0.68, 0.32], 'col'),
            ]),
            ('clause', '8.2', 'Boundary conditions', [
                'A common representation can facilitate exchange without ensuring that the recipient interprets the '
                'exchanged characteristics in an equivalent manner. Structural compatibility is thus necessary in some '
                'contexts but insufficient to establish functional interoperability. The interface designation '
                'identifies where the relationship is characterized; it does not itself establish how the relationship '
                'is realized.',
                ('req', 'AR1-R-009', 'A claim of interoperability shall state which of the four kinds in Table 5 it '
                 'concerns.', 'Inspection'),
            ]),
        ]),
        ('9', 'Reference families', [
            ('clause', '9.1', 'Beginning from the environment class', [
                'Revision 4.2 begins this clause from the environment class rather than from the reference family. The '
                'environment class is determined under DHLAB-STD-410 from two independent determinations, of structural '
                'and of contextual variability (Figure 4). Where a single pair of determinations is not yet appropriate, '
                'the class is OE-X and no family is selected.',
                ('figure', 'env_matrix', 'Environment classes', 'col'),
                ('note', 'Where an arrangement serves several contexts, each with its own pair of determinations, the '
                         'contexts are classified separately before RC-400 is considered (DHLAB-RC-002). RC-400 is not '
                         'selected from the class OE-X, although OE-X is its primary environment.'),
            ]),
            ('clause', '9.2', 'The four families', [
                'The four families are not small, medium, large and extra large. Each answers a different question. '
                'RC-100 keeps the reference direct, RC-200 extends a boundary that already exists, RC-300 separates '
                'changes to the arrangement from changes to its use, and RC-400 works across contexts that are '
                'characterized independently. Their coverage of the levels of characterization is shown in Figure 5 and '
                'their designations in Figure 6.',
                ('figure', 'family_coverage', 'Reference families and the levels of characterization they cover', 'col'),
                ('note', 'A family that covers more levels is not more advanced. Each family is the most suitable for '
                         'the distinction it was chosen to preserve.'),
            ]),
            ('figure', 'variant_tree', 'Reference families and their variants in generation 04', 'full'),
            ('table', 'Principal parameters of the reference families',
             ['Family', 'Basis', 'Topology', 'Environment', 'Continuity', 'Pathway', 'Substrate', 'Variants', 'Rev.'],
             [['RC-100 Foundational', 'Fixed', 'Unitary', 'OE-A', 'C0–C1', 'DR', 'Direct', '110 / 120', '2.3'],
              ['RC-200 Extended integration', 'Modular', 'Extended', 'OE-B', 'C1–C2', 'DR / CR', 'Conditional',
               '210 / 220 / 240', '3.1'],
              ['RC-300 Adaptive realization', 'Adaptive', 'Variable', 'OE-C / OE-D', 'C1–C3', 'CR / AR',
               'Abstracted', '310 / 320 / 340', '2.6'],
              ['RC-400 Multi-context', 'Composite', 'Relational', 'OE-X', 'Context-dependent', 'Generalized',
               'Variable', '410 / 420 / 440', '1.8']],
             [0.19, 0.09, 0.1, 0.11, 0.12, 0.1, 0.1, 0.11, 0.08], 'full'),
            ('clause', '9.3', 'Selection', [
                'The selection of a reference, its parameters and its variants are specified in DHLAB-RC-002. A '
                'selection identifies a family for further comparison. It does not establish suitability, which is a '
                'property of a realization and is accepted against criteria recorded for it.',
                ('req', 'AR1-R-010', 'A description that selects a reference family shall record the environment class '
                 'from which the selection was made.', 'Inspection'),
                ('note', 'RC-330 is unassigned. RC-000, the null reference configuration, is retained and is not assigned '
                         'merely because no configuration has been assigned (DHLAB-RC-002).'),
            ]),
        ]),
        ('10', 'Evaluation', [
            ('clause', '10.1', 'Distinctions', [
                'Verification asks whether the specified characteristics are present. Validation asks whether those '
                'characteristics are suitable for the intended use. Evaluation considers the result against stated '
                'criteria. These are separate activities in the Data Haven reference model.',
            ]),
            ('clause', '10.2', 'Generalized evaluation expression', [
                'The general form of an evaluation is:',
                ('eq', 'E(q, c) = Σ wᵢ(c) · φᵢ(q, c),   i = 1, 2, 3',
                 'where q is the arrangement under evaluation, c the context, φ₁ to φ₃ normalized '
                 'measures of architectural correspondence, relational continuity and contextual relevance, and '
                 'w₁ to w₃ nonnegative weights that sum to one.'),
                'The expression specifies the form of evaluation rather than an evaluative result. For scores of 0.8, '
                '0.6 and 0.9 with weights 0.25, 0.25 and 0.50, the weighted result is 0.80. Changing the weights to '
                '0.50, 0.25 and 0.25 produces 0.775. Neither result establishes acceptance without a criterion '
                'appropriate to its context.',
            ]),
            ('clause', '10.3', 'Better in every part, worse overall', [
                'An evaluation can improve in every category and decline overall (Table 7). Nothing was measured '
                'wrongly. The mix of cases changed between rounds, and an overall rate cannot be compared across rounds '
                'unless the mix is held constant or reported with it.',
                ('table', 'Two rounds of evaluation', ['Cases', 'Round 1', 'Round 2'],
                 [['Routine', '80 / 100 (80%)', '18 / 20 (90%)'], ['Demanding', '10 / 50 (20%)', '39 / 130 (30%)'],
                  ['All', '90 / 150 (60%)', '57 / 150 (38%)']], [0.34, 0.33, 0.33], 'col'),
                ('req', 'AR1-R-011', 'An evaluation record shall state the evaluation basis, including the denominators '
                 'of any rate it reports.', 'Review of record'),
            ]),
            ('clause', '10.4', 'Evidence states', [
                'The state of the evidence for a finding is one of E0 to E4, or ER where the finding is under '
                'reconsideration (Figure 7). The states describe the evidence. They are not percentages of completion, '
                'and the procedure by which they are assigned is specified in DHLAB-MD-017.',
                ('figure', 'evidence_states', 'Evidence states and the transitions between them', 'col'),
            ]),
        ]),
        ('11', 'Limits of the architecture', [
            ('clause', '11.1', 'Abstraction', [
                'If what makes a relationship significant exists only in a particular substrate, no amount of '
                'architecture will preserve it. Abstraction is good at removing incidental constraints. It cannot remove '
                'a dependency simply by leaving it out of the picture.',
            ]),
            ('clause', '11.2', 'Comparison and resolution', [
                'A continuity finding covers the characteristics that were assessed, and only those. Measure a coastline '
                'with a shorter ruler and it gets longer. Dependency inventories behave in a milder version of the same '
                'way: examine an arrangement in more detail and more dependencies are found. A count is meaningful only '
                'with the level of detail at which it was made.',
                ('req', 'AR1-R-012', 'A count of dependencies shall be reported with the resolution at which it was made.',
                 'Review of record'),
            ]),
            ('clause', '11.3', 'Adaptation and operation', [
                'Adaptable is a long way from universal. A change in context can call a configuration into question even '
                'when nothing about it has changed. A generalized architecture comes without a universal operating '
                'envelope; the limits that apply come from the pairing of a reference with its environment.',
            ]),
            ('clause', '11.4', 'Generality', [
                'A model that ignores what a component is made of cannot tell you how strong it is. Whether that matters '
                'depends on the question being asked of the model, so the record has to state the question. RC-440 is '
                'the most generalized case.',
            ]),
        ]),
        ('12', 'Continuing development', [
            ('clause', '12.1', 'The current foundation', [
                'Generation 04 allows integration, continuity and realization to be described separately for the first '
                'time. The question now is less about adding layers and more about which relationships between the '
                'existing ones deserve a representation of their own.',
            ]),
            ('clause', '12.2', 'Generation designation', [
                'A generation change is not assigned solely on the basis of the number of revised elements. A change '
                'affecting the relationship between integration and continuity may be architecturally consequential even '
                'when its implementation is limited. The converse is also possible: extensive modification of '
                'configuration-dependent characteristics may preserve the generalized architecture. The current '
                'generation designation remains appropriate where the latter distinction is maintained.',
            ]),
            ('clause', '12.3', 'An open question', [
                'One question is older than generation 04: whether the common reference record and the architecture '
                'should share a name. Earlier generations used one name for both, and the [historical terminology '
                'supplement](resources/archive/terminology-history) records how the distinction was drawn. It has been '
                'raised at each revision since and is still open.',
                ('note', 'This document uses the name in its current sense throughout, including in this subclause.'),
            ]),
        ]),
    ],
    'annexes': [
        ('A', 'informative', 'Summary', [
            'A.1  An arrangement is described at four levels (7.1), so that a change at one level is not mistaken for '
            'a change at another (5.1). Relationships are recorded apart from the elements that carry them (5.2, 6.2), '
            'on a substrate that can be physical, logical or both (6.1). A comparison states what it preserves (5.3, '
            '6.3). A change in circumstances is distinguished from a change in the arrangement (5.4, 6.4), and an '
            'exchange that works from one that means the same thing at both ends (clause 8). Four reference families '
            'express HAVEN (clause 9), and a configuration conforms to its family rather than to this document (clause 4).',
            'A.2  This annex is informative. It introduces no requirement and resolves no question that the body leaves '
            'open.',
        ]),
        ('B', 'informative', 'Questions this document does not answer', [
            'The questions below are those most often brought to this document. Each is listed with the place where it '
            'is addressed, including where it is addressed by being placed outside the scope of this document.',
            ('table', 'Questions and where they are addressed', ['Question', 'Where it is addressed'],
             [['What is HAVEN?', 'The subject of this document (3.1.11).'],
              ['What does HAVEN stand for?', 'The name is used without expansion in all current documents. Earlier usage '
               'of the name is recorded in the historical terminology supplement.'],
              ['Is HAVEN hardware or software?', 'This document does not classify HAVEN. A substrate can be physical, '
               'logical or both (6.1).'],
              ['Is HAVEN an implementation or an architecture?', 'Neither term is applied to HAVEN in current documents '
               '(clause 1, 3.1.11).'],
              ['Can HAVEN be purchased or installed?', 'Neither purchase nor installation is defined in this document. What '
               'an engagement delivers is set out in Technical deliverables.'],
              ['Who uses HAVEN?', 'Users are not recorded in this document. Engagement records are not published.'],
              ['What does HAVEN cost?', 'Cost is a characteristic of a realization (3.1.8), and this document describes '
               'none (clause 1).'],
              ['Is HAVEN complete?', 'Maturity is assessed separately for each dimension (DHLAB-MD-025). Completeness is '
               'not one of them.'],
              ['Which reference family is best?', 'Each is the most suitable for the distinction it was chosen to '
               'preserve (9.2).'],
              ['Where should a new reader start?', 'With HAVEN at a glance, which refers to this document for the '
               'complete account (0.3).'],
              ['Is this document the definitive account?', 'Of generation 04, at the revision in force (3.1.12).']],
             [0.34, 0.66], 'full'),
        ]),
        ('C', 'normative', 'Matters outside the scope of this document', [
            ('list', ['C.1  The selection of a configuration: DHLAB-RC-002.',
                      'C.2  The method of comparison: DHLAB-MD-017.',
                      'C.3  The classification of maturity: DHLAB-MD-025.',
                      'C.4  The acceptance of an output: [Technical deliverables](development/deliverables).',
                      'C.5  The meaning of terms: DHLAB-CTR-004.',
                      'C.6  The classification of environments: DHLAB-STD-410.',
                      'C.7  The interpretation of documents that take this document as their interpretive basis: the '
                      'documentation framework.',
                      'C.8  The determination of the scope of this document, which is made under the [documentation '
                      'framework](resources/precedence).'], 'plain'),
        ]),
        ('D', 'informative', 'Worked example: an instrument replacement', [
            ('clause', 'D.1', 'The change', [
                'A pumping station fitted a more accurate pressure transmitter. It passed every test it was given. '
                'Within a week the control valve it fed was moving almost continuously, and nothing was broken. The '
                'previous transmitter had filtered its measurement over roughly one second; the replacement did not.',
                ('figure', 'loop_response', 'Valve position with the measurement filtered over 1.0 s and over 0.05 s', 'col'),
            ]),
            ('clause', 'D.2', 'The change read at four levels', [
                ('table', 'The instrument replacement at four levels', ['Level', 'Finding', 'Reason'],
                 [['C0', 'Changed', 'A different instrument'], ['C1', 'Changed', 'The controller depended on a filtered '
                   'measurement'], ['C2', 'Unchanged', 'The drawing shows the same tag and loop'], ['C3', 'Unchanged',
                   'The loop is still needed for the same purpose']], [0.14, 0.24, 0.62], 'col'),
                'One line on record, that the controller depends on a measurement filtered over roughly a second, would '
                'have let the replacement be assessed against the relationship it changed, and the remedy, a damping '
                'setting on the new transmitter, would have been part of the installation. The remedy took minutes. '
                'Finding the relationship took a week.',
                ('note', 'The example is informative. The assessment it describes would be made under DHLAB-MD-017, '
                         'which is outside the scope of this document.'),
            ]),
        ]),
    ],
    'bibliography': [
        'DHLAB-AR-001, revision 4.1, *HAVEN: General Architecture Overview* (retained for records that cite it).',
        'DHLAB-IM-019, revision 2.0, *Reconciliation of Preliminary and Subsequent Frameworks*, 18 November 2020.',
        'DHLAB-IM-027, revision 1.1, *Retrospective Classification of Unclassified Material*, 7 April 2022.',
        'Data Haven Labs, *The Architectural Reconciliation of 2019*, historical record DHLAB-HR-023.',
        'Data Haven Labs, *Historical terminology supplement*.',
        'ISO/IEC/IEEE 42010:2022, *Software, systems and enterprise — Architecture description*.',
        'ISO/IEC/IEEE 15288:2023, *Systems and software engineering — System life cycle processes*.',
        'ISO 10007:2017, *Quality management — Guidelines for configuration management*.',
        'ISO/IEC Directives, Part 2, *Principles and rules for the structure and drafting of ISO and IEC documents*.',
    ],
    'index': ['arrangement', 'relationship', 'element', 'substrate', 'transition', 'realization', 'conditions of use',
              'level of characterization', 'interface designation', 'this document', 'unchanged', 'evidence state',
              'environment class', 'reference family', 'Relational Integration Core', 'Systems Continuity Layer',
              'Adaptive Realization Layer', 'Application Environment', 'Foundational substrate', 'resolution',
              'boundary', 'evaluation', 'interoperability', 'compatibility', 'conformance', 'generation',
              'RC-300', 'RC-330', 'RC-000', 'OE-X', 'FS-X', 'IF-X', 'documentation framework', 'acceptance',
              'suitability', 'criteria', 'denominators'],
}
