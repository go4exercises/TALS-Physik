#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Selbsttest der Präsentation «Energie in bewegten Bildern»
   (praesentationen/energie.html).

   Lädt die Seite in jsdom, führt das Seitenskript aus und prüft die
   rechnenden Szenen von aussen (Muster verify_fluidstatik.js). Regler,
   Auswahllisten und Knöpfe werden eingestellt, Animationen über
   KIN.<szene>.schritt(dt) getrieben, gelesen werden die angezeigten Werte.

   Sollwerte aus python3, auf einem ANDEREN Weg als auf der Seite
   (24.12.2026): Arbeit als Summe von 200 000 Wegstücken (Skalarprodukt statt
   Kosinus), Spannenergie als Summe F·ds, Bremsweg, Wurf, Federkanone und
   Schlitten als Zeitschritt-Simulation nach Newton statt aus der
   Energiebilanz, Achterbahn mit eigenem Integrator ohne Energiebilanz,
   Hubzeit durch Aufsummieren der Leistung, Geschwindigkeit am Berg und
   Gleichgewichtstemperatur der Erde per Halbierung, Wirkungsgradkette über
   die abgezogenen Verluste, Kilowattstunde Sekunde für Sekunde. Dazu die
   Zwischen- und Endergebnisse der sechs Aufgabenfolien als Text.

     node scripts/verify_energie.js [datei]  # Standard: praesentationen/energie.html
   Exit 1 bei einem Befund.
   ───────────────────────────────────────────────────────────── */
const fs = require('fs');
const path = require('path');
const wurzel = path.join(__dirname, '..');
let JSDOM, VirtualConsole;
try { ({ JSDOM, VirtualConsole } = require(require.resolve('jsdom', { paths: [wurzel] }))); }
catch (e) { console.log('jsdom fehlt — `npm install jsdom`. Test uebersprungen.'); process.exit(0); }

const datei = path.resolve(wurzel, process.argv[2] || 'praesentationen/energie.html');

// Sollwerte aus python3 (siehe Kopf)
const SOLL = {"w1_FG": 784.8000000000001, "w1_F": 235.44, "w1_W": 941.7600000000002, "w1_Ws": 941.76, "w1s_FG": 1962.0, "w1s_F": 1471.5, "w1s_W": 2943.0, "w1s_Ws": 2943.0, "w1f_FG": 98.10000000000001, "w1f_F": 6.13125, "w1f_W": 49.050000000000004, "w1f_Ws": 49.050000000000004, "w2_Fs": 69.2820323027551, "w2_Fq": 39.99999999999999, "w2_W": 415.6921938165306, "w2_p": 86.60254037844388, "w2a_Fs": 100.00000000000003, "w2a_Fq": 173.20508075688772, "w2a_W": 1000.0000000000003, "w2a_p": 50.000000000000014, "w2q_Fs": 1.2246467991473532e-14, "w2q_Fq": 200.0, "w2q_W": 1.2246467991473532e-13, "w2q_p": 6.123233995736766e-15, "e1_W": 2.943, "e1_FG": 490.5, "e1n_E": -5.886, "e1n_W": 1.9620000000000002, "e2_v": 13.88888888888889, "e2_E": 115.74074074004645, "e2_s": 14.467592592505815, "e2s_v": 33.333333333333336, "e2s_E": 1333.3333333034293, "e2s_s": 166.66666666292838, "e2l_v": 2.7777777777777777, "e2l_E": 3.086419753083459, "e2l_s": 0.3858024691354322, "e2_fak": 2.777777777777778, "e2s_fak": 16.0, "e3_F": 64.0, "e3_E": 2.56, "e3_E4": 10.24, "e3m_E": 20.0, "e3m_F": 200.0, "h1_EkTal": 98.09999983512539, "h1_EpWende": 98.10000018715387, "h1_xWende": 73.7498876542252, "h1r_EpWende": 114.72451902823464, "h1r_QWende": 32.42548160771954, "h1r_xWende": 77.64128999205532, "h1s_x": 23.718597950075406, "h1s_Ep": 0.053236766293910484, "h1s_Q": 147.09676309154756, "h1s_t": 53.88739999990109, "h1_E0": 98.1, "h2_90_v": 23.160310878874444, "h2_90_t": 3.5841295493408696, "h2_90_h": 27.33944954145626, "h2_45_v": 23.160310878814602, "h2_45_t": 3.0616945331017944, "h2_45_h": 23.669724770761594, "h2_0_v": 23.160310878743715, "h2_0_t": 2.0192751093890355, "h2_0_h": 20, "h2_-45_v": 23.16031087873582, "h2_-45_t": 1.331769686141838, "h2_-45_h": 20, "h2_-90_v": 23.16031087865999, "h2_-90_t": 1.1376463688792111, "h2_-90_h": 20, "h2m_v": 31.44201011363542, "h2m_t": 4.304195549721335, "h2m_h": 40.19367991811328, "h2_E": 134.10000000000002, "h3_v": 5.3869294606783065, "h3_h": 1.5289986549592514, "h3_E": 0.75, "h3m_v": 17.844618335111043, "h3m_h": 16.30971121282345, "h3m_E": 3.1999999999999997, "h3k_h": 0.02038649459981688, "h4_v": 9.334638887799876, "h4_s": 29.607754170710937, "h4_Q": 3.5316091617386514, "h4_E": 3.5316000000000005, "h4w_v": 12.736440010926543, "h4w_s": 82.67942359744487, "h4w_Q": 5.885997596666783, "h4w_E": 5.886, "h4k_v": 3.471851070096821, "h4k_s": 1.5359182070232245, "h4k_Q": 1.1772095142550918, "h4k_E": 1.1772, "l1_W": 58.86, "l1_tA": 5.885999999999621, "l1_vA": 2.0387359836902434, "l1_tB": 14.714999999979044, "l1x_W": 117.72, "l1x_tA": 11.771999999985903, "l1v_max": 3.397893306147273, "l1x_tB": 117.72000000278436, "l2_F": 62.003469763292586, "l2_v": 8.709190018905874, "l2_t": 11.502773285859602, "l2_a": 75.80780550303923, "l2s_F": 189.626381189484, "l2s_v": 4.746175054095852, "l2s_t": 8.522124947205224, "l2s_a": 92.08970824317356, "l2f_F": 38.52518737214581, "l2f_v": 23.36133998015831, "l2f_t": 6.425999200639362, "l2f_a": 61.0644333664028, "l3_kWh": 1.0, "l3_MJ": 3.6, "l3_h": 366.9724770642202, "l3l_kWh": 0.064, "l3l_kJ": 230.4, "l3l_h": 23.486238532110093, "l3a_kWh": 66.0, "l3a_MJ": 237.6, "l3a_km": 24.220183486238533, "l4_n": 612.0, "l4_v": 388.0, "l4_eta": 61.2, "l4_i": 2, "l4s_n": 64.0, "l4s_v": 936.0, "l4s_eta": 6.4, "l4s_i": 0, "s1_auf": 238.17499999999998, "s1_T": 14.91853235818337, "s1o_auf": 238.17499999999998, "s1o_T": -18.56765721445396, "s1x_auf": 306.225, "s1x_T": 49.232823800946676, "s1k_auf": 170.125, "s1k_T": -39.10666938207089, "s1m_bil": 7.809016393442647, "s1m_T": 17.329357855716296, "aufgaben": ["1177.2", "1059.5", "353.2", "1560", "500.5", "13.89", "135\\,031", "9.83", "540\\,123", "11.55", "12.53", "100\\,000", "400\\,000", "490\\,500", "240\\,000", "1\\,030\\,500", "96\\,000", "329\\,616\\,000", "91\\,560", "732.5", "36\\,624", "588\\,600", "503\\,253", "12\\,078", "85\\,347"]};

let befunde = 0, pruefungen = 0;
const F = (ok, text) => { pruefungen++; if (!ok) { befunde++; console.log('  [FEHLER] ' + text); } };

(async () => {
  const roh = fs.readFileSync(datei, 'utf8');
  const html = roh.replace(/<script src="[^"]*"><\/script>/g, '');   // MathJax nicht laden
  const vc = new VirtualConsole();
  vc.on('jsdomError', e => F(false, 'Laufzeitfehler: ' + String(e.message || e).split('\n')[0]));
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'http://localhost/praesentationen/energie.html',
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
    const tol = tolRel ? Math.abs(soll) * tolRel : soll === 0 ? 0.005 : 0.5 * Math.pow(10, Math.floor(Math.log10(Math.abs(soll))) - n + 1) * 1.02;
    F(Math.abs(ist - soll) <= tol, `${id}: angezeigt ${ist}, python3 ${soll}`);
  }
  const wert = (name, ist, soll, tolAbs) => F(Math.abs(ist - soll) <= tolAbs, `${name}: Seite ${ist}, python3 ${soll}`);
  const stelle = (id, wert, ereignis = 'input') => { const e = $(id); e.value = String(wert); e.dispatchEvent(new w.Event(ereignis, { bubbles: true })); };
  const klick = id => $(id).click();
  const ruhe = () => new Promise(r => setTimeout(r, 0));     // setzeTeX schreibt über eine Promise-Kette
  const laufe = (szene, sek) => { K.aktiv = szene; for (let i = 0; i < sek * 50; i++) K[szene].schritt(0.02); };
  const bis = (szene, sek, fertig) => { K.aktiv = szene; for (let i = 0; i < sek * 50; i++) { K[szene].schritt(0.02); if (fertig()) return true; } return false; };
  const gleich = (id, soll) => F(text(id).trim() === soll, `${id}: angezeigt «${text(id)}», erwartet «${soll}»`);
  const einheit = (id, e) => F(text(id).trim().endsWith(e), `${id}: Einheit ${e} erwartet: «${text(id)}»`);

  F(!!w.ENK, 'Rechenkern window.ENK fehlt');
  F(d.querySelectorAll('section.folie').length === 23, 'Folienzahl: ' + d.querySelectorAll('section.folie').length + ' statt 23');

  // Goldene Regel: 80 kg, 1.2 m, Brett 4.0 m; dann steil und flach
  nah('w1w1', SOLL.w1_FG); nah('w1w2', SOLL.w1_F); nah('w1w3', SOLL.w1_W); nah('w1w4', SOLL.w1_Ws);
  stelle('w1m', 200); stelle('w1h', 1.5); stelle('w1l', 2); nah('w1w1', SOLL.w1s_FG, 4); nah('w1w2', SOLL.w1s_F, 4); nah('w1w3', SOLL.w1s_W, 4); nah('w1w4', SOLL.w1s_Ws, 4);
  stelle('w1m', 10); stelle('w1h', 0.5); stelle('w1l', 8); nah('w1w2', SOLL.w1f_F); nah('w1w3', SOLL.w1f_W); nah('w1w4', SOLL.w1f_Ws);
  klick('w1s'); laufe('w1', 8); nah('w1w3', SOLL.w1f_W); nah('w1w4', SOLL.w1f_Ws);
  // Arbeit unter einem Winkel: 80 N, 6 m, 30°; 200 N, 10 m, 60°; 90°
  nah('w2w1', SOLL.w2_Fs); nah('w2w2', SOLL.w2_Fq); nah('w2w3', SOLL.w2_W); nah('w2w4', SOLL.w2_p);
  stelle('w2F', 200); stelle('w2s', 10); stelle('w2a', 60); nah('w2w1', SOLL.w2a_Fs); nah('w2w2', SOLL.w2a_Fq); nah('w2w3', SOLL.w2a_W, 4); nah('w2w4', SOLL.w2a_p);
  klick('w2z'); laufe('w2', 8); nah('w2w3', SOLL.w2a_W, 4);
  stelle('w2a', 90); nah('w2w1', 0); nah('w2w2', SOLL.w2q_Fq); nah('w2w3', 0); nah('w2w4', 0);
  // Energieformen: Kernkraftwerk und Auto bremst
  stelle('f1v', 5, 'change'); gleich('f1w1', 'Kernenergie'); gleich('f1w3', '3'); gleich('f1w4', 'Wärme');
  stelle('f1v', 1, 'change'); gleich('f1w1', 'kinetisch'); gleich('f1w2', 'thermisch'); gleich('f1w3', '1'); gleich('f1w4', 'keines');
  // Potentielle Energie: 50 kg auf 6 m; 100 kg auf 2 m mit Nullniveau 8 m
  nah('e1w1', SOLL.e1_FG); nah('e1w2', SOLL.e1_W); nah('e1w3', SOLL.e1_W); laufe('e1', 4);
  stelle('e1m', 100); stelle('e1h', 2); stelle('e1n', 8); laufe('e1', 6); nah('e1w2', SOLL.e1n_W); nah('e1w3', SOLL.e1n_E); einheit('e1w3', 'kJ');
  // Kinetische Energie: 1200 kg mit 50 km/h; 2400 kg mit 120 km/h; 800 kg mit 10 km/h
  nah('e2w1', SOLL.e2_v); nah('e2w2', SOLL.e2_E); nah('e2w3', SOLL.e2_s); nah('e2w4', SOLL.e2_fak);
  klick('e2b'); laufe('e2', 12); F(/steht nach 14\.5 m/.test(text('e2st')), 'e2st: «steht nach 14.5 m» erwartet: ' + text('e2st'));
  klick('e2r'); stelle('e2v', 120); stelle('e2m', 2400); nah('e2w1', SOLL.e2s_v); nah('e2w2', SOLL.e2s_E, 4); nah('e2w3', SOLL.e2s_s); nah('e2w4', SOLL.e2s_fak);
  stelle('e2v', 10); stelle('e2m', 800); nah('e2w1', SOLL.e2l_v); nah('e2w2', SOLL.e2l_E); nah('e2w3', SOLL.e2l_s);
  // Spannenergie: 800 N/m um 8 cm; 1000 N/m um 20 cm
  nah('e3w1', SOLL.e3_F); nah('e3w2', SOLL.e3_F / 2); nah('e3w3', SOLL.e3_E); nah('e3w4', SOLL.e3_E4);
  stelle('e3D', 1000); stelle('e3s', 20); nah('e3w1', SOLL.e3m_F); nah('e3w3', SOLL.e3m_E); nah('e3w4', 4 * SOLL.e3m_E);
  // Achterbahn ohne Reibung aus 20 m: im Tal alles Bewegungsenergie, Umkehr auf Starthöhe
  { const z = () => K.h1.zustand(), summe = () => zahl(text('h1w1')) + zahl(text('h1w2')) + zahl(text('h1w3'));
    nah('h1w1', SOLL.h1_E0); klick('h1s');
    F(bis('h1', 30, () => z().x >= 24), 'h1: Wagen erreicht das Tal nicht'); nah('h1w2', SOLL.h1_EkTal, 3, 0, undefined, 0.01); nah('h1w3', 0);
    wert('h1 Summe im Tal', summe(), SOLL.h1_E0, 0.3);
    F(bis('h1', 60, () => z().v <= 0), 'h1: Wagen kehrt nicht um'); nah('h1w1', SOLL.h1_EpWende, 3, 0, undefined, 0.01); wert('h1 Umkehrort', z().x, SOLL.h1_xWende, 0.5);
    // mit Reibung 300 N aus 30 m
    stelle('h1h', 30); stelle('h1r', 300); klick('h1s');
    F(bis('h1', 60, () => z().v < 0 || (z().v === 0 && z().t > 1)), 'h1 mit Reibung: Wagen kehrt nicht um');
    nah('h1w1', SOLL.h1r_EpWende, 3, 0, undefined, 0.01); nah('h1w3', SOLL.h1r_QWende, 3, 0, undefined, 0.02); wert('h1 Umkehrort mit Reibung', z().x, SOLL.h1r_xWende, 0.5);
    wert('h1 Summe mit Reibung', summe(), 500 * 9.81 * 30 / 1000, 0.6);
    // mit Reibung 400 N bis zum Stillstand
    stelle('h1r', 400); klick('h1s'); F(bis('h1', 300, () => z().ruht), 'h1: Wagen kommt mit 400 N Reibung nicht zur Ruhe');
    wert('h1 Ruheort', z().x, SOLL.h1s_x, 1.0); nah('h1w3', SOLL.h1s_Q, 3, 0, undefined, 0.01); nah('h1w2', 0); wert('h1 Zeit bis zur Ruhe', z().t, SOLL.h1s_t, 2.5); }
  // Wurf vom Turm: 20 m, 12 m/s, alle Richtungen; dann 30 m, 20 m/s, 45°
  [90, 45, 0, -45, -90].forEach(g => { stelle('h2w', g, 'change'); nah('h2w1', SOLL['h2_' + g + '_v']); nah('h2w2', SOLL['h2_' + g + '_t']); nah('h2w3', SOLL['h2_' + g + '_h']); nah('h2w4', SOLL.h2_E);
    klick('h2s'); laufe('h2', 6); F(new RegExp('Aufprall nach ' + SOLL['h2_' + g + '_t'].toFixed(2).replace('.', '\\.')).test(text('h2st')), `h2st (${g}°): Flugzeit ${SOLL['h2_' + g + '_t'].toFixed(2)} s erwartet: ` + text('h2st')); });
  stelle('h2v', 20); stelle('h2h', 30); stelle('h2w', 45, 'change'); nah('h2w1', SOLL.h2m_v); nah('h2w2', SOLL.h2m_t); nah('h2w3', SOLL.h2m_h);
  // Federkanone: 600 N/m, 5 cm, 50 g; dann 1000 N/m, 8 cm, 20 g
  { const z = () => K.h3.zustand(); let vAb = NaN;
    nah('h3w1', SOLL.h3_E); nah('h3w2', SOLL.h3_v); nah('h3w3', SOLL.h3_h); nah('h3w4', 4 * SOLL.h3_h);
    klick('h3a'); F(bis('h3', 20, () => z().y >= 0.05), 'h3: Kugel verlässt die Feder nicht'); vAb = z().v; wert('h3 Geschwindigkeit beim Verlassen', vAb, SOLL.h3_v, 0.05);
    F(bis('h3', 20, () => z().oben), 'h3: Kugel erreicht den höchsten Punkt nicht'); wert('h3 Steighöhe im Flug', z().y, SOLL.h3_h, 0.01);
    stelle('h3D', 1000); stelle('h3s', 8); stelle('h3m', 20); nah('h3w1', SOLL.h3m_E); nah('h3w2', SOLL.h3m_v); nah('h3w3', SOLL.h3m_h);
    klick('h3a'); F(bis('h3', 30, () => z().oben), 'h3: Kugel erreicht den höchsten Punkt nicht (gross)'); wert('h3 Steighöhe im Flug (gross)', z().y, SOLL.h3m_h, 0.1);
    // Randfall: schwächste Feder, kleinste Stauchung, schwerste Kugel — die Kugel muss die Feder noch verlassen (sonst gilt h = D·s²/(2·m·g) nicht)
    stelle('h3D', 100); stelle('h3s', 2); stelle('h3m', 9999); F(+$('h3m').value === 100, 'h3: grösste Kugelmasse ' + $('h3m').value + ' g statt 100 g');
    nah('h3w3', SOLL.h3k_h); klick('h3a'); F(bis('h3', 60, () => z().oben), 'h3: Kugel verlässt im Randfall die Feder nicht'); wert('h3 Steighöhe im Randfall', z().y, SOLL.h3k_h, 0.0005); }
  // Schlitten: 6 m und 0.15; 10 m und 0.10; 2 m und 0.40
  nah('h4w1', SOLL.h4_E); nah('h4w2', SOLL.h4_v); nah('h4w3', SOLL.h4_s); nah('h4w4', SOLL.h4_Q);
  klick('h4s'); laufe('h4', 20); F(/Schlitten steht: 3\.53 kJ/.test(text('h4svg')), 'h4: Schlussmeldung «Schlitten steht: 3.53 kJ» fehlt');
  stelle('h4h', 10); stelle('h4u', 0.1); nah('h4w2', SOLL.h4w_v); nah('h4w3', SOLL.h4w_s); nah('h4w4', SOLL.h4w_Q);
  stelle('h4h', 2); stelle('h4u', 0.4); nah('h4w1', SOLL.h4k_E); nah('h4w2', SOLL.h4k_v); nah('h4w3', SOLL.h4k_s);
  // Krane: 500 kg mit 10 kW und 4 kW; 1000 kg mit 20 kW und 1 kW
  nah('l1w1', SOLL.l1_W); nah('l1w2', SOLL.l1_tA); nah('l1w3', SOLL.l1_tB); nah('l1w4', SOLL.l1_vA);
  klick('l1s'); laufe('l1', 20); F(/oben nach 5\.89 s/.test(text('l1svg')) && /oben nach 14\.7 s/.test(text('l1svg')), 'l1: «oben nach 5.89 s» und «oben nach 14.7 s» erwartet');
  stelle('l1m', 1000); stelle('l1a', 10); stelle('l1b', 1); nah('l1w1', SOLL.l1x_W); nah('l1w2', SOLL.l1x_tA); nah('l1w3', SOLL.l1x_tB);
  // Reglerecke: leichteste Last am stärksten Kran — Hubgeschwindigkeit bleibt bei wenigen m/s
  stelle('l1m', 0); stelle('l1a', 9999); nah('l1w4', SOLL.l1v_max); F(zahl(text('l1w4')) < 4, 'l1: Hubgeschwindigkeit ' + text('l1w4') + ' in der Reglerecke zu gross');
  // Velo am Berg: 150 W, 6 %, 80 kg; 300 W, 15 %, 120 kg; 300 W, 3 %, 60 kg
  nah('l2w1', SOLL.l2_F); nah('l2w2', SOLL.l2_v); nah('l2w3', SOLL.l2_t); nah('l2w4', SOLL.l2_a);
  stelle('l2P', 250); stelle('l2p', 15); stelle('l2m', 120); nah('l2w1', SOLL.l2s_F); nah('l2w2', SOLL.l2s_v); nah('l2w3', SOLL.l2s_t); nah('l2w4', SOLL.l2s_a);
  stelle('l2P', 9999); stelle('l2p', 0); stelle('l2m', 0); nah('l2w1', SOLL.l2f_F); nah('l2w2', SOLL.l2f_v); nah('l2w3', SOLL.l2f_t); nah('l2w4', SOLL.l2f_a); F(zahl(text('l2w2')) <= 25, 'l2: ' + text('l2w2') + ' in der schnellsten Reglerecke, mehr als 25 km/h');
  // Kilowattstunde: Wasserkocher 0.5 h; LED 8 h; Ladestation 6 h
  nah('l3w2', SOLL.l3_kWh); nah('l3w3', SOLL.l3_MJ); einheit('l3w3', 'MJ'); nah('l3w4', SOLL.l3_h);
  stelle('l3g', 8, 'change'); stelle('l3t', 8); nah('l3w2', SOLL.l3l_kWh); nah('l3w3', SOLL.l3l_kJ); einheit('l3w3', 'kJ'); nah('l3w4', SOLL.l3l_h); einheit('l3w4', ' m');
  stelle('l3g', 11000, 'change'); stelle('l3t', 6); nah('l3w2', SOLL.l3a_kWh); nah('l3w3', SOLL.l3a_MJ); nah('l3w4', SOLL.l3a_km); einheit('l3w4', 'km');
  // Wirkungsgradkette: 85/90/80; 40/40/40; 100/100/100
  nah('l4w1', SOLL.l4_eta); nah('l4w2', SOLL.l4_n); nah('l4w3', SOLL.l4_v); gleich('l4w4', ['Motor', 'Getriebe', 'Seiltrommel'][SOLL.l4_i]);
  stelle('l4a', 40); stelle('l4b', 40); stelle('l4c', 40); nah('l4w1', SOLL.l4s_eta); nah('l4w2', SOLL.l4s_n); nah('l4w3', SOLL.l4s_v); gleich('l4w4', ['Motor', 'Getriebe', 'Seiltrommel'][SOLL.l4s_i]);
  stelle('l4a', 100); stelle('l4b', 100); stelle('l4c', 100); nah('l4w1', 100); nah('l4w2', 1000, 4); gleich('l4w4', 'keiner');
  // Energiebilanz der Erde: heute, ohne Treibhausgase, mehr Treibhausgase, Regler-Extreme
  { const T = () => K.s1.temperatur() - 273.15;
    klick('s1h'); laufe('s1', 60); nah('s1w1', SOLL.s1_auf); wert('s1 heute', T(), SOLL.s1_T, 0.05); nah('s1w4', SOLL.s1_T); nah('s1w3', 0, 3, 0, undefined, 0);
    klick('s1m'); nah('s1w3', SOLL.s1m_bil, 2); F(/erwärmt/.test(text('s1st')), 's1st: «erwärmt sich» erwartet: ' + text('s1st'));
    laufe('s1', 60); wert('s1 mehr Treibhausgase', T(), SOLL.s1m_T, 0.05); nah('s1w4', SOLL.s1m_T);
    klick('s1o'); F(/kühlt/.test(text('s1st')), 's1st: «kühlt ab» erwartet: ' + text('s1st')); laufe('s1', 60); wert('s1 ohne Treibhausgase', T(), SOLL.s1o_T, 0.05); nah('s1w4', SOLL.s1o_T); nah('s1w2', SOLL.s1o_auf);
    stelle('s1a', 0.1); stelle('s1e', 0.5); laufe('s1', 60); nah('s1w1', SOLL.s1x_auf); wert('s1 Albedo 0.10, ins All 0.50', T(), SOLL.s1x_T, 0.05);
    stelle('s1a', 0.5); stelle('s1e', 1); laufe('s1', 90); nah('s1w1', SOLL.s1k_auf); wert('s1 Albedo 0.50, ins All 1.00', T(), SOLL.s1k_T, 0.05); }

  // Aufgabenfolien: jede Zwischen- und Endzahl steht im Quelltext einer Aufgabenfolie
  const aufg = [...d.querySelectorAll('section.folie')].filter(s => s.querySelector('ol.schritte')).map(s => s.innerHTML).join('\n');
  F(d.querySelectorAll('section.folie ol.schritte').length === 6, 'Aufgabenfolien: ' + d.querySelectorAll('section.folie ol.schritte').length + ' statt 6');
  SOLL.aufgaben.forEach(z => F(aufg.includes(z), `Aufgaben: Zahl ${z} aus python3 steht auf keiner Aufgabenfolie`));

  await ruhe();
  // allgemein: Wertfelder
  d.querySelectorAll('.werte b, .regler output').forEach(b => {
    const t = b.textContent;
    F(!/NaN|undefined|Infinity/.test(t), `${b.id}: «${t}»`);
    F(!/\d,\d/.test(t), `${b.id}: Dezimalkomma «${t}»`);
    F(!/(m|s|h|°|%|Hz)\s*,\s*−?\d/.test(t), `${b.id}: Komma als Trennzeichen «${t}»`);
  });

  w.close();
  console.log(`Energie-Präsentation: ${pruefungen} Prüfungen, ${befunde ? befunde + ' Befund(e)' : 'keine Befunde'}`);
  process.exit(befunde ? 1 : 0);
})().catch(e => { console.log('[FEHLER] ' + e.stack); process.exit(1); });
