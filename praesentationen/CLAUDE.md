# CLAUDE.md — praesentationen/

Lädt nur, wenn Claude an Dateien in `praesentationen/` arbeitet. Aufbau, Eintragen und Prüfen stehen in
`HOWTO-praesentationen.md`; der Ablauf für eine neue Datei im Skill `/einbau`. Hier: die einzelnen
Präsentationen. Die Regeln der Wurzel-`CLAUDE.md` gelten weiter; bei Widerspruch gilt STYLEGUIDE.md.

Kinematik und Kreisbewegung sind extern gebaut und mit wenig Eingriff übernommen, die übrigen sieben sind im Haus gebaut. Alle haben ihr eigenes Aussehen, kein `style.css`,
kein `nav.js`, und öffnen sich in einem neuen Fenster (Kachel in `praesentationen.html`, Baustein
«📽 Präsentation:» auf der Themenseite, beide mit `target="_blank"`). Der Titel ist das Thema allein: Der Zusatz «in bewegten
Bildern» ist seit 26.12.2026 überall gestrichen (Entscheid des Auftraggebers). Die Vorschaubilder der Übersicht liegen in
`praesentationen/bilder/` (`.claude/tools/build-sim-bilder.mjs`). Selbsttest für alle:
`scripts/verify_praesentationen.js` (sucht den Foliensatz unter `#deck`). Seit 30.11.2026 haben alle den **Rahmen der
Mathe-Präsentationen** (HOWTO §3): Blatt 16:9 auf dunklem Rand, Leiste unten mit Taste «Präsentationen» und, wenn der Index aus ist, einer Auswahlliste der Folien, Folienindex
rechts aus `data-abschnitt` und `data-stichwort`; die frühere Kopfzeile mit den Folienpunkten ist weg (ihre CSS-Regeln
`.kopf` stehen noch, ungenutzt). Das Navigationsskript ist in allen gleich; wer es ändert, ändert es in allen.
**Home-Knopf (seit 01.01.2027):** `a.heim.hell` zu begreifbar.ch als erstes Element in `#buehne`, oben links im dunklen Rand (`../heim.css`, Regel
`#buehne>.heim` im eigenen `<style>`). `passe()` ruft `einpassen()` dreimal (Leiste und Fusszeile sind in rem gesetzt, die freie Fläche ändert
sich mit der Schrift) und rückt das Blatt um 56 px nach unten, wenn der Rand oben und links schmaler ist als der Knopf. Geprüft in 180 Lagen
(9 Präsentationen, 10 Fenstergrössen, Index an und aus): Der Knopf liegt nie auf dem Blatt.
**check-quali vom 08.12.2026:** Kinematik einheitlich \(z\), \(z_0\) für die senkrechte Koordinate (vorher auf drei
Folien \(s_z\), \(s_{0,z}\)); der Satz «Formeln und Formelzeichen wie in der Formelsammlung» und die übrigen «wie in der
Formelsammlung» gestrichen (die Formelsammlung der Site schreibt \(x\), \(y\), \(h\), \(a_\mathrm{z}\), die Aussage stimmte
nicht); bei «Drei Diagramme» die Rundung \(a \approx -10\) m/s² genannt; Kreisbewegung, Übersicht: Drehzahl
\(= 60\,\mathrm{s}\cdot f\) wie in Aufgabe 1. Seit 09.12.2026 «‹ Zurück» auf der ersten und «Weiter ›» auf der letzten
Folie grau wie in Mathe; den Index im Vollbild hat Mathe am 26.12.2026 übernommen.

- `praesentationen/kinematik.html` — «Kinematik» (4.1, seit 30.11.2026, Vorlage
  `Kinematik_Praesentation_v6.html`, die erste Physik-Präsentation; sie hat die Rubrik freigeschaltet). 25 Folien:
  Titel mit Kacheln (Sprung auf Folie 2, 8, 18, 25 und 6), gleichförmige Bewegung (Arbeitsweg, Momentangeschwindigkeit,
  Kreuzen und Überholen, Fluss), beschleunigte Bewegung (Galilei, Beschleunigung im Alltag, Ort-Zeit-Gesetz aus der
  Fläche, drei Diagramme, Geschwindigkeit-Weg-Gesetz, Anhalteweg, Scheitel und Schnittpunkt), Fall und Wurf
  (Reaktionstest, senkrechter, horizontaler, schiefer Wurf), sieben typische Aufgaben mit Lösung Schritt für Schritt,
  Übersicht. Jede Folie verweist im Titel auf ihren Abschnitt in 4.1 (relativ, `target="_blank"`); verlinkt aus 4.1
  `#zusammenfassung` und aus dem Leitprogramm Kinematik, Kapitel 1 bis 4 (Sprung auf Folie 2, 8, 5, 18). Alle Formeln schon im Original in MathJax, auch die SVG-Beschriftungen (`lab()`/`texAus()`).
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
- `praesentationen/kreisbewegung.html` — «Kreisbewegungen» (4.1, seit 30.11.2026, Vorlage
  `Kreisbewegung_Praesentation_v3.html`, gleiche Vorlage wie die Kinematik: Rahmen, CSS, Navigation und Hilfsfunktionen
  Zeichen für Zeichen gleich). 15 Folien: Titel mit Kacheln, Drehbank, Bogenmass, Winkelgeschwindigkeit, Karussell,
  Tennisball an der Schnur, Herleitung der Zentripetalbeschleunigung, \(a_\mathrm{Z}\) im Diagramm, ISS (Bahn mit
  Runge-Kutta), fünf typische Aufgaben, Übersicht. Verlinkt aus 4.1 `#kreisbewegung` (Baustein vor dem Mini-Check) und aus dem Leitprogramm Kinematik, Kapitel 5.
  **Angepasst wie bei der Kinematik:** Rahmen (Schriften, MathJax lokal statt eingebettet, SEO/FUSS, `id="deck"`, Marke
  verlinkt, 10 Rücklinks relativ), Flex-Legenden und Statuszeilen; Buch «Formeln» → «Formelsammlung», Kartennummern
  gestrichen, «Drücken Sie» → «Drücke» (Entscheid 30.11.2026). «Tempo» → «Geschwindigkeit», wo sich die Richtung dreht
  aber «Betrag der Geschwindigkeit» bzw. «gleich schnell» («konstante Geschwindigkeit» wäre auf der Kreisbahn falsch).
  **Zusätzlich:** Aufgabe 1 «Plausibel?» \(382\cdot 1.67 = 637\) (ergibt 637.9) → \(\frac{382}{0.6} = 637\); Strichpunkt
  statt Komma in den Beschriftungen «Δφ = …°; |Δv| = …» (Herleitung) und «v = ω·r; a_Z = …» (Übersichtsbild); Wert
  der Schnittgeschwindigkeit (`#k1w3`) darf umbrechen, sonst drückte er nach «Abdrehen» die Wertspalte aus dem Rahmen;
  Kapitelnummern «9.1», «9.2» einer fremden Gliederung aus zwei HTML-Kommentaren entfernt.
  **Bewusst belassen:** \(a_\mathrm{Z}\) statt \(a_z\) wie auf 4.1 (in der Kinematik-Präsentation ist \(z\) die senkrechte
  Achse; Entscheid 30.11.2026); Farben wie die Kinematik; \(g = 8.70\) m/s² in 400 km Höhe (genau 8.69, Ergebnisse gleich);
  «Animation 5» im Titel als fester Text; bei kleinstem \(\Delta t\) liegen die Beschriftungen \(\vec v_1\), \(\vec v_2\)
  übereinander. Am Handy nicht lesbar.
  Selbsttest `scripts/verify_kreisbewegung.js` im Pre-Flight (158 Prüfungen): Sollwerte aus python3 auf anderem Weg —
  Bogen als Polygonsumme, Winkel aufsummiert, \(|\Delta\vec v|/\Delta t\) aus Vektoren, Absturzpunkt der ISS-Szene
  analytisch aus der Kepler-Ellipse (1381 km; Seite integriert numerisch, darum 1 % Toleranz). Gegenprobe mit \(g\)
  +1 %, \(|\Delta\vec v|\) +1 % und Komma als Trennzeichen schlägt an.
- `praesentationen/fluidstatik.html` — «Fluidstatik» (4.5, seit 24.12.2026). **Im Haus gebaut,
  nicht extern:** Rahmen, CSS, Hilfsfunktionen (`lab`, `texAus`, `setzeTeX`, `Plot`, `pfeil` …) und Navigationsskript
  Zeichen für Zeichen aus der Kinematik-Präsentation, Folien und Szenen neu. Pilot einer Reihe von sieben Foliensätzen
  (Auftrag 24.12.2026; die sechs weiteren stehen unten).
  Das Lehrbuch des Auftraggebers diente nur als Themenraster: Texte, Beispiele, Zahlen und Bilder sind eigene, keine
  Kapitel- oder Seitenverweise darauf, **die Scans liegen nicht im Repo**. 24 Folien: Titel mit Kacheln (Sprung auf
  Folie 2, 6, 12, 16, 22, 24), Grundbegriffe (Dichte, Masse und Gewichtskraft, Druck), Druck in Flüssigkeiten
  (Hebebühne, Schweredruck, Paradoxon, U-Rohr), Luftdruck (Barometer, Höhe, Saugheber), Auftrieb (Druckunterschied,
  Überlaufgefäss, Schwimmen/Schweben/Sinken, Frachtschiff), Zahlen und Einheiten (signifikante Ziffern, Flächen und
  Volumen umrechnen; Rücklinks nach 0.1 `#runden` und 0.2 `#umrechnen`), sechs typische Aufgaben, Übersicht. Verlinkt
  aus 4.5 direkt vor `#zusammenfassung`. Notation wie 4.5 (\(p_S\), \(\rho_{\text{Fl}}\), \(V_e\), \(p_0 = 1013\) hPa).
  Die Rechnung steht ohne DOM zwischen `// ── KERN:ANFANG` und `// ── KERN:ENDE` (`window.FLK`). **Modellannahmen,
  auf den Folien genannt:** Luftdruck halbiert sich alle 5.5 km (überall gleiche Temperatur); Gefässe des Paradoxons
  rund mit Bodenradius 10 cm; Schiff als Kasten 100 m × 10 m, Seitenhöhe 3.2 m, Leermasse 400 t; gerundet wird
  kaufmännisch über die Ziffern, nie auf mehr Ziffern, als die Angabe hat. Farben wie die Kinematik. Am Handy nicht
  lesbar. Selbsttest `scripts/verify_fluidstatik.js` im Pre-Flight (421 Prüfungen): Sollwerte aus python3 auf anderem
  Weg — Schweredruck und Gefässinhalt als Summen, Presse aus Volumen- und Energiebilanz, Säulenhöhen per Halbierung,
  Tellerfläche aus Kreisringen, Auftrieb über das verdrängte Wasser, Runden mit `decimal`. Gegenprobe mit \(p_0\)
  +1 %, Schweredruck +1 %, Rundungsgrenze «> 5» und falschem Kegelstumpf schlägt an.
- **Sechs weitere im Haus gebaute Foliensätze (seit 24.12.2026), alle nach dem Muster der Fluidstatik:** Rahmen, CSS,
  Hilfsfunktionen und Navigation zeilengenau aus der Kinematik; Rechenkern ohne DOM zwischen `// ── KERN:ANFANG` und
  `// ── KERN:ENDE`; Lehrbuch nur als Themenraster, eigene Texte, Zahlen und Bilder; Notation der Themenseite; je ein
  Selbsttest im Pre-Flight mit python3-Sollwerten auf anderem Weg und Gegenprobe. Die Aufgabenfolien tragen keinen
  Rücklink. Am Handy nicht lesbar.
  - `dynamik.html` (4.2, 22 Folien, Kern `window.DYK`, 552 Prüfungen): Federkraft, Gewichts- und Normalkraft, Reibung,
    Luftwiderstand, Newtons drei Gesetze, Lift, gekoppelte Körper, schiefe Ebene, Kurve, Kettenkarussell, sieben
    Aufgaben. **Über 4.2 hinaus:** Luftwiderstand mit Grenzgeschwindigkeit (Rücklink ersatzweise `#grundgesetz`), auf der Folie mit
    dem grauen Etikett «Weiterführend» gekennzeichnet (Entscheid 24.12.2026).
    Reibungszahlen und Fallkörperdaten sind gesetzte Richtwerte. \(F_z\), \(a_z\) klein wie auf 4.2.
  - `energie.html` (4.3, 23 Folien, `window.ENK`, 505 Prüfungen): Goldene Regel, Arbeit als Fläche, Energieformen,
    Achterbahn mit Energiebalken, Wurf vom Turm, Federkanone, Reibung, Leistung, Kilowattstunde, Wirkungsgradkette,
    Energiebilanz der Erde (eine Temperatur für die ganze Oberfläche, Anteil «ins All» 0.61), sechs Aufgaben.
  - `statik.html` (4.4, 23 Folien, `window.STK`, 1878 Prüfungen): Wirkungslinie, Komponenten, Resultierende,
    Umlenkrolle, Lampe an zwei Seilen, Slackline, schiefe Ebene (nur Haftgrenze), Drehmoment, Hebel, Tretkurbel,
    Ausleger, Brücke, Schwerpunkt, Kippen, sechs Aufgaben. **Über 4.4 hinaus:** Umlenkrolle, Slackline, Tretkurbel,
    Schwerpunkt, Standfestigkeit (Rücklinks auf den nächstliegenden Anker). Bewusst ohne Etikett «Weiterführend»: Es
    sind Anwendungsbeispiele der RLP-Kompetenzen (Resultierende, Gleichgewicht der Kräfte und Momente), keine neuen
    Gesetze (Entscheid 24.12.2026). \(F_R\) wie auf 4.4 doppelt belegt
    (Resultierende als Vektor, Reibung als Betrag).
  - `thermodynamik.html` (5.1 bis 5.3, 26 Folien, `window.THK`, 485 Prüfungen): Teilchenmodell, Aggregatzustände,
    Kelvin, absoluter Nullpunkt, Längen- und Volumenausdehnung, Anomalie, Gasgesetz, Wärmekapazität, Mischtemperatur,
    Heizkurve, Wärmetransport, Treibhaus (Ein-Schicht-Modell), Heizwert, Wärmepumpe (Gütegrad 50 % gesetzt, Quelle nur bis 10 °C, damit die Leistungszahl unter 8 bleibt),
    Energiesysteme, sieben Aufgaben. **Nicht belegte Richtwerte, auf der Folie so genannt:** Volllaststunden (Solar
    1000, Wind 1800, Laufwasser 5000, Biogas 6500, Kernkraft 7800 h; Websuche vom 24.12.2026 ohne belastbare Quelle),
    Wärme-Kraft-Kopplung 35 % Strom und 50 % Wärme. Haushalt 4500 kWh = Vergleichshaushalt H4 der ElCom (5-Zimmer-Wohnung
    mit Elektroherd und Tumbler; Entscheid 24.12.2026, vorher 4000 kWh ohne Beleg). Verlinkt aus 5.1, 5.2 und 5.3 mit den Foliennummern des jeweiligen Teils.
  - `wellen.html` (6.1 und 6.1a, 25 Folien, `window.WEK`, 728 Prüfungen): Schwingung, Zeigerbild, Quer- und
    Längswelle, Wellengleichung, Momentbild gegen Zeitverlauf, Schall, Echo, Reflexion, Überlagerung, stehende Welle,
    Saite, Spektrum, Emission und Laser, Absorption und Treibhaus (Modell von 6.1, kein Gleichgewichtsmodell), sechs
    Aufgaben. Laufende Wellen über `schritt(dt)` mit «Anhalten». Keine Pendelformeln (6.1 trägt sie nicht).
  - `elektrizitaet.html` (6.2, 23 Folien, `window.ELK`, 710 Prüfungen): Ladung, Stromstärke, Spannung, Wasserkreis
    als Modell, ohmsches Gesetz und Kennlinie, Messen, Leiterwiderstand, Reihen-, Parallel- und gemischte Schaltung,
    Leistung und Energie (Beispieltarif 0.25 CHF/kWh), Körperstrom, FI und Leitungsschutzschalter, sieben Aufgaben.
    Glühlampen-Kennlinie ist eine Modellkurve. Die FI-Folie rechnet im Fall «Mensch am Gehäuse» nur mit dem
    Körperwiderstand, Aufgabe 7 zusätzlich mit dem Übergangswiderstand.
  - **check-quali vom 24.12.2026 (alle sieben, je eine unabhängige Prüfung: jede Lösungszeile und je Szene mindestens
    ein Zustand in python3 nachgerechnet).** Fachlich behoben: Fluidstatik – U-Rohr ohne Glycerin (mischt sich mit
    Wasser und ist dichter; `glycerin` steht noch ungenutzt in `STOFF`), Schiff zeigt höchstens das Rumpfvolumen
    3200 m³, gesunkener Würfel mit Normalkraft, zu schwere Scheibe am Saugheber wird nicht erst angehoben. Dynamik –
    Statusmeldung «Keine Kraft, keine Bewegung» ersetzt, Lift-Leitfrage mit Fahrtrichtung. Energie – Federkanone
    Kugel höchstens 100 g (sonst hebt sie bei schwacher Feder nicht ab), Hubkraft-Pfeil hiess \(F_G\). Statik –
    Aufgabe 1 mit 340 N statt 380 N (gerundet und ungerundet gerechnet gleich), Moment um die Stütze im
    Gegenuhrzeigersinn positiv wie 4.4, Tretkurbel bei 0° und 180° mit Kraftpfeil. Thermodynamik – Ethanol heizt nur
    bis 78 °C, Eisblock taucht ein. Wellen – zwölf statt 15 Zehnerpotenzen, Treibhausbild sagt «kein Gleichgewicht»,
    Schallteilchen sichtbar ausgelenkt. Elektrizität – Überlast-Text mit der 1.45-fach-Grenze von 6.2, «nasser Boden».
    **Bewusst belassen:** Indizes im Folientext kursiv (\(F_G\), \(R_K\)), auf den Themenseiten aufrecht; «Verluste
    multiplizieren sich» wie der Clip auf 4.3 (der Merksatz sagt: multipliziert werden die Wirkungsgrade).
    **Zweiter Durchgang, Entscheide vom Auftraggeber delegiert:** Dynamik – Klotz statt Wagen bei den gekoppelten
    Körpern, Auto bricht sofort tangential aus (nötige Kraft gestrichelt), Karussell ab 4 s, Schnee überall
    \(\mu_H\) = 0.15 und \(\mu_G\) = 0.10, Rampe auf Sockel. Statik – Endergebnisse der Aufgaben auf zwei Ziffern
    (Angaben sind zweiziffrig, Zwischenwerte vierziffrig), Kraftarm am Hebel ab 0.50 m, schiefe Ebene ab 5°,
    Schraubenschlüssel ab 0.15 m. Energie – Velo 50 bis 250 W und 4 bis 15 % (höchstens 23 km/h), Krane bis 10 kW und
    Last ab 300 kg. Thermodynamik – feste Stoffe als Block oder Haufen, Bewegung bei 0 K «minimal» wie 5.1. Wellen –
    stehende Welle startet mit Gegenwelle, Kette mit 97 Teilchen, \(y(s,\,t)\) mit Komma wie 6.1a. Elektrizität –
    Wirkungen der Bereiche wörtlich wie 6.2, 12 V Kleinspannung statt 1.5-V-Batterie (Bereiche gelten für 50 Hz),
    Überlast zeigt zuerst «warm» im Zeitraffer, keine konkrete Auslösezeit.
