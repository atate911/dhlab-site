# RC14: editorial and psychological refinement

Sources: the RC13 design review ("Strategic Design & Editorial Refinement Brief"), the two intended-experience
charts (the second, "Mission objective", supersedes the first), and the Prime Directive (Operation Data Haven).
Code: `source/rc14_editorial.py` (page text), `source/rc14_figures.py` (family figures), revisions in
`source/rc13_keypages.py`, `source/rc10_home.py`, `source/build.py`, `public/site.css`, `source/documents.py`.

## Governing test

Every change was checked against the Prime Directive's question: *does this increase the likelihood that the
visitor voluntarily capitulates at a greater level of unresolved intellectual tension?* A change that improves
corporate communication but resolves the mystery fails it. So does a change that adds confusion at the cost of
credibility, curiosity or motivation.

## The target curve, and where each part of it lives

Target: the mission-objective chart. Curiosity, motivation and *ambiguity of legitimacy* climb in phase and peak
together at about minute 10. Then motivation collapses (capitulation) while curiosity and ambiguity stay near their
maxima. Knowledge rises steadily to about 90%. Actual understanding plateaus near a quarter from minute 3 and *drops*
just before capitulation. The chart is a design hypothesis, not a measurement; timing assumes roughly a minute per page.

Two consequences shape the deep end of the site:
- The orange line is ambiguity, not suspicion. The deepest material must strengthen the case for both readings, an
  unusually rigorous enterprise and an elaborate fabrication, rather than tipping the visitor toward "fake".
  Peculiar records therefore sit beside precise, consistent and verifiable material (real physics, revision
  histories, cross-references, "Referenced in" counts).
- Each ambiguity spike should raise curiosity and motivation, not depress them. A spike is followed by an
  explanation that is good enough to restore confidence locally, and the next spike starts higher.

| Minutes | Target | Where it is produced | What resolves it locally |
|---|---|---|---|
| 0–2 | Curiosity to ~75%, motivation to ~50%; ambiguity near zero; understanding rises with knowledge | Homepage, About, What we do, HAVEN at a glance. Clear, real ideas: the control-loop example, the four levels, the change table. The only oddity is the Office of Institutional Coordination line on About. | n/a |
| ~3 | Understanding plateaus near a quarter; a small dip in curiosity | The four levels are understood, and the visitor forms a hypothesis about the company | n/a |
| ~4 | First ambiguity spike (~30%); curiosity and motivation peak just after | Second and third clicks: SCL "a system can fail a continuity assessment without having changed at all"; the change table's faster-sensor row; RC-300 "you won't find a photograph"; deliverables "fail equivalence and pass acceptance for the same reason" | ARL's 30/40/20 ms explanation; the sensor investigation; the RC-300 reason (one photograph would be read as the family); the transition reference |
| ~7 | Second, higher spike (~65%); curiosity near 100% just after | Correspondence ("this website does not take inquiries"); FAQ "Is HAVEN installed?"; the circular sentence on implementation versus architecture; RC-400 "recorded in none alone"; Lab vs Labs; RC-330 unassigned | Simpson's paradox, Braess's paradox, coastline resolution, the redundancy calculation, and the Convergence open questions, which tie three separate parts of the canon together |
| ~8 | Ambiguity dips to ~50%; motivation holds above 80% | The canon proves consistent: four meanings of "continuity" at Convergence become the four levels of 2019, and an open question explains why the Office exists | |
| 9–10 | Ambiguity to ~100%; curiosity and motivation peak together; understanding drops | Archive and controlled references: IM-019, RC-000, STD-900, retained terminology. The late reframe: the Historical terminology supplement records that Generation 02 used "HAVEN" for the common reference record, not the architecture, so the term the visitor anchored on shifts under them. "Referenced in" lists show how much remains unread. | Deliberately little: the reconciliation record is plausible institutional history, and IM-019 is interpretable if read slowly, which keeps ambiguity from resolving into certainty |
| after 10 | Motivation collapses; curiosity and ambiguity stay high | The visitor's choice | Nothing: no ending page, no reveal, no device that prolongs the visit |

## The capitulation mechanism

The joke depends on timing: ambiguity of legitimacy and intellectual curiosity must peak *at the moment of*
capitulation. If curiosity peaks after the visitor gives up, the experience is frustration. If it peaks earlier,
the visitor drifts away bored. So the deep end has a specific job: make the cost of the next answer jump at the
moment the answer seems most worth having, and give the visitor no exit that resolves either question.

At archive depth, three things now arrive together:
- **The answer is distributed.** "Referenced in" shows that the record in front of the visitor is cited by up to
  24 others. Understanding it properly means reading the corpus, and the corpus is visibly real and consistent,
  which keeps legitimacy ambiguous rather than settled.
- **The ground shifts.** The terminology supplement's HAVEN note takes away part of what the visitor understood, at
  the moment they were closest to understanding it. Actual understanding dips just before capitulation.
- **The exits loop.** STD-900's precedence rule, IM-019's retention without determination, and RC-000's
  designation for the absence of a configuration are interpretable but self-referential. Each answer points to
  another determination that has not been made.

Nothing here prompts, delays or flatters the visitor: the decision to stop stays entirely theirs.
Test question for any change at depth: *does it raise the perceived value of the answer and the cost of reaching
it at the same time?*

## Brief priorities and what changed

1. **Early identity questions.** The homepage no longer shows "What does Data Haven Labs actually develop?". It is replaced by the worked example and the new engagement page. "Is HAVEN hardware or software?" and "Is HAVEN installed?" moved from HAVEN at a glance and the HAVEN page to the FAQ. The circular "HAVEN in one sentence" moved to the FAQ answer on implementation versus architecture; at a glance now has a substantive sentence. The homepage hero and its strongest lines are unchanged.
2. **Premature categorization.** The examples had converged on identity and records (address and person, equipment moved between rooms, two equipment lists, flight numbers, patients). Each accessible page now teaches a different principle:
   - Homepage: control systems (a faster climate control oscillates).
   - HAVEN at a glance: the four levels HAVEN already defines (C0 structure, C1 relationships, C2 representation, C3 significance), in a change table with three changes: renumbering, a faster sensor, a forecast reused in a new region.
   - HAVEN in practice: rewritten as a real instrumentation episode, in which a better transmitter removes smoothing that the controller depended on.
   - HAVEN page: a clock repaired gear by gear versus carried across a time zone. This also removes a bridge.
   - Identity survives as one row of the change table and in the Generation 01 record, which makes HAVEN's history read as a widening of scope.
3. **Intermediate cognitive dissonance.** Real-principle double takes, placed irregularly: Simpson's paradox (validation), Braess's paradox (RC-200), coastline resolution (limitations), the faster-sensor row, and the RC-400 context map. Each one resolves.
4. **Contextual links.** Related-page cards now say what each page answers (the `ASK` lines); formal titles are kept. Five bare "X explains why" deferrals became partial resolutions. All five trajectories in brief 7.3 are linked end to end (checked by script).
5. **Engagement pathway.** New page, Working with Data Haven Labs: eight stages with the domain that leads each and the record it produces, what to bring, where an engagement can stop, supported references, what we do not do, and correspondence. Institutional correspondence now states its purpose plainly ("this website is a technical reference, and it does not take inquiries"). There is no form, contact mechanism, customer, testimonial, certification or price.
6. **Editorial fingerprints.** Signposting is removed: "Here's a counterintuitive one", "Here is where it gets interesting", "It is a fair question", "Absolutely", "That's fine, provided…", "Maybe less than you think", "takes it from there". The automated count fell from 12 to 0 outside the FAQ. Other changes:
   - Weak antitheses rewritten, including "Same foundation, different answers", the double antithesis in TP-004 and "Most systems don't need replacing".
   - Unsupported absolutes removed ("Most systems mix the two up", "never has to be answered again").
   - Five "X is not Y" headings varied.
   - Perspectives now name their domain and take positions ("Redundancy is probably the most over-counted quantity in engineering").
7. **Configuration imagery.** Four similar enclosures read as a hardware catalogue. Now RC-100 is an undimensioned reference drawing, RC-200 a boundary diagram, RC-300 keeps the render (the only physical object, interrogated on its own page) and RC-400 a context map, all in one frame grammar.
8. **History.** Each city now has a consequential episode tied to something the organization still believes:
   - Melbourne: changes arriving intact and out of order; the revision register.
   - Boston: infrastructure outliving its assumptions; Preserve intent.
   - Little Rock: a capability waiting for twice-daily data; capability versus value, and the ARL.
   - Jacksonville: a tidal river gauge; significance in use.
   - Portland: retiring what no longer serves; the Convergence Initiative.

   Convergence gains "Vocabulary first" and three recorded open questions.
9. **Visual refinement.**
   - Phone heads on cinematic pages: first content now about 440 px down instead of 590.
   - The HAVEN model and family figures open at full size.
   - The homepage text is visible from first paint; only the photograph settles.
10. **Consistency.**
    - The assessment is described as "two questions place your environment; a third checks the fit", matching its three inputs.
    - The FAQ is grouped (organization, HAVEN, working with us, configurations and records) with overlaps removed.
    - The RC-300 photograph statement now carries a defensible reason.
    - The 2026 PDFs are regenerated in the house typeface. IM-019 (2020) and IM-027 (2022) keep the identity of their publication period on purpose.
    - Image credits list usage from the built pages.

The Prime Directive adds **"Referenced in"**: a block on controlled references and archive records, built from the real link graph (STD-310 is referenced from 24 pages). It supports escalation and the visitor's awareness that much remains unread. It is accurate rather than invented.

## Decisions to revisit after visitor testing

- If testers settle on "an instrumentation or controls consultancy", reduce the sensor's prominence (it now appears on three key pages).
- If the correspondence line ("does not take inquiries") triggers disbelief too early, move it below the domain guidance.
- If the second suspicion peak arrives before minute five, move the circular FAQ sentence lower in the HAVEN group.
- If nobody reaches the archive, add one archive reference to the Convergence page's related cards (currently only via the text).

## Checks

`python3 source/build.py`, `python3 -I tests/verify_release.py` (86 pages), `python3 -I tests/check_haven.py`,
`NODE_PATH=$(npm root -g) python3 tests/check_links.py`, `node --check site/assets/site.js`. A browser run through nginx
with the production CSP checked all sitemap pages at desktop, iPhone SE and 320 px: no console errors and no blocked resources.

## Review against the Prime Directive and the timeline (second pass)

Every page was read in click-depth order, and the main-content link graph was measured (navigation and footer
excluded). The graph is wide and shallow: 62 of 86 pages are within two clicks of the homepage. So the timeline is
set less by depth than by what each page puts first and which links it makes prominent.

**Pacing (the curve's first two minutes must stay nearly free of ambiguity)**
- "This website does not take inquiries" headed the correspondence page, two clicks from the homepage's "Working with
  us" card: a peak-two trigger arriving at minute two. The line moved to the end of the page and now reads "This
  website is maintained as a technical reference…". The question it raises (how does anyone contact them?) still
  arises, but later and more quietly.
- The Resources landing offered the documentation framework (STD-900) and the archive as related cards, one click
  from the homepage. They were replaced with the standards and the configuration reference. The strongest recursion
  (STD-900, archive, RC-000, designation register, the HAVEN terminology note) is now at least three clicks deep.
- Publication lists now separate current references from "Retained memoranda". The two memos stay reachable in two
  clicks as a deliberate choice, and each opens with credible background before its recursion.

**Credibility on first-click pages**
- The Technology landing (30 inbound links) was generic. It now states the four-level idea, publishes its limits
  ("Where it stops") and points to continuing development.
- The Perspectives landing now says what the essays do (a real example, the numbers shown, a practical consequence)
  and suggests where to start.
- The Architecture Overview (the homepage's "Technical update") restated the old identity-based distinction. It now
  matches the four levels and says what revision 4.2 changed, section by section.
- The Compare page's opening sentence was rewritten in plain language.

**Repetition and precision**
- The ARL page used the 30/40/20 ms example twice. The second copy is now a flow meter adequate for accounting and
  not for dosing (same accuracy, different use).
- The Principles deck lost an absolute ("every decision we make").
- A mislabelled link ("development framework" pointing to the Development landing) now points to the engagement
  page, which shows where the domains meet.

**Escalation toward capitulation**
- The terminology register gained a HAVEN entry pointing to the historical usage note.
- The roadmap (previously one inbound link) gained an "open question": whether the reference record and the
  architecture should share a name, raised at each revision and still open. It is linked from the Technology landing
  and the limitations page. A visitor reaching it late meets a question the organization itself has not settled, one
  that undercuts the term they have been relying on.

**Left as it is, deliberately**
- About's Office of Institutional Coordination line: the only first-minute seed, and gentle.
- The FAQ at two clicks (linked from HAVEN at a glance). FAQ answers are mostly sincere and useful; its stranger
  items (installed, the circular sentence, Lab and Labs, RC-330) suit a visitor who goes looking for answers.
- The terminology register's "Operational" definition (circular, at two clicks from Resources). A glossary is rarely
  read early, and when it is, the oddity is small.

## Visual, formatting and purpose pass (third pass)

Method: a DOM audit of every page (head mode, headings, section lengths, captions, broken images), full-page
screenshots of all 87 pages at desktop and phone widths laid out on contact sheets by template group, and a
page-by-page purpose inventory (`rc14-page-inventory.md`, each page's role on the curve).

Findings and changes:
- **Section landings were the least designed, most visited pages.** Technology, Applications, Development and
  Perspectives are now hubs (`source/rc14_hubs.py`): a serif statement with a short introduction, then every page in
  the section in groups. Each card shows the page's own photograph, layer figure or family figure, plus its "what it
  answers" line. The hub shows how much there is before the visitor chooses. Pages without imagery get a typographic
  tile with their code (RC-100 to RC-400, OE-A to OE-X, RMC[6:4:2]).
- **Engagement stages** were a four-column table, cramped on phones; they are now a numbered stage list with "Led
  by" and "Record" for each stage.
- **Application notes shared one review record** (E1 · Preliminary · Context-dependent) word for word. Each now has
  its own characterization state, selected reference, acceptance basis and open item, plus its note number in the strip.
- **Variant pages** showed the old isometric stack; they now inherit their family's figure (RC-300 variants keep the
  family schematic, so the render remains the only photographic object).
- **Layer pages** now share one head treatment (the substrate page had a photograph; the others did not).
- Head modes are otherwise consistent by section: cinematic (landings), plain (technology), spec (configurations),
  split (company, development, applications, perspectives), document (references, standards; sepia for the archive).

### Presupposed reference

A device to use sparingly: a confident sentence that refers to something as if it had been established
("Our work starts with that reaction…"). It produces a beat of "which reaction?" without any visible error. In use:
- **What we do:** "that reaction" (first click, very light).
- **Validation:** "the Data Haven reference model" (never defined).
- **Methodology:** "the one that prompted the 2017 review", which faintly echoes the reconciliation record's 2017
  background three clicks away.

Rules: never twice on one page, never in the first sentence a visitor reads, and preferably where the canon offers a
distant echo that a persistent reader can find.

## Ambiguous design

The visual counterpart of the editorial devices. The test, in the project owner's words, is a visitor who is already
suspicious thinking: *"Is that picture a joke? I don't think so, but it could be."* Each device must be:

- **an established corporate convention**, executed with slightly too much commitment;
- **invisible to a credulous visitor** (ordinary good design) and **ambiguous to a suspicious one**. Devices on early
  pages lie dormant and are activated retroactively once suspicion exists;
- **never broken, illegible or obstructive** (Principle 9): nothing here costs usability;
- **never a punchline**: if a device reads as intentionally funny without suspicion, remove it.

In use:

| Device | Where | Why it is ambiguous |
|---|---|---|
| Context-free architectural photograph on the page meant to explain everything at a glance | HAVEN at a glance (blinds and facade) | Premium-brand convention; carries no information on the one page whose job is information |
| Photograph structure aligned to the header seam at the design width | HAVEN at a glance (facade ledge), HAVEN in practice (mortar course), Our story (edge of a 1998 monitor's screen) | `SEAM_ALIGN` in `rc14_editorial.py`; exact at 1440 px, a few pixels off elsewhere. Meticulous, or overdesigned in an unhelpful way? |
| Literal stock imagery, growing more on-the-nose with depth | Roadmap (winding road), Limitations (spillway), Applicability (spirit level), Validation (weights, on the page about weighted evaluation), Redundancy (two identical smokestacks), System and representation (white city model), Interoperability (mismatched connectors), Correspondence (pigeonholes), Archive (filing cabinets) | Real corporate sites choose images this way; a suspicious reader starts to see puns |
| "By the numbers" band counting the organization's own taxonomy | Technology hub: 5 layers, 4 levels, 4 families, 11 variants ("RC-330 is unassigned") | The format of an achievement, with the content of a table of contents |
| Figures that state what they leave out | RC-100 drawing (dimensions omitted, "Scale n/a"), FIG. 02 ("implementation-specific elements omitted") with no FIG. 01 on the site, variant figures ("not represented") | Normal technical caution, applied until it becomes the content |
| Technical notation used as decoration | Hub tiles (RMC[6:4:2], OE-A to OE-X) | Data typography as art, unexplained where it appears |
| Photos recoloured toward the brand accent | Perspectives duotone series | Common editorial branding, slightly too consistent |
| Heritage mark on archive records | "THE DATA HAVEN LAB" stamp (singular) | A period identity that matches the Lab/Labs FAQ answer |

Considered and not used: a tiny "Illustrative image." caption under the HAVEN at a glance photograph. It is plausible
legal caution and very effective on a suspicious reader, but it reintroduces photo captions, which were removed at the
owner's request. It is available if wanted.

## Pedantic over-explanation

The editorial counterpart of literal imagery, suggested by the project owner: *"That is so simple and obvious, why does
it sound so pedantic and overexplained?"* Document-control culture really does define the obvious at length, so in
the right places pedantry reads as rigour to a credulous visitor and as farce to a suspicious one.

Rules:
- the subject must be genuinely trivial, and the treatment formally correct and consistent with the canon;
- only where formality is normal: glossary, FAQ, register notes, error pages, standards;
- depth 2 or more, and never more than one per page;
- never where it would cost usability. The search empty state, for example, stays plainly helpful.

In use:
- **Terminology:**
  - "Date": the date on which a record is recorded as having been issued, which may differ from the date it was.
  - "Revision": every revision was a draft until it was issued, and remains a revision after it is superseded.
  - "Unchanged": does not establish that nothing changed; recorded with the level at which it was made.
- **FAQ:** "Is a copy of a reference also a reference?" (… "Printed copies are uncontrolled from the moment they are printed.")
- **404:** "That an address does not correspond to a record is not, by itself, evidence that the record does not exist."
- **Already present:**
  - The revision register's "Dates recorded only to the year are maintained at that precision".
  - The archive's "the absence of a record does not establish that the consideration it would have recorded was absent".

## Photographs, round two

33 photographs were added (section photos beside the passages they illustrate, two full-width breaks, one header), all
in the house grade (heritage tone for the rotary dial on the heritage page; duotone for the six on perspectives pages):

- **Principles:** traffic, a handwritten notebook, an idle crane hall, rails.
- **Convergence:** a card file.
- **Layer pages:**
  - Substrate: a paper map on a dashboard.
  - RIC: a switchboard.
  - SCL: cable trays.
  - ARL: a parking meter reading "time expired".
- **Technology pages:**
  - Interoperability: a Celsius/Fahrenheit thermometer.
  - Limitations: a coastline, beside the coastline paradox.
  - Roadmap: a fork in a road.
- **HAVEN in practice:** a "CONTROL VALVE" sign.
- **Application notes:**
  - AN-021: an empty noticeboard, for who maintains the common record.
  - AN-034: world clocks.
  - AN-046: an old brick building with a glass extension.
- **Environments:** a rail crossing.
- **Development pages:**
  - Engagement: a boardroom (break).
  - Methodology: a floor plan.
  - Validation: mixed marbles, for Simpson's paradox.
  - Maturity: seedlings (header).
  - Integration: keys, for handover.
  - Configuration: tangled wiring.
  - Deliverables: a rubber stamp.
  - AN-052: a "CAUTION BURIED CABLE" sign, for the dependency outside the drawing.
- **Company pages:**
  - Structure: a field boundary.
  - Framework: a magnifier on a map.
  - Heritage: a rotary dial for "dial-up".
- **Perspectives:**
  - Local optimization: a container yard (break).
  - Redundancy: a power strip.
  - Compatibility: a radio dish.
  - System and representation: a circuit board.
  - Technical completion: a tape measure.

Pages with section photos use the alternating photo-beside-text layout, so short passages are not dwarfed. Rejected
in review: a meter and a tag carrying manufacturer or attraction branding, ledgers with legible personal names, and
a container photo with shipping-line logos. Every credit is checked against the download records.

## Overnight iteration (8 December)

A fresh read of the visitor path, then small changes where a page was thin or a promise was not kept.

- **Our story** had two short sections, and the FAQ answer on "The Lab and The Labs" linked to it without the page
  mentioning either name. It now ends with a milestones list, 1998 to 2026:
  - 1998 records the singular name; 2008 records that the organization "takes its current name".
  - 2017 is named for the continuity question. It is deliberately not the "2017 review" that methodology presupposes:
    the year rings a bell and the entry does not resolve it.
  - 2022, "Unclassified records classified", is a records event listed as a company milestone (DHLAB-IM-027). A mild
    double take at depth 2, resolved one click away, with the recursion itself at depth 3.
  - The historical terminology supplement now says the milestones, like the heritage page, use the current sense of
    "HAVEN" throughout, so a visitor who reaches it late learns the timeline they read was written retrospectively.
- **On the simplification of technical descriptions**, the only essay without numbers, gains "The 2021 briefing
  summary": a one-page summary that needed two pages of conditions, "still a quarter of the original and, by the
  position below, the correct length". It is signed by the Office of Institutional Coordination.
- **Pedantic over-explanation**, three more instances, each formally correct:
  - Search: "A page that does not contain a term is not returned for it." The empty state itself stays plainly helpful.
  - Site index: "The index is compiled from the pages themselves, so it is as current as they are."
  - Image credits: each photograph "is not a photograph of Data Haven Labs, its premises or its work unless its caption
    says so". This is also the honest statement the photo rules require; no caption says so.
- **Spelling** is now consistently US English in visible copy (behavior, program, colored, gray), as befits an
  organization founded in Florida. Mixed spelling read as carelessness rather than as a device.
- **The assessment** (the homepage's closing call to action, so depth 1) asked in jargon and contradicted the canon:
  "Undetermined" returned RC-400 with "E1 — Characterized", while the environments page promises the assessment "keeps
  the uncertainty on record and doesn't guess". Now:
  - each input is a plain question with the controlled term beneath it ("Will the arrangement itself change?" /
    structural variability), and the continuity options use the four levels from HAVEN at a glance;
  - an ordinary result names the environment in words (Steady, Growing, Shifting, Moving) and the family by name;
  - "Not yet known" returns **OE-X / No family selected**, E0, "That is a result, and it is kept on record ... and the
    absence of a selection is not RC-000." The RC-000 record itself says not to assign it merely because nothing has
    been assigned, so the line is canon; it is also a presupposed negation, reached only by visitors who chose "not yet
    known", and the record it names sits at depth 3.
- **Compare configurations** now shows the two selected families' reference figures above the parameter table. The
  default pair puts the RC-200 boundary diagram beside the RC-300 render of a metal enclosure: a drawing of
  relationships next to what looks like hardware, which is the FAQ's "Is HAVEN hardware or software?" asked visually.
- The pages that send visitors to the assessment no longer say it "keeps the uncertainty on record": the page stores
  nothing, and the sentence could be read as if it did. It "returns it as a result rather than guessing".
- **Recent developments** gains "08 December 2026 · Configuration applicability clarified", describing the assessment
  change. Its last sentence is true and pedantic at once: "Assessments made before the change are not affected, because
  none were recorded." A site that records its own revisions is also one more self-referential record.

## Photographs that earn their keep

Project owner: *"make sure the photos actually earn their keep on the web pages, so they don't just look like square
pictures gratuitously stuck into a page."* Measured before the change: all 31 in-page photographs were the same
391 × 220 box, beside text squeezed to half the measure, alternating left and right whatever the subject. That
sameness is what read as stuck in.

**The rule.** An in-page photograph shows the thing its passage uses as the example (the timetable beside "a train
timetable omits the track geometry", the dual-scale thermometer beside "send 20 degrees Celsius to a system that reads
Fahrenheit"), or it is one of the few deliberate literal devices (the service bell, the fork in the road). Otherwise it
goes. Where a photograph was nearly the example, the passage now names it in one clause:
- Structure: "two neighbors can each own a field and neither own the fence".
- Principles: "A crane rated for forty tonnes lifts nothing in an empty hall."

**Removed:** the floor plan (requirement sources), tangled wiring (change classes), tram crossing (two kinds of
change), organ pipes (maturity), magnifier (scope of a review), switchboard (sampling rates) and the radio dish (a
Fahrenheit/Celsius example it does not show). **Moved:** the world clocks, from AN-034 to the opening of the HAVEN
page, whose first paragraph is "carry the same clock across a time zone and it is wrong the moment it arrives".

**Art direction** (`ART` in `rc14_editorial.py`, rendered by `art_figure` in `build.py`), one treatment per job:
- **Plate:** a band across the reading measure, under the heading, cropped to the named detail. It gets shallower as
  its passage gets shorter (3.6:1 under 260 characters, 3:1 under 480), so a photograph never outweighs its text.
- **Detail:** for upright objects (thermometer, keys, bell, buried-cable sign, a glass extension on old brick).
  - On wide screens it is a slim strip in its own column, exactly as tall as the heading and text beside it, so the
    prose keeps its full measure and short passages leave no gap.
  - On phones it floats beside the sentence with the text running round it.

Prose always keeps its full measure. The image credits now list only photographs the built pages show.

**Second hour of images, under the same rule.** Nine searches; only three photographs passed:
- **Pair:** loose clock gears with the world clocks for the HAVEN opening, in the order the sentence gives them
  ("replace every gear", then "carry the same clock across a time zone").
- **Engagement:** tied, worn record folders for "Drawings and records as they are, not as they should be".
- **404:** a grid of empty pigeonholes beside "The requested address does not correspond to an available record".

**Rejected on sight**, because the passage names none of them: a facade retention, a windsock, an adjustable wrench
("adaptability"), nesting dolls ("levels"), a concrete foundation and a survey benchmark.

## After launch: link previews and the first oddity a skimmer meets

Expected behavior, from the walkthrough after launch: most visitors arrive from a link in a message, on a phone, and
skim "What we do" for well under a minute. Two changes follow from that:
- **Link preview.** Shared links now carry a 1200 × 630 card built from the homepage: the hero photo, the mark, "Better
  systems. Not more systems." and "since 1998". The homepage title matches the headline instead of an old tagline.
  Generator: `source/tools/og_image.js` (writes `public/og-image.jpg`). Behind the `--auth` preview, messaging apps
  cannot fetch the image, so previews show it only once the site is public.
- **What we do, second phone screen:** three figures directly under the intro, because numbers are what skimmers read.
  Areas of development 3; Shared architecture 1; Systems replaced 0, "Components are counted separately." From a
  company whose line is "Better systems. Not more systems.", the zero is a principled boast or an admission, depending
  on the reader. The note points at a record that never appears.

## The General Architecture Overview, made the deepest point

Twenty-nine pages point to DHLAB-AR-001 as the definitive account, so it should be where the maze is deepest: the
place every summary promises will finally explain it. The PDF now has the apparatus of a real standard, written
straight (content in `source/rc14_documents.py`, rendered by `documents.py`; 12 pages became 18):
- **Foreword:** standard wording. It "cancels and replaces revision 4.1, which has been technically revised"; one of
  the listed main changes is a new definition of "this document". Questions go to "the contact named in the relevant
  characterization record".
- **0 General:**
  - Scope: it describes no configuration, realization or environment.
  - Normative references: the documents listed all take this document as their interpretive basis, and undated
    references apply "including any revision issued after this document".
  - Terms: HAVEN is "see DHLAB-CTR-004", which defines it as the architecture described in this document. "This
    document" is the revision in force when the citation is read, with "Note 1 to entry: a citation made before
    revision 4.2 does not refer to 0.3.5".
  - Conformance: nothing conforms to it, and "HAVEN-compliant" has no defined meaning.
  - Reading order: new readers may prefer HAVEN at a glance, which refers back here.
- **Annex A, Summary:** written entirely in section references. It "resolves no question that the body leaves open".
- **Annex B, Questions this document does not answer:** what HAVEN is, what it stands for, hardware or software,
  whether it can be bought, who uses it, what it costs, whether it is complete, which family is best, where to start,
  whether this is the definitive account. Each gets a formal answer that settles nothing, and none claims a client.
- **Annex C, outside the scope:** the last item is the determination of the document's own scope.
- **Revision record:** errata 4.1.1 "corrects" the issue date of revision 4.1, and the record still shows the original.
  "Dates are recorded as issued" sends the reader to the glossary's definition of Date, which explains why.
- **Current documents** carry "Uncontrolled when printed" in the footer, matching the FAQ. The 2020 and 2022 memoranda
  keep their period identity.

Two fixes came with it. The overview's page said revision 4.1 "remains on the revision register", but the register
did not list it; it now does. The page also mentions Annex B.

## The publications, rebuilt as controlled engineering documents

The six PDFs were web pages poured into a single column. They are now typeset like controlled engineering documents
(details: `internal/technical-briefs.md`). The current documents have:
- **A controlled cover:** document number, kind, title, abstract, a document-data table and a graded photo band.
- **A document-control page:** roles by organizational unit (never people), revision history, a verbal-forms table
  after the ISO/IEC Directives, and a notice.
- **Contents with dot leaders and page numbers,** plus lists of figures and tables.
- **Dense justified two-column clauses** set in a static cut of the site's serif, hyphenated, with full-width clause
  headings, figures and tables between column runs.
- **Document apparatus:** ISO-style terms with notes to entry, NOTE and EXAMPLE blocks, boxed requirements with
  verification methods, numbered equations, normative and informative annexes, an automatic requirements summary, a
  bibliography and an index with page numbers.
- **Running headers and footers** with "Page X of Y" and "Uncontrolled when printed".

The 2020 and 2022 memoranda keep a period layout instead: paper tint, a memo header block, numbered paragraphs and the
singular THE DATA HAVEN LAB stamp.

Pages: AR-001 22, RC-002 24, MD-017 25, MD-025 19, IM-019 4, IM-027 4 (98 in all, from 40). Every document defers the
thing a reader wants to another document or a later revision. Each has an annex of questions it does not answer.
RC-002 ends with a 28-row clause correspondence table, and MD-025 explains why its revision 1.4 mapping cannot be made
in reverse (512 designations onto 8 levels).

**Charts throughout (after review).** The set was then modelled on AR-001's density: every current document gained
charts that restate its own tables and clauses as data visualization (bars, horizontal bars, radar profiles, heat
maps, donuts, step lines), each derived at build time from content already present, and an automatic annex,
"Statistical summary of this document", that charts the document's own word counts, requirements, revisions and
citations. Nothing new is introduced; the effort is visible and the information is not. Figures: AR-001 17,
RC-002 21, MD-017 17, MD-025 13, IM-019 2, IM-027 2. Pages: AR-001 24, RC-002 28, MD-017 26, MD-025 21,
IM-019 4, IM-027 4 (107 in all). Any glyph a text face lacks (τ, π, ⟨ ⟩) is now set from the math face.

Content was drafted in parallel, AR-001 here and the rest by helpers working to the written brief. Every module was
checked against the site's canon (`tests/check_briefs.py`, then by reading), and every page was proofed rendered.

## Buried rewards, and beyond engineering (RC15)

Two changes after launch, at the user's request.

**The publications hold the strongest clues, deep down.** `source/brief_addenda.py` adds, to the second half of each
document only, statements a patient reader will find laughable and nobody can show to be wrong:

| Where | What a deep reader finds |
|---|---|
| AR-001 6.1 | RFC 1149 (datagrams by homing bird) cited as a substrate; printing makes it FS-2 |
| AR-001 6.6 | Network practice's layer above the application is characterized at C3; a sixth layer was not added because RFC 1925 says one always can be |
| AR-001 8.2 | The eight fallacies of distributed computing, assumed of the documentation set alone |
| AR-001 10.2 | Weights are not disclosed to the arrangement, in case it reads evaluation records |
| AR-001 11.4 | Nothing is inconsistent with the architecture, so it is not falsifiable and is offered as a reference, not a theory |
| AR-001 12.1 | Gall's law (the architecture is not claimed to work); Conway's law (three domains and two functions, five layers; OIC corresponds to the interfaces) |
| AR-001 Annex B | "Does HAVEN work?", "Has HAVEN ever failed?", cloud, AI, blockchain; a chart of questions answered there, of which one is: "Who uses HAVEN?" |
| AR-001 Annex C | Whether an arrangement needs an architecture: no recorded requirement has said so |
| RC-002 | RC-000 is the most-recorded designation; "works on my machine"; reselection until it agrees; RFC 2119 vs RFC 8174; backups; RC-400 is not four times RC-100, and RC-330 is not the mean of its neighbors |
| MD-017 | Observer effect on records; "nothing changed, twice" after a restart; "works as designed"; significant figures; Brooks's law; CRM holds all four RACI roles (and a 100% donut); a requirement observed as reliably as a law of nature; Hofstadter's law; the method assessed under itself |
| MD-025 | Not a technology readiness scale; the second law; the Peter principle; RMC[7:7:7] never recorded; the documentation set designated RMC[–:4:–]; maturity levels as KPIs |
| IM-019 | The fourth meeting found the first three sufficient; completed within an allocation that was never made |
| IM-027 | The 1999 date review: evidence that nothing was needed and the reason nothing happened |
| Statistics annexes | Error bars omitted; percentages more precise than the classification supports |

New bibliography entries are exact: RFC 793, 1149, 1925, 2119, 8174; *Datamation* (April 1968); *Papers in Monetary
Economics* (1975); *Systemantics* (1975); *The Logic of Scientific Discovery*; *The Mythical Man-Month*; *The Peter
Principle*. Pages: AR-001 24, RC-002 28, MD-017 27, MD-025 21, IM-019 4, IM-027 4 (108).

**The site's double takes now reach other disciplines** (`source/rc15_editorial.py`): a Technology group in the FAQ
(cloud, AI, blockchain, "written in English, with US spelling", open source "for a description that compiles to
nothing", uptime), sprints; glossary terms Backup, Best practice, Legacy, Root cause, Single source of truth,
Stakeholder, Synergy; Conway's law on Organizational structure; ROI on Principles; preferences on Methodology; KPIs on
component-level optimization; an undated roadmap; "please do not tidy them first" on the engagement page; an annual
review found unchanged on Recent developments (whose items are now in date order); backups as hypotheses on
Redundancy; the 1999 check on Our heritage; the ninety-percent task on Technical completion; the robustness principle
on Compatibility; the CAP theorem for two binders on Distributed realization; the speed of light on Foundational
substrate; "all models are wrong" on System model; reproduced once on Validation. The engineering material stays.

## HAVEN is never defined

Project owner: *"What HAVEN is should never be defined, even in the abstract sense. It could be almost anything ...
trying to apply any label to it breaks the 'wait, what?' dissonance."* This reverses part of priority 1 above, which had
given HAVEN at a glance "a substantive sentence" ("A way of describing a system ..."). The rule is now in
`internal/editorial.md`: HAVEN does things and has things, and is never anything.

A visitor should come away knowing a good deal about what HAVEN does and nothing about what kind of thing it is. The
credulous reading still works, because every answer is full of real substance; the suspicious reader notices that
the one thing never said is the thing every page seems to say.

What changed (pages, search index, meta descriptions, alt text and figures, and the Overview PDF):
- **Identity answers decline instead of defining.** FAQ "What is HAVEN?": "The subject of the General Architecture
  Overview", followed by what it does. Hardware or software: "Current documents do not classify it either way"
  (FAQ) and "This document does not classify HAVEN either way" (Annex B.3), which also removes the old contradiction
  between "either, or both" and "Neither". Implementation or architecture: "Neither term is applied to HAVEN in
  current documents", which is now true and checked.
- **The definition loop has no category in it.** AR-001 term 3.1.11 says see CTR-004; the register now says "The subject
  of DHLAB-AR-001"; Annex B says "The subject of this document (3.1.11)".
- **Annex B no longer labels by elimination.** B.2: the name "is used without expansion in all current documents",
  and the supplement records earlier usage of the name (so the pointer no longer promises an expansion). B.4:
  purchase and installation are not defined in the document. B.5: users are not recorded. B.6: cost belongs to a
  realization, and the document describes none.
- **HAVEN in one sentence** keeps its heading and now says everything except what it is: "When something about a
  system changes, HAVEN says what changed, what was kept, and whether what was kept still does its job."
- **Appositions and labels removed:** "share one architecture, HAVEN" (What we do), "Shared architecture" (now
  "Common to all three"), "Our current architecture" (now "Current since 2023"), "A common foundation for different
  applications" (now "Different applications. The same HAVEN."), "The architecture at the heart of our work",
  "The architecture behind our work", "Inside the architecture" (now "Inside HAVEN"), the hub group "The architecture"
  (now "HAVEN"), the configuration spec field "Architecture: HAVEN / Gen 04" (now "Generation"), "the generalized HAVEN
  model" (now "the generalized model of HAVEN"), and heritage's "an expression of", "a foundation" and "an
  architectural framework". Verbs that implied a kind ("HAVEN describes an arrangement") became "keeps four levels
  of an arrangement apart".
- **The late reframe sharpened.** The terminology supplement no longer names the current sense ("the architectural
  sense"): the narrower sense "was withdrawn in Generation 03, and current documents use the name only in its current
  sense". The roadmap's open question is now whether the common reference record "should have a name of its own".

Left as they are, deliberately: "HAVEN is our answer" (the homepage hero: an answer can be anything), the
Overview's title (an overview of HAVEN's general architecture), "One architecture. Multiple possibilities." (HAVEN's
architecture), and "the HAVEN layers". The 2020 and 2022 memoranda keep their release copies; their only mention of
HAVEN is the Overview's title.

## HAVEN, presupposed: category drift

The previous pass removed every label, but the site still pointed to one kind of thing. HAVEN appeared in body text
on few pages outside Company and Technology, always with the same abstract verbs (keeps, starts, stops, gives, says,
uses), so a visitor would still settle on "a framework". Removing labels left the default category in place.

The answer is surplus rather than refusal: umbrella names that are a product, a platform, a practice and a business
unit at once. Nine clauses, one per page and one implied kind per page, each two or more clicks deep (the main-content
link graph is shallow: 20 pages at one click, 47 at two, 15 at three). The ledger is `source/haven_drift.py`, applied
after RC14 by `build.py`:

| Page | Clause | Reading it invites |
|---|---|---|
| Organizational structure | "The team looks after HAVEN itself" (replacing "the generalized framework", an implied label) | something the company looks after |
| Institutional correspondence | "Correspondence addressed to HAVEN is answered by Systems Architecture." | someone or something you can write to |
| Recent developments | "It changes how HAVEN is described, not HAVEN." | something that exists apart from its documents |
| Validation and evaluation | "HAVEN will not compare two rounds whose mix differs." | an agent with rules: software, an AI, a reviewer |
| Interoperability | "Values exchanged over HAVEN carry their units …" | a channel or protocol |
| Generation 01 record | "HAVEN's first-generation cabinets were retired after the 2019 reconciliation …" | server racks, or filing cabinets |
| AN-046 Infrastructure continuity | "HAVEN joins the inventory from the first walkdown." | a participant: a team, a consultant |
| STD-410 (three clicks) | "Classifications made under HAVEN remain under HAVEN after they are revised." | a regime, or a jurisdiction |
| Reserved designation register (three clicks) | a row: HAVEN · Retained | a designation, like RC-000 |

Each reading is rewarded on one page and undercut on another (`TRAPS` in the ledger). The framework reading from the
Technology pages meets "how HAVEN is described, not HAVEN"; the agent reading meets a regime and a register code; the
person reading meets a channel and a set of cabinets. No page contradicts itself, so a credulous reader sees nothing.
The clauses are on web pages only: the publications are written separately (`source/brief_*.py`) and keep to the
never-defined rule without drift.

**The site no longer asks the question for the visitor.** "Is HAVEN hardware or software?" and "Is HAVEN an
implementation or an architecture?" left the FAQ: at two clicks they were active devices, odd to a credulous reader at
once. Both now live only in the Overview's Annex B ("This document does not classify HAVEN.", and a new row: "Neither term
is applied to HAVEN in current documents (clause 1, 3.1.11)", where clause 1 is the scope that "describes the
generalized architecture of HAVEN"). The FAQ keeps "What is
HAVEN?", whose absence would itself be odd, and answers it fluently with what HAVEN does; the "subject of the
Overview" opener from the previous pass is gone from the FAQ and stays in the register and Annex B.1. "Is HAVEN
installed?" stays: it presupposes installability, one more reading, without asking about category.

`tests/check_haven.py` now also checks the ledger: every clause is present in the built page, no page holds two, and
none is fewer than two clicks from the homepage through page content.

**Decisions to revisit after visitor testing** (the debrief now asks what kind of thing HAVEN is, and from which page):
- If testers converge on one kind, find which clause is doing it and weaken it, or strengthen its undercut.
- If nobody notices any drift, the clauses are on pages testers do not reach; move one or two from three clicks to two.
- If the correspondence clause reads as a joke rather than routing, cut it: it is the one closest to a punchline.

**After merging the rebuilt publications.** The rebuild (above) had been written from the Overview as it stood before
the never-defined pass, so the rule was ported into the new content: AR-001 (abstract, scope, reading order, the note
to 3.1.11, Annex A and the Annex B table, with the new implementation-or-architecture row), MD-017 (abstract and its
abbreviation list, whose note now reads "HAVEN is used without expansion"), MD-025 (scope, and C.7, which no longer
says the document "does not assess an architecture"), RC-002 ("generation 04 of HAVEN" throughout) and IM-019, whose
2020 terminology table gives the subsequent usage as "HAVEN, unqualified" rather than "HAVEN (the architecture)". The
Generation 02 sense, the common reference record, is history and stays stated. Page counts are unchanged; the
statistical summary annexes recount themselves; the four changed covers were regenerated.


**After merging RC15.** RC15's Technology group in the FAQ and its five new Annex B rows answered by calling HAVEN an
architecture ("HAVEN is an architecture, and an architecture is not hosted anywhere"; "a description that compiles to
nothing"; "An architecture is not operated"). The jokes stay, moved onto arrangements and records: hosting and uptime
are recorded for arrangements, "the same courtesy is extended to HAVEN" when a component is called intelligent, the
records are the filing system, its documents are written in English with US spelling, and no license for HAVEN has
been requested or refused. In Annex B, "Does HAVEN work?" is answered about the architecture of HAVEN, which 12.1
relies on, and leaves HAVEN itself unanswered. Page counts are unchanged (108).
