#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Automatische Tests fuer die Simulation Anhalteweg
   (simulationen/anhalteweg.html).

   Laedt die Seite in jsdom, fuehrt das Seitenskript aus und prueft das
   Modell von aussen gegen unabhaengig hier gerechnete Formeln:
     - Reaktionsweg s_R = v0 t_R, Bremsweg s_B = v0^2 / (2|a|),
       Bremszeit v0/|a|, Anhalteweg s_A = s_R + s_B (v0 aus km/h : 3.6)
     - Proportionalitaeten: doppeltes v0 -> doppelter Reaktionsweg,
       vierfacher Bremsweg; doppelte Reaktionszeit -> s_B unveraendert
     - Aufprall genau dann, wenn s_A > d; Restgeschwindigkeit aus
       v^2 = v0^2 + 2 a (d - s_R); waehrend der Reaktionszeit v = v0;
       Fallhoehe v^2 / (2 g); Zeitpunkt des Aufpralls
     - Zeitreihen: s(t) ist das Integral von v(t) (Trapezregel,
       Flaeche unter v(t) = Weg), v nie negativ und nie zunehmend,
       s nie abnehmend und nie hinter dem Hindernis, a nur 0 oder -|a|,
       Stetigkeit von s und v an der Phasengrenze
     - zeitlose Gleichung: vVonS(s(t)) = v(t); tVonS kehrt s(t) um
     - Beispiel der Seite (50 km/h, 1.0 s, 9.8 m/s^2: 23.73 m; bei 20 m
       Aufprall mit 31 km/h) und alle vier Szenarien der Seite
     - Richtwerte gegen ihre Quellen: Tabelle der BFU («Bremsweg-
       berechnungen», 2 s, Reibungszahl 1.00 / 0.75), Schneebremsweg des
       TCS-Winterreifentests 2026, Reibungszahl 0.1 auf Eis; Regler-
       bereiche, Quellenblock, Szenarien nur mit Fahrbahn-Richtwerten
     - v(s)-Diagramm: die Wegachse verraet den Ausgang nicht vor dem Ende
     - Vergleichsfahrzeug unterscheidet sich in genau einer Groesse
     - Zahlformat mit Dezimalpunkt, kein NaN, kein «-0.00»
     - Seite nach dem Start: keine NaN/undefined/Dezimalkomma im DOM,
       Fragenzahl, Seite startet pausiert bei t = 0

   Aufruf vom Repo-Root:  node scripts/verify_sim_anhalteweg.js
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

const datei = path.join(__dirname, '..', 'simulationen', 'anhalteweg.html');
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
  // Seitenskript laeuft im strikten Modus; seine Funktionen fuer den Test herausreichen
  dom.window.eval(skripte[0].textContent +
    '\n;window.__awModell = { model, zustand, bahn, vVonS, tVonS, vergleich, simulate, fnum, P, SZENARIEN, BAHNEN, questions,' +
    ' lage: () => ({ tNow, playing }), setTime, rebuild, sAchse, weit: () => sim.sWeit, ganz: x => { ganzOn = x; } };');
} catch (e) {
  console.error('[FEHLER] Seitenskript laeuft nicht: ' + e.message);
  process.exit(1);
}
const M = dom.window.__awModell;
const { model, zustand, vVonS, tVonS, vergleich, simulate, fnum } = M;
const g = 9.81;

const fehler = []; let faelle = 0;
const F = (ok, was) => { faelle++; if (!ok) fehler.push(was); };
const rel = (a, b) => Math.abs(a - b) / Math.max(1e-9, Math.abs(b));
const t0 = Date.now();

/* ── 1 · Kennwerte ueber ein Parameterraster ── */
for (const v0kmh of [10, 30, 50, 80, 100, 120, 140]) for (const tR of [0.2, 0.5, 1, 1.8, 3])
for (const aB of [1, 2.5, 5, 8, 10]) for (const d of [5, 13, 20, 30, 60, 110, 200]) {
  const p = { v0kmh, tR, aB, d }, S = model(p), w = `v0=${v0kmh} tR=${tR} a=-${aB} d=${d}`;
  const v0 = v0kmh / 3.6, sR = v0 * tR, sB = v0 * v0 / (2 * aB), sA = sR + sB;
  F(rel(S.v0, v0) < 1e-12, w + ': Umrechnung km/h -> m/s');
  F(rel(S.sR, sR) < 1e-12, w + ': Reaktionsweg');
  F(rel(S.sB, sB) < 1e-12, w + ': Bremsweg');
  F(rel(S.sA, sA) < 1e-12, w + ': Anhalteweg');
  F(rel(S.tB, v0 / aB) < 1e-12 && rel(S.tStop, tR + v0 / aB) < 1e-12, w + ': Bremszeit');
  F(S.a === -aB, w + ': Vorzeichen der Bremsbeschleunigung');
  // Proportionalitaeten
  const S2 = model({ ...p, v0kmh: 2 * v0kmh });
  F(rel(S2.sR, 2 * S.sR) < 1e-12, w + ': Reaktionsweg nicht proportional zu v0');
  F(rel(S2.sB, 4 * S.sB) < 1e-12, w + ': Bremsweg nicht proportional zu v0^2');
  F(rel(S2.tB, 2 * S.tB) < 1e-12, w + ': Bremszeit nicht proportional zu v0');
  const S3 = model({ ...p, tR: 2 * tR });
  F(rel(S3.sR, 2 * S.sR) < 1e-12 && rel(S3.sB, S.sB) < 1e-12, w + ': doppelte Reaktionszeit');
  F(rel(model({ ...p, aB: 2 * aB }).sB, S.sB / 2) < 1e-12, w + ': Bremsweg nicht umgekehrt proportional zu |a|');

  // Aufprall oder Stillstand
  const crash = sA > d;
  F(S.crash === crash, w + ': Aufprall/Stillstand falsch entschieden');
  if (crash) {
    const vHit = d <= sR ? v0 : Math.sqrt(v0 * v0 - 2 * aB * (d - sR));
    const tHit = d <= sR ? d / v0 : tR + (v0 - vHit) / aB;
    F(rel(S.vHit, vHit) < 1e-9, w + ': Aufprallgeschwindigkeit');
    F(rel(S.tHit, tHit) < 1e-9 && S.tEnd === S.tHit, w + ': Aufprallzeit');
    F(S.crashInReaktion === (d <= sR), w + ': Aufprall in der Reaktionszeit');
    F(rel(S.hFall, vHit * vHit / (2 * g)) < 1e-9, w + ': Fallhoehen-Vergleich');
    F(S.vHit > 0 && S.vHit <= v0 + 1e-12, w + ': Aufprallgeschwindigkeit ausserhalb (0, v0]');
    F(Math.abs(S.sEnd - d) < 1e-12, w + ': Endlage beim Aufprall');
    // Probe ueber die Zeit: s(tHit) = d
    const b = M.bahn(S, S.tHit);
    F(Math.abs(b.s - d) < 1e-8 && Math.abs(b.v - vHit) < 1e-8, w + ': Bahn trifft das Hindernis nicht bei tHit');
  } else {
    F(Math.abs(S.rest - (d - sA)) < 1e-9 && S.rest >= 0, w + ': Restabstand');
    F(Math.abs(S.sEnd - sA) < 1e-12 && S.tEnd === S.tStop, w + ': Endlage im Stillstand');
    F(S.vHit === 0 && S.hFall === 0, w + ': Stillstand mit Aufprallwerten');
  }

  // Zeitreihen
  let ok = true, int = 0, dInt = 0, mono = true, aOk = true;
  for (let i = 0; i < S.N; i++) {
    if (![S.t[i], S.s[i], S.v[i], S.acc[i]].every(Number.isFinite)) ok = false;
    if (S.v[i] < 0 || S.s[i] < -1e-12 || S.s[i] > d + 1e-9) mono = false;
    if (i && (S.s[i] < S.s[i - 1] - 1e-12 || S.v[i] > S.v[i - 1] + 1e-12)) mono = false;
    if (!(S.acc[i] === 0 || S.acc[i] === -aB)) aOk = false;
  }
  F(ok, w + ': NaN in den Zeitreihen');
  F(mono, w + ': s nimmt ab, v nimmt zu oder Wertebereich verletzt');
  F(aOk, w + ': a(t) nimmt andere Werte als 0 und -|a| an');
  // Flaeche unter v(t) = Weg: fein integrieren ueber die exakte Zustandsfunktion (vor dem Ende)
  const n = 4000, tE = S.tEnd;
  for (let i = 0; i < n; i++) {
    const ta = tE * i / n, tb = tE * (i + 1) / n;
    int += (M.bahn(S, ta).v + M.bahn(S, tb).v) / 2 * (tb - ta);
  }
  dInt = Math.abs(int - S.sEnd);
  F(dInt < 1e-3 * Math.max(1, S.sEnd), w + ': Flaeche unter v(t) ungleich Weg (' + dInt.toExponential(2) + ')');
  // Stetigkeit an der Phasengrenze und Zustand je Phase
  if (S.tEnd > tR) {
    const zv = zustand(S, tR - 1e-9), zn = zustand(S, tR + 1e-9);
    F(Math.abs(zv.s - zn.s) < 1e-6 && Math.abs(zv.v - zn.v) < 1e-6, w + ': s oder v springt bei t_R');
    F(zv.phase === 'reaktion' && zv.a === 0 && zn.phase === 'bremsen' && zn.a === -aB, w + ': Phasen bei t_R');
    const tm = (tR + S.tEnd) / 2, zm = zustand(S, tm);
    F(rel(zm.v, v0 - aB * (tm - tR)) < 1e-9, w + ': v(t) = v0 + a (t - tR)');
    F(rel(zm.s, sR + v0 * (tm - tR) - 0.5 * aB * (tm - tR) ** 2) < 1e-9, w + ': s(t) beim Bremsen');
    F(rel(vVonS(S, zm.s), zm.v) < 1e-7, w + ': zeitlose Gleichung v(s)');
    F(Math.abs(tVonS(S, zm.s) - tm) < 1e-7, w + ': tVonS kehrt s(t) nicht um');
  }
  const ze = zustand(S, S.tEnd + 0.5);
  F(ze.v === 0 && ze.a === 0 && ze.s === S.sEnd && ze.phase === (crash ? 'aufprall' : 'stillstand'), w + ': Zustand nach dem Ende');
  const zr = zustand(S, Math.min(tR, S.tEnd) / 2);
  F(zr.phase === 'reaktion' && rel(zr.v, v0) < 1e-12 && rel(zr.s, v0 * Math.min(tR, S.tEnd) / 2) < 1e-12, w + ': Reaktionsphase nicht gleichfoermig');
}

/* ── 2 · Beispiel und Zahlen der Seite (Sollwerte unabhaengig mit python3 gerechnet) ── */
{
  const S = model({ v0kmh: 50, tR: 1, aB: 9.8, d: 30 });
  F(Math.abs(S.sR - 13.889) < 1e-3 && Math.abs(S.sB - 9.842) < 1e-3 && Math.abs(S.sA - 23.731) < 1e-3, 'Beispiel 50 km/h: Wege');
  F(Math.abs(S.tB - 1.417) < 1e-3, 'Beispiel 50 km/h: Bremszeit 1.417 s (Frage 5)');
  F(!S.crash && Math.abs(S.rest - 6.269) < 1e-3, 'Beispiel 50 km/h: steht 6.27 m vor dem Ball');
  const T = model({ v0kmh: 50, tR: 1, aB: 9.8, d: 20 });
  F(T.crash && Math.abs(T.vHit - 8.551) < 1e-3 && Math.abs(T.vHit * 3.6 - 30.78) < 0.01, 'Beispiel 20 m: Aufprall mit 31 km/h');
  F(Math.abs(T.dsBrems - 6.111) < 1e-3 && Math.abs(T.hFall - 3.727) < 1e-3, 'Beispiel 20 m: Bremsstrecke und Fallhoehe');
  F(Math.abs(model({ v0kmh: 100, tR: 1, aB: 9.8, d: 200 }).sB - 39.368) < 1e-3, 'Frage 3: Bremsweg bei 100 km/h');
  // Frage 11: gleicher Bremsweg auf nass, Schnee, Eis
  for (const [a, kmh] of [[7.4, 43.45], [3.3, 29.01], [1, 15.97]]) {
    F(Math.abs(50 * Math.sqrt(a / 9.8) - kmh) < 0.01 && rel(model({ v0kmh: kmh, tR: 1, aB: a, d: 200 }).sB, S.sB) < 1e-3, 'Frage 11: ' + kmh + ' km/h bei ' + a + ' m/s^2');
  }
  // Frage 13: Fallhoehen 9.83 m und 3.54 m
  F(Math.abs(model({ v0kmh: 50, tR: 1, aB: 9.8, d: 5 }).hFall - 9.832) < 1e-3 && Math.abs(model({ v0kmh: 30, tR: 1, aB: 9.8, d: 5 }).hFall - 3.539) < 1e-3, 'Frage 13: Fallhoehen');
  // Halber Bremsweg -> v0 / Wurzel 2
  F(rel(vVonS(S, S.sR + S.sB / 2), S.v0 / Math.SQRT2) < 1e-12, 'halber Bremsweg: v0 / Wurzel 2');
  // Faustformeln der Fahrschule: t_R = 1.08 s, |a| = 100 / (2 * 3.6^2)
  const aF = 100 / (2 * 3.6 * 3.6), Ff = model({ v0kmh: 50, tR: 1.08, aB: aF, d: 200 });
  F(Math.abs(Ff.sR - 15) < 1e-9 && Math.abs(Ff.sB - 25) < 1e-9 && Math.abs(aF - 3.858) < 1e-3, 'Faustformeln: 15 m + 25 m');
  F(Math.abs(model({ v0kmh: 50, tR: 1.08, aB: 2 * aF, d: 200 }).sB - 12.5) < 1e-9 && Math.abs(2 * aF - 7.716) < 1e-3, 'Faustformel Gefahrenbremsung: 12.5 m, 7.72 m/s^2');
}

/* ── 2a · Richtwerte gegen ihre Quellen ── */
{
  // BFU, «Bremswegberechnungen» (2022), Werte zur Abbildung: Personenwagen, trocken, 2 s Reaktionszeit
  const bfu = [[30, 16.7, 3.5, 20.2], [50, 27.8, 9.8, 37.6], [80, 44.4, 25.2, 69.6], [100, 55.6, 39.3, 94.9], [120, 66.7, 56.6, 123.3]];
  const [trocken, nass, schnee, eis] = M.BAHNEN.map(b => b[1]);
  for (const [kmh, sR, sB, sA] of bfu) {
    const S = model({ v0kmh: kmh, tR: 2, aB: trocken, d: 500 });
    F(Math.abs(S.sR - sR) < 0.06 && Math.abs(S.sB - sB) < 0.1 && Math.abs(S.sA - sA) < 0.1, 'BFU-Tabelle trocken bei ' + kmh + ' km/h');
  }
  // BFU, Tabelle 2: Bremsweg Personenwagen auf nasser Fahrbahn (Reibungszahl 0.75)
  for (const [kmh, sB] of [[30, 4.7], [50, 13.1], [80, 33.6], [100, 52.4], [120, 75.5]]) {
    F(rel(model({ v0kmh: kmh, tR: 2, aB: nass, d: 500 }).sB, sB) < 0.012, 'BFU-Tabelle nass bei ' + kmh + ' km/h');
  }
  F(Math.abs(trocken - 1.00 * g) < 0.05 && Math.abs(nass - 0.75 * g) < 0.05, 'trocken/nass ungleich Reibungszahl 1.00 / 0.75 mal g');
  // TCS, «Winterreifen 2026»: Bremsweg auf Schnee aus 50 km/h 27.8 bis 30.6 m
  const sSchnee = model({ v0kmh: 50, tR: 1, aB: schnee, d: 500 }).sB;
  F(sSchnee >= 27.8 && sSchnee <= 30.6, 'Schnee: Bremsweg aus 50 km/h ausserhalb der TCS-Messung (' + sSchnee.toFixed(2) + ' m)');
  // Eis: Reibungszahl rund 0.1 (SAE 960959); Bremsweg 5- bis 10-mal so lang wie trocken (Continental)
  F(Math.abs(eis / g - 0.1) < 0.01 && trocken / eis >= 5 && trocken / eis <= 10, 'Eis: Reibungszahl 0.1');
  // Voreinstellung, Reglerbereiche, Szenarien
  const doc = dom.window.document, aB = doc.getElementById('aB'), tR = doc.getElementById('tR');
  F(M.P.aB === trocken && Number(aB.value) === trocken, 'Voreinstellung ist nicht der Richtwert «trocken»');
  F(Number(aB.min) === 1 && Number(aB.max) === 11 && Number(aB.step) === 0.1, 'Regler a: Bereich 1 bis 11, Schritt 0.1');
  F(Number(tR.min) === 0.2 && Number(tR.max) === 3 && Number(tR.value) === 1, 'Regler tR');
  F(Number(aB.max) >= 1.1 * g && Number(aB.min) <= eis, 'Regler a deckt die Richtwerte nicht ab');
  const werte = M.BAHNEN.map(b => b[1]);
  F(M.SZENARIEN.every(sz => werte.includes(sz.p.aB) && (sz.p.cmp !== 'a' || werte.includes(sz.p.cmpVal))), 'Szenario mit einer Bremsbeschleunigung, die kein Fahrbahn-Richtwert ist');
  F(M.SZENARIEN.map(sz => sz.p.v0kmh).join() === '50,50,80,120' && M.SZENARIEN[1].p.cmpVal === 30, 'Szenarien: Hoechstgeschwindigkeiten 30/50/80/120');
  const pillen = [...doc.querySelectorAll('#bahn button')];
  F(pillen.length === 4 && pillen.every((b, i) => Number(b.dataset.a) === werte[i] && b.textContent.indexOf(fnum(-werte[i], 1)) >= 0), 'Fahrbahn-Knoepfe');
  // Quellenblock
  const q = doc.getElementById('quellen'), qt = q ? q.textContent : '';
  F(!!q && q.querySelectorAll('p').length >= 6, 'Quellenblock fehlt oder ist unvollstaendig');
  F(['BFU', 'TCS', 'ADAC', 'SAE', '\u22129.8', '\u22127.4', '\u22123.3', '\u22121.0', 'Modellwahl'].every(s => qt.indexOf(s) >= 0), 'Quellenblock: Wert oder Herausgeber fehlt');
  F(!!q && [...q.querySelectorAll('a')].every(a => a.target === '_blank' && a.rel === 'noopener' && /^https:\/\//.test(a.getAttribute('href'))), 'Quellenblock: Link ohne target/rel');
  F(!/Richtwert \(Annahme\)/.test(doc.querySelector('.wrap').textContent), '«Richtwert (Annahme)» steht noch auf der Seite');
}
/* Szenarien: erwartete Ausgaenge, unabhaengig gerechnet (python3) */
const soll = [
  { A: { crash: false, sA: 23.731 }, B: null },
  { A: { crash: true, vHit: 13.889, inR: true }, B: { crash: false, sA: 11.876 } },
  { A: { crash: false, sA: 47.418 }, B: { crash: true, vHit: 13.746 } },
  { A: { crash: false, sA: 90.023 }, B: { crash: true, vHit: 11.156 } },
];
F(M.SZENARIEN.length === soll.length, 'Anzahl Szenarien');
M.SZENARIEN.forEach((sz, i) => {
  const R = simulate(sz.p), e = soll[i];
  if (!e) return;
  for (const n of ['A', 'B']) {
    const m = R[n], s = e[n], w = `Szenario «${sz.name}», Fahrzeug ${n}`;
    if (!s) { F(m === null, w + ': sollte fehlen'); continue; }
    F(!!m && m.crash === s.crash, w + ': Ausgang');
    if (!m) continue;
    if (s.crash) F(Math.abs(m.vHit - s.vHit) < 1e-3 && !!m.crashInReaktion === !!s.inR, w + ': Aufprallgeschwindigkeit');
    else F(Math.abs(m.sA - s.sA) < 1e-3, w + ': Anhalteweg');
  }
  F(R.horizon >= Math.max(...R.cars.map(m => m.tEnd)), 'Szenario «' + sz.name + '»: Zeitachse zu kurz');
  F(R.cars.every(m => m.d === sz.p.d), 'Szenario «' + sz.name + '»: Abstand');
});

/* ── 3 · Vergleichsfahrzeug: genau eine Groesse anders ── */
{
  const p = { v0kmh: 80, tR: 1, aB: 8, d: 60, cmpVal: 3 };
  F(vergleich({ ...p, cmp: 'aus' }) === null, 'Vergleich aus');
  for (const [cmp, key] of [['v', 'v0kmh'], ['tR', 'tR'], ['a', 'aB']]) {
    const q = vergleich({ ...p, cmp });
    const anders = ['v0kmh', 'tR', 'aB', 'd'].filter(k => q[k] !== p[k]);
    F(anders.length === 1 && anders[0] === key && q[key] === 3, 'Vergleich «' + cmp + '» aendert nicht genau ' + key);
  }
  const R = simulate({ ...p, cmp: 'tR', cmpVal: 2 });
  F(rel(R.B.sB, R.A.sB) < 1e-12 && rel(R.B.sR, 2 * R.A.sR) < 1e-12, 'Vergleich Reaktionszeit: Wege');
  F(R.vMax === R.A.v0 && R.aMin === -8, 'simulate: Achsenbereiche');
}

/* ── 4 · Zahlformat ── */
F(fnum(1.25, 2) === '1.25' && fnum(13.889, 1) === '13.9', 'fnum: Rundung');
F(fnum(-8, 1) === '\u22128.0', 'fnum: Minuszeichen');
F(fnum(-0.001, 2) === '0.00' && fnum(0, 1) === '0.0', 'fnum: negative Null');
F([fnum(1234.5, 1), fnum(-12.5, 1), fnum(0.5, 2)].every(s => s.indexOf(',') < 0), 'fnum: Dezimalkomma');
F(M.BAHNEN.map(b => b[1]).join() === '9.8,7.4,3.3,1', 'Fahrbahn-Richtwerte geaendert (9.8; 7.4; 3.3; 1.0)');

/* ── 5 · Seite nach dem Start ── */
{
  const doc = dom.window.document, L = M.lage();
  F(L.tNow === 0 && L.playing === false, 'Seite startet nicht pausiert bei t = 0');
  const n = doc.querySelectorAll('#questions details').length;
  F(n >= 10 && n <= 14 && n === M.questions.length, 'Anzahl Verstaendnisfragen: ' + n);
  F(doc.querySelectorAll('#szenarien button').length === 4, 'Szenario-Knoepfe');
  const pruefe = wo => {
    const txt = doc.querySelector('.wrap').textContent + ' ' +
      [...doc.querySelectorAll('svg text')].map(e => e.textContent).join(' ');
    F(!/NaN|undefined|Infinity/.test(txt), wo + ': NaN/undefined/Infinity im Text');
    F(!/\d,\d/.test(txt), wo + ': Dezimalkomma im Text');
    F(txt.indexOf('\u00df') < 0, wo + ': Eszett im Text');
  };
  pruefe('Start');
  // alle Szenarien an mehreren Zeitpunkten zeichnen lassen
  M.SZENARIEN.forEach(sz => {
    Object.assign(M.P, sz.p); M.rebuild();
    const R = simulate(sz.p);
    for (const f of [0.1, 0.4, 0.7, 1]) { M.setTime(R.horizon * f); pruefe('Szenario «' + sz.name + '» bei ' + f); }
  });
  // Grenzstellungen der Regler
  for (const p of [{ v0kmh: 10, tR: 0.2, aB: 10, d: 200 }, { v0kmh: 140, tR: 3, aB: 1, d: 5 }, { v0kmh: 140, tR: 0.2, aB: 1, d: 200 }, { v0kmh: 10, tR: 3, aB: 1, d: 5 }]) {
    Object.assign(M.P, p, { cmp: 'a', cmpVal: 10 }); M.rebuild(); M.setTime(1e9);
    pruefe('Grenzstellung ' + JSON.stringify(p));
  }
  F(M.lage().playing === false, 'Spulen startet die Wiedergabe');
  // v(s)-Diagramm: Wegachse vor dem Ende immer gleich weit, erst nach dem Aufprall (oder mit «Ganze Kurven») weiter
  M.SZENARIEN.forEach(sz => {
    Object.assign(M.P, sz.p); M.ganz(false); M.rebuild();
    const R = simulate(sz.p), crash = R.cars.some(m => m.crash), w = 'Szenario «' + sz.name + '»: ';
    F(Math.abs(M.sAchse() - sz.p.d * 1.06) < 1e-9, w + 'Wegachse verraet den Ausgang vor dem Start');
    M.setTime(Math.min(...R.cars.map(m => m.tEnd)) * 0.9);
    F(Math.abs(M.sAchse() - sz.p.d * 1.06) < 1e-9, w + 'Wegachse verraet den Ausgang vor dem Ende');
    M.setTime(R.horizon);
    F(Math.abs(M.sAchse() - M.weit() * 1.06) < 1e-9 && (crash ? M.sAchse() > sz.p.d * 1.06 : true), w + 'Wegachse nach dem Ende');
    M.setTime(0); M.ganz(true);
    F(Math.abs(M.sAchse() - M.weit() * 1.06) < 1e-9, w + 'Wegachse mit «Ganze Kurven vorab zeigen»');
    M.ganz(false);
  });
}

console.log('Anhalteweg: ' + faelle + ' Pruefungen in ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s');
if (fehler.length) {
  console.error('[FEHLER] ' + fehler.length + ' Testfaelle fehlgeschlagen:');
  fehler.slice(0, 25).forEach(f => console.error('   - ' + f));
  process.exit(1);
}
console.log('SUMME: 0 Fehler');
process.exit(0);
