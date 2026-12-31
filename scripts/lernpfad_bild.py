r"""Weitere Figuren der Lernpfade aus Zahlenwerten, von scripts/verify_lernpfade.py nachgemessen. Bausteine und Kräfteskizze: lernpfad_figuren.py.

  hebel(...)     Kräfte an einem waagrechten Balken, mit Hebelarmen und Drehpunkt. Der Selbsttest misst Pfeile und Angriffspunkte
                 und rechnet die Summe der Momente und der Kräfte nach.
  vektoren(...)  Kräfte an einem Punkt oder aneinandergehängt, mit Resultierender, Komponenten und Winkeln.
  bilanz(...)    Energiebalken: je Zustand eine Säule, die Anteile gestapelt. Alle Säulen sind gleich hoch.
  fluss(...)     Energieflussbild: Breite der Ströme im Massstab, oben die Nutzenergie, die übrigen zweigen nach unten ab.

Alle geben ein SVG zurück und taugen als figur_loesung; als Ausgangsfigur nur, wenn sie nichts verraten.
"""
import math

from lernpfad_figuren import FEIN, FLAECHE, GRAU, GRUEN, TINTE, linie, mass, pfeil, recht, spitze, svg, text, z, zeichen

ROT, BLAU, ORANGE, LILA, BERNSTEIN = '#b3261e', '#1f5fa8', '#b85a00', '#6a3d9a', '#8a4a0e'


def _breite(index, zusatz=''):
    return 14 + 7 * len(index) + 7.6 * len(zusatz)


def hebel(laenge, kraefte, pxm, pxn, masse=(), dreh=0, alle=True, gleich=True, alt='', zeige_dreh=False, dick=10, titel=''):
    """Balken der Länge laenge (m), freigeschnitten. pxm Bildpunkte je Meter, pxn je Newton.
    kraefte: [(Index, Ort in m, Fx, Fy, Farbe)] in N, Fy nach oben positiv; ein sechster Eintrag 'l' oder 'r' setzt die Beschriftung links oder rechts.
    masse: [(von, bis, Beschriftung, Zeile 0, 1, …)] in m, unter den Pfeilen. dreh: Drehpunkt der Momentensumme (m).
    alle: Es sind alle Kräfte gezeichnet, ihre Summe ist null. gleich=False: kein Gleichgewicht. zeige_dreh: Dreieck am Drehpunkt."""
    s = recht(0, -dick / 2, laenge * pxm, dick, FLAECHE, GRAU, 2)
    xs, ys = [0, laenge * pxm], [-dick / 2 - 6, dick / 2 + 6]
    if zeige_dreh:
        x = dreh * pxm
        s += f'<polygon points="{z(x)},{dick / 2} {z(x - 11)},{dick / 2 + 18} {z(x + 11)},{dick / 2 + 18}" fill="#fff" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
        ys.append(dick / 2 + 20)
    worte = []
    for index, ort, fx, fy, farbe, *seite in kraefte:
        x, dx, dy = ort * pxm, fx * pxn, -fy * pxn
        s += (f'<g data-last="F_{index}" data-n="{ort:.6f};{fx:.4f};{fy:.4f}">' + pfeil(x, 0, dx, dy, farbe) + '</g>'
              + f'<circle cx="{z(x)}" cy="0" r="3" fill="{farbe}"/>')
        links = seite == ['l'] or (not seite and dx < 0)
        if abs(dx) > abs(dy):                                    # fast waagrecht: Beschriftung über der Spitze
            tx, ty, anker = x + dx, dy - 9, 'middle'
        else:
            tx, ty, anker = x + dx + (-8 if links else 8), dy + (8 if dy < 0 else 0), 'end' if links else 'start'
        s += zeichen(tx, ty, 'F', index, anker, farbe)
        b = _breite(index)
        xs += [x, x + dx, tx - (b if anker == 'end' else b / 2 if anker == 'middle' else 0), tx + (b if anker == 'start' else b / 2 if anker == 'middle' else 0)]
        ys += [dy, ty - 14, ty + 8]
        worte.append(f'F {index} {"nach oben" if fy > 0 else "nach unten"} bei {ort:g} m')
    unten = max(ys) + 14
    for von, bis, name, *zeile in masse:
        y = unten + 34 * (zeile[0] if zeile else 0)
        for q in (von, bis):                                     # Hilfslinie vom Balken bis zum Mass
            s = linie(q * pxm, dick / 2 + 2, q * pxm, y - 7, FEIN, 1, ' stroke-dasharray="2 3"') + s
        s += mass(von * pxm, bis * pxm, y, name)
        ys.append(y + 24)
        halb = 4 * len(name)
        xs += [(von + bis) / 2 * pxm - halb, (von + bis) / 2 * pxm + halb]
    x0, x1, y0, y1 = min(xs) - 8, max(xs) + 8, min(ys) - 6, max(ys) + 4
    if titel:
        y0 -= 20
        s += text(x0 + 4, y0 + 15, titel, 'start', TINTE, 14, ' font-weight="600"')
    return svg(s, x0, y0, x1, y1, alt or 'Freigeschnittener Balken: ' + ', '.join(worte) + '.',
               f' data-hebel="{pxn};{pxm};{dreh};{int(alle)};{int(gleich)}" data-spann="{laenge}"')


def vektoren(kraefte, px, kette=False, res='', res_index='res', komponenten=(), winkel=(), achsen=False, alt='', titel=''):
    """kraefte: [(Index, Fx, Fy, Farbe)] in N. kette: aneinandergehängt statt vom gleichen Punkt aus. px: Bildpunkte je Newton.
    res: 'summe' zeichnet die Resultierende, 'null' verlangt Gleichgewicht, '' prüft nur die Pfeile.
    komponenten: Indizes, deren Komponenten längs x und y gestrichelt dazukommen (F_x, F_y; bei mehreren mit dem Index davor).
    winkel: [(von, bis, Radius, Beschriftung)] in Grad (ein fünfter Eintrag setzt die Beschriftung in eine andere Richtung), Gegenuhrzeigersinn ab der x-Achse, Scheitel im Punkt. achsen: x- und y-Achse."""
    s, xs, ys, worte = '', [0], [0], []

    def schild(x, y, dx, dy, index, farbe, sym='F'):
        n = math.hypot(dx, dy)
        ex, ey, b = dx / n, dy / n, _breite(index)
        anker = 'start' if ex > 0.35 else 'end' if ex < -0.35 else 'middle'
        tx, ty = x + 7 * ex, y + 7 * ey + (0 if ey < -0.6 else 13 if ey > 0.6 else 5)
        li = {'start': 0, 'end': -b, 'middle': -b / 2}[anker]
        xs.extend([tx + li, tx + li + b])
        ys.extend([ty - 14, ty + 8])
        return zeichen(tx, ty, sym, index, anker, farbe)

    if achsen:
        weit = max(max(abs(a), abs(b)) for _, a, b, _ in kraefte) * px + 24
        r, l = (weit if any(k[i] * v > 0 for k in kraefte) else 18 for i, v in ((1, 1), (1, -1)))
        o, u = (weit if any(k[2] * v > 0 for k in kraefte) else 18 for v in (1, -1))
        s += pfeil(-l, 0, l + r, 0, GRAU, 1.2) + pfeil(0, u, 0, -o - u, GRAU, 1.2) + text(r + 4, 15, 'x', 'start', GRAU, 14, ' font-style="italic"') + text(-8, -o + 6, 'y', 'end', GRAU, 14, ' font-style="italic"')
        xs, ys = xs + [-l - 4, r + 14], ys + [u + 4, -o - 6]
    x = y = 0
    ecken = [(sum(k[1] for k in kraefte[:i]) * px, -sum(k[2] for k in kraefte[:i]) * px) for i in range(len(kraefte) + 1)]
    mx, my = (sum(e[i] for e in dict.fromkeys((round(a, 3), round(b, 3)) for a, b in ecken)) / len(dict.fromkeys((round(a, 3), round(b, 3)) for a, b in ecken)) for i in (0, 1))

    def aussen(x, y, dx, dy, weg):                               # Ort neben der Mitte eines Pfeils, auf der Seite weg vom Vieleck
        n = math.hypot(dx, dy)
        qx, qy = dy / n, -dx / n
        r = 1 if (x + dx / 2 - mx) * qx + (y + dy / 2 - my) * qy >= -1e-6 else -1
        qx, qy = r * qx, r * qy
        return x + dx / 2 + weg * qx, y + dy / 2 + weg * qy + 5 + 4 * max(0, qy), 'start' if qx > 0.35 else 'end' if qx < -0.35 else 'middle'

    for index, fx, fy, farbe in kraefte:
        dx, dy = fx * px, -fy * px
        if index in komponenten:
            vor = '' if len(komponenten) == 1 else index + ','
            for name, (ax, ay), (bx, by) in ((vor + 'x', (0, 0), (dx, 0)), (vor + 'y', (0, 0), (0, dy))):
                n = math.hypot(bx, by)
                if n < 1:
                    continue
                s += (f'<g data-vek="F_{name.replace(",", "")}" data-n="{fx if bx else 0:.4f};{fy if by else 0:.4f}" data-art="komp">'
                      + linie(x, y, x + bx * (1 - 7 / n), y + by * (1 - 7 / n), farbe, 2, ' stroke-dasharray="6 4"') + spitze(x + bx, y + by, math.atan2(by, bx), 9, farbe) + '</g>'
                      + linie(x + bx, y + by, x + dx, y + dy, FEIN, 1.2, ' stroke-dasharray="3 3"'))
                s += zeichen(x + bx / 2, y + (17 if dy < 0 else -8), 'F', name, 'middle', farbe) if bx else zeichen(x + (-8 if dx > 0 else 8), y + by / 2 + 5, 'F', name, 'end' if dx > 0 else 'start', farbe)
                b = _breite(name)
                xs += [x + bx / 2 - b / 2, x + bx / 2 + b / 2] if bx else [x - 8 - b if dx > 0 else x + 8 + b]
                ys += [y + 26 if dy < 0 else y - 24] if bx else []
        s += f'<g data-vek="F_{index}" data-n="{fx:.4f};{fy:.4f}" data-art="kraft">' + pfeil(x, y, dx, dy, farbe) + '</g>'
        if kette:                                                # Beschriftung neben der Mitte des Pfeils, aussen
            tx, ty, anker = aussen(x, y, dx, dy, 10)
            s += zeichen(tx, ty, 'F', index, anker, farbe)
            xs += [tx - _breite(index), tx + _breite(index)]
            ys += [ty - 14, ty + 8]
        else:
            s += schild(x + dx, y + dy, dx, dy, index, farbe)
        xs.append(x + dx)
        ys.append(y + dy)
        worte.append(f'F {index}')
        if kette:
            x, y = x + dx, y + dy
    gx, gy = sum(k[1] for k in kraefte), sum(k[2] for k in kraefte)
    if res == 'summe':
        s += f'<g data-vek="F_res" data-n="{gx:.4f};{gy:.4f}" data-art="res">' + pfeil(0, 0, gx * px, -gy * px, TINTE, 4) + '</g>'
        if kette:
            tx, ty, anker = aussen(0, 0, gx * px, -gy * px, 12)
            s += zeichen(tx, ty, 'F', res_index, anker)
            xs += [tx - 36, tx + 36]
            ys += [ty - 14, ty + 8]
        else:
            s += schild(gx * px, -gy * px, gx, -gy, res_index, TINTE)
            if len(kraefte) == 2:                                # Kräfteparallelogramm
                for _, fx, fy, _ in kraefte:
                    s = linie(fx * px, -fy * px, gx * px, -gy * px, FEIN, 1.4, ' stroke-dasharray="4 4"') + s
        worte.append('Resultierende')
    for a, e, r, name, *wo in winkel:
        p = [(r * math.cos(math.radians(w)), -r * math.sin(math.radians(w))) for w in (a, e)]
        s += f'<path d="M{z(p[0][0])} {z(p[0][1])} A{r} {r} 0 {int(e - a > 180)} 0 {z(p[1][0])} {z(p[1][1])}" fill="none" stroke="{TINTE}" stroke-width="1.3"/>'
        m = math.radians(wo[0] if wo else (a + e) / 2)
        s += text((r + 9 + 4 * len(name)) * math.cos(m), -(r + 11) * math.sin(m) + 5, name)
    s += '' if kette else f'<circle cx="0" cy="0" r="3.6" fill="{TINTE}"/>'
    x0, x1, y0, y1 = min(xs) - 8, max(xs) + 8, min(ys) - 6, max(ys) + 6
    if titel:
        y0 -= 20
        s += text(x0 + 4, y0 + 15, titel, 'start', TINTE, 14, ' font-weight="600"')
    gross = max(math.hypot(k[1], k[2]) for k in kraefte)
    return svg(s, x0, y0, x1, y1, alt or ('Kräfte aneinandergehängt: ' if kette else 'Kräfte an einem Punkt: ') + ', '.join(worte) + '.', f' data-vektoren="{px};{res}" data-gross="{gross}"')


# Energieart: (Index, Farbe) wie im Trainer Energiebilanzen
ENERGIE = {'pot': ('pot', BERNSTEIN), 'kin': ('kin', '#2e7d32'), 'sp': ('sp', LILA), 'th': ('th', '#c0392b'), 'zu': ('zu', ORANGE), 'ab': ('ab', GRAU),
           'R': ('R', '#c0392b'), 'Motor': ('Motor', ORANGE), 'Brems': ('Brems', LILA)}


def bilanz(saeulen, hoehe=120, gleich=True, einheit='', alt=''):
    """saeulen: [(Titel, [(Art, Joule), …])], Arten aus ENERGIE, von unten nach oben gestapelt; höchste Säule hoehe Bildpunkte.
    einheit: 'J', 'kJ', 'MJ' schreibt den Wert neben das Zeichen, sonst steht nur das Zeichen."""
    gross = max(sum(j for _, j in teile) for _, teile in saeulen)
    px, b, s, x, worte = hoehe / gross, 44, '', 0, []
    teiler = {'': 1, 'J': 1, 'kJ': 1e3, 'MJ': 1e6}[einheit]
    schrift = lambda art, j: f' = {float(f"{j / teiler:.3g}"):g} {einheit}' if einheit else ''
    abstand = b + 22 + max(_breite(ENERGIE[a][0], schrift(a, j)) for _, teile in saeulen for a, j in teile)
    for i, (titel, teile) in enumerate(saeulen):
        y = 0
        for art, j in teile:
            if not j:
                continue
            index, farbe = ENERGIE[art]
            h = j * px
            s += (f'<rect x="{z(x)}" y="{y - h:.2f}" width="{b}" height="{h:.2f}" fill="{farbe}" fill-opacity="0.82" stroke="#fff" stroke-width="1"'
                  f' data-saeule="{i}" data-j="{j:.6g}" data-h="{h:.3f}"/>')
            s += zeichen(x + b + 6, y - h / 2 + 5, 'E', index, 'start', farbe, schrift(art, j))
            y -= h
        s += text(x + b / 2, 19, titel, gr=14, mehr=' font-weight="600"')
        worte.append(f'{titel}: ' + ' und '.join(f'E {ENERGIE[a][0]}' for a, j in teile if j))
        x += abstand
    s += linie(-10, 0, x - abstand + b + 10, 0, TINTE, 1.8)
    links = max(10, 4.2 * max(len(t) for t, _ in saeulen) - b / 2)
    return svg(s, -links - 4, -hoehe - 14, x - 6, 28, alt or 'Energiebalken. ' + '; '.join(worte) + '.', f' data-bilanz="{px};{int(gleich)}"')


def fluss(ein, aus, breite=74, alt='', einheit=''):
    """ein: (Name, Wert), aus: [(Name, Wert), …]; der erste Strom läuft gerade weiter (Nutzenergie), die übrigen biegen nach unten ab.
    Werte in einer gemeinsamen Einheit (J, W oder Prozent); einheit steht hinter dem Wert."""
    name, wert = ein
    q = breite / wert
    schrift = lambda w: f'{w:g} {einheit}'.strip()
    s, tief = '', 34
    lang = 96 + sum(w * q + 26 for _, w in aus[1:])
    s += f'<rect x="0" y="0" width="60" height="{z(breite)}" fill="{BERNSTEIN}" fill-opacity="0.85" data-strom="{wert}" data-breit="{breite:.3f}"/>'
    s += text(-8, breite / 2 - 2, name, 'end', gr=14) + text(-8, breite / 2 + 15, schrift(wert), 'end', gr=14, mehr=' font-weight="600"')
    nutz = aus[0][1] * q
    s += (f'<path d="M60 0 H{z(lang)} v-7 L{z(lang + 16 + nutz * 0.2)} {z(nutz / 2)} L{z(lang)} {z(nutz + 7)} v-7 H60 Z" fill="{GRUEN}" fill-opacity="0.85" data-strom="{aus[0][1]}" data-breit="{nutz:.3f}"/>')
    xt = lang + 24 + nutz * 0.2
    s += text(xt, nutz / 2 - 2, aus[0][0], 'start', gr=14) + text(xt, nutz / 2 + 15, schrift(aus[0][1]), 'start', gr=14, mehr=' font-weight="600"')
    y, x, xmax, rest = nutz, 60, xt + 8.8 * max(len(aus[0][0]), len(schrift(aus[0][1]))), sum(w * q for _, w in aus[1:])
    for nr, (n, w) in enumerate(reversed(aus[1:])):              # der unterste Strom biegt zuerst ab
        d = w * q
        oben = y + rest - d                                      # Oberkante dieses Stroms
        r = 12
        unten = breite + tief
        # waagrecht bis zur Biegung, Viertelkreis, senkrecht nach unten mit Pfeilspitze
        x1 = x + 14
        s += (f'<path d="M60 {z(oben)} H{z(x1)} A{z(r + d)} {z(r + d)} 0 0 1 {z(x1 + r + d)} {z(oben + r + d)} V{z(unten)} h6 L{z(x1 + r + d / 2)} {z(unten + 12 + d * 0.2)} L{z(x1 + r - 6)} {z(unten)} h6 '
              f'V{z(oben + d + r)} A{r} {r} 0 0 0 {z(x1)} {z(oben + d)} H60 Z" fill="{ROT}" fill-opacity="{0.55 + 0.15 * (nr % 2)}" data-strom="{w}" data-breit="{d:.3f}"/>')
        ty = unten + 28 + d * 0.2
        s += text(x1 + r + d / 2, ty, n, gr=14) + text(x1 + r + d / 2, ty + 17, schrift(w), gr=14, mehr=' font-weight="600"')
        xmax = max(xmax, x1 + r + d / 2 + 4.2 * len(n))
        rest -= d
        x = x1 + r + d + max(0, 8.4 * len(n) - d) * 0.9
    links = 8 + 8.6 * max(len(name), len(schrift(wert)))
    h = breite + tief + (28 + 17 + 8 + 0.2 * max([w * q for _, w in aus[1:]] or [0])) * (len(aus) > 1)
    return svg(s, -links - 4, -12, xmax + 6, h if len(aus) > 1 else breite + 12, alt or f'Energiefluss: {name} teilt sich auf in ' + ', '.join(n for n, _ in aus) + '.', ' data-fluss="1"')
