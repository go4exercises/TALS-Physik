# Simulationen — Details

Aus der Wurzel-`CLAUDE.md` ausgelagert (11.10.2026, /doctor): Claude Code lädt diese Datei, sobald in diesem
Ordner gearbeitet wird. Die Regeln der Wurzel-`CLAUDE.md` gelten weiter; bei Widerspruch gilt STYLEGUIDE.md.

- `simulationen/bungee-sprung.html` — Simulation Bungee-Jumping (4.2/4.3, seit 11.10.2026): **Fassung des
  Auftraggebers**, freigegeben — Texte, Aufbau (kompakte Vollbildansicht), Phasen, Momentanwerte \(s(t)=s(\ldots\;\text{s})=\ldots\)
  in den Farben der Pfeile und die 14 Fragen bleiben **wörtlich**. Angepasst nur, was Hausregeln verlangen: Schriften und
  MathJax lokal, Menü/Suche/Fusszeile/SEO-Marken (eigene Stile per `:where(.wrap)` gegen style.css geschützt), Dezimalpunkt,
  Bernstein und Vektorfarben nach STYLEGUIDE, \(D\) statt \(k\), \(F_G\), \(F_{\mathrm{res}}\), «Zeitregler», Strichpunkte;
  dazu \(E_\text{diss}\)-Kurve, \(T\) als kleine Schwingungen, Latexwerte als Annahme (Kockelman/Hubbard nur Vorbild),
  «Worauf achten?»/«Erkenntnis» im Kopf. **Bekannt und vom Auftraggeber so gewollt:** Bei 360 px läuft die Seite über
  (render-check meldet es). Dämpfung voreingestellt 15 kg/s. Selbsttest von aussen über `scripts/verify_bungee.js` im
  Pre-Flight (exportiert `simulate`, `elasticForce`, `fnum`; s_max, v_max gegen die Energiebilanz, E_tot erhalten,
  Gent-Eichung, E_diss monoton, Seil drückt nie). Verweise: 4.2 `#grundgesetz`, 4.3 `#elastisch`; kein Leitprogramm.
- `simulationen/schiefe-ebene.html` — Simulation Schiefe Ebene (4.2/4.3, seit 15.10.2026): **Fassung des Auftraggebers**,
  **ohne inhaltliche Anpassung** eingebunden — Texte, Aufbau, Modell (Haften bis \(\tan\alpha>\mu_H\), Rampe, Horizontale mit
  Gleitreibung, idealer Übergang), Phasen und die 15 Fragen bleiben **wörtlich**. Angepasst nur Konventionen: Schriften und
  MathJax lokal, Menü/Suche/Fusszeile/SEO-Marken (globale Stile per `:where(.wrap)` gegen style.css geschützt), Dezimalpunkt,
  Bernstein als Akzent, Vektorfarben wie Animation 5 in 4.2 (\(F_G\) Bernstein, \(F_N\) Blau, \(F_R\) Rot, Komponenten Violett,
  \(v\) Grün, \(a\) Violett, \(F_\text{res}\) Orange), \(F_G\) statt \(F_g\), `fmt` → `fnum` (kollidierte mit `const fmt` aus
  `physiklib.js`), Zeile «Themenseiten» im Kopf. Keine 👁/💡-Hinweise (wären neuer Inhalt). Selbsttest von aussen über
  `scripts/verify_schiefe_ebene.js` im Pre-Flight (exportiert `model`, `fnum`; Losrutschen, Beschleunigungen, Bremsweg,
  \(E_\text{mech}+E_\text{diss}=E_0\), Reibungsarbeit). Verweise: 4.2 `#schiefe-ebene`, 4.3 `#erhaltung`; kein Leitprogramm.
  **Bekannt, nicht geändert:** Das Symbol \(F_\mathrm{H}\) steht hier für die Haftreibung (Phase «Haften»), in 4.2 für die
  Hangabtriebskraft; die Höhenmarke «h = … m» wird abgeschnitten, sobald die Kamera der Bewegung folgt.
- `simulationen/virtuelles-elektrolabor.html` — Virtuelles Elektrolabor (6.2, seit 01.11.2026): Messübung an Laborposten
  (Ohmmeter, Voltmeter, Netzgerät; Einzel-, Reihen-, Parallel- und gemischte Schaltungen, Spannungsteiler, Kennlinien,
  Arbeitsblatt mit Protokoll). **Bewusste Ausnahme vom Simulationsrahmen**, nach dem Vorbild des Parabeltrainers in Mathe
  (`werkzeuge/parabeltrainer.html`): extern gebaut und auf Wunsch des Auftraggebers fast unverändert übernommen, mit eigenem
  `<style>` (samt Dunkelmodus), ohne `nav.js` und `style.css`. Er **öffnet in einem neuen Fenster**: Kachel in
  `simulationen.html` (unter `lg6`) und Baustein in 6.2 `#messen` mit `target="_blank"`. Angepasst nur der Rahmen:
  HTML-Gerüst (Kopf aus dem Export aufgelöst, `<title>` und Stile in den `<head>`), `../schriften.css` statt Google Fonts
  (Saira Condensed und IBM Plex Sans → Source Sans 3, IBM Plex Mono → JetBrains Mono), SEO- und FUSS-Marken samt
  `.site-footer`-Regel im `<style>`. Speichert Bauteilsatz und Eingaben (keinen Namen; die Zeile «Name» im Protokoll bleibt leer) unter `velab-messuebung-v1` im
  `localStorage` — in `rechtliches.html` genannt. Der Pre-Flight zählt IDs nur ausserhalb von `<script>`, weil die Seite
  ihr Markup aus JS-Vorlagen baut. Selbsttest von aussen über `scripts/verify_elektrolabor.js` im Pre-Flight (rund 15 s;
  `--gross` misst alle 899 Bauteilsätze): Toleranzen aller Sätze, `solveMNA` gegen Formeln und Knotenregel,
  Strombegrenzung, Multimeter (Bereiche, OL, Polung, falsche Buchse, Ohmmeter unter Spannung, Sicherung), NTC und
  Lampenmodell gegen python3, alle Musterlösungen gegen eigene Rechnung, jeder prüfbare Messwert an seinem Posten
  gemessen, übernommen und von «Messwerte prüfen» als plausibel bewertet, Protokoll und DOM ohne NaN, Komma, doppelte IDs.
  `tick()` treibt der Test mit eigener Uhr, `Math.random` steht fest. «Messwerte prüfen» ruft er absichtlich mit offenen
  Verbindungen und herausgedrehter Lampe auf: `staticSolve` rechnet die Sollwerte seit dem 01.11.2026 mit geschlossenen
  Verbindungen und allen Lampen (`lampOut` alle `false` in der Kopie; `ST.open` wird wie `ST.am` kurz zurückgesetzt, weil die Brücken den globalen Zustand lesen); vorher galten richtige Werte als «?», solange nach der
  Strommessung eine Verbindung offen blieb. **Auf Wunsch des Auftraggebers (01.11.2026) geändert:** Serienzeile
  «R3 = 1 kΩ + 220 kΩ» auf Posten 1a mit eigenen Feld-IDs `1a.R3s.p`/`.m` (teilte sie vorher mit der Bausteinzeile
  «3 kΩ»); «Reihenschaltung» statt «Serieschaltung» in Titeln und Überschriften («in Serie» bleibt, wie auf 6.2);
  «Strom ★ (im Labor: Demo an Posten 5)» statt «Strom ★ an Posten 5»; Namensfeld entfernt, nichts Persönliches im Speicher.
