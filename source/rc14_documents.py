"""RC14: the front and back matter of DHLAB-AR-001, the General Architecture Overview.

Twenty-nine pages call the overview the definitive account, so it is where the maze should be deepest. It now has
the apparatus of a real standard, written straight: a foreword with the standard "cancels and replaces" wording,
scope, normative references, terms (including a definition of "this document"), conformance (nothing conforms to
it), a summary written entirely in cross-references, the questions a visitor actually brings with formal
non-answers, the matters outside its scope (the last being its own scope), and a revision record whose errata
correct a date that the record, correctly, still shows uncorrected. Every statement is consistent with the site.
Rendered by documents.generate(); links use the [text](path) form that documents.para() turns into URLs.
"""

FOREWORD = [
    'This fourth-generation reference is issued under the [documentation framework](resources/precedence). '
    'Revision 4.2 cancels and replaces revision 4.1, which has been technically revised. Revision 4.1 remains '
    'applicable to records that cite it.',
    'The main changes compared with the previous revision are as follows:',
    ('item', 'section 07 now begins from the environment class rather than the reference family;'),
    ('item', 'section 05 separates a change in requirements from a change in the way they are tested;'),
    ('item', 'a definition of “this document” has been added (0.3.5).'),
    'Questions on this document should be directed to the contact named in the relevant characterization record.',
]

GENERAL = [
    ('0.1', 'Scope', [
        'This document describes the generalized architecture of HAVEN: the four levels at which an arrangement is '
        'described, the five layers that keep them apart, and the reference families through which HAVEN is '
        'expressed.',
        'It does not describe a configuration, a realization or an environment. Each of these is described with '
        'reference to this document. Matters outside its scope are listed in Annex C.']),
    ('0.2', 'Normative references', [
        'The following documents are referred to in the text in such a way that some or all of their content '
        'constitutes requirements of this document. For dated references, only the revision cited applies. For '
        'undated references, the latest revision of the referenced document applies, including any revision '
        'issued after this document.',
        ('item', 'DHLAB-CTR-004, [Controlled terminology register](resources/terminology)'),
        ('item', 'DHLAB-RC-002, [Generalized Reference Configuration](resources/configuration-reference)'),
        ('item', 'DHLAB-MD-017, [Continuity Assessment Methodology](resources/continuity-methodology)'),
        ('item', 'DHLAB-STD-210, [Architectural boundary designation](resources/standards/210)'),
        ('item', 'DHLAB-STD-310, [Relational equivalence](resources/standards/310)'),
        ('item', 'DHLAB-STD-410, [Operational context classification](resources/standards/410)'),
        ('item', 'DHLAB-AR-001, revision 4.1, for the interpretation of records that cite it')]),
    ('0.3', 'Terms and definitions', [
        'For the purposes of this document, the terms and definitions given in DHLAB-CTR-004 and the following '
        'apply.',
        ('term', '0.3.1', 'arrangement', 'elements and the relationships between them, considered together', None),
        ('term', '0.3.2', 'reference', 'description against which an arrangement (0.3.1) can be compared',
         'A reference is not an arrangement, although an arrangement can be described as one.'),
        ('term', '0.3.3', 'realization', 'arrangement (0.3.1) considered under its conditions of use', None),
        ('term', '0.3.4', 'HAVEN', 'see DHLAB-CTR-004', None),
        ('term', '0.3.5', 'this document', 'DHLAB-AR-001 at the revision cited or, where no revision is cited, at '
         'the revision in force when the citation is read',
         'A citation of this document made before revision 4.2 does not refer to 0.3.5.')]),
    ('0.4', 'Conformance', [
        'Conformance is not assessed against this document. A configuration conforms to its reference family '
        '(DHLAB-RC-002); a realization is accepted against the criteria recorded for it (see [Technical '
        'deliverables](development/deliverables)). This document is the basis on which both are interpreted.',
        'A statement that an arrangement is “HAVEN-compliant” has no defined meaning under this document.']),
    ('0.5', 'Reading order', [
        'Sections 01 to 09 can be read in any order; the order given is recommended. Readers unfamiliar with the '
        'terms should read 0.3 first. Readers new to HAVEN may prefer [HAVEN at a '
        'glance](technology/at-a-glance), which refers to this document for the complete account.']),
]

ANNEXES = [
    ('A', 'informative', 'Summary', [
        'A.1  An arrangement is described at four levels (04), so that a change at one level is not mistaken for '
        'a change at another (01). Relationships are recorded apart from the elements that carry them (03), on a '
        'substrate that can be physical, logical or both (02). A comparison states what it preserves (04). A change '
        'in circumstances is distinguished from a change in the arrangement (05), and an exchange that works from '
        'one that means the same thing at both ends (06). Four reference families express HAVEN (07), and a '
        'configuration conforms to its family rather than to this document (0.4).',
        'A.2  This annex is informative. It introduces no requirement and resolves no question that the body leaves '
        'open.']),
    ('B', 'informative', 'Questions this document does not answer', [
        'The questions below are those most often brought to this document, each with the place where it is '
        'addressed, including by being placed outside its scope.',
        ('qa', 'B.1  What is HAVEN?', 'The subject of this document (0.3.4).'),
        ('qa', 'B.2  What does HAVEN stand for?', 'The name is used without expansion in all current documents. '
         'Earlier usage of the name is recorded in the [historical terminology supplement](resources/archive/terminology-history).'),
        ('qa', 'B.3  Is HAVEN hardware or software?', 'This document does not classify HAVEN. A substrate can be '
         'physical, logical or both (02).'),
        ('qa', 'B.4  Is HAVEN an implementation or an architecture?', 'Neither term is applied to HAVEN in current '
         'documents (0.1, 0.3.4).'),
        ('qa', 'B.5  Can HAVEN be purchased or installed?', 'Neither purchase nor installation is defined in this document. '
         'What an engagement delivers is set out in [Technical deliverables](development/deliverables).'),
        ('qa', 'B.6  Who uses HAVEN?', 'Users are not recorded in this document. Engagement records are '
         'not published.'),
        ('qa', 'B.7  What does HAVEN cost?', 'Cost is a characteristic of a realization (0.3.3), and this '
         'document describes none (0.1).'),
        ('qa', 'B.8  Is HAVEN complete?', 'Maturity is assessed for each dimension separately (DHLAB-MD-025); '
         'completeness is not one.'),
        ('qa', 'B.9  Which reference family is best?', 'Each is the most suitable for the distinction it was chosen '
         'to preserve (07).'),
        ('qa', 'B.10  Where should a new reader start?', 'With [HAVEN at a glance](technology/at-a-glance), which '
         'refers to this document for the complete account.'),
        ('qa', 'B.11  Is this document the definitive account?', 'Of generation 04, at the revision in force '
         '(0.3.5).')]),
    ('C', 'normative', 'Matters outside the scope of this document', [
        ('item', 'C.1  The selection of a configuration: DHLAB-RC-002.'),
        ('item', 'C.2  The method of comparison: DHLAB-MD-017.'),
        ('item', 'C.3  The acceptance of an output: [Technical deliverables](development/deliverables).'),
        ('item', 'C.4  The meaning of terms: DHLAB-CTR-004.'),
        ('item', 'C.5  The classification of environments: DHLAB-STD-410.'),
        ('item', 'C.6  The determination of the scope of this document, which is made under the [documentation '
         'framework](resources/precedence).')]),
]

REVISIONS = [['Revision', 'Date', 'Disposition'],
             ['1.3', '2012', 'Superseded. First-generation reference.'],
             ['2.4', '2017', 'Superseded.'],
             ['3.6', '2023', 'Superseded. Retained distinctions annotated.'],
             ['4.0', '2023-09-14', 'Superseded. Fourth-generation reference.'],
             ['4.1', '2025-05-19', 'Superseded, except for records that cite it.'],
             ['4.1.1', '2025-06-02', 'Errata to 4.1: issue date corrected to 12 May 2025.'],
             ['4.2', '2026-11-04', 'Current.']]
REVISION_NOTE = 'Dates are recorded as issued; see “Date” in DHLAB-CTR-004.'
