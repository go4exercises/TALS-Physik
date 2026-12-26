#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Selbsttest der Trainer auf dem Trainer-Rahmen
   (werkzeuge/trainer-rahmen.js; HOWTO-werkzeuge.md §3a).

   Findet die Seiten selbst (sie binden trainer-rahmen.js ein), laedt jede
   in jsdom und ruft TR.selbsttest(n) auf: je Aufgabenart und Stufe n
   Zufallsaufgaben mit
     - genau einer richtigen Option, lauter verschiedenen Optionen
     - gerundetem Soll gilt (auch mit Dezimalkomma), Fehlwerte bekommen
       ihre Diagnose, jede Diagnose kommt vor und greift
     - Zeichenaufgaben: Musterloesung gilt, ist mit den Griffen einstellbar,
       Startlage gilt nicht
     - Texten ohne undefined/NaN/Eszett/Dezimalkomma, TeX-Klammern
   Dazu je Seite eine Fachpruefung (FACH), die das Ergebnis unabhaengig vom
   Seitenskript nachrechnet, und der Satz aller Formeln mit mathjax-full.

   Aufruf vom Repo-Root:
     node scripts/verify_trainer.js                    # alle, 40 je Art und Stufe
     node scripts/verify_trainer.js druck-und-auftrieb --gross   # eine Seite, 400
   Exit 0 = alles gruen, Exit 1 = mindestens ein Fehler.
   ───────────────────────────────────────────────────────────── */
'use strict';
const fs = require('fs');
const path = require('path');
let JSDOM;
try { ({ JSDOM } = require('jsdom')); } catch (e) { console.log('jsdom fehlt — `npm install jsdom`. Test uebersprungen.'); process.exit(0); }

const ORDNER = path.join(__dirname, '..', 'werkzeuge');
const rahmen = fs.readFileSync(path.join(ORDNER, 'trainer-rahmen.js'), 'utf8');
const nahe = (a, b, tol) => Math.abs(a - b) <= Math.max(Math.abs(b) * (tol || 1e-6), 1e-9);
const soll = (A, k) => A.schritte[k].soll;
const FACH = require('./verify_trainer_fach.js')({ nahe, soll });

/* Formelsatz: jede verschiedene Formel einmal setzen, merror ist ein Fehler */
let setzen = null;
try {
  const { mathjax } = require('mathjax-full/js/mathjax.js'), { TeX } = require('mathjax-full/js/input/tex.js'), { SVG } = require('mathjax-full/js/output/svg.js');
  const { liteAdaptor } = require('mathjax-full/js/adaptors/liteAdaptor.js'), { RegisterHTMLHandler } = require('mathjax-full/js/handlers/html.js'), { AllPackages } = require('mathjax-full/js/input/tex/AllPackages.js');
  const ad = liteAdaptor(); RegisterHTMLHandler(ad);
  const doc = mathjax.document('', { InputJax: new TeX({ packages: AllPackages.filter(p => p !== 'bussproofs') }), OutputJax: new SVG({ fontCache: 'none' }) });
  setzen = t => { const h = ad.outerHTML(doc.convert(t)); const x = h.match(/data-mjx-error="([^"]*)"/); return x ? x[1] : /data-mml-node="merror"/.test(h) ? 'merror' : ''; };
} catch (e) { console.log('mathjax-full fehlt — Formelsatz nicht geprueft'); }

const gross = process.argv.includes('--gross'), nur = process.argv.slice(2).filter(a => !a.startsWith('--'));
const seiten = fs.readdirSync(ORDNER).filter(f => f.endsWith('.html') && fs.readFileSync(path.join(ORDNER, f), 'utf8').includes('src="trainer-rahmen.js"'))
  .map(f => f.replace('.html', '')).filter(n => !nur.length || nur.includes(n));
let summe = 0;
for (const name of seiten) {
  const html = fs.readFileSync(path.join(ORDNER, name + '.html'), 'utf8');
  const dom = new JSDOM(html, { runScripts: 'outside-only' }), doc = dom.window.document;
  const skript = [...doc.querySelectorAll('script')].filter(s => !s.src && s.textContent.includes('TR.start(')).map(s => s.textContent);
  const arten = [...doc.querySelectorAll('.tr-art')].map(b => b.dataset.art), stufen = [...doc.querySelectorAll('[data-stufe]')].map(b => +b.dataset.stufe);
  let fehler = [], formeln = new Set(), r = { faelle: 0, aufgaben: 0 };
  try {
    dom.window.eval('window.TR_TEST = true;\n' + rahmen); dom.window.eval(skript[0]);
    const TR = dom.window.TR, erz = Object.keys(TR._T.cfg.erzeuge);
    if (erz.sort().join() !== arten.slice().sort().join()) fehler.push('Aufgabenarten im HTML und im Skript verschieden: ' + arten + ' / ' + erz);
    if (!FACH[name]) fehler.push('keine Fachpruefung in verify_trainer_fach.js');
    r = TR.selbsttest(gross ? 400 : 40, arten, stufen, (A, art, stufe) => {
      const sammle = o => { if (typeof o === 'string') (o.match(/\\\((.*?)\\\)/gs) || []).forEach(t => formeln.add(t.slice(2, -2))); else if (o && typeof o === 'object') Object.values(o).forEach(sammle); };
      if (formeln.size < 6000) { sammle(A); const D = TR._T.cfg.diagnosen; Object.values(D).forEach(d => sammle(typeof d.t === 'function' ? '' : d.t)); }
      return FACH[name] ? FACH[name](A, art, stufe) : [];
    });
    fehler = fehler.concat([...r.fehler]);
    if (setzen) for (const f of formeln) { const e = setzen(f); if (e) fehler.push('Formelsatz (' + e + '): ' + f); }
  } catch (e) { fehler.push('Seitenskript laeuft nicht: ' + e.stack.split('\n').slice(0, 3).join(' ')); }
  summe += fehler.length;
  console.log(`${fehler.length ? '[FEHLER]' : 'ok      '} ${name}: ${r.aufgaben} Aufgaben, ${r.faelle} Pruefungen, ${formeln.size} Formeln, ${fehler.length} Fehler`);
  [...new Set(fehler)].slice(0, 14).forEach(f => console.error('   - ' + f.slice(0, 330)));
}
console.log('SUMME: ' + summe + ' Fehler in ' + seiten.length + ' Trainern');
process.exit(summe ? 1 : 0);
