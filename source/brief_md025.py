"""DHLAB-MD-025 Realization Maturity Classification, revision 2.0. Content module for source/briefs.py.

Format and canon: internal/technical-briefs.md.
"""

DOC = {
    'id': 'MD-025',
    'title': 'Realization Maturity Classification',
    'subtitle': 'Independent assessment of architectural, configuration and realization maturity, and the RMC[a:c:r] designation',
    'kind': 'Classification standard',
    'rev': '2.0', 'date': '17 August 2026', 'status': 'Current',
    'supersedes': 'Revision 1.4 (06 May 2024)',
    'owner': 'Technical Development (TD)',
    'abstract': (
        "This document specifies the classification of realization maturity for subjects developed under the HAVEN "
        "architecture. Maturity is determined in three dimensions, architectural, configuration and realization, each "
        "assessed independently against the entry criteria of an eight-level scale running from 0 (Antecedent) to 7 "
        "(Sustained). The levels determined for a subject are expressed together as a designation of the form "
        "RMC[a:c:r]. The document specifies the syntax of the designation, the evidence expected at each level, the "
        "relationship of levels to the evidence states of DHLAB-MD-017 and the records to be kept. It does not "
        "determine an aggregate maturity, which is not independently determined, and it does not treat completeness "
        "as a dimension. Maturity is distinguished from acceptance, which is decided against agreed criteria "
        "elsewhere, and from completion, which is a decision. Revision 2.0 establishes the dimensions as independent "
        "and replaces the single-scale designations of revision 1.4, which are retained as made and are not converted."),
    'keywords': ['realization maturity', 'architectural maturity', 'configuration maturity', 'maturity level',
                 'RMC designation', 'profile', 'uneven profile', 'entry criterion', 'evidence state', 'acceptance',
                 'completeness'],
    'revisions': [
        ['Rev.', 'Date', 'Description'],
        ['1.0', '2016-03-14', 'First issue. Single-scale maturity designation RMC-0 to RMC-7.'],
        ['1.1', '2017-11-20', 'Evidence-state percentages removed from level criteria following the 2017 review.'],
        ['1.2', '2019-10-07', 'Terms aligned with the Architectural Reconciliation. No change to the scale.'],
        ['1.3', '2021-06-28', 'Editorial. “Implementation completion” withdrawn as a synonym of level 6.'],
        ['1.4', '2024-05-06', 'Realization criteria annotated for generation 04. Remark of completeness permitted.'],
        ['2.0', '2026-08-17', 'Independent maturity dimensions established. Designation RMC[a:c:r] introduced; '
                              'aggregate maturity and the remark of completeness withdrawn.'],
    ],

    # ------------------------------------------------------------------------------------------------ foreword
    'foreword': [
        "DHLAB-MD-025 was prepared by Technical Development (TD), checked by Technical Standards & Continuity (TSC) "
        "and approved for issue by the Office of Institutional Coordination (OIC). Its relationship to the other "
        "documents of the set is described in 0.2 and governed by the [documentation framework](resources/precedence).",
        "This revision 2.0 cancels and replaces revision 1.4, which has been technically revised. The main changes are:",
        ('list', [
            "independent maturity dimensions have been established (Clause 4);",
            "the level names of revision 1.4 are retained, and each now applies to every dimension (Clause 5, Annex A);",
            "the designation RMC[a:c:r] replaces the single-scale designation RMC-n, and RMC-n now denotes a level "
            "(Clause 6);",
            "aggregate maturity and the remark of completeness have been withdrawn (4.3, 4.4);",
            "Annex D explains why revision 1.4 designations are not converted.",
        ], 'dash'),
        "Revision 1.4 designations are neither withdrawn nor made current by this revision (10.4). Questions of "
        "interpretation go to TD, which may refer them to the document governing the matter under DHLAB-STD-900. A "
        "question about the scope of this document is a question of that kind.",
    ],

    # ------------------------------------------------------------------------------------------------ introduction
    'introduction': [
        ('clause', '0.1', 'General', [
            "Is the architecture defined? Has a particular arrangement been established? Has it proven itself in the "
            "environment it was meant for? At a given date the three questions can have three different answers. An "
            "architecture can be fully defined before any configuration is chosen, and an arrangement can perform in "
            "service for years while the relationships it depends on have never been written down.",
            "This document records the three answers without combining them. It does not ask how mature the subject "
            "is, because no answer can be derived from the first three (0.3).",
        ]),
        ('clause', '0.2', 'Relationship to other documents', [
            "This document relies on the other documents of the set (Figure 1) for what it does not decide: the "
            "architecture (DHLAB-AR-001), configurations (DHLAB-RC-002), operating contexts (DHLAB-STD-410) and "
            "evidence states (DHLAB-MD-017). Its terms are those of DHLAB-CTR-004, which defines developmental maturity "
            "by reference to this document.",
            ('figure', 'doc_relationships', 'The documentation set and the references between its documents', 'full'),
            "None of them determines the maturity of a subject. Maturity is determined only by assessment under this "
            "document, against entry criteria that refer to the others for their content.",
            ('note', "An arrow in Figure 1 indicates reference, not precedence, which is established under "
                     "DHLAB-STD-900 except where the applicable reference establishes otherwise."),
        ]),
        ('clause', '0.3', 'Why there is no aggregate', [
            "Revision 1.4 assigned a single level to a subject. Its criteria passed from architecture to configuration "
            "to realization in one sequence, so the level reported where the sequence stopped and concealed what lay "
            "beyond it (Annex D).",
            "An aggregate does not solve the problem. The levels are ordered, but their intervals are not equal and "
            "the dimensions share no unit. The mean of RMC[6:4:2] is four, but only the configuration stands at level "
            "4, and the subject as a whole stands nowhere, since it is not assessed as a whole. A weighted aggregate "
            "would need weights, and the right weights depend on the intended use, which is a matter for realization. "
            "The result would be a realization finding presented as a maturity, and it could change with the weights "
            "while the subject did not.",
            "The designation therefore keeps the three levels side by side (4.3). This is not a deferral to a later "
            "revision.",
        ]),
    ],

    # ------------------------------------------------------------------------------------------------ clauses
    'clauses': [
        ('1', 'Scope', [
            "This document specifies the dimensions in which the maturity of a subject is determined, the scale of "
            "levels and their entry criteria, the designation RMC[a:c:r], the assessment of each dimension, and the "
            "records to be kept. It applies to subjects developed under the fourth generation of the HAVEN "
            "architecture, and may be applied to earlier subjects where evidence exists for each dimension. The earlier "
            "word “completion” is not such evidence (see the [historical terminology "
            "supplement](resources/archive/terminology-history)).",
            "This document does not specify:",
            ('list', [
                "acceptance criteria or the acceptance of any output;",
                "the assessment of continuity or the assignment of evidence states (DHLAB-MD-017);",
                "the selection of a configuration (DHLAB-RC-002) or the classification of environments (DHLAB-STD-410);",
                "the completion of any activity, or a date by which any level will be reached;",
                "the maturity of a subject other than in a stated dimension;",
                "whether a profile is satisfactory.",
            ], 'dash'),
            "This document identifies no subject. Subjects are identified in engagement records, which are not "
            "published.",
        ]),
        ('2', 'Normative references', [
            "The following documents are referred to in such a way that some or all of their content constitutes "
            "requirements of this document. For dated references, only the revision cited applies. For undated "
            "references, the latest revision applies.",
            ('list', [
                "DHLAB-AR-001, *HAVEN: General Architecture Overview*",
                "DHLAB-RC-002, *Generalized Reference Configuration*",
                "DHLAB-MD-017:2026, revision 2.1, *Continuity Assessment Methodology*",
                "DHLAB-CTR-004:2026, revision 4.2, *Controlled terminology register*",
                "DHLAB-STD-410, *Operational context classification*",
                "DHLAB-STD-900, *Documentation framework*",
            ], 'dash'),
            ('note', "DHLAB-AR-001 and DHLAB-RC-002 are cited undated because both were under revision at the date of "
                     "this document. A level therefore relies on whichever revision of each is in force at the date "
                     "of assessment, as the assessment record states (10.2)."),
        ]),
        ('3', 'Terms, definitions and abbreviated terms', [
            "For the purposes of this document, the terms and definitions in DHLAB-CTR-004 and the following apply. "
            "Where a term is defined both here and there, the definition here applies within this document, and the "
            "definition there applies to it.",
            ('term', '3.1', 'maturity',
             "extent to which the entry criteria of the levels of a dimension have been satisfied for a subject",
             ["Maturity not qualified by a dimension is not determined in this document (4.3)."],
             "adapted from DHLAB-CTR-004, developmental maturity"),
            ('term', '3.2', 'dimension',
             "aspect of a subject for which maturity is determined independently of every other aspect",
             ["This revision establishes three (4.1)."], None),
            ('term', '3.3', 'architectural maturity',
             "maturity of the record of the relationships that a subject is required to preserve", None, None),
            ('term', '3.4', 'configuration maturity',
             "maturity of the particular representation of architectural relationships selected for a subject",
             None, None),
            ('term', '3.5', 'realization maturity',
             "maturity of the expression of the implemented characteristics of a subject in its intended operating "
             "context", None, None),
            ('term', '3.6', 'level',
             "one of the eight ordered stages, 0 to 7, of the maturity scale as applied to one dimension", None, None),
            ('term', '3.7', 'designation',
             "expression of the levels determined for the three dimensions of a subject, written RMC[a:c:r]",
             ["A designation is not a level and has no level."], None),
            ('term', '3.8', 'profile',
             "the three entries of a designation considered together, without combination", None, None),
            ('term', '3.9', 'uneven profile',
             "profile in which the levels of at least two dimensions differ",
             ["Unevenness is not a deficiency (Annex B)."], None),
            ('term', '3.10', 'convergence',
             "condition of a profile in which the levels of all three dimensions are equal",
             ["Convergence is not an objective, and this document does not recommend it.",
              "The term is unrelated to the Convergence Initiative (2008–2011)."], None),
            ('term', '3.11', 'subject',
             "item of work, identified by reference and revision, whose dimensions are assessed under this document",
             ["A subject has three dimensions whether or not each has been assessed."], None),
            ('term', '3.12', 'completion',
             "decision that the agreed acceptance criteria for an activity have been satisfied", None, "TP-019"),
            ('term', '3.13', 'acceptance',
             "decision, made against stated criteria at a stated revision, that an output may be taken into use for a "
             "stated purpose", None, "adapted from Technical deliverables"),
            ('term', '3.14', 'completeness',
             "extent to which an item contains everything it is required to contain, relative to a stated scope",
             ["Completeness is not a dimension (4.4). It is defined here so that it can be excluded."], None),
            ('term', '3.15', 'evidence state',
             "state of the evidence for a finding, designated E0 to E4 or ER", None, "DHLAB-MD-017"),
            ('abbr', [
                ('AI', 'Applied Integration'),
                ('CRM', 'Configuration & Records Management'),
                ('E0–E4', 'evidence states, Uncharacterized to Established'),
                ('ER', 'evidence state: under reconsideration'),
                ('OE', 'operational environment class'),
                ('RMC', 'realization maturity classification'),
                ('SA', 'Systems Architecture'),
                ('TD', 'Technical Development'),
            ]),
        ]),
        ('4', 'Principles', [
            ('clause', '4.1', 'Three dimensions', [
                "The maturity of a subject is determined in three dimensions: architectural maturity, which concerns "
                "the relationships the subject is required to preserve; configuration maturity, which concerns the "
                "arrangement selected to express them; and realization maturity, which concerns the expression of "
                "that arrangement in its intended operating context.",
                ('note', "The dimensions are ordinarily assessed by SA, TD and AI respectively. The correspondence is "
                         "organizational. A dimension assessed by another unit is the same dimension."),
            ]),
            ('clause', '4.2', 'Independent assessment', [
                "Each dimension is assessed against its own entry criteria. The level of one dimension is not evidence "
                "for another and is not consulted in determining it. Evidence may be shared between dimensions. A level "
                "may not.",
                ('note', "Independence means that no profile is excluded, not that every profile is equally likely. A "
                         "realization standing above its architecture is unusual in new work and common in established "
                         "systems (B.3)."),
            ]),
            ('clause', '4.3', 'Aggregate maturity', [
                "Aggregate maturity: not independently determined.",
                "“Not independently determined” means that no procedure is provided for determining aggregate maturity "
                "other than by determining the three levels, and that the three levels, once determined, do not "
                "determine it either. Its absence from a designation is not an omission and is not recorded as one.",
            ]),
            ('clause', '4.4', 'Completeness', [
                "Completeness is not a dimension. A subject can be complete in every respect its records describe and "
                "stand at level 1 in a dimension whose evidence they do not contain. A subject at level 7 in every "
                "dimension is not thereby complete, since completeness is relative to a scope and this document states "
                "none.",
                ('note', "Revision 1.4 permitted a remark of “complete”. It served as a fourth dimension in some "
                         "records and as an aggregate in others, and has been withdrawn."),
            ]),
            ('clause', '4.5', 'Ordinal character', [
                "The entry criteria of a level include those of every lower level of the same dimension. Levels are "
                "not quantities, and the ratio of a level to 7 is not a proportion of completion. The same misreading "
                "of evidence states prompted the 2017 review.",
            ]),
        ]),
        ('5', 'The maturity scale', [
            "The scale has eight levels, numbered 0 to 7, and every level applies to every dimension. Table 1 gives the "
            "generic entry criteria. The entry criteria in full are normative and are given for each dimension in "
            "Annex A, which applies where the two differ.",
            ('table', 'The maturity scale', ['Level', 'Name', 'Generic entry criterion', 'Evidence expected'], [
                ['0', 'Antecedent', 'The dimension is identified for assessment; no higher criterion is satisfied.',
                 'Assessment record naming subject, revision and dimension'],
                ['1', 'Formulated', 'The intent of the dimension is stated in a reviewable form.',
                 'Statement of intent under revision control'],
                ['2', 'Defined', 'The characteristics concerned are specified with criteria for their assessment.',
                 'Specification citing criteria and their revision'],
                ['3', 'Integrated', 'The characteristics are related to those on which they depend, and the '
                 'relationships recorded.', 'Record of relationships and dependencies'],
                ['4', 'Configured', 'A particular arrangement is established under configuration control.',
                 'Configuration record with identifier and revision'],
                ['5', 'Evaluated', 'The characteristics are evaluated against stated criteria on a recorded basis.',
                 'Evaluation record; findings at E2 or later'],
                ['6', 'Realized', 'The characteristics have performed in the intended operating context.',
                 'Realization record; findings at E3 or later'],
                ['7', 'Sustained', 'The level 6 condition has been maintained across at least one anticipated change.',
                 'Record of the change and reassessment; findings at E4'],
            ], [0.08, 0.15, 0.45, 0.32], 'full'),
            ('clause', '5.1', 'Level names', [
                "The names are retained from revision 1.4, where they formed one sequence. A name now denotes a level "
                "of a dimension and is read with it: configured architectural maturity concerns the architectural "
                "record, not a configuration.",
                ('note', "Integrated (level 3) corresponds to no state of the integration lifecycle, IL-0 to IL-5."),
            ]),
            ('clause', '5.2', 'Level 0', [
                "Level 0 is a finding. It is not the absence of a finding, which is recorded by a dash (6.2). A record "
                "of level 0 differs from the absence of a record.",
            ]),
            ('clause', '5.3', 'Upper limit', [
                "No level above 7 is established. RMC-8 appears in the [reserved designation "
                "register](resources/archive/designations) as “not established”. Its appearance there does not reserve "
                "it.",
            ]),
        ]),
        ('6', 'Designation', [
            ('clause', '6.1', 'Form', [
                "The levels determined for a subject are expressed as a designation:",
                ('eq', 'D = RMC[a : c : r],    a, c, r ∈ {0, 1, 2, 3, 4, 5, 6, 7, –}',
                 "where a, c and r are the levels of architectural, configuration and realization maturity, each "
                 "determined under Clause 7, and a dash (–) indicates a dimension not assessed."),
            ]),
            ('clause', '6.2', 'Syntax', [
                ('list', [
                    "RMC is followed, without a space, by three entries in square brackets separated by colons. The "
                    "spaces in Formula (1) are for legibility only.",
                    "The order of entries is fixed. It is not an order of importance, of development or of precedence.",
                    "Each entry is a digit from 0 to 7 or a dash. A dimension whose criteria for a level are partly "
                    "satisfied stands at the level below.",
                    "A dash is not a level, and in particular is not level 0. RMC[–:–:–] records that an assessment "
                    "was opened and that no dimension was assessed.",
                    "Nothing is appended: no aggregate, remark, evidence state or acceptance status.",
                    "A single level is written RMC-n with its dimension, as in “configuration maturity RMC-4”. RMC-n "
                    "alone has no meaning in this revision.",
                ], 'alpha'),
            ]),
            ('clause', '6.3', 'Examples', [
                ('example', "RMC[6:4:2] records architectural maturity at level 6 (Realized), configuration maturity "
                            "at level 4 (Configured) and realization maturity at level 2 (Defined)."),
                ('example', "RMC[3:–:–] records architectural maturity at level 3. It does not record that the other "
                            "dimensions stand at level 0."),
                ('note', "RMC[6,4,2], RMC[6:4:2]/4 and RMC[6:4:2] complete are not designations."),
            ]),
            ('clause', '6.4', 'Reading an uneven profile', [
                "A designation is read as three statements. RMC[6:4:2] states that the recorded architecture has been "
                "preserved in a realization, that a configuration is under configuration control, and that the "
                "operating context has been characterized. It does not average to four. Level 4 belongs to the "
                "configuration and to no other dimension.",
                ('figure', 'maturity_profile', 'The profile RMC[6:4:2], with three levels side by side and no '
                                               'aggregate', 'col'),
                "The architecture of such a subject may need no further work while its intended use is only beginning. "
                "An uneven profile is not a deficiency (Annex B).",
                ('note', "The equal lengths of the scales in Figure 2 do not indicate equal intervals or a common unit."),
            ]),
            ('clause', '6.5', 'Comparison and equality', [
                "Two designations made under the same revision of this document are compared entry by entry:",
                ('eq', 'D₁ ≤ D₂   ⇔   a₁ ≤ a₂  ∧  c₁ ≤ c₂  ∧  r₁ ≤ r₂',
                 "where neither designation contains a dash. Where neither D₁ ≤ D₂ nor D₂ ≤ D₁ holds, the designations "
                 "are not comparable, and this document provides no further means of comparing them."),
                "Comparison does not establish that one subject is more mature (4.3). RMC[6:4:2] and RMC[2:4:6] are not "
                "comparable. Equal designations do not establish equal characteristics: two subjects at RMC[4:4:4] "
                "satisfy the same entry criteria and need share nothing else.",
                ('note', "A revision 1.4 designation RMC-4 and a level RMC-4 of this revision are written identically "
                         "and mean different things."),
            ]),
        ]),
        ('7', 'Assessment of each dimension', [
            ('clause', '7.1', 'General', [
                "An assessment determines the level of one dimension of a subject at a stated date. The level is the "
                "highest whose entry criteria, and those of every lower level of the same dimension, are satisfied with "
                "evidence. Dimensions may be assessed at different dates; the record states the date of each.",
            ]),
            ('clause', '7.2', 'Architectural maturity', [
                "Architectural maturity is assessed on the architectural record: the relationships the subject is "
                "required to preserve, described in the terms of DHLAB-AR-001 and specified at stated continuity "
                "levels, C0 to C3. The architecture itself is not assessed: it is the relationships, and the record is "
                "their description. Whether they are the right relationships is a question for the requirements and "
                "their origins (RQ-A, RQ-D, RQ-E, RQ-C).",
                ('note', "A relationship that is not recorded is not assessed. The level is correct for the record, and "
                         "the record may be incomplete in a respect this document does not assess (4.4)."),
            ]),
            ('clause', '7.3', 'Configuration maturity', [
                "Configuration maturity is assessed on the arrangement selected to express the relationships, "
                "identified by reference family and variant under DHLAB-RC-002, realization pathway (DR, CR or AR) and "
                "parameters. Where no family has been selected, the absence of a selection is recorded; RC-000 is not "
                "assigned merely because no configuration has been assigned.",
                ('note', "RC-330 is unassigned. A configuration described as RC-330 is not assessed until it has been "
                         "described as something else."),
            ]),
            ('clause', '7.4', 'Realization maturity', [
                "Realization maturity is assessed on the expression of the configuration in its intended operating "
                "context, characterized under DHLAB-STD-410 by a class from OE-A to OE-D or by a record of OE-X. OE-X "
                "is not a fifth class. It satisfies the characterization required at level 2 without implying that a "
                "class has been assigned. A configuration realized in two operating contexts is the subject of two "
                "designations.",
                ('note', "An RQ-C requirement can change while the configuration does not. The level already "
                         "determined remains determined for the requirement then in force."),
            ]),
            ('clause', '7.5', 'Change of subject', [
                "Where the subject changes revision, a new designation is made and the earlier one is retained. The "
                "earlier designation is not lowered, including where its revision is no longer in service. A "
                "designation found to have been made in error is withdrawn and replaced, and both are retained.",
            ]),
        ]),
        ('8', 'Relationship to evidence states and acceptance', [
            ('clause', '8.1', 'Evidence states', [
                "Evidence states (E0 Uncharacterized to E4 Established, and ER Under reconsideration) are assigned under "
                "DHLAB-MD-017. Levels 1 to 4 rely on records at E1 or later; levels 5, 6 and 7 on findings at E2, E3 and "
                "E4 respectively. A state does not confer a level, nor a level a state.",
                ('note', "Neither is a percentage of completion. Level 4 is not four sevenths of anything."),
            ]),
            ('clause', '8.2', 'Evidence under reconsideration', [
                "Where a finding relied upon enters ER, the level is not lowered. The record is annotated, and the "
                "level is not cited for any purpose to which the reconsideration relates until the finding leaves ER. "
                "A designation cited without its record is cited without its annotations, and therefore incompletely.",
            ]),
            ('clause', '8.3', 'Maturity and acceptance', [
                "Maturity is not acceptance. Acceptance is decided against agreed criteria, as described in [Technical "
                "deliverables](development/deliverables), which distinguishes acceptance of an architectural record, of "
                "a configuration and of its use. A designation is evidence on which acceptance may rely where the "
                "criteria refer to it. A subject may be accepted at any profile, and may fail acceptance at RMC[7:7:7]. "
                "Where acceptance criteria state a level, the level does not thereby become an acceptance.",
            ]),
            ('clause', '8.4', 'Maturity and completion', [
                "Completion is a decision that agreed acceptance criteria have been satisfied (see [the problem of "
                "defining technical completion](perspectives/technical-completion)). A profile describes where "
                "development stands at the date of assessment. It does not predict a date of completion, a date at "
                "which any level will be reached, or whether one will be.",
            ]),
        ]),
        ('9', 'Requirements', [
            "Conformity of a record to these requirements does not establish that its levels are correct.",
            ('req', 'MD25-R-001', "A designation shall state a level or a dash for each dimension, in the order "
                                  "architectural, configuration, realization.", 'Inspection'),
            ('req', 'MD25-R-002', "Each level shall be determined against the entry criteria of Annex A for its "
                                  "dimension, without reference to the level of any other dimension.", 'Review of record'),
            ('req', 'MD25-R-003', "A level shall be assigned only where the entry criteria of that level and of every "
                                  "lower level of the same dimension are satisfied with evidence.", 'Review of record'),
            ('req', 'MD25-R-004', "No aggregate, mean, minimum or other single value derived from a designation shall be "
                                  "reported as the maturity of a subject.", 'Inspection'),
            ('req', 'MD25-R-005', "A dimension not assessed shall be recorded with a dash and not as level 0.",
             'Inspection'),
            ('req', 'MD25-R-006', "Each designation shall be recorded with the subject and its revision, the revision of "
                                  "this document and the date of assessment of each dimension.", 'Inspection'),
            ('req', 'MD25-R-007', "Findings relied upon for levels 5 to 7 shall be in the evidence state required by "
                                  "Annex A at the date of assessment.", 'Review of record'),
            ('req', 'MD25-R-008', "Where a finding relied upon enters ER, the record shall be annotated and the level "
                                  "shall not be cited for any purpose to which the reconsideration relates.",
             'Review of record'),
            ('req', 'MD25-R-009', "A designation shall not be presented as an acceptance.", 'Inspection'),
            ('req', 'MD25-R-010', "Completeness shall not be recorded as a dimension, a level or a remark.",
             'Inspection'),
            ('req', 'MD25-R-011', "A revision 1.4 designation shall not be converted; it shall be retained as made and "
                                  "identified by revision.", 'Review of record'),
            ('req', 'MD25-R-012', "Designations made under different revisions shall not be compared; others should be "
                                  "compared only as in 6.5.", 'Analysis'),
            ('req', 'MD25-R-013', "No level above 7 shall be assigned.", 'Inspection'),
            ('req', 'MD25-R-014', "An assessor may record that a criterion of a higher level is satisfied without "
                                  "assigning that level; such a record shall not be cited as the level.",
             'Review of record'),
        ]),
        ('10', 'Records', [
            ('clause', '10.1', None, [
                "Each assessment is recorded and held by Configuration & Records Management (CRM) for as long as any "
                "record citing the designation is retained, and thereafter under the archive scheme.",
            ]),
            ('clause', '10.2', None, [
                "The record states the subject and revision; the designation; for each dimension, the level or that it "
                "was not assessed, with date and assessing unit; the criteria and evidence relied upon, with evidence "
                "states; the revisions of the documents then in force; and any annotations under 8.2.",
            ]),
            ('clause', '10.3', None, [
                "Where a dimension was not assessed, the record says so. The absence of an assessment record does not "
                "establish that no assessment was made, or that one was.",
            ]),
            ('clause', '10.4', None, [
                "Revision 1.4 designations, and remarks of completeness made with them, are retained as made and "
                "identified by revision. A designation under this revision for the same subject is made by assessing "
                "each dimension under Clause 7 and is recorded beside the earlier one.",
            ]),
        ]),
    ],

    # ------------------------------------------------------------------------------------------------ annexes
    'annexes': [
        ('A', 'normative', 'Level entry criteria in full', [
            "The criteria in Table 2 are cumulative down a column and independent across the columns (4.2). An evidence "
            "state stated in a cell applies to the findings relied upon for that cell.",
            ('table', 'Entry criteria by level and dimension',
             ['Level', 'Architectural maturity', 'Configuration maturity', 'Realization maturity'], [
                ['0 Antecedent', 'The architectural record, or its absence, is identified for assessment.',
                 'The configuration is identified for assessment. None need exist.',
                 'The intended operating context is identified for assessment.'],
                ['1 Formulated', 'The relationships to be preserved are stated in a reviewable form, without criteria.',
                 'An intended arrangement is stated and a reference family proposed.',
                 'The intended use and context are stated, with known RQ-C requirements.'],
                ['2 Defined', 'The relationships are specified with criteria at stated continuity levels, C0 to C3.',
                 'Family, variant, parameters and pathway are specified under DHLAB-RC-002.',
                 'The context is characterized by a class or OE-X; criteria for use stated.'],
                ['3 Integrated', 'The relationships are recorded with their dependencies, each reviewed.', 'Relationships between its elements are established and recorded.',
                 'Relationships with the receiving environment, and its retained dependencies, are recorded.'],
                ['4 Configured', 'A configuration expressing it is identified; the record is controlled.', 'It is under configuration control with identifier and baseline.', 'It is established in the recorded configuration, parameters as set.'],
                ['5 Evaluated', 'Evaluated in at least one configuration; findings at E2 or later.', 'Evaluated on a recorded basis; findings at E2 or later.',
                 'Evaluated in its operating context; findings at E2 or later.'],
                ['6 Realized', 'Preserved in a realization without amendment; findings at E3 or later.', 'Has performed in its operating context; findings at E3 or later.', 'Has performed its intended use for the stated period; findings at E3 or later.'],
                ['7 Sustained', 'Preserved across a change of configuration; findings at E4.',
                 'Maintained across a change of the kind it was selected for; findings at E4.',
                 'Maintained across a change of context or requirement; findings at E4.'],
             ], [0.13, 0.29, 0.29, 0.29], 'full'),
            ('clause', 'A.1', None, [
                "Architectural levels 4 to 7 refer to configurations and realizations because the record is assessed "
                "through what expresses it. The levels of the other dimensions are not consulted.",
            ]),
            ('clause', 'A.2', None, [
                "A configuration not under configuration control stands at level 3 at most, however long it has been in "
                "use.",
            ]),
            ('clause', 'A.3', None, [
                "Where the criteria of a subject state no period, realization level 6 is not assigned. Where no change "
                "of operating context or requirement has occurred, level 7 is not assigned, however long the "
                "realization has performed. Sustained means sustained across a change, not sustained for a time.",
            ]),
        ]),
        ('B', 'informative', 'Reading an uneven profile', [
            ('clause', 'B.1', 'General', [
                "Of the 512 designations possible without a dash, 504 are uneven. This annex contains no requirement "
                "and does not establish what a profile ought to be.",
            ]),
            ('clause', 'B.2', 'RMC[6:4:2]', [
                "The profile describes an architecture that may need no further work, a configuration ready for "
                "evaluation and a use only beginning. It does not describe a subject that is half developed, or "
                "developed to any other extent.",
            ]),
            ('clause', 'B.3', 'An established system', [
                "A pumping station fitted a faster, more accurate pressure transmitter with the same 4–20 mA output and "
                "range. Within a week the control valve it fed was hunting. Nothing was broken. The old transmitter had "
                "filtered the measurement over roughly one second, the controller had been tuned around the filtered "
                "signal, and the relationship had never been written down (see [HAVEN in "
                "practice](applications/in-practice)).",
                "Before the replacement the station could have been designated RMC[1:4:6]: years of performance in "
                "service (level 6, not 7, since no change had been assessed), drawings under configuration control "
                "(level 4), and an architectural record stating the purpose of the loop and no relationship (level 1). "
                "The drawings were complete. The omission was from the architectural record, and completeness is not a "
                "dimension.",
                "The replacement was a new revision, and so a new subject (7.5), designated perhaps RMC[1:4:4]. The "
                "earlier RMC[1:4:6] is retained and not lowered. The remedy, a damping setting, was a further revision. "
                "With the relationship recorded and reviewed, its architectural entry could reach level 3, giving "
                "RMC[3:4:5]: an architectural level higher than any before it, reached through an event in which nothing "
                "failed.",
                ('note', "These designations are illustrative. They are the levels the station's records would support "
                         "if read against Annex A."),
            ]),
            ('clause', 'B.4', 'What an uneven profile does not indicate', [
                ('list', [
                    "an imbalance to be corrected, or the dimension in which effort is next required;",
                    "a risk, which is not assessed under this document;",
                    "a deficiency in the lowest dimension, which may stand where its acceptance criteria require;",
                    "that a converged profile would be preferable.",
                ], 'dash'),
            ]),
        ]),
        ('C', 'informative', 'Questions this document does not answer', [
            ('clause', 'C.1', None, ["Each question below is listed with the place where it is addressed, including "
                                     "where it is addressed by being placed outside the scope."]),
            ('clause', 'C.2', None, ["*How mature is the subject?* Not determined (4.3)."]),
            ('clause', 'C.3', None, ["*When will it be complete?* Completion is a decision outside the scope (Clause 1), "
                                     "and a profile predicts no date (8.4)."]),
            ('clause', 'C.4', None, ["*Is RMC[6:4:2] a good result?* That depends on the acceptance criteria that apply "
                                     "(8.3)."]),
            ('clause', 'C.5', None, ["*Which dimension matters most?* None, in this document (6.2)."]),
            ('clause', 'C.6', None, ["*What level is required for acceptance?* The level the acceptance criteria state, "
                                     "if any. This document states none."]),
            ('clause', 'C.7', None, ["*Is HAVEN mature?* DHLAB-AR-001 refers this question to this document, which "
                                     "identifies no subject (Clause 1) and does not assess an architecture (7.2)."]),
            ('clause', 'C.8', None, ["*Why three dimensions and not four?* A fourth would be a further question, which "
                                     "a later revision may ask. Whether one will is not determined by this revision."]),
            ('clause', 'C.9', None, ["*Is completeness the fourth?* No (4.4)."]),
        ]),
        ('D', 'informative', 'Mapping from revision 1.4 single-scale designations', [
            ('clause', 'D.1', 'Revision 1.4', [
                "Revision 1.4 assigned one level, RMC-n, to a subject as a whole. Its criteria formed one sequence: "
                "levels 0 to 2 addressed the architecture, 3 and 4 the configuration, and 5 to 7 the realization. The "
                "level assigned was the highest whose criterion, and every lower one, was satisfied.",
            ]),
            ('clause', 'D.2', 'Reading forward', [
                "Taking each revision 1.4 criterion to match the same level in the dimension the sequence assigned it "
                "to, each designation yields exactly one revision 1.4 level (Table 3). The reading establishes no "
                "aggregate (4.3) and produces no revision 1.4 designation, since no revision 1.4 assessment is made.",
                ('table', 'Designations of this revision read against the revision 1.4 sequence',
                 ['Designation', 'Rev. 1.4', 'Reason'], [
                    ['RMC[6:4:2]', 'RMC-4', 'Realization below 5 stops the sequence.'],
                    ['RMC[2:4:4]', 'RMC-4', 'As above; four levels of architecture are not shown.'],
                    ['RMC[2:2:6]', 'RMC-2', 'Configuration below 3 stops it; realization at 6 is not shown.'],
                    ['RMC[1:4:6]', 'RMC-1', 'The station of B.3; years in service are not shown.'],
                    ['RMC[7:7:7]', 'RMC-7', 'Every criterion of the sequence is satisfied.'],
                 ], [0.26, 0.18, 0.56], 'col'),
            ]),
            ('clause', 'D.3', 'Why the reading cannot be made in reverse', [
                "The sequence reads eight of the twenty-four entry criteria of this revision and is silent on the other "
                "sixteen, so many designations yield the same revision 1.4 level (Table 4).",
                ('table', 'Designations of this revision consistent with each revision 1.4 level',
                 ['Rev. 1.4', 'Entries consistent with it', 'Count'], [
                    ['RMC-0', 'a = 0; c, r any', '64'],
                    ['RMC-1', 'a = 1; c, r any', '64'],
                    ['RMC-2', 'a ≥ 2; c ≤ 2; r any', '144'],
                    ['RMC-3', 'a ≥ 2; c = 3; r any', '48'],
                    ['RMC-4', 'a ≥ 2; c ≥ 4; r ≤ 4', '120'],
                    ['RMC-5', 'a ≥ 2; c ≥ 4; r = 5', '24'],
                    ['RMC-6', 'a ≥ 2; c ≥ 4; r = 6', '24'],
                    ['RMC-7', 'a ≥ 2; c ≥ 4; r = 7', '24'],
                    ['Total', '—', '512'],
                 ], [0.24, 0.54, 0.22], 'col'),
                "RMC-4 under revision 1.4 is consistent with 120 designations, differing by up to five levels in "
                "architecture and four in realization. The revision 1.4 record does not say which, and cannot, since "
                "revision 1.4 did not ask.",
            ]),
            ('clause', 'D.4', 'Disposition', [
                "A revision 1.4 designation is therefore not converted (MD25-R-011). The evidence on which it relied may "
                "be relied upon again. The designation itself is not evidence for any level of this revision.",
                ('note', "The correspondence assumed in D.2 is itself an approximation, since revision 1.4 criteria were "
                         "not written by dimension. Table 4 assumes every designation possible, not equally likely."),
            ]),
        ]),
    ],

    # ------------------------------------------------------------------------------------------------ back matter
    'bibliography': [
        "ISO/IEC Directives, Part 2, *Principles and rules for the structure and drafting of ISO and IEC documents*",
        "ISO/IEC/IEEE 15288:2023, *Systems and software engineering — System life cycle processes*",
        "ISO/IEC/IEEE 42010:2022, *Software, systems and enterprise — Architecture description*",
        "ISO 10007:2017, *Quality management — Guidelines for configuration management*",
        "DHLAB-MD-025, revision 1.4, *Realization Maturity Classification*. Superseded; retained for records that "
        "cite it",
        "DHLAB-CTR-002, *Historical terminology supplement*. Retained reference",
        "DHLAB-IM-019, revision 2.0, *Reconciliation of Preliminary and Subsequent Frameworks*. Retained memorandum",
        "DHLAB-IM-027, revision 1.1, *Retrospective Classification of Unclassified Material*. Retained memorandum",
        "RDR-04, revision 2.4, *Reserved designation register*",
        "TP-019, *The problem of defining technical completion*. Technical perspective",
        "[Technical deliverables](development/deliverables). Development reference",
        "[HAVEN in practice](applications/in-practice). Application description",
    ],
    'index': [
        'architectural maturity', 'configuration maturity', 'realization maturity', 'aggregate maturity',
        'architectural record', 'designation', 'uneven profile', 'convergence', 'completeness', 'completion',
        'acceptance', 'entry criteria', 'evidence state', 'configuration control', 'operating context',
        'revision 1.4', 'Antecedent', 'dash', 'RMC-8', 'RC-000', 'OE-X', 'ER',
    ],
}
