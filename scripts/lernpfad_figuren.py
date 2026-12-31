r"""Figuren der Lernpfade als SVG, erzeugt aus Zahlenwerten.

  plan(...)      Kräfteskizze eines freigeschnittenen Körpers (Lösungsfigur). Die Pfeile sind massstäblich und tragen ihre
                 Werte als data-Attribute; scripts/verify_lernpfade.py misst die gezeichneten Pfeile nach.
  hang(...)      dasselbe auf einer schiefen Ebene, mit den zwei Komponenten von F_G (gestrichelt, data-komp).
  von_oben(...)  Kreisbahn von oben: Kraft zum Mittelpunkt und Geschwindigkeit (data-oben).
  vt(...)        v-t-Diagramm aus Eckpunkten. graph(...) ist die allgemeine Fassung mit freien Achsen und mehreren Linien.
  boden, rad, person, winde, mass, …   Bausteine der Ausgangsfiguren (in lernpfad_<seite>.py). Diese zeigen keine Kräfte.

Farben der Kräfte wie im Trainer Freischneiden, F_ges schwarz und immer getrennt vom Körper: Sie ist die Summe, keine
zusätzliche Kraft. Geschwindigkeit grün (STYLEGUIDE §5.2). Schrift 14 px im viewBox, damit sie bei 360 px lesbar bleibt.
"""
import math
import re

TINTE, GRAU, FEIN, FLAECHE, HOLZ, GRUEN = '#1c1a17', '#5a5040', '#b9ae9c', '#efeade', '#e3c79a', '#1f6b3a'
# Kurzname: (Index, Name im Text, Farbe, Angriffspunkt am Körper von -1 bis 1, x nach rechts, y nach oben)
KRAFT = {
    'F_G': ('G', 'Gewichtskraft', '#b3261e', (0, 0)),
    'F_N': ('N', 'Normalkraft', '#1f5fa8', (-0.24, -1)),
    'F_R': ('R', 'Reibungskraft', '#2e7d32', 'boden'),
    'F_S': ('S', 'Seilkraft', '#6a3d9a', 'rand'),
    'F_Schub': ('Schub', 'Schubkraft', '#b85a00', (-1, 0.45)),
    'F_A': ('A', 'Antriebskraft', '#b85a00', 'boden'),
    'F_B': ('B', 'Bremskraft', '#b85a00', 'boden'),
    'F_F': ('F', 'Federkraft', '#b85a00', 'rand'),
    'F_L': ('L', 'Luftwiderstand', '#0f7480', 'seite'),
    'F': ('', 'Kraft', '#b85a00', 'rand'),
    'F_oben': ('oben', 'Kraft der oberen Harasse', '#b85a00', 'rand'),
    'F_1': ('1', 'Kraft der vorderen Kupplung', '#b85a00', 'rand'),
    'F_2': ('2', 'Kraft der hinteren Kupplung', '#b85a00', 'rand'),
    'F_K': ('K', 'Kontaktkraft', '#b85a00', (-1, 0.45)),
    'F_Auf': ('A', 'Auftriebskraft', '#1f5fa8', (-0.24, 0)),
    'F_Hand': ('Hand', 'Kraft der Hand', '#b85a00', 'rand'),
    'F_unten': ('unten', 'Kraft der unteren Harasse', '#1f5fa8', (-0.24, -1)),
}


def z(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.')


def linie(x1, y1, x2, y2, farbe=TINTE, b=1.6, mehr=''):
    return f'<line x1="{z(x1)}" y1="{z(y1)}" x2="{z(x2)}" y2="{z(y2)}" stroke="{farbe}" stroke-width="{b}"{mehr}/>'


def recht(x, y, b, h, fuell=FLAECHE, rand=TINTE, r=2, sw=1.6, mehr=''):
    return (f'<rect x="{z(x)}" y="{z(y)}" width="{z(b)}" height="{z(h)}" rx="{r}" fill="{fuell}" stroke="{rand}" '
            f'stroke-width="{sw}"{mehr}/>')


def kreis(x, y, r, fuell=FLAECHE, rand=TINTE, sw=1.6):
    return f'<circle cx="{z(x)}" cy="{z(y)}" r="{z(r)}" fill="{fuell}" stroke="{rand}" stroke-width="{sw}"/>'


def text(x, y, t, anker='middle', farbe=TINTE, gr=14, mehr=''):
    return f'<text x="{z(x)}" y="{z(y)}" text-anchor="{anker}" font-size="{gr}" fill="{farbe}"{mehr}>{t}</text>'


def zeichen(x, y, sym, index='', anker='start', farbe=TINTE, zusatz=''):
    """Formelzeichen: Buchstabe kursiv, Index tief und aufrecht."""
    idx = f'<tspan dy="4" font-size="11">{index}</tspan>' if index else ''
    zus = f'<tspan dy="{-4 if index else 0}" font-family="var(--sans)">{zusatz}</tspan>' if zusatz else ''
    return (f'<text x="{z(x)}" y="{z(y)}" text-anchor="{anker}" font-size="16" font-weight="600" fill="{farbe}" '
            f'font-family="var(--serif)"><tspan font-style="italic">{sym}</tspan>{idx}{zus}</text>')


def spitze(x, y, w, laenge, farbe):
    c, s, h = math.cos(w), math.sin(w), laenge * 0.42
    return (f'<polygon points="{z(x)},{z(y)} {z(x - laenge * c + h * s)},{z(y - laenge * s - h * c)} '
            f'{z(x - laenge * c - h * s)},{z(y - laenge * s + h * c)}" fill="{farbe}"/>')


def pfeil(x, y, dx, dy, farbe, b=2.6, bruch=0, mehr=''):
    """Pfeil von (x, y) um (dx, dy) in Bildpunkten; bruch: Stelle des Unterbruchzeichens, 0 bis 1 (verkürzt gezeichnet)."""
    n = math.hypot(dx, dy)
    w, kopf = math.atan2(dy, dx), min(10, 0.8 * n)
    if n < 16:                                                   # kurzer Pfeil: dünnerer Schaft, sonst ist die Spitze nicht zu erkennen
        b = min(b, 1.8)
    ex, ey = dx / n, dy / n
    s = f'<g{mehr}>'
    # Schaft endet in der Spitze, die Datenlinie reicht bis ganz vorne (daran misst der Selbsttest)
    schaft = [(0, n - kopf * 0.8)]
    if bruch:
        m = n * bruch
        schaft = [(0, m - 3), (m + 3, n - kopf * 0.8)]
        for k in (m - 3, m + 3):
            px, py = x + ex * k, y + ey * k
            s += linie(px - ey * 6 - ex * 2.5, py + ex * 6 - ey * 2.5, px + ey * 6 + ex * 2.5, py - ex * 6 + ey * 2.5, farbe, 1.6)
    for a, e in schaft:
        s += linie(x + ex * a, y + ey * a, x + ex * e, y + ey * e, farbe, b)
    return s + spitze(x + dx, y + dy, w, kopf, farbe) + '</g>'


def tempo(x, y, laenge, index='', zusatz=''):
    """Geschwindigkeitspfeil der Ausgangsfigur (grün)."""
    return pfeil(x, y, laenge, 0, GRUEN, 2.2) + zeichen(x + laenge / 2, y - (10 if index else 7), 'v', index, 'middle', GRUEN, zusatz)      # mit Index mehr Luft, sonst steht er auf der Spitze


def svg(inhalt, x0, y0, x1, y1, alt, mehr=''):
    b, h = x1 - x0, y1 - y0
    return (f'<svg class="lpf-fig" viewBox="{z(x0)} {z(y0)} {z(b)} {z(h)}" style="width:{z(b * 1.12)}px" role="img" '
            f'aria-label="{alt}"{mehr}>{inhalt}</svg>')


# ── Kräfteskizze ──────────────────────────────────────────────────────────────────────────────────
def richtung(fx, fy):
    if abs(fx) > abs(fy):
        return 'nach rechts' if fx > 0 else 'nach links'
    return 'nach oben' if fy > 0 else 'nach unten'


def plan(masse, a, kraefte, px, titel='', koerper=(104, 46), kurz=(), boden=True, fuell=FLAECHE, ges=True,
         druck=(), orte={}, links=('F_N',), rund=False, wand=False):
    """masse in kg, a = (ax, ay) in m/s², kraefte = {Kurzname: (Fx, Fy)} in N, px = Bildpunkte je Newton.
    kurz: Kräfte, die verkürzt gezeichnet werden (Unterbruchzeichen); sie müssen sich gegenseitig aufheben.
    boden: False oder True; eine Zahl gibt an, wie weit die Bodenlinie mindestens über den Körper hinausreicht.
    ges=False: ohne Gesamtkraft, wenn die Aufgabe nach ihr fragt.
    druck: Kräfte, die von aussen auf den Körper drücken; ihre Spitze liegt an der Berührstelle, damit der Pfeil nicht über
    den Körper läuft. orte: anderer Angriffspunkt, links: Beschriftung links vom senkrechten Pfeil.
    rund: Ball statt Quader. wand: Berührfläche ist eine Wand rechts statt der Boden."""
    b, h = koerper
    grenzen, s, teile = [(-b / 2, -h / 2), (b / 2, h / 2)], '', []
    s += kreis(0, 0, b / 2, fuell, GRAU) if rund else recht(-b / 2, -h / 2, b, h, fuell, GRAU, 3)
    if wand:
        s += linie(b / 2 + 1, -h / 2 - 16, b / 2 + 1, h / 2 + 16, FEIN, 2)
        grenzen += [(b / 2, -h / 2 - 16), (b / 2, h / 2 + 16)]
    if boden:                                                    # auf beiden Seiten gleich weit, bis unter die längste Beschriftung
        weit = b / 2 + max([26, boden] + [abs(f[0]) * px + 12 + 7 * len(KRAFT[n][0]) for n, f in kraefte.items() if KRAFT[n][3] == 'boden'])
        s += linie(-weit, h / 2 + 1, weit, h / 2 + 1, FEIN, 2)
        grenzen += [(-weit, h / 2), (weit, h / 2)]
    for name, (fx, fy) in kraefte.items():
        index, wort, farbe, ort = KRAFT[name]
        ort = orte.get(name, ort)
        if ort == 'boden':                                       # greift an der Berührfläche an
            ort = (1 if fx > 0 else -1, -1)
        elif ort == 'rand':                                      # Seil: dort, wo es zieht
            ort = (0, (1 if fy > 0 else -1) * (-1 if name in druck else 1)) if abs(fy) > abs(fx) else ((1 if fx > 0 else -1) * (-1 if name in druck else 1), 0)
        elif ort == 'seite':
            ort = (1 if fx > 0 else -1, 0.3)
        n = math.hypot(fx, fy)
        laenge = 62 if name in kurz else n * px
        x, y = ort[0] * b / 2, -ort[1] * h / 2
        if ort[1] == -1 and fx:
            y -= 4                                               # Pfeil liegt sonst genau auf der Bodenlinie
        dx, dy = fx / n * laenge, -fy / n * laenge
        fuss = (x, y)
        if name in druck:
            x, y = x - dx, y - dy
        s += pfeil(x, y, dx, dy, farbe, bruch=(name in kurz) * (0.25 if name == 'F_N' else 0.62),
                   mehr=f' data-kraft="{name}" data-n="{fx:.4f};{fy:.4f}" data-px="{dx:.3f};{dy:.3f}" data-kurz="{int(name in kurz)}"')
        s += f'<circle cx="{z(fuss[0])}" cy="{z(fuss[1])}" r="3" fill="{farbe}"/>' if name not in druck else ''
        breite = 14 + 7 * len(index)
        if name in ('F_Schub', 'F_K'):                                    # der Pfeil läuft über den Körper: Beschriftung vor dem Angriffspunkt
            s += zeichen(x - 7, y + 5, 'F', index, 'end', farbe)
            grenzen += [(x - 7 - breite, y + 12)]
        elif name in druck:                                      # Beschriftung am Anfang des Pfeils
            if abs(dx) > abs(dy):
                r = 1 if dx > 0 else -1
                s += zeichen(x - 5 * r, y + 5, 'F', index, 'end' if r > 0 else 'start', farbe)
                grenzen += [(x - r * (5 + breite), y + 10), (x, y - 12)]
            else:
                s += zeichen(x + 8, y + (12 if dy > 0 else 0), 'F', index, 'start', farbe)
                grenzen += [(x + 8 + breite, y + 10), (x, y - 4)]
        elif abs(dx) > abs(dy):
            ex = x + dx + (5 if dx > 0 else -5)
            s += zeichen(ex, y + dy + (-2 if KRAFT[name][3] == 'boden' else 5), 'F', index, 'start' if dx > 0 else 'end', farbe)
            grenzen += [(ex + (breite if dx > 0 else -breite), y + 12), (ex, y - 12)]
        else:
            nach_links = name in links
            ey = y + dy + (6 if dy < 0 else 2)
            if ort[1] == -1 and 0 < -dy - h < 14:                # Spitze knapp über dem Körper: Beschriftung nicht auf die Kante
                ey -= 5
            tx = x + dx                                          # schräges Seil: Beschriftung an der Spitze
            s += zeichen(tx + (-8 if nach_links else 8), ey, 'F', index, 'end' if nach_links else 'start', farbe)
            grenzen += [(tx + (-8 - breite if nach_links else 8 + breite), ey), (tx, ey + 8), (tx, ey - 14)]
        teile.append(f'{wort} {richtung(fx, fy)}')
    # Gesamtkraft getrennt vom Körper: bei waagrechten Kräften rechts darüber, bei senkrechten daneben
    gx, gy = sum(f[0] for f in kraefte.values()), sum(f[1] for f in kraefte.values())
    n, gross = math.hypot(gx, gy), max(math.hypot(*f) for f in kraefte.values())
    quer = any(abs(fx) > abs(fy) for fx, fy in kraefte.values())
    rand, hoch = (b / 2 + 14 if wand else 14, -h / 2 - 16) if quer else (max(p[0] for p in grenzen) + 26, 0)
    if not ges:
        pass
    elif n < 1e-6 * gross:
        s += zeichen(rand, hoch + 5, 'F', 'ges', 'start', TINTE, ' = 0')
        grenzen += [(rand + 66, hoch), (rand, hoch - 14)]
        teile.append('die Kräfte heben sich auf')
    else:
        dx, dy = gx * px, -gy * px
        x, y = rand + max(0, -dx), hoch - dy / 2
        s += pfeil(x, y, dx, dy, TINTE, 4,
                   mehr=f' data-kraft="F_ges" data-n="{gx:.4f};{gy:.4f}" data-px="{dx:.3f};{dy:.3f}" data-kurz="0"')
        if quer:
            s += zeichen(rand, y - 12, 'F', 'ges')
        else:
            s += zeichen(x + 11, 5, 'F', 'ges')
            grenzen += [(x + 46, 0)]
        grenzen += [(rand + max(46, abs(dx) + 4), y), (rand, y - 28 if quer else -26)]
        teile.append(f'Gesamtkraft {richtung(gx, gy)}')
    xs, ys = [p[0] for p in grenzen], [p[1] for p in grenzen]
    x0, x1, y0, y1 = min(xs) - 6, max(xs) + 6, min(ys) - 6, max(ys) + 6
    if titel:
        y0 -= 20
        s += text(x0 + 4, y0 + 15, titel, 'start', TINTE, 14, ' font-weight="600"')
    alt = f'Kräfteskizze{" " + titel if titel else ""}: ' + ', '.join(teile) + '.'
    return svg(s, x0, y0, x1, y1, alt, f' data-masse="{masse}" data-a="{a[0]:.6f};{a[1]:.6f}" data-pxn="{px}" data-ges="{int(ges)}"')


# ── Kräfteskizze auf der schiefen Ebene ───────────────────────────────────────────────────────────
def hang(masse, winkel, laengs, px, titel='', koerper=(54, 32), ges=True, teile=True, fuell=FLAECHE, unten=46, oben=40, verkuerzt=False):
    """Körper auf einer Ebene, die nach rechts ansteigt. winkel in Grad, laengs = {Kurzname: Betrag in N, positiv hangaufwärts}.
    F_G, F_N und die Beschleunigung längs der Ebene ergeben sich daraus. teile: F_G in Komponenten zerlegt (gestrichelt).
    unten, oben: wie weit die Ebene mindestens über den Körper hinausreicht.
    verkuerzt: Statt F_G stehen nur ihre zwei Komponenten im Bild, F_N und die senkrechte Komponente sind verkürzt gezeichnet."""
    b, h = koerper
    w = math.radians(winkel)
    c, sn = math.cos(w), math.sin(w)
    P = lambda u, v: (u * c - v * sn, -(u * sn + v * c))         # u hangaufwärts, v senkrecht zur Ebene
    gewicht = masse * 9.81
    fh, fs = gewicht * sn, gewicht * c
    summe = sum(laengs.values()) - fh
    ruht = abs(summe) < 1e-6 * gewicht
    ab = max([unten] + [-f * px - b / 2 + 26 for f in laengs.values()] + [fh * px - b / 2 + 26])
    auf = max([oben] + [f * px + 26 for f in laengs.values()])
    r = 30 if winkel > 45 else min(108, max(40, 13 / math.tan(w)))                                                          # Bogen dort, wo α in den Keil passt
    ab = max(ab, (r + 28 + h / 2 * sn) / c - b / 2)              # α links von F_G
    A, B = P(-b / 2 - ab, -h / 2 - 1), P(b / 2 + auf, -h / 2 - 1)
    s = f'<polygon points="{z(A[0])},{z(A[1])} {z(B[0])},{z(B[1])} {z(B[0])},{z(A[1])}" fill="#f7f3ea" stroke="{FEIN}" stroke-width="1.6" stroke-linejoin="round"/>'
    s += f'<path d="M{z(A[0] + r)} {z(A[1])} A{r} {r} 0 0 0 {z(A[0] + r * c)} {z(A[1] - r * sn)}" fill="none" stroke="{TINTE}" stroke-width="1.3"/>'
    if winkel < 7:                                               # im flachen Keil hat α keinen Platz: darunter
        s += zeichen(A[0] + r - 12, A[1] + 15, 'α')
    else:
        s += zeichen(A[0] + (r + 6) * math.cos(w / 2), A[1] - 3 if winkel < 18 else A[1] - (r + 6) * math.sin(w / 2) + 5, 'α')
    s += '<polygon points="' + ' '.join('{},{}'.format(*map(z, P(u, v))) for u, v in ((-b / 2, -h / 2), (b / 2, -h / 2), (b / 2, h / 2), (-b / 2, h / 2))) + f'" fill="{fuell}" stroke="{GRAU}" stroke-width="1.6" stroke-linejoin="round"/>'
    grenzen, worte = [A, B, (B[0], A[1] + 14 * (winkel < 7)), P(-b / 2, h / 2), P(b / 2, h / 2)], []

    def name(x, y, dx, dy, index, farbe, sym='F', anker=None):
        """Beschriftung hinter der Pfeilspitze, waagrecht gesetzt."""
        n = math.hypot(dx, dy)
        ex, ey = dx / n, dy / n
        breite = 14 + 7 * len(index)
        anker = anker or ('start' if ex > 0.35 else 'end' if ex < -0.35 else 'middle')
        tx, ty = x + 6 * ex, y + 6 * ey + (0 if ey < -0.6 else 13 if ey > 0.6 else 5)
        links = {'start': 0, 'end': -breite, 'middle': -breite / 2}[anker]
        grenzen.extend([(tx + links, ty - 14), (tx + links + breite, ty + 8)])
        return zeichen(tx, ty, sym, index, anker, farbe)

    rot = KRAFT['F_G'][2]
    if teile:
        ecke, tief = P(-fh * px, -fs * px), 74 if verkuerzt else fs * px
        for k, index, (u, v), kraft in (('F_H', 'H', (-fh * px, 0), (-fh * c, -fh * sn)), ('F_Gs', 'G⊥', (0, -tief), (fs * sn, -fs * c))):
            x, y = P(u, v)
            n = math.hypot(x, y)
            if not verkuerzt:
                s += linie(x, y, *ecke, FEIN, 1.2, ' stroke-dasharray="3 3"')
            elif k == 'F_Gs':
                s += ''.join(linie(x * q - 6 * c, y * q + 2, x * q + 6 * c, y * q - 6, rot, 1.6) for q in (0.62, 0.7))
            s += (f'<g data-komp="{k}" data-n="{kraft[0]:.4f};{kraft[1]:.4f}" data-kurz="{int(verkuerzt and k == "F_Gs")}">' + linie(0, 0, x * (1 - 7 / n), y * (1 - 7 / n), rot, 2, ' stroke-dasharray="6 4"')
                  + spitze(x, y, math.atan2(y, x), 9, rot) + '</g>')
            if k == 'F_H' and n < b / 2 + 4:                     # Spitze im Körper: Beschriftung daneben
                x, y = P(-b / 2, 0)
            if k == 'F_H' and any(f < 0 for f in laengs.values()):    # Platz für die Reibungskraft darunter
                x, y = x - 9 * sn, y - 9 * c
            s += name(x, y, x, y, index, rot, anker='start' if k == 'F_Gs' else None)
        worte.append('Gewichtskraft zerlegt in Hangabtriebskraft und Komponente senkrecht zur Ebene')
    kraefte = {'F_G': ((0, -gewicht), (0, 0)), 'F_N': ((-fs * sn, fs * c), (-0.2 * b if summe >= 0 or ruht else 0.2 * b, -h / 2))}
    if verkuerzt:
        del kraefte['F_G']
    for k, f in laengs.items():
        kraefte[k] = ((f * c, f * sn), ((b / 2 if f > 0 else -b / 2), {'rand': 0, 'seite': 0.2 * h}.get(KRAFT[k][3], -h / 2 + 4)))
    for k, ((fx, fy), ort) in kraefte.items():
        index, wort, farbe, _ = KRAFT[k]
        x, y = P(*ort)
        q = 74 / math.hypot(fx, fy) if verkuerzt and k == 'F_N' else px
        dx, dy = fx * q, -fy * q
        s += pfeil(x, y, dx, dy, farbe, bruch=0.8 if q != px else 0, mehr=f' data-kraft="{k}" data-n="{fx:.4f};{fy:.4f}" data-px="{dx:.3f};{dy:.3f}" data-kurz="{int(q != px)}"')
        s += f'<circle cx="{z(x)}" cy="{z(y)}" r="{2.2 if math.hypot(dx, dy) < 16 else 3}" fill="{farbe}"/>'
        tx, ty = x + dx, y + dy
        if k in laengs and ort[1] < 0:                           # an der Berührfläche: Beschriftung neben der Geraden, hangabwärts im Keil
            if laengs[k] > 0:
                tx, ty = tx - 9 * sn, ty - 9 * c
            elif winkel > 45:                                    # im Keil, rechts von F_G
                tx, ty = tx + 42 * sn, ty + 2 * c
            else:                                                # vor der Spitze, über der Ebene
                tx, ty = tx - 9 * c - 8 * sn, ty + 9 * sn - 8 * c - 2
        s += name(tx, ty, dx, dy, index, farbe, anker='end' if k == 'F_G' and teile and winkel < 25 else 'middle' if k in laengs and laengs[k] < 0 else None)
        lage = {'F_G': 'senkrecht nach unten', 'F_N': 'senkrecht zur Ebene'}.get(k) or ('hangaufwärts' if laengs[k] > 0 else 'hangabwärts')
        worte.append(f'{wort} {lage}')
    if ges and ruht:
        x, y = P(b / 2 + 8, h / 2 + 34)
        s += zeichen(x, y, 'F', 'ges', 'start', TINTE, ' = 0')
        grenzen += [(x + 66, y), (x, y - 14)]
        worte.append('die Kräfte heben sich auf')
    elif ges:                                                    # getrennt vom Körper, längs der Ebene, auf der Seite ohne F_N
        r = 1 if summe > 0 else -1
        L = abs(summe) * px
        u0 = 0.2 * b * -r + r * 26
        x, y = P(u0, h / 2 + 16)
        dx, dy = r * L * c, -r * L * sn
        s += pfeil(x, y, dx, dy, TINTE, 4, mehr=f' data-kraft="F_ges" data-n="{summe * c:.4f};{summe * sn:.4f}" data-px="{dx:.3f};{dy:.3f}" data-kurz="0"')
        tx, ty = P(u0 + r * max(L / 2, 12), h / 2 + 30)
        s += zeichen(tx, ty, 'F', 'ges', 'end' if r < 0 else 'middle')
        grenzen += [(x + dx, y + dy), (tx - 34 if r < 0 else tx - 18, ty - 14), (tx + 18, ty)]
        worte.append('Gesamtkraft ' + ('hangaufwärts' if r > 0 else 'hangabwärts'))
    xs, ys = [p[0] for p in grenzen], [p[1] for p in grenzen]
    x0, x1, y0, y1 = min(xs) - 6, max(xs) + 6, min(ys) - 6, max(ys) + 6
    if titel:
        y0 -= 20
        s += text(x0 + 4, y0 + 15, titel, 'start', TINTE, 14, ' font-weight="600"')
    alt = f'Kräfteskizze auf der schiefen Ebene{" " + titel if titel else ""}: ' + ', '.join(worte) + '.'
    a = 0 if ruht else summe / masse
    return svg(s, x0, y0, x1, y1, alt, f' data-masse="{masse}" data-a="{a * c:.6f};{a * sn:.6f}" data-pxn="{px}" data-ges="{int(ges)}"')


def von_oben(masse, v, r, name, px, koerper, radius=78, winkel=-35, mehr=''):
    """Kreisbahn von oben (Gegenuhrzeigersinn). Die Kraft name zeigt zum Mittelpunkt, v liegt an der Bahn an. koerper: SVG um (0, 0), Fahrtrichtung nach rechts."""
    w = math.radians(winkel)
    x, y = radius * math.cos(w), -radius * math.sin(w)
    f = masse * v * v / r
    s = f'<circle cx="0" cy="0" r="{radius}" fill="none" stroke="{FEIN}" stroke-width="1.6"{STRICH}/>' + mehr + kreis(0, 0, 3, TINTE) + text(-8, -8, 'M', 'end')
    s += f'<g transform="translate({z(x)} {z(y)}) rotate({z(-winkel - 90)})">{koerper}</g>'
    index, wort, farbe, _ = KRAFT[name]
    fx, fy = -f * math.cos(w), -f * math.sin(w)
    s += pfeil(x, y, fx * px, -fy * px, farbe, mehr=f' data-kraft="{name}" data-n="{fx:.6f};{fy:.6f}" data-px="{fx * px:.3f};{-fy * px:.3f}" data-kurz="0"')
    s += f'<circle cx="{z(x)}" cy="{z(y)}" r="3" fill="{farbe}"/>' + zeichen(x + fx * px * 0.86 + 12 * math.sin(w), y - fy * px * 0.86 - 13 * math.cos(w), 'F', index, 'middle', farbe)
    tx, ty = -math.sin(w) * 46, -math.cos(w) * 46
    s += pfeil(x, y, tx, ty, GRUEN, 2.2) + zeichen(x + tx + 7, y + ty + 6, 'v', '', 'start', GRUEN)
    R = radius + 24
    alt = f'Kreisbahn von oben: {wort} zum Mittelpunkt M, Geschwindigkeit entlang der Bahn.'
    return svg(s, -R, -R, max(R, x + tx + 26), R, alt, f' data-oben="1" data-masse="{masse}" data-a="{fx / masse:.6f};{fy / masse:.6f}" data-pxn="{px}" data-ges="0"')


# ── Diagramm ──────────────────────────────────────────────────────────────────────────────────────
def vt(punkte, tmax, vmax, vschritt, alt, phasen=()):
    b, h = 250, 130
    X, Y = lambda t: t / tmax * b, lambda v: -v / vmax * h
    s = ''
    for t in range(tmax + 1):
        s += linie(X(t), 0, X(t), -h, '#ddd5c6', 1) + text(X(t), 17, str(t), gr=13)
    for i in range(round(vmax / vschritt) + 1):
        v = i * vschritt
        s += linie(0, Y(v), b, Y(v), '#ddd5c6', 1) + text(-7, Y(v) + 4.5, f'{v:.1f}', 'end', gr=13)
    s += pfeil(0, 0, b + 16, 0, TINTE, 1.6) + pfeil(0, 0, 0, -h - 16, TINTE, 1.6)
    s += text(b + 16, 34, '<tspan font-style="italic">t</tspan> [s]', 'end') + text(8, -h - 12, '<tspan font-style="italic">v</tspan> [m/s]', 'start')
    zug = ' '.join(f'{z(X(t))},{z(Y(v))}' for t, v in punkte)
    s += f'<polyline points="{zug}" fill="none" stroke="{GRUEN}" stroke-width="3" stroke-linejoin="round"/>'
    for mitte, name in phasen:
        s += kreis(X(mitte), -14, 9, '#fff', GRAU, 1.2) + text(X(mitte), -9.5, name, farbe=GRAU, gr=13)
    return svg(s, -36, -h - 30, b + 22, 40, alt, ' data-vt="' + ' '.join(f'{t};{v}' for t, v in punkte) + '"')


def graph(kurven, xmax, xschritt, ymax, yschritt, xname, yname, alt, flaechen=(), punkte=(), ymin=0):
    """Diagramm aus Geradenstücken. kurven: [(Punkte, Farbe, Name, (x, y) des Namens in Achsenwerten)], xname und yname: (Zeichen, Index, Einheit).
    flaechen: [(Eckpunkte, Farbe, Name, (x, y))] in Achsenwerten, hell gefüllt; punkte: [(x, y, Name, Anker)] mit Punkt und Beschriftung.
    ymin: unterster Wert (null oder negativ, Vielfaches von yschritt); die x-Achse bleibt bei null, ihre Zahlen stehen unter dem Diagramm."""
    b, h = 250, 140
    X, Y = lambda x: x / xmax * b, lambda y: -y / (ymax - ymin) * h
    s, tief, oben = '', Y(ymin), Y(ymax)
    for i in range(round(xmax / xschritt) + 1):
        s += linie(X(i * xschritt), tief, X(i * xschritt), oben, '#ddd5c6', 1) + text(X(i * xschritt), tief + 17, z(i * xschritt), gr=13)
    for i in range(round(ymin / yschritt), round(ymax / yschritt) + 1):
        s += linie(0, Y(i * yschritt), b, Y(i * yschritt), '#ddd5c6', 1) + text(-7, Y(i * yschritt) + 4.5, z(i * yschritt).replace('-', '−'), 'end', gr=13)
    s += pfeil(0, 0, b + 16, 0, TINTE, 1.6) + pfeil(0, tief, 0, -h - 16, TINTE, 1.6)
    for ecken, farbe, name, ort in flaechen:
        s = '<polygon points="' + ' '.join(f'{z(X(x))},{z(Y(y))}' for x, y in ecken) + f'" fill="{farbe}" fill-opacity="0.22"/>' + s + (text(X(ort[0]), Y(ort[1]), name, farbe=farbe, mehr=' font-weight="600"') if name else '')
    achse = lambda n: '<tspan font-style="italic"' + (' font-family="var(--serif)"' if n[0] == 'ϑ' else '') + f'>{n[0]}</tspan>' + (f'<tspan dy="4" font-size="11">{n[1]}</tspan><tspan dy="-4">' if n[1] else '<tspan>') + f' [{n[2]}]</tspan>'
    s += text(b + 16, tief + 34, achse(xname), 'end') + text(8, oben - 12, achse(yname), 'start')
    for zug, farbe, name, ort in kurven:
        s += '<polyline points="' + ' '.join(f'{z(X(x))},{z(Y(y))}' for x, y in zug) + f'" fill="none" stroke="{farbe}" stroke-width="3" stroke-linejoin="round"/>'
        if name:
            s += text(X(ort[0]), Y(ort[1]), name, farbe=farbe, mehr=' font-weight="600"')
    for x, y, name, anker in punkte:
        s += kreis(X(x), Y(y), 3.6, TINTE) + (text(X(x) + {'start': 7, 'end': -7, 'middle': 0}[anker], Y(y) - 8, name, anker) if name else '')
    links = max(36, 14 + 7.4 * max(len(z(i * yschritt)) for i in range(round(ymin / yschritt), round(ymax / yschritt) + 1)))
    return svg(s, -links, oben - 30, b + 22, tief + 40, alt, ' data-graph="1"')


# ── Bausteine der Ausgangsfiguren ─────────────────────────────────────────────────────────────────
def boden(x0, x1, y=0):
    s = linie(x0, y, x1, y, GRAU, 2)
    x = x0 + 4
    while x < x1 - 6:
        s += linie(x, y + 8, x + 7, y + 1, FEIN, 1.2)
        x += 11
    return s


def rad(x, r, y=0):
    return kreis(x, y - r, r, '#5a5040', TINTE) + kreis(x, y - r, r * 0.35, '#efeade', TINTE, 1)


def person(x, y=0, richtung=1):
    """Schiebende Person, Hände bei (x, y - 50), Füsse dahinter."""
    r = richtung
    st = f' stroke="{GRAU}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    P = lambda *p: ' '.join(f'{z(x + r * a)},{z(y - b)}' for a, b in p)
    return (f'<polyline points="{P((-28, 57), (-45, 34), (-34, 19), (-42, 4), (-36, 4))}"{st}/><polyline points="{P((-45, 34), (-56, 19), (-70, 4), (-64, 4))}"{st}/>'
            f'<polyline points="{P((-28, 57), (-16, 48), (-3, 50))}"{st.replace("7", "5", 1)}/>' + kreis(x - r * 20, y - 72, 9, GRAU, GRAU))


def winde(x, seil, r=13):
    """Seilwinde auf dem Boden: Das Seil kommt auf der Höhe seil von links und läuft unten auf die Trommel."""
    s = kreis(x, seil - r, r, FLAECHE) + kreis(x, seil - r, r - 4, 'none', FEIN, 1.4) + kreis(x, seil - r, r - 7, 'none', FEIN, 1.4)
    s += linie(x - 17, -5, x, seil - r, GRAU, 4.5) + linie(x + 17, -5, x, seil - r, GRAU, 4.5) + kreis(x, seil - r, 3.4, TINTE)
    return s + recht(x - 24, -6, 48, 5, GRAU)


def fachwerk(x1, y1, x2, y2, breite, schritte):
    """Gitterträger zwischen zwei Punkten (waagrecht oder senkrecht)."""
    senk = x1 == x2
    q = lambda t, seite: ((x1 + seite * breite / 2, y1 + t * (y2 - y1)) if senk else (x1 + t * (x2 - x1), y1 + seite * breite / 2))
    zug = ' '.join('{},{}'.format(*map(z, q(i / schritte, 1 if i % 2 else -1))) for i in range(schritte + 1))
    s = f'<polyline points="{zug}" fill="none" stroke="{GRAU}" stroke-width="1.3"/>'
    for seite in (-1, 1):
        s += linie(*q(0, seite), *q(1, seite), GRAU, 2.6)
    return s + linie(*q(0, -1), *q(0, 1), GRAU, 2) + linie(*q(1, -1), *q(1, 1), GRAU, 2)


def gleich(figuren):
    """Gibt mehreren Kräfteskizzen denselben Rahmen, damit die Körper auf gleicher Höhe und die Titel bündig stehen."""
    r = [[float(x) for x in re.search(r'viewBox="([^"]+)"', f).group(1).split()] for f in figuren]
    x0, y0 = min(a[0] for a in r), min(a[1] for a in r)
    b, h = max(a[0] + a[2] for a in r) - x0, max(a[1] + a[3] for a in r) - y0
    aus = []
    for f in figuren:
        f = re.sub(r'viewBox="[^"]+" style="[^"]+"', f'viewBox="{z(x0)} {z(y0)} {z(b)} {z(h)}" style="width:{z(b * 1.12)}px"', f)
        aus.append(re.sub(r'<text x="[^"]+" y="[^"]+"( text-anchor="start" font-size="14" fill="[^"]+" font-weight="600")', rf'<text x="{z(x0 + 4)}" y="{z(y0 + 15)}"\1', f))
    return aus


def mass(x1, x2, y, beschriftung):
    """Masspfeil mit Beschriftung darunter."""
    return (linie(x1, y - 7, x1, y + 7, TINTE, 1.2) + linie(x2, y - 7, x2, y + 7, TINTE, 1.2) + linie(x1 + 4, y, x2 - 4, y, TINTE, 1.2)
            + spitze(x1, y, math.pi, 8, TINTE) + spitze(x2, y, 0, 8, TINTE) + text((x1 + x2) / 2, y + 18, beschriftung))


def feder(x, y1, y2, r=9, windungen=8, farbe=TINTE):
    """Senkrechte Schraubenfeder von y1 bis y2, an beiden Enden mit einem geraden Stück."""
    a, e = y1 + 7, y2 - 7
    n = 2 * windungen
    p = [(x, y1), (x, a)] + [(x + (r if i % 2 else -r), a + (i + 0.5) * (e - a) / n) for i in range(n)] + [(x, e), (x, y2)]
    return '<polyline points="' + ' '.join(f'{z(u)},{z(v)}' for u, v in p) + f'" fill="none" stroke="{farbe}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>'


def mass_senkrecht(x, y1, y2, beschriftung):
    """Senkrechter Masspfeil, Beschriftung links davon."""
    return (linie(x - 7, y1, x + 7, y1, TINTE, 1.2) + linie(x - 7, y2, x + 7, y2, TINTE, 1.2) + linie(x, y1 + 4, x, y2 - 4, TINTE, 1.2)
            + spitze(x, y1, -math.pi / 2, 8, TINTE) + spitze(x, y2, math.pi / 2, 8, TINTE) + text(x - 9, (y1 + y2) / 2 + 5, beschriftung, 'end'))


def winkelbogen(x, y, winkel, r=44, beschriftung='α'):
    """Waagrechte Hilfslinie mit Bogen und Winkelzeichen, Scheitel (x, y), die Ebene steigt nach rechts an."""
    w = math.radians(winkel)
    return (f'<path d="M{z(x + r)} {z(y)} A{r} {r} 0 0 0 {z(x + r * math.cos(w))} {z(y - r * math.sin(w))}" fill="none" stroke="{TINTE}" stroke-width="1.3"/>'
            + text(x + (r + 6) * math.cos(w / 2), y - (r + 6) * math.sin(w / 2) + 5, beschriftung, 'start'))


def gedreht(x, y, winkel, inhalt):
    """inhalt in Koordinaten der Ebene: Ursprung am unteren Ende, x hangaufwärts, y wie im SVG nach unten."""
    return f'<g transform="translate({z(x)} {z(y)}) rotate({z(-winkel)})">{inhalt}</g>'


STRICH = ' stroke-dasharray="5 4"'
