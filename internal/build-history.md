# Data Haven Labs — development build 0.9d

Self-contained static website, 79 HTML pages and six technical PDFs. No runtime dependencies or external services are required.

## Preview

```sh
python3 -m http.server 8080 --directory site
```

Open http://localhost:8080. Serve from the domain root; navigation uses root-relative URLs. For deployment, copy only `site/` to the web root. Keep source and internal notes private.

## Edit and rebuild

Python 3.9+ and ReportLab are needed to regenerate the site and PDF publications:

```sh
python3 -m pip install reportlab
python3 source/build.py
```

Edit `source/content.py` for pages and models, `source/documents.py` for publication definitions and PDF layout, `source/build.py` for HTML templates, and `public/site.css` or `public/site.js` for styling and utilities. The build generates the publications in `public/`, copies assets to `site/assets/`, and validates local HTML links. Search uses a local index and does not send queries anywhere.

## Build 0.4

Six downloadable PDFs with revision metadata, internal reference records, and associated document links. The resource center, revision register, archive and individual document pages expose actual downloads. PDF cross-references use the intended production domain dhlab.us and will resolve there only after deployment. Publications remain introductory editions, adapted from the existing website content with selected additional technical examples. Custom photorealistic equipment imagery, final branding, expanded standards, and comprehensive live HTTP browser testing remain outstanding. No public deployment has been performed.

## Build 0.5

Three application notes, expanded architectural and evaluation explanations, worked technical examples, fuller editorial essays, and contextual inline links. Editorial changes are maintained in `source/editorial.py` and applied by the build script. All 54 HTML pages pass local link validation; JavaScript passes syntax validation. Browser interaction and visual regression testing remain pending. No public deployment.

## Build 0.6

Five page archetypes (application bulletin, specification, controlled standard, archival record, journal article), eleven individually linked RC variant specifications, four family schedules, and three complete web-based internal standards (210, 310, 410) with a standards index. Source additions are in `source/depth.py`. Existing PDFs and family-level equipment artwork are retained; variant-specific imagery is not yet available. All 69 HTML pages passed local link validation. No public deployment.

QA: JavaScript syntax check passed. Five archetypes rendered in Chromium using locally injected HTML/CSS/SVG; mobile horizontal-overflow checks passed. Browser HTTP navigation is blocked by the environment, so live navigation and interaction regression testing remain outstanding.

## Build 0.7

Four new historical records (three architectural generations and a historical terminology supplement), expanded chronological narrative, 14 linked revision entries, 19 FAQ answers, and 33 controlled terminology definitions. Original AI-generated fictional equipment visualizations for RC-100/200/300/400 appear on the homepage, portfolio and family pages; schematic drawings remain on individual variant pages. All four WebP assets are local and included in the source distribution. Historical revision entries refer to web summaries, not newly created historical PDFs. See `source/history.py` for the additional content and revision data. No public deployment.

QA: 73 generated pages passed local link validation; JS syntax passed. Chromium HTTP navigation blocked by administrator policy; injected static rendering checks used instead. Full live interaction regression remains pending.

## Build 0.8
Refined current and historical institutional marks, favicon and private brand standards; three original technical perspectives (redundancy, compatibility/interoperability, technical completion); fourteen interpretive reference sections and shorter variant navigation. See `source/refinement.py` and `internal/brand-standards.md`. Static validation: 76 pages, all reachable from the homepage; the eight planned technical-route transitions verified; JavaScript syntax passed. Browser HTTP navigation remains blocked by administrator policy. Existing PDFs retained. No public deployment.

## Build 0.9a — Curiosity-led editorial pass
Seven existing pages rewritten, three new reference destinations (technical deliverables, technical limitations, configuration transition). Explicit contextual hyperlinks are authored in `source/curiosity.py`; `source/build.py` renders them and strips markup from the search index. Homepage FAQ promotion reduced. 79 HTML pages passed local link validation; JavaScript syntax checked. No new browser or human visitor testing; existing PDFs unchanged in substance. Further subsystem and variant-specific rewriting remains planned. No deployment.

## Build 0.9b — Accessible promotional and technical prose
Homepage and 33 content records revised (see internal/prose-review-0.9b.md for the measured register). The new editorial layer is source/prose_review.py. All eleven variant descriptions are individually authored. No new destinations or publications. Static link and JS syntax checks passed; human reader testing and browser regression remain outstanding. No deployment.

## Build 0.9c — Applications and deeper editorial revision
Revised applications, deliverables, selected FAQ answers, archival reconciliation and memoranda, documentation precedence and standards guidance. See `source/final_editorial.py` and `internal/prose-review-0.9c.md`. No new pages. Static links and JS syntax passed; PDFs retain the earlier editorial treatment. This is a feature-complete private preview, not a release-tested production edition. Human visitor testing, comprehensive browser regression, publication synchronization and production deployment remain outstanding. Publish only `site/`; never publish `source/` or `internal/`.

## Build 0.9d — Web editorial closeout
Final scoped pass over public-facing, technical and archival web prose, including differentiated variant qualifications, historical narrative, methodology examples, and contextual links from every editorial content page. See `source/release_editorial.py` and `internal/editorial-closeout-0.9d.md`. 79 pages, all reachable; 287 contextual prose/FAQ links across 76 editorial pages, 249 distinct directed contextual edges. Static link and JavaScript syntax checks passed. No new pages, no PDF editorial changes, no new browser or human visitor testing, no deployment. Publish only `site/`.
