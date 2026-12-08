"""Public-facing corporate homepage (RC13 redesign; RC14: no identity question above the fold, control-systems example).

A full-bleed photographic hero, a facts band, three image-led areas of work, the HAVEN
architecture and interactive example on navy, a heritage band and the technical library.
Technical detail remains in its own destinations.
"""
from homepage import render_home as legacy_home


def _pic(key, sizes, priority=False, cls=''):
    """Responsive photo: a small rendition for phones, the full file for wide screens."""
    from pathlib import Path
    from rc12_photos import PHOTOS
    from html import escape
    alt = PHOTOS[key][0]
    pub = Path(__file__).resolve().parents[1] / 'public'
    full = pub / f'photo-{key}.webp'
    small = pub / f'photo-{key}-sm.webp'
    from PIL import Image
    w, h = Image.open(full).size
    srcset = f' srcset="/assets/photo-{key}-sm.webp 960w, /assets/photo-{key}.webp {w}w" sizes="{sizes}"' if small.exists() else ''
    load = 'fetchpriority="high"' if priority else 'loading="lazy"'
    from rc12_photos import focus_style
    return f'<img{" class=" + chr(34) + cls + chr(34) if cls else ""} src="/assets/photo-{key}.webp"{srcset} alt="{escape(alt)}" width="{w}" height="{h}"{focus_style(key)} {load}>'


def render_home(cards, link, updates, escape, re):
    from rc12_photos import PHOTOS, HOME
    old = legacy_home(cards, link, updates, escape, re)
    start = old.index('<figure class="network-demo"')
    demo = old[start:old.index('</figure>', start) + 9]
    from rc13_diagrams import network_figure
    demo = network_figure()

    cap = lambda k: escape(PHOTOS[k][1])
    w1, w2, w3 = HOME['work']

    return f'''<section class="hx-hero" aria-labelledby="hx-title">
<div class="hx-hero-media">{_pic(HOME['hero'], '100vw', priority=True)}</div>
<div class="wrap hx-hero-body">
 <div class="hx-hero-copy">
  <h1 id="hx-title"><span>Better systems.</span> <span>Not more systems.</span></h1>
  <p>Since 1998, we've been working on one question: how do you change a complex system without starting over? HAVEN is our answer, now in its fourth generation.</p>
  <div class="hx-actions"><a class="hx-button" href="/technology/at-a-glance/">Explore HAVEN</a><a class="hx-link" href="/organization/capabilities/">What we do</a></div>
 </div>
</div>
<div class="hx-feature"><div class="wrap hx-feature-grid">
 <a href="/resources/architecture-reference/"><span>Technical update</span><strong>HAVEN General Architecture Overview, revision 4.2</strong><small>November 2026</small></a>
 <a href="/applications/in-practice/"><span>In practice</span><strong>A better sensor, and a valve that would not settle</strong><small>Instrumentation and control</small></a>
 <a href="/development/engagement/"><span>Working with us</span><strong>How an engagement runs, from first conversation to handover</strong><small>Engagement process</small></a>
</div></div>
</section>

<section class="hx-facts" aria-labelledby="hx-facts-title">
 <div class="wrap">
  <h2 id="hx-facts-title" class="hx-statement">Every system already holds years of good decisions. We start there.</h2>
  <dl class="hx-figures">
   <div><dt>Founded</dt><dd>1998</dd><p>A small team in Melbourne, Florida, and the early web.</p></div>
   <div><dt>Cities</dt><dd>5</dd><p>Melbourne, Boston, Little Rock, Jacksonville and Portland.</p></div>
   <div><dt>Disciplines</dt><dd>8</dd><p>Aviation, healthcare, transportation, imaging and more.</p></div>
   <div><dt>HAVEN</dt><dd>Gen 04</dd><p>Our current architecture, with four reference families.</p></div>
  </dl>
 </div>
</section>

<section class="hx-work" aria-labelledby="hx-work-title">
 <div class="wrap">
  <div class="hx-head"><h2 id="hx-work-title">Areas of development</h2><a href="/organization/capabilities/">Our capabilities</a></div>
  <div class="hx-panels">
   <a class="hx-panel" href="/technology/">{_pic(w1, '(max-width: 900px) 100vw, 33vw')}<div><h3>Systems architecture</h3><p>Find the dependencies before changing the design.</p></div></a>
   <a class="hx-panel" href="/development/">{_pic(w2, '(max-width: 900px) 100vw, 33vw')}<div><h3>Technical development</h3><p>Set the requirements and decide how to test them.</p></div></a>
   <a class="hx-panel" href="/applications/">{_pic(w3, '(max-width: 900px) 100vw, 33vw')}<div><h3>Applied integration</h3><p>Retain useful infrastructure where possible.</p></div></a>
  </div>
 </div>
</section>

<section class="hx-haven" aria-labelledby="hx-haven-title">
 <div class="wrap">
  <div class="hx-haven-grid">
   <div>
    <h2 id="hx-haven-title">HAVEN, generation 04</h2>
    <p class="hx-lede">A common foundation for different applications.</p>
    <p>Tune a building’s climate control to respond faster and, past a certain point, the rooms get less comfortable: the heating overshoots, the cooling corrects, and the temperature swings. Every component is doing what it was told. The problem lives in how the components depend on one another, and that is where HAVEN starts, across five layers and four reference families.</p>
    <ul class="hx-links">
     <li><a href="/technology/haven/">Architecture and layers</a></li>
     <li><a href="/technology/configurations/">Reference configurations</a></li>
     <li><a href="/technology/configurations/compare/">Compare the four families</a></li>
    </ul>
   </div>
   <figure class="hx-diagram"><a class="fig-zoom" href="/assets/haven-architecture.svg" target="_blank" rel="noopener"><img src="/assets/haven-architecture.svg" alt="Five-layer generalized HAVEN architecture" width="900" height="660" loading="lazy"></a><figcaption><span>Generalized architectural model, generation 04 <a class="fig-open" href="/assets/haven-architecture.svg" target="_blank" rel="noopener">Open full size</a></span></figcaption></figure>
  </div>
  <div class="hx-demo">
   <div>
    <h3>What changes when a connection is lost?</h3>
    <p>Twenty-four elements, one critical link. Cut it and the network splits in two. Then reroute, and bring it back together without adding a single element.</p>
    <a class="hx-link" href="/technology/haven/ric/">How the architecture treats a connection</a>
   </div>
   {demo}
  </div>
 </div>
</section>

<section class="hx-heritage" aria-labelledby="hx-heritage-title">
 <div class="hx-heritage-media">{_pic(HOME['heritage'], '100vw')}</div>
 <div class="wrap">
  <div class="hx-heritage-card">
   <h2 id="hx-heritage-title">From the early web to HAVEN</h2>
   <p>We started in Melbourne, Florida, in 1998. Boston, Little Rock, Jacksonville and Portland each added something to the way we work, and the Convergence Initiative brought it all into one program.</p>
   <figure>{_pic(HOME['heritage_inset'], '240px')}</figure>
   <ul class="hx-links"><li><a href="/organization/history/">Our story</a></li><li><a href="/organization/heritage/">Our heritage</a></li></ul>
  </div>
 </div>
</section>

<section class="hx-library" aria-labelledby="hx-library-title">
 <div class="wrap">
  <div class="hx-head"><h2 id="hx-library-title">From the technical library</h2><a href="/perspectives/">All perspectives</a></div>
  <div class="hx-articles">
   <a href="/perspectives/redundancy/"><span>Reliability engineering</span><h3>When two are less reliable than one</h3><p>How a shared controller can undermine redundancy.</p></a>
   <a href="/perspectives/compatibility/"><span>Systems and information</span><h3>Compatibility is not interoperability</h3><p>Two systems can exchange a message and interpret it differently.</p></a>
   <a href="/perspectives/local-optimization/"><span>System performance</span><h3>Can improving the parts make the whole worse?</h3><p>Why local performance is not always a good measure of system performance.</p></a>
  </div>
 </div>
</section>

<section class="hx-end" aria-labelledby="hx-end-title">
 <div class="wrap">
  <h2 id="hx-end-title">Not sure where to begin?</h2>
  <p>Two questions place your environment. A third, about what has to survive a change, checks which reference family fits.</p>
  <div class="hx-actions"><a class="hx-button" href="/technology/configurations/assess/">Assess your environment</a><a class="hx-link" href="/resources/">Technical resources</a></div>
 </div>
</section>'''
