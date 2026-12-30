r"""Figuren der Lernpfade als SVG, erzeugt aus Zahlenwerten.

  plan(...)      Kräfteskizze eines freigeschnittenen Körpers (Lösungsfigur). Die Pfeile sind massstäblich und tragen ihre
                 Werte als data-Attribute; scripts/verify_lernpfade.py misst die gezeichneten Pfeile nach.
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
    w, kopf = math.atan2(dy, dx), min(10, 0.7 * n)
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
    return pfeil(x, y, laenge, 0, GRUEN, 2.2) + zeichen(x + laenge / 2, y - 7, 'v', index, 'middle', GRUEN, zusatz)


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
        if name == 'F_Schub':                                    # der Pfeil läuft über den Körper: Beschriftung vor dem Angriffspunkt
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
            s += zeichen(x + (-8 if nach_links else 8), ey, 'F', index, 'end' if nach_links else 'start', farbe)
            grenzen += [(x + (-8 - breite if nach_links else 8 + breite), ey), (x, ey + 8), (x, ey - 14)]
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
        grenzen += [(rand + max(46, abs(dx) + 4), y), (rand, y - 28 if quer else -26)]
        teile.append(f'Gesamtkraft {richtung(gx, gy)}')
    xs, ys = [p[0] for p in grenzen], [p[1] for p in grenzen]
    x0, x1, y0, y1 = min(xs) - 6, max(xs) + 6, min(ys) - 6, max(ys) + 6
    if titel:
        y0 -= 20
        s += text(x0 + 4, y0 + 15, titel, 'start', TINTE, 14, ' font-weight="600"')
    alt = f'Kräfteskizze{" " + titel if titel else ""}: ' + ', '.join(teile) + '.'
    return svg(s, x0, y0, x1, y1, alt, f' data-masse="{masse}" data-a="{a[0]:.6f};{a[1]:.6f}" data-pxn="{px}" data-ges="{int(ges)}"')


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


def graph(kurven, xmax, xschritt, ymax, yschritt, xname, yname, alt):
    """Diagramm aus Geradenstücken. kurven: [(Punkte, Farbe, Name, (x, y) des Namens in Achsenwerten)], xname und yname: (Zeichen, Index, Einheit)."""
    b, h = 250, 140
    X, Y = lambda x: x / xmax * b, lambda y: -y / ymax * h
    s = ''
    for i in range(round(xmax / xschritt) + 1):
        s += linie(X(i * xschritt), 0, X(i * xschritt), -h, '#ddd5c6', 1) + text(X(i * xschritt), 17, z(i * xschritt), gr=13)
    for i in range(round(ymax / yschritt) + 1):
        s += linie(0, Y(i * yschritt), b, Y(i * yschritt), '#ddd5c6', 1) + text(-7, Y(i * yschritt) + 4.5, z(i * yschritt), 'end', gr=13)
    s += pfeil(0, 0, b + 16, 0, TINTE, 1.6) + pfeil(0, 0, 0, -h - 16, TINTE, 1.6)
    achse = lambda n: f'<tspan font-style="italic">{n[0]}</tspan>' + (f'<tspan dy="4" font-size="11">{n[1]}</tspan><tspan dy="-4">' if n[1] else '<tspan>') + f' [{n[2]}]</tspan>'
    s += text(b + 16, 34, achse(xname), 'end') + text(8, -h - 12, achse(yname), 'start')
    for punkte, farbe, name, ort in kurven:
        s += '<polyline points="' + ' '.join(f'{z(X(x))},{z(Y(y))}' for x, y in punkte) + f'" fill="none" stroke="{farbe}" stroke-width="3" stroke-linejoin="round"/>'
        if name:
            s += text(X(ort[0]), Y(ort[1]), name, farbe=farbe, mehr=' font-weight="600"')
    return svg(s, -36, -h - 30, b + 22, 40, alt, ' data-graph="1"')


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


STRICH = ' stroke-dasharray="5 4"'
