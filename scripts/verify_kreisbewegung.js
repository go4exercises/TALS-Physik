#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Selbsttest der Präsentation «Kreisbewegungen in bewegten Bildern»
   (praesentationen/kreisbewegung.html, extern gebaut).

   Lädt die Seite in jsdom, führt das Seitenskript aus und prüft die
   rechnenden Szenen von aussen (Muster verify_kinematik.js). Regler und
   Knöpfe werden eingestellt, Animationen über KIN.<szene>.schritt(dt)
   getrieben, gelesen werden die angezeigten Werte.

   Sollwerte aus python3, auf einem ANDEREN Weg als auf der Seite
   (30.11.2026): Bogen und Umfang als Polygonsumme (200 000 Sehnen), Winkel
   in 10 s aufsummiert, |Δv|/Δt aus der Differenz zweier Vektoren,
   Absturzpunkt der ISS-Szene analytisch aus der Kepler-Ellipse (die Seite
   integriert numerisch mit Runge-Kutta in 5-s-Schritten; darum dort 1 %
   Toleranz).

     node scripts/verify_kreisbewegung.js [datei]  # Standard: praesentationen/kreisbewegung.html
   Exit 1 bei einem Befund.
   ───────────────────────────────────────────────────────────── */
const fs = require('fs');
const path = require('path');
const wurzel = path.join(__dirname, '..');
let JSDOM, VirtualConsole;
try { ({ JSDOM, VirtualConsole } = require(require.resolve('jsdom', { paths: [wurzel] }))); }
catch (e) { console.log('jsdom fehlt — `npm install jsdom`. Test uebersprungen.'); process.exit(0); }

const datei = path.resolve(wurzel, process.argv[2] || 'praesentationen/kreisbewegung.html');

// Sollwerte aus python3 (siehe Kopf)
const SOLL = {
  k1_vmin: 120.009, k1_f: 6.36667, k1_T: 0.157068, k1_U_cm: 31.4159, k1_n6: 636.667,
  k2_b: 6.28319, k2_w: 2.0944, k2_grad1rad: 57.2958,
  k3_om: 2.0944, k3_10s: 20.944, k3_T: 3,
  d1_vi: 2.51327, d1_va: 5.02655, d1_om: 1.25664,
  k4_T: 1.5708, k4_om: 4,
  d2_mess: 3.99998, d2_aZ: 4,
  k5_5_v: 5, k5_5_om: 5, k5_2_v: 12.5, k5_2_om: 2,
  k6_vk_kms: 7.67457, k6_T_min: 92.3769, k6_absturz_km: 1381.35,
};

let befunde = 0, pruefungen = 0;
const F = (ok, text) => { pruefungen++; if (!ok) { befunde++; console.log('  [FEHLER] ' + text); } };

(async () => {
  const html = fs.readFileSync(datei, 'utf8').replace(/<script src="[^"]*"><\/script>/g, '');   // MathJax nicht laden
  const vc = new VirtualConsole();
  vc.on('jsdomError', e => F(false, 'Laufzeitfehler: ' + String(e.message || e).split('\n')[0]));
  const dom = new JSDOM(html, {
    runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, url: 'http://localhost/praesentationen/kreisbewegung.html',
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

  // K1 Drehbank (Voreinstellung d 10 cm, 382 U/min), dann nachgeführt auf 6 cm
  nah('k1w1', SOLL.k1_f); nah('k1w2', SOLL.k1_T); nah('k1w3', SOLL.k1_vmin, 3, 0); nah('k1w4', SOLL.k1_U_cm);
  klick('k1k'); stelle('k1d', 6);
  F(text('k1no') === Math.round(SOLL.k1_n6) + ' U/min', `k1no: ${text('k1no')}, python3 ${Math.round(SOLL.k1_n6)} U/min`);
  nah('k1w3', SOLL.k1_vmin, 3, 0);

  // K2 Bogenmass (120°, r 3 m), dann 1 rad
  nah('k2w1', SOLL.k2_b); nah('k2w3', SOLL.k2_w);
  klick('k2e'); nah('k2w4', SOLL.k2_grad1rad); nah('k2w3', 1, 3);

  // K3 Winkelgeschwindigkeit (20 U/min), 10 s abspielen
  nah('k3w2', SOLL.k3_T); nah('k3w3', SOLL.k3_om);
  klick('k3s'); for (let t = 0; t < 10.5; t += 0.02) K.k3.schritt(0.02);
  nah('k3w4', SOLL.k3_10s);

  // D1 Karussell (12 U/min, aussen 4 m, innen 2 m)
  nah('d1w1', 5); nah('d1w3', SOLL.d1_om); nah('d1w4', SOLL.d1_vi, 3, 0); nah('d1w4', SOLL.d1_va, 3, 1);
  F(!/,/.test(text('d1w4')), 'd1w4: Komma als Trennzeichen');

  // K4 Schnur (4 m/s, 1 m)
  nah('k4w1', SOLL.k4_T); nah('k4w2', SOLL.k4_om);

  // D2 Herleitung (8 m/s, 16 m), Δt auf das Minimum 0.02 s
  stelle('d2t', 0);
  nah('d2w1', SOLL.d2_mess); nah('d2w2', SOLL.d2_aZ);

  // K5 Diagramme (r 5 m, v 5 m/s, ω 1 rad/s), dann r 2 m
  nah('k5w1', SOLL.k5_5_v); nah('k5w2', SOLL.k5_5_om);
  stelle('k5r', 2); nah('k5w1', SOLL.k5_2_v); nah('k5w2', SOLL.k5_2_om);

  // K6 ISS: Kreisbahn einmal herum, dann 4 km/s (Absturz)
  nah('k6w2', SOLL.k6_vk_kms); nah('k6w3', SOLL.k6_T_min);
  K.aktiv = 'k6'; klick('k6k');
  for (let i = 0; i < 4000 && /fällt dauernd/.test(text('k6st')) || i === 0; i++) K.k6.schritt(0.05);
  F(/Kreisbahn/.test(text('k6st')), 'k6st: Kreisbahn nicht erkannt: ' + text('k6st'));
  nah('k6w4', SOLL.k6_T_min, 3, 0, undefined, 0.01);
  stelle('k6v', 4); klick('k6s');
  for (let i = 0; i < 4000 && (/fällt dauernd/.test(text('k6st')) || i === 0); i++) K.k6.schritt(0.05);
  F(/Aufschlag/.test(text('k6st')), 'k6st: kein Aufschlag bei 4 km/s: ' + text('k6st'));
  nah('k6st', SOLL.k6_absturz_km, 3, 0, text('k6st'), 0.01);

  await ruhe();
  // allgemein: Wertfelder
  d.querySelectorAll('.werte b, .regler output').forEach(b => {
    const t = b.textContent;
    F(!/NaN|undefined|Infinity/.test(t), `${b.id}: «${t}»`);
    F(!/\d,\d/.test(t), `${b.id}: Dezimalkomma «${t}»`);
    F(!/(m|s|h|°|%|Hz)\s*,\s*−?\d/.test(t), `${b.id}: Komma als Trennzeichen «${t}»`);
  });

  w.close();
  console.log(`Kreisbewegungs-Präsentation: ${pruefungen} Prüfungen, ${befunde ? befunde + ' Befund(e)' : 'keine Befunde'}`);
  process.exit(befunde ? 1 : 0);
})().catch(e => { console.log('[FEHLER] ' + e.stack); process.exit(1); });
