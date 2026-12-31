r"""Lernpfad 4.1 Kinematik: nur die Aufgaben. Darstellung: scripts/build-lernpfade.py, Figuren: scripts/lernpfad_figuren.py und
scripts/lernpfad_bild.py, Nachrechnung: scripts/verify_lernpfade.py. Felder je Aufgabe und Teil: Kopf von lernpfad_p4_2.py.

Massstab für das Niveau sind der RLP-BM (4.1-1 bis 4.1-4) und die Berufsmaturitätsprüfungen. 4.1-1 ist beschreibend: antippen,
zuordnen, kurz begründen.
Eigene Aufgaben: Nichts aus Lehrbüchern oder Sammlungen übernehmen (öffentliches Repo) und keine Zahlen aus Themenseite,
Leitprogramm, Präsentation, Trainern oder Kompetenzmatrix wiederholen.

Notation wie Themenseite: s, s_0, Δs, v, v_0, a (in Bewegungsrichtung positiv, beim Bremsen negativ), t. Freier Fall mit Beträgen
h = ½ · g · t² und v = g · t; Wurf mit x waagrecht, y nach oben und a = −g, t_S Steigzeit, h_max Steighöhe, s_x Wurfweite. Kreis: f, T, ω, v, a_z.
Kräfte auf der Kreisbahn stehen im Lernpfad 4.2 Dynamik, Abschnitt F.
"""
import math
import re

from lernpfad_bild import BLAU, ORANGE, ROT, bahn, vektoren
from lernpfad_einheiten import EINHEIT, Q
from lernpfad_figuren import (FEIN, FLAECHE, GRAU, GRUEN, HOLZ, STRICH, TINTE, boden, gedreht, graph, kreis, linie, mass, mass_senkrecht, pfeil, rad, recht,
                              spitze, svg, tempo, text, z, zeichen)
from lernpfad_p4_2 import auto, f_velo, keil, nach_links

G = 9.81
SKIZZE = False                                                   # Diagramme und Geschwindigkeitspfeile statt Kräfteskizzen

SEITE = dict(
    datei='lernpfade/kinematik.html', nr='4.1', titel='Kinematik des Schwerpunkts', matrix=['4.1'],
    vorwissen=r'Einheiten umrechnen, vor allem \(3.6\;\text{km/h} = 1\;\text{m/s}\), Formeln umstellen, Diagramme lesen, dazu Sinus, Cosinus, Tangens und Pythagoras im rechtwinkligen Dreieck.',
    praesentation=[('praesentationen/kinematik.html', 'Präsentation Kinematik'), ('praesentationen/kreisbewegung.html', 'Präsentation Kreisbewegungen')],
    vorlink=('Einheiten umrechnen', 'themen/p0-2-vorwissen-physik.html#umrechnen'),
    vorher='Skizziere die Situation oder ein Diagramm, lege fest, wo null ist und welche Richtung positiv zählt, und rechne alles in Meter und Sekunden um.',
    skizzen=r'<strong>Diagramme im Lösungsweg:</strong> Die Linien sind aus den Zahlen der Aufgabe berechnet. Im \(v\)-\(t\)-Diagramm ist die gefärbte Fläche der zurückgelegte Weg. Geschwindigkeitspfeile in derselben Figur haben denselben Massstab.',
    rechnen=r'\(g = 9.81\;\text{m/s}^2\), Luftwiderstand vernachlässigt. In Bewegungsrichtung zählt \(a\) positiv, beim Bremsen ist \(a\) negativ. Die Daten der Aufgaben sind frei gewählt.',
    druck=r'\(g = 9.81\;\text{m/s}^2\), Luftwiderstand vernachlässigt',
)

ABSCHNITTE = [
    dict(id='A', titel='Gleichförmige Bewegung und Diagramme',
         kurz=r'Bei konstanter Geschwindigkeit gilt \(s = s_0 + v \cdot t\). Im \(s\)-\(t\)-Diagramm ist das eine Gerade, ihre Steigung ist die Geschwindigkeit. Für eine Fahrt mit Abschnitten und Pausen berechnest du die Durchschnittsgeschwindigkeit '
              r'\(\bar{v} = \frac{\Delta s}{\Delta t}\) aus dem ganzen Weg und der ganzen Zeit.',
         lernen=[2, 3, 4, 6], themenseite=['themen/p4-1-kinematik.html#definition', 'themen/p4-1-kinematik.html#darstellungen'],
         werkzeuge=['werkzeuge/bewegungsdiagramme.html#aufgabe-zuordnen', 'werkzeuge/einheitentrainer.html#aufgabe-tempo'],
         simulationen=['simulationen/mechanik-3d.html#bahn']),
    dict(id='B', titel='Gleichmässig beschleunigte Bewegung',
         kurz=r'Drei Gleichungen genügen: \(v = v_0 + a \cdot t\), \(\Delta s = v_0 \cdot t + \frac{1}{2} \cdot a \cdot t^2\) und ohne Zeit \(v^2 = v_0^2 + 2 \cdot a \cdot \Delta s\). Im \(v\)-\(t\)-Diagramm ist die Steigung die Beschleunigung und die Fläche der Weg. '
              'Besteht eine Fahrt aus mehreren Phasen, rechnest du Phase für Phase.',
         lernen=[9, 10, 11, 12, 13], themenseite=['themen/p4-1-kinematik.html#theorie'],
         werkzeuge=['werkzeuge/bewegungsdiagramme.html#aufgabe-ablesen', 'werkzeuge/formeln-umstellen.html#aufgabe-einsetzen'],
         simulationen=['simulationen/anhalteweg.html']),
    dict(id='C', titel='Freier Fall und senkrechter Wurf',
         kurz=r'Ohne Luftwiderstand hat jeder Körper in der Luft dieselbe Beschleunigung \(g\) nach unten, beim Steigen, oben und beim Fallen. Fällt er aus der Ruhe, gilt \(v = g \cdot t\) und \(h = \frac{1}{2} \cdot g \cdot t^2\). '
              r'Beim Wurf nach oben zählt oben positiv, also ist \(a = -g\).',
         lernen=[18, 19], themenseite=['themen/p4-1-kinematik.html#freier-fall'],
         werkzeuge=[('Fall und Wurf: Stellen finden', 'werkzeuge/fall-und-wurf.html#aufgabe-stellen')], simulationen=[]),
    dict(id='D', titel='Waagrechter und schiefer Wurf',
         kurz=r'Zwei Bewegungen laufen gleichzeitig und unabhängig voneinander ab: waagrecht gleichförmig mit \(v_x\), senkrecht mit der Beschleunigung \(-g\). Beide dauern gleich lang. Die Zeit bekommst du fast immer aus der senkrechten Bewegung.',
         lernen=[20, 21, 22], themenseite=['themen/p4-1-kinematik.html#wurfparabel'],
         werkzeuge=['werkzeuge/fall-und-wurf.html#aufgabe-ablesen'], simulationen=['simulationen/mechanik-3d.html#wurf']),
    dict(id='E', titel='Geschwindigkeiten zusammensetzen',
         kurz=r'Eine Geschwindigkeit hat Betrag und Richtung, und sie hängt davon ab, wer sie misst. Bewegt sich ein Körper auf etwas, das sich selbst bewegt, addierst du die Pfeile. Stehen sie senkrecht aufeinander, helfen Pythagoras und Tangens.',
         lernen=[5, 7], themenseite=['themen/p4-1-kinematik.html#relativbewegung'],
         werkzeuge=['werkzeuge/geschwindigkeitsvektoren.html#aufgabe-addieren', 'werkzeuge/geschwindigkeitsvektoren.html#aufgabe-beobachter'], simulationen=[]),
    dict(id='F', titel='Gleichförmige Kreisbewegung',
         kurz=r'Aus Rotationsfrequenz \(f\) oder Umlaufzeit \(T = \frac{1}{f}\) folgt die Winkelgeschwindigkeit \(\omega = 2 \cdot \pi \cdot f\), daraus die Bahngeschwindigkeit \(v = \omega \cdot r\) und die Zentripetalbeschleunigung \(a_z = \frac{v^2}{r} = \omega^2 \cdot r\). '
              'Welche Kraft den Körper auf der Bahn hält, übst du im <a href="dynamik.html#kreisbewegung">Lernpfad 4.2 Dynamik, Abschnitt F</a>.',
         lernen=[(1, 4), (1, 5), (1, 9), (1, 10)], themenseite=['themen/p4-1-kinematik.html#kreisbewegung'],
         werkzeuge=['werkzeuge/geschwindigkeitsvektoren.html#aufgabe-kreis', 'werkzeuge/was-passiert-wenn.html#aufgabe-faktor'],
         simulationen=['simulationen/mechanik-3d.html#karussell']),
]

KOMPETENZEN = {'4.1-1': 'Begriffe der Bewegung', '4.1-2': 'Geschwindigkeit als Vektor', '4.1-3': 'Bewegungsarten berechnen', '4.1-4': 'Gleichförmige Kreisbewegung'}

LERNEN = {'arbeitsweg': 2, 'momentan': 3, 'treffen': 4, 'boot': 5, 'durchschnitt': 6, 'ueberholen': 7, 'beschleunigung': 9, 'ort': 10, 'diagramme': 11, 'ohnezeit': 12, 'anhalten': 13,
          'scheitel': 14, 'anfahren': 15, 'zug': 16, 'einholen': 17, 'fall': 18, 'hoch': 19, 'unabhaengig': 20, 'waagrecht': 21, 'schief': 22, 'tisch': 24,
          'drehzahl': (1, 2), 'omega': (1, 4), 'karussell': (1, 5), 'schnur': (1, 8), 'az': (1, 9), 'azdiagramm': (1, 10), 'kurve': (1, 11), 'rad': (1, 7)}

UMFANG = {('A', 'kern'): (7, 20), ('A', 'vertiefung'): (2, 5), ('B', 'kern'): (8, 22), ('B', 'vertiefung'): (2, 5),
          ('C', 'kern'): (4, 10), ('C', 'vertiefung'): (2, 4), ('D', 'kern'): (4, 10), ('D', 'vertiefung'): (2, 5),
          ('E', 'kern'): (4, 12), ('E', 'vertiefung'): (2, 4), ('F', 'kern'): (5, 13), ('F', 'vertiefung'): (2, 4),
          ('', 'anwendung'): (7, 18), ('', 'zusatz'): (5, 11)}

# Minuten je Teilaufgabe (Annahme, nicht erprobt); Teile zum Antippen zählen WAHL_MINUTEN
MINUTEN = dict(kern=4, vertiefung=6, anwendung=7, zusatz=10)
WAHL_MINUTEN = 2


def t(text, resultat, loesung, pruefung, **mehr):
    return dict(text=text, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


def w(text, wahl, resultat, loesung, pruefung, **mehr):
    """Teil zum Antippen: wahl sind die Antworten, resultat ist die richtige; pruefung rechnet sie aus."""
    return dict(text=text, wahl=wahl, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


RF = ('Richtig', 'Falsch')
GROSS = ('grösser', 'gleich gross', 'kleiner')
FAKTOR = ('ein Viertel', 'halb so gross', 'gleich gross', 'doppelt so gross', 'viermal so gross')
BEGRIFFE = ('Schwerpunkt', 'Bahnkurve', 'Geschwindigkeit', 'Beschleunigung')
BILDER = ('Diagramm 1', 'Diagramm 2', 'Diagramm 3')
PFEILE = ('Pfeil 1', 'Pfeil 2', 'Pfeil 3', 'Pfeil 4')


# ── Rechenhilfen für pruefung: kleine Zeitschritte, Flächen und Halbierungssuche statt der Formeln im Lösungsweg ──
WEG, TEMPO_, BESCHL, ZEIT = (0, 1, 0), (0, 1, -1), (0, 1, -2), (0, 0, 1)


def flaeche(*punkte):
    """Weg aus dem v-t-Diagramm: Eckpunkte (s, m/s), in 20000 schmale Streifen zerlegt."""
    a, e, n, summe, i = punkte[0][0], punkte[-1][0], 20000, 0, 0
    for k in range(n):
        x = a + (k + 0.5) * (e - a) / n
        while x > punkte[i + 1][0]:
            i += 1
        (x1, y1), (x2, y2) = punkte[i], punkte[i + 1]
        summe += (y1 + (y2 - y1) * (x - x1) / (x2 - x1)) * (e - a) / n
    return Q(summe, WEG)


def tempo_bei(punkte, zeit):
    """Steigung des s-t-Diagramms aus zwei eng benachbarten Zeiten."""
    def ort(x):
        (x1, y1), (x2, y2) = next((p, q) for p, q in zip(punkte, punkte[1:]) if p[0] <= x <= q[0])
        return y1 + (y2 - y1) * (x - x1) / (x2 - x1)
    return Q((ort(zeit + 1e-3) - ort(zeit - 1e-3)) / 2e-3, TEMPO_)


def schnitt(ort1, ort2, bis=1e4):
    """(Zeit, Ort), wo sich zwei Körper treffen: Halbierungssuche über den Abstand."""
    a, e, vor = 0.0, float(bis), ort1(0) - ort2(0) > 0
    for _ in range(80):
        x = (a + e) / 2
        a, e = (x, e) if (ort1(x) - ort2(x) > 0) == vor else (a, x)
    return Q(a, ZEIT), Q(ort1(a), WEG)


def gerade(s0, v, start=0):
    """Ort eines Körpers mit konstanter Geschwindigkeit, der bis zum Start stehen bleibt."""
    s0, v, start = (Q.von(x).v for x in (s0, v, start))
    return lambda x: s0 + v * max(0, x - start)


def anfahrt_bis(s0, a, vmax, start=0):
    """Ort eines Körpers, der beim Start mit a losfährt, bis er vmax erreicht (negativ: in Gegenrichtung). Weg als Fläche unter v(t)."""
    s0, a, vmax, start = (Q.von(x).v for x in (s0, a, vmax, start))
    tb = vmax / a

    def ort(x):
        x = max(0, x - start)
        return s0 + (a * x * x / 2 if x < tb else vmax * (x - tb / 2))
    return ort


def lauf(v0, *phasen):
    """Phasen (Beschleunigung, Dauer) in kleinen Zeitschritten: (Weg, Endgeschwindigkeit)."""
    v, weg = Q.von(v0).v, 0
    for a, dauer in phasen:
        a, dauer = Q.von(a).v, Q.von(dauer).v
        n = 2000
        for _ in range(n):
            weg, v = weg + (v + a * dauer / n / 2) * dauer / n, v + a * dauer / n
    return Q(weg, WEG), Q(v, TEMPO_)


def bis_weg(v0, a, strecke):
    """(Zeit, Geschwindigkeit) nach der Strecke, in kleinen Zeitschritten."""
    v, a, ziel, weg, zeit, dt = Q.von(v0).v, Q.von(a).v, Q.von(strecke).v, 0, 0, 1e-4
    while weg < ziel:
        weg, v, zeit = weg + (v + a * dt / 2) * dt, v + a * dt, zeit + dt
        if v < 0:
            return Q(zeit, ZEIT), Q(0, TEMPO_)
    zu_viel = (weg - ziel) / v if v else 0                       # letzter Schritt genau bis zum Ziel
    return Q(zeit - zu_viel, ZEIT), Q(v - a * zu_viel, TEMPO_)


def bremse(v0, strecke):
    """Beschleunigung, mit der ein Fahrzeug nach der Strecke gerade steht: Halbierungssuche über den Bremsweg in Zeitschritten."""
    v0, ziel, a, e = Q.von(v0).v, Q.von(strecke).v, 0.01, 60.0
    for _ in range(40):
        x = (a + e) / 2
        n, dauer = 200, v0 / x
        weg = sum(v0 - x * (i + 0.5) * dauer / n for i in range(n)) * dauer / n
        a, e = (x, e) if weg > ziel else (a, x)
    return Q(-a, BESCHL)


def flug(v0, hoehe, steigend=False):
    """Senkrechter Wurf mit v0 nach oben, in Zeitschritten: (Zeit, Geschwindigkeit), wenn der Körper auf der Höhe über dem Abwurf ist, beim Fallen oder beim Steigen."""
    v, ziel, y, zeit, dt = Q.von(v0).v, Q.von(hoehe).v, 0, 0, 1e-4
    while (y < ziel) if steigend else (v > 0 or y > ziel):
        y, v, zeit = y + (v - G * dt / 2) * dt, v - G * dt, zeit + dt
        if steigend and v < 0:
            return Q(zeit, ZEIT), Q(0, TEMPO_)
    zu_viel = (y - ziel) / v if v else 0
    return Q(zeit - zu_viel, ZEIT), Q(v + G * zu_viel, TEMPO_)


def gipfel(v0):
    """(Steigzeit, Steighöhe) in Zeitschritten."""
    v, y, zeit, dt = Q.von(v0).v, 0, 0, 1e-4
    while v > 0:
        y, v, zeit = y + (v - G * dt / 2) * dt, v - G * dt, zeit + dt
    return Q(zeit + v / G, ZEIT), Q(y, WEG)


def abwurf(hoehe):
    """Halbierungssuche: Welche Geschwindigkeit nach oben reicht gerade für diese Höhe?"""
    a, e, ziel = 0.0, 60.0, Q.von(hoehe).v
    for _ in range(22):
        x = (a + e) / 2
        a, e = (x, e) if gipfel(Q(x, TEMPO_))[1].v < ziel else (a, x)
    return Q(a, TEMPO_)


def wurf(vx, vy, tiefe):
    """Wurf mit den Komponenten vx und vy (nach oben positiv) bis tiefe unter den Abwurf, in Zeitschritten: (Zeit, Weite, Tempo, Winkel unter der Waagrechten)."""
    vx, v, ziel, y, zeit, dt = Q.von(vx).v, Q.von(vy).v, -Q.von(tiefe).v, 0, 0, 1e-4
    while v > 0 or y > ziel:
        y, v, zeit = y + (v - G * dt / 2) * dt, v - G * dt, zeit + dt
    zu_viel = (y - ziel) / v if v else 0
    zeit, v = zeit - zu_viel, v + G * zu_viel
    return Q(zeit, ZEIT), Q(vx * zeit, WEG), Q(math.hypot(vx, v), TEMPO_), Q(math.atan2(-v, vx))


def ueber(vx, vy, weite):
    """(Höhe über dem Abwurf, senkrechte Geschwindigkeit), wenn der Körper waagrecht so weit geflogen ist."""
    vx, v, ziel, x, y, dt = Q.von(vx).v, Q.von(vy).v, Q.von(weite).v, 0, 0, 1e-4
    while x < ziel:
        x, y, v = x + vx * dt, y + (v - G * dt / 2) * dt, v - G * dt
    zu_viel = (x - ziel) / vx
    return Q(y - v * zu_viel, WEG), Q(v + G * zu_viel, TEMPO_)


def anfangstempo(tiefe, weite):
    """Halbierungssuche: Mit welcher waagrechten Geschwindigkeit fliegt der Körper so weit?"""
    dauer, ziel, a, e = wurf(1, 0, tiefe)[0].v, Q.von(weite).v, 0.0, 200.0
    for _ in range(60):
        x = (a + e) / 2
        a, e = (x, e) if x * dauer < ziel else (a, x)
    return Q(a, TEMPO_)


def betrag(*komponenten):
    return Q(math.hypot(*(Q.von(k).v for k in komponenten)), Q.von(komponenten[0]).d)


def winkel_zu(laengs, quer_):
    """Winkel zwischen der Summe und der ersten Komponente: Halbierungssuche, bis Quer- und Längskomponente im richtigen Verhältnis stehen."""
    a, e, ziel = 0.0, math.pi / 2, (Q.von(quer_) / Q.von(laengs)).v
    for _ in range(60):
        x = (a + e) / 2
        a, e = (x, e) if math.sin(x) < ziel * math.cos(x) else (a, x)
    return Q(a)


def vorhalten(eigen, wind):
    """(Winkel gegen den Wind, Geschwindigkeit in der Zielrichtung): Halbierungssuche, bis die Querkomponente den Wind aufhebt."""
    eigen, wind, a, e = Q.von(eigen).v, Q.von(wind).v, 0.0, math.pi / 2
    for _ in range(60):
        x = (a + e) / 2
        a, e = (x, e) if eigen * math.sin(x) < wind else (a, x)
    return Q(a), Q(eigen * math.cos(a), TEMPO_)


def quer(breite, eigen, strom):
    """Zeit für die Überfahrt in kleinen Schritten, das Boot hält quer und wird abgetrieben."""
    breite, eigen, strom, x, y, n = Q.von(breite).v, Q.von(eigen).v, Q.von(strom).v, 0, 0, 0
    while y < breite - 1e-9:
        x, y, n = x + strom * 0.01, y + eigen * 0.01, n + 1
    return Q(n * 0.01, ZEIT)


def umfang(r):
    """Kreisumfang als Vieleck mit sehr vielen Ecken."""
    n = 100000
    return Q(n * 2 * Q.von(r).v * math.sin(math.pi / n), WEG)


def kreistempo(a, r):
    """Halbierungssuche: Bei welcher Bahngeschwindigkeit ist die Zentripetalbeschleunigung a?"""
    ziel, u, o = Q.von(a).v, 0.01, 200.0
    for _ in range(60):
        x = (u + o) / 2
        u, o = (x, o) if kreis_a(Q(x, TEMPO_), r).v < ziel else (u, x)
    return Q(u, TEMPO_)


def kreis_a(v, r):
    """Zentripetalbeschleunigung aus drei eng benachbarten Orten auf der Kreisbahn."""
    v, r, dt = Q.von(v).v, Q.von(r).v, 1e-4 * Q.von(r).v / Q.von(v).v
    ort = lambda x: (r * math.cos(v * x / r), r * math.sin(v * x / r))
    p, q, s_ = ort(-dt), ort(0), ort(dt)
    return Q(math.hypot(*((a - 2 * b + c) / dt ** 2 for a, b, c in zip(p, q, s_))), BESCHL)


def aufprall(v0, a1, reaktion, a2, abstand):
    """Zwei Autos in Zeitschritten bis zur Berührung: Geschwindigkeiten (hinten, vorne)."""
    v1 = v2 = Q.von(v0).v
    a1, reaktion, a2, luecke, zeit, dt = Q.von(a1).v, Q.von(reaktion).v, Q.von(a2).v, Q.von(abstand).v, 0, 1e-5
    while luecke > 0 and v2 > 0:
        luecke, zeit = luecke + (v1 - v2) * dt, zeit + dt
        v1, v2 = max(0, v1 - a1 * dt), v2 - (a2 * dt if zeit > reaktion else 0)
    return Q(v2, TEMPO_), Q(v1, TEMPO_)


def scheibe(weite, hoehe, v0):
    """(Höhe des Balls, Höhe der Scheibe), wenn der Ball unter dem Magneten ist; er startet genau in Richtung der Scheibe."""
    w = math.atan2(Q.von(hoehe).v, Q.von(weite).v)
    v0 = Q.von(v0).v
    ball = ueber(v0 * math.cos(w), v0 * math.sin(w), weite)[0]
    return ball, hoehe - Q(lauf_kurz(0, G, Q.von(weite).v / (v0 * math.cos(w))), WEG)


def grenzschuss(weite, hoehe):
    """Halbierungssuche: Bei welcher Geschwindigkeit treffen sie sich genau auf der Höhe der Mündung?"""
    a, e = 5.0, 40.0
    for _ in range(24):
        x = (a + e) / 2
        a, e = (x, e) if scheibe(weite, hoehe, x)[0].v < 0 else (a, x)
    return Q(a, TEMPO_)


def rollpunkt(grad_, r, v):
    """(Tempo, Höhe) eines Punkts am rollenden Rad, vom Boden aus um diesen Winkel weitergedreht: aus zwei eng benachbarten Orten."""
    r, v, w, d = Q.von(r).v, Q.von(v).v, math.radians(grad_), 1e-6
    ort = lambda x: (r * (x - math.sin(x)), r * (1 - math.cos(x)))
    (a, b), (c, e) = ort(w - d), ort(w + d)
    return Q(math.hypot(c - a, e - b) / (2 * d * r / v), TEMPO_), Q(ort(w)[1], WEG)


def rollhoehe(r, v):
    """Halbierungssuche: In welcher Höhe ist ein Punkt des Reifens gleich schnell wie die Achse?"""
    a, e = 0.0, 180.0
    for _ in range(50):
        x = (a + e) / 2
        a, e = (x, e) if rollpunkt(x, r, v)[0].v < Q.von(v).v else (a, x)
    return rollpunkt(a, r, v)[1]


def einrunden(r1, v1, r2, v2):
    """Zeitschritte, bis die innere Läuferin eine ganze Runde Vorsprung hat."""
    w1, w2, voraus, zeit, dt = (Q.von(v1) / Q.von(r1)).v, (Q.von(v2) / Q.von(r2)).v, 0, 0, 1e-3
    while voraus < 2 * math.pi:
        voraus, zeit = voraus + (w1 - w2) * dt, zeit + dt
    return Q(zeit, ZEIT)


def relativ(v1, v2, grad_):
    """Betrag der Differenz zweier Tangentialgeschwindigkeiten, deren Orte um diesen Winkel auseinanderliegen."""
    v1, v2, w = Q.von(v1).v, Q.von(v2).v, math.radians(grad_)
    return Q(math.hypot(v1 - v2 * math.cos(w), v2 * math.sin(w)), TEMPO_)


def eintritt(weg, dauer):
    """Halbierungssuche: Mit welcher Geschwindigkeit nach unten beginnt der Fall, damit er in dieser Zeit so weit kommt?"""
    a, e, ziel = 0.0, 50.0, Q.von(weg).v
    for _ in range(40):
        x = (a + e) / 2
        a, e = (x, e) if lauf_kurz(x, G, Q.von(dauer).v) < ziel else (a, x)
    return Q(a, TEMPO_)


def lauf_kurz(v, a, dauer, n=200):
    """Weg in m aus n Zeitschritten, reine Zahlen."""
    return sum(v + a * (i + 0.5) * dauer / n for i in range(n)) * dauer / n


def schranken(weg, t1, t2):
    """(Beschleunigung, Geschwindigkeit bei der ersten Schranke, Weg seit dem Start aus der Ruhe): zwei Halbierungssuchen über die Fahrzeiten."""
    weg, t1, t2 = (Q.von(x).v for x in (weg, t1, t2))
    start = lambda a: weg / t1 - a * t1 / 2                      # so schnell bei der ersten Schranke, damit t1 stimmt
    a, e = 0.0, 1.2
    for _ in range(60):
        x = (a + e) / 2
        v, ort = start(x) + x * t1, 0.0                          # Ort nach der Zeit t2 in 400 Streifen
        ort = sum(v + x * (i + 0.5) * t2 / 400 for i in range(400)) * t2 / 400
        a, e = (x, e) if ort < weg else (a, x)
    return Q(a, BESCHL), Q(start(a), TEMPO_), Q(sum(a * (i + 0.5) * start(a) / a / 400 for i in range(400)) * start(a) / a / 400, WEG)


# ── Antworten zum Antippen: werden ausgerechnet ───────────────────────────────────────────────────
def begriff(x):
    """Ein Ort in einem Augenblick, eine Folge von Orten oder eine Grösse mit der Einheit m/s oder m/s²."""
    if isinstance(x, tuple):
        return 'Schwerpunkt'
    if isinstance(x, list):
        return 'Bahnkurve'
    return {TEMPO_: 'Geschwindigkeit', BESCHL: 'Beschleunigung'}[tuple(int(d) for d in x.d[:3])]


def st_bild(v0, a):
    """Welches der drei s-t-Bilder passt? Verglichen werden die Wege in der ersten und in der zweiten Hälfte der Zeit."""
    erste, ganz = (lauf(v0, (a, x * EINHEIT['s']))[0].v for x in (1, 2))
    d = ganz - 2 * erste
    return 'Diagramm 2' if abs(d) < 1e-6 else 'Diagramm 1' if d > 0 else 'Diagramm 3'


def tempoart(dauer):
    """Über eine kurze Zeit gemessen ist es die Momentangeschwindigkeit, sonst ein Durchschnitt."""
    return 'Momentangeschwindigkeit' if dauer < 1 * EINHEIT['s'] else 'Durchschnittsgeschwindigkeit'


def anzeige_v(v):
    return f'{Q.von(v).v:.1f} m/s'


def richtung_nach(grad_):
    """Richtung der Geschwindigkeit nach diesem Drehwinkel, aus zwei eng benachbarten Orten."""
    ort = lambda x: (math.cos(math.radians(40 + grad_) + x), math.sin(math.radians(40 + grad_) + x))
    (a, b), (c, d) = ort(-1e-4), ort(1e-4)
    return round(math.degrees(math.atan2(d - b, c - a)) % 360)


def zuerst(t1, t2):
    d = (t1 - t2).v
    return 'beide gleichzeitig' if abs(d) < 1e-9 else 'Stein 1' if d < 0 else 'Stein 2'


def mal(x):
    """Verhältnis als Antwort zum Antippen, mit kleinem Spielraum für die Zeitschritte."""
    return next(n for n, y in zip(FAKTOR, (0.25, 0.5, 1, 2, 4)) if abs(Q.von(x).v / y - 1) < 1e-3)


ROBOTER = [(0, 6), (8, 18), (12, 18), (24, -6)]
KAJAK1, KAJAK2 = [(0, 40), (80, 120)], [(20, 0), (80, 150)]
BAHN = [(0, 0), (10, 4), (30, 4), (35, 0)]
ROLLER_A, ROLLER_B = [(0, 0), (8, 12)], [(0, 10), (8, 2)]

HILFEN = dict(aufprall=aufprall, scheibe=scheibe, grenzschuss=grenzschuss, rollpunkt=rollpunkt, rollhoehe=rollhoehe, einrunden=einrunden, relativ=relativ, lauf_kurz=lauf_kurz,
              anzeige_v=anzeige_v, richtung_nach=richtung_nach, winkel_zu=winkel_zu, vorhalten=vorhalten, quer=quer, umfang=umfang, kreistempo=kreistempo, flugpfeil=lambda was: flugpfeil(was),
              flaeche=flaeche, tempo_bei=tempo_bei, schnitt=schnitt, gerade=gerade, anfahrt_bis=anfahrt_bis, lauf=lauf, bis_weg=bis_weg, bremse=bremse, flug=flug, gipfel=gipfel, abwurf=abwurf,
              wurf=wurf, ueber=ueber, anfangstempo=anfangstempo, betrag=betrag, kreis_a=kreis_a, begriff=begriff, mal=mal, zuerst=zuerst, eintritt=eintritt, schranken=schranken, tempoart=tempoart, st_bild=st_bild,
              ROBOTER=ROBOTER, KAJAK1=KAJAK1, KAJAK2=KAJAK2, BAHN=BAHN, ROLLER_A=ROLLER_A, ROLLER_B=ROLLER_B)


# ── Bausteine der Ausgangsfiguren ─────────────────────────────────────────────────────────────────
STRICHMANN = ' stroke-linecap="round" stroke-linejoin="round" fill="none"'


def zug(punkte, farbe=TINTE, b=1.6, mehr=''):
    return '<polyline points="' + ' '.join(f'{z(x)},{z(y)}' for x, y in punkte) + f'" fill="none" stroke="{farbe}" stroke-width="{b}"{mehr}/>'


def vieleck(punkte, fuell, rand=TINTE, b=1.6):
    return '<polygon points="' + ' '.join(f'{z(x)},{z(y)}' for x, y in punkte) + f'" fill="{fuell}" stroke="{rand}" stroke-width="{b}" stroke-linejoin="round"/>'


HALTUNG = {                                                      # Beine, Rumpf, Arme, Kopf; Füsse auf y = 0, Blick nach rechts, y nach oben
    'steht': ([[(0, 38), (-5, 20), (-6, 3), (0, 3)], [(0, 38), (6, 20), (7, 3), (13, 3)]], [(0, 38), (0, 66)], [[(0, 63), (6, 50), (4, 37)]], (1, 81)),
    'rennt': ([[(0, 38), (15, 26), (12, 8), (18, 7)], [(0, 38), (-6, 20), (-24, 16), (-26, 10)]], [(0, 38), (7, 65)], [[(7, 62), (17, 48), (28, 54)], [(7, 62), (-5, 52), (-14, 42)]], (11, 79)),
    'wirft': ([[(0, 38), (-7, 20), (-10, 3), (-4, 3)], [(0, 38), (8, 21), (10, 3), (16, 3)]], [(0, 38), (0, 66)], [[(0, 63), (10, 72), (12, 90)], [(0, 63), (-9, 52), (-4, 40)]], (0, 81)),
    'zeigt': ([[(0, 38), (-5, 20), (-6, 3), (0, 3)], [(0, 38), (6, 20), (7, 3), (13, 3)]], [(0, 38), (0, 66)], [[(0, 62), (14, 58), (27, 60)]], (1, 81)),
}


def mensch(x, y=0, haltung='steht', r=1, gross=1.0, farbe=GRAU):
    beine, rumpf, arme, kopf = HALTUNG[haltung]
    P = lambda liste: [(x + r * gross * a, y - gross * b) for a, b in liste]
    s = ''.join(zug(P(b), farbe, z(7 * gross), STRICHMANN) for b in beine) + zug(P(rumpf), farbe, z(10 * gross), STRICHMANN) + ''.join(zug(P(a), farbe, z(5 * gross), STRICHMANN) for a in arme)
    return s + kreis(x + r * gross * kopf[0], y - gross * kopf[1], 8.5 * gross, farbe, farbe)


def links(x, y, laenge, index='', zusatz=''):
    """Geschwindigkeitspfeil nach links, Beschriftung darüber."""
    return pfeil(x, y, -laenge, 0, GRUEN, 2.2) + zeichen(x - laenge / 2, y - (10 if index else 7), 'v', index, 'middle', GRUEN, zusatz)


def fahne(x, y=0, farbe=ROT, name=''):
    return linie(x, y, x, y - 58, GRAU, 2.6) + vieleck([(x, y - 58), (x + 20, y - 51), (x, y - 44)], farbe, farbe, 1) + (text(x, y - 65, name, gr=13) if name else '')


def verschoben(x, y, inhalt, gross=1):
    return f'<g transform="translate({z(x)} {z(y)}) scale({gross})">{inhalt}</g>'


VELO = re.search(r'<svg[^>]*>(.*)</svg>', f_velo()).group(1).replace(boden(-10, 216), '').replace(tempo(168, -62, 44), '')      # Velo mit Fahrerin, ohne Boden und Pfeil


# ── Ausgangsfiguren zu A ──────────────────────────────────────────────────────────────────────────
def pistenbully():
    """Pistenfahrzeug, 74 Bildpunkte lang, Raupen auf y = 0, fährt nach rechts."""
    s = recht(2, -14, 62, 13, TINTE, TINTE, 6.5) + ''.join(kreis(x, -7.5, 4, '#8d8069', TINTE, 1) for x in (9, 20.5, 32, 43.5, 57)) + recht(4, -26, 54, 12, '#c9543f', TINTE, 3)
    s += vieleck([(28, -26), (30, -47), (47, -47), (56, -26)], '#fff') + linie(41, -47, 43, -26, GRAU, 1.2)
    return s + linie(58, -19, 70, -19, GRAU, 4) + vieleck([(69, -30), (76, -27), (74, -14), (79, -3), (70, -3)], '#aab4bf') + linie(-9, -8, 4, -18, GRAU, 3) + recht(-15, -10, 9, 9, '#aab4bf', TINTE, 2)


def f_piste():
    winkel, L = 13, 300
    c, sn = math.cos(math.radians(winkel)), math.sin(math.radians(winkel))
    x, y = L * c, -L * sn
    s = f'<path d="M0 0 L{z(x)} {z(y)} H{z(x + 62)} V22 H0 Z" fill="#eef4f8" stroke="{GRAU}" stroke-width="1.8" stroke-linejoin="round"/>'
    s += recht(x + 14, y - 34, 40, 34, HOLZ) + vieleck([(x + 8, y - 33), (x + 34, y - 52), (x + 60, y - 33)], '#8d8069') + recht(x + 28, y - 20, 11, 20, '#8d8069', TINTE, 0, 1.2)
    s += gedreht(0, 0, winkel, verschoben(84, 0, pistenbully()) + linie(0, 14, L, 14, TINTE, 1.2) + spitze(0, 14, math.pi, 8, TINTE) + spitze(L, 14, 0, 8, TINTE) + text(L / 2 + 40, 31, '1.8 km'))
    return svg(s, -8, y - 60, x + 68, 26, 'Ein Pistenfahrzeug fährt eine 1.8 Kilometer lange Piste zu einer Hütte hinauf.')


def reinigungsroboter(farbe):
    return recht(0, -34, 46, 28, farbe, TINTE, 6) + recht(32, -28, 9, 9, '#fff', GRAU, 2, 1.1) + rad(11, 6) + rad(33, 6) + recht(43, -8, 12, 7, '#aab4bf', TINTE, 2, 1.2) + linie(16, -34, 16, -44, GRAU, 2) + kreis(16, -46, 3, ORANGE, ORANGE)


def f_flur():
    s = boden(-4, 324) + recht(-10, -84, 8, 84, '#aab4bf', TINTE, 0) + recht(322, -84, 8, 84, '#aab4bf', TINTE, 0)
    s += reinigungsroboter('#7f9c86') + nach_links(320, reinigungsroboter('#8fa3b5')) + tempo(62, -20, 50, '1') + links(258, -20, 32, '2')
    s += text(34, -58, 'Roboter 1', gr=13) + text(286, -58, 'Roboter 2', gr=13) + mass(0, 320, 26, '84 m')
    return svg(s, -16, -92, 336, 54, 'Zwei Reinigungsroboter stehen an den beiden Enden eines 84 Meter langen Flurs und fahren aufeinander zu. Nicht massstäblich.')


def langlauf(x, farbe):
    s = linie(x - 26, -1.5, x + 32, -1.5, TINTE, 3, ' stroke-linecap="round"') + zug([(x + 32, -1.5), (x + 37, -5)], TINTE, 3, STRICHMANN) + mensch(x, -2, 'rennt', farbe=farbe)
    return s + linie(x + 28, -56, x + 12, -1, TINTE, 1.8) + linie(x - 14, -44, x - 34, -1, TINTE, 1.8)


def f_loipe():
    s = f'<rect x="-14" y="0" width="340" height="14" fill="#eef4f8"/>' + linie(-14, 0, 326, 0, GRAU, 2) + fahne(-2, 0, GRAU, 'Start') + fahne(300, 0, ROT, 'Ziel')
    s += langlauf(40, GRAU) + langlauf(166, '#8d6a4a') + tempo(82, -50, 42, '2') + tempo(208, -50, 38, '1')
    return svg(s, -22, -96, 326, 16, 'Zwei Langläuferinnen auf einer geraden Loipe zwischen Start und Ziel. Läuferin 1 ist vorne, Läuferin 2 hinten. Nicht massstäblich.')


# ── Ausgangsfiguren zu B ──────────────────────────────────────────────────────────────────────────
def f_stbilder():
    """Drei kleine s-t-Diagramme zur Auswahl: schneller, gleich schnell, langsamer werdend."""
    b, h = 86, 66
    s = ''
    for i, f in enumerate((lambda u: u * u, lambda u: u, lambda u: 2 * u - u * u)):
        x = i * (b + 28)
        s += pfeil(x, 0, b + 8, 0, TINTE, 1.4) + pfeil(x, 0, 0, -h - 14, TINTE, 1.4) + text(x + b + 6, 17, '<tspan font-style="italic">t</tspan> [s]', 'end', gr=13) + text(x + 6, -h - 8, '<tspan font-style="italic">s</tspan> [m]', 'start', gr=13)
        s += zug([(x + k / 30 * (b - 8), -f(k / 30) * h * 0.9) for k in range(31)], BLAU, 2.8) + text(x + b / 2, 36, f'Diagramm {i + 1}', gr=13)
    return svg(s, -8, -h - 26, 3 * b + 68, 44, 'Drei Ort-Zeit-Diagramme. Diagramm 1: Kurve, die immer steiler wird. Diagramm 2: ansteigende Gerade. Diagramm 3: Kurve, die immer flacher wird und am Schluss waagrecht ist.')


def f_kart():
    s = boden(-12, 316) + ''.join(recht(4 + 8 * (i % 2), -0.5 + 5 * i, 8, 5, TINTE, TINTE, 0, 0) for i in range(3))
    s += recht(10, -17, 98, 8, '#c9543f', TINTE, 3) + vieleck([(94, -9), (118, -9), (116, -17), (98, -23)], '#c9543f') + zug([(40, -17), (33, -44)], TINTE, 5, STRICHMANN)                      # Rahmen, Nase, Sitz
    s += zug([(44, -21), (68, -28), (92, -18)], GRAU, 8, STRICHMANN) + zug([(44, -22), (38, -48)], GRAU, 11, STRICHMANN) + zug([(40, -45), (56, -36), (70, -42)], GRAU, 5, STRICHMANN)
    s += linie(74, -18, 69, -46, TINTE, 2.4) + kreis(41, -61, 10, '#8fa3b5') + recht(43, -65, 9, 6, '#fff', TINTE, 2, 1) + recht(12, -30, 17, 14, '#aab4bf') + rad(22, 11) + rad(97, 9)
    s += tempo(134, -24, 52) + linie(12, 1, 12, 14, GRAU, 1.6) + text(12, 29, 'Startlinie', gr=13)
    return svg(s, -20, -80, 318, 36, 'Ein Kart steht mit den Hinterrädern an der Startlinie und fährt nach rechts los.')


def motorroller():
    """Motorroller mit Fahrerin, fährt nach rechts, 100 Bildpunkte lang, Räder auf y = 0, Hinterrad bei x = 15."""
    s = zug([(82, -52), (92, -14)], GRAU, 4.5, STRICHMANN) + rad(15, 12) + rad(92, 12)
    s += f'<path d="M-3 -19 Q-4 -37 15 -40 L46 -41 Q48 -24 57 -17 L68 -17 L78 -54 L87 -51 L78 -12 Q75 -8 68 -8 L34 -8 Q30 -24 15 -26 Q4 -26 -3 -19 Z" fill="#7f9c86" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    s += f'<path d="M80 -15 Q91 -29 104 -16" fill="none" stroke="{TINTE}" stroke-width="3.4" stroke-linecap="round"/>' + recht(6, -47, 42, 7, TINTE, TINTE, 3.5, 1) + recht(-6, -34, 6, 6, ROT, TINTE, 1.5, 1) + recht(85, -50, 7, 8, '#f6e3a1', GRAU, 2, 1)
    s += zug([(82, -52), (80, -62), (72, -64)], TINTE, 3.4, STRICHMANN)
    s += zug([(28, -50), (54, -43), (58, -20), (67, -20)], GRAU, 8, STRICHMANN) + zug([(28, -51), (32, -83)], GRAU, 12, STRICHMANN) + zug([(33, -81), (50, -66), (73, -64)], GRAU, 5.4, STRICHMANN)
    return s + kreis(37, -101, 9.5, GRAU, GRAU) + f'<path d="M25 -99 a12.5 12.5 0 0 1 24 -5 L49 -99 Z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.3" stroke-linejoin="round"/>'


def f_motorroller():
    s = boden(-12, 326) + verschoben(8, 0, motorroller(), 0.8) + f'<g opacity="0.35">{verschoben(216, 0, motorroller(), 0.8)}</g>' + tempo(102, -40, 50, '0') + text(250, -98, 'Stillstand', gr=13, farbe=GRAU)
    s += linie(91, 2, 91, 16, GRAU, 1.2) + linie(299, 2, 299, 16, GRAU, 1.2) + mass(91, 299, 24, '21.0 m')
    return svg(s, -18, -114, 332, 50, 'Eine Person bremst mit einem Motorroller. Vom Beginn des Bremsens bis zum Stillstand sind es 21.0 Meter.')


def baum(x, h_=88):
    return recht(x - 4, -h_ * 0.4, 8, h_ * 0.4, '#8d8069', TINTE, 0, 1.2) + ''.join(vieleck([(x - b, -y), (x + b, -y), (x, -y - 36)], '#7f9c86', '#4f6b56', 1.2) for b, y in ((24, h_ * 0.28), (19, h_ * 0.5), (13, h_ * 0.72)))


def abschrankung(x):
    """Zwei rot-weisse Latten an Pfosten mit Füssen, 58 Bildpunkte breit."""
    s = ''.join(linie(x + k, -56, x + k, -4, GRAU, 4) + recht(x + k - 9, -5, 18, 5, GRAU, TINTE, 1, 1) for k in (9, 49))
    for y in (-54, -32):
        s += recht(x, y, 58, 12, '#fff', TINTE, 0, 0) + ''.join(vieleck([(x + k, y + 12), (x + k + 8, y + 12), (x + k + 14, y), (x + k + 6, y)], ROT, ROT, 0) for k in (1, 16, 31)) + vieleck([(x + 46, y + 12), (x + 54, y + 12), (x + 58, y + 4), (x + 58, y), (x + 52, y)], ROT, ROT, 0)
        s += recht(x, y, 58, 12, 'none', TINTE, 0, 1.3)
    return s + ''.join(recht(x + k - 5, -67, 10, 11, '#f0a03c', TINTE, 4, 1.2) for k in (9, 49))


def f_abschrankung():
    q = 0.68
    akku = zug([(94, -39), (112, -60)], TINTE, 10, STRICHMANN) + kreis(84, -27, 9, GRAU, TINTE, 1.4)
    s = boden(-12, 326) + verschoben(-6, 0, VELO + akku, q) + tempo(112, -50, 52) + abschrankung(258)
    s += linie(105, 2, 105, 16, GRAU, 1.2) + linie(258, 2, 258, 16, GRAU, 1.2) + mass(105, 258, 24, '12.0 m') + text(284, -78, 'Abschrankung', gr=13)
    return svg(s, -18, -116, 332, 50, 'Eine Person fährt mit einem E-Bike auf einem Veloweg nach rechts. 12.0 Meter vor ihr steht eine Abschrankung.')


def f_hochhaus():
    s = boden(-60, 170) + recht(10, -200, 120, 199, '#f1ede4', TINTE, 0) + recht(52, -196, 36, 194, '#fff', GRAU, 0)
    for y in range(8):
        s += ''.join(recht(x, -190 + 24 * y, 13, 14, '#cfd8e2', GRAU, 1, 1) for x in (18, 34, 94, 110)) if y < 7 else ''
    s += recht(20, -214, 100, 14, '#aab4bf', TINTE, 1) + linie(70, -207, 70, -62, TINTE, 1.8) + kreis(70, -207, 5, FLAECHE) + recht(55, -62, 30, 38, HOLZ, TINTE, 2, 2) + linie(70, -62, 70, -24, GRAU, 1.2)
    s += pfeil(148, -34, 0, -46, GRUEN, 2.2) + zeichen(156, -52, 'v', '', 'start', GRUEN)
    s += mass_senkrecht(-8, -184, -24, '90.0 m') + linie(-1, -184, 52, -184, FEIN, 1, STRICH) + linie(-1, -24, 55, -24, FEIN, 1, STRICH)
    return svg(s, -72, -220, 178, 14, 'Ein Lift hängt in einem Hochhaus an einem Seil und fährt 90.0 Meter nach oben. Nicht massstäblich.')


def drohne(x, y, farbe='#8fa3b5'):
    s = linie(x - 24, y, x + 24, y, TINTE, 3) + recht(x - 10, y - 5, 20, 11, farbe, TINTE, 3) + ''.join(linie(x + k, y, x + k, y - 8, TINTE, 2) + linie(x + k - 13, y - 8, x + k + 13, y - 8, GRAU, 2.4) for k in (-23, 23))
    return s + recht(x - 9, y + 8, 18, 14, HOLZ, TINTE, 1, 1.3) + linie(x - 6, y + 5, x - 6, y + 9, TINTE, 1.4) + linie(x + 6, y + 5, x + 6, y + 9, TINTE, 1.4)


def f_daecher():
    s = boden(-10, 334) + recht(0, -54, 66, 53, '#f1ede4', TINTE, 0) + recht(258, -54, 66, 53, '#f1ede4', TINTE, 0)
    s += ''.join(recht(x + k, -44 + 20 * j, 12, 12, '#cfd8e2', GRAU, 1, 1) for x in (8, 266) for k in (0, 19, 38) for j in (0, 1))
    s += drohne(33, -78) + drohne(291, -78, '#c9824f') + ''.join(linie(x, -54, x + d, -62, TINTE, 1.6) for x, d in ((24, 5), (42, -5), (282, 5), (300, -5))) + tempo(68, -80, 48, '1') + links(256, -80, 40, '2')
    s += text(33, -104, 'Drohne 1', gr=13) + text(291, -104, 'Drohne 2', gr=13) + linie(33, 2, 33, 14, GRAU, 1.2) + linie(291, 2, 291, 14, GRAU, 1.2) + mass(33, 291, 22, '900 m')
    return svg(s, -14, -120, 338, 50, 'Auf den Dächern zweier Gebäude steht je eine Lieferdrohne. Die Startplätze sind 900 Meter voneinander entfernt, die Drohnen fliegen aufeinander zu. Nicht massstäblich.')


def f_staffel():
    s = f'<rect x="-12" y="0" width="340" height="12" fill="#e6c3b4"/>' + linie(-12, 0, 328, 0, TINTE, 1.8) + mensch(40, 0, 'rennt') + mensch(236, 0, 'rennt', farbe='#8d6a4a')
    s += linie(62, -57, 75, -53, ROT, 4.5, ' stroke-linecap="round"') + tempo(84, -52, 54, '1') + tempo(272, -52, 34, '2') + text(40, -98, 'Läuferin 1', gr=13) + text(242, -98, 'Läuferin 2', gr=13)
    s += linie(40, 14, 40, 26, GRAU, 1.2) + linie(236, 14, 236, 26, GRAU, 1.2) + mass(40, 236, 30, '') + zeichen(138, 50, 'd', '', 'middle')
    return svg(s, -18, -114, 330, 58, 'Staffellauf: Läuferin 1 mit dem Stab rennt nach rechts, im Abstand d vor ihr startet Läuferin 2.')


def f_rampe():
    winkel, L = 7, 316
    brett = linie(-26, -13, 26, -13, '#8d6a4a', 5, ' stroke-linecap="round"') + zug([(26, -13), (34, -18)], '#8d6a4a', 5, STRICHMANN) + zug([(-26, -13), (-34, -18)], '#8d6a4a', 5, STRICHMANN)
    brett += ''.join(linie(x, -12, x, -5, GRAU, 3) + kreis(x, -5, 5, '#d9a441') for x in (-17, 17))
    s = keil(winkel, L, unten=12) + gedreht(0, 0, winkel, verschoben(76, 0, brett) + pfeil(118, -13, 54, 0, GRUEN, 2.2) + zeichen(144, -21, 'v', '0', 'middle', GRUEN))
    return svg(s, -8, -62, 322, 18, 'Ein Rollbrett rollt eine schwach geneigte Rampe hinauf.')


def f_lichtschranken():
    winkel, L = 6, 330
    s = keil(winkel, L, '#eef4f8', 34)
    innen = ''
    for i, x in enumerate((292, 174, 56)):                       # Pfosten 1 bis 3, der Schlitten fährt hangabwärts nach links
        innen += linie(x, 0, x, -54, GRAU, 4) + recht(x - 6, -62, 12, 10, ROT, TINTE, 2, 1.2) + text(x, -68, str(i + 1), gr=14, mehr=' font-weight="600"')
    for a, e in ((56, 174), (174, 292)):
        innen += linie(a, 12, e, 12, TINTE, 1.2) + ''.join(spitze(p, 12, q, 8, TINTE) for p, q in ((a, math.pi), (e, 0))) + ''.join(linie(p, 5, p, 19, TINTE, 1.2) for p in (a, e)) + text((a + e) / 2, 29, '10.0 m')
    schlitten = zug([(0, -2), (46, -2), (54, -9)], TINTE, 3, STRICHMANN) + recht(4, -15, 42, 5, HOLZ, TINTE, 2, 1.4) + linie(11, -11, 11, -2, GRAU, 2.4) + linie(39, -11, 39, -2, GRAU, 2.4)
    innen += f'<g transform="translate(286 0) scale(-1 1)">{schlitten}</g>' + pfeil(222, -10, -30, 0, GRUEN, 2.2) + zeichen(207, -18, 'v', '', 'middle', GRUEN)
    s += gedreht(0, 0, winkel, innen)
    return svg(s, -8, -118, 334, 40, 'Ein leerer Schlitten fährt einen schwach geneigten Hang hinunter und passiert drei Lichtschranken im Abstand von je 10.0 Metern.')


# ── Ausgangsfiguren zu C ──────────────────────────────────────────────────────────────────────────
def f_falltest():
    s = boden(-10, 210) + recht(20, -10, 160, 9, '#aab4bf') + recht(34, -196, 9, 186, GRAU, TINTE, 1, 1.2) + recht(34, -196, 92, 8, GRAU, TINTE, 1, 1.2) + recht(24, -16, 29, 6, GRAU, TINTE, 1, 1.2)
    s += recht(104, -188, 22, 12, '#aab4bf') + linie(107, -176, 107, -164, TINTE, 2.6) + linie(123, -176, 123, -164, TINTE, 2.6) + recht(109, -174, 12, 26, TINTE, TINTE, 2.5) + recht(111, -171, 8, 19, '#cfd8e2', '#cfd8e2', 1, 0)
    s += linie(126, -148, 158, -148, FEIN, 1, STRICH) + mass_senkrecht(150, -148, -10, '') + text(162, -74, '1.80 m', 'start') + text(136, -166, 'Smartphone', 'start', gr=13) + text(100, 20, 'Stahlplatte', gr=13)
    return svg(s, -14, -206, 218, 28, 'Prüfstand: Ein Greifer an einem Ständer hält ein Smartphone 1.80 Meter über einer Stahlplatte.')


def f_brunnen():
    unten, oben, mitte = -46, -214, 100
    s = boden(-10, 236) + f'<path d="M12 -34 H188 L178 -1 H22 Z" fill="#d9d6cf" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/>' + recht(6, -40, 188, 8, '#e6e1d8', TINTE, 2, 1.6)
    s += recht(mitte - 7, unten, 14, 7, GRAU, TINTE, 1, 1.4)
    for r, breit in ((-1, 30), (1, 30), (-1, 17), (1, 17)):                                          # Wasser, das neben dem Strahl zurückfällt
        s += f'<path d="M{mitte} {oben} C{mitte + r * breit * 0.7} {oben - 3} {mitte + r * breit} {oben + 60} {mitte + r * (breit + 4)} -41" fill="none" stroke="#a9cbdc" stroke-width="2.2" stroke-dasharray="7 6" stroke-linecap="round"/>'
    s += f'<path d="M{mitte - 3.5} {unten} L{mitte - 5} {oben + 8} Q{mitte} {oben - 7} {mitte + 5} {oben + 8} L{mitte + 3.5} {unten} Z" fill="#cfe3ee" stroke="#7fa8bd" stroke-width="1.5" stroke-linejoin="round"/>'
    s += pfeil(mitte + 60, unten, 0, -50, GRUEN, 2.2) + zeichen(mitte + 68, unten - 28, 'v', '0', 'start', GRUEN) + linie(mitte + 9, unten, mitte + 74, unten, FEIN, 1, STRICH)
    s += mass_senkrecht(32, oben, unten, '4.5 m') + linie(39, oben, mitte - 4, oben, FEIN, 1, STRICH) + linie(39, unten, mitte - 9, unten, FEIN, 1, STRICH) + text(mitte, -14, 'Becken', gr=13)
    return svg(s, -36, -230, 232, 14, 'Springbrunnen: Aus einer Düse im Becken schiesst Wasser senkrecht nach oben, bis 4.5 Meter über die Düse.')


def f_balkon():
    s = boden(-10, 236) + recht(172, -226, 56, 225, '#f1ede4', TINTE, 0) + recht(186, -196, 30, 72, '#cfd8e2', GRAU, 0, 1.4) + recht(186, -78, 30, 40, '#cfd8e2', GRAU, 0, 1.4)
    s += recht(108, -121, 64, 7, '#aab4bf', TINTE, 0) + linie(172, -88, 140, -114, GRAU, 4) + mensch(134, -121, 'zeigt', -1, 0.8, '#8d6a4a')
    s += ''.join(linie(x, -121, x, -151, TINTE, 1.6) for x in range(110, 172, 10)) + linie(108, -152, 172, -152, TINTE, 2.6)
    s += mensch(92, 0, 'wirft', gross=0.8) + kreis(102, -78, 5.5, '#e08a1e') + pfeil(102, -90, 0, -46, GRUEN, 2.2) + zeichen(94, -112, 'v', '0', 'end', GRUEN)
    s += mass_senkrecht(36, -169, -72, '2.5 m') + linie(43, -169, 108, -169, FEIN, 1, STRICH) + linie(43, -72, 94, -72, FEIN, 1, STRICH)
    return svg(s, -34, -234, 240, 14, 'Eine Person wirft eine Orange senkrecht nach oben. Auf dem Balkon darüber streckt eine zweite Person die Hand aus, 2.5 Meter über der Abwurfstelle.')


def f_klippe():
    s = f'<rect x="96" y="-14" width="170" height="34" fill="#cfe3ee"/>' + linie(96, -14, 266, -14, '#7fa8bd', 1.8)
    s += vieleck([(-60, 20), (-60, -166), (84, -166), (94, -150), (88, -118), (98, -84), (90, -50), (100, -14), (104, 20)], '#c9c2b4') + ''.join(zug(p, '#a39a88', 1.2) for p in ([(-40, -120), (-6, -112), (24, -122)], [(10, -70), (44, -62), (78, -72)], [(-46, -34), (-10, -28), (20, -38)]))
    s += mensch(74, -166, 'zeigt', gross=0.5) + kreis(104, -198, 4, GRAU) + pfeil(104, -208, 0, -34, GRUEN, 2.2) + zeichen(112, -218, 'v', '0', 'start', GRUEN)
    s += mass_senkrecht(150, -198, -14, '') + text(161, -100, '14.0 m', 'start') + linie(110, -198, 143, -198, FEIN, 1, STRICH) + text(206, 10, 'Meer', gr=13)
    return svg(s, -64, -252, 270, 24, 'Eine Person steht auf einer Klippe am Meer und wirft einen Stein senkrecht nach oben. Die Abwurfstelle liegt 14.0 Meter über dem Wasser. Der Stein fällt neben der Klippe hinunter.')


def f_fallmessung():
    s = boden(-10, 246) + recht(30, -230, 8, 222, GRAU, TINTE, 1, 1.2) + recht(160, -230, 8, 222, GRAU, TINTE, 1, 1.2) + recht(14, -9, 170, 8, GRAU, TINTE, 1, 1.2) + recht(30, -230, 138, 7, GRAU, TINTE, 1, 1.2) + recht(98, -223, 14, 10, '#aab4bf') + kreis(105, -206, 7, '#aab4bf')
    for y, n in ((-104, '1'), (-34, '2')):
        s += recht(38, y - 3, 32, 6, '#aab4bf', TINTE, 1, 1.2) + recht(68, y - 6, 10, 12, ROT, TINTE, 2, 1.2) + linie(78, y, 132, y, ROT, 1.4, STRICH) + recht(142, y - 3, 18, 6, '#aab4bf', TINTE, 1, 1.2) + recht(132, y - 6, 10, 12, ROT, TINTE, 2, 1.2)
        s += text(20, y + 5, n, mehr=' font-weight="600"')
    s += mass_senkrecht(190, -104, -34, '') + text(201, -64, '0.60 m', 'start') + text(92, -202, 'Kugel', 'end', gr=13)
    return svg(s, -14, -238, 252, 14, 'Ein Magnet oben an einem Gestell hält eine Stahlkugel. Darunter sind zwei Lichtschranken im Abstand von 0.60 Metern befestigt.')


# ── Ausgangsfiguren zu D ──────────────────────────────────────────────────────────────────────────
def f_mauer():
    s = boden(-54, 236) + recht(0, -120, 96, 119, '#d9d6cf', TINTE, 0)
    s += ''.join(linie(0, y, 96, y, '#b8b0a0', 1) for y in range(-100, -10, 20)) + ''.join(linie(x + 12 * (k % 2), -120 + 20 * k, x + 12 * (k % 2), min(-3, -100 + 20 * k), '#b8b0a0', 1) for k in range(6) for x in (12, 36, 60, 80))
    s += recht(-4, -127, 104, 8, '#aab4bf', TINTE, 1) + kreis(94, -133, 5.5, '#8d6a4a') + pfeil(103, -133, 50, 0, GRUEN, 2.2) + zeichen(129, -141, 'v', '0', 'middle', GRUEN) + text(91, -146, '1', gr=14, mehr=' font-weight="600"')
    s += recht(12, -131, 34, 5, GRAU, TINTE, 1, 1.2) + recht(26, -170, 6, 40, GRAU, TINTE, 1, 1.2) + recht(-30, -170, 62, 6, GRAU, TINTE, 1, 1.2)                               # Halter auf der Mauer
    s += recht(-34, -164, 20, 10, '#aab4bf', TINTE, 1, 1.4) + zug([(-32, -154), (-32, -138), (-29.5, -130)], TINTE, 2.6, STRICHMANN) + zug([(-16, -154), (-16, -138), (-18.5, -130)], TINTE, 2.6, STRICHMANN) + kreis(-24, -133, 5.5, '#8d6a4a')
    s += text(-43, -128, '2', gr=14, mehr=' font-weight="600"')
    return svg(s, -58, -178, 240, 14, 'Eine Mauer. Stein 1 liegt oben an der rechten Kante und wird waagrecht nach rechts gestossen. Links hält ein Greifer Stein 2 auf derselben Höhe neben der Mauer.')


def f_foerderband():
    s = boden(-10, 300) + ''.join(linie(x, -122, x + d, -1, GRAU, 5) for x, d in ((24, -10), (24, 10), (150, -10), (150, 10)))
    s += recht(4, -138, 174, 22, '#d5dbe2', TINTE, 11, 2.4) + ''.join(kreis(x, -127, 8, '#fff', TINTE, 1.4) for x in (15, 53, 91, 129, 167))
    s += ''.join(kreis(x, -141 - h_, 3.4, '#a39a88', TINTE, 0.9) for x, h_ in ((40, 0), (47, 0), (54, 0), (47, 5), (62, 0), (69, 0), (76, 0), (70, 5), (92, 0), (99, 0), (106, 0), (99, 5), (120, 0), (127, 0), (134, 0), (128, 5), (150, 0), (157, 0), (164, 0), (157, 5)))
    s += kreis(181, -139, 3.4, '#a39a88', TINTE, 0.9) + pfeil(190, -138, 44, 0, GRUEN, 2.2) + zeichen(212, -146, 'v', '0', 'middle', GRUEN)
    s += mass_senkrecht(250, -138, -1, '') + text(261, -64, '2.4 m', 'start') + text(90, -156, 'Kies', gr=13)
    return svg(s, -14, -172, 308, 14, 'Ein waagrechtes Förderband trägt Kies nach rechts. Der Kies verlässt das Band 2.4 Meter über dem Boden.')


def f_bogen():
    s = boden(-12, 322) + mensch(24, 0, 'zeigt', gross=1.0)
    s += f'<path d="M46 -98 Q66 -60 46 -22" fill="none" stroke="#8d6a4a" stroke-width="3.4" stroke-linecap="round"/>' + zug([(46, -98), (46, -22)], TINTE, 1)
    s += linie(96, -60, 130, -60, TINTE, 2) + spitze(136, -60, 0, 9, TINTE) + linie(96, -60, 90, -65, ROT, 2) + linie(96, -60, 90, -55, ROT, 2) + linie(142, -60, 288, -60, FEIN, 1.2, STRICH) + linie(56, -60, 88, -60, FEIN, 1.2, STRICH)
    s += linie(300, -44, 288, -1, GRAU, 4) + linie(300, -44, 314, -1, GRAU, 4) + recht(292, -92, 13, 78, HOLZ, TINTE, 2) + ''.join(recht(289, y, 3.5, h_, f, f, 0, 0) for y, h_, f in ((-88, 70, '#fff'), (-78, 50, BLAU), (-68, 30, ROT), (-59, 12, '#e8c33a'))) + linie(289, -88, 289, -18, TINTE, 1)
    s += kreis(289, -34, 3, TINTE) + mass_senkrecht(270, -60, -34, '') + text(260, -42, '0.80 m', 'end') + linie(56, 2, 56, 14, GRAU, 1.2) + linie(289, 2, 289, 14, GRAU, 1.2) + mass(56, 289, 22, '30.0 m')
    s += pfeil(146, -72, 48, 0, GRUEN, 2.2) + zeichen(170, -80, 'v', '0', 'middle', GRUEN)
    return svg(s, -16, -112, 326, 48, 'Eine Bogenschützin schiesst waagrecht auf eine 30.0 Meter entfernte Zielscheibe. Der Pfeil trifft 0.80 Meter unterhalb der Abschusshöhe. Nicht massstäblich.')


def f_schlauch():
    a, x0, y0 = math.radians(42), 58, -15
    q = 7.6                                                                                          # Bildpunkte je Meter
    ort = lambda u: (x0 + 13.3766 * u * q, y0 - (12.0444 * u - G * u * u / 2) * q)
    s = f'<path d="M-14 0 H334 V14 H-14 Z" fill="#cfe0c4"/>' + linie(-14, 0, 334, 0, '#4f6b56', 2)
    s += f'<path d="M-14 -4 H{x0 - 28} Q{x0 - 18} -4 {x0 - 12} -7" fill="none" stroke="#4f6b56" stroke-width="7"/>'
    s += ''.join(zug([ort(2.545 * i / 60) for i in range(k, 61)], f, b, STRICHMANN) for k, f, b in ((0, '#a9cbdc', 7), (0, '#e3f0f6', 3.4)))
    ex, ey = ort(2.58)
    s += ''.join(linie(ex, -3, ex + dx, -3 - dy, '#7fa8bd', 1.8, ' stroke-linecap="round"') for dx, dy in ((-13, 7), (-6, 12), (6, 12), (14, 7)))
    s += linie(x0 - 5, y0 + 4, x0 - 11, 0, TINTE, 2.4) + linie(x0 - 5, y0 + 4, x0 + 2, 0, TINTE, 2.4) + gedreht(x0, y0, 42, vieleck([(-17, -4.5), (-6, -4.5), (1, -3), (1, 3), (-6, 4.5), (-17, 4.5)], '#c9543f'))
    s += pfeil(x0 + 3 * math.cos(a), y0 - 3 * math.sin(a), 78 * math.cos(a), -78 * math.sin(a), GRUEN, 2.4) + zeichen(x0 + 48, -76, 'v', '0', 'end', GRUEN) + linie(x0 + 4, y0, x0 + 76, y0, TINTE, 1, STRICH)
    s += f'<path d="M{z(x0 + 48)} {y0} A48 48 0 0 0 {z(x0 + 48 * math.cos(a))} {z(y0 - 48 * math.sin(a))}" fill="none" stroke="{TINTE}" stroke-width="1.3"/>' + text(x0 + 54, -22, '42°', 'start')
    return svg(s, -18, -98, 338, 18, 'Aus der Düse eines Schlauchs am Boden spritzt Wasser schräg nach oben, unter 42 Grad zur Waagrechten. Der Strahl steigt, fällt und trifft weiter rechts auf den Rasen.')


def f_rutsche():
    a = math.radians(20)
    x, y = 150, -72
    s = f'<rect x="60" y="0" width="230" height="30" fill="#cfe3ee"/>' + linie(60, 0, 290, 0, '#7fa8bd', 1.8) + recht(-14, -8, 74, 38, '#d9d6cf', TINTE, 0)
    p = lambda d, n=0: (x - d * math.cos(a) - n * math.sin(a), y - d * math.sin(a) - n * math.cos(a))
    s += linie(*p(156), p(156)[0], -8, GRAU, 6) + linie(*p(78), p(78)[0], 28, GRAU, 6)
    s += vieleck([p(166), p(0), p(0, 9), p(166, 9)], '#8fa3b5')
    s += pfeil(x + 6, y + 0.5, 58 * math.cos(a), 58 * math.sin(a), GRUEN, 2.4) + zeichen(x + 62, y + 12, 'v', '0', 'start', GRUEN) + linie(x, y, x + 66, y, TINTE, 1, STRICH)
    s += f'<path d="M{z(x + 40)} {z(y)} A40 40 0 0 1 {z(x + 40 * math.cos(a))} {z(y + 40 * math.sin(a))}" fill="none" stroke="{TINTE}" stroke-width="1.3"/>' + text(x + 36, y - 6, '20°')
    s += mass_senkrecht(138, y, 0, '1.20 m') + text(230, 20, 'Wasser', gr=13)
    return svg(s, -18, -146, 294, 34, 'Eine Wasserrutsche endet 1.20 Meter über dem Wasser. Sie ist dort unter 20 Grad nach unten geneigt.')


def f_zaun():
    a = math.radians(50)
    s = boden(-10, 296) + mensch(22, 0, 'rennt', gross=0.75) + kreis(56, -6, 6, '#fff')
    s += pfeil(60, -11, 62 * math.cos(a), -62 * math.sin(a), GRUEN, 2.4) + zeichen(108, -60, 'v', '0', 'start', GRUEN) + linie(63, -6, 118, -6, TINTE, 1, STRICH)
    s += f'<path d="M{z(56 + 42)} -6 A42 42 0 0 0 {z(56 + 42 * math.cos(a))} {z(-6 - 42 * math.sin(a))}" fill="none" stroke="{TINTE}" stroke-width="1.3"/>' + text(102, -22, '50°', 'start')
    s += linie(222, -74, 222, 0, GRAU, 5) + ''.join(linie(218, y, 226, y, TINTE, 1.2) for y in range(-70, 0, 7)) + mass_senkrecht(244, -74, -1, '') + text(255, -32, '3.0 m', 'start')
    s += linie(56, 2, 56, 14, GRAU, 1.2) + linie(222, 2, 222, 14, GRAU, 1.2) + mass(56, 222, 22, '10.0 m') + text(222, -84, 'Zaun', gr=13)
    return svg(s, -14, -104, 302, 48, 'Ein Kind schiesst einen Ball unter 50 Grad schräg nach oben. 10.0 Meter weiter steht ein 3.0 Meter hoher Zaun.')


# ── Ausgangsfiguren zu E ──────────────────────────────────────────────────────────────────────────
def f_schiff():
    s = f'<rect x="-14" y="0" width="344" height="24" fill="#cfe3ee"/>' + linie(-14, 0, 330, 0, '#7fa8bd', 1.8)
    s += f'<path d="M4 -34 H292 Q284 -2 262 12 H22 Q8 4 4 -34 Z" fill="#8fa3b5" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/>' + recht(30, -78, 66, 44, '#f1ede4', TINTE, 2) + ''.join(recht(x, -68, 14, 14, '#cfd8e2', GRAU, 1, 1.2) for x in (37, 56, 75))
    s += linie(100, -54, 292, -54, GRAU, 2) + ''.join(linie(x, -54, x, -34, GRAU, 1.6) for x in range(100, 293, 24)) + mensch(178, -34, 'zeigt', gross=0.62) + recht(192, -76, 20, 3, '#aab4bf', TINTE, 1, 1) + recht(199, -84, 6, 8, '#cfe3ee', TINTE, 1, 1)
    s += pfeil(222, -74, 32, 0, GRUEN, 2.2) + zeichen(236, -85, 'v', 'K', 'middle', GRUEN) + pfeil(246, -16, 74, 0, GRUEN, 2.2) + zeichen(302, -28, 'v', 'S', 'start', GRUEN)
    return svg(s, -18, -104, 338, 28, 'Ein Flussschiff fährt nach rechts. Auf dem offenen Deck geht ein Kellner mit einem Tablett nach vorne.')


def f_gleitschirm():
    s = f'<path d="M-10 -190 L30 -176 L58 -120 L96 -84 L130 -30 L176 0 H-10 Z" fill="#d9d6cf" stroke="{GRAU}" stroke-width="1.8" stroke-linejoin="round"/>' + boden(176, 324)
    s += f'<path d="M96 -206 Q138 -238 180 -206 Q174 -200 168 -204 Q138 -222 108 -204 Q102 -200 96 -206 Z" fill="{ORANGE}" stroke="{TINTE}" stroke-width="1.4" stroke-linejoin="round"/>'
    s += ''.join(linie(x, y, 138, -160, GRAU, 1) for x, y in ((100, -204), (120, -211), (138, -214), (156, -211), (176, -204))) + kreis(138, -156, 5.5, GRAU, GRAU) + zug([(137, -150), (132, -136), (150, -132)], GRAU, 8, STRICHMANN) + zug([(150, -132), (158, -126)], GRAU, 4, STRICHMANN)
    s += pfeil(170, -150, 82, 82 * 1.2 / 9.5, GRUEN, 2.4) + zeichen(212, -156, 'v', '', 'middle', GRUEN) + linie(232, -4, 268, -4, ROT, 5) + text(250, 20, 'Landeplatz', gr=13)
    return svg(s, -14, -240, 328, 28, 'Ein Gleitschirm fliegt schwach nach unten geneigt vom Berg weg in Richtung eines Landeplatzes im Tal.')


def f_paddel():
    s = recht(-10, -170, 320, 172, '#cfe3ee', '#cfe3ee', 0, 0) + recht(-10, -190, 320, 26, '#cfe0c4', '#cfe0c4', 0, 0) + recht(-10, 0, 320, 26, '#cfe0c4', '#cfe0c4', 0, 0) + linie(-10, -164, 310, -164, '#4f6b56', 1.8) + linie(-10, 0, 310, 0, '#4f6b56', 1.8)
    s += ''.join(pfeil(x, y, 40 * 0.8, 0, '#7fa8bd', 1.8) for x, y in ((20, -130), (20, -76), (20, -28), (190, -130), (190, -76), (250, -28))) + zeichen(37, -87, 'v', 'F', 'middle', '#1f5fa8')
    s += f'<path d="M110 -2 Q102 -16 104 -28 Q106 -40 110 -44 Q114 -40 116 -28 Q118 -16 110 -2 Z" fill="{HOLZ}" stroke="{TINTE}" stroke-width="1.5"/>' + kreis(110, -22, 5.5, GRAU, GRAU) + linie(116, -36, 125, -14, '#8d6a4a', 2.4)
    s += pfeil(110, -50, 0, -60, GRUEN, 2.4) + zeichen(118, -84, 'v', 'P', 'start', GRUEN) + mass_senkrecht(290, -164, 0, '') + text(281, -78, '90 m', 'end') + text(60, 18, 'Startufer', gr=13)
    return svg(s, -14, -194, 314, 30, 'Fluss von oben, er strömt nach rechts und ist 90 Meter breit. Eine Person auf einem Paddelbrett startet am unteren Ufer und hält genau quer zum Fluss.')


def zugkette(n, laenge, farbe, spitz=True):
    """Zug von der Seite, Räder auf y = 0, Spitze rechts."""
    s = ''
    for i in range(n):
        x = i * (laenge + 4)
        if i == n - 1 and spitz:
            s += f'<path d="M{x} -5 V-28 H{x + laenge - 14} Q{x + laenge} -24 {x + laenge + 4} -5 Z" fill="{farbe}" stroke="{TINTE}" stroke-width="1.5" stroke-linejoin="round"/>'
        else:
            s += recht(x, -28, laenge, 23, farbe, TINTE, 2, 1.5)
        s += ''.join(recht(x + 6 + 11 * k, -23, 7, 8, '#fff', GRAU, 1, 0.9) for k in range((laenge - 14) // 11)) if spitz else ''
        s += linie(x + laenge, -9, x + laenge + 4, -9, TINTE, 2) if i < n - 1 else ''
        s += kreis(x + 10, -4, 4, FLAECHE, TINTE, 1.4) + kreis(x + laenge - 10, -4, 4, FLAECHE, TINTE, 1.4)
    return s


def f_zuege():
    s = linie(-10, 0, 330, 0, GRAU, 3) + linie(-10, 62, 330, 62, GRAU, 3)
    s += verschoben(4, 0, zugkette(3, 40, '#8d8069', False)) + verschoben(136, 0, zugkette(1, 44, '#c9824f'))
    s += verschoben(4, 62, zugkette(2, 44, ROT)) + tempo(196, -14, 48, 'G') + tempo(112, 48, 72, 'P') + text(92, -38, 'Güterzug, 400 m', gr=13) + text(50, 82, 'Personenzug, 200 m', 'middle', gr=13)
    return svg(s, -18, -56, 334, 90, 'Zwei Züge auf parallelen Gleisen fahren nach rechts, ein Güterzug von 400 Metern Länge und ein schnellerer Personenzug von 200 Metern Länge. Nicht massstäblich.')


def f_storch():
    s = linie(150, 0, 150, 176, FEIN, 1.4, STRICH) + text(158, 172, 'Ziel im Süden', 'start', gr=13) + kreis(150, 176, 3.5, TINTE)
    s += verschoben(150, 14, f'<path d="M0 -13 L4 -2 L4 9 L0 17 L-4 9 L-4 -2 Z" fill="#fff" stroke="{TINTE}" stroke-width="1.4"/><path d="M-3 -4 Q-20 -14 -42 -5 Q-24 2 -4 7 Z M3 -4 Q20 -14 42 -5 Q24 2 4 7 Z" fill="#fff" stroke="{TINTE}" stroke-width="1.4" stroke-linejoin="round"/><path d="M-42 -5 Q-32 0 -20 3 L-22 -4 Z M42 -5 Q32 0 20 3 L22 -4 Z" fill="{TINTE}"/><path d="M0 16 L-1.6 18 L0 28 L1.6 18 Z" fill="{ROT}"/>')
    s += ''.join(pfeil(x, y, 42, 0, '#1f5fa8', 2) for x, y in ((20, 60), (20, 96), (20, 132))) + zeichen(42, 49, 'v', 'W', 'middle', '#1f5fa8')
    s += linie(272, 48, 272, 6, TINTE, 1.6) + spitze(272, 2, -math.pi / 2, 10, TINTE) + text(272, -6, 'N', mehr=' font-weight="600"')
    return svg(s, 0, -24, 292, 188, 'Ein Storch von oben, der nach Süden fliegen will. Der Wind weht von Westen nach Osten, in der Figur nach rechts.')


def f_regen():
    s = ''.join(linie(x, y, x, y + 16, '#7fa8bd', 1.8) for x in range(4, 326, 23) for y in range(-168 + (x * 7) % 19, -24, 42) if not 40 < x < 190 and not (190 < x < 275 and y > -82) and not (285 < x < 326 and y > -150) or y < -140 and x < 285)
    s += boden(-10, 330) + verschoben(36, 0, VELO, 0.8) + tempo(204, -50, 60, 'V') + pfeil(292, -150, 0, 66, '#1f5fa8', 2.4) + f'<g stroke="#fff" stroke-width="5" paint-order="stroke">{zeichen(300, -112, "v", "R", "start", "#1f5fa8")}</g>'
    return svg(s, -14, -176, 332, 14, 'Eine Person fährt auf einem Velo nach rechts. Der Regen fällt senkrecht.')


# ── Ausgangsfiguren zu F ──────────────────────────────────────────────────────────────────────────
def flugpfeil(was):
    """Modellflugzeug im Gegenuhrzeigersinn bei 40°: Richtung aus eng benachbarten Orten; Pfeil 1 zum Mittelpunkt, dann im Uhrzeigersinn."""
    w0, d = math.radians(40), 1e-4
    p, q, r_ = ((math.cos(w0 + x), math.sin(w0 + x)) for x in (-d, 0, d))
    x, y = (r_[0] - p[0], r_[1] - p[1]) if was == 'v' else (p[0] - 2 * q[0] + r_[0], p[1] - 2 * q[1] + r_[1])
    dreh = (math.degrees(math.atan2(-q[1], -q[0]) - math.atan2(y, x))) % 360
    return f'Pfeil {round(dreh / 90) % 4 + 1}'


def f_fessel():
    r, w0 = 104, math.radians(40)
    x, y = r * math.cos(w0), -r * math.sin(w0)
    s = f'<circle cx="0" cy="0" r="{r}" fill="#eef4ea" stroke="{GRAU}" stroke-width="1.4"{STRICH}/>' + linie(6, -5, x, y, TINTE, 1.2) + kreis(0, 0, 7, GRAU, GRAU) + text(-2, 25, 'Person', gr=13)
    flieger = f'<path d="M20 0 L14 -3.5 L-18 -2.5 V2.5 L14 3.5 Z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.2"/>' + recht(-2, -20, 9, 40, '#c9543f', TINTE, 2, 1.2) + recht(-19, -8, 5, 16, '#c9543f', TINTE, 1, 1.2) + linie(21, -7, 21, 7, TINTE, 2)
    s += f'<g transform="translate({z(x)} {z(y)}) rotate(-130)">{flieger}</g>'
    for k in range(4):
        u = w0 + math.pi - k * math.pi / 2
        dx, dy = math.cos(u), -math.sin(u)
        s += pfeil(x + 26 * dx, y + 26 * dy, 32 * dx, 32 * dy, TINTE, 2.4)
        s += kreis(x + 69 * dx, y + 69 * dy, 9, '#fff', TINTE, 1.3) + text(x + 69 * dx, y + 69 * dy + 5, str(k + 1), gr=13)
    s += f'<path d="M{z(-r * math.cos(0.5) + 12)} {z(-r * math.sin(0.5))} A{r - 12} {r - 12} 0 0 0 {z(-(r - 12) * math.cos(0.5))} {z((r - 12) * math.sin(0.5))}" fill="none" stroke="{GRUEN}" stroke-width="2.2"/>' + spitze(-(r - 12) * math.cos(0.5), (r - 12) * math.sin(0.5), math.pi / 2 - 0.5, 10, GRUEN)
    return svg(s, -112, -150, 158, 112, 'Ein Modellflugzeug kreist an einer Leine im Gegenuhrzeigersinn um eine Person, von oben gesehen. Vier nummerierte Pfeile gehen vom Flugzeug aus: 1 zum Mittelpunkt, 2, 3 vom Mittelpunkt weg und 4.')


def f_toepfer():
    s = boden(-20, 236) + recht(98, -60, 14, 59, GRAU, TINTE, 1, 1.4) + recht(66, -10, 78, 9, GRAU, TINTE, 2, 1.4) + recht(24, -72, 162, 12, '#aab4bf', TINTE, 3)
    s += f'<path d="M73 -72 Q58 -96 76 -122 Q80 -130 78 -138 H132 Q130 -130 134 -122 Q152 -96 137 -72 Z" fill="#c9824f" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/><ellipse cx="105" cy="-138" rx="27" ry="5" fill="#8d5a32" stroke="{TINTE}" stroke-width="1.4"/>'
    s += linie(105, -160, 105, -14, TINTE, 1, ' stroke-dasharray="8 3 2 3"') + kreis(186, -77, 4.5, ROT, ROT) + text(194, -84, 'Farbtupfer', 'start', gr=13)
    s += linie(105, -58, 105, -36, GRAU, 1) + linie(186, -58, 186, -36, GRAU, 1) + linie(109, -42, 182, -42, TINTE, 1.2) + spitze(105, -42, math.pi, 8, TINTE) + spitze(186, -42, 0, 8, TINTE) + text(148, -24, '12.0 cm')
    s += f'<path d="M80 -156 A25 7 0 0 0 130 -156" fill="none" stroke="{GRUEN}" stroke-width="2.2"/>' + spitze(131, -160, -1.1, 10, GRUEN)
    return svg(s, -24, -172, 262, 14, 'Eine Töpferscheibe von der Seite mit einem Krug in der Mitte. Am Rand der Scheibe, 12.0 Zentimeter von der Drehachse entfernt, klebt ein Farbtupfer.')


def f_eisbahn():
    r = 74
    s = f'<path d="M210 {-r - 16} H96 A{r + 16} {r + 16} 0 0 0 96 {r + 16} H210 V{r - 16} H96 A{r - 16} {r - 16} 0 0 1 96 {-r + 16} H210 Z" fill="#e4eff5" stroke="{GRAU}" stroke-width="1.6"/>'
    s += f'<path d="M210 {-r} H96 A{r} {r} 0 0 0 96 {r} H210" fill="none" stroke="{BLAU}" stroke-width="1.6"{STRICH}/>' + kreis(96, 0, 3, TINTE) + linie(96, 0, 96 - r * math.cos(0.5), -r * math.sin(0.5), TINTE, 1.3) + text(105, 5, '26.0 m', 'start')
    s += f'<g transform="translate(150 {-r}) rotate(180)"><ellipse cx="0" cy="0" rx="10" ry="6" fill="{GRAU}"/><circle cx="7" cy="0" r="4.6" fill="#c9543f"/></g>' + pfeil(134, -r, -42, 0, GRUEN, 2.4) + zeichen(114, -r - 22, 'v', '', 'middle', GRUEN)
    return svg(s, -2, -r - 40, 218, r + 24, 'Ende einer Eisschnelllaufbahn von oben: ein Halbkreis mit dem Radius 26.0 Meter zwischen zwei Geraden. Eine Läuferin kommt auf der Geraden an.')


def f_riemen():
    a, b, d = 24, 72, 176
    w0 = math.acos((b - a) / d)                                    # Berührpunkte der gemeinsamen Tangenten
    p = lambda cx, r, v: (cx - r * math.cos(w0), v * r * math.sin(w0))
    s = kreis(0, 0, a, '#d5dbe2') + kreis(d, 0, b, '#d5dbe2') + ''.join(kreis(x, 0, 5, TINTE) for x in (0, d))
    (x1, y1), (x2, y2) = p(0, a, 1), p(d, b, 1)
    s += f'<path d="M{z(x1)} {z(y1)} A{a} {a} 0 0 1 {z(x1)} {z(-y1)} L{z(x2)} {z(-y2)} A{b} {b} 0 1 1 {z(x2)} {z(y2)} Z" fill="none" stroke="{TINTE}" stroke-width="4.5" stroke-linejoin="round"/>'
    s += linie(0, 0, 15, 15, TINTE, 1.3) + linie(d, 0, d + 50, 50, TINTE, 1.3) + text(0, 62, 'Motorscheibe', gr=13) + text(0, 80, '3.0 cm') + text(d + 8, 40, '9.0 cm', 'middle') + text(d, 98, 'Bohrspindel', gr=13)
    s += f'<path d="M-9 -12 A15 15 0 0 1 12 -9" fill="none" stroke="{GRUEN}" stroke-width="2.2"/>' + spitze(15, -4, 1.1, 8, GRUEN) + f'<path d="M{d - 34} -32 A47 47 0 0 1 {d + 34} -32" fill="none" stroke="{GRUEN}" stroke-width="2.2"/>' + spitze(d + 40, -26, 0.75, 10, GRUEN)
    return svg(s, -48, -84, d + 84, 106, 'Riemenantrieb von oben: Ein Riemen läuft um eine kleine Motorscheibe mit 3.0 Zentimeter Radius und eine grosse Scheibe mit 9.0 Zentimeter Radius.')


def f_astro():
    s = boden(-150, 210) + recht(-22, -60, 44, 59, '#aab4bf', TINTE, 2) + recht(-8, -92, 16, 32, GRAU, TINTE, 1, 1.4) + linie(0, -118, 0, -4, TINTE, 1, ' stroke-dasharray="8 3 2 3"')
    s += vieleck([(-116, -94), (-64, -94), (-8, -88), (8, -88), (136, -92), (136, -78), (8, -74), (-8, -74), (-64, -72), (-116, -72)], '#d5dbe2') + recht(-120, -104, 34, 42, GRAU, TINTE, 2, 1.4)
    s += recht(136, -112, 58, 56, '#fff', TINTE, 8, 2.2) + recht(158, -70, 32, 6, GRAU) + recht(184, -98, 6, 34, GRAU) + zug([(158, -58), (160, -74), (180, -74)], '#8fa3b5', 6, STRICHMANN) + zug([(180, -74), (179, -90)], '#8fa3b5', 8, STRICHMANN) + kreis(177, -101, 5.5, '#fff', TINTE, 1.4)
    s += linie(180, -118, 180, -144, GRAU, 1) + linie(0, -118, 0, -144, GRAU, 1) + linie(4, -136, 176, -136, TINTE, 1.2) + spitze(0, -136, math.pi, 8, TINTE) + spitze(180, -136, 0, 8, TINTE) + text(92, -143, '8.0 m')
    s += f'<path d="M-30 -108 A30 7 0 0 0 30 -108" fill="none" stroke="{GRUEN}" stroke-width="2.2"/>' + spitze(32, -112, -1.1, 10, GRUEN) + text(-104, -46, 'Gegengewicht', gr=13) + text(166, -38, 'Kabine', gr=13)
    return svg(s, -154, -162, 214, 14, 'Trainingszentrifuge von der Seite: Ein waagrechter Arm dreht sich um eine senkrechte Achse. Am Ende sitzt eine Person in einer Kabine, 8.0 Meter von der Achse entfernt.')


def f_halbkreis():
    i, a = 70, 84                                                  # 20 m und 24 m
    s = f'<path d="M0 {-a - 8} H96 M0 {a + 8} H96 M0 {-i + 8} H96 M0 {i - 8} H96" stroke="{GRAU}" stroke-width="2"/>'
    s = f'<path d="M96 {-a - 8} H0 A{a + 8} {a + 8} 0 0 0 0 {a + 8} H96 V{i - 8} H0 A{i - 8} {i - 8} 0 0 1 0 {-i + 8} H96 Z" fill="#d9d6cf" stroke="{GRAU}" stroke-width="1.6"/>'
    for r, f in ((i, BLAU), (a, ROT)):
        s += f'<path d="M96 {-r} H0 A{r} {r} 0 0 0 0 {r} H96" fill="none" stroke="{f}" stroke-width="2"{STRICH}/>'
    s += kreis(0, 0, 3, TINTE) + linie(0, 0, -i * math.cos(0.45), i * math.sin(0.45), BLAU, 1.4) + linie(0, 0, -a * math.cos(0.45), -a * math.sin(0.45), ROT, 1.4) + linie(0, -a - 8, 0, a + 8, '#fff', 1.4)
    s += kreis(0, 0, 3, TINTE) + text(6, 24, 'innen 20.0 m', 'start', farbe=BLAU, gr=13) + text(6, -14, 'aussen 24.0 m', 'start', farbe=ROT, gr=13)
    s += verschoben(68, -a, recht(-11, -5, 22, 10, ROT, TINTE, 3, 1.3) + recht(-5, -4, 8, 8, '#fff', TINTE, 1, 0.8)) + verschoben(68, -i, recht(-11, -5, 22, 10, BLAU, TINTE, 3, 1.3) + recht(-5, -4, 8, 8, '#fff', TINTE, 1, 0.8))
    return svg(s, -100, -a - 16, 112, a + 16, 'Eine halbkreisförmige Kehre von oben mit zwei möglichen Fahrlinien, innen mit 20.0 Metern Radius, aussen mit 24.0 Metern.')


# ── Ausgangsfiguren zu Anwendung und Zusatz ───────────────────────────────────────────────────────
def auto_oben(x, y, farbe):
    """Personenwagen von oben, fährt nach rechts, 64 Bildpunkte lang, Mitte bei (x, y)."""
    s = ''.join(recht(x + a, y + b, 11, 4, TINTE, TINTE, 1.5, 0.5) for a in (-22, 12) for b in (-16, 12)) + recht(x - 32, y - 14, 64, 28, farbe, TINTE, 8, 1.6)
    s += vieleck([(x + 7, y - 10), (x + 14, y - 11), (x + 14, y + 11), (x + 7, y + 10)], '#fff', GRAU, 1.1) + vieleck([(x - 17, y - 10), (x - 22, y - 10), (x - 22, y + 10), (x - 17, y + 10)], '#fff', GRAU, 1.1)
    return s + ''.join(recht(x + 28, y + b, 3.5, 6, '#f6e3a1', GRAU, 1, 0.8) for b in (-11, 5))


def f_teststrecke():
    s = recht(-10, -46, 336, 92, '#d9d6cf', '#d9d6cf', 0, 0) + ''.join(linie(-10, y, 326, y, GRAU, 1.6) for y in (-46, 46)) + linie(-10, 0, 326, 0, '#fff', 3, ' stroke-dasharray="18 12"')
    s += auto_oben(40, -23, '#7f9c86') + auto_oben(40, 23, '#8fa3b5') + tempo(80, -23, 46, '0') + tempo(80, 23, 46, '0')
    s += recht(284, -58, 12, 116, GRAU, TINTE, 1, 1.3) + ''.join(recht(277, y - 13, 26, 26, TINTE, TINTE, 4, 1) + kreis(290, y, 9, ROT, '#fff', 1.2) for y in (-23, 23))
    s += text(-8, -56, 'Auto 1: Blick nach vorn', 'start', gr=13) + text(-8, 65, 'Auto 2: Blick aufs Telefon', 'start', gr=13) + text(290, -66, 'rotes Licht', gr=13)
    return svg(s, -14, -84, 330, 72, 'Teststrecke von oben: Zwei Autos fahren nebeneinander nach rechts. Über der Strecke leuchtet vorne für beide ein rotes Licht. Nicht massstäblich.')


def f_helikopter():
    s = f'<rect x="-10" y="0" width="330" height="26" fill="#cfe3ee"/>' + linie(-10, 0, 320, 0, '#7fa8bd', 1.8)
    s += f'<g transform="translate(52 -190)"><path d="M-30 4 Q-28 -14 0 -15 Q22 -15 30 2 Q26 13 6 14 H-10 Q-24 13 -30 4 Z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.5"/><path d="M8 -13 Q22 -12 28 1 H10 Z" fill="#fff" stroke="{GRAU}" stroke-width="1"/><path d="M-26 -4 L-66 -10 V-3 L-28 7 Z" fill="#c9543f" stroke="{TINTE}" stroke-width="1.4"/></g>'
    s += linie(-14, -208, -14, -188, TINTE, 2.4) + linie(52, -205, 52, -214, TINTE, 3) + linie(8, -215, 96, -215, GRAU, 2.6) + linie(38, -176, 34, -168, TINTE, 1.8) + linie(64, -177, 68, -168, TINTE, 1.8) + linie(26, -168, 78, -168, TINTE, 2.4)
    s += recht(45, -164, 14, 11, HOLZ, TINTE, 1, 1.3) + tempo(94, -188, 72, 'H')
    s += f'<path d="M206 -14 H286 Q282 2 272 9 H216 Q208 2 206 -14 Z" fill="#8fa3b5" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>' + recht(256, -32, 18, 18, '#f1ede4', TINTE, 1, 1.3) + recht(260, -28, 9, 7, '#cfd8e2', GRAU, 1, 1) + recht(212, -17, 36, 3, HOLZ, TINTE, 0, 1)
    s += pfeil(290, -20, 24, 0, GRUEN, 2.2) + zeichen(300, -33, 'v', 'S', 'middle', GRUEN) + mass_senkrecht(150, -153, -15, '80 m') + linie(62, -153, 143, -153, FEIN, 1, STRICH) + linie(157, -15, 204, -15, FEIN, 1, STRICH)
    return svg(s, -22, -226, 324, 30, 'Ein Helikopter mit einem Paket fliegt waagrecht nach rechts. Weiter vorne fährt ein Schiff in dieselbe Richtung, sein Deck liegt 80 Meter tiefer als das Paket. Nicht massstäblich.')


def f_turm():
    s = boden(-10, 206) + ''.join(linie(x, -252, x, -1, GRAU, 5) for x in (60, 100)) + recht(50, -262, 60, 12, GRAU, TINTE, 1, 1.4)
    s += ''.join(linie(62, y, 98, y - 20, GRAU, 1.6) + linie(98, y, 62, y - 20, GRAU, 1.6) for y in range(-8, -240, -20)) + recht(44, -9, 72, 8, GRAU, TINTE, 1, 1.4)
    s += recht(52, -244, 56, 9, '#c9543f', TINTE, 2) + ''.join(recht(x, -238, 13, 20, '#c9543f', TINTE, 2, 1.4) + kreis(x + 6.5, -244, 5, GRAU, GRAU) + linie(x + 6.5, -238, x + 6.5, -226, '#8fa3b5', 7) for x in (34, 113))
    for y in (-88, -36):
        s += linie(110, y, 144, y, FEIN, 1, STRICH)
    s += linie(128, -218, 144, -218, FEIN, 1, STRICH)
    for a, e, n, q in ((-218, -88, '30.0 m', 'freier Fall'), (-88, -36, '12.0 m', 'Bremsen')):
        s += mass_senkrecht(150, a, e, '') + text(161, (a + e) / 2 + 1, n, 'start') + text(161, (a + e) / 2 + 17, q, 'start', gr=13)
    return svg(s, -14, -272, 236, 14, 'Ein Freifallturm im Freizeitpark. Die Sitze fallen zuerst 30.0 Meter frei und werden dann auf 12.0 Metern bis zum Stillstand gebremst.')


def f_achter():
    s = recht(-10, -62, 330, 124, '#cfe3ee', '#cfe3ee', 0, 0) + ''.join(pfeil(x, y, 38, 0, '#7fa8bd', 1.8) for x, y in ((14, -40), (14, 42), (252, 42), (252, -40))) + zeichen(33, -50, 'v', 'F', 'middle', '#1f5fa8')
    s += f'<path d="M62 0 Q90 -8 160 -8 Q230 -8 258 0 Q230 8 160 8 Q90 8 62 0 Z" fill="{HOLZ}" stroke="{TINTE}" stroke-width="1.6"/>'
    for i in range(8):
        x, v = 98 + 17 * i, 1 if i % 2 else -1
        s += linie(x, 0, x + 9, v * 34, '#8d6a4a', 1.8) + linie(x + 7, v * 27, x + 10, v * 37, ROT, 4) + kreis(x, 0, 4.2, GRAU, GRAU)
    s += kreis(238, 0, 4.2, ROT, ROT)
    return svg(s, -14, -66, 324, 66, 'Ein Ruderboot mit acht Ruderinnen und einer Steuerfrau auf einem Fluss, von oben gesehen. Der Fluss strömt nach rechts.')


def f_toeff():
    s = recht(-10, -62, 340, 124, '#d9d6cf', '#d9d6cf', 0, 0) + linie(-10, 0, 330, 0, '#fff', 3, ' stroke-dasharray="18 12"') + linie(-10, -62, 330, -62, GRAU, 1.6) + linie(-10, 62, 330, 62, GRAU, 1.6)
    s += recht(-2, 26, 18, 6, ROT, TINTE, 3, 1.2) + kreis(6, 29, 4.6, GRAU, TINTE, 1) + tempo(20, 29, 34, '0')
    s += recht(86, 17, 40, 24, '#8d8069', TINTE, 2, 1.5) + linie(126, 29, 136, 29, TINTE, 2.4) + recht(136, 21, 26, 16, '#7f9c86', TINTE, 2, 1.5) + recht(138, 12, 13, 8, TINTE, TINTE, 2, 1) + recht(138, 38, 13, 8, TINTE, TINTE, 2, 1) + recht(157, 16, 7, 5, TINTE, TINTE, 1, 1) + recht(157, 37, 7, 5, TINTE, TINTE, 1, 1) + recht(140, 24, 9, 10, '#fff', GRAU, 1, 1)
    s += tempo(170, 29, 34, 'T') + recht(286, -42, 36, 18, BLAU, TINTE, 5, 1.5) + recht(296, -39, 14, 12, '#fff', TINTE, 2, 1) + links(282, -33, 58, 'A')
    s += ''.join(linie(x, 45, x, 80, GRAU, 1) for x in (16, 86, 162)) + ''.join(linie(a, 74, e, 74, TINTE, 1.2) + spitze(a, 74, math.pi, 7, TINTE) + spitze(e, 74, 0, 7, TINTE) + text((a + e) / 2, 92, n, gr=13) for a, e, n in ((16, 86, '10 m'), (86, 162, '14 m')))
    return svg(s, -14, -66, 334, 98, 'Strasse von oben: Ein Motorrad fährt 10 Meter hinter einem 14 Meter langen Traktorgespann nach rechts. Auf der Gegenfahrbahn kommt ein Auto entgegen. Nicht massstäblich.')


def f_hammer():
    r, w0 = 82, math.radians(20)
    x, y = r * math.cos(w0), -r * math.sin(w0)
    s = kreis(0, 0, 36, '#e6e1d8', GRAU, 1.4) + f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="{GRAU}" stroke-width="1.4"{STRICH}/>'
    s += f'<g transform="rotate(-20)">' + f'<ellipse cx="-4" cy="0" rx="7" ry="15" fill="{GRAU}"/>' + zug([(-3, -12), (20, 0), (-3, 12)], GRAU, 4.5, STRICHMANN) + kreis(-1, 0, 6.5, '#8d6a4a') + linie(20, 0, r - 7, 0, TINTE, 1.4) + '</g>' + kreis(x, y, 7.5, '#aab4bf')
    u = w0 + math.pi / 2
    s += pfeil(x + 10 * math.cos(u), y - 10 * math.sin(u), 66 * math.cos(u), -66 * math.sin(u), GRUEN, 2.4) + zeichen(x + 46 * math.cos(u) + 12, y - 46 * math.sin(u), 'v', '', 'start', GRUEN)
    s += linie(0, 0, -r * math.cos(0.5), r * math.sin(0.5), TINTE, 1.2) + spitze(-r * math.cos(0.5), r * math.sin(0.5), math.pi - 0.5, 8, TINTE) + text(4, 63, 'r = 1.80 m')
    return svg(s, -108, -112, 120, 92, 'Hammerwerfer von oben: Die Kugel bewegt sich im Gegenuhrzeigersinn auf einem Kreis mit dem Radius 1.80 Meter. Der Geschwindigkeitspfeil liegt tangential.')


def f_velogruppe():
    q = 0.6
    hinten = VELO.replace('#b85a00', '#1f5fa8').replace('#c9543f', '#e8c33a')
    s = boden(-14, 328) + verschoben(-10, 0, hinten, q) + verschoben(214, 0, VELO, q) + tempo(104, -44, 50, '0') + text(44, -106, 'hinten', gr=13) + text(268, -106, 'vorne', gr=13)
    s += linie(88.4, 2, 88.4, 16, GRAU, 1.2) + linie(224.8, 2, 224.8, 16, GRAU, 1.2) + mass(88.4, 224.8, 24, '8.0 m')
    return svg(s, -18, -124, 334, 50, 'Zwei Velos fahren hintereinander nach rechts. Zwischen dem Vorderrad des hinteren und dem Hinterrad des vorderen Velos sind es 8.0 Meter. Nicht massstäblich.')


def f_zielwurf():
    q, x0, y0 = 20, 40, -52
    x, y = x0 + 12 * q, y0 - 5 * q
    s = boden(-10, 354) + recht(x0 - 22, -40, 30, 8, GRAU, TINTE, 1, 1.4) + linie(x0 - 7, -32, x0 - 20, -1, GRAU, 4) + linie(x0 - 7, -32, x0 + 6, -1, GRAU, 4)
    a = math.degrees(math.atan2(5, 12))
    s += f'<g transform="translate({x0} {y0}) rotate({z(-a)})">' + recht(-44, -6, 44, 12, '#aab4bf', TINTE, 2, 1.8) + '</g>' + linie(x0 - 20, y0 + 8, x0 - 14, -40, GRAU, 5)
    s += linie(x0 + 4, y0 - 2, x - 9, y + 4, FEIN, 1.3, STRICH) + pfeil(x0 + 4, y0 - 1.7, 60 * 12 / 13, -60 * 5 / 13, GRUEN, 2.4) + zeichen(x0 + 38, y0 - 28, 'v', '0', 'end', GRUEN)
    s += linie(x, y - 34, x, y - 12, TINTE, 1.6) + recht(x - 10, y - 44, 20, 12, '#aab4bf', TINTE, 2, 1.4) + linie(x + 10, y - 38, 344, y - 38, GRAU, 5) + linie(344, y - 41, 344, -1, GRAU, 6) + kreis(x, y, 12, ROT) + kreis(x, y, 7, '#fff', ROT, 1) + kreis(x, y, 2.6, ROT, ROT)
    s += linie(x0 + 4, y0, x + 20, y0, FEIN, 1, STRICH) + linie(x + 12, y, x + 20, y, FEIN, 1, STRICH) + mass_senkrecht(x + 28, y, y0, '') + text(x + 18, (y + y0) / 2 + 5, '5.0 m', 'end')
    s += linie(x0, 2, x0, 14, GRAU, 1.2) + linie(x, 2, x, 14, GRAU, 1.2) + mass(x0, x, 22, '12.0 m')
    return svg(s, -14, y - 54, 358, 48, 'Eine Ballkanone zielt genau auf eine Scheibe, die an einem Magneten hängt. Die Scheibe ist 12.0 Meter entfernt und hängt 5.0 Meter höher als die Mündung.')


def f_laufrad():
    r = 72
    s = boden(-104, 128) + verschoben(0, -r - 1, kreis(0, 0, r - 3, 'none', TINTE, 6) + ''.join(linie(0, 0, (r - 6) * math.cos(k * math.pi / 8), (r - 6) * math.sin(k * math.pi / 8), FEIN, 1) for k in range(16)) + kreis(0, 0, 5, TINTE))
    s += pfeil(7, -r - 1, 52, 0, GRUEN, 2.4) + zeichen(40, -r - 9, 'v', '', 'middle', GRUEN)
    for x, y, n, tx, ty in ((0, -2 * r - 1, 'A', 0, -2 * r - 12), (r, -r - 1, 'B', r + 10, -r + 4), (0, -1, 'C', -13, 20)):
        s += kreis(x, y, 4.5, ROT) + text(tx, ty, n, 'middle' if n != 'B' else 'start', mehr=' font-weight="600"')
    return svg(s, -108, -2 * r - 32, 132, 26, 'Ein Rad rollt nach rechts. Punkt A liegt zuoberst am Reifen, B vorne auf der Höhe der Achse, C unten am Boden.')


def f_rundbahn():
    q = 3.4
    s = kreis(0, 0, 33.5 * q, '#e4eff5', GRAU, 1.6) + kreis(0, 0, 21.5 * q, '#fff', GRAU, 1.6)
    for r, f, n in ((25, BLAU, '1'), (30, ROT, '2')):
        s += f'<circle cx="0" cy="0" r="{z(r * q)}" fill="none" stroke="{f}" stroke-width="1.6"{STRICH}/>' + kreis(r * q, 0, 6, f)
        w = 0.62 if r == 25 else -0.5
        s += linie(0, 0, -r * q * math.cos(w), r * q * math.sin(w), f, 1.3)
    s += pfeil(25 * q, -8, 0, -40, BLAU, 2.2) + pfeil(30 * q, -8, 0, -42.5, ROT, 2.2) + zeichen(57, -34, 'v', '1', 'end', BLAU) + zeichen(33.5 * q + 6, -34, 'v', '2', 'start', ROT)
    s += kreis(0, 0, 3, TINTE) + text(6, 24, '25.0 m', 'start', farbe=BLAU, gr=13) + text(-4, -22, '30.0 m', 'middle', farbe=ROT, gr=13)
    return svg(s, -33.5 * q - 6, -33.5 * q - 6, 33.5 * q + 34, 33.5 * q + 6, 'Kreisförmige Eisbahn von oben mit zwei Spuren, innen mit 25.0 Metern, aussen mit 30.0 Metern Radius. Zwei Läuferinnen starten nebeneinander im Gegenuhrzeigersinn.')


# ── Diagramme ─────────────────────────────────────────────────────────────────────────────────────
ZEITEN, ORT, TEMPOACHSE, HOEHE = ('t', '', 's'), ('s', '', 'm'), ('v', '', 'm/s'), ('y', '', 'm')


def kurve(f, a, e, n=40):
    """Gekrümmte Linie als Zug mit vielen Punkten."""
    return [(a + (e - a) * i / n, f(a + (e - a) * i / n)) for i in range(n + 1)]


def vt_bild(punkte, xmax, xs, ymax, ys, alt, flaechen=None, ymin=0, namen=()):
    """v-t-Diagramm mit der Fläche unter der Linie; flaechen: [] für keine, sonst Liste wie bei graph."""
    if flaechen is None:
        flaechen = [([(punkte[0][0], 0), *punkte, (punkte[-1][0], 0)], GRUEN, '', (0, 0))]
    return graph([(punkte, GRUEN, '', (0, 0))], xmax, xs, ymax, ys, ZEITEN, TEMPOACHSE, alt, flaechen, namen, ymin)


AUFGABEN = [
 # ── A Gleichförmige Bewegung und Diagramme ───────────────────────────────────────────────────────
 dict(id='ak1', abschnitt='A', kompetenz='4.1-1', stufe='kern', titel='Wurfscheibe im Park', lernen='arbeitsweg',
  auftrag=r'Eine Wurfscheibe fliegt durch den Park. Sie dreht sich dabei schnell um sich selbst. Welcher Begriff passt zur Beschreibung?', teile=[
  w(r'Der eine Punkt, dessen Ort man angibt, wenn die Drehung und die Grösse der Scheibe keine Rolle spielen.', BEGRIFFE, 'Schwerpunkt',
    r'<p>Ein Körper besteht aus vielen Punkten, und jeder bewegt sich etwas anders. Für den Weg der ganzen Scheibe genügt ein einziger Punkt, der Schwerpunkt. So wird aus der Scheibe ein Massenpunkt.</p>',
    'begriff((0, 0))'),
  w(r'Alle Orte, die dieser Punkt vom Abwurf bis zur Landung nacheinander einnimmt.', BEGRIFFE, 'Bahnkurve',
    r'<p>Die Bahnkurve ist die Linie, die der Schwerpunkt im Raum zeichnet. Sie sagt nichts darüber, wann er wo ist. Dafür braucht es ein Diagramm mit der Zeit.</p>',
    'begriff([(0, 0), (1, 1), (2, 1.5)])'),
  w(r'Die Grösse, die sagt, wie viele Meter der Punkt pro Sekunde zurücklegt und in welche Richtung.', BEGRIFFE, 'Geschwindigkeit',
    r'<p>Die Geschwindigkeit hat einen Betrag in \(\text{m/s}\) und eine Richtung. Der Pfeil liegt immer tangential an der Bahnkurve.</p>',
    'begriff(12*m/s)'),
  w(r'Die Grösse, die sagt, wie stark sich Tempo oder Bewegungsrichtung pro Sekunde ändern.', BEGRIFFE, 'Beschleunigung',
    r'<p>Die Beschleunigung ist die Änderung der Geschwindigkeit pro Zeit, ihre Einheit ist \(\text{m/s}^2\). Auch wer in einer Kurve gleich schnell bleibt, ist beschleunigt, weil sich die Richtung ändert.</p>',
    'begriff(12*m/s/(4*s))'),
 ]),

 dict(id='ak2', abschnitt='A', kompetenz='4.1-1, 4.1-3', stufe='kern', titel='Postauto auf der Passstrasse', lernen='momentan',
  auftrag=r'Ein Postauto fährt auf einen Pass.', teile=[
  w(r'Auf einer Geraden zeigt der Tacho \(45\;\text{km/h}\). Welche Geschwindigkeit ist das?', ('Momentangeschwindigkeit', 'Durchschnittsgeschwindigkeit'), 'Momentangeschwindigkeit',
    r'<p>Der Tacho zeigt, wie schnell das Postauto in diesem Augenblick fährt. Im \(s\)-\(t\)-Diagramm ist das die Steigung an einer einzigen Stelle.</p>',
    'tempoart(0.1*s)'),
  t(r'Für die \(18\;\text{km}\) bis zur Passhöhe braucht das Postauto \(36\;\text{min}\). Berechne seine Durchschnittsgeschwindigkeit in \(\text{km/h}\).', r'\(\bar{v} = 30\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> Durchschnittsgeschwindigkeit gleich ganzer Weg durch ganze Zeit.</p>\[ \bar{v} = \frac{\Delta s}{\Delta t} \]\[ 36\;\text{min} = \frac{36}{60}\;\text{h} = 0.60\;\text{h} \]\[ \bar{v} = \frac{18\;\text{km}}{0.60\;\text{h}} = 30\;\text{km/h} \]<p>Der Tacho kann unterwegs trotzdem \(45\;\text{km/h}\) zeigen. In den Kehren und an den Haltestellen ist das Postauto dafür langsamer.</p>',
    '18*km/(36*minute)', werte=dict(v_m='18*km/(36*minute)', Ds='18*km', Dt='36*minute')),
  w(r'In einer Kehre bleibt der Tacho auf \(25\;\text{km/h}\). «Das Postauto ist in dieser Kehre beschleunigt.»', RF, 'Richtig',
    r'<p>Das Tempo bleibt gleich, aber die Richtung der Geschwindigkeit ändert sich dauernd. Auch das ist eine Beschleunigung. Sie zeigt zum Mittelpunkt der Kehre, nicht in Fahrtrichtung.</p>',
    'urteil(kreis_a(25*km/h, 12*m) > 0.1*m/s**2)'),
 ]),

 dict(id='ak3', abschnitt='A', kompetenz='4.1-3', stufe='kern', titel='Roboter auf der Schiene', lernen='arbeitsweg',
  figur=graph([(ROBOTER, BLAU, '', (0, 0))], 24, 4, 18, 6, ZEITEN, ORT, 'Ort-Zeit-Diagramm: von 6 Meter bei 0 Sekunden auf 18 Meter bei 8 Sekunden, bis 12 Sekunden waagrecht, dann gerade hinunter auf minus 6 Meter bei 24 Sekunden.', ymin=-6),
  auftrag=r'Ein Lagerroboter fährt auf einer geraden Schiene. Bei \(s = 0\) steht seine Ladestation. Das Diagramm zeigt seinen Ort während \(24\;\text{s}\).', teile=[
  t(r'Bestimme die Geschwindigkeit in den drei Abschnitten.', r'\(v_1 = 1.5\;\text{m/s}\), \(v_2 = 0\;\text{m/s}\), \(v_3 = -2.0\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Die Geschwindigkeit ist die Steigung im \(s\)-\(t\)-Diagramm.</p>\[ v = \frac{\Delta s}{\Delta t} \]\[ v_1 = \frac{18\;\text{m} - 6\;\text{m}}{8\;\text{s}} = 1.5\;\text{m/s} \]\[ v_2 = \frac{0\;\text{m}}{4\;\text{s}} = 0\;\text{m/s} \]\[ v_3 = \frac{-6\;\text{m} - 18\;\text{m}}{24\;\text{s} - 12\;\text{s}} = -2.0\;\text{m/s} \]<p>Das Minus heisst: Der Roboter fährt zurück. Eine waagrechte Linie bedeutet Stillstand.</p>',
    '(tempo_bei(ROBOTER, 4), tempo_bei(ROBOTER, 10), tempo_bei(ROBOTER, 18))', genau=True, werte=dict(v_1='12*m/(8*s)', v_2='0*m/s', v_3='-24*m/(12*s)', v='12*m/(8*s)', Ds='(12*m)', Dt='8*s')),
  t(r'Zeichne das \(v\)-\(t\)-Diagramm. Welche Bedeutung hat die Fläche zwischen Linie und Zeitachse im ersten Abschnitt, und wie gross ist sie?', r'Sie ist der Weg \(\Delta s_1 = 12\;\text{m}\).',
    r'<p>In jedem Abschnitt ist die Geschwindigkeit konstant, im \(v\)-\(t\)-Diagramm gibt das waagrechte Linien. Die Fläche ist ein Rechteck aus Geschwindigkeit und Zeit:</p>\[ \Delta s_1 = v_1 \cdot \Delta t_1 \]\[ \Delta s_1 = 1.5\;\text{m/s} \cdot 8\;\text{s} = 12\;\text{m} \]<p>So weit steigt auch die Linie im \(s\)-\(t\)-Diagramm, von \(6\;\text{m}\) auf \(18\;\text{m}\). Eine Fläche unter der Zeitachse ist ein Weg zurück.</p>',
    'flaeche((0, 1.5), (8, 1.5))', werte=dict(v_1='12*m/(8*s)', Ds_1='12*m', Dt_1='8*s'), karo=60,
    figur_loesung=graph([([(0, 1.5), (8, 1.5)], GRUEN, '', (0, 0)), ([(8, 0), (12, 0)], GRUEN, '', (0, 0)), ([(12, -2), (24, -2)], GRUEN, '', (0, 0))], 24, 4, 2, 1, ZEITEN, TEMPOACHSE,
                        'Geschwindigkeit-Zeit-Diagramm: 1.5 Meter pro Sekunde bis 8 Sekunden, null bis 12 Sekunden, minus 2 Meter pro Sekunde bis 24 Sekunden.',
                        [([(0, 0), (0, 1.5), (8, 1.5), (8, 0)], GRUEN, '12 m', (4, 0.6)), ([(12, 0), (12, -2), (24, -2), (24, 0)], ROT, '−24 m', (18, -1.1))], ymin=-2)),
  t(r'Wie weit ist der Roboter in den \(24\;\text{s}\) gefahren, und wie gross ist die Ortsänderung \(\Delta s\) vom Anfang bis zum Schluss?', r'Weg \(36\;\text{m}\), \(\Delta s = -12\;\text{m}\)',
    r'<p>Für den gefahrenen Weg zählen beide Strecken positiv:</p>\[ 12\;\text{m} + 24\;\text{m} = 36\;\text{m} \]<p>Die Ortsänderung vergleicht nur Anfang und Schluss:</p>\[ \Delta s = -6\;\text{m} - 6\;\text{m} = -12\;\text{m} \]<p>Am Schluss steht er auf der anderen Seite der Ladestation. Wer nur Anfang und Schluss anschaut, übersieht den Hin- und Rückweg.</p>',
    '(flaeche((0, 1.5), (8, 1.5)) + flaeche((12, 2), (24, 2)), flaeche((0, 1.5), (8, 1.5)) - flaeche((12, 2), (24, 2)))', werte=dict(Ds='-12*m')),
 ]),

 dict(id='ak4', abschnitt='A', kompetenz='4.1-3', stufe='kern', titel='Zwei Kajaks', lernen='treffen',
  figur=graph([(KAJAK1, ROT, 'Kajak 1', (13, 76)), (KAJAK2, BLAU, 'Kajak 2', (62, 54))], 80, 20, 160, 20, ZEITEN, ORT, 'Ort-Zeit-Diagramm: Kajak 1 von 40 Meter bei 0 Sekunden auf 120 Meter bei 80 Sekunden. Kajak 2 von 0 Meter bei 20 Sekunden auf 150 Meter bei 80 Sekunden. Die Linien schneiden sich bei 60 Sekunden und 100 Metern.'),
  auftrag=r'Zwei Kajaks fahren auf einem See entlang derselben Bojenreihe. Das Diagramm zeigt ihre Orte. Richtig oder falsch?', teile=[
  w(r'Kajak 2 fährt \(20\;\text{s}\) später los als Kajak 1.', RF, 'Richtig',
    r'<p>Die Linie von Kajak 2 beginnt erst bei \(t = 20\;\text{s}\) zu steigen. Kajak 1 fährt schon zu Beginn, es startet bei der Marke \(40\;\text{m}\).</p>',
    'urteil(KAJAK2[0][0] - KAJAK1[0][0] == 20)', werte=dict(t='20*s')),
  w(r'Kajak 1 ist schneller, denn seine Linie beginnt weiter oben.', RF, 'Falsch',
    r'<p>Weiter oben heisst nur: weiter vorne. Das Tempo ist die Steigung.</p>\[ v_1 = \frac{120\;\text{m} - 40\;\text{m}}{80\;\text{s}} = 1.0\;\text{m/s} \]\[ v_2 = \frac{150\;\text{m} - 0\;\text{m}}{80\;\text{s} - 20\;\text{s}} = 2.5\;\text{m/s} \]',
    'urteil(tempo_bei(KAJAK1, 50) > tempo_bei(KAJAK2, 50))', werte=dict(v_1='80*m/(80*s)', v_2='150*m/(60*s)')),
  w(r'Bei \(t = 60\;\text{s}\) haben beide Kajaks dieselbe Geschwindigkeit.', RF, 'Falsch',
    r'<p>Am Schnittpunkt sind beide zur selben Zeit am selben Ort. Die Geschwindigkeiten sind verschieden, weil die Geraden verschieden steil sind. Gleiche Geschwindigkeit hiesse: parallele Geraden.</p>',
    'urteil(abs(tempo_bei(KAJAK1, 60).v - tempo_bei(KAJAK2, 60).v) < 1e-6)'),
  w(r'Kajak 2 überholt Kajak 1 bei der Marke \(100\;\text{m}\).', RF, 'Richtig',
    r'<p>Der Schnittpunkt liegt bei \(t = 60\;\text{s}\) und \(s = 100\;\text{m}\). Vorher ist Kajak 1 vorne, nachher Kajak 2.</p>',
    'urteil(abs(schnitt(gerade(40, 1), gerade(0, 2.5, 20))[1].v - 100) < 1e-6)', werte=dict(t='60*s', s='100*m')),
 ]),

 dict(id='ak5', abschnitt='A', kompetenz='4.1-3', stufe='kern', titel='Tour mit dem Lastenvelo', lernen='durchschnitt',
  auftrag=r'Eine Kurierin fährt mit dem Lastenvelo \(9.0\;\text{km}\) in \(27\;\text{min}\). Dann lädt sie \(18\;\text{min}\) lang Pakete aus. Die letzten \(6.0\;\text{km}\) fährt sie in \(15\;\text{min}\).', teile=[
  t(r'Wie gross ist die Durchschnittsgeschwindigkeit über die ganze Tour, die Pause eingerechnet?', r'\(\bar{v} = 15\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> ganzer Weg durch ganze Zeit.</p>\[ \Delta s = 9.0\;\text{km} + 6.0\;\text{km} = 15\;\text{km} \]\[ \Delta t = 27\;\text{min} + 18\;\text{min} + 15\;\text{min} \]\[ \Delta t = 60\;\text{min} = 1.0\;\text{h} \]\[ \bar{v} = \frac{\Delta s}{\Delta t} = \frac{15\;\text{km}}{1.0\;\text{h}} = 15\;\text{km/h} \]',
    '(9.0*km + 6.0*km)/(27*minute + 18*minute + 15*minute)', werte=dict(v_m='15*km/(1.0*h)', Ds='15*km', Dt='60*minute')),
  t(r'Wie schnell war sie im Durchschnitt, während sie wirklich fuhr? Vergleiche mit dem Mittelwert der beiden Teilgeschwindigkeiten.', r'\(\bar{v} \approx 21.4\;\text{km/h}\), der Mittelwert wäre \(22\;\text{km/h}\).',
    r'<p><strong>Ansatz:</strong> derselbe Weg, aber nur die Fahrzeit.</p>\[ \Delta t = 27\;\text{min} + 15\;\text{min} = 42\;\text{min} = 0.70\;\text{h} \]\[ \bar{v} = \frac{15\;\text{km}}{0.70\;\text{h}} \approx 21.4\;\text{km/h} \]<p>Die beiden Teilgeschwindigkeiten und ihr Mittelwert:</p>\[ v_1 = \frac{9.0\;\text{km}}{0.45\;\text{h}} = 20\;\text{km/h} \]\[ v_2 = \frac{6.0\;\text{km}}{0.25\;\text{h}} = 24\;\text{km/h} \]\[ \frac{20\;\text{km/h} + 24\;\text{km/h}}{2} = 22\;\text{km/h} \]<p>Der Mittelwert ist zu gross. Sie fuhr länger mit \(20\;\text{km/h}\) als mit \(24\;\text{km/h}\), und das zählt stärker.</p>',
    '((9.0*km + 6.0*km)/(27*minute + 15*minute), (9.0*km/(27*minute) + 6.0*km/(15*minute))/2)', werte=dict(v_m='15*km/(42*minute)', Dt='42*minute', v_1='9.0*km/(27*minute)', v_2='6.0*km/(15*minute)')),
 ]),

 dict(id='ak6', abschnitt='A', kompetenz='4.1-3', stufe='kern', titel='Zwei Reinigungsroboter im Flur', lernen='treffen', figur=f_flur(),
  auftrag=r'Zwei Reinigungsroboter stehen an den beiden Enden eines \(84\;\text{m}\) langen Flurs und fahren aufeinander zu, Roboter 1 mit \(0.80\;\text{m/s}\), Roboter 2 mit \(0.60\;\text{m/s}\). Die Länge der Roboter spielt keine Rolle.', teile=[
  t(r'Beide starten gleichzeitig. Zeichne die beiden Bewegungen in dasselbe \(s\)-\(t\)-Diagramm. Berechne, wann und wie weit vom Startplatz des Roboters 1 sie sich begegnen.', r'\(t = 60\;\text{s}\), \(s = 48\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Der Ort \(s\) wird vom Startplatz des Roboters 1 aus gemessen. Beide Orte mit \(s = s_0 + v \cdot t\) aufschreiben. Roboter 2 fährt in die Gegenrichtung, seine Geschwindigkeit ist negativ.</p>\[ s_1 = 0.80\;\text{m/s} \cdot t \]\[ s_2 = 84\;\text{m} - 0.60\;\text{m/s} \cdot t \]<p>Begegnung heisst gleicher Ort, \(s_1 = s_2\):</p>\[ 0.80\;\text{m/s} \cdot t = 84\;\text{m} - 0.60\;\text{m/s} \cdot t \]\[ 1.40\;\text{m/s} \cdot t = 84\;\text{m} \]\[ t = \frac{84\;\text{m}}{1.40\;\text{m/s}} = 60\;\text{s} \]\[ s = 0.80\;\text{m/s} \cdot 60\;\text{s} = 48\;\text{m} \]<p>Der Abstand wird pro Sekunde um \(1.40\;\text{m}\) kleiner, das ist die Summe der beiden Geschwindigkeiten.</p>',
    'schnitt(gerade(0*m, 0.80*m/s), gerade(84*m, -(0.60*m/s)))', karo=70,
    werte=dict(t='60*s', s='48*m', s_1='48*m', s_2='48*m', v='0.80*m/s', s_0='0*m'),
    figur_loesung=graph([([(0, 0), (105, 84)], GRUEN, '1', (90, 78)), ([(0, 84), (105, 21)], BLAU, '2', (96, 32))], 105, 15, 100, 20, ZEITEN, ORT, 'Ort-Zeit-Diagramm: steigende Gerade für Roboter 1, fallende Gerade für Roboter 2, Schnittpunkt bei 60 Sekunden und 48 Metern.', punkte=[(60, 48, '', 'start')])),
  t(r'Am nächsten Tag startet Roboter 2 erst \(14\;\text{s}\) nach Roboter 1. Wann nach dem Start von Roboter 1 und wo begegnen sie sich jetzt?', r'\(t = 66\;\text{s}\), \(s = 52.8\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Die Zeit \(t\) läuft ab dem Start von Roboter 1. Roboter 2 ist nur während \(t - 14\;\text{s}\) unterwegs.</p>\[ s_1 = 0.80\;\text{m/s} \cdot t \]\[ s_2 = 84\;\text{m} - 0.60\;\text{m/s} \cdot (t - 14\;\text{s}) \]\[ s_2 = 92.4\;\text{m} - 0.60\;\text{m/s} \cdot t \]<p>Gleichsetzen und nach \(t\) auflösen:</p>\[ 1.40\;\text{m/s} \cdot t = 92.4\;\text{m} \]\[ t = \frac{92.4\;\text{m}}{1.40\;\text{m/s}} = 66\;\text{s} \]\[ s = 0.80\;\text{m/s} \cdot 66\;\text{s} = 52.8\;\text{m} \]<p>Ein häufiger Fehler ist, für beide dieselbe Fahrzeit einzusetzen.</p>',
    'schnitt(gerade(0*m, 0.80*m/s), gerade(84*m, -(0.60*m/s), 14*s))', werte=dict(t='66*s', s='52.8*m', s_1='52.8*m', s_2='52.8*m')),
 ]),

 dict(id='ak7', abschnitt='A', kompetenz='4.1-3', stufe='kern', titel='Verfolgung auf der Loipe', lernen='treffen', figur=f_loipe(),
  auftrag=r'Bei einem Langlaufrennen über \(1500\;\text{m}\) startet Läuferin 2 erst \(40\;\text{s}\) nach Läuferin 1. Läuferin 1 läuft mit \(4.5\;\text{m/s}\), Läuferin 2 mit \(5.4\;\text{m/s}\), beide gleichmässig.', teile=[
  t(r'Wie weit ist Läuferin 1 schon gelaufen, wenn Läuferin 2 startet?', r'\(\Delta s = 180\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> gleichförmige Bewegung während \(40\;\text{s}\).</p>\[ \Delta s = v_1 \cdot \Delta t \]\[ \Delta s = 4.5\;\text{m/s} \cdot 40\;\text{s} = 180\;\text{m} \]',
    'lauf(4.5*m/s, (0*m/s**2, 40*s))[0]', werte=dict(Ds='180*m', v_1='4.5*m/s', Dt='40*s')),
  t(r'Wie lange nach ihrem eigenen Start holt Läuferin 2 sie ein, und wie weit vom Start entfernt? Geschieht das noch vor dem Ziel?', r'\(t = 200\;\text{s}\), \(s = 1080\;\text{m}\), also vor dem Ziel.',
    r'<p><strong>Ansatz:</strong> Die Zeit \(t\) läuft ab dem Start von Läuferin 2. Dann hat Läuferin 1 den Vorsprung \(180\;\text{m}\).</p>\[ s_1 = 180\;\text{m} + 4.5\;\text{m/s} \cdot t \]\[ s_2 = 5.4\;\text{m/s} \cdot t \]<p>Beim Einholen ist \(s_1 = s_2\):</p>\[ 5.4\;\text{m/s} \cdot t = 180\;\text{m} + 4.5\;\text{m/s} \cdot t \]\[ 0.90\;\text{m/s} \cdot t = 180\;\text{m} \]\[ t = \frac{180\;\text{m}}{0.90\;\text{m/s}} = 200\;\text{s} \]\[ s = 5.4\;\text{m/s} \cdot 200\;\text{s} = 1080\;\text{m} \]<p>Bis zum Ziel fehlen dann noch \(420\;\text{m}\). Läuferin 2 holt pro Sekunde nur \(0.90\;\text{m}\) auf, darum dauert es so lange.</p>',
    'schnitt(gerade(0*m, 4.5*m/s, -(40*s)), gerade(0*m, 5.4*m/s)) + (schnitt(gerade(0*m, 4.5*m/s, -(40*s)), gerade(0*m, 5.4*m/s))[1] < 1500*m,)', genau=True,
    werte=dict(t='200*s', s='1080*m', s_1='1080*m', s_2='1080*m')),
 ]),

 dict(id='av1', abschnitt='A', kompetenz='4.1-3', stufe='vertiefung', titel='Pistenfahrzeug hinauf und hinunter', figur=f_piste(),
  auftrag=r'Ein Pistenfahrzeug fährt eine \(1.8\;\text{km}\) lange Piste mit \(9.0\;\text{km/h}\) hinauf und sofort wieder hinunter.', teile=[
  t(r'Hinunter fährt es mit \(18\;\text{km/h}\). Wie gross ist die Durchschnittsgeschwindigkeit für die ganze Fahrt?', r'\(\bar{v} = 12\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> ganzer Weg durch ganze Zeit. Zuerst die beiden Fahrzeiten.</p>\[ t_1 = \frac{1.8\;\text{km}}{9.0\;\text{km/h}} = 0.20\;\text{h} \]\[ t_2 = \frac{1.8\;\text{km}}{18\;\text{km/h}} = 0.10\;\text{h} \]\[ \bar{v} = \frac{3.6\;\text{km}}{0.30\;\text{h}} = 12\;\text{km/h} \]<p>Der Mittelwert \(13.5\;\text{km/h}\) ist falsch: Das Fahrzeug ist doppelt so lange langsam wie schnell.</p>',
    '2*(1.8*km)/(1.8*km/(9.0*km/h) + 1.8*km/(18*km/h))', werte=dict(t_1='0.20*h', t_2='0.10*h', v_m='12*km/h')),
  t(r'Wie schnell müsste es hinunterfahren, damit die Durchschnittsgeschwindigkeit \(15\;\text{km/h}\) beträgt?', r'\(v_2 = 45\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> Aus Weg und Durchschnittsgeschwindigkeit folgt die ganze Zeit, die Bergfahrt ist schon bekannt.</p>\[ t = \frac{3.6\;\text{km}}{15\;\text{km/h}} = 0.24\;\text{h} \]\[ t_2 = 0.24\;\text{h} - 0.20\;\text{h} = 0.04\;\text{h} \]\[ v_2 = \frac{1.8\;\text{km}}{0.04\;\text{h}} = 45\;\text{km/h} \]<p>Das ist fünfmal so schnell wie hinauf. Wer hinauf Zeit verliert, holt sie hinunter kaum mehr auf.</p>',
    '1.8*km/(2*(1.8*km)/(15*km/h) - 1.8*km/(9.0*km/h))', werte=dict(t='0.24*h', t_2='0.04*h', v_2='45*km/h')),
  t(r'Gibt es für die Durchschnittsgeschwindigkeit eine Grenze, auch wenn es hinunter beliebig schnell fahren könnte?', r'Ja, sie bleibt unter \(18\;\text{km/h}\).',
    r'<p>Im äussersten Fall braucht die Talfahrt gar keine Zeit. Die Bergfahrt dauert trotzdem \(0.20\;\text{h}\):</p>\[ \frac{3.6\;\text{km}}{0.20\;\text{h}} = 18\;\text{km/h} \]<p>Diese Grenze ist das Doppelte der Geschwindigkeit bergauf. Erreichen lässt sie sich nicht, die Talfahrt braucht immer etwas Zeit.</p>',
    '2*(1.8*km)/(1.8*km/(9.0*km/h) + 0*s)'),
 ]),

 dict(id='av2', abschnitt='A', kompetenz='4.1-3', stufe='vertiefung', titel='Zwei Fahrzeuge im Tunnel',
  figur=graph([([(0, 0), (80, 240)], ROT, 'Fahrzeug 1', (22, 190)), ([(0, 1000), (40, 1000), (80, 800)], BLAU, 'Fahrzeug 2', (19, 890))], 80, 20, 1000, 200, ZEITEN, ORT, 'Ort-Zeit-Diagramm für die ersten 80 Sekunden: Fahrzeug 1 von 0 auf 240 Meter. Fahrzeug 2 bis 40 Sekunden bei 1000 Metern, dann bis 80 Sekunden auf 800 Meter.', punkte=[(80, 240, '240 m', 'end'), (80, 800, '800 m', 'middle')]),
  auftrag=r'In einem Tunnel fahren zwei Wartungsfahrzeuge langsam aufeinander zu, jedes auf seiner Fahrspur. Das Diagramm zeigt die ersten \(80\;\text{s}\). Danach fahren beide gleich weiter.', teile=[
  t(r'Lies die beiden Geschwindigkeiten ab und schreibe für beide Fahrzeuge eine Gleichung für den Ort auf, die nach \(40\;\text{s}\) gilt.', r'\(v_1 = 3.0\;\text{m/s}\), \(v_2 = -5.0\;\text{m/s}\), \(s_1 = v_1 \cdot t\), \(s_2 = 1000\;\text{m} + v_2 \cdot (t - 40\;\text{s})\)',
    r'<p><strong>Ansatz:</strong> Steigung aus zwei gut ablesbaren Punkten.</p>\[ v_1 = \frac{240\;\text{m}}{80\;\text{s}} = 3.0\;\text{m/s} \]\[ v_2 = \frac{800\;\text{m} - 1000\;\text{m}}{80\;\text{s} - 40\;\text{s}} = -5.0\;\text{m/s} \]<p>Fahrzeug 1 startet bei \(s = 0\). Fahrzeug 2 startet \(40\;\text{s}\) später bei \(1000\;\text{m}\), darum steht in seiner Gleichung \(t - 40\;\text{s}\).</p>',
    '(tempo_bei([(0, 0), (80, 240)], 60), tempo_bei([(0, 1000), (40, 1000), (80, 800)], 60), None, None)', werte=dict(v_1='240*m/(80*s)', v_2='-200*m/(40*s)', t='(150*s)', s_1='(450*m)', s_2='(450*m)', s='0*m')),
  t(r'Wann und wo fahren sie aneinander vorbei?', r'\(t = 150\;\text{s}\), \(s = 450\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> gleicher Ort, \(s_1 = s_2\).</p>\[ 3.0\;\text{m/s} \cdot t = 1000\;\text{m} - 5.0\;\text{m/s} \cdot (t - 40\;\text{s}) \]\[ 3.0\;\text{m/s} \cdot t = 1200\;\text{m} - 5.0\;\text{m/s} \cdot t \]\[ 8.0\;\text{m/s} \cdot t = 1200\;\text{m} \]\[ t = \frac{1200\;\text{m}}{8.0\;\text{m/s}} = 150\;\text{s} \]\[ s = 3.0\;\text{m/s} \cdot 150\;\text{s} = 450\;\text{m} \]<p>Die \(1200\;\text{m}\) sind kein wirklicher Ort. Dort wäre Fahrzeug 2 zu Beginn gewesen, wenn es schon gefahren wäre.</p>',
    'schnitt(gerade(0*m, 3*m/s), gerade(1000*m, -(5*m/s), 40*s))', werte=dict(t='150*s', s='450*m', s_1='450*m', s_2='450*m')),
 ]),

 # ── B Gleichmässig beschleunigte Bewegung ────────────────────────────────────────────────────────
 dict(id='bk1', abschnitt='B', kompetenz='4.1-3', stufe='kern', titel='Zwei Inlineskaterinnen', lernen='diagramme',
  figur=graph([(ROLLER_A, ROT, 'A', (7, 11.4)), (ROLLER_B, BLAU, 'B', (1.1, 9.8))], 8, 1, 12, 2, ZEITEN, TEMPOACHSE, 'Geschwindigkeit-Zeit-Diagramm: A steigt gerade von 0 auf 12 Meter pro Sekunde bei 8 Sekunden. B sinkt gerade von 10 auf 2 Meter pro Sekunde. Die Linien schneiden sich bei 4 Sekunden und 6 Metern pro Sekunde.'),
  auftrag=r'Zwei Inlineskaterinnen fahren auf derselben geraden Strasse nach Osten. Am Anfang des Diagramms sind sie nebeneinander. Richtig oder falsch?', teile=[
  w(r'Die Geschwindigkeit von B nimmt in jeder Sekunde um \(1\;\text{m/s}\) ab.', RF, 'Richtig',
    r'<p>Die Steigung der Linie ist die Beschleunigung.</p>\[ a_B = \frac{2\;\text{m/s} - 10\;\text{m/s}}{8\;\text{s}} = -1.0\;\text{m/s}^2 \]',
    'urteil(abs(lauf(10*m/s, (-1*m/s**2, 8*s))[1].v - ROLLER_B[1][1]) < 1e-6)', werte=dict(a_B='(-8*m/s)/(8*s)')),
  w(r'Die Linie von B fällt. Also fährt B zurück nach Westen.', RF, 'Falsch',
    r'<p>Die Richtung erkennst du am Vorzeichen von \(v\). Die Linie von B bleibt über der Zeitachse, B fährt also die ganze Zeit nach Osten und wird nur langsamer.</p>',
    'urteil(min(y for x, y in ROLLER_B) < 0)'),
  w(r'Beim Schnittpunkt der Linien holt A die Skaterin B ein.', RF, 'Falsch',
    r'<p>Am Schnittpunkt sind die Geschwindigkeiten gleich, beide fahren \(6\;\text{m/s}\). Die Wege sind die Flächen unter den Linien bis \(4\;\text{s}\):</p>\[ \Delta s_A = \frac{1}{2} \cdot 6\;\text{m/s} \cdot 4\;\text{s} = 12\;\text{m} \]\[ \Delta s_B = \frac{10\;\text{m/s} + 6\;\text{m/s}}{2} \cdot 4\;\text{s} = 32\;\text{m} \]<p>B ist in diesem Augenblick \(20\;\text{m}\) voraus, so weit wie sonst nie in diesen \(8\;\text{s}\).</p>',
    'urteil(abs((flaeche((0, 0), (4, 6)) - flaeche((0, 10), (4, 6))).v) < 1e-3)', werte=dict(Ds_A='12*m', Ds_B='32*m')),
  w(r'Nach \(8\;\text{s}\) sind beide wieder nebeneinander.', RF, 'Richtig',
    r'<p>Beide Flächen sind gleich gross, ein Dreieck und ein Trapez:</p>\[ \Delta s_A = \frac{1}{2} \cdot 12\;\text{m/s} \cdot 8\;\text{s} = 48\;\text{m} \]\[ \Delta s_B = \frac{10\;\text{m/s} + 2\;\text{m/s}}{2} \cdot 8\;\text{s} = 48\;\text{m} \]<p>Erst hier holt A die andere ein, und sie fährt dabei viel schneller als B.</p>',
    'urteil(abs((flaeche(*ROLLER_A) - flaeche(*ROLLER_B)).v) < 1e-3)', werte=dict(Ds_A='48*m', Ds_B='48*m')),
 ]),

 dict(id='bk2', abschnitt='B', kompetenz='4.1-3', stufe='kern', titel='Drei Abschnitte einer Velofahrt', lernen='ort', figur=f_stbilder(),
  auftrag=r'Die drei Diagramme zeigen den Ort eines Velos in drei verschiedenen Abschnitten derselben Fahrt. Welches Diagramm passt?', teile=[
  w(r'Das Velo fährt aus dem Stand an und wird gleichmässig schneller.', BILDER, 'Diagramm 1',
    r'<p>Die Steigung ist die Geschwindigkeit. Zuerst ist sie null, dann wächst sie: Die Kurve beginnt flach und wird immer steiler.</p>',
    'st_bild(0*m/s, 1.5*m/s**2)'),
  w(r'Das Velo bremst gleichmässig bis zum Stillstand.', BILDER, 'Diagramm 3',
    r'<p>Das Velo kommt weiter voran, aber in jeder Sekunde weniger weit. Die Kurve steigt immer flacher und endet waagrecht. Eine fallende Kurve würde bedeuten, dass es zurückfährt.</p>',
    'st_bild(3*m/s, -1.5*m/s**2)'),
  w(r'Das Velo fährt mit konstanter Geschwindigkeit.', BILDER, 'Diagramm 2',
    r'<p>Gleiche Wege in gleichen Zeiten ergeben eine Gerade. Im \(v\)-\(t\)-Diagramm wäre es eine waagrechte Linie.</p>',
    'st_bild(3*m/s, 0*m/s**2)'),
 ]),

 dict(id='bk3', abschnitt='B', kompetenz='4.1-3', stufe='kern', titel='Standseilbahn', lernen='diagramme',
  figur=graph([(BAHN, GRUEN, '', (0, 0))], 35, 5, 5, 1, ZEITEN, TEMPOACHSE, 'Geschwindigkeit-Zeit-Diagramm: steigt gerade von 0 auf 4 Meter pro Sekunde bei 10 Sekunden, bleibt gleich bis 30 Sekunden, sinkt gerade auf 0 bei 35 Sekunden.'),
  auftrag=r'Das Diagramm zeigt die Geschwindigkeit einer kleinen Standseilbahn zwischen zwei Haltestellen.', teile=[
  t(r'Berechne die Beschleunigung beim Anfahren und beim Bremsen. Zeichne das \(a\)-\(t\)-Diagramm für die ganze Fahrt.', r'\(a_1 = 0.40\;\text{m/s}^2\), \(a_3 = -0.80\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Die Beschleunigung ist die Steigung im \(v\)-\(t\)-Diagramm.</p>\[ a = \frac{\Delta v}{\Delta t} \]\[ a_1 = \frac{4\;\text{m/s}}{10\;\text{s}} = 0.40\;\text{m/s}^2 \]\[ a_3 = \frac{0\;\text{m/s} - 4\;\text{m/s}}{35\;\text{s} - 30\;\text{s}} = -0.80\;\text{m/s}^2 \]<p>Dazwischen ist die Geschwindigkeit konstant, also ist dort die Beschleunigung null. Beim Bremsen ist sie negativ, obwohl die Bahn weiter vorwärts fährt.</p>',
    '(lauf(0*m/s, (0.4*m/s**2, 10*s))[1]/(10*s), -(lauf(0*m/s, (0.8*m/s**2, 5*s))[1])/(5*s))', karo=60,
    werte=dict(a='4*m/s/(10*s)', Dv='(4*m/s)', Dt='(10*s)', a_1='4*m/s/(10*s)', a_3='-4*m/s/(5*s)'),
    figur_loesung=graph([([(0, 0.4), (10, 0.4)], ORANGE, '', (0, 0)), ([(10, 0), (30, 0)], ORANGE, '', (0, 0)), ([(30, -0.8), (35, -0.8)], ORANGE, '', (0, 0))], 35, 5, 0.4, 0.2, ZEITEN, ('a', '', 'm/s²'),
                        'Beschleunigung-Zeit-Diagramm: 0.4 Meter pro Sekunde im Quadrat bis 10 Sekunden, null bis 30 Sekunden, minus 0.8 bis 35 Sekunden.', ymin=-0.8)),
  t(r'Wie weit liegen die beiden Haltestellen auseinander?', r'\(\Delta s = 110\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Der Weg ist die Fläche unter der Linie, hier ein Dreieck, ein Rechteck und nochmals ein Dreieck.</p>\[ \Delta s_1 = \frac{1}{2} \cdot 4\;\text{m/s} \cdot 10\;\text{s} = 20\;\text{m} \]\[ \Delta s_2 = 4\;\text{m/s} \cdot 20\;\text{s} = 80\;\text{m} \]\[ \Delta s_3 = \frac{1}{2} \cdot 4\;\text{m/s} \cdot 5\;\text{s} = 10\;\text{m} \]\[ \Delta s = 20\;\text{m} + 80\;\text{m} + 10\;\text{m} = 110\;\text{m} \]',
    'flaeche(*BAHN)', werte=dict(Ds_1='20*m', Ds_2='80*m', Ds_3='10*m', Ds='110*m'),
    figur_loesung=vt_bild(BAHN, 35, 5, 5, 1, 'Dasselbe Geschwindigkeit-Zeit-Diagramm mit den drei Teilflächen 20 Meter, 80 Meter und 10 Meter.',
                          [([(0, 0), (10, 4), (10, 0)], GRUEN, '20 m', (6.6, 1)), ([(10, 0), (10, 4), (30, 4), (30, 0)], BLAU, '80 m', (20, 1.8)), ([(30, 0), (30, 4), (35, 0)], GRUEN, '10 m', (33.5, 3.3))])),
 ]),

 dict(id='bk4', abschnitt='B', kompetenz='4.1-3', stufe='kern', titel='Start mit dem Kart', lernen='anfahren', figur=f_kart(),
  auftrag=r'Ein Kart beschleunigt aus dem Stand gleichmässig und erreicht nach \(5.0\;\text{s}\) die Geschwindigkeit \(54\;\text{km/h}\).', teile=[
  t(r'Berechne die Beschleunigung und den Weg bis dahin.', r'\(a = 3.0\;\text{m/s}^2\), \(\Delta s = 37.5\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> zuerst umrechnen, dann \(v = v_0 + a \cdot t\) mit der Anfangsgeschwindigkeit null.</p>\[ v = 54\;\text{km/h} = \frac{54}{3.6}\;\text{m/s} = 15\;\text{m/s} \]\[ a = \frac{v}{t} = \frac{15\;\text{m/s}}{5.0\;\text{s}} = 3.0\;\text{m/s}^2 \]<p>Für den Weg:</p>\[ \Delta s = \frac{1}{2} \cdot a \cdot t^2 \]\[ \Delta s = \frac{1}{2} \cdot 3.0\;\text{m/s}^2 \cdot (5.0\;\text{s})^2 = 37.5\;\text{m} \]<p>Kontrolle mit der Fläche im \(v\)-\(t\)-Diagramm: Das Dreieck hat die Grundseite \(5.0\;\text{s}\) und die Höhe \(15\;\text{m/s}\).</p>',
    '(54*km/h/(5.0*s), flaeche((0, 0), (5, 15)))', werte=dict(v='54*km/h', v_0='0*m/s', a='54*km/h/(5.0*s)', t='5.0*s', Ds='37.5*m'),
    figur_loesung=vt_bild([(0, 0), (5, 15)], 6, 1, 20, 5, 'Geschwindigkeit-Zeit-Diagramm: Gerade von null auf 15 Meter pro Sekunde nach 5 Sekunden, die Fläche darunter ist 37.5 Meter.', [([(0, 0), (5, 15), (5, 0)], GRUEN, '37.5 m', (3.55, 3.4))])),
  t(r'Wie schnell ist das Kart nach der halben Strecke?', r'\(v \approx 10.6\;\text{m/s} \approx 38.2\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> Weg und Beschleunigung sind bekannt, die Zeit nicht. Dafür gibt es das Geschwindigkeit-Weg-Gesetz.</p>\[ v^2 = v_0^2 + 2 \cdot a \cdot \Delta s \]\[ v = \sqrt{2 \cdot a \cdot \Delta s} \]\[ v = \sqrt{2 \cdot 3.0\;\text{m/s}^2 \cdot 18.75\;\text{m}} \]\[ v \approx 10.6\;\text{m/s} \]<p>Das ist mehr als die halbe Endgeschwindigkeit. Für die erste Hälfte der Strecke braucht das Kart mehr Zeit als für die zweite, und in dieser Zeit wird es schneller.</p>',
    'bis_weg(0*m/s, 54*km/h/(5.0*s), flaeche((0, 0), (5, 15))/2)[1]', werte=dict(v='bis_weg(0*m/s, 54*km/h/(5.0*s), flaeche((0, 0), (5, 15))/2)[1]', v_0='0*m/s', a='54*km/h/(5.0*s)', Ds='(18.75*m)')),
 ]),

 dict(id='bk5', abschnitt='B', kompetenz='4.1-3', stufe='kern', titel='Bremsen mit dem Motorroller', lernen='zug', figur=f_motorroller(),
  auftrag=r'Ein Motorroller fährt mit \(45\;\text{km/h}\) auf ebener Strasse. Die Fahrerin bremst gleichmässig und steht nach \(21.0\;\text{m}\).', teile=[
  t(r'Wie gross ist die Beschleunigung, und wie lange dauert das Bremsen?', r'\(a \approx -3.72\;\text{m/s}^2\), \(t = 3.36\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Geschwindigkeit-Weg-Gesetz mit der Endgeschwindigkeit null.</p>\[ v_0 = 45\;\text{km/h} = 12.5\;\text{m/s} \]\[ 0 = v_0^2 + 2 \cdot a \cdot \Delta s \]\[ a = -\frac{v_0^2}{2 \cdot \Delta s} \]\[ a = -\frac{(12.5\;\text{m/s})^2}{2 \cdot 21.0\;\text{m}} \approx -3.72\;\text{m/s}^2 \]<p>Die Zeit folgt aus \(0 = v_0 + a \cdot t\):</p>\[ t = -\frac{v_0}{a} \]\[ t = \frac{12.5\;\text{m/s}}{3.720\;\text{m/s}^2} \approx 3.36\;\text{s} \]<p>Das Minus bedeutet, dass die Beschleunigung gegen die Fahrtrichtung zeigt.</p>',
    '(bremse(45*km/h, 21.0*m), 45*km/h/(-bremse(45*km/h, 21.0*m)))', werte=dict(v_0='45*km/h', a='-((45*km/h)**2)/(2*(21.0*m))', Ds='21.0*m', t='2*(21.0*m)/(45*km/h)')),
  t(r'Wie schnell ist der Motorroller noch nach \(15.0\;\text{m}\) Bremsweg?', r'\(v \approx 6.68\;\text{m/s} \approx 24.1\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> dasselbe Gesetz, jetzt mit \(\Delta s = 15.0\;\text{m}\).</p>\[ v = \sqrt{v_0^2 + 2 \cdot a \cdot \Delta s} \]\[ 2 \cdot a \cdot \Delta s = 2 \cdot (-3.720\;\text{m/s}^2) \cdot 15.0\;\text{m} \]\[ 2 \cdot a \cdot \Delta s = -111.6\;\text{m}^2/\text{s}^2 \]\[ v = \sqrt{156.25\;\text{m}^2/\text{s}^2 - 111.6\;\text{m}^2/\text{s}^2} \]\[ v \approx 6.68\;\text{m/s} \]<p>Mehr als zwei Drittel des Bremswegs sind vorbei, aber der Motorroller ist noch über halb so schnell wie am Anfang. Das meiste Tempo verliert er auf den letzten Metern.</p>',
    'bis_weg(45*km/h, bremse(45*km/h, 21.0*m), 15.0*m)[1]', werte=dict(v_0='45*km/h', a='-((45*km/h)**2)/(2*(21.0*m))', Ds='15.0*m', v='bis_weg(45*km/h, bremse(45*km/h, 21.0*m), 15.0*m)[1]')),
  w(r'Wie gross wäre der Bremsweg bei doppelter Geschwindigkeit und gleicher Beschleunigung, verglichen mit jetzt?', FAKTOR, 'viermal so gross',
    r'<p>In \(\Delta s = -\frac{v_0^2}{2 \cdot a}\) steht die Geschwindigkeit im Quadrat. Doppelt so schnell heisst doppelt so lange bremsen, und das bei doppelt so grosser mittlerer Geschwindigkeit: \(2 \cdot 2 = 4\).</p>',
    'mal(lauf(24*m/s, (-(4*m/s**2), 6*s))[0]/lauf(12*m/s, (-(4*m/s**2), 3*s))[0])', werte=dict(v_0='45*km/h', a='-((45*km/h)**2)/(2*(21.0*m))', Ds='21.0*m')),
 ]),

 dict(id='bk6', abschnitt='B', kompetenz='4.1-3', stufe='kern', titel='Abschrankung auf dem Veloweg', lernen='anhalten', figur=f_abschrankung(),
  auftrag=r'Eine Fahrerin fährt mit dem E-Bike aus dem Stand los. Sie beschleunigt \(5.0\;\text{s}\) lang mit \(1.6\;\text{m/s}^2\) und fährt dann \(3.0\;\text{s}\) mit konstanter Geschwindigkeit. In diesem Augenblick sieht sie \(12.0\;\text{m}\) vor sich eine Abschrankung. Während der Reaktionszeit von \(0.80\;\text{s}\) bleibt die Geschwindigkeit gleich, danach bremst sie mit \(-4.0\;\text{m/s}^2\).', teile=[
  t(r'Wie schnell fährt sie, wenn sie die Abschrankung sieht, und wie weit ist sie bis dahin gefahren?', r'\(v_1 = 8.0\;\text{m/s} = 28.8\;\text{km/h}\), \(\Delta s = 44\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Phase für Phase. Die Endgeschwindigkeit der ersten Phase bleibt in der zweiten gleich.</p>\[ v_1 = a_1 \cdot t_1 \]\[ v_1 = 1.6\;\text{m/s}^2 \cdot 5.0\;\text{s} = 8.0\;\text{m/s} \]<p>Die Wege sind Flächen im \(v\)-\(t\)-Diagramm, ein Dreieck und ein Rechteck:</p>\[ \Delta s_1 = \frac{1}{2} \cdot 8.0\;\text{m/s} \cdot 5.0\;\text{s} = 20\;\text{m} \]\[ \Delta s_2 = 8.0\;\text{m/s} \cdot 3.0\;\text{s} = 24\;\text{m} \]\[ \Delta s = 20\;\text{m} + 24\;\text{m} = 44\;\text{m} \]',
    '(lauf(0*m/s, (1.6*m/s**2, 5.0*s))[1], lauf(0*m/s, (1.6*m/s**2, 5.0*s), (0*m/s**2, 3.0*s))[0])', werte=dict(a_1='1.6*m/s**2', t_1='5.0*s', v_1='8.0*m/s', Ds_1='20*m', Ds_2='24*m', Ds='44*m')),
  t(r'Mit welcher Geschwindigkeit prallt sie auf die Abschrankung?', r'\(v \approx 4.38\;\text{m/s} \approx 15.8\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> Zuerst der Reaktionsweg, dann bleibt der Rest zum Bremsen.</p>\[ \Delta s_R = v_1 \cdot t_R \]\[ \Delta s_R = 8.0\;\text{m/s} \cdot 0.80\;\text{s} = 6.4\;\text{m} \]\[ \Delta s_B = 12.0\;\text{m} - 6.4\;\text{m} = 5.6\;\text{m} \]<p>Geschwindigkeit nach dieser Bremsstrecke:</p>\[ v^2 = v_1^2 + 2 \cdot a \cdot \Delta s_B \]\[ v^2 = (8.0\;\text{m/s})^2 - 2 \cdot 4.0\;\text{m/s}^2 \cdot 5.6\;\text{m} \]\[ v^2 = 19.2\;\text{m}^2/\text{s}^2 \]\[ v = \sqrt{19.2\;\text{m}^2/\text{s}^2} \approx 4.38\;\text{m/s} \]<p>Von den \(12.0\;\text{m}\) geht mehr als die Hälfte schon in der Reaktionszeit verloren.</p>',
    'bis_weg(lauf(0*m/s, (1.6*m/s**2, 5.0*s))[1], -(4.0*m/s**2), 12.0*m - 0.80*s*lauf(0*m/s, (1.6*m/s**2, 5.0*s))[1])[1]', werte=dict(v_1='8.0*m/s', t_R='0.80*s', Ds_R='6.4*m', Ds_B='5.6*m', a='-4.0*m/s**2', v='(19.2*m**2/s**2)**0.5')),
  t(r'Zeichne das vollständige \(v\)-\(t\)-Diagramm vom Losfahren bis zum Aufprall. Wie lange dauert diese Fahrt?', r'\(t \approx 9.70\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Es fehlt nur noch die Bremszeit.</p>\[ t_B = \frac{v - v_1}{a} \]\[ t_B = \frac{4.382\;\text{m/s} - 8.0\;\text{m/s}}{-4.0\;\text{m/s}^2} \approx 0.905\;\text{s} \]\[ t = 5.0\;\text{s} + 3.0\;\text{s} + 0.80\;\text{s} + 0.905\;\text{s} \]\[ t \approx 9.70\;\text{s} \]<p>Im Diagramm gibt jede Phase ein Geradenstück. Am Schluss fällt die Linie nicht auf null, denn beim Aufprall fährt sie noch. Die Fläche in der Reaktionszeit und beim Bremsen ist zusammen \(12.0\;\text{m}\).</p>',
    '5.0*s + 3.0*s + 0.80*s + bis_weg(lauf(0*m/s, (1.6*m/s**2, 5.0*s))[1], -(4.0*m/s**2), 12.0*m - 0.80*s*lauf(0*m/s, (1.6*m/s**2, 5.0*s))[1])[0]', karo=70, werte=dict(v_1='(8.0*m/s)', a='-4.0*m/s**2', v='(19.2*m**2/s**2)**0.5', t_B='(8.0*m/s - (19.2*m**2/s**2)**0.5)/(4.0*m/s**2)', t='8.80*s + (8.0*m/s - (19.2*m**2/s**2)**0.5)/(4.0*m/s**2)'),
    figur_loesung=vt_bild([(0, 0), (5, 8), (8.8, 8), (8.8 + (8 - 19.2 ** 0.5) / 4, 19.2 ** 0.5)], 11, 1, 10, 2, 'Geschwindigkeit-Zeit-Diagramm: auf 8 Meter pro Sekunde bei 5 Sekunden, gleich bis 8.8 Sekunden, dann hinunter auf 4.4 Meter pro Sekunde bei 9.7 Sekunden.',
                          [([(0, 0), (5, 8), (8, 8), (8, 0)], GRUEN, '44 m', (5.3, 3)), ([(8, 0), (8, 8), (8.8, 8), (8.8 + (8 - 19.2 ** 0.5) / 4, 19.2 ** 0.5), (8.8 + (8 - 19.2 ** 0.5) / 4, 0)], ROT, '12 m', (8.87, 3))])),
  t(r'Bei welchem Abstand wäre sie gerade noch vor der Abschrankung stehen geblieben?', r'\(\Delta s = 14.4\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Anhalteweg gleich Reaktionsweg plus ganzer Bremsweg.</p>\[ \Delta s_B = -\frac{v_1^2}{2 \cdot a} \]\[ \Delta s_B = \frac{(8.0\;\text{m/s})^2}{2 \cdot 4.0\;\text{m/s}^2} = 8.0\;\text{m} \]\[ \Delta s = 6.4\;\text{m} + 8.0\;\text{m} = 14.4\;\text{m} \]<p>Es fehlen nur \(2.4\;\text{m}\). Trotzdem ist sie bei der Abschrankung noch mehr als halb so schnell wie am Anfang des Bremsens.</p>',
    '(lambda v: lauf(v, (0*m/s**2, 0.80*s), (-(4.0*m/s**2), v/(4.0*m/s**2)))[0])(lauf(0*m/s, (1.6*m/s**2, 5.0*s))[1])', werte=dict(v_1='(8.0*m/s)', a='-4.0*m/s**2', Ds_B='8.0*m', Ds='14.4*m')),
 ]),

 dict(id='bk7', abschnitt='B', kompetenz='4.1-3', stufe='kern', titel='Expresslift im Hochhaus', lernen='zug', figur=f_hochhaus(),
  auftrag=r'Ein Expresslift fährt ohne Halt \(90.0\;\text{m}\) nach oben. Er beschleunigt gleichmässig und erreicht nach \(4.0\;\text{s}\) die Geschwindigkeit \(6.0\;\text{m/s}\). Dann fährt er gleichförmig. Auf den letzten \(15.0\;\text{m}\) bremst er gleichmässig bis zum Stillstand.', teile=[
  t(r'Berechne die Beschleunigung beim Anfahren und beim Bremsen.', r'\(a_1 = 1.5\;\text{m/s}^2\), \(a_3 = -1.2\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Beim Anfahren ist die Zeit bekannt, beim Bremsen der Weg. Das braucht zwei verschiedene Gleichungen.</p>\[ a_1 = \frac{v}{t_1} = \frac{6.0\;\text{m/s}}{4.0\;\text{s}} = 1.5\;\text{m/s}^2 \]\[ 0 = v^2 + 2 \cdot a_3 \cdot \Delta s_3 \]\[ a_3 = -\frac{v^2}{2 \cdot \Delta s_3} \]\[ a_3 = -\frac{(6.0\;\text{m/s})^2}{2 \cdot 15.0\;\text{m}} = -1.2\;\text{m/s}^2 \]',
    '(6.0*m/s/(4.0*s), bremse(6.0*m/s, 15.0*m))', werte=dict(v='6.0*m/s', t_1='4.0*s', a_1='1.5*m/s**2', a_3='-1.2*m/s**2', Ds_3='15.0*m')),
  t(r'Wie lange dauert die ganze Fahrt? Zeichne dazu das \(v\)-\(t\)-Diagramm.', r'\(t = 19.5\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Zeit für jede Phase, für die mittlere braucht es zuerst ihren Weg.</p>\[ \Delta s_1 = \frac{1}{2} \cdot 6.0\;\text{m/s} \cdot 4.0\;\text{s} = 12\;\text{m} \]\[ \Delta s_2 = 90.0\;\text{m} - 12\;\text{m} - 15.0\;\text{m} = 63\;\text{m} \]\[ t_2 = \frac{63\;\text{m}}{6.0\;\text{m/s}} = 10.5\;\text{s} \]<p>Beim Bremsen ist die mittlere Geschwindigkeit \(3.0\;\text{m/s}\):</p>\[ t_3 = \frac{15.0\;\text{m}}{3.0\;\text{m/s}} = 5.0\;\text{s} \]\[ t = 4.0\;\text{s} + 10.5\;\text{s} + 5.0\;\text{s} = 19.5\;\text{s} \]<p>Ein häufiger Fehler ist, die ganzen \(90.0\;\text{m}\) durch \(6.0\;\text{m/s}\) zu teilen. Anfahren und Bremsen kosten zusätzlich Zeit.</p>',
    '4.0*s + (90.0*m - 15.0*m - lauf(0*m/s, (6.0*m/s/(4.0*s), 4.0*s))[0])/(6.0*m/s) + 6.0*m/s/(-bremse(6.0*m/s, 15.0*m))', karo=60, werte=dict(Ds_1='12*m', Ds_2='63*m', t_2='10.5*s', t_3='5.0*s', t='19.5*s'),
    figur_loesung=vt_bild([(0, 0), (4, 6), (14.5, 6), (19.5, 0)], 20, 2, 8, 2, 'Geschwindigkeit-Zeit-Diagramm: auf 6 Meter pro Sekunde bei 4 Sekunden, gleich bis 14.5 Sekunden, hinunter auf null bei 19.5 Sekunden. Teilflächen 12, 63 und 15 Meter.',
                          [([(0, 0), (4, 6), (4, 0)], GRUEN, '12 m', (2.7, 0.5)), ([(4, 0), (4, 6), (14.5, 6), (14.5, 0)], BLAU, '63 m', (9.2, 2.7)), ([(14.5, 0), (14.5, 6), (19.5, 0)], GRUEN, '15 m', (16.2, 0.5))])),
 ]),

 dict(id='bk8', abschnitt='B', kompetenz='4.1-3', stufe='kern', titel='Zwei Lieferdrohnen', lernen='scheitel', figur=f_daecher(),
  auftrag=r'Zwei Lieferdrohnen stehen auf Dächern, die \(900\;\text{m}\) voneinander entfernt sind. Sie fliegen auf derselben Höhe aufeinander zu. Drohne 1 beschleunigt aus dem Stand \(6.0\;\text{s}\) lang mit \(2.0\;\text{m/s}^2\) und fliegt dann gleichförmig weiter. Drohne 2 startet \(10\;\text{s}\) später, beschleunigt \(4.0\;\text{s}\) lang mit \(2.5\;\text{m/s}^2\) und fliegt dann ebenfalls gleichförmig.', teile=[
  t(r'Berechne für beide Drohnen die Endgeschwindigkeit und den Weg während des Beschleunigens.', r'\(v_1 = 12\;\text{m/s}\), \(\Delta s_1 = 36\;\text{m}\), \(v_2 = 10\;\text{m/s}\), \(\Delta s_2 = 20\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> beide Male Beschleunigung aus dem Stand, \(v = a \cdot t\) und \(\Delta s = \frac{1}{2} \cdot a \cdot t^2\).</p>\[ v_1 = 2.0\;\text{m/s}^2 \cdot 6.0\;\text{s} = 12\;\text{m/s} \]\[ \Delta s_1 = \frac{1}{2} \cdot 2.0\;\text{m/s}^2 \cdot (6.0\;\text{s})^2 = 36\;\text{m} \]\[ v_2 = 2.5\;\text{m/s}^2 \cdot 4.0\;\text{s} = 10\;\text{m/s} \]\[ \Delta s_2 = \frac{1}{2} \cdot 2.5\;\text{m/s}^2 \cdot (4.0\;\text{s})^2 = 20\;\text{m} \]',
    '(lauf(0*m/s, (2.0*m/s**2, 6.0*s))[1], lauf(0*m/s, (2.0*m/s**2, 6.0*s))[0], lauf(0*m/s, (2.5*m/s**2, 4.0*s))[1], lauf(0*m/s, (2.5*m/s**2, 4.0*s))[0])',
    werte=dict(v_1='12*m/s', v_2='10*m/s', Ds_1='36*m', Ds_2='20*m', a='2.0*m/s**2', t='6.0*s', v='12*m/s', Ds='36*m')),
  t(r'Wann nach dem Start von Drohne 1 begegnen sie sich, und wie weit ist das vom Startplatz der Drohne 1 entfernt?', r'\(t = 48\;\text{s}\), \(s = 540\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Die Zeit \(t\) läuft ab dem Start von Drohne 1, der Ort zählt ab ihrem Startplatz. Wenn beide gleichförmig fliegen, gilt für die Orte:</p>\[ s_1 = 36\;\text{m} + 12\;\text{m/s} \cdot (t - 6.0\;\text{s}) \]\[ s_1 = 12\;\text{m/s} \cdot t - 36\;\text{m} \]<p>Drohne 2 fliegt ab \(10\;\text{s} + 4.0\;\text{s} = 14\;\text{s}\) gleichförmig und hat dann \(20\;\text{m}\) hinter sich:</p>\[ s_2 = 880\;\text{m} - 10\;\text{m/s} \cdot (t - 14\;\text{s}) \]\[ s_2 = 1020\;\text{m} - 10\;\text{m/s} \cdot t \]<p>Bei der Begegnung ist \(s_1 = s_2\):</p>\[ 22\;\text{m/s} \cdot t = 1056\;\text{m} \]\[ t = \frac{1056\;\text{m}}{22\;\text{m/s}} = 48\;\text{s} \]\[ s = 12\;\text{m/s} \cdot 48\;\text{s} - 36\;\text{m} = 540\;\text{m} \]<p>Kontrolle: Drohne 2 hat dann \(20\;\text{m} + 10\;\text{m/s} \cdot 34\;\text{s} = 360\;\text{m}\) zurückgelegt, zusammen sind es \(900\;\text{m}\). Beide sind längst gleichförmig unterwegs, der Ansatz passt also.</p>',
    'schnitt(anfahrt_bis(0*m, 2.0*m/s**2, 2.0*m/s**2*(6.0*s)), anfahrt_bis(900*m, -(2.5*m/s**2), -(2.5*m/s**2*(4.0*s)), 10*s))', werte=dict(t='48*s', s='540*m', s_1='540*m', s_2='540*m'),
    figur_loesung=graph([(kurve(anfahrt_bis(0, 2, 12), 0, 60, 60), GRUEN, '1', (22, 300)), (kurve(anfahrt_bis(900, -2.5, -10, 10), 0, 60, 60), BLAU, '2', (30, 800))], 60, 10, 900, 150, ZEITEN, ORT, 'Ort-Zeit-Diagramm: Drohne 1 startet bei null und steigt nach 6 Sekunden gerade an. Drohne 2 startet nach 10 Sekunden bei 900 Metern und fällt. Schnittpunkt bei 48 Sekunden und 540 Metern.', punkte=[(48, 540, '', 'end')])),
 ]),

 dict(id='bv1', abschnitt='B', kompetenz='4.1-3', stufe='vertiefung', titel='Stabübergabe', figur=f_staffel(),
  auftrag=r'Bei einem Staffellauf kommt Läuferin 1 mit konstant \(8.0\;\text{m/s}\) an. Wenn sie noch den Abstand \(d\) hat, startet Läuferin 2 aus dem Stand mit der Beschleunigung \(2.5\;\text{m/s}^2\). Übergeben wird, wenn beide auf gleicher Höhe sind. Die Länge der Arme bleibt unberücksichtigt.', teile=[
  t(r'Wie gross muss \(d\) sein, damit beide bei der Übergabe gleich schnell sind?', r'\(d = 12.8\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Zuerst die Zeit, bis Läuferin 2 \(8.0\;\text{m/s}\) erreicht.</p>\[ t = \frac{v}{a} = \frac{8.0\;\text{m/s}}{2.5\;\text{m/s}^2} = 3.2\;\text{s} \]\[ \Delta s_1 = 8.0\;\text{m/s} \cdot 3.2\;\text{s} = 25.6\;\text{m} \]\[ \Delta s_2 = \frac{1}{2} \cdot 2.5\;\text{m/s}^2 \cdot (3.2\;\text{s})^2 = 12.8\;\text{m} \]<p>Läuferin 1 läuft um den Abstand \(d\) weiter:</p>\[ d = \Delta s_1 - \Delta s_2 = 12.8\;\text{m} \]',
    '8.0*m/s*(8.0*m/s/(2.5*m/s**2)) - lauf(0*m/s, (2.5*m/s**2, 8.0*m/s/(2.5*m/s**2)))[0]', werte=dict(d='12.8*m', v='8.0*m/s', a='2.5*m/s**2', t='3.2*s', Ds_1='25.6*m', Ds_2='12.8*m')),
  t(r'Läuferin 2 startet zu spät, der Abstand ist nur noch \(10.0\;\text{m}\). Nach welcher Zeit sind beide auf gleicher Höhe, und wie schnell ist Läuferin 2 dann?', r'\(t \approx 1.70\;\text{s}\), \(v_2 \approx 4.26\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> gleicher Ort, gemessen vom Startplatz der Läuferin 2 aus.</p>\[ 8.0\;\text{m/s} \cdot t - 10.0\;\text{m} = \frac{1}{2} \cdot 2.5\;\text{m/s}^2 \cdot t^2 \]<p>Das ist eine quadratische Gleichung. Geordnet und in Zahlen (\(t\) in Sekunden) heisst sie \(1.25 \cdot x^2 - 8.0 \cdot x + 10.0 = 0\), wobei \(x\) für den Zahlenwert von \(t\) steht.</p>\[ x = \frac{8.0 - \sqrt{8.0^2 - 4 \cdot 1.25 \cdot 10.0}}{2 \cdot 1.25} \]\[ x \approx 1.703 \]\[ v_2 = 2.5\;\text{m/s}^2 \cdot 1.703\;\text{s} \approx 4.26\;\text{m/s} \]<p>Die zweite Lösung \(4.70\;\text{s}\) gehört zu einem späteren Zeitpunkt, an dem Läuferin 2 schneller ist und wieder vorbeiläuft. Bei der ersten Begegnung ist sie erst halb so schnell wie Läuferin 1.</p>',
    '(schnitt(gerade(-(10.0*m), 8.0*m/s), anfahrt_bis(0*m, 2.5*m/s**2, 1000), 3.2)[0], 2.5*m/s**2*schnitt(gerade(-(10.0*m), 8.0*m/s), anfahrt_bis(0*m, 2.5*m/s**2, 1000), 3.2)[0])',
    werte=dict(t='schnitt(gerade(-(10.0*m), 8.0*m/s), anfahrt_bis(0*m, 2.5*m/s**2, 1000), 3.2)[0]', x='schnitt(gerade(-(10.0*m), 8.0*m/s), anfahrt_bis(0*m, 2.5*m/s**2, 1000), 3.2)[0]/(1*s)', v_2='2.5*m/s**2*schnitt(gerade(-(10.0*m), 8.0*m/s), anfahrt_bis(0*m, 2.5*m/s**2, 1000), 3.2)[0]')),
  w(r'Läuferin 2 startet zu früh, der Abstand ist noch \(15.0\;\text{m}\). Beide laufen so weiter. «Läuferin 1 kommt nie ganz an Läuferin 2 heran.»', RF, 'Richtig',
    r'<p>Am nächsten kommt sie ihr, wenn beide gleich schnell sind, also nach \(3.2\;\text{s}\). Bis dahin holt Läuferin 1 genau \(12.8\;\text{m}\) auf:</p>\[ 15.0\;\text{m} - 12.8\;\text{m} = 2.2\;\text{m} \]<p>Dieser Abstand bleibt übrig, danach wird er wieder grösser. In der quadratischen Gleichung steht dann unter der Wurzel eine negative Zahl.</p>',
    'urteil(min(anfahrt_bis(15.0*m, 2.5*m/s**2, 1000)(i/1000) - gerade(0*m, 8.0*m/s)(i/1000) for i in range(10000)) > 0)', werte=dict(t='3.2*s')),
 ]),

 dict(id='bv2', abschnitt='B', kompetenz='4.1-3', stufe='vertiefung', titel='Rollbrett auf der Rampe', figur=f_rampe(),
  auftrag=r'Ein leeres Rollbrett wird unten an einer langen Rampe mit \(3.0\;\text{m/s}\) losgelassen und rollt hinauf. Seine Beschleunigung ist während der ganzen Bewegung \(-1.2\;\text{m/s}^2\), hangaufwärts positiv gezählt.', teile=[
  t(r'Wie weit rollt es hinauf, und wann ist es wieder unten?', r'\(\Delta s = 3.75\;\text{m}\), \(t = 5.0\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Am höchsten Punkt ist die Geschwindigkeit null.</p>\[ 0 = v_0^2 + 2 \cdot a \cdot \Delta s \]\[ \Delta s = -\frac{v_0^2}{2 \cdot a} \]\[ \Delta s = \frac{(3.0\;\text{m/s})^2}{2 \cdot 1.2\;\text{m/s}^2} = 3.75\;\text{m} \]<p>Bis dorthin dauert es:</p>\[ t_1 = -\frac{v_0}{a} = \frac{3.0\;\text{m/s}}{1.2\;\text{m/s}^2} = 2.5\;\text{s} \]<p>Die Beschleunigung bleibt dieselbe, darum dauert der Rückweg gleich lang:</p>\[ t = 2 \cdot 2.5\;\text{s} = 5.0\;\text{s} \]',
    '(lauf(3.0*m/s, (-(1.2*m/s**2), 3.0*m/s/(1.2*m/s**2)))[0], schnitt(lambda x: lauf(3.0*m/s, (-(1.2*m/s**2), x*s))[0].v if x > 1 else 1, lambda x: 0, 10)[0])', werte=dict(v_0='3.0*m/s', a='-1.2*m/s**2', Ds='3.75*m', t_1='2.5*s', t='5.0*s')),
  t(r'Zu welchen Zeiten ist das Rollbrett \(3.0\;\text{m}\) vom Start entfernt, und welche Geschwindigkeit hat es dann?', r'\(t_1 \approx 1.38\;\text{s}\) mit \(v_1 \approx 1.34\;\text{m/s}\), \(t_2 \approx 3.62\;\text{s}\) mit \(v_2 \approx -1.34\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Ohne Zeit geht es am schnellsten, zuerst die Geschwindigkeit.</p>\[ v^2 = v_0^2 + 2 \cdot a \cdot \Delta s \]\[ v^2 = (3.0\;\text{m/s})^2 - 2 \cdot 1.2\;\text{m/s}^2 \cdot 3.0\;\text{m} \]\[ v^2 = 1.8\;\text{m}^2/\text{s}^2 \]\[ v_1 = \sqrt{1.8\;\text{m}^2/\text{s}^2} \approx 1.342\;\text{m/s} \]<p>Auch \(v_2 = -1.342\;\text{m/s}\) erfüllt die Gleichung: Das Rollbrett kommt zweimal vorbei, einmal hinauf und einmal hinunter. Die Zeiten:</p>\[ t_1 = \frac{v_1 - v_0}{a} = \frac{1.342\;\text{m/s} - 3.0\;\text{m/s}}{-1.2\;\text{m/s}^2} \]\[ t_1 \approx 1.38\;\text{s} \]\[ t_2 = \frac{v_2 - v_0}{a} = \frac{-1.342\;\text{m/s} - 3.0\;\text{m/s}}{-1.2\;\text{m/s}^2} \]\[ t_2 \approx 3.62\;\text{s} \]<p>Die beiden Zeiten liegen gleich weit vor und nach dem Umkehrpunkt bei \(2.5\;\text{s}\).</p>',
    '(bis_weg(3.0*m/s, -(1.2*m/s**2), 3.0*m)[0], bis_weg(3.0*m/s, -(1.2*m/s**2), 3.0*m)[1], 2*(3.0*m/s)/(1.2*m/s**2) - bis_weg(3.0*m/s, -(1.2*m/s**2), 3.0*m)[0], -(bis_weg(3.0*m/s, -(1.2*m/s**2), 3.0*m)[1]))',
    werte=dict(v_0='3.0*m/s', a='-1.2*m/s**2', Ds='3.0*m', v='bis_weg(3.0*m/s, -(1.2*m/s**2), 3.0*m)[1]', v_1='bis_weg(3.0*m/s, -(1.2*m/s**2), 3.0*m)[1]', v_2='-bis_weg(3.0*m/s, -(1.2*m/s**2), 3.0*m)[1]', t_1='bis_weg(3.0*m/s, -(1.2*m/s**2), 3.0*m)[0]', t_2='5.0*s - bis_weg(3.0*m/s, -(1.2*m/s**2), 3.0*m)[0]'),
    figur_loesung=graph([(kurve(lambda x: 3 * x - 0.6 * x * x, 0, 5), BLAU, '', (0, 0)), ([(0, 3), (5, 3)], FEIN, '', (0, 0))], 6, 1, 4, 1, ZEITEN, ORT, 'Ort-Zeit-Diagramm: Parabel von null auf 3.75 Meter bei 2.5 Sekunden und zurück auf null bei 5 Sekunden. Sie schneidet die Linie bei 3 Metern zweimal.', punkte=[(1.382, 3, '', 'end'), (3.618, 3, '', 'start')])),
 ]),

 # ── C Freier Fall und senkrechter Wurf ───────────────────────────────────────────────────────────
 dict(id='ck1', abschnitt='C', kompetenz='4.1-3', stufe='kern', titel='Zapfen von der Tanne', lernen='fall',
  auftrag=r'Ein Tannzapfen löst sich und fällt aus der Ruhe zu Boden. Der Luftwiderstand ist vernachlässigt.', teile=[
  w(r'Ein zweiter Zapfen ist doppelt so lange unterwegs. Seine Fallhöhe ist …', FAKTOR, 'viermal so gross',
    r'<p>In \(h = \frac{1}{2} \cdot g \cdot t^2\) steht die Zeit im Quadrat. Doppelte Zeit gibt \(2 \cdot 2 = 4\) mal so viel Höhe.</p>',
    'mal(lauf(0*m/s, (g, 1.6*s))[0]/lauf(0*m/s, (g, 0.8*s))[0])', werte=dict(h='lauf(0*m/s, (g, 0.8*s))[0]', t='(0.8*s)')),
  w(r'Er kommt am Boden mit einer Geschwindigkeit an, die … ist.', FAKTOR, 'doppelt so gross',
    r'<p>Die Geschwindigkeit wächst gleichmässig mit der Zeit, \(v = g \cdot t\). Der Zapfen wird in jeder Sekunde um \(9.81\;\text{m/s}\) schneller.</p>',
    'mal(lauf(0*m/s, (g, 1.6*s))[1]/lauf(0*m/s, (g, 0.8*s))[1])', werte=dict(v='lauf(0*m/s, (g, 0.8*s))[1]', t='(0.8*s)')),
  w(r'Jemand wirft einen Zapfen senkrecht nach oben. «Am höchsten Punkt ist seine Beschleunigung null.»', RF, 'Falsch',
    r'<p>Null ist dort nur die Geschwindigkeit. Die Beschleunigung ist die ganze Zeit \(g\) nach unten. Wäre sie am höchsten Punkt null, bliebe der Zapfen dort stehen.</p>',
    'urteil(abs((lauf(5*m/s, (-g, 5*m/s/g + 0.01*s))[1] - lauf(5*m/s, (-g, 5*m/s/g - 0.01*s))[1]).v) < 1e-6)'),
 ]),

 dict(id='ck2', abschnitt='C', kompetenz='4.1-3', stufe='kern', titel='Falltest für ein Smartphone', lernen='fall', figur=f_falltest(),
  auftrag=r'In einem Prüflabor lässt ein Greifer ein Smartphone aus der Ruhe auf eine Stahlplatte fallen. Der Luftwiderstand ist vernachlässigt.', teile=[
  t(r'Die Fallhöhe beträgt \(1.80\;\text{m}\). Wie lange dauert der Fall, und mit welcher Geschwindigkeit schlägt das Smartphone auf?', r'\(t \approx 0.606\;\text{s}\), \(v \approx 5.94\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> freier Fall aus der Ruhe.</p>\[ h = \frac{1}{2} \cdot g \cdot t^2 \]\[ t = \sqrt{\frac{2 \cdot h}{g}} \]\[ t = \sqrt{\frac{2 \cdot 1.80\;\text{m}}{9.81\;\text{m/s}^2}} \approx 0.606\;\text{s} \]\[ v = g \cdot t \]\[ v = 9.81\;\text{m/s}^2 \cdot 0.6058\;\text{s} \approx 5.94\;\text{m/s} \]<p>Die Masse kommt nicht vor. Ein schwereres Gerät fällt gleich schnell.</p>',
    'tuple(bis_weg(0*m/s, g, 1.80*m))', werte=dict(h='1.80*m', t='bis_weg(0*m/s, g, 1.80*m)[0]', v='bis_weg(0*m/s, g, 1.80*m)[1]')),
  t(r'Für einen strengeren Test soll es mit \(7.0\;\text{m/s}\) aufschlagen. Aus welcher Höhe muss es fallen?', r'\(h \approx 2.50\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Geschwindigkeit bekannt, Zeit nicht gefragt.</p>\[ v^2 = 2 \cdot g \cdot h \]\[ h = \frac{v^2}{2 \cdot g} \]\[ h = \frac{(7.0\;\text{m/s})^2}{2 \cdot 9.81\;\text{m/s}^2} \approx 2.50\;\text{m} \]<p>Die Geschwindigkeit ist nur gut ein Sechstel grösser als vorher, die Höhe aber mehr als ein Drittel.</p>',
    'lauf(0*m/s, (g, 7.0*m/s/g))[0]', werte=dict(h='lauf(0*m/s, (g, 7.0*m/s/g))[0]', v='7.0*m/s')),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='4.1-3', stufe='kern', titel='Springbrunnen', lernen='hoch', figur=f_brunnen(),
  auftrag=r'Aus der Düse eines Springbrunnens schiesst Wasser senkrecht nach oben. Betrachte einen einzelnen Tropfen, der Luftwiderstand ist vernachlässigt.', teile=[
  t(r'Mit welcher Geschwindigkeit muss das Wasser die Düse mindestens verlassen, damit es \(4.5\;\text{m}\) hoch steigt? Wie lange steigt ein Tropfen dann?', r'\(v_0 \approx 9.40\;\text{m/s}\), \(t_S \approx 0.958\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Oben zählt positiv, also ist \(a = -g\). Im Grenzfall ist die Geschwindigkeit in der Höhe \(h\) gerade null.</p>\[ v_0^2 = 2 \cdot g \cdot h \]\[ v_0 = \sqrt{2 \cdot g \cdot h} \]\[ v_0 = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 4.5\;\text{m}} \approx 9.40\;\text{m/s} \]\[ t_S = \frac{v_0}{g} = \frac{9.396\;\text{m/s}}{9.81\;\text{m/s}^2} \approx 0.958\;\text{s} \]<p>Gleich schnell wie beim Austritt ist der Tropfen, wenn er wieder auf der Höhe der Düse ankommt.</p>',
    '(abwurf(4.5*m), gipfel(abwurf(4.5*m))[0])', werte=dict(h='4.5*m', v_0='(2*g*(4.5*m))**0.5', t_S='(2*g*(4.5*m))**0.5/g', a='-g')),
  t(r'Die Pumpe wird stärker eingestellt, jetzt verlässt das Wasser die Düse mit \(11.0\;\text{m/s}\). Wie schnell ist ein Tropfen in \(4.5\;\text{m}\) Höhe, wenn er noch steigt? Wie lange nach dem Austritt ist er dort?', r'\(v \approx 5.72\;\text{m/s}\), \(t \approx 0.538\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> zuerst die Geschwindigkeit in der Höhe \(h\), dann die Zeit aus \(v = v_0 - g \cdot t\).</p>\[ v^2 = v_0^2 - 2 \cdot g \cdot h \]\[ v^2 = (11.0\;\text{m/s})^2 - 2 \cdot 9.81\;\text{m/s}^2 \cdot 4.5\;\text{m} \]\[ v^2 = 32.71\;\text{m}^2/\text{s}^2 \]\[ v = \sqrt{32.71\;\text{m}^2/\text{s}^2} \approx 5.72\;\text{m/s} \]\[ t = \frac{v_0 - v}{g} \]\[ t = \frac{11.0\;\text{m/s} - 5.719\;\text{m/s}}{9.81\;\text{m/s}^2} \approx 0.538\;\text{s} \]<p>Nur \(1.6\;\text{m/s}\) mehr beim Austritt, und in dieser Höhe ist das Wasser noch über halb so schnell wie an der Düse.</p>',
    'flug(11.0*m/s, 4.5*m, True)[::-1]', werte=dict(h='4.5*m', v_0='11.0*m/s', v='flug(11.0*m/s, 4.5*m, True)[1]', t='flug(11.0*m/s, 4.5*m, True)[0]')),
 ]),

 dict(id='ck4', abschnitt='C', kompetenz='4.1-3', stufe='kern', titel='Orange auf den Balkon', lernen='hoch', figur=f_balkon(),
  auftrag=r'Lea wirft eine Orange mit \(9.0\;\text{m/s}\) senkrecht nach oben. Ben steht auf dem Balkon und fängt sie erst, wenn sie wieder herunterfällt, \(2.5\;\text{m}\) über der Abwurfstelle. Der Luftwiderstand ist vernachlässigt.', teile=[
  t(r'Wie lange steigt die Orange, und wie hoch kommt sie über die Abwurfstelle?', r'\(t_S \approx 0.917\;\text{s}\), \(h_{\text{max}} \approx 4.13\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Am höchsten Punkt ist die Geschwindigkeit null, also \(v_0 = g \cdot t_S\).</p>\[ t_S = \frac{v_0}{g} \]\[ t_S = \frac{9.0\;\text{m/s}}{9.81\;\text{m/s}^2} \approx 0.917\;\text{s} \]\[ h_{\text{max}} = \frac{v_0^2}{2 \cdot g} \]\[ h_{\text{max}} = \frac{(9.0\;\text{m/s})^2}{2 \cdot 9.81\;\text{m/s}^2} \approx 4.13\;\text{m} \]',
    'gipfel(9.0*m/s)', werte=dict(v_0='9.0*m/s', t_S='gipfel(9.0*m/s)[0]', h_max='gipfel(9.0*m/s)[1]')),
  t(r'Wie lange nach dem Abwurf fängt Ben die Orange, und wie schnell ist sie dann?', r'\(t \approx 1.49\;\text{s}\), Betrag der Geschwindigkeit \(5.65\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Vom höchsten Punkt aus ist es ein freier Fall über die restliche Höhe.</p>\[ h_2 = 4.128\;\text{m} - 2.5\;\text{m} = 1.628\;\text{m} \]\[ t_2 = \sqrt{\frac{2 \cdot h_2}{g}} \]\[ t_2 = \sqrt{\frac{2 \cdot 1.628\;\text{m}}{9.81\;\text{m/s}^2}} \approx 0.576\;\text{s} \]\[ t = t_S + t_2 \]\[ t = 0.917\;\text{s} + 0.576\;\text{s} \approx 1.49\;\text{s} \]\[ g \cdot t_2 = 9.81\;\text{m/s}^2 \cdot 0.5762\;\text{s} \approx 5.65\;\text{m/s} \]<p>Direkt geht es mit \(y = v_0 \cdot t - \frac{1}{2} \cdot g \cdot t^2\) und der quadratischen Gleichung. Sie hat zwei Lösungen: Die kleinere gehört zum Steigen, die grössere zum Fallen.</p>',
    '(flug(9.0*m/s, 2.5*m)[0], -flug(9.0*m/s, 2.5*m)[1])', werte=dict(v_0='9.0*m/s', t_S='gipfel(9.0*m/s)[0]', h_2='gipfel(9.0*m/s)[1] - 2.5*m', t_2='flug(9.0*m/s, 2.5*m)[0] - gipfel(9.0*m/s)[0]', t='flug(9.0*m/s, 2.5*m)[0]', y='2.5*m')),
  t(r'Zeichne das vollständige \(v\)-\(t\)-Diagramm vom Abwurf bis zum Fangen, oben positiv. Wie gross ist die Steigung der Linie?', r'\(a = -9.81\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Die Geschwindigkeit nimmt gleichmässig ab, \(v = v_0 - g \cdot t\). Das ist eine einzige Gerade ohne Knick, auch am höchsten Punkt. Sie beginnt bei \(9.0\;\text{m/s}\), schneidet die Zeitachse bei \(0.917\;\text{s}\) und endet bei \(-5.65\;\text{m/s}\).</p>\[ a = \frac{\Delta v}{\Delta t} \]\[ a = \frac{-5.65\;\text{m/s} - 9.0\;\text{m/s}}{1.494\;\text{s}} \]\[ a \approx -9.81\;\text{m/s}^2 \]<p>Die Fläche über der Zeitachse ist die Steighöhe \(4.13\;\text{m}\), jene darunter der Weg zurück, \(1.63\;\text{m}\). Die Differenz ist \(2.5\;\text{m}\). Ein häufiger Fehler ist eine V-förmige Linie: Sie zeigt den Betrag, nicht die Geschwindigkeit.</p>',
    '(flug(9.0*m/s, 2.5*m)[1] - 9.0*m/s)/flug(9.0*m/s, 2.5*m)[0]', karo=60, werte=dict(v_0='9.0*m/s', a='-g', Dv='flug(9.0*m/s, 2.5*m)[1] - 9.0*m/s', Dt='flug(9.0*m/s, 2.5*m)[0]', v='flug(9.0*m/s, 2.5*m)[1]', t='flug(9.0*m/s, 2.5*m)[0]'),
    figur_loesung=vt_bild([(0, 9), (1.4936, -5.6524)], 1.6, 0.2, 9, 3, 'Geschwindigkeit-Zeit-Diagramm: eine Gerade von 9 Meter pro Sekunde durch null bei 0.92 Sekunden bis minus 5.65 Meter pro Sekunde bei 1.49 Sekunden.',
                          [([(0, 0), (0, 9), (0.9174, 0)], GRUEN, '4.13 m', (0.27, 2.2)), ([(0.9174, 0), (1.4936, -5.6524), (1.4936, 0)], ROT, '1.63 m', (1.36, 0.9))], ymin=-6)),
 ]),

 dict(id='cv1', abschnitt='C', kompetenz='4.1-3', stufe='vertiefung', titel='Stein an der Klippe', figur=f_klippe(),
  auftrag=r'Jemand wirft an einer Klippe einen Stein mit \(6.0\;\text{m/s}\) senkrecht nach oben. Er verlässt die Hand \(14.0\;\text{m}\) über dem Meer und fällt neben der Klippe ins Wasser. Der Luftwiderstand ist vernachlässigt.', teile=[
  t(r'Nach welcher Zeit und mit welcher Geschwindigkeit trifft der Stein auf das Wasser?', r'\(t \approx 2.41\;\text{s}\), Betrag der Geschwindigkeit \(17.6\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> eine einzige Bewegung mit \(a = -g\). Der Nullpunkt ist die Abwurfstelle, das Wasser liegt bei \(y = -14.0\;\text{m}\).</p>\[ v^2 = v_0^2 - 2 \cdot g \cdot y \]\[ v^2 = (6.0\;\text{m/s})^2 + 2 \cdot 9.81\;\text{m/s}^2 \cdot 14.0\;\text{m} \]\[ v^2 = 310.7\;\text{m}^2/\text{s}^2 \]<p>Der Stein bewegt sich nach unten, also gilt die negative Wurzel:</p>\[ v = -\sqrt{310.7\;\text{m}^2/\text{s}^2} \approx -17.6\;\text{m/s} \]\[ t = \frac{v_0 - v}{g} \]\[ t = \frac{6.0\;\text{m/s} + 17.63\;\text{m/s}}{9.81\;\text{m/s}^2} \approx 2.41\;\text{s} \]<p>Steigen und Fallen einzeln zu rechnen, führt zum selben Resultat, braucht aber mehr Schritte.</p>',
    '(flug(6.0*m/s, -(14.0*m))[0], -flug(6.0*m/s, -(14.0*m))[1])', werte=dict(v_0='6.0*m/s', y='-14.0*m', a='-g', v='flug(6.0*m/s, -(14.0*m))[1]', t='flug(6.0*m/s, -(14.0*m))[0]'),
    figur_loesung=vt_bild([(0, 6), (2.40837, -17.6261)], 2.5, 0.5, 10, 5, 'Geschwindigkeit-Zeit-Diagramm: Gerade von 6 Meter pro Sekunde bis minus 17.6 Meter pro Sekunde bei 2.41 Sekunden.',
                          [([(0, 0), (0, 6), (0.6116, 0)], GRUEN, '', (0, 0)), ([(0.6116, 0), (2.40837, -17.6261), (2.40837, 0)], ROT, '', (0, 0))], ymin=-20)),
  t(r'Ein zweiter Stein wird mit \(6.0\;\text{m/s}\) senkrecht nach unten geworfen. Vergleiche Aufprallgeschwindigkeit und Zeit mit dem ersten Stein.', r'Der Betrag der Geschwindigkeit ist auch \(17.6\;\text{m/s}\), die Zeit nur \(t \approx 1.19\;\text{s}\).',
    r'<p><strong>Ansatz:</strong> dieselben Gleichungen mit \(v_0 = -6.0\;\text{m/s}\). Im Quadrat verschwindet das Vorzeichen, darum ist die Aufprallgeschwindigkeit gleich gross.</p>\[ t = \frac{v_0 - v}{g} \]\[ t = \frac{-6.0\;\text{m/s} + 17.63\;\text{m/s}}{9.81\;\text{m/s}^2} \approx 1.19\;\text{s} \]<p>Anders gesehen: Der erste Stein kommt beim Zurückfallen mit \(6.0\;\text{m/s}\) nach unten wieder an der Hand vorbei. Ab dort bewegen sich beide genau gleich.</p>',
    '(-flug(-(6.0*m/s), -(14.0*m))[1], flug(-(6.0*m/s), -(14.0*m))[0])', werte=dict(v_0='-6.0*m/s', v='flug(-(6.0*m/s), -(14.0*m))[1]', t='flug(-(6.0*m/s), -(14.0*m))[0]')),
 ]),

 dict(id='cv2', abschnitt='C', kompetenz='4.1-3', stufe='vertiefung', titel='Kugel zwischen zwei Lichtschranken', figur=f_fallmessung(),
  auftrag=r'Im Labor fällt eine Stahlkugel aus der Ruhe durch zwei Lichtschranken, die \(0.60\;\text{m}\) übereinander stehen. Die Uhr misst dazwischen \(0.100\;\text{s}\).', teile=[
  t(r'Wie schnell ist die Kugel bei der ersten Lichtschranke?', r'\(v_1 \approx 5.51\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Zwischen den Lichtschranken ist die Bewegung gleichmässig beschleunigt mit der Anfangsgeschwindigkeit \(v_1\), unten zählt positiv.</p>\[ \Delta s = v_1 \cdot t + \frac{1}{2} \cdot g \cdot t^2 \]\[ v_1 = \frac{\Delta s}{t} - \frac{1}{2} \cdot g \cdot t \]\[ v_1 = \frac{0.60\;\text{m}}{0.100\;\text{s}} - \frac{1}{2} \cdot 9.81\;\text{m/s}^2 \cdot 0.100\;\text{s} \]\[ v_1 \approx 5.51\;\text{m/s} \]<p>Weg durch Zeit ergibt nur die Durchschnittsgeschwindigkeit \(6.0\;\text{m/s}\). Bei der ersten Lichtschranke ist die Kugel noch etwas langsamer.</p>',
    'eintritt(0.60*m, 0.100*s)', werte=dict(Ds='0.60*m', t='0.100*s', v_1='eintritt(0.60*m, 0.100*s)')),
  t(r'Wie weit oberhalb der ersten Lichtschranke wurde sie losgelassen?', r'\(h \approx 1.55\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> freier Fall aus der Ruhe bis zur Geschwindigkeit \(v_1\).</p>\[ h = \frac{v_1^2}{2 \cdot g} \]\[ h = \frac{(5.510\;\text{m/s})^2}{2 \cdot 9.81\;\text{m/s}^2} \approx 1.55\;\text{m} \]',
    'lauf(0*m/s, (g, eintritt(0.60*m, 0.100*s)/g))[0]', werte=dict(v_1='eintritt(0.60*m, 0.100*s)', h='lauf(0*m/s, (g, eintritt(0.60*m, 0.100*s)/g))[0]')),
 ]),

 # ── D Waagrechter und schiefer Wurf ──────────────────────────────────────────────────────────────
 dict(id='dk1', abschnitt='D', kompetenz='4.1-3', stufe='kern', titel='Zwei Steine von der Mauer', lernen='unabhaengig', figur=f_mauer(),
  auftrag=r'Stein 1 wird waagrecht von einer Mauer gestossen. Im selben Augenblick wird Stein 2 auf gleicher Höhe losgelassen. Der Boden ist eben, der Luftwiderstand vernachlässigt.', teile=[
  w(r'Welcher Stein ist zuerst am Boden?', ('Stein 1', 'Stein 2', 'beide gleichzeitig'), 'beide gleichzeitig',
    r'<p>Senkrecht machen beide dasselbe: Sie fallen aus der Ruhe mit der Beschleunigung \(g\). Die waagrechte Bewegung von Stein 1 ändert daran nichts. Der Weg von Stein 1 ist länger, dafür ist er auch schneller.</p>',
    'zuerst(wurf(3*m/s, 0*m/s, 2*m)[0], wurf(0*m/s, 0*m/s, 2*m)[0])'),
  w(r'Stein 1 wird doppelt so schnell gestossen. Er landet in einer Entfernung von der Mauer, die … ist.', FAKTOR, 'doppelt so gross',
    r'<p>Die Fallzeit bleibt gleich. Waagrecht gilt \(x = v_0 \cdot t\), die Weite ist also proportional zur Anfangsgeschwindigkeit.</p>',
    'mal(wurf(6*m/s, 0*m/s, 2*m)[1]/wurf(3*m/s, 0*m/s, 2*m)[1])', werte=dict(x='wurf(3*m/s, 0*m/s, 2*m)[1]', v_0='(3*m/s)', t='wurf(3*m/s, 0*m/s, 2*m)[0]')),
  w(r'«Die waagrechte Geschwindigkeit von Stein 1 nimmt während des Fluges ab.»', RF, 'Falsch',
    r'<p>Ohne Luftwiderstand gibt es waagrecht keine Beschleunigung, \(v_x\) bleibt also gleich gross. Nur die senkrechte Geschwindigkeit wächst. Darum wird die Bahn immer steiler.</p>',
    'urteil(wurf(3*m/s, 0*m/s, 2*m)[1]/wurf(3*m/s, 0*m/s, 2*m)[0] < 2.999*m/s)'),
 ]),

 dict(id='dk2', abschnitt='D', kompetenz='4.1-3', stufe='kern', titel='Kies vom Förderband', lernen='tisch', figur=f_foerderband(),
  auftrag=r'Kies verlässt ein waagrechtes Förderband mit \(3.2\;\text{m/s}\), \(2.4\;\text{m}\) über dem Boden. Der Luftwiderstand ist vernachlässigt.', teile=[
  t(r'Wie lange fällt der Kies, und wie weit vom Bandende entfernt landet er?', r'\(t \approx 0.699\;\text{s}\), \(x \approx 2.24\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Die Zeit folgt aus der senkrechten Bewegung, einem freien Fall.</p>\[ h = \frac{1}{2} \cdot g \cdot t^2 \]\[ t = \sqrt{\frac{2 \cdot h}{g}} \]\[ t = \sqrt{\frac{2 \cdot 2.4\;\text{m}}{9.81\;\text{m/s}^2}} \approx 0.699\;\text{s} \]<p>Waagrecht ist die Bewegung gleichförmig:</p>\[ x = v_0 \cdot t \]\[ x = 3.2\;\text{m/s} \cdot 0.6995\;\text{s} \approx 2.24\;\text{m} \]',
    'wurf(3.2*m/s, 0*m/s, 2.4*m)[:2]', werte=dict(h='2.4*m', v_0='3.2*m/s', t='wurf(3.2*m/s, 0*m/s, 2.4*m)[0]', x='wurf(3.2*m/s, 0*m/s, 2.4*m)[1]'),
    figur_loesung=bahn(3.2, 0, 2.4, 3, 0.5, 2.5, 0.5, 78, pfeile=[(0, 'v'), (0.35, 'vxy')], pv=13, alt='Bahnkurve: Der Kies startet 2.4 Meter über dem Boden waagrecht und landet nach 2.24 Metern.')),
  t(r'Mit welcher Geschwindigkeit und unter welchem Winkel zum Boden kommt er an?', r'\(v \approx 7.57\;\text{m/s}\), \(\beta \approx 65.0°\)',
    r'<p><strong>Ansatz:</strong> beide Komponenten bestimmen und zusammensetzen.</p>\[ v_x = v_0 = 3.2\;\text{m/s} \]\[ v_y = g \cdot t \]\[ v_y = 9.81\;\text{m/s}^2 \cdot 0.6995\;\text{s} \approx 6.86\;\text{m/s} \]\[ v = \sqrt{v_x^2 + v_y^2} \]\[ v = \sqrt{(3.2\;\text{m/s})^2 + (6.862\;\text{m/s})^2} \]\[ v \approx 7.57\;\text{m/s} \]\[ \tan(\beta) = \frac{v_y}{v_x} \]\[ \beta = \arctan\left(\frac{6.862\;\text{m/s}}{3.2\;\text{m/s}}\right) \approx 65.0° \]<p>Die beiden Komponenten darf man nicht einfach addieren, sie stehen senkrecht aufeinander. \(v_y\) ist hier der Betrag, der Pfeil zeigt nach unten.</p>',
    'wurf(3.2*m/s, 0*m/s, 2.4*m)[2:]', werte=dict(v_0='3.2*m/s', v_x='3.2*m/s', v_y='bis_weg(0*m/s, g, 2.4*m)[1]', t='bis_weg(0*m/s, g, 2.4*m)[0]', v='wurf(3.2*m/s, 0*m/s, 2.4*m)[2]', beta='wurf(3.2*m/s, 0*m/s, 2.4*m)[3]'),
    figur_loesung=vektoren([('', 3.2, -6.862, GRUEN)], 18, komponenten=('',), winkel=[(-65, 0, 26, 'β')], sym='v', alt='Geschwindigkeit beim Aufprall schräg nach unten mit der waagrechten Komponente v x und der senkrechten Komponente v y, Winkel Beta zur Waagrechten.')),
 ]),

 dict(id='dk3', abschnitt='D', kompetenz='4.1-3', stufe='kern', titel='Pfeil auf die Zielscheibe', lernen='waagrecht', figur=f_bogen(),
  auftrag=r'Eine Bogenschützin schiesst genau waagrecht auf eine Scheibe in \(30.0\;\text{m}\) Entfernung. Der Pfeil trifft \(0.80\;\text{m}\) unterhalb der Abschusshöhe. Der Luftwiderstand ist vernachlässigt.', teile=[
  t(r'Mit welcher Geschwindigkeit hat der Pfeil den Bogen verlassen?', r'\(v_0 \approx 74.3\;\text{m/s} \approx 267\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> Der Fall um \(0.80\;\text{m}\) liefert die Flugzeit.</p>\[ t = \sqrt{\frac{2 \cdot h}{g}} \]\[ t = \sqrt{\frac{2 \cdot 0.80\;\text{m}}{9.81\;\text{m/s}^2}} \approx 0.404\;\text{s} \]<p>In dieser Zeit legt der Pfeil waagrecht \(30.0\;\text{m}\) zurück:</p>\[ v_0 = \frac{x}{t} \]\[ v_0 = \frac{30.0\;\text{m}}{0.4039\;\text{s}} \approx 74.3\;\text{m/s} \]',
    'anfangstempo(0.80*m, 30.0*m)', werte=dict(h='0.80*m', x='30.0*m', t='bis_weg(0*m/s, g, 0.80*m)[0]', v_0='anfangstempo(0.80*m, 30.0*m)')),
  t(r'Die Scheibe steht neu in \(40.0\;\text{m}\) Entfernung, der Abschuss bleibt gleich. Wie weit unterhalb der Abschusshöhe trifft der Pfeil jetzt?', r'\(h \approx 1.42\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Jetzt liefert die waagrechte Bewegung die Zeit.</p>\[ t = \frac{x}{v_0} \]\[ t = \frac{40.0\;\text{m}}{74.28\;\text{m/s}} \approx 0.538\;\text{s} \]\[ h = \frac{1}{2} \cdot g \cdot t^2 \]\[ h = \frac{1}{2} \cdot 9.81\;\text{m/s}^2 \cdot (0.5385\;\text{s})^2 \]\[ h \approx 1.42\;\text{m} \]<p>Die Entfernung ist um einen Drittel grösser, der Pfeil fällt aber um fast \(80\;\%\) weiter. Der Grund ist das Quadrat der Zeit.</p>',
    '-ueber(anfangstempo(0.80*m, 30.0*m), 0*m/s, 40.0*m)[0]', werte=dict(x='40.0*m', v_0='anfangstempo(0.80*m, 30.0*m)', t='40.0*m/anfangstempo(0.80*m, 30.0*m)', h='-ueber(anfangstempo(0.80*m, 30.0*m), 0*m/s, 40.0*m)[0]')),
 ]),

 dict(id='dk4', abschnitt='D', kompetenz='4.1-3', stufe='kern', titel='Wasserstrahl über den Sportplatz', lernen='schief', figur=f_schlauch(),
  auftrag=r'Zum Bewässern liegt ein Schlauch auf dem ebenen Rasen. Das Wasser verlässt die Düse am Boden mit \(18.0\;\text{m/s}\) unter \(42°\) zur Waagrechten. Betrachte einen einzelnen Tropfen, der Luftwiderstand ist vernachlässigt.', teile=[
  t(r'Zerlege die Anfangsgeschwindigkeit in ihre waagrechte und ihre senkrechte Komponente.', r'\(v_{0x} \approx 13.4\;\text{m/s}\), \(v_{0y} \approx 12.0\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> rechtwinkliges Dreieck mit der Hypotenuse \(v_0\).</p>\[ v_{0x} = v_0 \cdot \cos(\alpha) \]\[ v_{0x} = 18.0\;\text{m/s} \cdot \cos(42°) \approx 13.4\;\text{m/s} \]\[ v_{0y} = v_0 \cdot \sin(\alpha) \]\[ v_{0y} = 18.0\;\text{m/s} \cdot \sin(42°) \approx 12.0\;\text{m/s} \]',
    '(18.0*m/s*sin((90 - 42)*grad), 18.0*m/s*cos((90 - 42)*grad))', werte=dict(v_0='18.0*m/s', alpha='42*grad', v_0x='18.0*m/s*sin(48*grad)', v_0y='18.0*m/s*cos(48*grad)'),
    figur_loesung=vektoren([('0', 13.3766, 12.0444, GRUEN)], 10, komponenten=('0',), winkel=[(0, 42, 34, 'α')], sym='v', alt='Anfangsgeschwindigkeit schräg nach oben mit den Komponenten waagrecht und senkrecht.')),
  t(r'Wie lange steigt der Tropfen, und wie hoch kommt er?', r'\(t_S \approx 1.23\;\text{s}\), \(h_{\text{max}} \approx 7.39\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Für die Höhe zählt nur die senkrechte Komponente. Am höchsten Punkt ist sie null.</p>\[ t_S = \frac{v_{0y}}{g} \]\[ t_S = \frac{12.04\;\text{m/s}}{9.81\;\text{m/s}^2} \approx 1.23\;\text{s} \]\[ h_{\text{max}} = \frac{v_{0y}^2}{2 \cdot g} \]\[ h_{\text{max}} = \frac{(12.04\;\text{m/s})^2}{2 \cdot 9.81\;\text{m/s}^2} \approx 7.39\;\text{m} \]<p>Der Tropfen steht oben nicht still. Er fliegt dort mit \(13.4\;\text{m/s}\) waagrecht weiter.</p>',
    'gipfel(18.0*m/s*sin(42*grad))', werte=dict(v_0y='18.0*m/s*sin(42*grad)', t_S='gipfel(18.0*m/s*sin(42*grad))[0]', h_max='gipfel(18.0*m/s*sin(42*grad))[1]')),
  t(r'Wie weit von der Düse entfernt trifft er auf den Rasen?', r'\(s_x \approx 32.8\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Die Flugzeit ist doppelt so lang wie die Steigzeit, denn der Tropfen landet auf der Höhe der Düse.</p>\[ s_x = v_{0x} \cdot 2 \cdot t_S \]\[ s_x = 13.38\;\text{m/s} \cdot 2 \cdot 1.228\;\text{s} \approx 32.8\;\text{m} \]<p>Mit den stark gerundeten Werten \(13.4\;\text{m/s}\) und \(1.23\;\text{s}\) käme \(33.0\;\text{m}\) heraus.</p>',
    'wurf(18.0*m/s*cos(42*grad), 18.0*m/s*sin(42*grad), 0*m)[1]', werte=dict(v_0x='18.0*m/s*cos(42*grad)', t_S='gipfel(18.0*m/s*sin(42*grad))[0]', s_x='wurf(18.0*m/s*cos(42*grad), 18.0*m/s*sin(42*grad), 0*m)[1]'),
    figur_loesung=bahn(13.3766, 12.0444, 0, 35, 5, 10, 2.5, 8.2, pfeile=[(0, 'v'), (1.22776, 'v'), (1.85, 'vxy')], pv=3.2, alt='Bahnkurve eines Wassertropfens: höchster Punkt bei 16.4 Metern Weite und 7.4 Metern Höhe, Landung bei 32.8 Metern.')),
 ]),

 dict(id='dv1', abschnitt='D', kompetenz='4.1-3', stufe='vertiefung', titel='Ende der Wasserrutsche', figur=f_rutsche(),
  auftrag=r'Eine Wasserrutsche endet \(1.20\;\text{m}\) über dem Wasser und ist dort um \(20°\) nach unten geneigt. Eine Schwimmerin verlässt sie mit \(6.0\;\text{m/s}\). Betrachte sie als Massenpunkt, ohne Luftwiderstand.', teile=[
  t(r'Nach welcher Zeit und wie weit vom Ende der Rutsche entfernt, waagrecht gemessen, trifft sie auf das Wasser?', r'\(t \approx 0.328\;\text{s}\), \(x \approx 1.85\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Zerlegen und die senkrechte Bewegung mit unten positiv rechnen. Sie hat schon am Anfang eine Geschwindigkeit nach unten.</p>\[ v_{0x} = 6.0\;\text{m/s} \cdot \cos(20°) \approx 5.638\;\text{m/s} \]\[ v_{0y} = 6.0\;\text{m/s} \cdot \sin(20°) \approx 2.052\;\text{m/s} \]<p>Senkrechte Geschwindigkeit beim Auftreffen, ohne Zeit:</p>\[ v_y^2 = v_{0y}^2 + 2 \cdot g \cdot h \]\[ v_y^2 = (2.052\;\text{m/s})^2 + 2 \cdot 9.81\;\text{m/s}^2 \cdot 1.20\;\text{m} \]\[ v_y^2 \approx 27.76\;\text{m}^2/\text{s}^2 \]\[ v_y = \sqrt{27.76\;\text{m}^2/\text{s}^2} \approx 5.268\;\text{m/s} \]\[ t = \frac{v_y - v_{0y}}{g} \]\[ t = \frac{5.268\;\text{m/s} - 2.052\;\text{m/s}}{9.81\;\text{m/s}^2} \approx 0.328\;\text{s} \]\[ x = v_{0x} \cdot t \]\[ x = 5.638\;\text{m/s} \cdot 0.3278\;\text{s} \approx 1.85\;\text{m} \]<p>So umgehst du die quadratische Gleichung für \(t\).</p>',
    'wurf(6.0*m/s*cos(20*grad), -(6.0*m/s*sin(20*grad)), 1.20*m)[:2]', werte=dict(h='1.20*m', v_0x='6.0*m/s*cos(20*grad)', v_0y='6.0*m/s*sin(20*grad)', v_y='-ueber(6.0*m/s*cos(20*grad), -(6.0*m/s*sin(20*grad)), wurf(6.0*m/s*cos(20*grad), -(6.0*m/s*sin(20*grad)), 1.20*m)[1])[1]', t='wurf(6.0*m/s*cos(20*grad), -(6.0*m/s*sin(20*grad)), 1.20*m)[0]', x='wurf(6.0*m/s*cos(20*grad), -(6.0*m/s*sin(20*grad)), 1.20*m)[1]'),
    figur_loesung=bahn(5.63816, -2.05212, 1.2, 2, 0.5, 1.5, 0.5, 105, pfeile=[(0, 'vxy')], pv=14, alt='Bahnkurve: Start 1.2 Meter über dem Wasser schräg nach unten, Auftreffen nach 1.85 Metern.')),
  t(r'Mit welcher Geschwindigkeit und unter welchem Winkel zur Wasseroberfläche taucht sie ein?', r'\(v \approx 7.72\;\text{m/s}\), \(\beta \approx 43.1°\)',
    r'<p><strong>Ansatz:</strong> \(v_x\) ist unverändert, \(v_y\) ist schon berechnet.</p>\[ v = \sqrt{v_{0x}^2 + v_y^2} \]\[ v = \sqrt{(5.638\;\text{m/s})^2 + (5.268\;\text{m/s})^2} \]\[ v \approx 7.72\;\text{m/s} \]\[ \beta = \arctan\left(\frac{v_y}{v_{0x}}\right) \]\[ \beta = \arctan\left(\frac{5.268\;\text{m/s}}{5.638\;\text{m/s}}\right) \approx 43.1° \]',
    'wurf(6.0*m/s*cos(20*grad), -(6.0*m/s*sin(20*grad)), 1.20*m)[2:]', werte=dict(v_0x='6.0*m/s*cos(20*grad)', v_y='-ueber(6.0*m/s*cos(20*grad), -(6.0*m/s*sin(20*grad)), wurf(6.0*m/s*cos(20*grad), -(6.0*m/s*sin(20*grad)), 1.20*m)[1])[1]', v='wurf(6.0*m/s*cos(20*grad), -(6.0*m/s*sin(20*grad)), 1.20*m)[2]', beta='wurf(6.0*m/s*cos(20*grad), -(6.0*m/s*sin(20*grad)), 1.20*m)[3]', v_x='6.0*m/s*cos(20*grad)')),
 ]),

 dict(id='dv2', abschnitt='D', kompetenz='4.1-3', stufe='vertiefung', titel='Ball über den Zaun', figur=f_zaun(),
  auftrag=r'Ein Kind schiesst einen Ball vom ebenen Boden mit \(12.0\;\text{m/s}\) unter \(50°\) schräg nach oben. \(10.0\;\text{m}\) entfernt steht ein \(3.0\;\text{m}\) hoher Zaun. Rechne mit einem Massenpunkt und ohne Luftwiderstand.', teile=[
  t(r'In welcher Höhe ist der Ball, wenn er beim Zaun ankommt? Fliegt er darüber?', r'\(y \approx 3.67\;\text{m}\), er fliegt rund \(0.67\;\text{m}\) darüber.',
    r'<p><strong>Ansatz:</strong> Die waagrechte Bewegung liefert die Zeit bis zum Zaun.</p>\[ v_{0x} = 12.0\;\text{m/s} \cdot \cos(50°) \approx 7.713\;\text{m/s} \]\[ v_{0y} = 12.0\;\text{m/s} \cdot \sin(50°) \approx 9.193\;\text{m/s} \]\[ t = \frac{x}{v_{0x}} = \frac{10.0\;\text{m}}{7.713\;\text{m/s}} \approx 1.296\;\text{s} \]\[ y = v_{0y} \cdot t - \frac{1}{2} \cdot g \cdot t^2 \]\[ v_{0y} \cdot t = 9.193\;\text{m/s} \cdot 1.2964\;\text{s} \approx 11.92\;\text{m} \]\[ \frac{1}{2} \cdot g \cdot t^2 = \frac{1}{2} \cdot 9.81\;\text{m/s}^2 \cdot (1.2964\;\text{s})^2 \approx 8.24\;\text{m} \]\[ y = 11.918\;\text{m} - 8.244\;\text{m} \approx 3.67\;\text{m} \]',
    '(ueber(12.0*m/s*cos(50*grad), 12.0*m/s*sin(50*grad), 10.0*m)[0], ueber(12.0*m/s*cos(50*grad), 12.0*m/s*sin(50*grad), 10.0*m)[0] - 3.0*m)', werte=dict(x='10.0*m', v_0x='12.0*m/s*cos(50*grad)', v_0y='12.0*m/s*sin(50*grad)', t='10.0*m/(12.0*m/s*cos(50*grad))', y='ueber(12.0*m/s*cos(50*grad), 12.0*m/s*sin(50*grad), 10.0*m)[0]'),
    figur_loesung=bahn(7.71345, 9.19253, 0, 15, 2.5, 5, 1, 16, pfeile=[(0, 'v'), (1.29644, 'v')], pv=6, masse=[('y', 0, 3, 10, '3.0 m')], alt='Bahnkurve des Balls: Bei 10 Metern ist er 3.67 Meter hoch und fliegt schon wieder nach unten.')),
  t(r'Steigt der Ball beim Zaun noch, oder fällt er schon? Berechne dazu \(v_y\).', r'\(v_y \approx -3.53\;\text{m/s}\), er fällt schon.',
    r'<p><strong>Ansatz:</strong> senkrechte Geschwindigkeit nach der Zeit \(t\), oben positiv.</p>\[ v_y = v_{0y} - g \cdot t \]\[ v_y = 9.193\;\text{m/s} - 9.81\;\text{m/s}^2 \cdot 1.2964\;\text{s} \]\[ v_y \approx -3.53\;\text{m/s} \]<p>Das Minus zeigt nach unten.</p>',
    'ueber(12.0*m/s*cos(50*grad), 12.0*m/s*sin(50*grad), 10.0*m)[1]', werte=dict(v_0y='12.0*m/s*sin(50*grad)', t='10.0*m/(12.0*m/s*cos(50*grad))', v_y='ueber(12.0*m/s*cos(50*grad), 12.0*m/s*sin(50*grad), 10.0*m)[1]')),
  t(r'Wie weit hinter dem Zaun landet der Ball?', r'\(\Delta x \approx 4.46\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> ganze Wurfweite minus Abstand zum Zaun.</p>\[ t_S = \frac{v_{0y}}{g} = \frac{9.193\;\text{m/s}}{9.81\;\text{m/s}^2} \approx 0.937\;\text{s} \]\[ s_x = 7.713\;\text{m/s} \cdot 2 \cdot 0.9371\;\text{s} \approx 14.46\;\text{m} \]\[ \Delta x = 14.46\;\text{m} - 10.0\;\text{m} = 4.46\;\text{m} \]',
    'wurf(12.0*m/s*cos(50*grad), 12.0*m/s*sin(50*grad), 0*m)[1] - 10.0*m', werte=dict(v_0y='12.0*m/s*sin(50*grad)', t_S='gipfel(12.0*m/s*sin(50*grad))[0]', s_x='wurf(12.0*m/s*cos(50*grad), 12.0*m/s*sin(50*grad), 0*m)[1]', Dx='wurf(12.0*m/s*cos(50*grad), 12.0*m/s*sin(50*grad), 0*m)[1] - 10.0*m')),
 ]),

 # ── E Geschwindigkeiten zusammensetzen ───────────────────────────────────────────────────────────
 dict(id='ek1', abschnitt='E', kompetenz='4.1-2', stufe='kern', titel='Kellner auf dem Flussschiff', lernen='boot', figur=f_schiff(),
  auftrag=r'Ein Flussschiff fährt mit \(4.0\;\text{m/s}\) am Ufer vorbei. Auf dem Deck geht ein Kellner mit \(1.2\;\text{m/s}\), gemessen auf dem Schiff.', teile=[
  w(r'Der Kellner geht nach vorne. Wie schnell bewegt er sich für jemanden, der am Ufer steht?', ('2.8 m/s', '4.0 m/s', '5.2 m/s'), '5.2 m/s',
    r'<p>Beide Geschwindigkeiten zeigen in dieselbe Richtung, die Pfeile liegen hintereinander:</p>\[ v = v_S + v_K \]\[ v = 4.0\;\text{m/s} + 1.2\;\text{m/s} = 5.2\;\text{m/s} \]',
    'anzeige_v(betrag(lauf(4.0*m/s, (1.2*m/s/(1*s), 1*s))[1]))', werte=dict(v='5.2*m/s', v_S='4.0*m/s', v_K='1.2*m/s')),
  w(r'Er geht nach hinten zum Heck. Wie schnell bewegt sich für ihn ein Gast, der an einem Tisch sitzt?', ('1.2 m/s', '2.8 m/s', '4.0 m/s'), '1.2 m/s',
    r'<p>Der Gast ruht auf dem Schiff. Für den Kellner kommt er mit \(1.2\;\text{m/s}\) entgegen. Das Tempo des Schiffs spielt keine Rolle, denn beide fahren mit. Für das Ufer bewegt sich der Kellner mit \(2.8\;\text{m/s}\).</p>',
    'anzeige_v(betrag(4.0*m/s - (4.0*m/s - 1.2*m/s)))'),
  w(r'Er geht quer über das Deck von der einen Seite zur anderen. «Vom Ufer aus gesehen bewegt er sich mit \(5.2\;\text{m/s}\).»', RF, 'Falsch',
    r'<p>Die Pfeile stehen jetzt senkrecht aufeinander. Die Beträge darf man nicht addieren, es gilt Pythagoras:</p>\[ v = \sqrt{(4.0\;\text{m/s})^2 + (1.2\;\text{m/s})^2} \]\[ v \approx 4.18\;\text{m/s} \]',
    'urteil(abs((betrag(4.0*m/s, 1.2*m/s) - 5.2*m/s).v) < 0.05)', werte=dict(v='betrag(4.0*m/s, 1.2*m/s)')),
 ]),

 dict(id='ek2', abschnitt='E', kompetenz='4.1-2', stufe='kern', titel='Landeanflug mit dem Gleitschirm', lernen='unabhaengig', figur=f_gleitschirm(),
  auftrag=r'Ein Gleitschirm fliegt bei Windstille gleichförmig. Er bewegt sich waagrecht mit \(9.5\;\text{m/s}\) und sinkt gleichzeitig mit \(1.2\;\text{m/s}\).', teile=[
  t(r'Berechne den Betrag seiner Geschwindigkeit und den Winkel, unter dem er sinkt, gemessen zur Waagrechten.', r'\(v \approx 9.58\;\text{m/s}\), \(\alpha \approx 7.2°\)',
    r'<p><strong>Ansatz:</strong> Die Komponenten stehen senkrecht aufeinander.</p>\[ v = \sqrt{v_x^2 + v_y^2} \]\[ v = \sqrt{(9.5\;\text{m/s})^2 + (1.2\;\text{m/s})^2} \]\[ v \approx 9.58\;\text{m/s} \]\[ \tan(\alpha) = \frac{v_y}{v_x} \]\[ \alpha = \arctan\left(\frac{1.2\;\text{m/s}}{9.5\;\text{m/s}}\right) \approx 7.2° \]',
    '(betrag(9.5*m/s, 1.2*m/s), winkel_zu(9.5*m/s, 1.2*m/s))', werte=dict(v_x='9.5*m/s', v_y='1.2*m/s', v='betrag(9.5*m/s, 1.2*m/s)', alpha='winkel_zu(9.5*m/s, 1.2*m/s)'),
    figur_loesung=vektoren([('', 9.5, -1.2, GRUEN)], 22, komponenten=('',), sym='v', alt='Geschwindigkeit flach nach unten mit einer grossen waagrechten und einer kleinen senkrechten Komponente.')),
  t(r'Er ist noch \(240\;\text{m}\) höher als der Landeplatz. Wie weit kommt er bis dorthin in waagrechter Richtung?', r'\(x = 1900\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Beide Bewegungen dauern gleich lang. Die Zeit folgt aus dem Sinken.</p>\[ t = \frac{h}{v_y} = \frac{240\;\text{m}}{1.2\;\text{m/s}} = 200\;\text{s} \]\[ x = v_x \cdot t \]\[ x = 9.5\;\text{m/s} \cdot 200\;\text{s} = 1900\;\text{m} \]<p>Das Verhältnis \(9.5 : 1.2\) sagt dasselbe: Pro Meter Höhe kommt er fast \(8\;\text{m}\) weit.</p>'.replace(r'\(9.5 : 1.2\)', '9.5 zu 1.2'),
    '9.5*m/s*bis_weg(1.2*m/s, 0*m/s**2, 240*m)[0]', genau=True, werte=dict(h='240*m', v_y='1.2*m/s', v_x='9.5*m/s', t='200*s', x='1900*m')),
  t(r'Später fliegt er mit \(11.0\;\text{m/s}\) unter \(15°\) zur Waagrechten nach unten. Berechne die beiden Komponenten.', r'\(v_x \approx 10.6\;\text{m/s}\), \(v_y \approx 2.85\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> umgekehrter Weg, vom Betrag und Winkel zu den Komponenten.</p>\[ v_x = v \cdot \cos(\alpha) \]\[ v_x = 11.0\;\text{m/s} \cdot \cos(15°) \approx 10.6\;\text{m/s} \]\[ v_y = v \cdot \sin(\alpha) \]\[ v_y = 11.0\;\text{m/s} \cdot \sin(15°) \approx 2.85\;\text{m/s} \]<p>Welche Funktion zu welcher Komponente gehört, hängt davon ab, wo der Winkel liegt. Hier ist er zur Waagrechten gemessen, darum gehört der Cosinus zur waagrechten Komponente.</p>',
    '(11.0*m/s*sin((90 - 15)*grad), 11.0*m/s*cos((90 - 15)*grad))', werte=dict(v='11.0*m/s', alpha='15*grad', v_x='11.0*m/s*sin(75*grad)', v_y='11.0*m/s*cos(75*grad)')),
 ]),

 dict(id='ek3', abschnitt='E', kompetenz='4.1-2, 4.1-3', stufe='kern', titel='Mit dem Paddelbrett über den Fluss', lernen='boot', figur=f_paddel(),
  auftrag=r'Mia will auf dem Paddelbrett einen \(90\;\text{m}\) breiten Fluss überqueren. Sie hält das Brett genau quer zum Fluss und paddelt mit \(v_P = 1.5\;\text{m/s}\) gegenüber dem Wasser. Der Fluss strömt überall mit \(v_F = 0.80\;\text{m/s}\).', teile=[
  t(r'Wie lange dauert die Überfahrt, und wie weit flussabwärts kommt sie an?', r'\(t = 60\;\text{s}\), \(x = 48\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Quer zum Fluss zählt nur \(v_P\), längs des Flusses nur \(v_F\). Beide Bewegungen dauern gleich lang.</p>\[ t = \frac{90\;\text{m}}{v_P} = \frac{90\;\text{m}}{1.5\;\text{m/s}} = 60\;\text{s} \]\[ x = v_F \cdot t = 0.80\;\text{m/s} \cdot 60\;\text{s} = 48\;\text{m} \]',
    '(bis_weg(1.5*m/s, 0*m/s**2, 90*m)[0], lauf(0.80*m/s, (0*m/s**2, bis_weg(1.5*m/s, 0*m/s**2, 90*m)[0]))[0])', werte=dict(v_P='1.5*m/s', v_F='0.80*m/s', t='60*s', x='48*m')),
  t(r'Wie schnell bewegt sie sich gegenüber dem Ufer, und um welchen Winkel weicht ihre Bahn von der Querrichtung ab?', r'\(v = 1.7\;\text{m/s}\), \(\beta \approx 28.1°\)',
    r'<p><strong>Ansatz:</strong> Die Geschwindigkeit gegenüber dem Ufer ist die Vektorsumme aus \(v_P\) und \(v_F\).</p>\[ v = \sqrt{v_P^2 + v_F^2} \]\[ v = \sqrt{(1.5\;\text{m/s})^2 + (0.80\;\text{m/s})^2} \]\[ v = 1.7\;\text{m/s} \]\[ \tan(\beta) = \frac{v_F}{v_P} \]\[ \beta = \arctan\left(\frac{0.80\;\text{m/s}}{1.5\;\text{m/s}}\right) \approx 28.1° \]<p>Kontrolle: Die Bahn ist \(\sqrt{(90\;\text{m})^2 + (48\;\text{m})^2} = 102\;\text{m}\) lang, und das sind \(1.7\;\text{m/s} \cdot 60\;\text{s}\).</p>',
    '(betrag(1.5*m/s, 0.80*m/s), winkel_zu(1.5*m/s, 0.80*m/s))', werte=dict(v_P='1.5*m/s', v_F='0.80*m/s', v='1.7*m/s', beta='winkel_zu(1.5*m/s, 0.80*m/s)'),
    figur_loesung=vektoren([('P', 0, 1.5, GRUEN), ('F', 0.8, 0, BLAU)], 88, kette=True, res='summe', res_index='', winkel=[(61.9, 90, 44, 'β')], sym='v', alt='Der Pfeil v P quer zum Fluss und der Pfeil v F flussabwärts, aneinandergehängt. Die Summe v zeigt schräg flussabwärts.')),
  w(r'Nach einem Gewitter strömt der Fluss doppelt so schnell. Mia paddelt gleich wie vorher. «Die Überfahrt dauert jetzt länger.»', RF, 'Falsch',
    r'<p>Quer zum Fluss bewegt sie sich weiterhin mit \(1.5\;\text{m/s}\), die Überfahrt dauert wieder \(60\;\text{s}\). Sie landet nur doppelt so weit flussabwärts. Die beiden Bewegungen stören einander nicht.</p>',
    'urteil(quer(90*m, 1.5*m/s, 1.6*m/s) > quer(90*m, 1.5*m/s, 0.80*m/s))'),
 ]),

 dict(id='ek4', abschnitt='E', kompetenz='4.1-2, 4.1-3', stufe='kern', titel='Zwei Züge auf Nachbargleisen', lernen='ueberholen', figur=f_zuege(),
  auftrag=r'Ein \(400\;\text{m}\) langer Güterzug fährt mit \(100\;\text{km/h}\). Auf dem Nachbargleis fährt ein \(200\;\text{m}\) langer Personenzug mit \(160\;\text{km/h}\) in dieselbe Richtung.', teile=[
  w(r'Mit welcher Geschwindigkeit fährt der Personenzug aus der Sicht der Lokführerin im Güterzug vorbei?', ('60 km/h', '160 km/h', '260 km/h'), '60 km/h',
    r'<p>Sie fährt selbst mit \(100\;\text{km/h}\) in dieselbe Richtung. Für sie bleibt nur die Differenz der Geschwindigkeiten.</p>\[ 160\;\text{km/h} - 100\;\text{km/h} = 60\;\text{km/h} \]',
    "f'{((lauf(160*km/h, (0*m/s**2, 1*h))[0] - lauf(100*km/h, (0*m/s**2, 1*h))[0])/(1*km)).v:.0f} km/h'"),
  t(r'Wie lange dauert das Überholen, von der Spitze des Personenzugs am Ende des Güterzugs bis zum Ende des Personenzugs an der Spitze des Güterzugs?', r'\(t = 36.0\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Vom Güterzug aus gesehen legt der Personenzug beide Zuglängen zurück, mit der relativen Geschwindigkeit \(60\;\text{km/h}\).</p>\[ \Delta s = 400\;\text{m} + 200\;\text{m} = 600\;\text{m} \]\[ v_{\text{rel}} = 60\;\text{km/h} = \frac{60}{3.6}\;\text{m/s} \approx 16.67\;\text{m/s} \]\[ t = \frac{\Delta s}{v_{\text{rel}}} = \frac{600\;\text{m}}{16.67\;\text{m/s}} \approx 36.0\;\text{s} \]<p>Ein häufiger Fehler ist, nur eine der beiden Zuglängen zu nehmen.</p>',
    'schnitt(gerade(-(200*m), 160*km/h), gerade(400*m, 100*km/h))[0]', werte=dict(Ds='600*m', v_rel='160*km/h - 100*km/h', t='600*m/(160*km/h - 100*km/h)')),
  t(r'Am nächsten Tag kommen sich die beiden Züge mit denselben Geschwindigkeiten entgegen. Wie lange fahren sie aneinander vorbei?', r'\(t \approx 8.31\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Der Weg ist derselbe, aber jetzt addieren sich die Geschwindigkeiten.</p>\[ v_{\text{rel}} = 160\;\text{km/h} + 100\;\text{km/h} = 260\;\text{km/h} \]\[ v_{\text{rel}} = \frac{260}{3.6}\;\text{m/s} \approx 72.22\;\text{m/s} \]\[ t = \frac{600\;\text{m}}{72.22\;\text{m/s}} \approx 8.31\;\text{s} \]<p>Die relative Geschwindigkeit ist gut viermal so gross wie beim Überholen, die Zeit darum nicht einmal ein Viertel so lang.</p>',
    'schnitt(gerade(-(200*m), 160*km/h), gerade(400*m, -(100*km/h)))[0]', werte=dict(v_rel='160*km/h + 100*km/h', t='600*m/(160*km/h + 100*km/h)')),
 ]),

 dict(id='ev1', abschnitt='E', kompetenz='4.1-2', stufe='vertiefung', titel='Storch im Seitenwind', figur=f_storch(),
  auftrag=r'Ein Storch fliegt gegenüber der Luft mit \(13.0\;\text{m/s}\). Der Wind weht mit \(6.0\;\text{m/s}\) genau von Westen nach Osten. Der Storch will sich gegenüber dem Boden genau nach Süden bewegen.', teile=[
  t(r'In welche Richtung muss er fliegen, und wie schnell kommt er nach Süden voran?', r'\(\beta \approx 27.5°\) von Süden nach Westen, \(v \approx 11.5\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Die Summe aus seiner Eigengeschwindigkeit \(v_E\) und der Windgeschwindigkeit \(v_W\) muss nach Süden zeigen. Im rechtwinkligen Dreieck ist \(v_E\) die Hypotenuse, \(v_W\) liegt dem Winkel gegenüber.</p>\[ \sin(\beta) = \frac{v_W}{v_E} \]\[ \beta = \arcsin\left(\frac{6.0\;\text{m/s}}{13.0\;\text{m/s}}\right) \approx 27.5° \]\[ v = \sqrt{v_E^2 - v_W^2} \]\[ v = \sqrt{(13.0\;\text{m/s})^2 - (6.0\;\text{m/s})^2} \]\[ v \approx 11.5\;\text{m/s} \]<p>Ein häufiger Fehler ist, mit dem Tangens zu rechnen. Er gehört zum anderen Fall: Der Storch hält nach Süden und wird abgetrieben.</p>',
    'vorhalten(13.0*m/s, 6.0*m/s)', werte=dict(v_E='13.0*m/s', v_W='6.0*m/s', beta='vorhalten(13.0*m/s, 6.0*m/s)[0]', v='vorhalten(13.0*m/s, 6.0*m/s)[1]'),
    figur_loesung=vektoren([('E', -6, -11.5326, GRUEN), ('W', 6, 0, BLAU)], 12, kette=True, res='summe', res_index='', winkel=[(242.5, 270, 40, 'β')], sym='v', alt='Der Pfeil v E zeigt schräg nach links unten, der Pfeil v W von dessen Spitze nach rechts. Die Summe v zeigt genau nach unten, also nach Süden.')),
  t(r'Wie viel länger braucht er für \(100\;\text{km}\) als bei Windstille?', r'\(\Delta t \approx 16.3\;\text{min}\)',
    r'<p><strong>Ansatz:</strong> beide Flugzeiten berechnen und vergleichen.</p>\[ t_1 = \frac{100\,000\;\text{m}}{11.53\;\text{m/s}} \approx 8671\;\text{s} \]\[ t_2 = \frac{100\,000\;\text{m}}{13.0\;\text{m/s}} \approx 7692\;\text{s} \]\[ \Delta t = 8671\;\text{s} - 7692\;\text{s} = 979\;\text{s} \approx 16.3\;\text{min} \]<p>Auch Wind genau von der Seite kostet Zeit, denn ein Teil der Eigengeschwindigkeit geht gegen ihn verloren.</p>',
    '100*km/vorhalten(13.0*m/s, 6.0*m/s)[1] - 100*km/(13.0*m/s)', werte=dict(t_1='100*km/vorhalten(13.0*m/s, 6.0*m/s)[1]', t_2='100*km/(13.0*m/s)', Dt='100*km/vorhalten(13.0*m/s, 6.0*m/s)[1] - 100*km/(13.0*m/s)')),
 ]),

 dict(id='ev2', abschnitt='E', kompetenz='4.1-2', stufe='vertiefung', titel='Velofahrt im Regen', figur=f_regen(),
  auftrag=r'Es ist windstill, und der Regen fällt senkrecht mit \(v_R = 7.0\;\text{m/s}\). Eine Velofahrerin fährt mit \(v_V = 5.0\;\text{m/s}\).', teile=[
  t(r'Mit welcher Geschwindigkeit und aus welcher Richtung treffen die Tropfen die Fahrerin aus ihrer Sicht? Gib den Winkel zur Senkrechten an.', r'\(v \approx 8.60\;\text{m/s}\), schräg von vorne unter \(\beta \approx 35.5°\)',
    r'<p><strong>Ansatz:</strong> In ihrem Bezugssystem ruht die Fahrerin. Alles andere bewegt sich zusätzlich mit \(5.0\;\text{m/s}\) nach hinten, auch der Regen.</p>\[ v = \sqrt{v_R^2 + v_V^2} \]\[ v = \sqrt{(7.0\;\text{m/s})^2 + (5.0\;\text{m/s})^2} \]\[ v \approx 8.60\;\text{m/s} \]\[ \tan(\beta) = \frac{v_V}{v_R} \]\[ \beta = \arctan\left(\frac{5.0\;\text{m/s}}{7.0\;\text{m/s}}\right) \approx 35.5° \]<p>Darum hält man den Schirm beim schnellen Gehen nach vorne.</p>',
    '(betrag(0*m/s - 5.0*m/s, 7.0*m/s), winkel_zu(7.0*m/s, 5.0*m/s))', werte=dict(v_R='7.0*m/s', v_V='5.0*m/s', v='betrag(5.0*m/s, 7.0*m/s)', beta='winkel_zu(7.0*m/s, 5.0*m/s)'),
    figur_loesung=vektoren([('R', 0, -7, BLAU), ('hinten', -5, 0, ORANGE)], 17, kette=True, res='summe', res_index='', winkel=[(234.5, 270, 40, 'β')], sym='v', alt='Der Pfeil v R nach unten und der Pfeil der Bewegung nach hinten, aneinandergehängt. Die Summe zeigt schräg nach hinten unten.')),
  t(r'Auf dem Heimweg fährt sie gleich schnell. Jetzt weht Rückenwind mit \(3.0\;\text{m/s}\), die Tropfen haben zusätzlich diese waagrechte Geschwindigkeit. Unter welchem Winkel zur Senkrechten treffen sie die Fahrerin nun?', r'\(\beta \approx 15.9°\), immer noch von vorne',
    r'<p><strong>Ansatz:</strong> Waagrecht zählt nur der Unterschied zwischen Velo und Wind.</p>\[ v_{\text{rel}} = 5.0\;\text{m/s} - 3.0\;\text{m/s} = 2.0\;\text{m/s} \]\[ \beta = \arctan\left(\frac{2.0\;\text{m/s}}{7.0\;\text{m/s}}\right) \approx 15.9° \]<p>Führe sie genau so schnell wie der Wind, käme der Regen für sie senkrecht von oben.</p>',
    'winkel_zu(7.0*m/s, 5.0*m/s - 3.0*m/s)', werte=dict(v_rel='2.0*m/s', beta='winkel_zu(7.0*m/s, 2.0*m/s)')),
 ]),

 # ── F Gleichförmige Kreisbewegung ────────────────────────────────────────────────────────────────
 dict(id='fk1', abschnitt='F', kompetenz='4.1-4', stufe='kern', titel='Modellflugzeug an der Leine', lernen='schnur', figur=f_fessel(),
  auftrag=r'Ein Modellflugzeug kreist an einer Leine mit konstantem Tempo um eine Person. Die Figur zeigt es von oben, es fliegt im Gegenuhrzeigersinn.', teile=[
  w(r'Welcher Pfeil zeigt die Richtung der Geschwindigkeit?', PFEILE, 'Pfeil 2',
    r'<p>Die Geschwindigkeit liegt immer tangential an der Bahn, also senkrecht zum Radius. Von den beiden tangentialen Pfeilen zeigt Pfeil 2 in Flugrichtung.</p>',
    "flugpfeil('v')"),
  w(r'Welcher Pfeil zeigt die Richtung der Beschleunigung?', PFEILE, 'Pfeil 1',
    r'<p>Bei konstantem Tempo ändert sich nur die Richtung der Geschwindigkeit. Die Änderung zeigt zum Mittelpunkt, darum heisst sie Zentripetalbeschleunigung. Nach aussen zeigt sie nie.</p>',
    "flugpfeil('a')"),
  w(r'«Nach einer halben Umdrehung hat das Flugzeug wieder dieselbe Geschwindigkeit wie jetzt.»', RF, 'Falsch',
    r'<p>Der Betrag ist gleich, die Richtung ist entgegengesetzt. Weil die Geschwindigkeit ein Vektor ist, sind es zwei verschiedene Geschwindigkeiten. Erst nach einer ganzen Umdrehung stimmen Betrag und Richtung wieder überein.</p>',
    'urteil(richtung_nach(180) == richtung_nach(0))'),
 ]),

 dict(id='fk2', abschnitt='F', kompetenz='4.1-4', stufe='kern', titel='Schneller drehen, grösserer Radius', lernen='azdiagramm',
  auftrag=r'Ein Körper bewegt sich gleichförmig auf einer Kreisbahn. Eine Grösse wird geändert, eine andere bleibt fest.', teile=[
  w(r'Der Radius bleibt gleich, die Bahngeschwindigkeit wird verdoppelt. Die Zentripetalbeschleunigung ist dann …', FAKTOR, 'viermal so gross',
    r'<p>In \(a_z = \frac{v^2}{r}\) steht die Geschwindigkeit im Quadrat: \(2 \cdot 2 = 4\).</p>',
    'mal(kreis_a(6*m/s, 3*m)/kreis_a(3*m/s, 3*m))', werte=dict(a_z='(3*m/s**2)', v='(3*m/s)', r='(3*m)')),
  w(r'Die Bahngeschwindigkeit bleibt gleich, der Radius wird verdoppelt. Die Zentripetalbeschleunigung ist dann …', FAKTOR, 'halb so gross',
    r'<p>Bei fester Geschwindigkeit steht in \(a_z = \frac{v^2}{r}\) der Radius im Nenner. Eine weite Kurve ändert die Richtung langsamer.</p>',
    'mal(kreis_a(3*m/s, 6*m)/kreis_a(3*m/s, 3*m))', werte=dict(a_z='(3*m/s**2)', v='(3*m/s)', r='(3*m)')),
  w(r'Die Winkelgeschwindigkeit bleibt gleich, der Radius wird verdoppelt. Die Zentripetalbeschleunigung ist dann …', FAKTOR, 'doppelt so gross',
    r'<p>Bei fester Winkelgeschwindigkeit gehört zum doppelten Radius auch die doppelte Bahngeschwindigkeit. Jetzt passt \(a_z = \omega^2 \cdot r\) besser. Welche Formel hilft, hängt davon ab, was gleich bleibt: auf einer Drehscheibe \(\omega\), bei einem Auto in der Kurve \(v\).</p>',
    'mal(kreis_a(6*m/s, 6*m)/kreis_a(3*m/s, 3*m))', werte=dict(a_z='(3*m/s**2)', omega='1/(1*s)', r='(3*m)')),
 ]),

 dict(id='fk3', abschnitt='F', kompetenz='4.1-4', stufe='kern', titel='Töpferscheibe', lernen='drehzahl', figur=f_toepfer(),
  auftrag=r'Eine Töpferscheibe macht \(150\) Umdrehungen pro Minute. Am Rand, \(12.0\;\text{cm}\) von der Drehachse entfernt, klebt ein Farbtupfer.', teile=[
  t(r'Berechne die Rotationsfrequenz und die Umlaufzeit.', r'\(f = 2.5\;\text{Hz}\), \(T = 0.40\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Frequenz gleich Anzahl Umdrehungen durch Zeit.</p>\[ f = \frac{150}{60\;\text{s}} = 2.5\;\text{Hz} \]\[ T = \frac{1}{f} = \frac{1}{2.5\;\text{Hz}} = 0.40\;\text{s} \]',
    '(150/minute, minute/150)', werte=dict(f='150/(1*minute)', T='1*minute/150')),
  t(r'Berechne die Winkelgeschwindigkeit der Scheibe und die Bahngeschwindigkeit des Farbtupfers.', r'\(\omega \approx 15.7\;\text{rad/s}\), \(v \approx 1.88\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Eine Umdrehung sind \(2 \cdot \pi\) im Bogenmass.</p>\[ \omega = 2 \cdot \pi \cdot f \]\[ \omega = 2 \cdot \pi \cdot 2.5\;\text{Hz} \approx 15.7\;\text{rad/s} \]\[ v = \omega \cdot r \]\[ v = 15.71\;\text{rad/s} \cdot 0.120\;\text{m} \approx 1.88\;\text{m/s} \]<p>Der Radius muss in Metern stehen. Der Krug in der Mitte hat dieselbe Winkelgeschwindigkeit, seine Wand aber eine kleinere Bahngeschwindigkeit.</p>',
    '(2*pi/(minute/150), umfang(12.0*cm)/(minute/150))', werte=dict(f='150/(1*minute)', omega='2*pi*150/(1*minute)', r='12.0*cm', v='umfang(12.0*cm)/(minute/150)')),
  t(r'Wie gross ist die Zentripetalbeschleunigung des Farbtupfers? Vergleiche sie mit der Fallbeschleunigung.', r'\(a_z \approx 29.6\;\text{m/s}^2\), rund dreimal so gross wie \(g\)',
    r'<p><strong>Ansatz:</strong> \(\omega\) und \(r\) sind bekannt.</p>\[ a_z = \omega^2 \cdot r \]\[ a_z = (15.71\;\text{rad/s})^2 \cdot 0.120\;\text{m} \approx 29.6\;\text{m/s}^2 \]\[ \frac{a_z}{g} = \frac{29.6\;\text{m/s}^2}{9.81\;\text{m/s}^2} \approx 3.02 \]',
    'kreis_a(umfang(12.0*cm)/(minute/150), 12.0*cm)', werte=dict(omega='2*pi*150/(1*minute)', r='12.0*cm', a_z='kreis_a(umfang(12.0*cm)/(minute/150), 12.0*cm)')),
 ]),

 dict(id='fk4', abschnitt='F', kompetenz='4.1-4', stufe='kern', titel='Kurve auf der Eisschnelllaufbahn', lernen='kurve', figur=f_eisbahn(),
  auftrag=r'Eine Eisschnellläuferin fährt mit konstant \(12.0\;\text{m/s}\) durch eine halbkreisförmige Kurve mit dem Radius \(26.0\;\text{m}\).', teile=[
  t(r'Berechne ihre Zentripetalbeschleunigung.', r'\(a_z \approx 5.54\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Bahngeschwindigkeit und Radius sind bekannt.</p>\[ a_z = \frac{v^2}{r} \]\[ a_z = \frac{(12.0\;\text{m/s})^2}{26.0\;\text{m}} \approx 5.54\;\text{m/s}^2 \]<p>Obwohl sie nicht schneller wird, ist sie mehr als halb so stark beschleunigt wie im freien Fall.</p>',
    'kreis_a(12.0*m/s, 26.0*m)', werte=dict(v='12.0*m/s', r='26.0*m', a_z='kreis_a(12.0*m/s, 26.0*m)')),
  t(r'Wie lange ist sie in der Kurve, und wie gross ist dort ihre Winkelgeschwindigkeit?', r'\(t \approx 6.81\;\text{s}\), \(\omega \approx 0.462\;\text{rad/s}\)',
    r'<p><strong>Ansatz:</strong> Der Weg ist ein halber Kreisumfang.</p>\[ \Delta s = \pi \cdot r = \pi \cdot 26.0\;\text{m} \approx 81.68\;\text{m} \]\[ t = \frac{\Delta s}{v} = \frac{81.68\;\text{m}}{12.0\;\text{m/s}} \approx 6.81\;\text{s} \]\[ \omega = \frac{v}{r} = \frac{12.0\;\text{m/s}}{26.0\;\text{m}} \approx 0.462\;\text{rad/s} \]<p>Kontrolle: Ein Halbkreis ist der Winkel \(\pi\), und \(\frac{\pi}{6.81\;\text{s}}\) ergibt ebenfalls \(0.46\;\text{rad/s}\).</p>',
    '(umfang(26.0*m)/2/(12.0*m/s), pi/(umfang(26.0*m)/2/(12.0*m/s)))', werte=dict(v='12.0*m/s', r='26.0*m', Ds='umfang(26.0*m)/2', t='umfang(26.0*m)/2/(12.0*m/s)', omega='12.0*m/s/(26.0*m)')),
 ]),

 dict(id='fk5', abschnitt='F', kompetenz='4.1-4', stufe='kern', titel='Riemenantrieb einer Bohrmaschine', lernen='rad', figur=f_riemen(),
  auftrag=r'In einer Ständerbohrmaschine treibt eine Motorscheibe mit \(3.0\;\text{cm}\) Radius über einen Riemen eine Scheibe mit \(9.0\;\text{cm}\) Radius an. Der Motor macht \(1440\) Umdrehungen pro Minute, der Riemen rutscht nicht.', teile=[
  t(r'Mit welcher Geschwindigkeit läuft der Riemen?', r'\(v \approx 4.52\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Der Riemen ist gleich schnell wie der Rand der Motorscheibe.</p>\[ f_1 = \frac{1440}{60\;\text{s}} = 24\;\text{Hz} \]\[ v = 2 \cdot \pi \cdot f_1 \cdot r_1 \]\[ v = 2 \cdot \pi \cdot 24\;\text{Hz} \cdot 0.030\;\text{m} \approx 4.52\;\text{m/s} \]',
    'umfang(3.0*cm)*1440/minute', werte=dict(f_1='1440/minute', r_1='3.0*cm', v='umfang(3.0*cm)*1440/minute')),
  t(r'Wie viele Umdrehungen pro Minute macht die Bohrspindel?', r'\(480\) Umdrehungen pro Minute',
    r'<p><strong>Ansatz:</strong> Beide Ränder haben dieselbe Bahngeschwindigkeit, nämlich jene des Riemens.</p>\[ 2 \cdot \pi \cdot f_1 \cdot r_1 = 2 \cdot \pi \cdot f_2 \cdot r_2 \]\[ f_2 = f_1 \cdot \frac{r_1}{r_2} \]\[ f_2 = 24\;\text{Hz} \cdot \frac{3.0\;\text{cm}}{9.0\;\text{cm}} = 8.0\;\text{Hz} \]\[ 8.0\;\text{Hz} \cdot 60\;\text{s} = 480 \]<p>Die grosse Scheibe hat den dreifachen Umfang, also macht sie nur einen Drittel der Umdrehungen.</p>',
    'umfang(3.0*cm)*1440/umfang(9.0*cm)', werte=dict(f_1='1440/minute', r_1='3.0*cm', r_2='9.0*cm', f_2='480/(1*minute)')),
 ]),

 dict(id='fv1', abschnitt='F', kompetenz='4.1-4', stufe='vertiefung', titel='Training in der Zentrifuge', figur=f_astro(),
  auftrag=r'In einer Trainingszentrifuge sitzt eine Astronautin \(8.0\;\text{m}\) von der Drehachse entfernt. Ihre Zentripetalbeschleunigung soll sechsmal so gross wie die Fallbeschleunigung sein.', teile=[
  t(r'Wie viele Umdrehungen pro Minute macht die Zentrifuge?', r'Rund \(25.9\) Umdrehungen pro Minute',
    r'<p><strong>Ansatz:</strong> \(a_z = \omega^2 \cdot r\) nach \(\omega\) auflösen.</p>\[ a_z = 6 \cdot 9.81\;\text{m/s}^2 = 58.86\;\text{m/s}^2 \]\[ \omega = \sqrt{\frac{a_z}{r}} \]\[ \omega = \sqrt{\frac{58.86\;\text{m/s}^2}{8.0\;\text{m}}} \approx 2.712\;\text{rad/s} \]\[ T = \frac{2 \cdot \pi}{\omega} \approx 2.316\;\text{s} \]\[ \frac{60\;\text{s}}{2.316\;\text{s}} \approx 25.9 \]',
    'minute/(umfang(8.0*m)/kreistempo(6*g, 8.0*m))', werte=dict(a_z='6*g', r='8.0*m', omega='(6*g/(8.0*m))**0.5', T='2*pi/(6*g/(8.0*m))**0.5')),
  t(r'Sie sitzt aufrecht mit dem Rücken nach aussen. Beugt sie sich nach vorne, ist ihr Kopf nur noch \(7.4\;\text{m}\) von der Achse entfernt. Wie gross ist die Zentripetalbeschleunigung dort, bei gleicher Drehung?', r'\(a_z \approx 54.4\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Alle Teile des Körpers haben dieselbe Winkelgeschwindigkeit. Fest ist also \(\omega\), nicht \(v\).</p>\[ a_z = \omega^2 \cdot r \]\[ a_z = (2.712\;\text{rad/s})^2 \cdot 7.4\;\text{m} \approx 54.4\;\text{m/s}^2 \]<p>Mit \(\frac{v^2}{r}\) und der alten Bahngeschwindigkeit käme ein grösserer statt ein kleinerer Wert heraus. Das wäre falsch, denn näher an der Achse ist auch die Bahngeschwindigkeit kleiner.</p>',
    'kreis_a(kreistempo(6*g, 8.0*m)*(7.4*m)/(8.0*m), 7.4*m)', werte=dict(a_z='6*g*(7.4*m)/(8.0*m)', r='7.4*m', omega='kreistempo(6*g, 8.0*m)/(8.0*m)', v='kreistempo(6*g, 8.0*m)')),
 ]),

 dict(id='fv2', abschnitt='F', kompetenz='4.1-4, 4.1-3', stufe='vertiefung', titel='Innen oder aussen durch die Kehre', figur=f_halbkreis(),
  auftrag=r'Zwei Rennwagen fahren mit konstantem Tempo durch eine halbkreisförmige Kehre. Der blaue fährt innen mit \(20.0\;\text{m}\) Radius, der rote aussen mit \(24.0\;\text{m}\). Damit sie nicht rutschen, darf ihre Zentripetalbeschleunigung höchstens \(8.0\;\text{m/s}^2\) betragen.', teile=[
  t(r'Wie schnell darf jeder Wagen höchstens fahren?', r'innen \(v_1 \approx 12.6\;\text{m/s}\), aussen \(v_2 \approx 13.9\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> \(a_z = \frac{v^2}{r}\) nach \(v\) auflösen.</p>\[ v = \sqrt{a_z \cdot r} \]\[ v_1 = \sqrt{8.0\;\text{m/s}^2 \cdot 20.0\;\text{m}} \approx 12.6\;\text{m/s} \]\[ v_2 = \sqrt{8.0\;\text{m/s}^2 \cdot 24.0\;\text{m}} \approx 13.9\;\text{m/s} \]',
    '(kreistempo(8.0*m/s**2, 20.0*m), kreistempo(8.0*m/s**2, 24.0*m))', werte=dict(a_z='8.0*m/s**2', v='(8.0*m/s**2*(20.0*m))**0.5', r='20.0*m', v_1='kreistempo(8.0*m/s**2, 20.0*m)', v_2='kreistempo(8.0*m/s**2, 24.0*m)')),
  t(r'Wer braucht weniger Zeit für den Halbkreis?', r'Der blaue Wagen innen: \(t_1 \approx 4.97\;\text{s}\) statt \(t_2 \approx 5.44\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Weg gleich halber Umfang, das Tempo ist konstant.</p>\[ t_1 = \frac{\pi \cdot 20.0\;\text{m}}{12.65\;\text{m/s}} \approx 4.97\;\text{s} \]\[ t_2 = \frac{\pi \cdot 24.0\;\text{m}}{13.86\;\text{m/s}} \approx 5.44\;\text{s} \]<p>Aussen ist das Tempo zwar höher, aber es wächst nur mit der Wurzel des Radius, der Weg dagegen proportional zum Radius. In der Kehre allein gewinnt also die innere Linie. Dafür verlässt der rote Wagen die Kehre schneller, das hilft ihm auf der folgenden Geraden.</p>',
    '(umfang(20.0*m)/2/kreistempo(8.0*m/s**2, 20.0*m), umfang(24.0*m)/2/kreistempo(8.0*m/s**2, 24.0*m))', werte=dict(t_1='umfang(20.0*m)/2/kreistempo(8.0*m/s**2, 20.0*m)', t_2='umfang(24.0*m)/2/kreistempo(8.0*m/s**2, 24.0*m)')),
 ]),

 # ── Anwendungsaufgaben ───────────────────────────────────────────────────────────────────────────
 dict(id='w1', abschnitt='', kompetenz='4.1-3', stufe='anwendung', niveau='einfach', titel='Mit dem Velo oder mit dem Tram?',
  auftrag=r'Jonas wohnt \(6.0\;\text{km}\) von der Berufsschule entfernt. Mit dem Velo fährt er im Durchschnitt \(18\;\text{km/h}\). Mit dem Tram geht er zuerst \(400\;\text{m}\) zu Fuss, wartet \(3.0\;\text{min}\), fährt \(5.2\;\text{km}\) mit durchschnittlich \(24\;\text{km/h}\) und geht nochmals \(400\;\text{m}\). Zu Fuss ist er mit \(4.8\;\text{km/h}\) unterwegs.', teile=[
  t(r'Wie lange braucht er auf den beiden Wegen von Tür zu Tür?', r'Velo \(20\;\text{min}\), Tram \(26\;\text{min}\)',
    r'<p><strong>Ansatz:</strong> \(t = \frac{\Delta s}{v}\) für jeden Abschnitt, dann zusammenzählen.</p>\[ \frac{6.0\;\text{km}}{18\;\text{km/h}} = \frac{1}{3}\;\text{h} = 20\;\text{min} \]<p>Beim Tram zuerst Fussweg und Fahrt einzeln:</p>\[ t_1 = \frac{0.40\;\text{km}}{4.8\;\text{km/h}} = 5.0\;\text{min} \]\[ t_2 = \frac{5.2\;\text{km}}{24\;\text{km/h}} = 13\;\text{min} \]\[ 5.0\;\text{min} + 3.0\;\text{min} + 13\;\text{min} + 5.0\;\text{min} = 26\;\text{min} \]',
    '(bis_weg(18*km/h, 0*m/s**2, 6.0*km)[0], 2*bis_weg(4.8*km/h, 0*m/s**2, 400*m)[0] + 3.0*minute + bis_weg(24*km/h, 0*m/s**2, 5.2*km)[0])', werte=dict(t_1='5.0*minute', t_2='13*minute', t='5.0*minute', Ds='400*m', v='4.8*km/h')),
  t(r'Wie gross ist seine Durchschnittsgeschwindigkeit auf dem ganzen Weg mit dem Tram?', r'\(\bar{v} \approx 13.8\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> ganzer Weg durch ganze Zeit, das Warten zählt mit.</p>\[ \Delta s = 0.40\;\text{km} + 5.2\;\text{km} + 0.40\;\text{km} = 6.0\;\text{km} \]\[ \bar{v} = \frac{6.0\;\text{km}}{26\;\text{min}} = \frac{6.0\;\text{km}}{0.4333\;\text{h}} \approx 13.8\;\text{km/h} \]<p>Das Tram selbst ist schneller als das Velo. Fussweg und Warten machen den Vorteil zunichte.</p>',
    '(2*(400*m) + 5.2*km)/(2*bis_weg(4.8*km/h, 0*m/s**2, 400*m)[0] + 3.0*minute + bis_weg(24*km/h, 0*m/s**2, 5.2*km)[0])', werte=dict(Ds='6.0*km', v_m='6.0*km/(26*minute)')),
 ]),

 dict(id='w2', abschnitt='', kompetenz='4.1-3', stufe='anwendung', niveau='einfach', titel='Blick aufs Telefon', figur=f_teststrecke(),
  auftrag=r'Bei einem Fahrtraining fahren zwei Autos nebeneinander mit \(40\;\text{km/h}\). Plötzlich leuchtet für beide ein rotes Licht. Die Fahrerin von Auto 1 schaut nach vorn, sie reagiert nach \(1.0\;\text{s}\). Der Fahrer von Auto 2 schaut auf sein Telefon und reagiert erst nach \(1.6\;\text{s}\). Danach bremsen beide Autos mit \(-7.0\;\text{m/s}^2\).', teile=[
  t(r'Berechne den Anhalteweg von Auto 1.', r'\(\Delta s \approx 19.9\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Anhalteweg gleich Reaktionsweg plus Bremsweg.</p>\[ v_0 = 40\;\text{km/h} \approx 11.11\;\text{m/s} \]\[ \Delta s_R = v_0 \cdot t_R \]\[ \Delta s_R = 11.11\;\text{m/s} \cdot 1.0\;\text{s} \approx 11.11\;\text{m} \]\[ \Delta s_B = -\frac{v_0^2}{2 \cdot a} \]\[ \Delta s_B = \frac{(11.11\;\text{m/s})^2}{2 \cdot 7.0\;\text{m/s}^2} \approx 8.82\;\text{m} \]\[ \Delta s = 11.11\;\text{m} + 8.82\;\text{m} \approx 19.9\;\text{m} \]',
    'lauf(40*km/h, (0*m/s**2, 1.0*s), (-(7.0*m/s**2), 40*km/h/(7.0*m/s**2)))[0]', werte=dict(v_0='40*km/h', t_R='1.0*s', a='-7.0*m/s**2', Ds_R='40*km/h*(1.0*s)', Ds_B='(40*km/h)**2/(14*m/s**2)', Ds='40*km/h*(1.0*s) + (40*km/h)**2/(14*m/s**2)')),
  t(r'Berechne den Anhalteweg von Auto 2. Um wie viel ist er länger, und woran liegt das?', r'\(\Delta s \approx 26.6\;\text{m}\), also \(6.67\;\text{m}\) länger. Nur der Reaktionsweg ist anders.',
    r'<p><strong>Ansatz:</strong> Der Bremsweg ist derselbe, nur der Reaktionsweg ändert sich.</p>\[ \Delta s_R = 11.11\;\text{m/s} \cdot 1.6\;\text{s} \approx 17.78\;\text{m} \]\[ \Delta s = 17.78\;\text{m} + 8.82\;\text{m} = 26.6\;\text{m} \]<p>Der Unterschied ist der Weg in den zusätzlichen \(0.6\;\text{s}\):</p>\[ 11.11\;\text{m/s} \cdot 0.6\;\text{s} \approx 6.67\;\text{m} \]<p>Im Diagramm ist das die Fläche zwischen den beiden Linien.</p>',
    '(lauf(40*km/h, (0*m/s**2, 1.6*s), (-(7.0*m/s**2), 40*km/h/(7.0*m/s**2)))[0], lauf(40*km/h, (0*m/s**2, 1.6*s))[0] - lauf(40*km/h, (0*m/s**2, 1.0*s))[0])', werte=dict(v_0='40*km/h', t_R='1.6*s', a='-7.0*m/s**2', Ds_R='40*km/h*(1.6*s)', Ds_B='(40*km/h)**2/(14*m/s**2)', Ds='40*km/h*(1.6*s) + (40*km/h)**2/(14*m/s**2)'),
    figur_loesung=graph([([(0, 100 / 9), (1.6, 100 / 9), (1.6 + 100 / 63, 0)], BLAU, 'Auto 2', (2.95, 7.4)), ([(0, 100 / 9), (1, 100 / 9), (1 + 100 / 63, 0)], GRUEN, 'Auto 1', (1.15, 5.2))], 3.5, 0.5, 15, 5, ZEITEN, TEMPOACHSE, 'Geschwindigkeit-Zeit-Diagramm für beide Autos: Auto 1 fährt bis 1 Sekunde konstant und steht nach 2.6 Sekunden. Auto 2 fährt bis 1.6 Sekunden konstant und steht nach 3.2 Sekunden. Beide Linien fallen gleich steil.',
                          [([(1, 100 / 9), (1.6, 100 / 9), (1.6 + 100 / 63, 0), (1 + 100 / 63, 0)], ROT, '', (0, 0))])),
  t(r'Wie schnell fährt Auto 2 noch an der Stelle, an der Auto 1 zum Stehen kommt?', r'\(v \approx 9.66\;\text{m/s} \approx 34.8\;\text{km/h}\)',
    r'<p><strong>Ansatz:</strong> Bis zu dieser Stelle sind es \(19.93\;\text{m}\). Davon geht der Reaktionsweg ab, der Rest ist Bremsstrecke.</p>\[ \Delta s_B = 19.93\;\text{m} - 17.78\;\text{m} = 2.15\;\text{m} \]\[ v^2 = v_0^2 + 2 \cdot a \cdot \Delta s_B \]\[ v^2 = (11.11\;\text{m/s})^2 - 2 \cdot 7.0\;\text{m/s}^2 \cdot 2.15\;\text{m} \]\[ v^2 \approx 93.3\;\text{m}^2/\text{s}^2 \]\[ v = \sqrt{93.3\;\text{m}^2/\text{s}^2} \approx 9.66\;\text{m/s} \]<p>Auto 2 ist dort erst rund \(5\;\text{km/h}\) langsamer geworden. Stünde an dieser Stelle ein Hindernis, wäre Auto 1 knapp davor stehen geblieben, Auto 2 nicht.</p>',
    'bis_weg(40*km/h, -(7.0*m/s**2), lauf(40*km/h, (0*m/s**2, 1.0*s), (-(7.0*m/s**2), 40*km/h/(7.0*m/s**2)))[0] - lauf(40*km/h, (0*m/s**2, 1.6*s))[0])[1]', werte=dict(v_0='40*km/h', a='-7.0*m/s**2', Ds_B='(40*km/h)**2/(14*m/s**2) - 40*km/h*(0.6*s)', v='bis_weg(40*km/h, -(7.0*m/s**2), lauf(40*km/h, (0*m/s**2, 1.0*s), (-(7.0*m/s**2), 40*km/h/(7.0*m/s**2)))[0] - lauf(40*km/h, (0*m/s**2, 1.6*s))[0])[1]')),
 ]),

 dict(id='w3', abschnitt='', kompetenz='4.1-3, 4.1-2', stufe='anwendung', niveau='mittel', titel='Paket für das Forschungsschiff', figur=f_helikopter(),
  auftrag=r'Ein Helikopter fliegt waagrecht mit \(25.0\;\text{m/s}\) und lässt ein Paket fallen. Es soll auf dem Deck eines Schiffs landen, das \(80\;\text{m}\) tiefer mit \(5.0\;\text{m/s}\) in dieselbe Richtung fährt. Der Luftwiderstand ist vernachlässigt.', teile=[
  t(r'Wie weit vor dem Helikopter, waagrecht gemessen, muss die Landestelle auf dem Schiff beim Loslassen sein?', r'\(d \approx 80.8\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Das Paket hat beim Loslassen die Geschwindigkeit des Helikopters. Es fällt also nicht senkrecht, sondern auf einer Wurfparabel.</p>\[ t = \sqrt{\frac{2 \cdot h}{g}} \]\[ t = \sqrt{\frac{2 \cdot 80\;\text{m}}{9.81\;\text{m/s}^2}} \approx 4.04\;\text{s} \]<p>Während dieser Zeit fährt das Schiff weiter. Vom Schiff aus gesehen kommt das Paket nur mit der Differenz näher:</p>\[ v_{\text{rel}} = 25.0\;\text{m/s} - 5.0\;\text{m/s} = 20.0\;\text{m/s} \]\[ d = v_{\text{rel}} \cdot t \]\[ d = 20.0\;\text{m/s} \cdot 4.039\;\text{s} \approx 80.8\;\text{m} \]',
    'wurf(25.0*m/s, 0*m/s, 80*m)[1] - lauf(5.0*m/s, (0*m/s**2, wurf(25.0*m/s, 0*m/s, 80*m)[0]))[0]', werte=dict(h='80*m', t='bis_weg(0*m/s, g, 80*m)[0]', v_rel='20.0*m/s', d='20.0*m/s*bis_weg(0*m/s, g, 80*m)[0]')),
  t(r'Mit welcher Geschwindigkeit und unter welchem Winkel zur Waagrechten trifft das Paket für jemanden auf dem Schiff auf?', r'\(v \approx 44.4\;\text{m/s}\), \(\beta \approx 63.2°\)',
    r'<p><strong>Ansatz:</strong> Auf dem Schiff zählt waagrecht die relative Geschwindigkeit, senkrecht ändert sich nichts.</p>\[ v_y = g \cdot t = 9.81\;\text{m/s}^2 \cdot 4.039\;\text{s} \approx 39.6\;\text{m/s} \]\[ v = \sqrt{v_{\text{rel}}^2 + v_y^2} \]\[ v = \sqrt{(20.0\;\text{m/s})^2 + (39.62\;\text{m/s})^2} \approx 44.4\;\text{m/s} \]\[ \beta = \arctan\left(\frac{39.62\;\text{m/s}}{20.0\;\text{m/s}}\right) \approx 63.2° \]<p>Das sind rund \(160\;\text{km/h}\). In Wirklichkeit braucht das Paket einen Fallschirm, und dann stimmt auch die Rechnung ohne Luftwiderstand nicht mehr.</p>',
    'wurf(25.0*m/s - 5.0*m/s, 0*m/s, 80*m)[2:]', werte=dict(t='bis_weg(0*m/s, g, 80*m)[0]', v_y='bis_weg(0*m/s, g, 80*m)[1]', v_rel='20.0*m/s', v='betrag(20.0*m/s, bis_weg(0*m/s, g, 80*m)[1])', beta='winkel_zu(20.0*m/s, bis_weg(0*m/s, g, 80*m)[1])'),
    figur_loesung=vektoren([('', 20, -39.62, GRUEN)], 3.2, komponenten=('',), winkel=[(-63.2, 0, 26, 'β')], sym='v', alt='Geschwindigkeit beim Auftreffen aus der Sicht des Schiffs, steil nach unten.')),
 ]),

 dict(id='w4', abschnitt='', kompetenz='4.1-3', stufe='anwendung', niveau='mittel', titel='Freifallturm im Freizeitpark', figur=f_turm(),
  auftrag=r'Bei einem Freifallturm fallen die Sitze aus der Ruhe \(30.0\;\text{m}\) frei. Danach werden sie auf \(12.0\;\text{m}\) gleichmässig bis zum Stillstand gebremst.', teile=[
  t(r'Wie lange dauert der freie Fall, und wie schnell sind die Sitze am Ende?', r'\(t_1 \approx 2.47\;\text{s}\), \(v \approx 24.3\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> freier Fall aus der Ruhe.</p>\[ t_1 = \sqrt{\frac{2 \cdot h}{g}} \]\[ t_1 = \sqrt{\frac{2 \cdot 30.0\;\text{m}}{9.81\;\text{m/s}^2}} \approx 2.47\;\text{s} \]\[ v = \sqrt{2 \cdot g \cdot h} \]\[ v = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 30.0\;\text{m}} \approx 24.3\;\text{m/s} \]<p>Das sind gut \(87\;\text{km/h}\).</p>',
    'bis_weg(0*m/s, g, 30.0*m)', werte=dict(h='30.0*m', t_1='bis_weg(0*m/s, g, 30.0*m)[0]', v='bis_weg(0*m/s, g, 30.0*m)[1]')),
  t(r'Wie gross ist der Betrag der Beschleunigung beim Bremsen? Vergleiche ihn mit der Fallbeschleunigung.', r'\(24.5\;\text{m/s}^2\), das ist \(2.5\)-mal \(g\)',
    r'<p><strong>Ansatz:</strong> Geschwindigkeit-Weg-Gesetz, unten zählt positiv.</p>\[ a = -\frac{v^2}{2 \cdot \Delta s} \]\[ a = -\frac{(24.26\;\text{m/s})^2}{2 \cdot 12.0\;\text{m}} \approx -24.5\;\text{m/s}^2 \]\[ \frac{24.5\;\text{m/s}^2}{9.81\;\text{m/s}^2} \approx 2.5 \]<p>Schneller geht es mit den Strecken: Auf \(12.0\;\text{m}\) muss die Geschwindigkeit wieder weg, die auf \(30.0\;\text{m}\) entstanden ist. Das Verhältnis ist dasselbe:</p>\[ \frac{30.0\;\text{m}}{12.0\;\text{m}} = 2.5 \]',
    '(-bremse(bis_weg(0*m/s, g, 30.0*m)[1], 12.0*m), -bremse(bis_weg(0*m/s, g, 30.0*m)[1], 12.0*m)/g)', werte=dict(v='bis_weg(0*m/s, g, 30.0*m)[1]', Ds='12.0*m', a='-2.5*g')),
  t(r'Zeichne das \(v\)-\(t\)-Diagramm für die ganze Fahrt nach unten. Wie lange dauert sie?', r'\(t \approx 3.46\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Es fehlt die Bremszeit. Die mittlere Geschwindigkeit ist dabei die Hälfte von \(v\).</p>\[ t_2 = \frac{2 \cdot \Delta s}{v} \]\[ t_2 = \frac{2 \cdot 12.0\;\text{m}}{24.26\;\text{m/s}} \approx 0.989\;\text{s} \]\[ t = t_1 + t_2 \]\[ t = 2.473\;\text{s} + 0.989\;\text{s} \approx 3.46\;\text{s} \]<p>Die Linie steigt gleichmässig und fällt dann \(2.5\)-mal so steil. Die beiden Dreiecke haben die Flächen \(30\;\text{m}\) und \(12\;\text{m}\).</p>',
    'bis_weg(0*m/s, g, 30.0*m)[0] + bis_weg(0*m/s, g, 30.0*m)[1]/(-bremse(bis_weg(0*m/s, g, 30.0*m)[1], 12.0*m))', karo=60, werte=dict(t_1='bis_weg(0*m/s, g, 30.0*m)[0]', v='bis_weg(0*m/s, g, 30.0*m)[1]', Ds='12.0*m', t_2='24*m/bis_weg(0*m/s, g, 30.0*m)[1]', t='bis_weg(0*m/s, g, 30.0*m)[0] + 24*m/bis_weg(0*m/s, g, 30.0*m)[1]'),
    figur_loesung=vt_bild([(0, 0), (2.4731, 24.261), (3.4624, 0)], 4, 0.5, 30, 10, 'Geschwindigkeit-Zeit-Diagramm: steigt gerade auf 24.3 Meter pro Sekunde bei 2.47 Sekunden und fällt steiler auf null bei 3.46 Sekunden.',
                          [([(0, 0), (2.4731, 24.261), (2.4731, 0)], GRUEN, '30 m', (1.75, 5)), ([(2.4731, 0), (2.4731, 24.261), (3.4624, 0)], ROT, '12 m', (2.79, 5))])),
 ]),

 dict(id='w5', abschnitt='', kompetenz='4.1-2, 4.1-3', stufe='anwendung', niveau='mittel', titel='Training im Ruderachter', figur=f_achter(),
  auftrag=r'Ein Ruderachter fährt auf einem Fluss \(1800\;\text{m}\) gegen die Strömung und dieselbe Strecke wieder zurück. Gegen die Strömung braucht er \(9.0\;\text{min}\), mit der Strömung \(6.0\;\text{min}\). Die Mannschaft rudert immer gleich stark.', teile=[
  t(r'Berechne die Geschwindigkeit des Boots gegenüber dem Wasser und die Geschwindigkeit der Strömung.', r'\(v_B \approx 4.17\;\text{m/s}\), \(v_F \approx 0.833\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Gegenüber dem Ufer gilt \(v_1 = v_B - v_F\) flussaufwärts und \(v_2 = v_B + v_F\) flussabwärts.</p>\[ v_1 = \frac{1800\;\text{m}}{540\;\text{s}} \approx 3.333\;\text{m/s} \]\[ v_2 = \frac{1800\;\text{m}}{360\;\text{s}} = 5.0\;\text{m/s} \]<p>Addierst du die beiden Gleichungen, fällt \(v_F\) weg:</p>\[ v_B = \frac{v_1 + v_2}{2} \approx 4.17\;\text{m/s} \]\[ v_F = \frac{v_2 - v_1}{2} \approx 0.833\;\text{m/s} \]',
    '((1800*m/(6.0*minute) + 1800*m/(9.0*minute))/2, 1800*m/(6.0*minute) - (1800*m/(6.0*minute) + 1800*m/(9.0*minute))/2)', werte=dict(v_1='1800*m/(540*s)', v_2='5.0*m/s', v_B='(1800*m/(540*s) + 5.0*m/s)/2', v_F='(5.0*m/s - 1800*m/(540*s))/2')),
  t(r'Wie viel Zeit bräuchte die Mannschaft für die ganze Strecke auf einem See? Hebt sich der Einfluss der Strömung auf dem Fluss auf?', r'\(t = 14.4\;\text{min}\) statt \(15\;\text{min}\), er hebt sich nicht auf.',
    r'<p><strong>Ansatz:</strong> Auf dem See ist die Geschwindigkeit immer \(v_B\).</p>\[ t = \frac{3600\;\text{m}}{4.167\;\text{m/s}} \approx 864\;\text{s} = 14.4\;\text{min} \]<p>Auf dem Fluss dauert es \(36\;\text{s}\) länger. Das Boot fährt zwar gleich weit mit und gegen die Strömung, aber nicht gleich lang. Die langsame Fahrt dauert länger und zählt darum stärker.</p>',
    '(quer(2*(1800*m), (1800*m/(6.0*minute) + 1800*m/(9.0*minute))/2, 0*m/s), 6.0*minute + 9.0*minute)', werte=dict(t='864*s', v_B='(1800*m/(540*s) + 5.0*m/s)/2')),
 ]),

 dict(id='w6', abschnitt='', kompetenz='4.1-3, 4.1-2', stufe='anwendung', niveau='anspruchsvoll', titel='Überholen auf der Landstrasse', figur=f_toeff(),
  auftrag=r'Eine Motorradfahrerin fährt mit \(36\;\text{km/h}\) in \(10\;\text{m}\) Abstand hinter einem \(14\;\text{m}\) langen Traktorgespann, das ebenfalls \(36\;\text{km/h}\) fährt. Zum Überholen beschleunigt sie dauernd mit \(1.8\;\text{m/s}^2\). Sie schert ein, wenn das Heck ihres \(2\;\text{m}\) langen Motorrads \(15\;\text{m}\) vor dem Traktor ist.', teile=[
  t(r'Wie lange dauert das Überholen?', r'\(t \approx 6.75\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Vom Traktor aus betrachtet startet das Motorrad aus der Ruhe. Es muss gegenüber dem Traktor diesen Weg gewinnen:</p>\[ \Delta s_{\text{rel}} = 10\;\text{m} + 14\;\text{m} + 15\;\text{m} + 2\;\text{m} = 41\;\text{m} \]\[ \Delta s_{\text{rel}} = \frac{1}{2} \cdot a \cdot t^2 \]\[ t = \sqrt{\frac{2 \cdot 41\;\text{m}}{1.8\;\text{m/s}^2}} \approx 6.75\;\text{s} \]<p>In diesem Bezugssystem entfällt die quadratische Gleichung mit \(v_0\).</p>',
    'schnitt(lambda x: lauf_kurz(10, 1.8, x) - 10 - 14 - 15 - 2, lambda x: 10*x, 100)[0]', werte=dict(Ds_rel='41*m', a='1.8*m/s**2', t='(82*m/(1.8*m/s**2))**0.5')),
  t(r'Wie schnell ist sie am Schluss, und welche Strecke hat sie auf der Strasse zurückgelegt?', r'\(v \approx 22.1\;\text{m/s} \approx 79.7\;\text{km/h}\), \(\Delta s \approx 108\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> jetzt gegenüber der Strasse, mit \(v_0 = 36\;\text{km/h} = 10\;\text{m/s}\).</p>\[ v = v_0 + a \cdot t \]\[ v = 10\;\text{m/s} + 1.8\;\text{m/s}^2 \cdot 6.749\;\text{s} \]\[ v \approx 22.1\;\text{m/s} \approx 79.7\;\text{km/h} \]<p>Der Traktor legt in dieser Zeit \(10\;\text{m/s} \cdot 6.749\;\text{s} = 67.49\;\text{m}\) zurück, das Motorrad \(41\;\text{m}\) mehr:</p>\[ \Delta s = 67.49\;\text{m} + 41\;\text{m} \approx 108\;\text{m} \]<p>Damit bleibt sie knapp unter \(80\;\text{km/h}\).</p>',
    '(36*km/h + 1.8*m/s**2*schnitt(lambda x: lauf_kurz(10, 1.8, x) - 41, lambda x: 10*x, 100)[0], lauf(36*km/h, (1.8*m/s**2, schnitt(lambda x: lauf_kurz(10, 1.8, x) - 41, lambda x: 10*x, 100)[0]))[0])', werte=dict(v_0='36*km/h', a='1.8*m/s**2', t='(82*m/(1.8*m/s**2))**0.5', v='36*km/h + 1.8*m/s**2*(82*m/(1.8*m/s**2))**0.5', Ds='36*km/h*(82*m/(1.8*m/s**2))**0.5 + 41*m')),
  t(r'Auf der Gegenfahrbahn kann ein Auto mit \(80\;\text{km/h}\) auftauchen. Wie weit muss sie die Strasse beim Beginn des Überholens mindestens überblicken?', r'\(d \approx 258\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Während des Überholens legen beide ihren Weg zurück, am Schluss dürfen sie sich gerade begegnen.</p>\[ \Delta s_A = 80\;\text{km/h} \cdot 6.749\;\text{s} \approx 150\;\text{m} \]\[ d = 108.5\;\text{m} + 150.0\;\text{m} \approx 258\;\text{m} \]<p>Mehr als die Hälfte davon fährt das entgegenkommende Auto. Diesen Teil unterschätzt man leicht. In Wirklichkeit braucht es zusätzlich eine Reserve.</p>',
    'lauf(36*km/h, (1.8*m/s**2, schnitt(lambda x: lauf_kurz(10, 1.8, x) - 41, lambda x: 10*x, 100)[0]))[0] + 80*km/h*schnitt(lambda x: lauf_kurz(10, 1.8, x) - 41, lambda x: 10*x, 100)[0]', werte=dict(Ds_A='80*km/h*(82*m/(1.8*m/s**2))**0.5', d='(36*km/h + 80*km/h)*(82*m/(1.8*m/s**2))**0.5 + 41*m')),
 ]),

 dict(id='w7', abschnitt='', kompetenz='4.1-4, 4.1-3', stufe='anwendung', niveau='anspruchsvoll', titel='Hammerwurf', figur=f_hammer(),
  auftrag=r'Beim Hammerwurf bewegt sich eine Kugel kurz vor dem Loslassen mit \(25.0\;\text{m/s}\) auf einem Kreis mit dem Radius \(1.80\;\text{m}\). Rechne mit konstantem Tempo und ohne Luftwiderstand.', teile=[
  t(r'Berechne die Umlaufzeit und die Zentripetalbeschleunigung der Kugel.', r'\(T \approx 0.452\;\text{s}\), \(a_z \approx 347\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> In einer Umlaufzeit legt die Kugel einen Kreisumfang zurück.</p>\[ T = \frac{2 \cdot \pi \cdot r}{v} \]\[ T = \frac{2 \cdot \pi \cdot 1.80\;\text{m}}{25.0\;\text{m/s}} \approx 0.452\;\text{s} \]\[ a_z = \frac{v^2}{r} \]\[ a_z = \frac{(25.0\;\text{m/s})^2}{1.80\;\text{m}} \approx 347\;\text{m/s}^2 \]<p>Das ist rund \(35\)-mal die Fallbeschleunigung.</p>',
    '(umfang(1.80*m)/(25.0*m/s), kreis_a(25.0*m/s, 1.80*m))', werte=dict(r='1.80*m', v='25.0*m/s', T='2*pi*(1.80*m)/(25.0*m/s)', a_z='kreis_a(25.0*m/s, 1.80*m)')),
  t(r'Rechne hier mit einem waagrechten Kreis: Der Werfer lässt \(0.020\;\text{s}\) zu spät los. Um welchen Winkel ist die Wurfrichtung dadurch verdreht?', r'rund \(15.9°\)',
    r'<p><strong>Ansatz:</strong> Die Geschwindigkeit dreht sich gleich schnell wie der Radius, in der Zeit \(T\) um \(360°\).</p>\[ \frac{0.020\;\text{s}}{0.4524\;\text{s}} \cdot 360° \approx 15.9° \]',
    '0.020*s/(umfang(1.80*m)/(25.0*m/s))*360*(pi/180)', werte=dict(T='2*pi*(1.80*m)/(25.0*m/s)')),
  t(r'In Wirklichkeit ist der Kreis geneigt: Beim Loslassen ist die Kugel \(1.6\;\text{m}\) über dem Boden und fliegt unter \(44°\) schräg nach oben weg. Wie weit fliegt sie, waagrecht von der Abwurfstelle aus gemessen?', r'\(x \approx 65.3\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Anfangsgeschwindigkeit zerlegen, dann die Flugzeit aus der senkrechten Bewegung.</p>\[ v_{0x} = 25.0\;\text{m/s} \cdot \cos(44°) \approx 17.98\;\text{m/s} \]\[ v_{0y} = 25.0\;\text{m/s} \cdot \sin(44°) \approx 17.37\;\text{m/s} \]<p>Beim Auftreffen liegt die Kugel \(1.6\;\text{m}\) tiefer als beim Abwurf:</p>\[ v_y^2 = v_{0y}^2 + 2 \cdot g \cdot h \]\[ v_y^2 = (17.37\;\text{m/s})^2 + 2 \cdot 9.81\;\text{m/s}^2 \cdot 1.6\;\text{m} \]\[ v_y^2 \approx 333.0\;\text{m}^2/\text{s}^2 \]\[ v_y \approx 18.25\;\text{m/s} \]<p>Dieser Betrag zeigt nach unten. Die Geschwindigkeit ändert sich also um die Summe:</p>\[ t = \frac{v_{0y} + v_y}{g} \]\[ t = \frac{17.37\;\text{m/s} + 18.25\;\text{m/s}}{9.81\;\text{m/s}^2} \approx 3.63\;\text{s} \]\[ x = v_{0x} \cdot t \]\[ x = 17.98\;\text{m/s} \cdot 3.630\;\text{s} \approx 65.3\;\text{m} \]<p>Eine um \(15.9°\) verdrehte Richtung wie in b) macht auf dieser Weite viel aus. Seitlich landet der Hammer dann so weit neben der geplanten Linie:</p>\[ 65.3\;\text{m} \cdot \sin(15.9°) \approx 17.9\;\text{m} \]',
    'wurf(25.0*m/s*cos(44*grad), 25.0*m/s*sin(44*grad), 1.6*m)[1]', werte=dict(h='1.6*m', v_0x='25.0*m/s*cos(44*grad)', v_0y='25.0*m/s*sin(44*grad)', v_y='((25.0*m/s*sin(44*grad))**2 + 2*g*(1.6*m))**0.5', t='wurf(25.0*m/s*cos(44*grad), 25.0*m/s*sin(44*grad), 1.6*m)[0]', x='wurf(25.0*m/s*cos(44*grad), 25.0*m/s*sin(44*grad), 1.6*m)[1]'),
    figur_loesung=bahn(17.9835, 17.3665, 1.6, 70, 10, 20, 5, 3.7, pfeile=[(0, 'v'), (1.77, 'v'), (2.8, 'v')], pv=2.3, alt='Bahnkurve der Kugel: Start 1.6 Meter über dem Boden, höchster Punkt bei 17 Metern Höhe, Landung nach 65 Metern.')),
 ]),

 # ── Zusatzaufgaben ───────────────────────────────────────────────────────────────────────────────
 dict(id='z1', abschnitt='', kompetenz='4.1-3', stufe='zusatz', titel='Bremsen in der Velogruppe', figur=f_velogruppe(),
  auftrag=r'Zwei Velos fahren mit \(36\;\text{km/h}\) hintereinander. Zwischen dem Vorderrad des hinteren und dem Hinterrad des vorderen Velos sind es \(8.0\;\text{m}\). Das vordere bremst plötzlich mit \(-5.0\;\text{m/s}^2\). Das hintere beginnt \(0.80\;\text{s}\) später zu bremsen und erreicht nur \(-4.0\;\text{m/s}^2\).', teile=[
  t(r'Zeichne die \(v\)-\(t\)-Linien beider Velos in ein Diagramm, je bis zum Stillstand, als hätte das hintere genug Platz. Wie gross ist die Fläche zwischen den Linien, und was bedeutet sie?', r'\(10.5\;\text{m}\). So viel weiter fährt das hintere Velo, so gross müsste der Abstand mindestens sein.',
    r'<p><strong>Ansatz:</strong> Die Fläche unter jeder Linie ist der Weg bis zum Stillstand. Zuerst die Bremszeiten mit \(v_0 = 36\;\text{km/h} = 10\;\text{m/s}\):</p>\[ t_1 = \frac{10\;\text{m/s}}{5.0\;\text{m/s}^2} = 2.0\;\text{s} \]\[ t_2 = \frac{10\;\text{m/s}}{4.0\;\text{m/s}^2} = 2.5\;\text{s} \]<p>Das vordere Velo steht nach \(2.0\;\text{s}\), das hintere nach \(0.80\;\text{s} + 2.5\;\text{s} = 3.3\;\text{s}\). Die Wege sind Dreiecke, beim hinteren kommt ein Rechteck dazu:</p>\[ \Delta s_1 = \frac{1}{2} \cdot 10\;\text{m/s} \cdot 2.0\;\text{s} = 10\;\text{m} \]\[ \Delta s_R = 10\;\text{m/s} \cdot 0.80\;\text{s} = 8.0\;\text{m} \]\[ \Delta s_B = \frac{1}{2} \cdot 10\;\text{m/s} \cdot 2.5\;\text{s} = 12.5\;\text{m} \]\[ \Delta s_2 = 8.0\;\text{m} + 12.5\;\text{m} = 20.5\;\text{m} \]\[ \Delta s_2 - \Delta s_1 = 10.5\;\text{m} \]<p>Das hintere Velo ist nie langsamer als das vordere, der Abstand wird also bis zum Schluss kleiner. Die \(8.0\;\text{m}\) reichen nicht.</p>',
    'lauf(36*km/h, (0*m/s**2, 0.80*s), (-(4.0*m/s**2), 36*km/h/(4.0*m/s**2)))[0] - lauf(36*km/h, (-(5.0*m/s**2), 36*km/h/(5.0*m/s**2)))[0]', karo=70, werte=dict(v_0='36*km/h', t_1='2.0*s', t_2='2.5*s', Ds_1='10*m', Ds_R='8.0*m', Ds_B='12.5*m', Ds_2='20.5*m'),
    figur_loesung=graph([([(0, 10), (0.8, 10), (3.3, 0)], BLAU, 'hinten', (2.75, 5)), ([(0, 10), (2, 0)], GRUEN, 'vorne', (0.5, 3.6))], 3.5, 0.5, 12, 2, ZEITEN, TEMPOACHSE, 'Geschwindigkeit-Zeit-Diagramm: Beide Linien beginnen bei 10 Meter pro Sekunde. Die Linie des vorderen Velos fällt sofort und erreicht nach 2 Sekunden null, jene des hinteren bleibt bis 0.8 Sekunden gleich und erreicht nach 3.3 Sekunden null.',
                          [([(0, 10), (0.8, 10), (3.3, 0), (2, 0)], ROT, '10.5 m', (1.62, 4.2))])),
  t(r'Mit welcher Geschwindigkeit fährt das hintere Velo auf das vordere auf? Steht das vordere dann schon still?', r'\(v \approx 4.47\;\text{m/s} \approx 16.1\;\text{km/h}\), das vordere steht schon.',
    r'<p><strong>Ansatz:</strong> Annahme: Das vordere Velo steht schon, \(10\;\text{m}\) weiter vorne. Bis dorthin hat das hintere \(18\;\text{m}\) Platz. Davon geht der Reaktionsweg ab:</p>\[ \Delta s_B = 8.0\;\text{m} + 10\;\text{m} - 8.0\;\text{m} = 10\;\text{m} \]\[ v^2 = v_0^2 + 2 \cdot a \cdot \Delta s_B \]\[ v^2 = (10\;\text{m/s})^2 - 2 \cdot 4.0\;\text{m/s}^2 \cdot 10\;\text{m} \]\[ v^2 = 20\;\text{m}^2/\text{s}^2 \]\[ v = \sqrt{20\;\text{m}^2/\text{s}^2} \approx 4.47\;\text{m/s} \]<p>Annahme prüfen: Das vordere Velo steht nach \(2.0\;\text{s}\), der Aufprall ist später:</p>\[ 0.80\;\text{s} + \frac{10\;\text{m/s} - 4.472\;\text{m/s}}{4.0\;\text{m/s}^2} \approx 2.18\;\text{s} \]<p>Die Annahme stimmt.</p>',
    '(aufprall(36*km/h, 5.0*m/s**2, 0.80*s, 4.0*m/s**2, 8.0*m)[0], aufprall(36*km/h, 5.0*m/s**2, 0.80*s, 4.0*m/s**2, 8.0*m)[1].v == 0)', werte=dict(v_0='36*km/h', a='-4.0*m/s**2', Ds_B='10*m', v='(20*m**2/s**2)**0.5')),
  t(r'Wie lang dürfte die Reaktionszeit höchstens sein, damit die \(8.0\;\text{m}\) gerade genügen?', r'\(t_R = 0.55\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall ist der Weg des hinteren Velos gleich dem Abstand plus dem Bremsweg des vorderen.</p>\[ v_0 \cdot t_R + 12.5\;\text{m} = 8.0\;\text{m} + 10\;\text{m} \]\[ v_0 \cdot t_R = 5.5\;\text{m} \]\[ t_R = \frac{5.5\;\text{m}}{10\;\text{m/s}} = 0.55\;\text{s} \]<p>Vom Abstand bleiben für die Reaktionszeit also nur \(5.5\;\text{m}\). Die übrigen \(2.5\;\text{m}\) braucht das hintere Velo, weil es schwächer bremst.</p>',
    '(8.0*m + lauf(36*km/h, (-(5.0*m/s**2), 36*km/h/(5.0*m/s**2)))[0] - lauf(36*km/h, (-(4.0*m/s**2), 36*km/h/(4.0*m/s**2)))[0])/(36*km/h)', werte=dict(v_0='36*km/h', t_R='0.55*s')),
 ]),

 dict(id='z2', abschnitt='', kompetenz='4.1-3', stufe='zusatz', titel='Fallende Scheibe treffen', figur=f_zielwurf(),
  auftrag=r'Eine Ballkanone ist genau auf eine Scheibe gerichtet, die \(12.0\;\text{m}\) entfernt und \(5.0\;\text{m}\) höher als die Mündung an einem Magneten hängt. Im Augenblick, in dem der Ball die Mündung verlässt, schaltet der Magnet aus, und die Scheibe fällt. Der Luftwiderstand ist vernachlässigt.', teile=[
  t(r'Der Ball ist beim Abschuss \(15.0\;\text{m/s}\) schnell. Zeige durch Rechnung, dass er die Scheibe trifft. In welcher Höhe über der Mündung geschieht das?', r'Beide sind dann auf der Höhe \(y \approx 1.32\;\text{m}\).',
    r'<p><strong>Ansatz:</strong> Die Schussrichtung folgt aus dem Dreieck mit den Seiten \(12.0\;\text{m}\) und \(5.0\;\text{m}\). Die Länge der Ziellinie ist:</p>\[ \sqrt{(12.0\;\text{m})^2 + (5.0\;\text{m})^2} = 13.0\;\text{m} \]\[ v_{0x} = 15.0\;\text{m/s} \cdot \frac{12.0}{13.0} \approx 13.85\;\text{m/s} \]\[ v_{0y} = 15.0\;\text{m/s} \cdot \frac{5.0}{13.0} \approx 5.769\;\text{m/s} \]<p>Zeit, bis der Ball unter dem Magneten ist:</p>\[ t = \frac{12.0\;\text{m}}{13.85\;\text{m/s}} \approx 0.8667\;\text{s} \]<p>Fallweg in dieser Zeit:</p>\[ \frac{1}{2} \cdot g \cdot t^2 \approx 3.684\;\text{m} \]<p>Höhe des Balls und Höhe der Scheibe:</p>\[ v_{0y} \cdot t - \frac{1}{2} \cdot g \cdot t^2 = 5.0\;\text{m} - 3.684\;\text{m} \approx 1.32\;\text{m} \]<p>Bei der Scheibe steht genau dieselbe Rechnung, denn \(v_{0y} \cdot t\) ist die Höhe der Ziellinie, also \(5.0\;\text{m}\). Beide bleiben in jedem Augenblick gleich weit unter der Linie, die sie ohne Schwerkraft hätten.</p>',
    'scheibe(12.0*m, 5.0*m, 15.0*m/s)[0], abs((scheibe(12.0*m, 5.0*m, 15.0*m/s)[0] - scheibe(12.0*m, 5.0*m, 15.0*m/s)[1]).v) < 1e-6', werte=dict(v_0x='15.0*m/s*12/13', v_0y='15.0*m/s*5/13', t='13.0*m/(15.0*m/s)', y='5.0*m - g*(13.0*m/(15.0*m/s))**2/2')),
  t(r'Wie schnell muss der Ball mindestens sein, damit er die Scheibe trifft, bevor sie tiefer als die Mündung ist?', r'\(v_0 \approx 12.9\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall ist die Scheibe genau um \(5.0\;\text{m}\) gefallen.</p>\[ t = \sqrt{\frac{2 \cdot 5.0\;\text{m}}{9.81\;\text{m/s}^2}} \approx 1.010\;\text{s} \]<p>In dieser Zeit müsste der Ball ohne Schwerkraft die ganze Ziellinie zurücklegen:</p>\[ v_0 = \frac{13.0\;\text{m}}{1.0096\;\text{s}} \approx 12.9\;\text{m/s} \]<p>Ein langsamerer Ball würde die Scheibe auch treffen, aber erst unterhalb der Mündung, falls dort noch kein Boden ist.</p>',
    'grenzschuss(12.0*m, 5.0*m)', werte=dict(t='(10*m/g)**0.5', v_0='13.0*m/(10*m/g)**0.5')),
 ]),

 dict(id='z3', abschnitt='', kompetenz='4.1-2, 4.1-4', stufe='zusatz', titel='Punkte an einem rollenden Rad', figur=f_laufrad(),
  auftrag=r'Ein Veloreifen mit \(34\;\text{cm}\) Radius rollt ohne zu rutschen. Die Achse bewegt sich mit \(v = 6.0\;\text{m/s}\) nach rechts.', teile=[
  t(r'Wie schnell bewegen sich die Punkte A (zuoberst), B (vorne, auf Achshöhe) und C (am Boden) gegenüber der Strasse?', r'\(v_A = 12\;\text{m/s}\), \(v_B \approx 8.49\;\text{m/s}\), \(v_C = 0\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Jeder Punkt des Reifens bewegt sich mit der Achse nach rechts und zugleich auf einem Kreis um die Achse. Weil das Rad rollt, haben beide Geschwindigkeiten denselben Betrag \(6.0\;\text{m/s}\). Addiert werden sie als Vektoren.</p><p>Bei A zeigen beide nach rechts:</p>\[ v_A = 6.0\;\text{m/s} + 6.0\;\text{m/s} = 12\;\text{m/s} \]<p>Bei B zeigt die Drehung nach unten, senkrecht zur Bewegung der Achse:</p>\[ v_B = \sqrt{(6.0\;\text{m/s})^2 + (6.0\;\text{m/s})^2} \approx 8.49\;\text{m/s} \]<p>Bei C zeigt die Drehung nach links:</p>\[ v_C = 6.0\;\text{m/s} - 6.0\;\text{m/s} = 0\;\text{m/s} \]<p>Er rutscht nicht, darum steht der unterste Punkt in diesem Augenblick still.</p>',
    '(rollpunkt(180, 34*cm, 6.0*m/s)[0], rollpunkt(90, 34*cm, 6.0*m/s)[0], None)', genau=True, werte=dict(v_A='12*m/s', v_B='betrag(6.0*m/s, 6.0*m/s)', v_C='0*m/s')),
  t(r'In welcher Höhe über dem Boden liegen die Punkte des Reifens, die gegenüber der Strasse gerade \(6.0\;\text{m/s}\) schnell sind?', r'\(h = 17\;\text{cm}\), also auf halber Achshöhe',
    r'<p><strong>Ansatz:</strong> Zwei Pfeile mit dem Betrag \(6.0\;\text{m/s}\) sollen eine Summe mit demselben Betrag ergeben. Aneinandergehängt bilden sie mit der Summe ein gleichseitiges Dreieck. Die Drehgeschwindigkeit weicht also um \(60°\) von der Richtung nach links ab, die sie bei C hat.</p><p>Der Radius zu diesem Punkt ist damit auch um \(60°\) gegen die Senkrechte gedreht:</p>\[ h = r - r \cdot \cos(60°) = \frac{r}{2} = 17\;\text{cm} \]<p>Das gilt vorne und hinten am Reifen. Alle Punkte darüber sind schneller als die Achse, alle darunter langsamer.</p>',
    'rollhoehe(34*cm, 6.0*m/s)', werte=dict(h='17*cm', r='34*cm'),
    figur_loesung=vektoren([('Achse', 6, 0, GRUEN), ('Drehung', -3, 5.19615, ORANGE)], 18, kette=True, res='summe', res_index='', winkel=[(0, 60, 28, '60°')], sym='v', alt='Zwei gleich lange Pfeile, die Geschwindigkeit der Achse nach rechts und die der Drehung schräg nach links oben. Die Summe ist gleich lang, das Dreieck ist gleichseitig.')),
 ]),

 dict(id='z4', abschnitt='', kompetenz='4.1-4, 4.1-2', stufe='zusatz', titel='Zwei Läuferinnen auf der Kreisbahn', figur=f_rundbahn(),
  auftrag=r'Zwei Eisläuferinnen starten nebeneinander und fahren gleichförmig im selben Drehsinn um einen Platz. Läuferin 1 fährt innen mit \(25.0\;\text{m}\) Radius und \(8.0\;\text{m/s}\), Läuferin 2 aussen mit \(30.0\;\text{m}\) Radius und \(8.5\;\text{m/s}\).', teile=[
  t(r'Nach welcher Zeit sind sie zum ersten Mal wieder nebeneinander, das heisst vom Mittelpunkt aus in derselben Richtung?', r'\(t \approx 171\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Auf den Winkel kommt es an, nicht auf den Weg. Zuerst die Winkelgeschwindigkeiten:</p>\[ \omega_1 = \frac{8.0\;\text{m/s}}{25.0\;\text{m}} = 0.320\;\text{rad/s} \]\[ \omega_2 = \frac{8.5\;\text{m/s}}{30.0\;\text{m}} \approx 0.2833\;\text{rad/s} \]<p>Läuferin 1 ist langsamer, dreht aber schneller. Nebeneinander sind sie wieder, wenn sie eine ganze Runde Vorsprung hat:</p>\[ \omega_1 \cdot t - \omega_2 \cdot t = 2 \cdot \pi \]\[ t = \frac{2 \cdot \pi}{0.320\;\text{rad/s} - 0.28333\;\text{rad/s}} \]\[ t \approx 171\;\text{s} \]<p>Läuferin 1 hat dann knapp \(9\) Runden hinter sich.</p>',
    'einrunden(25.0*m, 8.0*m/s, 30.0*m, 8.5*m/s)', werte=dict(omega_1='8.0*m/s/(25.0*m)', omega_2='8.5*m/s/(30.0*m)', t='2*pi/(8.0*m/s/(25.0*m) - 8.5*m/s/(30.0*m))')),
  t(r'Wie gross ist der Betrag der Geschwindigkeit, mit der sich Läuferin 2 gegenüber Läuferin 1 bewegt, wenn sie nebeneinander fahren? Und wie gross, wenn sie einander genau gegenüber sind?', r'\(0.50\;\text{m/s}\) nebeneinander, \(16.5\;\text{m/s}\) gegenüber',
    r'<p><strong>Ansatz:</strong> Die relative Geschwindigkeit ist die Differenz der beiden Vektoren. Nebeneinander zeigen beide in dieselbe Richtung:</p>\[ 8.5\;\text{m/s} - 8.0\;\text{m/s} = 0.50\;\text{m/s} \]<p>Genau gegenüber zeigen die Tangenten in entgegengesetzte Richtungen:</p>\[ 8.5\;\text{m/s} + 8.0\;\text{m/s} = 16.5\;\text{m/s} \]<p>Die Beträge der Geschwindigkeiten sind immer dieselben. Nur weil sich die Richtungen ändern, schwankt die relative Geschwindigkeit zwischen diesen beiden Werten.</p>',
    '(relativ(8.0*m/s, 8.5*m/s, 0), relativ(8.0*m/s, 8.5*m/s, 180))'),
 ]),

 dict(id='z5', abschnitt='', kompetenz='4.1-3', stufe='zusatz', titel='Drei Lichtschranken', figur=f_lichtschranken(),
  auftrag=r'Ein leerer Schlitten gleitet gleichmässig beschleunigt einen flachen Hang hinunter. Drei Lichtschranken stehen im Abstand von je \(10.0\;\text{m}\). Für die erste Strecke braucht er \(4.00\;\text{s}\), für die zweite \(2.43\;\text{s}\).', teile=[
  t(r'Berechne die Beschleunigung und die Geschwindigkeit bei der ersten Lichtschranke.', r'\(a \approx 0.502\;\text{m/s}^2\), \(v_1 \approx 1.50\;\text{m/s}\)',
    r'<p><strong>Ansatz:</strong> Bei gleichmässiger Beschleunigung ist die Durchschnittsgeschwindigkeit eines Abschnitts gleich der Momentangeschwindigkeit in der Mitte seiner Zeit.</p>\[ v_A = \frac{10.0\;\text{m}}{4.00\;\text{s}} = 2.50\;\text{m/s} \]\[ v_B = \frac{10.0\;\text{m}}{2.43\;\text{s}} \approx 4.115\;\text{m/s} \]<p>Zwischen diesen beiden Zeitpunkten vergehen die zweite Hälfte der ersten und die erste Hälfte der zweiten Zeit:</p>\[ \Delta t = 2.00\;\text{s} + 1.215\;\text{s} = 3.215\;\text{s} \]\[ a = \frac{v_B - v_A}{\Delta t} \]\[ a = \frac{4.115\;\text{m/s} - 2.50\;\text{m/s}}{3.215\;\text{s}} \approx 0.502\;\text{m/s}^2 \]\[ v_1 = v_A - a \cdot 2.00\;\text{s} \approx 1.50\;\text{m/s} \]<p>Der andere Weg sind zwei Gleichungen für die beiden Strecken mit den Unbekannten \(v_1\) und \(a\).</p>',
    'schranken(10.0*m, 4.00*s, 2.43*s)[:2]', werte=dict(v_A='10.0*m/(4.00*s)', v_B='10.0*m/(2.43*s)', Dt='3.215*s', a='schranken(10.0*m, 4.00*s, 2.43*s)[0]', v_1='schranken(10.0*m, 4.00*s, 2.43*s)[1]')),
  t(r'Der Schlitten wurde weiter oben aus der Ruhe losgelassen. Wie weit oberhalb der ersten Lichtschranke war das?', r'\(\Delta s \approx 2.22\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Geschwindigkeit-Weg-Gesetz mit Anfangsgeschwindigkeit null.</p>\[ v_1^2 = 2 \cdot a \cdot \Delta s \]\[ \Delta s = \frac{v_1^2}{2 \cdot a} \]\[ \Delta s = \frac{(1.495\;\text{m/s})^2}{2 \cdot 0.5024\;\text{m/s}^2} \approx 2.22\;\text{m} \]<p>Rechnest du mit den gerundeten Werten \(1.50\;\text{m/s}\) und \(0.502\;\text{m/s}^2\) weiter, erhältst du \(2.24\;\text{m}\). Zwischenwerte darum im Rechner stehen lassen.</p>',
    'schranken(10.0*m, 4.00*s, 2.43*s)[2]', werte=dict(a='schranken(10.0*m, 4.00*s, 2.43*s)[0]', v_1='schranken(10.0*m, 4.00*s, 2.43*s)[1]', Ds='schranken(10.0*m, 4.00*s, 2.43*s)[2]')),
 ]),
]
