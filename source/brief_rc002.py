# -*- coding: utf-8 -*-
"""Words of DHLAB-RC-002, Generalized Reference Configuration, revision 3.0.

Format and canon: internal/technical-briefs.md. Typeset by source/briefs.py.
"""

DOC = {
    'id': 'RC-002',
    'title': 'Generalized Reference Configuration',
    'subtitle': 'Reference families, variants and realization pathways for generation 04',
    'kind': 'Technical reference',
    'rev': '3.0',
    'date': '04 November 2026',
    'status': 'Current',
    'supersedes': 'Revision 2.9 (19 March 2026)',
    'owner': 'Technical Development (TD)',

    'abstract': (
        "This document establishes the generalized reference configuration for generation 04 of the HAVEN "
        "architecture described in DHLAB-AR-001. It specifies the reference families RC-100 to RC-400 by a common "
        "set of family-level parameters; their variants, and the rules by which designations are formed, given a "
        "status and cited, including the treatment of RC-330 and RC-000; and the realization pathways DR, CR and AR, "
        "together with the generalized pathway designation. It sets out a selection procedure that begins from the "
        "environment class assigned under DHLAB-STD-410, and states requirements for the configuration record. "
        "Selection identifies a reference for further comparison. It does not establish suitability, which is "
        "determined under DHLAB-MD-017, or acceptance, which is determined against the criteria recorded for a "
        "realization and lies outside the scope of this document."
    ),

    'keywords': [
        'reference configuration', 'reference family', 'variant', 'designation', 'realization pathway',
        'direct realization', 'contextual realization', 'adaptive realization', 'environment class', 'OE-X',
        'configuration record', 'HAVEN', 'generation 04',
    ],

    'revisions': [
        ['Rev.', 'Date', 'Description'],
        ['2.0', '2023', 'Reissued for generation 04 of the HAVEN architecture.'],
        ['2.1–2.7', '2023–2025', 'Intermediate revisions, retained by Configuration & Records Management (CRM).'],
        ['2.8', '2025-05-19', 'Aligned with DHLAB-AR-001, revision 4.1.'],
        ['2.9', '2026-03-19', 'Designation status annotations revised; references to DHLAB-STD-410 updated.'],
        ['3.0', '2026-11-04', 'Reference-family scope consolidated. Selection begins from the environment class; '
                              'realization pathways defined; RC-330 recorded as unassigned.'],
    ],

    # ------------------------------------------------------------------ foreword
    'foreword': [
        "This document was prepared by Technical Development (TD) of Data Haven Labs. The reserved designation register referred to in "
        "Clause 6 is maintained by Technical Standards & Continuity (TSC), and the records described in Clause 10 "
        "are retained by Configuration & Records Management (CRM). Where this document and another appear to apply "
        "to the same matter, the documentation framework, DHLAB-STD-900, determines which governs.",

        "This revision 3.0 cancels and replaces revision 2.9 (19 March 2026), which has been technically revised. "
        "Annex D gives the correspondence of clause numbers. The main changes are as follows:",

        ('list', [
            "selection (Clause 8) begins from the environment class rather than from the reference family, in "
            "alignment with DHLAB-AR-001, revision 4.2;",
            "the realization pathways, previously designated but not defined, are defined (Clause 7);",
            "RC-330 is recorded as unassigned rather than reserved (6.3);",
            "it is stated that OE-X selects no family and that RC-400 is not a default for it (8.6);",
            "requirements are collected in Clause 9 and numbered from RC2-R-001;",
            "Annex A has been made normative, Annex B now concerns an OE-C environment, and Annexes C and D have "
            "been added.",
        ], 'dash'),

        ('note', "A change to this document is not a change to any family reference, and the reverse also "
                 "applies."),
    ],

    # -------------------------------------------------------------- introduction
    'introduction': [
        ('clause', '0.1', 'General', [
            "DHLAB-AR-001 establishes which relationships the HAVEN architecture can represent. It does not prescribe "
            "an arrangement for any environment. This document provides the intermediate description: reference "
            "configurations, specific enough to be compared with an arrangement and general enough to be shared by "
            "arrangements that differ in construction. A reference establishes which relationships should be "
            "represented, not how each is to be implemented, and two arrangements can therefore share a designation "
            "while differing in construction.",
        ]),

        ('clause', '0.2', 'Relationship to other documents', [
            "DHLAB-AR-001 refers the selection of a configuration to this document. This document refers the "
            "determination of suitability to DHLAB-MD-017, the classification of environments to DHLAB-STD-410, the "
            "designation of boundaries to DHLAB-STD-210 and the equivalence of representations to DHLAB-STD-310. "
            "DHLAB-MD-017 in turn assesses continuity relative to a reference identified under this document. Terms "
            "not defined in Clause 3 have the meanings given in DHLAB-CTR-004, which defines HAVEN by reference to "
            "DHLAB-AR-001.",
            ('figure', 'doc_relationships', 'The documentation set and the references between its documents', 'col'),
            ('note', "The figure does not distinguish normative references from informative ones. Clause 2 and the "
                     "Bibliography do."),
        ]),

        ('clause', '0.3', 'How to use this document', [
            "Readers who have identified an environment should begin with Clause 8 and consult Clause 5 only after "
            "the environment class has been recorded.",
            "In this document, “shall” indicates a requirement, “should” a recommendation, “may” a permission and "
            "“can” a possibility. A statement using “can” does not imply that the thing will occur or that it is "
            "recommended. NOTES and EXAMPLES are informative, and a NOTE that appears to qualify a requirement "
            "qualifies only the reader's understanding of it.",
        ]),
    ],

    # ------------------------------------------------------------------- clauses
    'clauses': [
        ('1', 'Scope', [
            "This document specifies, for generation 04 of the HAVEN architecture:",
            ('list', [
                "the reference families RC-100, RC-200, RC-300 and RC-400, by a common set of family-level parameters;",
                "their variants, and the rules by which designations are formed, given a status and cited;",
                "the realization pathways DR, CR and AR, and the generalized pathway designation;",
                "a procedure for the selection of a reference, beginning from the environment class;",
                "requirements for the configuration record.",
            ], 'alpha'),
            "It does not specify:",
            ('list', [
                "the construction of any arrangement, including its dimensions, which belong to the realization;",
                "the method of continuity assessment, specified in DHLAB-MD-017;",
                "the assignment of environment classes, specified in DHLAB-STD-410;",
                "the criteria for, or the act of, acceptance;",
                "the maturity of a realization, classified in accordance with DHLAB-MD-025.",
            ], 'dash'),
            ('note', "The exclusion of acceptance does not indicate that acceptance follows from selection. It follows "
                     "from neither selection nor its absence."),
        ]),

        ('2', 'Normative references', [
            "The following documents are referred to in the text in such a way that some or all of their content "
            "constitutes requirements of this document. For dated references, only the revision cited applies. For "
            "undated references, the latest revision of the referenced document applies, including any revision "
            "issued after this document.",
            ('list', [
                "DHLAB-AR-001, revision 4.2, *HAVEN: General Architecture Overview*",
                "DHLAB-CTR-004, *Controlled terminology register*",
                "DHLAB-MD-017, *Continuity Assessment Methodology*",
                "DHLAB-STD-210, *Architectural boundary designation*",
                "DHLAB-STD-310, *Relational equivalence*",
                "DHLAB-STD-410, revision 1.3, *Operational context classification*",
            ], 'dash'),
            ('note', "DHLAB-AR-001 cites this document undated, and this document cites DHLAB-AR-001 dated. A revision "
                     "of DHLAB-AR-001 therefore does not alter this document until this document is itself revised, "
                     "whereas a revision of this document alters the reading of DHLAB-AR-001 from the date of issue."),
        ]),

        ('3', 'Terms, definitions and abbreviated terms', [
            "For the purposes of this document, the terms and definitions given in DHLAB-CTR-004 and the following "
            "apply. Where a term is defined in both, the definition given here applies within this document.",

            ('clause', '3.1', 'Terms and definitions', [
                ('term', '3.1.1', 'arrangement',
                 'elements and the relationships between them, considered together', [], 'DHLAB-AR-001, 0.3.1'),
                ('term', '3.1.2', 'configuration',
                 'particular representation of architectural relationships', [], 'DHLAB-CTR-004'),
                ('term', '3.1.3', 'reference configuration',
                 'representation established for characterization of implementation-specific considerations',
                 ["In this document, “reference” used alone means reference configuration."], 'DHLAB-CTR-004'),
                ('term', '3.1.4', 'reference family',
                 'set of reference configurations (3.1.3) that retain a common distinction and are specified by a '
                 'common set of family-level parameters', [], None),
                ('term', '3.1.5', 'variant',
                 'reference configuration (3.1.3) distinguished from the other members of its reference family (3.1.4) '
                 'by one or more variant-level parameters', [], None),
                ('term', '3.1.6', 'realization',
                 'arrangement (3.1.1) considered under its conditions of use', [], 'DHLAB-AR-001, 0.3.3'),
                ('term', '3.1.7', 'realization interval',
                 'interval over which a realization (3.1.6) is considered for the purpose of a pathway determination',
                 [], None),
                ('term', '3.1.8', 'realization pathway',
                 'manner in which the relationships represented in a reference configuration (3.1.3) are expressed in '
                 'a realization (3.1.6), characterized by what is held fixed and what may vary over the realization '
                 'interval (3.1.7)', [], None),
                ('term', '3.1.9', 'direct realization (DR)',
                 'realization pathway (3.1.8) in which the represented relationships are expressed without '
                 'dependence on a characterization of the operating context', [], None),
                ('term', '3.1.10', 'contextual realization (CR)',
                 'realization pathway (3.1.8) in which the configuration is held at a stated baseline and the '
                 'expression of one or more represented relationships depends on a recorded characterization of the '
                 'operating context', [], None),
                ('term', '3.1.11', 'adaptive realization (AR)',
                 'realization pathway (3.1.8) in which the configuration and the characterization of the operating '
                 'context can both vary, their correspondence being re-established at recorded points',
                 ["Adaptive realization is distinct from the Adaptive Realization Layer (ARL)."], None),
                ('term', '3.1.12', 'generalized pathway designation',
                 'designation recording that the realization pathway (3.1.8) is determined separately for each context '
                 'in which a configuration is realized',
                 ["A generalized pathway designation is not a fourth realization pathway."], None),
                ('term', '3.1.13', 'structural variability',
                 'variability in the elements of an arrangement (3.1.1) and the relationships between them', [], None),
                ('term', '3.1.14', 'contextual variability',
                 'variability in the conditions of use against which an arrangement (3.1.1) is assessed', [], None),
                ('term', '3.1.15', 'environment class',
                 'classification of an operating environment by structural variability (3.1.13) and contextual '
                 'variability (3.1.14), each determined to be limited or extended in accordance with DHLAB-STD-410',
                 ["OE-X is recorded in the place of an environment class where a single pair of determinations is "
                  "not yet appropriate. It is not a fifth class."], None),
                ('term', '3.1.16', 'null reference',
                 'retained designation for circumstances in which absence of configuration-specific representation '
                 'is significant', [], 'DHLAB-CTR-004'),
                ('term', '3.1.17', 'reserved designation',
                 'designation retained for possible assignment', [], 'RDR-04'),
                ('term', '3.1.18', 'unassigned designation',
                 'designation recorded in the reserved designation register as having no current assignment',
                 ["An unassigned designation is not necessarily reserved."], 'RDR-04, modified'),
                ('term', '3.1.19', 'selection',
                 'identification of a reference family (3.1.4) and, where applicable, a variant (3.1.5), for further '
                 'comparison', ["Selection does not establish suitability (3.1.20)."], None),
                ('term', '3.1.20', 'suitability',
                 'property of a configuration (3.1.2) of satisfying the continuity requirements applicable to its '
                 'realization, as determined in accordance with DHLAB-MD-017', [], None),
                ('term', '3.1.21', 'configuration record',
                 'record identifying a configuration (3.1.2), the reference against which it is described and the '
                 'determinations on which that identification depends', [], None),
            ]),

            ('clause', '3.2', 'Abbreviated terms', [
                ('abbr', [
                    ('AR', 'adaptive realization'),
                    ('ARL', 'Adaptive Realization Layer'),
                    ('CR', 'contextual realization'),
                    ('CRM', 'Configuration & Records Management'),
                    ('DR', 'direct realization'),
                    ('FS', 'Foundational substrate'),
                    ('OE', 'operational environment (class)'),
                    ('RC', 'reference configuration'),
                    ('RDR', 'reserved designation register'),
                    ('RMC', 'realization maturity classification'),
                    ('TD', 'Technical Development'),
                    ('TSC', 'Technical Standards & Continuity'),
                ]),
                ('note', "AR in the document code DHLAB-AR-001 is not the abbreviated term AR."),
            ]),
        ]),

        ('4', 'Principles of reference configuration', [
            ('clause', '4.1', 'A reference is not an arrangement', [
                "A reference configuration is a description against which an arrangement can be compared, and it does "
                "not become an arrangement when one is described in its terms. A configuration conforms to its "
                "reference family when its configuration record identifies the family and records each family-level "
                "parameter in the form required by Annex A. Conformance in this sense is a property of the record.",
                ('note', "Conformance does not establish that the arrangement exists, operates or has the "
                         "characteristics recorded."),
            ]),
            ('clause', '4.2', 'A family retains a distinction', [
                "Each family retains one distinction: RC-100 the directness of the reference; RC-200 the original "
                "boundary of an arrangement being extended; RC-300 the separation of changes to an arrangement from "
                "changes to its conditions of use; RC-400 the separate characterization of several contexts. The "
                "families are not graded by size, capacity or advancement.",
            ]),
            ('clause', '4.3', 'Parameters are recorded independently', [
                "No family-level parameter is inferred from another. In particular, the realization pathway is not "
                "inferred from the substrate relationship, and a variant-level parameter is not inferred from the "
                "family-level parameter of similar name.",
            ]),
            ('clause', '4.4', 'Continuity levels are not ranked', [
                "The continuity levels C0 structure, C1 relationships, C2 representation and C3 significance in use "
                "are not rankings. A transition can satisfy one and fail another, and a profile that extends to C3 "
                "does not contain a stronger form of C0.",
                ('figure', 'continuity_matrix', 'Continuity levels that can hold independently of one another', 'col'),
                ('note', "A profile of C1–C3 indicates that the references of the family are not established for "
                         "comparison at C0, not that C0 is irrelevant. C0 can be assessed under DHLAB-MD-017 against "
                         "another basis."),
            ]),
        ]),

        ('5', 'Reference families', [
            ('clause', '5.1', 'General', [
                "Each family is specified by the family-level parameters defined in Annex A. Each family reference is "
                "maintained at its own reference revision, recorded in the [revision register](resources/revisions) "
                "independently of the revision of this document; the values given are those in force at the date of "
                "this revision. A variant has no reference revision of its own and is cited at that of its family "
                "(6.5).",
            ]),

            ('clause', '5.2', 'RC-100 Foundational', [
                "RC-100 retains a direct reference. It is established for OE-A, in which neither the arrangement nor "
                "its conditions of use are expected to vary beyond what the established baseline represents. In such "
                "environments an additional layer of mediation can introduce more dependencies than it removes.",
                ('figure', 'rc100', 'RC-100 reference drawing, RC-110 primary arrangement in plan, front and side '
                                    'views. Dimensions belong to the realization and are omitted', 'col'),
                ('table', 'RC-100 family-level parameters', ['Parameter', 'Designation'],
                 [['Configuration basis', 'Fixed'], ['Integration topology', 'Unitary'],
                  ['Primary environment', 'OE-A'], ['Continuity profile', 'C0–C1'], ['Realization pathway', 'DR'],
                  ['Substrate relationship', 'Direct'], ['Variants', '110 / 120'], ['Reference revision', '2.3']],
                 [0.55, 0.45], 'col'),
                ('clause', '5.2.1', 'RC-110 Primary', [
                    "Single defined boundary; FS-1; C0–C1; DR. RC-110 records the native relationship once, so that a "
                    "proposed replacement can be compared against that record.",
                ]),
                ('clause', '5.2.2', 'RC-120 Extended reference', [
                    "Supplementary representation; FS-1 / FS-2; C0–C1; DR. RC-120 accommodates a second description for "
                    "development or evaluation without assuming that the environment has become more variable. Its "
                    "class remains OE-A.",
                    ('example', "A wiring schedule and a circuit diagram can describe the same installation. Neither is "
                                "an additional circuit."),
                ]),
            ]),

            ('clause', '5.3', 'RC-200 Extended integration', [
                "RC-200 retains the original boundary of an arrangement that has outgrown it. It is established for "
                "OE-B, in which structural variability is extended and contextual variability limited. The original "
                "boundary is recorded first, because an extension can alter relationships it does not include.",
                ('figure', 'rc200', 'RC-200 boundary diagram: the original boundary (solid), its extension (dashed) and '
                                    'the relationships crossing between them', 'col'),
                ('table', 'RC-200 family-level parameters', ['Parameter', 'Designation'],
                 [['Configuration basis', 'Modular'], ['Integration topology', 'Extended'],
                  ['Primary environment', 'OE-B'], ['Continuity profile', 'C1–C2'], ['Realization pathway', 'DR / CR'],
                  ['Substrate relationship', 'Conditional'], ['Variants', '210 / 220 / 240'],
                  ['Reference revision', '3.1']],
                 [0.55, 0.45], 'col'),
                ('clause', '5.3.1', 'RC-210 Extended', [
                    "Extended boundary; FS-1 / FS-2; C1–C2; DR / CR. An added connection can extend a boundary without "
                    "extending the function performed within it, and the two changes are recorded separately.",
                ]),
                ('clause', '5.3.2', 'RC-220 Distributed', [
                    "Separately maintained domains; FS-2; C1–C2; CR. A mediated reference in which a change in one "
                    "domain need not be propagated to every other, provided that the relevant boundary relationship is "
                    "preserved.",
                ]),
                ('clause', '5.3.3', 'RC-240 Composite', [
                    "Multiple integration contexts; FS-3; C1–C2; CR. A result established for one foundation is not "
                    "thereby established for another, and the common criterion is specified under DHLAB-STD-310.",
                ]),
                ('note', "Where the structural boundary (B1) and the relational boundary (B2) of DHLAB-STD-210 do not "
                         "coincide, the original boundary is the one relevant to the evaluation, which the boundary "
                         "record identifies and this document does not."),
            ]),

            ('clause', '5.4', 'RC-300 Adaptive realization', [
                "RC-300 retains the separation between changes to an arrangement and changes to its conditions of use. "
                "It is established for OE-C and OE-D, in which contextual variability is extended, whether or not "
                "structural variability is also extended.",
                ('figure', 'rc300', 'RC-300 representative family visualization. The arrangement varies by realization, '
                                    'and no particular realization is represented', 'col'),
                ('table', 'RC-300 family-level parameters', ['Parameter', 'Designation'],
                 [['Configuration basis', 'Adaptive'], ['Integration topology', 'Variable'],
                  ['Primary environment', 'OE-C / OE-D'], ['Continuity profile', 'C1–C3'],
                  ['Realization pathway', 'CR / AR'], ['Substrate relationship', 'Abstracted'],
                  ['Variants', '310 / 320 / 340'], ['Reference revision', '2.6']],
                 [0.55, 0.45], 'col'),
                ('clause', '5.4.1', 'RC-310 Contextual', [
                    "Context changes, structural baseline retained; OE-C; FS-2; C1–C3; CR. A change in a deadline and a "
                    "change in a processing time are distinct events, and the former is recorded even when the latter "
                    "is unchanged. Contextual adaptation alone does not establish structural continuity.",
                ]),
                ('clause', '5.4.2', 'RC-320 Adaptive', [
                    "Configuration and context may vary; OE-D; FS-2 / FS-3; C1–C3; CR / AR. Where a change in "
                    "requirements coincides with a change in elements, the arrangement before and after is compared "
                    "against the original requirement, and the comparison is then repeated against the new one.",
                ]),
                ('clause', '5.4.3', 'RC-340 Extended adaptive', [
                    "Concurrent continuity classifications; OE-D; FS-3; C1–C3; AR. One observation can bear on more "
                    "than one test; the decisions are recorded separately.",
                ]),
                ('note', "The designation between RC-320 and RC-340 is RC-330, which is unassigned (6.3). Its absence "
                         "from the variant schedule is not an omission from it."),
            ]),

            ('clause', '5.5', 'RC-400 Multi-context', [
                "RC-400 retains the separate characterization of each of several contexts in which one arrangement is "
                "realized. Because each context has its own pair of variability determinations, no single pair is "
                "appropriate to the arrangement, and the primary environment is recorded as OE-X (8.6).",
                ('figure', 'rc400', 'RC-400 context map: one arrangement in three independently characterized contexts. '
                                    'The common relationship is recorded in none of them alone', 'col'),
                ('table', 'RC-400 family-level parameters', ['Parameter', 'Designation'],
                 [['Configuration basis', 'Composite'], ['Integration topology', 'Relational'],
                  ['Primary environment', 'OE-X'], ['Continuity profile', 'Context-dependent'],
                  ['Realization pathway', 'Generalized'], ['Substrate relationship', 'Variable'],
                  ['Variants', '410 / 420 / 440'], ['Reference revision', '1.8']],
                 [0.55, 0.45], 'col'),
                ('clause', '5.5.1', 'RC-410 Generalized', [
                    "Common cross-context reference; FS-X. Agreement on a common description is not agreement on each "
                    "use of what it describes.",
                ]),
                ('clause', '5.5.2', 'RC-420 Extended composite', [
                    "Additional context relationships; FS-3 / FS-X. A change in one context can leave its own "
                    "description intact and alter how another context uses it.",
                ]),
                ('clause', '5.5.3', 'RC-440 Context-independent', [
                    "Representation independent of a single context; FS-X. Context independence is always independence "
                    "from something: a reference can be independent of a local naming convention while depending on "
                    "the convention that makes names unique.",
                ]),
                ('note', "A context-dependent continuity profile is one established per context. It is not one that has "
                         "not been established."),
            ]),
        ]),

        ('6', 'Variants and designation rules', [
            ('clause', '6.1', 'Designation syntax', [
                "A designation consists of the prefix RC, a hyphen and three digits. The first digit identifies the "
                "family. In a family designation the second and third digits are zero; in a variant designation the "
                "second digit identifies the variant within its family and the third is zero.",
                ('table', 'Elements of a designation', ['Position', 'Element', 'Values in generation 04'],
                 [['1–2', 'Prefix', 'RC'],
                  ['3', 'Separator', 'Hyphen'],
                  ['4', 'Family digit', '1 to 4; 0 for RC-000 only; 5 deferred'],
                  ['5', 'Variant digit', '0 for a family; 1, 2 or 4 for a variant; 3 assigned in no family'],
                  ['6', 'Final digit', '0; other values have no assigned meaning']],
                 [0.18, 0.27, 0.55], 'col'),
                ('figure', 'variant_tree', 'Reference families and their variants, with RC-330 marked unassigned',
                 'full'),
                ('note', "The variant digit is an identifier, not an ordinal. RC-240 is not the fourth variant of "
                         "RC-200, which has three."),
                ('note', "Designations neither assigned nor entered in the register, such as RC-140, have no status. "
                         "They are not unassigned in the sense of 3.1.18, and their use is not anticipated."),
            ]),

            ('clause', '6.2', 'Status of designations', [
                "Statuses are recorded in the [reserved designation register](resources/archive/designations) "
                "(RDR-04), maintained by TSC, and are reproduced below for convenience. Where the table and the "
                "register differ, the register applies.",
                ('table', 'Designation statuses at the date of this revision', ['Designation', 'Status', 'Meaning'],
                 [['RC-100 to RC-400 and their variants', 'Assigned', 'Specified in Clause 5'],
                  ['RC-000', 'Retained', 'Maintained independently of assignment status'],
                  ['RC-130, RC-230, RC-430', 'Reserved', 'Retained for possible assignment'],
                  ['RC-330', 'Unassigned', 'No current assignment'],
                  ['RC-500', 'Deferred', 'Assignment dependent upon unreconciled considerations']],
                 [0.36, 0.20, 0.44], 'col'),
            ]),

            ('clause', '6.3', 'RC-330', [
                "RC-330 is unassigned, and the gap between RC-320 and RC-340 is intentional. Revision 2.9 described "
                "RC-330 as reserved. That description referred to a preceding status, withdrawn without assignment, "
                "and is corrected in this revision. Unassigned means that no reference is designated RC-330 and that "
                "the designation is not held for possible assignment. It does not mean:",
                ('list', [
                    "that the RC-300 family is incomplete, or that a variant remains to be specified;",
                    "that an arrangement falling between RC-320 and RC-340 in any respect is to be described as RC-330;",
                    "that RC-330 will not be assigned, which is a matter for the register and a later revision;",
                    "that RC-330 is equivalent to RC-000 or to the absence of a designation.",
                ], 'dash'),
                ('note', "The reasons for the withdrawal are recorded in register annotation 330 and are not repeated "
                         "here."),
            ]),

            ('clause', '6.4', 'RC-000', [
                "RC-000, the Null Reference Configuration (DHLAB-RC-000), records a determination that "
                "configuration-specific representation is unnecessary, where that absence is itself significant. It is "
                "not assigned merely because no configuration has been assigned: a record of absence differs from the "
                "absence of a record. For an environment not yet characterized, DHLAB-STD-410 applies. It can return "
                "OE-X; it does not return RC-000.",
                ('example', "A record whose designation field is blank has no designation. One whose field reads RC-000 "
                            "records a determination. One whose field reads “not determined” records that no "
                            "determination has been made. The three records are different and are not reconciled by "
                            "editing."),
            ]),

            ('clause', '6.5', 'Citation of designations', [
                "A designation is cited with the reference revision of its family and the revision of this document, "
                "for example: RC-320, DHLAB-RC-300 at reference revision 2.6, as specified in DHLAB-RC-002, revision "
                "3.0. A citation should be no less precise than the question it is used to answer.",
            ]),
        ]),

        ('7', 'Realization pathways', [
            ('clause', '7.1', 'General', [
                "A realization pathway is defined by what it holds fixed and what it permits to vary over the "
                "realization interval. The pathways are not rankings, and DR is not a lesser form of AR. They can be "
                "stated with reference to the evaluation expression of DHLAB-MD-017:",
                ('eq', 'E(q, c) = Σ wᵢ(c) · φᵢ(q, c),   wᵢ(c) ≥ 0,   Σ wᵢ(c) = 1',
                 "where q is the configuration, c the operating context, φᵢ the characteristic functions and wᵢ their "
                 "weights, as defined in DHLAB-MD-017. This document does not evaluate E."),
                ('table', 'Realization pathways',
                 ['Pathway', 'Held fixed over the realization interval', 'Permitted to vary', 'Additional record'],
                 [['DR', 'q, and each wᵢ within the environment class', 'Nothing requiring a characterization of c',
                   'None beyond the reference record'],
                  ['CR', 'q at a stated baseline q₀', 'c, and hence wᵢ(c)', 'Context characterization (DHLAB-STD-410)'],
                  ['AR', 'The correspondence rule between q and c', 'q and c',
                   'Each point at which correspondence is re-established'],
                  ['Generalized', 'Nothing for the arrangement as a whole', 'The pathway, per context',
                   'One pathway determination per context']],
                 [0.14, 0.32, 0.24, 0.30], 'full'),
            ]),

            ('clause', '7.2', 'Direct realization (DR)', [
                "Each represented relationship is expressed without dependence on a characterization of the operating "
                "context. The configuration is held fixed, and the weights are treated as constant within the "
                "environment class:",
                ('eq', 'wᵢ(c) = wᵢ(c₀)   for every i and every c in the environment class',
                 "where c₀ is the nominal condition recorded for the realization."),
                "DR does not require a native substrate relationship. It requires that any mediation be represented "
                "within the reference configuration rather than in the context characterization. RC-120 (FS-1 / FS-2) "
                "is realized by DR on this basis.",
                ('note', "The condition is a statement about the reference. It does not assert that the conditions of "
                         "use are constant, only that the reference does not distinguish between them."),
            ]),

            ('clause', '7.3', 'Contextual realization (CR)', [
                "The configuration is held at a stated baseline q₀, and the expression of one or more relationships "
                "depends on a recorded characterization of the context. A change in context can change the result of "
                "a comparison without any change to q₀.",
                ('example', "A deadline revised from 40 ms to 20 ms is a change to c. The arrangement whose signal "
                            "arrives within 30 ms is unchanged, and the comparison under the original deadline continues "
                            "to give its original result (see Annex B)."),
                ('note', "Contextual realization does not establish structural continuity. A configuration held at q₀ "
                         "has been held at q₀."),
            ]),

            ('clause', '7.4', 'Adaptive realization (AR)', [
                "The configuration and the context characterization can both vary. Their correspondence is "
                "re-established at recorded points t₁, t₂ … tₙ, at each of which q(tₖ) and c(tₖ) are recorded "
                "together. Between those points the realization is described by the correspondence rule and not by "
                "any single configuration.",
                ('note', "The pathway AR is not the Adaptive Realization Layer, and neither implies the other."),
            ]),

            ('clause', '7.5', 'Generalized pathway designation', [
                "Recorded for RC-400, the generalized designation records that the pathway is determined separately "
                "for each context, each determination being DR, CR or AR. It is not a fourth pathway, as OE-X is not "
                "a fifth environment class, and a generalized configuration has as many pathway determinations as it "
                "has contexts.",
            ]),

            ('clause', '7.6', 'Combined designations', [
                "A designation such as DR / CR records that the reference admits either pathway. It does not designate "
                "a mixed pathway. The realization record states which applies, per relationship where they differ, "
                "and the configuration is not thereby recorded as generalized.",
            ]),
        ]),

        ('8', 'Selection of a reference', [
            ('clause', '8.1', 'General', [
                "Selection identifies a family and, where applicable, a variant, for further comparison. It begins from "
                "the environment class, not from the reference family.",
                ('note', "DHLAB-AR-001 refers the selection of a configuration to this document, which provides for the "
                         "selection of a reference. The selection of a configuration, in the sense of the arrangement to "
                         "be realized, follows from comparison against the selected reference under DHLAB-MD-017, and "
                         "is therefore made in neither document."),
            ]),

            ('clause', '8.2', 'Step 1: environment class', [
                "Structural and contextual variability are characterized independently under DHLAB-STD-410, each as "
                "limited or extended. Limited denotes a range sufficiently represented by the established baseline, "
                "not an absence of change. Extended denotes a range requiring additional characterization.",
                ('figure', 'env_matrix', 'Environment classes by structural and contextual variability, with OE-X',
                 'col'),
                ('note', "An arrangement that is not expected to change is not thereby used under conditions that are "
                         "not expected to change."),
            ]),

            ('clause', '8.3', 'Step 2: candidate family', [
                "The candidate family is the family whose primary environment includes the environment class.",
                ('table', 'Candidate families by environment class', ['Class', 'Candidate family', 'Remark'],
                 [['OE-A', 'RC-100', '—'],
                  ['OE-B', 'RC-200', '—'],
                  ['OE-C', 'RC-300', 'RC-310 is the variant established for OE-C'],
                  ['OE-D', 'RC-300', 'RC-400 where several contexts have each been classified (8.6)'],
                  ['OE-X', 'None', 'No family is selected (8.6)']],
                 [0.18, 0.27, 0.55], 'col'),
            ]),

            ('clause', '8.4', 'Step 3: continuity check', [
                "The principal continuity requirement is compared with the continuity profile of the candidate family. "
                "Where it lies outside the profile, that finding is recorded and the neighboring families are "
                "compared. No family is selected by default.",
                ('figure', 'family_coverage', 'Reference families against continuity levels', 'col'),
                ('note', "How the principal continuity requirement is identified is not specified here. It is "
                         "determined from the requirements recorded for the realization, whatever their origin."),
            ]),

            ('clause', '8.5', 'Step 4: variant', [
                "The variant is identified by comparing the substrate designation, boundary and admissible pathways of "
                "each variant with those characterized for the arrangement. Where any is uncharacterized, the variant "
                "is recorded as not determined and the selection is recorded at family level.",
            ]),

            ('clause', '8.6', 'Environments recorded as OE-X', [
                "OE-X is recorded where a single pair of determinations is not yet appropriate, which occurs where:",
                ('list', [
                    "one or both determinations cannot yet be made; or",
                    "the arrangement is to be realized in more than one context, each with its own pair of "
                    "determinations.",
                ], 'alpha'),
                "An OE-X result selects no family. In case a), no family is selected until both determinations have "
                "been made. In case b), each context is classified separately, and RC-400 is considered once every "
                "context has been classified, on the basis of those classifications and not of the OE-X result. "
                "RC-400 is not a default for OE-X, and OE-X is not a fifth, more flexible class.",
                ('note', "The OE-X result does not by itself distinguish case a) from case b). The configuration record "
                         "does."),
            ]),

            ('clause', '8.7', 'Selection does not establish suitability', [
                "A family can be selected for an arrangement that is unsuitable. Suitability is determined under "
                "DHLAB-MD-017. Acceptance is determined against the criteria recorded for the realization and lies "
                "outside the scope of this document. Selection anticipates neither.",
                ('note', "Where two families appear equally suitable, the environment is classified again before "
                         "variants are compared."),
            ]),

            ('clause', '8.8', 'Reclassification', [
                "An environment can be reclassified without any change to the arrangement, for example from OE-B to "
                "OE-D when the criteria governing significance begin to vary. Reclassification does not by itself "
                "require a new reference; the applicable continuity requirements are evaluated first, and the prior "
                "classification is retained with the interval to which it applied (RC2-R-017).",
            ]),
        ]),

        ('9', 'Requirements', [
            "Each requirement is stated with its method of verification, which establishes that the record or "
            "procedure concerned satisfies the requirement and establishes nothing about the arrangement.",

            ('clause', '9.1', 'Selection', [
                ('req', 'RC2-R-001', "Selection shall begin from the environment class assigned in accordance with "
                                     "DHLAB-STD-410, and not from the reference family.", 'Review of record'),
                ('req', 'RC2-R-002', "Structural and contextual variability shall be characterized independently, and "
                                     "neither shall be inferred from the other.", 'Analysis'),
                ('req', 'RC2-R-003', "Where the environment is recorded as OE-X, no family shall be selected, and the "
                                     "record shall state which case of 8.6 applies.", 'Inspection'),
                ('req', 'RC2-R-004', "The principal continuity requirement shall be compared with the continuity profile "
                                     "of the candidate family before a variant is identified.", 'Analysis'),
                ('req', 'RC2-R-005', "A selection shall not be recorded as, or in place of, a determination of "
                                     "suitability or acceptance.", 'Review of record'),
                ('req', 'RC2-R-006', "A selection should be capable of being repeated from the configuration record "
                                     "alone.", 'Demonstration'),
            ]),

            ('clause', '9.2', 'Designation', [
                ('req', 'RC2-R-007', "A designation shall be cited with the reference revision of its family and the "
                                     "revision of this document under which it was selected.", 'Inspection'),
                ('req', 'RC2-R-008', "RC-330 shall not be cited as reserved and shall not be applied to a "
                                     "configuration.", 'Inspection'),
                ('req', 'RC2-R-009', "RC-000 shall not be assigned on the ground that no configuration has been "
                                     "assigned.", 'Review of record'),
                ('req', 'RC2-R-010', "Family-level and variant-level parameters shall be recorded separately.",
                 'Inspection'),
            ]),

            ('clause', '9.3', 'Realization pathways', [
                ('req', 'RC2-R-011', "Where a reference admits more than one pathway, the realization record shall state "
                                     "the pathway that applies.", 'Review of record'),
                ('req', 'RC2-R-012', "Under DR, any mediation of the substrate shall be represented within the reference "
                                     "configuration.", 'Analysis'),
                ('req', 'RC2-R-013', "Under CR, the baseline and the context characterization shall be recorded "
                                     "separately, each with its own revision.", 'Inspection'),
                ('req', 'RC2-R-014', "Under AR, each re-establishment point shall be recorded with the configuration and "
                                     "context characterization then in force.", 'Review of record'),
                ('req', 'RC2-R-015', "Under a generalized pathway designation, a pathway determination shall be recorded "
                                     "for each context.", 'Review of record'),
            ]),

            ('clause', '9.4', 'Records', [
                ('req', 'RC2-R-016', "The configuration record shall contain each field listed in 10.2.", 'Inspection'),
                ('req', 'RC2-R-017', "Superseded selections and prior classifications shall be retained with the "
                                     "interval to which they applied.", 'Review of record'),
                ('req', 'RC2-R-018', "A field for which no determination has been made shall read “not determined” and "
                                     "shall not be left blank.", 'Inspection'),
            ]),

            ('note', "Where the record is incomplete, a requirement verified by review of record is not verified. It is "
                     "not thereby shown to be unsatisfied."),
        ]),

        ('10', 'Records', [
            ('clause', '10.1', 'General', [
                "Each configuration has a configuration record, retained by CRM, against which Clause 9 is verified. "
                "The record identifies a configuration; the arrangement is described in the realization record.",
            ]),
            ('clause', '10.2', 'Content', [
                "The fields of the configuration record are as follows. Evidence states are those of the "
                "[development methodology](development/methodology), and change classes those of the "
                "[change classification](development/configuration).",
                ('table', 'Configuration record fields', ['No.', 'Field', 'Content', 'Basis'],
                 [['1', 'Identifier', 'Assigned by CRM', 'DHLAB-STD-900'],
                  ['2', 'Document revision', 'Revision of this document applied', 'Clause 2'],
                  ['3', 'Environment class', 'OE-A to OE-D or OE-X, with its date and interval', 'DHLAB-STD-410'],
                  ['4', 'OE-X case', 'a) or b), or “not applicable”', '8.6'],
                  ['5', 'Family', 'Designation, or “none selected”', '8.3'],
                  ['6', 'Variant', 'Designation, or “not determined”', '8.5'],
                  ['7', 'Reference revision', 'Of the family, at selection', '5.1'],
                  ['8', 'Principal continuity requirement', 'C0 to C3, with the finding of 8.4', '8.4'],
                  ['9', 'Realization pathway', 'DR, CR or AR; per context or relationship where applicable',
                   'Clause 7'],
                  ['10', 'Substrate designation', 'FS-1, FS-2, FS-3 or FS-X', 'DHLAB-AR-001'],
                  ['11', 'Boundary record', 'Reference', 'DHLAB-STD-210'],
                  ['12', 'Evidence state', 'E0 to E4 or ER, per determination', 'Evidence states'],
                  ['13', 'Suitability', 'Reference to the assessment, or “not determined”', 'DHLAB-MD-017'],
                  ['14', 'Acceptance', 'Reference to the acceptance record, or “not determined”', 'Outside scope'],
                  ['15', 'Maturity', 'RMC[a:c:r], or “not classified”', 'DHLAB-MD-025'],
                  ['16', 'Change class', 'CH-1 to CH-4 or CH-X; more than one where a change crosses classes',
                   'Change classification'],
                  ['17', 'Owner', 'Organizational unit', '—']],
                 [0.07, 0.27, 0.42, 0.24], 'full'),
                ('note', "Evidence states are states, not percentages of completion. A record in which every "
                         "determination is at E2 is not half established; reading the states as percentages prompted "
                         "the 2017 review."),
                ('note', "Field 14 exists so that it can read “not determined”, a blank field recording nothing, "
                         "including that nothing has been determined. It does not bring acceptance within the scope of "
                         "this document."),
            ]),
        ]),
    ],

    # ------------------------------------------------------------------- annexes
    'annexes': [
        ('A', 'normative', 'Parameter definitions', [
            "This annex defines the family-level parameters of Clause 5 and of the [family comparison]"
            "(technology/configurations/compare). Each parameter is defined by the values it can take.",
            ('table', 'Family-level parameters', ['Parameter', 'Definition', 'Values'],
             [['Configuration basis', 'The extent to which the elements and relationships of a configuration are fixed '
                                      'by its reference, the reference being established on that basis',
               'Fixed; Modular; Adaptive; Composite'],
              ['Integration topology', 'The form, as represented in the reference, of the relationships through which '
                                       'elements are integrated', 'Unitary; Extended; Variable; Relational'],
              ['Primary environment', 'The environment class for which the references of a family were established, '
                                      'being the class from which Clause 8 identifies that family as candidate',
               'OE-A; OE-B; OE-C / OE-D; OE-X'],
              ['Continuity profile', 'The continuity levels at which the references of a family are intended to '
                                     'support comparison', 'C0–C1; C1–C2; C1–C3; Context-dependent'],
              ['Realization pathway', 'The pathway or pathways admitted by the references of a family',
               'DR; DR / CR; CR / AR; Generalized'],
              ['Substrate relationship', 'The manner in which the foundational substrate participates in the '
                                         'references of a family, as distinct from the substrate designation of a '
                                         'variant', 'Direct; Conditional; Abstracted; Variable']],
             [0.22, 0.50, 0.28], 'full'),
            ('note', "A value such as Fixed or Variable means what it means for the family to which it is assigned, and "
                     "each family is specified in Clause 5 by its values. This annex is therefore read together with "
                     "Clause 5, and Clause 5 with this annex."),
            ('note', "Variable occurs as a value of two parameters. The two values are unrelated."),
        ]),

        ('B', 'informative', 'Worked selection example', [
            ('clause', 'B.1', 'Situation', [
                "An existing arrangement delivers a signal within a recorded 30 ms against a 40 ms deadline. No change "
                "to its elements is planned. The deadline is expected to fall to 20 ms, with further revisions "
                "anticipated. The arrangement has no configuration record.",
            ]),
            ('clause', 'B.2', 'Step 1', [
                "Structural variability is determined to be limited: the baseline represents the arrangement and the "
                "changes foreseen for it, which are none. Contextual variability is determined to be extended: the "
                "range of deadlines is not represented by the baseline. The class is OE-C. Both determinations are "
                "recorded at E2 (Assessed).",
                ('note', "The planned absence of structural change is a determination about the plan, not a finding "
                         "that the arrangement will not change."),
            ]),
            ('clause', 'B.3', 'Steps 2 to 4', [
                "The candidate family for OE-C is RC-300. The principal continuity requirement, the timing requirement, "
                "is one of significance in use (C3), which lies within the RC-300 profile of C1–C3. RC-310 corresponds "
                "to the situation, with pathway CR and a retained structural baseline. Its substrate designation is "
                "FS-2, and that of the arrangement has not been characterized. The selection is therefore recorded at "
                "family level as RC-300, with RC-310 recorded as provisional.",
            ]),
            ('clause', 'B.4', 'Outcome', [
                "Against the 40 ms deadline the arrangement gives one result, and against 20 ms another. Both are "
                "comparisons under DHLAB-MD-017, and neither forms part of the selection. Whether the arrangement is "
                "suitable for the revised function is not determined here, and whether it would be accepted is outside "
                "the scope of this document. Fields 13 and 14 read “not determined”.",
                ('note', "The example does not indicate whether the arrangement should be changed, whether the deadline "
                         "should be reconsidered, or whether either question has been asked."),
            ]),
        ]),

        ('C', 'informative', 'Questions this document does not answer', [
            "The questions below are frequently brought to this document. Their listing does not indicate that they "
            "have answers.",
            ('clause', 'C.1', 'Which family is best?', [
                "The families are not graded (4.2). This document does not identify which distinction an environment "
                "requires. Clause 8 identifies where to begin.",
            ]),
            ('clause', 'C.2', 'Will the selected reference work, and will it be accepted?', [
                "Selection does not establish suitability (8.7), which is determined under DHLAB-MD-017 against a "
                "reference identified under this document. Acceptance is outside the scope of this document.",
            ]),
            ('clause', 'C.3', 'What are the dimensions of RC-110?', [
                "Dimensions belong to the realization. A reference that specified them would be a realization record.",
            ]),
            ('clause', 'C.4', 'When will RC-330 be assigned?', [
                "This is a matter for the reserved designation register and is not anticipated by this revision (6.3).",
            ]),
            ('clause', 'C.5', 'Is a configuration HAVEN-compliant?', [
                "The statement has no defined meaning under DHLAB-AR-001, and this document does not give it one.",
            ]),
            ('clause', 'C.6', 'What does RC-500 refer to?', [
                "RC-500 is deferred pending considerations not yet reconciled. This document does not identify them, "
                "since to identify them would be to begin reconciling them.",
            ]),
        ]),

        ('D', 'informative', 'Correspondence between revision 2.9 and revision 3.0 clause numbers', [
            "The table gives the revision 3.0 counterpart of each clause of revision 2.9, and the reverse where a "
            "clause has no predecessor. Correspondence of numbering does not imply correspondence of content.",
            ('table', 'Correspondence of clause numbers', ['Rev. 2.9', 'Rev. 3.0', 'Nature of change'],
             [['Introduction', '0.1', 'Divided into subclauses'],
              ['—', '0.2, 0.3', 'New'],
              ['1', '1', 'Exclusions extended'],
              ['2', '2', 'Two references dated'],
              ['3.1', '3.1.1 to 3.1.21', 'Renumbered; pathway terms added'],
              ['3.2', '3.2', 'AR, CR and DR added'],
              ['4', '5', 'Families; moved'],
              ['4.1 to 4.4', '5.2 to 5.5', 'Parameter tables added'],
              ['4.5', '4.3', 'Restated as a principle'],
              ['—', '4.1, 4.2, 4.4', 'New'],
              ['5', '8.2', 'Environment classes; now Step 1'],
              ['5.3', '8.6', 'OE-X selects no family'],
              ['6.1, 6.2', '6.1, 6.2', 'Tables added'],
              ['6.3', '6.3', 'RC-330 corrected to unassigned'],
              ['6.4', '6.4', 'Example added'],
              ['—', '6.5', 'New'],
              ['—', '7', 'New; see NOTE'],
              ['7', '8', 'Restructured'],
              ['7.1', '8.3', 'Formerly Step 1, now Step 2'],
              ['7.2', '8.4', 'Unchanged in substance'],
              ['7.3', '8.7', 'Moved from a NOTE into the text'],
              ['—', '8.5, 8.8', 'New'],
              ['Requirements in 4 to 8', '9', 'Collected and numbered'],
              ['8', '10', 'Table of fields added'],
              ['Annex A (informative)', 'Annex A (normative)', 'Status changed'],
              ['Annex B', 'Annex B', 'OE-B example replaced by OE-C'],
              ['Annex C', '—', 'Withdrawn; see RDR-04'],
              ['—', 'Annex C, Annex D', 'New']],
             [0.30, 0.28, 0.42], 'full'),
            ('note', "In revision 2.9 the realization pathways were designated but not defined, the definition being "
                     "attributed to DHLAB-AR-001, revision 4.1, which attributed it to this document."),
            ('note', "This annex has no counterpart in revision 2.9, and its function in the next revision will be "
                     "performed by an annex giving the correspondence between revision 3.0 and that revision."),
        ]),
    ],

    # -------------------------------------------------------------- bibliography
    'bibliography': [
        "DHLAB-AR-001, revision 4.1, *HAVEN: General Architecture Overview* (retained for records that cite it)",
        "DHLAB-MD-025, *Realization Maturity Classification*",
        "DHLAB-RC-000, revision 1.4, *Null Reference Configuration*",
        "DHLAB-RC-100, DHLAB-RC-200, DHLAB-RC-300 and DHLAB-RC-400, family references, at the reference revisions "
        "given in Clause 5",
        "DHLAB-STD-900, *Documentation framework*",
        "RDR-04, revision 2.4, *Reserved designation register*",
        "DHLAB-IM-019, revision 2.0, *Reconciliation of Preliminary and Subsequent Frameworks*",
        "ISO/IEC/IEEE 42010:2022, *Software, systems and enterprise — Architecture description*",
        "ISO 10007:2017, *Quality management — Guidelines for configuration management*",
        "ISO/IEC Directives, Part 2, *Principles and rules for the structure and drafting of ISO and IEC documents*",
    ],

    # --------------------------------------------------------------------- index
    'index': [
        'acceptance', 'adaptive realization', 'boundary record', 'candidate family', 'combined designation',
        'configuration basis', 'configuration record', 'conformance', 'continuity profile', 'contextual realization',
        'contextual variability', 'designation', 'direct realization', 'environment class', 'evidence state',
        'generalized pathway designation', 'integration topology', 'null reference', 'OE-X',
        'primary environment', 'principal continuity requirement', 'RC-000', 'RC-330', 'realization interval',
        'realization pathway', 'reclassification', 'reference configuration', 'reference family',
        'reference revision', 'reserved designation', 'selection', 'structural variability',
        'substrate relationship', 'suitability', 'unassigned designation', 'variant',
    ],
}
