"""RC16: motion.

Six additions, each with a static form for readers who ask for reduced motion and a pause control wherever
something moves for more than five seconds:

1. The homepage film (film_html; cut by source/tools/brand_film.py from photographs already credited on the site).
2. The layer diagram, live (haven_live_figure): signals cross the interfaces from the substrate to the application
   environment and back, while a status line counts round trips observed and changes recorded. The second count
   does not move.
3. The control loop on HAVEN in practice (LOOP_WIDGET): the valve that would not settle, simulated in the page with
   the same model and tuning as the figure in DHLAB-AR-001, Annex D, with the original and the replacement
   transmitter running side by side.
4. Rolling counters for the figure bands (site.js: integers roll in; a zero spins through the digits first).
5. The configuration assessment works through its characterization in stages before it answers (site.js).
6. One orchestrated entrance per page, the Our story timeline drawn as it is read, and quiet hover states
   (site.css).

Everything is plain HTML, CSS and JavaScript served from the site itself.
"""
import re

FILM_SHOTS = ['us-interchange', 'us-pylons', 'us-railyard', 'us-pcb', 'us-controlroom', 'us-cranehall']


def film_html():
    """Sits inside .hx-hero-media above the photograph; site.js loads and starts it only where it should play."""
    return ('<video class="hx-film" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" '
            'data-src="/assets/film-home.mp4"></video>')


FILM_CONTROL = ('<button class="hx-film-toggle" type="button" hidden>'
                '<span class="hx-film-icon" aria-hidden="true"></span><span class="hx-film-label">Pause background film</span></button>')


# ------------------------------------------------------------------------------------------- layer diagram
INTERFACES = ['IF-S', 'IF-R', 'IF-C', 'IF-A']   # between FS/RIC, RIC/SCL, SCL/ARL, ARL/AE


def _live_svg():
    from rc13_diagrams import haven_svg, LAYERS
    svg = haven_svg(None)
    svg = svg.replace('<svg ', '<svg class="hv-svg" focusable="false" ', 1)
    keys = iter(k for k, _, _ in LAYERS)
    svg = re.sub(r'<g>', lambda m: f'<g class="hv-layer" data-k="{next(keys)}">', svg)
    assert next(keys, None) is None
    n = iter(range(10 ** 6))
    svg = re.sub(r'<path (d="M[\d.]+ [\d.]+ V[\d.]+") ([^>]*stroke-dasharray="2 4"/>)',
                 lambda m: f'<path class="hv-link" data-gap="{next(n) // 5}" {m[1]} {m[2]}', svg)
    assert next(n) == 20, 'expected four gaps of five connectors'
    svg = svg.replace('fill="url(#top-none)"', 'class="hv-top" fill="url(#top-none)"')
    svg = svg.replace('</svg>', '<g class="hv-pulses"></g></svg>')
    return svg


def haven_live_figure(caption, width_class=''):
    status = ('<div class="hv-status" aria-hidden="true">'
              + '<ol class="hv-ifs">' + ''.join(f'<li data-gap="{i}">{c}</li>' for i, c in enumerate(INTERFACES)) + '</ol>'
              '<p class="hv-counts"><span>Round trips observed <b class="hv-trips">0</b></span>'
              '<span>Changes recorded <b>0</b></span></p></div>')
    return (f'<figure class="hv-live {width_class}">'
            f'<a class="fig-zoom" href="/assets/haven-architecture.svg" target="_blank" rel="noopener" '
            f'aria-label="Open the five-layer diagram full size">{_live_svg()}</a>{status}'
            f'<figcaption><span>{caption} <a class="fig-open" href="/assets/haven-architecture.svg" target="_blank" '
            f'rel="noopener">Open full size</a></span>'
            '<button class="motion-toggle" type="button" hidden>Pause animation</button>'
            '</figcaption></figure>')


# ------------------------------------------------------------------------------------------- control loop
LOOP_WIDGET = '''<figure class="loop-live" aria-labelledby="loop-title">
<div class="loop-head"><h3 id="loop-title">The valve, before and after</h3>
<div class="loop-choose" role="group" aria-label="Transmitter installed">
<button type="button" data-tau="1" aria-pressed="true">Original transmitter</button>
<button type="button" data-tau="0.05" aria-pressed="false">Replacement</button></div></div>
<canvas class="loop-canvas" width="960" height="320" role="img" aria-label="Valve position over the last thirty seconds for the installed transmitter, with the other shown faintly for comparison"></canvas>
<dl class="loop-read">
<div><dt>Installed</dt><dd class="loop-which">Original, 1.0 s filter</dd></div>
<div><dt>Valve travel, last 10 s</dt><dd class="loop-travel">–</dd></div>
<div><dt>Pressure</dt><dd class="loop-pv">–</dd></div>
<div><dt>Drawing</dt><dd>Unchanged</dd></div></dl>
<figcaption><span>Simulated in this page: the same proportional-integral controller, the same pump pulsation and the same load changes, with only the transmitter’s filtering changed. Every component is working as specified.</span>
<button class="motion-toggle" type="button" hidden>Pause simulation</button></figcaption>
</figure>'''


def apply_rc16(P):
    P['applications/in-practice'].setdefault('widgets', {})['What had changed'] = LOOP_WIDGET
