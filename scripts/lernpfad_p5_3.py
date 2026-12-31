r"""Lernpfad 5.3 Wärmeausdehnung: nur die Aufgaben. Darstellung: scripts/build-lernpfade.py, Bausteine der Figuren: scripts/lernpfad_figuren.py und hier,
Nachrechnung: scripts/verify_lernpfade.py. Felder je Aufgabe und Teil: Kopf von lernpfad_p4_2.py.

Eigene Aufgaben: Nichts aus Lehrbüchern oder Sammlungen übernehmen (öffentliches Repo) und keine Zahlen aus Themenseite,
Leitprogramm, Präsentation oder Kompetenzmatrix wiederholen.

Zeichen wie auf der Themenseite: alpha (Länge), gamma (Volumen), für feste Körper gamma = 3 alpha. p ist immer der absolute Druck,
p_ü der Überdruck, p_0 der Luftdruck. Jede Gasaufgabe sagt, dass die Gasmenge gleich bleibt. Gerechnet wird nur mit p V / T bei
gleicher Gasmenge, nicht mit Stoffmenge und Gaskonstante. Umrechnungen in Kelvin sind Zahlenwertgleichungen.
pruefung rechnet in kleinen Schritten oder mit Halbierungssuche, der Lösungsweg mit der umgestellten Formel.
"""
import math
import random

from lernpfad_bild import BLAU, ORANGE, ROT
from lernpfad_einheiten import NULLPUNKT, K, Pa, Q, kg, m
from lernpfad_figuren import FEIN, FLAECHE, GRAU, GRUEN, HOLZ, TINTE, boden, graph, kreis, linie, mass, mass_senkrecht, pfeil, recht, spitze, svg, text, z, zeichen
from lernpfad_p5_1 import teilchen, verstreut

SKIZZE = False                                                    # keine Kräfte in diesem Teilgebiet

SEITE = dict(
    datei='lernpfade/ausdehnung.html', nr='5.3', titel='Wärmeausdehnung', matrix=['5.3'],
    vorwissen=r'Celsius in Kelvin umrechnen, Formeln umstellen, Volumen in Litern und Kubikmetern, Druck in Pascal und Bar.',
    praesentation=[('praesentationen/thermodynamik.html', 'Präsentation Thermodynamik')],
    vorlink=('Umrechnen und Temperaturdifferenz', 'themen/p5-1-temperatur.html#umrechnen'),
    vorher='Schreib zuerst auf, welche Grössen gleich bleiben, und schätze, ob das Ergebnis grösser oder kleiner wird.',
    skizzen=r'<strong>Figuren:</strong> Längenänderungen sind in Wirklichkeit meist so klein, dass man sie im Bild nicht sähe. Sie sind darum stark übertrieben gezeichnet.',
    rechnen=r'\(T\,[\text{K}] = \vartheta\,[°\text{C}] + 273.15\). Für feste Körper gilt \(\gamma = 3 \cdot \alpha\). Alle Gase sind ideale Gase. \(p\) ist der absolute Druck, \(p_{\text{ü}}\) der Überdruck gegenüber dem Luftdruck \(p_0\). In den Gasgleichungen stehen absoluter Druck und Temperatur in Kelvin.',
    druck=r'\(T\,[\text{K}] = \vartheta\,[°\text{C}] + 273.15\); feste Körper \(\gamma = 3 \cdot \alpha\); \(p\) absoluter Druck, \(p_{\text{ü}}\) Überdruck',
)

# lernen: Folien der Präsentation. themenseite, werkzeuge, simulationen: Ziele aus der Kompetenzmatrix (kompetenzen_lg5.py).
T5 = 'themen/p5-3-waermeausdehnung.html'
W5 = 'werkzeuge/ausdehnung-und-gase.html'
ABSCHNITTE = [
    dict(id='A', titel='Längenausdehnung',
         kurz=r'Beim Erwärmen schwingen die Teilchen stärker und brauchen mehr Platz. Ein Stab wird um \(\Delta l = \alpha \cdot l_0 \cdot \Delta T\) länger. Der Längenausdehnungskoeffizient \(\alpha\) hängt vom Stoff ab. Beim Abkühlen ist \(\Delta T\) negativ, der Stab wird kürzer.',
         lernen=[7, 10], themenseite=[T5 + '#laenge'], werkzeuge=[W5 + '#aufgabe-ausdehnung', 'werkzeuge/einheitentrainer.html#aufgabe-laenge:mm.cm.m.km-volumen:cm3.ml.l.dm3.m3'],
         simulationen=['simulationen/waerme-3d.html#bruecke']),
    dict(id='B', titel='Volumenausdehnung',
         kurz=r'Für das Volumen gilt \(\Delta V = \gamma \cdot V_0 \cdot \Delta T\). Bei festen Körpern ist \(\gamma = 3 \cdot \alpha\), bei Flüssigkeiten steht \(\gamma\) direkt in der Tabelle. Die Masse bleibt gleich, darum ändert sich die Dichte. Wasser verhält sich zwischen \(0\;°\text{C}\) und \(4\;°\text{C}\) anders als die meisten Stoffe.',
         lernen=[8, 9, 10], themenseite=[T5 + '#volumen', T5 + '#meeresspiegel', ('Anomalie des Wassers', T5 + '#anomalie')], werkzeuge=[W5 + '#aufgabe-ausdehnung'],
         simulationen=[]),
    dict(id='C', titel='Ideales Gas: eine Grösse bleibt gleich',
         kurz=r'Bei gleicher Gasmenge hängen Druck, Volumen und Temperatur zusammen. Bleibt eine der drei Grössen gleich, genügt eine kurze Gleichung: \(p_1 \cdot V_1 = p_2 \cdot V_2\) bei gleicher Temperatur, \(\frac{V_1}{T_1} = \frac{V_2}{T_2}\) bei gleichem Druck, \(\frac{p_1}{T_1} = \frac{p_2}{T_2}\) bei gleichem Volumen.',
         lernen=[11, 12, 13], themenseite=[T5 + '#gasgesetz', T5 + '#diagramme'], werkzeuge=[W5 + '#aufgabe-zuordnen', 'werkzeuge/einheitentrainer.html#aufgabe-druck:Pa.hPa.kPa.bar-temperatur'],
         simulationen=[('Gas im Kolben (3D)', 'simulationen/waerme-3d.html#gas')]),
    dict(id='D', titel='Ideales Gas: alle drei Grössen ändern sich',
         kurz=r'Ändern sich Druck, Volumen und Temperatur zugleich, gilt bei gleicher Gasmenge \(\frac{p_1 \cdot V_1}{T_1} = \frac{p_2 \cdot V_2}{T_2}\). Damit rechnest du auch die Dichte eines Gases von einem Zustand in einen anderen um.',
         lernen=[11], themenseite=[T5 + '#gasgesetz'], werkzeuge=[W5 + '#aufgabe-rechnen'],
         simulationen=['simulationen/wetterballon.html', 'simulationen/verbrennungsmotor-3d.html']),
]

KOMPETENZEN = {'5.3-1': 'Ausdehnung von Länge und Volumen', '5.3-2': 'Druck, Temperatur und Volumen eines Gases'}

# Foliennummer der Präsentation Thermodynamik
LERNEN = {'laenge': 7, 'volumen': 8, 'anomalie': 9, 'meer': 10, 'gas': 11, 'spezial': 12, 'reifen': 13}

_W = lambda name, wort: f'<a href="https://de.wikipedia.org/wiki/{name}" target="_blank" rel="noopener">{wort}</a>'
QUELLE = ('Ausdehnungskoeffizienten von Aluminium, Stahl, Messing, Chromstahl und Wasser wie auf der Themenseite, jene von Kupfer, Zink, Glas, Granit, Olivenöl, Glycerin, Methanol und Diesel sowie alle Dichten von Flüssigkeiten und Luft wie in der Formelsammlung. '
          'Richtwert aus der deutschen Wikipedia, gelesen am 31.12.2026: Dichte von Wasser zwischen 0 °C und 7 °C (' + _W('Dichteanomalie', 'Dichteanomalie') + '). '
          'Aufbau des Versuchs mit dem Kältering nach der englischen Wikipedia, gelesen am 31.12.2026 (<a href="https://en.wikipedia.org/wiki/Thomas_Charles_Hope" target="_blank" rel="noopener">Thomas Charles Hope</a>). '
          'Alle übrigen Daten der Aufgaben sind frei gewählt.')

# (Abschnitt, Stufe): (Aufgaben, Teilaufgaben); im Kern Mindestwerte
UMFANG = {('A', 'kern'): (6, 15), ('A', 'vertiefung'): (2, 5), ('B', 'kern'): (5, 13), ('B', 'vertiefung'): (2, 5), ('C', 'kern'): (5, 13), ('C', 'vertiefung'): (1, 3),
          ('D', 'kern'): (5, 11), ('D', 'vertiefung'): (2, 5), ('', 'anwendung'): (6, 16), ('', 'zusatz'): (4, 8)}

# Minuten je Teilaufgabe (Annahme, nicht erprobt); Teile zum Antippen zählen WAHL_MINUTEN
MINUTEN = dict(kern=4, vertiefung=6, anwendung=7, zusatz=10)
WAHL_MINUTEN = 2


def t(text, resultat, loesung, pruefung, **mehr):
    return dict(text=text, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


def w(text, wahl, resultat, loesung, pruefung, **mehr):
    """Teil zum Antippen: wahl sind die Antworten, resultat ist die richtige; pruefung rechnet sie aus."""
    return dict(text=text, wahl=wahl, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


RF = ('Richtig', 'Falsch')
OHNE = ' data-ohne-mass="1"'
STAHL, KUPFER, MESSING, ALU, GLAS = '#aeb6bf', '#d9945f', '#e2c46a', '#d5dbe1', '#eef4f8'
NASS, NASSRAND, BETON, GAS = '#cfe2f1', '#3f7fb5', '#d9d6cf', '#fbf1dc'


# ── Kleine Bausteine ──────────────────────────────────────────────────────────────────────────────
def flaeche(ecken, fuell, rand=TINTE, sw=1.6):
    return '<polygon points="' + ' '.join(f'{z(x)},{z(y)}' for x, y in ecken) + f'" fill="{fuell}" stroke="{rand}" stroke-width="{sw}" stroke-linejoin="round"/>'


def zug(ecken, farbe=TINTE, b=1.6, mehr=''):
    return '<polyline points="' + ' '.join(f'{z(x)},{z(y)}' for x, y in ecken) + f'" fill="none" stroke="{farbe}" stroke-width="{b}" stroke-linejoin="round"{mehr}/>'


def pfad(d, fuell='none', rand=TINTE, sw=1.6):
    return f'<path d="{d}" fill="{fuell}" stroke="{rand}" stroke-width="{sw}" stroke-linejoin="round"/>'


def strich(x1, y1, x2, y2, farbe=GRAU):
    return linie(x1, y1, x2, y2, farbe, 1.2, ' stroke-dasharray="4 3"')


def zeiger(x, y, x2, y2):
    """Hinweislinie von der Beschriftung (x, y) zum Ding (x2, y2), mit Punkt am Ende."""
    return linie(x, y, x2, y2, GRAU, 1) + kreis(x2, y2, 1.8, GRAU, GRAU, 1)


def mass_rechts(x, y1, y2, beschriftung):
    return mass_senkrecht(x, y1, y2, '') + text(x + 9, (y1 + y2) / 2 + 5, beschriftung, 'start')


def enge(x1, x2, y, beschriftung, lang=16):
    """Mass für einen schmalen Spalt: Pfeile von aussen."""
    return (pfeil(x1 - lang, y, lang, 0, TINTE, 1.3) + pfeil(x2 + lang, y, -lang, 0, TINTE, 1.3) + text((x1 + x2) / 2, y - 9, beschriftung))


# ── Abschnitt A ───────────────────────────────────────────────────────────────────────────────────
def f_stabteilchen():
    """Zwei gleiche Stäbe, links auf gleicher Höhe: Abstand der Teilchen und Schwingung (heller Hof) übertrieben."""
    s = ''
    for y0, d, hof, name in ((0, 20, 7.5, 'Bild 1'), (84, 24, 11, 'Bild 2')):
        s += text(-8, y0 + 1.5 * d + 5, name, 'end') + recht(0, y0, 12 * d + 4, 3 * d + 4, '#fbf7ee', GRAU, 4, 1.2)
        ort = [(2 + d * (i + 0.5), y0 + 2 + d * (j + 0.5)) for i in range(12) for j in range(3)]
        s += ''.join(kreis(x, y, hof, '#f3cfae', '#e0b48c', 0.8) for x, y in ort) + ''.join(kreis(x, y, 5.5, KUPFER, TINTE, 1.1) for x, y in ort)
    s += text(118, 184, 'stark übertrieben; heller Hof: Bereich, in dem', gr=13, farbe=GRAU) + text(118, 200, 'ein Teilchen um seinen Platz schwingt', gr=13, farbe=GRAU)
    return svg(s, -56, -6, 298, 208, 'Zwei Bilder desselben Metallstabs. Im zweiten Bild sind die Abstände zwischen den Teilchen grösser, und die Teilchen schwingen weiter.')


def f_rinne():
    s = flaeche([(18, -62), (262, -62), (286, -14), (-6, -14)], '#c98f72', '#7a4a35')
    for i in range(1, 4):
        s += linie(18 - 6 * i, -62 + 12 * i, 262 + 6 * i, -62 + 12 * i, '#a56e54', 1)
    s += recht(4, -14, 272, 9, HOLZ) + recht(16, -5, 248, 111, '#f4eee2', GRAU, 0)
    for x in (52, 118, 184):
        s += recht(x, 34, 34, 40, '#dfe9f0', GRAU, 1) + linie(x + 17, 34, x + 17, 74, GRAU, 1.2)
    s += recht(-2, 10, 9, 96, KUPFER) + recht(-6, -6, 280, 16, KUPFER, r=5)
    for x in (12, 76, 140, 204, 262):
        s += recht(x - 2.5, -10, 5, 23, STAHL, TINTE, 1, 1.1)
    s += boden(-20, 300, 106)
    s += kreis(12, 2, 3.4, TINTE)
    return svg(s + text(20, 28, 'fest', 'start') + text(254, 28, 'frei', 'end') + mass(-6, 274, 132, '9.0 m'), -24, -70, 304, 156, 'Dachrinne aus Kupfer an einem Haus, 9.0 m lang, links befestigt, rechts frei')


def f_handlauf():
    s = recht(-14, 74, 354, 14, BETON)
    for x0, name in ((0, 'Rohr 1'), (172, 'Rohr 2')):
        for x, unten in ((x0 + 9, 'fest'), (x0 + 130, 'gleitet')):
            s += recht(x - 3, 8, 6, 66, STAHL) + recht(x - 9, 70, 18, 4, STAHL) + text(x, 104, unten, gr=13)
        s += recht(x0, -6, 158, 12, ALU) + text(x0 + 70, 30, name)
        s += recht(x0 + 3, -9, 12, 18, STAHL, r=1) + kreis(x0 + 9, 0, 2.6, TINTE)
        s += recht(x0 + 124, -9, 12, 18, 'none', TINTE, 3)
    s += linie(0, -36, 0, -10, TINTE, 1.2) + linie(158, -60, 158, -10, TINTE, 1.2) + linie(172, -60, 172, -10, TINTE, 1.2) + linie(10, -30, 148, -30, TINTE, 1.2)
    s += pfeil(20, -30, -20, 0, TINTE, 1.2) + pfeil(138, -30, 20, 0, TINTE, 1.2) + text(79, -36, '6.0 m') + enge(158, 172, -54, '7.0 mm')
    return svg(s, -18, -78, 344, 112, 'Zwei Rohre eines Handlaufs auf Pfosten. Jedes Rohr ist links fest und rechts gleitend gelagert, dazwischen eine Fuge von 7.0 mm.')


def f_messuhr():
    s = recht(-24, 62, 330, 12, HOLZ) + recht(-24, 4, 26, 58, GRAU)
    s += recht(2, 20, 214, 12, '#cfc7b6')
    for x in (24, 196):
        s += flaeche([(x - 10, 62), (x + 10, 62), (x + 5, 40), (x - 5, 40)], STAHL)
    s += recht(10, 12, 198, 28, '#f3c9a5', '#b85a00', 5) + text(110, 57, 'Heizmanschette', gr=13)
    s += recht(262, 30, 9, 32, STAHL) + recht(216, 23.5, 32, 5, STAHL, r=1) + kreis(266, 26, 21, '#fff') + kreis(266, 26, 2, TINTE)
    for i in range(12):
        a = math.radians(30 * i)
        s += linie(266 + 17 * math.cos(a), 26 + 17 * math.sin(a), 266 + 20 * math.cos(a), 26 + 20 * math.sin(a), TINTE, 1.1)
    s += linie(266, 26, 277, 14, ROT, 1.8)
    return svg(s + text(266, -4, 'Messuhr') + text(-11, -4, 'Anschlag', 'middle') + mass(2, 216, 90, '500 mm') + strich(2, 34, 2, 92) + strich(216, 34, 216, 92), -46, -20, 312, 114,
               'Metallstab von 500 mm Länge zwischen einem festen Anschlag und einer Messuhr, fast auf der ganzen Länge von einer Heizmanschette umgeben')


def f_scheibe():
    s = recht(0, 0, 160, 124, MESSING, r=4) + kreis(80, 62, 41, '#fff') + pfeil(80, 62, 40, 0, TINTE, 1.3) + pfeil(80, 62, -40, 0, TINTE, 1.3) + text(80, 54, '40.00 mm', gr=13)
    s += recht(196, 24, 82, 88, STAHL, r=3) + '<ellipse cx="237" cy="24" rx="41" ry="11" fill="#d3d9df" stroke="#1c1a17" stroke-width="1.6"/>'
    return svg(s + text(80, 144, 'Platte aus Messing') + text(237, 144, 'Bolzen aus Stahl'), -8, -6, 304, 152, 'Rechteckige Platte aus Messing mit einer runden Bohrung von 40.00 mm Durchmesser, daneben ein zylindrischer Bolzen aus Stahl')


def f_form(spannung=False):
    s = recht(-20, 60, 320, 26, '#9fb4c2') + pfad('M 2 60 Q 10 54 30 55 L 252 55 Q 272 54 278 60 Z', NASS, NASSRAND, 1)
    s += pfad('M 34 -2 L 46 56 L 234 56 L 246 -2 L 232 -2 L 222 38 L 58 38 L 48 -2 Z', '#e8d8c3')
    if spannung:
        s += pfeil(82, 50, 34, 0, BLAU, 2.4) + pfeil(198, 50, -34, 0, BLAU, 2.4)
        s += text(140, 24, 'innen noch heiss', farbe=ROT) + text(140, 106, 'Unterseite schon kalt, will kürzer werden', farbe=BLAU)
    else:
        s += text(140, 24, 'Form aus Keramik') + text(140, 106, 'nasse, kalte Steinplatte')
    return svg(s, -24, -12, 304, 114, 'Schnitt durch eine Auflaufform aus Keramik auf einer nassen, kalten Steinplatte', OHNE)


def f_streifen(gebogen=False):
    """Zwei Streifen, links verbunden; gebogen: beide Enden verschraubt, erwärmt."""
    if gebogen:
        s, mx, r = '', 150, 330
        bogen = lambda rr, a: (mx + rr * math.sin(a), r + 20 - rr * math.cos(a))
        w0 = 0.4
        for r1, r2, farbe in ((r, r - 13, STAHL), (r + 13, r, ALU)):
            pts = [bogen(r1, -w0 + 2 * w0 * i / 24) for i in range(25)] + [bogen(r2, w0 - 2 * w0 * i / 24) for i in range(25)]
            s += flaeche(pts, farbe)
        for a in (-w0 + 0.035, -w0 / 2, 0, w0 / 2, w0 - 0.035):
            x, y = bogen(r, a)
            s += kreis(x, y, 3.2, TINTE)
        return svg(s + text(150, -2, 'Aluminium') + text(150, 54, 'Stahl') + text(150, 78, 'stark übertrieben', gr=13, farbe=GRAU), 8, -18, 292, 86, 'Die beiden Profile sind gebogen, Aluminium liegt aussen', OHNE)
    s = recht(0, 0, 280, 14, ALU) + recht(0, 14, 280, 14, STAHL) + kreis(12, 14, 3.4, TINTE)
    return svg(s + text(140, -8, 'Profil aus Aluminium') + text(140, 45, 'Profil aus Stahl') + mass(0, 280, 62, '3.2 m bei 20 °C') + text(-8, 19, 'verschraubt', 'end', gr=13), -88, -24, 288, 86,
               'Zwei gleich lange Profile aus Aluminium und Stahl liegen aufeinander und sind am linken Ende verschraubt')


def f_massband(zeige=False):
    s = ''
    if zeige:
        for y0, d, name, farbe in ((0, 50, '20 °C', '#f3d774'), (46, 46, 'im Winter', '#dfe9f0')):
            s += recht(0, y0, 5 * d + 14, 16, farbe, r=1) + text(-8, y0 + 13, name, 'end')
            for i in range(6):
                s += linie(i * d, y0, i * d, y0 + 9, TINTE, 1.8) + text(i * d + 3, y0 + 14, str(i), 'start', gr=11)
        s += strich(230, -10, 230, 74) + text(132, 90, 'stark übertrieben gezeichnet', gr=13, farbe=GRAU)
        return svg(s, -76, -14, 272, 98, 'Zwei Massbänder: Beim kalten Band liegen die Striche näher beieinander, an derselben Stelle liest man mehr ab', OHNE)
    for i in range(12):
        s += recht(24 * i, 0, 24, 20, '#cfc8ba', GRAU, 0, 1) + recht(24 * i - (12 if i else 0), 20, 24 if i else 12, 20, '#c4bcac', GRAU, 0, 1)
    s += recht(276, 20, 12, 20, '#c4bcac', GRAU, 0, 1) + recht(-4, -6, 296, 6, BETON) + boden(-20, 308, 48) + recht(0, 41, 288, 7, '#f3d774', TINTE, 0, 1.2)
    for i in range(25):
        s += linie(12 * i, 41, 12 * i, 45, TINTE, 1)
    return svg(s + text(144, 72, 'Messband aus Stahl am Fuss der Mauer'), -24, -14, 312, 80, 'Gartenlange Mauer, an ihrem Fuss liegt ein Messband aus Stahl')


# ── Abschnitt B ───────────────────────────────────────────────────────────────────────────────────
def f_fass():
    s = recht(0, 0, 120, 130, '#fff', r=6, sw=2.4) + pfad('M 1.5 13 L 118.5 13 L 118.5 123 Q 118.5 128.5 113 128.5 L 7 128.5 Q 1.5 128.5 1.5 123 Z', '#e4d77c', 'none') + linie(1.5, 13, 118.5, 13, '#9a8f2e', 1.6)
    s += recht(-5, -7, 130, 8, STAHL) + recht(48, -15, 24, 8, STAHL) + recht(1, 0, 118, 129, 'none', TINTE, 5, 2.4)
    for y in (46, 88):
        s += recht(-4, y, 128, 6, STAHL, r=3)
    s += boden(-24, 250, 131)
    return svg(s + text(60, 75, 'Olivenöl') + text(142, 4, 'Fass: 300 l', 'start') + text(142, 26, 'Öl: 296 l bei 14 °C', 'start') + zeiger(138, 21, 112, 13) + zeiger(138, 0, 121, -3), -28, -22, 286, 144, 'Geschlossenes Fass aus Stahl, fast bis zum Deckel mit Olivenöl gefüllt')


def f_granit():
    b, h, tx, ty = 170, 72, 62, 34
    s = flaeche([(0, 0), (tx, -ty), (b + tx, -ty), (b, 0)], '#d9d5d2') + flaeche([(b, 0), (b + tx, -ty), (b + tx, h - ty), (b, h)], '#aaa39f') + recht(0, 0, b, h, '#c3bcb8', r=0)
    zufall = random.Random(5)                                    # Körner des Granits, bei jedem Bau gleich
    for i in range(110):
        s += kreis(zufall.uniform(4, b - 4), zufall.uniform(4, h - 4), zufall.uniform(0.8, 2), '#8d8580' if i % 2 else '#efe9e5', 'none', 0)
    s += text(b / 2, h + 38, '1.20 m') + linie(0, h + 20, b, h + 20, TINTE, 1.2) + pfeil(20, h + 20, -20, 0, TINTE, 1.2) + pfeil(b - 20, h + 20, 20, 0, TINTE, 1.2)
    s += boden(-20, b + tx + 58, h) + mass_rechts(b + tx + 12, -ty, h - ty, '0.50 m')
    s += text(tx / 2 - 9, -ty / 2 - 5, '0.80 m', 'end')
    return svg(s, -34, -48, b + tx + 74, h + 48, 'Quader aus Granit, 1.20 m lang, 0.80 m tief und 0.50 m hoch')


def f_glycerin():
    s = recht(-30, 118, 160, 16, '#7d858d', r=4) + kreis(-12, 126, 4, '#fff') + boden(-50, 150, 134)
    s += recht(10, 34, 80, 82, '#f0e4c4', 'none', 3) + pfad('M 4 10 L 10 16 L 10 110 Q 10 117 17 117 L 83 117 Q 90 117 90 110 L 90 10', sw=2) + linie(10, 34, 90, 34, '#a08a4a', 1.4)
    s += linie(70, -34, 70, 96, GRAU, 4) + linie(70, 30, 70, 96, ROT, 2) + kreis(70, 98, 5.5, ROT, GRAU, 1.4) + linie(50, -24, 146, -24, GRAU, 2.4) + linie(146, -34, 146, 133, GRAU, 4) + recht(64, -29, 12, 10, STAHL, r=1)
    return svg(s + text(-14, 74, 'Glycerin', 'end', gr=13) + zeiger(-10, 70, 26, 70) + text(-36, 130, 'Heizplatte', 'end', gr=13), -104, -42, 162, 146, 'Becherglas mit Glycerin auf einer Heizplatte, ein Thermometer an einem Stativ taucht in die Flüssigkeit')


DICHTE_WASSER = [0.999840, 0.999899, 0.999940, 0.999964, 0.999972, 0.999964, 0.999940, 0.999901]      # g/cm³ bei 0 bis 7 °C


def volumen_wasser(theta):
    """Volumen von 1 kg Wasser über 1000 cm³, in mm³: glatte Kurve durch die Werte der Tabelle."""
    i = min(6, int(theta))
    v = [(1000 / rho - 1000) * 1000 for rho in DICHTE_WASSER]
    v, u = [2 * v[0] - v[1]] + v + [2 * v[7] - v[6]], theta - i
    a, b, c, d = v[i:i + 4]
    return b + u / 2 * (c - a) + u * u / 2 * (2 * a - 5 * b + 4 * c - d) + u ** 3 / 2 * (3 * b - a - 3 * c + d)


def f_wasser():
    return graph([([(i / 5, volumen_wasser(i / 5)) for i in range(36)], BLAU, '', (0, 0))], 8, 1, 200, 50, ('ϑ', '', '°C'), ('ΔV', '', 'mm³'), 'Volumen von 1 kg Wasser zwischen 0 und 7 Grad Celsius, tiefster Punkt bei 4 Grad Celsius')


def f_meer():
    s = recht(0, 0, 250, 48, '#f3c9b5', 'none', 0) + recht(0, 48, 250, 72, '#a9cbe6', 'none', 0) + linie(0, 0, 250, 0, NASSRAND, 2) + strich(0, 48, 250, 48, NASSRAND)
    s += flaeche([(-28, -16), (0, -16), (0, 120), (250, 120), (250, -16), (278, -16), (278, 140), (-28, 140)], '#cdbfa6')
    return svg(s + text(92, 29, 'wird um 0.90 K wärmer') + text(125, 88, 'Temperatur bleibt gleich') + pfeil(196, 24, 0, -24, TINTE, 1.3) + pfeil(196, 24, 0, 24, TINTE, 1.3) + text(204, 29, '400 m', 'start', gr=13), -32, -20, 282, 144,
               'Schnitt durch ein Meeresbecken mit senkrechten Wänden. Die oberste Schicht von 400 m wird wärmer.')


def f_kolben():
    s = boden(-60, 170, 132) + pfad('M -34 112 L -28 130 L 128 130 L 134 112', '#f3f1ec', TINTE, 1.8)
    s += pfad('M 43 0 L 43 50 Q 2 66 2 100 Q 2 129 24 129 L 76 129 Q 98 129 98 100 Q 98 66 57 50 L 57 0 Z', '#cfe6dd', TINTE, 2) + linie(39, 0, 43, 0, TINTE, 2) + linie(57, 0, 61, 0, TINTE, 2)
    return svg(s + text(50, 98, 'Methanol', gr=13) + text(50, 116, '400 ml', gr=13) + text(76, 14, 'randvoll', 'start') + text(146, 122, 'Schale', 'start'), -64, -10, 200, 144, 'Kolben aus Glas, bis zum Rand mit Methanol gefüllt, steht in einer Schale')


def kuehl_unten(t):
    """Vereinfachter Verlauf in °C, t in min: sinkt früh auf 4 °C."""
    return 4 + 6 * (1 + math.exp(-9 / 2.4)) / (1 + math.exp((t - 9) / 2.4))


def kuehl_oben(t):
    """Sinkt spät auf 0 °C."""
    return 10 / (1 + math.exp((t - 38) / 3.4))


def f_eisring():
    s = boden(-60, 190, 164) + recht(0, 0, 50, 160, '#d8e9f5', TINTE, 3, 2) + recht(1, -8, 48, 8, HOLZ)
    s += recht(-26, 62, 26, 38, '#eef6fb', TINTE, 2) + recht(50, 62, 26, 38, '#eef6fb', TINTE, 2)
    for x in (-24, 52):
        for i in range(6):
            s += recht(x + (i % 2) * 11.5, 65 + (i // 2) * 11, 10, 9, '#fff', '#7fb2d6', 2, 1)
    s += recht(-47, 50, 6, 107, STAHL, r=1) + recht(-60, 156, 44, 7, GRAU, TINTE, 1, 1.2) + recht(-50, 77, 24, 8, STAHL, r=1)      # Stativ hält den Ring
    for y in (24, 138):
        s += linie(20, y, 104, y, GRAU, 4) + linie(20, y, 60, y, ROT, 1.8) + kreis(19, y, 4.6, ROT, GRAU, 1.2) + recht(104, y - 11, 14, 22, '#fff', TINTE, 2)
    return svg(s + text(124, 29, 'oben', 'start') + text(124, 143, 'unten', 'start') + text(84, 86, 'Eis und Salz', 'start'), -64, -14, 194, 178, 'Hoher Zylinder mit Wasser, in halber Höhe von einem Ring aus Eis umgeben, den ein Stativ hält. Je ein Thermometer misst oben und unten.')


def f_kuehlkurven():
    return graph([([(x, kuehl_unten(x)) for x in range(61)], BLAU, 'Kurve 1', (12, 2.5)), ([(x, kuehl_oben(x)) for x in range(61)], ORANGE, 'Kurve 2', (46, 9.2))], 60, 10, 12, 2, ('t', '', 'min'), ('ϑ', '', '°C'), 'Zwei Temperaturkurven. Kurve 1 sinkt zuerst und bleibt bei 4 Grad Celsius, Kurve 2 sinkt später bis 0 Grad Celsius.')


# ── Abschnitt C ───────────────────────────────────────────────────────────────────────────────────
def zylinder(x, y, b, h, gas, farbe=GAS, stange=26, stift=False):
    """Stehender Zylinder, Boden bei y, Innenraum b × h, Kolben auf dem Gas der Höhe gas. Ursprung des Gasraums: (x, y - gas)."""
    s = recht(x, y - gas, b, gas, farbe, 'none', 0)
    s += recht(x, y - gas - 9, b, 9, STAHL, r=1) + recht(x + b / 2 - 3.5, y - gas - 9 - stange, 7, stange, STAHL, r=1) + recht(x + b / 2 - 15, y - gas - 14 - stange, 30, 6, STAHL, r=2)
    s += zug([(x - 1, y - h), (x - 1, y + 1), (x + b + 1, y + 1), (x + b + 1, y - h)], b=3)
    if stift:
        s += recht(x - 7, y - gas - 7, 12, 5, ROT, TINTE, 1, 1) + recht(x + b - 5, y - gas - 7, 12, 5, ROT, TINTE, 1, 1)
    return s


ZB, ZH = 66, 78                                                   # Zylinder: Breite und Gashöhe am Anfang
KOLBENBILD = {'Anfang': (15, ZH, 10), 'Bild 1': (1, ZH / 2, 10), 'Bild 2': (12, ZH * 1.4, 17), 'Bild 3': (14, ZH, 17)}     # Startwert, Gashöhe, mittleres Tempo


def f_kolbenbilder():
    s = ''
    for i, (name, (start, gas, tempo)) in enumerate(KOLBENBILD.items()):
        x = i * 88
        s += zylinder(x, 0, ZB, 124, gas, stange=16) + teilchen(verstreut(start, 6, ZB, gas, tempo, 4.2), x, -gas, r=4.2) + text(x + ZB / 2, 21, name, mehr=' font-weight="600"')
    return svg(s + text(165, 40, 'Pfeile: Geschwindigkeit der Teilchen', gr=13, farbe=GRAU), -8, -152, 338, 48, 'Vier Zylinder mit Kolben und je sechs Teilchen. Bild 1: halbes Volumen, gleich lange Pfeile wie am Anfang. Bild 2: grösseres Volumen, längere Pfeile. Bild 3: gleiches Volumen, längere Pfeile.')


def f_paket():
    s = recht(0, 0, 210, 104, '#e8d2ad', '#8a6a3c', 2, 2.4) + flaeche([(0, 0), (-26, -22), (-20, -25), (6, -3)], '#d9bd8e', '#8a6a3c') + flaeche([(210, 0), (236, -22), (230, -25), (204, -3)], '#d9bd8e', '#8a6a3c')
    s += flaeche([(20, 34), (78, 34), (70, 102), (28, 102)], '#dceaf3', TINTE, 1.8) + linie(29, 95, 69, 95, GRAU, 1.2) + text(49, 68, 'Glas')
    s += pfad('M 98 72 Q 104 48 118 56 Q 128 46 140 54 Q 152 46 164 55 Q 178 47 188 58 Q 204 60 199 76 Q 204 94 186 94 Q 174 103 160 96 Q 146 103 132 96 Q 114 102 106 92 Q 96 86 98 72 Z', '#eef6fb', NASSRAND, 1.8)
    s += pfad('M 114 62 Q 122 70 117 80 M 150 58 Q 156 66 149 74 M 186 64 Q 180 72 186 82', rand='#8fb6d3', sw=1.2)
    return svg(s + text(150, 84, '1.8 l') + text(150, 34, 'Luftkissen') + boden(-40, 250, 105), -44, -32, 254, 118, 'Paket mit einem Glas und einem schlaffen Luftkissen aus dünner Folie')


def f_loescher():
    s = boden(-60, 190, 140) + recht(0, 20, 62, 119, '#c8372d', TINTE, 14, 2) + recht(22, 6, 18, 16, STAHL) + recht(-2, 74, 66, 32, '#fff', TINTE, 1, 1.2) + text(31, 95, 'Löscher', gr=13)
    s += pfad('M 40 14 Q 84 14 82 60 L 80 104', rand='#3a3a3a', sw=5) + flaeche([(75, 100), (86, 100), (90, 130), (70, 130)], '#3a3a3a') + linie(62, 104, 80, 104, GRAU, 3)
    s += flaeche([(18, 0), (54, -12), (56, -6), (24, 7)], '#3a3a3a') + linie(22, 14, -8, 14, STAHL, 4)
    s += kreis(-22, 14, 15, '#fff', TINTE, 1.8) + linie(-22, 14, -15, 4, ROT, 2) + kreis(-22, 14, 2, TINTE)
    return svg(s + text(100, 14, 'Manometer:', 'start') + text(100, 34, '15.0 bar Überdruck', 'start') + text(100, 54, 'bei 18 °C', 'start'), -64, -18, 244, 152, 'Feuerlöscher mit Manometer, Schlauch und Düse am Boden stehend')


def f_biogas():
    s = boden(-30, 300, 90) + recht(0, 30, 210, 59, BETON, r=0) + recht(6, 44, 198, 45, '#9c8a5a', 'none', 0) + pfad('M 0 30 Q 20 -46 105 -48 Q 190 -46 210 30 Z', '#dfe8d4', '#5d7350', 2.4) + recht(-6, 26, 222, 8, STAHL)
    return svg(s + text(105, -4, 'Biogas') + text(105, 14, '480 m³ bei 8 °C') + text(105, 72, 'Gärbehälter', farbe='#fff') + text(226, 0, 'Dach aus', 'start') + text(226, 17, 'Folie', 'start') + zeiger(222, -4, 193, -10), -34, -56, 304, 104, 'Gärbehälter mit einem gewölbten Dach aus Folie, darunter Biogas')


PV = {'A': (2.0, 3.0), 'B': (3.0, 2.0), 'C': (2.0, 2.0)}           # V in l, p in bar


def f_pv():
    a = [(2 + i / 20, 6 / (2 + i / 20)) for i in range(21)]
    return graph([(a, ROT, '1', (2.66, 2.72)), ([PV['B'], PV['C']], BLAU, '2', (2.5, 1.5)), ([PV['C'], PV['A']], GRUEN, '3', (1.82, 2.4))], 4, 1, 4, 1, ('V', '', 'l'), ('p', '', 'bar'),
                 'p-V-Diagramm mit den Zuständen A bei 2 Litern und 3 Bar, B bei 3 Litern und 2 Bar, C bei 2 Litern und 2 Bar. Vorgang 1 führt von A nach B, 2 von B nach C, 3 von C nach A.',
                 punkte=[(*PV['A'], 'A', 'end'), (*PV['B'], 'B', 'start'), (*PV['C'], '', 'end')]).replace('</svg>', text(2 / 4 * 250 - 8, -2 / 4 * 140 + 17, 'C', 'end') + spitze(158, -83.1, 0.49, 11, ROT) + spitze(150, -70, math.pi, 11, BLAU) + spitze(125, -93, -math.pi / 2, 11, GRUEN) + '</svg>')


def f_vt():
    return graph([([(150, 1.5), (500, 5)], ROT, 'Gerade 1', (280, 3.75)), ([(150, 1), (500, 10 / 3)], BLAU, 'Gerade 2', (415, 1.7))], 500, 100, 5, 1, ('T', '', 'K'), ('V', '', 'l'),
                 'V-T-Diagramm mit zwei Geraden. Gerade 1 geht durch 300 Kelvin und 3 Liter, Gerade 2 durch 300 Kelvin und 2 Liter.')


# ── Abschnitt D ───────────────────────────────────────────────────────────────────────────────────
def f_daempfer():
    """Luftfeder eines Mountainbikes, liegend: links Gehäuse mit Luftkammer, rechts Kolbenstange."""
    s = recht(0, 0, 176, 60, STAHL, r=5) + recht(8, 8, 162, 44, GAS, TINTE, 2, 1.2) + kreis(-12, 30, 13, STAHL) + kreis(-12, 30, 5, '#fff')
    s += recht(146, 24, 130, 12, '#e8ebee', TINTE, 1) + recht(134, 8, 14, 44, GRAU, TINTE, 1) + recht(172, 18, 8, 24, GRAU, TINTE, 1) + kreis(287, 30, 13, STAHL) + kreis(287, 30, 5, '#fff')
    s += recht(20, -12, 9, 13, '#d9a94a', TINTE, 1, 1.2)
    return svg(s + text(71, 27, 'Luft, 180 cm³') + text(71, 45, '15 °C, 8.0 bar', gr=13) + text(36, -8, 'Ventil', 'start', gr=13) + text(141, 82, 'Kolben', gr=13) + zeiger(141, 68, 141, 46) + text(236, 82, 'Kolbenstange', gr=13) + zeiger(236, 68, 236, 31),
               -30, -24, 306, 90, 'Luftfeder im Schnitt: Zylinder mit Luftkammer und Ventil, Kolben und Kolbenstange')


def f_tiefenmesser():
    """Links der See mit Boot, Schnur und Röhrchen, rechts zweimal das Röhrchen vergrössert (6.5 px je cm)."""
    wasser = '#d3e6f4'
    s = recht(0, 0, 122, 150, wasser, 'none', 0, 0) + linie(0, 0, 122, 0, NASSRAND, 2) + flaeche([(0, 146), (40, 150), (80, 148), (122, 151), (122, 164), (0, 164)], '#cfc8ba', 'none', 0)
    s += flaeche([(28, -16), (92, -16), (82, 7), (38, 7)], HOLZ) + linie(88, -16, 98, -22, TINTE, 2) + linie(98, -22, 98, 138, TINTE, 1.2) + kreis(98, 142, 6, GRAU)
    s += pfad('M 101 134 L 101 115 Q 101 112 104 112 Q 107 112 107 115 L 107 134', '#fff', TINTE, 1.3) + recht(101.8, 119, 4.4, 15.5, wasser, 'none', 0, 0) + linie(97, 116, 101, 116, TINTE, 1.2) + linie(97, 130, 101, 130, TINTE, 1.2)
    s += strich(22, 119, 96, 119) + pfeil(24, 60, 0, -59, TINTE, 1.3) + pfeil(24, 60, 0, 58, TINTE, 1.3) + text(32, 66, 'Tiefe', 'start') + text(61, -32, 'Luft: 920 hPa')
    for x0, br, l, oben in ((130, 104, 130, True), (238, 96, 39, False)):
        s += recht(x0, -10, br, 160, '#fbfaf6', 'none', 0, 0) + (recht(x0, 127, br, 23, wasser, 'none', 0, 0) + linie(x0, 127, x0 + br, 127, NASSRAND, 1.6) if oben else recht(x0, -10, br, 160, wasser, 'none', 0, 0))
        a, b = x0 + 7, x0 + 23
        s += pfad(f'M {a} 130 L {a} 5 Q {a} 0 {a + 5} 0 L {b - 5} 0 Q {b} 0 {b} 5 L {b} 130', '#fff', 'none', 0)
        s += ('' if oben else recht(a, l, 16, 131 - l, wasser, 'none', 0, 0) + linie(a, l, b, l, NASSRAND, 1.6))
        s += pfad(f'M {a} 130 L {a} 5 Q {a} 0 {a + 5} 0 L {b - 5} 0 Q {b} 0 {b} 5 L {b} 130', 'none', TINTE, 1.8) + mass_rechts(b + 8, 0, l, '20.0 cm' if oben else '6.0 cm')
        s += recht(x0, -10, br, 160, 'none', GRAU, 0, 1) + text(x0 + br / 2, 168, 'oben, 18 °C' if oben else 'am Grund, 5 °C', gr=13)
    return svg(s, -4, -48, 338, 176, 'Links ein See im Schnitt: Vom Boot hängt eine Schnur mit einem Glasröhrchen bis zum Grund. Rechts das Röhrchen vergrössert: An der Oberfläche ist die Luftsäule 20.0 cm lang, am Grund 6.0 cm.')


def f_kamin():
    s = recht(-70, 60, 250, 96, '#f6f0e4', GRAU, 0) + flaeche([(-88, 62), (55, -6), (198, 62)], '#c98f72', '#7a4a35')
    s += recht(66, -52, 48, 208, '#b98f7a', TINTE, 0) + recht(76, -52, 28, 208, '#fbe3cf', 'none', 0) + linie(76, -52, 76, 156) + linie(104, -52, 104, 156)
    s += recht(48, 108, 84, 48, '#b98f7a', TINTE, 1) + recht(58, 116, 64, 40, '#3a302a', TINTE, 1) + recht(77, 104, 26, 13, '#fbe3cf', 'none', 0)
    s += pfad('M 76 152 Q 70 138 80 130 Q 82 138 88 124 Q 98 134 95 142 Q 102 138 103 152 Z', '#f08a24', '#b85a00', 1.2) + recht(66, 151, 48, 5, '#6b4a30', TINTE, 2, 1)
    for x in (70, 104):
        s += recht(x, -64, 5, 12, GRAU, GRAU, 0)
    s += recht(60, -70, 60, 7, STAHL)
    for y in (92, 48, 4):
        s += pfeil(90, y, 0, -26, ROT, 2)
    s += boden(-100, 214, 156)
    return svg(s + text(-14, 100, 'Raumluft') + text(-14, 118, '20 °C') + text(132, -30, 'warme Luft', 'start') + zeiger(128, -35, 97, -35), -104, -76, 218, 170, 'Haus im Schnitt mit einem Kamin. Über dem Feuer steigt warme Luft im Schacht auf.')


def f_bergbahn():
    s = flaeche([(-10, 150), (-10, 128), (60, 126), (110, 104), (150, 74), (184, 40), (214, 14), (262, 12), (300, 34), (300, 150)], '#d8d2c2', GRAU, 1.4)
    s += recht(14, 98, 44, 30, HOLZ) + flaeche([(8, 98), (36, 82), (64, 98)], '#a0654a') + recht(222, -16, 40, 29, HOLZ) + flaeche([(216, -16), (242, -32), (268, -16)], '#a0654a')
    s += recht(136, 38, 5, 46, STAHL) + linie(128, 39, 149, 39, STAHL, 4) + zug([(58, 100), (138, 36), (222, -8)], GRAU, 2)
    s += linie(98, 68, 98, 78, GRAU, 2) + recht(87, 78, 22, 17, '#c8372d', TINTE, 4) + recht(91, 81, 14, 6, '#dfe9f0', TINTE, 1, 0.8)
    s += text(-6, 172, 'Tal: 955 hPa, 12 °C', 'start') + text(204, -22, 'Berg: 690 hPa, −8 °C', 'end')
    return svg(s, -16, -40, 304, 180, 'Berg mit Talstation und Bergstation, verbunden durch eine Seilbahn mit Kabine')


def f_lastwagen():
    s = boden(-20, 300, 110) + recht(0, 0, 200, 78, '#e9edf0') + recht(0, 78, 270, 8, GRAU) + pfad('M 208 78 L 208 14 L 244 14 L 268 46 L 270 78 Z', '#c8372d') + pfad('M 226 22 L 241 22 L 257 46 L 226 46 Z', '#dfe9f0', sw=1.2)
    for x in (34, 78, 238):
        s += kreis(x, 90, 20, '#3a3a3a') + kreis(x, 90, 11, STAHL) + kreis(x, 90, 3, TINTE)
    return svg(s + text(100, 34, 'Reifen: 8.5 bar') + text(100, 54, 'Überdruck bei 10 °C'), -24, -8, 304, 124, 'Lastwagen auf der Strasse')


def f_anschlag():
    s = zylinder(0, 0, 100, 130, 72, stange=0) + recht(30, -112, 40, 26, GRAU) + text(50, -94, '', gr=13)
    for x in (0, 88):
        s += recht(x, -106, 12, 6, ROT, TINTE, 0, 1.2)
    s += boden(-40, 260, 2) + text(50, -40, 'Gas') + text(50, -20, '0.60 l, 20 °C')
    s += text(122, -98, 'Anschlag bei 0.75 l', 'start') + zeiger(118, -103, 94, -103) + text(122, -66, 'Kolben mit Gewicht', 'start') + zeiger(118, -71, 80, -76)
    return svg(s, -44, -138, 264, 16, 'Stehender Zylinder mit Gas, darauf ein beweglicher Kolben mit Gewicht. Weiter oben hat der Zylinder einen Anschlag.')


# ── Anwendungen ───────────────────────────────────────────────────────────────────────────────────
def f_kollektor():
    s = recht(-34, -14, 34, 108, STAHL, r=3) + pfad('M 0 4 L 250 4 Q 284 4 284 40 Q 284 76 250 76 L 0 76 Z', '#f3f8fb', NASSRAND, 2)
    s += recht(0, 33, 236, 14, KUPFER, r=4) + recht(-6, 27, 12, 26, GRAU, TINTE, 1, 1.2)
    s += linie(216, 51, 216, 75, GRAU, 2.4) + linie(216, 5, 216, 29, GRAU, 2.4) + kreis(216, 50, 2.8, STAHL, TINTE, 1) + kreis(216, 30, 2.8, STAHL, TINTE, 1)
    s += text(130, -10, 'Glasrohr') + zeiger(162, -14, 180, 4) + text(108, 24, 'Absorberrohr aus Kupfer', gr=13) + text(216, 96, 'Führung', gr=13) + text(-17, 112, 'Sammler', gr=13) + text(30, 96, 'fest', gr=13) + zeiger(24, 85, 2, 51)
    return svg(s, -48, -26, 294, 118, 'Röhre eines Solarkollektors im Schnitt: Im Glasrohr liegt ein Rohr aus Kupfer, links am Sammler befestigt, rechts in einer Führung beweglich')


def f_fensteroeffner():
    """Ölbehälter mit engem Rohr und dünnem Kolben, unten am Balken und oben am Fenster drehbar gelagert."""
    oel = '#e4d77c'
    s = boden(-24, 266, 200) + recht(0, 30, 9, 169, HOLZ) + recht(222, 30, 9, 169, HOLZ) + recht(0, 158, 231, 9, HOLZ, r=0)
    s += linie(4, 28, 222, -26, '#7fa8c4', 6) + linie(4, 28, 222, -26, '#dcecf5', 3) + kreis(4, 28, 4.5, STAHL)
    s += recht(136.5, 0, 5, 62, '#e8ebee', TINTE, 1, 1.1)                                     # Kolbenstange
    s += pfad('M 133.5 34 L 133.5 98 L 116 98 Q 112 98 112 102 L 112 138 Q 112 142 116 142 L 162 142 Q 166 142 166 138 L 166 102 Q 166 98 162 98 L 144.5 98 L 144.5 34', 'none', TINTE, 2.4)
    s += pfad('M 134.7 66 L 134.7 99.2 L 117 99.2 Q 113.2 99.2 113.2 103 L 113.2 137 Q 113.2 140.8 117 140.8 L 161 140.8 Q 164.8 140.8 164.8 137 L 164.8 103 Q 164.8 99.2 161 99.2 L 143.3 99.2 L 143.3 66 Z', oel, 'none', 0)
    s += recht(134.7, 60, 8.6, 6, GRAU, TINTE, 0, 1) + recht(130, 31, 18, 6, STAHL, r=1)       # Kolben, Führung der Stange
    s += flaeche([(131, 158), (147, 158), (142, 147), (136, 147)], STAHL) + recht(135, 142, 8, 5, STAHL, r=0) + kreis(139, 149, 4.5, STAHL) + recht(135, -4, 8, 5, STAHL, r=0) + kreis(139, 0, 4.5, STAHL)
    s += text(172, 22, 'Kolbenstange', 'start', gr=13) + zeiger(169, 18, 139, 18) + text(165, 68, 'Kolben', 'start', gr=13) + zeiger(162, 63, 139, 63) + text(88, 124, 'Öl', 'end', gr=13) + zeiger(92, 120, 126, 120)
    s += text(100, 68, 'enges Rohr', 'end', gr=13) + zeiger(103, 63, 133, 74) + text(88, -10, 'Dachfenster', 'end', gr=13) + zeiger(90, -12, 104, 1)
    return svg(s, -28, -38, 272, 212, 'Dachfenster eines Gewächshauses, links drehbar. Ein breiter Behälter mit Öl steht drehbar auf einem Balken. Oben hat er ein enges Rohr mit einem dünnen Kolben, der das Fenster aufdrückt.')


def f_dieseltank():
    s = recht(0, 0, 130, 142, '#f6f4ef', TINTE, 4, 2.4) + recht(1.5, 26, 127, 114.5, '#ecd9a0', 'none', 0) + linie(1.5, 26, 128.5, 26, '#a08a4a', 1.6) + recht(0, 0, 130, 142, 'none', TINTE, 4, 2.4)
    s += recht(42, -10, 8, 146, '#fff', TINTE, 1, 1.2) + ''.join(linie(42, 126 - 10 * i, 46, 126 - 10 * i, TINTE, 1) for i in range(13)) + recht(36, -14, 20, 6, STAHL, r=1)
    s += recht(130, 135, 18, 6, STAHL, r=0) + recht(148, 116, 26, 26, '#fff', TINTE, 3) + text(182, 121, 'Drucksensor', 'start', gr=13) + text(182, 138, 'am Boden', 'start', gr=13)
    s += text(88, 78, 'Diesel') + text(70, -22, 'Messstab', 'start', gr=13) + zeiger(68, -26, 47, -5) + boden(-60, 268, 143) + linie(-40, 26, -4, 26, TINTE, 1.2) + pfeil(-32, 84, 0, -58, TINTE, 1.3) + pfeil(-32, 84, 0, 58, TINTE, 1.3)
    return svg(s + text(-38, 88, '2.40 m', 'end'), -92, -40, 272, 156, 'Stehender Tank mit Diesel, einem Messstab und einem Drucksensor am Boden')


def f_wein():
    d = 'M 12 0 L 12 44 Q 12 58 0 70 Q -4 76 -4 88 L -4 172 Q -4 180 4 180 L 48 180 Q 56 180 56 172 L 56 88 Q 56 76 52 70 Q 40 58 40 44 L 40 0 Z'
    s = pfad(d, '#e3ecdf', TINTE, 2) + pfad('M 13 40 L 13 44 Q 13 58 1 70 Q -3 76 -3 88 L -3 172 Q -3 179 4 179 L 48 179 Q 55 179 55 172 L 55 88 Q 55 76 51 70 Q 39 58 39 44 L 39 40 Z', '#a8324a', 'none')
    s += recht(12.5, 0, 27, 22, '#d6b184', TINTE, 1, 1.2) + pfad(d, 'none', TINTE, 2) + recht(2, 104, 48, 44, '#fbf7ee', GRAU, 1, 1) + recht(9, -3, 34, 6, GRAU, TINTE, 1, 1)
    s += text(74, 14, 'Korken', 'start') + zeiger(70, 9, 30, 11) + text(74, 38, 'Luft: 12 ml bei 15 °C', 'start') + zeiger(70, 33, 27, 31) + text(74, 86, 'Wein: 750 ml', 'start') + zeiger(70, 81, 40, 81) + boden(-40, 226, 181)
    return svg(s, -44, -12, 230, 194, 'Flasche Wein mit Korken. Zwischen Korken und Wein ist wenig Luft.')


def f_schlauchboot():
    s = pfad('M -30 74 L 10 24 L 44 52 L 92 4 L 150 60 L 186 34 L 238 74 Z', '#dcd9cf', '#b9b3a4', 1) + recht(-30, 74, 300, 40, NASS, 'none', 0) + linie(-30, 74, 270, 74, NASSRAND, 1.8)
    s += pfad('M 40 60 Q 30 60 30 70 Q 30 82 44 82 L 186 82 Q 206 80 214 58 Q 214 50 204 52 Q 196 60 182 60 Z', '#e8743b', TINTE, 2) + zug([(60, 60), (62, 82)], '#a04a20', 1.2) + zug([(110, 60), (110, 82)], '#a04a20', 1.2) + zug([(160, 60), (160, 82)], '#a04a20', 1.2)
    s += recht(36, 40, 10, 32, '#4a4a4a', TINTE, 2) + linie(41, 72, 41, 94, GRAU, 4) + kreis(134, 71, 3.4, '#fff', TINTE, 1.4) + text(134, 104, 'Ventil', gr=13) + zeiger(134, 92, 134, 72)
    return svg(s, -34, -2, 274, 118, 'Schlauchboot auf einem Bergsee')


# ── Zusatz ────────────────────────────────────────────────────────────────────────────────────────
def f_zwei_staebe():
    s = recht(-10, 150, 170, 16, GRAU) + recht(30, 50, 18, 100, FLAECHE) + recht(96, 8, 18, 142, FLAECHE) + strich(48, 50, 190, 50) + strich(114, 8, 190, 8)
    s += pfeil(182, 29, 0, -21, TINTE, 1.3) + pfeil(182, 29, 0, 21, TINTE, 1.3) + text(192, 34, '100 mm', 'start') + text(24, 104, 'Stab 1', 'end') + text(120, 104, 'Stab 2', 'start') + text(75, 186, 'Grundplatte', gr=13)
    return svg(s, -34, -4, 250, 194, 'Zwei verschieden lange Stäbe stehen fest auf einer Grundplatte, die oberen Enden sind 100 mm auseinander')


def f_leiste(hoch=False):
    s = recht(-26, -60, 26, 100, BETON) + recht(280, -60, 26, 100, BETON) + recht(-26, 40, 332, 12, BETON, r=0)
    if hoch:
        s += zug([(0, 36), (140, -8), (280, 36)], KUPFER, 7) + zug([(0, 36), (140, -8), (280, 36)], '#f3cfae', 1.5) + strich(0, 36, 280, 36) + pfeil(140, 14, 0, -17, TINTE, 1.3) + pfeil(140, 14, 0, 21, TINTE, 1.3) + zeichen(148, 24, 'h') + text(50, -4, 'halbe Leiste', gr=13)
        return svg(s + text(140, 72, 'stark übertrieben gezeichnet', gr=13, farbe=GRAU), -32, -66, 312, 80, 'Die Leiste ist in der Mitte geknickt und steht dort um h über dem Boden', OHNE)
    return svg(s + recht(0, 33, 280, 7, KUPFER, r=0) + text(140, 22, 'Leiste aus Kupfer, 3.0 m') + text(-13, -66, 'Wand', gr=13) + text(293, -66, 'Wand', gr=13), -36, -80, 316, 58, 'Eine Leiste aus Kupfer liegt am Boden genau zwischen zwei Wänden')


def f_kammern():
    s = recht(-6, -6, 292, 92, STAHL, r=3) + recht(0, 0, 280, 80, GAS, TINTE, 0, 1.2) + recht(135, 0, 10, 80, GRAU, TINTE, 0, 1.2)
    s += text(67, 36, 'Kammer 1') + text(67, 56, '3.0 l, 20 °C') + text(213, 36, 'Kammer 2') + text(213, 56, '3.0 l, 20 °C') + text(140, -18, 'beweglicher Kolben', gr=13) + zeiger(140, -13, 140, 14)
    s += recht(20, 86, 14, 10, GRAU) + recht(246, 86, 14, 10, GRAU) + boden(-20, 300, 96)
    return svg(s, -24, -34, 304, 108, 'Liegender, geschlossener Zylinder. Ein beweglicher Kolben teilt ihn in zwei gleich grosse Kammern mit Gas.')


def f_wuerfel():
    s = flaeche([(0, 40), (90, 40), (90, 130), (0, 130)], '#c9cfd6') + flaeche([(0, 40), (34, 14), (124, 14), (90, 40)], '#dfe3e8') + flaeche([(90, 40), (124, 14), (124, 104), (90, 130)], '#aab2bb')
    s += boden(-30, 176, 130) + text(45, 90, 'Zink') + linie(0, 150, 90, 150, TINTE, 1.2) + pfeil(20, 150, -20, 0, TINTE, 1.2) + pfeil(70, 150, 20, 0, TINTE, 1.2)
    return svg(s + text(45, 168, '10.000 cm'), -34, 6, 180, 174, 'Würfel aus Zink mit 10.000 cm Kantenlänge')


# ── Rechenhilfen für pruefung: kleine Schritte, Halbierungssuche, Eigenschaften ───────────────────
def urteil(x):
    return 'Richtig' if x else 'Falsch'


def vergleich(x, y, worte=('kleiner', 'gleich gross', 'grösser')):
    x, y = Q.von(x).v, Q.von(y).v
    return worte[1 if abs(x - y) <= 1e-9 * max(abs(x), abs(y)) else 2 if x > y else 0]


def dehnung(x0, koeff, t1, t2, zehn=-6):
    """Änderung von x0 (Länge, Volumen, Höhe) von t1 auf t2 in °C, in tausend gleichen Schritten; koeff in 10^zehn je Kelvin."""
    summe = 0 * x0
    for _ in range(1000):
        summe = summe + x0 * (koeff * 10 ** zehn * (t2 - t1) / 1000)
    return summe


def suche(f, ziel, a, b):
    """Halbierungssuche nach x zwischen a und b mit f(x) = ziel, f steigend oder fallend."""
    ziel = Q.von(ziel).v
    steigend = Q.von(f(b)).v > Q.von(f(a)).v
    for _ in range(80):
        x = (a + b) / 2
        a, b = (x, b) if (Q.von(f(x)).v < ziel) == steigend else (a, x)
    return (a + b) / 2


def in_grad(x, stellen=0):
    """Celsius-Temperatur, auf so viele Stellen gerundet, als Temperatur in Kelvin."""
    return Q(round(x, stellen) + NULLPUNKT, K.d)


METALLE = {'Kupfer': 17, 'Messing': 18.4, 'Aluminium': 23.8, 'Zink': 29}


def metall(koeff):
    """Der Stoff, dessen Koeffizient (in 10^-6 je Kelvin) am nächsten liegt."""
    return min(METALLE, key=lambda n: abs(METALLE[n] - koeff))


def wo_minimum(f, xs):
    return min(xs, key=f)


def tendenz(f, a, b, worte=('Es nimmt ab.', 'Es bleibt gleich.', 'Es nimmt zu.')):
    return vergleich(f(b), f(a), worte)


def schichtung(temps, dichte):
    """Pakete derselben Flüssigkeit mit verschiedener Temperatur: die dichteste liegt unten. Gibt die Temperaturen von unten nach oben."""
    return sorted(temps, key=dichte, reverse=True)


def rho_wasser(theta):
    return 1000 / (1000 + volumen_wasser(theta) / 1000)


def rho_wasser_weit(theta):
    """Über 7 °C genügt für die Reihenfolge, dass die Dichte mit der Temperatur abnimmt."""
    return rho_wasser(theta) if theta <= 7 else rho_wasser(7) - 1e-5 * (theta - 7)


R_GAS = 8.314                                                     # J/(mol·K), nur hier zur Kontrolle über die Teilchenmenge


def menge(p, V, theta):
    """Stoffmenge in mol aus Druck, Volumen und Celsius-Temperatur."""
    return (Q.von(p) * V).v / (R_GAS * (theta + NULLPUNKT))


def druck(n, V, theta):
    return Q(n * R_GAS * (theta + NULLPUNKT) / V.v, Pa.d)


def volumen(n, p, theta):
    return Q(n * R_GAS * (theta + NULLPUNKT) / p.v, (m ** 3).d)


def temperatur(n, p, V, stellen=1):
    """Celsius-Temperatur aus Menge, Druck und Volumen, gerundet, als Temperatur in Kelvin."""
    return in_grad((p * V).v / (n * R_GAS) - NULLPUNKT, stellen)


def stoesse(bild):
    """Vergleich mit dem Anfang: (Tempo der Teilchen, Abstand der Wände)."""
    (_, h0, v0), (_, h1, v1) = KOLBENBILD['Anfang'], KOLBENBILD[bild]
    return v1 / v0, h1 / h0


def kolbenbild(tempo, hoehe):
    """tempo und hoehe: 0 gleich, 1 grösser, -1 kleiner als am Anfang."""
    zeichen_ = lambda x: 0 if abs(x - 1) < 1e-9 else 1 if x > 1 else -1
    return [b for b in KOLBENBILD if b != 'Anfang' and tuple(map(zeichen_, stoesse(b))) == (tempo, hoehe)][0]


def gleich_bei(a, b):
    """Welche Grösse ist in den Zuständen a und b des p-V-Diagramms gleich?"""
    (va, pa), (vb, pb) = PV[a], PV[b]
    return 'der Druck' if pa == pb else 'das Volumen' if va == vb else 'die Temperatur' if abs(pa * va - pb * vb) < 1e-9 else ''


def dreisatz(p=1, T=1, V=1, gesucht='V', worte=()):
    """Alle drei Grössen als Vielfaches des Anfangswerts, die gesuchte aus p V / T = 1."""
    x = {'V': T / p, 'p': T / V, 'T': p * V}[gesucht]
    return worte[[1 / 3, 1, 3].index(min((1 / 3, 1, 3), key=lambda q: abs(q - x)))] if min(abs(x - q) for q in (1 / 3, 1, 3)) < 1e-9 else ''


def dichte_bei(rho, p1, theta1, p2, theta2):
    """Dichte im Zustand 2: dieselbe Masse im neuen Volumen."""
    v1 = 1 * m ** 3
    return rho * v1 / volumen(menge(p1, v1, theta1), p2, theta2)


def luftsaeule(tiefe, luft, l_oben):
    """Länge der Luftsäule in der Tiefe (m) bei überall gleicher Temperatur, Luftdruck in Pa."""
    return l_oben * luft / (luft + 1000 * 9.81 * tiefe)


def zwei_staebe(a1, a2, unterschied):
    """Längen zweier Stäbe, deren Unterschied sich zwischen 0 und 100 °C nicht ändert: Halbierungssuche für Stab 1."""
    l1 = suche(lambda x: dehnung(x + unterschied, a2, 0, 100) - dehnung(x, a1, 0, 100), 0, 1, 5000)
    return l1, l1 + unterschied


def knick(l0, laenger):
    """Höhe des Knicks: So lange heben, bis zwei gerade Hälften zusammen um laenger länger sind als l0."""
    return suche(lambda h: 2 * math.hypot(l0 / 2, h) - l0, laenger, 0, l0)


def kammern(v0, theta0, theta1):
    """Volumen von Kammer 1, wenn nur sie auf theta1 erwärmt wird: Kolben verschieben, bis beide Drücke gleich sind (Druck am Anfang 1)."""
    p = lambda v, th: v0 / v * (th + NULLPUNKT) / (theta0 + NULLPUNKT)
    return suche(lambda v: p(v, theta1) - p(2 * v0 - v, theta0), 0, 0.01, 2 * v0 - 0.01)


HILFEN = dict(zwei_staebe=zwei_staebe, knick=knick, kammern=kammern, dreisatz=dreisatz, dichte_bei=dichte_bei, luftsaeule=luftsaeule, menge=menge, druck=druck, volumen=volumen, temperatur=temperatur, stoesse=stoesse, kolbenbild=kolbenbild, gleich_bei=gleich_bei, PV=PV,
              rho_wasser_weit=rho_wasser_weit, volumen_wasser=volumen_wasser, wo_minimum=wo_minimum, tendenz=tendenz, schichtung=schichtung, rho_wasser=rho_wasser, kuehl_unten=kuehl_unten, kuehl_oben=kuehl_oben, urteil=urteil, vergleich=vergleich, dehnung=dehnung, suche=suche, in_grad=in_grad, metall=metall)

AUFGABEN = [

 # ── A Längenausdehnung ──
 dict(id='ak1', abschnitt='A', kompetenz='5.3-1', stufe='kern', titel='Derselbe Stab, zweimal', lernen='laenge', figur=f_stabteilchen(),
  auftrag=r'Die zwei Bilder zeigen denselben Metallstab bei zwei verschiedenen Temperaturen.', teile=[
  w(r'In welchem Bild ist der Stab wärmer?', ('Bild 1', 'Bild 2'), 'Bild 2',
    r'<p>In Bild 2 schwingen die Teilchen weiter um ihren Platz. Das bedeutet eine höhere Temperatur. Dabei rücken die Teilchen im Mittel etwas auseinander, und der Stab wird länger.</p>', "'Bild 2' if 11 - 5.5 > 7.5 - 5.5 else 'Bild 1'"),
  w(r'Warum ist der warme Stab länger?', ('Die Teilchen sind grösser geworden.', 'Der mittlere Abstand der Teilchen ist grösser geworden.', 'Der Stab hat mehr Teilchen.'), 'Der mittlere Abstand der Teilchen ist grösser geworden.',
    r'<p>Zähle nach: In beiden Bildern sind es gleich viele Teilchen, und sie sind gleich gross. Nur die Abstände haben zugenommen, weil stärker schwingende Teilchen mehr Platz brauchen.</p>', "'Der mittlere Abstand der Teilchen ist grösser geworden.' if 24 > 20 else ''"),
  w(r'Wie verändert sich die Masse des Stabs beim Erwärmen?', ('Sie wird kleiner.', 'Sie bleibt gleich.', 'Sie wird grösser.'), 'Sie bleibt gleich.',
    r'<p>Es kommen keine Teilchen dazu und es gehen keine weg. Die Masse bleibt gleich, das Volumen wird etwas grösser.</p>', "vergleich(12*3, 12*3, ('Sie wird kleiner.', 'Sie bleibt gleich.', 'Sie wird grösser.'))"),
 ]),

 dict(id='ak2', abschnitt='A', kompetenz='5.3-1', stufe='kern', titel='Dachrinne aus Kupfer', lernen='laenge', figur=f_rinne(),
  auftrag=r'Eine Dachrinne aus Kupfer (\(\alpha = 17 \cdot 10^{-6}\;\text{K}^{-1}\)) wird bei \(5\;°\text{C}\) montiert und ist dann \(9.0\;\text{m}\) lang. Links ist sie befestigt, rechts kann sie sich frei bewegen.', teile=[
  t(r'Um wie viele Millimeter ist sie länger, wenn sie in der Sommersonne \(65\;°\text{C}\) warm ist?', r'\(9.18\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Längenausdehnung mit \(\Delta T = \vartheta_2 - \vartheta_1\)</p>\[ \Delta l = \alpha \cdot l_0 \cdot \Delta T \]\[ \Delta T = 65\;°\text{C} - 5\;°\text{C} = 60\;\text{K} \]\[ \Delta l = 17 \cdot 10^{-6}\;\text{K}^{-1} \cdot 9.0\;\text{m} \cdot 60\;\text{K} \]\[ \Delta l = 0.00918\;\text{m} = 9.18\;\text{mm} \]<p>Von Metern in Millimeter geht es mal \(1000\).</p>',
    'dehnung(9.0*m, 17, 5, 65)', werte=dict(vartheta_1='grad_c(5)', vartheta_2='grad_c(65)', alpha='17e-6/K', l_0='9.0*m', DT='60*K', Dl='17e-6/K*9.0*m*60*K')),
  t(r'Wohin und um wie viele Millimeter verschiebt sich das freie Ende gegenüber der Montage, wenn die Rinne im Winter \(-15\;°\text{C}\) kalt ist?', r'\(3.06\;\text{mm}\) nach links',
    r'<p><strong>Ansatz:</strong> Längenausdehnung, die Temperaturänderung ist nun negativ.</p>\[ \Delta T = -15\;°\text{C} - 5\;°\text{C} = -20\;\text{K} \]\[ \Delta l = \alpha \cdot l_0 \cdot \Delta T \]\[ \Delta l = 17 \cdot 10^{-6}\;\text{K}^{-1} \cdot 9.0\;\text{m} \cdot (-20\;\text{K}) \]\[ \Delta l = -0.00306\;\text{m} = -3.06\;\text{mm} \]<p>Das Minus bedeutet kürzer. Weil die Rinne links fest ist, verschiebt sich das rechte Ende um \(3.06\;\text{mm}\) nach links.</p>',
    '-dehnung(9.0*m, 17, 5, -15)', werte=dict(alpha='17e-6/K', l_0='9.0*m', DT='-20*K', Dl='17e-6/K*9.0*m*(-20)*K')),
 ]),

 dict(id='ak3', abschnitt='A', kompetenz='5.3-1', stufe='kern', titel='Handlauf am Fussgängersteg', lernen='laenge', figur=f_handlauf(),
  auftrag=r'Der Handlauf eines Stegs besteht aus Rohren aus Chromstahl (\(\alpha = 16 \cdot 10^{-6}\;\text{K}^{-1}\)). Jedes Rohr ist \(6.0\;\text{m}\) lang, links fest und rechts gleitend gelagert. Bei \(12\;°\text{C}\) ist die Fuge zwischen zwei Rohren \(7.0\;\text{mm}\) breit. Die Ausdehnung des Stegs selbst wird vernachlässigt. Die Figur ist nicht massstäblich.', teile=[
  t(r'Wie breit ist die Fuge, wenn sich die Rohre in der Sonne auf \(52\;°\text{C}\) erwärmen?', r'\(3.16\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Rohr 1 wächst nach rechts in die Fuge hinein. Der linke Rand von Rohr 2 bleibt am Ort, weil Rohr 2 dort fest ist. Die Fuge \(f\) wird also um die Verlängerung eines Rohrs schmaler. Erwärmung: \(\Delta T = 52\;°\text{C} - 12\;°\text{C} = 40\;\text{K}\)</p>\[ \Delta l = \alpha \cdot l_0 \cdot \Delta T \]\[ \Delta l = 16 \cdot 10^{-6}\;\text{K}^{-1} \cdot 6.0\;\text{m} \cdot 40\;\text{K} \]\[ \Delta l = 0.00384\;\text{m} = 3.84\;\text{mm} \]\[ f = f_0 - \Delta l \]\[ f = 7.0\;\text{mm} - 3.84\;\text{mm} = 3.16\;\text{mm} \]',
    '7.0*mm - dehnung(6.0*m, 16, 12, 52)', werte=dict(alpha='16e-6/K', l_0='6.0*m', DT='40*K', f_0='7.0*mm', Dl='16e-6/K*6.0*m*40*K', f='7.0*mm - 16e-6/K*6.0*m*40*K')),
  t(r'Bei welcher Temperatur wäre die Fuge gerade geschlossen?', r'\(84.9\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Ein Rohr ist dann um die ganze Fuge länger, also \(\Delta l = 7.0\;\text{mm} = 0.0070\;\text{m}\).</p>\[ \Delta l = \alpha \cdot l_0 \cdot \Delta T \]\[ \Delta T = \frac{\Delta l}{\alpha \cdot l_0} \]\[ \Delta T = \frac{0.0070\;\text{m}}{16 \cdot 10^{-6}\;\text{K}^{-1} \cdot 6.0\;\text{m}} \approx 72.9\;\text{K} \]\[ \vartheta_2 = 12\;°\text{C} + 72.9\;\text{K} = 84.9\;°\text{C} \]<p>Das liegt weit über den \(52\;°\text{C}\) aus a). Die Fuge hat also noch Reserve.</p>',
    'in_grad(suche(lambda t2: dehnung(6.0*m, 16, 12, t2), 7.0*mm, 12, 200), 1)', werte=dict(alpha='16e-6/K', l_0='6.0*m', Dl='7.0*mm', DT='7.0e-3/(16e-6*6.0)*K', vartheta_2='grad_c(12 + 7.0e-3/(16e-6*6.0))')),
 ]),

 dict(id='ak4', abschnitt='A', kompetenz='5.3-1', stufe='kern', titel='Stab ohne Etikette', lernen='laenge', figur=f_messuhr(),
  auftrag=r'Ein Metallstab ist bei \(20\;°\text{C}\) genau \(500\;\text{mm}\) lang. Er wird gleichmässig auf \(95\;°\text{C}\) erwärmt. Die Messuhr zeigt, dass er dabei um \(0.69\;\text{mm}\) länger wird.', teile=[
  t(r'Berechne den Längenausdehnungskoeffizienten des Metalls.', r'\(\alpha = 1.84 \cdot 10^{-5}\;\text{K}^{-1}\)',
    r'<p><strong>Ansatz:</strong> Längenausdehnung nach \(\alpha\) umstellen, mit \(\Delta T = 95\;°\text{C} - 20\;°\text{C} = 75\;\text{K}\).</p>\[ \Delta l = \alpha \cdot l_0 \cdot \Delta T \]\[ \alpha = \frac{\Delta l}{l_0 \cdot \Delta T} \]\[ \alpha = \frac{0.69\;\text{mm}}{500\;\text{mm} \cdot 75\;\text{K}} = 1.84 \cdot 10^{-5}\;\text{K}^{-1} \]<p>Die beiden Längen stehen in derselben Einheit, darum kürzen sich die Millimeter.</p>',
    'suche(lambda x: dehnung(500*mm, x, 20, 95), 0.69*mm, 1, 100)*1e-6/K', werte=dict(alpha='0.69*mm/(500*mm*75*K)', l_0='500*mm', Dl='0.69*mm', DT='75*K')),
  w(r'Aus welchem Metall ist der Stab? Werte von \(\alpha\) in \(10^{-6}\;\text{K}^{-1}\): Kupfer 17, Messing 18.4, Aluminium 23.8, Zink 29.', ('Kupfer', 'Messing', 'Aluminium', 'Zink'), 'Messing',
    r'<p>Umgeschrieben auf die Zehnerpotenz der Tabelle ist \(1.84 \cdot 10^{-5}\;\text{K}^{-1} = 18.4 \cdot 10^{-6}\;\text{K}^{-1}\). Das ist der Wert von Messing.</p>', 'metall(suche(lambda x: dehnung(500*mm, x, 20, 95), 0.69*mm, 1, 100))'),
  t(r'Wie lang müsste ein Stab aus demselben Metall sein, damit er bei der gleichen Erwärmung um \(2.0\;\text{mm}\) länger wird?', r'\(1.45\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Längenausdehnung nach \(l_0\) umstellen.</p>\[ l_0 = \frac{\Delta l}{\alpha \cdot \Delta T} \]\[ l_0 = \frac{0.0020\;\text{m}}{1.84 \cdot 10^{-5}\;\text{K}^{-1} \cdot 75\;\text{K}} \approx 1.45\;\text{m} \]<p>Kontrolle: Die Verlängerung ist rund dreimal so gross wie beim ersten Stab, also muss auch der Stab rund dreimal so lang sein.</p>',
    '500*mm*(2.0*mm/(0.69*mm))', werte=dict(alpha='0.69*mm/(500*mm*75*K)', l_0='500*mm*2.0/0.69', Dl='2.0*mm', DT='75*K')),
 ]),

 dict(id='ak5', abschnitt='A', kompetenz='5.3-1', stufe='kern', titel='Bohrung und Bolzen', lernen='laenge', figur=f_scheibe(),
  auftrag=r'Eine Platte aus Messing (\(\alpha = 18.4 \cdot 10^{-6}\;\text{K}^{-1}\)) hat bei \(20\;°\text{C}\) eine Bohrung von \(40.00\;\text{mm}\) Durchmesser. Ein Bolzen aus Stahl (\(\alpha = 12 \cdot 10^{-6}\;\text{K}^{-1}\)) passt bei \(20\;°\text{C}\) gerade hinein.', teile=[
  w(r'Nur die Platte wird gleichmässig erwärmt. Was geschieht mit der Bohrung?', ('Sie wird enger.', 'Sie bleibt gleich weit.', 'Sie wird weiter.'), 'Sie wird weiter.',
    r'<p>Alle Längen der Platte wachsen um denselben Anteil, auch der Umfang und der Durchmesser der Bohrung. Denk dir das Loch mit einer Messingscheibe gefüllt: Sie würde mitwachsen und passte immer noch genau hinein. Die Vorstellung, dass das Metall in das Loch hineinwächst, ist falsch.</p>', "vergleich(40 + 40*18.4e-6*150, 40, ('Sie wird enger.', 'Sie bleibt gleich weit.', 'Sie wird weiter.'))"),
  t(r'Wie gross ist der Durchmesser der Bohrung bei \(170\;°\text{C}\)?', r'\(40.11\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Der Durchmesser \(d\) dehnt sich aus wie eine Länge aus Messing, \(\Delta T = 170\;°\text{C} - 20\;°\text{C} = 150\;\text{K}\).</p>\[ \Delta d = \alpha \cdot d_0 \cdot \Delta T \]\[ \Delta d = 18.4 \cdot 10^{-6}\;\text{K}^{-1} \cdot 40.00\;\text{mm} \cdot 150\;\text{K} \]\[ \Delta d \approx 0.110\;\text{mm} \]\[ d = d_0 + \Delta d \]\[ d = 40.00\;\text{mm} + 0.110\;\text{mm} \approx 40.11\;\text{mm} \]',
    '40.00*mm + dehnung(40.00*mm, 18.4, 20, 170)', werte=dict(alpha='18.4e-6/K', d_0='40.00*mm', DT='150*K', Dd='18.4e-6/K*40*mm*150*K', d='40*mm + 18.4e-6/K*40*mm*150*K'), genau=True),
  w(r'Der Bolzen steckt in der Bohrung, und beide werden auf \(170\;°\text{C}\) erwärmt. Wie sitzt er dann?', ('fester', 'gleich', 'lockerer'), 'lockerer',
    r'<p>Bohrung und Bolzen werden beide grösser. Messing hat den grösseren Koeffizienten als Stahl, darum wächst die Bohrung stärker als der Bolzen. Es entsteht ein kleiner Spalt.</p>', "vergleich(dehnung(40.00*mm, 18.4, 20, 170), dehnung(40.00*mm, 12, 20, 170), ('fester', 'gleich', 'lockerer'))"),
 ]),

 dict(id='ak6', abschnitt='A', kompetenz='5.3-1', stufe='kern', titel='Auflaufform auf kaltem Stein', lernen='laenge', figur=f_form(),
  auftrag=r'Eine Auflaufform aus Keramik kommt heiss aus dem Ofen und wird auf eine nasse, kalte Steinplatte gestellt. Kurz darauf springt sie.', teile=[
  w(r'Welche Erklärung ist richtig?', ('Die Form ist so heiss, dass die Keramik schmilzt.', 'Die Unterseite kühlt schneller ab als das Innere und will sich stärker zusammenziehen.', 'Die ganze Form wird gleichmässig kleiner und reisst darum.'), 'Die Unterseite kühlt schneller ab als das Innere und will sich stärker zusammenziehen.',
    r'<p>Keramik leitet die Wärme schlecht. Die Unterseite wird schnell kalt, das Innere ist noch heiss. Die kalte Schicht will kürzer werden, die heisse Schicht darüber hält sie fest. In der Unterseite entsteht eine Zugspannung, und die spröde Keramik reisst. Würde die ganze Form gleichmässig abkühlen, zöge sie sich überall gleich zusammen, und es entstünde kaum Spannung.</p>',
    "'Die Unterseite kühlt schneller ab als das Innere und will sich stärker zusammenziehen.' if dehnung(0.3*m, 6, 200, 40) < dehnung(0.3*m, 6, 200, 180) else ''", figur_loesung=f_form(True)),
  w(r'Zwei Formen unterscheiden sich nur im Längenausdehnungskoeffizienten \(\alpha\) der Keramik. Welche hält einen schnellen Temperaturwechsel eher aus?', ('jene mit dem kleineren \\(\\alpha\\)', 'jene mit dem grösseren \\(\\alpha\\)', 'beide gleich gut'), 'jene mit dem kleineren \\(\\alpha\\)',
    r'<p>Bei gleichem Temperaturunterschied zwischen Unterseite und Innerem ist die Längenänderung umso kleiner, je kleiner \(\alpha\) ist. Die Schichten ziehen dann weniger stark aneinander.</p>',
    "vergleich(dehnung(0.3*m, 3, 40, 200), dehnung(0.3*m, 6, 40, 200), ('jene mit dem kleineren \\\\(\\\\alpha\\\\)', 'beide gleich gut', 'jene mit dem grösseren \\\\(\\\\alpha\\\\)'))"),
 ]),

 dict(id='av1', abschnitt='A', kompetenz='5.3-1', stufe='vertiefung', titel='Zwei Profile aufeinander', lernen='laenge', figur=f_streifen(),
  auftrag=r'Ein Profil aus Aluminium (\(\alpha = 23.8 \cdot 10^{-6}\;\text{K}^{-1}\)) liegt auf einem Profil aus Stahl (\(\alpha = 12 \cdot 10^{-6}\;\text{K}^{-1}\)). Bei \(20\;°\text{C}\) sind beide \(3.2\;\text{m}\) lang. Sie sind nur am linken Ende miteinander verschraubt und haben immer die gleiche Temperatur.', teile=[
  t(r'Um wie viel steht das Aluminiumprofil bei \(65\;°\text{C}\) rechts vor?', r'\(1.70\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Beide Profile werden länger, gesucht ist der Unterschied \(d\) der Verlängerungen. Die Erwärmung ist \(\Delta T = 65\;°\text{C} - 20\;°\text{C} = 45\;\text{K}\).</p>\[ d = \alpha_A \cdot l_0 \cdot \Delta T - \alpha_S \cdot l_0 \cdot \Delta T \]\[ d = (\alpha_A - \alpha_S) \cdot l_0 \cdot \Delta T \]\[ \alpha_A - \alpha_S = 11.8 \cdot 10^{-6}\;\text{K}^{-1} \]\[ d = 11.8 \cdot 10^{-6}\;\text{K}^{-1} \cdot 3.2\;\text{m} \cdot 45\;\text{K} \]\[ d \approx 0.00170\;\text{m} = 1.70\;\text{mm} \]',
    'dehnung(3.2*m, 23.8, 20, 65) - dehnung(3.2*m, 12, 20, 65)', werte=dict(alpha_A='23.8e-6/K', alpha_S='12e-6/K', l_0='3.2*m', DT='45*K', d='11.8e-6/K*3.2*m*45*K')),
  t(r'Bei welcher Temperatur unter \(20\;°\text{C}\) ist das Aluminiumprofil um \(1.0\;\text{mm}\) kürzer als das Stahlprofil?', r'\(-6.5\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> dieselbe Gleichung mit \(d = -1.0\;\text{mm} = -0.0010\;\text{m}\), nach \(\Delta T\) umgestellt.</p>\[ \Delta T = \frac{d}{(\alpha_A - \alpha_S) \cdot l_0} \]\[ \Delta T = \frac{-0.0010\;\text{m}}{11.8 \cdot 10^{-6}\;\text{K}^{-1} \cdot 3.2\;\text{m}} \approx -26.5\;\text{K} \]\[ \vartheta_2 = 20\;°\text{C} - 26.5\;\text{K} = -6.5\;°\text{C} \]',
    'in_grad(suche(lambda t2: dehnung(3.2*m, 23.8, 20, t2) - dehnung(3.2*m, 12, 20, t2), -1.0*mm, -80, 20), 1)', werte=dict(alpha_A='23.8e-6/K', alpha_S='12e-6/K', l_0='3.2*m', d='-1.0*mm', DT='-1.0e-3/(11.8e-6*3.2)*K', vartheta_2='grad_c(20 - 1.0e-3/(11.8e-6*3.2))')),
  w(r'Nun werden die Profile auf der ganzen Länge fest miteinander verschraubt und erwärmt. Was geschieht?', ('Sie bleiben gerade.', 'Sie biegen sich, Aluminium liegt aussen.', 'Sie biegen sich, Stahl liegt aussen.'), 'Sie biegen sich, Aluminium liegt aussen.',
    r'<p>Aluminium will länger werden als Stahl, kann aber nicht mehr vorstehen. In einem Bogen ist die äussere Seite länger als die innere. Darum liegt das Aluminium aussen. So arbeitet ein Bimetall.</p>', "vergleich(23.8, 12, ('Sie biegen sich, Stahl liegt aussen.', 'Sie bleiben gerade.', 'Sie biegen sich, Aluminium liegt aussen.'))", figur_loesung=f_streifen(True)),
 ]),

 dict(id='av2', abschnitt='A', kompetenz='5.3-1', stufe='vertiefung', titel='Vermessen im Winter', lernen='laenge', figur=f_massband(),
  auftrag=r'Ein Messband aus Stahl (\(\alpha = 12 \cdot 10^{-6}\;\text{K}^{-1}\)) zeigt bei \(20\;°\text{C}\) richtig an. Bei \(-10\;°\text{C}\) misst jemand damit eine Mauer und liest \(24.000\;\text{m}\) ab.', teile=[
  w(r'Was gilt für die abgelesene Länge?', ('Sie ist zu klein.', 'Sie stimmt.', 'Sie ist zu gross.'), 'Sie ist zu gross.',
    r'<p>Das kalte Band ist kürzer geworden, seine Striche liegen näher beieinander. Bis zum Ende der Mauer passen darum mehr Striche als bei \(20\;°\text{C}\), und man liest zu viel ab.</p>', "vergleich(1, 1 - 12e-6*30, ('Sie ist zu klein.', 'Sie stimmt.', 'Sie ist zu gross.'))", figur_loesung=f_massband(True)),
  t(r'Wie gross ist der Fehler?', r'\(8.64\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Das Stück des Bands bis zur Marke 24.000 m ist nur bei \(20\;°\text{C}\) genau \(24.000\;\text{m}\) lang. Gesucht ist, um wie viel dieses Stück kürzer geworden ist.</p>\[ \Delta T = -10\;°\text{C} - 20\;°\text{C} = -30\;\text{K} \]\[ \Delta l = \alpha \cdot l_0 \cdot \Delta T \]\[ \Delta l = 12 \cdot 10^{-6}\;\text{K}^{-1} \cdot 24.000\;\text{m} \cdot (-30\;\text{K}) \]\[ \Delta l = -0.00864\;\text{m} = -8.64\;\text{mm} \]<p>Die Mauer ist \(8.64\;\text{mm}\) kürzer als abgelesen, also \(23.991\;\text{m}\) lang.</p>',
    '24.000*m - (24.000*m + dehnung(24.000*m, 12, 20, -10))', werte=dict(alpha='12e-6/K', l_0='24.000*m', DT='-30*K', Dl='12e-6/K*24*m*(-30)*K')),
 ]),

 # ── B Volumenausdehnung ──
 dict(id='bk1', abschnitt='B', kompetenz='5.3-1', stufe='kern', titel='Olivenöl im Fass', lernen='volumen', figur=f_fass(),
  auftrag=r'In einem Fass von \(300\;\text{l}\) sind bei \(14\;°\text{C}\) genau \(296\;\text{l}\) Olivenöl (\(\gamma = 0.7 \cdot 10^{-3}\;\text{K}^{-1}\)). Die Ausdehnung des Fasses wird vernachlässigt.', teile=[
  t(r'Um wie viele Liter nimmt das Volumen des Öls zu, wenn es im Lagerraum \(26\;°\text{C}\) warm wird?', r'\(2.49\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> Volumenausdehnung mit \(\Delta T = 26\;°\text{C} - 14\;°\text{C} = 12\;\text{K}\)</p>\[ \Delta V = \gamma \cdot V_0 \cdot \Delta T \]\[ \Delta V = 0.7 \cdot 10^{-3}\;\text{K}^{-1} \cdot 296\;\text{l} \cdot 12\;\text{K} \]\[ \Delta V \approx 2.49\;\text{l} \]<p>Das Volumen darf in Litern bleiben, dann kommt auch die Änderung in Litern heraus.</p>',
    'dehnung(296*liter, 0.7, 14, 26, -3)', werte=dict(gamma='0.7e-3/K', V_0='296*liter', DT='12*K', DV='0.7e-3/K*296*liter*12*K')),
  t(r'Bei welcher Temperatur ist das Fass randvoll?', r'\(33.3\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Es hat noch Platz für \(\Delta V = 300\;\text{l} - 296\;\text{l} = 4\;\text{l}\). Die Volumenausdehnung wird nach \(\Delta T\) umgestellt.</p>\[ \Delta T = \frac{\Delta V}{\gamma \cdot V_0} \]\[ \Delta T = \frac{4\;\text{l}}{0.7 \cdot 10^{-3}\;\text{K}^{-1} \cdot 296\;\text{l}} \approx 19.3\;\text{K} \]\[ \vartheta_2 = 14\;°\text{C} + 19.3\;\text{K} = 33.3\;°\text{C} \]<p>Wird das Öl noch wärmer, drückt es gegen den Deckel. Darum lässt man in solchen Fässern Luft übrig.</p>',
    'in_grad(suche(lambda t2: 296*liter + dehnung(296*liter, 0.7, 14, t2, -3), 300*liter, 14, 90), 1)', werte=dict(gamma='0.7e-3/K', V_0='296*liter', DV='4*liter', DT='4/(0.7e-3*296)*K', vartheta_2='grad_c(14 + 4/(0.7e-3*296))')),
 ]),

 dict(id='bk2', abschnitt='B', kompetenz='5.3-1', stufe='kern', titel='Granitblock in der Sonne', lernen='volumen', figur=f_granit(),
  auftrag=r'Ein Block aus Granit (\(\alpha = 8 \cdot 10^{-6}\;\text{K}^{-1}\)) ist \(1.20\;\text{m}\) lang, \(0.80\;\text{m}\) tief und \(0.50\;\text{m}\) hoch. Er erwärmt sich im Lauf eines Tages überall von \(8\;°\text{C}\) auf \(38\;°\text{C}\).', teile=[
  t(r'Wie gross ist der Volumenausdehnungskoeffizient \(\gamma\) von Granit?', r'\(\gamma = 24 \cdot 10^{-6}\;\text{K}^{-1}\)',
    r'<p><strong>Ansatz:</strong> Ein fester Körper dehnt sich in drei Richtungen aus, darum gilt \(\gamma = 3 \cdot \alpha\).</p>\[ \gamma = 3 \cdot 8 \cdot 10^{-6}\;\text{K}^{-1} = 24 \cdot 10^{-6}\;\text{K}^{-1} \]',
    '(8e-6 + 8e-6 + 8e-6)/K', werte=dict(gamma='24e-6/K', alpha='8e-6/K')),
  t(r'Um wie viele Kubikzentimeter nimmt das Volumen des Blocks zu?', r'\(346\;\text{cm}^3\)',
    r'<p><strong>Ansatz:</strong> Volumenausdehnung, zuerst das Volumen am Morgen.</p>\[ V_0 = 1.20\;\text{m} \cdot 0.80\;\text{m} \cdot 0.50\;\text{m} = 0.48\;\text{m}^3 \]\[ \Delta T = 38\;°\text{C} - 8\;°\text{C} = 30\;\text{K} \]\[ \Delta V = \gamma \cdot V_0 \cdot \Delta T \]\[ \Delta V = 24 \cdot 10^{-6}\;\text{K}^{-1} \cdot 0.48\;\text{m}^3 \cdot 30\;\text{K} \]\[ \Delta V = 3.456 \cdot 10^{-4}\;\text{m}^3 \approx 346\;\text{cm}^3 \]<p>Umrechnung: \(1\;\text{m}^3 = 1\,000\,000\;\text{cm}^3\). Das ist etwa ein grosses Glas voll bei einem Block von \(480\;\text{l}\).</p>',
    '(1.20*m + dehnung(1.20*m, 8, 8, 38))*(0.80*m + dehnung(0.80*m, 8, 8, 38))*(0.50*m + dehnung(0.50*m, 8, 8, 38)) - 1.20*m*0.80*m*0.50*m', werte=dict(gamma='24e-6/K', V_0='1.20*m*0.80*m*0.50*m', DT='30*K', DV='24e-6/K*0.48*m**3*30*K')),
  w(r'Gleich viel Wasser (\(\gamma = 0.21 \cdot 10^{-3}\;\text{K}^{-1}\) bei \(20\;°\text{C}\)) wird ebenfalls um \(30\;\text{K}\) wärmer. Was dehnt sich stärker aus?', ('der Granit', 'beide gleich', 'das Wasser'), 'das Wasser',
    r'<p>Achte auf die Zehnerpotenz: \(0.21 \cdot 10^{-3} = 210 \cdot 10^{-6}\). Das ist fast neunmal so viel wie die \(24 \cdot 10^{-6}\) von Granit. Flüssigkeiten dehnen sich meist deutlich stärker aus als feste Körper.</p>', "vergleich(0.21e-3, 24e-6, ('der Granit', 'beide gleich', 'das Wasser'))"),
 ]),

 dict(id='bk3', abschnitt='B', kompetenz='5.3-1', stufe='kern', titel='Glycerin auf der Heizplatte', lernen='volumen', figur=f_glycerin(),
  auftrag=r'In einem Becherglas sind \(2.0\;\text{l}\) Glycerin von \(20\;°\text{C}\). Bei dieser Temperatur ist die Dichte \(1260\;\text{kg/m}^3\), und es gilt \(\gamma = 0.5 \cdot 10^{-3}\;\text{K}^{-1}\). Das Glycerin wird auf \(70\;°\text{C}\) erwärmt, nichts verdunstet.', teile=[
  t(r'Wie gross ist das Volumen bei \(70\;°\text{C}\)?', r'\(2.05\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> neues Volumen = altes Volumen plus Zunahme, mit \(\Delta T = 70\;°\text{C} - 20\;°\text{C} = 50\;\text{K}\)</p>\[ \Delta V = \gamma \cdot V_0 \cdot \Delta T \]\[ \Delta V = 0.5 \cdot 10^{-3}\;\text{K}^{-1} \cdot 2.0\;\text{l} \cdot 50\;\text{K} \]\[ \Delta V = 0.050\;\text{l} \]\[ V = V_0 + \Delta V = 2.0\;\text{l} + 0.050\;\text{l} = 2.05\;\text{l} \]',
    '2.0*liter + dehnung(2.0*liter, 0.5, 20, 70, -3)', werte=dict(gamma='0.5e-3/K', V_0='2.0*liter', DT='50*K', DV='0.5e-3/K*2.0*liter*50*K', V='2.0*liter + 0.050*liter')),
  t(r'Wie gross ist die Dichte bei \(70\;°\text{C}\)?', r'\(1229\;\text{kg/m}^3\)',
    r'<p><strong>Ansatz:</strong> Dichte = Masse durch Volumen. Die Masse bleibt beim Erwärmen gleich. Sie kommt aus dem Zustand am Anfang, \(2.0\;\text{l} = 0.0020\;\text{m}^3\).</p>\[ m = \rho_0 \cdot V_0 \]\[ m = 1260\;\text{kg/m}^3 \cdot 0.0020\;\text{m}^3 = 2.52\;\text{kg} \]\[ \rho = \frac{m}{V} = \frac{2.52\;\text{kg}}{0.00205\;\text{m}^3} \approx 1229\;\text{kg/m}^3 \]<p>Kürzer geht es mit \(\rho = \frac{\rho_0}{1 + \gamma \cdot \Delta T}\). Das Volumen fällt dabei heraus, die Dichte hängt also nicht von der Menge ab.</p>',
    '1260*kg/m**3/(1 + 0.5e-3*(70 - 20))', werte=dict(gamma='0.5e-3/K', DT='70*K - 20*K', rho_0='1260*kg/m**3', V_0='2.0*liter', m='2.52*kg', V='2.05*liter', rho='2.52*kg/(2.05*liter)'), genau=True),
 ]),

 dict(id='bk4', abschnitt='B', kompetenz='5.3-1', stufe='kern', titel='Ein Kilogramm Wasser', lernen='anomalie', figur=f_wasser(),
  auftrag=r'Das Volumen von \(1\;\text{kg}\) Wasser liegt zwischen \(0\;°\text{C}\) und \(7\;°\text{C}\) knapp über \(1000\;\text{cm}^3\). Das Diagramm zeigt für jede Temperatur, wie viele Kubikmillimeter \(\Delta V\) es darüber liegt.', beleg='Dichte von Wasser: Richtwerte', teile=[
  w(r'An welcher Stelle des Diagramms hat Wasser die grösste Dichte?', ('am linken Ende', 'am tiefsten Punkt', 'am rechten Ende'), 'am tiefsten Punkt',
    r'<p>Die Masse ist immer \(1\;\text{kg}\). Die Dichte ist dort am grössten, wo das Volumen am kleinsten ist, also am tiefsten Punkt der Kurve bei \(4\;°\text{C}\).</p>', "{0: 'am linken Ende', 4: 'am tiefsten Punkt', 7: 'am rechten Ende'}[wo_minimum(volumen_wasser, range(8))]"),
  w(r'Wasser von \(1\;°\text{C}\) wird auf \(3\;°\text{C}\) erwärmt. Was geschieht mit seinem Volumen?', ('Es nimmt ab.', 'Es bleibt gleich.', 'Es nimmt zu.'), 'Es nimmt ab.',
    r'<p>Zwischen \(0\;°\text{C}\) und \(4\;°\text{C}\) fällt die Kurve: Wasser zieht sich beim Erwärmen zusammen. Das ist die Anomalie des Wassers. Erst über \(4\;°\text{C}\) dehnt es sich beim Erwärmen aus wie die meisten Stoffe.</p>', 'tendenz(volumen_wasser, 1, 3)'),
  w(r'Ein Teich ist zugefroren, das Wasser darunter ist ruhig. Oben ist es \(1\;°\text{C}\) kalt, unten \(4\;°\text{C}\). Warum mischt sich das nicht?', ('Das Wasser oben hat die kleinere Dichte.', 'Das Wasser oben hat die grössere Dichte.', 'Beide Schichten haben dieselbe Dichte.'), 'Das Wasser oben hat die kleinere Dichte.',
    r'<p>Im Diagramm liegt der Punkt bei \(1\;°\text{C}\) höher als jener bei \(4\;°\text{C}\). Das kältere Wasser hat das grössere Volumen je Kilogramm, also die kleinere Dichte. Es schwimmt auf dem Wasser von \(4\;°\text{C}\). Tiere und Pflanzen haben darum am Grund flüssiges Wasser, solange der Teich nicht bis unten durchfriert.</p>',
    "'Das Wasser oben hat die kleinere Dichte.' if schichtung([1, 4], rho_wasser) == [4, 1] else ''"),
 ]),

 dict(id='bk5', abschnitt='B', kompetenz='5.3-1', stufe='kern', titel='Wärmeres Meer', lernen='meer', figur=f_meer(),
  auftrag=r'Modell für ein Meer: Das Becken hat senkrechte Wände, das Wasser kann sich nur nach oben ausdehnen. Die oberste Schicht von \(400\;\text{m}\) wird um \(0.90\;\text{K}\) wärmer, das Wasser darunter bleibt gleich warm. Rechne mit \(\gamma = 0.21 \cdot 10^{-3}\;\text{K}^{-1}\). Schmelzwasser von Gletschern kommt nicht dazu.', teile=[
  t(r'Um wie viele Zentimeter steigt der Meeresspiegel im Modell?', r'\(7.56\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Die Schicht hat die Grundfläche \(A\) und die Höhe \(h_0\). Weil \(A\) gleich bleibt, wächst nur die Höhe. In der Volumenausdehnung kürzt sich \(A\).</p>\[ A \cdot \Delta h = \gamma \cdot A \cdot h_0 \cdot \Delta T \]\[ \Delta h = \gamma \cdot h_0 \cdot \Delta T \]\[ \Delta h = 0.21 \cdot 10^{-3}\;\text{K}^{-1} \cdot 400\;\text{m} \cdot 0.90\;\text{K} \]\[ \Delta h = 0.0756\;\text{m} = 7.56\;\text{cm} \]',
    'dehnung(400*m, 0.21, 0, 0.90, -3)', werte=dict(gamma='0.21e-3/K', h_0='400*m', DT='0.90*K', Dh='0.21e-3/K*400*m*0.90*K', A='3.6e14*m**2')),
  w(r'Der Wert von \(\gamma\) gilt für \(20\;°\text{C}\). Das Meer ist grösstenteils kälter, und in kälterem Wasser ist \(\gamma\) kleiner. Wie ist der wirkliche Anstieg verglichen mit a)?', ('kleiner', 'gleich gross', 'grösser'), 'kleiner',
    r'<p>In \(\Delta h = \gamma \cdot h_0 \cdot \Delta T\) steht \(\gamma\) als Faktor. Kaltes Wasser dehnt sich bei gleicher Erwärmung weniger aus, der Anstieg ist also kleiner als \(7.56\;\text{cm}\).</p>', "vergleich(dehnung(400*m, 0.15, 0, 0.90, -3), dehnung(400*m, 0.21, 0, 0.90, -3))", werte=dict(gamma='0.21e-3/K', h_0='400*m', DT='0.90*K', Dh='0.21e-3/K*400*m*0.90*K')),
  w(r'Ein anderes Becken hat die doppelte Oberfläche, sonst ist alles gleich. Wie stark steigt dort der Meeresspiegel?', ('halb so stark', 'gleich stark', 'doppelt so stark'), 'gleich stark',
    r'<p>Im zweiten Becken ist doppelt so viel Wasser, das Volumen nimmt also doppelt so stark zu. Dieses Volumen verteilt sich aber auf die doppelte Fläche. In \(\Delta h = \gamma \cdot h_0 \cdot \Delta T\) kommt die Fläche nicht vor.</p>', "vergleich(dehnung(2*400*m**3, 0.21, 0, 0.9, -3)/(2*m**2), dehnung(400*m**3, 0.21, 0, 0.9, -3)/(1*m**2), ('halb so stark', 'gleich stark', 'doppelt so stark'))", werte=dict(gamma='0.21e-3/K', h_0='400*m', DT='0.90*K', Dh='0.21e-3/K*400*m*0.90*K')),
 ]),

 dict(id='bv1', abschnitt='B', kompetenz='5.3-1', stufe='vertiefung', titel='Randvoller Kolben', lernen='volumen', figur=f_kolben(),
  auftrag=r'Ein Glaskolben ist bei \(5\;°\text{C}\) bis zum Rand mit \(400\;\text{ml}\) Methanol gefüllt. Er steht in einer Schale. Im Labor werden Kolben und Methanol \(25\;°\text{C}\) warm, nichts verdunstet. Methanol: \(\gamma = 1.2 \cdot 10^{-3}\;\text{K}^{-1}\), Glas: \(\alpha = 8.5 \cdot 10^{-6}\;\text{K}^{-1}\).', teile=[
  t(r'Wie viele Milliliter Methanol fliessen in die Schale?', r'\(9.40\;\text{ml}\)',
    r'<p><strong>Ansatz:</strong> Das Methanol dehnt sich aus, der Innenraum des Kolbens auch. Er wächst so, als wäre er ganz aus Glas. Über den Rand fliesst der Unterschied. Erwärmung: \(\Delta T = 25\;°\text{C} - 5\;°\text{C} = 20\;\text{K}\).</p>\[ \Delta V_M = \gamma_M \cdot V_0 \cdot \Delta T \]\[ \Delta V_M = 1.2 \cdot 10^{-3}\;\text{K}^{-1} \cdot 400\;\text{ml} \cdot 20\;\text{K} \]\[ \Delta V_M = 9.6\;\text{ml} \]<p>Glas ist ein fester Körper, darum \(\gamma_G = 3 \cdot \alpha\):</p>\[ \gamma_G = 3 \cdot 8.5 \cdot 10^{-6}\;\text{K}^{-1} = 25.5 \cdot 10^{-6}\;\text{K}^{-1} \]\[ \Delta V_G = 25.5 \cdot 10^{-6}\;\text{K}^{-1} \cdot 400\;\text{ml} \cdot 20\;\text{K} \]\[ \Delta V_G = 0.204\;\text{ml} \]\[ \Delta V_M - \Delta V_G = 9.396\;\text{ml} \approx 9.40\;\text{ml} \]<p>Wer die Ausdehnung des Glases vergisst, rechnet nur rund \(2\;\%\) zu viel. Glas dehnt sich viel weniger aus als Methanol.</p>',
    'dehnung(400*ml, 1.2, 5, 25, -3) - 3*dehnung(400*ml, 8.5, 5, 25)', werte=dict(gamma_M='1.2e-3/K', gamma_G='25.5e-6/K', alpha='8.5e-6/K', V_0='400*ml', DT='20*K', DV_M='1.2e-3/K*400*ml*20*K', DV_G='25.5e-6/K*400*ml*20*K')),
  w(r'Der gleiche Versuch mit einem Kolben aus Kunststoff, dessen \(\alpha\) zehnmal so gross ist wie jenes von Glas: Wie viel fliesst in die Schale?', ('weniger', 'gleich viel', 'mehr'), 'weniger',
    r'<p>Der Innenraum des Kunststoffkolbens wächst stärker als jener des Glaskolbens. Darin hat mehr vom ausgedehnten Methanol Platz, und es fliesst weniger über. Ganz verhindern lässt sich das Überlaufen so nicht: \(10 \cdot 25.5 \cdot 10^{-6} = 0.255 \cdot 10^{-3}\) ist immer noch viel kleiner als \(1.2 \cdot 10^{-3}\).</p>', "vergleich(1.2e-3 - 3*85e-6, 1.2e-3 - 3*8.5e-6, ('weniger', 'gleich viel', 'mehr'))"),
 ]),

 dict(id='bv2', abschnitt='B', kompetenz='5.3-1', stufe='vertiefung', titel='Zylinder mit Kältering', lernen='anomalie', figur=[f_eisring(), f_kuehlkurven()],
  auftrag=r'Ein hoher Zylinder ist mit Wasser von \(10\;°\text{C}\) gefüllt. In halber Höhe kühlt ihn ein Ring mit einer Mischung aus Eis und Salz. Je ein Thermometer misst oben und unten. Das Diagramm zeigt den Verlauf vereinfacht.', beleg='Aufbau: Versuch von Thomas Charles Hope', teile=[
  w(r'Welche Kurve gehört zum unteren Thermometer?', ('Kurve 1', 'Kurve 2'), 'Kurve 1',
    r'<p>Das Wasser am Ring wird kälter als \(10\;°\text{C}\) und damit zuerst dichter. Es sinkt, und das untere Thermometer fällt zuerst. Oben bleibt das Wasser noch lange warm.</p>', "'Kurve 1' if schichtung([10, 6], rho_wasser_weit)[0] == 6 and kuehl_unten(12) < kuehl_oben(12) - 3 else ''"),
  w(r'Nach etwa 25 Minuten fällt Kurve 1 nicht weiter, dafür beginnt Kurve 2 zu fallen. Warum?', ('Der Ring kühlt nicht mehr.', 'Noch kälteres Wasser sinkt nicht mehr, es steigt auf.', 'Wasser kann nicht noch kälter werden.'), 'Noch kälteres Wasser sinkt nicht mehr, es steigt auf.',
    r'<p>Unten ist jetzt Wasser von \(4\;°\text{C}\), das hat die grösste Dichte. Am Ring wird das Wasser noch kälter. Dabei nimmt seine Dichte wieder ab, es steigt auf und kühlt den oberen Teil bis \(0\;°\text{C}\). Dass Wasser kälter als \(4\;°\text{C}\) werden kann, zeigt Kurve 2.</p>',
    "'Noch kälteres Wasser sinkt nicht mehr, es steigt auf.' if schichtung([4, 1], rho_wasser) == [4, 1] else ''"),
  w(r'Man wiederholt den Versuch mit einer Flüssigkeit, die sich bei jeder Temperatur beim Abkühlen zusammenzieht. Welcher Teil wird zuletzt kalt?', ('der untere', 'der obere', 'beide gleichzeitig'), 'der obere',
    r'<p>Bei dieser Flüssigkeit ist kälter immer auch dichter. Was am Ring abkühlt, sinkt während des ganzen Versuchs. Unten sammelt sich die kälteste Flüssigkeit, der obere Teil bleibt am längsten warm. Ein Umkehrpunkt wie bei Wasser fehlt.</p>', "'der obere' if schichtung([9, 5, 1], lambda x: -x) == [1, 5, 9] else ''"),
 ]),

 # ── C Ideales Gas: eine Grösse bleibt gleich ──
 dict(id='ck1', abschnitt='C', kompetenz='5.3-2', stufe='kern', titel='Teilchen im Zylinder', lernen='gas', figur=f_kolbenbilder(),
  auftrag=r'In einem dichten Zylinder mit Kolben ist ein Gas. Die Gasmenge bleibt gleich. Vom Zustand «Anfang» aus werden verschiedene Versuche gemacht.', teile=[
  w(r'Der Kolben wird festgeschraubt und das Gas erwärmt. Welches Bild passt?', ('Bild 1', 'Bild 2', 'Bild 3'), 'Bild 3',
    r'<p>Der Kolben bleibt, wo er ist, also ist das Volumen gleich wie am Anfang. Das warme Gas hat schnellere Teilchen, die Pfeile sind länger. Beides zeigt nur Bild 3. Die Teilchen prallen häufiger und stärker auf die Wände, der Druck ist grösser.</p>', 'kolbenbild(1, 0)'),
  w(r'Der Kolben wird langsam hineingedrückt. Die Temperatur bleibt dabei gleich. Welches Bild passt?', ('Bild 1', 'Bild 2', 'Bild 3'), 'Bild 1',
    r'<p>Das Volumen ist kleiner. Weil die Temperatur gleich bleibt, sind die Teilchen im Mittel gleich schnell wie am Anfang. Das zeigt Bild 1.</p>', 'kolbenbild(0, -1)'),
  w(r'Warum ist der Druck in Bild 1 grösser als am Anfang?', ('Die Teilchen treffen häufiger auf die Wände.', 'Jedes Teilchen prallt stärker auf die Wände.', 'Es sind mehr Teilchen im Zylinder.'), 'Die Teilchen treffen häufiger auf die Wände.',
    r'<p>Es sind gleich viele Teilchen, und sie sind gleich schnell. Der einzelne Aufprall ist also nicht stärker. Der Weg von Wand zu Wand ist aber kürzer, darum gibt es mehr Stösse in jeder Sekunde. Bei halbem Volumen ist der Druck doppelt so gross.</p>', "'Die Teilchen treffen häufiger auf die Wände.' if stoesse('Bild 1')[0] == 1 and stoesse('Bild 1')[1] < 1 else ''"),
 ]),

 dict(id='ck2', abschnitt='C', kompetenz='5.3-2', stufe='kern', titel='Luftkissen im Paket', lernen='spezial', figur=f_paket(),
  auftrag=r'Ein Luftkissen aus dünner Folie schützt ein Glas im Paket. Beim Einpacken ist der Luftdruck \(960\;\text{hPa}\), und die Luft im Kissen füllt \(1.8\;\text{l}\). Solange die Folie schlaff ist, herrscht im Kissen derselbe Druck wie aussen. Das Kissen ist dicht, und die Temperatur bleibt immer gleich.', teile=[
  t(r'Das Paket fliegt mit der Luftpost. Im Frachtraum ist der Luftdruck nur \(780\;\text{hPa}\). Welches Volumen hat die Luft im Kissen?', r'\(2.22\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> Gasmenge und Temperatur bleiben gleich, also ist \(p \cdot V\) gleich. Kleinerer Druck bedeutet grösseres Volumen.</p>\[ p_1 \cdot V_1 = p_2 \cdot V_2 \]\[ V_2 = \frac{p_1 \cdot V_1}{p_2} \]\[ V_2 = \frac{960\;\text{hPa} \cdot 1.8\;\text{l}}{780\;\text{hPa}} \approx 2.22\;\text{l} \]<p>Luftdrücke sind absolute Drücke, man darf sie direkt einsetzen.</p>',
    'volumen(menge(960*hPa, 1.8*liter, 20), 780*hPa, 20)', werte=dict(p='960*hPa', V='1.8*liter', p_1='960*hPa', V_1='1.8*liter', p_2='780*hPa', V_2='960*1.8/780*liter')),
  t(r'Bei einem Volumen von \(2.5\;\text{l}\) ist die Folie prall gespannt. Bei welchem Luftdruck ist es so weit?', r'\(691\;\text{hPa}\)',
    r'<p><strong>Ansatz:</strong> dieselbe Gleichung, nach dem Druck umgestellt. Zustand 1 ist wieder das Einpacken.</p>\[ p_2 = \frac{p_1 \cdot V_1}{V_2} \]\[ p_2 = \frac{960\;\text{hPa} \cdot 1.8\;\text{l}}{2.5\;\text{l}} \approx 691\;\text{hPa} \]<p>Fällt der Luftdruck noch tiefer, kann das Volumen kaum mehr wachsen. Dann ist der Druck im Kissen grösser als aussen, und es könnte platzen.</p>',
    'druck(menge(960*hPa, 1.8*liter, 20), 2.5*liter, 20)', werte=dict(p_1='960*hPa', V_1='1.8*liter', V_2='2.5*liter', p_2='960*1.8/2.5*hPa')),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='5.3-2', stufe='kern', titel='Feuerlöscher im Lieferwagen', lernen='reifen', figur=f_loescher(),
  auftrag=r'In einem Feuerlöscher steht das Löschmittel unter dem Druck eines Gases. Das Manometer zeigt bei \(18\;°\text{C}\) einen Überdruck von \(15.0\;\text{bar}\). Aussen ist der Luftdruck immer \(1.0\;\text{bar}\). Volumen und Menge des Gases bleiben gleich.', teile=[
  t(r'Wie gross ist der absolute Druck des Gases bei \(18\;°\text{C}\)?', r'\(16.0\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Der Überdruck wird vom Luftdruck \(p_0\) aus gezählt, der absolute Druck vom Vakuum aus.</p>\[ p = p_{\text{ü}} + p_0 \]\[ p = 15.0\;\text{bar} + 1.0\;\text{bar} = 16.0\;\text{bar} \]',
    '15.0*bar + 1.0*bar', werte=dict(p_ü='15.0*bar', p_0='1.0*bar', p='16.0*bar')),
  t(r'Der Lieferwagen steht in der Sonne, der Löscher wird \(52\;°\text{C}\) warm. Welchen Überdruck zeigt das Manometer?', r'\(16.9\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Volumen und Gasmenge bleiben gleich, also ist \(\frac{p}{T}\) gleich. Zuerst in Kelvin umrechnen:</p>\[ 18 + 273.15 = 291.15 \]\[ 52 + 273.15 = 325.15 \]\[ \frac{p_1}{T_1} = \frac{p_2}{T_2} \]\[ p_2 = p_1 \cdot \frac{T_2}{T_1} \]\[ p_2 = 16.0\;\text{bar} \cdot \frac{325.15\;\text{K}}{291.15\;\text{K}} \approx 17.87\;\text{bar} \]<p>Das ist der absolute Druck. Das Manometer zeigt den Überdruck:</p>\[ p_{\text{ü}} = p_2 - p_0 \]\[ p_{\text{ü}} = 17.87\;\text{bar} - 1.0\;\text{bar} \approx 16.9\;\text{bar} \]<p>Typischer Fehler: den Überdruck in das Verhältnis einsetzen.</p>',
    'druck(menge((15.0 + 1.0)*bar, liter, 18), liter, 52) - 1.0*bar', werte=dict(p='16.0*bar', T='291.15*K', p_1='16.0*bar', T_1='291.15*K', T_2='325.15*K', p_2='16.0*325.15/291.15*bar', p_0='1.0*bar', p_ü='(16.0*325.15/291.15 - 1.0)*bar')),
 ]),

 dict(id='ck4', abschnitt='C', kompetenz='5.3-2', stufe='kern', titel='Biogas unter der Folie', lernen='spezial', figur=f_biogas(),
  auftrag=r'Unter dem Foliendach eines Gärbehälters sind am frühen Morgen \(480\;\text{m}^3\) Biogas von \(8\;°\text{C}\). Das Dach hebt und senkt sich, der Druck des Gases bleibt dabei immer gleich. Während des Tages kommt kein Gas dazu, und es wird keines entnommen.', teile=[
  t(r'Welches Volumen hat das Gas am Nachmittag bei \(26\;°\text{C}\)?', r'\(511\;\text{m}^3\)',
    r'<p><strong>Ansatz:</strong> Druck und Gasmenge bleiben gleich, also ist \(\frac{V}{T}\) gleich.</p>\[ 8 + 273.15 = 281.15 \]\[ 26 + 273.15 = 299.15 \]\[ \frac{V_1}{T_1} = \frac{V_2}{T_2} \]\[ V_2 = V_1 \cdot \frac{T_2}{T_1} \]\[ V_2 = 480\;\text{m}^3 \cdot \frac{299.15\;\text{K}}{281.15\;\text{K}} \approx 511\;\text{m}^3 \]',
    'volumen(menge(bar, 480*m**3, 8), bar, 26)', werte=dict(V='480*m**3', T='281.15*K', V_1='480*m**3', T_1='281.15*K', T_2='299.15*K', V_2='480*299.15/281.15*m**3')),
  t(r'Bei \(525\;\text{m}^3\) ist das Dach ganz gewölbt. Bei welcher Temperatur ist das der Fall?', r'\(34.4\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> dieselbe Gleichung, nach \(T_2\) umgestellt</p>\[ T_2 = T_1 \cdot \frac{V_2}{V_1} \]\[ T_2 = 281.15\;\text{K} \cdot \frac{525\;\text{m}^3}{480\;\text{m}^3} \approx 307.5\;\text{K} \]\[ 307.5 - 273.15 = 34.35 \]<p>Das sind mit dem ungerundeten Wert von \(T_2\) rund \(34.4\;°\text{C}\).</p>',
    'temperatur(menge(bar, 480*m**3, 8), bar, 525*m**3)', werte=dict(V_1='480*m**3', T_1='281.15*K', V_2='525*m**3', T_2='281.15*525/480*K')),
  w(r'Jemand rechnet bei a): \(V_2 = 480\;\text{m}^3 \cdot \frac{26}{8} = 1560\;\text{m}^3\). Was ist falsch?', ('Der Bruch steht verkehrt herum.', 'Das Verhältnis gilt nur für Temperaturen in Kelvin.', 'Es fehlt der Druck.'), 'Das Verhältnis gilt nur für Temperaturen in Kelvin.',
    r'<p>Das Volumen ist proportional zur Temperatur in Kelvin, denn diese Skala beginnt beim absoluten Nullpunkt. Das Verhältnis ist \(\frac{299.15}{281.15} \approx 1.06\), nicht \(\frac{26}{8} = 3.25\). Der Druck fehlt zu Recht, weil er gleich bleibt.</p>', "'Das Verhältnis gilt nur für Temperaturen in Kelvin.' if abs(299.15/281.15 - 26/8) > 1 else ''", werte=dict(V_2='480*3.25*m**3')),
 ]),

 dict(id='ck5', abschnitt='C', kompetenz='5.3-2', stufe='kern', titel='Rundweg im Diagramm', lernen='spezial', figur=f_pv(),
  auftrag=r'Ein ideales Gas durchläuft nacheinander die Vorgänge 1 (von A nach B), 2 (von B nach C) und 3 (von C nach A). Die Gasmenge bleibt gleich. \(p\) ist der absolute Druck.', teile=[
  w(r'Welche Grösse ist in A und in B gleich?', ('der Druck', 'das Volumen', 'die Temperatur'), 'die Temperatur',
    r'<p>Druck und Volumen ändern sich beide. Prüfe das Produkt: In A ist \(3.0\;\text{bar} \cdot 2.0\;\text{l} = 6.0\;\text{bar} \cdot \text{l}\), in B ist \(2.0\;\text{bar} \cdot 3.0\;\text{l} = 6.0\;\text{bar} \cdot \text{l}\). Ist \(p \cdot V\) bei gleicher Gasmenge gleich, dann ist auch die Temperatur gleich. Die Kurve 1 ist eine Isotherme.</p>', "gleich_bei('A', 'B')", werte=dict(p='3.0*bar', V='2.0*liter')),
  w(r'Was geschieht mit der Temperatur beim Vorgang 2?', ('Sie sinkt.', 'Sie bleibt gleich.', 'Sie steigt.'), 'Sie sinkt.',
    r'<p>Beim Vorgang 2 bleibt der Druck bei \(2.0\;\text{bar}\), das Volumen nimmt von \(3.0\;\text{l}\) auf \(2.0\;\text{l}\) ab. Bei gleichem Druck ist das Volumen proportional zur Temperatur in Kelvin, also sinkt sie.</p>', "vergleich(PV['C'][0]*PV['C'][1], PV['B'][0]*PV['B'][1], ('Sie sinkt.', 'Sie bleibt gleich.', 'Sie steigt.'))"),
  t(r'In C ist die Temperatur \(300\;\text{K}\). Wie gross ist sie in A?', r'\(450\;\text{K}\)',
    r'<p><strong>Ansatz:</strong> Beim Vorgang 3 bleibt das Volumen gleich, also ist \(\frac{p}{T}\) gleich. Abgelesen: \(p_C = 2.0\;\text{bar}\) und \(p_A = 3.0\;\text{bar}\).</p>\[ \frac{p_C}{T_C} = \frac{p_A}{T_A} \]\[ T_A = T_C \cdot \frac{p_A}{p_C} \]\[ T_A = 300\;\text{K} \cdot \frac{3.0\;\text{bar}}{2.0\;\text{bar}} = 450\;\text{K} \]<p>In B ist die Temperatur ebenfalls \(450\;\text{K}\).</p>',
    "300*K*(PV['A'][0]*PV['A'][1])/(PV['C'][0]*PV['C'][1])", werte=dict(p='2.0*bar', T='300*K', p_C='2.0*bar', p_A='3.0*bar', T_C='300*K', T_A='450*K')),
 ]),

 dict(id='cv1', abschnitt='C', kompetenz='5.3-2', stufe='vertiefung', titel='Zwei Geraden, ein Gas', lernen='spezial', figur=f_vt(),
  auftrag=r'Dieselbe Menge eines idealen Gases wird zweimal erwärmt, jedes Mal bei gleich bleibendem Druck. Auf Gerade 1 ist der absolute Druck \(1.2\;\text{bar}\), auf Gerade 2 ist er anders.', teile=[
  w(r'Auf welcher Geraden ist der Druck grösser?', ('auf Gerade 1', 'auf Gerade 2', 'auf beiden gleich gross'), 'auf Gerade 2',
    r'<p>Vergleiche bei einer Temperatur, zum Beispiel bei \(300\;\text{K}\): Auf Gerade 2 hat das Gas nur \(2\;\text{l}\) statt \(3\;\text{l}\). Dieselbe Gasmenge bei gleicher Temperatur in weniger Raum bedeutet mehr Druck.</p>', "vergleich(menge(1*bar, 3*liter, 300 - 273.15), menge(1*bar, 2*liter, 300 - 273.15), ('auf Gerade 1', 'auf beiden gleich gross', 'auf Gerade 2'))"),
  t(r'Wie gross ist der Druck auf Gerade 2?', r'\(1.80\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Bei \(300\;\text{K}\) werden zwei Zustände mit gleicher Temperatur und gleicher Gasmenge verglichen, also ist \(p \cdot V\) gleich. Abgelesen: \(V_1 = 3.0\;\text{l}\) und \(V_2 = 2.0\;\text{l}\).</p>\[ p_1 \cdot V_1 = p_2 \cdot V_2 \]\[ p_2 = p_1 \cdot \frac{V_1}{V_2} \]\[ p_2 = 1.2\;\text{bar} \cdot \frac{3.0\;\text{l}}{2.0\;\text{l}} = 1.80\;\text{bar} \]',
    'druck(menge(1.2*bar, 3*liter, 300 - 273.15), 2*liter, 300 - 273.15)', werte=dict(p='1.2*bar', V='3.0*liter', p_1='1.2*bar', V_1='3.0*liter', V_2='2.0*liter', p_2='1.8*bar')),
  t(r'Bei welcher Temperatur in Grad Celsius hat das Gas auf Gerade 2 ein Volumen von \(4.0\;\text{l}\)? Dieser Punkt liegt ausserhalb des Diagramms.', r'\(327\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Auf Gerade 2 ist \(\frac{V}{T}\) gleich. Abgelesen: \(V_1 = 2.0\;\text{l}\) bei \(T_1 = 300\;\text{K}\).</p>\[ T_2 = T_1 \cdot \frac{V_2}{V_1} \]\[ T_2 = 300\;\text{K} \cdot \frac{4.0\;\text{l}}{2.0\;\text{l}} = 600\;\text{K} \]\[ 600 - 273.15 = 326.85 \]<p>Das sind rund \(327\;°\text{C}\).</p>',
    'temperatur(menge(1.8*bar, 2*liter, 300 - 273.15), 1.8*bar, 4.0*liter, 0)', werte=dict(V='2.0*liter', T='300*K', V_1='2.0*liter', V_2='4.0*liter', T_1='300*K', T_2='600*K')),
 ]),

 # ── D Ideales Gas: alle drei Grössen ändern sich ──
 dict(id='dk1', abschnitt='D', kompetenz='5.3-2', stufe='kern', titel='Zwei Änderungen auf einmal', lernen='gas',
  auftrag=r'Ein ideales Gas ist in einem dichten Zylinder mit Kolben. Die Gasmenge bleibt gleich, \(p\) ist der absolute Druck, und \(T\) ist die Temperatur in Kelvin. Zwei Grössen werden geändert. Was geschieht mit der dritten?', teile=[
  w(r'Druck und Temperatur werden beide verdoppelt. Das Volumen …', ('wird kleiner.', 'bleibt gleich.', 'wird grösser.'), 'bleibt gleich.',
    r'<p>Schau dir \(\frac{p \cdot V}{T}\) an, dieser Wert bleibt gleich. Verdoppeln sich \(p\) im Zähler und \(T\) im Nenner, dann muss \(V\) gleich bleiben.</p>', "dreisatz(p=2, T=2, gesucht='V', worte=('wird kleiner.', 'bleibt gleich.', 'wird grösser.'))", werte=dict(p='bar', V='liter', T='K')),
  w(r'Das Volumen wird halbiert, und die Temperatur steigt auf das 1.5-Fache. Der Druck …', ('sinkt auf einen Drittel.', 'bleibt gleich.', 'steigt auf das Dreifache.'), 'steigt auf das Dreifache.',
    r'<p>Geh in zwei Schritten: Das halbe Volumen allein verdoppelt den Druck. Die höhere Temperatur bringt nochmals den Faktor \(1.5\). Zusammen ist das \(2 \cdot 1.5 = 3\).</p>', "dreisatz(V=0.5, T=1.5, gesucht='p', worte=('sinkt auf einen Drittel.', 'bleibt gleich.', 'steigt auf das Dreifache.'))"),
 ]),

 dict(id='dk2', abschnitt='D', kompetenz='5.3-2', stufe='kern', titel='Luftfeder am Mountainbike', lernen='gas', figur=f_daempfer(),
  auftrag=r'In der Luftfeder eines Mountainbikes sind \(180\;\text{cm}^3\) Luft von \(15\;°\text{C}\) mit einem absoluten Druck von \(8.0\;\text{bar}\). Die Feder ist dicht, die Luftmenge bleibt gleich.', teile=[
  t(r'Bei einer Landung wird die Luft auf \(95\;\text{cm}^3\) zusammengedrückt und dabei \(80\;°\text{C}\) warm. Wie gross ist jetzt der absolute Druck?', r'\(18.6\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Alle drei Grössen ändern sich, nur die Gasmenge bleibt gleich.</p>\[ 15 + 273.15 = 288.15 \]\[ 80 + 273.15 = 353.15 \]\[ \frac{p_1 \cdot V_1}{T_1} = \frac{p_2 \cdot V_2}{T_2} \]\[ p_2 = p_1 \cdot \frac{V_1}{V_2} \cdot \frac{T_2}{T_1} \]\[ p_2 = 8.0\;\text{bar} \cdot \frac{180\;\text{cm}^3}{95\;\text{cm}^3} \cdot \frac{353.15\;\text{K}}{288.15\;\text{K}} \]\[ p_2 \approx 18.6\;\text{bar} \]<p>Beide Brüche sind grösser als 1: Weniger Volumen und höhere Temperatur vergrössern beide den Druck.</p>',
    'druck(menge(8.0*bar, 180*cm**3, 15), 95*cm**3, 80)', werte=dict(p_1='8.0*bar', V_1='180*cm**3', T_1='288.15*K', V_2='95*cm**3', T_2='353.15*K', p_2='8.0*180/95*353.15/288.15*bar')),
  t(r'Die Feder wird bei \(95\;\text{cm}^3\) festgehalten, bis die Luft wieder \(15\;°\text{C}\) hat. Wie gross ist der absolute Druck dann?', r'\(15.2\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Vergleiche mit dem Zustand vor der Landung. Temperatur und Gasmenge sind gleich, darum kürzt sich \(T\).</p>\[ p_1 \cdot V_1 = p_3 \cdot V_2 \]\[ p_3 = p_1 \cdot \frac{V_1}{V_2} \]\[ p_3 = 8.0\;\text{bar} \cdot \frac{180\;\text{cm}^3}{95\;\text{cm}^3} \approx 15.2\;\text{bar} \]<p>Der Druck ist beim Abkühlen von \(18.6\;\text{bar}\) auf \(15.2\;\text{bar}\) gesunken.</p>',
    'druck(menge(8.0*bar, 180*cm**3, 15), 95*cm**3, 15)', werte=dict(p_1='8.0*bar', V_1='180*cm**3', V_2='95*cm**3', p_3='8.0*180/95*bar')),
 ]),

 dict(id='dk3', abschnitt='D', kompetenz='5.3-2', stufe='kern', titel='Röhrchen auf dem Seegrund', lernen='gas', figur=f_tiefenmesser(),
  auftrag=r'Mit einem Glasröhrchen misst jemand, wie tief ein See ist. Es ist überall gleich weit, oben zu, unten offen und innen mit wasserlöslicher Farbe bestrichen. An der Oberfläche ist die Luftsäule darin \(20.0\;\text{cm}\) lang und \(18\;°\text{C}\) warm, ihr Druck ist gleich dem Luftdruck von \(920\;\text{hPa}\). Dann sinkt das Röhrchen an einer Schnur auf den Grund, senkrecht und mit der Öffnung nach unten. Dort ist das Wasser \(5\;°\text{C}\) kalt. Die Farbe zeigt nachher, dass die Luftsäule am Grund noch \(6.0\;\text{cm}\) lang war. Die Luft im Röhrchen nimmt den Druck und die Temperatur des Wassers an, ihre Menge bleibt gleich. Wasser hat die Dichte \(1000\;\text{kg/m}^3\), \(g = 9.81\;\text{m/s}^2\).', teile=[
  t(r'Wie gross war der absolute Druck der Luft am Grund, in Bar?', r'\(2.93\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Gasgleichung, Zustand 1 an der Oberfläche und Zustand 2 am Grund. Das Röhrchen ist überall gleich weit, darum verhalten sich die Volumen wie die Längen der Luftsäule.</p>\[ 18 + 273.15 = 291.15 \]\[ 5 + 273.15 = 278.15 \]\[ \frac{p_1 \cdot V_1}{T_1} = \frac{p_2 \cdot V_2}{T_2} \]\[ p_2 = p_1 \cdot \frac{l_1}{l_2} \cdot \frac{T_2}{T_1} \]\[ p_2 = 920\;\text{hPa} \cdot \frac{20.0\;\text{cm}}{6.0\;\text{cm}} \cdot \frac{278.15\;\text{K}}{291.15\;\text{K}} \]\[ p_2 \approx 2930\;\text{hPa} = 2.93\;\text{bar} \]<p>Umrechnung: \(1\;\text{bar} = 1000\;\text{hPa}\)</p>',
    'druck(menge(920*hPa, 20.0*cm*cm**2, 18), 6.0*cm*cm**2, 5)', werte=dict(p_1='920*hPa', V_1='liter', V_2='liter*6/20', l_1='20.0*cm', l_2='6.0*cm', T_1='291.15*K', T_2='278.15*K', p_2='920*20.0/6.0*278.15/291.15*hPa')),
  t(r'Wie tief unter der Oberfläche war das Röhrchen? Gemeint ist die Stelle, an der sich Wasser und Luft im Röhrchen berühren.', r'\(20.5\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> An dieser Stelle ist der Druck der Luft gleich dem Druck im Wasser: Luftdruck \(p_0\) plus Schweredruck.</p>\[ p_2 = p_0 + \rho \cdot g \cdot h \]\[ h = \frac{p_2 - p_0}{\rho \cdot g} \]\[ p_2 - p_0 = 2010\;\text{hPa} = 201\,000\;\text{Pa} \]\[ h = \frac{201\,000\;\text{Pa}}{1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2} \approx 20.5\;\text{m} \]<p>Typischer Fehler: den ganzen Druck \(p_2\) dem Wasser zuschreiben. Ein Teil davon ist der Luftdruck.</p>',
    'suche(lambda h: 920*hPa + 1000*kg/m**3*g*(h*m), druck(menge(920*hPa, 20.0*cm*cm**2, 18), 6.0*cm*cm**2, 5), 0, 200)*m', werte=dict(p_2='920*20.0/6.0*278.15/291.15*hPa', p_0='920*hPa', rho='1000*kg/m**3', h='(920*20.0/6.0*278.15/291.15 - 920)*100/9810*m')),
  w(r'Auf welchem Meter des Wegs nach unten wird die Luftsäule am stärksten kürzer? Die Temperatur spielt hier kaum eine Rolle.', ('auf dem ersten Meter unter der Oberfläche', 'auf jedem Meter gleich stark', 'auf dem letzten Meter über dem Grund'), 'auf dem ersten Meter unter der Oberfläche',
    r'<p>Auf jedem Meter nimmt der Druck um gleich viel zu, um rund \(98\;\text{hPa}\). Oben ist das gut ein Zehntel von \(920\;\text{hPa}\), am Grund nur ein kleiner Anteil von \(2930\;\text{hPa}\). Zudem ist die Luftsäule oben noch lang. Sie wird darum auf dem ersten Meter am stärksten kürzer.</p>',
    "vergleich(luftsaeule(19.5, 92000, 20.0) - luftsaeule(20.5, 92000, 20.0), luftsaeule(0, 92000, 20.0) - luftsaeule(1, 92000, 20.0), ('auf dem ersten Meter unter der Oberfläche', 'auf jedem Meter gleich stark', 'auf dem letzten Meter über dem Grund'))"),
 ]),

 dict(id='dk4', abschnitt='D', kompetenz='5.3-2', stufe='kern', titel='Warme Luft im Kamin', lernen='gas', figur=f_kamin(),
  auftrag=r'In einem Kamin steigt warme Luft auf. Die Raumluft hat bei \(20\;°\text{C}\) die Dichte \(1.20\;\text{kg/m}^3\). Der Druck ist im Raum und im Kamin gleich. Vergleiche immer dieselbe Luftmenge vor und nach dem Erwärmen, und rechne die Kaminluft wie gewöhnliche Luft.', teile=[
  w(r'Eine Portion Raumluft wird im Kamin warm. Was gilt für diese Portion?', ('Ihr Volumen nimmt zu, ihre Dichte nimmt ab.', 'Ihre Masse nimmt ab, ihre Dichte nimmt ab.', 'Ihr Volumen und ihre Dichte nehmen zu.'), 'Ihr Volumen nimmt zu, ihre Dichte nimmt ab.',
    r'<p>Bei gleichem Druck wächst das Volumen mit der Temperatur. Die Masse der Portion bleibt gleich, sie verteilt sich auf mehr Raum. Die Dichte wird kleiner, und die warme Luft steigt in der kühleren auf.</p>', "'Ihr Volumen nimmt zu, ihre Dichte nimmt ab.' if volumen(menge(1*bar, 1*m**3, 20), 1*bar, 200) > 1*m**3 and dichte_bei(1.20*kg/m**3, 1*bar, 20, 1*bar, 200) < 1.20*kg/m**3 else ''"),
  t(r'Bei welcher Temperatur hat die Luft die Dichte \(0.80\;\text{kg/m}^3\)?', r'\(167\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Betrachte eine Portion der Masse \(m\). Der Druck ist gleich, also ist \(\frac{V}{T}\) gleich, und es gilt \(V = \frac{m}{\rho}\).</p>\[ \frac{m}{\rho_1 \cdot T_1} = \frac{m}{\rho_2 \cdot T_2} \]\[ \rho_1 \cdot T_1 = \rho_2 \cdot T_2 \]\[ T_2 = T_1 \cdot \frac{\rho_1}{\rho_2} \]\[ T_2 = 293.15\;\text{K} \cdot \frac{1.20\;\text{kg/m}^3}{0.80\;\text{kg/m}^3} \approx 439.7\;\text{K} \]\[ 439.7 - 273.15 = 166.55 \]<p>Das sind rund \(167\;°\text{C}\). Die Dichte ist kleiner, also steht die grössere Dichte im Zähler, damit eine höhere Temperatur herauskommt.</p>',
    'in_grad(suche(lambda x: dichte_bei(1.20*kg/m**3, bar, 20, bar, x), 0.80*kg/m**3, 20, 900))', werte=dict(m='kg', V='kg/(1.2*kg/m**3)', T='293.15*K', rho='1.2*kg/m**3', rho_1='1.20*kg/m**3', rho_2='0.80*kg/m**3', T_1='293.15*K', T_2='293.15*1.5*K')),
 ]),

 dict(id='dk5', abschnitt='D', kompetenz='5.3-2', stufe='kern', titel='Luft bei der Bergstation', lernen='gas', figur=f_bergbahn(),
  auftrag=r'Bei der Talstation einer Seilbahn ist der Luftdruck \(955\;\text{hPa}\) und die Temperatur \(12\;°\text{C}\). Die Luft hat dort die Dichte \(1.16\;\text{kg/m}^3\). Bei der Bergstation sind es \(690\;\text{hPa}\) und \(-8\;°\text{C}\).', teile=[
  t(r'Der Wind trägt \(1.00\;\text{m}^3\) Talluft zur Bergstation. Welches Volumen hat diese Luftmenge dort oben, wenn sie Druck und Temperatur der Umgebung angenommen hat?', r'\(1.29\;\text{m}^3\)',
    r'<p><strong>Ansatz:</strong> Gasgleichung für dieselbe Luftmenge, Zustand 1 im Tal und Zustand 2 auf dem Berg</p>\[ 12 + 273.15 = 285.15 \]\[ -8 + 273.15 = 265.15 \]\[ \frac{p_1 \cdot V_1}{T_1} = \frac{p_2 \cdot V_2}{T_2} \]\[ V_2 = V_1 \cdot \frac{p_1}{p_2} \cdot \frac{T_2}{T_1} \]\[ V_2 = 1.00\;\text{m}^3 \cdot \frac{955\;\text{hPa}}{690\;\text{hPa}} \cdot \frac{265.15\;\text{K}}{285.15\;\text{K}} \]\[ V_2 \approx 1.29\;\text{m}^3 \]<p>Der kleinere Druck macht das Volumen grösser, die Kälte macht es etwas kleiner. Der Druck überwiegt.</p>',
    'volumen(menge(955*hPa, 1.00*m**3, 12), 690*hPa, -8)', werte=dict(p_1='955*hPa', V_1='1.00*m**3', T_1='285.15*K', p_2='690*hPa', T_2='265.15*K', V_2='955/690*265.15/285.15*m**3')),
  t(r'Wie gross ist die Dichte der Luft bei der Bergstation?', r'\(0.901\;\text{kg/m}^3\)',
    r'<p><strong>Ansatz:</strong> Die Masse dieser Luft bleibt beim Aufsteigen gleich, sie verteilt sich auf das Volumen aus a).</p>\[ m = \rho_1 \cdot V_1 \]\[ m = 1.16\;\text{kg/m}^3 \cdot 1.00\;\text{m}^3 = 1.16\;\text{kg} \]\[ \rho_2 = \frac{m}{V_2} = \frac{1.16\;\text{kg}}{1.287\;\text{m}^3} \approx 0.901\;\text{kg/m}^3 \]<p>In einem Kubikmeter Luft ist oben gut ein Fünftel weniger Luft als im Tal. Das ist ein Grund, warum man dort schneller ausser Atem gerät.</p>',
    'dichte_bei(1.16*kg/m**3, 955*hPa, 12, 690*hPa, -8)', werte=dict(rho_1='1.16*kg/m**3', V_1='1.00*m**3', m='1.16*kg', V_2='955/690*265.15/285.15*m**3', rho_2='1.16/(955/690*265.15/285.15)*kg/m**3')),
 ]),

 dict(id='dv1', abschnitt='D', kompetenz='5.3-2', stufe='vertiefung', titel='Lastwagen auf der Autobahn', lernen='reifen', figur=f_lastwagen(),
  auftrag=r'Die Reifen eines Lastwagens haben am Morgen bei \(10\;°\text{C}\) einen Überdruck von \(8.5\;\text{bar}\). Der Luftdruck ist immer \(1.0\;\text{bar}\). Nach langer Fahrt ist die Luft in den Reifen \(65\;°\text{C}\) warm, und ihr Volumen ist um \(2.0\;\%\) grösser als am Morgen. Die Reifen sind dicht, die Luftmenge bleibt während der Fahrt gleich.', teile=[
  t(r'Wie gross ist der Überdruck nach der Fahrt?', r'\(10.1\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Gasgleichung mit dem absoluten Druck. Vom Volumen kennt man nur das Verhältnis: \(V_2 = 1.02 \cdot V_1\).</p>\[ p_1 = 8.5\;\text{bar} + 1.0\;\text{bar} = 9.5\;\text{bar} \]\[ 10 + 273.15 = 283.15 \]\[ 65 + 273.15 = 338.15 \]\[ p_2 = p_1 \cdot \frac{V_1}{V_2} \cdot \frac{T_2}{T_1} \]\[ p_2 = 9.5\;\text{bar} \cdot \frac{1}{1.02} \cdot \frac{338.15\;\text{K}}{283.15\;\text{K}} \approx 11.12\;\text{bar} \]\[ p_{\text{ü}} = p_2 - p_0 \]\[ p_{\text{ü}} = 11.12\;\text{bar} - 1.0\;\text{bar} \approx 10.1\;\text{bar} \]',
    'druck(menge((8.5 + 1.0)*bar, liter, 10), liter*1.02, 65) - 1.0*bar', werte=dict(p_1='9.5*bar', V_1='liter', V_2='liter*1.02', T_1='283.15*K', T_2='338.15*K', p_2='9.5/1.02*338.15/283.15*bar', p_0='1.0*bar', p_ü='(9.5/1.02*338.15/283.15 - 1.0)*bar')),
  t(r'Der Fahrer lässt nun aus einem warmen Reifen so viel Luft ab, dass wieder \(8.5\;\text{bar}\) Überdruck angezeigt werden. Welchen Überdruck hat dieser Reifen am nächsten Morgen, wieder bei \(10\;°\text{C}\) und mit dem ursprünglichen Volumen? Nach dem Ablassen bleibt die Luftmenge gleich.', r'\(7.11\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Beim Ablassen ändert sich die Gasmenge, danach bleibt sie wieder gleich. Zustand 1 ist darum der warme Reifen direkt nach dem Ablassen: \(p_1 = 9.5\;\text{bar}\), \(T_1 = 338.15\;\text{K}\), \(V_1 = 1.02 \cdot V_2\).</p>\[ p_2 = p_1 \cdot \frac{V_1}{V_2} \cdot \frac{T_2}{T_1} \]\[ p_2 = 9.5\;\text{bar} \cdot 1.02 \cdot \frac{283.15\;\text{K}}{338.15\;\text{K}} \approx 8.11\;\text{bar} \]\[ p_{\text{ü}} = 8.11\;\text{bar} - 1.0\;\text{bar} = 7.11\;\text{bar} \]',
    'druck(menge((8.5 + 1.0)*bar, liter*1.02, 65), liter, 10) - 1.0*bar', werte=dict(p_1='9.5*bar', V_1='liter*1.02', V_2='liter', T_1='338.15*K', T_2='283.15*K', p_2='9.5*1.02*283.15/338.15*bar', p_0='1.0*bar', p_ü='(9.5*1.02*283.15/338.15 - 1.0)*bar')),
  w(r'Der vorgeschriebene Überdruck von \(8.5\;\text{bar}\) gilt für kalte Reifen. Was folgt daraus?', ('Man stellt den Druck am warmen Reifen auf den vorgeschriebenen Wert ein.', 'Man prüft den Druck am kalten Reifen.', 'Es spielt keine Rolle, wann man den Druck prüft.'), 'Man prüft den Druck am kalten Reifen.',
    r'<p>Ein richtig gefüllter Reifen hat nach der Fahrt rund \(10\;\text{bar}\) Überdruck, und das ist in Ordnung. Wer dann Luft ablässt, fährt am nächsten Morgen mit mehr als \(1\;\text{bar}\) zu wenig.</p>', "'Man prüft den Druck am kalten Reifen.' if druck(menge((8.5 + 1.0)*bar, liter*1.02, 65), liter, 10) < 9*bar else ''"),
 ]),

 dict(id='dv2', abschnitt='D', kompetenz='5.3-2', stufe='vertiefung', titel='Kolben bis zum Anschlag', lernen='gas', figur=f_anschlag(),
  auftrag=r'In einem stehenden Zylinder sind \(0.60\;\text{l}\) Gas von \(20\;°\text{C}\). Darauf liegt ein beweglicher Kolben mit einem Gewicht. Solange er sich frei bewegt, ist der absolute Druck des Gases \(1.2\;\text{bar}\). Beim Volumen \(0.75\;\text{l}\) stösst der Kolben an einen Anschlag. Das Gas wird langsam erwärmt, seine Menge bleibt gleich. Reibung und die Ausdehnung des Zylinders werden vernachlässigt.', teile=[
  t(r'Bei welcher Temperatur erreicht der Kolben den Anschlag?', r'\(93.3\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Der Kolben bewegt sich frei, also bleibt der Druck gleich.</p>\[ \frac{V_1}{T_1} = \frac{V_2}{T_2} \]\[ T_2 = T_1 \cdot \frac{V_2}{V_1} \]\[ T_2 = 293.15\;\text{K} \cdot \frac{0.75\;\text{l}}{0.60\;\text{l}} \approx 366.4\;\text{K} \]\[ 366.4 - 273.15 = 93.25 \]<p>Mit dem ungerundeten Wert von \(T_2\) sind das rund \(93.3\;°\text{C}\).</p>',
    'temperatur(menge(1.2*bar, 0.60*liter, 20), 1.2*bar, 0.75*liter)', werte=dict(V_1='0.60*liter', V_2='0.75*liter', T_1='293.15*K', T_2='293.15*1.25*K')),
  t(r'Das Gas wird weiter bis auf \(180\;°\text{C}\) erwärmt. Wie gross ist der absolute Druck am Schluss?', r'\(1.48\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Vergleiche direkt den ersten mit dem letzten Zustand. Für die Gasgleichung spielt der Weg dazwischen keine Rolle.</p>\[ 180 + 273.15 = 453.15 \]\[ \frac{p_1 \cdot V_1}{T_1} = \frac{p_3 \cdot V_3}{T_3} \]\[ p_3 = p_1 \cdot \frac{V_1}{V_3} \cdot \frac{T_3}{T_1} \]\[ p_3 = 1.2\;\text{bar} \cdot \frac{0.60\;\text{l}}{0.75\;\text{l}} \cdot \frac{453.15\;\text{K}}{293.15\;\text{K}} \]\[ p_3 \approx 1.48\;\text{bar} \]<p>Auch der Weg über den Anschlag geht: Ab \(93.3\;°\text{C}\) bleibt das Volumen gleich, und der Druck steigt mit \(\frac{T_3}{T_2}\).</p>',
    '1.2*bar*(180 + 273.15)/((temperatur(menge(1.2*bar, 0.60*liter, 20), 1.2*bar, 0.75*liter, 9)).v)', werte=dict(p_1='1.2*bar', V_1='0.60*liter', V_3='0.75*liter', T_1='293.15*K', T_2='293.15*1.25*K', T_3='453.15*K', p_3='1.2*0.8*453.15/293.15*bar')),
 ]),

 # ── Anwendungen ──
 dict(id='w1', abschnitt='', kompetenz='5.3-1, 5.3-2', stufe='anwendung', niveau='einfach', titel='Aussagen zur Ausdehnung', lernen='laenge',
  auftrag=r'Ist die Aussage richtig oder falsch?', teile=[
  w(r'Zwei Drähte aus demselben Metall werden gleich stark erwärmt. Der eine ist doppelt so lang wie der andere. Dann wird er auch um doppelt so viel länger.', RF, 'Richtig',
    r'<p>Die Längenänderung \(\Delta l = \alpha \cdot l_0 \cdot \Delta T\) ist proportional zur Anfangslänge. Jeder Meter Draht wird um gleich viel länger, und der lange Draht hat doppelt so viele Meter.</p>', 'urteil(abs((dehnung(2*3*m, 17, 20, 70)/dehnung(3*m, 17, 20, 70)).v - 2) < 1e-9)', werte=dict(Dl='17e-6*m', alpha='17e-6/K', l_0='m', DT='K')),
  w(r'Ein Gas in einer starren, dichten Flasche wird von \(20\;°\text{C}\) auf \(40\;°\text{C}\) erwärmt. Der absolute Druck verdoppelt sich.', RF, 'Falsch',
    r'<p>Der Druck ist proportional zur Temperatur in Kelvin, und diese steigt nur von \(293\;\text{K}\) auf \(313\;\text{K}\). Der Druck nimmt um knapp \(7\;\%\) zu.</p>', 'urteil(abs(druck(menge(bar, liter, 20), liter, 40).v - 2e5) < 1e3)'),
  w(r'Eine Stahlkugel wird erwärmt. Ihre Dichte nimmt ab.', RF, 'Richtig',
    r'<p>Die Masse bleibt gleich, das Volumen wird etwas grösser. Dieselbe Masse in mehr Volumen bedeutet eine kleinere Dichte. Der Effekt ist bei Stahl sehr klein.</p>', 'urteil(7850/(1 + 36e-6*50) < 7850)'),
 ]),

 dict(id='w2', abschnitt='', kompetenz='5.3-1', stufe='anwendung', niveau='einfach', titel='Röhre im Sonnenkollektor', lernen='laenge', figur=f_kollektor(),
  auftrag=r'In der Glasröhre eines Sonnenkollektors liegt ein Absorberrohr aus Kupfer. Beide Rohre sind links am Sammler befestigt. Bei \(10\;°\text{C}\) ist das Kupferrohr \(1.8\;\text{m}\) lang, das Glasrohr \(1.9\;\text{m}\). Läuft die Pumpe nicht, wird das Kupferrohr in der Sonne \(160\;°\text{C}\) heiss, das Glasrohr nur \(40\;°\text{C}\) warm. Kupfer: \(\alpha = 17 \cdot 10^{-6}\;\text{K}^{-1}\), Glas: \(\alpha = 8.5 \cdot 10^{-6}\;\text{K}^{-1}\). Die Figur ist nicht massstäblich.', teile=[
  t(r'Um wie viel wird das Kupferrohr länger?', r'\(4.59\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Längenausdehnung mit \(\Delta T = 160\;°\text{C} - 10\;°\text{C} = 150\;\text{K}\)</p>\[ \Delta l = \alpha \cdot l_0 \cdot \Delta T \]\[ \Delta l = 17 \cdot 10^{-6}\;\text{K}^{-1} \cdot 1.8\;\text{m} \cdot 150\;\text{K} \]\[ \Delta l = 0.00459\;\text{m} = 4.59\;\text{mm} \]',
    'dehnung(1.8*m, 17, 10, 160)', werte=dict(alpha='17e-6/K', l_0='1.8*m', DT='150*K', Dl='17e-6/K*1.8*m*150*K')),
  t(r'Um wie viel kommt das Ende des Kupferrohrs dem Ende des Glasrohrs näher?', r'\(4.11\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Beide Rohre sind links befestigt. Gesucht ist der Unterschied der beiden Verlängerungen. Für das Glas ist \(\Delta T = 40\;°\text{C} - 10\;°\text{C} = 30\;\text{K}\).</p>\[ \Delta l_G = 8.5 \cdot 10^{-6}\;\text{K}^{-1} \cdot 1.9\;\text{m} \cdot 30\;\text{K} \]\[ \Delta l_G = 0.0004845\;\text{m} = 0.4845\;\text{mm} \]\[ \Delta l_K - \Delta l_G = 4.59\;\text{mm} - 0.4845\;\text{mm} \approx 4.11\;\text{mm} \]<p>Darum darf das Kupferrohr nur an einem Ende befestigt sein. Am anderen Ende liegt es in einer Führung und kann gleiten.</p>',
    'dehnung(1.8*m, 17, 10, 160) - dehnung(1.9*m, 8.5, 10, 40)', werte=dict(Dl_K='17e-6/K*1.8*m*150*K', Dl_G='8.5e-6/K*1.9*m*30*K', DT='30*K')),
 ]),

 dict(id='w3', abschnitt='', kompetenz='5.3-1', stufe='anwendung', niveau='mittel', titel='Fenster ohne Strom', lernen='volumen', figur=f_fensteroeffner(),
  auftrag=r'Ein Dachfenster in einem Gewächshaus öffnet sich von selbst, wenn es warm wird. Im Behälter darunter ist Öl (\(\gamma = 0.90 \cdot 10^{-3}\;\text{K}^{-1}\)). Bei \(15\;°\text{C}\) füllt es \(120\;\text{cm}^3\). Es drückt auf einen dünnen Kolben mit der Fläche \(0.60\;\text{cm}^2\). Die Ausdehnung des Behälters wird vernachlässigt. Die Figur ist nicht massstäblich.', teile=[
  t(r'Um wie viel nimmt das Volumen des Öls zu, wenn es \(35\;°\text{C}\) warm wird?', r'\(2.16\;\text{cm}^3\)',
    r'<p><strong>Ansatz:</strong> Volumenausdehnung mit \(\Delta T = 35\;°\text{C} - 15\;°\text{C} = 20\;\text{K}\)</p>\[ \Delta V = \gamma \cdot V_0 \cdot \Delta T \]\[ \Delta V = 0.90 \cdot 10^{-3}\;\text{K}^{-1} \cdot 120\;\text{cm}^3 \cdot 20\;\text{K} \]\[ \Delta V = 2.16\;\text{cm}^3 \]',
    'dehnung(120*cm**3, 0.90, 15, 35, -3)', werte=dict(gamma='0.90e-3/K', V_0='120*cm**3', DT='20*K', DV='0.90e-3/K*120*cm**3*20*K')),
  t(r'Bei welcher Temperatur hat sich der Kolben gegenüber \(15\;°\text{C}\) um \(5.0\;\text{cm}\) verschoben?', r'\(42.8\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Das zusätzliche Volumen ist ein Zylinder mit der Kolbenfläche \(A\) und dem Weg \(s\).</p>\[ \Delta V = A \cdot s = 0.60\;\text{cm}^2 \cdot 5.0\;\text{cm} = 3.0\;\text{cm}^3 \]<p>Nun die Volumenausdehnung nach \(\Delta T\) umstellen:</p>\[ \Delta T = \frac{\Delta V}{\gamma \cdot V_0} \]\[ \Delta T = \frac{3.0\;\text{cm}^3}{0.90 \cdot 10^{-3}\;\text{K}^{-1} \cdot 120\;\text{cm}^3} \approx 27.8\;\text{K} \]\[ \vartheta_2 = 15\;°\text{C} + 27.8\;\text{K} = 42.8\;°\text{C} \]<p>Weil der Kolben dünn ist, wird aus einer kleinen Volumenänderung ein grosser Weg. Das gleiche Prinzip nutzt ein Flüssigkeitsthermometer.</p>',
    'in_grad(suche(lambda x: dehnung(120*cm**3, 0.90, 15, x, -3)/(0.60*cm**2), 5.0*cm, 15, 90), 1)', werte=dict(gamma='0.90e-3/K', V_0='120*cm**3', A='0.60*cm**2', s='5.0*cm', DV='3.0*cm**3', DT='3.0/(0.9e-3*120)*K', vartheta_2='grad_c(15 + 3.0/(0.9e-3*120))')),
 ]),

 dict(id='w4', abschnitt='', kompetenz='5.3-1', stufe='anwendung', niveau='mittel', titel='Mehr Diesel im Tank?', lernen='volumen', figur=f_dieseltank(),
  auftrag=r'In einem Tank mit senkrechten Wänden steht der Diesel an einem Wintertag \(2.40\;\text{m}\) hoch. Er ist \(5\;°\text{C}\) kalt und hat die Dichte \(846\;\text{kg/m}^3\). An einem Sommertag ist er \(25\;°\text{C}\) warm. In der Zwischenzeit wurde nichts eingefüllt und nichts entnommen. Für Diesel ist \(\gamma = 0.9 \cdot 10^{-3}\;\text{K}^{-1}\). Die Ausdehnung des Tanks wird vernachlässigt.', teile=[
  t(r'Um wie viele Zentimeter steht der Diesel im Sommer höher?', r'\(4.32\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Die Grundfläche bleibt gleich, darum wächst die Höhe um denselben Anteil wie das Volumen. Erwärmung: \(\Delta T = 25\;°\text{C} - 5\;°\text{C} = 20\;\text{K}\)</p>\[ \Delta h = \gamma \cdot h_0 \cdot \Delta T \]\[ \Delta h = 0.9 \cdot 10^{-3}\;\text{K}^{-1} \cdot 2.40\;\text{m} \cdot 20\;\text{K} \]\[ \Delta h = 0.0432\;\text{m} = 4.32\;\text{cm} \]',
    'dehnung(2.40*m, 0.9, 5, 25, -3)', werte=dict(gamma='0.9e-3/K', h_0='2.40*m', DT='20*K', Dh='0.9e-3/K*2.40*m*20*K')),
  t(r'Wie gross ist die Dichte des Diesels im Sommer?', r'\(831\;\text{kg/m}^3\)',
    r'<p><strong>Ansatz:</strong> Die Masse bleibt gleich, das Volumen wächst um den Faktor \(1 + \gamma \cdot \Delta T\).</p>\[ \rho = \frac{\rho_0}{1 + \gamma \cdot \Delta T} \]\[ 1 + \gamma \cdot \Delta T = 1.018 \]\[ \rho = \frac{846\;\text{kg/m}^3}{1.018} \approx 831\;\text{kg/m}^3 \]',
    '846*kg/m**3*(2.40*m)/(2.40*m + dehnung(2.40*m, 0.9, 5, 25, -3))', werte=dict(gamma='0.9e-3/K', DT='25*K - 5*K', rho_0='846*kg/m**3', rho='846/1.018*kg/m**3')),
  w(r'Ein Drucksensor am Boden misst den Schweredruck des Diesels. Was zeigt er im Sommer im Vergleich zum Winter?', ('weniger', 'gleich viel', 'mehr'), 'gleich viel',
    r'<p>Der Schweredruck ist \(\rho \cdot g \cdot h\). Die Höhe ist um den Faktor \(1.018\) grösser, die Dichte um denselben Faktor kleiner. Das hebt sich auf. Anders gesagt: Auf derselben Fläche lastet immer noch dieselbe Masse. Der Sensor erkennt also, dass kein Diesel dazugekommen ist, der Messstab nicht.</p>', "vergleich(846/1.018*9.81*2.40*1.018, 846*9.81*2.40, ('weniger', 'gleich viel', 'mehr'))", werte=dict(rho='846*kg/m**3', h='2.40*m')),
 ]),

 dict(id='w5', abschnitt='', kompetenz='5.3-1, 5.3-2', stufe='anwendung', niveau='anspruchsvoll', titel='Weinflasche im heissen Auto', lernen='gas', figur=f_wein(),
  auftrag=r'In einer verschlossenen Flasche sind \(750\;\text{ml}\) Wein von \(15\;°\text{C}\) und darüber \(12\;\text{ml}\) ebenso warme Luft mit dem absoluten Druck \(1.0\;\text{bar}\). Die Flasche bleibt im Auto und wird \(40\;°\text{C}\) warm. Für den Wein ist \(\gamma = 0.30 \cdot 10^{-3}\;\text{K}^{-1}\). Annahmen: Die Flasche dehnt sich nicht aus, der Korken bewegt sich nicht, und die Luftmenge bleibt gleich.', teile=[
  t(r'Wie viel Platz bleibt der Luft bei \(40\;°\text{C}\)?', r'\(6.38\;\text{ml}\)',
    r'<p><strong>Ansatz:</strong> Der Wein dehnt sich aus und nimmt der Luft genau dieses Volumen weg. Erwärmung: \(\Delta T = 40\;°\text{C} - 15\;°\text{C} = 25\;\text{K}\)</p>\[ \Delta V = \gamma \cdot V_0 \cdot \Delta T \]\[ \Delta V = 0.30 \cdot 10^{-3}\;\text{K}^{-1} \cdot 750\;\text{ml} \cdot 25\;\text{K} \]\[ \Delta V = 5.625\;\text{ml} \]\[ V_2 = V_1 - \Delta V \]\[ V_2 = 12\;\text{ml} - 5.625\;\text{ml} = 6.375\;\text{ml} \]<p>Das sind rund \(6.38\;\text{ml}\), also nur noch gut die Hälfte.</p>',
    '12*ml - dehnung(750*ml, 0.30, 15, 40, -3)', werte=dict(gamma='0.30e-3/K', V_0='750*ml', DT='25*K', DV='5.625*ml', V_1='12*ml', V_2='6.375*ml')),
  t(r'Wie gross ist der absolute Druck der Luft bei \(40\;°\text{C}\)?', r'\(2.05\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Gasgleichung für die Luft. Ihr Volumen wird kleiner, und ihre Temperatur steigt.</p>\[ 15 + 273.15 = 288.15 \]\[ 40 + 273.15 = 313.15 \]\[ \frac{p_1 \cdot V_1}{T_1} = \frac{p_2 \cdot V_2}{T_2} \]\[ p_2 = p_1 \cdot \frac{V_1}{V_2} \cdot \frac{T_2}{T_1} \]\[ p_2 = 1.0\;\text{bar} \cdot \frac{12\;\text{ml}}{6.375\;\text{ml}} \cdot \frac{313.15\;\text{K}}{288.15\;\text{K}} \]\[ p_2 \approx 2.05\;\text{bar} \]<p>Bei gleichem Volumen wären es nur \(1.09\;\text{bar}\). Den grössten Teil der Druckzunahme verursacht der Wein, der die Luft zusammendrückt. In Wirklichkeit kann der Korken dabei herausgeschoben werden.</p>',
    'druck(menge(1.0*bar, 12*ml, 15), 12*ml - dehnung(750*ml, 0.30, 15, 40, -3), 40)', werte=dict(p_1='1.0*bar', V_1='12*ml', V_2='6.375*ml', T_1='288.15*K', T_2='313.15*K', p_2='12/6.375*313.15/288.15*bar')),
  t(r'Wie viel Luft müsste bei \(15\;°\text{C}\) über dem Wein sein, damit der absolute Druck bei \(40\;°\text{C}\) höchstens \(1.5\;\text{bar}\) beträgt? Die Weinmenge bleibt gleich.', r'\(20.4\;\text{ml}\)',
    r'<p><strong>Ansatz:</strong> Der Wein dehnt sich gleich aus wie in a). Gesucht ist \(V_1\), und beim grössten erlaubten Druck \(p_2 = 1.5\;\text{bar}\) gilt \(V_2 = V_1 - \Delta V\). Die Gasgleichung liefert eine zweite Beziehung zwischen \(V_1\) und \(V_2\).</p>\[ V_2 = V_1 \cdot \frac{p_1}{p_2} \cdot \frac{T_2}{T_1} \]\[ \frac{1.0\;\text{bar}}{1.5\;\text{bar}} \cdot \frac{313.15\;\text{K}}{288.15\;\text{K}} \approx 0.7245 \]\[ V_1 - \Delta V = 0.7245 \cdot V_1 \]<p>Nach \(V_1\) aufgelöst:</p>\[ V_1 = \frac{\Delta V}{1 - 0.7245} \]\[ V_1 = \frac{5.625\;\text{ml}}{0.2755} \approx 20.4\;\text{ml} \]<p>Gut \(8\;\text{ml}\) mehr Luft genügen, damit der Druck nur auf \(1.5\;\text{bar}\) statt auf \(2.05\;\text{bar}\) steigt.</p>',
    'suche(lambda x: 1/druck(menge(1.0*bar, x*ml, 15), x*ml - dehnung(750*ml, 0.30, 15, 40, -3), 40), 1/(1.5*bar), 6, 200)*ml', werte=dict(p_1='1.0*bar', p_2='1.5*bar', T_1='288.15*K', T_2='313.15*K', V_1='5.625/(1 - 313.15/288.15/1.5)*ml', V_2='(5.625/(1 - 313.15/288.15/1.5) - 5.625)*ml', DV='5.625*ml')),
 ]),

 dict(id='w6', abschnitt='', kompetenz='5.3-2', stufe='anwendung', niveau='anspruchsvoll', titel='Schlauchboot für den Bergsee', lernen='reifen', figur=f_schlauchboot(),
  auftrag=r'Ein Schlauchboot wird im Tal bei \(24\;°\text{C}\) aufgepumpt, bis das Manometer \(0.20\;\text{bar}\) Überdruck zeigt. Der Luftdruck im Tal beträgt \(0.95\;\text{bar}\). Das aufgepumpte Boot kommt auf dem Autodach zu einem Bergsee, wo der Luftdruck nur \(0.80\;\text{bar}\) beträgt. Volumen und Luftmenge des Boots bleiben gleich.', teile=[
  t(r'Welchen Überdruck hat das Boot am Bergsee, wenn die Luft darin immer noch \(24\;°\text{C}\) warm ist?', r'\(0.35\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Volumen, Temperatur und Luftmenge sind gleich, also bleibt der absolute Druck im Boot gleich. Nur der Luftdruck aussen ist anders.</p>\[ p = p_{\text{ü}} + p_0 \]\[ p = 0.20\;\text{bar} + 0.95\;\text{bar} = 1.15\;\text{bar} \]<p>Am Bergsee ist der Überdruck \(p_{\text{ü,2}}\):</p>\[ p_{\text{ü,2}} = 1.15\;\text{bar} - 0.80\;\text{bar} = 0.35\;\text{bar} \]<p>Der Überdruck ist grösser geworden, obwohl sich im Boot nichts geändert hat.</p>',
    '(0.20 + 0.95)*bar - 0.80*bar', werte={'p': '1.15*bar', 'p_ü': '0.20*bar', 'p_0': '0.95*bar', 'p_ü2': '0.35*bar'}),
  t(r'Das Boot liegt im Wasser, die Luft darin kühlt auf \(10\;°\text{C}\) ab. Wie gross ist der Überdruck jetzt?', r'\(0.296\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Das Volumen bleibt gleich, also gilt \(\frac{p_1}{T_1} = \frac{p_2}{T_2}\) mit dem absoluten Druck.</p>\[ 24 + 273.15 = 297.15 \]\[ 10 + 273.15 = 283.15 \]\[ p_2 = p_1 \cdot \frac{T_2}{T_1} \]\[ p_2 = 1.15\;\text{bar} \cdot \frac{283.15\;\text{K}}{297.15\;\text{K}} \approx 1.096\;\text{bar} \]\[ p_{\text{ü}} = 1.096\;\text{bar} - 0.80\;\text{bar} = 0.296\;\text{bar} \]',
    'druck(menge((0.20 + 0.95)*bar, liter, 24), liter, 10) - 0.80*bar', werte=dict(p_1='1.15*bar', T_1='297.15*K', T_2='283.15*K', p_2='1.15*283.15/297.15*bar', p_ü='(1.15*283.15/297.15 - 0.80)*bar')),
  t(r'Das Boot darf höchstens \(0.25\;\text{bar}\) Überdruck haben. Auf dem Dach am Bergsee kann die Luft im Boot \(40\;°\text{C}\) warm werden. Mit welchem Überdruck darf man es im Tal bei \(24\;°\text{C}\) höchstens füllen?', r'\(0.046\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> Rechne rückwärts. Der grösste erlaubte absolute Druck gilt am Bergsee bei \(40\;°\text{C}\).</p>\[ p_2 = 0.25\;\text{bar} + 0.80\;\text{bar} = 1.05\;\text{bar} \]\[ 40 + 273.15 = 313.15 \]\[ p_1 = p_2 \cdot \frac{T_1}{T_2} \]\[ p_1 = 1.05\;\text{bar} \cdot \frac{297.15\;\text{K}}{313.15\;\text{K}} \approx 0.9964\;\text{bar} \]\[ p_{\text{ü}} = 0.9964\;\text{bar} - 0.95\;\text{bar} = 0.0464\;\text{bar} \]<p>Im Tal wäre das Boot fast schlaff. Einfacher ist es, das Boot erst am See aufzupumpen.</p>',
    'suche(lambda x: druck(menge((x + 0.95)*bar, liter, 24), liter, 40) - 0.80*bar, 0.25*bar, 0, 1)*bar', werte=dict(p_1='1.05*297.15/313.15*bar', T_1='297.15*K', T_2='313.15*K', p_2='1.05*bar', p_ü='(1.05*297.15/313.15 - 0.95)*bar')),
 ]),

 # ── Zusatz ──
 dict(id='z1', abschnitt='', kompetenz='5.3-1', stufe='zusatz', titel='Ein Abstand, der bleibt', lernen='laenge', figur=f_zwei_staebe(),
  auftrag=r'In einem Messgerät stehen zwei Stäbe fest auf einer Grundplatte. Der eine ist aus Kupfer (\(\alpha = 17 \cdot 10^{-6}\;\text{K}^{-1}\)), der andere aus Stahl (\(\alpha = 12 \cdot 10^{-6}\;\text{K}^{-1}\)). Das obere Ende von Stab 2 liegt \(100\;\text{mm}\) höher als jenes von Stab 1. Dieser Höhenunterschied soll bei jeder Temperatur gleich sein. Beide Stäbe haben immer dieselbe Temperatur.', teile=[
  w(r'Aus welchem Metall muss der längere Stab 2 sein?', ('aus Kupfer', 'aus Stahl', 'Das spielt keine Rolle.'), 'aus Stahl',
    r'<p>Der Höhenunterschied bleibt nur gleich, wenn beide Stäbe um gleich viel länger werden. Der längere Stab muss sich dafür je Meter weniger ausdehnen, also das kleinere \(\alpha\) haben.</p>', "vergleich(zwei_staebe(17, 12, 100)[0], 1.5, ('aus Kupfer', 'Das spielt keine Rolle.', 'aus Stahl'))"),
  t(r'Wie lang müssen die beiden Stäbe sein?', r'\(l_1 = 240\;\text{mm}\), \(l_2 = 340\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Für jede Temperaturänderung müssen die Verlängerungen gleich sein, \(\Delta T\) kürzt sich.</p>\[ \alpha_1 \cdot l_1 \cdot \Delta T = \alpha_2 \cdot l_2 \cdot \Delta T \]\[ \alpha_1 \cdot l_1 = \alpha_2 \cdot l_2 \]<p>Dazu kommt \(l_2 = l_1 + d\) mit \(d = 100\;\text{mm}\). Einsetzen:</p>\[ \alpha_1 \cdot l_1 = \alpha_2 \cdot l_1 + \alpha_2 \cdot d \]\[ l_1 = \frac{\alpha_2 \cdot d}{\alpha_1 - \alpha_2} \]\[ l_1 = \frac{12 \cdot 10^{-6}\;\text{K}^{-1} \cdot 100\;\text{mm}}{5 \cdot 10^{-6}\;\text{K}^{-1}} = 240\;\text{mm} \]\[ l_2 = 240\;\text{mm} + 100\;\text{mm} = 340\;\text{mm} \]<p>Probe: \(17 \cdot 240 = 4080\) und \(12 \cdot 340 = 4080\).</p>',
    '(zwei_staebe(17, 12, 100)[0]*mm, zwei_staebe(17, 12, 100)[1]*mm)', werte=dict(alpha_1='17e-6/K', alpha_2='12e-6/K', l_1='240*mm', l_2='340*mm', d='100*mm', DT='K')),
 ]),

 dict(id='z2', abschnitt='', kompetenz='5.3-1', stufe='zusatz', titel='Leiste zwischen zwei Wänden', lernen='laenge', figur=f_leiste(),
  auftrag=r'Eine \(3.0\;\text{m}\) lange Leiste aus Kupfer (\(\alpha = 17 \cdot 10^{-6}\;\text{K}^{-1}\)) liegt lose am Boden, genau zwischen zwei Wänden. Sie wird um \(40\;\text{K}\) wärmer. Die Wände geben nicht nach. Modell: Die Leiste wird so lang, wie sie ohne Wände würde, und knickt genau in der Mitte nach oben. Beide Hälften bleiben gerade.', teile=[
  t(r'Schätze zuerst, wie hoch die Mitte über dem Boden liegt. Berechne dann, um wie viel die Leiste länger wird.', r'\(2.04\;\text{mm}\)',
    r'<p><strong>Ansatz:</strong> Längenausdehnung</p>\[ \Delta l = \alpha \cdot l_0 \cdot \Delta T \]\[ \Delta l = 17 \cdot 10^{-6}\;\text{K}^{-1} \cdot 3.0\;\text{m} \cdot 40\;\text{K} \]\[ \Delta l = 0.00204\;\text{m} = 2.04\;\text{mm} \]',
    'dehnung(3.0*m, 17, 0, 40)', werte=dict(alpha='17e-6/K', l_0='3.0*m', DT='40*K', Dl='17e-6/K*3.0*m*40*K')),
  t(r'Wie hoch liegt die Mitte über dem Boden?', r'\(5.53\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Boden, Höhe \(h\) und halbe Leiste bilden ein rechtwinkliges Dreieck. Die halbe Leiste ist die Hypotenuse \(c\), der halbe Abstand der Wände ist \(b = 1.50\;\text{m}\).</p>\[ c = \frac{3.0\;\text{m} + 0.00204\;\text{m}}{2} = 1.50102\;\text{m} \]\[ h = \sqrt{c^2 - b^2} \]\[ h \approx 0.0553\;\text{m} = 5.53\;\text{cm} \]<p>Zwei Millimeter mehr Länge heben die Mitte um mehr als fünf Zentimeter. Darum brauchen lange Beläge am Rand eine Fuge.</p>',
    'knick(3.0, dehnung(3.0*m, 17, 0, 40))*m', werte=dict(c='1.50102*m', b='1.50*m', h='(1.50102**2 - 1.5**2)**0.5*m'), figur_loesung=f_leiste(True)),
 ]),

 dict(id='z3', abschnitt='', kompetenz='5.3-2', stufe='zusatz', titel='Zwei Kammern, ein Kolben', lernen='gas', figur=f_kammern(),
  auftrag=r'Ein geschlossener Zylinder ist durch einen Kolben in zwei Kammern geteilt. Der Kolben ist dicht und gleitet ohne Reibung. Am Anfang sind in beiden Kammern \(3.0\;\text{l}\) Gas von \(20\;°\text{C}\) mit dem absoluten Druck \(1.0\;\text{bar}\). Nun wird Kammer 1 auf \(100\;°\text{C}\) erwärmt, Kammer 2 bleibt bei \(20\;°\text{C}\). Die Gasmenge in jeder Kammer bleibt gleich, der Zylinder dehnt sich nicht aus.', teile=[
  t(r'Wie gross ist das Volumen von Kammer 1, wenn der Kolben wieder ruht?', r'\(3.36\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> Der Kolben ruht, wenn der Druck \(p\) auf beiden Seiten gleich ist. In beiden Kammern ist gleich viel Gas, denn am Anfang waren alle drei Grössen gleich. Also ist auch \(\frac{p \cdot V}{T}\) in beiden Kammern gleich, und \(p\) kürzt sich.</p>\[ \frac{V_1}{T_1} = \frac{V_2}{T_2} \]<p>Zusammen haben die Kammern weiterhin \(V_1 + V_2 = 6.0\;\text{l}\). Eingesetzt und nach \(V_1\) aufgelöst:</p>\[ V_1 = 6.0\;\text{l} \cdot \frac{T_1}{T_1 + T_2} \]\[ 100 + 273.15 = 373.15 \]\[ 20 + 273.15 = 293.15 \]\[ V_1 = 6.0\;\text{l} \cdot \frac{373.15\;\text{K}}{666.30\;\text{K}} \approx 3.36\;\text{l} \]',
    'kammern(3.0, 20, 100)*liter', werte=dict(p='bar', V='6*373.15/666.3*liter', T='373.15*K', V_1='6*373.15/666.3*liter', V_2='6*293.15/666.3*liter', T_1='373.15*K', T_2='293.15*K')),
  t(r'Wie gross ist jetzt der absolute Druck in den Kammern?', r'\(1.14\;\text{bar}\)',
    r'<p><strong>Ansatz:</strong> In Kammer 2 ist die Temperatur gleich geblieben, dort genügt \(p \cdot V\). Ihr Volumen ist \(V_2 = 6.0\;\text{l} - 3.36\;\text{l} = 2.64\;\text{l}\), vorher war es \(V_0 = 3.0\;\text{l}\) beim Anfangsdruck \(p_1 = 1.0\;\text{bar}\).</p>\[ p = p_1 \cdot \frac{V_0}{V_2} \]\[ p = 1.0\;\text{bar} \cdot \frac{3.0\;\text{l}}{2.64\;\text{l}} \approx 1.14\;\text{bar} \]<p>Kontrolle mit Kammer 1: \(1.0\;\text{bar} \cdot \frac{3.0\;\text{l}}{3.36\;\text{l}} \cdot \frac{373.15\;\text{K}}{293.15\;\text{K}} \approx 1.14\;\text{bar}\).</p>',
    'druck(menge(1.0*bar, 3.0*liter, 20), kammern(3.0, 20, 100)*liter, 100)', werte=dict(p_1='1.0*bar', V_0='3.0*liter', p='666.3/(2*293.15)*bar', V='3.0*liter', V_2='6*293.15/666.3*liter')),
 ]),

 dict(id='z4', abschnitt='', kompetenz='5.3-1', stufe='zusatz', titel='Wie gut ist der Faktor 3?', lernen='volumen', figur=f_wuerfel(),
  auftrag=r'Ein Würfel aus Zink (\(\alpha = 29 \cdot 10^{-6}\;\text{K}^{-1}\)) hat bei \(20\;°\text{C}\) die Kantenlänge \(10.000\;\text{cm}\). Er wird auf \(120\;°\text{C}\) erwärmt.', teile=[
  t(r'Berechne die Zunahme des Volumens aus der neuen Kantenlänge, ohne \(\gamma\) zu benutzen.', r'\(8.73\;\text{cm}^3\)',
    r'<p><strong>Ansatz:</strong> zuerst die Längenausdehnung einer Kante \(a\) mit \(\Delta T = 120\;°\text{C} - 20\;°\text{C} = 100\;\text{K}\), dann das neue Volumen</p>\[ \Delta a = \alpha \cdot a_0 \cdot \Delta T \]\[ \Delta a = 29 \cdot 10^{-6}\;\text{K}^{-1} \cdot 10.000\;\text{cm} \cdot 100\;\text{K} \]\[ \Delta a = 0.029\;\text{cm} \]\[ a = 10.000\;\text{cm} + 0.029\;\text{cm} = 10.029\;\text{cm} \]\[ \Delta V = a^3 - a_0^3 \]\[ \Delta V = 1008.725\;\text{cm}^3 - 1000\;\text{cm}^3 = 8.725\;\text{cm}^3 \]<p>Das sind rund \(8.73\;\text{cm}^3\). Hier darf man nicht zu früh runden, weil zwei fast gleich grosse Zahlen voneinander abgezogen werden.</p>',
    '(10.000*cm + dehnung(10.000*cm, 29, 20, 120))**3 - (10.000*cm)**3', werte=dict(alpha='29e-6/K', a_0='10.000*cm', DT='100*K', Da='29e-6/K*10*cm*100*K', a='10*cm*1.0029', DV='(10.029**3 - 1000)*cm**3')),
  t(r'Um wie viele Prozent weicht das Ergebnis mit \(\gamma = 3 \cdot \alpha\) davon ab?', r'\(0.29\;\%\)',
    r'<p><strong>Ansatz:</strong> Volumenausdehnung \(\Delta V_n\) mit der Näherung, mit \(V_0 = 1000\;\text{cm}^3\)</p>\[ \gamma = 3 \cdot 29 \cdot 10^{-6}\;\text{K}^{-1} = 87 \cdot 10^{-6}\;\text{K}^{-1} \]\[ \Delta V_n = \gamma \cdot V_0 \cdot \Delta T \]\[ \Delta V_n = 87 \cdot 10^{-6}\;\text{K}^{-1} \cdot 1000\;\text{cm}^3 \cdot 100\;\text{K} \]\[ \Delta V_n = 8.70\;\text{cm}^3 \]<p>Der Unterschied beträgt \(8.725\;\text{cm}^3 - 8.70\;\text{cm}^3 = 0.025\;\text{cm}^3\). Verglichen mit dem genauen Wert:</p>\[ \frac{\Delta V - \Delta V_n}{\Delta V} \approx 0.0029 \]<p>Das sind \(0.29\;\%\). Die Näherung lässt nur die winzigen Stücke an den Kanten und in den Ecken weg. Sie ist für feste Körper sehr gut.</p>',
    '1 - 3*dehnung((10.000*cm)**3, 29, 20, 120)/((10.000*cm + dehnung(10.000*cm, 29, 20, 120))**3 - (10.000*cm)**3)', werte=dict(alpha='29e-6/K', gamma='87e-6/K', V_0='1000*cm**3', DT='100*K', DV='(10.029**3 - 1000)*cm**3', DV_n='8.70*cm**3')),
 ]),
]
