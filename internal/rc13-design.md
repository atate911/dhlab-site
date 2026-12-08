# RC13 design pass

## Problem
RC12 read as a generic documentation template. The cause was mostly the stylesheet: about 53 KB of layered RC4–RC12 overrides that set the same properties in conflicting ways (`.prose p` alone had three sizes and two families). It also used system fonts throughout, small type in narrow columns on a wide canvas, tracked all-caps monospace labels above almost every heading, arrows on every link, and a heavy dark footer.

## Approach
- `public/site.css` is rewritten from scratch as a single file of about 20 KB. Every class emitted by build.py, rc10_home.py and site.js is covered.
- **Signature element:** the navy page head. Each interior page opens on a navy title block with a semi-condensed Archivo headline. The lead photograph sits across the band's lower edge, so the head and body read as one sheet. Pages without a photograph get a shorter band.
- **Palette:** brand standards only.
  - Navy #101c25 and porcelain #e9eff2.
  - Signal green #b6d47b is used on navy only.
  - A deeper green, #56751c, is used for link underlines and focus rings on white.
  - The heritage pair (#514d40 on #eeeae0) is used for archive pages and the homepage heritage band.
- **Type:**
  - Archivo (variable width and weight) for the institution.
  - Source Serif 4 for archive records, technical perspectives and the heritage band.
  - Both fonts are self-hosted WOFF2 files, about 340 KB in total; Archivo is preloaded.
- **Structure as information:**
  - Tables are drawn like title-block schedules, with a heavy top rule and hairline rows.
  - Document-control strips are outlined cells.
  - Related pages are rule-separated rows rather than boxed cards.
  - All-caps labels and decorative arrows are removed. Section names are kept in sentence case where they help, on cross-section related links.
- **Specification pages:** the family render and parameter schedule sit side by side as a spec sheet. The variant schedule now follows the sheet instead of preceding the image.
- **Resources register:** shows 8 records, plus a "Show all" button and a filter.
- **Footer:** light porcelain instead of navy.
- **Accessibility and behaviour:**
  - Responsive from 320 px.
  - Visible focus rings everywhere, in signal green on navy.
  - Reduced motion is respected and a print stylesheet is included.

## Template changes
- **build.py:**
  - Adds the page-head header and a `kind-*` class on the interior wrapper.
  - Adds the spec-sheet wrapper and moves the variant schedule after it.
  - Uses sentence-case labels and drops arrows from links.
  - Rewrites the publication links and the 404 links as a list.
  - Preloads the font.
- **rc10_home.py:** removes the homepage eyebrow labels, arrows and the redundant demo heading.
- **site.js:** adds the collapsed register, sentence-case result labels and drops arrows.

## Homepage (RC13, second pass)
The brief was a corporate homepage on the scale of a Fortune 500 company.
- **Hero:**
  - A full-screen photograph of a highway interchange at night, chosen as an image of many routes held in one structure.
  - The header floats over it, with a two-line condensed headline.
  - The single load animation: the photograph settles and the headline rises. It is disabled under reduced motion.
- **Feature strip:** three featured items along the foot of the hero: the current technical update, a perspective and the Convergence Initiative.
- **Statement and facts band:** the facts come only from existing site content: founded 1998, five cities, eight disciplines, HAVEN generation 04. There are no revenue, client or headcount claims.
- **Areas of development:** three full-height photographic panels.
- **HAVEN section:** the architecture diagram and the interactive network example, on navy.
- **Heritage band:** a full-width photograph of the Sunshine Skyway Bridge, Tampa Bay, with a cream serif card and the early-computer inset.
- **Technical library and closing band.**
- **New Unsplash photos:**
  - us-interchange (Justin Zhu)
  - us-skyway (Joseph Corl)
  - us-pylons (Casey Horner)

  Hero-grade files are 2560 px wide, with 960 px renditions for phones served through srcset.
- **Retired:** us-causeway.

## Wordmark
- **Typeface:** Syncopate Bold capitals with 0.08 em tracking, chosen by the client over Michroma and an earlier Chakra Petch version.
- **Why:** a wide, low, engineered capital that keeps its weight at header size; Michroma's thin strokes faded over the hero photograph.
- **Alternates:** the Michroma and Chakra Petch versions are kept in internal/wordmark-alternates.
- **Files:** outlined to SVG, so no web font is loaded for the logo:
  - public/wordmark-light.svg, for the navy header
  - public/wordmark-dark.svg, for the porcelain footer
- **Descriptor:** "Advanced systems development" stays as live Archivo text beneath the wordmark.
- **Licence:** Syncopate, Michroma and Chakra Petch are under the SIL Open Font License; see internal/font-licenses.
- **Alternatives:** the shortlist of alternatives was reviewed as a specimen sheet: Oxanium, Michroma, Archivo Expanded and condensed, Big Shoulders, Saira Stencil, Syncopate, Unbounded, Red Hat Display and Tomorrow.

## Photo captions
- **Change:** visible labels such as "Rail yard" and "Printed circuit board" were removed from photographs. They stated the obvious and cluttered the page.
- **Alt text:** every photo keeps its descriptive alt text.
- **Kept:** the five city photographs keep their captions (Melbourne, Boston, Little Rock, Jacksonville, Portland), because the place is part of the company story and isn't evident from the picture.
- **Unchanged:** diagram and render captions such as "Representative family visualization…" are technical notes and stay.
- **How:** controlled by `CAPTIONED` in source/rc7_editorial.py.

## Polish pass
- **Sticky header:** the header stays at the top while scrolling and gains a soft shadow. On the homepage it starts transparent over the photograph and turns solid navy, slightly shorter, once the page scrolls.
- **Page fades:** a 0.2 s cross-fade between pages using cross-document view transitions. The header holds still and the page beneath it changes. It is disabled under reduced motion, and browsers without support simply navigate.
- **On this page:** pages with four or more sections get a contents list under the section navigation, 44 pages in all. The current section is highlighted as you read. Every section heading now has a stable id, so sections can be linked directly. The list is hidden on phones.
- **Reading time:** technical perspective articles show a reading time in the page head.
- **Search:** suggested searches, highlighted matches, the section each result belongs to, and a helpful empty state.
- **Finishes:** signal-green text selection, balanced paragraph endings (text-wrap: pretty), and anchor jumps that land clear of the sticky header.

## More photographs (RC13)
- **Pages illustrated:** 13 narrative pages that had no photograph now have a lead image:
  - the six Perspectives articles
  - four Applications pages
  - Engineering methodology and Validation
  - Recent developments
- **Edits:**
  - The caliper photograph was cropped to remove a manufacturer's name.
  - A contractor's sign on one tower crane was retouched out.
- **Rejected:** a laboratory photograph was rejected because it showed a real university's lab, which could be read as the company's own premises.
- **Credits:** all new photographs are credited on /image-credits/.

## Mobile pass
- **Audit:** every page was audited on emulated iPhone SE, iPhone 13, Pixel 7, a 320 px phone and iPad mini. The audit script lives in the session scratchpad, not the project. It checks for:
  - horizontal overflow
  - elements wider than the screen
  - tap targets under 44 px
  - text under 12 px
  - inputs under 16 px, which make iOS zoom
  - broken images
  - script errors
- **Results:** everything passes except one footer cell in the inventory, which measures exactly 44 px.
- **Fixes:**
  - A touch stylesheet gives every control a finger-sized target: header buttons, breadcrumbs, the "In this section" toggle and its links, footer links, site-index links, register results, variant links, search chips, demo buttons, the maturity sliders and homepage text links. Padding is paired with equal negative margins where the visual spacing had to stay the same.
  - The header is a single 64 px row at every width from 320 px up. On phones the menu button is icon-only, with "Menu" kept for screen readers, and the wordmark steps down at 600, 400 and 359 px.
  - An open menu always has a solid navy header, including over the homepage photograph.
  - Short codes such as OE-C no longer break at the hyphen in tables, using no-wrap cells so page search still finds them.
  - Tool panels use tighter padding on phones so comparison tables fit.
  - The assessment button now has a proper style.

## Visual and artwork pass
**House grade.** Every photograph now passes through one grade, run by `source/tools/photo_grade.py` from ungraded masters in `source/photo-masters/`, so it never stacks.
- **Institutional grade (most of the site):**
  - colour muted, most of all in the highlights, which calms bright skies
  - shadows cooled toward brand navy #101c25
  - highlights held neutral-cool
  - gentle highlight roll-off and black lift
- **Heritage grade (heritage, history and archive photographs):**
  - colour muted further
  - shadows warmed toward heritage ink #514d40
  - highlights warmed toward heritage paper #eeeae0
- **Black-and-white masters:** stay monochrome. The toning ties them in.
- **Extra muting:** four unusually saturated masters (insulators, rivers, Portland, Little Rock) get extra muting.

**Focal points.** `FOCUS` in `source/rc12_photos.py` sets an object-position per photo. Subjects then stay in frame in the 4:3 desktop page head, the 21:9 phone banner and the 4:5 homepage panels.

**Replacements:**

| Where | Was | Now | Why |
|---|---|---|---|
| Heritage (Melbourne) | Street sign showing a real office building | Melbourne Beach, its location verified through the Unsplash API | The old photo risked being read as company premises |
| Technology | Stock circuit board | Transmission towers at dusk | Fits the brand navy |
| Substrate layer | — | The circuit board | Matches the subject |
| Organizational structure | Glare-damaged technical drawing | Space-frame roof | Image quality |
| Perspectives | Busy rainbow library | Graph paper of calculations with a pocket watch | A chalkboard candidate was rejected because people's names were written on it |
| Heritage hero | Old computer, used three times | Sunshine Skyway | Duplication; the homepage heritage band now leads to a matching page |
| Institutional archive | — | Card-index cabinets | Moved from a heritage section |
| Caliper | Upscaled crop | Re-cropped from the 4K original | Sharp, still clear of the maker's name |

**New lead photos:** Organizational continuity (steel joint) and Institutional correspondence (empty-ish mail rack).

**Homepage panels:** each panel now shows the lead photo of the page it links to: Technology → towers, Development → oscilloscope, Applications → rail yard.

**Generated artwork (`source/rc13_visuals.py`):**
- **HAVEN layer pages:** substrate, RIC, SCL and ARL open with the five-layer model, their own plane lit in signal green with a faint green fill. These are generated at build time from the architecture diagram.
- **Controlled documents:**
  - Each record page (AR-001, RC-002, MD-017, MD-025, IM-019, IM-027) shows a cover card: a cover thumbnail rendered from the release PDF, the reference, the revision, a Download PDF button and the true file size.
  - The resources and archive publication lists carry small covers.
  - Covers keep the publication-era masthead, as the brand standards require.

**Build:**
- The release PDFs now live in `source/release-pdfs/`. The build restores them after regenerating, so the manual copy step is gone.
- The build removes retired files from `site/assets/`.

## Art direction pass (seven changes)
1. **Three header modes (`source/rc13_layout.py`):**
   - **Cinematic:** the six section landings and Heritage. The lead photo fills the head, with the title set over it.
   - **Split:** second-level pages (unchanged).
   - **Document:** standards, archive records and registers. A drafting-grid band with a document-control strip (reference, revision, issue date, status, custodian) parsed from the deck. The old record strip is dropped there.
   - **Plain:** tools and utility pages.
2. **Heritage as a photo essay:**
   - No sidebar.
   - Each city is a full-bleed band with the name set large in serif over the image.
   - The four HAVEN generations become a timeline.
   - The reading measure is 680 px.

   What we do becomes a triptych (drafting, oscillograph, insulators at 4:5). The Convergence Initiative uses the same essay layout.
3. **Breakouts:** 21:9 photographs that leave the text column and run to the page edge (`INTERLUDES` in `source/rc12_photos.py`):

   | Page | Photo |
   |---|---|
   | HAVEN | footbridge, after the bridge analogy |
   | HAVEN in practice | control room |
   | Engineering methodology | drafting hands |
   | Technical completion | tunnel |
   | About | arched hall |
   | Principles | long hallway |
4. **New photography:** six human-scale, environmental photographs (figures distant, silhouetted or seen from behind). The Perspectives close-ups were kept, because the duotone (item 6) turned them into a coherent series.
5. **Captions as composition:** location labels sit on a hairline anchored to the image edge on the bands. Other figure captions use the same hairline prefix.
6. **Branded duotone:** the Perspectives essays use a navy-to-porcelain duotone with signal green in the top highlights, built from colour-map stops (`DUOTONE` in photo_grade.py).
7. **Motion:** one idea. Large photographs wipe up and settle from a slight scale as they enter view. It is added by script only when motion is allowed, so without script or with reduced motion nothing moves.

**Brand harmony.** The house grade now starts by tempering hues that conflict with the colour map, in OKLab:
- vivid reds and oranges go toward ochre
- magentas go toward steel
- cyans go toward steel blue
- true greens go toward signal green

Measured share of vivid brand-conflicting pixels: masters 1.3%, previous grade 0.1%, now 0.0%.

**High-resolution masters:** 13 photographs used full-bleed now have 2560 px masters with 960 px phone renditions, aligned to their earlier framing by image matching.

## Colour map
`source/brand/colors.py` is the single source for the colour map. It writes:
- `source/brand/colors.json`
- the token block in public/site.css (between the `@color-map` markers)
- `internal/brand-color-map.html`, the visual specification

What it contains:
- **Families:** four 11-step OKLab scales (navy primary, steel neutral, signal accent, heritage), with anchors at the original brand colours.
- **Functional set:** success, warning, danger and info.
- **Data visualization:** categorical, sequential and diverging palettes.
- **Guidance:** usage proportions, contrast-checked text pairings and rules, including the photography rule the harmony grade enforces.
- **Role aliases:** the site's tokens (--ink, --signal, --slate…) are now aliases onto the scales.

## Second art-direction pass (client notes)
**Fewer bridges.** Five bridge photographs were retired: Skyway, truss, pylon cables, bridge sections and footbridge. The river-under-a-bridge photo was also replaced.
- **Heritage cities:** Little Rock, Jacksonville and Portland now use city views without bridges: the downtown tower and spire, the night skyline, and Portland under Mount Hood. Each location was verified through the API.
- **Heritage page header:** a nineteenth-century engraved map of Oregon (New York Public Library via Unsplash).
- **Homepage heritage band:** Melbourne Beach.
- **Replacements:**

  | Page | Was | Now |
  |---|---|---|
  | Principles | truss | spirit level |
  | Redundancy essay | pylon cables | twin smokestacks |
  | Integration | bridge sections | railway coupling |
  | HAVEN breakout | footbridge | curved concrete passage |
  | Convergence | river under a bridge | braided river |

**Signal green restored.** The harmony grade no longer tempers greens, teals and cyans. Only vivid reds, oranges and magentas are adjusted. Greens sit naturally beside signal green.

**Diagrams redrawn (`source/rc13_diagrams.py`):**
- **HAVEN architecture:** an isometric five-plate model. Each layer has its own texture: substrate grid, relationship network, continuity tracks, adaptive contours, application tiles. It has inter-layer connectors, a floor shadow, and labels with code and full name. Lit versions are generated per layer and drive the layer pages and the explorer.
- **Network demonstration:** the same topology and states, with an organic layout, glow on the bridging link, flowing dashes, and group B turning ochre when it is cut off.
- **New identity diagram** (equipment moves rooms; record-keyed link breaks; relationship survives) on HAVEN at a glance.

**Key pages:** About, What we do and HAVEN at a glance are designed pages built from `source/rc13_keypages.py`. The brief is in internal/rc13-key-pages.md.

**Typography:** the stylesheet's 42 sizes, 14 weights and 14 widths were rationalized to the token system in source/brand/typography.py. Rendered type across 14 sample pages went from 82 combinations to 39. The homepage statement and the key-page statements moved to the serif voice.
