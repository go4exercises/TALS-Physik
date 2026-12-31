r"""Lernpfad 4.2 Dynamik: nur die Aufgaben. Darstellung: scripts/build-lernpfade.py, Figuren: scripts/lernpfad_figuren.py,
Nachrechnung: scripts/verify_lernpfade.py. Alle laufen im Pre-Flight.

Massstab für das Niveau sind der RLP-BM (4.2-1, 4.2-2, 4.4-1, 4.4-3, 4.4-4, 4.4-5) und die Berufsmaturitätsprüfungen: kurze Verständnisfragen mit
Auswahl (Kern) und Rechnungen über etwa drei Schritte mit eigenem Ansatz (Vertiefung).

Eigene Aufgaben: Nichts aus Lehrbüchern oder Sammlungen übernehmen (öffentliches Repo) und keine Zahlen aus Themenseite,
Leitprogramm, Präsentation oder Kompetenzmatrix wiederholen.

Gleiche Form wie Mathe (lernpfad_s1_3.py); Physik ergänzt abschnitt, figur und figur_loesung.
Aufgabe   id (Abschnitt und Stufe: ck1 = Abschnitt C, Kern), abschnitt, kompetenz (mehrere mit «, »), stufe (kern, vertiefung,
          anwendung, zusatz), titel (neutral, verrät keine Methode), lernen (Kürzel aus LERNEN, bei Kernaufgaben Pflicht), quelle (Materialpaar aus REIBUNG),
          auftrag, figur (Ausgangsfigur, zeigt keine Kräfte), werte, teile. Nur Anwendung: niveau.
Teil      text, resultat, loesung (HTML mit MathJax), pruefung; freiwillig figur_loesung (Kräfteskizze oder Liste davon; fehlt,
          wenn die Kräfte dieselben sind wie im Teil davor) und werte. beleg (Aufgabe): Zeile zu Richtwerten ohne Reibungszahl.
werte     Grössen des Lösungswegs als Python-Ausdruck mit Einheiten: dict(m='1200*kg', a='300*N/(1200*kg)'). Der Selbsttest
          setzt sie in jede Formel ein und prüft Zahl und Einheit. Schlüssel wie im LaTeX ohne Klammern: F_ges, v_0, mu_G.
          Reine Angaben (Zahl mal Einheit) müssen im Text stehen; probe nennt Grössen, die in der Aufgabe Buchstaben bleiben.
wahl      Teil zum Antippen (Helfer w): Antworten; resultat ist die richtige. Zwei Antworten: ein Versuch, sonst mehrere. skizze=False: Aufgabe ohne Kräfteskizze im
          Lösungsweg. kraefte_gegeben=True: Die Ausgangsfigur zeigt Kräfte, weil die Aufgabe danach fragt, was folgt;
          'richtung', wenn die Beträge im Text fehlen.
pruefung  Python-Ausdruck mit Einheiten, aus dem AUFTRAG gebildet und nicht aus dem Lösungsweg abgeschrieben. Mehrere Resultate:
          Tupel. True/False ist eine Bedingung, None überspringt eine Formel. bremsweg() und anfahrt() rechnen die Bewegung in
          kleinen Zeitschritten nach.
"""
import math

from lernpfad_figuren import (FEIN, FLAECHE, GRAU, GRUEN, HOLZ, STRICH, TINTE, boden, fachwerk, feder, gedreht, gleich, graph, hang, kreis, linie, mass, mass_senkrecht,
                              person, pfeil, plan, rad, recht, spitze, svg, tempo, text, von_oben, vt, winde, winkelbogen, z, zeichen)

G = 9.81

SEITE = dict(
    datei='lernpfade/dynamik.html', nr='4.2', titel='Dynamik', matrix=['4.2', '4.4'],
    vorwissen=r'gleichmässig beschleunigte Bewegung mit \(a = \frac{\Delta v}{\Delta t}\), auch als Steigung im \(v\)-\(t\)-Diagramm. Aus der Ruhe gilt \(v = a \cdot t\), beim Bremsen bis zum Stillstand \(v_0^2 = 2 \cdot a \cdot s\).',
    praesentation='praesentationen/dynamik.html', vorlink=('Präsentation Kinematik', 'praesentationen/kinematik.html'),
    vorher='Zeichne selbst eine Kräfteskizze, bevor du rechnest.',
    skizzen=r'<strong>Kräfteskizzen im Lösungsweg:</strong> Innerhalb einer Skizze sind die Pfeile massstäblich. Pfeile mit zwei Querstrichen sind verkürzt gezeichnet, sonst wären sie zu lang. \(F_G\) und \(F_N\) sind leicht versetzt, damit man beide sieht. '
            r'Die Gesamtkraft \(F_{\text{ges}}\) steht getrennt vom Körper: Sie ist die Summe der Kräfte und keine zusätzliche Kraft.',
    rechnen=r'\(g = 9.81\;\text{m/s}^2\).', druck=r'\(g = 9.81\;\text{m/s}^2\)',
)

# Die sechs Abschnitte in fester Reihenfolge; auf der Seite steht nur, was Aufgaben hat.
# lernen: Folien der Präsentation. themenseite, werkzeuge, simulationen: Ziele aus der Kompetenzmatrix (kompetenzen_lg4.py).
ABSCHNITTE = [
    dict(id='A', titel='Kräfte erkennen, Trägheit, Wechselwirkung, Normalkraft',
         kurz=r'Welche Kräfte wirken auf einen Körper, und heben sie sich auf? Hier zeichnest und benennst du Kräfte, bevor du mit ihnen rechnest. Die Gewichtskraft ist \(F_G = m \cdot g\).',
         lernen=[3, 8, 11],
         themenseite=['themen/p4-4-statik.html#definition', 'themen/p4-2-dynamik.html#traegheit', ('Wechselwirkung', 'themen/p4-2-dynamik.html#wechselwirkung')],
         werkzeuge=['werkzeuge/freischneiden.html#aufgabe-freischneiden', 'werkzeuge/freischneiden.html#aufgabe-kraefteplan', 'werkzeuge/einheitentrainer.html#aufgabe-kraft'],
         simulationen=['simulationen/mechanik-3d.html#bahn']),
    dict(id='B', titel='Federkraft, Reibung, Luftwiderstand',
         kurz=r'Drei Kräfte, für die es eine eigene Formel gibt. Alle Körper hier ruhen oder bewegen sich mit konstanter Geschwindigkeit, die Kräfte heben sich also immer auf.',
         lernen=[2, 4, 5, 6, 7],
         themenseite=[('Federkraft', 'themen/p4-2-dynamik.html#federkraft'), 'themen/p4-2-dynamik.html#reibung'],
         werkzeuge=['werkzeuge/freischneiden.html#aufgabe-freischneiden', 'werkzeuge/formeln-umstellen.html#aufgabe-einsetzen'],
         simulationen=[('Bungee-Sprung', 'simulationen/bungee-sprung.html')]),
    dict(id='C', titel='Grundgesetz auf gerader Bahn',
         kurz='Aus den Kräften folgt die Beschleunigung, aus der Bewegung folgt die Gesamtkraft. Danach kannst du beides berechnen und auch eine einzelne gesuchte Kraft bestimmen, bei gleitenden Körpern mit Reibung.',
         lernen=[8, 9, 10, 4, 12, 13],
         themenseite=['themen/p4-2-dynamik.html#traegheit', 'themen/p4-2-dynamik.html#grundgesetz', 'themen/p4-2-dynamik.html#reibung'],
         werkzeuge=['werkzeuge/was-passiert-wenn.html#aufgabe-faktor', 'werkzeuge/freischneiden.html#aufgabe-freischneiden',
                    'werkzeuge/formeln-umstellen.html#aufgabe-einsetzen', 'werkzeuge/einheitentrainer.html#aufgabe-kraft-masse'],
         simulationen=['simulationen/mechanik-3d.html#bahn']),
    dict(id='D', titel='Schiefe Ebene',
         kurz=r'Auf einer schiefen Ebene zerlegst du die Gewichtskraft in die Hangabtriebskraft \(F_H = F_G \cdot \sin\alpha\) und eine Komponente senkrecht zur Ebene. In den Skizzen sind die Komponenten gestrichelt. '
              r'Verwechsle \(F_H\) nicht mit \(F_{\text{H,max}}\), der grössten Haftreibungskraft.',
         lernen=[15, 17],
         themenseite=['themen/p4-4-statik.html#schiefe-ebene', ('Kräfte zerlegen', 'themen/p4-2-dynamik.html#schiefe-ebene')],
         werkzeuge=['werkzeuge/freischneiden.html#aufgabe-freischneiden', 'werkzeuge/freischneiden.html#aufgabe-kraefteplan'],
         simulationen=['simulationen/schiefe-ebene.html']),
    dict(id='E', titel='Gekoppelte Körper',
         kurz='Zwei Körper sind durch eine Kupplung oder ein Seil verbunden. Dieser Abschnitt baut auf C auf und hat darum nur Vertiefungsaufgaben.',
         lernen=[14, 18], themenseite=['themen/p4-2-dynamik.html#grundgesetz'], werkzeuge=[], simulationen=[]),
    dict(id='F', titel='Kreisbewegung',
         kurz=r'Auch bei konstantem Tempo braucht eine Kreisbahn eine Gesamtkraft zum Mittelpunkt, die Zentripetalkraft \(F_z = \frac{m \cdot v^2}{r}\). Die Frage ist immer: Welche Kraft liefert sie?',
         lernen=[19, 20, 21], themenseite=['themen/p4-2-dynamik.html#kreisbewegung'], werkzeuge=['werkzeuge/freischneiden.html#aufgabe-freischneiden'],
         simulationen=['simulationen/mechanik-3d.html#karussell']),
]

# Kurztitel für die Ordnung nach Kompetenzen; eine Aufgabe steht dort bei ihrer ersten Kompetenz
KOMPETENZEN = {'4.2-1': 'Kraft, Masse und Beschleunigung', '4.2-2': 'Grundgesetz anwenden', '4.4-1': 'Kraft und Gegenkraft',
               '4.4-3': 'Gewichtskraft, Normalkraft, Reibung', '4.4-4': 'Alle Kräfte und ihre Summe', '4.4-5': 'Gleichgewicht'}

# Zum Nachlesen bei der Aufgabe dienen die Folien der Präsentation (Entscheid des Auftraggebers, 30.12.2026); die Zahl ist die Foliennummer,
# den Titel holt build-lernpfade.py aus der Präsentation.
LERNEN = {'traegheit': 8, 'gesetz': 9, 'faktor': 10, 'tram': 12, 'lift': 13, 'reibung': 4,
          'feder': 2, 'normal': 3, 'luft': 5, 'federwaage': 6, 'kiste': 7, 'wechsel': 11,
          'hang': 15, 'schlitten': 17, 'koppel': 14, 'anhaenger': 18, 'kurve': 19, 'karussell': 20, 'kuppe': 21}

# Gleitreibungszahlen und Haftreibungszahlen (Richtwerte, trocken). Gelesen am 30.12.2026 in der deutschen Wikipedia, «Reibungskoeffizient».
# Nur Paare aus dieser Tabelle verwenden, verify_lernpfade.py vergleicht jede Angabe damit.
REIBUNG = {'Holz auf Holz': 0.4, 'Stahl auf Holz': 0.4, 'Stahl auf Beton': 0.20, 'Leder auf Metall': 0.4, 'Stahl auf Stahl': 0.1,
           'blockierte Räder auf nassem Pflaster': 0.2}
# Reifen: ebenda, «max. Kraftschlussbeiwerte» nach Kuchling, trocken und nass (sauber); blockiertes Autorad: Tabelle der Gleitreibungszahlen, mit Wasser.
HAFTUNG = {'Holz auf Holz': (0.5,), 'Stahl auf Holz': (0.5,), 'Stahl auf Beton': (0.35,), 'Reifen auf Kopfsteinpflaster': (0.6, 0.4),
           'Reifen auf Kleinpflaster': (0.55, 0.3), 'Reifen auf gewalztem Schotter': (0.7, 0.5)}
QUELLE = ('Reibungszahlen: Richtwerte für trockene Oberflächen aus Rainer Müller, Klassische Mechanik, de Gruyter 2009, S. 115, zitiert nach '
          '<a href="https://de.wikipedia.org/wiki/Reibungskoeffizient" target="_blank" rel="noopener">Wikipedia, Reibungskoeffizient</a> '
          '(30.12.2026). Reifen auf Pflaster und Schotter (nass: ohne Schmutz) und blockierte Räder: ebenda nach Horst Kuchling, Taschenbuch der Physik, 1986. Gemessene Werte können deutlich abweichen.</p>\n<p>'
          'Velo: \\(c_w = 0.69\\) für eine aufrecht sitzende Person aus '
          '<a href="https://de.wikipedia.org/wiki/Strömungswiderstandskoeffizient" target="_blank" rel="noopener">Wikipedia, Strömungswiderstandskoeffizient</a>. Die Rollreibungskraft '
          'passt zu den Werten für 40 mm breite Reifen auf Asphalt aus <a href="https://de.wikipedia.org/wiki/Rollwiderstand" target="_blank" rel="noopener">Wikipedia, Rollwiderstand</a> '
          '(beide 30.12.2026). Longboard: \\(c_w = 0.78\\) für eine stehende Person, ebenda. Stirnflächen, Luftdichte und die Rollreibung des Longboards sind Annahmen.</p>\n<p>'
          'Elektroauto: \\(c_w = 0.23\\) nach Herstellerangaben für mehrere neuere Modelle, gesammelt in <a href="https://de.wikipedia.org/wiki/Portal:Auto_und_Motorrad/Luftwiderstandsbeiwert" target="_blank" rel="noopener">Wikipedia, Luftwiderstandsbeiwert</a>. '
          'Rollreibungszahlen für Autoreifen auf Asphalt und Schotter: Wikipedia, Rollwiderstand. Ladung sichern: nach vorne mit 80 % der Gewichtskraft (VDI 2700), aus '
          '<a href="https://de.wikipedia.org/wiki/Ladungssicherung" target="_blank" rel="noopener">Wikipedia, Ladungssicherung</a> (alle 31.12.2026). Alle übrigen Daten der Aufgaben sind frei gewählt.')

# (Abschnitt, Stufe): (Aufgaben, Teilaufgaben) nach dem Auftrag vom 30.12.2026; Richtwerte, im Kern dürfen es mehr sein
UMFANG = {('A', 'kern'): (6, 16), ('A', 'vertiefung'): (1, 2), ('B', 'kern'): (6, 22), ('B', 'vertiefung'): (2, 4),
          ('C', 'kern'): (7, 14), ('C', 'vertiefung'): (3, 6), ('D', 'kern'): (4, 8), ('D', 'vertiefung'): (3, 6),
          ('E', 'vertiefung'): (4, 10), ('F', 'kern'): (4, 8), ('F', 'vertiefung'): (2, 4),
          ('', 'anwendung'): (8, 20), ('', 'zusatz'): (5, 10)}

# Minuten je Teilaufgabe mit Kräfteskizze (Annahme, nicht erprobt); Teile zum Ankreuzen zählen WAHL_MINUTEN
MINUTEN = dict(kern=4, vertiefung=6, anwendung=8, zusatz=10)
WAHL_MINUTEN = 2


def t(text, resultat, loesung, pruefung, **mehr):
    return dict(text=text, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


def w(text, wahl, resultat, loesung, pruefung, **mehr):
    """Teil zum Ankreuzen: wahl sind die Antworten, resultat ist die richtige; pruefung rechnet sie aus."""
    return dict(text=text, wahl=wahl, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


RF = ('Richtig', 'Falsch')
TEMPO = ('wird schneller', 'bleibt gleich schnell', 'wird langsamer')
GROSS = ('grösser', 'gleich gross', 'kleiner')
ARTEN = ('Gewichtskraft', 'Normalkraft', 'Reibungskraft', 'Seilkraft')
SKIZZEN = ('Skizze 1', 'Skizze 2', 'Skizze 3')
WOHIN = ('nach vorne', 'nach hinten', 'nach links', 'nach rechts', 'gar nicht')
PFEILE = ('Pfeil 1', 'Pfeil 2', 'Pfeil 3', 'Pfeil 4')
ZENTRI = ('Gewichtskraft', 'Normalkraft', 'Haftreibung', 'Seilkraft')
FAKTOR = ('ein Viertel', 'halb so gross', 'gleich gross', 'doppelt so gross', 'viermal so gross')
REIBARTEN = ('Haftreibung', 'Gleitreibung', 'Rollreibung')


# ── Ausgangsfiguren ───────────────────────────────────────────────────────────────────────────────
def f_luftkissen():
    s = boden(-10, 340)
    s += recht(100, -14, 150, 6, GRAU) + ''.join(recht(x, -8, 26, 7, FEIN, GRAU, 3) for x in (106, 162, 218))
    s += recht(108, -84, 134, 70) + recht(122, -72, 48, 34, '#fff', GRAU) + kreis(196, -55, 13, '#fff', GRAU) + recht(222, -72, 10, 44, '#fff', GRAU)
    s += person(108) + text(175, -92, 'Maschine') + linie(240, -4.5, 264, -20, GRAU, 1.2) + text(268, -20, 'Luftkissen', 'start', gr=13)
    return svg(s, -14, -108, 344, 14, 'Eine Person schiebt eine Maschine, die auf Luftkissen über dem ebenen Boden schwebt.')


def f_stapler():
    def stapler(x, blass=False):
        o = ' opacity="0.35"' if blass else ''
        dick = f' stroke="{GRAU}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
        s = f'<g{o} transform="translate({x} 0)">' + linie(20, -58, 20, -38, GRAU, 4)                                     # Rückenlehne
        s += f'<polyline points="27,-54 27,-37 38,-37"{dick} stroke-width="7"/><polyline points="28,-51 34,-45 41,-47"{dick} stroke-width="4"/>'
        s += kreis(27, -65, 6, GRAU, GRAU) + linie(40, -51, 45, -38, TINTE, 2)                                              # Kopf, Lenkrad
        s += recht(0, -36, 58, 27, '#d9a441', TINTE, 5) + linie(9, -36, 13, -80, GRAU, 3) + linie(53, -36, 47, -80, GRAU, 3) + linie(8, -80, 52, -80, GRAU, 4)
        s += recht(60, -90, 5, 86, GRAU, GRAU, 1) + linie(67.5, -34, 67.5, -5, TINTE, 3) + linie(66, -5.5, 102, -5.5, TINTE, 3)  # Mast, Gabel
        return s + recht(70, -47, 32, 39.5, HOLZ) + rad(12, 8.5) + rad(46, 11) + '</g>'
    s = boden(-10, 316) + stapler(0) + stapler(196, True) + tempo(114, -56, 46, '0')
    s += text(254, -98, 'Stillstand', farbe=GRAU, gr=13) + mass(102, 298, 26, '2.50 m')
    return svg(s, -14, -114, 320, 54, 'Ein Gabelstapler mit Ladung fährt nach rechts und steht nach 2.50 Metern still.')


def f_lift():
    s = linie(0, -186, 0, 8, GRAU, 3) + linie(130, -186, 130, 8, GRAU, 3) + boden(-12, 142, 8)                             # Schacht mit Führungsschienen
    s += recht(-12, -192, 154, 7, GRAU) + kreis(76, -209, 11, FLAECHE) + kreis(76, -209, 7, 'none', FEIN, 1.4)               # Decke, Trommel
    s += linie(65, -209, 65, -140, TINTE, 2.2) + linie(62, -192, 76, -209, GRAU, 4) + linie(90, -192, 76, -209, GRAU, 4) + kreis(76, -209, 3, TINTE)
    s += ''.join(recht(x, y, 9, 9, GRAU, GRAU, 1) for x in (1, 120) for y in (-134, -22)) + recht(10, -138, 110, 126, '#fff', TINTE, 2, 2.4)
    s += recht(58, -144, 14, 6, GRAU, GRAU, 1) + recht(26, -25, 78, 12, '#cfd8e2') + recht(36, -83, 58, 58, HOLZ) + linie(65, -83, 65, -68, GRAU, 1.2)
    s += text(65, -46, 'Kiste') + text(65, -114, 'Lift') + linie(98, -19, 146, -19, GRAU, 1.2) + kreis(98, -19, 2, GRAU, GRAU) + text(150, -14, 'Waage', 'start')
    return svg(s, -18, -226, 200, 22, 'Eine Kiste steht im Warenlift auf einer Waage. Der Lift hängt an einem Seil.')


def f_rollcontainer():
    s = boden(-10, 220) + recht(100, -108, 84, 92, '#fff', GRAU) + ''.join(linie(x, -108, x, -16, GRAU, 1.2) for x in (121, 142, 163))
    s += recht(108, -62, 34, 46, HOLZ) + recht(144, -48, 34, 32, FLAECHE) + recht(97, -18, 90, 5, GRAU) + rad(110, 6) + rad(174, 6) + person(100)
    return svg(s, -14, -114, 224, 14, 'Eine Person schiebt einen beladenen Rollcontainer über den ebenen Boden.')


def f_balken():
    s = boden(-10, 312) + recht(6, -30, 180, 29, HOLZ) + linie(6, -20, 186, -20, '#b98f55', 1) + linie(6, -10, 186, -10, '#b98f55', 1)
    s += linie(186, -15, 278, -15, TINTE, 2.4) + kreis(187, -15, 3, TINTE) + winde(278, -15) + text(224, -23, 'Seil') + text(96, -40, 'Balken') + text(278, -50, 'Winde')
    return svg(s, -14, -66, 316, 14, 'Ein Holzbalken liegt auf dem Holzboden. Ein waagrechtes Seil führt nach rechts zu einer Winde.')


def f_foerderband():
    s = boden(-10, 324, 62) + linie(14, 16, 14, 61, GRAU, 5) + linie(82, 16, 82, 61, GRAU, 5) + recht(0, 0, 96, 20, '#fff', TINTE, 10, 3)
    s += ''.join(kreis(x, 10, 6.5, FLAECHE, GRAU) for x in (11, 29.5, 48, 66.5, 85))
    s += linie(118, 8, 118, 61, GRAU, 5) + linie(296, 8, 296, 61, GRAU, 5) + recht(102, 0, 210, 8, '#cfd8e2') + recht(106, -39, 42, 38, HOLZ)
    s += linie(127, -39, 127, -28, GRAU, 1.2) + tempo(156, -20, 48, '0') + text(46, -10, 'Förderband', gr=13) + text(207, 26, 'Stahltisch', gr=13) + mass(148, 312, -58, '')
    s += text(230, -66, '1.00 m')
    return svg(s, -14, -86, 328, 76, 'Eine Holzkiste liegt am Anfang eines waagrechten Stahltischs und rutscht nach rechts. Links davon endet das Förderband. Von der Vorderseite der Kiste bis zur Tischkante sind es 1.00 Meter.')


def f_hubplattform():
    s = boden(-24, 124) + recht(24, -178, 8, 177, GRAU, GRAU, 0) + recht(-12, -186, 98, 7, GRAU)                              # Mast, Ausleger
    for x in (4, 64):
        s += linie(x, -180, x, -165, GRAU, 4) + kreis(x, -165, 9, FLAECHE)
    s += kreis(4, -17, 9, FLAECHE) + linie(-9, -5, 4, -17, GRAU, 4) + linie(17, -5, 4, -17, GRAU, 4) + recht(-14, -6, 36, 5, GRAU)
    s += f'<path d="M73 -124 V-165 A9 9 0 0 0 64 -174 H4 A9 9 0 0 0 -5 -165 V-17" fill="none" stroke="{TINTE}" stroke-width="2.2"/>'
    s += ''.join(kreis(x, y, 2.6, TINTE) for x, y in ((4, -165), (64, -165), (4, -17)))
    s += recht(38, -124, 70, 66, 'none', GRAU, 2, 4) + recht(67, -130, 12, 7, GRAU) + recht(50, -66, 46, 6, '#b98f55') + recht(53, -102, 40, 36, HOLZ)
    s += recht(34, -60, 78, 9, GRAU) + recht(19, -76, 18, 27, '#8d8069') + text(74, -34, 'Hubplattform', gr=13) + text(80, -142, 'Seil', 'start', gr=13)
    return svg(s, -28, -192, 128, 14, 'Ein Seil läuft von einer Winde am Boden über zwei Rollen zu einer Hubplattform mit Palette. Die Plattform fährt an einem Mast senkrecht nach oben.')


def f_pruefkoerper():
    s = boden(-10, 300) + recht(-10, -6, 310, 6, HOLZ, TINTE, 0, 1.2) + ''.join(linie(x, -6, x, 0, '#b98f55', 1) for x in (68, 146, 224))
    s += recht(6, -40, 46, 34, HOLZ) + text(29, -18, 'm', mehr=' font-style="italic" font-family="var(--serif)"')
    s += recht(236, -40, 46, 34, 'none', GRAU, 2, 1.4, STRICH) + tempo(60, -24, 52, '0') + text(259, -47, 'Stillstand', farbe=GRAU, gr=13)
    s += mass(29, 259, 25, '') + zeichen(144, 44, 's', anker='middle')
    return svg(s, -14, -64, 304, 52, 'Ein Prüfkörper der Masse m gleitet mit der Anfangsgeschwindigkeit v0 nach rechts und steht nach der Strecke s still.')


def f_traeger():
    s = boden(-10, 320) + recht(4, -40, 176, 39, '#d5dbe2') + recht(4, -40, 176, 6, '#aab4bf', TINTE, 1) + recht(4, -7, 176, 6, '#aab4bf', TINTE, 1)
    s += linie(180, -20, 282, -20, TINTE, 2.4) + kreis(181, -20, 3, TINTE) + winde(282, -20, 14)
    s += text(92, -48, 'Stahlträger') + text(222, -28, 'Seil') + text(282, -58, 'Seilwinde')
    return svg(s, -14, -74, 326, 14, 'Ein Stahlträger liegt auf dem Betonboden. Ein waagrechtes Seil führt nach rechts zu einer Seilwinde.')


def f_kran():
    s = boden(-10, 222) + recht(24, -7, 32, 6, GRAU) + fachwerk(40, -7, 40, -152, 14, 10)                                    # Turm
    s += linie(33, -164, 40, -198, GRAU, 2.6) + linie(47, -164, 40, -198, GRAU, 2.6)                                         # Turmspitze
    s += linie(40, -198, 158, -166, GRAU, 1.8) + linie(40, -198, 2, -164, GRAU, 1.8) + kreis(40, -198, 2.4, GRAU, GRAU)      # Abspannung
    s += fachwerk(47, -159, 206, -159, 11, 18) + fachwerk(33, -159, -6, -159, 11, 4) + recht(31, -166, 18, 14, GRAU)         # Ausleger, Gegenausleger
    s += recht(-6, -153, 20, 22, '#aab4bf') + recht(49, -152, 17, 17, '#fff', GRAU, 2, 2.4) + recht(53, -149, 10, 7, '#cfd8e2', GRAU, 1, 1)
    s += recht(131, -153, 18, 5, TINTE) + linie(140, -148, 140, -92, TINTE, 2.2) + recht(135, -93, 10, 9, GRAU)              # Laufkatze, Seil, Haken
    s += linie(140, -84, 113, -60, TINTE, 1.6) + linie(140, -84, 167, -60, TINTE, 1.6) + kreis(140, -84, 2.4, TINTE)
    s += recht(106, -60, 68, 26, '#cfd3d6') + kreis(113, -60, 2, TINTE) + kreis(167, -60, 2, TINTE)
    s += text(148, -116, 'Seil', 'start') + text(181, -42, 'Betonelement', 'start')
    return svg(s, -14, -206, 276, 14, 'Ein Betonelement hängt am Seil eines Baukrans.')


# ── Ausgangsfiguren zu A ──────────────────────────────────────────────────────────────────────────
def f_werkbank():
    s = boden(-10, 200) + linie(14, -52, 14, -1, GRAU, 6) + linie(176, -52, 176, -1, GRAU, 6) + linie(14, -16, 176, -16, GRAU, 3) + recht(0, -60, 190, 9, HOLZ)
    s += f'<path d="M80 -92 V-104 H112 V-92" fill="none" stroke="{TINTE}" stroke-width="3.4" stroke-linejoin="round"/>' + recht(60, -92, 72, 32, '#c9543f', TINTE, 3)
    s += linie(60, -82, 132, -82, TINTE, 1.2) + recht(90, -86, 12, 8, '#efeade', TINTE, 1, 1.1)
    s += text(-6, -144, 'a)', 'start', mehr=' font-weight="600"') + text(142, -76, '12.0 kg', 'start', gr=13)
    return svg(s, -14, -162, 214, 14, 'Teil a: Ein Werkzeugkoffer steht auf einer Werkbank.')


def f_hallenkran():
    s = boden(-10, 200) + recht(4, -126, 9, 125, GRAU, GRAU, 0) + recht(177, -126, 9, 125, GRAU, GRAU, 0) + recht(-2, -134, 194, 9, '#aab4bf')            # Säulen, Träger
    s += recht(80, -125, 30, 8, TINTE)
    s += f'<line x1="95" y1="-117" x2="95" y2="-71" stroke="{TINTE}" stroke-width="3.6" stroke-dasharray="6 2.4"/>'
    s += f'<path d="M95 -72 a5 5 0 1 1 -0.1 0" fill="none" stroke="{TINTE}" stroke-width="2.4"/>'
    s += recht(66, -61, 58, 34, '#8fa3b5') + ''.join(linie(x, -56, x, -32, GRAU, 1.4) for x in (76, 84, 92, 100, 108)) + recht(124, -48, 12, 8, '#d5dbe2')
    s += recht(72, -27, 10, 5, GRAU) + recht(108, -27, 10, 5, GRAU)
    s += text(-6, -144, 'b)', 'start', mehr=' font-weight="600"') + text(139, -38, '80 kg', 'start', gr=13) + text(103, -90, 'Kette', 'start', gr=13)
    return svg(s, -14, -162, 214, 14, 'Teil b: Ein Elektromotor hängt an der Kette eines Hallenkrans.')


def f_strohballen():
    s = boden(-10, 252) + recht(6, -48, 92, 47, '#ead9a0') + ''.join(linie(x, -48, x, -1, '#b98f55', 1.6) for x in (28, 52, 76))
    s += linie(98, -24, 216, -24, TINTE, 2.4) + kreis(99, -24, 3, TINTE) + winde(216, -24)
    s += text(-6, -144, 'c)', 'start', mehr=' font-weight="600"') + text(52, -56, '250 kg', gr=13) + text(156, -32, 'Seil', gr=13) + text(216, -58, 'Winde', gr=13)
    return svg(s, -14, -162, 256, 14, 'Teil c: Ein Strohballen wird von einer Winde an einem waagrechten Seil über den Boden gezogen.')


def f_ball():
    weg = lambda u: (30 + 100 * u, -(64 + 105 * u - 42 * u * u))
    x, y = weg(0.75)
    n = math.hypot(100, 105 - 63)
    s = boden(-10, 200) + kreis(14, -76, 8, GRAU, GRAU)
    st = f' stroke="{GRAU}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    s += f'<polyline points="12,-62 12,-34 4,-4 9,-4"{st} stroke-width="7"/><polyline points="12,-34 21,-4 26,-4"{st} stroke-width="7"/><polyline points="12,-58 22,-52 30,-62"{st} stroke-width="5"/>'
    s += '<polyline points="' + ' '.join('{:.1f},{:.1f}'.format(*weg(i / 20)) for i in range(1, 16)) + f'" fill="none" stroke="{GRAU}" stroke-width="1.6"{STRICH}/>'
    s += pfeil(x, y, 44 * 100 / n, -44 * 42 / n, GRUEN, 2.2) + kreis(x, y, 9, '#e9b84a') + zeichen(x + 47, y - 20, 'v', farbe=GRUEN)
    s += text(-6, -144, 'd)', 'start', mehr=' font-weight="600"') + text(x + 2, y + 27, '0.40 kg', gr=13)
    return svg(s, -14, -162, 214, 14, 'Teil d: Ein geworfener Ball fliegt schräg nach oben.')


def f_tram():
    s = recht(0, -38, 262, 76, '#fff', TINTE, 12, 2.4) + linie(244, -26, 244, 26, GRAU, 2)
    s += ''.join(recht(x, y, 17, 19, '#cfd8e2', GRAU, 4) for x in (14, 40, 66, 92, 164, 190, 216) for y in (-33, 14))
    s += recht(124, -10, 24, 20, '#c9543f', TINTE, 3) + ''.join(kreis(x, y, 2.2, TINTE) for x in (127, 145) for y in (-12, 12))
    s += linie(136, 14, 136, 54, GRAU, 1.2) + text(136, 68, 'Koffer') + tempo(268, 0, 46)
    return svg(s, -6, -46, 326, 76, 'Ein Tram von oben. Es fährt nach rechts. Im Gang steht frei ein Koffer auf Rollen.')


def f_stuehle():
    def platz(x, r, farbe):
        st = f' stroke-linecap="round" stroke-linejoin="round" fill="none"'
        P = lambda *p: ' '.join(f'{x + r * a},{-b}' for a, b in p)
        s = linie(x, -40, x, -12, TINTE, 4) + linie(x - 21, -10, x + 21, -10, TINTE, 4) + ''.join(kreis(x + d, -4.5, 4, TINTE) for d in (-19, 0, 19))
        s += linie(x - 20, -42, x + 20, -42, TINTE, 6, ' stroke-linecap="round"') + f'<polyline points="{P((-17, 44), (-23, 58), (-22, 84))}" stroke="{TINTE}" stroke-width="5"{st}/>'
        s += f'<polyline points="{P((-7, 51), (22, 51), (24, 22), (31, 20))}" stroke="{farbe}" stroke-width="8"{st}/>'                      # Beine, Füsse frei über dem Boden
        s += f'<polyline points="{P((-7, 51), (-5, 86))}" stroke="{farbe}" stroke-width="11"{st}/>' + kreis(x - r * 2, -104, 10, farbe, farbe)
        return s + f'<polyline points="{P((-4, 84), (20, 78), (48, 80))}" stroke="{farbe}" stroke-width="5"{st}/>'
    s = boden(-10, 200) + platz(44, 1, GRAU) + platz(142, -1, '#8d8069') + text(44, -122, 'Person 1') + text(142, -122, 'Person 2')
    return svg(s, -14, -138, 204, 14, 'Zwei Personen sitzen sich auf Bürostühlen mit Rollen gegenüber. Ihre Hände berühren sich, die Füsse sind in der Luft.')


def f_eimer():
    s = boden(-10, 150) + f'<path d="M44 -58 Q70 -112 96 -58" fill="none" stroke="{TINTE}" stroke-width="2"/>' + recht(62, -88, 16, 6, GRAU, TINTE, 3, 1)
    s += f'<polygon points="42,-60 98,-60 92,-1 48,-1" fill="{FLAECHE}" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/>' + recht(39, -65, 62, 7, '#aab4bf')
    s += f'<polygon points="45.2,-46 94.8,-46 92.6,-20 47.4,-20" fill="#d9a441" stroke="{GRAU}" stroke-width="1"/>' + text(70, -28, 'Farbe', gr=13)
    return svg(s, -14, -106, 154, 14, 'Ein Farbeimer mit Henkel steht auf dem Boden.')


def f_harassen():
    def harasse(y, masse, farbe):
        s = recht(30, y - 50, 100, 49, farbe, TINTE, 3) + recht(66, y - 44, 28, 8, '#fff', TINTE, 4, 1.2)
        s += ''.join(recht(x, y - 32, 18, 25, '#fff', GRAU, 2, 1.1) + recht(x + 5, y - 26, 8, 18, '#6f8f5f', GRAU, 2, 0.8) + recht(x + 7.2, y - 31, 3.6, 6, '#6f8f5f', GRAU, 0, 0.8) for x in (36, 59, 82, 105))
        return s + text(140, y - 20, masse, 'start')
    s = boden(-10, 210) + harasse(0, '18.0 kg', '#d98c5f') + harasse(-50, '12.0 kg', '#e0a57f')
    return svg(s, -14, -108, 214, 14, 'Zwei Harassen mit Flaschen stehen übereinander auf dem Boden.')


# ── Ausgangsfiguren zu B ──────────────────────────────────────────────────────────────────────────
def f_ampel():
    """4 Bildpunkte je Zentimeter Federlänge."""
    s = recht(-4, -8, 268, 8, '#8d8069', TINTE, 0) + feder(80, 0, 96) + kreis(80, 96, 2.6, TINTE) + feder(196, 0, 128) + kreis(196, 128, 2.6, TINTE)
    s += linie(196, 128, 172, 160, TINTE, 1.6) + linie(196, 128, 220, 160, TINTE, 1.6)
    s += ''.join(kreis(x, y, 7.5, '#5f8a4e', '#41633a', 1) for x, y in ((178, 157), (191, 152), (204, 153), (215, 158))) + ''.join(kreis(x, y, 3, '#c9543f', '#c9543f') for x, y in ((183, 151), (199, 148), (211, 153)))
    s += f'<path d="M167 160 H225 L217 190 H175 Z" fill="#c9824f" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    s += mass_senkrecht(56, 0, 96, '24.0 cm') + mass_senkrecht(166, 0, 128, '32.0 cm') + text(80, 116, 'unbelastet', gr=13) + text(196, 208, 'mit Blumenampel', gr=13)
    return svg(s, -8, -14, 268, 216, 'Links hängt eine unbelastete Feder von 24.0 Zentimetern Länge. Rechts trägt dieselbe Feder eine Blumenampel und ist 32.0 Zentimeter lang.')


def f_schrank():
    s = boden(-10, 230) + recht(100, -138, 80, 132, '#d5dbe2', TINTE, 2, 2) + linie(140, -138, 140, -6, TINTE, 1.4) + recht(104, -6, 9, 5, TINTE, TINTE, 0) + recht(167, -6, 9, 5, TINTE, TINTE, 0)
    s += recht(133, -80, 3, 16, TINTE, TINTE, 1) + recht(144, -80, 3, 16, TINTE, TINTE, 1)
    s += ''.join(linie(x, y, x + 20, y, GRAU, 1.2) for x in (110, 150) for y in (-126, -121, -116)) + person(100) + text(190, -84, 'Stahlschrank', 'start', gr=13)
    return svg(s, -14, -146, 276, 14, 'Eine Person schiebt einen Stahlschrank über einen Betonboden.')


def f_messung():
    s = boden(-10, 268) + recht(-10, -6, 278, 6, HOLZ, TINTE, 0, 1.2) + ''.join(linie(x, -6, x, 0, '#b98f55', 1) for x in (60, 130, 200)) + recht(8, -38, 52, 32, HOLZ)
    s += linie(60, -26, 116, -26, TINTE, 1.8) + recht(114, -35, 48, 18, '#fff', TINTE, 4) + text(138, -21.5, 'N', gr=13) + linie(162, -26, 232, -26, TINTE, 1.8) + kreis(61, -26, 2.4, TINTE)
    s += f'<g transform="translate(0 -6)">{winde(232, -20, 9)}</g>' + text(34, -46, 'Holzklotz', gr=13) + text(138, -43, 'Kraftmesser', gr=13) + text(232, -48, 'Winde', gr=13)
    return svg(s, -14, -64, 272, 14, 'Eine kleine Winde zieht einen Holzklotz an einer waagrechten Schnur über ein Holzbrett. In der Schnur sitzt ein Kraftmesser.')


def f_velo():
    st = ' stroke-linecap="round" stroke-linejoin="round" fill="none"'
    zug = lambda p, farbe, b: '<polyline points="' + ' '.join(f'{x},{y}' for x, y in p) + f'" stroke="{farbe}" stroke-width="{b}"{st}/>'
    s = boden(-10, 216)
    for x in (44, 138):
        s += kreis(x, -27, 26, 'none', TINTE, 2.8) + ''.join(linie(x + 25 * math.cos(w), -27 + 25 * math.sin(w), x - 25 * math.cos(w), -27 - 25 * math.sin(w), FEIN, 0.8) for w in (0.3, 0.82, 1.35, 1.87, 2.4, 2.92)) + kreis(x, -27, 3, TINTE)
    s += zug([(84, -27), (78, -46), (89, -57)], '#8d8069', 7) + zug([(89, -57), (71, -88)], '#8d8069', 8)                                          # hinteres Bein
    s += zug([(44, -27), (84, -27), (73, -74), (44, -27)], '#b85a00', 3.2) + zug([(84, -27), (123, -72), (75, -68)], '#b85a00', 3.2)
    s += zug([(121, -80), (124, -70), (138, -27)], '#b85a00', 3.2) + zug([(73, -74), (71, -82)], TINTE, 3) + zug([(63, -83), (80, -83)], TINTE, 5) + zug([(121, -80), (120, -89), (129, -90)], TINTE, 3)
    s += kreis(84, -27, 7, 'none', TINTE, 2) + zug([(84, -40), (84, -27), (86, -13)], TINTE, 2.4) + zug([(81, -13), (92, -13)], TINTE, 3)
    s += zug([(71, -90), (98, -60), (87, -17), (94, -16)], GRAU, 8) + zug([(71, -92), (95, -126)], GRAU, 12) + zug([(94, -122), (108, -104), (126, -92)], GRAU, 5) + kreis(105, -142, 9.5, GRAU, GRAU)
    s += f'<path d="M94 -145 a11 11 0 0 1 22 -1 z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.2"/>' + tempo(168, -62, 44)
    return svg(s, -14, -166, 220, 14, 'Eine Person fährt auf einem Velo auf ebener Strasse nach rechts.')


def f_brett():
    s = boden(-10, 170) + recht(118, -132, 14, 131, HOLZ, TINTE, 0) + ''.join(linie(118, y, 132, y, '#b98f55', 1) for y in (-104, -76, -48, -20)) + recht(106, -96, 12, 80, '#d2ab72')
    s += person(105) + text(140, -80, 'Holzwand', 'start', gr=13) + text(100, -104, 'Brett', 'end', gr=13)
    return svg(s, -14, -138, 206, 14, 'Eine Person drückt ein Holzbrett waagrecht gegen eine senkrechte Holzwand. Das Brett berührt den Boden nicht.')


def f_kipper():
    s = boden(-10, 288) + recht(30, -34, 220, 8, GRAU)
    s += linie(118, -34, 118 + 14, -66, '#aab4bf', 7) + linie(118, -34, 118 + 14, -66, TINTE, 1.2)                         # Hydraulikzylinder
    bruecke = recht(-6, -6, 158, 6, '#aab4bf') + recht(146, -46, 6, 42, '#aab4bf') + recht(52, -36, 48, 29.5, HOLZ) + linie(52, -21, 100, -21, '#b98f55', 1)
    s += gedreht(44, -35, 20, bruecke) + kreis(44, -35, 4, TINTE) + winkelbogen(44, -35, 20, 50)
    s += f'<path d="M206 -26 V-92 H236 L252 -62 V-26 Z" fill="#8fa3b5" stroke="{TINTE}" stroke-width="1.6"/><path d="M216 -84 H233 L243 -64 H216 Z" fill="#fff" stroke="{GRAU}" stroke-width="1.2"/>'
    s += rad(66, 14) + rad(98, 14) + rad(228, 14)
    return svg(s, -14, -140, 292, 14, 'Ein Kipplaster hebt seine Ladebrücke an. Darauf liegt eine Kiste. Der Winkel zwischen Brücke und Boden heisst Alpha.')


def f_rollenbahn():
    w, L = 12, 262
    c, sn = math.cos(math.radians(w)), math.sin(math.radians(w))
    x0, y0 = 62, -40
    s = boden(-10, 338)
    for u in (40, 215):                                          # Stützen
        s += linie(x0 + u * c, y0 - u * sn, x0 + u * c, -1, GRAU, 5)
    bahn = ''.join(kreis(u, -7, 5, FLAECHE, GRAU, 1.4) for u in range(8, L, 13)) + recht(0, -4, L, 7, '#aab4bf')
    bahn += recht(190, -50, 48, 37.5, HOLZ) + linie(214, -50, 214, -38, GRAU, 1.2)
    s += gedreht(x0, y0, w, bahn) + recht(0, -47, 60, 8, '#cfd8e2') + linie(10, -39, 10, -1, GRAU, 5) + linie(52, -39, 52, -1, GRAU, 5)
    s += linie(x0, y0 + 3, x0 + 92, y0 + 3, TINTE, 1, STRICH) + winkelbogen(x0, y0 + 3, w, 72, '12°')
    u, v = 208, 64
    s += text(x0 + u * c - v * sn, y0 - u * sn - v * c, 'Paket') + text(30, -56, 'Tisch', gr=13)
    return svg(s, -14, -166, 342, 14, 'Ein Paket liegt auf einer Rollenbahn, die um 12 Grad geneigt ist. Unten schliesst ein Tisch an.')


def f_betonrampe():
    w, L = 12, 270
    c, sn = math.cos(math.radians(w)), math.sin(math.radians(w))
    s = boden(-24, L * c + 40) + f'<polygon points="0,0 {L * c:.1f},{-L * sn:.1f} {L * c:.1f},0" fill="#d9d6cf" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    kiste = recht(150, -35, 66, 34, '#aab4bf') + recht(147, -40, 72, 6, '#8fa3b5') + recht(177, -47, 12, 7, 'none', TINTE, 2, 2) + recht(179, -36, 8, 9, FEIN, GRAU)
    s += gedreht(0, 0, w, kiste) + winkelbogen(0, 0, w, 78, '12°') + text(196, -14, 'Beton', gr=13)
    u, v = 183, 58
    s += text(u * c - v * sn, -u * sn - v * c, 'Werkzeugkiste')
    return svg(s, -28, -118, L * c + 44, 14, 'Eine Werkzeugkiste aus Stahl steht auf einer Betonrampe mit 12 Grad Neigung.')


def f_schraegaufzug():
    w, L = 60, 226
    c, sn = math.cos(math.radians(w)), math.sin(math.radians(w))
    s = boden(-34, 236) + recht(118, -168, 92, 167, '#fff') + f'<polygon points="97,-163 164,-212 231,-163" fill="#c98b6b" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    s += recht(147, -130, 34, 38, '#cfd8e2') + linie(164, -130, 164, -92, GRAU, 1.2) + recht(147, -62, 34, 61, HOLZ)
    schiene = recht(0, -3, L, 6, '#aab4bf') + recht(L - 14, -15, 16, 12, GRAU) + kreis(L - 6, -20, 8, FLAECHE) + kreis(L - 6, -20, 3, TINTE)     # Winde oben
    schiene += linie(133, -12.5, L - 6, -12.5, TINTE, 2.2)
    schiene += kreis(98, -8, 5, GRAU) + kreis(126, -8, 5, GRAU) + recht(90, -17, 44, 5, GRAU) + recht(88, -46, 5, 32, GRAU)
    schiene += ''.join(recht(94 + 9 * i, -40, 8, 23, '#c98b6b', TINTE, 1, 1.1) for i in range(4))
    s += gedreht(0, 0, w, schiene)
    s += winkelbogen(0, 0, w, 46, '60°')
    return svg(s, -38, -222, 240, 14, 'Ein Schrägaufzug mit 60 Grad Neigung führt an einem Haus zum Dach. Auf dem Schlitten liegen Ziegel, ein Seil zieht ihn entlang der Schiene nach oben.')


def f_holzrutsche():
    w, L = 35, 236
    c, sn = math.cos(math.radians(w)), math.sin(math.radians(w))
    s = boden(-24, 270) + recht(L * c - 12, -127, 76, 126, '#e8e4da', r=0) + linie(L * c * 0.52, -L * sn * 0.52, L * c * 0.52, -1, GRAU, 6)
    s += gedreht(0, -2, w, recht(0, -7, L, 8, HOLZ) + recht(158, -41, 46, 34, '#d2ab72') + linie(158, -24, 204, -24, '#a67c45', 1.2) + linie(181, -41, 181, -7, '#a67c45', 1.2))
    s += winkelbogen(4, -1, w, 52, '35°') + text(L * c + 30, -58, 'Rampe', gr=13)
    return svg(s, -28, -182, 274, 14, 'Eine Holzkiste liegt oben auf einer Holzrutsche, die mit 35 Grad Neigung von einer Laderampe zum Boden führt.')


def f_kehrichtwagen():
    w, L = math.degrees(math.atan(0.12)), 322
    c, sn = math.cos(math.radians(w)), math.sin(math.radians(w))
    s = f'<polygon points="0,0 {L * c:.1f},{-L * sn:.1f} {L * c:.1f},0" fill="#d9d6cf" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    wagen = recht(76, -22, 160, 7, GRAU) + f'<path d="M84 -22 L74 -44 L88 -88 H188 V-22 Z" fill="#d98a3d" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    wagen += linie(108, -88, 108, -22, GRAU, 1.4) + linie(148, -88, 148, -22, GRAU, 1.4) + recht(66, -34, 12, 10, GRAU)
    wagen += f'<path d="M193 -15 V-76 H222 L236 -48 V-15 Z" fill="#fff" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/><path d="M203 -70 H219 L229 -48 H203 Z" fill="#cfd8e2" stroke="{GRAU}" stroke-width="1.2"/>'
    s += gedreht(0, 0, w, wagen + rad(106, 12) + rad(134, 12) + rad(214, 12) + pfeil(252, -40, 44, 0, GRUEN, 2.2))
    s += zeichen(276 * c + 47 * sn, -276 * sn - 48, 'v', '', 'middle', GRUEN)
    return svg(s, -10, -132, L * c + 10, 10, 'Ein Kehrichtwagen fährt eine ansteigende Strasse hinauf.')


def f_klotz_rampe():
    w, L = 33, 236
    c, sn = math.cos(math.radians(w)), math.sin(math.radians(w))
    s = boden(-24, L * c + 24) + f'<polygon points="0,0 {L * c:.1f},{-L * sn:.1f} {L * c:.1f},0" fill="{HOLZ}" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    s += gedreht(0, 0, w, recht(70, -31, 44, 30, '#d2ab72') + linie(70, -16, 114, -16, '#a67c45', 1.2) + pfeil(122, -16, 50, 0, GRUEN, 2.2))
    u, v = 146, 24
    s += zeichen(u * c - v * sn - 4, -u * sn - v * c, 'v', '0', 'middle', GRUEN) + winkelbogen(0, 0, w, 40, '33°')
    return svg(s, -28, -150, L * c + 28, 14, 'Ein Holzklotz auf einer Holzrampe mit 33 Grad Neigung bewegt sich mit der Geschwindigkeit v null die Rampe hinauf.')


def f_gepaeckzug():
    def wagen(x, name):
        s = recht(x, -21, 92, 6, GRAU) + linie(x + 3, -21, x + 3, -62, GRAU, 3) + linie(x + 89, -21, x + 89, -62, GRAU, 3) + linie(x, -62, x + 92, -62, GRAU, 4)
        s += recht(x + 8, -39, 26, 18, '#8fa3b5') + recht(x + 36, -45, 20, 24, '#c9543f') + recht(x + 58, -36, 26, 15, '#6d8f6a')
        return s + rad(x + 18, 8) + rad(x + 74, 8) + text(x + 46, -72, name, gr=13)
    s = boden(-10, 338) + wagen(4, 'Wagen 2') + wagen(120, 'Wagen 1')
    s += linie(96, -18, 120, -18, TINTE, 3) + linie(212, -18, 238, -18, TINTE, 3) + kreis(108, -18, 3, TINTE) + kreis(225, -18, 3, TINTE)
    s += recht(238, -34, 78, 22, '#d9a441', TINTE, 4) + linie(248, -34, 248, -76, GRAU, 3) + linie(296, -34, 290, -76, GRAU, 3) + linie(244, -76, 294, -76, GRAU, 4)
    s += recht(254, -46, 20, 12, GRAU) + linie(254, -46, 252, -62, GRAU, 4) + linie(283, -34, 279, -52, TINTE, 2.4) + rad(256, 10) + rad(300, 10)
    s += text(274, -86, 'Schlepper', gr=13)
    return svg(s, -14, -104, 342, 14, 'Ein Schlepper zieht zwei hintereinander gekuppelte Gepäckwagen nach rechts. Wagen 1 ist am Schlepper angehängt, Wagen 2 an Wagen 1.')


def f_gegengewicht():
    s = boden(-14, 196) + recht(-2, -206, 9, 205, GRAU, GRAU, 0) + recht(175, -206, 9, 205, GRAU, GRAU, 0) + recht(-8, -214, 198, 9, '#aab4bf')         # Gerüst
    s += recht(87, -205, 8, 20, GRAU, GRAU, 0) + kreis(91, -174, 33, FLAECHE) + kreis(91, -174, 27, 'none', FEIN, 1.4)
    s += f'<path d="M58 -98 V-174 A33 33 0 0 1 124 -174 V-128" fill="none" stroke="{TINTE}" stroke-width="2.4"/>' + kreis(91, -174, 4, TINTE)
    s += linie(58, -98, 28, -58, TINTE, 1.6) + linie(58, -98, 88, -58, TINTE, 1.6) + recht(22, -58, 72, 7, GRAU)                       # Plattform an zwei Hängeseilen
    s += ''.join(recht(34 + 24 * i, -78, 22, 20, HOLZ) for i in range(2)) + recht(106, -128, 36, 54, '#8fa3b5')
    s += text(58, -36, 'Plattform') + text(58, -19, '180 kg', gr=13) + text(124, -56, 'Gegen-') + text(124, -40, 'gewicht') + text(124, -23, '150 kg', gr=13)
    return svg(s, -18, -220, 200, 14, 'Ein Seil läuft in einem Gerüst über eine Rolle. Links hängt eine beladene Plattform mit 180 Kilogramm, rechts ein Gegengewicht mit 150 Kilogramm.')


BUS = (recht(-24, -9, 48, 18, '#d9a441', TINTE, 4) + recht(14, -7, 7, 14, '#cfd8e2', GRAU, 2, 1.1) + recht(-17, -5, 24, 10, '#f1ddb0', GRAU, 2, 1))


def kreisel(pfeile=False, radius=False):
    """Kreisverkehr von oben, Bus rechts unten auf der Fahrbahn; r = 86 Bildpunkte ist die Bahn des Busses."""
    r, w = 86, math.radians(-35)
    s = ''.join(recht(-20, -150, 40, 48, '#d9d6cf', '#d9d6cf', 0, 0, f' transform="rotate({k})"') for k in (0, 90, 180, 270))
    s += kreis(0, 0, 108, '#d9d6cf', '#d9d6cf') + kreis(0, 0, 62, '#cfe0c4', GRAU, 1.4)
    s += ''.join(f'<path d="M{z1} {z2} A108 108 0 0 1 {z3} {z4}" fill="none" stroke="{GRAU}" stroke-width="1.6" transform="rotate({k})"/>'
                 for k in (0, 90, 180, 270) for z1, z2, z3, z4 in [(20, -106.1, 106.1, -20)])
    s += ''.join(linie(x, -150, x, -106.1, GRAU, 1.6, f' transform="rotate({k})"') for k in (0, 90, 180, 270) for x in (-20, 20))
    s += f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="#fff" stroke-width="1.6"{STRICH}/>'
    x, y = r * math.cos(w), -r * math.sin(w)
    if radius:
        s += linie(0, 0, x * 0.82, y * 0.82, TINTE, 1.3) + kreis(0, 0, 3, TINTE) + text(-2, 26, radius, 'middle', gr=14)
    s += f'<g transform="translate({x:.1f} {y:.1f}) rotate(-55)">{BUS}</g>'
    if pfeile:
        s += kreis(0, 0, 3, TINTE)
        for k in range(4):
            u = w + math.pi / 2 - k * math.pi / 2                # 1 in Fahrtrichtung, dann im Uhrzeigersinn
            dx, dy = math.cos(u), -math.sin(u)
            a, e = (28, 34) if k % 2 == 0 else (13, 34)
            s += pfeil(x + a * dx, y + a * dy, e * dx, e * dy, TINTE, 2.4)
            tx, ty = x + (a + e + 11) * dx, y + (a + e + 11) * dy
            s += kreis(tx, ty, 9, '#fff', TINTE, 1.3) + text(tx, ty + 5, str(k + 1), gr=13)
    return svg(s, -152, -152, 152, 152, 'Ein Bus fährt im Gegenuhrzeigersinn durch einen Kreisel, von oben gesehen.'
               + (' Vier nummerierte Pfeile gehen vom Bus aus: 1 in Fahrtrichtung, 2 vom Mittelpunkt weg, 3 gegen die Fahrtrichtung, 4 zum Mittelpunkt.' if pfeile else ''))


def f_zentrifuge():
    s = kreis(0, 0, 104, '#eef1f4', TINTE, 2.4) + kreis(0, 0, 97, '#fff', GRAU, 1.2) + kreis(0, 0, 30, '#aab4bf')
    for k in (0, 180):
        s += f'<g transform="rotate({k})">' + recht(26, -9, 14, 18, '#aab4bf') + f'<path d="M38 -7 H78 A7 7 0 0 1 78 7 H38 Z" fill="#fff" stroke="{TINTE}" stroke-width="1.6"/><path d="M60 -7 H78 A7 7 0 0 1 78 7 H60 Z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.2"/></g>'
    s += kreis(0, 0, 5, TINTE) + f'<path d="M-34 -52 A62 62 0 0 1 34 -52" fill="none" stroke="{GRUEN}" stroke-width="2.4"/>' + spitze(-39, -48, math.pi - 0.72, 10, GRUEN)
    s += linie(0, 5, 0, 60, TINTE, 1, STRICH) + linie(78, 9, 78, 60, TINTE, 1, STRICH) + linie(4, 52, 74, 52, TINTE, 1.2) + spitze(0, 52, math.pi, 8, TINTE) + spitze(78, 52, 0, 8, TINTE)
    s += text(39, 70, 'r = 9.0 cm', gr=13) + linie(-68, 4, -118, 40, GRAU, 1.2) + kreis(-68, 4, 2, GRAU, GRAU) + text(-122, 54, 'Probe', gr=13)
    return svg(s, -146, -110, 112, 110, 'Laborzentrifuge von oben: Zwei Röhrchen liegen waagrecht und drehen sich um die Achse in der Mitte. Die Probe am Boden des Röhrchens ist 9.0 Zentimeter von der Achse entfernt.')


def f_pendel():
    s = boden(-10, 250) + recht(4, -196, 9, 195, GRAU, GRAU, 0) + recht(227, -196, 9, 195, GRAU, GRAU, 0) + recht(-4, -205, 248, 10, '#aab4bf') + recht(104, -195, 32, 9, TINTE)
    P = lambda grad, r: (120 + r * math.sin(math.radians(grad)), -186 + r * math.cos(math.radians(grad)))
    L = 118
    a, e = P(-24, L + 13), P(24, L + 13)
    s += f'<path d="M{a[0]:.1f} {a[1]:.1f} A{L + 13} {L + 13} 0 0 0 {e[0]:.1f} {e[1]:.1f}" fill="none" stroke="{FEIN}" stroke-width="1.6"{STRICH}/>'
    last = recht(-20, 0, 40, 26, '#c7c2b8') + linie(0, 0, 0, 0)
    for grad in (-24, 24):
        s += f'<g opacity="0.35" transform="translate(120 -186) rotate({-grad})">' + linie(0, 0, 0, L, TINTE, 2) + f'<g transform="translate(0 {L})">{last}</g></g>'
    s += linie(120, -186, 120, -186 + L, TINTE, 2.4) + f'<g transform="translate(120 {-186 + L})">{last}</g>' + kreis(120, -186, 3, TINTE)
    s += pfeil(143, -186 + L + 13, 42, 0, GRUEN, 2.2) + zeichen(166, -186 + L + 32, 'v', '', 'middle', GRUEN)
    s += text(113, -84, '12 m', 'end')
    return svg(s, -14, -212, 254, 14, 'Eine Last hängt an einem Seil an der Katze eines Hallenkrans und pendelt hin und her. Gezeigt ist der tiefste Punkt der Bahn, blass die beiden Umkehrpunkte.')


def f_altstadtkurve():
    M, r = (30, 176), 104                                       # Mittelpunkt links unten, Fahrt von unten rechts nach links oben
    aussen, innen = r + 26, r - 26
    s = f'<path d="M{M[0]} {M[1] - aussen} A{aussen} {aussen} 0 0 1 {M[0] + aussen} {M[1]} V196 H{M[0] + innen} V{M[1]} A{innen} {innen} 0 0 0 {M[0]} {M[1] - innen} H-6 V{M[1] - aussen} Z" fill="#d9d6cf" stroke="{GRAU}" stroke-width="1.6"/>'
    for i, rr in enumerate(range(innen + 7, aussen - 3, 9)):     # Pflastersteine in Reihen
        n = round(rr * math.pi / 2 / 10)
        s += ''.join(recht(-3.4, -3, 6.8, 6, '#c6c0b4', '#a9a295', 1.5, 0.8, f' transform="translate({M[0] + rr * math.cos(q):.1f} {M[1] - rr * math.sin(q):.1f}) rotate({90 - math.degrees(q):.1f})"')
                     for q in [(k + (0.5 if i % 2 else 0.2)) * math.pi / 2 / n for k in range(n)])
    s += ''.join(recht(M[0] - 9 - 10 * k - 3.4 + (3 if i % 2 else 0), M[1] - rr - 3, 6.8, 6, '#c6c0b4', '#a9a295', 1.5, 0.8) for i, rr in enumerate(range(innen + 7, aussen - 3, 9)) for k in range(3))
    s += ''.join(recht(M[0] + rr - 3, M[1] + 5 + 8.5 * k - (0 if i % 2 else 2), 6, 6.8, '#c6c0b4', '#a9a295', 1.5, 0.8) for i, rr in enumerate(range(innen + 7, aussen - 3, 9)) for k in range(2))
    q = math.radians(48)
    x, y = M[0] + r * math.cos(q), M[1] - r * math.sin(q)
    auto = recht(-21, -9.5, 42, 19, '#8fa3b5', TINTE, 6) + recht(-9, -7.5, 17, 15, '#cfd8e2', GRAU, 3, 1.2)
    s += linie(M[0], M[1], x, y, TINTE, 1.3) + f'<g transform="translate({x:.1f} {y:.1f}) rotate({-48 - 90})">{auto}</g>' + kreis(*M, 3, TINTE) + text(M[0] + 4, M[1] - 46, '15 m', 'middle') + text(M[0] - 7, M[1] + 5, 'M', 'end')
    return svg(s, -10, 40, 172, 200, 'Eine Kurve mit Kopfsteinpflaster, von oben gesehen. Ein Auto fährt auf einem Kreisbogen mit dem Radius 15 Meter um den Mittelpunkt M.')


def f_achterbahn():
    r, w = 104, math.radians(48)
    a, h = r * math.sin(w), r * (1 - math.cos(w))
    y0 = -132
    tal = 88
    ende = a + tal
    yk = y0 + h                                                # Höhe am Ende des Kreisbogens
    s = boden(-ende - 14, ende + 14)
    k1, k2 = a + 42 * math.cos(w), yk + 42 * math.sin(w)         # ohne Knick: Der Übergang beginnt in Richtung der Tangente
    bahn = f'M{-ende:.1f} -16 C{-ende + 34:.1f} -16 {-k1:.1f} {k2:.1f} {-a:.1f} {yk:.1f} A{r} {r} 0 0 1 {a:.1f} {yk:.1f} C{k1:.1f} {k2:.1f} {ende - 34:.1f} -16 {ende:.1f} -16'
    for x in (-a, -a / 2, 0, a / 2, a):
        s += linie(x, y0 + r - math.sqrt(r * r - x * x), x, -1, FEIN, 3.4)
    for x in (-ende + 3, ende - 3):
        s += linie(x, -16, x, -1, FEIN, 3.4)
    s += f'<path d="{bahn}" fill="none" stroke="{TINTE}" stroke-width="4"/>'
    s += linie(10, y0 - 38, 9, y0 - 18, GRAU, 8) + linie(-12, y0 - 38, -12, y0 - 18, GRAU, 8) + kreis(10, y0 - 44, 6, GRAU, GRAU) + kreis(-12, y0 - 44, 6, GRAU, GRAU)
    s += f'<path d="M-27 {y0 - 10} H27 L22 {y0 - 26} H4 L0 {y0 - 20} H-22 L-26 {y0 - 32} Z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>' + kreis(-16, y0 - 7, 5, GRAU) + kreis(16, y0 - 7, 5, GRAU)
    s += pfeil(36, y0 - 20, 46, 0, GRUEN, 2.2) + zeichen(60, y0 - 28, 'v', '', 'middle', GRUEN)
    s += linie(0, y0 + 4, 0, y0 + r, TINTE, 1.2) + spitze(0, y0 + 3, -math.pi / 2, 8, TINTE) + kreis(0, y0 + r, 3, TINTE) + recht(-26, y0 + 44, 52, 19, '#fff', '#fff', 3, 0) + text(0, y0 + 59, '11 m')
    return svg(s, -ende - 18, y0 - 56, ende + 18, 14, 'Ein Achterbahnwagen fährt nach rechts über eine kreisförmige Kuppe mit dem Radius 11 Meter. Er befindet sich am höchsten Punkt.')


# ── Bausteine und Figuren zu Prüfungstypen, Anwendung und Zusatz ─────────────────────────────────
def auto(farbe='#8fa3b5'):
    """Personenwagen, fährt nach rechts, 126 Bildpunkte lang, Räder auf y = 0."""
    s = f'<path d="M3 -12 V-25 Q4 -31 13 -33 L33 -35 L50 -50 H82 L101 -34 L116 -31 Q123 -28 123 -20 V-12 Z" fill="{farbe}" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    s += f'<path d="M39 -34 L52 -46 H65 V-34 Z M69 -46 H80 L94 -34 H69 Z" fill="#fff" stroke="{GRAU}" stroke-width="1.1" stroke-linejoin="round"/>' + recht(117, -27, 6, 6, '#f6e3a1', GRAU, 2, 1)
    return s + rad(27, 11) + rad(98, 11)


def nach_links(x, inhalt):
    """Spiegelt einen Baustein, damit er nach links fährt; x ist sein rechtes Ende."""
    return f'<g transform="translate({z(x)} 0) scale(-1 1)">{inhalt}</g>'


def keil(w, L, farbe='#d9d6cf', unten=0):
    """Ansteigende Unterlage der Länge L mit dem Winkel w; unten: Höhe unter dem tiefsten Punkt, wenn der Keil sehr flach ist."""
    x, y = L * COS(w), -L * SIN(w)
    return f'<polygon points="0,0 {x:.1f},{y:.1f} {x:.1f},{unten} 0,{unten}" fill="{farbe}" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'


def punkt(w, u, v):
    """Ort in Koordinaten der Ebene (u hangaufwärts, v senkrecht dazu) als SVG-Koordinate."""
    return u * COS(w) - v * SIN(w), -u * SIN(w) - v * COS(w)


def v_hang(w, u, v, laenge, index=''):
    """Geschwindigkeitspfeil parallel zur Ebene, negative Länge hangabwärts."""
    x, y = punkt(w, u, v)
    tx, ty = punkt(w, u + laenge / 2, v + 9)
    return pfeil(x, y, laenge * COS(w), -laenge * SIN(w), GRUEN, 2.2) + zeichen(tx, ty, 'v', index, 'middle', GRUEN)


def f_umlenkung():
    s = boden(-10, 330) + recht(42, -112, 236, 9, HOLZ) + linie(62, -103, 62, -1, GRAU, 6) + linie(258, -103, 258, -1, GRAU, 6) + linie(62, -30, 258, -30, GRAU, 3)
    for x, innen in ((30, 50), (290, 270)):                      # Rollen an Haltern, die am Tisch festgeschraubt sind
        s += linie(innen, -114, x, -132, GRAU, 5) + recht(innen - 9, -117, 18, 6, GRAU, GRAU, 1) + kreis(x, -132, 12, FLAECHE)
    s += f'<path d="M18 -82 V-132 A12 12 0 0 1 30 -144 H124 M196 -144 H290 A12 12 0 0 1 302 -132 V-82" fill="none" stroke="{TINTE}" stroke-width="2"/>'
    s += kreis(30, -132, 3, TINTE) + kreis(290, -132, 3, TINTE) + recht(122, -155, 76, 22, '#fff', TINTE, 5) + kreis(124, -144, 2.6, TINTE) + kreis(196, -144, 2.6, TINTE) + text(160, -139, '? N', gr=14)
    s += recht(-4, -82, 44, 40, '#8fa3b5') + recht(280, -82, 44, 40, '#8fa3b5') + text(18, -57, '4.0 kg', gr=13) + text(302, -57, '4.0 kg', gr=13) + text(160, -163, 'Kraftmesser', gr=13)
    return svg(s, -14, -182, 334, 14, 'Ein Kraftmesser hängt waagrecht in einer Schnur über einem Tisch. Die Schnur läuft links und rechts über je eine Rolle, an beiden Enden hängt ein Körper mit 4.0 Kilogramm.')


def f_slip():
    w, L = 14, 330
    s = f'<rect x="-62" y="-20" width="154" height="34" fill="#cfe3ee"/>' + linie(-62, -20, 80, -20, '#7fa8bd', 1.6)
    s += keil(w, L, unten=14)
    boot = recht(126, -13, 100, 6, GRAU) + rad(142, 7) + rad(210, 7) + linie(144, -13, 144, -24, GRAU, 4) + linie(208, -13, 208, -24, GRAU, 4)
    boot += f'<path d="M122 -46 H232 Q226 -24 208 -23 H132 Q124 -26 122 -46 Z" fill="#fff" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/>' + linie(124, -39, 229, -39, '#b3261e', 2.4)
    boot += f'<path d="M160 -46 V-62 H188 L197 -46 Z" fill="#cfd8e2" stroke="{GRAU}" stroke-width="1.4" stroke-linejoin="round"/>'
    boot += linie(226, -11, 296, -11, TINTE, 2.2) + kreis(227, -11, 2.8, TINTE) + recht(284, -5, 34, 5, GRAU) + linie(290, -4, 301, -18, GRAU, 4) + linie(312, -4, 301, -18, GRAU, 4) + kreis(301, -18, 9, FLAECHE) + kreis(301, -18, 3, TINTE)
    s += gedreht(0, 0, w, boot) + text(-31, 2, 'See', gr=13)
    s += text(punkt(w, 301, 38)[0], punkt(w, 301, 38)[1], 'Winde', gr=13) + text(L * COS(w) - 8, 8, 'Rampe', 'end', gr=13)
    return svg(s, -62, -140, L * COS(w) + 8, 18, 'Eine Winde zieht ein Boot auf einem Bootswagen an einem Seil aus dem See eine Rampe hinauf. Das Seil verläuft parallel zur Rampe.')


def f_bremsen():
    w, L = 5, 330
    s = keil(w, L, unten=14)
    stein = ''.join(recht(u + (4 if k % 2 else 0), 1.5 + 6 * k, 9, 5, '#c6c0b4', '#a9a295', 1.5, 0.8) for k in (0, 1) for u in range(4, 316, 11))
    s += gedreht(0, 0, w, stein + nach_links(286, auto()))
    s += v_hang(w, 150, 24, -52, '0') + text(58, -44, 'talwärts', gr=13) + spitze(16, -48.5, math.pi, 9, GRAU) + linie(24, -48.5, 30, -48.5, GRAU, 2)
    s += text(punkt(w, 224, 60)[0], punkt(w, 224, 60)[1], '1300 kg', gr=13)
    return svg(s, -6, -104, L * COS(w) + 6, 18, 'Ein Auto fährt auf nassem Pflaster ein leichtes Gefälle hinunter, im Bild nach links.')


def f_longboard():
    w, L = 3, 320
    st = f' stroke="{GRAU}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    brett = recht(150, -13, 76, 4, HOLZ, TINTE, 2, 1.3) + ''.join(linie(x, -9, x, -5, GRAU, 4) + kreis(x, -4.4, 4.4, '#5a5040') for x in (163, 213))
    brett += f'<polyline points="172,-17 178,-40 186,-62 206,-40 206,-17"{st} stroke-width="8"/><polyline points="186,-62 183,-94"{st} stroke-width="11"/><polyline points="183,-92 166,-78 154,-84"{st} stroke-width="5"/><polyline points="184,-92 200,-76 208,-62"{st} stroke-width="5"/>'
    brett += linie(166, -14.5, 174, -14.5, TINTE, 4) + linie(200, -14.5, 208, -14.5, TINTE, 4) + kreis(180, -109, 9.5, GRAU, GRAU) + f'<path d="M169.5 -110 A10.5 10.5 0 0 1 190.5 -110 Z" fill="#b85a00" stroke="{TINTE}" stroke-width="1.2"/>'
    s = keil(w, L, unten=14) + gedreht(0, 0, w, brett) + v_hang(w, 136, 48, -52)
    return svg(s, -6, -142, L * COS(w) + 6, 18, 'Eine Person mit Helm steht auf einem Longboard und rollt eine schwach geneigte Strasse hinunter, im Bild nach links.')


def f_rutschbahn():
    w, L = 32, 226
    x, y = L * COS(w), -L * SIN(w)
    s = boden(-46, x + 76) + linie(x + 6, y, x + 6, -1, GRAU, 5) + linie(x + 44, y, x + 60, -1, GRAU, 4) + recht(x - 2, y - 4, 50, 6, '#aab4bf')
    s += ''.join(linie(x + 44 + 16 * k / 6 - 0, y + (-y) * k / 6, x + 33 + 16 * k / 6, y + (-y) * k / 6, GRAU, 3) for k in range(1, 6)) + linie(x + 33, y, x + 49, -1, GRAU, 4)      # Leiter
    s += linie(x + 6, y - 34, x + 44, y - 34, GRAU, 3) + linie(x + 6, y - 2, x + 6, y - 34, GRAU, 3) + linie(x + 44, y - 2, x + 44, y - 34, GRAU, 3)
    s += linie(x * 0.5, y * 0.5 - 6, x * 0.5, -1, GRAU, 5)
    st = f' stroke-linecap="round" stroke-linejoin="round" fill="none"'
    bahn = recht(0, -9, L, 5, '#d98a3d') + recht(0, -19, L, 10, '#efc79b', TINTE, 3, 1.3)
    kind = f'<polyline points="186,-25 160,-25 142,-21"{st} stroke="{GRAU}" stroke-width="8"/><polyline points="186,-26 192,-52"{st} stroke="#8d8069" stroke-width="10"/><polyline points="191,-48 176,-38 170,-28"{st} stroke="#8d8069" stroke-width="4.5"/>' + kreis(193, -65, 8.5, GRAU, GRAU)
    s += f'<path d="M-34 -8 H-6 Q2 -8 8 -11" fill="none" stroke="#d98a3d" stroke-width="6" stroke-linecap="round"/>' + linie(-28, -6, -28, -1, GRAU, 5) + gedreht(0, 0, w, kind + bahn)
    a, e = punkt(w, 0, 58), punkt(w, 164, 58)
    q = math.radians(-w)
    s += linie(*a, *e, TINTE, 1.2) + spitze(*a, q + math.pi, 8, TINTE) + spitze(*e, q, 8, TINTE)
    for u in (0, 164):
        s += linie(*punkt(w, u, 24 if u == 0 else 46), *punkt(w, u, 64), TINTE, 1, STRICH)
    m = punkt(w, 82, 68)
    s += text(m[0], m[1], '3.2 m', 'end') + winkelbogen(4, -1, w, 54, '32°')
    return svg(s, -50, y - 66, x + 80, 14, 'Ein Kind sitzt oben auf einer Rutschbahn mit 32 Grad Neigung. Die Rutschstrecke ist 3.2 Meter lang, rechts führt eine Leiter hinauf.')


def f_klotz_tisch():
    s = boden(-10, 270) + recht(4, -106, 206, 10, HOLZ) + linie(20, -96, 20, -1, GRAU, 6) + linie(194, -96, 194, -1, GRAU, 6) + linie(20, -28, 194, -28, GRAU, 3)
    s += recht(40, -138, 58, 32, '#d2ab72') + linie(40, -122, 98, -122, '#a67c45', 1.2) + text(69, -146, 'Klotz')
    s += linie(206, -108, 224, -112, GRAU, 5) + kreis(226, -112, 11, FLAECHE)
    s += f'<path d="M98 -123 H226 A11 11 0 0 1 237 -112 V-76" fill="none" stroke="{TINTE}" stroke-width="2"/>' + kreis(226, -112, 3, TINTE) + kreis(99, -123, 2.6, TINTE)
    s += recht(222, -76, 30, 34, '#8fa3b5') + text(237, -28, 'Gewicht', gr=13)
    return svg(s, -14, -164, 274, 14, 'Ein Holzklotz liegt auf einem Holztisch. Eine Schnur führt waagrecht über eine Rolle an der Tischkante zu einem Gewicht, das frei hängt.')


def f_rangieren():
    def wagen(x, b, name, masse):
        s = recht(x, -24, b, 6, GRAU) + recht(x + 3, -62, b - 6, 38, '#c98b6b') + ''.join(linie(x + 3 + (b - 6) * k / 5, -62, x + 3 + (b - 6) * k / 5, -24, GRAU, 1.2) for k in range(1, 5))
        s += ''.join(recht(x - 6 if r < 0 else x + b, -23, 6, 4, TINTE, TINTE, 0) for r in (-1, 1))
        return s + ''.join(rad(x + d, 8, -3) for d in (16, 34, b - 34, b - 16)) + text(x + b / 2, -70, name, gr=13) + recht(x + b / 2 - 19, -53, 38, 19, '#fff', GRAU, 3, 1) + text(x + b / 2, -39, masse, gr=13)
    s = boden(-10, 366) + linie(-10, -1.5, 366, -1.5, TINTE, 3)
    s += recht(4, -24, 86, 6, GRAU) + recht(6, -50, 56, 26, '#c9543f') + recht(60, -72, 28, 48, '#c9543f') + recht(65, -66, 18, 15, '#cfd8e2', GRAU, 2, 1.2) + recht(56, -77, 36, 5, GRAU)
    s += ''.join(linie(x, -46, x, -28, GRAU, 1.2) for x in (16, 24, 32, 40)) + recht(90, -23, 6, 4, TINTE, TINTE, 0) + rad(20, 8, -3) + rad(38, 8, -3) + rad(72, 8, -3)
    s += text(44, -84, 'Lokomotive', gr=13) + wagen(102, 104, 'Wagen 1', '24 t') + wagen(218, 124, 'Wagen 2', '36 t')
    return svg(s, -14, -102, 370, 14, 'Eine Rangierlokomotive steht links und schiebt zwei Güterwagen nach rechts. Die Puffer berühren sich.')


def f_autofeder():
    def wagen(tief, voll, name):
        st = f' stroke="{GRAU}" stroke-linecap="round" fill="none"'
        s = f'<g transform="translate(0 {tief})"><path d="M4 -24 V-40 Q5 -46 16 -48 L40 -51 L58 -72 H104 L126 -50 L144 -46 Q152 -43 152 -34 V-24 H136 A17 17 0 0 0 102 -24 H54 A17 17 0 0 0 20 -24 Z" fill="#eef1f4" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/>'
        s += f'<path d="M46 -50 L61 -68 H80 V-50 Z M85 -68 H101 L117 -50 H85 Z" fill="#fff" stroke="{GRAU}" stroke-width="1.1"/>'
        s += (kreis(72, -60, 6, GRAU, GRAU) + kreis(94, -60, 6, GRAU, GRAU) + recht(14, -46, 20, 11, '#d9a441', TINTE, 2, 1.1) if voll else '') + '</g>'
        for x in (37, 119):
            s += rad(x, 13) + feder(x, -44 + tief, -13, 5, 5, '#b85a00') + linie(x - 9, -44 + tief, x + 9, -44 + tief, TINTE, 2.4)
        return s + text(78, 24, name, gr=13)
    s = boden(-10, 352) + wagen(0, False, 'leer') + f'<g transform="translate(192 0)">{wagen(9, True, "beladen")}</g>'
    s += linie(4, -24, 370, -24, TINTE, 1, STRICH) + linie(346, -15, 370, -15, TINTE, 1.2) + linie(362, -46, 362, -30, TINTE, 1.2) + spitze(362, -24, math.pi / 2, 7, TINTE) + linie(362, 3, 362, -9, TINTE, 1.2) + spitze(362, -15, -math.pi / 2, 7, TINTE) + zeichen(374, -14, 's')
    return svg(s, -14, -84, 388, 30, 'Zwei Mal dasselbe Auto von der Seite mit sichtbaren Federn über den Rädern: links leer, rechts beladen und um die Strecke s tiefer.')


def f_rettungswinde():
    s = f'<path d="M20 -176 Q22 -206 56 -208 H104 L176 -200 V-192 L112 -182 Q104 -168 84 -167 H44 Q24 -166 20 -176 Z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/>'
    s += f'<path d="M26 -184 Q30 -202 52 -202 V-184 Z" fill="#cfd8e2" stroke="{GRAU}" stroke-width="1.2"/>' + recht(62, -201, 28, 28, '#fff', GRAU, 3, 1.4)
    s += linie(76, -208, 76, -220, TINTE, 4) + linie(-6, -221, 158, -221, TINTE, 3) + linie(172, -214, 182, -180, TINTE, 3) + linie(34, -166, 30, -156, GRAU, 2.6) + linie(88, -167, 92, -156, GRAU, 2.6) + linie(16, -156, 108, -156, GRAU, 3.4)
    s += recht(94, -200, 26, 8, GRAU) + kreis(118, -192, 5, FLAECHE) + linie(118, -187, 118, -92, TINTE, 2)
    st = ' stroke-linecap="round" stroke-linejoin="round" fill="none"'
    for r, farbe in ((-1, '#d9822b'), (1, GRAU)):                 # Retter und gerettete Person, beide am Haken
        x = 118 + 15 * r
        s += linie(118, -90, x, -58, TINTE, 1.6) + f'<polyline points="{x},-62 {x},-34 {x + 3 * r},-18 {x + 2 * r},-4" stroke="{farbe}" stroke-width="9"{st}/><polyline points="{x},-60 {x + 9 * r},-44 {x + 4 * r},-34" stroke="{farbe}" stroke-width="4.5"{st}/>' + kreis(x + 2 * r, -74, 7.5, farbe, farbe)
    s += recht(113, -95, 10, 7, GRAU) + f'<path d="M-20 22 Q30 6 84 14 T214 10 V34 H-20 Z" fill="#d9d6cf" stroke="{GRAU}" stroke-width="1.4"/>' + text(126, -134, 'Seil', 'start', gr=13)
    return svg(s, -24, -232, 218, 36, 'Ein Helikopter schwebt über dem Gelände. Am Seil der Rettungswinde hängen eine Rettungsperson und eine gerettete Person.')


def f_eauto():
    s = boden(-10, 236) + f'<g transform="translate(20 0)">{auto("#7f9c86")}</g>' + recht(48, -20, 64, 7, '#d9a441', GRAU, 2, 1.1) + tempo(154, -24, 56)
    return svg(s, -14, -64, 240, 14, 'Ein Elektroauto fährt auf ebener Strasse nach rechts.')


def f_ladung():
    s = boden(-10, 350) + recht(10, -38, 296, 8, GRAU) + recht(8, -46, 206, 8, HOLZ) + ''.join(linie(x, -46, x, -38, '#b98f55', 1) for x in range(34, 210, 26))
    s += recht(210, -84, 7, 46, GRAU) + f'<path d="M228 -26 V-106 H266 L288 -72 V-26 Z" fill="#8fa3b5" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/><path d="M238 -98 H262 L278 -72 H238 Z" fill="#fff" stroke="{GRAU}" stroke-width="1.2"/>'
    s += recht(60, -62, 88, 16, '#aab4bf') + recht(66, -100, 34, 38, '#d5dbe2') + recht(104, -84, 40, 22, '#d5dbe2') + kreis(83, -82, 9, '#fff', GRAU) + recht(110, -79, 26, 8, GRAU) + linie(100, -92, 118, -92, GRAU, 4) + linie(118, -92, 118, -84, GRAU, 4)
    s += rad(44, 15) + rad(80, 15) + rad(256, 15) + tempo(294, -52, 46) + text(104, -110, 'Maschine') + text(179, -53, 'Holzboden', gr=12)
    return svg(s, -14, -128, 354, 14, 'Ein Lastwagen fährt nach rechts. Auf der Ladefläche aus Holz steht frei eine Maschine mit einem Fuss aus Stahl, vor ihr ist Platz bis zur Stirnwand.')


def f_pflasterstrasse():
    s = linie(-10, 0, 372, 0, GRAU, 2) + ''.join(recht(x + (6 if k % 2 else 0), 1.5 + 6.5 * k, 10, 5.5, '#c6c0b4', '#a9a295', 1.5, 0.8) for k in (0, 1) for x in range(-8, 360, 12))
    s += f'<g transform="translate(4 0)">{auto()}</g>' + tempo(136, -22, 48, '0')
    s += recht(312, -8, 9, 8, GRAU, GRAU, 0) + recht(352, -8, 9, 8, GRAU, GRAU, 0) + linie(316, -46, 316, -4, GRAU, 4) + linie(357, -46, 357, -4, GRAU, 4) + recht(306, -46, 62, 15, '#fff', '#b3261e', 2, 1.8)
    s += ''.join(f'<polygon points="{x},-46 {x + 9},-46 {x + 3},-31 {x - 6},-31" fill="#b3261e"/>' for x in (314, 332, 350)) + mass(127, 306, 32, '40 m')
    return svg(s, -14, -72, 376, 60, 'Ein Auto fährt auf einer Strasse mit Kleinpflaster auf eine Absperrung zu, die 40 Meter vor ihm steht.')


def f_baupiste():
    w, L = math.degrees(math.atan(0.15)), 350
    s = keil(w, L, '#ded6c3') + ''.join(kreis(*punkt(w, u, -4 - 5 * (k % 3)), 1.6 + 0.5 * (k % 2), '#b3a88f', '#a09680', 0.6) for k, u in enumerate(range(120, 344, 8)))
    zug = recht(34, -24, 92, 7, GRAU) + recht(38, -42, 84, 18, '#d98a3d') + f'<path d="M44 -42 Q80 -66 116 -42 Z" fill="#b9a27a" stroke="{GRAU}" stroke-width="1.2"/>' + rad(70, 10) + rad(92, 10)
    zug += linie(126, -20, 158, -20, TINTE, 3.4) + kreis(156, -20, 3.4, TINTE)
    zug += recht(156, -24, 128, 7, GRAU) + recht(160, -44, 72, 20, '#8fa3b5') + f'<path d="M238 -17 V-70 H262 L278 -46 L288 -42 V-17 Z" fill="#fff" stroke="{TINTE}" stroke-width="1.7" stroke-linejoin="round"/><path d="M244 -64 H260 L271 -45 H244 Z" fill="#cfd8e2" stroke="{GRAU}" stroke-width="1.1"/>' + rad(182, 12) + rad(262, 12)
    s += gedreht(0, 0, w, zug)
    for u, v, t in ((80, 72, 'Anhänger'), (222, 84, 'Transporter')):
        s += text(*punkt(w, u, v), t, gr=13)
    return svg(s, -8, -142, L * COS(w) + 8, 10, 'Ein Transporter mit angehängtem Anhänger steht auf einer ansteigenden Piste aus Schotter, beide zeigen bergauf.')


def f_passkurve():
    M, r = (84, 0), 52                                           # Haarnadelkurve von oben: oben kommt das Auto, unten geht es weiter
    a, i, ende = r + 17, r - 17, 372
    s = f'<path d="M{ende} {-a} H{M[0]} A{a} {a} 0 0 0 {M[0]} {a} H{ende} V{i} H{M[0]} A{i} {i} 0 0 1 {M[0]} {-i} H{ende} Z" fill="#d9d6cf" stroke="none"/>'
    s += f'<path d="M{ende} {-a} H{M[0]} A{a} {a} 0 0 0 {M[0]} {a} H{ende} M{ende} {i} H{M[0]} A{i} {i} 0 0 1 {M[0]} {-i} H{ende}" fill="none" stroke="{GRAU}" stroke-width="1.8"/>'
    s += f'<path d="M{ende} {-r} H{M[0]} A{r} {r} 0 0 0 {M[0]} {r} H{ende}" fill="none" stroke="#fff" stroke-width="1.6"{STRICH}/>'
    wagen = recht(-21, -9.5, 42, 19, '#8fa3b5', TINTE, 6) + recht(-9, -7.5, 17, 15, '#cfd8e2', GRAU, 3, 1.2)
    s += f'<g transform="translate(330 {-r})">{wagen}</g>' + pfeil(304, -r, -50, 0, GRUEN, 2.2) + zeichen(279, -r - 6, 'v', '0', 'middle', GRUEN)
    s += linie(M[0], 0, M[0] - r * COS(20), -r * SIN(20), TINTE, 1.3) + kreis(*M, 3, TINTE) + text(M[0] + 7, 5, 'M', 'start') + text(M[0] - 12, 21, '12 m', gr=13)
    s += linie(M[0], -a - 4, M[0], -a - 26, TINTE, 1, STRICH) + linie(232, -a - 4, 232, -a - 26, TINTE, 1, STRICH)
    s += linie(M[0] + 4, -a - 18, 228, -a - 18, TINTE, 1.2) + spitze(M[0], -a - 18, math.pi, 8, TINTE) + spitze(232, -a - 18, 0, 8, TINTE) + text(158, -a - 25, '45 m')
    s += recht(224, -a - 58, 16, 16, '#f2c94c', TINTE, 1, 1.4, f' transform="rotate(45 232 {-a - 50})"') + linie(232, -a - 38, 232, -a - 28, GRAU, 3) + text(250, -a - 45, 'Schild', 'start', gr=13)
    s += text(230, -14, 'Gefälle 8 %', gr=13) + pfeil(272, -18.5, -84, 0, GRAU, 1.8).replace('<g>', '<g transform="translate(0 14)">')
    return svg(s, 6, -a - 74, ende + 4, a + 8, 'Haarnadelkurve von oben. Ein Auto kommt oben rechts auf einem geraden Stück mit 8 Prozent Gefälle und fährt nach links auf die Kurve mit dem Radius 12 Meter zu. Das Schild steht 45 Meter vor dem Beginn der Kurve.')


def f_hochregal():
    s = boden(-50, 262) + recht(20, -222, 9, 221, '#aab4bf') + recht(8, -230, 60, 9, GRAU) + recht(4, -10, 92, 8, GRAU) + rad(18, 5) + rad(82, 5)      # Mast, Kopfträger, Fahrgestell
    s += kreis(58, -212, 8, FLAECHE) + linie(58, -222, 58, -212, GRAU, 4) + kreis(58, -212, 2.6, TINTE)
    s += f'<path d="M66 -90 V-212 A8 8 0 0 0 50 -212 V-20" fill="none" stroke="{TINTE}" stroke-width="2"/>' + recht(40, -28, 20, 18, '#8d8069') + kreis(50, -19, 5, FLAECHE)
    s += recht(29, -58, 9, 24, GRAU) + recht(29, -40, 76, 6, GRAU) + linie(66, -90, 66, -40, TINTE, 2) + kreis(66, -40, 3, TINTE)
    s += recht(68, -46, 36, 6, '#b98f55') + recht(71, -76, 30, 30, HOLZ) + linie(71, -61, 101, -61, '#b98f55', 1)
    for y in (-2, -46, -90, -134, -178):                           # Regal rechts
        s += recht(128, y - 5, 112, 5, '#aab4bf', GRAU, 0, 1)
    s += linie(130, -226, 130, -1, GRAU, 4) + linie(238, -226, 238, -1, GRAU, 4) + linie(184, -226, 184, -1, GRAU, 2.6)
    for x, y in ((140, -51), (196, -51), (140, -95), (196, -139), (140, -7)):
        s += recht(x, y - 26, 32, 26, HOLZ, GRAU, 2, 1.2)
    s += mass_senkrecht(-2, -178, -40, '8.0 m')
    return svg(s, -56, -238, 266, 14, 'Ein Regalbediengerät mit Mast steht vor einem Hochregal. Ein Seil läuft über eine Rolle oben am Mast und hebt eine Palette mit Holzkiste um 8.0 Meter.')


def f_loren():
    w, L = 22, 330
    s = keil(w, L, '#cfe0c4')
    lore = lambda u, voll, h: (recht(u - 2, -13 - h, 66, 5, GRAU) + f'<path d="M{u} {-13 - h} L{u - 5} {-42 - h} H{u + 67} L{u + 62} {-13 - h} Z" fill="#aab4bf" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
                               + (f'<path d="M{u - 2} {-42 - h} Q{u + 31} {-62 - h} {u + 64} {-42 - h} Z" fill="#6a3d5a" stroke="{GRAU}" stroke-width="1.2"/>' if voll else '') + rad(u + 14, 7, -h) + rad(u + 48, 7, -h))
    seil = linie(62 + 64, -13, 300, -13, TINTE, 1.8) + linie(196 + 64, -31, 300, -31, TINTE, 1.8)
    s += gedreht(0, 0, w, linie(0, -1, L, -1, TINTE, 2.6) + recht(296, -4, 14, 4, GRAU) + linie(303, -4, 303, -22, GRAU, 5) + f'<path d="M300 -31 A9 9 0 0 1 300 -13" fill="none" stroke="{TINTE}" stroke-width="1.8"/>' + kreis(300, -22, 8, FLAECHE) + kreis(300, -22, 2.6, TINTE)
                 + seil.split('/>')[0] + '/>' + lore(62, False, 0) + lore(196, True, 0) + linie(262, -31, 300, -31, TINTE, 1.8))
    s += v_hang(w, 248, 72, -40) + v_hang(w, 74, 56, 40) + winkelbogen(0, 0, w, 50, '22°')
    for u, t in ((92, 'Lore 2 (leer)'), (226, 'Lore 1 (voll)')):
        x, y = punkt(w, u, 100 if u > 200 else 84)
        s += text(x - 6, y, t, 'middle', gr=13)
    return svg(s, -8, -200, L * COS(w) + 8, 10, 'Zwei Loren stehen auf zwei nebeneinanderliegenden Gleisen am selben Hang mit 22 Grad Neigung. Ein Seil verbindet sie über eine Rolle oben am Hang. Die volle Lore fährt hinunter, die leere hinauf.')


def f_looping():
    r, x0 = 66, 150
    cy = -r - 10
    s = boden(-10, 322) + f'<path d="M0 -10 H{x0} A{r} {r} 0 1 0 {x0 - 1} {-2 * r - 10} A{r} {r} 0 0 0 {x0 + 8} -10 H312" fill="none" stroke="#d98a3d" stroke-width="5" stroke-linejoin="round"/>'
    s += ''.join(linie(x, -8, x, -1, GRAU, 4) for x in (14, 84, 226, 296)) + linie(x0 - r - 3, cy, x0 - r - 26, -1, GRAU, 4) + linie(x0 + r + 3, cy, x0 + r + 26, -1, GRAU, 4)
    wagen = recht(-17, -13, 34, 8, '#c9543f', TINTE, 3, 1.4) + f'<path d="M-9 -13 L-4 -20 H7 L11 -13 Z" fill="#cfd8e2" stroke="{TINTE}" stroke-width="1.2"/>' + kreis(-10, -4, 4, '#5a5040') + kreis(10, -4, 4, '#5a5040')
    s += f'<g transform="translate({x0} {-2 * r - 7.5}) rotate(180)">{wagen}</g>' + pfeil(x0 - 22, -2 * r + 4, -40, 0, GRUEN, 2.2) + zeichen(x0 - 42, -2 * r + 21, 'v', '', 'middle', GRUEN)
    s += linie(x0, cy, x0 + r * COS(20), cy + r * SIN(20), TINTE, 1.3) + kreis(x0, cy, 3, TINTE) + text(x0 - 7, cy + 5, 'M', 'end') + text(x0 + 26, cy + 2, '15 cm', gr=13)
    return svg(s, -14, -2 * r - 22, 326, 14, 'Ein Spielzeugauto fährt durch einen Looping mit 15 Zentimetern Radius. Es befindet sich kopfüber am höchsten Punkt der Kreisbahn und bewegt sich dort nach links.')


def f_haltegriff():
    s = recht(0, -190, 210, 160, '#fff', TINTE, 14, 2.4) + recht(18, -162, 174, 74, '#cfd8e2', GRAU, 6, 1.4) + recht(-6, -34, 222, 12, GRAU) + rad(30, 15) + rad(180, 15) + boden(-22, 232)
    x, y = 104, -176
    s += linie(14, y, 196, y, TINTE, 4) + linie(24, -189, 24, y, GRAU, 3) + linie(186, -189, 186, y, GRAU, 3) + linie(x, y, x, y + 86, TINTE, 1.1, STRICH)
    s += f'<g transform="translate({x} {y}) rotate(-15)">' + linie(0, 0, 0, 58, TINTE, 3) + f'<path d="M0 56 L-13 78 H13 Z" fill="none" stroke="{TINTE}" stroke-width="4" stroke-linejoin="round"/></g>'
    s += f'<path d="M{x} {y + 48} A48 48 0 0 0 {x + 48 * SIN(15):.1f} {y + 48 * COS(15):.1f}" fill="none" stroke="{TINTE}" stroke-width="1.3"/>' + text(x - 6, y + 46, '15°', 'end', gr=13)
    s += pfeil(-14, -110, -40, 0, GRAU, 2.2) + text(-34, -122, 'zur Mitte', gr=13) + text(-34, -90, 'der Kurve', gr=13)
    return svg(s, -70, -198, 236, 14, 'Blick von hinten in einen Bus, der durch eine Linkskurve fährt. Ein Haltegriff an der Stange unter der Decke ist um 15 Grad gegen die Senkrechte ausgelenkt, weg vom Mittelpunkt der Kurve.')


def f_seifenkiste():
    w, L = 7, 320
    kiste = f'<path d="M0 -10 V-24 Q2 -30 14 -31 H48 L62 -24 L96 -18 Q102 -16 102 -10 Z" fill="#d9a441" stroke="{TINTE}" stroke-width="1.7" stroke-linejoin="round"/>' + rad(18, 9) + rad(84, 9)
    kiste += f'<polyline points="30,-31 34,-52" fill="none" stroke="{GRAU}" stroke-width="11" stroke-linecap="round"/><polyline points="35,-48 50,-38 58,-34" fill="none" stroke="{GRAU}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>' + kreis(36, -66, 9, GRAU, GRAU)
    kiste += f'<path d="M26 -67 A10.5 10.5 0 0 1 47 -67 Z" fill="#b3261e" stroke="{TINTE}" stroke-width="1.2"/>'
    s = keil(w, L) + gedreht(0, 0, w, nach_links(262, kiste)) + v_hang(w, 150, 24, -52) + winkelbogen(0, 0, w, 122)
    return svg(s, -8, -126, L * COS(w) + 8, 10, 'Eine Seifenkiste mit Fahrerin rollt einen Hang mit dem Winkel Alpha hinunter, im Bild nach links.')


def f_klotz_hang():
    w, L = 30, 220
    x, y = L * COS(w), -L * SIN(w)
    s = boden(-14, x + 66) + keil(w, L, HOLZ) + gedreht(0, 0, w, recht(80, -33, 50, 32, '#d2ab72') + linie(80, -17, 130, -17, '#a67c45', 1.2) + linie(130, -20, L + 10, -20, TINTE, 2) + kreis(131, -20, 2.6, TINTE) + linie(L - 6, -1, L + 10, -9, GRAU, 5) + kreis(L + 10, -9, 11, FLAECHE) + kreis(L + 10, -9, 3, TINTE))
    px, py = punkt(w, L + 10, 9)
    ox, oy = punkt(w, L + 10, 20)
    s += f'<path d="M{ox:.1f} {oy:.1f} A11 11 0 0 1 {px + 11:.1f} {py:.1f} V{py + 34:.1f}" fill="none" stroke="{TINTE}" stroke-width="2"/>' + recht(px - 3, py + 34, 28, 36, '#8fa3b5')
    s += zeichen(px + 11, py + 57, 'm', '2', 'middle') + zeichen(*punkt(w, 105, 42), 'm', '1', 'middle') + winkelbogen(0, 0, w, 44)
    return svg(s, -18, y - 46, x + 70, 14, 'Ein Klotz mit der Masse m eins liegt auf einer schiefen Ebene mit dem Winkel Alpha. Eine Schnur führt parallel zur Ebene über eine Rolle zu einem frei hängenden Körper mit der Masse m zwei.')


# ── Kräfteskizzen: Beträge in N, daraus zeichnet plan() die Pfeile ───────────────────────────────
KURZ = ('F_G', 'F_N')


def waagrecht(m, vor, zurueck, px, titel='', kurz=KURZ, **mehr):
    """Körper auf ebener Unterlage: Kräfte in Fahrtrichtung (rechts) und dagegen, je {Name: Betrag}."""
    k = {'F_G': (0, -m * G), 'F_N': (0, m * G)}
    k.update({n: (f, 0) for n, f in vor.items()})
    k.update({n: (-f, 0) for n, f in zurueck.items()})
    return plan(m, ((sum(vor.values()) - sum(zurueck.values())) / m, 0), k, px, titel, kurz=kurz, **mehr)


def senkrecht(m, name, a, px, titel=''):
    return plan(m, (0, a), {'F_G': (0, -m * G), name: (0, m * (G + a))}, px, titel, koerper=(66, 40), boden=name == 'F_N')


def elektrowagen(nr, antrieb, reibung):
    return waagrecht(250, {'F_A': antrieb} if antrieb else {}, {'F_R': reibung}, 0.17, f'Skizze {nr}', koerper=(84, 40), boden=96, ges=False)


def an_der_wand(m, f):
    """Brett, das mit der Kraft f waagrecht gegen eine Wand rechts gedrückt wird; die Reibung trägt es."""
    return plan(m, (0, 0), {'F_G': (0, -m * G), 'F': (f, 0), 'F_N': (-f, 0), 'F_R': (0, m * G)}, 1.15, koerper=(60, 96), boden=False, wand=True, druck=('F', 'F_N'), fuell=HOLZ,
                orte={'F': (-1, 0.55), 'F_N': (1, 0.55), 'F_R': (0.87, -0.8), 'F_G': (-0.35, 0)})


def nur_gewicht(m, px):
    return plan(m, (0, -G), {'F_G': (0, -m * G)}, px, koerper=(66, 40), boden=False)


SIN, COS = (lambda grad: math.sin(math.radians(grad))), (lambda grad: math.cos(math.radians(grad)))


def boot(a):
    """Boot mit Wagen (900 kg) auf der Rampe mit 14°, Reibung 600 N, Beschleunigung a hangaufwärts."""
    return hang(900, 14, {'F_S': 900 * (G * SIN(14) + a) + 600, 'F_R': -600}, 0.014, koerper=(74, 34), fuell='#d5dbe2')


LOREN_S = 650 * (G * SIN(22) + (550 * G * SIN(22) - 600) / 1850) + 300                  # Seilkraft in z1
KLOTZ_A = G * (2.5 - 2 * (SIN(30) + 0.2 * COS(30))) / 4.5                               # Beschleunigung und Seilkraft in z5
KLOTZ_S = 2.5 * (G - KLOTZ_A)


AUFGABEN = [

 # ══ A Kräfte erkennen, Trägheit, Wechselwirkung, Normalkraft: Kern ════════════════════════════════
 dict(id='ak1', abschnitt='A', kompetenz='4.4-3', stufe='kern', titel='Welche Kraft ist gemeint?', lernen='normal', skizze=False,
  auftrag=r'Jede Beschreibung passt zu einer Kraft. Zu welcher?', teile=[
  w(r'Sie zieht einen Ball nach unten, der gerade nach oben fliegt.', ARTEN, 'Gewichtskraft',
    r'<p>Die Erde zieht den Ball immer nach unten, auch wenn er steigt. Sie wirkt ohne Berührung.</p>', "kraftart('')"),
  w(r'Sie hält ein Buch, das auf einem waagrechten Regalbrett liegt.', ARTEN, 'Normalkraft',
    r'<p>Das Brett drückt senkrecht zu seiner Oberfläche gegen das Buch, hier also nach oben.</p>', "kraftart('flaeche')"),
  w(r'Sie bremst ein Paket, das über den Boden rutscht.', ARTEN, 'Reibungskraft',
    r'<p>Sie wirkt an der Berührfläche, längs der Fläche und gegen die Bewegung.</p>', "kraftart('flaeche', laengs=True)"),
  w(r'Sie trägt eine Lampe, die an einem Kabel von der Decke hängt.', ARTEN, 'Seilkraft',
    r'<p>Kabel, Seil und Kette ziehen immer in ihrer eigenen Richtung am Körper, hier nach oben.</p>', "kraftart('seil')"),
  w(r'Sie schiebt dich beim Losgehen nach vorne.', ARTEN, 'Reibungskraft',
    r'<p>Dein Fuss drückt den Boden nach hinten, der Boden schiebt dich nach vorne. Das ist Haftreibung: Auf glattem Eis fehlt sie, und du kommst kaum vom Fleck.</p>', "kraftart('flaeche', laengs=True)"),
 ]),

 dict(id='ak2', abschnitt='A', kompetenz='4.4-4, 4.4-3', stufe='kern', titel='Alle Kräfte einzeichnen', lernen='normal', figur=[f_werkbank(), f_hallenkran(), f_strohballen(), f_ball()],
  auftrag=r'Zeichne den Körper als Rechteck oder Kreis und dazu alle Kräfte, die auf ihn wirken. Benenne sie. Gleich grosse Kräfte zeichnest du gleich lang.', teile=[
  t(r'Der Werkzeugkoffer (\(12.0\;\text{kg}\)) steht auf der Werkbank.', r'\(F_G\) nach unten, \(F_N\) nach oben, gleich gross',
    r'<p>Der Koffer ruht, also heben sich die Kräfte auf. Beide Beträge sind</p>\[ F_N = F_G = m \cdot g \]\[ F_G = 12.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 118\;\text{N} \]'
    r'<p>Die Werkbank drückt den Koffer nach oben. Dass der Koffer auf die Werkbank drückt, gehört nicht in diese Skizze: Diese Kraft wirkt auf die Werkbank.</p>',
    'summe_null(-12.0*kg*g, 12.0*kg*g)', werte=dict(m='12.0*kg', F_G='12*kg*g', F_N='12*kg*g'), figur_loesung=senkrecht(12, 'F_N', 0, 0.52)),
  t(r'Der Motor (\(80\;\text{kg}\)) hängt ruhig an der Kette.', r'\(F_G\) nach unten, \(F_S\) nach oben, gleich gross',
    r'<p>Eine Normalkraft gibt es nicht, weil der Motor auf nichts steht. Die Kette zieht ihn nach oben (Seilkraft).</p>\[ F_S = F_G = m \cdot g \]\[ F_G = 80\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 785\;\text{N} \]'
    r'<p>Der Motor ruht, darum ist die Gesamtkraft null.</p>',
    'summe_null(-80*kg*g, 80*kg*g)', werte=dict(m='80*kg', F_G='80*kg*g', F_S='80*kg*g'), figur_loesung=senkrecht(80, 'F_S', 0, 0.066)),
  t(r'Der Strohballen (\(250\;\text{kg}\)) gleitet mit konstanter Geschwindigkeit nach rechts. Das Seil zieht mit \(900\;\text{N}\).', r'\(F_G\) und \(F_N\) gleich gross, \(F_S\) nach rechts und \(F_R\) nach links gleich gross',
    r'<p>Konstante Geschwindigkeit heisst: Die Gesamtkraft ist null. Darum ist die Reibungskraft gleich gross wie die Seilkraft.</p>\[ F_R = F_S = 900\;\text{N} \]'
    r'<p>Senkrecht heben sich \(F_G\) und \(F_N\) auf. Eine zusätzliche Kraft «in Bewegungsrichtung» gibt es nicht.</p>',
    'summe_null(900*N, -900*N)', werte=dict(m='250*kg', F_S='900*N', F_R='900*N'), figur_loesung=waagrecht(250, {'F_S': 900}, {'F_R': 900}, 0.075, fuell='#ead9a0')),
  t(r'Der Ball (\(0.40\;\text{kg}\)) ist abgeworfen und fliegt schräg nach oben. Der Luftwiderstand ist vernachlässigbar.', r'nur \(F_G\) nach unten',
    r'<p>Nach dem Abwurf berührt die Hand den Ball nicht mehr, sie kann nicht mehr schieben. Es bleibt nur die Gewichtskraft.</p>\[ F_G = m \cdot g \]\[ F_G = 0.40\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 3.92\;\text{N} \]'
    r'<p>Der Ball steigt weiter, weil er träge ist. Die Gewichtskraft ist hier zugleich die Gesamtkraft: Sie macht den Ball beim Steigen langsamer.</p>',
    'not summe_null(-0.40*kg*g)', werte=dict(m='0.40*kg', F_G='0.40*kg*g', F_ges='0.40*kg*g'), figur_loesung=plan(0.40, (0, -G), {'F_G': (0, -0.40 * G)}, 11, boden=False, koerper=(30, 30), rund=True, fuell='#e9b84a')),
 ]),

 dict(id='ak3', abschnitt='A', kompetenz='4.4-4, 4.2-1', stufe='kern', titel='Gleitendes Werkstück', lernen='traegheit', skizze=False, kraefte_gegeben='richtung',
  figur=gleich([waagrecht(8, {'F_Schub': 30}, {}, 1.4, 'Skizze 1', koerper=(84, 40), boden=50, ges=False), waagrecht(8, {}, {}, 1.4, 'Skizze 2', koerper=(84, 40), boden=50, ges=False),
                waagrecht(8, {}, {'F_R': 30}, 1.4, 'Skizze 3', koerper=(84, 40), boden=50, ges=False)]),
  auftrag=r'Ein Werkstück bewegt sich in allen drei Fällen waagrecht nach rechts. Welche Skizze zeigt die Kräfte auf das Werkstück?', teile=[
  w(r'Eine Hand schiebt es an. Der Tisch ist so glatt, dass die Reibung vernachlässigbar ist.', SKIZZEN, 'Skizze 1',
    r'<p>Die Hand berührt das Werkstück und drückt es nach rechts. Es wird schneller.</p>', 'skizze(30*N - 0*N)'),
  w(r'Die Hand hat losgelassen. Das Werkstück gleitet auf dem glatten Tisch weiter.', SKIZZEN, 'Skizze 2',
    r'<p>Waagrecht wirkt keine Kraft mehr. Das Werkstück gleitet trotzdem weiter, gleich schnell und geradeaus: Es ist träge. Die Schubkraft geht nicht «mit».</p>', 'skizze(0*N - 0*N)'),
  w(r'Es gleitet vom glatten Tisch auf eine raue Fläche.', SKIZZEN, 'Skizze 3',
    r'<p>Jetzt wirkt die Reibungskraft, und zwar gegen die Bewegung. Sie macht das Werkstück langsamer.</p>', 'skizze(0*N - 30*N)'),
 ]),

 dict(id='ak4', abschnitt='A', kompetenz='4.2-1', stufe='kern', titel='Koffer im Tram', lernen='traegheit', skizze=False, figur=f_tram(),
  auftrag=r'Im Gang eines Trams steht frei ein Koffer auf leicht drehenden Rollen, die in alle Richtungen rollen können. Niemand hält ihn. Wohin rollt er im Tram, in Fahrtrichtung gesehen?', teile=[
  w(r'Das Tram bremst vor der Haltestelle.', WOHIN, 'nach vorne', r'<p>Das Tram wird langsamer, der Koffer behält seine Geschwindigkeit fast bei. Er rollt im Tram nach vorne.</p>', 'koffer(vor=-1.0)'),
  w(r'Das Tram fährt an.', WOHIN, 'nach hinten', r'<p>Der Koffer war in Ruhe und bleibt fast in Ruhe. Das Tram fährt unter ihm weg.</p>', 'koffer(vor=1.0)'),
  w(r'Das Tram fährt mit konstant \(40\;\text{km/h}\) geradeaus.', WOHIN, 'gar nicht', r'<p>Tram und Koffer sind gleich schnell und behalten ihre Geschwindigkeit. Wie schnell das Tram fährt, spielt keine Rolle.</p>', 'koffer()'),
  w(r'Das Tram fährt in eine Linkskurve.', WOHIN, 'nach rechts', r'<p>Der Koffer bewegt sich geradeaus weiter, während das Tram nach links abbiegt. Im Tram sieht das so aus, als würde er nach rechts gedrückt.</p>', 'koffer(links=1.0)'),
  t(r'Ein Fahrgast sagt: «Beim Bremsen drückt eine Kraft den Koffer nach vorne.» Was antwortest du?', r'Es gibt keine solche Kraft. Der Koffer ist träge und behält seine Geschwindigkeit, während das Tram langsamer wird.',
    r'<p>Zu jeder Kraft gehört ein Körper, der sie ausübt. Nach vorne drückt hier niemand: Der Boden trägt den Koffer nur, und die Erde zieht ihn nach unten.</p>'
    r'<p>Vom Trottoir aus gesehen fährt der Koffer einfach gleich schnell weiter. Langsamer wird nur das Tram, weil auf das Tram eine Bremskraft wirkt.</p>', "koffer(vor=-1.0) == 'nach vorne'"),
 ]),

 dict(id='ak5', abschnitt='A', kompetenz='4.4-1', stufe='kern', titel='Kraft und Gegenkraft', lernen='wechsel', skizze=False,
  auftrag=r'Welche Kraft ist nach dem Wechselwirkungsgesetz die Gegenkraft?', teile=[
  w(r'Die Schwimmerin drückt das Wasser nach hinten.', ('Die Erde zieht die Schwimmerin nach unten', 'Das Wasser drückt die Schwimmerin nach vorne', 'Das Wasser drückt die Schwimmerin nach hinten'),
    'Das Wasser drückt die Schwimmerin nach vorne', r'<p>Die beiden Körper tauschen die Rollen, und die Richtung kehrt um. Diese Kraft treibt die Schwimmerin an.</p>', "gegenkraft('Schwimmerin', 'drückt', 'Wasser', 'nach hinten')"),
  w(r'Der Reifen schiebt beim Anfahren die Strasse nach hinten.', ('Die Strasse schiebt den Reifen nach vorne', 'Die Strasse schiebt den Reifen nach hinten', 'Der Motor schiebt den Reifen nach vorne'),
    'Die Strasse schiebt den Reifen nach vorne', r'<p>Was ein Auto antreibt, ist die Kraft der Strasse auf die Reifen. Der Motor dreht nur die Räder.</p>', "gegenkraft('Reifen', 'schiebt', 'Strasse', 'nach hinten')"),
  w(r'Das Buch drückt den Tisch nach unten.', ('Die Erde zieht das Buch nach unten', 'Das Buch zieht die Erde nach oben', 'Der Tisch drückt das Buch nach oben'),
    'Der Tisch drückt das Buch nach oben', r'<p>Das ist die Normalkraft auf das Buch.</p>', "gegenkraft('Buch', 'drückt', 'Tisch', 'nach unten')"),
  w(r'Die Erde zieht das Buch auf dem Tisch nach unten.', ('Der Tisch drückt das Buch nach oben', 'Das Buch zieht die Erde nach oben', 'Das Buch drückt den Tisch nach unten'),
    'Das Buch zieht die Erde nach oben',
    r'<p>Die Gegenkraft wirkt immer auf den anderen Körper, hier auf die Erde. Die Normalkraft des Tisches ist zwar gleich gross wie die Gewichtskraft, sie wirkt aber auf dasselbe Buch. Darum ist sie nicht die Gegenkraft.</p>', "gegenkraft('Erde', 'zieht', 'Buch', 'nach unten')"),
 ]),

 dict(id='ak6', abschnitt='A', kompetenz='4.4-1, 4.2-1', stufe='kern', titel='Zwei Bürostühle', lernen='wechsel', skizze=False, figur=f_stuehle(),
  auftrag=r'Zwei Personen sitzen sich auf Bürostühlen gegenüber, die Füsse in der Luft. Mit dem Stuhl hat Person 1 eine Masse von \(90\;\text{kg}\) und Person 2 eine Masse von \(60\;\text{kg}\). '
          r'Person 1 stösst Person 2 mit den Händen weg. Die Reibung ist vernachlässigbar.', teile=[
  w(r'Wie gross ist die Kraft auf Person 1 im Vergleich zur Kraft auf Person 2?', GROSS, 'gleich gross',
    r'<p>Person 1 drückt Person 2 nach rechts, und Person 2 drückt Person 1 gleich stark nach links. Das gilt, obwohl nur Person 1 aktiv stösst.</p>', 'vergleich(45*N, 45*N)',
    figur_loesung=gleich([plan(90, (-0.5, 0), {'F_G': (0, -90 * G), 'F_N': (0, 90 * G), 'F': (-45, 0)}, 1.0, 'Person 1', koerper=(70, 46), kurz=KURZ, druck=('F',), boden=50),
                          plan(60, (0.75, 0), {'F_G': (0, -60 * G), 'F_N': (0, 60 * G), 'F': (45, 0)}, 1.0, 'Person 2', koerper=(70, 46), kurz=KURZ, druck=('F',), boden=50)])),
  w(r'Wer wird beim Stoss stärker beschleunigt?', ('Person 1', 'Person 2', 'beide gleich stark'), 'Person 2',
    r'<p>Die Kräfte sind gleich gross, die Massen nicht. Person 2 hat weniger Masse, ist also weniger träge und rollt schneller weg.</p>', 'staerker(45*N, 90*kg, 60*kg)'),
  t(r'Die beiden Kräfte sind gleich gross und entgegengesetzt. Warum bleiben trotzdem nicht beide stehen?', r'Die Kräfte wirken auf verschiedene Körper. Darum heben sie sich nicht auf.',
    r'<p>Aufheben können sich nur Kräfte auf denselben Körper. Zeichne jede Person einzeln: Auf Person 1 wirkt waagrecht nur eine Kraft nach links, auf Person 2 nur eine Kraft nach rechts. Beide haben also eine Gesamtkraft und werden schneller.</p>',
    'summe_null(N, -N) and not summe_null(N) and not summe_null(-N)'),
 ]),

 dict(id='ak7', abschnitt='A', kompetenz='4.4-3', stufe='kern', titel='Farbeimer', lernen='normal', figur=f_eimer(),
  auftrag=r'Ein Farbeimer (\(8.00\;\text{kg}\)) steht auf dem Boden. Wie gross ist die Normalkraft, mit der der Boden ihn trägt?', werte=dict(m='8.00*kg', F_G='8*kg*g'), teile=[
  t(r'Niemand berührt den Eimer.', r'\(F_N \approx 78.5\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Der Eimer ruht, also ist die Gesamtkraft null.</p>\[ F_N - F_G = 0 \]\[ F_N = F_G = m \cdot g \]\[ F_N = 8.00\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 78.5\;\text{N} \]'
    r'<p>Von den vier Fällen ist nur hier die Normalkraft gleich gross wie die Gewichtskraft.</p>', '8.00*kg*g', werte=dict(F_N='8*kg*g'), figur_loesung=plan(8, (0, 0), {'F_G': (0, -8 * G), 'F_N': (0, 8 * G)}, 0.8, koerper=(80, 26))),
  t(r'Eine Person drückt mit \(F = 40.0\;\text{N}\) senkrecht nach unten auf den Deckel.', r'\(F_N \approx 118\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Nach oben wirkt \(F_N\), nach unten wirken \(F_G\) und \(F\).</p>\[ F_N - F_G - F = 0 \]\[ F_N = m \cdot g + F \]\[ F_N = 8.00\;\text{kg} \cdot 9.81\;\text{m/s}^2 + 40.0\;\text{N} \approx 118\;\text{N} \]'
    r'<p>Der Boden muss jetzt den Eimer und die Kraft der Person tragen.</p>', '40.0*N + 8.00*kg*g', werte=dict(F='40.0*N', F_N='8*kg*g + 40*N'),
    figur_loesung=plan(8, (0, 0), {'F_G': (0, -8 * G), 'F_N': (0, 8 * G + 40), 'F': (0, -40)}, 0.8, koerper=(80, 26), druck=('F',))),
  t(r'Die Person zieht mit \(F = 30.0\;\text{N}\) am Henkel senkrecht nach oben.', r'\(F_N \approx 48.5\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Nach oben wirken jetzt \(F_N\) und \(F\).</p>\[ F_N + F - F_G = 0 \]\[ F_N = m \cdot g - F \]\[ F_N = 8.00\;\text{kg} \cdot 9.81\;\text{m/s}^2 - 30.0\;\text{N} \approx 48.5\;\text{N} \]'
    r'<p>Die Person trägt einen Teil des Gewichts, der Boden nur noch den Rest.</p>', '8.00*kg*g - 30.0*N', werte=dict(F='30.0*N', F_N='8*kg*g - 30*N'),
    figur_loesung=plan(8, (0, 0), {'F_G': (0, -8 * G), 'F_N': (0, 8 * G - 30), 'F': (0, 30)}, 0.8, koerper=(80, 26))),
  t(r'Mit welcher Kraft muss die Person nach oben ziehen, damit der Eimer den Boden gerade nicht mehr belastet?', r'\(F \approx 78.5\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Der Boden trägt nichts mehr, also ist \(F_N = 0\). Der Eimer ruht noch.</p>\[ F - F_G = 0 \]\[ F = m \cdot g \]\[ F = 8.00\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 78.5\;\text{N} \]'
    r'<p>Zieht die Person noch stärker, hebt der Eimer ab. Kleiner als null kann die Normalkraft nicht werden: Der Boden kann nur drücken, nicht ziehen.</p>', '8.00*kg*g', werte=dict(F='8*kg*g', F_N='0*N'),
    figur_loesung=plan(8, (0, 0), {'F_G': (0, -8 * G), 'F': (0, 8 * G)}, 0.8, koerper=(80, 26))),
 ]),

 dict(id='ak8', abschnitt='A', kompetenz='4.4-1, 4.4-3', stufe='kern', titel='Kraftmesser in der Schnur', lernen='wechsel', figur=f_umlenkung(),
  auftrag=r'Ein Kraftmesser hängt in einer Schnur zwischen zwei Rollen. An beiden Enden der Schnur hängt ein Körper mit \(4.0\;\text{kg}\), alles ist in Ruhe. Die Massen von Schnur und Kraftmesser und die Reibung sind vernachlässigbar.',
  werte=dict(m='4.0*kg', F_G='4*kg*g', F_S='4*kg*g'), teile=[
  t(r'Was zeigt der Kraftmesser an?', '39 N', r'<p><strong>Ansatz:</strong> Jeder Körper hängt ruhig, also gleicht die Kraft der Schnur seine Gewichtskraft aus. Diese Kraft herrscht überall in der Schnur, auch beim Kraftmesser.</p>'
    r'\[ F_S = m \cdot g \]\[ F_S = 4.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 39.2\;\text{N} \]<p>Links und rechts zieht die Schnur mit je \(39.2\;\text{N}\) am Kraftmesser. Er zeigt die Kraft auf einer Seite an, nicht die Summe der beiden und auch nicht null.</p>',
    'anzeige(4.0*kg*g)', wahl=('0 N', '39 N', '78 N'), figur_loesung=senkrecht(4, 'F_S', 0, 1.7, 'einer der Körper')),
  w(r'Der linke Körper wird entfernt, die Schnur dort an einem Haken in der Wand befestigt. Die Anzeige ist im Vergleich zu vorher …', GROSS, 'gleich gross',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p>Rechts hängt weiterhin derselbe Körper ruhig an der Schnur. Links zieht jetzt der Haken so stark, wie vorher der Körper gezogen hat. Für den Kraftmesser ändert sich nichts.</p>',
    'vergleich(4.0*kg*g, 4.0*kg*g)'),
  t(r'Beide Körper werden durch solche mit \(6.5\;\text{kg}\) ersetzt. Was zeigt der Kraftmesser an?', r'\(F_S \approx 63.8\;\text{N}\)',
    r'<p>Die Kräfte sind dieselben wie bei a), nur grösser.</p><p><strong>Ansatz:</strong> wie bei a).</p>\[ F_S = m \cdot g \]\[ F_S = 6.5\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 63.8\;\text{N} \]', '6.5*kg*g',
    werte=dict(m='6.5*kg', F_S='6.5*kg*g', F_G='6.5*kg*g')),
 ]),

 # ══ A: Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='av1', abschnitt='A', kompetenz='4.4-4, 4.4-1', stufe='vertiefung', titel='Zwei Harassen', lernen='wechsel', figur=f_harassen(),
  auftrag=r'Zwei Harassen mit Flaschen stehen übereinander auf dem Boden. Die obere hat eine Masse von \(m_1 = 12.0\;\text{kg}\), die untere eine Masse von \(m_2 = 18.0\;\text{kg}\).',
  werte=dict(m_1='12.0*kg', m_2='18.0*kg', F_G1='12*kg*g', F_G2='18*kg*g'), teile=[
  t(r'Zeichne alle Kräfte auf die <em>untere</em> Harasse und berechne sie.', r'\(F_G \approx 177\;\text{N}\), \(F_{\text{oben}} \approx 118\;\text{N}\), \(F_N \approx 294\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> zuerst die obere Harasse. Sie ruht, also drückt die untere sie mit \(F_{\text{unten}} = m_1 \cdot g\) nach oben. Nach dem Wechselwirkungsgesetz drückt die obere Harasse gleich stark auf die untere.</p>'
    r'\[ F_{\text{oben}} = F_{\text{unten}} = m_1 \cdot g \]\[ F_{\text{oben}} = 12.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 118\;\text{N} \]<p>Dann die untere Harasse, auch sie ruht:</p>\[ F_G = m_2 \cdot g \]\[ F_G = 18.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 177\;\text{N} \]'
    r'\[ F_N - F_G - F_{\text{oben}} = 0 \]\[ F_N = F_G + F_{\text{oben}} = (m_1 + m_2) \cdot g \]\[ F_N = (12.0\;\text{kg} + 18.0\;\text{kg}) \cdot 9.81\;\text{m/s}^2 \approx 294\;\text{N} \]'
    r'<p>Der Boden trägt beide Harassen. Auf die untere wirkt nicht die Gewichtskraft der oberen, sondern die Kraft, mit der die obere drückt. Hier sind die beiden gleich gross, in b) nicht mehr.</p>',
    '(18.0*kg*g, 12.0*kg*g, 18.0*kg*g + 12.0*kg*g)', werte=dict(F_G='18*kg*g', F_oben='12*kg*g', F_unten='12*kg*g', F_N='30*kg*g'),
    figur_loesung=gleich([plan(12, (0, 0), {'F_G': (0, -12 * G), 'F_unten': (0, 12 * G)}, 0.5, 'obere Harasse', koerper=(80, 22), links=('F_unten',)), plan(18, (0, 0), {'F_G': (0, -18 * G), 'F_N': (0, 30 * G), 'F_oben': (0, -12 * G)}, 0.5, 'untere Harasse', koerper=(80, 22), druck=('F_oben',))])),
  t(r'Eine Person zieht mit \(F = 50.0\;\text{N}\) senkrecht nach oben an der oberen Harasse. Mit welcher Kraft drückt die obere Harasse jetzt auf die untere, und wie gross ist die Normalkraft des Bodens?',
    r'\(F_{\text{oben}} \approx 67.7\;\text{N}\), \(F_N \approx 244\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Kräftegleichgewicht für jede Harasse einzeln. Auf die obere wirken nach oben die Person und die untere Harasse.</p>'
    r'\[ F + F_{\text{unten}} - m_1 \cdot g = 0 \]\[ F_{\text{unten}} = m_1 \cdot g - F \]\[ F_{\text{unten}} = 12.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 - 50.0\;\text{N} \approx 67.7\;\text{N} \]'
    r'<p>Gleich stark drückt die obere auf die untere Harasse.</p>\[ F_{\text{oben}} = F_{\text{unten}} \]\[ F_N = m_2 \cdot g + F_{\text{oben}} \]\[ F_N = 18.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 + 67.7\;\text{N} \approx 244\;\text{N} \]'
    r'<p>Beide Kräfte sind um \(50\;\text{N}\) kleiner als in a). Die Person entlastet die untere Harasse und den Boden gleich stark.</p>',
    '(12.0*kg*g - 50.0*N, (12.0*kg + 18.0*kg)*g - 50.0*N)', werte=dict(F='50.0*N', F_oben='12*kg*g - 50*N', F_unten='12*kg*g - 50*N', F_N='30*kg*g - 50*N'),
    figur_loesung=gleich([plan(12, (0, 0), {'F_G': (0, -12 * G), 'F_unten': (0, 12 * G - 50), 'F': (0, 50)}, 0.5, 'obere Harasse', koerper=(80, 22), links=('F_unten',)),
                          plan(18, (0, 0), {'F_G': (0, -18 * G), 'F_N': (0, 30 * G - 50), 'F_oben': (0, 50 - 12 * G)}, 0.5, 'untere Harasse', koerper=(80, 22), druck=('F_oben',))])),
 ]),

 # ══ B Federkraft, Reibung, Luftwiderstand: Kern ══════════════════════════════════════════════════
 dict(id='bk1', abschnitt='B', kompetenz='4.4-3', stufe='kern', titel='Federn, Reibung und Luft', lernen='reibung', skizze=False, probe=['mu_H', 'mu_G'],
  auftrag=r'Richtig oder falsch? Begründe oder nenne ein Gegenbeispiel.', teile=[
  w(r'Hängt man die doppelte Last an eine Feder, wird die Feder doppelt so lang.', RF, 'Falsch',
    r'<p>Die <em>Verlängerung</em> verdoppelt sich, nicht die Länge. Eine Feder, die ohne Last \(10\;\text{cm}\) und mit Last \(14\;\text{cm}\) lang ist, misst mit der doppelten Last \(18\;\text{cm}\).</p>', 'urteil(10 + 2*4 == 2*(10 + 4))'),
  w(r'Auf einem waagrechten Boden steht eine Kiste. Niemand schiebt oder zieht. Es wirkt keine Reibungskraft auf sie.', RF, 'Richtig',
    r'<p>Haftreibung hält nur dagegen, wenn etwas die Kiste verschieben will. \(\mu_{\text{H}} \cdot F_N\) ist der grösste mögliche Wert, nicht der Wert, der immer wirkt.</p>', 'urteil(haftkraft(0*N, 10*kg, 0.5).v == 0)',
    werte=dict(mu_H='0.5', F_N='10*kg*g')),
  w(r'Eine Kiste gleitet einmal auf der grossen und einmal auf der kleinen Seitenfläche, alle Seiten sind gleich rau. Auf der grossen Fläche ist die Reibungskraft grösser.', RF, 'Falsch',
    r'<p>In \(F_R = \mu_{\text{G}} \cdot F_N\) kommt die Fläche nicht vor. Die Reibungskraft ist in beiden Fällen gleich gross.</p>', 'urteil((0.4*10*kg*g).v > (0.4*10*kg*g).v)',
    werte=dict(mu_G='0.4', F_N='10*kg*g', F_R='0.4*10*kg*g')),
  w(r'Um eine Kiste loszuschieben, braucht es meist mehr Kraft, als um sie danach gleichmässig weiterzuschieben.', RF, 'Richtig',
    r'<p>Die Haftreibungszahl ist meist grösser als die Gleitreibungszahl.</p>', 'urteil((0.5*10*kg*g).v > (0.4*10*kg*g).v)'),
  w(r'Die Reibungszahl gibt man in Newton an.', RF, 'Falsch',
    r'<p>Sie ist das Verhältnis zweier Kräfte, Newton kürzt sich weg. Die Reibungszahl hat keine Einheit.</p>', 'urteil((40*N/(100*N)).d == N.d)'),
  w(r'Fährt ein Auto doppelt so schnell, ist auch der Luftwiderstand doppelt so gross.', RF, 'Falsch',
    r'<p>Er ist viermal so gross, denn er wächst mit dem Quadrat der Geschwindigkeit.</p>', 'urteil(((60*km/h)**2).v == 2*((30*km/h)**2).v)'),
 ]),

 dict(id='bk2', abschnitt='B', kompetenz='4.4-3', stufe='kern', titel='Drei Federn', lernen='feder', skizze=False,
  auftrag=r'Die drei Aufgaben sind voneinander unabhängig. Das Federgesetz gilt auch, wenn eine Feder zusammengedrückt wird: \(s\) ist dann die Verkürzung.', teile=[
  t(r'Die Feder in einem Kugelschreiber hat die Federkonstante \(400\;\text{N/m}\). Du drückst sie um \(5.0\;\text{mm}\) zusammen. Welche Kraft brauchst du?', r'\(F = 2.0\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Federgesetz.</p>\[ s = 5.0\;\text{mm} = \frac{5.0\;\text{m}}{1000} = 0.0050\;\text{m} \]\[ F = D \cdot s \]\[ F = 400\;\text{N/m} \cdot 0.0050\;\text{m} = 2.0\;\text{N} \]'
    r'<p>Das entspricht der Gewichtskraft von zwei Tafeln Schokolade. Ein Daumen schafft das leicht.</p>', '400*N/m*5.0*mm', werte=dict(D='400*N/m', s='5.0*mm', F='2.0*N')),
  t(r'Eine Zugfeder an einem Garagentor wird mit \(270\;\text{N}\) gezogen und dabei \(30.0\;\text{cm}\) länger. Wie gross ist die Federkonstante?', r'\(D = 900\;\text{N/m}\)',
    r'<p><strong>Ansatz:</strong> Federgesetz, nach der Federkonstante umgestellt.</p>\[ s = 30.0\;\text{cm} = \frac{30.0\;\text{m}}{100} = 0.300\;\text{m} \]\[ F = D \cdot s \]\[ D = \frac{F}{s} \]\[ D = \frac{270\;\text{N}}{0.300\;\text{m}} = 900\;\text{N/m} \]'
    r'<p>Für jeden Zentimeter braucht es \(9\;\text{N}\) mehr.</p>', '270*N/(30.0*cm)', werte=dict(D='900*N/m', s='30.0*cm', F='270*N')),
  t(r'Die Federgabel eines Mountainbikes hat die Federkonstante \(8.0\;\text{kN/m}\). Beim Aufsitzen wird sie mit \(400\;\text{N}\) belastet. Um wie viele Zentimeter federt sie ein?', r'\(s = 5.0\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Federgesetz, nach der Verkürzung umgestellt.</p>\[ D = 8.0\;\text{kN/m} = 8.0 \cdot 1000\;\text{N/m} = 8000\;\text{N/m} \]\[ F = D \cdot s \]\[ s = \frac{F}{D} \]\[ s = \frac{400\;\text{N}}{8000\;\text{N/m}} = 0.050\;\text{m} = 5.0\;\text{cm} \]'
    r'<p>Diese Feder ist \(20\)-mal so hart wie die Feder im Kugelschreiber.</p>', '400*N/(8.0*kN/m)', werte=dict(D='8.0*kN/m', F='400*N', s='5.0*cm')),
 ]),

 dict(id='bk3', abschnitt='B', kompetenz='4.4-3', stufe='kern', titel='Blumenampel', lernen='federwaage', figur=f_ampel(),
  auftrag=r'Eine Feder ist ohne Last \(24.0\;\text{cm}\) lang. Mit einer Blumenampel (\(1.60\;\text{kg}\)) ist sie \(32.0\;\text{cm}\) lang. Die Masse der Feder ist vernachlässigbar.', werte=dict(D='1.6*kg*g/(8.0*cm)', l_0='24.0*cm'), teile=[
  t(r'Wie gross ist die Federkonstante?', r'\(D \approx 196\;\text{N/m}\)',
    r'<p><strong>Ansatz:</strong> Die Ampel hängt ruhig, also ist die Federkraft gleich gross wie die Gewichtskraft. In das Federgesetz gehört die Verlängerung, nicht die Länge.</p>'
    r'\[ s = 32.0\;\text{cm} - 24.0\;\text{cm} = 8.0\;\text{cm} = 0.080\;\text{m} \]\[ F_F = F_G \]\[ D \cdot s = m \cdot g \]\[ D = \frac{m \cdot g}{s} \]\[ D = \frac{1.60\;\text{kg} \cdot 9.81\;\text{m/s}^2}{0.080\;\text{m}} \approx 196\;\text{N/m} \]'
    r'<p>Für jeden Zentimeter Verlängerung braucht es rund \(2\;\text{N}\).</p>', '1.60*kg*g/(32.0*cm - 24.0*cm)', werte=dict(m='1.60*kg', s='8.0*cm', F_G='1.6*kg*g', F_F='1.6*kg*g'),
    figur_loesung=plan(1.6, (0, 0), {'F_G': (0, -1.6 * G), 'F_F': (0, 1.6 * G)}, 2.6, koerper=(66, 40), boden=False)),
  t(r'Nach dem Giessen hat die Ampel eine Masse von \(2.30\;\text{kg}\). Wie lang ist die Feder jetzt?', r'\(l = 35.5\;\text{cm}\)',
    r'<p>Es sind dieselben Kräfte wie bei a), nur grösser.</p><p><strong>Ansatz:</strong> Federgesetz, nach der Verlängerung umgestellt. Dazu kommt die Länge ohne Last \(l_0\).</p>'
    r'\[ D \cdot s = m \cdot g \]\[ s = \frac{m \cdot g}{D} \]\[ s = \frac{2.30\;\text{kg} \cdot 9.81\;\text{m/s}^2}{196.2\;\text{N/m}} = 0.115\;\text{m} = 11.5\;\text{cm} \]\[ l = l_0 + s \]\[ l = 24.0\;\text{cm} + 11.5\;\text{cm} = 35.5\;\text{cm} \]'
    r'<p>Gerechnet ist mit dem nicht gerundeten Wert der Federkonstante. Durch das Wasser wird die Feder \(3.5\;\text{cm}\) länger.</p>',
    '24.0*cm + (32.0*cm - 24.0*cm)*(2.30*kg/(1.60*kg))', werte=dict(m='2.30*kg', s='11.5*cm', l='35.5*cm', F_G='2.3*kg*g', F_F='2.3*kg*g'),
    figur_loesung=plan(2.3, (0, 0), {'F_G': (0, -2.3 * G), 'F_F': (0, 2.3 * G)}, 2.6, koerper=(66, 40), boden=False)),
  t(r'Ab \(40.0\;\text{cm}\) Länge wird die Feder überdehnt. Welche Masse darf höchstens daran hängen?', r'\(m = 3.20\;\text{kg}\)',
    r'<p>Es sind dieselben Kräfte wie bei a).</p><p><strong>Ansatz:</strong> Kräftegleichgewicht, nach der Masse umgestellt.</p>\[ s = 40.0\;\text{cm} - 24.0\;\text{cm} = 16.0\;\text{cm} = 0.160\;\text{m} \]\[ m \cdot g = D \cdot s \]\[ m = \frac{D \cdot s}{g} \]'
    r'\[ m = \frac{196.2\;\text{N/m} \cdot 0.160\;\text{m}}{9.81\;\text{m/s}^2} = 3.20\;\text{kg} \]<p>Kontrolle ohne Rechnung: \(16.0\;\text{cm}\) sind das Doppelte von \(8.0\;\text{cm}\), also darf die Masse doppelt so gross sein wie in a).</p>',
    '1.60*kg*(40.0*cm - 24.0*cm)/(32.0*cm - 24.0*cm)', werte=dict(m='3.2*kg', s='16.0*cm', F_G='3.2*kg*g', F_F='3.2*kg*g'),
    figur_loesung=plan(3.2, (0, 0), {'F_G': (0, -3.2 * G), 'F_F': (0, 3.2 * G)}, 2.6, koerper=(66, 40), boden=False)),
 ]),

 dict(id='bk4', abschnitt='B', kompetenz='4.4-3', stufe='kern', titel='Reibung im Alltag', lernen='reibung', skizze=False,
  auftrag=r'Welche Reibung ist gemeint?', teile=[
  w(r'Ein Laptop liegt auf einem schrägen Pult. Sie verhindert, dass er rutscht.', REIBARTEN, 'Haftreibung', r'<p>Die Flächen bewegen sich nicht gegeneinander.</p>', 'reibungsart(gleitet=False)'),
  w(r'Ein beladener Handwagen rollt auf ebenem Boden aus. Sie wirkt zwischen Rädern und Boden und macht ihn langsamer.', REIBARTEN, 'Rollreibung', r'<p>Rad und Boden verformen sich beim Rollen ein wenig. Rollreibung ist viel kleiner als Gleitreibung, darum haben schwere Dinge Räder.</p>', 'reibungsart(gleitet=False, rollt_aus=True)'),
  w(r'Ein Auto rutscht mit blockierten Rädern über die Strasse. Sie bremst das Auto.', REIBARTEN, 'Gleitreibung', r'<p>Die Räder drehen sich nicht, der Gummi gleitet über den Asphalt.</p>', 'reibungsart(gleitet=True)'),
  w(r'Ein Velo fährt an, ohne dass das Hinterrad durchdreht. Sie schiebt das Velo nach vorne.', REIBARTEN, 'Haftreibung',
    r'<p>Das Rad dreht sich, aber dort, wo es die Strasse berührt, gleitet es nicht. Haftreibung kann also auch antreiben.</p>', 'reibungsart(gleitet=False)'),
 ]),

 dict(id='bk5', abschnitt='B', kompetenz='4.4-3', stufe='kern', titel='Schrank verschieben', lernen='kiste', quelle='Stahl auf Beton', figur=f_schrank(),
  auftrag=r'Ein Stahlschrank (\(90.0\;\text{kg}\)) steht auf einem ebenen Betonboden. Eine Person schiebt ihn waagrecht. Für Stahl auf Beton gilt \(\mu_{\text{H}} = 0.35\) und \(\mu_{\text{G}} = 0.20\).',
  werte=dict(m='90.0*kg', mu_H='0.35', mu_G='0.20', F_N='90*kg*g', F_G='90*kg*g', F_Hmax='0.35*90*kg*g'), teile=[
  t(r'Wie gross kann die Haftreibungskraft höchstens werden?', r'\(F_{\text{H,max}} \approx 309\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> grösste Haftreibungskraft. Auf ebenem Boden ist \(F_N = F_G\), solange die Person waagrecht schiebt.</p>\[ F_{\text{H,max}} = \mu_{\text{H}} \cdot F_N = \mu_{\text{H}} \cdot m \cdot g \]\[ F_{\text{H,max}} = 0.35 \cdot 90.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 309\;\text{N} \]'
    r'<p>Schiebt die Person stärker, rutscht der Schrank los. Die Skizze zeigt die Grenze.</p>', '0.35*(90.0*kg*g)', werte=dict(F_Schub='0.35*90*kg*g', F_R='0.35*90*kg*g'),
    figur_loesung=waagrecht(90, {'F_Schub': 0.35 * 90 * G}, {'F_R': 0.35 * 90 * G}, 0.3)),
  t(r'Die Person schiebt mit \(250\;\text{N}\). Bewegt sich der Schrank, und wie gross ist die Reibungskraft?', r'Nein. Die Reibungskraft beträgt \(F_R = 250\;\text{N}\).',
    r'<p><strong>Ansatz:</strong> Schubkraft mit der grössten Haftreibungskraft vergleichen.</p>\[ 250\;\text{N} \lt 309\;\text{N} \]<p>Der Schrank bleibt stehen, also heben sich die waagrechten Kräfte auf.</p>\[ F_{\text{Schub}} - F_R = 0 \]\[ F_R = F_{\text{Schub}} = 250\;\text{N} \]'
    r'<p>Die Haftreibung hält genau so stark dagegen, wie geschoben wird. Sie beträgt nicht \(309\;\text{N}\), sonst würde der Schrank rückwärts rutschen.</p>',
    '(haftkraft(250*N, 90.0*kg, 0.35), 250*N < 0.35*90.0*kg*g)', werte=dict(F_Schub='250*N', F_R='250*N'), figur_loesung=waagrecht(90, {'F_Schub': 250}, {'F_R': 250}, 0.3)),
  t(r'Der Schrank gleitet jetzt. Mit welcher Kraft schiebt ihn die Person mit konstanter Geschwindigkeit weiter?', r'\(F_{\text{Schub}} \approx 177\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Konstante Geschwindigkeit heisst, die Schubkraft ist gleich gross wie die Gleitreibungskraft.</p>\[ F_{\text{Schub}} = F_R = \mu_{\text{G}} \cdot m \cdot g \]\[ F_{\text{Schub}} = 0.20 \cdot 90.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 177\;\text{N} \]'
    r'<p>Das ist gut halb so viel wie beim Losschieben. Darum lohnt es sich, in Bewegung zu bleiben.</p>', '0.20*(90.0*kg*g)', werte=dict(F_Schub='0.20*90*kg*g', F_R='0.20*90*kg*g'), figur_loesung=waagrecht(90, {'F_Schub': 0.2 * 90 * G}, {'F_R': 0.2 * 90 * G}, 0.3)),
  t(r'Ausgeräumt hat der Schrank noch \(60.0\;\text{kg}\). Welche Schubkraft braucht es jetzt mindestens zum Losschieben?', r'\(F_{\text{Schub}} \approx 206\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> wie bei a), mit der kleineren Masse.</p>\[ F_{\text{Schub}} = \mu_{\text{H}} \cdot m \cdot g \]\[ F_{\text{Schub}} = 0.35 \cdot 60.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 206\;\text{N} \]'
    r'<p>Ein Drittel weniger Masse, ein Drittel weniger Kraft. Jetzt reichen auch die \(250\;\text{N}\) aus b).</p>', '0.35*(90.0*kg*g)*(60.0*kg/(90.0*kg))',
    werte=dict(m='60.0*kg', F_G='60*kg*g', F_N='60*kg*g', F_Schub='0.35*60*kg*g', F_R='0.35*60*kg*g'), figur_loesung=waagrecht(60, {'F_Schub': 0.35 * 60 * G}, {'F_R': 0.35 * 60 * G}, 0.3)),
 ]),

 dict(id='bk6', abschnitt='B', kompetenz='4.4-3', stufe='kern', titel='Messung mit dem Kraftmesser', lernen='reibung', quelle='Holz auf Holz',
  figur=[f_messung(), graph([([(0, 0), (2, 4), (2.1, 3), (5, 3)], '#b85a00', '', (0, 0))], 5, 1, 5, 1, ('t', '', 's'), ('F', '', 'N'),
                            'Kraft-Zeit-Diagramm: Die Kraft steigt in 2 Sekunden gleichmässig auf 4 Newton, fällt dann rasch auf 3 Newton und bleibt so.')],
  auftrag=r'Eine kleine Winde zieht einen Holzklotz (\(0.800\;\text{kg}\)) an einer waagrechten Schnur über ein waagrechtes Holzbrett. Zuerst steht der Klotz, danach gleitet er mit konstanter Geschwindigkeit. Das Diagramm zeigt die Kraft \(F\) am Kraftmesser.',
  werte=dict(m='0.800*kg', F_N='0.8*kg*g', F_G='0.8*kg*g', F_Hmax='4.0*N'), teile=[
  t(r'Lies ab: Wie gross ist die grösste Haftreibungskraft, wie gross die Gleitreibungskraft?', r'\(F_{\text{H,max}} = 4.0\;\text{N}\), \(F_R = 3.0\;\text{N}\)',
    r'<p>Bis \(2\;\text{s}\) steht der Klotz. Die Haftreibung wächst mit der Zugkraft mit, bis zum Höchstwert \(4.0\;\text{N}\). Dann rutscht er los.</p><p>Danach gleitet er gleichmässig. Die Zugkraft ist jetzt gleich gross wie die Gleitreibungskraft, also \(3.0\;\text{N}\).</p>',
    '(4.0*N, 3.0*N)', werte=dict(F_R='3.0*N'),
    figur_loesung=gleich([waagrecht(0.8, {'F': 4}, {'F_R': 4}, 13, 'kurz vor dem Losrutschen', fuell=HOLZ), waagrecht(0.8, {'F': 3}, {'F_R': 3}, 13, 'beim Gleiten', fuell=HOLZ)])),
  t(r'Berechne die beiden Reibungszahlen und vergleiche sie mit den Richtwerten für Holz auf Holz.', r'\(\mu_{\text{H}} \approx 0.51\), \(\mu_{\text{G}} \approx 0.38\); beide liegen nahe bei den Richtwerten \(0.5\) und \(0.4\).',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Reibungsgesetz, nach der Reibungszahl umgestellt. Auf dem waagrechten Brett ist \(F_N = m \cdot g\).</p>'
    r'\[ F_{\text{H,max}} = \mu_{\text{H}} \cdot F_N \]\[ \mu_{\text{H}} = \frac{F_{\text{H,max}}}{m \cdot g} \]\[ \mu_{\text{H}} = \frac{4.0\;\text{N}}{0.800\;\text{kg} \cdot 9.81\;\text{m/s}^2} \approx 0.51 \]'
    r'\[ \mu_{\text{G}} = \frac{F_R}{m \cdot g} \]\[ \mu_{\text{G}} = \frac{3.0\;\text{N}}{0.800\;\text{kg} \cdot 9.81\;\text{m/s}^2} \approx 0.38 \]'
    r'<p>Die Einheiten kürzen sich weg. Wie immer bei solchen Messungen hängt das Ergebnis davon ab, wie glatt das Holz ist.</p>',
    '(4.0*N/(0.800*kg*g), 3.0*N/(0.800*kg*g), None, None)', werte=dict(F_R='3.0*N', mu_H='4*N/(0.8*kg*g)', mu_G='3*N/(0.8*kg*g)')),
 ]),

 dict(id='bk7', abschnitt='B', kompetenz='4.4-4, 4.2-2', stufe='kern', titel='Velo auf ebener Strasse', lernen='luft', figur=f_velo(),
  beleg=r'\(c_w\) und Rollreibung: Richtwerte',
  auftrag=r'Eine Person fährt mit konstanter Geschwindigkeit auf ebener Strasse, zusammen mit dem Velo hat sie eine Masse von \(85\;\text{kg}\). Es ist windstill. Für den Luftwiderstand gilt \(F_L = \frac{1}{2} \cdot c_w \cdot A \cdot \rho_L \cdot v^2\) mit '
          r'\(c_w = 0.69\), der Stirnfläche \(A = 0.55\;\text{m}^2\) und der Dichte der Luft \(\rho_L = 1.2\;\text{kg/m}^3\). Die Rollreibungskraft beträgt bei jeder Geschwindigkeit \(4.5\;\text{N}\).',
  werte=dict(m='85*kg', c_w='0.69', A='0.55*m**2', rho_L='1.2*kg/m**3', F_R='4.5*N'), teile=[
  t(r'Wie gross ist der Luftwiderstand bei \(18\;\text{km/h}\)?', r'\(F_L \approx 5.7\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> gegebene Formel, Geschwindigkeit in \(\text{m/s}\).</p>\[ v = 18\;\text{km/h} = \frac{18 \cdot 1000\;\text{m}}{3600\;\text{s}} = 5.0\;\text{m/s} \]<p>Alles ausser der Geschwindigkeit bleibt gleich. Diese Werte sind hier zu \(k\) zusammengefasst:</p>\[ F_L = k \cdot v^2 \]\[ k = \frac{1}{2} \cdot c_w \cdot A \cdot \rho_L \]'
    r'\[ k = \frac{1}{2} \cdot 0.69 \cdot 0.55\;\text{m}^2 \cdot 1.2\;\text{kg/m}^3 \]\[ k = 0.2277\;\text{kg/m} \]\[ F_L = 0.2277\;\text{kg/m} \cdot (5.0\;\text{m/s})^2 \approx 5.7\;\text{N} \]<p>Bei diesem Tempo sind Luftwiderstand und Rollreibung ähnlich gross.</p>',
    '0.5*0.69*(0.55*m**2)*(1.2*kg/m**3)*(18*km/h)**2', werte=dict(k='0.2277*kg/m', v='18*km/h', F_L='0.5*0.69*0.55*1.2*25*N'),
    figur_loesung=waagrecht(85, {'F_A': 0.5 * 0.69 * 0.55 * 1.2 * 25 + 4.5}, {'F_L': 0.5 * 0.69 * 0.55 * 1.2 * 25, 'F_R': 4.5}, 3.2)),
  t(r'Wie gross ist er bei \(36\;\text{km/h}\)? Vergleiche mit a).', r'\(F_L \approx 23\;\text{N}\), viermal so viel wie bei a)',
    r'<p><strong>Ansatz:</strong> wie bei a), \(k\) ist gleich geblieben.</p>\[ v = 36\;\text{km/h} = \frac{36 \cdot 1000\;\text{m}}{3600\;\text{s}} = 10\;\text{m/s} \]\[ F_L = k \cdot v^2 \]'
    r'\[ F_L = 0.2277\;\text{kg/m} \cdot (10\;\text{m/s})^2 \approx 23\;\text{N} \]<p>Die Geschwindigkeit ist doppelt so gross, ihr Quadrat viermal.</p><p>Jetzt ist der Luftwiderstand rund fünfmal so gross wie die Rollreibung.</p>',
    '(4*0.5*0.69*(0.55*m**2)*(1.2*kg/m**3)*(18*km/h)**2,)', werte=dict(k='0.2277*kg/m', v='36*km/h', F_L='0.5*0.69*0.55*1.2*100*N'),
    figur_loesung=waagrecht(85, {'F_A': 0.5 * 0.69 * 0.55 * 1.2 * 100 + 4.5}, {'F_L': 0.5 * 0.69 * 0.55 * 1.2 * 100, 'F_R': 4.5}, 3.2)),
  t(r'Welche Antriebskraft braucht es bei konstant \(36\;\text{km/h}\)?', r'\(F_A \approx 27\;\text{N}\)',
    r'<p>Die Kräfte sind dieselben wie bei b).</p><p><strong>Ansatz:</strong> Konstante Geschwindigkeit heisst, die Gesamtkraft ist null. Der Antrieb gleicht Luftwiderstand und Rollreibung aus.</p>'
    r'\[ F_A - F_L - F_R = 0 \]\[ F_A = F_L + F_R \]\[ F_A = 22.8\;\text{N} + 4.5\;\text{N} \approx 27\;\text{N} \]<p>Bei \(18\;\text{km/h}\) sind es nur \(10\;\text{N}\). Schnell fahren kostet vor allem wegen der Luft so viel Kraft.</p>',
    '0.5*0.69*(0.55*m**2)*(1.2*kg/m**3)*(36*km/h)**2 + 4.5*N', werte=dict(F_L='0.5*0.69*0.55*1.2*100*N', F_A='(0.5*0.69*0.55*1.2*100 + 4.5)*N')),
 ]),

 # ══ B: Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='bv1', abschnitt='B', kompetenz='4.4-3, 4.4-4', stufe='vertiefung', titel='Brett an der Wand', lernen='reibung', quelle='Holz auf Holz', figur=f_brett(),
  auftrag=r'Eine Person drückt ein Holzbrett (\(2.50\;\text{kg}\)) mit der Kraft \(F\) waagrecht gegen eine senkrechte Holzwand. Zwischen Brett und Wand gilt \(\mu_{\text{H}} = 0.50\) und \(\mu_{\text{G}} = 0.40\). Die Reibung an den Händen ist vernachlässigbar.',
  werte=dict(m='2.50*kg', mu_H='0.50', mu_G='0.40', F_G='2.5*kg*g', F_R='2.5*kg*g', F_Hmax='2.5*kg*g'), teile=[
  t(r'Wie stark muss die Person mindestens drücken, damit das Brett nicht rutscht?', r'\(F \approx 49.1\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Das Brett ruht, waagrecht und senkrecht heben sich die Kräfte auf. Die Normalkraft kommt von der Wand und ist waagrecht.</p>\[ F_N = F \]\[ F_R = F_G = m \cdot g \]'
    r'<p>An der Grenze ist die Haftreibung am grössten:</p>\[ F_{\text{H,max}} = \mu_{\text{H}} \cdot F_N = \mu_{\text{H}} \cdot F \]\[ \mu_{\text{H}} \cdot F = m \cdot g \]\[ F = \frac{m \cdot g}{\mu_{\text{H}}} \]\[ F = \frac{2.50\;\text{kg} \cdot 9.81\;\text{m/s}^2}{0.50} \approx 49.1\;\text{N} \]'
    r'<p>Das ist doppelt so viel wie die Gewichtskraft. Das Brett zu tragen wäre leichter, als es an die Wand zu drücken.</p>',
    '2.50*kg*g/0.50', werte=dict(F='5*kg*g', F_N='5*kg*g'), figur_loesung=an_der_wand(2.5, 5 * G)),
  t(r'Das Brett ist ins Rutschen gekommen. Wie stark muss die Person drücken, damit es mit konstanter Geschwindigkeit nach unten gleitet?', r'\(F \approx 61.3\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Konstante Geschwindigkeit heisst, die Gesamtkraft ist null. Die Reibungskraft ist wieder gleich gross wie die Gewichtskraft, jetzt aber als Gleitreibung.</p>'
    r'\[ \mu_{\text{G}} \cdot F = m \cdot g \]\[ F = \frac{m \cdot g}{\mu_{\text{G}}} \]\[ F = \frac{2.50\;\text{kg} \cdot 9.81\;\text{m/s}^2}{0.40} \approx 61.3\;\text{N} \]'
    r'<p>Das ist mehr als bei a): Rutscht das Brett einmal, reicht die Kraft aus a) nicht mehr, es würde immer schneller.</p>',
    '2.50*kg*g/0.40', werte=dict(F='6.25*kg*g', F_N='6.25*kg*g'), figur_loesung=an_der_wand(2.5, 6.25 * G)),
 ]),

 dict(id='bv2', abschnitt='B', kompetenz='4.4-3', stufe='vertiefung', titel='Zwei Federn im Prüfstand', lernen='feder', skizze=False,
  figur=graph([([(0, 0), (20, 60)], '#1f5fa8', 'A', (17.8, 43)), ([(0, 0), (12, 60)], '#b85a00', 'B', (8.6, 50))], 20, 4, 60, 10, ('s', '', 'cm'), ('F', '', 'N'),
              'Kraft-Weg-Diagramm zweier Federn. Beide Linien sind Geraden durch den Ursprung. Feder A erreicht 60 Newton bei 20 Zentimetern, Feder B bei 12 Zentimetern.'),
  auftrag=r'In einem Prüfstand werden zwei Zugfedern gedehnt. Das Diagramm zeigt die Zugkraft \(F\) und die Verlängerung \(s\).', teile=[
  t(r'Bestimme die Federkonstanten der beiden Federn. Welche Feder ist härter?', r'\(D_A = 300\;\text{N/m}\), \(D_B = 500\;\text{N/m}\); Feder B ist härter.',
    r'<p><strong>Ansatz:</strong> Die Federkonstante ist die Steigung der Geraden. Am genauesten wird es mit einem Punkt weit weg vom Ursprung.</p>\[ D = \frac{F}{s} \]'
    r'\[ D_A = \frac{60\;\text{N}}{0.20\;\text{m}} = 300\;\text{N/m} \]\[ D_B = \frac{60\;\text{N}}{0.12\;\text{m}} = 500\;\text{N/m} \]<p>Je steiler die Gerade, desto härter die Feder.</p>',
    '(60*N/(20*cm), 60*N/(12*cm))', werte=dict(F='60*N', s='0.20*m', D='300*N/m', D_A='300*N/m', D_B='500*N/m')),
  t(r'Die beiden Federn werden aneinandergehängt, und am unteren Ende zieht eine Kraft von \(45\;\text{N}\). Um wie viele Zentimeter werden sie zusammen länger? Die Massen der Federn sind vernachlässigbar.', r'\(s = 24\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Jede Feder gibt die Kraft unverändert an die andere weiter. An beiden ziehen also \(45\;\text{N}\), und die Verlängerungen addieren sich.</p>'
    r'\[ s_A = \frac{F}{D_A} \]\[ s_A = \frac{45\;\text{N}}{300\;\text{N/m}} = 0.15\;\text{m} \]\[ s_B = \frac{F}{D_B} \]\[ s_B = \frac{45\;\text{N}}{500\;\text{N/m}} = 0.090\;\text{m} \]\[ s = s_A + s_B \]\[ s = 0.15\;\text{m} + 0.090\;\text{m} = 0.24\;\text{m} = 24\;\text{cm} \]'
    r'<p>Zusammen sind die Federn weicher als jede einzelne: Für dieselbe Kraft geben sie mehr nach.</p>',
    '45*N/(60*N)*(20*cm + 12*cm)', werte=dict(F='45*N', D_A='300*N/m', D_B='500*N/m', s_A='15*cm', s_B='9*cm', s='24*cm')),
 ]),

 # ══ C Grundgesetz auf gerader Bahn: Kern ══════════════════════════════════════════════════════════
 dict(id='ck8', abschnitt='C', kompetenz='4.2-1, 4.2-2', stufe='kern', titel='Kraft und Bewegung', lernen='traegheit', skizze=False,
  auftrag=r'Richtig oder falsch? Begründe oder nenne ein Gegenbeispiel.',
  werte=dict(F_ges='0*N', m='1000*kg', a='0*m/s**2'), probe=['m'], teile=[
  w(r'Ein Zug fährt mit konstanter Geschwindigkeit geradeaus. Die Gesamtkraft auf ihn ist null.', RF, 'Richtig',
    r'<p>Die Geschwindigkeit ändert sich nicht, also ist \(a = 0\) und damit auch \(F_{\text{ges}} = m \cdot a = 0\). Antrieb und Fahrwiderstand heben sich auf.</p>',
    'urteil(((30*m/s - 30*m/s)/(10*s)*400*kg).v == 0)'),
  w(r'Ein Körper bewegt sich immer in die Richtung, in die die Gesamtkraft zeigt.', RF, 'Falsch',
    r'<p>Beim Bremsen zeigt die Gesamtkraft gegen die Bewegung. Sie gibt die Richtung der Beschleunigung an, nicht die Richtung der Bewegung.</p>',
    'urteil(not (10*m/s - 500*N/(1000*kg)*(1*s)).v > 0)'),
  w(r'Die Masse bleibt gleich, die Gesamtkraft wird verdoppelt. Dann verdoppelt sich die Beschleunigung.', RF, 'Richtig',
    r'<p>Kraft und Beschleunigung sind bei gleicher Masse proportional.</p>', 'urteil((1200*N/(300*kg)).v == 2*(600*N/(300*kg)).v)'),
  w(r'Die Gesamtkraft bleibt gleich, die Masse wird verdoppelt. Dann verdoppelt sich die Beschleunigung.', RF, 'Falsch',
    r'<p>Sie halbiert sich. Die doppelte Masse ist doppelt so träge.</p>', 'urteil((600*N/(600*kg)).v == 2*(600*N/(300*kg)).v)'),
  w(r'Um eine Kiste mit konstanter Geschwindigkeit zu schieben, muss die Schubkraft grösser sein als die Reibungskraft.', RF, 'Falsch',
    r'<p>Sie muss gleich gross sein. Wäre sie grösser, würde die Kiste schneller. Nur beim Anfahren braucht es mehr.</p>', 'urteil((40*N + 20*kg*(0*m/s**2)).v > 40)'),
  w(r'Ein Wagen rollt ganz ohne Reibung geradeaus auf ebenem Boden. Niemand schiebt ihn. Er bleibt gleich schnell.', RF, 'Richtig',
    r'<p>In Fahrtrichtung wirkt keine Kraft, also ändert sich die Geschwindigkeit nicht (Trägheitsgesetz).</p>', 'urteil(anfahrt(F=0*N, m=900*kg, t=10*s).v == 0)'),
 ]),

 dict(id='ck11', abschnitt='C', kompetenz='4.2-1', stufe='kern', titel='Drei kurze Rechnungen', lernen='gesetz', skizze=False,
  auftrag=r'Die drei Aufgaben sind voneinander unabhängig.', teile=[
  t(r'Ein E-Scooter mit Person (\(95\;\text{kg}\)) fährt mit \(0.80\;\text{m/s}^2\) an. Wie gross ist die Gesamtkraft?', r'\(F_{\text{ges}} = 76\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz.</p>\[ F_{\text{ges}} = m \cdot a \]\[ F_{\text{ges}} = 95\;\text{kg} \cdot 0.80\;\text{m/s}^2 = 76\;\text{N} \]'
    r'<p>Die Einheit passt: \(1\;\text{N} = 1\;\text{kg} \cdot 1\;\text{m/s}^2\).</p>',
    '95*kg*0.80*m/s**2', werte=dict(m='95*kg', a='0.80*m/s**2', F_ges='76*N')),
  t(r'Auf ein Motorrad mit Fahrer (\(240\;\text{kg}\)) wirkt die Gesamtkraft \(600\;\text{N}\). Wie gross ist die Beschleunigung?', r'\(a = 2.5\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz, nach der Beschleunigung umgestellt.</p>\[ F_{\text{ges}} = m \cdot a \]\[ a = \frac{F_{\text{ges}}}{m} \]\[ a = \frac{600\;\text{N}}{240\;\text{kg}} = 2.5\;\text{m/s}^2 \]'
    r'<p>Das ist gut ein Viertel der Fallbeschleunigung.</p>',
    '600*N/(240*kg)', werte=dict(m='240*kg', F_ges='600*N', a='2.5*m/s**2')),
  t(r'Eine Gesamtkraft von \(45\;\text{N}\) beschleunigt einen Koffer auf Rollen mit \(1.5\;\text{m/s}^2\). Welche Masse hat er?', r'\(m = 30\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz, nach der Masse umgestellt.</p>\[ F_{\text{ges}} = m \cdot a \]\[ m = \frac{F_{\text{ges}}}{a} \]\[ m = \frac{45\;\text{N}}{1.5\;\text{m/s}^2} = 30\;\text{kg} \]'
    r'<p>Kontrolle: \(30\;\text{kg} \cdot 1.5\;\text{m/s}^2\) gibt wieder \(45\;\text{N}\).</p>',
    '45*N/(1.5*m/s**2)', werte=dict(m='30*kg', a='1.5*m/s**2', F_ges='45*N')),
 ]),

 dict(id='ck1', abschnitt='C', kompetenz='4.2-1', stufe='kern', titel='Maschine auf Luftkissen', lernen='gesetz', figur=f_luftkissen(),
  auftrag=r'Eine Werkzeugmaschine (\(1200\;\text{kg}\)) schwebt auf Luftkissen und lässt sich über den ebenen Boden schieben. Die Reibung ist vernachlässigbar. '
          r'Die Schubkraft ist waagrecht und beträgt \(300\;\text{N}\).',
  werte=dict(m='1200*kg', F_Schub='300*N', F_ges='300*N', a='300*N/(1200*kg)'), teile=[
  t(r'Wie gross ist die Beschleunigung der Maschine?', r'\(a = 0.25\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> \(F_G\) und \(F_N\) heben sich auf. Die Schubkraft ist die Gesamtkraft im Grundgesetz.</p>'
    r'\[ F_{\text{Schub}} = m \cdot a \]\[ a = \frac{F_{\text{Schub}}}{m} \]\[ a = \frac{300\;\text{N}}{1200\;\text{kg}} = 0.25\;\text{m/s}^2 \]'
    r'<p>Jede Sekunde wird die Maschine um \(0.25\;\text{m/s}\) schneller. Das ist wenig, weil ihre Masse gross ist.</p>',
    '300*N/(1200*kg)', figur_loesung=waagrecht(1200, {'F_Schub': 300}, {}, 0.24)),
  t(r'Wie schnell ist sie \(4.0\;\text{s}\) nach dem Start aus der Ruhe?', r'\(v = 1.0\;\text{m/s}\)',
    r'<p>Die Kräfte sind dieselben wie bei a), also bleibt auch die Beschleunigung gleich.</p><p><strong>Ansatz:</strong> gleichmässig beschleunigte Bewegung aus der Ruhe.</p>'
    r'\[ v = a \cdot t \]\[ v = 0.25\;\text{m/s}^2 \cdot 4.0\;\text{s} = 1.0\;\text{m/s} \]'
    r'<p>Das ist langsames Gehen. Um die Maschine wieder anzuhalten, braucht es eine Kraft nach hinten, sonst gleitet sie weiter.</p>',
    'anfahrt(F=300*N, m=1200*kg, t=4*s)', werte=dict(t='4.0*s', v='300*N/(1200*kg)*4*s')),
  t(r'Eine andere Maschine erreicht mit derselben Schubkraft nur \(0.15\;\text{m/s}^2\). Welche Masse hat sie?', r'\(m = 2000\;\text{kg}\)',
    r'<p>Die Kräfteskizze sieht gleich aus wie bei a): Waagrecht wirkt nur die Schubkraft.</p><p><strong>Ansatz:</strong> Grundgesetz, nach der Masse umgestellt.</p>'
    r'\[ F_{\text{Schub}} = m \cdot a \]\[ m = \frac{F_{\text{Schub}}}{a} \]\[ m = \frac{300\;\text{N}}{0.15\;\text{m/s}^2} = 2000\;\text{kg} \]'
    r'<p>Kleinere Beschleunigung bei gleicher Kraft heisst grössere Masse.</p>',
    '300*N/(0.15*m/s**2)', werte=dict(m='2000*kg', a='0.15*m/s**2')),
 ]),

 dict(id='ck9', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Vier Kräfteskizzen', lernen='gesetz', kraefte_gegeben=True, skizze=False,
  figur=gleich([elektrowagen(1, 100, 300), elektrowagen(2, 250, 250), elektrowagen(3, 450, 200), elektrowagen(4, 0, 200)]),
  auftrag=r'Ein Elektrowagen (\(250\;\text{kg}\)) fährt in allen vier Fällen nach rechts. Ordne jeder Skizze die passende Bewegung zu.', teile=[
  w(r'Skizze 1: \(F_A = 100\;\text{N}\), \(F_R = 300\;\text{N}\)', TEMPO, 'wird langsamer',
    r'<p>Die Gesamtkraft beträgt \(200\;\text{N}\) und zeigt nach links, gegen die Bewegung. Der Wagen wird langsamer, obwohl der Antrieb nach rechts wirkt.</p>',
    'tempo(100*N - 300*N)', werte=dict(F_A='100*N', F_R='300*N')),
  w(r'Skizze 2: \(F_A = 250\;\text{N}\), \(F_R = 250\;\text{N}\)', TEMPO, 'bleibt gleich schnell',
    r'<p>Die waagrechten Kräfte heben sich auf, die Gesamtkraft ist null. Der Wagen fährt gleich schnell weiter, er bleibt nicht stehen.</p>',
    'tempo(250*N - 250*N)', werte=dict(F_A='250*N', F_R='250*N')),
  w(r'Skizze 3: \(F_A = 450\;\text{N}\), \(F_R = 200\;\text{N}\)', TEMPO, 'wird schneller',
    r'<p>Die Gesamtkraft beträgt \(250\;\text{N}\) und zeigt nach rechts, in die Bewegungsrichtung.</p>',
    'tempo(450*N - 200*N)', werte=dict(F_A='450*N', F_R='200*N')),
  w(r'Skizze 4: kein Antrieb, \(F_R = 200\;\text{N}\)', TEMPO, 'wird langsamer',
    r'<p>Nur die Reibung wirkt waagrecht, sie zeigt gegen die Bewegung. In Fahrtrichtung wirkt keine Kraft: Der Wagen fährt weiter, weil er träge ist.</p>',
    'tempo(0*N - 200*N)', werte=dict(F_R='200*N')),
 ]),

 dict(id='ck5', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Rollcontainer', lernen='tram', figur=f_rollcontainer(),
  auftrag=r'In der Post wird ein beladener Rollcontainer (\(140\;\text{kg}\)) waagrecht über einen ebenen Boden geschoben. Gemessen wird eine Rollreibungskraft von \(40\;\text{N}\).',
  werte=dict(m='140*kg', F_R='40*N'), teile=[
  t(r'Der Container rollt mit konstant \(0.80\;\text{m/s}\). Wie gross ist die Schubkraft?', r'\(F_{\text{Schub}} = 40\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Konstante Geschwindigkeit heisst \(a = 0\), also heben sich die waagrechten Kräfte auf.</p>'
    r'\[ F_{\text{Schub}} - F_R = 0 \]\[ F_{\text{Schub}} = F_R = 40\;\text{N} \]'
    r'<p>Die Schubkraft muss nicht grösser sein als die Reibung. Wäre sie grösser, würde der Container schneller. Masse und Geschwindigkeit braucht es hier nicht.</p>',
    '40*N', werte=dict(F_Schub='40*N', a='0*m/s**2'), figur_loesung=waagrecht(140, {'F_Schub': 40}, {'F_R': 40}, 0.8)),
  t(r'Jetzt beträgt die Schubkraft \(110\;\text{N}\). Wie gross ist die Beschleunigung?', r'\(a = 0.50\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Die Gesamtkraft ist die Differenz von Schubkraft und Reibungskraft.</p>'
    r'\[ F_{\text{Schub}} - F_R = m \cdot a \]\[ a = \frac{F_{\text{Schub}} - F_R}{m} \]\[ a = \frac{110\;\text{N} - 40\;\text{N}}{140\;\text{kg}} = 0.50\;\text{m/s}^2 \]'
    r'<p>Von den \(110\;\text{N}\) gleichen \(40\;\text{N}\) nur die Reibung aus. Die übrigen \(70\;\text{N}\) beschleunigen.</p>',
    '(110*N - 40*N)/(140*kg)', werte=dict(F_Schub='110*N', a='70*N/(140*kg)'), figur_loesung=waagrecht(140, {'F_Schub': 110}, {'F_R': 40}, 0.8)),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Gabelstapler hält an', lernen='gesetz', figur=f_stapler(),
  auftrag=r'Ein Gabelstapler fährt auf ebenem Boden mit \(10.8\;\text{km/h}\) und bremst gleichmässig bis zum Stillstand. Ausser der Bremskraft wirkt waagrecht keine Kraft.', teile=[
  t(r'Mit Ladung hat er eine Masse von \(4200\;\text{kg}\) und steht nach \(2.50\;\text{m}\) still. Wie gross ist die Bremskraft?', r'\(F_B = 7.56\;\text{kN}\)',
    r'<p>Die Gesamtkraft zeigt gegen die Fahrtrichtung. Gerechnet wird mit den Beträgen.</p><p><strong>Ansatz:</strong> Die Beschleunigung folgt aus dem Bremsweg, die Kraft aus dem Grundgesetz.</p>'
    r'\[ v_0 = 10.8\;\text{km/h} = \frac{10.8 \cdot 1000\;\text{m}}{3600\;\text{s}} = 3.00\;\text{m/s} \]\[ v_0^2 = 2 \cdot a \cdot s \]\[ a = \frac{v_0^2}{2 \cdot s} \]'
    r'\[ a = \frac{(3.00\;\text{m/s})^2}{2 \cdot 2.50\;\text{m}} = 1.80\;\text{m/s}^2 \]\[ F_B = m \cdot a \]\[ F_B = 4200\;\text{kg} \cdot 1.80\;\text{m/s}^2 = 7560\;\text{N} = 7.56\;\text{kN} \]'
    r'<p>Das ist knapp ein Fünftel der Gewichtskraft. Ein Stapler bremst sanft, damit die Ladung auf der Gabel bleibt.</p>',
    '4200*kg*(10.8*km/h)**2/(2*2.50*m)', werte=dict(v_0='3.00*m/s', s='2.50*m', m='4200*kg', a='1.80*m/s**2', F_B='7560*N'),
    figur_loesung=waagrecht(4200, {}, {'F_B': 7560}, 0.0105)),
  t(r'Ohne Ladung hat der Stapler eine Masse von \(2700\;\text{kg}\). Er bremst aus derselben Geschwindigkeit mit derselben Kraft. Wie lang ist jetzt der Bremsweg?', r'\(s \approx 1.61\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> umgekehrte Reihenfolge, zuerst das Grundgesetz, dann der Bremsweg.</p>'
    r'\[ a = \frac{F_B}{m} \]\[ a = \frac{7560\;\text{N}}{2700\;\text{kg}} = 2.80\;\text{m/s}^2 \]\[ v_0^2 = 2 \cdot a \cdot s \]\[ s = \frac{v_0^2}{2 \cdot a} \]\[ s = \frac{(3.00\;\text{m/s})^2}{2 \cdot 2.80\;\text{m/s}^2} \approx 1.61\;\text{m} \]'
    r'<p>Weniger Masse, gleiche Kraft: Der Stapler wird stärker gebremst und steht früher still.</p>',
    'bremsweg(F=4200*kg*(10.8*km/h)**2/(2*2.50*m), m=2700*kg, v=10.8*km/h)', werte=dict(v_0='3.00*m/s', m='2700*kg', F_B='7560*N', a='7560*N/(2700*kg)', s='(3*m/s)**2/(2*2.8*m/s**2)'),
    figur_loesung=waagrecht(2700, {}, {'F_B': 7560}, 0.0105)),
 ]),

 dict(id='ck10', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Last am Kran', lernen='lift', skizze=False, figur=f_kran(),
  auftrag=r'Ein Baukran bewegt ein Betonelement senkrecht. Der Luftwiderstand ist vernachlässigbar. Ist die Seilkraft \(F_S\) grösser, gleich gross oder kleiner als die Gewichtskraft \(F_G\)?', teile=[
  w(r'Das Element hängt ruhig.', GROSS, 'gleich gross', r'<p>Keine Beschleunigung, also ist die Gesamtkraft null.</p>',
    'vergleich(seilkraft(0*m/s, 0*m/s), 500*kg*g)', figur_loesung=senkrecht(500, 'F_S', 0, 0.013)),
  w(r'Es fährt nach oben und wird schneller.', GROSS, 'grösser', r'<p>Die Beschleunigung zeigt nach oben, also auch die Gesamtkraft.</p>',
    'vergleich(seilkraft(0*m/s, 2*m/s), 500*kg*g)', figur_loesung=senkrecht(500, 'F_S', 2, 0.013)),
  w(r'Es fährt mit konstanter Geschwindigkeit nach unten.', GROSS, 'gleich gross', r'<p>Konstante Geschwindigkeit heisst keine Beschleunigung. Die Kräfte sind gleich gross wie bei a), die Richtung der Fahrt spielt keine Rolle.</p>',
    'vergleich(seilkraft(-1*m/s, -1*m/s), 500*kg*g)'),
  w(r'Es fährt nach unten und wird schneller.', GROSS, 'kleiner', r'<p>Die Beschleunigung zeigt nach unten, also überwiegt die Gewichtskraft.</p>',
    'vergleich(seilkraft(0*m/s, -2*m/s), 500*kg*g)', figur_loesung=senkrecht(500, 'F_S', -2, 0.013)),
  w(r'Es fährt nach unten und wird langsamer.', GROSS, 'grösser', r'<p>Beim Abbremsen zeigt die Beschleunigung gegen die Bewegung, hier also nach oben. Die Kräfte sind darum dieselben wie bei b), obwohl das Element nach unten fährt.</p>',
    'vergleich(seilkraft(-2*m/s, 0*m/s), 500*kg*g)'),
 ]),

 dict(id='ck4', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Kiste im Warenlift', lernen='lift', figur=f_lift(),
  auftrag=r'In einem Warenlift steht eine Kiste (\(45.0\;\text{kg}\)) auf einer Waage. Die Waage zeigt an, mit welcher Kraft die Kiste auf sie drückt. Wie gross ist diese Kraft in den drei Fällen?',
  werte=dict(m='45.0*kg'), teile=[
  t(r'Der Lift fährt mit konstant \(1.50\;\text{m/s}\) nach oben.', r'\(F_N \approx 441\;\text{N}\)',
    r'<p>Die Kiste drückt gleich stark auf die Waage wie die Waage auf die Kiste (Wechselwirkungsgesetz). Gesucht ist also die Normalkraft \(F_N\) auf die Kiste.</p><p><strong>Ansatz:</strong> Konstante Geschwindigkeit heisst \(a = 0\). Die Gesamtkraft ist null.</p>'
    r'\[ F_N - F_G = 0 \]\[ F_N = F_G = m \cdot g \]\[ F_N = 45.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 441\;\text{N} \]'
    r'<p>Dasselbe zeigt die Waage im Stillstand. Auf die Geschwindigkeit kommt es nicht an.</p>',
    '45.0*kg*g', werte=dict(a='0*m/s**2', F_G='45*kg*g', F_N='45*kg*g'), figur_loesung=senkrecht(45, 'F_N', 0, 0.24)),
  t(r'Der Lift fährt nach oben an, seine Beschleunigung beträgt \(1.10\;\text{m/s}^2\).', r'\(F_N \approx 491\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz, positive Richtung nach oben. Die Gesamtkraft zeigt nach oben, also muss \(F_N\) grösser sein als \(F_G\).</p>'
    r'\[ F_N - F_G = m \cdot a \]\[ F_N = m \cdot g + m \cdot a = m \cdot (g + a) \]\[ F_N = 45.0\;\text{kg} \cdot (9.81\;\text{m/s}^2 + 1.10\;\text{m/s}^2) \approx 491\;\text{N} \]'
    r'<p>Die Waage zeigt rund \(50\;\text{N}\) mehr als im Stillstand. Dieser Teil der Kraft beschleunigt die Kiste.</p>',
    '45.0*kg*g + 45.0*kg*1.10*m/s**2', werte=dict(a='1.10*m/s**2', F_G='45*kg*g', F_N='45*kg*(g + 1.1*m/s**2)'), figur_loesung=senkrecht(45, 'F_N', 1.10, 0.24)),
  t(r'Der Lift fährt nach unten an, seine Beschleunigung beträgt \(1.40\;\text{m/s}^2\).', r'\(F_N \approx 378\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> wieder positiv nach oben. Die Beschleunigung zeigt jetzt nach unten: \(a = -1.40\;\text{m/s}^2\).</p>'
    r'\[ F_N - F_G = m \cdot a \]\[ F_N = m \cdot (g + a) \]\[ F_N = 45.0\;\text{kg} \cdot (9.81\;\text{m/s}^2 - 1.40\;\text{m/s}^2) \approx 378\;\text{N} \]'
    r'<p>Die Waage zeigt \(63\;\text{N}\) weniger als im Stillstand. Ein Teil der Gewichtskraft beschleunigt die Kiste nach unten.</p>',
    '45.0*kg*g - 45.0*kg*1.40*m/s**2', werte=dict(a='-1.40*m/s**2', F_G='45*kg*g', F_N='45*kg*(g - 1.4*m/s**2)'), figur_loesung=senkrecht(45, 'F_N', -1.40, 0.24)),
 ]),

 dict(id='ck6', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='kern', titel='Balken auf dem Holzboden', lernen='reibung', quelle='Holz auf Holz', figur=f_balken(),
  auftrag=r'In einer Zimmerei gleitet ein Holzbalken (\(24.0\;\text{kg}\)) über den ebenen Holzboden. Das waagrechte Seil einer Winde zieht mit \(130\;\text{N}\). '
          r'Die Gleitreibungszahl von Holz auf Holz beträgt \(\mu_{\text{G}} = 0.40\).',
  werte=dict(m='24.0*kg', F_S='130*N', mu_G='0.40', F_N='24*kg*g', F_G='24*kg*g', F_R='0.4*24*kg*g', a='(130*N - 0.4*24*kg*g)/(24*kg)'), teile=[
  t(r'Wie gross ist die Reibungskraft?', r'\(F_R \approx 94.2\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Reibungsgesetz. Auf ebenem Boden mit waagrechtem Seil ist \(F_N = F_G\).</p>'
    r'\[ F_R = \mu_{\text{G}} \cdot F_N = \mu_{\text{G}} \cdot m \cdot g \]\[ F_R = 0.40 \cdot 24.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 94.2\;\text{N} \]'
    r'<p>Solange der Balken gleitet und das Seil waagrecht zieht, hängt die Reibungskraft nicht von der Seilkraft ab.</p>',
    '0.40*(24.0*kg*g)', figur_loesung=waagrecht(24, {'F_S': 130}, {'F_R': 0.4 * 24 * G}, 0.42, kurz=())),
  t(r'Wie gross ist die Beschleunigung?', r'\(a \approx 1.49\;\text{m/s}^2\)',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Die Gesamtkraft ist die Differenz von Seilkraft und Reibungskraft.</p>'
    r'\[ F_S - F_R = m \cdot a \]\[ a = \frac{F_S - F_R}{m} \]\[ a = \frac{130\;\text{N} - 94.2\;\text{N}}{24.0\;\text{kg}} \approx 1.49\;\text{m/s}^2 \]'
    r'<p>Ohne Reibung wären es \(5.42\;\text{m/s}^2\). Mehr als zwei Drittel der Seilkraft gleichen hier nur die Reibung aus.</p>',
    '130*N/(24.0*kg) - 0.40*g'),
 ]),

 dict(id='ck7', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='kern', titel='Holzkiste auf dem Stahltisch', lernen='reibung', quelle='Stahl auf Holz', figur=f_foerderband(),
  auftrag=r'Eine Holzkiste (\(6.0\;\text{kg}\)) ist vom Förderband auf einen waagrechten Stahltisch gerutscht. Jetzt liegt sie ganz auf dem Tisch und hat noch die Geschwindigkeit \(2.4\;\text{m/s}\). '
          r'Die Gleitreibungszahl von Stahl auf Holz beträgt \(\mu_{\text{G}} = 0.40\).',
  werte=dict(m='6.0*kg', v_0='2.4*m/s', mu_G='0.40', F_N='6*kg*g', F_G='6*kg*g', F_R='0.40*6*kg*g', a='0.40*g', s='(2.4*m/s)**2/(2*0.40*g)'), teile=[
  t(r'Wie gross ist die Beschleunigung der Kiste, und wohin zeigt sie?', r'\(a \approx 3.92\;\text{m/s}^2\), gegen die Bewegung',
    r'<p>In Bewegungsrichtung wirkt keine Kraft: Das Band schiebt nicht mehr. Waagrecht bleibt nur die Reibung, sie zeigt nach hinten.</p><p><strong>Ansatz:</strong> Die Reibungskraft ist die Gesamtkraft (Beträge).</p>'
    r'\[ F_R = m \cdot a \]\[ \mu_{\text{G}} \cdot m \cdot g = m \cdot a \]\[ a = \mu_{\text{G}} \cdot g \]\[ a = 0.40 \cdot 9.81\;\text{m/s}^2 \approx 3.92\;\text{m/s}^2 \]'
    r'<p>Die Kiste wird langsamer. Ihre Masse kürzt sich weg: Eine schwere Kiste wird gleich stark gebremst wie eine leichte.</p>',
    '0.40*(6.0*kg*g)/(6.0*kg)', figur_loesung=waagrecht(6, {}, {'F_R': 0.40 * 6 * G}, 1.25, kurz=())),
  t(r'Von der Vorderseite der Kiste bis zur Tischkante sind es \(1.00\;\text{m}\). Kommt die Kiste vorher zum Stillstand? Begründe mit einer Rechnung.', r'Ja, sie rutscht nur noch \(s \approx 0.734\;\text{m}\) weit.',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Bremsweg bis zum Stillstand, mit \(a\) aus Teil a).</p>'
    r'\[ v_0^2 = 2 \cdot a \cdot s \]\[ s = \frac{v_0^2}{2 \cdot a} = \frac{v_0^2}{2 \cdot \mu_{\text{G}} \cdot g} \]\[ s = \frac{(2.4\;\text{m/s})^2}{2 \cdot 0.40 \cdot 9.81\;\text{m/s}^2} \approx 0.734\;\text{m} \]'
    r'<p>\(0.734\;\text{m}\) ist kürzer als \(1.00\;\text{m}\): Die Kiste steht rund \(27\;\text{cm}\) vor der Kante still.</p>',
    '(bremsweg(F=0.40*6.0*kg*g, m=6.0*kg, v=2.4*m/s), bremsweg(F=0.40*6.0*kg*g, m=6.0*kg, v=2.4*m/s) < 1.00*m)'),
 ]),

 # ══ C: Vertiefung (3 Aufgaben, 6 Teile) ══════════════════════════════════════════════════════════
 dict(id='cv1', abschnitt='C', kompetenz='4.2-2', stufe='vertiefung', titel='Hubplattform im Hochregallager', lernen='lift',
  figur=[f_hubplattform(), vt([(0, 0), (2, 2), (6, 2), (7, 0)], 7, 2, 0.5, 'v-t-Diagramm: Die Geschwindigkeit steigt in 2 Sekunden gleichmässig auf 2.0 Meter pro Sekunde, '
                           'bleibt bis 6 Sekunden konstant und sinkt bis 7 Sekunden gleichmässig auf null.', [(1.4, '1'), (4, '2'), (6.36, '3')])],
  auftrag=r'Ein Seil zieht eine Hubplattform mit Palette (zusammen \(600\;\text{kg}\)) senkrecht nach oben. Das Diagramm zeigt ihre Geschwindigkeit. Reibung und Masse des Seils sind vernachlässigbar.',
  werte=dict(m='600*kg'), teile=[
  t(r'Wie gross ist die Seilkraft in jeder der drei Phasen?', r'Phase 1: \(6.49\;\text{kN}\); Phase 2: \(5.89\;\text{kN}\); Phase 3: \(4.69\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz, positiv nach oben. Die Beschleunigung ist die Steigung im \(v\)-\(t\)-Diagramm.</p>'
    r'\[ F_S - F_G = m \cdot a \]\[ F_S = m \cdot (g + a) \]'
    r'<p>\(F_1\), \(F_2\) und \(F_3\) sind die Seilkräfte in den drei Phasen. Phase 1, von \(0\) bis \(2\;\text{s}\):</p>\[ a_1 = \frac{2.0\;\text{m/s}}{2.0\;\text{s}} = 1.0\;\text{m/s}^2 \]\[ F_1 = 600\;\text{kg} \cdot (9.81\;\text{m/s}^2 + 1.0\;\text{m/s}^2) \approx 6.49\;\text{kN} \]'
    r'<p>Phase 2, von \(2\) bis \(6\;\text{s}\): Die Geschwindigkeit ist konstant, \(a_2 = 0\).</p>\[ F_2 = 600\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 5.89\;\text{kN} \]'
    r'<p>Phase 3, von \(6\) bis \(7\;\text{s}\):</p>\[ a_3 = \frac{0 - 2.0\;\text{m/s}}{1.0\;\text{s}} = -2.0\;\text{m/s}^2 \]\[ F_3 = 600\;\text{kg} \cdot (9.81\;\text{m/s}^2 - 2.0\;\text{m/s}^2) \approx 4.69\;\text{kN} \]'
    r'<p>Die Plattform fährt immer nach oben, auch in Phase 3. Trotzdem ist die Seilkraft dort kleiner als die Gewichtskraft: Nur so wird die Plattform langsamer.</p>',
    '(600*kg*(g + 2.0*m/s/(2*s)), 600*kg*g, 600*kg*(g - 2.0*m/s/(1*s)))',
    werte=dict(F_G='600*kg*g', a='1*m/s**2', F_S='600*kg*(g + 1*m/s**2)', a_1='1*m/s**2', a_2='0*m/s**2', a_3='-2*m/s**2', F_1='600*kg*(g + 1*m/s**2)', F_2='600*kg*g', F_3='600*kg*(g - 2*m/s**2)'),
    figur_loesung=gleich([senkrecht(600, 'F_S', 1, 0.0185, 'Phase 1'), senkrecht(600, 'F_S', 0, 0.0185, 'Phase 2'), senkrecht(600, 'F_S', -2, 0.0185, 'Phase 3')])),
  t(r'Das Seil darf mit höchstens \(7.50\;\text{kN}\) belastet werden. Wie lange dauert es mindestens, bis die Plattform aus der Ruhe \(2.0\;\text{m/s}\) erreicht?', r'\(t \approx 0.743\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Die grösste erlaubte Seilkraft gibt die grösste Beschleunigung. Daraus folgt die kürzeste Zeit.</p>'
    r'\[ F_S - m \cdot g = m \cdot a \]\[ a = \frac{F_S}{m} - g \]\[ a = \frac{7500\;\text{N}}{600\;\text{kg}} - 9.81\;\text{m/s}^2 = 2.69\;\text{m/s}^2 \]\[ v = a \cdot t \]\[ t = \frac{v}{a} \]\[ t = \frac{2.0\;\text{m/s}}{2.69\;\text{m/s}^2} \approx 0.743\;\text{s} \]'
    r'<p>Im Diagramm dauert das Anfahren \(2.0\;\text{s}\), also gut zweieinhalbmal so lang. Die Seilkraft bleibt dort deutlich unter dem erlaubten Wert.</p>',
    '2.0*m/s/((7.50*kN - 600*kg*g)/(600*kg))', werte=dict(F_S='7.50*kN', a='7500*N/(600*kg) - g', v='2.0*m/s', t='2*m/s/(7500*N/(600*kg) - g)'),
    figur_loesung=senkrecht(600, 'F_S', 7500 / 600 - G, 0.0185)),
 ]),


 dict(id='cv2', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='vertiefung', titel='Holzboden im Prüflabor', lernen='reibung', quelle='Holz auf Holz', figur=f_pruefkoerper(),
  auftrag=r'Ein Prüfkörper aus Holz mit der Masse \(m\) wird angestossen und gleitet mit der Anfangsgeschwindigkeit \(v_0\) über einen waagrechten Holzboden. Nach der Strecke \(s\) steht er still.',
  werte=dict(m='4.0*kg', v_0='2.80*m/s', s='1.02*m', mu_G='(2.8*m/s)**2/(2*g*1.02*m)', a='(2.8*m/s)**2/(2*1.02*m)', F_R='4*kg*(2.8*m/s)**2/(2*1.02*m)', F_N='4*kg*g', F_G='4*kg*g'), probe=['m', 'v_0', 's'], teile=[
  t(r'Leite eine Formel her, mit der du aus \(v_0\) und \(s\) die Gleitreibungszahl berechnen kannst. Hängt das Ergebnis von der Masse ab?', r'\(\mu_{\text{G}} = \frac{v_0^2}{2 \cdot g \cdot s}\); sie hängt nicht von der Masse ab.',
    r'<p><strong>Ansatz:</strong> Waagrecht wirkt nur die Reibungskraft, sie ist die Gesamtkraft (Beträge). Die Beschleunigung folgt aus dem Bremsweg.</p>'
    r'\[ F_R = m \cdot a \]\[ \mu_{\text{G}} \cdot m \cdot g = m \cdot a \]\[ \mu_{\text{G}} = \frac{a}{g} \]\[ v_0^2 = 2 \cdot a \cdot s \]\[ a = \frac{v_0^2}{2 \cdot s} \]<p>Eingesetzt:</p>\[ \mu_{\text{G}} = \frac{v_0^2}{2 \cdot g \cdot s} \]'
    r'<p>Die Masse \(m\) steht auf beiden Seiten und kürzt sich weg: Ein schwerer Körper hat mehr Reibung, ist aber im gleichen Verhältnis träger. Zur Messung genügen Geschwindigkeit und Strecke.</p>',
    '(2.80*m/s)**2/(2*g*1.02*m)', figur_loesung=waagrecht(4, {}, {'F_R': 4 * 2.8 ** 2 / 2.04}, 1.9, kurz=())),
  t(r'Gemessen werden \(v_0 = 2.80\;\text{m/s}\) und \(s = 1.02\;\text{m}\). Wie gross ist die Gleitreibungszahl? Vergleiche mit dem Richtwert \(0.4\) für Holz auf Holz.', r'\(\mu_{\text{G}} \approx 0.392\), nahe beim Richtwert',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Formel aus Teil a).</p>\[ \mu_{\text{G}} = \frac{v_0^2}{2 \cdot g \cdot s} \]\[ \mu_{\text{G}} = \frac{(2.80\;\text{m/s})^2}{2 \cdot 9.81\;\text{m/s}^2 \cdot 1.02\;\text{m}} \approx 0.392 \]'
    r'<p>Die Einheiten kürzen sich weg, wie es bei einer Reibungszahl sein muss. Der Wert passt zum Richtwert, die Abweichung beträgt etwa zwei Prozent.</p>',
    'reibungszahl(v=2.80*m/s, s=1.02*m)'),
 ]),

 dict(id='cv3', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='vertiefung', titel='Stahlträger an der Seilwinde', lernen='reibung', quelle='Stahl auf Beton', figur=f_traeger(),
  auftrag=r'Eine Seilwinde zieht in einer Werkhalle einen Stahlträger mit einem waagrechten Seil über den ebenen Betonboden. Die Gleitreibungszahl von Stahl auf Beton beträgt \(\mu_{\text{G}} = 0.20\). '
          r'Der Träger gleitet bereits und wird in \(1.50\;\text{s}\) gleichmässig von \(0.30\;\text{m/s}\) auf \(1.50\;\text{m/s}\) schneller.',
  werte=dict(mu_G='0.20', Dt='1.50*s', Dv='1.50*m/s - 0.30*m/s', a='0.80*m/s**2'), teile=[
  t(r'Der Träger hat eine Masse von \(640\;\text{kg}\). Wie gross ist die Seilkraft?', r'\(F_S \approx 1.77\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Die Beschleunigung folgt aus der Änderung der Geschwindigkeit. Die Gesamtkraft ist die Differenz von Seilkraft und Reibungskraft.</p>'
    r'\[ a = \frac{\Delta v}{\Delta t} \]\[ a = \frac{1.50\;\text{m/s} - 0.30\;\text{m/s}}{1.50\;\text{s}} = 0.80\;\text{m/s}^2 \]\[ F_S - \mu_{\text{G}} \cdot m \cdot g = m \cdot a \]\[ F_S = m \cdot (a + \mu_{\text{G}} \cdot g) \]'
    r'\[ F_S = 640\;\text{kg} \cdot (0.80\;\text{m/s}^2 + 0.20 \cdot 9.81\;\text{m/s}^2) \]\[ F_S \approx 1.77\;\text{kN} \]'
    r'<p>Davon sind \(1.26\;\text{kN}\) nötig, um die Reibung auszugleichen. Nur \(0.51\;\text{kN}\) beschleunigen den Träger.</p>',
    '640*kg*(1.50*m/s - 0.30*m/s)/(1.50*s) + 0.20*640*kg*g', werte=dict(m='640*kg', F_S='640*kg*(0.8*m/s**2 + 0.2*g)'),
    figur_loesung=waagrecht(640, {'F_S': 640 * (0.8 + 0.2 * G)}, {'F_R': 0.2 * 640 * G}, 0.036, koerper=(100, 40), fuell='#d5dbe2')),
  t(r'Die Winde zieht mit höchstens \(2.50\;\text{kN}\). Welche Masse darf ein Träger höchstens haben, damit er gleich stark beschleunigt wird?', r'\(m \approx 905\;\text{kg}\)',
    r'<p>Der Massstab der Skizze ist derselbe wie bei a): Alle Kräfte sind grösser, die Richtungen bleiben.</p><p><strong>Ansatz:</strong> Gleichung aus Teil a), nach der Masse umgestellt.</p>'
    r'\[ F_S = m \cdot (a + \mu_{\text{G}} \cdot g) \]\[ m = \frac{F_S}{a + \mu_{\text{G}} \cdot g} \]\[ m = \frac{2500\;\text{N}}{0.80\;\text{m/s}^2 + 0.20 \cdot 9.81\;\text{m/s}^2} \]\[ m \approx 905\;\text{kg} \]'
    r'<p>Kraft und Masse sind bei gleicher Beschleunigung proportional: \(1.41\)-mal so viel Kraft reicht für \(1.41\)-mal so viel Masse.</p>',
    '640*kg*(2.50*kN/(640*kg*((1.50*m/s - 0.30*m/s)/(1.50*s) + 0.20*g)))', werte=dict(F_S='2.50*kN', m='2500*N/(0.8*m/s**2 + 0.2*g)'),
    figur_loesung=waagrecht(2500 / (0.8 + 0.2 * G), {'F_S': 2500}, {'F_R': 0.2 * G * 2500 / (0.8 + 0.2 * G)}, 0.036, koerper=(100, 40), fuell='#d5dbe2')),
 ]),

 # ══ D Schiefe Ebene: Kern ════════════════════════════════════════════════════════════════════════
 dict(id='dk1', abschnitt='D', kompetenz='4.4-4, 4.2-2', stufe='kern', titel='Kiste auf der Rampe', lernen='hang', skizze=False, kraefte_gegeben='richtung',
  figur=gleich([hang(20, 24, {'F_R': 20 * G * SIN(24)}, 0.42, 'Skizze 1', ges=False, teile=False, unten=60, oben=70, fuell=HOLZ), hang(20, 24, {}, 0.42, 'Skizze 2', ges=False, teile=False, unten=60, oben=70, fuell=HOLZ),
                hang(20, 24, {'F_R': -0.4 * 20 * G * COS(24)}, 0.42, 'Skizze 3', ges=False, teile=False, unten=60, oben=70, fuell=HOLZ)]),
  auftrag=r'Eine Kiste befindet sich auf einer Rampe. Welche Kräfteskizze passt? Eine Skizze kann auch mehrmals passen.', teile=[
  w(r'Die Kiste liegt still auf der Rampe.', SKIZZEN, 'Skizze 1',
    r'<p>Ohne Reibung würde die Kiste hinunterrutschen. Die Haftreibung zeigt darum hangaufwärts und hält sie fest. Die drei Kräfte heben sich auf.</p>', 'skizze_hang(0, 1)'),
  w(r'Die Rampe ist vereist, die Reibung ist vernachlässigbar. Die Kiste gleitet hinunter.', SKIZZEN, 'Skizze 2',
    r'<p>Es wirken nur die Gewichtskraft und die Normalkraft. Ihre Summe zeigt hangabwärts, die Kiste wird schneller.</p>', 'skizze_hang(-1, 0)'),
  w(r'Die Kiste gleitet mit konstanter Geschwindigkeit hinunter.', SKIZZEN, 'Skizze 1',
    r'<p>Die Gleitreibung wirkt gegen die Bewegung, also hangaufwärts. Bei konstanter Geschwindigkeit heben sich die Kräfte auf wie bei a). Gleiten und Ruhen unterscheiden sich in der Skizze nicht.</p>', 'skizze_hang(-1, 1)'),
  w(r'Die Kiste hat einen Stoss erhalten und gleitet jetzt noch die Rampe hinauf.', SKIZZEN, 'Skizze 3',
    r'<p>Die Reibung wirkt gegen die Bewegung, jetzt also hangabwärts. Eine Kraft hangaufwärts gibt es nach dem Stoss nicht mehr. Die Kiste bewegt sich weiter, weil sie träge ist, und wird rasch langsamer.</p>', 'skizze_hang(1, 1)'),
 ]),

 dict(id='dk2', abschnitt='D', kompetenz='4.4-3', stufe='kern', titel='Aussagen zur schiefen Ebene', lernen='hang', skizze=False,
  auftrag=r'Richtig oder falsch? Begründe oder nenne ein Gegenbeispiel. Es wirken nur Gewichtskraft, Normalkraft und Reibung.',
  teile=[
  w(r'Auf einer schiefen Ebene ist die Normalkraft kleiner als die Gewichtskraft.', RF, 'Richtig',
    r'<p>Die Unterlage gleicht nur die Komponente senkrecht zur Ebene aus: \(F_N = F_G \cdot \cos\alpha\), und \(\cos\alpha\) ist kleiner als \(1\).</p>', 'urteil(50*kg*g*cos(25*grad) < 50*kg*g)', werte=dict(F_G='50*kg*g', F_N='50*kg*g*cos(25*grad)', alpha='25*grad')),
  w(r'Die Hangabtriebskraft kommt zu Gewichtskraft, Normalkraft und Reibungskraft als vierte Kraft hinzu.', RF, 'Falsch',
    r'<p>Sie ist eine Komponente der Gewichtskraft. Wer \(F_G\) und \(F_H\) addiert, zählt einen Teil der Gewichtskraft doppelt.</p>', 'urteil(not summe_null(50*kg*g*sin(25*grad), -(50*kg*g*sin(25*grad))))'),
  w(r'Bei doppelter Masse ist auch die Hangabtriebskraft doppelt so gross.', RF, 'Richtig',
    r'<p>\(F_H = m \cdot g \cdot \sin\alpha\) ist proportional zur Masse.</p>', 'urteil(abs((100*kg*g*sin(25*grad)).v - 2*(50*kg*g*sin(25*grad)).v) < 1e-9)', werte=dict(m='50*kg', F_H='50*kg*g*sin(25*grad)', alpha='25*grad')),
  w(r'Bei doppeltem Winkel ist auch die Hangabtriebskraft doppelt so gross.', RF, 'Falsch',
    r'<p>Der Sinus ist nicht proportional zum Winkel. Beispiel: \(\sin 30° = 0.5\), aber \(\sin 60° \approx 0.87\) und nicht \(1\).</p>', 'urteil(abs((50*kg*g*sin(60*grad)).v - 2*(50*kg*g*sin(30*grad)).v) < 1e-9)'),
  w(r'Ohne Reibung gleiten eine leichte und eine schwere Kiste gleich schnell hinunter.', RF, 'Richtig',
    r'<p>Aus \(m \cdot g \cdot \sin\alpha = m \cdot a\) kürzt sich die Masse weg: \(a = g \cdot \sin\alpha\).</p>', 'urteil(abs((5*kg*g*sin(25*grad)/(5*kg)).v - (90*kg*g*sin(25*grad)/(90*kg)).v) < 1e-9)', werte=dict(m='5*kg', a='g*sin(25*grad)', alpha='25*grad')),
 ], probe=['m', 'alpha']),

 dict(id='dk3', abschnitt='D', kompetenz='4.4-3, 4.4-5', stufe='kern', titel='Ladebrücke kippen', lernen='hang', skizze=False, figur=f_kipper(),
  auftrag=r'Ein Kipplaster hebt seine Ladebrücke langsam an, der Winkel \(\alpha\) wächst von \(10°\) auf \(20°\). Die Kiste auf der Brücke rutscht noch nicht. Vergleiche die Kräfte auf die Kiste bei \(20°\) mit jenen bei \(10°\).', teile=[
  w(r'Die Gewichtskraft ist bei \(20°\) …', GROSS, 'gleich gross', r'<p>Masse und Ortsfaktor ändern sich nicht: \(F_G = m \cdot g\).</p>', 'vergleich(80*kg*g, 80*kg*g)', werte=dict(m='80*kg', F_G='80*kg*g')),
  w(r'Die Hangabtriebskraft ist bei \(20°\) …', GROSS, 'grösser', r'<p>\(F_H = m \cdot g \cdot \sin\alpha\), und der Sinus wächst mit dem Winkel.</p>', 'vergleich(80*kg*g*sin(20*grad), 80*kg*g*sin(10*grad))',
    werte=dict(m='80*kg', F_H='80*kg*g*sin(20*grad)', alpha='20*grad'), figur_loesung=gleich([hang(80, 10, {'F_R': 80 * G * SIN(10)}, 0.15, 'bei 10°', unten=50, fuell=HOLZ), hang(80, 20, {'F_R': 80 * G * SIN(20)}, 0.15, 'bei 20°', unten=50, fuell=HOLZ)])),
  w(r'Die Normalkraft ist bei \(20°\) …', GROSS, 'kleiner', r'<p>\(F_N = m \cdot g \cdot \cos\alpha\), und der Kosinus nimmt ab. Die Brücke trägt die Kiste immer weniger.</p>', 'vergleich(80*kg*g*cos(20*grad), 80*kg*g*cos(10*grad))', werte=dict(m='80*kg', F_N='80*kg*g*cos(20*grad)', alpha='20*grad')),
  w(r'Die Reibungskraft ist bei \(20°\) …', GROSS, 'grösser',
    r'<p>Solange die Kiste ruht, ist die Haftreibung so gross wie die Hangabtriebskraft, und diese wächst.</p><p>Nur ihr Höchstwert \(\mu_{\text{H}} \cdot F_N\) nimmt ab. Sobald die Hangabtriebskraft grösser wäre als dieser Höchstwert, rutscht die Kiste.</p>',
    'vergleich(haftkraft(80*kg*g*sin(20*grad), 80*kg*cos(20*grad), 0.5), haftkraft(80*kg*g*sin(10*grad), 80*kg*cos(10*grad), 0.5))', werte=dict(mu_H='0.5', F_N='80*kg*g*cos(20*grad)')),
 ], probe=['m', 'alpha', 'mu_H']),

 dict(id='dk4', abschnitt='D', kompetenz='4.2-2, 4.4-4', stufe='kern', titel='Paket auf der Rollenbahn', lernen='hang', figur=f_rollenbahn(),
  auftrag=r'In einem Paketzentrum rollt ein Paket (\(8.0\;\text{kg}\)) auf einer Rollenbahn hinunter. Die Bahn ist um \(12°\) geneigt, die Reibung ist vernachlässigbar.',
  werte=dict(m='8.0*kg', alpha='12*grad', F_G='8*kg*g', F_H='8*kg*g*sin(12*grad)', F_N='8*kg*g*cos(12*grad)', a='g*sin(12*grad)'), teile=[
  t(r'Wie gross sind Hangabtriebskraft und Normalkraft?', r'\(F_H \approx 16.3\;\text{N}\), \(F_N \approx 76.8\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Die Gewichtskraft wird in zwei Komponenten zerlegt, längs und senkrecht zur Bahn. Die Normalkraft gleicht die senkrechte Komponente aus.</p>'
    r'\[ F_H = m \cdot g \cdot \sin\alpha \]\[ F_H = 8.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \sin 12° \approx 16.3\;\text{N} \]\[ F_N = m \cdot g \cdot \cos\alpha \]\[ F_N = 8.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \cos 12° \approx 76.8\;\text{N} \]'
    r'<p>Bei einem so kleinen Winkel ist die Normalkraft fast so gross wie die Gewichtskraft (\(78.5\;\text{N}\)). Die Hangabtriebskraft macht rund ein Fünftel davon aus.</p>',
    '(8.0*kg*g*sin(12*grad), 8.0*kg*g*cos(12*grad))', figur_loesung=hang(8, 12, {}, 1.6, fuell=HOLZ)),
  t(r'Wie gross ist die Beschleunigung?', r'\(a \approx 2.04\;\text{m/s}^2\)',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Längs der Bahn wirkt nur die Hangabtriebskraft. Sie ist die Gesamtkraft.</p>'
    r'\[ F_H = m \cdot a \]\[ m \cdot g \cdot \sin\alpha = m \cdot a \]\[ a = g \cdot \sin\alpha \]\[ a = 9.81\;\text{m/s}^2 \cdot \sin 12° \approx 2.04\;\text{m/s}^2 \]'
    r'<p>Die Masse kürzt sich weg: Schwere und leichte Pakete werden gleich schnell.</p>', '8.0*kg*g*sin(12*grad)/(8.0*kg)'),
  t(r'Das Paket startet aus der Ruhe. Wie schnell ist es nach \(2.5\;\text{m}\)?', r'\(v \approx 3.19\;\text{m/s}\)',
    r'<p>Auch jetzt sind die Kräfte dieselben wie bei a), die Beschleunigung bleibt konstant.</p><p><strong>Ansatz:</strong> gleichmässig beschleunigte Bewegung aus der Ruhe.</p>'
    r'\[ v^2 = 2 \cdot a \cdot s \]\[ v = \sqrt{2 \cdot a \cdot s} \]\[ v = \sqrt{2 \cdot 2.04\;\text{m/s}^2 \cdot 2.5\;\text{m}} \approx 3.19\;\text{m/s} \]'
    r'<p>Das sind gut \(11\;\text{km/h}\). Lange Rollenbahnen haben darum Bremsrollen.</p>',
    'endtempo(8.0*kg*g*sin(12*grad), 8.0*kg, 2.5*m)', werte=dict(s='2.5*m', v='(2*g*sin(12*grad)*2.5*m)**0.5')),
 ]),

 dict(id='dk5', abschnitt='D', kompetenz='4.4-5, 4.4-3', stufe='kern', titel='Werkzeugkiste auf der Betonrampe', lernen='hang', quelle='Stahl auf Beton', figur=f_betonrampe(),
  auftrag=r'Eine Werkzeugkiste aus Stahl (\(80\;\text{kg}\)) steht auf einer Betonrampe mit \(12°\) Neigung und rutscht nicht. Für Stahl auf Beton gilt \(\mu_{\text{H}} = 0.35\).',
  werte=dict(m='80*kg', alpha='12*grad', mu_H='0.35', F_G='80*kg*g', F_H='80*kg*g*sin(12*grad)', F_N='80*kg*g*cos(12*grad)', F_R='80*kg*g*sin(12*grad)', F_Hmax='0.35*80*kg*g*cos(12*grad)'), teile=[
  t(r'Wie gross ist die Haftreibungskraft?', r'\(F_R \approx 163\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Die Kiste ruht, also ist die Gesamtkraft null. Längs der Rampe gleicht die Haftreibung die Hangabtriebskraft aus.</p>'
    r'\[ F_R = F_H = m \cdot g \cdot \sin\alpha \]\[ F_R = 80\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \sin 12° \approx 163\;\text{N} \]'
    r'<p>Die Haftreibungszahl braucht es hier nicht: Die Haftreibung ist nur so gross, wie sie sein muss.</p>',
    '80*kg*g*sin(12*grad)', figur_loesung=hang(80, 12, {'F_R': 80 * G * SIN(12)}, 0.155, fuell='#d5dbe2')),
  t(r'Wie gross könnte die Haftreibungskraft auf dieser Rampe höchstens werden?', r'\(F_{\text{H,max}} \approx 269\;\text{N}\)',
    r'<p>Die Kräfte sind dieselben wie bei a). Gesucht ist der Höchstwert, nicht die wirkende Kraft.</p><p><strong>Ansatz:</strong> Reibungsgesetz mit der Normalkraft auf der schiefen Ebene.</p>'
    r'\[ F_{\text{H,max}} = \mu_{\text{H}} \cdot F_N = \mu_{\text{H}} \cdot m \cdot g \cdot \cos\alpha \]\[ F_{\text{H,max}} = 0.35 \cdot 80\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \cos 12° \approx 269\;\text{N} \]'
    r'<p>Gebraucht werden nur \(163\;\text{N}\). Die Kiste steht sicher.</p>', '0.35*(80*kg*g*cos(12*grad))'),
  t(r'Ab welchem Neigungswinkel würde die Kiste rutschen? Spielt ihre Masse eine Rolle?', r'ab \(\alpha \approx 19.3°\); die Masse spielt keine Rolle.',
    r'<p><strong>Ansatz:</strong> An der Grenze ist die Hangabtriebskraft gleich gross wie die grösste Haftreibungskraft.</p>'
    r'\[ m \cdot g \cdot \sin\alpha = \mu_{\text{H}} \cdot m \cdot g \cdot \cos\alpha \]<p>Die Masse und \(g\) kürzen sich weg. Teilen durch \(\cos\alpha\) gibt:</p>\[ \tan\alpha = \mu_{\text{H}} \]\[ \alpha = \arctan(0.35) \approx 19.3° \]'
    r'<p>Der Winkel ist grösser als \(12°\), das passt zu b). So lässt sich eine Haftreibungszahl auch messen: Ebene langsam kippen und den Winkel ablesen.</p>',
    'grenzwinkel(0.35)', werte=dict(alpha='arctan(0.35)', F_H='80*kg*g*sin(arctan(0.35))', F_R='80*kg*g*sin(arctan(0.35))', F_N='80*kg*g*cos(arctan(0.35))', F_Hmax='0.35*80*kg*g*cos(arctan(0.35))'), figur_loesung=hang(80, math.degrees(math.atan(0.35)), {'F_R': 80 * G * math.sin(math.atan(0.35))}, 0.155, 'an der Grenze', fuell='#d5dbe2')),
 ]),

 dict(id='dk6', abschnitt='D', kompetenz='4.2-2, 4.4-4', stufe='kern', titel='Schrägaufzug am Dach', lernen='hang', figur=f_schraegaufzug(),
  auftrag=r'Dachdecker ziehen Ziegel mit einem Schrägaufzug aufs Dach. Schlitten und Ziegel haben zusammen \(120\;\text{kg}\), die Schiene ist um \(60°\) geneigt. Das Seil zieht parallel zur Schiene. Die Reibungskraft beträgt \(90\;\text{N}\).',
  werte=dict(m='120*kg', alpha='60*grad', F_R='90*N', F_G='120*kg*g', F_H='120*kg*g*sin(60*grad)', F_N='120*kg*g*cos(60*grad)'), teile=[
  t(r'Wie gross ist die Seilkraft bei konstanter Geschwindigkeit nach oben?', r'\(F_S \approx 1.11\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Konstante Geschwindigkeit heisst, die Gesamtkraft ist null. Das Seil gleicht Hangabtriebskraft und Reibung aus. Der Schlitten fährt nach oben, die Reibung zeigt also nach unten.</p>'
    r'\[ F_S - F_H - F_R = 0 \]\[ F_S = m \cdot g \cdot \sin\alpha + F_R \]\[ F_S = 120\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \sin 60° + 90\;\text{N} \]\[ F_S \approx 1.11\;\text{kN} \]'
    r'<p>Senkrecht hochziehen bräuchte \(1.18\;\text{kN}\). Bei einem so steilen Aufzug spart man nur wenig Kraft.</p>',
    '120*kg*g*sin(60*grad) + 90*N', werte=dict(F_S='120*kg*g*sin(60*grad) + 90*N', a='0*m/s**2'), figur_loesung=hang(120, 60, {'F_S': 120 * G * SIN(60) + 90, 'F_R': -90}, 0.12, koerper=(70, 26), fuell='#dcb39c')),
  t(r'Wie gross ist sie beim Anfahren nach oben mit \(0.50\;\text{m/s}^2\)?', r'\(F_S \approx 1.17\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz längs der Schiene, positiv nach oben.</p>'
    r'\[ F_S - F_H - F_R = m \cdot a \]\[ F_S = F_H + m \cdot a + F_R \]\[ F_H = 120\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \sin 60° \approx 1.02\;\text{kN} \]\[ m \cdot a = 120\;\text{kg} \cdot 0.50\;\text{m/s}^2 = 60\;\text{N} \]\[ F_S = F_H + 60\;\text{N} + 90\;\text{N} \]\[ F_S \approx 1.17\;\text{kN} \]'
    r'<p>Das Beschleunigen braucht zusätzlich \(60\;\text{N}\). Der grösste Teil der Seilkraft gleicht immer noch die Hangabtriebskraft aus.</p>',
    '120*kg*g*sin(60*grad) + 90*N + 120*kg*0.50*m/s**2', werte=dict(F_S='120*kg*(g*sin(60*grad) + 0.5*m/s**2) + 90*N', a='0.50*m/s**2'), figur_loesung=hang(120, 60, {'F_S': 120 * (G * SIN(60) + 0.5) + 90, 'F_R': -90}, 0.12, koerper=(70, 26), fuell='#dcb39c')),
 ]),

 dict(id='dk7', abschnitt='D', kompetenz='4.2-2, 4.4-3', stufe='kern', titel='Holzkiste auf der Rutsche', lernen='schlitten', quelle='Holz auf Holz', figur=f_holzrutsche(),
  auftrag=r'Eine Holzkiste (\(15\;\text{kg}\)) gleitet auf einer Holzrutsche von der Laderampe zum Boden. Die Rutsche ist um \(35°\) geneigt. Für Holz auf Holz gilt \(\mu_{\text{G}} = 0.40\).',
  werte=dict(m='15*kg', alpha='35*grad', mu_G='0.40', F_G='15*kg*g', F_H='15*kg*g*sin(35*grad)', F_N='15*kg*g*cos(35*grad)', F_R='0.4*15*kg*g*cos(35*grad)', a='g*(sin(35*grad) - 0.4*cos(35*grad))'), teile=[
  t(r'Wie gross ist die Reibungskraft?', r'\(F_R \approx 48.2\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Reibungsgesetz. Auf der schiefen Ebene ist die Normalkraft kleiner als die Gewichtskraft.</p>'
    r'\[ F_R = \mu_{\text{G}} \cdot F_N = \mu_{\text{G}} \cdot m \cdot g \cdot \cos\alpha \]\[ F_R = 0.40 \cdot 15\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \cos 35° \approx 48.2\;\text{N} \]'
    r'<p>Auf waagrechtem Boden wären es \(58.9\;\text{N}\).</p>', '0.40*(15*kg*g*cos(35*grad))', figur_loesung=hang(15, 35, {'F_R': 0.4 * 15 * G * COS(35)}, 0.75, fuell=HOLZ)),
  t(r'Wie gross ist die Beschleunigung?', r'\(a \approx 2.41\;\text{m/s}^2\)',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Grundgesetz längs der Rutsche, positiv nach unten. Die Reibung zeigt gegen die Bewegung.</p>'
    r'\[ F_H - F_R = m \cdot a \]\[ m \cdot g \cdot \sin\alpha - \mu_{\text{G}} \cdot m \cdot g \cdot \cos\alpha = m \cdot a \]\[ a = g \cdot (\sin\alpha - \mu_{\text{G}} \cdot \cos\alpha) \]\[ a = 9.81\;\text{m/s}^2 \cdot (\sin 35° - 0.40 \cdot \cos 35°) \]\[ a \approx 2.41\;\text{m/s}^2 \]'
    r'<p>Ohne Reibung wären es \(5.63\;\text{m/s}^2\), mehr als doppelt so viel.</p>', '(15*kg*g*sin(35*grad) - 0.40*(15*kg*g*cos(35*grad)))/(15*kg)'),
  w(r'Eine zweite Holzkiste ist doppelt so schwer. Ihre Beschleunigung ist …', GROSS, 'gleich gross',
    r'<p>In der Formel für \(a\) kommt die Masse nicht vor. Die Kräfte sind dieselben wie in der Skizze zu a), nur alle doppelt so gross. Die Kiste ist aber auch doppelt so träge.</p>',
    'vergleich((30*kg*g*sin(35*grad) - 0.40*(30*kg*g*cos(35*grad)))/(30*kg), (15*kg*g*sin(35*grad) - 0.40*(15*kg*g*cos(35*grad)))/(15*kg))'),
 ]),

 dict(id='dk8', abschnitt='D', kompetenz='4.4-4, 4.2-2', stufe='kern', titel='Boot auf der Rampe', lernen='hang', figur=f_slip(),
  auftrag=r'Eine Winde zieht ein Boot auf einem Wagen eine Rampe hinauf. Das Seil verläuft parallel zur Rampe. Vergleiche die Kräfte auf Boot und Wagen.',
  werte=dict(F_H='900*kg*g*sin(14*grad)', F_R='600*N', F_S='900*kg*g*sin(14*grad) + 600*N'), probe=['F_R'], teile=[
  w(r'Das Boot fährt mit konstanter Geschwindigkeit hinauf. Die Seilkraft ist im Vergleich zu \(F_H + F_R\) …', GROSS, 'gleich gross',
    r'<p>Bei konstanter Geschwindigkeit ist die Gesamtkraft null. Das Seil gleicht Hangabtriebskraft und Reibung aus: \(F_S = F_H + F_R\).</p>', 'vergleich(seil_hang(0), hang_gegen())', figur_loesung=boot(0)),
  w(r'Beim Anfahren wird es schneller. Die Seilkraft ist im Vergleich zu \(F_H + F_R\) …', GROSS, 'grösser',
    r'<p>Das Boot wird schneller, die Gesamtkraft zeigt also in Fahrtrichtung, die Rampe hinauf. Dafür muss das Seil stärker ziehen als \(F_H\) und \(F_R\) zusammen.</p>', 'vergleich(seil_hang(1), hang_gegen())', werte=dict(F_S='900*kg*g*sin(14*grad) + 600*N + 900*kg*0.8*m/s**2'), figur_loesung=boot(0.8)),
  w(r'Kurz vor dem Halt wird es langsamer. Die Seilkraft ist im Vergleich zu \(F_H + F_R\) …', GROSS, 'kleiner',
    r'<p>Das Boot fährt noch hinauf, wird aber langsamer. Die Gesamtkraft zeigt die Rampe hinunter. Das Seil zieht weiter nach oben, aber schwächer als \(F_H\) und \(F_R\) zusammen.</p>', 'vergleich(seil_hang(-1), hang_gegen())', werte=dict(F_S='900*kg*g*sin(14*grad) + 600*N - 900*kg*0.8*m/s**2'), figur_loesung=boot(-0.8)),
  w(r'Die Normalkraft ist beim Anfahren im Vergleich zur Komponente der Gewichtskraft senkrecht zur Rampe …', GROSS, 'gleich gross',
    r'<p>Die Kräfte sind dieselben wie bei b).</p><p>Senkrecht zur Rampe bewegt sich das Boot nicht, dort heben sich die Kräfte immer auf. Beschleunigt wird es nur längs der Rampe.</p>', 'vergleich(900*kg*g*cos(14*grad), 900*kg*g*cos(14*grad))'),
 ]),

 dict(id='dk9', abschnitt='D', kompetenz='4.2-2, 4.4-3', stufe='kern', titel='Bremsen im Gefälle', lernen='schlitten', quelle='blockierte Räder auf nassem Pflaster', figur=f_bremsen(),
  auftrag=r'Ein altes Auto ohne ABS (\(1300\;\text{kg}\)) fährt mit \(30\;\text{km/h}\) eine Strasse mit \(5°\) Neigung hinunter. Der Fahrer bremst so stark, dass die Räder blockieren. Für blockierte Räder auf nassem Pflaster gilt \(\mu_{\text{G}} = 0.20\). Der Luftwiderstand ist vernachlässigbar.',
  werte=dict(m='1300*kg', alpha='5*grad', mu_G='0.20', F_G='1300*kg*g', F_H='1300*kg*g*sin(5*grad)', F_N='1300*kg*g*cos(5*grad)', F_R='0.2*1300*kg*g*cos(5*grad)', a='0.2*g*cos(5*grad) - g*sin(5*grad)', v_0='30*km/h'), teile=[
  t(r'Wie gross sind Hangabtriebskraft und Reibungskraft?', r'\(F_H \approx 1.11\;\text{kN}\), \(F_R \approx 2.54\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Die Räder gleiten, die Reibungskraft folgt also aus \(\mu_{\text{G}}\) und der Normalkraft. Sie wirkt gegen die Bewegung, also hangaufwärts.</p>'
    r'\[ F_H = m \cdot g \cdot \sin\alpha \]\[ F_H = 1300\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \sin 5° \approx 1.11\;\text{kN} \]\[ F_N = m \cdot g \cdot \cos\alpha \]\[ F_N = 1300\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \cos 5° \approx 12.7\;\text{kN} \]\[ F_R = \mu_{\text{G}} \cdot F_N \]\[ F_R = 0.20 \cdot 12.7\;\text{kN} \approx 2.54\;\text{kN} \]',
    '(1300*kg*g*sin(5*grad), 0.20*1300*kg*g*cos(5*grad))', figur_loesung=hang(1300, 5, {'F_R': 0.2 * 1300 * G * COS(5)}, 0.0095, koerper=(74, 34), fuell='#d5dbe2')),
  t(r'Wie stark wird das Auto verzögert?', r'mit \(a \approx 1.10\;\text{m/s}^2\)',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Längs der Strasse ist die Gesamtkraft der Unterschied der beiden Kräfte. Sie zeigt hangaufwärts, das Auto wird langsamer.</p>'
    r'\[ F_R - F_H = m \cdot a \]\[ a = \frac{F_R - F_H}{m} \]\[ a = \frac{2541\;\text{N} - 1111\;\text{N}}{1300\;\text{kg}} \approx 1.10\;\text{m/s}^2 \]<p>Auf ebener Strasse wären es \(1.96\;\text{m/s}^2\). Schon ein schwaches Gefälle nimmt der Bremse fast die Hälfte ihrer Wirkung.</p>',
    '(0.20*1300*kg*g*cos(5*grad) - 1300*kg*g*sin(5*grad))/(1300*kg)'),
  t(r'Wie weit rutscht das Auto bis zum Stillstand?', r'\(s \approx 31.6\;\text{m}\)',
    r'<p>Auch jetzt sind die Kräfte dieselben wie bei a), die Verzögerung bleibt konstant.</p><p><strong>Ansatz:</strong> gleichmässiges Bremsen bis zum Stillstand.</p>'
    r'\[ v_0 = 30\;\text{km/h} = \frac{30 \cdot 1000\;\text{m}}{3600\;\text{s}} \approx 8.33\;\text{m/s} \]\[ v_0^2 = 2 \cdot a \cdot s \]\[ s = \frac{v_0^2}{2 \cdot a} \]\[ s = \frac{(8.33\;\text{m/s})^2}{2 \cdot 1.10\;\text{m/s}^2} \approx 31.6\;\text{m} \]'
    r'<p>In der Ebene sind es unter gleichen Bedingungen nur \(17.7\;\text{m}\).</p>',
    'bremsweg(0.20*1300*kg*g*cos(5*grad) - 1300*kg*g*sin(5*grad), 1300*kg, 30*km/h)', werte=dict(s='(30*km/h)**2/(2*(0.2*g*cos(5*grad) - g*sin(5*grad)))')),
 ]),

 dict(id='dk10', abschnitt='D', kompetenz='4.4-4, 4.4-3', stufe='kern', titel='Longboard im Gefälle', lernen='luft', figur=f_longboard(),
  beleg=r'\(c_w\) einer stehenden Person: Richtwert',
  auftrag=r'Eine Person auf einem Longboard (zusammen \(80\;\text{kg}\)) rollt ohne Antrieb eine lange, gerade Strasse mit \(3.0°\) Neigung hinunter. Zuerst wird sie schneller, dann bleibt ihr Tempo konstant. Die Rollreibungskraft beträgt \(9.0\;\text{N}\).',
  werte=dict(m='80*kg', alpha='3.0*grad', F_R='9.0*N', F_G='80*kg*g', F_N='80*kg*g*cos(3*grad)', F_H='80*kg*g*sin(3*grad)', F_L='80*kg*g*sin(3*grad) - 9*N'), teile=[
  t(r'Wie gross ist die Hangabtriebskraft?', r'\(F_H \approx 41.1\;\text{N}\)',
    r'<p>Statt \(F_G\) zeigt die Skizze nur ihre zwei Komponenten. Die Kräfte senkrecht zur Strasse sind verkürzt gezeichnet.</p><p><strong>Ansatz:</strong> Komponente der Gewichtskraft längs der Strasse.</p>\[ F_H = m \cdot g \cdot \sin\alpha \]\[ F_H = 80\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \sin 3.0° \approx 41.1\;\text{N} \]',
    '80*kg*g*sin(3.0*grad)', figur_loesung=hang(80, 3, {'F_L': 80 * G * SIN(3) - 9, 'F_R': 9}, 1.5, koerper=(60, 44), verkuerzt=True)),
  t(r'Wie gross ist der Luftwiderstand, sobald das Tempo konstant bleibt?', r'\(F_L \approx 32.1\;\text{N}\)',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Konstantes Tempo auf gerader Strecke heisst, die Gesamtkraft ist null. Luftwiderstand und Rollreibung gleichen zusammen die Hangabtriebskraft aus.</p>'
    r'\[ F_H - F_L - F_R = 0 \]\[ F_L = F_H - F_R \]\[ F_L = 41.1\;\text{N} - 9.0\;\text{N} \approx 32.1\;\text{N} \]<p>Kurz nach dem Start ist der Luftwiderstand noch klein, darum wird die Person zuerst schneller.</p>', '80*kg*g*sin(3.0*grad) - 9.0*N'),
  t(r'Es gilt \(F_L = \frac{1}{2} \cdot c_w \cdot A \cdot \rho_L \cdot v^2\) mit \(c_w = 0.78\), der Stirnfläche \(A = 0.60\;\text{m}^2\) und der Dichte der Luft \(\rho_L = 1.2\;\text{kg/m}^3\). Wie gross ist das konstante Tempo?', r'\(v \approx 10.7\;\text{m/s}\) (rund \(38\;\text{km/h}\))',
    r'<p>Auch jetzt sind die Kräfte dieselben wie bei a).</p><p><strong>Ansatz:</strong> gegebene Formel, nach der Geschwindigkeit umgestellt.</p>\[ v^2 = \frac{2 \cdot F_L}{c_w \cdot A \cdot \rho_L} \]\[ v = \sqrt{\frac{2 \cdot F_L}{c_w \cdot A \cdot \rho_L}} \]'
    r'\[ v = \sqrt{\frac{2 \cdot 32.1\;\text{N}}{0.78 \cdot 0.60\;\text{m}^2 \cdot 1.2\;\text{kg/m}^3}} \]\[ v \approx 10.7\;\text{m/s} \]\[ v = 10.7 \cdot 3.6\;\text{km/h} \approx 38\;\text{km/h} \]<p>Für ein Brett ohne Bremse ist das viel. Auf langen Strassen genügt dafür schon eine kleine Neigung.</p>',
    '(grenztempo(80*kg*g*sin(3.0*grad) - 9.0*N, 0.5*0.78*(0.60*m**2)*(1.2*kg/m**3), 80*kg), None)', werte=dict(c_w='0.78', A='0.60*m**2', rho_L='1.2*kg/m**3', v='(2*(80*kg*g*sin(3*grad) - 9*N)/(0.78*0.6*1.2*kg/m))**0.5')),
 ]),

 # ══ D: Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='dv1', abschnitt='D', kompetenz='4.4-4, 4.2-2', stufe='vertiefung', titel='Kehrichtwagen am Berg', lernen='hang', figur=f_kehrichtwagen(),
  auftrag=r'Ein Kehrichtwagen (\(18\,000\;\text{kg}\)) fährt mit konstanter Geschwindigkeit eine Strasse hinauf. Rollreibung und Luftwiderstand betragen zusammen \(2.0\;\text{kN}\).',
  werte=dict(m='18000*kg', F_R='2.0*kN', F_G='18000*kg*g'), teile=[
  t(r'Die Strasse hat \(12\;\%\) Steigung, auf \(100\;\text{m}\) waagrecht gemessen steigt sie also \(12\;\text{m}\). Welche Antriebskraft braucht der Wagen?', r'\(F_A \approx 23.0\;\text{kN}\)',
    r'<p>Statt \(F_G\) zeigt die Skizze nur ihre zwei Komponenten. Die Kräfte senkrecht zur Strasse sind verkürzt gezeichnet, \(F_R\) steht für beide Widerstände zusammen.</p><p><strong>Ansatz:</strong> Die Steigung ist der Tangens des Winkels. Bei konstanter Geschwindigkeit gleicht der Antrieb Hangabtriebskraft und Widerstände aus.</p>'
    r'\[ \tan\alpha = \frac{12\;\text{m}}{100\;\text{m}} = 0.12 \]\[ \alpha = \arctan(0.12) \approx 6.84° \]\[ F_A - F_H - F_R = 0 \]\[ F_A = F_H + F_R \]\[ F_H = m \cdot g \cdot \sin\alpha \]\[ F_H = 18\,000\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \sin 6.84° \]\[ F_H \approx 21.0\;\text{kN} \]\[ F_A = F_H + 2.0\;\text{kN} \]\[ F_A \approx 23.0\;\text{kN} \]'
    r'<p>In der Ebene genügen \(2.0\;\text{kN}\). Schon eine mässige Steigung braucht ein Vielfaches davon.</p>',
    '18000*kg*g*(12*m)/((12*m)**2 + (100*m)**2)**0.5 + 2.0*kN', werte=dict(alpha='arctan(0.12)', F_H='18000*kg*g*sin(arctan(0.12))', F_N='18000*kg*g*cos(arctan(0.12))', F_A='18000*kg*g*sin(arctan(0.12)) + 2*kN'),
    figur_loesung=hang(18000, math.degrees(math.atan(0.12)), {'F_A': 18000 * G * math.sin(math.atan(0.12)) + 2000, 'F_R': -2000}, 0.004, koerper=(74, 48), fuell='#efc79b', verkuerzt=True)),
  t(r'Der Motor liefert höchstens eine Antriebskraft von \(32.0\;\text{kN}\). Welche Steigung in Prozent schafft der Wagen mit konstanter Geschwindigkeit höchstens?', r'rund \(17.2\;\%\)',
    r'<p><strong>Ansatz:</strong> dieselbe Gleichung, zuerst nach \(\sin\alpha\) umgestellt. Der Winkel gibt die Steigung.</p>'
    r'\[ F_A = m \cdot g \cdot \sin\alpha + F_R \]\[ \sin\alpha = \frac{F_A - F_R}{m \cdot g} \]\[ \sin\alpha = \frac{32\,000\;\text{N} - 2000\;\text{N}}{18\,000\;\text{kg} \cdot 9.81\;\text{m/s}^2} \approx 0.170 \]\[ \alpha \approx 9.78° \]\[ \tan\alpha \approx 17.2\;\% \]'
    r'<p>Bei kleinen Winkeln sind Sinus und Tangens fast gleich gross.</p>',
    'steigung(32.0*kN - 2.0*kN, 18000*kg)', werte=dict(F_A='32.0*kN', alpha='arcsin(30000*N/(18000*kg*g))', F_H='18000*kg*g*(30000*N/(18000*kg*g))', F_N='18000*kg*g*cos(arcsin(30000*N/(18000*kg*g)))'),
    figur_loesung=hang(18000, math.degrees(math.asin(30000 / (18000 * G))), {'F_A': 32000, 'F_R': -2000}, 0.004, koerper=(74, 48), fuell='#efc79b', verkuerzt=True)),
 ]),

 dict(id='dv2', abschnitt='D', kompetenz='4.2-2, 4.4-3', stufe='vertiefung', titel='Hinauf und wieder hinunter', lernen='schlitten', quelle='Holz auf Holz', figur=f_klotz_rampe(),
  auftrag=r'Ein Holzklotz wird auf einer Holzrampe mit \(33°\) Neigung angestossen und gleitet mit \(v_0 = 3.0\;\text{m/s}\) los, die Rampe hinauf. Für Holz auf Holz gilt \(\mu_{\text{H}} = 0.50\) und \(\mu_{\text{G}} = 0.40\).',
  werte=dict(m='2.0*kg', alpha='33*grad', mu_H='0.50', mu_G='0.40', v_0='3.0*m/s', F_G='2*kg*g', F_H='2*kg*g*sin(33*grad)', F_N='2*kg*g*cos(33*grad)', F_R='0.4*2*kg*g*cos(33*grad)', s='(3*m/s)**2/(2*g*(sin(33*grad) + 0.4*cos(33*grad)))'), probe=['m'], teile=[
  t(r'Wie weit gleitet er die Rampe hinauf?', r'\(s \approx 0.521\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Beim Hinaufgleiten zeigen Hangabtriebskraft und Reibungskraft beide hangabwärts. Zusammen sind sie die Gesamtkraft (Beträge).</p>'
    r'\[ F_H + F_R = m \cdot a \]\[ m \cdot g \cdot \sin\alpha + \mu_{\text{G}} \cdot m \cdot g \cdot \cos\alpha = m \cdot a \]\[ a = g \cdot (\sin\alpha + \mu_{\text{G}} \cdot \cos\alpha) \]\[ a = 9.81\;\text{m/s}^2 \cdot (\sin 33° + 0.40 \cdot \cos 33°) \]\[ a \approx 8.63\;\text{m/s}^2 \]'
    r'<p>Bremsweg bis zum Stillstand:</p>\[ s = \frac{v_0^2}{2 \cdot a} \]\[ s = \frac{(3.0\;\text{m/s})^2}{2 \cdot 8.63\;\text{m/s}^2} \approx 0.521\;\text{m} \]'
    r'<p>Die Masse ist nicht gegeben und kürzt sich weg.</p>',
    'bremsweg(F=1*kg*g*sin(33*grad) + 0.40*(1*kg*g*cos(33*grad)), m=1*kg, v=3.0*m/s)', werte=dict(a='g*(sin(33*grad) + 0.4*cos(33*grad))'), figur_loesung=hang(2, 33, {'F_R': -0.4 * 2 * G * COS(33)}, 4.6, fuell=HOLZ)),
  t(r'Bleibt er oben liegen? Wenn nicht: Mit welcher Geschwindigkeit kommt er wieder am Ausgangspunkt an?', r'Nein, er gleitet zurück und kommt mit \(v \approx 1.46\;\text{m/s}\) an.',
    r'<p><strong>Haftet der Klotz?</strong> Er bliebe nur liegen, wenn die Haftreibung die Hangabtriebskraft ausgleichen könnte. Verglichen wird \(\tan\alpha\) mit der Haftreibungszahl:</p>\[ \tan 33° \approx 0.65 \]\[ 0.65 \gt 0.50 \]<p>Die Haftreibung reicht nicht, er gleitet zurück.</p>'
    r'<p><strong>Ansatz:</strong> Jetzt zeigt die Reibung hangaufwärts. Die Beschleunigung ist darum kleiner als beim Hinaufgleiten.</p>'
    r'\[ a = g \cdot (\sin\alpha - \mu_{\text{G}} \cdot \cos\alpha) \]\[ a = 9.81\;\text{m/s}^2 \cdot (\sin 33° - 0.40 \cdot \cos 33°) \]\[ a \approx 2.05\;\text{m/s}^2 \]\[ v = \sqrt{2 \cdot a \cdot s} \]\[ v = \sqrt{2 \cdot 2.05\;\text{m/s}^2 \cdot 0.521\;\text{m}} \approx 1.46\;\text{m/s} \]'
    r'<p>Er kommt nur etwa halb so schnell zurück, wie er gestartet ist. Ohne Reibung wären es wieder \(3.0\;\text{m/s}\).</p>',
    '(endtempo(1*kg*g*sin(33*grad) - 0.40*(1*kg*g*cos(33*grad)), 1*kg, bremsweg(F=1*kg*g*sin(33*grad) + 0.40*(1*kg*g*cos(33*grad)), m=1*kg, v=3.0*m/s)), grenzwinkel(0.50) < 33*grad)',
    werte=dict(a='g*(sin(33*grad) - 0.4*cos(33*grad))', v='(2*g*(sin(33*grad) - 0.4*cos(33*grad))*(3*m/s)**2/(2*g*(sin(33*grad) + 0.4*cos(33*grad))))**0.5'), figur_loesung=hang(2, 33, {'F_R': 0.4 * 2 * G * COS(33)}, 4.6, fuell=HOLZ)),
 ]),

 dict(id='dv3', abschnitt='D', kompetenz='4.2-2, 4.4-3', stufe='vertiefung', titel='Messung auf der Rutschbahn', lernen='schlitten', figur=f_rutschbahn(),
  auftrag=r'Auf einem Spielplatz messen Lernende, wie ein Kind eine Rutschbahn mit \(32°\) Neigung hinuntergleitet. Es startet aus der Ruhe und braucht für \(3.2\;\text{m}\) genau \(1.6\;\text{s}\). Der Luftwiderstand ist vernachlässigbar.',
  werte=dict(m='28*kg', alpha='32*grad', s='3.2*m', t='1.6*s', a='2.50*m/s**2', F_G='28*kg*g', F_N='28*kg*g*cos(32*grad)', F_H='28*kg*g*sin(32*grad)', F_R='28*kg*(g*sin(32*grad) - 2.5*m/s**2)', mu_G='(g*sin(32*grad) - 2.5*m/s**2)/(g*cos(32*grad))'), probe=['m'], teile=[
  t(r'Wie gross ist die Beschleunigung?', r'\(a = 2.50\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> gleichmässig beschleunigte Bewegung aus der Ruhe, Weg und Zeit sind gemessen.</p>\[ s = \frac{1}{2} \cdot a \cdot t^2 \]\[ a = \frac{2 \cdot s}{t^2} \]\[ a = \frac{2 \cdot 3.2\;\text{m}}{(1.6\;\text{s})^2} = 2.50\;\text{m/s}^2 \]'
    r'<p>Ohne Reibung wären es \(5.20\;\text{m/s}^2\). Die Skizze zeigt darum eine Reibungskraft hangaufwärts.</p>', '2*3.2*m/(1.6*s)**2', figur_loesung=hang(28, 32, {'F_R': 28 * (G * SIN(32) - 2.5)}, 0.45)),
  t(r'Bestimme daraus die Gleitreibungszahl. Muss man das Kind dafür wägen?', r'\(\mu_{\text{G}} \approx 0.324\); nein, die Masse kürzt sich weg.',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Grundgesetz längs der Rutschbahn, mit der Reibungskraft aus der Normalkraft.</p>\[ F_H - F_R = m \cdot a \]\[ m \cdot g \cdot \sin\alpha - \mu_{\text{G}} \cdot m \cdot g \cdot \cos\alpha = m \cdot a \]<p>Die Masse kürzt sich weg:</p>'
    r'\[ \mu_{\text{G}} = \frac{g \cdot \sin\alpha - a}{g \cdot \cos\alpha} \]\[ \mu_{\text{G}} = \frac{9.81\;\text{m/s}^2 \cdot \sin 32° - 2.50\;\text{m/s}^2}{9.81\;\text{m/s}^2 \cdot \cos 32°} \]\[ \mu_{\text{G}} \approx 0.324 \]<p>So lässt sich eine Reibungszahl mit Messband, Stoppuhr und Winkelmesser bestimmen.</p>',
    '(g*sin(32*grad) - 2*3.2*m/(1.6*s)**2)/(g*cos(32*grad))'),
 ]),

 # ══ E Gekoppelte Körper: nur Vertiefung ══════════════════════════════════════════════════════════
 dict(id='ev1', abschnitt='E', kompetenz='4.2-2, 4.4-4', stufe='vertiefung', titel='Gepäckwagen am Flughafen', lernen='anhaenger', figur=f_gepaeckzug(),
  auftrag=r'Ein Schlepper (\(3000\;\text{kg}\)) zieht zwei Gepäckwagen über das ebene Vorfeld und fährt mit \(0.60\;\text{m/s}^2\) an. Wagen 1 hat \(1200\;\text{kg}\), Wagen 2 hat \(800\;\text{kg}\). '
          r'Die Fahrwiderstände betragen \(600\;\text{N}\) beim Schlepper, \(240\;\text{N}\) bei Wagen 1 und \(160\;\text{N}\) bei Wagen 2.', teile=[
  t(r'Welche Antriebskraft braucht der Schlepper?', r'\(F_A = 4.00\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Schlepper und Wagen werden gleich beschleunigt. Sie lassen sich als ein einziger Körper betrachten.</p>'
    r'\[ m = 3000\;\text{kg} + 1200\;\text{kg} + 800\;\text{kg} = 5000\;\text{kg} \]\[ F_R = 600\;\text{N} + 240\;\text{N} + 160\;\text{N} = 1000\;\text{N} \]\[ F_A - F_R = m \cdot a \]\[ F_A = m \cdot a + F_R \]\[ F_A = 5000\;\text{kg} \cdot 0.60\;\text{m/s}^2 + 1000\;\text{N} \]\[ F_A = 4000\;\text{N} = 4.00\;\text{kN} \]'
    r'<p>Die Kräfte in den Kupplungen kommen hier nicht vor. Sie wirken innerhalb des Zugs und heben sich paarweise auf.</p>',
    '(3000*kg + 1200*kg + 800*kg)*0.60*m/s**2 + 600*N + 240*N + 160*N', werte=dict(m='5000*kg', a='0.60*m/s**2', F_R='1000*N', F_A='4000*N'), figur_loesung=waagrecht(5000, {'F_A': 4000}, {'F_R': 1000}, 0.026, 'ganzer Zug')),
  t(r'Wie gross ist die Kraft \(F_1\) in der Kupplung zwischen Schlepper und Wagen 1, wie gross die Kraft \(F_2\) zwischen den beiden Wagen?', r'\(F_1 = 1600\;\text{N}\), \(F_2 = 640\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Freigeschnitten wird, was an der Kupplung hängt. An der vorderen Kupplung hängen beide Wagen, an der hinteren nur Wagen 2.</p>'
    r'\[ F_1 = 2000\;\text{kg} \cdot 0.60\;\text{m/s}^2 + 400\;\text{N} = 1600\;\text{N} \]\[ F_2 = 800\;\text{kg} \cdot 0.60\;\text{m/s}^2 + 160\;\text{N} = 640\;\text{N} \]'
    r'<p>Kontrolle an Wagen 1 allein: Vorne ziehen \(1600\;\text{N}\), nach hinten wirken Wagen 2 und der Fahrwiderstand.</p>\[ 1600\;\text{N} - 640\;\text{N} - 240\;\text{N} = 720\;\text{N} \]\[ 1200\;\text{kg} \cdot 0.60\;\text{m/s}^2 = 720\;\text{N} \]'
    r'<p>Beides stimmt überein. Die vordere Kupplung wird am stärksten belastet.</p>',
    '((1200*kg + 800*kg)*0.60*m/s**2 + 240*N + 160*N, 800*kg*0.60*m/s**2 + 160*N)', werte=dict(F_1='1600*N', F_2='640*N', a='0.60*m/s**2'),
    figur_loesung=gleich([waagrecht(2000, {'F_1': 1600}, {'F_R': 400}, 0.05, 'beide Wagen'), waagrecht(800, {'F_2': 640}, {'F_R': 160}, 0.05, 'Wagen 2')])),
  t(r'Die vordere Kupplung hält höchstens \(2.50\;\text{kN}\) aus. Wie gross darf die Beschleunigung höchstens sein?', r'\(a = 1.05\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> beide Wagen zusammen, wie bei b), nach der Beschleunigung umgestellt. Mit \(m\) und \(F_R\) sind hier beide Wagen gemeint.</p>'
    r'\[ F_1 - F_R = m \cdot a \]\[ a = \frac{F_1 - F_R}{m} \]\[ a = \frac{2500\;\text{N} - 400\;\text{N}}{2000\;\text{kg}} = 1.05\;\text{m/s}^2 \]<p>Beim Anfahren mit \(0.60\;\text{m/s}^2\) bleibt also eine gute Reserve.</p>',
    '(2.50*kN - 240*N - 160*N)/(1200*kg + 800*kg)', werte=dict(F_1='2.50*kN', F_R='240*N + 160*N', m='1200*kg + 800*kg', a='1.05*m/s**2'), figur_loesung=waagrecht(2000, {'F_1': 2500}, {'F_R': 400}, 0.04, 'beide Wagen')),
 ]),

 dict(id='ev2', abschnitt='E', kompetenz='4.2-2, 4.4-4', stufe='vertiefung', titel='Materialaufzug mit Gegengewicht', lernen='koppel', figur=f_gegengewicht(),
  auftrag=r'Die Plattform eines Materialaufzugs hat mit Ladung \(180\;\text{kg}\), das Gegengewicht \(150\;\text{kg}\). Die Bremse wird gelöst, die Plattform sinkt aus der Ruhe. Die Massen von Seil und Rolle und die Reibung sind vernachlässigbar.',
  werte=dict(m_1='180*kg', m_2='150*kg', a='(180*kg - 150*kg)*g/(180*kg + 150*kg)', F_S='150*kg*(g + 30*g/330)'), teile=[
  t(r'Mit welcher Beschleunigung sinkt die Plattform?', r'\(a \approx 0.892\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> \(m_1\) ist die Plattform, \(m_2\) das Gegengewicht. Das Seil verbindet beide, sie haben dieselbe Beschleunigung. Das Grundgesetz gilt für jeden Körper einzeln, positiv in seiner Bewegungsrichtung.</p>'
    r'<p>Plattform, nach unten:</p>\[ m_1 \cdot g - F_S = m_1 \cdot a \]<p>Gegengewicht, nach oben:</p>\[ F_S - m_2 \cdot g = m_2 \cdot a \]<p>Beide Gleichungen addiert, die Seilkraft fällt weg:</p>'
    r'\[ (m_1 - m_2) \cdot g = (m_1 + m_2) \cdot a \]\[ a = \frac{(m_1 - m_2) \cdot g}{m_1 + m_2} \]\[ a = \frac{(180\;\text{kg} - 150\;\text{kg}) \cdot 9.81\;\text{m/s}^2}{180\;\text{kg} + 150\;\text{kg}} \]\[ a \approx 0.892\;\text{m/s}^2 \]'
    r'<p>Nur der Unterschied von \(30\;\text{kg}\) treibt an, bewegt werden aber \(330\;\text{kg}\). Darum ist die Beschleunigung elfmal kleiner als \(g\).</p>',
    '(180*kg*g - 150*kg*g)/(180*kg + 150*kg)', figur_loesung=gleich([senkrecht(180, 'F_S', -30 * G / 330, 0.062, 'Plattform'), senkrecht(150, 'F_S', 30 * G / 330, 0.062, 'Gegengewicht')])),
  t(r'Wie gross ist die Seilkraft? Vergleiche sie mit den Gewichtskräften der beiden Körper.', r'\(F_S \approx 1.61\;\text{kN}\); sie liegt zwischen den Gewichtskräften \(1.77\;\text{kN}\) und \(1.47\;\text{kN}\).',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Gleichung des Gegengewichts, nach der Seilkraft umgestellt.</p>'
    r'\[ F_S = m_2 \cdot (g + a) \]\[ F_S = 150\;\text{kg} \cdot (9.81\;\text{m/s}^2 + 0.892\;\text{m/s}^2) \approx 1.61\;\text{kN} \]<p>Zum Vergleich die Gewichtskräfte:</p>\[ m_1 \cdot g = 180\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 1.77\;\text{kN} \]\[ m_2 \cdot g = 150\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 1.47\;\text{kN} \]'
    r'<p>Das muss so sein: Die Plattform sinkt immer schneller, also überwiegt dort die Gewichtskraft. Das Gegengewicht steigt immer schneller, also überwiegt dort die Seilkraft.</p>',
    '(180*kg*g - 180*kg*(180*kg*g - 150*kg*g)/(180*kg + 150*kg), 180*kg*g, 150*kg*g)'),
 ]),

 dict(id='ev3', abschnitt='E', kompetenz='4.2-2, 4.4-3', stufe='vertiefung', titel='Klotz und hängendes Gewicht', lernen='koppel', quelle='Holz auf Holz', figur=f_klotz_tisch(),
  auftrag=r'Ein Holzklotz (\(2.00\;\text{kg}\)) liegt auf einem waagrechten Holztisch. Eine Schnur führt von ihm über eine Rolle zu einem Gewicht (\(1.50\;\text{kg}\)), das frei hängt. Für Holz auf Holz gilt \(\mu_{\text{H}} = 0.50\) und \(\mu_{\text{G}} = 0.40\). Die Massen von Schnur und Rolle und die Reibung der Rolle sind vernachlässigbar.',
  werte=dict(m_1='2.00*kg', m_2='1.50*kg', mu_H='0.50', mu_G='0.40', F_S='1.5*kg*(g - 0.7*g/3.5)', F_R='0.4*2*kg*g', a='0.7*g/3.5'), teile=[
  t(r'Zuerst wird der Klotz festgehalten. Setzt er sich nach dem Loslassen in Bewegung?', r'ja; die Schnur zieht mit \(14.7\;\text{N}\), die Haftreibung hält höchstens \(9.81\;\text{N}\).',
    r'<p>Die Skizze zeigt, welche Reibungskraft es bräuchte, damit der Klotz liegen bleibt.</p><p><strong>Ansatz:</strong> In Ruhe zieht die Schnur mit der Gewichtskraft des hängenden Gewichts. Diese Kraft wird mit der grössten Haftreibungskraft verglichen.</p>'
    r'\[ F_S = m_2 \cdot g \]\[ F_S = 1.50\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 14.7\;\text{N} \]\[ F_{\text{H,max}} = \mu_{\text{H}} \cdot m_1 \cdot g \]\[ F_{\text{H,max}} = 0.50 \cdot 2.00\;\text{kg} \cdot 9.81\;\text{m/s}^2 = 9.81\;\text{N} \]<p>Die Haftreibung reicht nicht aus, der Klotz gleitet los.</p>',
    '(1.50*kg*g, 0.50*2.00*kg*g, 1.50*kg*g > 0.50*2.00*kg*g)', werte=dict(F_S='1.5*kg*g', F_Hmax='0.5*2*kg*g', F_R='1.5*kg*g', a='0*m/s**2'), figur_loesung=waagrecht(2, {'F_S': 1.5 * G}, {'F_R': 1.5 * G}, 4, 'wenn der Klotz ruhig bliebe', fuell=HOLZ)),
  t(r'Wie gross ist die Beschleunigung?', r'\(a \approx 1.96\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> \(m_1\) ist der Klotz, \(m_2\) das Gewicht. Die Schnur verbindet sie, beide haben dieselbe Beschleunigung. Das Grundgesetz gilt für jeden Körper einzeln.</p><p>Klotz, nach rechts:</p>\[ F_S - \mu_{\text{G}} \cdot m_1 \cdot g = m_1 \cdot a \]<p>Gewicht, nach unten:</p>\[ m_2 \cdot g - F_S = m_2 \cdot a \]<p>Beide Gleichungen addiert, die Seilkraft fällt weg:</p>'
    r'\[ (m_2 - \mu_{\text{G}} \cdot m_1) \cdot g = (m_1 + m_2) \cdot a \]\[ a = \frac{(m_2 - \mu_{\text{G}} \cdot m_1) \cdot g}{m_1 + m_2} \]\[ a = \frac{(1.50\;\text{kg} - 0.40 \cdot 2.00\;\text{kg}) \cdot 9.81\;\text{m/s}^2}{3.50\;\text{kg}} \]\[ a \approx 1.96\;\text{m/s}^2 \]',
    '(1.50*kg*g - 0.40*2.00*kg*g)/(2.00*kg + 1.50*kg)', figur_loesung=gleich([waagrecht(2, {'F_S': 1.5 * G * 0.8}, {'F_R': 0.8 * G}, 4, 'Klotz', fuell=HOLZ), senkrecht(1.5, 'F_S', -0.2 * G, 4, 'Gewicht')])),
  t(r'Wie gross ist jetzt die Seilkraft? Warum ist sie kleiner als bei a)?', r'\(F_S \approx 11.8\;\text{N}\); das Gewicht wird nach unten beschleunigt.',
    r'<p>Die Kräfte sind dieselben wie bei b).</p><p><strong>Ansatz:</strong> Gleichung des Gewichts, nach der Seilkraft umgestellt.</p>\[ F_S = m_2 \cdot (g - a) \]\[ F_S = 1.50\;\text{kg} \cdot (9.81\;\text{m/s}^2 - 1.96\;\text{m/s}^2) \approx 11.8\;\text{N} \]'
    r'<p>Das Gewicht wird nach unten schneller, also überwiegt seine Gewichtskraft. Kontrolle am Klotz:</p>\[ 11.8\;\text{N} - 7.85\;\text{N} \approx 3.9\;\text{N} \]\[ 2.00\;\text{kg} \cdot 1.96\;\text{m/s}^2 \approx 3.9\;\text{N} \]',
    '0.40*2.00*kg*g + 2.00*kg*(1.50*kg*g - 0.40*2.00*kg*g)/(2.00*kg + 1.50*kg)'),
 ]),

 dict(id='ev4', abschnitt='E', kompetenz='4.2-2, 4.4-1', stufe='vertiefung', titel='Rangieren mit zwei Wagen', lernen='anhaenger', figur=f_rangieren(),
  auftrag=r'Eine Lokomotive schiebt zwei Güterwagen auf ebenem Gleis und beschleunigt sie mit \(0.15\;\text{m/s}^2\). Wagen 1 hat \(24\;\text{t}\) und einen Fahrwiderstand von \(1.2\;\text{kN}\), Wagen 2 hat \(36\;\text{t}\) und einen Fahrwiderstand von \(1.8\;\text{kN}\).', teile=[
  t(r'Mit welcher Kraft schiebt die Lokomotive Wagen 1?', r'\(F_{\text{Schub}} = 12.0\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Die Lokomotive muss beide Wagen beschleunigen und beide Fahrwiderstände überwinden. Die Wagen lassen sich als ein einziger Körper betrachten.</p>\[ m = 24\;\text{t} + 36\;\text{t} = 60\,000\;\text{kg} \]\[ F_R = 1.2\;\text{kN} + 1.8\;\text{kN} = 3.0\;\text{kN} \]'
    r'\[ F_{\text{Schub}} - F_R = m \cdot a \]\[ F_{\text{Schub}} = m \cdot a + F_R \]\[ F_{\text{Schub}} = 60\,000\;\text{kg} \cdot 0.15\;\text{m/s}^2 + 3000\;\text{N} \]\[ F_{\text{Schub}} = 12.0\;\text{kN} \]',
    '(24*t + 36*t)*0.15*m/s**2 + 1.2*kN + 1.8*kN', werte=dict(m='60000*kg', a='0.15*m/s**2', F_R='3.0*kN', F_Schub='12*kN'), figur_loesung=waagrecht(60000, {'F_Schub': 12000}, {'F_R': 3000}, 0.0085, 'beide Wagen')),
  t(r'Mit welcher Kraft \(F_K\) drückt Wagen 1 auf Wagen 2, und mit welcher Kraft drückt Wagen 2 auf Wagen 1?', r'beide mit \(F_K = 7.20\;\text{kN}\), in entgegengesetzter Richtung',
    r'<p><strong>Ansatz:</strong> nur Wagen 2 freigeschnitten. Vorwärts schiebt ihn allein Wagen 1.</p>\[ F_K - F_R = m \cdot a \]\[ F_K = m \cdot a + F_R \]\[ F_K = 36\,000\;\text{kg} \cdot 0.15\;\text{m/s}^2 + 1800\;\text{N} = 7.20\;\text{kN} \]'
    r'<p>Nach dem Wechselwirkungsgesetz drückt Wagen 2 gleich stark zurück. Die Schubkraft der Lokomotive kommt also nicht ganz bei Wagen 2 an: Der Rest beschleunigt Wagen 1 und überwindet dessen Fahrwiderstand.</p>\[ 12.0\;\text{kN} - 7.20\;\text{kN} - 1.2\;\text{kN} = 3.6\;\text{kN} \]\[ 24\,000\;\text{kg} \cdot 0.15\;\text{m/s}^2 = 3.6\;\text{kN} \]',
    '36*t*0.15*m/s**2 + 1.8*kN', werte=dict(m='36*t', a='0.15*m/s**2', F_R='1.8*kN', F_K='7.2*kN'), figur_loesung=waagrecht(36000, {'F_K': 7200}, {'F_R': 1800}, 0.0085, 'Wagen 2')),
 ]),

 # ══ F Kreisbewegung: Kern ════════════════════════════════════════════════════════════════════════
 dict(id='fk1', abschnitt='F', kompetenz='4.2-2', stufe='kern', titel='Bus im Kreisel', lernen='kurve', skizze=False, figur=kreisel(pfeile=True),
  auftrag=r'Ein Bus fährt mit konstantem Tempo durch einen Kreisel. Du siehst ihn von oben. Welcher Pfeil passt?', teile=[
  w(r'Wohin zeigt die Geschwindigkeit des Busses?', PFEILE, 'Pfeil 1', r'<p>Die Geschwindigkeit liegt immer an der Kreisbahn an (tangential) und zeigt in Fahrtrichtung.</p>', "kreispfeil('v')"),
  w(r'Wohin zeigt die Gesamtkraft auf den Bus?', PFEILE, 'Pfeil 4', r'<p>Zum Mittelpunkt des Kreisels. Ohne diese Kraft würde der Bus geradeaus fahren. Sie heisst Zentripetalkraft und ändert nur die Richtung der Geschwindigkeit, nicht das Tempo.</p>', "kreispfeil('F')"),
  w(r'Auf einer Eisfläche verlieren die Reifen plötzlich jede Haftung. Wohin rutscht der Bus?', PFEILE, 'Pfeil 1', r'<p>Ohne Kraft gilt das Trägheitsgesetz: Der Bus rutscht mit gleicher Geschwindigkeit geradeaus weiter, nicht vom Mittelpunkt weg.</p>', "kreispfeil('frei')"),
 ]),

 dict(id='fk2', abschnitt='F', kompetenz='4.2-2, 4.4-3', stufe='kern', titel='Was hält den Körper auf der Bahn?', lernen='kurve', skizze=False,
  auftrag=r'Jeder Körper bewegt sich mit konstantem Tempo auf einer Kreisbahn. Welche Kraft wirkt als Zentripetalkraft?', teile=[
  w(r'Ein Velo fährt durch eine flache Kurve.', ZENTRI, 'Haftreibung', r'<p>Die Strasse hält die Reifen seitlich fest. Auf Glatteis fehlt diese Kraft, und das Velo rutscht geradeaus weiter.</p>', "zentripetal('flaeche', laengs=True)"),
  w(r'Ein Wettersatellit umrundet die Erde.', ZENTRI, 'Gewichtskraft', r'<p>Die Erde zieht den Satelliten an, ohne ihn zu berühren. Eine andere Kraft wirkt im luftleeren Raum nicht.</p>', "zentripetal('')"),
  w(r'Ein Puck gleitet reibungsfrei auf einem waagrechten Tisch und ist mit einer Schnur an einem Nagel befestigt.', ZENTRI, 'Seilkraft', r'<p>Nur die Schnur zieht waagrecht am Puck. Gewichtskraft und Normalkraft heben sich auf.</p>', "zentripetal('seil')"),
  w(r'In einer rasch drehenden Trommel auf dem Jahrmarkt steht eine Person mit dem Rücken an der Wand.', ZENTRI, 'Normalkraft', r'<p>Die Wand drückt die Person zur Drehachse hin, senkrecht zur Wand. Die Person spürt das im Rücken. Eine Kraft nach aussen wirkt nicht.</p>', "zentripetal('flaeche', laengs=False)"),
 ]),

 dict(id='fk3', abschnitt='F', kompetenz='4.2-2', stufe='kern', titel='Aussagen zur Kreisbewegung', lernen='karussell', skizze=False,
  auftrag=r'Richtig oder falsch? Begründe oder nenne ein Gegenbeispiel.', teile=[
  w(r'Bewegt sich ein Körper mit konstantem Tempo auf einer Kreisbahn, ist die Gesamtkraft auf ihn null.', RF, 'Falsch',
    r'<p>Die Richtung der Geschwindigkeit ändert sich dauernd. Das ist eine Beschleunigung, und dazu braucht es eine Gesamtkraft.</p>', 'urteil((2*kg*(3*m/s)**2/(1.5*m)).v == 0)'),
  w(r'Die Zentripetalkraft zeichnet man zusätzlich zu den übrigen Kräften ein.', RF, 'Falsch',
    r'<p>Zentripetalkraft heisst die Gesamtkraft, die zum Mittelpunkt zeigt. Sie besteht aus Kräften, die schon in der Skizze stehen, zum Beispiel aus der Haftreibung.</p>', 'urteil(not summe_null(800*N - 1600*N, 800*N))'),
  w(r'Ein Stein kreist an einer Schnur. Reisst sie, fliegt der Stein vom Mittelpunkt weg nach aussen.', RF, 'Falsch',
    r'<p>Er fliegt in der Richtung weiter, die seine Geschwindigkeit gerade hat, also entlang der Tangente an den Kreis.</p>', "urteil(kreispfeil('frei') == 'Pfeil 2')"),
  w(r'Im Auto wirst du in einer Linkskurve gegen die rechte Türe gedrückt. Von der Strasse aus gesehen drückt die Türe dich nach links.', RF, 'Richtig',
    r'<p>Dein Körper möchte geradeaus weiter. Die Türe zwingt ihn in die Kurve, sie drückt zum Mittelpunkt, hier also nach links.</p>', "urteil(koffer(links=1) == 'nach rechts')"),
 ]),

 dict(id='fk4', abschnitt='F', kompetenz='4.2-2', stufe='kern', titel='Doppelt und halb', lernen='kurve', skizze=False,
  auftrag=r'Eine Kugel bewegt sich mit konstantem Tempo auf einer Kreisbahn. Jetzt wird etwas verändert. Wie gross ist die nötige Zentripetalkraft \(F_z\) im Vergleich zu vorher?',
  werte=dict(m='0.5*kg', v='3*m/s', r='1.2*m', F_z='0.5*kg*(3*m/s)**2/(1.2*m)', omega='2.5/s'), probe=['m', 'v', 'r'], teile=[
  w(r'Die Masse wird verdoppelt, Tempo und Radius bleiben gleich.', FAKTOR, 'doppelt so gross', r'<p>In \(F_z = \frac{m \cdot v^2}{r}\) steht die Masse im Zähler, ohne Quadrat.</p>', 'faktor(zentri(1*kg, 3*m/s, 1.2*m)/zentri(0.5*kg, 3*m/s, 1.2*m))'),
  w(r'Das Tempo wird verdoppelt, Masse und Radius bleiben gleich.', FAKTOR, 'viermal so gross', r'<p>Das Tempo kommt im Quadrat vor: \(2^2 = 4\).</p>', 'faktor(zentri(0.5*kg, 6*m/s, 1.2*m)/zentri(0.5*kg, 3*m/s, 1.2*m))'),
  w(r'Der Radius wird verdoppelt, Masse und Tempo bleiben gleich.', FAKTOR, 'halb so gross', r'<p>In \(F_z = \frac{m \cdot v^2}{r}\) steht der Radius im Nenner. Eine weite Kurve braucht bei gleichem Tempo weniger Kraft als eine enge.</p>', 'faktor(zentri(0.5*kg, 3*m/s, 2.4*m)/zentri(0.5*kg, 3*m/s, 1.2*m))'),
  w(r'Der Radius wird verdoppelt, Masse und Umlaufzeit bleiben gleich.', FAKTOR, 'doppelt so gross',
    r'<p>In derselben Zeit legt die Kugel jetzt den doppelten Umfang zurück, ihr Tempo ist also doppelt so gross. Das gibt den Faktor \(4\), der doppelte Radius den Faktor \(\frac{1}{2}\), zusammen \(2\).</p>'
    r'<p>Schneller geht es mit \(F_z = m \cdot \omega^2 \cdot r\): \(\omega\) bleibt gleich, \(r\) verdoppelt sich.</p>', 'faktor(zentri(0.5*kg, 6*m/s, 2.4*m)/zentri(0.5*kg, 3*m/s, 1.2*m))'),
 ]),

 dict(id='fk5', abschnitt='F', kompetenz='4.2-2', stufe='kern', titel='Linienbus im Kreisel', lernen='kurve', figur=kreisel(radius='16 m'),
  auftrag=r'Ein Bus (\(14\,000\;\text{kg}\)) fährt mit konstant \(18\;\text{km/h}\) durch einen Kreisel. Seine Bahn hat einen Radius von \(16\;\text{m}\).',
  werte=dict(m='14000*kg', v='18*km/h', r='16*m', a_z='25/16*m/s**2', F_z='(14000*kg)*25/16*m/s**2', F_R='(14000*kg)*25/16*m/s**2'), teile=[
  t(r'Wie gross ist die Zentripetalbeschleunigung?', r'\(a_z \approx 1.56\;\text{m/s}^2\)',
    r'<p>Die Skizze zeigt den Bus von hinten, der Mittelpunkt des Kreisels liegt links.</p><p><strong>Ansatz:</strong> Formel für die Zentripetalbeschleunigung, Geschwindigkeit in \(\text{m/s}\).</p>\[ v = 18\;\text{km/h} = \frac{18 \cdot 1000\;\text{m}}{3600\;\text{s}} = 5.0\;\text{m/s} \]\[ a_z = \frac{v^2}{r} \]\[ a_z = \frac{(5.0\;\text{m/s})^2}{16\;\text{m}} \approx 1.56\;\text{m/s}^2 \]'
    r'<p>Das spürt man deutlich. Stehende Fahrgäste müssen sich festhalten.</p>', '(18*km/h)**2/(16*m)', figur_loesung=waagrecht(14000, {}, {'F_R': 14000 * 25 / 16}, 0.0034, 'von hinten gesehen', koerper=(66, 52), fuell='#ecd29a')),
  t(r'Wie gross ist die Zentripetalkraft, und welche Kraft liefert sie?', r'\(F_z \approx 21.9\;\text{kN}\); die Haftreibung zwischen Reifen und Strasse.',
    r'<p>Die Kräfte sind dieselben wie bei a): Gewichtskraft und Normalkraft heben sich auf. Übrig bleibt die Haftreibung \(F_R\), sie zeigt zum Mittelpunkt.</p><p><strong>Ansatz:</strong> Grundgesetz.</p>'
    r'\[ F_z = m \cdot a_z = \frac{m \cdot v^2}{r} \]\[ F_z = \frac{14\,000\;\text{kg} \cdot (5.0\;\text{m/s})^2}{16\;\text{m}} \]\[ F_z \approx 21.9\;\text{kN} \]<p>Das ist rund ein Sechstel der Gewichtskraft. So viel Haftung hat ein Bus auch auf nasser Strasse.</p>',
    '14000*kg*(18*km/h)**2/(16*m)'),
 ]),

 dict(id='fk6', abschnitt='F', kompetenz='4.2-2', stufe='kern', titel='Laborzentrifuge', lernen='karussell', figur=f_zentrifuge(),
  auftrag=r'Eine Laborzentrifuge macht \(3000\) Umdrehungen pro Minute. Eine Probe (\(12\;\text{g}\)) liegt am Boden des Röhrchens, \(9.0\;\text{cm}\) von der Drehachse entfernt.',
  werte=dict(m='0.012*kg', r='0.090*m', v='2*pi*0.09*m/(0.02*s)', F_N='0.012*kg*(2*pi*0.09*m/(0.02*s))**2/(0.09*m)', F_z='0.012*kg*(2*pi*0.09*m/(0.02*s))**2/(0.09*m)', F_G='0.012*kg*g'), teile=[
  t(r'Wie schnell bewegt sich die Probe?', r'\(v \approx 28.3\;\text{m/s}\)',
    r'<p>In der Kräfteskizze siehst du die Zentrifuge von oben. Die Gewichtskraft zeigt ins Bild hinein. Sie ist im Vergleich winzig und nicht gezeichnet.</p><p><strong>Ansatz:</strong> In einer Umlaufzeit \(T\) legt die Probe einmal den Kreisumfang zurück.</p>'
    r'\[ T = \frac{60\;\text{s}}{3000} = 0.020\;\text{s} \]\[ v = \frac{2 \cdot \pi \cdot r}{T} \]\[ v = \frac{2 \cdot \pi \cdot 0.090\;\text{m}}{0.020\;\text{s}} \approx 28.27\;\text{m/s} \]<p>Das sind rund \(100\;\text{km/h}\), auf einem Kreis von der Grösse eines Tellers.</p>',
    '2*pi*9.0*cm*pro_minute(3000)', werte=dict(T='0.020*s'), figur_loesung=von_oben(0.012, 2 * math.pi * 0.09 / 0.02, 0.09, 'F_N', 0.52, f'<path d="M-9 -26 H9 V8 A9 9 0 0 1 -9 8 Z" fill="#fff" stroke="{GRAU}" stroke-width="1.6"/><path d="M-9 -9 H9 V8 A9 9 0 0 1 -9 8 Z" fill="#e3a69c" stroke="{GRAU}" stroke-width="1.2"/>', winkel=-20)),
  t(r'Mit welcher Kraft drückt der Boden des Röhrchens auf die Probe? Vergleiche mit ihrer Gewichtskraft.', r'\(F_N \approx 107\;\text{N}\), rund \(900\)-mal so viel wie die Gewichtskraft',
    r'<p>Die Kräfte sind dieselben wie bei a). Der Boden des Röhrchens drückt die Probe zur Achse hin, er liefert die Zentripetalkraft.</p><p><strong>Ansatz:</strong> Grundgesetz auf der Kreisbahn, mit \(v\) aus Teil a).</p>'
    r'\[ F_N = \frac{m \cdot v^2}{r} \]\[ F_N = \frac{0.012\;\text{kg} \cdot (28.27\;\text{m/s})^2}{0.090\;\text{m}} \approx 107\;\text{N} \]\[ F_G = m \cdot g \]\[ F_G = 0.012\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 0.118\;\text{N} \]'
    r'<p>Die Probe wird so stark an den Boden gepresst, als wäre sie \(900\)-mal so schwer. Darum setzen sich schwere Bestandteile in kurzer Zeit ab.</p>',
    '(12*gramm*(2*pi*9.0*cm*pro_minute(3000))**2/(9.0*cm), None)'),
 ]),

 dict(id='fk7', abschnitt='F', kompetenz='4.2-2, 4.4-4', stufe='kern', titel='Pendelnde Last', lernen='kuppe', figur=f_pendel(),
  auftrag=r'Eine Last (\(450\;\text{kg}\)) hängt an einem Hallenkran und ist ins Pendeln gekommen. Ihr Schwerpunkt bewegt sich auf einem Kreisbogen mit \(12\;\text{m}\) Radius. Betrachte den tiefsten Punkt.',
  werte=dict(m='450*kg', r='12*m', F_G='450*kg*g'), teile=[
  w(r'Im tiefsten Punkt ist die Seilkraft im Vergleich zur Gewichtskraft …', GROSS, 'grösser',
    r'<p>Der Mittelpunkt der Kreisbahn liegt oben. Auch die Gesamtkraft muss dorthin zeigen, also überwiegt die Seilkraft. Hängt die Last ruhig, sind beide gleich gross.</p>',
    'vergleich(450*kg*g + zentri(450*kg, 2.4*m/s, 12*m), 450*kg*g)', figur_loesung=senkrecht(450, 'F_S', 0.48, 0.034)),
  t(r'Dort bewegt sich die Last mit \(2.4\;\text{m/s}\). Wie gross ist die Seilkraft?', r'\(F_S \approx 4.63\;\text{kN}\)',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Grundgesetz, positiv nach oben zum Mittelpunkt. Die Gesamtkraft ist die Zentripetalkraft.</p>'
    r'\[ F_S - F_G = \frac{m \cdot v^2}{r} \]\[ F_S = m \cdot \left(g + \frac{v^2}{r}\right) \]\[ F_S = 450\;\text{kg} \cdot \left(9.81\;\text{m/s}^2 + \frac{(2.4\;\text{m/s})^2}{12\;\text{m}}\right) \]\[ F_S \approx 4.63\;\text{kN} \]'
    r'<p>Das sind rund \(220\;\text{N}\) mehr als bei ruhender Last (\(4.41\;\text{kN}\)). Bei doppeltem Tempo wäre es viermal so viel zusätzlich.</p>',
    '450*kg*g + zentri(450*kg, 2.4*m/s, 12*m)', werte=dict(v='2.4*m/s', F_S='450*kg*(g + 0.48*m/s**2)')),
 ]),

 # ══ F: Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='fv1', abschnitt='F', kompetenz='4.2-2, 4.4-3', stufe='vertiefung', titel='Kurve in der Altstadt', lernen='kuppe', quelle='Reifen auf Kopfsteinpflaster', figur=f_altstadtkurve(),
  auftrag=r'In einer Altstadt führt eine ebene Strasse mit Kopfsteinpflaster durch eine Kurve mit \(15\;\text{m}\) Radius. Für Reifen auf Kopfsteinpflaster gilt trocken \(\mu_{\text{H}} = 0.60\) und nass \(\mu_{\text{H}} = 0.40\).',
  werte=dict(m='1300*kg', r='15*m', F_G='1300*kg*g', F_N='1300*kg*g'), probe=['m'], teile=[
  t(r'Leite eine Formel für das grösste Tempo her, mit dem ein Auto die Kurve fahren kann, ohne zu rutschen. Darf ein leichtes Auto schneller fahren als ein schweres?', r'\(v = \sqrt{\mu_{\text{H}} \cdot g \cdot r}\); nein, die Masse spielt keine Rolle.',
    r'<p>Die Skizze zeigt das Auto von hinten, der Mittelpunkt der Kurve liegt links.</p><p><strong>Ansatz:</strong> Die Haftreibung liefert die Zentripetalkraft. Beim grössten Tempo hat sie ihren Höchstwert erreicht.</p>'
    r'\[ F_{\text{H,max}} = \frac{m \cdot v^2}{r} \]\[ \mu_{\text{H}} \cdot m \cdot g = \frac{m \cdot v^2}{r} \]<p>Die Masse kürzt sich weg:</p>\[ v^2 = \mu_{\text{H}} \cdot g \cdot r \]\[ v = \sqrt{\mu_{\text{H}} \cdot g \cdot r} \]'
    r'<p>Ein schweres Auto hat mehr Haftreibung, braucht aber im gleichen Verhältnis mehr Zentripetalkraft.</p>',
    '(0.60*g*15*m)**0.5', werte=dict(mu_H='0.60', v='(0.6*g*15*m)**0.5', F_Hmax='0.6*1300*kg*g'), figur_loesung=waagrecht(1300, {}, {'F_R': 0.6 * 1300 * G}, 0.0082, 'von hinten gesehen', kurz=(), koerper=(76, 50), fuell='#d5dbe2')),
  t(r'Ist Tempo \(30\;\text{km/h}\) in dieser Kurve bei trockener und bei nasser Strasse möglich?', r'trocken ja (höchstens rund \(33.8\;\text{km/h}\)), nass nein (höchstens rund \(27.6\;\text{km/h}\))',
    r'<p>Die Kräfte sind dieselben wie bei a), bei Nässe ist die Haftreibung kleiner.</p><p><strong>Ansatz:</strong> Formel aus Teil a). Das grösste Tempo heisst trocken \(v_1\) und nass \(v_2\).</p>'
    r'\[ v_1 = \sqrt{0.60 \cdot 9.81\;\text{m/s}^2 \cdot 15\;\text{m}} \approx 9.40\;\text{m/s} \]\[ v_1 = 9.40 \cdot 3.6\;\text{km/h} \approx 33.8\;\text{km/h} \]\[ v_2 = \sqrt{0.40 \cdot 9.81\;\text{m/s}^2 \cdot 15\;\text{m}} \approx 7.67\;\text{m/s} \]\[ v_2 = 7.67 \cdot 3.6\;\text{km/h} \approx 27.6\;\text{km/h} \]'
    r'<p>Auch trocken liegt \(30\;\text{km/h}\) nur knapp unter der Grenze. Wer in der Kurve noch bremsen muss, hat dafür kaum Haftung übrig. Vernünftig ist deutlich weniger.</p>',
    '((0.60*g*15*m)**0.5, (0.40*g*15*m)**0.5, (0.60*g*15*m)**0.5 > 30*km/h, (0.40*g*15*m)**0.5 < 30*km/h)', werte=dict(v='(0.6*g*15*m)**0.5', v_1='(0.6*g*15*m)**0.5', v_2='(0.4*g*15*m)**0.5')),
 ]),

 dict(id='fv2', abschnitt='F', kompetenz='4.2-2, 4.4-4', stufe='vertiefung', titel='Kuppe der Achterbahn', lernen='kuppe', figur=f_achterbahn(),
  auftrag=r'Ein Achterbahnwagen mit Fahrgästen (\(600\;\text{kg}\)) fährt über eine Kuppe. Die Bahn ist dort ein Kreisbogen mit \(11\;\text{m}\) Radius. Betrachte den höchsten Punkt.',
  werte=dict(m='600*kg', r='11*m', F_G='600*kg*g'), teile=[
  t(r'Der Wagen fährt oben mit \(7.0\;\text{m/s}\). Mit welcher Kraft drückt die Schiene auf ihn?', r'\(F_N \approx 3.21\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Der Mittelpunkt der Kreisbahn liegt unten. Positiv ist darum nach unten. Die Gesamtkraft ist die Zentripetalkraft.</p>'
    r'\[ F_G - F_N = \frac{m \cdot v^2}{r} \]\[ F_N = m \cdot \left(g - \frac{v^2}{r}\right) \]\[ F_N = 600\;\text{kg} \cdot \left(9.81\;\text{m/s}^2 - \frac{(7.0\;\text{m/s})^2}{11\;\text{m}}\right) \]\[ F_N \approx 3.21\;\text{kN} \]'
    r'<p>Die Gewichtskraft beträgt \(5.89\;\text{kN}\). Die Schiene trägt nur gut die Hälfte davon, die Fahrgäste fühlen sich entsprechend leicht.</p>',
    '600*kg*g - zentri(600*kg, 7.0*m/s, 11*m)', werte=dict(v='7.0*m/s', F_N='600*kg*(g - 49/11*m/s**2)'), figur_loesung=senkrecht(600, 'F_N', -49 / 11, 0.016)),
  t(r'Ab welchem Tempo würde der Wagen ohne Sicherung abheben? Hängt es davon ab, wie viele Leute mitfahren?', r'ab \(v \approx 10.4\;\text{m/s}\) (rund \(37\;\text{km/h}\)); nein, die Masse kürzt sich weg.',
    r'<p><strong>Ansatz:</strong> Beim Abheben berührt der Wagen die Schiene gerade nicht mehr, \(F_N = 0\). Die Gewichtskraft allein ist die Zentripetalkraft.</p>'
    r'\[ m \cdot g = \frac{m \cdot v^2}{r} \]\[ v = \sqrt{g \cdot r} \]\[ v = \sqrt{9.81\;\text{m/s}^2 \cdot 11\;\text{m}} \approx 10.4\;\text{m/s} \]'
    r'<p>Achterbahnwagen haben deshalb auch Räder unter der Schiene. Sie halten den Wagen fest, wenn er schneller fährt.</p>',
    '((g*11*m)**0.5, None)', werte=dict(v='(g*11*m)**0.5', F_N='0*N'), figur_loesung=nur_gewicht(600, 0.016)),
 ]),

 # ══ Anwendungsaufgaben: über alle Abschnitte ═════════════════════════════════════════════════════
 dict(id='w1', abschnitt='', kompetenz='4.4-3, 4.4-4', stufe='anwendung', niveau='einfach', titel='Volles Auto in die Ferien', figur=f_autofeder(),
  auftrag=r'Ein Auto hat eine Leermasse von \(1350\;\text{kg}\). Seine Karosserie ruht auf vier gleichen Federn mit je \(24\;\text{kN/m}\). Vier Personen zu je \(75\;\text{kg}\) steigen ein, dazu kommen \(60\;\text{kg}\) Gepäck. Die Last verteilt sich gleichmässig auf die vier Federn.', teile=[
  t(r'Um wie viele Zentimeter sinkt die Karosserie beim Einsteigen und Beladen?', r'\(s \approx 3.68\;\text{cm}\)',
    r'<p>Die Skizze zeigt nur die Zuladung, \(F_F\) steht für die vier Federn zusammen.</p><p><strong>Ansatz:</strong> Gefragt ist die zusätzliche Verkürzung. Sie hängt nur von der Zuladung ab, die Leermasse braucht es nicht.</p>\[ m = 4 \cdot 75\;\text{kg} + 60\;\text{kg} = 360\;\text{kg} \]<p>Die vier Federn tragen diese Last gemeinsam, jede mit \(D \cdot s\):</p>'
    r'\[ F_F = m \cdot g \]\[ F_F = 360\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 3532\;\text{N} \]\[ F_F = 4 \cdot D \cdot s \]\[ s = \frac{F_F}{4 \cdot D} \]\[ s = \frac{3532\;\text{N}}{4 \cdot 24\,000\;\text{N/m}} \approx 3.68\;\text{cm} \]',
    '(4*75*kg + 60*kg)*g/4/(24*kN/m)', werte=dict(m='360*kg', F_F='360*kg*g', D='24*kN/m', s='360*kg*g/(4*24*kN/m)'),
    figur_loesung=plan(360, (0, 0), {'F_G': (0, -360 * G), 'F_F': (0, 360 * G)}, 0.02, 'Zuladung', koerper=(66, 40), boden=False, orte={'F_F': (-0.24, -1)}, links=('F_F',))),
  t(r'Damit das Auto nicht aufsetzt, darf es höchstens um \(5.0\;\text{cm}\) einsinken. Reicht das für fünf Personen zu je \(80\;\text{kg}\) mit \(100\;\text{kg}\) Gepäck?', r'nein; erlaubt sind rund \(489\;\text{kg}\) Zuladung, es wären \(500\;\text{kg}\).',
    r'<p>Die Kräfte sind dieselben wie bei a), nur grösser.</p><p><strong>Ansatz:</strong> dieselben Formeln, nach der Masse umgestellt. Alle vier Federn zusammen tragen die Zuladung.</p>\[ m \cdot g = 4 \cdot D \cdot s \]\[ m = \frac{4 \cdot D \cdot s}{g} \]\[ m = \frac{4 \cdot 24\,000\;\text{N/m} \cdot 0.050\;\text{m}}{9.81\;\text{m/s}^2} \approx 489\;\text{kg} \]'
    r'<p>Die geplante Zuladung ist etwas zu gross:</p>\[ 5 \cdot 80\;\text{kg} + 100\;\text{kg} = 500\;\text{kg} \]<p>Mit gut zehn Kilogramm weniger Gepäck geht es knapp auf, über eine Bodenwelle würde das Auto trotzdem aufsetzen. Dazu kommt: Jedes Auto hat eine zulässige Zuladung, sie steht im Fahrzeugausweis.</p>',
    '(4*24*kN/m*(5.0*cm)/g, 5*80*kg + 100*kg, 4*24*kN/m*(5.0*cm)/g < 5*80*kg + 100*kg)', werte=dict(D='24*kN/m', s='5.0*cm', m='4*24*kN/m*(5*cm)/g')),
 ]),

 dict(id='w2', abschnitt='', kompetenz='4.2-2, 4.4-4', stufe='anwendung', niveau='einfach', titel='Rettung mit dem Helikopter', figur=f_rettungswinde(),
  auftrag=r'Ein Helikopter schwebt ruhig in der Luft. An seiner Winde hängen eine Rettungsperson und eine gerettete Person, mit Ausrüstung zusammen \(170\;\text{kg}\). Das Seil ist \(60\;\text{m}\) lang und darf mit höchstens \(2.60\;\text{kN}\) belastet werden. Seine Masse ist vernachlässigbar.', teile=[
  t(r'Beim Anfahren zieht die Winde die beiden mit \(0.80\;\text{m/s}^2\) nach oben. Wie gross ist die Seilkraft?', r'\(F_S \approx 1.80\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Die Gesamtkraft zeigt nach oben, die Seilkraft ist also grösser als die Gewichtskraft.</p>\[ F_S - m \cdot g = m \cdot a \]\[ F_S = m \cdot (g + a) \]\[ F_S = 170\;\text{kg} \cdot (9.81\;\text{m/s}^2 + 0.80\;\text{m/s}^2) \approx 1.80\;\text{kN} \]',
    '170*kg*g + 170*kg*0.80*m/s**2', werte=dict(m='170*kg', a='0.80*m/s**2', F_G='170*kg*g', F_S='170*kg*(g + 0.8*m/s**2)'), figur_loesung=senkrecht(170, 'F_S', 0.8, 0.06)),
  t(r'Danach steigen sie mit konstant \(1.5\;\text{m/s}\). Wie gross ist die Seilkraft jetzt?', r'\(F_S \approx 1.67\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Bei konstanter Geschwindigkeit ist die Gesamtkraft null. Wie schnell es nach oben geht, spielt keine Rolle.</p>\[ F_S = m \cdot g \]\[ F_S = 170\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 1.67\;\text{kN} \]',
    '170*kg*g', werte=dict(m='170*kg', F_G='170*kg*g', F_S='170*kg*g'), figur_loesung=senkrecht(170, 'F_S', 0, 0.06)),
  t(r'Es wartet noch eine dritte Person (\(85\;\text{kg}\)). Dürfen alle drei gemeinsam mit \(0.80\;\text{m/s}^2\) hochgezogen werden?', r'nein; die Seilkraft wäre rund \(2.71\;\text{kN}\).',
    r'<p>Die Kräfte sind dieselben wie bei a), nur grösser.</p><p><strong>Ansatz:</strong> Formel aus Teil a) mit der neuen Masse.</p>\[ m = 170\;\text{kg} + 85\;\text{kg} = 255\;\text{kg} \]\[ F_S = 255\;\text{kg} \cdot (9.81\;\text{m/s}^2 + 0.80\;\text{m/s}^2) \approx 2.71\;\text{kN} \]'
    r'<p>Das ist mehr als \(2.60\;\text{kN}\). Ruhig hängen dürften die drei gerade noch:</p>\[ F_G = 255\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 2.50\;\text{kN} \]<p>Entscheidend ist das Anfahren. Sicherer sind zwei Fahrten.</p>',
    '((170*kg + 85*kg)*(g + 0.80*m/s**2), (170*kg + 85*kg)*(g + 0.80*m/s**2) > 2.60*kN)', werte=dict(m='255*kg', F_S='255*kg*(g + 0.8*m/s**2)', F_G='255*kg*g')),
 ]),

 dict(id='w3', abschnitt='', kompetenz='4.4-4, 4.4-3', stufe='anwendung', niveau='mittel', titel='Elektroauto in der Stadt und auf der Autobahn', figur=f_eauto(),
  beleg=r'\(c_w\) und Rollreibungszahl: Richtwerte',
  auftrag=r'Ein Elektroauto ist \(4.7\;\text{m}\) lang und hat eine Masse von \(1800\;\text{kg}\). Es fährt auf ebener Strasse, es ist windstill. Für den Luftwiderstand gilt \(F_L = \frac{1}{2} \cdot c_w \cdot A \cdot \rho_L \cdot v^2\) mit \(c_w = 0.23\), \(A = 2.2\;\text{m}^2\) und \(\rho_L = 1.2\;\text{kg/m}^3\). '
          r'Die Rollreibungskraft ist \(F_R = \mu_{\text{R}} \cdot F_N\) mit \(\mu_{\text{R}} = 0.012\).',
  werte=dict(m='1800*kg', c_w='0.23', A='2.2*m**2', rho_L='1.2*kg/m**3', mu_R='0.012', F_N='1800*kg*g', F_G='1800*kg*g', F_R='0.012*1800*kg*g', k='0.3036*kg/m'), teile=[
  t(r'Welche Antriebskraft braucht das Auto bei konstant \(50\;\text{km/h}\)?', r'\(F_A \approx 270\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Bei konstanter Geschwindigkeit gleicht der Antrieb Luftwiderstand und Rollreibung aus.</p>\[ F_A = F_L + F_R \]\[ F_R = \mu_{\text{R}} \cdot m \cdot g \]\[ F_R = 0.012 \cdot 1800\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 212\;\text{N} \]<p>Für den Luftwiderstand sind die festen Werte zu \(k\) zusammengefasst:</p>'
    r'\[ F_L = k \cdot v^2 \]\[ k = \frac{1}{2} \cdot 0.23 \cdot 2.2\;\text{m}^2 \cdot 1.2\;\text{kg/m}^3 \]\[ k = 0.3036\;\text{kg/m} \]\[ v = 50\;\text{km/h} = \frac{50 \cdot 1000\;\text{m}}{3600\;\text{s}} \approx 13.89\;\text{m/s} \]\[ F_L = 0.3036\;\text{kg/m} \cdot (13.89\;\text{m/s})^2 \approx 59\;\text{N} \]\[ F_A = 58.6\;\text{N} + 211.9\;\text{N} \approx 270\;\text{N} \]'
    r'<p>In der Stadt bremst vor allem die Rollreibung.</p>', '0.5*0.23*(2.2*m**2)*(1.2*kg/m**3)*(50*km/h)**2 + 0.012*1800*kg*g',
    werte=dict(v='50*km/h', F_L='0.3036*kg/m*(50*km/h)**2', F_A='0.3036*kg/m*(50*km/h)**2 + 0.012*1800*kg*g'), figur_loesung=waagrecht(1800, {'F_A': 0.3036 * (50 / 3.6) ** 2 + 0.012 * 1800 * G}, {'F_L': 0.3036 * (50 / 3.6) ** 2, 'F_R': 0.012 * 1800 * G}, 0.2)),
  t(r'Und bei konstant \(120\;\text{km/h}\)? Um welchen Faktor ist die Antriebskraft grösser als bei a)?', r'\(F_A \approx 549\;\text{N}\), rund doppelt so gross',
    r'<p><strong>Ansatz:</strong> wie bei a). Die Rollreibung bleibt gleich, nur der Luftwiderstand wächst.</p>\[ v = 120\;\text{km/h} = \frac{120 \cdot 1000\;\text{m}}{3600\;\text{s}} \approx 33.33\;\text{m/s} \]\[ F_L = 0.3036\;\text{kg/m} \cdot (33.33\;\text{m/s})^2 \approx 337\;\text{N} \]\[ F_A = 337\;\text{N} + 212\;\text{N} = 549\;\text{N} \]'
    r'<p>Vergleich:</p>\[ \frac{549\;\text{N}}{270\;\text{N}} \approx 2.0 \]<p>Die Geschwindigkeit ist \(2.4\)-mal so gross, der Luftwiderstand fast sechsmal. Für dieselbe Strecke braucht das Auto auf der Autobahn deshalb deutlich mehr Energie, die Reichweite sinkt.</p>',
    '0.5*0.23*(2.2*m**2)*(1.2*kg/m**3)*(120*km/h)**2 + 0.012*1800*kg*g', werte=dict(v='120*km/h', F_L='0.3036*kg/m*(120*km/h)**2', F_A='0.3036*kg/m*(120*km/h)**2 + 0.012*1800*kg*g'),
    figur_loesung=waagrecht(1800, {'F_A': 0.3036 * (120 / 3.6) ** 2 + 0.012 * 1800 * G}, {'F_L': 0.3036 * (120 / 3.6) ** 2, 'F_R': 0.012 * 1800 * G}, 0.2)),
  t(r'Ab welchem Tempo ist der Luftwiderstand grösser als die Rollreibung?', r'ab \(v \approx 26.4\;\text{m/s}\) (rund \(95\;\text{km/h}\))',
    r'<p>Die Kräfte sind dieselben wie bei a), gesucht ist das Tempo, bei dem \(F_L\) und \(F_R\) gleich gross sind.</p><p><strong>Ansatz:</strong> beide Kräfte gleichsetzen.</p>\[ k \cdot v^2 = F_R \]\[ v = \sqrt{\frac{F_R}{k}} \]\[ v = \sqrt{\frac{212\;\text{N}}{0.3036\;\text{kg/m}}} \approx 26.4\;\text{m/s} \]\[ v = 26.4 \cdot 3.6\;\text{km/h} \approx 95\;\text{km/h} \]'
    r'<p>Bei einem weniger windschnittigen Auto liegt diese Grenze tiefer.</p>', '(grenztempo(0.012*1800*kg*g, 0.5*0.23*(2.2*m**2)*(1.2*kg/m**3), 1800*kg), None)', werte=dict(v='(0.012*1800*kg*g/(0.3036*kg/m))**0.5')),
 ]),

 dict(id='w4', abschnitt='', kompetenz='4.2-2, 4.4-3', stufe='anwendung', niveau='mittel', titel='Maschine auf dem Lastwagen', quelle='Stahl auf Holz', figur=f_ladung(),
  auftrag=r'Eine Maschine mit einem Fuss aus Stahl (\(600\;\text{kg}\)) steht auf der hölzernen Ladefläche eines Lastwagens. Die Strasse ist eben. Für Stahl auf Holz gilt \(\mu_{\text{H}} = 0.50\) und \(\mu_{\text{G}} = 0.40\).',
  werte=dict(m='600*kg', F_G='600*kg*g', F_N='600*kg*g', mu_H='0.50', mu_G='0.40'), teile=[
  t(r'Die Maschine ist nicht gesichert. Wie stark darf der Lastwagen höchstens bremsen, ohne dass sie rutscht? Ändert sich die Antwort bei einer schwereren Maschine?', r'mit höchstens \(a \approx 4.91\;\text{m/s}^2\); nein, die Masse kürzt sich weg.',
    r'<p><strong>Ansatz:</strong> Rutscht die Maschine nicht, wird sie gleich stark verzögert wie der Lastwagen. Die Kraft dafür liefert allein die Haftreibung.</p>\[ F_{\text{H,max}} = m \cdot a \]\[ \mu_{\text{H}} \cdot m \cdot g = m \cdot a \]\[ a = \mu_{\text{H}} \cdot g \]\[ a = 0.50 \cdot 9.81\;\text{m/s}^2 \approx 4.91\;\text{m/s}^2 \]'
    r'<p>Bei einer Vollbremsung auf trockener Strasse wird diese Verzögerung überschritten. Ein grosses Gewicht hält die Ladung also nicht von selbst fest.</p>', '0.50*600*kg*g/(600*kg)', werte=dict(F_Hmax='0.5*600*kg*g', F_R='0.5*600*kg*g', a='0.5*g'), figur_loesung=waagrecht(600, {}, {'F_R': 0.5 * 600 * G}, 0.02)),
  t(r'Nach den anerkannten Regeln der Technik muss eine Ladung nach vorne so gesichert sein, dass sie auch bei einer Verzögerung von \(0.80 \cdot g\) nicht rutscht. Gerechnet wird vorsichtig mit der Gleitreibung. Welche Kraft muss die Sicherung nach hinten aufbringen?', r'\(F \approx 2.35\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Reibung und Sicherung verzögern die Maschine gemeinsam.</p>\[ F + F_R = m \cdot a \]\[ F = m \cdot a - \mu_{\text{G}} \cdot m \cdot g \]\[ F = 0.80 \cdot m \cdot g - 0.40 \cdot m \cdot g \]\[ F = 0.40 \cdot 600\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 2.35\;\text{kN} \]'
    r'<p>Das entspricht der Gewichtskraft von rund \(240\;\text{kg}\). Ein Keil oder ein dünnes Seil genügt dafür nicht, es braucht Zurrgurte oder eine Ladung, die an der Stirnwand ansteht.</p>',
    '0.80*600*kg*g - 0.40*600*kg*g', werte=dict(a='0.80*g', F_R='0.4*600*kg*g', F='0.4*600*kg*g'), figur_loesung=waagrecht(600, {}, {'F_R': 0.4 * 600 * G, 'F': 0.4 * 600 * G}, 0.022)),
 ]),

 dict(id='w5', abschnitt='', kompetenz='4.2-2, 4.4-3', stufe='anwendung', niveau='mittel', titel='Absperrung auf dem Pflaster', quelle='Reifen auf Kleinpflaster', figur=f_pflasterstrasse(),
  auftrag=r'Auf einer ebenen Strasse mit Kleinpflaster taucht \(40\;\text{m}\) vor einem Auto eine Absperrung auf. Die Fahrerin reagiert nach \(1.0\;\text{s}\) und bremst dann so stark wie möglich, ohne dass die Räder blockieren. Für Reifen auf Kleinpflaster gilt trocken \(\mu_{\text{H}} = 0.55\) und nass \(\mu_{\text{H}} = 0.30\).',
  werte=dict(m='1300*kg', t='1.0*s', F_G='1300*kg*g', F_N='1300*kg*g'), probe=['m'], teile=[
  t(r'Reicht der Weg bei \(50\;\text{km/h}\), wenn die Strasse trocken ist?', r'ja; der Anhalteweg beträgt rund \(31.8\;\text{m}\).',
    r'<p><strong>Ansatz:</strong> Anhalteweg gleich Reaktionsweg plus Bremsweg. Die grösste Verzögerung folgt aus der grössten Haftreibungskraft, die Masse kürzt sich weg.</p>\[ v_0 = 50\;\text{km/h} = \frac{50 \cdot 1000\;\text{m}}{3600\;\text{s}} \approx 13.9\;\text{m/s} \]\[ \mu_{\text{H}} \cdot m \cdot g = m \cdot a \]\[ a = 0.55 \cdot 9.81\;\text{m/s}^2 \approx 5.40\;\text{m/s}^2 \]'
    r'\[ s = v_0 \cdot t + \frac{v_0^2}{2 \cdot a} \]\[ s = 13.9\;\text{m} + 17.9\;\text{m} \approx 31.8\;\text{m} \]<p>Es bleiben gut \(8\;\text{m}\) Reserve.</p>',
    '(50*km/h*(1.0*s) + bremsweg(0.55*1300*kg*g, 1300*kg, 50*km/h), 50*km/h*(1.0*s) + bremsweg(0.55*1300*kg*g, 1300*kg, 50*km/h) < 40*m)', werte=dict(mu_H='0.55', v_0='50*km/h', a='0.55*g', F_R='0.55*1300*kg*g', s='50*km/h*(1*s) + (50*km/h)**2/(2*0.55*g)'), figur_loesung=waagrecht(1300, {}, {'F_R': 0.55 * 1300 * G}, 0.0095)),
  t(r'Reicht er bei \(50\;\text{km/h}\) auch, wenn die Strasse nass ist? Falls nicht: Wie schnell wäre das Auto bei der Absperrung?', r'nein; es hätte dort noch rund \(6.26\;\text{m/s}\) (etwa \(23\;\text{km/h}\)).',
    r'<p>Die Kräfte sind dieselben wie bei a), die Reibungskraft ist kleiner.</p><p><strong>Ansatz:</strong> Zuerst die Verzögerung und der Bremsweg, dann das Tempo nach der Strecke, die zum Bremsen bleibt.</p>\[ a = 0.30 \cdot 9.81\;\text{m/s}^2 \approx 2.94\;\text{m/s}^2 \]\[ s_B = \frac{(13.89\;\text{m/s})^2}{2 \cdot 2.943\;\text{m/s}^2} \approx 32.8\;\text{m} \]'
    r'<p>Zum Bremsen bleiben nach dem Reaktionsweg nur \(26.1\;\text{m}\), das reicht nicht. Solange das Auto bremst, gilt:</p>\[ v^2 = v_0^2 - 2 \cdot a \cdot s \]\[ v = \sqrt{v_0^2 - 2 \cdot a \cdot s} \]\[ \sqrt{(13.89\;\text{m/s})^2 - 2 \cdot 2.943\;\text{m/s}^2 \cdot 26.1\;\text{m}} \]\[ v \approx 6.26\;\text{m/s} \]',
    '(resttempo(0.30*1300*kg*g, 1300*kg, 50*km/h, 40*m - 50*km/h*(1.0*s)), None)', werte=dict(mu_H='0.30', v_0='50*km/h', a='0.30*g', F_R='0.3*1300*kg*g', s='40*m - 50*km/h*(1*s)', s_B='(50*km/h)**2/(2*0.3*g)', v='((50*km/h)**2 - 2*0.3*g*(40*m - 50*km/h*(1*s)))**0.5')),
  t(r'Genügt \(30\;\text{km/h}\) bei nasser Strasse?', r'ja; der Anhalteweg beträgt rund \(20.1\;\text{m}\).',
    r'<p>Die Kräfte sind dieselben wie bei b).</p><p><strong>Ansatz:</strong> Anhalteweg wie bei a).</p>\[ v_0 = 30\;\text{km/h} = \frac{30 \cdot 1000\;\text{m}}{3600\;\text{s}} \approx 8.33\;\text{m/s} \]\[ s = v_0 \cdot t + \frac{v_0^2}{2 \cdot a} \]\[ s = 8.33\;\text{m} + 11.8\;\text{m} \approx 20.1\;\text{m} \]'
    r'<p>Das ist weniger als die Hälfte des Anhaltewegs bei \(50\;\text{km/h}\) auf nasser Strasse. Bei Nässe bringt langsameres Fahren also besonders viel.</p>',
    '(30*km/h*(1.0*s) + bremsweg(0.30*1300*kg*g, 1300*kg, 30*km/h), 30*km/h*(1.0*s) + bremsweg(0.30*1300*kg*g, 1300*kg, 30*km/h) < 40*m)', werte=dict(mu_H='0.30', v_0='30*km/h', a='0.30*g', F_R='0.3*1300*kg*g', s='30*km/h*(1*s) + (30*km/h)**2/(2*0.3*g)')),
 ]),

 dict(id='w6', abschnitt='', kompetenz='4.2-2, 4.4-3, 4.4-4', stufe='anwendung', niveau='anspruchsvoll', titel='Mit Anhänger auf der Baupiste', quelle='Reifen auf gewalztem Schotter', beleg=r'Haftreibungszahl Reifen auf gewalztem Schotter (nass) und Rollreibungszahl: Richtwerte', figur=f_baupiste(),
  auftrag=r'Ein Transporter mit Allradantrieb (\(3500\;\text{kg}\)) steht mit einem Anhänger (\(2500\;\text{kg}\)) auf einer Piste mit \(15\;\%\) Steigung und soll bergauf anfahren. Es hat geregnet: Für Reifen auf gewalztem Schotter gilt nass \(\mu_{\text{H}} = 0.50\). Die Rollreibungszahl ist für alle Räder \(\mu_{\text{R}} = 0.020\). Der Anhänger hat keinen Antrieb. '
          r'Nimm an, dass die Kupplung nur parallel zur Piste zieht. Der Luftwiderstand ist vernachlässigbar.', werte=dict(alpha='arctan(0.15)', mu_H='0.50', mu_R='0.020'), teile=[
  t(r'Welche Antriebskraft braucht es, um mit konstanter Geschwindigkeit hinaufzufahren?', r'\(F_A \approx 9.90\;\text{kN}\)',
    r'<p>Die Skizze zeigt Transporter und Anhänger als einen Körper. Die Kräfte senkrecht zur Piste sind verkürzt gezeichnet.</p><p><strong>Ansatz:</strong> Der Antrieb gleicht Hangabtriebskraft und Rollreibung des ganzen Zugs aus.</p>\[ \alpha = \arctan(0.15) \approx 8.53° \]\[ m = 3500\;\text{kg} + 2500\;\text{kg} = 6000\;\text{kg} \]\[ F_H = m \cdot g \cdot \sin\alpha \]'
    r'\[ F_H = 6000\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \sin 8.53° \]\[ F_H \approx 8731\;\text{N} \]\[ F_R = \mu_{\text{R}} \cdot m \cdot g \cdot \cos\alpha \]\[ F_R = 0.020 \cdot 6000\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \cos 8.53° \]\[ F_R \approx 1164\;\text{N} \]\[ F_A = F_H + F_R \]\[ F_A = 8731\;\text{N} + 1164\;\text{N} \approx 9.90\;\text{kN} \]',
    '(3500*kg + 2500*kg)*g*(0.15/(1 + 0.15**2)**0.5 + 0.020/(1 + 0.15**2)**0.5)', werte=dict(m='6000*kg', F_H='6000*kg*g*sin(arctan(0.15))', F_N='6000*kg*g*cos(arctan(0.15))', F_R='0.02*6000*kg*g*cos(arctan(0.15))', F_A='6000*kg*g*(sin(arctan(0.15)) + 0.02*cos(arctan(0.15)))'),
    figur_loesung=hang(6000, math.degrees(math.atan(0.15)), {'F_A': 6000 * G * 1.0 * (0.15 + 0.02) / 1.0225 ** 0.5, 'F_R': -6000 * G * 0.02 / 1.0225 ** 0.5}, 0.009, koerper=(96, 62), fuell='#d5dbe2', verkuerzt=True)),
  t(r'Der Motor ist stark genug. Mit welcher Beschleunigung kann der Zug höchstens anfahren, ohne dass die Räder durchdrehen?', r'\(a \approx 1.18\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Die grösste Antriebskraft ist die grösste Haftreibungskraft. Nur die Räder des Transporters treiben an, darum zählt nur seine Normalkraft. Beschleunigt wird der ganze Zug.</p>\[ F_{\text{H,max}} = \mu_{\text{H}} \cdot 3500\;\text{kg} \cdot g \cdot \cos\alpha \]\[ F_{\text{H,max}} = 0.50 \cdot 3500\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \cos 8.53° \]\[ F_{\text{H,max}} \approx 17.0\;\text{kN} \]'
    r'<p>Hangabtriebskraft und Rollreibung sind aus Teil a) bekannt:</p>\[ F_A - F_H - F_R = m \cdot a \]\[ a = \frac{F_A - F_H - F_R}{m} \]\[ a = \frac{16\,978\;\text{N} - 9895\;\text{N}}{6000\;\text{kg}} \approx 1.18\;\text{m/s}^2 \]',
    '(0.50*3500*kg*g*cos(arctan(0.15)) - (3500*kg + 2500*kg)*g*(sin(arctan(0.15)) + 0.020*cos(arctan(0.15))))/(3500*kg + 2500*kg)',
    werte=dict(m='6000*kg', F_Hmax='0.5*3500*kg*g*cos(arctan(0.15))', F_A='0.5*3500*kg*g*cos(arctan(0.15))', F_H='6000*kg*g*sin(arctan(0.15))', F_N='6000*kg*g*cos(arctan(0.15))', F_R='0.02*6000*kg*g*cos(arctan(0.15))', a='(0.5*3500*g*cos(arctan(0.15)) - 6000*g*(sin(arctan(0.15)) + 0.02*cos(arctan(0.15))))/6000'),
    figur_loesung=hang(6000, math.degrees(math.atan(0.15)), {'F_A': 0.5 * 3500 * G / 1.0225 ** 0.5, 'F_R': -6000 * G * 0.02 / 1.0225 ** 0.5}, 0.0075, koerper=(96, 62), fuell='#d5dbe2', verkuerzt=True)),
  t(r'Wie schwer darf ein Anhänger höchstens sein, damit der Transporter mit ihm auf dieser Piste überhaupt anfahren kann?', r'rund \(6.79\;\text{t}\)',
    r'<p>Die Kräfte sind dieselben wie bei a), jetzt ist \(F_A\) der Höchstwert aus Teil b).</p><p><strong>Ansatz:</strong> Im Grenzfall ist die Beschleunigung null. Mit \(m\) ist die Masse des ganzen Zugs gemeint.</p>\[ F_A = m \cdot g \cdot \sin\alpha + \mu_{\text{R}} \cdot m \cdot g \cdot \cos\alpha \]\[ m = \frac{F_A}{g \cdot (\sin\alpha + \mu_{\text{R}} \cdot \cos\alpha)} \]'
    r'\[ \sin 8.53° + 0.020 \cdot \cos 8.53° \approx 0.1681 \]\[ m = \frac{16\,978\;\text{N}}{9.81\;\text{m/s}^2 \cdot 0.1681} \]\[ m \approx 10.3\;\text{t} \]<p>Davon gehören \(3.5\;\text{t}\) zum Transporter. Mit dem ungerundeten Wert bleiben für den Anhänger rund \(6.79\;\text{t}\).</p>'
    r'<p>So viel ist hier nur von der Haftung her möglich. Zulässig ist, was im Fahrzeugausweis als Anhängelast steht, und auf einer schlammigen Stelle reicht die Haftung rasch nicht mehr.</p>',
    'grenzlast(0.50*3500*kg, 0.15, 0.020) - 3500*kg', werte=dict(m='0.5*3500*kg/(0.15 + 0.02)', F_A='0.5*3500*kg*g*cos(arctan(0.15))')),
 ]),

 dict(id='w7', abschnitt='', kompetenz='4.2-2, 4.4-3', stufe='anwendung', niveau='anspruchsvoll', titel='Haarnadelkurve am Pass', quelle='Reifen auf Kopfsteinpflaster', figur=f_passkurve(),
  auftrag=r'Eine alte Passstrasse mit Kopfsteinpflaster hat \(8\;\%\) Gefälle und führt in eine Haarnadelkurve, die selbst eben ist (Radius \(12\;\text{m}\)). \(45\;\text{m}\) vor der Kurve steht ein Schild. Es regnet: Für Reifen auf Kopfsteinpflaster gilt nass \(\mu_{\text{H}} = 0.40\). Der Luftwiderstand ist vernachlässigbar.',
  werte=dict(m='1300*kg', r='12*m', mu_H='0.40', alpha='arctan(0.08)', F_G='1300*kg*g'), probe=['m'], teile=[
  t(r'Wie schnell darf ein Auto in der Kurve höchstens sein, damit es nicht rutscht?', r'\(v \approx 6.86\;\text{m/s}\) (rund \(25\;\text{km/h}\))',
    r'<p><strong>Ansatz:</strong> Die Haftreibung liefert die Zentripetalkraft. Beim grössten Tempo hat sie ihren Höchstwert erreicht.</p>\[ \mu_{\text{H}} \cdot m \cdot g = \frac{m \cdot v^2}{r} \]\[ v = \sqrt{\mu_{\text{H}} \cdot g \cdot r} \]\[ v = \sqrt{0.40 \cdot 9.81\;\text{m/s}^2 \cdot 12\;\text{m}} \approx 6.86\;\text{m/s} \]\[ v = 6.86 \cdot 3.6\;\text{km/h} \approx 25\;\text{km/h} \]',
    '((0.40*g*12*m)**0.5, None)', werte=dict(v='(0.4*g*12*m)**0.5', F_R='0.4*1300*kg*g', F_N='1300*kg*g'), figur_loesung=waagrecht(1300, {}, {'F_R': 0.4 * 1300 * G}, 0.0115, 'von hinten gesehen', kurz=(), koerper=(76, 50), fuell='#d5dbe2')),
  t(r'Ein Auto kommt mit \(50\;\text{km/h}\) und bremst auf dem geraden Stück so stark wie möglich auf das Tempo aus Teil a). Wie lang ist die Bremsstrecke?', r'\(s \approx 23.3\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Bergab wirkt die Hangabtriebskraft gegen die Bremse. Zuerst die Verzögerung, dann die Strecke.</p>\[ \alpha = \arctan(0.08) \approx 4.57° \]\[ \mu_{\text{H}} \cdot m \cdot g \cdot \cos\alpha - m \cdot g \cdot \sin\alpha = m \cdot a \]\[ a = g \cdot (\mu_{\text{H}} \cdot \cos\alpha - \sin\alpha) \]\[ 0.40 \cdot \cos 4.57° - \sin 4.57° \approx 0.319 \]\[ a = 9.81\;\text{m/s}^2 \cdot 0.319 \approx 3.13\;\text{m/s}^2 \]'
    r'\[ v_0 = 50\;\text{km/h} = \frac{50 \cdot 1000\;\text{m}}{3600\;\text{s}} \approx 13.9\;\text{m/s} \]\[ v_0^2 - v^2 = 2 \cdot a \cdot s \]\[ s = \frac{v_0^2 - v^2}{2 \cdot a} \]\[ s = \frac{(13.89\;\text{m/s})^2 - (6.86\;\text{m/s})^2}{2 \cdot 3.13\;\text{m/s}^2} \approx 23.3\;\text{m} \]',
    'bremsstrecke(1300*kg*g*(0.40 - 0.08)/(1 + 0.08**2)**0.5, 1300*kg, 50*km/h, (0.40*g*12*m)**0.5)', werte=dict(v='(0.4*g*12*m)**0.5', v_0='50*km/h', a='g*(0.4*cos(arctan(0.08)) - sin(arctan(0.08)))', F_R='0.4*1300*kg*g*cos(arctan(0.08))', F_N='1300*kg*g*cos(arctan(0.08))', F_H='1300*kg*g*sin(arctan(0.08))', s='((50*km/h)**2 - 0.4*g*12*m)/(2*g*(0.4*cos(arctan(0.08)) - sin(arctan(0.08))))'),
    figur_loesung=hang(1300, math.degrees(math.atan(0.08)), {'F_R': 0.4 * 1300 * G / 1.0064 ** 0.5}, 0.0095, koerper=(74, 34), fuell='#d5dbe2')),
  t(r'Wer das Schild erreicht, reagiert nach \(1.0\;\text{s}\) und bremst dann so stark wie möglich. Genügt das bei \(50\;\text{km/h}\)? Und bei \(60\;\text{km/h}\)?', r'bei \(50\;\text{km/h}\) ja (rund \(37.2\;\text{m}\)), bei \(60\;\text{km/h}\) nein (rund \(53.5\;\text{m}\))',
    r'<p>Die Kräfte sind dieselben wie bei b).</p><p><strong>Ansatz:</strong> Reaktionsweg plus Bremsstrecke, verglichen mit \(45\;\text{m}\). Die Strecken heissen \(s_1\) und \(s_2\).</p>\[ s_1 = 13.9\;\text{m} + 23.3\;\text{m} = 37.2\;\text{m} \]<p>Bei \(60\;\text{km/h}\), also \(16.7\;\text{m/s}\), ist die Bremsstrecke länger:</p>'
    r'\[ \frac{(16.67\;\text{m/s})^2 - (6.86\;\text{m/s})^2}{2 \cdot 3.13\;\text{m/s}^2} \approx 36.9\;\text{m} \]\[ s_2 = 16.67\;\text{m} + 36.86\;\text{m} \approx 53.5\;\text{m} \]<p>Auch bei \(50\;\text{km/h}\) ist die Reserve klein, denn gerechnet ist mit bester Reaktion und voller Haftung. Das Schild steht für Regenwetter zu nahe an der Kurve, wenn viele schneller fahren.</p>',
    '(None, 50*km/h*(1.0*s) + bremsstrecke(1300*kg*g*(0.40 - 0.08)/(1 + 0.08**2)**0.5, 1300*kg, 50*km/h, (0.40*g*12*m)**0.5), None, 60*km/h*(1.0*s) + bremsstrecke(1300*kg*g*(0.40 - 0.08)/(1 + 0.08**2)**0.5, 1300*kg, 60*km/h, (0.40*g*12*m)**0.5))',
    werte=dict(s_1='50*km/h*(1*s) + ((50*km/h)**2 - 0.4*g*12*m)/(2*g*(0.4*cos(arctan(0.08)) - sin(arctan(0.08))))', s_2='60*km/h*(1*s) + ((60*km/h)**2 - 0.4*g*12*m)/(2*g*(0.4*cos(arctan(0.08)) - sin(arctan(0.08))))')),
 ]),

 dict(id='w8', abschnitt='', kompetenz='4.2-2, 4.4-3', stufe='anwendung', niveau='anspruchsvoll', titel='Palette im Hochregal', quelle='Holz auf Holz', figur=f_hochregal(),
  auftrag=r'In einem Lager bringt ein Bediengerät Paletten an ihren Platz im Hochregal. Hubtisch, Palette und Kiste haben zusammen \(450\;\text{kg}\) und hängen an einem Seil. Die Holzkiste steht frei auf der Holzpalette, es gilt \(\mu_{\text{H}} = 0.50\). Reibung am Mast und Masse des Seils sind vernachlässigbar.', probe=['m'], teile=[
  t(r'Der Hubtisch wird in \(6.0\;\text{s}\) um \(8.0\;\text{m}\) gehoben, in der ersten Hälfte gleichmässig schneller, in der zweiten gleichmässig langsamer. Wie gross ist die Seilkraft in den beiden Hälften?', r'\(4.81\;\text{kN}\), dann \(4.01\;\text{kN}\)',
    r'<p>Die Beträge von Beschleunigung und Verzögerung sind gleich.</p><p><strong>Ansatz:</strong> In der ersten Hälfte legt der Hubtisch \(4.0\;\text{m}\) in \(3.0\;\text{s}\) aus der Ruhe zurück.</p>\[ a = \frac{2 \cdot s}{t^2} \]\[ a = \frac{2 \cdot 4.0\;\text{m}}{(3.0\;\text{s})^2} \approx 0.889\;\text{m/s}^2 \]<p>Schneller nach oben, die Gesamtkraft zeigt nach oben:</p>\[ F_S = m \cdot (g + a) \]\[ F_S = 450\;\text{kg} \cdot (9.81\;\text{m/s}^2 + 0.889\;\text{m/s}^2) \]\[ F_S \approx 4.81\;\text{kN} \]'
    r'<p>Langsamer nach oben, die Gesamtkraft zeigt nach unten:</p>\[ 450\;\text{kg} \cdot (9.81\;\text{m/s}^2 - 0.889\;\text{m/s}^2) \approx 4.01\;\text{kN} \]',
    '(450*kg*(g + 2*(8.0*m/2)/(6.0*s/2)**2), 450*kg*(g - 2*(8.0*m/2)/(6.0*s/2)**2))', werte=dict(m='450*kg', s='4.0*m', t='3.0*s', a='8*m/(9*s**2)', F_S='450*kg*(g + 8*m/(9*s**2))'),
    figur_loesung=gleich([senkrecht(450, 'F_S', 8 / 9, 0.021, 'erste Hälfte'), senkrecht(450, 'F_S', -8 / 9, 0.021, 'zweite Hälfte')])),
  t(r'Danach fährt das ganze Gerät waagrecht dem Regal entlang. Mit welcher Beschleunigung darf es höchstens anfahren, ohne dass die Kiste auf der Palette rutscht?', r'\(a \approx 4.91\;\text{m/s}^2\)',
    r'<p>Die Skizze zeigt nur die Kiste.</p><p><strong>Ansatz:</strong> Die Kiste wird allein durch die Haftreibung beschleunigt. Ihre Masse kürzt sich weg.</p>\[ \mu_{\text{H}} \cdot m \cdot g = m \cdot a \]\[ a = \mu_{\text{H}} \cdot g \]\[ a = 0.50 \cdot 9.81\;\text{m/s}^2 \approx 4.91\;\text{m/s}^2 \]',
    '0.50*g', werte=dict(mu_H='0.50', m='120*kg', a='0.5*g', F_R='0.5*120*kg*g'), figur_loesung=waagrecht(120, {'F_R': 0.5 * 120 * G}, {}, 0.11, fuell=HOLZ)),
  t(r'Zur Sicherheit wird das Gerät höchstens halb so stark beschleunigt und gebremst wie bei b) berechnet, und es fährt höchstens mit \(4.0\;\text{m/s}\). Wie lange braucht es mindestens für \(30\;\text{m}\)?', r'\(t \approx 9.13\;\text{s}\)',
    r'<p>Die Kräfte sind dieselben wie bei b), nur halb so gross.</p><p><strong>Ansatz:</strong> drei Phasen: anfahren, mit \(4.0\;\text{m/s}\) fahren, bremsen. Anfahren und Bremsen dauern gleich lange und sind gleich lang.</p>\[ a = \frac{4.905\;\text{m/s}^2}{2} \approx 2.45\;\text{m/s}^2 \]\[ t_1 = \frac{v}{a} \]\[ t_1 = \frac{4.0\;\text{m/s}}{2.4525\;\text{m/s}^2} \approx 1.63\;\text{s} \]'
    r'\[ s_1 = \frac{1}{2} \cdot v \cdot t_1 \]\[ s_1 = \frac{1}{2} \cdot 4.0\;\text{m/s} \cdot 1.63\;\text{s} \approx 3.26\;\text{m} \]<p>Mit konstanter Geschwindigkeit fährt das Gerät den Rest:</p>\[ s_2 = 30\;\text{m} - 2 \cdot 3.26\;\text{m} \approx 23.5\;\text{m} \]\[ t_2 = \frac{s_2}{v} \]\[ t_2 = \frac{23.48\;\text{m}}{4.0\;\text{m/s}} \approx 5.87\;\text{s} \]\[ t = 2 \cdot t_1 + t_2 \]\[ t = 2 \cdot 1.63\;\text{s} + 5.87\;\text{s} \approx 9.13\;\text{s} \]'
    r'<p>Heben und Fahren zusammen dauern so gut \(15\;\text{s}\). Fährt und hebt das Gerät gleichzeitig, sind es nur die \(9.13\;\text{s}\).</p>',
    'fahrzeit(30*m, 0.50*g/2, 4.0*m/s)', werte=dict(v='4.0*m/s', a='g/4', t_1='4*m/s/(g/4)', s_1='8*m*m/(s*s)/(g/4)', s_2='30*m - 16*m*m/(s*s)/(g/4)', t_2='(30*m - 16*m*m/(s*s)/(g/4))/(4*m/s)', t='30*m/(4*m/s) + 4*m/s/(g/4)')),
 ]),

 # ══ Zusatz: über die einfachen Fälle des Lehrplans hinaus ════════════════════════════════════════
 dict(id='z1', abschnitt='', kompetenz='4.2-2, 4.4-4', stufe='zusatz', titel='Zwei Loren am Rebberg', figur=f_loren(),
  auftrag=r'In einem Rebberg mit \(22°\) Neigung sind zwei Loren durch ein Seil verbunden, das oben über eine Rolle läuft. Die volle Lore 1 (\(1200\;\text{kg}\)) fährt hinunter und zieht die leere Lore 2 (\(650\;\text{kg}\)) hinauf. Der Fahrwiderstand beträgt je \(300\;\text{N}\). Die Massen von Seil und Rolle sind vernachlässigbar, gebremst wird nicht.',
  werte=dict(m_1='1200*kg', m_2='650*kg', alpha='22*grad', F_R='300*N', a='(550*kg*g*sin(22*grad) - 600*N)/(1850*kg)', F_S='650*kg*g*sin(22*grad) + 300*N + 650*kg*(550*kg*g*sin(22*grad) - 600*N)/(1850*kg)'), teile=[
  t(r'Mit welcher Beschleunigung setzen sich die Loren in Bewegung?', r'\(a \approx 0.768\;\text{m/s}^2\)',
    r'<p>Statt \(F_G\) zeigen die Skizzen nur ihre zwei Komponenten. Die Kräfte senkrecht zum Hang sind verkürzt gezeichnet.</p><p><strong>Ansatz:</strong> Beide Loren haben dieselbe Beschleunigung. Das Grundgesetz gilt für jede einzeln, positiv in ihrer Bewegungsrichtung.</p>'
    r'<p>Lore 1, hangabwärts:</p>\[ m_1 \cdot g \cdot \sin\alpha - F_S - F_R = m_1 \cdot a \]<p>Lore 2, hangaufwärts:</p>\[ F_S - m_2 \cdot g \cdot \sin\alpha - F_R = m_2 \cdot a \]<p>Beide Gleichungen addiert, die Seilkraft fällt weg:</p>'
    r'\[ (m_1 - m_2) \cdot g \cdot \sin\alpha - 2 \cdot F_R = (m_1 + m_2) \cdot a \]\[ a = \frac{(m_1 - m_2) \cdot g \cdot \sin\alpha - 2 \cdot F_R}{m_1 + m_2} \]\[ a = \frac{550\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \sin 22° - 600\;\text{N}}{1850\;\text{kg}} \]\[ a \approx 0.768\;\text{m/s}^2 \]'
    r'<p>Schon nach \(40\;\text{m}\) wären die Loren fast \(8\;\text{m/s}\) schnell. Ohne Bremse geht es nicht.</p>',
    '((1200*kg - 650*kg)*g*sin(22*grad) - 2*300*N)/(1200*kg + 650*kg)', figur_loesung=gleich([hang(1200, 22, {'F_S': LOREN_S, 'F_R': 300}, 0.026, 'Lore 1, fährt hinunter', koerper=(66, 58), verkuerzt=True), hang(650, 22, {'F_S': LOREN_S, 'F_R': -300}, 0.026, 'Lore 2, fährt hinauf', koerper=(66, 58), verkuerzt=True)])),
  t(r'Wie gross ist die Seilkraft?', r'\(F_S \approx 3.19\;\text{kN}\)',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Gleichung von Lore 2, nach der Seilkraft umgestellt.</p>\[ F_S = m_2 \cdot g \cdot \sin\alpha + m_2 \cdot a + F_R \]\[ m_2 \cdot g \cdot \sin\alpha \approx 2389\;\text{N} \]\[ m_2 \cdot a \approx 499\;\text{N} \]\[ F_S = 2389\;\text{N} + 499\;\text{N} + 300\;\text{N} \]\[ F_S \approx 3.19\;\text{kN} \]'
    r'<p>Kontrolle mit Lore 1:</p>\[ m_1 \cdot g \cdot \sin\alpha \approx 4410\;\text{N} \]\[ m_1 \cdot a \approx 922\;\text{N} \]\[ 4410\;\text{N} - 922\;\text{N} - 300\;\text{N} \approx 3.19\;\text{kN} \]',
    '1200*kg*g*sin(22*grad) - 300*N - 1200*kg*((1200*kg - 650*kg)*g*sin(22*grad) - 2*300*N)/(1200*kg + 650*kg)'),
 ]),

 dict(id='z2', abschnitt='', kompetenz='4.2-2, 4.4-4', stufe='zusatz', titel='Spielzeugauto im Looping', figur=f_looping(),
  auftrag=r'Ein Spielzeugauto (\(40\;\text{g}\)) fährt auf der Innenseite einer Bahn durch einen Looping. Sein Schwerpunkt bewegt sich auf einem Kreis mit \(15\;\text{cm}\) Radius. Betrachte den höchsten Punkt.',
  werte=dict(m='40*gramm', r='15*cm', F_G='40*gramm*g'), teile=[
  t(r'Wie schnell muss das Auto oben mindestens sein, damit es nicht herunterfällt? Gilt das auch für ein schwereres Auto?', r'\(v \approx 1.21\;\text{m/s}\); ja, die Masse kürzt sich weg.',
    r'<p><strong>Ansatz:</strong> Der Mittelpunkt liegt unten, positiv ist nach unten. Im Grenzfall drückt die Bahn gerade nicht mehr auf das Auto, die Gewichtskraft allein ist die Zentripetalkraft.</p>\[ m \cdot g = \frac{m \cdot v^2}{r} \]\[ v = \sqrt{g \cdot r} \]\[ v = \sqrt{9.81\;\text{m/s}^2 \cdot 0.15\;\text{m}} \approx 1.21\;\text{m/s} \]'
    r'<p>Ist das Auto langsamer, ist die Gewichtskraft grösser als die nötige Zentripetalkraft. Dann löst es sich von der Bahn.</p>', '(g*15*cm)**0.5', werte=dict(v='(g*15*cm)**0.5'), figur_loesung=nur_gewicht(0.04, 170)),
  t(r'Oben fährt es mit \(1.6\;\text{m/s}\). Mit welcher Kraft drückt die Bahn auf das Auto, und in welche Richtung?', r'\(F_N \approx 0.290\;\text{N}\), nach unten',
    r'<p><strong>Ansatz:</strong> Das Auto fährt innen, die Bahn liegt über ihm und drückt es nach unten. Gewichtskraft und Normalkraft zeigen beide zum Mittelpunkt, zusammen sind sie die Zentripetalkraft.</p>\[ F_G + F_N = \frac{m \cdot v^2}{r} \]\[ F_N = m \cdot \left(\frac{v^2}{r} - g\right) \]\[ F_N = 0.040\;\text{kg} \cdot \left(\frac{(1.6\;\text{m/s})^2}{0.15\;\text{m}} - 9.81\;\text{m/s}^2\right) \]\[ F_N \approx 0.290\;\text{N} \]'
    r'<p>Es gibt keine Kraft, die das Auto nach oben an die Bahn drückt. Es drückt gegen die Bahn, weil es wegen seiner Trägheit geradeaus weiterfahren würde und die Bahn es nach unten ablenkt.</p>',
    'zentri(40*gramm, 1.6*m/s, 15*cm) - 40*gramm*g', werte=dict(v='1.6*m/s', F_N='40*gramm*((1.6*m/s)**2/(15*cm) - g)'),
    figur_loesung=plan(0.04, (0, -1.6 ** 2 / 0.15), {'F_G': (0, -0.04 * G), 'F_N': (0, -0.04 * (1.6 ** 2 / 0.15 - G))}, 170, koerper=(66, 30), boden=False, druck=('F_N',), orte={'F_N': (-0.24, 1)})),
 ]),

 dict(id='z3', abschnitt='', kompetenz='4.2-2, 4.4-4', stufe='zusatz', titel='Haltegriff im Bus', figur=f_haltegriff(),
  auftrag=r'Ein Bus fährt mit konstantem Tempo \(v\) durch eine ebene Kurve mit dem Radius \(r\). Ein Haltegriff, der frei an einer Stange hängt, stellt sich schräg. Sein Winkel zur Senkrechten heisst \(\alpha\).',
  werte=dict(m='0.15*kg', alpha='15*grad', r='30*m', v='(30*m*g*tan(15*grad))**0.5', F_S='0.15*kg*g/cos(15*grad)', F_G='0.15*kg*g'), probe=['m', 'alpha', 'r'], teile=[
  t(r'Leite eine Formel her, mit der du aus \(\alpha\) und \(r\) das Tempo des Busses berechnen kannst.', r'\(v = \sqrt{r \cdot g \cdot \tan\alpha}\)',
    r'<p><strong>Ansatz:</strong> Auf den Griff wirken nur Gewichtskraft und Seilkraft. Zusammen geben sie die Zentripetalkraft, sie zeigt waagrecht zum Mittelpunkt der Kurve. Die Seilkraft wird darum in eine senkrechte und eine waagrechte Komponente zerlegt.</p>'
    r'<p>Senkrecht heben sich die Kräfte auf:</p>\[ F_S \cdot \cos\alpha = m \cdot g \]<p>Waagrecht bleibt die Zentripetalkraft:</p>\[ F_S \cdot \sin\alpha = \frac{m \cdot v^2}{r} \]<p>Zweite Gleichung durch die erste, \(F_S\) und \(m\) fallen weg:</p>\[ \tan\alpha = \frac{v^2}{r \cdot g} \]\[ v = \sqrt{r \cdot g \cdot \tan\alpha} \]'
    r'<p>Grenzfall: Fährt der Bus geradeaus, ist \(r\) sehr gross. Dann ist \(\alpha\) null, der Griff hängt senkrecht.</p>', '(30*m*g*tan(15*grad))**0.5',
    figur_loesung=plan(0.15, (-G * math.tan(math.radians(15)), 0), {'F_G': (0, -0.15 * G), 'F_S': (-0.15 * G * math.tan(math.radians(15)), 0.15 * G)}, 58, 'von hinten gesehen', koerper=(34, 30), boden=False)),
  t(r'Du schätzt in einer Kurve mit \(r = 30\;\text{m}\) den Winkel auf \(15°\). Wie schnell fährt der Bus? Wie schnell wäre er beim doppelten Winkel?', r'\(v \approx 8.88\;\text{m/s}\) (rund \(32\;\text{km/h}\)); beim doppelten Winkel \(13.0\;\text{m/s}\), nur etwa anderthalbmal so schnell',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Formel aus Teil a).</p>\[ v = \sqrt{30\;\text{m} \cdot 9.81\;\text{m/s}^2 \cdot \tan 15°} \approx 8.88\;\text{m/s} \]\[ v = 8.88 \cdot 3.6\;\text{km/h} \approx 32\;\text{km/h} \]<p>Beim doppelten Winkel:</p>\[ \sqrt{30\;\text{m} \cdot 9.81\;\text{m/s}^2 \cdot \tan 30°} \approx 13.0\;\text{m/s} \]'
    r'<p>Das Tempo steht im Quadrat, darum braucht es für den doppelten Winkel nicht das doppelte Tempo.</p>', '((30*m*g*tan(15*grad))**0.5, None, (30*m*g*tan(2*15*grad))**0.5)'),
 ]),

 dict(id='z4', abschnitt='', kompetenz='4.4-4, 4.4-3', stufe='zusatz', titel='Seifenkistenrennen', figur=f_seifenkiste(),
  auftrag=r'Eine Seifenkiste mit Fahrerin (zusammen \(m\)) rollt ohne Antrieb einen langen Hang mit dem Winkel \(\alpha\) hinunter und erreicht ein konstantes Endtempo. Es gilt \(F_L = \frac{1}{2} \cdot c_w \cdot A \cdot \rho_L \cdot v^2\) und \(F_R = \mu_{\text{R}} \cdot F_N\).',
  werte=dict(m='90*kg', alpha='7*grad', c_w='0.5', A='0.60*m**2', rho_L='1.2*kg/m**3', mu_R='0.015', F_G='90*kg*g', F_N='90*kg*g*cos(7*grad)', F_H='90*kg*g*sin(7*grad)', F_R='0.015*90*kg*g*cos(7*grad)', F_L='90*kg*g*(sin(7*grad) - 0.015*cos(7*grad))', v='(2*90*kg*g*(sin(7*grad) - 0.015*cos(7*grad))/(0.5*0.6*1.2*kg/m))**0.5'),
  probe=['m', 'alpha', 'c_w', 'A', 'rho_L', 'mu_R'], teile=[
  t(r'Leite eine Formel für das Endtempo her.', r'\(v = \sqrt{\frac{2 \cdot m \cdot g \cdot (\sin\alpha - \mu_{\text{R}} \cdot \cos\alpha)}{c_w \cdot A \cdot \rho_L}}\)',
    r'<p>Statt \(F_G\) zeigt die Skizze nur ihre zwei Komponenten. Die Kräfte senkrecht zum Hang sind verkürzt gezeichnet.</p><p><strong>Ansatz:</strong> Beim Endtempo ist die Gesamtkraft null. Der Luftwiderstand gleicht aus, was die Rollreibung von der Hangabtriebskraft übrig lässt.</p>\[ F_L = F_H - F_R \]'
    r'\[ F_L = m \cdot g \cdot (\sin\alpha - \mu_{\text{R}} \cdot \cos\alpha) \]<p>Formel für den Luftwiderstand eingesetzt und nach \(v\) umgestellt:</p>\[ v^2 = \frac{2 \cdot F_L}{c_w \cdot A \cdot \rho_L} \]\[ v = \sqrt{\frac{2 \cdot m \cdot g \cdot (\sin\alpha - \mu_{\text{R}} \cdot \cos\alpha)}{c_w \cdot A \cdot \rho_L}} \]'
    r'<p>Grenzfall: Ist \(\tan\alpha\) nicht grösser als \(\mu_{\text{R}}\), wird die Klammer null oder negativ. Dann rollt die Kiste gar nicht von selbst.</p>',
    'grenztempo(90*kg*g*(sin(7*grad) - 0.015*cos(7*grad)), 0.5*0.5*(0.60*m**2)*(1.2*kg/m**3), 90*kg)', figur_loesung=hang(90, 7, {'F_L': 90 * G * (SIN(7) - 0.015 * COS(7)), 'F_R': 0.015 * 90 * G * COS(7)}, 0.8, koerper=(74, 38), verkuerzt=True)),
  t(r'Zwei Teams starten mit gleich gebauten Kisten, das eine mit \(90\;\text{kg}\), das andere mit \(135\;\text{kg}\) Gesamtmasse. Um wie viele Prozent ist das Endtempo des schwereren Teams grösser? Warum sind schwere Körper hier schneller, auf einer schiefen Ebene ohne Luft aber nicht?', r'rund \(22\;\%\); der Luftwiderstand hängt nicht von der Masse ab.',
    r'<p>Die Kräfte sind dieselben wie bei a), beim schwereren Team sind alle anderthalbmal so gross.</p><p><strong>Ansatz:</strong> In der Formel steht die Masse unter der Wurzel, alles andere ist gleich. Das Verhältnis der Endtempi ist die Wurzel aus dem Verhältnis der Massen.</p>\[ \sqrt{\frac{135\;\text{kg}}{90\;\text{kg}}} \approx 1.22 \]'
    r'<p>Hangabtriebskraft und Rollreibung wachsen mit der Masse, der Luftwiderstand bei gleichem Tempo nicht. Die schwere Kiste muss deshalb schneller werden, bis er gross genug ist. Ohne Luft wachsen alle Kräfte mit der Masse, und sie kürzt sich weg.</p>',
    'grenztempo(135*kg*0.5*g, 0.5*0.5*(0.60*m**2)*(1.2*kg/m**3), 135*kg)/grenztempo(90*kg*0.5*g, 0.5*0.5*(0.60*m**2)*(1.2*kg/m**3), 90*kg) - 1'),
 ]),

 dict(id='z5', abschnitt='', kompetenz='4.2-2, 4.4-4', stufe='zusatz', titel='Eine Formel für viele Fälle', figur=f_klotz_hang(),
  auftrag=r'Ein Klotz der Masse \(m_1\) liegt auf einer schiefen Ebene. Eine Schnur führt über eine Rolle zu einem Körper der Masse \(m_2\), der frei hängt und den Klotz die Ebene hinaufzieht. Der Winkel ist \(\alpha\), die Gleitreibungszahl \(\mu_{\text{G}}\). Die Massen von Schnur und Rolle sind vernachlässigbar.',
  werte=dict(m_1='2.0*kg', m_2='2.5*kg', alpha='30*grad', mu_G='0.2', a='g*(2.5 - 2*(sin(30*grad) + 0.2*cos(30*grad)))/4.5', F_S='2.5*kg*(g - g*(2.5 - 2*(sin(30*grad) + 0.2*cos(30*grad)))/4.5)', F_R='0.2*2*kg*g*cos(30*grad)', a_0='(2.5 - 0.4)*g/4.5', a_90='0.5*g/4.5'),
  probe=['m_1', 'm_2', 'alpha', 'mu_G'], teile=[
  t(r'Leite eine Formel für die Beschleunigung her.', r'\(a = \frac{m_2 - m_1 \cdot (\sin\alpha + \mu_{\text{G}} \cdot \cos\alpha)}{m_1 + m_2} \cdot g\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz für jeden Körper einzeln, positiv in seiner Bewegungsrichtung. Der Klotz gleitet hinauf, die Reibung wirkt also hangabwärts.</p><p>Klotz, hangaufwärts:</p>\[ F_S - m_1 \cdot g \cdot \sin\alpha - \mu_{\text{G}} \cdot m_1 \cdot g \cdot \cos\alpha = m_1 \cdot a \]<p>Hängender Körper, nach unten:</p>\[ m_2 \cdot g - F_S = m_2 \cdot a \]<p>Beide Gleichungen addiert:</p>'
    r'\[ m_2 \cdot g - m_1 \cdot g \cdot (\sin\alpha + \mu_{\text{G}} \cdot \cos\alpha) = (m_1 + m_2) \cdot a \]\[ a = \frac{m_2 - m_1 \cdot (\sin\alpha + \mu_{\text{G}} \cdot \cos\alpha)}{m_1 + m_2} \cdot g \]',
    'g*(2.5 - 2.0*(sin(30*grad) + 0.2*cos(30*grad)))/(2.0 + 2.5)', figur_loesung=gleich([hang(2, 30, {'F_S': KLOTZ_S, 'F_R': -0.4 * G * COS(30)}, 3.6, 'Klotz', fuell=HOLZ), senkrecht(2.5, 'F_S', -KLOTZ_A, 3.6, 'hängender Körper')])),
  t(r'Prüfe die Formel an den Grenzfällen \(\alpha = 0°\) und \(\alpha = 90°\). Welche bekannten Anordnungen beschreibt sie dort?', r'\(a_0 = \frac{m_2 - \mu_{\text{G}} \cdot m_1}{m_1 + m_2} \cdot g\): Klotz auf dem Tisch; \(a_{90} = \frac{m_2 - m_1}{m_1 + m_2} \cdot g\): zwei Körper hängen an einer Rolle',
    r'<p>Es wirken dieselben Arten von Kräften wie bei a). Bei \(90°\) fallen Normalkraft und Reibung weg, die Kräfte sind dann nur noch Gewichtskraft und Seilkraft.</p><p><strong>Ansatz:</strong> Werte von Sinus und Kosinus einsetzen.</p><p>Waagrecht, \(\sin 0° = 0\) und \(\cos 0° = 1\):</p>\[ a_0 = \frac{m_2 - \mu_{\text{G}} \cdot m_1}{m_1 + m_2} \cdot g \]'
    r'<p>So steht es in der Aufgabe «Klotz und hängendes Gewicht».</p><p>Senkrecht, \(\sin 90° = 1\) und \(\cos 90° = 0\):</p>\[ a_{90} = \frac{m_2 - m_1}{m_1 + m_2} \cdot g \]<p>Das ist die Formel aus «Materialaufzug mit Gegengewicht», der Klotz hängt jetzt frei.</p>'
    r'<p>Ist der Zähler in der Formel negativ, zieht \(m_2\) nicht stark genug. Dann gilt sie nicht mehr: Der Klotz bleibt liegen oder gleitet hinunter, und die Reibung kehrt ihre Richtung um. Solche Kontrollen zeigen rasch, ob eine hergeleitete Formel stimmen kann.</p>',
    '((2.5*kg - 0.2*2.0*kg)*g/(2.0*kg + 2.5*kg), (2.5*kg - 2.0*kg)*g/(2.0*kg + 2.5*kg))'),
 ]),
]
