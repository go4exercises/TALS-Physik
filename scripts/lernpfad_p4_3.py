r"""Lernpfad 4.3 Energie: nur die Aufgaben. Darstellung: scripts/build-lernpfade.py, Figuren: scripts/lernpfad_figuren.py und
scripts/lernpfad_bild.py, Nachrechnung: scripts/verify_lernpfade.py. Felder je Aufgabe und Teil: Kopf von lernpfad_p4_2.py.

Massstab für das Niveau sind der RLP-BM (4.3-1 bis 4.3-6) und die Berufsmaturitätsprüfungen. 4.3-1 und 4.3-5 sind beschreibende
Kompetenzen: antippen, zuordnen, kurz begründen, keine eigenen Rechenaufgaben.
Eigene Aufgaben: Nichts aus Lehrbüchern oder Sammlungen übernehmen (öffentliches Repo) und keine Zahlen aus Themenseite,
Leitprogramm, Präsentation oder Kompetenzmatrix wiederholen.

Notation wie Themenseite und Präsentation: W Arbeit, W_R Reibungsarbeit, W_Motor, E_pot, E_kin, E_zu, E_nutz. Die Spannenergie
heisst dort nur E; hier steht E_sp wie im Trainer Energiebilanzen, weil mehrere Energieformen in derselben Bilanz vorkommen.
"""
import math
import re

import lernpfad_bild
from lernpfad_bild import BERNSTEIN, BLAU, LILA, ORANGE, bilanz, fluss, vektoren
from lernpfad_einheiten import Q
from lernpfad_figuren import (FLAECHE, GRAU, GRUEN, HOLZ, STRICH, TINTE, boden, feder, gedreht, graph, kreis, linie, mass, mass_senkrecht, person, pfeil, rad,
                              recht, spitze, svg, tempo, text, z, zeichen)
from lernpfad_p4_2 import REIBUNG as REIBUNG_42
from lernpfad_p4_2 import auto, keil, punkt

G = 9.81
SKIZZE = False                                                   # Die meisten Aufgaben brauchen Energiebalken, nicht Kräfteskizzen

SEITE = dict(
    datei='lernpfade/energie.html', nr='4.3', titel='Energie', matrix=['4.3'],
    vorwissen=r'Gewichtskraft \(F_G = m \cdot g\), Gleitreibungskraft \(F_R = \mu_{\text{G}} \cdot F_N\) und Federkraft \(F = D \cdot s\). Bei konstanter Geschwindigkeit heben sich die Kräfte auf. '
              r'Geschwindigkeiten rechnest du mit \(3.6\;\text{km/h} = 1\;\text{m/s}\) um.',
    praesentation='praesentationen/energie.html', vorlink=('Präsentation Dynamik', 'praesentationen/dynamik.html'),
    vorher='Skizziere Anfang und Ende, lege das Nullniveau fest und schreibe die Energiebilanz auf, bevor du rechnest.',
    skizzen=r'<strong>Energiebalken im Lösungsweg:</strong> Jede Säule zeigt die ganze Energie in einem Zustand. Alle Säulen einer Figur sind gleich hoch, weil Energie nicht verloren geht. '
            r'Reibungsarbeit \(W_R\) und Motorarbeit \(W_{\text{Motor}}\) gehören mit in die Säulen. In den Flussbildern zeigt die Breite eines Stroms, wie viel Energie er trägt.',
    rechnen=r'\(g = 9.81\;\text{m/s}^2\), Dichte von Wasser \(\rho = 1000\;\text{kg/m}^3\), \(1\;\text{kWh} = 3.6\;\text{MJ}\).',
    druck=r'\(g = 9.81\;\text{m/s}^2\), \(1\;\text{kWh} = 3.6\;\text{MJ}\)',
)

ABSCHNITTE = [
    dict(id='A', titel='Arbeit',
         kurz=r'Eine Kraft verrichtet Arbeit, wenn sie längs eines Weges wirkt: \(W = F \cdot s \cdot \cos\alpha\). Der Winkel \(\alpha\) liegt zwischen Kraft und Weg. Im Kraft-Weg-Diagramm ist die Arbeit die Fläche unter der Linie.',
         lernen=[2, 3], themenseite=['themen/p4-3-energie.html#arbeit'],
         werkzeuge=['werkzeuge/formeln-umstellen.html#aufgabe-einsetzen', ('Einheitentrainer: Energie', 'werkzeuge/einheitentrainer.html#aufgabe-energie')],
         simulationen=['simulationen/mechanik-3d.html#flaschenzug']),
    dict(id='B', titel='Energieformen',
         kurz=r'Lageenergie \(E_{\text{pot}} = m \cdot g \cdot h\), Bewegungsenergie \(E_{\text{kin}} = \frac{1}{2} \cdot m \cdot v^2\) und Spannenergie \(E_{\text{sp}} = \frac{1}{2} \cdot D \cdot s^2\) berechnest du mit einer Formel. '
              'Daneben gibt es chemische, elektrische, thermische Energie, Strahlungsenergie und Kernenergie.',
         lernen=[5, 6, 7, 8], themenseite=['themen/p4-3-energie.html#definition', 'themen/p4-3-energie.html#kinetisch', ('Spannenergie', 'themen/p4-3-energie.html#elastisch')],
         werkzeuge=['werkzeuge/energiebilanzen.html#aufgabe-balken', 'werkzeuge/was-passiert-wenn.html#aufgabe-faktor', 'werkzeuge/einheitentrainer.html#aufgabe-energie'],
         simulationen=[]),
    dict(id='C', titel='Energieerhaltung ohne Reibung',
         kurz='Ohne Reibung und ohne Motor bleibt die Summe aus Lage-, Bewegungs- und Spannenergie gleich. Du vergleichst zwei Zustände. Was dazwischen geschieht, brauchst du nicht zu wissen.',
         lernen=[10, 11, 12], themenseite=['themen/p4-3-energie.html#erhaltung'],
         werkzeuge=['werkzeuge/energiebilanzen.html#aufgabe-rechnen', 'werkzeuge/energiebilanzen.html#aufgabe-balken'],
         simulationen=['simulationen/mechanik-3d.html#achterbahn', 'simulationen/bungee-sprung.html']),
    dict(id='D', titel='Energieerhaltung mit Reibung und Motor',
         kurz=r'Ein Motor führt Energie zu, Reibung macht mechanische Energie zu Wärme. Die Bilanz geht trotzdem auf: \(E_{\text{vorher}} + W_{\text{Motor}} = E_{\text{nachher}} + W_R\) mit der Reibungsarbeit \(W_R = F_R \cdot s\).',
         lernen=[13, 14, 15], themenseite=['themen/p4-3-energie.html#erhaltung'],
         werkzeuge=['werkzeuge/energiebilanzen.html#aufgabe-deuten', 'werkzeuge/energiebilanzen.html#aufgabe-rechnen'],
         simulationen=['simulationen/schiefe-ebene.html']),
    dict(id='E', titel='Leistung und Wirkungsgrad',
         kurz=r'Leistung ist Arbeit pro Zeit, \(P = \frac{W}{t}\), bei konstanter Geschwindigkeit auch \(P = F \cdot v\). Der Wirkungsgrad \(\eta = \frac{E_{\text{nutz}}}{E_{\text{zu}}}\) sagt, welcher Anteil der zugeführten Energie genutzt wird. Er heisst auch Energieeffizienz.',
         lernen=[16, 17, 18, 19], themenseite=['themen/p4-3-energie.html#leistung', 'themen/p4-3-energie.html#wirkungsgrad'],
         werkzeuge=['werkzeuge/einheitentrainer.html#aufgabe-leistung-energie', 'werkzeuge/formeln-umstellen.html#aufgabe-einsetzen'],
         simulationen=['simulationen/stromnetz-3d.html']),
    dict(id='F', titel='Energiebilanz der Erde',
         kurz='Auch für die Erde gilt die Energieerhaltung. Sie bekommt Energie als Strahlung der Sonne und gibt Energie als Wärmestrahlung ins Universum ab. Hier beschreibst und begründest du, gerechnet wird nicht.',
         lernen=[22], themenseite=['themen/p4-3-energie.html#strahlungsbilanz'], werkzeuge=[], simulationen=[]),
]

KOMPETENZEN = {'4.3-1': 'Energie und Energieformen', '4.3-2': 'Arbeit', '4.3-3': 'Mechanische Energie und ihre Erhaltung', '4.3-4': 'Energieerhaltung mit Motor und Reibung',
               '4.3-5': 'Energiebilanz der Erde', '4.3-6': 'Leistung und Energieeffizienz'}

LERNEN = {'regel': 2, 'flaeche': 3, 'kiste': 4, 'formen': 5, 'pot': 6, 'kin': 7, 'elastisch': 8, 'auto': 9, 'bahn': 10, 'wurf': 11, 'federkanone': 12, 'reibung': 13,
          'rutsche': 14, 'lieferwagen': 15, 'leistung': 16, 'kraftmalv': 17, 'kwh': 18, 'kette': 19, 'lift': 20, 'wasser': 21, 'erde': 22}

REIBUNG = {k: REIBUNG_42[k] for k in ('Holz auf Holz', 'Stahl auf Holz')}
QUELLE = ('Reibungszahlen: Richtwerte für trockene Oberflächen aus Rainer Müller, Klassische Mechanik, de Gruyter 2009, S. 115, zitiert nach '
          '<a href="https://de.wikipedia.org/wiki/Reibungskoeffizient" target="_blank" rel="noopener">Wikipedia, Reibungskoeffizient</a> (30.12.2026). Gemessene Werte können deutlich abweichen.</p>\n<p>'
          'Diesel: Heizwert \\(42.6\\;\\text{MJ/kg}\\) und Dichte \\(0.820\\) bis \\(0.845\\;\\text{kg/l}\\) aus <a href="https://de.wikipedia.org/wiki/Heizwert" target="_blank" rel="noopener">Wikipedia, Heizwert</a> (31.12.2026).</p>\n<p>'
          'Alle übrigen Daten der Aufgaben, auch Fahrwiderstände und Wirkungsgrade, sind frei gewählt.')

UMFANG = {('A', 'kern'): (6, 18), ('A', 'vertiefung'): (2, 4), ('B', 'kern'): (6, 19), ('B', 'vertiefung'): (1, 2),
          ('C', 'kern'): (7, 22), ('C', 'vertiefung'): (3, 7), ('D', 'kern'): (5, 14), ('D', 'vertiefung'): (3, 7),
          ('E', 'kern'): (7, 21), ('E', 'vertiefung'): (2, 5), ('F', 'kern'): (3, 9),
          ('', 'anwendung'): (7, 19), ('', 'zusatz'): (4, 8)}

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
FAKTOR = ('ein Viertel', 'halb so gross', 'gleich gross', 'doppelt so gross', 'viermal so gross')
VORZEICHEN = ('positiv', 'null', 'negativ')
SEILFORMEN = ('nur Lageenergie', 'Lage- und Bewegungsenergie', 'Lage-, Bewegungs- und Spannenergie', 'nur Spannenergie')
WOHIN = ('Bewegungsenergie', 'Lageenergie', 'thermische Energie', 'chemische Energie im Akku')
STROEME = ('einfallendes Sonnenlicht', 'zurückgeworfenes Sonnenlicht', 'Wärmestrahlung der Erde')
ERDPFEILE = ('1 einfallend, 2 Wärmestrahlung, 3 zurückgeworfen', '1 Wärmestrahlung, 2 zurückgeworfen, 3 einfallend', '1 einfallend, 2 zurückgeworfen, 3 Wärmestrahlung')
PODESTE = ('das leere', 'das mit dem Klavier')
ORTE = ('A', 'B', 'C', 'D', 'E', 'F')


# ── Rechenhilfen für pruefung: andere Wege als im Lösungsweg ──────────────────────────────────────
WEG, TEMPO_, KRAFT_ = (0, 1, 0), (0, 1, -1), (1, 1, -2)


def vorzeichen(winkel, weg=1):
    """Vorzeichen der Arbeit: Der Körper rückt um weg vor, die Kraft zeigt im Winkel dazu; Skalarprodukt der beiden Vektoren."""
    p = weg * round(math.cos(math.radians(winkel)), 9)
    return 'positiv' if p > 0 else 'negativ' if p < 0 else 'null'


def flaeche(*punkte):
    """Arbeit aus dem Kraft-Weg-Diagramm: Eckpunkte (m, N), in 20000 schmale Streifen zerlegt."""
    a, e, n, summe = punkte[0][0], punkte[-1][0], 20000, 0
    for i in range(n):
        x = a + (i + 0.5) * (e - a) / n
        (x1, y1), (x2, y2) = next((p, q) for p, q in zip(punkte, punkte[1:]) if p[0] <= x <= q[0] and q[0] > p[0])
        summe += (y1 + (y2 - y1) * (x - x1) / (x2 - x1)) * (e - a) / n
    return Q(summe, (1, 2, -2))


def halbe_flaeche(*punkte):
    """Halbierungssuche: bis zu welchem Weg ist die Hälfte der Arbeit verrichtet?"""
    def bis(x):
        i = next(i for i, (p, q) in enumerate(zip(punkte, punkte[1:])) if p[0] <= x <= q[0] and q[0] > p[0])
        (x1, y1), (x2, y2) = punkte[i], punkte[i + 1]
        return flaeche(*punkte[:i + 1], (x, y1 + (y2 - y1) * (x - x1) / (x2 - x1))).v
    a, e, ziel = punkte[0][0], punkte[-1][0], flaeche(*punkte).v / 2
    for _ in range(16):
        x = (a + e) / 2
        a, e = (x, e) if bis(x) < ziel else (a, x)
    return Q(x, WEG)


def laengs(F, winkel):
    """Komponente längs des Weges, aus der Querkomponente mit Pythagoras."""
    quer = F * math.sin(Q.von(winkel).v)
    return (F ** 2 - quer ** 2) ** 0.5


def nach_strecke(v0, a, s):
    """Tempo nach der Strecke s mit konstanter Beschleunigung a: zuerst die Zeit aus s = v0 t + a/2 t², dann v = v0 + a t."""
    v0, a, s = Q.von(v0).v, a.v, s.v
    t = (-v0 + math.sqrt(v0 * v0 + 2 * a * s)) / a if a > 0 else 2 * s / (v0 + math.sqrt(v0 * v0 + 2 * a * s))
    return Q(v0 + a * t, TEMPO_)


def fall(h, v0=0):
    """Aufpralltempo aus der Höhe h, Anfangstempo v0 nach unten."""
    return nach_strecke(v0, Q(G, (0, 1, -2)), h)


def steighoehe(v0):
    """Senkrecht hinauf in kleinen Zeitschritten, bis der Körper umkehrt."""
    v, h, dt = v0.v, 0, 1e-4
    while v > 0:
        n = max(0, v - G * dt)
        h, v = h + (v + n) / 2 * (v - n) / G, n
    return Q(h, WEG)


def seilsturz(m, D, frei, dehnung=None, was='tief'):
    """Körper fällt frei und danach in ein elastisches Seil, Zeitschritte. dehnung: Tempo bei dieser Dehnung; sonst was = 'tief', 'kraft', 'vmax'."""
    m, D, frei, dt = m.v, D.v, frei.v, 2e-5
    x, v, vmax = 0, math.sqrt(2 * G * frei), 0
    while v > 0 or not x:
        if dehnung is not None and x >= dehnung.v:
            return Q(v, TEMPO_)
        a = G - D * x / m
        x1 = x + v * dt + a * dt * dt / 2
        v += (a + G - D * x1 / m) / 2 * dt
        x, vmax = x1, max(v, vmax)
    return {'tief': Q(x, WEG), 'kraft': Q(D * x, KRAFT_), 'vmax': Q(vmax, TEMPO_)}[was]


def federarbeit(D, s1, s2):
    """Spannarbeit von s1 bis s2 in kleinen Schritten."""
    n, a = 4000, (s2 - s1) / 4000
    return sum((D * (s1 + (i + 0.5) * a) * a for i in range(1, n)), D * (s1 + 0.5 * a) * a)


def federstoss(m, D, v):
    """Stauchung, bis ein Wagen mit dem Tempo v an der Feder steht, Zeitschritte."""
    m, D, v, x, dt = m.v, D.v, v.v, 0, 1e-5
    while v > 0:
        a = -D * x / m
        x1 = x + v * dt + a * dt * dt / 2
        v += (a - D * x1 / m) / 2 * dt
        x = x1
    return Q(x, WEG)


def seilformen(dehnung):
    """Welche Energien hat der Prüfkörper (70 kg, 1600 N/m, 4 m Fall) bei dieser Dehnung in m? None: am tiefsten Punkt, dort ist das Nullniveau."""
    m, D, frei = 70, 1600, 4
    tief = seilsturz(Q(m, (1, 0, 0)), Q(D, (1, 0, -2)), Q(frei, WEG)).v
    x = tief if dehnung is None else dehnung
    pot, sp = m * G * (tief - x), D * x * x / 2
    kin = m * G * (frei + tief) - pot - sp
    da = tuple(e > 1 for e in (pot, kin, sp))
    return {(1, 0, 0): SEILFORMEN[0], (1, 1, 0): SEILFORMEN[1], (1, 1, 1): SEILFORMEN[2], (0, 0, 1): SEILFORMEN[3]}[da]


def starttempo(mu, l, tiefer):
    """Halbierungssuche: Mit welchem Starttempo reicht es gerade über die Strecke l mit Reibung, wenn der Körper vorher um tiefer sinkt?"""
    a, e = 0, 20
    for _ in range(50):
        v = (a + e) / 2
        a, e = (v, e) if (v * v + 2 * G * tiefer.v) / (2 * mu * G) < l.v else (a, v)
    return Q(e, TEMPO_)


def wohin(kin=0, pot=0, waerme=0, akku=0):
    """Grösster Anteil der umgewandelten Energie (Beispielwerte in Prozent)."""
    return max(zip((kin, pot, waerme, akku), WOHIN))[1]


def klotzweg(m, D, stauchung, mu, ganz=False):
    """Klotz an der entspannten Feder: Tempo beim Loslassen von der Feder oder (ganz) Weg bis zum Stillstand, Zeitschritte."""
    m, D, s, dt = m.v, D.v, stauchung.v, 1e-5
    x, v = 0, 0
    while x < s:
        a = D * (s - x) / m - mu * G
        x1 = x + v * dt + a * dt * dt / 2
        v += (a + D * (s - x1) / m - mu * G) / 2 * dt
        x = x1
    return Q(x + v * v / (2 * mu * G), WEG) if ganz else Q(v, TEMPO_)


def pendeltempo(l, start, ort):
    """Pendel von start nach ort (Winkel zur Senkrechten in Grad), Bewegungsgleichung in Zeitschritten."""
    l, w, om, dt = l.v, math.radians(start), 0, 1e-5
    while w > math.radians(ort):
        a = -G / l * math.sin(w)
        w1 = w + om * dt + a * dt * dt / 2
        om += (a - G / l * math.sin(w1)) / 2 * dt
        w = w1
    return Q(abs(om) * l, TEMPO_)


def bahnort(hoehen, frage, start='A', v0=0.0):
    """Wagen auf einer reibungsfreien Bahn, hoehen in m: Tempo an jedem Ort aus der Höhe. frage: 'schnellster' oder ein Ort, zu dem ein gleich schneller gesucht ist."""
    v = {o: v0 * v0 + 2 * G * (hoehen[start] - h) for o, h in hoehen.items()}
    if frage == 'schnellster':
        return max(v, key=v.get)
    return next(o for o in v if o != frage and abs(v[o] - v[frage]) < 1e-9)


def erreicht(v0, hoch):
    return 'Ja' if v0.v ** 2 / (2 * G) > hoch.v else 'Nein'


def mehr(x, y, namen):
    """Wer hat mehr? namen = (erster, zweiter, beide gleich)."""
    d = x.v - y.v
    return namen[2] if abs(d) < 1e-4 * abs(y.v) else namen[0] if d > 0 else namen[1]


def huepfer(h0, anteil, grenze):
    n, h = 0, h0.v
    while h >= grenze.v:
        n, h = n + 1, h * anteil
    return n


def umwandlung(von, nach):
    return f'{von} → {nach}'


def wieviel(x, y):
    return 'gleich viel' if abs(x - y) < 1e-6 * abs(y) else 'mehr' if x > y else 'weniger'


def strom_erde(strahlung, richtung):
    """sichtbar: Licht der Sonne, infrarot: Strahlung der Erde."""
    return STROEME[2] if strahlung == 'infrarot' else STROEME[0] if richtung == 'zur Erde' else STROEME[1]


def erdpfeile():
    """Zuordnung der Pfeile in f_erde(): 1 zur Erde (sichtbar), 2 zurück (sichtbar), 3 ins Universum (infrarot)."""
    kurz = dict(zip(STROEME, ('einfallend', 'zurückgeworfen', 'Wärmestrahlung')))
    return ', '.join(f'{i} {kurz[strom_erde(*p)]}' for i, p in enumerate((('sichtbar', 'zur Erde'), ('sichtbar', 'ins Universum'), ('infrarot', 'ins Universum')), 1))


def bilanzpfeile():
    """Welche Ströme ergeben zusammen den einfallenden? Anteile wie in f_erde() (Strichbreiten 14, 4.2 und 9.8)."""
    ein, zurueck, waerme = 14, 4.2, 9.8
    return min((abs(zurueck - ein), 'nur Pfeil 2'), (abs(waerme - ein), 'nur Pfeil 3'), (abs(zurueck + waerme - ein), 'Pfeile 2 und 3'))[1]


SIGMA = 5.67e-8                                                   # Stefan-Boltzmann-Konstante, W/(m² K⁴)


def klima_ab(T, eps):
    """Einfachstes Modell der Atmosphäre als eine Schicht: Sie nimmt den Anteil eps der Wärmestrahlung der Oberfläche (T in K) auf und strahlt die Hälfte davon
    zurück, die andere ins Universum. Abstrahlung ins Universum in W/m²."""
    return SIGMA * T ** 4 * (1 - eps / 2)


def klima(eps, auf=238):
    """Temperatur der Oberfläche in K, bei der gleich viel abgestrahlt wie aufgenommen (auf, W/m²) wird, Halbierungssuche."""
    a, e = 100, 500
    for _ in range(60):
        T = (a + e) / 2
        a, e = (T, e) if klima_ab(T, eps) < auf else (a, T)
    return T


def ertrag(punkte, t):
    """Energie bis zur Zeit t aus dem Leistungs-Zeit-Diagramm [(h, kW), …], in schmale Streifen zerlegt, in kWh."""
    n, summe = 2000, 0
    for i in range(n):
        x = (i + 0.5) * t / n
        (x1, y1), (x2, y2) = next((p, q) for p, q in zip(punkte, punkte[1:]) if p[0] <= x <= q[0])
        summe += (y1 + (y2 - y1) * (x - x1) / (x2 - x1)) * t / n
    return summe


def ertragsbild(punkte):
    """Vergleicht den Verlauf der Energie mit den Eigenschaften der drei kleinen Diagramme."""
    e = [ertrag(punkte, t) for t in (0, 6, 14, 21, 24)]
    faellt, flach = e[4] < e[2], abs(e[1] - e[0]) < 1e-9 and abs(e[4] - e[3]) < 1e-3
    return 'Diagramm 3' if faellt else 'Diagramm 2' if flach else 'Diagramm 1'


def hoechsttempo(pmax, p1, v1):
    """Halbierungssuche: Tempo, bei dem F · v mit F ~ v² die Leistung pmax erreicht."""
    a, e, k = 0, 200, p1.v / v1.v ** 3
    for _ in range(60):
        v = (a + e) / 2
        a, e = (v, e) if k * v * v * v < pmax.v else (a, v)
    return Q(e, TEMPO_)


def hangweg(h, mu, winkel):
    """Klotz gleitet aus der Höhe h (m) hinunter und auf dem Boden aus: (waagrechter Abstand, Tempo am Fuss), mit Kräften statt Energie."""
    w_ = math.radians(winkel)
    v2 = 2 * G * (math.sin(w_) - mu * math.cos(w_)) * h / math.sin(w_)
    return h / math.tan(w_) + v2 / (2 * mu * G), math.sqrt(v2)


def hangreibung(h, d):
    """Halbierungssuche über hangweg() bei 40°."""
    a, e = 0.01, 0.8
    for _ in range(50):
        mu = (a + e) / 2
        a, e = (mu, e) if hangweg(h.v, mu, 40)[0] > d.v else (a, mu)
    return mu


def leistungsfahrt(v1, v2, t1):
    """Konstante Leistung bringt das Auto in t1 von 0 auf v1. Zeit von v1 auf v2 in kleinen Tempostufen."""
    p, n = v1.v ** 2 / 2 / t1.v, 20000                             # je Kilogramm
    dv = (v2.v - v1.v) / n
    return Q(sum((v1.v + (i + 0.5) * dv) * dv / p for i in range(n)), (0, 0, 1))


HILFEN = dict(seilformen=seilformen, starttempo=starttempo, wohin=wohin, laengs=laengs, halbe_flaeche=halbe_flaeche, vorzeichen=vorzeichen, flaeche=flaeche, nach_strecke=nach_strecke, fall=fall, steighoehe=steighoehe, seilsturz=seilsturz, federarbeit=federarbeit, federstoss=federstoss,
              klotzweg=klotzweg, pendeltempo=pendeltempo, bahnort=bahnort, erreicht=erreicht, mehr=mehr, huepfer=huepfer, umwandlung=umwandlung, wieviel=wieviel, erdpfeile=erdpfeile, bilanzpfeile=bilanzpfeile, strom_erde=strom_erde,
              klima=klima, klima_ab=klima_ab, ertragsbild=ertragsbild, hoechsttempo=hoechsttempo, hangweg=hangweg, hangreibung=hangreibung, leistungsfahrt=leistungsfahrt, PODESTE=PODESTE, KILOMETER=Q(1000, WEG), WASSER=Q(1000, (1, -3, 0)))


# ── Energiebalken und Bausteine der Ausgangsfiguren ───────────────────────────────────────────────
def balken(saeulen, einheit='', hoehe=120, gleich=True):
    """bilanz() mit den Arten pot, kin, sp, R und Motor; Reibungs- und Motorarbeit tragen W statt E."""
    s = bilanz(saeulen, hoehe, gleich, einheit)
    s = re.sub(r'<tspan font-style="italic">E</tspan>(<tspan dy="4" font-size="11">(?:R|Motor)</tspan>)', r'<tspan font-style="italic">W</tspan>\1', s)
    for a, b in (('E pot', 'Lageenergie'), ('E kin', 'Bewegungsenergie'), ('E sp', 'Spannenergie'), ('E R', 'Reibungsarbeit'), ('E Motor', 'Motorarbeit')):
        s = s.replace(a, b)
    return s


def zug(p, farbe=GRAU, b=5, mehr=''):
    """Linienzug mit runden Ecken: Glieder, Rohre, Seile."""
    return '<polyline points="' + ' '.join(f'{z(x)},{z(y)}' for x, y in p) + f'" fill="none" stroke="{farbe}" stroke-width="{b}" stroke-linecap="round" stroke-linejoin="round"{mehr}/>'


def bogen(x, y, r, a, e, name='', weg=11):
    """Winkelbogen um (x, y) von a bis e Grad (Gegenuhrzeigersinn), Beschriftung in der Mitte aussen."""
    P = lambda w, q: (x + q * math.cos(math.radians(w)), y - q * math.sin(math.radians(w)))
    (x1, y1), (x2, y2), (tx, ty) = P(a, r), P(e, r), P((a + e) / 2, r + weg)
    c = math.cos(math.radians((a + e) / 2))
    return (f'<path d="M{z(x1)} {z(y1)} A{r} {r} 0 0 0 {z(x2)} {z(y2)}" fill="none" stroke="{TINTE}" stroke-width="1.3"/>'
            + (text(tx, ty + 5, name, 'start' if c > 0.4 else 'end' if c < -0.4 else 'middle') if name else ''))


def mass_rechts(x, y1, y2, name):
    """Senkrechter Masspfeil, Beschriftung rechts davon."""
    return mass_senkrecht(x, y1, y2, '') + text(x + 9, (y1 + y2) / 2 + 5, name, 'start')


def strom(x, y, dx, dy, farbe, b):
    """Breiter Pfeil für einen Energiestrom, b Breite."""
    l = math.hypot(dx, dy)
    p = [(0, -b / 2), (l - 1.1 * b - 4, -b / 2), (l - 1.1 * b - 4, -b), (l, 0), (l - 1.1 * b - 4, b), (l - 1.1 * b - 4, b / 2), (0, b / 2)]
    return f'<polygon transform="translate({z(x)} {z(y)}) rotate({z(math.degrees(math.atan2(dy, dx)))})" points="' + ' '.join(f'{z(u)},{z(v)}' for u, v in p) + f'" fill="{farbe}"/>'


def hilf(x1, y1, x2, y2):
    return linie(x1, y1, x2, y2, TINTE, 1, STRICH)


def kurve(p):
    """Glatte Bahn durch die Punkte (x, Höhe), dort jeweils waagrecht: SVG-Pfad."""
    s = f'M{z(p[0][0])} {z(-p[0][1])}'
    for (x1, y1), (x2, y2) in zip(p, p[1:]):
        q = (x1 + x2) / 2
        s += f' C{z(q)} {z(-y1)} {z(q)} {z(-y2)} {z(x2)} {z(-y2)}'
    return s


def ort(p, x):
    """Höhe und Steigungswinkel (Grad) der Bahn kurve(p) an der Stelle x."""
    (x1, y1), (x2, y2) = next((a, b) for a, b in zip(p, p[1:]) if a[0] <= x <= b[0])
    a, e = 0, 1
    X = lambda u: x1 + (x2 - x1) * (1.5 * u * (1 - u) ** 2 + 1.5 * u * u * (1 - u) + u ** 3)
    for _ in range(40):
        u = (a + e) / 2
        a, e = (u, e) if X(u) < x else (a, u)
    Y = lambda u: y1 + (y2 - y1) * (3 * u * u - 2 * u ** 3)
    d = 1e-3
    return Y(u), math.degrees(math.atan2(Y(min(1, u + d)) - Y(max(0, u - d)), X(min(1, u + d)) - X(max(0, u - d))))


def bahn(p, farbe='#e9e2d2', tief=12):
    """Gelände unter der Bahn, mit Linie."""
    return (f'<path d="{kurve(p)} V{tief} H{z(p[0][0])} Z" fill="{farbe}" stroke="none"/>' + f'<path d="{kurve(p)}" fill="none" stroke="{TINTE}" stroke-width="2.4" stroke-linejoin="round"/>'
            + linie(p[0][0], tief, p[-1][0], tief, GRAU, 1.6))


def marke(x, h, name, weg=16, dx=0):
    return kreis(x, -h, 3.4, TINTE) + text(x + dx, -h - weg, name, mehr=' font-weight="600"')


def auf_bahn(p, x, inhalt):
    """inhalt steht bei x auf der Bahn, gedreht wie sie."""
    h, w_ = ort(p, x)
    return f'<g transform="translate({z(x)} {z(-h - 1)}) rotate({z(-w_)})">{inhalt}</g>'


def mini_velo(farbe=GRAU):
    """Velo mit Person, rund 46 breit, Mitte bei x = 0, Räder auf y = 0."""
    s = ''.join(kreis(x, -9, 8.5, 'none', TINTE, 1.8) for x in (-14, 14))
    s += zug([(-14, -9), (0, -9), (-4, -23), (-14, -9)], '#b85a00', 1.9) + zug([(0, -9), (11, -22), (-4, -21)], '#b85a00', 1.9) + zug([(10, -27), (11, -22), (14, -9)], '#b85a00', 1.9)
    return s + zug([(-5, -26), (4, -18), (1, -7)], farbe, 3.6) + zug([(-5, -27), (3, -40)], farbe, 5) + zug([(3, -38), (11, -28)], farbe, 2.6) + kreis(6, -47, 4.6, farbe, farbe) + f'<path d="M0.6 -48 a5.4 5.4 0 0 1 10.8 -0.6 z" fill="#c9543f"/>'


def stehend(x, y=0, farbe=GRAU, r=1, arme=((9, 46), (16, 36))):
    """Stehende Person, rund 84 hoch; arme: Ellbogen und Hand, relativ zur Mitte."""
    return (zug([(x, y - 40), (x - 5, y - 20), (x - 6, y - 3), (x - 6 + 5 * r, y - 3)], farbe, 7) + zug([(x, y - 40), (x + 5, y - 20), (x + 5, y - 3), (x + 5 + 5 * r, y - 3)], farbe, 7)
            + zug([(x, y - 40), (x, y - 62)], farbe, 11) + zug([(x, y - 62)] + [(x + r * a, y - b) for a, b in arme], farbe, 4.6) + kreis(x + r, y - 78, 7.5, farbe, farbe))


# ── Ausgangsfiguren zu A ──────────────────────────────────────────────────────────────────────────
def f_saecke():
    s = boden(-24, 326)
    s += recht(20, -12, 76, 3.5, HOLZ, GRAU, 0, 1) + ''.join(recht(x, -8.5, 9, 7.5, HOLZ, GRAU, 0, 1) for x in (20, 53.5, 87))
    s += f'<path d="M28 -13 Q22 -22 30 -27 H84 Q94 -22 87 -13 Z" fill="#cfc8ba" stroke="{TINTE}" stroke-width="1.6"/>' + text(68, -33, 'Zementsack', gr=13)
    s += recht(194, -44, 130, 8, GRAU) + recht(206, -82, 8, 38, GRAU) + recht(252, -82, 8, 38, GRAU) + recht(190, -88, 82, 7, GRAU) + recht(196, -116, 76, 28, '#d5dbe2') + linie(234, -116, 234, -88, GRAU, 1.2) + recht(185, -84, 5, 30, GRAU, GRAU, 1)   # Heckklappe offen, hängt nach unten
    s += f'<path d="M278 -30 V-122 H304 L318 -84 L326 -78 V-30 Z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/><path d="M286 -114 H301 L312 -84 H286 Z" fill="#d5dbe2" stroke="{GRAU}" stroke-width="1.2"/>' + rad(230, 23) + rad(302, 23)
    s += stehend(120) + text(231, -127, 'Ladefläche', gr=13) + hilf(168, -88, 190, -88) + mass_senkrecht(174, -88, 0, '') + text(162, -98, '1.10 m')
    s += hilf(-16, -12.5, 18, -12.5) + linie(-10, -30, -10, -18, TINTE, 1.2) + spitze(-10, -12.5, math.pi / 2, 7, TINTE) + linie(-10, 17, -10, 6, TINTE, 1.2) + spitze(-10, 0, -math.pi / 2, 7, TINTE) + text(-26, -36, '0.15 m', 'start', gr=13)
    return svg(s, -30, -142, 330, 22, 'Ein Zementsack liegt auf einer Palette 0.15 Meter über dem Boden. Daneben steht eine Person, rechts ist die Ladefläche eines Lastwagens in 1.10 Metern Höhe.')


def f_maeher():
    s = f'<path d="M-10 0 H290 V7 H-10 Z" fill="#a9c49a"/>' + linie(-10, 0, 290, 0, '#5f8a4e', 2) + ''.join(linie(x, 0, x + (2 if x % 3 else -2), -6 if x < 176 else -11, '#5f8a4e', 1.6) for x in range(-6, 290, 7))
    dx = 56 / math.tan(math.radians(40))
    s += zug([(170, -14), (170 - dx, -70)], TINTE, 3.6) + zug([(170 - dx, -70), (170 - dx - 9, -70)], TINTE, 5)
    s += f'<path d="M148 -9 V-20 Q150 -27 160 -27 H196 Q208 -26 210 -9 Z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.7" stroke-linejoin="round"/>' + recht(166, -39, 26, 12, GRAU) + rad(154, 9) + rad(204, 9)
    x = 170 - dx - 6
    s += zug([(x - 34, -45), (x - 30, -24), (x - 40, -4), (x - 34, -4)], GRAU, 7) + zug([(x - 34, -45), (x - 46, -24), (x - 62, -5), (x - 56, -4)], GRAU, 7) + zug([(x - 34, -45), (x - 24, -72)], GRAU, 11)
    s += zug([(x - 24, -72), (x - 13, -61), (x, -70)], GRAU, 4.6) + kreis(x - 18, -89, 7.5, GRAU, GRAU)
    s += hilf(170 - 62, -14, 166, -14) + bogen(170, -14, 46, 140, 180, '40°', 9) + tempo(222, -30, 46)
    return svg(s, -14, -104, 294, 12, 'Eine Person schiebt einen Rasenmäher über eine Wiese. Der Stiel steht unter 40 Grad zum Boden.')


def f_truhe():
    s = boden(-10, 250) + recht(-10, -6, 260, 6, HOLZ, TINTE, 0, 1.2) + ''.join(linie(x, -6, x, 0, '#b98f55', 1) for x in (50, 116, 182))
    s += recht(100, -58, 104, 51, '#d2ab72') + f'<path d="M98 -58 V-64 Q100 -76 114 -76 H190 Q204 -76 206 -64 V-58 Z" fill="#c79a5c" stroke="{TINTE}" stroke-width="1.6"/>'
    s += ''.join(recht(x, -76, 6, 69, GRAU, GRAU, 0, 0.6) for x in (118, 180)) + recht(145, -62, 14, 13, '#d9a441', TINTE, 2, 1.2) + f'<g transform="translate(0 -6)">{person(100)}</g>' + text(152, -86, 'Holztruhe', gr=13)
    return svg(s, -14, -104, 254, 14, 'Eine Person schiebt eine Holztruhe über einen Holzboden.')


def f_flaschenzug():
    s = boden(-24, 250) + linie(-6, -224, -6, -1, GRAU, 6) + linie(196, -224, 196, -1, GRAU, 6) + recht(-14, -232, 218, 10, '#aab4bf')
    for x in (76, 124):                                          # feste Rollen am Balken, lose Rollen am Joch
        s += linie(x, -222, x, -198, GRAU, 4)
    s += recht(46, -108, 60, 7, GRAU) + linie(52, -124, 52, -104, GRAU, 4) + linie(100, -124, 100, -104, GRAU, 4)
    s += (f'<path d="M40 -222 V-124 A12 12 0 0 0 64 -124 V-198 A12 12 0 0 1 88 -198 V-124 A12 12 0 0 0 112 -124 V-198 A12 12 0 0 1 136 -198 L158 -72" fill="none" stroke="#6a3d9a" stroke-width="2.4"/>')
    s += ''.join(kreis(x, y, 11, FLAECHE) + kreis(x, y, 2.8, TINTE) for x, y in ((76, -198), (124, -198), (52, -124), (100, -124))) + kreis(40, -222, 3.2, TINTE)
    s += linie(76, -101, 76, -84, TINTE, 3) + f'<path d="M58 -66 L76 -84 L94 -66" fill="none" stroke="{TINTE}" stroke-width="1.8"/>'
    s += recht(48, -66, 56, 32, '#8fa3b5') + recht(56, -76 + 4, 14, 6, GRAU) + ''.join(linie(x, -60, x, -40, GRAU, 1.3) for x in (58, 67, 76, 85, 94)) + recht(38, -56, 10, 12, GRAU)
    s += text(76, -18, '180 kg', gr=13) + stehend(172, 0, '#8d8069', -1, ((9, 66), (14, 73))) + text(152, -152, 'Seil', 'start', gr=13)
    return svg(s, -28, -240, 254, 14, 'Ein Motor hängt an einem Flaschenzug mit zwei festen und zwei losen Rollen. Vier Seilstücke tragen die Last. Eine Person zieht am freien Seilende.')


def f_pulka():
    w_, L = math.degrees(math.asin(7 / 25)), 330
    s = keil(w_, L, '#eef3f7')
    a, n = math.radians(20), 104
    teil = f'<path d="M58 -6 Q46 -6 46 -14 H150 Q166 -14 172 -24 Q168 -6 150 -5 Z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>' + recht(58, -31, 82, 17, '#d9a441', TINTE, 6) + linie(80, -31, 80, -14, GRAU, 2) + linie(118, -31, 118, -14, GRAU, 2)
    x1, y1 = 166 + n * math.cos(a), -16 - n * math.sin(a)
    teil += linie(166, -16, x1, y1, TINTE, 2.2) + kreis(166, -16, 2.6, TINTE) + hilf(166, -16, 252, -16) + bogen(166, -16, 78, 0, 20) + text(224, -22, '20°', gr=13)
    s += gedreht(0, 0, w_, f'<g transform="translate(0 5)">{teil}</g>')                # Kufen auf dem Schnee
    px, py = punkt(w_, x1, -y1 - 5)
    fy = -(px + 14) * math.tan(math.radians(w_))
    s += zug([(px + 4, py), (px - 3, py + 20), (px - 12, fy + 7), (px - 6, fy + 5)], GRAU, 7) + zug([(px + 4, py), (px + 16, py + 16), (px + 13, fy - 3), (px + 19, fy - 5)], GRAU, 7) + zug([(px + 4, py), (px + 11, py - 25)], GRAU, 11)
    s += zug([(px + 11, py - 25), (px + 16, py - 10), (px + 27, py - 13)], GRAU, 4.6) + kreis(px + 14, py - 41, 7.5, GRAU, GRAU) + linie(px + 26, py - 20, px + 33, -(px + 33) * math.tan(math.radians(w_)) + 1, TINTE, 1.8)
    return svg(s, -8, py - 58, L * math.cos(math.radians(w_)) + 8, 10, 'Eine Person zieht einen Materialschlitten an einem Seil einen verschneiten Hang hinauf. Zwischen Seil und Hang liegt ein Winkel von 20 Grad.')


# ── Ausgangsfiguren zu B ──────────────────────────────────────────────────────────────────────────
def f_balkon():
    q = 21                                                        # Bildpunkte je Meter
    garage, balk = 2.5 * q, 6.4 * q
    s = recht(120, -238, 116, 238 + garage, '#f4efe4', TINTE, 0) + linie(112, -238, 244, -238, GRAU, 6)
    s += ''.join(recht(x, y, 26, 30, '#cfd8e2', GRAU, 1, 1.2) for x in (140, 190) for y in (-230, -52)) + recht(140, -balk - 48, 26, 48, '#cfd8e2', GRAU, 1, 1.2) + recht(190, -balk - 42, 26, 30, '#cfd8e2', GRAU, 1, 1.2)
    s += f'<path d="M-10 0 H146 V{garage + 8} H-10 Z" fill="#cfe0c4"/><path d="M146 {garage} H296 V{garage + 8} H146 Z" fill="#d9d6cf"/>' + linie(-10, 0, 146, 0, '#5f8a4e', 2.4) + linie(146, 0, 146, garage, GRAU, 2.4)
    s += linie(146, garage, 296, garage, GRAU, 2) + recht(160, garage - 40, 64, 40, '#aab4bf', GRAU, 0, 1.2) + ''.join(linie(160, garage - y, 224, garage - y, GRAU, 1) for y in (13, 26))
    s += recht(66, -balk, 54, 6, GRAU) + linie(68, -balk, 68, -balk - 20, GRAU, 3) + linie(66, -balk - 21.5, 120, -balk - 21.5, GRAU, 3) + ''.join(linie(x, -balk, x, -balk - 20, GRAU, 1.4) for x in (78, 88, 98, 108))
    s += recht(70, -balk - 34, 38, 11, '#c9824f') + ''.join(kreis(x, -balk - 38 - (x % 3), 4.6, '#5f8a4e', '#41633a', 1) for x in (76, 85, 94, 103)) + ''.join(kreis(x, -balk - 42, 2.2, '#c9543f', '#c9543f') for x in (80, 97))
    y = -7.5 * q
    s += hilf(20, y, 66, y) + mass_senkrecht(28, y, 0, '7.5 m') + hilf(148, 0, 262, 0) + mass_rechts(252, 0, garage, '2.5 m') + hilf(48, -balk, 64, -balk) + linie(54, y - 14, 54, y - 7, TINTE, 1.2) + spitze(54, y, math.pi / 2, 7, TINTE) + spitze(54, -balk, -math.pi / 2, 7, TINTE) + linie(54, -balk + 14, 54, -balk + 7, TINTE, 1.2)
    s += text(48, y - 18, '1.1 m', 'middle') + text(66, 22, 'Garten', gr=13) + text(210, garage + 24, 'Garageneinfahrt', gr=13)
    return svg(s, -26, -248, 304, garage + 34, 'Eine Blumenkiste steht auf dem Balkongeländer eines Hauses, 7.5 Meter über dem Garten und 1.1 Meter über dem Balkonboden. Rechts neben dem Garten liegt die Garageneinfahrt 2.5 Meter tiefer.')


def liegende_feder(x1, x2, y, r=8, windungen=9):
    return f'<g transform="translate({z(x1)} {z(y)}) rotate(-90)">{feder(0, 0, x2 - x1, r, windungen)}</g>'


def f_expander():
    s = recht(-14, -92, 12, 150, '#8d8069', TINTE, 0)
    for y, l, name in ((-62, 92, 'entspannt'), (8, 176, 'gedehnt')):
        s += recht(-3, y - 4, 7, 8, GRAU, GRAU, 1) + liegende_feder(4, l, y) + f'<path d="M{l} {y} L{l + 12} {y - 11} V{y + 11} Z" fill="none" stroke="{TINTE}" stroke-width="2.4" stroke-linejoin="round"/>' + linie(l + 13, y - 12, l + 13, y + 12, '#c9543f', 6, ' stroke-linecap="round"')
        s += text(l + 26, y + 5, name, 'start', gr=13)
    s += hilf(92, -52, 92, 40) + hilf(176, 20, 176, 40) + mass(92, 176, 34, '') + zeichen(134, 52, 's', '', 'middle')
    return svg(s, -18, -96, 258, 62, 'Ein Trainingsgerät mit einer Feder ist an der Wand befestigt, oben entspannt, unten um die Strecke s gedehnt.')


def f_podeste():
    def podest(x):
        return recht(x, -24, 120, 9, HOLZ) + ''.join(linie(x + u, -24, x + u, -15, '#b98f55', 1) for u in (30, 60, 90)) + ''.join(recht(x + u - 5, -15, 10, 5, GRAU, GRAU, 0, 0.6) + kreis(x + u, -6, 6, '#5a5040', TINTE, 1.2) + kreis(x + u, -6, 1.8, '#efeade', TINTE, 0.8) for u in (16, 104))
    s = boden(-10, 310) + podest(6) + podest(174)
    s += recht(197, -92, 74, 68, '#8a5a35') + recht(193, -97, 82, 6, '#6f4527') + recht(191, -58, 86, 11, '#6f4527') + recht(196, -57, 76, 5, '#fff', TINTE, 0, 0.9)       # Klavier von vorne
    s += ''.join(linie(196 + 76 * k / 14, -57, 196 + 76 * k / 14, -52, TINTE, 0.7) for k in range(1, 14)) + linie(202, -47, 202, -24, '#6f4527', 5) + linie(266, -47, 266, -24, '#6f4527', 5) + recht(222, -80, 24, 15, '#fffdf5', GRAU, 0, 1) + linie(234, -80, 234, -65, GRAU, 1)
    s += ''.join(recht(x, -28, 6, 3, '#d9a441', '#a87b1e', 0, 0.7) for x in (226, 236))
    s += text(66, -34, 'leer') + text(234, -106, 'mit Klavier')
    return svg(s, -14, -124, 314, 14, 'Zwei gleiche Podeste auf Rollen stehen auf einem ebenen Bühnenboden. Eines ist leer, auf dem anderen steht ein Klavier.')


# ── Ausgangsfiguren zu C ──────────────────────────────────────────────────────────────────────────
BAHN_C = [(8, 116), (84, 36), (142, 80), (206, 4), (268, 80), (330, 138)]


def f_bahn():
    p = BAHN_C
    wagen = recht(-12, -13, 24, 9, '#c9543f', TINTE, 3, 1.3) + kreis(-7, -3.4, 3.2, '#5a5040') + kreis(7, -3.4, 3.2, '#5a5040') + kreis(0, -18, 4.5, GRAU, GRAU)
    s = bahn(p) + auf_bahn(p, 14, wagen) + ''.join(hilf(x1, -h, x2, -h) for x1, x2, h in ((142, 268, 80), (8, 300, 116)))
    s += text(12, -146, 'A', mehr=' font-weight="600"') + marke(84, 36, 'B') + marke(142, 80, 'C') + marke(206, 4, 'D') + marke(268, 80, 'E', 12, -8) + marke(330, 138, 'F', 12, -2)
    return svg(s, 0, -162, 340, 16, 'Eine Bahn beginnt beim Punkt A und führt über das Tal B, den Hügel C, das tiefste Tal D und den Punkt E hinauf zum Punkt F. C und E liegen gleich hoch. F liegt höher als A.')


def f_baum():
    q = 24
    h = 7.2 * q
    s = f'<path d="M-10 0 H190 V6 H-10 Z" fill="#cfe0c4"/>' + linie(-10, 0, 190, 0, '#5f8a4e', 2)
    s += f'<path d="M58 0 Q66 -44 62 -110 H80 Q76 -44 86 0 Z" fill="#a07a50" stroke="{TINTE}" stroke-width="1.5"/>' + zug([(74, -104), (112, -150), (128, -h - 12)], '#a07a50', 6)
    s += ''.join(kreis(x, y, r, '#8fb37f', '#5f8a4e', 1.2) for x, y, r in ((36, -140, 32), (74, -186, 40), (110, -h - 24, 26), (60, -132, 30), (92, -146, 28)))
    s += linie(130, -h - 14, 130, -h - 5, '#a07a50', 2) + kreis(130, -h, 5, '#7a3f1d') + hilf(136, -h, 168, -h) + mass_rechts(158, -h, 0, '7.2 m') + pfeil(130, -h + 12, 0, 30, GRUEN, 2.2)
    return svg(s, -14, -232, 210, 12, 'Eine Kastanie löst sich von einem Ast in 7.2 Metern Höhe und fällt auf den Boden.')


def f_volleyball():
    q = 46
    s = boden(-10, 160) + zug([(38, -34), (26, -18), (34, -3), (40, -3)], GRAU, 7) + zug([(38, -34), (52, -18), (47, -3), (53, -3)], GRAU, 7) + zug([(38, -34), (42, -58)], GRAU, 11) + zug([(42, -56), (58, -46), (80, -q + 8)], GRAU, 4.8) + kreis(47, -73, 7.5, GRAU, GRAU)
    s += kreis(88, -q, 9, '#fff', TINTE, 1.6) + f'<path d="M80 {-q - 3} Q88 {-q + 2} 96 {-q - 3} M86 {-q - 9} Q90 {-q} 85 {-q + 8}" fill="none" stroke="{GRAU}" stroke-width="1.1"/>'
    s += pfeil(88, -q - 13, 0, -46, GRUEN, 2.2) + zeichen(96, -q - 40, 'v', '0', 'start', GRUEN) + hilf(98, -q, 126, -q) + mass_rechts(118, -q, 0, '1.0 m')
    return svg(s, -14, -118, 170, 14, 'Eine Person schlägt einen Ball 1.0 Meter über dem Boden senkrecht nach oben.')


BAHN_W = [(0, 70), (38, 70), (102, 4), (170, 87), (222, 48), (286, 114), (330, 114)]


def f_pumptrack():
    p = BAHN_W
    s = bahn(p, '#ded6c3') + f'<g transform="translate(24 -71)">{mini_velo()}</g>' + pfeil(50, -80, 34, 0, GRUEN, 2.2) + zeichen(68, -92, 'v', 'A', 'middle', GRUEN)
    s += marke(36, 70, '', 0) + text(36, -50, 'A', mehr=' font-weight="600"') + marke(102, 4, 'B', 14) + marke(170, 87, 'C', 14) + marke(296, 114, 'D', 14)
    return svg(s, -6, -140, 336, 16, 'Eine Bahn mit Wellen für Velos. Das Velo fährt bei A nach rechts, danach kommen die Mulde B, die Welle C, eine zweite Mulde und die höchste Stelle D.')


def f_prellbock():
    s = boden(-10, 330) + linie(-10, -1.5, 330, -1.5, TINTE, 3)
    s += recht(16, -26, 150, 7, GRAU) + recht(20, -80, 142, 54, '#c98b6b') + ''.join(linie(x, -80, x, -26, GRAU, 1.2) for x in (44, 68, 92, 116, 140)) + recht(62, -66, 58, 20, '#fff', GRAU, 3, 1) + text(91, -51, '18 t', gr=14)
    s += ''.join(rad(x, 9, -3) for x in (36, 56, 126, 146)) + recht(166, -27, 8, 9, GRAU, GRAU, 1) + tempo(182, -58, 44)
    s += recht(226, -31, 5, 17, TINTE, TINTE, 1) + liegende_feder(231, 276, -22.5, 7, 6) + recht(276, -52, 14, 51, GRAU) + zug([(290, -46), (314, -3)], GRAU, 6) + zug([(290, -22), (302, -3)], GRAU, 5) + text(276, -62, 'Prellbock', gr=13)
    return svg(s, -14, -98, 334, 14, 'Ein Güterwagen mit 18 Tonnen rollt nach rechts auf einen Prellbock zu. Am Prellbock sitzt ein Puffer mit einer Feder.')


def f_seilsturz():
    s = boden(-10, 270) + recht(18, -300, 10, 299, GRAU, GRAU, 0) + recht(18, -308, 130, 9, GRAU) + zug([(28, -262), (62, -300)], GRAU, 5) + recht(112, -300, 12, 7, TINTE, TINTE, 1)
    koerper = lambda y, blass='': f'<g{blass}>' + recht(103, y, 30, 34, '#d9a441', TINTE, 4) + kreis(118, y - 2, 3, TINTE) + '</g>'
    s += linie(118, -293, 118, -220, GRAU, 1.6) + koerper(-216) + f'<path d="M138 -299 C142 -230 154 -182 148 -170 C142 -160 126 -180 119 -217" fill="none" stroke="#6a3d9a" stroke-width="2.4"/>'
    s += koerper(-134, ' opacity="0.35"') + koerper(-86, ' opacity="0.35"')
    s += ''.join(hilf(138, y, 170, y) for y in (-216, -134, -86)) + mass_rechts(160, -216, -134, '4.0 m') + mass_rechts(160, -134, -86, 'Dehnung')
    s += text(176, -212, 'Start', 'start', gr=13) + text(64, -120, 'Seil', 'middle', gr=13) + text(64, -105, 'gestreckt', 'middle', gr=13) + text(64, -74, 'tiefster', 'middle', gr=13) + text(64, -59, 'Punkt', 'middle', gr=13)
    s += text(98, -194, '70 kg', 'end', gr=13)
    return svg(s, -14, -316, 240, 14, 'Ein Prüfkörper hängt unter einem Ausleger an einem lose durchhängenden Seil. Er fällt 4.0 Meter frei, bis das Seil gestreckt ist. Danach dehnt sich das Seil bis zum tiefsten Punkt.')


def f_klinke():
    s = boden(-84, 166) + recht(-14, -12, 110, 11, GRAU) + linie(41, -12, 41, -302, '#aab4bf', 5)
    s += feder(41, -44, -12, 17, 4) + recht(8, -50, 66, 6, TINTE, TINTE, 1) + recht(80, -64, 8, 52, GRAU, GRAU, 1) + f'<path d="M80 -60 L70 -54 L80 -52 Z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.2"/>' + text(94, -52, 'Klinke', 'start', gr=13)
    s += recht(14, -194, 54, 22, '#8fa3b5') + recht(20, -208, 42, 13, '#d9a441') + linie(41, -194, 41, -172, GRAU, 1) + text(76, -178, 'Hauptstück', 'start', gr=13) + text(70, -199, 'Zusatzscheibe', 'start', gr=13)
    s += hilf(-34, -172, 12, -172) + hilf(-34, -50, 6, -50) + mass_senkrecht(-22, -172, -50, '0.90 m')
    return svg(s, -88, -308, 170, 14, 'Ein Gewicht aus Hauptstück und Zusatzscheibe gleitet an einer senkrechten Stange. Unten ist die Feder mit dem Teller in der tiefsten Lage gezeichnet, dort rastet eine Klinke ein. Der Start liegt 0.90 Meter über dieser tiefsten Lage.')


def f_seilschwung():
    x, y, l = 170, -236, 172                                      # 28.7 Bildpunkte je Meter
    P = lambda w_, q=l: (x + q * math.sin(math.radians(w_)), y + q * math.cos(math.radians(w_)))
    (ax, ay), (bx, by), (cx, cy) = P(-50), P(0), P(25)
    s = f'<path d="M58 6 H300 V44 H58 Z" fill="#cfe3ee"/>' + linie(60, 6, 300, 6, '#7fa8bd', 1.6) + f'<path d="M-52 44 V{ay + 47:.1f} H{ax + 10:.1f} L56 -40 L62 6 L68 44 Z" fill="#d9d6cf" stroke="{GRAU}" stroke-width="1.5" stroke-linejoin="round"/>'
    g = ay + 47
    s += f'<path d="M-34 {g:.1f} Q-26 -170 -30 -214 L-24 -250 Q60 -252 184 -240 V-234 Q60 -240 -10 -222 Q-14 -160 -6 {g:.1f} Z" fill="#a07a50" stroke="{TINTE}" stroke-width="1.4" stroke-linejoin="round"/>' + ''.join(kreis(a, b, r, '#8fb37f', '#5f8a4e', 1.2) for a, b, r in ((-22, -262, 26), (22, -262, 20), (188, -244, 13), (112, -258, 14)))
    s += linie(x, y - 2, ax, ay, TINTE, 2) + hilf(x, y, bx, by) + hilf(x, y, cx, cy) + f'<path d="M{z(ax)} {z(ay)} A{l} {l} 0 0 0 {z(cx)} {z(cy)}" fill="none" stroke="{GRAU}" stroke-width="1.4"{STRICH}/>'
    s += bogen(x, y, 58, 220, 270, '50°', 10) + bogen(x, y, 84, 270, 295, '25°', 12)
    s += zug([(ax, ay), (ax - 9, ay + 10), (ax - 14, ay + 6)], GRAU, 4) + zug([(ax - 14, ay + 6), (ax - 11, ay + 24)], GRAU, 9) + zug([(ax - 11, ay + 25), (ax - 4, ay + 34), (ax - 9, ay + 44), (ax - 3, ay + 44)], GRAU, 5.5) + kreis(ax - 16, ay - 5, 6.5, GRAU, GRAU)
    s += kreis(bx, by, 4, TINTE) + kreis(cx, cy, 4, TINTE) + text(bx - 9, by - 7, 'B', 'end', mehr=' font-weight="600"') + text(cx + 9, cy + 8, 'C', 'start', mehr=' font-weight="600"') + text(ax + 21, ay + 6, 'A', 'start', mehr=' font-weight="600"')
    ux, uy = P(-50, l * 0.55)
    s += text(ux - 6, uy - 8, '6.0 m', 'end') + text(230, 29, 'See', gr=13)
    return svg(s, -56, -292, 304, 46, 'Eine Person steht auf einem Felsen an einem See und hält sich an einem 6.0 Meter langen Seil, das über dem Wasser an einem Ast hängt. Bei A ist das Seil 50 Grad ausgelenkt, B ist der tiefste Punkt, bei C ist es auf der anderen Seite 25 Grad ausgelenkt.')


def f_eimerrolle():
    eimer = lambda x, y, name: (f'<path d="M{x - 21} {y} Q{x} {y - 30} {x + 21} {y}" fill="none" stroke="{TINTE}" stroke-width="1.8"/><polygon points="{x - 25},{y} {x + 25},{y} {x + 20},{y + 36} {x - 20},{y + 36}" fill="#d5dbe2" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
                                + text(x, y + 23, name, gr=13))
    s = boden(-60, 194) + linie(-46, -194, -46, -1, GRAU, 6) + linie(176, -194, 176, -1, GRAU, 6) + recht(-54, -202, 238, 9, '#aab4bf') 
    s += f'<path d="M61 -117 V-160 A32 32 0 0 1 125 -160 V-52" fill="none" stroke="{TINTE}" stroke-width="2"/>' + kreis(93, -160, 31, FLAECHE) + linie(93, -194, 93, -156, GRAU, 6) + kreis(93, -160, 3.4, '#fff', TINTE, 1.4)
    s += eimer(61, -102, '3.0 kg') + eimer(125, -37, '2.0 kg') + hilf(10, -66, 38, -66) + mass_senkrecht(22, -66, 0, '0.80 m')
    return svg(s, -64, -210, 198, 14, 'Zwei Eimer hängen an einem Seil über einer festen Rolle. Der linke mit 3.0 Kilogramm hängt 0.80 Meter über dem Boden, der rechte mit 2.0 Kilogramm steht auf dem Boden.')


# ── Ausgangsfiguren zu D ──────────────────────────────────────────────────────────────────────────
BAHN_D = [(0, 112), (32, 112), (92, 4), (258, 4), (318, 66), (340, 66)]


def f_kistenbahn():
    p = BAHN_D                                                    # 41.5 Bildpunkte je Meter
    s = bahn(p, '#e4e8ec') + recht(92, -4, 166, 7, HOLZ, TINTE, 0, 1.2) + ''.join(linie(x, -4, x, 3, '#b98f55', 1) for x in range(112, 256, 20))
    s += recht(4, -137, 28, 24, HOLZ) + linie(4, -125, 32, -125, '#b98f55', 1) + pfeil(38, -125, 38, 0, GRUEN, 2.2) + zeichen(57, -136, 'v', 'A', 'middle', GRUEN)
    s += text(18, -96, 'A', mehr=' font-weight="600"') + marke(92, 4, 'B', 12, 8) + marke(258, 4, 'C', 12, -8) + marke(324, 66, 'D', 12) + mass(92, 258, 24, 'Holzboden, 4.0 m')
    s += hilf(34, -112, 136, -112) + mass_rechts(124, -112, -4, '2.60 m') + hilf(222, -66, 324, -66) + mass_senkrecht(234, -66, -4, '1.50 m')
    return svg(s, -4, -154, 344, 50, 'Eine Holzkiste startet bei A, 2.60 Meter über dem Boden einer Mulde. Zwischen B und C liegt unten ein 4.0 Meter langer Holzboden. Danach steigt die Bahn bis D, 1.50 Meter über dem Boden der Mulde.')


def f_stange():
    q = 40
    h = 4.5 * q
    s = boden(-14, 186) + recht(-14, -h - 66, 8, h + 66, '#e4ddd0') + recht(178, -h - 66, 8, h + 66, '#e4ddd0') + recht(-10, -h, 76, 9, '#c6c0b4') + recht(120, -h, 62, 9, '#c6c0b4') + recht(-10, -h - 66, 192, 8, '#c6c0b4') + linie(93, -h - 58, 93, -1, '#aab4bf', 6) + recht(76, -6, 34, 5, GRAU)
    s += linie(66, -h - 26, 40, -h - 26, GRAU, 3) + linie(64, -h - 26, 64, -h, GRAU, 3) + linie(42, -h - 26, 42, -h, GRAU, 3)
    y = -h + 44
    s += zug([(80, y + 38), (99, y + 52), (92, y + 74), (98, y + 78)], '#8d5a3a', 7) + zug([(80, y + 38), (76, y + 60), (94, y + 76)], '#8d5a3a', 7) + zug([(80, y + 38), (78, y + 14)], '#8d5a3a', 11) + zug([(78, y + 14), (86, y + 22), (95, y + 8)], '#8d5a3a', 4.6) + zug([(78, y + 14), (84, y + 6), (95, y - 4)], '#8d5a3a', 4.6)
    s += kreis(79, y - 2, 7.5, '#8d5a3a', '#8d5a3a') + f'<path d="M69 {y - 3} a10 10 0 0 1 20 0 z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.2"/>' + mass_senkrecht(154, -h, 0, '') + text(145, -36, '4.5 m', 'end')
    return svg(s, -18, -h - 74, 196, 14, 'Eine Feuerwehrfrau gleitet an einer senkrechten Stange durch eine Deckenöffnung 4.5 Meter hinunter zum Boden.')


def f_roller():
    w_, L = 8, 288
    st = recht(-34, -24, 66, 7, GRAU, TINTE, 3, 1.2) + f'<path d="M-42 -20 Q-44 -36 -26 -38 L-4 -38 Q0 -26 14 -22 L22 -22 L30 -52 H37 L30 -18 H-10 Z" fill="#7f9c86" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>' + rad(-26, 11) + rad(36, 11)
    st += zug([(28, -56), (38, -54)], TINTE, 4) + zug([(-14, -44), (8, -40), (12, -24), (18, -24)], GRAU, 7) + zug([(-14, -44), (-8, -70)], GRAU, 11) + zug([(-8, -68), (10, -58), (29, -56)], GRAU, 4.6) + kreis(-4, -86, 7.5, GRAU, GRAU) + f'<path d="M-14 -87 a10 10 0 0 1 20 0 z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.2"/>'
    s = keil(w_, L) + gedreht(0, 0, w_, f'<g transform="translate(70 0)">{st}</g>' + pfeil(120, -40, 44, 0, GRUEN, 2.2) + zeichen(142, -47, 'v', '', 'middle', GRUEN))
    x1 = L * math.cos(math.radians(w_))
    y1 = -L * math.sin(math.radians(w_))
    u, v = punkt(w_, 224, 20)
    return svg(s + text(u, v, '300 m') + text(60, 17, 'nicht massstäblich', gr=12, farbe=GRAU) + mass_rechts(x1 + 14, y1, 0, '14 m'), -8, -122, x1 + 64, 24, 'Ein Elektroroller mit Person fährt eine 300 Meter lange Strasse hinauf, die 14 Meter Höhe gewinnt. Nicht massstäblich.')


def f_eislauf():
    s = f'<path d="M-10 0 H300 V8 H-10 Z" fill="#dcebf4"/>' + linie(-10, 0, 300, 0, '#7fa8bd', 2)

    def laeufer(x, blass=''):
        return (f'<g{blass}>' + zug([(x, -44), (x + 8, -25), (x + 1, -7), (x + 8, -6)], GRAU, 7) + zug([(x, -44), (x - 11, -26), (x - 26, -14), (x - 21, -10)], GRAU, 7) + linie(x - 4, -1.5, x + 15, -1.5, TINTE, 2.4) + linie(x + 1, -5, x + 1, -2, TINTE, 2) + linie(x + 9, -5, x + 9, -2, TINTE, 2) + linie(x - 31, -9, x - 17, -4, TINTE, 2.4)
                + zug([(x, -44), (x + 8, -68)], GRAU, 11) + zug([(x + 8, -66), (x + 22, -56), (x + 30, -62)], GRAU, 4.6) + zug([(x + 8, -66), (x - 6, -58), (x - 16, -60)], GRAU, 4.6) + kreis(x + 12, -83, 7.5, GRAU, GRAU) + '</g>')
    s += laeufer(40) + tempo(84, -52, 46, '0') + laeufer(250, ' opacity="0.35"') + text(258, -100, 'Stillstand', farbe=GRAU, gr=13) + mass(46, 256, 26, '') + zeichen(151, 46, 's', '', 'middle')
    return svg(s, -14, -114, 304, 54, 'Eine Eisläuferin gleitet ohne sich abzustossen nach rechts aus und steht nach der Strecke s still.')


def f_federklotz():
    s = boden(-10, 326, 62) + recht(0, 0, 320, 9, HOLZ) + linie(18, 9, 18, 61, GRAU, 6) + linie(302, 9, 302, 61, GRAU, 6) + linie(18, 48, 302, 48, GRAU, 3)       # 3 Bildpunkte je Zentimeter
    s += recht(6, -34, 11, 34, GRAU) + liegende_feder(17, 56, -7, 5.5, 7) + recht(56, -13, 12, 12, '#aab4bf', TINTE, 1) + recht(80, -13, 12, 12, 'none', GRAU, 1, 1.2, STRICH)
    s += hilf(56, -15, 56, -34) + hilf(80, -15, 80, -34) + mass(56, 80, -29, '') + text(68, -42, '8.0 cm') + text(98, -4, 'Feder entspannt', 'start', farbe=GRAU, gr=13) + text(160, 30, 'Holztisch', gr=13)
    return svg(s, -14, -62, 330, 76, 'Ein kleiner Stahlklotz drückt auf einem langen Holztisch eine Feder an der Wand um 8.0 Zentimeter zusammen. Gestrichelt ist die Lage, in der die Feder entspannt ist.')


def f_basketball():
    q = 74
    s = boden(-10, 236)
    s += hilf(52, -1.8 * q, 52, 0) + f'<path d="M52 0 Q100 {-2 * 1.35 * q:.1f} 148 0 Q174 {-2 * 0.75 * 1.35 * q:.1f} 200 0" fill="none" stroke="{GRAU}" stroke-width="1.4"{STRICH}/>'       # Bahn der Unterseite
    ball = lambda x, y, o='': f'<g{o}>' + kreis(x, y, 10, '#d98a3d') + f'<path d="M{x - 10} {y} H{x + 10} M{x} {y - 10} V{y + 10}" stroke="{TINTE}" stroke-width="1"/></g>'
    s += ball(52, -1.8 * q - 10) + ball(100, -1.35 * q - 10 + 0) + hilf(20, -1.8 * q, 40, -1.8 * q) + mass_senkrecht(26, -1.8 * q, 0, '1.80 m') + hilf(112, -1.35 * q, 226, -1.35 * q) + mass_rechts(216, -1.35 * q, 0, '1.35 m')
    return svg(s, -36, -1.8 * q - 28, 278, 14, 'Ein Basketball fällt aus 1.80 Metern Höhe, springt vom Boden wieder auf und erreicht 1.35 Meter.')


BAHN_B = [(0, 118), (28, 118), (176, 4), (198, 4)]


def f_biketal():
    s = f'<path d="{kurve(BAHN_B)} L336 -44 V12 H0 Z" fill="#cfe0c4"/><path d="{kurve(BAHN_B)} L336 -44" fill="none" stroke="{TINTE}" stroke-width="2.4" stroke-linejoin="round"/>' + linie(0, 12, 336, 12, GRAU, 1.6)
    s += f'<g transform="translate(24 -119)">{mini_velo()}</g>' + hilf(52, -118, 206, -118) + hilf(60, -4, 176, -4) + mass_senkrecht(74, -118, -4, '')
    s += recht(56, -70, 36, 18, '#fff', '#fff', 2, 0) + text(74, -56, '25 m') + text(150, -84, '180 m Weg', 'start', gr=13) + text(268, -46, 'Gegenhang', gr=13) + text(196, -160, 'nicht massstäblich', gr=12, farbe=GRAU)
    return svg(s, -6, -176, 342, 18, 'Ein Mountainbike steht oben am Hang. Der Weg hinunter ist 180 Meter lang und verliert 25 Meter Höhe. Danach steigt ein Gegenhang gleichmässig an. Nicht massstäblich.')


# ── Ausgangsfiguren zu E ──────────────────────────────────────────────────────────────────────────
def f_hebebuehne():
    h = 78                                                        # 44.6 Bildpunkte je Meter, Auto von vorne
    s = boden(-14, 196) + ''.join(recht(x, -168, 14, 167, '#aab4bf') + recht(x - 6, -7, 26, 6, GRAU) for x in (4, 164)) + recht(4, -176, 174, 8, '#aab4bf')
    s += ''.join(recht(x, -h - 24, 10, 26, '#c9543f', TINTE, 1, 1.2) for x in (16, 156)) + recht(26, -h - 14, 41, 6, GRAU) + recht(115, -h - 14, 41, 6, GRAU) + recht(60, -h - 18, 10, 5, TINTE) + recht(112, -h - 18, 10, 5, TINTE)
    c = recht(51, -16, 13, 16, '#3f3a33', TINTE, 3, 1.2) + recht(118, -16, 13, 16, '#3f3a33', TINTE, 3, 1.2)
    c += f'<path d="M62 -40 L70 -62 Q91 -67 112 -62 L120 -40 Z" fill="#cfd8e2" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>' + recht(45, -44, 9, 6, '#8fa3b5', TINTE, 2, 1.1) + recht(128, -44, 9, 6, '#8fa3b5', TINTE, 2, 1.1)
    c += f'<path d="M50 -18 V-32 Q51 -40 62 -41 H120 Q131 -40 132 -32 V-18 Q132 -14 128 -14 H54 Q50 -14 50 -18 Z" fill="#8fa3b5" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    c += recht(54, -34, 14, 8, '#f6e3a1', GRAU, 3, 1) + recht(114, -34, 14, 8, '#f6e3a1', GRAU, 3, 1) + recht(74, -34, 34, 7, '#5a5040', GRAU, 2, 1) + recht(80, -23, 22, 6, '#fff', GRAU, 1, 0.9)
    s += f'<g transform="translate(0 {-h})">{c}</g>' + hilf(66, -h, 116, -h) + mass_senkrecht(91, -h, 0, '') + text(100, -h / 2 + 5, '1.75 m', 'start')
    return svg(s, -18, -184, 200, 14, 'Ein Auto, von vorne gesehen, steht zwischen den zwei Säulen einer Hebebühne auf ihren Armen. Die Räder sind 1.75 Meter über dem Boden.')


def f_pflug():
    s = f'<path d="M-10 0 H130 L138 9 H-10 Z" fill="#a9805a"/><path d="M130 0 H330 V9 H138 Z" fill="#cfe0c4"/>' + linie(130, 0, 330, 0, '#5f8a4e', 2) + ''.join(f'<path d="M{x} 1 Q{x + 6} -7 {x + 12} 1 Z" fill="#8a6440"/>' for x in range(-8, 100, 12))
    s += zug([(196, -34), (150, -34), (108, -30)], '#c9543f', 5) + ''.join(f'<path d="M{x} -33 L{x + 9} 5 Q{x - 10} 4 {x - 12} -8 Q{x - 4} -10 {x - 6} -33 Z" fill="#aab4bf" stroke="{TINTE}" stroke-width="1.4" stroke-linejoin="round"/>' for x in (118, 144)) + kreis(196, -34, 3.4, TINTE)
    s += f'<path d="M196 -30 V-46 H206 V-88 H244 L252 -54 H292 Q300 -54 300 -44 V-22 H200 Z" fill="#7f9c86" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/>' + f'<path d="M212 -82 H240 L247 -54 H212 Z" fill="#cfd8e2" stroke="{GRAU}" stroke-width="1.2"/>' + linie(276, -54, 276, -74, TINTE, 4)
    s += rad(216, 25, 1) + rad(284, 15, 1) + tempo(248, -100, 46)
    return svg(s, -14, -124, 334, 12, 'Ein Traktor zieht einen Pflug nach rechts über ein Feld.')


def f_pumpe():
    s = f'<path d="M-10 0 H36 V34 H112 V0 H300 V44 H-10 Z" fill="#d9c9a8"/><path d="M36 12 H112 V34 H36 Z" fill="#cfe3ee"/>' + linie(-10, 0, 36, 0, GRAU, 2) + linie(112, 0, 300, 0, GRAU, 2) + zug([(36, 0), (36, 34), (112, 34), (112, 0)], GRAU, 2.4) + linie(37, 12, 111, 12, '#7fa8bd', 1.6)
    s += zug([(84, 26), (84, -14), (128, -14)], '#8fa3b5', 7) + recht(136, -34, 34, 33, '#c9543f') + recht(178, -30, 48, 26, '#d9a441') + recht(170, -20, 8, 6, GRAU) + recht(178, -4, 48, 3.5, GRAU)
    s += zug([(154, -34), (154, -150), (208, -150)], '#8fa3b5', 7) + recht(186, -142, 96, 38, '#fff') + recht(187, -128, 94, 23, '#cfe3ee', 'none', 0) + linie(187, -128, 281, -128, '#7fa8bd', 1.6) + recht(186, -142, 96, 38, 'none') + recht(184, -104, 100, 6, GRAU) + linie(234, -98, 234, -1, GRAU, 5) + linie(277, -98, 277, -1, GRAU, 5) + zug([(208, -150), (208, -136)], '#8fa3b5', 7)
    s += zug([(136, -14), (128, -14)], '#8fa3b5', 7) + text(202, -12, 'Motor', gr=13) + text(120, -40, 'Pumpe', gr=13) + text(234, -152, 'Tank', 'start', gr=13)
    s += hilf(20, 12, 36, 12) + hilf(20, -150, 146, -150) + mass_senkrecht(24, -150, 12, '18 m')
    return svg(s, -28, -170, 304, 48, 'Ein Motor treibt eine Pumpe an. Sie saugt Wasser aus einem Schacht und fördert es durch eine Leitung in einen Tank, 18 Meter höher.')


def f_bus():
    w_, L = 5, 350
    b = f'<path d="M0 -12 V-60 Q0 -68 8 -68 H144 Q154 -68 156 -56 L158 -12 Z" fill="#d9a441" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/>' + ''.join(recht(x, -60, 19, 20, '#cfd8e2', GRAU, 2, 1.1) for x in (8, 31, 54, 77, 100)) + recht(124, -60, 25, 44, '#cfd8e2', GRAU, 2, 1.1) + linie(0, -26, 120, -26, '#b85a00', 3) + rad(34, 12) + rad(112, 12)
    s = keil(w_, L) + gedreht(0, 0, w_, f'<g transform="translate(76 0)">{b}</g>' + pfeil(246, -40, 48, 0, GRUEN, 2.2) + zeichen(270, -47, 'v', '', 'middle', GRUEN))
    x1, y1 = L * math.cos(math.radians(w_)), -L * math.sin(math.radians(w_))
    return svg(s + text(60, 17, 'nicht massstäblich', gr=12, farbe=GRAU), -6, -104, x1 + 6, 24, 'Ein Reisebus fährt eine ansteigende Strasse hinauf. Nicht massstäblich.')


def f_turbine():
    s = f'<path d="M-10 8 V-168 H78 L236 -22 H330 V8 Z" fill="#dfe3d6" stroke="none"/>' + zug([(-10, -168), (6, -168)], GRAU, 2) + zug([(62, -168), (78, -168), (236, -22), (330, -22)], GRAU, 2)
    s += f'<path d="M6 -168 V-146 H62 V-168" fill="#cfe3ee" stroke="{TINTE}" stroke-width="2"/>' + f'<path d="M7 -163 H61" stroke="#7fa8bd" stroke-width="1.6"/>' + zug([(62, -152), (82, -152), (222, -23), (252, -23)], '#8fa3b5', 6)
    s += recht(244, -66, 66, 44, '#f4efe4') + f'<polygon points="236,-66 277,-92 318,-66" fill="#c98b6b" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>' + kreis(262, -36, 11, '#aab4bf') + ''.join(linie(262, -36, 262 + 10 * math.cos(k * math.pi / 3), -36 + 10 * math.sin(k * math.pi / 3), TINTE, 1.2) for k in range(6)) + recht(280, -45, 22, 18, '#d9a441') + linie(273, -36, 280, -36, GRAU, 4)
    s += zug([(262, -25), (262, -10), (330, -10)], '#8fa3b5', 6) + text(292, 4, 'Auslauf', gr=12, farbe=GRAU)
    s += text(34, -176, 'Speicher', gr=13) + text(268, -102, 'Turbine, Generator', gr=13) + hilf(62, -163, 200, -163) + hilf(180, -22, 236, -22) + mass_senkrecht(188, -163, -22, '') + text(196, -134, '85 m', 'start')
    return svg(s, -14, -194, 340, 12, 'Aus einem Speicher am Berg führt eine Leitung 85 Meter tiefer zu einem Häuschen mit Turbine und Generator.')


def f_ertrag():
    """Drei kleine Energie-Zeit-Diagramme zur Auswahl; Diagramm 2 ist das Integral von SOLAR."""
    b, h = 88, 62
    kurven = ([(t, t / 24) for t in (0, 24)], [(t / 4, ertrag(SOLAR, t / 4) / ertrag(SOLAR, 24)) for t in range(97)], [(t, p / 4) for t, p in SOLAR])
    s = ''
    for i, k in enumerate(kurven):
        x = i * (b + 26)
        s += pfeil(x, 0, b + 6, 0, TINTE, 1.4) + pfeil(x, 0, 0, -h - 14, TINTE, 1.4) + zeichen(x + b + 2, 16, 't', '', 'middle') + zeichen(x + 8, -h - 6, 'E', '', 'start')
        s += '<polyline points="' + ' '.join(f'{z(x + t / 24 * (b - 6))},{z(-e * h * 0.86)}' for t, e in k) + f'" fill="none" stroke="{BLAU}" stroke-width="2.6" stroke-linejoin="round"/>' + text(x + b / 2, 34, f'Diagramm {i + 1}', gr=13)
    return svg(s, -8, -h - 24, 3 * b + 66, 42, 'Drei Energie-Zeit-Diagramme. Diagramm 1: gleichmässig ansteigende Gerade. Diagramm 2: zuerst waagrecht, dann immer steiler, dann wieder flacher und am Schluss waagrecht auf dem höchsten Wert. Diagramm 3: steigt, bleibt gleich und sinkt wieder auf null.')


# ── Ausgangsfigur zu F ────────────────────────────────────────────────────────────────────────────
def f_erde():
    sonne, waerme = '#d99a1c', '#b3261e'
    s = f'<circle cx="150" cy="0" r="66" fill="none" stroke="#9db8c9" stroke-width="10" stroke-opacity="0.45"/>' + kreis(150, 0, 54, '#7fa8bd') + f'<path d="M118 -28 Q134 -48 156 -40 Q160 -22 142 -14 Q128 -2 120 -10 Z M160 2 Q184 -6 190 12 Q182 34 168 40 Q156 24 160 2 Z" fill="#8fb37f" stroke="#5f8a4e" stroke-width="1"/>'
    s += kreis(-46, 0, 26, '#f2c94c', sonne) + ''.join(linie(-46 + 32 * math.cos(k * math.pi / 6), 32 * math.sin(k * math.pi / 6), -46 + 40 * math.cos(k * math.pi / 6), 40 * math.sin(k * math.pi / 6), sonne, 2.4) for k in range(12) if k)
    s += strom(0, 0, 84, 0, sonne, 14) + strom(96, -44, -56, -44, sonne, 4.2) + strom(212, 0, 74, 0, waerme, 9.8)
    s += ''.join(kreis(x, y, 11, '#fff', TINTE, 1.4) + text(x, y + 5, n, mehr=' font-weight="600"') for x, y, n in ((40, -24, '1'), (48, -106, '2'), (244, -24, '3')))
    s += text(-46, 58, 'Sonne') + text(150, 92, 'Erde') + text(222, 30, 'ins Universum', 'start', gr=13) + text(30, 100, 'nicht massstäblich', gr=12, farbe=GRAU)
    return svg(s, -92, -124, 324, 106, 'Energieströme der Erde. Pfeil 1 führt von der Sonne zur Erde, Pfeil 2 von der Erde schräg zurück, Pfeil 3 von der Erde ins Universum.')


# ── Ausgangsfiguren zu Anwendung und Zusatz ───────────────────────────────────────────────────────
def f_seilrutsche():
    s = f'<path d="M-10 0 H330 V7 H-10 Z" fill="#cfe0c4"/>' + linie(-10, 0, 330, 0, '#5f8a4e', 2)
    s += linie(30, -174, 30, -1, '#a07a50', 8) + linie(296, -128, 296, -1, '#a07a50', 8) + recht(-6, -80, 72, 8, HOLZ, TINTE, 0, 1.2) + linie(0, -72, 0, -1, '#a07a50', 5) + linie(62, -72, 62, -1, '#a07a50', 5) + zug([(296, -120), (324, -2)], GRAU, 3) + zug([(30, -168), (2, -80)], GRAU, 3)
    seil = lambda x: -104 - 64 * ((236 - x) / 206) ** 2 if x < 236 else -104 - 16 * ((x - 236) / 60) ** 2      # tiefste Stelle bei x = 236
    s += zug([(x, seil(x)) for x in range(30, 297, 14)] + [(296, -120)], TINTE, 2.2)

    def kind(x, blass=''):
        y = seil(x)
        return (f'<g{blass}>' + kreis(x - 5, y - 3.5, 3.5, '#aab4bf', TINTE, 1.2) + kreis(x + 5, y - 3.5, 3.5, '#aab4bf', TINTE, 1.2) + recht(x - 8, y - 1, 16, 5, GRAU, GRAU, 1) + linie(x, y + 4, x, y + 52, TINTE, 1.8) + recht(x - 11, y + 50, 22, 5, '#c9543f', TINTE, 2, 1.2)
                + zug([(x - 2, y + 46), (x + 12, y + 47), (x + 14, y + 62)], GRAU, 5.5) + zug([(x - 2, y + 46), (x - 1, y + 28)], GRAU, 9) + zug([(x - 1, y + 30), (x + 6, y + 34), (x + 1, y + 20)], GRAU, 3.6) + kreis(x - 4, y + 16, 6, GRAU, GRAU) + '</g>')
    s += kind(56) + kind(236, ' opacity="0.4"')
    y1, y2 = seil(56) + 50, seil(236) + 50
    return svg(s + hilf(70, y1, 168, y1) + hilf(150, y2, 222, y2) + mass_senkrecht(158, y1, y2, '3.2 m') + text(60, -182, 'Start', gr=13) + text(180, -18, 'nicht massstäblich', gr=12, farbe=GRAU), -14, -196, 334, 12,
               'Ein Kind sitzt auf dem Teller einer Seilrutsche. Zwischen Start und tiefster Stelle liegen 3.2 Meter Höhe. Nicht massstäblich.')


def f_ramme():
    s = f'<path d="M-30 0 H190 V44 H-30 Z" fill="#d9c9a8"/>' + linie(-30, 0, 190, 0, GRAU, 2)
    s += recht(120, -222, 9, 221, '#aab4bf') + recht(96, -10, 86, 9, GRAU) + zug([(178, -8), (128, -110)], GRAU, 4) + recht(56, -232, 106, 9, '#aab4bf') + ''.join(kreis(x, -208, 9, FLAECHE) + linie(x, -224, x, -208, TINTE, 2) + kreis(x, -208, 2.4, TINTE) for x in (70, 142))
    s += recht(61, -58, 18, 96, HOLZ) + f'<path d="M61 38 L70 43 L79 38 Z" fill="{GRAU}"/>' + f'<path d="M61 -188 V-208 A9 9 0 0 1 70 -217 H142 A9 9 0 0 1 151 -208 V-22" fill="none" stroke="{TINTE}" stroke-width="1.6"/>'
    s += recht(44, -188, 52, 36, '#8fa3b5') + text(70, -165, '600 kg', gr=13) + recht(96, -182, 24, 6, GRAU, GRAU, 1) + recht(96, -164, 24, 6, GRAU, GRAU, 1) + recht(138, -26, 26, 16, '#c9543f', TINTE, 2, 1.2) + kreis(151, -18, 5, '#efeade', TINTE, 1.2)
    s += hilf(16, -152, 42, -152) + hilf(16, -58, 58, -58) + mass_senkrecht(26, -152, -58, '1.8 m') + text(52, 22, 'Pfahl', 'end', gr=13)
    return svg(s, -38, -238, 196, 48, 'Ein Rammbär mit 600 Kilogramm hängt an einem Seil, das oben über zwei Rollen zu einer Winde führt, 1.8 Meter über einem Pfahl, der schon im Boden steckt.')


def f_rolltreppe():
    x0, y0, n, b, h = 46, -14, 12, 18, 10.4
    s = boden(-10, 334, 11) + recht(302, -n * h + 8, 12, n * h + 2, '#c6c0b4') + f'<path d="M-6 0 H{x0} L{x0 + n * b} {z(-n * h + 1)} H330 V{z(-n * h + 11)} H{x0 + n * b + 5} L{x0 + 7} 10 H-6 Z" fill="#d9d6cf" stroke="{GRAU}" stroke-width="1.4" stroke-linejoin="round"/>'
    p = [(6, -2)] + [q for i in range(n + 1) for q in ((x0 + i * b - 10, -2 - i * h), (x0 + i * b - 10, -2 - (i + 1) * h if i < n else -2 - i * h))] + [(322, -2 - n * h)]
    s += zug(p, TINTE, 1.8) + zug([(16, -34), (x0 - 4, -34), (x0 + n * b - 4, -34 - n * h), (314, -34 - n * h)], GRAU, 4)
    s += ''.join(linie(x, -34 - max(0, (x - x0 + 4)) / b * h, x, -4 - max(0, (x - x0 + 10)) / b * h, GRAU, 1.6) for x in (24,)) + linie(306, -34 - n * h, 306, -2 - n * h, GRAU, 1.6)
    for i in (1, 4, 6, 9):
        s += f'<g transform="translate({x0 + i * b - 1} {z(-2 - (i + 1) * h)}) scale(0.72)">{stehend(0, 0, GRAU if i % 2 else "#8d8069", 1, ((7, 48), (12, 36)))}</g>'
    y1 = -2 - n * h
    return svg(s + hilf(58, -2, 262, -2) + mass_senkrecht(252, y1, -2, '5.4 m'), -12, y1 - 74, 334, 16, 'Eine Rolltreppe mit mehreren Personen führt 5.4 Meter in die Höhe.')


def f_katapult():
    p = [(0, 12), (132, 12), (246, 124), (330, 66)]
    s = bahn(p) + ''.join(linie(x, -12, x, 0, GRAU, 2) for x in range(12, 130, 18))
    wagen = ''.join(recht(x, -15, 26, 11, '#c9543f', TINTE, 3, 1.3) + kreis(x + 6, -3.4, 3.2, '#5a5040') + kreis(x + 20, -3.4, 3.2, '#5a5040') + kreis(x + 9, -20, 4, GRAU, GRAU) + kreis(x + 18, -20, 4, GRAU, GRAU) for x in (-28, 0))
    s += f'<g transform="translate(36 -13)">{wagen}</g>' + mass(8, 132, -50, '') + text(70, -60, '50 m') + pfeil(68, -26, 34, 0, lernpfad_bild.ORANGE, 3) + zeichen(112, -21, 'F', '', 'start', lernpfad_bild.ORANGE)
    s += marke(246, 124, 'Kuppe', 12) + hilf(132, -12, 262, -12) + mass_senkrecht(246, -118, -12, '26 m')
    return svg(s, -8, -152, 336, 16, 'Ein Achterbahnzug wird auf 50 Metern waagrechter Strecke nach rechts beschleunigt. Danach fährt er ohne Antrieb auf eine 26 Meter hohe Kuppe. Nicht massstäblich.')


def f_pass():
    p = [(0, 0), (166, 96), (332, 0)]
    s = bahn(p, '#dfe3d6', 10) + auf_bahn(p, 44, f'<g transform="scale(0.45)">{auto()}</g>') + marke(166, 96, 'Passhöhe', 14) + mass_senkrecht(166, -90, 0, '900 m') + hilf(-2, 0, 334, 0)
    s += text(92, -84, '12 km', 'end', gr=13) + text(242, -84, '12 km', 'start', gr=13)
    return svg(s, -8, -126, 340, 14, 'Eine Strasse führt 12 Kilometer weit auf einen Pass, der 900 Meter höher liegt, und auf der anderen Seite 12 Kilometer weit hinunter auf die gleiche Höhe. Nicht massstäblich.')


def f_messen():
    x1, h = 118, 74
    w_ = math.degrees(math.atan2(h, x1 - 14))
    s = boden(-10, 316) + f'<polygon points="14,-1 14,{-h} {x1},-1" fill="{FLAECHE}" stroke="{TINTE}" stroke-width="2" stroke-linejoin="round"/>'
    s += f'<g transform="translate(14 {-h}) rotate({z(w_)})">' + recht(4, -19, 28, 18, HOLZ) + '</g>' + recht(262, -20, 28, 18, HOLZ, GRAU, 2, 1.4, STRICH)
    a = (14 + 18 * math.cos(math.radians(w_)) + 10 * math.sin(math.radians(w_)), -h + 18 * math.sin(math.radians(w_)) - 10 * math.cos(math.radians(w_)))
    s += kreis(*a, 2.6, TINTE) + kreis(276, -11, 2.6, TINTE) + hilf(a[0], a[1], a[0], 30) + hilf(276, -11, 276, 30) + mass(a[0], 276, 24, '') + zeichen((a[0] + 276) / 2, 42, 'd', '', 'middle')
    s += hilf(a[0], a[1], 172, a[1]) + hilf(150, -11, 276, -11) + mass_rechts(162, a[1], -11, '') + zeichen(172, (a[1] - 11) / 2 + 5, 'h', '', 'start') + text(44, a[1] - 14, 'Start', 'start', gr=13) + text(276, -30, 'Stillstand', gr=13)
    return svg(s, -14, a[1] - 34, 320, 52, 'Ein Klotz gleitet eine schiefe Ebene hinunter und kommt auf dem waagrechten Boden zum Stillstand. h ist der Höhenunterschied, d der waagrechte Abstand zwischen Start und Stillstand.')


def f_federteller():
    s = boden(-14, 222)
    for x, oben, last, name in ((36, -100, -100, 'gerade berührt'), (168, -72, -72, 'langsam abgesetzt')):
        s += recht(x - 34, -7, 68, 6, GRAU) + feder(x, oben + 5, -7, 12, 6) + recht(x - 26, oben, 52, 5, TINTE, TINTE, 1) + recht(x - 23, last - 38, 46, 38, '#c79a5c') + text(x, last - 14, '5.0 kg', gr=13) + text(x, 24, name, gr=13)
    s += linie(36, -170, 36, -138, TINTE, 1.8) + kreis(36, -139, 2.6, TINTE) + linie(-2, -174, -2, -1, GRAU, 5) + recht(-6, -178, 60, 8, '#aab4bf') + hilf(64, -100, 143, -100) + hilf(193, -100, 234, -100) + hilf(196, -72, 234, -72) + mass_rechts(226, -100, -72, '4.0 cm')
    return svg(s, -18, -186, 290, 32, 'Links hängt eine Kiste mit 5.0 Kilogramm an einem Faden und berührt gerade den Teller einer entspannten Feder. Rechts steht sie ruhig darauf, die Feder ist um 4.0 Zentimeter zusammengedrückt.')


def f_zweifedern():
    s = recht(-12, -96, 10, 172, '#8d8069', TINTE, 0)
    y = -74
    s += liegende_feder(-1, 104, y, 8, 10) + kreis(104, y, 3, TINTE) + liegende_feder(104, 172, y, 8, 6).replace('stroke-width="2.2"', 'stroke-width="3.6"') + pfeil(172, y, 50, 0, ORANGE, 3) + zeichen(228, y + 5, 'F', '', 'start', ORANGE) + text(52, y - 14, 'weich', gr=13) + text(138, y - 14, 'hart', gr=13)
    s += liegende_feder(-1, 104, 8, 8, 10) + liegende_feder(-1, 104, 48, 8, 10).replace('stroke-width="2.2"', 'stroke-width="3.6"') + recht(104, -8, 8, 72, GRAU) + pfeil(112, 34.7, 50, 0, ORANGE, 3) + zeichen(168, 39.7, 'F', '', 'start', ORANGE) + text(52, -6, 'weich', gr=13) + text(52, 34, 'hart', gr=13)
    return svg(s + text(270, y + 5, 'Fall 1', 'start', gr=13) + text(270, 39.7, 'Fall 2', 'start', gr=13), -16, -104, 312, 80, 'Fall 1: Eine weiche und eine harte Feder hängen hintereinander an einer Wand, eine Kraft zieht am Ende. Fall 2: Dieselben Federn sind nebeneinander zwischen Wand und einer Stange befestigt, eine Kraft zieht an der Stange.')


def f_sbahn():
    s = boden(-10, 330) + linie(-10, -1.5, 330, -1.5, TINTE, 3)
    for x, vorn in ((8, 0), (160, 1)):
        k = f'M{x} -14 V-54 Q{x} -58 {x + 4} -58 H{x + (124 if vorn else 144)} ' + (f'Q{x + 138} -57 {x + 148} -26 Q{x + 150} -14 {x + 140} -14 Z' if vorn else f'Q{x + 148} -58 {x + 148} -54 V-14 Z')
        s += f'<path d="{k}" fill="#c9543f" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/>' + ''.join(recht(x + 10 + i * 28, -50, 20, 15, '#cfd8e2', GRAU, 2, 1.1) for i in range(4 if vorn else 5)) + ''.join(rad(x + u, 6.5, -3) for u in (22, 38, 108, 124))
    s += f'<path d="M286 -52 L298 -30 H282 V-52 Z" fill="#cfd8e2" stroke="{GRAU}" stroke-width="1.1"/>' + recht(155, -44, 6, 26, GRAU, GRAU, 0)
    s += linie(-10, -92, 330, -92, GRAU, 1.6) + zug([(76, -59), (90, -76), (78, -91)], TINTE, 1.8) + linie(68, -92, 88, -92, TINTE, 3) + pfeil(200, -72, 48, 0, GRUEN, 2.2) + zeichen(224, -78, 'v', '', 'middle', GRUEN)
    return svg(s, -14, -102, 334, 14, 'Ein S-Bahn-Zug mit Stromabnehmer fährt unter der Fahrleitung nach rechts.')


# ── Aufgaben ──────────────────────────────────────────────────────────────────────────────────────
STUFEN = [(0, 50), (4, 50), (4, 120), (6, 120), (6, 30), (10, 30)]          # Kraft-Weg-Diagramme: (m, N)
WURZEL = [(0, 0), (0.5, 4), (1, 4), (1.5, 1), (3, 1)]                       # (m, kN)
SOLAR = [(0, 0), (8, 0), (12, 4), (16, 4), (20, 0), (24, 0)]                 # (h, kW)
BUS_W = '(0.36*2.3*0.83*42.6*MJ)'                                            # Motorarbeit aus dem Diesel
BUS_LEER = '(0.75*((16000*kg)*g*95*m + 8000*kg*((60*km/h)**2 - (40*km/h)**2)))'      # Lage- und Bewegungsenergie bei 12 t
PUFFER = [(0, 0), (2, 400), (4, 1600)]                                      # (cm, N)
FORMEN = ('Spannenergie → Bewegungsenergie', 'Bewegungsenergie → Lageenergie', 'Bewegungsenergie → elektrische Energie', 'Strahlungsenergie → elektrische Energie', 'elektrische Energie → thermische Energie')

AUFGABEN = [
 # ── A Arbeit ──
 dict(id='ak1', abschnitt='A', kompetenz='4.3-2', stufe='kern', titel='Arbeit oder keine Arbeit?', lernen='flaeche',
  auftrag=r'Welches Vorzeichen hat die Arbeit, die die genannte Kraft am Körper verrichtet?', teile=[
  w(r'Ein Traktor zieht einen Baumstamm über einen Waldweg. Gemeint ist die Zugkraft auf den Stamm.', VORZEICHEN, 'positiv',
    r'<p>Kraft und Weg haben dieselbe Richtung. Die Zugkraft führt dem Stamm Energie zu.</p>', 'vorzeichen(0)'),
  w(r'Ein Einkaufswagen rollt durch den Laden. Gemeint ist die Normalkraft des Bodens auf den Wagen.', VORZEICHEN, 'null',
    r'<p>Die Normalkraft zeigt nach oben, der Weg ist waagrecht. Die Kraft steht senkrecht zum Weg und verrichtet keine Arbeit:</p>\[ \cos 90° = 0 \]', 'vorzeichen(90)'),
  w(r'Ein Karton rutscht über den Boden aus. Gemeint ist die Reibungskraft auf den Karton.', VORZEICHEN, 'negativ',
    r'<p>Die Reibungskraft zeigt gegen den Weg. Sie entzieht dem Karton Bewegungsenergie, darum ist ihre Arbeit negativ:</p>\[ \cos 180° = -1 \]', 'vorzeichen(180)'),
  w(r'Ein Apfel fällt vom Baum. Gemeint ist die Gewichtskraft auf den Apfel.', VORZEICHEN, 'positiv',
    r'<p>Gewichtskraft und Weg zeigen beide nach unten. Der Apfel wird schneller.</p>', 'vorzeichen(0)'),
  w(r'Du drückst ein Bild an die Wand und hältst es dort still. Gemeint ist deine Kraft auf das Bild.', VORZEICHEN, 'null',
    r'<p>Das Bild bewegt sich nicht, der Weg ist null. Ohne Weg gibt es keine Arbeit am Bild, auch wenn deine Arme müde werden.</p>', 'vorzeichen(0, weg=0)'),
 ]),

 dict(id='ak2', abschnitt='A', kompetenz='4.3-2', stufe='kern', titel='Säcke verladen', lernen='kiste', figur=f_saecke(),
  auftrag=r'Zementsäcke mit je \(25\;\text{kg}\) liegen auf einer Palette, \(0.15\;\text{m}\) über dem Boden. Sie kommen auf eine Ladefläche in \(1.10\;\text{m}\) Höhe. Alle Bewegungen sind langsam und gleichmässig.',
  werte=dict(m='25*kg', F='25*kg*g'), teile=[
  t(r'Welche Arbeit verrichtest du, wenn du einen Sack von der Palette auf die Ladefläche hebst?', r'\(W \approx 233\;\text{J}\)',
    r'<p><strong>Ansatz:</strong> Beim langsamen Heben ist deine Kraft gleich gross wie die Gewichtskraft. Kraft und Weg zeigen beide nach oben (Hubarbeit).</p>\[ W = F_G \cdot h = m \cdot g \cdot h \]\[ h = 1.10\;\text{m} - 0.15\;\text{m} = 0.95\;\text{m} \]'
    r'\[ W = 25\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 0.95\;\text{m} \]\[ W \approx 233\;\text{J} \]<p>Es zählt nur der Höhenunterschied, nicht die Höhe über dem Boden.</p>',
    '25*kg*g*1.10*m - 25*kg*g*0.15*m', werte=dict(h='0.95*m', F_G='25*kg*g', W='25*kg*g*0.95*m')),
  w(r'Du trägst den Sack auf konstanter Höhe \(8.0\;\text{m}\) weit zum Lastwagen. Wie gross ist die Arbeit deiner Tragkraft am Sack?', ('grösser als beim Heben', 'gleich gross wie beim Heben', 'null'), 'null',
    r'<p>Die Tragkraft zeigt nach oben, der Weg ist waagrecht. Der Winkel dazwischen beträgt \(90°\), und \(\cos 90° = 0\). Am Sack verrichtest du keine Arbeit, auch wenn du dabei müde wirst.</p>', 'vorzeichen(90, weg=8)'),
  t(r'Später stellst du einen Sack von der Ladefläche langsam auf den Boden. Welche Arbeit verrichtet deine Kraft am Sack?', r'\(W \approx -270\;\text{J}\)',
    r'<p><strong>Ansatz:</strong> Deine Kraft zeigt nach oben, der Weg nach unten. Der Winkel beträgt \(180°\).</p>\[ W = F \cdot s \cdot \cos 180° \]\[ W = 25\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 1.10\;\text{m} \cdot (-1) \]\[ W \approx -270\;\text{J} \]'
    r'<p>Der Sack gibt Lageenergie an dich ab. Du führst ihm keine Energie zu, du bremst ihn.</p>', '25*kg*g*(0*m - 1.10*m)', werte=dict(s='1.10*m', W='-25*kg*g*1.10*m')),

 ]),

 dict(id='ak3', abschnitt='A', kompetenz='4.3-2', stufe='kern', titel='Rasen mähen', lernen='flaeche', figur=f_maeher(),
  auftrag=r'Du schiebst einen Rasenmäher mit konstanter Geschwindigkeit \(25\;\text{m}\) weit über eine ebene Wiese. Dabei drückst du mit \(90\;\text{N}\) längs des Stiels, der unter \(40°\) zum Boden steht.',
  werte=dict(F='90*N', s='25*m', alpha='40*grad'), teile=[
  t(r'Welche Arbeit verrichtest du am Rasenmäher?', r'\(W \approx 1.72\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> Nur die Komponente der Kraft längs des Weges verrichtet Arbeit.</p>\[ W = F \cdot s \cdot \cos\alpha \]\[ W = 90\;\text{N} \cdot 25\;\text{m} \cdot \cos 40° \]\[ W \approx 1724\;\text{J} \approx 1.72\;\text{kJ} \]'
    r'<p>Die senkrechte Komponente drückt den Mäher nur auf den Boden. Sie verrichtet keine Arbeit.</p>', 'laengs(90*N, 40*grad)*25*m', werte=dict(W='90*N*25*m*cos(40*grad)'),
    figur_loesung=vektoren([('', 90 * math.cos(math.radians(40)), -90 * math.sin(math.radians(40)), ORANGE)], 1.5, komponenten=[''], winkel=[(-40, 0, 48, '40°')], achsen=True)),
  t(r'Wie gross ist die Arbeit der Reibungskraft am Mäher?', r'\(W_{\text{Reib}} \approx -1.72\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> Bei konstanter Geschwindigkeit heben sich die Kräfte längs des Weges auf. Die Reibungskraft ist gleich gross wie die waagrechte Komponente deiner Kraft und zeigt gegen den Weg.</p>\[ F_R = F \cdot \cos\alpha \]\[ F_R = 90\;\text{N} \cdot \cos 40° \approx 68.9\;\text{N} \]'
    r'\[ W_{\text{Reib}} = F_R \cdot s \cdot \cos 180° \]\[ W_{\text{Reib}} = 68.94\;\text{N} \cdot 25\;\text{m} \cdot (-1) \]\[ W_{\text{Reib}} \approx -1.72\;\text{kJ} \]'
    r'<p>Zusammen ist die Arbeit am Mäher null: Seine Bewegungsenergie ändert sich nicht. Deine Arbeit wird zu Wärme.</p>',
    '0*J - laengs(90*N, 40*grad)*25*m', werte=dict(F_R='90*N*cos(40*grad)', W_Reib='-90*N*25*m*cos(40*grad)')),
  t(r'Du stellst den Stiel flacher ein, auf \(30°\) zum Boden. Mit welcher Kraft musst du jetzt längs des Stiels drücken, damit deine Arbeit auf derselben Strecke gleich gross ist wie bei a)?', r'\(F_{\text{neu}} \approx 79.6\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Gleiche Arbeit auf gleichem Weg heisst: gleiche Komponente längs des Weges.</p>\[ F_{\text{neu}} \cdot \cos 30° = F \cdot \cos 40° \]\[ F_{\text{neu}} = \frac{F \cdot \cos 40°}{\cos 30°} \]\[ F_{\text{neu}} = \frac{90\;\text{N} \cdot \cos 40°}{\cos 30°} \]\[ F_{\text{neu}} \approx 79.6\;\text{N} \]<p>Je flacher der Stiel, desto kleiner ist die nötige Kraft.</p>',
    '90*N*(laengs(90*N, 40*grad)/laengs(90*N, 30*grad))', werte=dict(F_neu='90*N*cos(40*grad)/cos(30*grad)')),
 ]),

 dict(id='ak4', abschnitt='A', kompetenz='4.3-2', stufe='kern', titel='Gartenweg mit drei Belägen', lernen='flaeche',
  figur=graph([(STUFEN, BLAU, '', (0, 0))], 10, 2, 140, 20, ('s', '', 'm'), ('F', '', 'N'), 'Kraft-Weg-Diagramm: 50 Newton von 0 bis 4 Meter, 120 Newton von 4 bis 6 Meter, 30 Newton von 6 bis 10 Meter.'),
  auftrag=r'Du ziehst einen Leiterwagen \(10\;\text{m}\) weit: zuerst über Kies, dann über einen matschigen Rasen, am Schluss über Steinplatten. Das Diagramm zeigt die Zugkraft in Wegrichtung.',
  werte=dict(s='10*m'), teile=[
  t(r'Wie viel Arbeit verrichtest du auf dem ganzen Weg?', r'\(W = 560\;\text{J}\)',
    r'<p><strong>Ansatz:</strong> Die Arbeit ist die Fläche unter der Linie. Hier besteht sie aus drei Rechtecken.</p>\[ W = W_1 + W_2 + W_3 \]\[ W_1 = 50\;\text{N} \cdot 4\;\text{m} = 200\;\text{J} \]\[ W_2 = 120\;\text{N} \cdot 2\;\text{m} = 240\;\text{J} \]\[ W_3 = 30\;\text{N} \cdot 4\;\text{m} = 120\;\text{J} \]\[ W = 200\;\text{J} + 240\;\text{J} + 120\;\text{J} \]\[ W = 560\;\text{J} \]'
    r'<p>Der matschige Rasen ist nur \(2\;\text{m}\) lang und braucht trotzdem am meisten Arbeit.</p>', 'flaeche((0, 50), (4, 50), (4, 120), (6, 120), (6, 30), (10, 30))',
    werte=dict(W='560*J', W_1='200*J', W_2='240*J', W_3='120*J'),
    figur_loesung=graph([(STUFEN, BLAU, '', (0, 0))], 10, 2, 140, 20, ('s', '', 'm'), ('F', '', 'N'), 'Kraft-Weg-Diagramm mit drei Rechtecken: 200 Joule, 240 Joule und 120 Joule.',
                        flaechen=[([(0, 0), (0, 50), (4, 50), (4, 0)], GRUEN, '200 J', (2, 22)), ([(4, 0), (4, 120), (6, 120), (6, 0)], ORANGE, '240 J', (5, 60)), ([(6, 0), (6, 30), (10, 30), (10, 0)], LILA, '120 J', (8, 11))])),
  t(r'Welche konstante Kraft würde auf dem ganzen Weg dieselbe Arbeit verrichten?', r'\(F_{\text{mittel}} = 56\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Das Rechteck mit der Breite \(s\) soll gleich viel Fläche haben.</p>\[ W = F_{\text{mittel}} \cdot s \]\[ F_{\text{mittel}} = \frac{W}{s} \]\[ F_{\text{mittel}} = \frac{560\;\text{J}}{10\;\text{m}} = 56\;\text{N} \]'
    r'<p>Der Mittelwert der drei Kräfte wäre \(67\;\text{N}\). Das ist falsch, weil die drei Strecken nicht gleich lang sind.</p>', '(50*N*4 + 120*N*2 + 30*N*4)/10', werte=dict(W='560*J', F_mittel='56*N')),
 ]),

 dict(id='ak5', abschnitt='A', kompetenz='4.3-2', stufe='kern', titel='Truhe verschieben', lernen='reibung', quelle='Holz auf Holz', figur=f_truhe(),
  auftrag=r'Eine Holztruhe (\(35\;\text{kg}\)) steht auf einem Holzboden. Du schiebst sie waagrecht und mit konstanter Geschwindigkeit \(3.2\;\text{m}\) weit. Gleitreibungszahl für Holz auf Holz: \(\mu_{\text{G}} = 0.4\).',
  werte=dict(m='35*kg', s='3.2*m', mu_G='0.4', F_R='0.4*35*kg*g'), teile=[
  t(r'Mit welcher Kraft musst du schieben?', r'\(F \approx 137\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Bei konstanter Geschwindigkeit ist deine Kraft gleich gross wie die Reibungskraft. Auf waagrechtem Boden ist \(F_N = m \cdot g\).</p>\[ F = F_R = \mu_{\text{G}} \cdot m \cdot g \]\[ F = 0.4 \cdot 35\;\text{kg} \cdot 9.81\;\text{m/s}^2 \]\[ F \approx 137\;\text{N} \]',
    '0.4*35*kg*g', werte=dict(F='0.4*35*kg*g', F_N='35*kg*g')),
  t(r'Welche Arbeit verrichtest du?', r'\(W \approx 439\;\text{J}\)',
    r'<p><strong>Ansatz:</strong> Kraft und Weg haben dieselbe Richtung.</p>\[ W = F \cdot s \]\[ W = 137.3\;\text{N} \cdot 3.2\;\text{m} \approx 439\;\text{J} \]<p>Diese Arbeit erwärmt Truhe und Boden. Sie steckt nachher nicht in der Truhe, anders als beim Heben.</p>',
    '0.4*35*kg*g*3.2*m', werte=dict(F='0.4*35*kg*g', W='0.4*35*kg*g*3.2*m')),

 ]),

 dict(id='ak6', abschnitt='A', kompetenz='4.3-2, 4.3-4', stufe='kern', titel='Motor am Flaschenzug', lernen='regel', figur=f_flaschenzug(),
  auftrag=r'Ein Motor (\(180\;\text{kg}\)) hängt an einem Flaschenzug, bei dem vier Seilstücke die Last tragen. Er wird langsam und gleichmässig \(0.80\;\text{m}\) angehoben. Die Masse von Seil und Rollen ist vernachlässigbar.',
  werte=dict(m='180*kg', h='0.80*m', W_Hub='180*kg*g*0.80*m'), teile=[
  t(r'Welche Hubarbeit braucht es?', r'\(W_{\text{Hub}} \approx 1.41\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> Hubarbeit.</p>\[ W_{\text{Hub}} = m \cdot g \cdot h \]\[ W_{\text{Hub}} = 180\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 0.80\;\text{m} \]\[ W_{\text{Hub}} \approx 1413\;\text{J} \approx 1.41\;\text{kJ} \]', '180*kg*g*0.80*m'),
  t(r'Wie viel Seil musst du durchziehen, und welche Zugkraft brauchst du, wenn die Reibung vernachlässigbar ist?', r'\(s = 3.2\;\text{m}\), \(F_0 \approx 441\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Jedes der vier tragenden Seilstücke wird um \(h\) kürzer.</p>\[ s = 4 \cdot h = 4 \cdot 0.80\;\text{m} = 3.2\;\text{m} \]<p>Ohne Reibung ist deine Arbeit gleich gross wie die Hubarbeit:</p>\[ F_0 \cdot s = W_{\text{Hub}} \]\[ F_0 = \frac{W_{\text{Hub}}}{s} \]\[ F_0 = \frac{1412.6\;\text{J}}{3.2\;\text{m}} \approx 441\;\text{N} \]'
    r'<p>Das ist ein Viertel der Gewichtskraft, dafür ist der Weg viermal so lang. Du sparst Kraft, aber keine Arbeit.</p>', '(4*0.80*m, 180*kg*g/4)', werte=dict(s='3.2*m', F_0='(180*kg*g)/4')),
  t(r'In Wirklichkeit misst du eine Zugkraft von \(510\;\text{N}\). Wie viel Arbeit geht in die Reibung?', r'\(W_R \approx 219\;\text{J}\)',
    r'<p><strong>Ansatz:</strong> Deine Arbeit wird zu Hubarbeit und Reibungsarbeit.</p>\[ F \cdot s = W_{\text{Hub}} + W_R \]\[ W_R = F \cdot s - W_{\text{Hub}} \]\[ F \cdot s = 510\;\text{N} \cdot 3.2\;\text{m} = 1632\;\text{J} \]\[ W_R = 1632\;\text{J} - 1412.6\;\text{J} \approx 219\;\text{J} \]',
    '(510*N - 180*kg*g/4)*4*0.80*m', werte=dict(s='3.2*m', F='510*N', W_R='510*N*3.2*m - 180*kg*g*0.80*m')),
 ]),

 dict(id='av1', abschnitt='A', kompetenz='4.3-2', stufe='vertiefung', titel='Wurzelstock ausreissen',
  figur=graph([(WURZEL, BLAU, '', (0, 0))], 3, 0.5, 5, 1, ('s', '', 'm'), ('F', '', 'kN'), 'Kraft-Weg-Diagramm: Die Kraft steigt bis 0.5 Meter auf 4 Kilonewton, bleibt bis 1 Meter gleich, sinkt bis 1.5 Meter auf 1 Kilonewton und bleibt bis 3 Meter gleich.'),
  auftrag=r'Eine Seilwinde reisst einen Wurzelstock aus dem Boden. Das Diagramm zeigt die Seilkraft in Wegrichtung.', werte=dict(W='5750*J'), teile=[
  t(r'Welche Arbeit verrichtet die Winde auf den \(3\;\text{m}\)?', r'\(W = 5.75\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> Die Arbeit ist die Fläche unter der Linie: ein Dreieck, ein Rechteck, ein Trapez und nochmals ein Rechteck. Mit \(1\;\text{kN} \cdot 1\;\text{m} = 1\;\text{kJ}\) gilt</p>'
    r'\[ W_1 = \frac{1}{2} \cdot 4\;\text{kN} \cdot 0.5\;\text{m} = 1\;\text{kJ} \]\[ W_2 = 4\;\text{kN} \cdot 0.5\;\text{m} = 2\;\text{kJ} \]\[ W_3 = \frac{4\;\text{kN} + 1\;\text{kN}}{2} \cdot 0.5\;\text{m} = 1.25\;\text{kJ} \]\[ W_4 = 1\;\text{kN} \cdot 1.5\;\text{m} = 1.5\;\text{kJ} \]\[ W = W_1 + W_2 + W_3 + W_4 = 5.75\;\text{kJ} \]',
    'flaeche((0, 0), (0.5, 4000), (1, 4000), (1.5, 1000), (3, 1000))', werte=dict(W_1='1*kJ', W_2='2*kJ', W_3='1.25*kJ', W_4='1.5*kJ'),
    figur_loesung=graph([(WURZEL, BLAU, '', (0, 0))], 3, 0.5, 5, 1, ('s', '', 'm'), ('F', '', 'kN'), 'Dasselbe Diagramm, die Fläche ist in vier Teile zerlegt.',
                        flaechen=[([(0, 0), (0.5, 4), (0.5, 0)], GRUEN, '1', (0.36, 1)), ([(0.5, 0), (0.5, 4), (1, 4), (1, 0)], ORANGE, '2', (0.75, 1.8)), ([(1, 0), (1, 4), (1.5, 1), (1.5, 0)], LILA, '3', (1.2, 0.9)), ([(1.5, 0), (1.5, 1), (3, 1), (3, 0)], BERNSTEIN, '4', (2.25, 0.32))])),
  t(r'Nach welcher Strecke hat die Winde die Hälfte dieser Arbeit verrichtet?', r'\(s_{\text{halb}} \approx 0.969\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Gesucht ist die Stelle, bis zu der die Fläche halb so gross ist.</p>\[ \frac{W}{2} = \frac{5.75\;\text{kJ}}{2} = 2.875\;\text{kJ} \]<p>Das Dreieck gibt \(1\;\text{kJ}\), das Rechteck danach muss \(1.875\;\text{kJ}\) beitragen:</p>\[ 4\;\text{kN} \cdot s_2 = 1.875\;\text{kJ} \]\[ s_2 = \frac{1.875\;\text{kJ}}{4\;\text{kN}} = 0.46875\;\text{m} \]'
    r'\[ s_{\text{halb}} = 0.5\;\text{m} + 0.46875\;\text{m} \approx 0.969\;\text{m} \]<p>Auf dem ersten Drittel des Weges steckt also rund die Hälfte der Arbeit.</p>',
    'halbe_flaeche((0, 0), (0.5, 4000), (1, 4000), (1.5, 1000), (3, 1000))', werte=dict(s_2='0.46875*m', s_halb='0.96875*m')),
 ]),

 dict(id='av2', abschnitt='A', kompetenz='4.3-2, 4.3-4', stufe='vertiefung', titel='Materialschlitten am Hang', figur=f_pulka(),
  auftrag=r'Eine Person zieht einen Materialschlitten (\(60\;\text{kg}\)) mit konstanter Geschwindigkeit einen verschneiten Hang hinauf. Auf \(25\;\text{m}\) Weg gewinnt der Schlitten \(7.0\;\text{m}\) Höhe. Das Seil zieht mit \(260\;\text{N}\) und bildet mit dem Hang einen Winkel von \(20°\).',
  werte=dict(m='60*kg', s='25*m', h='7*m', F_S='260*N', alpha='20*grad', W_S='260*N*25*m*cos(20*grad)', E_pot='(60*kg*g)*7*m'), teile=[
  t(r'Welche Arbeit verrichtet die Seilkraft?', r'\(W_S \approx 6.11\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> Es zählt der Winkel zwischen Seil und Weg. Der Weg verläuft längs des Hangs.</p>\[ W_S = F_S \cdot s \cdot \cos\alpha \]\[ W_S = 260\;\text{N} \cdot 25\;\text{m} \cdot \cos 20° \]\[ W_S \approx 6108\;\text{J} \approx 6.11\;\text{kJ} \]', 'laengs(260*N, 20*grad)*25*m'),
  t(r'Wie gross ist die Reibungskraft auf den Schlitten?', r'\(F_R \approx 79.5\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Das Tempo ändert sich nicht. Die Arbeit des Seils wird zu Lageenergie und Reibungsarbeit.</p>\[ W_S = m \cdot g \cdot h + F_R \cdot s \]\[ F_R = \frac{W_S - m \cdot g \cdot h}{s} \]\[ m \cdot g \cdot h = 60\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 7.0\;\text{m} \]\[ m \cdot g \cdot h \approx 4120\;\text{J} \]'
    r'\[ F_R = \frac{6108\;\text{J} - 4120\;\text{J}}{25\;\text{m}} \approx 79.5\;\text{N} \]<p>Dasselbe liefert das Kräftegleichgewicht längs des Hangs.</p>', '260*N*cos(20*grad) - 60*kg*g*(7.0*m)/(25*m)', werte=dict(F_R='(260*N*25*m*cos(20*grad) - 60*kg*g*7*m)/(25*m)', W_R='260*N*25*m*cos(20*grad) - 60*kg*g*7*m'),
    figur_loesung=balken([('Seil', [('Motor', 6108.0)]), ('am Hang', [('pot', 4120.2), ('R', 1987.8)])], 'kJ').replace('Motor</tspan>', 'S</tspan>').replace('Motorarbeit', 'Arbeit des Seils')),
 ]),

 # ── B Energieformen ──
 dict(id='bk1', abschnitt='B', kompetenz='4.3-1', stufe='kern', titel='Von welcher Form in welche?', lernen='formen',
  auftrag=r'Welche Energieumwandlung ist die wichtigste?', teile=[
  w(r'Ein Spielzeugauto mit aufgezogener Feder fährt an.', FORMEN, FORMEN[0], r'<p>Die gespannte Feder entspannt sich und treibt die Räder an.</p>', "umwandlung('Spannenergie', 'Bewegungsenergie')"),
  w(r'Der Dynamo am Vorderrad versorgt das Velolicht.', FORMEN, FORMEN[2], r'<p>Das drehende Rad treibt den Dynamo an. Ohne Treten würde das Velo darum schneller langsamer.</p>', "umwandlung('Bewegungsenergie', 'elektrische Energie')"),
  w(r'Ein Taschenrechner läuft mit einer Solarzelle.', FORMEN, FORMEN[3], r'<p>Die Solarzelle wandelt Licht direkt in elektrische Energie um.</p>', "umwandlung('Strahlungsenergie', 'elektrische Energie')"),
  w(r'Ein Tauchsieder erwärmt Wasser.', FORMEN, FORMEN[4], r'<p>Der Strom erhitzt den Draht im Tauchsieder, dieser das Wasser. Das Wasser hat nachher mehr thermische Energie.</p>', "umwandlung('elektrische Energie', 'thermische Energie')"),
 ]),

 dict(id='bk2', abschnitt='B', kompetenz='4.3-3', stufe='kern', titel='Blumenkiste am Balkon', lernen='pot', figur=f_balkon(),
  auftrag=r'Eine Blumenkiste (\(9.0\;\text{kg}\)) steht auf einem Balkongeländer: \(7.5\;\text{m}\) über dem Garten und \(1.1\;\text{m}\) über dem Balkonboden. Die Garageneinfahrt liegt \(2.5\;\text{m}\) tiefer als der Garten.',
  werte=dict(m='9*kg'), teile=[
  t(r'Wie gross ist die Lageenergie der Kiste gegenüber dem Garten und wie gross gegenüber dem Balkonboden?', r'\(E_{\text{pot,1}} \approx 662\;\text{J}\), \(E_{\text{pot,2}} \approx 97.1\;\text{J}\)',
    r'<p><strong>Ansatz:</strong> Die Höhe wird immer ab dem gewählten Nullniveau gemessen.</p>\[ E_{\text{pot}} = m \cdot g \cdot h \]<p>Nullniveau Garten:</p>\[ E_{\text{pot,1}} = 9.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 7.5\;\text{m} \]\[ E_{\text{pot,1}} \approx 662\;\text{J} \]<p>Nullniveau Balkonboden:</p>\[ E_{\text{pot,2}} = 9.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 1.1\;\text{m} \]\[ E_{\text{pot,2}} \approx 97.1\;\text{J} \]',
    '(9.0*kg*g*7.5*m, 9.0*kg*g*1.1*m)', werte=dict(h='7.5*m', E_pot='9*kg*g*7.5*m', E_pot1='9*kg*g*7.5*m', E_pot2='9*kg*g*1.1*m')),
  t(r'Eine gleiche Kiste steht in der Garageneinfahrt. Wie gross ist ihre Lageenergie gegenüber dem Garten?', r'\(E_{\text{pot,3}} \approx -221\;\text{J}\)',
    r'<p><strong>Ansatz:</strong> Die Einfahrt liegt unter dem Nullniveau, die Höhe ist negativ.</p>\[ E_{\text{pot,3}} = m \cdot g \cdot h_3 \]\[ E_{\text{pot,3}} = 9.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot (-2.5\;\text{m}) \]\[ E_{\text{pot,3}} \approx -221\;\text{J} \]<p>Um sie in den Garten zu heben, musst du ihr \(221\;\text{J}\) zuführen.</p>',
    '9.0*kg*g*(0*m - 2.5*m)', werte=dict(h_3='-2.5*m', E_pot3='-9*kg*g*2.5*m')),
  w(r'Die Kiste fällt vom Geländer in den Garten. «Wie viel Lageenergie sie dabei verliert, hängt vom gewählten Nullniveau ab.»', RF, 'Falsch',
    r'<p>Der Wert der Lageenergie hängt vom Nullniveau ab, die Änderung nicht. Sie hängt nur vom Höhenunterschied ab, hier \(7.5\;\text{m}\).</p>', 'urteil(abs(((9*kg*g*(7.5*m + 0*m) - 9*kg*g*0*m) - (9*kg*g*(7.5*m + 2.5*m) - 9*kg*g*2.5*m)).v) > 1e-6)'),
 ]),

 dict(id='bk3', abschnitt='B', kompetenz='4.3-3', stufe='kern', titel='E-Trottinett', lernen='kin',
  auftrag=r'Eine Person fährt mit einem E-Trottinett. Zusammen haben sie eine Masse von \(95\;\text{kg}\).', werte=dict(m='95*kg', v='20*km/h', E_kin='0.5*95*kg*(20*km/h)**2'), teile=[
  t(r'Wie gross ist die Bewegungsenergie bei \(20\;\text{km/h}\)?', r'\(E_{\text{kin}} \approx 1.47\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> Formel der Bewegungsenergie. Die Geschwindigkeit muss in \(\text{m/s}\) stehen.</p>\[ E_{\text{kin}} = \frac{1}{2} \cdot m \cdot v^2 \]\[ v = \frac{20}{3.6}\;\text{m/s} \approx 5.556\;\text{m/s} \]\[ E_{\text{kin}} = \frac{1}{2} \cdot 95\;\text{kg} \cdot (5.556\;\text{m/s})^2 \]\[ E_{\text{kin}} \approx 1466\;\text{J} \approx 1.47\;\text{kJ} \]'
    r'<p>Wer mit \(20\) statt mit \(5.556\) rechnet, bekommt einen fast \(13\)-mal zu grossen Wert.</p>', '95*kg*(20*km/h)*(20*km/h)/2'),
  t(r'Um wie viele Prozent ist sie bei \(25\;\text{km/h}\) grösser?', r'um rund \(56\;\%\)',
    r'<p><strong>Ansatz:</strong> Bei gleicher Masse wächst die Bewegungsenergie mit dem Quadrat der Geschwindigkeit.</p>\[ \left(\frac{25\;\text{km/h}}{20\;\text{km/h}}\right)^2 = 1.25^2 \approx 1.56 \]\[ 1.56 - 1 = 0.56 = 56\;\% \]<p>Für einen Vergleich brauchst du die Masse nicht und musst auch nicht in \(\text{m/s}\) umrechnen. Die Geschwindigkeit ist nur \(25\;\%\) grösser.</p>',
    '(95*kg*(25*km/h)**2 - 95*kg*(20*km/h)**2)/(95*kg*(20*km/h)**2)'),

 ]),

 dict(id='bk4', abschnitt='B', kompetenz='4.3-3', stufe='kern', titel='Was passiert mit der Energie?', lernen='kin',
  auftrag=r'Eine Grösse ändert sich, alles andere bleibt gleich. Wie gross ist die Energie nachher im Vergleich zu vorher?', teile=[
  w(r'Ein Velo fährt doppelt so schnell. Bewegungsenergie?', FAKTOR, 'viermal so gross', r'<p>Die Geschwindigkeit steht im Quadrat:</p>\[ 2^2 = 4 \]', 'faktor((90*kg*(8*m/s)**2)/(90*kg*(4*m/s)**2))'),
  w(r'Eine Feder wird nur noch halb so weit zusammengedrückt. Spannenergie?', FAKTOR, 'ein Viertel', r'<p>Die Strecke \(s\) steht im Quadrat:</p>\[ \left(\frac{1}{2}\right)^2 = \frac{1}{4} \]', 'faktor((200*N/m*(3*cm)**2)/(200*N/m*(6*cm)**2))'),
  w(r'Ein Anhänger ist doppelt so schwer und fährt halb so schnell. Bewegungsenergie?', FAKTOR, 'halb so gross', r'<p>Die Masse verdoppelt, das halbe Tempo im Quadrat viertelt die Energie:</p>\[ 2 \cdot \left(\frac{1}{2}\right)^2 = \frac{1}{2} \]', 'faktor((800*kg*(5*m/s)**2)/(400*kg*(10*m/s)**2))'),
 ]),

 dict(id='bk5', abschnitt='B', kompetenz='4.3-3, 4.3-2', stufe='kern', titel='Krafttraining mit der Feder', lernen='elastisch', figur=f_expander(),
  auftrag=r'Ein Trainingsgerät besteht aus einem Griff und einer Feder mit der Federkonstante \(D = 350\;\text{N/m}\). Die Feder ist zuerst entspannt. Du ziehst sie langsam um \(24\;\text{cm}\) auseinander.',
  werte=dict(D='350*N/m', s='0.24*m', F='350*N/m*0.24*m', E_sp='0.5*350*N/m*(0.24*m)**2'), teile=[
  t(r'Mit welcher Kraft ziehst du am Schluss?', r'\(F = 84\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Federgesetz. Die Dehnung muss in Metern stehen: \(24\;\text{cm} = 0.24\;\text{m}\).</p>\[ F = D \cdot s \]\[ F = 350\;\text{N/m} \cdot 0.24\;\text{m} = 84\;\text{N} \]', '350*N/m*24*cm'),
  t(r'Wie viel Energie steckt in der gedehnten Feder?', r'\(E_{\text{sp}} \approx 10.1\;\text{J}\)',
    r'<p><strong>Ansatz:</strong> Spannenergie. Sie ist gleich gross wie die Arbeit, also wie die Dreiecksfläche im Kraft-Weg-Diagramm.</p>\[ E_{\text{sp}} = \frac{1}{2} \cdot D \cdot s^2 \]\[ E_{\text{sp}} = \frac{1}{2} \cdot 350\;\text{N/m} \cdot (0.24\;\text{m})^2 \]\[ E_{\text{sp}} \approx 10.1\;\text{J} \]'
    r'<p>Typischer Fehler: \(F \cdot s\) mit der Schlusskraft rechnen. Das gibt doppelt so viel, denn die Kraft beginnt bei null.</p>', 'federarbeit(350*N/m, 0*cm, 24*cm)',
    figur_loesung=graph([([(0, 0), (32, 112)], BLAU, '', (0, 0))], 32, 8, 120, 20, ('s', '', 'cm'), ('F', '', 'N'), 'Kraft-Weg-Diagramm der Feder: Gerade durch den Ursprung, bei 24 Zentimetern 84 Newton. Die Dreiecksfläche darunter ist die Spannenergie.',
                        flaechen=[([(0, 0), (24, 84), (24, 0)], GRUEN, '10.1 J', (17, 22))], punkte=[(24, 84, '84 N', 'end')])),
  w(r'Du ziehst um weitere \(24\;\text{cm}\). Wie viel Arbeit brauchst du dafür im Vergleich zu den ersten \(24\;\text{cm}\)?', ('gleich viel', 'doppelt so viel', 'dreimal so viel', 'viermal so viel'), 'dreimal so viel',
    r'<p>Bei doppelter Dehnung steckt viermal so viel Energie in der Feder. Einen Teil davon hast du schon hineingesteckt, es bleiben \(4 - 1 = 3\) Teile. Im zweiten Abschnitt ist die Kraft überall grösser.</p>',
    "{1: 'gleich viel', 2: 'doppelt so viel', 3: 'dreimal so viel', 4: 'viermal so viel'}[round((federarbeit(350*N/m, 24*cm, 48*cm)/federarbeit(350*N/m, 0*cm, 24*cm)).v)]"),

 ]),

 dict(id='bk6', abschnitt='B', kompetenz='4.3-2, 4.3-3', stufe='kern', titel='Rollpodeste im Theater', lernen='kin', figur=f_podeste(),
  auftrag=r'Auf einer Bühne stehen zwei gleiche Podeste auf Rollen. Das leere hat eine Masse von \(60\;\text{kg}\), das andere zusammen mit einem Klavier \(240\;\text{kg}\). Der Bühnenboden ist eben. Der Rollwiderstand ist vernachlässigbar.', teile=[
  w(r'Beide Podeste rollen mit derselben Bewegungsenergie. Welches ist schneller?', PODESTE + ('beide gleich schnell',), 'das leere',
    r'<p>Bei gleicher Bewegungsenergie gehört zur kleineren Masse das grössere Tempo:</p>\[ v = \sqrt{\frac{2 \cdot E_{\text{kin}}}{m}} \]', "mehr((2*100*J/(60*kg))**0.5, (2*100*J/(240*kg))**0.5, PODESTE + ('beide gleich schnell',))",
    werte=dict(v='(2*100*J/(60*kg))**0.5', E_kin='(100*J)', m='60*kg')),
  w(r'Beide rollen wie in a). Du bremst jedes mit derselben Kraft, bis es stillsteht. Welches braucht den längeren Bremsweg?', PODESTE + ('beide gleich lang',), 'beide gleich lang',
    r'<p>Die Bremskraft muss bei beiden gleich viel Energie wegnehmen. Bei gleicher Kraft braucht das gleich viel Weg:</p>\[ F \cdot s = E_{\text{kin}} \]<p>Das leichte Podest ist schneller, wird dafür aber auch stärker verzögert.</p>',
    "mehr(bremsweg(50*N, 60*kg, (2*100*J/(60*kg))**0.5), bremsweg(50*N, 240*kg, (2*100*J/(240*kg))**0.5), PODESTE + ('beide gleich lang',))", werte=dict(F='(50*N)', s='(2*m)', E_kin='(100*J)')),
  w(r'Jetzt stehen beide still. Du schiebst sie nacheinander an, mit derselben Kraft und auf einer gleich langen Strecke. Welches hat danach mehr Bewegungsenergie?', PODESTE + ('beide gleich viel',), 'beide gleich viel',
    r'<p>Gleiche Kraft und gleicher Weg geben gleiche Arbeit. Ohne Rollwiderstand steckt sie nachher ganz in der Bewegungsenergie. Die Masse spielt dafür keine Rolle. Beim schweren Podest musst du nur länger schieben, weil es langsamer in Fahrt kommt.</p>',
    "mehr(60*kg*endtempo(50*N, 60*kg, 3*m)**2, 240*kg*endtempo(50*N, 240*kg, 3*m)**2, PODESTE + ('beide gleich viel',))"),
  t(r'Das leere Podest ist nach dem Anschieben \(1.6\;\text{m/s}\) schnell. Wie schnell ist das Podest mit dem Klavier?', r'\(v_2 = 0.80\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Beide haben nach c) gleich viel Bewegungsenergie.</p>\[ \frac{1}{2} \cdot m_1 \cdot v_1^2 = \frac{1}{2} \cdot m_2 \cdot v_2^2 \]\[ v_2 = v_1 \cdot \sqrt{\frac{m_1}{m_2}} \]\[ v_2 = 1.6\;\text{m/s} \cdot \sqrt{\frac{60\;\text{kg}}{240\;\text{kg}}} \]\[ v_2 = 0.80\;\text{m/s} \]'
    r'<p>Die vierfache Masse gibt das halbe Tempo, nicht ein Viertel davon.</p>', '(60*kg*(1.6*m/s)**2/(240*kg))**0.5',
    werte=dict(m_1='60*kg', m_2='240*kg', v_1='1.6*m/s', v_2='0.8*m/s'), figur_loesung=balken([('leer', [('kin', 76.8)]), ('mit Klavier', [('kin', 76.8)])], 'J', 70)),
 ]),


 dict(id='bv1', abschnitt='B', kompetenz='4.3-2, 4.3-3', stufe='vertiefung', titel='Gummipuffer',
  figur=graph([(PUFFER, BLAU, '', (0, 0))], 4, 1, 1600, 400, ('s', '', 'cm'), ('F', '', 'N'), 'Kraft-Weg-Diagramm eines Puffers: Die Kraft steigt von 0 bis 2 Zentimeter auf 400 Newton und von 2 bis 4 Zentimeter auf 1600 Newton.'),
  auftrag=r'Ein Gummipuffer wird um \(4\;\text{cm}\) zusammengedrückt. Das Diagramm zeigt seine Kraft. Verluste sind vernachlässigbar.', werte=dict(E_sp='24*J'), teile=[
  t(r'Wie viel Energie nimmt der Puffer auf?', r'\(E_{\text{sp}} = 24\;\text{J}\)',
    r'<p><strong>Ansatz:</strong> Der Puffer folgt nicht dem Federgesetz, darum gilt \(\frac{1}{2} \cdot D \cdot s^2\) hier nicht. Die Fläche unter der Linie gilt immer: ein Dreieck und ein Trapez.</p>\[ W_1 = \frac{1}{2} \cdot 400\;\text{N} \cdot 0.02\;\text{m} = 4\;\text{J} \]\[ W_2 = \frac{400\;\text{N} + 1600\;\text{N}}{2} \cdot 0.02\;\text{m} = 20\;\text{J} \]\[ E_{\text{sp}} = 4\;\text{J} + 20\;\text{J} = 24\;\text{J} \]'
    r'<p>Die zweite Hälfte des Weges nimmt fünfmal so viel Energie auf wie die erste.</p>', 'flaeche((0, 0), (0.02, 400), (0.04, 1600))', werte=dict(D='(30*N)/m', s='2*cm', W_1='4*J', W_2='20*J'),
    figur_loesung=graph([(PUFFER, BLAU, '', (0, 0))], 4, 1, 1600, 400, ('s', '', 'cm'), ('F', '', 'N'), 'Dasselbe Diagramm mit der Dreiecksfläche 4 Joule und der Trapezfläche 20 Joule.',
                        flaechen=[([(0, 0), (2, 400), (2, 0)], GRUEN, '4 J', (1.45, 80)), ([(2, 0), (2, 400), (4, 1600), (4, 0)], ORANGE, '20 J', (3.2, 360))])),
  t(r'Eine Stahlfeder mit konstanter Federkonstante übt bei \(4\;\text{cm}\) auch \(1600\;\text{N}\) aus. Um wie viel mehr Energie nimmt sie auf als der Puffer?', r'um \(8.0\;\text{J}\) mehr',
    r'<p><strong>Ansatz:</strong> Bei der Feder ist die Fläche ein einziges Dreieck.</p>\[ E_2 = \frac{1}{2} \cdot F \cdot s \]\[ E_2 = \frac{1}{2} \cdot 1600\;\text{N} \cdot 0.04\;\text{m} = 32\;\text{J} \]\[ 32\;\text{J} - 24\;\text{J} = 8.0\;\text{J} \]<p>Ihre Gerade liegt überall über der geknickten Linie des Puffers.</p>',
    'federarbeit(1600*N/(4*cm), 0*cm, 4*cm) - flaeche((0, 0), (0.02, 400), (0.04, 1600))', werte=dict(F='1600*N', s='4*cm', E_2='32*J')),
 ]),

 # ── C Energieerhaltung ohne Reibung ──
 dict(id='ck1', abschnitt='C', kompetenz='4.3-3', stufe='kern', titel='Wagen auf der Bahn', lernen='bahn', figur=f_bahn(),
  auftrag=r'Ein Wagen startet bei A aus der Ruhe und rollt nach rechts. Reibung und Luftwiderstand sind vernachlässigbar.', teile=[
  w(r'An welchem Punkt ist der Wagen am schnellsten?', ORTE[1:], 'D', r'<p>Am tiefsten Punkt ist die Lageenergie am kleinsten, also ist die Bewegungsenergie am grössten.</p>', "bahnort(dict(A=11.6, B=3.6, C=8.0, D=0.4, E=8.0), 'schnellster')"),
  w(r'An welchem Punkt ist der Wagen gleich schnell wie bei C?', ('B', 'D', 'E', 'F'), 'E', r'<p>C und E liegen gleich hoch. Dass E eine Stufe ist und keine Kuppe und dass dazwischen das tiefste Tal kommt, spielt keine Rolle.</p>', "bahnort(dict(A=11.6, B=3.6, C=8.0, D=0.4, E=8.0), 'C')"),
  w(r'Erreicht der Wagen den Punkt F?', ('Ja', 'Nein'), 'Nein', r'<p>F liegt höher als der Start. Der Wagen kehrt auf der Höhe von A um und rollt zurück.</p>', 'erreicht((2*g*(11.6*m - 0.4*m))**0.5, 13.8*m - 0.4*m)'),
  w(r'Ein zweiter Wagen ist doppelt so schwer. Wie gross ist sein Tempo bei D im Vergleich zum ersten?', GROSS, 'gleich gross', r'<p>Er hat doppelt so viel Lageenergie, muss aber auch doppelt so viel Masse schnell machen. Die Masse kürzt sich weg:</p>\[ m \cdot g \cdot h = \frac{1}{2} \cdot m \cdot v^2 \]',
    'vergleich((2*(800*kg*g*(11.6*m - 0.4*m))/(800*kg))**0.5, (2*(400*kg*g*(11.6*m - 0.4*m))/(400*kg))**0.5)', werte=dict(m='(800*kg)', h='(11.2*m)', v='(2*g*11.2*m)**0.5')),
 ]),

 dict(id='ck2', abschnitt='C', kompetenz='4.3-3', stufe='kern', titel='Kastanie', lernen='wurf', figur=f_baum(),
  auftrag=r'Eine Kastanie löst sich von einem Ast in \(7.2\;\text{m}\) Höhe und fällt zu Boden. Der Luftwiderstand ist vernachlässigbar.', werte=dict(h='7.2*m', m='0.02*kg'), probe=['m'], teile=[
  t(r'Mit welcher Geschwindigkeit trifft sie auf dem Boden auf?', r'\(v \approx 11.9\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Nullniveau am Boden. Die Lageenergie wird ganz zu Bewegungsenergie.</p>\[ m \cdot g \cdot h = \frac{1}{2} \cdot m \cdot v^2 \]\[ v = \sqrt{2 \cdot g \cdot h} \]\[ v = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 7.2\;\text{m}} \]\[ v \approx 11.9\;\text{m/s} \]<p>Die Masse kürzt sich weg, darum fehlt sie im Auftrag.</p>',
    'fall(7.2*m)', werte=dict(v='(2*g*7.2*m)**0.5'), figur_loesung=balken([('am Ast', [('pot', 1.0)]), ('am Boden', [('kin', 1.0)])], hoehe=90)),
  t(r'In welcher Höhe ist sie halb so schnell wie beim Aufprall?', r'\(h_2 = 5.4\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Halbes Tempo heisst ein Viertel der Bewegungsenergie. Die übrigen drei Viertel sind noch Lageenergie.</p>\[ m \cdot g \cdot h_2 = \frac{3}{4} \cdot m \cdot g \cdot h \]\[ h_2 = \frac{3}{4} \cdot 7.2\;\text{m} = 5.4\;\text{m} \]',
    '7.2*m - (fall(7.2*m)/2)**2/(2*g)', werte=dict(h_2='5.4*m')),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='4.3-3', stufe='kern', titel='Volleyball', lernen='wurf', figur=f_volleyball(),
  auftrag=r'Beim Baggern verlässt ein Volleyball die Arme \(1.0\;\text{m}\) über dem Boden mit \(9.0\;\text{m/s}\) senkrecht nach oben. Der Luftwiderstand ist vernachlässigbar.', werte=dict(v_0='9.0*m/s', h_0='1.0*m', m='0.27*kg'), probe=['m'], teile=[
  t(r'Welche grösste Höhe über dem Boden erreicht der Ball?', r'\(h_{\text{max}} \approx 5.13\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Nullniveau am Boden. Am Umkehrpunkt ist die Bewegungsenergie null.</p>\[ m \cdot g \cdot h_0 + \frac{1}{2} \cdot m \cdot v_0^2 = m \cdot g \cdot h_{\text{max}} \]\[ h_{\text{max}} = h_0 + \frac{v_0^2}{2 \cdot g} \]\[ h_{\text{max}} = 1.0\;\text{m} + \frac{(9.0\;\text{m/s})^2}{2 \cdot 9.81\;\text{m/s}^2} \]\[ h_{\text{max}} \approx 5.13\;\text{m} \]',
    '1.0*m + steighoehe(9.0*m/s)', werte=dict(h_max='1*m + (9*m/s)**2/(2*g)'), figur_loesung=balken([('Start', [('pot', G), ('kin', 40.5)]), ('ganz oben', [('pot', G + 40.5)])], hoehe=150)),
  t(r'Wie schnell ist der Ball beim Steigen in \(3.0\;\text{m}\) Höhe über dem Boden?', r'\(v_1 \approx 6.46\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Dieselbe Bilanz mit der Höhe \(h_1 = 3.0\;\text{m}\).</p>\[ g \cdot h_0 + \frac{v_0^2}{2} = g \cdot h_1 + \frac{v_1^2}{2} \]\[ v_1 = \sqrt{v_0^2 - 2 \cdot g \cdot (h_1 - h_0)} \]\[ v_0^2 = (9.0\;\text{m/s})^2 = 81\;\text{m}^2/\text{s}^2 \]\[ 2 \cdot g \cdot (h_1 - h_0) = 39.24\;\text{m}^2/\text{s}^2 \]\[ v_1 = \sqrt{81 - 39.24}\;\text{m/s} \]\[ v_1 \approx 6.46\;\text{m/s} \]',
    'nach_strecke(9.0*m/s, 0*m/s**2 - g, 3.0*m - 1.0*m)', werte=dict(h_1='3.0*m', v_1='((9*m/s)**2 - 2*g*2*m)**0.5')),

 ]),

 dict(id='ck4', abschnitt='C', kompetenz='4.3-3', stufe='kern', titel='Pumptrack', lernen='bahn', figur=f_pumptrack(),
  auftrag=r'Eine Velofahrerin rollt ohne zu treten durch eine Bahn mit Wellen. Bei A (\(1.2\;\text{m}\) hoch) ist sie \(3.0\;\text{m/s}\) schnell. Die Mulde B liegt auf dem Nullniveau, die Welle C \(1.5\;\text{m}\) und die Stelle D \(2.0\;\text{m}\) hoch. Reibung und Luftwiderstand sind vernachlässigbar, Velo und Person betrachtest du als einen Körper.',
  werte=dict(v_A='3.0*m/s', h_A='1.2*m', h_C='1.5*m', h_D='2.0*m', m='70*kg'), probe=['m'], teile=[
  t(r'Wie schnell ist sie in der Mulde B?', r'\(v_B \approx 5.70\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Bei A hat sie Lage- und Bewegungsenergie, bei B nur Bewegungsenergie.</p>\[ m \cdot g \cdot h_A + \frac{1}{2} \cdot m \cdot v_A^2 = \frac{1}{2} \cdot m \cdot v_B^2 \]\[ v_B = \sqrt{v_A^2 + 2 \cdot g \cdot h_A} \]\[ v_A^2 = 9.0\;\text{m}^2/\text{s}^2 \]\[ 2 \cdot g \cdot h_A = 23.54\;\text{m}^2/\text{s}^2 \]\[ v_B = \sqrt{9.0 + 23.54}\;\text{m/s} \]\[ v_B \approx 5.70\;\text{m/s} \]',
    'fall(1.2*m, v0=3.0*m/s)', werte=dict(v_B='((3*m/s)**2 + 2*g*1.2*m)**0.5'), figur_loesung=balken([('A', [('pot', 11.772), ('kin', 4.5)]), ('B', [('kin', 16.272)])], hoehe=110)),
  w(r'Wie weit kommt sie, ohne zu treten?', ('nicht über C', 'über C, aber nicht bis D', 'bis D'), 'über C, aber nicht bis D',
    r'<p>Mit der Bewegungsenergie bei A kommt sie so viel höher als A:</p>\[ \frac{v_A^2}{2 \cdot g} \approx 0.459\;\text{m} \]<p>C liegt nur \(0.30\;\text{m}\) höher als A, D aber \(0.80\;\text{m}\). Vor D kehrt sie um.</p>',
    "'bis D' if erreicht(3.0*m/s, 2.0*m - 1.2*m) == 'Ja' else 'über C, aber nicht bis D' if erreicht(3.0*m/s, 1.5*m - 1.2*m) == 'Ja' else 'nicht über C'",
    figur_loesung=balken([('A', [('pot', 11.772), ('kin', 4.5)]), ('C', [('pot', 14.715), ('kin', 1.557)]), ('Umkehrpunkt', [('pot', 16.272)])], hoehe=110)),
  t(r'Wie schnell müsste sie bei A mindestens sein, damit sie D erreicht?', r'\(v_{\text{min}} \approx 3.96\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall kommt sie bei D gerade zum Stillstand.</p>\[ m \cdot g \cdot h_A + \frac{1}{2} \cdot m \cdot v_{\text{min}}^2 = m \cdot g \cdot h_D \]\[ v_{\text{min}} = \sqrt{2 \cdot g \cdot (h_D - h_A)} \]\[ v_{\text{min}} = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 0.80\;\text{m}} \]\[ v_{\text{min}} \approx 3.96\;\text{m/s} \]',
    'fall(2.0*m - 1.2*m)', werte=dict(v_min='(2*g*0.8*m)**0.5')),
 ]),

 dict(id='ck5', abschnitt='C', kompetenz='4.3-3', stufe='kern', titel='Güterwagen am Prellbock', lernen='federkanone', figur=f_prellbock(),
  auftrag=r'Ein Güterwagen (\(18\;\text{t}\)) rollt mit \(0.80\;\text{m/s}\) gegen die Feder eines Prellbocks. Ihre Federkonstante beträgt \(D = 1600\;\text{kN/m}\). Der Prellbock selbst gibt nicht nach. Reibung und Verluste sind vernachlässigbar.',
  werte=dict(m='18*t', v='0.80*m/s', D='1600*kN/m', E_kin='(5760*J)', s='(2*5760*J/(1600*kN/m))**0.5'), teile=[
  t(r'Wie viel Energie muss die Feder aufnehmen, bis der Wagen steht?', r'\(E_{\text{kin}} = 5.76\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> Die ganze Bewegungsenergie wird zu Spannenergie. \(18\;\text{t} = 18\,000\;\text{kg}\).</p>\[ E_{\text{kin}} = \frac{1}{2} \cdot m \cdot v^2 \]\[ E_{\text{kin}} = \frac{1}{2} \cdot 18\,000\;\text{kg} \cdot (0.80\;\text{m/s})^2 \]\[ E_{\text{kin}} = 5760\;\text{J} = 5.76\;\text{kJ} \]',
    '18000*kg*(0.80*m/s)*(0.80*m/s)/2', probe=['m']),
  t(r'Wie weit wird die Feder zusammengedrückt?', r'\(s \approx 8.49\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Bilanz zwischen «Wagen berührt die Feder» und «Wagen steht».</p>\[ E_{\text{kin}} = \frac{1}{2} \cdot D \cdot s^2 \]\[ s = \sqrt{\frac{2 \cdot E_{\text{kin}}}{D}} \]\[ s = \sqrt{\frac{2 \cdot 5760\;\text{J}}{1.6 \cdot 10^6\;\text{N/m}}} \]\[ s \approx 0.0849\;\text{m} = 8.49\;\text{cm} \]',
    'federstoss(18*t, 1600*kN/m, 0.80*m/s)', figur_loesung=balken([('rollt', [('kin', 5760)]), ('steht', [('sp', 5760)])], 'kJ', 90)),
  t(r'Wie gross ist die grösste Kraft, mit der die Feder auf den Wagen drückt?', r'\(F \approx 136\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Federgesetz bei der grössten Stauchung.</p>\[ F = D \cdot s \]\[ F = 1600\;\text{kN/m} \cdot 0.08485\;\text{m} \]\[ F \approx 136\;\text{kN} \]<p>Das sind etwa drei Viertel der Gewichtskraft des Wagens.</p>', 'federstoss(18*t, 1600*kN/m, 0.80*m/s)*1600*kN/m', werte=dict(F='(2*5760*J*1600*kN/m)**0.5')),

 ]),

 dict(id='ck6', abschnitt='C', kompetenz='4.3-3', stufe='kern', titel='Test für ein Kletterseil', lernen='elastisch', figur=f_seilsturz(),
  auftrag=r'Ein Prüfkörper (\(70\;\text{kg}\)) hängt an einem Draht, daneben ist ein elastisches Seil lose befestigt. Der Draht wird gelöst. Der Körper fällt \(4.0\;\text{m}\) frei, dann ist das Seil gestreckt und dehnt sich wie eine Feder mit \(D = 1600\;\text{N/m}\). Luftwiderstand, Seilmasse und die Verluste während des ersten Falls sind vernachlässigbar.',
  werte=dict(m='70*kg', D='1600*N/m', h='4.0*m'), teile=[
  w(r'Welche Energieformen kommen vor, während sich das Seil dehnt und der Körper noch fällt? Nullniveau ist der tiefste Punkt.', SEILFORMEN, 'Lage-, Bewegungs- und Spannenergie',
    r'<p>Der Körper ist noch über dem tiefsten Punkt, er bewegt sich, und das Seil ist schon gedehnt.</p>', 'seilformen(1.5)'),
  w(r'Und am tiefsten Punkt?', SEILFORMEN, 'nur Spannenergie', r'<p>Der Körper steht einen Augenblick still und ist auf dem Nullniveau. Die ganze Energie steckt im Seil.</p>', 'seilformen(None)'),
  t(r'Wie schnell ist der Körper in dem Moment, in dem das Seil gestreckt ist?', r'\(v_1 \approx 8.86\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Bis dahin ist es ein freier Fall. Mit dem Nullniveau an dieser Stelle wird die Lageenergie ganz zu Bewegungsenergie.</p>\[ m \cdot g \cdot h = \frac{1}{2} \cdot m \cdot v_1^2 \]\[ v_1 = \sqrt{2 \cdot g \cdot h} \]\[ v_1 = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 4.0\;\text{m}} \]\[ v_1 \approx 8.86\;\text{m/s} \]', 'fall(4.0*m)', werte=dict(v_1='(2*g*4*m)**0.5')),
  t(r'Wie schnell ist er, wenn das Seil um \(1.5\;\text{m}\) gedehnt ist? Lege das Nullniveau jetzt an diese Stelle.', r'\(v_2 \approx 7.52\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Nullniveau an dieser Stelle. Bis hierher ist der Körper \(4.0\;\text{m} + 1.5\;\text{m} = 5.5\;\text{m}\) gefallen.</p>\[ E_{\text{pot}} = E_{\text{kin}} + E_{\text{sp}} \]\[ E_{\text{pot}} = 70\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 5.5\;\text{m} \approx 3777\;\text{J} \]\[ E_{\text{sp}} = \frac{1}{2} \cdot 1600\;\text{N/m} \cdot (1.5\;\text{m})^2 = 1800\;\text{J} \]\[ E_{\text{kin}} = 3777\;\text{J} - 1800\;\text{J} = 1977\;\text{J} \]'
    r'\[ v_2 = \sqrt{\frac{2 \cdot E_{\text{kin}}}{m}} \]\[ v_2 = \sqrt{\frac{2 \cdot 1977\;\text{J}}{70\;\text{kg}}} \approx 7.52\;\text{m/s} \]', 'seilsturz(70*kg, 1600*N/m, 4.0*m, 1.5*m)',
    werte=dict(E_pot='70*kg*g*5.5*m', E_sp='1800*J', E_kin='70*kg*g*5.5*m - 1800*J', v_2='(2*(70*kg*g*5.5*m - 1800*J)/(70*kg))**0.5'),
    figur_loesung=balken([('Start', [('pot', 3776.85)]), ('1.5 m gedehnt', [('kin', 1976.85), ('sp', 1800)])], hoehe=110)),
  t(r'Durch kleine Verluste kommt der Körper mit der Zeit zur Ruhe. Wie weit ist das Seil dann gedehnt?', r'\(s_0 \approx 0.429\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> In Ruhe gilt das Kräftegleichgewicht, nicht die Energiebilanz des Falls.</p>\[ D \cdot s_0 = m \cdot g \]\[ s_0 = \frac{m \cdot g}{D} \]\[ s_0 = \frac{70\;\text{kg} \cdot 9.81\;\text{m/s}^2}{1600\;\text{N/m}} \approx 0.429\;\text{m} \]<p>Das ist viel weniger als beim ersten Fall. Der Unterschied an Energie ist zu Wärme geworden.</p>', '70*kg*g/(1600*N/m)', werte=dict(s_0='70*kg*g/(1600*N/m)')),
 ]),

 dict(id='ck7', abschnitt='C', kompetenz='4.3-3', stufe='kern', titel='Hinauf mit weniger Masse', lernen='federkanone', figur=f_klinke(),
  auftrag=r'Ein Gewicht aus Hauptstück und Zusatzscheibe (zusammen \(2.4\;\text{kg}\)) gleitet reibungsfrei an einer Stange auf eine Feder. Der Start liegt \(0.90\;\text{m}\) über dem tiefsten Punkt. Dort hält eine Klinke die gespannte Feder fest. Danach nimmst du die Zusatzscheibe (\(0.60\;\text{kg}\)) weg und löst die Klinke. Die Masse von Feder und Teller sowie alle Verluste sind vernachlässigbar.',
  werte=dict(m_1='2.4*kg', h_1='0.90*m', E_sp='2.4*kg*g*0.90*m'), teile=[
  t(r'Wie viel Energie steckt in der festgehaltenen Feder?', r'\(E_{\text{sp}} \approx 21.2\;\text{J}\)',
    r'<p><strong>Ansatz:</strong> Nullniveau am tiefsten Punkt. Am Start und am tiefsten Punkt ruht das Gewicht. Die ganze Lageenergie steckt in der Feder.</p>\[ E_{\text{sp}} = m_1 \cdot g \cdot h_1 \]\[ E_{\text{sp}} = 2.4\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 0.90\;\text{m} \]\[ E_{\text{sp}} \approx 21.2\;\text{J} \]<p>Die Federkonstante brauchst du nicht.</p>', '2.4*kg*g*0.90*m'),
  t(r'Welche Höhe über dem tiefsten Punkt erreicht das Hauptstück allein?', r'\(h_2 = 1.2\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Die Feder gibt dieselbe Energie wieder ab, jetzt an eine kleinere Masse.</p>\[ m_2 = 2.4\;\text{kg} - 0.60\;\text{kg} = 1.8\;\text{kg} \]\[ m_2 \cdot g \cdot h_2 = m_1 \cdot g \cdot h_1 \]\[ h_2 = \frac{m_1 \cdot h_1}{m_2} \]\[ h_2 = \frac{2.4\;\text{kg} \cdot 0.90\;\text{m}}{1.8\;\text{kg}} = 1.2\;\text{m} \]'
    r'<p>Das Hauptstück steigt höher, als es gestartet ist. Ein Widerspruch zur Energieerhaltung ist das nicht: Die Energie der weggenommenen Scheibe steckt noch in der Feder.</p>', 'steighoehe((2*(2.4*kg*g*0.90*m)/(2.4*kg - 0.60*kg))**0.5)', werte=dict(m_2='1.8*kg', h_2='1.2*m'),
    figur_loesung=balken([('Start', [('pot', 21.19)]), ('tiefster Punkt', [('sp', 21.19)]), ('ganz oben', [('pot', 21.19)])], hoehe=90)),
  t(r'Wie viel Masse müsstest du insgesamt wegnehmen, damit der Rest \(1.5\;\text{m}\) hoch kommt?', r'\(\Delta m = 0.96\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Dieselbe Energie, jetzt mit unbekannter Masse \(m_3\).</p>\[ m_3 \cdot h_3 = m_1 \cdot h_1 \]\[ m_3 = \frac{2.4\;\text{kg} \cdot 0.90\;\text{m}}{1.5\;\text{m}} = 1.44\;\text{kg} \]\[ \Delta m = 2.4\;\text{kg} - 1.44\;\text{kg} = 0.96\;\text{kg} \]<p>Gefragt ist die weggenommene Masse, nicht der Rest.</p>',
    '2.4*kg - (2.4*kg*g*0.90*m)/(g*1.5*m)', werte=dict(m_3='1.44*kg', h_3='1.5*m', Dm='0.96*kg')),
 ]),

 dict(id='cv1', abschnitt='C', kompetenz='4.3-3', stufe='vertiefung', titel='Kletterseil am tiefsten Punkt', figur=f_seilsturz(),
  auftrag=r'Ein Prüfkörper (\(70\;\text{kg}\)) hängt an einem Draht. Der Draht wird gelöst. Der Körper fällt \(4.0\;\text{m}\) frei und dehnt danach ein Seil mit \(D = 1600\;\text{N/m}\). Luftwiderstand, Seilmasse und Verluste sind vernachlässigbar.',
  werte=dict(m='70*kg', D='1600*N/m', h='4.0*m', s='(70*kg*g + ((70*kg*g)**2 + 2*1600*N/m*70*kg*g*4*m)**0.5)/(1600*N/m)'), teile=[
  t(r'Wie weit ist das Seil am tiefsten Punkt gedehnt?', r'\(s \approx 2.33\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Nullniveau am tiefsten Punkt. Der Körper fällt insgesamt um \(h + s\). Lageenergie wird ganz zu Spannenergie.</p>\[ m \cdot g \cdot (h + s) = \frac{1}{2} \cdot D \cdot s^2 \]<p>Mit \(m \cdot g = 686.7\;\text{N}\):</p>\[ 686.7\;\text{N} \cdot (4.0\;\text{m} + s) = 800\;\text{N/m} \cdot s^2 \]\[ 800\;\text{N/m} \cdot s^2 - 686.7\;\text{N} \cdot s = 2746.8\;\text{J} \]<p>Lösungsformel für quadratische Gleichungen:</p>\[ s = \frac{686.7 + \sqrt{686.7^2 + 4 \cdot 800 \cdot 2746.8}}{2 \cdot 800}\;\text{m} \]\[ s \approx 2.33\;\text{m} \]'
    r'<p>Die zweite Lösung ist negativ und hat hier keine Bedeutung. Typischer Fehler: die Lageenergie nur mit \(h\) statt mit \(h + s\) rechnen.</p>', 'seilsturz(70*kg, 1600*N/m, 4.0*m)'),
  t(r'Mit welcher grössten Kraft zieht das Seil am Körper? Vergleiche mit der Gewichtskraft.', r'\(F \approx 3.73\;\text{kN}\), rund \(5.4\)-mal die Gewichtskraft',
    r'<p><strong>Ansatz:</strong> Federgesetz bei der grössten Dehnung.</p>\[ F = D \cdot s \]\[ F = 1600\;\text{N/m} \cdot 2.331\;\text{m} \]\[ F \approx 3730\;\text{N} = 3.73\;\text{kN} \]\[ \frac{F}{m \cdot g} \approx 5.4 \]<p>Ein steiferes Seil würde sich weniger dehnen, dafür noch stärker ziehen.</p>', "(seilsturz(70*kg, 1600*N/m, 4.0*m, was='kraft'), seilsturz(70*kg, 1600*N/m, 4.0*m, was='kraft')/(70*kg*g))",
    werte=dict(F='70*kg*g + ((70*kg*g)**2 + 2*1600*N/m*70*kg*g*4*m)**0.5')),
  t(r'Bei welcher Dehnung ist der Körper am schnellsten, und wie schnell ist er dort?', r'bei \(s_1 \approx 0.429\;\text{m}\) mit \(v \approx 9.09\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Der Körper wird schneller, solange die Gewichtskraft grösser ist als die Seilkraft. Am schnellsten ist er, wenn beide gleich gross sind.</p>\[ D \cdot s_1 = m \cdot g \]\[ s_1 = \frac{686.7\;\text{N}}{1600\;\text{N/m}} \approx 0.429\;\text{m} \]<p>Energiebilanz vom Start bis hier, mit \(h + s_1 \approx 4.429\;\text{m}\):</p>\[ E_{\text{pot}} = 686.7\;\text{N} \cdot 4.429\;\text{m} \approx 3042\;\text{J} \]\[ E_{\text{sp}} = \frac{1}{2} \cdot D \cdot s_1^2 \approx 147\;\text{J} \]\[ E_{\text{kin}} = E_{\text{pot}} - E_{\text{sp}} \approx 2894\;\text{J} \]\[ v = \sqrt{\frac{2 \cdot E_{\text{kin}}}{m}} \approx 9.09\;\text{m/s} \]'
    r'<p>Der Körper wird also auch nach dem Strecken des Seils noch etwas schneller.</p>', "(70*kg*g/(1600*N/m), seilsturz(70*kg, 1600*N/m, 4.0*m, was='vmax'))",
    werte=dict(s_1='70*kg*g/(1600*N/m)', E_pot='70*kg*g*(4*m + 70*kg*g/(1600*N/m))', E_sp='(70*kg*g)**2/(2*1600*N/m)', E_kin='70*kg*g*4*m + (70*kg*g)**2/(2*1600*N/m)', v='(2*(70*kg*g*4*m + (70*kg*g)**2/(2*1600*N/m))/(70*kg))**0.5')),
 ]),

 dict(id='cv2', abschnitt='C', kompetenz='4.3-3', stufe='vertiefung', titel='Am Seil über den See', figur=f_seilschwung(),
  auftrag=r'Du hältst dich an einem \(6.0\;\text{m}\) langen Seil und lässt dich bei A aus der Ruhe schwingen. Das Seil ist dort \(50°\) gegenüber der Senkrechten ausgelenkt. Rechne mit dem Seilende als Massenpunkt. Luftwiderstand und Seilmasse sind vernachlässigbar.',
  werte=dict(l='6.0*m', alpha='50*grad', m='60*kg', h_A='6*m*(1 - cos(50*grad))'), probe=['m'], teile=[
  t(r'Wie schnell bist du am tiefsten Punkt B?', r'\(v_B \approx 6.48\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Nullniveau bei B. Die Seilkraft steht immer senkrecht zum Weg und verrichtet keine Arbeit, also gilt die Energieerhaltung. Zuerst die Höhe von A, aus dem rechtwinkligen Dreieck mit der Hypotenuse \(l\):</p>\[ h_A = l - l \cdot \cos 50° \]\[ h_A = 6.0\;\text{m} \cdot (1 - \cos 50°) \approx 2.143\;\text{m} \]<p>Bilanz zwischen A und B:</p>\[ m \cdot g \cdot h_A = \frac{1}{2} \cdot m \cdot v_B^2 \]'
    r'\[ v_B = \sqrt{2 \cdot g \cdot h_A} \]\[ v_B = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 2.143\;\text{m}} \]\[ v_B \approx 6.48\;\text{m/s} \]', 'pendeltempo(6.0*m, 50, 0)', werte=dict(v_B='(2*g*6*m*(1 - cos(50*grad)))**0.5')),
  t(r'Bei C ist das Seil auf der anderen Seite um \(25°\) ausgelenkt. Dort lässt du los. Mit welcher Geschwindigkeit?', r'\(v_C \approx 5.57\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Zwischen A und C zählt nur der Höhenunterschied.</p>\[ h_C = l \cdot (1 - \cos 25°) \approx 0.5622\;\text{m} \]\[ \Delta h = h_A - h_C \approx 1.581\;\text{m} \]\[ v_C = \sqrt{2 \cdot g \cdot \Delta h} \]\[ v_C = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 1.581\;\text{m}} \]\[ v_C \approx 5.57\;\text{m/s} \]<p>Bei halbem Winkel ist die Höhe nicht halb so gross, sondern nur etwa ein Viertel.</p>',
    'pendeltempo(6.0*m, 50, -25)', werte=dict(h_C='6*m*(1 - cos(25*grad))', Dh='6*m*(cos(25*grad) - cos(50*grad))', v_C='(2*g*6*m*(cos(25*grad) - cos(50*grad)))**0.5')),
 ]),

 dict(id='cv3', abschnitt='C', kompetenz='4.3-3', stufe='vertiefung', titel='Zwei Eimer', figur=f_eimerrolle(),
  auftrag=r'Zwei Eimer hängen an einem Seil über einer festen Rolle. Der volle Eimer (\(3.0\;\text{kg}\)) hängt \(0.80\;\text{m}\) über dem Boden, der andere (\(2.0\;\text{kg}\)) steht auf dem Boden. Dann lässt du los. Reibung sowie die Massen von Seil und Rolle sind vernachlässigbar.',
  werte=dict(m_1='3.0*kg', m_2='2.0*kg', h='0.80*m', v='(2*g*0.8*m/5)**0.5'), teile=[
  t(r'Mit welcher Geschwindigkeit trifft der volle Eimer auf den Boden?', r'\(v \approx 1.77\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Bilanz für beide Eimer zusammen. Der volle verliert Lageenergie, der andere gewinnt welche. Beide sind immer gleich schnell.</p>\[ m_1 \cdot g \cdot h = m_2 \cdot g \cdot h + \frac{1}{2} \cdot (m_1 + m_2) \cdot v^2 \]\[ v = \sqrt{\frac{2 \cdot (m_1 - m_2) \cdot g \cdot h}{m_1 + m_2}} \]\[ v = \sqrt{\frac{2 \cdot 1.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 0.80\;\text{m}}{5.0\;\text{kg}}} \]\[ v \approx 1.77\;\text{m/s} \]',
    'endtempo((3.0*kg - 2.0*kg)*g, 3.0*kg + 2.0*kg, 0.80*m)', figur_loesung=balken([('vorher', [('pot', 23.544)]), ('am Boden', [('pot', 15.696), ('kin', 7.848)])], 'J', 110)),
  t(r'Wie hoch über den Boden steigt der leichtere Eimer insgesamt?', r'\(h_2 = 0.96\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Wenn der volle Eimer am Boden steht, wird das Seil locker. Der andere Eimer steigt mit \(v\) weiter wie bei einem Wurf nach oben.</p>\[ m_2 \cdot g \cdot \Delta h = \frac{1}{2} \cdot m_2 \cdot v^2 \]\[ \Delta h = \frac{v^2}{2 \cdot g} \]\[ \Delta h = \frac{(1.772\;\text{m/s})^2}{2 \cdot 9.81\;\text{m/s}^2} \approx 0.16\;\text{m} \]\[ h_2 = 0.80\;\text{m} + 0.16\;\text{m} = 0.96\;\text{m} \]',
    '0.80*m + steighoehe(endtempo((3.0*kg - 2.0*kg)*g, 3.0*kg + 2.0*kg, 0.80*m))', werte=dict(Dh='0.16*m', h_2='0.96*m')),
 ]),

 # ── D Energieerhaltung mit Reibung und Motor ──
 dict(id='dk1', abschnitt='D', kompetenz='4.3-4, 4.3-3', stufe='kern', titel='Kiste in der Mulde', lernen='rutsche', quelle='Holz auf Holz', figur=f_kistenbahn(),
  auftrag=r'Eine Holzkiste (\(12\;\text{kg}\)) wird bei A angestossen und gleitet mit \(2.0\;\text{m/s}\) los. A liegt \(2.60\;\text{m}\) und D \(1.50\;\text{m}\) über dem Boden der Mulde. Auf den Rollenbahnen ist die Reibung vernachlässigbar. Zwischen B und C liegt ein \(4.0\;\text{m}\) langer, waagrechter Holzboden. Dort gilt für Holz auf Holz \(\mu_{\text{G}} = 0.4\).',
  werte=dict(m='12*kg', v_A='2.0*m/s', h_A='2.60*m', h_D='1.50*m', mu_G='0.4', l='4.0*m', v_C='((2*m/s)**2 + 2*g*2.6*m - 2*0.4*g*4*m)**0.5'), teile=[
  t(r'Wie schnell ist die Kiste bei C?', r'\(v_C \approx 4.86\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Nullniveau in der Mulde. Auf dem Holzboden wird ein Teil der Energie zu Reibungsarbeit. Waagrecht ist \(F_N = m \cdot g\), also \(W_R = \mu_{\text{G}} \cdot m \cdot g \cdot l\).</p>\[ m \cdot g \cdot h_A + \frac{1}{2} \cdot m \cdot v_A^2 = \frac{1}{2} \cdot m \cdot v_C^2 + W_R \]<p>Durch \(m\) geteilt und umgestellt:</p>\[ v_C = \sqrt{v_A^2 + 2 \cdot g \cdot (h_A - \mu_{\text{G}} \cdot l)} \]'
    r'\[ h_A - \mu_{\text{G}} \cdot l = 2.60\;\text{m} - 1.60\;\text{m} = 1.00\;\text{m} \]\[ v_C = \sqrt{(2.0\;\text{m/s})^2 + 2 \cdot 9.81\;\text{m/s}^2 \cdot 1.00\;\text{m}} \]\[ v_C \approx 4.86\;\text{m/s} \]<p>Die Masse kürzt sich weg.</p>',
    'resttempo(0.4*12*kg*g, 12*kg, fall(2.60*m, v0=2.0*m/s), 4.0*m)', werte=dict(F_N='(12*kg)*g', W_R='0.4*(12*kg)*g*4.0*m'), figur_loesung=balken([('A', [('pot', 306.07), ('kin', 24)]), ('C', [('kin', 141.72), ('R', 188.35)])], hoehe=120)),
  t(r'Kommt sie bis D? Wenn nicht: Wie hoch kommt sie?', r'Nein, nur \(h \approx 1.20\;\text{m}\) hoch',
    r'<p><strong>Ansatz:</strong> Nach C gibt es keine Reibung mehr. Die Bewegungsenergie wird zu Lageenergie.</p>\[ \frac{1}{2} \cdot m \cdot v_C^2 = m \cdot g \cdot h \]\[ h = \frac{v_C^2}{2 \cdot g} \]\[ h = \frac{(4.860\;\text{m/s})^2}{2 \cdot 9.81\;\text{m/s}^2} \]\[ h \approx 1.20\;\text{m} \lt 1.50\;\text{m} \]',
    'steighoehe(resttempo(0.4*12*kg*g, 12*kg, fall(2.60*m, v0=2.0*m/s), 4.0*m))', werte=dict(h='((2*m/s)**2 + 2*g*2.6*m - 2*0.4*g*4*m)/(2*g)')),
  t(r'Sie gleitet wieder hinunter und nochmals auf den Holzboden. Kommt sie bis B zurück? Wenn nicht: Wie weit rutscht sie?', r'Nein, nur \(s \approx 3.01\;\text{m}\) weit',
    r'<p><strong>Ansatz:</strong> Bei C ist sie wieder so schnell wie in a), nur in die andere Richtung. Diese Bewegungsenergie wird ganz zu Reibungsarbeit.</p>\[ \frac{1}{2} \cdot m \cdot v_C^2 = \mu_{\text{G}} \cdot m \cdot g \cdot s \]\[ s = \frac{v_C^2}{2 \cdot \mu_{\text{G}} \cdot g} \]\[ s = \frac{(4.860\;\text{m/s})^2}{2 \cdot 0.4 \cdot 9.81\;\text{m/s}^2} \]\[ s \approx 3.01\;\text{m} \lt 4.0\;\text{m} \]<p>Sie bleibt also rund \(1\;\text{m}\) neben B stehen.</p>',
    'bremsweg(0.4*12*kg*g, 12*kg, resttempo(0.4*12*kg*g, 12*kg, fall(2.60*m, v0=2.0*m/s), 4.0*m))', werte=dict(s='((2*m/s)**2 + 2*g*2.6*m - 2*0.4*g*4*m)/(2*0.4*g)'),
    figur_loesung=balken([('A', [('pot', 306.07), ('kin', 24)]), ('Umkehrpunkt', [('pot', 141.72), ('R', 188.35)]), ('steht', [('R', 330.07)])], hoehe=120)),
  t(r'Wie schnell müsste sie bei A mindestens sein, damit sie D erreicht?', r'\(v_{\text{min}} \approx 3.13\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall steht sie genau bei D. Bilanz von A bis D, durch \(m\) geteilt:</p>\[ g \cdot h_A + \frac{v_{\text{min}}^2}{2} = g \cdot h_D + \mu_{\text{G}} \cdot g \cdot l \]\[ v_{\text{min}} = \sqrt{2 \cdot g \cdot (h_D + \mu_{\text{G}} \cdot l - h_A)} \]\[ 1.50\;\text{m} + 1.60\;\text{m} - 2.60\;\text{m} = 0.50\;\text{m} \]\[ v_{\text{min}} = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 0.50\;\text{m}} \]\[ v_{\text{min}} \approx 3.13\;\text{m/s} \]',
    'starttempo(0.4, 4.0*m, 2.60*m - 1.50*m)', werte=dict(v_min='(2*g*0.5*m)**0.5')),
 ]),


 dict(id='dk2', abschnitt='D', kompetenz='4.3-4, 4.3-1', stufe='kern', titel='Wohin geht die Energie?', lernen='reibung',
  auftrag=r'In welche Form geht die Energie zum grössten Teil über?', teile=[
  w(r'Ein Elektrozug fährt auf ebener Strecke an. Fahrwiderstände sind noch klein.', WOHIN, 'Bewegungsenergie', r'<p>Der Motor macht den Zug schneller. Seine Höhe ändert sich nicht.</p>', 'wohin(kin=90, waerme=10)'),
  w(r'Auf einer ebenen Strasse trittst du kräftig in die Pedale und fährst mit konstantem Tempo.', WOHIN, 'thermische Energie', r'<p>Bewegungs- und Lageenergie bleiben gleich. Alles, was du zuführst, wird über Luftwiderstand und Reibung zu Wärme.</p>', 'wohin(waerme=100)'),
  w(r'Ein Lift fährt mit konstantem Tempo in den zehnten Stock. Reibung und Motorverluste sind klein.', WOHIN, 'Lageenergie', r'<p>Das Tempo ändert sich nicht, die Höhe schon.</p>', 'wohin(pot=85, waerme=15)'),
  w(r'Ein Elektrobus bremst mit seinem Motor, der dabei als Generator arbeitet. Die Verluste sind klein.', WOHIN, 'chemische Energie im Akku', r'<p>Der Generator lädt den Akku. Mit dieser Energie kann der Bus wieder anfahren (Rekuperation).</p>', 'wohin(akku=70, waerme=30)'),
 ]),

 dict(id='dk3', abschnitt='D', kompetenz='4.3-4', stufe='kern', titel='Rutschstange', lernen='reibung', figur=f_stange(),
  auftrag=r'Eine Feuerwehrfrau (mit Ausrüstung \(75\;\text{kg}\)) rutscht aus der Ruhe an einer Stange \(4.5\;\text{m}\) hinunter. Unten ist sie \(3.0\;\text{m/s}\) schnell.',
  werte=dict(m='75*kg', h='4.5*m', v='3.0*m/s', E_pot='75*kg*g*4.5*m', E_kin='(337.5*J)', W_R='75*kg*g*4.5*m - 337.5*J'), teile=[
  t(r'Wie viel Energie wird durch die Reibung an der Stange zu Wärme?', r'\(W_R \approx 2.97\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> Nullniveau unten. Die Lageenergie wird zu Bewegungsenergie und Reibungsarbeit.</p>\[ E_{\text{pot}} = E_{\text{kin}} + W_R \]\[ E_{\text{pot}} = 75\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 4.5\;\text{m} \approx 3311\;\text{J} \]\[ E_{\text{kin}} = \frac{1}{2} \cdot 75\;\text{kg} \cdot (3.0\;\text{m/s})^2 = 337.5\;\text{J} \]\[ W_R = 3311\;\text{J} - 337.5\;\text{J} \]\[ W_R \approx 2973\;\text{J} \approx 2.97\;\text{kJ} \]',
    '(75*kg*g - 75*kg*(3.0*m/s)**2/(2*4.5*m))*4.5*m', figur_loesung=balken([('oben', [('pot', 3310.9)]), ('unten', [('R', 2973.4), ('kin', 337.5)])], 'kJ', 120)),
  t(r'Wie gross ist die mittlere Reibungskraft?', r'\(F_R \approx 661\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Die Reibungsarbeit ist Reibungskraft mal Weg.</p>\[ W_R = F_R \cdot h \]\[ F_R = \frac{W_R}{h} \]\[ F_R = \frac{2973\;\text{J}}{4.5\;\text{m}} \approx 661\;\text{N} \]<p>Sie ist etwas kleiner als die Gewichtskraft von \(736\;\text{N}\), darum wird die Frau langsam schneller.</p>',
    '75*kg*g - 75*kg*(3.0*m/s)**2/(2*4.5*m)', werte=dict(F_R='(75*kg*g*4.5*m - 337.5*J)/(4.5*m)')),

 ]),

 dict(id='dk4', abschnitt='D', kompetenz='4.3-4', stufe='kern', titel='Elektroroller am Berg', lernen='lieferwagen', figur=f_roller(),
  auftrag=r'Ein Elektroroller startet am Fuss einer Steigung aus dem Stand. Nach \(300\;\text{m}\) Weg ist er \(14\;\text{m}\) höher und fährt mit \(12.5\;\text{m/s}\). Roller und Fahrer haben zusammen \(160\;\text{kg}\), der Fahrwiderstand beträgt im Mittel \(45\;\text{N}\).',
  werte=dict(m='160*kg', h='14*m', v='12.5*m/s', s='300*m', F_R='45*N', E_kin='(12500*J)', E_pot='(160*kg*g)*14*m', W_R='(13500*J)', W_Motor='160*kg*g*14*m + 26000*J'), teile=[
  t(r'Wie viel Bewegungsenergie und wie viel Lageenergie hat der Roller oben gewonnen?', r'\(E_{\text{kin}} = 12.5\;\text{kJ}\), \(E_{\text{pot}} \approx 22.0\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> Nullniveau unten, dort sind beide Energien null.</p>\[ E_{\text{kin}} = \frac{1}{2} \cdot m \cdot v^2 \]\[ E_{\text{kin}} = \frac{1}{2} \cdot 160\;\text{kg} \cdot (12.5\;\text{m/s})^2 \]\[ E_{\text{kin}} = 12\,500\;\text{J} = 12.5\;\text{kJ} \]\[ E_{\text{pot}} = m \cdot g \cdot h \]\[ E_{\text{pot}} = 160\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 14\;\text{m} \]\[ E_{\text{pot}} \approx 21\,974\;\text{J} \approx 22.0\;\text{kJ} \]',
    '(160*kg*(12.5*m/s)*(12.5*m/s)/2, 160*kg*g*14*m)', probe=['m']),
  t(r'Welche Arbeit muss der Motor am Rad verrichten?', r'\(W_{\text{Motor}} \approx 48.0\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> Am Anfang ist die mechanische Energie null. Alles kommt vom Motor.</p>\[ W_{\text{Motor}} = E_{\text{kin}} + E_{\text{pot}} + W_R \]\[ W_R = F_R \cdot s = 45\;\text{N} \cdot 300\;\text{m} = 13.5\;\text{kJ} \]\[ W_{\text{Motor}} = 12.5\;\text{kJ} + 21.97\;\text{kJ} + 13.5\;\text{kJ} \]\[ W_{\text{Motor}} \approx 48.0\;\text{kJ} \]<p>Für den Fahrwiderstand zählt der Weg von \(300\;\text{m}\), für die Lageenergie nur die Höhe.</p>',
    '(160*kg*(12.5*m/s)**2/(2*300*m) + 160*kg*g*(14*m)/(300*m) + 45*N)*300*m', figur_loesung=balken([('zugeführt', [('Motor', 47974.4)]), ('oben', [('pot', 21974.4), ('kin', 12500), ('R', 13500)])], 'kJ', 130)),
 ]),

 dict(id='dk5', abschnitt='D', kompetenz='4.3-4', stufe='kern', titel='Ausgleiten auf dem Eis', lernen='reibung', figur=f_eislauf(),
  auftrag=r'Eine Eisläuferin (\(58\;\text{kg}\)) gleitet mit \(7.0\;\text{m/s}\) und stösst sich nicht mehr ab. Eis und Luft bremsen sie zusammen mit konstant \(9.0\;\text{N}\).',
  werte=dict(m='58*kg', v_0='7.0*m/s', F_R='9.0*N'), teile=[
  t(r'Wie weit gleitet sie, bis sie stillsteht?', r'\(s \approx 158\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Die ganze Bewegungsenergie wird zu Reibungsarbeit.</p>\[ \frac{1}{2} \cdot m \cdot v_0^2 = F_R \cdot s \]\[ s = \frac{m \cdot v_0^2}{2 \cdot F_R} \]\[ s = \frac{58\;\text{kg} \cdot (7.0\;\text{m/s})^2}{2 \cdot 9.0\;\text{N}} \approx 158\;\text{m} \]', 'bremsweg(9.0*N, 58*kg, 7.0*m/s)', werte=dict(s='58*kg*(7*m/s)**2/(18*N)')),
  t(r'Wie schnell ist sie nach \(60\;\text{m}\)?', r'\(v_1 \approx 5.51\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Ein Teil der Bewegungsenergie ist schon Reibungsarbeit, der Rest ist noch da.</p>\[ \frac{1}{2} \cdot m \cdot v_0^2 = \frac{1}{2} \cdot m \cdot v_1^2 + F_R \cdot s_1 \]\[ \frac{1}{2} \cdot 58\;\text{kg} \cdot (7.0\;\text{m/s})^2 = 1421\;\text{J} \]\[ F_R \cdot s_1 = 9.0\;\text{N} \cdot 60\;\text{m} = 540\;\text{J} \]\[ \frac{1}{2} \cdot m \cdot v_1^2 = 1421\;\text{J} - 540\;\text{J} = 881\;\text{J} \]\[ v_1 = \sqrt{\frac{2 \cdot 881\;\text{J}}{58\;\text{kg}}} \approx 5.51\;\text{m/s} \]',
    'resttempo(9.0*N, 58*kg, 7.0*m/s, 60*m)', werte=dict(s_1='60*m', v_1='(2*881*J/(58*kg))**0.5'), figur_loesung=balken([('Start', [('kin', 1421)]), ('nach 60 m', [('kin', 881), ('R', 540)])], 'J', 110).replace('1420 J', '1421 J')),

 ]),

 dict(id='dv1', abschnitt='D', kompetenz='4.3-4, 4.3-3', stufe='vertiefung', titel='Klotz an der Feder', quelle='Stahl auf Holz', figur=f_federklotz(),
  auftrag=r'Ein Stahlklotz (\(0.50\;\text{kg}\)) liegt lose an einer Feder mit \(D = 500\;\text{N/m}\), die um \(8.0\;\text{cm}\) zusammengedrückt ist. Du lässt ihn los. Er gleitet über den waagrechten Holztisch, für Stahl auf Holz gilt \(\mu_{\text{G}} = 0.4\). Die Masse der Feder ist vernachlässigbar.',
  werte=dict(m='0.50*kg', D='500*N/m', s_0='0.080*m', mu_G='0.4', F_R='0.4*0.5*kg*g', E_sp='1.6*J'), teile=[
  t(r'Wie weit vom Start entfernt kommt der Klotz zum Stillstand?', r'\(s \approx 0.815\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Am Anfang gibt es nur Spannenergie, am Schluss nur Reibungsarbeit. Die Reibung wirkt vom Start an, auch solange die Feder noch drückt. \(8.0\;\text{cm} = 0.080\;\text{m}\).</p>\[ \frac{1}{2} \cdot D \cdot s_0^2 = F_R \cdot s \]\[ E_{\text{sp}} = \frac{1}{2} \cdot 500\;\text{N/m} \cdot (0.080\;\text{m})^2 = 1.6\;\text{J} \]\[ F_R = \mu_{\text{G}} \cdot m \cdot g \]\[ F_R = 0.4 \cdot 0.50\;\text{kg} \cdot 9.81\;\text{m/s}^2 = 1.962\;\text{N} \]\[ s = \frac{1.6\;\text{J}}{1.962\;\text{N}} \approx 0.815\;\text{m} \]',
    'klotzweg(0.50*kg, 500*N/m, 8.0*cm, 0.4, ganz=True)', werte=dict(s='1.6*J/(0.4*0.5*kg*g)')),
  t(r'Wie schnell ist er in dem Moment, in dem die Feder entspannt ist?', r'\(v \approx 2.40\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Bis dahin ist er \(0.080\;\text{m}\) weit gerutscht.</p>\[ E_{\text{sp}} = E_{\text{kin}} + F_R \cdot s_0 \]\[ F_R \cdot s_0 = 1.962\;\text{N} \cdot 0.080\;\text{m} \approx 0.157\;\text{J} \]\[ E_{\text{kin}} = 1.6\;\text{J} - 0.157\;\text{J} = 1.443\;\text{J} \]\[ v = \sqrt{\frac{2 \cdot E_{\text{kin}}}{m}} \]\[ v = \sqrt{\frac{2 \cdot 1.443\;\text{J}}{0.50\;\text{kg}}} \approx 2.40\;\text{m/s} \]',
    'klotzweg(0.50*kg, 500*N/m, 8.0*cm, 0.4)', werte=dict(E_kin='1.6*J - 0.4*0.5*kg*g*0.08*m', v='(2*(1.6*J - 0.4*0.5*kg*g*0.08*m)/(0.5*kg))**0.5'),
    figur_loesung=balken([('Start', [('sp', 1.6)]), ('Feder entspannt', [('kin', 1.443), ('R', 0.157)]), ('steht', [('R', 1.6)])], hoehe=120)),
 ]),

 dict(id='dv2', abschnitt='D', kompetenz='4.3-4, 4.3-6', stufe='vertiefung', titel='Springender Basketball', figur=f_basketball(),
  auftrag=r'Ein Basketball fällt aus \(1.80\;\text{m}\) Höhe und springt nach dem Aufprall noch \(1.35\;\text{m}\) hoch. Die Höhen gelten für die Unterseite des Balls. Der Luftwiderstand ist vernachlässigbar.',
  werte=dict(h_0='1.80*m', h_1='1.35*m', m='0.6*kg'), probe=['m'], teile=[
  t(r'Welcher Anteil der mechanischen Energie geht beim Aufprall verloren?', r'\(25\;\%\)',
    r'<p><strong>Ansatz:</strong> Ganz oben ist die ganze mechanische Energie Lageenergie. Es bleibt der Anteil</p>\[ \frac{m \cdot g \cdot h_1}{m \cdot g \cdot h_0} = \frac{1.35\;\text{m}}{1.80\;\text{m}} = 0.75 \]\[ 1 - 0.75 = 0.25 = 25\;\% \]<p>Die Energie steckt danach in etwas wärmerem Ball und Boden.</p>', '(1.80*m - 1.35*m)/(1.80*m)', figur_loesung=balken([('vorher', [('pot', 1.8)]), ('nachher', [('pot', 1.35), ('th', 0.45)])], hoehe=110)),
  t(r'Wie schnell ist der Ball unmittelbar nach dem Aufprall?', r'\(v_1 \approx 5.15\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Nach dem Aufprall gilt wieder die Energieerhaltung, jetzt mit der Höhe \(h_1\).</p>\[ \frac{1}{2} \cdot m \cdot v_1^2 = m \cdot g \cdot h_1 \]\[ v_1 = \sqrt{2 \cdot g \cdot h_1} \]\[ v_1 = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 1.35\;\text{m}} \]\[ v_1 \approx 5.15\;\text{m/s} \]', 'fall(1.35*m)', werte=dict(v_1='(2*g*1.35*m)**0.5')),
  t(r'Bei jedem Aufprall geht derselbe Anteil verloren. Nach dem wievielten Aufprall springt der Ball zum ersten Mal weniger als \(0.50\;\text{m}\) hoch?', r'nach dem \(5\). Aufprall',
    r'<p><strong>Ansatz:</strong> Die Höhe wird bei jedem Aufprall mit \(0.75\) multipliziert.</p>\[ h_n = 1.80\;\text{m} \cdot 0.75^{n} \]\[ 1.80\;\text{m} \cdot 0.75^4 \approx 0.570\;\text{m} \]\[ 1.80\;\text{m} \cdot 0.75^5 \approx 0.427\;\text{m} \]<p>Nach dem vierten Aufprall sind es noch \(0.570\;\text{m}\), nach dem fünften weniger als \(0.50\;\text{m}\).</p>', 'huepfer(1.80*m, 0.75, 0.50*m)', genau=True, werte=dict(h_n='1.80*m*0.75**3', n='1 + 2')),
 ]),

 dict(id='dv3', abschnitt='D', kompetenz='4.3-4', stufe='vertiefung', titel='Mountainbike im Tal', figur=f_biketal(),
  auftrag=r'Eine Mountainbikerin (mit Velo \(88\;\text{kg}\)) startet oben aus der Ruhe und rollt \(180\;\text{m}\) weit ins Tal. Dabei verliert sie \(25\;\text{m}\) Höhe. Danach rollt sie einen Gegenhang hinauf, der auf \(100\;\text{m}\) Weg \(8.0\;\text{m}\) steigt. Der Fahrwiderstand beträgt im Mittel \(60\;\text{N}\), sie tritt und bremst nicht.',
  werte=dict(m='88*kg', h='25*m', s_1='180*m', F_R='60*N', E_kin='88*kg*g*25*m - 10800*J'), teile=[
  t(r'Wie schnell ist sie im Tal?', r'\(v \approx 15.7\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Die Lageenergie wird zu Bewegungsenergie und Reibungsarbeit.</p>\[ m \cdot g \cdot h = E_{\text{kin}} + F_R \cdot s_1 \]\[ m \cdot g \cdot h = 88\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 25\;\text{m} \]\[ m \cdot g \cdot h = 21\,582\;\text{J} \]\[ F_R \cdot s_1 = 60\;\text{N} \cdot 180\;\text{m} = 10\,800\;\text{J} \]\[ E_{\text{kin}} = 21\,582\;\text{J} - 10\,800\;\text{J} = 10\,782\;\text{J} \]\[ v = \sqrt{\frac{2 \cdot 10\,782\;\text{J}}{88\;\text{kg}}} \approx 15.7\;\text{m/s} \]<p>Das sind rund \(56\;\text{km/h}\). Die Hälfte der Lageenergie ist zu Wärme geworden, vor allem durch den Luftwiderstand.</p>',
    'endtempo(88*kg*g*(25*m)/(180*m) - 60*N, 88*kg, 180*m)', werte=dict(v='(2*(88*kg*g*25*m - 10800*J)/(88*kg))**0.5')),
  t(r'Welche Strecke schafft sie auf dem Gegenhang?', r'\(s_2 \approx 83.5\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Am Umkehrpunkt steht sie still. Weg \(s_2\) und Höhe \(h_2\) hängen zusammen: Je Meter Weg steigt der Hang um \(0.080\;\text{m}\).</p>\[ E_{\text{kin}} = m \cdot g \cdot h_2 + F_R \cdot s_2 \]\[ h_2 = 0.080 \cdot s_2 \]\[ E_{\text{kin}} = (m \cdot g \cdot 0.080 + F_R) \cdot s_2 \]\[ m \cdot g \cdot 0.080 + F_R = 69.06\;\text{N} + 60\;\text{N} = 129.06\;\text{N} \]\[ s_2 = \frac{10\,782\;\text{J}}{129.06\;\text{N}} \approx 83.5\;\text{m} \]<p>Dabei gewinnt sie nur \(6.7\;\text{m}\) Höhe, viel weniger als die \(25\;\text{m}\) vom Start.</p>',
    'bremsweg(88*kg*g*(8.0*m)/(100*m) + 60*N, 88*kg, endtempo(88*kg*g*(25*m)/(180*m) - 60*N, 88*kg, 180*m))', werte=dict(s_2='(88*kg*g*25*m - 10800*J)/(88*kg*g*0.08 + 60*N)', h_2='0.08*(88*kg*g*25*m - 10800*J)/(88*kg*g*0.08 + 60*N)'),
    figur_loesung=balken([('Start', [('pot', 21582)]), ('im Tal', [('kin', 10782), ('R', 10800)]), ('Umkehrpunkt', [('pot', 5769.5), ('R', 15812.5)])], hoehe=120)),
 ]),


 # ── E Leistung und Wirkungsgrad ──
 dict(id='ek1', abschnitt='E', kompetenz='4.3-6', stufe='kern', titel='Stimmt das?', lernen='leistung', auftrag='Richtig oder falsch?', teile=[
  w(r'«Die Kilowattstunde ist eine Einheit der Leistung.»', RF, 'Falsch', r'<p>Leistung mal Zeit ist Energie. Die Kilowattstunde ist eine Energie:</p>\[ 1\;\text{kWh} = 1000\;\text{W} \cdot 3600\;\text{s} = 3.6\;\text{MJ} \]', 'urteil((1*kWh).d == (1*W).d)'),
  w(r'«Zwei gleich schwere Personen steigen dieselbe Treppe hoch, eine rennt, eine geht. Beide verrichten gleich viel Hubarbeit.»', RF, 'Richtig',
    r'<p>Gewicht und Höhe sind gleich, also ist auch die Hubarbeit gleich. Wer rennt, braucht weniger Zeit und hat darum die grössere Leistung.</p>', 'urteil(abs((70*kg*g*9*m/(8*s)*(8*s) - 70*kg*g*9*m/(20*s)*(20*s)).v) < 1e-6)'),
  w(r'«Ein Haartrockner mit \(2000\;\text{W}\) braucht in \(3\) Minuten weniger Energie als eine Lampe mit \(10\;\text{W}\) in \(15\) Stunden.»', RF, 'Richtig',
    r'<p>Es kommt auf Leistung und Zeit an:</p>\[ 2000\;\text{W} \cdot 0.05\;\text{h} = 100\;\text{Wh} \]\[ 10\;\text{W} \cdot 15\;\text{h} = 150\;\text{Wh} \]', 'urteil(2000*W*(3*minute) < 10*W*(15*h))'),
  w(r'«Ein sehr guter Motor kann einen Wirkungsgrad von \(110\;\%\) haben.»', RF, 'Falsch', r'<p>Er würde mehr Energie abgeben, als er aufnimmt. Das widerspricht der Energieerhaltung.</p>', 'urteil(100*J - 110*J > 0*J)'),

 ]),

 dict(id='ek2', abschnitt='E', kompetenz='4.3-6', stufe='kern', titel='Hebebühne in der Garage', lernen='leistung', figur=f_hebebuehne(),
  auftrag=r'Eine Hebebühne hebt ein Auto (\(1650\;\text{kg}\)) in \(38\;\text{s}\) um \(1.75\;\text{m}\). Ihr Elektromotor nimmt dabei \(1.5\;\text{kW}\) auf.', werte=dict(m='1650*kg', h='1.75*m', t='38*s', W='1650*kg*g*1.75*m', P_nutz='1650*kg*g*1.75*m/(38*s)', P_zu='1.5*kW'), teile=[
  t(r'Welche Hubarbeit verrichtet die Bühne am Auto?', r'\(W \approx 28.3\;\text{kJ}\)', r'<p><strong>Ansatz:</strong> Hubarbeit.</p>\[ W = m \cdot g \cdot h \]\[ W = 1650\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 1.75\;\text{m} \]\[ W \approx 28\,326\;\text{J} \approx 28.3\;\text{kJ} \]', '1650*kg*g*1.75*m'),
  t(r'Wie gross ist die mittlere Hubleistung?', r'\(P_{\text{nutz}} \approx 745\;\text{W}\)', r'<p><strong>Ansatz:</strong> Leistung ist Arbeit pro Zeit.</p>\[ P_{\text{nutz}} = \frac{W}{t} \]\[ P_{\text{nutz}} = \frac{28\,326\;\text{J}}{38\;\text{s}} \approx 745\;\text{W} \]', '1650*kg*g*(1.75*m/(38*s))'),
  t(r'Welchen Wirkungsgrad hat die Anlage?', r'\(\eta \approx 49.7\;\%\)',
    r'<p><strong>Ansatz:</strong> Beide Leistungen gelten für dieselbe Zeit. Darum darfst du statt der Energien die Leistungen vergleichen.</p>\[ \eta = \frac{P_{\text{nutz}}}{P_{\text{zu}}} \]\[ \eta = \frac{745.4\;\text{W}}{1500\;\text{W}} \approx 0.497 = 49.7\;\% \]<p>Mitgezählt sind nur die Joule, die im Auto stecken. Den Rest brauchen Verluste in Motor und Antrieb, die Reibung und das Heben der Arme.</p>',
    '1650*kg*g*1.75*m/(1.5*kW*38*s)', werte=dict(eta='1650*kg*g*1.75*m/(1.5*kW*38*s)'), figur_loesung=fluss(('elektrisch', 1500), [('Auto heben', 745), ('Verluste', 755)], einheit='W')),

 ]),

 dict(id='ek3', abschnitt='E', kompetenz='4.3-6', stufe='kern', titel='Pflügen', lernen='kraftmalv', figur=f_pflug(),
  auftrag=r'Ein Traktor zieht einen Pflug mit \(18\;\text{kN}\) und konstant \(7.2\;\text{km/h}\) über ein ebenes Feld.', werte=dict(F='18*kN', v='7.2*km/h', P='(36*kW)'), teile=[
  t(r'Welche Leistung bringt er am Pflug auf?', r'\(P = 36\;\text{kW}\)', r'<p><strong>Ansatz:</strong> Bei konstanter Geschwindigkeit ist die Leistung Kraft mal Geschwindigkeit, mit \(v\) in \(\text{m/s}\).</p>\[ P = F \cdot v \]\[ v = \frac{7.2}{3.6}\;\text{m/s} = 2.0\;\text{m/s} \]\[ P = 18\,000\;\text{N} \cdot 2.0\;\text{m/s} \]\[ P = 36\,000\;\text{W} = 36\;\text{kW} \]', '(7.2*km/h)*18*kN'),
  t(r'Auf schwerem Boden braucht der Pflug \(25\;\text{kN}\). Höchstens \(60\;\text{kW}\) stehen für das Ziehen bereit. Wie schnell kann der Traktor höchstens fahren?', r'\(v_{\text{max}} = 8.64\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> Dieselbe Formel, nach der Geschwindigkeit umgestellt.</p>\[ v_{\text{max}} = \frac{P_{\text{max}}}{F_2} \]\[ v_{\text{max}} = \frac{60\,000\;\text{W}}{25\,000\;\text{N}} = 2.4\;\text{m/s} \]\[ v_{\text{max}} = 2.4 \cdot 3.6\;\text{km/h} = 8.64\;\text{km/h} \]<p>Mehr Kraft bei gleicher Leistung heisst weniger Tempo. Darum schaltet man am Berg zurück.</p>',
    '60*kW/(25*kN)', werte=dict(F_2='25*kN', P_max='60*kW', v_max='60*kW/(25*kN)')),

 ]),

 dict(id='ek4', abschnitt='E', kompetenz='4.3-6', stufe='kern', titel='Luftentfeuchter im Keller', lernen='kwh',
  auftrag=r'Ein Luftentfeuchter nimmt \(320\;\text{W}\) auf und läuft jeden Tag \(14\;\text{h}\).', werte=dict(P='320*W', E='(320*W)*14*h*30'), teile=[
  t(r'Wie viele Kilowattstunden braucht er in \(30\) Tagen?', r'\(E \approx 134\;\text{kWh}\)', r'<p><strong>Ansatz:</strong> Energie ist Leistung mal Zeit. Mit Kilowatt und Stunden bekommst du direkt Kilowattstunden.</p>\[ E = P \cdot t \]\[ t = 30 \cdot 14\;\text{h} = 420\;\text{h} \]\[ E = 0.320\;\text{kW} \cdot 420\;\text{h} \approx 134\;\text{kWh} \]', 'sum((320*W*14*h for _ in range(29)), 320*W*14*h)', werte=dict(t='420*h')),
  t(r'Wie viele Megajoule sind das?', r'\(E \approx 484\;\text{MJ}\)', r'<p><strong>Ansatz:</strong> \(1\;\text{kWh} = 3.6\;\text{MJ}\), gerechnet mit dem ungerundeten Wert.</p>\[ E = 134.4 \cdot 3.6\;\text{MJ} \approx 484\;\text{MJ} \]', '320*W*14*h*30'),

 ]),

 dict(id='ek5', abschnitt='E', kompetenz='4.3-6', stufe='kern', titel='Wasser in den Tank', lernen='kette', figur=f_pumpe(),
  auftrag=r'Eine elektrische Pumpanlage hebt in jeder Minute \(500\;\text{l}\) Wasser aus einem Schacht \(18\;\text{m}\) hoch in einen Tank. Der Motor hat einen Wirkungsgrad von \(85\;\%\), die Pumpe samt Leitung einen von \(70\;\%\).',
  werte=dict(m='(500*kg)', h='18*m', t='(60*s)', eta_1='0.85', eta_2='0.70', eta='(0.595)', P_nutz='500*kg*g*18*m/(60*s)'), teile=[
  t(r'Wie gross ist der Wirkungsgrad der ganzen Anlage?', r'\(\eta = 59.5\;\%\)',
    r'<p><strong>Ansatz:</strong> Die Pumpe bekommt nur, was der Motor weitergibt. In einer Kette werden Wirkungsgrade multipliziert.</p>\[ \eta = \eta_1 \cdot \eta_2 \]\[ \eta = 0.85 \cdot 0.70 = 0.595 = 59.5\;\% \]<p>Der Gesamtwirkungsgrad ist immer kleiner als der kleinste einzelne.</p>', '1 - 0.15 - 0.85*0.30', figur_loesung=fluss(('elektrisch', 100), [('Wasser heben', 59.5), ('Pumpe', 25.5), ('Motor', 15)], einheit='%')),
  t(r'Welche Hubleistung braucht es?', r'\(P_{\text{nutz}} \approx 1.47\;\text{kW}\)', r'<p><strong>Ansatz:</strong> Hubarbeit in einer Minute, geteilt durch die Zeit. \(500\;\text{l}\) Wasser haben eine Masse von \(500\;\text{kg}\).</p>\[ P_{\text{nutz}} = \frac{m \cdot g \cdot h}{t} \]\[ P_{\text{nutz}} = \frac{500\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 18\;\text{m}}{60\;\text{s}} \]\[ P_{\text{nutz}} \approx 1472\;\text{W} \approx 1.47\;\text{kW} \]', 'WASSER*500*liter*g*(18*m)/minute'),
  t(r'Welche elektrische Leistung nimmt die Anlage auf?', r'\(P_{\text{zu}} \approx 2.47\;\text{kW}\)', r'<p><strong>Ansatz:</strong> Definition des Wirkungsgrads, nach der zugeführten Leistung umgestellt.</p>\[ \eta = \frac{P_{\text{nutz}}}{P_{\text{zu}}} \]\[ P_{\text{zu}} = \frac{P_{\text{nutz}}}{\eta} \]\[ P_{\text{zu}} = \frac{1471.5\;\text{W}}{0.595} \]\[ P_{\text{zu}} \approx 2473\;\text{W} \approx 2.47\;\text{kW} \]<p>Kontrolle: Zugeführt wird immer mehr als genutzt. Wer mit \(\eta\) multipliziert, bekommt zu wenig.</p>',
    'WASSER*500*liter*g*(18*m)/minute/0.70/0.85', werte=dict(P_zu='500*kg*g*18*m/(60*s)/0.595')),
 ]),

 dict(id='ek6', abschnitt='E', kompetenz='4.3-6, 4.3-4', stufe='kern', titel='Reisebus auf dem Weg in die Berge', lernen='lieferwagen', beleg='Heizwert von Diesel: Richtwert', figur=f_bus(),
  auftrag=r'Ein Reisebus (\(16\;\text{t}\)) fährt in \(5.0\;\text{min}\) eine \(4.5\;\text{km}\) lange, ansteigende Strecke. Er gewinnt \(95\;\text{m}\) Höhe und wird von \(40\;\text{km/h}\) auf \(60\;\text{km/h}\) schneller. Der Bordcomputer meldet, dass der Motor dafür \(2.3\;\text{l}\) Diesel gebraucht hat. Diesel hat einen Heizwert von \(42.6\;\text{MJ/kg}\) und eine Dichte von \(0.83\;\text{kg/l}\). Der Motor hat einen Wirkungsgrad von \(36\;\%\).',
  werte=dict(m='16*t', h='95*m', v_1='40*km/h', v_2='60*km/h', s='4.5*km', t='300*s', eta='0.36', H='42.6*MJ/kg', rho='0.83*kg/liter', DE_kin='8000*kg*((60*km/h)**2 - (40*km/h)**2)', DE_pot='(16000*kg)*g*95*m', W_Motor=BUS_W), teile=[
  t(r'Wie gross ist die mittlere mechanische Leistung des Motors?', r'\(P \approx 97.6\;\text{kW}\)',
    r'<p><strong>Ansatz:</strong> Heizwert mal Masse gibt die zugeführte Energie. Davon macht der Motor \(36\;\%\) zu mechanischer Arbeit.</p>\[ m_D = \rho \cdot V = 0.83\;\text{kg/l} \cdot 2.3\;\text{l} = 1.909\;\text{kg} \]\[ E_{\text{zu}} = H \cdot m_D = 42.6\;\text{MJ/kg} \cdot 1.909\;\text{kg} \]\[ E_{\text{zu}} \approx 81.32\;\text{MJ} \]\[ W_{\text{Motor}} = \eta \cdot E_{\text{zu}} = 0.36 \cdot 81.32\;\text{MJ} \]\[ W_{\text{Motor}} \approx 29.28\;\text{MJ} \]<p>Leistung ist Arbeit pro Zeit, mit \(t = 5.0\;\text{min} = 300\;\text{s}\):</p>\[ P = \frac{W_{\text{Motor}}}{t} = \frac{29\,280\;\text{kJ}}{300\;\text{s}} \approx 97.6\;\text{kW} \]',
    '0.36*(2.3*liter/(5.0*minute))*(0.83*kg/liter)*(42.6*MJ/kg)', werte=dict(V='2.3*liter', m_D='1.909*kg', E_zu='2.3*0.83*42.6*MJ', P=BUS_W + '/(300*s)'), figur_loesung=fluss(('Diesel', 81.3), [('Motorarbeit', 29.3), ('Abwärme', 52)], einheit='MJ')),
  t(r'Um wie viel nehmen Lageenergie und Bewegungsenergie des Busses zu?', r'\(\Delta E_{\text{pot}} \approx 14.9\;\text{MJ}\), \(\Delta E_{\text{kin}} \approx 1.23\;\text{MJ}\)',
    r'<p><strong>Ansatz:</strong> Lageenergie aus dem Höhengewinn, Bewegungsenergie als Differenz zweier Werte. \(16\;\text{t} = 16\,000\;\text{kg}\).</p>\[ \Delta E_{\text{pot}} = m \cdot g \cdot h \]\[ \Delta E_{\text{pot}} = 16\,000\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 95\;\text{m} \]\[ \Delta E_{\text{pot}} \approx 14.9\;\text{MJ} \]\[ v_1 = \frac{40}{3.6}\;\text{m/s} \approx 11.11\;\text{m/s} \]\[ v_2 = \frac{60}{3.6}\;\text{m/s} \approx 16.67\;\text{m/s} \]'
    r'\[ \Delta E_{\text{kin}} = \frac{1}{2} \cdot m \cdot (v_2^2 - v_1^2) \]\[ v_2^2 - v_1^2 \approx 154.3\;\text{m}^2/\text{s}^2 \]\[ \Delta E_{\text{kin}} \approx 1.23\;\text{MJ} \]<p>Typischer Fehler: die Differenz der Geschwindigkeiten quadrieren. Du musst zuerst quadrieren, dann abziehen.</p>',
    '(16*t*g*95*m, 16*t*(60*km/h - 40*km/h)*(60*km/h + 40*km/h)/2)'),
  t(r'Wie gross ist der Fahrwiderstand im Mittel?', r'\(F_R \approx 2.92\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Was von der Motorarbeit nicht als Lage- oder Bewegungsenergie im Bus steckt, ist Reibungsarbeit.</p>\[ W_{\text{Motor}} = \Delta E_{\text{pot}} + \Delta E_{\text{kin}} + F_R \cdot s \]\[ F_R = \frac{W_{\text{Motor}} - \Delta E_{\text{pot}} - \Delta E_{\text{kin}}}{s} \]\[ \Delta E_{\text{pot}} + \Delta E_{\text{kin}} \approx 16.15\;\text{MJ} \]\[ F_R = \frac{29\,276\;\text{kJ} - 16\,146\;\text{kJ}}{4500\;\text{m}} \]\[ F_R \approx 2.92\;\text{kN} \]',
    '0.36*2.3*liter*(0.83*kg/liter)*(42.6*MJ/kg)/(4.5*km) - 16*t*g*(95*m/(4.5*km)) - 16*t*(60*km/h - 40*km/h)*(60*km/h + 40*km/h)/2/(4.5*km)', werte=dict(F_R='(' + BUS_W + ' - (16000*kg)*g*95*m - 8000*kg*((60*km/h)**2 - (40*km/h)**2))/(4500*m)'),
    figur_loesung=balken([('Motor', [('Motor', 29.276e6)]), ('Bus', [('pot', 14.911e6), ('kin', 1.2346e6), ('R', 13.131e6)])], 'MJ', 150)),
  t(r'Am nächsten Tag fährt der Bus ohne Gäste (\(12\;\text{t}\)) dieselbe Strecke in derselben Zeit und mit denselben Geschwindigkeiten. Der Fahrwiderstand beträgt jetzt \(2.5\;\text{kN}\). Mit welcher mittleren Leistung fährt er, und wie viele Liter Diesel braucht er?', r'\(P_2 \approx 77.9\;\text{kW}\), \(V_2 \approx 1.84\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> Dieselbe Bilanz, jetzt mit bekanntem Fahrwiderstand. Lage- und Bewegungsenergie sind proportional zur Masse.</p>\[ \Delta E = \frac{12\;\text{t}}{16\;\text{t}} \cdot 16.146\;\text{MJ} \approx 12.11\;\text{MJ} \]\[ W_R = 2500\;\text{N} \cdot 4500\;\text{m} = 11.25\;\text{MJ} \]\[ W_2 = 12.11\;\text{MJ} + 11.25\;\text{MJ} = 23.36\;\text{MJ} \]\[ P_2 = \frac{W_2}{t} = \frac{23\,360\;\text{kJ}}{300\;\text{s}} \approx 77.9\;\text{kW} \]<p>Vom Wirkungsgrad zum Diesel:</p>\[ E_{\text{zu,2}} = \frac{W_2}{\eta} = \frac{23.36\;\text{MJ}}{0.36} \approx 64.9\;\text{MJ} \]'
    r'\[ V_2 = \frac{E_{\text{zu,2}}}{H \cdot \rho} \]\[ V_2 = \frac{64.89\;\text{MJ}}{42.6\;\text{MJ/kg} \cdot 0.83\;\text{kg/l}} \]\[ V_2 \approx 1.84\;\text{l} \]<p>Der Bus ist ein Viertel leichter, spart aber nur ein Fünftel des Diesels.</p>',
    '((12*t*g*95*m + 12*t*(60*km/h - 40*km/h)*(60*km/h + 40*km/h)/2)/(5.0*minute) + 2.5*kN*(4.5*km/(5.0*minute)), (12*t*g*95*m + 12*t*(60*km/h - 40*km/h)*(60*km/h + 40*km/h)/2 + 2.5*kN*4.5*km)/0.36/(42.6*MJ/kg*(0.83*kg/liter)))',
    werte=dict(DE=BUS_LEER, W_R='(11.25*MJ)', W_2='(' + BUS_LEER + ' + 11.25*MJ)', P_2='(' + BUS_LEER + ' + 11.25*MJ)/(300*s)', E_zu2='(' + BUS_LEER + ' + 11.25*MJ)/0.36', V_2='(' + BUS_LEER + ' + 11.25*MJ)/0.36/(42.6*MJ/kg)/(0.83*kg/liter)')),
 ]),


 dict(id='ek7', abschnitt='E', kompetenz='4.3-6', stufe='kern', titel='Solaranlage auf dem Dach', lernen='kwh',
  figur=[graph([(SOLAR, BLAU, '', (0, 0))], 24, 4, 5, 1, ('t', '', 'h'), ('P', '', 'kW'), 'Leistungs-Zeit-Diagramm einer Solaranlage: null bis 8 Uhr, steigt bis 12 Uhr auf 4 Kilowatt, bleibt bis 16 Uhr gleich, sinkt bis 20 Uhr auf null.'), f_ertrag()],
  auftrag=r'Das grosse Diagramm zeigt vereinfacht, welche elektrische Leistung eine Solaranlage an einem klaren Frühlingstag liefert.', teile=[
  w(r'Welches der drei kleinen Diagramme zeigt die Energie, die die Anlage seit Mitternacht geliefert hat?', ('Diagramm 1', 'Diagramm 2', 'Diagramm 3'), 'Diagramm 2',
    r'<p>Bei Leistung null kommt keine Energie dazu, die Linie verläuft waagrecht. Je grösser die Leistung, desto steiler steigt die Energie. Am Abend sinkt sie nicht wieder: Was geliefert ist, bleibt geliefert.</p>', "ertragsbild(((0, 0), (8, 0), (12, 4), (16, 4), (20, 0), (24, 0)))"),
  t(r'Wie viele Kilowattstunden liefert die Anlage an diesem Tag?', r'\(E = 32\;\text{kWh}\)',
    r'<p><strong>Ansatz:</strong> \(E = P \cdot t\) ist im Leistungs-Zeit-Diagramm die Fläche unter der Linie: zwei Dreiecke und ein Rechteck.</p>\[ E_1 = \frac{1}{2} \cdot 4\;\text{kW} \cdot 4\;\text{h} = 8\;\text{kWh} \]\[ E_2 = 4\;\text{kW} \cdot 4\;\text{h} = 16\;\text{kWh} \]\[ E_3 = E_1 = 8\;\text{kWh} \]\[ E = E_1 + E_2 + E_3 = 32\;\text{kWh} \]', '4*kW*((20*h - 8*h) + (16*h - 12*h))/2',
    werte=dict(E='32*kWh', P='(4*kW)', t='(8*h)', E_1='8*kWh', E_2='16*kWh', E_3='8*kWh'),
    figur_loesung=graph([(SOLAR, BLAU, '', (0, 0))], 24, 4, 5, 1, ('t', '', 'h'), ('P', '', 'kW'), 'Dasselbe Diagramm, die Fläche ist in Dreieck, Rechteck und Dreieck zerlegt: 8, 16 und 8 Kilowattstunden.',
                        flaechen=[([(8, 0), (12, 4), (12, 0)], GRUEN, '8', (10.8, 0.7)), ([(12, 0), (12, 4), (16, 4), (16, 0)], ORANGE, '16', (14, 1.8)), ([(16, 0), (16, 4), (20, 0)], LILA, '8', (17.2, 0.7))])),
  t(r'Die Geräte im Haus brauchen Tag und Nacht zusammen \(0.50\;\text{kW}\). Wie viel mehr Energie liefert die Anlage an diesem Tag, als das Haus braucht?', r'\(20\;\text{kWh}\) mehr',
    r'<p><strong>Ansatz:</strong> Bei konstanter Leistung ist die Energie Leistung mal Zeit.</p>\[ E_{\text{Haus}} = 0.50\;\text{kW} \cdot 24\;\text{h} = 12\;\text{kWh} \]\[ 32\;\text{kWh} - 12\;\text{kWh} = 20\;\text{kWh} \]<p>In der Nacht liefert die Anlage trotzdem nichts. Ohne Batterie kommt der Strom dann aus dem Netz.</p>', '4*kW*((20*h - 8*h) + (16*h - 12*h))/2 - 0.50*kW*24*h', werte=dict(E_Haus='12*kWh')),
 ]),


 dict(id='ev1', abschnitt='E', kompetenz='4.3-6', stufe='vertiefung', titel='Motorrad auf der Autobahn',
  auftrag=r'Ein Motorrad braucht für konstant \(80\;\text{km/h}\) auf ebener Strasse eine Antriebsleistung von \(6.0\;\text{kW}\). Nimm an, dass der Fahrwiderstand mit dem Quadrat der Geschwindigkeit wächst.', werte=dict(P_1='6.0*kW', v_1='80*km/h'), teile=[
  t(r'Welche Leistung braucht es für \(120\;\text{km/h}\)?', r'\(P_2 \approx 20.3\;\text{kW}\)',
    r'<p><strong>Ansatz:</strong> \(P = F \cdot v\). Die Kraft wächst mit \(v^2\), dazu kommt der Faktor \(v\). Die Leistung wächst mit \(v^3\).</p>\[ \frac{v_2}{v_1} = \frac{120\;\text{km/h}}{80\;\text{km/h}} = 1.5 \]\[ P_2 = 1.5^3 \cdot P_1 \]\[ P_2 = 3.375 \cdot 6.0\;\text{kW} \approx 20.3\;\text{kW} \]', '(6.0*kW/(80*km/h))*((120*km/h)/(80*km/h))**2*(120*km/h)', werte=dict(v_2='120*km/h', P_2='20.25*kW', F='(270*N)', v='80*km/h', P='6*kW')),
  t(r'Wievielmal so viel Energie braucht das Motorrad bei \(120\;\text{km/h}\) für einen Kilometer wie bei \(80\;\text{km/h}\)?', r'\(2.25\)-mal so viel',
    r'<p><strong>Ansatz:</strong> Für einen Kilometer zählt die Kraft, denn \(W = F \cdot s\) mit gleichem Weg.</p>\[ \frac{W_2}{W_1} = \frac{F_2}{F_1} = 1.5^2 = 2.25 \]<p>Die Leistung ist \(3.375\)-mal so gross, die Fahrzeit pro Kilometer aber um den Faktor \(1.5\) kürzer.</p>', '((6.0*kW*((120*km/h)/(80*km/h))**3)/(120*km/h))/(6.0*kW/(80*km/h))',
    werte=dict(W='(270*kJ)', F='(270*N)', s='(1000*m)', W_1='(270*kJ)', W_2='(607.5*kJ)', F_1='(270*N)', F_2='(607.5*N)')),
  t(r'Der Motor leistet höchstens \(48\;\text{kW}\). Wie schnell kann das Motorrad auf ebener Strasse höchstens fahren?', r'\(v_{\text{max}} = 160\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> \(48\;\text{kW}\) sind achtmal so viel wie \(6.0\;\text{kW}\). Gesucht ist der Faktor \(k\) für die Geschwindigkeit.</p>\[ k^3 = \frac{48\;\text{kW}}{6.0\;\text{kW}} = 8 \]\[ k = 2 \]\[ v_{\text{max}} = 2 \cdot 80\;\text{km/h} = 160\;\text{km/h} \]<p>Achtmal so viel Leistung bringt nur das doppelte Tempo.</p>', 'hoechsttempo(48*kW, 6.0*kW, 80*km/h)', werte=dict(P_max='48*kW', v_max='160*km/h', k='2')),
 ]),

 dict(id='ev2', abschnitt='E', kompetenz='4.3-6, 4.3-4', stufe='vertiefung', titel='Strom für die Berghütte', figur=f_turbine(),
  auftrag=r'Eine Berghütte bekommt ihren Strom von einer kleinen Turbine, \(85\;\text{m}\) unter einem Wasserspeicher. Die Turbine samt Leitung hat einen Wirkungsgrad von \(80\;\%\), der Generator einen von \(90\;\%\).', werte=dict(h='85*m', eta_1='0.80', eta_2='0.90', eta='0.72', rho='1000*kg/m**3'), probe=['rho'], teile=[
  t(r'Wie viele Liter Wasser pro Sekunde braucht es für eine elektrische Leistung von \(3.5\;\text{kW}\)?', r'\(5.83\;\text{l/s}\)',
    r'<p><strong>Ansatz:</strong> Zuerst rückwärts durch die Kette: Welche Leistung muss das Wasser liefern?</p>\[ \eta = 0.80 \cdot 0.90 = 0.72 \]\[ P_{\text{zu}} = \frac{P_{\text{nutz}}}{\eta} = \frac{3500\;\text{W}}{0.72} \approx 4861\;\text{W} \]<p>Jede Sekunde verlieren \(m\) Kilogramm Wasser ihre Lageenergie:</p>\[ P_{\text{zu}} = \frac{m \cdot g \cdot h}{t} \]\[ \frac{m}{t} = \frac{P_{\text{zu}}}{g \cdot h} \]\[ \frac{m}{t} = \frac{4861\;\text{W}}{9.81\;\text{m/s}^2 \cdot 85\;\text{m}} \approx 5.83\;\text{kg/s} \]<p>Ein Liter Wasser hat die Masse von einem Kilogramm, also sind das \(5.83\;\text{l/s}\).</p>',
    '3.5*kW/(0.80*0.90*(1000*kg/m**3)*g*85*m)', werte=dict(P_nutz='3.5*kW', P_zu='3.5*kW/0.72', m='3.5*kW/0.72/(g*85*m)*(1*s)', t='(1*s)'), figur_loesung=fluss(('Wasser', 100), [('Strom', 72), ('Generator', 8), ('Turbine', 20)], einheit='%')),
  t(r'Der Speicher fasst \(30\;\text{m}^3\). Wie viele Kilowattstunden Strom liefert eine Füllung?', r'\(E \approx 5.00\;\text{kWh}\)',
    r'<p><strong>Ansatz:</strong> Lageenergie des Wassers mal Wirkungsgrad.</p>\[ m = 30\;\text{m}^3 \cdot 1000\;\text{kg/m}^3 = 30\,000\;\text{kg} \]\[ E = \eta \cdot m \cdot g \cdot h \]\[ m \cdot g \cdot h \approx 25.02\;\text{MJ} \]\[ E = 0.72 \cdot 25.02\;\text{MJ} \approx 18.0\;\text{MJ} \]\[ E = \frac{18.01}{3.6}\;\text{kWh} \approx 5.00\;\text{kWh} \]<p>Bei \(3.5\;\text{kW}\) reicht das für knapp eineinhalb Stunden.</p>', '3.5*kW*(30*m**3/(3.5*kW/(0.80*0.90*(1000*kg/m**3)*g*85*m)))', werte=dict(m='30000*kg', E='(0.72)*30000*kg*g*85*m')),
 ]),

 # ── F Energiebilanz der Erde ──
 dict(id='fk1', abschnitt='F', kompetenz='4.3-5', stufe='kern', titel='Drei Energieströme', lernen='erde', figur=f_erde(),
  auftrag=r'Die Figur zeigt vereinfacht die Energieströme zwischen Sonne, Erde und Universum. Zu den Pfeilen gehören diese drei Ströme: das einfallende Sonnenlicht, das zurückgeworfene Sonnenlicht und die Wärmestrahlung der Erde.', teile=[
  w(r'Welche Zuordnung stimmt?', ERDPFEILE, ERDPFEILE[2],
    r'<p>Pfeil 1 ist das einfallende Sonnenlicht. Wolken, Luft, Eis und helle Flächen werfen einen Teil davon zurück, das ist Pfeil 2. Dieser Anteil heisst Albedo, er erwärmt die Erde nicht. Pfeil 3 ist die Wärmestrahlung (Infrarot), die jeder warme Körper abgibt. Wir sehen sie nicht.</p>', 'erdpfeile()'),
  w(r'Die Temperatur der Erde soll gleich bleiben. Welche Pfeile müssen dann zusammen so viel Energie tragen wie Pfeil 1?', ('nur Pfeil 2', 'nur Pfeil 3', 'Pfeile 2 und 3'), 'Pfeile 2 und 3',
    r'<p>Bei konstanter Temperatur muss gleich viel Energie hinaus wie herein. Hinaus geht sie auf zwei Wegen: als zurückgeworfenes Sonnenlicht und als Wärmestrahlung. Das ist die Energiebilanz der Erde.</p>', 'bilanzpfeile()'),
 ]),


 dict(id='fk2', abschnitt='F', kompetenz='4.3-5', stufe='kern', titel='Was ändert sich?', lernen='erde',
  auftrag=r'Am Anfang ist die Energiebilanz der Erde ausgeglichen. Dann ändert sich etwas. Vergleiche mit dem Anfang.', teile=[
  w(r'In die Atmosphäre gelangen mehr Treibhausgase wie Kohlendioxid. Wie viel Wärmestrahlung gelangt kurz danach ins Universum?', ('mehr', 'gleich viel', 'weniger'), 'weniger',
    r'<p>Die Atmosphäre nimmt mehr Wärmestrahlung auf und schickt einen Teil davon zur Oberfläche zurück. Die Erde gibt weniger ab, als sie aufnimmt.</p>', "wieviel(klima_ab(klima(0.78), 0.80), klima_ab(klima(0.78), 0.78))"),
  w(r'Was geschieht darum mit der Temperatur der Erdoberfläche?', ('sie steigt', 'sie bleibt gleich', 'sie sinkt'), 'sie steigt', r'<p>Es kommt mehr Energie herein als hinaus. Der Überschuss erwärmt Meere, Land und Luft.</p>', "'sie steigt' if klima(0.80) > klima(0.78) else 'sie sinkt'"),
  w(r'Die Bilanz ist wieder ausgeglichen, die Treibhausgase sind noch da. Wie viel Wärmestrahlung gelangt jetzt ins Universum? Das aufgenommene Sonnenlicht hat sich nicht geändert.', ('mehr', 'gleich viel', 'weniger'), 'gleich viel',
    r'<p>Ausgeglichen heisst: Es geht gleich viel hinaus, wie an Sonnenlicht aufgenommen wird, und das ist unverändert. Neu ist nur, dass die Oberfläche dafür wärmer sein muss.</p>', "wieviel(klima_ab(klima(0.80), 0.80), klima_ab(klima(0.78), 0.78))"),
  w(r'Helles Meereis schmilzt, darunter kommt dunkles Wasser zum Vorschein. Wie viel Sonnenlicht nimmt die Erde auf?', ('mehr', 'gleich viel', 'weniger'), 'mehr',
    r'<p>Wasser wirft weniger Licht zurück als Eis, die Albedo der Erde wird kleiner. Das verstärkt die Erwärmung, und noch mehr Eis schmilzt.</p>', 'wieviel(340*(1 - 0.29), 340*(1 - 0.30))'),
 ]),

 dict(id='fk3', abschnitt='F', kompetenz='4.3-5', stufe='kern', titel='Aussagen zur Erwärmung', lernen='erde',
  auftrag=r'Richtig oder falsch? Bei c) begründest du kurz.', teile=[
  w(r'«Den Treibhauseffekt gibt es erst, seit die Menschen Kohle, Öl und Gas verbrennen.»', RF, 'Falsch', r'<p>Wasserdampf und Kohlendioxid waren schon vorher in der Atmosphäre. Ohne diesen natürlichen Treibhauseffekt wäre die Erde viel kälter. Der Mensch verstärkt ihn.</p>', 'urteil(klima(0.78) <= klima(0))'),
  w(r'«Treibhausgase lassen Sonnenlicht weitgehend durch, nehmen aber einen Teil der Wärmestrahlung der Erde auf.»', RF, 'Richtig', r'<p>Genau darum behindern sie vor allem den Weg hinaus und nicht den Weg herein.</p>', "urteil(strom_erde('sichtbar', 'zur Erde') != strom_erde('infrarot', 'ins Universum') and klima_ab(288, 0.78) < klima_ab(288, 0))"),
  t(r'Angenommen, die Menge der Treibhausgase bleibt von jetzt an auf dem heutigen Wert. Warum steigt die Temperatur trotzdem nicht endlos weiter?', r'Eine wärmere Erde strahlt mehr ab. Die Temperatur steigt nur, bis die Abstrahlung wieder gleich gross ist wie das aufgenommene Sonnenlicht.',
    r'<p>Solange mehr Energie hereinkommt als hinausgeht, steigt die Temperatur. Mit der Temperatur wächst aber auch die Wärmestrahlung der Oberfläche. Irgendwann ist die Bilanz wieder ausgeglichen, bei einer höheren Temperatur als vorher. Weil vor allem die Meere sehr viel Energie aufnehmen, dauert das lange.</p>', 'klima_ab(289, 0.80) > klima_ab(288, 0.80) and klima(0.80) > klima(0.78) and abs(klima_ab(klima(0.80), 0.80) - 238) < 0.5'),
 ]),

 # ── Anwendungsaufgaben ──
 dict(id='w1', abschnitt='', kompetenz='4.3-6, 4.3-2', stufe='anwendung', niveau='einfach', titel='Lieferdienst mit dem Lastenvelo',
  auftrag=r'Ein elektrisches Lastenvelo fährt Pakete aus. Auf ebener Strasse beträgt der Fahrwiderstand \(28\;\text{N}\). Der Antrieb macht aus \(80\;\%\) der elektrischen Energie mechanische Arbeit, der Akku speichert \(0.50\;\text{kWh}\). Die Fahrerin tritt nicht mit.', werte=dict(F_R='28*N', eta='0.80', E_1='(35*kJ)', E_Akku='0.50*kWh'), teile=[
  t(r'Wie viel elektrische Energie braucht das Velo pro Kilometer? Gib sie in Wattstunden an.', r'\(E_1 \approx 9.72\;\text{Wh}\)', r'<p><strong>Ansatz:</strong> Arbeit gegen den Fahrwiderstand, geteilt durch den Wirkungsgrad.</p>\[ W = F_R \cdot s \]\[ W = 28\;\text{N} \cdot 1000\;\text{m} = 28\;\text{kJ} \]\[ E_1 = \frac{W}{\eta} = \frac{28\;\text{kJ}}{0.80} = 35\;\text{kJ} \]<p>Mit \(1\;\text{Wh} = 3600\;\text{J}\):</p>\[ E_1 = \frac{35\,000}{3600}\;\text{Wh} \approx 9.72\;\text{Wh} \]', '28*N*KILOMETER/0.80', werte=dict(W='28*kJ', s='1000*m')),
  t(r'Wie weit kommt es mit einem vollen Akku auf ebener Strasse?', r'\(s_{\text{max}} \approx 51.4\;\text{km}\)', r'<p><strong>Ansatz:</strong> Energie des Akkus durch Energie pro Kilometer.</p>\[ s_{\text{max}} = \frac{500\;\text{Wh}}{9.722\;\text{Wh/km}} \]\[ s_{\text{max}} \approx 51.4\;\text{km} \]', '0.80*0.50*kWh/(28*N)', werte=dict(s_max='0.8*0.5*kWh/(28*N)')),
  t(r'Ein Kunde wohnt \(60\;\text{m}\) höher. Velo, Fahrerin und Pakete haben zusammen \(160\;\text{kg}\). Wie viele Wattstunden aus dem Akku braucht allein der Höhengewinn?', r'\(E_2 \approx 32.7\;\text{Wh}\)',
    r'<p><strong>Ansatz:</strong> Hubarbeit durch Wirkungsgrad.</p>\[ E_2 = \frac{m \cdot g \cdot h}{\eta} \]\[ E_2 = \frac{160\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 60\;\text{m}}{0.80} \]\[ E_2 = 117\,720\;\text{J} \approx 32.7\;\text{Wh} \]<p>Das entspricht gut \(3\;\text{km}\) Fahrt in der Ebene.</p>', '160*kg*g*60*m/0.80', werte=dict(m='160*kg', h='60*m', E_2='160*kg*g*60*m/0.8')),
 ]),

 dict(id='w2', abschnitt='', kompetenz='4.3-3, 4.3-4', stufe='anwendung', niveau='einfach', titel='Seilrutsche auf dem Spielplatz', figur=f_seilrutsche(),
  auftrag=r'Ein Kind (\(32\;\text{kg}\)) startet auf einer Seilrutsche aus der Ruhe. Bis zur tiefsten Stelle verliert es \(3.2\;\text{m}\) Höhe.', werte=dict(m='32*kg', h='3.2*m'), teile=[
  t(r'Wie schnell wäre es dort ohne Reibung und Luftwiderstand?', r'\(v_0 \approx 7.92\;\text{m/s}\)', r'<p><strong>Ansatz:</strong> Lageenergie wird zu Bewegungsenergie.</p>\[ m \cdot g \cdot h = \frac{1}{2} \cdot m \cdot v_0^2 \]\[ v_0 = \sqrt{2 \cdot g \cdot h} \]\[ v_0 = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 3.2\;\text{m}} \]\[ v_0 \approx 7.92\;\text{m/s} \]', 'fall(3.2*m)', werte=dict(v_0='(2*g*3.2*m)**0.5')),
  t(r'Gemessen werden \(6.0\;\text{m/s}\). Welcher Anteil der Lageenergie ist zu Wärme geworden?', r'\(42.7\;\%\)',
    r'<p><strong>Ansatz:</strong> Vergleich der Bewegungsenergie mit der umgewandelten Lageenergie.</p>\[ E_{\text{pot}} = m \cdot g \cdot h \approx 1005\;\text{J} \]\[ E_{\text{kin}} = \frac{1}{2} \cdot 32\;\text{kg} \cdot (6.0\;\text{m/s})^2 = 576\;\text{J} \]\[ \frac{E_{\text{kin}}}{E_{\text{pot}}} = \frac{576\;\text{J}}{1004.5\;\text{J}} \approx 0.573 \]\[ 1 - 0.573 = 0.427 = 42.7\;\% \]<p>Das Tempo ist nur rund ein Viertel kleiner, die Energie aber mehr als \(40\;\%\).</p>',
    '1 - (6.0*m/s)**2/(fall(3.2*m)*fall(3.2*m))', werte=dict(E_pot='(32*kg)*g*3.2*m', E_kin='(576*J)'), figur_loesung=balken([('oben', [('pot', 1004.5)]), ('unten', [('kin', 576), ('R', 428.5)])], hoehe=110)),
 ]),

 dict(id='w3', abschnitt='', kompetenz='4.3-3, 4.3-2', stufe='anwendung', niveau='mittel', titel='Pfahl für eine Brücke', figur=f_ramme(),
  auftrag=r'Eine Ramme hebt einen Körper (\(600\;\text{kg}\)) und lässt ihn aus \(1.8\;\text{m}\) Höhe auf einen Pfahl fallen. Der Pfahl dringt dabei \(4.0\;\text{cm}\) tiefer in den Boden. Nimm an, dass der Körper auf dem Pfahl bleibt und dass Reibung am Gerüst, Luftwiderstand sowie Energieverluste beim Aufprall vernachlässigbar sind.', werte=dict(m='600*kg', h='1.8*m', s='0.040*m'), teile=[
  t(r'Mit welcher Geschwindigkeit trifft der Körper auf den Pfahl?', r'\(v \approx 5.94\;\text{m/s}\)', r'<p><strong>Ansatz:</strong> Lageenergie wird zu Bewegungsenergie.</p>\[ m \cdot g \cdot h = \frac{1}{2} \cdot m \cdot v^2 \]\[ v = \sqrt{2 \cdot g \cdot h} \]\[ v = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 1.8\;\text{m}} \]\[ v \approx 5.94\;\text{m/s} \]', 'fall(1.8*m)', werte=dict(v='(2*g*1.8*m)**0.5')),
  t(r'Mit welcher mittleren Kraft bremst der Boden Pfahl und Körper? Die Masse des Pfahls ist vernachlässigbar.', r'\(F \approx 271\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Bilanz vom Start bis zum Stillstand. Der Körper verliert insgesamt die Höhe \(h + s\), die ganze Energie wird zu Arbeit am Boden. \(4.0\;\text{cm} = 0.040\;\text{m}\).</p>\[ m \cdot g \cdot (h + s) = F \cdot s \]\[ F = \frac{m \cdot g \cdot (h + s)}{s} \]\[ F = \frac{600\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 1.84\;\text{m}}{0.040\;\text{m}} \]\[ F \approx 271\;\text{kN} \]<p>Das ist \(46\)-mal so viel wie die Gewichtskraft. Kurzer Bremsweg heisst grosse Kraft.</p>',
    '600*kg*(fall(1.8*m)**2/(2*4.0*cm) + g)', werte=dict(F='600*kg*g*1.84*m/(0.04*m)')),
  t(r'Der Boden wird fester. Beim nächsten Schlag, wieder aus \(1.8\;\text{m}\) Höhe über dem Pfahl, dringt der Pfahl nur noch \(2.5\;\text{cm}\) ein. Wie gross ist die mittlere Kraft jetzt?', r'\(F_2 \approx 430\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Dieselbe Bilanz mit \(s_2 = 0.025\;\text{m}\).</p>\[ F_2 = \frac{m \cdot g \cdot (h + s_2)}{s_2} \]\[ F_2 = \frac{600\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 1.825\;\text{m}}{0.025\;\text{m}} \]\[ F_2 \approx 430\;\text{kN} \]', '600*kg*(fall(1.8*m)**2/(2*2.5*cm) + g)', werte=dict(s_2='0.025*m', F_2='600*kg*g*1.825*m/(0.025*m)')),
 ]),

 dict(id='w4', abschnitt='', kompetenz='4.3-6, 4.3-3', stufe='anwendung', niveau='mittel', titel='S-Bahn von Halt zu Halt', figur=f_sbahn(),
  auftrag=r'Ein S-Bahn-Zug (\(150\;\text{t}\)) fährt an jeder Haltestelle auf \(90\;\text{km/h}\) an. Der Antrieb hat einen Wirkungsgrad von \(85\;\%\). Beim Bremsen gibt der Zug \(60\;\%\) seiner Bewegungsenergie als Strom an die Fahrleitung zurück. Der Fahrwiderstand ist vernachlässigbar, die Strecke eben.', werte=dict(m='150*t', v='90*km/h', E_kin='46.875*MJ', E_zu='46.875*MJ/0.85', eta='0.85'), probe=['E_kin'], teile=[
  t(r'Wie viel elektrische Energie braucht das Anfahren? Gib sie in Kilowattstunden an.', r'\(E_{\text{zu}} \approx 15.3\;\text{kWh}\)', r'<p><strong>Ansatz:</strong> Bewegungsenergie durch Wirkungsgrad.</p>\[ v = \frac{90}{3.6}\;\text{m/s} = 25\;\text{m/s} \]\[ E_{\text{kin}} = \frac{1}{2} \cdot 150\,000\;\text{kg} \cdot (25\;\text{m/s})^2 \]\[ E_{\text{kin}} \approx 46.9\;\text{MJ} \]\[ E_{\text{zu}} = \frac{E_{\text{kin}}}{\eta} \]\[ E_{\text{zu}} = \frac{46.875\;\text{MJ}}{0.85} \approx 55.1\;\text{MJ} \]\[ E_{\text{zu}} = \frac{55.15}{3.6}\;\text{kWh} \approx 15.3\;\text{kWh} \]', '150*t*(90*km/h)*(90*km/h)/2/0.85'),
  t(r'Wie viele Kilowattstunden kommen beim Bremsen zurück?', r'\(E_{\text{r}} \approx 7.81\;\text{kWh}\)', r'<p><strong>Ansatz:</strong> \(60\;\%\) der Bewegungsenergie.</p>\[ E_{\text{r}} = 0.60 \cdot E_{\text{kin}} \]\[ E_{\text{r}} = 0.60 \cdot 46.875\;\text{MJ} \approx 28.1\;\text{MJ} \]\[ E_{\text{r}} = \frac{28.125}{3.6}\;\text{kWh} \approx 7.81\;\text{kWh} \]', '0.60*150*t*(90*km/h)*(90*km/h)/2', werte=dict(E_r='28.125*MJ')),
  t(r'Welcher Anteil der Energie fürs Anfahren kommt zurück?', r'\(51\;\%\)', r'<p><strong>Ansatz:</strong> Zurückgegebene durch zugeführte Energie.</p>\[ \frac{E_{\text{r}}}{E_{\text{zu}}} = \frac{7.8125\;\text{kWh}}{15.32\;\text{kWh}} \approx 0.51 = 51\;\% \]<p>Kürzer: \(0.85 \cdot 0.60 = 0.51\). Anfahren und Bremsen bilden eine Wirkungsgradkette.</p>', '1 - 0.15 - 0.85*0.40', werte=dict(E_r='(28.125*MJ)')),
 ]),

 dict(id='w5', abschnitt='', kompetenz='4.3-6', stufe='anwendung', niveau='mittel', titel='Rolltreppe im Bahnhof', figur=f_rolltreppe(),
  auftrag=r'Eine Rolltreppe bringt in jeder Minute \(45\) Personen (im Mittel \(72\;\text{kg}\)) \(5.4\;\text{m}\) hinauf. Ihr Motor nimmt dabei \(4.9\;\text{kW}\) auf. Die Personen stehen still auf den Stufen.', werte=dict(m='(3240*kg)', h='5.4*m', t='(60*s)'), teile=[
  t(r'Welchen Wirkungsgrad hat die Rolltreppe?', r'\(\eta \approx 58.4\;\%\)', r'<p><strong>Ansatz:</strong> Nutzen ist die Hubarbeit an den Personen, für eine Minute gerechnet.</p>\[ m = 45 \cdot 72\;\text{kg} = 3240\;\text{kg} \]\[ P_{\text{nutz}} = \frac{m \cdot g \cdot h}{t} \]\[ P_{\text{nutz}} = \frac{3240\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 5.4\;\text{m}}{60\;\text{s}} \]\[ P_{\text{nutz}} \approx 2861\;\text{W} \]\[ \eta = \frac{P_{\text{nutz}}}{P_{\text{zu}}} = \frac{2861\;\text{W}}{4900\;\text{W}} \approx 0.584 = 58.4\;\% \]',
    '45*72*kg*g*5.4*m/(4.9*kW*minute)', werte=dict(P_nutz='3240*kg*g*5.4*m/(60*s)', P_zu='4.9*kW', eta='3240*kg*g*5.4*m/(60*s)/(4.9*kW)'), figur_loesung=fluss(('elektrisch', 4900), [('Personen heben', 2861), ('Verluste', 2039)], einheit='W')),
  t(r'Ohne Personen braucht der Motor \(1.2\;\text{kW}\). Die Treppe ist \(18\;\text{h}\) am Tag eingeschaltet, während \(8.0\;\text{h}\) davon ist sie leer. Wie viele Kilowattstunden pro Tag lassen sich sparen, wenn sie dann stillsteht?', r'\(E = 9.6\;\text{kWh}\)',
    r'<p><strong>Ansatz:</strong> Leistung mal Zeit, aber nur für die leeren Stunden.</p>\[ E = P \cdot t_{\text{leer}} \]\[ E = 1.2\;\text{kW} \cdot 8.0\;\text{h} = 9.6\;\text{kWh} \]<p>Darum laufen viele Rolltreppen erst an, wenn jemand kommt.</p>', '1.2*kW*18*h - 1.2*kW*(18*h - 8.0*h)', werte=dict(P='1.2*kW', t_leer='8*h', E='9.6*kWh')),
 ]),

 dict(id='w6', abschnitt='', kompetenz='4.3-4, 4.3-6', stufe='anwendung', niveau='anspruchsvoll', titel='Start mit Katapult', figur=f_katapult(),
  auftrag=r'Ein Achterbahnzug (\(8.5\;\text{t}\)) wird auf \(50\;\text{m}\) waagrechter Strecke aus der Ruhe auf \(25\;\text{m/s}\) beschleunigt. Dabei werden \(0.30\;\text{MJ}\) zu Wärme.', werte=dict(m='8.5*t', s='50*m', v='25*m/s', E_kin='(2656250*J)', W_Motor='(2956250*J)'), teile=[
  t(r'Mit welcher mittleren Kraft schiebt der Antrieb den Zug?', r'\(F \approx 59.1\;\text{kN}\)', r'<p><strong>Ansatz:</strong> Die Arbeit des Antriebs wird zu Bewegungsenergie und Wärme.</p>\[ F \cdot s = E_{\text{kin}} + W_R \]\[ E_{\text{kin}} = \frac{1}{2} \cdot 8500\;\text{kg} \cdot (25\;\text{m/s})^2 \]\[ E_{\text{kin}} = 2.65625\;\text{MJ} \]\[ F = \frac{2.65625\;\text{MJ} + 0.30\;\text{MJ}}{50\;\text{m}} \]\[ F = 59\,125\;\text{N} \approx 59.1\;\text{kN} \]', '8.5*t*(25*m/s)**2/(2*50*m) + 0.30*MJ/(50*m)', werte=dict(F='(59125*N)', W_R='0.30*MJ')),
  t(r'Nimm an, dass diese Kraft konstant ist. Welche Leistung hat der Antrieb am Ende der Strecke?', r'\(P \approx 1.48\;\text{MW}\)', r'<p><strong>Ansatz:</strong> Die momentane Leistung ist Kraft mal momentane Geschwindigkeit.</p>\[ P = F \cdot v \]\[ P = 59\,125\;\text{N} \cdot 25\;\text{m/s} \]\[ P \approx 1.48\;\text{MW} \]<p>Bei konstanter Kraft wächst das Tempo gleichmässig von null an, darum ist die mittlere Leistung nur halb so gross.</p>',
    '2*(8.5*t*(25*m/s)**2/2 + 0.30*MJ)/(2*50*m/(25*m/s))', werte=dict(F='(59125*N)', P='(1478125*W)')),
  t(r'Danach rollt der Zug ohne Antrieb \(120\;\text{m}\) weit auf eine \(26\;\text{m}\) hohe Kuppe. Der Fahrwiderstand beträgt \(3.5\;\text{kN}\). Wie schnell ist er oben?', r'\(v_2 \approx 4.01\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Die Bewegungsenergie wird zu Lageenergie und Reibungsarbeit, der Rest bleibt Bewegungsenergie.</p>\[ E_{\text{kin,2}} = E_{\text{kin}} - m \cdot g \cdot h - F_R \cdot s_2 \]\[ m \cdot g \cdot h = 8500\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 26\;\text{m} \]\[ m \cdot g \cdot h = 2\,168\,010\;\text{J} \]\[ F_R \cdot s_2 = 3500\;\text{N} \cdot 120\;\text{m} = 420\,000\;\text{J} \]\[ E_{\text{kin,2}} = 68\,240\;\text{J} \]\[ v_2 = \sqrt{\frac{2 \cdot 68\,240\;\text{J}}{8500\;\text{kg}}} \approx 4.01\;\text{m/s} \]'
    r'<p>Das ist knapp. Ist der Fahrwiderstand nur etwas grösser, rollt der Zug zurück. Darum muss eine solche Anlage auch einen zurückrollenden Zug sicher bremsen können.</p>',
    '((25*m/s)**2 - 2*g*26*m - 2*3.5*kN*120*m/(8.5*t))**0.5', werte=dict(h='26*m', F_R='3.5*kN', s_2='120*m', E_kin2='(68240*J)', v_2='(2*68240*J/(8500*kg))**0.5'),
    figur_loesung=balken([('nach dem Start', [('kin', 2.65625e6)]), ('auf der Kuppe', [('pot', 2.16801e6), ('kin', 0.06824e6), ('R', 0.42e6)])], hoehe=180)),
 ]),

 dict(id='w7', abschnitt='', kompetenz='4.3-6, 4.3-4', stufe='anwendung', niveau='anspruchsvoll', titel='Mit dem Elektroauto über den Pass', figur=f_pass(),
  auftrag=r'Ein Elektroauto (\(2.0\;\text{t}\)) fährt mit konstanter Geschwindigkeit \(12\;\text{km}\) weit auf einen Pass, der \(900\;\text{m}\) höher liegt, und danach \(12\;\text{km}\) weit gleich tief hinunter. Der Fahrwiderstand beträgt überall \(500\;\text{N}\). Beim Antreiben hat das Auto einen Wirkungsgrad von \(88\;\%\). Beim Hinunterfahren bremst der Motor, dabei gelangen \(70\;\%\) der gebremsten Energie zurück in den Akku.',
  werte=dict(m='2.0*t', h='900*m', s='12*km', F_R='500*N', eta='0.88', E_pot='(2000*kg)*g*900*m', W_R='(6*MJ)', E_1='((2000*kg)*g*900*m + 6*MJ)/0.88', E_2='0.70*((2000*kg)*g*900*m - 6*MJ)'), teile=[
  t(r'Wie viele Kilowattstunden braucht die Fahrt hinauf?', r'\(E_1 \approx 7.47\;\text{kWh}\)', r'<p><strong>Ansatz:</strong> Der Motor muss Lageenergie und Reibungsarbeit liefern.</p>\[ E_{\text{pot}} = 2000\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 900\;\text{m} \]\[ E_{\text{pot}} \approx 17.66\;\text{MJ} \]\[ W_R = 500\;\text{N} \cdot 12\,000\;\text{m} = 6.0\;\text{MJ} \]\[ E_1 = \frac{E_{\text{pot}} + W_R}{\eta} \]\[ E_1 = \frac{17.658\;\text{MJ} + 6.0\;\text{MJ}}{0.88} \approx 26.9\;\text{MJ} \]\[ E_1 = \frac{26.88}{3.6}\;\text{kWh} \approx 7.47\;\text{kWh} \]', '(2.0*t*g*(900*m)/(12*km) + 500*N)*12*km/0.88'),
  t(r'Wie viele Kilowattstunden kommen bei der Fahrt hinunter in den Akku zurück?', r'\(E_2 \approx 2.27\;\text{kWh}\)', r'<p><strong>Ansatz:</strong> Einen Teil der Lageenergie braucht der Fahrwiderstand, nur der Rest wird mit dem Motor gebremst.</p>\[ E_{\text{Brems}} = E_{\text{pot}} - W_R \]\[ E_{\text{Brems}} = 17.658\;\text{MJ} - 6.0\;\text{MJ} = 11.658\;\text{MJ} \]\[ E_2 = 0.70 \cdot 11.658\;\text{MJ} \approx 8.16\;\text{MJ} \]\[ E_2 = \frac{8.161}{3.6}\;\text{kWh} \approx 2.27\;\text{kWh} \]',
    '(2.0*t*g*(900*m)/(12*km) - 500*N)*12*km*0.70', werte=dict(E_Brems='(2000*kg)*g*900*m - 6*MJ'), figur_loesung=balken([('Passhöhe', [('pot', 17.658e6)]), ('unten', [('Brems', 11.658e6), ('R', 6e6)])], 'MJ', 120)),
  t(r'Wie viele Prozent mehr Energie als \(24\;\text{km}\) in der Ebene braucht die ganze Fahrt?', r'rund \(37\;\%\) mehr', r'<p><strong>Ansatz:</strong> Vergleich mit der ebenen Strecke, auf der nur der Fahrwiderstand zählt.</p>\[ E_{\text{eben}} = \frac{500\;\text{N} \cdot 24\,000\;\text{m}}{0.88} \approx 13.6\;\text{MJ} \]\[ E_{\text{eben}} = \frac{13.64}{3.6}\;\text{kWh} \approx 3.79\;\text{kWh} \]\[ E_1 - E_2 \approx 5.20\;\text{kWh} \]\[ \frac{E_1 - E_2}{E_{\text{eben}}} \approx 1.37 \]'
    r'<p>Ohne die Verluste in Motor und Akku gäbe es gar keinen Unterschied: Am Schluss ist das Auto gleich hoch wie am Anfang.</p>', '((2.0*t*g*(900*m)/(12*km) + 500*N)*12*km/0.88 - (2.0*t*g*(900*m)/(12*km) - 500*N)*12*km*0.70)/(500*N*24*km/0.88) - 1', werte=dict(E_eben='12*MJ/0.88')),
 ]),

 # ── Zusatzaufgaben ──
 dict(id='z1', abschnitt='', kompetenz='4.3-4', stufe='zusatz', titel='Reibung messen ohne Kraftmesser', figur=f_messen(),
  auftrag=r'Ein Klotz gleitet aus der Ruhe eine schiefe Ebene hinunter und auf dem waagrechten Boden weiter, bis er stillsteht. Gemessen werden der Höhenunterschied \(h = 0.42\;\text{m}\) und der waagrechte Abstand \(d = 1.20\;\text{m}\) zwischen Start und Stillstand. Auf Ebene und Boden gilt dieselbe Gleitreibungszahl. Der Übergang ist rund und kostet keine Energie.', werte=dict(h='0.42*m', d='1.20*m', mu_G='(0.35)', m='(2*kg)', alpha='(40*grad)', a='(0.5*m)', s='(0.5*m)/cos(40*grad)', W_1='0.35*(2*kg)*g*0.5*m', W_2='0.35*(2*kg)*g*0.7*m'), teile=[
  t(r'Zeige, dass sich die Gleitreibungszahl nur aus \(h\) und \(d\) ergibt, und berechne sie.', r'\(\mu_{\text{G}} = \frac{h}{d} = 0.35\)',
    r'<p><strong>Ansatz:</strong> Die Lageenergie wird ganz zu Reibungsarbeit, zuerst auf der Ebene (\(W_1\)), dann auf dem Boden (\(W_2\)). Der Weg auf der Ebene ist \(s\), ihr Winkel \(\alpha\). In waagrechter Richtung kommt der Klotz auf der Ebene um \(a\) voran.</p>\[ m \cdot g \cdot h = W_1 + W_2 \]\[ W_1 = \mu_{\text{G}} \cdot m \cdot g \cdot \cos\alpha \cdot s \]<p>Nun ist \(s \cdot \cos\alpha = a\), also</p>\[ W_1 = \mu_{\text{G}} \cdot m \cdot g \cdot a \]\[ W_2 = \mu_{\text{G}} \cdot m \cdot g \cdot (d - a) \]\[ m \cdot g \cdot h = \mu_{\text{G}} \cdot m \cdot g \cdot d \]\[ \mu_{\text{G}} = \frac{h}{d} = \frac{0.42\;\text{m}}{1.20\;\text{m}} = 0.35 \]<p>Winkel, Masse und Fallbeschleunigung fallen weg.</p>',
    'hangreibung(0.42*m, 1.20*m)'),
  t(r'Die Ebene wird steiler gestellt. Der Klotz startet wieder \(0.42\;\text{m}\) höher als der Boden. Wie ändern sich der Abstand \(d\) und das Tempo am Fuss der Ebene?', r'\(d\) bleibt gleich, das Tempo am Fuss wird grösser.',
    r'<p>\(d\) hängt nur von \(h\) und der Reibungszahl ab:</p>\[ d = \frac{h}{\mu_{\text{G}}} \]<p>Auf der steileren Ebene ist der waagrechte Weg \(a\) kleiner, also ist auch die Reibungsarbeit bis zum Fuss kleiner. Der Klotz kommt schneller unten an und rutscht dafür auf dem Boden weiter.</p>', 'abs(hangweg(0.42, 0.35, 35)[0] - hangweg(0.42, 0.35, 55)[0]) < 1e-3 and hangweg(0.42, 0.35, 55)[1] > hangweg(0.42, 0.35, 35)[1]'),
 ]),

 dict(id='z2', abschnitt='', kompetenz='4.3-3', stufe='zusatz', titel='Abgesetzt oder losgelassen', figur=f_federteller(),
  auftrag=r'Setzt man eine Kiste (\(5.0\;\text{kg}\)) langsam auf eine Feder, ruht sie bei einer Stauchung von \(4.0\;\text{cm}\). Jetzt hängt die Kiste an einem Faden und berührt die entspannte Feder gerade. Der Faden wird durchgeschnitten. Verluste und die Masse der Feder sind vernachlässigbar.', werte=dict(m='5.0*kg', s_0='4.0*cm', D='5.0*kg*g/(4.0*cm)', s='(8.0*cm)'), teile=[
  t(r'Wie weit wird die Feder höchstens zusammengedrückt?', r'\(s = 8.0\;\text{cm}\)', r'<p><strong>Ansatz:</strong> Aus der Ruhelage folgt die Federkonstante, aus der Energiebilanz die grösste Stauchung.</p>\[ D \cdot s_0 = m \cdot g \]\[ D = \frac{m \cdot g}{s_0} \]<p>Nullniveau am tiefsten Punkt:</p>\[ m \cdot g \cdot s = \frac{1}{2} \cdot D \cdot s^2 \]\[ s = \frac{2 \cdot m \cdot g}{D} = 2 \cdot s_0 \]\[ s = 2 \cdot 4.0\;\text{cm} = 8.0\;\text{cm} \]<p>Masse und Federkonstante braucht es für dieses Ergebnis nicht.</p>', 'seilsturz(5.0*kg, 5.0*kg*g/(4.0*cm), 0*m)'),
  t(r'Wie gross ist die grösste Federkraft?', r'\(F \approx 98.1\;\text{N}\)', r'<p><strong>Ansatz:</strong> Federgesetz bei der grössten Stauchung.</p>\[ F = D \cdot s = \frac{m \cdot g}{s_0} \cdot 2 \cdot s_0 = 2 \cdot m \cdot g \]\[ F = 2 \cdot 5.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 98.1\;\text{N} \]<p>Eine plötzlich aufgebrachte Last beansprucht die Feder doppelt so stark wie eine langsam abgesetzte, auch ohne Fallhöhe.</p>', "seilsturz(5.0*kg, 5.0*kg*g/(4.0*cm), 0*m, was='kraft')", werte=dict(F='2*5.0*kg*g')),
 ]),

 dict(id='z3', abschnitt='', kompetenz='4.3-3, 4.3-6', stufe='zusatz', titel='Von null auf hundert',
  auftrag=r'Ein Auto beschleunigt auf ebener Strasse mit konstanter Motorleistung zuerst von \(0\) auf \(50\;\text{km/h}\), dann von \(50\;\text{km/h}\) auf \(100\;\text{km/h}\). Fahrwiderstände sind vernachlässigbar.', werte=dict(m='(1400*kg)', v='50*km/h', W_1='700*kg*(50*km/h)**2', W_2='2100*kg*(50*km/h)**2', P='700*kg*(50*km/h)**2/(4*s)'), teile=[
  t(r'Wievielmal so viel Energie braucht der zweite Abschnitt wie der erste?', r'\(3\)-mal so viel', r'<p><strong>Ansatz:</strong> Zunahme der Bewegungsenergie, mit \(v = 50\;\text{km/h}\).</p>\[ W_1 = \frac{1}{2} \cdot m \cdot v^2 \]\[ W_2 = \frac{1}{2} \cdot m \cdot (2 \cdot v)^2 - \frac{1}{2} \cdot m \cdot v^2 \]\[ W_2 = 3 \cdot \frac{1}{2} \cdot m \cdot v^2 = 3 \cdot W_1 \]<p>Die Geschwindigkeit nimmt beide Male um \(50\;\text{km/h}\) zu, die Energie nicht gleich viel.</p>',
    '((100*km/h)**2 - (50*km/h)**2)/(50*km/h)**2', genau=True),
  t(r'Der erste Abschnitt dauert \(4.0\;\text{s}\). Wie lange dauert der zweite?', r'\(t_2 = 12\;\text{s}\)', r'<p><strong>Ansatz:</strong> Bei konstanter Leistung ist die Zeit proportional zur Energie.</p>\[ t = \frac{W}{P} \]\[ t_2 = 3 \cdot t_1 = 3 \cdot 4.0\;\text{s} = 12\;\text{s} \]<p>Bei konstanter Leistung wird die Antriebskraft mit wachsendem Tempo kleiner (\(F = \frac{P}{v}\)), darum wird die Beschleunigung immer schwächer.</p>', 'leistungsfahrt(50*km/h, 100*km/h, 4.0*s)', werte=dict(t='(4*s)', W='700*kg*(50*km/h)**2', t_1='4.0*s', t_2='12*s', F='700*kg*(50*km/h)**2/(4*s)/(50*km/h)')),
 ]),

 dict(id='z4', abschnitt='', kompetenz='4.3-3', stufe='zusatz', titel='Weiche und harte Feder', figur=f_zweifedern(),
  auftrag=r'Eine weiche Feder (\(D_1 = 200\;\text{N/m}\)) und eine harte (\(D_2 = 400\;\text{N/m}\)) werden auf zwei Arten gespannt. In beiden Fällen sind sie zuerst entspannt.', werte=dict(D_1='200*N/m', D_2='400*N/m'), teile=[
  t(r'Fall 1: Die Federn hängen hintereinander, am Ende ziehst du mit \(60\;\text{N}\). Wie viel Energie steckt in jeder?', r'\(E_1 = 9.0\;\text{J}\), \(E_2 = 4.5\;\text{J}\)', r'<p><strong>Ansatz:</strong> Hintereinander wirkt in beiden Federn dieselbe Kraft. Mit \(s = \frac{F}{D}\) wird aus der Spannenergie</p>\[ E = \frac{1}{2} \cdot D \cdot s^2 = \frac{F^2}{2 \cdot D} \]\[ E_1 = \frac{(60\;\text{N})^2}{2 \cdot 200\;\text{N/m}} = 9.0\;\text{J} \]\[ E_2 = \frac{(60\;\text{N})^2}{2 \cdot 400\;\text{N/m}} = 4.5\;\text{J} \]<p>Bei gleicher Kraft speichert die weiche Feder mehr, weil sie sich weiter dehnt.</p>',
    '(federarbeit(200*N/m, 0*m, 60*N/(200*N/m)), federarbeit(400*N/m, 0*m, 60*N/(400*N/m)))', werte=dict(F='60*N', D='(200*N)/m', s='(30*cm)', E='(9*J)', E_1='(9*J)', E_2='(4.5*J)')),
  t(r'Fall 2: Die Federn sind nebeneinander, beide werden \(10\;\text{cm}\) gedehnt. Wie viel Energie steckt in jeder?', r'\(E_1 = 1.0\;\text{J}\), \(E_2 = 2.0\;\text{J}\)', r'<p><strong>Ansatz:</strong> Nebeneinander haben beide dieselbe Dehnung \(s = 0.10\;\text{m}\).</p>\[ E_1 = \frac{1}{2} \cdot D_1 \cdot s^2 \]\[ E_1 = \frac{1}{2} \cdot 200\;\text{N/m} \cdot (0.10\;\text{m})^2 = 1.0\;\text{J} \]\[ E_2 = \frac{1}{2} \cdot 400\;\text{N/m} \cdot (0.10\;\text{m})^2 = 2.0\;\text{J} \]<p>Jetzt speichert die harte Feder mehr. Ob eine weiche oder eine harte Feder «mehr Energie speichert», hängt also davon ab, was gleich gehalten wird: Kraft oder Dehnung.</p>',
    '(federarbeit(200*N/m, 0*cm, 10*cm), federarbeit(400*N/m, 0*cm, 10*cm))', werte=dict(s='0.10*m', E_1='(1*J)', E_2='(2*J)')),
 ]),
]
