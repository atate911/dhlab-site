# Technical briefs: content format, canon and house rules

The six PDF publications are typeset by `source/briefs.py` (engine: `source/brief_engine.py`, figures:
`source/brief_figures.py`). Each document's words live in its own module, `source/brief_<id>.py`, which defines one
dict, `DOC`. This file is the contract for writing those modules.

## Design target

They should read and look like controlled engineering documents written for professionals, in the manner of an
international standard or a utility's technical specification:
- a controlled cover
- a document-control page
- a contents page with page numbers
- numbered clauses in dense, justified two-column type
- numbered figures, tables and equations
- NOTE and EXAMPLE blocks
- requirement statements with verification methods
- normative and informative annexes
- a bibliography and an index

The prose is pedantic, plausibly technical, densely worded, longer than it needs to be, and circular: every document
defers to another for the thing a reader actually wants. It never winks.

## The `DOC` dict

```python
DOC = {
    'id': 'RC-002',                      # document code without the DHLAB- prefix
    'title': 'Generalized Reference Configuration',
    'subtitle': 'Reference families, variants and realization pathways for generation 04',
    'kind': 'Technical reference',       # cover label: Technical reference | Method description | Classification standard | Internal memorandum
    'rev': '3.0', 'date': '04 November 2026', 'status': 'Current',
    'supersedes': 'Revision 2.9 (19 March 2026)',
    'owner': 'Technical Development (TD)',   # an organizational unit, never a person
    'abstract': 'One dense paragraph, 120-170 words.',
    'keywords': ['reference family', 'variant', ...],
    'revisions': [['Rev.', 'Date', 'Description'], ['2.9', '2026-03-19', '...'], ...],   # oldest first, ends with this revision
    'foreword': [blocks],
    'introduction': [blocks],             # numbered 0.1, 0.2 ... by the author using ('clause', ...)
    'clauses': [('1', 'Scope', [blocks]), ('2', 'Normative references', [blocks]), ('3', 'Terms, definitions and abbreviated terms', [blocks]), ...],
    'annexes': [('A', 'normative', 'Title', [blocks]), ('B', 'informative', 'Title', [blocks])],
    'bibliography': ['entry', ...],
    'index': ['term', ...],               # terms the engine indexes wherever they occur in body text
    # memoranda only:
    'memo': {'to': '...', 'from': '...', 'copy': '...', 'subject': '...', 'file': '...'},
}
```

### Blocks

| Block | Meaning |
|---|---|
| `'text'` | A paragraph. Inline: `*italic*`, and `[link text](site/path)` for a site page (for example `[revision register](resources/revisions)`). |
| `('clause', '5.2', 'Title', [blocks])` | A subclause. Nest freely (5.2.1 …). Use a title of `None` for an untitled numbered paragraph. |
| `('note', 'text')` | Rendered "NOTE 1", "NOTE 2" …, numbered per clause. |
| `('example', 'text')` | Rendered "EXAMPLE". |
| `('list', ['item', ...], 'dash' \| 'alpha' \| 'num' \| 'plain')` | A list. Use `'plain'` when the items carry their own numbers (for example C.1). |
| `('term', '3.1.4', 'term', 'definition', ['note', ...], 'source or None')` | A terms entry in ISO style: the definition has no initial capital and no final full stop. |
| `('abbr', [('RIC', 'Relational Integration Core'), ...])` | A table of abbreviated terms. |
| `('req', 'RC2-R-014', 'Statement using shall/should/may.', 'Inspection \| Analysis \| Demonstration \| Test \| Review of record')` | A requirement, with verification method. Also collected automatically into a requirements summary. |
| `('table', 'Caption', ['Header', ...], [['cell', ...], ...], [0.2, 0.3, 0.5], 'col' \| 'full')` | A table. The fractions give column widths. `'col'` is one text column wide, `'full'` the page width. |
| `('figure', 'key', 'Caption', 'col' \| 'full')` | A figure. The key must come from the list below. |
| `('chart', 'bar' \| 'hbar' \| 'line' \| 'radar' \| 'heat' \| 'donut' \| 'scatter', 'Caption', 'col' \| 'full', {spec})` | A data chart drawn from figures already in the document (see Charts below). |
| `('eq', 'E(q, c) = Σ wᵢ(c) · φᵢ(q, c)', 'where … (optional)')` | A displayed equation, numbered automatically. Plain Unicode only, no LaTeX. |
| `('box', 'Title', [blocks])` | A shaded informative panel. |

### Figure keys

- `doc_relationships`: the documentation set and how its documents refer to one another.
- `layer_model`: the five layers with their interfaces IF-S, IF-R, IF-C and IF-A.
- `continuity_matrix`: which continuity levels can hold independently of which.
- `env_matrix`: the environment classes on two axes, with OE-X.
- `evidence_states`: transitions between E0–E4 and ER.
- `family_coverage`: reference families against continuity levels.
- `maturity_profile`: an RMC profile, for example [6:4:2].
- `assessment_flow`: a decision flow for a continuity assessment.
- `loop_response`: valve position against time for a filtered and an unfiltered transmitter.
- `variant_tree`: families and their variants, with RC-330 marked unassigned.
- `requirement_origins`: RQ-A, RQ-D, RQ-E and RQ-C feeding one requirement set.
- `rc100`, `rc200`, `rc300`, `rc400`: the family figures.

### Charts

Charts restate what a table, list or clause has already said: counts of its rows, its words, its codes. They never
introduce a number the text does not contain, and where a chart could be read as a measurement a NOTE says what it
does not show ("The values are illustrative and are not data", "The area enclosed by a profile in this figure has no
meaning"). Content modules stay chart-free: `source/brief_charts.py` adds charts at build time with `augment(DOC)`,
deriving every value from the module's own tables so that a change to a table changes its chart.

Spec keys: `labels` and `values` (or `series` as `[(name, values), ...]`), `ymax`/`ystep` or `xmax`/`xstep`,
`ytitle`/`xtitle`; for `heat`, `rows`, `cols`, `values` (a matrix) and `legend`; `height`, `row`, `label_width` and
`show_values` adjust layout. Counts get whole-number axes automatically; hbar labels size themselves.

### Late material (`source/brief_addenda.py`)

The deepest reading is rewarded. `addenda(DOC)` runs before the charts and places notes, examples, table rows and
bibliography entries in the second half of each document: statements that are laughable on reflection and
defensible as written. Examples: the architecture is not falsifiable and is therefore offered as a reference, not a
theory (AR-001 11.4); RFC 1149's birds make a mediated substrate, FS-2 (AR-001 6.1); requirements are requirements
under the ISO Directives and sentences under RFC 8174 (RC-002 9); CRM consults CRM (MD-017 11.1); the documentation
set's own designation is RMC[–:4:–] (MD-025 7.2); the 1999 date review is evidence both that no change was needed
and that it was the reason none occurred (IM-027 7.4). Keep them late, keep them true under the documents' own
definitions, and cite real publications exactly.

Every current (non-memo) document also gets an automatic informative annex, "Statistical summary of this document",
built by `statistics()` in `brief_engine.py`: words by clause, requirements by verification method, revisions by year,
citations of other documents by clause, and normative against informative words. Its closing note records that the
counts exclude the annex, which would otherwise be counted in itself.

## Canon (must match the website)

- **The organization:** Data Haven Labs, founded 1998 in Melbourne, Florida, as The Data Haven Lab. It worked in
  Boston, Little Rock, Jacksonville and Portland. The Convergence Initiative ran 2008–2011.
- **Organizational units, never people:**
  - Systems Architecture (SA)
  - Technical Development (TD)
  - Applied Integration (AI)
  - Technical Standards & Continuity (TSC)
  - Configuration & Records Management (CRM)
  - Office of Institutional Coordination (OIC)
- **HAVEN generations:** first 2012, second 2015, third 2019 (Architectural Reconciliation), fourth 2023.
- **Layers, bottom to top:**
  - FS Foundational substrate
  - RIC Relational Integration Core
  - SCL Systems Continuity Layer
  - ARL Adaptive Realization Layer
  - AE Application Environment
- **Continuity levels:**
  - C0 structure, what it is built from
  - C1 relationships, how its parts depend on one another
  - C2 representation, how it is described
  - C3 significance in use, what it is needed for

  They are not rankings: a transition can satisfy one and fail another.
- **Substrate designations:** FS-1 native, FS-2 mediated, FS-3 composite, FS-X generalized.
- **Interface designations** (record what a boundary does, not what it looks like):
  - IF-S faces the substrate (FS/RIC)
  - IF-R is relational (RIC/SCL)
  - IF-C is associated with continuity (SCL/ARL)
  - IF-A faces the application (ARL/AE)
  - IF-X spans contexts that are characterized separately

  They are identified under STD-210. Never use IF-1 to IF-4.
- **Reference families** (basis; topology; environment; continuity; pathway; substrate; variants; reference revision):

  | Family | Basis | Topology | Environment | Continuity | Pathway | Substrate | Variants | Rev. |
  |---|---|---|---|---|---|---|---|---|
  | RC-100 Foundational | Fixed | Unitary | OE-A | C0–C1 | DR | Direct | 110 Primary, 120 Extended reference | 2.3 |
  | RC-200 Extended integration | Modular | Extended | OE-B | C1–C2 | DR / CR | Conditional | 210 Extended, 220 Distributed, 240 Composite | 3.1 |
  | RC-300 Adaptive realization | Adaptive | Variable | OE-C / OE-D | C1–C3 | CR / AR | Abstracted | 310 Contextual, 320 Adaptive, 340 Extended adaptive | 2.6 |
  | RC-400 Multi-context | Composite | Relational | OE-X | context-dependent | Generalized | Variable | 410 Generalized, 420 Extended composite, 440 Context-independent | 1.8 |

  RC-330 is unassigned (see the reserved designation register). RC-000 is the Null Reference Configuration: never
  assigned merely because nothing has been assigned.
- **Realization pathways:** DR direct realization, CR contextual realization, AR adaptive realization. They may be
  defined in RC-002.
- **Environment classes**, structural variability against contextual variability, each limited or extended:
  - OE-A: both limited
  - OE-B: structural extended
  - OE-C: contextual extended
  - OE-D: both extended
  - OE-X: a pair of determinations is not yet appropriate. It is not a fifth class.
- **Evidence states:**
  - E0 Uncharacterized
  - E1 Characterized
  - E2 Assessed
  - E3 Reconciled
  - E4 Established
  - ER Under reconsideration

  They are states, not percentages of completion; reading them as percentages "prompted the 2017 review".
- **Maturity:** RMC[a:c:r] gives architectural, configuration and realization maturity, each 0–7:
  0 Antecedent, 1 Formulated, 2 Defined, 3 Integrated, 4 Configured, 5 Evaluated, 6 Realized, 7 Sustained.
  "Aggregate maturity: not independently determined." Completeness is not a dimension.
- **Requirement origins:** RQ-A (known before work begins), RQ-D (derived), RQ-E (emerges during integration), RQ-C
  (comes with the operating context).
- **Change classes:** CH-1 representational, CH-2 configuration, CH-3 relational, CH-4 contextual, CH-X not yet
  characterized. A change that crosses classes gets more than one.
- **Standards:** STD-210 Architectural boundary designation; STD-310 Relational equivalence; STD-410 Operational context
  classification.
- **Terminology register:** DHLAB-CTR-004, which defines HAVEN as "the generalized architecture described in
  DHLAB-AR-001".
- **Evaluation expression:** E(q,c) = Σ wᵢ(c) φᵢ(q,c), with nonnegative weights that sum to one.
- **Current documents:**
  - AR-001 General Architecture Overview, rev 4.2, 04 November 2026
  - RC-002 Generalized Reference Configuration, rev 3.0, 04 November 2026
  - MD-017 Continuity Assessment Methodology, rev 2.1, 17 August 2026
  - MD-025 Realization Maturity Classification, rev 2.0, 17 August 2026
  - CTR-004, rev 4.2, 17 August 2026
- **Retained memoranda:**
  - IM-019 Reconciliation of Preliminary and Subsequent Frameworks, rev 2.0, 18 November 2020 (status U)
  - IM-027 Retrospective Classification of Unclassified Material, rev 1.1, 7 April 2022 (status R)

  These keep a period identity: they are stamped THE DATA HAVEN LAB, singular.
- **Worked example:** a pumping station fitted a faster, more accurate pressure transmitter. Its measurement had been
  filtered over roughly one second. The control valve began hunting, nothing was broken, and the remedy was a damping
  setting. The relationship had never been written down.

Read the relevant site pages before writing (`site/<path>/index.html`, or `python3
/tmp/claude-0/s/022136288161/scratchpad/pagetext.py <path>`), and stay consistent with them.

## House rules

- **Never break character.** Do not use "joke", "satire", "parody" or "fictional", and do not wink. The comedy is in
  sincerity, density and circularity.
- **No people's names** anywhere: roles and units only. A principle may be named after its originator where the
  name is the term of art (Simpson's paradox, Braess's paradox, Conway's law), and bibliography entries for real works
  give title, venue and date without an author.
- **No real companies or clients, no endorsements, no certification or compliance claims,** and no prices, purchasing
  or contact forms.
- **Technical statements must be plausible** and must not be physically wrong. Real standards may appear in a
  bibliography only if the title is exact. Safe ones:
  - ISO/IEC/IEEE 42010:2022, *Software, systems and enterprise — Architecture description*
  - ISO/IEC/IEEE 15288:2023, *Systems and software engineering — System life cycle processes*
  - ISO 10007:2017, *Quality management — Guidelines for configuration management*
  - ISO/IEC Directives, Part 2, *Principles and rules for the structure and drafting of ISO and IEC documents*

  Never claim conformance to them.
- **Use the verbal forms correctly:** shall = requirement, should = recommendation, may = permission, can =
  possibility. A document may define them pedantically.
- **Circularity is the engine.** Defer the decisive point to another document, or to a later revision. Define terms
  by reference to documents that define them by reference back. Scope out the thing a reader most wants. Add notes
  that qualify the clause they follow until it says less.
- **HAVEN is never defined, not even abstractly or by elimination** (internal/editorial.md). Write what it does and
  what it has ("the generalized architecture of HAVEN", never "the HAVEN architecture"); never what it is. Terms and
  abbreviation lists give it by reference ("the subject of DHLAB-AR-001"), and questions about what kind of thing it
  is are declined, not answered ("This document does not classify HAVEN"). `tests/check_haven.py` reads the PDFs.
- **US spelling.** No exclamation marks. No marketing language.

## Canon decisions made while writing the publications

These are settled in the publications, which the site leaves open. Keep later work consistent with them.

**Revision histories:**
- **MD-017:** 1.0 2020-03-16, 1.1 2021-05-24, 1.2 2022-06-13, 2.0 2023-09-11, 2.1 2026-08-17.
  - Revision 2.1 made the context part of the basis of comparison at every level, made Annex A normative, renamed
    "indeterminate" to "not established", and withdrew the ER → E0 transition.
- **RC-002:**
  - Revision 2.9 (2026-03-19) called RC-330 "reserved"; revision 3.0 calls it unassigned.
  - Revision 2.9 left the realization pathways undefined, attributing them to AR-001 revision 4.1, which attributed
    them back. Revision 3.0 defines them.
- **AR-001:** 4.0 2023-09-14; 4.1 2025-05-19 (as recorded); errata 4.1.1 2025-06-02, which "corrects" the issue date
  to 12 May 2025.

**Families and designations:**
- **RC-400 and OE-X:** OE-X covers two cases.
  - A determination is not yet known: no family is selected.
  - Several contexts each have their own pair: RC-400 is considered only once every context has been classified, and
    never from the OE-X result itself.
- **Undesignated numbers** such as RC-140 "have no status"; they are not "unassigned", which is a status the register
  records.
- **Family reference documents** are cited as DHLAB-RC-100 to RC-400. A variant has no reference revision of its own.

**Terms:**
- **"Resolution"** has two meanings. CTR-004 defines resolution as the disposition of an issue, while MD-017 and the
  limitations page use it for level of detail. MD-017 defines "resolution of comparison" and leaves the clash to a
  future CTR-004 revision.
- **Boundary B0** (generalized, STD-210) is used for comparisons at C2 and C3 in MD-017 Annex B.

**References:**
- **The documentation framework** is DHLAB-STD-900, revision 4.1.
- **The historical terminology supplement** is DHLAB-CTR-002.
- **The 2019 reconciliation** record is DHLAB-HR-023.
