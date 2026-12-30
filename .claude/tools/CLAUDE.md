# CLAUDE.md — `.claude/tools/`

Browser-Werkzeuge (echtes Chromium über Playwright). Aus der Wurzel-`CLAUDE.md` hierher
ausgelagert. Alle vom Repo-Root aufrufen.

- `.claude/tools/pruef-mathjax.mjs` — lädt eine **ausgelieferte** Seite im Browser,
  zählt die gesetzten Ausdrücke und meldet jede fehlgeschlagene Anfrage. Das sieht
  der Pre-Flight strukturell nicht: `verify_mathjax.js` setzt mit `mathjax-full`
  aus `node_modules` und schaut nie in `vendor/`. MathJax lädt TeX-Erweiterungen
  erst **bei Bedarf** nach — fehlt eine, bleibt die **komplette Seite** ohne
  Formelsatz, ohne Fehlermeldung im Bild. Darum liegt der ganze Ordner
  `vendor/mathjax/input/tex/extensions/` im Repo (34 Dateien, 340 kB, nur bei
  Bedarf geladen; `all-packages.js` fehlt bewusst — der Autoload fordert es nie an).
  Nachgemessen: ohne `color.js` rendert eine Seite mit einem einzigen `\textcolor`
  **0 von 162** Ausdrücken.
- `.claude/tools/pruef-clip.mjs` — dasselbe für einen einzelnen Clip, dazu die
  Geometrie: Es springt in einzelne Sekunden, misst die sichtbaren Zeilen und
  meldet Überlappungen sowie alles, was über die Bühne hinausragt. Gemessen wird
  seit dem 07.09.2026 der **Inhalt**, nicht der Container — eine Formelzeile
  trägt `white-space:nowrap`, läuft über ihren 1140 px breiten Container hinaus
  und wurde vorher nicht bemerkt. Zeitmarken dicht setzen (alle 2 bis 4 s), sonst
  trifft man den Zustand nicht, in dem sich etwas berührt. Bilder landen in `$SP`;
  ohne die Variable im Arbeitsverzeichnis (`szene-*.png` ist darum in
  `.gitignore`).
- `.claude/tools/render-check.mjs` — Render-Kontrolle bei 1280 und 360 px in echtem
  Chromium: meldet seitlichen Überlauf und Inhalte, die ein Vorfahr mit
  `overflow:hidden` unsichtbar abschneidet. Das kann der Pre-Flight nicht — jsdom
  hat kein Layout.
- `.claude/tools/scan-live.mjs` — sucht den **Malpunkt als Trennzeichen** in
  Wertanzeigen (STYLEGUIDE §2.1). Fährt jede Seite durch ihre Bedienzustände und
  liest Wertanzeigen **und** Canvas-`fillText` — Letzteres ist der Grund für das
  eigene Werkzeug: Animationsbeschriftungen stehen in keinem DOM-Knoten.
  `--alle` listet jede `·`-Zeile für die vollständige Sichtung. Exit 1 bei
  Verdachtsfällen. Nicht im Pre-Flight (braucht einen echten Browser).
- `.claude/tools/aufnahme-anim.mjs` — nimmt Zustände einer Animation als JPEG
  für Clips auf (Plan-JSON: Seite, Element, Aktionen per Klick, Reglerwert oder
  JS; doppelte Pixeldichte). Eine Animation mit eigenem Loop vorher anhalten
  (`…Loop.userPaused = true; …Loop.stop()`), sonst startet sie beim
  Hineinscrollen und das Bild zeigt einen anderen Zeitpunkt; kein
  `scrollIntoView` im Plan — das holt die Kopfzeile mit ins Bild. Knöpfe mit einer
  `js`-Aktion klicken (`document.querySelector(…).click()`) und jedes Bild ansehen:
  Am 03.10.2026 griffen Mausklicks nicht, und Bilder zeigten den falschen Zustand.
- `.claude/tools/build-bilder.mjs` — baut `favicon-32.png`, `apple-touch-icon.png`
  (aus `favicon.svg`) und `og-bild.png` (aus einer HTML-Vorlage im Skript) mit
  Playwright neu. Nur bei Bedarf laufen lassen: die PNGs sind versioniert und
  ändern sich nur, wenn Farbe, Wortlaut, Adresse oder Schrift der Vorlage
  angepasst werden. Wortlaut und Adresse gehören in die Vorlage, nicht ins Bild.
- `.claude/tools/build-sim-bilder.mjs` — nimmt die Vorschaubilder der Übersichten `simulationen.html`, `werkzeuge.html` und
  `praesentationen.html` auf (`<ordner>/bilder/<name>.jpg`, 480 × 270). Ohne Angabe alle, sonst die genannten Seiten
  oder Ordner; `--nach ORDNER` zum Ausprobieren, `--zufall N` für eine andere Aufgabe im Trainer (der Zufall ist fest,
  jeder Lauf gibt dasselbe Bild). Moment, Bühne und Ausschnitt je Seite stehen in der Tabelle `BILD`; bei
  Präsentationen wählt `folie('Stichwort')` die Folie über den Index. Jedes Bild ansehen. 3D-Seiten brauchen im
  Software-Renderer 5 bis 15 s, darum höchstens zwei Läufe nebeneinander. Fehlt ein Bild, meldet es der Pre-Flight.

Für Leitprogramme, Clips und Lernpfade (Gebrauch: `HOWTO-leitprogramme.md` §14/§15, `HOWTO-clips.md`; genauer Aufruf im
Dateikopf):

- `pruef-uebungen.mjs` — Zufallsübungen eines Leitprogramms mit vielen Fällen: richtige Eingabe gilt, gezielte Fehler
  bekommen ihre Meldung. Setzt keine Formeln.
- `pruef-formelsatz.mjs` — dieselben Übungstexte mit echtem MathJax: Satzfehler und stehen gebliebenes LaTeX.
- `pruef-leiste.mjs` — Aufgabenleisten der Simulationen: keine Aufgabe beim Erscheinen schon gelöst, Überspringen
  zählt als übersprungen. Ob eine Aufgabe lösbar ist, sieht es nicht.
- `pruef-fragen.mjs` — Fragen im Clip im echten Abspieler: jede erscheint genau einmal und an ihrer Stelle, auch nach
  Spulen, Neustart und langsamem Laden; der Fragekasten liegt in jedem Zustand in der Bühne und ist am Handy lesbar
  (K, K2; `--kasten` nur diese). Dieselbe Datei wie in Mathe.
- `pruef-lernpfad.mjs` — spielt einen Lernpfad bei 1280 und 360 px durch (Filter, Ordnung, Antippen, Knöpfe, Formelsatz, Breite) und
  rendert das Aufgabenblatt als PDF. Bilder und PDF ansehen. Gebrauch: `HOWTO-lernpfade.md` §5.
- `sprechzeiten.py` — wann in einem vertonten Clip gesprochen wird, je Szene (Python, braucht `numpy`, `soundfile`).
