#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Automatische Tests fuer die Simulation Wetterballon
   (simulationen/wetterballon.html).

   Laedt die Seite in jsdom, fuehrt das Seitenskript aus und prueft das
   Modell von aussen (die Seite selbst bleibt unveraendert):
     - atmosphaere(h): Standardatmosphaere gegen die Tabellenwerte der ISA
       (0, 5, 11, 20, 30, 32, 47 km; in python3 aus den Formeln unabhaengig
       nachgerechnet), gegen abgelesene Zeilen der gedruckten Tabelle I der
       U.S. Standard Atmosphere 1976 und gegen eine eigene Rechnung im Test
       (Schichtformeln und numerische Integration von dp/dh = -rho g)
     - Troposphaere an die Bodenwerte angepasst (gleichmaessig bis 216.65 K
       auf 11 km), Stratosphaere unabhaengig von der Bodentemperatur;
       geopotentielle gegen geometrische Hoehe
     - belegte Richtwerte der Voreinstellung (Startdurchmesser, Platzhoehe
       gegen Herstellerangabe und Payerne)
     - Druck streng monoton fallend, Temperaturgradienten je Schicht,
       Kelvin-Umrechnung, Dichte aus der Normdichte
     - model(p): p V / T konstant entlang des ganzen Aufstiegs,
       V = V0 * p0/p * T/T0, Boyle-Anteil V_B = V0 * p0/p, V monoton,
       Platzhoehe konsistent mit dem Platzvolumen pi/6 d^3, Verdopplungshoehe,
       Werte auf 11 km, verdraengte Luftmasse und Tragkraft konstant,
       Abstieg (monoton, Landung am Startort mit 5 m/s), Zeitreihen,
       Hoehenprofil, Phasen
     - Kennwerte der vier Voreinstellungen gegen python3
     - Grenzfaelle (kein Platzen bis 47 km, Platzen am Boden), kein NaN,
       Zahlformat mit Dezimalpunkt

   Aufruf vom Repo-Root:  node scripts/verify_sim_wetterballon.js
   Exit 0 = alles gruen, Exit 1 = mindestens ein Fehler.
   ───────────────────────────────────────────────────────────── */

const fs = require('fs');
const path = require('path');

let JSDOM;
try {
  ({ JSDOM } = require('jsdom'));
} catch (e) {
  console.log('jsdom fehlt — `npm install jsdom`. Test uebersprungen.');
  process.exit(0);
}

const datei = path.join(__dirname, '..', 'simulationen', 'wetterballon.html');
if (!fs.existsSync(datei)) {
  console.error('[FEHLER] ' + datei + ' nicht gefunden');
  process.exit(1);
}

const html = fs.readFileSync(datei, 'utf8');
const dom = new JSDOM(html, { runScripts: 'outside-only', pretendToBeVisual: true });
const skripte = [...dom.window.document.querySelectorAll('script')]
  .filter(s => !s.src && s.textContent.indexOf('function model') !== -1);
if (!skripte.length) {
  console.error('[FEHLER] Seitenskript mit model() nicht gefunden');
  process.exit(1);
}
try {
  dom.window.eval(skripte[0].textContent + '\n;window.__wbModell = { model, atmosphaere, fnum, fP, fV, SZENARIEN, questions };');
} catch (e) {
  console.error('[FEHLER] Seitenskript laeuft nicht: ' + e.message);
  process.exit(1);
}
const { model, atmosphaere, fnum, fP, fV, SZENARIEN } = dom.window.__wbModell;

const fehler = []; let faelle = 0;
const F = (ok, was) => { faelle++; if (!ok) fehler.push(was); };
const rel = (a, b) => Math.abs(a - b) / Math.max(1e-12, Math.abs(b));
const t0 = Date.now();

/* ── unabhaengige Rechnung im Test ─────────────────────────── */
const G0 = 9.80665, RS = 287.053, TN = 273.15, PN = 1013.25, RHO_L = 1.293, RHO_HE = 0.179;
const LAY0 = [[11000, -0.0065], [20000, 0], [32000, 0.001], [47000, 0.0028]];
// Troposphaere: gleichmaessig von der Bodentemperatur auf 216.65 K in 11 km
const lay = b => [[11000, (216.65 - b.TB) / (11000 - b.hS)], LAY0[1], LAY0[2], LAY0[3]];
function ref(h, b) {            // geschlossene Schichtformeln
  let T = b.TB, p = b.pB, hb = b.hS; h = Math.min(47000, Math.max(b.hS, h));
  for (const [top, L] of lay(b)) {
    if (top <= hb) continue;
    const ho = Math.min(h, top), dh = ho - hb;
    if (L === 0) p *= Math.exp(-G0 * dh / (RS * T));
    else { const T2 = T + L * dh; p *= Math.pow(T2 / T, -G0 / (L * RS)); T = T2; }
    hb = ho; if (h <= top) break;
  }
  return { p, T };
}
function refT(h, b) {           // nur der Temperaturverlauf
  let T = b.TB, hb = b.hS;
  for (const [top, L] of lay(b)) { if (top <= hb) continue; const ho = Math.min(h, top); T += L * (ho - hb); hb = ho; if (h <= top) break; }
  return T;
}
function refNum(h, b) {         // Hydrostatik numerisch: dp/dh = -p g / (R T), Simpson
  const n = 4000, dh = (h - b.hS) / n; let s = 0;
  const f = x => G0 / (RS * refT(x, b));
  for (let i = 0; i <= n; i++) s += f(b.hS + i * dh) * (i === 0 || i === n ? 1 : i % 2 ? 4 : 2);
  return b.pB * Math.exp(-s * dh / 3);
}

/* ── 1. Standardatmosphaere gegen ISA-Tabellenwerte ────────── */
const ISA = { hS: 0, TB: 288.15, pB: 1013.25 };
// h in m; p in hPa; T in K — python3, unabhaengig aus den Formeln; 11, 20, 32, 47 km sind zugleich
// die bekannten Basiswerte der Norm (226.321, 54.7489, 8.68019, 1.10906 hPa)
const TAB = [[0, 1013.25, 288.15], [5000, 540.199, 255.65], [11000, 226.321, 216.65], [20000, 54.7488, 216.65],
  [30000, 11.7187, 226.65], [32000, 8.68018, 228.65], [40000, 2.77521, 251.05], [47000, 1.10906, 270.65]];
for (const [h, p, T] of TAB) {
  const a = atmosphaere(h, ISA);
  F(rel(a.p, p) < 2e-5, `ISA ${h} m: p = ${a.p} statt ${p}`);
  F(Math.abs(a.T - T) < 1e-9, `ISA ${h} m: T = ${a.T} statt ${T}`);
  F(Math.abs(a.theta - (T - 273.15)) < 1e-9, `ISA ${h} m: Kelvin-Umrechnung`);
  F(rel(a.rho, RHO_L * (a.p / PN) * (TN / a.T)) < 1e-12, `ISA ${h} m: Dichte`);
}
F(rel(atmosphaere(0, ISA).rho, 1.2257) < 1e-3, 'Dichte der Luft bei 15 °C und 1013.25 hPa');
// Zeilen der gedruckten Tabelle I (Geopotential Altitude, Metric Units) der U.S. Standard Atmosphere 1976,
// im Scan abgelesen: H in m, P in mb (fuenf Ziffern), T in K, dazu die geometrische Hoehe Z in m
for (const [h, p, T, Z] of [[500, 954.60, 284.900, 500], [11000, 226.32, 216.650, 11019], [19000, 64.100, 216.650, 19057],
  [28000, 15.862, 224.650, 28124], [30000, 11.718, 226.650, 30142]]) {
  const a = atmosphaere(h, ISA);
  F(rel(a.p, p) < 6e-5 && Math.abs(a.T - T) < 1e-6, `Tabelle I, H = ${h} m: p = ${a.p}, T = ${a.T}`);
  F(Math.abs(6356766 * h / (6356766 - h) - Z) < 1, `geometrische Hoehe zu H = ${h} m`);
}
// Tabelle 4 der Norm: mit den Normwerten am Boden ist der Gradient der Troposphaere genau -6.5 K/km
F(Math.abs(lay(ISA)[0][1] + 0.0065) < 1e-15, 'Normgradient der Troposphaere');
F(Math.abs((atmosphaere(8000, ISA).T - atmosphaere(3000, ISA).T) / 5 + 6.5) < 1e-9, 'Troposphaere der Norm: -6.5 K je km');
// Unterschied geopotentiell/geometrisch, wie auf der Seite genannt: 12 m auf dem Everest, 0.14 km auf 30 km
F(Math.abs(6356766 * 8849 / (6356766 - 8849) - 8849 - 12.3) < 0.1 && Math.abs(6356766 * 30000 / (6356766 - 30000) - 30000 - 142.3) < 0.1, 'Hoehenunterschied geopotentiell/geometrisch');
// Normdichten aus den Molmassen der Norm (Tabelle 3: Luft 28.9644, Helium 4.0026 kg/kmol; R* = 8314.32)
F(Math.abs(101325 * 28.9644 / (8314.32 * 273.15) - RHO_L) < 1.5e-3 && Math.abs(101325 * 4.0026 / (8314.32 * 273.15) - RHO_HE) < 1e-3, 'Normdichten gegen die Molmassen');
F(Math.abs(8314.32 / 28.9644 - RS) < 1e-3, 'Gaskonstante der Luft');
F(rel(atmosphaere(0, { hS: 0, TB: 273.15, pB: 1013.25 }).rho, 1.293) < 1e-12, 'Normdichte der Luft');

/* ── 2. Atmosphaere ueber ein Raster von Boeden ────────────── */
for (const hS of [0, 500, 2000]) for (const th of [-20, 12, 35]) for (const pB of [780, 955, 1040]) {
  const b = { hS, TB: th + 273.15, pB }, w = `hS=${hS} th=${th} pB=${pB}`;
  let mono = true, pv = Infinity, ok = true, okNum = true, okGrad = true;
  for (let h = hS; h <= 47000; h += 250) {
    const a = atmosphaere(h, b), r = ref(h, b);
    if (!(a.p < pv) && h > hS) mono = false; pv = a.p;
    if (rel(a.p, r.p) > 1e-12 || Math.abs(a.T - r.T) > 1e-9) ok = false;
    if (!Number.isFinite(a.p) || !Number.isFinite(a.T) || !Number.isFinite(a.rho) || a.p <= 0 || a.T <= 0) ok = false;
    if (h % 5000 === 0 && h > hS && rel(a.p, refNum(h, b)) > 1e-6) okNum = false;
  }
  for (const [lo, hi, L] of [[11000, 20000, 0], [20000, 32000, 0.001], [32000, 47000, 0.0028]])
    if (Math.abs((atmosphaere(hi, b).T - atmosphaere(lo, b).T) - L * (hi - lo)) > 1e-9) okGrad = false;
  // Troposphaere: linear von der Bodentemperatur auf 216.65 K in 11 km; Stratosphaere wie in der Norm
  const hm = (hS + 11000) / 2;
  if (Math.abs(atmosphaere(hm, b).T - (b.TB + 216.65) / 2) > 1e-9 || atmosphaere(11000, b).T !== 216.65) okGrad = false;
  for (const h of [11000, 15000, 20000, 26000, 32000, 40000, 47000]) if (Math.abs(atmosphaere(h, b).T - atmosphaere(h, ISA).T) > 1e-9) okGrad = false;
  if (!(atmosphaere(5000, b).T < b.TB) || !(atmosphaere(9000, b).T < atmosphaere(5000, b).T)) okGrad = false;
  F(mono, w + ': Druck nicht streng monoton fallend');
  F(ok, w + ': Atmosphaere weicht von der Schichtformel ab oder ist nicht endlich');
  F(okNum, w + ': Druck passt nicht zur numerisch integrierten Hydrostatik');
  F(okGrad, w + ': Temperaturgradient einer Schicht');
  const a0 = atmosphaere(hS, b);
  F(a0.p === pB && Math.abs(a0.T - b.TB) < 1e-12, w + ': Bodenwerte');
  F(atmosphaere(hS - 300, b).p === pB, w + ': unterhalb des Startorts');
  F(rel(atmosphaere(60000, b).p, atmosphaere(47000, b).p) < 1e-12, w + ': oberhalb der Modellgrenze');
}

/* ── 3. Modell ueber ein Parameterraster ───────────────────── */
function bisekt(f, lo, hi) { for (let i = 0; i < 80; i++) { const m = (lo + hi) / 2; if (f(m)) hi = m; else lo = m; } return (lo + hi) / 2; }
for (const V0 of [1, 2, 5, 10]) for (const thB of [-20, 12, 35]) for (const pB of [780, 955, 1040])
for (const hS of [0, 500, 2000]) for (const dP of [4, 7, 8]) for (const wv of [3, 5, 8]) {
  const q = { V0, thB, pB, hS, dP, w: wv }, S = model(q), w = `V0=${V0} th=${thB} pB=${pB} hS=${hS} dP=${dP} w=${wv}`;
  const b = { hS, TB: thB + 273.15, pB }, konst = pB * V0 / b.TB, VP = Math.PI / 6 * dP ** 3;
  F(rel(S.konst, konst) < 1e-12 && rel(S.VP, VP) < 1e-12, w + ': Konstante oder Platzvolumen');
  const Vref = h => { const r = ref(h, b); return V0 * (pB / r.p) * (r.T / b.TB); };
  const platzt = Vref(47000) >= VP;
  F(S.platzt === platzt, w + ': Platzen ja/nein');
  if (platzt) {
    const hP = bisekt(h => Vref(h) >= VP, hS, 47000);
    F(Math.abs(S.hP - hP) < 0.01, w + `: Platzhoehe ${S.hP} statt ${hP}`);
    F(rel(S.VEnd, VP) < 1e-7, w + ': Volumen beim Platzen ungleich Platzvolumen');
    F(rel(S.pP * S.VEnd / S.TP, konst) < 1e-9, w + ': p V / T beim Platzen');
  } else {
    F(S.hP === 47000 && S.tAb === 0 && S.VEnd < VP, w + ': ohne Platzen');
  }
  F(rel(S.tAuf, (S.hP - hS) / wv) < 1e-12, w + ': Aufstiegszeit');
  // Zeitreihen
  let inv = 0, form = 0, boyle = 0, mono = true, nan = false, hoehe = 0, masse = 0, abMono = true, nachPlatz = true;
  for (let i = 0; i < S.N; i++) {
    for (const arr of [S.t, S.h, S.p, S.T, S.V, S.VB, S.d, S.rho, S.inv]) if (!Number.isFinite(arr[i])) nan = true;
    const r = ref(S.h[i], b);
    if (rel(S.p[i], r.p) > 1e-10 || Math.abs(S.T[i] - r.T) > 1e-8) form = Math.max(form, 1);
    if (S.auf[i]) {
      inv = Math.max(inv, rel(S.p[i] * S.V[i] / S.T[i], konst), rel(S.inv[i], konst));
      form = Math.max(form, rel(S.V[i], V0 * (pB / r.p) * (r.T / b.TB)));
      boyle = Math.max(boyle, rel(S.VB[i], V0 * pB / r.p));
      hoehe = Math.max(hoehe, Math.abs(S.h[i] - Math.min(S.hP, hS + wv * S.t[i])));
      masse = Math.max(masse, rel(S.rho[i] * S.V[i], S.mLuft));
      if (i && S.auf[i - 1] && (S.V[i] < S.V[i - 1] || S.h[i] < S.h[i - 1])) mono = false;
      if (rel(S.d[i], Math.cbrt(6 * S.V[i] / Math.PI)) > 1e-12) form = Math.max(form, 1);
      if (S.V[i] > VP * (1 + 1e-9) && platzt) form = Math.max(form, 1);
    } else {
      if (S.V[i] !== 0 || S.d[i] !== 0 || S.inv[i] !== 0) nachPlatz = false;
      if (i && !S.auf[i - 1] && S.h[i] > S.h[i - 1] + 1e-9) abMono = false;
    }
  }
  F(!nan, w + ': NaN oder unendlich in den Zeitreihen');
  F(inv < 1e-10, w + ': p V / T nicht konstant (' + inv + ')');
  F(form < 1e-10, w + ': V, d, p oder T weichen von der Formel ab');
  F(boyle < 1e-10, w + ': Boyle-Anteil');
  F(hoehe < 1e-6, w + ': Hoehe im Aufstieg ungleich h0 + v t');
  F(masse < 1e-10, w + ': verdraengte Luftmasse nicht konstant');
  F(mono, w + ': V oder h im Aufstieg nicht monoton');
  F(nachPlatz && abMono, w + ': Abstieg (Ballon noch da oder Hoehe steigt)');
  F(Math.abs(S.h[0] - hS) < 1e-9 && rel(S.V[0], V0) < 1e-12 && S.t[0] === 0, w + ': Startzustand');
  if (platzt) {
    F(Math.abs(S.h[S.N - 1] - hS) < 1e-6, w + ': landet nicht am Startort');
    // Abstiegszeit unabhaengig: v = 5 m/s * sqrt(rho_B / rho)
    let tAb = 0; const n = 3000, rhoB = RHO_L * (pB / PN) * (TN / b.TB);
    for (let i = 0; i < n; i++) { const h = S.hP - (S.hP - hS) * (i + .5) / n, r = ref(h, b); tAb += (S.hP - hS) / n / (5 * Math.sqrt(rhoB / (RHO_L * (r.p / PN) * (TN / r.T)))); }
    F(rel(S.tAb, tAb) < 2e-3 || S.tAb < 1, w + `: Abstiegszeit ${S.tAb} statt ${tAb}`);
    F(rel(S.vSink(hS), 5) < 1e-12, w + ': Landegeschwindigkeit');
    F(rel(S.tEnd, S.tAuf + S.tAb) < 1e-12 || S.tEnd === 1, w + ': Gesamtdauer');
  }
  // Kennwerte
  if (S.hDoppelt !== null) F(rel(Vref(S.hDoppelt), 2 * V0) < 1e-7 && S.hDoppelt <= S.hP, w + ': Verdopplungshoehe');
  else F(!platzt || Vref(S.hP) < 2 * V0 * (1 + 1e-9), w + ': Verdopplungshoehe fehlt');
  if (S.V11 !== null) F(rel(S.V11, Vref(11000)) < 1e-10 && rel(S.d11, Math.cbrt(6 * S.V11 / Math.PI)) < 1e-12, w + ': Werte auf 11 km');
  const mL = RHO_L * (pB / PN) * (TN / b.TB) * V0, mHe = RHO_HE * (pB / PN) * (TN / b.TB) * V0;
  F(rel(S.mLuft, mL) < 1e-12 && rel(S.mHe, mHe) < 1e-12, w + ': Luft- oder Heliummasse');
  F(rel(S.FA, mL * 9.81) < 1e-12 && rel(S.FTrag, (mL - mHe) * 9.81) < 1e-12 && S.FTrag > 0, w + ': Auftrieb oder Tragkraft');
  // Hoehenprofil der Diagramme
  let pOk = true;
  for (let j = 0; j < S.prof.M; j++) {
    const r = ref(S.prof.h[j], b);
    if (rel(S.prof.p[j], r.p) > 1e-10 || rel(S.prof.V[j] * S.prof.p[j] / S.prof.T[j], konst) > 1e-10 || rel(S.prof.VB[j], V0 * pB / r.p) > 1e-10) pOk = false;
    if (j && !(S.prof.p[j] < S.prof.p[j - 1])) pOk = false;
    if (j < S.prof.nB && S.prof.h[j] > S.hP + 1e-9) pOk = false;
  }
  F(pOk, w + ': Hoehenprofil');
  F(S.hTop >= S.hP && S.hTop <= 50000, w + ': Diagrammobergrenze');
  // zustand(t) an ausgewaehlten Zeitpunkten, Phasen
  const z0 = S.zustand(0), zm = S.zustand(S.tAuf / 2), ze = S.zustand(S.tEnd), zx = S.zustand(S.tEnd * 3), zn = S.zustand(-5);
  F(z0.phase === 'start' && zn.phase === 'start' && rel(z0.V, V0) < 1e-12, w + ': Phase am Start');
  F(['tropo', 'iso', 'ober'].includes(zm.phase) && zm.auf && !zm.geplatzt, w + ': Phase im Aufstieg');
  F(ze.phase === (platzt ? 'gelandet' : 'grenze') && zx.h === ze.h, w + ': Phase am Ende (' + ze.phase + ')');
  if (platzt && S.tAb > 10) {
    const zp = S.zustand(S.tAuf + Math.min(1, S.tAb * 0.01)), za = S.zustand(S.tAuf + S.tAb * 0.6);
    F(zp.phase === 'platz' && zp.geplatzt && zp.V === 0, w + ': Phase Platzen');
    F(za.phase === 'ab' && za.vSink > 0, w + ': Phase Abstieg');
  }
}
// Schichtzuordnung der Phasen
{ const S = model({ V0: 2, thB: 12, pB: 955, hS: 500, dP: 7, w: 5 });
  F(S.zustand((5000 - 500) / 5).phase === 'tropo', 'Phase auf 5 km');
  F(S.zustand((15000 - 500) / 5).phase === 'iso', 'Phase auf 15 km');
  F(S.zustand((25000 - 500) / 5).phase === 'ober', 'Phase auf 25 km');
  F(Math.abs(S.zustand((15000 - 500) / 5).T - S.zustand((19000 - 500) / 5).T) < 1e-9, 'isotherme Schicht');
  // dort Boyle-Mariotte: p V konstant
  const a = S.zustand((12000 - 500) / 5), c = S.zustand((19000 - 500) / 5);
  F(rel(a.p * a.V, c.p * c.V) < 1e-10, 'Boyle-Mariotte zwischen 11 und 20 km');
  // Steiggeschwindigkeit aendert nur die Dauer
  const S2 = model({ V0: 2, thB: 12, pB: 955, hS: 500, dP: 7, w: 8 });
  F(Math.abs(S.hP - S2.hP) < 1e-9 && rel(S2.tAuf, S.tAuf * 5 / 8) < 1e-12, 'Steiggeschwindigkeit aendert die Platzhoehe');
}

/* ── 4. Kennwerte der Voreinstellungen gegen python3 ───────── */
// [Platzhoehe m, Verdopplung m, V(11 km) m3, d(11 km) m, p_Platz hPa, T_Platz K, Tragkraft N, t_Auf min, t_Ab min]
const SOLL = {
  std:    [32116, 7097, 6.405, 2.304, 8.5400, 228.975, 19.73, 105.4, 46.0],
  prall:  [23278, 7097, 25.621, 3.658, 32.810, 219.928, 78.93, 75.9, 41.5],
  sommer: [32780, 7775, 5.757, 2.224, 8.0981, 230.834, 18.56, 107.6, 48.0],
  winter: [31290, 6396, 7.281, 2.405, 9.1426, 227.940, 21.22, 102.6, 43.7]
};
F(SZENARIEN.length === 4, 'vier Voreinstellungen erwartet');
for (const s of SZENARIEN) {
  const soll = SOLL[s.id], S = model(s.w);
  if (!soll) { F(false, 'Voreinstellung ' + s.id + ' ohne Sollwerte'); continue; }
  F(Math.abs(S.hP - soll[0]) < 1.5, s.id + ': Platzhoehe ' + S.hP);
  F(Math.abs(S.hDoppelt - soll[1]) < 1.5, s.id + ': Verdopplungshoehe ' + S.hDoppelt);
  F(Math.abs(S.V11 - soll[2]) < 1e-3 && Math.abs(S.d11 - soll[3]) < 1e-3, s.id + ': V und d auf 11 km');
  F(rel(S.pP, soll[4]) < 1e-4 && Math.abs(S.TP - soll[5]) < 2e-3, s.id + ': Zustand beim Platzen');
  F(Math.abs(S.FTrag - soll[6]) < 0.01, s.id + ': Tragkraft ' + S.FTrag);
  F(Math.abs(S.tAuf / 60 - soll[7]) < 0.06 && Math.abs(S.tAb / 60 - soll[8]) < 0.1, s.id + ': Aufstiegs- oder Abstiegszeit ' + S.tAuf / 60 + ' / ' + S.tAb / 60);
}
// Zahlen aus den Fragen (Standard): 20 km und das Beispiel aus dem Clip
{ const S = model(SZENARIEN[0].w), z = S.zustand((20000 - 500) / 5);
  F(Math.abs(z.p - 54.807) < 0.01 && Math.abs(z.V - 26.478) < 0.002 && Math.abs(z.VB - 34.849) < 0.002 && Math.abs(z.rho - 0.0882) < 5e-5 && z.T === 216.65, 'Standard auf 20 km');
  const z11 = S.zustand((11000 - 500) / 5), z7 = S.zustand((7100 - 500) / 5);
  F(Math.abs(z11.p - 226.56) < 0.01 && Math.abs(z11.T - 216.65) < 1e-9 && Math.abs(z7.p - 405.25) < 0.02 && Math.abs(z7.T - 242.09) < 0.01, 'Standard auf 7.1 und 11 km');
  F(Math.abs(S.LTropo * 1000 + 6.524) < 1e-3, 'Gradient der Troposphaere in der Voreinstellung: ' + S.LTropo);
  // belegte Richtwerte: Startdurchmesser rund 1.5 m (NWS), Platzen in 30 bis 35 km (Payerne, AMT 2022),
  // Aufstieg 90 bis 120 min; mit 3 m3 (schwerere Nutzlast) in der Herstellerspanne 27.4 bis 30.5 km (Totex 800 g)
  F(Math.abs(S.d0 - 1.5) < 0.1 && S.hP > 30000 && S.hP < 35000 && S.tAuf / 60 > 90 && S.tAuf / 60 < 120, 'Voreinstellung passt nicht zu den belegten Richtwerten');
  const K = model({ V0: 3, thB: 12, pB: 955, hS: 500, dP: 7, w: 5 });
  F(K.hP > 27432 && K.hP < 30480, 'Totex 800 g mit 3 m3: Platzhoehe ' + K.hP);
  // Sommer hoeher als Winter, Stratosphaere beide Male dieselbe
  const So = model(SZENARIEN[2].w), Wi = model(SZENARIEN[3].w);
  F(So.hP > S.hP && S.hP > Wi.hP && So.pP < Wi.pP && So.zustand((15000 - 500) / 5).T === 216.65 && Wi.zustand((15000 - 500) / 5).T === 216.65, 'Sommer-/Wintertag');
  const C = model({ V0: 5, thB: 15, pB: 1013, hS: 0, dP: 7, w: 5 }), zc = C.zustand(20000 / 5);
  F(Math.abs(zc.V - 69.57) < 0.01 && Math.abs(zc.p - 54.735) < 0.005 && Math.abs(zc.T - 216.65) < 1e-9, 'Beispiel aus dem Clip: ' + zc.V);
}

/* ── 5. Grenzfaelle ────────────────────────────────────────── */
{ const S = model({ V0: 1, thB: 35, pB: 1040, hS: 2000, dP: 12, w: 5 });           // erreicht das Platzvolumen nie
  F(!S.platzt && S.hP === 47000 && S.zustand(S.tEnd).phase === 'grenze' && S.zustand(S.tEnd).V > 0 && Number.isFinite(S.tEnd), 'kein Platzen bis 47 km');
  const B = model({ V0: 10, thB: 12, pB: 955, hS: 500, dP: 2, w: 5 });              // Platzvolumen kleiner als Fuellung
  let nan = false; for (const arr of [B.t, B.h, B.p, B.T, B.V, B.d, B.rho, B.inv]) for (const v of arr) if (!Number.isFinite(v)) nan = true;
  F(B.platzt && B.hP === 500 && B.tAuf === 0 && !nan && B.tEnd > 0, 'Platzen am Boden ohne NaN');
}

/* ── 6. Zahlformat und Seite ───────────────────────────────── */
F(fnum(1.25, 2) === '1.25' && fnum(-12.5, 1) === '\u221212.5' && fnum(-0.01, 1) === '0.0', 'fnum: Dezimalpunkt, Minuszeichen, keine negative Null');
F(fP(955) === '955' && fP(54.94) === '54.9' && fP(8.5515) === '8.55', 'fP: Rundung');
F(fV(2) === '2.00' && fV(26.444) === '26.4' && fV(179.59) === '180', 'fV: Rundung');
const seite = dom.window.document.querySelector('.wrap').textContent;
F(!/NaN|undefined|Infinity/.test(seite), 'Seite zeigt NaN, undefined oder Infinity');
F(!/\d,\d/.test(seite), 'Dezimalkomma auf der Seite');
F(dom.window.document.querySelectorAll('#questions details').length >= 10, 'weniger als 10 Fragen');
F(dom.window.document.querySelectorAll('#readout .value').length === 9, 'Momentanwerte fehlen');

console.log('Wetterballon: ' + faelle + ' Pruefungen in ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s');
if (fehler.length) {
  console.error('[FEHLER] ' + fehler.length + ' Testfaelle fehlgeschlagen:');
  fehler.slice(0, 25).forEach(f => console.error('   - ' + f));
  process.exit(1);
}
console.log('SUMME: 0 Fehler');
process.exit(0);
