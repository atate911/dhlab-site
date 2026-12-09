"""DHLAB-IM-027 Retrospective Classification of Unclassified Material, revision 1.1 (retained memorandum, status R).

Content module for source/briefs.py. Format and canon: internal/technical-briefs.md. A period document of The Data
Haven Lab; it cites nothing issued after 7 April 2022.
"""

DOC = {
    'id': 'IM-027',
    'title': 'Retrospective Classification of Unclassified Material',
    'subtitle': 'Records never classified, records not yet classified, and records classified as unclassified',
    'kind': 'Internal memorandum',
    'rev': '1.1', 'date': '7 April 2022', 'status': 'Retained (R)',
    'supersedes': 'Revision 1.0 (15 February 2021)',
    'owner': 'Configuration & Records Management (CRM)',
    'memo': {
        'to': 'Record custodians, all organizational units',
        'from': 'Configuration & Records Management (CRM)',
        'copy': 'Office of Institutional Coordination (OIC); Technical Standards & Continuity (TSC)',
        'subject': 'Retrospective classification of records without a classification under the current archive scheme',
        'file': 'CRM/ARC/22-07; refers to DHLAB-IM-019, paragraph 6.3',
    },
    'abstract': (
        "This memorandum establishes how a record without a classification under the current archive scheme is "
        "classified, and how the classification is recorded so that it is not read as evidence of a classification the "
        "record did not have. It addresses the records that DHLAB-IM-019 placed outside its scope because neither the "
        "preliminary nor the subsequent framework had assigned them a status. Revision 1.1 distinguishes records that "
        "are unclassified from records that are not yet classified, a distinction revision 1.0 did not make, and "
        "establishes classification N for records classified as having been unclassified. The original status of a "
        "record is recorded separately from its current classification where it is known, and its omission is "
        "retained where it is not. A classification of a record does not classify the material the record contains. "
        "The memorandum classifies no record; records are classified in the register."),
    'keywords': ['retrospective classification', 'unclassified record', 'not yet classified',
                 'classified as unclassified', 'classification N', 'original status', 'omission', 'archive scheme',
                 'review schedule'],
    'revisions': [
        ['Rev.', 'Date', 'Description'],
        ['1.0', '2021-02-15', 'Issued. Retrospective classification of records without a classification under the '
                              'current archive scheme.'],
        ['1.1', '2022-04-07', 'Unclassified distinguished from not yet classified.'],
    ],
    'foreword': [],
    'introduction': [],

    'clauses': [
        ('1', 'Purpose', [
            ('clause', '1.1', None, [
                "This memorandum establishes how a record that has no classification under the current archive scheme "
                "is to be classified, and how the classification is to be recorded so that it is not read as evidence "
                "of a classification the record did not have.",
            ]),
            ('clause', '1.2', None, [
                "It addresses the records identified in paragraph 6.3 of DHLAB-IM-019, which were assigned no status "
                "under either the preliminary or the subsequent framework and which that memorandum placed outside its "
                "scope. The present memorandum was identified in IM-019 before it was prepared. Its number was "
                "allocated for the purpose, and its scope is the scope IM-019 described for it, except where this "
                "memorandum states otherwise.",
            ]),
            ('clause', '1.3', None, [
                "This revision 1.1 replaces revision 1.0. It distinguishes records that are unclassified from records "
                "that are not yet classified (paragraph 3). Classifications made under revision 1.0 are not withdrawn "
                "by this revision. They are reviewed under paragraph 7.",
            ]),
            ('clause', '1.4', None, [
                "The verbal forms of this memorandum are those of the controlled documents: “shall” for a requirement "
                "and “may” for a permission. “Must” is used in paragraph 2.3 only, for a constraint that follows from "
                "the nature of a record rather than from this memorandum. A classification made later cannot be "
                "evidence of an earlier one, whether or not this memorandum prohibits presenting it as such.",
            ]),
        ]),
        ('2', 'Original record', [
            ('clause', '2.1', None, [
                "Several early records lack a classification under the current archive scheme. Their original "
                "identifiers remain valid. A classification assigned today would describe the record as it is now "
                "interpreted, not necessarily as it was originally understood.",
            ]),
            ('clause', '2.2', None, [
                "The original identifier of a record shall not be altered, extended or suffixed to carry a "
                "classification. A classification is entered in the register against the identifier and does not "
                "become part of it.",
            ]),
            ('clause', '2.3', None, [
                "Where the original status of a record is known, it shall be recorded separately from the current "
                "classification. Where it is unknown, the omission shall be retained. A later classification must not "
                "be presented as evidence that a classification existed earlier.",
            ]),
        ]),
        ('3', 'Unclassified, not yet classified, and classified as unclassified', [
            ('clause', '3.1', None, [
                "Revision 1.0 used “unclassified” both for records that had never been classified and for records that "
                "had not yet been reviewed under it. The two were indistinguishable in the register. A number of "
                "records were classified N on the ground that they had not been classified, when the ground was only "
                "that they had not yet been reviewed.",
            ]),
            ('clause', '3.2', None, [
                "In this revision:",
                ('list', [
                    "a record is *unclassified* if no classification was assigned to it under any scheme when it was "
                    "prepared and none has been assigned since;",
                    "a record is *not yet classified* if it has not been reviewed under this memorandum, whatever its "
                    "original status;",
                    "a record is *classified as unclassified* if it has been reviewed under this memorandum and "
                    "assigned classification N.",
                ], 'alpha'),
            ]),
            ('clause', '3.3', None, [
                "The three conditions are distinct. An unclassified record may also be not yet classified. A record "
                "classified as unclassified is no longer unclassified, since it now has a classification, but it "
                "remains a record that was unclassified, and its classification records that it was. A record may now "
                "be classified as having been unclassified.",
            ]),
            ('clause', '3.4', None, [
                "An unclassified record may be classified as a record for which classification has not been "
                "established. That classification does not establish the classification of the material contained in "
                "the record.",
            ]),
        ]),
        ('4', 'Classification codes', [
            ('clause', '4.1', None, [
                "Classifications are entered in the register using the codes in Table 1. Codes H, S, T, R and U are "
                "those of the current archive scheme. Code N is established by this memorandum for the purpose of "
                "paragraph 3, and is a classification under that scheme for the records to which this memorandum "
                "applies.",
                ('table', 'Classification codes', ['Code', 'Meaning', 'Remark'], [
                    ['H', 'Historical material', 'Retained for its historical content.'],
                    ['S', 'Superseded reference', 'Superseded for the purpose stated in the superseding record.'],
                    ['T', 'Transitional record', 'Prepared between frameworks.'],
                    ['R', 'Retained reference', 'Significance persists outside its period of primary applicability.'],
                    ['U', 'Unreconciled material', 'Frameworks assign different statuses not yet reconciled '
                                                   '(IM-019).'],
                    ['N', 'Classification not established', 'Assigned under this memorandum to a record that was '
                     'unclassified. N describes the record, not the material in it.'],
                    ['None', 'Not yet classified', 'Not a code. Recorded on the review schedule, not in the register '
                                                  '(5.3).'],
                 ], [0.12, 0.33, 0.55], 'col'),
            ]),
            ('clause', '4.2', None, [
                "The original status field takes the entries in Table 2. It is separate from the classification field "
                "and is not a classification.",
                ('table', 'Entries in the original status field', ['Entry', 'Meaning'], [
                    ['A status as originally recorded', 'The status assigned when the record was prepared, in the '
                     'terms then used. Terms other than the current codes are not translated.'],
                    ['None assigned', 'It is known, from the record or a contemporaneous record, that no status was '
                                      'assigned when the record was prepared.'],
                    ['Field left empty', 'The original status is not known. The omission is retained (2.3).'],
                    ['N', 'Not permitted. N is a current classification and describes the record as now '
                          'interpreted.'],
                 ], [0.32, 0.68], 'col'),
                ('note', "An empty field and the entry “none assigned” are distinct and shall not be substituted for "
                         "one another. The first records that nothing is known. The second records that something is "
                         "known, namely that nothing was assigned. A record of absence differs from the absence of a "
                         "record, which is the distinction the retained null designation RC-000 preserves for "
                         "configurations."),
            ]),
        ]),
        ('5', 'Handling instructions', [
            ('clause', '5.1', None, [
                "When a record is reviewed under this memorandum, the custodian shall:",
                ('list', [
                    "leave the original identifier unaltered (2.2);",
                    "enter the current classification in the classification field and, where known, the original "
                    "status in the original status field;",
                    "where the original status is unknown, leave the original status field empty, and enter neither "
                    "“unknown”, “none”, “N”, a dash nor any other mark, each of which is an entry;",
                    "classify a record N only where it was unclassified (3.2 a), and not where it has merely not been "
                    "reviewed;",
                    "not cite a classification as evidence of the status of a record at any date before the "
                    "classification was made;",
                    "not apply the classification of a record to the material contained in it;",
                    "not reclassify a record merely because it has been classified.",
                ], 'num'),
            ]),
            ('clause', '5.2', None, [
                "Where the material contained in a record requires classification, it is classified separately under "
                "the scheme applicable to the material, which this memorandum does not identify.",
            ]),
            ('clause', '5.3', None, [
                "Records not yet reviewed are listed on the review schedule maintained by CRM. They are not entered in "
                "the register until reviewed, since an entry in the register would be a classification.",
            ]),
            ('clause', '5.4', None, [
                "A copy of a record carries the classification of the record only to the extent that the copy is "
                "identical to it. A copy that differs from the record is a separate record, and may be unclassified.",
            ]),
        ]),
        ('6', 'Relationship to other registers', [
            ('clause', '6.1', None, [
                "The [designation register](resources/archive/designations) maintains a corresponding distinction for "
                "unassigned references: an unassigned designation is not necessarily reserved, and reservation is not "
                "to be inferred from the absence of an assignment. In the same way, an unclassified record is not "
                "necessarily historical, retained or unreconciled, and none of these is to be inferred from the "
                "absence of a classification.",
            ]),
            ('clause', '6.2', None, [
                "A record may now be classified as having been unclassified. That does not supply a classification for "
                "its original subject matter. The [revision register](resources/revisions) records current status; "
                "[documentation precedence](resources/precedence) governs use.",
            ]),
        ]),
        ('7', 'Classifications made under revision 1.0', [
            ('clause', '7.1', None, [
                "Records classified N under revision 1.0 shall be reviewed against paragraph 3. Where a record was "
                "unclassified, the classification N stands. Where it was only not yet reviewed, the classification N "
                "is withdrawn and the record is reviewed under paragraph 5.",
            ]),
            ('clause', '7.2', None, [
                "A withdrawn classification is retained in the register history with the date on which it ceased to "
                "apply. The record was, for a period, classified as having been unclassified, and that classification "
                "is itself a record. It is not unclassified by its withdrawal.",
            ]),
            ('clause', '7.3', None, [
                "Where the original status of a record classified N becomes known and shows that a classification was "
                "assigned when the record was prepared, the record was not unclassified. The original status is "
                "entered and the record is reclassified under the current scheme. The classification N is retained in "
                "the register history as in paragraph 7.2.",
            ]),
        ]),
        ('8', 'Distribution and closing', [
            ('clause', '8.1', None, [
                "Issued to all record custodians. Copies to OIC and TSC for information.",
            ]),
            ('clause', '8.2', None, [
                "This memorandum was classified on issue and is not a record to which it applies. Its classification "
                "is recorded in the revision register and is not an instance of the classifications it describes.",
            ]),
            ('clause', '8.3', None, [
                "This memorandum classifies no record. Records are classified in the register.",
            ]),
        ]),
    ],

    'annexes': [
        ('A', 'informative', 'Examples of register entries', [
            ('clause', 'A.1', None, [
                "The entries below illustrate paragraphs 3 to 5. They are examples of form and are not entries in the "
                "register, which they do not classify.",
                ('table', 'Example register entries',
                 ['Record', 'Classification', 'Original status', 'Reading'], [
                    ['Generation 01 configuration record; contemporaneous index shows no status assigned', 'N',
                     'None assigned', 'Unclassified when prepared; now classified as having been unclassified.'],
                    ['Generation 02 review note; no index entry survives', 'N', 'Field left empty',
                     'Original status unknown. N does not state that none was assigned.'],
                    ['Record marked “provisional” when prepared', 'R', 'Provisional',
                     'Original marking entered as recorded and not translated.'],
                    ['Record not yet reached by review', 'Not entered', 'Not entered',
                     'Not yet classified; listed on the review schedule only.'],
                 ], [0.33, 0.16, 0.19, 0.32], 'col'),
            ]),
        ]),
    ],

    'bibliography': [
        "DHLAB-IM-019, revision 2.0, *Reconciliation of Preliminary and Subsequent Frameworks*",
        "DHLAB-RC-000, *Null Reference Configuration*",
        "Reserved designation register",
        "Revision register",
        "DHLAB-STD-900, *Documentation framework*",
        "ISO 10007:2017, *Quality management — Guidelines for configuration management*",
    ],
    'index': ['unclassified', 'not yet classified', 'classified as unclassified', 'original status', 'omission',
              'review schedule', 'register'],
}
