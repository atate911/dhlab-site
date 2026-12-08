"""RC12 pass: real photographs from Unsplash.

Replaces the generated city and founding images, and returns photography to pages whose
generated interiors were retired in RC11. Every photo was found through the Unsplash API,
its download registered through the API's download endpoint, and saved into public/ as a
16:9 1440x810 WebP. Credits are rendered on /image-credits/, linked from every footer.
"""
from html import escape as e
from pathlib import Path
import rc7_editorial

PUBLIC = Path(__file__).resolve().parents[1] / 'public'
UTM = '?utm_source=dhlab&utm_medium=referral'

# key: (alt text, caption, photographer, Unsplash username, photo id)
PHOTOS = {
    'us-interchange': ('Aerial view of a multi-level highway interchange at night, its ramps lit in white', 'Highway interchange at night', 'Justin Zhu', 'justinabox', 'r3R6KYnG8pI'),
    'us-pylons': ('Electricity transmission towers against an evening sky', 'Transmission towers at dusk', 'Casey Horner', 'mischievous_penguins', 'GWA6uxWSNaQ'),
    'us-melbourne': ('Sandy beach with dunes and palms at Melbourne Beach, Florida', 'Melbourne Beach, Florida', 'Sam Keefe', 'skeefe', 'Z5OB5iX5L-k'),
    'us-boston': ('Boston skyline at sunset from the Charles River Esplanade', 'Charles River Esplanade, Boston', 'G Schwan', 'gschwan', 'ngBo99atXqc'),
    'us-little-rock': ('Downtown Little Rock with its historic tower and church spire', 'Downtown Little Rock', 'Artina Blackmon', 'art_in_artina', 'Fq-HbTafNKo'),
    'us-jacksonville': ('The Jacksonville skyline at night, reflected in the St. Johns River', 'St. Johns River, Jacksonville', 'Richard Sagredo', 'sagredophotography', 'Oc6qoX6zMUY'),
    'us-portland': ('Portland from the hills, with Mount Hood on the horizon', 'Portland, with Mount Hood', 'Trang Nguyen', 'trangpdx', 'w1X8gY5dcH4'),
    'us-vintage': ('A beige CRT monitor on a desktop computer', 'Early desktop computer', 'Niklas König', 'nottwentyseven', 'CkvEbt2U-70'),
    'us-drafting': ('Drafting table with rolled drawings and instruments', 'Drafting table', 'Gallen-Kallelan Museon', 'gallenkallelan', 'KFRS0B2q05I'),
    'us-circuit': ('Close-up of a dark blue printed circuit board', 'Printed circuit board', 'Vishnu Mohanan', 'vishnumaiea', 'pfR18JNEMv8'),
    'us-railyard': ('Aerial view of a rail yard with parallel tracks and trains', 'Rail yard', 'Raymond Kotewicz', 'raymondkotewicz', 'ixT3EbEidyg'),
    'us-oscilloscope': ('Time-base controls on an analogue oscilloscope', 'Oscilloscope time-base controls', 'Bonnie Kittle', 'bonniekdesign', 'RhMA1Oh-r_g'),
    'us-oscillograph': ('Front panel of a dual-beam oscillograph', 'Dual-beam oscillograph', 'K8', '_k8_', '5tuU44e_2e0'),
    'us-insulators': ('Insulators and connections on a power transformer', 'Transformer insulators', 'American Public Power Association', 'publicpowerorg', 'dR3Fb6dBEc0'),
    'us-confluence': ('Aerial view of two streams joining', 'Confluence', 'Marco Canepa', 'snarco93', 'E7bBkE8uA60'),
    'us-cabinets': ('Rows of labelled filing cabinet drawers', 'Card index cabinets', 'MIKE STOLL', 'bmpskier', 'wKfAiJTgyK8'),
    'us-warehouse': ('Long aisle of labelled storage shelving', 'Inventory storage', 'Lance Chang', 'carmendis', 'h3pVxOIpnzk'),
    'us-stacks': ('Wooden library stacks of old bound volumes', 'Library stacks', 'Annie Spratt', 'anniespratt', 'GWCvnsMtiBg'),
    'us-patchpanel': ('Numbered network patch panel with blue and gray cables', 'Network patch panel', 'Jordan Harrison', 'jouwdan', '40XgDxBfYXM'),
    'us-gearwheel': ('Large cast-iron gear wheel against a weathered metal plate', 'Gear wheel', 'Wilhelm Gunkel', 'wilhelmgunkel', 'PI40qW0MhgA'),
    'us-topomap': ('Topographic map with contour lines and spot heights', 'Topographic map', 'Etienne Girardet', 'etiennegirardet', 'PtpRmtsh6A0'),
    'us-citymodel': ('White architectural model of a city and harbour', 'Architectural city model', 'Karori Production', 'tomonogi', '9hD0NVqY3g0'),
    'us-cranes': ('Tower cranes silhouetted against an evening sky', 'Tower cranes at dusk', 'Nicolas Beuret', 'galerieseven', '8i19Rm2EFUM'),
    'us-switch': ('Railway points with yellow switch levers beside the track', 'Railway points', 'pavel ondera', 'pavelba', 'HwmUiC1vPUE'),
    'us-fields': ('Aerial view of patchwork fields with wind turbines', 'Fields and wind turbines', 'Mark König', 'markkoenig', 'WIxAt-XyXO0'),
    'us-clouds': ('Aerial view of fields and wind turbines seen through broken cloud', 'Fields through cloud', 'Thomas Richter', 'thomasrichter', 'B09tL5bSQJk'),
    'us-pipes': ('Black-and-white photograph of flanged pipes against a brick wall', 'Pipework', 'Lucas van Oort', 'switch_dtp_fotografie', 'Cm_APC_oD-w'),
    'us-caliper': ('Close-up of a vernier caliper scale on a drawing', 'Vernier caliper', 'Aswin Anand', 'aswin_anand', '0Hmh461Goog'),
    'us-weights': ('Old cast-iron one and two kilogram weights', 'Cast-iron weights', 'Yusuf Onuk', 'onkysf', 'sPhj5TKZSUs'),
    'us-connectors': ('Weathered panel of round audio connectors of several kinds', 'Connector panel', 'Sebastien Dottin', 'tain0s', 'lfsxQ8gHE74'),
    'us-road': ('Aerial view of a road winding through dense forest', 'Winding road', 'Justin Ackison', 'itsackison', '0AtGAMQcoFM'),
    'us-spillway': ('Black-and-white aerial view of water pouring over a curved dam spillway', 'Dam spillway', 'Zack Dutra', 'zdutra', 'fdiMjsQjhQQ'),
    'us-rolls': ('Stack of rolled drawings and brown paper sheets', 'Rolled drawings', 'Wilhelm Gunkel', 'wilhelmgunkel', 'hwtvJzHsR6E'),
    'us-rotary': ('Black-and-white photograph of labelled rotary switches on a worn panel', 'Rotary switches', 'Gabor Koszegi', 'gabor_koszegi', 'HlRNEzm7T38'),
    'us-curvetrack': ('Two railway tracks curving side by side on fresh ballast', 'Curving railway track', 'Zane G. Porter', 'zanecollective', 'iuK11GD9Q-U'),
    'us-spaceframe': ('Underside of a white steel space-frame roof, a lattice of connected nodes', 'Space-frame roof', 'Nick Fewings', 'jannerboy62', 'yIbnj4mTBPE'),
    'us-xjoint': ('Steel beams meeting at a bolted X-shaped joint against a pale sky', 'Steel joint', 'Ian Mustafa', 'ianmustafa', 'icRnKh7J2Hw'),
    'us-mailrack': ('Dark wooden pigeonhole rack holding a few envelopes', 'Mail rack', 'Leon Overweel', 'leonoverweel', 'Gp_pkdXXcKM'),
    'us-calculations': ('Graph paper covered in handwritten calculations, with a pocket watch, eraser and pencil', 'Calculations', 'Luka Savcic', 'luka2231', 'evixqxe715k'),
    'us-tunnel': ('A figure walking out of a dark tunnel into fog', 'Tunnel', 'Chris Buckwald', 'scorpkris', 'RXWgx93tz8w'),
    'us-arches': ('Black-and-white photograph of a vast hall with tall arched windows and a single seated figure', 'Arched hall', 'Fer Troulik', 'fertroulik', 'YYJBqJxATXA'),
    'us-hallway': ('Black-and-white photograph of a long steel-framed hallway with a distant walker', 'Long hallway', 'Fer Troulik', 'fertroulik', 'PD6MURYQX44'),
    'us-drafthands': ('Hands drafting on a drawing beside a scale rule and a rolled plan', 'Drafting', 'Daniel McCullough', 'd_mccullough', '-FPFq_trr2Y'),
    'us-controlroom': ('Black-and-white photograph of a control console beneath two wall-mounted network maps', 'Control room', 'Debbie Whittam', 'nopenotpam', 'tDc7zZ93cr8'),
    'us-oregonmap': ('Nineteenth-century engraved map of Oregon showing rivers and topography', 'Map of Oregon', 'The New York Public Library', 'nypl', 'IXdPXX9h6GI'),
    'us-level': ('A spirit level vial with its bubble centered', 'Spirit level', 'Spencer Liao', 'spencerliao', 'WTmLL-sBZEs'),
    'us-coupling': ('Coupling and safety chain between two railway cars', 'Railway coupling', 'Tim Johnson', 'mangofantasy', 'MlpVwIvHyGM'),
    'us-twinstacks': ('Two identical smokestacks rising above an industrial building', 'Twin smokestacks', 'Pavel Egorov', 'pavel3g', 'eizO0Ly2wlg'),
    'us-rotunda': ('Black-and-white photograph of a vast curved concrete passage with two small figures', 'Curved passage', 'Lute', 'milestogobeforeisleep', 'CZH-Crxa_E4'),
    'us-facade': ('Curved facade of a building in horizontal bands of glass and louvres', 'Banded facade', 'Lysander Yuen', 'lysanderyuen', 's-MjjcDpr-k'),
    'us-braided': ('Aerial view of glacial river channels dividing and rejoining across a plain', 'Braided river', 'Danny Rienecker', 'danny_rienecker', 'LSauIsrXas8'),
    'us-typecase': ('Metal printing type sorted in a wooden type case', 'Type case', 'Kristian Strand', 'kristianstrand', 'p8gzCnZf39k'),
    'us-gauge': ('A round pressure gauge on a steel stem in front of a brick wall', 'Pressure gauge', 'Jan Huber', 'jan_huber', 'OjxQKRzsocg'),
    'us-table': ('Three coffee cups and a sketchbook on a wooden table by a window', 'Meeting table', 'Melody Zimmerman', 'prairiepilgrim', 'gjW47r1K63Y'),
    'us-traffic': ('Aerial view of a multi-lane road dense with traffic', 'Traffic', 'Erik Mclean', 'introspectivedsgn', 'IdPFnJuWcoY'),
    'us-notebook': ('Open notebook with pages of handwritten notes', 'Notebook', 'Gabriela', 'gabigi', 'mPmips2hYd0'),
    'us-cranehall': ('Empty industrial hall with yellow overhead cranes', 'Crane hall', 'Peter Herrmann', 'tama66', 'uqRk_ik5_uY'),
    'us-rails': ('Close-up of a railway rail on concrete sleepers', 'Rails', 'Jaymon S', 'etchsnaps', 'hG7RZlzlJ4c'),
    'us-cardfile': ('Open drawer of a filing cabinet packed with index cards', 'Card file', 'Maksym Kaharlytskyi', 'qwitka', 'Q9y3LRuuxmg'),
    'us-papermap': ('Paper road map spread across a car dashboard, the road blurred beyond', 'Paper map', 'Katie Drazdauskaite', 'kotrad', 'xKFVBD4UAQA'),
    'us-switchboard': ('Vintage telephone switchboard with rows of jacks and a rotary dial', 'Switchboard', 'Enfeng Tsao', '5idereal', 'gYNoRcDtYHo'),
    'us-cabletray': ('Black-and-white view of perforated cable trays curving across a ceiling', 'Cable trays', 'Max Harlynking', 'harlynkingm', 'Muh7FRE7at4'),
    'us-parkingmeter': ('Close-up of a parking meter dial showing a two-hour limit and time expired', 'Parking meter', 'Chelaxy Designs', 'chelaxydp', 'pCmY9RKhXP0'),
    'us-thermometer': ('Thermometer with Celsius and Fahrenheit scales against a blurred garden', 'Thermometer', 'Jarosław Kwoczała', 'sumekler', 'ynwGXMkpYcY'),
    'us-coastline': ('Aerial view of a jagged rocky coastline meeting the sea', 'Coastline', 'Red Zeppelin', 'redzeppelin', 'E7p8s1gknio'),
    'us-valvesign': ('A red and white sign reading CONTROL VALVE on a textured wall', 'Control valve sign', 'Giorgio Trovato', 'giorgiotrovato', 'inD8o5kYzMY'),
    'us-boardroom': ('Long boardroom table and chairs in a panelled library', 'Boardroom', 'Fatih Beki', 'mfbeki', '8yCw47vChI0'),
    'us-containers': ('Shipping containers stacked in rows, seen from directly above', 'Containers', 'Andreas Felske', 'andreasfelske', 'bJyJlh2qQb4'),
    'us-pcb': ('Close-up of a green circuit board with resistors and capacitors', 'Circuit board', 'Ludovico Ceroseis', 'ludovico_06', 'MTeJ2G7ZoTM'),
    'us-seedlings': ('Seedlings at different stages in a cell tray', 'Seedlings', 'Markus Spiske', 'markusspiske', 'vrbZVyX2k4I'),
    'us-dial': ('Close-up of the finger holes of an old rotary telephone dial', 'Rotary dial', 'Peyton Clough', 'sugargirl333', 'iHqUw-NSdnw'),
    'us-powerstrip': ('A power strip with every socket free, its cable coiled beside it', 'Power strip', 'David Thielen', 'david_thielen', 'Nw8bwn1Kd6o'),
    'us-dish': ('Black-and-white photograph of a lattice radio dish from below', 'Radio dish', 'Tim van der Kuip', 'timmykp', 'sE95ZRwJo5U'),
    'us-stamp': ('A wooden rubber stamp resting on an open printed document', 'Rubber stamp', 'Markus Spiske', 'markusspiske', '7PMGUqYQpYc'),
    'us-marbles': ('A dense mix of colored glass marbles seen from above', 'Marbles', 'Alexander Schimmeck', 'alschim', '1D9iXuOi_2s'),
    'us-keys': ('A ring of old keys hanging from a nail on a wooden wall', 'Keys', 'Silas Köhler', 'silas_crioco', 'C1P4wHhQbjM'),
    'us-crossing': ('Tram rails crossing one another in a cobbled street', 'Rail crossing', 'Natalia Y.', 'foxfox', 'f6j5Dol1H_I'),
    'us-fieldfence': ('Aerial view of two fields divided by a line of trees and a fence', 'Field boundary', 'Bernd Dittrich', 'hdbernd', 'ZyOF2IP2BwY'),
    'us-magnifier': ('The edge of a magnifying glass over an old printed street map', 'Magnifier on map', 'Jakob Braun', 'jakobustrop', '-nAbnTIuy2E'),
    'us-extension': ('An old brick building with a glass box cantilevered from its side', 'Glass extension', 'fabio menduni', 'fabiogsr', 'cgGcw-MT8_U'),
    'us-fork': ('Aerial view of a road dividing into two in a forest', 'Road fork', 'Cody Moore', 'cody7brandon', 'UY_U5tXFbFU'),
    'us-buriedcable': ('A yellow warning label on a gray post: caution, buried cable', 'Buried cable sign', 'Samuel Girven', 'sgir_v', 'Fmb3v-fwNe0'),
    'us-worldclocks': ('A row of wall clocks set to different time zones above city name plates', 'World clocks', 'Vince Veras', 'vinceveras', 'G1lR5-cMdAQ'),
    'us-wiring': ('Tangled wires and junction boxes on an orange wall', 'Wiring', 'Elimende Inagella', 'elimendeinagella', 'Yrc4lmlOzPY'),
    'us-tape': ('Macro photograph of a measuring tape at the five-unit mark', 'Measuring tape', 'Anne Nygård', 'polarmermaid', 'FTc0e1zLwzU'),
    'us-noticeboard': ('An empty glass-fronted noticeboard on a painted block wall', 'Noticeboard', 'Beau Carpenter', 'btcarpenter', '8turhACJu4Y'),
    'us-floorplan': ('A building floor plan with a drafting pencil, scale rule and tape', 'Floor plan', 'Lucas Kepner', 'lucaskphoto', 'Yn8D5B8C-eY'),
    'us-bell': ('A brass service bell on a desk', 'Service bell', 'Jonathan Cosens Photography', 'jcosens', 'ZiMY3tT7y5Q'),
    'us-organ': ('The pipes of an organ in rows of different lengths, lit against a black background', 'Organ pipes', 'Prometheus 🔥', 'iamateapot', '0iGBwkgjHFM'),
    'us-records': ('Bundles of old paper records in folders tied with cloth tape', 'Records', 'Sear Greyson', 'seargreyson', 'K-ZsC7YdJ6Y'),
    'us-pigeonholes': ('Black-and-white photograph of a grid of empty concrete pigeonholes', 'Pigeonholes', 'Toni Castillo', 'tonicastillo', 'foIFRLxwZIA'),
    'us-gears': ('Loose brass and steel clock gears spread across a surface', 'Clock gears', 'Laura Ockel', 'viazavier', 'RZSrqJjhkeg'),
    'us-timetable': ('Close-up of a printed railway timetable with departure times and stations', 'Timetable', 'Julia Taubitz', 'justmejuliee', 'bZZ4RKOMVC4'),
}

# The generated images these replace, wherever earlier passes placed them.
REPLACES = {
    'founding': 'us-vintage', 'melbourne': 'us-melbourne', 'boston': 'us-boston',
    'little-rock': 'us-little-rock', 'jacksonville': 'us-jacksonville', 'portland': 'us-portland',
}

HEROES = {
    'organization': 'us-drafting',
    'organization/structure': 'us-spaceframe',
    'organization/principles': 'us-level',
    'technology': 'us-pylons',
    'applications': 'us-railyard',
    'applications/in-practice': 'us-warehouse',
    'development': 'us-oscilloscope',
    'resources': 'us-stacks',
    'perspectives': 'us-calculations',
    # RC13 visual pass
    'technology/haven/substrate': 'us-circuit',
    'organization/framework': 'us-xjoint',
    'organization/correspondence': 'us-mailrack',
    'organization/heritage': 'us-oregonmap',
    'resources/archive': 'us-cabinets',
    # RC13: narrative pages that had no photograph
    'perspectives/compatibility': 'us-patchpanel',
    'perspectives/local-optimization': 'us-gearwheel',
    'perspectives/redundancy': 'us-twinstacks',
    'perspectives/simplification': 'us-topomap',
    'perspectives/system-model': 'us-citymodel',
    'perspectives/technical-completion': 'us-cranes',
    'applications/adaptive': 'us-switch',
    'applications/distributed': 'us-fields',
    'applications/environments': 'us-clouds',
    'applications/infrastructure': 'us-pipes',
    'development/methodology': 'us-caliper',
    'development/validation': 'us-weights',
    'organization/updates': 'us-typecase',
    'organization/capabilities': 'us-controlroom',
    'technology/at-a-glance': 'us-facade',
    'technology/interoperability': 'us-connectors',
    'technology/roadmap': 'us-road',
    'technology/limitations': 'us-spillway',
    'development/integration': 'us-coupling',
    'development/deliverables': 'us-rolls',
    'development/configuration': 'us-rotary',
    'development/transition-reference': 'us-curvetrack',
}
SECTIONS = {
    ('organization/capabilities', 'Systems architecture'): 'us-drafthands',
    ('organization/capabilities', 'Technical development'): 'us-oscillograph',
    ('organization/capabilities', 'Applied integration'): 'us-insulators',
    ('organization/convergence', 'What it means today'): 'us-braided',
    ('organization/heritage', 'The Convergence Initiative'): 'us-confluence',
}
# Breakout bands: a wide 21:9 photograph that leaves the text column, placed before the section with this index.
INTERLUDES = {
    'technology/haven': ('us-rotunda', 1),
    'applications/in-practice': ('us-hallway', 2),
    'perspectives/technical-completion': ('us-tunnel', 3),
}

# Focal points (CSS object-position) so 4:3 page heads, 21:9 phone banners and 4:5 homepage
# panels all keep the subject in frame. Photos not listed are centered.
FOCUS = {
    'us-weights': '50% 72%', 'us-gearwheel': '50% 72%', 'us-xjoint': '50% 22%',
    'us-oscilloscope': '62% 50%', 'us-pylons': '38% 50%', 'us-gauge': '29% 40%', 'us-thermometer': '70% 50%',
    'us-switch': '32% 60%', 'us-calculations': '42% 42%',
    'us-cranes': '45% 50%', 'us-drafting': '45% 55%',
}


def focus_style(key):
    return f' style="object-position:{FOCUS[key]}"' if key in FOCUS else ''


# Homepage: hero, heritage band and the three "Areas of development" cards.
HOME = {'hero': 'us-interchange', 'heritage': 'us-melbourne', 'heritage_inset': 'us-vintage',
        'work': ['us-pylons', 'us-oscilloscope', 'us-railyard']}

_used = {}


def apply_rc12(P):
    for key, (alt, caption, *_rest) in PHOTOS.items():
        assert (PUBLIC / f'photo-{key}.webp').exists(), key
        rc7_editorial.PHOTOS[key] = (alt, caption)
    for path, d in P.items():
        if d.get('hero') in REPLACES:
            d['hero'] = REPLACES[d['hero']]
        for h, k in list(d.get('photos', {}).items()):
            if k in REPLACES:
                d['photos'][h] = REPLACES[k]
    for path, key in HEROES.items():
        P[path]['hero'] = key
    for (path, heading), key in SECTIONS.items():
        assert heading in [h for h, _ in P[path]['sections']], (path, heading)
        P[path].setdefault('photos', {})[heading] = key

    leftover = {k for d in P.values() for k in [d.get('hero'), d.get('closing_photo'), *d.get('photos', {}).values()] if k and k not in PHOTOS}
    assert not leftover, leftover

    P['image-credits'] = dict(
        title='Image credits',
        deck='Sources for photographs used on this website.',
        sections=[('Photographs', 'Photographs are reproduced from Unsplash under the Unsplash License and have been cropped, resized and toned for this website. '
                                 'Each illustrates the passage it accompanies. It is not a photograph of Data Haven Labs, its premises or its work unless its caption says so.'),
                  ('Diagrams and illustrations', 'Architectural diagrams, configuration schematics and reference-family visualizations are produced by Data Haven Labs.')],
        links=[])

    _used.clear()
    for path, d in P.items():
        for k in [d.get('hero'), *d.get('photos', {}).values()]:
            if k:
                _used.setdefault(k, []).append(d['title'])
    for k, path in (('us-arches', 'organization'),):   # photographs placed by the key-page layouts
        _used.setdefault(k, []).append(P[path]['title'])
    for path, (k, _) in INTERLUDES.items():
        _used.setdefault(k, []).append(P[path]['title'])
    for k in [HOME['hero'], HOME['heritage'], HOME['heritage_inset'], *HOME['work']]:
        _used.setdefault(k, []).insert(0, 'Homepage')


def img(key, priority=False):
    alt, caption, *_ = PHOTOS[key]
    load = 'fetchpriority="high"' if priority else 'loading="lazy"'
    return f'<img src="/assets/photo-{key}.webp" alt="{e(alt)}" width="1440" height="810" {load}>', caption


def credits_html():
    ext = ' <span aria-hidden="true">↗</span>'
    rows = []
    for k, (alt, cap, name, user, pid) in PHOTOS.items():
        if _used and k not in _used:
            continue   # credit only the photographs the built pages show
        who = f'<a href="https://unsplash.com/@{e(user)}{UTM}">{e(name)}{ext}</a>' if user else e(name)
        rows.append(f'<tr><td>{e(cap)}</td><td>Photo by {who} on <a href="https://unsplash.com/{UTM}">Unsplash{ext}</a> '
                    f'(<a href="https://unsplash.com/photos/{e(pid)}{UTM}">original{ext}</a>)</td>'
                    f'<td>{e(", ".join(dict.fromkeys(_used.get(k, []))))}</td></tr>')
    return ('<div class="tablewrap"><table><thead><tr><th>Subject</th><th>Credit</th><th>Used on</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div><p><a rel="license" href="https://unsplash.com/license">Unsplash License{ext}</a></p>')
