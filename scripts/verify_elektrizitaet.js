#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Selbsttest der Präsentation «Elektrizität in bewegten Bildern»
   (praesentationen/elektrizitaet.html).

   Lädt die Seite in jsdom, führt das Seitenskript aus und prüft die
   rechnenden Szenen von aussen (Muster verify_fluidstatik.js). Regler,
   Auswahllisten und Knöpfe werden eingestellt, Animationen über
   KIN.<szene>.schritt(dt) getrieben, gelesen werden die angezeigten Werte.
   Dazu der Rechenkern window.ELK direkt (Grenzen der Körperstrombereiche,
   Auslöseschwellen von FI und Leitungsschutzschalter).

   Sollwerte aus python3, auf einem ANDEREN Weg als auf der Seite
   (24.12.2026): Ladung und Elektronenzahl mit decimal, Ladung als Summe
   von Zeitschritten, Ströme per Halbierung aus der Maschen- bzw.
   Knotenregel statt über Ersatzwiderstände, Parallelschaltung über
   Leitwerte, Messschaltungen über das Knotenpotential, Leiterwiderstand
   als Kette von Meterstücken aus parallelen Litzen, Durchmesser per
   Halbierung, Energie als Summe von Minuten in Joule, Lampenkennlinie über
   exp/ln, Schutzschalter über Brüche.

     node scripts/verify_elektrizitaet.js [datei]  # Standard: praesentationen/elektrizitaet.html
   Exit 1 bei einem Befund.
   ───────────────────────────────────────────────────────────── */
const fs = require('fs');
const path = require('path');
const wurzel = path.join(__dirname, '..');
let JSDOM, VirtualConsole;
try { ({ JSDOM, VirtualConsole } = require(require.resolve('jsdom', { paths: [wurzel] }))); }
catch (e) { console.log('jsdom fehlt — `npm install jsdom`. Test uebersprungen.'); process.exit(0); }

const datei = path.resolve(wurzel, process.argv[2] || 'praesentationen/elektrizitaet.html');

// Sollwerte aus python3 (siehe Kopf)
const SOLL = {"g1_nC_20": 3.204, "g1_n_20": 20000000000.0, "g1_nC_50": 8.01, "g1_n_50": 50000000000.0, "g2_Q_a": 50.0, "g2_N_a": 3.121098626716604e+20, "g2_Q_b": 5.0, "g2_N_b": 3.1210986267166044e+19, "g2_Q_halb": 20.0, "g3_I_6.0": 1.0, "g3_W_6.0": 60.0, "g3_I_12.0": 2.0, "g3_W_12.0": 240.0, "g3_I_1.5": 0.25, "g3_W_1.5": 3.75, "g4_I_6": 0.30000000000000004, "g4_ml_6": 30.000000000000004, "g4_kPa_6": 60, "g4_I_12": 1.2000000000000002, "g4_ml_12": 120.00000000000001, "g4_kPa_12": 120, "o1_I": 0.15000000000000002, "o1_Ih": 0.07500000000000001, "o1l_I_12.0": 0.5, "o1l_R_12.0": 24.0, "o1l_Ih_12.0": 0.32987697769322355, "o1l_I_1.0": 0.11258000321005113, "o1l_R_1.0": 8.88257213969168, "o1l_Ih_1.0": 0.07427510241525015, "o2_0_I_mA": 198.01980198019803, "o2_1_I": 20.005547850208043, "o2_1_IL_mA": 33.2871012482663, "o2_1_anz": 19.97226074895978, "o2_2_I_mA": 99.59696285628539, "o2_2_IL_mA": 99.58501265476548, "o2_2_anz": 11.950201518571857, "o2_3_I_uA": 11.998554174222008, "o2_3_anz": 11.998554174222008, "o3_R_cu": 0.5666666666666667, "o3_d_cu": 1.381976597885342, "o3_R2l_cu": 1.1333333333333333, "o3_R2A_cu": 0.2833333333333333, "o3_R_ko": 98.0, "o3_d_ko": 0.7978845608028653, "o3_R2l_ko": 196.0, "o3_R2A_ko": 49.0, "o3_R_ag": 0.013333333333333332, "o3_d_ag": 2.763953195770684, "o3_R2l_ag": 0.026666666666666665, "o3_R2A_ag": 0.006666666666666666, "s1_R_a": 299.99999999999994, "s1_I_mA_a": 40.00000000000001, "s1_U1_a": 4.000000000000001, "s1_U2_a": 8.000000000000002, "s1_R_b": 209.99999999999997, "s1_I_mA_b": 114.28571428571429, "s1_U1_b": 1.142857142857143, "s1_U2_b": 22.857142857142858, "s2_I1_a": 0.2, "s2_I2_a": 0.1, "s2_I_a": 0.30000000000000004, "s2_R_a": 40.0, "s2_I1_b": 2.4, "s2_I2_b": 0.12, "s2_I_b": 2.5200000000000005, "s2_R_b": 9.523809523809524, "s3_Up_a": 6.0, "s3_I_mA_a": 60.0, "s3_R_a": 200.0, "s3_Rp_a": 100.0, "s3_I2_mA_a": 40.0, "s3_I3_mA_a": 20.0, "s3_U1_a": 6.0, "s3_Up_b": 1.4935622317596566, "s3_I_mA_b": 35.02145922746781, "s3_R_b": 342.64705882352945, "s3_Rp_b": 42.64705882352942, "s3_I2_mA_b": 5.150214592274678, "s3_I3_mA_b": 29.871244635193133, "s3_U1_b": 10.506437768240342, "e1_I_a": 8.695652173913043, "e1_kWh_a": 2.0, "e1_MJ_a": 7.2, "e1_CHF_a": 0.5, "e1_I_b": 0.034782608695652174, "e1_kWh_b": 0.064, "e1_MJ_b": 0.2304, "e1_CHF_b": 0.016, "e1_I_c": 13.043478260869565, "e1_kWh_c": 24.0, "e1_MJ_c": 86.4, "e1_CHF_c": 6.0, "e2r_P1": 14.0625, "e2r_P2": 4.687500000000001, "e2r_I_mA": 81.52173913043478, "e2r_P": 18.75, "e2p_I_mA": 434.7826086956522, "e2_R1": 2116.0, "e2_R2": 705.3333333333334, "k1_a": 92.0, "k1_b_uA": 229.54091816367267, "k1_c": 2.0, "k1_d": 16.0, "k1_e": 230.00000000000003, "k1_f": 0.8000000000000002};
const K2 = {"mensch|1000": [8.925652173913043, 8.695652173913043, 0.23, "muss", 40, "nein"], "mensch|1500": [8.848985507246377, 8.695652173913043, 0.15333333333333332, "muss", 40, "nein"], "mensch|2000": [8.810652173913043, 8.695652173913043, 0.115, "muss", 150, "nein"], "mensch|3500": [8.761366459627329, 8.695652173913043, 0.06571428571428571, "muss", 150, "nein"], "mensch|4000": [8.753152173913044, 8.695652173913043, 0.0575, "muss", 300, "nein"], "mensch|7500": [8.72631884057971, 8.695652173913043, 0.030666666666666665, "muss", 300, "nein"], "mensch|8000": [8.724402173913044, 8.695652173913043, 0.02875, "darf", null, "nein"], "mensch|10000": [8.718652173913043, 8.695652173913043, 0.023, "darf", null, "nein"], "mensch|15000": [8.710985507246377, 8.695652173913043, 0.015333333333333332, "darf", null, "nein"], "mensch|15500": [8.710490883590463, 8.695652173913043, 0.014838709677419355, "nein", null, "nein"], "mensch|20000": [8.707152173913043, 8.695652173913043, 0.0115, "nein", null, "nein"], "normal|0": [8.695652173913043, 8.695652173913043, 0.0, "nein", null, "nein"], "pe|0": [123.69565217391305, 8.695652173913043, 115.0, "muss", 40, "sofort"], "kurz|0": [460.0, 460.0, 0.0, "nein", null, "sofort"], "last|0": [25.217391304347824, 25.217391304347824, 0.0, "nein", null, "spaeter"]};

let befunde = 0, pruefungen = 0;
const F = (ok, text) => { pruefungen++; if (!ok) { befunde++; console.log('  [FEHLER] ' + text); } };

(async () => {
  const html = fs.readFileSync(datei, 'utf8').replace(/<script src="[^"]*"><\/script>/g, '');   // MathJax nicht laden
  const vc = new VirtualConsole();
  vc.on('jsdomError', e => F(false, 'Laufzeitfehler: ' + String(e.message || e).split('\n')[0]));
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'http://localhost/praesentationen/elektrizitaet.html',
    beforeParse(w) {
      w.Math.random = () => 0.5;
      w.requestAnimationFrame = () => 0;        // Animationen treibt der Test selbst
      w.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
    },
  });
  const w = dom.window, d = w.document;
  await new Promise(r => w.addEventListener('load', r));
  await new Promise(r => setTimeout(r, 20));
  const K = w.KIN, E = w.ELK, $ = id => d.getElementById(id);
  const text = id => ($(id) ? $(id).textContent : '');
  const zahl = (s, nr = 0) => { const m = String(s).replace(/−/g, '-').match(/-?\d+(\.\d+)?/g); return m ? +m[nr] : NaN; };
  const tol = (soll, n) => (soll === 0 ? 1e-9 : 0.5 * Math.pow(10, Math.floor(Math.log10(Math.abs(soll))) - n + 1) * 1.02);
  // angezeigter Wert samt Einheit: «92.0 mA» gegen 92.0 und Einheit mA
  function nah(id, soll, einheit, n = 3) {
    const t = text(id).trim(), ist = zahl(t);
    F(Math.abs(Math.abs(ist) - Math.abs(soll)) <= tol(soll, n), `${id}: angezeigt «${t}», python3 ${soll} ${einheit}`);
    F(t.replace(/^[−+-]?[\d.]+\s*/, '') === einheit, `${id}: Einheit «${einheit}» erwartet, angezeigt «${t}»`);
  }
  const kern = (was, ist, soll, rel = 1e-9) => F(Math.abs(ist - soll) <= Math.abs(soll) * rel + 1e-15, `ELK ${was}: ${ist}, python3 ${soll}`);
  const stelle = (id, wert, ereignis = 'input') => { const e = $(id); e.value = String(wert); e.dispatchEvent(new w.Event(ereignis, { bubbles: true })); };
  const klick = id => $(id).click();
  const ruhe = () => new Promise(r => setTimeout(r, 0));     // setzeTeX schreibt über eine Promise-Kette
  const laufe = (szene, sek) => { K.aktiv = szene; for (let i = 0; i < sek * 50; i++) K[szene].schritt(0.02); };
  const gleich = (id, soll) => F(text(id).trim() === soll, `${id}: angezeigt «${text(id)}», erwartet «${soll}»`);
  const zehner = id => { const m = text(id).match(/(\d\.\d+)\s*\\cdot\s*10\^\{?(-?\d+)\}?/); return m ? +m[1] * Math.pow(10, +m[2]) : NaN; };
  const potenz = (id, soll) => F(Math.abs(zehner(id) - soll) <= Math.abs(soll) * 0.002, `${id}: angezeigt «${text(id)}», python3 ${soll}`);

  F(!!K && !!E, 'KIN oder ELK fehlt'); if (!K || !E) { process.exit(1); }
  F(d.querySelectorAll('section.folie').length === 23, 'Folienzahl: ' + d.querySelectorAll('section.folie').length + ' statt 23');

  // Ladung: 20 und 50 Milliarden Elektronen
  await ruhe(); potenz('g1w1', SOLL.g1_n_20); nah('g1w2', SOLL.g1_nC_20, 'nC'); nah('g1w3', SOLL.g1_nC_20, 'nC'); gleich('g1w4', '0 nC');
  F(/^−/.test(text('g1w2').trim()) && /^\+/.test(text('g1w3').trim()), 'g1: Stab negativ, Tuch positiv erwartet: ' + text('g1w2') + ' / ' + text('g1w3'));
  stelle('g1n', 50); await ruhe(); potenz('g1w1', SOLL.g1_n_50); nah('g1w2', SOLL.g1_nC_50, 'nC');
  stelle('g1n', 0); await ruhe(); gleich('g1w2', '0 nC'); gleich('g1w3', '0 nC');
  // Stromstärke: 5 A, nach 4 s und nach 10 s; 0.5 A
  stelle('g2i', 5); klick('g2s'); laufe('g2', 4);
  F(Math.abs(zahl(text('g2w3')) - SOLL.g2_Q_halb) <= 0.6, 'g2w3 nach 4 s: ' + text('g2w3') + ', python3 ' + SOLL.g2_Q_halb);
  laufe('g2', 8); await ruhe(); nah('g2w2', 10, 's'); nah('g2w3', SOLL.g2_Q_a, 'C'); potenz('g2w4', SOLL.g2_N_a);
  klick('g2r'); stelle('g2i', 0.5); klick('g2s'); laufe('g2', 12); await ruhe(); nah('g2w3', SOLL.g2_Q_b, 'C', 2); potenz('g2w4', SOLL.g2_N_b);
  // Spannung: 6 V, 12 V, 1.5 V
  nah('g3w1', 6, 'J/C', 2); nah('g3w2', SOLL['g3_I_6.0'], 'A'); nah('g3w3', SOLL['g3_I_6.0'], 'A'); nah('g3w4', SOLL['g3_W_6.0'], 'J');
  stelle('g3u', 12); nah('g3w2', SOLL['g3_I_12.0'], 'A'); nah('g3w4', SOLL['g3_W_12.0'], 'J');
  stelle('g3u', 1.5); nah('g3w3', SOLL['g3_I_1.5'], 'A', 2); nah('g3w4', SOLL['g3_W_1.5'], 'J');
  F(text('g3w2') === text('g3w3'), 'g3: Strom vor und nach der Lampe verschieden: ' + text('g3w2') + ' / ' + text('g3w3'));
  // Wasserkreis
  nah('g4w1', SOLL.g4_kPa_6, 'kPa'); nah('g4w2', SOLL.g4_ml_6, 'ml/s'); nah('g4w3', 6, 'V', 1); nah('g4w4', SOLL.g4_I_6, 'A');
  stelle('g4u', 12); stelle('g4r', 10); nah('g4w1', SOLL.g4_kPa_12, 'kPa'); nah('g4w2', SOLL.g4_ml_12, 'ml/s'); nah('g4w4', SOLL.g4_I_12, 'A');
  klick('g4s'); nah('g4w2', 0, 'ml/s'); nah('g4w4', 0, 'A'); nah('g4w1', SOLL.g4_kPa_12, 'kPa');
  // Kennlinie: Widerstand 40 Ω bei 6 V, Glühlampe bei 12 V und 1 V
  nah('o1w2', SOLL.o1_I, 'A'); nah('o1w3', 40, 'Ω'); nah('o1w4', SOLL.o1_Ih, 'A', 2);
  stelle('o1b', 'l', 'change'); stelle('o1u', 12); nah('o1w2', SOLL['o1l_I_12.0'], 'A'); nah('o1w3', SOLL['o1l_R_12.0'], 'Ω'); nah('o1w4', SOLL['o1l_Ih_12.0'], 'A');
  stelle('o1u', 1); nah('o1w2', SOLL['o1l_I_1.0'], 'A'); nah('o1w3', SOLL['o1l_R_1.0'], 'Ω'); nah('o1w4', SOLL['o1l_Ih_1.0'], 'A', 2);
  stelle('o1b', 'r', 'change'); stelle('o1u', 0); gleich('o1w3', '–');
  // Messen: vier Anschlüsse
  nah('o2w1', SOLL.o2_0_I_mA, 'mA'); nah('o2w3', SOLL.o2_0_I_mA, 'mA'); gleich('o2w4', 'richtig');
  stelle('o2f', 1, 'change'); nah('o2w1', SOLL.o2_1_I, 'A'); nah('o2w2', SOLL.o2_1_IL_mA, 'mA'); nah('o2w3', SOLL.o2_1_anz, 'A'); gleich('o2w4', 'Kurzschluss');
  stelle('o2f', 2, 'change'); stelle('o2r', 120); nah('o2w1', SOLL.o2_2_I_mA, 'mA'); nah('o2w2', SOLL.o2_2_IL_mA, 'mA'); nah('o2w3', SOLL.o2_2_anz, 'V'); gleich('o2w4', 'richtig');
  stelle('o2f', 3, 'change'); nah('o2w1', SOLL.o2_3_I_uA, 'µA'); nah('o2w3', SOLL.o2_3_anz, 'V'); gleich('o2w4', 'Lampe dunkel');
  // Leiter: Kupfer 50 m; 1.5 mm², Konstantan 100 m; 0.5 mm², Silber 5 m; 6 mm²
  [['cu', null, 50, 1.5], ['ko', 'konstantan', 100, 0.5], ['ag', 'silber', 5, 6]].forEach(([k, m, l, A]) => {
    if (m) stelle('o3m', m, 'change'); stelle('o3l', l); stelle('o3a', A);
    nah('o3w1', SOLL['o3_R_' + k], 'Ω'); nah('o3w2', SOLL['o3_d_' + k], 'mm'); nah('o3w3', SOLL['o3_R2l_' + k], 'Ω'); nah('o3w4', SOLL['o3_R2A_' + k], 'Ω');
  });
  // Reihenschaltung
  nah('s1w1', SOLL.s1_R_a, 'Ω'); nah('s1w2', SOLL.s1_I_mA_a, 'mA'); nah('s1w3', SOLL.s1_U1_a, 'V'); nah('s1w4', SOLL.s1_U2_a, 'V');
  stelle('s1u', 24); stelle('s1a', 10); stelle('s1b', 200); nah('s1w1', SOLL.s1_R_b, 'Ω'); nah('s1w2', SOLL.s1_I_mA_b, 'mA'); nah('s1w3', SOLL.s1_U1_b, 'V'); nah('s1w4', SOLL.s1_U2_b, 'V');
  // Parallelschaltung, mit und ohne zweiten Zweig
  nah('s2w1', SOLL.s2_I1_a * 1000, 'mA'); nah('s2w2', SOLL.s2_I2_a * 1000, 'mA'); nah('s2w3', SOLL.s2_I_a * 1000, 'mA'); nah('s2w4', SOLL.s2_R_a, 'Ω');
  klick('s2s'); nah('s2w2', 0, 'mA'); nah('s2w3', SOLL.s2_I1_a * 1000, 'mA'); nah('s2w4', 60, 'Ω'); klick('s2s');
  stelle('s2u', 24); stelle('s2a', 10); stelle('s2b', 200); nah('s2w1', SOLL.s2_I1_b, 'A'); nah('s2w2', SOLL.s2_I2_b * 1000, 'mA'); nah('s2w3', SOLL.s2_I_b, 'A'); nah('s2w4', SOLL.s2_R_b, 'Ω');
  // gemischte Schaltung: Werte erscheinen Schritt für Schritt
  gleich('s3w1', '–'); gleich('s3w3', '–');
  klick('s3n'); nah('s3w1', SOLL.s3_Rp_a, 'Ω'); gleich('s3w2', '–');
  klick('s3n'); nah('s3w2', SOLL.s3_R_a, 'Ω'); gleich('s3w3', '–');
  klick('s3n'); nah('s3w3', SOLL.s3_I_mA_a, 'mA'); nah('s3w4', SOLL.s3_Up_a, 'V'); klick('s3n');
  stelle('s3a', 300); stelle('s3b', 290); stelle('s3c', 50); for (let i = 0; i < 4; i++) klick('s3n');
  nah('s3w1', SOLL.s3_Rp_b, 'Ω'); nah('s3w2', SOLL.s3_R_b, 'Ω'); nah('s3w3', SOLL.s3_I_mA_b, 'mA'); nah('s3w4', SOLL.s3_Up_b, 'V');
  [['a', 100, 150, 300], ['b', 300, 290, 50]].forEach(([k, a, b, c]) => {
    const g = E.gemischt(12, a, b, c);
    kern('gemischt I2 ' + k, g.I2 * 1000, SOLL['s3_I2_mA_' + k]); kern('gemischt I3 ' + k, g.I3 * 1000, SOLL['s3_I3_mA_' + k]); kern('gemischt U1 ' + k, g.U1, SOLL['s3_U1_' + k]);
    F(Math.abs(g.I2 + g.I3 - g.I) < 1e-12 && Math.abs(g.U1 + g.Up - 12) < 1e-12, 'gemischt ' + k + ': Knoten- oder Maschenregel verletzt');
  });
  // Leistung, Energie, Kosten
  nah('e1w1', SOLL.e1_I_a, 'A'); nah('e1w2', SOLL.e1_kWh_a, 'kWh'); nah('e1w3', SOLL.e1_MJ_a, 'MJ'); nah('e1w4', SOLL.e1_CHF_a, 'CHF', 2);
  stelle('e1g', 8, 'change'); stelle('e1t', 8); nah('e1w1', SOLL.e1_I_b * 1000, 'mA'); nah('e1w2', SOLL.e1_kWh_b, 'kWh'); nah('e1w3', SOLL.e1_MJ_b, 'MJ'); nah('e1w4', SOLL.e1_CHF_b * 100, 'Rp.', 2);
  stelle('e1p', 3000); nah('e1w1', SOLL.e1_I_c, 'A'); nah('e1w2', SOLL.e1_kWh_c, 'kWh'); nah('e1w3', SOLL.e1_MJ_c, 'MJ'); nah('e1w4', SOLL.e1_CHF_c, 'CHF');
  klick('e1s'); laufe('e1', 8); nah('e1w2', SOLL.e1_kWh_c, 'kWh');
  // zwei Lampen: parallel und in Reihe
  nah('e2w1', 25, 'W'); nah('e2w2', 75, 'W'); nah('e2w3', SOLL.e2p_I_mA, 'mA'); nah('e2w4', 100, 'W');
  klick('e2r'); nah('e2w1', SOLL.e2r_P1, 'W'); nah('e2w2', SOLL.e2r_P2, 'W'); nah('e2w3', SOLL.e2r_I_mA, 'mA'); nah('e2w4', SOLL.e2r_P, 'W');
  F(zahl(text('e2w1')) > zahl(text('e2w2')), 'e2: in Reihe muss die 25-W-Lampe mehr Leistung haben');
  kern('lampen R1', E.lampen(25, 75, true).R1, SOLL.e2_R1); kern('lampen R2', E.lampen(25, 75, true).R2, SOLL.e2_R2);
  // Körperstrom
  nah('k1w1', 2500, 'Ω'); nah('k1w2', SOLL.k1_a, 'mA'); gleich('k1w3', 'Bereich 4'); gleich('k1w4', 'Herzkammerflimmern möglich, mit Strom und Zeit zunehmend — lebensgefährlich');
  stelle('k1b', 1000000, 'change'); nah('k1w1', 1, 'MΩ'); nah('k1w2', SOLL.k1_b_uA, 'µA'); gleich('k1w3', 'Bereich 1'); gleich('k1w4', 'keine Reaktion');
  stelle('k1u', 24, 'change'); stelle('k1b', 10000, 'change'); nah('k1w2', SOLL.k1_c, 'mA'); gleich('k1w3', 'Bereich 2'); gleich('k1w4', 'wahrnehmbar, meist keine schädliche Wirkung');
  stelle('k1b', 500, 'change'); stelle('k1r', 1000); nah('k1w2', SOLL.k1_d, 'mA'); gleich('k1w3', 'Bereich 3'); gleich('k1w4', 'starke Muskelverkrampfung, Atemnot, Herzrhythmusstörungen (meist reversibel)');
  stelle('k1u', 12, 'change'); stelle('k1b', 10000, 'change'); stelle('k1r', 5000); nah('k1w2', SOLL.k1_f * 1000, 'µA'); gleich('k1w3', 'Bereich 2');
  F(![...$('k1u').options].some(o => +o.value < 12), 'k1u: Batterie/Gleichspannung unter 12 V darf nicht mehr angeboten werden (Bereiche gelten für 50 Hz)');
  stelle('k1u', 230, 'change'); stelle('k1b', 0, 'change'); stelle('k1r', 1000); nah('k1w2', SOLL.k1_e, 'mA'); gleich('k1w3', 'Bereich 4');
  [[0.00049, 1], [0.0005, 2], [0.0099, 2], [0.010, 3], [0.040, 3], [0.0401, 4]].forEach(([I, b]) => F(E.bereich(I) === b, `ELK bereich(${I}) = ${E.bereich(I)}, erwartet ${b}`));
  // FI und Leitungsschutzschalter: Kern gegen die Brüche aus python3, dann die Folie
  const TRENNT = (fi, ls) => (fi === 'muss' && ls === 'sofort' ? 'FI und LS' : fi === 'muss' ? 'FI' : ls === 'sofort' ? 'LS' : ls === 'spaeter' ? 'LS, verzögert' : fi === 'darf' ? 'FI vielleicht' : 'niemand');
  const A = x => (x >= 0.9995 ? [x, 'A'] : [x * 1000, 'mA']);
  for (const k of Object.keys(K2)) {
    const [fall, rk] = k.split('|'), [IL, IN, dI, fi, tFI, ls] = K2[k], r = E.schutz(fall, +rk);
    kern('schutz ' + k + ' IL', r.IL, IL); kern('schutz ' + k + ' IN', r.IN, IN); kern('schutz ' + k + ' dI', r.dI, dI, 1e-6);
    F(r.fi === fi && r.tFI === tFI && r.ls === ls, `ELK schutz(${k}): ${r.fi}/${r.tFI}/${r.ls}, python3 ${fi}/${tFI}/${ls}`);
    stelle('k2f', fall, 'change'); if (fall === 'mensch') stelle('k2r', rk);
    nah('k2w1', ...A(IL)); nah('k2w2', ...A(IN)); if (dI > 0) nah('k2w3', ...A(dI)); else gleich('k2w3', '0 mA');
    gleich('k2w4', '?');
    klick('k2s'); laufe('k2', 2);
    if (ls === 'spaeter' && fi !== 'muss') {     // Überlast: erst «erwärmt sich» im Zeitraffer, dann trennt der LS
      gleich('k2w4', 'noch niemand'); F(/^Zeitraffer/.test(text('k2st')) && !/\d\s*(s|min|Minuten|Sekunden)\b/.test(text('k2st')), 'k2st (Überlast): Zeitraffer ohne Zeitangabe erwartet: ' + text('k2st'));
      laufe('k2', 4);
    }
    gleich('k2w4', TRENNT(fi, ls));
    if (tFI) F(new RegExp('nach ' + tFI + ' ms').test(text('k2st')), `k2st (${k}): «nach ${tFI} ms» erwartet: ${text('k2st')}`);
  }
  // Konstanten des Kerns
  kern('E', E.E, 1.602e-19); kern('UN', E.UN, 230); kern('TARIF', E.TARIF, 0.25); kern('FI', E.SCHUTZ.FI, 0.030); kern('LS', E.SCHUTZ.LS, 13);
  kern('rho Kupfer', E.RHO.kupfer, 0.017); kern('rho Alu', E.RHO.alu, 0.028); kern('rho Silber', E.RHO.silber, 0.016); kern('rho Eisen', E.RHO.eisen, 0.10); kern('rho Konstantan', E.RHO.konstantan, 0.49);

  await ruhe();
  // allgemein: Wertfelder
  d.querySelectorAll('.werte b, .regler output').forEach(b => {
    const t = b.textContent;
    F(!/NaN|undefined|Infinity/.test(t), `${b.id}: «${t}»`);
    F(!/\d,\d/.test(t), `${b.id}: Dezimalkomma «${t}»`);
    F(!/(m|s|h|°|%|Hz|A|V|Ω|W)\s*,\s*−?\d/.test(t), `${b.id}: Komma als Trennzeichen «${t}»`);
  });

  w.close();
  console.log(`Elektrizität-Präsentation: ${pruefungen} Prüfungen, ${befunde ? befunde + ' Befund(e)' : 'keine Befunde'}`);
  process.exit(befunde ? 1 : 0);
})().catch(e => { console.log('[FEHLER] ' + e.stack); process.exit(1); });
