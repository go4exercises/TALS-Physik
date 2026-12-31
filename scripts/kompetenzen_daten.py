"""Zuordnung der Kompetenzmatrix (kompetenzen.html) — gepflegt wird NUR in den drei Dateien
kompetenzen_lg4.py (Mechanik), kompetenzen_lg5.py (Thermodynamik) und kompetenzen_lg6.py (Wellen, Elektrizitaet).

Der Wortlaut der RLP-Kompetenzen steht nicht in diesen Dateien: scripts/build-kompetenzen.py
liest ihn aus dem Block .rlp-kompetenzen der Themenseite (STYLEGUIDE §4.1). Hier steht je
Kompetenz, in der Reihenfolge des Blocks, das Material und die drei Stufen dieses Hauses.

Links sind (Text, Ziel). Ziele relativ zum Root, mit Anker; jeder Anker wird geprueft.
Spalten:  lernen         dict mit praesentation, leitprogramm, clips, themenseite
          automatisieren Liste von Links, oder ein Text, warum es nichts gibt
          verknuepfen    Liste von Links, oder (Text, Links) mit Begruendung
`uebergang` ist, was zum Ueben dient, bis es den Lernpfad gibt.
`lernpfad` (freiwillig): Liste von Links in die Spalte «Ueben», ersetzt dort «Lernpfad folgt» und den uebergang.
Stufen: (Ich kann …, Aufgabe, Loesung) fuer 1 Verstehen, 2 Anwenden, 3 Uebertragen.
Der Lehrplan kennt keine Stufen: keine Aufgabe heisst «Ziel des Lehrplans» oder «weiterfuehrend».
`verbindet` (freiwillig): weitere Kompetenz, die Stufe 3 braucht und die nicht im Wortlaut der eigenen steht,
z. B. [('4.4-3', 'Haftreibung')].
Jede Rechnung einer Stufe steht zusaetzlich in kompetenzen_pruefung.py, nur aus dem Auftrag gebildet; verify_kompetenzen.py vergleicht sie im
Pre-Flight mit der Loesung. Neue oder geaenderte Aufgabe: dort zuerst rechnen, dann --gegenprobe von Hand.
"""

import kompetenzen_lg4
import kompetenzen_lg5
import kompetenzen_lg6

# (Ueberschrift, Kurzname fuer die Auswahl, Teilgebiete)
LERNGEBIETE = [
    ('Lerngebiet 4 · Mechanik', 'Mechanik', kompetenzen_lg4.TEIL),
    ('Lerngebiet 5 · Thermodynamik', 'Thermodynamik', kompetenzen_lg5.TEIL),
    ('Lerngebiet 6 · Wellen und Elektrizität', 'Wellen und Elektrizität', kompetenzen_lg6.TEIL),
]
TEILGEBIETE = [tg for _, _, teil in LERNGEBIETE for tg in teil]
