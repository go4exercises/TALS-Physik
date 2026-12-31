r"""Lernpfad 6.2 Elektrizität: nur die Aufgaben. Darstellung: scripts/build-lernpfade.py, Figuren: scripts/lernpfad_figuren.py und
scripts/lernpfad_bild.py, Nachrechnung: scripts/verify_lernpfade.py. Felder je Aufgabe und Teil: Kopf von lernpfad_p4_2.py.

Eigene Aufgaben: Nichts aus Lehrbüchern oder Sammlungen übernehmen (öffentliches Repo) und keine Zahlen aus Themenseite,
Leitprogramm, Präsentation oder Kompetenzmatrix wiederholen.

Schaltpläne: Im Auftrag stehen nur die gegebenen Werte, im Lösungsweg die gerechneten. Das Kraftgesetz zwischen Ladungen steht nicht im
Lehrplan und fehlt hier. Abschnitt E hat keine eigenen Rechenaufgaben; seine Zahlen stehen so auf der Themenseite.
Keine Aufgabe leitet zu Versuchen am Netz an.
"""
import math
import re

from lernpfad_bild import BLAU, LILA, ORANGE, ROT, fluss, schaltung
from lernpfad_einheiten import A, C, J, Q, V, W, h, m
from lernpfad_figuren import FEIN, FLAECHE, GRAU, TINTE, graph, kreis, linie, mass, pfeil, recht, spitze, svg, text, z

SKIZZE = False                                                    # keine Kräfteskizzen

SEITE = dict(
    datei='lernpfade/elektrizitaet.html', nr='6.2', titel='Elektrizität', matrix=['6.2'],
    vorwissen=r'Energie und Leistung \(E = P \cdot t\), Kreisfläche \(A = \frac{\pi \cdot d^2}{4}\), Formeln umstellen. Vorsätze: \(1\;\text{mA} = 10^{-3}\;\text{A}\), \(1\;\text{k}\Omega = 1000\;\Omega\), \(1\;\text{kWh} = 3.6\;\text{MJ}\).',
    praesentation='praesentationen/elektrizitaet.html', vorlink=('Lernpfad 4.3 Energie, Leistung', 'lernpfade/energie.html'),
    vorher='Zeichne zuerst einen Schaltplan und schreibe alle gegebenen Werte an.',
    skizzen=r'<strong>Schaltpläne:</strong> Im Lösungsweg steht unter jedem Widerstand, was gerechnet ist: Widerstand schwarz, Spannung blau, Stromstärke rot. Der rote Pfeil zeigt die technische Stromrichtung, vom Pluspol zum Minuspol.',
    rechnen=r'Elementarladung \(e = 1.602 \cdot 10^{-19}\;\text{C}\). Spezifischer Widerstand \(\rho\) in \(\Omega\cdot\text{mm}^2/\text{m}\) bei 20 °C: Kupfer \(0.017\), Aluminium \(0.028\), Eisen \(0.10\), Konstantan \(0.49\). Leitungen haben keinen Widerstand, Messgeräte beeinflussen nichts, und Lampen haben immer denselben Widerstand, wenn nichts anderes steht.',
    druck=r'\(e = 1.602 \cdot 10^{-19}\;\text{C}\); \(\rho\) in \(\Omega\cdot\text{mm}^2/\text{m}\): Kupfer \(0.017\), Aluminium \(0.028\), Eisen \(0.10\), Konstantan \(0.49\)',
)

# lernen: Folien der Präsentation. themenseite, werkzeuge, simulationen: Ziele aus der Kompetenzmatrix (kompetenzen_lg6.py).
T6 = 'themen/p6-2-elektrizitaet.html'
SZ = 'werkzeuge/schaltungen-zusammenfassen.html#aufgabe-'
ABSCHNITTE = [
    dict(id='A', titel='Ladung, Stromstärke, Spannung',
         kurz=r'Jede Ladung ist ein ganzzahliges Vielfaches der Elementarladung: \(Q = n \cdot e\). Die Stromstärke sagt, wie viel Ladung pro Zeit fliesst, \(I = \frac{Q}{t}\). Die Spannung sagt, wie viel Energie pro Ladung umgesetzt wird, \(U = \frac{W}{Q}\). In dieser Definition heisst die umgesetzte Energie \(W\), bei Geräten und auf der Stromrechnung \(E\).',
         lernen=[2, 3, 4], themenseite=[T6 + '#definition'],
         werkzeuge=['werkzeuge/formeln-umstellen.html#aufgabe-einsetzen'], simulationen=['simulationen/ladungen-trennen-3d.html']),
    dict(id='B', titel='Widerstand',
         kurz=r'Der Widerstand ist \(R = \frac{U}{I}\). Bleibt er bei jeder Spannung gleich, gilt das ohmsche Gesetz. Der Widerstand eines Leiters hängt von Material, Länge und Querschnitt ab: \(R = \rho \cdot \frac{l}{A}\).',
         lernen=[7, 9], themenseite=[T6 + '#ohm', T6 + '#leiter', ('Kennlinien', T6 + '#kennlinien')],
         werkzeuge=['werkzeuge/formeln-umstellen.html#aufgabe-einsetzen'], simulationen=['simulationen/strom-3d.html#leiter']),
    dict(id='C', titel='Schaltungen',
         kurz=r'In Reihe fliesst überall derselbe Strom, die Spannungen addieren sich (Maschenregel). Parallel liegt überall dieselbe Spannung, die Ströme addieren sich (Knotenregel). Eine gemischte Schaltung fasst du Schritt für Schritt zusammen.',
         lernen=[8, 12, 13, 14], themenseite=[T6 + '#reihe', T6 + '#parallel', T6 + '#gemischt', ('Messgeräte anschliessen', T6 + '#messen')],
         werkzeuge=[SZ + 'messen', SZ + 'formel', SZ + 'tabelle'], simulationen=['simulationen/virtuelles-elektrolabor.html']),
    dict(id='D', titel='Energie und Leistung',
         kurz=r'Elektrische Leistung ist \(P = U \cdot I\), an einem Widerstand auch \(P = R \cdot I^2 = \frac{U^2}{R}\). Die Energie ist \(E = P \cdot t\), auf der Stromrechnung in Kilowattstunden.',
         lernen=[17, 18], themenseite=[T6 + '#leistung', ('Leistung in Schaltungen', T6 + '#leistung-schaltung'), ('Verluste in Leitungen', T6 + '#leitungsverluste')],
         werkzeuge=['werkzeuge/formeln-umstellen.html#aufgabe-einsetzen'], simulationen=['simulationen/strom-3d.html#hoehe']),
    dict(id='E', titel='Gefahren und Schutz',
         kurz=r'Gefährlich ist der Strom durch den Körper. Wie schlimm er wirkt, hängt von der Stromstärke, der Dauer und dem Weg ab. Schutzleiter, FI, Leitungsschutzschalter und Schutzisolation schützen vor verschiedenen Fehlern.',
         lernen=[20, 21], themenseite=[T6 + '#gefahren', ('FI-Schutzschalter', T6 + '#gefahr-fi')],
         werkzeuge=[], simulationen=['simulationen/strom-3d.html#schutz', 'simulationen/gefahren-und-schutz-3d.html']),
]

KOMPETENZEN = {'6.2-1': 'Elektrische Ladung', '6.2-2': 'Spannung, Stromstärke, Energie, Leistung', '6.2-3': 'Widerstand eines Leiters',
               '6.2-4': 'Schaltungen berechnen', '6.2-5': 'Gefahren und Schutzmassnahmen'}

# Foliennummer der Präsentation Elektrizität
LERNEN = {'ladung': 2, 'strom': 3, 'spannung': 4, 'ohm': 7, 'messen': 8, 'leiter': 9, 'kabel': 11, 'reihe': 12, 'parallel': 13, 'gemischt': 14,
          'leistung': 17, 'lampen': 18, 'heizung': 19, 'koerper': 20, 'schutz': 21}

_W = lambda name, wort: f'<a href="https://de.wikipedia.org/wiki/{name}" target="_blank" rel="noopener">{wort}</a>'
QUELLE = ('Spezifische Widerstände und die Angaben zu Körperströmen und Schutzeinrichtungen: <a href="../themen/p6-2-elektrizitaet.html#leiter">Themenseite Elektrizität</a>. '
          'Dichten aus der deutschen Wikipedia, gelesen am 31.12.2026: ' + _W('Kupfer', 'Kupfer') + ' 8.96 g/cm³ und ' + _W('Aluminium', 'Aluminium') + ' 2.70 g/cm³ (gerundet), beide bei 20 °C. '
          'Alle übrigen Daten, auch Strompreise und Geräteleistungen, sind frei gewählt.')

# (Abschnitt, Stufe): (Aufgaben, Teilaufgaben); im Kern Mindestwerte
UMFANG = {('A', 'kern'): (6, 16), ('A', 'vertiefung'): (1, 2), ('B', 'kern'): (6, 17), ('B', 'vertiefung'): (2, 5), ('C', 'kern'): (7, 21), ('C', 'vertiefung'): (3, 7),
          ('D', 'kern'): (5, 14), ('D', 'vertiefung'): (2, 4), ('E', 'kern'): (4, 12), ('', 'anwendung'): (6, 15), ('', 'zusatz'): (4, 8)}

# Minuten je Teilaufgabe (Annahme, nicht erprobt); Teile zum Antippen zählen WAHL_MINUTEN
MINUTEN = dict(kern=3, vertiefung=6, anwendung=7, zusatz=10)
WAHL_MINUTEN = 1


def t(text, resultat, loesung, pruefung, **mehr):
    return dict(text=text, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


def w(text, wahl, resultat, loesung, pruefung, **mehr):
    """Teil zum Antippen: wahl sind die Antworten, resultat ist die richtige; pruefung rechnet sie aus."""
    return dict(text=text, wahl=wahl, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


RF = ('Richtig', 'Falsch')
JN = ('Ja', 'Nein')
GROSS = ('grösser', 'gleich gross', 'kleiner')
FAKTOR = ('ein Viertel', 'halb so gross', 'gleich gross', 'doppelt so gross', 'viermal so gross')
HELL = ('heller', 'gleich hell', 'dunkler')
ORT = ('vor R₁', 'zwischen R₁ und R₂', 'nach R₂', 'überall gleich gross')
GROESSEN = ('Ladung', 'Stromstärke', 'Spannung', 'Energie', 'Leistung')
SCHALTUNGEN = ('Schaltung 1', 'Schaltung 2', 'Schaltung 3', 'Schaltung 4')
WIRKUNG = ('keine Reaktion', 'spürbar, meist harmlos', 'Muskeln verkrampfen, Atemnot', 'Herzkammerflimmern möglich')
SCHUTZ = ('Leitungsschutzschalter', 'FI-Schutzschalter', 'Schutzleiter', 'Schutzisolation')


# ── Rechenhilfen für pruefung: rechnen auf einem anderen Weg als der Lösungsweg ───────────────────
E0 = 1.602e-19 * C                                                # Elementarladung; sie und die Werte unten stehen im Kopf der Seite
OHM = V / A
CU, AL, FE, KONST = (x * OHM * (m / 1000) ** 2 / m for x in (0.017, 0.028, 0.10, 0.49))


def geladene(protonen, elektronen):
    """Zahl der geladenen Teilchen."""
    return protonen + elektronen


def ganzzahlig(q):
    return abs(q.v / E0.v - round(q.v / E0.v)) < 1e-3


def partner(q):
    """Ladung des zweiten Körpers, wenn beide vorher zusammen neutral waren."""
    return f'{-q.v * 1e9:+.1f} nC'.replace('-', '−')


def wanderung(q1):
    """Beweglich sind nur die Elektronen: Zum negativen Körper sind welche hinzugekommen."""
    return 'Elektronen vom Papier zum Mäppchen' if q1.v < 0 else 'Elektronen vom Mäppchen zum Papier'


def kraft(q1, q2):
    return 'Sie ziehen sich an' if q1.v * q2.v < 0 else 'Sie stossen sich ab' if q1.v * q2.v > 0 else 'Keine Kraft'


def groesse(q):
    """Name der Grösse zu einer Einheit, über die Dimension bestimmt."""
    return {C.d: 'Ladung', A.d: 'Stromstärke', V.d: 'Spannung', J.d: 'Energie', W.d: 'Leistung'}[q.d]


def zellen(*richtung):
    return sum(1.2 * r for r in richtung) * V


def draht(rho, l, a):
    """Widerstand aus 1000 gleichen Stücken in Reihe."""
    r = 0 * OHM
    for _ in range(1000):
        r = r + rho * (l / 1000) / a
    return r


def rund(d):
    return math.pi * (d / 2) ** 2


def faktor_draht(laenge=1, durchmesser=1, rho=1):
    x = rho * laenge / durchmesser ** 2
    return {0.25: FAKTOR[0], 0.5: FAKTOR[1], 1: FAKTOR[2], 2: FAKTOR[3], 4: FAKTOR[4]}[round(x, 9)]


def par(*r):
    """Parallel: Leitwerte addieren."""
    leit = 1 / r[0]
    for x in r[1:]:
        leit = leit + 1 / x
    return 1 / leit


KENN = {'A': [(0, 0), (500, 6)], 'B': [(10 * i, 6 * i / 100 + 20 * (i / 100) ** 2) for i in range(51)]}          # Spannung in V über Stromstärke in mA


def strom_bei(name, u):
    p = KENN[name]
    for (i1, u1), (i2, u2) in zip(p, p[1:]):
        if u1 <= u <= u2 and u2 > u1:
            return i1 + (u - u1) / (u2 - u1) * (i2 - i1)


def spannung_bei(name, i):
    p = KENN[name]
    for (i1, u1), (i2, u2) in zip(p, p[1:]):
        if i1 <= i <= i2:
            return u1 + (i - i1) / (i2 - i1) * (u2 - u1)


def widerstand_bei(name, i):
    return spannung_bei(name, i) / (i / 1000) * OHM


def krumm():
    """Das Bauteil, bei dem U und I nicht proportional sind."""
    return next('nur Bauteil ' + n for n in KENN if abs(spannung_bei(n, 100) / 100 - spannung_bei(n, 300) / 300) > 1e-9)


def am_meisten(u):
    return 'Bauteil ' + max(KENN, key=lambda n: strom_bei(n, u) or 0)


MESSBILD = [['reihe', ('V', '', None), ('L', '', 15)], ['reihe', ('A', '', 0), ('L', '', 15)],
            ['parallel', ('L', '', 15), ('A', '', 0.001)], ['parallel', ('L', '', 15), ('V', '', None)]]


def messbild(was):
    """Strom misst man in Reihe, Spannung parallel. Vertauscht: kein Strom oder ein Kurzschluss."""
    for nr, baum in enumerate(MESSBILD, 1):
        geraet = next(x[0] for x in baum[1:] if x[0] in 'AV')
        if {('reihe', 'A'): 'Strom', ('parallel', 'V'): 'Spannung', ('reihe', 'V'): 'dunkel', ('parallel', 'A'): 'Kurzschluss'}[baum[0], geraet] == was:
            return f'Schaltung {nr}'


def lampen(zu):
    """Drei gleiche Lampen (je 1), Schalter vor der dritten: Ströme (gesamt, L1, L2) bei der Spannung 1."""
    paar = 0.5 if zu else 1
    i = 1 / (1 + paar)
    return i, i, i * paar


def heller(nr):
    a, b = lampen(False)[nr], lampen(True)[nr]
    return HELL[0] if b > a * 1.001 else HELL[2] if b < a * 0.999 else HELL[1]


DREI = {'Schaltung 1': 3, 'Schaltung 2': 1.5, 'Schaltung 3': 2 / 3, 'Schaltung 4': 1 / 3}      # Vielfaches eines Widerstands


def drei(r_ges, r):
    return next(n for n, x in DREI.items() if abs(x * r.v - r_ges.v) < 1e-6)


def strom_am_groessten(r1, r2, u):
    """Stromstärke an drei Stellen der Reihenschaltung, jede aus einer anderen Spannung gerechnet."""
    i = [(u / (r1 + r2)).v, (u * (r1 / (r1 + r2)) / r1).v, (u * (r2 / (r1 + r2)) / r2).v]
    return ORT[3] if max(i) - min(i) < 1e-12 else ORT[i.index(max(i))]


def summe_waerme(*stufen):
    """Energie aus Leistung und Dauer jeder Phase, in Schritten von einer Minute."""
    e = 0 * J
    for p, minuten in stufen:
        for _ in range(minuten):
            e = e + p * h / 60
    return e


def wirkung(milliampere):
    return WIRKUNG[sum(milliampere >= x for x in (0.5, 10, 40))]


def schutz(i_l, i_n, i_nenn, gehaeuse=''):
    """Welche Einrichtung greift: Überlast vor Fehlerstrom; ohne beides kommt es auf das Gehäuse an."""
    if gehaeuse:
        return {'leitend verbunden': SCHUTZ[2], 'doppelt isoliert': SCHUTZ[3]}[gehaeuse]
    return SCHUTZ[0] if i_l > i_nenn and abs(i_l - i_n) < 0.030 else SCHUTZ[1]


def fi(i_l, i_n):
    return 'Ja' if abs(i_l.v - i_n.v) >= 0.030 else 'Nein'


def zuerst(strom_fliesst, atmet):
    if strom_fliesst:
        return 'Strom abschalten'
    return 'Ärztlich untersuchen lassen' if atmet else 'Notruf 144 und Herzdruckmassage'


def teilerstrom(p):
    """Beide Widerstände R in Reihe mit 6.0 Ω an 12 V, an denen die Leistung p entsteht: Halbierungssuche links und rechts vom Maximum."""
    f = lambda r: r * (12 / (r + 6.0)) ** 2
    aus = []
    for a, b in ((0, 6.0), (1000, 6.0)):
        for _ in range(80):
            x = (a + b) / 2
            a, b = (x, b) if f(x) < p.v else (a, x)
        aus.append(a * OHM)
    return tuple(aus)


def hoechstens():
    return max((r / 1000 * (12 / (r / 1000 + 6.0)) ** 2, r / 1000) for r in range(1, 50000))


def paar_aus(reihe, parallel):
    """Zwei ganze Widerstände in Ω mit dieser Summe und diesem Ersatzwiderstand, None wenn es keine gibt."""
    r = round(reihe.v * 10)
    for a in range(1, r // 2 + 1):
        if abs(a * (r - a) / r / 10 - parallel.v) < 1e-9:
            return a / 10 * OHM, (r - a) / 10 * OHM


HILFEN = dict(e0=E0, cu=CU, al=AL, fe=FE, konst=KONST, geladene=geladene, ganzzahlig=ganzzahlig, partner=partner, wanderung=wanderung, kraft=kraft,
              groesse=groesse, zellen=zellen, draht=draht, rund=rund, faktor_draht=faktor_draht, par=par, widerstand_bei=widerstand_bei, krumm=krumm, am_meisten=am_meisten,
              messbild=messbild, lampen=lampen, heller=heller, drei=drei, strom_am_groessten=strom_am_groessten, summe_waerme=summe_waerme, wirkung=wirkung, schutz=schutz, fi=fi, zuerst=zuerst,
              teilerstrom=teilerstrom, hoechstens=hoechstens, paar_aus=paar_aus, vielfach=lambda x: FAKTOR[[0.25, 0.5, 1, 2, 4].index(round(Q.von(x).v, 6))],
              ja=lambda x: 'Ja' if x else 'Nein')


# ── Ausgangsfiguren ───────────────────────────────────────────────────────────────────────────────
def knapp(f, weg=17):
    """Schaltung ohne Namen über den Bauteilen: den leeren Streifen oben abschneiden."""
    x0, y0, b, h_ = map(float, re.search(r'viewBox="([^"]+)"', f).group(1).split())
    return re.sub(r'viewBox="[^"]+"', f'viewBox="{z(x0)} {z(y0 + weg)} {z(b)} {z(h_ - weg)}"', f, count=1)


def mit_titel(f, titel):
    """Setzt einen Titel links über eine Schaltung ohne Namen."""
    f = knapp(f)
    x0, y0, b, h_ = map(float, re.search(r'viewBox="([^"]+)"', f).group(1).split())
    f = re.sub(r'viewBox="[^"]+"', f'viewBox="{z(x0)} {z(y0 - 24)} {z(b)} {z(h_ + 24)}"', f, count=1)
    return f.replace('</svg>', text(x0 + 4, y0 - 7, titel, 'start', gr=14, mehr=' font-weight="600"') + '</svg>')


def buendig(figuren):
    """Je zwei Bilder gleich hoch, der Zusatz unten: So stehen die Titel nebeneinander auf einer Höhe."""
    hoehe = [float(re.search(r'viewBox="([^"]+)"', f).group(1).split()[3]) for f in figuren]
    return [re.sub(r'(viewBox="\S+ \S+ \S+) [^"]+"', lambda t: f'{t.group(1)} {z(max(hoehe[i // 2 * 2:i // 2 * 2 + 2]))}"', f, count=1) for i, f in enumerate(figuren)]


def schrift(f, neu, farbe=None):
    """Beschriftungen einer Figur ersetzen, etwa '6 V' durch '6.0 V'; farbe: {Beschriftung: Farbe}."""
    for a, b in neu.items():
        if f'>{a}<' not in f:
            raise ValueError(f'{a} steht nicht in der Figur')
        f = f.replace(f'>{a}<', f'>{b}<')
    for a, c in (farbe or {}).items():
        f = re.sub(r'fill="[^"]+"([^>]*>' + re.escape(a) + '<)', f'fill="{c}"' + r'\1', f)
    return f


def netz(f):
    """Quelle einer Schaltung als Wechselspannungsquelle: Kreis mit Welle, ohne Pole."""
    x, y = map(float, re.search(r'<text x="([^"]+)" y="([^"]+)"[^>]*>\+</text>', f).groups())
    x, y = x + 13, y + 6
    f = re.sub(r'<text [^>]*>[+−]</text>', '', f)
    return f.replace('</svg>', kreis(x, y, 16, '#fff', TINTE, 1.8) + f'<path d="M{z(x - 9)} {z(y)} q4.5 -9 9 0 t9 0" fill="none" stroke="{TINTE}" stroke-width="1.6"/></svg>')


def draehte(*punkte, farbe=TINTE, b=1.8, mehr=''):
    return ''.join(linie(*p, *q, farbe, b, mehr) for p, q in zip(punkte, punkte[1:]))


def f_mappe():
    s = recht(0, 0, 112, 78, '#f3f7fa', GRAU, 6) + linie(8, 0, 8, 78, GRAU, 1.2) + ''.join(kreis(4, y, 1.6, '#fff', GRAU, 1) for y in (14, 39, 64))
    s += recht(158, 3, 104, 72, '#fff', TINTE, 1) + ''.join(linie(168, y, 252, y, FEIN, 1.2) for y in (14, 60, 67))
    s += pfeil(118, 39, 32, 0, GRAU, 2.4)
    s += text(60, 44, '−2.4 nC', gr=15) + text(210, 42, '?', gr=16)
    return svg(s + text(56, 98, 'Mäppchen') + text(210, 98, 'Papier'), -6, -8, 270, 106, 'Ein Blatt Papier ist aus einem Klarsichtmäppchen gezogen. Das Mäppchen trägt minus 2.4 Nanocoulomb, die Ladung des Papiers ist gesucht.')


def f_zellen(*richtung):
    """Batteriefach mit Zellen zu 1.2 V, die Leitung führt aussen herum zum Motor."""
    s, b = '', 66
    for i, r in enumerate(richtung):
        x = i * b
        s += recht(x + (0 if r > 0 else 5), -13, b - 5, 26, FLAECHE, TINTE, 3) + recht(x + (b - 5 if r > 0 else 0), -5, 5, 10, GRAU, TINTE, 1, 1.2)
        s += text(x + (30 if r > 0 else 36), 5, '1.2 V', gr=13)
        s += text(x + (b - 12 if r > 0 else 12), 5, '+', gr=14) + text(x + (8 if r > 0 else b - 8), 5, '−', gr=14)
    ende, mitte = b * len(richtung), b * len(richtung) / 2
    s += linie(-3, -11, -3, 11, TINTE, 3) + linie(ende + 3, -11, ende + 3, 11, TINTE, 3)
    s += draehte((-3, 0), (-20, 0), (-20, 58), (mitte - 15, 58)) + draehte((ende + 3, 0), (ende + 20, 0), (ende + 20, 58), (mitte + 15, 58))
    s += kreis(mitte, 58, 15, '#fff', TINTE, 1.8) + text(mitte, 63, 'M', gr=14, mehr=' font-weight="600"')
    lage = ', '.join('richtig herum' if r > 0 else 'verkehrt herum' for r in richtung)
    return svg(s, -28, -24, ende + 28, 82, f'Vier Zellen zu 1.2 Volt hintereinander ({lage}), Leitungen führen zu einem Motor M.')


def f_kabel(links, rechts, laenge, alt):
    """Zweiadriges Kabel zwischen Quelle und Gerät."""
    s = recht(0, -28, 74, 56) + ''.join(text(37, 5 + 17 * (i - (len(links) - 1) / 2), x) for i, x in enumerate(links))
    s += recht(236, -28, 96, 56) + ''.join(text(284, 5 + 17 * (i - (len(rechts) - 1) / 2), x) for i, x in enumerate(rechts))
    s += linie(74, -14, 236, -14, ORANGE, 3) + linie(74, 14, 236, 14, ORANGE, 3)
    s += text(155, -22, 'Hinleiter', gr=13) + text(155, 6, 'Rückleiter', gr=13)
    return svg(s + mass(74, 236, 48, laenge), -6, -40, 338, 72, alt)


def f_schaden():
    s = recht(0, -26, 62, 52) + text(31, 0, 'Mess-', gr=13) + text(31, 15, 'gerät', gr=13)
    s += linie(62, -14, 312, -14, ORANGE, 3) + linie(62, 14, 312, 14, ORANGE, 3)
    s += f'<polyline points="196,-14 203,-6 190,2 202,8 196,14" fill="none" stroke="{ROT}" stroke-width="2.6"/>' + kreis(196, -14, 3, ROT, ROT) + kreis(196, 14, 3, ROT, ROT)
    s += text(196, -24, 'Schaden', farbe=ROT) + kreis(312, -14, 3.4, '#fff') + kreis(312, 14, 3.4, '#fff') + text(322, 5, 'offen', 'start', gr=13)
    s += mass(62, 196, 46, 'x = ?') + mass(62, 312, 74, '800 m')
    return svg(s, -6, -40, 364, 96, 'Zweiadriges Kabel, 800 Meter lang. Links ist ein Messgerät an beide Adern angeschlossen, rechts sind sie offen. An der Schadenstelle im Abstand x berühren sich die Adern.')


def f_pumpe():
    """Hausinstallation mit FI und Schutzleiter: der Strom I_L teilt sich im Motor auf Neutralleiter und Gehäuse auf."""
    gg = '#3f8f3a'
    s = kreis(0, 45, 17, '#fff', TINTE, 1.8) + f'<path d="M-9 45 q4.5 -9 9 0 t9 0" fill="none" stroke="{TINTE}" stroke-width="1.6"/>'
    s += draehte((0, 28), (0, 0), (262, 0), (262, 26)) + draehte((262, 64), (262, 90), (0, 90), (0, 62))
    s += recht(70, -14, 40, 118, '#fff', TINTE, 3) + linie(70, 0, 110, 0) + linie(70, 90, 110, 90) + text(90, 50, 'FI', gr=15, mehr=' font-weight="600"')
    s += recht(218, -22, 88, 134, 'none', GRAU, 5, 3) + kreis(262, 45, 19, '#fff', TINTE, 1.8) + text(262, 50, 'M', gr=15, mehr=' font-weight="600"')
    s += f'<polyline points="279,52 284,47 289,57 294,52 304,52" fill="none" stroke="{ROT}" stroke-width="2.2"/>'
    s += kreis(262, 112, 3, gg, gg) + draehte((262, 112), (262, 134), (0, 134), (0, 90), farbe=gg, b=2.4) + kreis(0, 90, 3, TINTE)
    s += kreis(0, 134, 3, TINTE) + linie(0, 134, 0, 148) + linie(-12, 148, 12, 148, TINTE, 2.4) + linie(-7, 153, 7, 153, TINTE, 2) + linie(-3, 158, 3, 158, TINTE, 1.8)
    s += spitze(170, 0, 0, 11, ROT) + text(164, -9, '2.64 A', farbe=ROT) + spitze(150, 90, math.pi, 11, ROT) + text(164, 81, '2.60 A', farbe=ROT)
    s += text(30, -7, 'L', gr=14) + text(30, 83, 'N', gr=14) + text(30, 127, 'PE', gr=14, farbe=gg) + text(262, -32, 'Metallgehäuse', gr=13)
    s += text(-22, 49, '230 V', 'end', gr=13) + text(16, 155, 'Erde', 'start', gr=13)
    return svg(s, -68, -48, 314, 166, 'Quelle 230 Volt mit Aussenleiter L und Neutralleiter N, die durch den FI zum Motor M führen. Der Schutzleiter PE verbindet das Metallgehäuse mit dem geerdeten Punkt der Quelle. Im Aussenleiter 2.64 Ampere, im Neutralleiter 2.60 Ampere.')


def kennlinien():
    return graph([(KENN['A'], BLAU, 'A', (440, 4.1)), (KENN['B'], ORANGE, 'B', (425, 7.0))], 500, 100, 8, 1, ('I', '', 'mA'), ('U', '', 'V'),
                 'Spannung über Stromstärke. Bauteil A: Gerade durch den Nullpunkt und durch 500 Milliampere und 6 Volt. Bauteil B: Kurve, die immer steiler wird, durch 200 Milliampere und 2 Volt sowie 500 Milliampere und 8 Volt.')


DREIBILD = [['reihe', ('R', '', 90), ('R', '', 90), ('R', '', 90)], ['reihe', ('R', '', 90), ['parallel', ('R', '', 90), ('R', '', 90)]],
            ['parallel', ['reihe', ('R', '', 90), ('R', '', 90)], ('R', '', 90)], ['parallel', ('R', '', 90), ('R', '', 90), ('R', '', 90)]]
SPUEL = [(0, 2), (20, 2), (20, 0.2), (80, 0.2), (80, 1.8), (100, 1.8), (100, 0)]


def f_phasen():
    """Leistung des Geschirrspülers mit den drei Energien als Flächen."""
    f = graph([(SPUEL, BLAU, '', (0, 0))], 120, 20, 2.5, 0.5, ('t', '', 'min'), ('P', '', 'kW'), 'Dasselbe Diagramm mit den drei Flächen 0.667, 0.200 und 0.600 Kilowattstunden.',
              flaechen=[([(0, 0), (0, 2), (20, 2), (20, 0)], ORANGE, '', (0, 0)), ([(20, 0), (20, 0.2), (80, 0.2), (80, 0)], LILA, '0.200 kWh', (50, 0.75)), ([(80, 0), (80, 1.8), (100, 1.8), (100, 0)], ORANGE, '', (0, 0))])
    X, Y, s = lambda x: x / 120 * 250, lambda y: -y / 2.5 * 140, linie(50 / 120 * 250, -36, 50 / 120 * 250, -6, LILA, 1.4)
    for x, y, zahl in ((10, 1.05, '0.667'), (90, 0.95, '0.600')):
        s += text(X(x), Y(y), zahl, farbe=ORANGE, mehr=' font-weight="600"') + text(X(x), Y(y) + 17, 'kWh', farbe=ORANGE, mehr=' font-weight="600"')
    return f.replace('</svg>', s + '</svg>')


LADE = [(0, 4), (2, 4), (3.5, 0)]


AUFGABEN = [
 # ── A Ladung, Stromstärke, Spannung ──────────────────────────────────────────────────────────────
 dict(id='ak1', abschnitt='A', kompetenz='6.2-1', stufe='kern', titel='Aussagen zur Ladung', lernen='ladung', auftrag='Richtig oder falsch? Begründe jeweils in einem Satz.', teile=[
  w(r'Ein neutraler Körper enthält keine geladenen Teilchen.', RF, 'Falsch', r'<p>Er enthält sehr viele, aber gleich viele Protonen (positiv) wie Elektronen (negativ). Ihre Ladungen heben sich auf.</p>', 'urteil(geladene(6, 6) == 0)'),
  w(r'Ein Körper kann die Ladung \(4.0 \cdot 10^{-19}\;\text{C}\) tragen.', RF, 'Falsch', r'<p>Ladung gibt es nur in ganzen Vielfachen der Elementarladung \(e\). Hier wäre das Vielfache keine ganze Zahl:</p>\[ \frac{4.0 \cdot 10^{-19}\;\text{C}}{1.602 \cdot 10^{-19}\;\text{C}} \approx 2.5 \]<p>Zwei oder drei Elementarladungen gehen, zweieinhalb nicht.</p>', 'urteil(ganzzahlig(4.0e-19*C))'),
 ]),

 dict(id='ak2', abschnitt='A', kompetenz='6.2-1', stufe='kern', titel='Papier im Klarsichtmäppchen', lernen='ladung', figur=f_mappe(),
  auftrag=r'Ein Blatt Papier steckt in einem Klarsichtmäppchen aus Kunststoff. Beide sind neutral. Beim Herausziehen reiben sie aneinander. Danach trägt das Mäppchen die Ladung \(-2.4\;\text{nC}\). Nach aussen ist keine Ladung abgeflossen.', teile=[
  w(r'Welche Ladung trägt das Papier?', ('−2.4 nC', '0 nC', '+2.4 nC'), '+2.4 nC', r'<p>Ladung entsteht nicht und verschwindet nicht, sie wird nur getrennt. Zusammen haben beide weiterhin die Ladung null.</p>', 'partner(-2.4*nC)'),
  w(r'Welche Teilchen haben den Körper gewechselt?', ('Elektronen vom Papier zum Mäppchen', 'Elektronen vom Mäppchen zum Papier', 'Protonen vom Mäppchen zum Papier'), 'Elektronen vom Papier zum Mäppchen',
    r'<p>Beweglich sind die Elektronen. Das Mäppchen ist negativ, also hat es Elektronen dazubekommen. Dem Papier fehlen sie.</p>', 'wanderung(-2.4*nC)'),
  t(r'Wie viele Elektronen sind es?', r'\(n \approx 1.50 \cdot 10^{10}\)',
    r'<p><strong>Ansatz:</strong> Die Ladung ist ein Vielfaches der Elementarladung. Gerechnet wird mit dem Betrag.</p>\[ Q = n \cdot e \]\[ n = \frac{Q}{e} \]\[ n = \frac{2.4 \cdot 10^{-9}\;\text{C}}{1.602 \cdot 10^{-19}\;\text{C}} \approx 1.50 \cdot 10^{10} \]<p>Das sind 15 Milliarden Elektronen für eine winzige Ladung.</p>', '(2.4*nC/e0)', werte=dict(Q='2.4*nC', e='1.602e-19*C', n='(2.4*nC)/(1.602e-19*C)')),
  w(r'Du näherst das Papier dem Mäppchen, ohne es zu berühren. Was geschieht?', ('Sie ziehen sich an', 'Sie stossen sich ab', 'Keine Kraft'), 'Sie ziehen sich an', r'<p>Ungleichnamige Ladungen ziehen sich an, gleichnamige stossen sich ab. Darum haftet das Blatt am Mäppchen.</p>', 'kraft(-2.4*nC, 2.4*nC)'),
 ]),

 dict(id='ak3', abschnitt='A', kompetenz='6.2-2', stufe='kern', titel='Welche Grösse ist gemeint?', lernen='spannung', auftrag='Tippe die Grösse an, die beschrieben ist.', teile=[
  w(r'Sie sagt, wie viel Ladung in jeder Sekunde durch den Querschnitt eines Leiters fliesst.', GROESSEN, 'Stromstärke', r'<p>\(I = \frac{Q}{t}\). Die Einheit Ampere ist ein Coulomb pro Sekunde.</p>', 'groesse(C/s)', werte=dict(I='(1*A)', Q='(1*C)', t='(1*s)')),
  w(r'Sie sagt, wie viel Energie jedes Coulomb abgibt, das durch ein Gerät fliesst.', GROESSEN, 'Spannung', r'<p>\(U = \frac{W}{Q}\). Die Einheit Volt ist ein Joule pro Coulomb. Eine Spannung liegt immer zwischen zwei Punkten.</p>', 'groesse(J/C)', werte=dict(U='(1*V)', W='(1*J)', Q='(1*C)')),
  w(r'Sie wird in Amperestunden (Ah) angegeben.', GROESSEN, 'Ladung', r'<p>Stromstärke mal Zeit ist Ladung: \(1\;\text{Ah} = 3600\;\text{C}\). Eine Stromstärke steht in Ampere, ohne Stunden.</p>', 'groesse(Ah)'),
  w(r'Sie wird in Kilowattstunden (kWh) angegeben.', GROESSEN, 'Energie', r'<p>Leistung mal Zeit ist Energie: \(1\;\text{kWh} = 3.6\;\text{MJ}\). Eine Leistung steht in Kilowatt, ohne Stunden.</p>', 'groesse(kWh)'),
 ]),

 dict(id='ak4', abschnitt='A', kompetenz='6.2-2', stufe='kern', titel='Hörgerät', lernen='strom', auftrag=r'Die Batterie eines Hörgeräts ist mit \(160\;\text{mAh}\) beschriftet.', werte=dict(Q='160*mAh'), teile=[
  t(r'Wie viele Coulomb kann die Batterie liefern?', r'\(Q = 576\;\text{C}\)', r'<p><strong>Ansatz:</strong> Ladung ist Stromstärke mal Zeit. \(160\;\text{mAh} = 0.160\;\text{Ah}\), und eine Stunde hat \(3600\;\text{s}\).</p>\[ Q = I \cdot t \]\[ Q = 0.160\;\text{A} \cdot 3600\;\text{s} = 576\;\text{C} \]', '160*mAh*sum((h/60 for _ in range(59)), h/60)/h', werte=dict(I='0.160*A', t='3600*s')),
  t(r'Wie gross darf die Stromstärke höchstens sein, damit die Batterie \(100\;\text{h}\) lang reicht?', r'\(I = 1.6\;\text{mA}\)', r'<p><strong>Ansatz:</strong> Definition der Stromstärke.</p>\[ I = \frac{Q}{t} \]\[ I = \frac{160\;\text{mAh}}{100\;\text{h}} = 1.6\;\text{mA} \]<p>Mit Milliamperestunden und Stunden bekommst du direkt Milliampere. Mit \(576\;\text{C}\) und \(360\,000\;\text{s}\) kommst du auf dasselbe.</p>', '160*mAh/(100*h)', werte=dict(I='1.6*mA', t='100*h'), probe=['t']),
 ]),

 dict(id='ak5', abschnitt='A', kompetenz='6.2-2', stufe='kern', titel='Defibrillator', lernen='spannung', auftrag=r'Ein Defibrillator bringt ein Herz, das flimmert, wieder in seinen Takt. Bei einem Stromstoss von \(8.0\;\text{ms}\) fliesst die Ladung \(0.10\;\text{C}\), und das Gerät gibt \(160\;\text{J}\) ab. Rechne vereinfacht mit konstanter Spannung und Stromstärke.', werte=dict(Q='0.10*C', W='160*J', t='8.0*ms'), teile=[
  t(r'Wie gross ist die Spannung?', r'\(U = 1.6\;\text{kV}\)', r'<p><strong>Ansatz:</strong> Spannung ist Energie pro Ladung.</p>\[ U = \frac{W}{Q} \]\[ U = \frac{160\;\text{J}}{0.10\;\text{C}} = 1600\;\text{V} \]\[ U = 1.6\;\text{kV} \]', '160*J/(8.0*ms)/(0.10*C/(8.0*ms))', werte=dict(U='1600*V')),
  t(r'Wie gross ist die Stromstärke?', r'\(I = 12.5\;\text{A}\)', r'<p><strong>Ansatz:</strong> Stromstärke ist Ladung pro Zeit. \(8.0\;\text{ms} = 0.0080\;\text{s}\).</p>\[ I = \frac{Q}{t} \]\[ I = \frac{0.10\;\text{C}}{0.0080\;\text{s}} = 12.5\;\text{A} \]<p>Ein solcher Stoss ist für ein gesundes Herz gefährlich. Darum darf niemand die Person berühren, wenn das Gerät auslöst.</p>', '(160*J/(8.0*ms))/(160*J/(0.10*C))', werte=dict(I='12.5*A')),
 ]),

 dict(id='ak6', abschnitt='A', kompetenz='6.2-2', stufe='kern', titel='Vier Akkus im Spielzeug', lernen='spannung', figur=f_zellen(1, 1, 1, 1),
  auftrag=r'In einem Spielzeugauto liegen vier Akkus zu je \(1.2\;\text{V}\) hintereinander im Batteriefach.', teile=[
  t(r'Welche Spannung liegt am Motor?', r'\(U = 4.8\;\text{V}\)', r'<p><strong>Ansatz:</strong> In Reihe addieren sich die Spannungen, wenn immer ein Pluspol an einen Minuspol stösst.</p>\[ U = 4 \cdot 1.2\;\text{V} = 4.8\;\text{V} \]', 'zellen(1, 1, 1, 1)', werte=dict(U='4.8*V')),
  t(r'Jemand legt den dritten Akku verkehrt ein. Welche Spannung liegt jetzt am Motor?', r'\(U = 2.4\;\text{V}\)', r'<p><strong>Ansatz:</strong> Der verkehrte Akku wirkt gegen die anderen, seine Spannung zählt negativ.</p>\[ U = 3 \cdot 1.2\;\text{V} - 1.2\;\text{V} \]\[ U = 2.4\;\text{V} \]<p>Typischer Fehler: \(3.6\;\text{V}\). Der verkehrte Akku fehlt nicht nur, er hebt einen zweiten auf.</p>', 'zellen(1, 1, -1, 1)', werte=dict(U='2.4*V'),
    figur_loesung=f_zellen(1, 1, -1, 1).replace('<svg ', '<svg data-ohne-mass="1" ', 1)),
 ]),

 dict(id='av1', abschnitt='A', kompetenz='6.2-2', stufe='vertiefung', titel='Akku am Ladegerät', auftrag=r'Das Diagramm zeigt vereinfacht den Ladestrom eines leeren E-Bike-Akkus.',
  figur=graph([(LADE, BLAU, '', (0, 0))], 4, 0.5, 5, 1, ('t', '', 'h'), ('I', '', 'A'), 'Ladestrom über der Zeit: 2 Stunden lang konstant 4 Ampere, danach gleichmässig sinkend bis null nach 3.5 Stunden.'), teile=[
  t(r'Welche Ladung nimmt der Akku auf? Gib sie in Amperestunden und in Coulomb an.', r'\(Q = 11\;\text{Ah}\), \(Q = 39\,600\;\text{C}\)',
    r'<p><strong>Ansatz:</strong> \(Q = I \cdot t\) ist die Fläche unter der Linie, auch wenn sich die Stromstärke ändert: ein Rechteck und ein Dreieck.</p>\[ Q_1 = 4\;\text{A} \cdot 2\;\text{h} = 8\;\text{Ah} \]\[ Q_2 = \frac{1}{2} \cdot 4\;\text{A} \cdot 1.5\;\text{h} = 3\;\text{Ah} \]\[ Q = Q_1 + Q_2 = 11\;\text{Ah} \]<p>Eine Amperestunde sind \(3600\;\text{C}\):</p>\[ Q = 11\;\text{A} \cdot 3600\;\text{s} = 39\,600\;\text{C} \]',
    '(4*A*(2*h + 3.5*h)/2, 4*A*(2*h + 3.5*h)/2)', werte=dict(Q='11*Ah', I='(4*A)', t='(2.75*h)', Q_1='8*Ah', Q_2='3*Ah'), genau=True,
    figur_loesung=graph([(LADE, BLAU, '', (0, 0))], 4, 0.5, 5, 1, ('t', '', 'h'), ('I', '', 'A'), 'Dasselbe Diagramm, die Fläche ist in ein Rechteck mit 8 Amperestunden und ein Dreieck mit 3 Amperestunden zerlegt.',
                        flaechen=[([(0, 0), (0, 4), (2, 4), (2, 0)], ORANGE, '8 Ah', (1, 1.8)), ([(2, 0), (2, 4), (3.5, 0)], LILA, '3 Ah', (2.44, 0.8))])),
  t(r'Die Spannung am Akku beträgt beim Laden im Mittel \(39\;\text{V}\). Wie viele Kilowattstunden nimmt er auf?', r'\(E \approx 0.429\;\text{kWh}\)',
    r'<p><strong>Ansatz:</strong> Spannung ist Energie pro Ladung, nach der Energie umgestellt.</p>\[ E = U \cdot Q \]\[ E = 39\;\text{V} \cdot 11\;\text{Ah} = 429\;\text{Wh} \]\[ E = 0.429\;\text{kWh} \]<p>Volt mal Amperestunden ergibt direkt Wattstunden.</p>', '39*V*39600*C', werte=dict(U='39*V', Q='11*Ah', E='429*Wh')),
 ]),


 # ── B Widerstand ─────────────────────────────────────────────────────────────────────────────────
 dict(id='bk1', abschnitt='B', kompetenz='6.2-4', stufe='kern', titel='Lötkolben am Netzgerät', lernen='ohm', auftrag=r'Der Heizdraht eines Lötkolbens hängt an \(24\;\text{V}\) und wird von \(2.0\;\text{A}\) durchflossen. Nimm an, dass sein Widerstand immer gleich bleibt.', teile=[
  t(r'Wie gross ist der Widerstand?', r'\(R = 12\;\Omega\)', r'<p><strong>Ansatz:</strong> Definition des Widerstands.</p>\[ R = \frac{U}{I} \]\[ R = \frac{24\;\text{V}}{2.0\;\text{A}} = 12\;\Omega \]', '(24*V*2.0*A)/(2.0*A)**2', werte=dict(U='24*V', I='2.0*A', R='12*ohm')),
  t(r'Du stellst das Netzgerät auf \(18\;\text{V}\) zurück. Wie gross ist jetzt die Stromstärke?', r'\(I = 1.5\;\text{A}\)', r'<p><strong>Ansatz:</strong> Der Widerstand bleibt gleich. \(U = R \cdot I\), nach der Stromstärke umgestellt.</p>\[ I = \frac{U}{R} \]\[ I = \frac{18\;\text{V}}{12\;\Omega} = 1.5\;\text{A} \]<p>Kontrolle: drei Viertel der Spannung, drei Viertel des Stroms.</p>', '2.0*A*(18*V/(24*V))', werte=dict(U='18*V', R='12*ohm', I='1.5*A')),
  t(r'Bei welcher Spannung fliessen \(1.2\;\text{A}\)?', r'\(U = 14.4\;\text{V}\)', r'<p><strong>Ansatz:</strong> Ohmsches Gesetz.</p>\[ U = R \cdot I \]\[ U = 12\;\Omega \cdot 1.2\;\text{A} = 14.4\;\text{V} \]', '24*V*(1.2*A/(2.0*A))', werte=dict(U='14.4*V', R='12*ohm', I='1.2*A')),
 ]),

 dict(id='bk2', abschnitt='B', kompetenz='6.2-4', stufe='kern', titel='Zwei Bauteile im Vergleich', lernen='ohm', figur=kennlinien(), auftrag=r'An zwei Bauteilen A und B wurde die Spannung bei verschiedenen Stromstärken gemessen. Das Diagramm zeigt die Messreihen.', teile=[
  w(r'Für welches Bauteil gilt das ohmsche Gesetz nicht?', ('nur Bauteil A', 'nur Bauteil B', 'beide'), 'nur Bauteil B', r'<p>Ohmsch heisst: \(U\) ist proportional zu \(I\), die Kennlinie ist eine Gerade durch den Nullpunkt. Das trifft auf A zu, ein Heizdraht könnte so aussehen. Bei B ist die Kennlinie gekrümmt.</p>', 'krumm()'),
  t(r'Wie gross ist der Widerstand von Bauteil B bei \(200\;\text{mA}\) und bei \(500\;\text{mA}\)?', r'\(10\;\Omega\) und \(16\;\Omega\)', r'<p><strong>Ansatz:</strong> \(R = \frac{U}{I}\) gilt in jedem Punkt der Kennlinie, nur ist \(R\) hier nicht überall gleich. Milliampere zuerst in Ampere umrechnen.</p>\[ R_1 = \frac{2\;\text{V}}{0.200\;\text{A}} = 10\;\Omega \]\[ R_2 = \frac{8\;\text{V}}{0.500\;\text{A}} = 16\;\Omega \]<p>Der Widerstand nimmt mit der Stromstärke zu. So verhält sich eine Glühlampe, deren Draht heiss wird.</p>', "(widerstand_bei('B', 200), widerstand_bei('B', 500))", werte=dict(U='(2*V)', I='(0.200*A)', R='(10*ohm)', R_1='10*ohm', R_2='16*ohm')),
  w(r'An beiden Bauteilen liegen \(6\;\text{V}\). Durch welches fliesst mehr Strom?', ('Bauteil A', 'Bauteil B', 'durch beide gleich viel'), 'Bauteil A', r'<p>Geh auf der Höhe \(6\;\text{V}\) waagrecht nach rechts: Zuerst triffst du B bei etwa \(420\;\text{mA}\), dann A bei \(500\;\text{mA}\).</p><p>Bei \(2\;\text{V}\) ist es umgekehrt. Dort ist der Widerstand von B noch kleiner als jener von A.</p>', 'am_meisten(6)'),
 ]),

 dict(id='bk3', abschnitt='B', kompetenz='6.2-3', stufe='kern', titel='Ein anderer Draht', lernen='leiter', auftrag=r'Du ersetzt einen Kupferdraht durch einen anderen. Wie gross ist der neue Widerstand im Vergleich zum alten? Überlege ohne Taschenrechner.', teile=[
  w(r'Kupfer, gleich dick, doppelt so lang', FAKTOR, 'doppelt so gross', r'<p>In \(R = \rho \cdot \frac{l}{A}\) steht die Länge im Zähler: doppelte Länge, doppelter Widerstand.</p>', 'faktor_draht(laenge=2)', werte=dict(R='(0.017*ohm)', rho='(0.017*ohm*mm**2/m)', l='(1*m)', A='(1*mm**2)')),
  w(r'Kupfer, gleich lang, doppelter Querschnitt', FAKTOR, 'halb so gross', r'<p>Der Querschnitt \(A\) steht im Nenner: Zwei gleiche Drähte nebeneinander leiten doppelt so gut.</p>', 'faktor_draht(durchmesser=2**0.5)', werte=dict(A='(1*mm**2)')),
  w(r'Kupfer, gleich lang, doppelter Durchmesser', FAKTOR, 'ein Viertel', r'<p>Mit dem doppelten Durchmesser wird der Querschnitt \(A = \frac{\pi \cdot d^2}{4}\) viermal so gross. Der Widerstand sinkt auf ein Viertel.</p><p>Typischer Fehler: Durchmesser und Querschnitt verwechseln.</p>', 'faktor_draht(durchmesser=2)', werte=dict(A='(pi*mm**2/4)', d='(1*mm)')),
  w(r'Kupfer, viermal so lang, doppelter Durchmesser', FAKTOR, 'gleich gross', r'<p>Vierfache Länge: Faktor \(4\). Doppelter Durchmesser: Faktor \(\frac{1}{4}\). Beides zusammen hebt sich auf.</p>', 'faktor_draht(laenge=4, durchmesser=2)'),
 ]),

 dict(id='bk4', abschnitt='B', kompetenz='6.2-3', stufe='kern', titel='Draht für den Weidezaun', lernen='leiter', auftrag=r'Für einen Weidezaun spannt eine Bäuerin \(600\;\text{m}\) Eisendraht mit einem Durchmesser von \(2.0\;\text{mm}\).', werte=dict(d='2.0*mm', l='600*m', rho='(0.10*ohm*mm**2/m)', A='pi*(2.0*mm)**2/4'), teile=[
  t(r'Wie gross ist der Querschnitt des Drahts?', r'\(A \approx 3.14\;\text{mm}^2\)', r'<p><strong>Ansatz:</strong> Der Querschnitt ist eine Kreisfläche.</p>\[ A = \frac{\pi \cdot d^2}{4} \]\[ A = \frac{\pi \cdot (2.0\;\text{mm})^2}{4} \approx 3.14\;\text{mm}^2 \]', 'rund(2.0*mm)'),
  t(r'Wie gross ist der Widerstand des ganzen Drahts?', r'\(R \approx 19.1\;\Omega\)', r'<p><strong>Ansatz:</strong> Widerstand eines Leiters, für Eisen \(\rho = 0.10\;\Omega\cdot\text{mm}^2/\text{m}\).</p>\[ R = \rho \cdot \frac{l}{A} \]\[ R = \frac{0.10\;\Omega\cdot\text{mm}^2/\text{m} \cdot 600\;\text{m}}{3.142\;\text{mm}^2} \]\[ R \approx 19.1\;\Omega \]<p>Setz die Länge in Metern und den Querschnitt in Quadratmillimetern ein, dann kürzen sich die Einheiten.</p>', 'draht(fe, 600*m, rund(2.0*mm))', werte=dict(R='(0.10*ohm*600/pi)')),
 ]),

 dict(id='bk5', abschnitt='B', kompetenz='6.2-3, 6.2-4', stufe='kern', titel='Antrieb für das Gartentor', lernen='kabel', figur=f_kabel(['Netzgerät', '24 V'], ['Torantrieb'], '40 m', 'Netzgerät mit 24 Volt, ein 40 Meter langes Kabel mit Hinleiter und Rückleiter, am Ende der Torantrieb.'),
  auftrag=r'Ein Netzgerät im Haus liefert \(24\;\text{V}\). Ein \(40\;\text{m}\) langes Kupferkabel führt zum Antrieb des Gartentors. Jede der beiden Adern hat einen Querschnitt von \(0.75\;\text{mm}^2\). Es fliessen \(1.5\;\text{A}\).', werte=dict(rho='(0.017*ohm*mm**2/m)', l='(80*m)', A='0.75*mm**2', I='1.5*A', R_L='(0.017*80/0.75*ohm)', U_V='(0.017*80/0.75*1.5*V)', U='24*V'), teile=[
  t(r'Wie gross ist der Widerstand der ganzen Leitung?', r'\(R_L \approx 1.81\;\Omega\)', r'<p><strong>Ansatz:</strong> Der Strom fliesst durch eine Ader hin und durch die andere zurück. Die Leiterlänge ist das Doppelte der Kabellänge.</p>\[ l = 2 \cdot 40\;\text{m} = 80\;\text{m} \]\[ R_L = \rho \cdot \frac{l}{A} \]\[ R_L = \frac{0.017\;\Omega\cdot\text{mm}^2/\text{m} \cdot 80\;\text{m}}{0.75\;\text{mm}^2} \]\[ R_L \approx 1.81\;\Omega \]', '2*draht(cu, 40*m, 0.75*mm**2)'),
  t(r'Wie gross ist der Spannungsfall in der Leitung?', r'\(U_V \approx 2.72\;\text{V}\)', r'<p><strong>Ansatz:</strong> Ohmsches Gesetz für die Leitung allein. An ihr liegt nicht die Spannung des Netzgeräts, sondern nur der Spannungsfall \(U_V\).</p>\[ U_V = R_L \cdot I \]\[ U_V = 1.813\;\Omega \cdot 1.5\;\text{A} \approx 2.72\;\text{V} \]', '2*1.5*A*draht(cu, 40*m, 0.75*mm**2)'),
  t(r'Welche Spannung liegt am Torantrieb?', r'\(U_T \approx 21.3\;\text{V}\)', r'<p><strong>Ansatz:</strong> Leitung und Antrieb liegen in Reihe, ihre Spannungen ergeben zusammen \(24\;\text{V}\).</p>\[ U_T = U - U_V \]\[ U_T = 24\;\text{V} - 2.72\;\text{V} \approx 21.3\;\text{V} \]', '24*V - 2*1.5*A*draht(cu, 40*m, 0.75*mm**2)', werte=dict(U_T='((24 - 2.72)*V)'),
    figur_loesung=schrift(schaltung(['reihe', ('R', 'L', 0.017 * 80 / 0.75), ('R', 'T', 21.28 / 1.5, 'Torantrieb|21.3 V')], 24, 'RU', weit=108), {}, {'21.3 V': BLAU})),
 ]),

 dict(id='bk6', abschnitt='B', kompetenz='6.2-3', stufe='kern', titel='Wie viel Draht ist noch auf der Spule?', lernen='leiter', auftrag=r'Auf einer Spule ist Kupferdraht mit \(0.30\;\text{mm}\) Durchmesser aufgewickelt, mit Lack isoliert. An beide Drahtenden legst du \(3.0\;\text{V}\) an und misst \(0.25\;\text{A}\).', werte=dict(U='3.0*V', I='0.25*A', R='12*ohm', d='0.30*mm', rho='(0.017*ohm*mm**2/m)', A='pi*(0.30*mm)**2/4'), teile=[
  t(r'Wie gross ist der Widerstand des Drahts?', r'\(R = 12\;\Omega\)', r'<p><strong>Ansatz:</strong> Definition des Widerstands.</p>\[ R = \frac{U}{I} \]\[ R = \frac{3.0\;\text{V}}{0.25\;\text{A}} = 12\;\Omega \]', '3.0*V*(3.0*V)/(3.0*V*0.25*A)'),
  t(r'Wie lang ist der Draht?', r'\(l \approx 49.9\;\text{m}\)', r'<p><strong>Ansatz:</strong> Widerstand eines Leiters, nach der Länge umgestellt.</p>\[ A = \frac{\pi \cdot d^2}{4} \]\[ A = \frac{\pi \cdot (0.30\;\text{mm})^2}{4} \approx 0.0707\;\text{mm}^2 \]\[ R = \rho \cdot \frac{l}{A} \]\[ l = \frac{R \cdot A}{\rho} \]\[ l = \frac{12\;\Omega \cdot 0.07069\;\text{mm}^2}{0.017\;\Omega\cdot\text{mm}^2/\text{m}} \]\[ l \approx 49.9\;\text{m} \]', '3.0*V/(0.25*A)/(cu/rund(0.30*mm))', werte=dict(l='(12*pi*0.09/4/0.017*m)')),
 ]),

 dict(id='bv1', abschnitt='B', kompetenz='6.2-3', stufe='vertiefung', titel='Gleich schwer, anderes Metall', beleg='Dichten: Richtwerte', auftrag=r'Zwei Freileitungen sind gleich lang und haben Leiter mit derselben Masse. Die eine besteht aus Kupfer und hat \(50\;\text{mm}^2\) Querschnitt, die andere aus Aluminium. Die Dichte von Kupfer beträgt \(8.96\;\text{g/cm}^3\), jene von Aluminium \(2.70\;\text{g/cm}^3\).', werte=dict(A_Cu='50*mm**2', rho_Cu='(0.017*ohm*mm**2/m)', rho_Al='(0.028*ohm*mm**2/m)', A_Al='(50*8.96/2.70*mm**2)', D_Cu='8.96*gramm/cm**3', D_Al='2.70*gramm/cm**3', l='(1000*m)'), teile=[
  t(r'Welchen Querschnitt hat die Leitung aus Aluminium?', r'\(A_{\text{Al}} \approx 166\;\text{mm}^2\)', r'<p><strong>Ansatz:</strong> Masse ist Dichte mal Volumen, das Volumen ist Querschnitt mal Länge. Zur Unterscheidung vom spezifischen Widerstand heisst die Dichte hier \(D\).</p>\[ D_{\text{Al}} \cdot A_{\text{Al}} \cdot l = D_{\text{Cu}} \cdot A_{\text{Cu}} \cdot l \]<p>Die Länge \(l\) kürzt sich weg. Nach \(A_{\text{Al}}\) umstellen:</p>\[ A_{\text{Al}} = A_{\text{Cu}} \cdot \frac{D_{\text{Cu}}}{D_{\text{Al}}} \]\[ A_{\text{Al}} = 50\;\text{mm}^2 \cdot \frac{8.96}{2.70} \approx 166\;\text{mm}^2 \]', '8.96*gramm/cm**3*(50*mm**2)*km/(2.70*gramm/cm**3*km)'),
  t(r'Wievielmal so gross wie der Widerstand der Kupferleitung ist jener der Aluminiumleitung?', r'\(0.496\)-mal so gross', r'<p><strong>Ansatz:</strong> Beide Widerstände als \(\rho \cdot \frac{l}{A}\) schreiben und den ersten durch den zweiten teilen. Die Länge fällt weg.</p>\[ \frac{R_{\text{Al}}}{R_{\text{Cu}}} = \frac{\rho_{\text{Al}}}{\rho_{\text{Cu}}} \cdot \frac{A_{\text{Cu}}}{A_{\text{Al}}} \]\[ \frac{R_{\text{Al}}}{R_{\text{Cu}}} = \frac{0.028}{0.017} \cdot \frac{50}{165.9} \approx 0.496 \]<p>Aluminium leitet zwar schlechter als Kupfer. Bei gleicher Masse ist die Leitung aber so viel dicker, dass ihr Widerstand nur rund halb so gross ist.</p>', 'draht(al, km, 50*mm**2*8.96/2.70)/draht(cu, km, 50*mm**2)', werte=dict(rho='(0.028*ohm*mm**2/m)', A='(50*mm**2)', R_Al='(0.028*1000/(50*8.96/2.70)*ohm)', R_Cu='(0.017*1000/50*ohm)')),
 ]),

 dict(id='bv2', abschnitt='B', kompetenz='6.2-3', stufe='vertiefung', titel='Schaden im Erdkabel', figur=f_schaden(), auftrag=r'Ein \(800\;\text{m}\) langes, ausgeschaltetes Kupferkabel liegt im Boden. Jede der beiden Adern hat \(1.5\;\text{mm}^2\) Querschnitt. Irgendwo ist die Isolation beschädigt, und die Adern berühren sich. Am Anfang misst eine Fachperson zwischen den beiden Adern \(10.2\;\Omega\). Das andere Ende ist offen.', werte=dict(rho='(0.017*ohm*mm**2/m)', A='1.5*mm**2', R='10.2*ohm', l='(900*m)'), teile=[
  t(r'Wie weit vom Anfang entfernt ist der Schaden, wenn die Berührungsstelle selbst keinen Widerstand hat?', r'\(x = 450\;\text{m}\)', r'<p><strong>Ansatz:</strong> Der Messstrom fliesst bis zum Schaden und durch die andere Ader zurück. Die Leiterlänge ist \(l = 2 \cdot x\).</p>\[ R = \rho \cdot \frac{l}{A} \]\[ l = \frac{R \cdot A}{\rho} \]\[ l = \frac{10.2\;\Omega \cdot 1.5\;\text{mm}^2}{0.017\;\Omega\cdot\text{mm}^2/\text{m}} = 900\;\text{m} \]\[ x = \frac{l}{2} = 450\;\text{m} \]<p>So findet man die Stelle, ohne das ganze Kabel auszugraben.</p>', '10.2*ohm/(2*draht(cu, m, 1.5*mm**2)/m)', werte=dict(x='450*m')),
  t(r'Welchen Widerstand misst man danach vom anderen Ende aus?', r'\(R_2 \approx 7.93\;\Omega\)', r'<p><strong>Ansatz:</strong> Vom anderen Ende bis zum Schaden bleibt der Rest des Kabels.</p>\[ x_2 = 800\;\text{m} - 450\;\text{m} = 350\;\text{m} \]\[ R_2 = \rho \cdot \frac{2 \cdot x_2}{A} \]\[ R_2 = \frac{0.017\;\Omega\cdot\text{mm}^2/\text{m} \cdot 700\;\text{m}}{1.5\;\text{mm}^2} \]\[ R_2 \approx 7.93\;\Omega \]', '2*draht(cu, 800*m, 1.5*mm**2) - 10.2*ohm', werte=dict(x_2='350*m', R_2='(0.017*700/1.5*ohm)')),
  w(r'In Wirklichkeit hat auch die Berührungsstelle einen Widerstand. Wie ist dann der wahre Abstand vom Anfang im Vergleich zu deinem Resultat aus a)?', GROSS, 'kleiner', r'<p>Ein Teil der gemessenen \(10.2\;\Omega\) gehört zur Berührungsstelle. Für die Adern bleibt weniger Widerstand, also ein kürzeres Stück.</p><p>Misst man von beiden Enden, lässt sich dieser Fehler herausrechnen.</p>', 'vergleich((10.2 - 0.5)*ohm/(cu/(1.5*mm**2))/2, 10.2*ohm/(cu/(1.5*mm**2))/2)'),
 ]),


 # ── C Schaltungen ────────────────────────────────────────────────────────────────────────────────
 dict(id='ck1', abschnitt='C', kompetenz='6.2-4', stufe='kern', titel='Vier Messschaltungen', lernen='messen', figur=buendig([mit_titel(schaltung(b, 4.5, '', ganz=False), f'Schaltung {i}') for i, b in enumerate(MESSBILD, 1)]),
  auftrag=r'Eine Lampe hängt an einer Flachbatterie mit \(4.5\;\text{V}\). In jeder Schaltung ist ein Messgerät eingebaut: V ist ein Voltmeter mit sehr grossem Widerstand, A ein Amperemeter mit sehr kleinem.', teile=[
  w(r'Welche Schaltung misst die Stromstärke in der Lampe richtig?', SCHALTUNGEN, 'Schaltung 2', r'<p>Der Strom muss durch das Messgerät fliessen. Das Amperemeter gehört in Reihe zur Lampe. Sein kleiner Widerstand stört dabei fast nicht.</p>', "messbild('Strom')"),
  w(r'Welche Schaltung misst die Spannung an der Lampe richtig?', SCHALTUNGEN, 'Schaltung 4', r'<p>Eine Spannung liegt zwischen zwei Punkten. Das Voltmeter gehört parallel zur Lampe. Durch seinen grossen Widerstand fliesst fast kein Strom.</p>', "messbild('Spannung')"),
  w(r'In welcher Schaltung bleibt die Lampe dunkel, weil fast kein Strom fliesst?', SCHALTUNGEN, 'Schaltung 1', r'<p>Das Voltmeter in Reihe wirkt mit seinem grossen Widerstand fast wie eine Unterbrechung. Es zeigt beinahe die ganze Batteriespannung an.</p>', "messbild('dunkel')"),
  w(r'In welcher Schaltung ist die Batterie kurzgeschlossen?', SCHALTUNGEN, 'Schaltung 3', r'<p>Das Amperemeter parallel zur Lampe verbindet die Pole fast ohne Widerstand. Es fliesst ein sehr grosser Strom, der Gerät und Batterie beschädigen kann. Die Lampe bleibt praktisch dunkel.</p>', "messbild('Kurzschluss')"),
 ]),

 dict(id='ck2', abschnitt='C', kompetenz='6.2-4', stufe='kern', titel='Zwei Widerstände hintereinander', lernen='reihe', figur=schaltung(['reihe', ('R', '1', 68), ('R', '2', 82)], 12), auftrag=r'Der Schaltplan zeigt zwei Widerstände an \(12\;\text{V}\): \(R_1 = 68\;\Omega\) und \(R_2 = 82\;\Omega\).', werte=dict(U='12*V', R_1='68*ohm'), teile=[
  t(r'Wie gross ist die Stromstärke, und welche Spannung liegt an jedem Widerstand?', r'\(I = 80\;\text{mA}\), \(U_1 = 5.44\;\text{V}\), \(U_2 = 6.56\;\text{V}\)', r'<p><strong>Ansatz:</strong> In Reihe addieren sich die Widerstände.</p>\[ R_{\text{ges}} = R_1 + R_2 \]\[ R_{\text{ges}} = 68\;\Omega + 82\;\Omega = 150\;\Omega \]\[ I = \frac{U}{R_{\text{ges}}} \]\[ I = \frac{12\;\text{V}}{150\;\Omega} = 0.080\;\text{A} = 80\;\text{mA} \]<p>Dann das ohmsche Gesetz für jeden Widerstand einzeln:</p>\[ U_1 = R_1 \cdot I = 68\;\Omega \cdot 0.080\;\text{A} \]\[ U_1 = 5.44\;\text{V} \]\[ U_2 = R_2 \cdot I = 82\;\Omega \cdot 0.080\;\text{A} \]\[ U_2 = 6.56\;\text{V} \]<p>Kontrolle mit der Maschenregel: Zusammen sind es wieder \(12\;\text{V}\). Am grösseren Widerstand liegt die grössere Spannung.</p>', '(12*V/(82*ohm + 68*ohm), 12*V*(68/150), 12*V - 12*V*(68/150))', werte=dict(R_2='82*ohm', R_ges='(150*ohm)', I='(12*V/(150*ohm))', U_1='(68*0.08*V)', U_2='(82*0.08*V)'),
    figur_loesung=schaltung(['reihe', ('R', '1', 68), ('R', '2', 82)], 12, 'RUI')),
  w(r'Du misst die Stromstärke an drei Stellen: vor \(R_1\), zwischen \(R_1\) und \(R_2\) und nach \(R_2\). Wo ist sie am grössten?', ORT, ORT[3], r'<p>Strom wird nicht verbraucht. Was in einen Widerstand hineinfliesst, fliesst auch wieder hinaus. In einer Reihenschaltung ist die Stromstärke darum überall gleich.</p><p>Umgesetzt wird Energie: Die Spannung teilt sich auf die Widerstände auf.</p>', 'strom_am_groessten(68*ohm, 82*ohm, 12*V)'),
  t(r'Du ersetzt \(R_2\) durch einen anderen Widerstand, damit an \(R_1\) nur noch \(4.0\;\text{V}\) liegen. Wie gross muss er sein?', r'\(R_2 = 136\;\Omega\)', r'<p><strong>Ansatz:</strong> Was nicht an \(R_1\) liegt, liegt an \(R_2\) (Maschenregel). Der Strom ist in beiden derselbe.</p>\[ U_2 = U - U_1 \]\[ U_2 = 12\;\text{V} - 4.0\;\text{V} = 8.0\;\text{V} \]\[ I = \frac{U_1}{R_1} = \frac{4.0\;\text{V}}{68\;\Omega} \approx 0.0588\;\text{A} \]\[ R_2 = \frac{U_2}{I} = \frac{8.0\;\text{V}}{0.05882\;\text{A}} \]\[ R_2 = 136\;\Omega \]<p>Kontrolle: An \(R_2\) liegt doppelt so viel Spannung wie an \(R_1\), also ist auch der Widerstand doppelt so gross.</p>', '68*ohm*(12*V/(4.0*V)) - 68*ohm', werte=dict(U_1='4.0*V', U_2='8.0*V', I='(4.0*V/(68*ohm))', R_2='136*ohm'), genau=True),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='6.2-4', stufe='kern', titel='Zwei Widerstände nebeneinander', lernen='parallel', figur=schaltung(['parallel', ('R', '1', 45), ('R', '2', 90)], 18), auftrag=r'Zwei Widerstände liegen parallel an \(18\;\text{V}\): \(R_1 = 45\;\Omega\) und \(R_2 = 90\;\Omega\).', werte=dict(U='18*V', R_1='45*ohm', R_2='90*ohm', I_1='(0.40*A)', I_2='(0.20*A)', I_ges='(0.60*A)', R_ges='(30*ohm)'), teile=[
  t(r'Wie gross ist die Stromstärke in jedem Widerstand und in der Quelle?', r'\(I_1 = 0.40\;\text{A}\), \(I_2 = 0.20\;\text{A}\), \(I_{\text{ges}} = 0.60\;\text{A}\)', r'<p><strong>Ansatz:</strong> An beiden liegt die ganze Spannung \(U\). Am Knoten addieren sich die Ströme.</p>\[ I_1 = \frac{U}{R_1} = \frac{18\;\text{V}}{45\;\Omega} = 0.40\;\text{A} \]\[ I_2 = \frac{U}{R_2} = \frac{18\;\text{V}}{90\;\Omega} = 0.20\;\text{A} \]\[ I_{\text{ges}} = I_1 + I_2 = 0.60\;\text{A} \]<p>Der doppelt so grosse Widerstand bekommt halb so viel Strom.</p>', '(18*V/(45*ohm), 18*V/(90*ohm), 18*V/par(45*ohm, 90*ohm))',
    figur_loesung=schrift(schaltung(['parallel', ('R', '1', 45), ('R', '2', 90)], 18, 'RUI'), {'400 mA': '0.40 A', '200 mA': '0.20 A', '600 mA': '0.60 A'})),
  t(r'Wie gross ist der Gesamtwiderstand? Rechne auf zwei Wegen.', r'\(R_{\text{ges}} = 30\;\Omega\)', r'<p><strong>Ansatz 1:</strong> Die ganze Schaltung wirkt auf die Quelle wie ein einziger Widerstand.</p>\[ R_{\text{ges}} = \frac{U}{I_{\text{ges}}} = \frac{18\;\text{V}}{0.60\;\text{A}} = 30\;\Omega \]<p><strong>Ansatz 2:</strong> Parallel addieren sich die Kehrwerte.</p>\[ \frac{1}{R_{\text{ges}}} = \frac{1}{R_1} + \frac{1}{R_2} \]\[ \frac{1}{R_{\text{ges}}} = \frac{1}{45\;\Omega} + \frac{1}{90\;\Omega} = \frac{1}{30\;\Omega} \]<p>Kontrolle: Parallel ist der Gesamtwiderstand immer kleiner als der kleinste einzelne. Typischer Fehler: den letzten Kehrwert vergessen.</p>', 'par(45*ohm, 90*ohm)'),
 ]),

 dict(id='ck4', abschnitt='C', kompetenz='6.2-4', stufe='kern', titel='Drei Lämpchen am selben Netzgerät', lernen='parallel', figur=schaltung(['reihe', ('A', '', 0, '0.90 A'), ['parallel', ('L', '1', 24, '0.25 A'), ('L', '2', 6 / 0.45, '0.45 A'), ('L', '3', 30, '?')]], 6, '', quelle='6.0 V'), auftrag=r'Drei verschiedene Lämpchen hängen an \(6.0\;\text{V}\). Das Amperemeter zeigt \(0.90\;\text{A}\). Durch Lämpchen 1 fliessen \(0.25\;\text{A}\), durch Lämpchen 2 \(0.45\;\text{A}\).', werte=dict(I_ges='0.90*A', I_1='0.25*A', I_2='0.45*A', I_3='(0.20*A)'), teile=[
  t(r'Welcher Strom fliesst durch Lämpchen 3?', r'\(I_3 = 0.20\;\text{A}\)', r'<p><strong>Ansatz:</strong> Knotenregel. Was in den Knoten hineinfliesst, fliesst auch wieder hinaus.</p>\[ I_{\text{ges}} = I_1 + I_2 + I_3 \]\[ I_3 = I_{\text{ges}} - I_1 - I_2 \]\[ I_3 = 0.90\;\text{A} - 0.25\;\text{A} - 0.45\;\text{A} \]\[ I_3 = 0.20\;\text{A} \]', '0.90*A - (0.45*A + 0.25*A)'),
  w(r'Welches Lämpchen hat den kleinsten Widerstand?', ('Lämpchen 1', 'Lämpchen 2', 'Lämpchen 3'), 'Lämpchen 2', r'<p>An allen liegt dieselbe Spannung. Nach \(R = \frac{U}{I}\) gehört zum grössten Strom der kleinste Widerstand.</p>', "'Lämpchen ' + min(('1', 6.0/0.25), ('2', 6.0/0.45), ('3', 6.0/0.20), key=lambda x: x[1])[0]", werte=dict(R='(24*ohm)', U='(6.0*V)', I='(0.25*A)')),
  t(r'Lämpchen 2 brennt durch, die anderen leuchten unverändert weiter. Was zeigt das Amperemeter jetzt?', r'\(I_{\text{ges}} = 0.45\;\text{A}\)', r'<p><strong>Ansatz:</strong> Der Zweig von Lämpchen 2 ist unterbrochen. An den anderen liegt weiterhin die ganze Spannung.</p>\[ I_{\text{ges}} = I_1 + I_3 \]\[ I_{\text{ges}} = 0.25\;\text{A} + 0.20\;\text{A} = 0.45\;\text{A} \]<p>In Reihe wäre es anders: Fällt ein Lämpchen aus, gehen alle aus.</p>', '0.90*A - 0.45*A', werte=dict(I_ges='0.45*A')),
 ]),

 dict(id='ck5', abschnitt='C', kompetenz='6.2-4', stufe='kern', titel='Schalter im zweiten Zweig', lernen='parallel', figur=schaltung(['parallel', ('L', '1', 10, ''), ['reihe', ('S', '', None), ('L', '2', 10, '')]], 6, '', quelle='Batterie'), auftrag=r'Zwei gleiche Lampen hängen an einer Batterie, deren Spannung sich beim Belasten nicht ändert. Zuerst ist der Schalter offen, dann schliesst du ihn. Vergleiche nachher mit vorher.', teile=[
  w(r'Lampe 1 leuchtet nachher …', HELL, 'gleich hell', r'<p>An Lampe 1 liegt vorher und nachher die ganze Batteriespannung. Strom und Helligkeit ändern sich nicht.</p>', "'gleich hell' if vergleich(6.0*V/(10*ohm), 6.0*V/(10*ohm)) == 'gleich gross' else 'heller'"),
  w(r'Der Strom durch die Batterie ist nachher …', FAKTOR, 'doppelt so gross', r'<p>Zum Strom durch Lampe 1 kommt ein gleich grosser durch Lampe 2 dazu.</p>', 'vielfach(6.0*V/par(10*ohm, 10*ohm)/(6.0*V/(10*ohm)))'),
 ]),

 dict(id='ck6', abschnitt='C', kompetenz='6.2-4', stufe='kern', titel='Drei Widerstände, eine Quelle', lernen='gemischt', figur=schaltung(['reihe', ('R', '1', 26), ['parallel', ('R', '2', 40), ('R', '3', 60)]], 20), auftrag=r'Im Schaltplan sind \(R_1 = 26\;\Omega\), \(R_2 = 40\;\Omega\) und \(R_3 = 60\;\Omega\). Die Quelle liefert \(20\;\text{V}\).', werte=dict(U='20*V', R_1='26*ohm', R_2='40*ohm', R_3='60*ohm', R_23='(24*ohm)', R_ges='(50*ohm)', I_ges='(0.40*A)', U_1='(10.4*V)', U_23='(9.6*V)', I_2='(0.24*A)', I_3='(0.16*A)'), teile=[
  t(r'Wie gross ist der Gesamtwiderstand?', r'\(R_{\text{ges}} = 50\;\Omega\)', r'<p><strong>Ansatz:</strong> Von innen nach aussen zusammenfassen: zuerst \(R_2\) und \(R_3\) parallel, dann mit \(R_1\) in Reihe.</p>\[ \frac{1}{R_{23}} = \frac{1}{40\;\Omega} + \frac{1}{60\;\Omega} = \frac{1}{24\;\Omega} \]\[ R_{23} = 24\;\Omega \]\[ R_{\text{ges}} = R_1 + R_{23} \]\[ R_{\text{ges}} = 26\;\Omega + 24\;\Omega = 50\;\Omega \]', '26*ohm + 40*ohm*(60*ohm)/(40*ohm + 60*ohm)'),
  t(r'Wie gross ist der Strom durch die Quelle?', r'\(I_{\text{ges}} = 0.40\;\text{A}\)', r'<p><strong>Ansatz:</strong> Ohmsches Gesetz für die ganze Schaltung.</p>\[ I_{\text{ges}} = \frac{U}{R_{\text{ges}}} \]\[ I_{\text{ges}} = \frac{20\;\text{V}}{50\;\Omega} = 0.40\;\text{A} \]<p>Dieser Strom fliesst auch durch \(R_1\).</p>', '20*V/(26*ohm + par(40*ohm, 60*ohm))'),
  t(r'Welche Spannung liegt an \(R_1\), welche an \(R_2\)?', r'\(U_1 = 10.4\;\text{V}\), \(U_2 = 9.6\;\text{V}\)', r'<p><strong>Ansatz:</strong> Ohmsches Gesetz für \(R_1\), dann die Maschenregel.</p>\[ U_1 = R_1 \cdot I_{\text{ges}} = 26\;\Omega \cdot 0.40\;\text{A} \]\[ U_1 = 10.4\;\text{V} \]\[ U_2 = U - U_1 = 20\;\text{V} - 10.4\;\text{V} \]\[ U_2 = 9.6\;\text{V} \]<p>An \(R_3\) liegt dieselbe Spannung wie an \(R_2\), denn sie sind parallel.</p>', '(20*V*(26/50), 20*V*(24/50))', werte=dict(U_2='9.6*V')),
  t(r'Welcher Strom fliesst durch \(R_2\), welcher durch \(R_3\)?', r'\(I_2 = 0.24\;\text{A}\), \(I_3 = 0.16\;\text{A}\)', r'<p><strong>Ansatz:</strong> Ohmsches Gesetz für jeden Zweig, mit seiner eigenen Spannung.</p>\[ I_2 = \frac{9.6\;\text{V}}{40\;\Omega} = 0.24\;\text{A} \]\[ I_3 = \frac{9.6\;\text{V}}{60\;\Omega} = 0.16\;\text{A} \]<p>Kontrolle mit der Knotenregel: Zusammen sind es \(0.40\;\text{A}\). Typischer Fehler: die ganzen \(20\;\text{V}\) einsetzen.</p>', '(20*V/par(40*ohm, 60*ohm)*(24/50)*(60/100), 20*V/par(40*ohm, 60*ohm)*(24/50)*(40/100))', werte=dict(U_2='9.6*V', U_3='9.6*V'),
    figur_loesung=schrift(schaltung(['reihe', ('R', '1', 26), ['parallel', ('R', '2', 40), ('R', '3', 60)]], 20, 'RUI'), {'400 mA': '0.40 A', '240 mA': '0.24 A', '160 mA': '0.16 A'})),
 ]),

 dict(id='ck7', abschnitt='C', kompetenz='6.2-4', stufe='kern', titel='Was zeigen die Messgeräte?', lernen='gemischt', figur=schaltung(['parallel', ['reihe', ('R', '1', 30), ['parallel', ('R', '2', 50), ('V', '', None)]], ['reihe', ('A', '', 0), ('R', '3', 120)]], 24), auftrag=r'Drei Widerstände hängen an \(24\;\text{V}\): \(R_1 = 30\;\Omega\), \(R_2 = 50\;\Omega\) und \(R_3 = 120\;\Omega\).', werte=dict(U='24*V', R_1='30*ohm', R_2='50*ohm', R_3='120*ohm', I_3='(0.20*A)', R_12='(80*ohm)', I_12='(0.30*A)', U_2='(15*V)', I_ges='(0.50*A)', R_ges='(48*ohm)'), teile=[
  t(r'Welche Stromstärke zeigt das Amperemeter?', r'\(I_3 = 0.20\;\text{A}\)', r'<p><strong>Ansatz:</strong> Das Amperemeter liegt im Zweig von \(R_3\). An diesem Zweig liegt die ganze Spannung.</p>\[ I_3 = \frac{U}{R_3} \]\[ I_3 = \frac{24\;\text{V}}{120\;\Omega} = 0.20\;\text{A} \]', '24*V/(120*ohm)'),
  t(r'Welche Spannung zeigt das Voltmeter?', r'\(U_2 = 15\;\text{V}\)', r'<p><strong>Ansatz:</strong> \(R_1\) und \(R_2\) liegen in Reihe. Durch beide fliesst derselbe Strom \(I_{12}\).</p>\[ R_{12} = R_1 + R_2 = 80\;\Omega \]\[ I_{12} = \frac{U}{R_{12}} = \frac{24\;\text{V}}{80\;\Omega} = 0.30\;\text{A} \]\[ U_2 = R_2 \cdot I_{12} \]\[ U_2 = 50\;\Omega \cdot 0.30\;\text{A} = 15\;\text{V} \]', '24*V*(50*ohm/(30*ohm + 50*ohm))'),
  t(r'Wie gross ist der Gesamtwiderstand der Schaltung?', r'\(R_{\text{ges}} = 48\;\Omega\)', r'<p><strong>Ansatz:</strong> Knotenregel, dann Spannung durch Gesamtstrom.</p>\[ I_{\text{ges}} = I_{12} + I_3 = 0.50\;\text{A} \]\[ R_{\text{ges}} = \frac{U}{I_{\text{ges}}} \]\[ R_{\text{ges}} = \frac{24\;\text{V}}{0.50\;\text{A}} = 48\;\Omega \]<p>Über die Kehrwerte von \(80\;\Omega\) und \(120\;\Omega\) kommst du auf dasselbe.</p>', 'par(30*ohm + 50*ohm, 120*ohm)',
    figur_loesung=schrift(schaltung(['parallel', ['reihe', ('R', '1', 30), ('R', '2', 50)], ('R', '3', 120)], 24, 'RUI'), {'300 mA': '0.30 A', '200 mA': '0.20 A', '500 mA': '0.50 A', '9 V': '9.0 V'})),
 ]),

 dict(id='cv1', abschnitt='C', kompetenz='6.2-4', stufe='vertiefung', titel='Was macht die dritte Lampe?', figur=schaltung(['reihe', ('L', '1', 10, ''), ['parallel', ('L', '2', 10, ''), ['reihe', ('S', '', None), ('L', '3', 10, '')]]], 6, '', quelle='Batterie'), auftrag=r'Drei gleiche Lampen sind so geschaltet, wie der Plan zeigt. Nimm an, dass die Spannung der Batterie und der Widerstand jeder Lampe immer gleich bleiben. Du schliesst den Schalter. Vergleiche nachher mit vorher.', teile=[
  w(r'Lampe 1 leuchtet nachher …', HELL, 'heller', r'<p>Mit der dritten Lampe parallel zur zweiten sinkt der Gesamtwiderstand. Der Gesamtstrom nimmt zu, und er fliesst ganz durch Lampe 1.</p>', 'heller(1)'),
  w(r'Lampe 2 leuchtet nachher …', HELL, 'dunkler', r'<p>An Lampe 1 liegt jetzt mehr Spannung, für Lampe 2 bleibt weniger. Der Gesamtstrom ist zwar grösser, aber er teilt sich auf zwei Lampen auf.</p>', 'heller(2)'),
  t(r'Wievielmal so gross wie vorher ist der Strom durch die Batterie?', r'\(1.33\)-mal so gross', r'<p><strong>Ansatz:</strong> Gleiche Spannung: Der Strom ist umgekehrt proportional zum Gesamtwiderstand. Jede Lampe hat den Widerstand \(R\).</p><p>Schalter offen, zwei Lampen in Reihe:</p>\[ R_{\text{vor}} = 2 \cdot R \]<p>Schalter zu, Lampe 2 und 3 parallel:</p>\[ R_{\text{nach}} = R + \frac{R}{2} = 1.5 \cdot R \]\[ \frac{I_{\text{nach}}}{I_{\text{vor}}} = \frac{R_{\text{vor}}}{R_{\text{nach}}} = \frac{2}{1.5} \approx 1.33 \]<p>Durch Lampe 2 fliesst davon die Hälfte, also nur noch \(0.67\)-mal so viel wie vorher.</p>', 'lampen(True)[0]/lampen(False)[0]', werte=dict(R='(10*ohm)', R_vor='(20*ohm)', R_nach='(15*ohm)', I_vor='(0.30*A)', I_nach='(0.40*A)')),
 ]),

 dict(id='cv2', abschnitt='C', kompetenz='6.2-4', stufe='vertiefung', titel='Temperaturfühler im Gewächshaus', figur=schaltung(['reihe', ('R', '1', 4000, '4.0 kΩ'), ['parallel', ('R', 'F', 6000, '?'), ('V', '', None)]], 6, '', quelle='6.0 V'), auftrag=r'Ein Heissleiter \(R_F\) misst die Temperatur: Je wärmer er ist, desto kleiner ist sein Widerstand. Er liegt mit \(R_1 = 4.0\;\text{k}\Omega\) in Reihe an \(6.0\;\text{V}\). Am Morgen zeigt das Voltmeter \(3.6\;\text{V}\).', teile=[
  t(r'Wie gross ist der Widerstand des Heissleiters am Morgen?', r'\(R_F = 6.0\;\text{k}\Omega\)', r'<p><strong>Ansatz:</strong> Das Voltmeter zeigt \(U_F\). An \(R_1\) liegt der Rest. Daraus folgt der gemeinsame Strom.</p>\[ U_1 = U - U_F = 6.0\;\text{V} - 3.6\;\text{V} \]\[ U_1 = 2.4\;\text{V} \]\[ I = \frac{U_1}{R_1} = \frac{2.4\;\text{V}}{4000\;\Omega} = 0.60\;\text{mA} \]\[ R_F = \frac{U_F}{I} \]\[ R_F = \frac{3.6\;\text{V}}{0.00060\;\text{A}} = 6000\;\Omega \]\[ R_F = 6.0\;\text{k}\Omega \]', '4.0*kohm*(3.6*V/(6.0*V - 3.6*V))', werte=dict(U='6.0*V', U_F='3.6*V', U_1='2.4*V', R_1='4000*ohm', I='0.60*mA', R_F='6000*ohm')),
  t(r'Am Mittag ist sein Widerstand auf \(2.0\;\text{k}\Omega\) gesunken. Was zeigt das Voltmeter jetzt?', r'\(U_F = 2.0\;\text{V}\)', r'<p><strong>Ansatz:</strong> Gesamtwiderstand, Strom, dann die Spannung am Heissleiter.</p>\[ R_{\text{ges}} = 4.0\;\text{k}\Omega + 2.0\;\text{k}\Omega = 6.0\;\text{k}\Omega \]\[ I = \frac{U}{R_{\text{ges}}} = \frac{6.0\;\text{V}}{6000\;\Omega} = 1.0\;\text{mA} \]\[ U_F = R_F \cdot I = 2000\;\Omega \cdot 0.0010\;\text{A} \]\[ U_F = 2.0\;\text{V} \]<p>Wird es wärmer, sinkt die Anzeige. So wird aus einer Temperatur eine Spannung, die ein Regler auswerten kann.</p>', '6.0*V*(2.0*kohm/(4.0*kohm + 2.0*kohm))', werte=dict(U='6.0*V', R_ges='6000*ohm', I='1.0*mA', R_F='2000*ohm', U_F='2.0*V')),
 ]),

 dict(id='cv3', abschnitt='C', kompetenz='6.2-4', stufe='vertiefung', titel='Dreimal derselbe Widerstand', figur=buendig([mit_titel(schaltung(b, 12, 'R', ganz=False, weit=64), f'Schaltung {i}') for i, b in enumerate(DREIBILD, 1)]), auftrag=r'In der Schublade liegen nur Widerstände zu \(90\;\Omega\). Mit je drei davon sind vier Schaltungen an \(12\;\text{V}\) aufgebaut.', teile=[
  w(r'Welche Schaltung hat den Gesamtwiderstand \(135\;\Omega\)?', SCHALTUNGEN, 'Schaltung 2', r'<p>Zwei gleiche Widerstände parallel ergeben die Hälfte. Mit dem dritten in Reihe:</p>\[ 90\;\Omega + 45\;\Omega = 135\;\Omega \]<p>Die anderen: Schaltung 1 hat \(270\;\Omega\), Schaltung 3 hat \(60\;\Omega\), Schaltung 4 hat \(30\;\Omega\).</p>', 'drei(135*ohm, 90*ohm)'),
  t(r'In welcher Schaltung fliesst durch die Quelle am meisten Strom, und wie gross ist er?', r'Schaltung 4, \(I_{\text{ges}} = 0.40\;\text{A}\)', r'<p><strong>Ansatz:</strong> Bei gleicher Spannung gehört der grösste Strom zum kleinsten Gesamtwiderstand. Das ist die Schaltung mit drei Zweigen.</p>\[ R_{\text{ges}} = \frac{R}{3} = \frac{90\;\Omega}{3} = 30\;\Omega \]\[ I_{\text{ges}} = \frac{U}{R_{\text{ges}}} = \frac{12\;\text{V}}{30\;\Omega} = 0.40\;\text{A} \]', '12*V/(90*ohm) + 12*V/(90*ohm) + 12*V/(90*ohm)', werte=dict(R='90*ohm', U='12*V', R_ges='30*ohm', I_ges='0.40*A')),
 ]),


 # ── D Energie und Leistung ───────────────────────────────────────────────────────────────────────
 dict(id='dk1', abschnitt='D', kompetenz='6.2-2, 6.2-4', stufe='kern', titel='Schild an der Kaffeemaschine', lernen='leistung', auftrag=r'Auf dem Schild einer Kaffeemaschine steht: \(230\;\text{V}\), \(1150\;\text{W}\).', werte=dict(U='230*V', P='1150*W', I='(5.0*A)', R='(46*ohm)'), teile=[
  t(r'Welcher Strom fliesst, wenn sie heizt?', r'\(I = 5.0\;\text{A}\)', r'<p><strong>Ansatz:</strong> Leistung ist Spannung mal Stromstärke, nach der Stromstärke umgestellt.</p>\[ P = U \cdot I \]\[ I = \frac{P}{U} \]\[ I = \frac{1150\;\text{W}}{230\;\text{V}} = 5.0\;\text{A} \]', '1150*W/(230*V)'),
  t(r'Wie gross ist der Widerstand der Heizung?', r'\(R = 46\;\Omega\)', r'<p><strong>Ansatz:</strong> Definition des Widerstands.</p>\[ R = \frac{U}{I} \]\[ R = \frac{230\;\text{V}}{5.0\;\text{A}} = 46\;\Omega \]', '(230*V)**2/(1150*W)'),
  w(r'Wie gross wäre die Leistung an der halben Spannung, wenn der Widerstand gleich bliebe?', FAKTOR, 'ein Viertel', r'<p>Halbe Spannung heisst auch halber Strom. Von \(P = U \cdot I\) halbieren sich beide Faktoren. An \(P = \frac{U^2}{R}\) siehst du es direkt.</p>', 'vielfach(((230*V/2)**2/(46*ohm))/((230*V)**2/(46*ohm)))'),
 ]),

 dict(id='dk2', abschnitt='D', kompetenz='6.2-2', stufe='kern', titel='Wärmelampe im Terrarium', lernen='leistung', auftrag=r'Eine Lampe mit \(60\;\text{W}\) wärmt das Terrarium jeden Tag \(12\;\text{h}\). Eine Kilowattstunde kostet \(0.28\;\text{CHF}\). Rechne mit einem Monat zu \(30\) Tagen.', teile=[
  t(r'Wie viele Kilowattstunden braucht die Lampe im Monat?', r'\(E = 21.6\;\text{kWh}\)', r'<p><strong>Ansatz:</strong> Energie ist Leistung mal Zeit. \(60\;\text{W} = 0.060\;\text{kW}\).</p>\[ E = P \cdot t \]\[ t = 30 \cdot 12\;\text{h} = 360\;\text{h} \]\[ E = 0.060\;\text{kW} \cdot 360\;\text{h} = 21.6\;\text{kWh} \]', 'sum((60*W*12*h for _ in range(29)), 60*W*12*h)', werte=dict(P='60*W', t='360*h', E='21.6*kWh')),
  t(r'Was kostet das?', r'\(6.05\;\text{CHF}\)', r'<p><strong>Ansatz:</strong> Kosten sind Energie mal Preis pro Kilowattstunde.</p>\[ 21.6\;\text{kWh} \cdot 0.28\;\text{CHF/kWh} \approx 6.05\;\text{CHF} \]', '0.28*CHF*30*(0.060*12)'),
  t(r'Welche Leistung dürfte die Lampe höchstens haben, wenn sie im Monat \(4.00\;\text{CHF}\) kosten soll?', r'\(P \approx 39.7\;\text{W}\)', r'<p><strong>Ansatz:</strong> Den Weg rückwärts gehen: zuerst die Energie, dann die Leistung.</p>\[ E = \frac{4.00\;\text{CHF}}{0.28\;\text{CHF/kWh}} \approx 14.29\;\text{kWh} \]\[ P = \frac{E}{t} = \frac{14.29\;\text{kWh}}{360\;\text{h}} \]\[ P \approx 0.0397\;\text{kW} = 39.7\;\text{W} \]', '60*W*(4.00/(0.28*21.6))', werte=dict(E='(4.00/0.28*kWh)', t='360*h', P='(4.00/0.28*kWh/(360*h))')),
 ]),

 dict(id='dk3', abschnitt='D', kompetenz='6.2-2, 6.2-5', stufe='kern', titel='Crêpes am Markt', lernen='heizung', auftrag=r'Ein Marktstand hat eine einzige Steckdose: \(230\;\text{V}\), höchstens \(10\;\text{A}\). An einer Mehrfachsteckdose hängen eine Crêpeplatte (\(1300\;\text{W}\)), eine Kühlvitrine (\(250\;\text{W}\)) und eine Lampe (\(40\;\text{W}\)).', werte=dict(U='230*V', I_max='10*A', P_max='(2300*W)', P_ges='(1590*W)'), teile=[
  t(r'Welche Leistung darf man höchstens anschliessen?', r'\(P_{\text{max}} = 2300\;\text{W}\)', r'<p><strong>Ansatz:</strong> Leistung bei der grössten erlaubten Stromstärke.</p>\[ P_{\text{max}} = U \cdot I_{\text{max}} \]\[ P_{\text{max}} = 230\;\text{V} \cdot 10\;\text{A} = 2300\;\text{W} \]<p>Eine Mehrfachsteckdose bringt mehr Plätze, aber nicht mehr Leistung.</p>', '230*V*(10*A)'),
  t(r'Welcher Strom fliesst, wenn alle drei Geräte laufen?', r'\(I_{\text{ges}} \approx 6.91\;\text{A}\)', r'<p><strong>Ansatz:</strong> Die Geräte liegen parallel. Leistungen und Ströme addieren sich.</p>\[ P_{\text{ges}} = 1300\;\text{W} + 250\;\text{W} + 40\;\text{W} \]\[ P_{\text{ges}} = 1590\;\text{W} \]\[ I_{\text{ges}} = \frac{P_{\text{ges}}}{U} = \frac{1590\;\text{W}}{230\;\text{V}} \approx 6.91\;\text{A} \]', '1300*W/(230*V) + 250*W/(230*V) + 40*W/(230*V)', werte=dict(I_ges='(1590*W/(230*V))')),
  w(r'Darf zusätzlich ein Heisswasserspender mit \(900\;\text{W}\) laufen?', JN, 'Nein', r'<p>Zusammen wären es \(2490\;\text{W}\), mehr als die erlaubten \(2300\;\text{W}\):</p>\[ \frac{2490\;\text{W}}{230\;\text{V}} \approx 10.8\;\text{A} \]<p>Steckdose und Kabel könnten zu heiss werden. Der Spender darf erst laufen, wenn die Crêpeplatte oder die Kühlvitrine aus ist.</p>', 'ja((1300*W + 250*W + 40*W + 900*W)/(230*V) < 10*A)'),
 ]),

 dict(id='dk4', abschnitt='D', kompetenz='6.2-4, 6.2-2', stufe='kern', titel='Zwei Heizfolien', lernen='lampen', auftrag=r'Zwei Heizfolien mit \(R_1 = 8.0\;\Omega\) und \(R_2 = 12\;\Omega\) sollen einen Spiegel vor dem Beschlagen schützen. Das Netzgerät liefert \(24\;\text{V}\).', werte=dict(U='24*V', R_1='8.0*ohm', R_2='12*ohm'), teile=[
  t(r'Wie gross ist die Leistung jeder Folie, wenn beide in Reihe liegen?', r'\(P_1 \approx 11.5\;\text{W}\), \(P_2 \approx 17.3\;\text{W}\)', r'<p><strong>Ansatz:</strong> In Reihe ist der Strom gemeinsam. Dazu passt \(P = R \cdot I^2\).</p>\[ I = \frac{U}{R_1 + R_2} = \frac{24\;\text{V}}{20\;\Omega} = 1.2\;\text{A} \]\[ P_1 = R_1 \cdot I^2 \]\[ P_1 = 8.0\;\Omega \cdot (1.2\;\text{A})^2 \approx 11.5\;\text{W} \]\[ P_2 = R_2 \cdot I^2 \]\[ P_2 = 12\;\Omega \cdot (1.2\;\text{A})^2 \approx 17.3\;\text{W} \]<p>In Reihe hat der grössere Widerstand die grössere Leistung.</p>', '((24*V*(8.0/20))**2/(8.0*ohm), (24*V*(12/20))**2/(12*ohm))', werte=dict(P='(11.52*W)', R='(8.0*ohm)', I='1.2*A', P_1='11.52*W', P_2='17.28*W'), probe=['P_1', 'P_2'],
    figur_loesung=schrift(schaltung(['reihe', ('R', '1', 8), ('R', '2', 12)], 24, 'RUI', ganz=False), {'8 Ω': '8.0 Ω'})),
  t(r'Wie gross ist sie, wenn beide parallel liegen?', r'\(P_1 = 72\;\text{W}\), \(P_2 = 48\;\text{W}\)', r'<p><strong>Ansatz:</strong> Parallel ist die Spannung gemeinsam. Dazu passt \(P = \frac{U^2}{R}\).</p>\[ P_1 = \frac{U^2}{R_1} = \frac{(24\;\text{V})^2}{8.0\;\Omega} = 72\;\text{W} \]\[ P_2 = \frac{U^2}{R_2} = \frac{(24\;\text{V})^2}{12\;\Omega} = 48\;\text{W} \]<p>Parallel ist es umgekehrt: Der kleinere Widerstand hat die grössere Leistung.</p>', '(24*V*(24*V/(8.0*ohm)), 24*V*(24*V/(12*ohm)))', werte=dict(P='(72*W)', R='(8.0*ohm)', P_1='72*W', P_2='48*W'),
    figur_loesung=schrift(schaltung(['parallel', ('R', '1', 8), ('R', '2', 12)], 24, 'RUI'), {'8 Ω': '8.0 Ω', '3 A': '3.0 A', '2 A': '2.0 A', '5 A': '5.0 A'})),
 ]),

 dict(id='dk5', abschnitt='D', kompetenz='6.2-3, 6.2-2', stufe='kern', titel='Licht im Festzelt', lernen='kabel', figur=f_kabel(['Verteiler', '230 V'], ['Lichtanlage', '8.0 A'], '60 m', 'Verteiler mit 230 Volt, ein 60 Meter langes Kabel mit Hinleiter und Rückleiter, am Ende die Lichtanlage mit 8.0 Ampere.'),
  auftrag=r'Vom Verteiler führt ein \(60\;\text{m}\) langes Kupferkabel zur Lichtanlage eines Festzelts. Jede der beiden Adern hat einen Querschnitt von \(2.5\;\text{mm}^2\). Es fliessen \(8.0\;\text{A}\).', werte=dict(rho='(0.017*ohm*mm**2/m)', l='(120*m)', A='2.5*mm**2', I='8.0*A', R_L='(0.816*ohm)', U_V='(0.816*8*V)', P_V='(0.816*64*W)'), teile=[
  t(r'Wie gross sind der Widerstand der Leitung und der Spannungsfall?', r'\(R_L = 0.816\;\Omega\), \(U_V \approx 6.53\;\text{V}\)', r'<p><strong>Ansatz:</strong> Hin- und Rückleiter zählen: \(l = 2 \cdot 60\;\text{m} = 120\;\text{m}\).</p>\[ R_L = \rho \cdot \frac{l}{A} \]\[ R_L = \frac{0.017\;\Omega\cdot\text{mm}^2/\text{m} \cdot 120\;\text{m}}{2.5\;\text{mm}^2} \]\[ R_L = 0.816\;\Omega \]\[ U_V = R_L \cdot I \]\[ U_V = 0.816\;\Omega \cdot 8.0\;\text{A} \approx 6.53\;\text{V} \]', '(2*draht(cu, 60*m, 2.5*mm**2), 2*8.0*A*draht(cu, 60*m, 2.5*mm**2))'),
  t(r'Welche Leistung geht im Kabel als Wärme verloren?', r'\(P_V \approx 52.2\;\text{W}\)', r'<p><strong>Ansatz:</strong> Leistung am Widerstand der Leitung, mit dem Strom gerechnet.</p>\[ P_V = R_L \cdot I^2 \]\[ P_V = 0.816\;\Omega \cdot (8.0\;\text{A})^2 \approx 52.2\;\text{W} \]<p>Typischer Fehler: \(P = \frac{U^2}{R}\) mit \(230\;\text{V}\). An der Leitung liegen nur \(6.53\;\text{V}\).</p>', '(8.0*A*2*draht(cu, 60*m, 2.5*mm**2))**2/(2*draht(cu, 60*m, 2.5*mm**2))', werte=dict(P='(0.816*64*W)', U='(6.528*V)', R='(0.816*ohm)')),
  w(r'Man nimmt ein Kabel mit doppeltem Querschnitt. Der Strom bleibt gleich. Die Verlustleistung ist dann …', FAKTOR, 'halb so gross', r'<p>Der Widerstand der Leitung halbiert sich, der Strom ändert sich nicht. Mit \(P_V = R_L \cdot I^2\) halbieren sich auch die Verluste.</p>', 'vielfach(draht(cu, 120*m, 5.0*mm**2)/draht(cu, 120*m, 2.5*mm**2))'),
 ]),

 dict(id='dv1', abschnitt='D', kompetenz='6.2-4, 6.2-2', stufe='vertiefung', titel='Heizdecke mit mehreren Stufen', auftrag=r'In einer Heizdecke liegen zwei Heizdrähte. Der Schalter legt sie einzeln, in Reihe oder parallel an \(230\;\text{V}\). Die Widerstände bleiben gleich.', werte=dict(U='230*V'), teile=[
  t(r'Beide Drähte sind gleich, einer allein hat \(40\;\text{W}\). Welche Leistung hat die Decke in Reihe, welche parallel?', r'\(P_{\text{Reihe}} = 20\;\text{W}\), \(P_{\text{par}} = 80\;\text{W}\)', r'<p><strong>Ansatz:</strong> An der festen Spannung ist \(P = \frac{U^2}{R}\).</p><p>In Reihe ist der Gesamtwiderstand doppelt so gross, die Leistung also halb so gross:</p>\[ P_{\text{Reihe}} = \frac{U^2}{2 \cdot R} = \frac{40\;\text{W}}{2} = 20\;\text{W} \]<p>Parallel arbeitet jeder Draht an der vollen Spannung:</p>\[ P_{\text{par}} = 2 \cdot \frac{U^2}{R} = 2 \cdot 40\;\text{W} = 80\;\text{W} \]<p>Zwei gleiche Drähte geben so drei Stufen: \(20\;\text{W}\), \(40\;\text{W}\) und \(80\;\text{W}\).</p>', '((230*V)**2/((230*V)**2/(40*W) + (230*V)**2/(40*W)), (230*V)**2/par((230*V)**2/(40*W), (230*V)**2/(40*W)))', werte=dict(P='40*W', R='((230*V)**2/(40*W))', P_Reihe='20*W', P_par='80*W')),
  t(r'In einem anderen Modell sind die Drähte verschieden: Einzeln haben sie \(20\;\text{W}\) und \(60\;\text{W}\). Welche Leistung hat diese Decke in Reihe?', r'\(P_{\text{Reihe}} = 15\;\text{W}\)', r'<p><strong>Ansatz:</strong> Zuerst beide Widerstände aus der Leistung bei \(230\;\text{V}\).</p>\[ R = \frac{U^2}{P} \]\[ R_1 = \frac{(230\;\text{V})^2}{20\;\text{W}} = 2645\;\Omega \]\[ R_2 = \frac{(230\;\text{V})^2}{60\;\text{W}} \approx 882\;\Omega \]\[ P_{\text{Reihe}} = \frac{U^2}{R_1 + R_2} \]\[ P_{\text{Reihe}} = \frac{(230\;\text{V})^2}{2645\;\Omega + 882\;\Omega} = 15\;\text{W} \]<p>In Reihe ist die Leistung kleiner als die des schwächeren Drahts allein.</p>', '1/(1/(20*W) + 1/(60*W))', werte=dict(P='20*W', R='((230*V)**2/(20*W))', R_1='((230*V)**2/(20*W))', R_2='((230*V)**2/(60*W))', P_Reihe='15*W')),
 ]),

 dict(id='dv2', abschnitt='D', kompetenz='6.2-2', stufe='vertiefung', titel='Ein Spülgang', auftrag=r'Das Diagramm zeigt vereinfacht die elektrische Leistung eines Geschirrspülers während eines Programms. Die Heizung läuft in den ersten und in den letzten \(20\) Minuten.',
  figur=graph([(SPUEL, BLAU, '', (0, 0))], 120, 20, 2.5, 0.5, ('t', '', 'min'), ('P', '', 'kW'), 'Leistung über der Zeit: 0 bis 20 Minuten 2 Kilowatt, 20 bis 80 Minuten 0.2 Kilowatt, 80 bis 100 Minuten 1.8 Kilowatt, danach null.'), teile=[
  t(r'Wie viel Energie braucht ein Spülgang? Die drei Leistungen sind \(2.0\;\text{kW}\), \(0.2\;\text{kW}\) und \(1.8\;\text{kW}\).', r'\(E \approx 1.47\;\text{kWh}\)', r'<p><strong>Ansatz:</strong> Energie ist Leistung mal Zeit, für jede Phase einzeln. \(20\;\text{min} = \frac{1}{3}\;\text{h}\).</p>\[ E_1 = 2.0\;\text{kW} \cdot \frac{20\;\text{min}}{60\;\text{min/h}} \approx 0.667\;\text{kWh} \]\[ E_2 = 0.2\;\text{kW} \cdot \frac{60\;\text{min}}{60\;\text{min/h}} = 0.200\;\text{kWh} \]\[ E_3 = 1.8\;\text{kW} \cdot \frac{20\;\text{min}}{60\;\text{min/h}} = 0.600\;\text{kWh} \]\[ E = E_1 + E_2 + E_3 \approx 1.47\;\text{kWh} \]<p>Im Diagramm sind das die drei Flächen unter der Linie.</p>', 'summe_waerme((2.0*kW, 20), (0.2*kW, 60), (1.8*kW, 20))', werte=dict(E_1='(2.0/3*kWh)', E_2='0.200*kWh', E_3='0.600*kWh', E='(4.4/3*kWh)'),
    figur_loesung=f_phasen()),
  t(r'Wie viel Prozent davon braucht das Gerät in den beiden Heizphasen?', r'\(86.4\;\%\)', r'<p><strong>Ansatz:</strong> Anteil ist Energie der Heizphasen durch die ganze Energie.</p>\[ E_1 + E_3 \approx 1.267\;\text{kWh} \]\[ \frac{E_1 + E_3}{E} = \frac{1.267\;\text{kWh}}{1.467\;\text{kWh}} \approx 86.4\;\% \]<p>Wer Strom sparen will, wählt also ein Programm mit tieferer Temperatur. Die Pumpe allein braucht wenig.</p>', '1 - 0.2*60/(2.0*20 + 0.2*60 + 1.8*20)', werte=dict(E_1='(2.0/3*kWh)', E_3='(0.6*kWh)', E='(4.4/3*kWh)')),
 ]),


 # ── E Gefahren und Schutz ────────────────────────────────────────────────────────────────────────
 dict(id='ek1', abschnitt='E', kompetenz='6.2-5', stufe='kern', titel='Strom durch den Körper', lernen='koerper', auftrag=r'Wechselstrom mit 50 Hz fliesst einige Sekunden lang von einer Hand über den Körper zu den Füssen. Ordne jeder Stromstärke die Wirkung zu.', teile=[
  w(r'\(5\;\text{mA}\)', WIRKUNG, 'spürbar, meist harmlos', r'<p>Ab etwa \(0.5\;\text{mA}\) spürt man den Strom. Bis rund \(10\;\text{mA}\) schadet er meist nicht. Wer dabei erschrickt, kann aber zum Beispiel von einer Leiter fallen.</p>', 'wirkung(5)'),
  w(r'\(25\;\text{mA}\)', WIRKUNG, 'Muskeln verkrampfen, Atemnot', r'<p>Von \(10\;\text{mA}\) bis rund \(40\;\text{mA}\) verkrampfen die Muskeln stark. Oft kann man nicht mehr loslassen, und der Strom fliesst weiter.</p>', 'wirkung(25)'),
  w(r'\(90\;\text{mA}\)', WIRKUNG, 'Herzkammerflimmern möglich', r'<p>Über rund \(40\;\text{mA}\) kann das Herz aus dem Takt geraten und kein Blut mehr pumpen. Das ist lebensgefährlich.</p><p>An \(230\;\text{V}\) fliessen bei einem Körperwiderstand von \(2\;\text{k}\Omega\) schon \(115\;\text{mA}\).</p>', 'wirkung(90)'),
 ]),

 dict(id='ek2', abschnitt='E', kompetenz='6.2-5', stufe='kern', titel='Was schützt wovor?', lernen='schutz', auftrag='Tippe die Schutzmassnahme an, die beschrieben ist.', teile=[
  w(r'In einem Raum laufen so viele Geräte, dass durch eine Leitung für \(16\;\text{A}\) dauernd \(28\;\text{A}\) fliessen. Alles fliesst durch den Neutralleiter zurück. Wer unterbricht?', SCHUTZ, 'Leitungsschutzschalter', r'<p>Er schützt die Leitung vor Überlast und Kurzschluss, damit sie nicht zu heiss wird. Bei dieser Überlast schaltet er nicht sofort ab, sondern nach einiger Zeit. Der FI merkt nichts, denn Hin- und Rückstrom sind gleich gross.</p>', 'schutz(28, 28, 16)'),
  w(r'Er verbindet ein Metallgehäuse mit der Erde. Bei einem Defekt führt er den Strom ab, schaltet ihn aber nicht selbst aus.', SCHUTZ, 'Schutzleiter', r'<p>Der gelb-grüne Schutzleiter gibt dem Fehlerstrom einen Weg mit kleinem Widerstand. Dadurch kann der FI oder der Leitungsschutzschalter abschalten. Im Normalbetrieb ist er stromlos.</p>', "schutz(0, 0, 0, 'leitend verbunden')"),
  w(r'Eine Stehlampe trägt das Zeichen mit zwei ineinanderliegenden Quadraten. Ihr Stecker hat nur zwei Stifte.', SCHUTZ, 'Schutzisolation', r'<p>Das Gerät ist doppelt oder verstärkt isoliert (Schutzklasse II). Bei einem einzelnen Isolationsfehler entsteht aussen keine gefährliche Berührungsspannung. Darum braucht es keinen Schutzleiter.</p><p>Mit beschädigtem Gehäuse gilt das nicht mehr. Dann wird es gefährlich.</p>', "schutz(0, 0, 0, 'doppelt isoliert')"),
 ]),

 dict(id='ek4', abschnitt='E', kompetenz='6.2-5', stufe='kern', titel='Feuchtigkeit in der Tauchpumpe', lernen='schutz', figur=f_pumpe(), auftrag=r'In den Motor M einer Tauchpumpe ist Wasser eingedrungen. Ein Teil des Stroms gelangt auf das Metallgehäuse. Der Plan zeigt die Stromstärken in diesem Augenblick. Der FI hat einen Nennfehlerstrom von \(30\;\text{mA}\).', teile=[
  w(r'Schaltet der FI ab?', JN, 'Ja', r'<p>Im Neutralleiter fehlen \(0.04\;\text{A}\), das sind \(40\;\text{mA}\). Der Unterschied ist grösser als \(30\;\text{mA}\).</p>', 'fi(2.64*A, 2.60*A)'),
  w(r'Auf welchem Weg fliesst der fehlende Strom zur Quelle zurück?', ('über den Schutzleiter', 'über den Neutralleiter', 'gar nicht'), 'über den Schutzleiter', r'<p>Vom Gehäuse führt der Schutzleiter PE zum geerdeten Punkt der Quelle. Strom geht nie verloren, der Stromkreis ist immer geschlossen.</p>', "'über den Schutzleiter' if 2.64 - 2.60 > 0 else 'über den Neutralleiter'"),
  w(r'Eine zweite Pumpe mit demselben Fehler steht zum Prüfen auf einem trockenen, isolierenden Tisch. Ihr Schutzleiter ist unterbrochen, niemand berührt sie. Schaltet der FI jetzt ab?', JN, 'Nein', r'<p>Ohne Schutzleiter hat der Strom hier keinen Weg zur Erde. Hin- und Rückstrom sind gleich gross. Das Gehäuse steht aber unter Spannung.</p><p>Erst wenn es jemand berührt, der Kontakt zur Erde hat, fliesst ein Fehlerstrom, und zwar durch diesen Menschen. Mit Schutzleiter schaltet der FI vorher ab.</p>', 'fi(2.60*A, 2.60*A)'),
  w(r'Bei einer dritten Pumpe ist das Wasser in die Anschlussdose gelaufen. Dort fliessen \(0.10\;\text{A}\) direkt vom Aussenleiter zum Neutralleiter, zur Erde fliesst nichts. Schaltet der FI ab?', JN, 'Nein', r'<p>Auch dieser Strom kehrt ganz durch den Neutralleiter zurück. Der FI vergleicht nur Hin- und Rückstrom, und die sind gleich gross.</p><p>Dasselbe gilt, wenn ein Mensch beide Leiter zugleich berührt und keinen Kontakt zur Erde hat: Für den FI ist er ein gewöhnliches Gerät. Der FI schützt also nicht in jedem Fall.</p>', 'fi(2.60*A + 0.10*A, 2.60*A + 0.10*A)'),
 ]),

 dict(id='ek5', abschnitt='E', kompetenz='6.2-5', stufe='kern', titel='Richtig helfen', lernen='koerper', auftrag=r'In einer Werkstatt hält jemand ein beschädigtes Kabel mit \(230\;\text{V}\) in der Hand und kann nicht mehr loslassen.', teile=[
  w(r'Was tust du zuerst?', ('Strom abschalten', 'Die Person wegziehen', 'Notruf 144 und Herzdruckmassage'), 'Strom abschalten', r'<p>Leitungsschutzschalter ausschalten oder Stecker ziehen. Berühre die Person nicht, solange sie am Strom hängt. Wer sie anfasst, wird selbst Teil des Stromkreises.</p><p>Kannst du nicht abschalten, berühre sie trotzdem nicht und wähle den Notruf 144. Bei Hochspannung (Bahn, Freileitung) musst du Abstand halten: Dort können nur die Betreiber abschalten.</p>', 'zuerst(True, True)'),
  w(r'Der Strom ist abgeschaltet. Die Person ist bewusstlos und atmet nicht normal. Was tust du?', ('Abwarten, ob sie aufwacht', 'Sie allein lassen und Hilfe suchen', 'Notruf 144 und Herzdruckmassage'), 'Notruf 144 und Herzdruckmassage', r'<p>Alarmiere den Notruf 144 und beginne sofort mit der Herzdruckmassage, wenn jemand bewusstlos ist oder nicht normal atmet.</p><p>Nach jedem Stromunfall gehört die Person in ärztliche Abklärung, auch ohne Beschwerden: Herzrhythmusstörungen können verzögert auftreten, und Verbrennungen im Körperinnern sieht man von aussen nicht.</p>', 'zuerst(False, False)'),
 ]),


 # ── Anwendungsaufgaben ───────────────────────────────────────────────────────────────────────────
 dict(id='w1', abschnitt='', kompetenz='6.2-2', stufe='anwendung', niveau='einfach', titel='Laubbläser', auftrag=r'Ein Laubbläser hat einen Akku mit \(36\;\text{V}\) und \(5.0\;\text{Ah}\). Mit vollem Akku läuft er \(20\;\text{min}\) lang.', teile=[
  t(r'Wie viele Kilowattstunden sind im vollen Akku gespeichert?', r'\(E = 0.18\;\text{kWh}\)', r'<p><strong>Ansatz:</strong> Spannung ist Energie pro Ladung, nach der Energie umgestellt.</p>\[ E = U \cdot Q \]\[ E = 36\;\text{V} \cdot 5.0\;\text{Ah} = 180\;\text{Wh} \]\[ E = 0.18\;\text{kWh} \]', '36*V*(5.0*Ah/(20*minute))*(20*minute)', werte=dict(U='36*V', Q='5.0*Ah', E='180*Wh')),
  t(r'Wie gross sind die mittlere Leistung und die mittlere Stromstärke?', r'\(P = 540\;\text{W}\), \(I = 15\;\text{A}\)', r'<p><strong>Ansatz:</strong> Leistung ist Energie pro Zeit. \(20\;\text{min} = \frac{1}{3}\;\text{h}\).</p>\[ P = \frac{E}{t} \]\[ P = \frac{180\;\text{Wh}}{\frac{1}{3}\;\text{h}} = 540\;\text{W} \]\[ I = \frac{P}{U} = \frac{540\;\text{W}}{36\;\text{V}} = 15\;\text{A} \]<p>Kontrolle: \(5.0\;\text{Ah}\) in einem Drittel einer Stunde sind \(15\;\text{A}\).</p>', '(36*V*(5.0*Ah/(20*minute)), 5.0*Ah/(20*minute))', werte=dict(E='180*Wh', t='20*minute', P='540*W', U='36*V', I='15*A')),
 ]),

 dict(id='w2', abschnitt='', kompetenz='6.2-2, 6.2-4', stufe='anwendung', niveau='einfach', titel='Eine Nacht auf dem Segelschiff', figur=knapp(schaltung(['parallel', ('L', '', 14.4, 'Mastlampe|10 W'), ('R', '', 3.2, 'Kühlbox|45 W'), ('R', '', 28.8, 'Funkgerät|5.0 W')], 12, '')), auftrag=r'Das Bordnetz eines Segelschiffs hat \(12\;\text{V}\). In der Nacht laufen parallel eine Lampe am Mast (\(10\;\text{W}\)), eine Kühlbox (\(45\;\text{W}\)) und ein Funkgerät (\(5.0\;\text{W}\)). Die Batterie fasst \(90\;\text{Ah}\), davon soll höchstens die Hälfte entnommen werden.', teile=[
  t(r'Welchen Strom liefert die Batterie?', r'\(I_{\text{ges}} = 5.0\;\text{A}\)', r'<p><strong>Ansatz:</strong> Parallel addieren sich die Leistungen.</p>\[ P_{\text{ges}} = 10\;\text{W} + 45\;\text{W} + 5.0\;\text{W} = 60\;\text{W} \]\[ I_{\text{ges}} = \frac{P_{\text{ges}}}{U} \]\[ I_{\text{ges}} = \frac{60\;\text{W}}{12\;\text{V}} = 5.0\;\text{A} \]', '10*W/(12*V) + 45*W/(12*V) + 5.0*W/(12*V)', werte=dict(U='12*V', P_ges='60*W', I_ges='5.0*A')),
  t(r'Wie lange reicht die Batterie?', r'\(t = 9.0\;\text{h}\)', r'<p><strong>Ansatz:</strong> Ladung ist Stromstärke mal Zeit. Verfügbar ist die Hälfte von \(90\;\text{Ah}\).</p>\[ Q = \frac{90\;\text{Ah}}{2} = 45\;\text{Ah} \]\[ t = \frac{Q}{I_{\text{ges}}} \]\[ t = \frac{45\;\text{Ah}}{5.0\;\text{A}} = 9.0\;\text{h} \]<p>Für eine Nacht reicht das knapp.</p>', '(90*Ah*(12*V)/2)/(10*W + 45*W + 5.0*W)', werte=dict(Q='45*Ah', I_ges='5.0*A', t='9.0*h')),
 ]),

 dict(id='w3', abschnitt='', kompetenz='6.2-2', stufe='anwendung', niveau='mittel', titel='Neues Flutlicht', auftrag=r'Ein Sportplatz wird von \(8\) alten Scheinwerfern mit je \(2.0\;\text{kW}\) beleuchtet. LED-Scheinwerfer geben gleich viel Licht und brauchen je \(0.70\;\text{kW}\). Das Licht brennt \(600\;\text{h}\) im Jahr, eine Kilowattstunde kostet \(0.25\;\text{CHF}\).', teile=[
  t(r'Wie viele Kilowattstunden spart der Verein im Jahr, wenn er alle Scheinwerfer ersetzt?', r'\(\Delta E = 6240\;\text{kWh}\)', r'<p><strong>Ansatz:</strong> Zuerst die Leistung, die wegfällt, dann mal die Zeit.</p>\[ \Delta P = 8 \cdot (2.0\;\text{kW} - 0.70\;\text{kW}) \]\[ \Delta P = 10.4\;\text{kW} \]\[ \Delta E = \Delta P \cdot t \]\[ \Delta E = 10.4\;\text{kW} \cdot 600\;\text{h} = 6240\;\text{kWh} \]', '8*2.0*kW*600*h - 8*0.70*kW*600*h', werte=dict(DP='10.4*kW', t='600*h', DE='6240*kWh'), genau=True),
  t(r'Der Umbau kostet \(14\,000\;\text{CHF}\). Nach wie vielen Jahren ist er durch die Einsparung bezahlt?', r'nach etwa \(9.0\) Jahren', r'<p><strong>Ansatz:</strong> Einsparung pro Jahr berechnen und die Kosten dadurch teilen.</p>\[ 6240\;\text{kWh} \cdot 0.25\;\text{CHF/kWh} = 1560\;\text{CHF} \]\[ \frac{14\,000\;\text{CHF}}{1560\;\text{CHF}} \approx 9.0 \]<p>Nicht gerechnet sind Zinsen, Unterhalt und Änderungen des Strompreises.</p>', '14000/(0.25*8*(2.0 - 0.70)*600)'),
 ]),

 dict(id='w4', abschnitt='', kompetenz='6.2-3, 6.2-2', stufe='anwendung', niveau='mittel', titel='Heizkabel im Frühbeet', auftrag=r'Im Boden eines Frühbeets liegt ein isoliertes Heizkabel. Es soll an \(230\;\text{V}\) eine Leistung von \(250\;\text{W}\) haben. Der Heizdraht besteht aus Konstantan und hat \(0.40\;\text{mm}\) Durchmesser.', werte=dict(U='230*V', P='250*W', d='0.40*mm', rho='(0.49*ohm*mm**2/m)', R='((230*V)**2/(250*W))', A='pi*(0.40*mm)**2/4'), teile=[
  t(r'Welchen Widerstand muss der Draht haben?', r'\(R \approx 212\;\Omega\)', r'<p><strong>Ansatz:</strong> Leistung mit Spannung und Widerstand, nach dem Widerstand umgestellt.</p>\[ P = \frac{U^2}{R} \]\[ R = \frac{U^2}{P} \]\[ R = \frac{(230\;\text{V})^2}{250\;\text{W}} \approx 212\;\Omega \]', '230*V/(250*W/(230*V))'),
  t(r'Wie lang muss er sein?', r'\(l \approx 54.3\;\text{m}\)', r'<p><strong>Ansatz:</strong> Widerstand eines Leiters, nach der Länge umgestellt. Für Konstantan ist \(\rho = 0.49\;\Omega\cdot\text{mm}^2/\text{m}\).</p>\[ A = \frac{\pi \cdot d^2}{4} \]\[ A = \frac{\pi \cdot (0.40\;\text{mm})^2}{4} \approx 0.1257\;\text{mm}^2 \]\[ l = \frac{R \cdot A}{\rho} \]\[ l = \frac{211.6\;\Omega \cdot 0.1257\;\text{mm}^2}{0.49\;\Omega\cdot\text{mm}^2/\text{m}} \]\[ l \approx 54.3\;\text{m} \]', '(230*V)**2/(250*W)/(konst/rund(0.40*mm))', werte=dict(l='(211.6*pi*0.04/0.49*m)')),
  w(r'Auf der Packung steht: «Nicht kürzen!» Wie gross wäre die Leistung eines Kabels mit halber Länge an derselben Spannung?', FAKTOR, 'doppelt so gross', r'<p>Halbe Länge heisst halber Widerstand, und mit \(P = \frac{U^2}{R}\) doppelte Leistung. Sie verteilt sich erst noch auf die halbe Länge: Jeder Meter gibt viermal so viel Wärme ab. Der Draht überhitzt, es kann brennen.</p>', 'vielfach(((230*V)**2/draht(konst, 27*m, 0.1257*mm**2))/((230*V)**2/draht(konst, 54*m, 0.1257*mm**2)))'),
 ]),

 dict(id='w5', abschnitt='', kompetenz='6.2-3, 6.2-2', stufe='anwendung', niveau='anspruchsvoll', titel='Pumpe auf der Alp', figur=f_kabel(['Solar', '48 V'], ['Pumpe', '6.0 A'], '130 m', 'Solaranlage mit 48 Volt, ein 130 Meter langes Kabel mit Hinleiter und Rückleiter, am Ende die Wasserpumpe mit 6.0 Ampere.'),
  auftrag=r'Eine Solaranlage mit \(48\;\text{V}\) versorgt eine Wasserpumpe, die \(130\;\text{m}\) entfernt ist. Jede der beiden Adern des Kupferkabels hat einen Querschnitt von \(4.0\;\text{mm}^2\). Es fliessen \(6.0\;\text{A}\).', werte=dict(U='48*V', l='(260*m)', A='4.0*mm**2', I='6.0*A', rho='(0.017*ohm*mm**2/m)', R_L='(1.105*ohm)', U_V='6.63*V'), teile=[
  t(r'Welche Spannung liegt an der Pumpe?', r'\(U_P \approx 41.4\;\text{V}\)', r'<p><strong>Ansatz:</strong> Spannung der Quelle minus Spannungsfall in Hin- und Rückleiter, zusammen \(l = 260\;\text{m}\).</p>\[ R_L = \rho \cdot \frac{l}{A} \]\[ R_L = \frac{0.017\;\Omega\cdot\text{mm}^2/\text{m} \cdot 260\;\text{m}}{4.0\;\text{mm}^2} \]\[ R_L = 1.105\;\Omega \]\[ U_V = R_L \cdot I \]\[ U_V = 1.105\;\Omega \cdot 6.0\;\text{A} = 6.63\;\text{V} \]\[ U_P = 48\;\text{V} - 6.63\;\text{V} \approx 41.4\;\text{V} \]', '48*V - 2*6.0*A*draht(cu, 130*m, 4.0*mm**2)', werte=dict(U_P='((48 - 6.63)*V)'),
    figur_loesung=schrift(schaltung(['reihe', ('R', 'L', 1.105), ('R', 'P', 41.37 / 6, 'Pumpe|41.4 V')], 48, 'RU'), {'1.1 Ω': '1.105 Ω'}, {'41.4 V': BLAU})),
  t(r'Wie viel Prozent der Leistung gehen im Kabel verloren?', r'\(13.8\;\%\)', r'<p><strong>Ansatz:</strong> Verlustleistung durch die Leistung, welche die Quelle abgibt.</p>\[ P_{\text{zu}} = U \cdot I = 48\;\text{V} \cdot 6.0\;\text{A} = 288\;\text{W} \]\[ P_V = U_V \cdot I = 6.63\;\text{V} \cdot 6.0\;\text{A} \]\[ P_V \approx 39.8\;\text{W} \]\[ \frac{P_V}{P_{\text{zu}}} = \frac{39.78\;\text{W}}{288\;\text{W}} \approx 13.8\;\% \]<p>Weil der Strom überall gleich ist, genügt auch das Verhältnis der Spannungen.</p>', '6.0*A*2*draht(cu, 130*m, 4.0*mm**2)/(48*V)', werte=dict(P_zu='288*W', P_V='(39.78*W)'),
    figur_loesung=fluss(('Solaranlage', 288), [('Pumpe', 248.2), ('Kabel', 39.8)], einheit='W')),
  t(r'Der Spannungsfall soll bei \(6.0\;\text{A}\) höchstens \(2.4\;\text{V}\) betragen. Welchen Querschnitt braucht jede Ader mindestens?', r'\(A \approx 11.1\;\text{mm}^2\)', r'<p><strong>Ansatz:</strong> Aus dem Spannungsfall folgt der erlaubte Widerstand, daraus der Querschnitt.</p>\[ R_L = \frac{U_V}{I} = \frac{2.4\;\text{V}}{6.0\;\text{A}} = 0.40\;\Omega \]\[ A = \frac{\rho \cdot l}{R_L} \]\[ A = \frac{0.017\;\Omega\cdot\text{mm}^2/\text{m} \cdot 260\;\text{m}}{0.40\;\Omega} \]\[ A \approx 11.1\;\text{mm}^2 \]<p>Das ist fast dreimal so viel Kupfer. Bei kleinen Spannungen sind lange Leitungen teuer.</p>', '4.0*mm**2*(2*6.0*A*draht(cu, 130*m, 4.0*mm**2)/(2.4*V))', werte=dict(U_V='2.4*V', R_L='(0.40*ohm)', A='11.05*mm**2'), probe=['A']),
 ]),

 dict(id='w6', abschnitt='', kompetenz='6.2-4, 6.2-5', stufe='anwendung', niveau='anspruchsvoll', titel='Der Boiler heizt langsamer', figur=netz(schaltung(['reihe', ('R', 'K', 1.75, 'Klemme|?'), ('R', 'B', 27, 'Boiler|216 V')], 230, '', weit=108)),
  auftrag=r'Der Boiler eines Ferienhauses braucht plötzlich länger als früher. Eine Elektrikerin findet in der Zuleitung eine lockere Klemme. Während der Boiler heizt, misst sie vor der Klemme \(230\;\text{V}\) und am Boiler nur \(216\;\text{V}\). Es fliessen \(8.0\;\text{A}\). Der Widerstand der übrigen Leitung ist vernachlässigbar, jener des Boilers bleibt immer gleich.', werte=dict(U='230*V', U_B='216*V', U_K='(14*V)', I='8.0*A', R_K='(1.75*ohm)', R_B='(27*ohm)', P_K='(112*W)', P_B='(1728*W)'), teile=[
  t(r'Wie gross sind der Widerstand der Klemme und die Leistung, die an ihr entsteht?', r'\(R_K = 1.75\;\Omega\), \(P_K = 112\;\text{W}\)', r'<p><strong>Ansatz:</strong> Klemme und Boiler liegen in Reihe. Die fehlende Spannung liegt an der Klemme.</p>\[ U_K = U - U_B \]\[ U_K = 230\;\text{V} - 216\;\text{V} = 14\;\text{V} \]\[ R_K = \frac{U_K}{I} = \frac{14\;\text{V}}{8.0\;\text{A}} = 1.75\;\Omega \]\[ P_K = U_K \cdot I \]\[ P_K = 14\;\text{V} \cdot 8.0\;\text{A} = 112\;\text{W} \]<p>Diese Wärme entsteht auf kleiner Fläche, die Klemme wird sehr heiss. Typischer Fehler: die Stromstärke mit \(230\;\text{V}\) multiplizieren.</p>', '(230*V/(8.0*A) - 216*V/(8.0*A), 230*V*(8.0*A) - 216*V*(8.0*A))',
    figur_loesung=netz(schaltung(['reihe', ('R', 'K', 1.75), ('R', 'B', 27)], 230, 'RU'))),
  t(r'Wie viel Prozent der normalen Leistung hat der Boiler noch?', r'\(88.2\;\%\)', r'<p><strong>Ansatz:</strong> Der Widerstand \(R_B\) bleibt gleich. Mit \(P = \frac{U^2}{R}\) lassen sich die Leistungen vergleichen. Normal liegen \(230\;\text{V}\) am Boiler.</p>\[ R_B = \frac{U_B}{I} = \frac{216\;\text{V}}{8.0\;\text{A}} = 27\;\Omega \]\[ P_{\text{vor}} = \frac{(230\;\text{V})^2}{27\;\Omega} \approx 1959\;\text{W} \]\[ P_{\text{nach}} = \frac{(216\;\text{V})^2}{27\;\Omega} = 1728\;\text{W} \]\[ \frac{P_{\text{nach}}}{P_{\text{vor}}} = \frac{1728\;\text{W}}{1959\;\text{W}} \approx 88.2\;\% \]<p>Darum dauert das Aufheizen länger. Kürzer geht es ohne \(R_B\): Teile \(216\;\text{V}\) durch \(230\;\text{V}\) und quadriere.</p>', '(216/230)**2', werte=dict(U='(216*V)', P='(1728*W)', R='(27*ohm)', P_vor='(230**2/27*W)', P_nach='1728*W')),
  w(r'Der Stromkreis ist mit einem Leitungsschutzschalter (\(13\;\text{A}\)) und einem FI (\(30\;\text{mA}\)) geschützt. Was schaltet ab?', ('der Leitungsschutzschalter', 'der FI', 'keiner von beiden'), 'keiner von beiden', r'<p>Der Strom ist sogar etwas kleiner als normal und weit unter \(13\;\text{A}\). Er fliesst auch ganz durch den Neutralleiter zurück. Beide Schalter bemerken nichts, obwohl die heisse Klemme einen Brand auslösen kann.</p><p>Bei Brandgeruch oder verfärbten Dosen und Steckern gilt darum: Leitungsschutzschalter ausschalten und eine Fachperson rufen.</p>', "'der Leitungsschutzschalter' if 8.0*A > 13*A else 'der FI' if fi(8.0*A, 8.0*A) == 'Ja' else 'keiner von beiden'"),
 ]),


 # ── Zusatzaufgaben ───────────────────────────────────────────────────────────────────────────────
 dict(id='z1', abschnitt='', kompetenz='6.2-3, 6.2-2', stufe='zusatz', titel='Leitung zur Sendeanlage', auftrag=r'Eine Leitung führt zu einer Sendeanlage auf einem Gipfel. Hin- und Rückleiter haben zusammen \(4.0\;\Omega\). Unten werden \(12\;\text{kW}\) eingespeist. Rechne wie mit Gleichstrom.', werte=dict(P='12*kW', R_L='4.0*ohm'), teile=[
  t(r'Wie viel Prozent der eingespeisten Leistung gehen verloren, wenn unten \(400\;\text{V}\) anliegen?', r'\(30\;\%\)', r'<p><strong>Ansatz:</strong> Zuerst der Strom aus Leistung und Spannung, dann die Verluste in der Leitung.</p>\[ I = \frac{P}{U} = \frac{12\,000\;\text{W}}{400\;\text{V}} = 30\;\text{A} \]\[ P_V = R_L \cdot I^2 \]\[ P_V = 4.0\;\Omega \cdot (30\;\text{A})^2 = 3600\;\text{W} \]\[ \frac{P_V}{P} = \frac{3600\;\text{W}}{12\,000\;\text{W}} = 30\;\% \]', '4.0*ohm*(12*kW)/(400*V)**2', werte=dict(U='400*V', I='30*A', P_V='3600*W')),
  t(r'Leite eine Formel für die Verlustleistung aus \(P\), \(U\) und \(R_L\) her. Wie viele Watt gehen bei \(8.0\;\text{kV}\) verloren?', r'\(P_V = \frac{R_L \cdot P^2}{U^2}\), \(P_V = 9.0\;\text{W}\)', r'<p><strong>Ansatz:</strong> Den Strom \(I = \frac{P}{U}\) in \(P_V = R_L \cdot I^2\) einsetzen.</p>\[ P_V = R_L \cdot \left(\frac{P}{U}\right)^2 = \frac{R_L \cdot P^2}{U^2} \]\[ P_V = \frac{4.0\;\Omega \cdot (12\,000\;\text{W})^2}{(8000\;\text{V})^2} = 9.0\;\text{W} \]<p>Die Spannung ist \(20\)-mal so gross, die Verluste sind \(400\)-mal kleiner. Darum überträgt man Energie über weite Strecken mit Hochspannung.</p>', '(None, 4.0*ohm*(12*kW/(8.0*kV))**2)', werte=dict(U='8000*V', I='(1.5*A)', P_V='9.0*W')),
 ]),

 dict(id='z2', abschnitt='', kompetenz='6.2-4', stufe='zusatz', titel='Lauter gleiche Widerstände', auftrag=r'Mehrere gleiche Widerstände \(R\) werden zuerst alle in Reihe geschaltet, dann alle parallel. In Reihe misst man \(150\;\Omega\), parallel \(6.0\;\Omega\).', werte=dict(n='(5)', R='(30*ohm)', R_Reihe='150*ohm', R_par='6.0*ohm'), teile=[
  t(r'Wie viele Widerstände sind es, und wie gross ist jeder?', r'\(n = 5\), \(R = 30\;\Omega\)', r'<p><strong>Ansatz:</strong> Für \(n\) gleiche Widerstände die beiden Gesamtwiderstände aufschreiben.</p>\[ R_{\text{Reihe}} = n \cdot R \]\[ R_{\text{par}} = \frac{R}{n} \]<p>Dividiert man die Gleichungen, fällt \(R\) weg:</p>\[ \frac{R_{\text{Reihe}}}{R_{\text{par}}} = n^2 = \frac{150\;\Omega}{6.0\;\Omega} = 25 \]\[ n = 5 \]\[ R = \frac{R_{\text{Reihe}}}{n} = \frac{150\;\Omega}{5} = 30\;\Omega \]', 'next((k, 150*ohm/k) for k in range(1, 50) if abs((150*ohm/k/k).v - (6.0*ohm).v) < 1e-9)', genau=True),
  t(r'Wievielmal so viel Leistung gibt dieselbe Batterie an die parallele Schaltung ab wie an die Reihenschaltung?', r'\(25\)-mal so viel', r'<p><strong>Ansatz:</strong> Bei gleicher Spannung ist \(P = \frac{U^2}{R_{\text{ges}}}\). Die Leistung ist umgekehrt proportional zum Gesamtwiderstand.</p>\[ \frac{P_{\text{par}}}{P_{\text{Reihe}}} = \frac{R_{\text{Reihe}}}{R_{\text{par}}} = \frac{150\;\Omega}{6.0\;\Omega} = 25 \]<p>Allgemein ist es der Faktor \(n^2\).</p>', '(1/(6.0*ohm))/(1/(150*ohm))', werte=dict(P='((9*V)**2/(150*ohm))', U='(9*V)', R_ges='(150*ohm)', P_par='((9*V)**2/(6.0*ohm))', P_Reihe='((9*V)**2/(150*ohm))')),
 ]),

 dict(id='z3', abschnitt='', kompetenz='6.2-4', stufe='zusatz', titel='Zwei unbekannte Widerstände', auftrag=r'In einem Kästchen liegen zwei Widerstände. Du kannst sie in Reihe oder parallel schalten und jeweils den Gesamtwiderstand messen.', teile=[
  t(r'In Reihe misst du \(80\;\Omega\), parallel \(15\;\Omega\). Wie gross sind die beiden Widerstände?', r'\(R_1 = 20\;\Omega\), \(R_2 = 60\;\Omega\)', r'<p><strong>Ansatz:</strong> Zwei Gleichungen für zwei Unbekannte.</p>\[ R_1 + R_2 = 80\;\Omega \]\[ \frac{R_1 \cdot R_2}{R_1 + R_2} = 15\;\Omega \]<p>Aus der zweiten folgt das Produkt:</p>\[ R_1 \cdot R_2 = 15\;\Omega \cdot 80\;\Omega = 1200\;\Omega^2 \]<p>Mit \(R_2 = 80\;\Omega - R_1\) entsteht eine quadratische Gleichung für \(R_1\) (in Ohm):</p>\[ R_1^2 - 80\;\Omega \cdot R_1 + 1200\;\Omega^2 = 0 \]\[ R_1 = \frac{80\;\Omega - \sqrt{(80\;\Omega)^2 - 4 \cdot 1200\;\Omega^2}}{2} \]\[ R_1 = \frac{80\;\Omega - 40\;\Omega}{2} = 20\;\Omega \]<p>Die zweite Lösung \(60\;\Omega\) ist der andere Widerstand.</p>', 'paar_aus(80*ohm, 15*ohm)', werte=dict(R_1='20*ohm', R_2='60*ohm')),
  w(r'Bei einem anderen Kästchen notiert jemand in Reihe \(80\;\Omega\) und parallel \(25\;\Omega\). Ist das möglich?', JN, 'Nein', r'<p>Das Produkt müsste \(2000\;\Omega^2\) sein. Unter der Wurzel stünde dann eine negative Zahl:</p>\[ (80\;\Omega)^2 - 4 \cdot 2000\;\Omega^2 = -1600\;\Omega^2 \]<p>Mit der Summe \(80\;\Omega\) wird der Wert parallel höchstens \(20\;\Omega\), nämlich bei zwei gleichen Widerständen. Er ist nie mehr als ein Viertel des Werts in Reihe.</p>', 'ja(paar_aus(80*ohm, 25*ohm))'),
 ]),

 dict(id='z4', abschnitt='', kompetenz='6.2-4, 6.2-2', stufe='zusatz', titel='Möglichst viel Leistung', figur=schrift(schaltung(['reihe', ('R', 'V', 6), ('R', '', 6, 'R = ?')], 12, 'R'), {'6 Ω': '6.0 Ω'}), auftrag=r'An \(12\;\text{V}\) liegen ein fester Widerstand \(R_V = 6.0\;\Omega\) und ein einstellbarer Widerstand \(R\) in Reihe. Gesucht ist die Leistung \(P\) am einstellbaren Widerstand.', werte=dict(U='12*V', R_V='6.0*ohm'), teile=[
  t(r'Bei welchen beiden Werten von \(R\) ist \(P = 4.5\;\text{W}\)?', r'\(2.0\;\Omega\) und \(18\;\Omega\)', r'<p><strong>Ansatz:</strong> Strom der Reihenschaltung in \(P = R \cdot I^2\) einsetzen.</p>\[ I = \frac{U}{R + R_V} \]\[ P = \frac{R \cdot U^2}{(R + R_V)^2} \]<p>Schreib \(x\) für den Zahlenwert von \(R\) in Ohm:</p>\[ 4.5 \cdot (x + 6.0)^2 = 144 \cdot x \]<p>Durch \(4.5\) teilen und ausmultiplizieren:</p>\[ x^2 + 12 \cdot x + 36 = 32 \cdot x \]\[ x^2 - 20 \cdot x + 36 = 0 \]\[ x = \frac{20 - \sqrt{20^2 - 4 \cdot 36}}{2} = 2.0 \]<p>Mit dem Pluszeichen vor der Wurzel erhältst du die zweite Lösung \(18\).</p>', 'teilerstrom(4.5*W)', werte=dict(P='4.5*W', I='(1.5*A)', R='(2.0*ohm)', x='2.0')),
  t(r'Wie gross kann \(P\) höchstens werden, und bei welchem \(R\)?', r'\(P_{\text{max}} = 6.0\;\text{W}\), \(R = 6.0\;\Omega\)', r'<p><strong>Ansatz:</strong> Dieselbe Gleichung, jetzt mit \(p\) für den Zahlenwert der Leistung in Watt.</p>\[ p \cdot (x + 6.0)^2 = 144 \cdot x \]\[ p \cdot x^2 + (12 \cdot p - 144) \cdot x + 36 \cdot p = 0 \]<p>Eine Lösung gibt es nur, solange unter der Wurzel nichts Negatives steht. Bei der grössten Leistung steht dort null:</p>\[ (12 \cdot p - 144)^2 - 144 \cdot p^2 = 0 \]\[ 20\,736 - 3456 \cdot p = 0 \]\[ p = 6.0 \]\[ x = \frac{144 - 12 \cdot p}{2 \cdot p} = 6.0 \]<p>Die Leistung ist am grössten, wenn beide Widerstände gleich gross sind. Mit einem kleineren \(R\) liegt zu wenig Spannung daran, mit einem grösseren fliesst zu wenig Strom.</p>', '(hoechstens()[0]*W, hoechstens()[1]*ohm)', werte=dict(P_max='(6.0*W)', R='(6.0*ohm)', x='6.0', p='6.0')),
 ]),
]
