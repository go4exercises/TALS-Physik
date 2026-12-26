'use strict';
/* Selbsttest der elf 3D-Simulationen (simulationen/*-3d.html, extern gebaut, Quelle minifiziert).
   Aufruf: node scripts/verify_sim_3d.js            alle Seiten, je Seite ein eigener Prozess
           node scripts/verify_sim_3d.js mechanik-3d  nur eine Seite
   Geprüft wird je Seite in jsdom mit Attrappen für WebGL und Canvas:
   1. jedes Modell, jeder Schritt, jeder Regler an beiden Enden und in der Mitte: kein Abbruch, kein NaN,
      kein Dezimalkomma, kein Eszett in Texten, Werten, Schildern und Diagrammen;
   2. die angezeigten Werte gegen eine eigene Rechnung hier im Test (Formeln der Themenseiten). */
const fs = require('fs'), path = require('path');
const { JSDOM, VirtualConsole } = require('jsdom');
const ORDNER = path.join(__dirname, '..', 'simulationen');
const { spawn } = require('child_process');
const [,, NAME] = process.argv;

/* WebGL gibt es in jsdom nicht. Ein Stellvertreter, der jeden Aufruf annimmt, genügt:
   Geprüft wird die Rechnung hinter dem Bild, nicht das Bild. */
const GL = { VERSION: 7938, SHADING_LANGUAGE_VERSION: 35724, SCISSOR_BOX: 3088, VIEWPORT: 2978, ACTIVE_UNIFORMS: 35718, ACTIVE_ATTRIBUTES: 35721, FRAMEBUFFER_COMPLETE: 36053 };
function glAttrappe(canvas) {
  const fest = {
    canvas, drawingBufferWidth: 300, drawingBufferHeight: 150,
    getContextAttributes: () => ({ alpha: true, antialias: true }),
    getExtension: () => null, getSupportedExtensions: () => [],
    getShaderPrecisionFormat: () => ({ rangeMin: 127, rangeMax: 127, precision: 23 }),
    getShaderInfoLog: () => '', getProgramInfoLog: () => '',
    getShaderParameter: () => true, checkFramebufferStatus: () => 36053, isContextLost: () => false, getError: () => 0,
    getProgramParameter: (p, w) => (w === 35718 || w === 35721 ? 0 : true),
    getParameter: w => (w === 7938 ? 'WebGL 2.0' : w === 35724 ? 'WebGL GLSL ES 3.00' : w === 3088 || w === 2978 ? new Int32Array([0, 0, 300, 150]) : 16),
  };
  return new Proxy(fest, { get: (z, k) => (k in z ? z[k] : typeof k === 'string' && /^[A-Z0-9_]+$/.test(k) ? (GL[k] ?? 1) : () => ({})) });
}
const ctx2d = c => new Proxy({ canvas: c }, { get: (z, k) => (k in z ? z[k] : k === 'measureText' ? s => ({ width: 8 * String(s).length }) : k === 'getImageData' || k === 'createImageData' ? (a, b, w, h) => ({ data: new Uint8ClampedArray(4 * (w || a) * (h || b)) }) : /^create/.test(String(k)) ? () => ({ addColorStop() {} }) : () => {}), set: (z, k, v) => { z[k] = v; return true; } });

function lade(datei) {
  const fehler = [];
  const vc = new VirtualConsole(); vc.on('jsdomError', e => fehler.push(e.detail?.stack || e.message)); vc.on('error', (...a) => /hardware does not support extension/.test(a.join(' ')) || fehler.push(a.join(' ')));
  const dom = new JSDOM(fs.readFileSync(path.join(ORDNER, datei), 'utf8'), { url: `https://test.local/simulationen/${datei}?t`, runScripts: 'dangerously', pretendToBeVisual: false, virtualConsole: vc,
    beforeParse(w) {
      w.HTMLCanvasElement.prototype.getContext = function (art) { return art === '2d' ? (this._2d ||= ctx2d(this)) : (this._gl ||= glAttrappe(this)); };
      w.HTMLCanvasElement.prototype.toDataURL = () => 'data:,';
      w.Path2D = class { constructor() { return new Proxy(this, { get: () => () => {} }); } };
      w.HTMLDialogElement && (w.HTMLDialogElement.prototype.showModal = function () { this.open = true; });
      w.ResizeObserver = class { observe() {} disconnect() {} };
      w.matchMedia = () => ({ matches: false, addEventListener() {}, addListener() {} });
      w.requestAnimationFrame = f => { w.__raf = f; return 1; };
      Object.defineProperty(w.HTMLElement.prototype, 'clientWidth', { get: () => 800 });
      w.HTMLElement.prototype.scrollIntoView = () => {};
      Object.defineProperty(w.HTMLElement.prototype, 'clientHeight', { get: () => 500 });
    } });
  return { w: dom.window, fehler };
}

const klar = s => String(s).replace(/<svg[^>]*?aria-label="([^"]*)".*?<\/svg>/gs, '[$1]').replace(/<[^>]*>/g, '').replace(/&nbsp;/g, ' ').replace(/[\u00a0\u202f\u2009]/g, ' ').replace(/\s+/g, ' ').trim();
const HOCH = '⁰¹²³⁴⁵⁶⁷⁸⁹';
/** «4.61·10¹⁴ Hz» → 4.61e14, «18.8 mA» → 0.0188, «3 000 U/min» → 3000; Vorsätze nur vor bekannten Einheiten. */
function zahl(s) {
  s = klar(s).replace('−', '-');
  const m = /^[+]?(-?\d[\d ]*(?:\.\d+)?)(?:·10(⁻?)([⁰¹²³⁴⁵⁶⁷⁸⁹]+))?\s*(.*)$/.exec(s);
  if (!m) return NaN;
  let x = parseFloat(m[1].replace(/ /g, ''));
  if (m[3]) x *= 10 ** ((m[2] ? -1 : 1) * [...m[3]].reduce((a, c) => 10 * a + HOCH.indexOf(c), 0));
  const v = /^([kMGTmµn])(V|A|W|J|N|C|Ω|Wh|N·m|m\/s|m)$/.exec(m[4]);
  if (v) x *= { k: 1e3, M: 1e6, G: 1e9, T: 1e12, m: 1e-3, 'µ': 1e-6, n: 1e-9 }[v[1]];
  return x;
}
/** Halbe letzte angezeigte Stelle, relativ zum Wert: «0.09 %» → 0.056. */
function rundung(s) {
  const m = /-?\d[\d ]*(?:\.(\d+))?/.exec(klar(s).replace('−', '-')); if (!m) return 0;
  const x = Math.abs(parseFloat(m[0].replace(/ /g, ''))); return x ? 0.5 * 10 ** -(m[1] || '').length / x : 0;
}
const g = 9.81, rad = a => a * Math.PI / 180;
const KREIS = d => Math.PI * d * d / 4;

/* Sollwerte: je Modell Fälle { setze, tu (Knopf), lauf (Sekunden), soll: r → { Beginn der Zeile: Wert } } */
const reihe = (id, l, soll, rest = {}) => l.map(v => ({ setze: { [id]: v }, soll, ...rest }));
const SOLL = {
  'mechanik-3d': {
    wurf: [...reihe('al', [0, 30, 52, 80], r => { const vy = r.v0 * Math.sin(rad(r.al)); return { Steigzeit: vy / g, 'Grösste Höhe': 2.10 + vy * vy / (2 * g) }; }), { setze: { v0: 10, al: 75 }, soll: () => ({ Steigzeit: 10 * Math.sin(rad(75)) / g }) }],
    bahn: [[300, 20], [900, 10], [200, 100]].map(([m1, m2]) => ({ setze: { m1, m2 }, tu: 'los', lauf: 0.2, soll: () => { const a = m2 * g / (m1 + m2); return { '[a]': a, Fadenkraft: m1 * 1e-3 * a }; } })),
    karussell: [5, 10, 14].map(n => ({ setze: { n }, lauf: 60, soll: (r, W) => { const w = 2 * Math.PI * n / 60, R = W('Radius'); return { Winkelgeschw: w, Geschw: w * R, '[a_ mathrm z': w * w * R, Umlaufzeit: 60 / n, Auslenkung: Math.atan(w * w * R / g) * 180 / Math.PI }; } })),
    achterbahn: [[28, 3000], [34, 6000], [23, 2000]].map(([h, m]) => ({ setze: { h, m }, soll: () => ({ Höhe: h, 'Schienenkraft zuoberst': 2 * (h - 20) / 5 - 1, SUMME: m * g * h / 1e3 }) })).concat([1, 3, 6, 9].map(lauf => ({ setze: { h: 28, m: 3000 }, tu: 'los', lauf, soll: (r, W) => ({ SUMME: 3000 * g * 28 / 1e3, Geschw: Math.sqrt(2 * g * (28 - W('Höhe'))) }), tol: 0.02 }))),
    flaschenzug: [1, 2, 4].map(n => ({ setze: { n, m: 80 }, tu: 'zi', lauf: 20, soll: () => ({ Gewicht: 80 * g, Zugkraft: 80 * g / n, Lastweg: 1, Seilweg: n, Wirkungsgrad: 100, SUMME: 80 * g }) })).concat([[2, 87], [4, 83]].map(([n, e]) => ({ setze: { n, m: 60, real: true }, tu: 'zi', lauf: 20, soll: (r, W) => ({ Wirkungsgrad: e, Zugkraft: 60 * g / (n * W('Wirkungsgrad') / 100) }), tol: 0.01 }))),
    hebebuehne: [[1200, 2, 20], [2400, 5, 18], [800, 1, 30]].map(([m, d1, d2]) => ({ setze: { m, d1, d2 }, soll: () => ({ 'Fläche [A_1]': KREIS(d1), 'Fläche [A_2]': KREIS(d2), Druck: m * g / KREIS(d2 / 100) / 1e5, 'Kraft [F_1]': m * g * d1 * d1 / (d2 * d2), 'Kraft [F_2]': m * g }) })),
  },
  'waerme-3d': {
    gas: [[-100, 1], [20, 2], [320, 4], [313, 1]].map(([th, p]) => ({ setze: { fest: false, th, p }, soll: () => ({ absolut: th + 273.15, Volumen: 100 * (th + 273.15) / 293.15 / p, '[p cdot': 100 / 293.15, Teilchentempo: Math.sqrt(3 * 8.314 * (th + 273.15) / 0.02896) }) })),
    heizen: [{ setze: { m: 0.5, P: 1000 }, tu: 'an', lauf: 5, soll: (r, W) => ({ 'Wärme seit': 0.5e3 * (2.1 * 20 + 334 + 4.18 * W('Temperatur')) }), wenn: W => W('Temperatur') > 1 && W('Temperatur') < 99, tol: 0.02 }],
    thermos: [[90, 20], [60, -10], [40, 35]].map(([t0, tu]) => ({ setze: { t0, tu }, soll: (r, W, B) => ({ Zusammen: B.reduce((a, b) => a + b, 0), BALKEN3: 0.012 * (t0 - tu) }), tol: 0.01 })),
    motor: [[3000, 100], [6000, 100], [1000, 30]].map(([n, gas]) => ({ setze: { n, gas }, soll: () => ({ Benzin: 40 * gas / 100, Leistung: 0.35 * 40e-6 * gas / 100 * 42e6 * n / 120 }) })),
    wpumpe: [[0, 35, 2], [-15, 60, 3], [15, 35, 1], [-10, 55, 1.5]].map(([ta, tv, P]) => ({ setze: { ta, tv, P }, soll: () => { const c = (tv + 273.15) / (tv - ta); return { 'höchstens': c, Leistungszahl: c / 2, Heizleistung: 1e3 * P * c / 2 }; } })),
  },
  'wellen-3d': {
    maschine: [0.8, 1.2, 1.6].map(c => ({ setze: { c }, soll: () => ({ Geschw: c, Zeit: 3 / c }) })),
    schall: [[200, 'luft', 343], [1500, 'luft', 343], [500, 'he', Math.sqrt(5 / 3 * 8.314 * 293.15 / 4.0026e-3)]].map(([f, med, c]) => ({ setze: { med, f }, soll: () => ({ Schallg: c, Wellenl: c / f }) })),
    doppelspalt: [[650, 0.25, 2], [400, 0.5, 1], [700, 0.1, 5]].map(([l, d, e]) => ({ setze: { l, d, e }, soll: () => ({ Wellenl: l * 1e-9, Frequenz: 2.998e8 / (l * 1e-9), Streifen: l * 1e-9 * e / (d * 1e-3) }) })),
    emwelle: ['ukw', 'wlan', 'ir', 'rot', 'vio', 'uv', 'xr', 'ga'].map(b => ({ setze: { b }, soll: (r, W) => ({ 'Energie eines': 6.626e-34 * W('Frequenz') }), tol: 0.01 })),
  },
  'strom-3d': {
    leiter: [[3, 20, 0.2, 'cu', 0.017], [6, 50, 0.1, 'ko', 0.5], [1, 10, 0.5, 'al', 0.027]].map(([U, l, A, ma, rho]) => ({ setze: { U, l, A, ma }, soll: () => { const R = rho * l / A; return { Widerstand: R, Strom: U / R, Leistung: U * U / R }; }, tol: 0.06 })),
    hoehe: [['s', (a, b) => a + b], ['p', (a, b) => a * b / (a + b)], ['g', (a, b, c) => a + b * c / (b + c)]].flatMap(([art, f]) => [[6, 100, 220, 330], [12, 50, 500, 500], [1, 470, 60, 90]].map(([U, R1, R2, R3]) => ({ setze: { art, U, R1, R2, R3 }, soll: () => { const R = f(R1, R2, R3); return { Gesamtwid: R, Gesamtstrom: U / R, Gesamtl: U * U / R }; } }))),
    schutz: [{ setze: {}, soll: () => ({ Hinstrom: 2200 / 230, Rückstrom: 2200 / 230 }) }, { setze: { pe: true, fi: false }, tu: 'uz', lauf: 0.2, soll: () => ({ Hinstrom: 4200 / 230 }) }],
  },
  'motoren-generatoren-3d': {
    staub: [30, 65, 100].map(p => ({ setze: { p }, lauf: 20, soll: (r, W, B, E) => ({ Strom: E.ein / 230, Drehmoment: E.aus[0] / (2 * Math.PI * W('Drehzahl') / 60), BILANZ: E.ein }), tol: 0.02 })),
    kuehl: [{ setze: {}, lauf: 20, soll: (r, W, B, E) => ({ Schlupf: (3000 - W('Rotor')) / 30, BILANZ: E.ein }), tol: 0.03 }],
    wasch: [45, 200, 1400].map(n => ({ setze: { prog: n > 100 ? 's' : 'w', n }, lauf: 40, soll: (r, W, B, E) => { const a = (2 * Math.PI * W('Drehzahl') / 60) ** 2 * 0.25; return { Frequenz: Math.abs(W('Drehzahl')) / 60 * 8, 'Beschleunigung': a, 'Verhältnis': a / g, BILANZ: E.ein }; }, tol: 0.03 })),
    velo: [15, 35].map(v => ({ setze: { v }, lauf: 30, soll: (r, W, B, E) => ({ Strom: W('Spannung an') / 12, BILANZ: E.ein }), tol: 0.02 })),
    auto: [{ setze: {}, lauf: 20, soll: (r, W, B, E) => ({ 'Strom des': E.aus[0] / W('Bordspannung'), Frequenz: 0.3 * 2000, BILANZ: E.ein }), tol: 0.02 }],
    kurbel: [{ setze: { n: 2 }, lauf: 20, soll: (r, W, B, E) => ({ 'Kraft an': E.ein / (2 * Math.PI * 2 * 0.05), BILANZ: E.ein }), tol: 0.02 }],
  },
  'ladungen-trennen-3d': {
    piezo: [200, 500, 800].map(F => ({ setze: { F, d: 4 }, soll: () => ({ Spannung: 14.2e3 * F / 500, nötig: 12e3 }), tol: 0.01 })),
    thermoel: [120, 620, 700].map(Tf => ({ setze: { Tf }, tu: 'zu', lauf: 60, soll: (r, W) => ({ Spannung: 55e-6 * (W('Heisse') - 20) }), tol: 0.02 })),
    solar: [[1000, 0], [500, 60], [100, 80]].map(([G, w]) => ({ setze: { G, w }, soll: (r, W) => ({ Strom: 10 * G / 1000 * Math.cos(rad(w)), Leistung: W('Spannung') * W('Strom') }), tol: 0.02 })),
    akku: [0.5, 2, 6].map(P => ({ setze: { P }, soll: (r, W) => ({ Strom: P / W('Spannung'), leer: W('Energie') / P }), tol: 0.02 })),
    wasser: [[400, 10], [1000, 20], [50, 1]].map(([h, V]) => ({ setze: { h, V }, soll: () => ({ Leistung: 1000 * g * h * V * 0.9 }), tol: 0.01, lauf: 20 })),
  },
  'wirkungen-des-stroms-3d': {
    filter: [50, 60, 0].map(U => ({ setze: { U }, soll: (r, W) => ({ 'Staub im Kamin': 100 - W('Staub im Filter'), 'Mittlere': U / 15 }), tol: 0.05 })),
    schall: [0.3, 1, 2.5].map(d => ({ setze: { d }, soll: () => ({ Weg: 2 * d, Echozeit: 2 * d / 343 * 1e3 }) })),
    waerme: [40, 55, 120].map(R => ({ setze: { R }, tu: 'to', lauf: 10, soll: (r, W) => ({ Strom: 230 / R, Leistung: 230 * 230 / R, Energie: 230 * 230 / R * W('Zeit') }), tol: 0.02 })),
    kaelte: [1, 3, 6].map(I => ({ setze: { I }, soll: (r, W) => ({ Aussen: W('Innen =') + W('Elektrisch') }), tol: 0.02 })),
    licht: [{ setze: {}, soll: () => ({ Unterschied: 52 }) }],
    chemie: [0.5, 2, 4].map(I => ({ setze: { I }, lauf: 5, soll: (r, W) => ({ Ladung: I * W('Zeit') * 60, Wasserstoff: W('Ladung') / (2 * 96485) * 8.314 * 293 / 101325 * 1e6 }), tol: 0.04 })),
    antrieb: [20, 50, 120].map(v => ({ setze: { m: 'f', v }, lauf: 40, soll: () => ({ Kinetische: 0.5 * 1800 * (v / 3.6) ** 2, 'davon': 0.7 * 0.5 * 1800 * (v / 3.6) ** 2 }), tol: 0.01 })),
  },
  'gefahren-und-schutz-3d': {
    esd: [15, 20, 80].map(f => ({ setze: { f }, soll: (r, W) => ({ Energie: 0.5 * 100e-12 * W('erreichte') ** 2 }), tol: 0.02 })),
    gewitter: [10, 30, 100].map(I => ({ setze: { I }, soll: (r, W) => ({ Spannung: W('Widerstand') * I * 1e3, Wärme: W('Widerstand') * (I * 1e3) ** 2 * 1e-4 }) })),
    rost: [5, 20].map(I => ({ setze: { I }, lauf: 20, soll: (r, W) => ({ 'Verlust Stahl': W('Ladung') / (2 * 96485) * 55.85 }), tol: 0.03 })),
    rolle: [300, 1000, 2300].map(P => ({ setze: { P }, soll: () => ({ Strom: P / 230, Wärme: 0.017 * 100 / 1.5 * (P / 230) ** 2 }), tol: 0.01 })),
    kurz: [0.3, 0.5, 1.5].map(R => ({ setze: { R }, tu: 'los', lauf: 2, soll: () => ({ Strom: 230 / R }) })),
    koerper: [{ setze: {}, tu: 'los', lauf: 2, soll: (r, W) => ({ Körperstrom: 230 / W('Widerstand') }) }],
    fern: [10, 16, 110, 220].map(U => ({ setze: { U }, soll: () => { const I = 10e6 / (U * 1e3), V = Math.min(4.5 * I * I, 10e6); return { Strom: I, Verlust: V, Anteil: V / 1e5 }; }, tol: 0.01 })),
  },
};
const EXTREM = /NaN|undefined|Infinity|\d,\d|ß|\[object/;

function pruefeRahmen(name, w, melde) {
  w.__t.R.render = () => {};                       // gezeichnet wird nicht, gerechnet schon
  const T = w.__t, tasten = w.document.querySelectorAll('[data-t]').length; let n = 0;
  const lauf = (s, dt = 0.05) => { for (let i = 0; i < s / dt; i++) T.bild(dt); };
  const lies = () => {
    const M = T.m, W = M.werte(), tl = W.balken ? W.balken.teile : [];
    const zeilen = W.liste.map(x => [klar(x[0]), x[1]]);
    return { W: k => zahl((zeilen.find(z => (z[0] + ' =').startsWith(k)) || [0, 'fehlt'])[1]), B: tl.map(x => +x[1]), E: W.ein && { ein: W.ein[1], aus: W.aus.map(x => x[1]) }, roh: k => (zeilen.find(z => (z[0] + ' =').startsWith(k)) || [0, ''])[1], text: JSON.stringify([W.titel, zeilen.map(z => [z[0], klar(z[1])])]) };
  };
  const sauber = (wo, s) => { n++; const t = klar(s), m = EXTREM.exec(t); if (m) melde(`${wo}: «${t.slice(Math.max(0, m.index - 40), m.index + 40)}»`); };
  const dia = (wo, d) => {
    if (typeof T.m.dia !== 'function') { const D = T.m.dia; sauber(wo + ' Diagramm', [D.titel, ...D.k.map(k => k.n)].join(' | ')); for (const k of D.k) for (let i = 0; i <= 20; i++) { n++; if (!Number.isFinite(k.f(i * Math.PI / 10))) { melde(`${wo}: Kurve ${klar(k.n)} nicht endlich`); break; } } return; }
    const D = T.m.dia(d); if (!D) return; const f = x => (typeof x === 'function' ? x() : x);
    sauber(wo + ' Diagramm', [D.titel, D.xl, D.yl, ...D.k.map(k => f(k.n))].join(' | '));
    for (const k of [D.x1, D.y0, D.y1, D.cx]) { n++; if (k !== undefined && !Number.isFinite(k)) melde(`${wo}: Achse oder Marke nicht endlich`); }
    for (const k of D.k) if (k.f && !k.d) { let ok = 0; for (let i = 0; i <= 20; i++) if (Number.isFinite(k.f((D.x0 || 0) + (D.x1 - (D.x0 || 0)) * (i + 0.5) / 21))) ok++; n++; if (!ok) k.leer = 1; } };
  for (let i = 0; i < tasten; i++) {
    T.waehle(i); const id = T.m.id, wo0 = `${name} ${id}`;
    sauber(wo0 + ' Annahmen', T.m.an.join(' '));
    for (let s = 0; s < T.m.schritte.length; s++) {
      T.schritt(s); T.bild(0.05); const S = T.m.schritte[s], wo = `${wo0} Schritt ${s}`;
      sauber(wo, [S.h, S.t, S.b || '', S.a || ''].join(' ')); sauber(wo + ' Werte', lies().text); dia(wo, S.d);
      for (const l of S.l || []) { const L = T.m.labels[l]; if (!L) { melde(`${wo}: Schild ${l} fehlt`); continue; } sauber(`${wo} Schild ${l}`, (typeof L.b === 'function' ? L.b() : L.b) + ' ' + (typeof L.s === 'function' ? L.s() : L.s || '')); }
    }
    for (const r of T.m.regler) {
      const l = r.typ === 'r' ? [r.min, (r.min + r.max) / 2, r.max, r.v] : r.typ === 'w' ? r.o.map(o => o[0]).concat(r.v) : r.typ === 'b' ? [true, false, r.v] : [];
      for (const v of l) { if (r.typ === 'b') r.set(v); else T.setze(r.id, v); T.bild(0.05); T.bild(0.05); sauber(`${wo0} ${r.id}=${v}`, lies().text); for (const d of new Set(T.m.schritte.map(s => s.d))) dia(`${wo0} ${r.id}=${v}`, d); if (r.f && r.typ === 'r') sauber(`${wo0} Regler ${r.id}`, r.f(v)); }
      if (r.typ === 'a') { r.set(); lauf(1); sauber(`${wo0} ${r.id}()`, lies().text + klar(typeof r.l === 'function' ? r.l() : r.l)); }
    }
    const F = SOLL[name][id] || [];
    for (const f of F) {
      T.waehle((i + 1) % tasten); T.waehle(i);
      const R = Object.fromEntries(T.m.regler.map(r => [r.id, r.v])), regl = k => T.m.regler.find(r => r.id === k);
      for (const r of T.m.regler) if (r.typ === 'b') r.set(r.v); else if (r.typ !== 'a') T.setze(r.id, r.v);
      T.schritt(0);
      for (const [k, v] of Object.entries(f.setze)) { if (!regl(k)) { melde(`${wo0}: Regler ${k} fehlt`); continue; } R[k] = v; if (regl(k).typ === 'b') regl(k).set(v); else T.setze(k, v); }
      if (f.tu) regl(f.tu).set();
      T.bild(1e-4); if (f.lauf) lauf(f.lauf, f.lauf < 1 ? 0.01 : 0.05);
      const L = lies(); if (f.wenn && !f.wenn(L.W)) { melde(`${wo0}: Zustand für die Prüfung nicht erreicht: ${L.text}`); continue; }
      const summe = L.B.reduce((a, b) => a + b, 0);
      for (const [k, s] of Object.entries(f.soll(R, L.W, L.B, L.E))) {
        const ist = k === 'SUMME' ? summe : k === 'BALKEN3' ? L.B[2] : k === 'BILANZ' ? L.E.aus.reduce((a, b) => a + b, 0) : L.W(k);
        n++; if (!(Math.abs(ist - s) <= ((f.tol || 0.001) + 1.02 * rundung(L.roh(k))) * Math.abs(s) + 1e-9)) melde(`${wo0} ${JSON.stringify(f.setze)} ${k}: angezeigt ${ist}, gerechnet ${s}  ${L.text}`);
      }
    }
  }
  return n;
}

/* Die drei Einzelseiten haben kein __t: Prüfung über Knöpfe, Regler und angezeigten Text. */
function pruefeEinzeln(name, w, melde) {
  const d = w.document, $ = id => d.getElementById(id); let n = 0, zeit = 0;
  const lauf = (k, dt = 40) => { for (let i = 0; i < k && w.__raf; i++) { zeit += dt; const f = w.__raf; w.__raf = null; f(zeit); } };
  const stelle = (id, v) => { const e = $(id); e.value = v; e.dispatchEvent(new w.Event('input', { bubbles: true })); };
  const text = e => { const c = e.cloneNode(true); c.querySelectorAll('script,style').forEach(x => x.remove()); return klar(c.innerHTML.replace(/<\/(p|div|h\d|td|th|li|dd|dt|span|b|button)>/g, ' ')); };
  const sauber = wo => { n++; const t = text(d.body), m = EXTREM.exec(t); if (m) melde(`${name} ${wo}: «${t.slice(Math.max(0, m.index - 50), m.index + 50)}»`); };
  const gleich = (wo, ist, soll, tol) => { n++; if (!(Math.abs(ist - soll) <= tol * Math.abs(soll) + 1e-9)) melde(`${name} ${wo}: angezeigt ${ist}, gerechnet ${soll}`); };
  lauf(5); sauber('Start');
  if (name === 'waermepumpe-3d') {
    for (const b of d.querySelectorAll('#schritte button')) { b.click(); lauf(60); sauber('Schritt ' + b.textContent); }
    for (const art of ['heiz', 'kuehl']) { $(art).click(); lauf(80);
      for (const tl of [$('tl').min, $('tl').max]) for (const tw of [$('tw').min, $('tw').max]) {
        stelle('tl', tl); stelle('tw', tw); lauf(5); sauber(`${art} ${tl}/${tw}`);
        const [warm, kalt] = art === 'heiz' ? [+tw + 5, tl - 10] : [+tl + 10, tw - 5], max = ((art === 'heiz' ? warm : kalt) + 273) / (warm - kalt), cop = max * (art === 'heiz' ? 0.7 : 0.5);
        const s = text($('en')); gleich(`${art} ${tl}/${tw} COP`, +/COP ≈ ([\d.]+)/.exec(s)[1], cop, 0.06 / cop); gleich(`${art} ${tl}/${tw} COP max`, +/([\d.]+)\s*$/.exec(s)[1], max, 0.06 / max);
      } }
  }
  if (name === 'verbrennungsmotor-3d') {
    for (const art of ['m_v', 'm_z']) { $(art).click(); lauf(5);
      for (const tab of ['takt', 'vers', 'teil', 'rech']) { $('tab_' + tab).click(); lauf(3); sauber(`${art} ${tab}`);
        for (let i = 0; i < d.querySelectorAll('#inhalt button').length; i++) { const b = d.querySelectorAll('#inhalt button')[i]; b?.click(); lauf(2); sauber(`${art} ${tab} Knopf ${i}`); if (tab !== 'rech') { $('tab_' + tab).click(); } } }
      for (const [ep, pa] of [[7, 1], [10, 1], [13, 1], [10, 0.5]]) { stelle('ep', ep); stelle('pa', pa); lauf(3); $('tab_rech').click();
        const letzte = [...d.querySelectorAll('#inhalt [data-s]')].pop(); letzte.click(); $('lo').click(); lauf(2); sauber(`${art} Rechnen ${ep}/${pa}`);
        const Z = [...d.querySelectorAll('#inhalt tr')].slice(1).map(r => [...r.querySelectorAll('td')].slice(1).map(x => zahl(x.innerHTML))).filter(z => z.every(Number.isFinite));
        n++; if (Z.length < 4) melde(`${name} ${art}: nur ${Z.length} Zustände in der Tabelle`);
        const k = z => z[0] * z[1] / z[2]; for (const z of Z) gleich(`${art} ${ep}/${pa} p·V/T`, k(z), k(Z[0]), 0.01);
        if (Z.length > 3) { gleich(`${art} ${ep}/${pa} V₂ = V₃`, Z[1][1], Z[2][1], 0.001); gleich(`${art} ${ep}/${pa} V₁ = V₄`, Z[0][1], Z[3][1], 0.001); if (art === 'm_v') gleich(`${ep}/${pa} Verdichtung`, Z[0][1] / Z[1][1], ep, 0.01); }
      }
      for (let i = 0; i <= 40; i++) { stelle('wi', i / 40); lauf(1); sauber(`${art} Winkel ${i}`); }
      $('reset').click(); lauf(3); }
  }
  if (name === 'stromnetz-3d') {
    const kpi = () => { const s = text($('kpi')).replace(/[−]/g, '-'), z = k => { const m = new RegExp(k + '[^\\d-]*(-?[\\d ]+)').exec(s); return m ? +m[1].replace(/ /g, '') : NaN; };
      return { e: z('Erzeugung'), v: z('Verbrauch'), x: /Import/.test(s) ? -z('\\(Saldo\\)') : z('\\(Saldo\\)'), s }; };
    for (const jz of ['sommer', 'winter']) { $(jz).click(); for (const uhr of [0, 6, 12, 19]) for (const sw of [0, 0.5, 1]) { stelle('uhr', uhr); stelle('sonne', sw); stelle('wind', sw); lauf(12); sauber(`${jz} ${uhr} h ${sw}`); const k = kpi(); gleich(`${jz} ${uhr} h Bilanz (${k.s})`, k.x, k.e - k.v, 0.02 + 12 / Math.max(1, Math.abs(k.e - k.v))); } }
    for (const tab of ['info', 'vers', 'leit', 'liste']) { $('tab_' + tab).click(); lauf(3); sauber(tab); }
    for (let i = 0; i < d.querySelectorAll('#gruppen button, #liste button').length; i++) { d.querySelectorAll('#gruppen button, #liste button')[i]?.click(); lauf(2); sauber('Anlage ' + i); }
    $('tab_vers').click(); const v = d.querySelectorAll('[data-v]').length; n++; if (v < 5) melde(`${name}: nur ${v} Versuche gefunden`);
    for (let i = 0; i < v; i++) { $('reset').click(); $('tab_vers').click(); d.querySelectorAll('[data-v]')[i]?.click(); lauf(40); sauber('Versuch ' + i); }
    { // Versuch «Drei Stufen der Regelung»: Sekundär bis 400 MW, danach Tertiär, am Schluss 50 Hz und Erklärung
      const knopf = r => [...d.querySelectorAll('button')].find(k => r.test(k.textContent.trim())), mw = id => zahl(text($(id))) / 1e6;
      $('reset').click(); $('tab_vers').click(); knopf(/Drei Stufen der Regelung/).click(); d.querySelectorAll('[data-o]')[1].click();
      knopf(/Leibstadt abschalten/).click(); knopf(/^60/).click(); let sek = 0, ter = 0, k = 0;
      for (; k < 400 && !$('erkl'); k++) { lauf(10); if ($('r2')) { sek = Math.max(sek, mw('r2')); ter = Math.max(ter, mw('r3')); } }
      gleich('Sekundärregelung Höchstwert', sek, 400, 0.01); n++; if (!(ter > 200 && ter <= 500)) melde(`Tertiärregelung ${ter} MW`);
      n++; if (!$('erkl')) melde('Versuch «Drei Stufen» wird nicht fertig'); sauber('Drei Stufen'); if (process.env.ZEIG) console.log({ sek, ter, k }); }
    for (const s of ['s_kkw', 's_leit', 's_insel', 's_dunkel']) { $('reset').click(); $(s).click(); lauf(60); sauber(s); }
  }
  return n;
}

function eine(name) {
  const { w, fehler } = lade(name + '.html'); const bef = []; let n = 0;
  const melde = s => bef.push(s);
  if (fehler.length) melde(`${name}: Fehler beim Laden: ${fehler[0].slice(0, 300)}`);
  n = w.__t ? pruefeRahmen(name, w, melde) : pruefeEinzeln(name, w, melde);
  if (n < 30) melde(`${name}: nur ${n} Prüfungen gelaufen`);
  for (const f of fehler.slice(0, 3)) melde(`${name}: ${f.slice(0, 200)}`);
  for (const b of bef.slice(0, 40)) console.log('[FEHLER] ' + b);
  console.log(`${name}: ${n} Prüfungen, ${bef.length ? bef.length + ' Befunde' : 'keine Befunde'}`);
  process.exit(bef.length ? 1 : 0);
}
if (NAME) eine(NAME.replace(/^.*\/|\.html$/g, ''));
else {
  const alle = fs.readdirSync(ORDNER).filter(f => /-3d\.html$/.test(f)).map(f => f.slice(0, -5)); let offen = alle.slice(), schlecht = 0, laufend = 0;
  if (alle.length < 11) { console.log(`[FEHLER] nur ${alle.length} 3D-Seiten gefunden`); schlecht++; }
  const los = () => { while (laufend < 6 && offen.length) { const nm = offen.shift(); laufend++; let aus = '';
    const p = spawn(process.execPath, [__filename, nm]); p.stdout.on('data', x => aus += x); p.stderr.on('data', x => aus += x);
    p.on('close', c => { laufend--; process.stdout.write(aus); if (c) schlecht++; if (offen.length) los(); else if (!laufend) { console.log(schlecht ? `3D-Simulationen: ${schlecht} Seiten mit Befunden` : `3D-Simulationen: ${alle.length} Seiten, alles in Ordnung`); process.exitCode = schlecht ? 1 : 0; } }); } };
  los();
}
