/* ═══════════════════════════════════════════════════════════════════
   Trainer-Rahmen (Physik). Gemeinsam für die Trainer, die auf ihm laufen
   (Gebrauch: HOWTO-werkzeuge.md §3a). Die Seite liefert nur Fachinhalt:

     TR.start({
       diagnosen: { schluessel: { n:'Kurzname', t:'Rückmeldung' oder daten => '…' } },
       erzeuge:   { art: (stufe, z) => Aufgabe }        // z: Zufall (TR.zufall)
     });

   Aufgabe:  { titel, text, bild?, daten, schritte:[Schritt, …] }
   Schritt:  { typ, frage, tipp, weg, bild?, hinweis? } und je Typ
     'wahl'  optionen:[{ h, ok? , d? }]                 Text; d = Schlüssel der Diagnose
     'bild'  optionen:[{ h:'<svg…>', ok?, d? }], klein?  Kacheln mit Bildern (klein: am Handy zwei nebeneinander)
     'zahl'  zeichen, einheit, soll, tol?, fehler:[[wert, d], …]
     'feld'  start, muster, zeichne(z, fertig), griffe(z)→[[x, y], …], setze(z, i, x, y)→z,
             pruefe(z)→ true | Schlüssel, takt:[dx, dy], falsch:[[z, d], …]
             (ziehen, antippen, Pfeiltasten; Koordinaten im viewBox der Zeichnung)
   Schritte laufen nacheinander; `weg` erklärt nach der Antwort, warum sie stimmt.

   Der Rahmen merkt sich (nur im Arbeitsspeicher), welche Diagnosen gegriffen haben,
   zeigt sie als «Stolpersteine» und legt solche Aufgaben bevorzugt wieder vor.
   TR.selbsttest(n) prüft jede Aufgabenart × Stufe; aufgerufen von scripts/verify_trainer.js.
   ═══════════════════════════════════════════════════════════════════ */
window.TR = (function () {
'use strict';

/* ── Zufall ── */
function zufall(saat) {
  let a = saat >>> 0;
  const r = () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const z = {
    r, ganz: (u, o) => u + Math.floor(r() * (o - u + 1)), wahl: l => l[Math.floor(r() * l.length)], ja: (p) => r() < (p === undefined ? 0.5 : p),
    misch: l => { const m = l.slice(); for (let i = m.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [m[i], m[j]] = [m[j], m[i]]; } return m; },
    /* die richtige Option und höchstens n falsche, gemischt; gleiche Bilder oder Texte fallen weg */
    optionen: (richtig, falsche, n) => {
      const da = new Set([richtig]), f = [];
      z.misch(falsche.filter(Boolean)).forEach(([h, d]) => { if (f.length < (n || 3) && !da.has(h)) { da.add(h); f.push({ h, d }); } });
      return z.misch([{ h: richtig, ok: true }].concat(f));
    },
  };
  return z;
}

/* ── Zahlen ── */
const sig = (x, k) => x === 0 ? 0 : +(+x).toPrecision(k || 3);
function zahl(x, k) {
  let s = String(sig(x, k)); if (/e/.test(s)) s = sig(x, k).toFixed(Math.max(0, (k || 3) - 1 - Math.floor(Math.log10(Math.abs(x)))));
  s = s.replace('-', '−'); const [g, d] = s.split('.');
  return (g.replace('−', '').length > 4 ? g.replace(/(\d)(?=(\d{3})+$)/g, '$1\u202f') : g) + (d ? '.' + d : '');
}
const einheit = e => !e ? '' : e === '°C' ? '^\\circ\\text{C}' : e === '°' ? '^\\circ' : e === '%' ? '\\%' : e === 'Ω' ? '\\Omega' : '\\text{' + e.replace(/([²³])$/, '') + '}' + (/²$/.test(e) ? '^2' : /³$/.test(e) ? '^3' : '');
/* TeX: Zahl mit Einheit, ohne \( \) */
const tex = (x, e, k) => zahl(x, k).replace('−', '-').replace(/\u202f/g, '\\,') + (e ? (e === '°' || e === '%' ? '' : '\\;') + einheit(e) : '');
const m = s => '\\(' + s + '\\)';
const mz = (x, e, k) => m(tex(x, e, k));
const klammer = (x, e, k) => x < 0 ? '(' + tex(x, e, k) + ')' : tex(x, e, k);
/* Lange Ketten brechen vor einem Gleichheitszeichen um (STYLEGUIDE §2.8): jedes Glied eine eigene Formel */
function ketten(h) {
  return String(h).replace(/\\\((.*?)\\\)/gs, (alles, t) => {
    const g = []; let k = 0, a = 0;
    for (let i = 0; i < t.length; i++) { if (t[i] === '{' && t[i - 1] !== '\\') k++; if (t[i] === '}' && t[i - 1] !== '\\') k--;
      if (k === 0 && i > a && (t[i] === '=' || t.startsWith('\\approx', i))) { g.push(t.slice(a, i)); a = i; } }
    g.push(t.slice(a)); if (g.length < 3) return alles;
    const l = [g[0] + g[1]].concat(g.slice(2)); return l.map((x, i) => '\\(\\displaystyle ' + (i ? '{}' : '') + x.trim() + '\\)').join('<wbr> ');
  });
}
function lies(s) {
  s = String(s).trim().replace(/[−–]/g, '-').replace(/[’'\s\u202f\u00a0]/g, '').replace(',', '.').replace(/[·*x]10\^?/i, 'e');
  const t = s.match(/^[+-]?(\d+\.?\d*|\.\d+)(e[+-]?\d+)?/i);
  return t ? +t[0] : NaN;
}

/* ── Zeichnen (SVG als Zeichenkette) ── */
const F = { tinte:'#1c1a17', grau:'#5a5040', linie:'#d8d0c4', papier:'#efeade', bernstein:'#8a4a0e', blau:'#1a4f8a', gruen:'#1f6b3a', rot:'#9b1c1c', lila:'#5b2d8e', orange:'#c96a00',
  wasser:'#cfe3f5', wasserrand:'#5b8fc9', oel:'#f3dc93', holz:'#d9b382', metall:'#c3c8cf' };
const f1 = x => Math.round(x * 10) / 10;
const svg = (b, h, inhalt, titel) => `<svg viewBox="0 0 ${b} ${h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${titel || 'Skizze'}">${inhalt}</svg>`;
const linie = (x1, y1, x2, y2, farbe, dicke, strich) => `<line x1="${f1(x1)}" y1="${f1(y1)}" x2="${f1(x2)}" y2="${f1(y2)}" stroke="${farbe || F.tinte}" stroke-width="${dicke || 1.5}" stroke-linecap="round"${strich ? ` stroke-dasharray="${strich === true ? '5 4' : strich}"` : ''}/>`;
const zug = (p, farbe, dicke, strich, fuell) => `<path d="M${p.map(q => f1(q[0]) + ' ' + f1(q[1])).join('L')}${fuell ? 'Z' : ''}" fill="${fuell || 'none'}" stroke="${farbe || F.tinte}" stroke-width="${dicke || 2}" stroke-linejoin="round" stroke-linecap="round"${strich ? ' stroke-dasharray="5 4"' : ''}/>`;
const rechteck = (x, y, b, h, fuell, rand, rx) => `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(Math.max(0, b))}" height="${f1(Math.max(0, h))}" fill="${fuell || 'none'}" stroke="${rand || 'none'}" stroke-width="1.5" rx="${rx || 0}"/>`;
const kreis = (x, y, r, fuell, rand, dicke) => `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r)}" fill="${fuell || 'none'}" stroke="${rand || 'none'}" stroke-width="${dicke || 1.5}"/>`;
/* Text; Formelzeichen mit sy('F','G') hineinsetzen */
const text = (x, y, s, o) => { o = o || {}; return `<text x="${f1(x)}" y="${f1(y)}" font-family="'Source Sans 3',sans-serif" font-size="${o.g || 12}" font-weight="${o.fett ? 700 : 500}" fill="${o.f || F.tinte}" text-anchor="${o.a || 'start'}"${o.halo === false ? '' : ' paint-order="stroke" stroke="#fff" stroke-width="3" stroke-linejoin="round"'}>${s}</text>`; };
const sy = (z, i) => `<tspan font-family="'Source Serif 4',serif" font-style="italic">${z}</tspan>` + (i ? `<tspan font-size="75%" dy="3">${i}</tspan><tspan dy="-3">\u200b</tspan>` : '');
function pfeil(x1, y1, x2, y2, farbe, dicke, strich) {
  const l = Math.hypot(x2 - x1, y2 - y1); if (l < 1) return '';
  const ex = (x2 - x1) / l, ey = (y2 - y1) / l, k = Math.min(9, l * 0.6), b = k * 0.42, gx = x2 - ex * k, gy = y2 - ey * k;
  return linie(x1, y1, gx, gy, farbe, dicke || 2.5, strich) + `<path d="M${f1(x2)} ${f1(y2)}L${f1(gx - ey * b)} ${f1(gy + ex * b)}L${f1(gx + ey * b)} ${f1(gy - ex * b)}Z" fill="${farbe || F.tinte}"/>`;
}
/* Diagramm. x, y: { min, max, takt, name (z. B. sy('p')+' [bar]'), ohne:true = keine Zahlen, alle: jede wievielte Zahl }
   inhalt(X, Y) zeichnet. Rückgabe: SVG; TR.skala(o) liefert die Umrechnung für 'feld'. */
function skala(o) {
  const b = o.b || 320, h = o.h || 185, l = o.l === undefined ? (o.y.ohne ? 20 : 40) : o.l, r = o.r === undefined ? 14 : o.r, t = o.t || 24, u = o.u || (o.x.ohne ? 24 : 34);
  const X = x => l + (x - o.x.min) / (o.x.max - o.x.min) * (b - l - r), Y = y => h - u - (y - o.y.min) / (o.y.max - o.y.min) * (h - t - u);
  return { b, h, l, r, t, u, X, Y, xx: p => o.x.min + (p - l) / (b - l - r) * (o.x.max - o.x.min), yy: p => o.y.min + (h - u - p) / (h - t - u) * (o.y.max - o.y.min) };
}
function diagramm(o) {
  const S = skala(o), { X, Y } = S; let s = '';
  const nullY = o.y.min < 0 && o.y.max > 0 ? Y(0) : Y(o.y.min);
  const gitter = (A, waag) => { const n = Math.round((A.max - A.min) / A.takt), alle = A.alle || 1;
    for (let i = 0; i <= n; i++) { const w = A.min + i * A.takt, haupt = i % alle === 0;
      s += waag ? linie(X(o.x.min), Y(w), X(o.x.max), Y(w), haupt ? '#d9dde2' : '#eef0f2', 1) : linie(X(w), Y(o.y.min), X(w), Y(o.y.max), haupt ? '#d9dde2' : '#eef0f2', 1);
      if (!A.ohne && haupt) s += waag ? text(S.l - 5, Y(w) + 3.5, zahl(w), { a:'end', g:10.5, f:F.grau }) : text(X(w), S.h - S.u + 13, zahl(w), { a:'middle', g:10.5, f:F.grau }); } };
  gitter(o.x, false); gitter(o.y, true);
  s += o.inhalt(X, Y);
  s += pfeil(X(o.x.min), nullY, S.b - 4, nullY, F.tinte, 1.4) + pfeil(X(o.x.min), S.h - S.u, X(o.x.min), S.t - 12, F.tinte, 1.4);
  s += text(X(o.x.min) + 7, S.t - 9, o.y.name, { g:11.5 }) + text(S.b - 6, o.x.ohne ? S.h - 7 : S.h - 5, o.x.name, { a:'end', g:11.5 });
  return svg(S.b, S.h, s, 'Diagramm');
}

/* ── Oberfläche ── */
const T = { cfg:null, art:null, stufe:null, A:null, k:0, patzer:0, gezeigt:0, stand:{ fertig:0, sauber:0 }, stolper:{}, offen:[], feld:null, saat:0 };
const el = id => document.getElementById(id);
const setze = (e, h) => { if (window.MathJax && MathJax.typesetClear) try { MathJax.typesetClear([e]); } catch (x) {} e.innerHTML = h; if (window.mjTypeset || typeof mjTypeset === 'function') mjTypeset([e]); };
const diagnose = (d, A) => { const D = T.cfg.diagnosen[d]; if (!D) throw new Error('Diagnose fehlt: ' + d); return { n: D.n, t: typeof D.t === 'function' ? D.t(A.daten || {}) : D.t }; };
const schluessel = s => s.optionen ? s.optionen.filter(o => !o.ok).map(o => o.d) : (s.fehler || s.falsch || []).map(f => f[1]);

function erzeuge(art, stufe, saat) {
  const A = T.cfg.erzeuge[art](stufe, zufall(saat)); A.saat = saat; return A;
}
function neu() {
  T.saat = Math.floor(Math.random() * 2 ** 31);
  let A = erzeuge(T.art, T.stufe, T.saat);
  /* Wiedervorlage: eine Aufgabe suchen, in der ein früherer Stolperstein wieder möglich ist */
  T.ziel = null;
  if (T.offen.length && Math.random() < 0.6) {
    for (let i = 0; i < 40 && !T.ziel; i++) { const B = erzeuge(T.art, T.stufe, T.saat + i); const d = T.offen.find(x => B.schritte.some(s => schluessel(s).includes(x))); if (d) { A = B; T.ziel = d; } }
  }
  T.A = A; T.bildStand = null; T.k = 0; T.patzer = 0; T.gezeigt = 0;
  setze(el('tr-karte'), `<div class="tr-kopf"><span class="tr-titel">${A.titel}</span><span class="tr-pille" id="tr-schritt"></span></div><p>${A.text}</p>`);
  el('tr-fertige').innerHTML = '';
  zeige();
}
function zeige() {
  const A = T.A, s = A.schritte[T.k], n = A.schritte.length;
  el('tr-schritt').textContent = n > 1 ? 'Schritt ' + (T.k + 1) + ' von ' + n : ''; el('tr-schritt').hidden = n < 2;
  el('tr-buehne').classList.toggle('neben', s.typ === 'bild' && !!(s.bild || A.bild));
  el('tr-buehne').classList.toggle('breit', s.typ === 'bild' || !(s.bild || A.bild || s.typ === 'feld'));
  T.feld = null; el('tr-rueck').innerHTML = '';
  if (s.typ === 'feld') { T.feld = { z: s.start, aktiv: 0 }; feldZeichnen(); } else if (T.bildStand !== (s.bild || A.bild || '')) el('tr-bild').innerHTML = s.bild || A.bild || '';
  T.bildStand = s.typ === 'feld' ? null : (s.bild || A.bild || '');
  let h = `<div class="tr-frage">${s.frage}</div>` + (s.hinweis ? `<div class="tr-hinweis">${s.hinweis}</div>` : '');
  if (s.typ === 'wahl') h += '<div class="tr-wahl">' + s.optionen.map((o, i) => `<button class="tr-knopf" data-o="${i}">${o.h}</button>`).join('') + '</div>';
  if (s.typ === 'bild') h += `<div class="tr-kacheln${s.klein ? ' klein' : ''}">` + s.optionen.map((o, i) => `<button class="tr-kachel" data-o="${i}" aria-label="Bild ${'ABCDEF'[i]} wählen">${o.h}<b>${'ABCDEF'[i]}</b></button>`).join('') + '</div>';
  if (s.typ === 'zahl') h += `<div class="tr-zeile"><label for="tr-eingabe">${m(s.zeichen + ' =')}</label><input id="tr-eingabe" type="text" inputmode="decimal" autocomplete="off"><span>${m(einheit(s.einheit) || '\\,')}</span><button class="play-btn" id="tr-pruefen">Prüfen</button></div>`;
  if (s.typ === 'feld') h += '<div class="tr-zeile"><button class="play-btn" id="tr-pruefen">Prüfen</button></div>';
  setze(el('tr-frage'), h);
  if (s.typ === 'zahl') el('tr-eingabe').addEventListener('keydown', e => { if (e.key === 'Enter') pruefe(); });
  const p = el('tr-pruefen'); if (p) p.addEventListener('click', pruefe);
  el('tr-frage').querySelectorAll('[data-o]').forEach(b => b.addEventListener('click', () => waehle(+b.dataset.o, b)));
  ['tr-tipp', 'tr-zeigen'].forEach(i => { el(i).disabled = false; });
}
function meldung(titel, t, klasse) { setze(el('tr-rueck'), `<div class="tr-meldung ${klasse || ''}"><b>${titel}</b>${t}</div>`); }
function patzer(d) {
  T.patzer++; const D = diagnose(d, T.A);
  T.stolper[d] = (T.stolper[d] || 0) + 1; if (!T.offen.includes(d)) T.offen.push(d);
  meldung(D.n, D.t); standZeigen();
}
function waehle(i, knopf) {
  const s = T.A.schritte[T.k], o = s.optionen[i];
  if (o.ok) return geschafft(false);
  knopf.classList.add('falsch'); knopf.disabled = true; patzer(o.d);
}
const passt = (x, w, tol) => Math.abs(x - w) <= Math.max(Math.abs(w) * (tol || 0.02), 1e-9);
function bewerteZahl(s, x) {
  if (passt(x, s.soll, s.tol)) return true;
  const f = (s.fehler || []).find(q => passt(x, q[0], Math.min(s.tol || 0.02, 0.02))); if (f) return f[1];
  if (s.soll !== 0 && passt(-x, s.soll, s.tol)) return '_vorzeichen';
  for (const p of [10, 100, 1000, 1e4, 1e5, 1e6]) if (passt(x * p, s.soll, s.tol) || passt(x / p, s.soll, s.tol)) return '_zehner';
  return '_rest';
}
const ALLGEMEIN = {
  _vorzeichen: ['Vorzeichen', 'Der Betrag stimmt, das Vorzeichen nicht.'],
  _zehner: ['Zehnerpotenz', 'Die Ziffern stimmen, die Grössenordnung nicht. Prüfe die Einheiten: Wurde alles in dieselben Einheiten umgerechnet?'],
  _rest: ['Noch nicht', 'Dieser Wert passt nicht. Schreibe zuerst die Formel auf, setze dann die Werte mit Einheiten ein. Der Tipp hilft beim Ansatz.'],
};
function pruefe() {
  const s = T.A.schritte[T.k];
  if (s.typ === 'zahl') {
    const x = lies(el('tr-eingabe').value); if (!isFinite(x)) return meldung('Zahl fehlt', 'Gib eine Zahl ein, zum Beispiel 12.5 oder 3.2e5.', 'format');
    const e = bewerteZahl(s, x); if (e === true) return geschafft(false);
    if (ALLGEMEIN[e]) { T.patzer++; return meldung(...ALLGEMEIN[e]); }
    return patzer(e);
  }
  const e = s.pruefe(T.feld.z); if (e === true) geschafft(false); else patzer(e);
}
function geschafft(gezeigt) {
  const A = T.A, s = A.schritte[T.k]; if (gezeigt) T.gezeigt++;
  const antwort = s.optionen ? (s.typ === 'bild' ? 'Bild ' + 'ABCDEF'[s.optionen.findIndex(o => o.ok)] : s.optionen.find(o => o.ok).h) : s.typ === 'zahl' ? m(s.zeichen + (s.genau ? ' = ' : ' \\approx ') + tex(s.soll, s.einheit, s.stellen)) : '';
  if (s.typ === 'feld') { el('tr-bild').innerHTML = s.zeichne(gezeigt ? s.muster : T.feld.z, true); el('tr-bild').querySelector('svg').classList.add('fertig'); T.feld = null; }
  if (s.bildDanach) { el('tr-bild').innerHTML = s.bildDanach; }
  const d = document.createElement('div'); d.className = 'tr-erledigt' + (gezeigt ? ' gezeigt' : '');
  setze(d, `<b>${gezeigt ? 'Lösung' : '✓ Richtig'}${antwort ? ':' : ''}</b> ${antwort}${ketten(s.weg).split('<br>').map(q => `<p${q.includes('frac') ? ' class="tr-bruch"' : ''}>${q}</p>`).join('')}`);
  if (s.typ === 'bild') { const b = document.createElement('div'); b.className = 'tr-loesungsbild'; b.innerHTML = s.optionen.find(o => o.ok).h; el('tr-buehne').classList.remove('breit', 'neben');
    if (A.bild || s.bild) { b.style.marginTop = '8px'; el('tr-bild').innerHTML = (s.bildDanach || s.bild || A.bild) + b.outerHTML; } else el('tr-bild').innerHTML = b.innerHTML; T.bildStand = null; }
  el('tr-fertige').appendChild(d);
  el('tr-rueck').innerHTML = '';
  T.k++;
  if (T.k < A.schritte.length) { const halten = A.schritte[T.k]; if (s.typ === 'feld' && !halten.bild) halten.bild = el('tr-bild').innerHTML; if (s.bildDanach && !halten.bild) halten.bild = s.bildDanach; if (s.typ === 'bild' && !halten.bild && halten.typ !== 'bild') halten.bild = el('tr-bild').innerHTML; return zeige(); }
  el('tr-frage').innerHTML = '<div class="tr-weiter"><button class="play-btn" id="tr-naechste">Nächste Aufgabe</button></div>';
  el('tr-naechste').addEventListener('click', neu);
  ['tr-tipp', 'tr-zeigen'].forEach(i => { el(i).disabled = true; });
  if (!T.gezeigt) { T.stand.fertig++; if (!T.patzer) { T.stand.sauber++; if (T.ziel) { T.offen = T.offen.filter(x => x !== T.ziel); delete T.stolper[T.ziel]; } } }
  T.ziel = null; standZeigen();
}
function standZeigen() {
  el('tr-stand').innerHTML = 'gelöst: ' + T.stand.fertig + '<br>ohne Fehlversuch: ' + T.stand.sauber;
  const l = Object.keys(T.stolper).sort((a, b) => T.stolper[b] - T.stolper[a]).slice(0, 3);
  el('tr-stolper').innerHTML = l.length ? '<b>Stolpersteine</b>' + l.map(d => T.cfg.diagnosen[d].n + (T.stolper[d] > 1 ? ' (' + T.stolper[d] + '×)' : '')).join('<br>') : '';
}

/* ── Feld: ziehen, antippen, Pfeiltasten ── */
function feldZeichnen() {
  const s = T.A.schritte[T.k], h = el('tr-bild'); h.innerHTML = s.zeichne(T.feld.z, false);
  const v = h.querySelector('svg'); v.classList.add('feld'); v.setAttribute('tabindex', '0'); v.setAttribute('aria-label', 'Zeichenfeld: mit der Maus ziehen oder mit den Pfeiltasten verschieben, Leertaste wechselt den Punkt');
}
function feldOrt(e) { const v = el('tr-bild').querySelector('svg'), b = v.getBoundingClientRect(), w = v.viewBox.baseVal; return [(e.clientX - b.left) / b.width * w.width, (e.clientY - b.top) / b.height * w.height]; }
function feldBinden() {
  const h = el('tr-bild'); let zieht = false;
  const auf = e => { if (!T.feld) return; const s = T.A.schritte[T.k], [x, y] = feldOrt(e); T.feld.z = s.setze(T.feld.z, T.feld.aktiv, x, y); feldZeichnen(); };
  h.addEventListener('pointerdown', e => { if (!T.feld) return; e.preventDefault(); const s = T.A.schritte[T.k], [x, y] = feldOrt(e); let best = 1e9;
    s.griffe(T.feld.z).forEach((g, i) => { const d = Math.hypot(g[0] - x, g[1] - y); if (d < best) { best = d; T.feld.aktiv = i; } }); zieht = true; h.setPointerCapture(e.pointerId); auf(e); });
  h.addEventListener('pointermove', e => { if (zieht) auf(e); });
  ['pointerup', 'pointercancel'].forEach(t => h.addEventListener(t, () => { zieht = false; }));
  h.addEventListener('keydown', e => { if (!T.feld) return; const s = T.A.schritte[T.k], P = { ArrowLeft:[-1, 0], ArrowRight:[1, 0], ArrowUp:[0, -1], ArrowDown:[0, 1] }[e.key];
    const g = s.griffe(T.feld.z);
    if (e.key === ' ') { T.feld.aktiv = (T.feld.aktiv + 1) % g.length; e.preventDefault(); return; }
    if (e.key === 'Enter') { e.preventDefault(); return pruefe(); }
    if (!P) return; e.preventDefault(); const o = g[T.feld.aktiv], t = s.takt || [10, 10]; T.feld.z = s.setze(T.feld.z, T.feld.aktiv, o[0] + P[0] * t[0], o[1] + P[1] * t[1]); feldZeichnen(); h.querySelector('svg').focus(); });
}

/* ── Start: Knöpfe aus dem HTML (data-art, data-stufe), Anker #aufgabe-<art> ── */
function marke() {
  document.querySelectorAll('.tr-art').forEach(b => { const an = b.dataset.art === T.art; b.classList.toggle('aktiv', an); b.setAttribute('aria-pressed', an); });
  document.querySelectorAll('[data-stufe]').forEach(b => { const an = +b.dataset.stufe === T.stufe; b.classList.toggle('aktiv', an); b.setAttribute('aria-pressed', an); });
}
let taste = false;
/* Trainer oben ins Bild; der Browser fokussiert den Ankerknopf samt Rahmen, der gehört aber zur Tastaturbedienung */
function hinblicken() { const k = document.querySelector('.widget'), a = document.activeElement; if (k) window.scrollTo(0, k.getBoundingClientRect().top + window.scrollY - 62); if (!taste && a && a.classList.contains('tr-art')) a.blur(); }
function ausAdresse() {
  const t = location.hash.match(/^#aufgabe-([a-z]+)$/); if (!t || !T.cfg.erzeuge[t[1]]) return false;
  T.art = t[1]; marke(); neu();
  setTimeout(hinblicken, 60);
  return true;
}
function start(cfg) {
  T.cfg = cfg; if (window.TR_TEST) return;
  document.addEventListener('keydown', () => { taste = true; }); document.addEventListener('pointerdown', () => { taste = false; });
  el('tr-haupt').innerHTML = '<div class="tr-karte" id="tr-karte" aria-live="polite"></div><div class="tr-buehne" id="tr-buehne"><div class="tr-bild" id="tr-bild"></div><div class="tr-arbeit"><div id="tr-fertige" aria-live="polite"></div><div id="tr-frage"></div><div class="tr-rueck" id="tr-rueck" aria-live="polite"></div></div></div>';
  T.art = document.querySelector('.tr-art').dataset.art; T.stufe = +document.querySelector('[data-stufe]').dataset.stufe;
  document.querySelectorAll('.tr-art').forEach(b => b.addEventListener('click', () => { T.art = b.dataset.art; marke(); neu(); }));
  document.querySelectorAll('[data-stufe]').forEach(b => b.addEventListener('click', () => { T.stufe = +b.dataset.stufe; marke(); neu(); }));
  el('tr-neu').addEventListener('click', neu);
  el('tr-tipp').addEventListener('click', () => meldung('Tipp', T.A.schritte[T.k].tipp, 'tipp'));
  el('tr-zeigen').addEventListener('click', () => geschafft(true));
  feldBinden(); marke(); standZeigen();
  window.addEventListener('hashchange', ausAdresse);
  if (ausAdresse()) window.addEventListener('load', () => setTimeout(hinblicken, 0)); else neu();
}

/* ── Selbsttest ── */
function selbsttest(n, arten, stufen, extra) {
  const fehler = [], gegriffen = new Set(), genannt = new Set(); let faelle = 0, aufgaben = 0;
  const pr = (ok, wo, was) => { faelle++; if (!ok && fehler.length < 400) fehler.push(wo + ': ' + was); };
  const txt = (s, wo) => { pr(typeof s === 'string' && s.length > 0, wo, 'Text fehlt'); s = String(s); pr(!/undefined|NaN|Infinity|\[object/.test(s), wo, 'undefined/NaN in «' + s.slice(0, 90) + '»'); pr(!/ß/.test(s), wo, 'Eszett');
    pr((s.match(/\\\(/g) || []).length === (s.match(/\\\)/g) || []).length, wo, 'TeX-Klammern'); (s.match(/\\\((.*?)\\\)/gs) || []).forEach(t => { let k = 0; for (const c of t.replace(/\\[{}]/g, '')) { if (c === '{') k++; if (c === '}') k--; } pr(k === 0, wo, 'geschweifte Klammern in ' + t); pr(!/\d,\d/.test(t), wo, 'Dezimalkomma'); pr(!/<[a-z]/.test(t), wo, 'HTML in TeX'); }); };
  for (const art of arten) for (const stufe of stufen) for (let i = 0; i < n; i++) {
    const saat = 7919 * i + 13 * stufe + art.length; let wo = art + '/' + stufe + '/' + saat, A;
    try { A = erzeuge(art, stufe, saat); } catch (e) { pr(false, wo, 'Absturz: ' + e.message + ' ' + (e.stack || '').split('\n')[1]); continue; }
    aufgaben++; wo += ' «' + A.titel + '»'; txt(A.titel, wo); txt(A.text, wo); if (A.bild) txt(A.bild, wo + ' Bild');
    pr(A.schritte.length > 0, wo, 'keine Schritte');
    A.schritte.forEach((s, k) => { const w = wo + ' S' + (k + 1); txt(s.frage, w); txt(s.tipp, w + ' Tipp'); txt(s.weg, w + ' Weg'); if (s.bild) txt(s.bild, w); if (s.bildDanach) txt(s.bildDanach, w);
      const diag = d => { genannt.add(d); try { const D = diagnose(d, A); txt(D.n, w); txt(D.t, w + ' Diagnose ' + d); } catch (e) { pr(false, w, e.message); } };
      if (s.optionen) { pr(s.optionen.filter(o => o.ok).length === 1, w, 'nicht genau eine richtige Option'); pr(s.optionen.length >= 2, w, 'zu wenige Optionen'); pr(new Set(s.optionen.map(o => o.h)).size === s.optionen.length, w, 'gleiche Optionen'); s.optionen.forEach(o => { txt(o.h, w); if (!o.ok) { gegriffen.add(o.d); diag(o.d); } }); }
      else if (s.typ === 'zahl') { pr(isFinite(s.soll), w, 'Soll'); pr(bewerteZahl(s, lies(zahl(s.soll, s.stellen))) === true, w, 'gerundetes Soll ' + zahl(s.soll, s.stellen) + ' gilt nicht'); pr(bewerteZahl(s, lies(String(sig(s.soll, 4)).replace('.', ','))) === true, w, 'Soll mit Komma gilt nicht');
        (s.fehler || []).forEach(([x, d]) => { diag(d); if (passt(x, s.soll, s.tol)) return; const e = bewerteZahl(s, x); if (e === d) gegriffen.add(d); pr(e !== true && e !== '_rest', w, 'Fehlwert ' + x + ' ohne Diagnose'); }); }
      else if (s.typ === 'feld') { pr(s.pruefe(s.muster) === true, w, 'Musterlösung gilt nicht: ' + s.pruefe(s.muster)); pr(s.pruefe(s.start) !== true, w, 'Start ist schon die Lösung'); diag(s.pruefe(s.start)); txt(s.zeichne(s.start, false), w); txt(s.zeichne(s.muster, true), w);
        const g = s.griffe(s.muster); let z = s.start; g.forEach((o, j) => { z = s.setze(z, j, o[0], o[1]); }); pr(s.pruefe(z) === true, w, 'Muster nicht einstellbar: ' + s.pruefe(z));
        (s.falsch || []).forEach(([x, d]) => { diag(d); const e = s.pruefe(x); if (e === d) gegriffen.add(d); pr(e !== true, w, 'Fehlbild gilt als richtig (' + d + ')'); }); }
      else pr(false, w, 'Typ ' + s.typ); });
    if (extra) (extra(A, art, stufe) || []).forEach(e => pr(false, wo, 'Fachprüfung: ' + e));
  }
  Object.keys(T.cfg.diagnosen).forEach(d => { pr(genannt.has(d) || T.cfg.diagnosen[d].selten, 'Diagnose ' + d, 'kommt in keiner Aufgabe vor'); });
  genannt.forEach(d => pr(gegriffen.has(d) || (T.cfg.diagnosen[d] || {}).selten, 'Diagnose ' + d, 'greift nie'));
  return { faelle, aufgaben, fehler };
}

return { start, zufall, sig, zahl, einheit, tex, m, mz, klammer, lies, F, svg, linie, zug, rechteck, kreis, text, sy, pfeil, skala, diagramm, selbsttest, erzeuge, _T: T,
  zeigeAufgabe: (art, stufe, saat) => { T.art = art; T.stufe = stufe; marke(); T.offen = []; const r = Math.random; Math.random = () => saat / 2 ** 31; neu(); Math.random = r; } };
})();
