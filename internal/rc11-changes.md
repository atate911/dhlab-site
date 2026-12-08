# RC11: imagery, related links, labels

Applied as a final pass in `source/rc11_editorial.py`, plus edits to `source/build.py`, `source/rc10_home.py`, `source/homepage.py` (arrow only), `public/site.js` (arrows only) and `public/site.css` (appended rule).

## Imagery
- Retired the eight rendered interior images (campus, atrium, briefing, workshop, research, operations, generations, summit). They showed the same curved glass building with holographic screens and wall signage, read as synthetic within seconds, and raised suspicion before the prose had built curiosity. Files deleted from `public/` and `site/assets/`.
- Homepage hero is now the Melbourne, Florida image. The three "Areas of development" cards are text-only and numbered 01–03.
- City images have a plain place caption. The 1998 founding image keeps "illustrative reconstruction" because it shows invented people as if it were a documentary photo.
- Feature pages that used the retired images are now text-only.

## Related links
- Every "Related information" block has at most four cards (previously up to 22). Links already given inline in the page text are skipped. Eleven first-contact pages have hand-picked links (`CURATED`).
- Every card has an action label: either its existing specific one, or a per-section default.

## Labels
- "Company" is used consistently in the menu, breadcrumbs, section kicker, card labels, footer and site index (URLs remain /organization/).
- Internal links use → rather than ↗. Breadcrumb, footer and site-index links have no arrow.
- "Our story" has its own description (it previously duplicated "Our heritage").
- The 404 page no longer declares a canonical URL for a /404/ path that doesn't exist.

## Checks
`tests/verify_release.py` passes (115 HTTP endpoints, down from 123 after removing eight images). JavaScript syntax passes. 18 pages were loaded over real HTTP at 1280px and 390px: no script errors, no horizontal overflow. The PDFs are unchanged: a rebuild differed only in metadata, so the RC10 files were kept.
