#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Automatische Tests fuer die Simulation Tauchfahrt
   (simulationen/tauchfahrt.html).

   Laedt die Seite in jsdom, fuehrt das Seitenskript aus und prueft das
   Modell von aussen gegen Formeln, die hier unabhaengig gerechnet werden:
     - Druck p = p0 + rho g h, Schweredruck linear in h
     - Auftrieb ganz eingetaucht = rho g V, unabhaengig von der Tiefe,
       und gleich Druckunterschied (unten - oben) mal Grundflaeche
     - Schwebe-Fuellung (rho V - m0) / (rho V_T): Boot bleibt, wo es ist,
       mittlere Dichte = Wasserdichte; etwas mehr -> sinkt, weniger -> steigt
     - Schwimmen: Eintauchtiefe m / (rho A), F_A = F_G, stabil nach Stoerung
     - Grenzgeschwindigkeit sqrt(2 (F_G - F_A) / (c_w rho A)), v monoton,
       nie darueber
     - ausgetrimmt mit Anfangsgeschwindigkeit: v(t) = v0 / (1 + v0 k t / m)
     - Grund: h = h_Grund, v = 0, F_N = F_G - F_A; Lenzen hebt ab, am Ende
       schwimmt das Boot wieder
     - Pumpe: Rate hoechstens Q, 0 <= V_B <= V_T, Ballastmasse bleibt beim
       Wasserwechsel erhalten
     - Energie: ganz eingetaucht und ohne Pumpen nimmt
       E = m v^2 / 2 - (F_G - F_A) h nie zu (Widerstand entzieht nur)
     - Integrator: gleiche Fahrt mit Schritt 0.5 s, 0.1 s, 1/60 s, 0.001 s
     - Phasen, Zahlformat mit Dezimalpunkt, kein NaN, Zahlen der Seite

   Aufruf vom Repo-Root:  node scripts/verify_sim_tauchfahrt.js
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

const datei = path.join(__dirname, '..', 'simulationen', 'tauchfahrt.html');
if (!fs.existsSync(datei)) {
  console.error('[FEHLER] ' + datei + ' nicht gefunden');
  process.exit(1);
}

const html = fs.readFileSync(datei, 'utf8');
const dom = new JSDOM(html, { runScripts: 'outside-only', pretendToBeVisual: true });
const skripte = [...dom.window.document.querySelectorAll('script')]
  .filter(s => !s.src && s.textContent.indexOf('function step') !== -1);
if (!skripte.length) {
  console.error('[FEHLER] Seitenskript mit step() nicht gefunden');
  process.exit(1);
}
try {
  dom.window.eval(skripte[0].textContent + '\n;window.__tf = { step, kraefte, druck, schwebeFuellung, eintauchtiefe,'
    + ' grenzgeschwindigkeit, mittlereDichte, startzustand, phaseOf, probe, fnum,'
    + ' K: { GRAV, P0, HB, BB, CW, QPUMP, BOBER }, SZEN, questions };');
} catch (e) {
  console.error('[FEHLER] Seitenskript laeuft nicht: ' + e.message);
  process.exit(1);
}
const T = dom.window.__tf;
const { step, kraefte, druck, schwebeFuellung, eintauchtiefe, grenzgeschwindigkeit, mittlereDichte, startzustand, phaseOf, probe, fnum } = T;

// Eigene Konstanten des Tests — bewusst nicht aus der Seite uebernommen
const g = 9.81, p0 = 101300, H = 2.5, cw = 1.2, Q = 0.2;

const fehler = []; let faelle = 0;
const F = (ok, was) => { faelle++; if (!ok) fehler.push(was); };
const rel = (a, b) => Math.abs(a - b) / Math.max(1e-9, Math.abs(b));
const endlich = s => ['t', 'h', 'v', 'VB', 'mB'].every(k => Number.isFinite(s[k]));
const fahre = (s, p, sek, dt = 0.1, jeSchritt) => {
  const n = Math.round(sek / dt);
  for (let i = 0; i < n; i++) { s = step(s, p, dt); if (jeSchritt) jeSchritt(s); }
  return s;
};
const t0 = Date.now();

F(T.K.GRAV === g && T.K.P0 === p0 && T.K.HB === H && T.K.CW === cw && T.K.QPUMP === Q, 'Konstanten der Seite weichen vom Test ab');

/* ── Druck ── */
for (const rho of [1000, 1025]) for (const h of [0, 1, 2.5, 10, 40, 100, 300]) {
  const D = druck({ rho }, h);
  F(rel(D.pS, rho * g * h) < 1e-12 || (h === 0 && D.pS === 0), `Schweredruck rho=${rho} h=${h}`);
  F(rel(D.p, p0 + rho * g * h) < 1e-12, `Gesamtdruck rho=${rho} h=${h}`);
}

/* ── Parameterraster ── */
for (const rho of [1000, 1025]) for (const m0 of [16000, 18000, 19500]) for (const V of [18, 20, 22]) for (const VT of [2, 4, 5]) {
  const p = { rho, m0, V, VT, hMax: 100, grund: 5000 }, w = `rho=${rho} m0=${m0} V=${V} VT=${VT}`;
  const A = V / H, FAvoll = rho * g * V;

  // Auftrieb ganz eingetaucht: unabhaengig von der Tiefe, gleich Druckunterschied mal Flaeche
  for (const h of [H, 5, 50, 500, 4000]) {
    const K = kraefte({ h, v: 0, mB: 0 }, p);
    F(rel(K.FA, FAvoll) < 1e-12, w + `: F_A in h=${h}`);
    F(rel((druck(p, h).p - druck(p, h - H).p) * A, K.FA) < 1e-9, w + `: Druckunterschied mal A ungleich F_A in h=${h}`);
  }
  // teilweise eingetaucht: F_A proportional zur Eintauchtiefe
  F(rel(kraefte({ h: 1, v: 0, mB: 0 }, p).FA, rho * g * A * 1) < 1e-12, w + ': F_A teilweise eingetaucht');

  // Schwimmen
  const e0 = m0 / (rho * A);
  F(rel(eintauchtiefe(p, 0), e0) < 1e-12, w + ': Eintauchtiefe');
  if (e0 <= H - 0.35) {
    let s = startzustand(p, 0, null);
    F(Math.abs(s.h - e0) < 1e-9, w + ': Start nicht in Schwimmlage');
    const K = kraefte(s, p);
    F(rel(K.FA, K.FG) < 1e-9, w + ': schwimmend F_A ungleich F_G');
    s = fahre(s, p, 30);
    F(Math.abs(s.h - e0) < 1e-6 && Math.abs(s.v) < 1e-6, w + ': Schwimmlage wandert');
    F(phaseOf(s, p) === 'schwimmt', w + ': Phase schwimmt');
    s = fahre({ ...s, h: e0 + 0.3 }, p, 60);                    // Stoerung: stabil
    F(Math.abs(s.h - e0) < 1e-3 && Math.abs(s.v) < 1e-3, w + ': Schwimmen nicht stabil (h=' + s.h + ')');
  }

  // Schweben
  const fs0 = (rho * V - m0) / (rho * VT);
  F(Math.abs(schwebeFuellung(p) - fs0) < 1e-12, w + ': Schwebe-Fuellung');
  if (fs0 > 0.02 && fs0 < 0.98) {
    let s = startzustand(p, fs0, 30);
    F(rel(mittlereDichte(p, s.mB), rho) < 1e-12, w + ': mittlere Dichte beim Schweben');
    const K = kraefte(s, p);
    F(Math.abs(K.FG - K.FA) < 1e-6 && Math.abs(K.Fres) < 1e-6, w + ': Schweben, Kraefte nicht im Gleichgewicht');
    F(phaseOf(s, p) === 'schwebt', w + ': Phase schwebt');
    s = fahre(s, p, 60);
    F(Math.abs(s.h - 30) < 1e-6 && Math.abs(s.v) < 1e-7, w + ': schwebendes Boot wandert');
    // indifferent: in anderer Tiefe dasselbe
    const s2 = fahre(startzustand(p, fs0, 75), p, 30);
    F(Math.abs(s2.h - 75) < 1e-6, w + ': Schweben haengt von der Tiefe ab');
    // Vorzeichen: etwas schwerer sinkt, etwas leichter steigt
    const schwer = fahre(startzustand(p, fs0 + 0.02, 30), p, 20), leicht = fahre(startzustand(p, fs0 - 0.02, 30), p, 5);
    F(schwer.v > 0 && schwer.h > 30, w + ': zu schwer, sinkt aber nicht');
    F(leicht.v < 0 && leicht.h < 30, w + ': zu leicht, steigt aber nicht');
    // ausgetrimmt mit Anfangsgeschwindigkeit: v = v0 / (1 + v0 k t / m)
    const m = m0 + s.mB, k = 0.5 * cw * rho * A, a = fahre({ ...startzustand(p, fs0, 30), v: 1 }, p, 30, 0.1);
    F(rel(a.v, 1 / (1 + k * 30 / m)) < 5e-3, w + ': Auslaufen ' + a.v + ' statt ' + 1 / (1 + k * 30 / m));
  }

  // Grenzgeschwindigkeit mit vollen Tanks
  const dF = (m0 + rho * VT) * g - FAvoll;
  if (dF > 0) {
    const vG = Math.sqrt(2 * dF / (cw * rho * A));
    F(rel(grenzgeschwindigkeit(p, rho * VT), vG) < 1e-12, w + ': Formel Grenzgeschwindigkeit');
    let vor = 0, mono = true, drueber = false, Evor = Infinity, Eok = true;
    const m = m0 + rho * VT;
    const s = fahre(startzustand(p, 1, 10), p, 150, 0.1, x => {
      if (x.v < vor - 1e-12) mono = false; vor = x.v; if (x.v > vG * (1 + 1e-9)) drueber = true;
      const E = 0.5 * m * x.v * x.v - dF * x.h; if (E > Evor + 1e-6 * Math.abs(Evor)) Eok = false; Evor = E;
    });
    F(rel(s.v, vG) < 1e-3, w + ': Grenzgeschwindigkeit ' + s.v + ' statt ' + vG);
    F(mono && !drueber, w + ': v nicht monoton oder ueber der Grenzgeschwindigkeit');
    F(Eok, w + ': mechanische Energie nimmt zu');
    F(phaseOf(s, p) === 'tief', w + ': Phase tief unterhalb h_max');
  } else {
    F(grenzgeschwindigkeit(p, rho * VT) <= 0, w + ': Boot kann nicht sinken, Grenzgeschwindigkeit aber positiv');
  }
  if (m0 < rho * V) F(grenzgeschwindigkeit(p, 0) < 0, w + ': leeres Boot muesste steigen');
}

/* ── Pumpe, Wasserwechsel ── */
{
  const p = { rho: 1025, m0: 18000, V: 20, VT: 4, hMax: 100, grund: 5000 };
  let s = startzustand(p, 0, 50), vor = s.VB, ok = true, pumpOk = true;
  s.soll = 1;
  s = fahre(s, p, 30, 0.1, x => { if (x.VB - vor > Q * 0.1 + 1e-9 || x.VB < vor - 1e-12 || x.VB > p.VT + 1e-9) ok = false; if (x.VB < p.VT - 1e-9 && x.pump !== 1) pumpOk = false; vor = x.VB; });
  F(ok, 'Pumpe: Rate oder Grenzen verletzt beim Fluten');
  F(pumpOk, 'Pumpe: Anzeige «strömt ein» fehlt');
  F(Math.abs(s.VB - 4) < 1e-9 && rel(s.mB, 4100) < 1e-9, 'Pumpe: volle Tanks ' + s.VB + ' m3, ' + s.mB + ' kg');
  const voll10 = fahre({ ...startzustand(p, 0, 50), soll: 1 }, p, 10);
  F(Math.abs(voll10.VB - 2) < 1e-6, 'Pumpe: nach 10 s nicht 2 m3 (' + voll10.VB + ')');
  // Wasserwechsel: Ballastmasse bleibt, Auftrieb sinkt um (1025 - 1000) V g
  const schweb = startzustand(p, schwebeFuellung(p), 30), q = { ...p, rho: 1000 };
  const nach = step(schweb, q, 0.1);
  F(Math.abs(nach.mB - schweb.mB) < 1e-9 && Math.abs(nach.VB - schweb.VB) < 1e-12, 'Wasserwechsel aendert den Ballast');
  const K1 = kraefte(schweb, p), K2 = kraefte(schweb, q);
  F(rel(K1.FA - K2.FA, 25 * 20 * g) < 1e-9 && K1.FG === K2.FG, 'Wasserwechsel: Auftriebsverlust ungleich 4905 N');
  const s2 = fahre(schweb, q, 20);
  F(s2.v > 0.5 && s2.h > 35, 'Meer -> Suesswasser: Boot sinkt nicht');
  // Lenzen entfernt Wasser mit der Dichte des Tankinhalts
  let l = fahre({ ...schweb, soll: 0 }, q, 30);
  F(l.VB === 0 && l.mB === 0 && l.pump === 0, 'Lenzen: Tank nicht leer');
  l = step({ ...schweb, soll: 0 }, q, 1);
  F(rel(l.mB / l.VB, 1025) < 1e-9, 'Lenzen: Dichte des Tankinhalts veraendert');
}

/* ── Grund, Aufsetzen, Abheben, Auftauchen ── */
for (const rho of [1000, 1025]) {
  const p = { rho, m0: 18000, V: 20, VT: 4, hMax: 100, grund: 60 }, w = `Grund rho=${rho}`;
  let s = startzustand(p, 0, null); s.soll = 1;
  let tiefer = false; s = fahre(s, p, 120, 0.1, x => { if (x.h > 60 + 1e-9) tiefer = true; });
  const K = kraefte(s, p), FG = (18000 + rho * 4) * g, FA = rho * g * 20;
  F(!tiefer && s.h === 60 && s.v === 0, w + ': liegt nicht auf dem Grund');
  F(K.amGrund && rel(K.FN, FG - FA) < 1e-9 && K.Fres === 0 && K.FW === 0, w + ': Normalkraft ' + K.FN + ' statt ' + (FG - FA));
  F(rel(s.vAuf, Math.sqrt(2 * (FG - FA) / (cw * rho * 8))) < 5e-3, w + ': Aufsetzgeschwindigkeit ' + s.vAuf);
  F(phaseOf(s, p) === 'grund', w + ': Phase grund');
  s.soll = 0; s = fahre(s, p, 200);
  const e0 = 18000 / (rho * 8);
  F(Math.abs(s.h - e0) < 2e-3 && Math.abs(s.v) < 2e-3, w + ': taucht nicht wieder auf (h=' + s.h + ', v=' + s.v + ')');
  F(phaseOf(s, p) === 'schwimmt', w + ': Phase nach dem Auftauchen');
}

/* ── Integrator: Schrittweite, grosse Schritte, kein NaN ── */
{
  const p = { rho: 1000, m0: 18000, V: 20, VT: 4, hMax: 100, grund: 300 }, erg = [];
  for (const dt of [0.5, 0.1, 1 / 60, 0.001]) {
    let s = startzustand(p, 0, null); s.soll = 0.8;
    const n = Math.round(40 / dt); let ok = true;
    for (let i = 0; i < n; i++) { s = step(s, p, dt); if (!endlich(s)) ok = false; }
    F(ok, 'Integrator dt=' + dt + ': NaN oder unendlich');
    erg.push(s);
  }
  for (const s of erg) F(Math.abs(s.h - erg[3].h) < 0.05 && Math.abs(s.v - erg[3].v) < 0.005, 'Integrator: Schrittweite aendert das Ergebnis (h=' + s.h + ' gegen ' + erg[3].h + ')');
  F(Math.abs(erg[0].t - 40) < 1e-6, 'Integrator: Zeit laeuft falsch');
  // extreme Werte und sehr grosser Schritt bleiben endlich und in den Grenzen
  let s = { ...startzustand(p, 1, 100), v: -50 }; s = step(s, p, 5);
  F(endlich(s) && s.h >= -0.5 && s.h <= 300 && Math.abs(s.v) < 50, 'Integrator: instabil bei v = -50 m/s');
  s = { ...startzustand(p, 1, 299), v: 80 }; s = step(s, p, 5);
  F(endlich(s) && s.h === 300 && s.v === 0, 'Integrator: Grund wird durchschlagen');
  // lange Fahrt mit Umsteuern: alles endlich, Tiefe im Becken
  s = startzustand(p, 0, null); let ok = true;
  for (let i = 0; i < 6000; i++) { if (i % 400 === 0) s.soll = (i / 400) % 2 ? 0 : 1; s = step(s, p, 0.1); const z = probe(s, p); if (!endlich(s) || s.h < -0.5 || s.h > 300 || !Object.values(z).every(x => typeof x !== 'number' || Number.isFinite(x))) ok = false; }
  F(ok, 'lange Fahrt: Werte ausserhalb der Grenzen oder NaN');
}

/* ── Phasen ── */
{
  const p = { rho: 1000, m0: 18000, V: 20, VT: 4, hMax: 100, grund: 300 };
  const z = (h, v, mB) => phaseOf({ h, v, mB, VB: mB / 1000 }, p);
  F(z(2.25, 0, 0) === 'schwimmt', 'Phase: schwimmt');
  F(z(2.4, 0.1, 3000) === 'sinkt', 'Phase: taucht ab');
  F(z(20, 1, 3000) === 'sinkt', 'Phase: sinkt');
  F(z(20, 0, 2000) === 'schwebt', 'Phase: schwebt');
  F(z(20, 0.5, 2000) === 'traege', 'Phase: ausgetrimmt in Bewegung');
  F(z(20, -1, 1000) === 'steigt', 'Phase: steigt');
  F(z(20, 0, 1000) === 'steigt' && z(20, 0, 3000) === 'sinkt', 'Phase: Anfahren');
  F(z(150, 0, 2000) === 'tief', 'Phase: zu tief');
  F(z(300, 0, 3000) === 'tief' && phaseOf({ h: 60, v: 0, mB: 3000 }, { ...p, grund: 60 }) === 'grund', 'Phase: Grund');
}

/* ── Szenarien der Seite: Startzustand im Gleichgewicht ── */
for (const sz of T.SZEN) {
  const p = sz.P, s = sz.schweben ? startzustand(p, schwebeFuellung(p), sz.h) : startzustand(p, 0, null), K = kraefte(s, p);
  F(Math.abs(K.FG - K.FA) < 1e-6 && Math.abs(fahre(s, p, 20).h - s.h) < 1e-6, 'Szenario ' + sz.id + ': Start nicht im Gleichgewicht');
  F(eintauchtiefe(p, 0) < H && schwebeFuellung(p) > 0 && schwebeFuellung(p) < 1, 'Szenario ' + sz.id + ': Boot kann nicht schwimmen oder nicht tauchen');
}

/* ── Zahlformat und Zahlen der Seite ── */
F(fnum(1.25, 2) === '1.25' && fnum(-12.5, 1) === '-12.5' && fnum(-0.0001, 2) === '0.00', 'fnum: Format');
{
  const p = { rho: 1000, m0: 18000, V: 20, VT: 4, hMax: 100, grund: 60 }, m = { ...p, rho: 1025 };
  const text = T.questions.map(q => q[1]).join(' ');
  const soll = [
    [fnum(eintauchtiefe(p, 0), 2), '2.25'], [fnum(eintauchtiefe(m, 0), 2), '2.20'],
    [fnum(100 * schwebeFuellung(p), 0), '50'], [fnum(100 * schwebeFuellung(m), 0), '61'],
    [fnum(grenzgeschwindigkeit(p, 4000), 2), '2.02'], [fnum(grenzgeschwindigkeit(p, 2004), 2), '0.09'],
    [fnum(druck(p, 40).p / 1e5, 2), '4.94'], [fnum(druck(p, 40).pS / 1e5, 2), '3.92'], [fnum(druck(p, 100).p / 1e5, 1), '10.8'],
    [fnum(kraefte({ h: 60, v: 0, mB: 4000 }, p).FN / 1000, 2), '19.62'], [fnum(kraefte({ h: 10, v: 0, mB: 0 }, p).FA / 1000, 1), '196.2'],
    [fnum(1000 * g * H / 1000, 1), '24.5'], [fnum(25 * 20 * g, 0), '4905'],
    [fnum(1 / (1 + 4800 * 30 / 20000), 2), '0.12']
  ];
  for (const [ist, erwartet] of soll) {
    F(ist === erwartet, 'Zahl der Seite: Modell liefert ' + ist + ', im Text steht ' + erwartet);
    F(text.indexOf(erwartet) !== -1, 'Zahl ' + erwartet + ' steht nicht mehr in den Antworten');
  }
  F(!/\d,\d/.test(text.replace(/\\,/g, '')), 'Dezimalkomma in den Antworten');
  F(T.questions.length >= 10 && T.questions.length <= 14, 'Anzahl Fragen: ' + T.questions.length);
}

console.log('Tauchfahrt: ' + faelle + ' Pruefungen in ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s');
if (fehler.length) {
  console.error('[FEHLER] ' + fehler.length + ' Testfaelle fehlgeschlagen:');
  fehler.slice(0, 25).forEach(f => console.error('   - ' + f));
  process.exit(1);
}
console.log('SUMME: 0 Fehler');
process.exit(0);
