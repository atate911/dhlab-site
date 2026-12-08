# RC9 private design and copy review

Reviewed 2026-12-07: public HTML/text extracts and available visual references, not an exhaustive live pixel audit. External sites' exact image-to-text area ratios were not measured. Anduril's public page required JavaScript; Palantir's product landing page was not extractable, but the Foundry documentation was.

| Reference | Observable organization | Applied design decision |
|---|---|---|
| https://www.asml.com/en and https://www.asml.com/en/company/about-asml | Direct corporate identity, short modules, visual links, distinct company/history/location/technology/product sections | Company label in main navigation; short corporate summary; full heritage as separate page |
| https://www.asml.com/en/products | Separate product-family navigation and overview | Lead with HAVEN, then its layers and configurations; reserve detailed hardware illustrations for family pages |
| https://www.ibm.com/quantum and https://www.ibm.com/quantum/hardware | Named platform, architecture/roadmap, explanatory graphics, short product modules, technical learning resources | Named generation on homepage, technical update bar, diagrams and interactive graph, separate resource library |
| https://www.sri.com/ and https://www.sri.com/about-us/ | Cross-disciplinary identity, research areas, institutional history and editorial stories | Distinct capabilities and heritage destinations; technical articles surfaced independently |
| https://www.palantir.com/docs/foundry/platform-overview | Extensive hierarchical documentation and topic-specific navigation | Keep sidebar and metadata on reference pages; do not impose the documentation template on corporate features |
| https://www.red-dot.org/project/ibm-quantum-72979 | Published visual design reference (not a current live screenshot) | Asymmetric hero composition, restraint, typography, image as substantive module |

No third-party wording, company logos or photographs copied. Existing local concept imagery reused, not genuine facilities/staff imagery. Desktop hero: image occupies 56% of the combined text/image column widths (633 / (633+497) CSS px at 1280px viewport); this is a design decision, not an industry statistic. Body copy uses roughly one or two short paragraphs per public module; no fixed ratio is imposed on technical reference pages.

Word counts using visible main text on homepage and lead/prose sections on interior pages, including headings, excluding related cards on interior pages: homepage 515→438; company 263→108; capabilities 275→144; short history 156→99; convergence 1017→289; technology 200→91; HAVEN overview 181→117; applications 295→86; development 150→87; resources 118→31; perspectives 83→32. Some counts include inline links. This is an editorial density measure, not an AI-detection test. Long heritage and technical documents remain available. No artificial delays, tracking or navigation traps. Visitor testing should be voluntary and debrief the fictional nature of the project.
