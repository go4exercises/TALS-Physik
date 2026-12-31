// Spielt einen Lernpfad im Browser durch (1280 und 360 px) und rendert das Aufgabenblatt. Gegenstück zu Mathe, hier mit Folien.
//
//   python3 -m http.server 8898 &
//   node .claude/tools/pruef-lernpfad.mjs http://localhost:8898/lernpfade/dynamik.html /pfad/fuer/bilder
//
// Prüft: Filter und beide Ordnungen (die Zahlen im Titel stimmen), jede Antwort zum Antippen, alle Knöpfe «Resultat» und
// «Ganzer Lösungsweg», Formelsatz, Überlauf, die Leiste in einer Zeile. Legt je Aufgabe ein Bild und je Niveau ein Aufgabenblatt
// als PDF ab: ANSEHEN, der Prüfer beurteilt keine Gestaltung und keine Zeichnung.
import { chromium } from 'playwright';
const [url, ziel, nur = ''] = process.argv.slice(2), beginn = Date.now();
if (!url || !ziel) { console.log('Aufruf: pruef-lernpfad.mjs <url> <vorhandener Ordner für Bilder und PDF, nicht im Repo> [1280|360|blatt]'); process.exit(2); }
const b = await chromium.launch();
let fehler = 0;
const melde = (wo, was, ok, mehr = '') => { if (!ok) fehler++; console.log(ok ? 'ok    ' : 'FEHLER', wo, was, mehr); };

async function seite(w) {
  const p = await b.newPage({ viewport: { width: w, height: 900 } });
  p.err = [];
  p.on('pageerror', e => p.err.push(String(e)));
  p.on('response', r => { if (r.status() >= 400) p.err.push(r.status() + ' ' + r.url()); });
  await p.goto(url);
  await p.evaluate(() => MathJax.startup.promise);
  await p.addStyleTag({ content: '*, html { scroll-behavior: auto !important; transition: none !important; animation: none !important; } #nav-root, .site-hdr { position: static !important; }' });   // sonst wartet jeder Klick auf das sanfte Scrollen
  await p.waitForTimeout(400);
  return p;
}

async function durchspielen(w) {
  const p = await seite(w);
  await p.screenshot({ path: `${ziel}/oben-${w}.png` });
  const reihe = () => p.evaluate(() => [...document.querySelectorAll('.lpf-aufg')].filter(a => a.offsetParent).map(a => a.id).join(' '));

  // Leiste: alles auf einer Höhe und im Bild
  melde(w, 'Leiste in einer Zeile', await p.evaluate(() => {
    const r = [...document.querySelector('.lpf-leiste').children].map(e => e.getBoundingClientRect());
    return r.every(x => Math.abs(x.top - r[0].top) < 2 && x.height < 60 && x.right <= innerWidth);
  }));

  // Filter und Ordnung: Jede Gruppe enthält so viele Aufgaben und Teile, wie ihr Titel sagt
  const anfang = await reihe();
  for (const sicht of ['komp', 'teil']) {
    await p.selectOption('#lpf-ordnung', sicht);
    const verirrt = await p.evaluate(s => [...document.querySelectorAll(`.lpf-abschnitt[data-sicht=${s}] .lpf-gruppe`)].filter(g => {
      const a = [...g.querySelectorAll('.lpf-aufg')], m = (g.querySelector('h3 small') || g.closest('.lpf-abschnitt').querySelector(':scope > .lpf-angabe')).textContent.match(/\d+/g);   // Anwendung und Zusatz: Angabe unter dem Titel
      return !a.length || a.length !== +m[0] || a.reduce((n, x) => n + x.querySelectorAll('.lpf-teil').length, 0) !== +m[1]
        || a.some(x => x.dataset[s] !== g.dataset.fach || !('-' + g.dataset.fach).endsWith('-' + g.dataset.niveau));
    }).map(g => g.dataset.fach), sicht);
    melde(w, 'Ordnung ' + sicht, !verirrt.length, verirrt.join(' '));
  }
  const wahl = await p.$$eval('#lpf-niveau option', o => o.map(x => [x.value, +x.textContent.match(/\((\d+)\)/)[1]]));
  for (const [niveau, soll] of wahl) {
    await p.selectOption('#lpf-niveau', niveau);
    const n = (await reihe()).split(' ').filter(Boolean).length;
    if (n !== soll) melde(w, 'Filter ' + niveau, false, `${n} statt ${soll}`);
  }
  await p.selectOption('#lpf-niveau', 'alle');
  melde(w, 'Filter und zurück zur Anfangsordnung', await reihe() === anfang);

  // Antippen: abwechselnd zuerst falsch und gleich richtig. Bei zwei Möglichkeiten gibt es nur einen Versuch.
  const an = await p.evaluate(() => [...document.querySelectorAll('.lpf-antwort')].map((f, i) => {
    const w = [...f.querySelectorAll('.lpf-wahl')], gut = w.find(x => x.dataset.wert === f.dataset.richtig), stand = f.querySelector('.lpf-stand');
    if (!gut) return false;
    let ok = true;
    if (i % 2) {
      const falsch = w.find(x => x !== gut);
      falsch.click();
      ok = falsch.classList.contains('lpf-nein') && !stand.textContent.startsWith('Stimmt.');
      if (w.length === 2) return ok;
    }
    gut.click();
    return ok && gut.classList.contains('lpf-ja') && stand.textContent === 'Stimmt.';
  }));
  melde(w, 'Antippen', an.every(Boolean), an.length);
  melde(w, 'Laufzeit und Netz', !p.err.length, p.err.join(' | '));
}

// Knöpfe, Formelsatz, Breite und Bilder: vier Seiten nebeneinander, jede mit jeder vierten Aufgabe, sonst dauert es Minuten
const SEITEN = 4;
async function loesungen(w, nr) {
  const p = await seite(w), wo = `${w} (${nr + 1}/${SEITEN})`;
  const aufg = (await p.$$('.lpf-aufg')).filter((_, i) => i % SEITEN === nr);
  const knoepfe = (await Promise.all(aufg.map(a => a.$$('.lpf-knopf')))).flat();
  let falsch = 0;
  for (const k of knoepfe) {
    await k.click();
    const offen = await k.evaluate(e => {
      const f = [...e.closest('.lpf-aufg').querySelectorAll(e.dataset.zeigt)];
      return e.getAttribute('aria-expanded') === 'true' && f.length > 0 && f.every(x => !x.hidden);
    });
    if (!offen) falsch++;
  }
  melde(wo, 'Resultat und Lösungsweg', falsch === 0 && knoepfe.length === 2 * aufg.length, `${aufg.length} Aufgaben, ${knoepfe.length} Knöpfe`);
  await p.waitForFunction(() => ![...document.querySelectorAll('.lpf-formeln')].some(e => !e.closest('[hidden]') && /\\\(|\\\[/.test(e.textContent)), null, { timeout: 20000 }).catch(() => {});
  const r = await p.evaluate(() => {
    const roh = [], tw = document.createTreeWalker(document.querySelector('main'), 4);
    while (tw.nextNode()) {
      if (tw.currentNode.parentElement.closest('[hidden]')) continue;   // gehört einer anderen Seite
      const s = tw.currentNode.data;
      if (s.includes('\\(') || s.includes('\\[')) roh.push(s.slice(0, 60));
    }
    const eng = [...document.querySelectorAll('.lpf-text,.lpf-formeln,.lpf-res,.lpf-zeile,.lpf-schritt > div,.lpf-aufg p')]
      .filter(e => e.clientWidth && e.scrollWidth > e.clientWidth + 2)
      .map(e => (e.closest('.lpf-aufg')?.id || '') + ' ' + e.scrollWidth + ' statt ' + e.clientWidth);
    return { roh, eng, merr: document.querySelectorAll('mjx-merror,[data-mml-node=merror]').length, breit: document.documentElement.scrollWidth };
  });
  melde(wo, 'Formelsatz', !r.roh.length && !r.merr, r.roh.join(' | '));
  melde(wo, 'Breite', !r.eng.length && r.breit <= w, r.eng.join(' | '));
  melde(wo, 'Laufzeit und Netz', !p.err.length, p.err.join(' | '));
  await p.setViewportSize({ width: w, height: 3000 });   // sonst sind lange Aufgaben im Bild unten abgeschnitten (aus Mathe, 31.12.2026)
  for (const a of aufg) await a.screenshot({ path: `${ziel}/${await a.getAttribute('id')}-${w}.png` });
}

async function blatt(niveau, ordnung) {
  const p = await seite(1280);
  await p.evaluate(() => { window.print = () => {}; });
  // Angetipptes und Lösungen dürfen nicht mitdrucken
  for (const s of ['.lpf-knopf[data-zeigt=".lpf-weg"]', '.lpf-antwort .lpf-wahl']) if (await p.$(s)) await p.click(s);
  await p.selectOption('#lpf-niveau', niveau);
  await p.selectOption('#lpf-ordnung', ordnung);
  await p.click('.lpf-druck');
  const kopf = await p.evaluate(() => document.querySelector('.lpf-ansicht').textContent);
  await p.emulateMedia({ media: 'print' });                    // vor dem PDF messen: Es löst afterprint aus und beendet die Druckansicht
  const loesung = await p.evaluate(() => [...document.querySelectorAll('.lpf-weg, .lpf-res, .lpf-stand')].filter(e => e.offsetParent).length);
  const breit = await p.evaluate(() => {                       // Satzbreite A4 mit 15 mm Rand: Ragt eine Figur hinaus, schneidet der Druck sie ab
    const c = document.querySelector('.content'); c.style.width = '680px';
    const rand = c.getBoundingClientRect().right + 1;
    const r = [...document.querySelectorAll('.lpf-aufg .lpf-figuren svg')].filter(e => e.getClientRects().length && e.getBoundingClientRect().right > rand).map(e => e.closest('.lpf-aufg').id);
    c.style.width = ''; return r;
  });
  await p.emulateMedia({ media: null });
  await p.pdf({ path: `${ziel}/blatt-${niveau}.pdf`, preferCSSPageSize: true });
  const zurueck = await p.evaluate(() => { dispatchEvent(new Event('afterprint')); return !document.body.classList.contains('lpf-blatt'); });
  melde('Blatt', kopf, zurueck && !loesung, `${ziel}/blatt-${niveau}.pdf`);
  melde('Blatt', 'Figuren in der Satzbreite', !breit.length, breit.join(', '));
}

async function niveaus() {
  const p = await seite(1280);
  return p.$$eval('#lpf-niveau option', o => o.map(x => x.value).filter(x => x !== 'alle'));
}

const geteilt = w => Array.from({ length: SEITEN }, (_, i) => loesungen(w, i));
const teile = {
  1280: () => [durchspielen(1280), ...geteilt(1280)],
  360: () => [durchspielen(360), ...geteilt(360)],
  blatt: async () => [blatt('alle', 'komp'), ...(await niveaus()).map(n => blatt(n, 'teil'))],
};
for (const x of await Promise.all((nur ? [nur] : Object.keys(teile)).map(k => teile[k]()))) await Promise.all(x);
console.log(Math.round((Date.now() - beginn) / 1000) + ' s');
await b.close();
console.log(fehler ? `${fehler} FEHLER` : 'Lernpfad durchgespielt, keine Fehler. Bilder und PDF ansehen.');
process.exit(fehler ? 1 : 0);
