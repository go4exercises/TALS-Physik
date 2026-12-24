#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Selbsttest der Präsentation «Dynamik in bewegten Bildern»
   (praesentationen/dynamik.html).

   Lädt die Seite in jsdom, führt das Seitenskript aus und prüft die
   rechnenden Szenen von aussen (Muster verify_fluidstatik.js). Regler,
   Auswahllisten und Knöpfe werden eingestellt, Animationen über
   KIN.<szene>.schritt(dt) getrieben, gelesen werden die angezeigten Werte.
   Dazu der Rechenkern window.DYK direkt und die Zahlen der sieben
   «Typischen Aufgaben» im Folientext.

   Sollwerte aus python3, auf einem ANDEREN Weg als auf der Seite
   (24.12.2026): Federverlängerung und Normalkraft per Halbierung aus dem
   Kräftegleichgewicht, Fall mit Luftwiderstand per Runge-Kutta statt tanh,
   Grenzgeschwindigkeit per Halbierung, Gleitweg, Grundgesetz, Treffpunkt
   der zwei Personen, Liftfahrt und Rutschzeit per Zeitschritt, gekoppelte
   Körper aus der Energiebilanz, schiefe Ebene per Vektorprojektion,
   Zentripetalbeschleunigung als Differenzenquotient der
   Geschwindigkeitsvektoren, Kettenkarussell per Fixpunkt-Iteration und
   Pythagoras, Aufgabenzahlen mit decimal.ROUND_HALF_UP.

     node scripts/verify_dynamik.js [datei]  # Standard: praesentationen/dynamik.html
   Exit 1 bei einem Befund.
   ───────────────────────────────────────────────────────────── */
const fs = require('fs');
const path = require('path');
const wurzel = path.join(__dirname, '..');
let JSDOM, VirtualConsole;
try { ({ JSDOM, VirtualConsole } = require(require.resolve('jsdom', { paths: [wurzel] }))); }
catch (e) { console.log('jsdom fehlt — `npm install jsdom`. Test uebersprungen.'); process.exit(0); }

const datei = path.resolve(wurzel, process.argv[2] || 'praesentationen/dynamik.html');

// Sollwerte aus python3 (siehe Kopf)
const SOLL = {"k1_FG": 9.81, "k1_s_cm": 9.81, "k1_l_cm": 29.81, "k1p_s_cm": 2.4525, "k1p_FG": 19.62, "k1w_s_cm": 49.05, "k1w_l_cm": 69.05, "k2_FG": 98.1, "k2_FN": 158.1, "k2_kg": 16.1162, "k2z_FN": 38.1, "k2h_ges": 51.9, "k2h_a": 5.19, "k3_FN": 294.3, "k3_FH": 147.15, "k3_FGl": 88.29, "k3_a200": 3.72367, "k3_v2": 7.44733, "k3_a120": 1.057, "k3_v50": 0.0, "k4_spr": {"v": 48.9544, "s": 243.386, "FL": 584.753, "a": 2.01329, "vE": 54.9124, "frei": 313.92}, "k4_schirm": {"v": 4.81613, "s": 94.6838, "FL": 735.75, "a": 4.43833e-12, "vE": 4.81613, "frei": 1962.0}, "k4_tt": {"v": 8.74032, "s": 20.87, "FL": 0.0263592, "a": 0.0473229, "vE": 8.76148, "frei": 44.145}, "k4_stahl": {"v": 84.6414, "s": 1209.21, "FL": 2.47197, "a": 0.410867, "vE": 86.4716, "frei": 1962.0}, "k4_ball": {"v": 25.5943, "s": 85.3976, "FL": 3.79612, "a": 0.981807, "vE": 26.98, "frei": 122.625}, "n1_FR": 37.278, "n1_a": -1.962, "n1_s": 2.29358, "n1_t": 1.52906, "n1t_s": 3.18552, "n1t_t": 1.27421, "n1e_s": 22.9358, "n1e_t": 15.2906, "n2_a": 3.0, "n2_v": 6.0, "n2_s": 6.0, "n2b_v": 0.0, "n2b_s": 1.33333, "n2b_a": -1.5, "n2g_v": 2.0, "n2g_s": 8.0, "n2s_v": 0.0, "n2s_s": 0.0, "n3_a": 3.0, "n3_2F": 6.0, "n3_2m": 1.5, "n4_t": 1.92154, "n4_s1": 3.69234, "n4_s2": 2.30771, "n4_a1": 2.0, "n4_a2": 1.25, "n4x_t": 1.30931, "n4x_s1": 4.28576, "n4x_s2": 1.71431, "w1_an": {"FN": 791.7, "kg": 80.7034, "ges": 105.0}, "w1_gl": {"FN": 686.7, "kg": 70.0, "ges": 0.0}, "w1_br": {"FN": 581.7, "kg": 59.2966, "ges": -105.0}, "w1_ab": {"FN": 581.0, "kg": 59.2253, "ges": -400.0}, "w2": {"a": 1.962, "FS": 3.924, "t": 0.844723, "v": 1.65735, "FG2": 4.905}, "w2r": {"a": 3.4335, "FS": 12.753, "t": 0.638551, "v": 2.19246, "FG2": 19.62}, "w2m": {"a": 7.848, "FS": 3.924, "t": 0.422362, "v": 3.31469, "FG2": 19.62}, "w3": {"FH": 20.7294, "FN": 44.4544, "FR": 20.7294, "a": 0.0, "grenz": 26.5651}, "w3r": {"FH": 31.5287, "FN": 37.5745, "FR": 11.2723, "a": 4.05128, "grenz": 26.5651}, "w3f": {"FH": 169.914, "FN": 98.1, "FR": 0.0, "a": 8.49571, "grenz": 2.67414e-59}, "w3s": {"FH": 12.6951, "FN": 47.3787, "FR": 4.73787, "a": 1.59144, "grenz": 8.53077}, "w3r_t": 1.21697, "w3r_v": 4.93028, "c1_az": 7.5, "c1_Fz": 7500.0, "c1_FH": 7848.0, "c1_vmax": 55.2386, "c1_mumin": 0.764526, "c1n_Fz": 14700.0, "c1n_FH": 4905.0, "c1n_vmax": 43.6699, "c1e_Fz": 160000.0, "c1e_vmax": 15.946, "c2": {"grad": 34.4614, "r": 4.2634, "Fz": 403.95, "FS": 713.88, "v": 5.35755}, "c2s": {"grad": 61.3034, "r": 7.26305, "Fz": 1792.09, "FS": 2043.02, "v": 11.4088}, "c2l": {"grad": 6.04616, "r": 2.63198, "Fz": 20.7813, "FS": 197.297, "v": 1.65372}, "c2k": {"grad": 39.4411, "r": 3.27057, "Fz": 484.188, "FS": 762.16, "v": 5.1374}, "aufg": {"f1": ["49.05", "19.0", "13.2"], "f2": ["588.6", "294.3", "176.6", "143.4", "2.39"], "f3": ["1.2", "11.57", "80.4"], "f4": ["770.7", "78.56", "686.7", "581.7", "59.30"], "f5": ["441.5", "151.0", "414.8", "41.5", "2.43", "12.1"], "f6": ["2.5", "1500", "3500", "3500"], "f7": ["13.89", "4180", "21.7", "78", "6975", "12.8"]}, "w1f_1": [1.50002, 0.750023], "w1f_35": [3.0, 7.50001], "w1f_6": [1.5, 14.25], "w1f_7": [-1.95668e-16, 15.0]};
// Folie (ab 0 gezählt) je «Typische Aufgabe»
const AUFG = {f1: 5, f2: 6, f3: 11, f4: 15, f5: 16, f6: 17, f7: 20};

let befunde = 0, pruefungen = 0;
const F = (ok, text) => { pruefungen++; if (!ok) { befunde++; console.log('  [FEHLER] ' + text); } };

(async () => {
  const html = fs.readFileSync(datei, 'utf8').replace(/<script src="[^"]*"><\/script>/g, '');   // MathJax nicht laden
  const vc = new VirtualConsole();
  vc.on('jsdomError', e => F(false, 'Laufzeitfehler: ' + String(e.message || e).split('\n')[0]));
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'http://localhost/praesentationen/dynamik.html',
    beforeParse(w) {
      w.Math.random = () => 0.5;
      w.requestAnimationFrame = () => 0;        // Animationen treibt der Test selbst
      w.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
    },
  });
  const w = dom.window, d = w.document;
  await new Promise(r => w.addEventListener('load', r));
  await new Promise(r => setTimeout(r, 20));
  const K = w.KIN, DYK = w.DYK, $ = id => d.getElementById(id);
  F(!!K && !!DYK, 'KIN oder DYK fehlt');
  if (!K || !DYK) { console.log('Dynamik-Präsentation: Seite nicht lauffähig'); process.exit(1); }
  const text = id => ($(id) ? $(id).textContent : '');
  const zahl = (s, nr = 0) => { const m = String(s).replace(/−/g, '-').match(/-?\d+(\.\d+)?/g); return m ? +m[nr] : NaN; };
  // n signifikante Ziffern der Anzeige; stellen: Anzeige mit fester Zahl Nachkommastellen
  function nah(id, soll, n = 3, nr = 0, quelle, stellen) {
    const ist = zahl(quelle !== undefined ? quelle : text(id), nr);
    const tol = stellen !== undefined ? 0.5 * Math.pow(10, -stellen) * 1.02 + 1e-9
      : Math.abs(soll) < 1e-9 ? 1e-9 : 0.5 * Math.pow(10, Math.floor(Math.log10(Math.abs(soll))) - n + 1) * 1.02;
    F(Math.abs(ist - soll) <= tol, `${id}: angezeigt ${ist}, python3 ${soll}`);
  }
  const fest = (id, soll, stellen, nr = 0, quelle) => nah(id, soll, 0, nr, quelle, stellen);
  const kern = (name, ist, soll, rel = 2e-4) => F(Math.abs(ist - soll) <= Math.max(Math.abs(soll) * rel, 1e-9), `DYK.${name}: ${ist}, python3 ${soll}`);
  const stelle = (id, wert, ereignis = 'input') => { const e = $(id); e.value = String(wert); e.dispatchEvent(new w.Event(ereignis, { bubbles: true })); };
  const klick = id => $(id).click();
  const laufe = (szene, sek) => { K.aktiv = szene; for (let i = 0; i < Math.round(sek * 50); i++) K[szene].schritt(0.02); };
  const hat = (id, muster) => F(muster.test(text(id)), `${id}: «${text(id)}» passt nicht zu ${muster}`);

  // ── Federkraft: 100 N/m; 1.0 kg, dann zwei Federn 400 N/m mit 2.0 kg, dann eine weiche Feder
  nah('k1w1', SOLL.k1_FG); nah('k1w2', SOLL.k1_FG); nah('k1w3', SOLL.k1_s_cm); nah('k1w4', SOLL.k1_l_cm);
  klick('k1p'); stelle('k1D', 400); stelle('k1m', 2); laufe('k1', 3); nah('k1w2', SOLL.k1p_FG); nah('k1w3', SOLL.k1p_s_cm);
  klick('k1p'); stelle('k1D', 40); laufe('k1', 3); nah('k1w3', SOLL.k1w_s_cm); nah('k1w4', SOLL.k1w_l_cm);
  // ── Gewichtskraft und Normalkraft: 10 kg; Hand drückt 60 N, zieht 60 N, zieht 150 N
  stelle('k2h', 1, 'change'); stelle('k2F', 60); stelle('k2m', 10);
  nah('k2w1', SOLL.k2_FG); nah('k2w2', SOLL.k2_FN); fest('k2w3', SOLL.k2_kg, 1); nah('k2w4', 0);
  stelle('k2h', 2, 'change'); nah('k2w2', SOLL.k2z_FN); nah('k2w4', 0);
  stelle('k2F', 150); nah('k2w2', 0); nah('k2w4', SOLL.k2h_ges); nah('k2st', SOLL.k2h_a, 3, 0, text('k2st'));
  stelle('k2h', 0, 'change'); nah('k2w2', SOLL.k2_FG);
  // ── Reibung: Holz auf Holz, 30 kg; 100 N haftet, 200 N gleitet 2 s, 120 N gleitet weiter, 50 N bremst bis zum Stillstand
  stelle('k3u', 'holz', 'change'); stelle('k3m', 30); stelle('k3F', 100);
  nah('k3w1', SOLL.k3_FN); nah('k3w2', SOLL.k3_FH); nah('k3w3', 100); fest('k3w4', 0, 2);
  stelle('k3F', 200); nah('k3w3', SOLL.k3_FGl); fest('k3w4', SOLL.k3_a200, 2);
  laufe('k3', 2); const k3v = +(w.DYK && (text('k3svg').match(/Kiste: (\d+(\.\d+)?) m\/s/) || [])[1]);
  F(Math.abs(k3v - SOLL.k3_v2) <= 0.06, `k3: Geschwindigkeit nach 2 s angezeigt ${k3v}, python3 ${SOLL.k3_v2}`);
  stelle('k3F', 120); nah('k3w3', SOLL.k3_FGl); fest('k3w4', SOLL.k3_a120, 2); hat('k3st', /gleitet weiter/);
  stelle('k3F', 50); laufe('k3', 30); nah('k3w3', 50); fest('k3w4', 0, 2); hat('k3st', /haftet/);
  // ── Luftwiderstand: fünf Körper zu festen Zeiten
  [[0, 8, 'spr'], [1, 20, 'schirm'], [3, 3, 'tt'], [4, 20, 'stahl'], [2, 5, 'ball']].forEach(([nr, t, name]) => {
    const s = SOLL['k4_' + name];
    stelle('k4k', nr, 'change'); stelle('k4t', t);
    nah('k4w1', s.FL); fest('k4w2', s.a, 2); nah('k4w3', s.v); nah('k4w4', s.vE);
    nah('k4st', s.s, 3, 1, text('k4st')); nah('k4st', s.frei, 3, 2, text('k4st'));
  });
  // ── Trägheitsgesetz: Stein 19 kg
  stelle('n1u', '0.2', 'change'); stelle('n1v', 3);
  nah('n1w1', SOLL.n1_FR); fest('n1w2', SOLL.n1_a, 2); nah('n1w3', SOLL.n1_s); nah('n1w4', SOLL.n1_t);
  klick('n1s'); laufe('n1', 3); nah('n1st', SOLL.n1_s, 3, 0, text('n1st')); nah('n1st', SOLL.n1_t, 3, 1, text('n1st'));
  stelle('n1u', '0.4', 'change'); stelle('n1v', 5); nah('n1w3', SOLL.n1t_s); nah('n1w4', SOLL.n1t_t);
  stelle('n1u', '0.02', 'change'); stelle('n1v', 3); nah('n1w3', SOLL.n1e_s); nah('n1w4', SOLL.n1e_t);
  stelle('n1u', '0', 'change'); nah('n1w1', 0); hat('n1w3', /ohne Ende/);
  // ── Grundgesetz: 6 N auf 2 kg, 2 s lang; bremsen; gleichförmig; bleibt stehen
  stelle('n2F', 6); stelle('n2g', 0); stelle('n2m', 2); stelle('n2v', 0, 'change');
  klick('n2s'); laufe('n2', 2); nah('n2w1', 6, 2); fest('n2w2', SOLL.n2_a, 2); fest('n2w3', SOLL.n2_v, 2); fest('n2w4', SOLL.n2_s, 2);
  stelle('n2F', 1); stelle('n2g', 4); stelle('n2v', 2, 'change'); fest('n2w2', SOLL.n2b_a, 2);
  klick('n2s'); laufe('n2', 3); fest('n2w3', SOLL.n2b_v, 2); fest('n2w4', SOLL.n2b_s, 2);
  stelle('n2F', 3); stelle('n2g', 3); klick('n2s'); laufe('n2', 4); fest('n2w3', SOLL.n2g_v, 2); fest('n2w4', SOLL.n2g_s, 2);
  stelle('n2v', 0, 'change'); stelle('n2F', 2); stelle('n2g', 5); klick('n2s'); laufe('n2', 2); fest('n2w3', SOLL.n2s_v, 2); fest('n2w4', SOLL.n2s_s, 2); fest('n2w1', 0, 1);
  // ── Kraft, Masse, Beschleunigung im Diagramm
  stelle('n3F', 12); stelle('n3m', 4); fest('n3w1', SOLL.n3_a, 2); fest('n3w2', SOLL.n3_2F, 2); fest('n3w3', SOLL.n3_2m, 2); nah('n3w4', 12);
  // ── Wechselwirkung: 50 kg und 80 kg; 100 N; dann 40 kg und 100 kg; 200 N
  stelle('n4z', 1, 'change'); stelle('n4a', 50); stelle('n4b', 80); stelle('n4F', 100);
  nah('n4w1', 100); nah('n4w2', 100); fest('n4w3', SOLL.n4_a1, 2); fest('n4w4', SOLL.n4_a2, 2);
  klick('n4s'); laufe('n4', 4);
  nah('n4st', SOLL.n4_t, 3, 0, text('n4st')); nah('n4st', SOLL.n4_s1, 3, 2, text('n4st')); nah('n4st', SOLL.n4_s2, 3, 4, text('n4st'));
  stelle('n4z', 3, 'change'); stelle('n4a', 40); stelle('n4b', 100); stelle('n4F', 200); klick('n4s'); laufe('n4', 4);
  nah('n4st', SOLL.n4x_t, 3, 0, text('n4st')); nah('n4st', SOLL.n4x_s1, 3, 2, text('n4st')); nah('n4st', SOLL.n4x_s2, 3, 4, text('n4st'));
  // ── Lift: 70 kg; 1.5 m/s² nach oben: anfahren, gleichförmig, bremsen, oben; dann 100 kg; 4.0 m/s² nach unten
  stelle('w1m', 70); stelle('w1a', 1.5); klick('w1u');
  laufe('w1', 1); nah('w1w1', SOLL.w1_gl.FN); nah('w1w2', SOLL.w1_an.FN); nah('w1w3', SOLL.w1_an.ges); fest('w1w4', SOLL.w1_an.kg, 1); hat('w1w3', /↑/);
  laufe('w1', 2.5); nah('w1w2', SOLL.w1_gl.FN); nah('w1w3', 0); fest('w1w4', SOLL.w1_gl.kg, 1);
  laufe('w1', 2.5); nah('w1w2', SOLL.w1_br.FN); nah('w1w3', -SOLL.w1_br.ges); fest('w1w4', SOLL.w1_br.kg, 1); hat('w1w3', /↓/);
  laufe('w1', 2); nah('w1w2', SOLL.w1_gl.FN); fest('w1w4', 70, 1);
  stelle('w1m', 100); stelle('w1a', 4); klick('w1d'); laufe('w1', 1); nah('w1w2', SOLL.w1_ab.FN); nah('w1w3', -SOLL.w1_ab.ges); fest('w1w4', SOLL.w1_ab.kg, 1); hat('w1w3', /↓/);
  [['w1f_1', 1], ['w1f_35', 3.5], ['w1f_6', 6], ['w1f_7', 7]].forEach(([k, t]) => { const f = DYK.liftFahrt(t, 1.5); kern('liftFahrt(' + t + ').v', f.v, SOLL[k][0], 1e-3); kern('liftFahrt(' + t + ').s', f.s, SOLL[k][1], 1e-3); });
  // ── Gekoppelte Körper
  [[2, 0.5, 0, 'w2'], [2, 2, 0.3, 'w2r'], [0.5, 2, 0, 'w2m']].forEach(([m1, m2, mu, k]) => {
    const s = SOLL[k]; stelle('w2a', m1); stelle('w2b', m2); stelle('w2r', mu);
    fest('w2w1', s.a, 2); fest('w2w2', s.FS, 2); fest('w2w3', s.FG2, 2); fest('w2w4', s.t, 2);
    klick('w2s'); laufe('w2', 2); nah('w2st', s.v, 3, 2, text('w2st'));
  });
  stelle('w2a', 5); stelle('w2b', 2); stelle('w2r', 0.5); fest('w2w1', 0, 2); fest('w2w2', SOLL.w2r.FG2, 2); hat('w2st', /Haftreibung hält/);
  // ── Schiefe Ebene
  [[25, 'holz', 5, 'w3'], [40, 'holz', 5, 'w3r'], [60, 'frei', 20, 'w3f'], [15, 'schnee', 20, null]].forEach(([al, u, m, k]) => {
    stelle('w3u', u, 'change'); stelle('w3a', al); stelle('w3m', m);
    const s = k ? SOLL[k] : { FH: SOLL.w3s.FH * 4, FN: SOLL.w3s.FN * 4, FR: SOLL.w3s.FR * 4, a: SOLL.w3s.a };
    nah('w3w1', s.FH); nah('w3w2', s.FN); nah('w3w3', s.FR); fest('w3w4', s.a, 2);
  });
  stelle('w3u', 'holz', 'change'); stelle('w3a', 25); stelle('w3m', 5); nah('w3st', SOLL.w3.grenz, 3, 0, text('w3st')); hat('w3st', /haftet/);
  stelle('w3a', 40); klick('w3s'); laufe('w3', 3); nah('w3st', SOLL.w3r_t, 3, 1, text('w3st')); nah('w3st', SOLL.w3r_v, 3, 2, text('w3st'));
  stelle('w3a', 0); nah('w3w1', 0); fest('w3w4', 0, 2);
  // ── Kurvenfahrt
  stelle('c1f', '0.8', 'change'); stelle('c1v', 15); stelle('c1r', 30); stelle('c1m', 1000);
  fest('c1w1', SOLL.c1_az, 2); nah('c1w2', SOLL.c1_Fz, 4); nah('c1w3', SOLL.c1_FH, 4); nah('c1w4', SOLL.c1_vmax); nah('c1st', SOLL.c1_mumin, 2, 0, text('c1st')); hat('c1st', /reicht:/);
  stelle('c1f', '0.5', 'change'); stelle('c1v', 21); nah('c1w2', SOLL.c1n_Fz / 1000); hat('c1w2', /kN/); nah('c1w3', SOLL.c1n_FH, 4); nah('c1w4', SOLL.c1n_vmax); hat('c1st', /reicht nicht/);
  laufe('c1', 6);
  stelle('c1f', '0.1', 'change'); stelle('c1v', 40); stelle('c1r', 20); stelle('c1m', 2000); nah('c1w2', SOLL.c1e_Fz / 1000); nah('c1w4', SOLL.c1e_vmax);
  // ── Kettenkarussell
  [[5, 4, 60, 'c2'], [4, 6, 100, 'c2s'], [10, 6, 20, 'c2l'], [4, 2, 60, 'c2k']].forEach(([T, L, m, k]) => {
    const s = SOLL[k]; stelle('c2T', T); stelle('c2L', L); stelle('c2m', m); laufe('c2', 1);
    fest('c2w1', s.grad, 1); fest('c2w2', s.r, 2); nah('c2w3', s.Fz, s.Fz >= 1000 ? 4 : 3); nah('c2w4', s.FS, s.FS >= 1000 ? 4 : 3);
    nah('c2st', s.v, 2, 0, text('c2st'));
    const kk = DYK.karussell(T, L, 2.0, m); kern('karussell.grad', kk.grad, s.grad); kern('karussell.FS', kk.FS, s.FS);
  });
  // ── Rechenkern direkt
  kern('vend Springerin', DYK.vend(75, 0.4), SOLL.k4_spr.vE); kern('fallV', DYK.fallV(75, 0.4, 8), SOLL.k4_spr.v); kern('fallS', DYK.fallS(75, 0.4, 8), SOLL.k4_spr.s);
  kern('luft', DYK.luft(0.4, SOLL.k4_spr.v), SOLL.k4_spr.FL, 1e-3);
  kern('gleiten.s', DYK.gleiten(3, 0.2, 19).s, SOLL.n1_s); kern('zwei.t', DYK.zwei(100, 50, 80, 6).t, SOLL.n4_t); kern('zwei.s1', DYK.zwei(100, 50, 80, 6).s1, SOLL.n4_s1);
  kern('gekoppelt.FS', DYK.gekoppelt(2, 2, 0.3, 0.7).FS, SOLL.w2r.FS); kern('hang.a', DYK.hang(15, 0.15, 0.10, 5).a, SOLL.w3s.a); kern('hang.grenz', DYK.hang(15, 0.15, 0.10, 5).grenz, SOLL.w3s.grenz);
  kern('kurve.vmax', DYK.kurve(1000, 15, 30, 0.8).vmax * 3.6, SOLL.c1_vmax); kern('reibung.a', DYK.reibung(30, 0.5, 0.3, 200).a, SOLL.k3_a200, 1e-3);
  F(DYK.RHO === 1.22, 'DYK.RHO: ' + DYK.RHO); F(DYK.PAAR.holz[0] === 0.5 && DYK.PAAR.holz[1] === 0.3, 'DYK.PAAR.holz: ' + DYK.PAAR.holz);
  Object.keys(DYK.PAAR).forEach(k => F(DYK.PAAR[k][1] <= DYK.PAAR[k][0], `DYK.PAAR.${k}: Gleitreibungszahl grösser als Haftreibungszahl`));

  // ── Typische Aufgaben: Zahlen im Folientext
  const folien = [...d.querySelectorAll('section.folie')];
  F(folien.length === 22, 'Folienzahl ' + folien.length + ', erwartet 22');
  Object.keys(AUFG).forEach(k => {
    const t = folien[AUFG[k]] ? folien[AUFG[k]].textContent.replace(/\\,/g, ' ') : '';
    F(/Typische Aufgabe/.test(t), `${k}: Folie ${AUFG[k] + 1} ist keine «Typische Aufgabe»`);
    SOLL.aufg[k].forEach(z => F(new RegExp('(^|[^0-9.])' + z.replace('.', '\\.') + '(?![0-9]|\\.[0-9])').test(t), `${k} (Folie ${AUFG[k] + 1}): Zahl ${z} aus python3 steht nicht im Text`));
    F(folien[AUFG[k]].querySelectorAll('ol.schritte.zeig > li').length >= 5, `${k}: weniger als 5 Lösungsschritte`);
  });

  // ── allgemein: Wertfelder
  d.querySelectorAll('.werte b, .regler output, .status').forEach(b => {
    const t = b.textContent;
    F(!/NaN|undefined|Infinity/.test(t), `${b.id}: «${t}»`);
    F(!/\d,\d/.test(t), `${b.id}: Dezimalkomma «${t}»`);
    F(!/(m|s|h|°|%|N|kg)\s*,\s*−?\d/.test(t), `${b.id}: Komma als Trennzeichen «${t}»`);
  });
  F(!/ß/.test(html), 'ß im Quelltext');

  w.close();
  console.log(`Dynamik-Präsentation: ${pruefungen} Prüfungen, ${befunde ? befunde + ' Befund(e)' : 'keine Befunde'}`);
  process.exit(befunde ? 1 : 0);
})().catch(e => { console.log('[FEHLER] ' + e.stack); process.exit(1); });
