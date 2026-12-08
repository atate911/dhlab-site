"""Static + real HTTP smoke test. Run from any directory with Python 3."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from urllib.request import urlopen
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from collections import deque
import re,json,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]/'site'
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=[];self.h1=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='h1':self.h1+=1
  for key in ('href','src'):
   if key in a:self.links.append((tag,a[key]))
files={('/'+str(f.relative_to(ROOT).parent).replace('.','',1) if f.parent==ROOT else '/'+str(f.relative_to(ROOT).parent)+'/'):f for f in ROOT.rglob('index.html')}
assert len(files)==86  # RC14 added development/engagement
links={}
for path,f in list(files.items())+[('/404.html',ROOT/'404.html')]:
 p=Parser();txt=f.read_text();p.feed(txt);assert p.h1==1,(f,p.h1);assert len(p.ids)==len(set(p.ids)),f
 assert not re.search(r'\[[^\]]+\]\([a-z0-9/-]+\)',txt),f
 links[path]=[]
 for tag,v in p.links:
  if v.startswith('#'):assert v[1:] in p.ids,(f,v)
  if v.startswith('/'):
   x=urlsplit(v).path;dest=ROOT/unquote(x).lstrip('/');assert (dest/'index.html' if x.endswith('/') else dest).is_file(),(f,v)
   if tag=='a' and x in files:links[path].append(x)
seen={'/'};q=deque(seen)
while q:
 for n in links[q.popleft()]:
  if n not in seen:seen.add(n);q.append(n)
assert seen==set(files),set(files)-seen
ET.parse(ROOT/'sitemap.xml')
assert len(list((ROOT/'assets').glob('*.pdf')))==6
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)));Thread(target=server.serve_forever,daemon=True).start()
try:
 paths=list(files)+['/404.html','/robots.txt','/sitemap.xml']+['/assets/'+f.name for f in (ROOT/'assets').iterdir()]
 for path in paths:
  with urlopen(f'http://127.0.0.1:{server.server_port}'+path,timeout=5) as r:
   assert r.status==200 and r.read(),path
 print(f'PASS: {len(files)} reachable content pages, 404 page, local hyperlinks and fragments, metadata sitemap, {len(paths)} real HTTP endpoints.')
finally:server.shutdown();server.server_close()
