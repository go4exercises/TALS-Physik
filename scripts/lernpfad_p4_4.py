r"""Lernpfad 4.4 Statik: nur die Aufgaben. Felder: Kopf von lernpfad_p4_2.py. Darstellung: build-lernpfade.py, Nachrechnung: verify_lernpfade.py.

Umfang nach dem Auftrag vom 31.12.2026: ein eigener, kürzerer Lernpfad zu Drehmoment, Auflagerkräften und Gleichgewicht der Momente.
Kräfte erkennen, Federkraft, Reibung und schiefe Ebene stehen im Lernpfad 4.2 Dynamik (Abschnitte A, B, D), hier nur der Verweis.
Eigene Aufgaben: keine Zahlen und Situationen aus Themenseite, Leitprogramm, Präsentation, Kompetenzmatrix und Lernpfad 4.2 Dynamik.

Bezeichnungen: F_G Gewichtskraft des Körpers, den die Skizze zeigt; Lasten darauf mit einem Wort als Index (F_Kiste, m_Kiste). F_S Seilkraft, zwei verschiedene
F_1, F_2. F_A, F_B Auflagerkräfte, F_D Kraft am Drehpunkt, F_K Kraft an der Kippkante, F_res Resultierende (F_R ist die Reibungskraft). r Hebelarm, l Länge des
Hebels, M Drehmoment (im Gegenuhrzeigersinn positiv).

kraftbild(...) zeichnet die Kräfte an einem beliebigen Körper massstäblich, mit Hebelarmen. Es trägt data-vektoren, der Selbsttest misst also
Länge und Richtung der Pfeile und die Kräftesumme; die Momentensumme prüft kraftbild selbst und bricht sonst ab.
"""
import math
import re

from lernpfad_bild import BERNSTEIN, BLAU, LILA, ORANGE, ROT, hebel, vektoren
from lernpfad_einheiten import Q, g, grad, kg, m
from lernpfad_figuren import (FEIN, FLAECHE, GRAU, HOLZ, STRICH, TINTE, boden, fachwerk, gedreht, gleich, kreis, linie, mass, mass_senkrecht, pfeil, plan, rad, recht, spitze,
                              svg, text, winde, z, zeichen)

G = 9.81
SIN, COS, TAN = (lambda w: math.sin(math.radians(w))), (lambda w: math.cos(math.radians(w))), (lambda w: math.tan(math.radians(w)))
SKIZZE = False

SEITE = dict(
    datei='lernpfade/statik.html', nr='4.4', titel='Statik von Festkörpern', matrix=['4.4'],
    vorwissen=r'Gewichtskraft \(F_G = m \cdot g\) und die Winkelfunktionen im rechtwinkligen Dreieck: Sinus ist Gegenkathete durch Hypotenuse, Kosinus Ankathete durch Hypotenuse, Tangens Gegenkathete durch Ankathete.',
    praesentation=[('praesentationen/statik.html', 'Präsentation Statik')], vorlink=('Präsentation Dynamik', 'praesentationen/dynamik.html'),
    vorher='Mach dir zuerst eine Skizze mit allen Kräften und dem Drehpunkt.',
    skizzen=r'<strong>Skizzen im Lösungsweg:</strong> Innerhalb einer Skizze sind alle Kraftpfeile im gleichen Massstab gezeichnet. Der Punkt am Pfeil ist der Angriffspunkt, eine gestrichelte Linie in Richtung der Kraft die Wirkungslinie. '
            r'Der Hebelarm \(r\) ist der senkrechte Abstand vom Drehpunkt D zur Wirkungslinie. Drehmomente sind im Gegenuhrzeigersinn positiv. '
            r'\(F_G\) ist die Gewichtskraft des gezeichneten Körpers, Lasten darauf haben ein Wort als Index.',
    rechnen=r'\(g = 9.81\;\text{m/s}^2\). Balken, Bretter und Stangen sind gleichmässig gebaut, ihr Schwerpunkt liegt in der Mitte, wenn nichts anderes steht.',
    druck=r'\(g = 9.81\;\text{m/s}^2\), Schwerpunkt von Balken in der Mitte',
)

ABSCHNITTE = [
    dict(id='A', titel='Kräfte als Vektoren, Resultierende',
         kurz=r'Eine Kraft hat Betrag, Richtung und Angriffspunkt. Hier zerlegst du Kräfte in Komponenten und setzt mehrere zur Resultierenden \(F_{\text{res}}\) zusammen (in der Präsentation heisst sie \(F_R\), hier steht \(F_R\) für die Reibungskraft). '
              r'Kräfte erkennen und einzeichnen übst du im <a href="../lernpfade/dynamik.html#a">Lernpfad 4.2 Dynamik, Abschnitt A</a>.',
         lernen=[2, 3, 4], themenseite=['themen/p4-4-statik.html#komponenten', 'themen/p4-4-statik.html#resultierende'],
         werkzeuge=['werkzeuge/freischneiden.html#aufgabe-kraefteplan'], simulationen=[]),
    dict(id='B', titel='Gleichgewicht am Punkt',
         kurz=r'Greifen alle Kräfte an einem Punkt an, genügt eine Bedingung: Ihre Summe ist null, waagrecht und senkrecht. Seilkräfte heissen hier \(F_S\), zwei verschiedene \(F_1\) und \(F_2\) (in der Präsentation \(S_1\) und \(S_2\)). Reibung und schiefe Ebene, auch das sind Gleichgewichte, stehen im '
              r'Lernpfad 4.2 Dynamik, <a href="../lernpfade/dynamik.html#b">Abschnitt B</a> und <a href="../lernpfade/dynamik.html#d">Abschnitt D</a>.',
         lernen=[8, 9, 11], themenseite=['themen/p4-4-statik.html#punkt'],
         werkzeuge=['werkzeuge/freischneiden.html#aufgabe-kraefteplan'], simulationen=[('Flaschenzug (3D)', 'simulationen/mechanik-3d.html#flaschenzug')]),
    dict(id='C', titel='Drehmoment und Hebel',
         kurz=r'Bei einem ausgedehnten Körper zählt auch, wo die Kraft angreift. Ihre Drehwirkung ist das Drehmoment \(M = F \cdot r\). Im Gleichgewicht sind die Drehmomente links herum und rechts herum gleich gross.',
         lernen=[13, 14, 15], themenseite=['themen/p4-4-statik.html#drehmoment', 'themen/p4-4-statik.html#hebel'],
         werkzeuge=['werkzeuge/drehmoment-und-gleichgewicht.html#aufgabe-hebelarm', 'werkzeuge/drehmoment-und-gleichgewicht.html#aufgabe-wippe'],
         simulationen=['simulationen/turmdrehkran.html']),
    dict(id='D', titel='Auflagerkräfte',
         kurz=r'Jetzt brauchst du beide Bedingungen: Die Summe der Kräfte ist null, und die Summe der Drehmomente ist null. Der Drehpunkt ist frei wählbar. Lege ihn dorthin, wo eine unbekannte Kraft angreift, dann fällt sie aus der Momentengleichung.',
         lernen=[17, 18, 21], themenseite=['themen/p4-4-statik.html#auflager'],
         werkzeuge=['werkzeuge/drehmoment-und-gleichgewicht.html#aufgabe-auflager'], simulationen=['simulationen/turmdrehkran.html']),
    dict(id='E', titel='Schwerpunkt und Kippen',
         kurz=r'Die Gewichtskraft greift am Schwerpunkt S an. Solange ihre Wirkungslinie durch die Standfläche geht, bleibt ein Körper stehen. Beim Kippen ist die Kante, um die er sich dreht, der Drehpunkt.',
         lernen=[19, 20], themenseite=[('Auflagerkräfte', 'themen/p4-4-statik.html#auflager')], werkzeuge=[], simulationen=['simulationen/turmdrehkran.html']),
]

KOMPETENZEN = {'4.4-1': 'Kraft als Vektor', '4.4-2': 'Drehmoment', '4.4-3': 'Kräfte am ruhenden Körper', '4.4-4': 'Resultierende und Gleichgewicht am Punkt', '4.4-5': 'Gleichgewicht der Kräfte und Momente'}

LERNEN = {'wirkung': 2, 'komponenten': 3, 'resultierende': 4, 'rolle': 5, 'ruhe': 7, 'lampe': 8, 'flach': 9, 'moment': 13, 'hebel': 14, 'kurbel': 15,
          'ausleger': 17, 'lager': 18, 'schwerpunkt': 19, 'kippen': 20, 'brett': 21, 'leiter': 22}

UMFANG = {('A', 'kern'): (4, 12), ('A', 'vertiefung'): (1, 3), ('B', 'kern'): (3, 7), ('B', 'vertiefung'): (2, 4), ('C', 'kern'): (7, 22), ('C', 'vertiefung'): (2, 4),
          ('D', 'kern'): (4, 10), ('D', 'vertiefung'): (2, 5), ('E', 'kern'): (3, 8), ('E', 'vertiefung'): (1, 2), ('', 'anwendung'): (5, 12), ('', 'zusatz'): (3, 6)}

MINUTEN = dict(kern=3, vertiefung=6, anwendung=8, zusatz=10)
WAHL_MINUTEN = 1


def t(text, resultat, loesung, pruefung, **mehr):
    return dict(text=text, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


def w(text, wahl, resultat, loesung, pruefung, **mehr):
    """Teil zum Antippen: wahl sind die Antworten, resultat ist die richtige; pruefung rechnet sie aus."""
    return dict(text=text, wahl=wahl, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


RF = ('Richtig', 'Falsch')
GROSS = ('grösser', 'gleich gross', 'kleiner')


# ── Kräfte an einem beliebigen Körper ─────────────────────────────────────────────────────────────
def bogen(x, y, a, e, r, name='', wo=None, weg=11):
    """Winkelbogen um (x, y) in Bildpunkten, von a bis e in Grad im Gegenuhrzeigersinn."""
    p = [(x + r * COS(v), y - r * SIN(v)) for v in (a, e)]
    s = f'<path d="M{z(p[0][0])} {z(p[0][1])} A{r} {r} 0 {int(e - a > 180)} 0 {z(p[1][0])} {z(p[1][1])}" fill="none" stroke="{TINTE}" stroke-width="1.3"/>'
    v = (a + e) / 2 if wo is None else wo
    return s + (text(x + (r + weg + 2.6 * len(name)) * COS(v), y - (r + weg) * SIN(v) + 5, name) if name else '')


def kraftbild(koerper, kraefte, pxm, pxn, dreh=None, arme=(), rahmen=(0, 0, 0, 0), null=True, momente=True, davor='', alt='', titel=''):
    """Freigeschnittener Körper mit Kräften im Massstab. Koordinaten in m (x nach rechts, y nach oben), Kräfte in N; pxm Bildpunkte je Meter, pxn je Newton.
    koerper: SVG in Bildpunkten um denselben Ursprung. kraefte: [(Index, x, y, Fx, Fy, Farbe, Angaben)], Angaben freiwillig: druck=True setzt die Spitze an den
    Angriffspunkt, ort=(dx, dy, Anker) die Beschriftung, vom freien Ende des Pfeils aus. dreh: Drehpunkt (x, y). arme: [(Index, Name, dx, dy)] Hebelarm vom
    Drehpunkt zur Wirkungslinie, Beschriftung um (dx, dy) neben seiner Mitte. rahmen: (links, oben, rechts, unten) des Körpers in Bildpunkten.
    null: Kräftesumme null (misst der Selbsttest), momente: Momentensumme null (wird hier geprüft)."""
    P = lambda x, y: (x * pxm, -y * pxm)
    s, vorne, worte = koerper, '', []
    xs, ys = [rahmen[0], rahmen[2]], [rahmen[1], rahmen[3]]
    gross = max(math.hypot(k[3], k[4]) for k in kraefte)
    if momente:
        summe = sum((x - dreh[0]) * fy - (y - dreh[1]) * fx for _, x, y, fx, fy, *_ in kraefte)
        weite = max(math.hypot(k[1] - dreh[0], k[2] - dreh[1]) for k in kraefte)
        if abs(summe) > 1e-3 * gross * weite:
            raise ValueError(f'kraftbild {alt or [k[0] for k in kraefte]}: Summe der Momente {summe:.4g} N·m')
    lage = {k[0]: k for k in kraefte}
    for index, name, ax, ay in arme:
        _, x, y, fx, fy, *_ = lage[index]
        n = math.hypot(fx, fy)
        q = ((dreh[0] - x) * fx + (dreh[1] - y) * fy) / n / n
        fuss = P(x + q * fx, y + q * fy)
        a, d = P(x, y), P(*dreh)
        ex, ey = fx / n, -fy / n
        richtung = 1 if q > 0 else -1
        s += linie(*a, fuss[0] + 12 * ex * richtung, fuss[1] + 12 * ey * richtung, GRAU, 1.2, ' stroke-dasharray="5 4"')
        L = math.hypot(fuss[0] - d[0], fuss[1] - d[1])
        hx, hy = (d[0] - fuss[0]) / L, (d[1] - fuss[1]) / L
        kx, ky = -ex * richtung, -ey * richtung                  # rechter Winkel auf der Seite des Angriffspunkts
        if math.hypot(a[0] - fuss[0], a[1] - fuss[1]) < 8:
            kx, ky = -kx, -ky
        s += linie(*d, *fuss, BERNSTEIN, 2.4)
        s += f'<polyline points="{z(fuss[0] + 7 * hx)},{z(fuss[1] + 7 * hy)} {z(fuss[0] + 7 * (hx + kx))},{z(fuss[1] + 7 * (hy + ky))} {z(fuss[0] + 7 * kx)},{z(fuss[1] + 7 * ky)}" fill="none" stroke="{BERNSTEIN}" stroke-width="1.2"/>'
        mx, my = (d[0] + fuss[0]) / 2 + ax, (d[1] + fuss[1]) / 2 + ay
        vorne += zeichen(mx, my + 5, *name.split('_'), anker='middle', farbe=BERNSTEIN) if '_' in name else zeichen(mx, my + 5, name, anker='middle', farbe=BERNSTEIN)
        xs += [mx - 14, mx + 14, fuss[0]]
        ys += [my - 12, my + 14, fuss[1]]
    s += davor
    for index, x, y, fx, fy, farbe, *angaben in kraefte:
        an = angaben[0] if angaben else {}
        (px, py), dx, dy = P(x, y), fx * pxn, -fy * pxn
        n = math.hypot(dx, dy)
        ex, ey = dx / n, dy / n
        x0, y0 = (px - dx, py - dy) if an.get('druck') else (px, py)
        s += f'<g data-vek="F_{index}" data-n="{fx:.4f};{fy:.4f}" data-art="kraft">' + pfeil(x0, y0, dx, dy, farbe) + '</g>'
        if not an.get('druck'):
            s += kreis(px, py, 2.8, farbe, farbe, 1)
        fx0, fy0 = (x0, y0) if an.get('druck') else (x0 + dx, y0 + dy)      # freies Ende
        r = -1 if an.get('druck') else 1
        if 'ort' in an:
            ox, oy, anker = an['ort']
        else:
            anker = 'start' if r * ex > 0.35 else 'end' if r * ex < -0.35 else 'middle'
            ox, oy = 7 * r * ex, 7 * r * ey + (0 if r * ey < -0.6 else 13 if r * ey > 0.6 else 5)
        tx, ty, b = fx0 + ox, fy0 + oy, 14 + 7 * len(index)
        idx = 'S' if index in ('S1', 'S2') else index        # zwei gleich grosse Seilkräfte
        vorne += zeichen(tx, ty, 'F', idx, anker, farbe)
        li = {'start': 0, 'end': -b, 'middle': -b / 2}[anker]
        xs += [x0, x0 + dx, tx + li, tx + li + b]
        ys += [y0, y0 + dy, ty - 14, ty + 8]
        worte.append(f'F {idx}')
    if dreh is not None and arme:
        d = P(*dreh)
        vorne += kreis(*d, 4, '#fff', TINTE, 2)
    x0, x1, y0, y1 = min(xs) - 6, max(xs) + 6, min(ys) - 6, max(ys) + 6
    if titel:
        y0 -= 20
        vorne += text(x0 + 4, y0 + 15, titel, 'start', TINTE, 14, ' font-weight="600"')
    return svg(s + vorne, x0, y0, x1, y1, (alt or 'Freigeschnittener Körper') + ', Kräfte ' + ', '.join(worte) + '.', f' data-vektoren="{pxn};{"null" if null else ""}" data-gross="{gross}"')


# ── Bausteine der Ausgangsfiguren ─────────────────────────────────────────────────────────────────
def mensch(x, y, arme=(((0, -60), (9, -46), (8, -34)), ((0, -60), (-9, -46), (-8, -34))), beine=(((0, -36), (6, -18), (6, 0), (11, 0)), ((0, -36), (-5, -18), (-6, 0), (-1, 0))),
           rumpf=((0, -36), (0, -60)), kopf=(1, -74), s=1.0, r=1, farbe=GRAU):
    """Person in Seitenansicht, 82 Bildpunkte gross, Füsse bei (x, y). r=-1 spiegelt."""
    zug = lambda p, b: '<polyline points="' + ' '.join(f'{z(u)},{z(v)}' for u, v in p) + f'" stroke="{farbe}" stroke-width="{b}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    return (f'<g transform="translate({z(x)} {z(y)}) scale({s * r:.3f} {s:.3f})">' + ''.join(zug(p, 6.5) for p in beine) + zug(rumpf, 9) + ''.join(zug(p, 5) for p in arme) + kreis(*kopf, 8.5, farbe, farbe) + '</g>')


def sitzend(x, y, s=1.0, r=1, farbe=GRAU):
    """Person, sitzt auf der Höhe y, blickt nach rechts (r=1), Hände vorne auf der Unterlage."""
    return mensch(x, y, arme=(((0, -30), (9, -18), (17, -6)),), beine=(((0, -5), (17, -5), (19, 14), (25, 14)),), rumpf=((0, -5), (0, -30)), kopf=(1, -44), s=s, r=r, farbe=farbe)


def baum(x, y, h, stamm=12, krone=30):
    s = f'<path d="M{z(x - stamm / 2 - 5)} {z(y)} Q{z(x - stamm / 2)} {z(y - 8)} {z(x - stamm / 2 + 1)} {z(y - 26)} L{z(x - stamm / 2 + 2)} {z(y - h + krone)} H{z(x + stamm / 2 - 2)} L{z(x + stamm / 2 - 1)} {z(y - 26)} Q{z(x + stamm / 2)} {z(y - 8)} {z(x + stamm / 2 + 5)} {z(y)} Z" fill="#a98660" stroke="{GRAU}" stroke-width="1.4"/>'
    for dx, dy, r in ((-0.55, 0.35, 0.62), (0.55, 0.3, 0.62), (0, -0.25, 0.75), (0, 0.5, 0.6)):
        s += kreis(x + dx * krone, y - h + krone * (1 + dy) - krone * 0.35, r * krone, '#b9cfa4', '#7f9a68', 1.2)
    return s


def haken(x, y, farbe=GRAU):
    """Kranhaken, das Seil kommt von oben in (x, y - 22), die Last hängt in (x, y)."""
    return (recht(x - 8, y - 26, 16, 12, '#d9a441', GRAU, 2) + f'<path d="M{z(x)} {z(y - 14)} v4 q8 2 8 9 q0 8 -8 8 q-7 0 -8 -6" fill="none" stroke="{farbe}" stroke-width="3" stroke-linecap="round"/>')


def rechter_winkel(x, y, w, r=8, farbe=TINTE):
    """Zeichen für den rechten Winkel, Scheitel (x, y), Schenkel in den Richtungen w und w + 90 Grad."""
    a, b = (r * COS(w), -r * SIN(w)), (r * COS(w + 90), -r * SIN(w + 90))
    return f'<polyline points="{z(x + a[0])},{z(y + a[1])} {z(x + a[0] + b[0])},{z(y + a[1] + b[1])} {z(x + b[0])},{z(y + b[1])}" fill="none" stroke="{farbe}" stroke-width="1.2"/>'


def drehpunkt(x, y, name='D', dx=-9, dy=16, anker='end'):
    return kreis(x, y, 4.2, '#fff', TINTE, 2) + (text(x + dx, y + dy, name, anker, mehr=' font-weight="600"') if name else '')


def rolle(x, y, r):
    return kreis(x, y, r, '#cfd8e2', TINTE, 1.8) + kreis(x, y, r * 0.72, 'none', GRAU, 1) + kreis(x, y, 3, TINTE)


def schwerpunkt(x, y, name='S', dx=8, dy=-6, anker='start'):
    """Schwerpunktzeichen: Kreis mit zwei dunklen Vierteln."""
    r = 5.5
    return (kreis(x, y, r, '#fff', TINTE, 1.4) + f'<path d="M{z(x)} {z(y)} L{z(x)} {z(y - r)} A{r} {r} 0 0 1 {z(x + r)} {z(y)} Z M{z(x)} {z(y)} L{z(x)} {z(y + r)} A{r} {r} 0 0 1 {z(x - r)} {z(y)} Z" fill="{TINTE}"/>'
            + (text(x + dx, y + dy, name, anker, mehr=' font-weight="600"') if name else ''))


def wand(x, y0, y1, links=True):
    """Mauer mit der Oberfläche bei x; links=True: Der Raum liegt rechts davon."""
    d = -12 if links else 12
    s = recht(min(x, x + d), y0, 12, y1 - y0, '#e4ddd0', FEIN, 0, 1)
    y = y0 + 6
    while y < y1 - 4:
        s += linie(x, y, x + d, y + 8, FEIN, 1.2)
        y += 12
    return s + linie(x, y0, x, y1, GRAU, 2)


# ── Ausgangsfiguren A ─────────────────────────────────────────────────────────────────────────────
def f_drachen():
    hx, hy, L = 20, -52, 158
    kx, ky = hx + L * COS(55), hy - L * SIN(55)
    s = boden(-60, 190) + mensch(0, 0, arme=(((0, -60), (10, -54), (20, -52)), ((0, -60), (9, -48), (20, -52))))
    s += linie(hx, hy, kx, ky, TINTE, 1.6) + linie(hx, hy, hx + 74, hy, GRAU, 1.2, STRICH) + bogen(hx, hy, 0, 55, 34, '55°')
    s += f'<g transform="translate({z(kx)} {z(ky)}) rotate(35)"><polygon points="0,-34 24,-8 0,32 -24,-8" fill="#e3b04b" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>' + linie(0, -34, 0, 32, GRAU, 1.2) + linie(-24, -8, 24, -8, GRAU, 1.2) + '</g>'
    sx, sy = kx - 32 * SIN(35), ky + 32 * COS(35)
    s += f'<path d="M{z(sx)} {z(sy)} q-6 12 -16 12 q-10 0 -14 12 q-3 8 -12 9" fill="none" stroke="{GRAU}" stroke-width="1.8"/>'
    return svg(s, -64, ky - 40, 194, 14, 'Eine Person steht auf der Wiese und hält einen Drachen. Die Schnur steigt unter 55 Grad an.')


def f_blachen():
    L = 118
    ax, ay, bx, by = L, 0, L * COS(50), -L * SIN(50)
    def blache(e, farbe, pfloecke):
        s = '<polygon points="' + ' '.join(f'{z(u)},{z(v)}' for u, v in e) + f'" fill="{farbe}" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
        for (u, v), (p, q) in zip(e[1:], pfloecke):
            s += linie(u, v, p, q, TINTE, 1.4) + kreis(p, q, 3, GRAU, GRAU)
        return s + ''.join(kreis(u, v, 2.6, '#fff', TINTE, 1.2) for u, v in e)
    s = linie(0, 0, ax, ay, TINTE, 2) + linie(0, 0, bx, by, TINTE, 2)
    s += blache([(ax, ay), (158, -40), (214, -10), (176, 34)], '#c9d8c0', [(156, -58), (232, -14), (180, 52)])
    s += blache([(bx, by), (52, -142), (104, -178), (134, -122)], '#d8cbb0', [(34, -148), (110, -196), (152, -118)])
    s += kreis(0, 0, 15, '#a98660', TINTE) + kreis(0, 0, 9, 'none', '#7f6242', 1) + kreis(0, 0, 4, 'none', '#7f6242', 1) + text(-20, 5, 'Baum', 'end')
    s += bogen(0, 0, 0, 50, 40, '50°') + text(78, 18, 'Seil 1') + text(40, -78, 'Seil 2', 'end')
    return svg(s, -64, -202, 238, 58, 'Von oben gesehen: Von einem Baum führen zwei Seile zu den Ecken von zwei gespannten Blachen. Der Winkel zwischen den Seilen ist 50 Grad.')


def f_roboter(pfeile=True):
    s = recht(-122, -92, 244, 184, '#dfeaf0', '#dfeaf0', 6)
    s += recht(-38, -24, 76, 18, '#e3b04b', TINTE, 6) + recht(-34, -6, 68, 26, '#f3efe6', TINTE, 3) + linie(-34, 20, -34, 28, GRAU, 3) + linie(34, 20, 34, 28, GRAU, 3) + linie(-40, 28, 40, 28, GRAU, 3)
    s += kreis(27, 6, 7, '#cfe0ea', TINTE) + kreis(27, 6, 3, TINTE) + recht(-48, 0, 12, 12, '#cfd8e2', TINTE, 2) + recht(-12, -2, 24, 16, '#cfd8e2', TINTE, 2) + linie(-6, 6, 6, 6, GRAU, 1.6) + linie(0, 0, 0, 12, GRAU, 1.6)
    for dx, dy, nr, tx, ty, anker in ((1, 0, '1', 104, -8, 'middle'), (0, -1, '2', 9, -76, 'start'), (-1, 0, '3', -104, -8, 'middle'), (0, 1, '4', 9, 82, 'start')):
        x, y = (42 * dx + (-8 if dx < 0 else 0), 2) if dx else (0, 26 * dy + (4 if dy > 0 else 0))
        s += pfeil(x, y, 54 * dx, 54 * dy, ORANGE) + zeichen(tx, ty, 'F', nr, anker, ORANGE)
    return svg(s, -124, -94, 124, 94, 'Ein Tauchroboter unter Wasser. Vier gleich lang gezeichnete Kraftpfeile: F 1 nach rechts, F 2 nach oben, F 3 nach links, F 4 nach unten.')


def f_seilpark():
    s = ''
    enden = [(0, 148), (75, 128), (200, 122)]
    for (v, L), nr in zip(enden, '123'):
        s += linie(0, 0, L * COS(v), -L * SIN(v), TINTE, 2.2)
    for v, L in [(0, 0)] + enden:
        x, y = L * COS(v), -L * SIN(v)
        s += recht(x - 17, y - 17, 34, 34, HOLZ, GRAU, 2) + ''.join(linie(x - 17, y + k, x + 17, y + k, '#c4a36c', 1) for k in (-8, 0, 8)) + kreis(x, y, 6, '#a98660', TINTE)
    for (v, L) in enden:                                         # Seile über den Plattformen bis zum Mast
        s += linie(6 * COS(v), -6 * SIN(v), (L - 6) * COS(v), -(L - 6) * SIN(v), TINTE, 2.2)
    s += bogen(0, 0, 0, 75, 38, '75°', 34) + bogen(0, 0, 0, 200, 27, '200°', 128, 12)
    s += text(88, 18, 'Seil 1') + text(38, -84, 'Seil 2', 'start') + text(-66, 46, 'Seil 3') + text(8, 34, 'Mast')
    return svg(s, -138, -146, 170, 66, 'Von oben gesehen: Von einem Mast im Seilpark führen drei Seile zu anderen Masten, in den Richtungen 0, 75 und 200 Grad.')


# ── Ausgangsfiguren B ─────────────────────────────────────────────────────────────────────────────
def f_lampion():
    x, tief = 128, 44
    s = boden(-20, 276)
    for p in (0, 2 * x):
        s += recht(p - 4, -150, 8, 150, HOLZ, GRAU, 1)
    y0, k = -138, -138 + tief
    al = math.degrees(math.atan(tief / x))
    s += f'<polyline points="0,{y0} {x},{k} {2 * x},{y0}" fill="none" stroke="{TINTE}" stroke-width="1.8"/>' + kreis(0, y0, 2.6, TINTE) + kreis(2 * x, y0, 2.6, TINTE)
    s += linie(4, y0, 2 * x - 4, y0, GRAU, 1.1, STRICH) + bogen(0, y0, -al, 0, 52, 'α') + bogen(2 * x, y0, 180, 180 + al, 52, 'α')
    s += linie(x, k, x, k + 12, TINTE, 1.4) + f'<ellipse cx="{x}" cy="{k + 32}" rx="24" ry="20" fill="#e8a05a" stroke="{TINTE}" stroke-width="1.5"/>' + ''.join(f'<ellipse cx="{x}" cy="{k + 32}" rx="{r}" ry="20" fill="none" stroke="#b9702e" stroke-width="1"/>' for r in (8, 17))
    s += recht(x - 8, k + 10, 16, 5, GRAU, GRAU, 1) + recht(x - 8, k + 50, 16, 5, GRAU, GRAU, 1) + kreis(x, k, 2.6, TINTE)
    return svg(s, -24, -162, 280, 14, 'Ein Lampion hängt in der Mitte einer Schnur zwischen zwei Pfosten. Beide Hälften bilden mit der Waagrechten den Winkel Alpha.')


def f_betonrohr():
    h, a = 100, 100 / TAN(55)
    m = -h - 62                                                  # Kran mit Turm rechts, Ausleger nach links, Gegengewicht hinten
    s = boden(-126, 214, 78) + fachwerk(166, 76, 166, m - 8, 18, 15) + recht(144, 70, 44, 8, '#8d8778', GRAU, 1) + linie(166, m - 34, -40, m - 8, GRAU, 1.6) + linie(166, m - 34, 200, m - 8, GRAU, 1.6)
    s += linie(158, m - 8, 166, m - 34, GRAU, 2.4) + linie(174, m - 8, 166, m - 34, GRAU, 2.4) + fachwerk(-60, m, 208, m, 16, 14) + recht(186, m + 8, 20, 24, '#8d8778', GRAU, 1)
    s += recht(-13, -h - 53, 26, 8, '#d9a441', GRAU, 1) + linie(0, -h - 45, 0, -h - 24, TINTE, 2.2)
    s += recht(-118, 6, 236, 42, '#d6d3cb', GRAU, 4) + f'<ellipse cx="118" cy="27" rx="8" ry="21" fill="#bdb9af" stroke="{GRAU}" stroke-width="1.6"/><ellipse cx="118" cy="27" rx="5" ry="13" fill="#7d786d"/>'
    for r in (-1, 1):
        s += linie(0, -h, r * a, 4, TINTE, 2.4, ' stroke-dasharray="5 1.6"') + recht(r * a - 4, 2, 8, 50, '#8d8778', GRAU, 1)
    s += linie(-a, 1, -a + 46, 1, GRAU, 1.1, STRICH) + bogen(-a, 1, 0, 55, 26, '55°') + linie(a, 1, a - 46, 1, GRAU, 1.1, STRICH) + bogen(a, 1, 125, 180, 26, '55°')
    s += haken(0, -h) + text(0, 32, 'Betonrohr') + text(-20, -h - 32, 'Kran', 'end')
    return svg(s, -130, -h - 102, 218, 90, 'Ein Betonrohr hängt am Ausleger eines Krans, waagrecht an zwei Ketten, die in einem Kranhaken zusammenkommen. Jede Kette bildet mit der Waagrechten 55 Grad.')


def f_kamera():
    q = 68
    x, L, y = 2.4 * q, 3.6 * q, 0.9 * q
    s = f'<path d="M-46 118 H34 Q50 119 58 132 H{L - 44} Q{L - 36} 119 {L - 20} 118 H{L + 46} V146 H-46 Z" fill="#e6dfce" stroke="{GRAU}" stroke-width="1.6"/>'
    s += f'<path d="M50 126 H{L - 38} L{L - 44} 132 H58 Z" fill="#bcd6e4" stroke="#6f9db5" stroke-width="1"/>' + text(L / 2, 143, 'Bach', gr=13)
    s += baum(-9, 119, 226, 18, 40) + baum(L + 9, 119, 226, 18, 40)
    s += f'<polyline points="0,0 {z(x)},{z(y)} {L},0" fill="none" stroke="{TINTE}" stroke-width="2"/>' + recht(-19, -3, 20, 6, TINTE, TINTE, 2) + recht(L - 1, -3, 20, 6, TINTE, TINTE, 2)
    s += linie(2, 0, L - 2, 0, GRAU, 1.1, STRICH) + linie(x, 0, x, y - 3, GRAU, 1.1, STRICH) + text(x - 7, 24, '0.90 m', 'end')
    s += mass(0, x, -34, '2.4 m') + mass(x, L, -34, '1.2 m')
    s += kreis(x, y, 3, TINTE) + linie(x, y, x, y + 10, TINTE, 1.8) + recht(x - 15, y + 10, 30, 20, '#4b463d', TINTE, 3) + recht(x + 15, y + 14, 9, 12, '#8d8778', TINTE, 1)
    return svg(s, -58, -124, L + 58, 150, 'Eine Kamera hängt an einem Seil zwischen zwei Bäumen über einem Bach. Sie ist 2.4 Meter vom linken und 1.2 Meter vom rechten Baum entfernt und hängt 0.90 Meter tiefer als die Befestigungen.')


def f_boxsack():
    L, v = 128, 25
    kx, ky = L * SIN(v), L * COS(v)
    s = recht(-58, -14, 286, 12, HOLZ, GRAU, 1) + recht(-50, -2, 9, 218, HOLZ, GRAU, 1) + boden(-70, 240, 216) + recht(211, -2, 9, 218, HOLZ, GRAU, 1) + kreis(0, 0, 3.5, TINTE)
    s += linie(0, 0, 0, 190, GRAU, 1.1, STRICH) + bogen(0, 0, 270, 270 + v, 84, '25°', 270 + 13, 8)
    s += linie(0, 0, kx, ky, TINTE, 2)
    s += f'<g transform="translate({z(kx)} {z(ky)})">' + recht(-14, 0, 28, 62, '#a9543f', TINTE, 6) + linie(-14, 12, 14, 12, '#7c3a2a', 1.4) + linie(-14, 50, 14, 50, '#7c3a2a', 1.4) + '</g>'
    s += kreis(kx, ky, 3.2, TINTE)
    # Das waagrechte Seil greift im selben Ring an
    s += linie(kx, ky, 152, ky, TINTE, 2) + mensch(174, 216, arme=(((0, -60), (-12, -60), (-22, -75.6)), ((0, -60), (-9, -66), (-17, -75.6))), s=1.33)
    return svg(s, -74, -20, 244, 230, 'Ein Sandsack hängt an einem Seil an einem Holzbalken. Eine Person zieht ihn mit einem waagrechten Seil zur Seite, bis das obere Seil 25 Grad schräg steht.')


def f_wandhalter():
    L, v = 172, 35
    h = L * TAN(v)
    s = wand(0, -40, h + 60) + recht(-2, -6, 8, 12, GRAU, GRAU, 1) + recht(-2, h - 6, 8, 12, GRAU, GRAU, 1)
    s += linie(3, 0, L, 0, '#b98f55', 7) + linie(3, h, L, 0, '#b98f55', 7) + linie(3, 0, L, 0, HOLZ, 4) + linie(3, h, L, 0, HOLZ, 4) + kreis(L, 0, 4.5, '#fff', TINTE, 2)
    s += bogen(L, 0, 180, 180 + v, 54, '35°')
    s += linie(L, 4, L, 60, TINTE, 2) + f'<path d="M{L - 7} 60 Q{L - 30} 70 {L - 26} 104 Q{L - 24} 118 {L} 118 Q{L + 24} 118 {L + 26} 104 Q{L + 30} 70 {L + 7} 60 Z" fill="#d9c49a" stroke="{TINTE}" stroke-width="1.6"/>' + text(L, 98, '120 kg')
    s += text(84, -12, 'Stab 1') + text(66, h - 14, 'Stab 2', 'start') + text(8, h + 50, 'Wand', 'start', GRAU)
    return svg(s, -16, -44, L + 34, h + 64, 'Ein Sack hängt an der Spitze eines Wandhalters. Stab 1 führt waagrecht zur Wand, Stab 2 von der Spitze schräg nach unten zur Wand. Der Winkel zwischen den Stäben ist 35 Grad.')


# ── Ausgangsfiguren C ─────────────────────────────────────────────────────────────────────────────
# Hebelarm erkennen: Drehpunkt (0, 0), Angriffspunkt und Kraftrichtung in Bildpunkten (y nach oben), dazu die Punkte der Wirkungslinie, zu denen die Strecken 1, 2, … führen
def lot(p, v):
    """Fusspunkt des Lots vom Ursprung auf die Gerade durch p mit der Richtung v."""
    q = -(p[0] * v[0] + p[1] * v[1]) / (v[0] ** 2 + v[1] ** 2)
    return p[0] + q * v[0], p[1] + q * v[1]


HEBELBILD = [((150, 0), (64 * COS(-48), 64 * SIN(-48)), 'a'), ((104, -72), (0, -66), 'b'), ((140, 0), (62, 0), 'c')]
STRECKEN = [[(150, 0), lot((150, 0), HEBELBILD[0][1]), (150 + HEBELBILD[0][1][0], HEBELBILD[0][1][1])],
            [(104, -72), (104, -138), (104, 0)], [(140, 0), (202, 0)]]


def strecke(bild):
    """Welche Strecke ist der Hebelarm? Die kürzeste Verbindung vom Drehpunkt zur Wirkungslinie; null, wenn die Kraft auf den Drehpunkt zeigt."""
    p, v, _ = HEBELBILD['abc'.index(bild)]
    kurz = math.hypot(*lot(p, v))
    if kurz < 1e-9:
        return 'Er ist null.'
    return next(f'Strecke {i + 1}' for i, q in enumerate(STRECKEN['abc'.index(bild)]) if abs(math.hypot(*q) - kurz) < 1e-6)


def f_hebelarm(nr, loesung=False):
    p, v, name = HEBELBILD[nr]
    s, vorne = '', ''
    n = math.hypot(*v)
    fuss = lot(p, v)
    enden = [p, (p[0] + v[0], p[1] + v[1])] + ([fuss] if nr < 2 else [])
    q = [((x - p[0]) * v[0] + (y - p[1]) * v[1]) / n for x, y in enden]
    a, e = min(q) - 14, max(q) + 14
    s += linie(p[0] + a * v[0] / n, -(p[1] + a * v[1] / n), p[0] + e * v[0] / n, -(p[1] + e * v[1] / n), GRAU, 1.2, STRICH)
    if nr == 0:                                                  # Schraubenschlüssel
        s = f'<path d="M-15 -11 L-2 -13 L10 -7 L22 -7 H144 a7 7 0 0 1 0 14 H22 L10 7 L-2 13 L-15 11 L-9 7 V-7 Z" fill="#cfd8e2" stroke="{GRAU}" stroke-width="1.4"/>' + s
        vorne += '<polygon points="' + ' '.join(f'{z(12 * COS(w_))},{z(12 * SIN(w_))}' for w_ in range(0, 360, 60)) + f'" fill="#5f6b77" stroke="{TINTE}" stroke-width="1.4" stroke-linejoin="round"/>'      # Schraube
    elif nr == 1:                                                # Kurbel mit Pedal
        w1 = math.degrees(math.atan2(-p[1], p[0]))
        L = math.hypot(*p)
        s = kreis(0, 0, 24, 'none', GRAU, 3) + f'<g transform="rotate({z(w1)})">' + recht(-8, -7, L + 14, 14, '#cfd8e2', GRAU, 7) + '</g>' + recht(p[0] - 17, -p[1] - 4, 34, 8, '#4b463d', TINTE, 2) + s
    else:                                                        # Türe von oben
        s = recht(0, -5, 146, 10, HOLZ, GRAU, 1) + recht(-34, -7, 28, 14, '#e4ddd0', GRAU, 0) + kreis(140, 0, 3.4, GRAU, GRAU) + s
    farben = [GRAU, GRAU, GRAU]
    for i, (x, y) in enumerate(STRECKEN[nr]):
        richtig = loesung and strecke(name) == f'Strecke {i + 1}'
        if loesung and not richtig:
            continue
        yy = {2: (-24, 24)[i] if i < 2 else 0}.get(nr, 0)
        if nr == 2:                                              # auf der Geraden: Masslinien darüber und darunter
            s += linie(0, yy - 6, 0, yy + 6, BERNSTEIN, 1.6) + linie(x, yy - 6, x, yy + 6, BERNSTEIN, 1.6) + linie(0, yy, x, yy, BERNSTEIN, 2.2)
            vorne += kreis(x / 2, yy, 9, '#fff', BERNSTEIN, 1.4) + text(x / 2, yy + 4.8, str(i + 1), farbe=BERNSTEIN, gr=13, mehr=' font-weight="700"')
        else:
            s += linie(0, 0, x, -y, BERNSTEIN, 2.2)
            f = {0: (0.62, 0.72, 0.68), 1: (0.6, 0.66, 0.58)}[nr][i]
            vorne += kreis(x * f, -y * f, 9, '#fff', BERNSTEIN, 1.4) + text(x * f, -y * f + 4.8, str(i + 1), farbe=BERNSTEIN, gr=13, mehr=' font-weight="700"')
    s += pfeil(p[0], -p[1], v[0], -v[1], ORANGE) + kreis(p[0], -p[1], 3, ORANGE, ORANGE) + vorne
    if loesung and nr < 2:
        r = math.degrees(math.atan2(-fuss[1], -fuss[0]))
        s += rechter_winkel(fuss[0], -fuss[1], r if nr == 1 else r - 90, 8, BERNSTEIN)
    s += drehpunkt(0, 0, 'D', *((-10, -18, 'end'), (-26, -14, 'end'), (-6, -14, 'middle'))[nr])
    x, y = p[0] + v[0], -(p[1] + v[1])
    s += zeichen(x + 9, y + (0 if nr < 2 else -8), 'F', '', 'start', ORANGE)
    titel = ('Schraubenschlüssel', 'Pedal', 'Türe von oben')[nr]
    grenzen = [(-26, -114, 234, 92), (-42, -52, 150, 158), (-40, -52, 236, 44)][nr]
    s += text(grenzen[0] + 2, grenzen[1] + 14, titel, 'start', mehr=' font-weight="600"')
    was = 'Der Hebelarm ist eingezeichnet.' if loesung else 'Zur Wahl stehende Strecken vom Drehpunkt D zur Wirkungslinie sind nummeriert.'
    return svg(s, *grenzen, f'{titel} mit Drehpunkt D und Kraft F. {was}', ' data-ohne-mass="1"')


# Vier Werkzeuge: Ort von Last und Hand auf dem Hebel, vom Drehpunkt aus in cm (Vorzeichen: Seite)
WERKZEUG = {'Zange': (-2, 12), 'Flaschenöffner': (2.5, 9), 'Ruder': (-160, 80), 'Locher': (3, 10), 'Unterarm': (32, 4)}


def hebelart(name):
    last, hand = WERKZEUG[name]
    return 'einseitig' if last * hand > 0 else 'zweiseitig'


def f_werkzeuge():
    def bild(s, titel, alt):
        return svg(s + text(-76, -62, titel, 'start', mehr=' font-weight="600"'), -80, -78, 88, 58, alt)
    marke = lambda x, y, t, dx=0, dy=17: kreis(x, y, 3.2, ORANGE, ORANGE) + text(x + dx, y + dy, t, gr=13)
    dreh = lambda x, y, dx=0, dy=-9: drehpunkt(x, y, 'D', dx, dy, 'middle')
    # Beisszange: zwei gekreuzte Arme
    s = f'<path d="M-34 -4 Q-30 -22 -10 -9 L76 24" fill="none" stroke="#7f8c99" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    s += f'<path d="M-34 4 Q-30 22 -10 9 L76 -24" fill="none" stroke="#5f6b77" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' + kreis(-37, 0, 4.5, '#c0763a', TINTE, 1)
    a = bild(s + kreis(3, 0, 8, '#aeb8c2', GRAU) + dreh(3, 0, 0, 27) + text(-40, 34, 'Draht', gr=13) + linie(-38, 6, -39, 21, GRAU, 1) + marke(66, -20, 'Hand', 0, -10) + marke(66, 20, 'Hand', 0, 22), 'Zange', 'Zange: Drehpunkt zwischen Draht und Griffen.')
    # Flaschenöffner auf dem Kronkorken
    s = f'<path d="M-34 58 V26 Q-34 14 -30 8 V-6 H-2 V8 Q2 14 2 26 V58 Z" fill="#9fb59a" stroke="{GRAU}" stroke-width="1.5"/>' + recht(-33, -14, 34, 9, '#c9a24a', TINTE, 2)
    s += f'<path d="M-24 -15 L70 -38" stroke="#7f8c99" stroke-width="7" stroke-linecap="round"/><path d="M4 -21 L4 -5 L-1 -4" fill="none" stroke="#7f8c99" stroke-width="5" stroke-linejoin="round"/>'
    b = bild(s + dreh(-20, -16, -14, -4) + marke(1, -5, 'Deckelrand', 46, 16) + marke(66, -37, 'Hand', 0, 20), 'Flaschenöffner', 'Flaschenöffner: Er stützt sich auf dem Deckel ab, hebt am Deckelrand und wird aussen von der Hand angehoben.')
    # Ruder von oben
    s = recht(-80, 14, 168, 44, '#dfeaf0', '#dfeaf0', 0) + f'<path d="M-6 58 Q10 26 88 20 V58 Z" fill="#e6d3ad" stroke="{GRAU}" stroke-width="1.6"/>'
    s = recht(-80, -52, 168, 110, '#dfeaf0', '#dfeaf0', 0) + f'<path d="M0 58 V-52 H88 V58 Z" fill="#ead9b8" stroke="{GRAU}" stroke-width="1.6"/>' + recht(0, -52, 7, 110, HOLZ, GRAU, 0, 1)
    s += linie(-62, 0, 46, 0, '#a97b42', 5) + f'<path d="M-76 -7 H-46 L-40 -2 V2 L-46 7 H-76 Z" fill="#c99a5b" stroke="{GRAU}" stroke-width="1.3"/>'
    c = bild(s + dreh(3, 0, -10, -10) + marke(42, 0, 'Hand', 0, 20) + marke(-60, 0, 'Wasser', 4, 25) + text(60, 48, 'Boot', gr=13), 'Ruder von oben', 'Ruder von oben: Drehpunkt am Bootsrand, die Hand innen, das Blatt aussen im Wasser.')
    # Locher von der Seite
    s = recht(-66, 38, 140, 9, '#5f6b77', TINTE, 2) + recht(-60, 6, 12, 32, '#7f8c99', TINTE, 1) + recht(-36, 26, 26, 12, '#7f8c99', TINTE, 1) + recht(-27, 6, 7, 22, '#cfd8e2', TINTE, 1)
    s += f'<path d="M-54 8 L-24 1 L70 -21" stroke="#c0503a" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>' + recht(-18, 32, 88, 3, '#fff', GRAU, 0, 1) + text(48, 27, 'Papier', gr=13)
    d = bild(s + dreh(-54, 8, -4, -10) + marke(-23, 2, 'Stempel', 0, -18) + marke(62, -19, 'Hand', 0, -10), 'Locher', 'Locher von der Seite: Drehpunkt hinten, davor der Stempel, ganz vorne drückt die Hand.')
    return [a, b, c, d]


def f_kurbeln():
    # Storenkurbel
    a = recht(-26, -28, 46, 50, '#d8d2c4', GRAU, 5) + ''.join(kreis(u, w_, 2.2, '#8d8778', GRAU, 1) for u in (-20, 14) for w_ in (-22, 16))      # Getriebe an der Wand
    a += kreis(0, 0, 9, '#aeb8c2', GRAU) + linie(0, 0, 82, 0, '#7f8c99', 8, ' stroke-linecap="round"') + kreis(82, 0, 8, '#4b463d', TINTE) + bogen(0, 0, 25, 70, 40) + spitze(40 * COS(70), -40 * SIN(70), math.radians(-160), 9, TINTE)
    a = svg(a + drehpunkt(0, 0, 'D', 0, -13, 'middle') + mass(0, 82, 28, '18 cm') + text(-22, -58, 'Kurbel', 'start', mehr=' font-weight="600"'), -30, -74, 100, 56, 'Handkurbel, 18 Zentimeter vom Drehpunkt D bis zum Griff.')
    # Inbusschlüssel im Lenkervorbau
    b = recht(-26, -20, 52, 40, '#cfd8e2', GRAU, 6) + kreis(0, 0, 12, '#7f8c99', TINTE) + '<polygon points="7,0 3.5,-6 -3.5,-6 -7,0 -3.5,6 3.5,6" fill="#4b463d"/>' + linie(0, 0, 92, 0, '#3f3a32', 7, ' stroke-linecap="round"') + kreis(80, 0, 3, ORANGE, ORANGE)
    b = svg(b + drehpunkt(0, 0, 'D', 0, -26, 'middle') + mass(0, 80, 40, '16 cm') + text(80, -10, 'Hand', gr=13) + text(-30, -58, 'Schraube am Lenker', 'start', mehr=' font-weight="600"'), -34, -74, 122, 68, 'Schlüssel an einer Schraube, die Hand greift 16 Zentimeter vom Drehpunkt D an.')
    # Lenkrad
    r = 46
    c = kreis(0, 0, r, 'none', '#4b463d', 9) + linie(-r, 0, r, 0, '#4b463d', 8) + linie(0, 0, 0, r, '#4b463d', 8) + kreis(0, 0, 13, '#7f8c99', TINTE) + ''.join(kreis(x, 0, 6, ORANGE, ORANGE) for x in (-r, r))
    c = svg(c + drehpunkt(0, 0, '') + text(-r - 14, 5, 'Hand', 'end', gr=13) + text(r + 14, 5, 'Hand', 'start', gr=13) + linie(-r, 8, -r, 62, FEIN, 1, ' stroke-dasharray="2 3"') + linie(0, 52, 0, 62, FEIN, 1, ' stroke-dasharray="2 3"') + mass(-r, 0, 66, '19 cm') + text(-92, -60, 'Lenkrad', 'start', mehr=' font-weight="600"'), -96, -76, 96, 92,
            'Lenkrad mit zwei Händen links und rechts, je 19 Zentimeter von der Drehachse.')
    return gleich([a, b, c])


def f_baum_ziehen():
    q = 27
    h, x = 5.0 * q, 5.0 * q * TAN(55)
    s = boden(-50, x + 44) + baum(0, 0, 7.6 * q, 16, 34) + linie(3, -h, x - 13, -14, TINTE, 2) + winde(x, -14)
    s += recht(-9, -h - 3, 18, 6, TINTE, TINTE, 2) + bogen(0, -h, 270, 325, 40, '55°', 296)
    s += linie(-11, -h, -40, -h, FEIN, 1.2, ' stroke-dasharray="3 3"') + mass_senkrecht(-32, -h, 0, '5.0 m') + text(x, -46, 'Winde') + drehpunkt(0, -1, 'D', 16, -8, 'start')
    return svg(s, -84, -7.6 * q - 14, x + 48, 14, 'Ein Baum wird mit einem Seil umgezogen. Das Seil ist in 5.0 Metern Höhe befestigt und bildet mit dem Stamm 55 Grad. Es führt zu einer Winde am Boden.')


WP = 74                                                          # Bildpunkte je Meter der Wippe


def f_wippe(tief=0):
    q = WP
    s = boden(-160, 214, 58) + f'<polygon points="0,6 -20,58 20,58" fill="#c99a5b" stroke="{GRAU}" stroke-width="1.6" stroke-linejoin="round"/>' + recht(-1.95 * q, -6, 3.9 * q, 12, HOLZ, GRAU, 3)
    s += sitzend(-1.6 * q, -6, 0.86, 1) + sitzend(-0.9 * q, -6, 0.78, 1) + kreis(0, 0, 4, TINTE) + mensch(1.95 * q + 28, 58, arme=(((0, -60), (11, -56), (22, -61)), ((0, -60), (13, -60), (25, -61))), s=1.15, r=-1)
    s += text(-1.6 * q, -58, 'Lea') + text(-0.9 * q, -54, 'Noah') + text(1.95 * q + 28, -46, 'Tante')
    s += linie(-1.6 * q, 10, -1.6 * q, 98, FEIN, 1, ' stroke-dasharray="2 3"') + linie(-0.9 * q, 10, -0.9 * q, 70, FEIN, 1, ' stroke-dasharray="2 3"') + linie(0, 58, 0, 98, FEIN, 1, ' stroke-dasharray="2 3"')
    s += mass(-0.9 * q, 0, 78, '0.90 m') + mass(-1.6 * q, 0, 112, '1.60 m')
    return svg(s, -164, -88, 218, 138, 'Auf der linken Seite einer Wippe sitzen Lea, 1.60 Meter von der Achse, und Noah, 0.90 Meter von der Achse. Ihre Tante steht am rechten Ende und hält den Balken waagrecht.')


def f_barriere():
    q = 68
    x0, x1 = -0.6 * q, 3.6 * q
    s = boden(-60, x1 + 34, 74) + recht(-9, -2, 18, 76, '#8d8778', GRAU, 2) + recht(x1 - 16, 9, 10, 65, '#8d8778', GRAU, 1) + recht(x1 - 22, 5, 22, 5, GRAU, GRAU, 1)
    s += recht(x0, -5, x1 - x0, 10, '#fff', GRAU, 2)
    x = 14
    while x < x1 - 20:
        s += recht(x, -5, 18, 10, '#c0392b', GRAU, 0, 0.8)
        x += 36
    s += recht(-0.4 * q - 11, -14, 22, 28, '#7f8c99', TINTE, 2) + drehpunkt(0, 0, 'D', 14, -12, 'start') + text(-0.4 * q, -46, 'Gegengewicht') + linie(-0.4 * q, -41, -0.4 * q, -17, GRAU, 1)
    for u, y in ((x0, 108), (0, 108), (x1, 108)):
        s += linie(u, 8 if u else 76, u, y, FEIN, 1, ' stroke-dasharray="2 3"')
    s += linie(-0.4 * q, 16, -0.4 * q, 142, FEIN, 1, ' stroke-dasharray="2 3"') + linie(0, 108, 0, 142, FEIN, 1, ' stroke-dasharray="2 3"')
    s += mass(0, x1, 104, '3.60 m') + mass(x0, 0, 104, '') + mass(-0.4 * q, 0, 142, '') + text(x0 - 6, 109, '0.60 m', 'end') + text(-0.4 * q - 6, 147, '0.40 m', 'end')
    return svg(s, -94, -62, x1 + 38, 156, 'Eine Barriere liegt waagrecht. Der Drehpunkt D ist 0.60 Meter vom linken und 3.60 Meter vom rechten Ende entfernt. Links sitzt 0.40 Meter vom Drehpunkt ein Gegengewicht, rechts liegt der Arm auf einem Pfosten.')


def f_klappbruecke():
    q = 80
    L, xr, r = 3.0 * q, 2.0 * q, 15
    decke, yo = -196, -150
    s = recht(-12, decke, 352, 12, HOLZ, GRAU, 1) + wand(0, decke + 12, 62) + wand(328, decke + 12, 62, False) + boden(0, 328, 62)
    s += recht(0, -5, L, 10, HOLZ, GRAU, 1) + drehpunkt(0, 0, 'D', 14, 22, 'start')
    s += recht(L - 40, -45, 40, 40, '#d6c08f', GRAU, 2) + linie(L - 40, -45, L, -5, '#b98f55', 1) + linie(L, -45, L - 40, -5, '#b98f55', 1)
    # lose Rolle auf der Brücke, feste Rolle an der Decke
    s += linie(xr, -8, xr, -34, GRAU, 5) + recht(xr - 10, -9, 20, 5, GRAU, GRAU, 1)
    s += linie(xr - r, -34, xr - r, decke + 12, TINTE, 2) + kreis(xr - r, decke + 14, 3, TINTE) + linie(xr + 2 * r, decke + 12, xr + 2 * r, yo, GRAU, 5) + linie(xr + r, -34, xr + r, yo, TINTE, 2)
    s += f'<path d="M{xr - r} -34 A{r} {r} 0 0 0 {xr + r} -34" fill="none" stroke="{TINTE}" stroke-width="2"/>' + rolle(xr, -34, r - 1) + rolle(xr + 2 * r, yo, r - 1) + f'<path d="M{xr + r} {yo} A{r} {r} 0 0 1 {xr + 3 * r} {yo}" fill="none" stroke="{TINTE}" stroke-width="2"/>'
    ex, ey = 280, -44
    s += linie(xr + 3 * r - 2, yo + 5, ex, ey, TINTE, 2) + mensch(298, 62, arme=(((0, -60), (-11, -60), (-13, -78.5)), ((0, -60), (-8, -66), (-13, -78.5))), s=1.35)
    s += text(xr - 22, -56, 'lose Rolle', 'end') + linie(xr - 20, -53, xr - 11, -44, GRAU, 1)
    for u in (0, xr, L - 20):
        s += linie(u, 8, u, {0: 118, xr: 78}.get(u, 112), FEIN, 1, ' stroke-dasharray="2 3"')
    s += mass(0, xr, 88, '2.0 m') + mass(0, L - 20, 122, '2.75 m')
    return svg(s, -16, decke - 4, 344, 148, 'Eine Klappbrücke ist links bei D drehbar an der Wand befestigt. Am rechten Ende steht eine Kiste. 2.0 Meter von D sitzt eine lose Rolle auf der Brücke. Das Seil führt von der Decke um die lose Rolle nach oben über eine feste Rolle zu einer Person.')


def f_pedalhebel():
    """Winkelhebel: waagrechter Arm mit Pedal, senkrechter Arm mit Zugstange nach links in eine Klemme am Tisch."""
    q = 640
    a, b = 0.24 * q, 0.08 * q
    s = boden(-109, 206, 60) + wand(-109, -b - 44, 60)
    s += recht(-12, 4, 24, 56, '#d8d2c4', GRAU, 2) + recht(-109, -b - 13, 34, 26, '#d9a441', TINTE, 3) + linie(-75, -b, 0, -b, '#5f6b77', 5)
    s += f'<path d="M0 {-b} V0 H{a}" fill="none" stroke="#7f8c99" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>' + recht(a - 17, -11, 34, 7, '#4b463d', TINTE, 2)
    s += kreis(0, -b, 4, '#fff', TINTE, 2) + drehpunkt(0, 0, 'D', 18, 21, 'start') + text(-103, 1, 'Klemme', 'start') + text(-38, -b - 9, 'Zugstange', gr=13) + text(a, -18, 'Pedal')
    s += linie(0, 62, 0, 78, FEIN, 1, ' stroke-dasharray="2 3"') + linie(a, 0, a, 78, FEIN, 1, ' stroke-dasharray="2 3"') + mass(0, a, 84, '24 cm')
    s += linie(5, -b, 44, -b, FEIN, 1, ' stroke-dasharray="2 3"') + linie(36, -b + 2, 36, -8, TINTE, 1.2) + spitze(36, -b + 1, -math.pi / 2, 8, TINTE) + spitze(36, -6, math.pi / 2, 8, TINTE) + text(44, -b / 2 + 2, '8.0 cm', 'start')
    return svg(s, -126, -b - 48, 210, 112, 'Winkelhebel mit Drehpunkt D. Ein Arm ist 24 Zentimeter lang und trägt das Pedal, der andere steht senkrecht dazu, ist 8.0 Zentimeter lang und zieht über eine Zugstange an einer Klemme.')


def f_luke():
    L, v = 132, 35
    kx, ky = L * COS(v), -L * SIN(v)
    s = recht(-74, 0, 70, 14, HOLZ, GRAU, 0) + recht(L + 2, 0, 66, 14, HOLZ, GRAU, 0) + recht(-14, 14, 10, 92, '#e4ddd0', GRAU, 0) + recht(L + 2, 14, 10, 92, '#e4ddd0', GRAU, 0) + boden(-74, L + 68, 106)
    s += linie(L - 52, 104, L, 2, '#a97b42', 5) + ''.join(linie(L - 52 + 52 * i / 6 - 7, 104 - 17 * i, L - 52 + 52 * i / 6 + 7, 104 - 17 * i, '#a97b42', 3) for i in range(1, 6)) + text(L - 62, 74, 'Leiter', 'end')
    s += gedreht(0, 0, v, recht(0, -9, L, 9, HOLZ, TINTE, 1)) + linie(0, 0, 70, 0, GRAU, 1.1, STRICH) + bogen(0, 0, 0, v, 48, 'β')
    s += drehpunkt(0, 0, 'D', -8, -9) + text(-20, 32, 'Boden', 'end') + text(42, -46, 'Luke', 'end')
    s += mensch(L + 16, 0, arme=(((0, -60), (-13, -50), ((kx - L - 15) / 1.6, (ky + 3) / 1.6)), ((0, -60), (-14, -60), ((kx - L - 15) / 1.6, (ky + 3) / 1.6))), s=1.6)
    return svg(s, -78, -142, L + 72, 120, 'Eine Bodenluke ist links bei D drehbar befestigt und unter dem Winkel Beta geöffnet. Eine Person hält sie an der äusseren Kante.')


# ── Ausgangsfiguren D ─────────────────────────────────────────────────────────────────────────────
def f_bahre():
    q = 100
    xb, xp = 2.2 * q, 0.9 * q
    s = boden(-44, xb + 46) + linie(-10, -44, xb + 10, -44, GRAU, 5, ' stroke-linecap="round"') + recht(18, -50, xb - 36, 6, '#d9a441', GRAU, 2)
    s += kreis(36, -60, 9, '#8d8069', '#8d8069') + recht(47, -66, 64, 15, '#c4b79c', GRAU, 7) + linie(108, -57, 186, -55, '#8d8069', 10, ' stroke-linecap="round"') + linie(188, -55, 190, -64, '#8d8069', 6, ' stroke-linecap="round"')
    halt = (((0, -60), (5, -46), (1, -33)),)
    s += mensch(0, 0, arme=halt, s=1.35) + mensch(xb, 0, arme=halt, s=1.35) + schwerpunkt(xp, -58, 'S', 0, -12, 'middle')
    s += text(1, -118, 'A') + text(xb + 1, -118, 'B')
    for u in (0, xp, xb):
        s += linie(u, -48 if u == xp else 2, u, 30, FEIN, 1, ' stroke-dasharray="2 3"')
    s += mass(0, xp, 26, '0.90 m') + linie(0, 30, 0, 66, FEIN, 1, ' stroke-dasharray="2 3"') + linie(xb, 30, xb, 66, FEIN, 1, ' stroke-dasharray="2 3"') + mass(0, xb, 60, '2.20 m')
    return svg(s, -48, -134, xb + 50, 86, 'Zwei Personen A und B tragen eine Bahre. Der Schwerpunkt S des Patienten ist 0.90 Meter von A entfernt, die Personen sind 2.20 Meter voneinander entfernt.')


def f_buehne():
    q = 80
    L, xj, xb, y = 3.0 * q, 1.8 * q, 2.4 * q, -68
    s = boden(5, L + 52) + f'<path d="M-48 {y} H5 V0 H-48 Z" fill="#d6d3cb" stroke="{GRAU}" stroke-width="1.6" stroke-linejoin="round"/>' + text(-4, -10, 'Rampe', 'end', gr=13)
    s += mensch(xj, 0, arme=(((0, -60), (10, -49), (7, -38)), ((0, -60), (-10, -49), (-7, -38))), s=1.7)
    s += recht(0, y - 9, L, 9, HOLZ, TINTE, 1) + linie(0, y - 4.5, L, y - 4.5, '#c4a36c', 1)
    s += recht(xb - 16, y - 59, 32, 50, '#4b463d', TINTE, 3) + kreis(xb, y - 26, 10, '#8d8778', TINTE, 1.2) + kreis(xb, y - 26, 4, '#4b463d', TINTE, 1) + kreis(xb, y - 47, 5, '#8d8778', TINTE, 1.2)
    s += linie(xb - 26, y - 9, xb - 16, y - 40, '#d9a441', 2.4) + linie(xb - 16, y - 40, xb + 16, y - 40, '#d9a441', 2.4) + linie(xb + 16, y - 40, xb + 26, y - 9, '#d9a441', 2.4)
    s += ''.join(kreis(xj + u, y + 4, 4.4, GRAU, GRAU) for u in (-11, 11)) + mensch(L + 18, 0, arme=(((0, -60), (8, -49), (14, -38.5)), ((0, -60), (4, -47), (12, -38.5))), s=1.7, r=-1)
    s += text(-10, y - 6, 'A', 'end') + text(xj, -146, 'Jan') + text(L + 18, -146, 'Nina') + linie(0, y + 2, 0, 0, FEIN, 1, ' stroke-dasharray="2 3"')
    for u, t_ in ((0, 98), (xj, 28), (xb, 62), (L, 98)):
        s += linie(u, {xb: y + 2, L: y + 2}.get(u, 2), u, t_, FEIN, 1, ' stroke-dasharray="2 3"')
    s += mass(0, xj, 28, '1.8 m') + mass(0, xb, 62, '2.4 m') + mass(0, L, 96, '3.0 m')
    return svg(s, -52, -162, L + 56, 122, 'Ein Bühnenelement liegt links bei A auf einer Laderampe. Darauf steht eine Lautsprecherbox, 2.4 Meter von A entfernt. Jan fasst 1.8 Meter von A entfernt darunter, Nina am rechten Ende, 3.0 Meter von A.')


def f_festtisch():
    q = 118
    L, a, b, x = 2.2 * q, 0.4 * q, 1.8 * q, 2.05 * q
    s = boden(-34, L + 44) + recht(0, -88, L, 9, HOLZ, TINTE, 1)
    for u in (a, b):
        s += recht(u - 12, -79, 24, 5, GRAU, GRAU, 1) + linie(u - 3, -76, u - 17, 0, GRAU, 4) + linie(u + 3, -76, u + 17, 0, GRAU, 4) + linie(u - 11, -34, u + 11, -34, GRAU, 2.4)
    s += recht(x - 17, -122, 34, 34, '#c0763a', TINTE, 2) + linie(x - 17, -111, x + 17, -111, '#8a4a0e', 1.2) + linie(x - 17, -99, x + 17, -99, '#8a4a0e', 1.2)
    s += text(a - 26, -58, 'A') + text(b - 26, -58, 'B') + text(x - 24, -106, 'Harass', 'end')
    for u in (a, b, x):
        s += linie(u, 2, u, 30, FEIN, 1, ' stroke-dasharray="2 3"')
    s += linie(x, -78, x, 0, FEIN, 1, ' stroke-dasharray="2 3"') + mass(a, b, 26, '1.40 m') + mass(b, x, 26, '') + text(x + 5, 45, '0.25 m')
    s += linie(0, -92, 0, -146, FEIN, 1, ' stroke-dasharray="2 3"') + linie(L, -92, L, -146, FEIN, 1, ' stroke-dasharray="2 3"') + mass(0, L, -154, '2.20 m')
    return svg(s, -38, -166, L + 48, 54, 'Eine Tischplatte von 2.20 Metern Länge liegt auf zwei Böcken A und B im Abstand von 1.40 Metern, gleich weit von den Enden entfernt. Auf dem Ende steht ein Harass, sein Schwerpunkt ist 0.25 Meter ausserhalb von B.')


KT = 250                                                         # Bildpunkte je Meter am Klapptisch


def f_klapptisch():
    q = KT
    L, xk = 0.8 * q, 0.7 * q
    h = xk * TAN(40)
    s = wand(0, -h - 26, 92) + recht(0, 0, L, 10, HOLZ, TINTE, 1) + linie(xk, 0, 1, -h, TINTE, 2.2, ' stroke-dasharray="4 1.6"') + kreis(xk, 0, 3.4, TINTE) + kreis(1, -h, 3.6, GRAU, TINTE)
    s += bogen(xk, 0, 140, 180, 40, '40°') + drehpunkt(0, 5, 'A', 13, 25, 'start')
    s += linie(xk, 12, xk, 46, FEIN, 1, ' stroke-dasharray="2 3"') + linie(L, 12, L, 80, FEIN, 1, ' stroke-dasharray="2 3"')
    s += mass(0, xk, 44, '0.70 m') + mass(0, L, 78, '0.80 m') + text(xk * 0.52 + 14, -h * 0.55, 'Kette', 'start')
    return svg(s, -16, -h - 30, L + 14, 104, 'Ein Klapptisch ist links bei A drehbar an der Wand befestigt. Eine Kette hält ihn 0.70 Meter von der Wand entfernt unter 40 Grad. Der Tisch ist 0.80 Meter tief.')


def f_regal():
    q = 225
    a, b, L, x = 0.2 * q, 1.0 * q, 1.2 * q, 0.2 * q + 0.34 * q
    s = recht(-22, -104, L + 44, 170, '#f3efe6', FEIN, 2, 1)
    for u in (a, b):                                             # Träger von vorne, an der Wand verschraubt
        s += recht(u - 6, 10, 12, 44, '#8d8778', TINTE, 2) + kreis(u, 24, 1.8, TINTE) + kreis(u, 44, 1.8, TINTE)
    s += recht(0, 0, L, 10, HOLZ, TINTE, 1)
    s += recht(x - 45, -48, 90, 46, '#cfe3ee', '#cfe3ee', 0) + linie(x - 45, -48, x + 45, -48, '#6f9db5', 1.6) + recht(x - 45, -58, 90, 58, 'none', TINTE, 2, 2) + recht(x - 44, -7, 88, 6, '#d6c08f', '#d6c08f', 0)
    s += f'<path d="M{x - 32} -7 Q{x - 38} -20 {x - 31} -34 M{x - 26} -7 Q{x - 20} -18 {x - 26} -28" fill="none" stroke="#5f8a4c" stroke-width="3" stroke-linecap="round"/>'
    s += f'<path d="M{x + 12} -34 Q{x + 22} -42 {x + 31} -34 Q{x + 22} -26 {x + 12} -34 L{x + 5} -39 V-29 Z" fill="#d9822b" stroke="{TINTE}" stroke-width="1"/>'
    s += schwerpunkt(x, -24, '') + text(x, -68, 'Aquarium') + text(a - 13, 40, 'A', 'end') + text(b + 13, 40, 'B', 'start')
    for u, y0, y1 in ((a, 56, 128), (x, 12, 94), (b, 56, 128), (0, 12, 162), (L, 12, 162)):
        s += linie(u, y0, u, y1, FEIN, 1, ' stroke-dasharray="2 3"')
    s += linie(x, -17, x, 0, FEIN, 1, ' stroke-dasharray="2 3"') + mass(a, x, 92, '') + text((a + x) / 2, 110, 'x', mehr=' font-style="italic"') + mass(a, b, 126, '0.80 m') + mass(0, L, 160, '1.20 m')
    return svg(s, -26, -108, L + 26, 186, 'Ein 1.20 Meter langes Regalbrett liegt auf zwei Trägern A und B im Abstand von 0.80 Metern und steht auf beiden Seiten gleich weit vor. Darauf steht ein Aquarium, sein Schwerpunkt hat den Abstand x von A.')


# ── Ausgangsfiguren E ─────────────────────────────────────────────────────────────────────────────
# Vier Körper: Neigung der Unterlage in Grad, Standfläche von x1 bis x2 und Schwerpunkt (xs, ys) in Bildpunkten, längs und senkrecht zur Unterlage
KOERPER = {'A': (20, (-32, 32), (0, 42)), 'B': (20, (-14, 14), (0, 64)), 'C': (0, (-26, 26), (17, 52)), 'D': (0, (-15, 15), (24, 74))}


def standfest(name):
    """Trifft die Wirkungslinie von F_G die Standfläche? Schwerpunkt senkrecht auf die geneigte Unterlage hinunter verfolgt."""
    v, (x1, x2), (xs, ys) = KOERPER[name]
    ort = xs - ys * TAN(v)                                       # die Ebene steigt nach rechts an, hangabwärts ist links
    return 'bleibt stehen' if x1 < ort < x2 else 'kippt'


def f_koerper(name, loesung=False):
    v, (x1, x2), (xs, ys) = KOERPER[name]
    if v:
        s = '<polygon points="{},{} {},{} {},{}" fill="#e6dfce" stroke="{}" stroke-width="1.6" stroke-linejoin="round"/>'.format(z(-72 * COS(v)), z(72 * SIN(v)), z(72 * COS(v)), z(-72 * SIN(v)), z(72 * COS(v)), z(72 * SIN(v)), GRAU)
        s += bogen(-72 * COS(v), 72 * SIN(v), 0, v, 38) + text(-72 * COS(v) + 38, 72 * SIN(v) + 17, f'{v}°')
        s += gedreht(0, 0, v, recht(x1, -2 * ys, x2 - x1, 2 * ys, HOLZ, TINTE, 1) + recht(x1 - 4, -5, 4, 5, GRAU, GRAU, 0))
    else:
        s = boden(-66, 74)
        if name == 'C':
            s += f'<polygon points="{x1},0 {x2},0 {x2 + 34},{-2 * ys} {x1 + 34},{-2 * ys}" fill="{HOLZ}" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
        else:
            s += recht(x1, -8, x2 - x1, 8, GRAU, TINTE, 1) + linie(0, -8, 0, -104, GRAU, 6) + linie(-1, -101, 54, -101, GRAU, 6) + f'<path d="M36 -98 H72 L82 -72 H26 Z" fill="#c0763a" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    px, py = xs * COS(v) - ys * SIN(v), -(xs * SIN(v) + ys * COS(v))
    if loesung:
        ende = (px * TAN(v) * -1 if v else 0) + (8 if v else 14)
        s += linie(px, py, px, ende, ROT, 2, STRICH)
        for e in (x1, x2):
            s += kreis(e * COS(v), -e * SIN(v), 3.4, ROT if name in 'BD' else '#2e7d32', 'none')
    s += schwerpunkt(px, py, 'S', *{'B': (25, 5, 'start'), 'D': (8, 17)}.get(name, (9, -5)))
    return svg(s + text(-70, -138, f'Körper {name}', 'start', mehr=' font-weight="600"'), -76, -154, 88, 46, f'Körper {name} mit Schwerpunkt S, ' + (f'auf einer Rampe mit {v} Grad.' if v else 'auf ebenem Boden.'), ' data-ohne-mass="1"')


AU = 104                                                         # Bildpunkte je Meter am Automaten


def automat(q=AU):
    B, H = 0.85 * q, 1.8 * q
    return (recht(-B, -H, B, H, '#c0503a', TINTE, 4) + recht(-B + 9, -H + 12, B * 0.56, H * 0.62, '#f3efe6', GRAU, 2) + ''.join(linie(-B + 9, -H + 12 + H * 0.155 * i, -B + 9 + B * 0.56, -H + 12 + H * 0.155 * i, GRAU, 1) for i in (1, 2, 3))
            + recht(-21, -H + 20, 12, 26, '#cfd8e2', GRAU, 1) + recht(-B + 9, -36, B * 0.56, 18, '#4b463d', TINTE, 2))


def f_automat():
    q = AU
    B, xs, ys, h = 0.85 * q, 0.45 * q, 0.8 * q, 1.5 * q
    s = boden(-B - 102, 110) + automat() + recht(0, -7, 13, 7, GRAU, TINTE, 1) + recht(-B - 6, -h - 10, 6, 20, '#4b463d', TINTE, 1)
    s += mensch(-B - 64, 0, arme=(((8, -72), (20, -92), (44, -h / 1.3)), ((8, -72), (26, -84), (44, -h / 1.3 + 5))), beine=(((-4, -42), (8, -22), (4, 0), (11, 0)), ((-4, -42), (-16, -22), (-27, 0), (-20, 0))), rumpf=((-4, -42), (8, -72)), kopf=(13, -87), s=1.3)
    s += schwerpunkt(-xs, -ys, 'S', -9, -7, 'end') + drehpunkt(0, 0, '')
    s += linie(-xs, -ys + 8, -xs, 28, FEIN, 1, ' stroke-dasharray="2 3"') + linie(-B, 4, -B, 62, FEIN, 1, ' stroke-dasharray="2 3"') + linie(0, 8, 0, 62, FEIN, 1, ' stroke-dasharray="2 3"')
    s += mass(-xs, 0, 26, '0.45 m') + mass(-B, 0, 60, '0.85 m') + text(10, -13, 'K', 'start', mehr=' font-weight="600"')
    s += linie(2, -h, 98, -h, FEIN, 1, ' stroke-dasharray="3 3"') + linie(-xs + 8, -ys, 46, -ys, FEIN, 1, ' stroke-dasharray="3 3"')
    for x, y, name, ty in ((34, ys, '0.80 m', -34), (92, h, '1.50 m', -h + 46)):
        s += linie(x, -y + 4, x, -4, TINTE, 1.2) + spitze(x, -y, -math.pi / 2, 8, TINTE) + spitze(x, 0, math.pi / 2, 8, TINTE) + text(x + 6, ty, name, 'start')
    s += text(-B - 14, -h - 18, 'Griff', 'end') + linie(-B - 12, -h - 18, -B - 5, -h - 11, GRAU, 1)
    return svg(s, -B - 106, -1.8 * q - 12, 146, 86, 'Eine Person stösst einen Getränkeautomaten an einem Griff in 1.50 Metern Höhe nach rechts. Er soll um die Kante K kippen. Der Schwerpunkt S liegt 0.45 Meter links von K und 0.80 Meter über dem Boden, der Automat ist 0.85 Meter breit.')


HA = 290                                                         # Bildpunkte je Meter am Hammer


def hammer(q=HA):
    return recht(0, -6, 0.8 * q, 12, HOLZ, TINTE, 4) + recht(0.8 * q, -27, 0.08 * q, 54, '#7f8c99', TINTE, 3)


def f_hammer():
    q = HA
    s = hammer() + text(0.36 * q, -14, 'Stiel') + text(0.78 * q, -20, 'Kopf', 'end') + kreis(0.84 * q, 0, 2.6, TINTE)
    for u in (0, 0.8 * q):
        s += linie(u, 9, u, 42, FEIN, 1, ' stroke-dasharray="2 3"')
    s += linie(0, 42, 0, 78, FEIN, 1, ' stroke-dasharray="2 3"') + linie(0.84 * q, 2, 0.84 * q, 78, FEIN, 1, ' stroke-dasharray="2 3"') + mass(0, 0.8 * q, 38, '80 cm') + mass(0, 0.84 * q, 74, '84 cm')
    return svg(s, -10, -40, 0.88 * q + 24, 98, 'Ein Vorschlaghammer liegt waagrecht. Der Stiel ist 80 Zentimeter lang, der Schwerpunkt des Kopfs ist 84 Zentimeter vom Stielende entfernt.')


def rasentraktor():
    """Von hinten gesehen, 128 Bildpunkte je Meter; Spur 0.96 m."""
    q = 128
    b = 0.48 * q
    s = recht(-b, -46, 22, 46, '#4b463d', TINTE, 5) + recht(b - 22, -46, 22, 46, '#4b463d', TINTE, 5) + recht(-b + 22, -30, 2 * b - 44, 8, GRAU, GRAU, 1)
    s += recht(-38, -74, 76, 46, '#5f8a4c', TINTE, 6) + recht(-27, -102, 54, 30, '#4b463d', TINTE, 6)
    return s


def f_hangfahrt():
    q, v = 128, 18
    b = 0.48 * q
    P = lambda x: (x * COS(v), -x * SIN(v))
    l, r = P(-128), P(118)
    s = f'<polygon points="{z(l[0])},{z(l[1])} {z(r[0])},{z(r[1])} {z(r[0])},{z(l[1] + 30)} {z(l[0])},{z(l[1] + 30)}" fill="#dfe6cf" stroke="{GRAU}" stroke-width="1.6" stroke-linejoin="round"/>' + linie(l[0], l[1], l[0] + 62, l[1], GRAU, 1.2, STRICH) + bogen(l[0], l[1], 0, v, 40, 'α')
    trak = rasentraktor() + schwerpunkt(0, -0.52 * q, 'S', 0, 0, 'middle').replace('>S<', '><')
    trak += linie(-b, 6, -b, 30, FEIN, 1) + linie(b, 6, b, 30, FEIN, 1) + mass(-b, b, 24, '0.96 m')
    trak += linie(0, -0.52 * q, b + 30, -0.52 * q, FEIN, 1, ' stroke-dasharray="3 3"') + linie(b + 22, -0.52 * q + 3, b + 22, -3, TINTE, 1.2) + spitze(b + 22, -0.52 * q, -math.pi / 2, 8, TINTE) + spitze(b + 22, 0, math.pi / 2, 8, TINTE) + text(b + 29, -0.26 * q + 5, '0.52 m', 'start')
    s += gedreht(0, 0, v, trak)
    x, y = -0.52 * q * SIN(v), -0.52 * q * COS(v)
    s += text(x - 12, y - 4, 'S', 'end', farbe='#fff', mehr=' font-weight="600"')
    return svg(s, l[0] - 6, -128, r[0] + 30, l[1] + 36, 'Ein Rasentraktor steht quer zu einem Hang mit dem Winkel Alpha, von hinten gesehen. Die Spurweite ist 0.96 Meter, der Schwerpunkt S liegt 0.52 Meter über der Standfläche.')


def f_kletterhalle():
    """Umlenkung oben an der Wand, links der Kletterer, rechts am Boden die sichernde Person."""
    s = boden(-84, 138) + recht(-96, -262, 246, 12, HOLZ, GRAU, 1) + wand(-84, -250, 0) + wand(138, -250, 0, False)
    for x, y in ((-84, -34), (-84, -74), (-84, -112), (-84, -150), (-84, -190), (-84, -222)):
        s += recht(x, y, 9, 7, ('#c0503a', '#5f8a4c', '#d9a441')[(y // 2) % 3], TINTE, 3, 1)
    s += linie(0, -250, 0, -226, GRAU, 5) + rolle(0, -222, 12) + f'<path d="M-12 -222 A12 12 0 0 1 12 -222" fill="none" stroke="{TINTE}" stroke-width="2"/>'
    s += linie(12, -222, 12, -58, TINTE, 2)
    s += mensch(-20, -72, arme=(((0, -60), (-14, -66), (-26, -77)), ((0, -60), (8, -72), (6, -88))), beine=(((0, -36), (-18, -38), (-24, -20), (-29, -20)), ((0, -36), (-14, -26), (-22, -8), (-27, -8))), s=1.0)
    s += linie(-26, -110, -14, -110, '#c0503a', 5) + linie(-22, -108, -33, -106, '#c0503a', 3.4) + linie(-15, -110, -12, -112, '#c0503a', 3) + linie(-12, -222, -12, -112, TINTE, 2) + kreis(-12, -112, 2.8, '#d9a441', TINTE, 1.2)      # Klettergurt mit Karabiner
    s += mensch(26, 0, arme=(((0, -60), (-9, -48), (-13, -55)), ((0, -60), (-5, -66), (-12, -76))), s=1.12)
    s += text(24, -218, 'Umlenkung', 'start') + text(48, -64, 'sichernde', 'start') + text(48, -47, 'Person', 'start')
    return svg(s, -100, -266, 154, 14, 'Kletterhalle: Das Seil führt von der kletternden Person nach oben über eine Umlenkrolle und senkrecht hinunter zur sichernden Person am Boden.')


def f_steg():
    q = 88
    L = 3.0 * q
    s = f'<path d="M-34 0 H24 L46 46 H{L - 46:.0f} L{L - 24:.0f} 0 H{L + 34:.0f} V62 H-34 Z" fill="#e6dfce" stroke="{GRAU}" stroke-width="1.6" stroke-linejoin="round"/>'
    s += recht(-8, -16, 16, 16, '#bdb9af', TINTE, 1) + recht(L - 8, -16, 16, 16, '#bdb9af', TINTE, 1) + recht(-12, -25, L + 24, 9, HOLZ, TINTE, 1)
    s += mensch(L / 2, -25, s=1.35, arme=(((0, -60), (8, -47), (12, -36)), ((0, -60), (-8, -47), (-7, -35)))) + text(-20, -6, 'A', 'end') + text(L + 20, -6, 'B', 'start') + text(L / 2, 30, 'Graben')
    s += pfeil(L / 2 + 34, -60, 42, 0, GRAU, 1.6)
    return svg(s, -40, -146, L + 40, 66, 'Ein Steg liegt über einem Graben auf zwei Sockeln A und B. Eine Person steht in der Mitte.')


# ── Ausgangsfiguren Anwendung und Zusatz ──────────────────────────────────────────────────────────
def f_traktor(kraefte=False):
    q = 68
    a, x = 2.4 * q, -1.5 * q
    s = boden(x - 52, a + 56) + recht(0.2 * q, -62, a + 18 - 0.2 * q, 32, '#5f8a4c', TINTE, 6) + f'<path d="M-24 -58 L-14 -118 H46 L56 -58 Z" fill="#cfe0ea" stroke="{TINTE}" stroke-width="1.8" stroke-linejoin="round"/>' + recht(-20, -124, 72, 8, '#5f8a4c', TINTE, 3)
    s += recht(-34, -62, 96, 24, '#5f8a4c', TINTE, 5) + linie(a - 26, -62, a - 26, -92, GRAU, 4)
    s += linie(-20, -34, x + 26, -30, GRAU, 5) + linie(-26, -56, x + 26, -60, GRAU, 4) + recht(x - 30, -66, 60, 14, '#c0503a', TINTE, 2) + linie(x + 25, -60, x + 25, -28, '#c0503a', 5)
    for u in (-20, 12):
        s += f'<path d="M{z(x + u)} -54 Q{z(x + u - 9)} -34 {z(x + u + 9)} -20" fill="none" stroke="{GRAU}" stroke-width="4.5" stroke-linecap="round"/>'
    s += kreis(0, -38, 38, '#4b463d', TINTE) + kreis(0, -38, 20, '#d9a441', TINTE) + kreis(0, -38, 3, TINTE) + kreis(a, -24, 24, '#4b463d', TINTE) + kreis(a, -24, 12, '#d9a441', TINTE) + kreis(a, -24, 3, TINTE)
    s += text(x, -92, 'Grubber') + schwerpunkt(x, -59, 'S', 0, -11, 'middle')
    for u in (x, 0, a):
        s += linie(u, 2 if u - x else -51, u, 30, FEIN, 1, ' stroke-dasharray="2 3"')
    s += mass(x, 0, 26, '1.50 m') + mass(0, a, 26, '2.40 m')
    return svg(s, x - 56, -130, a + 60, 52, 'Ein Traktor von der Seite. Die Achsen sind 2.40 Meter voneinander entfernt. Hinten ist ein Grubber angehoben, sein Schwerpunkt liegt 1.50 Meter hinter der Hinterachse.')


def f_sonnenschirm():
    q = 84
    h, b = 2.1 * q, 0.3 * q
    s = boden(-118, 150) + recht(-b, -12, 2 * b, 12, '#bdb9af', TINTE, 2) + recht(-5, -26, 10, 14, GRAU, TINTE, 1) + linie(0, -24, 0, -h - 26, GRAU, 4.5)
    s += f'<path d="M-92 {-h + 14} Q0 {-h - 62} 92 {-h + 14} Q76 {-h + 4} 61 {-h + 14} Q46 {-h + 4} 31 {-h + 14} Q15 {-h + 4} 0 {-h + 14} Q-15 {-h + 4} -31 {-h + 14} Q-46 {-h + 4} -61 {-h + 14} Q-76 {-h + 4} -92 {-h + 14} Z" fill="#d9a441" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    for y in (-h - 14, -h + 2, -h + 18):
        s += linie(-150, y, -106, y, '#6f9db5', 1.8) + spitze(-102, y, 0, 9, '#6f9db5')
    s += text(-128, -h - 26, 'Wind') + text(34, -20, 'Sockel', 'start')
    s += linie(96, -h, 128, -h, FEIN, 1, ' stroke-dasharray="3 3"') + linie(118, -h + 4, 118, -4, TINTE, 1.2) + spitze(118, -h, -math.pi / 2, 8, TINTE) + spitze(118, 0, math.pi / 2, 8, TINTE) + text(112, -h / 2, '2.10 m', 'end')
    s += linie(-b, 3, -b, 28, FEIN, 1, ' stroke-dasharray="2 3"') + linie(b, 3, b, 28, FEIN, 1, ' stroke-dasharray="2 3"') + mass(-b, b, 26, '0.60 m')
    return svg(s, -156, -h - 48, 154, 52, 'Ein Sonnenschirm steckt in einem 0.60 Meter breiten Sockel. Der Wind drückt waagrecht von links, im Mittel 2.10 Meter über dem Boden.')


def f_platte():
    L, v = 214, 60
    x, h = L * COS(v), L * SIN(v)
    s = boden(-60, x) + wand(x, -h - 34, 0, links=False)
    s += gedreht(0, 0, v, recht(0, -8, L, 8, HOLZ, TINTE, 1)) + linie(0, 0, -44, 0, GRAU, 0) + bogen(0, 0, 0, v, 34, 'α') + text(x / 2 - 28, -h / 2 - 8, 'Platte', 'end') + text(x + 18, -h - 14, 'Wand', 'start', GRAU) + text(-24, -9, 'Holzboden', 'end', gr=13)
    return svg(s, -100, -h - 40, x + 60, 14, 'Eine Holzplatte steht auf einem Holzboden und lehnt unter dem Winkel Alpha an einer Wand.')


KM = 155                                                         # Bildpunkte je Meter am Motorkran


def f_motorkran():
    q = KM
    L, xz, v = 1.6 * q, 0.5 * q, 65
    tief = 0.5 * q * TAN(v)                                      # der Zylinder trifft unten die Säule bei x = 0
    hoch = 216
    s = boden(-40, L + 66, hoch) + recht(-14, hoch - 22, L + 42, 9, '#c0503a', TINTE, 2) + kreis(4, hoch - 7, 7, '#4b463d', TINTE) + kreis(L + 14, hoch - 7, 7, '#4b463d', TINTE)
    s += recht(-8, -8, 16, hoch - 14, '#c0503a', TINTE, 2)
    a, e = (4, tief), (xz, 4)
    m1 = (a[0] + 0.55 * (e[0] - a[0]), a[1] + 0.55 * (e[1] - a[1]))
    s += linie(*a, *e, '#cfd8e2', 6) + linie(*a, *m1, '#5f6b77', 13) + kreis(*a, 4, '#fff', TINTE, 1.6)
    s += recht(-6, -7, L + 12, 14, '#c0503a', TINTE, 3) + kreis(xz, 4, 4, '#fff', TINTE, 1.6) + bogen(xz, 0, 180, 180 + v, 34, '65°', 180 + 26, 8) + drehpunkt(0, 0, 'D', -13, -10)
    s += linie(L, 7, L, 40, TINTE, 2, ' stroke-dasharray="4 1.6"') + recht(L - 34, 40, 68, 42, '#7f8c99', TINTE, 4) + recht(L - 22, 82, 44, 14, '#5f6b77', TINTE, 2) + kreis(L - 14, 62, 9, '#cfd8e2', TINTE) + recht(L + 2, 48, 24, 8, '#4b463d', TINTE, 1)
    s += text(L, 116, 'Motor') + text(58, 112, 'Zylinder', 'start') + text(18, hoch - 34, 'Säule', 'start')
    for u in (0, xz, L):
        s += linie(u, -9, u, -58 if u - xz else -28, FEIN, 1, ' stroke-dasharray="2 3"')
    s += mass(0, xz, -40, '0.50 m') + mass(0, L, -78, '1.60 m')
    return svg(s, -44, -92, L + 70, hoch + 14, 'Werkstattkran: Ein waagrechter Arm ist bei D drehbar an einer Säule befestigt. 0.50 Meter von D stützt ihn ein Zylinder, der mit dem Arm 65 Grad bildet. Am Ende, 1.60 Meter von D, hängt ein Motor.')


def f_schrank_kippen():
    b, h = 96, 172
    s = boden(-b - 60, 62) + recht(-b, -h, b, h, HOLZ, TINTE, 2) + recht(-b + 8, -h + 9, b / 2 - 11, h - 18, '#efd9b2', GRAU, 1) + recht(-b / 2 + 3, -h + 9, b / 2 - 11, h - 18, '#efd9b2', GRAU, 1) + kreis(-b / 2 - 8, -h / 2 + 22, 2.4, GRAU, GRAU) + kreis(-b / 2 + 8, -h / 2 + 22, 2.4, GRAU, GRAU)
    s += recht(0, -8, 13, 8, GRAU, TINTE, 1) + schwerpunkt(-b / 2, -h / 2) + drehpunkt(0, 0, 'K', 9, -14, 'start') + kreis(-b, -h, 4, ORANGE, ORANGE) + text(-b - 9, -h + 4, 'P', 'end', mehr=' font-weight="600"')
    s += linie(-b, 3, -b, 28, FEIN, 1, ' stroke-dasharray="2 3"') + linie(0, 5, 0, 28, FEIN, 1, ' stroke-dasharray="2 3"') + mass(-b, 0, 26, '') + text(-b / 2, 45, 'b', mehr=' font-style="italic"')
    s += linie(4, -h, 44, -h, FEIN, 1, ' stroke-dasharray="3 3"') + linie(36, -h + 4, 36, -4, TINTE, 1.2) + spitze(36, -h, -math.pi / 2, 8, TINTE) + spitze(36, 0, math.pi / 2, 8, TINTE) + text(44, -h / 2, 'h', 'start', mehr=' font-style="italic"')
    return svg(s, -b - 64, -h - 14, 66, 52, 'Ein Schrank der Breite b und der Höhe h. Er soll um die untere rechte Kante K kippen, die Kraft greift oben links im Punkt P an.')


def f_waage():
    s = boden(-150, 150, 128) + recht(-34, 118, 68, 10, HOLZ, TINTE, 2) + recht(-5, 0, 10, 118, HOLZ, TINTE, 1)
    l1, l2 = 96, 110
    s += recht(-l1 - 5, -5, l1 + l2 + 10, 10, '#d9a441', TINTE, 3) + drehpunkt(0, 0, 'D', 0, -14, 'middle')
    for x, name, inhalt in ((-l1, 'links', 'ware'), (l2, 'rechts', 'gewicht')):
        s += kreis(x, 0, 3, TINTE) + linie(x, 2, x - 26, 70, TINTE, 1.4) + linie(x, 2, x + 26, 70, TINTE, 1.4) + f'<path d="M{x - 30} 70 H{x + 30} Q{x + 20} 84 {x} 84 Q{x - 20} 84 {x - 30} 70 Z" fill="#cfd8e2" stroke="{TINTE}" stroke-width="1.6"/>'
        s += (f'<path d="M{x - 15} 69 Q{x - 18} 50 {x} 48 Q{x + 18} 50 {x + 15} 69 Z" fill="#c0763a" stroke="{TINTE}" stroke-width="1.4"/>' if inhalt == 'ware'
              else recht(x - 12, 50, 13, 19, '#8d8778', TINTE, 2) + recht(x + 3, 57, 9, 12, '#8d8778', TINTE, 2)) + text(x, 104, 'Ware' if inhalt == 'ware' else 'Gewichte', gr=13)
    s += mass(-l1, 0, -40, '') + mass(0, l2, -40, '') + zeichen(-l1 / 2 - 6, -48, 'r', '1') + zeichen(l2 / 2 - 6, -48, 'r', '2')
    return svg(s, -154, -68, 154, 142, 'Balkenwaage, deren Balken links vom Drehpunkt D die Länge r 1 und rechts die Länge r 2 hat. Links liegt die Ware, rechts liegen Gewichte.')


def f_stab(v=26):
    L = 168
    x, y = L * SIN(v), L * COS(v)
    s = recht(-70, -22, x + 194, 12, HOLZ, GRAU, 1) + wand(-58, -10, y + 56) + wand(x + 112, -10, y + 56, False) + linie(0, -10, 0, 0, GRAU, 5) + f'<g>{linie(0, 0, 0, 178, GRAU, 1.2, STRICH)}</g>' + bogen(0, 0, 270, 270 + v, 74, 'α', 270 + 13, 14)
    s += f'<g transform="rotate({-v})">' + recht(-4.5, 0, 9, L, '#cfd8e2', TINTE, 3) + '</g>' + drehpunkt(0, 0, 'D', -12, 18)
    s += linie(x, y, x + 74, y, TINTE, 2) + kreis(x, y, 3, TINTE) + text(x + 40, y + 20, 'Schnur') + mensch(x + 92, y + 56, arme=(((0, -60), (-10, -52), (-18, -56)), ((0, -60), (-9, -64), (-18, -56)))) + boden(-58, x + 112, y + 56)
    return svg(s, -76, -32, x + 128, y + 70, 'Eine Stange hängt drehbar an einer Decke. Eine Person zieht ihr unteres Ende mit einer waagrechten Schnur zur Seite. Der Winkel zur Senkrechten heisst Alpha.')


# ── Skizzen im Lösungsweg ─────────────────────────────────────────────────────────────────────────
def punkt(kraefte, px, winkel=(), titel='', achse=False):
    """Kräfte an einem Punkt mit den Namen des Lösungswegs, im Gleichgewicht. kraefte: [(Index, Fx, Fy, Farbe)], winkel wie bogen()."""
    k = kreis(0, 0, 4, TINTE, TINTE)
    if achse:
        k += linie(-achse, 0, achse, 0, GRAU, 1.1, STRICH)
    return kraftbild(k, [(i, 0, 0, fx, fy, f) for i, fx, fy, f in kraefte], 1, px, momente=False, davor=''.join(bogen(0, 0, *w_) for w_ in winkel), rahmen=(-6, -6, 6, 6) if not achse else (-achse, -6, achse, 6), alt='Kräfte am Knoten', titel=titel)


def benannt(bild, *namen):
    """Platzhalter in Massen durch Formelzeichen ersetzen: (Platzhalter, Zeichen, Index)."""
    for platzhalter, sym, index in namen:
        bild, n = re.subn(rf'<text x="([-\d.]+)" y="([-\d.]+)"[^>]*>{platzhalter}</text>', lambda t_: zeichen(float(t_[1]), float(t_[2]), sym, index, 'middle'), bild)
        if n != 1:
            raise ValueError(f'benannt: {platzhalter} {n}-mal gefunden')
    return bild


def an(F, v):
    """Kraft F unter dem Winkel v (Grad, Gegenuhrzeigersinn ab der x-Achse) als (Fx, Fy)."""
    return F * COS(v), F * SIN(v)


def bild_baum():
    q, F = 27, 2400
    return kraftbild(baum(0, 0, 7.6 * q, 16, 34), [('S', 0, 5, *an(F, -35), LILA, dict(ort=(8, -6, 'start')))], q, 0.026, dreh=(0, 0), arme=[('S', 'r', -12, -8)], rahmen=(-54, -7.6 * q - 8, 54, 0), null=False, momente=False, alt='Baum')


def bild_pedal(schraeg=False):
    q = 640
    a, b = 0.24, 0.08
    v = 110 if schraeg else 90                                   # Winkel der Fusskraft, von der Verlängerung des Pedalarms aus gemessen
    fx, fy = an(150, -v)
    zug = -fy * a / b
    k = f'<path d="M0 {-b * q} V0 H{a * q}" fill="none" stroke="#cfd8e2" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
    kr = [('Fuss', a, 0, fx, fy, ORANGE), ('Zug', 0, b, -zug, 0, LILA, dict(ort=(4, -9, 'middle')))]
    arme = [('Fuss', 'r_2', -12, 17) if schraeg else ('Fuss', 'r_2', 0, 17), ('Zug', 'r_1', 15, 0)]
    return kraftbild(k, kr, q, 0.36, dreh=(0, 0), arme=arme, rahmen=(-6, -b * q - 6, a * q + 6, 6), null=False, momente=True, alt='Winkelhebel')


def bild_luke(waagrecht=False):
    L, v, G1 = 1.0, 35, 18 * G
    kx, ky = L * COS(v), L * SIN(v)
    F = G1 / 2 / TAN(v) if waagrecht else G1 * COS(v) / 2
    fx, fy = (-F, 0) if waagrecht else an(F, v + 90)
    q = 190
    k = gedreht(0, 0, v, recht(0, -4, L * q, 8, HOLZ, GRAU, 1)) + linie(0, 0, 84 if not waagrecht else 40, 0, GRAU, 1.1, STRICH) + bogen(0, 0, 0, v, 34, 'β')
    kr = [('G', kx / 2, ky / 2, 0, -G1, ROT), ('Hand', kx, ky, fx, fy, ORANGE, *([dict(ort=(8, -9, 'middle'))] if waagrecht else []))]
    arme = [('G', 'r_G', 4, 17), ('Hand', 'r', -14, 0) if waagrecht else ('Hand', 'r', -14, -14)]
    return kraftbild(k, kr, q, 0.42, dreh=(0, 0), arme=arme, rahmen=(-6, -ky * q, kx * q, 6), null=False, momente=True, alt='Luke')


def bild_tisch(last=False):
    FS, x = (160, (160 * 0.7 * SIN(40) / G - 3.6) / 7.5) if last else (3.6 * G / (0.7 * SIN(40)), 0)
    fx, fy = FS * COS(40), (16.5 if last else 9) * G - FS * SIN(40)
    kr = [('A', 0, fx, fy, BLAU, 'l'), ('G', 0.4, 0, -9 * G, ROT, 'l'), ('S', 0.7, -fx, FS * SIN(40), LILA)] + ([('Maschine', x, 0, -7.5 * G, ORANGE)] if last else [])
    masse = [(0, 0.4, '0.40 m'), (0, x, 'XX', 1), (0, 0.7, '0.70 m', 2)] if last else [(0, 0.4, '0.40 m'), (0, 0.7, '0.70 m', 1)]
    b = hebel(0.8, kr, 290, 0.75 if last else 1.0, masse=masse, alt='Klapptisch mit Nähmaschine, freigeschnitten' if last else 'Leerer Klapptisch, freigeschnitten')
    return benannt(b, ('XX', 'x', '')) if last else b


def bild_regal(ab, x, text_ab, text_x):
    """Brett mit A bei 0.20 m, B im Abstand ab und dem Aquarium im Abstand x von A."""
    a = 0.2
    FB = (8 * 0.4 + 22 * x) * G / ab
    b = hebel(1.2, [('A', a, 0, 30 * G - FB, BLAU, 'l'), ('B', a + ab, 0, FB, BLAU), ('G', a + 0.4, 0, -8 * G, ROT, 'l'), ('Aquarium', a + x, 0, -22 * G, ROT)], 225, 0.3,
              masse=[(a, a + 0.4, '0.40 m'), (a, a + x, text_x, 1), (a, a + ab, text_ab, 2)], dreh=a, alt='Regalbrett, freigeschnitten')
    return benannt(b, ('XX', 'x' if text_x == 'XX' else 'l', ''))


def bild_rolle():
    F, FG = 73 * G, 5 * G
    r = 17
    k = linie(0, 0, 0, 34, GRAU, 5) + kreis(0, 34, 4, GRAU, GRAU) + rolle(0, 0, r)
    kr = [('S1', -r, 0, 0, (F + FG) / 2, LILA, dict(ort=(-8, 6, 'end'))), ('S2', r, 0, 0, (F + FG) / 2, LILA, dict(ort=(8, 6, 'start'))), ('G', 0, 0, 0, -FG, ROT, dict(ort=(24, 6, 'start'))), ('Rolle', 0, -34, 0, -F, ORANGE, dict(ort=(8, -2, 'start')))]
    return kraftbild(k, kr, 1, 0.16, momente=False, rahmen=(-r, -r, r, 38), alt='Lose Rolle, freigeschnitten')


def bild_automat(schraeg=False):
    m_, xs, ys, B, h, H = 180, -0.45, 0.8, 0.85, 1.5, 1.8
    F = m_ * G * 0.45 / (H * COS(30) if schraeg else h)
    fx, fy = an(F, -30 if schraeg else 0)
    q = AU
    k = recht(-B * q, -H * q, B * q, H * q, FLAECHE, GRAU, 4) + linie(-B * q - (20 if schraeg else 96), 1, 110 if schraeg else 60, 1, FEIN, 2)
    if schraeg:
        k += linie(0, -H * q, 62, -H * q, GRAU, 1.1, STRICH)
    kraft = ('', 0, H, fx, fy, ORANGE, dict(ort=(-4, 20, 'middle'))) if schraeg else ('', -B, h, fx, fy, ORANGE, dict(druck=True, ort=(-4, -8, 'middle')))
    kr = [('G', xs, ys, 0, -m_ * G, ROT, dict(ort=(-8, -40, 'end'))), kraft, ('K', 0, 0, -fx, m_ * G - fy, BLAU, dict(ort=(-6, -8, 'middle')))]
    arme = [('', 'r', 14, 6) if schraeg else ('', 'r', 12, 0), ('G', 'r_G', 0, 16)]
    return kraftbild(k, kr, q, 0.052, dreh=(0, 0), arme=arme, rahmen=(-B * q, -H * q, 4, 6), davor=bogen(0, -H * q, -30, 0, 44, 'α') if schraeg else '', alt='Automat')


def bild_traktor():
    """Rasentraktor am Hang, so steil, dass die Wirkungslinie von F_G gerade durch das untere Rad geht."""
    q = 128
    v = math.degrees(math.atan(0.48 / 0.52))
    F = 190 * G
    ho = math.hypot(0.48, 0.52)
    k = gedreht(0, 0, v, linie(-34, 0, 176, 0, GRAU, 2) + f'<g transform="translate({0.48 * q} 0)">' + '<g opacity="0.35">' + rasentraktor() + '</g></g>') + linie(0, 0, 70, 0, GRAU, 1.1, STRICH) + bogen(0, 0, 0, v, 44, 'α')
    k += linie(0, 0, 0, -ho * q, GRAU, 1.2, STRICH) + gedreht(0, 0, v, linie(0, 0, 0.48 * q, 0, BERNSTEIN, 2.4) + linie(0.48 * q, 0, 0.48 * q, -0.52 * q, BERNSTEIN, 2.4)) + schwerpunkt(0, -ho * q, '')
    return kraftbild(k, [('G', 0, ho, 0, -F, ROT, dict(ort=(8, 0, 'start'))), ('K', 0, 0, 0, F, BLAU, dict(druck=True, ort=(-8, -2, 'end')))], q, 0.028, dreh=(0, 0), rahmen=(-54, -142, 132, 30), alt='Rasentraktor an der Kippgrenze')


def bild_umlenkung(schraeg=False):
    F = 65 * G
    v = -60 if schraeg else -90
    f2 = an(F, v)
    r, px = 13, 0.1
    k = rolle(0, 0, r)
    kr = [('S1', -r, 0, 0, -F, LILA, dict(ort=(-6, 0, 'end'))), ('S2', r * COS(v + 90), r * SIN(v + 90), *f2, LILA), ('A', 0, 0, -f2[0], F - f2[1], BLAU)]
    return kraftbild(k, kr, 1, px, momente=False, rahmen=(-r, -r, r, r), alt='Umlenkrolle')


def bild_schirm(sockel, F):
    M = (sockel + 8) * G
    q = 84
    h, b = 2.1 * q, 0.3 * q
    k = recht(-2 * b, -12, 2 * b, 12, FLAECHE, GRAU, 2) + linie(-b, -12, -b, -h - 20, GRAU, 4.5) + f'<path d="M{-b - 60} {-h + 12} Q{-b} {-h - 50} {-b + 60} {-h + 12} Z" fill="{FLAECHE}" stroke="{GRAU}" stroke-width="1.6"/>' + linie(-108, 1, 70, 1, FEIN, 2)
    kr = [('G', -0.3, 0.55, 0, -M, ROT, dict(ort=(-8, -2, 'end'))), ('W', -0.3, 2.1, F, 0, '#0f7480', dict(ort=(-24, 5, 'end'))), ('K', 0, 0, -F, M, BLAU, dict(ort=(-17, 2, 'end')))]
    return kraftbild(k, kr, q, 0.25, dreh=(0, 0), arme=[('W', 'h', 14, 0), ('G', 'r', 0, 15)], rahmen=(-108, -h - 40, 70, 6), alt='Sonnenschirm')


def bild_platte():
    L, v, m_ = 2.0, 60, 36
    FG = m_ * G
    FW = FG / 2 / TAN(v)
    x, y = L * COS(v), L * SIN(v)
    q = 100
    k = gedreht(0, 0, v, recht(0, -4, L * q, 8, HOLZ, GRAU, 1)) + linie(-50, 5, x * q + 4, 5, FEIN, 2) + linie(x * q + 4, 5, x * q + 4, -y * q - 26, FEIN, 2) + bogen(0, 0, 0, v, 20, 'α')
    kr = [('G', x / 2, y / 2, 0, -FG, ROT, dict(ort=(8, -32, 'start'))), ('W', x, y, -FW, 0, BLAU), ('N', 0, 0, 0, FG, BLAU, dict(ort=(-6, 0, 'end'))), ('R', 0, 0, FW, 0, '#2e7d32', dict(ort=(4, 17, 'start')))]
    return kraftbild(k, kr, q, 0.27, dreh=(0, 0), arme=[], rahmen=(-50, -y * q - 26, x * q + 6, 8), alt='Platte')


def bild_kran():
    FZ = 320 * G / (0.5 * SIN(65))
    zx, zy = an(FZ, 65)
    return hebel(1.6, [('D', 0, -zx, 220 * G - zy, BLAU, 'l'), ('Zylinder', 0.5, zx, zy, ORANGE), ('G', 0.8, 0, -40 * G, ROT), ('Motor', 1.6, 0, -180 * G, ROT)], 125, 0.031, dick=6, masse=[(0, 0.5, '0.50 m'), (0, 0.8, '0.80 m', 1), (0, 1.6, '1.60 m', 2)], alt='Kranarm, freigeschnitten')


def bild_schrank(schraeg=False):
    b, h, m_ = 0.96, 1.72, 60
    d = math.hypot(b, h)
    FG = m_ * G
    F = FG * b / 2 / (d if schraeg else h)
    fx, fy = (F * h / d, F * b / d) if schraeg else (F, 0)
    q = 100
    k = recht(-b * q, -h * q, b * q, h * q, FLAECHE, GRAU, 2) + linie(-b * q - 60, 1, 60, 1, FEIN, 2)
    kr = [('G', -b / 2, h / 2, 0, -FG, ROT, dict(ort=(-8, -4, 'end'))), ('min' if schraeg else '', -b, h, fx, fy, ORANGE, *([] if schraeg else [dict(ort=(4, -9, 'middle'))])), ('K', 0, 0, -fx, FG - fy, BLAU, dict(ort=(0, -8, 'middle')))]
    return kraftbild(k, kr, q, 0.13, dreh=(0, 0), arme=[('min', 'd', 14, -2) if schraeg else ('', 'h', 13, 0), ('G', 'b/2', 0, 16)], rahmen=(-b * q - 60, -h * q, 60, 6), alt='Schrank')


def bild_stab():
    L, v, FG = 1.0, 26, 20.0
    F = FG / 2 * TAN(v)
    x, y = L * SIN(v), -L * COS(v)
    q = 168
    k = f'<g transform="rotate({-v})">' + recht(-4.5, 0, 9, L * q, FLAECHE, GRAU, 3) + '</g>' + linie(0, 0, 0, 100, GRAU, 1.1, STRICH) + bogen(0, 0, 270, 270 + v, 56, 'α', 270 + 13, 13)
    return kraftbild(k, [('G', x / 2, y / 2, 0, -FG, ROT), ('', x, y, F, 0, ORANGE), ('D', 0, 0, -F, FG, BLAU)], q, 3.6, dreh=(0, 0), arme=[], rahmen=(-6, -6, x * q, -y * q), alt='Hängende Stange')


# ── Rechenhilfen für den Selbsttest ───────────────────────────────────────────────────────────────
K = {n: f'<i>F</i><sub>{n}</sub>' for n in '1234'}                 # Antworten ohne MathJax, damit der Prüfer im Browser ihren Text lesen kann
FOLGE = {'null': f'{K["1"]} = {K["3"]} und {K["2"]} = {K["4"]}', 'rechts': f'{K["1"]} &gt; {K["3"]} und {K["2"]} = {K["4"]}', 'schraeg': f'{K["1"]} &gt; {K["3"]} und {K["2"]} &gt; {K["4"]}',
         'gleich': f'{K["1"]} = {K["2"]}', 'differenz': f'{K["1"]} − {K["3"]} = {K["2"]} − {K["4"]}', 'summe': f'{K["1"]} + {K["3"]} = {K["2"]} + {K["4"]}'}


def folgerung(ax, ay):
    """Was gilt für die Beträge, wenn der Körper mit (ax, ay) beschleunigt? Summe waagrecht ax, senkrecht ay."""
    return FOLGE['null' if ax == ay == 0 else 'rechts' if ay == 0 else 'schraeg']


def unter_45():
    """Welche Gleichung gilt immer, wenn die Resultierende unter 45 Grad steht? An vielen Beispielen ausprobiert."""
    proben = [(r + k, o + k, r, o) for r in range(1, 9) for o in range(1, 9) for k in range(1, 5)]      # F_1 - F_3 = F_2 - F_4 = k
    regeln = {'gleich': lambda a, b, c, d: a == b, 'differenz': lambda a, b, c, d: a - c == b - d, 'summe': lambda a, b, c, d: a + c == b + d}
    gilt = [n for n, r in regeln.items() if all(r(*p) for p in proben)]
    return FOLGE[gilt[0]] if len(gilt) == 1 else gilt


def newton(x):
    return f'{x.v:.0f} N'


def resultierende(*kraefte):
    """(Fx, Fy) aus Betrag und Richtung in Grad."""
    fx = fy = Q(0, kraefte[0][0].d)
    for F, v in kraefte:
        fx, fy = fx + F * COS(v), fy + F * SIN(v)
    return fx, fy


def betrag(*k):
    return (sum((x * x for x in k[1:]), k[0] * k[0])) ** 0.5


def seil(F, a, b):
    """Kraft im Seil mit dem Winkel a zur Waagrechten, das andere Seil hat den Winkel b (Sinussatz im Kräftedreieck)."""
    return F * COS(b) / SIN(a + b)


def lager(a, b, *lasten):
    """Auflagerkräfte bei a und b für Lasten (Ort, Kraft nach unten): Jede Last verteilt sich im umgekehrten Verhältnis der Abstände."""
    FA = FB = Q(0, lasten[0][1].d)
    for x, F in lasten:
        FA, FB = FA + F * ((b - x) / (b - a)), FB + F * ((x - a) / (b - a))
    return FA, FB


def seite(*links_rechts):
    """Nach welcher Seite kippt die Wippe? Drehmomente links herum positiv."""
    s = sum(links_rechts[1:], links_rechts[0]).v
    return 'nach links' if s > 1e-9 else 'nach rechts' if s < -1e-9 else 'gar nicht'


def stabkraft(F, alt, neu):
    """Wandhalter: Wie ändern sich die Kräfte in beiden Stäben, wenn der Winkel zwischen ihnen von alt auf neu wechselt?"""
    a, b = ((F.v / TAN(v), F.v / SIN(v)) for v in (alt, neu))
    return STABKRAFT[0] if b[0] < a[0] and b[1] < a[1] else STABKRAFT[1] if b[0] > a[0] and b[1] > a[1] else STABKRAFT[2]


def scharnier(kette_x):
    """Waagrechte Kraft des Scharniers auf die Platte: Gegenkraft zur waagrechten Komponente der Kettenkraft (positiv: von der Wand weg)."""
    return SCHARNIER[0 if -kette_x.v > 1e-9 else 1 if -kette_x.v < -1e-9 else 2]


SCHARNIER = ('ja, von der Wand weg', 'ja, zur Wand hin', 'nein')
STABKRAFT = ('Beide werden kleiner.', 'Beide werden grösser.', 'Eine wird grösser, die andere kleiner.')
HILFEN = dict(scharnier=scharnier, stabkraft=stabkraft, folgerung=folgerung, unter_45=unter_45, newton=newton, resultierende=resultierende, betrag=betrag, seil=seil, lager=lager, seite=seite, strecke=strecke, hebelart=hebelart, standfest=standfest)

HAFTUNG = {'Holz auf Holz': (0.5,)}
QUELLE = ('Haftreibungszahl Holz auf Holz: Richtwert für trockene Oberflächen aus Rainer Müller, Klassische Mechanik, de Gruyter 2009, S. 115, zitiert nach '
          '<a href="https://de.wikipedia.org/wiki/Reibungskoeffizient" target="_blank" rel="noopener">Wikipedia, Reibungskoeffizient</a> (31.12.2026). '
          'Gemessene Werte können deutlich abweichen. Alle übrigen Daten der Aufgaben sind frei gewählt, auch Tragkräfte und zulässige Drehmomente.')

WAHL_BOOT = ('70 N', '170 N', '230 N')
ORT = ('Er bleibt stehen.', 'Er kippt.')
HEBELART = ('einseitig', 'zweiseitig')
STRECKE = ('Strecke 1', 'Strecke 2', 'Strecke 3')

AUFGABEN = [
 # ── A Kräfte als Vektoren, Resultierende ─────────────────────────────────────────────────────────
 dict(id='ak1', abschnitt='A', kompetenz='4.4-1, 4.4-4', stufe='kern', titel='Zwei ziehen an einem Schlauchboot', lernen='resultierende',
  auftrag=r'Zwei Personen ziehen waagrecht an einem Schlauchboot, die eine mit \(80\;\text{N}\), die andere mit \(150\;\text{N}\). Wie gross ist die Resultierende ihrer beiden Kräfte?', teile=[
  w(r'Beide ziehen in dieselbe Richtung.', WAHL_BOOT, WAHL_BOOT[2],
    r'<p>Gleiche Richtung: Die Beträge werden addiert.</p>\[ F_{\text{res}} = 80\;\text{N} + 150\;\text{N} = 230\;\text{N} \]', 'newton(betrag(*resultierende((80*N, 0), (150*N, 0))))',
    werte=dict(F_res='230*N'), figur_loesung=kraftbild('', [('1', 0, 0, 80, 0, ORANGE, dict(ort=(-32, -13, 'middle'))), ('2', 80, 0, 150, 0, LILA, dict(ort=(-60, -13, 'middle')))], 0.8, 0.8, null=False, momente=False, alt='Kräfte aneinandergehängt')),
  w(r'Sie ziehen genau gegeneinander.', WAHL_BOOT, WAHL_BOOT[0],
    r'<p>Entgegengesetzte Richtungen: Der kleinere Betrag wird vom grösseren abgezogen. Die Resultierende zeigt in die Richtung der grösseren Kraft.</p>\[ F_{\text{res}} = 150\;\text{N} - 80\;\text{N} = 70\;\text{N} \]', 'newton(betrag(*resultierende((80*N, 0), (150*N, 180))))',
    werte=dict(F_res='70*N')),
  w(r'Ihre Seile stehen senkrecht zueinander.', WAHL_BOOT, WAHL_BOOT[1],
    r'<p>Die Pfeile werden aneinandergehängt. Hier entsteht ein rechtwinkliges Dreieck, die Resultierende ist die Hypotenuse.</p>\[ F_{\text{res}} = \sqrt{F_1^2 + F_2^2} \]\[ F_{\text{res}} = \sqrt{(80\;\text{N})^2 + (150\;\text{N})^2} = 170\;\text{N} \]'
    r'<p>Bei jedem anderen Winkel liegt der Betrag ebenfalls zwischen \(70\;\text{N}\) und \(230\;\text{N}\). Addieren darf man die Beträge nur bei gleicher Richtung.</p>', 'newton(betrag(*resultierende((80*N, 0), (150*N, 90))))',
    werte=dict(F_1='80*N', F_2='150*N', F_res='170*N'), figur_loesung=vektoren([('1', 80, 0, ORANGE), ('2', 0, 150, LILA)], 0.8, kette=True, res='summe')),
 ]),

 dict(id='ak2', abschnitt='A', kompetenz='4.4-1', stufe='kern', titel='Drachen an der Schnur', lernen='komponenten', figur=f_drachen(),
  auftrag=r'Ein Drachen zieht mit \(F = 40\;\text{N}\) an der Hand. Die Schnur ist gespannt und bildet mit der Waagrechten einen Winkel von \(55°\).', werte=dict(F='40*N', alpha='55*grad', F_x='40*N*cos(55*grad)', F_y='40*N*sin(55*grad)'), teile=[
  t(r'Wie stark zieht die Schnur die Hand waagrecht?', r'\(F_x \approx 22.9\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Die waagrechte Komponente liegt am Winkel an.</p>\[ F_x = F \cdot \cos\alpha \]\[ F_x = 40\;\text{N} \cdot \cos 55° \approx 22.9\;\text{N} \]', '((40*N)**2 - (40*N*sin(55*grad))**2)**0.5',
    figur_loesung=vektoren([('', *an(40, 55), LILA)], 3.4, komponenten=('',), winkel=[(0, 55, 32, 'α', 24)])),
  t(r'Wie stark zieht sie die Hand nach oben?', r'\(F_y \approx 32.8\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Die senkrechte Komponente liegt dem Winkel gegenüber.</p>\[ F_y = F \cdot \sin\alpha \]\[ F_y = 40\;\text{N} \cdot \sin 55° \approx 32.8\;\text{N} \]'
    r'<p>Kontrolle mit Pythagoras:</p>\[ \sqrt{(22.9\;\text{N})^2 + (32.8\;\text{N})^2} \approx 40\;\text{N} \]', '((40*N)**2 - (40*N*cos(55*grad))**2)**0.5'),
  t(r'Der Wind dreht auf. Jetzt zieht die Schnur mit \(20\;\text{N}\) waagrecht und mit \(48\;\text{N}\) nach oben. Wie gross ist die Schnurkraft, und unter welchem Winkel zur Waagrechten steht die Schnur?', r'\(F = 52\;\text{N}\), \(\alpha \approx 67.4°\)',
    r'<p><strong>Ansatz:</strong> Die Komponenten sind die Katheten, die Schnurkraft ist die Hypotenuse.</p>\[ F = \sqrt{F_x^2 + F_y^2} \]\[ F = \sqrt{(20\;\text{N})^2 + (48\;\text{N})^2} = 52\;\text{N} \]'
    r'<p>Winkel zur Waagrechten:</p>\[ \tan\alpha = \frac{F_y}{F_x} \]\[ \tan\alpha = \frac{48\;\text{N}}{20\;\text{N}} = 2.4 \]\[ \alpha \approx 67.4° \]', '((20*N)**2 + (48*N)**2)**0.5, arccos(20/52)',
    werte=dict(F_x='20*N', F_y='48*N', F='52*N', alpha='arctan(48/20)'), figur_loesung=vektoren([('', 20, 48, LILA)], 3.0, komponenten=('',), winkel=[(0, 67.38, 30, 'α', 28)])),
 ]),

 dict(id='ak3', abschnitt='A', kompetenz='4.4-4, 4.4-1', stufe='kern', titel='Zwei Blachen an einem Baum', lernen='resultierende', figur=f_blachen(), karo=90,
  auftrag=r'Auf einem Zeltplatz sind zwei Blachen an demselben Baum festgebunden. Beide Seile verlaufen waagrecht. Seil 1 zieht mit \(F_1 = 120\;\text{N}\), Seil 2 mit \(F_2 = 160\;\text{N}\). Zwischen den Seilen liegt ein Winkel von \(50°\).',
  werte=dict(F_1='120*N', F_2='160*N', alpha='50*grad', F_resx='120*N + 160*N*cos(50*grad)', F_resy='160*N*sin(50*grad)', F_res='((120*N + 160*N*cos(50*grad))**2 + (160*N*sin(50*grad))**2)**0.5', beta='arctan(160*sin(50*grad)/(120 + 160*cos(50*grad)))'), teile=[
  t(r'Zeichne die beiden Kräfte in der Ansicht von oben im Massstab \(1\;\text{cm}\) für \(20\;\text{N}\) und bestimme die Resultierende zeichnerisch. Lies ihren Betrag ab.', r'etwa \(250\;\text{N}\) (Pfeil knapp \(13\;\text{cm}\) lang)',
    r'<p><strong>Ansatz:</strong> Die Kräfte zum Parallelogramm ergänzen, die Diagonale vom Baum aus ist die Resultierende. Du kannst auch den zweiten Pfeil an die Spitze des ersten hängen.</p><p>Länge der Pfeile:</p>'
    r'\[ \frac{120\;\text{N}}{20\;\text{N/cm}} = 6\;\text{cm} \]\[ \frac{160\;\text{N}}{20\;\text{N/cm}} = 8\;\text{cm} \]<p>Gemessen werden rund \(12.7\;\text{cm}\), das sind</p>\[ 12.7\;\text{cm} \cdot 20\;\text{N/cm} = 254\;\text{N} \]<p>Auf \(5\;\text{N}\) genau ablesen genügt.</p>',
    'None, 12 < betrag(*resultierende((120*N, 0), (160*N, 50))).v/20 < 13', platz=0, figur_loesung=vektoren([('1', 120, 0, LILA), ('2', *an(160, 50), LILA)], 0.95, res='summe', winkel=[(0, 50, 26, '50°', 14)])),
  t(r'Berechne den Betrag der Resultierenden.', r'\(F_{\text{res}} \approx 254\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Komponenten addieren. Die x-Achse liegt auf Seil 1, die y-Achse senkrecht dazu.</p>\[ F_{\text{res,x}} = F_1 + F_2 \cdot \cos\alpha \]\[ F_{\text{res,x}} = 120\;\text{N} + 160\;\text{N} \cdot \cos 50° \]\[ F_{\text{res,x}} \approx 222.8\;\text{N} \]'
    r'\[ F_{\text{res,y}} = F_2 \cdot \sin\alpha \]\[ F_{\text{res,y}} = 160\;\text{N} \cdot \sin 50° \approx 122.6\;\text{N} \]<p>Betrag mit Pythagoras:</p>\[ F_{\text{res}} = \sqrt{F_{\text{res,x}}^2 + F_{\text{res,y}}^2} \]\[ F_{\text{res}} \approx 254\;\text{N} \]'
    r'<p>Die Beträge allein ergäben \(280\;\text{N}\). So viel wäre es nur, wenn beide Seile in dieselbe Richtung ziehen.</p>', '((120*N)**2 + (160*N)**2 + 2*120*N*160*N*cos(50*grad))**0.5'),
  t(r'Welchen Winkel bildet die Resultierende mit Seil 1?', r'\(\beta \approx 28.8°\)',
    r'<p><strong>Ansatz:</strong> Tangens im Dreieck der Komponenten.</p>\[ \tan\beta = \frac{F_{\text{res,y}}}{F_{\text{res,x}}} \]\[ \tan\beta = \frac{122.6\;\text{N}}{222.8\;\text{N}} \approx 0.550 \]\[ \beta \approx 28.8° \]'
    r'<p>Der Winkel ist grösser als die Hälfte von \(50°\): Die Resultierende liegt näher bei der grösseren Kraft.</p>', 'arcsin(160*sin(50*grad)/(120**2 + 160**2 + 2*120*160*cos(50*grad))**0.5)'),
 ]),

 dict(id='ak4', abschnitt='A', kompetenz='4.4-4, 4.4-3', stufe='kern', titel='Tauchroboter', lernen='ruhe', figur=f_roboter(), kraefte_gegeben='richtung', probe=['F_1', 'F_2', 'F_3', 'F_4'],
  auftrag=r'Auf einen Tauchroboter wirken vier Kräfte: \(F_1\) nach rechts, \(F_2\) nach oben, \(F_3\) nach links und \(F_4\) nach unten. Die Figur zeigt nur die Richtungen, nicht die Beträge. Was folgt für die Beträge?', teile=[
  w(r'Der Roboter fährt mit konstanter Geschwindigkeit nach rechts.', (FOLGE['null'], FOLGE['rechts'], FOLGE['schraeg']), FOLGE['null'],
    r'<p>Bei konstanter Geschwindigkeit ist die Beschleunigung null, also auch die Resultierende. Waagrecht und senkrecht heben sich die Kräfte auf, genau wie in Ruhe. Für eine gleichförmige Bewegung braucht es keine überzählige Kraft nach vorne.</p>',
    'folgerung(0, 0)'),
  w(r'Er wird nach rechts schneller und bleibt auf gleicher Tiefe.', (FOLGE['null'], FOLGE['rechts'], FOLGE['schraeg']), FOLGE['rechts'],
    r'<p>Er beschleunigt nach rechts, also zeigt auch die Resultierende nach rechts. Senkrecht ändert sich nichts, dort bleibt die Summe null.</p>', 'folgerung(1, 0)'),
  w(r'Er startet aus der Ruhe und beschleunigt geradlinig nach rechts oben, genau unter \(45°\).', (FOLGE['gleich'], FOLGE['differenz'], FOLGE['summe']), FOLGE['differenz'],
    r'<p>Die Resultierende zeigt in Richtung der Beschleunigung, also unter 45 Grad. Dann sind ihre beiden Komponenten gleich gross. Waagrecht ist die Komponente</p>\[ F_{\text{res,x}} = F_1 - F_3 \]<p>und senkrecht</p>\[ F_{\text{res,y}} = F_2 - F_4 \]'
    r'<p>\(F_1\) und \(F_2\) selbst müssen nicht gleich gross sein. Es zählt, was nach dem Abzug der Gegenkraft übrig bleibt.</p>', 'unter_45()', werte=dict(F_1='45*N', F_2='65*N', F_3='30*N', F_4='50*N', F_resx='45*N - 30*N', F_resy='65*N - 50*N'),
    figur_loesung=vektoren([('1', 45, 0, ORANGE), ('2', 0, 65, ORANGE), ('3', -30, 0, ORANGE), ('4', 0, -50, ORANGE)], 1.7, res='summe', titel='Beispiel')),
 ]),

 dict(id='av1', abschnitt='A', kompetenz='4.4-4, 4.4-1', stufe='vertiefung', titel='Mast im Seilpark', figur=f_seilpark(),
  auftrag=r'Von einem Mast führen drei waagrechte Stahlseile zu anderen Masten. Sie ziehen mit \(F_1 = 900\;\text{N}\) in Richtung \(0°\), mit \(F_2 = 700\;\text{N}\) in Richtung \(75°\) und mit \(F_3 = 1100\;\text{N}\) in Richtung \(200°\). Alle Winkel werden von Seil 1 aus im Gegenuhrzeigersinn gemessen.',
  werte=dict(F_1='900*N', F_2='700*N', F_3='1100*N', F_resx='900*N + 700*N*cos(75*grad) + 1100*N*cos(200*grad)', F_resy='700*N*sin(75*grad) + 1100*N*sin(200*grad)', F_res='((900*N + 700*N*cos(75*grad) + 1100*N*cos(200*grad))**2 + (700*N*sin(75*grad) + 1100*N*sin(200*grad))**2)**0.5',
             alpha='arctan((700*sin(75*grad) + 1100*sin(200*grad))/(900 + 700*cos(75*grad) + 1100*cos(200*grad)))'), teile=[
  t(r'Berechne die Komponenten der Resultierenden längs von Seil 1 (x) und senkrecht dazu (y).', r'\(F_{\text{res,x}} \approx 47.5\;\text{N}\), \(F_{\text{res,y}} \approx 300\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Jede Kraft zerlegen, dann die Komponenten addieren.</p><p>In x-Richtung:</p>\[ 700\;\text{N} \cdot \cos 75° \approx 181.2\;\text{N} \]\[ 1100\;\text{N} \cdot \cos 200° \approx -1033.7\;\text{N} \]\[ F_{\text{res,x}} = 900\;\text{N} + 181.2\;\text{N} - 1033.7\;\text{N} \]\[ F_{\text{res,x}} \approx 47.5\;\text{N} \]'
    r'<p>In y-Richtung, Seil 1 trägt nichts bei:</p>\[ 700\;\text{N} \cdot \sin 75° \approx 676.1\;\text{N} \]\[ 1100\;\text{N} \cdot \sin 200° \approx -376.2\;\text{N} \]\[ F_{\text{res,y}} = 676.1\;\text{N} - 376.2\;\text{N} \]\[ F_{\text{res,y}} \approx 300\;\text{N} \]'
    r'<p>Rechnest du mit dem Winkel zur x-Achse, liefern Kosinus und Sinus das Vorzeichen gleich mit.</p>', 'resultierende((900*N, 0), (700*N, 75), (1100*N, 200))',
    figur_loesung=kraftbild('', [('1', 0, 0, 900, 0, LILA, dict(ort=(-58, 20, 'middle'))), ('2', 900, 0, *an(700, 75), LILA, dict(ort=(2, 50, 'start'))),
        ('3', 900 + an(700, 75)[0], an(700, 75)[1], *an(1100, 200), LILA, dict(ort=(64, -43, 'middle'))),
        ('res', 0, 0, 900 + an(700, 75)[0] + an(1100, 200)[0], an(700, 75)[1] + an(1100, 200)[1], TINTE, dict(ort=(-10, 24, 'end')))],
        0.13, 0.13, null=False, momente=False, alt='Drei Seilkräfte aneinandergehängt')),
  t(r'Wie gross ist die Resultierende, und in welche Richtung zeigt sie?', r'\(F_{\text{res}} \approx 304\;\text{N}\), \(\alpha \approx 81.0°\)',
    r'<p><strong>Ansatz:</strong> Pythagoras und Tangens mit den Komponenten.</p>\[ F_{\text{res}} = \sqrt{F_{\text{res,x}}^2 + F_{\text{res,y}}^2} \]\[ F_{\text{res}} \approx 304\;\text{N} \]\[ \tan\alpha = \frac{F_{\text{res,y}}}{F_{\text{res,x}}} \]\[ \alpha \approx 81.0° \]'
    r'<p>Beide Komponenten sind positiv, der Winkel liegt darum wirklich zwischen \(0°\) und \(90°\).</p>', 'betrag(*resultierende((900*N, 0), (700*N, 75), (1100*N, 200))), arccos(resultierende((900*N, 0), (700*N, 75), (1100*N, 200))[0]/betrag(*resultierende((900*N, 0), (700*N, 75), (1100*N, 200))))'),
  t(r'Ein viertes waagrechtes Seil soll den Mast so abspannen, dass die vier Seile ihn zusammen nicht mehr zur Seite ziehen. Welche Kraft braucht es, und in welche Richtung muss das Seil führen?', r'\(F_4 \approx 304\;\text{N}\), Richtung \(261°\)',
    r'<p><strong>Ansatz:</strong> Die Summe aller vier Kräfte ist null. Das vierte Seil zieht also gleich stark wie die Resultierende der drei andern, in die Gegenrichtung.</p>\[ F_4 = F_{\text{res}} \approx 304\;\text{N} \]\[ 81.0° + 180° = 261° \]'
    r'<p>In der Praxis braucht das vierte Seil eine Vorspannung und zieht deshalb stärker. Dann nehmen auch die Kräfte in den anderen Seilen zu.</p>', 'betrag(*resultierende((900*N, 180), (700*N, 255), (1100*N, 380))), None',
    werte=dict(F_4='((900*N + 700*N*cos(75*grad) + 1100*N*cos(200*grad))**2 + (700*N*sin(75*grad) + 1100*N*sin(200*grad))**2)**0.5'),
    figur_loesung=vektoren([('1', 900, 0, LILA), ('2', *an(700, 75), LILA), ('3', *an(1100, 200), LILA), ('4', -(900 + 700 * COS(75) + 1100 * COS(200)), -(700 * SIN(75) + 1100 * SIN(200)), BERNSTEIN)], 0.13, res='null')),
 ]),

 # ── B Gleichgewicht am Punkt ─────────────────────────────────────────────────────────────────────
 dict(id='bk1', abschnitt='B', kompetenz='4.4-3, 4.4-4', stufe='kern', titel='Lampion an der Schnur', lernen='flach', figur=f_lampion(),
  auftrag=r'Ein Lampion hängt in der Mitte einer Schnur zwischen zwei Pfosten. Beide Hälften der Schnur bilden mit der Waagrechten den Winkel \(\alpha\). Die Masse der Schnur ist vernachlässigbar.', teile=[
  w(r'Die Schnur wird straffer gespannt, \(\alpha\) wird kleiner. Im Vergleich zu vorher ist die Zugkraft in der Schnur …', GROSS, 'grösser',
    r'<p>Beide Hälften müssen zusammen die Gewichtskraft nach oben aufbringen. Eine flache Schnur zieht vor allem zur Seite und nur wenig nach oben. Damit die senkrechte Komponente gleich bleibt, muss die ganze Zugkraft grösser werden.</p>',
    'vergleich(seil(5*N, 10, 10), seil(5*N, 20, 20))', figur_loesung=gleich([punkt([('G', 0, -5, ROT), ('S1', *an(2.5 / SIN(30), 150), LILA), ('S2', *an(2.5 / SIN(30), 30), LILA)], 14, titel='steiler'), punkt([('G', 0, -5, ROT), ('S1', *an(2.5 / SIN(17), 163), LILA), ('S2', *an(2.5 / SIN(17), 17), LILA)], 14, titel='flacher')])),
  w(r'Statt des Lampions wird ein doppelt so schwerer aufgehängt und die Schnur so eingestellt, dass \(\alpha\) gleich ist wie zuerst. Die Zugkraft ist dann … wie zuerst.', ('gleich gross', 'doppelt so gross', 'viermal so gross'), 'doppelt so gross',
    r'<p>Die senkrechten Komponenten müssen zusammen doppelt so gross sein. Bei gleichem Winkel wachsen alle Kräfte am Knoten im gleichen Verhältnis, also ist auch die Zugkraft doppelt so gross.</p>', 'faktor(seil(10*N, 20, 20)/seil(5*N, 20, 20))'),
 ]),

 dict(id='bk2', abschnitt='B', kompetenz='4.4-4, 4.4-3', stufe='kern', titel='Betonrohr am Kran', lernen='lampe', figur=f_betonrohr(),
  auftrag=r'Ein Betonrohr (\(850\;\text{kg}\)) hängt ruhig und waagrecht an zwei gleich langen Ketten. Jede Kette bildet mit der Waagrechten einen Winkel von \(55°\). Die Masse der Ketten ist vernachlässigbar.',
  werte=dict(m='850*kg', alpha='55*grad', F_G='850*kg*g', F_S='850*kg*g/(2*sin(55*grad))'), teile=[
  t(r'Mit welcher Kraft zieht jede Kette?', r'\(F_S \approx 5.09\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Betrachtet werden die Kräfte auf das Rohr. Aus Symmetrie ziehen beide Ketten gleich stark. Senkrecht ist die Summe der Kräfte null.</p>\[ 2 \cdot F_S \cdot \sin\alpha = m \cdot g \]\[ F_S = \frac{m \cdot g}{2 \cdot \sin\alpha} \]'
    r'\[ F_S = \frac{850\;\text{kg} \cdot 9.81\;\text{m/s}^2}{2 \cdot \sin 55°} \]\[ F_S \approx 5090\;\text{N} \approx 5.09\;\text{kN} \]<p>Jede Kette zieht mit mehr als der halben Gewichtskraft (\(4.17\;\text{kN}\)), weil ein Teil ihrer Kraft zur Seite wirkt.</p>', 'seil(850*kg*g, 55, 55)',
    figur_loesung=punkt([('G', 0, -8338.5, ROT), ('S1', *an(8338.5 / 2 / SIN(55), 125), LILA), ('S2', *an(8338.5 / 2 / SIN(55), 55), LILA)], 0.0135, winkel=[(0, 55, 22, 'α', 24)], achse=60)),
  t(r'Die Ketten dürfen höchstens mit je \(7.0\;\text{kN}\) belastet werden. Wie gross muss der Winkel zur Waagrechten mindestens sein?', r'\(\alpha \approx 36.6°\)',
    r'<p><strong>Ansatz:</strong> Gleiche Gleichung, jetzt mit der grössten erlaubten Kraft. Umrechnung:</p>\[ 7.0\;\text{kN} = 7000\;\text{N} \]\[ \sin\alpha = \frac{m \cdot g}{2 \cdot F_S} \]\[ \sin\alpha = \frac{850\;\text{kg} \cdot 9.81\;\text{m/s}^2}{2 \cdot 7000\;\text{N}} \approx 0.596 \]\[ \alpha \approx 36.6° \]'
    r'<p>Bei einem kleineren Winkel wären die Ketten überlastet. Längere Ketten stehen steiler und werden dadurch entlastet.</p>', 'arcsin(850*kg*g/2/(7.0*kN))', werte=dict(F_S='7.0*kN', alpha='arcsin(850*kg*g/(14*kN))')),
 ]),

 dict(id='bk3', abschnitt='B', kompetenz='4.4-4, 4.4-3', stufe='kern', titel='Kamera über dem Bach', lernen='lampe', figur=f_kamera(),
  auftrag=r'Für Tieraufnahmen hängt eine Kamera (\(3.2\;\text{kg}\)) an einem Seil zwischen zwei Bäumen, fest an ihrem Platz. Sie ist waagrecht gemessen \(2.4\;\text{m}\) vom linken und \(1.2\;\text{m}\) vom rechten Baum entfernt und hängt \(0.90\;\text{m}\) tiefer als die beiden gleich hohen Befestigungen. Die Masse des Seils ist vernachlässigbar.',
  werte=dict(m='3.2*kg', F_G='3.2*kg*g', alpha='arctan(0.90/2.4)', beta='arctan(0.90/1.2)', F_1='3.2*kg*g/(sin(arctan(0.9/2.4)) + cos(arctan(0.9/2.4))*0.75)', F_2='3.2*kg*g*2.4/3.6*(1.2**2 + 0.9**2)**0.5/0.9'), teile=[
  t(r'Welche Winkel bilden das linke und das rechte Seilstück mit der Waagrechten?', r'links \(\alpha \approx 20.6°\), rechts \(\beta \approx 36.9°\)',
    r'<p><strong>Ansatz:</strong> Tangens im rechtwinkligen Dreieck aus Durchhang und waagrechtem Abstand.</p>\[ \tan\alpha = \frac{0.90\;\text{m}}{2.4\;\text{m}} = 0.375 \]\[ \alpha \approx 20.6° \]\[ \tan\beta = \frac{0.90\;\text{m}}{1.2\;\text{m}} = 0.75 \]\[ \beta \approx 36.9° \]',
    'arcsin(0.90/(0.90**2 + 2.4**2)**0.5), arcsin(0.90/(0.90**2 + 1.2**2)**0.5)'),
  t(r'Wie gross sind die Kräfte in den beiden Seilstücken?', r'links \(F_1 \approx 29.8\;\text{N}\), rechts \(F_2 \approx 34.9\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Am Aufhängepunkt ist die Summe der Kräfte null, waagrecht und senkrecht.</p><p>Waagrecht:</p>\[ F_1 \cdot \cos\alpha = F_2 \cdot \cos\beta \]<p>Senkrecht:</p>\[ F_1 \cdot \sin\alpha + F_2 \cdot \sin\beta = m \cdot g \]'
    r'<p>Aus der ersten Gleichung</p>\[ F_2 = F_1 \cdot \frac{\cos\alpha}{\cos\beta} \]<p>in die zweite einsetzen und nach \(F_1\) auflösen:</p>\[ F_1 = \frac{m \cdot g}{\sin\alpha + \cos\alpha \cdot \tan\beta} \]\[ m \cdot g = 3.2\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 31.4\;\text{N} \]'
    r'\[ \sin\alpha + \cos\alpha \cdot \tan\beta \approx 1.053 \]\[ F_1 = \frac{31.4\;\text{N}}{1.053} \approx 29.8\;\text{N} \]\[ F_2 = 29.8\;\text{N} \cdot \frac{\cos 20.6°}{\cos 36.9°} \]\[ F_2 \approx 34.9\;\text{N} \]'
    r'<p>Zusammen sind die Beträge mehr als doppelt so gross wie die Gewichtskraft. Die waagrechten Komponenten heben sich auf und tragen nichts.</p>', 'seil(3.2*kg*g, 20.55605, 36.86990), seil(3.2*kg*g, 36.86990, 20.55605)',
    figur_loesung=punkt([('G', 0, -31.392, ROT), ('1', *an(31.392 * COS(36.8699) / SIN(57.42595), 180 - 20.55605), LILA), ('2', *an(31.392 * COS(20.55605) / SIN(57.42595), 36.8699), LILA)], 3.3, winkel=[(0, 36.87, 34, 'β', 17), (159.44, 180, 40, 'α', 170)], achse=76)),
  w(r'Hängt eine Last an zwei verschieden steilen Seilen, zieht immer das steilere mit der grösseren Kraft.', RF, 'Richtig',
    r'<p>Die waagrechten Komponenten sind gleich gross. Das steilere Seil braucht für dieselbe waagrechte Komponente eine grössere Kraft, denn sein Kosinus ist kleiner. Hier ist es das rechte Seilstück.</p>',
    'urteil(all(seil(10*N, a, b).v > seil(10*N, b, a).v for b in range(5, 80, 5) for a in range(b + 5, 85, 5)))'),
 ]),

 dict(id='bv1', abschnitt='B', kompetenz='4.4-4, 4.4-3', stufe='vertiefung', titel='Sandsack zur Seite ziehen', figur=f_boxsack(),
  auftrag=r'Ein Sandsack (\(30\;\text{kg}\)) hängt an einem \(2.4\;\text{m}\) langen Seil. Eine Person zieht mit einem waagrechten zweiten Seil am Ring über dem Sack, bis das obere Seil um \(25°\) von der Senkrechten abweicht, und hält ihn dort. Die Masse der Seile ist vernachlässigbar.',
  werte=dict(m='30*kg', l='2.4*m', alpha='25*grad', F='30*kg*g*tan(25*grad)', F_S='30*kg*g/cos(25*grad)', F_G='30*kg*g'), teile=[
  t(r'Mit welcher Kraft zieht die Person, und wie gross ist die Kraft im oberen Seil?', r'\(F \approx 137\;\text{N}\), \(F_S \approx 325\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Am Ring ist die Summe der Kräfte null. Der Winkel wird zur Senkrechten gemessen, darum gehört hier der Kosinus zur senkrechten Komponente.</p><p>Senkrecht:</p>\[ F_S \cdot \cos\alpha = m \cdot g \]\[ F_S = \frac{30\;\text{kg} \cdot 9.81\;\text{m/s}^2}{\cos 25°} \]\[ F_S \approx 325\;\text{N} \]'
    r'<p>Waagrecht:</p>\[ F = F_S \cdot \sin\alpha \]\[ F = 324.7\;\text{N} \cdot \sin 25° \approx 137\;\text{N} \]', '30*kg*g*tan(25*grad), ((30*kg*g)**2 + (30*kg*g*tan(25*grad))**2)**0.5',
    figur_loesung=punkt([('G', 0, -294.3, ROT), ('S', *an(294.3 / COS(25), 115), LILA), ('', 294.3 * TAN(25), 0, ORANGE)], 0.36, winkel=[(90, 115, 50, 'α', 101)])),
  t(r'Die Person kann waagrecht mit höchstens \(250\;\text{N}\) ziehen. Wie weit zur Seite, waagrecht gemessen, lässt sich der Ring so höchstens ziehen?', r'\(x \approx 1.55\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Zuerst den Winkel aus den beiden Gleichungen am Ring, dann die Strecke aus der Seillänge.</p>\[ \tan\alpha = \frac{F}{m \cdot g} \]\[ \tan\alpha = \frac{250\;\text{N}}{294.3\;\text{N}} \approx 0.849 \]\[ \alpha \approx 40.3° \]'
    r'<p>Seil, Senkrechte und waagrechte Strecke bilden ein rechtwinkliges Dreieck:</p>\[ x = l \cdot \sin\alpha \]\[ x = 2.4\;\text{m} \cdot \sin 40.3° \approx 1.55\;\text{m} \]<p>Fast die doppelte Kraft wie bei a) bringt den Sack nur gut anderthalbmal so weit zur Seite. Je schräger das Seil hängt, desto mehr Kraft kostet jeder weitere Zentimeter.</p>',
    '2.4*m*250*N/((250*N)**2 + (30*kg*g)**2)**0.5', werte=dict(F='250*N', alpha='arctan(250*N/(30*kg*g))', x='2.4*m*sin(arctan(250*N/(30*kg*g)))')),
 ]),

 dict(id='bv2', abschnitt='B', kompetenz='4.4-4, 4.4-3', stufe='vertiefung', titel='Wandhalter mit zwei Stäben', figur=f_wandhalter(),
  auftrag=r'An der Spitze eines Wandhalters hängt ein Sack mit \(120\;\text{kg}\). Stab 1 verläuft waagrecht zur Wand, Stab 2 von der Spitze schräg nach unten zur Wand. Zwischen den Stäben liegt ein Winkel von \(35°\). Alle Verbindungen sind drehbar, die Masse der Stäbe ist vernachlässigbar. Jeder Stab zieht oder drückt darum nur in seiner eigenen Richtung.',
  werte=dict(m='120*kg', alpha='35*grad', F_1='120*kg*g/tan(35*grad)', F_2='120*kg*g/sin(35*grad)', F_G='120*kg*g'), teile=[
  t(r'Wie gross sind die Kräfte in den beiden Stäben?', r'\(F_1 \approx 1.68\;\text{kN}\), \(F_2 \approx 2.05\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> An der Spitze ist die Summe der Kräfte null. Nach oben kann nur Stab 2 wirken, er drückt schräg nach rechts oben. Stab 1 zieht nach links.</p><p>Senkrecht:</p>\[ F_2 \cdot \sin\alpha = m \cdot g \]\[ F_2 = \frac{120\;\text{kg} \cdot 9.81\;\text{m/s}^2}{\sin 35°} \]\[ F_2 \approx 2052\;\text{N} \approx 2.05\;\text{kN} \]'
    r'<p>Waagrecht:</p>\[ F_1 = F_2 \cdot \cos\alpha \]\[ F_1 = 2052\;\text{N} \cdot \cos 35° \]\[ F_1 \approx 1681\;\text{N} \approx 1.68\;\text{kN} \]', '120*kg*g/tan(35*grad), ((120*kg*g)**2 + (120*kg*g/tan(35*grad))**2)**0.5',
    figur_loesung=punkt([('G', 0, -1177.2, ROT), ('1', -1177.2 / TAN(35), 0, LILA), ('2', *an(1177.2 / SIN(35), 35), BLAU)], 0.06, winkel=[(0, 35, 36, 'α', 17)], achse=70)),
  w(r'Stab 2 wird an der Wand tiefer befestigt. Stab 1 und die Spitze bleiben am selben Ort. Was geschieht mit den Kräften in den Stäben?', STABKRAFT, 'Beide werden kleiner.',
    r'<p>Der Winkel zwischen den Stäben wird grösser, Stab 2 steht steiler. Er braucht weniger Kraft für dieselbe senkrechte Komponente. Damit drückt er auch weniger zur Seite, und Stab 1 muss weniger ziehen.</p><p>Bei \(50°\) wären es noch</p>\[ F_2 = \frac{1177\;\text{N}}{\sin 50°} \approx 1537\;\text{N} \]\[ F_1 = \frac{1177\;\text{N}}{\tan 50°} \approx 988\;\text{N} \]',
    'stabkraft(120*kg*g, 35, 50)', werte=dict(F_1='120*kg*g/tan(50*grad)', F_2='120*kg*g/sin(50*grad)')),
 ]),

 # ── C Drehmoment und Hebel ───────────────────────────────────────────────────────────────────────
 dict(id='ck1', abschnitt='C', kompetenz='4.4-2', stufe='kern', titel='Welche Strecke zählt?', lernen='moment', figur=[f_hebelarm(0), f_hebelarm(1), f_hebelarm(2)],
  auftrag=r'Eine Kraft \(F\) wirkt an drei Gegenständen, die sich um D drehen können. Die gestrichelte Linie ist jeweils die Wirkungslinie. Welche Strecke ist der Hebelarm?', teile=[
  w(r'Beim Schraubenschlüssel', STRECKE, 'Strecke 2', r'<p>Der Hebelarm ist der senkrechte Abstand vom Drehpunkt zur Wirkungslinie. Nur Strecke 2 steht senkrecht auf der gestrichelten Linie. Der Weg zum Angriffspunkt (Strecke 1) wäre nur dann der Hebelarm, wenn die Kraft senkrecht zum Schlüssel zieht.</p>',
    "strecke('a')", figur_loesung=f_hebelarm(0, True)),
  w(r'Beim Pedal', STRECKE, 'Strecke 3', r'<p>Der Fuss drückt senkrecht nach unten, die Wirkungslinie ist senkrecht. Also ist der Hebelarm waagrecht. Er ist kürzer als die Tretkurbel.</p>', "strecke('b')", figur_loesung=f_hebelarm(1, True)),
  w(r'Bei der Türe', ('Strecke 1', 'Strecke 2', 'Er ist null.'), 'Er ist null.', r'<p>Die Wirkungslinie geht durch den Drehpunkt. Der Abstand ist null, also auch das Drehmoment. So fest du auch ziehst, die Türe dreht sich nicht.</p>', "strecke('c')"),
 ]),

 dict(id='ck2', abschnitt='C', kompetenz='4.4-2', stufe='kern', titel='Hebel im Alltag', lernen='hebel', figur=f_werkzeuge(),
  auftrag=r'Bei jedem Gegenstand ist der Drehpunkt D eingezeichnet, dazu die Stelle, an der die Hand wirkt, und die Stelle der Last. Liegen Hand und Last auf derselben Seite des Drehpunkts, heisst der Hebel einseitig, sonst zweiseitig. Was trifft zu?', teile=[
  w(r'Zange (ein Griff mit seiner Backe)', HEBELART, 'zweiseitig', r'<p>Der Drehpunkt liegt zwischen Draht und Hand. Die Hand hat den viel längeren Hebelarm, darum wirkt am Draht eine viel grössere Kraft.</p>', "hebelart('Zange')"),
  w(r'Flaschenöffner', HEBELART, 'einseitig', r'<p>Der Öffner stützt sich hinten auf dem Deckel ab. Deckelrand und Hand liegen beide auf derselben Seite davon, die Hand weiter aussen.</p>', "hebelart('Flaschenöffner')"),
  w(r'Ruder, das sich am Bootsrand dreht', HEBELART, 'zweiseitig', r'<p>Der Drehpunkt am Bootsrand liegt zwischen Hand und Blatt. Hier hat die Hand den kürzeren Hebelarm. Sie braucht mehr Kraft, dafür legt das Blatt einen längeren Weg zurück.</p>', "hebelart('Ruder')"),
  w(r'Locher', HEBELART, 'einseitig', r'<p>Der Drehpunkt liegt ganz hinten, Stempel und Hand liegen davor. Die Hand drückt weiter aussen als der Stempel, sie braucht weniger Kraft.</p>', "hebelart('Locher')"),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='4.4-2', stufe='kern', titel='Kurbel, Schraube, Lenkrad', lernen='moment', figur=f_kurbeln(),
  auftrag=r'Alle Kräfte wirken senkrecht zum Hebel.', teile=[
  t(r'An der Kurbel einer Store zieht die Hand \(18\;\text{cm}\) vom Drehpunkt entfernt mit \(45\;\text{N}\). Welches Drehmoment wirkt?', r'\(M = 8.1\;\text{Nm}\)',
    r'<p><strong>Ansatz:</strong> Drehmoment ist Kraft mal Hebelarm.</p>\[ M = F \cdot r \]<p>Umrechnung:</p>\[ 18\;\text{cm} = 0.18\;\text{m} \]\[ M = 45\;\text{N} \cdot 0.18\;\text{m} = 8.1\;\text{Nm} \]', '45*N*18*cm', werte=dict(F='45*N', r='18*cm', M='45*N*18*cm')),
  t(r'Eine Schraube am Velolenker darf mit höchstens \(5.0\;\text{Nm}\) angezogen werden. Mit welcher Kraft darfst du \(16\;\text{cm}\) vom Drehpunkt entfernt höchstens ziehen?', r'\(F \approx 31\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Nach der Kraft umstellen.</p>\[ F = \frac{M}{r} \]\[ F = \frac{5.0\;\text{Nm}}{0.16\;\text{m}} \approx 31.3\;\text{N} \]<p>Abgerundet sind es \(31\;\text{N}\), weil \(5.0\;\text{Nm}\) die Grenze ist. Das ist etwa die Gewichtskraft von \(3\;\text{kg}\). Mit einem langen Schlüssel ist eine kleine Schraube schnell überdreht.</p>', '5.0*Nm/(16*cm)', werte=dict(M='5.0*Nm', r='16*cm', F='5.0*Nm/(16*cm)')),
  t(r'An einem Lenkrad zieht die eine Hand links nach unten und die andere rechts nach oben, beide mit \(12\;\text{N}\) und \(19\;\text{cm}\) von der Achse entfernt. Wie gross ist das gesamte Drehmoment?', r'\(M = 4.56\;\text{Nm}\)',
    r'<p><strong>Ansatz:</strong> Beide Kräfte drehen das Lenkrad im Gegenuhrzeigersinn. Ihre Drehmomente haben dasselbe Vorzeichen und werden addiert.</p>\[ M = 2 \cdot F \cdot r \]\[ M = 2 \cdot 12\;\text{N} \cdot 0.19\;\text{m} = 4.56\;\text{Nm} \]'
    r'<p>Die Summe der beiden Kräfte ist null, die Summe der Drehmomente aber nicht. Darum braucht das Gleichgewicht zwei Bedingungen.</p>', '12*N*2*19*cm', werte=dict(F='12*N', r='19*cm', M='2*12*N*19*cm')),
 ]),

 dict(id='ck4', abschnitt='C', kompetenz='4.4-2', stufe='kern', titel='Baum umziehen', lernen='moment', figur=f_baum_ziehen(),
  auftrag=r'Ein kranker Baum soll in eine bestimmte Richtung fallen. In \(5.0\;\text{m}\) Höhe ist ein Seil befestigt, das mit dem Stamm einen Winkel von \(55°\) bildet. Die Winde zieht mit \(2.4\;\text{kN}\). Drehpunkt D ist der Fuss des Stamms.',
  werte=dict(l='5.0*m', alpha='55*grad', F_S='2.4*kN', r='5.0*m*sin(55*grad)', M='2.4*kN*5.0*m*sin(55*grad)'), teile=[
  t(r'Wie lang ist der Hebelarm der Seilkraft?', r'\(r \approx 4.10\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Das Lot vom Drehpunkt auf das Seil, das Seil und der Stamm bilden ein rechtwinkliges Dreieck. Der Stamm ist die Hypotenuse, der Hebelarm liegt dem Winkel gegenüber.</p>\[ r = l \cdot \sin\alpha \]\[ r = 5.0\;\text{m} \cdot \sin 55° \approx 4.10\;\text{m} \]', '5.0*m*(1 - cos(55*grad)**2)**0.5',
    figur_loesung=bild_baum()),
  t(r'Welches Drehmoment übt das Seil auf den Baum aus?', r'\(M \approx 9.83\;\text{kNm}\)',
    r'<p><strong>Ansatz:</strong> Kraft mal Hebelarm. Umrechnung:</p>\[ 2.4\;\text{kN} = 2400\;\text{N} \]\[ M = F_S \cdot r \]\[ M = 2400\;\text{N} \cdot 4.096\;\text{m} \]\[ M \approx 9830\;\text{Nm} \approx 9.83\;\text{kNm} \]'
    r'<p>Anderer Weg: Nur die waagrechte Komponente der Seilkraft dreht, sie hat den Hebelarm \(5.0\;\text{m}\). Die senkrechte Komponente zieht genau auf D zu.</p>', '2.4*kN*sin(55*grad)*5.0*m'),
  w(r'Die Winde wird weiter vom Baum entfernt aufgestellt und zieht gleich stark. Im Vergleich zu vorher ist das Drehmoment …', GROSS, 'grösser',
    r'<p>Der Winkel zwischen Seil und Stamm wird grösser und nähert sich 90 Grad. Der Hebelarm wächst dabei gegen die ganze Höhe der Befestigung.</p>', 'vergleich(2.4*kN*5.0*m*sin(arctan(9/5)), 2.4*kN*5.0*m*sin(55*grad))'),
 ]),

 dict(id='ck5', abschnitt='C', kompetenz='4.4-5, 4.4-2', stufe='kern', titel='Zu dritt auf der Wippe', lernen='hebel', figur=f_wippe(),
  auftrag=r'Lea (\(34\;\text{kg}\)) sitzt \(1.60\;\text{m}\) links von der Achse einer Wippe, Noah (\(22\;\text{kg}\)) \(0.90\;\text{m}\) links davon. Ihre Tante (\(64\;\text{kg}\)) setzt sich auf die rechte Seite. Der Balken ist in der Mitte gelagert, seine Masse ist vernachlässigbar.',
  werte=dict(m_1='34*kg', r_1='1.60*m', m_2='22*kg', r_2='0.90*m', m_3='64*kg', r_3='(34*1.6 + 22*0.9)/64*m', F_D='120*kg*g'), teile=[
  t(r'Wie weit von der Achse muss sich die Tante setzen, damit die Wippe waagrecht im Gleichgewicht ist?', r'\(r_3 \approx 1.16\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Die Drehmomente links herum und rechts herum sind gleich gross. Lea hat den Index 1, Noah 2, die Tante 3.</p>\[ m_1 g \cdot r_1 + m_2 g \cdot r_2 = m_3 g \cdot r_3 \]<p>\(g\) kürzt sich weg.</p>'.replace('m_1 g', r'm_1 \cdot g').replace('m_2 g', r'm_2 \cdot g').replace('m_3 g', r'm_3 \cdot g')
    + r'\[ r_3 = \frac{m_1 \cdot r_1 + m_2 \cdot r_2}{m_3} \]\[ m_1 \cdot r_1 = 34\;\text{kg} \cdot 1.60\;\text{m} = 54.4\;\text{kg} \cdot \text{m} \]\[ m_2 \cdot r_2 = 22\;\text{kg} \cdot 0.90\;\text{m} = 19.8\;\text{kg} \cdot \text{m} \]\[ r_3 = \frac{74.2\;\text{kg} \cdot \text{m}}{64\;\text{kg}} \approx 1.16\;\text{m} \]',
    '34*kg/(64*kg)*1.60*m + 22*kg/(64*kg)*0.90*m',
    figur_loesung=benannt(hebel(3.4, [('1', 0.1, 0, -34 * G, ROT), ('2', 0.8, 0, -22 * G, ROT), ('3', 1.7 + 74.2 / 64, 0, -64 * G, ROT), ('D', 1.7, 0, 120 * G, BLAU)], 84, 0.085, masse=[(0.8, 1.7, '0.90 m'), (0.1, 1.7, '1.60 m', 1), (1.7, 1.7 + 74.2 / 64, 'RX')], dreh=1.7, alt='Wippe, freigeschnitten'), ('RX', 'r', '3'))),
  t(r'Mit welcher Kraft stützt die Achse den Balken?', r'\(F_D \approx 1.18\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Die Summe der Kräfte ist null. Die Achse trägt alle drei.</p>\[ F_D = (m_1 + m_2 + m_3) \cdot g \]\[ F_D = 120\;\text{kg} \cdot 9.81\;\text{m/s}^2 \]\[ F_D \approx 1177\;\text{N} \approx 1.18\;\text{kN} \]'
    r'<p>In der Momentengleichung kommt diese Kraft nicht vor: Sie greift am Drehpunkt an, ihr Hebelarm ist null.</p>', '34*kg*g + 22*kg*g + 64*kg*g'),
  w(r'Noah rückt näher zu Lea, die andern bleiben sitzen. Wohin kippt die Wippe?', ('nach links', 'nach rechts', 'gar nicht'), 'nach links',
    r'<p>Noahs Gewichtskraft bleibt gleich, aber ihr Hebelarm wird länger. Das Drehmoment auf der linken Seite überwiegt.</p>', 'seite(34*kg*g*1.60*m, 22*kg*g*1.20*m, -(34*kg*g*1.60*m + 22*kg*g*0.90*m))'),
 ]),

 dict(id='ck6', abschnitt='C', kompetenz='4.4-5, 4.4-2', stufe='kern', titel='Barriere am Parkplatz', lernen='hebel', figur=f_barriere(),
  auftrag=r'Der Arm einer Barriere ist \(4.20\;\text{m}\) lang, überall gleich dick und hat eine Masse von \(14\;\text{kg}\). Er dreht sich um D, \(0.60\;\text{m}\) vom linken Ende entfernt. Auf der linken Seite sitzt \(0.40\;\text{m}\) von D entfernt ein Gegengewicht. Die Reibung im Drehpunkt ist vernachlässigbar.',
  werte=dict(m_Arm='14*kg', r_Arm='4.20*m/2 - 0.60*m', r_Gegen='0.40*m'), teile=[
  t(r'Wie weit vom Drehpunkt entfernt liegt der Schwerpunkt des Arms?', r'\(r_{\text{Arm}} = 1.50\;\text{m}\), rechts von D',
    r'<p><strong>Ansatz:</strong> Der Schwerpunkt eines gleichmässigen Balkens liegt in seiner Mitte.</p>\[ \frac{4.20\;\text{m}}{2} = 2.10\;\text{m} \]<p>Das ist der Abstand vom linken Ende. Vom Drehpunkt aus sind es</p>\[ r_{\text{Arm}} = 2.10\;\text{m} - 0.60\;\text{m} = 1.50\;\text{m} \]', '(4.20*m - 0.60*m - 0.60*m)/2'),
  t(r'Welche Masse muss das Gegengewicht haben, damit der Arm waagrecht schwebt?', r'\(m_{\text{Gegen}} = 52.5\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Drehmomente um D links und rechts gleich gross. Der Index Gegen steht für das Gegengewicht.</p>\[ m_{\text{Gegen}} \cdot g \cdot r_{\text{Gegen}} = m_{\text{Arm}} \cdot g \cdot r_{\text{Arm}} \]\[ m_{\text{Gegen}} = m_{\text{Arm}} \cdot \frac{r_{\text{Arm}}}{r_{\text{Gegen}}} \]\[ m_{\text{Gegen}} = 14\;\text{kg} \cdot \frac{1.50\;\text{m}}{0.40\;\text{m}} = 52.5\;\text{kg} \]',
    '14*kg*((4.20*m - 0.60*m)**2 - (0.60*m)**2)/(2*4.20*m)/(0.40*m)', werte=dict(m_Gegen='14*1.5/0.4*kg'),
    figur_loesung=hebel(4.2, [('Gegen', 0.2, 0, -52.5 * G, ROT, 'l'), ('G', 2.1, 0, -14 * G, ROT), ('D', 0.6, 0, 66.5 * G, BLAU)], 66, 0.16, masse=[(0.6, 2.1, '1.50 m'), (0.2, 0.6, '0.40 m', 1)], dreh=0.6, alt='Barriere, freigeschnitten')),
  t(r'Eingebaut wird ein Gegengewicht mit \(45\;\text{kg}\), damit die Barriere von selbst geschlossen bleibt. Mit welcher Kraft musst du ganz rechts mindestens senkrecht nach oben ziehen, um sie zu öffnen?', r'\(F \approx 8.18\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall liegt der Arm rechts gerade nicht mehr auf. Kraft und Gegengewicht halten zusammen dem Arm das Gleichgewicht. Der Hebelarm der Kraft ist \(3.60\;\text{m}\).</p>\[ F \cdot r + m_{\text{Gegen}} \cdot g \cdot r_{\text{Gegen}} = m_{\text{Arm}} \cdot g \cdot r_{\text{Arm}} \]\[ F = \frac{(m_{\text{Arm}} \cdot r_{\text{Arm}} - m_{\text{Gegen}} \cdot r_{\text{Gegen}}) \cdot g}{r} \]'
    r'\[ m_{\text{Arm}} \cdot r_{\text{Arm}} = 21\;\text{kg} \cdot \text{m} \]\[ m_{\text{Gegen}} \cdot r_{\text{Gegen}} = 18\;\text{kg} \cdot \text{m} \]\[ F = \frac{3\;\text{kg} \cdot \text{m} \cdot 9.81\;\text{m/s}^2}{3.60\;\text{m}} \approx 8.18\;\text{N} \]<p>Die Kraft ist im Vergleich zu den andern so klein, dass sie in der Skizze von b) kaum sichtbar wäre. Ohne Gegengewicht wären es über \(57\;\text{N}\).</p>', '(14*kg*(4.20*m/2 - 0.60*m) - 45*kg*0.40*m)*g/(4.20*m - 0.60*m)',
    werte=dict(m_Gegen='45*kg', r='4.20*m - 0.60*m', F='3*kg*m*g/(3.6*m)')),
 ]),

 dict(id='ck7', abschnitt='C', kompetenz='4.4-5, 4.4-3', stufe='kern', titel='Klappbrücke im Theater', lernen='ausleger', figur=f_klappbruecke(),
  auftrag=r'Eine \(3.0\;\text{m}\) lange Klappbrücke (\(24\;\text{kg}\)) ist links bei D drehbar befestigt. Darauf steht eine Kiste (\(40\;\text{kg}\)), ihr Schwerpunkt ist waagrecht \(2.75\;\text{m}\) von D entfernt. In \(2.0\;\text{m}\) Abstand von D sitzt eine lose Rolle auf der Brücke. Das Seil ist an der Decke befestigt, läuft unter der losen Rolle durch und senkrecht hinauf zu einer festen Rolle. Die Person hält die Brücke damit waagrecht. Reibung und Masse des Seils sind vernachlässigbar.',
  werte=dict(m_Brücke='24*kg', m_Kiste='40*kg', r='2.0*m', F_Rolle='73*kg*g', M_Brücke='24*kg*g*1.5*m', M_Kiste='40*kg*g*2.75*m'), teile=[
  t(r'Mit welcher Kraft muss die lose Rolle die Brücke nach oben ziehen?', r'\(F_{\text{Rolle}} \approx 716\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Betrachtet wird die Brücke. Die Drehmomente um D sind links herum und rechts herum gleich gross. Der Schwerpunkt der Brücke liegt in ihrer Mitte, \(1.5\;\text{m}\) von D.</p>'
    r'\[ F_{\text{Rolle}} \cdot r = M_{\text{Brücke}} + M_{\text{Kiste}} \]\[ M_{\text{Brücke}} = 24\;\text{kg} \cdot g \cdot 1.5\;\text{m} \approx 353\;\text{Nm} \]\[ M_{\text{Kiste}} = 40\;\text{kg} \cdot g \cdot 2.75\;\text{m} \approx 1079\;\text{Nm} \]\[ F_{\text{Rolle}} = \frac{353\;\text{Nm} + 1079\;\text{Nm}}{2.0\;\text{m}} \]\[ F_{\text{Rolle}} \approx 716\;\text{N} \]',
    '(24*kg + 40*kg)*g - lager(0*m, 2.0*m, (3.0*m/2, 24*kg*g), (2.75*m, 40*kg*g))[0]',
    figur_loesung=hebel(3.0, [('G', 1.5, 0, -24 * G, ROT, 'l'), ('Kiste', 2.75, 0, -40 * G, ROT), ('Rolle', 2.0, 0, 73 * G, LILA), ('D', 0, 0, -9 * G, BLAU, 'l')], 84, 0.14, masse=[(0, 1.5, '1.5 m'), (0, 2.0, '2.0 m', 1), (0, 2.75, '2.75 m', 2)], alt='Klappbrücke, freigeschnitten')),
  t(r'Die lose Rolle hat eine Masse von \(5.0\;\text{kg}\). Mit welcher Kraft zieht die Person am Seil?', r'\(F_S \approx 383\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Betrachtet wird jetzt die Rolle. Im ganzen Seil ist die Zugkraft gleich gross, zwei Seilstücke ziehen die Rolle nach oben. Nach unten wirken ihre Gewichtskraft \(F_G\) und die Kraft der Brücke. Nach dem Wechselwirkungsgesetz ist diese gleich gross wie die Kraft aus Teil a).</p>\[ 2 \cdot F_S = F_{\text{Rolle}} + F_G \]\[ F_G = 5.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 49\;\text{N} \]\[ F_S = \frac{716\;\text{N} + 49\;\text{N}}{2} \]\[ F_S \approx 383\;\text{N} \]',
    '(24*kg*g*3.0*m/2 + 40*kg*g*2.75*m)/(2.0*m)/2 + 5.0*kg*g/2', werte=dict(F_S='(24*1.5 + 40*2.75 + 10)*kg*g/(2*2)', F_G='5.0*kg*g'), figur_loesung=bild_rolle()),
  t(r'Die Person kann höchstens mit \(350\;\text{N}\) ziehen. Wie weit von D entfernt darf der Schwerpunkt der Kiste dann höchstens sein?', r'\(x \approx 2.4\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Den Weg rückwärts gehen: zuerst die Kraft der Rolle auf die Brücke, dann das Drehmoment, das für die Kiste bleibt.</p>\[ F_{\text{Rolle}} = 2 \cdot F_S - F_G \]\[ F_{\text{Rolle}} = 700\;\text{N} - 49\;\text{N} = 651\;\text{N} \]\[ M_{\text{Kiste}} = F_{\text{Rolle}} \cdot r - M_{\text{Brücke}} \]\[ M_{\text{Kiste}} = 1302\;\text{Nm} - 353\;\text{Nm} = 949\;\text{Nm} \]'
    r'\[ x = \frac{M_{\text{Kiste}}}{m_{\text{Kiste}} \cdot g} \]\[ x = \frac{949\;\text{Nm}}{392\;\text{N}} \approx 2.42\;\text{m} \]<p>Abgerundet sind es \(2.4\;\text{m}\), weil die Person nicht stärker ziehen kann.</p>',
    '((2*350*N - 5.0*kg*g)*2.0*m - 24*kg*g*3.0*m/2)/(40*kg*g)', werte=dict(F_S='350*N', F_G='5.0*kg*g', F_Rolle='700*N - 5.0*kg*g', M_Kiste='(700*N - 5.0*kg*g)*2.0*m - 24*kg*g*1.5*m', x='((700*N - 5.0*kg*g)*2.0*m - 24*kg*g*1.5*m)/(40*kg*g)')),
 ]),

 dict(id='cv1', abschnitt='C', kompetenz='4.4-2, 4.4-5', stufe='vertiefung', titel='Klemme mit Fusspedal', figur=f_pedalhebel(),
  auftrag=r'Ein Winkelhebel dreht sich um D. Der waagrechte Arm mit dem Pedal ist \(24\;\text{cm}\) lang, der senkrechte Arm \(8.0\;\text{cm}\). Am senkrechten Arm greift eine waagrechte Zugstange an, die eine Klemme spannt. Der Fuss drückt mit \(150\;\text{N}\). Die Gewichtskraft des Hebels ist vernachlässigbar.',
  werte=dict(F_Fuss='150*N', r_1='8.0*cm', r_2='24*cm', l='24*cm', F_Zug='450*N'), teile=[
  t(r'Der Fuss drückt senkrecht nach unten. Mit welcher Kraft zieht die Zugstange am Hebel?', r'\(F_{\text{Zug}} = 450\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Drehmomente um D gleich gross. Beide Kräfte stehen senkrecht zu ihrem Arm, die Hebelarme sind die Längen der Arme.</p>\[ F_{\text{Zug}} \cdot r_1 = F_{\text{Fuss}} \cdot r_2 \]\[ F_{\text{Zug}} = F_{\text{Fuss}} \cdot \frac{r_2}{r_1} \]\[ F_{\text{Zug}} = 150\;\text{N} \cdot \frac{24\;\text{cm}}{8.0\;\text{cm}} = 450\;\text{N} \]'
    r'<p>Im Quotienten kürzen sich die Zentimeter, eine Umrechnung ist nicht nötig.</p>', '150*N*24*cm/(8.0*cm)', figur_loesung=bild_pedal()),
  t(r'Jetzt drückt der Fuss mit gleicher Kraft schräg, unter \(70°\) zum Pedalarm. Wie gross ist die Zugkraft jetzt?', r'\(F_{\text{Zug}} \approx 423\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Der Hebelarm der Fusskraft ist jetzt kürzer als der Pedalarm \(l\).</p>\[ r_2 = l \cdot \sin\alpha \]\[ r_2 = 24\;\text{cm} \cdot \sin 70° \approx 22.6\;\text{cm} \]\[ F_{\text{Zug}} = 150\;\text{N} \cdot \frac{22.55\;\text{cm}}{8.0\;\text{cm}} \]\[ F_{\text{Zug}} \approx 423\;\text{N} \]'
    r'<p>Die \(20°\) Abweichung kosten nur etwa \(6\;\%\) der Kraft.</p>', '150*N*(1 - cos(70*grad)**2)**0.5*24*cm/(8.0*cm)', werte=dict(alpha='70*grad', r_2='24*cm*sin(70*grad)', F_Zug='150*N*3*sin(70*grad)'), figur_loesung=bild_pedal(True)),
 ]),

 dict(id='cv2', abschnitt='C', kompetenz='4.4-5, 4.4-2', stufe='vertiefung', titel='Bodenluke offen halten', figur=f_luke(),
  auftrag=r'Eine rechteckige Bodenluke (\(18\;\text{kg}\)) ist links bei D drehbar befestigt. Eine Person hält sie an der äusseren Kante unter \(\beta = 35°\) offen. Der Schwerpunkt liegt in der Mitte der Luke, die Reibung im Scharnier ist vernachlässigbar. Die Länge \(l\) der Luke ist nicht bekannt.',
  werte=dict(m='18*kg', beta='35*grad', l='1.0*m', F_Hand='18*kg*g*cos(35*grad)/2'), probe=['l'], teile=[
  t(r'Welche Kraft braucht die Person, wenn sie senkrecht zur Luke drückt?', r'\(F_{\text{Hand}} \approx 72.3\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Drehmomente um D gleich gross. Der Hebelarm der Person ist die ganze Länge \(l\). Die Gewichtskraft greift in der Mitte an und wirkt senkrecht nach unten, ihr Hebelarm ist waagrecht.</p>\[ F_{\text{Hand}} \cdot l = m \cdot g \cdot \frac{l}{2} \cdot \cos\beta \]<p>Die Länge kürzt sich weg.</p>'
    r'\[ F_{\text{Hand}} = \frac{m \cdot g \cdot \cos\beta}{2} \]\[ F_{\text{Hand}} = \frac{18\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \cos 35°}{2} \]\[ F_{\text{Hand}} \approx 72.3\;\text{N} \]', '18*kg*g*(0.5*(1 - sin(35*grad)**2)**0.5)/1.0', figur_loesung=bild_luke()),
  t(r'Welche Kraft braucht sie, wenn sie waagrecht nach links drückt?', r'\(F_{\text{Hand}} \approx 126\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Die Wirkungslinie der Kraft verläuft jetzt waagrecht. Ihr Hebelarm ist die Höhe der Kante über D.</p>\[ F_{\text{Hand}} \cdot l \cdot \sin\beta = m \cdot g \cdot \frac{l}{2} \cdot \cos\beta \]\[ F_{\text{Hand}} = \frac{m \cdot g}{2 \cdot \tan\beta} \]\[ F_{\text{Hand}} = \frac{18\;\text{kg} \cdot 9.81\;\text{m/s}^2}{2 \cdot \tan 35°} \]\[ F_{\text{Hand}} \approx 126\;\text{N} \]'
    r'<p>Senkrecht zur Luke ist die Kraft am kleinsten, weil der Hebelarm dann am längsten ist. Je flacher die Luke liegt, desto ungünstiger wird es, waagrecht zu drücken.</p>', '18*kg*g*(0.5*(1 - sin(35*grad)**2)**0.5)/(1.0*sin(35*grad))', werte=dict(F_Hand='18*kg*g/(2*tan(35*grad))'), figur_loesung=bild_luke(True)),
 ]),

 # ── D Auflagerkräfte ─────────────────────────────────────────────────────────────────────────────
 dict(id='dk1', abschnitt='D', kompetenz='4.4-5, 4.4-4', stufe='kern', titel='Bahre zu zweit tragen', lernen='lager', figur=f_bahre(),
  auftrag=r'Zwei Personen tragen eine Bahre waagrecht. Ihre Hände sind \(2.20\;\text{m}\) voneinander entfernt. Der Schwerpunkt des Patienten (\(75\;\text{kg}\)) liegt \(0.90\;\text{m}\) von Person A entfernt. Die leere Bahre hat \(12\;\text{kg}\), ihr Schwerpunkt liegt in der Mitte zwischen den beiden.',
  werte=dict(m_Patient='75*kg', m_Bahre='12*kg', M_Patient='75*kg*g*0.90*m', M_Bahre='12*kg*g*1.10*m', l='2.20*m', F_B='(75*0.9 + 12*1.1)/2.2*kg*g', F_A='87*kg*g - (75*0.9 + 12*1.1)/2.2*kg*g'), teile=[
  w(r'Wer trägt mehr?', ('Person A', 'Person B', 'beide gleich viel'), 'Person A',
    r'<p>Der Schwerpunkt des Patienten liegt näher bei A. Wer näher bei der Last steht, trägt den grösseren Teil.</p>', "{'grösser': 'Person A', 'kleiner': 'Person B'}.get(vergleich(*lager(0*m, 2.20*m, (0.90*m, 75*kg*g), (1.10*m, 12*kg*g))), 'beide gleich viel')"),
  t(r'Mit welcher Kraft hebt jede Person?', r'\(F_A \approx 494\;\text{N}\), \(F_B \approx 360\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Drehpunkt bei A, dann fällt \(F_A\) aus der Momentengleichung. Die Hebelarme sind die Abstände von A, die Bahre greift in der Mitte an, bei \(1.10\;\text{m}\).</p>\[ F_B \cdot l = M_{\text{Patient}} + M_{\text{Bahre}} \]'
    r'<p>Drehmomente der beiden Lasten:</p>\[ M_{\text{Patient}} = 75\;\text{kg} \cdot g \cdot 0.90\;\text{m} \approx 662.2\;\text{Nm} \]\[ M_{\text{Bahre}} = 12\;\text{kg} \cdot g \cdot 1.10\;\text{m} \approx 129.5\;\text{Nm} \]\[ F_B = \frac{662.2\;\text{Nm} + 129.5\;\text{Nm}}{2.20\;\text{m}} \]\[ F_B \approx 360\;\text{N} \]'
    r'<p>Die Summe der Kräfte ist null:</p>\[ F_A = (m_{\text{Patient}} + m_{\text{Bahre}}) \cdot g - F_B \]\[ F_A = 853.5\;\text{N} - 359.9\;\text{N} \approx 494\;\text{N} \]<p>Kontrolle: Du kannst auch B als Drehpunkt nehmen und so \(F_A\) direkt berechnen.</p>',
    'lager(0*m, 2.20*m, (0.90*m, 75*kg*g), (2.20*m/2, 12*kg*g))',
    figur_loesung=hebel(2.2, [('A', 0, 0, 87 * G - 80.7 * G / 2.2, BLAU, 'l'), ('B', 2.2, 0, 80.7 * G / 2.2, BLAU), ('Patient', 0.9, 0, -75 * G, ROT, 'l'), ('G', 1.1, 0, -12 * G, ROT)], 118, 0.17, masse=[(0, 0.9, '0.90 m'), (0, 1.1, '1.10 m', 1), (0, 2.2, '2.20 m', 2)], alt='Bahre, freigeschnitten')),
 ]),

 dict(id='dk2', abschnitt='D', kompetenz='4.4-5, 4.4-3', stufe='kern', titel='Über den Steg', lernen='lager', figur=f_steg(),
  auftrag=r'Ein gleichmässiger Steg liegt mit seinen Enden auf zwei Sockeln A und B. Eine Person geht langsam von der Mitte nach rechts zu B. Die Sockel drücken mit den Kräften \(F_A\) und \(F_B\) nach oben. Was geschieht mit diesen Kräften?', teile=[
  w(r'Die Person steht in der Mitte. Im Vergleich zu \(F_B\) ist \(F_A\) …', GROSS, 'gleich gross', r'<p>Steg und Person haben ihren Schwerpunkt beide in der Mitte. Beide Sockel sind gleich weit davon entfernt und tragen je die Hälfte.</p>', 'vergleich(*lager(0, 3, (1.5, 400*N), (1.5, 700*N)))'),
  w(r'Sie steht kurz vor B. Im Vergleich zu vorher ist \(F_A\) …', GROSS, 'kleiner', r'<p>Nimm B als Drehpunkt. Die Gewichtskraft der Person hat jetzt einen kürzeren Hebelarm, also braucht es bei A weniger Kraft. Ganz null wird \(F_A\) nicht, denn A trägt immer noch den halben Steg.</p>',
    'vergleich(lager(0, 3, (1.5, 400*N), (2.7, 700*N))[0], lager(0, 3, (1.5, 400*N), (1.5, 700*N))[0])'),
  w(r'Im Vergleich zu vorher ist die Summe \(F_A + F_B\) kurz vor B …', GROSS, 'gleich gross', r'<p>Zusammen tragen die Sockel immer die ganze Gewichtskraft von Steg und Person. Verschoben wird nur, wie sie sich verteilt.</p>',
    'vergleich(sum(lager(0, 3, (1.5, 400*N), (2.7, 700*N)), 0*N), sum(lager(0, 3, (1.5, 400*N), (1.5, 700*N)), 0*N))', werte=dict(F_A='550*N', F_B='550*N')),
 ], probe=['F_A', 'F_B']),

 dict(id='dk3', abschnitt='D', kompetenz='4.4-5, 4.4-3', stufe='kern', titel='Bühnenelement tragen', lernen='lager', figur=f_buehne(),
  auftrag=r'Ein \(3.0\;\text{m}\) langes Bühnenelement (\(45\;\text{kg}\)) liegt mit dem linken Ende bei A auf einer Laderampe. Darauf ist eine Lautsprecherbox (\(25\;\text{kg}\)) festgezurrt, ihr Schwerpunkt ist waagrecht \(2.4\;\text{m}\) von A entfernt. Nina steht ganz am rechten Ende, Jan \(1.8\;\text{m}\) von A entfernt. Das Element wird waagrecht gehalten, alle Kräfte wirken senkrecht.',
  werte=dict(m_Element='45*kg', m_Box='25*kg', l='3.0*m', M_Element='45*kg*g*1.5*m', M_Box='25*kg*g*2.4*m'), teile=[
  t(r'Zuerst hebt nur Nina. Welche Kraft braucht sie?', r'\(F \approx 417\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Drehpunkt bei A. Der Schwerpunkt des Elements liegt in seiner Mitte, \(1.5\;\text{m}\) von A.</p>\[ F \cdot l = M_{\text{Element}} + M_{\text{Box}} \]\[ M_{\text{Element}} = 45\;\text{kg} \cdot g \cdot 1.5\;\text{m} \approx 662\;\text{Nm} \]\[ M_{\text{Box}} = 25\;\text{kg} \cdot g \cdot 2.4\;\text{m} \approx 589\;\text{Nm} \]'
    r'\[ F = \frac{662\;\text{Nm} + 589\;\text{Nm}}{3.0\;\text{m}} \approx 417\;\text{N} \]', 'lager(0*m, 3.0*m, (3.0*m/2, 45*kg*g), (2.4*m, 25*kg*g))[1]', werte=dict(F='127.5/3*kg*g'),
    figur_loesung=hebel(3.0, [('A', 0, 0, 27.5 * G, BLAU, 'l'), ('G', 1.5, 0, -45 * G, ROT, 'l'), ('Box', 2.4, 0, -25 * G, ROT), ('', 3.0, 0, 42.5 * G, ORANGE)], 88, 0.2, masse=[(0, 1.5, '1.5 m'), (0, 2.4, '2.4 m', 1), (0, 3.0, '3.0 m', 2)], alt='Bühnenelement, nur Nina hebt')),
  t(r'Nun hebt auch Jan, beide mit der gleichen Kraft. Wie gross ist diese Kraft?', r'\(F \approx 261\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Wieder Drehmomente um A. Beide Personen drehen im Gegenuhrzeigersinn, jede mit ihrem eigenen Hebelarm.</p>\[ F \cdot 3.0\;\text{m} + F \cdot 1.8\;\text{m} = 1251\;\text{Nm} \]\[ F \cdot 4.8\;\text{m} = 1251\;\text{Nm} \]\[ F = \frac{1251\;\text{Nm}}{4.8\;\text{m}} \approx 261\;\text{N} \]'
    r'<p>Das ist mehr als die Hälfte von \(417\;\text{N}\), denn Jan steht näher bei A und hat den kürzeren Hebelarm.</p>',
    '((45*kg + 25*kg)*g*3.0*m - (45*kg*3.0*m/2 + 25*kg*(3.0*m - 2.4*m))*g)/(2*3.0*m - (3.0*m - 1.8*m))', werte=dict(F='127.5/4.8*kg*g'),
    figur_loesung=hebel(3.0, [('A', 0, 0, (70 - 2 * 127.5 / 4.8) * G, BLAU, 'l'), ('G', 1.5, 0, -45 * G, ROT, 'l'), ('Box', 2.4, 0, -25 * G, ROT), ('', 1.8, 0, 127.5 / 4.8 * G, ORANGE, 'l'), ('', 3.0, 0, 127.5 / 4.8 * G, ORANGE)], 88, 0.2, masse=[(0, 1.5, '1.5 m'), (0, 1.8, '1.8 m', 1), (0, 2.4, '2.4 m', 2), (0, 3.0, '3.0 m', 3)], alt='Bühnenelement, freigeschnitten')),
  w(r'Wie verändert sich die Auflagerkraft bei A, wenn Jan mithilft? Sie wird …', ('grösser', 'kleiner', 'nicht anders'), 'kleiner',
    r'<p><strong>Ansatz:</strong> Die Summe der Kräfte ist null. A trägt, was die Personen nicht tragen.</p><p>Nina allein:</p>\[ 686.7\;\text{N} - 416.9\;\text{N} \approx 270\;\text{N} \]<p>Beide zusammen:</p>\[ 686.7\;\text{N} - 521.2\;\text{N} \approx 166\;\text{N} \]<p>Zu zweit heben sie zusammen mehr als Nina allein, also bleibt für A weniger.</p>',
    'vergleich((45 + 25 - 2*127.5/4.8)*kg*g, lager(0*m, 3.0*m, (3.0*m/2, 45*kg*g), (2.4*m, 25*kg*g))[0])'),
 ]),

 dict(id='dk4', abschnitt='D', kompetenz='4.4-5', stufe='kern', titel='Tischplatte auf zwei Böcken', lernen='brett', figur=f_festtisch(),
  auftrag=r'Eine \(2.20\;\text{m}\) lange Tischplatte (\(24\;\text{kg}\)) liegt lose auf zwei Böcken A und B. Die Böcke stehen \(1.40\;\text{m}\) auseinander, die Platte ragt auf beiden Seiten gleich weit darüber hinaus. Auf dem rechten Ende steht ein Harass (\(14\;\text{kg}\)), sein Schwerpunkt ist waagrecht \(0.25\;\text{m}\) von B entfernt.',
  werte=dict(m_Platte='24*kg', m_Harass='14*kg', M_Platte='24*kg*g*0.70*m', M_Harass='14*kg*g*0.25*m', l='1.40*m', F_A='(24*0.7 - 14*0.25)/1.4*kg*g', F_B='38*kg*g - (24*0.7 - 14*0.25)/1.4*kg*g'), teile=[
  t(r'Wie gross sind die Auflagerkräfte bei A und B?', r'\(F_A \approx 93.2\;\text{N}\), \(F_B \approx 280\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Drehpunkt bei B. Der Schwerpunkt der Platte liegt \(0.70\;\text{m}\) links davon und dreht im Gegenuhrzeigersinn. \(F_A\) und der Harass drehen im Uhrzeigersinn.</p>\[ F_A \cdot l + M_{\text{Harass}} = M_{\text{Platte}} \]'
    r'\[ M_{\text{Platte}} = 24\;\text{kg} \cdot g \cdot 0.70\;\text{m} \approx 164.8\;\text{Nm} \]\[ M_{\text{Harass}} = 14\;\text{kg} \cdot g \cdot 0.25\;\text{m} \approx 34.3\;\text{Nm} \]\[ F_A = \frac{164.8\;\text{Nm} - 34.3\;\text{Nm}}{1.40\;\text{m}} \]\[ F_A \approx 93.2\;\text{N} \]<p>Summe der Kräfte null:</p>\[ F_B = 38\;\text{kg} \cdot 9.81\;\text{m/s}^2 - F_A \]\[ F_B \approx 280\;\text{N} \]',
    'lager(0*m, 1.40*m, (1.40*m/2, 24*kg*g), (1.40*m + 0.25*m, 14*kg*g))',
    figur_loesung=hebel(2.2, [('A', 0.4, 0, 13.3 * G / 1.4, BLAU, 'l'), ('B', 1.8, 0, 38 * G - 13.3 * G / 1.4, BLAU), ('G', 1.1, 0, -24 * G, ROT, 'l'), ('Harass', 2.05, 0, -14 * G, ROT)], 126, 0.3, masse=[(1.1, 1.8, '0.70 m'), (0.4, 1.8, '1.40 m', 1), (1.8, 2.05, '0.25 m', 2)], dreh=1.8, alt='Tischplatte, freigeschnitten')),
  t(r'Der Harass wird weggenommen. Jemand stützt sich an derselben Stelle auf die Platte. Ab welcher Kraft kippt sie?', r'\(F \approx 659\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall liegt die Platte bei A gerade nicht mehr auf, \(F_A\) ist null. Drehpunkt ist B.</p>\[ F \cdot 0.25\;\text{m} = M_{\text{Platte}} \]\[ F = \frac{164.8\;\text{Nm}}{0.25\;\text{m}} \approx 659\;\text{N} \]'
    r'<p>Das ist die Gewichtskraft einer Person mit \(67\;\text{kg}\). Wer sich auf das Ende setzt, kippt den Tisch.</p>', '24*kg*g*(1.40*m/2)/(0.25*m)', werte=dict(F='24*kg*g*0.7/0.25', F_A='0*N'),
    figur_loesung=hebel(2.2, [('B', 1.8, 0, 91.2 * G, BLAU), ('G', 1.1, 0, -24 * G, ROT, 'l'), ('', 2.05, 0, -67.2 * G, ORANGE)], 126, 0.13, masse=[(1.1, 1.8, '0.70 m'), (1.8, 2.05, '0.25 m', 1)], dreh=1.8, alt='Tischplatte im Grenzfall')),
 ]),

 dict(id='dv1', abschnitt='D', kompetenz='4.4-5, 4.4-4', stufe='vertiefung', titel='Klapptisch an der Wand', figur=f_klapptisch(),
  auftrag=r'Die Platte eines Klapptischs (\(9.0\;\text{kg}\), \(0.80\;\text{m}\) tief) ist bei A drehbar an der Wand befestigt. In \(0.70\;\text{m}\) Abstand von der Wand hält sie eine Kette, die mit der Platte einen Winkel von \(40°\) bildet. Rechne so, als gäbe es nur eine Kette, ihre Masse ist vernachlässigbar.',
  werte=dict(m_Platte='9.0*kg', alpha='40*grad', l='0.70*m', M_Platte='9.0*kg*g*0.40*m', F_S='3.6*kg*g/(0.7*sin(40*grad))'), teile=[
  t(r'Mit welcher Kraft zieht die Kette, solange nichts auf dem Tisch steht?', r'\(F_S \approx 78.5\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Drehpunkt bei A, dann fällt die Kraft des Scharniers weg. Von der Kettenkraft dreht nur die senkrechte Komponente \(F_S \cdot \sin\alpha\). Der Schwerpunkt der Platte ist \(0.40\;\text{m}\) von der Wand entfernt.</p>\[ F_S \cdot \sin\alpha \cdot l = M_{\text{Platte}} \]\[ M_{\text{Platte}} = 9.0\;\text{kg} \cdot g \cdot 0.40\;\text{m} \approx 35.3\;\text{Nm} \]'
    r'\[ F_S = \frac{35.3\;\text{Nm}}{0.70\;\text{m} \cdot \sin 40°} \]\[ F_S \approx 78.5\;\text{N} \]', '9.0*kg*g*(0.80*m/2)/(0.70*m*(1 - cos(40*grad)**2)**0.5)', figur_loesung=bild_tisch()),
  w(r'Übt das Scharnier bei A auch eine waagrechte Kraft auf die Platte aus?', SCHARNIER, 'ja, von der Wand weg',
    r'<p>Die Kette zieht die Platte schräg nach oben, also auch zur Wand hin. Waagrecht wirkt sonst nichts. Damit die Summe null ist, muss das Scharnier die Platte von der Wand weg drücken, gleich stark wie die waagrechte Komponente der Kettenkraft.</p>', 'scharnier(-(9.0*kg*g*0.80*m/2)/(0.70*m*tan(40*grad)))'),
  t(r'Die Kette hält höchstens \(160\;\text{N}\) aus. Auf den Tisch kommt eine Nähmaschine (\(7.5\;\text{kg}\)). Wie weit von der Wand entfernt darf ihr Schwerpunkt höchstens sein?', r'\(x \approx 0.498\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Zuerst das grösste Drehmoment, das die Kette aufbringen kann. Davon braucht die Platte einen Teil, der Rest bleibt für die Nähmaschine.</p>\[ M_{\text{Kette}} = F_S \cdot \sin\alpha \cdot l \]\[ M_{\text{Kette}} = 160\;\text{N} \cdot \sin 40° \cdot 0.70\;\text{m} \approx 72.0\;\text{Nm} \]\[ M_{\text{Maschine}} = 72.0\;\text{Nm} - 35.3\;\text{Nm} = 36.7\;\text{Nm} \]'
    r'\[ x = \frac{M_{\text{Maschine}}}{m_{\text{Maschine}} \cdot g} \]\[ x = \frac{36.7\;\text{Nm}}{7.5\;\text{kg} \cdot 9.81\;\text{m/s}^2} \]\[ x \approx 0.498\;\text{m} \]<p>Weiter vorne würde die Kette reissen, auch wenn die Platte dort noch \(30\;\text{cm}\) weitergeht.</p>',
    '(160*N*0.70*m*sin(40*grad) - 9.0*kg*g*0.80*m/2)/(7.5*kg*g)', werte=dict(m_Maschine='7.5*kg', F_S='160*N', M_Kette='160*N*0.70*m*sin(40*grad)', M_Maschine='160*N*0.70*m*sin(40*grad) - 3.6*kg*m*g', x='(160*N*0.70*m*sin(40*grad) - 3.6*kg*m*g)/(7.5*kg*g)'), figur_loesung=bild_tisch(True)),
 ]),

 dict(id='dv2', abschnitt='D', kompetenz='4.4-5', stufe='vertiefung', titel='Regal mit Aquarium', figur=f_regal(),
  auftrag=r'Ein \(1.20\;\text{m}\) langes Brett (\(8.0\;\text{kg}\)) liegt auf zwei Trägern A und B, die \(0.80\;\text{m}\) auseinander sind. Links und rechts steht es gleich weit vor. Darauf kommt ein Aquarium, das mit dem Wasser eine Masse von \(22\;\text{kg}\) hat. Der Träger B ist schlecht befestigt und hält höchstens \(180\;\text{N}\) aus.',
  werte=dict(m_Brett='8.0*kg', m_Aquarium='22*kg', l='0.80*m', F_B='180*N', M_Brett='8.0*kg*g*0.40*m', M_B='180*N*0.80*m'), teile=[
  t(r'Wie weit von A entfernt darf der Schwerpunkt des Aquariums höchstens sein?', r'\(x \approx 0.52\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Drehpunkt bei A. Im Grenzfall drückt B mit \(180\;\text{N}\). Die Mitte des Bretts liegt \(0.40\;\text{m}\) rechts von A.</p>\[ F_B \cdot l = M_{\text{Brett}} + M_{\text{Aquarium}} \]\[ F_B \cdot l = 180\;\text{N} \cdot 0.80\;\text{m} = 144\;\text{Nm} \]\[ M_{\text{Brett}} = 8.0\;\text{kg} \cdot g \cdot 0.40\;\text{m} \approx 31.4\;\text{Nm} \]'
    r'\[ M_{\text{Aquarium}} = 144\;\text{Nm} - 31.4\;\text{Nm} = 112.6\;\text{Nm} \]\[ x = \frac{M_{\text{Aquarium}}}{m_{\text{Aquarium}} \cdot g} \]\[ x = \frac{112.6\;\text{Nm}}{22\;\text{kg} \cdot 9.81\;\text{m/s}^2} \approx 0.522\;\text{m} \]<p>Abgerundet sind es \(0.52\;\text{m}\), weil B nicht stärker belastet werden darf. Das ist nur wenig rechts der Mitte.</p>',
    '(180*N*0.80*m - 8.0*kg*g*0.80*m/2)/(22*kg*g)', werte=dict(M_Aquarium='144*Nm - 3.2*kg*m*g', x='(144*Nm - 3.2*kg*m*g)/(22*kg*g)'),
    figur_loesung=bild_regal(0.8, (144 / G - 3.2) / 22, '0.80 m', 'XX')),
  t(r'Das Aquarium soll \(0.60\;\text{m}\) von A entfernt stehen. Dafür wird der Träger B nach rechts versetzt. Das Brett und der Träger A bleiben, wo sie sind. Wie weit von A entfernt muss B mindestens sein?', r'\(l \approx 0.894\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Gleiche Gleichung, jetzt ist der Hebelarm von \(F_B\) gesucht.</p>\[ M_{\text{Aquarium}} = 22\;\text{kg} \cdot g \cdot 0.60\;\text{m} \approx 129.5\;\text{Nm} \]\[ l = \frac{M_{\text{Brett}} + M_{\text{Aquarium}}}{F_B} \]\[ l = \frac{31.4\;\text{Nm} + 129.5\;\text{Nm}}{180\;\text{N}} \]\[ l \approx 0.894\;\text{m} \]'
    r'<p>Das geht: Das rechte Ende des Bretts ist \(1.00\;\text{m}\) von A entfernt, B liegt also noch darunter.</p>', '(8.0*kg*0.80*m/2 + 22*kg*0.60*m)*g/(180*N)', werte=dict(M_Aquarium='22*kg*g*0.60*m', l='(8.0*0.4 + 22*0.6)*kg*m*g/(180*N)'),
    figur_loesung=bild_regal(16.4 * G / 180, 0.6, 'XX', '0.60 m')),
 ]),

 # ── E Schwerpunkt und Kippen ─────────────────────────────────────────────────────────────────────
 dict(id='ek1', abschnitt='E', kompetenz='4.4-5, 4.4-3', stufe='kern', titel='Bleibt er stehen?', lernen='kippen', figur=[f_koerper(n) for n in 'ABCD'],
  auftrag=r'Vier Körper werden so hingestellt, wie die Figuren zeigen, und losgelassen. S ist der Schwerpunkt. Die Figuren sind massstäblich. Auf der Rampe verhindert ein kleiner Anschlag das Rutschen. Was geschieht?', teile=[
  w('Körper A', ORT, 'Er bleibt stehen.', r'<p>Zeichne vom Schwerpunkt aus eine senkrechte Linie nach unten, nicht senkrecht zur Rampe. Sie trifft die Standfläche. Die Gewichtskraft drückt den Körper auf die Rampe zurück.</p>', "'Er ' + standfest('A') + '.'", figur_loesung=f_koerper('A', True)),
  w('Körper B', ORT, 'Er kippt.', r'<p>Der Körper ist höher und schmaler. Die Linie unter S verläuft unten an der Standfläche vorbei. Die Gewichtskraft dreht ihn um die untere Kante.</p>', "'Er ' + standfest('B') + '.'", figur_loesung=f_koerper('B', True)),
  w('Körper C', ORT, 'Er bleibt stehen.', r'<p>Er sieht schief aus, aber die Wirkungslinie der Gewichtskraft geht noch knapp durch die Standfläche.</p>', "'Er ' + standfest('C') + '.'", figur_loesung=f_koerper('C', True)),
  w('Körper D', ORT, 'Er kippt.', r'<p>Der Schwerpunkt liegt ausserhalb des Körpers, rechts von der Standfläche. Die Lampe braucht einen breiteren oder einen schwereren Fuss, damit der Schwerpunkt über die Standfläche rückt.</p>', "'Er ' + standfest('D') + '.'", figur_loesung=f_koerper('D', True)),
 ]),

 dict(id='ek2', abschnitt='E', kompetenz='4.4-5, 4.4-2', stufe='kern', titel='Automat ankippen', lernen='kippen', figur=f_automat(),
  auftrag=r'Ein Getränkeautomat (\(180\;\text{kg}\), \(0.85\;\text{m}\) breit, \(1.80\;\text{m}\) hoch) soll um die Kante K leicht angekippt werden, damit ein Brett darunter passt. Sein Schwerpunkt S liegt waagrecht \(0.45\;\text{m}\) von K entfernt und \(0.80\;\text{m}\) über dem Boden. Der Griff ist auf der linken Seite in \(1.50\;\text{m}\) Höhe. Ein Anschlag bei K verhindert das Rutschen.',
  werte=dict(m='180*kg', F_G='180*kg*g', r_G='0.45*m', r='1.50*m', F='180*kg*g*0.3'), teile=[
  t(r'Mit welcher waagrechten Kraft muss man am Griff mindestens stossen?', r'\(F \approx 530\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Drehpunkt ist K. Gerade beim Abheben drückt der Boden links nicht mehr, und die Drehmomente von Stosskraft und Gewichtskraft sind gleich gross. Die Wirkungslinie der Stosskraft ist waagrecht, ihr Hebelarm ist die Höhe des Griffs.</p>\[ F \cdot r = m \cdot g \cdot r_G \]\[ F = m \cdot g \cdot \frac{r_G}{r} \]'
    r'\[ m \cdot g = 180\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 1766\;\text{N} \]\[ F = 1766\;\text{N} \cdot \frac{0.45\;\text{m}}{1.50\;\text{m}} \approx 530\;\text{N} \]<p>Die Höhe des Schwerpunkts spielt beim Abheben keine Rolle. \(F_K\) ist die Kraft an der Kante, sie hat keinen Hebelarm.</p>', '180*kg*g*0.45*m/(1.50*m)', figur_loesung=bild_automat()),
  t(r'Statt am Griff zu stossen, zieht man auf der rechten Seite mit einem Gurt an der oberen Kante, schräg nach unten unter \(30°\) zur Waagrechten. Welche Kraft braucht es jetzt?', r'\(F \approx 510\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Der Gurt greift genau über K an, in der Höhe \(h = 1.80\;\text{m}\). Die Kraft wird zerlegt. Die senkrechte Komponente zeigt auf K und dreht nicht, die waagrechte hat den Hebelarm \(h\).</p>\[ F \cdot \cos\alpha \cdot h = m \cdot g \cdot r_G \]\[ F = \frac{m \cdot g \cdot r_G}{h \cdot \cos\alpha} \]\[ F = \frac{1766\;\text{N} \cdot 0.45\;\text{m}}{1.80\;\text{m} \cdot \cos 30°} \]\[ F \approx 510\;\text{N} \]'
    r'<p>In der Skizze ist \(r\) der Hebelarm der ganzen Kraft, er ist \(h \cdot \cos\alpha\) lang. Waagrecht gezogen würden \(441\;\text{N}\) genügen, dafür müsste man den Gurt in \(1.80\;\text{m}\) Höhe halten.</p>', '180*kg*g*0.45*m/(1.80*m*(1 - sin(30*grad)**2)**0.5)',
    werte=dict(alpha='30*grad', h='1.80*m', r='1.80*m*cos(30*grad)', F='180*kg*g*0.45/(1.80*cos(30*grad))'), figur_loesung=bild_automat(True)),
 ]),

 dict(id='ek3', abschnitt='E', kompetenz='4.4-5', stufe='kern', titel='Vorschlaghammer', lernen='schwerpunkt', figur=f_hammer(),
  auftrag=r'Ein Vorschlaghammer besteht aus einem \(80\;\text{cm}\) langen, gleichmässigen Stiel (\(0.90\;\text{kg}\)) und einem Kopf (\(5.0\;\text{kg}\)). Der Schwerpunkt des Kopfs ist \(84\;\text{cm}\) vom Stielende entfernt.',
  werte=dict(m_Stiel='0.90*kg', m_Kopf='5.0*kg', x_S='(0.9*40 + 5*84)/5.9*cm'), teile=[
  t(r'Wo musst du den Hammer unterstützen, damit er waagrecht im Gleichgewicht liegt? Gib den Abstand vom Stielende an.', r'\(x_S \approx 77.3\;\text{cm}\)',
    r'<p><strong>Ansatz:</strong> Er liegt im Gleichgewicht, wenn er im gemeinsamen Schwerpunkt unterstützt wird. Um das Stielende gerechnet hat die ganze Masse dort das gleiche Drehmoment wie Stiel und Kopf zusammen.</p>\[ (m_{\text{Stiel}} + m_{\text{Kopf}}) \cdot x_S = m_{\text{Stiel}} \cdot 40\;\text{cm} + m_{\text{Kopf}} \cdot 84\;\text{cm} \]'
    r'\[ x_S = \frac{0.90\;\text{kg} \cdot 40\;\text{cm} + 5.0\;\text{kg} \cdot 84\;\text{cm}}{5.90\;\text{kg}} \]\[ x_S \approx 77.3\;\text{cm} \]<p>Der Schwerpunkt liegt noch im Stiel, knapp vor dem Kopf.</p>', '84*cm - 0.90*kg*(84*cm - 80*cm/2)/(0.90*kg + 5.0*kg)',
    figur_loesung=benannt(hebel(0.88, [('Stiel', 0.4, 0, -0.9 * G, ROT), ('Kopf', 0.84, 0, -5 * G, ROT), ('A', 4.56 / 5.9, 0, 5.9 * G, BLAU, 'l')], 290, 2.0, masse=[(0, 0.4, '40 cm'), (0, 4.56 / 5.9, 'XX', 1), (0, 0.84, '84 cm', 2)], alt='Hammer, freigeschnitten'), ('XX', 'x', 'S'))),
  w(r'Der Stiel wird durch einen gleich langen, leichteren aus Kunststoff ersetzt. Der Schwerpunkt des Hammers liegt dann …', ('näher beim Kopf', 'näher beim Stielende', 'am selben Ort'), 'näher beim Kopf',
    r'<p>Der Stiel zieht den gemeinsamen Schwerpunkt zu sich. Ist er leichter, rückt der Schwerpunkt gegen die Mitte des Kopfs.</p>', "{'grösser': 'näher beim Kopf', 'kleiner': 'näher beim Stielende'}.get(vergleich((0.5*40 + 5*84)/5.5*cm, (0.9*40 + 5*84)/5.9*cm), 'am selben Ort')"),
 ]),

 dict(id='ev1', abschnitt='E', kompetenz='4.4-5, 4.4-3', stufe='vertiefung', titel='Rasentraktor quer am Hang', figur=f_hangfahrt(),
  auftrag=r'Ein Rasentraktor (\(190\;\text{kg}\)) steht ohne Fahrer quer zu einem Hang. Seine Räder stehen aussen \(0.96\;\text{m}\) auseinander, der Schwerpunkt liegt in der Mitte dazwischen, \(0.52\;\text{m}\) über der Standfläche. Er rutscht nicht.',
  werte=dict(b='0.96*m', h='0.52*m', alpha='arctan(0.48/0.52)', m_T='190*kg'), teile=[
  t(r'Ab welchem Neigungswinkel kippt er?', r'\(\alpha \approx 42.7°\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall geht die Wirkungslinie der Gewichtskraft genau durch die Kante des unteren Rads. Im rechtwinkligen Dreieck liegt der Kippwinkel oben beim Schwerpunkt, zwischen Lot auf den Hang und Senkrechter.</p>\[ \tan\alpha = \frac{b}{2 \cdot h} \]\[ \tan\alpha = \frac{0.96\;\text{m}}{2 \cdot 0.52\;\text{m}} \approx 0.923 \]\[ \alpha \approx 42.7° \]'
    r'<p>\(F_K\) ist die ganze Kraft des Bodens, Normalkraft und Haftreibungskraft zusammen. Die Masse kommt nicht vor. Es zählt nur, wo der Schwerpunkt liegt.</p>', 'arcsin((0.96*m/2)/((0.96*m/2)**2 + (0.52*m)**2)**0.5)', figur_loesung=bild_traktor()),
  t(r'Jetzt sitzt ein Fahrer (\(80\;\text{kg}\)) in der Mitte des Sitzes. Sein Schwerpunkt liegt \(1.05\;\text{m}\) über der Standfläche. Wie gross ist der Kippwinkel?', r'\(\alpha \approx 35.3°\)',
    r'<p><strong>Ansatz:</strong> Zuerst die Höhe des gemeinsamen Schwerpunkts, dann der Kippwinkel wie bei a).</p>\[ h = \frac{190\;\text{kg} \cdot 0.52\;\text{m} + 80\;\text{kg} \cdot 1.05\;\text{m}}{270\;\text{kg}} \]\[ h \approx 0.677\;\text{m} \]\[ \tan\alpha = \frac{0.96\;\text{m}}{2 \cdot 0.677\;\text{m}} \approx 0.709 \]\[ \alpha \approx 35.3° \]'
    r'<p>Das ist die Grenze im Stand. Beim Fahren genügt schon ein Loch unter dem unteren Rad oder eine Kurve, damit das Fahrzeug bei viel kleinerer Neigung kippt.</p>', 'arctan(0.96*m/2*(190*kg + 80*kg)/(190*kg*0.52*m + 80*kg*1.05*m))', werte=dict(h='(190*0.52 + 80*1.05)/270*m', alpha='arctan(0.48*270/(190*0.52 + 80*1.05))')),
 ]),

 # ── Anwendung ────────────────────────────────────────────────────────────────────────────────────
 dict(id='w1', abschnitt='', kompetenz='4.4-4, 4.4-3', stufe='anwendung', niveau='einfach', titel='Umlenkung in der Kletterhalle', figur=f_kletterhalle(),
  auftrag=r'Beim Klettern läuft das Seil von der kletternden Person (\(65\;\text{kg}\)) hinauf zu einer Umlenkrolle und auf der anderen Seite hinunter zur sichernden Person. Die kletternde Person hängt ruhig im Seil. Reibung, Masse des Seils und der Rolle sind vernachlässigbar.',
  werte=dict(m='65*kg', F_S='65*kg*g', F_A='130*kg*g'), teile=[
  w(r'Die sichernde Person hält das Seil fest. Im Vergleich zur Gewichtskraft der kletternden Person ist ihre Kraft am Seil …', GROSS, 'gleich gross', r'<p>Eine reibungsfreie Rolle ändert nur die Richtung der Kraft. Im ganzen Seil ist die Zugkraft gleich gross. In der Halle hilft die Reibung an der Umlenkung, dort genügt weniger.</p>', 'vergleich(65*kg*g*2/2, 65*kg*g)'),
  t(r'Beide Seilstücke verlaufen senkrecht. Welche Kraft muss die Befestigung der Umlenkrolle aushalten?', r'\(F_A \approx 1.28\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> An der Rolle ziehen zwei Seilstücke nach unten, jedes mit der Kraft \(F_S\). Die Befestigung hält beide.</p>\[ F_S = m \cdot g \]\[ F_S = 65\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 638\;\text{N} \]\[ F_A = 2 \cdot F_S \approx 1275\;\text{N} \approx 1.28\;\text{kN} \]'
    r'<p>Die Befestigung trägt das Doppelte der Gewichtskraft. Das vergisst man leicht. Bei einem Sturz ist die Kraft noch viel grösser.</p>', '2*65*kg*g', figur_loesung=bild_umlenkung()),
  t(r'Die sichernde Person geht zur Seite. Ihr Seilstück weicht jetzt \(30°\) von der Senkrechten ab, das andere bleibt senkrecht. Welche Kraft wirkt nun auf die Befestigung?', r'\(F_A \approx 1.23\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Zwei gleich grosse Kräfte mit \(30°\) dazwischen. Die Resultierende halbiert den Winkel. Von jeder Kraft zählt die Komponente längs der Winkelhalbierenden, also mit \(15°\).</p>\[ F_A = 2 \cdot F_S \cdot \cos 15° \]\[ F_A = 2 \cdot 637.7\;\text{N} \cdot \cos 15° \]\[ F_A \approx 1232\;\text{N} \approx 1.23\;\text{kN} \]'
    r'<p>Schräge Seile belasten die Befestigung etwas weniger, dafür auch zur Seite.</p>', '((65*kg*g*sin(30*grad))**2 + (65*kg*g + 65*kg*g*cos(30*grad))**2)**0.5', werte=dict(F_A='130*kg*g*cos(15*grad)'), figur_loesung=bild_umlenkung(True)),
 ]),

 dict(id='w2', abschnitt='', kompetenz='4.4-5', stufe='anwendung', niveau='mittel', titel='Traktor mit Grubber', figur=f_traktor(),
  auftrag=r'Ein Traktor (\(4800\;\text{kg}\)) steht auf ebenem Boden. Seine Achsen sind \(2.40\;\text{m}\) voneinander entfernt. Ohne Anbaugerät tragen die Vorderräder \(40\;\%\) der Gewichtskraft. Hinten wird ein Grubber (\(900\;\text{kg}\)) angehoben, sein Schwerpunkt liegt \(1.50\;\text{m}\) hinter der Hinterachse.',
  werte=dict(m_Traktor='4800*kg', m_Grubber='900*kg', l='2.40*m', x='0.4*2.40*m', F_vorne='1357.5*kg*g'), teile=[
  t(r'Wie weit vor der Hinterachse liegt der Schwerpunkt des Traktors ohne Grubber?', r'\(x = 0.96\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> Drehpunkt an der Hinterachse. Die Kraft der Vorderräder ist \(0.40 \cdot m_{\text{Traktor}} \cdot g\), ihr Hebelarm der Achsabstand \(l\).</p>\[ m_{\text{Traktor}} \cdot g \cdot x = 0.40 \cdot m_{\text{Traktor}} \cdot g \cdot l \]\[ x = 0.40 \cdot 2.40\;\text{m} = 0.96\;\text{m} \]<p>Die Masse kürzt sich weg. So findet man den Schwerpunkt eines Fahrzeugs mit zwei Waagen.</p>', '2.40*m - 0.60*2.40*m',
    figur_loesung=benannt(hebel(2.4, [('hinten', 0, 0, 0.6 * 4800 * G, BLAU, 'l'), ('G', 0.96, 0, -4800 * G, ROT), ('vorne', 2.4, 0, 0.4 * 4800 * G, BLAU)], 90, 0.0022, masse=[(0, 0.96, 'XX'), (0, 2.4, '2.40 m', 1)], alt='Traktor ohne Grubber, vereinfacht als Balken'), ('XX', 'x', ''))),
  t(r'Welche Kraft tragen die Vorderräder mit angehobenem Grubber?', r'\(F_{\text{vorne}} \approx 13.3\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Drehmomente um die Hinterachse. Der Grubber hängt auf der anderen Seite und entlastet die Vorderräder.</p>\[ F_{\text{vorne}} \cdot l + m_{\text{Grubber}} \cdot g \cdot 1.50\;\text{m} = m_{\text{Traktor}} \cdot g \cdot x \]\[ F_{\text{vorne}} = \frac{(m_{\text{Traktor}} \cdot x - m_{\text{Grubber}} \cdot 1.50\;\text{m}) \cdot g}{l} \]\[ m_{\text{Traktor}} \cdot x = 4608\;\text{kg} \cdot \text{m} \]\[ m_{\text{Grubber}} \cdot 1.50\;\text{m} = 1350\;\text{kg} \cdot \text{m} \]'
    r'\[ F_{\text{vorne}} = \frac{3258\;\text{kg} \cdot \text{m} \cdot 9.81\;\text{m/s}^2}{2.40\;\text{m}} \]\[ F_{\text{vorne}} \approx 13317\;\text{N} \approx 13.3\;\text{kN} \]<p>Ohne Grubber sind es \(18.8\;\text{kN}\). Die Räder lenken und bremsen jetzt schlechter.</p>', '0.40*4800*kg*g - 900*kg*g*1.50*m/(2.40*m)',
    figur_loesung=hebel(3.9, [('Grubber', 0, 0, -900 * G, ROT, 'r'), ('hinten', 1.5, 0, (5700 - 1357.5) * G, BLAU, 'l'), ('G', 2.46, 0, -4800 * G, ROT), ('vorne', 3.9, 0, 1357.5 * G, BLAU)], 72, 0.0022, masse=[(0, 1.5, '1.50 m'), (1.5, 2.46, '0.96 m'), (1.5, 3.9, '2.40 m', 1)], dreh=1.5, alt='Traktor mit Grubber, vereinfacht als Balken')),
  t(r'Ab welcher Masse würde ein Anbaugerät am selben Ort die Vorderräder abheben?', r'\(m_{\text{Grubber}} = 3072\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall ist die Kraft der Vorderräder null.</p>\[ m_{\text{Grubber}} \cdot 1.50\;\text{m} = m_{\text{Traktor}} \cdot x \]\[ m_{\text{Grubber}} = \frac{4608\;\text{kg} \cdot \text{m}}{1.50\;\text{m}} = 3072\;\text{kg} \]<p>Schwere Geräte brauchen darum vorne ein Gegengewicht.</p>', '4800*kg*0.40*2.40*m/(1.50*m)', genau=True, werte=dict(m_Grubber='3072*kg', F_vorne='0*N')),
 ]),

 dict(id='w3', abschnitt='', kompetenz='4.4-5, 4.4-2', stufe='anwendung', niveau='mittel', titel='Sonnenschirm im Wind', figur=f_sonnenschirm(),
  auftrag=r'Ein Sonnenschirm (\(8.0\;\text{kg}\)) steckt in der Mitte eines Sockels mit \(35\;\text{kg}\). Der Sockel ist \(0.60\;\text{m}\) breit. Der Wind drückt waagrecht, seine Kraft greift im Mittel \(2.10\;\text{m}\) über dem Boden an. Der Sockel rutscht nicht.',
  werte=dict(m='43*kg', r='0.30*m', h='2.10*m', F_W='43*kg*g*0.3/2.1'), teile=[
  t(r'Bei welcher Windkraft beginnt der Schirm zu kippen?', r'\(F_W \approx 60.3\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Drehpunkt ist die Kante des Sockels auf der windabgewandten Seite. Die Gewichtskraft von Schirm und Sockel hat die halbe Sockelbreite als Hebelarm.</p>\[ r = \frac{0.60\;\text{m}}{2} = 0.30\;\text{m} \]\[ F_W \cdot h = m \cdot g \cdot r \]\[ F_W = m \cdot g \cdot \frac{r}{h} \]\[ F_W = 43\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot \frac{0.30\;\text{m}}{2.10\;\text{m}} \]\[ F_W \approx 60.3\;\text{N} \]',
    '(8.0*kg + 35*kg)*g*(0.60*m/2)/(2.10*m)', figur_loesung=bild_schirm(35, 43 * G * 0.3 / 2.1)),
  t(r'Er soll einer Windkraft von \(120\;\text{N}\) standhalten. Welche Masse muss ein gleich breiter Sockel mindestens haben?', r'\(m_{\text{Sockel}} \approx 78\;\text{kg}\)',
    r'<p>Die Kräfte sind dieselben wie bei a), nur grösser.</p><p><strong>Ansatz:</strong> Zuerst die nötige Gesamtmasse \(m\), davon wird der Schirm abgezogen.</p>\[ m = \frac{F_W \cdot h}{g \cdot r} \]\[ m = \frac{120\;\text{N} \cdot 2.10\;\text{m}}{9.81\;\text{m/s}^2 \cdot 0.30\;\text{m}} \approx 85.63\;\text{kg} \]\[ m_{\text{Sockel}} = 85.63\;\text{kg} - 8.0\;\text{kg} \approx 77.63\;\text{kg} \]'
    r'<p>Aufgerundet sind es \(78\;\text{kg}\), denn mit weniger kippt der Schirm. Ein breiterer Sockel wirkt ebenso gut: Bei doppelter Breite genügt für dieselbe Windkraft die halbe Gesamtmasse.</p>', '120*N*2.10*m/(g*0.60*m/2) - 8.0*kg', werte=dict(F_W='120*N', m='120*N*2.1/0.3/g', m_Sockel='120*N*2.1/0.3/g - 8*kg')),
 ]),

 dict(id='w4', abschnitt='', kompetenz='4.4-5, 4.4-3', stufe='anwendung', niveau='anspruchsvoll', titel='Angelehnte Platte', figur=f_platte(), quelle='Holz auf Holz',
  auftrag=r'Eine gleichmässige Holzplatte (\(36\;\text{kg}\)) steht auf einem Holzboden und lehnt unter dem Winkel \(\alpha\) an einer glatten Wand. An der Wand ist die Reibung vernachlässigbar, am Boden gilt für Holz auf Holz \(\mu_{\text{H}} = 0.5\).',
  werte=dict(m='36*kg', alpha='60*grad', l='2.0*m', F_W='36*kg*g/(2*tan(60*grad))', F_N='36*kg*g', mu_H='0.5'), probe=['l'], teile=[
  t(r'Mit welcher Kraft drückt die Wand gegen die Platte, wenn \(\alpha = 60°\) ist?', r'\(F_W \approx 102\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Die Wand ist glatt, ihre Kraft wirkt waagrecht. Drehpunkt ist der Fuss der Platte, dann fallen Normalkraft und Haftreibungskraft am Boden weg. Die Plattenlänge heisst \(l\).</p>\[ F_W \cdot l \cdot \sin\alpha = m \cdot g \cdot \frac{l}{2} \cdot \cos\alpha \]\[ F_W = \frac{m \cdot g}{2 \cdot \tan\alpha} \]\[ F_W = \frac{36\;\text{kg} \cdot 9.81\;\text{m/s}^2}{2 \cdot \tan 60°} \]\[ F_W \approx 102\;\text{N} \]'
    r'<p>Die Länge kürzt sich weg.</p>', '36*kg*g*0.5*cos(60*grad)/sin(60*grad)', figur_loesung=bild_platte()),
  t(r'Wie flach darf die Platte höchstens stehen, ohne wegzurutschen?', r'\(\alpha = 45.0°\)',
    r'<p>Die Kräfte sind dieselben wie bei a), nur mit anderem Winkel.</p><p><strong>Ansatz:</strong> Waagrecht hält die Haftreibungskraft \(F_R\) der Wand das Gleichgewicht, senkrecht die Normalkraft der Gewichtskraft. Im Grenzfall ist die Haftreibungskraft so gross wie möglich.</p>\[ F_R = \mu_{\text{H}} \cdot F_N = \mu_{\text{H}} \cdot m \cdot g \]<p>Gleich der Kraft der Wand:</p>'
    r'\[ \mu_{\text{H}} \cdot m \cdot g = \frac{m \cdot g}{2 \cdot \tan\alpha} \]\[ \tan\alpha = \frac{1}{2 \cdot \mu_{\text{H}}} \]\[ \tan\alpha = \frac{1}{2 \cdot 0.5} = 1 \]\[ \alpha = 45.0° \]<p>Auch die Masse kürzt sich weg. Mit \(60°\) steht die Platte sicher.</p>', 'arcsin(0.5**0.5)', werte=dict(alpha='45*grad', F_R='0.5*36*kg*g', F_W='0.5*36*kg*g')),
 ]),

 dict(id='w5', abschnitt='', kompetenz='4.4-5, 4.4-4', stufe='anwendung', niveau='anspruchsvoll', titel='Werkstattkran', figur=f_motorkran(),
  auftrag=r'Der Arm eines Werkstattkrans (\(40\;\text{kg}\), \(1.60\;\text{m}\) lang) ist bei D drehbar an einer Säule befestigt und steht waagrecht. An seinem Ende hängt ein Motor (\(180\;\text{kg}\)). In \(0.50\;\text{m}\) Abstand von D stützt ein Hydraulikzylinder den Arm von unten, er bildet mit dem Arm einen Winkel von \(65°\). Der Zylinder drückt nur in seiner eigenen Richtung, seine Masse ist vernachlässigbar.',
  werte=dict(m_Arm='40*kg', m_Motor='180*kg', M_Arm='40*kg*g*0.80*m', M_Motor='180*kg*g*1.60*m', r='0.50*m', alpha='65*grad', F_Zylinder='320*kg*g/(0.5*sin(65*grad))', F_Dx='640*kg*g/tan(65*grad)', F_Dy='640*kg*g - 220*kg*g', F_D='((640*kg*g/tan(65*grad))**2 + (420*kg*g)**2)**0.5'), teile=[
  t(r'Mit welcher Kraft drückt der Zylinder?', r'\(F_{\text{Zylinder}} \approx 6.93\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Drehmomente um D. Vom Zylinder dreht nur die senkrechte Komponente. Der Schwerpunkt des Arms liegt \(0.80\;\text{m}\) von D.</p>\[ F_{\text{Zylinder}} \cdot \sin\alpha \cdot r = M_{\text{Arm}} + M_{\text{Motor}} \]\[ M_{\text{Arm}} = 40\;\text{kg} \cdot g \cdot 0.80\;\text{m} \approx 314\;\text{Nm} \]\[ M_{\text{Motor}} = 180\;\text{kg} \cdot g \cdot 1.60\;\text{m} \approx 2825\;\text{Nm} \]'
    r'\[ F_{\text{Zylinder}} = \frac{314\;\text{Nm} + 2825\;\text{Nm}}{0.50\;\text{m} \cdot \sin 65°} \]\[ F_{\text{Zylinder}} \approx 6927\;\text{N} \approx 6.93\;\text{kN} \]<p>Das ist fast viermal die Gewichtskraft des Motors, weil der Zylinder nahe beim Drehpunkt angreift.</p>', '(40*kg*1.60*m/2 + 180*kg*1.60*m)*g/(0.50*m)/sin(65*grad)', figur_loesung=bild_kran()),
  t(r'Welche Kraft übt die Säule bei D auf den Arm aus? Gib Betrag und Richtung an.', r'\(F_D \approx 5.05\;\text{kN}\), schräg nach links unten, \(\beta \approx 54.6°\) unter der Waagrechten',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Die Summe der Kräfte ist null. Der Zylinder drückt den Arm nach rechts oben, viel stärker als die Lasten nach unten ziehen. D muss den Arm also nach links und nach unten halten.</p><p>Waagrecht:</p>\[ F_{\text{D,x}} = F_{\text{Zylinder}} \cdot \cos\alpha \]\[ F_{\text{D,x}} = 6927\;\text{N} \cdot \cos 65° \approx 2928\;\text{N} \]'
    r'<p>Senkrecht:</p>\[ F_{\text{D,y}} = F_{\text{Zylinder}} \cdot \sin\alpha - (m_{\text{Arm}} + m_{\text{Motor}}) \cdot g \]\[ F_{\text{D,y}} = 6278\;\text{N} - 2158\;\text{N} = 4120\;\text{N} \]<p>Betrag und Winkel:</p>\[ F_D = \sqrt{F_{\text{D,x}}^2 + F_{\text{D,y}}^2} \]\[ F_D \approx 5054\;\text{N} \approx 5.05\;\text{kN} \]\[ \tan\beta = \frac{4120\;\text{N}}{2928\;\text{N}} \approx 1.41 \]\[ \beta \approx 54.6° \]',
    '(((40*kg*1.60*m/2 + 180*kg*1.60*m)*g/(0.50*m)/tan(65*grad))**2 + ((40*kg*(1.60*m/2 - 0.50*m) + 180*kg*(1.60*m - 0.50*m))*g/(0.50*m))**2)**0.5, arctan((40*kg*(1.60*m/2 - 0.50*m) + 180*kg*(1.60*m - 0.50*m))/(40*kg*1.60*m/2 + 180*kg*1.60*m)*tan(65*grad))', werte=dict(beta='arctan(420*tan(65*grad)/640)')),
 ]),

 # ── Zusatz ───────────────────────────────────────────────────────────────────────────────────────
 dict(id='z1', abschnitt='', kompetenz='4.4-5, 4.4-2', stufe='zusatz', titel='Mit möglichst wenig Kraft', figur=f_schrank_kippen(),
  auftrag=r'Ein Schrank mit der Masse \(m\), der Breite \(b\) und der Höhe \(h\) soll um die Kante K leicht angekippt werden. Sein Schwerpunkt liegt in der Mitte. Die Kraft greift oben links im Punkt P an. Er rutscht nicht.',
  werte=dict(m='60*kg', b='0.96*m', h='1.72*m', d='(0.96**2 + 1.72**2)**0.5*m', F='60*kg*g*0.96/(2*1.72)', F_min='60*kg*g*0.96/(2*(0.96**2 + 1.72**2)**0.5)'), probe=['m', 'b', 'h'], teile=[
  t(r'Leite eine Formel für die nötige Kraft her, wenn sie waagrecht wirkt.', r'\(F = \frac{m \cdot g \cdot b}{2 \cdot h}\)',
    r'<p><strong>Ansatz:</strong> Drehpunkt ist K. Der Hebelarm der Gewichtskraft ist die halbe Breite, jener der waagrechten Kraft die Höhe.</p>\[ F \cdot h = m \cdot g \cdot \frac{b}{2} \]\[ F = \frac{m \cdot g \cdot b}{2 \cdot h} \]<p>Kontrolle: Je höher und schmaler der Schrank, desto leichter lässt er sich kippen.</p>', '60*kg*g*(0.96*m/2)/(1.72*m)', figur_loesung=bild_schrank()),
  t(r'In welche Richtung muss die Kraft in P wirken, damit sie möglichst klein ist? Leite eine Formel für diese kleinste Kraft her. Welche waagrechte Kraft braucht ein Schrank, der gleich breit wie hoch ist, im Vergleich dazu?', r'Senkrecht zur Strecke KP, \(F_{\text{min}} = \frac{m \cdot g \cdot b}{2 \cdot \sqrt{b^2 + h^2}}\). Bei gleicher Breite und Höhe braucht es waagrecht \(\sqrt{2}\)-mal so viel, rund \(41\;\%\) mehr.',
    r'<p><strong>Ansatz:</strong> Die Kraft ist am kleinsten, wenn ihr Hebelarm am längsten ist. Länger als die Strecke KP kann er nicht werden, und so lang ist er nur, wenn die Kraft senkrecht zu dieser Strecke wirkt.</p>\[ d = \sqrt{b^2 + h^2} \]\[ F_{\text{min}} \cdot d = m \cdot g \cdot \frac{b}{2} \]\[ F_{\text{min}} = \frac{m \cdot g \cdot b}{2 \cdot \sqrt{b^2 + h^2}} \]'
    r'<p>Verhältnis der beiden Kräfte:</p>\[ \frac{F}{F_{\text{min}}} = \frac{\sqrt{b^2 + h^2}}{h} \]<p>Sind Breite und Höhe gleich, ist das</p>\[ \sqrt{1 + 1} = \sqrt{2} \approx 1.41 \]', '60*kg*g*(0.96*m/2)/((0.96*m)**2 + (1.72*m)**2)**0.5, 2**0.5, None', figur_loesung=bild_schrank(True)),
 ]),

 dict(id='z2', abschnitt='', kompetenz='4.4-5', stufe='zusatz', titel='Die ungenaue Balkenwaage', figur=f_waage(),
  auftrag=r'Bei einer alten Balkenwaage sind die beiden Arme nicht ganz gleich lang. Leer steht sie trotzdem waagrecht, weil die Schalen angepasst sind. Eine Ware mit der Masse \(m\) wird zweimal gewogen: Liegt sie links, braucht es rechts Gewichte mit \(m_1\). Liegt sie rechts, braucht es links Gewichte mit \(m_2\).',
  werte=dict(m='0.280*kg', m_1='0.245*kg', m_2='0.320*kg', r_1='0.35*m', r_2='0.40*m'), probe=['m', 'm_1', 'm_2', 'r_1', 'r_2'], teile=[
  t(r'Leite eine Formel her, mit der du aus \(m_1\) und \(m_2\) die wahre Masse \(m\) berechnen kannst.', r'\(m = \sqrt{m_1 \cdot m_2}\)',
    r'<p><strong>Ansatz:</strong> Beide Wägungen sind ein Gleichgewicht der Drehmomente. \(r_1\) ist der linke, \(r_2\) der rechte Arm, \(g\) kürzt sich weg.</p><p>Ware links:</p>\[ m \cdot r_1 = m_1 \cdot r_2 \]<p>Ware rechts:</p>\[ m_2 \cdot r_1 = m \cdot r_2 \]<p>Erste Gleichung durch die zweite, die Arme fallen weg:</p>\[ \frac{m}{m_2} = \frac{m_1}{m} \]\[ m^2 = m_1 \cdot m_2 \]\[ m = \sqrt{m_1 \cdot m_2} \]'
    r'<p>Das ist das geometrische Mittel der beiden Messwerte. Sind die Arme gleich lang, sind auch \(m_1\) und \(m_2\) gleich.</p>', '0.245*kg*0.40/0.35',
    figur_loesung=benannt(hebel(0.75, [('Ware', 0, 0, -0.28 * G, ROT, 'l'), ('Gewichte', 0.75, 0, -0.245 * G, ROT), ('D', 0.35, 0, 0.525 * G, BLAU)], 330, 15, masse=[(0, 0.35, 'RA'), (0.35, 0.75, 'RB')], dreh=0.35, alt='Waage mit Ware links'), ('RA', 'r', '1'), ('RB', 'r', '2'))),
  t(r'Gemessen wurden \(m_1 = 245\;\text{g}\) und \(m_2 = 320\;\text{g}\). Wie gross ist die wahre Masse, und um wie viele Prozent ist der rechte Arm länger als der linke?', r'\(m = 280\;\text{g}\); der rechte Arm ist rund \(14.3\;\%\) länger',
    r'<p><strong>Ansatz:</strong> Formel aus Teil a), dann das Verhältnis der Arme aus der ersten Wägung.</p>\[ m = \sqrt{245\;\text{g} \cdot 320\;\text{g}} = 280\;\text{g} \]\[ \frac{r_2}{r_1} = \frac{m}{m_1} \]\[ \frac{r_2}{r_1} = \frac{280\;\text{g}}{245\;\text{g}} \approx 1.143 \]'
    r'<p>Wer einfach den Mittelwert der beiden Messungen nimmt, erhält \(282.5\;\text{g}\). Das ist nahe dran, aber nicht genau.</p>', '(245*gramm*320*gramm)**0.5, (320/245)**0.5 - 1', werte=dict(m='280*gramm', m_1='245*gramm', m_2='320*gramm')),
 ]),

 dict(id='z3', abschnitt='', kompetenz='4.4-5', stufe='zusatz', titel='Hängende Stange', figur=f_stab(),
  auftrag=r'Eine gleichmässige Stange mit der Masse \(m\) und der Länge \(l\) hängt drehbar an der Decke. An ihrem unteren Ende zieht eine Schnur mit der waagrechten Kraft \(F\), bis die Stange ruhig unter dem Winkel \(\alpha\) zur Senkrechten steht. Reibung und Masse der Schnur sind vernachlässigbar.',
  werte=dict(m='2.0*kg', l='1.0*m', alpha='26*grad', F='2.0*kg*g*tan(26*grad)/2'), probe=['m', 'l', 'alpha'], teile=[
  t(r'Leite eine Formel für \(F\) her. Hängt die Kraft von der Länge der Stange ab?', r'\(F = \frac{1}{2} \cdot m \cdot g \cdot \tan\alpha\); nein, die Länge kürzt sich weg.',
    r'<p><strong>Ansatz:</strong> Drehpunkt ist die Befestigung an der Decke. Die Gewichtskraft greift in der Mitte an, ihr Hebelarm ist waagrecht. Die Schnur zieht waagrecht, ihr Hebelarm ist senkrecht.</p>\[ F \cdot l \cdot \cos\alpha = m \cdot g \cdot \frac{l}{2} \cdot \sin\alpha \]\[ F = \frac{m \cdot g \cdot \sin\alpha}{2 \cdot \cos\alpha} \]\[ F = \frac{1}{2} \cdot m \cdot g \cdot \tan\alpha \]'
    r'<p>Für eine Kugel an einem leichten Faden wäre die Kraft doppelt so gross, weil dort die ganze Gewichtskraft am unteren Ende angreift.</p>', '2.0*kg*g*(1.0*m*sin(26*grad)/2)/(1.0*m*cos(26*grad))', figur_loesung=bild_stab()),
  t(r'Bei welchem Winkel ist die Kraft der Schnur gleich gross wie die Gewichtskraft der Stange? Kann man die Stange mit einer waagrechten Schnur bis in die Waagrechte ziehen?', r'\(\alpha \approx 63.4°\); nein, die nötige Kraft wächst über alle Grenzen.',
    r'<p>Die Kräfte sind dieselben wie bei a), nur mit anderem Winkel.</p><p><strong>Ansatz:</strong> In der Formel aus Teil a) wird \(F = m \cdot g\) gesetzt.</p>\[ m \cdot g = \frac{1}{2} \cdot m \cdot g \cdot \tan\alpha \]\[ \tan\alpha = 2 \]\[ \alpha \approx 63.4° \]'
    r'<p>Gegen \(90°\) wächst der Tangens über jede Zahl. Das versteht man auch ohne Formel: Liegt die Stange waagrecht, geht die Wirkungslinie der Schnur durch den Drehpunkt. Sie hat keinen Hebelarm mehr und kann die Stange nicht halten.</p>', 'arcsin(2/5**0.5)', werte=dict(alpha='arctan(2)', F='2.0*kg*g')),
 ]),
]
