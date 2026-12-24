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

## Im Haus gebaute Simulationen (seit 24.12.2026)

Sieben Simulationen, je eine für die Teilgebiete, die noch keine hatten. Form wie Schiefe Ebene und Bungee-Sprung
(Phasenkarte, Szene, gekoppelte Diagramme, Regler, 14 Verständnisfragen, «Worauf achten?»/«Erkenntnis» im Kopf),
dazu Szenarien und eine Vorhersage vor dem Start. Modell je in reinen Funktionen, Selbsttest von aussen
`scripts/verify_sim_<name>.js` im Pre-Flight. Alle Geräte- und Richtwerte sind Annahmen und auf der Seite so
bezeichnet. Kein `localStorage`, kein Leitprogramm verweist darauf.

- `anhalteweg.html` (4.1 `#theorie`) — Reaktionszeit gleichförmig, danach konstante Bremsbeschleunigung bis Stillstand
  oder Aufprall im Abstand \(d\) (\(v=\sqrt{v_0^2+2a\,\Delta s}\), Fallhöhen-Vergleich); Vergleichsfahrzeug B
  unterscheidet sich in genau einer Grösse. Fahrbahn-Richtwerte −8.0 / −5.0 / −2.5 m/s² wie in der Präsentation
  Kinematik, Eis −1.0 neu. Szenario «Ball im Quartier» ist das Lehrmittelbeispiel (K07); die Seite rechnet
  ungerundet (Bremsweg 12.06 m statt 12.0 m). Kurven entstehen erst beim Abspielen (Chip «Ganze Kurven vorab
  zeigen»), Kennwerte in einem `<details>` — damit die Vorhersage nicht verraten wird.
- `turmdrehkran.html` (4.4 `#auflager`) — starrer ebener Körper auf zwei Punktauflagern A/B, nur lotrechte Kräfte;
  Katzfahrt von 5 m bis zur Spitze oder bis zur Kippgrenze (\(F_A=0\)); Zustände `rueck`, `sicher`, `warn`, `kipp`;
  Drehpunkt A/B umschaltbar; Traglastkurve als reine Kipp-Hyperbel. Einheiten t, kN, kNm; linksdrehend positiv
  wie auf 4.4. **Bekannt:** \(F_A\) blau, \(F_B\) grün (auf 4.4 beide grün); Pfeile massstäblich, darum sind
  einige sehr kurz; Szenario «Zu viel Gegengewicht» startet ohne Gleichgewicht.
- `tauchfahrt.html` (4.5 `#schwimmen`) — U-Boot live gesteuert (`step(state, p, dt)`), Aufzeichnung der letzten
  120 s, Zurückspulen mit Neuansatz. Rumpf als Quader gerechnet, Tiefe \(h\) = Rumpfunterseite; Ballast als Masse.
  Weiterführend: \(F_W=\tfrac12 c_w\rho A v^2\), an der Oberfläche lineare Wellendämpfung. **Bekannt:** \(F_A\)
  petrol, \(F_G\) Bernstein (Animation 5 in 4.5: rot/grün); \(F_\text{res}\), \(F_W\), \(F_N\) 10-fach vergrössert;
  Druckpfeile: gemeinsamer Anteil gestaucht, nur der Zuwachs massstäblich (steht auf der Seite).
- `temperaturausgleich.html` (5.1 `#teilchen`, 5.2 `#definition`) — echte 2D-Teilchensimulation (harte Scheiben,
  Raster-Stosssuche, eigener Zufallsgenerator mit Seed; nm, ps, u). Trennwand = 20 Wandteilchen an Federn:
  isolierend starr, wärmeleitend schwingend, entfernt. **Der Wandstoss wird auf den Berührzeitpunkt
  zurückgerechnet — ohne das pumpt die Wand Energie zum leichteren Gas (nachgemessen, nicht vereinfachen).**
  In 2D \(\bar E_\text{kin}=k_BT\) (auf der Seite «proportional»). Schwankungen sind gross (±45 K bei je 200
  Teilchen) und Thema von Frage 9; «Gleichgewicht» rastet ein, sobald der geglättete Unterschied unter der halben
  natürlichen Schwankung liegt.
- `eis-im-getraenk.html` (5.2 `#heizkurve`) — `endzustand(p)` mit Fallunterscheidung (alles schmilzt / Resteis /
  Wasser friert an [weiterführend] / Metall) und `model(p)` (Enthalpien, Wärmestrom ∝ Würfeloberfläche ·
  Temperaturunterschied). Stoffwerte wie 5.2 (4182, 2100, 334 kJ/kg, Eisen 450). Schmelzwasser bleibt bis zum Ende
  des Schmelzens beim Eis (ergibt die prüfungsübliche Knick-Darstellung, Endzustand unabhängig davon).
  **Bekannt:** Phase 1 dauert nur rund 1 % der Zeitachse; bei viel Eis liegt der Stapel am Boden auf.
- `wetterballon.html` (5.3 `#gasgesetz`) — `atmosphaere(h, b)` (Standardatmosphäre schichtweise, setzt an den
  Bodenwerten an; \(g_0=9.80665\), \(R=287.053\) wie in der Norm) und `model(p)`: Gasdruck = Luftdruck,
  Gastemperatur = Lufttemperatur, konstante Steiggeschwindigkeit, Platzen bei \(V=\pi/6\cdot d^3\). \(p\)-\(V\)-Diagramm
  mit drei Ansichten (Standard «Ausschnitt»). **Bekannt:** geopotentielle Höhe; Tropopause fest auf 11 km.
- `wellenwanne.html` (6.1 `#wellengleichung`, 6.1a `#superposition`) — Blick von oben, Canvas 300 × 200 hochskaliert,
  SVG-Griffe (Sonde, Massband, Schnittlinie). Vier Reiter: eine Quelle, gerade Front, zwei Quellen, Spalt
  (weiterführend, Huygens mit Fresnel-Gewicht). Feld analytisch, vor der Front exakt null, \(A\sim1/\sqrt r\).
  \(c\) = 15/20/30 cm/s als Richtwerte, ohne Dispersion, Ränder schlucken. Bild hinter dem Spalt aufgehellt
  (steht unter dem Bild). Der Test gibt jsdom eine eigene `VirtualConsole` (kein Canvas in jsdom).
