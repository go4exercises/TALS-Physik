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
     - Richtwerte des Vorbilds (Tauchboot JAGO nach GEOMAR: 3000 kg, 720 l
       Tauchtanks, 400 m; Bielersee nach BAFU: 74 m) stehen in Voreinstellung,
       Reglern und Quellenblock; das Modellboot kann damit schwimmen und tauchen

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
const g = 9.81, p0 = 101300, H = 1.12, B = 1.0, cw = 1.2, Q = 0.036;
// Richtwerte des Vorbilds, aus den Quellen abgeschrieben (nicht aus der Seite)
const JAGO = { m: 3000, VT: 0.72, hMax: 400, L: 3.0 }, BIELERSEE = 74;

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

F(T.K.GRAV === g && T.K.P0 === p0 && T.K.HB === H && T.K.BB === B && T.K.CW === cw && T.K.QPUMP === Q, 'Konstanten der Seite weichen vom Test ab');

/* ── Druck ── */
for (const rho of [1000, 1025]) for (const h of [0, 1, 2.5, 10, 40, 100, 300]) {
  const D = druck({ rho }, h);
  F(rel(D.pS, rho * g * h) < 1e-12 || (h === 0 && D.pS === 0), `Schweredruck rho=${rho} h=${h}`);
  F(rel(D.p, p0 + rho * g * h) < 1e-12, `Gesamtdruck rho=${rho} h=${h}`);
}

/* ── Parameterraster ── */
for (const rho of [1000, 1025]) for (const m0 of [2700, 3000, 3350]) for (const V of [3.1, 3.36, 3.7]) for (const VT of [0.4, 0.72, 1]) {
  const p = { rho, m0, V, VT, hMax: 100, grund: 5000 }, w = `rho=${rho} m0=${m0} V=${V} VT=${VT}`;
  const A = V / H, FAvoll = rho * g * V;

  // Auftrieb ganz eingetaucht: unabhaengig von der Tiefe, gleich Druckunterschied mal Flaeche
  for (const h of [H, 5, 50, 500, 4000]) {
    const K = kraefte({ h, v: 0, mB: 0 }, p);
    F(rel(K.FA, FAvoll) < 1e-12, w + `: F_A in h=${h}`);
    F(rel((druck(p, h).p - druck(p, h - H).p) * A, K.FA) < 1e-9, w + `: Druckunterschied mal A ungleich F_A in h=${h}`);
  }
  // teilweise eingetaucht: F_A proportional zur Eintauchtiefe
  F(rel(kraefte({ h: 0.5, v: 0, mB: 0 }, p).FA, rho * g * A * 0.5) < 1e-12, w + ': F_A teilweise eingetaucht');

  // Schwimmen
  const e0 = m0 / (rho * A);
  F(rel(eintauchtiefe(p, 0), e0) < 1e-12, w + ': Eintauchtiefe');
  if (e0 <= H - 0.15) {
    let s = startzustand(p, 0, null);
    F(Math.abs(s.h - e0) < 1e-9, w + ': Start nicht in Schwimmlage');
    const K = kraefte(s, p);
    F(rel(K.FA, K.FG) < 1e-9, w + ': schwimmend F_A ungleich F_G');
    s = fahre(s, p, 30);
    F(Math.abs(s.h - e0) < 1e-6 && Math.abs(s.v) < 1e-6, w + ': Schwimmlage wandert');
    F(phaseOf(s, p) === 'schwimmt', w + ': Phase schwimmt');
    s = fahre({ ...s, h: e0 + 0.1 }, p, 60);                    // Stoerung: stabil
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
  if (dF > 1e-6) {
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
    F(phaseOf(s, { ...p, hMax: s.h - 1 }) === 'tief' && phaseOf(s, { ...p, hMax: s.h + 1 }) === 'sinkt', w + ': Phase tief unterhalb h_max');
  } else {
    F(grenzgeschwindigkeit(p, rho * VT) <= 1e-3, w + ': Boot kann nicht sinken, Grenzgeschwindigkeit aber positiv');
  }
  if (m0 < rho * V) F(grenzgeschwindigkeit(p, 0) < 0, w + ': leeres Boot muesste steigen');
}

/* ── Pumpe, Wasserwechsel ── */
{
  const p = { rho: 1025, m0: 3000, V: 3.36, VT: 0.72, hMax: 400, grund: 5000 };
  let s = startzustand(p, 0, 50), vor = s.VB, ok = true, pumpOk = true;
  s.soll = 1;
  s = fahre(s, p, 30, 0.1, x => { if (x.VB - vor > Q * 0.1 + 1e-9 || x.VB < vor - 1e-12 || x.VB > p.VT + 1e-9) ok = false; if (x.VB < p.VT - 1e-9 && x.pump !== 1) pumpOk = false; vor = x.VB; });
  F(ok, 'Pumpe: Rate oder Grenzen verletzt beim Fluten');
  F(pumpOk, 'Pumpe: Anzeige «strömt ein» fehlt');
  F(Math.abs(s.VB - 0.72) < 1e-9 && rel(s.mB, 738) < 1e-9, 'Pumpe: volle Tanks ' + s.VB + ' m3, ' + s.mB + ' kg');
  const voll10 = fahre({ ...startzustand(p, 0, 50), soll: 1 }, p, 10);
  F(Math.abs(voll10.VB - 0.36) < 1e-6, 'Pumpe: nach 10 s nicht 0.36 m3 (' + voll10.VB + ')');
  // Wasserwechsel: Ballastmasse bleibt, Auftrieb sinkt um (1025 - 1000) V g
  const schweb = startzustand(p, schwebeFuellung(p), 30), q = { ...p, rho: 1000 };
  const nach = step(schweb, q, 0.1);
  F(Math.abs(nach.mB - schweb.mB) < 1e-9 && Math.abs(nach.VB - schweb.VB) < 1e-12, 'Wasserwechsel aendert den Ballast');
  const K1 = kraefte(schweb, p), K2 = kraefte(schweb, q);
  F(rel(K1.FA - K2.FA, 25 * 3.36 * g) < 1e-9 && K1.FG === K2.FG, 'Wasserwechsel: Auftriebsverlust ungleich 824 N');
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
  const p = { rho, m0: 3000, V: 3.36, VT: 0.72, hMax: 400, grund: 74 }, w = `Grund rho=${rho}`;
  let s = startzustand(p, 0, null); s.soll = 1;
  let tiefer = false; s = fahre(s, p, 120, 0.1, x => { if (x.h > 74 + 1e-9) tiefer = true; });
  const K = kraefte(s, p), FG = (3000 + rho * 0.72) * g, FA = rho * g * 3.36;
  F(!tiefer && s.h === 74 && s.v === 0, w + ': liegt nicht auf dem Grund');
  F(K.amGrund && rel(K.FN, FG - FA) < 1e-9 && K.Fres === 0 && K.FW === 0, w + ': Normalkraft ' + K.FN + ' statt ' + (FG - FA));
  F(rel(s.vAuf, Math.sqrt(2 * (FG - FA) / (cw * rho * 3))) < 5e-3, w + ': Aufsetzgeschwindigkeit ' + s.vAuf);
  F(phaseOf(s, p) === 'grund', w + ': Phase grund');
  s.soll = 0; s = fahre(s, p, 200);
  const e0 = 3000 / (rho * 3);
  F(Math.abs(s.h - e0) < 2e-3 && Math.abs(s.v) < 2e-3, w + ': taucht nicht wieder auf (h=' + s.h + ', v=' + s.v + ')');
  F(phaseOf(s, p) === 'schwimmt', w + ': Phase nach dem Auftauchen');
}

/* ── Integrator: Schrittweite, grosse Schritte, kein NaN ── */
{
  const p = { rho: 1000, m0: 3000, V: 3.36, VT: 0.72, hMax: 400, grund: 300 }, erg = [];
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
  const p = { rho: 1000, m0: 3000, V: 3.36, VT: 0.72, hMax: 100, grund: 300 };
  const z = (h, v, mB) => phaseOf({ h, v, mB, VB: mB / 1000 }, p);
  F(z(1.0, 0, 0) === 'schwimmt', 'Phase: schwimmt');
  F(z(1.05, 0.1, 500) === 'sinkt', 'Phase: taucht ab');
  F(z(20, 1, 500) === 'sinkt', 'Phase: sinkt');
  F(z(20, 0, 360) === 'schwebt', 'Phase: schwebt');
  F(z(20, 0.5, 360) === 'traege', 'Phase: ausgetrimmt in Bewegung');
  F(z(20, -1, 200) === 'steigt', 'Phase: steigt');
  F(z(20, 0, 200) === 'steigt' && z(20, 0, 500) === 'sinkt', 'Phase: Anfahren');
  F(z(150, 0, 360) === 'tief', 'Phase: zu tief');
  F(z(300, 0, 500) === 'tief' && phaseOf({ h: 60, v: 0, mB: 500 }, { ...p, grund: 60 }) === 'grund', 'Phase: Grund');
  // Sinken mit Grenzgeschwindigkeit: Phase bleibt «sinkt» (F_G > F_A), die Resultierende ist null
  const vG = Math.sqrt(2 * 360 * g / (cw * 1000 * 3)), K = kraefte({ h: 50, v: vG, mB: 720 }, p);
  F(z(50, vG, 720) === 'sinkt' && K.FG > K.FA && Math.abs(K.Fres) < 1e-6 && rel(-K.FW, K.FG - K.FA) < 1e-9, 'Phase sinkt bei Grenzgeschwindigkeit: F_G = F_A + F_W verletzt');
}

/* ── Vorbild und Richtwerte: Voreinstellung = belegte Werte ── */
{
  const dok = dom.window.document, wert = id => Number(dok.getElementById(id).value), p = T.SZEN[0].P;
  F(p.m0 === JAGO.m && p.VT === JAGO.VT && p.hMax === JAGO.hMax && p.grund === BIELERSEE && p.rho === 1000, 'Voreinstellung weicht von den Richtwerten ab (JAGO 3000 kg, 0.72 m3, 400 m; Bielersee 74 m)');
  F(wert('m0') === JAGO.m && wert('vt') === JAGO.VT && wert('hmax') === JAGO.hMax && wert('grund') === BIELERSEE && wert('vol') === p.V, 'Regler stehen nicht auf den Richtwerten');
  F(rel(p.V / (H * B), JAGO.L) < 1e-9, 'Quader ist nicht 3.0 m lang wie das Vorbild');
  // ein Boot von 3000 kg mit 720 l Tanks schwimmt leer und taucht voll: 3.0 m3 < V <= 3.72 m3
  F(p.V > JAGO.m / 1000 && p.V <= JAGO.m / 1000 + JAGO.VT, 'Rumpfvolumen passt nicht zu Masse und Tanks des Vorbilds');
  F(Math.abs(100 * schwebeFuellung(p) - 50) < 1e-9, 'Schwebe-Fuellung im Suesswasser nicht 50 %');
  for (const sz of T.SZEN) {
    F(sz.P.VT === JAGO.VT && sz.P.hMax === JAGO.hMax && sz.P.V === p.V && sz.P.m0 >= JAGO.m, 'Szenario ' + sz.id + ': Boot weicht vom Vorbild ab');
    for (const [id, k] of [['m0', 'm0'], ['vol', 'V'], ['vt', 'VT'], ['grund', 'grund'], ['hmax', 'hMax']]) {
      const e = dok.getElementById(id), lo = Number(e.min), st = Number(e.step), x = (sz.P[k] - lo) / st;
      F(sz.P[k] >= lo && sz.P[k] <= Number(e.max) && Math.abs(x - Math.round(x)) < 1e-6, 'Szenario ' + sz.id + ': ' + k + ' = ' + sz.P[k] + ' liegt nicht auf dem Raster des Reglers');
    }
  }
  const seite = dok.body.textContent;
  for (const wort of ['JAGO', 'GEOMAR', 'BAFU', 'TEOS-10', 'IAPWS-95', 'CGPM', 'NASA', 'Modellwahl', 'Quellen der Richtwerte'])
    F(seite.indexOf(wort) !== -1, 'Quellenangabe fehlt: ' + wort);
  F(!/Annahme\)/.test(html) && html.indexOf('keine Daten eines bestimmten Boots') === -1, 'Unbelegte «Annahme» steht noch auf der Seite');
  // Luftdruck in 429 m nach der Standardatmosphaere: rund 963 hPa
  F(Math.abs(1013.25 * Math.pow(1 - 2.25577e-5 * 429, 5.25588) - 963) < 0.5, 'Luftdruck am Bielersee');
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
  const p = { rho: 1000, m0: 3000, V: 3.36, VT: 0.72, hMax: 400, grund: 74 }, m = { ...p, rho: 1025 };
  const text = T.questions.map(q => q[1]).join(' ');
  const soll = [
    [fnum(eintauchtiefe(p, 0), 2), '1.00'], [fnum(eintauchtiefe(m, 0), 2), '0.98'],
    [fnum(100 * schwebeFuellung(p), 0), '50'], [fnum(100 * schwebeFuellung(m), 0), '60'],
    [fnum(p.rho * p.V - p.m0, 0), '360'], [fnum(m.rho * m.V - m.m0, 0), '444'], [fnum((m.rho * m.V - m.m0) / m.rho, 3), '0.433'],
    [fnum(grenzgeschwindigkeit(p, 720), 2), '1.40'], [fnum(grenzgeschwindigkeit(p, 360.72), 2), '0.06'],
    [fnum(kraefte({ h: 10, v: 0, mB: 720 }, p).FG - kraefte({ h: 10, v: 0, mB: 720 }, p).FA, 0), '3532'],
    [fnum(druck(p, 40).p / 1e5, 2), '4.94'], [fnum(druck(p, 40).pS / 1e5, 2), '3.92'], [fnum(druck(p, 400).p / 1e5, 1), '40.3'],
    [fnum(druck(p, 400).pS / 1000, 0), '3924'],
    [fnum(kraefte({ h: 74, v: 0, mB: 720 }, p).FN / 1000, 2), '3.53'], [fnum(kraefte({ h: 74, v: 0, mB: 720 }, p).FG / 1000, 2), '36.49'],
    [fnum(kraefte({ h: 10, v: 0, mB: 0 }, p).FA / 1000, 2), '32.96'],
    [fnum(100 * kraefte({ h: 74, v: 0, mB: 720 }, p).FN / kraefte({ h: 74, v: 0, mB: 720 }, p).FG, 0), '10'],
    [fnum(1000 * g * H, 0), '10987'], [fnum(25 * 3.36 * g, 0), '824'], [fnum(25 * 3.36, 0), '84'],
    [fnum(100 * eintauchtiefe(p, 0) / H, 0), '89'], [fnum(p.m0 / p.V, 0), '893'],
    [fnum(1 / (1 + 1800 * 30 / 3360), 2), '0.06'], [fnum(3360 / 1800 * Math.log(1 + 1800 * 30 / 3360), 1), '5.3']
  ];
  for (const [ist, erwartet] of soll) {
    F(ist === erwartet, 'Zahl der Seite: Modell liefert ' + ist + ', im Text steht ' + erwartet);
    F(text.replace(/\\,/g, '').indexOf(erwartet === '5.3' ? 'gut \\(5' : erwartet) !== -1, 'Zahl ' + erwartet + ' steht nicht mehr in den Antworten');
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
