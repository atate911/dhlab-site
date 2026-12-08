# RC1 closeout

- First-impression copy: homepage, organization, technology, applications and configuration portfolio rewritten or tightened; HAVEN and resources introductions clarified. Prominent links lead to technology and applications, not the more eccentric archive entries.
- Applicability calculator: environment determines its typical family; mismatched continuity requirements return E0 rather than a misleading E1. Changing an input clears stale results. Search prioritizes titles and designations.
- PDF generation: current copy, no raw authored hyperlink syntax; clickable absolute references, improved section pagination. Six publications, 35 pages. All 112 production-domain PDF links checked against generated paths. Visual contact sheet inspected; some short final pages remain by design/layout.
- Mobile section navigation collapses initially, with usable disclosure. Skip link, current navigation state, table keyboard focus and visible focus treatment. These are targeted improvements, not an accessibility certification.
- Production metadata, XML sitemap, robots.txt, custom 404 and example server configuration. The public search index excludes private editorial metadata.

## Checks passed

- 79 reachable content pages, single H1 and unique IDs per page, all local hyperlinks and fragments; 103 endpoints returned HTTP 200 via a local HTTP server (custom 404 asset checked as a file; host-level 404 status not tested).
- JavaScript syntax validation.
- Chromium: 16 representative pages at 1280, 390 and 320px (48 render checks), no horizontal document overflow or broken local images; no observed script exceptions. Search ranking and no-results, comparison, five environment classification paths and one continuity-conflict case, maturity controls, FAQ and resource filter, mobile section navigation passed.
- Six PDFs render and have no raw internal Markdown links; their production-domain targets exist in the generated site.

## Remaining checks

Chromium testing used injected HTML/assets because the environment blocked browser HTTP navigation. Actual browser-based live page navigation, host-specific TLS/404/security-header behavior, full accessibility audit, other browser engines and human visitor responses remain unverified. No public deployment has occurred. The private reader-test guide defines the creative acceptance criteria; no empirical suspicion curve is claimed.
