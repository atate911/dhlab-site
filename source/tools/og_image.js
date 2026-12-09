// Link-preview image (Open Graph / Twitter card) for www.dhlab.us, 1200 x 630.
// Rendered from the site's own pieces (hero photograph, mark, wordmark, Archivo) so the card shared in a message
// matches the homepage. Output: public/og-image.jpg, copied into site/assets by the build.
//   NODE_PATH=$(npm root -g) node source/tools/og_image.js
const path = require('path');
const fs = require('fs');
const {chromium} = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const PUB = path.join(ROOT, 'public');
const url = f => 'file://' + path.join(PUB, f);

const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:"Archivo";src:url(${url('font-archivo.woff2')}) format("woff2-variations");font-weight:100 900;font-stretch:62% 125%}
*{margin:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;background:#101c25;font-family:"Archivo",sans-serif;color:#fff}
.bg{position:absolute;inset:0;background:url(${url('photo-us-interchange.webp')}) center 40%/cover}
.shade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(16,28,37,.92) 0%,rgba(16,28,37,.78) 48%,rgba(16,28,37,.35) 100%)}
.brand{position:absolute;left:72px;top:64px;display:flex;align-items:center;gap:18px}
.brand img.mark{width:48px;height:48px}
.brand img.word{height:24px}
h1{position:absolute;left:72px;bottom:150px;font-size:112px;line-height:.95;font-weight:700;font-stretch:72%;letter-spacing:-.012em}
p{position:absolute;left:72px;bottom:86px;font-size:27px;font-weight:450;color:#d7e1e7;letter-spacing:.005em}
.rule{position:absolute;left:72px;bottom:132px;width:64px;height:4px;background:#b6d47b}
</style></head><body>
<div class="bg"></div><div class="shade"></div>
<div class="brand"><img class="mark" src="${url('brand-mark.svg')}"><img class="word" src="${url('wordmark-light.svg')}"></div>
<h1>Better systems.<br>Not more systems.</h1><div class="rule"></div>
<p>Advanced systems development since 1998</p>
</body></html>`;

(async () => {
  const tmp = path.join(require('os').tmpdir(), 'dhlab-og.html');
  fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1200, height: 630}, deviceScaleFactor: 1});
  await p.goto('file://' + tmp, {waitUntil: 'networkidle'});
  await p.evaluate(() => document.fonts.ready);
  const out = path.join(PUB, 'og-image.jpg');
  await p.screenshot({path: out, type: 'jpeg', quality: 86});
  await b.close();
  fs.unlinkSync(tmp);
  console.log('wrote', out, fs.statSync(out).size, 'bytes');
})();
