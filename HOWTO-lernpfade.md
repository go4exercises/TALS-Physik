# HOWTO — Lernpfade

**Stand 31.12.2026.** Wie ein Lernpfad entsteht, geprüft und verlinkt wird. **Vorbild:** `lernpfade/dynamik.html` (4.2) mit
`scripts/lernpfad_p4_2.py`, freigegeben am 31.12.2026. Mathe hat eine eigene Fassung dieser Anleitung. Bei Widerspruch gilt `STYLEGUIDE.md`.

---

## 1 · Wozu und Abgrenzung

Ein Lernpfad ist die Spalte **«Üben»** der Kompetenzmatrix: eine Aufgabensammlung zu einem Teilgebiet, je Aufgabe mit Resultat,
Kräfteskizze und ganzem Lösungsweg. Wer nur damit arbeitet, übt den ganzen Stoff des Teilgebiets.

| Angebot | Rolle | Im Lernpfad |
|---|---|---|
| Präsentation | Lernen | **die** Seite zum Nachlesen, bei jeder Aufgabe direkt auf die passende Folie |
| Themenseite | Lernen | im Kasten «Lernen», für das Handy |
| Leitprogramm, Clips | führen selbst durch das Thema | **nicht verlinkt** |
| Werkzeuge | Automatisieren | Kasten am Schluss des Abschnitts, kein Ersatz für Aufgaben |
| Simulationen | Verknüpfen | Kasten am Schluss des Abschnitts |

## 2 · Niveau und Umfang

| Stufe | Massstab | Dynamik 4.2 |
|---|---|---|
| **Kern** | Niveau von RLP-BM und Berufsmaturitätsprüfung, auch einfache Aufgaben und solche zum Antippen; alle Typen der Abschlussprüfungen | 42 Aufgaben, 143 Teile |
| **Vertiefung** | geht über den Kern hinaus | 15 / 32 |
| **Anwendung** | Sachkontext mit mehreren Kompetenzen, Feld `niveau`: einfach, mittel, anspruchsvoll | 8 / 22 |
| **Zusatz** | freiwillig: allgemeine Formeln, Grenzfälle | 5 / 10 |

- **Kern und Vertiefung sollen alle sicher können.** So steht es auch auf der Seite.
- **Mengen sind Richtwerte.** Die übrigen Lernpfade haben 25 (5.1) bis 56 Aufgaben mit 65 bis 155 Teilen. Jeder Aufgabentyp des Teilgebiets kommt vor; mit einfachen Aufgaben beginnen.
- **Taschenrechner und Formelsammlung sind in Physik immer erlaubt.** Die Marke «oHm» gibt es nur in Mathe.
- Der Massstab ist der Lehrplan, nicht eine einzelne Klasse.
- **Richtzeiten** je Teilaufgabe, für alle Lernpfade gleich und nicht erprobt: Kern 4 Minuten, Vertiefung 6, Anwendung 7 bis 8, Zusatz 10, Antippen 2
  (`MINUTEN`, `WAHL_MINUTEN`). Darin steckt auch das Lesen von Auftrag und Figur.
- Ein Lösungsweg, der einen Kunstgriff braucht, gehört in den **Zusatz**, auch wenn die Rechnung kurz ist (Beispiel: drei Lichtschranken, 4.1).
- **Beschreibende Kompetenzen** kommen mit Antippen, Zuordnen und kurzen Begründungen vor, ohne eigene Rechenaufgaben.

## 3 · Aufgaben schreiben

**Das Repo ist öffentlich.** Keine Aufgaben, Zahlen, Bilder oder Formulierungen aus Lehrbüchern, Sammlungen, Arbeitsblättern oder
Prüfungen, auch nicht in Kommentaren. Sie dienen nur als Massstab für Menge, Typen und Niveau.

1. **Zuerst lesen, was es gibt:** Themenseite, Leitprogramm mit Gesamttest, Präsentation, Prüfaufgaben der Matrix. Gleiche Typen sind
   erwünscht, dieselben Zahlen und Sachkontexte nicht.
2. **Titel und Auftrag verraten keine Methode.** Die Ausgangsfigur zeigt keine Kraft.
3. **Vernachlässigtes steht im Auftrag** («die Reibung ist vernachlässigbar»); die Teilaufgaben steigen von leicht zu schwer.
4. **Der Lösungsweg beginnt mit dem Ansatz** (benannte Formel oder Kräftebilanz), dann erst kommen Zahlen, jede Umformung auf eigener Zeile.
   Lange Zeilen teilen: Sie müssen bei 360 px Platz haben.
5. **Richtwerte brauchen eine Quelle.** Gleitreibungszahlen stehen in `REIBUNG`, Haftreibungszahlen in `HAFTUNG`, anderes im Feld `beleg`.
   Aussagen ohne Beleg («so steil sind nur wenige Strassen») weglassen.
6. **Figuren gross ansehen**, bevor sie als fertig gelten: Nichts endet im Nichts, keine Beschriftung liegt auf einem Pfeil.

Felder je Aufgabe und Teil: im Kopf von `scripts/lernpfad_p4_2.py`. Zwei sind leicht zu unterschätzen:

- **`pruefung`** wird aus dem **Auftrag** gebildet, nie aus dem Resultat abgeschrieben. Sonst prüft der Test sich selbst.
- **`werte`** gibt den Formelzeichen im Lösungsweg ihren Wert. Steht dort `a` und `m`, wird auch die Summe der gezeichneten Kräfte geprüft.

**Einheiten** stehen in `scripts/lernpfad_einheiten.py`, für LaTeX wie für Python. Dort heisst das Gramm `gramm` (`g` ist die Fallbeschleunigung),
der Liter `liter`, die Minute `minute`. `20\;°\text{C}` ist eine Temperatur und wird in Kelvin gerechnet, in Python `grad_c(20)`; eine
Temperaturdifferenz schreibt man in `\text{K}`. Mikro und Ohm heissen in Python `um`, `us`, `uA`, `ohm`, `kohm`; in LaTeX gehen `\Omega`,
`\text{kΩ}` und `\text{J/(kg·K)}`.

**Figuren** entstehen aus Zahlenwerten, und der Selbsttest misst sie nach. Vor dem Selberzeichnen nachsehen, was es gibt:

| Baustein | zeigt | in |
|---|---|---|
| `plan`, `hang`, `von_oben` | Kräfteskizze, schiefe Ebene, Kreisbahn | `lernpfad_figuren.py` |
| `vt`, `graph` | Diagramm, auch mit Fläche unter der Linie, markierten Punkten und negativen Werten (`ymin`) | `lernpfad_figuren.py` |
| `hebel` | Kräfte an einem Balken mit Hebelarmen; Momente und Kräfte müssen sich aufheben | `lernpfad_bild.py` |
| `vektoren` | Kräfte an einem Punkt oder aneinandergehängt, Resultierende, Komponenten; mit `sym='v'` Geschwindigkeiten | `lernpfad_bild.py` |
| `bilanz` | Energiebalken je Zustand, alle gleich hoch | `lernpfad_bild.py` |
| `fluss` | Energieflussbild mit Nutzenergie und Verlusten | `lernpfad_bild.py` |
| `schaltung` | Reihen- und Parallelschaltungen mit Quelle, Lampen, Schaltern und Messgeräten; Ströme und Spannungen rechnet der Baustein selbst | `lernpfad_bild.py` |
| `welle` | Sinuslinien über Ort oder Zeit, mit Massen für Wellenlänge, Periode und Amplitude | `lernpfad_bild.py` |
| `bahn` | Bahnkurve eines Wurfs mit Geschwindigkeitspfeilen und Komponenten | `lernpfad_bild.py` |

Alle Pfeile einer Skizze haben denselben Massstab, verkürzte tragen zwei Querstriche. Ist ein Pfeil «kaum sichtbar», den Massstab oder
die Angaben ändern, nicht die Grenze im Test. Ausgangsfiguren (Situation ohne Lösung) stehen in der Datendatei.

## 4 · Bauen

1. `scripts/lernpfad_p<lg>_<nr>.py` anlegen (Aufbau wie 4.2, Inhalt ersetzen). Was nur für dieses Thema gilt, steht in der Datendatei:
   `SEITE` (Titel, Präsentation oder Liste davon, Sätze zu Skizzen und Rechnen), `UMFANG` (Aufgaben und Teile je Abschnitt und Stufe),
   `SKIZZE = False`, wenn nicht jede Aufgabe eine Kräfteskizze braucht, `HILFEN` (eigene Rechenhilfen für `pruefung`).
2. `python3 scripts/verify_lernpfade.py --nur p4_3 --lose` rechnet alles nach. Was er nicht lesen kann, meldet er als Fehler. «Lose» sind
   Teile, deren Wortlaut mit der Rechnung nicht verbunden ist: selber lesen.
3. `python3 scripts/build-lernpfade.py --nur p4_3`. Die HTML-Datei ist ganz generiert, nie von Hand ändern.
4. **Titel wie im Lehrplan** (Entscheid 31.12.2026, wie in Mathe): `nr` und `titel` in `SEITE` ergeben «Lernpfad 4.4 Statik von Festkörpern», so heisst er
   auch in allen Verweisen und in der Matrix. Keine eigenen Kurznamen.
5. Ist der Lernpfad geprüft, das Kürzel in `scripts/lernpfade_liste.py` eintragen: Von dort lesen beide Skripte, und daraus entsteht die
   Übersicht `lernpfade.html`.
6. Einbinden (§6).

## 5 · Prüfen

| Was | Womit |
|---|---|
| Resultate, Lösungswege, Einheiten, Kräftepfeile | `verify_lernpfade.py` (im Pre-Flight) |
| Merkt der Test Fehler überhaupt? | `verify_lernpfade.py --nur p4_3 --gegenprobe` (rund 20 s, alle zehn zusammen rund 2 Minuten): verfälscht jede Ziffer einzeln |
| Knöpfe, Antippen, Filter, Ordnung, Breite, Druck | `node .claude/tools/pruef-lernpfad.mjs <url> <ordner>` (rund 45 s; Zusatz `1280`, `360` oder `blatt` prüft nur diesen Teil) |
| Aussehen | die Bilder und die Seiten des Aufgabenblatts ansehen |
| Fachlich und didaktisch | Skill `check-quali` |
| Unabhängig nachgerechnet | ein frischer Agent bekommt nur die Aufgaben ohne Lösung, rechnet sie und vergleicht erst danach |
| Eigenständig | derselbe Agent vergleicht Situation, Aufbau und Zahlen mit den Vorlagen und mit dem übrigen Lehrmittel |

**Was der Selbsttest nicht sieht:** Zahlen, die allein im Satz stehen («das sind gut 11 km/h»), und die letzte Stelle, wenn sie in der
Rundung verschwindet. Bei der Dynamik sind das 528 von 3167 Ziffern in den Lösungswegen; die Gegenprobe listet sie auf, die Satzzahlen
rechnet man von Hand nach. Ebenso wenig sieht er unklare Aufträge, Doppelungen und ein falsches Niveau.

**Häufige Befunde aus 4.3 bis 4.5:** Situation oder Aufbau zu nahe an einer Vorlage, obwohl die Zahlen neu sind; zu viele Teile im Kern, die
dasselbe prüfen; ein Seil, eine Stütze oder ein Gestell ohne Befestigung; dieselbe Kraft mit zwei Zeichen im selben Lernpfad; ein Sachkontext mit
unrealistischen Werten.

**Dazu aus 4.1, 5.1 bis 5.3 und 6.1, 6.2:** ein Auftrag, der sich auf zwei Arten lesen lässt («auf demselben Radius»); ein Kern aus lauter gleichen
Rechnungen, in dem ein Prüfungstyp fehlt (nach jeder Kürzung die Liste der Typen nochmals durchgehen); Begründungen, die zu viel behaupten
(«ein Spiegel absorbiert gar nichts»); ein Richtwert, der von Themenseite, Leitprogramm oder Formelsammlung abweicht. Temperaturen in °C, die nur im
Auftrag stehen, vergleicht der Selbsttest nicht mit `pruefung`: selber lesen.

Beim lokalen Server einen freien Port wählen: Auf 8899 läuft oft jener einer Mathe-Sitzung.

## 6 · Einbinden (nach der Freigabe)

1. **Kompetenzmatrix:** Feld `lernpfad` je Kompetenz in `scripts/kompetenzen_lg*.py`, Ziel `lernpfade/<name>.html#k-4-2-2`. Damit öffnet
   sich der Lernpfad nach Kompetenz geordnet an dieser Stelle. Ohne das Feld steht dort «Lernpfad folgt».
2. **Themenseite:** Kasten «✏️ Aufgaben zum Üben» oben beim Verweis auf das Leitprogramm; im **Leitprogramm** eine
   Zeile nach dem Gesamttest (`scripts/lp/<name>/seite.py`).
3. **Übersicht** `lernpfade.html`: entsteht aus `lernpfade_liste.py`. Startseite und Menü «Nachschlagen» zeigen dorthin.
4. **`build-seo.py`:** Eintrag in `SEITEN`; **`build-kompetenzen.py`** und **`build-suchindex.py`** laufen lassen, den Suchindex immer im ganzen Repo:
   Aus einer Kopie ohne `clips/sprechertext-*.txt` fehlen die Sprechertexte, und niemand meldet es.
5. `README.md` (Tabelle der Lernpfade), `CLAUDE.md` nur bei neuen Regeln.

Mehrere Lernpfade nebeneinander: Datendateien und Seiten, die noch nicht eingebunden sind, vor `build-suchindex.py` und dem Commit aus dem Repo
nehmen. Der Suchindex liest den ganzen Ordner `lernpfade/`.

## 7 · Die Seite

Der Kopf ist kompakt: «So arbeitest du» eingeklappt, Übersicht, darunter **eine Zeile** mit zwei Auswahllisten (Niveau, Ordnung) und dem
Druckknopf, auch bei 360 px. Geordnet wird nach Teilkapitel oder Kompetenz (die erste im Feld `kompetenz` zählt). Das Aufgabenblatt zeigt
die gewählte Ansicht ohne Lösungen: jede Aufgabe mit allen Teilaufgaben am Stück, danach der Platz zum Lösen aus `platz()`. Die ersten 65 mm davon bleiben
bei der Aufgabe, der Rest endet am Seitenende. Gespeichert
wird nichts. `karo=60` bei der Aufgabe druckt 60 mm Karopapier unter eine Zeichenaufgabe, `platz` am Teil ersetzt die Schätzung. Änderungen am Aussehen gehören in `build-lernpfade.py` und über `OFFEN` in `scripts/abgleich.py` auch nach Mathe.
