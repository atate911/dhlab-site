"""Late material for the publications: notes, examples and rows that sit deep in each document.

Kept apart from the content modules so that the long reading order is visible in one place. Everything here is
placed in the second half of a document (late clauses, annexes, the bibliography), where only a reader who has
come a long way will meet it. Each statement must be defensible as written: true under the document's own
definitions, accurate where it cites a real publication, and in the documents' register. Citations of real
publications give the title, venue and date exactly; no author is named (house rule), although a principle may be
named after its originator where the name is the term of art, as Simpson's paradox already is.

addenda(doc) edits a deep copy in place; brief_charts.augment() calls it before adding charts, so the statistical
summary annex counts this material too.
"""
from brief_charts import _locate, append_to, insert_after, rows_of


def _top(doc, num):
    return next(items for n, _, items in doc['clauses'] if n == num)


def _annex(doc, letter):
    return next(items for a, _, _, items in doc['annexes'] if a == letter)


def _starts(prefix):
    return lambda b: isinstance(b, str) and b.startswith(prefix)


def _note_starts(prefix):
    return lambda b: isinstance(b, tuple) and b[0] == 'note' and b[1].startswith(prefix)


# ----------------------------------------------------------------------------------------------- AR-001
def ar001(d):
    insert_after(d, _note_starts('The example does not establish'),
                 ('example', 'A relationship can be expressed over a substrate chosen for reasons other than its '
                  'capacity. RFC 1149 specifies the carriage of datagrams by birds that return to a fixed location, '
                  'the datagram being printed before carriage. The relationship is characterized at C1 in the same '
                  'terms as one carried over copper. Printing makes the substrate mediated (FS-2), and the '
                  'remaining difference, chiefly latency, is a property of the realization.'))

    insert_after(d, _starts('When a sender reports Fahrenheit'),
                 ('note', 'The layers are numbered from the substrate upward, as in network reference models, the '
                  'best known of which has seven layers. HAVEN has five, and they do not correspond to the layers of '
                  'any network model. Matters that network practice informally assigns to a layer above the '
                  'application are characterized in this document at C3, significance in use (7.1).'),
                 ('note', 'A sixth layer was proposed during the preparation of generation 04 and was not adopted. '
                  'It is always possible to add another level of indirection (RFC 1925, truth 6a). The observation '
                  'is recorded as the reason for not adding one.'))

    insert_after(d, _starts('A common representation can facilitate'),
                 ('note', 'Implementations of network protocols have long been advised to be conservative in what '
                  'they send and liberal in what they accept (RFC 793). Two parties that each accept liberally can '
                  'exchange messages for years about a matter neither has specified. The exchange is compatible at '
                  'every interface and records no agreement.'),
                 ('note', 'The architecture does not assume that a network is reliable, that latency is zero, that '
                  'bandwidth is infinite, that a network is secure, that its topology does not change, that it has '
                  'one administrator, that transport costs nothing or that it is homogeneous. It makes these '
                  'assumptions of the documentation set alone, which has one controlled copy and one custodian. '
                  'Copies of it are transported; the controlled copy is not.'))

    insert_after(d, _starts('The expression specifies the form of evaluation'),
                 ('note', 'The weights used in an evaluation are recorded in the evaluation record and are not '
                  'disclosed to the arrangement under evaluation. A measure that becomes a target ceases to measure '
                  'what it measured, an effect first described in monetary economics (see Bibliography). '
                  'Arrangements are not known to read evaluation records. The precaution is retained in case.'))

    append_to(d, '11.4',
              'No arrangement has been found to be inconsistent with the architecture. This follows from Clause 4, '
              'under which the architecture constrains descriptions and not arrangements, and it is not evidence '
              'that the architecture is correct.',
              ('note', 'A statement with which every possible arrangement is consistent is not falsifiable in the '
               'sense of *The Logic of Scientific Discovery* (see Bibliography). The architecture is accordingly '
               'offered as a reference and not as a theory, and no observation in this document is offered in its '
               'support.'))

    append_to(d, '12.1',
              ('note', 'A complex system that works is invariably found to have evolved from a simple system that '
               'worked (*Systemantics*, see Bibliography). Each generation of HAVEN was developed from the one '
               'before it. The observation is not offered in support of the architecture, which is a description '
               '(Clause 1) and is not claimed to work (Annex B).'),
              ('note', 'An architecture tends to reproduce the communication structure of the organization that '
               'designs it (*Datamation*, April 1968). Generation 04 was designed by three technical domains and '
               'two supporting functions, and has five layers. The Office of Institutional Coordination, which '
               'handles matters that cross the boundaries between domains, corresponds to the interfaces. The '
               'correspondence was noticed after the layers were fixed and is not a requirement.'))

    head, rows = rows_of(d, 'Questions and where they are addressed')
    i = next(k for k, r in enumerate(rows) if r[0] == 'Which reference family is best?')
    rows[i:i] = [
        ['Does HAVEN work?', 'The question applies to arrangements (Clause 4). The architecture is a description and '
                             'is not claimed to work (Clause 1).'],
        ['Has HAVEN ever failed?', 'No failure of HAVEN has been recorded. No arrangement has been found '
                                   'inconsistent with the architecture, and none could be (11.4).'],
        ['Is HAVEN hosted in the cloud?', 'Hosting is a property of a realization. The operator of a substrate '
                                          'is recorded in the realization record (3.1.8).'],
        ['Does HAVEN use artificial intelligence?', 'An element that infers is characterized at C0 to C3 like any other '
                                                    'element (7.1), whatever it is called. No part of the '
                                                    'architecture infers.'],
        ['Is HAVEN a blockchain?', 'Records are retained, are not edited, and each revision refers to the one '
                                   'before it (DHLAB-STD-900). On this basis the records have been described '
                                   'as a blockchain. They are a register.'],
    ]

    lst = _annex(d, 'C')[0][1]
    last = lst.pop()
    lst.append('C.8  Whether an arrangement needs an architecture: the requirements recorded for that arrangement. '
               'No recorded requirement has stated it.')
    lst.append(last.replace('C.8  ', 'C.9  ', 1))

    d['bibliography'] += [
        'RFC 793, *Transmission Control Protocol*, September 1981.',
        'RFC 1149, *A Standard for the Transmission of IP Datagrams on Avian Carriers*, 1 April 1990.',
        'RFC 1925, *The Twelve Networking Truths*, 1 April 1996.',
        '“How Do Committees Invent?”, *Datamation*, vol. 14, no. 4, April 1968.',
        '“Problems of Monetary Management: The U.K. Experience”, *Papers in Monetary Economics*, Reserve Bank of '
        'Australia, 1975.',
        '*Systemantics: How Systems Work and Especially How They Fail*, 1975.',
        '*The Logic of Scientific Discovery*, Hutchinson, 1959.',
    ]


# ----------------------------------------------------------------------------------------------- RC-002
def rc002(d):
    append_to(d, '6.4',
              ('note', 'In the records held by CRM, RC-000 is the designation most often recorded. A determination '
               'that configuration-specific representation is unnecessary is the most frequent determination made '
               'under this document, and RC-000 is the only designation that does not require a family to be '
               'selected.'))

    append_to(d, '7.2',
              ('note', 'A realization demonstrated on the substrate of the unit that realized it has been '
               'demonstrated on that substrate. It has not been demonstrated on any other (8.7). The record states '
               'the substrate for this reason, and the field is the one most often left blank (10.2).'))

    append_to(d, '8.8',
              'An environment may be reclassified, and a reference selected again, as often as the evidence '
              'requires. Selection repeated until it agrees with a reference preferred in advance is not prohibited '
              'by this document. It is not selection, which begins from the environment class (8.1).')

    insert_after(d, _starts('Each requirement is stated with its method of verification'),
                 ('note', 'The verbal forms in this document follow the ISO/IEC Directives, Part 2, under which they '
                  'are written in lowercase. Readers accustomed to RFC 2119 should note that RFC 8174 gives the same '
                  'words their ordinary English meaning where they are not written in capitals. A requirement in '
                  'this document is a requirement under the Directives and a sentence under RFC 8174. This document '
                  'does not determine which convention its reader applies.'))

    append_to(d, '10.2',
              ('note', 'A copy of a configuration record that has not been restored and compared with the record has '
               'not been shown to be a backup, and is recorded as a copy. A copy that has been restored and found '
               'identical is the record, and the record from which it was made becomes a copy.'))

    items = _annex(d, 'C')
    items += [
        ('clause', 'C.7', 'Can RC-200 be upgraded to RC-300?',
         ['The families are not graded (4.2), and no family is an upgrade of another. A change of family is a '
          'selection made again (8.8). The number in a designation is an identifier and not a version (6.1).']),
        ('clause', 'C.8', 'Is RC-400 four times RC-100?',
         ['No. Designations are identifiers (6.1), and arithmetic on them is not defined. RC-000 is not nothing '
          '(6.4), and RC-330, which lies midway between two assigned designations, is not their mean (6.3).']),
    ]

    d['bibliography'] += [
        'RFC 2119, *Key words for use in RFCs to Indicate Requirement Levels*, March 1997.',
        'RFC 8174, *Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words*, May 2017.',
    ]


# ----------------------------------------------------------------------------------------------- MD-017
def md017(d):
    append_to(d, '4.1',
              ('note', 'An assessment adds a record and is not intended to change anything else. Where the boundary '
               '(6.2) includes the records of the arrangement, the arrangement cannot be assessed without being '
               'changed, and the change is recorded in the record that caused it. The finding concerns the '
               'arrangement as it stood before the record was added.'))

    append_to(d, '4.3',
              ('example', 'An arrangement returned to service by interrupting and restoring its supply undergoes two '
               'transitions, and each is assessed. Where both are found unchanged at all four levels, the record '
               'shows that nothing changed, twice. The method gives no finding that the arrangement is now '
               'working (9.4).'))

    append_to(d, '4.4',
              ('note', 'Where an arrangement behaves as its design specifies and not as its users expect, the finding '
               'is made at C3. It is not recorded as a defect, since no requirement was unmet, and it is not '
               'recorded as a success. Some practice records the disposition as “works as designed”. Under this '
               'document it is recorded as a finding.'))

    append_to(d, '6.2',
              ('note', 'A finding is not more precise than the resolution at which it was made. A finding stated to '
               'more significant figures than its resolution supports records the precision of the assessor and '
               'not that of the assessment.'))

    append_to(d, '7.1',
              ('note', 'Adding assessors to an assessment in progress does not shorten it. Each additional assessor '
               'requires the basis of comparison to be stated again (6.1), which is the longest step. The effect '
               'was described for software projects in *The Mythical Man-Month* (see Bibliography).'))

    append_to(d, '11.1',
              'Responsibilities for the assessment record are assigned as follows.',
              ('table', 'Responsibilities for the assessment record', ['Role', 'Unit'],
               [['Responsible', 'CRM'], ['Accountable', 'CRM'], ['Consulted', 'CRM'], ['Informed', 'CRM']],
               [0.5, 0.5], 'col'),
              ('note', 'The assignment is complete. That one unit holds all four roles does not reduce the number of '
               'roles. CRM consults CRM before acting on the record, and the consultation is recorded.'))

    append_to(d, '11.3',
              ('note', 'The number of records retained under this document does not decrease. This is a requirement '
               'and not a law of nature, although it has so far been observed as reliably.'))

    head, rows = rows_of(d, 'Questions referred to other documents')
    rows += [
        ['How long does an assessment take?', 'The procedure (Clause 7). Assessments have taken longer than '
                                              'estimated, including where the estimate allowed for this.'],
        ['Can the assessment be automated?', 'Any step may be performed by any means that produces the record '
                                             '(11.2). The statement of purpose (6.2) has not yet been produced by '
                                             'other means.'],
        ['What is the pass mark?', 'Findings are not scores (9.4).'],
    ]

    _annex(d, 'D').append(
        'This document was assessed under revision 2.0 when it changed to revision 2.1, with the boundary drawn at '
        'the document. It was found unchanged at C0, C1 and C3 and changed at C2. The finding at C3 records that '
        'the document is needed for whatever it was needed for before.')

    d['bibliography'] += ['*The Mythical Man-Month: Essays on Software Engineering*, Addison-Wesley, 1975.']


# ----------------------------------------------------------------------------------------------- MD-025
def md025(d):
    append_to(d, '4.5',
              ('note', 'The scale is not a technology readiness scale, from which it differs in having eight levels '
               'rather than nine and three dimensions rather than one. Level 7 does not indicate readiness for '
               'anything in particular.'))

    append_to(d, '5.3',
              ('note', 'A subject at level 7 has maintained the level 6 condition across one anticipated change. No '
               'level records that it will remain sustained. That would be a prediction concerning the second law '
               'of thermodynamics, which is outside the scope of this document (Clause 1).'),
              ('note', 'A subject is at the highest level whose criteria it satisfies (7.1), and therefore remains '
               'below the first level whose criteria it does not. Every subject below level 7 is at the level '
               'beneath the one it has not reached, an effect described for organizations in *The Peter '
               'Principle* (see Bibliography).'))

    append_to(d, '6.5',
              ('note', 'RMC[7:7:7] has not been recorded for any subject. It is not an aim of this document (B.4).'))

    append_to(d, '7.2',
              ('example', 'The documentation set of which this document is part has been taken as a subject once. '
               'Its architecture was not assessed, no architecture being assessed under this document, its configuration was found to be under configuration '
               'control (level 4), and documentation is not realized in an operating context. It was designated '
               'RMC[–:4:–], and the designation is retained.'))

    append_to(d, '8.3',
              ('note', 'Maturity levels are not performance indicators. An organization that reports the mean level '
               'of its subjects reports a quantity this document does not define (4.3, 4.5), and the quantity can '
               'be expected to rise once it is reported.'))

    _annex(d, 'C').append(
        ('clause', 'C.10', None,
         ['*Is this document mature?* It identifies no subject (Clause 1). The documentation set of which it is part '
          'has been designated once (7.2).']))

    d['bibliography'] += ['*The Peter Principle: Why Things Always Go Wrong*, William Morrow, 1969.']


# ----------------------------------------------------------------------------------------------- memoranda
def im019(d):
    _top(d, '6').extend([
        ('clause', '6.5', None,
         ['The review that produced this memorandum was concluded at its fourth meeting, which determined that the '
          'first three had been sufficient. The fourth meeting is recorded so that the determination can be '
          'found.']),
        ('clause', '6.6', None,
         ['The reconciliation was completed within its allocation. No allocation was made.']),
    ])


def im027(d):
    _top(d, '7').append(
        ('clause', '7.4', None,
         ['The same records were reviewed once before, in 1999, for the representation of dates before 1 January '
          '2000. No change was found at any level, as intended. That review is retained as evidence that no change '
          'was required and as the reason none occurred, and its record does not distinguish the two.']))


ADDENDA = {'AR-001': ar001, 'RC-002': rc002, 'MD-017': md017, 'MD-025': md025, 'IM-019': im019, 'IM-027': im027}


def addenda(doc):
    fn = ADDENDA.get(doc['id'])
    if fn:
        fn(doc)
