#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Selbsttest der Präsentation «Thermodynamik in bewegten Bildern»
   (praesentationen/thermodynamik.html).

   Lädt die Seite in jsdom, führt das Seitenskript aus und prüft die
   rechnenden Szenen von aussen (Muster verify_fluidstatik.js). Regler,
   Auswahllisten und Knöpfe werden eingestellt, Animationen über
   KIN.<szene>.schritt(dt) getrieben, gelesen werden die angezeigten Werte.

   Sollwerte aus python3, auf einem ANDEREN Weg als auf der Seite
   (24.12.2026): Teilchengeschwindigkeit und Mischtemperatur per Halbierung,
   Druck im starren Behälter in Kelvin-Schritten, Achsenschnitt per Halbierung
   auf der Geraden durch zwei Messpunkte, Brücke als Summe von Meterstücken,
   Gasgesetz über Teilchenmenge und Gaskonstante, Heizstab als
   Zeitschritt-Simulation, Heizkurve als Zustandsmaschine in Energieportionen,
   Treibhausmodell durch Einschwingen der Strahlungsbilanz, Wärmepumpe über
   den Carnot-Wirkungsgrad, Jahresenergie als Summe über die Stunden, die
   Zahlen der sieben Aufgaben mit decimal.ROUND_HALF_UP.

     node scripts/verify_thermodynamik.js [datei]  # Standard: praesentationen/thermodynamik.html
   Exit 1 bei einem Befund.
   ───────────────────────────────────────────────────────────── */
const fs = require('fs');
const path = require('path');
const wurzel = path.join(__dirname, '..');
let JSDOM, VirtualConsole;
try { ({ JSDOM, VirtualConsole } = require(require.resolve('jsdom', { paths: [wurzel] }))); }
catch (e) { console.log('jsdom fehlt — `npm install jsdom`. Test uebersprungen.'); process.exit(0); }

const datei = path.resolve(wurzel, process.argv[2] || 'praesentationen/thermodynamik.html');

// Sollwerte aus python3 (siehe Kopf)
const SOLL = {"t1_e_300": 100.0, "t1_v_300": 100.0, "t1_e_dopp": 195.433333, "t1_v_dopp": 139.797473, "t1_e_600": 200.0, "t1_v_600": 141.421356, "t1_vN2": 516.839188, "t1_dopp_C": 313.15, "t3_T1": 77.15, "t3_T2": 310.15, "t3_d": 233.0, "t4_A20": 1.07322, "t4_B150": 0.929489, "t4_Am100": 0.633901, "t4_achse": -273.15, "w1_dl": 43.2, "w1_l": 120.0432, "w1_rel": 0.036, "w1_fuge": 56.8, "w1b_dl": 285.6, "w1c_dl": -1.72, "w1c_fuge": 101.72, "w2_dV": 11.0, "w2_h": 11.0, "w2_rho": 97.847358, "w2_stahl": 0.36, "w2b_dV": 12.6, "w2b_rho": 98.755678, "w3_rho1": 999.937, "w3_V1": 1000.063004, "w3_fehlt1": 0.063, "w3_rho20": 998.208, "w3_V20": 1001.795217, "w3_sommer0": 8.0, "w3_winter6": 2.0, "w4_p": 5.865427, "w4_p2": 0.380607, "w4_nR": 1.023367, "w5_isochor": 1.955142, "w5_pT": 3.411223, "w5_isobar": 1.77196, "w5_VT": 10.233669, "w5_isotherm": 3.0, "w5_fak": 1.955142, "q1_t": 160.0, "q1_Q": 80.0, "q1_th": 100.0, "q1_d": 80.0, "q1w_t": 300.0, "q1w_Q": 600.0, "q1w_th": 91.736011, "q1w_d": 71.736011, "q1e_t": 140.94, "q1e_Q": 70.47, "q1e_th": 78.0, "q1e_d": 58.0, "q1f_t": 1.8, "q1f_Q": 3.6, "q2_tm": 26.800518, "q2_Q": 28.439767, "q2_d1": -63.199482, "q2_d2": 6.800518, "q2w_tm": 96.190476, "q2w_Q": 31.862857, "q2a_tm": 22.033591, "q2a_Q": 17.008951, "q3a_th": 53.23649, "q3a_et": 2, "q3a_t": 59.8633, "q3a_ant": 13.273241, "q3b_th": 0.0, "q3b_et": 1, "q3b_t": 22.0549, "q3b_ant": 10.600819, "q3c_th": 100.0, "q3c_et": 3, "q3c_t": 945.21, "q3c_ant": 71.603136, "q3d_th": 149.996683, "q3d_et": 4, "q3d_t": 945.21, "q3d_ant": 3.189767, "q5_0": -18.567657, "q5_78": 14.918532, "q5_100": 29.601133, "q5_d78": 33.48619, "q5_d100": 48.168791, "e1": [85.2, 72.42, 12.78, 346.341463], "e1b": [1000.0, 1000.0, 0.0, 4782.400765], "e1c": [8.5, 2.55, 5.95, 12.195122], "e2": [8.804286, 4.402143, 77.28379], "e2b": [4.226875, 2.113437, 52.68372], "e2c": [15.1575, 7.57875, 86.805212], "e3_pv": [11.415525, 1.0, 222.222], "e3_kkw": [89.041096, 78.0, 17333.3], "e3_bio": [74.200913, 3.25, 722.222]};
const AUFGABEN = {"f1": [["-196.15", 2], ["-218.15", 2], ["295.15", 3], ["0.261", 1]], "f2": [["0.0756", 1], ["0.1512", 1], ["0.1176", 1]], "f3": [["3.513", 3], ["3.940", 2], ["2.927", 1], ["329.2", 1], ["56", 1], ["8.3", 1]], "f4": [["441\\,619", 3], ["506\\,000", 2], ["0.873", 1], ["200.7", 1], ["3\\,\\mathrm{min}\\ 21", 1]], "f5": [["360", 4], ["20\\,910", 3], ["30.39", 2], ["259\\,060", 1]], "f6": [["1701", 1], ["15\\,030", 1], ["16\\,731", 2], ["31\\,365", 2], ["10.14", 1], ["21.7", 1]], "f7": [["1408.5", 2], ["1677", 1], ["15\\,000", 3], ["4286", 2], ["10\\,714", 1]]};     // [Zahl, wie oft sie in den Lösungsschritten steht]

let befunde = 0, pruefungen = 0;
const F = (ok, text) => { pruefungen++; if (!ok) { befunde++; console.log('  [FEHLER] ' + text); } };

(async () => {
  const html = fs.readFileSync(datei, 'utf8').replace(/<script src="[^"]*"><\/script>/g, '');   // MathJax nicht laden
  const vc = new VirtualConsole();
  vc.on('jsdomError', e => F(false, 'Laufzeitfehler: ' + String(e.message || e).split('\n')[0]));
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'http://localhost/praesentationen/thermodynamik.html',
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

  const T = w.THK;
  F(!!T, 'Rechenkern window.THK fehlt'); if (!T) { process.exit(1); }

  // Temperatur und Teilchenbewegung: 300 K, «doppelt so warm wie 20 °C», 600 K
  nah('t1w1', 300); nah('t1w3', SOLL.t1_e_300); nah('t1w4', SOLL.t1_v_300);
  klick('t1c'); nah('t1w2', SOLL.t1_dopp_C); nah('t1w3', SOLL.t1_e_dopp); nah('t1w4', SOLL.t1_v_dopp);
  stelle('t1T', 600); nah('t1w3', SOLL.t1_e_600); nah('t1w4', SOLL.t1_v_600);
  F(Math.abs(T.vN2(300) - SOLL.t1_vN2) < 0.5, `vN2(300 K) = ${T.vN2(300)}, python3 ${SOLL.t1_vN2}`);
  // Aggregatzustände
  gleich('t2w2', 'flüssig'); nah('t2w1', 293.15, 5);
  stelle('t2T', -40); gleich('t2w2', 'fest'); stelle('t2T', 140); gleich('t2w2', 'gasförmig');
  stelle('t2s', 'stickstoff', 'change'); stelle('t2T', -200); gleich('t2w2', 'flüssig'); nah('t2w3', -210); nah('t2w4', -196);
  stelle('t2s', 'eisen', 'change'); stelle('t2T', 2000); gleich('t2w2', 'flüssig');
  stelle('t2s', 'hg', 'change'); stelle('t2T', 20); gleich('t2w2', 'flüssig');
  // Celsius und Kelvin
  stelle('t3a', -196); stelle('t3b', 37); nah('t3w1', SOLL.t3_T1, 4); nah('t3w2', SOLL.t3_T2, 5); nah('t3w3', SOLL.t3_d); nah('t3w4', SOLL.t3_d);
  // Absoluter Nullpunkt: Gas A bei 20 °C und −100 °C, Gas B bei 150 °C, Verlängerung der Geraden
  nah('t4w3', SOLL.t4_A20); nah('t4w2', 293.15, 5);
  klick('t4r'); stelle('t4T', -100); nah('t4w3', SOLL.t4_Am100, 2);
  stelle('t4g', 'B', 'change'); klick('t4r'); stelle('t4T', -100); klick('t4m'); stelle('t4T', 150); klick('t4m'); nah('t4w3', SOLL.t4_B150, 2);
  klick('t4v'); nah('t4w4', SOLL.t4_achse, 5);
  F(Math.abs(T.achse(-100, T.isochor(1, 0, -100), 150, T.isochor(1, 0, 150)) - SOLL.t4_achse) < 1e-6, 'achse(): Gas A trifft p = 0 nicht bei −273.15 °C');
  // Längenausdehnung: Stahl 120 m +30 K; Aluminium 200 m +60 K (Fuge zu); Wolfram 10 m −40 K
  nah('w1w1', SOLL.w1_dl); nah('w1w2', SOLL.w1_l, 7); nah('w1w3', SOLL.w1_rel, 2); nah('w1w4', SOLL.w1_fuge);
  stelle('w1s', 'alu', 'change'); stelle('w1l', 200); stelle('w1T', 60); nah('w1w1', SOLL.w1b_dl); gleich('w1w4', 'zu');
  stelle('w1s', 'wolfram', 'change'); stelle('w1l', 10); stelle('w1T', -40); nah('w1w1', SOLL.w1c_dl); nah('w1w4', SOLL.w1c_fuge);
  // Volumenausdehnung: Ethanol 500 ml +20 K; Wasser 1000 ml +60 K
  nah('w2w1', SOLL.w2_dV); nah('w2w2', SOLL.w2_h); nah('w2w3', SOLL.w2_rho, 4); nah('w2w4', SOLL.w2_stahl);
  stelle('w2s', 'wasser', 'change'); stelle('w2V', 1000); stelle('w2T', 60); nah('w2w1', SOLL.w2b_dV); nah('w2w3', SOLL.w2b_rho, 4);
  // Anomalie: Paket 1 °C; 20 °C im Sommersee; 0 °C im Sommersee; 6 °C im Wintersee
  await ruhe(); nah('w3w1', SOLL.w3_rho1, 5); nah('w3w2', SOLL.w3_V1, 6); nah('w3w3', SOLL.w3_fehlt1, 1);
  stelle('w3T', 6); klick('w3l'); laufe('w3', 10); nah('w3w4', SOLL.w3_winter6, 2);
  stelle('w3T', 4); klick('w3l'); laufe('w3', 10); gleich('w3w4', 'am Grund');
  stelle('w3j', 'sommer', 'change'); stelle('w3T', 20); klick('w3l'); laufe('w3', 10); await ruhe(); nah('w3w1', SOLL.w3_rho20, 5); nah('w3w2', SOLL.w3_V20, 6); gleich('w3w4', 'ganz oben');
  stelle('w3T', 0); klick('w3l'); laufe('w3', 10); nah('w3w4', SOLL.w3_sommer0, 2);
  // Gasgesetz im Kolben
  nah('w4w1', 1.00); nah('w4w4', SOLL.w4_nR, 4);
  stelle('w4T', 300); stelle('w4V', 1); nah('w4w1', SOLL.w4_p); nah('w4w2', 573.15, 5); nah('w4w4', SOLL.w4_nR, 4);
  stelle('w4T', -50); stelle('w4V', 6); nah('w4w1', SOLL.w4_p2, 2); nah('w4w4', SOLL.w4_nR, 4);
  klick('w4r'); nah('w4w1', 1.00); nah('w4w3', 3.0, 2);
  // Drei Spezialfälle
  stelle('w5x', 1); nah('w5w1', SOLL.w5_isotherm); nah('w5w3', 293.15, 5);
  stelle('w5f', 'V', 'change'); stelle('w5x', 300); await ruhe(); nah('w5w1', SOLL.w5_isochor); nah('w5w2', 3.0); nah('w5w4', SOLL.w5_pT);
  F(text('w5st').indexOf(SOLL.w5_fak.toFixed(3)) >= 0, 'w5st: Faktor ' + SOLL.w5_fak.toFixed(3) + ' erwartet: ' + text('w5st'));
  stelle('w5f', 'p', 'change'); stelle('w5x', -100); await ruhe(); nah('w5w2', SOLL.w5_isobar); nah('w5w1', 1.00); nah('w5w4', SOLL.w5_VT, 4);
  // Wärme und Wärmekapazität: Öl 0.5 kg mit 500 W bis 100 °C; Wasser 2 kg mit 2000 W über 300 s
  nah('q1w3', 20.0);
  klick('q1h'); laufe('q1', 14); nah('q1w1', SOLL.q1_t); nah('q1w2', SOLL.q1_Q); nah('q1w3', SOLL.q1_th, 4); nah('q1w4', SOLL.q1_d);
  stelle('q1s', 'wasser', 'change'); stelle('q1m', 2); stelle('q1P', 2000); klick('q1h'); laufe('q1', 14);
  nah('q1w1', SOLL.q1w_t); nah('q1w2', SOLL.q1w_Q); nah('q1w3', SOLL.q1w_th); nah('q1w4', SOLL.q1w_d);
  // Ethanol siedet bei 78 °C: der Heizstab schaltet dort ab, nicht erst bei 100 °C; Eisen 0.1 kg mit 2000 W: Heizzeit unter 10 s mit einer Dezimale
  stelle('q1s', 'ethanol', 'change'); stelle('q1m', 0.5); stelle('q1P', 500); klick('q1h'); laufe('q1', 14);
  nah('q1w1', SOLL.q1e_t); nah('q1w2', SOLL.q1e_Q); nah('q1w3', SOLL.q1e_th); nah('q1w4', SOLL.q1e_d);
  stelle('q1s', 'eisen', 'change'); stelle('q1m', 0.1); stelle('q1P', 2000); klick('q1h'); laufe('q1', 2);
  nah('q1w1', SOLL.q1f_t, 2); nah('q1w2', SOLL.q1f_Q, 2); nah('q1w3', 100.0, 4);
  // Mischtemperatur
  nah('q2w1', SOLL.q2_tm); nah('q2w2', SOLL.q2_Q); nah('q2w3', SOLL.q2_d1); nah('q2w4', SOLL.q2_d2, 2);
  klick('q2x'); laufe('q2', 8); nah('q2w1', SOLL.q2_tm);
  stelle('q2k', 'wasser', 'change'); stelle('q2a', 2); stelle('q2b', 100); stelle('q2c', 0.1); nah('q2w1', SOLL.q2w_tm); nah('q2w2', SOLL.q2w_Q);
  stelle('q2k', 'alu', 'change'); stelle('q2a', 0.5); stelle('q2b', 60); stelle('q2c', 2); nah('q2w1', SOLL.q2a_tm); nah('q2w2', SOLL.q2a_Q);
  // Heizkurve
  const ZUST = ['Eis', 'Eis + Wasser', 'Wasser', 'Wasser + Dampf', 'Dampf'];
  nah('q3w1', SOLL.q3a_th); gleich('q3w2', ZUST[SOLL.q3a_et]); nah('q3w3', SOLL.q3a_t); nah('q3w4', SOLL.q3a_ant);
  stelle('q3Q', 70); F(zahl(text('q3w1')) === 0, 'q3w1: 0.0 °C beim Schmelzen erwartet: ' + text('q3w1')); gleich('q3w2', ZUST[SOLL.q3b_et]); nah('q3w3', SOLL.q3b_t); nah('q3w4', SOLL.q3b_ant);
  stelle('q3m', 0.5); stelle('q3Q', 600); nah('q3w1', SOLL.q3c_th); gleich('q3w2', ZUST[SOLL.q3c_et]); nah('q3w3', SOLL.q3c_t); nah('q3w4', SOLL.q3c_ant);
  stelle('q3m', 0.3); klick('q3r'); klick('q3h'); laufe('q3', 20); nah('q3w1', SOLL.q3d_th); gleich('q3w2', ZUST[SOLL.q3d_et]); nah('q3w3', SOLL.q3d_t); nah('q3w4', SOLL.q3d_ant, 2);
  // Drei Wege der Wärme
  gleich('q4w1', 'Leitung'); gleich('q4w3', 'nein'); gleich('q4w4', 'wird warm');
  klick('q4v'); gleich('q4w4', 'bleibt kalt');
  stelle('q4a', 'konvektion', 'change'); gleich('q4w3', 'ja'); gleich('q4w4', 'bleibt kalt');
  stelle('q4a', 'strahlung', 'change'); gleich('q4w3', 'kein Stoff'); gleich('q4w4', 'wird warm');
  klick('q4v'); stelle('q4a', 'konvektion', 'change'); gleich('q4w4', 'wird warm');
  // Treibhauseffekt
  nah('q5w1', SOLL.q5_78); nah('q5w2', SOLL.q5_d78); nah('q5w4', 39.0);
  klick('q5a'); nah('q5w1', SOLL.q5_0); stelle('q5e', 100); nah('q5w1', SOLL.q5_100); nah('q5w2', SOLL.q5_d100);
  klick('q5b'); nah('q5w1', SOLL.q5_78);
  // Heizwert und Wirkungsgrad
  [['e1', 'oel', 2, 85], ['e1b', 'gas', 20, 100], ['e1c', 'pellets', 0.5, 30]].forEach(z => {
    stelle('e1b', z[1], 'change'); stelle('e1m', z[2]); stelle('e1e', z[3]);
    nah('e1w1', SOLL[z[0]][0]); nah('e1w2', SOLL[z[0]][1]); if (SOLL[z[0]][2] > 0) nah('e1w3', SOLL[z[0]][2]); else F(zahl(text('e1w3')) === 0, 'e1w3: 0 erwartet'); nah('e1w4', SOLL[z[0]][3]);
  });
  // Wärmepumpe
  [['e2', 0, 35], ['e2b', -15, 65], ['e2c', 10, 30]].forEach(z => {
    stelle('e2a', z[1]); stelle('e2b', z[2]); nah('e2w1', SOLL[z[0]][0], 2); nah('e2w2', SOLL[z[0]][1], 2); nah('e2w3', SOLL[z[0]][1], 2); nah('e2w4', SOLL[z[0]][2], 2);
  });
  // Energiesysteme
  [['e3_pv', 'pv', 1, 1000], ['e3_kkw', 'kkw', 10, 7800], ['e3_bio', 'biogas', 0.5, 6500]].forEach(z => {
    stelle('e3a', z[1], 'change'); stelle('e3P', z[2]); nah('e3w1', z[3], 4); nah('e3w2', SOLL[z[0]][0], 2); nah('e3w3', SOLL[z[0]][1]); nah('e3w4', SOLL[z[0]][2]);
  });
  // Aufgaben: die nachgerechneten Zahlen stehen in den Lösungsschritten
  Object.keys(AUFGABEN).forEach(id => { const t = $(id) ? $(id).textContent : ''; F(!!$(id), 'Aufgabe ' + id + ' fehlt');
    AUFGABEN[id].forEach(z => { const n = t.split(z[0]).length - 1; F(n === z[1], `Aufgabe ${id}: «${z[0]}» (python3) steht ${n}-mal in der Lösung, erwartet ${z[1]}-mal`); }); });
  // jede Szene läuft eine Sekunde ohne Fehler
  Object.keys(K).forEach(n => { if (K[n] && K[n].schritt) { try { if (K[n].neu) K[n].neu(); laufe(n, 1); } catch (e) { F(false, 'Szene ' + n + ': ' + e.message); } } });

  await ruhe();
  // allgemein: Wertfelder
  d.querySelectorAll('.werte b, .regler output').forEach(b => {
    const t = b.textContent;
    F(!/NaN|undefined|Infinity/.test(t), `${b.id}: «${t}»`);
    F(!/\d,\d/.test(t), `${b.id}: Dezimalkomma «${t}»`);
    F(!/(m|s|h|°|%|Hz)\s*,\s*−?\d/.test(t), `${b.id}: Komma als Trennzeichen «${t}»`);
  });

  w.close();
  console.log(`Thermodynamik-Präsentation: ${pruefungen} Prüfungen, ${befunde ? befunde + ' Befund(e)' : 'keine Befunde'}`);
  process.exit(befunde ? 1 : 0);
})().catch(e => { console.log('[FEHLER] ' + e.stack); process.exit(1); });
