#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Automatische Tests fuer die Simulation Temperaturausgleich
   (simulationen/temperaturausgleich.html).

   Laedt die Seite in jsdom, fuehrt das Seitenskript aus und prueft das
   Teilchenmodell von aussen:
     - Kelvin/Celsius, Mischtemperatur, Zahlformat
     - Start: Temperaturen exakt wie eingestellt, kein Teilchen ueberlappt
       oder liegt ausserhalb, Wandenergie = S k T_m, gleicher Seed = gleicher Lauf
     - Einzelstoesse: Teilchen-Teilchen (Impuls und Energie, gegen die
       Formeln des geraden elastischen Stosses), Teilchen-Wandteilchen
     - isolierende Wand: E_1 und E_2 je konstant, Q = 0
     - waermeleitende Wand (mehrere Parametersaetze, fester Seed):
       E_ges konstant, kein Teilchen durch die Wand oder aus der Box,
       Waerme von heiss nach kalt, Endtemperaturen innerhalb der
       statistischen Toleranz bei T_m, Phasenfolge 0 -> 1 -> 2
     - gleiche Temperatur, Helium/Argon: kein Nettofluss, Tempoverhaeltnis
     - belegte Zahlenwerte (CODATA 2022, IUPAC 2024), Zahlen der Antworten,
       Quellenblock; Wandenergie im Gleichgewicht = S k T
     - Wand entfernt: Teilchen wechseln die Seite, Energie bleibt, Q ruht
     - Sichern/Laden: Zurueckspulen rechnet exakt denselben Verlauf
     - kein NaN nach langer Laufzeit; Seite: 10 bis 14 Fragen, Steuerung

   Aufruf vom Repo-Root:  node scripts/verify_sim_temperaturausgleich.js
   Exit 0 = alles gruen, Exit 1 = mindestens ein Fehler.
   ───────────────────────────────────────────────────────────── */

const fs = require('fs');
const path = require('path');

let JSDOM, VirtualConsole;
try {
  ({ JSDOM, VirtualConsole } = require('jsdom'));
} catch (e) {
  console.log('jsdom fehlt — `npm install jsdom`. Test uebersprungen.');
  process.exit(0);
}

const datei = path.join(__dirname, '..', 'simulationen', 'temperaturausgleich.html');
if (!fs.existsSync(datei)) {
  console.error('[FEHLER] ' + datei + ' nicht gefunden');
  process.exit(1);
}

const html = fs.readFileSync(datei, 'utf8');
// jsdom hat kein Canvas: die Meldung dazu ist erwartet, die Seite faengt es ab
const dom = new JSDOM(html, { runScripts: 'outside-only', pretendToBeVisual: true, virtualConsole: new VirtualConsole() });
const skripte = [...dom.window.document.querySelectorAll('script')]
  .filter(s => !s.src && s.textContent.indexOf('function step') !== -1);
if (!skripte.length) {
  console.error('[FEHLER] Seitenskript mit step() nicht gefunden');
  process.exit(1);
}
try {
  // In einer Funktion ausgefuehrt (schnellere Variablenzugriffe); Modell und Steuerung herausreichen
  dom.window.eval('(function(){' + skripte[0].textContent +
    '\n;window.__ta = { init, step, setzeWand, temperatur, temperaturArt, energie, impuls, tempoMittel, histogramm, messung, lauf, sichern, laden,' +
    ' kelvinZuCelsius, celsiusZuKelvin, mischtemperatur, schwelle, tempoMittelTheorie, fnum, KB, EJ, GEO, DT, RECN, ARTEN, SZENARIEN, questions,' +
    ' vor, spule, wandSetzen, render, zustand: () => ({ st, rec, ereignisse }) };})()');
} catch (e) {
  console.error('[FEHLER] Seitenskript laeuft nicht: ' + e.message);
  process.exit(1);
}
const M = dom.window.__ta;
const { KB, EJ, GEO, DT, ARTEN } = M;
const kB = 1.380649e-23, u = 1.66053907e-27;

const fehler = []; let faelle = 0;
const F = (ok, was) => { faelle++; if (!ok) fehler.push(was); };
const rel = (a, b) => Math.abs(a - b) / Math.max(1e-12, Math.abs(b));
const t0 = Date.now();

// ── Konstanten und Umrechnungen ──
F(rel(KB, kB / (u * 1e6)) < 1e-5, 'KB passt nicht zu k_B in u (km/s)^2 / K');
F(rel(EJ, u * 1e6 * 1e21) < 1e-5, 'EJ passt nicht zu 1 u (km/s)^2 in 1e-21 J');
F(Math.abs(M.kelvinZuCelsius(0) + 273.15) < 1e-12 && Math.abs(M.kelvinZuCelsius(373.15) - 100) < 1e-12, 'Kelvin -> Celsius');
F(Math.abs(M.celsiusZuKelvin(-273.15)) < 1e-12 && Math.abs(M.celsiusZuKelvin(26.85) - 300) < 1e-12, 'Celsius -> Kelvin');
for (const T of [0, 77, 293.15, 900]) F(Math.abs(M.celsiusZuKelvin(M.kelvinZuCelsius(T)) - T) < 1e-9, 'Umrechnung hin und zurueck bei ' + T);
F(Math.abs(M.mischtemperatur({ N1: 200, N2: 200, T1: 600, T2: 300 }) - 450) < 1e-12, 'T_m gleich viele');
F(Math.abs(M.mischtemperatur({ N1: 40, N2: 200, T1: 900, T2: 300 }) - 400) < 1e-12, 'T_m 40/200');
F(M.fnum(1.25, 2) === '1.25' && M.fnum(-12.5, 1).indexOf(',') < 0 && M.fnum(-0.0001, 1) === '0.0', 'fnum: Dezimalpunkt, kein -0');
F(rel(M.tempoMittelTheorie(300, ARTEN.ne.m) * 1000, Math.sqrt(Math.PI * kB * 300 / (2 * ARTEN.ne.m * u))) < 1e-4, 'mittleres Tempo (2D) gegen SI-Rechnung');
for (const s of M.SZENARIEN) F(s.p.N1 >= 20 && s.p.N2 <= 200 && s.p.T1 >= 100 && s.p.T1 <= 900 && s.p.T2 >= 100 && ARTEN[s.p.art1] && ARTEN[s.p.art2], 'Szenario ausserhalb der Regler: ' + s.name);

// ── Belegte Zahlenwerte (Quellen stehen auf der Seite im Block «Quellen der Zahlenwerte und Modellwahl») ──
{
  // CODATA 2022: k_B exakt, u = 1.66053906892e-27 kg; IUPAC/CIAAW 2024: He 4.0026, Ne 20.180, Ar 39.95, C 12.011
  const uCodata = 1.66053906892e-27;
  F(Math.abs(KB - kB / (uCodata * 1e6)) < 5e-9, 'KB weicht von k_B/u (CODATA 2022) ab');
  F(Math.abs(EJ - uCodata * 1e27) < 5e-6, 'EJ weicht von u (CODATA 2022) ab');
  for (const [k, m] of [['he', 4.0026], ['ne', 20.180], ['ar', 39.95]]) F(Math.abs(ARTEN[k].m - m) < 6e-4, 'Atommasse ' + k + ' nicht wie IUPAC 2024');
  F(GEO.M === 12.011, 'Masse der Wandteilchen nicht wie Kohlenstoff (IUPAC 2024)');
  // Scheibenradien = halbe kinetische Durchmesser 0.26 / 0.275 / 0.34 nm, auf 0.01 nm gerundet
  for (const [k, d] of [['he', .26], ['ne', .275], ['ar', .34]]) F(Math.abs(ARTEN[k].r - d / 2) < .0051, 'Scheibenradius ' + k + ' passt nicht zum kinetischen Durchmesser');
  // Die Auswahlfelder nennen dieselben Massen, mit denen gerechnet wird
  const d = dom.window.document;
  for (const id of ['art1', 'art2']) for (const o of d.getElementById(id).options) {
    const z = Number((o.textContent.match(/\(([\d.]+) u/) || [])[1]);
    F(Math.abs(z - ARTEN[o.value].m) < .006, 'Auswahlfeld ' + id + ': ' + o.textContent + ' passt nicht zu ' + ARTEN[o.value].m + ' u');
  }
  // Mittleres Tempo: ebenes Modell gegen den Raum, «rund ein Viertel hoeher» = 4/pi
  const v2 = M.tempoMittelTheorie(300, ARTEN.ne.m) * 1000, v3 = Math.sqrt(8 * kB * 300 / (Math.PI * ARTEN.ne.m * uCodata));
  F(Math.abs(v2 - 441) < .5 && Math.abs(v3 - 561) < .5 && Math.abs(v3 / v2 - 4 / Math.PI) < 1e-4, 'Tempo Neon 300 K: ' + v2.toFixed(1) + ' / ' + v3.toFixed(1));
  // Zahlen in den Antworten: Tempi (Fragen 10 und 12), Schwankung, Energieverhaeltnis
  const antw = M.questions.map(q => q[1]).join('\n');
  const rund10 = v => String(Math.round(v / 10) * 10);
  for (const [T, k] of [[400, 'he'], [400, 'ar'], [300, 'ne'], [600, 'ne']]) { const z = rund10(M.tempoMittelTheorie(T, ARTEN[k].m) * 1000); F(antw.indexOf('\\(' + z + '\\;\\text{m/s}\\)') >= 0, 'Antwort nennt das Tempo ' + z + ' m/s (' + k + ', ' + T + ' K) nicht'); }
  F(Math.abs(M.schwelle({ N1: 200, N2: 200, T1: 600, T2: 300 }) - 45) < 1e-9 && antw.indexOf('rund \\(45\\;\\text{K}\\)') >= 0, 'natuerliche Schwankung bei je 200 Teilchen nicht 45 K');
  F(Math.abs(200 * 300 / (40 * 900) - 1.7) < .05 && antw.indexOf('1.7-mal') >= 0, 'Energieverhaeltnis Szenario 2');
  // Glas Wasser (2 dl): Molekuelzahl und relative Schwankung 1/sqrt(N)
  const NW = 200 / 18.015 * 6.02214076e23;
  F(Math.abs(NW / 7e24 - 1) < .06 && Math.abs(1 / Math.sqrt(NW) / 4e-13 - 1) < .06 && Math.abs(1 / Math.sqrt(200) - .07) < .001 && antw.indexOf('7\\cdot10^{24}') >= 0 && antw.indexOf('4\\cdot10^{-13}') >= 0, 'Glas Wasser: Teilchenzahl oder Schwankung');
  // Dichtevergleich im Quellenblock: Modell rund 0.6 nm, Luft bei Normaldruck und 0 Grad C rund 3.3 nm; Federhaerte in N/m
  F(Math.abs(Math.sqrt(GEO.L * GEO.H / 200) - .6) < .05 && Math.abs(Math.cbrt(kB * 273.15 / 101325) * 1e9 - 3.3) < .05, 'Teilchenabstaende im Quellenblock');
  F(Math.abs(GEO.kappa * uCodata / 1e-24 - .43) < .005, 'Federhaerte in N/m');
  const qb = d.querySelector('details.quellen');
  F(!!qb && [...qb.querySelectorAll('a')].length >= 4 && [...qb.querySelectorAll('a')].every(a => a.target === '_blank' && a.rel === 'noopener' && /^https:\/\/(www\.bipm\.org|physics\.nist\.gov|www\.nist\.gov|www\.ciaaw\.org)\//.test(a.href)), 'Quellenblock fehlt oder Links ohne target/rel');
  F(!/Richtwert/.test(d.body.textContent), 'Das Wort «Richtwert» steht noch auf der Seite');
}
// ── Die Wand speichert je Wandteilchen k_B T (ein Freiheitsgrad der Bewegung, einer der Feder) und verschiebt T_m nicht ──
{
  const p = { N1: 200, N2: 200, T1: 500, T2: 500, art1: 'ne', art2: 'ne' }; let sw = 0, sg = 0, n = 0;
  for (const seed of [1, 2, 3]) { const { R } = M.lauf(p, seed, [{ t: 0, mode: 1 }], 200); for (const r of R) if (r.t > 20) { sw += r.EW; sg += r.E1 + r.E2; n++; } }
  F(Math.abs(sw / n / (GEO.S * kB * 1e21 * 500) - 1) < .08, 'Wandenergie im Gleichgewicht ' + (sw / n).toFixed(1) + ' statt S k T = ' + (GEO.S * kB * 1e21 * 500).toFixed(1));
  F(Math.abs(sg / n / (400 * kB * 1e21 * 500) - 1) < .01, 'Gas gibt im Gleichgewicht netto Energie an die Wand ab oder nimmt welche auf');
}

// ── Hilfen ──
function drinnen(st) {            // jedes Teilchen in der Box und auf seiner Seite der Wand
  for (let i = 0; i < st.N; i++) {
    const r = st.r[i], x = st.x[i], y = st.y[i];
    if (!(x >= r - 1e-9 && x <= GEO.W - r + 1e-9 && y >= r - 1e-9 && y <= GEO.H - r + 1e-9)) return 'Teilchen ' + i + ' ausserhalb der Box';
    if (!Number.isFinite(x + y + st.vx[i] + st.vy[i])) return 'NaN bei Teilchen ' + i;
    if (st.mode < 2) {
      const j = Math.min(GEO.S - 1, Math.max(0, Math.floor(y / GEO.H * GEO.S))), s = st.grp[i] ? -1 : 1;
      // Stoesst im selben Schritt ein zweites Teilchen dasselbe Wandteilchen an, darf das erste bis zum
      // naechsten Schritt um einen Bruchteil der Wanddicke eintauchen — nie bis zur Wandmitte.
      const tief = s * (x - (st.xs[j] - s * (GEO.th / 2 + r)));
      if (tief > GEO.th / 2 || s * (x - st.xs[j]) >= 0) return 'Teilchen ' + i + ' in oder hinter der Wand (' + tief.toFixed(3) + ' nm)';
    }
  }
  return '';
}
const P0 = { N1: 100, N2: 100, T1: 600, T2: 300, art1: 'ne', art2: 'ne' };

// ── Startzustand ──
for (const [p, seed] of [[P0, 1], [{ N1: 200, N2: 200, T1: 900, T2: 100, art1: 'ar', art2: 'he' }, 7], [{ N1: 20, N2: 200, T1: 100, T2: 900, art1: 'he', art2: 'ar' }, 3]]) {
  const st = M.init(p, seed), w = JSON.stringify(p);
  F(rel(M.temperatur(st, 0), p.T1) < 1e-9 && rel(M.temperatur(st, 1), p.T2) < 1e-9, w + ': Starttemperatur nicht exakt');
  const e = M.energie(st);
  F(e.n1 === p.N1 && e.n2 === p.N2, w + ': Teilchenzahlen');
  F(rel(e.E1, p.N1 * KB * p.T1) < 1e-9 && rel(e.EW, GEO.S * KB * M.mischtemperatur(p)) < 1e-9, w + ': Startenergien');
  for (const k of [0, 1]) { const q = M.impuls(st, k); F(Math.abs(q.px) < 1e-9 && Math.abs(q.py) < 1e-9, w + ': Kammer ' + (k + 1) + ' driftet beim Start'); }
  F(drinnen(st) === '', w + ': ' + drinnen(st));
  let ueber = 0;
  for (let i = 0; i < st.N; i++) for (let j = i + 1; j < st.N; j++) if (Math.hypot(st.x[i] - st.x[j], st.y[i] - st.y[j]) < st.r[i] + st.r[j]) ueber++;
  F(ueber === 0, w + ': ' + ueber + ' Teilchen ueberlappen beim Start');
  F(M.histogramm(st, 0).reduce((a, b) => a + b, 0) === p.N1 && M.histogramm(st, 1).reduce((a, b) => a + b, 0) === p.N2, w + ': Histogramm zaehlt nicht alle Teilchen');
}
{ // Reproduzierbarkeit
  const a = M.init(P0, 5), b = M.init(P0, 5), c = M.init(P0, 6);
  M.setzeWand(a, 1); M.setzeWand(b, 1); M.setzeWand(c, 1);
  for (let i = 0; i < 2000; i++) { M.step(a); M.step(b); M.step(c); }
  let gleich = true, anders = false;
  for (let i = 0; i < a.N; i++) { if (a.x[i] !== b.x[i] || a.vy[i] !== b.vy[i]) gleich = false; if (a.x[i] !== c.x[i]) anders = true; }
  F(gleich, 'gleicher Seed ergibt nicht denselben Lauf');
  F(anders, 'anderer Seed ergibt denselben Lauf');
}

// ── Einzelstoss Teilchen-Teilchen: gerader elastischer Stoss, Helium auf Argon ──
{
  const st = M.init({ N1: 20, N2: 20, T1: 300, T2: 300, art1: 'he', art2: 'ar' }, 1);
  M.setzeWand(st, 2);
  for (let i = 0; i < st.N; i++) { st.x[i] = 1 + (i % 8) * 1.9; st.y[i] = 8 + Math.floor(i / 8) * .5; st.vx[i] = 0; st.vy[i] = 0; }
  const a = 0, b = 20, m1 = st.m[a], m2 = st.m[b], v1 = 1.3, v2 = -0.4;
  st.x[a] = 4; st.y[a] = 3; st.vx[a] = v1; st.x[b] = 4.5; st.y[b] = 3; st.vx[b] = v2;
  const E0 = M.energie(st).ges, p0 = M.impuls(st);
  for (let i = 0; i < 40; i++) M.step(st);
  const E1 = M.energie(st).ges, p1 = M.impuls(st);
  F(rel(E1, E0) < 1e-12, 'Zweierstoss: Energie nicht erhalten');
  F(Math.abs(p1.px - p0.px) < 1e-12 && Math.abs(p1.py - p0.py) < 1e-12, 'Zweierstoss: Impuls nicht erhalten');
  F(Math.abs(st.vx[a] - ((m1 - m2) * v1 + 2 * m2 * v2) / (m1 + m2)) < 1e-12, 'Zweierstoss: v1 nach dem Stoss');
  F(Math.abs(st.vx[b] - ((m2 - m1) * v2 + 2 * m1 * v1) / (m1 + m2)) < 1e-12, 'Zweierstoss: v2 nach dem Stoss');
  // schiefer Stoss gleicher Massen
  const s2 = M.init({ N1: 20, N2: 20, T1: 300, T2: 300, art1: 'ne', art2: 'ne' }, 1); M.setzeWand(s2, 2);
  for (let i = 0; i < s2.N; i++) { s2.x[i] = 1 + (i % 8) * 1.9; s2.y[i] = 8 + Math.floor(i / 8) * .5; s2.vx[i] = 0; s2.vy[i] = 0; }
  s2.x[0] = 4; s2.y[0] = 3; s2.vx[0] = 1; s2.x[1] = 4.6; s2.y[1] = 3.15;
  const Ea = M.energie(s2).ges, pa = M.impuls(s2); for (let i = 0; i < 40; i++) M.step(s2); const pb = M.impuls(s2);
  F(rel(M.energie(s2).ges, Ea) < 1e-12 && Math.abs(pb.px - pa.px) < 1e-12 && Math.abs(pb.py - pa.py) < 1e-12 && Math.abs(s2.vy[1]) > 1e-3, 'schiefer Stoss: Energie/Impuls');
}
// ── Einzelstoss Teilchen-Wandteilchen (waermeleitend) und starre Wand (isolierend) ──
for (const mode of [0, 1]) {
  const st = M.init({ N1: 20, N2: 20, T1: 300, T2: 300, art1: 'ar', art2: 'ar' }, 1);
  for (let i = 0; i < st.N; i++) { st.vx[i] = 0; st.vy[i] = 0; }
  for (let j = 0; j < GEO.S; j++) { st.xs[j] = GEO.xw; st.u[j] = 0; }
  M.setzeWand(st, mode);
  const v0 = 1.1, y0 = st.y[0];
  st.x[0] = GEO.xw - GEO.th / 2 - st.r[0] - 0.05; st.vx[0] = v0;
  const E0 = M.energie(st).ges;
  for (let i = 0; i < 6; i++) M.step(st);
  F(rel(M.energie(st).ges, E0) < 1e-12, 'Wandstoss (mode ' + mode + '): Energie nicht erhalten');
  if (mode === 0) F(Math.abs(st.vx[0] + v0) < 1e-12 && st.Q === 0, 'starre Wand: Teilchen prallt nicht mit gleichem Tempo zurueck');
  else {
    const m = st.m[0], soll = (m - GEO.M) / (m + GEO.M) * v0;
    F(Math.abs(st.vx[0] - soll) < 1e-9, 'Wandteilchen: Teilchen nach dem Stoss ' + st.vx[0] + ' statt ' + soll);
    F(st.qL > 0 && rel(st.qL, .5 * m * (v0 * v0 - soll * soll)) < 1e-9, 'Wandteilchen: abgegebene Energie falsch gezaehlt');
  }
  F(st.y[0] === y0, 'Wandstoss aendert y');
}

// ── Isolierende Wand: nichts geschieht ──
{
  const st = M.init(P0, 2), a = M.energie(st); let schlecht = '';
  for (let i = 0; i < 4000; i++) { M.step(st); if (i % 100 === 0 && !schlecht) schlecht = drinnen(st); }
  const b = M.energie(st);
  F(rel(b.E1, a.E1) < 1e-10 && rel(b.E2, a.E2) < 1e-10 && rel(b.EW, a.EW) < 1e-12, 'isolierend: Energie einer Kammer aendert sich');
  F(st.Q === 0 && st.phase === 0, 'isolierend: Q oder Phase falsch');
  F(schlecht === '', 'isolierend: ' + schlecht);
}

// ── Waermeleitende Wand: mehrere Parametersaetze, fester Seed ──
const saetze = [
  [{ N1: 200, N2: 200, T1: 600, T2: 300, art1: 'ne', art2: 'ne' }, 1],
  [{ N1: 40, N2: 200, T1: 900, T2: 300, art1: 'ne', art2: 'ne' }, 1],
  [{ N1: 200, N2: 200, T1: 300, T2: 600, art1: 'he', art2: 'ar' }, 2],
  [{ N1: 150, N2: 100, T1: 800, T2: 200, art1: 'ar', art2: 'he' }, 4],
];
for (const [p, seed] of saetze) {
  const w = JSON.stringify(p), Tm = M.mischtemperatur(p), TEND = 360;
  const st = M.init(p, seed), R = [M.messung(st)]; let schlecht = '';
  while (st.n < Math.round(TEND / DT)) {
    if (st.n === 500) M.setzeWand(st, 1);
    M.step(st);
    if (st.n % M.RECN === 0) R.push(M.messung(st));
    if (st.n % 40 === 0 && !schlecht) schlecht = drinnen(st);
  }
  F(schlecht === '', w + ': ' + schlecht);
  const E0 = R[0].Eges; let dE = 0, nan = false;
  for (const r of R) { dE = Math.max(dE, Math.abs(r.Eges / E0 - 1)); if (!Number.isFinite(r.T1 + r.T2 + r.Q + r.E1 + r.E2 + r.EW + r.J)) nan = true; }
  F(dE < 1e-9, w + ': E_ges nicht konstant (rel. ' + dE.toExponential(1) + ')');
  F(!nan, w + ': NaN in der Zeitreihe');
  F(rel(E0, (p.N1 * p.T1 + p.N2 * p.T2 + GEO.S * Tm) * kB * 1e21) < 1e-4, w + ': E_ges gegen SI-Rechnung');
  F(R[20].Q === 0 && R[20].phase === 0 && rel(R[20].T1, p.T1) < 1e-9, w + ': vor dem Umschalten aendert sich etwas');
  // Bilanz: Q = Abnahme von E1 = Zunahme von E2 (bis auf die kleine Wandenergie)
  const L = R[R.length - 1];
  F(Math.abs(L.Q - (R[0].E1 - L.E1 + L.E2 - R[0].E2) / 2) < 1e-6 * E0, w + ': Q passt nicht zur Energiebilanz');
  // Richtung: von heiss nach kalt, frueh und am Ende
  const vz = Math.sign(p.T1 - p.T2), at = t => R[Math.round(t / (DT * M.RECN))];
  F(vz * at(40).Q > 0 && vz * at(100).Q > vz * at(25).Q && vz * L.Q > 0, w + ': Waerme fliesst nicht von heiss nach kalt');
  F(vz * (at(120).T1 - p.T1) < 0 && vz * (at(120).T2 - p.T2) > 0, w + ': heisse Kammer kuehlt nicht ab oder kalte erwaermt sich nicht');
  // Gleichgewicht: Mittel der zweiten Haelfte bei T_m, Toleranz 3 Standardabweichungen der natuerlichen Schwankung
  const spaet = R.filter(r => r.t > 180), mw = k => spaet.reduce((s, r) => s + r[k], 0) / spaet.length;
  const N = p.N1 + p.N2, s1 = Tm * Math.sqrt(p.N2 / (p.N1 * N)), s2 = Tm * Math.sqrt(p.N1 / (p.N2 * N));
  F(Math.abs(mw('T1') - Tm) < 3 * s1 + 5, w + ': T1 im Gleichgewicht ' + mw('T1').toFixed(1) + ' statt ' + Tm.toFixed(1) + ' (+-' + (3 * s1).toFixed(0) + ')');
  F(Math.abs(mw('T2') - Tm) < 3 * s2 + 5, w + ': T2 im Gleichgewicht ' + mw('T2').toFixed(1) + ' statt ' + Tm.toFixed(1) + ' (+-' + (3 * s2).toFixed(0) + ')');
  const Qsoll = p.N1 * kB * (p.T1 - Tm) * 1e21, sQ = kB * 1e21 * Tm * Math.sqrt(p.N1 * p.N2 / N);
  F(Math.abs(mw('Q') - Qsoll) < 3 * sQ + .02 * Math.abs(Qsoll), w + ': Q im Gleichgewicht ' + mw('Q').toFixed(0) + ' statt ' + Qsoll.toFixed(0));
  // Phasen: getrennt -> Waerme fliesst -> Gleichgewicht, ohne Ruecksprung
  const ph = R.map(r => r.phase); let ord = true; for (let i = 1; i < ph.length; i++) if (ph[i] < ph[i - 1]) ord = false;
  F(ph[0] === 0 && ph.includes(1) && L.phase === 2 && ord, w + ': Phasenfolge ' + [...new Set(ph)].join(','));
  F(L.n1 === p.N1 && L.n2 === p.N2, w + ': Teilchen haben die Kammer gewechselt');
}

// ── Gleiche Temperatur, leichte und schwere Teilchen: kein Nettofluss ──
{
  const p = { N1: 200, N2: 200, T1: 400, T2: 400, art1: 'he', art2: 'ar' }, { st, R } = M.lauf(p, 3, [{ t: 5, mode: 1 }], 300);
  const spaet = R.filter(r => r.t > 60), mw = k => spaet.reduce((s, r) => s + r[k], 0) / spaet.length, sig = 400 * Math.sqrt(1 / 400);
  F(R[12].phase === 2, 'gleiche Temperatur: nicht sofort im Gleichgewicht');
  F(Math.abs(mw('T1') - 400) < 3 * sig && Math.abs(mw('T2') - 400) < 3 * sig, 'gleiche Temperatur: Mittel ' + mw('T1').toFixed(0) + ' / ' + mw('T2').toFixed(0));
  F(Math.abs(mw('Q')) < 3 * kB * 1e21 * 400 * Math.sqrt(100), 'gleiche Temperatur: Nettofluss ' + mw('Q').toFixed(0));
  const v = mw('vm1') / mw('vm2');
  F(rel(v, Math.sqrt(ARTEN.ar.m / ARTEN.he.m)) < .08, 'Tempoverhaeltnis He/Ar ' + v.toFixed(2));
  F(rel(mw('vm1'), M.tempoMittelTheorie(400, ARTEN.he.m) * 1000) < .08, 'mittleres Tempo Helium ' + mw('vm1').toFixed(0));
  F(drinnen(st) === '', 'gleiche Temperatur: ' + drinnen(st));
}

// ── Wand entfernt: Mischen, lange Laufzeit ──
{
  const p = { N1: 200, N2: 200, T1: 900, T2: 100, art1: 'he', art2: 'ar' }, { st, R } = M.lauf(p, 9, [{ t: 10, mode: 1 }, { t: 60, mode: 2 }, { t: 80, mode: 0 }], 400);
  const L = R[R.length - 1], Qfest = R[Math.round(60 / (DT * M.RECN))].Q;
  F(st.mode === 2 && L.phase === 3, 'Wand entfernt: laesst sich wieder einsetzen');
  F(L.Q === Qfest && Qfest > 0, 'Wand entfernt: Q wird weitergezaehlt');
  F(rel(L.Eges, R[0].Eges) < 1e-9, 'Wand entfernt: Energie nicht erhalten');
  F(drinnen(st) === '', 'Wand entfernt: ' + drinnen(st));
  const spaet = R.filter(r => r.t > 200), mw = k => spaet.reduce((s, r) => s + r[k], 0) / spaet.length;
  F(Math.abs(mw('n1') - 200) < 25 && spaet.some(r => r.n1 !== 200), 'Wand entfernt: Teilchen verteilen sich nicht');
  // nach dem Mischen: beide Haelften und beide Teilchenarten bei der Endtemperatur des Gases
  const Tgas = (L.E1 + L.E2) / (400 * kB * 1e21);
  F(Math.abs(mw('T1') - Tgas) < 40 && Math.abs(mw('T2') - Tgas) < 40, 'gemischt: Haelften ' + mw('T1').toFixed(0) + ' / ' + mw('T2').toFixed(0) + ' statt ' + Tgas.toFixed(0));
  F(Math.abs(mw('Ta1') - Tgas) < 40 && Math.abs(mw('Ta2') - Tgas) < 40, 'gemischt: Helium ' + mw('Ta1').toFixed(0) + ', Argon ' + mw('Ta2').toFixed(0) + ' statt ' + Tgas.toFixed(0));
  F(Math.abs(Tgas - 500) < 25, 'gemischt: Endtemperatur ' + Tgas.toFixed(0) + ' statt rund 500 K');
  F(R.every(r => [r.T1, r.T2, r.E1, r.E2, r.Q, r.J, r.vm1, r.vm2].every(Number.isFinite)), 'langer Lauf: NaN');
}

// ── Sichern und Laden: derselbe Verlauf ──
{
  const st = M.init(P0, 11); M.setzeWand(st, 1);
  for (let i = 0; i < 700; i++) M.step(st);
  const z = M.sichern(st);
  for (let i = 0; i < 900; i++) M.step(st);
  const x1 = Array.from(st.x), Q1 = st.Q, J1 = st.J, ph = st.phase;
  M.laden(st, z);
  F(st.n === 700, 'laden: Schrittzahl');
  for (let i = 0; i < 900; i++) M.step(st);
  F(x1.every((v, i) => v === st.x[i]) && st.Q === Q1 && st.J === J1 && st.phase === ph, 'nach dem Laden laeuft die Rechnung anders weiter');
}

// ── Steuerung der Seite: aufzeichnen, spulen, in der Vergangenheit umschalten ──
{
  const d = dom.window.document;
  M.vor(500); M.wandSetzen(1); M.vor(4000);
  let z = M.zustand(); const T1a = z.rec[160].T1, lang = z.rec.length;
  F(lang === 161 && z.st.mode === 1, 'Aufzeichnung: ' + lang + ' Eintraege');
  M.spule(5); z = M.zustand();
  F(z.st.n === 250 && z.st.mode === 0 && z.rec.length === lang, 'Zurueckspulen: Zustand bei 5 ps falsch');
  M.vor(4000); z = M.zustand();
  F(z.rec.length === lang && z.st.mode === 1 && rel(M.temperatur(z.st, 0), T1a) < 1e-12, 'Wiedergabe weicht von der Aufzeichnung ab');
  M.spule(20); M.wandSetzen(2); z = M.zustand();
  F(z.rec.length === 41 && z.ereignisse.length === 2 && z.st.mode === 2, 'Umschalten in der Vergangenheit schneidet die Aufzeichnung nicht ab');
  M.vor(3000); M.render();
  F(d.getElementById('phaseTitle').textContent.indexOf('Wand entfernt') === 0, 'Phasenkarte zeigt die Phase nicht');
  F(d.getElementById('wand0').disabled && d.getElementById('wand2').getAttribute('aria-pressed') === 'true', 'Wandknoepfe nach dem Entfernen');
  const text = d.getElementById('readout').textContent + d.getElementById('facts').textContent + d.getElementById('timeLabel').textContent;
  F(!/NaN|undefined|\d,\d/.test(text), 'Anzeige mit NaN, undefined oder Dezimalkomma');
  const nq = d.querySelectorAll('#questions details').length;
  F(nq >= 10 && nq <= 14, nq + ' Verstaendnisfragen statt 10 bis 14');
  F(d.querySelectorAll('#szenBtns button').length === M.SZENARIEN.length && d.querySelectorAll('#sceneChips .chip').length === 7, 'Szenario-Knoepfe oder Chips fehlen');
}

console.log('Temperaturausgleich: ' + faelle + ' Pruefungen in ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s');
if (fehler.length) {
  console.error('[FEHLER] ' + fehler.length + ' Testfaelle fehlgeschlagen:');
  fehler.slice(0, 25).forEach(f => console.error('   - ' + f));
  process.exit(1);
}
console.log('SUMME: 0 Fehler');
process.exit(0);
