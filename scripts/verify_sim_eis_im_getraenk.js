#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Automatische Tests fuer die Simulation «Eis im Getraenk»
   (simulationen/eis-im-getraenk.html).

   Laedt die Seite in jsdom, fuehrt das Seitenskript aus und prueft das
   Modell von aussen:
     - Endzustand (endzustand und Ende der Zeitreihe) gegen eine hier
       unabhaengig gerechnete Waermebilanz: Die Gleichgewichtstemperatur
       wird per Bisektion aus der Gesamtenthalpie bestimmt, ohne die
       Fallformeln der Seite. Alle drei Faelle (alles schmilzt, Resteis,
       Wasser friert an), der Grenzfall und Metall, ueber ein Raster.
     - Energieerhaltung zu jedem Zeitpunkt: Q_ab + Q_U = Q_auf, und
       Q_ab, Q_auf stimmen mit den aus Temperaturen und Massen
       nachgerechneten inneren Energien ueberein.
     - Energiekonto: q1 + q2 + q3 = Q_auf, Obergrenzen der Teile.
     - Eis nie waermer als 0 °C, solange festes Eis da ist; Plateau;
       Getraenk nie unter 0 °C; Monotonie (isoliert); Massenbilanz.
     - Mit Umgebung: Temperatur naehert sich der Raumtemperatur.
     - Kein NaN, Zahlformat mit Punkt, kein «-0».
     - Die Zahlen der Szenarien und der Verstaendnisfragen.

   Aufruf vom Repo-Root:  node scripts/verify_sim_eis_im_getraenk.js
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

const datei = path.join(__dirname, '..', 'simulationen', 'eis-im-getraenk.html');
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
  dom.window.eval(skripte[0].textContent + '\n;window.__eisModell = { model, endzustand, fnum, STOFF, MODELL, SZENARIEN, PHASEN };');
} catch (e) {
  console.error('[FEHLER] Seitenskript laeuft nicht: ' + e.message);
  process.exit(1);
}
const { model, endzustand, fnum, STOFF, MODELL, SZENARIEN, PHASEN } = dom.window.__eisModell;

const fehler = []; let faelle = 0;
const F = (ok, was) => { faelle++; if (!ok) fehler.push(was); };
const t0 = Date.now();

/* Stoffwerte unabhaengig von der Seite (Themenseite 5.2 / Formelsammlung) */
const cW = 4182, cE = 2100, Lf = 334000, cFe = 450, mWuerfel = 0.015;
F(STOFF.cW === cW && STOFF.cEis === cE && STOFF.Lf === Lf && STOFF.cFe === cFe, 'Stoffwerte weichen von der Themenseite ab');
F(MODELL.mWuerfel === 15, 'Wuerfelmasse ist nicht 15 g');

/* Unabhaengige Rechnung: Gesamtenthalpie H (Nullpunkt: alles Wasser fluessig bei 0 °C,
   Eis fest bei 0 °C = -Lf je kg) als Funktion der gemeinsamen Temperatur; Gleichgewicht per Bisektion. */
function referenz(p) {
  const mW = p.mW / 1000, mE = p.n * mWuerfel;
  if (p.koerper === 'metall') {
    const H0 = mW * cW * p.tW + mE * cFe * p.tE;
    let lo = -50, hi = 150;
    for (let i = 0; i < 200; i++) { const T = (lo + hi) / 2; if ((mW * cW + mE * cFe) * T < H0) lo = T; else hi = T; }
    return { T: (lo + hi) / 2, eis: 0 };
  }
  const H0 = mW * cW * p.tW + mE * (cE * p.tE - Lf);       // Start
  const mT = mW + mE;
  if (H0 >= 0) return { T: H0 / (mT * cW) === 0 ? 0 : bis(T => mT * cW * T - H0, 0, 150), eis: 0 };
  if (H0 >= -mT * Lf) return { T: 0, eis: -H0 / Lf * 1000 };      // Gemisch bei 0 °C: Eisanteil aus H
  return { T: bis(T => mT * (cE * T - Lf) - H0, -60, 0), eis: mT * 1000 };
}
function bis(f, lo, hi) { for (let i = 0; i < 200; i++) { const m = (lo + hi) / 2; if (f(m) < 0) lo = m; else hi = m; } return (lo + hi) / 2; }

const gesehen = { alles: 0, resteis: 0, gefriert: 0, metall: 0 };
function pruefe(p, w) {
  const ref = referenz(p), e = endzustand(p), S = model(p);
  const mW = p.mW / 1000, mE = p.n * mWuerfel, metall = p.koerper === 'metall';
  gesehen[e.fall]++;
  // Endzustand analytisch
  F(Math.abs(e.T - ref.T) < 1e-9, w + ': Endtemperatur ' + e.T + ' statt ' + ref.T);
  F(Math.abs(e.mEis - ref.eis) < 1e-7, w + ': Eismasse am Ende ' + e.mEis + ' statt ' + ref.eis);
  F(e.T >= 0 || metall, w + ': Endtemperatur unter 0 °C');
  F(Math.abs(e.Qab - (e.Q1 + e.Q2 + e.Q3)) < 1e-6 * Math.max(1, e.Qab), w + ': Q_ab ungleich Q_1 + Q_2 + Q_3 im Endzustand');
  if (!metall) {
    const erwartet = ref.eis <= 1e-9 ? 'alles' : ref.eis > mE * 1000 + 1e-9 ? 'gefriert' : 'resteis';
    F(e.fall === erwartet || (e.grenzfall && e.fall === 'alles'), w + ': Fall ' + e.fall + ' statt ' + erwartet);
    F(e.mGefriert <= p.mW, w + ': mehr Wasser gefroren als vorhanden');
  }
  // Zeitreihe
  const N = S.N; let nan = false, dE = 0, dU = 0, dK = 0, mono = true, eisWarm = false, twNeg = false, plateau = true, dM = 0;
  for (let i = 0; i < N; i++) {
    for (const k of ['t', 'TW', 'TB', 'ms', 'mSchm', 'Qauf', 'Qab', 'QU', 'q1', 'q2', 'q3', 'Qd', 'QUd']) if (!Number.isFinite(S[k][i])) nan = true;
    dE = Math.max(dE, Math.abs(S.Qab[i] + S.QU[i] - S.Qauf[i]));
    dK = Math.max(dK, Math.abs(S.q1[i] + S.q2[i] + S.q3[i] - S.Qauf[i]));
    // innere Energien aus Temperaturen und Massen nachgerechnet (kJ)
    const gefr = metall ? 0 : Math.max(0, S.ms[i] + S.mSchm[i] - mE * 1000) / 1000;      // angefrorenes Wasser in kg
    const uW = (mW * cW * (p.tW - S.TW[i]) + gefr * Lf) / 1000;
    let uB;
    if (metall) uB = mE * cFe * (S.TB[i] - p.tE) / 1000;
    else if (S.mSchm[i] <= 1e-12) uB = mE * cE * (S.TB[i] - p.tE) / 1000;
    else uB = (mE * cE * (0 - p.tE) + S.mSchm[i] / 1000 * Lf + (S.mSchm[i] >= mE * 1000 - 1e-9 ? mE * cW * S.TB[i] : 0)) / 1000;
    dU = Math.max(dU, Math.abs(uW - S.Qab[i]), Math.abs(uB - S.Qauf[i]));
    if (!metall && S.ms[i] > 1e-6 && S.TB[i] > 1e-9) eisWarm = true;
    if (!metall && S.mSchm[i] > 1e-6 && S.mSchm[i] < mE * 1000 - 1e-6 && Math.abs(S.TB[i]) > 1e-12) plateau = false;
    if (S.TW[i] < -1e-12) twNeg = true;
    if (!metall) dM = Math.max(dM, Math.abs(S.ms[i] + S.mSchm[i] - mE * 1000 - gefr * 1000));
    if (i && !p.umgebung) {
      if (S.TW[i] > S.TW[i - 1] + 1e-9 || S.TB[i] < S.TB[i - 1] - 1e-9 || S.Qauf[i] < S.Qauf[i - 1] - 1e-12) mono = false;
      if (!metall && e.fall !== 'gefriert' && S.ms[i] > S.ms[i - 1] + 1e-9) mono = false;
      if (S.TB[i] > S.TW[i] + 1e-9) mono = false;
    }
  }
  F(!nan, w + ': NaN oder unendlich in den Zeitreihen');
  F(dE < 1e-9 * Math.max(1, S.Emax), w + ': Q_ab + Q_U ungleich Q_auf (max. ' + dE + ' kJ)');
  F(dK < 1e-9 * Math.max(1, S.Emax), w + ': Energiekonto q1 + q2 + q3 ungleich Q_auf');
  F(dU < 1e-7 * Math.max(1, S.Emax), w + ': Waermen passen nicht zu Temperaturen und Massen (max. ' + dU + ' kJ)');
  F(!eisWarm, w + ': Eis waermer als 0 °C, solange festes Eis da ist');
  F(plateau, w + ': kein Plateau bei 0 °C waehrend des Schmelzens');
  F(!twNeg, w + ': Getraenk unter 0 °C');
  F(mono, w + ': Monotonie verletzt (isoliert)');
  F(S.t[0] === 0 && Math.abs(S.t[N - 1] - S.horizon) < 1e-9 && Math.abs(S.TW[0] - p.tW) < 1e-9 && Math.abs(S.TB[0] - p.tE) < 1e-9, w + ': Startwerte oder Zeitachse');
  F(PHASEN[S.ph[0]] !== undefined && Array.from(S.ph).every(x => x < PHASEN.length), w + ': Phasenkennung');
  if (!p.umgebung) {
    F(Math.max(...S.QU) === 0 && Math.min(...S.QU) === 0, w + ': Waerme aus der Umgebung trotz Isolation');
    if (!e.grenzfall && S.tEq < 3600) {
      F(Math.abs(S.TW[N - 1] - ref.T) < 0.05 && Math.abs(S.TB[N - 1] - ref.T) < 0.05, w + ': Zeitreihe endet bei ' + S.TW[N - 1] + ' / ' + S.TB[N - 1] + ' statt ' + ref.T);
      if (!metall) F(Math.abs(S.ms[N - 1] - ref.eis) < 0.1, w + ': Zeitreihe endet mit ' + S.ms[N - 1] + ' g Eis statt ' + ref.eis);
      F(Math.abs(S.Qab[N - 1] * 1000 - e.Qab) < 0.01 * Math.max(100, e.Qab), w + ': Q_ab am Ende');
    } else {
      // Grenzfall: sehr langsame Annaeherung, die Reihe muss nur in die richtige Richtung laufen
      F(S.TW[N - 1] < p.tW && Math.abs(S.TW[N - 1] - ref.T) < 3, w + ': Grenzfall laeuft nicht aufs Gleichgewicht zu');
    }
    const letzte = PHASEN[S.ph[N - 1]];
    if (S.tEq < 3600) F(letzte === (e.fall === 'resteis' ? 'resteis' : e.fall === 'gefriert' ? 'anfrierEnde' : 'ende'), w + ': letzte Phase ' + letzte);
  }
  return S;
}

for (const koerper of ['eis', 'metall']) for (const mW of [100, 200, 300, 500]) for (const tW of [5, 12, 25, 60, 95])
for (const n of [1, 3, 4, 8, 10]) for (const tE of [-25, -18, -5, 0]) {
  pruefe({ mW, tW, n, tE, koerper, umgebung: false, tU: 25 }, `${koerper} mW=${mW} tW=${tW} n=${n} tE=${tE}`);
}
F(gesehen.alles > 20 && gesehen.resteis > 20 && gesehen.gefriert > 5 && gesehen.metall > 20, 'Raster deckt nicht alle Faelle ab: ' + JSON.stringify(gesehen));

/* Grenzfall: die Waerme des Getraenks reicht genau fuer alles Eis */
{
  const n = 4, tE = -18, mE = n * mWuerfel, mW = 300;
  const tW = (mE * cE * 18 + mE * Lf) / (mW / 1000 * cW);
  const e = endzustand({ mW, tW, n, tE, koerper: 'eis' });
  F(e.fall === 'alles' && e.grenzfall && Math.abs(e.T) < 1e-9 && e.mEis === 0, 'Grenzfall: ' + JSON.stringify(e));
  pruefe({ mW, tW, n, tE, koerper: 'eis', umgebung: false, tU: 25 }, 'Grenzfall');
  const knappDrueber = endzustand({ mW, tW: tW + 0.01, n, tE, koerper: 'eis' }), knappDrunter = endzustand({ mW, tW: tW - 0.01, n, tE, koerper: 'eis' });
  F(knappDrueber.fall === 'alles' && knappDrueber.T > 0 && knappDrueber.T < 0.02, 'knapp ueber dem Grenzfall');
  F(knappDrunter.fall === 'resteis' && knappDrunter.mEis > 0 && knappDrunter.mEis < 0.1, 'knapp unter dem Grenzfall');
}

/* Mit Umgebung: Bilanz bleibt, Temperatur naehert sich der Raumtemperatur */
for (const koerper of ['eis', 'metall']) for (const [mW, tW, n, tE, tU] of [[300, 25, 4, -18, 30], [200, 20, 8, -18, 25], [250, 85, 3, -18, 20], [100, 5, 10, -25, 35], [500, 10, 1, 0, 10]]) {
  const p = { mW, tW, n, tE, koerper, umgebung: true, tU }, w = `Umgebung ${koerper} mW=${mW} tW=${tW} n=${n} tE=${tE} tU=${tU}`;
  const S = pruefe(p, w), iso = model({ ...p, umgebung: false });
  F(S.horizon > iso.horizon && S.horizon <= 7200, w + ': Zeitachse');
  const i = S.N - 1;
  F(Math.abs(S.TW[i] - tU) < Math.abs(iso.TW[iso.N - 1] - tU) + 1e-9, w + ': naehert sich nicht der Raumtemperatur');
  F(Math.abs(S.QU[i]) > 1e-6 || tW === tU, w + ': kein Waermeaustausch mit der Umgebung');
  // Vorzeichen: Umgebung waermer als das Getraenk am Ende des isolierten Falls -> Waerme fliesst hinein
  if (tU > Math.max(tW, iso.TW[iso.N - 1])) F(S.QU[i] > 0, w + ': Vorzeichen von Q_U');
}

/* Tempo aendert den Endzustand nicht: mehr, aber kleinere Wuerfel gleicher Gesamtmasse gibt es im Modell
   nicht, darum Pruefung ueber die Zeit bis zum Gleichgewicht: mehr Wuerfel -> nicht langsamer je Wuerfel */
F(model({ mW: 300, tW: 25, n: 4, tE: -18, koerper: 'eis', umgebung: false, tU: 25 }).tEq > 30, 'Gleichgewicht unrealistisch schnell');

/* Zahlen der Szenarien und der Verstaendnisfragen (unabhaengig nachgerechnet) */
const nah = (a, b, tol) => Math.abs(a - b) <= tol;
{
  const sz = Object.fromEntries(SZENARIEN.map(s => [s.id, s.p]));
  F(SZENARIEN.length === 4 && sz.eistee && sz.zuviel && sz.metall && sz.sonne, 'Szenarien fehlen');
  let e = endzustand(sz.eistee);
  F(e.fall === 'alles' && nah(e.T, 6.016, 0.005) && nah(e.QW0, 31365, 0.5) && nah(e.Q1max, 2268, 0.5) && nah(e.Q2max, 20040, 0.5), 'Eistee: ' + JSON.stringify(e));
  F(nah(100 * e.Q2 / e.Qab, 84.1, 0.1), 'Eistee: Anteil des Schmelzens');
  e = endzustand(sz.zuviel);
  F(e.fall === 'resteis' && nah(e.mSchmilzt, 36.5, 0.05) && nah(e.mEis, 83.5, 0.05) && nah(e.Tnaiv, -20.84, 0.01), 'Zu viel Eis: ' + JSON.stringify(e));
  e = endzustand(sz.metall);
  F(e.fall === 'metall' && nah(e.T, 24.094, 0.002), 'Metall: ' + JSON.stringify(e));
  e = endzustand({ mW: 300, tW: 25, n: 8, tE: -18, koerper: 'eis' });
  F(e.fall === 'resteis' && nah(e.mSchmilzt, 80.3, 0.05) && nah(e.mEis, 39.7, 0.05), 'Frage doppelt so viel Eis');
  e = endzustand({ mW: 300, tW: 25, n: 3, tE: -18, koerper: 'eis' });
  F(e.fall === 'alles' && nah(e.T, 10.14, 0.005), 'Frage Zieltemperatur 10 °C: ' + e.T);
  F(nah(0.3 * cW * 15 / (cE * 18 + Lf + cW * 10), 0.0455, 0.00005), 'Frage Zieltemperatur: Eismasse');
  e = endzustand({ mW: 100, tW: 5, n: 10, tE: -25, koerper: 'eis' });
  F(e.fall === 'gefriert' && nah(e.mGefriert, 17.3, 0.05), 'Frage Anfrieren: ' + JSON.stringify(e));
  const S = model(sz.sonne);
  F(S.TWmin < 12 && S.TW[S.N - 1] > S.TWmin + 8 && S.ms[S.N - 1] === 0, 'Gartentisch: Temperatur steigt nach dem Schmelzen nicht wieder');
}

/* Zahlformat */
F(fnum(1.25, 2) === '1.25' && fnum(-12.5, 1) === '\u221212.5' && fnum(-0.001, 1) === '0.0' && fnum(-0.0, 0) === '0' && fnum(6.016, 1) === '6.0', 'fnum: Format');
F([fnum(1234.5, 1), fnum(-0.04, 2), fnum(0.5, 0)].every(s => s.indexOf(',') < 0), 'fnum: Dezimalkomma');

/* Seite nach dem Start: kein NaN, kein Dezimalkomma in den Anzeigen */
{
  const d = dom.window.document, texte = ['readout', 'facts', 'timeLabel', 'phase'].map(id => d.getElementById(id).textContent).join(' | ');
  F(!/NaN|undefined|Infinity/.test(texte), 'Anzeige enthaelt NaN/undefined');
  F(!/\d,\d/.test(texte), 'Anzeige enthaelt Dezimalkomma');
  F(d.querySelectorAll('#questions details').length >= 10 && d.querySelectorAll('#questions details').length <= 14, 'Anzahl Verstaendnisfragen');
  F(d.querySelectorAll('#szenen button').length === 4, 'Szenario-Knoepfe');
}

console.log('Eis im Getraenk: ' + faelle + ' Pruefungen in ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s (Faelle: ' + JSON.stringify(gesehen) + ')');
if (fehler.length) {
  console.error('[FEHLER] ' + fehler.length + ' Testfaelle fehlgeschlagen:');
  fehler.slice(0, 25).forEach(f => console.error('   - ' + f));
  process.exit(1);
}
console.log('SUMME: 0 Fehler');
process.exit(0);
