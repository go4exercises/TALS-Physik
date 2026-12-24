#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Automatische Tests fuer die Simulation Wellenwanne
   (simulationen/wellenwanne.html).

   Laedt die Seite in jsdom, fuehrt das Seitenskript aus und prueft das
   Modell von aussen gegen Formeln, die hier unabhaengig gerechnet werden:
     - Kennwerte T = 1/f, lambda = c/f
     - Kreiswelle: y = A0 sqrt(r0/r) sin(2 pi (t/T - r/lambda)) hinter der
       Front, exakt null davor (r > c t); A^2 r konstant
     - c = lambda f: Nulldurchgaenge im raeumlichen Schnitt gegen c/f,
       Periode an der Sonde gegen 1/f, Stoppuhr-Zaehlung der Wellenberge
     - ebene Welle: Amplitude ohne Abnahme, Front bei |x - x0| = c t
     - zwei Quellen: Feld = Summe der Einzelfelder; Amplitude a1 + a2 bei
       Delta s = n lambda, |a1 - a2| bei (n + 1/2) lambda (gegenphasig
       vertauscht); Symmetrie; Anzahl Knotenlinien gegen gezaehlte Minima
       auf einem Kreis um die Quellen
     - Spalt (weiterfuehrend): breiter Spalt gibt die ebene Welle wieder,
       schmaler Spalt strahlt in alle Richtungen, erstes Minimum bei
       sin(alpha) = lambda/b; vor der Wand nur die einfallende Welle
     - Amplitude = groesste Auslenkung ueber eine Periode
     - kein NaN ueber ein Raster, Zahlformat mit Dezimalpunkt (fnum)
     - Richtwerte fuer c je Wassertiefe gegen die volle Beziehung
       omega^2 = (g k + sigma k^3 / rho) tanh(k h), hier unabhaengig geloest
     - Stoppuhr: auch bei zu fruehem oder zu spaetem Druecken N Perioden
     - Erreger-Kurve = Feld am Ort der Quelle; Urteil-Schwelle 0.05 lambda

   Aufruf vom Repo-Root:  node scripts/verify_sim_wellenwanne.js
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

const datei = path.join(__dirname, '..', 'simulationen', 'wellenwanne.html');
if (!fs.existsSync(datei)) {
  console.error('[FEHLER] ' + datei + ' nicht gefunden');
  process.exit(1);
}

const html = fs.readFileSync(datei, 'utf8');
const { VirtualConsole } = require('jsdom');
// eigene Konsole: jsdom kennt kein Canvas und meldet das sonst bei jedem Lauf
const dom = new JSDOM(html, { runScripts: 'outside-only', pretendToBeVisual: true, virtualConsole: new VirtualConsole() });
const skripte = [...dom.window.document.querySelectorAll('script')]
  .filter(s => !s.src && s.textContent.indexOf('function feld(') !== -1);
if (!skripte.length) {
  console.error('[FEHLER] Seitenskript mit feld() nicht gefunden');
  process.exit(1);
}
try {
  dom.window.eval(skripte[0].textContent +
    '\n;window.__ww = { kenn, quellen, feld, feldTeil, zeiger, amplitude, wege, gangunterschied, urteil,' +
    ' anzahlKnotenlinien, ankunft, zeitreihe, schnitt, huelle, zaehleBerge, stoppuhr, erreger, gangBruch, randKnoten, URT, fnum, ORT, R0, A0, AE, WB, WH, TIEFEN, SZENEN };');
} catch (e) {
  console.error('[FEHLER] Seitenskript laeuft nicht: ' + e.message);
  process.exit(1);
}
const M = dom.window.__ww;
const { ORT, R0, A0, AE, WH } = M;

const fehler = []; let faelle = 0;
const F = (ok, was) => { faelle++; if (!ok) fehler.push(was); };
const nah = (a, b, tol) => Math.abs(a - b) <= tol;
const t0 = Date.now();
const FS = [2, 2.5, 4, 5.5, 8, 10], CS = [18, 22, 25];

/* aufsteigende Nulldurchgaenge einer abgetasteten Kurve (linear interpoliert) */
function nullstellen(xs, ys) {
  const r = [];
  for (let i = 1; i < xs.length; i++) if (ys[i - 1] < 0 && ys[i] >= 0) r.push(xs[i - 1] + (xs[i] - xs[i - 1]) * (-ys[i - 1]) / (ys[i] - ys[i - 1]));
  return r;
}

F(R0 === 2 && A0 === 2 && AE === 1, 'Konstanten R0, A0, AE veraendert');
F(M.TIEFEN.map(t => t.c).join() === '18,22,25' && M.TIEFEN.map(t => t.hmm).join() === '3,5,7', 'Richtwerte fuer c veraendert');
F(M.TIEFEN.every(t => t.h === 'etwa ' + t.hmm + ' mm'), 'Tiefenangabe passt nicht zu hmm');

/* ── Richtwerte: volle Beziehung fuer Wasserwellen, unabhaengig geloest ──
   sigma = 72.74 mN/m (IAPWS R1-76(2014), 20 °C), rho = 1000 kg/m^3, g = 9.81 m/s^2 */
function cReal(f, hmm) {
  const g = 9.81, sig = 0.07274, rho = 1000, h = hmm / 1000, w = 2 * Math.PI * f;
  let lo = 1e-3, hi = 1e5;
  for (let i = 0; i < 200; i++) { const k = (lo + hi) / 2; if ((g * k + sig * k * k * k / rho) * Math.tanh(k * h) > w * w) hi = k; else lo = k; }
  return w / ((lo + hi) / 2) * 100;      // cm/s
}
F(nah(cReal(2, 3), 17.35, 0.02) && nah(cReal(10, 3), 19.96, 0.02) && nah(cReal(4, 5), 22.05, 0.02) && nah(cReal(2, 7), 25.94, 0.02) && nah(cReal(10, 7), 23.12, 0.02), 'cReal: Referenzwerte aus python3 verfehlt');
for (const T of M.TIEFEN) {
  let bis6 = 0, bis10 = 0;
  for (let f = 2; f <= 10.001; f += 0.5) { const ab = Math.abs(cReal(f, T.hmm) - T.c) / T.c; bis10 = Math.max(bis10, ab); if (f <= 6.001) bis6 = Math.max(bis6, ab); }
  F(bis6 <= 0.04, `c = ${T.c} cm/s bei ${T.hmm} mm: bis 6 Hz ${(bis6 * 100).toFixed(1)} % neben der vollen Beziehung (erlaubt 4 %)`);
  F(bis10 <= (T.hmm === 5 ? 0.01 : 0.11), `c = ${T.c} cm/s bei ${T.hmm} mm: bis 10 Hz ${(bis10 * 100).toFixed(1)} % neben der vollen Beziehung`);
}
/* Zahlen, die im Text stehen (Kennwerte, Frage 2, Quellenblock) */
F(cReal(10, 3).toFixed(0) === '20' && cReal(10, 7).toFixed(0) === '23', 'Text: 20 statt 18 und 23 statt 25 cm/s bei 10 Hz');
{ const txt = { 3: [17.4, 17.9, 18.5, 20.0], 5: [22.1, 22.0, 22.0, 22.2], 7: [25.9, 25.2, 24.4, 23.1] };
  for (const h of [3, 5, 7]) [2, 4, 6, 10].forEach((f, i) => { F(nah(cReal(f, h), txt[h][i], 0.051), `Quellenblock: ${txt[h][i]} cm/s bei ${h} mm und ${f} Hz stimmt nicht`); F(html.indexOf(txt[h][i].toFixed(1)) >= 0, `Quellenblock: ${txt[h][i]} fehlt im Text`); }); }
F([3, 5, 7].map(h => (Math.sqrt(9.81 * h / 1000) * 100).toFixed(1)).join() === '17.2,22.1,26.2', 'Quellenblock: sqrt(g h)');
F(nah(Math.sqrt(3 * 0.07274 / (1000 * 9.81)) * 100, 0.47, 0.01), 'Quellenblock: dispersionsarme Tiefe rund 0.5 cm');
F(/22\.0 bis 22\.2 cm\/s/.test(html) && /17\.4 bis 20\.0 cm\/s/.test(html) && /25\.9 bis 23\.1 cm\/s/.test(html), 'Frage 2: nachgerechnete Bereiche fehlen');
F(M.URT === 0.05, 'Urteil-Schwelle veraendert');

for (const f of FS) for (const c of CS) {
  const w = `f=${f} c=${c}`, T = 1 / f, lam = c / f;
  const K = M.kenn({ f, c });
  F(nah(K.T, T, 1e-12) && nah(K.lambda, lam, 1e-12), w + ': Kennwerte T, lambda');

  /* ── eine Quelle ── */
  const cfg = { modus: 'punkt', f, c, d: 10, gegen: false, b: 4 };
  for (const [dx, dy] of [[5, 0], [0, -7], [9, 12], [-14, 3], [20, -15]]) for (const t of [0.3, 0.77, 1.9, 3.21]) {
    const r = Math.hypot(dx, dy), y = M.feld(ORT.q.x + dx, ORT.q.y + dy, t, cfg);
    const soll = r <= c * t ? A0 * Math.sqrt(R0 / Math.max(r, R0)) * Math.sin(2 * Math.PI * (t / T - r / lam)) : 0;
    F(nah(y, soll, 1e-9), w + ` r=${r.toFixed(1)} t=${t}: Kreiswelle weicht ab`);
    if (r > c * t) F(y === 0, w + ` r=${r.toFixed(1)} t=${t}: vor der Front nicht exakt null`);
  }
  /* Front: knapp davor null, knapp dahinter nicht (ausser im Nulldurchgang) */
  const tf = 0.9, rf = c * tf;
  F(M.feld(ORT.q.x + rf + 0.01, ORT.q.y, tf, cfg) === 0, w + ': vor der Front nicht null');
  F(Math.abs(M.feld(ORT.q.x + rf - lam / 4, ORT.q.y, tf, cfg)) > 0.1, w + ': hinter der Front keine Welle');
  /* Energie: A^2 r konstant */
  const a1 = M.amplitude({ x: ORT.q.x + 6, y: ORT.q.y }, cfg), a2 = M.amplitude({ x: ORT.q.x + 24, y: ORT.q.y }, cfg);
  F(nah(a1 * a1 * 6, a2 * a2 * 24, 1e-9) && nah(a1 / a2, 2, 1e-9), w + ': Amplitude nicht proportional zu 1/sqrt(r)');
  /* raeumlicher Schnitt: Wellenlaenge aus Nulldurchgaengen = c/f */
  const S = M.schnitt({ x: ORT.q.x + 3, y: ORT.q.y }, { x: ORT.q.x + 63, y: ORT.q.y }, 7.3, cfg, 12001);
  const ns = nullstellen(Array.from(S.s), Array.from(S.y));
  F(ns.length >= 2, w + ': zu wenige Nulldurchgaenge im Schnitt');
  if (ns.length >= 2) F(nah((ns[ns.length - 1] - ns[0]) / (ns.length - 1), lam, 2e-3 * lam), w + ': Wellenlaenge im Schnitt ungleich c/f');
  /* zeitliches Bild: Periode an der Sonde = 1/f, Ankunft r/c */
  const Pt = { x: ORT.q.x + 12, y: ORT.q.y };
  const Z = M.zeitreihe(Pt, cfg, 2, 6, 8001), nt = nullstellen(Array.from(Z.t), Array.from(Z.y));
  F(nah((nt[nt.length - 1] - nt[0]) / (nt.length - 1), T, 1e-3 * T), w + ': Periode an der Sonde ungleich 1/f');
  F(nah(M.ankunft(Pt, cfg).erste, 12 / c, 1e-12), w + ': Ankunftszeit ungleich r/c');
  F(M.zeitreihe(Pt, cfg, 0, 12 / c - 1e-6, 50).y.every(v => v === 0), w + ': Sonde bewegt sich vor der Ankunft');
  /* Stoppuhr: von Berg zu Berg zehn Perioden */
  const tBerg = 12 / c + 2.25 * T;                 // ein Wellenberg bei Pt
  F(M.zaehleBerge(Pt, cfg, tBerg + 0.02 * T, tBerg + 10.02 * T) === 10, w + ': Stoppuhr zaehlt nicht 10 Berge in 10 T');
  F(M.zaehleBerge(Pt, cfg, 0, 12 / c - 0.01) === 0, w + ': Berge vor der Ankunft gezaehlt');
  /* Stoppuhr der Seite: zu frueh oder zu spaet gedrueckt (bis 0.2 T) gibt trotzdem 10 Perioden, T auf 4 % */
  for (const a of [-0.2, -0.05, 0, 0.05, 0.2]) for (const b of [-0.2, -0.05, 0, 0.05, 0.2]) {
    const ta = tBerg + a * T, tb = tBerg + 10 * T + b * T, N = M.stoppuhr(Pt, cfg, ta, tb, false);
    F(N === 10, w + ` Stoppuhr a=${a} b=${b}: N = ${N} statt 10`);
    F(Math.abs((tb - ta) / N - T) <= 0.04 * T + 1e-12, w + ` Stoppuhr a=${a} b=${b}: Periode mehr als 4 % daneben`);
  }
  F(M.stoppuhr(Pt, cfg, tBerg - 0.05 * T, tBerg + 0.5 * T, true) === 0 && M.stoppuhr(Pt, cfg, tBerg - 0.05 * T, tBerg + 1.01 * T, true) === 1, w + ': laufende Stoppuhr zaehlt den Start-Berg mit oder den naechsten nicht');
  /* Erreger-Kurve = Feld am Ort der Quelle; die Sonde macht dasselbe spaeter und schwaecher */
  for (const t of [0, 0.13, 0.9, 2.31]) {
    F(nah(M.erreger(t, cfg), M.feld(ORT.q.x, ORT.q.y, t, cfg), 1e-12), w + ': Erreger ungleich Feld an der Quelle');
    F(nah(M.feld(Pt.x, Pt.y, t + 12 / c, cfg), Math.sqrt(R0 / 12) * M.erreger(t, cfg), 1e-9), w + ': Sonde ungleich verzoegertem Erreger');
    F(nah(M.erreger(t, { ...cfg, modus: 'gerade' }), M.feld(ORT.lineal, 7, t, { ...cfg, modus: 'gerade' }), 1e-12), w + ': Erreger (Lineal) ungleich Feld am Lineal');
  }
  F(M.erreger(1, { ...cfg, modus: 'zwei' }) === 0, w + ': Erreger-Kurve ausserhalb der Schritte 1 und 2');
  /* Amplitude = groesster Ausschlag ueber eine Periode */
  let mx = 0; for (let i = 0; i < 400; i++) mx = Math.max(mx, Math.abs(M.feld(Pt.x, Pt.y, 6 + T * i / 400, cfg)));
  F(nah(mx, M.amplitude(Pt, cfg), 1e-3), w + ': amplitude() ungleich groesster Auslenkung');
  /* Drehsymmetrie */
  const yr = M.feld(ORT.q.x + 10, ORT.q.y, 2.2, cfg);
  for (const a of [0.7, 2.1, 4]) F(nah(M.feld(ORT.q.x + 10 * Math.cos(a), ORT.q.y + 10 * Math.sin(a), 2.2, cfg), yr, 1e-9), w + ': Kreiswelle nicht drehsymmetrisch');

  /* ── gerade Wellenfront ── */
  const cg = { ...cfg, modus: 'gerade' };
  for (const x of [5, 17.3, 41, 58]) for (const yy of [3, 20, 36]) for (const t of [0.4, 1.3, 3.9]) {
    const s = Math.abs(x - ORT.lineal), soll = s <= c * t ? AE * Math.sin(2 * Math.PI * (t / T - s / lam)) : 0;
    F(nah(M.feld(x, yy, t, cg), soll, 1e-9), w + ` x=${x} t=${t}: ebene Welle weicht ab`);
  }
  F(nah(M.amplitude({ x: 8, y: 5 }, cg), AE, 1e-12) && nah(M.amplitude({ x: 55, y: 31 }, cg), AE, 1e-12), w + ': ebene Welle verliert Amplitude');

  /* ── zwei Quellen ── */
  for (const d of [4, 7.5, 10, 13, 20]) for (const gegen of [false, true]) {
    const cz = { ...cfg, modus: 'zwei', d, gegen }, wz = w + ` d=${d}${gegen ? ' gegen' : ''}`;
    const Q1 = { x: ORT.zwei.x, y: ORT.zwei.y - d / 2 }, Q2 = { x: ORT.zwei.x, y: ORT.zwei.y + d / 2 };
    const einzel = (Q, x, y, t, phi) => { const r = Math.hypot(x - Q.x, y - Q.y); return r <= c * t ? A0 * Math.sqrt(R0 / Math.max(r, R0)) * Math.sin(2 * Math.PI * (t / T - r / lam) + phi) : 0; };
    for (const [x, y] of [[30, 8], [44, 20], [50, 33], [9, 12], [22, 27.5]]) for (const t of [0.5, 1.1, 2.6, 5]) {
      const soll = einzel(Q1, x, y, t, 0) + einzel(Q2, x, y, t, gegen ? Math.PI : 0);
      F(nah(M.feld(x, y, t, cz), soll, 1e-9), wz + ` (${x};${y}) t=${t}: Summe der Einzelfelder`);
      F(nah(M.feldTeil(x, y, t, cz, 1) + M.feldTeil(x, y, t, cz, 2), M.feld(x, y, t, cz), 1e-12), wz + ': feldTeil-Summe');
      /* Spiegelung an der Mittellinie */
      const sp = M.feld(x, 2 * ORT.zwei.y - y, t, cz);
      F(nah(sp, gegen ? -M.feld(x, y, t, cz) : M.feld(x, y, t, cz), 1e-9), wz + ': Spiegelsymmetrie');
    }
    const W = M.wege({ x: 40, y: 9 }, cz);
    F(nah(W.s1, Math.hypot(40 - Q1.x, 9 - Q1.y), 1e-12) && nah(W.s2, Math.hypot(40 - Q2.x, 9 - Q2.y), 1e-12), wz + ': Wege s1, s2');
    F(nah(M.gangunterschied({ x: 40, y: 9 }, cz), W.s2 - W.s1, 1e-12), wz + ': Gangunterschied');
    /* Punkte mit vorgegebenem Gangunterschied D = s2 - s1 auf der Hyperbel */
    const punkt = (D, u) => { const e = d / 2, a = Math.abs(D) / 2, bb = Math.sqrt(e * e - a * a); return { x: ORT.zwei.x + bb * Math.sinh(u), y: ORT.zwei.y - Math.sign(D) * a * Math.cosh(u) }; };
    for (let n = 0; n <= 12; n++) for (const [D, art] of [[n * lam, 'ganz'], [(n + 0.5) * lam, 'halb']]) {
      if (D >= d - 1e-6) continue;
      for (const u of [0.4, 1.1, 1.7]) {
        const Pp = D === 0 ? { x: ORT.zwei.x + 8 * u + 6, y: ORT.zwei.y } : punkt(D, u);
        const Zg = M.zeiger(Pp, cz), amp = M.amplitude(Pp, cz);
        F(nah(M.gangunterschied(Pp, cz), D, 1e-9), wz + ` D=${D.toFixed(2)}: Hyperbelpunkt`);
        const verst = (art === 'ganz') !== gegen;
        F(nah(amp, verst ? Zg[0].a + Zg[1].a : Math.abs(Zg[0].a - Zg[1].a), 1e-9), wz + ` D=${D.toFixed(2)}: ${verst ? 'Maximum' : 'Minimum'} verfehlt`);
        F(M.urteil(D, lam, gegen) === (verst ? 'verst' : 'ausl'), wz + ` D=${D.toFixed(2)}: Urteil`);
        /* gegen die Zeit geprueft: groesster Ausschlag */
        if (u === 1.1) { let m2 = 0; for (let i = 0; i < 200; i++) m2 = Math.max(m2, Math.abs(M.feld(Pp.x, Pp.y, 9 + T * i / 200, cz))); F(nah(m2, amp, 2e-3), wz + ` D=${D.toFixed(2)}: Ausschlag ueber eine Periode`); }
      }
    }
    F(M.urteil(0.25 * lam, lam, gegen) === 'zw', wz + ': Urteil dazwischen');
    /* Schwelle: 0.57 lambda ist keine Ausloeschung mehr, 0.04 lambda daneben schon */
    F(M.urteil(0.57 * lam, lam, false) === 'zw' && M.urteil(0.54 * lam, lam, false) === 'ausl' && M.urteil(1.04 * lam, lam, false) === 'verst' && M.urteil(1.07 * lam, lam, false) === 'zw', wz + ': Urteil-Schwelle');
    F(nah(M.gangBruch(1.2 * lam, lam, false), 0.2, 1e-9) && nah(M.gangBruch(1.2 * lam, lam, true), 0.3, 1e-9), wz + ': gangBruch');
    { const q = d / lam, x = gegen ? q : q - 0.5, soll = x > (gegen ? 0.5 : -0.5) && Math.abs(x - Math.round(x)) < 1e-9; F(M.randKnoten(cz) === soll, wz + ': randKnoten'); }
    /* Knotenlinien: unabhaengig gezaehlt und als Minima auf einem grossen Kreis */
    let soll = 0;
    if (!gegen) { for (let n = 0; (n + 0.5) * lam < d - 1e-9; n++) soll += 2; } else { soll = 1; for (let n = 1; n * lam < d - 1e-9; n++) soll += 2; }
    F(M.anzahlKnotenlinien(cz) === soll, wz + ': Anzahl Knotenlinien');
    const q = d / lam, rand = gegen ? Math.abs(q - Math.round(q)) : Math.abs(q - 0.5 - Math.round(q - 0.5));
    if (rand > 0.05) {
      const R = 4000, NN = 40000, am = []; let minima = 0;
      for (let i = 0; i < NN; i++) { const a = 2 * Math.PI * (i + 0.37) / NN;
        am.push(M.amplitude({ x: ORT.zwei.x + R * Math.cos(a), y: ORT.zwei.y - R * Math.sin(a) }, cz)); }
      for (let i = 0; i < NN; i++) { const p = am[(i + NN - 1) % NN], n = am[(i + 1) % NN]; if (am[i] < p && am[i] <= n && am[i] < 0.2 * A0 * Math.sqrt(R0 / R)) minima++; }
      F(minima === 2 * soll, wz + `: ${minima} Minima auf dem Kreis statt ${2 * soll}`);
    }
  }

  /* ── Spalt (weiterfuehrend) ── */
  const D = ORT.wand - ORT.lineal;
  for (const b of [1, 3, 6.5, 12, 16]) {
    const cs = { ...cfg, modus: 'spalt', b }, wb = w + ` b=${b}`;
    const Q = M.quellen(cs), N = Q.length - 1;
    F(N >= 1 && b / N <= lam / 3 + 1e-9, wb + ': Elementarquellen zu weit auseinander');
    F(Q.slice(1).every(q => q.y > WH / 2 - b / 2 && q.y < WH / 2 + b / 2 && q.x === ORT.wand), wb + ': Elementarquelle ausserhalb des Spalts');
    /* vor der Wand: nur die einfallende ebene Welle */
    for (const x of [6, 15, 21]) F(nah(M.feld(x, 11, 2.7, cs), x - ORT.lineal <= c * 2.7 ? AE * Math.sin(2 * Math.PI * (2.7 / T - (x - ORT.lineal) / lam)) : 0, 1e-9), wb + ': Welle vor der Wand');
    /* hinter der Wand nichts, bevor die Front den Spalt erreicht und weiterlaeuft */
    F(M.feld(40, 20, D / c + (40 - ORT.wand) / c - 0.01, cs) === 0, wb + ': Welle hinter der Wand zu frueh');
    F(nah(M.ankunft({ x: 40, y: 20 }, cs).erste, D / c + Math.hypot(18, Math.min(...Q.slice(1).map(q => Math.abs(q.y - 20)))) / c, 1e-9), wb + ': Ankunft hinter dem Spalt');
    F(nah(M.feld(40, 9, 6.1, cs), M.feld(40, 31, 6.1, cs), 1e-9), wb + ': Spalt nicht symmetrisch');
    if (b <= lam / 3) {     // eine Elementarquelle: gleiche Amplitude in alle Richtungen
      const a0 = M.amplitude({ x: ORT.wand + 15, y: 20 }, cs), a60 = M.amplitude({ x: ORT.wand + 7.5, y: 20 + 15 * Math.sin(Math.PI / 3) }, cs);
      F(nah(a0, a60, 1e-9), wb + ': schmaler Spalt strahlt nicht gleichmaessig');
    }
    if (b >= 4 * lam) {     // breiter Spalt: ebene Welle kommt durch (Fresnel-Welligkeit erlaubt)
      for (const x of [ORT.wand + 2 * lam, ORT.wand + 4 * lam]) { const a = M.amplitude({ x, y: 20 }, cs); F(a > 0.6 * AE && a < 1.45 * AE, wb + ` x=${x}: breiter Spalt gibt die ebene Welle nicht wieder (${a.toFixed(2)})`); }
      const R = 400 * b * b / lam, sa = lam / b, aAchse = M.amplitude({ x: ORT.wand + R, y: 20 }, cs), aMin = M.amplitude({ x: ORT.wand + R * Math.sqrt(1 - sa * sa), y: 20 + R * sa }, cs);
      F(aMin < 0.05 * aAchse, wb + ': erstes Minimum nicht bei sin(alpha) = lambda/b');
      F(nah(aAchse, AE * b / Math.sqrt(lam * R), 0.02 * aAchse), wb + ': Fernfeld auf der Achse');
    }
  }

  /* kein NaN ueber ein Raster, alle Schritte */
  for (const modus of ['punkt', 'gerade', 'zwei', 'spalt']) for (const t of [0, 0.01, 1, 8]) {
    const cm = { ...cfg, modus }; let ok = true;
    for (let x = 0; x <= 60; x += 4) for (let y = 0; y <= 40; y += 4) { const v = M.feld(x, y, t, cm), a = M.amplitude({ x, y }, cm); if (!Number.isFinite(v) || !Number.isFinite(a)) ok = false; if (t === 0 && v !== 0) ok = false; }
    F(ok, w + ` ${modus} t=${t}: NaN oder Auslenkung bei t = 0`);
  }
}
/* Voreinstellungen: Werte im Reglerbereich, Titel stimmen mit den Zahlen */
for (const s of M.SZENEN) {
  const p = { d: 10, b: 4, ...s.set }, lam = p.c / p.f;
  F(p.f >= 2 && p.f <= 10 && [18, 22, 25].includes(p.c) && p.d >= 2 && p.d <= 20 && p.b >= 1 && p.b <= 16, s.name + ': Wert ausserhalb der Regler');
  if (p.modus === 'zwei') { const q = p.d / lam, x = q - 0.5; F(Math.abs(x - Math.round(x)) > 0.1, s.name + ': Abstand ist ein Grenzfall der Knotenlinienzahl'); F(s.titel.indexOf(p.f.toFixed(1) + ' Hz') >= 0 && s.titel.indexOf(p.d.toFixed(1) + ' cm') >= 0, s.name + ': Titel passt nicht zu den Werten'); }
  if (p.modus === 'spalt') F(s.titel.indexOf(lam.toFixed(2) + ' cm') >= 0 && s.titel.indexOf(p.b.toFixed(1) + ' cm') >= 0, s.name + ': Titel passt nicht zu den Werten');
}
F(M.fnum(1.25, 2) === '1.25' && M.fnum(-12.5, 1).indexOf(',') < 0 && M.fnum(5, 2) === '5.00', 'fnum: Zahlformat');
/* Seite im Startzustand: keine NaN, kein Dezimalkomma in den Anzeigen */
const sicht = dom.window.document.querySelector('.wrap').textContent;
F(!/NaN|undefined|Infinity/.test(sicht), 'Seitentext enthaelt NaN/undefined/Infinity');
F(!/\d,\d/.test(dom.window.document.getElementById('readout').textContent + dom.window.document.getElementById('facts').textContent), 'Dezimalkomma in den Anzeigen');

console.log('Wellenwanne: ' + faelle + ' Pruefungen in ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s');
if (fehler.length) {
  console.error('[FEHLER] ' + fehler.length + ' Testfaelle fehlgeschlagen:');
  fehler.slice(0, 25).forEach(f => console.error('   - ' + f));
  process.exit(1);
}
console.log('SUMME: 0 Fehler');
process.exit(0);
