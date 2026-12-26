/* Fachpruefungen zu verify_trainer.js: rechnen jede Aufgabe unabhaengig vom Seitenskript nach.
   Je Seite eine Funktion (Aufgabe, Art, Stufe) => Liste der Fehler. */
module.exports = ({ nahe, soll }) => {
  const sammle = () => { const l = []; return { l, p: (ok, t) => { if (!ok) l.push(t); } }; };
  const F = {};

  F['temperaturverlaeufe'] = (A, art) => {
    const { l, p } = sammle(), d = A.daten, cE = 2100, cW = 4182, Lf = 334000, Lv = 2256000;
    if (art === 'zuordnen' && d.p && d.fall !== 'leistung' && d.fall !== 'masse') {
      const q = d.fall === 'ab' ? d.p.map(x => [9 - x[0], x[1]]).reverse() : d.p;
      p(nahe((q[2][0] - q[1][0]) / (q[1][0] - q[0][0]), Lf / (cE * -d.T0), 1e-6), 'Schmelzplateau im falschen Verhaeltnis');
      if (d.fall === 'dampf') p(nahe((q[4][0] - q[3][0]) / (q[2][0] - q[1][0]), Lv / Lf, 1e-6), 'Verhaeltnis der Plateaus');
    }
    if (d.fall === 'leistung' || d.fall === 'masse') d.p.forEach((x, i) => p(nahe(d.q[i][0], x[0] * d.d) && x[1] === d.q[i][1], 'Skalierung'));
    if (art === 'zeichnen') {
      let Q = d.kg * cE * -d.T0; p(nahe(d.t[0], Q / d.P), 't1'); Q += d.kg * Lf; p(nahe(d.t[1], Q / d.P), 't2'); Q += d.kg * cW * d.T1; p(nahe(d.t[2], Q / d.P), 't3');
      if (d.siede) { Q += d.kg * d.siede * Lv; p(nahe(d.t[3], Q / d.P), 't4'); } p(d.t[d.t.length - 1] <= 300 && d.t[d.t.length - 1] > 120, 'Verlauf fuellt das Diagramm schlecht: ' + d.t);
    }
    if (art === 'ablesen') { const k = d.kg; p(nahe(k * Lf, d.P * d.dt), 'Schmelzbilanz'); p(nahe(k * cE * 32 / d.P, d.e, 0.01), 'Eis auf Gitter'); p(nahe(k * cW * 16 * d.n / d.P, d.n * d.e, 0.01), 'Wasser auf Gitter'); if (d.art === 'c') p(nahe(soll(A, 2), cW, 0.01), 'c_W'); if (d.art === 'cE') p(nahe(soll(A, 2), cE, 0.012), 'c_Eis'); if (d.art === 'P') p(nahe(soll(A, 2), d.P, 0.01), 'P'); }
    if (art === 'mischen') {
      if (d.eis) { const Qw = d.kw * cW * (d.Tw - d.TM), Qe = d.alles ? d.ke * Lf + d.ke * cW * d.TM : (d.ke - d.rest) * Lf; p(nahe(Qw, Qe, 1e-6), 'Waermebilanz Eis'); p(d.TM >= 0 && d.rest >= 0, 'unmoeglicher Endzustand'); }
      else p(nahe(d.m1 * d.c1 * (d.T1 - d.TM), d.m2 * d.c2 * (d.TM - d.T2), 1e-6) && nahe(soll(A, 1), d.TM), 'Waermebilanz');
    }
    return l;
  };

  F['druck-und-auftrieb'] = (A, art) => {
    const { l, p } = sammle(), d = A.daten, g = 9.81;
    if (art === 'vergleichen') {
      if (d.fall === 'gesamt') { p(nahe(soll(A, 0), 1000 * g * d.tief / 1e5), 'p_S'); p(nahe(soll(A, 1), (101300 + 1000 * g * d.tief) / 1e5), 'p'); return l; }
      const a = d.hA * d.rA, b = d.hB * d.rB; p(d.richtig === (nahe(a, b) ? 'An beiden Stellen gleich gross' : a > b ? 'Bei A' : 'Bei B'), 'Vergleich'); p(nahe(soll(A, 1), g * Math.max(a, b)), 'p_S');
    }
    if (art === 'schwimmen') { p(d.lage === (d.rk < d.rf ? 'schwimmt' : d.rk > d.rf ? 'sinkt' : 'schwebt'), 'Lage'); p(nahe(d.FA, d.rf * d.Ve * g), 'Archimedes'); p(d.lage === 'sinkt' ? d.FA < d.FG : nahe(d.FA, d.rk * d.V * g), 'Kraeftegleichgewicht'); if (d.lage === 'schwimmt') p(Math.abs(d.eR - d.rk / d.rf) <= 0.026, 'Raster'); }
    if (d.presse) { p(nahe(d.F1 / d.A1, d.F2 / d.A2), 'Pascal'); p(nahe(d.F1 * d.s1, d.F2 * d.s2), 'Energie'); p(nahe(soll(A, 1), d.F2) && nahe(soll(A, 3), d.s2), 'Soll'); }
    if (d.urohr) { p(nahe(d.r1 * d.h1, d.r2 * d.h2) && d.h2 < d.h1, 'U-Rohr'); }
    return l;
  };

  F['energiebilanzen'] = (A, art) => {
    const { l, p } = sammle(), d = A.daten, g = 9.81, S = a => a.reduce((x, y) => x + y, 0);
    if (d.v && d.n) { p(S(d.v) + d.w === S(d.n), 'Bilanz ' + JSON.stringify(d)); p(d.n.concat(d.v).every(x => Number.isInteger(x) && x >= 0 && x <= 12), 'Balkenwerte'); return l; }
    const E = { hinunter: () => nahe(g * d.h, d.v ** 2 / 2), hinauf: () => nahe(g * d.h, d.v ** 2 / 2), anlauf: () => nahe(g * d.h + d.v1 ** 2 / 2, d.v ** 2 / 2), feder: () => nahe(0.5 * d.Dk * (d.s / 100) ** 2, 0.5 * d.mk * d.v ** 2),
      reibung: () => nahe(d.mk * g * d.h, 0.5 * d.mk * d.v ** 2 + d.Fr * d.s) && d.Fr > 0, bremsweg: () => nahe(0.5 * d.mk * d.v ** 2, d.Fr * d.s), motor: () => nahe(d.eta * d.Pz * d.t, d.mk * g * d.h) };
    p(E[d.fall](), 'Energiesatz ' + d.fall); p([d.v, d.h, d.s, d.Fr, d.Pz / 1000].some(x => nahe(soll(A, 1), x)), 'Soll');
    return l;
  };

  F['drehmoment-und-gleichgewicht'] = (A, art) => {
    const { l, p } = sammle(), d = A.daten;
    if (art === 'hebelarm') { p(nahe(d.M, d.kr * d.l * Math.sin(d.al * Math.PI / 180)), 'M'); const r = Math.hypot(d.fx - d.px, d.fy - d.py), L = d.ax - d.px; p(nahe(r / L, d.r / d.l, 1e-6), 'gezeichneter Hebelarm'); p(Math.abs((d.fx - d.px) * d.ex + (d.fy - d.py) * d.ey) < 1e-6, 'Lot nicht senkrecht'); }
    if (art === 'wippe') { p(nahe(d.last.reduce((s, q) => s + q[0] * q[1], 0), d.f2 * d.x2), 'Momente'); p(d.x2 >= 0.5 && d.x2 <= 2.75, 'Ort'); }
    if (art === 'ansetzen') { p(nahe(d.fa + d.fb, d.wG + d.wL), 'Kraefte'); p(nahe(d.fb * (d.b2 - d.b1), d.wG * (d.mitte - d.b1) + d.wL * (d.lx - d.b1)), 'Momente'); p(d.fa >= 0 && d.fb >= 0, 'Auflager muesste ziehen: ' + d.fa + ' ' + d.fb); }
    if (art === 'auflager') { p(nahe(d.FA + d.FB, d.FL + d.FG), 'Kraefte'); p(nahe(d.FA * d.L, d.FL * (d.L - d.x) + d.FG * d.L / 2), 'Momente um B'); p(nahe(soll(A, 1), d.FB) && nahe(soll(A, 2), d.FA), 'Soll'); }
    return l;
  };

  F['ausdehnung-und-gase'] = (A, art) => {
    const { l, p } = sammle(), d = A.daten;
    if (d.a) { const g = { p: s => s.p, V: s => s.V, T: s => s.p * s.V }; p(nahe(g[d.art](d.a), g[d.art](d.b)), 'festgehaltene Groesse aendert sich'); ['p', 'V', 'T'].filter(k => k !== d.art).forEach(k => p(!nahe(g[k](d.a), g[k](d.b), 0.05), k + ' aendert sich nicht')); [d.a, d.b].forEach(s => p(s.p <= 4.4 && s.V <= 4.4 && s.p * s.V <= 8.8, 'ausserhalb des Diagramms')); }
    if (art === 'rechnen') { p(nahe(d.p1 * d.V1 / d.T1, d.p2 * d.V2 / d.T2), 'Gasgleichung'); p([d.p2, d.V2, d.p2 - 1].some(x => nahe(A.schritte[A.schritte.length - 1].soll, x)), 'Soll'); }
    if (d.dl) p(nahe(d.dl, d.k * d.al * 1e-6 * d.l0 * d.dT) && nahe(A.schritte[A.schritte.length - 1].soll, d.dl), 'Ausdehnung');
    return l;
  };

  F['teilchenbilder'] = (A, art) => {
    const { l, p } = sammle(), d = A.daten;
    if (art === 'bilder') {
      const zaehl = h => ({ n: (h.match(/<circle/g) || []).length, r: (h.match(/<circle[^>]* r="([\d.]+)"/) || [])[1] });
      const v = zaehl(A.bild), g = zaehl(A.schritte[0].optionen.find(o => o.ok).h);
      p(v.n === g.n && g.n === d.n2, 'Teilchenzahl aendert sich: ' + v.n + ' ' + g.n); p(v.r === g.r, 'Teilchengroesse aendert sich');
      A.schritte[0].optionen.forEach(o => { const q = zaehl(o.h); if (o.d === 'anzahl') p(q.n !== v.n, 'anzahl gleich'); if (o.d === 'groesser') p(q.r !== v.r, 'Groesse gleich'); if (!['anzahl', 'groesser'].includes(o.d)) p(q.n === v.n && q.r === v.r, 'Fehlerbild ' + o.d + ' aendert auch Zahl oder Groesse'); });
    }
    if (art === 'skalen') {
      if (d.k) { p(nahe(d.T2 / d.T1, d.k) && nahe(d.c2 + 273.15, d.T2), 'Verhaeltnis'); p(d.T2 > 0, 'unter 0 K'); }
      else { p(nahe(d.c + 273.15, d.T1), 'Umrechnung'); p(nahe(d.dT, Math.abs(d.c - d.cB)), 'Differenz'); p(d.T1 >= 0 && d.T1 <= 400, 'ausserhalb der Skala'); }
    }
    return l;
  };

  F['wellenbilder'] = (A, art) => {
    const { l, p } = sammle(), d = A.daten;
    if (art === 'ablesen') p(nahe(d.c, d.lam / d.T), 'c');
    if (art === 'bewegung') {
      const y = (x, t) => d.amp * Math.sin(2 * Math.PI * x + d.ph - d.s * 2 * Math.PI * t), h = 1e-4;
      p(nahe(y(d.xp, 0), d.amp * Math.sin(d.phP), 1e-6) || Math.abs(y(d.xp, 0)) < 1e-6, 'Auslenkung P'); p(Math.abs(y(d.xp + d.s * 0.1, 0.1) - y(d.xp, 0)) < 1e-9, 'Laufrichtung');
      const v = (y(d.xp, h) - y(d.xp, -h)) / (2 * h); p(d.wohin === (Math.abs(v) < 1e-3 ? 'ruht' : v > 0 ? 'auf' : 'ab'), 'Bewegungsrichtung');
      for (let t = 0; t <= 2; t += 0.13) p(Math.abs(y(d.xp, t) - d.amp * Math.sin(2 * Math.PI * t + d.gut)) < 1e-9, 'Zeitdiagramm');
    }
    if (d.f) p(nahe(d.lam * d.f, d.c), 'Funk'); if (d.l2) p(nahe(d.l2 / d.l1, d.k), 'Medium');
    return l;
  };

  F['geschwindigkeitsvektoren'] = (A, art) => {
    const { l, p } = sammle(), d = A.daten, b = Math.hypot;
    if (art === 'addieren') { p(d.s[0] === d.a[0] + d.b[0] && d.s[1] === d.a[1] + d.b[1], 'Summe'); p(nahe(soll(A, 1), b(d.s[0], d.s[1])), 'Betrag'); }
    if (d.d) p(d.d[0] + d.b[0] === d.a[0] && d.d[1] + d.b[1] === d.a[1], 'Relativgeschwindigkeit');
    if (d.vb) p(nahe(d.v * d.v + d.vs * d.vs, d.vb * d.vb) && nahe(soll(A, 1), d.v), 'Vorhalten');
    if (art === 'kreis') { const s = d.soll, r = d.P[0] * s[0] + d.P[1] * s[1], q = d.P[0] * s[1] - d.P[1] * s[0]; p(nahe(b(s[0], s[1]), d.L), 'Laenge'); if (d.kreis === 'v') p(r === 0 && Math.sign(q) === d.ccw, 'v nicht tangential im Drehsinn'); else p(q === 0 && r < 0, 'a nicht zum Mittelpunkt'); }
    return l;
  };

  F['was-passiert-wenn'] = A => {
    const { l, p } = sammle(), d = A.daten;
    if (d.k) p(nahe(d.p.reduce((s, q, i) => s * d.k[i] ** q, 1), d.y), 'Faktor');
    const h = A.schritte[0].optionen.map(o => o.h); p(new Set(h).size === h.length, 'doppelte Option'); p(h.length >= 3, 'zu wenige Optionen');
    return l;
  };

  return F;
};
