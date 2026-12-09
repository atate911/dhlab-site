# -*- coding: utf-8 -*-
"""DHLAB-MD-017 Continuity Assessment Methodology, revision 2.1: words of the PDF publication.

Format and canon: internal/technical-briefs.md. Typeset by source/briefs.py.
"""

DOC = {
    'id': 'MD-017',
    'title': 'Continuity Assessment Methodology',
    'subtitle': 'Comparison of arrangements across a transition at levels C0 to C3',
    'kind': 'Method description',
    'rev': '2.1', 'date': '17 August 2026', 'status': 'Current',
    'supersedes': 'Revision 2.0 (11 September 2023)',
    'owner': 'Technical Standards & Continuity (TSC)',

    'abstract': (
        "This document describes how two states of an arrangement are compared across a transition at the four "
        "continuity levels of the generalized HAVEN architecture: structure (C0), relationships (C1), representation "
        "(C2) and significance in use (C3). It specifies how the basis of comparison is established, including the "
        "boundary, resolution and context of each comparison, and how a comparison is treated when the criteria "
        "themselves have changed. It defines the findings changed, unchanged and not established, assigns each "
        "finding an evidence state from E0 to E4 or ER, and specifies the content of an assessment record. The levels "
        "are not rankings, findings at different levels are not combined, and a finding of unchanged does not "
        "establish that nothing changed. Which level is material to a given transition is not determined by this "
        "document. It is determined by the purpose of the assessment, as stated in its record."
    ),

    'keywords': ['continuity assessment', 'continuity level', 'basis of comparison', 'transition', 'resolution',
                 'boundary', 'context', 'evidence state', 'finding', 'preserved relationship', 'reconsideration'],

    'revisions': [
        ['Rev.', 'Date', 'Description'],
        ['1.0', '2020-03-16', 'First issue. Four continuity levels adopted following the 2019 Architectural Reconciliation.'],
        ['1.1', '2021-05-24', 'Evidence states E0 to E4 and ER applied to individual findings.'],
        ['1.2', '2022-06-13', 'Boundary designation referred to DHLAB-STD-210.'],
        ['2.0', '2023-09-11', 'Revised for generation 04; significance in use assessed with reference to the Adaptive Realization Layer.'],
        ['2.1', '2026-08-17', 'Contextual assessment basis clarified.'],
    ],

    # ------------------------------------------------------------------ foreword
    'foreword': [
        "This document was prepared by Technical Standards & Continuity (TSC) and is maintained under configuration "
        "control by Configuration & Records Management (CRM). Its status, and that of each revision that preceded "
        "it, is recorded in the [revision register](resources/revisions).",

        "This revision 2.1 cancels and replaces revision 2.0 (11 September 2023), which has been technically revised. "
        "Assessments made under revision 2.0 are not cancelled by it; Annex D describes how they are read. The main "
        "changes are as follows:",

        ('list', [
            "contextual assessment basis clarified: the context is part of the basis of comparison at every continuity "
            "level, and not only at C3 (6.3);",
            "the statement of resolution and boundary, previously informative, has been made normative (Annex A);",
            "the value “indeterminate” has been replaced by “not established”, with no change of meaning other than "
            "the change of term (8.1);",
            "the transition from evidence state ER to E0 has been withdrawn (8.2);",
            "Annex C and Annex D have been added.",
        ], 'dash'),

        ('note', "Revision 2.1 is a minor revision in the notation of the revision register. The significance of a "
                 "revision is not inferred exclusively from its numerical designation, and no inference about the "
                 "relative significance of the changes is intended by the order in which they are listed."),

        "Attention is drawn to the possibility that elements of this document may be the subject of reconsideration "
        "in the sense of Clause 8. TSC shall not be held responsible for identifying any or all such reconsiderations "
        "before they are recorded.",
    ],

    # ------------------------------------------------------------------ introduction
    'introduction': [
        ('clause', '0.1', 'General', [
            "An assessment of continuity compares two states of an arrangement with respect to selected "
            "characteristics. Whether anything of significance survived the transition between them is not a property "
            "of the transition alone. It depends on which characteristics are compared, at what level of detail, "
            "within what boundary, in what context and for what purpose. A change in physical arrangement can be "
            "irrelevant to a relational comparison and decisive in a structural one, and two competent assessments of "
            "one transition can reach different findings without either being in error, provided that each states "
            "what it compared.",

            "DHLAB-AR-001 assigns this question to the Systems Continuity Layer (SCL), which lies between the "
            "Relational Integration Core (RIC) and the Adaptive Realization Layer (ARL). This document describes how "
            "the comparison assigned to the SCL is made and recorded. It does not describe the SCL, which is described "
            "in DHLAB-AR-001.",

            ('figure', 'layer_model',
             'Position of the Systems Continuity Layer in the five-layer model of generation 04 (after DHLAB-AR-001)',
             'col'),
        ]),

        ('clause', '0.2', 'Relationship to other documents', [
            "The [relational equivalence standard](resources/standards/310), DHLAB-STD-310, defines the basis on which "
            "two representations are compared. This document describes how that basis is applied at the continuity "
            "levels and how uncertainty about a comparison is recorded. DHLAB-STD-310 states, in its Clause 2, that "
            "continuity assessment is addressed in this document. Neither document is incomplete on that account; "
            "each addresses the characteristic for which it was written, and a reader who requires both consults both.",

            "The other documents on which this one relies, and their references to one another, are shown in the "
            "figure below. Precedence among them is determined by the [documentation framework](resources/precedence), "
            "DHLAB-STD-900, except where an applicable reference establishes a different precedence.",

            ('figure', 'doc_relationships',
             'The documentation set and the references among its documents, with this document and its normative '
             'references', 'full'),

            ('note', "Maturity is not continuity. The realization maturity classification of DHLAB-MD-025 is neither "
                     "derived from nor an input to a continuity finding."),
        ]),

        ('clause', '0.3', 'Why levels are not rankings', [
            "The continuity levels are designated C0 to C3 because four designations were required and they had to be "
            "distinguishable. The numerals are identifiers. They express no order of importance, rigor or "
            "completeness, and a C3 assessment is not a more thorough C0 assessment. A transition can satisfy one "
            "level and fail another, in any combination (5.1).",

            "For the same reason the continuity ranges of the reference families in DHLAB-RC-002, for example C0–C1 "
            "for RC-100 and C1–C3 for RC-300, identify the levels at which a family is characterized. They place no "
            "family above another, and a family is not selected by the number of levels in its range.",

            ('note', "Reading continuity levels as grades is a particular case of reading designations as quantities. "
                     "Clause 8 addresses the corresponding case for evidence states."),
        ]),
    ],

    # ------------------------------------------------------------------ clauses
    'clauses': [
        ('1', 'Scope', [
            "This document specifies a method for comparing two states of an arrangement across a transition at one "
            "or more of the continuity levels C0 to C3, for stating the basis of each comparison, and for recording "
            "each finding with its evidence state. It applies to assessments made in connection with reference "
            "configurations of generation 04, including transitions in which only the context has changed, and to "
            "the reading of assessments made under revision 2.0.",

            "This document does not specify which continuity level is material to a given transition, whether a "
            "finding of changed is acceptable, the criteria by which a reconciled finding becomes established, or how "
            "findings are weighted in an evaluation.",

            ('note', "The exclusions are the questions most frequently brought to this document. Annex C identifies the "
                     "document to which each is referred."),
        ]),

        ('2', 'Normative references', [
            "The following documents are referred to in the text in such a way that some or all of their content "
            "constitutes requirements of this document. For dated references, only the revision cited applies. For "
            "undated references, the latest revision applies, as identified in the revision register on the date of "
            "the assessment.",

            ('list', [
                "DHLAB-AR-001, revision 4.2 (04 November 2026), *HAVEN: General Architecture Overview*",
                "DHLAB-CTR-004, revision 4.2 (17 August 2026), *Controlled terminology register*",
                "DHLAB-STD-310, revision 2.1 (2026), *Relational equivalence*",
                "DHLAB-STD-210, revision 2.1 (2026), *Architectural boundary designation*",
                "DHLAB-STD-410, *Operational context classification*",
                "DHLAB-RC-002, *Generalized Reference Configuration*",
            ], 'dash'),

            ('note', "DHLAB-RC-002 is cited undated because its reference families are revised more frequently than "
                     "this document. Where an assessment record does not identify the revision applied, the reference "
                     "is read as dated to the revision current on the date of the assessment, which makes it a dated "
                     "reference in every respect except its form."),
        ]),

        ('3', 'Terms, definitions and abbreviated terms', [
            "For the purposes of this document, the terms and definitions given in DHLAB-CTR-004 and the following "
            "apply. Where a term is defined both here and in DHLAB-CTR-004, the definition given here applies within "
            "this document and the entry in DHLAB-CTR-004 applies everywhere else.",

            ('clause', '3.1', 'Terms and definitions', [
                ('term', '3.1.1', 'transition',
                 'change between states characterized with reference to significant differences',
                 ["The two states of a transition can differ only in their context."],
                 'DHLAB-CTR-004'),
                ('term', '3.1.2', 'comparison',
                 'determination of whether a characteristic of one state corresponds to the same characteristic of '
                 'another, made at a stated continuity level, boundary and resolution',
                 [], None),
                ('term', '3.1.3', 'basis of comparison',
                 'continuity level, boundary, resolution, context, characteristic set and characterization function '
                 'under which a comparison is made',
                 ["The basis of comparison is a particular case of the evaluation basis of DHLAB-CTR-004. The converse "
                  "is not established by this document."],
                 None),
                ('term', '3.1.4', 'continuity',
                 'preservation of significant characteristics across states that may differ in representation',
                 ["Whether a characteristic is significant is determined by the basis of comparison and not by the "
                  "characteristic."],
                 'DHLAB-CTR-004'),
                ('term', '3.1.5', 'continuity level',
                 'one of four separately assessable classes of characteristic, designated C0 (structure), C1 '
                 '(relationships), C2 (representation) and C3 (significance in use)',
                 ["The designations are identifiers and not ordinal values. The levels are also called continuity "
                  "classes; “level” is preferred, notwithstanding its connotation, because DHLAB-AR-001 uses it."],
                 'DHLAB-AR-001, modified'),
                ('term', '3.1.6', 'characteristic',
                 'property of an arrangement, of its relationships, of its representation or of its significance in '
                 'use that can be described for both states of a transition',
                 [], None),
                ('term', '3.1.7', 'material characteristic',
                 'characteristic whose correspondence or difference is relevant to the purpose of the assessment',
                 ["Materiality is determined by the purpose of the assessment, which the assessment states and this "
                  "document does not supply."],
                 None),
                ('term', '3.1.8', 'characterization function',
                 'function Φc that maps a state to the ordered set of characteristics selected for comparison in a '
                 'fixed context c',
                 [], 'DHLAB-STD-310, Clause 3, modified'),
                ('term', '3.1.9', 'mapping; element correspondence',
                 'recorded assignment m of elements of the earlier state to elements of the later state',
                 ["A record of unchanged element identifiers is not a mapping. It can be evidence for one."],
                 None),
                ('term', '3.1.10', 'preserved relationship',
                 'relationship of the earlier state whose image under the mapping is a relationship of the later state '
                 'having the same selected characteristics',
                 ["The condition is stated in 6.4."],
                 None),
                ('term', '3.1.11', 'changed',
                 'characterization indicating that a difference in a material characteristic was identified at the '
                 'level, boundary and resolution assessed',
                 ["A finding of changed is not a finding of defect."],
                 None),
                ('term', '3.1.12', 'unchanged',
                 'characterization indicating that no change was identified at the level assessed',
                 ["It does not establish that nothing changed.",
                  "It is recorded with the level at which it was made and, under this document, with the boundary and "
                  "resolution."],
                 'DHLAB-CTR-004'),
                ('term', '3.1.13', 'not established',
                 'characterization indicating that a comparison could not be completed under its stated basis',
                 ["Not established is neither changed nor unchanged, and is not an intermediate value between them."],
                 None),
                ('term', '3.1.14', 'resolution of comparison; resolution',
                 'finest distinction between elements, relationships, descriptions or conditions that a comparison is '
                 'able to record',
                 ["The term is distinct from resolution in DHLAB-CTR-004, the disposition of an issue against the "
                  "criteria agreed for that issue. The homonym is noted for a future revision of that register."],
                 None),
                ('term', '3.1.15', 'boundary',
                 'distinction between internal and external considerations at a specified level of representation',
                 ["Boundaries are designated B0 (generalized), B1 (structural) or B2 (relational) under DHLAB-STD-210."],
                 'DHLAB-CTR-004'),
                ('term', '3.1.16', 'finding',
                 'recorded result of a comparison at one continuity level, stated as changed, unchanged or not '
                 'established, together with its basis of comparison',
                 ["“Not assessed” is not a finding. It is a statement about the assessment."],
                 None),
                ('term', '3.1.17', 'evidence state',
                 'recorded state of the evidence supporting a characterization or finding, designated E0 to E4 or ER',
                 ["An evidence state is not a percentage of completion (8.3)."],
                 None),
                ('term', '3.1.18', 'reconsideration',
                 'reopening of a recorded characterization or finding under its own basis of comparison, during which '
                 'it holds evidence state ER',
                 ["Reconsideration is not reassessment. A reconsidered finding keeps its basis."],
                 None),
                ('term', '3.1.19', 'reassessment',
                 'assessment of a transition already assessed, under a basis of comparison that differs from the earlier '
                 'basis in at least one element',
                 ["Both assessments are retained, and each remains valid under its own basis."],
                 None),
            ]),

            ('clause', '3.2', 'Abbreviated terms', [
                ('abbr', [
                    ('ARL', 'Adaptive Realization Layer'),
                    ('B0, B1, B2', 'generalized, structural and relational boundary'),
                    ('C0 to C3', 'continuity levels'),
                    ('CH-1 to CH-4, CH-X', 'change classes'),
                    ('CRM', 'Configuration & Records Management'),
                    ('E0 to E4, ER', 'evidence states'),
                    ('HAVEN', 'the generalized architecture described in DHLAB-AR-001'),
                    ('OE', 'operational environment class'),
                    ('RIC', 'Relational Integration Core'),
                    ('SCL', 'Systems Continuity Layer'),
                    ('TSC', 'Technical Standards & Continuity'),
                ]),
                ('note', "HAVEN is a name and not an abbreviation. It is listed because a reader is likely to look for "
                         "it here. Its entry follows DHLAB-CTR-004, which refers to DHLAB-AR-001."),
            ]),
        ]),

        ('4', 'Principles', [
            ('clause', '4.1', 'Comparison at a stated basis', [
                "Every comparison is made at a stated continuity level, within a stated boundary and at a stated "
                "resolution. A comparison for which any of the three is not stated is not a comparison for the purposes "
                "of this document, and its result is not a finding, whatever the result is. The requirement presupposes "
                "only that each can be identified, so that a second assessor can make the same comparison.",

                ('note', "Examined in more detail, an arrangement ordinarily discloses more dependencies. A longer "
                         "dependency inventory made at a finer resolution is not evidence of a change in the arrangement."),
            ]),

            ('clause', '4.2', '“Unchanged” does not establish that nothing changed', [
                "A finding of unchanged records that no change was identified at the level, boundary and resolution "
                "assessed. It does not establish that nothing changed, at that level or any other, or that the "
                "characteristics compared were the material ones. A transition found unchanged at all four levels has "
                "been found unchanged at all four levels, under the bases stated, and nothing further has been found.",
            ]),

            ('clause', '4.3', 'The transition and its assessment', [
                "The characteristics of a transition are distinct from the characteristics used to assess it. A record "
                "of unchanged component identifiers is not evidence that the corresponding relationships remained "
                "intact, and a change in identifiers need not imply a change in those relationships. A change in the "
                "characteristics used to assess a transition is not a change in the transition.",
            ]),

            ('clause', '4.4', 'Failure without change', [
                "A system can fail a continuity assessment without having changed. Where the context changes and the "
                "arrangement does not, C3 can be found changed while C0, C1 and C2 are found unchanged. This is not a "
                "failure of the assessment. It is the circumstance for which the Adaptive Realization Layer was "
                "introduced, and its consequences are determined there.",

                ('example', "A signal that arrives 30 ms after the event it reports meets a deadline of 40 ms. If the "
                            "deadline becomes 20 ms, the signal has not changed and no longer meets it."),
            ]),

            ('box', 'Reading a finding', [
                "A finding states that, at one level, within one boundary, at one resolution and in one context, the "
                "characteristics compared were found changed, unchanged or not established. It does not state that "
                "those characteristics were the ones that mattered, that another level or a finer resolution would "
                "have given the same result, or that the transition was acceptable.",
            ]),
        ]),

        ('5', 'The four continuity levels', [
            ('clause', '5.1', 'General', [
                "Each continuity level is defined in DHLAB-AR-001 and is summarized in 5.2 to 5.5 for the purposes of "
                "comparison only. Each level can hold independently of each other level, as the figure shows, and the "
                "table gives ordinary transitions in which they do. Any combination of findings can occur, and none is "
                "presumed.",

                ('figure', 'continuity_matrix',
                 'Independence of the continuity levels: a finding at any level can accompany either finding at any '
                 'other level', 'col'),

                ('table', 'Independent outcomes of ordinary transitions at the four continuity levels',
                 ['Transition', 'C0', 'C1', 'C2', 'C3'],
                 [
                     ['Renumber every location in a plant', 'Unchanged', 'Unchanged', 'Changed', 'Unchanged'],
                     ['Fit a faster pressure transmitter (Annex B)', 'Changed', 'Changed', 'Unchanged', 'Unchanged'],
                     ['Use a demand forecast in a new region', 'Unchanged', 'Unchanged', 'Unchanged', 'Changed'],
                     ['Replace B by B′ in A–B–C to remove a shared dependency', 'Changed', 'Unchanged for A–B, B–C',
                      'Not established', 'Not established'],
                     ['Re-route a cable on an unchanged schematic', 'Changed', 'Unchanged (logical connection)', 'Unchanged',
                      'Unchanged'],
                 ],
                 [0.36, 0.14, 0.18, 0.16, 0.16], 'full'),

                ('note', "The rows are illustrative. Each finding holds only under a basis of comparison the table does "
                         "not reproduce. In the fourth row the finding of changed at C0 is the intended result of the "
                         "replacement. In the fifth, two cable layouts can share a schematic and differ in electromagnetic "
                         "coupling; a comparison at a resolution that distinguishes coupling is made under a different "
                         "basis, and its finding need not be the same."),
            ]),

            ('clause', '5.2', 'C0 Structure', [
                "C0 concerns what the arrangement is built from: its elements, their constitution and the substrate "
                "through which its relationships are expressed (FS-1 native, FS-2 mediated, FS-3 composite or FS-X "
                "generalized). Element identity at C0 is the identity of the element and not of its identifier; "
                "renumbering leaves C0 unchanged and is assessed at C2.",
            ]),

            ('clause', '5.3', 'C1 Relationships', [
                "C1 concerns how the parts of the arrangement depend on one another. The relationships compared are "
                "those on the record maintained at the Relational Integration Core, with any characterized for the "
                "assessment. A connection is not a relationship. It records that two elements can interact, and not "
                "what either expects of the other, so two interfaces can be found unchanged as connections while the "
                "relationship that carried the function has changed.",

                ('example', "Representation A has the relations AB and BC; A′ has AB, BC and AC. If the characterization "
                            "function records connectivity, C1 is unchanged. If it records adjacency, C1 is changed. The "
                            "determinations are not contradictory (DHLAB-STD-310, Clause 5)."),
            ]),

            ('clause', '5.4', 'C2 Representation', [
                "C2 concerns how the arrangement is described: drawings, schedules, models, identifiers and records. A "
                "comparison at C2 compares descriptions with each other and not with the arrangement, and does not "
                "establish that either description is adequate.",

                ('note', "A description that omits a relationship can be found unchanged at C2 across a transition that "
                         "changes that relationship. The finding is correct. In the case described, it is the "
                         "difficulty."),
            ]),

            ('clause', '5.5', 'C3 Significance in use', [
                "C3 concerns what the arrangement is needed for: the requirements it serves and its conditions of use. "
                "It is assessed with reference to the Adaptive Realization Layer, and it is the only level at which a "
                "transition can be found changed where neither the arrangement nor its description has changed. A "
                "finding at C3 cannot be inferred from findings at C0, C1 and C2.",

                ('example', "A flow meter accurate to within one percent is adequate for monthly accounting and can be "
                            "inadequate for the dosing loop it is later asked to feed. Nothing about the meter has "
                            "changed, and C3 is changed."),
            ]),
        ]),

        ('6', 'Establishing the basis of comparison', [
            ('clause', '6.1', 'General', [
                "DHLAB-STD-310 defines a comparison by its context, characteristic set and representation conventions. "
                "For application at the continuity levels this document adds the level, the boundary and the "
                "resolution. The resulting basis of comparison is established before any characteristic is compared "
                "and is the same for both states. A finding is valid under its basis and under no other.",

                ('table', 'Elements of the basis of comparison',
                 ['Element', 'Content', 'Governing reference'],
                 [
                     ['Level', 'One of C0, C1, C2 or C3', 'DHLAB-AR-001'],
                     ['Boundary', 'B0, B1 or B2; included elements; relationships crossing it', 'DHLAB-STD-210'],
                     ['Resolution', 'Finest distinction recorded, stated in the form of Annex A', 'Annex A'],
                     ['Context', 'Conditions of interpretation and use; environment class, if assigned', 'DHLAB-STD-410'],
                     ['Characteristic set', 'Characteristics selected, with the material ones identified', '3.1.6, 3.1.7'],
                     ['Characterization function', 'Φc, mapping each state to the selected characteristics',
                      'DHLAB-STD-310'],
                 ],
                 [0.24, 0.50, 0.26], 'full'),

                ('eq', 'β = (L, B, ρ, c, K, Φc)',
                 'where L is the continuity level, B the boundary, ρ the resolution of comparison, c the context, K the '
                 'characteristic set and Φc the characterization function for context c.'),
            ]),

            ('clause', '6.2', 'Level, boundary and resolution', [
                "The level of each comparison is selected by the purpose of the assessment, which the record states. "
                "Where the purpose requires more than one level, each level has its own basis, and the bases share a "
                "context unless the record states why they do not. The boundary is designated under DHLAB-STD-210 before characterization begins, and where the "
                "structural boundary (B1) and the relational boundary (B2) do not coincide, separate records are kept. "
                "A boundary need not coincide with an enclosure or a drawing: a shared dependency can lie outside the "
                "drawing and still belong inside the assessment. The resolution is stated in terms of what the "
                "comparison can distinguish, and not of the effort spent or the records consulted.",

                ('note', "A purpose stated as “to establish continuity” selects no level, and is not a purpose for the "
                         "purposes of this subclause."),
            ]),

            ('clause', '6.3', 'Context', [
                "The context is part of the basis of comparison at every continuity level. This is the principal change "
                "made by revision 2.1; revision 2.0 required the context only at C3, where it is most evidently "
                "relevant. It is required at every level because the characterization function of DHLAB-STD-310 is "
                "defined only for a fixed context, and a comparison without a stated context has not established which "
                "function it applied. An environment class assigned under DHLAB-STD-410 is recorded as part of the "
                "context, and the absence of one is recorded.",

                ('note', "Stating the context of a comparison at C0 does not make the comparison contextual. It records "
                         "conditions that applied whether or not they were stated."),
            ]),

            ('clause', '6.4', 'Mapping and preserved relationships', [
                "A comparison at C1 requires a mapping m from the elements of the earlier state to those of the later "
                "state, and a selected subset S of the relationships of the earlier state. The mapping preserves S when "
                "the image of every relationship in S is a relationship of the later state with the same selected "
                "characteristics:",

                ('eq', 'm preserves S ⊆ R  ⇔  ∀ (u, v) ∈ S :  (m(u), m(v)) ∈ R′  ∧  φc(u, v) = φc(m(u), m(v))',
                 'where R ⊆ V × V and R′ ⊆ V′ × V′ are the recorded relationships of states A and A′, m : V → V′ is the '
                 'mapping, and φc is the characterization function Φc of DHLAB-STD-310 restricted to one relationship.'),

                ('note', "The condition is one-directional. Relationships of R′ that are not the image of a relationship "
                         "in S are not examined, so a dependency added by the transition is not detected by a finding "
                         "that S is preserved (7.4)."),
                ('note', "The condition requires the same selected characteristics, not the same identifiers. Identifiers "
                         "belong to the representation and are compared, if at all, at C2."),
            ]),

            ('clause', '6.5', 'When the criteria change', [
                "A less obvious case arises when the criteria used to compare two states have themselves changed. This "
                "was the central distinction addressed by the [2019 Architectural Reconciliation](resources/archive/reconciliation). "
                "One position held that continuity belongs to the relationships themselves, so that a change in the "
                "observer’s requirements cannot alter a statement about the arrangement. The other held that which "
                "relationships matter depends on the purpose of the comparison. The reconciliation selected neither, "
                "and introduced four levels at which statements of both kinds can coexist.",

                "This document treats a change of criteria as a change of the basis of comparison and not of the "
                "transition. A later assessment under a different basis is a reassessment, and its finding is recorded "
                "beside the earlier finding and not in place of it:",

                ('eq', 'F(A, A′; β₂) = unchanged  ⇏  F(A, A′; β₁) = unchanged,   for β₁ ≠ β₂',
                 'where F(A, A′; β) is the finding for states A and A′ under basis β, and ⇏ denotes that the implication '
                 'does not hold in general.'),

                "A successful assessment against new criteria therefore does not establish that the earlier assessment "
                "would have produced the same result. Nor does the equivalence of two representations establish the "
                "equivalence of the criteria used to establish it (DHLAB-STD-310, Clause 6).",

                ('note', "Where the criteria change during an assessment, the assessment returns to step 5 of 7.2, and "
                         "findings under the earlier criteria are retained and identified (MD17-R-005)."),
            ]),
        ]),

        ('7', 'Assessment procedure', [
            ('clause', '7.1', 'General', [
                "An assessment proceeds through the steps of 7.2, ordinarily in order. It can return from a later step "
                "to an earlier one in the circumstances of 7.3, and a return is part of the procedure and not a "
                "departure from it.",

                ('figure', 'assessment_flow',
                 'Decision flow for a continuity assessment, with the permitted returns to earlier steps', 'full'),
            ]),

            ('clause', '7.2', 'Steps', [
                ('list', [
                    "Identify the transition: states A and A′, their records and configuration references, and the "
                    "change classification (CH-1 to CH-4 or CH-X).",
                    "State the purpose of the assessment and the levels it requires. Record each other level as not "
                    "assessed.",
                    "Designate the boundary for each level (6.2).",
                    "State the resolution for each level in the form of Annex A.",
                    "State the context and establish the characteristic set and characterization function (6.3).",
                    "Characterize both states under each basis. A characteristic so recorded holds E1.",
                    "Establish the mapping m and, at C1, the selected subset S (6.4).",
                    "Compare the states at each level and record each finding. A recorded finding holds E2.",
                    "Reconcile each finding with the configuration record and with earlier assessments of the same "
                    "transition. A reconciled finding holds E3.",
                    "Complete the assessment record (Clause 11).",
                ], 'num'),

                ('note', "Establishment (E4) is not a step of this procedure. A finding is established under the criteria "
                         "of the governing reference identified by the documentation framework, which can be, but need "
                         "not be, this document."),
            ]),

            ('clause', '7.3', 'Returns to an earlier step', [
                "The procedure returns to an earlier step in the circumstances listed below. Each return is recorded "
                "with the step resumed and the reason (MD17-R-013), and earlier characterizations and findings are "
                "retained with their bases.",

                ('table', 'Returns to an earlier step',
                 ['Circumstance', 'Return to', 'Earlier records'],
                 [
                     ['Characteristic cannot be characterized at the stated resolution', 'Step 4', 'Retained at E1'],
                     ['A material relationship is found to cross the boundary', 'Step 3', 'Retained and identified'],
                     ['The criteria of comparison change', 'Step 5', 'Retained and identified'],
                     ['Mapping cannot be established for an element of S', 'Step 7', 'Recorded as not preserved'],
                     ['The purpose of the assessment changes', 'Step 2', 'Assessment closed; reassessment opened'],
                 ],
                 [0.50, 0.16, 0.34], 'full'),

                ('note', "This document does not limit the number of returns. A return to step 2 ends the assessment, "
                         "because a basis established for one purpose is not thereby established for another. The "
                         "closure of an assessment does not establish resolution, in the sense of DHLAB-CTR-004, of the "
                         "matter it addressed."),
            ]),

            ('clause', '7.4', 'Relationships added by the transition', [
                "A finding that the selected relationships of the earlier state are preserved does not address "
                "relationships present only in the later state. Where the boundary permits, the assessment should also "
                "select relationships of the later state and record as added any that is not the image of a "
                "relationship of the earlier state (MD17-R-011).",

                ('example', "Replacing B by B′ in A–B–C can preserve both adjacent relationships while adding a dependency "
                            "elsewhere. The [configuration transition reference](development/transition-reference) "
                            "treats the case."),
            ]),
        ]),

        ('8', 'Evidence states and findings', [
            ('clause', '8.1', 'Findings', [
                "A finding is recorded at one level under one basis, and takes one of three values. No other value is "
                "recorded: a finding is not partly changed or substantially unchanged. Where one material "
                "characteristic differs and another does not, the characteristic set is divided and two findings are "
                "recorded.",

                ('table', 'Values of a finding',
                 ['Value', 'Meaning', 'Does not mean'],
                 [
                     ['Changed', 'A difference in a material characteristic was identified', 'That the transition was '
                      'defective'],
                     ['Unchanged', 'No change was identified at the level, boundary and resolution assessed',
                      'That nothing changed'],
                     ['Not established', 'The comparison could not be completed under its basis',
                      'That the characteristic is probably unchanged'],
                 ],
                 [0.20, 0.46, 0.34], 'full'),
            ]),

            ('clause', '8.2', 'Evidence states', [
                "Each characterization and each finding holds one evidence state at a time. A state is changed only "
                "along a permitted transition, and each change is recorded with its date and reason.",

                ('figure', 'evidence_states',
                 'Evidence states E0 to E4 and ER, with the transitions permitted between them', 'col'),

                ('table', 'Evidence states and permitted transitions',
                 ['State', 'Meaning', 'Next states'],
                 [
                     ['E0 Uncharacterized', 'No characterization recorded under the stated basis', 'E1'],
                     ['E1 Characterized', 'Recorded for both states; not compared', 'E2, ER'],
                     ['E2 Assessed', 'Compared; finding recorded', 'E3, ER'],
                     ['E3 Reconciled', 'Reconciled with the configuration record and related findings', 'E4, ER'],
                     ['E4 Established', 'Established under the governing reference', 'ER'],
                     ['ER Under reconsideration', 'Reopened under its own basis', 'E1 to E4'],
                 ],
                 [0.30, 0.50, 0.20], 'col'),

                ('note', "No transition leads to E0. A withdrawn characterization is retained at E1 with a withdrawal "
                         "annotation. The transition from ER to E4 is permitted only where the reconsideration confirms "
                         "the finding without change to its basis."),
            ]),

            ('clause', '8.3', 'States are not percentages', [
                "Evidence states are states. They are not percentages of completion, they are not equally spaced, and "
                "they do not measure effort. A finding at E2 is not half established, and a finding at ER has not lost "
                "the progress represented by its previous state, because no progress was represented. Reading the "
                "states as percentages prompted the 2017 review.",
            ]),

            ('clause', '8.4', 'Reconsideration and aggregation', [
                "A finding is placed under reconsideration when evidence arises that bears on it under its own basis. "
                "Evidence that bears on it only under another basis is an occasion for reassessment, and the finding "
                "keeps its state. No evidence state is assigned to an assessment or a transition as a whole. Aggregate "
                "evidence state: not independently determined.",
            ]),
        ]),

        ('9', 'Interpretation of results', [
            ('clause', '9.1', 'Extent of a finding', [
                "A continuity finding covers the characteristics compared, under the basis under which they were "
                "compared, and nothing else. Where the intended use changes, an earlier assessment can cease to be "
                "sufficient without ceasing to be correct.",
            ]),

            ('clause', '9.2', 'Findings at different levels', [
                "A finding at one level does not establish a finding at another. A finding of unchanged at C1 does not "
                "establish that C3 is unchanged, because relationships that survived intact can have ceased to matter. "
                "A finding of unchanged at C2 does not establish that C1 is unchanged, which is the case of Annex B.",
            ]),

            ('clause', '9.3', 'Findings under different criteria', [
                "A finding made under a later criterion does not establish what an assessment under an earlier "
                "criterion would have found (6.5). Where an earlier record does not state its basis completely, the "
                "two findings are reported side by side, each with its basis as recorded.",
            ]),

            ('clause', '9.4', 'Evaluation and acceptance', [
                "A finding is not a score. A measure of relational continuity can appear among the constituent "
                "measures φᵢ of the evaluation expression E(q, c) = Σ wᵢ(c) φᵢ(q, c) of DHLAB-AR-001, whose weights are "
                "nonnegative and sum to one, but the weight it receives is not determined here. Nor is a finding an "
                "acceptance determination: a finding of changed can be evidence that a requirement to remove a "
                "dependency was met. See the [deliverables reference](development/deliverables).",
            ]),
        ]),

        ('10', 'Requirements', [
            "In this clause “shall” indicates a requirement, “should” a recommendation and “may” a permission. "
            "Statements elsewhere using “can” express possibility and are not collected in the requirements summary, "
            "whatever their importance.",

            ('clause', '10.1', 'Basis of comparison', [
                ('req', 'MD17-R-001', "Each assessment shall state its purpose and the continuity level or levels at "
                                      "which each comparison is made.", 'Review of record'),
                ('req', 'MD17-R-002', "Each finding shall be recorded with its boundary and resolution of comparison, "
                                      "stated in the form of Annex A.", 'Inspection'),
                ('req', 'MD17-R-003', "The boundary shall be designated in accordance with DHLAB-STD-210 before "
                                      "characterization of either state begins.", 'Review of record'),
                ('req', 'MD17-R-004', "The basis of comparison shall be stated before comparison, shall include the "
                                      "context at every level, and shall be the same for both states.", 'Review of record'),
                ('req', 'MD17-R-005', "Where the basis of comparison changes during an assessment, findings made under "
                                      "the earlier basis shall be retained and identified as such.", 'Review of record'),
            ]),

            ('clause', '10.2', 'Comparison and findings', [
                ('req', 'MD17-R-006', "A finding at one level shall not be inferred from a finding at another, and "
                                      "findings at different levels shall not be combined into a single finding of "
                                      "continuity.", 'Analysis'),
                ('req', 'MD17-R-007', "The value “unchanged” shall be used only in the sense of 3.1.12 and shall not be "
                                      "reported as “no change”.", 'Inspection'),
                ('req', 'MD17-R-008', "Where a characteristic cannot be compared under the stated basis, the finding "
                                      "shall be recorded as not established and not as unchanged.", 'Review of record'),
                ('req', 'MD17-R-009', "A finding under a later basis shall not be recorded as establishing what an "
                                      "assessment under an earlier basis would have found.", 'Analysis'),
                ('req', 'MD17-R-010', "A quantitative characteristic should be compared by measurement at the stated "
                                      "resolution, with the measurement uncertainty recorded.", 'Test'),
                ('req', 'MD17-R-011', "Where the boundary permits, an assessment at C1 should examine relationships of "
                                      "the later state that are not the image of a selected relationship of the earlier "
                                      "state.", 'Analysis'),
            ]),

            ('clause', '10.3', 'Evidence states, procedure and records', [
                ('req', 'MD17-R-012', "Evidence states shall be changed only along the transitions permitted in 8.2, "
                                      "and shall not be reported as percentages or proportions of completion.",
                 'Inspection'),
                ('req', 'MD17-R-013', "Each return to an earlier step shall be recorded with the step resumed and the "
                                      "reason.", 'Review of record'),
                ('req', 'MD17-R-014', "The assessment record shall contain the fields listed in 11.2.", 'Inspection'),
                ('req', 'MD17-R-015', "The assessing unit shall be able to show that each comparison can be repeated "
                                      "from the record alone and, under the same basis, gives the same finding.",
                 'Demonstration'),
                ('req', 'MD17-R-016', "An assessment made under revision 2.0 may be retained without reassessment if it "
                                      "is read in accordance with Annex D.", 'Review of record'),
            ]),
        ]),

        ('11', 'Records', [
            ('clause', '11.1', 'General', [
                "Each assessment is recorded in a single assessment record maintained under configuration control by "
                "CRM. The record is sufficient for each comparison to be repeated without reference to the unit that "
                "made it (MD17-R-015), and it identifies that unit and no individual.",
            ]),

            ('clause', '11.2', 'Content of the record', [
                ('table', 'Fields of an assessment record',
                 ['Field', 'Content'],
                 [
                     ['Identifier and revision', 'Identifier assigned by CRM; revision of this document applied'],
                     ['Transition', 'States A and A′; configuration references; change classification'],
                     ['Purpose', 'Purpose; levels required; levels not assessed'],
                     ['Basis of comparison', 'For each level, the elements of 6.1, with reference revisions applied'],
                     ['Mapping', 'The mapping m; treatment of unmatched elements; subset S'],
                     ['Findings and states', 'Each finding with its basis and its history of evidence states'],
                     ['Returns and earlier bases', 'Each return, with reason; findings under superseded bases'],
                     ['Related records', 'Earlier assessments and reassessments of the same transition'],
                     ['Unit and dates', 'Issuing unit; dates as described in 11.3'],
                 ],
                 [0.32, 0.68], 'col'),
            ]),

            ('clause', '11.3', 'Retention and date', [
                "Findings under superseded bases, withdrawn characterizations and closed assessments are retained, "
                "because each remains valid under its own basis or remains evidence of what was done. Retention does "
                "not reinstate a record (DHLAB-IM-019). The date of a record is the date on which it is recorded as "
                "having been issued, which can differ from the date on which it was issued; where only one is known, "
                "the record states which.",
            ]),
        ]),
    ],

    # ------------------------------------------------------------------ annexes
    'annexes': [
        ('A', 'normative', 'Statement of resolution and boundary', [
            ('clause', 'A.1', 'Form', [
                "Each comparison is stated in the following form. The form is required; the wording of the example is "
                "not.",

                ('box', 'Form of the statement', [
                    "At level ⟨C0 to C3⟩, within boundary ⟨designation; included elements; relationships crossing it⟩, "
                    "at a resolution of ⟨finest distinction recorded⟩, in context ⟨conditions; environment class or "
                    "“not assigned”⟩, the characteristic set ⟨identifier⟩ was found ⟨changed, unchanged or not "
                    "established⟩.",
                ]),

                ('table', 'Terms in which resolution is stated',
                 ['Level', 'Stated as', 'Example'],
                 [
                     ['C0', 'Smallest element and attributes distinguished', 'Replaceable unit; model and generation'],
                     ['C1', 'Relationships distinguished; smallest interval recorded', 'Dynamic response to 0.1 s'],
                     ['C2', 'Descriptions compared; smallest unit of description', 'Loop drawing; tag and connection'],
                     ['C3', 'Requirements compared; smallest difference recorded', 'Discharge pressure to 1 % of range'],
                 ],
                 [0.12, 0.48, 0.40], 'full'),
            ]),

            ('clause', 'A.2', 'Rules', [
                ('list', [
                    "Resolution is stated in terms of what can be distinguished. “All drawings reviewed” is a statement "
                    "of examination.",
                    "“Full”, “complete”, “detailed” and “as required” are not statements of resolution.",
                    "A boundary is stated by designation and by content. “B2” alone is not a statement of boundary.",
                    "Where the resolution or boundary cannot be stated, the assessment does not proceed beyond step 4.",
                ], 'alpha'),

                ('example', "At level C1, within boundary B2 comprising the pressure transmitter, the controller and the "
                            "control valve and the relationships among them, at a resolution distinguishing dynamic "
                            "response to a time constant of 0.1 s, in context “normal service with two pumps running; "
                            "environment class not assigned”, the characteristic set SR-2 was found changed."),
            ]),
        ]),

        ('B', 'informative', 'Worked example: replacement of a pressure transmitter at a pumping station', [
            ('clause', 'B.1', 'The transition', [
                "A pumping station replaced an ageing pressure transmitter with a current model: more accurate, quicker "
                "to respond, with the same 4–20 mA output and the same range. It was calibrated, installed and accepted "
                "in an afternoon. Within a week the control valve was moving almost continuously. Nothing was broken, "
                "and every component was working as specified.",

                "The original measurement had in effect been filtered over roughly one second, which smoothed the small "
                "pressure pulses from the pumps, and the controller had been tuned years earlier around that smoothed "
                "signal. The replacement passed the pulses through, and the controller answered each one as it had "
                "been set up to. The relationship had never been written down. For the purpose of stating a resolution, "
                "the original measurement is represented as a first-order lag:",

                ('eq', 'G(s) = 1 / (τs + 1),   τ ≈ 1 s',
                 'where s is the Laplace variable and τ the effective time constant; components of the pulsation above '
                 'the corner frequency 1/(2πτ), approximately 0.16 Hz, were attenuated before reaching the controller.'),

                ('figure', 'loop_response',
                 'Control valve position against time with the original, filtered measurement and the replacement, '
                 'unfiltered measurement (illustrative)', 'col'),
            ]),

            ('clause', 'B.2', 'Basis and findings', [
                "The assessment was made after the valve behavior was reported, to determine what the replacement had "
                "changed in the loop. The purpose required all four levels.",

                ('table', 'Bases of comparison and findings for the transmitter replacement',
                 ['Level', 'Boundary', 'Resolution', 'Finding', 'State'],
                 [
                     ['C0', 'B1: the transmitter', 'Model and generation', 'Changed', 'E3'],
                     ['C1', 'B2: transmitter, controller, valve', 'Dynamic response to 0.1 s', 'Changed', 'E3'],
                     ['C2', 'B0: the loop drawing only', 'Tag, connection, symbol', 'Unchanged', 'E3'],
                     ['C3', 'B0: the operating requirement', 'Pressure to 1 % of range', 'Unchanged', 'E2'],
                 ],
                 [0.08, 0.34, 0.28, 0.16, 0.14], 'full'),

                "C0 is changed because the transmitter is a different instrument, from a different generation. C1 is "
                "changed because the controller relied on a measurement filtered over roughly one second, which the "
                "replacement did not provide. C2 is unchanged because the loop drawing is identical before and after. "
                "C3 is unchanged because the station needs the same pressure it always did.",

                ('note', "The context at C1 states the number of pumps running, because the pulsation depends on it; the "
                         "record states why this context differs from that of the other levels. The C3 finding holds E2 "
                         "because the station’s demand records lie outside its boundary."),
                ('note', "The instrument index, which records the model, lies outside the C2 boundary. An assessment that "
                         "included it would record changed at C2, and would be a different assessment."),
            ]),

            ('clause', 'B.3', 'Two comparisons at C1', [
                "The checks made at installation, of signal type, range and calibration, can be restated as a C1 "
                "comparison at a resolution of static range, under which the relationship was found unchanged, "
                "correctly. The valve behavior did not bear on that finding under its own basis, since the static range "
                "is the same, so it was not reconsidered. The behavior was an occasion for reassessment (8.4).",

                "In the reassessment, the control system trend records proved to be sampled at one-second intervals and "
                "unable to resolve 0.1 s. The procedure returned to step 4, the resolution was confirmed, and the earlier "
                "state was characterized instead by a bench test of the retained original transmitter. Both findings at "
                "C1 are retained, and each is correct at its resolution.",
            ]),

            ('clause', 'B.4', 'The remedy', [
                "The remedy was a damping setting on the new transmitter, restoring a filtered measurement with a time "
                "constant of about one second. It took minutes; finding the relationship took a week. The remedy is a "
                "separate transition, classified CH-2, and does not alter the C0 finding, because the instrument remains "
                "a different instrument. The replacement, first classified CH-2, acquires CH-3 in addition.",

                "Entering the relationship in the record is a further transition, classified CH-1. Its assessment at C2 "
                "would record changed, and would not reopen the C2 finding above, which concerns a different pair of "
                "states. [HAVEN in practice](applications/in-practice) describes the same replacement in general terms.",
            ]),
        ]),

        ('C', 'informative', 'Questions this document does not answer', [
            "The questions below are those most frequently brought to this document. Where the document to which a "
            "question is referred refers it back, the question is noted for the next revision of whichever document "
            "is revised first.",

            ('table', 'Questions referred to other documents',
             ['Question', 'Referred to'],
             [
                 ['Which level matters for this transition?', 'The purpose of the assessment (6.2)'],
                 ['What makes a characteristic significant?', 'The basis of comparison (3.1.3), which this document '
                  'requires to be stated and does not supply'],
                 ['Is a finding of changed acceptable?', 'The acceptance determination'],
                 ['When is a reconciled finding established?', 'The governing reference under DHLAB-STD-900'],
                 ['Is a different reference configuration needed?', 'DHLAB-RC-002'],
                 ['Has the environment class changed?', 'DHLAB-STD-410'],
                 ['How are findings weighted?', 'DHLAB-AR-001'],
                 ['How mature is the realization?', 'DHLAB-MD-025'],
                 ['What if the continuity levels are revised?', 'A later revision of this document'],
             ],
             [0.45, 0.55], 'full'),

            ('note', "The second question is referred to the basis of comparison, which is established with reference "
                     "to the purpose of the assessment, which is the subject of the first. They are listed separately "
                     "because they are asked separately. Inclusion in this annex does not imply that a question has an "
                     "answer."),
        ]),

        ('D', 'informative', 'Assessments made under revision 2.0', [
            "Assessments made under revision 2.0 remain valid at the level stated in their records. They are not "
            "reassessed by being read under this revision, and need not be brought into the form of Clause 11. Their "
            "records are annotated with the revision applied and a reference to this annex (MD17-R-016).",

            ('table', 'Reading a record made under revision 2.0',
             ['Topic', 'Revision 2.0', 'Reading under 2.1'],
             [
                 ['Context', 'Stated at C3 only', 'At C0 to C2: context not stated'],
                 ['Resolution', 'Recommended', 'Where absent: not stated, and not inferred'],
                 ['Incomplete comparison', '“Indeterminate”', 'Not established'],
                 ['Exit from ER', 'ER to E0 permitted', 'ER to E1 with withdrawal annotation'],
             ],
             [0.28, 0.30, 0.42], 'col'),

            "A finding made under revision 2.0 and one made under this revision are comparable only where their bases "
            "are the same. Where the 2.0 record does not state its context or resolution, the sameness of the bases is "
            "not established, and the findings are recorded side by side. This is not a defect of either record. "
            "Earlier records are read in the sense current when they were prepared, with the [historical terminology "
            "supplement](resources/archive/terminology-history).",
        ]),
    ],

    # ------------------------------------------------------------------ back matter
    'bibliography': [
        "DHLAB-STD-900, revision 4.1, *Documentation framework*",
        "DHLAB-MD-025, revision 2.0 (17 August 2026), *Realization Maturity Classification*",
        "DHLAB-CTR-002, *Historical terminology supplement* (retained reference)",
        "DHLAB-HR-023, *The Architectural Reconciliation of 2019* (historical record)",
        "DHLAB-IM-019, revision 2.0 (18 November 2020), *Reconciliation of Preliminary and Subsequent Frameworks*",
        "Application note AN-052, *Retention of an established relationship during replacement*",
        "ISO/IEC/IEEE 42010:2022, *Software, systems and enterprise — Architecture description*",
        "ISO/IEC/IEEE 15288:2023, *Systems and software engineering — System life cycle processes*",
        "ISO 10007:2017, *Quality management — Guidelines for configuration management*",
        "ISO/IEC Directives, Part 2, *Principles and rules for the structure and drafting of ISO and IEC documents*",
    ],

    'index': [
        'assessment record', 'basis of comparison', 'boundary', 'change classification', 'characteristic set',
        'characterization function', 'comparison', 'context', 'continuity level', 'damping setting',
        'element correspondence', 'environment class', 'evidence state', 'finding', 'first-order lag',
        'loop drawing', 'mapping', 'material characteristic', 'not assessed', 'not established',
        'percentages of completion', 'preserved relationship', 'purpose of the assessment', 'reassessment',
        'reconsideration', 'resolution of comparison', 'selected subset', 'transition', 'unchanged',
        'Architectural Reconciliation',
    ],
}
