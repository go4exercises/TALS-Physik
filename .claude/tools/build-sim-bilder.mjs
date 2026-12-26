// Baut die kleinen Vorschaubilder der Übersicht simulationen.html: simulationen/bilder/<name>.jpg (480 × 270).
// Aufruf vom Repo-Root:  node .claude/tools/build-sim-bilder.mjs [name …] [--nach ORDNER]
// Ohne Namen alle Seiten in simulationen/. Eine Seite ohne Eintrag in BILD wird mit den Vorgaben aufgenommen;
// jedes Bild danach ansehen. Aufgenommen wird die Bühne der Seite selbst, ohne Beschriftungen, die in 270 px
// Breite niemand lesen kann.
import { chromium } from 'playwright';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';

// sel: Bühne · js: Vorbereitung im Browser (k(/Text/) klickt den Knopf) · warte: ms danach · bis: Seitenzustand abwarten
// aus: Ausschnitt [links, oben, Breite] als Anteil der Bühne, die Höhe folgt aus 16:9
const BILD = {
  'anhalteweg': { js: 'k(/Beschriftung/);k(/^▶/)', warte: 1500, aus: [0, 0.23, 1] },
  'bungee-sprung': { js: 'k(/Beschriftung/);k(/^▶/)', warte: 1500, aus: [0.14, 0, 0.86] },
  'schiefe-ebene': { js: 'k(/Beschriftung/);k(/^▶/)', warte: 1200, aus: [0.04, 0.5, 0.6] },
  'turmdrehkran': { js: 'k(/Beschriftung/)', warte: 300, aus: [0, 0.25, 1] },
  'tauchfahrt': { js: 'k(/Beschriftung/)', warte: 300, aus: [0.07, 0.28, 0.8] },
  'temperaturausgleich': { js: 'k(/Beschriftung/);k(/^Herkunft/)', warte: 300, aus: [0.13, 0.2, 0.74] },
  'eis-im-getraenk': { js: 'k(/Beschriftung/);k(/^▶/)', warte: 2500, aus: [0, 0.17, 1] },
  'wetterballon': { js: 'k(/Beschriftung/)', warte: 300, aus: [0.44, 0.55, 0.56] },
  'wellenwanne': { js: 'k(/Zwei Quellen/);k(/Beschriftung/);k(/starten|^▶/)', warte: 5000, aus: [0, 0.05, 0.85] },
  'virtuelles-elektrolabor': { sel: '.dmm', js: `[...document.querySelectorAll('body *:not(script)')].filter(e => /Einzel & Serie/.test(e.textContent)).pop().click();
    ['[data-dial=O4k]', '[data-node=A]', '[data-node=B]'].forEach((s, i) => setTimeout(() => document.querySelector(s).dispatchEvent(new MouseEvent('click', { bubbles: true })), 200 * (i + 1)))`, warte: 1300, aus: [0, -0.03, 1] },
  'gefahren-und-schutz-3d': { aus: [0, 0, 0.86] },
  'wellen-3d': { aus: [0.03, 0, 0.88] },
  'stromnetz-3d': { aus: [0.08, 0.02, 0.83] },
  'waerme-3d': { aus: [0.06, 0.03, 0.88] },
  'sonnenfinsternis-12-08-2026': { sel: '#cvSky', js: '', warte: 800, aus: [0.4, 0, 0.6] },
};
const DREI_D = { aus: [0.06, 0, 0.88] };
const VORGABE = { sel: '#mainSvg,#mainCv,#feldCv,#szene,#buehne', js: '', warte: 2500, aus: [0.05, 0.12, 0.9] };
const B = 480, H = 270, WURZEL = process.cwd();

const arg = process.argv.slice(2), i = arg.indexOf('--nach');
const nach = i < 0 ? path.join(WURZEL, 'simulationen/bilder') : arg.splice(i, 2)[1];
fs.mkdirSync(nach, { recursive: true });
const offen = arg.length ? arg : fs.readdirSync('simulationen').filter(f => f.endsWith('.html')).map(f => f.slice(0, -5));
const TYP = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2' };
const server = http.createServer((q, a) => {
  const f = path.join(WURZEL, decodeURIComponent(new URL(q.url, 'http://x').pathname));
  if (!f.startsWith(WURZEL) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { a.writeHead(404); return a.end(); }
  a.writeHead(200, { 'Content-Type': TYP[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(a);
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const basis = `http://127.0.0.1:${server.address().port}/simulationen/`;
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
let fehler = 0;

async function aufnahme(name) {
  const dreiD = name.endsWith('-3d'), o = { ...VORGABE, ...(dreiD ? DREI_D : {}), ...BILD[name] };
  const p = await browser.newPage({ viewport: { width: 1280, height: dreiD ? 720 : 900 }, deviceScaleFactor: dreiD ? 1 : 2 });
  try {
    // Ohne preserveDrawingBuffer ist die WebGL-Bühne beim Aufnehmen schon wieder leer
    if (dreiD) await p.addInitScript(() => {
      window.requestAnimationFrame = f => setTimeout(() => f(performance.now()), 300); // Software-Renderer: 3 Bilder je Sekunde genügen
      const g = HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext = function (a, o) { return g.call(this, a, /webgl/.test(a) ? { ...o, preserveDrawingBuffer: true } : o); }; });
    // ?t hält die Schleife der 3D-Rahmenseiten an (window.__t), sonst bremst der Software-Renderer alles aus
    await p.goto(basis + name + '.html' + (dreiD ? '?t' : ''), { timeout: 40000 }); await p.waitForTimeout(400);
    await p.addStyleTag({ content: '*{caret-color:transparent!important}' });
    await p.evaluate(({ js, dreiD }) => {
      const k = r => [...document.querySelectorAll('button')].find(b => r.test(b.textContent.trim()))?.click();
      new Function('k', js)(k);
      if (dreiD) { document.head.insertAdjacentHTML('beforeend', '<style>*{visibility:hidden!important}#buehne,#buehne>canvas{visibility:visible!important}</style>');
        for (let i = 0; i < 25 && window.__t; i++) window.__t.bild(0.05); }
    }, { js: o.js, dreiD });
    await p.waitForTimeout(dreiD && await p.evaluate(() => !!window.__t) ? 100 : o.warte);
    const el = p.locator(o.sel).first(); await el.scrollIntoViewIfNeeded();
    const r = await el.boundingBox(), [x, y, w] = o.aus, breite = r.width * w;
    const roh = await p.screenshot({ clip: { x: r.x + x * r.width, y: r.y + y * r.height, width: breite, height: breite * H / B }, timeout: 40000 });
    const klein = await p.evaluate(async ({ d, B, H }) => {
      const b = await createImageBitmap(await (await fetch('data:image/png;base64,' + d)).blob(), { resizeWidth: B, resizeHeight: H, resizeQuality: 'high' });
      const c = document.createElement('canvas'); c.width = B; c.height = H; const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, B, H); g.drawImage(b, 0, 0);
      return c.toDataURL('image/jpeg', 0.82).split(',')[1];
    }, { d: roh.toString('base64'), B, H });
    fs.writeFileSync(path.join(nach, name + '.jpg'), Buffer.from(klein, 'base64'));
    console.log(`${name}: ${Math.round(klein.length * 0.75 / 1024)} kB`);
  } catch (e) { fehler++; console.log(`[FEHLER] ${name}: ${e.message.split('\n')[0]}`); }
  await p.close();
}
const reihe = async () => { while (offen.length) await aufnahme(offen.shift()); };
await Promise.all([reihe(), reihe(), reihe()]);
await browser.close(); server.close(); process.exitCode = fehler ? 1 : 0;
