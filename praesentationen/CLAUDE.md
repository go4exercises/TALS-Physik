# CLAUDE.md — praesentationen/

Lädt nur, wenn Claude an Dateien in `praesentationen/` arbeitet. Aufbau, Eintragen und Prüfen stehen in
`HOWTO-praesentationen.md`; der Ablauf für eine neue Datei im Skill `/einbau`. Hier: die einzelnen
Präsentationen. Die Regeln der Wurzel-`CLAUDE.md` gelten weiter; bei Widerspruch gilt STYLEGUIDE.md.

Alle sind extern gebaut und mit wenig Eingriff übernommen. Sie haben ihr eigenes Aussehen, kein `style.css`,
kein `nav.js`, und öffnen sich in einem neuen Fenster (Kachel in `praesentationen.html`, Baustein
«📽 Präsentation:» auf der Themenseite, beide mit `target="_blank"`). Selbsttest für alle:
`scripts/verify_praesentationen.js` (sucht den Foliensatz unter `#deck`).

- `praesentationen/kinematik.html` — «Kinematik in bewegten Bildern» (4.1, seit 30.11.2026, Vorlage
  `Kinematik_Praesentation_v6.html`, die erste Physik-Präsentation; sie hat die Rubrik freigeschaltet). 25 Folien:
  Titel mit Kacheln (Sprung auf Folie 2, 8, 18, 25 und 6), gleichförmige Bewegung (Arbeitsweg, Momentangeschwindigkeit,
  Kreuzen und Überholen, Fluss), beschleunigte Bewegung (Galilei, Beschleunigung im Alltag, Ort-Zeit-Gesetz aus der
  Fläche, drei Diagramme, Geschwindigkeit-Weg-Gesetz, Anhalteweg, Scheitel und Schnittpunkt), Fall und Wurf
  (Reaktionstest, senkrechter, horizontaler, schiefer Wurf), sieben typische Aufgaben mit Lösung Schritt für Schritt,
  Übersicht. Jede Folie verweist im Titel auf ihren Abschnitt in 4.1 (relativ, `target="_blank"`); verlinkt aus 4.1
  `#zusammenfassung`. Alle Formeln schon im Original in MathJax, auch die SVG-Beschriftungen (`lab()`/`texAus()`).
  **Angepasst nur:** Google Fonts → `../schriften.css`; das eingebettete MathJax 3.2.2 (2.2 MB, mit Aufrufen an
  `cdn.jsdelivr.net`) → `../vendor/mathjax/tex-svg.js`; SEO- und FUSS-Marken, Footer im Folienrahmen (im Vollbild
  aus); `id="deck"` für den Selbsttest; «begreifbar.ch» in der Kopfzeile verlinkt auf https://physik.begreifbar.ch/;
  Rücklinks relativ statt absolut. **Auf Wunsch des Auftraggebers (30.11.2026):** Verweise auf das Buch «Formeln»
  (Seitenzahlen) → «Formelsammlung» ohne Seite, Kartennummern («Karte 1» …) gestrichen; «Tempo» → «Geschwindigkeit»
  (Stilregel 12); «Sie» → «du». Nach Hausregeln: Strichpunkt statt Komma zwischen Werten (Aufprall beim Aufschlag,
  Gesamtwege bei Galilei); Status beim senkrechten Wurf als Formel statt rohem «v_z» (alle 0.1 s neu gesetzt);
  Formeln in Flex-Containern (Legenden, Statuszeilen) in Fliesstext bzw. `<span>`, sonst fielen die Leerzeichen weg.
  **Bewusst belassen:** eigene Farben (Dunkelblau statt Bernstein) und Vektorfarben (\(v_x\) grün, \(v_z\) blau,
  \(\vec v\) rot, \(a\) orange; STYLEGUIDE verlangt \(v\) grün, \(a\) violett — Entscheid 30.11.2026); ⇒ innerhalb
  einer Lösungszeile; die Titel nennen «Animation 1» bis «Animation 4» von 4.1 als festen Text (stimmen mit
  `build-animationen.py` am 30.11.2026; bei neuer Nummerierung von Hand nachführen). Am Handy nicht lesbar.
  Selbsttest von aussen `scripts/verify_kinematik.js` im Pre-Flight: lädt die Seite in jsdom, stellt die rechnenden
  Szenen ein (Arbeitsweg, Kreuzen/Überholen, Fluss, Fläche, Anhalteweg, Scheitel/Einholen, Reaktionstest mit eigener
  Uhr, senkrechter Wurf, Aufschlag, schiefer Wurf) und vergleicht die Anzeigen mit Sollwerten aus python3 auf anderem
  Weg (Zeitschritt-Simulation, Halbierung, Abtasten); Gegenprobe mit \(g\) +1 %, Abdrift +1 % und Komma als
  Trennzeichen schlägt an. Werte in `setzeTeX`-Feldern erst nach einer Runde der Ereignisschleife lesen.
