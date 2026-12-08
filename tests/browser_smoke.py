from pathlib import Path
import re,base64,mimetypes,json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]/'site'
# Environment blocks browser HTTP navigation. Inline the exact generated resources and execute real scripts.
def content(path):
 f=root/path.lstrip('/')/'index.html'; h=f.read_text().replace('loading=lazy','loading=eager').replace('loading="lazy"','loading="eager"');h=h.replace('<link rel="stylesheet" href="/assets/site.css">','<style>'+ (root/'assets/site.css').read_text()+'</style>');h=re.sub(r'<script defer src="/assets/([^\"]+)"></script>',lambda m:'<script>'+ (root/'assets'/m[1]).read_text().replace('</script','<\\/script')+'</script>',h);# deferred scripts must run after body
 scripts=re.findall(r'<script>.*?</script>',h,re.S);h=re.sub(r'<script>.*?</script>','',h,flags=re.S);h=h.replace('</body>',''.join(scripts)+'</body>');h=re.sub(r'src="(/assets/[^\"]+)"',lambda m:'src="data:'+ (mimetypes.guess_type(m[1])[0] or 'application/octet-stream')+';base64,'+base64.b64encode((root/m[1].lstrip('/')).read_bytes()).decode()+'"',h);return h
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 paths=['/','/organization/','/technology/','/technology/haven/','/applications/','/technology/configurations/','/technology/configurations/rc-300/','/technology/configurations/variant-320/','/resources/standards/310/','/resources/archive/reconciliation/','/resources/faq/','/resources/','/search/','/technology/configurations/compare/','/technology/configurations/assess/','/development/maturity/','/organization/history/','/organization/heritage/','/organization/convergence/','/organization/capabilities/','/applications/in-practice/','/technology/at-a-glance/']
 for width in [1280,390,320]:
  page.set_viewport_size({'width':width,'height':900})
  for path in paths:
   page.set_content(content(path));page.evaluate('Promise.all(Array.from(document.images).map(i=>i.decode()))');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(width,path,page.evaluate('document.documentElement.scrollWidth')); assert page.evaluate('Array.from(document.images).every(i=>i.complete && i.naturalWidth>0)'),path
   if width==1280 and path=='/':page.screenshot(path=str(root.parent/'tests'/'desktop-preview.png'),full_page=True)
   if width==390 and path=='/':page.screenshot(path=str(root.parent/'tests'/'mobile-preview.png'),full_page=True)
   if width==390 and path=='/technology/': assert not page.locator('.section-nav').evaluate('(e)=>e.open');page.locator('.section-nav summary').click();assert page.locator('.section-nav').evaluate('(e)=>e.open')
 page.set_viewport_size({'width':1280,'height':900})
 page.set_content(content('/'));
 for state,links,groups in [('original','37','1'),('interrupted','36','2'),('reconfigured','37','1')]:
  page.locator('[data-network="'+state+'"]').click();assert page.locator('#network-links').inner_text()==links and page.locator('#network-groups').inner_text()==groups;assert page.locator('[data-network="'+state+'"]').get_attribute('aria-pressed')=='true'
 page.set_content(content('/search/'));page.locator('#query').fill('RC-320'); assert 'RC-320' in page.locator('#results .news a').first.inner_text();page.locator('#query').fill('zzzznotfound');assert '0 matching' in page.locator('#results').inner_text()
 page.set_content(content('/technology/configurations/compare/'));page.locator('#left').select_option('100');page.locator('#right').select_option('400');assert 'RC-100' in page.locator('#comparison').inner_text() and 'RC-400' in page.locator('#comparison').inner_text()
 page.set_content(content('/technology/configurations/assess/'))
 for s,c,env,rc in [('limited','limited','A','100'),('extended','limited','B','200'),('limited','extended','C','300'),('extended','extended','D','300'),('unknown','limited','X','400')]:
  page.locator('#struct').select_option(s);page.locator('#context').select_option(c);page.locator('#continuity').select_option('C1');page.locator('#evaluate').click();assert f'OE-{env} / RC-{rc}' in page.locator('#assessment').inner_text()
 page.locator('#struct').select_option('limited');page.locator('#context').select_option('limited');page.locator('#continuity').select_option('C3');page.locator('#evaluate').click();assert 'E0' in page.locator('#assessment').inner_text()
 page.set_content(content('/development/maturity/'));page.locator('#m0').fill('3');assert 'RMC[3:4:2]' in page.locator('#mresult').inner_text()
 page.set_content(content('/resources/faq/'));page.locator('article details summary').first.click();assert page.locator('article details').first.evaluate('(e)=>e.open')
 page.set_content(content('/resources/'));page.locator('#filter').fill('general architecture');assert 'General Architecture Overview' in page.locator('#records').inner_text()
 assert not errors,errors
 print(f'PASS: {len(paths)} pages at 3 widths, local images, mobile menu, network demonstration (3 states), search ranking/empty result, comparison, five environment paths and conflict case, maturity, FAQ, reference filter. Browser assets injected; live browser navigation not tested.');b.close()
