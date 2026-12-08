"""RC11 pass: remove rendered interior concept imagery, trim related-link blocks, align labels.

Applied last, after apply_rc10. See internal/rc11-changes.md.
"""
import re
import rc7_editorial

# The eight rendered "institutional environment" images (curved glass building, holographic
# screens, wall signage) read as synthetic within seconds. They are no longer used anywhere.
RETIRED_PHOTOS = {'campus', 'atrium', 'briefing', 'workshop', 'research', 'operations', 'generations', 'summit'}

# Landscape images keep a plain place caption. The founding image depicts invented people as if
# documentary, so it keeps its "illustrative reconstruction" label.
CITY_CAPTIONS = {
    'melbourne': 'Melbourne, Florida',
    'boston': 'Boston, Massachusetts',
    'little-rock': 'Little Rock, Arkansas',
    'jacksonville': 'Jacksonville, Florida',
    'portland': 'Portland, Oregon',
}

RELATED_LIMIT = 4

# Hand-picked related links for the pages a first-time visitor is most likely to reach.
CURATED = {
    'organization': ['organization/capabilities', 'organization/heritage', 'technology/haven', 'organization/structure'],
    'organization/history': ['organization/heritage', 'organization/convergence', 'technology/haven', 'organization/capabilities'],
    'organization/heritage': ['organization/convergence', 'resources/archive/reconciliation', 'resources/archive/gen-01', 'organization/principles'],
    'organization/convergence': ['resources/archive/reconciliation', 'organization/heritage', 'perspectives/compatibility', 'technology/haven'],
    'organization/capabilities': ['technology/haven', 'applications/in-practice', 'development/methodology', 'technology/configurations/assess'],
    'technology': ['technology/at-a-glance', 'resources/architecture-reference', 'technology/limitations', 'perspectives/local-optimization'],
    'technology/at-a-glance': ['applications/in-practice', 'technology/configurations/compare', 'technology/configurations/assess', 'resources/faq'],
    'technology/haven': ['technology/at-a-glance', 'technology/configurations', 'technology/limitations', 'resources/architecture-reference'],
    'applications': ['applications/in-practice', 'applications/environments', 'technology/configurations/assess', 'development/transition-reference'],
    'applications/in-practice': ['technology/configurations/assess', 'development/transition-reference', 'perspectives/system-model', 'applications/environments'],
    'development': ['development/methodology', 'development/deliverables', 'development/validation', 'perspectives/technical-completion'],
}


def _inline_targets(d):
    text = ' '.join(t for _, t in d['sections'])
    found = set(re.findall(r'\]\(([a-z0-9/-]+)\)', text))
    found.update(d.get('answer_links', {}).values())
    found.update(t for t, _ in d.get('reading_refs', []))
    return found


def apply_rc11(P):
    for d in P.values():
        if d.get('hero') in RETIRED_PHOTOS:
            d.pop('hero')
        if d.get('closing_photo') in RETIRED_PHOTOS:
            d.pop('closing_photo')
        if 'photos' in d:
            d['photos'] = {h: k for h, k in d['photos'].items() if k not in RETIRED_PHOTOS}
            if not d['photos']:
                d.pop('photos')

    for key, caption in CITY_CAPTIONS.items():
        alt, _ = rc7_editorial.PHOTOS[key]
        rc7_editorial.PHOTOS[key] = (alt, caption)

    # "Our story" previously shared its description with "Our heritage".
    P['organization/history']['deck'] = 'Data Haven Labs in brief, from 1998 to the fourth generation of HAVEN.'

    for path, d in P.items():
        if path in CURATED:
            picks = CURATED[path]
            assert all(p in P and p != path for p in picks), path
            d['links'] = picks
            continue
        inline = _inline_targets(d)
        fresh = [p for p in d['links'] if p not in inline and p != path]
        # Fall back to the original order if inline links already cover almost everything.
        if len(fresh) < 2:
            fresh = [p for p in d['links'] if p != path]
        d['links'] = fresh[:RELATED_LIMIT]
