r"""Lernpfad 5.1 Temperatur: nur die Aufgaben. Darstellung: scripts/build-lernpfade.py, Bausteine der Figuren: scripts/lernpfad_figuren.py und hier,
Nachrechnung: scripts/verify_lernpfade.py. Felder je Aufgabe und Teil: Kopf von lernpfad_p4_2.py.

Eigene Aufgaben: Nichts aus Lehrbüchern oder Sammlungen übernehmen (öffentliches Repo) und keine Zahlen aus Themenseite,
Leitprogramm, Präsentation oder Kompetenzmatrix wiederholen.

Gerechnet wird nur zu 5.1-3 (Umrechnen, Differenz, Verhältnis in Kelvin). 5.1-1 und 5.1-2 sind beschreibend: antippen, zuordnen, kurz begründen.
Wärmemengen, Heizkurve und latente Wärme gehören zu 5.2, Gasgesetze zu 5.3.
Umrechnungen sind Zahlenwertgleichungen: T und vartheta stehen dort in werte ohne Einheit, die Temperaturen selbst mit K oder °C.
Teilchenbilder: Lagen und Tempi entstehen aus festen Startwerten und sind bei jedem Bau gleich; pruefung rechnet mit denselben Listen.
"""
import math
import random

from lernpfad_bild import BLAU, ORANGE, ROT
from lernpfad_einheiten import NULLPUNKT, K, Q
from lernpfad_figuren import GRAU, GRUEN, HOLZ, TINTE, boden, graph, kreis, linie, pfeil, recht, svg, text, z

SKIZZE = False                                                    # keine Kräfte in diesem Teilgebiet

SEITE = dict(
    datei='lernpfade/temperatur.html', nr='5.1', titel='Temperatur', matrix=['5.1'],
    vorwissen=r'Rechnen mit negativen Zahlen, Diagramme ablesen und die drei Aggregatzustände im Teilchenmodell.',
    praesentation=[('praesentationen/thermodynamik.html', 'Präsentation Thermodynamik')],
    vorlink=('Aggregatzustände und Temperatur', 'themen/p0-2-vorwissen-physik.html#aggregat'),
    vorher='Überlege bei jeder Temperatur zuerst, in welcher Skala sie steht, und schätze das Ergebnis.',
    skizzen=r'<strong>Teilchenbilder:</strong> Die Teilchen sind stark vergrössert, und es sind viel zu wenige. Ein Pfeil zeigt, wohin und wie schnell ein Teilchen gerade fliegt. Zwischen den Teilchen ist nichts.',
    rechnen=r'\(T\,[\text{K}] = \vartheta\,[°\text{C}] + 273.15\). Die Einheit in der Klammer sagt, in welcher Skala die Zahl steht. Schmelz- und Siedepunkte gelten bei Normaldruck.',
    druck=r'\(T\,[\text{K}] = \vartheta\,[°\text{C}] + 273.15\); Schmelz- und Siedepunkte bei Normaldruck',
)

# lernen: Folien der Präsentation. themenseite, werkzeuge, simulationen: Ziele aus der Kompetenzmatrix (kompetenzen_lg5.py).
T5 = 'themen/p5-1-temperatur.html'
ABSCHNITTE = [
    dict(id='A', titel='Temperatur und Teilchen',
         kurz=r'Alle Stoffe bestehen aus Teilchen, die sich ständig ungeordnet bewegen. Die Temperatur ist ein Mass für die mittlere Bewegungsenergie dieser Teilchen. Hier deutest du Teilchenbilder und unterscheidest die Temperatur von dem, was die Hand spürt.',
         lernen=[2], themenseite=[T5 + '#teilchen'], werkzeuge=['werkzeuge/teilchenbilder.html#aufgabe-aussagen'],
         simulationen=['simulationen/temperaturausgleich.html', 'simulationen/waerme-3d.html#gas']),
    dict(id='B', titel='Aggregatzustände',
         kurz=r'Unter dem Schmelzpunkt ist ein Stoff fest, zwischen Schmelz- und Siedepunkt flüssig, darüber gasförmig. Hier benennst du die Übergänge und liest Schmelz- und Siedepunkte aus Diagrammen. Wie viel Energie ein Übergang braucht, gehört zum Teilgebiet Wärme (5.2).',
         lernen=[3], themenseite=[T5 + '#aggregat'], werkzeuge=['werkzeuge/teilchenbilder.html#aufgabe-bilder'],
         simulationen=[('Eis und Dampf (3D)', 'simulationen/waerme-3d.html')]),
    dict(id='C', titel='Celsius und Kelvin',
         kurz=r'Beide Skalen haben gleich grosse Schritte, aber einen anderen Nullpunkt: \(T\,[\text{K}] = \vartheta\,[°\text{C}] + 273.15\). Für eine Differenz gilt \(\Delta T = \Delta\vartheta\). Verhältnisse von Temperaturen haben nur in Kelvin einen Sinn.',
         lernen=[4, 5, 6], themenseite=[T5 + '#skalen', T5 + '#umrechnen', T5 + '#nullpunkt'],
         werkzeuge=['werkzeuge/teilchenbilder.html#aufgabe-skalen', 'werkzeuge/einheitentrainer.html#aufgabe-temperatur'], simulationen=[]),
]

KOMPETENZEN = {'5.1-1': 'Temperatur, Teilchen und Aggregatzustände', '5.1-2': 'Celsius- und Kelvin-Skala', '5.1-3': 'Celsius und Kelvin umrechnen'}

# Foliennummer der Präsentation Thermodynamik
LERNEN = {'teilchen': 2, 'zustand': 3, 'skalen': 4, 'nullpunkt': 5, 'leitung': 20}

_W = lambda name, wort: f'<a href="https://de.wikipedia.org/wiki/{name}" target="_blank" rel="noopener">{wort}</a>'
QUELLE = ('Schmelz- und Siedepunkte von Aceton, Glycerin, Quecksilber, Zinn, Zink und Blei wie in der Formelsammlung, von Stickstoff und Sauerstoff wie im Leitprogramm Temperatur. '
          'Richtwerte aus der deutschen Wikipedia, alle gelesen am 31.12.2026: Titan, Oberfläche rund 94 K am Landeplatz der Sonde Huygens, Luftdruck 1.5 bar, Seen aus Methan (' + _W('Titan_(Mond)', 'Titan')
          + '); Methan −182 °C und −162 °C (' + _W('Methan', 'Methan') + '); Argon −189 °C und −186 °C (' + _W('Argon', 'Argon') + '); Zerlegung flüssiger Luft (' + _W('Luftverflüssigung', 'Luftverflüssigung')
          + '); Fahrenheit-Skala 32 °F und 212 °F (' + _W('Grad_Fahrenheit', 'Grad Fahrenheit') + '); Nebel aus Wassertröpfchen (' + _W('Nebel', 'Nebel') + '). Alle übrigen Daten der Aufgaben sind frei gewählt.')

# (Abschnitt, Stufe): (Aufgaben, Teilaufgaben); im Kern Mindestwerte
UMFANG = {('A', 'kern'): (5, 14), ('A', 'vertiefung'): (1, 3), ('B', 'kern'): (4, 11), ('B', 'vertiefung'): (1, 3), ('C', 'kern'): (6, 17), ('C', 'vertiefung'): (3, 6),
          ('', 'anwendung'): (3, 7), ('', 'zusatz'): (2, 4)}

# Minuten je Teilaufgabe (Annahme, nicht erprobt); Teile zum Antippen zählen WAHL_MINUTEN
MINUTEN = dict(kern=4, vertiefung=6, anwendung=7, zusatz=10)
WAHL_MINUTEN = 2


def t(text, resultat, loesung, pruefung, **mehr):
    return dict(text=text, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


def w(text, wahl, resultat, loesung, pruefung, **mehr):
    """Teil zum Antippen: wahl sind die Antworten, resultat ist die richtige; pruefung rechnet sie aus."""
    return dict(text=text, wahl=wahl, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


RF = ('Richtig', 'Falsch')
MOEGLICH = ('möglich', 'unmöglich')
BILDER = ('Bild 1', 'Bild 2', 'Bild 3')
UEBERGANG = ('schmelzen', 'erstarren', 'verdampfen', 'kondensieren')      # verdampfen wie auf Themenseite und Folie 3: jeder Übergang flüssig → gasförmig
THETA = '<tspan font-style="italic" font-family="var(--serif)">ϑ</tspan>'                # wie \vartheta im Text
GAS1, GAS2 = '#e9b872', '#9fc0de'                                 # Teilchenfarben
FARBE = {'fest': '#cfd6dd', 'flüssig': '#a9cbe6', 'gasförmig': '#f3ddb3'}


# ── Teilchenbilder ────────────────────────────────────────────────────────────────────────────────
RT = 5.5                                                          # Radius eines Teilchens im Bild


SCHRITT = [i / 10 for i in range(11)]


def verstreut(start, n, b, h, mittel=0, r=RT):
    """n Teilchen im Kasten b × h: (x, y, Tempo, Richtung). Pfeile bleiben im Kasten und stossen an kein anderes Teilchen; Tempo in Bildpunkten, Mittelwert mittel."""
    zufall, aus = random.Random(start), []
    faktor = [0.5 + (i + 0.5) / n for i in range(n)]       # langsame und schnelle, Mittelwert 1
    zufall.shuffle(faktor)
    for f in sorted(faktor, reverse=True):
        for _ in range(20000):
            x, y, a, v = zufall.uniform(r + 3, b - r - 3), zufall.uniform(r + 3, h - r - 3), zufall.uniform(0, 2 * math.pi), f * mittel
            strecke = [(x + math.cos(a) * (r + v) * q, y + math.sin(a) * (r + v) * q) for q in SCHRITT]
            if not all(4 < u < b - 4 and 4 < w_ < h - 4 for u, w_ in strecke):
                continue
            andere = [(p[0] + math.cos(p[3]) * (r + p[2]) * q, p[1] + math.sin(p[3]) * (r + p[2]) * q, r if q == 0 else 0) for p in aus for q in SCHRITT]
            if all(math.hypot(u - ax, w_ - ay) > (r if i == 0 else 0) + ar + 3 for i, (u, w_) in enumerate(strecke) for ax, ay, ar in andere):
                aus.append((x, y, v, a))
                break
        else:
            raise ValueError(f'kein Platz für {n} Teilchen')
    return aus


def geschichtet(n, b, h, start, r=RT):
    """Flüssigkeit: Teilchen nacheinander auf die tiefste freie Stelle gelegt, sie berühren Boden, Wand oder zwei andere; unregelmässig durch die Lücken der untersten Reihe."""
    zufall, p, x, d = random.Random(start), [], r + 0.5, 2 * r + 0.5
    while x < b - r:
        p.append((x, h - r - 1))
        x += d + zufall.choice((0, 1.5, 4, 6.5))
    while len(p) < n:
        stellen = [(x, y) for x in (r + 0.5, b - r - 0.5) for ax, ay in p if abs(x - ax) < d for y in (ay - math.sqrt(d * d - (x - ax) ** 2),)]
        for i, (ax, ay) in enumerate(p):
            for bx, by in p[:i]:
                e = math.hypot(ax - bx, ay - by)
                if 0 < e < 2 * d:
                    q = math.sqrt(d * d - e * e / 4) / e
                    stellen += [((ax + bx) / 2 + s * (by - ay) * q, (ay + by) / 2 - s * (bx - ax) * q) for s in (1, -1)]
        frei = [(x, y) for x, y in stellen if r <= x <= b - r and y <= h - r and all(math.hypot(x - ax, y - ay) > d - 0.01 for ax, ay in p)]
        p.append(max(frei, key=lambda q: q[1]))
    return p[:n]


def gitter(n, je, b, h, r=RT):
    """Fester Körper: Teilchen in Reihen zu je, in der Mitte auf dem Boden."""
    d = 2 * r + 1
    return [(b / 2 + (i % je - (je - 1) / 2) * d, h - r - 1 - (i // je) * d) for i in range(n)]


def teilchen(liste, x0=0, y0=0, farbe=GAS1, r=RT):
    s = ''
    for p in liste:
        if len(p) > 2 and p[2]:
            s += pfeil(x0 + p[0] + math.cos(p[3]) * r, y0 + p[1] + math.sin(p[3]) * r, math.cos(p[3]) * p[2], math.sin(p[3]) * p[2], GRUEN, 1.8)
        s += kreis(x0 + p[0], y0 + p[1], r, farbe, TINTE, 1.2)
    return s


# ── Ausgangsfiguren ───────────────────────────────────────────────────────────────────────────────
KB, KH = 100, 104
BEHAELTER = {1: verstreut(4, 7, KB, KH, 25), 2: verstreut(11, 9, KB, KH, 16), 3: verstreut(7, 12, KB, KH, 10.5)}


def f_behaelter():
    s = ''
    for i, liste in BEHAELTER.items():
        x = (i - 1) * 113
        s += recht(x, 0, KB, KH, '#fff', TINTE, 3, 2.6) + teilchen(liste, x) + text(x + KB / 2, KH + 20, f'Behälter {i}', mehr=' font-weight="600"')
    return svg(s, -4, -5, 330, KH + 28, 'Drei gleich grosse Behälter mit Gasteilchen. In Behälter 1 sieben Teilchen mit langen Pfeilen, in Behälter 2 neun mit mittleren, in Behälter 3 zwölf mit kurzen Pfeilen.')


def f_sauna():
    s = recht(-10, -170, 300, 170, '#f3e4c8', 'none', 0) + ''.join(linie(-10, y, 290, y, '#e2cda6', 1.2) for y in range(-150, 0, 24))
    s += recht(-10, -170, 300, 6, HOLZ, GRAU, 0)
    for x in (34, 196):                                           # Beine mit Querholz, darauf die Sitzbretter
        s += recht(x, -58, 14, 58, HOLZ, GRAU, 0)
    s += recht(41, -24, 162, 8, HOLZ, GRAU, 0) + recht(20, -72, 204, 14, HOLZ, TINTE, 2)
    for x in (41, 203):                                           # Schrauben halten Sitzbrett und Bein zusammen
        s += recht(x - 6, -76, 12, 4, '#aeb6bf', TINTE, 1, 1.2) + f'<path d="M{x - 1.6} -72 L{x + 1.6} -72 L{x + 1.6} -38 L{x} -33 L{x - 1.6} -38 Z" fill="#8a949e" stroke="{TINTE}" stroke-width="0.7"/>'
    s += linie(41, -78, 41, -104, GRAU, 1.2) + text(24, -110, 'Schraube aus Stahl', 'start', gr=13)
    s += linie(163, -65, 163, -92, GRAU, 1.2) + text(168, -90, 'Holz', 'start', gr=13)
    s += recht(244, -146, 30, 76, '#fff', GRAU, 4) + recht(255, -138, 8, 50, '#fff', TINTE, 4, 1.2) + recht(257.5, -126, 3, 40, ROT, ROT, 0, 0.5) + kreis(259, -84, 7, ROT, TINTE, 1.2)
    s += text(259, -54, '80 °C', gr=14, mehr=' font-weight="600"')
    return svg(s + boden(-10, 290), -14, -174, 294, 14, 'Saunabank aus Holz mit Schrauben aus Stahl, an der Wand ein Thermometer mit 80 Grad Celsius.')


HAELFTE = verstreut(5, 9, 72, 84), verstreut(8, 9, 72, 84)
GEMISCHT = verstreut(21, 18, 150, 84)


def f_trennwand():
    def kasten(links, rechts, wand, wort):
        s = recht(0, 0, 150, 84, '#fff', TINTE, 3, 2.6) + (recht(73, -12, 4, 96, GRAU, TINTE, 0, 1) if wand else '')
        return s + teilchen(links, 0, 0, GAS1) + teilchen(rechts, 0, 0, GAS2) + text(75, 104, wort, mehr=' font-weight="600"')
    re_ = [(x + 78, y) for x, y, *_ in HAELFTE[1]]
    li = [(x, y) for x, y, *_ in HAELFTE[0]]
    halb = [(p[0], p[1]) for p in GEMISCHT]
    halb.sort(key=lambda p: (p[1] // 21, p[0]))
    bilder = [('vorher', li, re_, True), ('Bild 1', [(x * 0.98 + 77, y) for x, y in li], [(x - 78, y) for x, y in re_], False),
              ('Bild 2', li, re_, False), ('Bild 3', halb[0::2], halb[1::2], False)]
    alt = {'vorher': 'Vorher: links neun Heliumteilchen, rechts neun Argonteilchen, dazwischen eine Trennwand.', 'Bild 1': 'Bild 1: Helium rechts, Argon links.', 'Bild 2': 'Bild 2: Helium links, Argon rechts, ohne Trennwand.',
           'Bild 3': 'Bild 3: Beide Sorten sind überall verteilt.'}
    return [svg(kasten(l, r, wand, n), -4, -16, 154, 110, alt[n]) for n, l, r, wand in bilder]


def zug(punkte, b, farbe=GRAU):
    return '<polyline points="' + ' '.join(f'{z(x)},{z(y)}' for x, y in punkte) + f'" fill="none" stroke="{farbe}" stroke-width="{b}" stroke-linejoin="round" stroke-linecap="round"/>'


def f_fass():
    # Massstab 116 Bildpunkte je Meter (Person 1.75 m). Fass im Schnitt: innen im Mittel 0.43 m weit und 0.78 m hoch, 90 Liter stehen rund 0.62 m hoch, bis zum Rand gingen 113 Liter.
    m, xf = 116, 236
    halb = lambda y: 23 + 4 * (1 - ((-y - 46) / 46) ** 2)         # halbe Weite, bauchig
    hoch, stand = 0.78 * m, 0.090 / (math.pi / 4 * 0.43 ** 2) * m
    rand = [-hoch * i / 12 for i in range(13)]
    form_ = lambda ys, a=0: [(xf - halb(y) - a, y) for y in ys] + [(xf + halb(y) + a, y) for y in reversed(ys)]
    vieleck = lambda p, f, st='none', b=0: '<polygon points="' + ' '.join(f'{z(x)},{z(y)}' for x, y in p) + f'" fill="{f}" stroke="{st}" stroke-width="{b}"/>'
    s = vieleck(form_(rand, 4), HOLZ, TINTE, 1.4) + vieleck(form_([y - 4 if i == 0 else y for i, y in enumerate(rand)]), '#fff')
    nass = [-4 - stand * i / 10 for i in range(11)]
    s += vieleck(form_(nass), '#a9cbe6') + linie(xf - halb(nass[-1]), nass[-1], xf + halb(nass[-1]), nass[-1], BLAU, 1.8)
    s += zug([(xf - halb(-hoch) - 4, -hoch)] + [(xf - halb(y) - 4, y) for y in reversed(rand)] + [(xf + halb(y) + 4, y) for y in rand], 1.4, TINTE)
    # Person, sie hält die Kanne am Griff; Kanne: Körper, Rohr und Griff, verkleinert und um den Winkel w_ gekippt
    s += zug([(40, -9), (46, -88), (52, -150)], 21) + zug([(66, -9), (54, -88)], 21) + zug([(40, -7), (53, -7)], 14) + zug([(66, -7), (79, -7)], 14) + kreis(56, -184, 19, GRAU, GRAU)
    kx, ky, w_, g = 146, -140, math.radians(32), 0.8
    k = f'<path d="M-24 -17 Q-52 0 -24 17" fill="none" stroke="{TINTE}" stroke-width="5"/>' + recht(-26, -24, 48, 48, '#7fa58a', TINTE, 4)
    k += f'<path d="M22 12 L62 -22 L69 -15 L22 23 Z" fill="#7fa58a" stroke="{TINTE}" stroke-width="1.8"/>' + linie(60, -25, 72, -11, TINTE, 5)
    ort = lambda x, y: (kx + g * (x * math.cos(w_) - y * math.sin(w_)), ky + g * (x * math.sin(w_) + y * math.cos(w_)))
    s += f'<g transform="translate({kx} {ky}) rotate(32) scale({g})">{k}</g>'
    s += zug([(52, -146), (76, -118), ort(-38, 0)], 14)
    ex, ey = ort(68, -16)
    s += f'<path d="M{z(ex)} {z(ey)} Q{z(xf)} {z(ey + 4)} {z(xf + 3)} {z(nass[-1])}" fill="none" stroke="{BLAU}" stroke-width="4" stroke-linecap="round"/>'
    s += text(134, -178, '6 Liter, 17 °C', 'start') + text(xf + 38, -48, '90 Liter', 'start') + text(xf + 38, -30, '17 °C', 'start')
    return svg(s + boden(14, 332), 10, -208, 336, 14, 'Eine Person leert eine Giesskanne mit 6 Litern Wasser von 17 Grad Celsius in ein Fass. Darin sind 90 Liter Wasser von 17 Grad Celsius, der Wasserspiegel liegt deutlich unter dem Rand.')


# Brown'sche Bewegung: Schrittweite nach Einstein und Stokes proportional zu √(T / (Viskosität · Radius)); Wasser 1.00 mPa·s bei 20 °C, 0.47 mPa·s bei 60 °C
KUGELN = {1: (0.5, 60, 0.47), 2: (0.5, 20, 1.00), 3: (2.0, 20, 1.00)}      # Radius in µm, °C, mPa·s


def schrittweite(nr):
    r, c, eta = KUGELN[nr]
    return 7.0 * math.sqrt((c + NULLPUNKT) / 293.15 / eta / (r / 0.5))


BAHNSTART = {1: 210, 2: 31, 3: 16}


def bahnkurve(nr, n=60):
    zufall = random.Random(BAHNSTART[nr])
    p = [(0.0, 0.0)]
    for _ in range(n):
        a = zufall.uniform(0, 2 * math.pi)
        p.append((p[-1][0] + schrittweite(nr) * math.cos(a), p[-1][1] + schrittweite(nr) * math.sin(a)))
    mx, my = (min(x for x, _ in p) + max(x for x, _ in p)) / 2, (min(y for _, y in p) + max(y for _, y in p)) / 2
    return [(x - mx, y - my) for x, y in p]


def f_bahnen():
    s = ''
    for nr in KUGELN:
        x0 = (nr - 1) * 113 + 50
        p = bahnkurve(nr)
        s += recht(x0 - 50, 0, 100, 104, '#eaf3fa', TINTE, 3, 1.8) + kreis(x0 + p[-1][0], 52 + p[-1][1], KUGELN[nr][0] * 6, '#fff', TINTE, 1.4)
        s += '<polyline points="' + ' '.join(f'{x0 + x:.1f},{52 + y:.1f}' for x, y in p) + f'" fill="none" stroke="{ROT}" stroke-width="1.4" stroke-linejoin="round"/>' + text(x0, 124, f'Bild {nr}', mehr=' font-weight="600"')
    return svg(s, -4, -5, 330, 132, 'Drei Zickzackbahnen in Wasser. Bild 1: kleine Kugel, grosse Schritte. Bild 2: kleine Kugel, mittlere Schritte. Bild 3: grosse Kugel, kleine Schritte.')


def f_zustaende():
    s, n = '', 20
    bilder = {1: [p[:2] for p in verstreut(3, n, 100, 118)], 2: gitter(n, 5, 100, 118), 3: geschichtet(n, 100, 118, 12)}
    for nr, liste in bilder.items():
        x = (nr - 1) * 113
        s += recht(x, 0, 100, 118, '#fff', TINTE, 3, 2.6) + teilchen(liste, x) + text(x + 50, 138, f'Bild {nr}', mehr=' font-weight="600"')
    return svg(s, -4, -5, 330, 146, 'Dreimal zwanzig Teilchen im gleichen Gefäss. Bild 1: weit verstreut im ganzen Gefäss. Bild 2: in geordneten Reihen auf dem Boden. Bild 3: dicht beisammen, ungeordnet, von Wand zu Wand.')


def schiene(stoffe, von, bis, schritt, alt, hoehe=30, strich=(), jede=1, zahlen=()):
    """Je Stoff ein Streifen über der Temperaturachse: fest, flüssig, gasförmig. stoffe: [(Name, Schmelzpunkt, Siedepunkt)] in °C."""
    X = lambda c: (c - von) / (bis - von) * 300
    s = ''
    for i, (name, f, v) in enumerate(stoffe):
        y = i * (hoehe + 24)
        s += text(0, y - 6, name, 'start', mehr=' font-weight="600"')
        for zustand, a, e in (('fest', von, f), ('flüssig', f, v), ('gasförmig', v, bis)):
            s += recht(X(a), y, X(e) - X(a), hoehe, FARBE[zustand], TINTE, 0, 1.2)
            breit, mitte = 3.4 * len(zustand), X((a + e) / 2)
            if X(e) - X(a) > 2 * breit:
                for c, _ in strich:                               # Beschriftung neben die Hilfslinie rücken
                    if abs(X(c) - mitte) < breit + 3 and a < c < e:
                        mitte = X(c) + breit + 5 if X(c) + 2 * breit + 7 < X(e) else X(c) - breit - 5
                s += text(mitte, y + hoehe / 2 + 5, zustand, gr=13)
        if name in zahlen:                                        # schmaler Streifen: Schmelz- und Siedepunkt anschreiben
            s += text(X(f) - 1, y - 6, str(f).replace('-', '−'), 'end', gr=13) + text(X(v) + 1, y - 6, str(v).replace('-', '−'), 'start', gr=13)
    y = len(stoffe) * (hoehe + 24) - 12
    s += pfeil(-4, y, 316, 0, TINTE, 1.6)
    for k in range(math.ceil(von / schritt), math.floor(bis / schritt) + 1):
        s += linie(X(k * schritt), y - 4, X(k * schritt), y + 4, TINTE, 1.4) + text(X(k * schritt), y + 19, str(k * schritt).replace('-', '−') if k % jede == 0 else '', gr=13)
    for c, farbe in strich:
        s += ''.join(linie(X(c), i * (hoehe + 24) - 4, X(c), i * (hoehe + 24) + hoehe + 4, farbe, 2.4) for i in range(len(stoffe))) + linie(X(c), y - 7, X(c), y + 5, farbe, 2.4)
    return svg(s + text(312, y + 38, THETA + ' [°C]', 'end'), -20, -22, 318, y + 46, alt, ' data-ohne-mass="1"')


FLUESSIG = [('Aceton', -95, 56), ('Quecksilber', -39, 357), ('Glycerin', 18, 290)]


def f_stoffe(strich=()):
    return schiene(FLUESSIG, -150, 400, 50, 'Zustände von Aceton, Quecksilber und Glycerin zwischen −150 und 400 Grad Celsius.', strich=strich, jede=2)


def abkuehlen(min_):
    """Temperatur der Bleischmelze in °C: Abkühlen gegen 20 °C, Haltepunkt bei 327 °C von 3 bis 8 min."""
    k = math.log(420 / 307) / 3
    return 20 + 420 * math.exp(-k * min_) if min_ < 3 else 327 if min_ <= 8 else 20 + 307 * math.exp(-k * (min_ - 8))


def f_schmelze(loesung=False):
    p = [(i / 4, abkuehlen(i / 4)) for i in range(0, 65)]
    return graph([(p, ORANGE, '', (0, 0))], 16, 2, 450, 50, ('t', '', 'min'), (THETA, '', '°C'), 'Temperatur eines abkühlenden Metalls: fällt in 3 Minuten von 440 Grad auf rund 330 Grad, bleibt bis 8 Minuten gleich und fällt dann weiter.',
                 punkte=[(3, 327, 'A', 'start'), (8, 327, 'B', 'start')] if loesung else ())


def f_kessel():
    s = recht(-10, -8, 220, 34, '#e5e7eb', TINTE, 2) + recht(-10, -8, 220, 7, '#6b7280', TINTE, 2) + ''.join(kreis(x, 13, 5.5, '#fff', TINTE, 1.4) for x in (60, 90, 120, 150)) + recht(28, -14, 96, 6, TINTE, TINTE, 1)                                 # Herd mit Platte
    s += f'<path d="M30 -14 L122 -14 Q134 -62 104 -84 L48 -84 Q18 -62 30 -14 Z" fill="#c9d1d9" stroke="{TINTE}" stroke-width="1.8"/>'
    s += recht(56, -92, 40, 8, '#aeb6bf', TINTE, 3) + kreis(76, -97, 5, TINTE, TINTE) + f'<path d="M46 -84 Q40 -128 76 -128 Q112 -128 106 -84" fill="none" stroke="{TINTE}" stroke-width="6"/>'
    s += f'<path d="M124 -34 Q146 -44 152 -78 L164 -74 Q160 -34 122 -20 Z" fill="#c9d1d9" stroke="{TINTE}" stroke-width="1.8"/>'
    # Fahne: durchsichtiger Bereich an der Öffnung, dann Nebel aus Tröpfchen, oben löst er sich auf
    zufall = random.Random(2)
    wolke = ((186, -108, 13, 10, 1), (199, -125, 18, 14, 0.9), (213, -146, 23, 17, 0.6), (229, -167, 26, 16, 0.28), (243, -186, 24, 12, 0.08))   # Mitte, Halbachsen, Dichte
    s += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#dbe3eb" fill-opacity="{0.9 * d:.2f}"/>' for x, y, a, b, d in wolke)
    for x, y, a, b, d in wolke:
        for _ in range(round(a * b / 10 * d)):
            q, v = math.sqrt(zufall.uniform(0, 0.8)), zufall.uniform(0, 2 * math.pi)
            s += kreis(x + a * q * math.cos(v), y + b * q * math.sin(v), 1.1 + 0.6 * d, '#fff', '#7d8b99', 0.9)
    zahl = lambda x, y, n: kreis(x, y, 9.5, '#fff', TINTE, 1.4) + text(x, y + 4.8, n, gr=13, mehr=' font-weight="700"')
    s += linie(161, -82, 232, -72, GRAU, 1.2) + kreis(161, -82, 2.2, TINTE) + zahl(242, -70, '1') + text(256, -65, 'Öffnung', 'start', gr=13)
    s += linie(222, -140, 256, -130, GRAU, 1.2) + zahl(266, -128, '2') + text(280, -123, 'Fahne', 'start', gr=13) + zahl(262, -206, '3')
    return svg(s, -14, -220, 322, 30, 'Wasserkessel auf dem Herd. Direkt an der Öffnung (1) sieht man nichts, etwas weiter weg eine weisse Fahne (2), die weiter oben (3) verschwindet.')


def rohr(x, y0, hoehe, stand):
    """Thermometer: Röhre von y0 aufwärts, Kugel unten; stand ist die Höhe des Fadens in Bildpunkten über y0."""
    s = recht(x - 7, y0 - hoehe - 12, 14, hoehe + 24, '#fff', TINTE, 7) + kreis(x, y0 + 20, 12, ROT, TINTE)
    return s + recht(x - 3, y0 - stand, 6, stand + 18, ROT, ROT, 1, 0.5)


def f_thermometer(loesung=False):
    px, von = 2.3, -40
    Y = lambda c: -(c - von) * px
    s = rohr(0, 0, 100 * px, (-15 - von) * px)
    for c in range(von, 61, 5):
        s += linie(-9, Y(c), -21 if c % 10 == 0 else -15, Y(c), TINTE, 1.4)
        if c % 10 == 0:
            s += text(-26, Y(c) + 4.5, str(c).replace('-', '−'), 'end', gr=13)
    for k in range(235, 331, 5):
        y = Y(k - NULLPUNKT)
        s += linie(9, y, 21 if k % 10 == 0 else 15, y, TINTE, 1.4)
        if k % 10 == 0:
            s += text(26, y + 4.5, str(k), 'start', gr=13)
    s += text(-30, -100 * px - 20, '°C', 'end', mehr=' font-weight="600"') + text(30, -100 * px - 20, 'K', 'start', mehr=' font-weight="600"')
    if loesung:
        s += linie(-74, Y(-15), 24, Y(-15), BLAU, 1.6, ' stroke-dasharray="5 4"') + linie(55, Y(-15), 74, Y(-15), BLAU, 1.6, ' stroke-dasharray="5 4"') + text(-78, Y(-15) + 5, '−15 °C', 'end', BLAU) + text(78, Y(-15) + 5, '258 K', 'start', BLAU)
    return svg(s, -130 if loesung else -84, -100 * px - 40, 130 if loesung else 84, 38, 'Thermometer mit Celsius-Skala links von −40 bis 60 und Kelvin-Skala rechts von 240 bis 330.', ' data-ohne-mass="1"')


ANZEIGEN = [('Bügeleisen', '165 °C'), ('Bergstation', '−26 °C'), ('Wärmebildkamera', '80 K'), ('Ofen, Zunahme', '+415 K')]


def f_anzeigen():
    s = ''
    for i, (name, wert) in enumerate(ANZEIGEN):
        x, y = (i % 2) * 160, (i // 2) * 88
        s += recht(x, y, 146, 74, '#4b5563', TINTE, 8) + recht(x + 12, y + 10, 122, 36, '#dfe8d8', TINTE, 3) + text(x + 73, y + 35, wert, gr=20, mehr=' font-weight="700" font-family="var(--mono)"')
        s += text(x + 73, y + 64, 'abcd'[i] + ') ' + name, farbe='#fff', gr=13)
    return svg(s, -4, -4, 310, 166, 'Vier Anzeigen: Bügeleisen 165 °C, Bergstation −26 °C, Wärmebildkamera 80 K, Ofen mit einer Zunahme um 415 K.')


PROGRAMM = [(0, 20), (1, 20), (3, -40), (5, -40), (8, 80), (10, 80)]


def f_programm():
    return graph([(PROGRAMM, ORANGE, '', (0, 0))], 10, 1, 100, 20, ('t', '', 'h'), (THETA, '', '°C'), 'Temperaturprogramm: 20 Grad, ab 1 h Abkühlen auf −40 Grad bis 3 h, konstant bis 5 h, Erwärmen auf 80 Grad bis 8 h, konstant.', ymin=-60)


def f_klassenskala():
    px = 2.1
    Y = lambda c: -(c + 20) * px
    s = rohr(0, 0, 80 * px, 0)
    for n in range(0, 101, 5):
        y = Y(-20 + 0.8 * n)
        s += linie(9, y, 21 if n % 10 == 0 else 15, y, TINTE, 1.4)
        if n % 20 == 0:
            s += text(26, y + 4.5, f'{n} °H', 'start', gr=13)
    for c, wort in ((-20, 'Tiefkühler'), (60, 'heisses Wasser')):
        s += linie(-30, Y(c), -9, Y(c), GRAU, 1.4) + text(-34, Y(c), wort, 'end', gr=13) + text(-34, Y(c) + 17, f'{c} °C'.replace('-', '−'), 'end', gr=13)
    return svg(s, -138, -80 * px - 20, 74, 38, 'Thermometer mit eigener Skala: 0 °H bei −20 Grad Celsius im Tiefkühler, 100 °H bei 60 Grad Celsius in heissem Wasser.')


LOGGER = [('08:00', 21.6, '°C'), ('10:00', 22.1, '°C'), ('12:00', 295.6, 'K'), ('14:00', 296.1, 'K'), ('16:00', 23.4, '°C')]


def f_protokoll():
    s = recht(0, 0, 230, 28, '#efe3cf', GRAU, 0) + text(58, 19, 'Uhrzeit', mehr=' font-weight="600"') + text(172, 19, 'Anzeige', mehr=' font-weight="600"')
    for i, (zeit, wert, e) in enumerate(LOGGER):
        y = 28 + 26 * i
        s += recht(0, y, 230, 26, '#fff', GRAU, 0, 1) + text(58, y + 18, zeit) + text(172, y + 18, f'{wert} {e}')
    return svg(s + linie(115, 0, 115, 158, GRAU, 1), -2, -2, 232, 160, 'Protokoll: 08:00 21.6 °C, 10:00 22.1 °C, 12:00 295.6 K, 14:00 296.1 K, 16:00 23.4 °C.')


def f_kanister():
    s = f'<path d="M10 0 L10 -120 Q10 -136 26 -136 L88 -136 L108 -118 L140 -118 Q150 -118 150 -106 L150 0 Z" fill="#8fc3b4" stroke="{TINTE}" stroke-width="1.8"/>'
    s += f'<path d="M34 -124 L82 -124 L92 -112 L34 -112 Z" fill="#fff" stroke="{TINTE}" stroke-width="1.6"/>' + recht(112, -132, 28, 14, '#37474f', TINTE, 2)
    s += recht(22, -98, 116, 76, '#fff', TINTE, 3) + text(80, -80, 'Kühlmittel', mehr=' font-weight="700"') + text(80, -63, 'flüssig von', gr=13) + text(80, -46, '−35 °C', gr=13) + text(80, -29, 'bis 108 °C', gr=13)
    return svg(s + boden(-6, 168), -10, -142, 172, 14, 'Kanister mit der Aufschrift: Kühlmittel, flüssig von −35 °C bis 108 °C.')


def f_titan():
    s = '<rect x="0" y="-150" width="320" height="150" fill="#efc98d"/><ellipse cx="236" cy="-150" rx="60" ry="22" fill="#f6dcae"/>'
    s += '<path d="M0 -76 L40 -98 L84 -80 L130 -106 L186 -82 L236 -94 L320 -74 L320 -58 L0 -58 Z" fill="#c9985f"/><rect x="0" y="-60" width="320" height="60" fill="#b5844c"/>'
    # See in der Ebene: hinteres Ufer waagrecht, vorne flach gebogen
    s += '<path d="M320 -47 L206 -47 Q166 -46 172 -37 Q180 -26 226 -20 Q270 -14 320 -13 Z" fill="#4f4034" stroke="#3a2e24" stroke-width="1.6"/>'
    s += ''.join(linie(a, y, a + b, y, '#8b745c', 1.4) for a, y, b in ((196, -41, 26), (282, -41, 26), (196, -31, 22), (286, -24, 24)))
    s += ''.join(f'<ellipse cx="{a}" cy="{y}" rx="{r}" ry="{r * 0.6:.1f}" fill="#e8ddcc" stroke="{GRAU}" stroke-width="1.2"/>' for a, y, r in ((18, -14, 10), (122, -12, 7), (112, -48, 4), (14, -46, 5)))
    s += '<g transform="translate(-4 -12)">' + linie(44, -18, 36, -4, TINTE, 3) + linie(80, -18, 88, -4, TINTE, 3) + linie(62, -18, 62, -4, TINTE, 3) + recht(38, -34, 48, 16, '#d8dde2', TINTE, 4) + linie(74, -34, 74, -58, TINTE, 2) + kreis(74, -60, 3, TINTE)
    s += recht(30, -4, 12, 4, TINTE, TINTE, 1) + recht(56, -4, 12, 4, TINTE, TINTE, 1) + recht(82, -4, 12, 4, TINTE, TINTE, 1) + '</g>'
    s += text(58, -114, '94 K', gr=16, mehr=' font-weight="700"') + linie(62, -108, 69, -78, GRAU, 1.2) + text(252, -29, 'See', farbe='#fff')
    return svg(s, 0, -150, 320, 0, 'Landschaft auf dem Mond Titan: links eine Sonde in der Ebene, sie misst 94 K. Weit weg davon, rechts, liegt ein See.')


LUFTGASE = [('Stickstoff', -210, -196), ('Argon', -189, -186), ('Sauerstoff', -219, -183)]


def f_luft(strich=()):
    return schiene(LUFTGASE, -220, -170, 5, 'Zustände von Stickstoff, Argon und Sauerstoff zwischen −220 und −170 Grad Celsius. Argon schmilzt bei −189 Grad und siedet bei −186 Grad.', strich=strich, jede=2, zahlen=('Argon',))


def f_ofen():
    s = recht(0, -150, 210, 150, '#d5dade', TINTE, 5) + recht(12, -108, 186, 94, '#3b4046', TINTE, 4) + recht(26, -92, 158, 64, '#f2b463', TINTE, 2)
    s += ''.join(linie(26, y, 184, y, GRAU, 1.6) for y in (-52,)) + f'<path d="M66 -53 Q72 -76 105 -76 Q138 -76 144 -53 Z" fill="#b97a3a" stroke="{TINTE}" stroke-width="1.6"/>'
    s += recht(30, -103, 150, 5, '#aeb6bf', TINTE, 2, 1) + recht(66, -142, 78, 26, '#dfe8d8', TINTE, 3) + text(105, -123, '350 °F', gr=16, mehr=' font-weight="700" font-family="var(--mono)"')
    s += kreis(32, -129, 9, '#fff', TINTE) + kreis(178, -129, 9, '#fff', TINTE) + linie(32, -129, 32, -136, TINTE, 1.8) + linie(178, -129, 183, -134, TINTE, 1.8)
    return svg(s + boden(-14, 224), -18, -156, 228, 14, 'Backofen mit einem Brot, die Anzeige zeigt 350 °F.')


GASPUNKTE = [(10, 52.0), (70, 63.0)]


def f_gasvolumen(kurven=(), xvon=-350):
    """Volumen über der Celsius-Temperatur, Messpunkte; kurven: [(Nullstelle, Volumen bei 100 °C, Farbe)]."""
    X, Y = lambda c: (c - xvon) / (100 - xvon) * 290, lambda v: -v / 70 * 140
    s = ''
    for c in range(math.ceil(xvon / 50) * 50, 101, 50):
        s += linie(X(c), 0, X(c), -140, '#ddd5c6', 1) + (text(X(c), 17, str(c).replace('-', '−'), gr=13) if c % 100 == 0 else '')
    for v in range(0, 71, 10):
        s += linie(0, Y(v), 290, Y(v), '#ddd5c6', 1) + (text(-7, Y(v) + 4.5, str(v), 'end', gr=13) if v % 20 == 0 else '')
    s += pfeil(0, 0, 304, 0, TINTE, 1.6) + pfeil(X(0) if xvon else 0, 0, 0, -154, TINTE, 1.6) + text(304, 34, THETA + ' [°C]', 'end') + text(X(0) - 8, -148, '<tspan font-style="italic">V</tspan> [ml]', 'end')
    for null, v100, farbe in kurven:
        s += linie(X(null), 0, X(100), Y(v100), farbe, 1.8, ' stroke-dasharray="6 4"') + kreis(X(null), 0, 3.4, '#fff', farbe)
    s += ''.join(kreis(X(c), Y(v), 4, TINTE) for c, v in GASPUNKTE)
    if len(kurven) > 1:                                           # zweite, halb so grosse Gasmenge
        s += ''.join(kreis(X(c), Y(v / 2), 4, '#fff', ROT, 2) for c, v in GASPUNKTE)
        s += text(X(-150), Y(39), 'ganze Menge', 'end', BLAU, 13) + text(X(7), Y(39), 'halbe Menge', 'start', ROT, 13)
    return svg(s, -28, -166, 308, 40, 'Volumen einer Gasmenge über der Temperatur, zwei Messpunkte: 52 ml bei 10 °C und 63 ml bei 70 °C.', ' data-graph="1"')


def nullstelle(p):
    (a, v1), (b, v2) = p
    return a - v1 * (b - a) / (v2 - v1)


def f_verlaengert(zwei=False):
    n, v100 = nullstelle(GASPUNKTE), 52 + 90 * 11 / 60
    k = [(n, v100, BLAU)] + ([(n, v100 / 2, ROT)] if zwei else [])
    return f_gasvolumen(k)


# ── Rechenhilfen für pruefung ─────────────────────────────────────────────────────────────────────
def urteil(x):
    return 'Richtig' if x else 'Falsch'


def kelvin(c):
    """Celsius-Wert in Kelvin, abgezählt vom absoluten Nullpunkt: Schritte von 0.01 K bis zum gesuchten Strich."""
    return round((c - (-NULLPUNKT)) / 0.01) * 0.01 * K


def celsius(k):
    """Temperatur mit dem Kelvin-Wert k: Halbierungssuche auf der Celsius-Skala; zurück kommt die Temperatur."""
    a, b = -300.0, 1e5
    for _ in range(80):
        x = (a + b) / 2
        a, b = (x, b) if kelvin(x).v < k else (a, x)
    return Q(a + NULLPUNKT, K.d)


def gerundet(q):
    """Temperatur, auf ganze Grad Celsius gerundet."""
    return Q(round(q.v - NULLPUNKT) + NULLPUNKT, K.d)


def moeglich(k):
    return 'möglich' if k.v >= 0 else 'unmöglich'


def mittlere_energie(liste):
    """Mittelwert von v² der gezeichneten Teilchen (gleiches Gas, gleiche Masse)."""
    return sum(p[2] ** 2 for p in liste) / len(liste)


def heissester():
    return f'Behälter {max(BEHAELTER, key=lambda i: mittlere_energie(BEHAELTER[i]))}'


def jedes_schneller():
    return urteil(min(p[2] for p in BEHAELTER[1]) > max(p[2] for p in BEHAELTER[2]))


def halbieren():
    """Jedes zweite Teilchen (nach Tempo gemischt) weg: Ändert sich der Mittelwert?"""
    ganz = sorted(BEHAELTER[3], key=lambda p: p[2])
    halb = [p for i, p in enumerate(ganz) if i % 4 in (0, 3)]
    d = mittlere_energie(halb) / mittlere_energie(ganz) - 1
    return 'bleibt gleich' if abs(d) < 0.03 else 'steigt' if d > 0 else 'sinkt'


def energie(c):
    """Mittlere Bewegungsenergie eines Teilchens, relativ: proportional zur Kelvin-Temperatur."""
    return kelvin(c).v


def vergleich(x, y, worte=('grösser', 'gleich gross', 'kleiner')):
    return worte[1] if abs(x - y) < 1e-9 * max(abs(x), 1) else worte[0] if x > y else worte[2]


LEITUNG = {'Schraube': 50.0, 'Holz': 0.13}                       # Wärmeleitfähigkeit in W/(m·K), Formelsammlung


def gefuehl(c, hand=33):
    """Welcher Gegenstand fühlt sich heisser oder kälter an? Der bessere Leiter tauscht mehr Energie mit der Hand aus, in der Richtung des Gefälles."""
    strom = {n: l * (c - hand) for n, l in LEITUNG.items()}
    n = max(strom, key=lambda k: abs(strom[k]))
    return n, 'heisser' if strom[n] > 0 else 'kälter'


def durchmischt():
    """In welchem Bild sind beide Sorten in beiden Hälften gleich häufig?"""
    p = sorted(((q[0], q[1]) for q in GEMISCHT), key=lambda q: (q[1] // 21, q[0]))
    links = [sum(x < 75 for x, _ in p[i::2]) for i in (0, 1)]
    return 'Bild 3' if all(3 <= n <= 6 for n in links) else 'keines'


def mischen(m1, c1, m2, c2):
    return (m1 * c1 + m2 * c2) / (m1 + m2)


def waermefluss(c1, c2):
    return 'nein' if c1 == c2 else 'ja, vom Fass in das Wasser der Kanne' if c1 > c2 else 'ja, vom Wasser der Kanne in das Fass'


def bahnbild(klein, warm):
    """Bild zu den Angaben: gemessen werden die Schritte der gezeichneten Bahnen."""
    weite = {n: sum(math.hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(p, p[1:])) / (len(p) - 1) for n in KUGELN for p in (bahnkurve(n),)}
    return f'Bild {sorted(weite, key=weite.get)[klein + warm]}'


def zustand(c, schmelz, siede):
    return 'fest' if c < schmelz else 'flüssig' if c < siede else 'gasförmig'


def form():
    """Fest: Jedes Teilchen hat in der Zeichnung genau ausgerichtete Nachbarn (Gitter); flüssig: dicht ohne Gitter; gasförmig: weit auseinander."""
    aus = {}
    for nr, p in {1: [q[:2] for q in verstreut(3, 20, 100, 118)], 2: gitter(20, 5, 100, 118), 3: geschichtet(20, 100, 118, 12)}.items():
        nah = sorted(min(math.hypot(a[0] - b[0], a[1] - b[1]) for b in p if b != a) for a in p)
        reihen = len({round(y, 1) for _, y in p})
        aus['gasförmig' if nah[10] > 13 else 'fest' if reihen <= 4 else 'flüssig'] = f'Bild {nr}'
    return aus


def uebergang(von, nach):
    return {('fest', 'flüssig'): 'schmelzen', ('flüssig', 'fest'): 'erstarren', ('gasförmig', 'flüssig'): 'kondensieren', ('flüssig', 'gasförmig'): 'verdampfen'}[von, nach]


def stoffe_im(c, was, liste=FLUESSIG):
    return ' und '.join(n for n, f, v in liste if zustand(c, f, v) == was)


def erstarren(von, bis):
    n = [x for x, f, v in FLUESSIG if zustand(von, f, v) == 'flüssig' and zustand(bis, f, v) == 'fest']
    return 'alle drei' if len(n) == 3 else 'nur ' + n[0] if len(n) == 1 else ' und '.join(n)


def haltepunkt():
    """Temperatur, bei der die gezeichnete Kurve stehen bleibt, auf 10 °C abgelesen."""
    p = [abkuehlen(i / 4) for i in range(65)]
    return Q(round(next(a for a, b in zip(p, p[1:]) if a == b) / 10) * 10 + NULLPUNKT, K.d)


def schmelze(min_):
    a, b = abkuehlen(min_ - 0.1), abkuehlen(min_ + 0.1)
    return 'fest und flüssig zugleich' if a == b else 'nur flüssig' if abkuehlen(min_) > 327 else 'nur fest'


def programm(h):
    """Temperatur im gezeichneten Programm."""
    for (a, x), (b, y) in zip(PROGRAMM, PROGRAMM[1:]):
        if a <= h <= b:
            return x + (y - x) * (h - a) / (b - a)


def faktor(c1, c2):
    return energie(c2) / energie(c1)


def rueckweg(c, f):
    """Temperatur, bei der die mittlere Bewegungsenergie das f-Fache des Werts bei c Grad Celsius ist (Halbierungssuche)."""
    a, b = NULLPUNKT * -1, 5000.0
    for _ in range(80):
        x = (a + b) / 2
        a, b = (x, b) if faktor(c, x) < f else (a, x)
    return Q(a + NULLPUNKT, K.d)


def in_celsius(n):
    """Eigene Skala: Gerade durch die beiden Fixpunkte."""
    return Q(-20 + (60 - -20) * n / 100 + NULLPUNKT, K.d)


def in_klasse(k):
    a, b = -1000.0, 1000.0
    for _ in range(80):
        x = (a + b) / 2
        a, b = (x, b) if in_celsius(x).v < k else (a, x)
    return a


def logger():
    return [kelvin(x) if e == '°C' else x * K for _, x, e in LOGGER]


def fahrenheit(c):
    return 32 + (212 - 32) * c / 100


def doppelt():
    """°C-Wert, bei dem die Fahrenheit-Zahl doppelt so gross ist (Halbierungssuche)."""
    a, b = 0.0, 1000.0
    for _ in range(80):
        x = (a + b) / 2
        a, b = (x, b) if fahrenheit(x) > 2 * x else (a, x)
    return a


def volumen_null(c1, v1, c2, v2):
    """In kleinen Schritten von der ersten Messung abwärts, bis das Volumen null ist."""
    je, c, v = (v2 - v1) / (c2 - c1), c1, v1
    while v > 0:
        c, v = c - 0.001, v - 0.001 * je
    return Q(c + NULLPUNKT, K.d)


def reihenfolge(c):
    """Welches Gas der Luft siedet beim Erwärmen zuerst?"""
    return min((g for g in LUFTGASE if zustand(c, *g[1:]) != 'gasförmig'), key=lambda g: g[2])[0]


def fluessige(c):
    n = stoffe_im(c, 'flüssig', LUFTGASE).split(' und ')
    return 'alle drei' if len(n) == 3 else 'nur ' + n[0] if len(n) == 1 else ' und '.join(n)


HILFEN = dict(urteil=urteil, kelvin=kelvin, celsius=celsius, gerundet=gerundet, moeglich=moeglich, heissester=heissester, jedes_schneller=jedes_schneller, halbieren=halbieren, energie=energie, vergleich=vergleich, gefuehl=gefuehl,
              durchmischt=durchmischt, mischen=mischen, waermefluss=waermefluss, bahnbild=bahnbild, zustand=zustand, form=form, uebergang=uebergang, stoffe_im=stoffe_im, erstarren=erstarren, haltepunkt=haltepunkt,
              schmelze=schmelze, programm=programm, faktor=faktor, rueckweg=rueckweg, in_celsius=in_celsius, in_klasse=in_klasse, logger=logger, fahrenheit=fahrenheit, doppelt=doppelt, volumen_null=volumen_null, reihenfolge=reihenfolge,
              fluessige=fluessige)

AUFGABEN = [

 # ══ A Temperatur und Teilchen: Kern ═════════════════════════════════════════════════════════════
 dict(id='ak1', abschnitt='A', kompetenz='5.1-1', stufe='kern', titel='Drei Behälter mit Gas', lernen='teilchen', figur=f_behaelter(),
  auftrag=r'Drei gleich grosse Behälter enthalten dasselbe Gas. Die Pfeile zeigen die Geschwindigkeit der Teilchen, in allen Bildern mit demselben Massstab.', teile=[
  w(r'In welchem Behälter ist die Temperatur am höchsten?', ('Behälter 1', 'Behälter 2', 'Behälter 3'), 'Behälter 1',
    r'<p>Die Temperatur ist ein Mass für die mittlere Bewegungsenergie der Teilchen. In Behälter 1 sind die Pfeile im Mittel am längsten, die Teilchen haben dort im Mittel am meisten Bewegungsenergie. Wie viele Teilchen es sind, spielt dafür keine Rolle.</p>', 'heissester()'),
  w(r'«In Behälter 1 ist jedes Teilchen schneller als jedes Teilchen in Behälter 2.»', RF, 'Falsch',
    r'<p>Auch in Behälter 1 gibt es kurze Pfeile, und in Behälter 2 gibt es längere als diese. In jedem Gas sind einzelne Teilchen langsam und andere schnell. Die Temperatur sagt nur etwas über den Mittelwert.</p>', 'jedes_schneller()'),
  w(r'Aus Behälter 3 entweicht die Hälfte der Teilchen, langsame und schnelle gleichermassen. Die übrigen bewegen sich gleich wie vorher. Die Temperatur in Behälter 3 …', ('steigt', 'bleibt gleich', 'sinkt'), 'bleibt gleich',
    r'<p>Der Mittelwert der Bewegungsenergie ist derselbe wie vorher, also auch die Temperatur. Halb so gross ist nur die Bewegungsenergie aller Teilchen zusammen.</p>', 'halbieren()'),
 ]),

 dict(id='ak2', abschnitt='A', kompetenz='5.1-1', stufe='kern', titel='Aussagen zur Temperatur', lernen='teilchen',
  auftrag=r'Entscheide und begründe mit den Teilchen.', teile=[
  w(r'«Eine Eisenschraube und ein Stück Kupferdraht sind gleich warm. Dann haben ihre Teilchen im Mittel gleich viel Bewegungsenergie.»', RF, 'Richtig',
    r'<p>Genau das misst die Temperatur, unabhängig vom Stoff. Die Eisenteilchen haben eine andere Masse als die Kupferteilchen und sind darum im Mittel nicht gleich schnell. Ihre mittlere Bewegungsenergie ist aber gleich.</p>', 'urteil(energie(20) == energie(20))'),
  w(r'«In einem Eiszapfen bei \(-5\;°\text{C}\) stehen die Wasserteilchen still.»', RF, 'Falsch',
    r'<p>Die Teilchen schwingen um ihre festen Plätze. Am schwächsten ist die Bewegung erst am absoluten Nullpunkt bei \(-273.15\;°\text{C}\), und \(-5\;°\text{C}\) liegt weit darüber. Bei \(0\;°\text{C}\) schmilzt Eis, ein Stillstand ist das nicht.</p>', 'urteil(energie(-5) == 0)'),
  w(r'«Glas wird in der Sonne wärmer, weil seine Teilchen dabei grösser werden.»', RF, 'Falsch',
    r'<p>Die Teilchen selbst bleiben gleich gross und gleich schwer. Wärmer heisst: Sie schwingen heftiger. Dabei rücken sie im Mittel ein wenig auseinander, und das Glas dehnt sich etwas aus.</p>', "urteil('Grösse' in ('Bewegung', 'Abstand'))"),
 ]),

 dict(id='ak3', abschnitt='A', kompetenz='5.1-1', stufe='kern', titel='Schraube in der Saunabank', lernen='leitung', figur=f_sauna(),
  auftrag=r'Eine Saunabank aus Holz ist mit Schrauben aus Stahl zusammengebaut. Die Sauna ist seit Stunden \(80\;°\text{C}\) warm. Wer die Schraube berührt, zieht die Hand sofort zurück, auf dem Holz kann man sitzen.', teile=[
  w(r'Welche Temperatur haben Schraube und Holz?', ('Beide sind gleich warm.', 'Die Schraube ist wärmer.', 'Das Holz ist wärmer.'), 'Beide sind gleich warm.',
    r'<p>Beide sind seit Stunden im selben Raum und haben die Temperatur der Umgebung angenommen. Die mittlere Bewegungsenergie der Teilchen ist in der Schraube und im Holz gleich gross.</p>', "vergleich(energie(80), energie(80), ('Die Schraube ist wärmer.', 'Beide sind gleich warm.', 'Das Holz ist wärmer.'))"),
  w(r'Warum fühlt sich die Schraube heisser an?', ('Stahl enthält mehr Hitze als Holz.', 'Die Stahlteilchen sind schneller als die Holzteilchen.', 'Stahl leitet die Energie schneller in die Hand.'), 'Stahl leitet die Energie schneller in die Hand.',
    r'<p>Die Hand misst keine Temperatur. Sie spürt, wie schnell ihre Haut Energie aufnimmt oder abgibt. Stahl leitet viel besser als Holz und liefert laufend Energie nach. Beim Holz kühlt sich nur die oberste Schicht ab, von innen kommt wenig nach.</p>',
    "'Stahl leitet die Energie schneller in die Hand.' if gefuehl(80) == ('Schraube', 'heisser') else ''"),
  w(r'Im Winter steht dieselbe Bank draussen, bei \(-10\;°\text{C}\). Was fühlt sich jetzt kälter an?', ('das Holz', 'die Schraube', 'beides gleich'), 'die Schraube',
    r'<p>Wieder sind beide gleich kalt. Die Energie geht nun von der warmen Hand weg, und durch den Stahl geht das schneller. Darum fühlt sich die Schraube kälter an. Dasselbe Metall wirkt also einmal heisser und einmal kälter als das Holz daneben.</p>',
    "'die Schraube' if gefuehl(-10) == ('Schraube', 'kälter') else ''"),
 ]),

 dict(id='ak4', abschnitt='A', kompetenz='5.1-1', stufe='kern', titel='Trennwand im Gasbehälter', lernen='teilchen', figur=f_trennwand(),
  auftrag=r'In einem Behälter ist links Helium (orange) und rechts Argon (blau), beide haben \(20\;°\text{C}\) und denselben Druck. Dann zieht man die Trennwand heraus. Niemand rührt, die Temperatur bleibt gleich.', teile=[
  w(r'Welches Bild zeigt den Behälter nach langer Zeit?', BILDER, 'Bild 3',
    r'<p>Die Teilchen fliegen ungeordnet umher und stossen dauernd zusammen. So gelangt jede Sorte mit der Zeit überallhin. Dieses Vermischen ohne Rühren heisst Diffusion. Dass sich die beiden Sorten von selbst wieder trennen, ist bei so vielen Teilchen praktisch ausgeschlossen.</p>', 'durchmischt()'),
  w(r'Man wiederholt den Versuch, diesmal sind beide Gase \(60\;°\text{C}\) warm. Bis sie vermischt sind, dauert es …', ('länger', 'gleich lang', 'weniger lang'), 'weniger lang',
    r'<p>Bei höherer Temperatur haben die Teilchen im Mittel mehr Bewegungsenergie, sie sind schneller. Darum vermischen sie sich in kürzerer Zeit.</p>', "vergleich(1/energie(60)**0.5, 1/energie(20)**0.5, ('länger', 'gleich lang', 'weniger lang'))"),
 ]),

 dict(id='ak5', abschnitt='A', kompetenz='5.1-1', stufe='kern', titel='Wasser in das Fass giessen', lernen='teilchen', figur=f_fass(),
  auftrag=r'In einem Fass sind \(90\) Liter Wasser, in der Giesskanne \(6\) Liter. Beide haben \(17\;°\text{C}\). Der Inhalt der Kanne wird in das Fass geleert. Der Austausch mit der Umgebung ist vernachlässigbar.', teile=[
  w(r'Welche Temperatur hat das Wasser danach?', ('17 Grad Celsius', '34 Grad Celsius', 'etwas mehr als 17 Grad Celsius'), '17 Grad Celsius',
    r'<p>Temperaturen zählt man nicht zusammen. Alle Teilchen hatten schon vorher im Mittel gleich viel Bewegungsenergie. Der Mittelwert über alle zusammen ist derselbe.</p>', "'17 Grad Celsius' if abs(mischen(90, 17, 6, 17) - 17) < 1e-9 else ''"),
  w(r'Geht dabei Wärme über?', ('ja, vom Fass in das Wasser der Kanne', 'ja, vom Wasser der Kanne in das Fass', 'nein'), 'nein',
    r'<p>Wärme ist Energie, die von selbst vom wärmeren zum kälteren Körper übergeht. Ohne Temperaturunterschied gibt es keine Wärme, auch wenn sich die Teilchen in beiden Portionen heftig bewegen.</p>', 'waermefluss(17, 17)'),
  w(r'Vergleiche das Wasser im Fass nachher und vorher: Die Bewegungsenergie aller Teilchen zusammen ist nachher …', ('grösser', 'gleich gross', 'kleiner'), 'grösser',
    r'<p>Der Mittelwert je Teilchen ist gleich, es sind aber mehr Teilchen im Fass. Zusammen haben sie mehr Bewegungsenergie. Die Temperatur hängt nicht von der Menge ab, die Energie schon.</p>', 'vergleich(96*energie(17), 90*energie(17))'),
 ]),

 # ── A Vertiefung ──
 dict(id='av1', abschnitt='A', kompetenz='5.1-1', stufe='vertiefung', titel='Kunststoffkugeln unter dem Mikroskop', figur=f_bahnen(),
  auftrag=r'In ruhigem Wasser schweben winzige Kunststoffkugeln, manche mit \(1\;\text{µm}\) Durchmesser, manche mit \(4\;\text{µm}\). Alle zittern. Die roten Linien zeigen die Wege von drei Kugeln in gleich langer Zeit: je eine kleine in Wasser von \(20\;°\text{C}\) und von \(60\;°\text{C}\) und eine grosse in Wasser von \(20\;°\text{C}\).', teile=[
  w(r'Welches Bild gehört zur kleinen Kugel im warmen Wasser?', BILDER, 'Bild 1',
    r'<p>Bei \(60\;°\text{C}\) bewegen sich die Wasserteilchen heftiger als bei \(20\;°\text{C}\) und schieben die Kugel stärker hin und her. Zudem ist warmes Wasser dünnflüssiger. Von den beiden Bildern mit kleiner Kugel gehört darum jenes mit den grösseren Zacken dazu.</p>', 'bahnbild(True, True)'),
  w(r'Warum zittert die grosse Kugel weniger?', ('Auf sie treffen weniger Wasserteilchen.', 'Sie ist kälter als das Wasser.', 'Die Stösse von allen Seiten gleichen sich besser aus.'), 'Die Stösse von allen Seiten gleichen sich besser aus.',
    r'<p>Auf die grosse Kugel treffen in jedem Augenblick sogar mehr Wasserteilchen. Bei sehr vielen Stössen kommen aber von links und rechts fast gleich viele, der Unterschied fällt kaum ins Gewicht. Zudem ist die grosse Kugel schwerer und wird im Wasser stärker gebremst.</p>',
    "'Die Stösse von allen Seiten gleichen sich besser aus.' if bahnbild(False, False) == 'Bild 3' else ''"),
  w(r'«Die Kugeln zittern, weil das Wasser im Glas noch ein wenig strömt.» Welche Beobachtung spricht dagegen?', ('Die Kugeln sind verschieden gross.', 'Benachbarte Kugeln bewegen sich unabhängig voneinander in verschiedene Richtungen.', 'Das Wasser ist durchsichtig.'),
    'Benachbarte Kugeln bewegen sich unabhängig voneinander in verschiedene Richtungen.',
    r'<p>Eine Strömung nähme benachbarte Kugeln gemeinsam in dieselbe Richtung mit. Beobachtet wird, dass jede ihren eigenen Zickzackweg geht. Das passt zu zufälligen Stössen der Wasserteilchen.</p>',
    "'Benachbarte Kugeln bewegen sich unabhängig voneinander in verschiedene Richtungen.' if bahnbild(True, False) != bahnbild(True, True) else ''"),
 ]),

 # ══ B Aggregatzustände: Kern ════════════════════════════════════════════════════════════════════
 dict(id='bk1', abschnitt='B', kompetenz='5.1-1', stufe='kern', titel='Zwanzig Teilchen, drei Bilder', lernen='zustand', figur=f_zustaende(),
  auftrag=r'Die drei Bilder zeigen denselben Stoff im gleichen Gefäss, einmal fest, einmal flüssig und einmal gasförmig.', teile=[
  w(r'Welches Bild zeigt die Flüssigkeit?', BILDER, 'Bild 3',
    r'<p>In einer Flüssigkeit liegen die Teilchen dicht beisammen, aber ungeordnet. Sie lassen sich gegeneinander verschieben, darum füllt die Flüssigkeit das Gefäss unten von Wand zu Wand.</p>', "form()['flüssig']"),
  w(r'Man nimmt das Gefäss weg. In welchem Bild behält der Stoff seine Form?', BILDER, 'Bild 2',
    r'<p>In einem festen Körper sitzt jedes Teilchen auf seinem Platz und schwingt nur darum herum. Er braucht kein Gefäss, um seine Form zu behalten. Die Flüssigkeit würde auseinanderfliessen, das Gas sich im ganzen Raum verteilen.</p>', "form()['fest']"),
  w(r'Der Stoff geht vom Zustand in Bild 2 in den Zustand in Bild 3 über. Wie heisst dieser Übergang?', UEBERGANG, 'schmelzen',
    r'<p>Bild 2 zeigt den festen Körper, Bild 3 die Flüssigkeit. Der Übergang von fest zu flüssig heisst schmelzen. Die Teilchen verlassen dabei ihre festen Plätze, ihre Grösse und ihre Anzahl ändern sich nicht.</p>', "uebergang('fest', 'flüssig') if form()['fest'] == 'Bild 2' and form()['flüssig'] == 'Bild 3' else ''"),
 ]),

 dict(id='bk2', abschnitt='B', kompetenz='5.1-1', stufe='kern', titel='Was geschieht hier mit dem Stoff?', lernen='zustand',
  auftrag=r'Welcher Übergang zwischen den Aggregatzuständen findet statt? Verdampfen steht hier für jeden Übergang von flüssig zu gasförmig.', teile=[
  w(r'Jemand kommt an einem kalten Tag in ein warmes Schulhaus, und die Brille beschlägt.', UEBERGANG, 'kondensieren',
    r'<p>In der Luft im Schulhaus ist Wasserdampf, ein unsichtbares Gas. An den kalten Gläsern wird er flüssig und bildet feine Tröpfchen.</p>', "uebergang('gasförmig', 'flüssig')"),
  w(r'Ein Tropfen Desinfektionsmittel auf der Hand ist nach kurzer Zeit verschwunden.', UEBERGANG, 'verdampfen',
    r'<p>Der flüssige Alkohol wird gasförmig. Geschieht das wie hier unter dem Siedepunkt und nur an der Oberfläche, sagt man genauer verdunsten. Am Siedepunkt entstehen auch im Innern der Flüssigkeit Gasblasen, dann heisst es sieden.</p>', "uebergang('flüssig', 'gasförmig')"),
  w(r'Heisse Bronze ist in eine Form gegossen worden. Am nächsten Tag nimmt man eine fertige Statue heraus.', UEBERGANG, 'erstarren',
    r'<p>Die flüssige Bronze kühlt ab und wird fest. Dieser Übergang heisst erstarren, bei Wasser sagt man auch gefrieren. Es ist die Umkehrung des Schmelzens.</p>', "uebergang('flüssig', 'fest')"),
 ]),

 dict(id='bk3', abschnitt='B', kompetenz='5.1-1', stufe='kern', titel='Drei Stoffe im Chemielager', lernen='zustand', figur=f_stoffe(),
  auftrag=r'Das Diagramm zeigt für drei Stoffe, bei welcher Temperatur sie fest, flüssig oder gasförmig sind.', beleg='Schmelz- und Siedepunkte: Richtwerte', teile=[
  w(r'Welcher Stoff ist bei \(100\;°\text{C}\) gasförmig?', ('Aceton', 'Quecksilber', 'Glycerin'), 'Aceton',
    r'<p>Gasförmig ist ein Stoff oberhalb seines Siedepunkts. Geh bei \(100\;°\text{C}\) senkrecht durch die drei Streifen: Aceton siedet schon bei knapp \(60\;°\text{C}\), die beiden anderen sind noch flüssig. Jeder Stoff hat seinen eigenen Siedepunkt, \(100\;°\text{C}\) ist jener von Wasser.</p>', "stoffe_im(100, 'gasförmig')", figur_loesung=f_stoffe([(100, ROT)])),
  w(r'Alle drei Stoffe werden von \(25\;°\text{C}\) auf \(-60\;°\text{C}\) abgekühlt. Welche erstarren laut Diagramm?', ('nur Glycerin', 'Quecksilber und Glycerin', 'alle drei'), 'Quecksilber und Glycerin',
    r'<p>Bei \(25\;°\text{C}\) sind alle drei flüssig. Beim Abkühlen kommt zuerst der Schmelzpunkt von Glycerin, bei rund \(-40\;°\text{C}\) jener von Quecksilber. Aceton bleibt flüssig: Sein Schmelzpunkt liegt bei rund \(-95\;°\text{C}\), also tiefer als \(-60\;°\text{C}\).</p>', 'erstarren(25, -60)'),
 ]),

 dict(id='bk4', abschnitt='B', kompetenz='5.1-1', stufe='kern', titel='Metall in der Gussform', lernen='zustand', figur=f_schmelze(),
  auftrag=r'Ein reines Metall wird flüssig in eine Form gegossen und kühlt ab. Das Diagramm zeigt seine Temperatur.', beleg='Schmelzpunkte: Richtwerte', teile=[
  w(r'In welchem Zustand ist das Metall nach \(2\;\text{min}\)?', ('nur flüssig', 'fest und flüssig zugleich', 'nur fest'), 'nur flüssig',
    r'<p>Das Metall wurde flüssig eingefüllt und kühlt noch ab. Das Erstarren beginnt erst dort, wo die Temperatur stehen bleibt.</p>', 'schmelze(2)'),
  w(r'In welchem Zustand ist es nach \(6\;\text{min}\)?', ('nur flüssig', 'fest und flüssig zugleich', 'nur fest'), 'fest und flüssig zugleich',
    r'<p>Zwischen \(3\;\text{min}\) (Punkt A) und \(8\;\text{min}\) (Punkt B) bleibt die Temperatur gleich, obwohl das Metall weiter Energie abgibt. In dieser Zeit erstarrt es: Immer mehr Teilchen finden einen festen Platz. Erst bei B ist alles fest, und es wird wieder kälter.</p>', 'schmelze(6)', figur_loesung=f_schmelze(True)),
  t(r'Lies ab, bei welcher Temperatur das Metall erstarrt. Welches Metall ist es: Zinn (Schmelzpunkt \(232\;°\text{C}\)), Blei (\(327\;°\text{C}\)) oder Zink (\(420\;°\text{C}\))?', r'rund \(330\;°\text{C}\), Blei',
    r'<p><strong>Ansatz:</strong> Ein reiner Stoff erstarrt und schmilzt bei derselben Temperatur. Man liest sie dort ab, wo die Linie waagrecht verläuft.</p><p>Das waagrechte Stück liegt etwas über der Mitte zwischen \(300\;°\text{C}\) und \(350\;°\text{C}\), also bei rund \(330\;°\text{C}\). Dazu passt Blei. Zink wäre bei dieser Temperatur längst fest, Zinn noch ganz flüssig.</p>', '(haltepunkt(), abs(haltepunkt().v - 327 - 273.15) < 10)', platz=14),
 ]),

 # ── B Vertiefung ──
 dict(id='bv1', abschnitt='B', kompetenz='5.1-1', stufe='vertiefung', titel='Fahne über dem Wasserkessel', lernen='zustand', figur=f_kessel(),
  auftrag=r'Im Kessel siedet Wasser. Direkt an der Öffnung (1) sieht man nichts, ein Stück weiter beginnt eine weisse Fahne (2). Weiter oben (3) ist sie verschwunden.', teile=[
  w(r'Was strömt an der Stelle 1 aus?', ('Wasserdampf', 'feine Wassertröpfchen', 'nichts, dort ist eine Lücke'), 'Wasserdampf',
    r'<p>Beim Sieden wird das Wasser im Innern gasförmig und strömt als Wasserdampf aus. Wasserdampf ist ein Gas und unsichtbar wie Luft.</p>', "'Wasserdampf' if zustand(101, 0, 100) == 'gasförmig' else ''"),
  w(r'Woraus besteht die weisse Fahne an der Stelle 2?', ('aus Wasserdampf', 'aus Rauch', 'aus feinen Wassertröpfchen'), 'aus feinen Wassertröpfchen',
    r'<p>Der Dampf mischt sich mit der kühleren Luft und kondensiert. Es entstehen flüssige Tröpfchen wie beim Nebel. Sie streuen das Licht, darum sieht man sie. Im Alltag nennt man die Fahne «Dampf», in der Physik ist nur das unsichtbare Gas Wasserdampf.</p>', "'aus feinen Wassertröpfchen' if uebergang('gasförmig', zustand(60, 0, 100)) == 'kondensieren' else ''"),
  w(r'Welcher Übergang lässt die Fahne an der Stelle 3 verschwinden?', UEBERGANG, 'verdampfen',
    r'<p>Die Tröpfchen verteilen sich in der trockeneren Luft und werden wieder gasförmig, sie verdampfen. Weil sie dabei viel kälter als \(100\;°\text{C}\) sind, sagt man genauer: Sie verdunsten.</p>', "uebergang('flüssig', 'gasförmig')"),
 ]),

 # ══ C Celsius und Kelvin: Kern ══════════════════════════════════════════════════════════════════
 dict(id='ck1', abschnitt='C', kompetenz='5.1-2, 5.1-3', stufe='kern', titel='Thermometer mit zwei Skalen', lernen='skalen', figur=f_thermometer(),
  auftrag=r'Das Thermometer hängt an einem Wintertag im Freien. Es ist links in Grad Celsius und rechts in Kelvin angeschrieben.', teile=[
  t(r'Lies die Temperatur auf beiden Skalen ab.', r'\(-15\;°\text{C}\), \(258\;\text{K}\)',
    r'<p>Ein kleiner Strich bedeutet links \(5\;°\text{C}\) und rechts \(5\;\text{K}\). Der Faden endet links in der Mitte zwischen \(-20\) und \(-10\), rechts etwas unter \(260\).</p><p>Kontrolle mit \(T = \vartheta + 273.15\), wobei \(T\) die Zahl in K und \(\vartheta\) jene in °C ist:</p>\[ T = -15 + 273.15 = 258.15 \]',
    '(grad_c(-15), kelvin(-15))', werte=dict(T='258.15', vartheta='-15'), figur_loesung=f_thermometer(True), platz=14),
  w(r'Womit sind \(0\;°\text{C}\) und \(100\;°\text{C}\) ursprünglich festgelegt worden?', ('mit einer kalten Winternacht und der Körpertemperatur', 'mit der tiefsten möglichen Temperatur und siedendem Wasser', 'mit schmelzendem Eis und siedendem Wasser'), 'mit schmelzendem Eis und siedendem Wasser',
    r'<p>Beides lässt sich fast überall gleich herstellen, darum eignet es sich als Fixpunkt. Dazu gehört die Angabe «bei Normaldruck», denn der Siedepunkt hängt vom Luftdruck ab. Dazwischen liegen \(100\) gleiche Schritte.</p>', "'mit schmelzendem Eis und siedendem Wasser' if (zustand(0, 0, 100), zustand(-0.01, 0, 100), zustand(100, 0, 100)) == ('flüssig', 'fest', 'gasförmig') else ''"),
  w(r'Man verlängert beide Skalen in Gedanken immer weiter nach unten. Warum kommen in Kelvin nie negative Zahlen vor?', ('Die Skala beginnt bei der tiefsten möglichen Temperatur.', 'Ein Kelvin ist grösser als ein Grad Celsius.', 'Bei \\(0\\;\\text{K}\\) gefriert Wasser.'),
    'Die Skala beginnt bei der tiefsten möglichen Temperatur.',
    r'<p>\(0\;\text{K}\) ist der absolute Nullpunkt bei \(-273.15\;°\text{C}\). Dort ist die Teilchenbewegung am kleinsten, kälter kann nichts werden. Der Nullpunkt der Celsius-Skala ist dagegen willkürlich gewählt, darum gibt es dort negative Werte. Die Schritte sind auf beiden Skalen gleich gross.</p>',
    "'Die Skala beginnt bei der tiefsten möglichen Temperatur.' if abs(kelvin(-273.15).v) < 1e-9 else ''"),
 ]),

 dict(id='ck2', abschnitt='C', kompetenz='5.1-2', stufe='kern', titel='Angaben im Datenblatt', lernen='nullpunkt',
  auftrag=r'In Datenblättern stehen diese beiden Angaben. Sind sie physikalisch möglich?', teile=[
  w(r'«Der Detektor wird auf \(4\;\text{K}\) gekühlt.»', MOEGLICH, 'möglich',
    r'<p>\(4\;\text{K}\) liegen über dem absoluten Nullpunkt, in Grad Celsius sind das rund \(-269\;°\text{C}\). Das ist sehr kalt, aber mit flüssigem Helium erreichbar.</p>', 'moeglich(4*K)'),
  w(r'«Die Probe wird von \(20\;°\text{C}\) aus um \(300\;\text{K}\) abgekühlt.»', MOEGLICH, 'unmöglich',
    r'<p>\(20\;°\text{C}\) sind rund \(293\;\text{K}\). Weiter als bis \(0\;\text{K}\) kann man nicht abkühlen, also höchstens um \(293\;\text{K}\). Eine Erwärmung um \(300\;\text{K}\) wäre dagegen möglich.</p>', 'moeglich(kelvin(20) - 300*K)'),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='5.1-3', stufe='kern', titel='Vier Anzeigen', lernen='skalen', figur=f_anzeigen(),
  auftrag=r'Rechne die Temperaturen bei a bis c in die andere Einheit um. Runde überall auf ganze Grad oder Kelvin.', teile=[
  t(r'Bügeleisen: \(165\;°\text{C}\)', r'\(438\;\text{K}\)', r'<p><strong>Ansatz:</strong> \(T = \vartheta + 273.15\) mit \(T\) in K und \(\vartheta\) in °C.</p>\[ T = 165 + 273.15 = 438.15 \]<p>Das sind rund \(438\;\text{K}\).</p>', 'kelvin(165)', werte=dict(T='438.15', vartheta='165')),
  t(r'Wetterstation auf einem Berg: \(-26\;°\text{C}\)', r'\(247\;\text{K}\)', r'<p><strong>Ansatz:</strong> \(T = \vartheta + 273.15\), das Vorzeichen gehört zur Zahl.</p>\[ T = -26 + 273.15 = 247.15 \]<p>Das sind rund \(247\;\text{K}\). Kontrolle: Es ist kälter als \(0\;°\text{C}\), also müssen es weniger als \(273\;\text{K}\) sein.</p>', 'kelvin(-26)', werte=dict(T='247.15', vartheta='-26')),
  t(r'Sensor einer Wärmebildkamera: \(80\;\text{K}\)', r'\(-193\;°\text{C}\)', r'<p><strong>Ansatz:</strong> nach der Celsius-Temperatur umstellen.</p>\[ T = \vartheta + 273.15 \]\[ \vartheta = T - 273.15 \]\[ \vartheta = 80 - 273.15 = -193.15 \]<p>Das sind rund \(-193\;°\text{C}\).</p>', 'gerundet(celsius(80))', werte=dict(T='80', vartheta='-193.15')),
  t(r'Ein Ofen hat zuerst \(24\;°\text{C}\). Dann wird er um \(415\;\text{K}\) wärmer. Welche Temperatur hat er am Schluss, in °C und in K?', r'\(439\;°\text{C}\), \(712\;\text{K}\)',
    r'<p><strong>Ansatz:</strong> Endwert gleich Anfangswert plus Änderung.</p>\[ \vartheta_2 = \vartheta_1 + \Delta T \]\[ \vartheta_2 = 24\;°\text{C} + 415\;\text{K} = 439\;°\text{C} \]<p>Die Änderung wird nicht umgerechnet, nur die Endtemperatur:</p>\[ 439 + 273.15 = 712.15 \]<p>Das sind rund \(712\;\text{K}\).</p>',
    '(kelvin(24) + 415*K, kelvin(24) + 415*K)', werte=dict(vartheta_1='grad_c(24)', vartheta_2='grad_c(439)', DT='415*K')),
 ]),

 dict(id='ck4', abschnitt='C', kompetenz='5.1-3', stufe='kern', titel='Programm im Klimaschrank', lernen='skalen', figur=f_programm(),
  auftrag=r'In einem Klimaschrank wird Elektronik geprüft. Das Diagramm zeigt die Temperatur während des Programms.', teile=[
  t(r'Wie gross ist die Temperaturänderung beim Abkühlen, in °C und in K?', r'\(\Delta\vartheta = -60\) °C, \(\Delta T = -60\;\text{K}\)',
    r'<p><strong>Ansatz:</strong> Endwert minus Anfangswert. Abgelesen: \(20\;°\text{C}\) am Anfang und \(-40\;°\text{C}\) am Ende.</p>\[ \Delta T = \vartheta_2 - \vartheta_1 \]\[ \Delta T = -40\;°\text{C} - 20\;°\text{C} = -60\;\text{K} \]<p>Eine Differenz hat in °C und in K denselben Zahlenwert. Das Minus bedeutet Abkühlung.</p>',
    '(programm(3) - programm(0), (programm(3) - programm(0))*K)', werte=dict(DT='-60*K', Dvartheta='-40 - 20', vartheta_1='grad_c(20)', vartheta_2='grad_c(-40)')),
  t(r'Wie gross ist sie beim Erwärmen, und welche höchste Temperatur in Kelvin erreicht der Schrank?', r'\(\Delta T = 120\;\text{K}\), \(T = 353\;\text{K}\)',
    r'<p><strong>Ansatz:</strong> wieder Endwert minus Anfangswert, nun von \(-40\;°\text{C}\) auf \(80\;°\text{C}\).</p>\[ \Delta T = 80\;°\text{C} - (-40\;°\text{C}) = 120\;\text{K} \]<p>Die höchste Temperatur ist ein einzelner Wert, keine Differenz. Sie wird umgerechnet:</p>\[ 80 + 273.15 = 353.15 \]<p>Das sind rund \(353\;\text{K}\).</p>',
    '((programm(9) - programm(4))*K, kelvin(programm(9)))', werte=dict(DT='120*K', T='kelvin(80)')),
  w(r'Jemand schreibt ins Protokoll: «Erwärmt um 120 °C, das sind 393 K.» Was ist falsch?', ('Es müsste heissen: um \\(120\\;\\text{K}\\).', 'Es müsste heissen: um \\(-153\\;\\text{K}\\).', 'Nichts, das stimmt.'), 'Es müsste heissen: um \\(120\\;\\text{K}\\).',
    r'<p>Hier wurde zu einer Differenz \(273.15\) dazugezählt. Diese Verschiebung steckt in beiden Temperaturen und fällt beim Subtrahieren weg. Umgerechnet werden nur einzelne Temperaturen.</p>', "('Es müsste heissen: um \\\\(120\\\\;\\\\text{K}\\\\).' if abs((kelvin(80) - kelvin(-40)).v - 120) < 1e-6 else '')"),
 ]),

 dict(id='ck5', abschnitt='C', kompetenz='5.1-2, 5.1-3', stufe='kern', titel='Zwei Stufen am Heissluftgebläse', lernen='teilchen',
  auftrag=r'Ein Heissluftgebläse liefert auf Stufe 1 Luft von \(250\;°\text{C}\) und auf Stufe 2 Luft von \(500\;°\text{C}\). In der Werbung steht: «Stufe 2: doppelt so heiss!» Die Luft verhält sich wie ein ideales Gas.', teile=[
  w(r'Ist die Temperatur auf Stufe 2 im physikalischen Sinn doppelt so hoch?', ('ja', 'nein'), 'nein',
    r'<p>Doppelt so gross ist nur die Zahl auf der Celsius-Skala, und deren Nullpunkt ist willkürlich gewählt. Für ein Verhältnis braucht es eine Skala, die beim absoluten Nullpunkt beginnt, also Kelvin.</p>', "'ja' if abs(faktor(250, 500) - 2) < 0.01 else 'nein'"),
  t(r'Um welchen Faktor ist die mittlere Bewegungsenergie der Luftteilchen auf Stufe 2 wirklich grösser?', r'\(1.48\)',
    r'<p><strong>Ansatz:</strong> Die mittlere Bewegungsenergie ist proportional zur Temperatur in Kelvin. Zuerst umrechnen:</p>\[ 250 + 273.15 = 523.15 \]\[ 500 + 273.15 = 773.15 \]<p>Das sind \(T_1 = 523.15\;\text{K}\) und \(T_2 = 773.15\;\text{K}\).</p>\[ \frac{T_2}{T_1} = \frac{773.15\;\text{K}}{523.15\;\text{K}} \approx 1.48 \]<p>Die Teilchen haben im Mittel knapp eineinhalbmal so viel Bewegungsenergie, nicht doppelt so viel.</p>',
    'faktor(250, 500)', werte=dict(T_1='523.15*K', T_2='773.15*K')),
 ]),

 dict(id='ck6', abschnitt='C', kompetenz='5.1-2', stufe='kern', titel='Celsius oder Kelvin?', lernen='skalen',
  auftrag=r'Im Kühlschrank sind es \(5\;°\text{C}\), in der Küche \(23\;°\text{C}\). Überlege bei jeder Frage, welche Skala du brauchst.', beleg='Siedepunkt von Helium: Wikipedia, Helium, 31.12.2026', teile=[
  w(r'Um wie viel ist es in der Küche wärmer als im Kühlschrank? Musst du dafür zuerst in Kelvin umrechnen?', ('ja, beide Werte', 'ja, nur den höheren Wert', 'nein'), 'nein',
    r'<p>Eine Differenz ist auf beiden Skalen gleich gross: \(23\;°\text{C} - 5\;°\text{C} = 18\;\text{K}\). Der verschobene Nullpunkt fällt beim Subtrahieren weg.</p>', "'nein' if abs((kelvin(23) - kelvin(5)).v - (23 - 5)) < 1e-6 else 'ja, beide Werte'"),
  w(r'Eine verschlossene, leere Flasche kommt aus dem Kühlschrank in die Küche. Um welchen Faktor nimmt die mittlere Bewegungsenergie der Luftteilchen darin zu? Musst du dafür zuerst in Kelvin umrechnen?', ('ja, beide Werte', 'ja, nur den höheren Wert', 'nein'), 'ja, beide Werte',
    r'<p>Für ein Verhältnis muss die Skala beim absoluten Nullpunkt beginnen. In Kelvin nimmt die Bewegungsenergie um rund \(6\;\%\) zu. Wer \(23\) durch \(5\) teilt, erhält einen viel zu grossen Faktor. Auch die Gasgesetze gelten nur mit Temperaturen in Kelvin.</p>', "'nein' if abs(faktor(5, 23) - 23/5) < 0.01 else 'ja, beide Werte'"),
  w(r'Eine Tafel am Badesee zeigt die Wassertemperatur. Ein Tieftemperaturlabor gibt an, wie kalt sein flüssiges Helium ist. Welche Einheiten sind dafür üblich?', ('beide Male Grad Celsius', 'am See Grad Celsius, im Labor Kelvin', 'am See Kelvin, im Labor Grad Celsius'), 'am See Grad Celsius, im Labor Kelvin',
    r'<p>Im Alltag sind Werte in °C vertraut, und \(0\;°\text{C}\) zeigt, wann Wasser gefriert. Nahe beim absoluten Nullpunkt ist Kelvin praktischer: Die Zahl sagt direkt, wie weit es noch bis dorthin ist, bei flüssigem Helium rund \(4\;\text{K}\).</p>', "'am See Grad Celsius, im Labor Kelvin' if abs(celsius(4).v - 4) < 0.02 else ''"),
 ]),

 # ── C Vertiefung ──
 dict(id='cv1', abschnitt='C', kompetenz='5.1-2', stufe='vertiefung', titel='Zwei Messpunkte und eine lange Gerade', lernen='nullpunkt', figur=f_gasvolumen(),
  auftrag=r'Eine Gasmenge ist in einem Zylinder mit leicht beweglichem Kolben eingeschlossen, der Druck bleibt immer gleich. Bei \(10\;°\text{C}\) misst man ein Volumen von \(52.0\;\text{ml}\), bei \(70\;°\text{C}\) eines von \(63.0\;\text{ml}\). Das Volumen nimmt mit der Temperatur gleichmässig zu.', teile=[
  t(r'Bei welcher Temperatur wäre das Volumen null, wenn sich das Gas immer gleich weiter verhielte?', r'\(-274\) °C',
    r'<p><strong>Ansatz:</strong> Zuerst bestimmt man, um wie viel das Volumen je Kelvin zunimmt.</p>\[ \frac{\Delta V}{\Delta T} = \frac{63.0\;\text{ml} - 52.0\;\text{ml}}{60\;\text{K}} \]\[ \frac{\Delta V}{\Delta T} \approx 0.1833\;\text{ml}/\text{K} \]<p>Von \(10\;°\text{C}\) aus muss das Volumen um \(52.0\;\text{ml}\) sinken:</p>\[ \frac{52.0\;\text{ml}}{0.1833\;\text{ml}/\text{K}} \approx 284\;\text{K} \]<p>Der gesuchte Wert liegt so weit unter \(10\;°\text{C}\):</p>\[ 10 - 284 = -274 \]<p>Rund \(-274\) °C liegen knapp neben dem absoluten Nullpunkt bei \(-273.15\;°\text{C}\). Die Messwerte sind nur auf \(0.1\;\text{ml}\) genau, mehr ist nicht zu erwarten.</p>',
    'volumen_null(10, 52.0, 70, 63.0).v - 273.15', werte=dict(DV='(63.0 - 52.0)*ml', DT='60*K'), figur_loesung=f_verlaengert()),
  t(r'Eine zweite Menge desselben Gases ist genau halb so gross. Welches Volumen hat sie bei \(10\;°\text{C}\) und bei \(70\;°\text{C}\), und bei welcher Temperatur wäre es null?', r'\(26.0\;\text{ml}\), \(31.5\;\text{ml}\); wieder bei \(-274\) °C',
    r'<p><strong>Ansatz:</strong> Halb so viel Gas hat bei gleichem Druck und gleicher Temperatur das halbe Volumen.</p>\[ \frac{52.0\;\text{ml}}{2} = 26.0\;\text{ml} \]\[ \frac{63.0\;\text{ml}}{2} = 31.5\;\text{ml} \]<p>Auch die Zunahme je Kelvin ist nur halb so gross:</p>\[ \frac{31.5\;\text{ml} - 26.0\;\text{ml}}{60\;\text{K}} \approx 0.09167\;\text{ml}/\text{K} \]\[ \frac{26.0\;\text{ml}}{0.09167\;\text{ml}/\text{K}} \approx 284\;\text{K} \]<p>Das ist derselbe Abstand wie bei a, die beiden Geraden treffen sich auf der Achse. Dieser Punkt hängt also nicht von der Gasmenge ab. Darum eignet er sich als Nullpunkt einer Skala: Dort beginnt die Kelvin-Skala.</p>',
    '(0.5*(52.0*ml), 0.5*(63.0*ml), volumen_null(10, 26.0, 70, 31.5).v - 273.15)', figur_loesung=f_verlaengert(True)),
 ]),

 dict(id='cv2', abschnitt='C', kompetenz='5.1-3', stufe='vertiefung', titel='Messgerät mit zwei Einheiten', lernen='skalen', figur=f_protokoll(),
  auftrag=r'Ein Messgerät hat die Temperatur in einem Büro aufgezeichnet. Zwischendurch hat jemand die Einheit umgestellt.', teile=[
  t(r'Zwei Werte stehen in Kelvin da. Rechne sie in °C um. Zu welcher Uhrzeit war es am wärmsten?', r'\(22.45\;°\text{C}\), \(22.95\;°\text{C}\); am wärmsten um 16:00',
    r'<p><strong>Ansatz:</strong> \(\vartheta = T - 273.15\)</p>\[ 295.6 - 273.15 = 22.45 \]\[ 296.1 - 273.15 = 22.95 \]<p>Alle Werte in °C der Reihe nach: 21.6, 22.1, 22.45, 22.95 und 23.4. Die grösste Zahl im Protokoll steht bei 14:00, am wärmsten war es aber um 16:00.</p>',
    "(logger()[2], logger()[3], max(range(5), key=lambda i: logger()[i].v) == 4)", werte=dict(vartheta='22.45', T='295.6'), genau=True),
  t(r'Wie hoch war die mittlere Temperatur der fünf Messungen in °C?', r'\(22.5\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> alle Werte in dieselbe Einheit bringen, zusammenzählen und durch die Anzahl teilen.</p>\[ 21.6 + 22.1 + 22.45 = 66.15 \]\[ 66.15 + 22.95 + 23.4 = 112.5 \]\[ \frac{112.5}{5} = 22.5 \]<p>Im Mittel waren es \(22.5\;°\text{C}\). Rechnet man mit den Zahlen aus dem Protokoll, kommt rund \(132\) heraus, für ein Büro unmöglich.</p>', 'sum(x.v for x in logger())/len(logger())*K', platz=45),
 ]),

 dict(id='cv3', abschnitt='C', kompetenz='5.1-2, 5.1-3', stufe='vertiefung', titel='Stickstoff in der Messzelle', lernen='teilchen',
  auftrag=r'Eine dichte Messzelle ist mit Stickstoff gefüllt und hat \(12\;°\text{C}\). Stickstoff verhält sich hier wie ein ideales Gas.', teile=[
  t(r'Man heizt die Zelle auf. Bei welcher Temperatur in °C ist die mittlere Bewegungsenergie der Teilchen \(1.6\)-mal so gross wie bei \(12\;°\text{C}\)?', r'\(183\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Die mittlere Bewegungsenergie ist proportional zur Temperatur in Kelvin, also wird auch diese \(1.6\)-mal so gross.</p>\[ T_2 = 1.6 \cdot T_1 \]\[ T_1 = 12\;°\text{C} = 285.15\;\text{K} \]\[ T_2 = 1.6 \cdot 285.15\;\text{K} = 456.24\;\text{K} \]<p>In °C umrechnen:</p>\[ 456.24 - 273.15 = 183.09 \]<p>Das sind rund \(183\;°\text{C}\). Wer die Zahl \(12\) mit \(1.6\) malnimmt, kommt nur auf rund \(19\;°\text{C}\), da ist das Gas kaum wärmer.</p>', 'gerundet(rueckweg(12, 1.6))', werte=dict(T_1='grad_c(12)', T_2='456.24*K')),
  t(r'Nun kühlt man die Zelle ab, bis die mittlere Bewegungsenergie noch \(80\;\%\) des Werts bei \(12\;°\text{C}\) beträgt. Wie kalt ist es dann in °C?', r'\(-45\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> gleicher Weg mit dem Faktor \(0.80\).</p>\[ T_2 = 0.80 \cdot T_1 \]\[ T_2 = 0.80 \cdot 285.15\;\text{K} = 228.12\;\text{K} \]\[ 228.12 - 273.15 = -45.03 \]<p>Das sind rund \(-45\;°\text{C}\). Schon \(20\;\%\) weniger Bewegungsenergie bedeuten also eine grosse Abkühlung, um \(57\;\text{K}\).</p>', 'gerundet(rueckweg(12, 0.80))', werte=dict(T_1='grad_c(12)', T_2='228.12*K')),
 ]),

 # ══ Anwendungen ═════════════════════════════════════════════════════════════════════════════════
 dict(id='w1', abschnitt='', kompetenz='5.1-1, 5.1-3', stufe='anwendung', niveau='einfach', titel='Kühlmittel im Auto', lernen='zustand', figur=f_kanister(),
  auftrag=r'Auf einem Kanister steht, in welchem Bereich das Kühlmittel flüssig ist. An einem Wintermorgen steht das Auto bei \(-24\;°\text{C}\) draussen. Im Betrieb wird das Kühlmittel \(92\;°\text{C}\) warm.', teile=[
  w(r'In welchem Zustand ist das Kühlmittel am Morgen und im Betrieb?', ('beide Male flüssig', 'am Morgen fest, im Betrieb flüssig', 'am Morgen flüssig, im Betrieb gasförmig'), 'beide Male flüssig',
    r'<p>Flüssig ist ein Stoff zwischen seinem Schmelz- und seinem Siedepunkt. \(-24\;°\text{C}\) ist wärmer als \(-35\;°\text{C}\), und \(92\;°\text{C}\) ist kälter als \(108\;°\text{C}\). Beide Temperaturen liegen im Bereich auf dem Kanister. Reines Wasser wäre am Morgen gefroren.</p>', "'beide Male flüssig' if zustand(-24, -35, 108) == zustand(92, -35, 108) == 'flüssig' else ''"),
  t(r'Wie viele Kelvin fehlen am Morgen noch bis zum Erstarren, und wie viele im Betrieb bis zum Sieden?', r'am Morgen \(11\;\text{K}\), im Betrieb \(16\;\text{K}\)',
    r'<p><strong>Ansatz:</strong> Gesucht sind zwei Abstände, also höhere minus tiefere Temperatur. Umrechnen muss man nicht.</p><p>Am Morgen, bis zur unteren Grenze:</p>\[ -24\;°\text{C} - (-35\;°\text{C}) = 11\;\text{K} \]<p>Im Betrieb, bis zur oberen Grenze:</p>\[ 108\;°\text{C} - 92\;°\text{C} = 16\;\text{K} \]<p>Am Morgen ist die Reserve kleiner.</p>', '(kelvin(-24) - kelvin(-35), kelvin(108) - kelvin(92))'),
 ]),

 dict(id='w2', abschnitt='', kompetenz='5.1-3, 5.1-1', stufe='anwendung', niveau='mittel', titel='Seen auf dem Mond Titan', lernen='zustand', figur=f_titan(),
  auftrag=r'Titan, ein Mond des Saturns, hat Seen und eine dichte Lufthülle. Eine Sonde misst am Boden rund \(94\;\text{K}\). Methan schmilzt bei \(-182\;°\text{C}\) und siedet bei \(-162\;°\text{C}\), Stickstoff schmilzt bei \(-210\;°\text{C}\) und siedet bei \(-196\;°\text{C}\). Rechne mit diesen Werten, obwohl der Luftdruck auf Titan etwas höher ist als auf der Erde.', beleg='Temperatur auf Titan, Schmelz- und Siedepunkte: Richtwerte', teile=[
  t(r'Wie kalt ist es dort in Grad Celsius?', r'\(-179\;°\text{C}\)', r'<p><strong>Ansatz:</strong> \(\vartheta = T - 273.15\) mit \(T\) in K und \(\vartheta\) in °C.</p>\[ \vartheta = 94 - 273.15 = -179.15 \]<p>Das sind rund \(-179\;°\text{C}\).</p>', 'gerundet(celsius(94))', werte=dict(T='94', vartheta='-179.15')),
  w(r'Welcher Stoff kann dort einen See bilden?', ('Wasser', 'Stickstoff', 'Methan'), 'Methan',
    r'<p>Für einen See muss der Stoff bei \(-179\;°\text{C}\) flüssig sein.</p><ul><li><strong>Methan:</strong> \(-179\;°\text{C}\) liegt zwischen \(-182\;°\text{C}\) und \(-162\;°\text{C}\), es ist flüssig.</li><li><strong>Stickstoff:</strong> \(-179\;°\text{C}\) liegt über dem Siedepunkt \(-196\;°\text{C}\), er ist gasförmig und bildet den grössten Teil der Lufthülle.</li><li><strong>Wasser:</strong> Es ist weit unter \(0\;°\text{C}\) und damit fest.</li></ul>',
    "[n for n, f, v in (('Wasser', 0, 100), ('Stickstoff', -210, -196), ('Methan', -182, -162)) if zustand(94 - 273.15, f, v) == 'flüssig'][0]"),
 ]),

 dict(id='w3', abschnitt='', kompetenz='5.1-1, 5.1-3', stufe='anwendung', niveau='mittel', titel='Luft in ihre Gase zerlegen', lernen='zustand', figur=f_luft(),
  auftrag=r'Sauerstoff lässt sich aus Luft gewinnen: Man kühlt sie stark ab und trennt die Gase nach ihren Siedepunkten. Betrachte jedes Gas für sich allein bei Normaldruck.', beleg='Schmelz- und Siedepunkte: Richtwerte', teile=[
  w(r'Die Luft hatte \(20\;°\text{C}\) und wird auf \(86\;\text{K}\) abgekühlt. Welche der drei Gase sind dann flüssig?', ('nur Sauerstoff', 'Argon und Sauerstoff', 'alle drei'), 'Argon und Sauerstoff',
    r'<p><strong>Ansatz:</strong> Das Diagramm ist in °C beschriftet, also zuerst umrechnen:</p>\[ 86 - 273.15 = -187.15 \]<p>Bei rund \(-187\;°\text{C}\) geht man senkrecht durch die Streifen: Sauerstoff und Argon sind flüssig, Argon nur in dem schmalen Bereich von \(-189\;°\text{C}\) bis \(-186\;°\text{C}\). Stickstoff siedet schon bei \(-196\;°\text{C}\) und ist darum noch gasförmig.</p>', 'fluessige(86 - 273.15)', figur_loesung=f_luft([(-187.15, ROT)])),
  w(r'Man kühlt weiter auf \(-205\;°\text{C}\) und erwärmt danach langsam. Welches Gas verlässt den Behälter zuerst?', ('Stickstoff', 'Argon', 'Sauerstoff'), 'Stickstoff',
    r'<p>Gasförmig wird zuerst der Stoff mit dem tiefsten Siedepunkt. Das ist Stickstoff mit \(-196\;°\text{C}\), dann folgen Argon mit \(-186\;°\text{C}\) und Sauerstoff mit \(-183\;°\text{C}\). So reichert sich in der Flüssigkeit der Sauerstoff an.</p>', 'reihenfolge(-205)'),
  t(r'Auf welchen Bruchteil ist die mittlere Bewegungsenergie der Stickstoffteilchen bei \(86\;\text{K}\) gegenüber \(20\;°\text{C}\) gesunken? Stickstoff verhält sich dabei noch wie ein ideales Gas.', r'auf \(29\;\%\)',
    r'<p><strong>Ansatz:</strong> Die mittlere Bewegungsenergie ist proportional zur Temperatur in Kelvin. Die Anfangstemperatur ist</p>\[ T_1 = 20\;°\text{C} = 293.15\;\text{K} \]\[ \frac{T_2}{T_1} = \frac{86\;\text{K}}{293.15\;\text{K}} \approx 0.293 \]<p>Das sind \(29\;\%\). Auch bei dieser Kälte bewegen sich die Teilchen also noch.</p>', '(86*K)/kelvin(20)', werte=dict(T_1='grad_c(20)', T_2='86*K')),
 ]),

 # ══ Zusatz ══════════════════════════════════════════════════════════════════════════════════════
 dict(id='z1', abschnitt='', kompetenz='5.1-2, 5.1-3', stufe='zusatz', titel='Backofen mit fremder Skala', lernen='skalen', figur=f_ofen(),
  auftrag=r'In den USA zeigt ein Backofen die Temperatur in Grad Fahrenheit. Schmelzendes Eis hat 32 °F, siedendes Wasser 212 °F, dazwischen ist die Skala gleichmässig geteilt. Die Zahl in °F heisst hier \(F\), die Zahl in °C heisst \(\vartheta\).', beleg='Fixpunkte der Fahrenheit-Skala', probe=('vartheta', 'F'), teile=[
  t(r'Stelle eine Formel für \(F\) auf. Rechne damit die 350 °F auf der Anzeige in °C um.', r'\(F = 1.8 \cdot \vartheta + 32\), \(177\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Beide Skalen sind gleichmässig geteilt, der Zusammenhang ist eine Gerade. Von \(0\;°\text{C}\) bis \(100\;°\text{C}\) nimmt \(F\) um \(180\) zu, je Grad Celsius also um</p>\[ \frac{212 - 32}{100} = 1.8 \]<p>Bei \(0\;°\text{C}\) steht die Zahl \(32\):</p>\[ F = 1.8 \cdot \vartheta + 32 \]<p>Nach \(\vartheta\) umstellen und einsetzen:</p>\[ \vartheta = \frac{F - 32}{1.8} \]\[ \vartheta = \frac{350 - 32}{1.8} \approx 177 \]<p>Der Ofen ist rund \(177\;°\text{C}\) heiss.</p>',
    '(None, gerundet(grad_c((350 - 32)*100/(212 - 32))), abs(fahrenheit(530/3) - 350) < 1e-6)', werte=dict(vartheta='530/3', F='350')),
  t(r'Bei welcher Temperatur ist die Zahl in °F genau doppelt so gross wie die Zahl in °C?', r'\(160\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> \(F = 2 \cdot \vartheta\) in die Formel einsetzen.</p>\[ 2 \cdot \vartheta = 1.8 \cdot \vartheta + 32 \]\[ 0.2 \cdot \vartheta = 32 \]\[ \vartheta = \frac{32}{0.2} = 160 \]<p>Bei \(160\;°\text{C}\) zeigt der Ofen 320 °F. Probe: \(1.8 \cdot 160 + 32 = 320\).</p>', 'grad_c(doppelt())', werte=dict(vartheta='160', F='320')),
 ]),

 dict(id='z2', abschnitt='', kompetenz='5.1-2, 5.1-3', stufe='zusatz', titel='Die Skala der Klasse', lernen='skalen', figur=f_klassenskala(),
  auftrag=r'Eine Klasse erfindet für ihr Thermometer eine eigene Skala mit der Einheit °H. Ihre Fixpunkte: Im Tiefkühler bei \(-20\;°\text{C}\) sind es 0 °H, in heissem Wasser von \(60\;°\text{C}\) sind es 100 °H. Dazwischen ist die Skala gleichmässig geteilt.', teile=[
  t(r'Das Thermometer zeigt 35 °H. Wie viele °C sind das?', r'\(8.0\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Zuerst bestimmt man, wie gross ein Schritt der neuen Skala ist. \(100\) Schritte entsprechen</p>\[ 60\;°\text{C} - (-20\;°\text{C}) = 80\;\text{K} \]<p>Ein Schritt ist also</p>\[ \frac{80\;\text{K}}{100} = 0.80\;\text{K} \]<p>\(35\) Schritte über dem unteren Fixpunkt:</p>\[ 35 \cdot 0.80\;\text{K} = 28\;\text{K} \]\[ -20\;°\text{C} + 28\;\text{K} = 8.0\;°\text{C} \]', 'in_celsius(35)'),
  t(r'Welche Zahl hätte der absolute Nullpunkt auf dieser Skala?', r'\(-316\) °H',
    r'<p><strong>Ansatz:</strong> Abstand vom unteren Fixpunkt bis zum absoluten Nullpunkt, geteilt durch die Grösse eines Schritts.</p>\[ -20\;°\text{C} - (-273.15\;°\text{C}) = 253.15\;\text{K} \]\[ \frac{253.15\;\text{K}}{0.80\;\text{K}} \approx 316 \]<p>Der absolute Nullpunkt liegt \(316\) Schritte unter 0 °H, also bei \(-316\) °H. Auch diese Skala hat einen willkürlichen Nullpunkt, Verhältnisse ihrer Zahlen sagen nichts.</p>', 'in_klasse(0)'),
 ]),
]
