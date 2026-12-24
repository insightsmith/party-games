// Makes the QR codes: one per game, one for the menu, and the sheet in qr/index.html.
// The codes are plain inline SVG, so the pages need no outside service.
// Run from the repo root: npm i --no-save qrcode && node tools/qr/build.mjs && python3 tools/mystery/build.py
import QR from 'qrcode';
import fs from 'fs';
import path from 'path';
import {fileURLToPath} from 'url';
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const BASE = 'https://insightsmith.github.io/party-games/';
const PAGES = [
  {id: '', name: 'All the games', who: 'The menu, with every game on it', tip: 'Opens this menu, with all six games on it.', c: '#d0102b'},
  {id: 'trivia', name: 'Aussie Christmas trivia race', who: 'One phone per team', tip: 'Each team scans this, taps <b>Open the answer pad</b> and types the game number.', c: '#d0102b'},
  {id: 'forehead', name: 'Forehead frenzy', who: 'One phone, passed around', tip: 'Opens this game on another phone. You only need one phone to play.', c: '#0b7fa8'},
  {id: 'emoji', name: 'Christmas emoji puzzles', who: 'One screen for everyone', tip: 'Opens this game on another phone. You only need one screen to play.', c: '#1f9d55'},
  {id: 'missing-pavlova', name: 'The Case of the Missing Pavlova', who: "Each player's own phone", tip: 'Each player scans this, taps <b>Open my character card</b> and types the game code.', c: '#d42a46'},
  {id: 'christmas-bbq-murder', name: 'Murder at the Christmas BBQ', who: "Each player's own phone", tip: 'Each player scans this, taps <b>Open my character card</b> and types the game code.', c: '#7a1f35'},
  {id: 'bingo', name: 'Christmas Eve bingo', who: "Everyone's own phone", tip: 'Everyone scans this and gets their own card.', c: '#e8730c'},
];
const url = p => BASE + (p.id ? p.id + '/' : '');
function svg(p) {
  const m = QR.create(url(p), {errorCorrectionLevel: 'M'}).modules, n = m.size, q = 4;
  let d = '';
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (m.get(y, x)) {
    let w = 1; while (x + w < n && m.get(y, x + w)) w++;
    d += `M${x + q} ${y + q}h${w}v1h-${w}z`; x += w - 1;
  }
  const t = n + q * 2;
  return `<svg viewBox="0 0 ${t} ${t}" role="img" aria-label="QR code for ${url(p)}" shape-rendering="crispEdges"><path fill="#fff" d="M0 0h${t}v${t}H0z"/><path fill="#000" d="${d}"/></svg>`;
}
const CSS = `<style>
.qrc{background:var(--card);color:var(--ink);border:2px solid var(--line);border-radius:20px;margin:14px 0}
.qrc summary{cursor:pointer;font-weight:800;padding:12px 18px;min-height:48px;touch-action:manipulation}
.qrc .qrb{display:flex;flex-wrap:wrap;gap:16px;align-items:center;padding:0 18px 18px}
.qrc svg{display:block;flex:none;width:min(72vw,max(240px,34vh));height:auto;border-radius:12px}
.qrc p{flex:1 1 200px;margin:0;font-size:18px}
.qrc .u{display:block;margin-top:8px;font-size:15px;opacity:.8;overflow-wrap:anywhere}
</style>`;
const OPEN = `<script>document.querySelectorAll('details.qrc').forEach(d=>{d.open=innerWidth>=900})</script>`;
const block = p => `<details class="qrc"><summary>QR code for guests' phones</summary><div class="qrb">${svg(p)}<p>${p.tip}<span class="u">${url(p).replace('https://', '').replace(/\/$/, '')}</span></p></div></details>`;
for (const p of PAGES) {
  if (p.id === 'missing-pavlova' || p.id === 'christmas-bbq-murder') {
    fs.writeFileSync(path.join(ROOT, 'tools/qr/codes', p.id + '.html'), CSS + block(p) + '\n');
    continue; // tools/mystery/build.py puts these in
  }
  const f = path.join(ROOT, p.id, 'index.html');
  let s = fs.readFileSync(f, 'utf8'), k = 0;
  s = s.replace(/<!--qr-start-->[\s\S]*?<!--qr-end-->/g, () => `<!--qr-start-->${k++ ? '' : CSS}${block(p)}<!--qr-end-->`);
  s = s.replace(/<!--qr-open-->.*/g, () => '<!--qr-open-->' + OPEN);
  if (!k) throw new Error('no QR marker in ' + f);
  fs.writeFileSync(f, s);
  console.log(p.id || 'menu', k);
}
const tile = p => `<div class="t" style="--c:${p.c}"><h2>${p.name}</h2>${svg(p)}<p>${p.who}</p></div>`;
fs.mkdirSync(path.join(ROOT, 'qr'), {recursive: true});
fs.writeFileSync(path.join(ROOT, 'qr/index.html'), `<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>QR codes for the party games</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Lilita+One&family=Nunito:wght@600;800&display=swap" rel="stylesheet">
<!-- Made by tools/qr/build.mjs. Prints on one A4 page, or fills a TV screen. -->
<style>
*{box-sizing:border-box;min-width:0}
body{margin:0;background:#fff6e4;color:#2a0f10;font:700 17px/1.35 Nunito,system-ui,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1,h2{font-family:"Lilita One",Impact,system-ui,sans-serif;font-weight:400;line-height:1.05;margin:0}
header{background:#d0102b;color:#fff;padding:14px 20px;display:flex;flex-wrap:wrap;gap:4px 24px;align-items:baseline;justify-content:center;text-align:center}
h1{font-size:34px}header p{margin:0}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:12px;padding:14px;max-width:1500px;margin:0 auto}
.t{background:#fff;border:2px solid #efdcc0;border-top:9px solid var(--c);border-radius:16px;padding:10px;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:space-between}
.t h2{font-size:21px}.t p{margin:0}.t svg{display:block;width:100%;max-width:280px;height:auto}
@media screen and (min-width:1000px) and (min-height:560px){body{height:100vh;display:flex;flex-direction:column}.g{flex:1;grid-template-columns:repeat(8,minmax(0,1fr));width:100%;max-width:none;min-height:0}
.t{grid-column:span 2}.t:nth-child(5){grid-column:2/span 2}.t h2{font-size:clamp(18px,2.6vh,30px)}.t svg{width:auto;height:30vh;max-width:none}}
@media print{@page{size:A4 portrait;margin:9mm}body{background:#fff}header{border-radius:5mm;padding:4mm;display:block}h1{font-size:25pt}header p{font-size:12pt}
.g{grid-template-columns:repeat(3,minmax(0,1fr));gap:4mm;padding:4mm 0 0}.t{border-radius:4mm;padding:3mm;break-inside:avoid}.t h2{font-size:14pt;min-height:2.1em;display:grid;place-items:center}.t p{font-size:11pt}.t svg{width:51mm;max-width:none}
.t:first-child{grid-column:1/-1}.t:first-child h2{font-size:20pt;min-height:0}.t:first-child svg{width:62mm}.t:first-child p{font-size:12pt}}
</style>
</head>
<body>
<header><h1>Christmas Eve party games</h1><p>Point your phone's camera at a code, then tap the link.</p></header>
<main class="g">${PAGES.map(tile).join('\n')}</main>
</body>
</html>
`);
console.log('qr/index.html');
