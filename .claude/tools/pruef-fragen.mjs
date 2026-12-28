// Prüft die Fragen im Clip («fragen» im Drehbuch, HOWTO-clips «Fragen im Clip») im echten Abspieler.
//
//   node .claude/tools/pruef-fragen.mjs <clip> [<clip> …]        (Name ohne .html, z. B. g3-3-lp-kontrolle-formen)
//
// Fälle, je Clip:
//   A  normaler Start: Frage 1 erscheint
//   B  erstes Bild 1.5 s verspätet (langsames Laden): Frage 1 erscheint trotzdem, an ihrer Stelle
//   B2 erstes Bild 6 s verspätet (Hintergrund-Tab): Frage 1 erscheint
//   C  R nach beantworteter Frage 1: Frage 1 kommt wieder
//   C2 R bei offener Frage: die Frage geht zu und kommt neu
//   D  Klick auf die Zeitleiste hinter Frage 2: keine Frage (bewusst gespult)
//   E  Sprung kurz vor Frage 2: Frage 2 erscheint
//   F  richtig beantwortet, sofort R: Frage 1 bleibt offen (altes Auto-Weiter schliesst sie nicht)
//   H  ganzer Durchlauf nach R, Start verspätet: jede Frage genau einmal, an ihrer Stelle
//   K  Fragekasten bei 1600 px in JEDEM Zustand (gestellt; jede Antwort einer Wahlfrage; bei einer Klickfrage Tipp aufs
//      Ziel, auf jede Falle und daneben): Er liegt ganz in der Bühne — eine lange Rückmeldung lässt ihn sonst unten
//      hinauswachsen —, die Bühne ist nicht gerollt, kein Knopf läuft aus dem Kasten
//   K2 dasselbe am Handy (Fenster 374 × 270 px: so gross ist der Clip im Leitprogramm bei 390 px Fensterbreite). Dort
//      steht der Kasten in echter Grösse ausserhalb der skalierten Bühne (build-clips.py, «Schmale Bühne»): ganz im
//      Fenster, nichts läuft seitlich über, Schrift mindestens 14 px, Knöpfe und Felder mindestens 40 px hoch, die
//      Rückmeldung nach der Antwort sichtbar, «Bild zeigen» gibt die ganze Bühne frei
//   --kasten   nur K und K2 (rund 20 s je Clip statt einer Minute)
// Steht Frage 1 mitten im Clip (Strategiefrage nach einer Einführung, später als 2.5 s), springt
// jeder Fall zuerst per Zeitleiste kurz vor sie, und nach R ebenso; B und B2 (verspäteter Start)
// entfallen dann — sie prüfen den Clipanfang.
// Ton wird abgeschaltet (play() abgelehnt). Startet einen eigenen Server. Exit 1 bei Fehlern.
// Dauer: rund eineinhalb Minuten je Clip (H spielt den ganzen Clip ab, bei später Frage entsprechend länger).
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright';

const WURZEL = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', '..');
const NUR_KASTEN = process.argv.includes('--kasten');
const clips = process.argv.slice(2).filter(a => !a.startsWith('--')).map(c => c.replace(/^clips\//, '').replace(/\.(html|json)$/, ''));
if (!clips.length) { console.error('Aufruf: node .claude/tools/pruef-fragen.mjs [--kasten] <clip> [<clip> …]'); process.exit(2); }

const TYP = { html: 'text/html', js: 'text/javascript', css: 'text/css', svg: 'image/svg+xml', json: 'application/json', woff2: 'font/woff2', png: 'image/png', mp3: 'audio/mpeg' };
const server = http.createServer((req, res) => {
  const p = path.join(WURZEL, decodeURIComponent(req.url.split('?')[0]));
  if (!p.startsWith(WURZEL) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': TYP[path.extname(p).slice(1)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
}).listen(0);
const port = server.address().port;
const b = await chromium.launch();
const VERSPAETET = (ms) => `(() => { const o = window.requestAnimationFrame.bind(window); let n = 0;
  window.requestAnimationFrame = cb => (n++ === 0 ? setTimeout(() => o(cb), ${ms}) : o(cb)); })()`;
let fehlerGesamt = 0;

for (const clip of clips) {
  const URL = `http://localhost:${port}/clips/${clip}.html`;
  const ergebnisse = [];
  const pruefe = (fall, gut, info) => { ergebnisse.push([fall, gut, info]); if (!gut) fehlerGesamt++; };
  async function neu(init) {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } });
    const p = await ctx.newPage();
    await p.addInitScript(() => { HTMLMediaElement.prototype.play = function () { return Promise.reject(new Error('stumm')); }; });
    if (init) await p.addInitScript(init);
    await p.goto(URL);
    return p;
  }
  const zustand = p => p.evaluate(() => ({
    t: +document.getElementById('tt').textContent.split(' ')[0],
    offen: document.getElementById('frage').style.display === 'block',
    text: document.querySelector('#frage .fr-text')?.textContent?.slice(0, 40) || '' }));
  const warte = async (p, ms = 4000) => { try { await p.waitForFunction(() => document.getElementById('frage').style.display === 'block', null, { timeout: ms }); return true; } catch { return false; } };
  const zu = p => p.waitForFunction(() => document.getElementById('frage').style.display !== 'block', null, { timeout: 5000 }).catch(() => {});
  const antworte = p => p.evaluate(() => {
    // Welche Frage offen ist, sagt ihr Index (#frage[data-frage], seit 27.12.2026) — nicht der Anfang ihres Texts:
    // Zwei Fragen eines Clips mit gleichem Anfang wurden sonst verwechselt. Ein Clip, der vor dem 27.12.2026 gebaut
    // ist, trägt den Index nicht; dort entscheidet die Zeit (der Clip steht an der Stelle der offenen Frage).
    const box = document.getElementById('frage'), t = +document.getElementById('tt').textContent.split(' ')[0];
    const F = box.dataset.frage !== undefined ? FRAGEN[+box.dataset.frage]
      : FRAGEN.reduce((a, F) => (Math.abs(F.t - t) < Math.abs(a.t - t) ? F : a));
    if (F.typ === 'wahl') { document.querySelectorAll('#frage .fr-knoepfe button')[F.richtig].click(); return; }
    const L = document.querySelector('.fr-tippbar'), svg = L.querySelector('svg');
    const [x0, x1, y0, y1, bb, h, rd] = L.querySelector('[data-fenster]').dataset.fenster.split(',').map(Number);
    const r = svg.getBoundingClientRect();
    // Ziel als Strecke [[x1, y1], [x2, y2]] (seit 08.10.2026): ihre Mitte antippen
    const z = Array.isArray(F.ziel[0]) ? [(F.ziel[0][0] + F.ziel[1][0]) / 2, (F.ziel[0][1] + F.ziel[1][1]) / 2] : F.ziel;
    const sx = rd + (z[0] - x0) / (x1 - x0) * (bb - 2 * rd), sy = h - rd - (z[1] - y0) / (y1 - y0) * (h - 2 * rd);
    document.getElementById('stage').dispatchEvent(new MouseEvent('click', { clientX: r.left + sx / bb * r.width, clientY: r.top + sy / h * r.height, bubbles: true }));
  });
  const nah = (t, soll) => Math.abs(t - soll) < 0.3;
  const zeitleiste = async (p, t) => {
    const r = await p.evaluate(() => { const r = document.getElementById('bar').getBoundingClientRect(); return [r.left, r.width, r.top + r.height / 2]; });
    const dur = await p.evaluate(() => DUR);
    await p.mouse.click(r[0] + t / dur * r[1], r[2]);
  };

  let p = await neu();
  const ft = await p.evaluate(() => (typeof FRAGEN === 'undefined' ? null : FRAGEN.map(F => F.t)));
  if (!ft || !ft.length) { console.log(`[WARN]   ${clip}: keine Fragen im Clip`); await p.context().close(); continue; }
  const mitte = ft[0] > 2.5;
  await p.context().close();

  // ── K, K2: der Fragekasten in jedem Zustand ──────────────────────────────────────────────────────────────
  // Eine Seite je Breite; jeder Zustand beginnt mit R (alle Fragen neu) und einem Sprung kurz vor die Frage.
  // Gesprungen wird über ein click-Ereignis mit gebrochenem clientX: Am Handy ist die Zeitleiste rund 150 px
  // breit, ein ganzer Pixel wäre dort bis zu einer Sekunde.
  async function kasten(vw, vh) {
    const schmal = vw < 600, bef = [];
    let zustaende = 0, unten = 0;
    const ctx = await b.newContext({ viewport: { width: vw, height: vh }, hasTouch: schmal });
    const p = await ctx.newPage();
    await p.addInitScript(() => { HTMLMediaElement.prototype.play = function () { return Promise.reject(new Error('stumm')); }; });
    await p.goto(URL);
    await p.evaluate(() => window.MathJax?.startup?.promise ?? null);
    const mi = z => (Array.isArray(z[0]) ? [(z[0][0] + z[1][0]) / 2, (z[0][1] + z[1][1]) / 2] : z);
    const F = await p.evaluate(() => FRAGEN.map(F => ({ t: F.t, typ: F.typ, n: (F.optionen || []).length, richtig: F.richtig,
      ziel: F.ziel, fallen: (F.fallen || []).map(f => f.bei),
      texte: [F.richtig_text || 'Getroffen.', ...(F.fallen || []).map(f => f.text)].map(t => { const d = document.createElement('div'); d.innerHTML = t; return d.textContent; }) })));
    const stelle = async i => {
      await p.evaluate(() => { if (document.activeElement && document.activeElement !== document.body) document.activeElement.blur(); });
      await p.keyboard.press('r');
      if (F[i].t > 0.6) {
        await p.evaluate(t => { const bar = document.getElementById('bar'), r = bar.getBoundingClientRect();
          bar.dispatchEvent(new MouseEvent('click', { clientX: r.left + t / DUR * r.width, clientY: r.top + 2, bubbles: true })); }, F[i].t - 0.4);
        await p.waitForTimeout(120);
        // Stand nach R schon Frage 1 offen, hat der Sprung sie geschlossen, und der Clip steht noch
        await p.evaluate(() => { const pp = document.getElementById('pp');
          if (pp.textContent === 'Play' && document.getElementById('frage').style.display !== 'block') pp.click(); });
      }
      try { await p.waitForFunction(i => { const k = document.getElementById('frage');
        return k.style.display === 'block' && (k.dataset.frage === undefined || +k.dataset.frage === i); }, i, { timeout: 8000 }); }
      catch { return false; }
      await p.waitForTimeout(150);
      return true;
    };
    const messen = (nach) => p.evaluate(([schmal, nach]) => {
      const box = document.getElementById('frage'), B = document.getElementById('stage'), r = box.getBoundingClientRect(), m = [];
      const sicht = [...box.querySelectorAll('button, input')].filter(k => k.getBoundingClientRect().width > 0);
      const name = k => '«' + (k.textContent || 'Feld').trim().slice(0, 20) + '»';
      if (!schmal) {
        const ueber = box.offsetTop + box.offsetHeight - B.offsetHeight;
        if (ueber > 0) m.push('Kasten ragt unten ' + Math.round(ueber) + ' px aus der Bühne (Bühnenmass)');
        if (box.offsetTop < 0 || box.offsetLeft < 0 || box.offsetLeft + box.offsetWidth > B.offsetWidth) m.push('Kasten ragt seitlich oder oben aus der Bühne');
        if (B.scrollTop > 0) m.push('Bühne um ' + Math.round(B.scrollTop) + ' px gerollt');
        if (box.scrollWidth > box.clientWidth + 2 || box.scrollHeight > box.clientHeight + 2) m.push('Inhalt läuft aus dem Kasten');
        sicht.forEach(k => { const q = k.getBoundingClientRect(); if (q.right > r.right + 1 || q.bottom > r.bottom + 1 || k.scrollWidth > k.clientWidth + 2) m.push(name(k) + ' läuft über'); });
        return { m, unten: box.offsetTop + box.offsetHeight };
      }
      if (!box.classList.contains('fr-schmal') || box.parentNode !== document.body) m.push('Kasten steht in der skalierten Bühne statt in echter Grösse');
      if (r.top < -1 || r.left < -1 || r.right > innerWidth + 1 || r.bottom > innerHeight + 1) m.push('Kasten ragt aus dem Fenster');
      if (box.scrollWidth > box.clientWidth + 1) m.push('Inhalt läuft seitlich aus dem Kasten');
      if (box.scrollHeight > box.clientHeight + 1 && getComputedStyle(box).overflowY !== 'auto') m.push('Kasten zu hoch und nicht rollbar');
      const gr = e => parseFloat(getComputedStyle(e).fontSize) * (e.getBoundingClientRect().width / (e.offsetWidth || 1));
      ['.fr-text', '.fr-rueck', '.fr-knoepfe > span', '.fr-eingabe'].forEach(sel => { const e = box.querySelector(sel);
        if (e && e.textContent && e.getBoundingClientRect().width && gr(e) < 13.95) m.push(sel + ' nur ' + gr(e).toFixed(1) + ' px gross'); });
      sicht.forEach(k => { const q = k.getBoundingClientRect();
        if (gr(k) < 13.95) m.push(name(k) + ' nur ' + gr(k).toFixed(1) + ' px gross');
        if (q.height < 39.5) m.push(name(k) + ' nur ' + Math.round(q.height) + ' px hoch');
        if (q.left < r.left - 1 || q.right > r.right + 1) m.push(name(k) + ' läuft seitlich über'); });
      const rk = box.querySelector('.fr-rueck');
      if (nach && rk && rk.textContent) { const q = rk.getBoundingClientRect();
        if (q.top < r.top - 1 || q.top > r.bottom - 16) m.push('Rückmeldung nach der Antwort nicht im Bild'); }
      const w = box.querySelector('.fr-weiter');      // «Weiter» im Bild — oder die Rückmeldung steht ganz oben (dann ist sie länger als der Clip hoch)
      if (nach && w && rk) { const q = w.getBoundingClientRect();
        if (q.bottom > r.bottom + 1 && rk.getBoundingClientRect().top > r.top + 24) m.push('«Weiter» nach der Antwort erst nach Rollen sichtbar'); }
      return { m, unten: Math.round(r.height) };
    }, [schmal, nach]);
    // «Bild zeigen» (nur am Handy): gibt die ganze Bühne frei
    const bildKnopf = () => p.locator('#frage .fr-bild').isVisible().catch(() => false);
    const bildFrei = async () => {
      if (!(await bildKnopf())) return 'kein Knopf «Bild zeigen»';
      await p.click('#frage .fr-bild');
      return p.evaluate(() => { const r = document.getElementById('frage').getBoundingClientRect(), s = document.getElementById('stage').getBoundingClientRect();
        return r.top >= s.bottom - 1 ? null : '«Bild zeigen» lässt ' + Math.round(s.bottom - r.top) + ' px der Bühne verdeckt'; });
    };
    const ort = pt => p.evaluate(pt => {
      const L = document.querySelector('.fr-tippbar'); if (!L) return null;
      const svg = L.querySelector('svg'), [x0, x1, y0, y1, bb, h, rd] = L.querySelector('[data-fenster]').dataset.fenster.split(',').map(Number), r = svg.getBoundingClientRect();
      return [r.left + (rd + (pt[0] - x0) / (x1 - x0) * (bb - 2 * rd)) / bb * r.width, r.top + (h - rd - (pt[1] - y0) / (y1 - y0) * (h - 2 * rd)) / h * r.height];
    }, pt);
    for (let i = 0; i < F.length; i++) {
      let faelle;
      if (F[i].typ === 'wahl') faelle = Array.from({ length: F[i].n }, (_, j) => ['Antwort ' + (j + 1) + (j === F[i].richtig ? ' (richtig)' : ''), j]);
      else {
        // «daneben»: die Fensterecke, die vom Ziel am weitesten weg ist
        const fe = await (async () => { if (!(await stelle(i))) return null;
          return p.evaluate(() => { const L = document.querySelector('.fr-tippbar'); return L ? L.querySelector('[data-fenster]').dataset.fenster.split(',').map(Number) : null; }); })();
        if (!fe) { bef.push('Frage ' + (i + 1) + ': erscheint nicht oder hat kein Bild zum Tippen'); continue; }
        const z = mi(F[i].ziel), [x0, x1, y0, y1] = fe, dx = (x1 - x0) * 0.06, dy = (y1 - y0) * 0.06;
        const ecke = [[x0 + dx, y0 + dy], [x0 + dx, y1 - dy], [x1 - dx, y0 + dy], [x1 - dx, y1 - dy]]
          .sort((a, c) => Math.hypot((c[0] - z[0]) / (x1 - x0), (c[1] - z[1]) / (y1 - y0)) - Math.hypot((a[0] - z[0]) / (x1 - x0), (a[1] - z[1]) / (y1 - y0)))[0];
        faelle = [['Ziel', z], ...F[i].fallen.map((f, k) => ['Falle ' + (k + 1), mi(f)]), ['daneben', ecke]];
      }
      for (let j = 0; j < faelle.length; j++) {
        if (!(await stelle(i))) { bef.push('Frage ' + (i + 1) + ': erscheint nicht'); break; }
        const hin = t => m => bef.push('Frage ' + (i + 1) + ' ' + t + ': ' + m);
        if (j === 0) {
          zustaende++; const r = await messen(false); unten = Math.max(unten, r.unten); r.m.forEach(hin('gestellt'));
          if (schmal) { const f = await bildFrei(); if (f) hin('gestellt')(f); if (F[i].typ === 'wahl' && await bildKnopf()) await p.click('#frage .fr-bild'); }
        } else if (schmal && F[i].typ === 'klick' && await bildKnopf()) await p.click('#frage .fr-bild');
        if (F[i].typ === 'klick') {
          const o = await ort(faelle[j][1]);
          if (!o) { bef.push('Frage ' + (i + 1) + ': kein Bild zum Tippen'); break; }
          // Liegt die Stelle unter dem Kasten oder ausserhalb des Bildes (eine Falle darf das), kommt die Maus
          // nicht hin: dann über die Zahlfelder ("eingabe"), wie es ohne Zeigegerät geht. Das Ziel selbst muss
          // antippbar sein.
          const verdeckt = await p.evaluate(o => { const e = document.elementFromPoint(o[0], o[1]), r = document.querySelector('.fr-tippbar svg').getBoundingClientRect();
            return !e || document.getElementById('frage').contains(e) || o[0] < r.left || o[0] > r.right || o[1] < r.top || o[1] > r.bottom; }, o);
          if (!verdeckt) await p.mouse.click(o[0], o[1]);
          else {
            if (j === 0) hin('Ziel')('die Stelle liegt unter dem Kasten oder ausserhalb des Bildes und lässt sich nicht antippen');
            if (!(await p.locator('#frage .fr-eingabe input').count())) continue;
            if (await p.evaluate(() => document.getElementById('frage').classList.contains('fr-klein'))) await p.click('#frage .fr-bild');
            const felder = p.locator('#frage .fr-eingabe input');
            await felder.nth(0).fill(String(faelle[j][1][0]).replace('-', '−')); await felder.nth(1).fill(String(faelle[j][1][1]).replace('-', '−'));
            await p.locator('#frage .fr-eingabe button').click();
          }
        } else {
          try { await p.locator('#frage .fr-knoepfe button').nth(faelle[j][1]).click({ timeout: 3000 }); }
          catch { hin(faelle[j][0])('Antwortknopf nicht anklickbar'); continue; }
        }
        await p.waitForTimeout(250);
        if (await p.evaluate(() => document.getElementById('frage').style.display === 'block' && !!document.getElementById('frage').dataset.fertig)) {
          // Tipp aufs Ziel und auf jede Falle: Es muss genau deren Rückmeldung kommen (seit 28.12.2026)
          if (F[i].typ === 'klick' && F[i].texte[j] !== undefined) {
            const da = await p.evaluate(() => document.querySelector('#frage .fr-rueck').textContent), soll = (j ? '' : '✓ ') + F[i].texte[j];
            if (da !== soll) hin(faelle[j][0])('falsche Rückmeldung «' + da.slice(0, 40) + '» statt «' + soll.slice(0, 40) + '»');
          }
          zustaende++; const r = await messen(true); unten = Math.max(unten, r.unten); r.m.forEach(hin(faelle[j][0]));
        } else hin(faelle[j][0])('keine Rückmeldung');
      }
    }
    await ctx.close();
    return { zustaende, unten, bef: [...new Set(bef)] };
  }
  { const k = await kasten(1600, 960);
    pruefe(`K  Fragekasten bei 1600 px in der Bühne (${k.zustaende} Zustände, tiefste Unterkante ${k.unten} von 1080)`, !k.bef.length, k.bef);
    const k2 = await kasten(374, 270);
    pruefe(`K2 Fragekasten am Handy lesbar und im Fenster (${k2.zustaende} Zustände, höchster Kasten ${k2.unten} von 270 px)`, !k2.bef.length, k2.bef); }

  if (!NUR_KASTEN) {
  p = await neu();
  const vorFrage1 = async p => { if (mitte) { await p.waitForTimeout(300); await zeitleiste(p, ft[0] - 1.5); } };
  const nachR = async p => { await p.keyboard.press('r'); await vorFrage1(p); };
  await vorFrage1(p);
  pruefe(mitte ? 'A  Sprung vor Frage 1: Frage 1' : 'A  normaler Start: Frage 1', await warte(p, 3000), await zustand(p));
  await p.context().close();

  if (!mitte) {
  p = await neu(VERSPAETET(1500));
  { const ok = await warte(p, 3000), z = await zustand(p); pruefe('B  Start 1.5 s verspätet: Frage 1 an ihrer Stelle', ok && nah(z.t, ft[0]), z); }
  await p.context().close();

  p = await neu(VERSPAETET(6000));
  { const ok = await warte(p, 8000), z = await zustand(p); pruefe('B2 Start 6 s verspätet: Frage 1', ok && nah(z.t, ft[0]), z); }
  await p.context().close();
  }

  p = await neu(); await vorFrage1(p); await warte(p); await antworte(p); await zu(p); await p.waitForTimeout(800); await nachR(p);
  pruefe('C  R nach Frage 1: Frage 1 wieder', await warte(p, 3000), await zustand(p));
  await p.context().close();

  p = await neu(); await vorFrage1(p); await warte(p); await nachR(p);
  pruefe('C2 R bei offener Frage: Frage neu', await warte(p, 3000), await zustand(p));
  await p.context().close();

  if (ft.length > 1) {
    p = await neu(); await vorFrage1(p); await warte(p); await antworte(p); await zu(p);
    await zeitleiste(p, Math.min(ft[1] + 1.5, ft[2] !== undefined ? ft[2] - 0.5 : ft[1] + 1.5)); await p.waitForTimeout(600);
    { const z = await zustand(p); pruefe('D  gespult hinter Frage 2: keine Frage', !z.offen, z); }
    await p.context().close();

    p = await neu(); await vorFrage1(p); await warte(p); await antworte(p); await zu(p);
    await zeitleiste(p, ft[1] - 0.8);
    { const ok = await warte(p, 3000), z = await zustand(p); pruefe('E  Sprung kurz vor Frage 2: Frage 2', ok && nah(z.t, ft[1]), z); }
    await p.context().close();
  }

  p = await neu(); await vorFrage1(p); await warte(p); await antworte(p); await p.waitForTimeout(100); await nachR(p);
  await warte(p, 2000); await p.waitForTimeout(1800);
  { const z = await zustand(p); pruefe('F  richtig, sofort R: Frage 1 bleibt offen', z.offen, z); }
  await p.context().close();

  p = await neu(VERSPAETET(1500)); await p.keyboard.press('r');
  { const gesehen = [];
    for (let k = 0; k <= ft.length; k++) {
      if (!(await warte(p, 20000 + 1000 * ((ft[k] ?? (ft[k - 1] || 0)) - (ft[k - 1] || 0))))) break;
      gesehen.push((await zustand(p)).t); await antworte(p); await zu(p);
    }
    pruefe('H  Durchlauf: jede Frage genau einmal', gesehen.length === ft.length && gesehen.every((t, i) => nah(t, ft[i])), { gesehen, soll: ft }); }
  await p.context().close();
  }

  const schlecht = ergebnisse.filter(e => !e[1]).length;
  console.log(`${schlecht ? '[FEHLER]' : '[OK]    '} ${clip}: ${ergebnisse.length - schlecht}/${ergebnisse.length} Fälle`);
  for (const [fall, gut, info] of ergebnisse) if (!gut) {
    if (!Array.isArray(info)) { console.log(`           ${fall} — ${JSON.stringify(info)}`); continue; }
    console.log(`           ${fall} — ${info.length} Befund(e)`);      // K, K2: je Befund eine Zeile, höchstens 12
    info.slice(0, 12).forEach(m => console.log('             · ' + m));
    if (info.length > 12) console.log(`             · … und ${info.length - 12} weitere`);
  }
}
await b.close(); server.close();
console.log(fehlerGesamt ? `\n${fehlerGesamt} Fall/Fälle fehlgeschlagen.` : '\nALLE FRAGEN BESTANDEN');
process.exit(fehlerGesamt ? 1 : 0);
