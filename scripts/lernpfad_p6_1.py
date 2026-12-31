r"""Lernpfad 6.1 Wellen: nur die Aufgaben. Darstellung: scripts/build-lernpfade.py, Figuren: scripts/lernpfad_bild.py und hier,
Nachrechnung: scripts/verify_lernpfade.py. Felder je Aufgabe und Teil: Kopf von lernpfad_p4_2.py.

Eigene Aufgaben: Nichts aus Lehrbüchern oder Sammlungen übernehmen (öffentliches Repo) und keine Zahlen aus Themenseite,
Leitprogramm, Präsentation oder Kompetenzmatrix wiederholen.

Gerechnet wird nur zu 6.1-1 (Wellengrössen und c = λ · f, auch bei Schall und Licht). Die Kompetenzen 6.1-2 bis 6.1-5 sind beschreibend:
antippen, zuordnen, kurz begründen. Die Energiebilanz der Erde steht im Lernpfad 4.3 Energie, Abschnitt F, und fehlt hier.
Figuren: Wellenlinien, Verdichtungen, Spektrum, Energiestufen und Strahlungskurven sind aus Zahlen gerechnet. Was aus einem Diagramm
abgelesen wird, misst pruefung an der gezeichneten Linie nach (gemessen).
"""
import math
import random
import re

from lernpfad_bild import BERNSTEIN, BLAU, LILA, ORANGE, ROT, welle
from lernpfad_einheiten import EINHEIT, Q, m, s as sek
from lernpfad_figuren import FEIN, FLAECHE, GRAU, GRUEN, HOLZ, TINTE, boden, kreis, linie, mass, mass_senkrecht, pfeil, recht, svg, text, z, zeichen

SKIZZE = False                                                    # keine Kräfte in diesem Teilgebiet

SEITE = dict(
    datei='lernpfade/wellen.html', nr='6.1', titel='Wellen', matrix=['6.1'],
    vorwissen=r'Zehnerpotenzen und Vorsilben von nano bis giga, Gleichungen umstellen und die gleichförmige Bewegung \(s = c \cdot t\).',
    praesentation='praesentationen/wellen.html', vorlink=('Vorsilben und Zehnerpotenzen', 'themen/p0-2-vorwissen-physik.html#praefixe'),
    vorher='Lies bei jedem Diagramm zuerst die waagrechte Achse und mach dir eine Skizze mit allen Angaben.',
    skizzen=r'<strong>Diagramme:</strong> Ist die waagrechte Achse ein Ort \(s\), zeigt das Diagramm die ganze Welle zu einem Zeitpunkt (Momentbild). Ist sie eine Zeit \(t\), zeigt es einen einzigen Punkt der Welle im Lauf der Zeit (Zeitdiagramm).',
    rechnen=r'\(c = 340\;\text{m/s}\) für Schall in Luft, \(c = 1500\;\text{m/s}\) für Schall in Wasser und \(c = 3.00 \cdot 10^{8}\;\text{m/s}\) für Licht und Funk in Vakuum und Luft, wenn nichts anderes steht.',
    druck=r'Schall: Luft \(340\;\text{m/s}\), Wasser \(1500\;\text{m/s}\); Licht und Funk: \(3.00 \cdot 10^{8}\;\text{m/s}\)',
)

# lernen: Folien der Präsentation. themenseite, werkzeuge, simulationen: Ziele aus der Kompetenzmatrix (kompetenzen_lg6.py).
T6 = 'themen/p6-1-wellen.html'
ABSCHNITTE = [
    dict(id='A', titel='Schwingung und Welle',
         kurz=r'Ein Erreger schwingt, gekoppelte Teilchen geben die Schwingung weiter: So entsteht eine Welle. Hier liest du Periode \(T\), Amplitude \(A\) und Wellenlänge \(\lambda\) aus Diagrammen ab. Die Frequenz ist \(f = \frac{1}{T}\).',
         lernen=[2, 4, 7], themenseite=[T6 + '#definition'],
         werkzeuge=['werkzeuge/wellenbilder.html#aufgabe-ablesen', 'werkzeuge/wellenbilder.html#aufgabe-bewegung'],
         simulationen=['simulationen/wellen-3d.html#maschine']),
    dict(id='B', titel='Wellengleichung',
         kurz=r'In einer Periode läuft die Welle genau eine Wellenlänge weit: \(c = \frac{\lambda}{T} = \lambda \cdot f\). Der Erreger bestimmt die Frequenz, das Medium die Geschwindigkeit \(c\).',
         lernen=[6, 7, 10], themenseite=[T6 + '#wellengleichung'],
         werkzeuge=['werkzeuge/formeln-umstellen.html#aufgabe-einsetzen'], simulationen=['simulationen/wellenwanne.html']),
    dict(id='C', titel='Mechanische Wellen und Schall',
         kurz=r'Mechanische Wellen brauchen ein Medium. In einer Querwelle schwingen die Teilchen quer zur Ausbreitung, in einer Längswelle in ihrer Richtung. Schall in Luft ist eine Längswelle.',
         lernen=[5, 9, 10, 11], themenseite=[T6 + '#typen', T6 + '#schall'],
         werkzeuge=['werkzeuge/wellenbilder.html#aufgabe-einordnen'], simulationen=['simulationen/wellen-3d.html#schall']),
    dict(id='D', titel='Elektromagnetische Wellen',
         kurz=r'Licht, Funk und Röntgenstrahlung sind Querwellen aus elektrischen und magnetischen Feldern. Sie brauchen kein Medium. Hier ordnest du sie im Spektrum ein und beschreibst, wie Licht entsteht und absorbiert wird.',
         lernen=[19, 20, 21, 22], themenseite=[T6 + '#spektrum', T6 + '#emission', T6 + '#absorption'],
         werkzeuge=['werkzeuge/einheitentrainer.html#aufgabe-laenge:nm.um.mm.cm.m.km'], simulationen=['simulationen/wellen-3d.html#emwelle']),
    dict(id='E', titel='Treibhauseffekt',
         kurz=r'Hier geht es um die Wellenlängen: Welche Strahlung kommt durch die Atmosphäre, welche absorbieren die Treibhausgase? Die Energiebilanz der Erde übst du im Lernpfad 4.3 Energie.',
         lernen=[22], themenseite=[T6 + '#absorption', ('Lernpfad 4.3 Energie, Energiebilanz der Erde', 'lernpfade/energie.html#f')],
         werkzeuge=[], simulationen=[('Treibhausgase im Leitprogramm', 'leitprogramme/leitprogramm-wellen.html#k6')]),
]

KOMPETENZEN = {'6.1-1': 'Wellen erzeugen und mit Grössen beschreiben', '6.1-2': 'Wellentypen unterscheiden', '6.1-3': 'Entstehung einer mechanischen Welle',
               '6.1-4': 'Elektromagnetische Wellen', '6.1-5': 'Treibhauseffekt und Wellenlänge'}

# Foliennummer der Präsentation Schwingungen und Wellen
LERNEN = {'schwingung': 2, 'entstehung': 4, 'quer': 5, 'gleichung': 6, 'bilder': 7, 'ton': 9, 'medium': 10, 'echo': 11, 'em': 19, 'spektrum': 20, 'laser': 21, 'treibhaus': 22}

_W = lambda name, wort: f'<a href="https://de.wikipedia.org/wiki/{name}" target="_blank" rel="noopener">{wort}</a>'
QUELLE = ('Schallgeschwindigkeiten in Luft und Wasser wie auf der Themenseite. Richtwerte aus der deutschen Wikipedia, alle gelesen am 31.12.2026: Beton 3655 m/s (Längswelle, '
          + _W('Schallgeschwindigkeit', 'Schallgeschwindigkeit') + '); Bereiche des Spektrums, ihre Grenzen sind fliessend (' + _W('Elektromagnetisches_Spektrum', 'Elektromagnetisches Spektrum') + '); Fernbedienungen um 940 nm ('
          + _W('Fernbedienung', 'Fernbedienung') + '); Abstand Erde–Mars bei Oppositionen zwischen 55.6 und 101.3 Millionen km, der Wert in der Aufgabe ist dazwischen gewählt (' + _W('Mars_(Planet)#Stellung_zur_Erde_und_Bahneigenschaften', 'Mars, Stellung zur Erde') + '); Raumsonden senden bei 8.4 bis 8.5 GHz ('
          + _W('X-Band', 'X-Band') + ', Tabelle Satellitenfunk, Zeile Forschungsfunk); Glasfasern um 1550 nm (' + _W('Lichtwellenleiter', 'Lichtwellenleiter') + '), Lichtgeschwindigkeit im Glas aus der Brechzahl 1.46 (' + _W('Quarzglas', 'Quarzglas') + '); Fischfinder 200 kHz ('
          + _W('Echolot', 'Echolot') + '); Wetterradar im C-Band um 5.6 GHz (' + _W('Wetterradar', 'Wetterradar') + '); Tsunami: Formel, Wellenlängen von 100 bis 500 km (' + _W('Tsunami', 'Tsunami') + '); Blattfarbstoff Chlorophyll a: stärkste Absorption bei 430 und 662 nm ('
          + _W('Chlorophylle', 'Chlorophylle') + '); Gegenschall vor allem bei tiefen Tönen (' + _W('Antischall', 'Antischall') + '); Sonnenlicht um 0.5 µm, Wärmestrahlung des Bodens um 10 µm, Fenster zwischen 8 und 13 µm (' + _W('Treibhauseffekt', 'Treibhauseffekt')
          + '); Kohlendioxid um 15 µm (' + _W('Kohlenstoffdioxid_in_der_Erdatmosphäre', 'Kohlenstoffdioxid in der Erdatmosphäre') + '). Absorption des Wasserdampfs um 6 µm wie im Leitprogramm Wellen. Alle übrigen Daten der Aufgaben sind frei gewählt.')

# (Abschnitt, Stufe): (Aufgaben, Teilaufgaben); im Kern Mindestwerte
UMFANG = {('A', 'kern'): (5, 16), ('A', 'vertiefung'): (1, 3), ('B', 'kern'): (5, 13), ('B', 'vertiefung'): (2, 4), ('C', 'kern'): (5, 15), ('C', 'vertiefung'): (2, 4),
          ('D', 'kern'): (6, 15), ('D', 'vertiefung'): (1, 2), ('E', 'kern'): (3, 9), ('', 'anwendung'): (5, 12), ('', 'zusatz'): (3, 6)}

# Minuten je Teilaufgabe (Annahme, nicht erprobt); Teile zum Antippen zählen WAHL_MINUTEN
MINUTEN = dict(kern=3, vertiefung=6, anwendung=7, zusatz=10)
WAHL_MINUTEN = 1


def t(text, resultat, loesung, pruefung, **mehr):
    return dict(text=text, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


def w(text, wahl, resultat, loesung, pruefung, **mehr):
    """Teil zum Antippen: wahl sind die Antworten, resultat ist die richtige; pruefung rechnet sie aus."""
    return dict(text=text, wahl=wahl, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


RF = ('Richtig', 'Falsch')
GROSS = ('grösser', 'gleich gross', 'kleiner')
VIELFACH = {0.5: 'halb so gross', 1: 'gleich gross', 2: 'doppelt so gross'}
FAKTOR = tuple(VIELFACH.values())
WOHIN = ('nach oben', 'nach unten', 'gar nicht')
ART = ('Querwelle', 'Längswelle')
LAMPE = ('Laser', 'Glühlampe', 'beide')


# ── Bausteine der Figuren ─────────────────────────────────────────────────────────────────────────
def mit(figur, zusatz):
    """Ergänzt eine fertige Figur."""
    return figur.replace('</svg>', zusatz + '</svg>')


def name(figur, wort):
    """Überschrift rechts oben über einem Diagramm von welle()."""
    return mit(figur, text(260, -78, wort, 'end', mehr=' font-weight="600"'))


def paarweise(figuren):
    """Diagramme in zwei Spalten (lpf-vier), 310 px breit: Breitere ragen auf dem gedruckten Aufgabenblatt über den Rand. Bei drei Diagrammen bleibt das vierte Feld leer."""
    return [re.sub(r'style="width:[\d.]+px"', 'style="width:310px"', f, count=1) for f in figuren] + [''] * (4 - len(figuren))


def kurve(x0, x1, y0, ampl, lam, phase=0, farbe=BLAU, b=2.8):
    """Sinuslinie zwischen x0 und x1 in Bildpunkten, y nach oben, phase in Grad bei x0."""
    n = max(30, round(abs(x1 - x0) / 3))
    p = [(x0 + (x1 - x0) * i / n, y0 - ampl * math.sin(2 * math.pi * (x1 - x0) * i / n / lam + math.radians(phase))) for i in range(n + 1)]
    return '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in p) + f'" fill="none" stroke="{farbe}" stroke-width="{b}" stroke-linejoin="round" stroke-linecap="round"/>'


def zug(punkte, farbe=GRAU, b=5, fuell='none'):
    return '<polyline points="' + ' '.join(f'{z(x)},{z(y)}' for x, y in punkte) + f'" fill="{fuell}" stroke="{farbe}" stroke-width="{b}" stroke-linejoin="round" stroke-linecap="round"/>'


def steht(x, hand=None, r=1):
    """Stehende Person, Füsse bei (x, 0); hand: Ort der Hand. r: Blick nach rechts (1) oder links (-1)."""
    s = zug([(x - 7, -3), (x - 3, -38), (x, -64)], b=8) + zug([(x + 8, -3), (x + 1, -38)], b=8) + kreis(x + r, -79, 8.5, GRAU, GRAU)
    s += zug([(x - 7, -3), (x - 7 + 6 * r, -3)], b=6) + zug([(x + 8, -3), (x + 8 + 6 * r, -3)], b=6)
    if hand:
        ex, ey = (x + hand[0]) / 2, (-60 + hand[1]) / 2 + 7
        s += zug([(x, -61), (ex, ey), hand], b=5)
    return s


# ── Ausgangsfiguren ───────────────────────────────────────────────────────────────────────────────
def f_nadel(loesung=False):
    return welle([(15, 80, 90, BLAU, '', (0, 0))], 200, 20, 20, 5, ('t', '', 'ms'), ('y', '', 'mm'), masse=[('x', 80, 160, 17.5, 'T'), ('y', 0, 15, 40, 'A')] if loesung else (),
                 alt='Höhe der Nadelspitze über der Zeit: Sinuslinie, Höchststand 15 mm bei 0, 80 und 160 ms.')


def f_zwei(loesung=False):
    a = welle([(20, 4, -90, BLAU, '', (0, 0))], 10, 1, 40, 10, ('t', '', 's'), ('y', '', 'cm'), masse=[('x', 2, 6, 34, 'T')] if loesung else (), alt='Diagramm 1: Höhe des Wassers in cm über der Zeit in s.')
    b = welle([(20, 25, -54, BLAU, '', (0, 0))], 50, 5, 40, 10, ('s', '', 'm'), ('y', '', 'cm'), masse=[('x', 10, 35, 34, 'λ'), ('y', -20, 20, 47.5, '')] if loesung else (), alt='Diagramm 2: Höhe des Wassers in cm über dem Ort in m.')
    return [name(a, 'Diagramm 1'), name(b, 'Diagramm 2')]


def f_slackline():
    f = welle([(4, 4, 0, BLAU, '', (0, 0))], 8, 1, 6, 2, ('s', '', 'm'), ('y', '', 'cm'), alt='Momentbild: Berge bei 1 m und 5 m, Täler bei 3 m und 7 m. Punkt P bei 0.5 m, Q bei 3 m, R bei 5.5 m.',
              punkte=[(0.5, 4 * math.sin(math.pi / 4), '', 'end'), (3, -4, '', 'middle'), (5.5, 4 * math.sin(math.pi / 4), 'R', 'start')])
    px = 260 / 8
    return mit(f, text(0.5 * px + 9, -20, 'P', 'start', mehr=' font-weight="600"') + text(3 * px, 4 * 11 + 18, 'Q', mehr=' font-weight="600"') + pfeil(3.9 * px, -5 * 11, -1.6 * px, 0, GRUEN, 2.2) + zeichen(4.05 * px, -5 * 11 + 5, 'c', farbe=GRUEN))


def f_erreger():
    s = recht(-30, -96, 44, 96, FLAECHE, GRAU, 4) + text(-8, -104, 'Motor', gr=13) + kreis(-8, -56, 13, '#fff', GRAU) + kreis(-8, -56, 2.5, TINTE)
    s += recht(20, -86, 7, 56, '#fff', GRAU, 2) + recht(14, -61, 6, 10, GRAU, GRAU, 1)                                    # Führung mit Schlitten
    s += recht(18, -62, 11, 12, ORANGE, TINTE, 2)
    s += pfeil(39, -90, 0, -13, TINTE, 1.8) + pfeil(39, -90, 0, 13, TINTE, 1.8)
    s += kurve(29, 269, -56, 15, 80, 0) + recht(269, -92, 34, 92, '#e8dcc4', GRAU, 6)
    for x, y in ((277, -80), (290, -68), (279, -54), (293, -42), (280, -28), (292, -14)):
        s += kreis(x, y, 2, '#cdbb97', '#cdbb97', 1)
    return svg(s + text(286, -100, 'Schaumstoff', 'middle', gr=13) + text(150, -84, 'Gummiseil', 'middle', gr=13) + boden(-40, 314), -44, -120, 328, 14,
               'Ein Motor bewegt das linke Ende eines Gummiseils auf und ab, die Welle läuft nach rechts in einen Schaumstoffblock.')


N_KUGEL = 8                                                       # Kugelabstände je Wellenlänge


def kette(i, tau):
    """Auslenkung der Kugel i (Erreger: 0) nach tau Perioden, als Vielfaches der Amplitude; die Bewegung kommt i/8 Perioden später an."""
    return math.sin(2 * math.pi * (tau - i / N_KUGEL)) if tau > i / N_KUGEL else 0


def f_kette():
    s, dx, dy = '', 21, 56
    for k in range(5):
        y0 = k * dy
        s += linie(-8, y0, 12 * dx + 8, y0, FEIN, 1, ' stroke-dasharray="3 4"') + text(-18, y0 + 5, f't = {z(k * 0.1)} s' if k else 't = 0', 'end', gr=13)
        p = [(i * dx, y0 - 15 * kette(i, k / 4)) for i in range(13)]
        s += zug(p, GRAU, 1.6)
        for i, (x, y) in enumerate(p):
            s += kreis(x, y, 5.5, ORANGE if i == 0 else BLAU if i == 8 else '#fff', TINTE, 1.4)
    s += text(0, -14, 'E', farbe=ORANGE, mehr=' font-weight="600"') + text(8 * dx, -14, 'K', farbe=BLAU, mehr=' font-weight="600"')
    s += mass(9 * dx, 10 * dx, 4 * dy + 22, '') + text(9.5 * dx, 4 * dy + 42, '5.0 cm', gr=13)
    return svg(s, -84, -40, 12 * dx + 16, 4 * dy + 50, 'Kugelkette zu fünf Zeitpunkten: Der Erreger E links schwingt, die Welle ist nach 0.4 s bei der Kugel K angekommen, acht Kugelabstände weiter.')


def f_foto(phase, neu=None, alt=''):
    k = [(3, 2, phase, BLAU, '', (0, 0))] + ([(3, 2, neu, ROT, '', (0, 0))] if neu is not None else [])
    return welle(k, 4, 0.5, 4, 2, ('s', '', 'm'), ('y', '', 'cm'), punkte=[(2, 0, '', 'start')] if neu is None else (), alt=alt or 'Momentbild')


def f_punkt():
    f = mit(f_foto(0, alt='Momentbild einer Welle, die nach rechts läuft: Nulldurchgang nach oben beim Punkt P bei 2 m.'), pfeil(140, -56, 46, 0, GRUEN, 2.2) + zeichen(192, -51, 'c', farbe=GRUEN) + text(139, 18, 'P', 'start', mehr=' font-weight="600"'))
    zeit = lambda ph, n: name(welle([(3, 0.8, ph, BLAU, '', (0, 0))], 1.6, 0.2, 4, 2, ('t', '', 's'), ('y', '', 'cm'), alt=f'Zeitdiagramm {n}'), f'Diagramm {n}')
    return [name(f, 'Momentbild'), zeit(0, 1), zeit(90, 2), zeit(180, 3)]


def f_kanal(loesung=False):
    return welle([(1, 80, 0, BLAU, 'Foto 1', (20, 1.2)), (1, 80, -90, ROT, 'Foto 2', (120, 1.2))], 160, 20, 2, 0.5, ('s', '', 'cm'), ('y', '', 'cm'),
                 masse=[('x', 20, 40, -1.3, 'Δs'), ('x', 20, 100, 1.7, 'λ')] if loesung else (), alt='Zwei Momentbilder: Berge im Foto 1 bei 20 und 100 cm, im Foto 2 bei 40 und 120 cm.')


def f_wand():
    s = recht(150, -150, 34, 150, '#cfcac0', GRAU, 0)
    for x, y in ((158, -50), (173, -58), (160, -40), (176, -34), (157, -26), (171, -18), (162, -9), (155, -88)):
        s += kreis(x, y, 2.2, '#a9a294', '#a9a294', 1)
    s += recht(-10, -160, 354, 10, '#cfcac0', GRAU, 0)
    s += steht(66, (102, -66)) + recht(92, -80, 38, 17, '#d9a441', TINTE, 4) + recht(97, -64, 10, 16, '#d9a441', TINTE, 2) + recht(130, -76, 7, 9, GRAU, GRAU, 1) + linie(137, -71.5, 164, -71.5, TINTE, 3)
    s += steht(250, None, -1) + text(66, -108, 'Heimwerkerin', gr=13) + text(250, -108, 'Nachbar', gr=13) + text(171, -112, 'Beton', gr=13, mehr=' transform="rotate(-90 171 -112)"')
    for k in (0, 1, 2):
        s += f'<path d="M{196 + 9 * k} -88 q8 17 0 34" fill="none" stroke="{BLAU}" stroke-width="2"/>'
    return svg(s + boden(-10, 344), -14, -166, 348, 14, 'Eine Person bohrt in eine Betonwand, im Zimmer dahinter hört der Nachbar den Ton.')


def f_fitness():
    s = steht(-8, (22, -58)) + kurve(22, 292, -58, 11, 90, 0, BLAU, 4.5) + recht(292, -110, 12, 110, '#cfcac0', GRAU, 0) + recht(286, -63, 8, 10, GRAU, TINTE, 1)
    s += linie(22, -52, 22, -14, FEIN, 1) + mass(22, 292, -16, '') + text(157, -22, '9.0 m', gr=14)
    return svg(s + boden(-34, 312) + text(278, -96, 'Wand', 'end', gr=13), -38, -118, 316, 14, 'Eine Person schwingt ein Seil, das an einer Wand befestigt ist. Auf 9.0 m Seil liegen genau drei Wellenlängen.')


def f_seile():
    return welle([(3, 0.9, 0, BLAU, 'Seil 1', (0.9, 4.7), (0, 1.8)), (2.4, 0.6, 0, ROT, 'Seil 2', (2.7, 4.7), (1.8, 3.6))], 3.6, 0.3, 6, 2, ('s', '', 'm'), ('y', '', 'cm'), punkte=[(1.8, 0, '', 'start')],
                 alt='Momentbild: Seil 1 von 0 bis 1.8 m mit zwei ganzen Wellen, Seil 2 von 1.8 bis 3.6 m mit drei ganzen Wellen.')


def feder_x(s0, lam=50, hub=5.2):
    """Ort einer Windung mit der Ruhelage s0 (cm) in einer Längswelle; Verdichtungen bei 20, 70 und 120 cm."""
    return s0 + hub * math.sin(2 * math.pi * (s0 - 20) / lam + math.pi)


def f_spirale(loesung=False):
    px, s = 2.05, ''
    orte = [feder_x(x) * px for x in [i * 2.5 for i in range(1, 60)]]
    for a, b in zip(orte, orte[1:]):
        s += linie(a, -34, (a + b) / 2, -2, BLAU, 1.9) + linie((a + b) / 2, -2, b, -34, BLAU, 1.9)
    x0 = orte[0] - 7                                               # Endplatte mit Griff, daran die erste Windung; die Hand kommt vom Bildrand
    griff = recht(x0 - 34, -23, 34, 7, HOLZ, TINTE, 3, 1.2) + recht(x0 - 7, -40, 7, 39, HOLZ, TINTE, 2, 1.2) + linie(x0, -18, orte[0], -34, BLAU, 1.9)
    arm = linie(-66, -19.5, x0 - 36, -19.5, GRAU, 13) + recht(x0 - 40, -28, 23, 17, GRAU, GRAU, 7) + ''.join(linie(x0 - 34 + 5.5 * i, -26, x0 - 34 + 5.5 * i, -14, '#fff', 1.1) for i in range(3))
    s = griff + arm + s
    s += linie(orte[-1], -34, orte[-1] + 6, -18, BLAU, 1.9) + recht(orte[-1] + 6, -52, 10, 52, FLAECHE, GRAU, 1)
    s += pfeil(-28, -45, 16, 0, TINTE, 1.8) + pfeil(-28, -45, -16, 0, TINTE, 1.8) + text(-28, -55, 'Hand', gr=13)
    s += linie(-66, 0, orte[-1] + 26, 0, GRAU, 2)
    s += linie(0, 16, 150 * px, 16, TINTE, 1.2)
    for k in range(16):
        s += linie(k * 10 * px, 16, k * 10 * px, 23 if k % 2 else 26, TINTE, 1.2) + ('' if k % 2 else text(k * 10 * px, 40, str(k * 10), gr=13))
    s += text(150 * px + 22, 58, '<tspan font-style="italic">s</tspan> [cm]', 'end')
    if loesung:
        s += linie(20 * px, -38, 20 * px, -58, FEIN, 1) + linie(70 * px, -38, 70 * px, -58, FEIN, 1) + mass(20 * px, 70 * px, -52, '') + text(45 * px, -60, 'λ', mehr=' font-style="italic"')
    return svg(s, -66, -74, 150 * px + 26, 64, 'Spiralfeder auf einem Tisch mit Längswelle: Die Windungen liegen bei 20, 70 und 120 cm am dichtesten.', ' data-ohne-mass="1"')


def f_fenster():
    s = recht(110, -170, 60, 22, HOLZ, GRAU, 2) + recht(110, -22, 60, 22, HOLZ, GRAU, 2)
    s += recht(122, -150, 9, 130, '#cfe3ee', GRAU, 0) + recht(149, -150, 9, 130, '#cfe3ee', GRAU, 0) + recht(131, -150, 18, 6, GRAU, GRAU, 0) + recht(131, -26, 18, 6, GRAU, GRAU, 0)
    s += recht(110, -230, 60, 60, '#cfcac0', GRAU, 0) + recht(110, 0, 60, 34, '#cfcac0', GRAU, 0)
    s += linie(140, -84, 196, -118, GRAU, 1.2) + text(200, -122, 'Spalt', 'start', gr=13) + text(200, -106, '(fast keine Luft)', 'start', gr=13)
    s += linie(154, -52, 196, -52, GRAU, 1.2) + text(200, -48, 'Glasscheiben', 'start', gr=13) + linie(160, -11, 196, -11, GRAU, 1.2) + text(200, -7, 'Rahmen', 'start', gr=13)
    s += text(50, -204, 'draussen') + text(236, -204, 'Zimmer') + pfeil(20, -150, 66, 24, ORANGE, 2.2) + text(20, -158, 'Licht', 'start', ORANGE, 13)
    for k in range(4):
        s += f'<path d="M{34 + 13 * k} -78 q9 17 0 34" fill="none" stroke="{BLAU}" stroke-width="2"/>'
    return svg(s + text(20, -26, 'Strassenlärm', 'start', BLAU, 13), 8, -234, 312, 38, 'Schnitt durch ein Fenster mit zwei Glasscheiben, zwischen denen fast keine Luft ist, im Rahmen in der Wand.')


TOENE = {1: (0.2, 5), 2: (0.1, 2), 3: (0.1, 5)}                    # Amplitude in Pa, Periode in ms


def f_toene():
    return [name(welle([(a, T, 0, BLAU, '', (0, 0))], 10, 1, 0.3, 0.1, ('t', '', 'ms'), ('Δp', '', 'Pa'), alt=f'Ton {n}: Druckschwankung über der Zeit'), f'Ton {n}') for n, (a, T) in TOENE.items()]


def f_silo():
    s = recht(70, -190, 110, 156, '#e6e2d8', GRAU, 0) + f'<polygon points="70,-34 180,-34 140,-8 110,-8" fill="#e6e2d8" stroke="{GRAU}" stroke-width="1.6"/>'
    oben = -179 + 2.55 / 7.0 * 171                                 # Füllstand im Massstab: 7.0 m von der Unterkante des Sensors (y = -179) bis zum Auslauf (y = -8)
    s += f'<polygon points="71,{z(oben)} 179,{z(oben)} 179,-34 140,-9 110,-9 71,-34" fill="#e3b95c"/>' + linie(71, oben, 179, oben, '#b98a2c', 1.6)
    s += recht(64, -198, 122, 8, GRAU, GRAU, 1) + recht(117, -190, 16, 11, TINTE, TINTE, 2)
    s += recht(108, -9, 34, 9, GRAU, GRAU, 1) + linie(76, -34, 76, 40, GRAU, 5) + linie(174, -34, 174, 40, GRAU, 5) + linie(76, 24, 174, 24, GRAU, 2.4)
    s += linie(133, -184, 206, -184, FEIN, 1.2) + text(210, -180, 'Sensor', 'start', gr=13) + linie(150, -70, 206, -70, GRAU, 1.2) + text(210, -66, 'Weizen', 'start', gr=13)
    s += linie(142, -4, 206, -4, GRAU, 1.2) + text(210, 0, 'Auslauf', 'start', gr=13)
    s += linie(117, -179, 34, -179, FEIN, 1) + linie(108, -8, 34, -8, FEIN, 1) + mass_senkrecht(40, -179, -8, '') + text(32, -89, '7.0 m', 'end')
    return svg(s + boden(20, 262, 40), -16, -206, 270, 54, 'Silo mit Weizen auf Beinen, der Sensor hängt unter dem Dach, 7.0 m über dem Auslauf.')


def f_beton():
    s = recht(0, -120, 230, 120, '#d5d0c6', GRAU, 0)
    for x, y in ((16, -100), (44, -84), (30, -38), (70, -18), (200, -100), (214, -50), (188, -16), (100, -104), (170, -96), (14, -62), (150, -12), (60, -110), (208, -78)):
        s += kreis(x, y, 2.4, '#aaa395', '#aaa395', 1)
    s += f'<path d="M104 -56 q18 -14 34 -4 q22 -6 26 8 q2 14 -22 12 q-34 6 -38 -16z" fill="#fff" stroke="{TINTE}" stroke-width="1.6"/>' + text(134, -74, 'Hohlraum', gr=13)
    s += recht(108, -138, 48, 18, BLAU, TINTE, 3) + zug([(132, -138), (132, -156), (186, -156)], TINTE, 2) + recht(186, -172, 62, 32, '#fff', GRAU, 3) + text(217, -151, 'Gerät', gr=13)
    s += linie(232, -120, 262, -120, FEIN, 1) + linie(232, 0, 262, 0, FEIN, 1) + mass_senkrecht(254, -120, 0, '') + text(262, -55, '36 cm', 'start')
    return svg(s, -8, -180, 312, 8, 'Schnitt durch eine Betondecke von 36 cm Dicke mit einem Hohlraum; oben sitzt ein Prüfkopf.')


def f_halle():
    s = recht(0, -100, 8, 100, '#cfcac0', GRAU, 0) + recht(300, -100, 8, 100, '#cfcac0', GRAU, 0) + f'<polygon points="-8,-100 154,-138 316,-100" fill="#e6e2d8" stroke="{GRAU}" stroke-width="1.6"/>'
    s += ''.join(recht(26 + 34 * i, -88, 24, 26, '#cfe3ee', GRAU, 1) for i in range(8))
    s += recht(8, -50, 9, 16, TINTE, TINTE, 2) + recht(291, -50, 9, 16, TINTE, TINTE, 2) + text(22, -37, 'Sensor 1', 'start', gr=13) + text(286, -37, 'Sensor 2', 'end', gr=13)
    s += mass(8, 300, -12, '') + text(154, -18, '64 m')
    return svg(s + boden(-14, 322), -18, -144, 326, 14, 'Lange Halle mit Fenstern, an beiden Stirnwänden hängt ein Sensor, 64 m voneinander entfernt.')


# Bereiche des Spektrums: untere Grenze der Wellenlänge in m
BEREICHE = [('Gammastrahlung', 0), ('Röntgenstrahlung', 10e-12), ('Ultraviolett', 10e-9), ('sichtbares Licht', 380e-9), ('Infrarot', 780e-9), ('Mikrowellen', 1e-3), ('Radiowellen', 1.0)]


def bereich(lam):
    """Bereich des Spektrums zu einer Wellenlänge."""
    return [n for n, a in BEREICHE if Q.von(lam).v >= a][-1]


def f_spektrum():
    X = lambda l: (math.log10(l) + 14) / 18 * 316
    farben = dict(zip([n for n, _ in BEREICHE], ('#cfc3e6', '#c9d0ee', '#d9dcf5', '', '#f2c9c4', '#ead8b8', '#e3ddcf')))
    grenzen = [1e-14] + [a for _, a in BEREICHE[1:]] + [1e4]
    beschriftet = {'Gammastrahlung': 'Gamma-', 'Infrarot': 'Infrarot', 'Radiowellen': 'Radio-', 'Mikrowellen': '1', 'Ultraviolett': '2', 'Röntgenstrahlung': '3'}
    s = ''
    for i, (n, _) in enumerate(BEREICHE):
        a, b = X(grenzen[i]), X(grenzen[i + 1])
        if n == 'sichtbares Licht':
            for k, f_ in enumerate(('#7a3fb0', '#2f62c9', '#2c9b4b', '#e0c21d', '#e07b1a', '#c92a22')):
                s += f'<rect x="{a + (b - a) * k / 6:.2f}" y="-44" width="{(b - a) / 6 + 0.1:.2f}" height="44" fill="{f_}"/>'
            s += linie((a + b) / 2, -46, (a + b) / 2, -58, TINTE, 1.2) + text((a + b) / 2, -63, 'sichtbares Licht', gr=13)
            continue
        s += f'<rect x="{a:.2f}" y="-44" width="{b - a:.2f}" height="44" fill="{farben[n]}" stroke="{GRAU}" stroke-width="1"/>'
        wort = beschriftet[n]
        if wort.isdigit():
            s += kreis((a + b) / 2, -22, 11, '#fff', TINTE, 1.4) + text((a + b) / 2, -17, wort, mehr=' font-weight="700"')
        elif wort == 'Infrarot':
            s += text((a + b) / 2, -18, wort, gr=13)
        else:
            s += text((a + b) / 2, -26, wort, gr=11.5) + text((a + b) / 2, -10, 'strahlung' if wort[0] == 'G' else 'wellen', gr=11.5)
    hoch = lambda n: f'10<tspan dy="-5" font-size="9.5">{str(n).replace("-", "−")}</tspan>'
    s += pfeil(0, 12, 326, 0, TINTE, 1.4)
    for k in range(-12, 4, 3):
        s += linie(X(10.0 ** k), 8, X(10.0 ** k), 16, TINTE, 1.2) + text(X(10.0 ** k), 33, hoch(k) if k else '1', gr=13)
    return svg(s + text(326, 52, 'Wellenlänge <tspan font-style="italic">λ</tspan> [m]', 'end', gr=13), -6, -80, 334, 58,
               'Elektromagnetisches Spektrum über der Wellenlänge von links kurz nach rechts lang: Gammastrahlung, Lücke 3, Lücke 2, sichtbares Licht, Infrarot, Lücke 1, Radiowellen.')


def f_mars():
    s = kreis(28, 0, 26, '#4a86c5', TINTE) + f'<path d="M12 -12 q10 -8 18 -2 q4 8 -6 10 q-10 6 -12 -8z M30 6 q10 -4 14 4 q-6 12 -12 6z" fill="#5a9b57"/>' + kreis(300, 0, 15, '#c4623a', TINTE)
    s += zug([(48, -17), (54, -24)], GRAU, 2.4) + f'<path d="M50 -30 q12 0 10 12z" fill="#fff" stroke="{TINTE}" stroke-width="1.4"/>'
    s += zug([(286, -6), (279, -9)], GRAU, 2.4) + kreis(278, -9.5, 2.6, TINTE)
    s += kurve(274, 68, -13, 5, 22, 0, LILA, 2) + pfeil(74, -13, -10, 0, LILA, 2)
    s += text(28, 46, 'Erde') + text(300, 46, 'Mars') + mass(28, 300, 66, '') + text(164, 60, '84 Millionen km') + text(300, -26, 'Sender', 'middle', gr=13)
    return svg(s, -4, -44, 326, 76, 'Ein Sender auf dem Mars funkt zur Erde. Abstand 84 Millionen Kilometer, nicht massstäblich.')


STUFEN = {1: 0, 2: 5, 3: 7}                                       # Energie der Stufen in einer frei gewählten Einheit
SPRUENGE = {'Pfeil 1': (2, 1), 'Pfeil 2': (3, 2), 'Pfeil 3': (1, 3), 'Pfeil 4': (3, 1)}


def f_stufen():
    Y, s = lambda n: -STUFEN[n] * 20, ''
    for n in STUFEN:
        s += linie(0, Y(n), 230, Y(n), TINTE, 2.4) + zeichen(240, Y(n) + 5, 'E', str(n))
    for (pf, (a, b)), x in zip(SPRUENGE.items(), (34, 88, 142, 196)):
        richt = -1 if Y(b) < Y(a) else 1
        s += pfeil(x, Y(a) + richt * 3, 0, Y(b) - Y(a) - richt * 5, ORANGE, 2.6)
        s += kreis(x + 15, (Y(a) + Y(b)) / 2 if pf == 'Pfeil 2' else -50, 9, '#fff', '#fff', 1) + text(x + 15, (Y(a) + Y(b)) / 2 + 5 if pf == 'Pfeil 2' else -45, pf[-1], mehr=' font-weight="700"')
    s += pfeil(-20, 4, 0, -166, TINTE, 1.6) + text(-14, -168, 'Energie', 'start')
    return svg(s, -34, -188, 268, 14, 'Energiestufen eines Atoms: E1 unten, E2 und E3 darüber. Pfeil 1 von E2 nach E1, Pfeil 2 von E3 nach E2, Pfeil 3 von E1 nach E3, Pfeil 4 von E3 nach E1.')


def f_gemuese():
    s = recht(0, 0, 300, 9, HOLZ, GRAU, 1) + linie(20, 9, 20, 44, GRAU, 6) + linie(280, 9, 280, 44, GRAU, 6)
    s += '<g transform="translate(28 0)">' + kreis(52, -23, 23, '#c9302c', TINTE) + f'<path d="M52 -42 l-12 -5 l9 1 l-2 -9 l6 7 l6 -8 l-1 10 l10 -2 l-12 7z" fill="#3c8a3f"/></g>'
    s += f'<g transform="translate(66 0)"><rect x="100" y="-24" width="92" height="24" rx="12" fill="#3f8f45" stroke="{TINTE}" stroke-width="1.6"/>' + linie(114, -15, 178, -15, '#7cbf7f', 2) + '</g>'
    s += text(80, 27, 'Tomate', gr=13) + text(212, 27, 'Gurke', gr=13)
    s += linie(150, -150, 150, -126, GRAU, 2) + f'<polygon points="136,-126 164,-126 178,-104 122,-104" fill="{GRAU}"/>' + kreis(150, -101, 7, '#fff3c4', GRAU, 1.2) + linie(90, -150, 210, -150, GRAU, 3)
    for dx in (-60, -30, 0, 30, 60):
        s += linie(150 + dx * 0.35, -88, 150 + dx * 0.75, -72, '#d9a400', 1.6)
    return svg(s + text(186, -112, 'Lampe', 'start', gr=13) + boden(-4, 304, 44), -8, -158, 308, 58, 'Eine rote Tomate und eine grüne Gurke liegen auf einem Tisch unter einer Lampe, die an der Decke hängt.')


def planck(lam, T):
    """Strahlung eines Körpers der Temperatur T (K) bei der Wellenlänge lam (m), auf das Maximum bezogen (Planck)."""
    f = lambda l: l ** -5 / (math.exp(min(700, 1.4388e-2 / (l * T))) - 1)
    return f(lam) / f(2.8978e-3 / T)


def f_strahlung():
    b, h = 270, 110
    X = lambda l: (math.log10(l * 1e6) + 1) / 3 * b
    s = f'<rect x="{X(380e-9):.1f}" y="{-h}" width="{X(780e-9) - X(380e-9):.1f}" height="{h}" fill="#f6e3a8"/>' + text((X(380e-9) + X(780e-9)) / 2, -h - 28, 'sichtbar', gr=13) + linie((X(380e-9) + X(780e-9)) / 2, -h - 23, (X(380e-9) + X(780e-9)) / 2, -h, GRAU, 1)
    for k in range(-1, 3):
        s += linie(X(10 ** (k - 6)), 0, X(10 ** (k - 6)), -h, '#ddd5c6', 1) + text(X(10 ** (k - 6)), 17, f'{10.0 ** k:g}', gr=13)
    s += pfeil(0, 0, b + 16, 0, TINTE, 1.6) + pfeil(0, 0, 0, -h - 16, TINTE, 1.6) + text(b + 16, 34, 'Wellenlänge <tspan font-style="italic">λ</tspan> [µm]', 'end') + text(-6, -h - 22, 'Strahlung', 'middle', gr=13)
    for T, farbe, n in ((5800, ORANGE, '1'), (288, ROT, '2')):
        p = [(X(l), -(h - 8) * planck(l, T)) for l in (10 ** (-7 + 3 * i / 150) for i in range(151))]
        s += '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in p) + f'" fill="none" stroke="{farbe}" stroke-width="2.8"/>'
        s += text(X(1e-6) + 8 if n == '1' else X(2.8978e-3 / T), -h - 6, 'Kurve ' + n, 'start' if n == '1' else 'middle', farbe, mehr=' font-weight="600"')
    return svg(s, -44, -h - 44, b + 24, 42, 'Strahlung über der Wellenlänge, jede Kurve auf ihr Maximum bezogen: Kurve 1 mit Maximum im sichtbaren Bereich, Kurve 2 mit Maximum um 10 Mikrometer.')


# Absorption dreier Gasproben, vereinfacht: im sichtbaren Licht, um 6 µm und um 15 µm (0 nichts, 1 schwach, 2 stark)
PROBEN = {'Probe 1': (0, 2, 1), 'Probe 2': (0, 0, 0), 'Probe 3': (0, 0, 2)}


def f_proben():
    s, spalten = '', ((70, 104), (182, 68), (258, 68))              # linker Rand und Breite
    for (x, b), kopf, unter in zip(spalten, ('0.4 bis 0.8 µm', 'um 6 µm', 'um 15 µm'), ('sichtbares Licht', 'Infrarot', 'Infrarot')):
        s += text(x + b / 2, -26, kopf, gr=14, mehr=' font-weight="600"') + text(x + b / 2, -10, unter, gr=13)
    for i, (n, a) in enumerate(PROBEN.items()):
        y = i * 44
        s += text(58, y + 23, n, 'end', mehr=' font-weight="600"')
        for (x, b), wie in zip(spalten, a):
            s += recht(x, y, b, 36, ('#fff', '#f0b9b3', '#c0483d')[wie], GRAU, 3, 1.2) + text(x + b / 2, y + 23, ('nichts', 'schwach', 'stark')[wie], gr=13, farbe='#fff' if wie == 2 else TINTE)
    return svg(s, -4, -44, 330, 128, 'Absorption von drei Gasproben. Probe 1: sichtbares Licht nichts, um 6 Mikrometer stark, um 15 Mikrometer schwach. Probe 2: überall nichts. Probe 3: nur um 15 Mikrometer, dort stark.')


def f_openair():
    s = recht(-4, -16, 82, 16, HOLZ, GRAU, 1) + linie(2, -16, 2, -96, GRAU, 4) + linie(72, -16, 72, -96, GRAU, 4) + f'<polygon points="-10,-94 37,-114 84,-94" fill="#d9c7a5" stroke="{GRAU}" stroke-width="1.6"/>'
    s += recht(60, -84, 10, 44, TINTE, TINTE, 2) + f'<g transform="translate(28 -16) scale(0.6)">{steht(0, (16, -66))}</g>'
    x = 250
    s += linie(x - 9, 0, x - 3, -92, GRAU, 3) + linie(x + 9, 0, x + 3, -92, GRAU, 3) + ''.join(linie(x - 8 + i, -i * 18 - 6, x + 8 - i, -i * 18 - 18, GRAU, 1.4) for i in range(5)) + recht(x - 8, -112, 16, 34, TINTE, TINTE, 2)
    for px in (120, 146, 172, 198, 278, 300):
        s += f'<g transform="translate({px} 0) scale(0.45)">{steht(0, None, -1)}</g>'
    s += linie(65, -40, 65, 26, FEIN, 1) + linie(x, 0, x, 26, FEIN, 1) + mass(65, x, 22, '') + text((65 + x) / 2, 40, '85 m') + text(37, -122, 'Bühne', gr=13) + text(x, -120, 'Turm', gr=13)
    return svg(s + boden(-16, 318), -20, -138, 322, 48, 'Bühne mit Lautsprecher, 85 m davor ein Turm mit einem zweiten Lautsprecher, dazwischen und dahinter Publikum.')


def f_boot():
    s = recht(0, 0, 300, 150, '#cfe3ee', 'none', 0) + f'<polygon points="0,132 60,140 130,130 210,142 300,134 300,156 0,156" fill="#b79a6b"/>' + linie(0, 0, 300, 0, BLAU, 1.6)
    s += f'<g transform="translate(128 -2) scale(0.62)">{steht(0, (20, -46))}</g>' + f'<path d="M92 -14 L208 -14 L196 9 L106 9 Z" fill="{HOLZ}" stroke="{TINTE}" stroke-width="1.6"/>' + recht(144, 9, 12, 6, TINTE, TINTE, 1)
    for x, y in ((118, 78), (142, 88), (166, 76), (186, 90), (134, 100), (160, 102)):
        s += f'<path d="M{x} {y} q8 -7 16 0 l6 -5 l0 10 l-6 -5 q-8 7 -16 0z" fill="{GRAU}"/>'
    s += f'<path d="M144 17 L110.6 133 M156 17 L191.2 139" stroke="{BLAU}" stroke-width="1.2" stroke-dasharray="5 4" fill="none"/>' + linie(156, 12, 214, 26, GRAU, 1.2) + text(218, 32, 'Fischfinder', 'start', gr=13)
    return svg(s + text(216, 92, 'Schwarm', 'start', gr=13) + text(250, 150, 'Seegrund', gr=13, farbe='#fff'), -4, -70, 304, 160, 'Boot mit Fischfinder über einem Fischschwarm, darunter der Seegrund. Nicht massstäblich.')


def f_radar():
    s = f'<polygon points="6,0 24,-58 50,-58 68,0" fill="#e6e2d8" stroke="{GRAU}" stroke-width="1.6"/>' + kreis(37, -76, 23, '#fff', GRAU) + recht(20, -62, 34, 6, GRAU, GRAU, 1)
    s += f'<path d="M240 -96 q-22 0 -20 18 q2 14 20 14 h48 q22 0 20 -18 q-2 -14 -20 -12 q-8 -20 -28 -16 q-14 2 -20 14z" fill="#c9ced6" stroke="{GRAU}" stroke-width="1.6"/>'
    for i in range(6):
        s += ''.join(linie(232 + i * 13 - k * 4, -56 + k * 17, 229 + i * 13 - k * 4, -46 + k * 17, BLAU, 2) for k in range(3))
    s += kurve(66, 196, -76, 5, 20, 0, LILA, 2) + pfeil(196, -76, 12, 0, LILA, 2)
    return svg(s + boden(-6, 312) + text(37, -106, 'Radar', gr=13) + text(262, -122, 'Regenwolke', gr=13), -10, -136, 316, 14, 'Ein Wetterradar sendet einen Impuls zu einer Regenwolke.')


def f_bruch():
    s = f'<polygon points="0,0 0,-92 34,-92 40,-64 62,-60 68,-32 92,-28 98,0" fill="#cfc6b4" stroke="{GRAU}" stroke-width="1.6"/>'
    s += f'<polygon points="50,-60 42,-82 56,-74 60,-94 68,-76 82,-88 78,-68 94,-66 80,-56 62,-60" fill="#f0a742" stroke="{ROT}" stroke-width="1.4"/>'
    s += recht(262, -34, 40, 34, '#fff', GRAU, 1) + f'<polygon points="256,-34 282,-52 308,-34" fill="#d9c7a5" stroke="{GRAU}" stroke-width="1.6"/>' + recht(276, -14, 12, 14, HOLZ, GRAU, 0) + linie(300, -40, 300, -66, GRAU, 2) + kreis(300, -69, 4.5, TINTE)
    s += text(282, -80, 'Messstation', gr=13) + text(84, -102, 'Sprengung', gr=13)
    s += f'<rect x="-10" y="0" width="330" height="46" fill="#dfd5c0"/>' + linie(-10, 0, 320, 0, GRAU, 2) + kurve(96, 236, 18, 5, 28, 0, BERNSTEIN, 2) + pfeil(236, 18, 14, 0, BERNSTEIN, 2) + text(166, 39, 'Bodenwelle', gr=13)
    for k in range(4):
        s += f'<path d="M{116 + 15 * k} -58 q9 15 0 30" fill="none" stroke="{BLAU}" stroke-width="2"/>'
    return svg(s + text(150, -66, 'Schall', gr=13, farbe=BLAU), -10, -114, 326, 48, 'Sprengung in einem Steinbruch, daneben eine Messstation. Eine Welle läuft durch den Boden, der Schall durch die Luft.')


def blatt(nm):
    """Absorption des Blattfarbstoffs, vereinfacht: zwei Maxima bei 430 und 662 nm (Glockenkurven, Höhen und Breiten gewählt)."""
    return 0.95 * math.exp(-((nm - 430) / 26) ** 2) + 0.75 * math.exp(-((nm - 662) / 18) ** 2) + 0.03


def f_pflanze():
    b, h = 270, 110
    X = lambda nm: (nm - 380) / 340 * b
    s = ''
    for a, e, f_ in ((380, 430, '#e2d3f0'), (430, 490, '#cfdcf5'), (490, 570, '#cfeacf'), (570, 600, '#f8f0c0'), (600, 640, '#fadfc0'), (640, 720, '#f5cdc9')):
        s += f'<rect x="{X(a):.1f}" y="{-h}" width="{X(e) - X(a) + 0.2:.1f}" height="{h}" fill="{f_}"/>'
    s += ''.join(text(X(k), 17, str(k), gr=13) + linie(X(k), 0, X(k), 4, TINTE, 1.2) for k in range(400, 701, 50))
    s += '<polyline points="' + ' '.join(f'{X(n):.1f},{-(h - 6) * blatt(n):.1f}' for n in range(380, 721, 2)) + f'" fill="none" stroke="{GRUEN}" stroke-width="2.8"/>'
    s += pfeil(0, 0, b + 16, 0, TINTE, 1.6) + pfeil(0, 0, 0, -h - 16, TINTE, 1.6) + text(b + 16, 34, 'Wellenlänge <tspan font-style="italic">λ</tspan> [nm]', 'end') + text(8, -h - 10, 'absorbierter Anteil', 'start')
    return svg(s, -22, -h - 28, b + 24, 42, 'Absorption eines Blattfarbstoffs über der Wellenlänge: hoch bei 430 nm und bei 662 nm, dazwischen im Grünen fast null.')


def f_kopfhoerer(T, titel):
    """Lärm und Gegenschall, der um 2.0 ms später kommt, dazu die Summe."""
    v = 360 * 2.0 / T
    summe = 2 if abs(v % 360) < 1 else 0
    k = [(0.2, T, 0, BLAU, '' if summe else 'Lärm', (1.0, 0.27)), (0.2, T, -v, ROT, 'Lärm und Kopfhörer' if summe else 'Kopfhörer', (4.0, -0.56) if summe else (3.0, 0.27))]
    f = welle(k + ([(0.4, T, 0, TINTE, 'Summe', (2.5, 0.46))] if summe else []), 8, 1, 0.6, 0.2, ('t', '', 'ms'), ('Δp', '', 'Pa'), alt=titel)
    return name(mit(f, '' if summe else linie(0, 0, 260, 0, TINTE, 3) + text(6 * 32.5, -28, 'Summe: null', mehr=' font-weight="600"')), titel)


def f_schlauchboot():
    s = kurve(0, 320, 0, 9, 80, 0, BLAU, 2.8)
    s += f'<g transform="translate(168 -13)"><rect x="-32" y="-8" width="62" height="15" rx="7.5" fill="#d9782d" stroke="{TINTE}" stroke-width="1.6"/><g transform="translate(-6 -5) scale(0.5)">{steht(0)}</g>'
    s += recht(-41, -18, 9, 26, GRAU, TINTE, 2) + linie(-37, 8, -37, 27, GRAU, 4) + linie(-37, 25, -44, 25, GRAU, 4) + '<ellipse cx="-45.5" cy="25" rx="2.2" ry="6.5" fill="' + TINTE + '"/>' + '</g>'
    s += pfeil(206, -46, 46, 0, GRUEN, 2.4) + zeichen(256, -41, 'v', farbe=GRUEN) + pfeil(80, -34, -40, 0, BLAU, 2.4) + zeichen(84, -29, 'c', farbe=BLAU)
    s += mass(20, 100, 28, '') + zeichen(60, 48, 'λ', anker='middle')
    return svg(s, -4, -76, 324, 56, 'Ein Schlauchboot fährt mit der Geschwindigkeit v nach rechts, die Wellen laufen ihm mit der Geschwindigkeit c entgegen.')


# ── Rechenhilfen für pruefung ─────────────────────────────────────────────────────────────────────
MIO_KM = 1e9 * m
LICHT, LUFT, WASSER = 3.00e8 * m / sek, 340 * m / sek, 1500 * m / sek      # stehen im Kopf der Seite


def gemessen(figur, was, linie_nr=0, y='cm'):
    """Periode oder Wellenlänge ('T') und Amplitude ('A') an der gezeichneten Linie: Abstand gleicher Nulldurchgänge und höchster Punkt."""
    px, py, x = re.search(r'data-welle="([^"]+)"', figur).group(1).split(';')
    p = [tuple(map(float, q.split(','))) for q in re.findall(r'<polyline points="([^"]+)"[^>]* data-sinus', figur)[linie_nr].split()]
    if was == 'A':
        return -min(q[1] for q in p) / float(py) * (EINHEIT[y] if y in EINHEIT else 1)
    auf = [a[0] + (b[0] - a[0]) * a[1] / (a[1] - b[1]) for a, b in zip(p, p[1:]) if a[1] > 0 >= b[1]]
    ab = [a[0] + (b[0] - a[0]) * a[1] / (a[1] - b[1]) for a, b in zip(p, p[1:]) if a[1] < 0 <= b[1]]
    n = auf if len(auf) > 1 else ab
    return round((n[1] - n[0]) / float(px), 3) * EINHEIT[x]


def urteil(x):
    return 'Richtig' if x else 'Falsch'


def vielfach(x, y):
    return VIELFACH[round((Q.von(x) / y).v, 6)]


def laufzeit(weg, c):
    """Zeit für einen Weg: Halbierungssuche, bis Tempo mal Zeit den Weg ergibt."""
    a, b = 0.0, 1e6
    for _ in range(90):
        x = (a + b) / 2
        a, b = (x, b) if (c * (x * sek)).v < Q.von(weg).v else (a, x)
    return a * sek


def in_einer_sekunde(c, lam):
    """Frequenz: Wie viele Wellenlängen ziehen in einer Sekunde vorbei?"""
    return (c * (1 * sek) / lam) / sek


def bewegung(s0, lam, nach):
    """Wohin geht der Punkt bei s0 als Nächstes? Momentbild A · sin(2π s / λ), nach = 1 rechts, -1 links; verglichen wird mit kurz danach."""
    y = lambda q: math.sin(2 * math.pi * q / lam)
    d = y(s0 - nach * 1e-4) - y(s0)
    return 'gar nicht' if abs(d) < 1e-6 else 'nach oben' if d > 0 else 'nach unten'


def nadel_wohin(t_ms):
    """Bewegung der Nadel zur Zeit t_ms: zwei Höhen kurz nacheinander, Startphase 90 Grad."""
    y = lambda x: math.sin(2 * math.pi * x / 80 + math.pi / 2)
    return 'nach oben' if y(t_ms + 0.1) > y(t_ms) else 'nach unten'


def ortsbild():
    """Welches der beiden Diagramme hat eine Ortsachse?"""
    return next(f'Diagramm {i}' for i, f in enumerate(f_zwei(), 1) if re.search(r'data-welle="[^"]*;m"', f))


def verschiebung():
    """Verschiebung der zweiten gezeichneten Linie gegen die erste: Abstand der ersten Berge."""
    f = f_kanal()
    px = float(re.search(r'data-welle="([^;]+);', f).group(1))
    berg = [min((tuple(map(float, q.split(','))) for q in p.split()), key=lambda q: (round(q[1], 1), q[0]))[0] for p in re.findall(r'<polyline points="([^"]+)"[^>]* data-sinus', f)]
    return round((berg[1] - berg[0]) / px) * m / 100


def berge(figur):
    """Orte der Berge der gezeichneten Linie (Achse in m oder s)."""
    px = float(re.search(r'data-welle="([^;]+);', figur).group(1))
    p = [tuple(map(float, q.split(','))) for q in re.search(r'<polyline points="([^"]+)"[^>]* data-sinus', figur).group(1).split()]
    return [round(b[0] / px, 2) * m for a, b, c in zip(p, p[1:], p[2:]) if a[1] > b[1] <= c[1]]


def transport():
    """Wandert die blaue Kugel K im Bild nach rechts? Verglichen werden ihre fünf gezeichneten Orte."""
    k = [float(x) for x in re.findall(r'<circle cx="([-\d.]+)"[^>]*fill="' + BLAU, f_kette())]
    kommt_an = max(abs(kette(8, 1 + u / 20)) for u in range(20)) > 0.9
    return 'beides' if max(k) - min(k) > 1 else 'Energie' if kommt_an else 'nichts'


def front_weg(abstand):
    """Weg der Front in einer Periode, an der Kette gezählt."""
    return max(i for i in range(13) if abs(kette(i, 1.0001)) > 0) * abstand


def anfang(i):
    """Bewegung der Kugel i kurz nach dem Eintreffen der Welle."""
    return 'nach oben, wie E am Anfang' if kette(i, i / N_KUGEL + 0.01) > 0 else 'nach unten, umgekehrt wie E'


def zeitbild(s0, lam):
    """Welches der drei Zeitdiagramme gehört zum Punkt s0 der Welle, die nach rechts läuft?"""
    y = lambda tau: math.sin(2 * math.pi * (s0 / lam - tau))
    for n, ph in ((1, 0), (2, 90), (3, 180)):
        if all(abs(y(u) - math.sin(2 * math.pi * u + math.radians(ph))) < 1e-9 for u in (0, 0.13, 0.4)):
            return f'Diagramm {n}'


def aenderung(c1, f1, c2, f2):
    """Was ändert sich beim Übergang? Aus Geschwindigkeit und Frequenz davor und danach."""
    n = [x for x, a, b in (('Frequenz', f1, f2), ('Geschwindigkeit', c1, c2), ('Wellenlänge', c1 / f1, c2 / f2)) if abs((a - b).v) > 1e-9 * abs(a.v)]
    return ' und '.join(n)


def wellenart(schwingung, ausbreitung=(1, 0)):
    """Längs oder quer: Skalarprodukt der beiden Richtungen."""
    return 'Längswelle' if abs(sum(a * b for a, b in zip(schwingung, ausbreitung))) > 0.5 else 'Querwelle'


def windung():
    """Bewegung einer Windung der Spiralfeder: Mittelwert und Richtung über eine Periode."""
    orte = [50 + 5.2 * math.sin(2 * math.pi * k / 20) for k in range(20)]
    wandert = abs(sum(orte) / 20 - 50) > 0.1
    return 'Sie wandert mit den Verdichtungen nach rechts.' if wandert else 'Sie schwingt nach links und rechts.'


def dichte():
    """Abstand der engsten Stellen in der gezeichneten Spiralfeder."""
    orte = [feder_x(i * 0.25) for i in range(601)]
    eng = [(orte[i] + orte[i + 1]) / 2 for i in range(1, 599) if orte[i + 1] - orte[i] < orte[i] - orte[i - 1] - 1e-12 and orte[i + 1] - orte[i] <= orte[i + 2] - orte[i + 1]]
    return round((eng[1] - eng[0]) * 2) / 2 * m / 100


MEDIUM = {'Vakuum': (), 'Gas': ('Teilchen',), 'fest': ('Teilchen',)}


def durch(welle_, stoff):
    """Kommt die Welle durch? Schall braucht Teilchen, Licht nicht (durchsichtige Stoffe vorausgesetzt)."""
    return welle_ == 'Licht' or 'Teilchen' in MEDIUM[stoff]


def was_kommt(stoff):
    return {(True, True): 'beides', (True, False): 'nur das Licht', (False, True): 'nur der Schall'}[durch('Licht', stoff), durch('Schall', stoff)]


def ton(was):
    """Höchster Ton: kürzeste Periode; lautester: grösste Amplitude, an den Figuren gemessen."""
    f = f_toene()
    return 'Ton ' + str(1 + (min if was == 'T' else max)(range(3), key=lambda i: Q.von(gemessen(f[i], was, y='')).v))


def anzeige(c_echt, c_geraet):
    """Angezeigter Abstand gegen den wirklichen, wenn das Gerät mit c_geraet rechnet."""
    d = 2 * m
    falsch = c_geraet * (2 * d / c_echt) / 2
    return 'zu klein' if falsch < d else 'zu gross' if falsch > d else 'richtig'


def knall(laenge, vorsprung, c):
    """Halbierungssuche: Abstand von Sensor 1, bei dem der Knall dort um vorsprung früher ankommt als bei Sensor 2."""
    a, b = 0.0, laenge.v / 2
    for _ in range(60):
        x = (a + b) / 2
        a, b = (a, x) if ((laenge - 2 * x * m) / c).v < vorsprung.v else (x, b)
    return a * m


def sprengung(c1, c2, spaeter):
    """Halbierungssuche: Entfernung, bei der die langsamere Welle um spaeter nach der schnelleren eintrifft."""
    a, b = 0.0, 1e5
    for _ in range(80):
        x = (a + b) / 2
        a, b = (x, b) if (x * m / c1 - x * m / c2).v < spaeter.v else (a, x)
    return a * m


def hoechste(*lam):
    """Text der Wellenlänge mit der höchsten Frequenz."""
    return max(lam, key=lambda x: (LICHT / (float(x.split()[0]) * EINHEIT[x.split()[1]])).v)


def luecken():
    """Namen der Lücken 1 bis 3 in der Figur."""
    orte = {'1': 1e-2, '2': 60e-9, '3': 1e-10}
    return ', '.join(bereich(orte[k]) for k in '123')


def sprung(art):
    """Absorption: Sprung hinauf. Kleinste Wellenlänge: grösste abgegebene Energie."""
    hoch = lambda p: STUFEN[SPRUENGE[p][1]] - STUFEN[SPRUENGE[p][0]]
    return next(p for p in SPRUENGE if hoch(p) > 0) if art == 'absorption' else min(SPRUENGE, key=hoch)


def photon(energie):
    """Was macht ein Photon mit dieser Energie bei einem Atom auf der Stufe 1?"""
    ziel = [n for n, e in STUFEN.items() if abs(e - STUFEN[1] - energie) < 1e-9 and n > 1]
    return f'Das Elektron springt auf die Stufe {ziel[0]}.' if ziel else 'Es wird nicht absorbiert.'


def streuung(art):
    """Wie verschieden sind die Richtungen von 200 Photonen? Spontan: zufällig, stimuliert: jedes wie sein Vorgänger."""
    z_, w_ = random.Random(1), [0.0]
    for _ in range(200):
        w_.append(w_[-1] if art == 'stimuliert' else z_.uniform(0, 2 * math.pi))
    return max(w_) - min(w_)


def aussehen(koerper, licht):
    """Farbe, wenn der Körper nur seine eigene Farbe zurückwirft (weiss: alle)."""
    farben = {'weiss': {'rot', 'grün', 'blau'}}
    zurueck = farben.get(koerper, {koerper}) & farben.get(licht, {licht})
    return 'dunkel, fast schwarz' if not zurueck else 'weiss' if len(zurueck) == 3 else zurueck.pop()


def lage(T):
    """Liegt das Maximum der Strahlung zwischen jenen von Sonne (5800 K) und Boden (288 K)?"""
    p = lambda x: max((10 ** (-7.5 + i / 400) for i in range(1600)), key=lambda l: planck(l, x))
    return 'zwischen Kurve 1 und Kurve 2' if p(5800) < p(T) < p(288) else 'links von Kurve 1' if p(T) <= p(5800) else 'rechts von Kurve 2'


def gipfel(T):
    return max((10 ** (-7.5 + i / 400) for i in range(1600)), key=lambda l: planck(l, T)) * m


def probe(was):
    """Stickstoff absorbiert nirgends, Treibhausgase absorbieren im Infrarot."""
    if was == 'Stickstoff':
        return next(n for n, a in PROBEN.items() if not any(a))
    n = [x[-1] for x, a in PROBEN.items() if any(a[1:])]
    return 'Proben ' + ' und '.join(n)


def durchsichtig():
    """Farbig sieht ein Gas aus, wenn es im Sichtbaren absorbiert."""
    return next((n for n, a in PROBEN.items() if a[0]), 'keine')


def kausal():
    """Reihenfolge der Schritte: Jeder Schritt braucht das Ergebnis eines früheren."""
    braucht, da, folge = {'A': 'Boden strahlt', 'B': 'Licht am Boden', 'C': '', 'D': 'aufgenommen'}, {''}, []
    gibt = {'A': 'aufgenommen', 'B': 'Boden strahlt', 'C': 'Licht am Boden', 'D': 'Boden wärmer'}
    while len(folge) < 4:
        k = next(k for k in braucht if k not in folge and braucht[k] in da)
        folge.append(k)
        da.add(gibt[k])
    return ' – '.join(folge)


TREIBHAUSGASE = {'Methan', 'Kohlendioxid', 'Wasserdampf', 'Lachgas', 'Ozon'}


def verstaerkt(**gase):
    """Welcher Vorgang bringt ein Treibhausgas in die Luft?"""
    return next(k for k, g_ in gase.items() if g_ in TREIBHAUSGASE)


def summe(T, versatz):
    """Grösste Druckschwankung, wenn dieselbe Welle um versatz später dazukommt (Amplitude 1)."""
    q = (versatz / T).v
    return max(abs(math.sin(2 * math.pi * u / 500) + math.sin(2 * math.pi * (u / 500 - q))) for u in range(500))


def treffer(c, v, lam):
    """Berge pro Sekunde unter dem Boot: in einer Minute gezählt, Boot und Berge bewegen sich (v positiv: den Wellen entgegen)."""
    return abs((c + v).v) * 60 / lam.v / 60 / sek


HILFEN = dict(MIO_KM=MIO_KM, LICHT=LICHT, LUFT=LUFT, WASSER=WASSER, gemessen=gemessen, urteil=urteil, vielfach=vielfach, laufzeit=laufzeit, in_einer_sekunde=in_einer_sekunde, bewegung=bewegung,
              LAMPE=LAMPE, nadel_wohin=nadel_wohin, ortsbild=ortsbild, verschiebung=verschiebung, berge=berge, transport=transport, durchsichtig=durchsichtig, front_weg=front_weg, anfang=anfang, zeitbild=zeitbild, aenderung=aenderung, wellenart=wellenart, windung=windung, dichte=dichte, durch=durch, was_kommt=was_kommt,
              ton=ton, anzeige=anzeige, knall=knall, sprengung=sprengung, hoechste=hoechste, luecken=luecken, bereich=bereich, sprung=sprung, photon=photon, streuung=streuung, aussehen=aussehen, lage=lage, gipfel=gipfel,
              probe=probe, kausal=kausal, verstaerkt=verstaerkt, summe=summe, treffer=treffer, blatt=blatt, STUFEN=STUFEN,
              f_nadel=f_nadel, f_zwei=f_zwei, f_punkt=f_punkt, f_kanal=f_kanal, f_seile=f_seile, f_toene=f_toene)


AUFGABEN = [

 # ══ A Schwingung und Welle: Kern ════════════════════════════════════════════════════════════════
 dict(id='ak1', abschnitt='A', kompetenz='6.1-1', stufe='kern', titel='Nadel der Nähmaschine', lernen='schwingung', figur=f_nadel(),
  auftrag=r'Die Nadelspitze einer Nähmaschine bewegt sich auf und ab. Das Diagramm zeigt ihre Auslenkung \(y\) aus der Mittellage. Bei jeder Schwingung entsteht ein Stich.', teile=[
  t(r'Lies die Periode und die Amplitude ab.', r'\(T = 80\;\text{ms}\), \(A = 15\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Die Periode ist die Zeit von einem Höchststand zum nächsten. Die Amplitude misst man von der Mittellage aus, nicht vom Tiefpunkt aus.</p>\[ T = 160\;\text{ms} - 80\;\text{ms} = 80\;\text{ms} \]\[ A = 15\;\text{mm} \]<p>Vom Tiefpunkt bis zum Höchststand sind es zwei Amplituden, also \(30\;\text{mm}\).</p>',
    "(gemessen(f_nadel(), 'T'), gemessen(f_nadel(), 'A', y='mm'))", werte=dict(T='80*ms', A='15*mm'), figur_loesung=f_nadel(True)),
  w(r'Wohin bewegt sich die Nadel bei \(t = 50\;\text{ms}\)?', WOHIN, 'nach oben',
    r'<p>Bei \(40\;\text{ms}\) war sie ganz unten, bei \(80\;\text{ms}\) wird sie ganz oben sein. Dazwischen steigt die Linie, also bewegt sich die Nadel nach oben. Dass sie bei \(50\;\text{ms}\) noch unter der Mittellage ist, spielt keine Rolle.</p>', 'nadel_wohin(50)'),
  t(r'Wie gross ist die Frequenz, und wie viele Stiche näht die Maschine in einer Minute?', r'\(f = 12.5\;\text{Hz}\), \(750\) Stiche',
    r'<p><strong>Ansatz:</strong> Die Frequenz ist der Kehrwert der Periode. Mit \(80\;\text{ms} = 0.080\;\text{s}\):</p>\[ f = \frac{1}{T} = \frac{1}{0.080\;\text{s}} = 12.5\;\text{Hz} \]<p>Das sind 12.5 Stiche pro Sekunde, in \(60\;\text{s}\) also</p>\[ 12.5\;\text{Hz} \cdot 60\;\text{s} = 750 \]',
    "(1/gemessen(f_nadel(), 'T'), minute/gemessen(f_nadel(), 'T'))", werte=dict(T='80*ms', f='1/(80*ms)')),
 ]),

 dict(id='ak2', abschnitt='A', kompetenz='6.1-1', stufe='kern', titel='Welle hinter dem Kursschiff', lernen='bilder', figur=f_zwei(),
  auftrag=r'Ein Kursschiff ist vorbeigefahren, nun läuft seine Welle über den See. Beide Diagramme gehören zu dieser Welle, \(y\) ist die Höhe über dem ruhigen Wasser.', teile=[
  w(r'Welches Diagramm zeigt das Wasser so, wie es auf einem Foto aussieht?', ('Diagramm 1', 'Diagramm 2', 'beide'), 'Diagramm 2',
    r'<p>Ein Foto zeigt viele Orte zur gleichen Zeit. Auf der waagrechten Achse muss darum der Ort \(s\) stehen. Diagramm 1 zeigt nur eine einzige Stelle im See, dafür im Lauf der Zeit. Die Linien sehen ähnlich aus, bedeuten aber etwas anderes.</p>', 'ortsbild()'),
  t(r'Wie viel höher als ein Tal ist ein Wellenberg, und wie weit ist es von Berg zu Berg?', r'\(h = 40\;\text{cm}\), \(\lambda = 25\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Die Amplitude \(A = 20\;\text{cm}\) misst man ab dem ruhigen Wasser. Vom Tal bis zum Berg sind es zwei Amplituden:</p>\[ h = 2 \cdot A = 2 \cdot 20\;\text{cm} = 40\;\text{cm} \]<p>Der Abstand der Berge ist die Wellenlänge. Sie steht nur im Diagramm mit der Ortsachse:</p>\[ \lambda = 35\;\text{m} - 10\;\text{m} = 25\;\text{m} \]',
    "(2*gemessen(f_zwei()[1], 'A'), gemessen(f_zwei()[1], 'T'))", werte={'lambda': '25*m', 'A': '20*cm', 'h': '40*cm'}, figur_loesung=f_zwei(True)[1]),
  t(r'Jemand lässt sich auf einer Luftmatratze treiben. Wie lange dauert es vom höchsten bis zum tiefsten Punkt, und wie gross ist die Frequenz?', r'\(t = 2.0\;\text{s}\), \(f = 0.25\;\text{Hz}\)',
    r'<p><strong>Ansatz:</strong> Zeiten stehen im Diagramm mit der Zeitachse. Von Höchststand zu Höchststand dauert es eine Periode, bis zum Tiefpunkt nur die Hälfte.</p>\[ T = 6\;\text{s} - 2\;\text{s} = 4.0\;\text{s} \]\[ t = \frac{T}{2} = \frac{4.0\;\text{s}}{2} = 2.0\;\text{s} \]\[ f = \frac{1}{T} = \frac{1}{4.0\;\text{s}} = 0.25\;\text{Hz} \]',
    "(gemessen(f_zwei()[0], 'T')/2, 1/gemessen(f_zwei()[0], 'T'))", werte=dict(T='4.0*s', t='2.0*s', f='0.25*Hz'), figur_loesung=f_zwei(True)[0]),
 ]),

 dict(id='ak3', abschnitt='A', kompetenz='6.1-1, 6.1-3', stufe='kern', titel='Wellen auf der Slackline', lernen='bilder', figur=f_slackline(),
  auftrag=r'Jemand wippt am rechten Ende einer langen Slackline. Die Welle läuft im Bild nach links. P, Q und R sind Klebestreifen auf dem Band. Wohin bewegen sie sich gerade in diesem Augenblick?', teile=[
  w(r'Streifen P', WOHIN, 'nach oben', r'<p><strong>Ansatz:</strong> Zeichne die Welle ein kleines Stück weiter links nochmals ein und vergleiche die Höhe an derselben Stelle.</p><p>Der Berg, der jetzt bei \(1\;\text{m}\) steht, kommt auf P zu. P bewegt sich nach oben. Nach links bewegt sich P nicht.</p>', 'bewegung(0.5, 4, -1)'),
  w(r'Streifen Q', WOHIN, 'gar nicht', r'<p>Q steckt in einem Tal und kehrt gerade um. In diesem Augenblick steht der Streifen still, danach geht es aufwärts.</p>', 'bewegung(3, 4, -1)'),
  w(r'Streifen R', WOHIN, 'nach unten', r'<p>Der Berg von \(5\;\text{m}\) ist an R schon vorbei, von rechts kommt das nächste Tal. R bewegt sich nach unten.</p><p>P und R sind gerade gleich hoch, bewegen sich aber entgegengesetzt.</p>', 'bewegung(5.5, 4, -1)'),
 ]),

 dict(id='ak4', abschnitt='A', kompetenz='6.1-3, 6.1-1', stufe='kern', titel='Motor am Gummiseil', lernen='entstehung', figur=f_erreger(),
  auftrag=r'Ein Motor bewegt das linke Ende eines Gummiseils auf und ab. Der Schaumstoff rechts schluckt die Welle. Das Seil bleibt immer gleich gespannt, darum läuft jede Welle gleich schnell darüber.', teile=[
  w(r'Der Motor schwingt jetzt mit der doppelten Frequenz. Die Periode ist …', FAKTOR, 'halb so gross', r'<p>Der Motor gibt den Takt vor, und jeder Punkt des Seils übernimmt ihn. Bei doppelt so vielen Schwingungen pro Sekunde dauert eine nur halb so lange: \(T = \frac{1}{f}\).</p>', 'vielfach(1/(6*Hz), 1/(3*Hz))', werte=dict(f='(3*Hz)', T='1/(3*Hz)')),
  w(r'Wie gross ist bei der doppelten Frequenz die Wellenlänge?', FAKTOR, 'halb so gross', r'<p>In einer Periode kommt die Welle genau eine Wellenlänge weit. Die Periode ist halb so lang, die Geschwindigkeit gleich. Also schafft die Welle in dieser Zeit nur den halben Weg.</p>', 'vielfach((6*m/s)*(1/(6*Hz)), (6*m/s)*(1/(3*Hz)))'),
  w(r'Zurück zur alten Frequenz, aber der Motor schlägt doppelt so weit aus. Die Wellenlänge ist …', FAKTOR, 'gleich gross', r'<p>Doppelt so gross wird nur die Amplitude. Die Wellenlänge hängt von der Periode und von der Geschwindigkeit ab, und beide sind gleich geblieben.</p>', 'vielfach((6*m/s)*(1/(3*Hz)), (6*m/s)*(1/(3*Hz)))'),
 ]),

 dict(id='ak5', abschnitt='A', kompetenz='6.1-3, 6.1-1', stufe='kern', titel='Kugel um Kugel', lernen='entstehung', figur=f_kette(),
  auftrag=r'Kugeln im Abstand von \(5.0\;\text{cm}\) sind mit elastischen Fäden verbunden. Die Kugel E wird ab \(t = 0\) auf und ab bewegt. Das Bild zeigt die Kette zu fünf Zeitpunkten.', teile=[
  w(r'Wie bewegt sich die Kugel K zuerst, wenn die Welle bei ihr ankommt?', ('nach oben, wie E am Anfang', 'nach unten, umgekehrt wie E', 'nach rechts, mit der Welle'), 'nach oben, wie E am Anfang',
    r'<p>Jede Kugel zieht über den Faden die nächste mit. Darum macht jede dieselbe Bewegung wie E, nur später. E ging zuerst nach oben, also geht auch K zuerst nach oben. Im untersten Bild sieht man das an der Kugel links von K: Sie ist schon oben.</p>', 'anfang(8)'),
  t(r'Bei \(t = 0.4\;\text{s}\) hat E genau eine Schwingung gemacht. Wie gross ist die Wellenlänge?', r'\(\lambda = 40\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> In einer Periode kommt die Welle eine Wellenlänge weit. Sie hat gerade K erreicht, das sind 8 Abstände.</p>\[ \lambda = 8 \cdot 5.0\;\text{cm} = 40\;\text{cm} \]<p>Zähle die Abstände, nicht die Kugeln: Von E bis K sind es 9 Kugeln, aber 8 Abstände.</p>', 'front_weg(5.0*cm)', werte={'lambda': '40*cm'}),
  t(r'Wie schnell läuft die Welle über die Kette?', r'\(c = 1.0\;\text{m/s}\)', r'<p><strong>Ansatz:</strong> Weg durch Zeit: eine Wellenlänge in einer Periode.</p>\[ c = \frac{\lambda}{T} \]\[ c = \frac{0.40\;\text{m}}{0.40\;\text{s}} = 1.0\;\text{m/s} \]<p>Kontrolle im Bild: Nach \(0.2\;\text{s}\) ist die Welle 4 Abstände weit, also \(20\;\text{cm}\).</p>',
    'front_weg(5.0*cm)/(0.4*s)', werte={'lambda': '0.40*m', 'T': '0.40*s', 'c': '1.0*m/s'}),
  w(r'Was kommt mit der Welle bei K an?', ('Kugeln', 'Energie', 'beides'), 'Energie', r'<p>Jede Kugel bleibt an ihrem Platz in der Kette und schwingt nur auf und ab. Weitergegeben wird die Bewegung und damit Energie. Eine Welle transportiert Energie, aber keine Materie.</p>', 'transport()'),
 ]),

 # ══ A Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='av1', abschnitt='A', kompetenz='6.1-1', stufe='vertiefung', titel='Vom Foto zum Zeitverlauf', figur=paarweise(f_punkt()),
  auftrag=r'Eine Welle läuft nach rechts, ihre Periode ist \(0.80\;\text{s}\). Das Momentbild zeigt sie zur Zeit \(t = 0\).', teile=[
  w(r'Welches Zeitdiagramm gehört zum Punkt P?', ('Diagramm 1', 'Diagramm 2', 'Diagramm 3'), 'Diagramm 3',
    r'<p>P startet in der Mittellage, das passt zu Diagramm 1 und 3. Nun entscheidet die Richtung: Die Welle läuft nach rechts, also kommt bei P als Nächstes an, was jetzt links von P liegt. Dort ist ein Tal. P bewegt sich zuerst nach unten, wie in Diagramm 3.</p><p>Diagramm 1 sieht dem Momentbild ähnlicher, ist aber gerade darum eine Falle.</p>', 'zeitbild(2, 2)'),
  t(r'Zeichne das Momentbild zur Zeit \(t = 0.20\;\text{s}\). Wo stehen jetzt die Berge?', r'\(1.0\;\text{m}\), \(3.0\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> In einer Periode kommt die Welle eine Wellenlänge weit, \(\lambda = 2.0\;\text{m}\). Vergangen ist ein Viertel der Periode:</p>\[ \frac{0.20\;\text{s}}{0.80\;\text{s}} = \frac{1}{4} \]\[ \Delta s = \frac{\lambda}{4} = 0.50\;\text{m} \]<p>Die ganze Linie rückt um \(0.50\;\text{m}\) nach rechts. Die Berge von \(0.5\;\text{m}\) und \(2.5\;\text{m}\) stehen jetzt bei \(1.0\;\text{m}\) und \(3.0\;\text{m}\) (rot).</p>',
    "tuple(b + gemessen(f_punkt()[0], 'T')*(0.20*s)/(0.80*s) for b in berge(f_punkt()[0]))", werte={'lambda': '2.0*m', 'Ds': '0.50*m'}, figur_loesung=f_foto(0, -90, 'Momentbild bei t = 0 (blau) und eine Viertelperiode später (rot), um 0.5 m nach rechts verschoben.')),
  t(r'Wann ist P zum ersten Mal ganz oben?', r'\(t = 0.60\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> P geht zuerst nach unten. Bis zum Tief vergeht eine Viertelperiode, bis zurück zur Mittellage eine halbe, bis ganz nach oben drei Viertel.</p>\[ t = \frac{3}{4} \cdot T \]\[ t = \frac{3}{4} \cdot 0.80\;\text{s} = 0.60\;\text{s} \]<p>Kontrolle: Der Berg von \(0.5\;\text{m}\) muss bis P noch \(1.5\;\text{m}\) laufen, das sind drei Viertel der Wellenlänge.</p>',
    'berge(f_punkt()[3])[0]*(s/m)', werte=dict(T='0.80*s', t='0.60*s')),
 ]),

 # ══ B Wellengleichung: Kern ═════════════════════════════════════════════════════════════════════
 dict(id='bk1', abschnitt='B', kompetenz='6.1-1', stufe='kern', titel='Orgel, Pfütze, Weizenfeld', lernen='gleichung',
  auftrag=r'Berechne die gesuchte Grösse.', teile=[
  t(r'Eine Orgelpfeife erzeugt in der Luft einen Ton mit \(85\;\text{Hz}\). Wie gross ist die Wellenlänge?', r'\(\lambda = 4.0\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Wellengleichung, nach der Wellenlänge umgestellt.</p>\[ c = \lambda \cdot f \]\[ \lambda = \frac{c}{f} \]\[ \lambda = \frac{340\;\text{m/s}}{85\;\text{Hz}} = 4.0\;\text{m} \]<p>Weil \(1\;\text{Hz} = \frac{1}{\text{s}}\) ist, bleibt die Einheit Meter übrig.</p>', 'LUFT*(1/(85*Hz))', werte={'lambda': '4.0*m', 'f': '85*Hz', 'c': '340*m/s'}),
  t(r'Ein Käfer zappelt in einer Pfütze. Die kleinen Wellen laufen mit \(24\;\text{cm/s}\), von Berg zu Berg sind es \(1.5\;\text{cm}\). Mit welcher Frequenz zappelt er?', r'\(f = 16\;\text{Hz}\)',
    r'<p><strong>Ansatz:</strong> Wellengleichung, nach der Frequenz umgestellt.</p>\[ f = \frac{c}{\lambda} \]\[ f = \frac{24\;\text{cm/s}}{1.5\;\text{cm}} = 16\;\text{Hz} \]<p>Beide Angaben stehen in Zentimetern, darum muss man hier nicht umrechnen.</p>', 'in_einer_sekunde(24*cm/s, 1.5*cm)', werte={'lambda': '1.5*cm', 'f': '16*Hz', 'c': '24*cm/s'}),
  t(r'Wind lässt ein Weizenfeld wogen. Ein Halm braucht für eine Schwingung \(1.6\;\text{s}\), die Wellenberge sind \(8.0\;\text{m}\) auseinander. Wie schnell laufen sie über das Feld?', r'\(c = 5.0\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Gegeben ist die Periode, nicht die Frequenz. In einer Periode läuft die Welle eine Wellenlänge weit.</p>\[ c = \frac{\lambda}{T} \]\[ c = \frac{8.0\;\text{m}}{1.6\;\text{s}} = 5.0\;\text{m/s} \]', '8.0*m*(1/(1.6*s))', werte={'lambda': '8.0*m', 'T': '1.6*s', 'c': '5.0*m/s'}),
 ]),

 dict(id='bk2', abschnitt='B', kompetenz='6.1-1', stufe='kern', titel='Zwei Fotos im Wellenkanal', lernen='bilder', figur=f_kanal(),
  auftrag=r'Eine Wasserwelle läuft nach rechts durch einen Versuchskanal. Foto 2 entsteht \(0.25\;\text{s}\) nach Foto 1. In dieser Zeit kommt die Welle weniger als eine Wellenlänge weit.', teile=[
  t(r'Wie schnell läuft die Welle?', r'\(c = 0.80\;\text{m/s}\)', r'<p><strong>Ansatz:</strong> Verschiebung durch Zeit. Der Berg von \(20\;\text{cm}\) steht im zweiten Foto bei \(40\;\text{cm}\).</p>\[ \Delta s = 40\;\text{cm} - 20\;\text{cm} = 20\;\text{cm} \]\[ c = \frac{\Delta s}{\Delta t} = \frac{0.20\;\text{m}}{0.25\;\text{s}} = 0.80\;\text{m/s} \]',
    'verschiebung()/(0.25*s)', werte=dict(Ds='20*cm', Dt='0.25*s', c='0.80*m/s'), figur_loesung=f_kanal(True)),
  t(r'Mit welcher Frequenz arbeitet die Wellenmaschine?', r'\(f = 1.0\;\text{Hz}\)', r'<p><strong>Ansatz:</strong> Die Wellenlänge steht in jedem der beiden Fotos: von Berg zu Berg.</p>\[ \lambda = 100\;\text{cm} - 20\;\text{cm} = 80\;\text{cm} \]\[ f = \frac{c}{\lambda} = \frac{0.80\;\text{m/s}}{0.80\;\text{m}} = 1.0\;\text{Hz} \]'
    r'<p>Kontrolle: Die Welle hat sich um ein Viertel der Wellenlänge verschoben, also ist ein Viertel der Periode vergangen. Die Periode ist \(4 \cdot 0.25\;\text{s} = 1.0\;\text{s}\).</p>', "1/(0.25*s*gemessen(f_kanal(), 'T')/verschiebung())", werte={'lambda': '80*cm', 'c': '0.80*m/s', 'f': '1.0*Hz'}),
 ]),

 dict(id='bk3', abschnitt='B', kompetenz='6.1-1', stufe='kern', titel='Aussagen zur Wellengleichung', lernen='gleichung',
  auftrag=r'Richtig oder falsch? Begründe mit \(c = \lambda \cdot f\) oder mit einem Beispiel.', teile=[
  w(r'Ein hoher Ton kommt in der Luft schneller an als ein tiefer.', RF, 'Falsch', r'<p>Das Medium bestimmt die Geschwindigkeit. In derselben Luft laufen alle Töne gleich schnell. Bei der höheren Frequenz ist dafür die Wellenlänge kleiner. Sonst würde ein Orchester von weit weg durcheinander klingen.</p>', 'urteil(100*m/LUFT < 100*m/LUFT)'),
  w(r'Zwei Wellen mit gleicher Wellenlänge haben auch dieselbe Frequenz.', RF, 'Falsch', r'<p>Das gilt nur, wenn sie gleich schnell sind. Beispiel mit \(\lambda = 1\;\text{m}\): Schall in Luft hat dann \(340\;\text{Hz}\), Schall in Wasser aber \(1500\;\text{Hz}\).</p>', 'urteil(abs((in_einer_sekunde(LUFT, 1*m) - in_einer_sekunde(WASSER, 1*m)).v) < 1)', werte={'lambda': '1*m'}),
  w(r'Auf demselben Seil gehört zur dreifachen Frequenz ein Drittel der Wellenlänge.', RF, 'Richtig', r'<p>Das Seil bestimmt die Geschwindigkeit, sie bleibt gleich. Damit das Produkt \(\lambda \cdot f\) gleich bleibt, muss die Wellenlänge durch 3 geteilt werden, wenn die Frequenz mal 3 genommen wird.</p>', 'urteil(abs((3*((6*m/s)/(9*Hz)) - (6*m/s)/(3*Hz)).v) < 1e-9)', werte={'lambda': '(2*m)', 'f': '(3*Hz)'}),
 ]),

 dict(id='bk4', abschnitt='B', kompetenz='6.1-1, 6.1-3', stufe='kern', titel='Bohrlärm in der Wand', lernen='medium', figur=f_wand(),
  auftrag=r'Eine Schlagbohrmaschine erregt eine Betonwand mit \(850\;\text{Hz}\). In Beton läuft der Schall mit \(3655\;\text{m/s}\). Auf der anderen Seite geht er in die Luft über.', beleg='Schallgeschwindigkeit in Beton: Wikipedia', werte=dict(f='850*Hz', c_Beton='3655*m/s'), teile=[
  t(r'Wie gross ist die Wellenlänge im Beton?', r'\(\lambda_{\text{Beton}} = 4.30\;\text{m}\)', r'<p><strong>Ansatz:</strong> Wellengleichung mit der Geschwindigkeit im Beton.</p>\[ \lambda_{\text{Beton}} = \frac{c_{\text{Beton}}}{f} \]\[ \lambda_{\text{Beton}} = \frac{3655\;\text{m/s}}{850\;\text{Hz}} = 4.30\;\text{m} \]', '3655*m/s*(1/(850*Hz))', werte=dict(lambda_Beton='4.30*m')),
  w(r'Was ändert sich, wenn der Schall vom Beton in die Luft übergeht?', ('nur die Geschwindigkeit', 'Frequenz und Geschwindigkeit', 'Geschwindigkeit und Wellenlänge', 'Frequenz und Wellenlänge'), 'Geschwindigkeit und Wellenlänge',
    r'<p>Die Wand schwingt \(850\)-mal in der Sekunde und stösst die Luft genauso oft an. Die Frequenz bleibt also gleich. Die Luft bestimmt eine neue Geschwindigkeit, und mit \(\lambda = \frac{c}{f}\) ändert sich auch die Wellenlänge.</p>', 'aenderung(3655*m/s, 850*Hz, LUFT, 850*Hz)', werte={'c': '(340*m/s)', 'lambda': '(0.40*m)', 'f': '850*Hz'}),
  t(r'Wie gross ist die Wellenlänge im Zimmer des Nachbarn?', r'\(\lambda_{\text{Luft}} = 0.40\;\text{m}\)', r'<p><strong>Ansatz:</strong> gleiche Frequenz, Geschwindigkeit in Luft.</p>\[ \lambda_{\text{Luft}} = \frac{c_{\text{Luft}}}{f} \]\[ \lambda_{\text{Luft}} = \frac{340\;\text{m/s}}{850\;\text{Hz}} = 0.40\;\text{m} \]<p>In der Luft ist die Welle rund elfmal kürzer als im Beton, weil der Schall rund elfmal langsamer ist. Der Nachbar hört trotzdem denselben Ton.</p>', 'laufzeit(3655*m/s/(850*Hz), 3655*m/s)*LUFT', werte=dict(c_Luft='340*m/s', lambda_Luft='0.40*m')),
 ]),

 dict(id='bk5', abschnitt='B', kompetenz='6.1-1, 6.1-3', stufe='kern', titel='Seiltraining', lernen='gleichung', figur=f_fitness(),
  auftrag=r'Im Fitnessraum schwingt jemand das Ende eines schweren Seils auf und ab. Die Welle läuft mit \(6.0\;\text{m/s}\) zur Wand. Das Bild ist ein Foto: Auf \(9.0\;\text{m}\) Seil liegen genau drei Wellenlängen. Die Welle, die von der Wand zurückkommt, ist vernachlässigt.', werte=dict(c='6.0*m/s'), teile=[
  t(r'Wie oft pro Sekunde schwingt die Hand auf und ab?', r'\(f = 2.0\;\text{Hz}\)', r'<p><strong>Ansatz:</strong> Die Wellenlänge kommt aus dem Bild, die Frequenz aus der Wellengleichung.</p>\[ \lambda = \frac{9.0\;\text{m}}{3} = 3.0\;\text{m} \]\[ f = \frac{c}{\lambda} \]\[ f = \frac{6.0\;\text{m/s}}{3.0\;\text{m}} = 2.0\;\text{Hz} \]<p>Die Hand macht also zwei ganze Schwingungen pro Sekunde.</p>', 'in_einer_sekunde(6.0*m/s, 9.0*m/3)', werte={'lambda': '3.0*m', 'f': '2.0*Hz'}),
  t(r'Jetzt schwingt die Hand mit \(3.0\;\text{Hz}\). Wie viele Wellenlängen liegen nun auf dem Seil?', r'\(n = 4.5\)', r'<p><strong>Ansatz:</strong> Das Seil ist dasselbe, also bleibt die Geschwindigkeit gleich. Die Wellenlänge wird kürzer.</p>\[ \lambda = \frac{c}{f} \]\[ \lambda = \frac{6.0\;\text{m/s}}{3.0\;\text{Hz}} = 2.0\;\text{m} \]\[ n = \frac{9.0\;\text{m}}{2.0\;\text{m}} = 4.5 \]<p>Kontrolle: Die Frequenz ist anderthalbmal so gross wie vorher, und statt 3 passen jetzt \(4.5\) Wellenlängen auf das Seil.</p>', 'laufzeit(9.0*m, 6.0*m/s)*(3.0*Hz)', werte={'lambda': '2.0*m', 'f': '3.0*Hz', 'n': '4.5'}),
 ]),

 # ══ B Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='bv1', abschnitt='B', kompetenz='6.1-1', stufe='vertiefung', titel='Zwei Seile verknotet', figur=f_seile(),
  auftrag=r'Zwei verschiedene Seile sind bei \(s = 1.8\;\text{m}\) verknotet. Eine Welle läuft von links über den Knoten. Auf Seil 1 ist sie \(4.5\;\text{m/s}\) schnell. Am Knoten zurückgeworfene Wellen sind vernachlässigt.', werte=dict(c_1='4.5*m/s', c_2='3.0*m/s'), teile=[
  t(r'Wie schnell läuft die Welle auf Seil 2?', r'\(c_2 = 3.0\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Der Knoten schwingt für beide Seile gleich oft. Die Frequenz ist auf beiden Seilen gleich.</p>\[ f = \frac{c_1}{\lambda_1} = \frac{c_2}{\lambda_2} \]<p>Aus dem Bild: Auf \(1.8\;\text{m}\) liegen links zwei, rechts drei Wellenlängen.</p>\[ \lambda_1 = \frac{1.8\;\text{m}}{2} = 0.90\;\text{m} \]\[ \lambda_2 = \frac{1.8\;\text{m}}{3} = 0.60\;\text{m} \]\[ c_2 = c_1 \cdot \frac{\lambda_2}{\lambda_1} \]\[ c_2 = 4.5\;\text{m/s} \cdot \frac{0.60\;\text{m}}{0.90\;\text{m}} = 3.0\;\text{m/s} \]',
    "4.5*m/s*gemessen(f_seile(), 'T', 1)/gemessen(f_seile(), 'T', 0)", werte=dict(lambda_1='0.90*m', lambda_2='0.60*m', f='(5.0*Hz)')),
  t(r'Die Hand schwingt jetzt langsamer. Auf Seil 2 beträgt die Wellenlänge nun \(0.90\;\text{m}\). Wie gross ist sie auf Seil 1, und wie gross ist die Frequenz?', r'\(\lambda_1 = 1.35\;\text{m}\), \(f \approx 3.33\;\text{Hz}\)',
    r'<p><strong>Ansatz:</strong> Die Geschwindigkeiten gehören zu den Seilen und bleiben gleich. Zuerst die Frequenz aus Seil 2:</p>\[ f = \frac{c_2}{\lambda_2} \]\[ f = \frac{3.0\;\text{m/s}}{0.90\;\text{m}} \approx 3.33\;\text{Hz} \]\[ \lambda_1 = \frac{c_1}{f} \]\[ \lambda_1 = \frac{4.5\;\text{m/s}}{3.333\;\text{Hz}} = 1.35\;\text{m} \]<p>Auf Seil 1 ist die Wellenlänge bei jeder Frequenz anderthalbmal so gross wie auf Seil 2.</p>',
    "(0.90*m*gemessen(f_seile(), 'T', 0)/gemessen(f_seile(), 'T', 1), 4.5*m/s/(1.5*0.90*m))", werte=dict(lambda_2='0.90*m', lambda_1='1.35*m', f='3.0*m/s/(0.90*m)')),
 ]),

 dict(id='bv2', abschnitt='B', kompetenz='6.1-1', stufe='vertiefung', titel='Zu langsame Kamera',
  auftrag=r'Eine Kamera macht alle \(0.50\;\text{s}\) ein Bild einer Wasserwelle, die nach rechts läuft. Die Wellenlänge ist \(40\;\text{cm}\). Von Bild zu Bild scheint das Muster um \(10\;\text{cm}\) nach rechts zu rücken. Alle Berge sehen gleich aus.', werte={'lambda': '40*cm', 'Dt': '0.50*s'}, teile=[
  t(r'Welches sind die drei kleinsten Geschwindigkeiten, die zu den Bildern passen?', r'\(c_1 = 0.20\;\text{m/s}\), \(c_2 = 1.0\;\text{m/s}\), \(c_3 = 1.8\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Weil alle Berge gleich aussehen, kann die Welle zwischen zwei Bildern zusätzlich eine, zwei oder mehr ganze Wellenlängen weitergelaufen sein.</p>\[ s_1 = 10\;\text{cm} \]\[ s_2 = 10\;\text{cm} + 40\;\text{cm} = 50\;\text{cm} \]\[ s_3 = 10\;\text{cm} + 2 \cdot 40\;\text{cm} = 90\;\text{cm} \]<p>Jeden Weg durch \(\Delta t = 0.50\;\text{s}\) teilen:</p>\[ c_1 = \frac{0.10\;\text{m}}{0.50\;\text{s}} = 0.20\;\text{m/s} \]\[ c_2 = \frac{0.50\;\text{m}}{0.50\;\text{s}} = 1.0\;\text{m/s} \]\[ c_3 = \frac{0.90\;\text{m}}{0.50\;\text{s}} = 1.8\;\text{m/s} \]',
    'tuple((10*cm + n*40*cm)/(0.50*s) for n in (0, 1, 2))', werte=dict(s_1='10*cm', s_2='50*cm', s_3='90*cm', c_1='0.20*m/s', c_2='1.0*m/s', c_3='1.8*m/s')),
  t(r'Ein Seerosenblatt schwingt zwischen zwei- und dreimal pro Sekunde. Wie schnell ist die Welle wirklich?', r'\(c = 1.0\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> zu jeder Geschwindigkeit die Frequenz \(f = \frac{c}{\lambda}\) berechnen.</p>\[ f_1 = \frac{0.20\;\text{m/s}}{0.40\;\text{m}} = 0.50\;\text{Hz} \]\[ f_2 = \frac{1.0\;\text{m/s}}{0.40\;\text{m}} = 2.5\;\text{Hz} \]\[ f_3 = \frac{1.8\;\text{m/s}}{0.40\;\text{m}} = 4.5\;\text{Hz} \]<p>Nur \(2.5\;\text{Hz}\) passt zum Seerosenblatt. Damit ist</p>\[ c = 1.0\;\text{m/s} \]',
    'next(c for c in ((10*cm + n*40*cm)/(0.50*s) for n in range(9)) if 2 < (c/(40*cm)).v < 3)', werte=dict(c='1.0*m/s', f='2.5*Hz', f_1='0.50*Hz', f_2='2.5*Hz', f_3='4.5*Hz')),
 ]),

 # ══ C Mechanische Wellen und Schall: Kern ═══════════════════════════════════════════════════════
 dict(id='ck1', abschnitt='C', kompetenz='6.1-2', stufe='kern', titel='Quer oder längs?', lernen='quer',
  auftrag=r'Ordne zu. Überlege zuerst, was schwingt und in welche Richtung sich die Welle ausbreitet.', teile=[
  w(r'Jemand zupft eine gespannte Wäscheleine an. Ein Buckel läuft die Leine entlang.', ART, 'Querwelle', r'<p>Die Leine bewegt sich auf und ab, der Buckel läuft der Leine entlang. Schwingung und Ausbreitung stehen senkrecht zueinander.</p>', 'wellenart((0, 1))'),
  w(r'In einer dichten Warteschlange stolpert die hinterste Person nach vorn. Der Stoss geht von Person zu Person weiter.', ART, 'Längswelle', r'<p>Jede Person bewegt sich ein wenig nach vorn und wieder zurück, und auch der Stoss läuft nach vorn. Wo gerade gestossen wird, stehen die Leute dichter: eine Verdichtung.</p>', 'wellenart((1, 0))'),
  w(r'Der Ton einer Trompete kommt durch die Luft bis zum Publikum.', ART, 'Längswelle', r'<p>Luftteilchen schwingen in der Richtung hin und her, in der sich der Schall ausbreitet. Dabei entstehen Verdichtungen und Verdünnungen. Quer zueinander kann man Luftschichten verschieben, ohne dass sie zurückfedern. Darum gibt es in Gasen keine Querwellen aus Schall.</p>', 'wellenart((1, 0))'),
 ]),

 dict(id='ck2', abschnitt='C', kompetenz='6.1-2, 6.1-3, 6.1-1', stufe='kern', titel='Lange Spiralfeder', lernen='quer', figur=f_spirale(),
  auftrag=r'Eine Hand schiebt und zieht am linken Ende einer langen Spiralfeder. Das Bild ist ein Foto, der Massstab liegt unter der Feder. Die Welle, die von der Wand zurückkommt, ist vernachlässigt.', teile=[
  t(r'Lies die Wellenlänge ab.', r'\(\lambda = 50\;\text{cm}\)', r'<p><strong>Ansatz:</strong> Bei einer Längswelle misst man von einer Verdichtung zur nächsten, hier von \(20\;\text{cm}\) bis \(70\;\text{cm}\).</p>\[ \lambda = 70\;\text{cm} - 20\;\text{cm} = 50\;\text{cm} \]<p>Von einer Verdichtung bis zur nächsten Verdünnung wäre es nur die halbe Wellenlänge.</p>', 'dichte()', werte={'lambda': '50*cm'}, figur_loesung=f_spirale(True)),
  t(r'Die Hand macht 3 Schwingungen pro Sekunde. Wie schnell laufen die Verdichtungen?', r'\(c = 1.5\;\text{m/s}\)', r'<p><strong>Ansatz:</strong> Die Wellengleichung gilt für Längswellen genauso wie für Querwellen.</p>\[ c = \lambda \cdot f \]\[ c = 0.50\;\text{m} \cdot 3\;\text{Hz} = 1.5\;\text{m/s} \]', 'dichte()*3/s', werte={'lambda': '0.50*m', 'f': '3*Hz', 'c': '1.5*m/s'}),
  w(r'Was macht eine einzelne Windung in der Mitte der Feder?', ('Sie schwingt auf und ab.', 'Sie schwingt nach links und rechts.', 'Sie wandert mit den Verdichtungen nach rechts.'), 'Sie schwingt nach links und rechts.',
    r'<p>Die Windung macht dieselbe Bewegung wie die Hand, nur später. Nach rechts wandern die Verdichtungen, nicht die Windungen. Sonst würde sich die Feder rechts anhäufen.</p>', 'windung()'),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='6.1-2, 6.1-3, 6.1-4', stufe='kern', titel='Fenster mit Vakuum', lernen='em', figur=f_fenster(),
  auftrag=r'Bei einem Vakuumfenster ist die Luft zwischen den beiden Scheiben fast vollständig abgepumpt. Nimm an, der Spalt sei ganz luftleer.', teile=[
  w(r'Was kommt durch den Spalt hindurch?', ('nur das Licht', 'nur der Schall', 'beides', 'keines von beiden'), 'nur das Licht',
    r'<p>Schall ist eine mechanische Welle. Er braucht Teilchen, die einander anstossen, und im Vakuum gibt es keine. Licht ist eine elektromagnetische Welle und kommt ohne Medium aus. Sonst käme auch kein Sonnenlicht zur Erde.</p>', "was_kommt('Vakuum')"),
  w(r'Richtig oder falsch? Auch wenn der Spalt ganz luftleer ist, kann etwas Strassenlärm ins Zimmer gelangen.', RF, 'Richtig', r'<p>Der Lärm bringt die äussere Scheibe zum Schwingen. Über den Rahmen und die Wand wandert diese Schwingung zur inneren Scheibe und ins Zimmer. Feste Körper leiten Schall gut.</p>', "urteil(durch('Schall', 'fest'))"),
 ]),

 dict(id='ck4', abschnitt='C', kompetenz='6.1-1, 6.1-2', stufe='kern', titel='Drei Töne', lernen='ton', figur=paarweise(f_toene()),
  auftrag=r'Ein Mikrofon misst, wie stark der Luftdruck beim Schall um den normalen Wert schwankt (\(\Delta p\)). Die Achsen sind in allen drei Diagrammen gleich.', teile=[
  w(r'Welcher Ton ist der höchste?', ('Ton 1', 'Ton 2', 'Ton 3'), 'Ton 2', r'<p>Die Tonhöhe hängt von der Frequenz ab. Ton 2 hat in den \(10\;\text{ms}\) am meisten Schwingungen, nämlich fünf. Ton 1 und Ton 3 haben zwei. Wie hoch die Linie ausschlägt, sagt nichts über die Tonhöhe.</p>', "ton('T')"),
  w(r'Welche Töne klingen gleich hoch?', ('Ton 1 und Ton 2', 'Ton 1 und Ton 3', 'Ton 2 und Ton 3'), 'Ton 1 und Ton 3', r'<p>Beide haben die Periode \(5\;\text{ms}\), also dieselbe Frequenz.</p>', "'Ton 1 und Ton 3' if abs((gemessen(f_toene()[0], 'T') - gemessen(f_toene()[2], 'T')).v) < 1e-6 else 'Ton 1 und Ton 2'"),
  w(r'Welcher der beiden gleich hohen Töne ist lauter?', ('Ton 1', 'Ton 2', 'Ton 3'), 'Ton 1', r'<p>Bei gleicher Tonhöhe ist der Ton mit der grösseren Amplitude lauter. Bei Ton 1 schwankt der Druck um \(0.2\;\text{Pa}\), bei Ton 3 nur um \(0.1\;\text{Pa}\).</p>', "ton('A')"),
  t(r'Bestimme die Frequenz des höchsten Tons.', r'\(f = 500\;\text{Hz}\)', r'<p><strong>Ansatz:</strong> Über mehrere Perioden lässt sich genauer ablesen. Fünf Perioden dauern \(10\;\text{ms}\).</p>\[ T = \frac{10\;\text{ms}}{5} = 2.0\;\text{ms} = 0.0020\;\text{s} \]\[ f = \frac{1}{T} = \frac{1}{0.0020\;\text{s}} = 500\;\text{Hz} \]', "1/gemessen(f_toene()[1], 'T')", werte=dict(T='2.0*ms', f='500*Hz')),
 ]),

 dict(id='ck5', abschnitt='C', kompetenz='6.1-1, 6.1-3', stufe='kern', titel='Wie voll ist das Silo?', lernen='echo', figur=f_silo(),
  auftrag=r'Unter dem Dach eines Silos hängt ein Sensor, \(7.0\;\text{m}\) über dem Auslauf. Er sendet einen kurzen Ultraschallimpuls mit \(42\;\text{kHz}\) nach unten. Das Echo vom Weizen kommt nach \(15\;\text{ms}\) zurück.', werte=dict(f='42*kHz', c='340*m/s'), teile=[
  t(r'Wie weit unter dem Sensor liegt der Weizen, und wie hoch steht er über dem Auslauf?', r'\(d = 2.55\;\text{m}\), \(h = 4.45\;\text{m}\)', r'<p><strong>Ansatz:</strong> Der Impuls legt den Weg \(d\) zweimal zurück, hin und zurück.</p>\[ 2 \cdot d = c \cdot t \]\[ d = \frac{c \cdot t}{2} \]\[ d = \frac{340\;\text{m/s} \cdot 0.015\;\text{s}}{2} = 2.55\;\text{m} \]\[ h = 7.0\;\text{m} - 2.55\;\text{m} = 4.45\;\text{m} \]<p>Wer das Teilen durch 2 vergisst, hält das Silo für fast leer.</p>',
    '(LUFT*(15*ms/2), 7.0*m - LUFT*(15*ms/2))', werte=dict(d='2.55*m', t='0.015*s', h='4.45*m')),
  t(r'Wie gross ist die Wellenlänge des Ultraschalls?', r'\(\lambda \approx 8.10\;\text{mm}\)', r'<p><strong>Ansatz:</strong> Wellengleichung, mit \(42\;\text{kHz} = 42\,000\;\text{Hz}\).</p>\[ \lambda = \frac{c}{f} \]\[ \lambda = \frac{340\;\text{m/s}}{42\,000\;\text{Hz}} \approx 0.00810\;\text{m} \]\[ \lambda \approx 8.10\;\text{mm} \]', 'LUFT*(1/(42*kHz))', werte={'lambda': '340*m/s/(42*kHz)'}),
  w(r'An einem heissen Tag läuft der Schall im Silo schneller. Das Gerät rechnet weiter mit \(340\;\text{m/s}\). Der angezeigte Abstand \(d\) ist dann …', ('zu klein', 'richtig', 'zu gross'), 'zu klein', r'<p>Der schnellere Schall kommt früher zurück. Das Gerät deutet die kürzere Zeit als kürzeren Weg und zeigt einen zu kleinen Abstand an. Das Silo scheint voller, als es ist.</p>', 'anzeige(355*m/s, LUFT)'),
 ]),

 # ══ C Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='cv1', abschnitt='C', kompetenz='6.1-1, 6.1-3', stufe='vertiefung', titel='Betondecke abhorchen', figur=f_beton(),
  auftrag=r'Ein Prüfkopf schickt einen Ultraschallimpuls in eine \(36\;\text{cm}\) dicke Betondecke. Der Schall läuft in Beton mit \(3655\;\text{m/s}\). An einem Hohlraum oder an der Unterseite wird er zurückgeworfen.', beleg='Schallgeschwindigkeit in Beton: Wikipedia', werte=dict(c='3655*m/s', d='36*cm'), teile=[
  t(r'Nach welcher Zeit kommt das Echo zurück, wenn der Beton keinen Fehler hat? Gib sie in Millisekunden an.', r'\(t \approx 0.197\;\text{ms}\)', r'<p><strong>Ansatz:</strong> Der Impuls läuft die Dicke \(d\) hin und zurück.</p>\[ t = \frac{2 \cdot d}{c} \]\[ t = \frac{2 \cdot 0.36\;\text{m}}{3655\;\text{m/s}} \approx 0.000197\;\text{s} \]\[ t \approx 0.197\;\text{ms} \]', 'laufzeit(2*36*cm, 3655*m/s)', werte=dict(t='2*(36*cm)/(3655*m/s)')),
  t(r'An einer Stelle kommt schon nach \(0.090\;\text{ms}\) ein Echo. Wie dick ist der Beton zwischen dem Hohlraum und der Unterseite der Decke höchstens?', r'\(b \approx 19.6\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Zuerst die Tiefe \(x\), in der der Hohlraum beginnt.</p>\[ x = \frac{c \cdot t}{2} \]\[ x = \frac{3655\;\text{m/s} \cdot 0.000090\;\text{s}}{2} \]\[ x \approx 0.1645\;\text{m} = 16.45\;\text{cm} \]\[ b = 36\;\text{cm} - 16.45\;\text{cm} \approx 19.6\;\text{cm} \]<p>«Höchstens», weil das Echo nur die obere Grenze des Hohlraums verrät. Wie hoch er ist, müsste man von unten messen.</p>', '36*cm - 3655*m/s*(0.090*ms)/2', werte=dict(x='3655*m/s*(0.090*ms)/2', t='0.090*ms', b='36*cm - 3655*m/s*(0.090*ms)/2')),
 ]),

 dict(id='cv2', abschnitt='C', kompetenz='6.1-1, 6.1-3', stufe='vertiefung', titel='Wo hat es geknallt?', figur=f_halle(),
  auftrag=r'In einer langen Lagerhalle zerplatzt ein Reifen irgendwo auf der Linie zwischen zwei Sensoren, die \(64\;\text{m}\) auseinander sind. Sensor 1 registriert den Knall \(50\;\text{ms}\) früher als Sensor 2.', werte=dict(Dt='50*ms'), teile=[
  t(r'Um wie viel ist der Weg zum Sensor 2 länger als der Weg zum Sensor 1?', r'\(\Delta s = 17\;\text{m}\)', r'<p><strong>Ansatz:</strong> Während des Zeitunterschieds läuft der Schall noch das zusätzliche Stück.</p>\[ \Delta s = c \cdot \Delta t \]\[ \Delta s = 340\;\text{m/s} \cdot 0.050\;\text{s} = 17\;\text{m} \]<p>Wann es geknallt hat, weiss man nicht. Für den Unterschied braucht man es auch nicht.</p>', 'LUFT*(50*ms)', werte=dict(c='340*m/s', Ds='17*m')),
  t(r'Wie weit vom Sensor 1 entfernt ist der Reifen geplatzt?', r'\(s_1 = 23.5\;\text{m}\)', r'<p><strong>Ansatz:</strong> Die beiden Wege zusammen geben die Länge der Halle, ihr Unterschied ist \(\Delta s\).</p>\[ s_1 + s_2 = 64\;\text{m} \]\[ s_2 = s_1 + 17\;\text{m} \]<p>Einsetzen:</p>\[ 2 \cdot s_1 + 17\;\text{m} = 64\;\text{m} \]\[ s_1 = \frac{64\;\text{m} - 17\;\text{m}}{2} = 23.5\;\text{m} \]<p>Probe: \(s_2 = 40.5\;\text{m}\), und \(40.5\;\text{m} - 23.5\;\text{m} = 17\;\text{m}\).</p>', 'knall(64*m, 50*ms, LUFT)', werte=dict(s_1='23.5*m', s_2='40.5*m')),
 ]),

 # ══ D Elektromagnetische Wellen: Kern ═══════════════════════════════════════════════════════════
 dict(id='dk1', abschnitt='D', kompetenz='6.1-4', stufe='kern', titel='Lücken im Spektrum', lernen='spektrum', figur=f_spektrum(),
  auftrag=r'Im elektromagnetischen Spektrum fehlen drei Namen. Von Strich zu Strich wird die Wellenlänge \(1000\)-mal grösser.', beleg='Grenzen der Bereiche und Fernbedienung: Wikipedia', teile=[
  w(r'Wie heissen die Bereiche 1, 2 und 3?', ('Ultraviolett, Mikrowellen, Röntgenstrahlung', 'Mikrowellen, Röntgenstrahlung, Ultraviolett', 'Mikrowellen, Ultraviolett, Röntgenstrahlung'), 'Mikrowellen, Ultraviolett, Röntgenstrahlung',
    r'<p>Bereich 1 liegt zwischen Infrarot und Radiowellen: Mikrowellen, von \(1\;\text{mm}\) bis \(1\;\text{m}\). Bereich 2 schliesst auf der kurzwelligen, violetten Seite an das sichtbare Licht an: Ultraviolett. Noch kürzer ist die Röntgenstrahlung, Bereich 3.</p>', 'luecken()'),
  w(r'Die Fernbedienung eines Fernsehers sendet mit \(940\;\text{nm}\). Zu welchem Bereich gehört das?', ('Ultraviolett', 'sichtbares Licht', 'Infrarot', 'Mikrowellen'), 'Infrarot', r'<p>Mit \(1\;\text{µm} = 1000\;\text{nm}\) ist \(940\;\text{nm} = 0.94\;\text{µm}\). Das sichtbare Licht endet bei etwa \(780\;\text{nm}\) (rot). Knapp darüber beginnt das Infrarot, darum sieht man die Fernbedienung nicht leuchten.</p>', 'bereich(940*nm)'),
  w(r'Welche dieser Wellen hat die grösste Frequenz?', ('3 cm', '0.6 mm', '600 nm', '20 nm'), '20 nm', r'<p>Alle elektromagnetischen Wellen laufen im Vakuum gleich schnell. Mit \(f = \frac{c}{\lambda}\) gehört die grösste Frequenz zur kleinsten Wellenlänge, hier zu \(20\;\text{nm}\) (Ultraviolett). Im Bild nimmt die Frequenz nach links zu.</p>', "hoechste('3 cm', '0.6 mm', '600 nm', '20 nm')", werte={'c': '3.00e8*m/s', 'lambda': '20*nm', 'f': '3.00e8*m/s/(20*nm)'}),
 ]),

 dict(id='dk2', abschnitt='D', kompetenz='6.1-4, 6.1-2', stufe='kern', titel='Aussagen zu Licht und Funk', lernen='em',
  auftrag=r'Richtig oder falsch? Begründe.', teile=[
  w(r'Im Vakuum sind Röntgenstrahlen schneller als Radiowellen, weil sie mehr Energie haben.', RF, 'Falsch', r'<p>Im Vakuum laufen alle elektromagnetischen Wellen gleich schnell, mit \(3.00 \cdot 10^{8}\;\text{m/s}\). Mehr Energie pro Photon heisst grössere Frequenz und kleinere Wellenlänge, nicht grössere Geschwindigkeit.</p>', 'urteil(LICHT > LICHT)'),
  w(r'Schall in Luft ist eine Längswelle, Licht dagegen eine Querwelle.', RF, 'Richtig', r'<p>Beim Schall schwingen die Luftteilchen in der Ausbreitungsrichtung. Beim Licht schwingen elektrisches und magnetisches Feld quer dazu. Darum kann man Licht polarisieren, Schall in Luft nicht.</p>', "urteil(wellenart((1, 0)) == 'Längswelle' and wellenart((0, 1)) == 'Querwelle')"),
  w(r'Auch ein Stuhl im dunklen Zimmer sendet elektromagnetische Wellen aus.', RF, 'Richtig', r'<p>Jeder Körper sendet Wärmestrahlung aus. Bei Zimmertemperatur liegt sie im Infrarot, bei Wellenlängen um \(10\;\text{µm}\). Das Auge sieht sie nicht, eine Wärmebildkamera schon.</p>', "urteil(bereich(gipfel(293)) == 'Infrarot')"),
 ]),

 dict(id='dk3', abschnitt='D', kompetenz='6.1-1, 6.1-4', stufe='kern', titel='Funkspruch vom Mars', lernen='em', figur=f_mars(),
  auftrag=r'Eine Sonde auf dem Mars funkt mit \(8.4\;\text{GHz}\) zur Erde. Der Mars ist gerade \(84\) Millionen Kilometer entfernt.', beleg='Mögliche Entfernungen und Funkfrequenz: Wikipedia', werte=dict(c='3.00e8*m/s', f='8.4*GHz'), teile=[
  t(r'Wie lange ist das Signal unterwegs? Gib die Zeit in Minuten an.', r'\(t \approx 4.67\;\text{min}\)', r'<p><strong>Ansatz:</strong> gleichförmige Bewegung mit Lichtgeschwindigkeit. Der Weg in Metern, mit \(1\;\text{km} = 10^{3}\;\text{m}\):</p>\[ s = 84 \cdot 10^{6}\;\text{km} = 8.4 \cdot 10^{10}\;\text{m} \]\[ t = \frac{s}{c} \]\[ t = \frac{8.4 \cdot 10^{10}\;\text{m}}{3.00 \cdot 10^{8}\;\text{m/s}} = 280\;\text{s} \]\[ t = \frac{280}{60}\;\text{min} \approx 4.67\;\text{min} \]<p>Eine Frage und die Antwort brauchen zusammen über neun Minuten. Fernsteuern kann man so nicht.</p>',
    'laufzeit(84*MIO_KM, LICHT)', werte=dict(s='84e6*km', t='280*s')),
  t(r'Wie gross ist die Wellenlänge?', r'\(\lambda \approx 3.57\;\text{cm}\)', r'<p><strong>Ansatz:</strong> Wellengleichung, mit \(1\;\text{GHz} = 10^{9}\;\text{Hz}\).</p>\[ \lambda = \frac{c}{f} \]\[ \lambda = \frac{3.00 \cdot 10^{8}\;\text{m/s}}{8.4 \cdot 10^{9}\;\text{Hz}} \approx 0.0357\;\text{m} \]\[ \lambda \approx 3.57\;\text{cm} \]', 'LICHT*(1/(8.4*GHz))', werte={'lambda': '3.00e8*m/s/(8.4*GHz)'}),
 ]),

 dict(id='dk4', abschnitt='D', kompetenz='6.1-4', stufe='kern', titel='Sprünge im Atom', lernen='laser', figur=f_stufen(),
  auftrag=r'Die Linien zeigen drei Energiestufen eines Atoms, die Pfeile vier Sprünge eines Elektrons.', teile=[
  w(r'Bei welchem Sprung wird ein Photon absorbiert?', ('Pfeil 1', 'Pfeil 2', 'Pfeil 3', 'Pfeil 4'), 'Pfeil 3', r'<p>Beim Absorbieren nimmt das Atom die Energie des Photons auf, das Elektron springt auf eine höhere Stufe. Nur Pfeil 3 zeigt nach oben. Bei den drei anderen Sprüngen wird ein Photon ausgesendet (Emission).</p>', "sprung('absorption')"),
  w(r'Welcher Sprung sendet das Licht mit der kleinsten Wellenlänge aus?', ('Pfeil 1', 'Pfeil 2', 'Pfeil 3', 'Pfeil 4'), 'Pfeil 4', r'<p>Das Photon trägt genau die Energie, die das Atom abgibt: \(E = h \cdot f\). Der längste Pfeil nach unten gibt am meisten Energie ab, also die grösste Frequenz und damit die kleinste Wellenlänge. Pfeil 3 ist gleich lang, sendet aber nichts aus.</p>', "sprung('kurz')", werte=dict(h='6.626e-34*J*s', f='(5e14*Hz)', E='6.626e-34*J*s*(5e14*Hz)')),
  w(r'Das Elektron ist auf der Stufe \(E_1\). Ein Photon trifft ein, dessen Energie etwas zu klein ist für den Sprung auf \(E_2\). Was geschieht?', ('Es wird nicht absorbiert.', 'Das Elektron springt ein Stück weit hoch.', 'Das Elektron springt auf die Stufe 2.'), 'Es wird nicht absorbiert.',
    r'<p>Zwischen den Stufen gibt es keine erlaubten Energien. Ein Photon wird nur absorbiert, wenn seine Energie genau zu einem Sprung passt. Darum absorbiert ein Gas aus solchen Atomen nur ganz bestimmte Wellenlängen.</p>', 'photon(4.5)', werte=dict(E_1='(1*J)', E_2='(2*J)')),
 ]),

 dict(id='dk5', abschnitt='D', kompetenz='6.1-4', stufe='kern', titel='Laser oder Glühlampe', lernen='laser',
  auftrag=r'Worauf trifft die Beschreibung zu?', teile=[
  w(r'Die Teilchen senden ihre Photonen zufällig und unabhängig voneinander aus, in alle Richtungen.', LAMPE, 'Glühlampe', r'<p>Im heissen Draht strahlen die Teilchen unabhängig voneinander (Wärmestrahlung). Im Laser löst dagegen ein Photon das nächste aus (stimulierte Emission). Das neue Photon läuft in dieselbe Richtung wie das erste und schwingt im gleichen Takt.</p>', "LAMPE[1] if streuung('spontan') > 1 and streuung('stimuliert') < 1e-9 else LAMPE[0]"),
  w(r'Das Licht besteht fast nur aus einer einzigen Wellenlänge.', LAMPE, 'Laser', r'<p>Im Laser machen alle Atome denselben Sprung, also haben alle Photonen dieselbe Energie. Der heisse Draht der Glühlampe sendet ein breites Gemisch von Wellenlängen aus, von Infrarot bis violett.</p>', "LAMPE[0] if len({STUFEN[2] - STUFEN[1]}) == 1 else LAMPE[1]"),
 ]),

 dict(id='dk6', abschnitt='D', kompetenz='6.1-4', stufe='kern', titel='Gemüse im farbigen Licht', lernen='treibhaus', figur=f_gemuese(),
  auftrag=r'In einem dunklen Raum brennt nur eine Lampe, deren Farbe man wählen kann. Vereinfacht gilt: Die rote Tomate wirft nur rotes Licht zurück, die grüne Gurke nur grünes.', teile=[
  w(r'Weisses Licht fällt auf die Gurke. Was geschieht mit dem roten Anteil?', ('Er wird absorbiert.', 'Er wird zurückgeworfen.', 'Er wird in grünes Licht verwandelt.'), 'Er wird absorbiert.', r'<p>Weisses Licht enthält alle Farben. Die Gurke absorbiert den roten Anteil und erwärmt sich dabei ein wenig. Zurück kommt der grüne Anteil, der schon im weissen Licht war.</p>', "'Er wird absorbiert.' if aussehen('grün', 'rot') not in ('rot', 'grün') else 'Er wird zurückgeworfen.'"),
  w(r'Wie sieht die Tomate in rein grünem Licht aus?', ('rot', 'grün', 'dunkel, fast schwarz'), 'dunkel, fast schwarz', r'<p>Die Tomate absorbiert das grüne Licht, und rotes, das sie zurückwerfen könnte, ist nicht da. Es kommt fast kein Licht ins Auge.</p>', "aussehen('rot', 'grün')"),
 ]),

 # ══ D Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='dv1', abschnitt='D', kompetenz='6.1-1, 6.1-4', stufe='vertiefung', titel='Licht im Seekabel',
  auftrag=r'Glasfasern im Meer übertragen Daten mit infrarotem Licht. Seine Wellenlänge ist in Luft \(1550\;\text{nm}\). In Glas läuft das Licht mit \(2.05 \cdot 10^{8}\;\text{m/s}\).', beleg='Wellenlänge und Brechzahl von Quarzglas: Wikipedia', werte=dict(c_Luft='3.00e8*m/s', c_Glas='2.05e8*m/s', lambda_Luft='1550*nm'), teile=[
  t(r'Wie gross sind die Frequenz und die Wellenlänge im Glas?', r'\(f \approx 194\;\text{THz}\), \(\lambda_{\text{Glas}} \approx 1.06 \cdot 10^{-6}\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Die Frequenz ist in Luft und Glas gleich. Man berechnet sie aus den Angaben für Luft, mit \(1550\;\text{nm} = 1.55 \cdot 10^{-6}\;\text{m}\).</p>\[ f = \frac{c_{\text{Luft}}}{\lambda_{\text{Luft}}} \]\[ f = \frac{3.00 \cdot 10^{8}\;\text{m/s}}{1.55 \cdot 10^{-6}\;\text{m}} \approx 1.935 \cdot 10^{14}\;\text{Hz} \]<p>Das sind rund \(194\;\text{THz}\).</p>\[ \lambda_{\text{Glas}} = \frac{c_{\text{Glas}}}{f} \]\[ \lambda_{\text{Glas}} = \frac{2.05 \cdot 10^{8}\;\text{m/s}}{1.935 \cdot 10^{14}\;\text{Hz}} \]\[ \lambda_{\text{Glas}} \approx 1.06 \cdot 10^{-6}\;\text{m} \]',
    '(in_einer_sekunde(LICHT, 1550*nm), 1550*nm*(2.05e8/3.00e8))', werte=dict(f='3.00e8*m/s/(1550*nm)', lambda_Glas='1550*nm*2.05/3.00')),
  t(r'Ein Spielserver steht am anderen Ende eines \(7400\;\text{km}\) langen Kabels. Wie lange dauert es mindestens, bis nach einem Tastendruck die Antwort da ist? Wie viel Zeit würde ein gleich langer Weg durch die Luft sparen?', r'\(t \approx 72.2\;\text{ms}\), \(\Delta t \approx 22.9\;\text{ms}\)',
    r'<p><strong>Ansatz:</strong> Signal hin, Antwort zurück, also die doppelte Kabellänge.</p>\[ s = 2 \cdot 7400\;\text{km} = 1.48 \cdot 10^{7}\;\text{m} \]\[ t = \frac{s}{c_{\text{Glas}}} \]\[ t = \frac{1.48 \cdot 10^{7}\;\text{m}}{2.05 \cdot 10^{8}\;\text{m/s}} \approx 0.0722\;\text{s} \]<p>Durch die Luft:</p>\[ t_{\text{Luft}} = \frac{1.48 \cdot 10^{7}\;\text{m}}{3.00 \cdot 10^{8}\;\text{m/s}} \approx 0.0493\;\text{s} \]\[ \Delta t = t - t_{\text{Luft}} \approx 0.0229\;\text{s} \]<p>Schnellere Computer ändern daran nichts, die Lichtgeschwindigkeit setzt die Grenze.</p>',
    '(laufzeit(2*7400*km, 2.05e8*m/s), laufzeit(2*7400*km, 2.05e8*m/s) - laufzeit(2*7400*km, LICHT))', werte=dict(s='2*7400*km', t='2*7400*km/(2.05e8*m/s)', t_Luft='2*7400*km/(3.00e8*m/s)', Dt='2*7400*km/(2.05e8*m/s) - 2*7400*km/(3.00e8*m/s)')),
 ]),

 # ══ E Treibhauseffekt: Kern ═════════════════════════════════════════════════════════════════════
 dict(id='ek1', abschnitt='E', kompetenz='6.1-5, 6.1-4', stufe='kern', titel='Strahlung von Sonne und Erdboden', lernen='treibhaus', figur=f_strahlung(),
  auftrag=r'Eine Kurve gehört zum Sonnenlicht, die andere zur Wärmestrahlung des Erdbodens. Damit man sie vergleichen kann, sind beide gleich hoch gezeichnet.', teile=[
  w(r'Welche Kurve gehört zum Erdboden?', ('Kurve 1', 'Kurve 2'), 'Kurve 2', r'<p>Je heisser ein Körper ist, desto kürzer sind die Wellenlängen, die er vor allem aussendet. Die Sonne strahlt am stärksten bei etwa \(0.5\;\text{µm}\), im sichtbaren Bereich. Der viel kühlere Boden strahlt am stärksten bei etwa \(10\;\text{µm}\).</p>', "'Kurve 2' if gipfel(288) > gipfel(5800) else 'Kurve 1'"),
  w(r'Warum leuchtet der Boden nachts nicht?', ('Er strahlt nur am Tag.', 'Seine Strahlung ist infrarot.', 'Seine Strahlung ist ultraviolett.'), 'Seine Strahlung ist infrarot.', r'<p>Der Boden strahlt Tag und Nacht. Im sichtbaren Bereich liegt Kurve 2 aber praktisch bei null. Die ganze Strahlung liegt bei grösseren Wellenlängen, im Infrarot.</p>', "f'Seine Strahlung ist {bereich(gipfel(288)).lower()}.'"),
  w(r'Die Sonne hat rund \(5800\;\text{K}\), der Boden \(288\;\text{K}\). Glühende Holzkohle hat rund \(1000\;\text{K}\). Wo läge das Maximum ihrer Kurve?', ('links von Kurve 1', 'zwischen Kurve 1 und Kurve 2', 'rechts von Kurve 2'), 'zwischen Kurve 1 und Kurve 2', r'<p>Holzkohle ist heisser als der Boden, aber viel kühler als die Sonne. Ihr Maximum liegt bei etwa \(3\;\text{µm}\), im Infrarot. Nur der linke Rand der Kurve reicht noch ins sichtbare Rot, darum glüht sie dunkelrot.</p>', 'lage(1000)'),
 ]),

 dict(id='ek2', abschnitt='E', kompetenz='6.1-5, 6.1-4', stufe='kern', titel='Drei Gasproben', lernen='treibhaus', figur=f_proben(),
  auftrag=r'Ein Labor schickt Strahlung in drei Wellenlängenbereichen durch drei Gasproben und misst, wie viel absorbiert wird. In den Proben sind Kohlendioxid, Stickstoff und Wasserdampf. Die Angaben sind vereinfacht.', beleg='Absorption von Kohlendioxid: Wikipedia', teile=[
  w(r'Welche Probe ist Stickstoff?', ('Probe 1', 'Probe 2', 'Probe 3'), 'Probe 2', r'<p>Stickstoff absorbiert weder sichtbares Licht noch Infrarot. Er macht den grössten Teil der Luft aus, ist aber kein Treibhausgas.</p>', "probe('Stickstoff')"),
  w(r'Welche Proben enthalten ein Treibhausgas?', ('nur Probe 1', 'nur Probe 3', 'Proben 1 und 3', 'alle drei'), 'Proben 1 und 3', r'<p>Ein Treibhausgas lässt sichtbares Licht durch und absorbiert im Infrarot. Das trifft auf Probe 1 (Wasserdampf) und Probe 3 (Kohlendioxid) zu. Ob das Gas bei allen infraroten Wellenlängen absorbiert, spielt keine Rolle.</p>', "probe('Treibhausgase')"),
  w(r'Weisses Sonnenlicht geht durch die drei Proben. Welche sieht farbig aus?', ('Probe 1', 'Probe 3', 'keine'), 'keine', r'<p>Im ganzen sichtbaren Bereich absorbiert keine Probe etwas. Alle Farben kommen durch, das Licht bleibt weiss. Die Proben sind durchsichtig und farblos. Ein Gas kann also Wärmestrahlung aufhalten, ohne dass man es sieht.</p>', "durchsichtig()"),
 ]),

 dict(id='ek3', abschnitt='E', kompetenz='6.1-5', stufe='kern', titel='Ursache und Wirkung', lernen='treibhaus',
  auftrag=r'Entscheide mit den Wellenlängen: Was wird durchgelassen, was absorbiert?', teile=[
  w(r'Bringe die Schritte in die richtige Reihenfolge. A: Treibhausgase absorbieren einen Teil der Infrarotstrahlung. B: Der Boden erwärmt sich und sendet Infrarotstrahlung aus. C: Sonnenlicht geht durch die Atmosphäre. D: Die Gase strahlen Infrarot aus, auch zurück zum Boden.', ('C – A – B – D', 'C – B – A – D', 'B – A – C – D'), 'C – B – A – D',
    r'<p>Das sichtbare Sonnenlicht kommt fast ungehindert zum Boden (C). Der Boden erwärmt sich und strahlt im Infrarot (B). Einen Teil davon absorbieren die Treibhausgase (A). Sie strahlen selbst wieder, in alle Richtungen, auch nach unten (D). Darum ist der Boden wärmer als ohne diese Gase.</p>', 'kausal()'),
  w(r'Richtig oder falsch? Treibhausgase wirken wie ein Spiegel: Sie werfen die Strahlung des Bodens zurück, ohne sie aufzunehmen.', RF, 'Falsch', r'<p>Die Moleküle absorbieren die Strahlung und werden dadurch zum Schwingen angeregt. Danach senden sie selbst Strahlung aus, nach oben und nach unten. Bei einem Spiegel würde gar nichts absorbiert.</p>', "urteil(probe('Treibhausgase') == 'Proben ')"),
  w(r'Was verstärkt den Treibhauseffekt?', ('Methan aus Rindermägen', 'Sauerstoff aus Wäldern', 'das Ozonloch über der Antarktis'), 'Methan aus Rindermägen', r'<p>Methan absorbiert im Infrarot und ist ein Treibhausgas. Sauerstoff absorbiert dort nicht. Das Ozonloch lässt mehr Ultraviolett von der Sonne durch, das ist ein anderes Problem mit einer anderen Wellenlänge.</p>', "verstaerkt(**{'Methan aus Rindermägen': 'Methan', 'Sauerstoff aus Wäldern': 'Sauerstoff', 'das Ozonloch über der Antarktis': 'weniger Ozon'})"),
 ]),

 # ══ Anwendungen ═════════════════════════════════════════════════════════════════════════════════
 dict(id='w1', abschnitt='', kompetenz='6.1-1, 6.1-3', stufe='anwendung', niveau='einfach', titel='Open Air mit zwei Lautsprechern', figur=f_openair(),
  auftrag=r'Ein Turm mit einem zweiten Lautsprecher steht \(85\;\text{m}\) vor der Bühne. Er bekommt die Musik durch ein Kabel, praktisch ohne Zeitverlust.', werte=dict(s='85*m', c='340*m/s'), teile=[
  t(r'Um wie viel muss der Ton am Turm verzögert werden, damit das Publikum hinter dem Turm die Musik nicht doppelt hört?', r'\(t = 0.25\;\text{s}\)', r'<p><strong>Ansatz:</strong> Der Turm soll erst dann spielen, wenn der Schall von der Bühne bei ihm ankommt.</p>\[ t = \frac{s}{c} \]\[ t = \frac{85\;\text{m}}{340\;\text{m/s}} = 0.25\;\text{s} \]<p>Hinter dem Turm laufen beide Schallwellen gleich schnell weiter, sie bleiben also zusammen.</p>', 'laufzeit(85*m, LUFT)', werte=dict(t='0.25*s')),
  t(r'Der Bass spielt einen Ton mit \(40\;\text{Hz}\). Wie viele Wellenlängen passen zwischen Bühne und Turm?', r'\(n = 10\)', r'<p><strong>Ansatz:</strong> Wellenlänge aus der Wellengleichung, dann teilen.</p>\[ \lambda = \frac{c}{f} \]\[ \lambda = \frac{340\;\text{m/s}}{40\;\text{Hz}} = 8.5\;\text{m} \]\[ n = \frac{s}{\lambda} = \frac{85\;\text{m}}{8.5\;\text{m}} = 10 \]<p>Kontrolle: In \(0.25\;\text{s}\) macht der Ton \(0.25\;\text{s} \cdot 40\;\text{Hz} = 10\) Schwingungen.</p>', 'laufzeit(85*m, LUFT)*(40*Hz)', werte={'lambda': '8.5*m', 'f': '40*Hz', 'n': '10'}),
 ]),

 dict(id='w2', abschnitt='', kompetenz='6.1-1, 6.1-3', stufe='anwendung', niveau='mittel', titel='Mit dem Fischfinder auf dem See', figur=f_boot(),
  auftrag=r'Ein Fischfinder sendet Ultraschall mit \(200\;\text{kHz}\) ins Wasser. Zu einem Impuls gehören zwei Echos: eines vom Fischschwarm nach \(48\;\text{ms}\), eines vom Seegrund nach \(72\;\text{ms}\).', beleg='Frequenz: Wikipedia', werte=dict(f='200*kHz'), teile=[
  t(r'Wie hoch über dem Seegrund schwimmt der Schwarm?', r'\(h = 18\;\text{m}\)', r'<p><strong>Ansatz:</strong> Tiefe aus der Echozeit, der Weg wird zweimal durchlaufen.</p>\[ d = \frac{c \cdot t}{2} \]\[ d_1 = \frac{1500\;\text{m/s} \cdot 0.048\;\text{s}}{2} = 36\;\text{m} \]\[ d_2 = \frac{1500\;\text{m/s} \cdot 0.072\;\text{s}}{2} = 54\;\text{m} \]\[ h = d_2 - d_1 = 18\;\text{m} \]', 'WASSER*(72*ms - 48*ms)/2', werte=dict(c='1500*m/s', d='36*m', t='0.048*s', d_1='36*m', d_2='54*m', h='18*m')),
  t(r'Wie gross ist die Wellenlänge im Wasser?', r'\(\lambda = 7.5\;\text{mm}\)', r'<p><strong>Ansatz:</strong> Wellengleichung mit der Schallgeschwindigkeit im Wasser.</p>\[ \lambda = \frac{c}{f} \]\[ \lambda = \frac{1500\;\text{m/s}}{200\,000\;\text{Hz}} = 0.0075\;\text{m} \]\[ \lambda = 7.5\;\text{mm} \]', 'WASSER*(1/(200*kHz))', werte={'c': '1500*m/s', 'lambda': '7.5*mm'}),
  t(r'Ein Impuls dauert \(0.20\;\text{ms}\). Aus wie vielen Schwingungen besteht er, und wie lang ist er im Wasser?', r'\(n = 40\), \(l = 30\;\text{cm}\)', r'<p><strong>Ansatz:</strong> Frequenz mal Dauer gibt die Anzahl Schwingungen. Jede ist im Wasser eine Wellenlänge lang.</p>\[ n = f \cdot t \]\[ n = 200\,000\;\text{Hz} \cdot 0.00020\;\text{s} = 40 \]\[ l = n \cdot \lambda = 40 \cdot 7.5\;\text{mm} = 300\;\text{mm} \]<p>Das sind \(30\;\text{cm}\).</p>', '(200*kHz*(0.20*ms), WASSER*(0.20*ms))', werte={'t': '0.20*ms', 'n': '40', 'l': '30*cm', 'lambda': '7.5*mm'}),
 ]),

 dict(id='w3', abschnitt='', kompetenz='6.1-1, 6.1-4', stufe='anwendung', niveau='mittel', titel='Regenradar', figur=f_radar(),
  auftrag=r'Ein Wetterradar sendet kurze Impulse aus Mikrowellen mit \(5.6\;\text{GHz}\). Regentropfen werfen einen kleinen Teil zurück.', beleg='Frequenz und Reichweite: Wikipedia', werte=dict(c='3.00e8*m/s', f='5.6*GHz'), teile=[
  t(r'Das Echo eines Schauers kommt nach \(0.32\;\text{ms}\) zurück. Wie weit ist der Regen entfernt, und wie viele Wellenlängen sind das?', r'\(d = 48\;\text{km}\), \(n \approx 896\,000\)', r'<p><strong>Ansatz:</strong> Der Impuls läuft hin und zurück, mit Lichtgeschwindigkeit.</p>\[ d = \frac{c \cdot t}{2} \]\[ d = \frac{3.00 \cdot 10^{8}\;\text{m/s} \cdot 0.32 \cdot 10^{-3}\;\text{s}}{2} \]\[ d = 48\,000\;\text{m} = 48\;\text{km} \]\[ \lambda = \frac{c}{f} = \frac{3.00 \cdot 10^{8}\;\text{m/s}}{5.6 \cdot 10^{9}\;\text{Hz}} \]\[ \lambda \approx 0.05357\;\text{m} \]\[ n = \frac{d}{\lambda} = \frac{48\,000\;\text{m}}{0.05357\;\text{m}} \approx 896\,000 \]',
    '(LICHT*(0.32*ms)/2, 5.6*GHz*(0.32*ms)/2)', werte={'t': '0.32*ms', 'd': '48*km', 'lambda': '3.00e8*m/s/(5.6*GHz)', 'n': '896000'}),
  t(r'Das Radar soll Regen bis \(200\;\text{km}\) sicher orten. Den nächsten Impuls sendet es erst, wenn alle Echos zurück sind. Wie viele Impulse pro Sekunde sind höchstens möglich?', r'\(n_1 = 750\)', r'<p><strong>Ansatz:</strong> Die Wartezeit ist die Laufzeit bis zum fernsten Regen und zurück.</p>\[ t = \frac{2 \cdot d}{c} \]\[ t = \frac{2 \cdot 200\,000\;\text{m}}{3.00 \cdot 10^{8}\;\text{m/s}} \approx 1.333 \cdot 10^{-3}\;\text{s} \]\[ n_1 = \frac{1\;\text{s}}{1.3333 \cdot 10^{-3}\;\text{s}} = 750 \]<p>Käme der nächste Impuls früher, wüsste das Gerät nicht, zu welchem Impuls ein Echo gehört.</p>', 'LICHT*s/(2*200*km)', werte=dict(d='200*km', t='2*200*km/(3.00e8*m/s)', n_1='750')),
 ]),

 dict(id='w4', abschnitt='', kompetenz='6.1-1, 6.1-3', stufe='anwendung', niveau='anspruchsvoll', titel='Sprengung im Steinbruch', figur=f_bruch(),
  auftrag=r'Eine Sprengung erzeugt eine Welle im Boden und einen Knall in der Luft. Im Fels dieses Steinbruchs läuft die Bodenwelle mit \(3400\;\text{m/s}\). In der Messstation trifft sie \(2.7\;\text{s}\) vor dem Knall ein.', werte=dict(c_B='3400*m/s', c_L='(340*m/s)', Dt='2.7*s'), teile=[
  t(r'Wie weit ist die Messstation von der Sprengung entfernt?', r'\(s = 1.02\;\text{km}\)', r'<p><strong>Ansatz:</strong> Beide Wellen legen denselben Weg \(s\) zurück, der Knall braucht \(\Delta t\) länger.</p>\[ \frac{s}{c_{\text{L}}} - \frac{s}{c_{\text{B}}} = \Delta t \]<p>Hier ist \(c_{\text{B}} = 10 \cdot c_{\text{L}}\). Mit \(c_{\text{B}}\) multipliziert:</p>\[ 10 \cdot s - s = c_{\text{B}} \cdot \Delta t \]\[ s = \frac{c_{\text{B}} \cdot \Delta t}{9} \]\[ s = \frac{3400\;\text{m/s} \cdot 2.7\;\text{s}}{9} = 1020\;\text{m} \]<p>Das sind \(1.02\;\text{km}\).</p><p>Probe: \(0.30\;\text{s}\) durch den Boden, \(3.0\;\text{s}\) durch die Luft.</p>', 'sprengung(LUFT, 3400*m/s, 2.7*s)', werte=dict(s='1020*m')),
  t(r'Nach einer anderen Sprengung sind es \(4.0\;\text{s}\). Mit welcher Zahl muss man den Zeitunterschied in Sekunden multiplizieren, um die Entfernung in Metern zu erhalten? Wie weit ist es diesmal?', r'\(k \approx 378\;\text{m/s}\), \(s \approx 1.51\;\text{km}\)', r'<p><strong>Ansatz:</strong> Aus a) ist \(s = k \cdot \Delta t\) mit einem festen Faktor.</p>\[ k = \frac{c_{\text{B}}}{9} \]\[ k = \frac{3400\;\text{m/s}}{9} \approx 378\;\text{m/s} \]\[ s = 377.8\;\text{m/s} \cdot 4.0\;\text{s} \approx 1.51\;\text{km} \]<p>Der Faktor ist etwas grösser als die Schallgeschwindigkeit, weil auch die Bodenwelle etwas Zeit braucht.</p>',
    '(sprengung(LUFT, 3400*m/s, 4.0*s)/(4.0*s), sprengung(LUFT, 3400*m/s, 4.0*s))', werte=dict(k='3400*m/s/9', s='3400*m/s/9*4.0*s', Dt='4.0*s')),
  t(r'Bodenwelle und Knall enthalten beide einen Anteil mit \(25\;\text{Hz}\). Ein Fundament ist \(15\;\text{m}\) lang. Vergleiche es mit den beiden Wellenlängen.', r'\(\lambda_{\text{B}} = 136\;\text{m}\), \(\lambda_{\text{L}} = 13.6\;\text{m}\)', r'<p><strong>Ansatz:</strong> gleiche Frequenz, verschiedene Geschwindigkeiten.</p>\[ \lambda_{\text{B}} = \frac{c_{\text{B}}}{f} = \frac{3400\;\text{m/s}}{25\;\text{Hz}} = 136\;\text{m} \]\[ \lambda_{\text{L}} = \frac{c_{\text{L}}}{f} = \frac{340\;\text{m/s}}{25\;\text{Hz}} = 13.6\;\text{m} \]<p>Die Bodenwelle ist rund neunmal so lang wie das Fundament. Es hebt und senkt sich fast als Ganzes. Die Welle in der Luft ist etwa so lang wie das Fundament: An einem Ende drückt sie, während sie in der Mitte zieht.</p>',
    '(3400*m/s*(1/(25*Hz)), LUFT*(1/(25*Hz)))', werte=dict(f='25*Hz', lambda_B='136*m', lambda_L='13.6*m')),
 ]),

 dict(id='w5', abschnitt='', kompetenz='6.1-4, 6.1-1', stufe='anwendung', niveau='anspruchsvoll', titel='Lampen für den Salat', figur=f_pflanze(),
  auftrag=r'Eine Gärtnerei beleuchtet Salat mit LEDs. Zur Wahl stehen LEDs mit \(450\;\text{nm}\), \(530\;\text{nm}\) und \(660\;\text{nm}\). Das Diagramm zeigt vereinfacht, welcher Anteil des Lichts vom Blattfarbstoff absorbiert wird.', beleg='Lage der beiden Maxima: Wikipedia', teile=[
  t(r'Welche LED bringt dem Salat am wenigsten, und wie sehen die Blätter aus, wenn nur diese LED brennt?', r'Die LED mit 530 nm; die Blätter sehen hellgrün aus.', r'<p><strong>Ansatz:</strong> Nur absorbiertes Licht kann die Pflanze nutzen. Lies die Kurve bei den drei Wellenlängen ab.</p><p>Bei \(450\;\text{nm}\) und \(660\;\text{nm}\) wird viel absorbiert, bei \(530\;\text{nm}\) fast nichts. Diese LED leuchtet grün. Ihr Licht wird grösstenteils zurückgeworfen, darum sehen die Blätter hellgrün aus. Unter der roten oder blauen LED allein wären sie viel dunkler.</p>',
    'min((450, 530, 660), key=blatt) == 530 and blatt(530) < 0.1 < 0.4 < blatt(450)'),
  t(r'Eine andere Firma gibt statt der Wellenlänge die Frequenz an. LED A hat \(4.3 \cdot 10^{14}\;\text{Hz}\), LED B \(4.6 \cdot 10^{14}\;\text{Hz}\) und LED C \(6.9 \cdot 10^{14}\;\text{Hz}\). Bestimme ihre Wellenlängen. Welche zwei soll die Gärtnerei nehmen?', r'\(\lambda_{\text{A}} \approx 698\;\text{nm}\), \(\lambda_{\text{B}} \approx 652\;\text{nm}\), \(\lambda_{\text{C}} \approx 435\;\text{nm}\); gut sind B und C',
    r'<p><strong>Ansatz:</strong> Wellengleichung, nach der Wellenlänge umgestellt. Dann im Diagramm ablesen.</p>\[ \lambda = \frac{c}{f} \]\[ \lambda_{\text{A}} = \frac{3.00 \cdot 10^{8}\;\text{m/s}}{4.3 \cdot 10^{14}\;\text{Hz}} \approx 698\;\text{nm} \]\[ \lambda_{\text{B}} = \frac{3.00 \cdot 10^{8}\;\text{m/s}}{4.6 \cdot 10^{14}\;\text{Hz}} \approx 652\;\text{nm} \]\[ \lambda_{\text{C}} = \frac{3.00 \cdot 10^{8}\;\text{m/s}}{6.9 \cdot 10^{14}\;\text{Hz}} \approx 435\;\text{nm} \]<p>Bei \(652\;\text{nm}\) und \(435\;\text{nm}\) wird viel absorbiert, also B (rot) und C (blauviolett). A leuchtet auch rot, liegt aber schon rechts vom Maximum, wo der Blattfarbstoff fast nichts mehr absorbiert. Die Farbe allein genügt für die Wahl nicht.</p>',
    'tuple(LICHT/k for k in (4.3e14*Hz, 4.6e14*Hz, 6.9e14*Hz)) if blatt(698) < 0.1 < 0.5 < blatt(652) < blatt(435) else 0', werte={'c': '3.00e8*m/s', 'lambda': '(435*nm)', 'f': '3.00e8*m/s/(435*nm)', 'lambda_A': '3.00e8*m/s/(4.3e14*Hz)', 'lambda_B': '3.00e8*m/s/(4.6e14*Hz)', 'lambda_C': '3.00e8*m/s/(6.9e14*Hz)'}),
 ]),

 # ══ Zusatz ══════════════════════════════════════════════════════════════════════════════════════
 dict(id='z1', abschnitt='', kompetenz='6.1-1', stufe='zusatz', titel='Tsunami vor der Küste',
  auftrag=r'Ein Tsunami ist so lang, dass seine Geschwindigkeit nur von der Wassertiefe \(h\) abhängt: \(c = \sqrt{g \cdot h}\). Auf dem offenen Meer ist das Wasser \(4000\;\text{m}\) tief, und die Wellenlänge beträgt \(200\;\text{km}\). Die Frequenz bleibt auf dem ganzen Weg gleich.', beleg='Formel und Wellenlänge: Wikipedia', werte={'h': '4000*m', 'lambda': '200*km', 'c': '(g*4000*m)**0.5'}, teile=[
  t(r'Wie schnell ist die Welle auf dem offenen Meer, und wie viele Minuten vergehen zwischen zwei Bergen?', r'\(c \approx 198\;\text{m/s}\), \(T \approx 16.8\;\text{min}\)', r'<p><strong>Ansatz:</strong> zuerst die Geschwindigkeit, dann die Periode aus der Wellengleichung.</p>\[ c = \sqrt{9.81\;\text{m/s}^2 \cdot 4000\;\text{m}} \]\[ c \approx 198\;\text{m/s} \]<p>Das sind über \(700\;\text{km/h}\).</p>\[ T = \frac{\lambda}{c} \]\[ T = \frac{200\,000\;\text{m}}{198.1\;\text{m/s}} \approx 1010\;\text{s} \]\[ T = \frac{1009.6}{60}\;\text{min} \approx 16.8\;\text{min} \]<p>Auf einem Schiff merkt man davon nichts.</p>',
    '((g*4000*m)**0.5, laufzeit(200*km, (g*4000*m)**0.5))', werte=dict(T='200*km/(g*4000*m)**0.5')),
  t(r'Vor der Küste ist das Wasser nur noch \(10\;\text{m}\) tief. Wievielmal kürzer ist die Wellenlänge dort als auf dem offenen Meer? Löse die Aufgabe, ohne eine Geschwindigkeit auszurechnen.', r'\(n = 20\)', r'<p><strong>Ansatz:</strong> Die Frequenz bleibt gleich, also verhalten sich die Wellenlängen wie die Geschwindigkeiten.</p>\[ \frac{\lambda_1}{\lambda_2} = \frac{c_1}{c_2} = \frac{\sqrt{g \cdot h_1}}{\sqrt{g \cdot h_2}} = \sqrt{\frac{h_1}{h_2}} \]\[ \sqrt{\frac{4000\;\text{m}}{10\;\text{m}}} = \sqrt{400} = 20 \]<p>Die Wellenlänge schrumpft auf einen Zwanzigstel, von \(200\;\text{km}\) auf \(10\;\text{km}\). Dieselbe Energie steckt nun in einer viel kürzeren Welle, darum türmt sie sich auf.</p>',
    '(4000*m*g)**0.5/(10*m*g)**0.5', werte=dict(h_1='4000*m', h_2='10*m', lambda_1='200*km', lambda_2='10*km', c_1='(g*4000*m)**0.5', c_2='(g*(10*m))**0.5', n='20')),
 ]),

 dict(id='z2', abschnitt='', kompetenz='6.1-1, 6.1-3', stufe='zusatz', titel='Kopfhörer gegen Lärm',
  auftrag=r'Ein einfacher Kopfhörer nimmt den Lärm mit einem Mikrofon auf und spielt ihn gleich laut, aber \(2.0\;\text{ms}\) später ins Ohr. Im Ohr addieren sich die Druckschwankungen von Lärm und Kopfhörer.', werte=dict(Dt='2.0*ms'), teile=[
  t(r'Der Lärm ist ein Brummton mit \(250\;\text{Hz}\). Zeichne beide Schwingungen in ein Diagramm. Wie viele Perioden kommt der Kopfhörer zu spät, und was hört man?', r'\(n = 0.50\), man hört nichts', r'<p><strong>Ansatz:</strong> Verzögerung mit der Periode vergleichen.</p>\[ T = \frac{1}{f} = \frac{1}{250\;\text{Hz}} = 4.0\;\text{ms} \]\[ n = \frac{\Delta t}{T} = \frac{2.0\;\text{ms}}{4.0\;\text{ms}} = 0.50 \]<p>Um eine halbe Periode verschoben ist die Schwingung genau entgegengesetzt. Zu jeder Zeit gibt die Summe null: Man hört nichts.</p>',
    '2.0*ms*(250*Hz) if summe(1/(250*Hz), 2.0*ms) < 1e-9 else 0', werte=dict(f='250*Hz', T='4.0*ms', n='0.50'), figur_loesung=f_kopfhoerer(4, '250 Hz')),
  t(r'Nun pfeift es mit \(500\;\text{Hz}\). Was hört man mit derselben Verzögerung, und welche Verzögerung wäre mindestens nötig, damit es still wird?', r'Es wird lauter; nötig wären \(\Delta t = 1.0\;\text{ms}\)', r'<p><strong>Ansatz:</strong> neue Periode, gleicher Vergleich.</p>\[ T = \frac{1}{500\;\text{Hz}} = 2.0\;\text{ms} \]<p>Jetzt kommt der Kopfhörer genau eine ganze Periode zu spät. Beide Schwingungen gehen im Gleichtakt, die Druckschwankung verdoppelt sich: Es wird lauter. Still wird es bei einer halben Periode:</p>\[ \Delta t = \frac{T}{2} = 1.0\;\text{ms} \]<p>Eine feste Verzögerung passt also nur zu einzelnen Tönen. Echte Geräte kehren das Signal um, statt es zu verzögern, und wirken vor allem bei tiefen Tönen gut.</p>',
    'next(k*ms/10 for k in range(1, 40) if summe(1/(500*Hz), k*ms/10) < 1e-6) if summe(1/(500*Hz), 2.0*ms) > 1.99 else 0', werte=dict(f='500*Hz', T='2.0*ms', Dt='1.0*ms'), figur_loesung=f_kopfhoerer(2, '500 Hz')),
 ]),

 dict(id='z3', abschnitt='', kompetenz='6.1-1', stufe='zusatz', titel='Motorboot in den Wellen', figur=f_schlauchboot(),
  auftrag=r'Auf einem See laufen Wellen mit \(2.5\;\text{m/s}\), ihre Wellenlänge ist \(4.0\;\text{m}\). Ein kleines Motorboot fährt mit \(5.5\;\text{m/s}\). Jeder Berg gibt dem Boot einen Schlag.', werte={'c': '2.5*m/s', 'v': '5.5*m/s', 'lambda': '4.0*m'}, teile=[
  t(r'Wie viele Schläge pro Sekunde spürt man, wenn das Boot den Wellen entgegenfährt?', r'\(f_1 = 2.0\;\text{Hz}\)', r'<p><strong>Ansatz:</strong> Boot und Berge kommen einander entgegen. Vom Boot aus gesehen laufen die Berge mit der Summe der beiden Geschwindigkeiten vorbei.</p>\[ f_1 = \frac{c + v}{\lambda} \]\[ f_1 = \frac{2.5\;\text{m/s} + 5.5\;\text{m/s}}{4.0\;\text{m}} = 2.0\;\text{Hz} \]<p>Für ein Boot vor Anker wären es nur \(\frac{2.5}{4.0}\;\text{Hz} = 0.625\;\text{Hz}\).</p>', 'treffer(2.5*m/s, 5.5*m/s, 4.0*m)', werte=dict(f_1='2.0*Hz')),
  t(r'Das Boot kehrt um und fährt gleich schnell in die Richtung der Wellen. Wie viele Schläge pro Sekunde sind es jetzt, und bei welcher Geschwindigkeit gäbe es keine mehr?', r'\(f_2 = 0.75\;\text{Hz}\), \(v_0 = 2.5\;\text{m/s}\)', r'<p><strong>Ansatz:</strong> Das Boot ist schneller als die Wellen und überholt sie. Es zählt der Unterschied der Geschwindigkeiten.</p>\[ f_2 = \frac{v - c}{\lambda} \]\[ f_2 = \frac{5.5\;\text{m/s} - 2.5\;\text{m/s}}{4.0\;\text{m}} = 0.75\;\text{Hz} \]<p>Keine Schläge gibt es, wenn das Boot gleich schnell ist wie die Wellen:</p>\[ v_0 = c = 2.5\;\text{m/s} \]',
    '(treffer(2.5*m/s, -5.5*m/s, 4.0*m), next(k*m/s/10 for k in range(100) if treffer(2.5*m/s, -k*m/s/10, 4.0*m).v < 1e-9))', werte=dict(f_2='0.75*Hz', v_0='2.5*m/s')),
 ]),
]
