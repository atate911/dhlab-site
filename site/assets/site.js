/* Link helper: on the normal site paths stay as written; the portable copy (site-portable/, html[data-root]) rewrites them to relative files. */
const DHU=p=>{const r=document.documentElement.dataset.root;if(r==null||!p.startsWith('/'))return p;const [path,rest='']=p.split(/(?=[?#])/);return r+path.slice(1)+(path.endsWith('/')?'index.html':'')+rest};
(()=>{const b=document.querySelector('.menu-toggle'),n=document.querySelector('#primary-nav');if(!b||!n)return;document.documentElement.classList.add('nav-enhanced');b.addEventListener('click',()=>{const open=b.getAttribute('aria-expanded')==='true';b.setAttribute('aria-expanded',String(!open));n.classList.toggle('is-open',!open)});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&b.getAttribute('aria-expanded')==='true'){b.setAttribute('aria-expanded','false');n.classList.remove('is-open');b.focus()}})})();
(()=>{const nav=document.querySelector('.section-nav');if(nav&&matchMedia('(max-width: 800px)').matches)nav.open=false;document.querySelectorAll('aside a.selected,nav a.active').forEach(a=>a.setAttribute('aria-current',a.classList.contains('selected')?'page':'true'));document.querySelectorAll('.tablewrap').forEach(el=>{el.tabIndex=0;el.setAttribute('role','region');el.setAttribute('aria-label','Scrollable technical table')});if(!window.DH_DATA){document.querySelectorAll('.utility').forEach(el=>el.textContent='Technical data could not be loaded. Refresh the page or browse the site index.');return}const {pages,models}=window.DH_DATA;const $=id=>document.getElementById(id);const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));const table=(heads,rows)=>'<div class="tablewrap"><table><thead><tr>'+heads.map(h=>`<th>${esc(h)}</th>`).join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map(v=>`<td>${esc(v)}</td>`).join('')+'</tr>').join('')+'</tbody></table></div>';const select=(id,opts)=>`<select id="${id}">${opts.map(([v,t])=>`<option value="${esc(v)}">${esc(t)}</option>`).join('')}</select>`;
if($('search')){const q=$('query'),r=$('results');function run(){const terms=q.value.toLowerCase().trim().split(/\s+/).filter(Boolean);if(!terms.length){r.textContent='Enter a term or technical designation.';return}const norm=s=>s.toLowerCase();const score=p=>terms.reduce((n,t)=>n+(norm(p.title).includes(t)?12:0)+(norm(p.deck).includes(t)?6:0)+(norm(p.path).includes(t)?4:0)+(norm(JSON.stringify(p.sections)).includes(t)?1:0),0);const found=pages.filter(p=>terms.every(t=>norm(JSON.stringify(p)).includes(t))).sort((a,b)=>score(b)-score(a)||a.title.localeCompare(b.title));const SEC={organization:'Company',technology:'Technology',applications:'Applications',development:'Development',resources:'Resources',perspectives:'Perspectives'};const rx=new RegExp('('+terms.map(t=>esc(t).replace(/[.*+?^${}()|[\]\\]/g,'\\$&')).join('|')+')','gi');const hl=s=>esc(s).replace(rx,'<mark>$1</mark>');if(!found.length){r.innerHTML=`<p class="search-empty">No pages match <strong>${esc(q.value.trim())}</strong>. Try a broader term, a designation such as RC-300, or one of the suggestions above.</p>`;return}r.innerHTML=`<p>${found.length} ${found.length===1?'page':'pages'}</p>`+found.map(p=>`<div class="news"><small>${SEC[p.path.split('/')[1]]||'Website'}</small><a href="${DHU(p.path)}">${hl(p.title)}</a><p>${hl(p.deck)}</p></div>`).join('')}q.addEventListener('input',run);document.querySelectorAll('.search-suggest button').forEach(b=>b.addEventListener('click',()=>{q.value=b.dataset.q;run();q.focus()}));q.value=new URLSearchParams(location.search).get('q')||'';run()}
if($('compare')){let el=$('compare');let opts=models.map(m=>[m[0],'RC-'+m[0]+' — '+m[1]]);el.innerHTML='<div class="controls"><div><label for="left">First family</label>'+select('left',opts)+'</div><div><label for="right">Second family</label>'+select('right',opts)+'</div></div><div id="comparison" aria-live="polite"></div>'; $('left').value='200';$('right').value='300';function run(){let a=models.find(m=>m[0]===$('left').value),b=models.find(m=>m[0]===$('right').value);const F=JSON.parse(el.dataset.figs||'{}'),fig=m=>F[m[0]]?`<figure><img src="${DHU(F[m[0]][0])}" alt="${esc(F[m[0]][1])}" width="724" height="543"><figcaption><span><strong>RC-${m[0]}</strong> ${esc(F[m[0]][2])}</span></figcaption></figure>`:'';$('comparison').innerHTML=`<div class="cmp-figs">${fig(a)}${fig(b)}</div>`+table(['Parameter','RC-'+a[0],'RC-'+b[0]],['Configuration basis','Integration topology','Primary environment','Continuity profile','Realization pathway','Substrate relationship','Variants','Reference revision'].map((k,i)=>[k,a[i+2],b[i+2]]))}el.addEventListener('change',run);run()}
if($('assess')){let el=$('assess');const vary=[['limited','Limited'],['extended','Extended'],['unknown','Not yet known']];const lab=(f,q,t)=>`<label for="${f}">${q} <span class="assess-term">${t}</span></label>`;el.innerHTML=lab('struct','Will the arrangement itself change?','Structural variability: limited if the current description can cover the change')+select('struct',vary)+lab('context','Will the conditions it is used under change?','Contextual variability: limited if the current account of its use still applies')+select('context',vary)+lab('continuity','What has to survive the change?','Principal continuity requirement')+select('continuity',[['C0','What it is built from (C0)'],['C1','How its parts connect (C1)'],['C2','How it is described (C2)'],['C3','What it is needed for (C3)']])+'<p><button type="button" id="evaluate">Evaluate applicability</button></p><div id="assessment" aria-live="polite"></div>';const NAME={A:'Steady: the arrangement and its conditions both hold.',B:'Growing: the arrangement grows; the purpose holds.',C:'Shifting: the same arrangement, with changing requirements.',D:'Moving: both are changing at once.'};const FAM={100:'Foundational',200:'Extended integration',300:'Adaptive realization'};const dhRender=()=>{let s=$('struct').value,c=$('context').value,k=$('continuity').value;let env=s==='unknown'||c==='unknown'?'X':s==='limited'?(c==='limited'?'A':'C'):(c==='limited'?'B':'D');if(env==='X'){let dim=s==='unknown'&&c==='unknown'?'Structural and contextual variability':s==='unknown'?'Structural variability':'Contextual variability';$('assessment').innerHTML=`<div class="result"><small>Preliminary assessment</small><h2>OE-X / No family selected</h2><p>${dim}: not yet characterized · Evaluation status: E0 — Further characterization required</p><p>In a characterization record that is a result, not a gap. No reference family is selected until both dimensions can be characterized, and the absence of a selection is not <a href="${DHU('/resources/archive/rc-000/')}">RC-000</a>.</p><a href="${DHU('/applications/environments/#what-if-one-dimension-is-unknown')}">What OE-X records</a></div>`;return}let rc=['C','D'].includes(env)?300:env==='B'?200:100;let supported=(rc===100?['C0','C1']:rc===200?['C1','C2']:['C1','C2','C3']).includes(k);$('assessment').innerHTML=`<div class="result"><small>Preliminary assessment</small><h2>OE-${env} / RC-${rc}</h2><p>${NAME[env]}</p><p>Continuity: ${k} · Evaluation status: ${supported?'E1 — Characterized':'E0 — Further characterization required'}</p><a href="${DHU(`/technology/configurations/rc-${rc}/`)}">RC-${rc} · ${FAM[rc]}</a><p>${supported?'This is a starting reference, not an acceptance decision.':'The requested continuity class is outside the typical profile of this environment’s reference family. Review the continuity requirement and environment classification before selecting a configuration.'}</p><a href="${DHU('/applications/environments/')}">Review environment classes</a></div>`};
/* RC16: the assessment works through its characterization in stages before it answers (instant with reduced motion). */
$('evaluate').onclick=()=>{const out=$('assessment'),btn=$('evaluate'),s=$('struct').value,c=$('context').value;
 if(matchMedia('(prefers-reduced-motion: reduce)').matches){dhRender();return}
 const unk=s==='unknown'||c==='unknown',word=v=>v==='unknown'?'Not yet known':v==='limited'?'Limited':'Extended';
 const steps=[['Characterizing structural variability',word(s)],['Characterizing contextual variability',word(c)],['Assigning an environment class',unk?'Not assigned':'Assigned'],['Comparing the continuity requirement with the family profile',unk?'Not applicable':'Compared'],['Recording the result','Recorded']];
 btn.disabled=true;out.setAttribute('aria-busy','true');
 out.innerHTML=`<div class="assess-run"><small>Preliminary assessment in progress</small><ol>${steps.map(([a])=>`<li><span>${a}</span><span class="st"></span></li>`).join('')}</ol><div class="assess-bar"><i></i></div></div>`;
 const lis=out.querySelectorAll('li'),bar=out.querySelector('.assess-bar i');let i=0;
 const tick=()=>{if(i>0){lis[i-1].classList.replace('now','done');lis[i-1].querySelector('.st').textContent=steps[i-1][1]}
  if(i===steps.length){setTimeout(()=>{btn.disabled=false;out.removeAttribute('aria-busy');dhRender()},500);return}
  lis[i].classList.add('now');lis[i].querySelector('.st').textContent='…';bar.style.width=((i+1)/steps.length*100)+'%';i++;setTimeout(tick,520+Math.random()*280)};
 tick()};
el.addEventListener('change',()=>{if(!$('evaluate').disabled)$('assessment').textContent=''})}
if($('maturity')){let el=$('maturity');el.innerHTML=['Architectural','Configuration','Realization'].map((n,i)=>`<label for="m${i}">${n} maturity</label><input id="m${i}" type="range" min="0" max="7" value="${6-i*2}">`).join('')+'<div id="mresult" class="result" aria-live="polite"></div>';function run(){let v=[0,1,2].map(i=>$('m'+i).value);$('mresult').innerHTML=`<small>Dimensional maturity designation</small><h2>RMC[${v.join(':')}]</h2><p>${new Set(v).size===1?'Dimensional convergence established. Equivalent designations do not establish equivalence of underlying characteristics.':'Nonuniform maturity distribution. Dimensional designations should be retained independently.'}</p><p>Aggregate maturity: Not independently determined.</p>`}el.addEventListener('input',run);run()}
if($('register')){let el=$('register'),kind=el.dataset.kind;let rows=pages.filter(p=>kind==='resources/archive'?p.path.startsWith('/resources/archive/'):p.path.startsWith('/resources/')||p.path.includes('/rc-'));el.innerHTML='<label for="filter">Filter reference records</label><input id="filter" type="search" placeholder="Identifier or title"><div id="records"></div>';let all=false;function run(){let q=$('filter').value.toLowerCase();let f=rows.filter(p=>(p.title+' '+p.deck).toLowerCase().includes(q));let shown=(q||all)?f:f.slice(0,8);$('records').innerHTML=`<p>${q?f.length+' matching records':'Showing '+shown.length+' of '+f.length+' records'}</p>`+shown.map(p=>`<div class="news"><a href="${DHU(p.path)}">${esc(p.title)}</a><p>${esc(p.deck)}</p></div>`).join('')+(shown.length<f.length?`<button type="button" class="show-all">Show all ${f.length} records</button>`:'');let btn=$('records').querySelector('.show-all');if(btn)btn.addEventListener('click',()=>{all=true;run();$('records').querySelectorAll('.news a')[8]?.focus()})}$('filter').addEventListener('input',run);run()}
})();
// Illustrative network: 2 cycles of 12 vertices, with 6 additional intra-group chords each.
(()=>{const fig=document.querySelector('.network-demo');if(!fig)return;const states={original:{bridges:[[0,18]],explanation:'Two groups share one connection. Interrupt it to see how much depends on a single relationship.'},interrupted:{bridges:[],explanation:'The same 24 elements are present, but the loss of one connection leaves two independent groups.'},reconfigured:{bridges:[[2,16]],explanation:'A different connection reunites the groups. Connectivity is restored without adding an element.'}};const local=[];for(const s of [0,12])for(let i=0;i<12;i++){local.push([s+i,s+(i+1)%12]);if(i%2===0)local.push([s+i,s+(i+4)%12]);}function render(name){const state=states[name],edges=[...local,...state.bridges],adj=Array.from({length:24},()=>[]);for(const [a,b] of edges){adj[a].push(b);adj[b].push(a)}let groups=0;const seen=new Set();for(let i=0;i<24;i++){if(seen.has(i))continue;groups++;const stack=[i];seen.add(i);while(stack.length)for(const j of adj[stack.pop()])if(!seen.has(j)){seen.add(j);stack.push(j)}}fig.dataset.state=name;fig.querySelectorAll('[data-network]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.network===name)));document.getElementById('network-links').textContent=edges.length;document.getElementById('network-groups').textContent=groups;document.getElementById('network-explanation').textContent=state.explanation;fig.querySelector('#graph-desc').textContent=state.explanation;}fig.querySelectorAll('[data-network]').forEach(b=>b.addEventListener('click',()=>render(b.dataset.network)));render('original')})();

// Header: solid and shadowed once the page scrolls (over the homepage photo it starts transparent).
(()=>{const h=document.documentElement;let on=null;const set=()=>{const v=scrollY>24;if(v!==on){on=v;h.classList.toggle('is-scrolled',v)}};addEventListener('scroll',set,{passive:true});set()})();
// On this page: mark the last section whose heading has passed under the header.
(()=>{const toc=document.querySelector('.toc');if(!toc)return;const links=[...toc.querySelectorAll('a')];const heads=links.map(a=>document.getElementById(decodeURIComponent(a.hash.slice(1))));let cur=-1,queued=false;const mark=()=>{queued=false;let n=0;heads.forEach((h,k)=>{if(h&&h.getBoundingClientRect().top<160)n=k});if(n!==cur){cur=n;links.forEach((a,k)=>k===n?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'))}};addEventListener('scroll',()=>{if(!queued){queued=true;requestAnimationFrame(mark)}},{passive:true});mark()})();

// Motion: large photographs settle into place as they enter view. Off under reduced motion.
(()=>{const els=document.querySelectorAll('.reveal');if(!els.length||!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;document.documentElement.classList.add('motion');const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -12% 0px'});els.forEach(el=>{const r=el.getBoundingClientRect();if(r.top<innerHeight*.9)el.classList.add('in');io.observe(el)})})();

// HAVEN at a glance: layer explorer. Selecting a layer lights it in the model and opens its description.
(()=>{const btns=[...document.querySelectorAll('.kp-layer')];if(!btns.length)return;const fig=document.getElementById('layer-figure'),cap=document.getElementById('layer-caption');
btns.forEach(b=>b.addEventListener('click',()=>{const on=b.getAttribute('aria-pressed')!=='true';btns.forEach(x=>{x.setAttribute('aria-pressed','false');document.getElementById('layer-'+x.dataset.layer).hidden=true});
if(on){b.setAttribute('aria-pressed','true');document.getElementById('layer-'+b.dataset.layer).hidden=false}
const k=on?b.dataset.layer:'none';fig.src=DHU('/assets/haven-layer-'+k+'.svg');fig.alt=on?'The five layers of HAVEN, with the '+b.querySelector('span').textContent+' highlighted':'The five layers of HAVEN, generation 04';
cap.textContent=on?b.querySelector('span').textContent+' within the generalized model of HAVEN, generation 04.':'Generalized model of HAVEN, generation 04.'}))})();

/* RC16 motion. Everything below has a still form: with "reduce motion" set nothing moves, and anything that moves
   for more than five seconds has a pause control. Animations stop while they are off screen. */
const DH_RM=matchMedia('(prefers-reduced-motion: reduce)');
const dhWhileVisible=(el,on,off,threshold=.2)=>{if(!('IntersectionObserver' in window)){on();return}new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting?on():off()),{threshold}).observe(el)};

// Homepage film: wide screens only, after the page has loaded, never with reduced motion or a data saver.
(()=>{const v=document.querySelector('.hx-film'),b=document.querySelector('.hx-film-toggle');if(!v||!b)return;
if(DH_RM.matches||!matchMedia('(min-width: 900px)').matches||(navigator.connection&&navigator.connection.saveData))return;
let userPaused=false,inView=true;
const label=()=>{b.querySelector('.hx-film-label').textContent=v.paused?'Play background film':'Pause background film';b.classList.toggle('is-paused',v.paused)};
const play=()=>{if(!userPaused&&inView)v.play().then(label).catch(()=>{})};
const start=()=>{v.src=DHU(v.dataset.src);
 v.addEventListener('playing',()=>{v.classList.add('is-playing');b.hidden=false;label()},{once:true});play()};
b.addEventListener('click',()=>{userPaused=!v.paused;userPaused?v.pause():v.play().catch(()=>{});label()});
v.addEventListener('pause',label);v.addEventListener('play',label);
DH_RM.addEventListener?.('change',e=>{if(e.matches){userPaused=true;v.pause()}});
dhWhileVisible(v.closest('.hx-hero'),()=>{inView=true;if(v.src)play()},()=>{inView=false;if(!v.paused)v.pause()},.05);
const go=()=>('requestIdleCallback' in window?requestIdleCallback(start,{timeout:2000}):setTimeout(start,600));
document.readyState==='complete'?go():addEventListener('load',go,{once:true})})();

// Layer diagram, live: signals cross IF-S to IF-A and come back; the status line counts round trips and changes.
(()=>{if(DH_RM.matches)return;document.querySelectorAll('.hv-live').forEach(fig=>{
const svg=fig.querySelector('svg'),pul=svg.querySelector('.hv-pulses'),btn=fig.querySelector('.motion-toggle'),trips=fig.querySelector('.hv-trips');
const layers=[...svg.querySelectorAll('.hv-layer')],ifs=[...fig.querySelectorAll('.hv-ifs li')];
const gaps=[0,1,2,3].map(g=>[...svg.querySelectorAll(`.hv-link[data-gap="${g}"]`)].map(p=>{const m=p.getAttribute('d').match(/M([\d.]+) ([\d.]+) V([\d.]+)/);return{x:m[1],y1:+m[2],y2:+m[3]}}));
const dots=gaps[0].map(()=>{const c=document.createElementNS('http://www.w3.org/2000/svg','circle');c.setAttribute('r','4.4');c.setAttribute('class','hv-dot');pul.appendChild(c);return c});
const L=(k,d)=>({t:'light',k,d}),G=(g,dir)=>({t:'go',g,dir,d:820});
const seq=[L(0,800),G(0,1),L(1,420),G(1,1),L(2,420),G(2,1),L(3,420),G(3,1),L(4,1400),G(3,-1),L(3,420),G(2,-1),L(2,420),G(1,-1),L(1,420),G(0,-1),L(0,700)];
const total=seq.reduce((a,s)=>a+s.d,0);let acc=0,last=null,raf=0,running=false,userPaused=false,shown=-1;
const draw=ms=>{const trip=Math.floor(ms/total);if(trip!==shown){shown=trip;trips.textContent=trip}
 let tt=ms%total,ph=seq[0];for(ph of seq){if(tt<ph.d)break;tt-=ph.d}const f=tt/ph.d;
 layers.forEach((g,i)=>g.classList.toggle('on',ph.t==='light'&&ph.k===i));ifs.forEach((li,i)=>li.classList.toggle('on',ph.t==='go'&&ph.g===i));
 if(ph.t==='go'){const e=f<.5?2*f*f:1-2*(1-f)*(1-f);gaps[ph.g].forEach((c,i)=>{const y=ph.dir>0?c.y1+(c.y2-c.y1)*e:c.y2+(c.y1-c.y2)*e;dots[i].setAttribute('cx',c.x);dots[i].setAttribute('cy',y.toFixed(1));dots[i].style.opacity=Math.min(1,Math.sin(Math.PI*f)*2.2)})}
 else dots.forEach(d=>d.style.opacity=0)};
const frame=now=>{if(last!==null)acc+=Math.min(now-last,100);last=now;draw(acc);raf=requestAnimationFrame(frame)};
const play=()=>{if(running||userPaused)return;running=true;last=null;raf=requestAnimationFrame(frame)};
const stop=()=>{running=false;cancelAnimationFrame(raf)};
fig.classList.add('is-live');btn.hidden=false;
btn.addEventListener('click',()=>{userPaused=!userPaused;btn.textContent=userPaused?'Play animation':'Pause animation';userPaused?stop():play()});
dhWhileVisible(fig,play,stop)})})();

// HAVEN in practice: the pumping-station loop, run live. Same model and tuning as DHLAB-AR-001 Annex D:
// PI control (Kp 2.2, Ki 0.6), a first-order process (2.5 s), pump pulsation at 1.7 Hz plus noise, load steps
// every 20 s. Both transmitters see the same disturbances; only the filtering differs.
(()=>{const fig=document.querySelector('.loop-live');if(!fig)return;
const cv=fig.querySelector('canvas'),ctx=cv.getContext('2d'),btn=fig.querySelector('.motion-toggle'),opts=[...fig.querySelectorAll('[data-tau]')];
let seed=4;const rnd=()=>(seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296;
let spare=null;const gauss=()=>{if(spare!==null){const s=spare;spare=null;return s}let u=0;while(!u)u=rnd();const v=rnd(),r=Math.sqrt(-2*Math.log(u));spare=r*Math.sin(2*Math.PI*v);return r*Math.cos(2*Math.PI*v)};
const SP=50,KP=2.2,KI=.6,DT=.02,WIN=30,EVERY=2,N=WIN/(DT*EVERY);
const mk=tau=>({tau,p:SP,m:SP,i:(SP/1.05)/KI,u:SP,h:[]});const loops=[mk(1),mk(.05)];let t=0,k=0,sel=0;
const step=()=>{const load=Math.floor(t/20)%2?8:0,noise=gauss()*3.2+1.6*Math.sin(2*Math.PI*1.7*t);
 for(const L of loops){let u=KP*(SP-L.m)+KI*L.i;u=Math.min(100,Math.max(0,u));L.u=u;L.p+=DT*((1.05*u-load-L.p)/2.5);L.m+=DT*(L.p+noise-L.m)/L.tau;L.i+=(SP-L.m)*DT}
 t+=DT;if(++k%EVERY===0)for(const L of loops){L.h.push(L.u);if(L.h.length>N)L.h.shift()}};
for(let s=0;s<WIN/DT;s++)step();   // start with a full window
const css=getComputedStyle(document.documentElement),col=n=>css.getPropertyValue(n).trim()||'#000';
const C={ink:col('--ink'),faint:col('--steel-300'),grid:col('--steel-200'),label:col('--steel-600'),hi:col('--signal-deep')};
const size=()=>{const w=cv.clientWidth||960,r=Math.min(devicePixelRatio||1,2);cv.width=Math.round(w*r);cv.height=Math.round(w*r*(w<560?.55:1/3));ctx.setTransform(r,0,0,r,0,0)};
const travel=L=>{const h=L.h.slice(-Math.round(10/(DT*EVERY)));let s=0;for(let i=1;i<h.length;i++)s+=Math.abs(h[i]-h[i-1]);return s};
const read=fig.querySelector('.loop-travel'),pv=fig.querySelector('.loop-pv'),which=fig.querySelector('.loop-which');
const draw=()=>{const r=Math.min(devicePixelRatio||1,2),W=cv.width/r,H=cv.height/r,x0=38,y0=10,w=W-x0-8,h=H-y0-26;
 ctx.clearRect(0,0,W,H);ctx.font='12px Archivo, system-ui, sans-serif';ctx.lineWidth=1;
 for(const v of [0,25,50,75,100]){const y=y0+h*(1-v/100);ctx.strokeStyle=C.grid;ctx.beginPath();ctx.moveTo(x0,y+.5);ctx.lineTo(x0+w,y+.5);ctx.stroke();ctx.fillStyle=C.label;ctx.textAlign='right';ctx.fillText(v+'%',x0-6,y+4)}
 [['−30 s',0,'left'],['−20 s',1/3,'center'],['−10 s',2/3,'center'],['now',1,'right']].forEach(([s,f,al])=>{ctx.textAlign=al;ctx.fillText(s,x0+w*f,H-6)});
 const line=(L,c,wd)=>{ctx.strokeStyle=c;ctx.lineWidth=wd;ctx.beginPath();L.h.forEach((v,i)=>{const x=x0+w*i/(N-1),y=y0+h*(1-v/100);i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.stroke()};
 line(loops[1-sel],C.faint,1);line(loops[sel],sel?C.hi:C.ink,1.8);
 read.textContent=Math.round(travel(loops[sel]))+'% of stroke';pv.textContent=loops[sel].p.toFixed(1)+'% of range'};
opts.forEach((b,i)=>b.addEventListener('click',()=>{sel=i;opts.forEach((x,j)=>x.setAttribute('aria-pressed',String(j===i)));which.textContent=i?'Replacement, 0.05 s filter':'Original, 1.0 s filter';draw()}));
size();draw();addEventListener('resize',()=>{size();draw()});
if(DH_RM.matches)return;
let last=null,carry=0,raf=0,running=false,userPaused=false;
const frame=now=>{if(last!==null){carry+=Math.min((now-last)/1000,.1);while(carry>=DT){step();carry-=DT}draw()}last=now;raf=requestAnimationFrame(frame)};
const play=()=>{if(running||userPaused)return;running=true;last=null;raf=requestAnimationFrame(frame)};
const stop=()=>{running=false;cancelAnimationFrame(raf)};
btn.hidden=false;btn.addEventListener('click',()=>{userPaused=!userPaused;btn.textContent=userPaused?'Play simulation':'Pause simulation';userPaused?stop():play()});
dhWhileVisible(fig,play,stop)})();

// Figure bands: whole numbers roll in like an odometer when the band comes into view; a zero spins first.
(()=>{if(DH_RM.matches||!('IntersectionObserver' in window))return;
document.querySelectorAll('.hx-figures').forEach(dl=>{const dds=[...dl.querySelectorAll('dd')].filter(d=>/^\d{1,4}$/.test(d.textContent.trim()));if(!dds.length)return;
 dds.forEach(dd=>{const v=dd.textContent.trim();dd.classList.add('odo');
  dd.innerHTML=`<span class="odo-sr">${v}</span>`+[...v].map((ch,i)=>{const d=+ch,spins=v==='0'?2:1,n=10*spins+d;
   return `<span class="odo-col" aria-hidden="true"><span class="odo-reel" style="--n:${n};--d:${v==='0'?2.6:1.1+i*.28}s">${Array.from({length:n+1},(_,j)=>`<span>${j%10}</span>`).join('')}</span></span>`}).join('')});
 new IntersectionObserver((es,io)=>es.forEach(e=>{if(e.isIntersecting){dl.classList.add('odo-go');io.disconnect()}}),{threshold:.6}).observe(dl)})})();

// Our story: the timeline line is drawn down the page as it is read.
(()=>{const ol=document.querySelector('.milestones');if(!ol||DH_RM.matches)return;ol.classList.add('is-drawn');
const items=[...ol.children];let q=false;
const upd=()=>{q=false;const r=ol.getBoundingClientRect(),mark=innerHeight*.62,f=Math.min(1,Math.max(0,(mark-r.top)/r.height));
 ol.style.setProperty('--drawn',f.toFixed(4));items.forEach(li=>li.classList.toggle('in',li.getBoundingClientRect().top+18<mark))};
addEventListener('scroll',()=>{if(!q){q=true;requestAnimationFrame(upd)}},{passive:true});addEventListener('resize',upd);upd()})();
