r"""Lernpfad 4.5 Hydrostatik: nur die Aufgaben. Darstellung: scripts/build-lernpfade.py, Figuren: scripts/lernpfad_figuren.py,
Nachrechnung: scripts/verify_lernpfade.py. Felder je Aufgabe und Teil: Kopf von lernpfad_p4_2.py.

Eigene Aufgaben: Nichts aus Lehrbüchern oder Sammlungen übernehmen (öffentliches Repo) und keine Zahlen aus Themenseite,
Leitprogramm, Präsentation oder Kompetenzmatrix wiederholen.

Ausgangsfiguren: Pegel, Flächen und Eintauchtiefen sind aus den Zahlen der Aufgabe gerechnet, wo es nicht anders im Bild steht.
Kräftepfeile gibt es nur im Lösungsweg. Gasgesetze (Temperatur im Ballon, aufsteigende Luftblase) gehören zu 5.3 und fehlen hier.
"""
import math

from lernpfad_einheiten import N, Pa, Q, g, kg, m
from lernpfad_figuren import FEIN, FLAECHE, GRAU, HOLZ, STRICH, TINTE, boden, graph, gleich, kreis, linie, mass, mass_senkrecht, pfeil, plan, recht, spitze, svg, text, z, zeichen

G = 9.81
SKIZZE = False                                                    # Kräfteskizzen nur dort, wo Kräfte im Gleichgewicht sind (Abschnitt D)

SEITE = dict(
    datei='lernpfade/hydrostatik.html', nr='4.5', titel='Hydrostatik', matrix=['4.5'],
    vorwissen=r'Dichte \(\rho = \frac{m}{V}\), Gewichtskraft \(F_G = m \cdot g\), Kreisfläche \(A = \pi \cdot r^2\). Flächen und Volumen umrechnen: \(1\;\text{cm}^2 = 10^{-4}\;\text{m}^2\), \(1\;\text{l} = 10^{-3}\;\text{m}^3\).',
    praesentation=[('praesentationen/fluidstatik.html', 'Präsentation Fluidstatik')], vorlink=('Dichte bestimmen', 'themen/p0-3-messen-waagen-dichte.html#dichte'),
    vorher='Mach dir eine Skizze mit allen Angaben und rechne sie zuerst in SI-Einheiten um.',
    skizzen=r'<strong>Skizzen im Lösungsweg:</strong> Innerhalb einer Kräfteskizze sind die Pfeile massstäblich. Die Auftriebskraft \(F_A\) und die Gewichtskraft \(F_G\) sind seitlich versetzt, damit man beide sieht. '
            r'Bei schwimmenden Körpern ist nur der Körper gezeichnet, ohne das Wasser.',
    rechnen=r'\(g = 9.81\;\text{m/s}^2\) und für Wasser \(\rho = 1000\;\text{kg/m}^3\), wenn nichts anderes steht.', druck=r'\(g = 9.81\;\text{m/s}^2\), Wasser: \(\rho = 1000\;\text{kg/m}^3\)',
)

# lernen: Folien der Präsentation. themenseite, werkzeuge, simulationen: Ziele aus der Kompetenzmatrix (kompetenzen_lg4.py).
T5 = 'themen/p4-5-hydrostatik.html'
ABSCHNITTE = [
    dict(id='A', titel='Druck zwischen Festkörpern',
         kurz=r'Druck ist Kraft pro Fläche: \(p = \frac{F}{A}\). Hier rechnest du Druckeinheiten um und bestimmst Druck, Kraft oder Fläche, wo ein fester Körper auf einem anderen aufliegt.',
         lernen=[4, 5, 23], themenseite=[T5 + '#definition'],
         werkzeuge=['werkzeuge/einheitentrainer.html#aufgabe-druck', 'werkzeuge/einheitentrainer.html#aufgabe-flaeche:mm2.cm2.m2-kraft-druck', 'werkzeuge/formeln-umstellen.html#aufgabe-einsetzen'],
         simulationen=[]),
    dict(id='B', titel='Schweredruck und Luftdruck',
         kurz=r'In einer ruhenden Flüssigkeit wächst der Druck mit der Tiefe: \(p_S = \rho \cdot g \cdot h\). Drückt die Luft auf die Oberfläche, ist der Gesamtdruck \(p = p_0 + p_S\). Auf gleicher Höhe ist der Druck in derselben, zusammenhängenden Flüssigkeit überall gleich.',
         lernen=[7, 8, 12, 9],
         themenseite=[T5 + '#schweredruck', T5 + '#paradoxon', ('Barometer', T5 + '#luftdruck-saugrohr'), ('U-Rohr', T5 + '#u-rohr')],
         werkzeuge=['werkzeuge/druck-und-auftrieb.html#aufgabe-vergleichen', 'werkzeuge/einheitentrainer.html#aufgabe-druck:Pa.hPa.kPa.mbar.bar'],
         simulationen=['simulationen/tauchfahrt.html']),
    dict(id='C', titel='Pascal’sches Gesetz und hydraulische Presse',
         kurz=r'Ein Druck auf eine eingeschlossene Flüssigkeit breitet sich in ihr überall gleich aus. An zwei Kolben gilt darum \(\frac{F_1}{A_1} = \frac{F_2}{A_2}\), und für die Wege \(A_1 \cdot s_1 = A_2 \cdot s_2\).',
         lernen=[6, 11], themenseite=[T5 + '#pascal'], werkzeuge=['werkzeuge/druck-und-auftrieb.html#aufgabe-presse'], simulationen=['simulationen/mechanik-3d.html#hebebuehne']),
    dict(id='D', titel='Auftrieb, Schwimmen, Sinken',
         kurz=r'Die Auftriebskraft ist so gross wie die Gewichtskraft der verdrängten Flüssigkeit: \(F_A = \rho_{\text{Fl}} \cdot V_e \cdot g\), mit dem eingetauchten Volumen \(V_e\). Das gilt auch in Luft. Schwimmt oder schwebt ein Körper, ist \(F_A = F_G\).',
         lernen=[16, 17, 18, 19], themenseite=[T5 + '#auftrieb', T5 + '#schwimmen'], werkzeuge=['werkzeuge/druck-und-auftrieb.html#aufgabe-schwimmen', 'werkzeuge/einheitentrainer.html#aufgabe-volumen-dichte'],
         simulationen=['simulationen/tauchfahrt.html']),
]

KOMPETENZEN = {'4.5-1': 'Druck und seine Einheiten', '4.5-2': 'Druck zwischen zwei Festkörpern', '4.5-3': 'Druck in Flüssigkeiten und Luftdruck',
               '4.5-4': 'Pascal’sches Gesetz', '4.5-5': 'Auftrieb und archimedisches Prinzip'}

# Foliennummer der Präsentation Fluidstatik
LERNEN = {'druck': 4, 'bagger': 5, 'pascal': 6, 'schwere': 7, 'paradoxon': 8, 'urohr': 9, 'tauchgang': 10, 'buehne': 11, 'barometer': 12, 'hoehe': 13, 'saugen': 14,
          'auftrieb': 16, 'archimedes': 17, 'schwimmen': 18, 'schiff': 19, 'ring': 20, 'floss': 21, 'umrechnen': 23}

_W = lambda name, wort: f'<a href="https://de.wikipedia.org/wiki/{name}" target="_blank" rel="noopener">{wort}</a>'
QUELLE = ('Dichten (Richtwerte) aus der deutschen Wikipedia, alle gelesen am 31.12.2026: ' + _W('Quecksilber', 'Quecksilber') + ' 13.546 g/cm³ bei 20 °C; ' + _W('Luftdichte', 'Luft') + ' bei Normdruck 1.292 kg/m³ (0 °C) und 1.204 kg/m³ (20 °C); '
          + _W('Dichte', 'Helium') + ' 0.18 kg/m³ und Normalbeton 2400 kg/m³ (Artikel Dichte); ' + _W('Meerwasser', 'Meerwasser') + ' 1020 bis 1030 kg/m³; ' + _W('Quarz', 'Quarz') + ' 2.65 g/cm³; ' + _W('Stahl', 'Stahl') + ' ab 7850 kg/m³; '
          + _W('Aluminium', 'Aluminium') + ' 2.70 g/cm³; ' + _W('Olivenöl', 'Olivenöl') + ' 0.914 bis 0.919 g/cm³; ' + _W('Heizöl', 'Heizöl') + ' extra leicht 0.820 bis 0.860 kg/l; '
          + _W('Polyethylen', 'Polyethylen') + ' hoher Dichte 0.94 bis 0.97 g/cm³; ' + _W('Polystyrol', 'Polystyrol') + ' 1.05 g/cm³; ' + _W('Polyethylenterephthalat', 'PET') + ' 1.38 bis 1.40 g/cm³ (teilkristallin). '
          'Der Luftdruck halbiert sich etwa alle 5500 m: Artikel Luftdichte. '
          'Alle übrigen Daten der Aufgaben sind frei gewählt.')

# (Abschnitt, Stufe): (Aufgaben, Teilaufgaben); im Kern Mindestwerte
UMFANG = {('A', 'kern'): (5, 17), ('A', 'vertiefung'): (1, 2), ('B', 'kern'): (7, 20), ('B', 'vertiefung'): (3, 6), ('C', 'kern'): (4, 10), ('C', 'vertiefung'): (2, 4),
          ('D', 'kern'): (8, 22), ('D', 'vertiefung'): (3, 7), ('', 'anwendung'): (6, 15), ('', 'zusatz'): (4, 8)}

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
VIELFACH = {0.25: 'ein Viertel so gross', 0.5: 'halb so gross', 1: 'gleich gross', 2: 'doppelt so gross', 4: 'viermal so gross', 8: 'achtmal so gross'}
FAKTOR = tuple(VIELFACH.values())
FUENF = {0.2: 'ein Fünftel davon', 1: 'gleich gross', 5: 'fünfmal so gross'}
VERHALTEN = ('schwimmt auf', 'bleibt, wo er ist', 'sinkt')
LAENGE = ('länger', 'gleich lang', 'kürzer')
LINIEN = ('beginnt höher, gleich steil', 'beginnt gleich hoch, steiler', 'beginnt gleich hoch, flacher')


# ── Rechenhilfen für pruefung: rechnen auf einem anderen Weg als der Lösungsweg ───────────────────
WASSER = 1000 * kg / m ** 3                                       # steht im Kopf der Seite


def saeule(rho, h):
    """Schweredruck: Gewichtskraft von tausend dünnen Schichten auf einem Quadratmeter."""
    kraft = 0 * N
    for _ in range(1000):
        kraft = kraft + rho * (h / 1000 * m ** 2) * g
    return kraft / m ** 2


def suche(f, ziel, einheit, oben=1e4):
    """Halbierungssuche: Bei welchem Wert erreicht die wachsende Funktion f das Ziel?"""
    a, b = 0.0, oben
    for _ in range(70):
        x = (a + b) / 2
        a, b = (x, b) if f(x * einheit) < ziel else (a, x)
    return a * einheit


def tiefe(p, rho):
    """In welcher Tiefe ist der Schweredruck p?"""
    return suche(lambda h: rho * g * h, p, m)


def scheibe(rho, mitte, d):
    """Kraft auf eine senkrechte Kreisscheibe: Summe über waagrechte Streifen, jeder mit seinem eigenen Druck."""
    kraft, n = 0 * N, 4000
    for i in range(n):
        y = ((i + 0.5) / n - 0.5) * d
        breite = 2 * ((d / 2) ** 2 - y ** 2) ** 0.5
        kraft = kraft + rho * g * (mitte + y) * breite * (d / n)
    return kraft


def tor(rho, h, b):
    """Kraft auf ein senkrechtes Rechteck von der Oberfläche bis in die Tiefe h: Summe über waagrechte Streifen."""
    kraft, n = 0 * N, 2000
    for i in range(n):
        kraft = kraft + rho * g * (h * ((i + 0.5) / n)) * b * (h / n)
    return kraft


def eintauchen(masse, A, rho):
    """Eintauchtiefe eines Körpers mit senkrechten Wänden: Der Schweredruck am Boden mal Fläche trägt die Gewichtskraft."""
    return suche(lambda h: saeule(rho, h) * A, masse * g, m, 50)


def druckauftrieb(rho, A, h, oben=3 * m):
    """Auftriebskraft aus dem Druckunterschied zwischen Unter- und Oberseite eines Quaders."""
    return (saeule(rho, oben + h) - saeule(rho, oben)) * A


def auftrieb(rho, V):
    """Auftriebskraft eines beliebigen Volumens V: als Quader mit 0.1 m² Grundfläche aus dem Druckunterschied."""
    A = 0.1 * m ** 2
    return druckauftrieb(rho, A, V / A)


def schmelzen(rho, eis=500 * kg):
    """Volumen von Wasser und Schmelzwasser minus Volumen bis zum Spiegel, solange das Eis schwimmt (Becken mit 2 m² und 900 kg Wasser)."""
    A, wasser = 2 * m ** 2, 900 * kg
    vorher = eintauchen(wasser + eis, A, rho) * A               # der Druck am Boden trägt alles, auch das schwimmende Eis
    return wasser / rho + eis / WASSER - vorher


def kolben(F1, A1, A2):
    """Kraft am zweiten Kolben, wenn ein kleines Volumen verschoben wird."""
    dV = 1e-6 * m ** 3
    return presse(F1, dV / A1, dV / A2)


def presse(F1, s1, s2):
    """Kraft am grossen Kolben aus der Arbeit: F1 · s1 = F2 · s2."""
    return F1 * s1 / s2


def kreisflaeche(d):
    """Kreisfläche als Vieleck mit sehr vielen Ecken."""
    n = 20000
    return n * (d / 2) ** 2 * math.sin(2 * math.pi / n) / 2


def urteil(aussage):
    return 'Richtig' if aussage else 'Falsch'


def vergleich(x, y, worte=GROSS):
    d = (Q.von(x) - Q.von(y)).v
    return worte[1] if abs(d) < 1e-9 * abs(Q.von(y).v) else worte[0] if d > 0 else worte[2]


def vielfach(x, y, worte=None):
    q = (Q.von(x) / Q.von(y)).v
    worte = worte or VIELFACH
    return next(wort for k, wort in worte.items() if abs(k - q) < 1e-6)


def block(kante, hoch=1, breit=1):
    """Druck unter Würfeln: hoch übereinander, breit nebeneinander."""
    return 2000 * kante ** 3 * hoch * breit * G / (kante ** 2 * breit)


def huebe(volumen, je_hub):
    """So viele ganze Portionen braucht es, bis die Menge erreicht ist: einzeln gezählt."""
    n, summe = 0, 0 * volumen
    while summe < volumen:
        n, summe = n + 1, summe + je_hub
    return n


def verhalten(koerper, fluessigkeit):
    return VERHALTEN[1] if koerper == fluessigkeit else VERHALTEN[0] if koerper < fluessigkeit else VERHALTEN[2]


def linie_neu(p0, rho):
    """Gesamtdruck über der Tiefe im Vergleich zu p0 = 80 kPa, Süsswasser."""
    anfang, steigung = p0 - 80, rho - 1000
    return LINIEN[0] if anfang > 0 and not steigung else LINIEN[1] if steigung > 0 and not anfang else LINIEN[2]


def wer_drueckt(innen, aussen):
    """Luft kann nur drücken. Die Seite mit dem grösseren Druck bestimmt die Richtung."""
    return 'Die Luft draussen drückt ihn auf das Glas.' if aussen > innen else 'Die Luft im Glas drückt ihn weg.'


HILFEN = dict(WASSER=WASSER, saeule=saeule, tiefe=tiefe, scheibe=scheibe, tor=tor, eintauchen=eintauchen, druckauftrieb=druckauftrieb, presse=presse, kreisflaeche=kreisflaeche,
              urteil=urteil, vergleich=vergleich, vielfach=vielfach, block=block, verhalten=verhalten, huebe=huebe, auftrieb=auftrieb, schmelzen=schmelzen, kolben=kolben, suche=suche, linie_neu=linie_neu, wer_drueckt=wer_drueckt, FUENF=FUENF, LAENGE=LAENGE)


# ── Bausteine der Ausgangsfiguren ─────────────────────────────────────────────────────────────────
NASS, NASSRAND = '#cfe2f1', '#3f7fb5'
OEL, OELRAND = '#f2dc9a', '#a8862c'
HG, HGRAND = '#c9ced5', '#6f7780'
BETON, METALL, GLAS = '#d9d6cf', '#aeb6bf', '#eef4f8'


def flaeche(punkte, farbe, rand='none', sw=1.6):
    return '<polygon points="' + ' '.join(f'{z(x)},{z(y)}' for x, y in punkte) + f'" fill="{farbe}" stroke="{rand}" stroke-width="{sw}" stroke-linejoin="round"/>'


def zug(punkte, farbe=TINTE, b=2.6, mehr=''):
    return '<polyline points="' + ' '.join(f'{z(x)},{z(y)}' for x, y in punkte) + f'" fill="none" stroke="{farbe}" stroke-width="{b}" stroke-linejoin="round" stroke-linecap="round"{mehr}/>'


def pfad(d, farbe=TINTE, b=2.6, fuell='none', mehr=''):
    return f'<path d="{d}" fill="{fuell}" stroke="{farbe}" stroke-width="{b}" stroke-linejoin="round" stroke-linecap="round"{mehr}/>'


def nass(x, y, b, h, farbe=NASS, rand=NASSRAND):
    """Flüssigkeit als Rechteck mit Oberfläche bei y."""
    return f'<rect x="{z(x)}" y="{z(y)}" width="{z(b)}" height="{z(h)}" fill="{farbe}"/>' + linie(x, y, x + b, y, rand, 2)


def hilfslinie(x1, y1, x2, y2):
    return linie(x1, y1, x2, y2, GRAU, 1.1, ' stroke-dasharray="4 3"')


def mass_rechts(x, y1, y2, beschriftung):
    """Wie mass_senkrecht, Beschriftung rechts."""
    return mass_senkrecht(x, y1, y2, '') + text(x + 9, (y1 + y2) / 2 + 5, beschriftung, 'start')


def zeiger(x1, y1, x2, y2, wort, anker='start'):
    """Hinweislinie vom Gegenstand (Punkt) zur Beschriftung."""
    return kreis(x1, y1, 2, GRAU, GRAU) + linie(x1, y1, x2, y2, GRAU, 1.2) + text(x2 + (4 if anker == 'start' else -4 if anker == 'end' else 0), y2 + (5 if anker != 'middle' else -5), wort, anker)


def mass_aussen(x1, x2, y, beschriftung):
    """Wie mass, für schmale Masse: Die Pfeile setzen von aussen an."""
    return (linie(x1, y - 7, x1, y + 7, TINTE, 1.2) + linie(x2, y - 7, x2, y + 7, TINTE, 1.2) + linie(x1 - 15, y, x1 - 4, y, TINTE, 1.2) + linie(x2 + 4, y, x2 + 15, y, TINTE, 1.2)
            + spitze(x1, y, 0, 8, TINTE) + spitze(x2, y, math.pi, 8, TINTE) + text((x1 + x2) / 2, y + 24, beschriftung))


def steht(x, y=0, hoch=70, farbe=GRAU):
    """Stehende Person von der Seite, Füsse bei (x, y)."""
    k = hoch / 70
    st = f' stroke="{farbe}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    P = lambda *p: ' '.join(f'{z(x + k * a)},{z(y - k * b)}' for a, b in p)
    return (f'<polyline points="{P((-1, 34), (-3, 17), (-4, 3), (2, 2))}"{st} stroke-width="{z(6 * k)}"/><polyline points="{P((1, 34), (4, 17), (4, 3), (10, 2))}"{st} stroke-width="{z(6 * k)}"/>'
            f'<polyline points="{P((0, 35), (0, 53))}"{st} stroke-width="{z(11 * k)}"/><polyline points="{P((0, 52), (6, 42), (11, 34))}"{st} stroke-width="{z(4.5 * k)}"/>' + kreis(x + k, y - 64 * k, 6 * k, farbe, farbe))


# ── A: Ausgangsfiguren ────────────────────────────────────────────────────────────────────────────
def f_wuerfel():
    k, s = 34, boden(-6, 322)
    q = lambda x, y, a: recht(x, y - a, a, a, HOLZ, TINTE, 1)
    s += q(10, -1, k) + q(76, -1, k) + q(76, -1 - k, k) + q(142, -1, 2 * k) + q(242, -1, k) + q(242 + k, -1, k)
    s += ''.join(text(x, 26, n, mehr=' font-weight="600"') for x, n in ((27, 'A'), (93, 'B'), (176, 'C'), (276, 'D')))
    s += linie(142, -78, 210, -78, GRAU, 1.1) + linie(142, -82, 142, -74, GRAU, 1.1) + linie(210, -82, 210, -74, GRAU, 1.1) + text(176, -85, 'doppelte Kante', gr=13)
    return svg(s, -10, -104, 326, 34, 'Vier Anordnungen auf dem Boden: A ein Würfel, B zwei gleiche Würfel übereinander, C ein Würfel mit doppelter Kantenlänge, D zwei gleiche Würfel nebeneinander.')


def f_pianino():
    s = boden(-10, 196) + recht(4, -138, 150, 128, '#6b4a33', TINTE, 3) + recht(-2, -146, 162, 9, '#54381f', TINTE, 2) + recht(14, -128, 130, 40, '#7d5a40', '#54381f', 2)
    s += recht(-4, -76, 166, 13, '#54381f', TINTE, 2) + recht(6, -74, 146, 8, '#fff', TINTE, 0, 1) + ''.join(linie(6 + 146 / 24 * i, -74, 6 + 146 / 24 * i, -66, GRAU, 0.8) for i in range(1, 24))
    s += ''.join(recht(x, -63, 12, 53, '#54381f', TINTE, 1) for x in (6, 140)) + ''.join(kreis(x, -6, 5.5, METALL) for x in (16, 142))
    # Ausschnitt: eine Rolle mit Untersetzer
    s += pfad('M150 -6 L206 -66', GRAU, 1.1, mehr=STRICH) + recht(208, -122, 118, 110, '#fff', GRAU, 6, 1.2)
    s += recht(214, -28, 106, 8, HOLZ, 'none', 0, 0) + linie(214, -28, 320, -28, GRAU, 1.6) + recht(239, -37, 56, 9, '#54381f', TINTE, 2) + recht(243, -114, 48, 26, '#6b4a33', TINTE, 1)
    s += recht(262, -88, 10, 12, METALL, TINTE, 1) + flaeche([(255, -76), (279, -76), (272, -58), (262, -58)], METALL, TINTE) + kreis(267, -53, 15.5, '#8d8069') + kreis(267, -53, 3.5, METALL)
    s += mass(239, 295, 9, '') + text(267, 28, '9.0 cm')
    return svg(s, -14, -152, 330, 34, 'Ein Pianino steht auf Rollen. Rechts vergrössert: eine Rolle auf einem runden Untersetzer mit 9.0 Zentimetern Durchmesser.')


def f_pumpe():
    s = boden(-44, 262) + recht(-36, -8, 72, 7, GRAU, TINTE, 2)
    s += recht(-13, -118, 26, 111, '#fff', TINTE, 1, 2.2) + recht(-11.8, -56, 23.6, 48, '#dfeaf2', 'none', 0, 0)
    s += recht(-3, -156, 6, 92, METALL, TINTE, 1, 1.2) + recht(-11.6, -65, 23.2, 9, TINTE, TINTE, 1) + recht(-17, -122, 34, 7, GRAU, TINTE, 2) + recht(-34, -163, 68, 9, '#54381f', TINTE, 4)
    x, r = 196, 54
    s += kreis(x, -r - 1, r - 4, 'none', TINTE, 9) + kreis(x, -r - 1, r - 11, 'none', METALL, 4)
    s += ''.join(linie(x + 6 * math.cos(w), -r - 1 + 6 * math.sin(w), x + (r - 13) * math.cos(w), -r - 1 + (r - 13) * math.sin(w), GRAU, 1) for w in (math.radians(20 + 30 * i) for i in range(12))) + kreis(x, -r - 1, 6, METALL)
    w = math.radians(160)                                        # Ventil an der Felge, der Schlauch kommt von der Pumpe
    vx, vy = x + (r - 13) * math.cos(w), -r - 1 + (r - 13) * math.sin(w)
    s += pfad(f'M14 -14 C70 -14 90 -2 118 -6 S 150 -60 {z(vx + 5)} {z(vy + 2)}', GRAU, 3.4) + recht(vx - 1, vy - 2, 9, 7, METALL, TINTE, 1, 1.2)
    s += zeiger(8, -61, 34, -84, 'Kolben,') + text(38, -62, 'Ø 2.6 cm', 'start') + text(x, -118, 'Rad des Anhängers', gr=13)
    return svg(s, -50, -174, 268, 14, 'Eine Standpumpe im Schnitt. Ihr Kolben hat 2.6 Zentimeter Durchmesser. Ein Schlauch führt vom Zylinder zum Ventil eines Rads.')


def f_mauer():
    s = flaeche([(0, 0), (262, 0), (262, 80), (0, 80)], '#e6d9bd') + linie(0, 0, 98, 0, GRAU, 2) + linie(122, 0, 262, 0, GRAU, 2)
    s += recht(80, 0, 60, 40, BETON, TINTE, 1) + recht(98, -130, 24, 130, '#e9e4da', TINTE, 1)
    s += ''.join(linie(98, -130 + 14 * i, 122, -130 + 14 * i, GRAU, 0.9) for i in range(1, 10))
    s += mass_rechts(150, -130, 0, '2.60 m') + mass_senkrecht(64, 0, 40, '50 cm') + mass(98, 122, -146, '') + text(110, -157, '15 cm') + mass(80, 140, 54, '')
    s += zeichen(110, 74, 'b', anker='middle') + text(250, 60, 'Boden', 'end', GRAU, 13) + zeiger(130, 30, 160, 26, 'Fundament')
    return svg(s, -4, -174, 266, 84, 'Querschnitt durch eine 15 Zentimeter dicke und 2.60 Meter hohe Mauer auf einem 50 Zentimeter hohen Fundament der Breite b. Nicht massstäblich.')


# ── B: Ausgangsfiguren ────────────────────────────────────────────────────────────────────────────
def f_kanal():
    """Offener Behälter links, unten verbunden mit einer geschlossenen, ganz gefüllten Kammer rechts."""
    innen = [(0, -150), (0, 0), (250, 0), (250, -76), (150, -76), (150, -22), (96, -22), (96, -150)]
    s = flaeche([(0, -134)] + innen[1:-1] + [(96, -134)], NASS) + linie(0, -134, 96, -134, NASSRAND, 2) + zug(innen, TINTE, 3)
    s += hilfslinie(0, -46, 250, -46)
    for x, y, n in ((40, -46, 'A'), (200, -46, 'B'), (200, -8, 'C')):
        s += kreis(x, y, 3.6, TINTE) + text(x + 8, y - (7 if n != 'C' else 5), n, 'start', mehr=' font-weight="600"')
    s += text(48, -110, 'Wasser', farbe=NASSRAND) + text(202, -84, 'geschlossene Kammer', gr=13) + text(48, -156, 'offen', gr=13)
    return svg(s, -8, -172, 276, 8, 'Ein offener Behälter mit Wasser ist unten durch einen Kanal mit einer geschlossenen, ganz gefüllten Kammer verbunden. A liegt im Behälter, B gleich tief in der Kammer, C am Boden der Kammer.')


def f_zisterne():
    s = flaeche([(-10, 0), (250, 0), (250, 152), (-10, 152)], '#e6d9bd') + linie(-10, 0, 62, 0, GRAU, 2) + linie(108, 0, 250, 0, GRAU, 2)
    s += recht(20, 18, 130, 124, BETON, TINTE, 2) + recht(28, 26, 114, 108, '#fff', TINTE, 0, 1.2) + recht(66, -1, 38, 28, '#fff', 'none', 0, 0) + linie(66, 0, 66, 26, TINTE, 1.6) + linie(104, 0, 104, 26, TINTE, 1.6)
    s += recht(58, -7, 54, 7, GRAU, TINTE, 2) + nass(28.6, 54, 112.8, 79.4)
    s += pfad('M98 126 V10 Q98 5 103 5 H176 V-24', TINTE, 1.6) + recht(92, 124, 12, 9, TINTE, TINTE, 2) + recht(154, -64, 62, 40, '#fff', TINTE, 4) + text(185, -39, 'Anzeige', gr=13)
    s += mass_senkrecht(50, 54, 133, '') + zeichen(60, 98, 'h') + zeiger(104, 128, 162, 118, 'Sonde')
    return svg(s, -14, -72, 254, 156, 'Unterirdischer Regenwassertank im Schnitt. Am Boden liegt eine Drucksonde, das Wasser steht h über ihr. Ein Kabel führt durch den Schacht zur Anzeige.')


SEE = lambda h: 80 + 9.81 * h                                     # Gesamtdruck in kPa im Bergsee von bk3


def f_bergsee(loesung=False):
    kurven = [([(0, SEE(0)), (10, SEE(10))], '#1f5fa8', '', (0, 0))]
    punkte = []
    if loesung:
        kurven = [([(0, SEE(0)), (10, SEE(10))], '#1f5fa8', 'p', (8.6, 180)), ([(0, 0), (10, 98.1)], '#b85a00', 'nur Schweredruck', (6.6, 24))]
        punkte = [(0, 80, '', 'start'), (8, 78.48, 'b)', 'end'), ((140 - 80) / 9.81, 140, 'c)', 'end')]
    return graph(kurven, 10, 2, 200, 40, ('h', '', 'm'), ('p', '', 'kPa'), 'Druck in einem Bergsee über der Tiefe: eine Gerade, die über null beginnt' + (', dazu die Gerade des Schweredrucks durch den Ursprung.' if loesung else '.'), punkte=punkte)


R0 = math.sqrt(80 / math.pi)                                      # Bodenradius in cm der drei Gefässe
R2 = -R0 / 2 + math.sqrt(3 * 3400 / (math.pi * 25) - 0.75 * R0 ** 2)       # oberer Radius von Gefäss 2 am Wasserspiegel, damit 3.4 l hineingehen


def f_gefaesse():
    k, s = 4.0, linie(-12, 1.5, 334, 1.5, GRAU, 2)
    for x, oben, n in ((30, R0, 1), (146, R2, 2), (290, 2.6, 3)):
        r = lambda h: (R0 + (oben - R0) * h / 25) * k
        H = 100
        s += flaeche([(x - r(0), 0), (x + r(0), 0), (x + r(25), -H), (x - r(25), -H)], NASS) + linie(x - r(25), -H, x + r(25), -H, NASSRAND, 2)
        s += zug([(x - r(28), -112), (x - r(0), 0), (x + r(0), 0), (x + r(28), -112)], TINTE, 2.4) + text(x, 20, f'Gefäss {n}')
    s += hilfslinie(56, -100, 104, -100) + hilfslinie(184, -100, 274, -100) + mass_rechts(214, -100, 0, '25 cm')
    return svg(s, -16, -120, 338, 28, 'Drei Gefässe mit gleicher Bodenfläche, alle 25 Zentimeter hoch mit Wasser gefüllt: Gefäss 1 hat senkrechte Wände, Gefäss 2 wird nach oben weiter, Gefäss 3 wird nach oben enger.')


def f_tunnel():
    k = 30                                                        # Bildpunkte je Meter
    tief, mitte, d = 4.4 * k, 3.2 * k, 0.6 * k
    dach = 1.7 * k + 12
    s = nass(0, 0, 150, tief) + flaeche([(-9, -14), (0, -14), (0, tief), (290, tief), (290, tief + 9), (-9, tief + 9)], BETON, TINTE, 1.4)
    s += recht(150, -14, 13, tief + 14, BETON, TINTE, 0, 1.4) + recht(148.5, mitte - d / 2, 16, d, '#9fc4de', TINTE, 1, 1.6)
    s += recht(163, dach - 8, 127, 8, BETON, TINTE, 0, 1.4) + linie(290, dach, 290, tief, TINTE, 1.4)
    s += steht(250, tief, 1.7 * k) + hilfslinie(100, mitte, 147, mitte) + mass_senkrecht(100, 0, mitte, '3.2 m')
    s += text(8, tief - 12, 'Meerwasser', 'start', '#1f5fa8', 13) + zeiger(160, mitte, 180, mitte, 'Fenster')
    fisch = lambda x, y, r: f'<ellipse cx="{x}" cy="{y}" rx="9" ry="4.5" fill="#d9822b"/>' + flaeche([(x - r * 8, y), (x - r * 15, y - 5), (x - r * 15, y + 5)], '#d9822b')
    s += fisch(30, 26, 1) + fisch(34, 72, -1)
    return svg(s, -12, -22, 296, tief + 14, 'Schnitt durch ein Meerwasserbecken. In der Seitenwand sitzt ein rundes Fenster, seine Mitte liegt 3.2 Meter unter der Oberfläche. Dahinter steht eine Person in einem Gang.')


def f_barometer():
    k = 0.2                                                       # Bildpunkte je Millimeter
    h = 712 * k
    s = flaeche([(0, -18), (0, 14), (130, 14), (130, -18)], HG) + linie(0, -18, 130, -18, HGRAND, 2)
    s += recht(56, -18 - h, 18, h + 20, HG, 'none', 0, 0) + linie(56, -18 - h, 74, -18 - h, HGRAND, 2)
    s += pfad(f'M56 2 V{z(-18 - 860 * k)} Q56 {z(-28 - 860 * k)} 65 {z(-28 - 860 * k)} T74 {z(-18 - 860 * k)} V2', TINTE, 2.2) + zug([(0, -34), (0, 14), (130, 14), (130, -34)], TINTE, 3)
    s += hilfslinie(76, -18 - h, 110, -18 - h) + mass_rechts(104, -18 - h, -18, '712 mm') + zeiger(65, -18 - 800 * k, 100, -18 - 830 * k, 'Vakuum') + zeiger(20, -4, -14, -44, 'Quecksilber', 'end')
    return svg(s, -100, -206, 172, 20, 'Quecksilberbarometer: Ein oben geschlossenes Rohr steht in einer offenen Schale mit Quecksilber. Die Säule ist 712 Millimeter hoch, darüber ist ein Vakuum.')


def f_schraegrohr():
    w, k = math.radians(15), 1.55                                 # Bildpunkte je Millimeter
    c, sn = math.cos(w), math.sin(w)
    P = lambda u, v=0: (92 + u * c + v * sn, -u * sn + v * c)     # u längs des Rohrs, u = 0 auf der Höhe des Spiegels im Behälter
    q = 5
    s = flaeche([(0, 0), (74, 0), (74, 44), (0, 44)], NASS)
    # Rohr: aus dem Behälter unten rechts, Knick, dann schräg hinauf
    a0, a1, ende, ob = P(0, q), P(0, -q), 84 * k, 178
    s += flaeche([(74, 24), (86, 24), a1, P(ende, -q), P(ende, q), a0, (96, 34), (74, 34)], NASS)
    s += zug([(74, 24), (86, 24), a1, P(ob, -q)], TINTE, 2) + zug([(74, 34), (96, 34), a0, P(ob, q)], TINTE, 2) + linie(*P(ende, -q), *P(ende, q), NASSRAND, 2)
    s += zug([(30, -58), (30, -34), (0, -34), (0, 44), (74, 44), (74, 34)], TINTE, 2.6) + zug([(44, -58), (44, -34), (74, -34), (74, 24)], TINTE, 2.6) + linie(1, 0, 73, 0, NASSRAND, 2)
    s += hilfslinie(76, 0, 262, 0) + pfad(f'M{z(92 + 74)} 0 A74 74 0 0 0 {z(92 + 74 * c)} {z(-74 * sn)}', TINTE, 1.3) + text(92 + 84, -7, '15°', 'start')
    # Länge der Säule, parallel zum Rohr
    (x1, y1), (x2, y2) = P(0, -17), P(ende, -17)
    s += linie(x1, y1, x2, y2, TINTE, 1.2) + spitze(x1, y1, math.atan2(y1 - y2, x1 - x2), 8, TINTE) + spitze(x2, y2, math.atan2(y2 - y1, x2 - x1), 8, TINTE)
    s += linie(*P(0, -7), *P(0, -23), TINTE, 1.2) + linie(*P(ende, -7), *P(ende, -23), TINTE, 1.2)
    s += f'<g transform="rotate(-15 {z(P(ende / 2)[0])} {z(P(ende / 2)[1])})">' + text(P(ende / 2)[0], P(ende / 2)[1] - 23, '84 mm') + '</g>'
    s += zeichen(22, -14, 'p', '1') + text(37, -64, 'zum Lüftungskanal') + text(P(ob)[0] + 6, P(ob)[1] + 5, 'offen', 'start') + text(37, 28, 'Wasser', farbe='#1f5fa8', gr=13)
    return svg(s, -34, -80, 316, 52, 'Ein Behälter mit Wasser ist oben an einen Lüftungskanal angeschlossen, dort herrscht der Druck p eins. Unten geht ein Glasrohr ab, das mit 15 Grad ansteigt und oben offen ist. Das Wasser steht im Rohr 84 Millimeter weiter als auf der Höhe des Spiegels im Behälter.')


def f_einmachglas():
    s = linie(-20, 1, 200, 1, GRAU, 2) + pfad('M52 -112 V-100 Q40 -96 40 -84 V-10 Q40 -1 50 -1 H126 Q136 -1 136 -10 V-84 Q136 -96 124 -100 V-112', TINTE, 2.6, GLAS)
    s += flaeche([(42, -70), (134, -70), (134, -10), (127, -2.5), (49, -2.5), (42, -10)], '#f2c879') + linie(42, -70, 134, -70, '#c98a2b', 2)
    s += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="10" fill="#e39a3b" stroke="#b9711a" stroke-width="1.2"/>' for x, y in ((62, -16), (92, -14), (118, -18), (74, -36), (106, -38), (60, -54), (90, -56), (120, -56)))
    s += recht(48, -116, 80, 4, '#c0392b', TINTE, 0, 1) + recht(46, -125, 84, 9, GLAS, TINTE, 3, 2.2)
    s += mass(52, 124, -138, '') + text(88, -147, '8.0 cm') + zeiger(120, -86, 152, -74, 'Luft') + zeiger(126, -120.5, 152, -112, 'Deckel')
    return svg(s, -24, -164, 214, 10, 'Ein Einmachglas mit Glasdeckel und Gummiring. Zwischen den Früchten und dem Deckel ist noch etwas Luft. Die Öffnung hat 8.0 Zentimeter Durchmesser.')


def urohr(xl, xr, boden_, oben, r):
    """U-Rohr mit den Achsen xl und xr, Innenradius r, gerader Teil von oben bis boden_: (Umriss aussen, Umriss innen)."""
    ra, ri = (xr - xl) / 2 + r, (xr - xl) / 2 - r
    return (pfad(f'M{z(xl - r)} {z(oben)} V{z(boden_)} A{z(ra)} {z(ra)} 0 0 0 {z(xr + r)} {z(boden_)} V{z(oben)}', TINTE, 2.2)
            + pfad(f'M{z(xl + r)} {z(oben)} V{z(boden_)} A{z(ri)} {z(ri)} 0 0 0 {z(xr - r)} {z(boden_)} V{z(oben)}', TINTE, 2.2))


def urohr_inhalt(xl, xr, boden_, yl, yr, r, farbe):
    ra, ri = (xr - xl) / 2 + r, (xr - xl) / 2 - r
    return pfad(f'M{z(xl - r)} {z(yl)} V{z(boden_)} A{z(ra)} {z(ra)} 0 0 0 {z(xr + r)} {z(boden_)} V{z(yr)} H{z(xr - r)} V{z(boden_)} A{z(ri)} {z(ri)} 0 0 1 {z(xl + r)} {z(boden_)} V{z(yl)} Z', 'none', 0, farbe)


def f_urohr_oel():
    k, r = 5.2, 10
    oel, wasser = 18 * k, 16.5 * k
    s = urohr_inhalt(0, 90, 24, 0, -wasser, r, NASS) + recht(-r, -oel, 2 * r, oel, OEL, 'none', 0, 0) + linie(-r, -oel, r, -oel, OELRAND, 2) + linie(-r, 0, r, 0, OELRAND, 1.6) + linie(90 - r, -wasser, 90 + r, -wasser, NASSRAND, 2)
    s += urohr(0, 90, 24, -124, r) + hilfslinie(-34, 0, 124, 0) + mass_senkrecht(-26, -oel, 0, '18.0 cm') + mass_rechts(116, -wasser, 0, '16.5 cm')
    s += zeiger(4, -52, 24, -64, 'Öl') + text(45, 40, 'Wasser', gr=13)
    return svg(s, -92, -134, 184, 86, 'U-Rohr mit Wasser. Im linken Schenkel steht über dem Wasser eine 18.0 Zentimeter hohe Ölsäule. Rechts steht das Wasser 16.5 Zentimeter über der Höhe der Grenzfläche.')


def f_vakuum():
    k, r = 0.36, 8                                                # Bildpunkte je Millimeter Quecksilber
    h = 185 * k
    xl, xr = 100, 160
    s = urohr_inhalt(xl, xr, 34, -h / 2, h / 2, r, HG) + linie(xl - r, -h / 2, xl + r, -h / 2, HGRAND, 2) + linie(xr - r, h / 2, xr + r, h / 2, HGRAND, 2)
    ra, ri = 30 + r, 30 - r
    s += pfad(f'M54 -86 H{xl + r} V34 A{ri} {ri} 0 0 0 {xr - r} 34 V-86', TINTE, 2.2) + pfad(f'M54 {-86 + 2 * r} H{xl - r} V34 A{ra} {ra} 0 0 0 {xr + r} 34 V-86', TINTE, 2.2)
    s += recht(-46, -112, 100, 78, '#eef1f4', TINTE, 14, 2.6) + linie(54, -84.8, 54, -71.2, '#eef1f4', 4) + zeichen(-6, -68, 'p', '1') + text(4, -20, 'Behälter')
    s += hilfslinie(xl + r, -h / 2, 206, -h / 2) + hilfslinie(xr + r, h / 2, 206, h / 2) + mass_rechts(198, -h / 2, h / 2, '185 mm') + text(xr, -94, 'offen') + zeiger(130, 63, 106, 84, 'Quecksilber', 'end')
    return svg(s, -52, -118, 266, 92, 'Ein Behälter ist an ein U-Rohr mit Quecksilber angeschlossen. Der andere Schenkel ist offen. Auf der Seite des Behälters steht das Quecksilber 185 Millimeter höher.')


def f_heizoel():
    k = 52
    o, wa = 1.90 * k, 0.35 * k
    s = linie(-60, wa + 17, 218, wa + 17, GRAU, 2) + ''.join(recht(x, wa + 3, 16, 14, GRAU, TINTE, 1) for x in (8, 126))
    s += recht(0, -10 - o, 150, o + wa + 13, '#fff', TINTE, 4, 3) + recht(1.5, -o, 147, o, OEL, 'none', 0, 0) + recht(1.5, 0, 147, wa + 2, NASS, 'none', 0, 0) + linie(1.5, -o, 148.5, -o, OELRAND, 2) + linie(1.5, 0, 148.5, 0, NASSRAND, 1.6)
    s += recht(60, -18 - o, 30, 8, GRAU, TINTE, 2) + linie(75, -18 - o, 75, -28 - o, TINTE, 3) + pfad(f'M68 {z(-34 - o)} H82', TINTE, 3) + linie(75, -34 - o, 75, -26 - o, TINTE, 3)
    s += text(76, -o / 2 + 5, 'Heizöl') + text(76, wa / 2 + 5, 'Wasser', farbe='#1f5fa8') + mass_senkrecht(-14, -o, 0, '1.90 m') + mass_senkrecht(-14, 0, wa, '0.35 m')
    s += recht(150, wa - 5, 18, 6, METALL, TINTE, 0, 1.4) + kreis(180, wa - 2, 13, '#fff', TINTE, 2) + zeichen(180, wa + 2, 'p', anker='middle')
    return svg(s, -74, -o - 42, 222, wa + 24, 'Tank mit Heizöl. Unten hat sich eine 0.35 Meter hohe Wasserschicht gesammelt, darüber stehen 1.90 Meter Öl. Am Boden ist ein Manometer angeschlossen.')


def f_standrohr():
    k = 46
    s = boden(-30, 190, 72) + recht(0, 0, 0.8 * k * 2.6, 70, NASS, TINTE, 2, 3) + recht(-6, -7, 0.8 * k * 2.6 + 12, 8, METALL, TINTE, 2)
    x, h = 48, 2.5 * k
    s += recht(x - 4, -h, 8, h + 2, NASS, 'none', 0, 0) + linie(x - 4, -h, x - 4, 1, TINTE, 2) + linie(x + 4, -h - 12, x + 4, 1, TINTE, 2) + linie(x - 4, -h - 12, x - 4, -h, TINTE, 2) + linie(x - 4, -h, x + 4, -h, NASSRAND, 2)
    s += hilfslinie(x + 6, -h, 116, -h) + mass_rechts(108, -h, -7, '2.50 m') + zeiger(x, -70, 22, -84, 'Rohr', 'end') + zeiger(92, -3, 122, 20, 'Deckel') + text(48, 42, 'Wasser', farbe='#1f5fa8')
    return svg(s, -34, -h - 20, 194, 86, 'Ein ganz mit Wasser gefüllter, geschlossener Tank steht auf dem Boden. Aus dem Deckel ragt ein dünnes Rohr, in dem das Wasser 2.50 Meter hoch steht.')


# ── C: Ausgangsfiguren ────────────────────────────────────────────────────────────────────────────
def hydraulik(wl, wr, yl, yr, abstand=64, hoch=74, rohr=12):
    """Zwei stehende Zylinder, unten verbunden und mit Öl gefüllt. Breiten im Verhältnis der Durchmesser; yl, yr: Unterseite der Kolben."""
    xr = wl + abstand
    e = xr + wr
    s = flaeche([(0, -yl), (wl, -yl), (wl, -rohr), (xr, -rohr), (xr, -yr), (e, -yr), (e, 0), (0, 0)], OEL)
    s += zug([(0, -hoch), (0, 0), (e, 0), (e, -hoch)], TINTE, 3) + zug([(wl, -hoch), (wl, -rohr), (xr, -rohr), (xr, -hoch)], TINTE, 3)
    return s + recht(1.4, -yl - 9, wl - 2.8, 9, METALL, TINTE, 1, 1.4) + recht(xr + 1.4, -yr - 9, wr - 2.8, 9, METALL, TINTE, 1, 1.4)


def f_spritzen():
    s = flaeche([(66, -8), (140, -8), (144, -3.4), (153, -3.4), (153, 3.4), (144, 3.4), (140, 8), (66, 8)], OEL) + flaeche([(243, -18), (196, -18), (192, -3.4), (186, -3.4), (186, 3.4), (192, 3.4), (196, 18), (243, 18)], OEL)
    s += pfad('M152 0 H188', TINTE, 7) + pfad('M152 0 H188', OEL, 3.6)                                                           # Schlauch
    s += zug([(62, -8), (140, -8), (144, -3.4), (153, -3.4)], TINTE, 2.2) + zug([(62, 8), (140, 8), (144, 3.4), (153, 3.4)], TINTE, 2.2) + zug([(62, -15), (62, 15)], TINTE, 3.4)
    s += zug([(276, -18), (196, -18), (192, -3.4), (186, -3.4)], TINTE, 2.2) + zug([(276, 18), (196, 18), (192, 3.4), (186, 3.4)], TINTE, 2.2) + zug([(276, -26), (276, 26)], TINTE, 3.4)
    s += recht(12, -2.6, 48, 5.2, METALL, TINTE, 0, 1.2) + recht(60, -7, 7, 14, GRAU, TINTE, 1, 1.2) + recht(7, -12, 5, 24, METALL, TINTE, 2, 1.4)
    s += recht(249, -3.4, 47, 6.8, METALL, TINTE, 0, 1.2) + recht(242, -16.8, 8, 33.6, GRAU, TINTE, 1, 1.2) + recht(296, -18, 5, 36, METALL, TINTE, 2, 1.4)
    s += text(96, -24, 'Spritze 1') + text(228, -34, 'Spritze 2') + zeichen(56, 34, 'A', '1') + text(76, 34, '= 1.2 cm²', 'start') + zeichen(188, 44, 'A', '2') + text(208, 44, '= 6.0 cm²', 'start')
    return svg(s, -2, -50, 310, 54, 'Zwei verschieden weite Spritzen sind durch einen Schlauch verbunden und ganz mit Wasser gefüllt. Kolbenfläche 1.2 Quadratzentimeter bei Spritze 1 und 6.0 Quadratzentimeter bei Spritze 2.').replace(OEL, NASS)


def f_obstpresse():
    s = boden(-36, 226, 2.5) + hydraulik(16, 86, 46, 34)
    s += recht(5, -108, 6, 53, METALL, TINTE, 1, 1.2) + recht(-12, -113, 40, 7, '#54381f', TINTE, 3)                               # Pumpkolben mit Griff
    s += recht(110, -84, 26, 41, METALL, TINTE, 1, 1.4) + recht(82, -92, 82, 8, METALL, TINTE, 1, 1.6)                            # Presskolben mit Platte
    s += recht(66, -182, 9, 183, GRAU, TINTE, 0, 1.4) + recht(171, -182, 9, 183, GRAU, TINTE, 0, 1.4) + recht(60, -194, 126, 13, GRAU, TINTE, 2)
    s += ''.join(kreis(x, y, 8.5, '#c9503f', '#7d2a1f', 1.2) for x, y in ((96, -102), (114, -101), (132, -102), (150, -101), (105, -117), (123, -117), (141, -117), (96, -132), (114, -132), (132, -133), (150, -132)))
    s += recht(82, -146, 82, 54, 'none', '#8a5a2b', 1, 1.8) + ''.join(linie(x, -146, x, -92, '#8a5a2b', 1.4) for x in (98, 115, 131, 148)) + recht(86, -158, 74, 11, HOLZ, TINTE, 1, 1.4) + recht(116, -182, 14, 24, HOLZ, TINTE, 0, 1.4)
    s += text(-10, -30, 'Pump-', 'end', gr=13) + text(-10, -15, 'kolben', 'end', gr=13) + text(123, -12, 'Öl', gr=13) + zeiger(153, -38, 192, -52, 'Presskolben')
    return svg(s, -62, -200, 276, 20, 'Obstpresse im Schnitt: Ein schmaler Pumpkolben und ein breiter Presskolben sind über Öl verbunden. Der Presskolben hebt eine Platte mit einem Korb voller Äpfel gegen einen festen Rahmen.')


def f_stuhl():
    s = boden(-30, 230, 2.5) + hydraulik(15, 75, 50, 30)
    s += recht(4.5, -104, 6, 45, METALL, TINTE, 1, 1.2) + recht(-10, -110, 35, 7, GRAU, TINTE, 3)
    x = 79 + 37.5
    s += recht(x - 11, -92, 22, 53, METALL, TINTE, 1, 1.4) + recht(x - 40, -103, 84, 11, GRAU, TINTE, 2)
    kissen = lambda p, b=17: zug(p, TINTE, b + 3) + zug(p, '#8db7b0', b)
    s += kissen([(x - 62, -80), (x - 40, -112), (x + 34, -112), (x + 74, -172)]) + kissen([(x + 82, -184), (x + 91, -197)], 13)
    s += mass_aussen(0, 15, 24, '12 mm') + mass(79, 154, 24, '60 mm').replace('y="42"', 'y="48"') + text(116.5, -10, 'Öl', gr=13)
    return svg(s, -36, -212, 236, 56, 'Ein Behandlungsstuhl steht auf einem breiten Hubkolben mit 60 Millimetern Durchmesser. Über Öl ist er mit einem Pumpkolben von 12 Millimetern Durchmesser verbunden.')


def f_hubtisch():
    s = boden(-36, 230, 2.5) + hydraulik(14, 86, 50, 26)
    s += recht(4, -108, 6, 49, METALL, TINTE, 1, 1.2) + recht(-12, -114, 38, 7, '#54381f', TINTE, 3)
    s += recht(110, -96, 22, 61, METALL, TINTE, 1, 1.4) + recht(64, -105, 114, 9, GRAU, TINTE, 2) + recht(82, -157, 78, 51, HOLZ) + linie(82, -140, 160, -140, '#b98f55', 1) + linie(82, -123, 160, -123, '#b98f55', 1)
    s += zeiger(170, -100, 190, -84, 'Tisch') + text(121, -8, 'Öl', gr=13)
    s += text(-8, -24, 'Pumpe', 'end', gr=13)
    return svg(s, -56, -166, 236, 20, 'Ein Hubtisch mit einer Kiste steht auf einem breiten Kolben. Über Öl ist er mit einer schmalen Handpumpe verbunden. Nicht massstäblich.')


def f_wassersack():
    k = 80                                                        # Bildpunkte je Meter
    p, h = 1.7 * k, 0.40 * k
    schlauch = lambda d, farbe, b: f'<path d="{d}" fill="none" stroke="{farbe}" stroke-width="{b}"/>'             # gerades, offenes Ende
    s = boden(-60, 130) + pfad('M-34 -1 Q-42 -1 -42 -9 Q-42 -18 -32 -18 H32 Q42 -18 42 -9 Q42 -1 34 -1 Z', TINTE, 2, NASS) + recht(-16, -24, 32, 6, HOLZ, TINTE, 1)
    s += steht(-2, -24, p) + schlauch('M40 -8 H64 Q70 -8 70 -14 V-176', TINTE, 8) + schlauch('M40 -8 H64 Q70 -8 70 -14 V-177', '#fff', 4.6) + schlauch(f'M39 -8 H64 Q70 -8 70 -14 V{z(-18 - h)}', '#8fbfe3', 4.6)
    s += hilfslinie(42, -18, 100, -18) + hilfslinie(76, -18 - h, 100, -18 - h) + mass_rechts(94, -18 - h, -18, '') + zeichen(104, -18 - h / 2 + 5, 'h') + zeiger(-13, -21, -48, -44, 'Brett', 'end') + text(-50, -6, 'Wassersack', 'end', gr=13) + text(80, -150, 'Schlauch,', 'start', gr=13) + text(80, -134, 'oben offen', 'start', gr=13)
    return svg(s, -122, -184, 150, 14, 'Eine Person steht auf einem kleinen Brett, das auf einem Wassersack liegt. Vom Sack führt ein durchsichtiger, oben offener Schlauch senkrecht nach oben, darin steht das Wasser um h höher als die Unterseite des Bretts.')


def f_wagenheber():
    s = boden(-24, 306, 2.5)
    # links Hubkolben, rechts Pumpkolben mit Hebel
    s += flaeche([(0, -34), (70, -34), (70, -12), (112, -12), (112, -44), (128, -44), (128, 0), (0, 0)], OEL) + zug([(0, -74), (0, 0), (128, 0), (128, -74)], TINTE, 3) + zug([(70, -74), (70, -12), (112, -12), (112, -74)], TINTE, 3)
    s += recht(1.4, -43, 67.2, 9, METALL, TINTE, 1, 1.4) + recht(23, -112, 24, 69, METALL, TINTE, 1, 1.4) + recht(13, -119, 44, 7, GRAU, TINTE, 2)
    # Auto von hinten, in der Mitte angehoben
    s += ''.join(recht(x, -136, 13, 27, '#2b2b2b', TINTE, 4) for x in (-11, 68)) + pfad('M0 -152 L11 -181 Q13 -185 18 -185 H52 Q57 -185 59 -181 L70 -152 Z', TINTE, 1.8, '#8fa3b5')
    s += flaeche([(8, -155), (16, -178), (54, -178), (62, -155)], '#e3edf4', TINTE, 1.2) + recht(-14, -153, 98, 33, '#8fa3b5', TINTE, 6, 1.8)
    s += recht(-11, -149, 13, 8, '#c0392b', TINTE, 2, 1) + recht(68, -149, 13, 8, '#c0392b', TINTE, 2, 1) + recht(20, -146, 30, 8, '#fff', TINTE, 1, 1) + linie(-13, -131, 83, -131, TINTE, 1.2)
    s += recht(113.4, -53, 13.2, 9, METALL, TINTE, 1, 1.4) + recht(117.4, -90, 5.2, 37, METALL, TINTE, 1, 1.2)
    s += recht(89, -92, 8, 80, GRAU, TINTE, 1, 1.4) + recht(85, -96.5, 200, 7, METALL, TINTE, 3, 1.4) + recht(262, -98.5, 36, 11, '#54381f', TINTE, 4, 1.4) + kreis(93, -93, 3.4, TINTE) + kreis(120, -93, 3, '#fff')
    s += hilfslinie(93, -98, 93, -144) + hilfslinie(120, -98, 120, -114) + hilfslinie(280, -100, 280, -144) + mass(93, 120, -108, '') + text(126, -104, '4.0 cm', 'start') + mass(93, 280, -138, '') + text(186, -145, '48 cm')
    s += text(196, -72, 'Hebel', gr=13)
    return svg(s, -28, -194, 310, 18, 'Wagenheber im Schnitt, nicht massstäblich: Ein Hebel drückt 4.0 Zentimeter neben seinem Drehpunkt auf den schmalen Pumpkolben, die Hand greift 48 Zentimeter neben dem Drehpunkt an. Über Öl hebt der breite Hubkolben ein Auto, das von hinten zu sehen ist.')


# ── D: Ausgangsfiguren ────────────────────────────────────────────────────────────────────────────
def becken(b, tief, voll, farbe=NASS, rand=NASSRAND):
    """Offenes Becken der Breite b und Höhe tief, bis zur Höhe voll gefüllt; Boden bei y = 0."""
    return nass(0, -voll, b, voll, farbe, rand) + zug([(0, -tief), (0, 0), (b, 0), (b, -tief)], TINTE, 3)


def f_drei_wuerfel():
    a, s = 28, becken(236, 128, 112) + recht(-14, -158, 264, 7, HOLZ) + linie(-8, -151, -8, 0, GRAU, 4) + linie(244, -151, 244, 0, GRAU, 4) + linie(-22, 2, 258, 2, GRAU, 2)
    for x, tief, n, farbe in ((44, 34, '1', '#e3e7eb'), (118, 34, '2', '#8f98a3'), (192, 76, '3', '#e3e7eb')):
        s += linie(x, -151, x, -112 + tief - a / 2, TINTE, 1.4) + recht(x - a / 2, -112 + tief - a / 2, a, a, farbe) + text(x, -112 + tief + 5, n, mehr=' font-weight="600"')
    s += text(44, -48, 'Aluminium', gr=13) + text(118, -48, 'Stahl', gr=13) + text(192, -8, 'Aluminium', gr=13)
    return svg(s, -26, -164, 262, 10, 'Drei gleich grosse Würfel hängen an Schnüren ganz unter Wasser: Würfel 1 aus Aluminium und Würfel 2 aus Stahl gleich tief, Würfel 3 aus Aluminium tiefer.')


def f_waagen():
    k, s = 3.1, linie(-12, 1, 312, 1, GRAU, 2)
    waage = lambda x: recht(x, -26, 112, 24, '#e8ebee', TINTE, 5) + recht(x + 6, -34, 100, 7, METALL, TINTE, 2) + recht(x + 34, -21, 44, 14, '#cfe0d0', GRAU, 2, 1.2) + text(x + 56, -9.5, '?', gr=13)
    a, b = 16.44 * k, 9.1 * k
    s += waage(8) + recht(64 - a / 2, -34 - a, a, a, HOLZ, TINTE, 1) + ''.join(linie(64 - a / 2, -34 - a * q, 64 + a / 2, -34 - a * q, '#b98f55', 1) for q in (0.25, 0.5, 0.75)) + text(64, -96, 'Holz')
    s += waage(180) + flaeche([(236 - b / 2, -34), (236 - b / 2 - 2, -34 - b * 0.55), (236 - b * 0.2, -34 - b), (236 + b * 0.35, -34 - b * 0.93), (236 + b / 2 + 2, -34 - b * 0.4), (236 + b / 2, -34)], '#a9a59c', TINTE) + text(236, -76, 'Stein')
    return svg(s, -16, -114, 316, 8, 'Zwei gleiche elektronische Waagen. Auf der einen liegt ein grosser Holzwürfel, auf der anderen ein kleiner Stein.')


def f_ankerstein():
    s = nass(-30, 0, 310, 150) + flaeche([(-30, 150), (-30, 138), (40, 142), (120, 136), (200, 143), (280, 138), (280, 150)], '#cdb98f')
    s += pfad('M0 -24 H150 L134 14 H12 Z', TINTE, 2, '#b5533c') + recht(18, -58, 42, 34, '#fff', TINTE, 2) + recht(26, -51, 26, 14, '#bcd6e6', TINTE, 1, 1.2)
    s += recht(112, -104, 7, 80, METALL, TINTE, 1, 1.4) + pfad('M115 -100 H192', TINTE, 7.5) + pfad('M115 -100 H192', METALL, 4.8) + linie(118, -72, 146, -99, TINTE, 3) + kreis(192, -96, 6, FLAECHE) + recht(104, -34, 23, 12, GRAU, TINTE, 2)
    s += linie(198, -96, 198, 62, TINTE, 1.8) + linie(187, -92, 126, -30, TINTE, 1.4) + pfad('M198 62 L184 76 M198 62 L212 76', TINTE, 1.8) + recht(180, 76, 36, 43, BETON, TINTE, 1)
    s += zeiger(208, 98, 226, 98, 'Betonstein') + text(206, 34, 'Seil', 'start') + text(8, 60, 'Wasser', 'start', '#1f5fa8')
    s = s.replace(nass(-30, 0, 310, 150), nass(-30, 0, 330, 150)).replace('(280, 138)', '(300, 138)').replace('200,143 280,138 280,150', '200,143 300,138 300,150')
    return svg(s, -34, -112, 304, 152, 'Ein Arbeitsboot lässt mit einem kleinen Kran einen quaderförmigen Betonstein an einem Seil ins Wasser. Der Stein ist ganz unter Wasser und berührt den Grund nicht.')


def f_kraftmesser():
    def stativ(x, wert, wasser):
        s = recht(x - 14, -6, 88, 6, GRAU, TINTE, 1) + recht(x - 6, -204, 5, 198, METALL, TINTE, 1, 1.2) + recht(x - 8, -200, 60, 5, METALL, TINTE, 1, 1.2)
        m_ = x + 44
        s += linie(m_, -195, m_, -186, TINTE, 1.6) + recht(m_ - 7, -186, 14, 52, '#fff', TINTE, 2, 1.6) + ''.join(linie(m_ - 6, -180 + 6 * i, m_ - 1, -180 + 6 * i, GRAU, 1) for i in range(8))
        y = -186 + 6 + 42 * wert / 2.5
        s += linie(m_ - 6, y, m_ + 6, y, '#b3261e', 2) + linie(m_, -134, m_, -72, TINTE, 1.4) + text(m_ + 12, -156, f'{wert:.2f} N', 'start', mehr=' font-weight="600"')
        if wasser:
            s += recht(m_ - 27, -84, 54, 76, NASS, 'none', 0, 0) + linie(m_ - 27, -84, m_ + 27, -84, NASSRAND, 2) + zug([(m_ - 28, -98), (m_ - 28, -8), (m_ + 28, -8), (m_ + 28, -98)], TINTE, 2) + linie(m_, -100, m_, -72, TINTE, 1.4)
        return s + flaeche([(m_ - 5, -72), (m_ + 6, -72), (m_ + 14, -60), (m_ + 10, -44), (m_ - 4, -40), (m_ - 14, -48), (m_ - 13, -62)], '#d8cfe6', TINTE)
    s = linie(-10, 1, 300, 1, GRAU, 2) + stativ(20, 1.86, False) + stativ(180, 1.16, True) + text(64, 20, 'in Luft') + text(224, 20, 'in Wasser')
    return svg(s, -14, -212, 304, 28, 'Ein Stein hängt an einem Kraftmesser. In Luft zeigt dieser 1.86 Newton, ganz in Wasser getaucht 1.16 Newton. Der Stein berührt das Gefäss nicht.')


def f_truhe():
    k = 1.7                                                       # Bildpunkte je Zentimeter
    b, h, stand, B, x = 110 * k, 85 * k, 3.0 * k, 280, 60
    s = flaeche([(-12, -h - 60), (0, -h - 60), (0, 0), (B, 0), (B, -h - 60), (B + 12, -h - 60), (B + 12, 11), (-12, 11)], BETON, TINTE, 1.4) + nass(0.7, -stand, B - 1.4, stand - 0.7)
    s += recht(x, -h, b, h - 0.7, '#fbfbf9', TINTE, 4, 1.8) + linie(x, -h + 20, x + b, -h + 20, TINTE, 1.4) + recht(x + b / 2 - 20, -h + 16, 40, 7, METALL, TINTE, 2, 1.2)
    s += ''.join(linie(x + b - 46, y, x + b - 14, y, GRAU, 1.4) for y in (-34, -28, -22)) + kreis(x + 16, -28, 3, '#5a9e5f', TINTE, 1)
    s += mass(x, x + b, -h - 18, '') + text(x + b / 2, -h - 27, '1.10 m') + mass_senkrecht(x - 14, -h, 0, '') + f'<text x="{z(x - 24)}" y="{z(-h / 2)}" text-anchor="middle" font-size="14" fill="{TINTE}" transform="rotate(-90 {z(x - 24)} {z(-h / 2)})">0.85 m</text>'
    s += zeiger(22, -stand / 2, 40, 32, 'Wasser') + text(x + b / 2, -h / 2 + 8, 'Tiefkühltruhe', gr=13)
    return svg(s, -14, -h - 58, B + 14, 42, 'Eine Tiefkühltruhe steht in einem Keller, in dem das Wasser 3.0 Zentimeter hoch steht. Sie ist 1.10 Meter lang und 0.85 Meter hoch.')


def f_badeinsel():
    k = 78                                                        # Bildpunkte je Meter
    b, h, e = 2.80 * k, 0.45 * k, 0.0815 * k
    s = nass(-46, 0, b + 124, 72) + recht(0, e - h, b, h, '#e8edf0', TINTE, 3, 1.8) + recht(-3, e - h, b + 6, 6, HOLZ, TINTE, 1, 1.4)
    s += f'<rect x="1" y="0" width="{z(b - 2)}" height="{z(e - 1)}" fill="{NASS}" fill-opacity="0.75"/>' + linie(1, 0, b - 1, 0, NASSRAND, 1.4)
    # Badeleiter links, mit Haltebogen auf der Insel
    s += pfad(f'M10 {z(e - h)} V{z(e - h - 26)} Q10 {z(e - h - 33)} 3 {z(e - h - 33)} H-4 Q-11 {z(e - h - 33)} -11 {z(e - h - 26)} V44', METALL, 4) + ''.join(linie(-18, y, -5, y, GRAU, 3) for y in (8, 22, 36))
    s += recht(b / 2 - 7, e + 1, 14, 9, TINTE, TINTE, 2, 1) + zeiger(b / 2, e + 7, b / 2 + 22, 44, 'Sensor')
    s += hilfslinie(b + 4, e - h, b + 24, e - h) + hilfslinie(b + 2, e, b + 24, e) + mass_rechts(b + 16, e - h, e, '45 cm') + mass(0, b, e - h - 46, '') + text(b / 2, e - h - 55, '2.80 m')
    return svg(s, -44, -98, b + 76, 66, 'Runde Badeinsel mit Leiter von der Seite: ein Zylinder mit 2.80 Metern Durchmesser und 45 Zentimetern Höhe. Sie schwimmt in einem See, in der Mitte der Unterseite sitzt ein Sensor.')


def f_modellballon():
    s = '<g transform="translate(15.2 -10) scale(0.8)">' + pfad('M62 -84 C40 -104 14 -128 14 -164 C14 -200 40 -222 76 -222 C112 -222 138 -200 138 -164 C138 -128 112 -104 90 -84 Z', TINTE, 2, '#f3d9a6')
    for x in (36, 116):
        s += pfad(f'M{z(76 + (x - 76) * 0.38)} -84 C{z(76 + (x - 76) * 0.7)} -112 {x} -134 {x} -164 C{x} -194 {z(76 + (x - 76) * 0.7)} -214 76 -222', '#c79a4a', 1.2)
    s += recht(60, -86, 32, 5, GRAU, TINTE, 1, 1.4) + '</g>' + boden(-60, 214) + text(76, -138, 'warme Luft', gr=13) + steht(-24, 0, 84) + text(140, -168, 'kühlere Luft', 'start', gr=13)
    s += recht(168, -30, 34, 29, METALL, TINTE, 3) + recht(174, -38, 22, 8, GRAU, TINTE, 1, 1.4) + text(185, -46, 'Heizgebläse', gr=13)
    return svg(s, -66, -198, 232, 14, 'Ein unten offener Ballon aus dünner Folie schwebt frei in einer Halle. Er ist mit warmer Luft gefüllt. Daneben stehen eine Person und ein Heizgebläse am Boden.')


def f_taucherin():
    s = nass(-10, 0, 300, 178) + flaeche([(-10, 178), (-10, 166), (70, 170), (170, 163), (290, 170), (290, 178)], '#cdb98f')
    st = lambda p, b, f='#3d4a57': zug(p, f, b)
    x, y = 154, 92                                               # Schulter; die Taucherin liegt waagrecht, Kopf rechts
    s += st([(x, y), (x - 52, y + 2)], 20) + st([(x - 52, y + 2), (x - 84, y + 8), (x - 108, y - 6)], 10) + st([(x - 52, y + 2), (x - 86, y + 2), (x - 112, y + 6)], 10)
    s += flaeche([(x - 106, y - 11), (x - 142, y - 22), (x - 140, y - 8), (x - 108, y - 2)], '#e0a030', TINTE, 1.2) + flaeche([(x - 110, y + 1), (x - 146, y + 1), (x - 144, y + 15), (x - 110, y + 11)], '#e0a030', TINTE, 1.2)
    s += recht(x - 58, y - 27, 56, 13, '#d9b63a', TINTE, 6, 1.4) + recht(x - 4, y - 24, 8, 7, METALL, TINTE, 1, 1.2)
    s += zug([(x - 44, y), (x - 6, y)], '#b5533c', 22) + st([(x - 6, y + 6), (x + 8, y + 28), (x + 32, y + 30)], 8)
    s += kreis(x + 22, y - 3, 11, '#3d4a57', '#3d4a57') + recht(x + 24, y - 9, 11, 9, '#bcd6e6', TINTE, 2, 1.2) + pfad(f'M{x + 4} {y - 20} Q{x + 40} {y - 26} {x + 33} {y + 3}', TINTE, 2.2) + recht(x + 27, y + 1, 9, 6, TINTE, TINTE, 2, 1)
    s += zeiger(x - 26, y + 3, x - 30, y + 40, '', 'middle') + text(x - 30, y + 54, 'Weste mit Luft') + mass_senkrecht(230, 0, y, '') + text(239, y / 2 + 5, '10 m', 'start') + hilfslinie(x + 40, y, 236, y)
    return svg(s, -14, -10, 294, 182, 'Eine Taucherin liegt waagrecht im Wasser, 10 Meter unter der Oberfläche. Sie trägt eine Weste, in der etwas Luft ist.')


def f_boje():
    s = nass(-90, 0, 230, 150) + flaeche([(-90, 150), (-90, 132), (140, 132), (140, 150)], '#cdb98f') + recht(-34, -35, 68, 58, '#e0702e', TINTE, 6) + recht(-34, -18, 68, 11, '#fff', TINTE, 0, 1)
    s += recht(-3, -67, 6, 32, METALL, TINTE, 1, 1.2) + kreis(0, -71, 7, '#ffd54a') + linie(-90, 0, -34, 0, NASSRAND, 2) + linie(34, 0, 140, 0, NASSRAND, 2)
    s += pfad('M-5 23 V30 H5 V23', TINTE, 2)
    glied = lambda x, y, w: f'<ellipse cx="{z(x)}" cy="{z(y)}" rx="3.2" ry="6" fill="none" stroke="{TINTE}" stroke-width="1.8" transform="rotate({w} {z(x)} {z(y)})"/>'
    s += ''.join(glied(0, 35 + 8.9 * i, 0) for i in range(11)) + ''.join(glied(6 + 9.4 * i, 130, 90) for i in range(6)) + recht(58, 110, 40, 24, BETON, TINTE, 2)
    s += zeiger(3, 76, 26, 68, 'Kette') + text(78, 127, 'Anker', gr=13)
    return svg(s, -94, -83, 144, 152, 'Eine zylindrische Boje schwimmt aufrecht. Unten hängt eine Kette, die bis zum Grund reicht und dort zu einem Anker führt.')


def f_messboje():
    s = nass(-100, 0, 220, 170) + flaeche([(-100, 170), (-100, 154), (120, 154), (120, 170)], '#cdb98f') + kreis(0, 62, 27, '#e9b84a') + recht(-28, 58, 56, 8, '#54381f', TINTE, 2, 1.2)
    s += recht(-9, 26, 18, 10, METALL, TINTE, 2, 1.2) + linie(0, 89, 0, 134, TINTE, 1.8) + recht(-22, 134, 44, 22, BETON, TINTE, 2) + text(38, 58, 'Messboje', 'start') + text(8, 118, 'Seil', 'start') + text(30, 148, 'Anker', 'start')
    return svg(s, -104, -8, 124, 174, 'Eine kugelförmige Messboje wird ganz unter Wasser von einem Seil festgehalten, das zu einem Anker am Grund führt.')


def f_betontrog():
    k = 190
    b, h, d = 0.8 * k, 0.4 * k, 0.05 * k
    s = linie(-14, 2, b + 14, 2, GRAU, 2) + flaeche([(0, 0), (b, 0), (b, -h), (b - d, -h), (b - d, -d), (d, -d), (d, -h), (0, -h)], BETON, TINTE, 2)
    s += mass(0, b, 20, '0.80 m') + mass_rechts(b + 24, -h, 0, '0.40 m') + text(b / 2, -h / 2 + 2, 'leer', gr=13)
    s += linie(-20, -h - 12, 0, -h - 12, TINTE, 1.2) + linie(d, -h - 12, d + 20, -h - 12, TINTE, 1.2) + spitze(0, -h - 12, 0, 8, TINTE) + spitze(d, -h - 12, math.pi, 8, TINTE) + linie(0, -h - 19, 0, -h - 3, TINTE, 1.2) + linie(d, -h - 19, d, -h - 3, TINTE, 1.2) + text(d + 26, -h - 7, 'überall 5.0 cm', 'start')
    return svg(s, -26, -h - 28, b + 90, 46, 'Oben offener Betontrog im Querschnitt: aussen 0.80 Meter breit und 0.40 Meter hoch, Wände und Boden überall 5.0 Zentimeter dick.')


# ── Kräfteskizzen: Kräfte in N, daraus zeichnet plan() die Pfeile ────────────────────────────────
NEBEN = {'F_G': (0.14, 0), 'F_Auf': (-0.24, 0)}


def schwimmt(masse, px, titel='', koerper=(84, 40), fuell=HOLZ, **mehr):
    """Körper im Gleichgewicht, nur F_G und F_A."""
    return plan(masse, (0, 0), {'F_G': (0, -masse * G), 'F_Auf': (0, masse * G)}, px, titel, koerper=koerper, boden=False, fuell=fuell, orte=NEBEN, links=('F_Auf',), **mehr)


def haengt(masse, auftrieb, px, titel='', koerper=(44, 36), fuell=BETON):
    """Körper an einem Seil, F_A und F_S tragen F_G."""
    return plan(masse, (0, 0), {'F_G': (0, -masse * G), 'F_S': (0, masse * G - auftrieb), 'F_Auf': (0, auftrieb)}, px, titel, koerper=koerper, boden=False, fuell=fuell,
                orte={'F_Auf': (-0.55, 0)}, links=('F_Auf',))


# ── Anwendung und Zusatz: Ausgangsfiguren ─────────────────────────────────────────────────────────
def f_infusion():
    haut = '#e8b998'
    s = boden(-14, 292) + recht(70, -62, 206, 12, '#fff', TINTE, 4) + recht(66, -50, 214, 7, METALL, TINTE, 1, 1.4) + recht(74, -43, 6, 42, METALL, TINTE, 0, 1.2) + recht(266, -43, 6, 42, METALL, TINTE, 0, 1.2)
    s += recht(236, -74, 38, 13, '#fff', TINTE, 6) + kreis(246, -84, 12, haut) + pfad('M84 -62 Q84 -80 104 -80 H214 Q230 -80 230 -62 Z', TINTE, 1.8, '#9fc3bd')
    s += zug([(216, -78), (176, -82), (146, -80)], TINTE, 11) + zug([(216, -78), (176, -82), (146, -80)], haut, 8)
    s += recht(28, -236, 5, 232, METALL, TINTE, 1, 1.2) + recht(8, -6, 45, 5, GRAU, TINTE, 2, 1.2) + pfad('M30 -234 H60 V-226', TINTE, 2.6)
    s += recht(44, -226, 32, 48, '#fff', TINTE, 6) + recht(45.2, -212, 29.6, 32.8, NASS, 'none', 4, 0) + linie(45, -212, 75, -212, NASSRAND, 2) + recht(57, -178, 6, 14, '#fff', TINTE, 1, 1.2)
    s += pfad('M60 -164 C60 -110 74 -96 110 -100 S150 -96 158 -86', NASSRAND, 2.4) + hilfslinie(78, -212, 206, -212) + hilfslinie(160, -86, 206, -86)
    s += mass_rechts(200, -212, -86, '') + zeichen(210, -146, 'h') + zeiger(50, -200, 18, -214, 'Beutel', 'end') + text(196, -20, 'Bett', gr=13)
    return svg(s, -36, -244, 296, 14, 'Ein Infusionsbeutel hängt an einem Ständer neben einem Bett. Ein Schlauch führt zum Arm der liegenden Person. Der Flüssigkeitsspiegel im Beutel liegt um h höher als die Einstichstelle.')


def f_board():
    k, d = 62, 15
    tief = d * 0.318
    s = nass(-30, 0, 290, 62) + pfad(f'M14 {z(tief - d)} H196 Q214 {z(tief - d)} 218 {z(tief - d - 5)} Q214 {z(tief)} 190 {z(tief)} H18 Q4 {z(tief)} 4 {z(tief - d * 0.6)} Q5 {z(tief - d)} 14 {z(tief - d)} Z', TINTE, 2, '#f0b45a')
    s += pfad(f'M30 {z(tief)} L24 {z(tief + 13)} L40 {z(tief)}', TINTE, 1.6, GRAU)
    s += steht(104, tief - d - 1, 1.75 * k) + linie(118, -110, 140, 20, '#54381f', 3.4) + f'<ellipse cx="142" cy="30" rx="6" ry="13" fill="#54381f" transform="rotate(-9 142 30)"/>'
    s += zeiger(180, tief - d + 5, 206, -34, 'Board', 'middle') + text(-22, 48, 'Seewasser', 'start', '#1f5fa8', 13)
    return svg(s, -34, -128, 264, 66, 'Eine Person steht auf einem aufblasbaren Paddelboard, das auf einem See schwimmt. Ein Teil des Boards ist im Wasser.')


def f_schleuse():
    k = 33
    o, u = 4.2 * k, 1.5 * k
    s = nass(-20, -o, 150, o) + nass(144, -u, 140, u) + recht(-20, 0, 304, 12, BETON, TINTE, 0, 1.6) + recht(130, -4.9 * k, 14, 4.9 * k, '#6b4a33', TINTE, 1)
    s += mass_senkrecht(74, -o, 0, '4.2 m') + mass_rechts(190, -u, 0, '1.5 m') + zeiger(137, -4.6 * k, 160, -4.6 * k, 'Tor') + text(58, 30, 'tiefere Seite', gr=13) + text(214, 30, 'flachere Seite', gr=13)
    return svg(s, -14, -5.1 * k, 276, 38, 'Schleusentor von der Seite: links steht das Wasser 4.2 Meter hoch, rechts 1.5 Meter.')


def f_roller():
    s = nass(-60, 0, 300, 208) + flaeche([(-60, 208), (-60, 194), (240, 194), (240, 208)], '#cdb98f')
    # Roller, Räder auf dem Grund
    s += zug([(40, 183), (58, 176), (92, 176), (106, 150)], TINTE, 7) + zug([(108, 183), (98, 142)], TINTE, 4) + zug([(90, 140), (104, 137)], TINTE, 4)
    s += pfad('M26 176 Q28 156 50 156 H74 V172 Q74 178 66 178 H40 Q34 170 26 176 Z', TINTE, 1.8, '#4f8a6b') + recht(36, 148, 42, 8, TINTE, TINTE, 4) + pfad('M96 148 L108 146 L114 170 L98 174 Z', TINTE, 1.8, '#4f8a6b')
    s += ''.join(kreis(x, 184, 10, '#2b2b2b') + kreis(x, 184, 3.6, METALL) for x in (38, 110))
    # Hebesack mit Luft
    s += pfad('M50 104 C34 90 30 58 68 52 C106 58 102 90 86 104 Z', TINTE, 2, '#f0a03c') + flaeche([(44, 95), (92, 95), (86, 104), (50, 104)], NASS) + pfad('M50 104 C46 100 44 98 43 94 M86 104 C90 100 92 98 93 94', TINTE, 2) + linie(44, 95, 92, 95, NASSRAND, 1.6)
    s += linie(50, 104, 56, 148, TINTE, 1.4) + linie(86, 104, 60, 148, TINTE, 1.4) + text(68, 80, 'Luft', gr=13)
    s += hilfslinie(94, 95, 160, 95) + mass_rechts(152, 0, 95, '12 m') + zeiger(40, 72, 14, 62, 'Hebesack', 'end') + zeiger(70, 164, 146, 152, 'Motorroller') + text(-52, 24, 'See', 'start', '#1f5fa8', 13)
    return svg(s, -64, -10, 244, 212, 'Ein Motorroller steht auf dem Seegrund. An ihm ist ein Hebesack befestigt, der unten offen und mit Luft gefüllt ist. Er befindet sich 12 Meter unter der Oberfläche. Nicht massstäblich.')


def f_wetterballon():
    k = 46
    r = (3 * 1.8 / (4 * math.pi)) ** (1 / 3) * k
    s = boden(-70, 130) + steht(-30, 0, 1.7 * k) + kreis(40, -150, r, '#f6f1e2') + flaeche([(36, -150 + r + 5), (44, -150 + r + 5), (40, -150 + r - 1)], '#f6f1e2', TINTE, 1.4)
    s += linie(40, -150 + r + 5, 40, -58, TINTE, 1.4) + recht(31, -58, 18, 14, '#fff', TINTE, 2) + text(40, -146, 'Helium', gr=13) + zeiger(48, -51, 68, -51, 'Sonde') + text(82, -176, 'Luft', 'start', gr=13)
    return svg(s, -74, -192, 134, 14, 'Ein mit Helium gefüllter Ballon steigt vom Boden auf. An einer Schnur trägt er eine Messsonde.')


def f_spuelkasten():
    s = nass(1.5, 40, 287, 68.5) + pfad('M-80 -56 H55 Q66 -56 66 -45 V-14', TINTE, 14) + pfad('M-80 -56 H55 Q66 -56 66 -45 V-12', NASS, 10)
    s += zug([(0, -63), (0, -84)], TINTE, 3) + zug([(0, -49), (0, 110), (290, 110), (290, -84)], TINTE, 3)
    s += flaeche([(59, -14), (73, -14), (69, -7), (63, -7)], METALL, TINTE, 1.4) + recht(59, -7, 14, 4, TINTE, TINTE, 1, 0.5)
    s += recht(1.5, -13, 6, 26, GRAU, TINTE, 1, 1.4) + recht(7.5, -6, 46, 12, GRAU, TINTE, 2, 1.4) + recht(42, -3, 188, 6, METALL, TINTE, 2, 1.4) + kreis(46, 0, 4, TINTE)
    s += recht(223, 3, 6, 11, METALL, TINTE, 0, 1.2) + recht(176, 14, 100, 50, '#f0a03c', TINTE, 4) + text(226, 34, 'Schwimmer', gr=13) + linie(1.5, 40, 176, 40, NASSRAND, 2) + linie(276, 40, 288, 40, NASSRAND, 2)
    s += hilfslinie(46, 8, 46, 92) + hilfslinie(66, 4, 66, 24) + hilfslinie(226, 64, 226, 92) + mass(46, 226, 84, '') + text(130, 78, '18 cm') + mass(46, 66, 18, '') + text(74, 23, '2.0 cm', 'start')
    s += zeiger(69, -20, 98, -34, 'Düse') + text(-52, -72, 'Leitung', 'start', gr=13) + text(150, -10, 'Hebel', gr=13) + text(130, 101, 'Wasser', 'middle', '#1f5fa8', 13)
    return svg(s, -56, -92, 296, 114, 'Spülkasten im Schnitt: Aus einer Düse drückt Wasser nach unten auf eine Dichtung am Hebel, 2.0 Zentimeter neben dem Drehpunkt. Am Ende des Hebels, 18 Zentimeter neben dem Drehpunkt, sitzt ein Schwimmer, der ins Wasser taucht.')


def f_schichten():
    H, q = 92, 105 / 155
    s = recht(1.5, -170, 177, 170, NASS, 'none', 0, 0) + recht(1.5, -170, 177, 88, OEL, 'none', 0, 0) + linie(1.5, -170, 178.5, -170, OELRAND, 2)
    s += linie(1.5, -82, 178.5, -82, OELRAND, 1.6) + recht(54, -82 - H * (1 - q), 70, H, '#e9e4da', TINTE, 1) + zug([(0, -190), (0, 0), (180, 0), (180, -190)], TINTE, 3)
    u = -82 + H * q
    s += zeichen(22, -140, 'ρ', '1') + zeichen(22, -20, 'ρ', '2') + zeichen(80, -62, 'ρ', 'K')
    s += hilfslinie(124, -82 - H * (1 - q), 246, -82 - H * (1 - q)) + hilfslinie(124, u, 246, u) + hilfslinie(180, -82, 212, -82) + mass_rechts(204, -82, u, '') + zeichen(213, (u - 82) / 2 + 5, 'x') + mass_rechts(238, -82 - H * (1 - q), u, '') + zeichen(248, -82 + H * (q - 0.5) + 5, 'H')
    return svg(s, -6, -196, 268, 8, 'Ein Quader der Höhe H schwebt an der Grenze zwischen zwei Flüssigkeiten. Die obere hat die Dichte rho eins, die untere rho zwei. Der Teil x seiner Höhe liegt in der unteren Flüssigkeit.')


def f_kahn():
    s = nass(0, 0, 250, 52) + recht(-34, 52, 318, 12, BETON, TINTE, 0, 1.6) + recht(-34, -22, 22, 74, BETON, TINTE, 0, 1.6) + recht(262, -22, 22, 74, BETON, TINTE, 0, 1.6) + recht(-12, -16, 12, 68, '#6b4a33', TINTE, 1) + recht(250, -16, 12, 68, '#6b4a33', TINTE, 1)
    s += flaeche([(48, -20), (54, 14), (200, 14), (208, -20)], '#fff')
    s += flaeche([(24, -20), (34, 24), (206, 24), (216, -20), (208, -20), (200, 14), (54, 14), (48, -20)], '#8fa3b5', TINTE, 2)
    s += recht(26, -52, 24, 32, '#fff', TINTE, 2) + recht(31, -46, 14, 10, '#bcd6e6', TINTE, 1, 1.2)
    steine = [(62 + 12.6 * i, 7, 6.6) for i in range(11)] + [(68 + 12.6 * i, -4, 6.6) for i in range(10)] + [(75 + 12.6 * i, -15, 6.4) for i in range(9)] + [(88 + 12.6 * i, -25, 6) for i in range(7)]
    s += ''.join(kreis(x, y, r, '#a9a59c', GRAU, 1) for x, y, r in steine) + zeiger(170, -22, 190, -42, 'Steine') + zeiger(-6, -10, -2, -40, 'Tor', 'middle') + text(120, 44, 'Schleusenkammer', farbe='#1f5fa8', gr=13)
    return svg(s, -38, -58, 288, 68, 'Längsschnitt durch eine Schleusenkammer, beide Tore sind geschlossen. Darin schwimmt ein Kahn, der mit Steinen beladen ist.')


def f_eis():
    s = becken(200, 122, 96) + flaeche([(56, -106), (140, -106), (144, -98), (144, -18), (138, -10), (60, -10), (54, -16)], '#f4fafd', NASSRAND, 1.8) + linie(1.5, -96, 54, -96, NASSRAND, 2) + linie(144, -96, 198.5, -96, NASSRAND, 2)
    s += text(99, -52, 'Eis') + linie(-14, 2, 214, 2, GRAU, 2)
    return svg(s, -18, -130, 218, 8, 'Ein Eisblock schwimmt in einem Becken. Nur ein kleiner Teil ragt aus dem Wasser.')


# ── Aufgaben ──────────────────────────────────────────────────────────────────────────────────────
AUFGABEN = [

 # ══ A Druck zwischen Festkörpern: Kern ══════════════════════════════════════════════════════════
 dict(id='ak1', abschnitt='A', kompetenz='4.5-1, 4.5-2', stufe='kern', titel='Aussagen zum Druck', lernen='druck',
  auftrag=r'Richtig oder falsch? Begründe oder nenne ein Gegenbeispiel.', teile=[
  w(r'Eine Person steht zuerst auf beiden Füssen, dann auf einem. Die Kraft auf den Boden wird dabei doppelt so gross.', RF, 'Falsch',
    r'<p>Die Kraft auf den Boden ist in beiden Fällen die Gewichtskraft der Person. Halbiert hat sich die Fläche, darum verdoppelt sich der <em>Druck</em>.</p>', "urteil(vielfach(700*N, 700*N) == 'doppelt so gross')"),
  w(r'Eine schwere Kiste drückt immer mit einem grösseren Druck auf den Boden als eine leichte.', RF, 'Falsch',
    r'<p>Es kommt auch auf die Fläche an. Beispiel: \(600\;\text{N}\) auf \(0.60\;\text{m}^2\) geben \(1000\;\text{Pa}\), aber \(200\;\text{N}\) auf \(0.050\;\text{m}^2\) geben \(4000\;\text{Pa}\).</p>', 'urteil(600*N/(0.60*m**2) > 200*N/(0.050*m**2))'),
  w(r'\(1\;\text{N/cm}^2\) ist ein grösserer Druck als \(1\;\text{N/m}^2\).', RF, 'Richtig',
    r'<p>Dieselbe Kraft wirkt auf eine kleinere Fläche. Ein Quadratmeter hat \(10\,000\) Quadratzentimeter, also:</p>\[ 1\;\text{N/cm}^2 = 10\,000\;\text{N/m}^2 \]', 'urteil(1*N/cm**2 > 1*N/m**2)'),
  w(r'Werden Kraft und Fläche beide verdoppelt, bleibt der Druck gleich.', RF, 'Richtig',
    r'<p>Druck ist Kraft durch Fläche. Der Faktor 2 steht im Zähler und im Nenner und kürzt sich weg.</p>', "urteil(vergleich(2*300*N/(2*m**2), 300*N/m**2) == 'gleich gross')"),
 ]),

 dict(id='ak2', abschnitt='A', kompetenz='4.5-1', stufe='kern', titel='Druckangaben', lernen='druck',
  auftrag=r'Rechne die Angaben um.', teile=[
  t(r'Eine Espressomaschine presst das Wasser mit \(9.0\;\text{bar}\) durch das Pulver. Gib den Druck in kPa und in N/cm² an.', r'\(900\;\text{kPa}\), \(90\;\text{N/cm}^2\)',
    r'<p><strong>Ansatz:</strong> \(1\;\text{bar} = 100\,000\;\text{Pa}\) und \(1\;\text{Pa} = 1\;\text{N/m}^2\).</p>\[ 9.0\;\text{bar} = 900\,000\;\text{Pa} \]\[ 900\,000\;\text{Pa} = 900\;\text{kPa} \]<p>Mit \(1\;\text{m}^2 = 10\,000\;\text{cm}^2\):</p>'
    r'\[ \frac{900\,000\;\text{N}}{10\,000\;\text{cm}^2} = 90\;\text{N/cm}^2 \]<p>Merke: \(1\;\text{bar} = 10\;\text{N/cm}^2\).</p>', '(9.0*bar, 9.0*bar)'),
  t(r'In Bern misst eine Wetterstation \(952\;\text{hPa}\). Gib den Luftdruck in Pa und in bar an.', r'\(95\,200\;\text{Pa}\), \(0.952\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Hekto heisst hundert, \(1\;\text{hPa} = 100\;\text{Pa}\).</p>\[ 952 \cdot 100\;\text{Pa} = 95\,200\;\text{Pa} \]<p>\(1\;\text{bar}\) sind \(1000\;\text{hPa}\):</p>\[ \frac{952}{1000}\;\text{bar} = 0.952\;\text{bar} \]', '(952*hPa, 952*hPa)'),
  t(r'Ein Beton hält einem Druck von \(30\;\text{N/mm}^2\) stand. Wie viel ist das in MPa und in bar?', r'\(30\;\text{MPa}\), \(300\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Ein Quadratmeter hat \(10^{6}\) Quadratmillimeter.</p>\[ 30\;\text{N/mm}^2 = 30 \cdot 10^{6}\;\text{N/m}^2 \]\[ 30 \cdot 10^{6}\;\text{Pa} = 30\;\text{MPa} \]\[ 30 \cdot 10^{6}\;\text{Pa} = 300\;\text{bar} \]<p>Merke: \(1\;\text{N/mm}^2 = 1\;\text{MPa}\).</p>', '(30*N/mm**2, 30*N/mm**2)'),
  w(r'Welcher Druck ist der grösste?', ('0.50 bar', '45 kPa', '480 hPa', '5.2 N/cm²'), '5.2 N/cm²',
    r'<p><strong>Ansatz:</strong> alles in dieselbe Einheit umrechnen, hier in kPa.</p>\[ 0.50\;\text{bar} = 50\;\text{kPa} \]\[ 480\;\text{hPa} = 48\;\text{kPa} \]\[ 5.2\;\text{N/cm}^2 = 52\;\text{kPa} \]<p>Der vierte Wert steht schon in kPa: \(45\;\text{kPa}\) ist der kleinste.</p>',
    "max((0.50*bar).v, (45*kPa).v, (480*hPa).v, (5.2*N/cm**2).v) == (5.2*N/cm**2).v and '5.2 N/cm²'"),
 ]),

 dict(id='ak3', abschnitt='A', kompetenz='4.5-2, 4.5-1', stufe='kern', titel='Vier Stapel', lernen='druck', figur=f_wuerfel(),
  auftrag=r'Alle Würfel sind massiv und aus demselben Holz. B, C und D werden mit A verglichen. Wie gross ist der Druck auf den Boden im Vergleich zu A?', teile=[
  w(r'Stapel B', FAKTOR[2:], 'doppelt so gross', r'<p>Die Gewichtskraft ist doppelt so gross, die Auflagefläche gleich. Also ist der Druck doppelt so gross.</p>', 'vielfach(block(0.1, hoch=2), block(0.1))'),
  w(r'Anordnung D', FAKTOR[2:], 'gleich gross', r'<p>Die Gewichtskraft ist doppelt so gross, die Auflagefläche aber auch. Der Druck bleibt gleich.</p>', 'vielfach(block(0.1, breit=2), block(0.1))'),
  w(r'Würfel C', FAKTOR[2:], 'doppelt so gross',
    r'<p>Bei doppelter Kante ist das Volumen \(2^3 = 8\)-mal so gross, also auch die Gewichtskraft. Die Auflagefläche ist \(2^2 = 4\)-mal so gross.</p>\[ \frac{8}{4} = 2 \]<p>Der Druck ist doppelt so gross. In A, B, C und D hängt er nur davon ab, wie hoch das Holz steht.</p>', 'vielfach(block(0.2), block(0.1))'),
 ]),

 dict(id='ak4', abschnitt='A', kompetenz='4.5-2', stufe='kern', titel='Pianino auf Rollen', lernen='bagger', figur=f_pianino(),
  auftrag=r'Ein Pianino (\(240\;\text{kg}\)) steht auf vier Rollen, die alle gleich viel tragen. Jede Rolle berührt den Boden auf \(0.80\;\text{cm}^2\).',
  werte=dict(m='240*kg', F_G='240*kg*g'), teile=[
  t(r'Wie gross ist der Druck unter den Rollen?', r'\(p \approx 7.36\;\text{MPa}\)',
    r'<p><strong>Ansatz:</strong> Die Gewichtskraft verteilt sich auf vier Flächen.</p>\[ p = \frac{F}{A} \]\[ F = m \cdot g \]\[ F = 240\;\text{kg} \cdot 9.81\;\text{m/s}^2 = 2354.4\;\text{N} \]\[ A = 4 \cdot 0.80\;\text{cm}^2 = 3.2\;\text{cm}^2 \]<p>In Quadratmetern, mit \(1\;\text{cm}^2 = 10^{-4}\;\text{m}^2\):</p>\[ A = 3.2 \cdot 10^{-4}\;\text{m}^2 \]'
    r'\[ p = \frac{2354.4\;\text{N}}{3.2 \cdot 10^{-4}\;\text{m}^2} \approx 7.36 \cdot 10^{6}\;\text{Pa} \]<p>Das sind rund \(74\;\text{bar}\).</p>', '240*kg*g/4/(0.80*cm**2)', werte=dict(F='240*kg*g', A='3.2*cm**2', p='60*kg*g/(0.80*cm**2)')),
  t(r'Unter jede Rolle kommt ein runder, steifer Untersetzer mit \(9.0\;\text{cm}\) Durchmesser. Wie gross ist der Druck auf den Boden jetzt? Die Masse der Untersetzer ist vernachlässigbar.', r'\(p \approx 92.5\;\text{kPa}\)',
    r'<p><strong>Ansatz:</strong> gleiche Kraft, neue Fläche. Der Radius ist die Hälfte des Durchmessers, \(r = 4.5\;\text{cm}\).</p>\[ A = 4 \cdot \pi \cdot r^2 \]\[ A = 4 \cdot \pi \cdot (0.045\;\text{m})^2 \approx 0.02545\;\text{m}^2 \]\[ p = \frac{F}{A} \]\[ p = \frac{2354.4\;\text{N}}{0.02545\;\text{m}^2} \approx 92.5\;\text{kPa} \]'
    r'<p>Der Druck ist rund achtzigmal kleiner als ohne Untersetzer.</p>', '240*kg*g/(4*kreisflaeche(9.0*cm))', werte=dict(F='240*kg*g', r='4.5*cm', A='4*pi*(4.5*cm)**2', p='240*kg*g/(4*pi*(4.5*cm)**2)')),
  t(r'Ein weicher Bodenbelag bekommt oberhalb von \(40\;\text{N/cm}^2\) bleibende Dellen. Welche Fläche muss ein Untersetzer mindestens haben?', r'\(A \approx 14.7\;\text{cm}^2\)',
    r'<p><strong>Ansatz:</strong> Druckformel nach der Fläche umgestellt, für eine einzige Rolle.</p>\[ F = \frac{m \cdot g}{4} = 588.6\;\text{N} \]\[ A = \frac{F}{p} \]\[ A = \frac{588.6\;\text{N}}{40\;\text{N/cm}^2} \approx 14.7\;\text{cm}^2 \]'
    r'<p>Weil der Druck in \(\text{N/cm}^2\) gegeben ist, kommt die Fläche direkt in \(\text{cm}^2\) heraus. Die Untersetzer aus b) mit rund \(64\;\text{cm}^2\) genügen gut.</p>', '240*kg/4*g/(40*N/cm**2)', werte=dict(F='60*kg*g', p='40*N/cm**2', A='60*kg*g/(40*N/cm**2)')),
 ]),

 dict(id='ak5', abschnitt='A', kompetenz='4.5-2, 4.5-1', stufe='kern', titel='Rad aufpumpen', lernen='druck', figur=f_pumpe(),
  auftrag=r'Eine Standpumpe hat einen Kolben mit \(2.6\;\text{cm}\) Durchmesser. Der Überdruck ist der Druck, um den die Luft in Pumpe und Reifen stärker drückt als die Luft draussen. Die Reibung ist vernachlässigbar.', teile=[
  t(r'Mit welcher Kraft muss man auf den Kolben drücken, wenn der Überdruck \(6.0\;\text{bar}\) erreicht hat?', r'\(F \approx 319\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Druckformel nach der Kraft umgestellt.</p>\[ F = p \cdot A = p \cdot \pi \cdot r^2 \]<p>Mit \(r = 1.3\;\text{cm} = 0.013\;\text{m}\) und \(6.0\;\text{bar} = 600\,000\;\text{Pa}\):</p>\[ A = \pi \cdot (0.013\;\text{m})^2 \approx 5.309 \cdot 10^{-4}\;\text{m}^2 \]\[ F = 600\,000\;\text{Pa} \cdot 5.309 \cdot 10^{-4}\;\text{m}^2 \]\[ F \approx 319\;\text{N} \]'
    r'<p>So viel wie die Gewichtskraft von gut \(32\;\text{kg}\). Der Luftdruck draussen drückt von oben mit auf den Kolben, darum zählt nur der Überdruck.</p>', '6.0*bar*kreisflaeche(2.6*cm)', werte=dict(p='6.0*bar', r='1.3*cm', A='pi*(1.3*cm)**2', F='6*bar*pi*(1.3*cm)**2')),
  w(r'Eine andere Pumpe hat einen halb so grossen Kolbendurchmesser. Wie gross ist die nötige Kraft beim gleichen Druck?', FAKTOR[:5], 'ein Viertel so gross',
    r'<p>Bei halbem Durchmesser ist die Fläche ein Viertel so gross, denn der Radius steht im Quadrat: \((0.5)^2 = 0.25\). Also genügt ein Viertel der Kraft. Dafür kommt mit jedem Hub weniger Luft in den Reifen.</p>', 'vielfach(kreisflaeche(1.3*cm), kreisflaeche(2.6*cm))'),
  t(r'Ein Rad des Anhängers trägt \(28\;\text{kg}\). Sein Reifen berührt den Boden auf einer Fläche von \(12\;\text{cm}^2\). Wie gross ist der Überdruck im Reifen? Die Steifigkeit des Reifens ist vernachlässigbar.', r'\(p \approx 2.29\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Der Überdruck im Reifen trägt auf der Berührfläche die Last.</p>\[ F = m \cdot g \]\[ F = 28\;\text{kg} \cdot 9.81\;\text{m/s}^2 = 274.68\;\text{N} \]\[ p = \frac{F}{A} \]<p>Mit \(12\;\text{cm}^2 = 0.0012\;\text{m}^2\):</p>\[ p = \frac{274.68\;\text{N}}{0.0012\;\text{m}^2} = 228\,900\;\text{Pa} \]\[ p \approx 2.29\;\text{bar} \]'
    r'<p>Verliert der Reifen Luft, sinkt der Druck. Die Fläche muss dann grösser werden, der Reifen wird unten flacher.</p>', '28*kg*g/(12*cm**2)', werte=dict(m='28*kg', p='28*kg*g/(12*cm**2)', F='28*kg*g', A='12*cm**2')),
 ]),

 # ══ A: Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='av1', abschnitt='A', kompetenz='4.5-2', stufe='vertiefung', titel='Gartenmauer', lernen='bagger', figur=f_mauer(),
  auftrag=r'Eine freistehende Mauer ist \(2.60\;\text{m}\) hoch und \(15\;\text{cm}\) dick. Ihre Steine haben eine Dichte von \(1800\;\text{kg/m}^3\). Das Bild zeigt den Querschnitt, nicht massstäblich.',
  beleg=r'Dichte von Normalbeton: Richtwert; Dichte der Steine frei gewählt', teile=[
  t(r'Wie gross ist der Druck unter der Mauer? Zeige, dass man ihre Länge nicht kennen muss.', r'\(p \approx 45.9\;\text{kPa}\); die Länge kürzt sich weg.',
    r'<p><strong>Ansatz:</strong> Druck gleich Gewichtskraft durch Auflagefläche, mit der Länge \(l\) und der Dicke \(d\).</p>\[ p = \frac{F_G}{A} = \frac{\rho \cdot l \cdot d \cdot h \cdot g}{l \cdot d} \]<p>Länge und Dicke kürzen sich weg:</p>\[ p = \rho \cdot g \cdot h \]\[ p = 1800\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 2.60\;\text{m} \]\[ p \approx 45.9\;\text{kPa} \]'
    r'<p>Dieselbe Formel gibt den Schweredruck in einer Flüssigkeit. In der Mauer wirkt dieser Druck aber nur nach unten, in einer Flüssigkeit nach allen Seiten.</p>',
    'saeule(1800*kg/m**3, 2.60*m)', werte=dict(rho='1800*kg/m**3', h='2.60*m', d='15*cm', l='7*m + 0*m', A='(7*m)*(15*cm)', F_G='1800*kg/m**3*(7*15*2.6*m*cm*m)*g', p='1800*kg/m**3*g*2.60*m')),
  t(r'Der Boden trägt höchstens \(30\;\text{kPa}\). Die Mauer steht darum auf einem \(50\;\text{cm}\) hohen Fundament aus Beton (\(2400\;\text{kg/m}^3\)). Wie breit muss es mindestens sein?', r'\(b \approx 37.8\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Den Boden belasten Mauer und Fundament zusammen. Druck durch das Fundament allein:</p>\[ p_F = 2400\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 0.50\;\text{m} \]\[ p_F = 11\,772\;\text{Pa} \]<p>Für die Mauer bleiben:</p>\[ p_M = 30\,000\;\text{Pa} - 11\,772\;\text{Pa} = 18\,228\;\text{Pa} \]'
    r'<p>Die Kraft der Mauer ist unten an der Mauer und unter dem Fundament gleich gross:</p>\[ p \cdot d = p_M \cdot b \]\[ b = \frac{p \cdot d}{p_M} \]\[ b = \frac{45\,911\;\text{Pa} \cdot 0.15\;\text{m}}{18\,228\;\text{Pa}} \approx 0.378\;\text{m} \]'
    r'<p>Gebaut würde es breiter: Bei Wind verteilt sich die Kraft nicht mehr gleichmässig.</p>', '(1800*kg/m**3*2.60*m*15*cm*g)/(30*kPa - saeule(2400*kg/m**3, 50*cm))',
    werte=dict(p='1800*kg/m**3*g*2.60*m', d='15*cm', p_F='2400*kg/m**3*g*0.5*m', p_M='30*kPa - 2400*kg/m**3*g*0.5*m', b='1800*kg/m**3*g*2.60*m*15*cm/(30*kPa - 2400*kg/m**3*g*0.5*m)')),
 ]),

 # ══ B Schweredruck und Luftdruck: Kern ══════════════════════════════════════════════════════════
 dict(id='bk1', abschnitt='B', kompetenz='4.5-3', stufe='kern', titel='Drei Stellen im Wasser', lernen='schwere', figur=f_kanal(),
  auftrag=r'Ein offener Behälter ist unten mit einer geschlossenen Kammer verbunden, die ganz mit Wasser gefüllt ist. Vergleiche den Druck an den Stellen A, B und C.', teile=[
  w(r'Der Druck bei B ist im Vergleich zu A …', GROSS, 'gleich gross',
    r'<p>A und B liegen gleich tief unter dem offenen Wasserspiegel und in derselben, zusammenhängenden Flüssigkeit. Dass über B nur wenig Wasser und dann eine Decke ist, spielt keine Rolle: Die Decke drückt gerade so stark auf das Wasser, wie das fehlende Wasser drücken würde.</p>', 'vergleich(saeule(WASSER, 84*cm), saeule(WASSER, 84*cm))'),
  w(r'Der Druck bei C ist im Vergleich zu B …', GROSS, 'grösser', r'<p>C liegt tiefer unter dem Wasserspiegel als B.</p>', 'vergleich(saeule(WASSER, 126*cm), saeule(WASSER, 84*cm))'),
  w(r'Der Luftdruck steigt um \(10\;\text{hPa}\). Der Druck bei C …', ('steigt um mehr als 10 hPa', 'steigt um 10 hPa', 'bleibt gleich'), 'steigt um 10 hPa',
    r'<p>Der Gesamtdruck ist \(p = p_0 + p_S\). Der Luftdruck \(p_0\) drückt auf den offenen Spiegel und kommt an jeder Stelle im Wasser dazu, auch in der geschlossenen Kammer. Der Schweredruck \(p_S\) ändert sich nicht.</p>',
    "vergleich((960*hPa + saeule(WASSER, 126*cm)) - (950*hPa + saeule(WASSER, 126*cm)), 10*hPa, ('steigt um mehr als 10 hPa', 'steigt um 10 hPa', 'bleibt gleich'))", werte=dict(p='96*kPa + 1*kPa', p_0='96*kPa + 0*Pa', p_S='1*kPa + 0*Pa')),
 ]),

 dict(id='bk2', abschnitt='B', kompetenz='4.5-3', stufe='kern', titel='Regenwassertank', lernen='schwere', figur=f_zisterne(),
  auftrag=r'In einem Regenwassertank liegt eine Sonde am Boden. Sie misst den Schweredruck des Wassers, daraus berechnet die Anzeige den Füllstand \(h\).', werte=dict(rho='WASSER'), teile=[
  t(r'Welchen Druck misst die Sonde bei \(h = 1.80\;\text{m}\)?', r'\(p_S \approx 17.7\;\text{kPa}\)',
    r'<p><strong>Ansatz:</strong> hydrostatische Grundgleichung.</p>\[ p_S = \rho \cdot g \cdot h \]\[ p_S = 1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 1.80\;\text{m} \]\[ p_S = 17\,658\;\text{Pa} \approx 17.7\;\text{kPa} \]', 'saeule(WASSER, 1.80*m)', werte=dict(h='1.80*m', p_S='1000*kg/m**3*g*1.80*m')),
  t(r'Nach einem Gewitter misst sie \(23.5\;\text{kPa}\). Wie hoch steht das Wasser?', r'\(h \approx 2.40\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> dieselbe Gleichung, nach der Höhe umgestellt.</p>\[ h = \frac{p_S}{\rho \cdot g} \]\[ h = \frac{23\,500\;\text{Pa}}{1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2} \approx 2.40\;\text{m} \]<p>Wie breit der Tank ist, muss die Anzeige nicht wissen.</p>', 'tiefe(23.5*kPa, WASSER)', werte=dict(p_S='23.5*kPa', h='23.5*kPa/(1000*kg/m**3*g)')),
  t(r'Der Luftdruck beträgt \(955\;\text{hPa}\). Wie gross ist der Gesamtdruck am Boden nach dem Gewitter?', r'\(p = 119\;\text{kPa}\)',
    r'<p><strong>Ansatz:</strong> Auf dem Wasser lastet die Luft.</p>\[ p = p_0 + p_S \]<p>Mit \(955\;\text{hPa} = 95.5\;\text{kPa}\):</p>\[ p = 95.5\;\text{kPa} + 23.5\;\text{kPa} = 119\;\text{kPa} \]'
    r'<p>Der grösste Teil davon ist der Luftdruck. Die Sonde muss ihn abziehen, sonst zeigt sie einen viel zu hohen Füllstand an.</p>', '955*hPa + 23.5*kPa', werte=dict(p_0='955*hPa', p_S='23.5*kPa', p='119*kPa')),
 ]),

 dict(id='bk3', abschnitt='B', kompetenz='4.5-3', stufe='kern', titel='Druck in einem Bergsee', lernen='schwere', figur=f_bergsee(),
  auftrag=r'Das Diagramm zeigt den Gesamtdruck \(p\) in einem Bergsee in Abhängigkeit von der Tiefe \(h\).', werte=dict(rho='WASSER'), teile=[
  t(r'Wie gross ist der Luftdruck am See?', r'\(p_0 = 80\;\text{kPa}\)',
    r'<p><strong>Ansatz:</strong> Bei \(h = 0\) ist der Schweredruck null, es bleibt der Luftdruck.</p><p>Die Linie beginnt bei \(80\;\text{kPa} = 800\;\text{hPa}\).</p>', '80*kPa', werte=dict(p_0='80*kPa', h='0*m'), platz=12),
  t(r'Zeichne die Linie ein, die nur den Schweredruck zeigt. Welchen Wert hat sie bei \(h = 8\;\text{m}\)?', r'\(p_S \approx 78.5\;\text{kPa}\)',
    r'<p><strong>Ansatz:</strong> Ohne Luftdruck beginnt die Linie im Ursprung. Sie ist gleich steil wie die gegebene, also um \(80\;\text{kPa}\) nach unten verschoben.</p>\[ p_S = \rho \cdot g \cdot h \]\[ p_S = 1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 8\;\text{m} \]\[ p_S \approx 78.5\;\text{kPa} \]',
    'saeule(WASSER, 8*m)', werte=dict(h='8*m', p_S='1000*kg/m**3*g*8*m'), figur_loesung=f_bergsee(True)),
  t(r'Lies ab, in welcher Tiefe der Gesamtdruck \(140\;\text{kPa}\) beträgt, und prüfe mit einer Rechnung.', r'\(h \approx 6.12\;\text{m}\)',
    r'<p>Abgelesen: rund \(6\;\text{m}\), der Punkt c) auf der blauen Linie im Diagramm von b).</p><p><strong>Ansatz:</strong> Gesamtdruck, nach der Tiefe umgestellt.</p>\[ p = p_0 + \rho \cdot g \cdot h \]\[ h = \frac{p - p_0}{\rho \cdot g} \]\[ h = \frac{140\,000\;\text{Pa} - 80\,000\;\text{Pa}}{1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2} \]\[ h \approx 6.12\;\text{m} \]',
    'tiefe(140*kPa - 80*kPa, WASSER)', werte=dict(p='140*kPa', p_0='80*kPa', h='60*kPa/(1000*kg/m**3*g)')),
  w(r'Ein Salzsee liegt gleich hoch über Meer, sein Wasser ist dichter. Seine Linie …', LINIEN, 'beginnt gleich hoch, steiler',
    r'<p>Der Luftdruck ist gleich, darum beginnt die Linie am selben Punkt. Die Steigung ist \(\rho \cdot g\): Mit der grösseren Dichte nimmt der Druck pro Meter stärker zu.</p>', 'linie_neu(80, 1100)'),
 ]),

 dict(id='bk4', abschnitt='B', kompetenz='4.5-3', stufe='kern', titel='Drei Gefässe', lernen='paradoxon', figur=f_gefaesse(),
  auftrag=r'Die drei runden Gefässe haben dieselbe Bodenfläche von \(80\;\text{cm}^2\). In allen steht das Wasser \(25\;\text{cm}\) hoch.', werte=dict(rho='WASSER', h='25*cm', A='80*cm**2', p_S='WASSER*g*25*cm'), teile=[
  w(r'In welchem Gefäss ist der Druck am Boden am grössten?', ('Gefäss 1', 'Gefäss 2', 'Gefäss 3', 'überall gleich'), 'überall gleich',
    r'<p>Der Schweredruck \(p_S = \rho \cdot g \cdot h\) hängt nur von der Dichte und der Tiefe ab. Form und Wassermenge kommen in der Formel nicht vor.</p>', "len({saeule(WASSER, 25*cm).v for _ in range(3)}) == 1 and 'überall gleich'"),
  t(r'Wie gross ist der Schweredruck am Boden, und mit welcher Kraft drückt das Wasser auf den Boden?', r'\(p_S \approx 2.45\;\text{kPa}\), \(F \approx 19.6\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> zuerst der Druck, dann die Kraft aus Druck mal Fläche.</p>\[ p_S = \rho \cdot g \cdot h \]\[ p_S = 1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 0.25\;\text{m} \]\[ p_S = 2452.5\;\text{Pa} \]<p>Mit \(80\;\text{cm}^2 = 0.0080\;\text{m}^2\):</p>\[ F = p_S \cdot A \]\[ F = 2452.5\;\text{Pa} \cdot 0.0080\;\text{m}^2 \approx 19.6\;\text{N} \]',
    '(saeule(WASSER, 25*cm), saeule(WASSER, 25*cm)*(80*cm**2))', werte=dict(F='1000*kg/m**3*g*25*cm*80*cm**2')),
  t(r'In Gefäss 2 sind \(3.4\;\text{kg}\) Wasser. Um wie viel ist seine Gewichtskraft grösser als die Kraft auf den Boden? Was trägt den Rest?', r'um \(13.7\;\text{N}\); den Rest tragen die schrägen Wände.',
    r'<p><strong>Ansatz:</strong> Gewichtskraft des Wassers mit der Kraft aus b) vergleichen.</p>\[ F_G = m \cdot g \]\[ F_G = 3.4\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 33.35\;\text{N} \]\[ 33.35\;\text{N} - 19.62\;\text{N} \approx 13.7\;\text{N} \]'
    r'<p>Die Wände drücken senkrecht zu ihrer Oberfläche auf das Wasser, in Gefäss 2 also schräg nach oben. Sie tragen einen Teil des Wassers. In Gefäss 3 ist es umgekehrt: Dort drücken die Wände schräg nach unten, und die Kraft auf den Boden ist grösser als die Gewichtskraft des Wassers.</p>',
    '3.4*kg*g - saeule(WASSER, 25*cm)*(80*cm**2)', werte=dict(m='3.4*kg', F_G='3.4*kg*g')),
 ]),

 dict(id='bk5', abschnitt='B', kompetenz='4.5-3', stufe='kern', titel='Fenster im Aquarium', lernen='tauchgang', figur=f_tunnel(),
  auftrag=r'Ein Becken mit Meerwasser (\(1025\;\text{kg/m}^3\)) hat in der senkrechten Wand ein rundes Fenster mit \(60\;\text{cm}\) Durchmesser. Seine Mitte liegt \(3.2\;\text{m}\) unter der Oberfläche. Im Gang dahinter herrscht der gleiche Luftdruck wie über dem Becken.',
  beleg=r'Dichte von Meerwasser: Richtwert', werte=dict(rho='1025*kg/m**3', h='3.2*m', p_S='1025*kg/m**3*g*3.2*m'), teile=[
  t(r'Um wie viel ist der Druck in der Mitte des Fensters auf der Wasserseite grösser als auf der Luftseite?', r'um \(32.2\;\text{kPa}\)',
    r'<p><strong>Ansatz:</strong> Auf der Wasserseite wirkt \(p_0 + p_S\), auf der Luftseite \(p_0\). Der Unterschied ist der Schweredruck.</p>\[ p_S = \rho \cdot g \cdot h \]\[ p_S = 1025\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 3.2\;\text{m} \]\[ p_S \approx 32\,177\;\text{Pa} \approx 32.2\;\text{kPa} \]', 'saeule(1025*kg/m**3, 3.2*m)', werte=dict(p_0='1*bar + 0*Pa')),
  t(r'Mit welcher Kraft wird das Fenster nach aussen gedrückt?', r'\(F \approx 9.10\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Der Druck ist unten am Fenster grösser als oben. Weil er gleichmässig zunimmt, darf man mit dem Wert in der Mitte rechnen.</p>\[ F = p_S \cdot A = p_S \cdot \pi \cdot r^2 \]\[ A = \pi \cdot (0.30\;\text{m})^2 \approx 0.2827\;\text{m}^2 \]\[ F = 32\,177\;\text{Pa} \cdot 0.2827\;\text{m}^2 \approx 9.10\;\text{kN} \]'
    r'<p>Das entspricht der Gewichtskraft von rund \(930\;\text{kg}\).</p>', 'scheibe(1025*kg/m**3, 3.2*m, 60*cm)', werte=dict(r='0.30*m', A='pi*(0.3*m)**2', F='1025*kg/m**3*g*3.2*m*pi*(0.3*m)**2')),
  w(r'Das Becken wird umgebaut: Es ist danach viermal so lang, aber gleich tief gefüllt. Die Kraft auf das Fenster ist …', GROSS, 'gleich gross',
    r'<p>Es zählt nur die Tiefe, nicht die Wassermenge. Der Druck und die Fläche des Fensters sind gleich geblieben.</p>', 'vergleich(scheibe(1025*kg/m**3, 3.2*m, 60*cm), scheibe(1025*kg/m**3, 3.2*m, 60*cm))'),
 ]),

 dict(id='bk6', abschnitt='B', kompetenz='4.5-3', stufe='kern', titel='Quecksilbersäule', lernen='barometer', figur=f_barometer(),
  auftrag=r'In einem Quecksilberbarometer steht die Säule \(712\;\text{mm}\) hoch. Quecksilber hat eine Dichte von \(13\,546\;\text{kg/m}^3\).', beleg=r'Dichten von Quecksilber und Luft: Richtwerte', teile=[
  t(r'Wie gross ist der Luftdruck?', r'\(p_0 \approx 946\;\text{hPa}\)',
    r'<p><strong>Ansatz:</strong> Auf der Höhe des Spiegels in der Schale ist der Druck aussen und im Rohr gleich. Aussen drückt die Luft, im Rohr nur die Quecksilbersäule, denn darüber ist ein Vakuum.</p>\[ p_0 = \rho \cdot g \cdot h \]\[ p_0 = 13\,546\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 0.712\;\text{m} \]\[ p_0 \approx 94\,615\;\text{Pa} \approx 946\;\text{hPa} \]',
    'saeule(13546*kg/m**3, 712*mm)', werte=dict(rho='13546*kg/m**3', h='712*mm', p_0='13546*kg/m**3*g*712*mm')),
  w(r'Das Rohr wird durch ein doppelt so weites ersetzt. Die Höhe der Säule ist jetzt …', GROSS, 'gleich gross',
    r'<p>Der Druck der Säule hängt nur von ihrer Höhe ab, nicht von ihrem Querschnitt. Im weiten Rohr steht zwar mehr Quecksilber, es verteilt sich aber auf eine grössere Fläche.</p>', 'vergleich(tiefe(946*hPa, 13546*kg/m**3), tiefe(946*hPa, 13546*kg/m**3))'),
  t(r'Das Barometer wird \(120\;\text{m}\) höher getragen. Um wie viel sinkt der Luftdruck? Rechne mit der konstanten Luftdichte \(1.2\;\text{kg/m}^3\).', r'um \(14.1\;\text{hPa}\)',
    r'<p><strong>Ansatz:</strong> Der Luftdruck ist der Schweredruck der Luft. Oben fehlen \(120\;\text{m}\) Luftsäule.</p>\[ \Delta p = \rho_L \cdot g \cdot \Delta h \]\[ \Delta p = 1.2\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 120\;\text{m} \]\[ \Delta p \approx 1413\;\text{Pa} \approx 14.1\;\text{hPa} \]'
    r'<p>Die Quecksilbersäule wird dabei rund \(11\;\text{mm}\) kürzer. Über grosse Höhen darf man so nicht rechnen: Die Luft wird nach oben immer dünner.</p>', 'saeule(1.2*kg/m**3, 120*m)', werte=dict(rho_L='1.2*kg/m**3', Dh='120*m', Dp='1.2*kg/m**3*g*120*m')),
 ]),

 dict(id='bk7', abschnitt='B', kompetenz='4.5-3', stufe='kern', titel='Druck im Lüftungskanal', lernen='urohr', figur=f_schraegrohr(),
  auftrag=r'Ein Messgerät für kleine Druckunterschiede: Der Behälter ist mit einem Lüftungskanal verbunden, in dem der Druck \(p_1\) herrscht. Das Rohr ist unter \(15°\) geneigt und oben offen. Vom Spiegel im Behälter aus gemessen, steht das Wasser im Rohr \(84\;\text{mm}\) weit hinauf.',
  werte=dict(rho='WASSER', l='84*mm', h='84*mm*sin(15*grad)', p_1='1000*kg/m**3*g*84*mm*sin(15*grad) + 960*hPa', p_0='960*hPa + 0*Pa'), teile=[
  w(r'Der Druck \(p_1\) im Kanal ist im Vergleich zum Luftdruck \(p_0\) …', GROSS, 'grösser',
    r'<p>Das Wasser steht im Rohr höher als im Behälter. Der Druck im Kanal muss den Luftdruck und dazu die Wassersäule im Rohr halten. Bei gleichen Drücken stünden beide Spiegel gleich hoch.</p>', 'vergleich(960*hPa + saeule(WASSER, 84*mm*sin(15*grad)), 960*hPa)'),
  t(r'Wie gross ist der Druckunterschied?', r'\(\Delta p \approx 213\;\text{Pa}\)',
    r'<p><strong>Ansatz:</strong> Auf der Höhe des Spiegels im Behälter ist der Druck im Rohr gleich gross. Für den Schweredruck zählt nur die senkrechte Höhe der Säule, nicht ihre Länge.</p>\[ p_1 = p_0 + \rho \cdot g \cdot h \]\[ h = l \cdot \sin\alpha \]\[ h = 84\;\text{mm} \cdot \sin 15° \approx 21.74\;\text{mm} \]'
    r'\[ \Delta p = p_1 - p_0 = \rho \cdot g \cdot h \]\[ \Delta p = 1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 0.02174\;\text{m} \]\[ \Delta p \approx 213\;\text{Pa} \]', 'saeule(WASSER, 84*mm*sin(15*grad))', werte=dict(alpha='15*grad', Dp='1000*kg/m**3*g*84*mm*sin(15*grad)')),
  w(r'Beim gleichen Druckunterschied wird das Rohr flacher gestellt. Die Wassersäule im Rohr ist dann …', LAENGE, 'länger',
    r'<p>Die senkrechte Höhe \(h\) bleibt gleich, denn sie gehört zum Druckunterschied. Im flacheren Rohr braucht es dafür eine längere Säule. Darum stellt man das Rohr schräg: Ein kleiner Druckunterschied lässt sich genauer ablesen.</p>', 'vergleich(22*mm/sin(8*grad), 22*mm/sin(15*grad), LAENGE)'),
 ]),

 dict(id='bk8', abschnitt='B', kompetenz='4.5-3, 4.5-1', stufe='kern', titel='Einmachglas', lernen='saugen', figur=f_einmachglas(),
  auftrag=r'Nach dem Einkochen und Abkühlen ist der Druck über den Aprikosen nur noch \(0.35\;\text{bar}\). Draussen beträgt der Luftdruck \(0.96\;\text{bar}\). Die Öffnung des Glases hat \(8.0\;\text{cm}\) Durchmesser.', teile=[
  w(r'Was hält den Deckel fest?', ('Die Luft im Glas zieht ihn an.', 'Die Luft draussen drückt ihn auf das Glas.', 'Das Vakuum zieht ihn an.'), 'Die Luft draussen drückt ihn auf das Glas.',
    r'<p>Luft kann nur drücken, nicht ziehen. Von oben drückt sie stärker als von unten, darum bleibt der Deckel zu.</p>', 'wer_drueckt(0.35, 0.96)'),
  t(r'Wie gross ist die Kraft, die den Deckel festhält? Seine Masse ist vernachlässigbar.', r'\(F \approx 307\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Es zählt der Druckunterschied auf der Fläche der Öffnung.</p>\[ \Delta p = p_0 - p_i \]\[ \Delta p = 0.96\;\text{bar} - 0.35\;\text{bar} = 0.61\;\text{bar} \]\[ F = \Delta p \cdot \pi \cdot r^2 \]<p>Mit \(0.61\;\text{bar} = 61\,000\;\text{Pa}\) und \(r = 0.040\;\text{m}\):</p>\[ F = 61\,000\;\text{Pa} \cdot \pi \cdot (0.040\;\text{m})^2 \]\[ F \approx 307\;\text{N} \]'
    r'<p>Zum Öffnen zieht man am Gummiring. Sobald Luft einströmt, ist der Druck auf beiden Seiten gleich und der Deckel lose.</p>', '(0.96*bar - 0.35*bar)*kreisflaeche(8.0*cm)', werte=dict(p_0='0.96*bar', p_i='0.35*bar', Dp='0.61*bar', r='0.040*m', F='0.61*bar*pi*(0.04*m)**2')),
 ]),

 dict(id='bk9', abschnitt='B', kompetenz='4.5-3', stufe='kern', titel='Wasser im Öltank', lernen='schwere', figur=f_heizoel(),
  auftrag=r'In einem Tank liegen \(1.90\;\text{m}\) Heizöl (\(845\;\text{kg/m}^3\)) über \(0.35\;\text{m}\) Wasser. Ein Manometer misst am Boden den Schweredruck.', beleg=r'Dichte von Heizöl: Richtwert',
  werte=dict(rho_1='845*kg/m**3', h_1='1.90*m', h_2='0.35*m', p_S='(845*1.90 + 350)*kg/m**2*g'), teile=[
  t(r'Wie gross ist der Schweredruck am Boden?', r'\(p_S \approx 19.2\;\text{kPa}\)',
    r'<p><strong>Ansatz:</strong> Auf dem Wasser lastet das Öl. Die Schweredrücke der beiden Schichten addieren sich.</p>\[ p_S = \rho_1 \cdot g \cdot h_1 + \rho_2 \cdot g \cdot h_2 \]<p>Öl:</p>\[ 845\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 1.90\;\text{m} \approx 15\,750\;\text{Pa} \]<p>Wasser:</p>\[ 1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 0.35\;\text{m} \approx 3434\;\text{Pa} \]'
    r'\[ p_S = 15\,750\;\text{Pa} + 3434\;\text{Pa} \]\[ p_S = 19\,184\;\text{Pa} \approx 19.2\;\text{kPa} \]', 'saeule(845*kg/m**3, 1.90*m) + saeule(WASSER, 0.35*m)', werte=dict(rho_2='1000*kg/m**3')),
  t(r'Die Füllstandsanzeige rechnet diesen Druck in eine Höhe um, als wäre im Tank nur Heizöl. Was zeigt sie an, und wie weit liegt das neben dem wirklichen Stand?', r'\(h \approx 2.31\;\text{m}\), das sind rund \(6\;\text{cm}\) zu viel.',
    r'<p><strong>Ansatz:</strong> Schweredruck nach der Höhe umgestellt, mit der Dichte des Öls.</p>\[ h = \frac{p_S}{\rho_1 \cdot g} \]\[ h = \frac{19\,184\;\text{Pa}}{845\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2} \approx 2.31\;\text{m} \]<p>Wirklicher Stand:</p>\[ h_1 + h_2 = 1.90\;\text{m} + 0.35\;\text{m} = 2.25\;\text{m} \]'
    r'<p>Die Anzeige liegt rund \(6\;\text{cm}\) zu hoch, weil Wasser dichter ist als Öl. Dass ein Teil davon Wasser ist, merkt sie nicht.</p>',
    'tiefe(saeule(845*kg/m**3, 1.90*m) + saeule(WASSER, 0.35*m), 845*kg/m**3)', werte=dict(h='(845*1.90 + 350)*kg/m**2/(845*kg/m**3)')),
 ]),

 # ══ B: Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='bv1', abschnitt='B', kompetenz='4.5-3', stufe='vertiefung', titel='Unbekanntes Öl', lernen='urohr', figur=f_urohr_oel(),
  auftrag=r'In einem U-Rohr mit überall gleichem Querschnitt ist Wasser. In den linken Schenkel wird Öl gegossen, das sich nicht mit Wasser mischt. Die Höhen sind von der Grenzfläche aus gemessen.',
  werte=dict(rho_W='WASSER', rho='1000*kg/m**3*16.5/18.0'), teile=[
  t(r'Das Öl steht \(18.0\;\text{cm}\) hoch, das Wasser auf der anderen Seite \(16.5\;\text{cm}\). Wie gross ist die Dichte des Öls?', r'\(\rho \approx 917\;\text{kg/m}^3\)',
    r'<p><strong>Ansatz:</strong> Auf der Höhe der Grenzfläche ist der Druck links und rechts gleich, denn darunter ist auf beiden Seiten dasselbe Wasser. Der Luftdruck wirkt auf beide Schenkel und fällt weg.</p>\[ \rho \cdot g \cdot h = \rho_W \cdot g \cdot h_W \]\[ \rho = \rho_W \cdot \frac{h_W}{h} \]\[ \rho = 1000\;\text{kg/m}^3 \cdot \frac{16.5\;\text{cm}}{18.0\;\text{cm}} \]\[ \rho \approx 917\;\text{kg/m}^3 \]'
    r'<p>Das passt zu Olivenöl (\(914\) bis \(919\;\text{kg/m}^3\)).</p>', 'WASSER*(16.5*cm)/(18.0*cm)', werte=dict(h='18.0*cm', h_W='16.5*cm')),
  t(r'Es kommt noch mehr vom gleichen Öl dazu, bis die Ölsäule \(24.0\;\text{cm}\) hoch ist. Wie viel höher steht jetzt der Ölspiegel als der Wasserspiegel?', r'\(2.00\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Es gilt dieselbe Bedingung, wieder von der (neuen) Grenzfläche aus gemessen.</p>\[ h_W = h \cdot \frac{\rho}{\rho_W} \]\[ h_W = 24.0\;\text{cm} \cdot \frac{16.5}{18.0} = 22.0\;\text{cm} \]\[ h - h_W = 24.0\;\text{cm} - 22.0\;\text{cm} = 2.00\;\text{cm} \]'
    r'<p>Vorher waren es \(1.5\;\text{cm}\). Der Unterschied wächst im gleichen Verhältnis wie die Ölsäule.</p>', '24.0*cm - tiefe(saeule(WASSER*(16.5*cm)/(18.0*cm), 24.0*cm), WASSER)', werte=dict(h='24.0*cm', h_W='22.0*cm')),
 ], beleg=r'Dichte von Olivenöl: Richtwert'),

 dict(id='bv2', abschnitt='B', kompetenz='4.5-3', stufe='vertiefung', titel='Vakuumpumpe im Labor', lernen='barometer', figur=f_vakuum(),
  auftrag=r'Eine Pumpe hat Luft aus einem Behälter gesaugt. Das angeschlossene U-Rohr enthält Quecksilber (\(13\,546\;\text{kg/m}^3\)), der andere Schenkel ist offen. Der Luftdruck beträgt \(960\;\text{hPa}\).',
  beleg=r'Dichte von Quecksilber: Richtwert', werte=dict(rho='13546*kg/m**3', p_0='960*hPa'), teile=[
  t(r'Das Quecksilber steht auf der Seite des Behälters \(185\;\text{mm}\) höher. Wie gross ist der Druck \(p_1\) im Behälter?', r'\(p_1 \approx 714\;\text{hPa}\)',
    r'<p><strong>Ansatz:</strong> Auf der Höhe des tieferen Spiegels ist der Druck in beiden Schenkeln gleich. Rechts ist es der Luftdruck, links der Druck im Behälter und dazu die Säule.</p>\[ p_0 = p_1 + \rho \cdot g \cdot h \]\[ p_1 = p_0 - \rho \cdot g \cdot h \]<p>Schweredruck der Säule:</p>\[ 13\,546\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 0.185\;\text{m} \approx 24\,584\;\text{Pa} \]'
    r'\[ p_1 = 96\,000\;\text{Pa} - 24\,584\;\text{Pa} \approx 714\;\text{hPa} \]', '960*hPa - saeule(13546*kg/m**3, 185*mm)', werte=dict(h='185*mm', p_1='960*hPa - 13546*kg/m**3*g*185*mm')),
  t(r'Wie gross kann der Höhenunterschied bei diesem Luftdruck höchstens werden?', r'\(h \approx 722\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Im besten Fall ist der Behälter ganz leer, \(p_1 = 0\).</p>\[ p_0 = \rho \cdot g \cdot h \]\[ h = \frac{p_0}{\rho \cdot g} \]\[ h = \frac{96\,000\;\text{Pa}}{13\,546\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2} \approx 0.722\;\text{m} \]'
    r'<p>Das ist gerade die Säule eines Barometers. Das U-Rohr müsste dafür deutlich höher sein als gezeichnet.</p>', 'tiefe(960*hPa, 13546*kg/m**3)', werte=dict(h='960*hPa/(13546*kg/m**3*g)', p_1='0*Pa')),
 ]),

 dict(id='bv4', abschnitt='B', kompetenz='4.5-3', stufe='vertiefung', titel='Dichtigkeitsprüfung', lernen='paradoxon', figur=f_standrohr(),
  auftrag=r'Ein geschlossener Kunststofftank ist ganz mit Wasser gefüllt. Durch seinen Deckel (\(0.48\;\text{m}^2\)) führt ein senkrechtes, oben offenes Rohr mit \(2.0\;\text{cm}\) Innendurchmesser. Im Rohr steht das Wasser \(2.50\;\text{m}\) über dem Deckel. Das Bild ist nicht massstäblich.',
  werte=dict(rho='WASSER', h='2.50*m', p_S='1000*kg/m**3*g*2.50*m'), teile=[
  t(r'Mit welcher Kraft drückt das Wasser den Deckel nach oben? Der Luftdruck wirkt innen und aussen und fällt weg.', r'\(F \approx 11.8\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Direkt unter dem Deckel ist der Schweredruck so gross wie am unteren Ende einer \(2.50\;\text{m}\) hohen Säule, und zwar überall unter dem Deckel. Die kleine Öffnung für das Rohr ist vernachlässigt.</p>\[ p_S = \rho \cdot g \cdot h \]\[ p_S = 1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 2.50\;\text{m} \]\[ p_S = 24\,525\;\text{Pa} \]\[ F = p_S \cdot A \]\[ F = 24\,525\;\text{Pa} \cdot 0.48\;\text{m}^2 \approx 11.8\;\text{kN} \]',
    'saeule(WASSER, 2.50*m)*(0.48*m**2)', werte=dict(A='0.48*m**2', F='1000*kg/m**3*g*2.50*m*0.48*m**2')),
  t(r'Wie gross ist die Gewichtskraft des Wassers im Rohr? Wie kann so wenig Wasser eine so grosse Kraft auf den Deckel verursachen?', r'\(F_G \approx 7.70\;\text{N}\); sein Druck breitet sich im ganzen Tank aus und wirkt auf jede Stelle des Deckels.',
    r'<p><strong>Ansatz:</strong> Masse aus Dichte mal Volumen.</p>\[ m = \rho \cdot \pi \cdot r^2 \cdot h \]\[ m = 1000\;\text{kg/m}^3 \cdot \pi \cdot (0.010\;\text{m})^2 \cdot 2.50\;\text{m} \]\[ m \approx 0.7854\;\text{kg} \]\[ F_G = m \cdot g \]\[ F_G = 0.7854\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 7.70\;\text{N} \]'
    r'<p>Die Säule drückt mit \(7.70\;\text{N}\) auf eine Fläche von nur \(3.14\;\text{cm}^2\). Dieser Druck herrscht überall direkt unter dem Deckel, und der ist rund \(1500\)-mal so gross. Ein weites Rohr gäbe denselben Druck, bräuchte aber viel mehr Wasser.</p>',
    'WASSER*kreisflaeche(2.0*cm)*(2.50*m)*g', werte=dict(r='1.0*cm', m='1000*kg/m**3*pi*(1*cm)**2*2.5*m', F_G='1000*kg/m**3*pi*(1*cm)**2*2.5*m*g')),
 ]),

 # ══ C Pascal: Kern ══════════════════════════════════════════════════════════════════════════════
 dict(id='ck1', abschnitt='C', kompetenz='4.5-4', stufe='kern', titel='Zwei verbundene Spritzen', lernen='pascal', figur=f_spritzen(),
  auftrag=r'Zwei Spritzen sind mit Wasser gefüllt und durch einen Schlauch verbunden. Jemand drückt Kolben 1 langsam hinein, Kolben 2 wird dabei hinausgeschoben. Reibung und Höhenunterschiede sind vernachlässigbar.', teile=[
  w(r'Der Druck, den die Hand im Wasser erzeugt, ist in Spritze 2 im Vergleich zu Spritze 1 …', GROSS, 'gleich gross',
    r'<p>Das ist das Pascal’sche Gesetz: In einer eingeschlossenen Flüssigkeit breitet sich ein Druck überall gleich aus.</p>', 'vergleich(6*N/(1.2*cm**2), 6*5*N/(6.0*cm**2))'),
  w(r'Die Kraft auf Kolben 2 ist im Vergleich zur Kraft auf Kolben 1 …', tuple(FUENF.values()), 'fünfmal so gross',
    r'<p>Bei gleichem Druck ist \(F = p \cdot A\) proportional zur Fläche.</p>\[ \frac{6.0\;\text{cm}^2}{1.2\;\text{cm}^2} = 5 \]', 'vielfach(6.0*cm**2, 1.2*cm**2, FUENF)', werte=dict(F='6*N + 0*N', p='6*N/(1.2*cm**2)', A='1.2*cm**2')),
  w(r'Der Weg von Kolben 2 ist im Vergleich zum Weg von Kolben 1 …', tuple(FUENF.values()), 'ein Fünftel davon',
    r'<p>Was in Spritze 1 verdrängt wird, muss in Spritze 2 Platz finden. Dort verteilt sich dasselbe Volumen auf die fünffache Fläche, der Kolben rückt nur ein Fünftel so weit.</p>', 'vielfach(1.2*cm**3/(6.0*cm**2), 1.2*cm**3/(1.2*cm**2), FUENF)'),
  w(r'Die Arbeit an Kolben 2 ist im Vergleich zur Arbeit an Kolben 1 …', tuple(FUENF.values()), 'gleich gross',
    r'<p>Fünffache Kraft auf einem Fünftel des Wegs gibt dieselbe Arbeit. Man spart Kraft, aber keine Energie.</p>', 'vielfach(5*6*N*(1*cm)/5, 6*N*(1*cm), FUENF)'),
 ]),

 dict(id='ck2', abschnitt='C', kompetenz='4.5-4, 4.5-1', stufe='kern', titel='Obstpresse', lernen='pascal', figur=f_obstpresse(),
  auftrag=r'Bei einer hydraulischen Obstpresse drückt eine Pumpstange mit \(220\;\text{N}\) auf den Pumpkolben (\(1.6\;\text{cm}^2\)). Der Presskolben hat eine Fläche von \(48\;\text{cm}^2\). Reibung, Höhenunterschiede und die Gewichtskräfte der Kolben sind vernachlässigbar.', werte=dict(F_1='220*N', A_1='1.6*cm**2', A_2='48*cm**2', p='220*N/(1.6*cm**2)'), teile=[
  t(r'Wie gross ist der Druck im Öl? Gib ihn in bar an.', r'\(p \approx 13.8\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Kraft durch Fläche am Pumpkolben.</p>\[ p = \frac{F_1}{A_1} \]\[ p = \frac{220\;\text{N}}{1.6 \cdot 10^{-4}\;\text{m}^2} = 1\,375\,000\;\text{Pa} \]<p>Mit \(1\;\text{bar} = 100\,000\;\text{Pa}\):</p>\[ p \approx 13.8\;\text{bar} \]', '220*N/(1.6*cm**2)'),
  t(r'Mit welcher Kraft hebt der Presskolben die Platte mit den Äpfeln?', r'\(F_2 = 6.6\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Der Druck ist an beiden Kolben gleich.</p>\[ \frac{F_1}{A_1} = \frac{F_2}{A_2} \]\[ F_2 = F_1 \cdot \frac{A_2}{A_1} \]\[ F_2 = 220\;\text{N} \cdot \frac{48\;\text{cm}^2}{1.6\;\text{cm}^2} = 6600\;\text{N} \]<p>Die Flächen dürfen hier in \(\text{cm}^2\) bleiben, weil sich die Einheit kürzt. Die Kraft ist dreissigmal so gross wie an der Pumpe.</p>',
    'kolben(220*N, 1.6*cm**2, 48*cm**2)', werte=dict(F_2='6600*N')),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='4.5-4', stufe='kern', titel='Behandlungsstuhl', lernen='buehne', figur=f_stuhl(),
  auftrag=r'Ein Behandlungsstuhl wiegt mit der Person darauf \(160\;\text{kg}\). Er steht auf einem Hubkolben mit \(60\;\text{mm}\) Durchmesser. Der Pumpkolben hat \(12\;\text{mm}\) Durchmesser. Reibung und Höhenunterschiede im Öl sind vernachlässigbar.', teile=[
  t(r'Mit welcher Kraft muss man auf den Pumpkolben drücken, damit der Stuhl langsam steigt?', r'\(F_1 \approx 62.8\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Der Druck ist an beiden Kolben gleich. Am Hubkolben wirkt die Gewichtskraft.</p>\[ \frac{F_1}{A_1} = \frac{F_2}{A_2} \]\[ F_2 = m \cdot g \]\[ F_2 = 160\;\text{kg} \cdot 9.81\;\text{m/s}^2 = 1569.6\;\text{N} \]<p>Im Verhältnis der Kreisflächen kürzt sich \(\pi\), es bleiben die Quadrate der Radien:</p>'
    r'\[ F_1 = F_2 \cdot \frac{r_1^2}{r_2^2} \]\[ F_1 = 1569.6\;\text{N} \cdot \frac{(6\;\text{mm})^2}{(30\;\text{mm})^2} \approx 62.8\;\text{N} \]<p>Der Durchmesser ist fünfmal kleiner, die Kraft \(5^2 = 25\)-mal.</p>',
    'presse(160*kg*g, kreisflaeche(12*mm), kreisflaeche(60*mm))', werte=dict(m='160*kg', F_2='160*kg*g', F_1='160*kg*g/25', r_1='6*mm', r_2='30*mm', A_1='pi*(6*mm)**2', A_2='pi*(30*mm)**2')),
  w(r'Bei einem anderen Modell hat der Hubkolben den doppelten Durchmesser, der Pumpkolben ist gleich. Die nötige Kraft an der Pumpe ist bei gleicher Last …', FAKTOR[:5], 'ein Viertel so gross',
    r'<p>Doppelter Durchmesser gibt die vierfache Fläche. Dieselbe Last erzeugt darum nur ein Viertel des Drucks, und am Pumpkolben genügt ein Viertel der Kraft. Dafür muss man viermal so viel Öl pumpen.</p>', 'vielfach(kreisflaeche(12*mm)/kreisflaeche(120*mm), kreisflaeche(12*mm)/kreisflaeche(60*mm))'),
 ]),

 dict(id='ck4', abschnitt='C', kompetenz='4.5-4', stufe='kern', titel='Hubtisch', lernen='buehne', figur=f_hubtisch(),
  auftrag=r'Ein Hubtisch wird mit einer Handpumpe um \(45\;\text{cm}\) angehoben. Der Kolben unter dem Tisch hat eine Fläche von \(120\;\text{cm}^2\), der Pumpkolben \(3.2\;\text{cm}^2\). Bei jedem Hub drückt der Pumpkolben auf \(24\;\text{cm}\) Weg Öl unter den Tisch. Das Bild ist nicht massstäblich.', teile=[
  t(r'Wie viel Öl muss unter den Kolben des Tischs fliessen? Gib das Volumen in Litern an.', r'\(V = 5.4\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> Das Öl füllt den Raum, den der Kolben frei macht.</p>\[ V = A_2 \cdot s_2 \]\[ V = 120\;\text{cm}^2 \cdot 45\;\text{cm} = 5400\;\text{cm}^3 \]<p>Mit \(1\;\text{l} = 1000\;\text{cm}^3\):</p>\[ V = 5.4\;\text{l} \]', '120*cm**2*45*cm', werte=dict(A_2='120*cm**2', s_2='45*cm', V='5400*cm**3')),
  t(r'Wie viele Hübe braucht es?', r'\(71\) Hübe',
    r'<p><strong>Ansatz:</strong> Öl lässt sich kaum zusammendrücken: Das Volumen, das die Pumpe verdrängt, kommt unter dem Tisch an. Ein Hub bringt:</p>\[ V_1 = A_1 \cdot s_1 \]\[ V_1 = 3.2\;\text{cm}^2 \cdot 24\;\text{cm} = 76.8\;\text{cm}^3 \]\[ n = \frac{V}{V_1} \]\[ n = \frac{5400\;\text{cm}^3}{76.8\;\text{cm}^3} \approx 70.3 \]'
    r'<p>Nach 70 Hüben fehlt noch ein wenig, es braucht also \(71\).</p>', 'huebe(120*cm**2*45*cm, 3.2*cm**2*24*cm)', werte=dict(A_1='3.2*cm**2', s_1='24*cm', V='5400*cm**3', V_1='76.8*cm**3', n='5400/76.8')),
 ]),

 # ══ C: Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='cv1', abschnitt='C', kompetenz='4.5-4, 4.5-3', stufe='vertiefung', titel='Waage aus Wasser', lernen='pascal', figur=f_wassersack(),
  auftrag=r'Eine Person steht auf einem Brett von \(40\;\text{cm} \cdot 40\;\text{cm}\), das auf einem weichen Wassersack liegt. Im oben offenen Schlauch steht das Wasser um \(h\) höher als die Unterseite des Bretts. Die Masse des Bretts und die Steifigkeit des Sacks sind vernachlässigbar.', werte=dict(rho='WASSER', A='0.16*m**2'), teile=[
  t(r'Wie hoch steht das Wasser, wenn die Person \(64\;\text{kg}\) wiegt?', r'\(h = 40\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> An der Unterseite des Bretts erzeugt die Person einen Druck. Er muss gleich gross sein wie der Schweredruck der Wassersäule, die über diese Höhe hinausragt.</p>\[ \frac{m \cdot g}{A} = \rho \cdot g \cdot h \]<p>Der Ortsfaktor kürzt sich weg:</p>\[ h = \frac{m}{\rho \cdot A} \]<p>Mit \(A = 0.40\;\text{m} \cdot 0.40\;\text{m} = 0.16\;\text{m}^2\):</p>'
    r'\[ h = \frac{64\;\text{kg}}{1000\;\text{kg/m}^3 \cdot 0.16\;\text{m}^2} = 0.40\;\text{m} \]<p>Wie dick der Schlauch ist, spielt keine Rolle.</p>', 'tiefe(64*kg*g/(40*cm*40*cm), WASSER)', werte=dict(m='64*kg', h='0.40*m')),
  t(r'Die Person setzt einen Rucksack auf, und das Wasser steigt um weitere \(7.5\;\text{cm}\). Wie schwer ist der Rucksack?', r'\(m = 12\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Zusätzliche Höhe und zusätzliche Masse gehören gleich zusammen wie in a).</p>\[ m = \rho \cdot A \cdot h \]\[ m = 1000\;\text{kg/m}^3 \cdot 0.16\;\text{m}^2 \cdot 0.075\;\text{m} \]\[ m = 12\;\text{kg} \]<p>Jeder Zentimeter Wasser im Schlauch bedeutet \(1.6\;\text{kg}\). So lässt sich am Schlauch eine Skala anbringen.</p>',
    'saeule(WASSER, 7.5*cm)*(40*cm*40*cm)/g', werte=dict(m='12*kg + 0*kg', h='7.5*cm')),
 ]),

 dict(id='cv2', abschnitt='C', kompetenz='4.5-4', stufe='vertiefung', titel='Wagenheber mit Hebel', lernen='buehne', figur=f_wagenheber(),
  auftrag=r'Auf dem Hubkolben (\(14\;\text{cm}^2\)) eines Wagenhebers lasten \(850\;\text{kg}\). Der Pumpkolben hat \(1.1\;\text{cm}^2\). Ein Hebel drückt \(4.0\;\text{cm}\) neben seinem Drehpunkt auf ihn, die Hand greift \(48\;\text{cm}\) neben dem Drehpunkt an. Reibung und Höhenunterschiede sind vernachlässigbar. Das Bild ist nicht massstäblich.',
  werte=dict(A_1='1.1*cm**2', A_2='14*cm**2', F_2='850*kg*g', F_1='850*kg*g*1.1/14', F='850*kg*g*1.1/14*4/48', l_1='4.0*cm', l='48*cm'), teile=[
  t(r'Welche Kraft muss die Hand am Hebel aufbringen?', r'\(F \approx 54.6\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> in zwei Schritten, zuerst das Pascal’sche Gesetz, dann der Hebel.</p>\[ F_2 = 850\;\text{kg} \cdot 9.81\;\text{m/s}^2 = 8338.5\;\text{N} \]\[ F_1 = F_2 \cdot \frac{A_1}{A_2} \]\[ F_1 = 8338.5\;\text{N} \cdot \frac{1.1\;\text{cm}^2}{14\;\text{cm}^2} \approx 655.2\;\text{N} \]<p>Am Hebel sind beide Produkte aus Kraft und Hebelarm gleich gross:</p>\[ F \cdot l = F_1 \cdot l_1 \]\[ F = F_1 \cdot \frac{l_1}{l} \]'
    r'\[ F = 655.2\;\text{N} \cdot \frac{4.0\;\text{cm}}{48\;\text{cm}} \approx 54.6\;\text{N} \]<p>Die Kraft wird zweimal verkleinert: durch die Kolben rund 13-mal und durch den Hebel 12-mal.</p>', 'presse(850*kg*g, 1.1*cm**2, 14*cm**2)*(4.0*cm)/(48*cm)', werte=dict(m='850*kg')),
  t(r'Wie weit hebt sich das Auto, wenn die Hand den Hebel \(20\;\text{cm}\) nach unten drückt? Prüfe dein Resultat mit der Arbeit.', r'\(s_2 \approx 1.31\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Der Weg am Pumpkolben ist im Verhältnis der Hebelarme kleiner, danach zählt das gleiche Ölvolumen.</p>\[ s_1 = s \cdot \frac{l_1}{l} \]\[ s_1 = 20\;\text{cm} \cdot \frac{4.0\;\text{cm}}{48\;\text{cm}} \approx 1.667\;\text{cm} \]\[ A_1 \cdot s_1 = A_2 \cdot s_2 \]\[ s_2 = s_1 \cdot \frac{A_1}{A_2} \]\[ s_2 = 1.667\;\text{cm} \cdot \frac{1.1\;\text{cm}^2}{14\;\text{cm}^2} \approx 0.131\;\text{cm} \]'
    r'<p>Probe mit der Arbeit, an der Hand:</p>\[ F \cdot s = 54.6\;\text{N} \cdot 0.20\;\text{m} \approx 10.9\;\text{J} \]<p>und am Auto:</p>\[ F_2 \cdot s_2 = 8338.5\;\text{N} \cdot 0.00131\;\text{m} \approx 10.9\;\text{J} \]', 'presse(850*kg*g, 1.1*cm**2, 14*cm**2)*(4.0*cm)/(48*cm)*(20*cm)/(850*kg*g)',
    werte=dict(s='20*cm', s_1='20*cm*4/48', s_2='20*cm*4/48*1.1/14')),
 ]),

 # ══ D Auftrieb: Kern ════════════════════════════════════════════════════════════════════════════
 dict(id='dk1', abschnitt='D', kompetenz='4.5-5', stufe='kern', titel='Kunststoffe sortieren', lernen='schwimmen',
  auftrag=r'Beim Recycling trennt man Kunststoffschnipsel in Becken. Polyethylen (PE) hat eine Dichte von \(950\;\text{kg/m}^3\), Polystyrol (PS) \(1050\;\text{kg/m}^3\) und PET \(1390\;\text{kg/m}^3\). Die Schnipsel werden ganz untergetaucht und losgelassen. Was geschieht?', beleg=r'Dichten der Kunststoffe: Richtwerte', teile=[
  w(r'PE in Wasser', VERHALTEN, 'schwimmt auf', r'<p>PE hat eine kleinere Dichte als Wasser. Ganz untergetaucht ist die Auftriebskraft grösser als die Gewichtskraft.</p>', 'verhalten(950, 1000)'),
  w(r'PS in Wasser', VERHALTEN, 'sinkt', r'<p>PS hat eine grössere Dichte als Wasser. Die Auftriebskraft ist kleiner als die Gewichtskraft. PET sinkt ebenfalls.</p>', 'verhalten(1050, 1000)'),
  w(r'PS in einer Salzlösung mit \(1150\;\text{kg/m}^3\)', VERHALTEN, 'schwimmt auf', r'<p>In der dichteren Flüssigkeit ist der Auftrieb grösser. PS schwimmt jetzt auf, PET sinkt weiterhin. So lassen sich PS und PET trennen.</p>', 'verhalten(1050, 1150)'),
  w(r'Ein dünner, mit Seewasser gefüllter Ballon wird \(3\;\text{m}\) tief im selben See losgelassen. Die Masse der Hülle ist vernachlässigbar.', VERHALTEN, 'bleibt, wo er ist',
    r'<p>Der Inhalt hat dieselbe Dichte wie das Wasser rundherum. Auftriebskraft und Gewichtskraft sind gleich gross, der Ballon schwebt, und zwar in jeder Tiefe.</p>', 'verhalten(1000, 1000)'),
 ]),

 dict(id='dk2', abschnitt='D', kompetenz='4.5-5', stufe='kern', titel='Drei Würfel im Wasser', lernen='auftrieb', figur=f_drei_wuerfel(),
  auftrag=r'Drei gleich grosse Würfel hängen an Schnüren ganz unter Wasser. Vergleiche.', teile=[
  w(r'Die Auftriebskraft auf Würfel 2 (Stahl) ist im Vergleich zu Würfel 1 (Aluminium) …', GROSS, 'gleich gross', r'<p>Beide verdrängen gleich viel Wasser. Das Material des Körpers kommt in \(F_A = \rho_{\text{Fl}} \cdot V_e \cdot g\) nicht vor.</p>', 'vergleich(druckauftrieb(WASSER, 9*cm**2, 3*cm), druckauftrieb(WASSER, 9*cm**2, 3*cm))',
    werte=dict(F_A='druckauftrieb(WASSER, 9*cm**2, 3*cm)', rho_Fl='WASSER', V_e='(3*cm)**3')),
  w(r'Die Auftriebskraft auf Würfel 3 (tiefer) ist im Vergleich zu Würfel 1 …', GROSS, 'gleich gross', r'<p>In der Tiefe ist zwar der Druck grösser, aber oben und unten um gleich viel. Für den Auftrieb zählt nur der Unterschied zwischen Unter- und Oberseite, und der hängt von der Höhe des Würfels ab.</p>',
    'vergleich(druckauftrieb(WASSER, 9*cm**2, 3*cm, 30*cm), druckauftrieb(WASSER, 9*cm**2, 3*cm, 10*cm))'),
  w(r'Die Kraft in der Schnur von Würfel 2 ist im Vergleich zu Würfel 1 …', GROSS, 'grösser', r'<p>Die Schnur trägt, was der Auftrieb von der Gewichtskraft übrig lässt: \(F_S = F_G - F_A\). Der Auftrieb ist gleich, aber der Stahlwürfel ist schwerer.</p>',
    'vergleich(7870*kg/m**3*27*cm**3*g - druckauftrieb(WASSER, 9*cm**2, 3*cm), 2700*kg/m**3*27*cm**3*g - druckauftrieb(WASSER, 9*cm**2, 3*cm))', werte=dict(F_S='1*N + 0*N', F_G='3*N + 0*N', F_A='2*N + 0*N')),
  w(r'Jemand rechnet die Auftriebskraft auf Würfel 2 mit \(\rho \cdot V \cdot g\) aus. Welche Dichte gehört in die Formel?', ('die von Stahl', 'die von Wasser', 'der Unterschied der beiden'), 'die von Wasser',
    r'<p>Die Auftriebskraft ist die Gewichtskraft der verdrängten <em>Flüssigkeit</em>. Mit der Dichte von Stahl bekommt man die Gewichtskraft des Würfels.</p>',
    "vergleich(druckauftrieb(WASSER, 9*cm**2, 3*cm), WASSER*27*cm**3*g) == 'gleich gross' and 'die von Wasser'", werte=dict(rho='WASSER', V='(3*cm)**3')),
 ]),

 dict(id='dk3', abschnitt='D', kompetenz='4.5-5', stufe='kern', titel='Holz und Stein auf der Waage', lernen='archimedes', figur=f_waagen(),
  auftrag=r'Ein Holzwürfel (\(450\;\text{kg/m}^3\)) und ein Stein (\(2700\;\text{kg/m}^3\)) haben beide genau \(2.000\;\text{kg}\) Masse. Sie liegen auf zwei sehr genauen, gleichen Waagen. Eine solche Waage misst die Kraft, mit der ein Körper auf sie drückt, und rechnet sie in Kilogramm um. Die Luft hat eine Dichte von \(1.2\;\text{kg/m}^3\).',
  beleg=r'Dichte der Luft: Richtwert; Dichten von Holz und Stein frei gewählt', teile=[
  w(r'Welche Waage zeigt mehr an?', ('die mit dem Holz', 'beide gleich viel', 'die mit dem Stein'), 'die mit dem Stein',
    r'<p>Auch in Luft gibt es Auftrieb. Das Holz hat bei gleicher Masse das grössere Volumen, verdrängt mehr Luft und hat den grösseren Auftrieb. Es drückt etwas weniger stark auf die Waage.</p>',
    "vergleich(-1/(450*kg/m**3), -1/(2700*kg/m**3), ('die mit dem Holz', 'beide gleich viel', 'die mit dem Stein'))"),
  t(r'Um wie viele Gramm unterscheiden sich die Anzeigen?', r'um \(4.44\;\text{g}\)',
    r'<p><strong>Ansatz:</strong> Jede Anzeige ist um die Masse der verdrängten Luft zu klein. Die Volumen folgen aus \(V = \frac{m}{\rho}\).</p>\[ V_H = \frac{2.000\;\text{kg}}{450\;\text{kg/m}^3} \approx 0.004444\;\text{m}^3 \]\[ V_S = \frac{2.000\;\text{kg}}{2700\;\text{kg/m}^3} \approx 0.000741\;\text{m}^3 \]<p>Das Holz verdrängt mehr Luft, und zwar:</p>'
    r'\[ \Delta V = 0.004444\;\text{m}^3 - 0.000741\;\text{m}^3 \]\[ \Delta V = 0.003703\;\text{m}^3 \]\[ \Delta m = \rho_L \cdot \Delta V \]\[ \Delta m = 1.2\;\text{kg/m}^3 \cdot 0.003703\;\text{m}^3 \]\[ \Delta m \approx 0.00444\;\text{kg} = 4.44\;\text{g} \]',
    '(auftrieb(1.2*kg/m**3, 2.000*kg/(450*kg/m**3)) - auftrieb(1.2*kg/m**3, 2.000*kg/(2700*kg/m**3)))/g',
    werte=dict(m='2.000*kg', rho='450*kg/m**3', V='2*kg/(450*kg/m**3)', V_H='2*kg/(450*kg/m**3)', V_S='2*kg/(2700*kg/m**3)', DV='2*kg/(450*kg/m**3) - 2*kg/(2700*kg/m**3)', rho_L='1.2*kg/m**3', Dm='1.2*(2/450 - 2/2700)*kg')),
  w(r'Welche Waage zeigt in einem luftleeren Raum mehr an?', ('die mit dem Holz', 'beide gleich viel', 'die mit dem Stein'), 'beide gleich viel', r'<p>Ohne Luft gibt es keinen Auftrieb. Beide Körper drücken mit ihrer ganzen Gewichtskraft auf die Waage, und die ist gleich.</p>',
    "vergleich(2.000*kg*g, 2.000*kg*g, ('die mit dem Holz', 'beide gleich viel', 'die mit dem Stein'))"),
 ]),

 dict(id='dk4', abschnitt='D', kompetenz='4.5-5', stufe='kern', titel='Betonstein am Seil', lernen='archimedes', figur=f_ankerstein(),
  auftrag=r'Von einem Arbeitsboot aus wird ein Betonstein (\(45\;\text{kg}\), Dichte \(2400\;\text{kg/m}^3\)) langsam in einen See hinuntergelassen. Er ist ganz unter Wasser und berührt den Grund noch nicht. Die Masse des Seils ist vernachlässigbar.', beleg=r'Dichte von Normalbeton: Richtwert',
  werte=dict(m='45*kg', rho_K='2400*kg/m**3', rho_Fl='WASSER', V_K='45*kg/(2400*kg/m**3)', V_e='45*kg/(2400*kg/m**3)', F_A='1000*kg/m**3*45*kg/(2400*kg/m**3)*g', F_G='45*kg*g', F_S='45*kg*g*(1 - 1/2.4)'), teile=[
  t(r'Wie gross ist die Auftriebskraft?', r'\(F_A \approx 184\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> archimedisches Prinzip. Der Stein ist ganz eingetaucht, also \(V_e = V_K\).</p>\[ V_K = \frac{m}{\rho_K} \]\[ V_K = \frac{45\;\text{kg}}{2400\;\text{kg/m}^3} = 0.01875\;\text{m}^3 \]\[ F_A = \rho_{\text{Fl}} \cdot V_e \cdot g \]\[ F_A = 1000\;\text{kg/m}^3 \cdot 0.01875\;\text{m}^3 \cdot 9.81\;\text{m/s}^2 \]\[ F_A \approx 184\;\text{N} \]',
    'auftrieb(WASSER, 45*kg/(2400*kg/m**3))'),
  t(r'Mit welcher Kraft zieht der Stein am Seil?', r'\(F_S \approx 258\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Der Stein bewegt sich langsam und gleichmässig, die Kräfte heben sich auf. Seil und Auftrieb tragen zusammen die Gewichtskraft.</p>\[ F_S + F_A = F_G \]\[ F_S = m \cdot g - F_A \]\[ F_S = 45\;\text{kg} \cdot 9.81\;\text{m/s}^2 - 183.9\;\text{N} \]\[ F_S \approx 258\;\text{N} \]', '45*kg*g*(2400 - 1000)/2400',
    figur_loesung=haengt(45, 45 / 2.4 * G, 0.2)),
  w(r'Der Stein wird langsam aus dem Wasser gezogen. Während er auftaucht, wird die Kraft im Seil …', GROSS, 'grösser', r'<p>Es ist immer weniger Volumen eingetaucht, der Auftrieb nimmt ab. In der Luft trägt das Seil fast die ganze Gewichtskraft von \(441\;\text{N}\).</p>', 'vergleich(45*kg*g - 0.5*45/2400*m**3*WASSER*g, 45*kg*g - 45/2400*m**3*WASSER*g)'),
 ]),

 dict(id='dk5', abschnitt='D', kompetenz='4.5-5', stufe='kern', titel='Mineral am Kraftmesser', lernen='ring', figur=f_kraftmesser(),
  auftrag=r'Ein Mineral hängt an einem Kraftmesser. In Luft zeigt er \(1.86\;\text{N}\) an. Taucht das Mineral ganz in Wasser, sind es noch \(1.16\;\text{N}\). Der Auftrieb in Luft ist vernachlässigbar.', beleg=r'Dichte von Quarz: Richtwert', werte=dict(F_G='1.86*N', rho_Fl='WASSER', V_e='0.70*N/(WASSER*g)', V_K='0.70*N/(WASSER*g)'), teile=[
  t(r'Wie gross ist das Volumen des Minerals?', r'\(V_K \approx 71.4\;\text{cm}^3\)',
    r'<p><strong>Ansatz:</strong> Die Anzeige sinkt um die Auftriebskraft.</p>\[ F_A = 1.86\;\text{N} - 1.16\;\text{N} = 0.70\;\text{N} \]\[ F_A = \rho_{\text{Fl}} \cdot V_K \cdot g \]\[ V_K = \frac{F_A}{\rho_{\text{Fl}} \cdot g} \]\[ V_K = \frac{0.70\;\text{N}}{1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2} \]\[ V_K \approx 7.14 \cdot 10^{-5}\;\text{m}^3 = 71.4\;\text{cm}^3 \]', 'suche(lambda V: WASSER*V*g, 1.86*N - 1.16*N, cm**3)', werte=dict(F_A='0.70*N'),
    figur_loesung=haengt(1.86 / G, 0.70, 50, fuell='#d8cfe6')),
  t(r'Wie gross ist seine Dichte? Könnte es Quarz sein (\(2.65\;\text{g/cm}^3\))?', r'\(\rho_K \approx 2.66\;\text{g/cm}^3\); ja, das passt gut zu Quarz.',
    r'<p><strong>Ansatz:</strong> Masse durch Volumen.</p>\[ m = \frac{F_G}{g} \]\[ m = \frac{1.86\;\text{N}}{9.81\;\text{m/s}^2} \approx 0.1896\;\text{kg} \]\[ \rho_K = \frac{m}{V_K} \]\[ \rho_K = \frac{0.1896\;\text{kg}}{7.136 \cdot 10^{-5}\;\text{m}^3} \]\[ \rho_K \approx 2657\;\text{kg/m}^3 \approx 2.66\;\text{g/cm}^3 \]'
    r'<p>Kürzer: Das Mineral ist \(\frac{1.86}{0.70} \approx 2.66\)-mal so schwer wie das verdrängte Wasser, also auch so viel dichter.</p>', 'WASSER*(1.86*N)/(1.86*N - 1.16*N)', werte=dict(m='1.86*N/g', rho_K='1000*1.86/0.70*kg/m**3')),
  t(r'In einer unbekannten Flüssigkeit zeigt der Kraftmesser \(1.30\;\text{N}\) an. Welche Dichte hat sie?', r'\(\rho_{\text{Fl}} = 800\;\text{kg/m}^3\)',
    r'<p><strong>Ansatz:</strong> Dasselbe Volumen verdrängt jetzt eine andere Flüssigkeit.</p>\[ F_A = 1.86\;\text{N} - 1.30\;\text{N} = 0.56\;\text{N} \]\[ \rho_{\text{Fl}} = \frac{F_A}{V_K \cdot g} \]\[ \rho_{\text{Fl}} = \frac{0.56\;\text{N}}{7.136 \cdot 10^{-5}\;\text{m}^3 \cdot 9.81\;\text{m/s}^2} \]\[ \rho_{\text{Fl}} \approx 800\;\text{kg/m}^3 \]<p>Weniger Auftrieb als in Wasser heisst: kleinere Dichte.</p>',
    'WASSER*(1.86*N - 1.30*N)/(1.86*N - 1.16*N)', werte=dict(F_A='0.56*N', rho_Fl='800*kg/m**3')),
 ]),

 dict(id='dk6', abschnitt='D', kompetenz='4.5-5', stufe='kern', titel='Tiefkühltruhe im Keller', lernen='floss', figur=f_truhe(),
  auftrag=r'In einen Keller dringt langsam Wasser ein. Dort steht eine leere Tiefkühltruhe (\(42\;\text{kg}\)). Vereinfacht ist sie ein dichter Quader, \(1.10\;\text{m}\) lang, \(0.65\;\text{m}\) breit und \(0.85\;\text{m}\) hoch. Das Wasser gelangt auch unter sie.',
  werte=dict(rho_Fl='WASSER', A='1.1*0.65*m**2', m='42*kg', F_G='42*kg*g'), teile=[
  t(r'Das Wasser steht \(3.0\;\text{cm}\) hoch. Mit welcher Kraft trägt der Boden die Truhe noch?', r'\(F_N \approx 202\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Boden und Auftrieb tragen die Truhe gemeinsam.</p>\[ F_N + F_A = F_G \]<p>Eingetaucht ist ein flacher Quader:</p>\[ A = 1.10\;\text{m} \cdot 0.65\;\text{m} = 0.715\;\text{m}^2 \]\[ V_e = 0.715\;\text{m}^2 \cdot 0.030\;\text{m} = 0.02145\;\text{m}^3 \]\[ F_A = \rho_{\text{Fl}} \cdot V_e \cdot g \]\[ F_A = 1000\;\text{kg/m}^3 \cdot 0.02145\;\text{m}^3 \cdot 9.81\;\text{m/s}^2 \]\[ F_A \approx 210.4\;\text{N} \]'
    r'\[ F_G = 42\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 412.0\;\text{N} \]\[ F_N = F_G - F_A \]\[ F_N = 412.0\;\text{N} - 210.4\;\text{N} \approx 202\;\text{N} \]', '42*kg*g - auftrieb(WASSER, 1.10*m*0.65*m*3.0*cm)',
    werte=dict(F_N='(42 - 21.45)*kg*g', V_e='0.02145*m**3', F_A='21.45*kg*g'),
    figur_loesung=plan(42, (0, 0), {'F_G': (0, -42 * G), 'F_N': (0, 20.55 * G), 'F_Auf': (0, 21.45 * G)}, 0.27, koerper=(96, 74), fuell='#fbfbf9', orte={'F_Auf': (0.36, 0), 'F_G': (0.1, 0)})),
  t(r'Bei welcher Wasserhöhe beginnt sie zu schwimmen?', r'\(h_e \approx 5.87\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> In diesem Moment trägt der Boden nichts mehr, es ist \(F_A = F_G\). Der Ortsfaktor kürzt sich weg.</p>\[ \rho_{\text{Fl}} \cdot A \cdot h_e = m \]\[ h_e = \frac{m}{\rho_{\text{Fl}} \cdot A} \]\[ h_e = \frac{42\;\text{kg}}{1000\;\text{kg/m}^3 \cdot 0.715\;\text{m}^2} \]\[ h_e \approx 0.0587\;\text{m} = 5.87\;\text{cm} \]'
    r'<p>Steigt das Wasser weiter, schwimmt die Truhe mit und taucht immer noch \(5.87\;\text{cm}\) ein.</p>', 'eintauchen(42*kg, 1.10*m*0.65*m, WASSER)', werte=dict(h_e='42*kg/(715*kg/m)', F_A='42*kg*g')),
  t(r'Daneben steht eine gleich gebaute, gefüllte Truhe. Sie beginnt erst bei \(12\;\text{cm}\) Wasserhöhe zu schwimmen. Wie schwer ist ihr Inhalt?', r'\(43.8\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Beim Schwimmen ist die ganze Masse so gross wie die Masse des verdrängten Wassers.</p>\[ m_{\text{ges}} = \rho_{\text{Fl}} \cdot A \cdot h_e \]\[ m_{\text{ges}} = 1000\;\text{kg/m}^3 \cdot 0.715\;\text{m}^2 \cdot 0.12\;\text{m} \]\[ m_{\text{ges}} = 85.8\;\text{kg} \]<p>Die Truhe selbst abgezogen:</p>\[ 85.8\;\text{kg} - 42\;\text{kg} = 43.8\;\text{kg} \]',
    'saeule(WASSER, 12*cm)*(1.10*m*0.65*m)/g - 42*kg', werte=dict(h_e='12*cm', m_ges='85.8*kg')),
  t(r'Welche mittlere Dichte hat die gefüllte Truhe, ihren ganzen Raum mitgerechnet?', r'\(\rho_K \approx 141\;\text{kg/m}^3\)',
    r'<p><strong>Ansatz:</strong> Ganze Masse durch ganzes Volumen, hier zählt die volle Höhe.</p>\[ V_K = 0.715\;\text{m}^2 \cdot 0.85\;\text{m} \]\[ V_K \approx 0.6078\;\text{m}^3 \]\[ \rho_K = \frac{m_{\text{ges}}}{V_K} \]\[ \rho_K = \frac{85.8\;\text{kg}}{0.6078\;\text{m}^3} \approx 141\;\text{kg/m}^3 \]<p>Kontrolle: Eingetaucht sind \(\frac{12}{85} \approx 14.1\;\%\) der Höhe, und die Dichte beträgt \(14.1\;\%\) der Dichte von Wasser.</p>',
    'WASSER*(12*cm)/(0.85*m)', werte=dict(rho_K='WASSER*12/85', V_K='0.715*0.85*m**3', m_ges='85.8*kg')),
 ]),

 dict(id='dk7', abschnitt='D', kompetenz='4.5-5, 4.5-3', stufe='kern', titel='Badeinsel', lernen='schiff', figur=f_badeinsel(),
  auftrag=r'Auf einem See schwimmt eine runde Badeinsel. Sie ist ein geschlossener Zylinder mit \(2.80\;\text{m}\) Durchmesser und \(45\;\text{cm}\) Höhe. Ein Sensor misst den Schweredruck des Wassers an ihrer Unterseite. Leiter und Sensor sind vernachlässigbar.',
  werte=dict(rho_Fl='WASSER', A='pi*(1.4*m)**2'), teile=[
  t(r'Ist niemand auf der Insel, misst der Sensor \(0.80\;\text{kPa}\). Wie tief taucht sie ein?', r'\(h_e \approx 8.15\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Schweredruck nach der Tiefe umgestellt.</p>\[ p_S = \rho_{\text{Fl}} \cdot g \cdot h_e \]\[ h_e = \frac{p_S}{\rho_{\text{Fl}} \cdot g} \]\[ h_e = \frac{800\;\text{Pa}}{1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2} \]\[ h_e \approx 0.0815\;\text{m} = 8.15\;\text{cm} \]', 'tiefe(0.80*kPa, WASSER)', werte=dict(p_S='0.80*kPa', h_e='800*Pa/(WASSER*g)')),
  t(r'Wie gross ist die Masse der Insel?', r'\(m \approx 502\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Die Insel schwimmt, \(F_G = F_A\). Der Auftrieb ist hier die Kraft, mit der das Wasser von unten gegen die Unterseite drückt.</p>\[ m \cdot g = p_S \cdot A \]\[ A = \pi \cdot r^2 = \pi \cdot (1.40\;\text{m})^2 \approx 6.158\;\text{m}^2 \]\[ m = \frac{p_S \cdot A}{g} \]\[ m = \frac{800\;\text{Pa} \cdot 6.158\;\text{m}^2}{9.81\;\text{m/s}^2} \approx 502\;\text{kg} \]'
    r'<p>Mit \(m = \rho_{\text{Fl}} \cdot A \cdot h_e\) und der Eintauchtiefe aus a) kommt dasselbe heraus.</p>', 'WASSER*kreisflaeche(2.80*m)*tiefe(0.80*kPa, WASSER)', werte=dict(r='1.40*m', p_S='0.80*kPa', m='800*Pa*pi*(1.4*m)**2/g', h_e='800*Pa/(WASSER*g)', F_G='800*Pa*pi*(1.4*m)**2', F_A='800*Pa*pi*(1.4*m)**2'),
    figur_loesung=schwimmt(800 * math.pi * 1.4 ** 2 / G, 0.0155, koerper=(112, 22), fuell='#e8edf0')),
  t(r'Eine Gruppe klettert auf die Insel. Der Rand ragt jetzt noch \(28\;\text{cm}\) aus dem Wasser. Wie viel wiegt die Gruppe zusammen?', r'\(545\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Die ganze Masse ist so gross wie die Masse des verdrängten Wassers. Eingetaucht ist die Insel:</p>\[ h_e = 45\;\text{cm} - 28\;\text{cm} = 17\;\text{cm} \]\[ m_{\text{ges}} = \rho_{\text{Fl}} \cdot A \cdot h_e \]\[ m_{\text{ges}} = 1000\;\text{kg/m}^3 \cdot 6.158\;\text{m}^2 \cdot 0.17\;\text{m} \]\[ m_{\text{ges}} \approx 1046.8\;\text{kg} \]<p>Die Insel selbst abgezogen:</p>\[ 1046.8\;\text{kg} - 502.1\;\text{kg} \approx 545\;\text{kg} \]',
    '(saeule(WASSER, 45*cm - 28*cm) - 0.80*kPa)*kreisflaeche(2.80*m)/g', werte=dict(h_e='17*cm', m_ges='170*pi*1.4**2*kg')),
 ]),

 dict(id='dk8', abschnitt='D', kompetenz='4.5-5', stufe='kern', titel='Ballon in der Halle', lernen='schwimmen', figur=f_modellballon(),
  auftrag=r'Ein selbst gebauter Heissluftballon schwebt in einer Halle. Er enthält \(4.5\;\text{m}^3\) warme Luft, seine Hülle hat eine Masse von \(0.650\;\text{kg}\). Die Luft in der Halle hat eine Dichte von \(1.18\;\text{kg/m}^3\). Das Volumen der Hülle selbst ist vernachlässigbar.', beleg=r'Dichte der Luft: Richtwert',
  werte=dict(rho_L='1.18*kg/m**3', V='4.5*m**3', m_H='0.650*kg', F_A='1.18*4.5*kg*g', F_G='1.18*4.5*kg*g', rho_i='1.18*kg/m**3 - 0.65*kg/(4.5*m**3)'), teile=[
  t(r'Wie gross ist die Auftriebskraft?', r'\(F_A \approx 52.1\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Der Ballon verdrängt kühlere Luft. Das archimedische Prinzip gilt auch in Gasen, mit der Dichte der Luft aussen.</p>\[ F_A = \rho_L \cdot V \cdot g \]\[ F_A = 1.18\;\text{kg/m}^3 \cdot 4.5\;\text{m}^3 \cdot 9.81\;\text{m/s}^2 \]\[ F_A \approx 52.1\;\text{N} \]', 'auftrieb(1.18*kg/m**3, 4.5*m**3)'),
  t(r'Welche Dichte hat die warme Luft im Ballon?', r'\(\rho_i \approx 1.04\;\text{kg/m}^3\)',
    r'<p><strong>Ansatz:</strong> Beim Schweben trägt der Auftrieb die Hülle und die warme Luft.</p>\[ F_A = F_G \]\[ \rho_L \cdot V \cdot g = (m_H + \rho_i \cdot V) \cdot g \]<p>Der Ortsfaktor kürzt sich weg:</p>\[ \rho_i = \rho_L - \frac{m_H}{V} \]\[ \rho_i = 1.18\;\text{kg/m}^3 - \frac{0.650\;\text{kg}}{4.5\;\text{m}^3} \]\[ \rho_i \approx 1.04\;\text{kg/m}^3 \]'
    r'<p>Häufiger Fehler: die Masse der warmen Luft vergessen. Sie ist mit gut \(4.6\;\text{kg}\) viel grösser als die Masse der Hülle.</p>', '(1.18*kg/m**3*4.5*m**3 - 0.650*kg)/(4.5*m**3)', figur_loesung=schwimmt(1.18 * 4.5, 1.5, koerper=(84, 84), fuell='#f3d9a6', rund=True)),
  w(r'Man heizt noch etwas weiter. Dabei strömt unten warme Luft aus. Der Ballon …', ('steigt', 'schwebt weiter', 'sinkt'), 'steigt', r'<p>Das Volumen und damit der Auftrieb bleiben gleich. Im Ballon ist aber weniger Luft, also wird er leichter: Die Auftriebskraft ist jetzt grösser als die Gewichtskraft.</p>',
    "vergleich(1.18*4.5*kg*g, (0.650 + 1.00*4.5)*kg*g, ('steigt', 'schwebt weiter', 'sinkt'))"),
 ]),

 dict(id='dk9', abschnitt='D', kompetenz='4.5-5, 4.5-3', stufe='kern', titel='Luft in der Tauchweste', lernen='schwimmen', figur=f_taucherin(),
  auftrag=r'Eine Taucherin schwebt \(10\;\text{m}\) unter der Oberfläche. In ihrer weichen Weste ist etwas Luft. Durch eine Bewegung gerät sie einen Meter tiefer. An der Weste stellt sie nichts um. Die Wirkung des Atmens ist vernachlässigbar.', teile=[
  w(r'Das Volumen der Luft in der Weste wird …', GROSS, 'kleiner', r'<p>Tiefer unten ist der Druck des Wassers grösser. Er drückt die weiche Weste und die Luft darin zusammen.</p>', 'vergleich(1/(96*kPa + saeule(WASSER, 11*m)), 1/(96*kPa + saeule(WASSER, 10*m)))'),
  w(r'Die Auftriebskraft auf die Taucherin wird …', GROSS, 'kleiner', r'<p>Mit dem Volumen der Weste nimmt auch das verdrängte Volumen ab. Die Dichte des Wassers bleibt praktisch gleich.</p>', 'vergleich(1000*(80 + 4*194/204)*N, 1000*(80 + 4)*N)'),
  w(r'Was geschieht, wenn sie nichts unternimmt?', ('Sie steigt wieder auf 10 m.', 'Sie schwebt jetzt auf 11 m.', 'Sie sinkt weiter.'), 'Sie sinkt weiter.',
    r'<p>Bei \(10\;\text{m}\) waren Auftriebskraft und Gewichtskraft gleich gross. Jetzt ist der Auftrieb kleiner, die Masse aber gleich. Sie sinkt, und je tiefer sie kommt, desto kleiner wird der Auftrieb. Darum muss sie Luft in die Weste nachfüllen. Ein starrer Körper würde dagegen in jeder Tiefe schweben.</p>',
    "vergleich(80 + 4*194/204, 84, ('Sie steigt wieder auf 10 m.', 'Sie schwebt jetzt auf 11 m.', 'Sie sinkt weiter.'))"),
 ]),

 # ══ D: Vertiefung ════════════════════════════════════════════════════════════════════════════════
 dict(id='dv1', abschnitt='D', kompetenz='4.5-5', stufe='vertiefung', titel='Boje an der Kette', lernen='schiff', figur=f_boje(),
  auftrag=r'Eine zylindrische Boje mit \(0.25\;\text{m}^2\) Querschnitt und \(18\;\text{kg}\) Masse schwimmt aufrecht in einem See. Eine Stahlkette (\(7850\;\text{kg/m}^3\)) verbindet sie mit dem Anker. Die Wassertiefe ist im Bild verkürzt.', beleg=r'Dichte von Stahl: Richtwert', werte=dict(rho_Fl='WASSER', A='0.25*m**2', m='18*kg', h_e='18*kg/(250*kg/m)'), teile=[
  t(r'Wie tief taucht die Boje ohne Kette ein?', r'\(h_e = 7.2\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Beim Schwimmen ist \(F_A = F_G\). Der Ortsfaktor kürzt sich weg.</p>\[ \rho_{\text{Fl}} \cdot A \cdot h_e = m \]\[ h_e = \frac{m}{\rho_{\text{Fl}} \cdot A} \]\[ h_e = \frac{18\;\text{kg}}{1000\;\text{kg/m}^3 \cdot 0.25\;\text{m}^2} = 0.072\;\text{m} \]', 'eintauchen(18*kg, 0.25*m**2, WASSER)', werte=dict(F_A='18*kg*g', F_G='18*kg*g')),
  t(r'Von der Kette (\(4.3\;\text{kg}\) pro Meter) hängen \(8.0\;\text{m}\) an der Boje, der Rest liegt auf dem Grund. Wie tief taucht die Boje jetzt ein? Beachte, dass die Kette selbst auch unter Wasser ist.', r'\(h_e \approx 19.2\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Boje und hängende Kette zusammen verdrängen so viel Wasser, wie sie wiegen.</p>\[ \rho_{\text{Fl}} \cdot (A \cdot h_e + V_K) = m + m_K \]<p>Kette:</p>\[ m_K = 4.3\;\text{kg/m} \cdot 8.0\;\text{m} = 34.4\;\text{kg} \]\[ V_K = \frac{m_K}{\rho_K} = \frac{34.4\;\text{kg}}{7850\;\text{kg/m}^3} \]\[ V_K \approx 0.004382\;\text{m}^3 \]<p>Die Kette verdrängt \(4.382\;\text{kg}\) Wasser, den Rest muss die Boje verdrängen:</p>'
    r'\[ \rho_{\text{Fl}} \cdot A \cdot h_e = 18\;\text{kg} + 34.4\;\text{kg} - 4.382\;\text{kg} \]\[ \rho_{\text{Fl}} \cdot A \cdot h_e = 48.018\;\text{kg} \]\[ h_e = \frac{48.018\;\text{kg}}{1000\;\text{kg/m}^3 \cdot 0.25\;\text{m}^2} \approx 0.192\;\text{m} \]<p>Wer den Auftrieb der Kette vergisst, bekommt \(21.0\;\text{cm}\).</p>',
    'eintauchen(18*kg + 4.3*kg*8.0*(1 - WASSER/(7850*kg/m**3)), 0.25*m**2, WASSER)', werte=dict(m_K='34.4*kg', rho_K='7850*kg/m**3', V_K='34.4/7850*m**3', h_e='(52.4 - 34.4/7.85)/250*m')),
 ]),

 dict(id='dv2', abschnitt='D', kompetenz='4.5-5', stufe='vertiefung', titel='Messboje unter Wasser', lernen='archimedes', figur=f_messboje(),
  auftrag=r'In einem See misst eine Boje (\(60\;\text{l}\), \(14\;\text{kg}\)) unter Wasser die Temperatur. Ein Seil hält sie an einem Anker fest. Die Masse des Seils ist vernachlässigbar.', beleg=r'Dichte von Normalbeton: Richtwert', werte=dict(rho_Fl='WASSER', m='14*kg', V_K='60*liter', F_G='14*kg*g', F_A='60*kg*g', F_S='46*kg*g'), teile=[
  t(r'Mit welcher Kraft zieht die Boje am Seil?', r'\(F_S \approx 451\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Die Boje will aufsteigen, das Seil zieht sie nach unten. Nach oben wirkt nur der Auftrieb.</p>\[ F_A = F_G + F_S \]\[ F_S = \rho_{\text{Fl}} \cdot V_K \cdot g - m \cdot g \]<p>Mit \(60\;\text{l} = 0.060\;\text{m}^3\) verdrängt sie \(60\;\text{kg}\) Wasser:</p>\[ F_S = (60\;\text{kg} - 14\;\text{kg}) \cdot 9.81\;\text{m/s}^2 \]\[ F_S \approx 451\;\text{N} \]', 'auftrieb(WASSER, 60*liter) - 14*kg*g',
    figur_loesung=plan(14, (0, 0), {'F_G': (0, -14 * G), 'F_S': (0, -46 * G), 'F_Auf': (0, 60 * G)}, 0.17, koerper=(92, 92), boden=False, fuell='#e9b84a', rund=True, orte={'F_Auf': (-0.3, 0), 'F_G': (0.1, 0)}, links=('F_Auf',))),
  t(r'Wie schwer muss der Anker aus Beton (\(2400\;\text{kg/m}^3\)) mindestens sein, damit ihn die Boje nicht hochzieht?', r'\(m_A \approx 78.9\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall trägt das Seil den Anker. Auch er verdrängt Wasser, sein Auftrieb hilft beim Heben.</p>\[ m_A \cdot g = F_S + \rho_{\text{Fl}} \cdot V_A \cdot g \]<p>Das Seil zieht so stark wie die Gewichtskraft von \(46\;\text{kg}\). Mit \(V_A = \frac{m_A}{\rho_B}\) und ohne Ortsfaktor:</p>\[ m_A = 46\;\text{kg} + m_A \cdot \frac{\rho_{\text{Fl}}}{\rho_B} \]\[ m_A \cdot \left(1 - \frac{1000}{2400}\right) = 46\;\text{kg} \]\[ m_A = \frac{46\;\text{kg}}{1 - \frac{1000}{2400}} \approx 78.9\;\text{kg} \]',
    'suche(lambda M: M*g - auftrieb(WASSER, M/(2400*kg/m**3)), auftrieb(WASSER, 60*liter) - 14*kg*g, kg)', werte=dict(m_A='46*kg/(1 - 1000/2400)', V_A='46*kg/(1 - 1000/2400)/(2400*kg/m**3)', rho_B='2400*kg/m**3')),
  t(r'Durch ein Leck dringen \(5.0\;\text{l}\) Wasser in die Boje ein. Wie gross ist die Kraft im Seil jetzt?', r'\(F_S \approx 402\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Von aussen ist die Boje gleich gross wie vorher, der Auftrieb bleibt. Das Wasser im Innern macht sie aber um \(5.0\;\text{kg}\) schwerer.</p>\[ F_S = F_A - F_G \]\[ F_S = (60\;\text{kg} - 19\;\text{kg}) \cdot 9.81\;\text{m/s}^2 \]\[ F_S \approx 402\;\text{N} \]', 'auftrieb(WASSER, 60*liter) - 14*kg*g - 5.0*liter*WASSER*g', werte=dict(F_S='41*kg*g', F_G='19*kg*g', m='19*kg')),
 ]),

 dict(id='dv3', abschnitt='D', kompetenz='4.5-5', stufe='vertiefung', titel='Boot aus Beton', lernen='schiff', figur=f_betontrog(),
  auftrag=r'Lernende giessen einen Trog aus Beton (\(2400\;\text{kg/m}^3\)). Er ist aussen \(1.20\;\text{m}\) lang, \(0.80\;\text{m}\) breit und \(0.40\;\text{m}\) hoch. Wände und Boden sind \(5.0\;\text{cm}\) dick, oben ist er offen.', beleg=r'Dichte von Normalbeton: Richtwert',
  werte=dict(rho_Fl='WASSER', rho_K='2400*kg/m**3', V='(1.2*0.8*0.4 - 1.1*0.7*0.35)*m**3', m='2400*(1.2*0.8*0.4 - 1.1*0.7*0.35)*kg', A='1.2*0.8*m**2', h_e='2400*(1.2*0.8*0.4 - 1.1*0.7*0.35)/960*m'), teile=[
  t(r'Wie tief taucht der Trog in einem See ein? Schwimmt er?', r'\(h_e \approx 28.6\;\text{cm}\); er schwimmt, denn er ist \(40\;\text{cm}\) hoch.',
    r'<p><strong>Ansatz:</strong> zuerst die Masse, dann die Bedingung für das Schwimmen. Volumen des Betons gleich aussen minus innen:</p>\[ 1.20\;\text{m} \cdot 0.80\;\text{m} \cdot 0.40\;\text{m} = 0.384\;\text{m}^3 \]\[ 1.10\;\text{m} \cdot 0.70\;\text{m} \cdot 0.35\;\text{m} = 0.2695\;\text{m}^3 \]\[ V = 0.384\;\text{m}^3 - 0.2695\;\text{m}^3 = 0.1145\;\text{m}^3 \]\[ m = \rho_K \cdot V \]\[ m = 2400\;\text{kg/m}^3 \cdot 0.1145\;\text{m}^3 = 274.8\;\text{kg} \]<p>Schwimmen:</p>\[ m = \rho_{\text{Fl}} \cdot A \cdot h_e \]'
    r'\[ h_e = \frac{m}{\rho_{\text{Fl}} \cdot A} \]\[ h_e = \frac{274.8\;\text{kg}}{1000\;\text{kg/m}^3 \cdot 0.96\;\text{m}^2} \approx 0.286\;\text{m} \]<p>Beton ist dichter als Wasser. Der Trog schwimmt trotzdem, weil er mit seinem Hohlraum viel mehr Wasser verdrängt, als der Beton allein einnimmt.</p>',
    'eintauchen(2400*kg/m**3*(1.20*m*0.80*m*0.40*m - (1.20*m - 2*5.0*cm)*(0.80*m - 2*5.0*cm)*(0.40*m - 5.0*cm)), 1.20*m*0.80*m, WASSER)'),
  t(r'Bei einem Gewitter sammelt sich Regenwasser im Trog. Bei wie vielen Litern geht er unter? Er bleibt dabei waagrecht.', r'bei \(109\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall liegt der Rand gerade auf der Höhe des Seespiegels. Dann verdrängt der Trog sein ganzes äusseres Volumen, \(0.384\;\text{m}^3\).</p>\[ 1000\;\text{kg/m}^3 \cdot 0.384\;\text{m}^3 = 384\;\text{kg} \]<p>So viel darf der Trog mit dem Regenwasser zusammen wiegen:</p>\[ 384\;\text{kg} - 274.8\;\text{kg} = 109.2\;\text{kg} \]'
    r'<p>Das sind rund \(109\;\text{l}\). Sie stehen im Trog erst etwa \(14\;\text{cm}\) hoch.</p>', '1.20*m*0.80*m*0.40*m - 2400*kg/m**3*(1.20*m*0.80*m*0.40*m - (1.20*m - 2*5.0*cm)*(0.80*m - 2*5.0*cm)*(0.40*m - 5.0*cm))/WASSER'),
 ]),

 # ══ Anwendung ═══════════════════════════════════════════════════════════════════════════════════
 dict(id='w1', abschnitt='', kompetenz='4.5-3', stufe='anwendung', niveau='einfach', titel='Infusion', figur=f_infusion(),
  auftrag=r'Eine Infusion läuft nur in die Vene, wenn der Schweredruck der Flüssigkeit dort grösser ist als der Überdruck des Blutes. Dieser beträgt hier \(1.5\;\text{kPa}\). Die Lösung hat praktisch die Dichte von Wasser.', beleg=r'Überdruck in der Vene: frei gewählt', werte=dict(rho='WASSER'), teile=[
  t(r'Wie viel höher als die Einstichstelle muss der Flüssigkeitsspiegel im Beutel mindestens sein?', r'\(h \approx 15.3\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall sind beide Drücke gleich. Der Luftdruck wirkt auf den weichen Beutel und auf den Körper, er fällt weg.</p>\[ \rho \cdot g \cdot h = p_V \]\[ h = \frac{p_V}{\rho \cdot g} \]\[ h = \frac{1500\;\text{Pa}}{1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2} \approx 0.153\;\text{m} \]', 'tiefe(1.5*kPa, WASSER)', werte=dict(p_V='1.5*kPa', h='1.5*kPa/(WASSER*g)')),
  t(r'Der Spiegel liegt \(90\;\text{cm}\) höher als die Einstichstelle. Um wie viel ist der Schweredruck dort grösser als der Überdruck des Blutes, solange die Klemme am Schlauch zu ist?', r'um \(7.33\;\text{kPa}\)',
    r'<p><strong>Ansatz:</strong> Schweredruck der ruhenden Flüssigkeit minus Überdruck des Blutes.</p>\[ p_S = \rho \cdot g \cdot h \]\[ p_S = 1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 0.90\;\text{m} \]\[ p_S = 8829\;\text{Pa} \]\[ 8829\;\text{Pa} - 1500\;\text{Pa} = 7329\;\text{Pa} \approx 7.33\;\text{kPa} \]<p>Hängt man den Beutel höher, läuft die Infusion schneller.</p>', 'saeule(WASSER, 90*cm) - 1.5*kPa', werte=dict(h='90*cm', p_S='WASSER*g*90*cm')),
 ]),

 dict(id='w2', abschnitt='', kompetenz='4.5-5', stufe='anwendung', niveau='einfach', titel='Paddelboard', figur=f_board(),
  auftrag=r'Ein aufblasbares Paddelboard hat ein Volumen von \(280\;\text{l}\) und eine Masse von \(11\;\text{kg}\).', werte=dict(rho_Fl='WASSER', V_K='280*liter'), teile=[
  t(r'Eine Person mit \(78\;\text{kg}\) steht ruhig darauf. Welcher Anteil des Boards ist unter Wasser?', r'\(31.8\;\%\)',
    r'<p><strong>Ansatz:</strong> Board und Person schwimmen, \(F_A = F_G\). Die Masse des verdrängten Wassers ist so gross wie die ganze Masse.</p>\[ m = 11\;\text{kg} + 78\;\text{kg} = 89\;\text{kg} \]\[ V_e = \frac{m}{\rho_{\text{Fl}}} \]\[ V_e = \frac{89\;\text{kg}}{1000\;\text{kg/m}^3} = 0.089\;\text{m}^3 \]<p>Das sind \(89\;\text{l}\) von \(280\;\text{l}\):</p>\[ \frac{89\;\text{l}}{280\;\text{l}} \approx 31.8\;\% \]', '(11*kg + 78*kg)/WASSER/(280*liter)', werte=dict(m='89*kg', V_e='89*liter', F_A='89*kg*g', F_G='89*kg*g')),
  t(r'Wie viele Kinder mit je \(32\;\text{kg}\) trägt das Board, ohne ganz unterzugehen?', r'\(8\) Kinder',
    r'<p><strong>Ansatz:</strong> Ganz eingetaucht verdrängt das Board \(280\;\text{l}\), also \(280\;\text{kg}\) Wasser. Davon braucht es \(11\;\text{kg}\) für sich selbst.</p>\[ 280\;\text{kg} - 11\;\text{kg} = 269\;\text{kg} \]\[ \frac{269\;\text{kg}}{32\;\text{kg}} \approx 8.41 \]'
    r'<p>Acht Kinder trägt es knapp, neun nicht. In Wirklichkeit kippt es vorher.</p>', 'huebe(280*liter*WASSER - 11*kg, 32*kg) - 1', genau=True),
 ]),

 dict(id='w3', abschnitt='', kompetenz='4.5-3', stufe='anwendung', niveau='mittel', titel='Schleusentor', figur=f_schleuse(),
  auftrag=r'Ein senkrechtes Schleusentor ist \(6.0\;\text{m}\) breit. Auf der einen Seite steht das Wasser \(4.2\;\text{m}\) hoch, auf der anderen \(1.5\;\text{m}\). Der Luftdruck wirkt auf beiden Seiten gleich und fällt weg.', werte=dict(rho='WASSER', b='6.0*m'), teile=[
  t(r'Wie gross ist die Kraft des Wassers auf der tieferen Seite? Überlege zuerst, wie gross der Schweredruck im Durchschnitt ist.', r'\(F_1 \approx 519\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Der Schweredruck nimmt von null an der Oberfläche gleichmässig bis zum Boden zu. Im Durchschnitt ist er halb so gross wie am Boden.</p>\[ p_m = \frac{1}{2} \cdot \rho \cdot g \cdot h_1 \]\[ p_m = \frac{1}{2} \cdot 1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 4.2\;\text{m} \]\[ p_m = 20\,601\;\text{Pa} \]\[ F_1 = p_m \cdot b \cdot h_1 \]\[ F_1 = 20\,601\;\text{Pa} \cdot 6.0\;\text{m} \cdot 4.2\;\text{m} \]\[ F_1 \approx 519\;\text{kN} \]', 'tor(WASSER, 4.2*m, 6.0*m)',
    werte=dict(h_1='4.2*m', p_m='0.5*WASSER*g*4.2*m', F_1='0.5*WASSER*g*(4.2*m)**2*6*m')),
  t(r'Mit welcher Kraft drückt das Wasser das Tor insgesamt zur flacheren Seite?', r'\(F \approx 453\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Das Wasser auf der flacheren Seite drückt zurück. Mit derselben Überlegung wie in a):</p>\[ F_2 = \frac{1}{2} \cdot \rho \cdot g \cdot h_2 \cdot b \cdot h_2 \]\[ F_2 = 7357.5\;\text{Pa} \cdot 6.0\;\text{m} \cdot 1.5\;\text{m} \approx 66.2\;\text{kN} \]\[ F = F_1 - F_2 \]\[ F = 519.1\;\text{kN} - 66.2\;\text{kN} \approx 453\;\text{kN} \]<p>Das entspricht der Gewichtskraft von rund \(46\;\text{t}\).</p>', 'tor(WASSER, 4.2*m, 6.0*m) - tor(WASSER, 1.5*m, 6.0*m)',
    werte=dict(h_2='1.5*m', F_1='0.5*WASSER*g*(4.2*m)**2*6*m', F_2='0.5*WASSER*g*(1.5*m)**2*6*m', F='0.5*WASSER*g*((4.2*m)**2 - (1.5*m)**2)*6*m')),
  w(r'Auf einer Seite steigt das Wasser auf die doppelte Höhe. Die Kraft dieser Seite auf das Tor wird …', FAKTOR[1:5], 'viermal so gross', r'<p>Es verdoppelt sich der durchschnittliche Druck und dazu die benetzte Fläche: \(2 \cdot 2 = 4\).</p>', 'vielfach(tor(WASSER, 3.0*m, 6.0*m)/(1*N), tor(WASSER, 1.5*m, 6.0*m)/(1*N))'),
 ]),

 dict(id='w4', abschnitt='', kompetenz='4.5-5, 4.5-3', stufe='anwendung', niveau='mittel', titel='Bergung im See', figur=f_roller(),
  auftrag=r'Taucher bergen einen Motorroller (\(120\;\text{kg}\)) aus einem See. Seine Teile verdrängen zusammen \(35\;\text{l}\) Wasser. Der Luftdruck beträgt \(960\;\text{hPa}\). Masse und Volumen der leeren Hülle des Hebesacks sind vernachlässigbar.', werte=dict(rho_Fl='WASSER', m='120*kg', V_K='35*liter'), teile=[
  t(r'Welche Kraft braucht es, um den Roller unter Wasser langsam vom Grund zu heben?', r'\(F \approx 834\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Der Auftrieb des Rollers hilft mit.</p>\[ F = F_G - F_A \]\[ F = m \cdot g - \rho_{\text{Fl}} \cdot V_K \cdot g \]<p>Er verdrängt \(35\;\text{l} = 0.035\;\text{m}^3\), das sind \(35\;\text{kg}\) Wasser:</p>\[ F = (120\;\text{kg} - 35\;\text{kg}) \cdot 9.81\;\text{m/s}^2 \]\[ F \approx 834\;\text{N} \]', '120*kg*g - auftrieb(WASSER, 35*liter)', werte=dict(F='85*kg*g', F_G='120*kg*g', F_A='35*kg*g')),
  t(r'Wie viele Liter Luft müssen im Hebesack sein? Die Masse der Luft ist vernachlässigbar.', r'\(85\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> Der Auftrieb des Sacks muss die Kraft aus a) aufbringen.</p>\[ \rho_{\text{Fl}} \cdot V \cdot g = F \]\[ V = \frac{F}{\rho_{\text{Fl}} \cdot g} \]\[ V = \frac{833.85\;\text{N}}{1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2} = 0.085\;\text{m}^3 \]<p>Beim Aufsteigen dehnt sich die Luft aus. Der Roller würde immer schneller, wenn man keine Luft abliesse.</p>', 'suche(lambda V: WASSER*V*g, 120*kg*g - auftrieb(WASSER, 35*liter), liter)', werte=dict(F='85*kg*g', V='85*liter')),
  t(r'Die Luft kommt aus einer Flasche. Wie gross muss der Gesamtdruck der Luft in der Flasche mindestens sein, damit sie in \(12\;\text{m}\) Tiefe in den Sack strömt?', r'\(p \approx 2.14\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Sie muss gegen den Gesamtdruck in dieser Tiefe ankommen.</p>\[ p = p_0 + \rho \cdot g \cdot h \]<p>Schweredruck:</p>\[ 1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 12\;\text{m} = 117\,720\;\text{Pa} \]\[ p = 96\,000\;\text{Pa} + 117\,720\;\text{Pa} \]\[ p = 213\,720\;\text{Pa} \approx 2.14\;\text{bar} \]', '960*hPa + saeule(WASSER, 12*m)', werte=dict(p_0='960*hPa', rho='WASSER', h='12*m', p='960*hPa + WASSER*g*12*m')),
 ]),

 dict(id='w5', abschnitt='', kompetenz='4.5-5', stufe='anwendung', niveau='anspruchsvoll', titel='Messballon', figur=f_wetterballon(),
  auftrag=r'An einem Wintertag bei \(0\;°\text{C}\) steigt ein Messballon auf. Die Luft hat eine Dichte von \(1.29\;\text{kg/m}^3\), das Helium im Ballon \(0.18\;\text{kg/m}^3\). Die leere Hülle wiegt \(0.80\;\text{kg}\), die Sonde \(1.2\;\text{kg}\). Die Volumen von Hülle und Sonde sind vernachlässigbar.', beleg=r'Dichten von Luft und Helium: Richtwerte',
  werte=dict(rho_L='1.29*kg/m**3', rho_H='0.18*kg/m**3', m_0='2.0*kg'), teile=[
  t(r'Wie viel Helium braucht es mindestens, damit der Ballon die Sonde trägt?', r'\(V \approx 1.80\;\text{m}^3\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall schwebt der Ballon, \(F_A = F_G\). Zur Gewichtskraft gehört auch das Helium. Hülle und Sonde wiegen zusammen \(m_0 = 2.0\;\text{kg}\).</p>\[ \rho_L \cdot V \cdot g = (m_0 + \rho_H \cdot V) \cdot g \]\[ (\rho_L - \rho_H) \cdot V = m_0 \]\[ V = \frac{m_0}{\rho_L - \rho_H} \]\[ V = \frac{2.0\;\text{kg}}{1.29\;\text{kg/m}^3 - 0.18\;\text{kg/m}^3} \]\[ V \approx 1.80\;\text{m}^3 \]'
    r'<p>Ein Kubikmeter Helium trägt also rund \(1.1\;\text{kg}\).</p>', 'suche(lambda V: 1.29*kg/m**3*V*g - 0.18*kg/m**3*V*g, 0.80*kg*g + 1.2*kg*g, m**3)', werte=dict(V='2*kg/(1.11*kg/m**3)', F_A='1.29*2/1.11*kg*g', F_G='1.29*2/1.11*kg*g')),
  t(r'Der Ballon wird mit \(2.6\;\text{m}^3\) Helium gefüllt. Mit welcher Beschleunigung steigt er unmittelbar nach dem Loslassen? Die Luft, die er mitbewegt, ist vernachlässigbar.', r'\(a \approx 3.52\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz der Dynamik für Hülle, Sonde und Helium zusammen, positiv ist nach oben. Am Anfang ist das Tempo null, es gibt noch keinen Luftwiderstand.</p>\[ F_A - F_G = m_{\text{ges}} \cdot a \]\[ m_{\text{ges}} = 2.0\;\text{kg} + 0.18\;\text{kg/m}^3 \cdot 2.6\;\text{m}^3 \]\[ m_{\text{ges}} = 2.468\;\text{kg} \]'
    r'\[ F_A = 1.29\;\text{kg/m}^3 \cdot 2.6\;\text{m}^3 \cdot 9.81\;\text{m/s}^2 \]\[ F_A \approx 32.90\;\text{N} \]\[ F_G = 2.468\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 24.21\;\text{N} \]\[ a = \frac{32.90\;\text{N} - 24.21\;\text{N}}{2.468\;\text{kg}} \approx 3.52\;\text{m/s}^2 \]',
    'g*(1.29*kg/m**3*2.6*m**3/(0.80*kg + 1.2*kg + 0.18*kg/m**3*2.6*m**3) - 1)', werte=dict(V='2.6*m**3', m_ges='2.468*kg', F_A='1.29*2.6*kg*g', F_G='2.468*kg*g', a='g*(1.29*2.6/2.468 - 1)'), platz=60,
    figur_loesung=plan(2.468, (0, (1.29 * 2.6 / 2.468 - 1) * G), {'F_G': (0, -2.468 * G), 'F_Auf': (0, 1.29 * 2.6 * G)}, 2.6, koerper=(76, 76), boden=False, fuell='#f6f1e2', rund=True, orte=NEBEN, links=('F_Auf',))),
 ]),

 dict(id='w6', abschnitt='', kompetenz='4.5-5, 4.5-2', stufe='anwendung', niveau='anspruchsvoll', titel='Schwimmer im Spülkasten', figur=f_spuelkasten(),
  auftrag=r'Im Spülkasten verschliesst ein Hebel die Wasserdüse, sobald der Schwimmer weit genug ins Wasser taucht. Die runde Düse hat \(6.0\;\text{mm}\) Durchmesser, der Überdruck in der Leitung beträgt \(4.0\;\text{bar}\). Der zylinderförmige Schwimmer hat \(60\;\text{g}\) Masse und \(10\;\text{cm}\) Durchmesser. Neben dem Drehpunkt des waagrechten Hebels liegen die Düse (\(2.0\;\text{cm}\)) und der Schwimmer (\(18\;\text{cm}\)). Die Masse des Hebels ist vernachlässigbar.',
  werte=dict(rho_Fl='WASSER', l_1='2.0*cm', l_2='18*cm', m='60*gramm', F_1='4*bar*pi*(3*mm)**2', F_2='4*bar*pi*(3*mm)**2/9', F_A='4*bar*pi*(3*mm)**2/9 + 60*gramm*g'), teile=[
  t(r'Mit welcher Kraft drückt das Wasser aus der Leitung auf die Dichtung?', r'\(F_1 \approx 11.3\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Überdruck mal Querschnitt der Düse.</p>\[ F_1 = p \cdot \pi \cdot r^2 \]\[ F_1 = 400\,000\;\text{Pa} \cdot \pi \cdot (0.0030\;\text{m})^2 \]\[ F_1 \approx 11.3\;\text{N} \]', '4.0*bar*kreisflaeche(6.0*mm)', werte=dict(p='4.0*bar', r='3.0*mm')),
  t(r'Wie viele Kubikzentimeter des Schwimmers müssen eingetaucht sein, damit die Düse gerade zu bleibt?', r'\(V_e \approx 188\;\text{cm}^3\)',
    r'<p><strong>Ansatz:</strong> Am Hebel sind beide Produkte aus Kraft und Hebelarm gleich gross. Der Schwimmer muss am langen Arm nach oben drücken mit:</p>\[ F_2 = F_1 \cdot \frac{l_1}{l_2} \]\[ F_2 = 11.31\;\text{N} \cdot \frac{2.0\;\text{cm}}{18\;\text{cm}} \approx 1.257\;\text{N} \]<p>Der Auftrieb muss dazu noch den Schwimmer selbst tragen:</p>\[ F_A = F_2 + m \cdot g \]\[ F_A = 1.257\;\text{N} + 0.060\;\text{kg} \cdot 9.81\;\text{m/s}^2 \]\[ F_A \approx 1.845\;\text{N} \]'
    r'\[ V_e = \frac{F_A}{\rho_{\text{Fl}} \cdot g} \]\[ V_e = \frac{1.845\;\text{N}}{1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2} \]\[ V_e \approx 1.88 \cdot 10^{-4}\;\text{m}^3 = 188\;\text{cm}^3 \]', '(4.0*bar*kreisflaeche(6.0*mm)*(2.0*cm)/(18*cm)/g + 60*gramm)/WASSER', werte=dict(V_e='(4*bar*pi*(3*mm)**2/9/g + 60*gramm)/WASSER'), platz=45),
  t(r'Nachts steigt der Überdruck in der Leitung auf \(6.0\;\text{bar}\). Um wie viele Millimeter steht das Wasser im Kasten dann höher?', r'um \(8.15\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Die Gewichtskraft des Schwimmers bleibt gleich. Nur die zusätzliche Kraft an der Düse braucht mehr Auftrieb. Sie gehört zum zusätzlichen Druck von \(2.0\;\text{bar}\), der Hälfte von vorher:</p>\[ \Delta F = \frac{1.257\;\text{N}}{2} \approx 0.628\;\text{N} \]<p>Der Schwimmer taucht um \(\Delta h\) tiefer ein:</p>\[ \rho_{\text{Fl}} \cdot \pi \cdot r^2 \cdot \Delta h \cdot g = \Delta F \]'
    r'\[ \Delta h = \frac{\Delta F}{\rho_{\text{Fl}} \cdot \pi \cdot r^2 \cdot g} \]\[ \pi \cdot (0.050\;\text{m})^2 \approx 0.007854\;\text{m}^2 \]\[ \Delta h = \frac{0.628\;\text{N}}{1000\;\text{kg/m}^3 \cdot 0.007854\;\text{m}^2 \cdot 9.81\;\text{m/s}^2} \]\[ \Delta h \approx 0.00815\;\text{m} = 8.15\;\text{mm} \]',
    'eintauchen((6.0*bar - 4.0*bar)*kreisflaeche(6.0*mm)*(2.0*cm)/(18*cm)/g, kreisflaeche(10*cm), WASSER)', werte=dict(r='5.0*cm', DF='4*bar*pi*(3*mm)**2/18', Dh='4*bar*pi*(3*mm)**2/18/(WASSER*pi*(5*cm)**2*g)'), platz=40),
 ]),

 # ══ Zusatz ══════════════════════════════════════════════════════════════════════════════════════
 dict(id='z1', abschnitt='', kompetenz='4.5-5', stufe='zusatz', titel='Zwischen zwei Flüssigkeiten', figur=f_schichten(),
  auftrag=r'Zwei Flüssigkeiten mischen sich nicht: Die obere hat die Dichte \(\rho_1\), die untere \(\rho_2\). Ein Quader mit der Höhe \(H\) und der Dichte \(\rho_K\) schwebt an ihrer Grenze. Der Teil \(x\) seiner Höhe liegt in der unteren Flüssigkeit.', beleg=r'Dichten von Heizöl und Polyethylen: Richtwerte',
  werte=dict(rho_1='845*kg/m**3', rho_2='1000*kg/m**3', rho_K='950*kg/m**3', H='10*cm', x='(10*cm)*105/155', A='4*cm**2', F_1='845*kg/m**3*4*cm**2*(10*cm*50/155)*g', F_2='1000*kg/m**3*4*cm**2*(10*cm*105/155)*g', F_G='950*kg/m**3*4*cm**2*10*cm*g'), probe=['rho_1', 'rho_2', 'rho_K', 'H', 'A'], teile=[
  t(r'Leite eine Formel für \(x\) her.', r'\(x = H \cdot \frac{\rho_K - \rho_1}{\rho_2 - \rho_1}\)',
    r'<p><strong>Ansatz:</strong> Beide Flüssigkeiten werden verdrängt. Ihre Auftriebskräfte tragen zusammen den Quader mit der Grundfläche \(A\).</p>\[ F_1 + F_2 = F_G \]\[ F_1 = \rho_1 \cdot A \cdot (H - x) \cdot g \]\[ F_2 = \rho_2 \cdot A \cdot x \cdot g \]\[ F_G = \rho_K \cdot A \cdot H \cdot g \]<p>Eingesetzt, \(A\) und \(g\) kürzen sich weg:</p>\[ \rho_1 \cdot (H - x) + \rho_2 \cdot x = \rho_K \cdot H \]'
    r'\[ (\rho_2 - \rho_1) \cdot x = (\rho_K - \rho_1) \cdot H \]\[ x = H \cdot \frac{\rho_K - \rho_1}{\rho_2 - \rho_1} \]<p>Kontrolle: Für \(\rho_K = \rho_2\) wird \(x = H\), der Quader ist ganz in der unteren Flüssigkeit. Ist oben Luft (\(\rho_1\) fast null), bleibt die bekannte Regel: Der eingetauchte Anteil ist das Verhältnis der Dichten.</p>'.replace(r'Für \(\rho_K = \rho_2\) wird \(x = H\), der Quader ist', r'Ist der Quader so dicht wie die untere Flüssigkeit, wird der Bruch 1, er ist'),
    'suche(lambda x: 845*kg/m**3*(10*cm - x) + 1000*kg/m**3*x, 950*kg/m**3*10*cm, m, 1)'),
  t(r'Ein Quader aus Polyethylen (\(950\;\text{kg/m}^3\)) schwebt zwischen Heizöl (\(845\;\text{kg/m}^3\)) und Wasser. Welcher Anteil seiner Höhe liegt im Wasser?', r'\(67.7\;\%\)',
    r'<p><strong>Ansatz:</strong> Formel aus a), durch \(H\) geteilt.</p>\[ \frac{x}{H} = \frac{\rho_K - \rho_1}{\rho_2 - \rho_1} \]\[ \frac{x}{H} = \frac{950\;\text{kg/m}^3 - 845\;\text{kg/m}^3}{1000\;\text{kg/m}^3 - 845\;\text{kg/m}^3} \]\[ \frac{x}{H} \approx 67.7\;\% \]<p>Ohne Öl darüber wären es \(95\;\%\). Das Öl hebt den Quader an.</p>', '(950*kg/m**3 - 845*kg/m**3)/(WASSER - 845*kg/m**3)'),
 ]),

 dict(id='z2', abschnitt='', kompetenz='4.5-5', stufe='zusatz', titel='Steine über Bord', figur=f_kahn(),
  auftrag=r'Ein Kahn liegt in einer Schleusenkammer, beide Tore sind geschlossen. Er lädt seine Steine (Masse \(m\), Dichte \(\rho_K\)) ins Wasser ab.', beleg=r'Dichte der Steine: frei gewählt',
  werte=dict(rho_W='WASSER', rho_K='2600*kg/m**3', m='80*t', V_1='(80*t)/WASSER', V_2='80*t/(2600*kg/m**3)', DV='80*m**3 - 80*t/(2600*kg/m**3)'), probe=['rho_K', 'm'], teile=[
  t(r'Steigt oder sinkt der Wasserspiegel? Um welches Volumen \(\Delta V\) ändert sich das verdrängte Wasser? Leite eine Formel her.', r'Er sinkt: \(\Delta V = m \cdot \left(\frac{1}{\rho_W} - \frac{1}{\rho_K}\right)\) weniger',
    r'<p><strong>Ansatz:</strong> verdrängtes Volumen vorher und nachher vergleichen. Im Kahn schwimmen die Steine mit. Für sie verdrängt der Kahn so viel Wasser, wie sie wiegen:</p>\[ V_1 = \frac{m}{\rho_W} \]<p>Auf dem Grund verdrängen sie nur noch ihr eigenes Volumen:</p>\[ V_2 = \frac{m}{\rho_K} \]\[ \Delta V = V_1 - V_2 \]\[ \Delta V = m \cdot \left(\frac{1}{\rho_W} - \frac{1}{\rho_K}\right) \]'
    r'<p>Steine sind dichter als Wasser, also ist \(V_2\) kleiner als \(V_1\). Es wird weniger Wasser verdrängt, und der Spiegel sinkt.</p>', '80*t/WASSER - 80*t/(2600*kg/m**3)'),
  t(r'Es sind \(80\;\text{t}\) Steine mit \(2600\;\text{kg/m}^3\). Die Kammer ist \(40\;\text{m}\) lang und \(9.0\;\text{m}\) breit. Um wie viel ändert sich der Wasserstand?', r'\(13.7\;\text{cm}\) tiefer',
    r'<p><strong>Ansatz:</strong> Das Volumen aus a) verteilt sich auf die ganze Fläche der Kammer.</p>\[ V_1 = \frac{80\,000\;\text{kg}}{1000\;\text{kg/m}^3} = 80\;\text{m}^3 \]\[ V_2 = \frac{80\,000\;\text{kg}}{2600\;\text{kg/m}^3} \approx 30.77\;\text{m}^3 \]\[ \Delta V = 80\;\text{m}^3 - 30.77\;\text{m}^3 = 49.23\;\text{m}^3 \]\[ \Delta h = \frac{\Delta V}{A} \]\[ \Delta h = \frac{49.23\;\text{m}^3}{40\;\text{m} \cdot 9.0\;\text{m}} \approx 0.137\;\text{m} \]',
    '(80*t/WASSER - 80*t/(2600*kg/m**3))/(40*m*9.0*m)', werte=dict(A='40*m*(9*m)', Dh='(80*m**3 - 80*t/(2600*kg/m**3))/(360*m**2)')),
 ]),

 dict(id='z3', abschnitt='', kompetenz='4.5-3, 4.5-2', stufe='zusatz', titel='Luft über uns',
  auftrag=r'Auf Meereshöhe beträgt der Luftdruck \(1013\;\text{hPa}\). Etwa alle \(5500\;\text{m}\) nach oben halbiert er sich.', beleg=r'Halbierung des Luftdrucks: Richtwert; Kabinendruck frei gewählt', teile=[
  t(r'Wie viele Tonnen Luft stehen auf Meereshöhe über einer Fläche von \(1\;\text{m}^2\)?', r'\(m \approx 10.3\;\text{t}\)',
    r'<p><strong>Ansatz:</strong> Der Luftdruck ist die Gewichtskraft der ganzen Luftsäule, geteilt durch die Fläche.</p>\[ p_0 = \frac{m \cdot g}{A} \]\[ m = \frac{p_0 \cdot A}{g} \]\[ m = \frac{101\,300\;\text{Pa} \cdot 1\;\text{m}^2}{9.81\;\text{m/s}^2} \]\[ m \approx 10\,326\;\text{kg} \approx 10.3\;\text{t} \]<p>So viel wie eine gut \(10\;\text{m}\) hohe Wassersäule auf derselben Fläche.</p>', 'suche(lambda M: M*g/(1*m**2), 1013*hPa, t)', werte=dict(p_0='1013*hPa', A='1*m**2', m='1013*hPa*(1*m**2)/g')),
  t(r'Welcher Anteil dieser Luft liegt tiefer als \(11\,000\;\text{m}\)?', r'\(75\;\%\)',
    r'<p><strong>Ansatz:</strong> Der Luftdruck in einer bestimmten Höhe kommt nur von der Luft darüber. \(11\,000\;\text{m}\) sind zweimal \(5500\;\text{m}\), der Druck halbiert sich zweimal:</p>\[ \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4} \]<p>Über \(11\,000\;\text{m}\) liegt also ein Viertel der Luft, darunter liegen drei Viertel. Luft lässt sich zusammendrücken, darum ist sie unten viel dichter.</p>', '1 - 0.5**(11000/5500)'),
  t(r'Ein Flugzeug fliegt in \(11\,000\;\text{m}\) Höhe, in der Kabine herrschen \(800\;\text{hPa}\). Welche Kraft drückt ein Fenster mit \(800\;\text{cm}^2\) Fläche nach aussen?', r'\(F \approx 4.37\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Zuerst der Druck aussen, ein Viertel von \(1013\;\text{hPa}\), dann der Druckunterschied mal die Fläche.</p>\[ p_a = \frac{1013\;\text{hPa}}{4} \approx 253.3\;\text{hPa} \]\[ F = (p_i - p_a) \cdot A \]<p>Mit \(800\;\text{cm}^2 = 0.080\;\text{m}^2\):</p>\[ F = (80\,000\;\text{Pa} - 25\,325\;\text{Pa}) \cdot 0.080\;\text{m}^2 \]\[ F \approx 4.37\;\text{kN} \]'
    r'<p>Das ist die Gewichtskraft von rund \(450\;\text{kg}\) auf ein kleines Fenster.</p>', '(800*hPa - 1013*hPa*0.5**(11000/5500))*(800*cm**2)', werte=dict(p_i='800*hPa', p_a='1013*hPa/4', A='800*cm**2', F='(800*hPa - 1013*hPa/4)*800*cm**2')),
 ]),

 dict(id='z4', abschnitt='', kompetenz='4.5-5', stufe='zusatz', titel='Schmelzendes Eis', figur=f_eis(),
  auftrag=r'Ein Eisblock aus gefrorenem Süsswasser schwimmt in einem Becken und schmilzt. Das Schmelzwasser hat eine Dichte von \(1000\;\text{kg/m}^3\).', beleg=r'Dichte von Meerwasser: Richtwert', teile=[
  t(r'Im Becken ist Süsswasser. Zeige, dass sich der Wasserspiegel nicht ändert.', r'Das Schmelzwasser füllt genau das Volumen, das der Eisblock vorher verdrängt hat.',
    r'<p><strong>Ansatz:</strong> Das Eis hat die Masse \(m\). Solange es schwimmt, ist die Masse des verdrängten Wassers gleich gross:</p>\[ V_e = \frac{m}{\rho_W} \]<p>Nach dem Schmelzen ist aus dem Eis Wasser mit derselben Masse geworden. Sein Volumen ist:</p>\[ V_S = \frac{m}{\rho_W} \]\[ V_S = V_e \]<p>Das Schmelzwasser passt genau in die Lücke, die das Eis hinterlässt. Die Dichte des Eises braucht man nicht: Sie bestimmt nur, wie viel aus dem Wasser ragt.</p>',
    'abs(schmelzen(WASSER).v) < 1e-9', werte=dict(m='500*kg + 0*kg', rho_W='WASSER', V_e='(500*kg)/WASSER', V_S='(500*kg)/WASSER')),
  t(r'Im Becken ist Meerwasser (\(1025\;\text{kg/m}^3\)), und das Eis hat eine Masse von \(1.00\;\text{t}\). Um wie viele Liter ist das Schmelzwasser grösser als das Volumen, das das Eis verdrängt hat?', r'um \(24.4\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> Verdrängt wird jetzt Meerwasser, das Schmelzwasser ist aber Süsswasser.</p>\[ V_e = \frac{1000\;\text{kg}}{1025\;\text{kg/m}^3} \approx 0.9756\;\text{m}^3 \]\[ V_S = \frac{1000\;\text{kg}}{1000\;\text{kg/m}^3} = 1\;\text{m}^3 \]\[ V_S - V_e = 1\;\text{m}^3 - 0.9756\;\text{m}^3 \]\[ V_S - V_e \approx 0.0244\;\text{m}^3 = 24.4\;\text{l} \]<p>Der Spiegel steigt also ganz wenig, wenn schwimmendes Eis im Meer schmilzt. Viel mehr steigt er durch Eis, das vom Land ins Meer gelangt.</p>',
    'schmelzen(1025*kg/m**3, 1.00*t)', werte=dict(V_e='1000/1025*m**3', V_S='1*m**3 + 0*m**3')),
 ]),
]
