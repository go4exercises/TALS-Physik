---
name: stilcheck
description: Regelliste zum Stichwort «Stilcheck». IMMER laden, wenn der Auftraggeber im Prompt «Stilcheck» nennt — zusätzlich zum Auftrag alle gesammelten Darstellungsregeln (Live-Boxen, Malpunkt, Ansatz-Prinzip, Einheiten, LaTeX-Formelzeilen, Preis/Kosten, Liter, Titel, Animationen, Tempo/Geschwindigkeit) an der ganzen berührten Animation bzw. dem ganzen Abschnitt prüfen und korrigieren.
---

# Stichwort «Stilcheck»


Nennt der Auftraggeber im Prompt **„Stilcheck"**, dann gilt zusätzlich zum
eigentlichen Auftrag: **alle gesammelten Darstellungsregeln an den berührten
Stellen prüfen und korrigieren** — nicht nur die neu geschriebenen Zeilen,
sondern die ganze Animation / den ganzen Abschnitt, an dem gearbeitet wird.

Die Liste steht in `STYLEGUIDE.md` und wächst; aktuell:

| # | Regel | STYLEGUIDE |
|---|---|---|
| 1 | Live-Box: Spaltenabstand gestuft (70/40/24 px), nie auf Zeilenabstand zusammenfallen. Wer einen Wert hinzufügt, prüft die ganze Box. | §5.3 |
| 2 | In Rechen-/Wertanzeigen (`.fl-eq`, `.lb-val`, `.sl-val`, Canvas-Zahlen, Rückmeldungen) heisst `·` **nur Multiplikation — nie Trennzeichen**. Ersatz: Strichpunkt `;` (Wertepaare, gleichrangige Ergebnisse, Aufzählungen), Doppelpunkt (Etikett vor Wert), Klammer (Zusatzangabe), Pfeil `→` (Rechenschritte) — **kein Komma**, der Strichpunkt gilt in beiden TALS-Projekten. Zwei Gleichungen = zwei `.fl-eq`-Zeilen. Prüfen in HTML, JS-Strings **und** `fillText` über alle Bedienzustände. Titel, Breadcrumbs, Bedienhinweise und Wort-Trennungen (`Basalt · Gneis`) sind ausgenommen. | §2.1 |
| 3 | **Jede** `.fl-eq` nennt zuerst die Formel symbolisch, dann die Werte (Ansatz-Prinzip in Live-Anzeigen) — auf der ganzen Seite prüfen, nicht nur an der geänderten Animation. | §2.1 |
| 4 | Werte werden **mit Einheit** eingesetzt, auch in `.fl-eq` (`1.0 kg · 4182 J/(kg·K) · 50 K`). Dimensionslose «Teile» durch eine konkrete Bezugsgrösse ersetzen. | §2.7 |
| 5 | Formelzeilen **komplett** in LaTeX — Formel *und* Zahlengleichung, Brüche als `\frac{…}{…}`. Dynamisches Neu-Rendern gedrosselt und serialisiert; auf doppelte Backslashes in JS-Strings achten. | §2.8 |
| 6 | **Preis** = Kosten pro Einheit (CHF/kg, CHF/km); **Kosten** = Gesamtbetrag (CHF). «Preis» nie mit der Einheit CHF — weder im Text noch an Achsen oder in Live-Boxen. | §2.6b |
| 7 | **Liter klein**: `l`, `ml`, `dl`, `kg/l` — nie `L`/`mL`. Gilt in LaTeX, Fliesstext, Tabellen, Live-Boxen und Canvas. Das grosse `L` bleibt, wo es Saiten-/Pendel-/Balkenlänge, latente Wärme, `mL` als margin-left oder Lektionen meint. | §2.3 |
| 8 | **Kein Gedankenstrich an einer Formel im Titel** — gerendert liest er sich als Vorzeichen. Vor der Formel: Doppelpunkt (nach `?`/`!` ersatzlos). Nach der Formel: Titel umstellen, Formel ans Ende. Nur direkter Kontakt zählt; Fliesstext bleibt. Gilt für `h2`, `h3`, `.block-titel`, `.aufg-titel-text`, `.cv-titel`. **Ebenso kein Mittepunkt `·` direkt vor einer Formel** (liest sich als Malpunkt: `Animation 3 · \(R…\)`) — in Titeln und Knopfbeschriftungen durch Doppelpunkt ersetzen. | §2.9 |
| 9 | **Eine Rechnung, eine Zeile:** Formelzeichen = Formel = Zahlen mit Einheiten = Ergebnis als eine Kette in **einer** `.fl-eq`, nicht Formel und Zahlengleichung auf zwei Zeilen. Fehlt der Platz, Umbruch nur vor einem `=` (Glieder als Inline-Formeln, `flTex` aus `physiklib.js`). Verschiedene Rechnungen bleiben getrennte Zeilen. | §2.8 |
| 10 | **Werte und Bewegung in Animationen:** dieselbe Grösse überall mit derselben Rundung (Canvas, Live-Box, Formelzeile); Voreinstellungen und Geräteknöpfe treffen die Werte der Seite exakt (sonst Regler `step="any"`); kein Punkt, der ohne Anlass selbst durchs Diagramm wandert — Momentanwerte per Regler; Beschriftungen auf Kurven mit hellem Grund, bewegliche weichen festen aus. | §5.10 |

| 11 | **Bewegte Punkte vollständig beschriften** «(8 s; 60 m)», nicht nur «s = 60 m»; **Steigungsdreiecke lesbar** — Schenkel und Δ-Werte mit Einheit nicht unter anderen Beschriftungen, bewährt: ab dem Punkt nach rechts. | §5.10 |
| 12 | **Tempo = Betrag der Geschwindigkeit** (Alltagswort, im Glossar). Wo das Vorzeichen zählt (geradlinig, Steigung, Regler für \(v\)) oder der Begriff eingeführt wird: **Geschwindigkeit**; Betrag und Richtung getrennt: **Betrag der Geschwindigkeit**. In der Kinematik durchgehend Geschwindigkeit. | §2.2 |

Neue Regeln, die der Auftraggeber ansagt, werden in STYLEGUIDE.md aufgenommen
**und** hier in der Tabelle nachgeführt.
