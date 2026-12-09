from pathlib import Path
from html import escape as e
import json, shutil, os, re
from content import P, MODELS
from visuals import make_assets
from documents import DOCS
P['resources/configuration-reference']=dict(title='Generalized Reference Configuration',deck='DHLAB-RC-002 · Revision 3.0',sections=[('Scope','Reference-family relationships and configuration-specific interpretation. The architectural basis is established in DHLAB-AR-001.')],links=['resources/architecture-reference','technology/configurations'])
P['resources/continuity-methodology']=dict(title='Continuity Assessment Methodology',deck='DHLAB-MD-017 · Revision 2.1',sections=[('Scope','Assessment of significant relationships across configuration states.')],links=['technology/haven/scl','development/validation','resources/architecture-reference'])
P['resources/architecture-reference']['links'].append('resources/configuration-reference')
P['resources']['links'] += ['resources/configuration-reference','resources/continuity-methodology']
from editorial import refine
refine(P)
from depth import deepen
deepen(P)
from history import expand, REVISIONS
expand(P)
from refinement import refine_routes
refine_routes(P)
from curiosity import apply
apply(P)
from prose_review import polish
polish(P)
from final_editorial import finish
finish(P)
from release_editorial import complete
complete(P)
from rc_editorial import finalize
finalize(P)
from engagement import apply_engagement
apply_engagement(P)
from homepage import make_home_art
from rc10_home import render_home
from rc7_editorial import apply_rc7, photo
P["organization"]["title"]="About Data Haven Labs"
P["organization"]["deck"]="Our work brings systems architecture, technical development and applied integration together."
apply_rc7(P)
from rc8_editorial import apply_rc8
apply_rc8(P)
from rc9_editorial import apply_rc9
apply_rc9(P)
from rc10_editorial import apply_rc10
apply_rc10(P)
from rc13_copy import apply_sections, apply_decks
apply_sections(P)
from rc11_editorial import apply_rc11
apply_rc11(P)
from rc12_photos import apply_rc12, credits_html, INTERLUDES
apply_rc12(P)
apply_decks(P)
from rc13_keypages import apply as kp_apply, render as kp_render, KEY_PAGES
kp_apply(P)
from rc14_editorial import apply_rc14, ENGAGEMENT_STAGES, IN_PRACTICE_LEVELS, ART
apply_rc14(P)
from rc15_editorial import apply_rc15
apply_rc15(P)
# HAVEN is never defined, and never left vague: one presupposing clause per deep page (source/haven_drift.py)
import haven_drift
haven_drift.apply(P)
P['development/engagement']['stages']={'Stages and records':ENGAGEMENT_STAGES}
P['applications/in-practice']['tables']={'Four levels, one replacement':(['Level','After the replacement','Why'],IN_PRACTICE_LEVELS)}
for d in P.values(): d["links"] = list(dict.fromkeys(d["links"]))
# RC14: "Referenced in" on controlled references, from the real link graph (sections and related links).
def art_figure(key,text=''):
 """An in-page photograph art-directed for its passage (see ART in rc14_editorial). A plate gets shallower as its
 passage gets shorter, so the photograph never outweighs the text it illustrates."""
 from rc10_home import _pic
 kind,ar,fx,fy=ART[key]
 n=len(re.sub(r'\]\([^)]*\)',']',text))
 if kind=='plate' and text: ar=max(ar,3.6 if n<260 else 3.0 if n<480 else ar)
 if kind=='pair':
  from rc14_editorial import PAIR
  k2,fx2,fy2=PAIR[key]; im=lambda k:re.sub(r' style="[^"]*"','',_pic(k,'(max-width: 900px) 50vw, 320px'))
  return (f'<figure class="ph ph-pair" style="--ar:{ar/2};--arm:{min(ar,2.2)/2}"><span style="--fx:{fx2}%;--fy:{fy2}%">{im(k2)}</span>'
          f'<span style="--fx:{fx}%;--fy:{fy}%">{im(key)}</span></figure>')
 img=re.sub(r' style="[^"]*"','',_pic(key,'(max-width: 900px) 100vw, 640px' if kind=='plate' else '(max-width: 600px) 42vw, 260px'))
 return f'<figure class="ph ph-{kind}" style="--ar:{ar};--arm:{min(ar,2.2)};--fx:{fx}%;--fy:{fy}%">{img}</figure>'
CITED={}
for _src,_d in P.items():
 _txt=' '.join(t for _,t in _d['sections'])+' '+' '.join(w for _rows in _d.get('milestones',{}).values() for *_,w in _rows)
 for _tgt in dict.fromkeys(re.findall(r'\]\(([a-z0-9/-]+)\)',_txt)+_d['links']+_d.get('cites',[])):
  if _tgt!=_src: CITED.setdefault(_tgt,[]).append(_src)
def cited_block(path):
 if not path.startswith('resources/') or path in ('resources','resources/faq','resources/revisions','resources/archive') or len(CITED.get(path,[]))<2: return ''
 srcs=sorted(CITED[path],key=lambda q:(q.split('/')[0]!='resources',P[q]['title']))
 return f'<section class="cited-by"><h2>Referenced in</h2><p>{len(srcs)} pages and records refer to this one.</p><ul>'+''.join(f'<li>{link(q)}</li>' for q in srcs)+'</ul></section>'
# The publications are typeset by source/briefs.py into source/release-pdfs/; the build only copies them into place.
for _pdf in (Path(__file__).resolve().parent/'release-pdfs').glob('DHLAB-*.pdf'): shutil.copy(_pdf, Path(__file__).resolve().parents[1]/'public'/_pdf.name)
from rc13_visuals import layer_svgs, layer_figure, doc_card, LAYER_PAGES
make_assets(Path(__file__).resolve().parents[1]/"public")
make_home_art(Path(__file__).resolve().parents[1]/"public")
from rc13_diagrams import write_haven_svgs, network_svg, identity_svg
write_haven_svgs()  # after make_assets, which writes the original diagram
(Path(__file__).resolve().parents[1]/'public'/'relational-field.svg').write_text(network_svg())
(Path(__file__).resolve().parents[1]/'public'/'haven-identity.svg').write_text(identity_svg())
from rc14_figures import write_family_figures, family_img, family_caption, family_src
write_family_figures()
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'site'; OUT.mkdir(exist_ok=True)
SITE_ORIGIN=os.environ.get('SITE_ORIGIN','https://www.dhlab.us')  # canonical origin for links, sitemap and robots
NAV=['organization','technology','applications','development','resources','perspectives']
def section_label(n): return {'organization':'Company','image-credits':'Website'}.get(n,n.title())
def url(p): return '/'+p+'/' if p else '/'
def link(p,label=None,arrow=False): return f'<a href="{url(p)}">{e(label or P[p]["title"])}'+(' <span aria-hidden="true">→</span>' if arrow else '')+'</a>'
SECTION_ACTIONS={'organization':'Learn more','technology':'View the technical detail','applications':'See the scenario','development':'See the process','resources':'Open the reference','perspectives':'Read the article'}
CARD_ACTIONS={
 'technology/haven':'See how the layers work together', 'applications':'Explore practical scenarios', 'technology/configurations':'Find your starting configuration', 'technology/configurations/compare':'Compare the four families', 'technology/configurations/assess':'Assess your environment', 'resources/architecture-reference':'Read the architecture reference', 'resources':'Explore the technical library', 'resources/terminology':'Look up technical terms', 'development/deliverables':'Explore the outputs of development', 'development/transition-reference':'Follow a worked transition', 'applications/infrastructure':'See what can be retained', 'applications/adaptive':'Explore changing requirements', 'applications/distributed':'See how independent environments interact', 'perspectives/redundancy':'See the reliability calculation', 'perspectives/compatibility':'Explore the difference in meaning', 'perspectives/system-model':'See what a model leaves out', 'resources/archive/reconciliation':'Trace the continuity disagreement', 'resources/standards/310':'Compare two representations'}
def cards(paths): return '<div class="cards">'+''.join(f'<a class="card" href="{url(p)}"><small>{e(section_label(p.split("/")[0]))}</small><h3>{e(P[p]["title"])}</h3><p>{e(P[p].get("ask") or P[p]["deck"])}</p></a>' for p in paths)+'</div>'  # RC14: say what the page answers

def table(headers,rows): return '<div class="tablewrap"><table><thead><tr>'+''.join(f'<th>{e(str(h))}</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join((f'<td class="nw">{e(str(v))}</td>' if len(str(v))<=12 and '-' in str(v) else f'<td>{e(str(v))}</td>') for v in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def diagram(n=5):
 s='<svg viewBox="0 0 640 390" role="img" aria-label="Layered generalized architecture" xmlns="http://www.w3.org/2000/svg"><defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#7893a4" stroke-opacity=".18"/></pattern></defs><rect width="640" height="390" fill="#14242f"/><rect width="640" height="390" fill="url(#grid)"/>'
 for i in range(n):
  y=25+i*49; c='#b6d47b' if i==2 else '#7893a4'; s+=f'<g transform="translate(0 {y})" stroke="{c}" stroke-width="1.2"><path d="M105 95 L315 12 L542 91 L330 174 Z" fill="#233d4c" fill-opacity=".9"/><path d="M105 95V107L330 186L542 103V91M330 174V186" fill="none"/>'
  for j in range(1,6): s+=f'<path d="M{105+j*35} {95-j*13.83} l227 79 M{105+j*37.83} {95+j*13.16} l210 -83" opacity=".45"/>'
  s+='</g>'
 return s+'<text x="22" y="22" fill="#9cb0bd" font-family="monospace" font-size="10">HAVEN / GENERALIZED REPRESENTATION</text><text x="618" y="377" text-anchor="end" fill="#9cb0bd" font-family="monospace" font-size="10">GEN 04 / REF 001</text></svg>'
def modelcards(): return '<div class="cards models">'+''.join(f'<a class="card" href="/technology/configurations/rc-{m[0]}/">{family_img(m[0])}<small>Generation 04</small><h3>RC-{m[0]}</h3><p>{m[1]}</p></a>' for i,m in enumerate(MODELS))+'</div>'
def shell(path,title,body,home=False):
 desc = "Data Haven Labs — advanced systems development. Explore our approach to architecture, integration and realization, and discover the fourth generation of HAVEN." if home else P.get(path,{}).get("deck",title+" — Data Haven Labs")
 robots = '<meta name="robots" content="noindex,follow">' if path in ("search","404") else ''
 nav=''.join(f'<a class="{"active" if path.split("/")[0]==n else ""}" href="/{n}/">{section_label(n)}</a>' for n in NAV)
 foot=''.join(f'<div><strong>{section_label(n)}</strong>'+''.join(link(p,arrow=False) for p in [n]+[q for q in P if q.startswith(n+'/') and q.count('/')==1][:3])+'</div>' for n in NAV)
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)} | Data Haven Labs</title><meta name="description" content="{e(desc)}">{robots}{'' if path=='404' else f'<link rel="canonical" href="{SITE_ORIGIN}{url(path)}">'}<meta property="og:title" content="{e(title)} | Data Haven Labs"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:site_name" content="Data Haven Labs">{'' if path=='404' else f'<meta property="og:url" content="{SITE_ORIGIN}{url(path)}">'}<meta property="og:image" content="{SITE_ORIGIN}/assets/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Data Haven Labs: Better systems. Not more systems. Advanced systems development since 1998."><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/assets/favicon.svg"><link rel="preload" href="/assets/font-archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/site.css"><script defer src="/assets/data.js"></script><script defer src="/assets/site.js"></script></head><body class="{"home-page" if home else "inner-page"}"><a class="skip" href="#main">Skip to content</a><header class="global-header"><div class="header-inner wrap"><a class="brand" href="/"><img src="/assets/brand-mark.svg" alt=""><div><img class="wordmark" src="/assets/wordmark-light.svg" alt="Data Haven Labs" width="245" height="12"><small>Advanced systems development</small></div></a><button class="menu-toggle" type="button" aria-expanded="false" aria-controls="primary-nav"><span class="mt-label">Menu</span> <span class="mt-icon" aria-hidden="true">☰</span></button><nav id="primary-nav" aria-label="Main navigation">{nav}</nav><a class="searchlink" href="/search/" aria-label="Search website"><svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/></svg><span>Search</span></a></div></header><main id="main" tabindex="-1">{body}</main><footer><div class="wrap"><div class="footer-brand"><img src="/assets/brand-mark.svg" alt=""><p><img class="wordmark" src="/assets/wordmark-dark.svg" alt="Data Haven Labs" width="225" height="11">Advanced systems development since 1998.</p></div><div class="footgrid">{foot}</div><div class="footbase"><span>© 2026 Data Haven Labs</span><a href="/sitemap/">Site index</a><a href="/image-credits/">Image credits</a><a href="/search/">Search</a><span>dhlab.us</span></div></div></footer></body></html>'''
def write(path,html):
 f=OUT/path/'index.html'; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(html)
home=render_home(cards, link, P['organization/updates']['sections'], e, re)
write('',shell('','Better systems. Not more systems.',home,True))
for path,d in P.items():
 crumbs='<a href="/">Home</a> / '+ ' / '.join(link('/'.join(path.split('/')[:i]),section_label(path.split('/')[0]) if i==1 else path.split('/')[i-1].replace('-',' ').title(),arrow=False) if '/'.join(path.split('/')[:i]) in P else e(path.split('/')[i-1].title()) for i in range(1,len(path.split('/')))) if '/' in path else '<a href="/">Home</a>'
 side=[p for p in P if p==path.split('/')[0] or (p.startswith(path.split('/')[0]+'/') and p.count('/')==1)]
 if path.startswith('resources/archive/'): side=[p for p in P if p=='resources/archive' or (p.startswith('resources/archive/') and (p not in ('resources/archive/rc-000','resources/archive/designations') or p==path))]
 if path.startswith('technology/haven/'): side=[p for p in P if p=='technology/haven' or p.startswith('technology/haven/')]
 if path.startswith('technology/configurations/'): side=[p for p in P if p=='technology/configurations' or (p.startswith('technology/configurations/') and 'variant-' not in p)] + ([p for p in P if p.startswith('technology/configurations/variant-'+path.split('-')[-1][0])] if 'variant-' in path else [])
 words=sum(len(re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',t).split()) for _,t in d['sections'])
 meta=f'<p class="page-meta">{max(2,round(words/220))} min read</p>' if d.get('kind')=='journal' else ''
 head=f'<div class="crumb">{crumbs} / <span aria-current="page">{e(d["title"])}</span></div><h1>'+e(d['title'])+'</h1><p class="lead">'+e(d['deck'])+'</p>'+meta
 herofig=photo(d["hero"],True) if d.get("hero") else ''
 from rc13_layout import head_mode, cinematic_media, doc_control, ESSAY
 mode=head_mode(path,d)
 if mode=='cinematic': herofig=''; head_media=cinematic_media(d['hero'])
 else: head_media=''
 if mode=='doc':
  _cells=doc_control(d['deck'])
  if _cells: head=head.replace('<p class="lead">'+e(d['deck'])+'</p>',_cells)
 from rc14_hubs import HUBS, render_hub
 essay=path in ESSAY or path in KEY_PAGES or path in HUBS
 from rc14_editorial import SEAM_ALIGN
 _seam=' seam-align' if (path in SEAM_ALIGN and herofig) else ''
 _seamstyle=f' style="--seam-dy:{SEAM_ALIGN[path]}"' if _seam else ''
 body=f'<div class="interior{_seam} kind-{e(d.get("kind","general"))} {"has-hero" if herofig else "no-hero"} head-{mode} {"layout-essay essay-"+path.split("/")[-1] if essay else ""} {"rc9-feature" if d.get("feature") else ""}"{_seamstyle}><header class="page-head">{head_media}<div class="wrap"><div class="page-head-text">{head}</div>{herofig}</div></header><div class="wrap layout"><aside><div class="aside-sticky"><details class="section-nav" open><summary>In this section</summary>'+''.join(f'<a class="{"selected" if p==path else ""}" href="{url(p)}">{e(P[p]["title"])}</a>' for p in side)+'</details><!--TOC--></div></aside><article class="'+e(d.get('kind','general'))+'">'
 if path in LAYER_PAGES: body+=layer_figure(path)
 _rec=[r for r in DOCS if r[4]==path and path not in ('resources','resources/revisions','resources/archive')]
 if _rec:
  code,title,rev,date,record,_=_rec[0]; body+=doc_card(code,title,rev,date,max(1,round(os.path.getsize(ROOT/'public'/f'DHLAB-{code}.pdf')/1024)))
 if d.get('kind')=='bulletin':
  _code=(re.search(r'\bAN-\d{3}',d['deck']+' '+d['title']) or [None])[0]
  body+='<div class="record-strip"><strong>Application engineering</strong>'+(f'<span>Application note {_code}</span>' if _code else '')+'<span>Generation 04</span></div>'+table(['Review stage','Record'],d.get('review',[['Characterization','E1'],['Configuration selection','Preliminary'],['Acceptance basis','Context-dependent']]))
 if d.get('kind')=='archive': body+='<div class="archive-stamp"><img src="/assets/heritage-mark.svg" alt="" width="40" height="40">THE DATA HAVEN LAB<br><small>Historical and retained records / CRM</small></div>'
 if d.get('kind')=='journal': body+='<div class="record-strip"><strong>Technical perspectives</strong><span>Systems &amp; methodology</span>'+(f'<span>From {e(d["unit"])}</span>' if d.get('unit') else '')+'</div>'
 if d.get('kind')=='standard' and mode!='doc': body+='<div class="record-strip"><strong>Controlled technical reference</strong><span>Generation 04</span></div>'
 if 'variant' in d:
  r=d['variant']; _fam=d["family"]
  _vimg=family_img(_fam) if _fam!='300' else f'<img src="/assets/rc-300.svg" alt="RC-300 family schematic" loading="lazy">'
  body+=f'<div class="spec-sheet"><figure>{_vimg}<figcaption>Family {"figure" if _fam!="300" else "reference geometry"}, RC-{_fam}; the arrangement specific to this variant is not represented.</figcaption></figure>'+table(['Parameter','Designation'],zip(['Reference','Environment','Substrate','Continuity','Pathway','Boundary'],r[1:]))+'</div>'
 if path=='technology/haven': body+=f'<section class="prose opening"><h2>{e(d["sections"][0][0])}</h2>{art_figure(d["photos"][d["sections"][0][0]],d["sections"][0][1]) if d["sections"][0][0] in d.get("photos",{}) else ""}<p>{e(d["sections"][0][1])}</p></section>'; body+='<figure><a class="fig-zoom" href="/assets/haven-architecture.svg" target="_blank" rel="noopener"><img src="/assets/haven-architecture.svg" alt="Five-layer generalized architecture of HAVEN" width="1000" height="760"></a><figcaption><span>FIG. 02 — Generalized representation. Implementation-specific elements omitted. <a class="fig-open" href="/assets/haven-architecture.svg" target="_blank" rel="noopener">Open full size</a></span></figcaption></figure>'+table(['Layer','Designation'],[['Application Environment','AE'],['Adaptive Realization Layer','ARL'],['Systems Continuity Layer','SCL'],['Relational Integration Core','RIC'],['Foundational Substrate','FS']])
 if path=='technology/configurations': body+=modelcards()
 if path.startswith('technology/configurations/rc-'):
  m=next(m for m in MODELS if path.endswith(m[0])); body+=f'<div class="spec-sheet"><figure><a class="fig-zoom" href="/assets/{family_src(m[0])}" target="_blank" rel="noopener">{family_img(m[0],lazy=False)}</a><figcaption><span>{e(family_caption(m[0]))} <a class="fig-open" href="/assets/{family_src(m[0])}" target="_blank" rel="noopener">Open full size</a></span></figcaption></figure>'+table(['Parameter','Designation'],zip(['Generation','Configuration basis','Integration topology','Primary environment','Continuity profile','Realization pathway','Substrate relationship','Variants','Reference revision'],['HAVEN / Gen 04',*m[2:]]))+'</div>'
 if 'variants' in d:
  body+= '<h2>Variant schedule</h2>'+table(['Designation','Reference','Environment','Substrate','Continuity','Pathway','Boundary'],[['RC-'+r[0],*r[1:]] for r in d['variants']])+'<div class="variant-links">'+''.join(link('technology/configurations/variant-'+r[0],'RC-'+r[0]+' specification') for r in d['variants'])+'</div>'
 if path=='technology/configurations/compare':
  from rc14_figures import FAMILY as _FAM
  _figs=json.dumps({k:['/assets/'+v[0],v[1],v[2]] for k,v in _FAM.items()})
  body+=f'<div id="compare" class="utility" data-figs="{e(_figs)}"><noscript>Enable JavaScript to compare reference families.</noscript></div>'
 if path=='technology/configurations/assess': body+='<div id="assess" class="utility"><noscript>Enable JavaScript to assess applicability.</noscript></div>'
 if path=='development/maturity': body+='<div id="maturity" class="utility"><noscript>Enable JavaScript to explore maturity designations.</noscript></div>'
 if path=='applications/environments': body+=table(['Class','Structural variability','Contextual variability'],[['OE-A','Limited','Limited'],['OE-B','Extended','Limited'],['OE-C','Limited','Extended'],['OE-D','Extended','Extended'],['OE-X','Context-dependent','Context-dependent']])
 if path=='resources/archive/designations': body+=table(['Designation','Status'],[['RC-000','Retained'],['RC-130','Reserved'],['RC-230','Reserved'],['RC-330','Unassigned'],['RC-430','Reserved'],['RC-500','Deferred'],['C4','Reserved'],['RMC-8','Not established']]+haven_drift.TABLE_ROWS.get(path,[]))
 if path=='resources/revisions':
  body+='<h2>Controlled revision history</h2><div class="tablewrap"><table><thead><tr><th>Reference</th><th>Rev.</th><th>Date</th><th>Status</th><th>Change record</th></tr></thead><tbody>'+''.join(f'<tr><td>{link(r[5], "DHLAB-"+r[0])}</td><td>{e(r[1])}</td><td>{e(r[2])}</td><td>{e(r[3])}</td><td>{e(r[4])}</td></tr>' for r in REVISIONS)+'</tbody></table></div>'
 if path in ['resources','resources/archive']: body+='<div id="register" data-kind="'+path+'" class="utility"></div>'
 # Contextual inline references use a controlled vocabulary and avoid self-links.
 def prose_links(t):
  import re
  parts=re.split(r"(\[[^\]]+\]\([a-z0-9/-]+\))",t)
  if len(parts)>1:
   out=[]
   for part in parts:
    m=re.fullmatch(r"\[([^\]]+)\]\(([a-z0-9/-]+)\)",part)
    if m:
     assert m[2] in P, m[2]
     out.append(e(m[1]) if m[2]==path else f'<a href="{url(m[2])}">{e(m[1])}</a>')
    else: out.append(prose_links(part))
   return "".join(out)
  import re
  terms={'General Architecture Overview':'resources/architecture-reference','Generalized Reference Configuration':'resources/configuration-reference','Reserved Designation Register':'resources/archive/designations','continuity methodology':'resources/continuity-methodology','RC-220':'technology/configurations/rc-200','RC-320':'technology/configurations/rc-300','RC-310':'technology/configurations/rc-300','RC-340':'technology/configurations/rc-300','OE-X':'applications/environments','evaluation basis':'development/validation'}
  terms.update({r'DHLAB-STD-'+n:'resources/standards/'+n for n in ['210','310','410']})
  terms.update({ 'RC-'+r[0]:'technology/configurations/variant-'+r[0] for rows in __import__('depth').VARIANTS.values() for r in rows})
  pattern=re.compile(r'\b('+'|'.join(re.escape(k) for k in terms)+r')\b',re.I)
  lower={k.lower():v for k,v in terms.items()}; seen=set(); out=[]; start=0
  for m in pattern.finditer(t):
   target=lower[m.group().lower()]
   if target==path or target in seen: continue
   out.extend([e(t[start:m.start()]),f'<a href="{url(target)}">{e(m.group())}</a>']); start=m.end(); seen.add(target)
  return ''.join(out)+e(t[start:])
 RESERVED={'main','primary-nav','search','results','query','compare','assess','maturity','register','records','filter','comparison','assessment','mresult','network-links','network-groups','network-explanation','graph-title','graph-desc'}
 toc=[]; essay_items=[]
 for i,(h,t) in enumerate(d['sections']):
  if path=='technology/haven' and i==0: continue
  sid=re.sub(r'[^a-z0-9]+','-',h.lower()).strip('-') or f'section-{i}'
  while sid in RESERVED or sid in [x for x,_ in toc]: sid+='-2'
  target=d.get('answer_links',{}).get(h); ref=(' <span class="term-reference">'+link(target)+'</span>') if target else ''
  if path in KEY_PAGES or path in HUBS: continue
  if essay:
   essay_items.append((sid,h,t,d.get('photos',{}).get(h))); toc.append((sid,h)); continue
  if path=='resources/faq' and h.startswith('§ '): body+=f'<h2 class="faq-group" id="{sid}">{e(h[2:])}</h2>'; continue
  if path=='resources/faq': body+=f'<details><summary>{e(h)}</summary><p>{prose_links(t)}{ref}</p></details>'
  else:
   hasphoto=h in d.get('photos',{})
   _art=ART.get(d['photos'][h]) if hasphoto else None
   split=d.get('feature') and hasphoto and not _art
   if path in INTERLUDES and i==INTERLUDES[path][1]:
    from rc13_layout import breakout
    body+=breakout(INTERLUDES[path][0])
   body+=f'<section class="prose {"rc9-photo-section" if split else ""}{" has-detail" if _art and _art[0]=="detail" else ""}">'
   if split: body+=photo(d['photos'][h])+'<div>'
   body+=f'<h2 id="{sid}">{e(h)}</h2>'; toc.append((sid,h))
   if _art: body+=art_figure(d['photos'][h],t)
   elif hasphoto and not split: body+=photo(d['photos'][h])
   body+=''.join(f'<p>{prose_links(par)}{ref if j==len(t.split(chr(10)*2))-1 else ""}</p>' for j,par in enumerate(t.split('\n\n')))+ ('</div>' if split else '')
   if h in d.get('tables',{}): body+=table(*d['tables'][h])
   if h in d.get('milestones',{}): body+='<ol class="milestones">'+''.join(f'<li><span class="ms-year">{e(y)}</span><div><h3>{e(n)}</h3><p>{prose_links(w)}</p></div></li>' for y,n,w in d['milestones'][h])+'</ol>'
   if h in d.get('stages',{}): body+='<ol class="stages">'+''.join(f'<li><span class="stage-n" aria-hidden="true">{i:02d}</span><h3>{e(n)}</h3><p>{e(w)}</p><dl><div><dt>Led by</dt><dd>{e(who)}</dd></div><div><dt>Record</dt><dd>{e(rec)}</dd></div></dl></li>' for i,(n,w,who,rec) in enumerate(d['stages'][h],1))+'</ol>'
   body+='</section>' 
 if path in KEY_PAGES:
  from rc13_layout import breakout as _bo
  _ar=[r for r in DOCS if r[0]=='AR-001'][0]
  body+=kp_render(path,_bo('us-arches'),doc_card(_ar[0],_ar[1],_ar[2],_ar[3],max(1,round(os.path.getsize(ROOT/'public'/'DHLAB-AR-001.pdf')/1024))))
 elif path in HUBS:
  body+=render_hub(path,P,section_label)
 elif essay:
  from rc13_layout import render_essay
  body+=render_essay(path,essay_items,prose_links)
 body=body.replace('<!--TOC-->','<nav class="toc" aria-label="On this page"><p>On this page</p>'+''.join(f'<a href="#{x}">{e(h)}</a>' for x,h in toc)+'</nav>' if len(toc)>=4 else '',1)
 if d.get('closing_photo'): body+=photo(d['closing_photo'])
 if path in ['resources','resources/revisions','resources/archive']:
  relevant=[r for r in DOCS if path in ['resources','resources/revisions'] or (path=='resources/archive' and r[0].startswith('IM')) or path==r[4]]
  _pub=lambda rows: ''.join(f'<div class="publication"><img class="pub-cover" src="/assets/cover-DHLAB-{code}.webp" alt="" width="64" height="83" loading="lazy"><small>DHLAB-{code} / REV {rev} / {date}</small><h3>{e(title)}</h3><p><a href="/{record}/">Document record</a><a href="/assets/DHLAB-{code}.pdf" download>Download PDF</a></p></div>' for code,title,rev,date,record,_ in rows)
  _cur=[r for r in relevant if not r[0].startswith('IM')]; _ret=[r for r in relevant if r[0].startswith('IM')]  # RC14: retained memoranda listed apart from current references
  body+='<section class="publication-list">'+('<h2>Published technical references</h2>'+_pub(_cur) if _cur else '')+(('<h2>Retained memoranda</h2>' if _cur else '<h2>Published technical references</h2>')+_pub(_ret) if _ret else '')+'</section>'
 if d.get("reading_refs"):
  body+='<section class="reading-reference"><h2>Interpretive references</h2>'+''.join(f'<p>{e(note)} {link(target)}</p>' for target,note in d["reading_refs"]) + '</section>'
 if path=='image-credits': body+=credits_html()
 body+=cited_block(path)
 if d['links'] and path not in KEY_PAGES and path not in HUBS: body+='<section class="related"><h2>Related pages</h2>'+cards(d['links'])+'</section>'
 body+='</article></div></div>'; write(path,shell(path,d['title'],body))
write('search',shell('search','Search','<section class="wrap band"><h1>Search technical information</h1><div id="search" class="utility"><label for="query">Search the site</label><input id="query" type="search" placeholder="Document identifier, topic, designation…" ><div class="search-suggest" role="group" aria-label="Suggested searches"><span>Try</span><button type="button" data-q="HAVEN">HAVEN</button><button type="button" data-q="RC-300">RC-300</button><button type="button" data-q="continuity">Continuity</button><button type="button" data-q="interoperability">Interoperability</button><button type="button" data-q="1998">1998</button></div><div id="results" aria-live="polite"></div></div><p class="index-note">Search returns the pages that contain every term entered, most relevant first. A page that does not contain a term is not returned for it.</p></section>'))
write('sitemap',shell('sitemap','Site index','<section class="wrap band"><h1>Site index</h1><p class="index-note">Every published page, under the section it belongs to. The index is compiled from the pages themselves, so it is as current as they are.</p>'+''.join(f'<h2>{section_label(n)}</h2><div class="indexlinks">'+''.join(link(p,arrow=False) for p in P if p==n or p.startswith(n+'/'))+'</div>' for n in NAV)+'</section>'))
from rc14_editorial import NOT_FOUND_PHOTO
from rc10_home import _pic as _nfpic
_nf=f'<figure class="nf-photo">{_nfpic(NOT_FOUND_PHOTO,"(max-width: 900px) 100vw, 40vw")}</figure>' if NOT_FOUND_PHOTO else ''
(OUT/'404.html').write_text(shell('404','Page not found','<section class="wrap band'+(' nf-grid' if _nf else '')+'"><div><h1>Page not found</h1><p class="lead">The requested address does not correspond to an available record. That an address does not correspond to a record is not, by itself, evidence that the record does not exist.</p><ul class="plain-links"><li><a href="/">Return to the homepage</a></li><li><a href="/search/">Search technical information</a></li><li><a href="/sitemap/">Browse the site index</a></li></ul></div>'+_nf+'</section>'), encoding='utf-8')
(OUT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+SITE_ORIGIN+'/sitemap.xml\n')
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+SITE_ORIGIN+url(p)+'</loc></url>' for p in ['',*P,'sitemap'])+'</urlset>')
# RC14: "Used on" in the image credits comes from the pages as built, so photographs placed by the designed
# key pages and by later passes are always listed.
import rc12_photos
_titles={}; _usage={}
for _f in sorted(OUT.rglob('index.html')):
 _h=_f.read_text(); _p=str(_f.parent.relative_to(OUT)).replace('.','')
 _t='Homepage' if _f.parent==OUT else re.search(r'<title>(.*?) \| Data Haven Labs</title>',_h)[1]
 for _k in dict.fromkeys(re.findall(r'/assets/photo-(us-[a-z-]+?)(?:-sm)?\.webp',_h)): _usage.setdefault(_k,[]).append(_t)
rc12_photos._used.clear(); rc12_photos._used.update({k:sorted(v,key=lambda t:(t!='Homepage',t)) for k,v in _usage.items()})
_cf=OUT/'image-credits'/'index.html'; _ch=_cf.read_text(); _a=_ch.index('<div class="tablewrap"><table><thead><tr><th>Subject</th>'); _b=_ch.index('</p>',_ch.index('Unsplash License',_a))+4
_cf.write_text(_ch[:_a]+credits_html()+_ch[_b:])
assets=OUT/'assets'; assets.mkdir(exist_ok=True)
for f in assets.iterdir():
 if f.name!='data.js' and not (ROOT/'public'/f.name).exists(): f.unlink()  # retired assets
for f in (ROOT/'public').iterdir(): shutil.copy(f,assets/f.name)
# The shipped stylesheet carries no comments: they are working notes, kept in public/site.css only.
_css=assets/'site.css'; _css.write_text(re.sub(r'\n{2,}','\n',re.sub(r'/\*.*?\*/','',_css.read_text(),flags=re.S)))
(assets/'data.js').write_text('window.DH_DATA='+json.dumps({'pages':[{'path':url(p),'title':d['title'],'deck':d['deck'],'sections':[(h,__import__('re').sub(r'\[([^\]]+)\]\([a-z0-9/-]+\)',r'\1',t)) for h,t in d['sections'] if not h.startswith('§ ')]} for p,d in P.items()],'models':MODELS},ensure_ascii=False)+';')
# Verify all local hyperlinks point to an existing file or page.
from html.parser import HTMLParser
class Parser(HTMLParser):
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k in ('href','src') and v and v.startswith('/'):
    target=OUT/v.lstrip('/'); assert (target/'index.html').exists() if v.endswith('/') else target.exists(), (self.file,v)
for f in OUT.rglob('*.html'):
 p=Parser(); p.file=f; p.feed(f.read_text())
print(f'Built and link-checked {len(list(OUT.rglob("*.html")))} HTML pages.')
