#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Selbsttest der Präsentation «Fluidstatik in bewegten Bildern»
   (praesentationen/fluidstatik.html).

   Lädt die Seite in jsdom, führt das Seitenskript aus und prüft die
   rechnenden Szenen von aussen (Muster verify_kreisbewegung.js). Regler,
   Auswahllisten und Knöpfe werden eingestellt, Animationen über
   KIN.<szene>.schritt(dt) getrieben, gelesen werden die angezeigten Werte.

   Sollwerte aus python3, auf einem ANDEREN Weg als auf der Seite
   (24.12.2026): Schweredruck als Summe von 200 000 Schichten, Wasser in den
   Gefässen des Paradoxons als Summe von Scheiben, Presse aus Volumen- und
   Energiebilanz, U-Rohr und Flüssigkeitssäulen per Halbierung aus der
   Druckgleichheit, Luftdruck über exp/ln statt Potenz, Tellerfläche als
   Summe von Kreisringen, Auftrieb über das verdrängte Wasser statt über die
   Druckdifferenz, Runden mit decimal.ROUND_HALF_UP statt über Ziffernfelder.

     node scripts/verify_fluidstatik.js [datei]  # Standard: praesentationen/fluidstatik.html
   Exit 1 bei einem Befund.
   ───────────────────────────────────────────────────────────── */
const fs = require('fs');
const path = require('path');
const wurzel = path.join(__dirname, '..');
let JSDOM, VirtualConsole;
try { ({ JSDOM, VirtualConsole } = require(require.resolve('jsdom', { paths: [wurzel] }))); }
catch (e) { console.log('jsdom fehlt — `npm install jsdom`. Test uebersprungen.'); process.exit(0); }

const datei = path.resolve(wurzel, process.argv[2] || 'praesentationen/fluidstatik.html');

// Sollwerte aus python3 (siehe Kopf)
const SOLL = {"d1_V_fichte": 10.6383, "d1_m_fichte": 9.4, "d1_V_gold": 0.259067, "d1_m_gold": 386.0, "d2_jup": 124.0, "d2_mond": 3.24, "d3_kopf_kPa": 200.0, "d3_spitze_MPa": 200.0, "p1_bar": 4.0, "p1_F2": 10000.0, "p1_s2_mm": 4.0, "p1_W": 40.0, "p1b_bar": 1.0, "p1b_F2": 1000.0, "p1b_s2_mm": 40.0, "p2_ps": 0.981, "p2_ges": 1.994, "p2_F": 9.81, "p2_fach": 1.96841, "p2hg_ps": 42.6931, "p2hg_ges": 43.7061, "p2hg_F": 426.931, "p2hg_fach": 43.1452, "p3_p_kPa": 2.943, "p3_F": 92.4571, "p3_weit": 300.485, "p3_eng": 40.45, "p4_h1": 10.2, "p4_d": 1.8, "p4_p": 1000.62, "p4_q": 0.85, "p4g_h1": 25.2, "p4g_d": -5.2, "p4g_p": 2472.12, "l1_hg_mm": 759.279, "l1_w_m": 10.3262, "l1_1050_mm": 787.012, "l2_p": 655.485, "l2_ant": 64.7073, "l2_lin": 581.25, "l2_hg": 491.309, "l3_dp": 613, "l3_A": 706.858, "l3_F": 4333.04, "l3_m": 441.696, "a1_10_FA": 9.81, "a1_10_Fu": 9.81, "a1_10_Fo": -1.77636e-15, "a1_10_waage": 43.164, "a1_45_FA": 19.62, "a1_45_Fu": 44.145, "a1_45_Fo": 24.525, "a1_45_waage": 33.354, "a2_g": 500, "a2_FA": 4.905, "a2_waage0": 38.6024, "a2_waage1": 33.6974, "a3_FG": 71.9662, "a3_FA": 78.48, "a3_ant": 91.7, "a3alu_FG": 211.896, "a3kork": 18.8352, "a3kork_ant": 24.0, "a4_m": 1200, "a4_t": 1.2, "a4_f": 2.0, "a4m_t": 3.02439, "a4m_V": 3024.39};
const RUND = {"0.004075|1": "0.004", "0.004075|2": "0.0041", "0.004075|3": "0.00408", "0.004075|4": "0.004075", "0.004075|5": "0.0040750", "0.004075|6": "0.00407500", "12.50|1": "10", "12.50|2": "13", "12.50|3": "12.5", "12.50|4": "12.50", "12.50|5": "12.500", "12.50|6": "12.5000", "101325|1": "100000", "101325|2": "100000", "101325|3": "101000", "101325|4": "101300", "101325|5": "101330", "101325|6": "101325", "3.14159|1": "3", "3.14159|2": "3.1", "3.14159|3": "3.14", "3.14159|4": "3.142", "3.14159|5": "3.1416", "3.14159|6": "3.14159", "299792458|1": "300000000", "299792458|2": "300000000", "299792458|3": "300000000", "299792458|4": "299800000", "299792458|5": "299790000", "299792458|6": "299792000", "0.05060|1": "0.05", "0.05060|2": "0.051", "0.05060|3": "0.0506", "0.05060|4": "0.05060", "0.05060|5": "0.050600", "0.05060|6": "0.0506000", "9.9962|1": "10", "9.9962|2": "10", "9.9962|3": "10.0", "9.9962|4": "9.996", "9.9962|5": "9.9962", "9.9962|6": "9.99620"};
const SCHIEBE = {"250|4": "0.0250", "250|2": "2.50", "250|9": "0.000000250", "7|3": "0.007", "1000|6": "0.001000", "250|1": "25.0"};

let befunde = 0, pruefungen = 0;
const F = (ok, text) => { pruefungen++; if (!ok) { befunde++; console.log('  [FEHLER] ' + text); } };

(async () => {
  const html = fs.readFileSync(datei, 'utf8').replace(/<script src="[^"]*"><\/script>/g, '');   // MathJax nicht laden
  const vc = new VirtualConsole();
  vc.on('jsdomError', e => F(false, 'Laufzeitfehler: ' + String(e.message || e).split('\n')[0]));
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'http://localhost/praesentationen/fluidstatik.html',
    beforeParse(w) {
      w.Math.random = () => 0.5;
      w.requestAnimationFrame = () => 0;        // Animationen treibt der Test selbst
      w.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
    },
  });
  const w = dom.window, d = w.document;
  await new Promise(r => w.addEventListener('load', r));
  await new Promise(r => setTimeout(r, 20));
  const K = w.KIN, $ = id => d.getElementById(id);
  const text = id => ($(id) ? $(id).textContent : '');
  const zahl = (s, nr = 0) => { const m = String(s).replace(/−/g, '-').match(/-?\d+(\.\d+)?/g); return m ? +m[nr] : NaN; };
  function nah(id, soll, n = 3, nr = 0, quelle, tolRel) {
    const ist = zahl(quelle !== undefined ? quelle : text(id), nr);
    const tol = tolRel ? Math.abs(soll) * tolRel : 0.5 * Math.pow(10, Math.floor(Math.log10(Math.abs(soll))) - n + 1) * 1.02;
    F(Math.abs(ist - soll) <= tol, `${id}: angezeigt ${ist}, python3 ${soll}`);
  }
  const stelle = (id, wert, ereignis = 'input') => { const e = $(id); e.value = String(wert); e.dispatchEvent(new w.Event(ereignis, { bubbles: true })); };
  const klick = id => $(id).click();
  const ruhe = () => new Promise(r => setTimeout(r, 0));     // setzeTeX schreibt über eine Promise-Kette

  const laufe = (szene, sek) => { K.aktiv = szene; for (let i = 0; i < sek * 50; i++) K[szene].schritt(0.02); };
  const gleich = (id, soll) => F(text(id).trim() === soll, `${id}: angezeigt «${text(id)}», erwartet «${soll}»`);

  // Dichte: gleiche Masse 5 kg, dann gleiches Volumen 20 l
  nah('d1w1', SOLL.d1_V_fichte); nah('d1w2', SOLL.d1_V_gold);
  klick('d1b'); stelle('d1x', 20); nah('d1w3', SOLL.d1_m_fichte); nah('d1w4', SOLL.d1_m_gold);
  // Masse und Gewichtskraft: Mond 2 kg, Jupiter 5 kg
  stelle('d2o', 1, 'change'); nah('d2w3', SOLL.d2_mond); nah('d2w4', 2, 2);
  stelle('d2o', 3, 'change'); stelle('d2m', 5); nah('d2w3', SOLL.d2_jup); nah('d2w4', 5, 2);
  // Druck: Reissnagel Kopf und Spitze
  nah('d3w3', SOLL.d3_kopf_kPa); F(/kPa/.test(text('d3w3')), 'd3w3: Einheit kPa erwartet: ' + text('d3w3'));
  stelle('d3f', 1, 'change'); nah('d3w3', SOLL.d3_spitze_MPa); F(/MPa/.test(text('d3w3')), 'd3w3: Einheit MPa erwartet: ' + text('d3w3'));
  // Hebebühne
  nah('p1w1', SOLL.p1_bar); nah('p1w2', SOLL.p1_F2); nah('p1w3', SOLL.p1_s2_mm); nah('p1w4', SOLL.p1_W);
  stelle('p1a', 20); stelle('p1b', 100); nah('p1w1', SOLL.p1b_bar); nah('p1w2', SOLL.p1b_F2); nah('p1w3', SOLL.p1b_s2_mm);
  // Schweredruck: Wasser 10 m, Quecksilber 32 m
  nah('p2w1', SOLL.p2_ps); nah('p2w2', SOLL.p2_ges); nah('p2w3', SOLL.p2_F); nah('p2w4', SOLL.p2_fach);
  stelle('p2f', 'hg', 'change'); stelle('p2h', 32); nah('p2w1', SOLL.p2hg_ps); nah('p2w2', SOLL.p2hg_ges); nah('p2w3', SOLL.p2hg_F); nah('p2w4', SOLL.p2hg_fach);
  // Paradoxon bei 30 cm
  stelle('p3h', 30); nah('p3w1', SOLL.p3_p_kPa); nah('p3w2', SOLL.p3_F); nah('p3w3', SOLL.p3_weit); nah('p3w4', SOLL.p3_eng);
  // U-Rohr: Öl 12 cm, Glycerin 20 cm
  nah('p4w1', SOLL.p4_h1); nah('p4w2', SOLL.p4_d); nah('p4w3', SOLL.p4_p, 4); nah('p4w4', SOLL.p4_q, 2);
  stelle('p4f', 'glycerin', 'change'); stelle('p4h', 20); nah('p4w1', SOLL.p4g_h1); nah('p4w2', SOLL.p4g_d); nah('p4w3', SOLL.p4g_p, 4);
  // Barometer
  nah('l1w2', SOLL.l1_hg_mm); stelle('l1p', 1050); nah('l1w2', SOLL.l1_1050_mm);
  stelle('l1p', 1013); stelle('l1f', 'wasser', 'change'); nah('l1w2', SOLL.l1_w_m);
  // Luftdruck auf dem Jungfraujoch
  stelle('l2o', 3454, 'change'); nah('l2w1', SOLL.l2_p); nah('l2w2', SOLL.l2_ant); nah('l2w3', SOLL.l2_lin); nah('l2w4', SOLL.l2_hg);
  // Saugheber
  nah('l3w1', SOLL.l3_dp); nah('l3w3', SOLL.l3_F, 4); nah('l3w4', SOLL.l3_m);
  // Auftrieb aus dem Druckunterschied
  nah('a1w1', SOLL.a1_10_Fu, 2); nah('a1w3', SOLL.a1_10_FA, 2); nah('a1w4', SOLL.a1_10_waage);
  stelle('a1h', 45); nah('a1w1', SOLL.a1_45_Fu); nah('a1w2', SOLL.a1_45_Fo); nah('a1w3', SOLL.a1_45_FA); nah('a1w4', SOLL.a1_45_waage);
  // Archimedes: 500 cm³ eintauchen
  stelle('a2v', 500); klick('a2s'); laufe('a2', 8); nah('a2w2', SOLL.a2_g); nah('a2w3', SOLL.a2_FA); nah('a2w4', SOLL.a2_FA);
  // Schwimmen, Schweben, Sinken
  nah('a3w1', SOLL.a3_FG); nah('a3w2', SOLL.a3_FA); nah('a3w3', SOLL.a3_ant); gleich('a3w4', 'schwimmt');
  stelle('a3k', 2700, 'change'); nah('a3w1', SOLL.a3alu_FG); gleich('a3w4', 'sinkt');
  stelle('a3k', 1000, 'change'); gleich('a3w4', 'schwebt');
  stelle('a3k', 240, 'change'); laufe('a3', 12); nah('a3w1', SOLL.a3kork); nah('a3w2', SOLL.a3kork, 3, 0, undefined, 0.01); nah('a3w3', SOLL.a3kork_ant);
  // Frachtschiff: 800 t im Rhein, 2700 t in der Nordsee, 3000 t im Rhein
  nah('a4w1', SOLL.a4_m, 4); nah('a4w2', SOLL.a4_t); nah('a4w3', SOLL.a4_f);
  stelle('a4w', 'meer', 'change'); stelle('a4m', 2700); nah('a4w2', SOLL.a4m_t);
  stelle('a4w', 'wasser', 'change'); stelle('a4m', 3000); gleich('a4w2', 'sinkt');
  // Runden: jede Zahl der Auswahlliste auf 1 bis 6 signifikante Ziffern
  Object.keys(RUND).forEach(k => {
    const [z, n] = k.split('|'), opt = [...$('z1z').options].find(o => o.value.split('|')[0] === z);
    F(!!opt, 'z1z: Zahl ' + z + ' fehlt in der Auswahlliste'); if (!opt) return;
    stelle('z1z', opt.value, 'change'); stelle('z1n', n);
    const ist = text('z1w3').trim().split(/\s+/)[0];
    const vorhanden = z.replace('.', '').replace(/^0+/, '').length;      // mehr Ziffern, als die Angabe hat, gibt die Seite nie aus
    const soll = +n > vorhanden ? z : RUND[k];
    F(ist === soll, `z1w3: ${z} auf ${n} Ziffern angezeigt «${ist}», python3 «${soll}»`);
  });
  Object.keys(SCHIEBE).forEach(k => { const [x, n] = k.split('|'); F(w.FLK.schiebe(+x, +n) === SCHIEBE[k], `schiebe(${x}, ${n}) = ${w.FLK.schiebe(+x, +n)}, python3 ${SCHIEBE[k]}`); });
  // Umrechnen: 250 cm², 250 mm³, 250 dm
  await ruhe(); F(/0\.0250/.test(text('z2w3')), 'z2w3: 250 cm² = 0.0250 m² erwartet: ' + text('z2w3'));
  stelle('z2d', 3, 'change'); stelle('z2u', 'mm', 'change'); await ruhe(); F(/0\.000000250/.test(text('z2w3')), 'z2w3: 250 mm³ = 0.000000250 m³ erwartet: ' + text('z2w3'));
  stelle('z2d', 1, 'change'); stelle('z2u', 'dm', 'change'); await ruhe(); F(/25\.0/.test(text('z2w3')), 'z2w3: 250 dm = 25.0 m erwartet: ' + text('z2w3'));

  await ruhe();
  // allgemein: Wertfelder
  d.querySelectorAll('.werte b, .regler output').forEach(b => {
    const t = b.textContent;
    F(!/NaN|undefined|Infinity/.test(t), `${b.id}: «${t}»`);
    F(!/\d,\d/.test(t), `${b.id}: Dezimalkomma «${t}»`);
    F(!/(m|s|h|°|%|Hz)\s*,\s*−?\d/.test(t), `${b.id}: Komma als Trennzeichen «${t}»`);
  });

  w.close();
  console.log(`Fluidstatik-Präsentation: ${pruefungen} Prüfungen, ${befunde ? befunde + ' Befund(e)' : 'keine Befunde'}`);
  process.exit(befunde ? 1 : 0);
})().catch(e => { console.log('[FEHLER] ' + e.stack); process.exit(1); });
