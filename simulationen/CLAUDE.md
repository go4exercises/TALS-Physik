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
`scripts/verify_sim_<name>.js` im Pre-Flight. Kein `localStorage`, kein Leitprogramm verweist darauf.

**Richtwerte sind belegt** (check-quali vom 24.12.2026, Entscheid des Auftraggebers: Richtwerte müssen verlässlich
sein): Jede Seite trägt unter den Kennwerten einen aufklappbaren Block «Quellen der Richtwerte» mit Herausgeber,
Titel und Jahr; verlinkt sind nur Adressen, die geöffnet wurden und stabil sind. «Richtwert» heisst nur, was dort
belegt ist; freie Festlegungen (Reglerbereiche, Schwerpunktlagen, Pumpleistung, Würfelmasse …) heissen
**«Modellwahl»**. Wer einen Wert ändert, führt Quellenblock, abhängige Zahlen in den Antworten und den Selbsttest
nach (die Selbsttests prüfen die belegten Werte mit).

- `anhalteweg.html` (4.1 `#theorie`) — Reaktionszeit gleichförmig, danach konstante Bremsbeschleunigung bis Stillstand
  oder Aufprall im Abstand \(d\) (\(v=\sqrt{v_0^2+2a\,\Delta s}\), Fallhöhen-Vergleich); Vergleichsfahrzeug B
  unterscheidet sich in genau einer Grösse. Fahrbahnwerte −9.8 / −7.4 m/s² (BFU-Faktenblatt Anhaltewege 2022,
  Reibungszahl 1.00 / 0.75), −3.3 (TCS-Winterreifentest 2026), −1.0 (Eis, Reibungszahl rund 0.1; schwächste Quelle);
  Reaktionszeit 1.0 s (ADAC 0.8 bis 1.2 s; BFU rechnet mit 2 s). **Weicht bewusst ab** von Lehrmittel K07 und
  `praesentationen/kinematik.html` (−8.0 / −5.0 / −2.5: vorsichtigere Rechenwerte) — der Quellenblock sagt es,
  die Präsentation bleibt unverändert. Szenario «Ball im Quartier»: Bremsweg 9.84 m, Anhalteweg 23.73 m. Kurven
  entstehen erst beim Abspielen, Kennwerte in einem `<details>`, die Wegachse im \(v(s)\)-Diagramm (`sAchse()`)
  reicht bis zum Ende nur knapp hinter das Hindernis — alles, damit die Vorhersage nicht verraten wird.
- `turmdrehkran.html` (4.4 `#auflager`) — starrer ebener Körper auf zwei Punktauflagern A/B, nur lotrechte Kräfte;
  Katzfahrt von 5 m bis zur Spitze oder bis zur Kippgrenze (\(F_A=0\)); Zustände `rueck`, `sicher`, `warn`, `kipp`;
  Drehpunkt A/B umschaltbar. Krandaten nach Datenblatt **Potain MDT 98** (Manitowoc, EN 14439 C25-D25, 2009;
  Konstanten `AUSLEGER`, `GEGENBALLAST`, `SPITZENLAST`, `HERSTELLER`): Ausleger 25 bis 55 m in 5-m-Schritten,
  Gegengewicht 14.1 t, Stützweite 4.5 m, Katze mit Haken 0.55 t, Katzfahrt 79 m/min; Modellwahl sind
  Schwerpunktlagen, Turmmasse 16 t, `xMin` 5 m. Sicherheitsfaktor als **Lastfaktor** nach ISO 4304 Fall I
  (\(S=m_\text{Kipp}/m_L\), Kran muss mit 1.5-facher Last stehen). Die Traglastkurve ist eine reine Kippgrenze
  (rund 3-mal über der Herstellerkurve, die gepunktet mitläuft, solange der Aufbau dem Datenblatt entspricht,
  `wieDatenblatt`) — die Seite sagt das an vier Stellen. Szenarien «Baukran 2.15 t», «Höchstlast 6 t», «Ohne
  Gegengewicht», «Zu viel Gegengewicht» (20 t, startet ohne Gleichgewicht). **Bekannt:** \(F_A\) blau, \(F_B\)
  grün (auf 4.4 beide grün; Glossar begründet es); Pfeile massstäblich, darum einige sehr kurz.
- `tauchfahrt.html` (4.5 `#schwimmen`) — U-Boot live gesteuert (`step(state, p, dt)`), Aufzeichnung der letzten
  120 s, Zurückspulen mit Neuansatz, Tempo bis 8×. Boot nach dem Forschungstauchboot **JAGO** (GEOMAR: 3000 kg,
  720 l Tauchtanks, 400 m), Voreinstellung Bielersee 74 m (BAFU 2016), Meerwasser 1025 kg/m³ wie 4.5. Modellwahl:
  Quader 3.0 × 1.0 × 1.12 m (\(V\) = 3.36 m³), Pumpe 36 l/s, Wellendämpfung 7500 kg/s, \(c_w\) = 1.2 (Vergleich:
  quer angeströmte Platte 1.28, NASA). Tiefe \(h\) = Rumpfunterseite; Ballast als Masse. Weiterführend:
  \(F_W=\tfrac12 c_w\rho A v^2\). **Bekannt:** \(F_A\) petrol, \(F_G\) Bernstein (Animation 5 in 4.5: rot/grün;
  die Legende sagt es); \(F_\text{res}\), \(F_W\), \(F_N\) 10-fach vergrössert; Druckpfeile: gemeinsamer Anteil
  gestaucht, nur der Zuwachs massstäblich (10 kPa ≙ 10 px).
- `temperaturausgleich.html` (5.1 `#teilchen`, 5.2 `#definition`) — echte 2D-Teilchensimulation (harte Scheiben,
  Raster-Stosssuche, eigener Zufallsgenerator mit Seed; nm, ps, u). Konstanten nach BIPM/CODATA 2022 und
  IUPAC/CIAAW 2024; Scheibenradien (He 0.13, Ne 0.14, Ar 0.17 nm) sind Modellwahl. Trennwand = 20 Wandteilchen an
  Federn (schwingen nur quer, speichern je \(k_BT\)): isolierend starr, wärmeleitend schwingend, entfernt.
  **Der Wandstoss wird auf den Berührzeitpunkt zurückgerechnet — ohne das pumpt die Wand Energie zum leichteren
  Gas (nachgemessen, nicht vereinfachen).** In 2D \(\bar E_\text{kin}=k_BT\) (auf der Seite «proportional»).
  Schwankungen sind gross (±45 K bei je 200 Teilchen; Frage 9 rechnet die \(1/\sqrt N\)-Regel vor), der Wärmepfeil
  zeigt deshalb zeitweise zurück (Fragen 4 und 8); «Wärmestrom von 1 nach 2» zählt positiv von Kammer 1 nach 2.
- `eis-im-getraenk.html` (5.2 `#heizkurve`) — `endzustand(p)` mit Fallunterscheidung (alles schmilzt / Resteis /
  Wasser friert an [weiterführend] / Metall) und `model(p)` (Enthalpien, Wärmestrom ∝ Würfeloberfläche ·
  Temperaturunterschied). Stoffwerte wie 5.2 (4182, 2100, 334 kJ/kg; belegt an NIST und Tabellenwerk), Metall =
  **Edelstahl** 500 J/(kg·K), 7900 kg/m³ (Datenblatt 1.4301, Formelsammlung A.4 «Chromnickelstahl»), −18 °C nach
  Hygieneverordnung EDI. Modellwahl: Wärmeübergang 500 W/(m²·K) (im Bereich freier Konvektion nach Incropera),
  Umgebung 0.3 W/K, Würfel 15 g. Schmelzwasser bleibt bis zum Ende des Schmelzens beim Eis (Rechenmodell, steht in
  der Phasenkarte). Zeitraster am Anfang fein (`MODELL.NA`), Phase 1 beim Abspielen gedehnt (`sim.t1`); `lage()`
  rechnet schwimmend oder aufliegend — aufliegend steigt der Spiegel beim Schmelzen (Frage 9).
- `wetterballon.html` (5.3 `#gasgesetz`) — `atmosphaere(h, b)` und `model(p)`: Stratosphäre nach U.S. Standard
  Atmosphere 1976 (\(g_0=9.80665\), \(R=287.053\)), Troposphäre gleichmässig von der Bodentemperatur auf 216.65 K
  in 11 km (`tropoGradient(b)`; mit Normwerten genau −6.5 K/km). Gasdruck = Luftdruck, Gastemperatur =
  Lufttemperatur, konstante Steiggeschwindigkeit, Platzen bei \(V=\pi/6\cdot d^3\). Voreinstellung = Totex 800 g
  (Platzdurchmesser 7.0 m, 2 m³, 5 m/s; Kaymont, NWS), Payerne 491 m (MeteoSchweiz: zweimal täglich). Modellwahl:
  Landung mit 5 m/s. \(p\)-\(V\)-Diagramm mit drei Ansichten (Standard «Ausschnitt»). **Bekannt:** Höhe ist die
  geopotentielle (auf der Seite benannt: Everest +12 m, 30 km +0.14 km); Tropopause fest auf 11 km.
- `wellenwanne.html` (6.1 `#wellengleichung`, 6.1a `#superposition`) — Blick von oben, Canvas 300 × 200 hochskaliert,
  SVG-Griffe (Sonde, Massband, Schnittlinie). Vier Reiter: eine Quelle, gerade Front, zwei Quellen, Spalt
  (weiterführend, Huygens mit Fresnel-Gewicht). Feld analytisch, vor der Front exakt null, \(A\sim1/\sqrt r\).
  \(c\) = 18/22/25 cm/s bei etwa 3/5/7 mm, nachgerechnet mit der vollen Dispersionsbeziehung (Schwere und
  Oberflächenspannung, \(\sigma\) nach IAPWS; bei 5 mm fast dispersionsfrei), im Modell je Tiefe fest — die Seite
  nennt die Abweichung einer echten Wanne. Wanne 60 × 40 cm und 2 bis 10 Hz sind Modellwahl. Urteil an der Sonde ab
  0.05 λ; Stoppuhr mit Viertelperioden-Fenster; Erregerkurve in \(y(t)\) zuschaltbar. Bild hinter dem Spalt
  aufgehellt (steht unter dem Bild). Der Test gibt jsdom eine eigene `VirtualConsole` (kein Canvas in jsdom).

## Die elf 3D-Simulationen (seit 26.12.2026)

`mechanik-3d`, `waerme-3d`, `wellen-3d`, `strom-3d`, `motoren-generatoren-3d`, `ladungen-trennen-3d`,
`wirkungen-des-stroms-3d`, `gefahren-und-schutz-3d`, `verbrennungsmotor-3d`, `waermepumpe-3d`, `stromnetz-3d` —
extern gebaut (Reihe «BM2 Physik 3D» des Auftraggebers), eigenes Aussehen ohne `style.css`/`nav.js`, öffnen in neuem
Fenster. Zusammen 46 Modelle auf acht Rahmen-Seiten, dazu drei Einzelseiten, verlinkt aus `p4-1` bis `p6-2`.

- **Nie die fertige Seite von Hand ändern.** Der Quelltext ist minifiziert und enthält three.js r160 (MIT,
  `vendor/three/LICENSE`). Änderungen gehen als Eintrag in `scripts/sim3d/patch_<name>.py`, gebaut wird mit
  `scripts/sim3d/bauen.py ORDNER [name]` aus den Originalen (die liegen beim Auftraggeber, nicht im Repo). Danach
  `build-seo.py`, `build-suchindex.py`, `verify_sim_3d.js`.
- **Home-Knopf** (seit 01.01.2027): `a.heim` als Erstes in der Kopfzeile, `../heim.css` eingebunden. `bauen.py` setzt ihn beim Bau;
  in die bestehenden Seiten kam er mit `python3 scripts/sim3d/bauen.py --heim` (braucht die Originale nicht, ändert sonst nichts).
  Im Virtuellen Elektrolabor steht er vor der Marke «Messübung».
- **Beim Einbau geändert:** Schriften lokal, SEO- und FUSS-Marken, Link «Theorie: …» im Kopf (folgt dem Modell),
  Rücklinks über der Fusszeile, Verweise zwischen den Dateien als Links, Liter klein, «Reihenschaltung»,
  \(E_\text{zu}\), \(F_\text{z}\); dazu die fachlichen Korrekturen in den `patch_*.py`. In `wellen-3d` standen
  geschützte Leerzeichen im Shader-Code, die Wellenbilder fehlten im Original ganz.
- **Ausnahmen (Aussehen der Datei):** Formeln sind fertig gesetzte SVG statt MathJax, Blau statt Bernstein, eigene
  Vektorfarben, Kopf und Bedienung wie im Original.
- **Aufbau der Rahmen-Seiten:** Hash wie `#wurf` öffnet ein Modell; mit `?t` steht die Schleife still und `window.__t`
  (`waehle`, `schritt`, `setze`, `bild`, `m`) steuert die Seite — davon lebt `scripts/verify_sim_3d.js` (WebGL-Attrappe
  in jsdom, jede Seite ein Prozess, rund 15 s). `__t` darum nicht entfernen.
- **Bekannt:** `waermepumpe-3d` rechnet den Höchstwert der Leistungszahl mit den Kältemitteltemperaturen (6.3 bei
  0/35 °C), `waerme-3d` und 5.2 mit Luft und Heizwasser (8.8). Der reale Wert ist auf beiden Seiten 4.4, die Seite
  erklärt den Unterschied. Helium: 1007 m/s bei 20 °C, 6.1 nennt 980 m/s (steht in den Annahmen). Strompreis 30 Rappen/kWh in
  `wirkungen-des-stroms-3d`, 6.2 rechnet mit 21 und 25 Rappen (steht ebenfalls in den Annahmen).
- **Kennzahlen `stromnetz-3d`:** am 26.12.2026 einzeln an Quellen geprüft (Liste «Quellen» auf der Seite). Sekundär- und
  Tertiärregelung sind Richtwerte, Swissgrid kennt keine fixen Mengen; die 400 MW stehen auch im Regler der Simulation.
