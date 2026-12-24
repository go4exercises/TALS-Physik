#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Selbsttest der Präsentation «Schwingungen und Wellen in bewegten Bildern»
   (praesentationen/wellen.html).

   Lädt die Seite in jsdom, führt das Seitenskript aus und prüft die
   rechnenden Szenen von aussen (Muster verify_fluidstatik.js). Regler,
   Auswahllisten und Knöpfe werden eingestellt, Animationen über
   KIN.<szene>.schritt(dt) getrieben, gelesen werden die angezeigten Werte
   und der Rechenkern window.WEK.

   Sollwerte aus python3, auf einem ANDEREN Weg als auf der Seite
   (24.12.2026): Schwingung als Oszillator in Zeitschritten mit gezählten
   Perioden, laufende Welle über komplexe Zeiger, Wege und Wellenlängen als
   Summe von Zeitschritten, Laufzeiten per Halbierung, Reflexion und
   Überlagerung mit einem Differenzenverfahren für das Seil (festes Ende:
   Auslenkung null, loses Ende: Steigung null) statt über das Spiegelbild,
   Knoten per Halbierung, Eigenfrequenzen der Saite per Halbierung auf die
   n-te Nullstelle, Licht und Photonen mit decimal, Treibhausbilanz durch
   Abzählen in Prozentschritten, Ergebnisse der Aufgaben mit decimal und
   ROUND_HALF_UP.

     node scripts/verify_wellen.js [datei]  # Standard: praesentationen/wellen.html
   Exit 1 bei einem Befund.
   ───────────────────────────────────────────────────────────── */
const fs = require('fs');
const path = require('path');
const wurzel = path.join(__dirname, '..');
let JSDOM, VirtualConsole;
try { ({ JSDOM, VirtualConsole } = require(require.resolve('jsdom', { paths: [wurzel] }))); }
catch (e) { console.log('jsdom fehlt — `npm install jsdom`. Test uebersprungen.'); process.exit(0); }

const datei = path.resolve(wurzel, process.argv[2] || 'praesentationen/wellen.html');

// Sollwerte aus python3 (siehe Kopf)
const SOLL = {"s1_f_05": 2.0, "s1_f_4": 0.25, "s1_y": -4.8541019674409, "s2_tviertel": 0.5000100000003592, "s2_ymax": 5.9999999977793, "s2_winkel": 288.0, "s2_y": -3.8042260657279594, "w1_front": 5.200000000002125, "w1_lauf": 3.4999999999999996, "w1_lam": 0.9999999999999225, "w1_lam_std": 3.9999999999995923, "kern_welle": [[3, 1, 2, 3, 0.75, 3.0], [5, 2, 4, 7, 5.32, -2.679133974894982], [4, 1.25, 2.5, 3, 0.7, 3.0820529711031575], [3, 2, 4, 8, 5.3, -2.4270509831248406], [1, 0.5, 0.25, 0.1, 1.3, 0.951056516295154]], "w3_lam_lang": 6.0000000000023705, "w3_berge_kurz": 24, "w3_lam_kurz": 0.24999999999998063, "w3_berge_std": 3, "w4_c": 2.0, "w4_y": -2.4270509831248406, "c1_lam_100": 3.3999999999967345, "c1_lam_1000": 0.3399999999991833, "c1_T_100_ms": 10.0, "c2_luft_1000": 2.941176470588235, "c2_luft_2000": 5.88235294117647, "c2_helium_1000": 1.020408163265306, "c2_helium_2000": 2.040816326530612, "c2_wasser_1000": 0.6666666666666665, "c2_wasser_2000": 1.333333333333333, "c2_eisen_1000": 0.19342359767891681, "c2_eisen_2000": 0.38684719535783363, "c3_t_500": 2.941176470588235, "c3_t_5": 0.02941176470588235, "c3_grenze": 17.0, "u1_fest": [[2.6, 6.0, 3.00000000000001], [2.6, 7.5, 0.0], [2.6, 5.0, 1.021405182655144e-14], [3.4, 6.0, 1.3766765505351941e-14], [3.4, 7.5, 2.8858192987669438], [3.4, 5.0, -4.440892098500626e-16], [4.6, 6.0, -3.000000000000008], [4.6, 7.5, 2.220446049250313e-15], [4.6, 5.0, 0.0], [5.0, 6.0, -1.2656542480726785e-14], [5.0, 7.5, -1.7763568394002505e-14], [5.0, 5.0, -2.560660171779822]], "u1_fest_end": 0.0, "u1_los": [[2.6, 6.0, 3.00000000000001], [2.6, 7.5, 0.0], [2.6, 8.0, 0.0], [2.6, 5.0, 1.021405182655144e-14], [3.4, 6.0, 1.3766765505351941e-14], [3.4, 7.5, 2.8858192987669438], [3.4, 8.0, 3.000000000000001], [3.4, 5.0, -4.440892098500626e-16], [3.6, 6.0, 1.1102230246251565e-14], [3.6, 7.5, 1.8519497029047418], [3.6, 8.0, 6.0000000000000435], [3.6, 5.0, 0.0], [4.6, 6.0, 3.0000000000000346], [4.6, 7.5, 7.061018436615996e-14], [4.6, 8.0, 7.815970093361102e-14], [4.6, 5.0, 0.0], [5.0, 6.0, 5.240252676230739e-14], [5.0, 7.5, 4.618527782440651e-14], [5.0, 8.0, 4.085620730620576e-14], [5.0, 5.0, 2.5606601717798414]], "u1_los_end": 6.0000000000000435, "u1_hinzurueck_2": 7.999999999999999, "u1_hinzurueck_4": 3.9999999999999996, "u2_p3": [[1.0, 4.0, 0.0], [1.0, 3.5, 0.9259748514523656], [1.0, 4.5, 0.925974851452356], [1.26, 4.0, 2.0729490168751505], [1.26, 3.5, 2.9953760005996957], [1.26, 4.5, 2.9953760005996632], [1.5, 4.0, 5.99999999999997], [1.5, 3.5, 1.8519497029047258], [1.5, 4.5, 1.8519497029047431], [2.0, 4.0, 3.064215547965432e-14], [2.0, 3.5, 0.9259748514523984], [2.0, 4.5, 0.9259748514524042]], "u2_m3": [[1.0, 4.0, 0.0], [1.0, 3.5, 0.9259748514523656], [1.0, 4.5, -0.925974851452356], [1.26, 4.0, 6.905066796125681e-15], [1.26, 3.5, 2.9953760005996957], [1.26, 4.5, -2.9953760005996632], [1.5, 4.0, 3.003933907175238e-14], [1.5, 3.5, 1.2878587085651816e-14], [1.5, 4.5, -1.7763568394002505e-14], [2.0, 4.0, -2.0935510269826096e-14], [2.0, 3.5, -0.9259748514523776], [2.0, 4.5, 0.9259748514523505]], "u2_m2": [[1.0, 4.0, 0.0], [1.0, 3.5, 0.9259748514523656], [1.0, 4.5, -0.6173165676349051], [1.26, 4.0, 0.3454915028125314], [1.26, 3.5, 2.9953760005996957], [1.26, 4.5, -1.9969173337331072], [1.5, 4.0, 1.0000000000000244], [1.5, 3.5, 0.3086582838174663], [1.5, 4.5, 0.30865828381745675], [2.0, 4.0, 2.398081733190338e-14], [2.0, 3.5, -0.617316567634892], [2.0, 4.5, 0.9259748514523813]], "u2_treff": 1.4999999999999998, "u3_kn_05": [0.9999999999998981, 2.9999999999996945, 4.99999999999949, 6.999999999999288], "u3_abst_05": 1.9999999999997964, "u3_bauch_05": 6.0, "u3_lam_05": 3.9999999999995923, "u3_kn_10": [0.49999999999995315, 1.4999999999998592, 2.4999999999997655, 3.4999999999996723, 4.499999999999579, 5.499999999999485, 6.499999999999391, 7.499999999999297], "u3_abst_10": 0.9999999999999061, "u3_bauch_10": 6.0, "u3_lam_10": 1.9999999999998124, "u3_kn_025": [2.000000000002008, 6.000000000006025], "u3_abst_025": 4.000000000004017, "u3_bauch_025": 6.0, "u3_lam_025": 8.000000000008033, "u4_a": [1500.0, 0.3333333333333333, 5], "u4_b": [750.0, 0.26666666666666666, 2], "u4_c": [330.0, 1.3, 0], "u4_d": [660.0, 0.65, 1], "e1_ny_licht_s": 0.021014009339559707, "e1_ny_schall_s": 18529.41176470588, "e1_erde_licht_s": 0.133422281521014, "e1_erde_schall_s": 117647.05882352941, "e1_mond_licht_s": 1.2821881254169447, "e1_mond_schall_s": 1130588.2352941176, "e1_sonne_licht_s": 498.9993328885924, "e1_sonne_schall_s": 440000000.0, "e2_ukw": [3.1557894736842105, 95000000.0, 3.9292759051186016e-07], "e2_gamma": [1e-12, 2.998e+20, 1239996.754057428], "e2_rot": [7e-07, 428285714285714.3, 1.7714239343677547], "e2_mw": [0.1223673469387755, 2450000000.0, 1.0133395755305867e-05], "e2_km": [1000.0, 299800.0, 1.2399967540574283e-09], "e3_gruen": [563335345608210.1, 532.1874480933168], "e3_rot": [386839722306067.0, 774.9979712858926], "e3_violett": [785768185934198.6, 381.537462786901], "e4_0": [240.0, 0.0], "e4_40": [144.0, 96.0], "e4_90": [24.0, 216.0]};
const AUFG = {"8": ["2.5", "0.40", "2.4", "18.75", "19"], "12": ["1530", "1.5", "5.1\\cdot 10^{-6}", "306", "310"], "13": ["0.7727", "0.77", "3.409", "3.4", "120"], "18": ["1.30", "429", "660", "990", "437.8", "440"], "23": ["3.169", "3.17", "0.1224", "12.2", "499.0", "8.317", "8.3"], "24": ["5.635\\cdot 10^{14}", "5.64\\cdot 10^{14}", "3.734\\cdot 10^{-19}", "3.73\\cdot 10^{-19}", "2.331", "2.33", "2.678\\cdot 10^{15}", "2.7\\cdot 10^{15}"]};

let befunde = 0, pruefungen = 0;
const F = (ok, text) => { pruefungen++; if (!ok) { befunde++; console.log('  [FEHLER] ' + text); } };

(async () => {
  const roh = fs.readFileSync(datei, 'utf8');
  const html = roh.replace(/<script src="[^"]*"><\/script>/g, '');   // MathJax nicht laden
  const vc = new VirtualConsole();
  vc.on('jsdomError', e => F(false, 'Laufzeitfehler: ' + String(e.message || e).split('\n')[0]));
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'http://localhost/praesentationen/wellen.html',
    beforeParse(w) {
      w.Math.random = () => 0.5;
      w.requestAnimationFrame = () => 0;        // Animationen treibt der Test selbst
      w.matchMedia = () => ({ matches: false, addEventListener() {}, removeEventListener() {} });
    },
  });
  const w = dom.window, d = w.document;
  await new Promise(r => w.addEventListener('load', r));
  await new Promise(r => setTimeout(r, 20));
  const K = w.KIN, W = w.WEK, $ = id => d.getElementById(id);
  F(!!W, 'Rechenkern window.WEK fehlt'); if (!W) { console.log('Abbruch.'); process.exit(1); }
  const text = id => ($(id) ? $(id).textContent : '');
  // Zahl aus einem Wertfeld; Zehnerpotenzen stehen in jsdom als TeX-Quelltext («5.63\cdot 10^{14}»)
  const zahl = (s, nr = 0) => {
    const t = String(s).replace(/−/g, '-').replace(/(\d) (\d{3})/g, '$1$2').replace(/(-?\d+(?:\.\d+)?)\\cdot 10\^\{(-?\d+)\}/g, (m, a, b) => a + 'e' + b);
    const m = t.match(/-?\d+(\.\d+)?(e-?\d+)?/g); return m ? +m[nr] : NaN;
  };
  function nah(id, soll, n = 3, nr = 0, quelle, tolAbs) {
    const ist = zahl(quelle !== undefined ? quelle : text(id), nr);
    const tol = tolAbs !== undefined ? tolAbs : soll === 0 ? 1e-9 : 0.5 * Math.pow(10, Math.floor(Math.log10(Math.abs(soll))) - n + 1) * 1.02;
    F(Math.abs(ist - soll) <= tol, `${id}: angezeigt ${ist}, python3 ${soll}`);
  }
  const kern = (name, ist, soll, tol = 1e-6) => F(Math.abs(ist - soll) <= tol * Math.max(1, Math.abs(soll)), `WEK.${name}: ${ist}, python3 ${soll}`);
  const stelle = (id, wert, ereignis = 'input') => { const e = $(id); e.value = String(wert); e.dispatchEvent(new w.Event(ereignis, { bubbles: true })); };
  const klick = id => $(id).click();
  const ruhe = () => new Promise(r => setTimeout(r, 0));     // setzeTeX schreibt über eine Promise-Kette
  const laufe = (szene, sek) => { K.aktiv = szene; for (let i = 0; i < Math.round(sek * 50); i++) K[szene].schritt(0.02); };
  const gleich = (id, soll) => F(text(id).trim() === soll, `${id}: angezeigt «${text(id)}», erwartet «${soll}»`);
  const einheit = (id, re) => F(re.test(text(id)), `${id}: Einheit ${re} erwartet: «${text(id)}»`);

  // ── Schwingung: Periode, Frequenz, Auslenkung
  K.s1.neu(); laufe('s1', 1.3); nah('s1w4', SOLL.s1_y, 2); nah('s1w2', 0.5, 3);
  stelle('s1T', 0.5); stelle('s1A', 10); nah('s1w2', SOLL.s1_f_05); nah('s1w3', 10, 3);
  stelle('s1T', 4); nah('s1w2', SOLL.s1_f_4); einheit('s1w2', /Hz/);
  // ── Zeigerbild: Viertelperiode, Winkel und Auslenkung
  K.s2.neu(); klick('s2v'); nah('s2w1', SOLL.s2_tviertel, 2); nah('s2w2', 90, 3); nah('s2w3', SOLL.s2_ymax, 2); nah('s2w4', 2, 3);
  klick('s2h'); K.s2.neu(); stelle('s2f', 0.8); stelle('s2A', 4); laufe('s2', 1.0); nah('s2w2', SOLL.s2_winkel, 3); nah('s2w3', SOLL.s2_y, 2); nah('s2w4', 1.25, 3);
  kern('winkel', W.winkel(1.0, 1.25), SOLL.s2_winkel); kern('schwing', W.schwing(4, 1.25, 1.0), SOLL.s2_y, 1e-4);
  // ── Kern: laufende Welle an fünf Stellen, dazu ihre Eigenschaften
  SOLL.kern_welle.forEach(([A, T, lam, s, t, y]) => kern(`welle(${A}, ${T}, ${lam}, ${s}, ${t})`, W.welle(A, T, lam, s, t), y));
  kern('welle: um eine Wellenlänge versetzt', W.welle(3, 1, 2, 0.7 + 2, 0.4), W.welle(3, 1, 2, 0.7, 0.4));
  kern('welle: um eine Periode später', W.welle(3, 1, 2, 0.7, 1.4), W.welle(3, 1, 2, 0.7, 0.4));
  kern('welle: wandert mit c = λ/T', W.welle(3, 1, 2, 0.7 + 2 * 0.13, 0.4 + 0.13), W.welle(3, 1, 2, 0.7, 0.4));
  kern('welleFront vor der Front', W.welleFront(5, 2, 4, 7, 3.4), 0); kern('welleFront hinter der Front', W.welleFront(5, 2, 4, 7, 5.32), SOLL.kern_welle[1][5]);
  // ── Von der Schwingung zur Welle
  K.w1.neu(); laufe('w1', 2.6); nah('w1w2', SOLL.w1_front); nah('w1w4', SOLL.w1_lam_std);
  stelle('w1s', 7); nah('w1w3', SOLL.w1_lauf); stelle('w1f', 2); nah('w1w4', SOLL.w1_lam);
  // ── Querwelle und Längswelle: Auslenkung des roten Teilchens bei s = 3 m
  K.w2.neu(); nah('w2w1', 2.5, 3); nah('w2w2', 1.25, 3); nah('w2w3', 2.0, 2);
  laufe('w2', 0.7); nah('w2w4', SOLL.kern_welle[2][5], 2);
  // ── Wellengleichung
  K.w3.neu(); nah('w3w1', 2, 3); nah('w3w4', SOLL.w3_berge_std, 2);
  stelle('w3c', 3); stelle('w3f', 0.5); nah('w3w1', SOLL.w3_lam_lang); nah('w3w2', 2, 3); nah('w3w3', 3, 3);
  stelle('w3c', 0.5); stelle('w3f', 2); nah('w3w1', SOLL.w3_lam_kurz); nah('w3w4', SOLL.w3_berge_kurz, 3); nah('w3w3', 0.5, 2);
  // ── Momentbild und Zeitverlauf
  K.w4.neu(); stelle('w4l', 4); stelle('w4T', 2); stelle('w4s', 8); nah('w4w3', SOLL.w4_c);
  K.w4.neu(); laufe('w4', 5.3); nah('w4w4', SOLL.w4_y, 2);
  { const v = text('w4w4'); klick('w4h'); laufe('w4', 1); F(text('w4w4') === v, 'w4: «Anhalten» hält die Welle nicht an'); klick('w4h'); laufe('w4', 0.3); F(text('w4w4') !== v, 'w4: «Weiter» setzt die Welle nicht fort'); }
  // ── Schall: Tonhöhe und Lautstärke
  stelle('c1f', 100); nah('c1w2', SOLL.c1_T_100_ms); einheit('c1w2', /ms/); nah('c1w3', SOLL.c1_lam_100);
  stelle('c1f', 1000); nah('c1w3', SOLL.c1_lam_1000); nah('c1w2', 1, 3); stelle('c1p', 2); nah('c1w4', 2, 2);
  kern('SCHALL.luft', W.SCHALL.luft, SOLL.c1_lam_100 * 100, 1e-6);
  // ── Schallgeschwindigkeit: Laufzeiten über 1000 m und 2000 m
  const zeit = (id, sek) => { const t = text(id), z = zahl(t), f = /µs/.test(t) ? 1e-6 : /ms/.test(t) ? 1e-3 : /min/.test(t) ? 60 : /Tage/.test(t) ? 86400 : /Jahre/.test(t) ? 31557600 : /\dh|\sh/.test(t) ? 3600 : 1;
    F(Math.abs(z * f - sek) <= 0.0051 * sek, `${id}: angezeigt «${t}», python3 ${sek} s`); };
  K.c2.neu(); ['luft', 'helium', 'wasser', 'eisen'].forEach((m, i) => zeit('c2w' + (i + 1), SOLL['c2_' + m + '_1000']));
  klick('c2s'); laufe('c2', 3.2); F(/angekommen/.test(text('c2st')), 'c2st: nach 3.2 s sind nicht alle Signale angekommen: ' + text('c2st'));
  stelle('c2L', 2000); ['luft', 'helium', 'wasser', 'eisen'].forEach((m, i) => zeit('c2w' + (i + 1), SOLL['c2_' + m + '_2000']));
  // ── Echo
  K.c3.neu(); stelle('c3d', 500); nah('c3w1', 1000, 4); nah('c3w2', SOLL.c3_t_500); gleich('c3w4', 'ja');
  klick('c3s'); laufe('c3', 3.2); nah('c3w3', SOLL.c3_t_500); F(/getrennt/.test(text('c3st')), 'c3st: ' + text('c3st'));
  stelle('c3d', 5); nah('c3w2', SOLL.c3_t_5, 1, 0, undefined, 0.0051); gleich('c3w4', 'nein');
  stelle('c3d', 15); gleich('c3w4', SOLL.c3_grenze > 15 ? 'nein' : 'ja'); stelle('c3d', 20); gleich('c3w4', SOLL.c3_grenze <= 20 ? 'ja' : 'nein');
  kern('echo(17, 340)', W.echo(SOLL.c3_grenze, 340), 0.1);
  // ── Reflexion: Kern gegen das Differenzenverfahren, dann die Anzeige
  SOLL.u1_fest.forEach(([t, s, y]) => kern(`reflex fest (s = ${s}, t = ${t})`, W.reflex(3, 1.6, 2, 8, 0.8, true, s, t), y, 1e-6));
  SOLL.u1_los.forEach(([t, s, y]) => kern(`reflex lose (s = ${s}, t = ${t})`, W.reflex(3, 1.6, 2, 8, 0.8, false, s, t), y, 1e-6));
  K.u1.neu(); nah('u1w3', SOLL.u1_hinzurueck_2); gleich('u1w4', 'Tal');
  { let m = 0; K.aktiv = 'u1'; for (let i = 0; i < 300; i++) { K.u1.schritt(0.02); m = Math.max(m, Math.abs(zahl(text('u1w2')))); } nah('u1w2', SOLL.u1_fest_end, 2, 0, String(m), 0.05); }
  stelle('u1e', 'los', 'change'); gleich('u1w4', 'Berg');
  { let m = 0; K.aktiv = 'u1'; for (let i = 0; i < 300; i++) { K.u1.schritt(0.02); m = Math.max(m, Math.abs(zahl(text('u1w2')))); } nah('u1w2', SOLL.u1_los_end, 2, 0, String(m)); }
  stelle('u1c', 4); nah('u1w3', SOLL.u1_hinzurueck_4);
  // ── Überlagerung
  [['p3', 3], ['m3', -3], ['m2', -2]].forEach(([k, a2]) => SOLL['u2_' + k].forEach(([t, s, y]) => kern(`zwei (A2 = ${a2}, s = ${s}, t = ${t})`, W.zwei(3, a2, 1.6, 2, 1, 7, s, t), y, 1e-6)));
  K.u2.neu(); nah('u2w4', SOLL.u2_treff); klick('u2m'); nah('u2w1', SOLL.u2_treff); nah('u2w2', SOLL.u2_p3[6][2], 2); nah('u2w3', 6, 2);
  stelle('u2a', -3); klick('u2m'); nah('u2w2', 0, 2, 0, undefined, 0.05); nah('u2w3', 0, 2, 0, undefined, 0.05);
  stelle('u2a', -2); klick('u2m'); nah('u2w2', SOLL.u2_m2[6][2], 2); nah('u2w3', 1, 2);
  // ── Stehende Welle
  [['05', 0.5], ['10', 1], ['025', 0.25]].forEach(([k, f]) => {
    const lam = SOLL['u3_lam_' + k], kn = [...W.knoten(lam, 8)], soll = SOLL['u3_kn_' + k];
    F(kn.length === soll.length, `WEK.knoten(${lam}): ${kn.length} Knoten, python3 ${soll.length}`);
    soll.forEach((s, i) => kern(`knoten(${lam})[${i}]`, kn[i], s, 1e-5));
    soll.forEach(s => kern(`stehend am Knoten s = ${s}`, W.stehend(3, lam / 2, lam, s, 0.37), 0, 1e-5));
    K.u3.neu(); stelle('u3f', f); nah('u3w1', lam); nah('u3w2', SOLL['u3_abst_' + k]); nah('u3w3', SOLL['u3_bauch_' + k], 2); gleich('u3w4', 'steht');
  });
  K.u3.neu(); gleich('u3w4', 'steht'); klick('u3g'); gleich('u3w4', 'wandert'); nah('u3w3', 3, 2); klick('u3g'); gleich('u3w4', 'steht'); nah('u3w3', 6, 2);
  // ── Saite
  [['a', 6, 1.0, 500], ['b', 3, 0.4, 200], ['c', 1, 0.65, 429], ['d', 2, 0.65, 429]].forEach(([k, n, L, c]) => {
    const [f, lam, kn] = SOLL['u4_' + k], s = W.saite(n, L, c);
    kern(`saite(${n}, ${L}, ${c}).f`, s.f, f); kern(`saite(${n}, ${L}, ${c}).lam`, s.lam, lam);
    stelle('u4n', n); stelle('u4L', L); stelle('u4c', c); nah('u4w1', lam); nah('u4w2', f); nah('u4w3', f / n); nah('u4w4', kn, 2, 0, undefined, 0.01);
  });
  // ── Elektromagnetische Wellen: Laufzeiten
  K.e1.neu();
  [['ny', '6.3e6'], ['erde', '4.0e7'], ['mond', '3.844e8'], ['sonne', '1.496e11']].forEach(([k, v]) => {
    stelle('e1z', v, 'change'); F($('e1z').value === v, 'e1z: Strecke ' + v + ' fehlt in der Auswahlliste');
    zeit('e1w3', SOLL['e1_' + k + '_licht_s']); zeit('e1w4', SOLL['e1_' + k + '_schall_s']);
  });
  kern('C0', W.C0, 2.998e8); kern('H', W.H * 1e34, 6.626); kern('EV', W.EV * 1e19, 1.602);
  // ── Spektrum
  await ruhe();
  const spektrum = async (wahl, soll, bereich, lamRe) => {
    stelle('e2b', wahl, 'change'); F($('e2b').value === wahl, 'e2b: Beispiel ' + wahl + ' fehlt'); await ruhe(); await ruhe();
    gleich('e2w1', bereich); F(lamRe.test(text('e2w2')), `e2w2 (${wahl}): «${text('e2w2')}» passt nicht zu ${lamRe}`);
    const tf = text('e2w3'), f = zahl(tf) * (/kHz/.test(tf) ? 1e3 : /MHz/.test(tf) ? 1e6 : /GHz/.test(tf) ? 1e9 : 1);
    F(Math.abs(f - soll[1]) <= 0.0051 * soll[1], `e2w3 (${wahl}): «${tf}», python3 ${soll[1]} Hz`);
    const e = zahl(text('e2w4')), es = W.photon(soll[0]).eV;
    F(Math.abs(e - es) <= 0.0051 * es, `e2w4 (${wahl}): «${text('e2w4')}», Kern ${es} eV`);
    if (soll[2] > 0) kern(`photon(${soll[0]}).eV`, es, soll[2]);
  };
  await spektrum('f:95e6', SOLL.e2_ukw, 'Radiowellen', /^3\.16 m$/);
  await spektrum('l:1e-12', SOLL.e2_gamma, 'Gamma', /^1\.00 pm$/);
  await spektrum('l:700e-9', SOLL.e2_rot, 'sichtbar', /^700 nm$/);
  await spektrum('f:2.45e9', SOLL.e2_mw, 'Mikrowellen', /^12\.2 cm$|^122 mm$|^0\.122 m$/);
  [[1e-12, 'Gamma'], [5e-11, 'Röntgen'], [1e-7, 'Ultraviolett'], [379e-9, 'Ultraviolett'], [380e-9, 'sichtbar'], [780e-9, 'sichtbar'], [781e-9, 'Infrarot'], [1e-5, 'Infrarot'], [0.01, 'Mikrowellen'], [3, 'Radiowellen']]
    .forEach(([l, b]) => F(W.bereich(l) === b, `WEK.bereich(${l}) = ${W.bereich(l)}, erwartet ${b}`));
  // ── Emission
  const emission = async (e, soll, farbe) => {
    stelle('e3e', e); await ruhe(); await ruhe();
    nah('e3w1', e, 3); nah('e3w2', soll[0]); nah('e3w3', soll[1]); einheit('e3w3', /nm/); gleich('e3w4', farbe);
    kern(`lamVonEV(${e})`, W.lamVonEV(e) * 1e9, soll[1]);
  };
  await emission(2.33, SOLL.e3_gruen, 'grün'); await emission(1.6, SOLL.e3_rot, 'rot'); await emission(3.25, SOLL.e3_violett, 'violett');
  // ── Treibhauseffekt
  for (const g of [0, 40, 90]) {
    stelle('e4g', g); await ruhe(); await ruhe(); const [raus, zur] = SOLL['e4_' + g];
    nah('e4w1', 240, 3); nah('e4w2', g, 2, 0, undefined, 0.01); nah('e4w3', raus, 3, 0, undefined, 0.5); nah('e4w4', zur, 3, 0, undefined, 0.5);
    const R = W.treibhaus(g / 100); kern(`treibhaus(${g} %): Bilanz`, R.raus + R.zurueck, 240);
  }

  // ── Aufgaben: Zwischen- und Endergebnisse der Lösungen stehen so auf der Folie
  const folien = [...d.querySelectorAll('section.folie')];
  Object.keys(AUFG).forEach(nr => {
    const f = folien[+nr - 1], q = f ? f.innerHTML : '';
    F(!!f && /Typische Aufgabe/.test(q), `Folie ${nr}: keine Aufgabenfolie`);
    AUFG[nr].forEach(z => F(new RegExp('(^|[^0-9.])' + z.replace(/[\\^{}.]/g, '\\$&') + '([^0-9]|$)').test(q), `Folie ${nr}: Ergebnis ${z} (python3) steht nicht in der Lösung`));
  });

  await ruhe();
  // ── allgemein: Wertfelder
  d.querySelectorAll('.werte b, .regler output').forEach(b => {
    const t = b.textContent;
    F(t.trim() !== '', `${b.id}: leer`);
    F(!/NaN|undefined|Infinity/.test(t), `${b.id}: «${t}»`);
    F(!/\d,\d/.test(t), `${b.id}: Dezimalkomma «${t}»`);
    F(!/(m|s|h|°|%|Hz)\s*,\s*−?\d/.test(t), `${b.id}: Komma als Trennzeichen «${t}»`);
  });
  F(!/ß/.test(roh), 'ß in der Datei');
  F(!/\d\{,\}\d/.test(roh), 'Dezimalkomma in einer Formel');

  w.close();
  console.log(`Wellen-Präsentation: ${pruefungen} Prüfungen, ${befunde ? befunde + ' Befund(e)' : 'keine Befunde'}`);
  process.exit(befunde ? 1 : 0);
})().catch(e => { console.log('[FEHLER] ' + e.stack); process.exit(1); });
