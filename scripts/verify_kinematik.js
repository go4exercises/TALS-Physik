#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Selbsttest der Präsentation «Kinematik in bewegten Bildern»
   (praesentationen/kinematik.html, extern gebaut).

   Lädt die Seite in jsdom, führt das Seitenskript aus und prüft die
   rechnenden Szenen von aussen (die Seite bleibt unverändert, Physik-Muster
   wie verify_elektrolabor.js). Regler und Knöpfe werden eingestellt, die
   Animationen über KIN.<szene>.schritt(dt) bis zum Ende getrieben; gelesen
   werden die angezeigten Werte.

   Die Sollwerte kommen aus python3, auf einem ANDEREN Weg gerechnet als
   auf der Seite (30.11.2026): Würfe als Zeitschritt-Simulation (dt 1e-5 s),
   Treffzeiten und Einholen mit Halbierungsverfahren, grösster Abstand durch
   Abtasten, Arbeitsweg durch numerische Integration von v(t), Fluss als
   simulierte Überfahrt aus den Komponenten.

   Dazu allgemein: kein NaN/undefined, kein Dezimalkomma, kein Komma als
   Trennzeichen zwischen zwei Werten in den Wertfeldern.

     node scripts/verify_kinematik.js [datei]     # Standard: praesentationen/kinematik.html
   Exit 1 bei einem Befund.
   ───────────────────────────────────────────────────────────── */
const fs = require('fs');
const path = require('path');
const wurzel = path.join(__dirname, '..');
let JSDOM, VirtualConsole;
try { ({ JSDOM, VirtualConsole } = require(require.resolve('jsdom', { paths: [wurzel] }))); }
catch (e) { console.log('jsdom fehlt — `npm install jsdom`. Test uebersprungen.'); process.exit(0); }

const datei = path.resolve(wurzel, process.argv[2] || 'praesentationen/kinematik.html');

// Sollwerte aus python3 (siehe Kopf)
const SOLL = {
  g1_vq: 41.9653, g1_T: 943.636,
  g3k_t: 2.81818, g3k_s: 14.0909, g3u_t: 0.769231, g3u_s: 13.8462,
  g4_0_t: 30.0001, g4_0_drift: 30.0001, g4_0_v: 2.23607, g4_0_vq: 2, g4_g_t: 34.6411, g4_g_v: 1.73205,
  b3_R: 45, b3_D: 22.5, b3_sum: 67.5,
  b6_sR: 13.889, b6_sB: 12.0563, b6_sA: 25.9454, b6_rest: 4.05465, b6_auf20_kmh: 35.1112,
  b7b_tB: 4, b7b_sB: 40,
  b7e0_t: 15, b7e0_s: 225, b7e0_vkmh: 108, b7e0_dmax: 56.25,
  b7e50_t: 17.8078, b7e50_s: 317.116, b7e50_vkmh: 128.216, b7e50_dmax: 106.25,
  c2_tA: 3.36137, c2_vA: -17.975, c2_zm: 16.4679, c2_tS: 1.52905,
  c4_tF: 0.66972, c4_w: 16.743, c4_v: 25.8489, c4_phi: -14.7243, c4_netz: 0.175512, c4l_v0: 27.3099,
  c5_w: 22.9358, c5_zm: 5.73394, c5_vx: 10.6066, c5z2_best: 42.5,
  c1_d: 13.0321,
};

let befunde = 0, pruefungen = 0;
const F = (ok, text) => { pruefungen++; if (!ok) { befunde++; console.log('  [FEHLER] ' + text); } };

(async () => {
  const html = fs.readFileSync(datei, 'utf8').replace(/<script src="[^"]*"><\/script>/g, '');   // MathJax nicht laden
  const vc = new VirtualConsole();
  vc.on('jsdomError', e => F(false, 'Laufzeitfehler: ' + String(e.message || e).split('\n')[0]));
  let uhr = 0;
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'http://localhost/praesentationen/kinematik.html',
    beforeParse(w) {
      w.performance.now = () => uhr;            // eigene Uhr für den Reaktionstest
      w.Math.random = () => 0.5;                // feste Wartezeit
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
  // angezeigt mit n signifikanten Stellen: Abweichung höchstens eine halbe letzte Stelle
  function nah(id, soll, n = 3, nr = 0, quelle) {
    const ist = zahl(quelle !== undefined ? quelle : text(id), nr);
    const tol = soll === 0 ? 1e-6 : 0.5 * Math.pow(10, Math.floor(Math.log10(Math.abs(soll))) - n + 1) * 1.02;
    F(Math.abs(ist - soll) <= tol, `${id}: angezeigt ${ist}, python3 ${soll}`);
  }
  const stelle = (id, wert, ereignis = 'input') => { const e = $(id); e.value = String(wert); e.dispatchEvent(new w.Event(ereignis, { bubbles: true })); };
  const klick = id => $(id).click();
  const ruhe = () => new Promise(r => setTimeout(r, 0));     // setzeTeX schreibt über eine Promise-Kette
  const laufe = (szene, dauer, dt = 0.02) => { for (let t = 0; t < dauer; t += dt) K[szene].schritt(dt); };

  // G1 Arbeitsweg: ganze Fahrt abspielen
  klick('g1s'); laufe('g1', 20);
  nah('g1w4', SOLL.g1_vq); nah('g1w1', SOLL.g1_T, 3); nah('g1w2', 11, 4);

  // G3 Kreuzen (Voreinstellung) und Überholen
  nah('g3w1', SOLL.g3k_t); nah('g3w2', SOLL.g3k_s);
  stelle('g3m', 'u', 'change');
  nah('g3w1', SOLL.g3u_t); nah('g3w2', SOLL.g3u_s);

  // G4 Fluss: senkrecht steuern, dann genau gegenüber
  nah('g4w2', SOLL.g4_0_t); nah('g4w3', SOLL.g4_0_drift); nah('g4w1', SOLL.g4_0_v); nah('g4w4', SOLL.g4_0_vq);
  klick('g4g');
  nah('g4w2', SOLL.g4_g_t); nah('g4w1', SOLL.g4_g_v); F(zahl(text('g4w3')) < 0.05, 'g4w3: genau gegenüber, Abdrift nicht null');

  // B3 Fläche (Voreinstellung v0 15, a 5, t 3)
  nah('b3w1', SOLL.b3_R); nah('b3w2', SOLL.b3_D); nah('b3w3', SOLL.b3_sum); nah('b3w4', SOLL.b3_sum);

  // B6 Anhalteweg: reicht bei 30 m, Aufprall bei 20 m
  nah('b6w1', SOLL.b6_sR); nah('b6w2', SOLL.b6_sB); nah('b6w3', SOLL.b6_sA); nah('b6w4', SOLL.b6_rest, 2);
  stelle('b6d', 20);
  F(/Aufprall/.test(text('b6w4')), 'b6w4: bei 20 m Abstand kein Aufprall gemeldet'); nah('b6w4', SOLL.b6_auf20_kmh, 2);

  // B7 Scheitel (Voreinstellung 72 km/h, 5 m/s²) und Einholen
  const b7 = () => d.getElementById('b7w').textContent;
  nah('b7w', SOLL.b7b_tB, 3, 0, b7()); nah('b7w', SOLL.b7b_sB, 3, 1, b7());
  stelle('b7m', 'e', 'change'); await ruhe();
  nah('b7w', SOLL.b7e0_t, 3, 0, b7()); nah('b7w', SOLL.b7e0_s, 3, 1, b7()); nah('b7w', SOLL.b7e0_vkmh, 3, 2, b7()); nah('b7w', SOLL.b7e0_dmax, 3, 3, b7());
  stelle('b7c', 50); await ruhe();
  nah('b7w', SOLL.b7e50_t, 3, 0, b7()); nah('b7w', SOLL.b7e50_s, 3, 1, b7()); nah('b7w', SOLL.b7e50_vkmh, 3, 2, b7()); nah('b7w', SOLL.b7e50_dmax, 3, 3, b7());

  // C1 Reaktionstest: Lineal nach 0.163 s gefangen
  K.aktiv = 'c1'; klick('c1b'); uhr += 1000 + 0.5 * 3000; K.c1.schritt(); uhr += 163; klick('c1f');
  nah('c1w1', SOLL.c1_d); nah('c1w2', 0.163);

  // C2 senkrechter Wurf (Voreinstellung 5 m, 15 m/s), bis zum Aufprall
  nah('c2w1', SOLL.c2_tS); nah('c2w2', SOLL.c2_zm); nah('c2w3', SOLL.c2_tA); nah('c2w4', SOLL.c2_vA);
  klick('c2s'); laufe('c2', 1.0);
  F(!/v_z/.test(text('c2st')) || /\\\(/.test(text('c2st')), 'c2st: «v_z» roh im Status');
  laufe('c2', 4);
  F(/Aufprall/.test(text('c2st')), 'c2st: kein Aufprall am Ende');

  // C4 Aufschlag (Voreinstellung 2.20 m, 25 m/s), dann genau auf die Servicelinie
  nah('c4w1', SOLL.c4_tF); nah('c4w2', SOLL.c4_w); nah('c4w3', SOLL.c4_netz, 2);
  nah('c4w4', SOLL.c4_v, 3, 0); nah('c4w4', SOLL.c4_phi, 3, 1);
  F(/; /.test(text('c4w4')) && !/, /.test(text('c4w4')), 'c4w4: Strichpunkt als Trennzeichen erwartet');
  klick('c4l'); nah('c4w2', 18.29, 3); F(Math.abs(+$('c4v').value - SOLL.c4l_v0) < 0.06, 'c4l: Regler ' + $('c4v').value + ', python3 ' + SOLL.c4l_v0);

  // C5 schiefer Wurf (Voreinstellung 15 m/s, 45°, Boden), dann Abwurfhöhe 2 m
  nah('c5w1', SOLL.c5_vx); nah('c5w2', SOLL.c5_vx); nah('c5w3', SOLL.c5_zm); nah('c5w4', SOLL.c5_w);
  F(/45\.0°/.test(text('c5st')), 'c5st: grösste Weite vom Boden nicht bei 45°');
  stelle('c5z', 2);
  const best = zahl(text('c5st').split('unter')[1]); F(Math.abs(best - SOLL.c5z2_best) <= 0.5, `c5st: bester Winkel ${best}°, python3 ${SOLL.c5z2_best}°`);

  // allgemein: Wertfelder
  d.querySelectorAll('.werte b, .regler output').forEach(b => {
    const t = b.textContent;
    F(!/NaN|undefined|Infinity/.test(t), `${b.id}: «${t}»`);
    F(!/\d,\d/.test(t), `${b.id}: Dezimalkomma «${t}»`);
    F(!/(m|s|h|°|%)\s*,\s*−?\d/.test(t), `${b.id}: Komma als Trennzeichen «${t}»`);
  });

  w.close();
  console.log(`Kinematik-Präsentation: ${pruefungen} Prüfungen, ${befunde ? befunde + ' Befund(e)' : 'keine Befunde'}`);
  process.exit(befunde ? 1 : 0);
})().catch(e => { console.log('[FEHLER] ' + e.stack); process.exit(1); });
