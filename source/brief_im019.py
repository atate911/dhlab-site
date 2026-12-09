"""DHLAB-IM-019 Reconciliation of Preliminary and Subsequent Frameworks, revision 2.0 (retained memorandum, status U).

Content module for source/briefs.py. Format and canon: internal/technical-briefs.md. A period document of The Data
Haven Lab, written after the 2019 Architectural Reconciliation; it cites nothing issued after 18 November 2020.
"""

DOC = {
    'id': 'IM-019',
    'title': 'Reconciliation of Preliminary and Subsequent Frameworks',
    'subtitle': 'Status of retained records assigned under the preliminary framework following the Architectural '
                'Reconciliation',
    'kind': 'Internal memorandum',
    'rev': '2.0', 'date': '18 November 2020', 'status': 'Retained (U)',
    'supersedes': 'Revision 1.1 (02 March 2020)',
    'owner': 'Office of Institutional Coordination (OIC)',
    'memo': {
        'to': 'Configuration & Records Management (CRM)',
        'from': 'Office of Institutional Coordination (OIC)',
        'copy': 'Systems Architecture (SA); Technical Development (TD); Technical Standards & Continuity (TSC)',
        'subject': 'Status of retained records to which the preliminary and subsequent frameworks assign different '
                   'statuses',
        'file': 'OIC/REC/19-04, in reply to the CRM request of 21 October 2019',
    },
    'abstract': (
        "This memorandum records the determination of the Office of Institutional Coordination on the status of "
        "retained records to which the framework in use before the Architectural Reconciliation of 2019 and the "
        "framework adopted with it assign different statuses. It determines that preliminary status is not evidence "
        "that a record is obsolete, that an earlier record is retained for the part a later determination does not "
        "address, and that a superseded definition may be retained to interpret a superseded record without "
        "reinstating the position it expressed. Revision 2.0 extends the determination to the preliminary and "
        "interim terminology needed to read those records. The memorandum limits reconciliation to the "
        "considerations included in the reconciliation record, refers records assigned no status under either "
        "framework to a memorandum in preparation, and is itself retained with status U pending a review whose scope "
        "has not been determined. It does not amend any reference."),
    'keywords': ['retained record', 'preliminary framework', 'subsequent framework', 'interim usage',
                 'reconciliation record', 'provisional', 'retention for interpretation', 'reinstatement', 'status U'],
    'revisions': [
        ['Rev.', 'Date', 'Description'],
        ['1.0', '2019-12-09', 'Issued. Status of retained records under the preliminary and subsequent frameworks.'],
        ['1.1', '2020-03-02', 'Paragraph 3.2 clarified: the earlier record is retained for the remainder.'],
        ['2.0', '2020-11-18', 'Preliminary and interim terminology reconciled.'],
    ],
    'foreword': [],
    'introduction': [],

    'clauses': [
        ('1', 'Purpose', [
            ('clause', '1.1', None, [
                "This memorandum records the determination of the Office of Institutional Coordination (OIC) on the "
                "status of retained records to which the preliminary framework and the subsequent framework assign "
                "different statuses. It is issued to Configuration & Records Management (CRM), as custodian of the "
                "records concerned, in reply to the request recorded on the file reference above.",
            ]),
            ('clause', '1.2', None, [
                "In this memorandum the *preliminary framework* means the arrangement of record statuses, and of the "
                "terms on which those statuses depend, in use before the Architectural Reconciliation of 2019. The "
                "*subsequent framework* means the arrangement adopted with the reconciliation. *Interim usage* means "
                "the terms used in the records of the review conducted between 2017 and 2019, which belonged to neither "
                "framework and have since been read as belonging to both.",
            ]),
            ('clause', '1.3', None, [
                "For the purposes of this memorandum, the absence of a status under one framework is treated as a "
                "difference of status where the other framework assigns one. The absence of a status under both "
                "frameworks is not treated as an agreement between them (paragraph 6.3).",
            ]),
            ('clause', '1.4', None, [
                "This revision 2.0 replaces revision 1.1. Revision 1.0 addressed the status of records only. This "
                "revision extends the determination to the preliminary and interim terminology required to read the "
                "records whose status is determined (paragraph 4). The determination of paragraph 3 is unchanged in "
                "substance and is restated so that this revision can be read without its predecessors, which are "
                "retained.",
            ]),
        ]),
        ('2', 'Background', [
            ('clause', '2.1', None, [
                "The preliminary framework and the subsequent framework did not assign the same status to certain "
                "retained records. In some cases a record current under the preliminary framework was superseded under "
                "the subsequent framework. In others a record superseded under the preliminary framework was required "
                "to interpret a record that the subsequent framework retained. In others the two frameworks agreed on "
                "the status and disagreed on what the status meant.",
            ]),
            ('clause', '2.2', None, [
                "Reconciliation was requested to establish which of the earlier assignments should continue to apply. "
                "The records themselves were not the subject of the review. No finding recorded in them has been "
                "reviewed, confirmed or withdrawn by this memorandum, and none is to be read as having been.",
            ]),
            ('clause', '2.3', None, [
                "The Architectural Reconciliation did not select one of the positions recorded in the review over the "
                "other. It introduced four separate levels of continuity, C0 to C3, so that statements about "
                "structure, relationships, representation and significance in use could be made without one excluding "
                "another. Records prepared before the reconciliation made a single statement of continuity. Their "
                "status under the subsequent framework depends on which of the four levels the single statement is "
                "read as having addressed, which the records do not say.",
            ]),
        ]),
        ('3', 'Determination', [
            ('clause', '3.1', None, [
                "Preliminary status shall not be treated as evidence that a record is obsolete. A record superseded "
                "under the preliminary framework is superseded for the purpose for which it was superseded, and not "
                "for any other.",
            ]),
            ('clause', '3.2', None, [
                "Where a subsequent determination addresses only part of an earlier record, the earlier record shall "
                "be retained for the remainder. The remainder is identified by the subsequent determination, by what "
                "that determination does not address. It is not identified by this memorandum.",
            ]),
            ('clause', '3.3', None, [
                "A superseded definition may be necessary to interpret a superseded record. Silently applying the "
                "subsequent definition could change the meaning of the original finding. Where a superseded definition "
                "is retained for that purpose, it shall be retained with the record, identified as superseded, and read "
                "in the sense current when the record was prepared. See the [historical terminology "
                "supplement](resources/archive/terminology-history), DHLAB-CTR-002.",
            ]),
            ('clause', '3.4', None, [
                "Retention for interpretation does not reinstate the original position. A position retained because it "
                "had been superseded is retained as superseded, and its retention is not evidence that it was not.",
            ]),
            ('clause', '3.5', None, [
                "Where the two frameworks assign the same status to a record, no determination under this memorandum is "
                "required. The agreement is not a reconciliation and shall not be recorded as one.",
            ]),
            ('clause', '3.6', None, [
                "A determination kept in use while further evidence is being assessed is *provisional*. A provisional "
                "designation in a retained record may remain after the reason for its provisional status has ceased to "
                "apply. It is not thereby confirmed, and it is not thereby withdrawn.",
            ]),
        ]),
        ('4', 'Preliminary and interim terminology', [
            ('clause', '4.1', None, [
                "The preliminary and interim terms most often encountered in records within the scope of this "
                "memorandum are listed in Table 1 with the corresponding subsequent term and the disposition "
                "determined. The table records a correspondence of use. It does not establish that the terms are "
                "equivalent, and a record shall not be amended by substituting one for another.",
                ('table', 'Preliminary, interim and subsequent terms',
                 ['Preliminary', 'Interim usage', 'Subsequent', 'Disposition'], [
                    ['Continuity (a single finding)', 'Intrinsic continuity; contextual continuity',
                     'Continuity at a stated level, C0 to C3', 'Retained for interpretation (3.3)'],
                    ['HAVEN (the common reference record)', 'The HAVEN record', 'HAVEN (the architecture)',
                     'Retained for interpretation; not reinstated (3.4)'],
                    ['Integration state', 'Established; retained', 'Establishment and retention, recorded separately',
                     'Retained for interpretation (3.3)'],
                    ['Implementation completion', 'Complete at stage', 'A level of the single maturity scale; which '
                     'level is not settled', 'Unreconciled (5.3)'],
                    ['Obsolete', 'Superseded', 'Superseded (S) or retained (R)', 'Not inferred from preliminary '
                     'status (3.1)'],
                    ['Provisional designation', 'Provisional', 'Provisional (3.6)', 'Neither confirmed nor '
                     'withdrawn (3.6)'],
                    ['Reserved', 'Reserved; unassigned', 'Reserved and unassigned, recorded separately',
                     'Reservation not inferred from absence of assignment'],
                 ], [0.24, 0.24, 0.27, 0.25], 'col'),
            ]),
            ('clause', '4.2', None, [
                "A record that uses an interim term shall be read in the sense in which the term was used when the "
                "record was prepared. Both positions in the review used the interim terms, often in different senses, "
                "and the sense in a given record is established by the record and not by Table 1.",
                ('note', "“Intrinsic continuity” and “contextual continuity” denote the two positions recorded in the "
                         "review. They are not levels of continuity and do not correspond to any of C0 to C3."),
            ]),
        ]),
        ('5', 'Scope of reconciliation', [
            ('clause', '5.1', None, [
                "Reconciliation is established for those considerations included in the reconciliation record. The "
                "status of a consideration not included in that record is not established by the status of the record "
                "itself.",
            ]),
            ('clause', '5.2', None, [
                "Inclusion of a record within the scope of this memorandum does not establish that every consideration "
                "in the record has been reconciled. A record may be within scope and contain considerations that are "
                "not, and the status assigned to the record does not extend to them.",
            ]),
            ('clause', '5.3', None, [
                "Where Table 1 records a term as unreconciled, the records that depend on it are retained with status "
                "U. Status U records that the frameworks have not been reconciled for that record. It does not record "
                "that they cannot be, and it is not a status of the content of the record.",
            ]),
        ]),
        ('6', 'Subsequent review', [
            ('clause', '6.1', None, [
                "A review of the remaining material requires a determination of which material remains. That "
                "determination cannot be made without a review of the material. OIC has asked CRM to propose an order "
                "in which the two may be undertaken.",
            ]),
            ('clause', '6.2', None, [
                "Until that determination is available, the present memorandum is retained without a determination of "
                "whether its retention remains necessary.",
            ]),
            ('clause', '6.3', None, [
                "Some records were assigned no status under either framework. They are outside the scope of this "
                "memorandum, which determines between assigned statuses. Their classification is to be addressed in "
                "DHLAB-IM-027, a number allocated for the purpose and in preparation at the date of this memorandum. "
                "Refer to [IM-027](resources/archive/im-027) for classification of retained material.",
            ]),
            ('clause', '6.4', None, [
                "This memorandum is a record within its own scope, having been prepared under the subsequent framework "
                "to address the preliminary one. It is assigned status U on issue, and its status will be reconsidered "
                "in the review described in paragraph 6.1.",
            ]),
        ]),
        ('7', 'Institutional designation', [
            ('clause', '7.1', None, [
                "Retained records are held under the singular designation, The Data Haven Lab, which is retained where "
                "the original institutional context is relevant. This memorandum concerns retained records and is "
                "issued under the same designation. No other significance attaches to its use, which does not indicate "
                "that any record has been reassigned to the earlier institution.",
            ]),
        ]),
        ('8', 'Distribution', [
            ('clause', '8.1', None, [
                "Issued to CRM for custody and application. Copies to SA, TD and TSC for information. No action is "
                "required of the units receiving copies, and receipt of a copy is not a determination by the receiving "
                "unit.",
            ]),
            ('clause', '8.2', None, [
                "A copy of this memorandum is a copy to the extent that it is identical to it. Where a copy and the "
                "memorandum differ, the memorandum applies, including where the copy is more recent.",
            ]),
            ('clause', '8.3', None, [
                "This memorandum does not amend any reference.",
            ]),
        ]),
    ],

    'annexes': [
        ('A', 'informative', 'Record categories identified in the request', [
            ('clause', 'A.1', None, [
                "The categories below were identified by CRM in its request. The list is not exhaustive, and it is not "
                "a determination that the categories are exclusive. A record that falls within more than one is "
                "subject to each applicable disposition for the part of the record to which it applies.",
                ('table', 'Record categories and dispositions',
                 ['Record category', 'Preliminary', 'Subsequent', 'Disposition'], [
                    ['Generation 02 records stating that a configuration is “in HAVEN”', 'Current', 'Superseded (S)',
                     'Retained for interpretation (3.3)'],
                    ['Single findings of continuity', 'Current', 'Superseded in part', 'Retained for the remainder '
                     '(3.2)'],
                    ['Review records, 2017 to 2019', 'None', 'Transitional (T)', 'Retained; considerations not '
                     'established (5.1)'],
                    ['Records of provisional designation', 'Provisional', 'None', 'Retained; neither confirmed nor '
                     'withdrawn (3.6)'],
                    ['Records using “implementation completion”', 'Current', 'None', 'Unreconciled (5.3)'],
                    ['Records assigned no status under either framework', 'None', 'None', 'Outside scope (6.3)'],
                 ], [0.34, 0.18, 0.20, 0.28], 'col'),
            ]),
        ]),
    ],

    'bibliography': [
        "Record of the Architectural Reconciliation, 2019",
        "DHLAB-AR-001, *HAVEN: General Architecture Overview*, generation 03, revision in force at the date of this "
        "memorandum",
        "DHLAB-CTR-002, *Historical terminology supplement*",
        "DHLAB-IM-027, number allocated; in preparation at the date of this memorandum",
        "ISO 10007:2017, *Quality management — Guidelines for configuration management*",
    ],
    'index': ['preliminary framework', 'subsequent framework', 'interim usage', 'reconciliation record', 'provisional',
              'status U', 'retained'],
}
