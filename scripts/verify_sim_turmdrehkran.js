#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Automatische Tests fuer die Simulation Turmdrehkran
   (simulationen/turmdrehkran.html).

   Laedt die Seite in jsdom, fuehrt das Seitenskript aus und prueft das
   Modell von aussen gegen eine eigene, unabhaengige Rechnung:
     - Kraeftegleichgewicht: F_A + F_B = Gesamtgewicht bei jeder Katzstellung
       (die Seite rechnet F_A aus den Momenten um B, F_B aus denen um A)
     - Momentengleichgewicht um A, um B und um drei weitere Bezugspunkte
     - F_A(x), F_B(x) sind Geraden mit Steigung -F_L/b bzw. +F_L/b
     - Standmoment um B unabhaengig von x, Kippmoment waechst mit F_L je Meter
     - Kippgrenze x_K: F_A = 0 und S = 1; Grenze der Reserve x_S: S = S_min;
       Kippen nach hinten x_R: F_B = 0
     - Zustaende (rueck / sicher / warn / kipp) passen zu den Vorzeichen
     - Traglastkurve: die Last m_max(x) eingesetzt ergibt genau S = S_min,
       die Kipplast genau F_A = 0; beide fallen nach aussen ab
     - Monotonie: mehr Gegengewicht hebt die Kipplast vorn und senkt die
       Standsicherheit hinten; groessere Spurweite hebt die Kipplast
     - Szenarien und die Zahlen der Verstaendnisfragen
     - Zahlformat mit Dezimalpunkt, kein NaN in Zeitreihen und Anzeige

   Aufruf vom Repo-Root:  node scripts/verify_sim_turmdrehkran.js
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

const datei = path.join(__dirname, '..', 'simulationen', 'turmdrehkran.html');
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
  dom.window.eval(skripte[0].textContent +
    '\n;window.__kran = { model, lage, traglast, bilanz, fnum, zahl, KRAN, SZENARIEN, P, setSzenario, setX, setPivot, questions };');
} catch (e) {
  console.error('[FEHLER] Seitenskript laeuft nicht: ' + e.message);
  process.exit(1);
}
const { model, traglast, fnum, zahl, KRAN, SZENARIEN, setSzenario, setX, setPivot, questions } = dom.window.__kran;
const g = 9.81;

const fehler = []; let faelle = 0;
const F = (ok, was) => { faelle++; if (!ok) fehler.push(was); };
const nah = (a, b, tol = 1e-9) => Math.abs(a - b) <= tol * Math.max(1, Math.abs(a), Math.abs(b));
const t0 = Date.now();

/* Eigene Rechnung: Kraefte (kN) und Orte (m) aus den Parametern, ohne die Seite. */
function eigen(p, x) {
  const kr = [
    { F: p.mT * g, x: 0 },
    { F: KRAN.lamAu * p.L * g, x: p.L / 2 },
    { F: KRAN.mGa * g, x: -KRAN.LGa / 2 },
    { F: p.mGG * g, x: -KRAN.xGg },
    { F: (p.mL + KRAN.mK) * g, x }
  ];
  const W = kr.reduce((s, k) => s + k.F, 0);
  const M0 = kr.reduce((s, k) => s + k.F * k.x, 0);      // Summe F·x um die Turmachse
  const xA = -p.b / 2, xB = p.b / 2;
  // zwei Gleichungen: FA + FB = W und FA·xA + FB·xB = M0
  const FB = (M0 - W * xA) / p.b, FA = W - FB;
  let st = 0, ki = 0, stA = 0, kiA = 0;
  for (const k of kr) {
    if (k.x < xB) st += k.F * (xB - k.x); else ki += k.F * (k.x - xB);
    if (k.x > xA) stA += k.F * (k.x - xA); else kiA += k.F * (xA - k.x);
  }
  return { kr, W, FA, FB, st, ki, stA, kiA, xA, xB };
}

let nRaster = 0;
for (const mL of [0, 3, 8, 10]) for (const mGG of [0, 12, 23, 30]) for (const b of [4, 6, 8])
for (const L of [30, 40, 60]) for (const mT of [20, 30, 60]) for (const S of [1, 1.5, 2]) {
  nRaster++;
  const p = { mL, mGG, b, L, S, mT }, s = model(p), w = `mL=${mL} mGG=${mGG} b=${b} L=${L} mT=${mT} S=${S}`;
  const FL = (mL + KRAN.mK) * g;
  let ok = { sum: true, ma: true, mb: true, mp: true, nan: true, gerade: true, st: true, zust: true, tk: true };
  for (let i = 0; i < s.N; i += 20) {
    const x = s.x[i], e = eigen(p, x), q = s.bei(x);
    if (!nah(s.FA[i] + s.FB[i], e.W) || !nah(s.Fges[i], e.W)) ok.sum = false;
    if (!nah(s.FA[i], e.FA, 1e-8) || !nah(s.FB[i], e.FB, 1e-8)) ok.ma = false;
    if (!nah(s.MSt[i], e.st, 1e-8) || !nah(s.MKi[i], e.ki, 1e-8) || !nah(s.MStA[i], e.stA, 1e-8) || !nah(s.MKiAarr[i], e.kiA, 1e-8)) ok.mb = false;
    // Momentensumme um beliebige Punkte (linksdrehend positiv): Auflager nach oben, Gewichte nach unten
    for (const xP of [e.xA, e.xB, -20, 0, 55.5]) {
      let M = s.FA[i] * (e.xA - xP) + s.FB[i] * (e.xB - xP);
      for (const k of e.kr) M -= k.F * (k.x - xP);
      if (Math.abs(M) > 1e-6 * e.W) ok.mp = false;
    }
    for (const arr of [s.x, s.t, s.FA, s.FB, s.MSt, s.MKi, s.FAb, s.FBb, s.SB, s.mMax, s.mKipp, s.mLast]) if (!Number.isFinite(arr[i])) ok.nan = false;
    // Zustand gegen die Vorzeichen der eigenen Rechnung
    const tol = 1e-6 * e.W;
    const soll = e.FB < -tol ? 'rueck' : e.FA <= tol ? 'kipp' : (e.st < S * e.ki - tol ? 'warn' : 'sicher');
    const knapp = Math.abs(e.FB) < 10 * tol || Math.abs(e.FA) < 10 * tol || Math.abs(e.st - S * e.ki) < 10 * tol;
    if (!knapp && q.zustand !== soll) ok.zust = false;
    if (q.FAeff < 0 || q.FBeff < 0 || !nah(q.FAeff + q.FBeff, e.W)) ok.zust = false;
    // Traglastkurve: Last eingesetzt ergibt die verlangte Standsicherheit bzw. F_A = 0
    const mm = s.mMax[i], mk = s.mKipp[i];
    if (mm > 0) { const e2 = eigen({ ...p, mL: mm }, x); if (!nah(e2.st / e2.ki, S, 1e-8)) ok.tk = false; }
    if (mk > 0) { const e3 = eigen({ ...p, mL: mk }, x); if (Math.abs(e3.FA) > 1e-6 * e3.W) ok.tk = false; }
    if (i % 140 === 0 && !nah(traglast(p, x, S), mm, 1e-9)) ok.tk = false;
    if (i >= 40) {
      const d1 = s.FA[i] - s.FA[i - 20], d0 = s.FA[i - 20] - s.FA[i - 40];
      if (Math.abs(d1 - d0) > 1e-7 * e.W) ok.gerade = false;
      const dx = s.x[i] - s.x[i - 20];
      if (!nah(d1 / dx, -FL / b, 1e-7) || !nah((s.FB[i] - s.FB[i - 20]) / dx, FL / b, 1e-7)) ok.gerade = false;
      if (!nah((s.MKi[i] - s.MKi[i - 20]) / dx, FL, 1e-7) || s.MSt[i] !== s.MSt[0]) ok.st = false;
      if (s.mMax[i] > s.mMax[i - 20] + 1e-12 && s.mMax[i - 20] > -KRAN.mK) ok.tk = false;
    }
  }
  F(ok.sum, w + ': F_A + F_B ungleich Gesamtgewicht');
  F(ok.ma, w + ': Auflagerkraefte weichen von der eigenen Rechnung ab');
  F(ok.mb, w + ': Stand- oder Kippmoment falsch');
  F(ok.mp, w + ': Momentensumme um einen Bezugspunkt nicht null');
  F(ok.nan, w + ': NaN oder unendlich in einer Zeitreihe');
  F(ok.gerade, w + ': F_A(x) / F_B(x) keine Geraden mit Steigung F_L/b');
  F(ok.st, w + ': Standmoment nicht konstant oder Kippmoment nicht linear');
  F(ok.zust, w + ': Zustand passt nicht zu den Auflagerkraeften');
  F(ok.tk, w + ': Traglastkurve stimmt nicht mit der Kippbedingung');
  // Grenzstellen
  const eK = eigen(p, s.xK), eS = eigen(p, s.xS), eR = eigen(p, s.xR);
  F(Math.abs(eK.FA) < 1e-6 * eK.W && nah(eK.st, eK.ki, 1e-8), w + ': x_K ist nicht die Kippgrenze (F_A = 0)');
  // liegt x_S innerhalb der Spur (links von B), zaehlt die Last dort zum Standmoment: nur ausserhalb pruefen
  if (s.xS > eS.xB + 1e-9) F(nah(eS.st, S * eS.ki, 1e-8), w + ': x_S erfuellt M_Stand = S_min · M_Kipp nicht');
  F(Math.abs(eR.FB) < 1e-6 * eR.W, w + ': x_R ist nicht die Grenze nach hinten (F_B = 0)');
  F(nah(s.xStop, Math.min(L, Math.max(KRAN.xMin, s.xK))) && s.horizon >= 0 && nah(s.horizon, (s.xStop - KRAN.xMin) / KRAN.vK), w + ': Ende der Katzfahrt');
  F(nah(s.W, s.mGes * g) && nah(s.W, eK.W), w + ': Gesamtgewicht');
  // Monotonie in den Parametern
  const kipp = q => q.mKipp[q.N - 1];
  F(kipp(model({ ...p, mGG: mGG + 2 })) > kipp(s), w + ': mehr Gegengewicht hebt die Kipplast nicht');
  F(kipp(model({ ...p, b: b + 0.5 })) > kipp(s), w + ': groessere Spurweite hebt die Kipplast nicht');
  F(kipp(model({ ...p, mT: mT + 5 })) > kipp(s), w + ': schwererer Turm hebt die Kipplast nicht');
  F(model({ ...p, mGG: mGG + 2 }).bei(10).SA < s.bei(10).SA, w + ': mehr Gegengewicht senkt die Standsicherheit hinten nicht');
  F(model({ ...p, S: S + 0.25 }).mMax[350] < s.mMax[350] || s.mMax[350] <= -KRAN.mK, w + ': groesserer Sicherheitsfaktor senkt die Traglast nicht');
  if (S === 1) F(nah(s.mMax[350], s.mKipp[350]) && nah(s.xS, s.xK), w + ': bei S_min = 1 faellt die Traglastkurve nicht mit der Kippgrenze zusammen');
}

/* Szenarien und die Zahlen, die in den Verstaendnisfragen stehen */
const sz = id => model(SZENARIEN.find(e => e.id === id).p);
const std = sz('std'), schwer = sz('schwer'), ohne = sz('ohne'), zuviel = sz('zuviel');
const r = (v, n) => Number(v.toFixed(n));
F(SZENARIEN.length >= 2 && SZENARIEN.length <= 4, 'Zahl der Szenarien');
F(r(std.W, 0) === 504 && r(std.mGes, 1) === 51.4, 'Standard: Gesamtgewicht 504 kN, 51.4 t');
F(r(std.bei(5).FA, 0) === 329 && r(std.bei(5).FB, 0) === 175, 'Standard: Auflagerkraefte bei x = 5 m');
F(r(std.bei(40).FA, 0) === 134 && r(std.bei(40).FB, 0) === 370, 'Standard: Auflagerkraefte bei x = 40 m');
F(r(std.FL, 1) === 33.4 && r(std.bei(10).ML, 0) === 233 && r(std.bei(40).ML, 0) === 1234, 'Standard: Lastmoment bei 10 m und 40 m');
F(r(std.MStB, 0) === 2708 && r(std.MAuB, 0) === 667, 'Standard: Standmoment 2708 kN·m, Auslegermoment 667 kN·m');
F(r(std.bei(40).MStA, 0) === 3220 && r(std.MKiA, 0) === 1001, 'Standard: Momente um A bei x = 40 m');
F(std.xK > 40 && r(std.xS, 1) === 37.1 && std.bei(30).zustand === 'sicher' && std.bei(39).zustand === 'warn', 'Standard: sicher bis 37.1 m, dann unter dem Sicherheitsfaktor, kein Kippen');
F(r(std.mMax[std.N - 1], 2) === 2.74 && r(std.mKipp[std.N - 1], 2) === 5.22 && r(traglast(SZENARIEN[0].p, 20, 1.5), 2) === 6.42, 'Standard: Traglast 2.74 t / 6.42 t, Kipplast 5.22 t');
F(r(schwer.FL, 1) === 82.4 && r(schwer.xK, 1) === 27.8 && nah(schwer.xStop, schwer.xK) && schwer.bei(schwer.xStop).zustand === 'kipp', 'Zu schwer: Kippgrenze bei 27.8 m');
F(r(ohne.MStB, 0) === 1059 && r(ohne.mKipp[ohne.N - 1], 2) === 0.68 && r(ohne.xK, 1) === 19.7, 'Ohne Gegengewicht: 1059 kN·m, Kipplast 0.68 t, Kippgrenze 19.7 m');
F(r(zuviel.MKiA, 0) === 1864 && r(zuviel.bei(5).MStA, 0) === 1817 && r(zuviel.xR, 1) === 17.0 && zuviel.bei(5).zustand === 'rueck' && zuviel.bei(20).zustand === 'sicher', 'Zu viel Gegengewicht: kippt nach hinten bis 17.0 m');
F(r(model({ ...SZENARIEN[0].p, b: 4 }).mKipp[700], 2) === 3.81 && r(model({ ...SZENARIEN[0].p, b: 8 }).mKipp[700], 2) === 6.71, 'Spurweite 4 m / 8 m: Kipplast 3.81 t / 6.71 t');
F(r(model({ ...SZENARIEN[0].p, L: 60 }).MAuB, 0) === 1589, 'Ausleger 60 m: Kippmoment 1589 kN·m');
F(questions.length >= 10 && questions.length <= 14, 'Zahl der Verstaendnisfragen (10 bis 14)');

/* Anzeige: Zahlformat, kein NaN, Momentenbilanz im DOM */
F(fnum(1.25, 2) === '1.25' && fnum(-12.5, 1).indexOf(',') < 0 && zahl(-3.5, 1) === '−3.5', 'fnum/zahl: Zahlformat');
const doc = dom.window.document;
const anzeigeOk = () => {
  const t = ['readout', 'facts', 'eqLine', 'timeLabel', 'phase', 'mainSvg', 'bChart'].map(id => doc.getElementById(id).textContent).join(' ');
  return !/NaN|undefined|Infinity/.test(t) && !/\d,\d/.test(t);
};
for (const sc of SZENARIEN) for (const pv of ['A', 'B']) for (const x of [0, 12.3, 27, 99]) {
  setSzenario(sc.id); setPivot(pv); setX(x);
  F(anzeigeOk(), `Anzeige ${sc.id} Drehpunkt ${pv} x=${x}: NaN, undefined oder Dezimalkomma`);
}
setSzenario('std'); setPivot('B'); setX(40);
F(/134 kN/.test(doc.getElementById('readout').textContent) && /370 kN/.test(doc.getElementById('readout').textContent) && /504 kN/.test(doc.getElementById('readout').textContent), 'Momentanwerte bei x = 40 m');
{ // Momentenbilanz: im Gleichgewicht links = rechts, um A wie um B
  const { bilanz } = dom.window.__kran;
  for (const pv of ['A', 'B']) { const B = bilanz(std.bei(22), pv); /* die Seite steht auf dem Szenario «std» */ F(nah(B.ML, B.MR, 1e-9) && B.ML > 0, 'Momentenbilanz um ' + pv + ' nicht ausgeglichen'); }
}

console.log('Turmdrehkran: ' + faelle + ' Pruefungen (' + nRaster + ' Parametersaetze) in ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s');
if (fehler.length) {
  console.error('[FEHLER] ' + fehler.length + ' Testfaelle fehlgeschlagen:');
  fehler.slice(0, 25).forEach(f => console.error('   - ' + f));
  process.exit(1);
}
console.log('SUMME: 0 Fehler');
process.exit(0);
