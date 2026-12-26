// Baut die kleinen Vorschaubilder der Übersichten simulationen.html, werkzeuge.html und praesentationen.html:
// <ordner>/bilder/<name>.jpg (480 × 270). Die Seitennamen sind über die drei Ordner eindeutig.
// Aufruf vom Repo-Root:  node .claude/tools/build-sim-bilder.mjs [ordner | name …] [--nach ORDNER] [--zufall N]
// Ohne Angabe alle Seiten. Eine Seite ohne Eintrag in BILD wird mit den Vorgaben aufgenommen;
// jedes Bild danach ansehen. Aufgenommen wird die Bühne der Seite selbst, ohne Beschriftungen, die in 270 px
// Breite niemand lesen kann.
import { chromium } from 'playwright';
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';

// sel: Bühne · js: Vorbereitung im Browser (k(/Text/) klickt den Knopf, folie('Titel') öffnet eine Folie) · warte: ms danach · bis: Seitenzustand abwarten
// aus: Ausschnitt [links, oben, Breite] als Anteil der Bühne, die Höhe folgt aus 16:9; 'ganz' = ganze Bühne auf Weiss
// zufall: Startwert für Math.random, wählt bei den Trainern die gezeigte Aufgabe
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
  // Werkzeuge
  'was-passiert-wenn': { js: 'k(/Graph erkennen/)', sel: ':has(> .tr-kachel)' },
  'formeln-umstellen': { sel: '#fu-aufgabe', aus: [-0.02, -0.03, 0.6] },
  'einheitentrainer': { sel: '#et-liste', aus: [0, 0, 0.52] },
  'bewegungsdiagramme': { js: 'k(/^2: Beschl/)', sel: '#bd-opt-0', zufall: 8 },
  'fall-und-wurf': { sel: '#fw-skizze' },
  'freischneiden': { js: 'k(/^2: Unterlage/);k(/^Lösung zeigen/)', sel: '#fs-cv', zufall: 15, aus: 'ganz' },
  'schaltungen-zusammenfassen': { sel: '#sz-cv', zufall: 3, aus: [0.27, 0, 0.45] },
  'ausdehnung-und-gase': { js: 'k(/Diagramm übersetzen/)' },
  'teilchenbilder': { zufall: 3 },
  'geschwindigkeitsvektoren': { zufall: 5 },
  // Präsentationen: Folie über ihren Titel in der Seitenleiste
  'kinematik': { js: 'folie("Boot im Fluss")', aus: [0.18, 0.2, 0.68] },
  'kreisbewegung': { js: 'folie("Karussell")', aus: [0.03, 0, 0.94] },
  'dynamik': { js: 'folie("Schiefe Ebene")', aus: [0.12, 0.04, 0.82] },
  'energie': { js: 'folie(/^Achterbahn/)', aus: [0.12, 0, 0.75] },
  'statik': { js: 'folie(/^Drehmoment am/)', aus: [0.08, 0.27, 0.5] },
  'fluidstatik': { js: 'folie("Prinzip von Archimedes")', aus: [0.08, 0, 0.92] },
  'thermodynamik': { js: 'folie("Gasgesetz im Kolben")', aus: [0.12, 0, 0.82] },
  'wellen': { js: 'folie(/^Stehende Welle/)' },
  'elektrizitaet': { js: 'folie("Wasserkreis als Modell")', aus: [0.1, 0, 0.82] },
  'sonnenfinsternis-12-08-2026': { sel: '#cvSky', js: '', warte: 800, aus: [0.4, 0, 0.6] },
};
const DREI_D = { aus: [0.06, 0, 0.88] };
const JE_ORDNER = { simulationen: {}, werkzeuge: { sel: '#tr-bild', warte: 700, aus: 'ganz' },
  praesentationen: { sel: '.folie .bild svg[id]:visible', warte: 1500, aus: [0, 0, 1] } };
const VORGABE = { sel: '#mainSvg,#mainCv,#feldCv,#szene,#buehne', js: '', warte: 2500, aus: [0.05, 0.12, 0.9] };
const B = 480, H = 270, WURZEL = process.cwd();

const ORDNER = ['simulationen', 'werkzeuge', 'praesentationen'];
const seiten = o => fs.readdirSync(o).filter(f => f.endsWith('.html')).map(f => `${o}/${f.slice(0, -5)}`);
const arg = process.argv.slice(2), i = arg.indexOf('--nach'), nach = i < 0 ? '' : arg.splice(i, 2)[1];
const iz = arg.indexOf('--zufall'), startwert = iz < 0 ? 0 : +arg.splice(iz, 2)[1]; // andere Aufgabe ausprobieren
const alle = ORDNER.flatMap(seiten);
const offen = arg.length ? arg.flatMap(a => ORDNER.includes(a) ? seiten(a) : alle.filter(s => s.endsWith('/' + a))) : alle;
const TYP = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2' };
const server = http.createServer((q, a) => {
  const f = path.join(WURZEL, decodeURIComponent(new URL(q.url, 'http://x').pathname));
  if (!f.startsWith(WURZEL) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { a.writeHead(404); return a.end(); }
  a.writeHead(200, { 'Content-Type': TYP[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(a);
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const basis = `http://127.0.0.1:${server.address().port}/`;
const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
let fehler = 0;

async function aufnahme(seite) {
  const [ordner, name] = seite.split('/'), ziel = nach || path.join(WURZEL, ordner, 'bilder'); fs.mkdirSync(ziel, { recursive: true });
  const dreiD = name.endsWith('-3d'), o = { ...VORGABE, ...JE_ORDNER[ordner], ...(dreiD ? DREI_D : {}), ...BILD[name] };
  const p = await browser.newPage({ viewport: { width: 1280, height: dreiD ? 720 : 900 }, deviceScaleFactor: dreiD ? 1 : 2 });
  try {
    // Fester Zufall: dieselbe Aufgabe bei jedem Lauf
    await p.addInitScript(z => { let a = z; Math.random = () => { a = (a * 16807) % 2147483647; return a / 2147483647; }; }, startwert || o.zufall || 7);
    // Ohne preserveDrawingBuffer ist die WebGL-Bühne beim Aufnehmen schon wieder leer
    if (dreiD) await p.addInitScript(() => {
      window.requestAnimationFrame = f => setTimeout(() => f(performance.now()), 300); // Software-Renderer: 3 Bilder je Sekunde genügen
      const g = HTMLCanvasElement.prototype.getContext;
      HTMLCanvasElement.prototype.getContext = function (a, o) { return g.call(this, a, /webgl/.test(a) ? { ...o, preserveDrawingBuffer: true } : o); }; });
    // ?t hält die Schleife der 3D-Rahmenseiten an (window.__t), sonst bremst der Software-Renderer alles aus
    await p.goto(basis + seite + '.html' + (dreiD ? '?t' : ''), { timeout: 40000 }); await p.waitForTimeout(400);
    await p.addStyleTag({ content: '*{caret-color:transparent!important}' });
    await p.evaluate(({ js, dreiD }) => {
      const k = r => [...document.querySelectorAll('button')].find(b => r.test(b.textContent.trim()))?.click();
      const folie = titel => [...document.querySelectorAll('#index button')]
        .find(b => { const x = b.lastElementChild.textContent.trim(); return titel.test ? titel.test(x) : x === titel; }).click();
      new Function('k', 'folie', js)(k, folie);
      if (dreiD) { document.head.insertAdjacentHTML('beforeend', '<style>*{visibility:hidden!important}#buehne,#buehne>canvas{visibility:visible!important}</style>');
        for (let i = 0; i < 25 && window.__t; i++) window.__t.bild(0.05); }
    }, { js: o.js, dreiD });
    await p.waitForTimeout(dreiD && await p.evaluate(() => !!window.__t) ? 100 : o.warte);
    const el = p.locator(o.sel).first(); await el.scrollIntoViewIfNeeded({ timeout: 6000 });
    const ganz = o.aus === 'ganz', r = await el.boundingBox(), [x, y, w] = ganz ? [0, 0, 1] : o.aus, breite = r.width * w;
    if (ganz) await el.evaluate(e => { e.style.border = '0'; e.style.background = '#fff'; });
    const roh = await p.screenshot({ clip: { x: r.x + x * r.width, y: r.y + y * r.height, width: breite, height: ganz ? r.height : breite * H / B }, timeout: 40000 });
    const klein = await p.evaluate(async ({ d, B, H }) => {
      const q = await (await fetch('data:image/png;base64,' + d)).blob(), v = await createImageBitmap(q), s = Math.min(B / v.width, H / v.height);
      const w = Math.round(v.width * s), h = Math.round(v.height * s), b = await createImageBitmap(q, { resizeWidth: w, resizeHeight: h, resizeQuality: 'high' });
      const c = document.createElement('canvas'); c.width = B; c.height = H; const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, B, H); g.drawImage(b, Math.round((B - w) / 2), Math.round((H - h) / 2));
      return c.toDataURL('image/jpeg', 0.82).split(',')[1];
    }, { d: roh.toString('base64'), B, H });
    fs.writeFileSync(path.join(ziel, name + '.jpg'), Buffer.from(klein, 'base64'));
    console.log(`${name}: ${Math.round(klein.length * 0.75 / 1024)} kB`);
  } catch (e) { fehler++; console.log(`[FEHLER] ${name}: ${e.message.split('\n')[0]}`); }
  await p.close();
}
const reihe = async () => { while (offen.length) await aufnahme(offen.shift()); };
await Promise.all([reihe(), reihe(), reihe()]);
await browser.close(); server.close(); process.exitCode = fehler ? 1 : 0;
