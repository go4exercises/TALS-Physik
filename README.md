# Physik begreifbar

Interaktives Lehrmittel für das Fach **Physik** der Berufsmaturität Technik, Architektur, Life Sciences — 1:1 nach RLP-BM 2030.

**Online:** https://physik.begreifbar.ch

Schwesterprojekt zu [Mathe begreifbar](https://mathe.begreifbar.ch) (Repo [`tals-mathe`](https://github.com/go4exercises/tals-mathe)). Gleicher Aufbau, gleiche didaktische Konventionen, gleiches Werkzeug — angepasst an das Fach Physik.

## Inhalt

3 Lerngebiete, 10 Teilgebiete, 160 Lektionen — alle Pflicht-Inhalte nach RLP-BM 2030 Ziff. 7.5.4.1 (Gruppe 1: Technik, Architektur, Life Sciences), Fassung vom 13. Juni 2025, S. 85–88, in Kraft seit 1. März 2026. Der Kompetenzblock jeder Themenseite zitiert diesen Wortlaut 1:1; was dieses Haus daraus macht, steht in den Lernzielen darunter.

**Stand:** Alle 10 Teilgebiete vollständig ausgebaut (10/10 ✅). Jede Themenseite umfasst interaktive Canvas-Animationen, mindestens sechs Aufgaben (ab A1), Zusammenfassung mit Merksatz, Zusatzmaterial (Handout, Anki-Deck, Teste-dich-selbst, Aufgabenserie) sowie eine dreispaltige Sektion mit externen Ressourcen.

Davor steht die **Vorwissen-Reihe** (Themenkreis 0, kein RLP-Lerngebiet, 5 Seiten): 0.0 Alltagstour, 0.1 Rechnen und Schliessen, 0.2 Grössen, Einheiten und Messen, 0.3 Messen — Waagen, Dichte, Einheiten, 0.5 Die sieben SI-Basiseinheiten. Diese Seiten folgen dem 13-Punkte-Schema nur sinngemäss.

Neben den Themenseiten stehen drei Rubriken mit eigenen Seiten. Jede hat eine Übersicht mit Vorschaubildern, nach dem fachlichen Aufbau der Themenseiten geordnet:

- **Simulationen** (`simulationen/`, 22 Seiten, Übersicht `simulationen.html`): Anhalteweg (4.1), Bungee-Sprung und Schiefe Ebene (4.2, 4.3), Turmdrehkran (4.4), Tauchfahrt (4.5), Temperaturausgleich (5.1, 5.2), Eis im Getränk (5.2), Wetterballon (5.3), Wellenwanne (6.1, 6.1a), Virtuelles Elektrolabor (6.2), die Sonnenfinsternis vom 12. August 2026 und elf 3D-Simulationen (4.1 bis 6.2, extern gebaut, Bauweg in `scripts/sim3d/`).
- **Präsentationen** (`praesentationen/`, neun Foliensätze für den Beamer, Übersicht `praesentationen.html`): Kinematik, Kreisbewegungen, Dynamik, Energie, Statik, Fluidstatik, Thermodynamik, Schwingungen und Wellen, Elektrizität.
- **Werkzeuge** (`werkzeuge/`, 15 Trainer, Übersicht `werkzeuge.html`): der Einheitentrainer mit Freiem Üben, Lernmodus und Prüfungsmodus und Trainer mit Rückmeldung zu typischen Fehlern: Formeln umstellen (alle Lerngebiete), Bewegungsdiagramme (4.1), Fall und Wurf (4.1), Geschwindigkeitsvektoren (4.1), Freischneiden mit Kräfteplan (4.2, 4.4), Energiebilanzen (4.3), Drehmoment und Gleichgewicht (4.4), Druck und Auftrieb (4.5), Teilchenbilder und Temperatur (5.1), Temperaturverläufe (5.2), Ausdehnung und Gase (5.3), Wellenbilder (6.1), Schaltungen zusammenfassen (6.2, mit Kurzformel, Teilströmen und Messen) und «Was passiert, wenn …?» (Proportionalität, alle Lerngebiete). 

Anleitungen: `HOWTO-simulationen.md`, `HOWTO-praesentationen.md`, `HOWTO-werkzeuge.md`.

Zu jedem der zehn Teilgebiete gibt es einen **Lernpfad** (`lernpfade/`, Übersicht `lernpfade.html`): Übungsaufgaben in vier Stufen mit Resultat und Lösungsweg, zusammen 457 Aufgaben mit 1219 Teilaufgaben.

Die Vorwissenseiten sind zum **Nachschlagen** gebaut; wer denselben Stoff als Kurs durcharbeiten will, nimmt die beiden Vorwissen-Leitprogramme «Rechnen und Schliessen» und «Grössen, Messen, Druck». Kästen auf beiden Seiten verweisen aufeinander.

| Nr | Teilgebiet | Lektionen | Status |
|----|------------|----------:|--------|
| **4 — Mechanik** | | **100** | |
| 4.1 | Kinematik des Schwerpunkts | — | ✅ fertig |
| 4.2 | Dynamik | — | ✅ fertig |
| 4.3 | Energie | — | ✅ fertig |
| 4.4 | Statik von Festkörpern | — | ✅ fertig |
| 4.5 | Hydrostatik | — | ✅ fertig |
| **5 — Thermodynamik** | | **30** | |
| 5.1 | Temperatur | — | ✅ fertig |
| 5.2 | Wärme | — | ✅ fertig |
| 5.3 | Wärmeausdehnung | — | ✅ fertig |
| **6 — Einführung in andere Bereiche** | | **30** | |
| 6.1 | Wellen | — | ✅ fertig |
| 6.2 | Elektrizität | — | ✅ fertig |

## Aufbau einer Themenseite

Jede Themenseite der Lerngebiete 4 bis 6 folgt einem festen 13-Punkte-Master-Schema (siehe `STYLEGUIDE.md` §4); die Vorwissenseiten des Themenkreises 0 halten sich nur sinngemäss daran (kein Zusatzmaterial, keine externen Ressourcen):

1. Titel + RLP-Kompetenzen
2. Einstieg (konkretes Alltagsphänomen)
3. Grundbegriffe und Definitionen
4-9. Interaktive Animationen (5-10 pro Seite) mit eingebettetem Theorieteil
10. Aufgaben A1-A6 (zunehmend selbstständig; Ausnahmen in `STYLEGUIDE.md` §4.3)
11. Zusammenfassung mit Merksatz
12. Zusatzmaterial (Handout, Anki-Deck, Teste-dich-selbst, Aufgabenserie)
13. Externe Ressourcen — **dreispaltig**: 🎬 Videos · 🧪 Simulationen · 📝 Aufgaben

## Erklärclips

Zu jeder Themenseite der Lerngebiete 4 bis 6 und zum Vorwissen gehört eine
Reihe kurzer, vertonter Erklärclips; dazu erklärt zu **jeder Animation** der
Themen- und Vorwissenseiten ein eigener Clip, was sie zeigt — **205 Clips in
25 Reihen, zusammen 223:07 min** (89 zum Stoff, 116 zu je einer Animation). Ein Clip
baut einen einzigen Gedanken in rund einer Minute auf: animierte Zeilen auf
einer Bühne von 1920 × 1080, dazu eine gesprochene Tonspur.

Massstab für die Vollständigkeit einer Reihe sind die **RLP-Kompetenzen** der
zugehörigen Themenseite; alle 44 sind abgedeckt. Gefunden werden die Clips über
`clips.html` (nach Lerngebiet gruppiert) und am Fuss der jeweiligen
Themenseite, jeweils mit vollständigem Transkript — ohne das sähe weder eine
Suchmaschine noch die Volltextsuche etwas von ihnen.

Ein Clip wird nie beim Seitenaufruf geladen; sichtbar ist zuerst nur ein
Startknopf. Er liegt genau einmal auf der Platte und darf über das Feld
`lektion` auf mehreren Seiten stehen — elf Clips tun das.

```bash
python3 scripts/build-clip-ton.py <name>          # vertonen (Piper, offline)
python3 scripts/build-clips.py <name>             # Clip aus dem Drehbuch bauen
python3 scripts/build-clips-einbau.py --schreiben # in Seiten und Bibliothek eintragen
```

Gepflegt wird nur das Drehbuch `clips/<name>.json`; alles andere ist erzeugt.
Bauanleitung, Stolpersteine und die didaktische Prüfliste stehen in
`HOWTO-clips.md`.

## Leitprogramme

Vierzehn **Selbstlerneinheiten** zum eigenständigen Durcharbeiten, erreichbar über
`leitprogramme.html` — je RLP-Teilgebiet eines: Kinematik, Dynamik, Energie, Statik,
Hydrostatik, Temperatur, Wärme, Wärmeausdehnung und Gase, Wellen sowie Elektrizität (alle nach dem
Kapitelmuster, unten), dazu Rechnen und Schliessen, Vorwissen (Grössen, Messen,
Druck), Wärme im Experiment und der Übungstest Wärmelehre. Die meisten bestehen aus
Vortest, Lernschritten mit Clip, Simulation und Selbstkontrolle sowie einem Gesamttest;
der Fortschritt bleibt auf dem Gerät gespeichert. Sieben ältere Leitprogramme
(Schaltungen berechnen; Widerstand, Leistung, Energie; Gefahren und Schutzmassnahmen;
Wärmemenge und Wärmebilanz; Heizen, Dämmen, Umwandeln; Wärmeausdehnung; Ideale Gase)
sind in den neuen aufgegangen und stehen bis zur Löschung als veraltet im Netz.

«Wärme im Experiment» fällt aus der Reihe: Es geht nicht von der Formel aus,
sondern vom **Versuch**. Sieben einfache Schulexperimente zu Wärme und
Wärmekapazität, jedes mit Vorhersage, Clip, gerechneter Simulation und
Auswertung — vom Metallgeländer, das sich kälter anfühlt, bis zum Wasserballon
über der Kerzenflamme.

«Schaltungen berechnen» (seit dem 6. Oktober 2026 veraltet) war das erste ausserhalb der Thermodynamik: Es führt in
sechs Schritten von der Knoten- und Maschenregel über Reihenschaltung und
Spannungsteiler zur Parallelschaltung und zu gemischten Netzen, die von innen
nach aussen zusammengefasst werden — und endet bei der Frage, warum in Reihe die
40-Watt-Lampe heller leuchtet als die 60-Watt-Lampe.

«Elektrizität» ist das erste nach dem **Kapitelmuster**: Es deckt das ganze
Teilgebiet 6.2 in fünf Kapiteln ab, und jedes Kapitel läuft gleich — ein Clip zum
Zuschauen, eine Simulation, die ihre Aufgaben selbst stellt und ✓ zeigt, ein Clip,
der anhält und fragt, Übungen mit sofortiger Rückmeldung zu typischen Fehlern und
Aufgaben auf Papier. Vor dem Gesamttest lassen sich alle Übungen gemischt wiederholen. Der Gesamttest kommt als PDF, mit einem Bewertungspaket, das
man selbst oder mit einer KI anwenden kann. Die Seite entsteht aus einem Bauskript
(`scripts/lp/elektrizitaet/`). Nach demselben Muster folgten die fünf der Mechanik
(4.1 bis 4.5), die drei der Thermodynamik (5.1 bis 5.3) und Wellen (6.1), jedes mit eigenen
Clips und eigenem Bauskript unter `scripts/lp/`.

Der «Übungstest Wärmelehre» ist der Sonderfall unter ihnen: Seine Gliederung
kommt nicht aus dem Stoff, sondern aus einem Prüfungsbogen. Fünfzehn Aufgaben,
je eine mit Aufgabentext, eigenem Erklärclip, Musterlösung und einem Kasten zum
typischen Fehler — und statt eines Kapiteltests am Schluss eine Selbstkontrolle,
die die eigenen Aufschriebe an vier Darstellungsregeln misst.

Anders als eine Themenseite behält ein Leitprogramm sein eigenes Layout — geerbt
werden nur Kopfleiste, Fuss und die Clip-Bühne. Vorgehen und Fallstricke:
`HOWTO-leitprogramme.md`, für eine Seite aus einem Prüfungs-PDF zusätzlich
`HOWTO-uebungspruefung.md`.

## Kompetenzmatrix

`kompetenzen.html` zeigt je Kompetenz des Rahmenlehrplans das passende Material, gegliedert in Lernen, Üben,
Automatisieren und Verknüpfen, dazu Prüfaufgaben in drei Stufen und eine Selbsteinschätzung, die im eigenen Browser
bleibt. Sie umfasst alle 44 Kompetenzen der Lerngebiete 4 bis 6. Gepflegt werden `scripts/kompetenzen_lg4.py`,
`_lg5.py` und `_lg6.py`, gebaut wird mit `python3 scripts/build-kompetenzen.py`.

Mit `kompetenzen.html#tg-4-3` öffnet sich nur ein Teilgebiet; so verweisen die Themenseiten und Leitprogramme darauf
(«Meinen Stand einschätzen»). Dieselben vier Gruppen gliedern die Startseite, der Link zur Matrix steht dort neben dem Titel. Die Spalte «Üben» führt zu den
Lernpfaden (Feld `lernpfad`).

## Lernpfade

Ein Lernpfad je Teilgebiet, in den Stufen Kern, Vertiefung, Anwendung und Zusatz:

| Lernpfad | Aufgaben | Teilaufgaben | Daten |
|----------|---------:|-------------:|-------|
| `lernpfade/kinematik.html` (4.1) | 56 | 143 | `scripts/lernpfad_p4_1.py` |
| `lernpfade/dynamik.html` (4.2) | 70 | 207 | `scripts/lernpfad_p4_2.py` |
| `lernpfade/energie.html` (4.3) | 56 | 155 | `scripts/lernpfad_p4_3.py` |
| `lernpfade/statik.html` (4.4) | 37 | 95 | `scripts/lernpfad_p4_4.py` |
| `lernpfade/hydrostatik.html` (4.5) | 46 | 126 | `scripts/lernpfad_p4_5.py` |
| `lernpfade/temperatur.html` (5.1) | 25 | 65 | `scripts/lernpfad_p5_1.py` |
| `lernpfade/waerme.html` (5.2) | 45 | 114 | `scripts/lernpfad_p5_2.py` |
| `lernpfade/ausdehnung.html` (5.3) | 38 | 94 | `scripts/lernpfad_p5_3.py` |
| `lernpfade/wellen.html` (6.1) | 38 | 99 | `scripts/lernpfad_p6_1.py` |
| `lernpfade/elektrizitaet.html` (6.2) | 46 | 121 | `scripts/lernpfad_p6_2.py` |

Resultat und Lösungsweg klappen getrennt auf, Fragen zum Antippen melden sofort zurück. Die Aufgaben lassen sich nach
Niveau filtern, nach Teilkapitel oder Kompetenz ordnen und als Aufgabenblatt drucken. Gepflegt werden die Datendateien
(Aufgaben), `scripts/lernpfad_figuren.py` und `scripts/lernpfad_bild.py` (Figuren aus Zahlenwerten):

```bash
python3 scripts/build-lernpfade.py     # Seiten bauen, danach build-seo.py
python3 scripts/verify_lernpfade.py    # jede Gleichung mit Einheiten nachrechnen, Pfeile messen
```

Anleitung: `HOWTO-lernpfade.md`.

## Lokal testen

Da das Projekt vollständig statisch ist (HTML + CSS + JS), reicht ein einfacher Server:

```bash
cd tals-physik
python3 -m http.server 8000
```

Dann http://localhost:8000 öffnen. Alternativ direkt `index.html` im Browser öffnen —
funktioniert auch, und seit der Umstellung auf lokale Schriften und lokales MathJax
sogar **ohne Netzverbindung**.

## Suche

Das Suchfeld oben rechts im Header durchsucht den Fliesstext aller Themenseiten,
der Leitprogramme, Clips, Simulationen, Werkzeuge und Präsentationen sowie Glossar, Kompetenzmatrix und Formelsammlung —
ohne Server, rein im Browser (`/` oder Strg/Cmd+K springt
ins Feld). Grundlage ist `suchindex.js`, erzeugt aus den Seiten:

```bash
python3 scripts/build-suchindex.py            # Index neu bauen
python3 scripts/build-suchindex.py --check    # prüft, ob er zum Stand passt
python3 scripts/build-suchindex.py --dry-run  # bauen und berichten, nichts schreiben
```

`--check` ist das Gatter für den Pre-Flight, `--dry-run` sagt zusätzlich, **ob** und
um wie viele Abschnitte sich der Index ändern würde. Unbekannte Schalter brechen ab,
statt durchzufallen.

Der Generator ist projektübergreifend: er erkennt Physik und Mathe an der
Canvas-Bibliothek im Repo-Root und liest die Seitenliste aus `nav.js` — egal ob das
Projekt eine Liste führt oder mehrere. `--root PFAD` zielt aufs Schwesterprojekt.

Jeder Clip steht einzeln im Index — mit Kurzbeschrieb, gesprochenem Text und
Stichworten. Ein Treffer führt an die Zeile des Clips in der Bibliothek
(`clips.html#clip-<name>`), nicht bloss auf die Seite: Das Lerngebiet klappt beim
Ankommen auf, die Zeile bekommt einen Ring.

Der Index wird erst beim ersten Tastendruck im Suchfeld nachgeladen. Nach jeder
inhaltlichen Änderung neu bauen — der Pre-Flight warnt, wenn er veraltet ist.
Nicht im Index: Mini-Checks, Verständnisfragen, Aufgaben, Zusatzmaterial und
externe Ressourcen.

## Auffindbarkeit

Jede Seite trägt eine eigene Beschreibung, `canonical`, Open-Graph-Daten für
Link-Vorschauen und strukturierte Daten nach `schema.org/LearningResource` (LRMI) —
inklusive Lizenz, Bildungsstufe, Zielgruppe und der RLP-Kompetenzen, die direkt aus
der Seite gelesen werden. Dazu `sitemap.xml` und `robots.txt`.

```bash
python3 scripts/build-seo.py                     # schreiben
python3 scripts/build-seo.py --check             # Exit 1, wenn veraltet (Pre-Flight)
python3 scripts/build-seo.py --dry-run           # zeigt, was sich ändern würde
python3 scripts/build-seo.py --dry-run --diff    # dazu die Zeilen selbst
```

`--check` ist das Gatter, `--dry-run` ist zum Hinschauen, bevor man rund hundert Dateien
anfasst. Unbekannte Schalter brechen ab, statt durchzufallen.

Gepflegt wird die Tabelle `SEITEN` im Skript; der Block in den Seiten selbst ist
generiert. Die Suche nimmt `?q=…` entgegen (`…/index.html?q=reibung`), darauf stützt
sich die `SearchAction` in den strukturierten Daten.

## Verwendete Technik

- **HTML5 + CSS3** für Layout und Stil (`style.css` für die ganze Site, kein Build-Schritt)
- **MathJax 3.2.2** (SVG-Output) für Formeln — **lokal ausgeliefert** aus `vendor/mathjax/`
- **Schriften lokal** aus `schriften/` (Source Serif 4, Source Sans 3, JetBrains Mono;
  Fontsource, OFL 1.1), eingebunden über `schriften.css`
- **Canvas 2D** für die Animationen der Themenseiten (keine externen Libraries); nur die elf 3D-Simulationen
  enthalten three.js r160 (MIT, `vendor/three/LICENSE`)
- **physiklib.js** als geteilte Helper-Library (Canvas-Setup, Vektor-Pfeile, Zahlenformat)
- **Piper** (Stimme `de_DE-thorsten-high`, Datensatz CC0) für die Clip-Vertonung —
  läuft lokal und offline, nur beim Bauen; ausgeliefert wird eine fertige MP3

Beim Seitenaufruf geht damit **keine Anfrage an Dritte** — kein Google Fonts, kein CDN,
keine Cookies, kein Tracking. Der Pre-Flight meldet einen Fremdhost als Fehler.

## Version

**Version 2.0 · Stand 10. Oktober 2026** — gleichzeitig mit Mathe begreifbar, das dieselbe
Nummer trägt. Die Versionszeile steht im Footer jeder Seite; `scripts/build-seo.py` erzeugt ihn,
eine Version für das ganze Lehrmittel, auch für Leitprogramme, Simulationen, Präsentationen und Werkzeuge.
Was nach dem 10. Oktober 2026 dazukam, ist unten mitgenannt; die Versionszeile ist seither unverändert.

Was Version 2.0 gegenüber 1.0 (1. August 2026: zehn Themenseiten, Vorwissen, Glossar,
Formelsammlung, Volltextsuche, Rechtliches & Datenschutz) dazubringt:

- **14 Leitprogramme** (sichtbar unter *Nachschlagen → Leitprogramme*): je eines nach dem
  Kapitelmuster für jedes Teilgebiet der Lerngebiete 4 bis 6 — Kinematik, Dynamik, Energie,
  Statik, Hydrostatik, Temperatur, Wärme, Wärmeausdehnung und Gase, Wellen, Elektrizität —,
  dazu Rechnen und Schliessen, Grössen/Messen/Druck, Wärme im Experiment und der Übungstest
  Wärmelehre. Die älteren Einzelprogramme zur Elektrizität und zur Wärmelehre stehen bis zur
  Löschung als veraltet markiert.
- **Vertonte Clips:** 205 in der Bibliothek (jede Themenseite mit eigener Reihe, jede Animation
  mit ihrem Clip), dazu 129 Clips der Leitprogramme und des Übungstests — alle mit Tonspur, die
  Aussprache nach Hörproben abgestimmt.
- **Simulationen, Präsentationen und Werkzeuge** als eigene Rubriken mit Übersicht: 22 Simulationen (zuerst die
  Sonnenfinsternis, der Bungee-Sprung, die Schiefe Ebene und das Virtuelle Elektrolabor, seit 24. Dezember 2026
  sieben weitere, je eine für die Teilgebiete ohne Simulation, seit 26. Dezember 2026 elf 3D-Simulationen), neun
  Präsentationen (seit 30. November 2026, zu allen Teilgebieten), der Einheitentrainer (bis 10. Oktober 2026 Vorwissenseite 0.4;
  die alten Adressen leiten weiter) und die Trainer Formeln umstellen, Bewegungsdiagramme, Fall und Wurf, Freischneiden und Schaltungen zusammenfassen sowie seit 26. Dezember 2026 neun weitere (je einer für 0.1, 4.1, 4.3, 4.4, 4.5, 5.1, 5.2, 5.3 und 6.1), alle mit
  eingebautem Selbsttest. Verlinkt aus Themenseite und Leitprogramm, je Aufgabenart einmal pro Seite.
  Dazu die Vorwissenseiten 0.3 und 0.5.
- **Kompetenzmatrix** (seit 26. Dezember 2026): alle 44 Kompetenzen mit Material, 132 Prüfaufgaben und
  Selbsteinschätzung; die Startseite ist seither nach Lernen, Üben, Automatisieren und Verknüpfen gegliedert.
- **Anleitung** zu allen Lehrmitteln und Lernformen auf [begreifbar.ch/anleitung](https://begreifbar.ch/anleitung/) (Menü *Über → Anleitung*,
  seit 1. Januar 2027); der Knopf oben links führt von jeder Seite zu begreifbar.ch, und der Browser-Tab zeigt je Seitenart ein eigenes Zeichen.
- **Keine fremden Hosts:** Schriften und MathJax werden seit 30. August 2026 lokal ausgeliefert.
- **Suche** über Themenseiten, Clips, Leitprogramme, Glossar und Formelsammlung.
- **Eine Version für das ganze Lehrmittel:** Der Footer jeder Seite wird erzeugt und trägt
  dieselbe Versionszeile.

Am 14. September 2026 wurde aus «TALS Physik» **«Physik begreifbar»** — der letzte
Schritt des Umzugs auf die eigene Adresse `physik.begreifbar.ch`, die seit dem
10. August 2026 gilt. Die Formelsammlung ist unter dem neuen Namen neu gebaut,
inhaltlich unverändert; ihr Dateiname `TALS-Physik-Formelsammlung.pdf` bleibt.

## Änderungen

Der **Git-Verlauf** ist die Änderungsdokumentation: `git log --oneline`. Eigene
Changelog- oder TODO-Dateien werden nicht geführt.

## Lizenz

Inhalte erstellt mit Unterstützung von Claude (Anthropic).
Veröffentlicht unter [Creative Commons BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.de) — frei nutzbar für nicht-kommerzielle Zwecke.

## Feedback

Fehler oder Verbesserungen bitte über das Formular [Kontakt & Feedback](https://physik.begreifbar.ch/feedback.html) oder den [GitHub-Issue-Tracker](https://github.com/go4exercises/tals-physik/issues) melden.
