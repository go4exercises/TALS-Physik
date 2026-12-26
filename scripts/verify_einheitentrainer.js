#!/usr/bin/env node
/* ─────────────────────────────────────────────────────────────
   Automatische Tests fuer den Einheitentrainer (werkzeuge/einheitentrainer.html).

   Laedt die Seite in jsdom und ruft die dort definierte Funktion
   etSelbsttest() auf. Diese prueft:
     - jedes vom Trainer angebotene Einheitenpaar hin und zurueck. Paare, die
       etPaare() bewusst aussortiert (gleicher Faktor, Spruenge ueber neun
       Zehnerpotenzen, unvereinbare Wertebereiche), sind nicht enthalten.
     - feste Referenzwerte aus dem Lehrmittel (m/km, m²/cm², kWh/J, °C/K …)
     - keine NaN-/Infinity-Werte, keine negativen Kelvinwerte
     - den Aufgabengenerator (lesbare Zahlen, keine Rundungsartefakte)
     - die Antworttoleranz (richtig ja, Faktor 10 nein)
     - die Eingabeformate (Punkt, Komma, e-Notation, 10^-Schreibweise)
     - die Fehlerdiagnose-Kategorien

   Aufruf vom Repo-Root:
     node scripts/verify_einheitentrainer.js           # 5 Aufgaben je Paar
     node scripts/verify_einheitentrainer.js --gross   # 200 je Paar (>50 000)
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

const datei = path.join(__dirname, '..', 'werkzeuge', 'einheitentrainer.html');
if (!fs.existsSync(datei)) {
  console.error('[FEHLER] ' + datei + ' nicht gefunden');
  process.exit(1);
}

// Nur das Seitenskript ausfuehren: die externen Skripte (nav.js, MathJax) bleiben
// aussen vor, damit der Test ohne Netz und ohne Navigationsgeruest laeuft.
const html = fs.readFileSync(datei, 'utf8');
const dom = new JSDOM(html, { runScripts: 'outside-only', pretendToBeVisual: true });

const skripte = [...dom.window.document.querySelectorAll('script')]
  .filter(s => !s.src && s.textContent.indexOf('etSelbsttest') !== -1);
if (!skripte.length) {
  console.error('[FEHLER] Seitenskript mit etSelbsttest() nicht gefunden');
  process.exit(1);
}

// buildNav ist im Test nicht vorhanden — durch eine leere Funktion ersetzen.
const quelle = 'window.buildNav = function(){};\n' + skripte[0].textContent;
try {
  dom.window.eval(quelle);
} catch (e) {
  console.error('[FEHLER] Seitenskript laeuft nicht: ' + e.message);
  process.exit(1);
}

// Umfang: Zufallsaufgaben je gerichtetem Einheitenpaar. Standard 5 (schnell,
// laeuft im Pre-Flight mit), --gross 200 fuer den vollen Lauf mit ueber
// 50 000 Aufgaben.
const gross = process.argv.indexOf('--gross') !== -1;
const proPaar = gross ? 200 : 5;
const t0 = Date.now();
const ergebnis = dom.window.eval('etSelbsttest(' + proPaar + ')');
console.log('Einheitentrainer: ' + ergebnis.paare + ' gerichtete Einheitenpaare, ' +
            ergebnis.faelle + ' Umrechnungsfaelle, ' + ergebnis.aufgaben +
            ' Zufallsaufgaben in ' + ((Date.now() - t0) / 1000).toFixed(1) + ' s');

if (ergebnis.fehler.length) {
  console.error('[FEHLER] ' + ergebnis.fehler.length + ' Testfaelle fehlgeschlagen:');
  ergebnis.fehler.slice(0, 25).forEach(f => console.error('   - ' + f));
  if (ergebnis.fehler.length > 25) console.error('   … und ' + (ergebnis.fehler.length - 25) + ' weitere');
  process.exit(1);
}

// Vorauswahl ueber die Adresse: jeder Verweis im Repo muss sich auswerten lassen und wirken
// (je Gruppe mindestens zwei Einheiten, aus denen tatsaechlich Aufgaben entstehen).
const wurzel = path.join(__dirname, '..');
const verweise = new Map();
for (const ordner of ['.', 'themen', 'leitprogramme', 'werkzeuge', 'simulationen', 'praesentationen'])
  for (const f of fs.readdirSync(path.join(wurzel, ordner)).filter(f => f.endsWith('.html')))
    for (const m of fs.readFileSync(path.join(wurzel, ordner, f), 'utf8').matchAll(/href="[^"]*einheitentrainer\.html(#[^"]*)"/g))
      if (m[1] !== '#trainer') verweise.set(m[1], ordner + '/' + f);
const schlecht = [];
for (const [hash, wo] of verweise) {
  const w = dom.window.eval('etLiesAdresse(' + JSON.stringify(hash) + ')');
  if (!w) { if (!html.includes('id="' + hash.slice(1) + '"')) schlecht.push(wo + ': ' + hash + ' ist keine gueltige Vorauswahl'); continue; }
  for (const x of w) {
    const eh = x.eh || x.g.eh.filter(u => u.kern);
    if (!eh.some(a => eh.some(b => a !== b && dom.window.eval('etPaarMoeglich')(a, b)))) schlecht.push(wo + ': ' + hash + ' ergibt keine Aufgabe');
  }
}
for (const h of ['#aufgabe-', '#aufgabe-wolke', '#aufgabe-druck:Pa', '#aufgabe-druck:Pa.xy', '#aufgabe-druck-'])
  if (dom.window.eval('etLiesAdresse(' + JSON.stringify(h) + ')')) schlecht.push('Gegenprobe: ' + h + ' wird angenommen');
if (schlecht.length) {
  console.error('[FEHLER] Vorauswahl ueber die Adresse:');
  schlecht.forEach(s => console.error('   - ' + s));
  process.exit(1);
}
console.log('Vorauswahl ueber die Adresse: ' + verweise.size + ' verschiedene Verweise geprueft');
console.log('SUMME: 0 Fehler');
process.exit(0);
