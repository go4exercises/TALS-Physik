#!/usr/bin/env python3
r"""Baut die Lernpfade (lernpfade/*.html): Übungsaufgaben zu einem Teilgebiet in vier Stufen, mit Resultat und Lösungsweg.

Gepflegt werden die Datendateien scripts/lernpfad_<seite>.py (Felder: Kopf von lernpfad_p4_2.py) und die Figuren
(lernpfad_figuren.py). Die Seite ist ganz generiert; nur die Blöcke SEO und FUSS schreibt build-seo.py, sie werden übernommen.
Zum Lernen verweist die Seite auf Folien der Präsentation (Titel aus data-stichwort) und auf die Themenseite. Der Text der
Links «Themenseite», «Werkzeuge» und «Verknüpfen» kommt aus der Kompetenzmatrix (kompetenzen_lg*.py).
Aus tals-mathe übernommen (30.12.2026). In Physik gliedern Abschnitte (ABSCHNITTE) statt Kompetenzen, dazu kommen Figuren.
Was nur für ein Thema gilt (Skizzen, g, zweite Präsentation), steht in SEITE der Datendatei. Welche Lernpfade es gibt, steht in
lernpfade_liste.py; daraus entsteht auch die Übersicht lernpfade.html.

  python3 scripts/build-lernpfade.py            schreiben (danach build-seo.py und build-suchindex.py)
  python3 scripts/build-lernpfade.py --nur p4_3 eine Datei bauen, auch wenn sie noch nicht in lernpfade_liste.py steht
  python3 scripts/build-lernpfade.py --check    nur prüfen (so ruft der Pre-Flight es auf)
Exit 0 = aktuell, 1 = veraltet, 2 = Fehler (toter Link, Aufgabe ohne Kompetenz, …). Rechnen: scripts/verify_lernpfade.py
"""
import html
import importlib
import importlib.util
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
_spec = importlib.util.spec_from_file_location('build_kompetenzen', os.path.join(ROOT, 'scripts', 'build-kompetenzen.py'))
km = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(km)                                     # Links prüfen, Wortlaut lesen, Formeln binden: derselbe Code
from lernpfade_liste import PFADE  # noqa: E402

STUFEN = [('kern', 'Kernaufgaben', 'Kern'), ('vertiefung', 'Vertiefung', 'Vertiefung'),
          ('anwendung', 'Anwendungsaufgaben', 'Anwendung'), ('zusatz', 'Zusatz', 'Zusatz')]
NIVEAU = ['einfach', 'mittel', 'anspruchsvoll']
SEO = ('<!-- SEO:ANFANG — generiert von scripts/build-seo.py, nicht von Hand ändern -->', '<!-- SEO:ENDE -->')
FUSS = ('<!-- FUSS:ANFANG — generiert von scripts/build-seo.py, nicht von Hand ändern -->', '<!-- FUSS:ENDE -->')
fehler = km.fehler

STIL = '''
.lpf-anleitung { background: var(--weiss); border: 1px solid var(--linie); border-radius: 10px; padding: 14px 18px; margin: 16px 0; }
.lpf-anleitung > :last-child { margin-bottom: 0; }
.lpf-anleitung > summary { display: flex; align-items: center; cursor: pointer; list-style: none; }
.lpf-anleitung > summary::-webkit-details-marker { display: none; }
.lpf-anleitung > summary::after { content: '▸'; margin-left: auto; color: var(--bernstein); transition: transform 0.15s ease; }
.lpf-anleitung[open] > summary::after { transform: rotate(90deg); }
.lpf-anleitung > summary:focus-visible { outline: 3px solid var(--blau-rand); outline-offset: 4px; }
.content .lpf-anleitung h2 { margin: 0; padding: 0; border: 0; font-size: 1.15rem; } .lpf-anleitung[open] > summary { margin-bottom: 10px; }
.lpf-tafel { display: table !important; width: 100%; border-collapse: collapse; background: var(--weiss); border: 1px solid var(--linie); margin: 16px 0 6px; font-size: 0.9rem; }
.lpf-tafel th, .lpf-tafel td { padding: 8px 10px; border-bottom: 1px solid var(--linie); text-align: center; vertical-align: top; }
.lpf-tafel thead th { background: var(--bernstein-hell); color: var(--bernstein); font-weight: 700; }
.lpf-tafel th:first-child { text-align: left; font-weight: 600; }
.lpf-tafel small { display: block; color: var(--tinte-2); font-weight: 400; }
.lpf-angabe { color: var(--tinte-2); font-size: 0.95rem; }
.lpf-links { background: var(--weiss); border-left: 4px solid var(--blau-rand); border-radius: 6px; padding: 8px 14px; margin: 10px 0 16px; font-size: 0.92rem; }
.lpf-links b { color: var(--blau); margin-right: 4px; }
.content h3.lpf-stufe { margin-top: 30px; }
.lpf-stufe small { font-family: var(--sans); font-weight: 400; font-size: 0.85rem; color: var(--tinte-2); margin-left: 6px; }
.lpf-aufg.block { background: var(--weiss); box-shadow: var(--s); scroll-margin-top: 66px; font-size: 1rem; }
.lpf-kopf { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 10px; margin-bottom: 8px; }
.lpf-kopf h4 { margin: 0; font-size: 1.05rem; flex: 1 1 200px; color: var(--tinte); }
.lpf-nr { font-family: var(--mono); font-size: 0.82rem; font-weight: 700; background: var(--orange); color: #fff; border-radius: 5px; padding: 2px 8px; }
.lpf-marke { font-size: 0.78rem; border: 1px solid var(--linie); border-radius: 12px; padding: 1px 9px; color: var(--tinte-2); white-space: nowrap; }
.lpf-teile { display: grid; grid-template-columns: repeat(auto-fill, minmax(215px, 1fr)); gap: 12px 22px; margin: 10px 0 14px; padding: 0; }
.lpf-teile.lpf-lang { grid-template-columns: minmax(0, 1fr); }
.lpf-teil { display: grid; grid-template-columns: 24px minmax(0, 1fr); align-items: baseline; min-width: 0; }
.lpf-bst { font-weight: 700; color: var(--orange); }
.lpf-text, .lpf-res { min-width: 0; overflow-x: auto; overflow-y: hidden; padding: 2px 0; }
.lpf-res { grid-column: 2; color: var(--gruen); font-weight: 600; padding-top: 6px; }
.lpf-res[hidden], .lpf-weg[hidden] { display: none; }
.lpf-knoepfe { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 10px; }
.lpf-knopf { font: 600 0.9rem var(--sans); min-height: 40px; padding: 6px 15px; border-radius: 8px; border: 1.5px solid var(--gruen); background: var(--weiss); color: var(--gruen); cursor: pointer; }
.lpf-knopf:hover { background: var(--gruen-hell); }
.lpf-knopf[aria-expanded="true"] { background: var(--gruen); color: #fff; }
.lpf-knopf:focus-visible { outline: 3px solid var(--blau-rand); outline-offset: 2px; }
.lpf-nachlesen { font-size: 0.86rem; color: var(--tinte-2); margin-left: auto; }
.lpf-weg { background: var(--gruen-hell); border-radius: 8px; padding: 6px 14px; margin-top: 12px; }
.lpf-schritt { display: grid; grid-template-columns: 24px minmax(0, 1fr); align-items: start; padding: 8px 0; border-bottom: 1px solid var(--gruen-rand); }
.lpf-schritt:last-child { border-bottom: none; }
.lpf-schritt > div, .lpf-schritt .lpf-formeln { min-width: 0; }
.lpf-schritt .lpf-bst { padding-top: 6px; }
.lpf-schritt .lpf-bst { color: var(--gruen); }
.lpf-zeile { margin: 5px 0; overflow-x: auto; overflow-y: hidden; }
.lpf-zeile mjx-container { display: inline-block; margin: 3px 0; }
.lpf-fazit { font-weight: 600; color: var(--gruen); }
.lpf-schritt p { margin: 6px 0; }
.lpf-nb { white-space: nowrap; }
.lpf-figuren { display: flex; flex-wrap: wrap; align-items: flex-end; gap: 10px 34px; margin: 10px 0 14px; }
@media (min-width: 700px) { .lpf-vier { display: grid; grid-template-columns: repeat(2, max-content); } }
.lpf-fig { display: block; max-width: 100%; height: auto; font-family: var(--sans); }
.lpf-weg .lpf-figuren { background: var(--weiss); border-radius: 8px; padding: 10px 14px; margin: 4px 0 10px; }
@media (min-width: 760px) { .lpf-neben { display: grid; grid-template-columns: auto minmax(0, 1fr); gap: 0 22px; align-items: start; } }
.lpf-antwort { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin: 6px 0 2px; }
.lpf-wahl { font: 600 0.92rem var(--sans); min-height: 40px; padding: 4px 13px; border: 1.5px solid var(--orange-rand); border-radius: 8px; background: var(--orange-hell); color: var(--tinte); cursor: pointer; }
.lpf-wahl:hover { border-color: var(--orange); }
.lpf-wahl:focus-visible { outline: 3px solid var(--blau-rand); outline-offset: 2px; }
.lpf-wahl[aria-disabled="true"] { cursor: default; opacity: 0.55; }
.lpf-wahl.lpf-ja { border-color: var(--gruen); background: var(--gruen-hell); color: var(--gruen); opacity: 1; }
.lpf-wahl.lpf-nein { border-color: var(--rot); background: var(--rot-hell); color: var(--rot); opacity: 1; }
.lpf-ja::after { content: ' ✓'; } .lpf-nein::after { content: ' ✗'; }
.lpf-stand { font-size: 0.92rem; color: var(--tinte-2); }
.lpf-leiste { display: flex; gap: 8px; margin: 12px 0 6px; }
.lpf-leiste select, .lpf-druck { font: 600 0.9rem var(--sans); min-height: 40px; min-width: 0; border: 1.5px solid var(--bernstein); border-radius: 8px; background: var(--weiss); color: var(--bernstein); cursor: pointer; }
.lpf-leiste select { padding: 4px 8px; } .lpf-druck { padding: 4px 14px; white-space: nowrap; } .lpf-druck b { display: none; font-weight: 600; }
.lpf-leiste select:hover, .lpf-druck:hover { background: var(--bernstein-hell); }
.lpf-leiste select:focus-visible, .lpf-druck:focus-visible { outline: 3px solid var(--blau-rand); outline-offset: 2px; }
.lpf-druckkopf, .lpf-tafel[hidden], .lpf-abschnitt[hidden] { display: none !important; }
.lpf-gruppe[hidden], .lpf-leer > :not(h2) { display: none; }
.lpf-leer::after { content: 'Auf diesem Niveau gibt es hier keine Aufgaben.'; color: var(--tinte-2); }
.lpf-karo { display: none; }
.lpf-quelle { font-size: 0.88rem; color: var(--tinte); margin: 2px 0 8px; }
@media (max-width: 600px) {
  .lpf-tafel { font-size: 0.8rem; } .lpf-tafel small { white-space: nowrap; } .lpf-tafel th, .lpf-tafel td { padding: 6px 4px; }
  .lpf-nachlesen { margin-left: 0; flex-basis: 100%; }
  .lpf-aufg.block { padding: 12px 12px 12px 11px; } .lpf-weg { padding: 4px 10px; } .lpf-schritt { grid-template-columns: minmax(0, 1fr); }
  .lpf-weg .lpf-figuren { padding: 8px 6px; } .lpf-zeile { font-size: 0.86em; }
  .lpf-leiste { gap: 6px; } .lpf-leiste select, .lpf-druck { font-size: 0.82rem; padding: 4px 6px; } .lpf-leiste select { flex: 1 1 auto; } .lpf-druck span { display: none; } .lpf-druck b { display: inline; }
}
@media (max-width: 345px) { .lpf-leiste select, .lpf-druck { font-size: 0.7rem; padding: 4px 3px; } }
@media (min-width: 601px) { .lpf-tafel small { display: inline; margin-left: 8px; } .lpf-tafel th, .lpf-tafel td { padding: 5px 10px; } }
@page { size: A4; margin: 14mm 15mm 16mm; @bottom-right { content: counter(page) ' / ' counter(pages); font: 9pt sans-serif; } }
@media print {
  #nav-root, .lpf-knoepfe, .lpf-leiste, .toc-wrap { display: none !important; }
  .lpf-aufg.block { box-shadow: none; } mjx-container svg g { stroke: none; }   /* sonst druckt der Rand der Breite 0 die Formeln fett */
  .lpf-figuren { print-color-adjust: exact; -webkit-print-color-adjust: exact; }
  /* Aufgabenblatt (Knopf «Aufgabenblatt drucken»): gewählte Ansicht ohne Lösungen, unter jeder Aufgabe Platz (--platz) */
  body.lpf-blatt { background: #fff; font-size: 10.5pt; }
  .lpf-blatt .site-footer, .lpf-blatt .content > :not(.lpf-abschnitt):not(.lpf-druckkopf), .lpf-blatt .lpf-leer,
  .lpf-blatt .lpf-abschnitt > p, .lpf-blatt .lpf-links, .lpf-blatt .lpf-stufe small, .lpf-blatt .lpf-res, .lpf-blatt .lpf-weg,
  .lpf-blatt .lpf-stand, .lpf-blatt .lpf-quelle span { display: none !important; }
  .lpf-blatt .page-wrap, .lpf-blatt .content { display: block; max-width: none; width: auto; margin: 0; padding: 0; }
  .lpf-blatt .lpf-druckkopf { display: flex !important; flex-wrap: wrap; justify-content: space-between; gap: 2mm 8mm; border-bottom: 1.5px solid var(--tinte); padding-bottom: 3mm; }
  .lpf-druckkopf strong { font: 700 17pt var(--serif); } .lpf-druckkopf div { flex-basis: 100%; font-size: 8.3pt; }
  .lpf-blatt .content h2 { font-size: 14pt; margin: 7mm 0 2mm; } .lpf-blatt .content h3.lpf-stufe { font-size: 12pt; margin: 4mm 0 2mm; }
  .lpf-blatt h2, .lpf-blatt h3 { break-after: avoid; }
  .lpf-blatt .lpf-karo { display: block; width: 100%; margin: 3mm 0 0; border: 0.6px solid #b9b4a8; border-width: 0 0.6px 0.6px 0; }
  /* Die ganze Aufgabe am Stück, danach der Platz: die ersten 65 mm bleiben bei der Aufgabe, der Rest ist ein Aussenabstand. Er endet am Seitenende, sonst entstünden leere Seiten */
  .lpf-blatt .lpf-frage { break-inside: avoid; padding-bottom: min(var(--platz), 65mm); }
  .lpf-blatt .lpf-frage:has(.lpf-karo) { padding-bottom: 5mm; }
  .lpf-blatt .lpf-aufg.block { border: 0; border-top: 1px solid var(--linie); border-radius: 0; margin: 0 0 max(0mm, var(--platz) - 65mm); padding: 4mm 0 0; font-size: 10.5pt; }
  .lpf-blatt .lpf-nr { background: none; color: var(--tinte); border: 1px solid var(--tinte); } .lpf-blatt .lpf-bst { color: var(--tinte); }
  .lpf-blatt .lpf-teile { display: block; margin: 2mm 0 0; }
  .lpf-blatt .lpf-teil { margin-bottom: 2.5mm; }
  .lpf-blatt .lpf-text { overflow: visible; } .lpf-blatt .lpf-antwort { gap: 1.5mm 7mm; }
  .lpf-blatt .lpf-figuren:not(.lpf-vier) { flex-wrap: nowrap; gap: 6mm; } .lpf-blatt .lpf-fig { min-width: 0; }
  .lpf-blatt .lpf-vier { display: grid; grid-template-columns: repeat(2, minmax(0, max-content)); }
  .lpf-blatt .lpf-wahl { border: 0; background: none; color: var(--tinte); opacity: 1; padding: 0; min-height: 0; font-weight: 400; }
  .lpf-blatt .lpf-wahl::after { content: none; }
  .lpf-blatt .lpf-wahl::before { content: ''; display: inline-block; width: 3.4mm; height: 3.4mm; border: 1px solid var(--tinte); margin-right: 2mm; vertical-align: -0.5mm; }
}
'''

SKRIPT = '''
// Antwort antippen: sofort richtig oder falsch. Bei zwei Möglichkeiten ein Versuch, sonst bis es stimmt. Gespeichert wird nichts.
document.querySelectorAll('.lpf-antwort').forEach(feld => {
  const wahlen = [...feld.querySelectorAll('.lpf-wahl')];
  wahlen.forEach(k => k.addEventListener('click', () => {
    if (k.getAttribute('aria-disabled')) return;
    const ja = k.dataset.wert === feld.dataset.richtig, fertig = ja || wahlen.length === 2;
    k.classList.add(ja ? 'lpf-ja' : 'lpf-nein');
    (fertig ? wahlen : [k]).forEach(x => x.setAttribute('aria-disabled', 'true'));
    feld.querySelector('.lpf-stand').textContent = ja ? 'Stimmt.' : fertig ? 'Stimmt nicht. Warum, steht im Lösungsweg.' : 'Das passt nicht. Versuch es nochmals.';
  }));
});
// Ansicht: Filter nach Niveau, Ordnung nach Teilkapitel oder Kompetenz. Die Aufgaben wandern, Nummern und Antworten bleiben.
const lpfAufgaben = [...document.querySelectorAll('.lpf-aufg')];
const lpfNiveau = document.getElementById('lpf-niveau'), lpfOrdnung = document.getElementById('lpf-ordnung');
function lpfFilter(niveau) {
  lpfNiveau.value = niveau;
  document.querySelectorAll('.lpf-gruppe').forEach(g => { g.hidden = niveau !== 'alle' && g.dataset.niveau !== niveau; });
  document.querySelectorAll('.lpf-abschnitt').forEach(a => a.classList.toggle('lpf-leer', !a.querySelector('.lpf-gruppe:not([hidden])')));
}
function lpfOrdne(sicht) {
  lpfOrdnung.value = sicht;
  document.querySelectorAll('.lpf-tafel, .lpf-abschnitt').forEach(e => {
    e.hidden = e.dataset.sicht !== sicht;
    const h = e.querySelector(':scope > h2');                  // ohne id fehlt der Titel im Inhaltsverzeichnis
    if (h && e.hidden) h.removeAttribute('id'); else if (h) h.id = h.dataset.anker;
  });
  lpfAufgaben.forEach(a => document.querySelector('.lpf-gruppe[data-fach="' + a.dataset[sicht] + '"]').append(a));
  buildToC();
}
// Führt ein Link zu etwas Ausgeblendetem, stellt sich die Ansicht darauf ein
function lpfZeige(id) {
  const ziel = id && (document.getElementById(id) || document.querySelector('[data-anker="' + CSS.escape(id) + '"]'));
  if (!ziel) return null;
  const anleitung = ziel.closest('details'), zu = ziel.closest('.lpf-abschnitt[hidden]');
  if (anleitung) anleitung.open = true;
  if (zu) lpfOrdne(zu.dataset.sicht);
  if (ziel.closest('.lpf-gruppe[hidden], .lpf-leer')) lpfFilter('alle');
  return ziel;
}
lpfNiveau.addEventListener('change', () => lpfFilter(lpfNiveau.value));
lpfOrdnung.addEventListener('change', () => lpfOrdne(lpfOrdnung.value));
document.addEventListener('click', e => { const l = e.target.closest('a[href^="#"]'); if (l) lpfZeige(l.hash.slice(1)); }, true);
document.addEventListener('DOMContentLoaded', () => {
  const zu = document.querySelector('.lpf-abschnitt[hidden] [data-anker="' + CSS.escape(location.hash.slice(1)) + '"]');
  if (zu) lpfZeige(zu.dataset.anker).scrollIntoView();
});
document.querySelector('.lpf-druck').addEventListener('click', () => {
  const an = wahl => wahl.selectedOptions[0].dataset.name;
  document.querySelector('.lpf-ansicht').textContent = 'Niveau: ' + an(lpfNiveau) + ' · geordnet nach ' + an(lpfOrdnung);
  document.body.classList.add('lpf-blatt');
  window.print();
});
window.addEventListener('afterprint', () => document.body.classList.remove('lpf-blatt'));
// Resultat und Lösungsweg getrennt; Formeln werden erst beim ersten Öffnen gesetzt
document.querySelectorAll('.lpf-knopf').forEach(k => k.addEventListener('click', () => {
  const aufgabe = k.closest('.lpf-aufg'), auf = k.getAttribute('aria-expanded') !== 'true';
  const felder = [...aufgabe.querySelectorAll(k.dataset.zeigt)];
  k.setAttribute('aria-expanded', auf);
  felder.forEach(f => { f.hidden = !auf; });
  if (!auf || k.dataset.gesetzt) return;
  k.dataset.gesetzt = '1';
  const setzen = () => MathJax.typesetPromise(felder.flatMap(f => [...f.querySelectorAll('.lpf-formeln')]));
  if (window.MathJax && MathJax.startup && MathJax.startup.promise) MathJax.startup.promise.then(setzen);
}));
'''


def link(text, ziel, wo):
    """Wie in der Kompetenzmatrix, aber aus dem Unterordner heraus."""
    return km.link(text, ziel, wo).replace('href="', 'href="../', 1)


def binden(t):
    return km.binden(t).replace('class="km-nb"', 'class="lpf-nb"')


def zahl(n, wort):
    return f'{n} {wort if n != 1 else wort[:-1]}'                # Aufgaben/Aufgabe, Teilaufgaben/Teilaufgabe


def laenge(tex):
    """Grobe Breite in Zeichen: Befehle zählen wie ein Zeichen, Klammern der Schreibweise gar nicht."""
    s = re.sub(r'\\(?:left|right|[,;!()\[\]])', '', tex)
    return len(re.sub(r'[{}^_]', '', re.sub(r'\\[a-zA-Z]+', 'x', s)))


def zeilen_binden(t):
    """Abgesetzte Formelzeile: am Bildschirmrand bricht sie vor einem Gleichheitszeichen um (STYLEGUIDE §2.8)."""
    def zeile(m):
        g = re.split(r'(?=\\approx|=)', m.group(1).strip())
        return '<div class="lpf-zeile">' + ' '.join('\\(\\displaystyle ' + ('{}' if i else '') + x.strip() + '\\)' for i, x in enumerate(g)) + '</div>'
    return re.sub(r'\\\[(.*?)\\\]', zeile, t)


def praesentationen(S):
    """Eine Präsentation oder mehrere (Ziel, Name); Folien der zweiten schreibt man in der Datendatei als (1, Nummer)."""
    p = S['praesentation']
    return [(p, 'Präsentation ' + S['titel'])] if isinstance(p, str) else p


def folie(nr, S, wo):
    """(Linktext, Ziel) einer Folie der Präsentation; der Titel steht dort als data-stichwort."""
    welche, nr = nr if isinstance(nr, tuple) else (0, nr)
    datei = praesentationen(S)[welche][0]
    stichworte = re.findall(r'data-stichwort="([^"]*)"', km.lesen(datei) or '')
    if not 1 <= nr <= len(stichworte):
        fehler.append(f'{wo}: Folie {nr} gibt es in {datei} nicht')
        return f'Folie {nr}', datei
    return f'Folie {nr}, {html.unescape(stichworte[nr - 1])}', f"{datei}#{nr}"


def minuten(teile, stufe, modul):
    return sum(modul.WAHL_MINUTEN if 'wahl' in t else modul.MINUTEN[stufe] for t in teile)


def wahlfeld(b, t):
    if 'wahl' not in t:
        return ''
    knoepfe = ''.join(f'<button type="button" class="lpf-wahl" data-wert="{i}">{x}</button>' for i, x in enumerate(t['wahl']))
    return (f'<div class="lpf-antwort" role="group" aria-label="Antwort zu {b})" data-richtig="{t["wahl"].index(t["resultat"])}">'
            f'{knoepfe}<span class="lpf-stand" role="status"></span></div>')


def platz(t):
    """Millimeter zum Lösen auf dem gedruckten Aufgabenblatt, geschätzt aus dem Lösungsweg: Formelzeilen und Kräfteskizze."""
    if 'platz' in t:
        return t['platz']                                        # zum Beispiel 0, wenn auf das Karofeld gezeichnet wird
    if 'wahl' in t:
        return 10 if len(t['wahl']) == 2 else 1                  # zwei Antworten: Richtig/Falsch mit Begründung
    return min(90, max(25, 8 + 9 * len(re.findall(r'\\\[', t['loesung'])) + (28 if t.get('figur_loesung') else 0)))


def karofeld(hoehe, kennung):
    """Karopapier (5 mm) zum Zeichnen, nur auf dem gedruckten Aufgabenblatt; hoehe in Millimetern."""
    return (f'<svg class="lpf-karo" style="height:{hoehe}mm" aria-hidden="true"><defs><pattern id="karo-{kennung}" width="5mm" height="5mm" patternUnits="userSpaceOnUse">'
            f'<path d="M0 0H20M0 0V20" stroke="#b9b4a8" stroke-width="0.6" fill="none"/></pattern></defs><rect width="100%" height="100%" fill="url(#karo-{kennung})"/></svg>')


def figuren(f):
    """Eine Figur oder eine Liste davon."""
    vier = ' lpf-vier' if isinstance(f, list) and len(f) == 4 else ''
    return f'\n<div class="lpf-figuren{vier}">{"".join(f if isinstance(f, list) else [f])}</div>' if f else ''


def aufgabe(a, nr, modul):
    wo = f"{modul.SEITE['datei']} {a['id']}"
    stufe = dict((s, k) for s, _, k in STUFEN)[a['stufe']]
    if 'niveau' in a:
        if a['niveau'] not in NIVEAU:
            fehler.append(f'{wo}: niveau «{a["niveau"]}»')
        stufe += ' · ' + a['niveau']
    lesen = ''
    if a.get('lernen'):
        lesen = f'<span class="lpf-nachlesen">Nachlesen: {link(*folie(modul.LERNEN[a["lernen"]], modul.SEITE, wo), wo)}</span>'
    richt = a.get('beleg') or (a.get('quelle') and (f'Reibungszahlen {a["quelle"]}: Richtwerte' if '{H}' in str(a) else f'Reibungszahl {a["quelle"]}: Richtwert'))
    quelle = f'\n  <p class="lpf-quelle">{binden(richt)}<span>, <a href="#quellen">Quelle</a></span></p>' if richt else ''
    lang = max(max(laenge(t['text']), laenge(t['resultat'])) for t in a['teile']) > 30
    teile = weg = ''
    for b, t in zip('abcdefghij', a['teile']):
        fazit = f'<p class="lpf-fazit">Resultat: {t["resultat"]}</p>' if 'wahl' in t else ''
        teile += (f'\n    <div class="lpf-teil"><span class="lpf-bst">{b})</span><div class="lpf-text">{binden(t["text"])}{wahlfeld(b, t)}</div>'
                  f'<div class="lpf-res lpf-zu" hidden><div class="lpf-formeln">{binden(t["resultat"])}</div></div></div>')
        weg += (f'\n    <div class="lpf-schritt"><span class="lpf-bst">{b})</span><div{' class="lpf-neben"' if isinstance(t.get("figur_loesung"), str) else ''}>{figuren(t.get("figur_loesung"))}'
                f'<div class="lpf-formeln">{zeilen_binden(binden(t["loesung"]))}{fazit}</div></div></div>')
    return f"""
<article class="block block-aufg lpf-aufg" id="aufg-{a['id']}" data-teil="{fach(a['abschnitt'], a['stufe'])}" data-komp="{fach(haupt(a), a['stufe'])}" style="--platz:{min(150, sum(map(platz, a['teile'])))}mm" aria-labelledby="t-{a['id']}">
  <div class="lpf-frage"><div class="lpf-kopf"><span class="lpf-nr">{nr}</span><h4 id="t-{a['id']}">{a['titel']}</h4>
    <span class="lpf-marke">{stufe}</span><span class="lpf-marke">{a['kompetenz']}</span></div>
  <p>{binden(a['auftrag'])}</p>{figuren(a.get('figur'))}{quelle}
  <div class="lpf-teile{' lpf-lang' if lang else ''}">{teile}
  </div>{karofeld(a['karo'], a['id']) if 'karo' in a else ''}</div>
  <div class="lpf-knoepfe"><button type="button" class="lpf-knopf" data-zeigt=".lpf-res" aria-expanded="false" aria-describedby="t-{a['id']}">Resultat</button><button type="button" class="lpf-knopf" data-zeigt=".lpf-weg" aria-expanded="false" aria-describedby="t-{a['id']}">Ganzer Lösungsweg</button>{lesen}</div>
  <div class="lpf-weg lpf-zu" hidden>{weg}
  </div>
</article>"""


def haupt(a):
    """Kompetenz, bei der die Aufgabe in der Ordnung nach Kompetenzen steht: die erste."""
    return a['kompetenz'].split(', ')[0]


def fach(gruppe, stufe):
    """Schlüssel des Behälters, in den eine Aufgabe gehört: c-kern, 4-2-1-kern, zusatz."""
    return f"{gruppe.lower().replace('.', '-')}-{stufe}".lstrip('-')


def kasten(titel, gruppen):
    return f'\n<div class="lpf-links"><b>{titel}</b> {" · ".join(gruppen)}</div>' if gruppen else ''


def matrixlinks(tgs, feld):
    """{Ziel: (Linktext, Ziel)} aus der Kompetenzmatrix, jedes Ziel einmal."""
    gefunden = {}
    for tg in tgs:
        for k in tg['kompetenzen']:
            links = k['lernen'].get(feld) if feld in ('themenseite', 'praesentation') else k[feld]
            for text, ziel in links if isinstance(links, list) else []:
                gefunden.setdefault(ziel, (text, ziel))
    return gefunden


def auswahl(ziele, da, feld, wo):
    """Ziele aus der Kompetenzmatrix; ein Paar (Linktext, Ziel) steht für Stoff, den der Lehrplan nicht nennt."""
    da = {**da, **{z: (t, z) for t, z in (x for x in ziele if isinstance(x, tuple))}}
    ziele = [x[1] if isinstance(x, tuple) else x for x in ziele]
    for ziel in ziele:
        if ziel not in da:
            fehler.append(f'{wo}: {ziel} steht in der Kompetenzmatrix nicht unter «{feld}»')
    return [da[z] for z in ziele if z in da]


def seite(modul):
    """(Dateiname, Inhalt ohne SEO- und FUSS-Block)"""
    S, AUFG = modul.SEITE, modul.AUFGABEN
    datei = S['datei']
    tgs = [t for t in km.TEILGEBIETE if t['nr'] in S['matrix']]
    tg = next(t for t in tgs if t['nr'] == S['nr'])
    ids = {f"{t['nr']}-{i}" for t in tgs for i in range(1, len(t['kompetenzen']) + 1)}
    werkzeuge, simulationen, themenseite = (matrixlinks(tgs, f) for f in ('automatisieren', 'verknuepfen', 'themenseite'))
    fertig = [x for x in modul.ABSCHNITTE if any(a['abschnitt'] == x['id'] for a in AUFG)]
    nummern, zaehler = {}, {}
    for a in AUFG:
        for k in a['kompetenz'].split(', '):
            if k not in ids:
                fehler.append(f"{datei} {a['id']}: Kompetenz «{a['kompetenz']}»")
        if a['abschnitt'] not in {x['id'] for x in modul.ABSCHNITTE} | {''}:
            fehler.append(f"{datei} {a['id']}: Abschnitt «{a['abschnitt']}»")
        zaehler[a['stufe']] = zaehler.get(a['stufe'], 0) + 1
        nummern[a['id']] = a['stufe'][0].upper() + str(zaehler[a['stufe']])

    def stufe_html(s, name, abschnitt, komp=False):
        wahl = [a for a in AUFG if a['stufe'] == s and (haupt(a) if komp else a['abschnitt']) == abschnitt]
        n = sum(len(a['teile']) for a in wahl)
        zeit = sum(minuten(a['teile'], s, modul) for a in wahl)
        if not wahl:
            return '', 0, 0
        frei = ' · freiwillig' if s == 'zusatz' else ''
        angabe = f"{zahl(len(wahl), 'Aufgaben')}, {zahl(n, 'Teilaufgaben')} · etwa {zeit} Minuten{frei}"
        block = '' if komp else ''.join(aufgabe(a, nummern[a['id']], modul) for a in wahl)      # nach Kompetenz: füllt das Skript
        anker = abschnitt.lower().replace('.', '-')
        kopf = (f'\n<h3 class="lpf-stufe" id="{s}-{anker}">{name} <small>{angabe}</small></h3>' if abschnitt
                else f'\n<h2 id="{s}" data-anker="{s}">{name}</h2>\n<p class="lpf-angabe">{angabe}</p>')
        gruppe = f'<div class="lpf-gruppe" data-niveau="{s}" data-fach="{fach(abschnitt, s)}">'
        if abschnitt:
            return f'\n{gruppe}{kopf}{block}\n</div>', n, zeit
        return f'\n\n<div class="lpf-abschnitt" data-sicht="teil">{kopf}\n{gruppe}{block}\n</div></div>', n, zeit

    koerper, zeilen = '', ''
    for x in fertig:
        wo, anker = f"{datei} {x['id']}", x['id'].lower()
        teile = {s: stufe_html(s, name, x['id']) for s, name, _ in STUFEN[:2]}
        koerper += (f'\n\n<div class="lpf-abschnitt" data-sicht="teil">\n<h2 id="{anker}" data-anker="{anker}">{x["id"]} {x["titel"]}</h2>\n<p>{binden(x["kurz"])}</p>'
                    + kasten('Lernen', ['Präsentation: ' + ', '.join(link(*folie(n, S, wo), wo) for n in x['lernen']),
                                          'Themenseite: ' + ', '.join(link(t, z, wo) for t, z in auswahl(x['themenseite'], themenseite, 'Lernen', wo))])
                    + teile['kern'][0]
                    + kasten('Lieber mit einem Werkzeug üben?', [link(t, z, wo) for t, z in auswahl(x['werkzeuge'], werkzeuge, 'Automatisieren', wo)])
                    + teile['vertiefung'][0]
                    + kasten('Verknüpfen', [link(t, z, wo) for t, z in auswahl(x['simulationen'], simulationen, 'Verknüpfen', wo)]) + '\n</div>')
        zeilen += (f'\n    <tr><th scope="row"><a href="#{anker}">{x["id"]} {x["titel"]}</a></th>'
                   + ''.join(f'<td><a href="#{s}-{anker}">{teile[s][1]}</a><small>{teile[s][2]} min</small></td>' if teile[s][1] else '<td>–</td>'
                             for s, _, _ in STUFEN[:2]) + '</tr>')
    for s, name, _ in STUFEN[2:]:
        inhalt, n, zeit = stufe_html(s, name, '')
        koerper += inhalt
        if n:
            zeilen += f'\n    <tr><th scope="row"><a href="#{s}">{name}</a></th><td colspan="2"><a href="#{s}">{n}</a><small>{zeit} min</small></td></tr>'
    # Dieselben Aufgaben nach Kompetenz geordnet: leere Behälter, die das Skript beim Umstellen füllt
    zeilen_k, stufen_da = '', [(s, name, k) for s, name, k in STUFEN if s in zaehler]
    for t in tgs:
        for i, (k, wort) in enumerate(zip(t['kompetenzen'], km.wortlaut(t)), 1):
            nr = f"{t['nr']}-{i}"
            if not any(haupt(a) == nr for a in AUFG):
                continue
            anker, wo = 'k-' + nr.replace('.', '-'), f'{datei} {nr}'
            if nr not in modul.KOMPETENZEN:
                fehler.append(f'{wo}: Kurztitel fehlt in KOMPETENZEN')
            links = lambda f: [link(x, z, wo) for x, z in matrixlinks([dict(kompetenzen=[k])], f).values()]
            teile = [stufe_html(s, name, nr, komp=True) for s, name, _ in stufen_da]
            koerper += (f'\n\n<div class="lpf-abschnitt" data-sicht="komp" hidden>\n<h2 data-anker="{anker}">{nr} {modul.KOMPETENZEN.get(nr)}</h2>'
                        f'\n<p class="lpf-angabe"><strong>Kompetenz:</strong> {binden(wort)}</p>'
                        + kasten('Lernen', [f"{n}: {', '.join(links(f))}" for f, n in (('praesentation', 'Präsentation'), ('themenseite', 'Themenseite')) if links(f)])
                        + ''.join(x[0] for x in teile)
                        + kasten('Lieber mit einem Werkzeug üben?', links('automatisieren')) + kasten('Verknüpfen', links('verknuepfen')) + '\n</div>')
            zeilen_k += (f'\n    <tr><th scope="row"><a href="#{anker}">{nr} {modul.KOMPETENZEN.get(nr)}</a></th>'
                         + ''.join(f'<td><a href="#{s}-{nr.replace(".", "-")}">{n}</a><small>{zeit} min</small></td>' if n else '<td>–</td>'
                                   for (s, _, _), (_, n, zeit) in zip(stufen_da, teile)) + '</tr>')
    tafel_k = (f'\n<table class="lpf-tafel" data-sicht="komp" hidden>\n  <thead><tr><th scope="col">Teilaufgaben</th>'
               + ''.join(f'<th scope="col">{k}</th>' for _, _, k in stufen_da) + f'</tr></thead>\n  <tbody>{zeilen_k}\n  </tbody>\n</table>')
    filter_ = ''.join(f'<option value="{s}" data-name="{k}">{"Alle Niveaus" if s == "alle" else k} ({n})</option>'
                      for s, k, n in [('alle', 'Alle', len(AUFG))] + [(s, k, zaehler[s]) for s, _, k in STUFEN if s in zaehler])
    n_alle = sum(len(a['teile']) for a in AUFG)
    *pruef, letzte = [link(f"{tg['nr']}-{i}", f"kompetenzen.html#k-{tg['nr'].replace('.', '-')}-{i}", datei) for i in range(1, len(tg['kompetenzen']) + 1)]
    pruef = ', '.join(pruef) + ' und ' + letzte
    vor = link(*S['vorlink'], datei)
    praes = ' oder der '.join(link(n, z, datei) for z, n in praesentationen(S))
    quellen = f'\n<h2 id="quellen">Quellen</h2>\n<p>{modul.QUELLE}</p>' if any(a.get('quelle') or a.get('beleg') for a in AUFG) else ''
    return f"""<!DOCTYPE html>
<html lang="de-CH">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lernpfad {S['nr']} {S['titel']} — Physik begreifbar</title>
{SEO[0]}
{SEO[1]}
<link rel="stylesheet" href="../schriften.css">
<link rel="stylesheet" href="../style.css">
<!-- Diese Seite ist generiert: scripts/build-lernpfade.py aus scripts/{modul.__name__}.py. Nicht von Hand ändern. -->
<script>
MathJax = {{
  tex: {{ inlineMath:[['\\\\(','\\\\)']], displayMath:[['\\\\[','\\\\]']], packages:{{'[+]':['boldsymbol']}} }},
  svg: {{ fontCache:'global', scale:1.05 }},
  loader: {{ load:['[tex]/boldsymbol'] }},
  // Resultate und Lösungswege setzt das Seitenskript beim ersten Öffnen
  options: {{ skipHtmlTags:['script','noscript','style','textarea','code'], ignoreHtmlClass:'lpf-zu' }}
}};
</script>
<script src="../vendor/mathjax/tex-svg.js"></script>
<style>{STIL}</style>
</head>
<body>
<div id="nav-root"></div>
<div class="page-wrap">
<main class="content">

<div class="page-titel">
  <div class="pt-bereich">Physik · Teilgebiet {S['nr']} · Üben</div>
  <h1 class="pt-h1">Lernpfad {S['nr']} {S['titel']}</h1>
</div>

<p class="lead">{zahl(len(AUFG), 'Aufgaben')} mit {n_alle} Teilaufgaben. Zu jeder Aufgabe gibt es das Resultat und den ganzen Lösungsweg.</p>

<details class="lpf-anleitung">
  <summary><h2 id="anleitung">So arbeitest du</h2></summary>
  <p>Löse zuerst die <strong>Kernaufgaben</strong>, in jeder Aufgabe von a) an. {S['vorher']} Vergleiche mit «Resultat». Stimmt etwas nicht, suche den Fehler zuerst selbst und öffne dann «Ganzer Lösungsweg». Gibt es Antworten zur Auswahl, tippst du eine an und siehst sofort, ob sie stimmt.</p>
  <p>Danach folgt die <strong>Vertiefung</strong>. Die Kern- und Vertiefungsaufgaben solltest du alle sicher können. Unter der Übersicht wählst du, welche Aufgaben du siehst und wie sie geordnet sind. Diese Auswahl kannst du auch als Aufgabenblatt drucken, ohne Lösungen und mit Platz zum Lösen. Für ein PDF wählst du im Druckfenster «Als PDF speichern».</p>
  <p>{binden(S['skizzen'])}</p>
  <p><strong>Rechnen:</strong> {S['rechnen']} Gerundet wird erst am Schluss, meist auf drei signifikante Ziffern. Taschenrechner und Formelsammlung sind immer erlaubt.</p>
  <p>Die Niveaus ordnen die Aufgaben. Sie sind eine andere Einteilung als Verstehen, Anwenden und Übertragen in der <a href="../kompetenzen.html#tg-{tg['nr'].replace('.', '-')}">Kompetenzmatrix</a>. Die Nummer rechts im Titel nennt die Kompetenz des Lehrplans. Stehen dort zwei, zählt beim Ordnen die erste.</p>
  <p><strong>Vorwissen:</strong> {binden(S['vorwissen'])} Unsicher? {vor}</p>
  <p><strong>Neu im Thema?</strong> Beginne mit der {praes}. Auch «Nachlesen» bei den Aufgaben führt dorthin, direkt auf die passende Folie. Die Präsentation braucht einen grossen Bildschirm, am Handy hilft die <a href="../{tg['seite']}">Themenseite</a>.</p>
</details>
<table class="lpf-tafel" data-sicht="teil">
  <thead><tr><th scope="col">Teilaufgaben</th><th scope="col">Kern</th><th scope="col">Vertiefung</th></tr></thead>
  <tbody>{zeilen}
  </tbody>
</table>{tafel_k}
<div class="lpf-leiste">
  <select id="lpf-niveau" aria-label="Niveau" autocomplete="off">{filter_}</select>
  <select id="lpf-ordnung" aria-label="Aufgaben ordnen" autocomplete="off"><option value="teil" data-name="Teilkapitel">Nach Teilkapitel</option><option value="komp" data-name="Kompetenz">Nach Kompetenz</option></select>
  <button type="button" class="lpf-druck" aria-label="Aufgabenblatt drucken"><span>Aufgabenblatt drucken</span><b>Drucken</b></button>
</div>
<div class="lpf-druckkopf"><strong>Lernpfad {S['nr']} {S['titel']}</strong><span>Name: ______________________ &nbsp; Datum: ____________</span><div><span class="lpf-ansicht"></span> · {S['druck']} · Lösungen{' und Quellen' if quellen else ''}: physik.begreifbar.ch/{datei}</div></div>{koerper}

<h2 id="schluss">Sitzt es?</h2>
<p>Löse in der Kompetenzmatrix die Prüfaufgaben zu {pruef} und schätze deinen Stand neu ein.</p>{quellen}

</main>
<aside class="toc-wrap"><div id="toc"></div></aside>
</div>
{FUSS[0]}
{FUSS[1]}
<script src="../nav.js"></script>
<script src="../suche.js"></script>
<script>
buildNav({{ id:'p{S['nr'].replace('.', '-')}', kapitelNr:'{S['nr']}', kapitelTitel:'{S['titel']}' }});
{SKRIPT}</script>
</body>
</html>
"""


STIL_UEBERSICHT = '''
/* Kacheln wie auf leitprogramme.html: die Kachel führt zum Lernpfad, die Pille zur Themenseite */
.lp-bereich { margin: 18px 0 6px; font-family: var(--serif); font-weight: 600; color: var(--tinte); }
.lp-lg { font-family: var(--mono); font-size: 0.66rem; font-weight: 700; padding: 2px 7px; border-radius: 4px; vertical-align: 1px; background: var(--bernstein-hell); color: var(--bernstein); }
.lp-kacheln { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 8px; }
.karte-lp { position: relative; display: flex; flex-direction: column; justify-content: center; gap: 2px; min-width: 0; min-height: 56px;
  background: var(--weiss); border: 1px solid var(--linie); border-radius: 8px; padding: 9px 9px 9px 15px; overflow: hidden;
  transition: transform 0.15s, box-shadow 0.15s, border-color 0.15s; }
.karte-lp::before { content: ''; position: absolute; left: 0; top: 0; bottom: 0; width: 3px; background: var(--bernstein); }
.karte-lp:hover, .karte-lp:focus-within { transform: translateY(-2px); box-shadow: var(--sl); border-color: var(--bernstein-rand); }
.karte-lp > .karte { position: absolute; inset: 0; z-index: 0; border-radius: 8px; }
.lp-zeile { position: relative; z-index: 1; pointer-events: none; display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }
.lp-zeile .k-tit { font-family: var(--serif); font-size: 0.95rem; font-weight: 600; color: var(--tinte); line-height: 1.25; }
.lp-menge { position: relative; z-index: 1; pointer-events: none; font-size: 0.82rem; color: var(--tinte-2); }
.ts-link { pointer-events: auto; flex-shrink: 0; font-family: var(--mono); font-size: 0.66rem; font-weight: 700; letter-spacing: 0.3px; border-radius: 3px; padding: 1px 6px; text-decoration: none;
  color: var(--bernstein); background: var(--bernstein-hell); border: 1px solid var(--bernstein-rand); }
.ts-link:hover, .ts-link:focus-visible { background: var(--bernstein); color: var(--weiss); }
'''
BEREICHE = {'4': 'Mechanik', '5': 'Thermodynamik', '6': 'Wellen und Elektrizität'}


def uebersicht():
    """lernpfade.html: eine Kachel je fertigem Lernpfad, nach Lerngebiet."""
    bloecke = ''
    module = [importlib.import_module('lernpfad_' + p) for p in PFADE]
    for lg, bereich in BEREICHE.items():
        da = [m for m in module if m.SEITE['nr'][0] == lg]
        if not da:
            continue
        bloecke += f'\n<p class="lp-bereich"><span class="lp-lg">{lg}</span> {bereich}</p>\n<div class="lp-kacheln">'
        for m in da:
            S, teile = m.SEITE, sum(len(a['teile']) for a in m.AUFGABEN)
            tg = next(t for t in km.TEILGEBIETE if t['nr'] == S['nr'])
            bloecke += (f'\n  <div class="karte-lp">\n    <a href="{S["datei"]}" class="karte" aria-label="Lernpfad {S["nr"]} {S["titel"]}"></a>'
                        f'\n    <div class="lp-zeile"><span class="k-tit">{S["nr"]} {S["titel"]}</span><a href="{tg["seite"]}" class="ts-link" title="Themenseite {S["nr"]} {tg["titel"]}">{S["nr"]}</a></div>'
                        f'\n    <div class="lp-menge">{len(m.AUFGABEN)} Aufgaben mit {teile} Teilaufgaben</div>\n  </div>')
        bloecke += '\n</div>'
    return f'''<!DOCTYPE html>
<html lang="de-CH">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lernpfade — Physik begreifbar</title>
{SEO[0]}
{SEO[1]}
<link rel="stylesheet" href="schriften.css">
<link rel="stylesheet" href="style.css">
<!-- Diese Seite ist generiert: scripts/build-lernpfade.py aus scripts/lernpfade_liste.py. Nicht von Hand ändern. -->
<style>{STIL_UEBERSICHT}</style>
</head>
<body>
<div id="nav-root"></div>
<div class="page-wrap">
  <main class="content">
    <div class="page-titel">
      <div class="pt-bereich">ÜB · Nachschlagen</div>
      <h1 class="pt-h1">Lernpfade</h1>
      <p class="pt-untertitel">Ein Lernpfad ist die Aufgabensammlung zu einem Teilgebiet: Kernaufgaben, Vertiefung, Anwendungen und freiwilliger Zusatz. Zu jeder Aufgabe gibt es das Resultat und den ganzen Lösungsweg. Du wählst Niveau und Reihenfolge und kannst die Auswahl als Aufgabenblatt drucken.</p>
    </div>
{bloecke}

  </main>
</div>
{FUSS[0]}
{FUSS[1]}
<script src="nav.js"></script>
<script>buildNav({{ id: 'lernpfade' }});</script>
</body>
</html>
'''


def zwischen(s, marken):
    m = re.search(re.escape(marken[0]) + r'.*?' + re.escape(marken[1]), s, re.S)
    return m.group(0) if m else None


def main(argv):
    fremd = [x for i, x in enumerate(argv) if x not in ('--nur', '--check') and argv[i - 1:i] != ['--nur']]
    if fremd or argv[-1:] == ['--nur']:
        print('Unbekannt oder unvollständig:', *(fremd or ['--nur KÜRZEL']), '— erlaubt:', '--nur KÜRZEL,', '--check')
        return 2
    veraltet = False
    auftraege = [(m.SEITE['datei'], lambda m=m: seite(m)) for m in (
        importlib.import_module('lernpfad_' + p) for p in ([argv[argv.index('--nur') + 1]] if '--nur' in argv else PFADE))]
    if '--nur' not in argv:
        auftraege.append(('lernpfade.html', uebersicht))
    for datei, bauen in auftraege:
        ziel = os.path.join(ROOT, datei)
        neu = bauen()
        if fehler:
            print('FEHLER in den Lernpfaden:', *dict.fromkeys(fehler), sep='\n  ')
            return 2
        alt = open(ziel, encoding='utf-8').read() if os.path.isfile(ziel) else ''
        for marken in (SEO, FUSS):                               # gehören build-seo.py
            behalten = zwischen(alt, marken)
            if behalten:
                neu = neu.replace(zwischen(neu, marken), behalten)
        if neu == alt:
            print(f"{datei} aktuell.")
        elif '--check' in argv:
            veraltet = True
            print(f"{datei} VERALTET — python3 scripts/build-lernpfade.py")
        else:
            os.makedirs(os.path.dirname(ziel), exist_ok=True)
            open(ziel, 'w', encoding='utf-8').write(neu)
            print(f"{datei} geschrieben.")
    return 1 if veraltet else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
