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
     - Kippgrenze x_K: F_A = 0 und S = 1; Grenze der Reserve x_S: mit der
       S_min-fachen Last am Haken gerade F_A = 0; Kippen nach hinten x_R: F_B = 0
     - Zustaende (rueck / sicher / warn / kipp) passen zu den Vorzeichen
     - Traglastkurve: die S_min-fache Last m_max(x) eingesetzt ergibt genau
       F_A = 0 (Lastfaktor wie ISO 4304, Fall I), die Kipplast ebenso; beide
       fallen nach aussen ab
     - Krandaten = Datenblatt Potain MDT 98 (EN 14439 C25-D25): Auslegergewicht,
       Gegenballast, Spitzenlast je Auslegerlaenge, Laufkatze, Katzfahrt;
       die Kipplast des Modells liegt ueberall ueber der Traglast des Herstellers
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
    '\n;window.__kran = { model, lage, traglast, bilanz, fnum, zahl, KRAN, SZENARIEN, P, setSzenario, setX, setPivot, questions, AUSLEGER, GEGENBALLAST, SPITZENLAST, HERSTELLER };');
} catch (e) {
  console.error('[FEHLER] Seitenskript laeuft nicht: ' + e.message);
  process.exit(1);
}
const { model, traglast, fnum, zahl, KRAN, SZENARIEN, setSzenario, setX, setPivot, questions, AUSLEGER, GEGENBALLAST, SPITZENLAST, HERSTELLER } = dom.window.__kran;
const g = 9.81;

const fehler = []; let faelle = 0;
const F = (ok, was) => { faelle++; if (!ok) fehler.push(was); };
const nah = (a, b, tol = 1e-9) => Math.abs(a - b) <= tol * Math.max(1, Math.abs(a), Math.abs(b));
const t0 = Date.now();

/* Datenblatt Potain MDT 98, Fassung EN 14439 C25-D25 (Manitowoc, 2009), einzelne Laufkatze —
   hier ein zweites Mal von Hand abgeschrieben, unabhaengig von der Seite. Massen in t. */
const DB = {
  ausleger: { 25: 6.045, 30: 6.330, 35: 6.585, 40: 6.935, 45: 7.225, 50: 7.465, 55: 7.660 },
  gegenballast: { 25: 10.8, 30: 11.9, 35: 13.0, 40: 14.1, 45: 15.2, 50: 16.3, 55: 17.4 },
  spitzenlast: { 25: 4, 30: 3.2, 35: 2.6, 40: 2.15, 45: 1.8, 50: 1.45, 55: 1.05 },
  kurve40: [[17, 6], [20, 5], [22, 4.4], [25, 3.8], [27, 3.5], [30.3, 3], [30.8, 3], [32, 2.85], [35, 2.55], [37, 2.4], [40, 2.15]],
  katze: 0.260, hubflasche: 0.290, gegenausleger: 5.73, heck: 13.64, katzfahrt: 79 /* m/min */, grundballast: 30
};

/* Eigene Rechnung: Kraefte (kN) und Orte (m) aus den Parametern, ohne die Seite.
   faktor vervielfacht nur die Last am Haken (Laufkatze und Hubflasche zaehlen einfach). */
function eigen(p, x, faktor = 1) {
  const kr = [
    { F: p.mT * g, x: 0 },
    { F: DB.ausleger[p.L] * g, x: p.L / 3 },
    { F: 5.7 * g, x: -13.6 / 2 },
    { F: p.mGG * g, x: -12 },
    { F: (faktor * p.mL + 0.55) * g, x }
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
for (const mL of [0, 2.15, 6, 10]) for (const mGG of [0, 14.1, 20, 30]) for (const b of [3, 4.5, 7])
for (const L of [25, 40, 55]) for (const mT of [20, 46, 80]) for (const S of [1, 1.5, 2]) {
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
    for (const arr of [s.x, s.t, s.FA, s.FB, s.MSt, s.MKi, s.FAb, s.FBb, s.mMax, s.mKipp, s.mLast]) if (!Number.isFinite(arr[i])) ok.nan = false;
    // Zustand gegen die Vorzeichen der eigenen Rechnung
    const tol = 1e-6 * e.W;
    const eS1 = eigen(p, x, S);                      // derselbe Kran mit der S-fachen Last am Haken
    const soll = e.FB < -tol ? 'rueck' : e.FA <= tol ? 'kipp' : (eS1.FA < -tol / b ? 'warn' : 'sicher');
    const knapp = Math.abs(e.FB) < 10 * tol || Math.abs(e.FA) < 10 * tol || Math.abs(eS1.FA) < 10 * tol;
    if (q.zustand !== 'rueck' && mL > 0 && x > e.xB + 1e-9) { const eQ = eigen(p, x, q.S); if (Math.abs(eQ.FA) > 1e-6 * eQ.W) ok.zust = false; }
    if (!knapp && q.zustand !== soll) ok.zust = false;
    if (q.FAeff < 0 || q.FBeff < 0 || !nah(q.FAeff + q.FBeff, e.W)) ok.zust = false;
    // Traglastkurve: Last eingesetzt ergibt die verlangte Standsicherheit bzw. F_A = 0
    const mm = s.mMax[i], mk = s.mKipp[i];
    if (mm > 0) { const e2 = eigen({ ...p, mL: mm }, x, S); if (Math.abs(e2.FA) > 1e-6 * e2.W) ok.tk = false; }
    if (!nah(mm * S, mk, 1e-9)) ok.tk = false;
    if (mk > 0) { const e3 = eigen({ ...p, mL: mk }, x); if (Math.abs(e3.FA) > 1e-6 * e3.W) ok.tk = false; }
    if (i % 140 === 0 && !nah(traglast(p, x, S), mm, 1e-9)) ok.tk = false;
    if (i >= 40) {
      const d1 = s.FA[i] - s.FA[i - 20], d0 = s.FA[i - 20] - s.FA[i - 40];
      if (Math.abs(d1 - d0) > 1e-7 * e.W) ok.gerade = false;
      const dx = s.x[i] - s.x[i - 20];
      if (!nah(d1 / dx, -FL / b, 1e-7) || !nah((s.FB[i] - s.FB[i - 20]) / dx, FL / b, 1e-7)) ok.gerade = false;
      if (!nah((s.MKi[i] - s.MKi[i - 20]) / dx, FL, 1e-7) || s.MSt[i] !== s.MSt[0]) ok.st = false;
      if (s.mKipp[i] > s.mKipp[i - 20] + 1e-12 && s.mKipp[i - 20] > -KRAN.mK) ok.tk = false;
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
  { const eS2 = eigen(p, s.xS, S); F(Math.abs(eS2.FA) < 1e-6 * eS2.W, w + ': bei x_S kippt der Kran mit der S_min-fachen Last nicht gerade'); }
  F(Math.abs(eR.FB) < 1e-6 * eR.W, w + ': x_R ist nicht die Grenze nach hinten (F_B = 0)');
  F(nah(s.xStop, Math.min(L, Math.max(KRAN.xMin, s.xK))) && s.horizon >= 0 && nah(s.horizon, (s.xStop - KRAN.xMin) / KRAN.vK), w + ': Ende der Katzfahrt');
  F(nah(s.W, s.mGes * g) && nah(s.W, eK.W), w + ': Gesamtgewicht');
  // Monotonie in den Parametern
  const kipp = q => q.mKipp[q.N - 1];
  F(kipp(model({ ...p, mGG: mGG + 2 })) > kipp(s), w + ': mehr Gegengewicht hebt die Kipplast nicht');
  F(kipp(model({ ...p, b: b + 0.5 })) > kipp(s), w + ': groessere Stuetzweite hebt die Kipplast nicht');
  F(kipp(model({ ...p, mT: mT + 5 })) > kipp(s), w + ': schwererer Turm hebt die Kipplast nicht');
  F(model({ ...p, mGG: mGG + 2 }).bei(10).SA < s.bei(10).SA, w + ': mehr Gegengewicht senkt die Standsicherheit hinten nicht');
  F(model({ ...p, S: S + 0.25 }).mMax[350] < s.mMax[350] || s.mKipp[350] <= 0, w + ': groesserer Sicherheitsfaktor senkt die Traglast nicht');
  if (S === 1) F(nah(s.mMax[350], s.mKipp[350]) && nah(s.xS, s.xK), w + ': bei S_min = 1 faellt die Traglastkurve nicht mit der Kippgrenze zusammen');
}

/* Szenarien und die Zahlen, die in den Verstaendnisfragen stehen */
const sz = id => model(SZENARIEN.find(e => e.id === id).p);
const std = sz('std'), schwer = sz('schwer'), ohne = sz('ohne'), zuviel = sz('zuviel');
const r = (v, n) => Number(v.toFixed(n));
F(SZENARIEN.length >= 2 && SZENARIEN.length <= 4, 'Zahl der Szenarien');
F(r(std.W, 0) === 740 && r(std.mGes, 1) === 75.4, 'Standard: Gesamtgewicht 740 kN, 75.4 t');
F(r(std.bei(5).FA, 0) === 592 && r(std.bei(5).FB, 0) === 148, 'Standard: Auflagerkraefte bei x = 5 m');
F(r(std.bei(40).FA, 0) === 386 && r(std.bei(40).FB, 0) === 354, 'Standard: Auflagerkraefte bei x = 40 m');
F(r(std.FL, 1) === 26.5 && r(std.bei(10).ML, 0) === 205 && r(std.bei(40).ML, 0) === 1000, 'Standard: Lastmoment bei 10 m und 40 m');
F(r(std.MStB, 0) === 3492 && r(std.MAuB, 0) === 754 && r(std.teile[0].F, 0) === 451 && r(std.teile[0].F * 2.25, 0) === 1015, 'Standard: Standmoment 3492 kN·m, Auslegermoment 754 kN·m, Turm 451 kN / 1015 kN·m');
F(r(std.teile[3].F, 1) === 138.3 && r(std.teile[3].F * 14.25, 0) === 1971, 'Standard: Gegengewicht 138.3 kN, Moment um B 1971 kN·m');
F(r(std.bei(40).MStA, 0) === 3195 && r(std.MKiA, 0) === 1603, 'Standard: Momente um A bei x = 40 m');
F(std.xK > 40 && std.xS > 40 && std.bei(5).zustand === 'sicher' && std.bei(40).zustand === 'sicher' && nah(std.xStop, 40), 'Standard: bis zur Spitze sicher, kein Kippen');
F(r(std.mMax[std.N - 1], 2) === 4.56 && r(std.mKipp[std.N - 1], 2) === 6.84 && r(traglast(SZENARIEN[0].p, 20, 1.5), 2) === 10.12, 'Standard: Traglast 4.56 t / 10.12 t, Kipplast 6.84 t');
F(r(std.bei(40).S, 2) === 3.18 && nah(std.bei(40).S, std.mKipp[std.N - 1] / 2.15, 1e-9), 'Standard: Sicherheit S = Kipplast / Last an der Spitze');
F(schwer.xK > 40 && r(schwer.xS, 1) === 31.5 && schwer.bei(30).zustand === 'sicher' && schwer.bei(33).zustand === 'warn' && schwer.bei(40).zustand === 'warn' && nah(schwer.xStop, 40), 'Hoechstlast 6 t: sicher bis 31.5 m, dann unter dem Sicherheitsfaktor, kein Kippen');
F(r(ohne.MStB, 0) === 1521 && r(ohne.mKipp[ohne.N - 1], 2) === 1.52 && r(ohne.xK, 1) === 31.2 && nah(ohne.xStop, ohne.xK) && ohne.bei(ohne.xStop).zustand === 'kipp', 'Ohne Gegengewicht: 1521 kN·m, Kipplast 1.52 t, Kippgrenze 31.2 m');
F(r(zuviel.MKiA, 0) === 2167 && r(zuviel.bei(5).MStA, 0) === 2115 && r(zuviel.xR, 1) === 14.8 && zuviel.bei(5).zustand === 'rueck' && zuviel.bei(20).zustand === 'sicher', 'Zu viel Gegengewicht: kippt nach hinten bis 14.8 m');
F(r(model({ ...SZENARIEN[0].p, b: 3.8 }).mKipp[700], 2) === 6.11 && r(model({ ...SZENARIEN[0].p, b: 6 }).mKipp[700], 2) === 8.47, 'Stuetzweite 3.8 m / 6 m: Kipplast 6.11 t / 8.47 t');
{ const lang = model({ ...SZENARIEN[0].p, L: 55 });
  F(Math.abs(lang.MAuB - 1210) < 5 && Math.abs(std.MAuB - 750) < 5 && r(lang.teile[1].F, 1) === 75.1 && r(std.teile[1].F, 1) === 68.0 && r(traglast({ ...SZENARIEN[0].p, L: 55 }, 40, 1), 2) === 5.62, 'Ausleger 55 m: Kippmoment rund 1210 kN·m, Kipplast bei 40 m 5.62 t'); }

/* Krandaten gegen das Datenblatt (zweite Abschrift oben) */
for (const L of [25, 30, 35, 40, 45, 50, 55]) {
  F(AUSLEGER[L] === DB.ausleger[L] && GEGENBALLAST[L] === DB.gegenballast[L] && SPITZENLAST[L] === DB.spitzenlast[L], 'Datenblatt: Werte zum Ausleger von ' + L + ' m');
  // der Kran, wie ihn das Datenblatt aufbaut: Kipplast des Modells ueber der Traglast des Herstellers, nach hinten standsicher
  const m = model({ mL: DB.spitzenlast[L], mGG: DB.gegenballast[L], b: 4.5, L, S: 1.5, mT: 46 });
  F(m.mKipp[m.N - 1] > 1.5 * DB.spitzenlast[L] && m.bei(L).zustand === 'sicher', 'Datenblatt-Aufbau ' + L + ' m: Modell traegt die Spitzenlast des Herstellers nicht mit Faktor 1.5');
  const leer = model({ mL: 0, mGG: DB.gegenballast[L], b: 4.5, L, S: 1.5, mT: 46 });
  F(leer.bei(5).zustand === 'sicher' && leer.xR < 5, 'Datenblatt-Aufbau ' + L + ' m: Modell kippt leer nach hinten');
}
F(nah(KRAN.vK * 60, DB.katzfahrt) && nah(KRAN.mK, DB.katze + DB.hubflasche) && Math.abs(KRAN.mGa - DB.gegenausleger) < 0.05 && Math.abs(KRAN.LGa - DB.heck) < 0.05 && KRAN.xGg < KRAN.LGa, 'Datenblatt: Katzfahrt 79 m/min, Laufkatze + Hubflasche 0.55 t, Gegenausleger');
F(HERSTELLER.L === 40 && HERSTELLER.mGG === DB.gegenballast[40] && HERSTELLER.b === 4.5 && HERSTELLER.mT === DB.grundballast + 16, 'Datenblatt: Grundeinstellung');
F(JSON.stringify(HERSTELLER.kurve.slice(1)) === JSON.stringify(DB.kurve40) && HERSTELLER.kurve[0][1] === 6, 'Datenblatt: Traglastkurve 40 m');
F(Object.keys(std.teile).length === 4 && SZENARIEN[0].p.mL === DB.spitzenlast[40] && SZENARIEN[1].p.mL === 6, 'Szenarien: Spitzenlast und Hoechstlast des Datenblatts');
for (const [x, t] of DB.kurve40) F(traglast(SZENARIEN[0].p, x, 1.5) > t && traglast(SZENARIEN[0].p, x, 1) > 1.5 * t, 'Grundeinstellung: Traglast des Modells bei ' + x + ' m nicht ueber der des Herstellers');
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
{ const t = doc.getElementById('readout').textContent; F(/386 kN/.test(t) && /354 kN/.test(t) && /740 kN/.test(t) && /1000 kNm/.test(t) && /3\.18/.test(t), 'Momentanwerte bei x = 40 m'); }
setSzenario('zuviel'); setX(5);
F(/Kippen\s*–/.test(doc.getElementById('readout').textContent), 'Sicherheit ohne Last / beim Kippen nach hinten als Strich');
F(!/Hersteller/.test(doc.getElementById('tChart').textContent), 'Herstellerkurve nur in der Grundeinstellung');
setSzenario('std');
F(/Hersteller/.test(doc.getElementById('tChart').textContent) && /Hersteller erlaubt dort 2\.15 t/.test(doc.getElementById('facts').textContent), 'Herstellerkurve und Spitzenlast in der Grundeinstellung');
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
