#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Automatische Tests fuer das Virtuelle Elektrolabor
   (simulationen/virtuelles-elektrolabor.html, extern gebaut).

   Laedt die Seite in jsdom, fuehrt das Seitenskript aus und prueft es
   von aussen (die Seite selbst bleibt unveraendert). Die Simulations-
   schleife tick() laeuft nicht von selbst, der Test treibt sie mit
   eigener Uhr (0.1 s je Schritt); Math.random ist fest, damit die
   Anzeige nicht in der letzten Stelle zittert.

     1. Bauteile: jeder der 899 Bauteilsaetze innerhalb seiner Toleranz,
        derselbe Satz liefert dieselben Werte
     2. Schaltungsrechner solveMNA: Reihe, parallel, gemischt gegen die
        Formeln; Zufallsnetze gegen die Knotenregel
     3. Netzgeraet: Strom nie ueber der Begrenzung, CC nur dann, sonst
        Ausgangsspannung = eingestellte Spannung
     4. Multimeter: Voltmeter, Amperemeter in der Luecke, Ohmmeter gegen
        die Rechnung; OL, Aufloesung je Bereich, falsche Buchse,
        Ohmmeter unter Spannung, Amperemeter parallel (Sicherung)
     5. Modelle: NTC (Eichpunkt 25 °C, faellt mit der Temperatur),
        Gluehlampe (kalt Rc, bei 2 W Rh, Kennlinie I ~ U^0.55, bei 4 V
        rund 44 Ohm, in python3 nachgerechnet)
     6. Arbeitsblatt: alle Musterloesungen der Vorbereitung gegen die
        eigene Rechnung (python3); jeder pruefbare Messwert wird an
        seinem Posten wirklich gemessen, mit «Anzeige uebernehmen» ins
        Feld gelegt und muss bei «Messwerte pruefen» plausibel sein;
        Feld-IDs eindeutig ueber alle Posten; die Sollwerte haengen nicht
        davon ab, ob noch eine Verbindung offen oder eine Lampe heraus ist
     7. Eingaben und Anzeigen: Komma und Punkt, kein Dezimalkomma, kein
        NaN/undefined im Markup, keine doppelten IDs im DOM

   Aufruf vom Repo-Root:  node scripts/verify_elektrolabor.js [--gross]
   --gross misst die Posten mit allen 899 Bauteilsaetzen statt mit 3,
   --saetze=555,584 nur die genannten.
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

const datei = path.join(__dirname, '..', 'simulationen', 'virtuelles-elektrolabor.html');
if (!fs.existsSync(datei)) {
  console.error('[FEHLER] ' + datei + ' nicht gefunden');
  process.exit(1);
}

const html = fs.readFileSync(datei, 'utf8');
const dom = new JSDOM(html, { runScripts: 'outside-only', pretendToBeVisual: true, url: 'https://physik.begreifbar.ch/simulationen/virtuelles-elektrolabor.html' });
const W = dom.window;
// Was jsdom nicht kann oder was der Test selbst steuert
W.requestAnimationFrame = () => 0;
W.Element.prototype.scrollIntoView = function () {};
W.scrollTo = () => {};
W.CSS = { escape: s => String(s).replace(/[^a-zA-Z0-9_-]/g, c => '\\' + c) };
W.Math.random = () => 0.9;   // Rauschen der letzten Stelle aus

const skripte = [...W.document.querySelectorAll('script')]
  .filter(s => !s.src && s.textContent.indexOf('function solveMNA') !== -1);
if (!skripte.length) {
  console.error('[FEHLER] Seitenskript mit solveMNA() nicht gefunden');
  process.exit(1);
}
try {
  // Seitenskript laeuft im strikten Modus; seine Funktionen fuer den Test herausreichen
  W.eval(skripte[0].textContent + `
;window.__lab = { ST, C, RANGES, POSTEN, ALL, SAVE, makeParts, solveMNA, solveCirc, meterValue, ohmReading,
  staticSolve, hotR, lampRss, ntcR, num, fmtN, devText, show, tick, checkPrep, checkMeas, takeReading, klTake,
  protocolText, setCirc, updateDMM, parts: () => PARTS, shown: () => dmmShown };`);
} catch (e) {
  console.error('[FEHLER] Seitenskript laeuft nicht: ' + e.message);
  process.exit(1);
}
const L = W.__lab, ST = L.ST, C = L.C;
const gross = process.argv.includes('--gross');

const fehler = []; let faelle = 0;
const F = (ok, was) => { faelle++; if (!ok) fehler.push(was); };
const rel = (a, b) => Math.abs(a - b) / Math.max(1e-12, Math.abs(b));
const par2 = (a, b) => a * b / (a + b);
const t0 = Date.now();

/* ── Uhr fuer tick() ── */
let uhr = W.performance.now() + 1000;
function laufen(s) { for (let k = 0; k < Math.round(s * 10); k++) { uhr += 100; L.tick(uhr); } }

/* ── Laborzustand einstellen: Schaltung, Netzgeraet, Multimeter ── */
function aufbau(cid, o = {}) {
  L.setCirc(cid, true);
  Object.assign(ST, { single: o.single || 'R1A', touch: !!o.touch, finger: !!o.finger, heat: o.heat || 'none',
    pot: o.pot ?? 0.5, load: !!o.load, lampOut: o.lampOut || [false, false, false], open: o.open || {},
    fuse: true, fuseHeat: 0, dial: o.dial || 'OFF', sock: o.sock || 'VO', am: null,
    probes: { red: o.rot || null, black: o.schwarz || null } });
  if (o.ntcT !== undefined) ST.ntcT = o.ntcT;
  ST.psu = { on: !!o.psu, U: o.U ?? 12, I: o.I ?? 0.05 };
  laufen(o.dauer ?? 1);
}
/* kleinster Bereich ohne OL; liefert Anzeige in SI */
function ablesen(f) {
  const ber = Object.keys(RANGES()).filter(k => RANGES()[k].f === f).sort((a, b) => RANGES()[a].max - RANGES()[b].max);
  for (const k of ber) {
    if (k === 'A20') continue;
    ST.dial = k; laufen(0.5);
    const mv = L.shown();
    if (mv && !mv.ol && !isNaN(mv.val)) return { k, mv };
  }
  return { k: null, mv: null };
}
function RANGES() { return L.RANGES; }
/* Messwert ins Feld uebernehmen wie mit «Anzeige uebernehmen» */
function uebernehmen(id) { ST.armed = id; L.takeReading(); return L.SAVE.inputs[id]; }

/* ════════ 1. Bauteile ════════ */
for (let s = 1; s <= 899; s++) {
  L.makeParts(s); const P = L.parts();
  const im = (x, n, p) => Math.abs(x / n - 1) <= p + 1e-12;
  F(im(P.R1A, 1000, .018) && im(P.R1B, 1000, .018) && im(P.R3, 3000, .018) && im(P.R10, 1e4, .018)
    && im(P.R15, 15e3, .018) && im(P.R220, 22e4, .018), `Satz ${s}: Festwiderstand ausserhalb 1.8 %`);
  F(im(P.Rpot, 1e4, .03) && im(P.NTC25, 4700, .05), `Satz ${s}: Potentiometer oder NTC ausserhalb der Toleranz`);
  F(P.lead >= .25 && P.lead <= .40, `Satz ${s}: Kabelwiderstand ${P.lead}`);
  F(P.lamps.every(l => im(l.Rc, 6.4, .06) && im(l.Rh, 72, .03)), `Satz ${s}: Lampe ausserhalb der Toleranz`);
  const a = JSON.stringify(P); L.makeParts(s); F(JSON.stringify(L.parts()) === a, `Satz ${s}: nicht reproduzierbar`);
}

/* ════════ 2. Schaltungsrechner ════════ */
{
  const R = (id, a, b, R) => ({ t: 'R', id, a, b, R });
  let r = L.solveMNA([R('a', 'P', 'x', 1000), R('b', 'x', 'M', 3000), { t: 'V', a: 'P', b: 'M', U: 12 }], 'M');
  F(rel(r.V.x, 9) < 1e-6 && rel(r.I.a, 0.003) < 1e-6, 'MNA Reihe 1 kΩ + 3 kΩ an 12 V');
  r = L.solveMNA([R('a', 'P', 'M', 1e4), R('b', 'P', 'M', 1.5e4), { t: 'V', a: 'P', b: 'M', U: 12 }], 'M');
  F(rel(r.I.a, 1.2e-3) < 1e-6 && rel(r.I.b, 0.8e-3) < 1e-6, 'MNA parallel 10 kΩ ∥ 15 kΩ');
  r = L.solveMNA([R('a', 'P', 'T', 3000), R('b', 'T', 'M', 1e4), R('c', 'T', 'M', 1.5e4), { t: 'V', a: 'P', b: 'M', U: 12 }], 'M');
  F(rel(r.V.T, 8) < 1e-6 && rel(r.I.a, 4 / 3e3) < 1e-6, 'MNA gemischt 3 kΩ + (10 kΩ ∥ 15 kΩ)');
  r = L.solveMNA([R('a', 'A', 'B', 1000)], 'B', { a: 'A', b: 'B', I: 1e-3 });
  F(rel(r.V.A - r.V.B, 1) < 1e-6, 'MNA Messstrom des Ohmmeters');
  // Zufallsnetze: Knotenregel an jedem Knoten, Quelle haelt ihre Spannung
  let z = 12345; const rnd = () => (z = (z * 1103515245 + 12345) % 2147483648) / 2147483648;
  for (let k = 0; k < 300; k++) {
    const kn = ['M', 'P', 'n1', 'n2', 'n3', 'n4'], els = [];
    for (let i = 1; i < kn.length; i++) els.push(R('k' + i, kn[i], kn[Math.floor(rnd() * i)], 10 ** (1 + 4 * rnd())));
    for (let i = 0; i < 4; i++) { const a = kn[Math.floor(rnd() * 6)], b = kn[Math.floor(rnd() * 6)]; if (a !== b) els.push(R('z' + i, a, b, 10 ** (1 + 4 * rnd()))); }
    const U = 1 + 11 * rnd(); r = L.solveMNA(els.concat([{ t: 'V', a: 'P', b: 'M', U }]), 'M');
    F(Math.abs(r.V.P - U) < 1e-9, `Zufallsnetz ${k}: Quellenspannung`);
    for (const n of ['n1', 'n2', 'n3', 'n4']) {
      let s = 0, g = 0; els.forEach(e => { if (e.a === n) s += r.I[e.id]; if (e.b === n) s -= r.I[e.id]; g += 1 / e.R; });
      F(Math.abs(s) < 1e-9 * Math.max(1, U * g), `Zufallsnetz ${k}: Knotenregel an ${n} (${s})`);
    }
  }
}

/* ════════ 3. Netzgeraet ════════ */
L.makeParts(1);
for (const cid of ['serie', 'par', 'gem', 'poti', 'klR', 'klL', 'l3s', 'l3p']) {
  for (const U of [0, 2, 6, 12, 20]) for (const I of [0.001, 0.005, 0.05, 0.3, 2]) {
    const st = Object.assign({}, ST, { psu: { on: true, U, I }, open: {}, am: null, lampR: [6.4, 6.4, 6.4], lampOut: [false, false, false], load: false, pot: 0.5 });
    const r = L.solveCirc(C[cid], st);
    F(r.Iout <= I + 1e-9, `${cid} U=${U} I=${I}: Strom ${r.Iout} ueber der Begrenzung`);
    if (r.cc) F(r.U < U + 1e-9, `${cid} U=${U} I=${I}: CC, aber Spannung nicht kleiner`);
    else F(Math.abs(r.U - U) < 1e-9, `${cid} U=${U} I=${I}: Ausgangsspannung ${r.U}`);
  }
  const aus = L.solveCirc(C[cid], Object.assign({}, ST, { psu: { on: false, U: 12, I: 1 } }));
  F(aus.Iout === 0 && aus.U === 0, `${cid}: Netzgeraet aus, trotzdem Strom`);
}

/* ════════ 4. Multimeter ════════ */
L.show('p2a');
{
  // Aufloesung, OL, kein Dezimalkomma in jedem Bereich
  aufbau('serie', { psu: true, sock: 'VO', rot: 'v1a', schwarz: 'retb' });
  for (const k of ['V400m', 'V4', 'V40', 'V400', 'V1000']) {
    ST.dial = k; laufen(.5); const mv = L.shown(), R = L.RANGES[k];
    if (12 >= R.max) F(mv.ol && /OL/.test(mv.txt), `Bereich ${k}: 12 V ohne OL`);
    else F(!mv.ol && mv.txt === (12 * R.sc).toFixed(R.d) && mv.unit === R.u, `Bereich ${k}: Anzeige ${mv.txt} ${mv.unit}`);
    F(mv.txt.indexOf(',') < 0, `Bereich ${k}: Dezimalkomma`);
  }
  // Polung: Spitzen vertauscht zeigt negativ
  aufbau('serie', { psu: true, dial: 'V40', rot: 'retb', schwarz: 'v1a' }); laufen(.5);
  F(L.shown().val < 0, 'Voltmeter mit vertauschten Spitzen nicht negativ');
  // Voltmeter mit rotem Kabel in der Strombuchse
  aufbau('serie', { psu: true, dial: 'V40', sock: 'mA', rot: 'v1b', schwarz: 'z12a' });
  F(L.shown().warn === 'sockA' || L.meterValue().warn === 'sockA', 'Voltmeter in mA-Buchse ohne Warnung');
  // Ohmmeter unter Spannung
  aufbau('klR', { psu: true, dial: 'O4k', rot: 'P', schwarz: 'M' });
  F(L.meterValue().warn === 'ohmlive', 'Ohmmeter unter Spannung ohne Warnung');
  // Amperemeter in der Luecke: misst den Strom, Kreis bleibt fast gleich
  aufbau('serie', { psu: true, open: { v1: true }, sock: 'mA', dial: 'A40m', rot: 'v1a', schwarz: 'v1b' });
  F(Math.abs(L.shown().val - 12 / (L.parts().R1A + L.parts().R3)) < 2e-5, 'Amperemeter in der Luecke: ' + L.shown().txt);
  // Luecke offen, Amperemeter nicht eingesetzt: kein Strom
  aufbau('serie', { psu: true, open: { v1: true }, sock: 'VO', dial: 'V40', rot: 'z12b', schwarz: 'reta' });
  F(Math.abs(L.shown().val) < 1e-3, 'offener Kreis: Spannung am 3 kΩ nicht null');
  // Amperemeter parallel an der Quelle: begrenzt durch CC, Sicherung haelt bei 50 mA
  aufbau('serie', { psu: true, I: 0.05, sock: 'mA', dial: 'A400m', rot: 'v1a', schwarz: 'retb', dauer: 2 });
  F(ST.fuse && ST.last.cc, 'Amperemeter parallel bei 50 mA: Sicherung oder CC falsch');
  // ... und brennt bei 2 A Begrenzung durch
  aufbau('serie', { psu: true, I: 2, sock: 'mA', dial: 'A400m', rot: 'v1a', schwarz: 'retb', dauer: 1 });
  F(!ST.fuse, 'Amperemeter parallel bei 2 A: Sicherung brennt nicht durch');
  F(L.meterValue().warn === 'fuse', 'durchgebrannte Sicherung ohne Meldung');
  // 20-A-Buchse haelt 2 A aus
  aufbau('serie', { psu: true, I: 2, sock: 'A20', dial: 'A20', rot: 'v1a', schwarz: 'retb', dauer: 1 });
  F(ST.fuse && Math.abs(L.shown().val - 2) < 0.02, '20-A-Bereich bei 2 A: ' + L.shown().txt);
}

/* ════════ 5. Modelle ════════ */
{
  L.makeParts(1); const P = L.parts();
  F(rel(L.ntcR(25), P.NTC25) < 1e-12, 'NTC: Eichpunkt 25 °C');
  let ok = true; for (let T = 0; T < 80; T++) if (!(L.ntcR(T + 1) < L.ntcR(T))) ok = false;
  F(ok, 'NTC: Widerstand faellt nicht mit der Temperatur');
  const l = { Rc: 6.4, Rh: 72 };
  F(rel(L.lampRss(l, 0), 6.4) < 1e-12 && rel(L.lampRss(l, 2), 72) < 1e-12, 'Lampe: kalt 6.4 Ω, bei 2 W 72 Ω');
  const Rss = U => { let R = 72; for (let k = 0; k < 500; k++) R = L.lampRss(l, U * U / R); return R; };
  // Referenz aus python3: 4 V 43.97 Ω, 12 V 72.00 Ω, 1 V 24.72 Ω; Exponent 4..12 V 0.551
  F(Math.abs(Rss(4) - 43.97) < .01 && Math.abs(Rss(12) - 72) < .01 && Math.abs(Rss(1) - 24.72) < .01, 'Lampe: Kennlinie weicht von python3 ab');
  F(Math.abs(Math.log((12 / Rss(12)) / (4 / Rss(4))) / Math.log(3) - 0.551) < .002, 'Lampe: Exponent der Kennlinie nicht 0.55');
}

/* ════════ 6. Arbeitsblatt ════════ */
// 6a. Feld-IDs ueber alle Posten eindeutig
{
  const ids = {};
  const sammle = c => { if (c && c.id && c.k !== 'auto') ids[c.id] = (ids[c.id] || 0) + 1; };
  L.POSTEN.filter(p => p.sheet).forEach(p => p.sheet().forEach(b => {
    if (b.t === 'table') b.rows.forEach(r => r.cells.forEach(sammle));
    if (b.t === 'calc') b.items.forEach(sammle);
    if (b.t === 'sent') b.parts.forEach(x => typeof x !== 'string' && sammle(x));
    if (b.t === 'q') sammle(b.c);
  }));
  const doppelt = Object.keys(ids).filter(k => ids[k] > 1);
  F(!doppelt.length, 'Feld-IDs mehrfach vergeben: ' + doppelt.join(', '));
}
// 6b. Musterloesungen der Vorbereitung (nachgerechnet in python3)
const MUSTER = {
  '1a.R2.p': 4, '1a.R3s.p': 221, '1a.R3d.p': 1,
  '1b.c1': 6, '1b.c2': 9, '1b.R4.p': 500, '1b.R5.p': 6, '1b.R6.p': 995.475, '1b.R6d.p': -4.525, '1b.R7.p': 9,
  '1c.I': 0.16667, '1c.R': 72, '1c.lb.p': 72,
  '2a.R': 4, '2a.I': 3, '2a.U1': 3, '2a.U2': 9, '2a.U1.p': 3, '2a.U2.p': 9, '2a.Ma.p': 0, '2a.Iv.p': 3, '2a.Iz.p': 3,
  '2b.R': 6, '2b.I10': 1.2, '2b.I15': 0.8, '2b.I': 2, '2b.U10.p': 12, '2b.U15.p': 12, '2b.I10.p': 1.2, '2b.I15.p': 0.8, '2b.Iz.p': 2, '2b.Kn.p': 2,
  '2c.c1': 6, '2c.c2': 9, '2c.c3': 1.33333, '2c.c4': 4, '2c.c5': 8, '2c.c6': 0.8, '2c.c7': 0.53333,
  '2c.U3.p': 4, '2c.U10.p': 8, '2c.U15.p': 8, '2c.Ma.p': 0, '2c.I3.p': 1.33333, '2c.I10.p': 0.8, '2c.I15.p': 0.53333, '2c.Kn.p': 1.33333,
  '2d.a1.p': 0, '2d.mi.p': 6, '2d.a2.p': 12, '2d.bel.p': 4.8,
  '3b.I12': 166.667,
  '4.U1.sp': 4, '4.U2.sp': 4, '4.U3.sp': 4, '4.U1.pp': 12, '4.U2.pp': 12, '4.U3.pp': 12,
  '4.Ig.sp': 55.556, '4.Ig.pp': 500, '4.Il.sp': 55.556, '4.Il.pp': 166.667, '4.R.sp': 72, '4.R.pp': 72, '4.P.sp': 0.2222, '4.P.pp': 2,
};
const KL_PRED = { 0: 0, 2: 2, 4: 4, 6: 6, 8: 8, 10: 10, 12: 12 };
for (const p of L.POSTEN.filter(p => p.sheet)) {
  L.show(p.id);
  const felder = Object.values(L.ALL).filter(c => c.ans !== undefined && c.role !== 'meas');
  for (const c of felder) {
    if (c.k === 'sel') continue;
    let soll = MUSTER[c.id];
    if (soll === undefined && /^klR\.pred\./.test(c.id)) soll = KL_PRED[c.id.split('.')[2]];
    F(soll !== undefined, `${c.id}: keine eigene Musterloesung im Test`);
    if (soll === undefined) continue;
    F(Math.abs(c.ans - soll) <= Math.max(Math.abs(soll) * c.tol, c.abs ?? 0.005) && Math.abs(c.ans - soll) < 0.006 * Math.max(1, Math.abs(soll)),
      `${c.id}: Musterloesung ${c.ans} statt ${soll}`);
  }
  // richtig eingetragen -> alle ✓, um das Vierfache der Toleranz daneben -> ✗
  const daneben = c => c.ans + 4 * Math.max(Math.abs(c.ans) * (c.tol ?? .02), c.abs ?? 0.005);
  for (const c of felder) L.SAVE.inputs[c.id] = c.k === 'sel' ? c.ans : String(c.ans);
  L.checkPrep();
  for (const c of felder) F(W.document.getElementById('mk-' + c.id).className.includes('ok'), `${p.id}: Vorbereitung ${c.id} trotz richtiger Antwort nicht ✓`);
  for (const c of felder) if (c.k === 'num') L.SAVE.inputs[c.id] = String(daneben(c));
  L.checkPrep();
  for (const c of felder) if (c.k === 'num') F(W.document.getElementById('mk-' + c.id).className.includes('bad'), `${p.id}: Vorbereitung ${c.id} weit daneben, trotzdem ✓`);
  for (const c of felder) delete L.SAVE.inputs[c.id];
}

// 6c. Jeder pruefbare Messwert: am Posten messen, uebernehmen, pruefen
function messePosten(pid, satz) {
  const P = L.parts(), gemessen = {}, notiz = [];
  const mess = (id, cid, o, f) => {
    aufbau(cid, o);
    const { mv } = ablesen(f);
    if (!mv) { notiz.push(`${id}: keine Anzeige ohne OL`); return NaN; }
    const s = uebernehmen(id);
    F(s !== undefined && s.indexOf(',') < 0, `Satz ${satz} ${id}: Uebernahme «${s}»`);
    gemessen[id] = Number(s); return Number(s);
  };
  const setze = (id, v, d = 3) => { L.SAVE.inputs[id] = v.toFixed(d); gemessen[id] = Number(v.toFixed(d)); };
  const netz = (cid, o) => { aufbau(cid, Object.assign({ psu: true, dauer: 8 }, o)); return { U: ST.last.U, I: ST.last.Iout }; };
  if (pid === 'p1a') {
    for (const k of ['R1A', 'R1B', 'R3', 'R10', 'R15', 'R220']) mess(`1a.${k}.m`, 'single', { single: k, rot: 'A', schwarz: 'B' }, 'O');
    mess('1a.fing.m', 'single', { single: 'R220', finger: true, rot: 'A', schwarz: 'B' }, 'O');
    mess('1a.R2.m', 'r2', { rot: 'A', schwarz: 'B' }, 'O');
    mess('1a.R3s.m', 'r3', { rot: 'A', schwarz: 'B' }, 'O');
    setze('1a.R3d.m', gemessen['1a.R3s.m'] - gemessen['1a.R220.m']);
  }
  if (pid === 'p1b') {
    for (const [id, cid] of [['1b.R4.m', 'r4'], ['1b.R5.m', 'r5'], ['1b.R6.m', 'r6'], ['1b.R7.m', 'r7']]) mess(id, cid, { rot: 'A', schwarz: 'B' }, 'O');
    aufbau('single', { single: 'R1A', rot: 'A', schwarz: 'B' }); ablesen('O');
    setze('1b.R6d.m', gemessen['1b.R6.m'] - L.shown().val, 1);
  }
  if (pid === 'p1c') {
    mess('1c.kab.m', 'single', { touch: true }, 'O');
    mess('1c.ntc0.m', 'ntc', { ntcT: 22, rot: 'A', schwarz: 'B' }, 'O');
    // «Kabel abziehen»: kalte Lampe minus Kabelwiderstand
    aufbau('lampcold', { rot: 'A', schwarz: 'B', dauer: 5 }); ablesen('O');
    setze('1c.lk.m', L.shown().val - gemessen['1c.kab.m'], 1);
    const w = netz('klL', { U: 12, I: 0.3 }); setze('1c.lb.m', w.U / w.I, 1);
    // NTC in der Hand: nach einer Minute kleiner als kalt
    aufbau('ntc', { ntcT: 22, heat: 'hand', rot: 'A', schwarz: 'B', dauer: 60 });
    F(L.ohmReading() < L.ntcR(22), `Satz ${satz}: NTC in der Hand nicht kleiner als kalt`);
  }
  if (pid === 'p2a') {
    mess('2a.U0.m', 'serie', { psu: true, rot: 'v1a', schwarz: 'retb' }, 'V');
    mess('2a.U1.m', 'serie', { psu: true, rot: 'v1b', schwarz: 'z12a' }, 'V');
    mess('2a.U2.m', 'serie', { psu: true, rot: 'z12b', schwarz: 'reta' }, 'V');
    setze('2a.Ma.m', gemessen['2a.U0.m'] - gemessen['2a.U1.m'] - gemessen['2a.U2.m'], 2);
    mess('2a.Iv.m', 'serie', { psu: true, open: { v1: true }, sock: 'mA', rot: 'v1a', schwarz: 'v1b' }, 'A');
    mess('2a.Iz.m', 'serie', { psu: true, open: { z12: true }, sock: 'mA', rot: 'z12a', schwarz: 'z12b' }, 'A');
  }
  if (pid === 'p2b') {
    mess('2b.U10.m', 'par', { psu: true, rot: 'b10a', schwarz: 'M' }, 'V');
    mess('2b.U15.m', 'par', { psu: true, rot: 'b15a', schwarz: 'M' }, 'V');
    mess('2b.I10.m', 'par', { psu: true, open: { b10: true }, sock: 'mA', rot: 'b10a', schwarz: 'b10b' }, 'A');
    mess('2b.I15.m', 'par', { psu: true, open: { b15: true }, sock: 'mA', rot: 'b15a', schwarz: 'b15b' }, 'A');
    mess('2b.Iz.m', 'par', { psu: true, open: { zul: true }, sock: 'mA', rot: 'zula', schwarz: 'zulb' }, 'A');
    F(Math.abs(gemessen['2b.I10.m'] + gemessen['2b.I15.m'] - gemessen['2b.Iz.m']) < 0.03, `Satz ${satz}: Knotenregel 2b gemessen`);
  }
  if (pid === 'p2c') {
    mess('2c.U3.m', 'gem', { psu: true, rot: 'P', schwarz: 'r3b' }, 'V');
    mess('2c.U10.m', 'gem', { psu: true, rot: 'b10a', schwarz: 'M' }, 'V');
    mess('2c.U15.m', 'gem', { psu: true, rot: 'b15a', schwarz: 'M' }, 'V');
    setze('2c.Ma.m', 12 - gemessen['2c.U3.m'] - gemessen['2c.U10.m'], 2);
    mess('2c.I3.m', 'gem', { psu: true, open: { r3: true }, sock: 'mA', rot: 'r3a', schwarz: 'r3b' }, 'A');
    mess('2c.I10.m', 'gem', { psu: true, open: { b10: true }, sock: 'mA', rot: 'b10a', schwarz: 'b10b' }, 'A');
    mess('2c.I15.m', 'gem', { psu: true, open: { b15: true }, sock: 'mA', rot: 'b15a', schwarz: 'b15b' }, 'A');
    F(Math.abs(gemessen['2c.I10.m'] + gemessen['2c.I15.m'] - gemessen['2c.I3.m']) < 0.03, `Satz ${satz}: Knotenregel 2c gemessen`);
  }
  if (pid === 'p2d') {
    mess('2d.a1.m', 'poti', { psu: true, pot: 0, rot: 'S', schwarz: 'M' }, 'V');
    mess('2d.mi.m', 'poti', { psu: true, pot: 0.5, rot: 'S', schwarz: 'M' }, 'V');
    mess('2d.a2.m', 'poti', { psu: true, pot: 1, rot: 'S', schwarz: 'M' }, 'V');
    mess('2d.bel.m', 'poti', { psu: true, pot: 0.5, load: true, rot: 'S', schwarz: 'M' }, 'V');
  }
  if (pid === 'p3a') {
    for (const U of [0, 2, 4, 6, 8, 10, 12]) { netz('klR', { U, I: 0.05, dauer: 1 }); L.klTake('klR'); }
    const pts = L.SAVE.inputs['kl.klR'] || [];
    F(pts.length === 7, `Satz ${satz}: Kennlinie 1 kΩ hat ${pts.length} Punkte`);
    pts.filter(q => q.us >= 6).forEach(q => F(rel(q.U / q.I, P.R1A) < 0.03, `Satz ${satz}: Kennlinie 1 kΩ bei ${q.us} V: ${q.U / q.I} Ω`));
  }
  if (pid === 'p3b') {
    for (const U of [0, 0.5, 1, 2, 4, 6, 8, 10, 12]) { netz('klL', { U, I: 0.3 }); L.klTake('klL'); F(!ST.last.cc, `Satz ${satz}: Lampe bei ${U} V nach 8 s noch im CC-Betrieb`); }
    const pts = (L.SAVE.inputs['kl.klL'] || []).filter(q => q.us > 0).sort((a, b) => a.us - b.us);
    let krumm = true; for (let i = 1; i < pts.length; i++) if (!(pts[i].U / pts[i].I > pts[i - 1].U / pts[i - 1].I)) krumm = false;
    F(krumm, `Satz ${satz}: Lampenwiderstand steigt nicht mit der Spannung`);
    const p12 = pts.find(q => q.us === 12); setze('3b.Rh', p12.U / p12.I, 1);
    aufbau('single', { touch: true }); ablesen('O'); const kabel = L.shown().val;
    aufbau('lampcold', { rot: 'A', schwarz: 'B', dauer: 5 }); ablesen('O'); setze('3b.Rk', L.shown().val - kabel, 1);
  }
  if (pid === 'p4') {
    for (const [v, cid, knoten] of [['s', 'l3s', [['P', 'n1'], ['n1', 'n2'], ['n2', 'n3']]], ['p', 'l3p', [['p1', 'm1'], ['p2', 'm2'], ['p3', 'm3']]]]) {
      const w = netz(cid, { U: 12, I: 0.6, dauer: 10 });
      F(!ST.last.cc, `Satz ${satz}: ${cid} nach 10 s noch im CC-Betrieb`);
      knoten.forEach(([a, b], i) => mess(`4.U${i + 1}.${v}m`, cid, { psu: true, U: 12, I: 0.6, dauer: 10, rot: a, schwarz: b }, 'V'));
      const Ig = w.I * 1000, Il = v === 's' ? Ig : Ig / 3;
      setze(`4.Ig.${v}m`, Ig, 1); setze(`4.Il.${v}m`, Il, 1);
      setze(`4.R.${v}m`, gemessen[`4.U1.${v}m`] / (Il / 1000), 1); setze(`4.P.${v}m`, gemessen[`4.U1.${v}m`] * Il / 1000, 3);
      // eine Lampe heraus: Reihe alles aus, parallel der Rest an
      aufbau(cid, { psu: true, U: 12, I: 0.6, dauer: 10, lampOut: [true, false, false] });
      const rest = ST.last.I.L1;
      F(v === 's' ? Math.abs(rest) < 1e-6 : rest > 0.1, `Satz ${satz}: ${cid} mit herausgedrehter Lampe: ${rest} A`);
    }
    // Kennlinie 3b bei 4 V = Strom in der Reihe
    const w4 = netz('klL', { U: 4, I: 0.3 }); setze('4.kl4', w4.I * 1000, 0);
  }
  return { gemessen, notiz };
}
const wahl = process.argv.find(a => a.startsWith('--saetze='));
const SAETZE = wahl ? wahl.slice(9).split(',').map(Number)
  : gross ? Array.from({ length: 899 }, (_, i) => i + 1) : [1, 450, 899];
for (const satz of SAETZE) {
  L.SAVE.set = satz; L.makeParts(satz); ST.lampR = L.parts().lamps.map(l => l.Rc);
  L.SAVE.inputs = {};
  for (const p of L.POSTEN.filter(p => p.sheet)) {
    L.show(p.id);
    const pruefbar = Object.values(L.ALL).filter(c => c.k === 'num' && typeof c.truth === 'function').map(c => c.id);
    const { gemessen, notiz } = messePosten(p.id, satz);
    notiz.forEach(n => F(false, `Satz ${satz} ${n}`));
    pruefbar.forEach(id => F(id in gemessen, `Satz ${satz}: ${id} hat im Test keinen Messweg`));
    // pruefen wie mit «Messwerte pruefen» — absichtlich mit unaufgeraeumtem Labor: alle Verbindungen
    // offen (wie nach der Strommessung), eine Lampe herausgedreht; die Sollwerte duerfen davon nicht abhaengen
    Object.assign(ST, { open: Object.fromEntries(Object.keys((ST.circ && ST.circ.bridges) || {}).map(k => [k, true])),
      lampOut: [true, false, false] });
    L.checkMeas();
    for (const id of pruefbar) {
      if (!(id in gemessen)) continue;
      const mk = W.document.getElementById('mk-' + id), c = L.ALL[id];
      F(mk && mk.className.includes('ok'), `Satz ${satz}: ${id} gemessen ${gemessen[id]}, erwartet ${c.truth().toPrecision(5)} — nicht plausibel`);
    }
  }
  // Protokoll: alle Posten, kein NaN, kein undefined, kein Dezimalkomma in Zahlen
  const prot = L.protocolText();
  F(!/NaN|undefined/.test(prot), `Satz ${satz}: Protokoll mit NaN/undefined`);
  F(!/\d,\d/.test(prot.replace(/Datum: [^\n]*/, '')), `Satz ${satz}: Protokoll mit Dezimalkomma`);
}

/* ════════ 7. Eingaben und Anzeigen ════════ */
F(L.num('12,5') === 12.5 && L.num(' 12.5 ') === 12.5 && L.num('−3') === -3 && isNaN(L.num('')) && isNaN(L.num('abc')), 'num(): Eingabeformat');
F(L.fmtN(1.25, 1).indexOf(',') < 0 && L.fmtN(-0.005, 2).indexOf(',') < 0, 'fmtN(): Dezimalkomma');
L.SAVE.inputs = { 'x.p': '4', 'x.m': '4.08' };
F(L.devText('x.p', 'x.m') === '+2.0 %' && L.devText('#10', 'x.p') === '−60.0 %', 'Abweichung: ' + L.devText('x.p', 'x.m'));
L.SAVE.inputs = {};
for (const p of L.POSTEN) {
  L.show(p.id); laufen(.5);
  const text = W.document.getElementById('main').textContent;
  F(!/NaN|undefined/.test(text), `${p.id}: NaN oder undefined auf der Seite`);
  const zaehl = {}; W.document.querySelectorAll('[id]').forEach(e => zaehl[e.id] = (zaehl[e.id] || 0) + 1);
  const d = Object.keys(zaehl).filter(k => zaehl[k] > 1);
  F(!d.length, `${p.id}: doppelte IDs im DOM: ${d.join(', ')}`);
}

console.log('Virtuelles Elektrolabor: ' + faelle + ' Pruefungen, ' + SAETZE.length + ' Bauteilsaetze gemessen, in ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s');
W.close();
if (fehler.length) {
  console.error('[FEHLER] ' + fehler.length + ' Testfaelle fehlgeschlagen:');
  fehler.slice(0, gross ? 400 : 40).forEach(f => console.error('   - ' + f));
  process.exit(1);
}
console.log('SUMME: 0 Fehler');
process.exit(0);
