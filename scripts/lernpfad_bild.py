r"""Weitere Figuren der Lernpfade aus Zahlenwerten, von scripts/verify_lernpfade.py nachgemessen. Bausteine und Kräfteskizze: lernpfad_figuren.py.

  hebel(...)     Kräfte an einem waagrechten Balken, mit Hebelarmen und Drehpunkt. Der Selbsttest misst Pfeile und Angriffspunkte
                 und rechnet die Summe der Momente und der Kräfte nach.
  vektoren(...)  Kräfte an einem Punkt oder aneinandergehängt, mit Resultierender, Komponenten und Winkeln.
  bilanz(...)    Energiebalken: je Zustand eine Säule, die Anteile gestapelt. Alle Säulen sind gleich hoch.
  schaltung(...) Reihen- und Parallelschaltungen; Ströme und Spannungen rechnet der Baustein selbst, der Selbsttest prüft sie.
  welle(...)     Sinuslinien über Ort oder Zeit, mit Massen für Wellenlänge, Periode und Amplitude.
  bahn(...)      Bahnkurve eines Wurfs mit Achsen in Metern und Geschwindigkeitspfeilen.
  fluss(...)     Energieflussbild: Breite der Ströme im Massstab, oben die Nutzenergie, die übrigen zweigen nach unten ab.

Alle geben ein SVG zurück und taugen als figur_loesung; als Ausgangsfigur nur, wenn sie nichts verraten.
"""
import json
import math

from lernpfad_figuren import FEIN, FLAECHE, GRAU, GRUEN, TINTE, kreis, linie, mass, mass_senkrecht, pfeil, recht, spitze, svg, text, z, zeichen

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


def vektoren(kraefte, px, kette=False, res='', res_index='res', komponenten=(), winkel=(), achsen=False, alt='', titel='', sym='F'):
    """kraefte: [(Index, Fx, Fy, Farbe)] in N. kette: aneinandergehängt statt vom gleichen Punkt aus. px: Bildpunkte je Newton.
    res: 'summe' zeichnet die Resultierende, 'null' verlangt Gleichgewicht, '' prüft nur die Pfeile.
    komponenten: Indizes, deren Komponenten längs x und y gestrichelt dazukommen (F_x, F_y; bei mehreren mit dem Index davor).
    winkel: [(von, bis, Radius, Beschriftung)] in Grad (ein fünfter Eintrag setzt die Beschriftung in eine andere Richtung), Gegenuhrzeigersinn ab der x-Achse, Scheitel im Punkt. achsen: x- und y-Achse.
    sym: Formelzeichen der Pfeile, für Geschwindigkeiten 'v' (dann Fx, Fy in m/s und px je m/s)."""
    s, xs, ys, worte = '', [0], [0], []

    def schild(x, y, dx, dy, index, farbe):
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
        return x + dx / 2 + weg * qx, y + dy / 2 + weg * qy + 5 + 4 * max(0, qy) - 3 * max(0, -qy), 'start' if qx > 0.35 else 'end' if qx < -0.35 else 'middle'

    for index, fx, fy, farbe in kraefte:
        dx, dy = fx * px, -fy * px
        if index in komponenten:
            vor = '0' if index == '0' else '' if len(komponenten) == 1 else index + ','      # v_0x wie im Text
            for name, (ax, ay), (bx, by) in ((vor + 'x', (0, 0), (dx, 0)), (vor + 'y', (0, 0), (0, dy))):
                n = math.hypot(bx, by)
                if n < 1:
                    continue
                s += (f'<g data-vek="F_{name.replace(",", "")}" data-n="{fx if bx else 0:.4f};{fy if by else 0:.4f}" data-art="komp">'
                      + linie(x, y, x + bx * (1 - 7 / n), y + by * (1 - 7 / n), farbe, 2, ' stroke-dasharray="6 4"') + spitze(x + bx, y + by, math.atan2(by, bx), 9, farbe) + '</g>'
                      + linie(x + bx, y + by, x + dx, y + dy, FEIN, 1.2, ' stroke-dasharray="3 3"'))
                s += zeichen(x + bx / 2, y + (17 if dy < 0 else -10), sym, name, 'middle', farbe) if bx else zeichen(x + (-8 if dx > 0 else 8), y + by / 2 + 5, sym, name, 'end' if dx > 0 else 'start', farbe)
                b = _breite(name)
                xs += [x + bx / 2 - b / 2, x + bx / 2 + b / 2] if bx else [x - 8 - b if dx > 0 else x + 8 + b]
                ys += [y + 26 if dy < 0 else y - 24] if bx else []
        s += f'<g data-vek="F_{index}" data-n="{fx:.4f};{fy:.4f}" data-art="kraft">' + pfeil(x, y, dx, dy, farbe) + '</g>'
        if kette:                                                # Beschriftung neben der Mitte des Pfeils, aussen
            tx, ty, anker = aussen(x, y, dx, dy, 10)
            s += zeichen(tx, ty, sym, index, anker, farbe)
            xs += [tx - _breite(index), tx + _breite(index)]
            ys += [ty - 14, ty + 8]
        else:
            s += schild(x + dx, y + dy, dx, dy, index, farbe)
        xs.append(x + dx)
        ys.append(y + dy)
        worte.append(f'{sym} {index}')
        if kette:
            x, y = x + dx, y + dy
    gx, gy = sum(k[1] for k in kraefte), sum(k[2] for k in kraefte)
    if res == 'summe':
        s += f'<g data-vek="F_res" data-n="{gx:.4f};{gy:.4f}" data-art="res">' + pfeil(0, 0, gx * px, -gy * px, TINTE, 4) + '</g>'
        if kette:
            tx, ty, anker = aussen(0, 0, gx * px, -gy * px, 12)
            s += zeichen(tx, ty, sym, res_index, anker)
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
    return svg(s, x0, y0, x1, y1, alt or (('Kräfte' if sym == 'F' else 'Geschwindigkeiten') + (' aneinandergehängt: ' if kette else ' an einem Punkt: ')) + ', '.join(worte) + '.', f' data-vektoren="{px};{res}" data-gross="{gross}"')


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


# ── Schaltungen ───────────────────────────────────────────────────────────────────────────────────
KLEMMEN = {'R': 44, 'L': 26, 'A': 26, 'V': 26, 'S': 30}          # Breite des Zeichens


def _mit_einheit(x, einheit):
    """Drei Ziffern und passende Vorsilbe: 0.024 A wird 24 mA."""
    if not x:
        return f'0 {einheit}'
    vor = 'k' if einheit == 'Ω' and x >= 1000 else 'm' if einheit in 'AV' and x < (1 if einheit == 'A' else 0.1) else ''
    x *= {'k': 1e-3, 'm': 1e3, '': 1}[vor]
    return f'{float(f"{x:.3g}"):g} {vor}{einheit}'


def schaltung(baum, U=0, zeige='R', quelle='', alt='', ganz=True, namen=True, weit=94):
    """Schaltung aus Reihen und Parallelzweigen, oben die Bauteile, unten die Quelle.
    baum: Bauteil (Art, Index, Ohm) oder ['reihe', …] oder ['parallel', …], beliebig verschachtelt. Arten: 'R' Widerstand, 'L' Lampe,
    'A' Amperemeter (0 Ω), 'V' Voltmeter (Ohm None: kein Strom), 'S' Schalter (0 geschlossen, None offen). Ein vierter Eintrag ersetzt die
    angeschriebenen Werte, etwa '?' oder '6 V / 3 W'; '' lässt sie weg.
    U: Spannung der Quelle in V. quelle: Beschriftung, leer schreibt U an. zeige: Auswahl aus 'RUI', was gerechnet neben jedem R und L steht.
    ganz=False: Der Selbsttest vergleicht die Werte nicht mit jenen im Lösungsweg. weit: Platz je Bauteil."""
    schrift, worte = [], []

    def ohm(k):
        if isinstance(k, tuple):
            return k[2]
        r = [ohm(x) for x in k[1:]]
        if k[0] == 'reihe':
            return None if None in r else sum(r)
        r = [x for x in r if x is not None]
        return None if not r else 0 if 0 in r else 1 / sum(1 / x for x in r)

    def rechne(k, u, i):                                         # Spannung und Strom des Zweigs auf die Teile verteilen
        if isinstance(k, tuple):
            return dict(name=k[1], art=k[0], R=k[2], U=u, I=i, text=k[3] if len(k) > 3 else None)
        if k[0] == 'reihe':
            offen = [ohm(x) is None for x in k[1:]]              # die ganze Spannung liegt am offenen Teil
            return dict(art='reihe', teile=[rechne(x, (u / sum(offen) if o else 0) if any(offen) else ohm(x) * i, i) for x, o in zip(k[1:], offen)])
        if ohm(k) == 0:
            if sum(ohm(x) == 0 for x in k[1:]) > 1:
                raise ValueError('zwei Zweige ohne Widerstand: Aufteilung des Stroms unbestimmt')
            return dict(art='parallel', teile=[rechne(x, 0, i if ohm(x) == 0 else 0) for x in k[1:]])
        return dict(art='parallel', teile=[rechne(x, u, u / ohm(x) if ohm(x) is not None else 0) for x in k[1:]])
    if ohm(baum) == 0:
        raise ValueError('Kurzschluss der Quelle: mit einem kleinen Widerstand der Leitung zeichnen')
    netz = rechne(baum, U, U / ohm(baum) if ohm(baum) else 0)

    def zeilen(k):
        if k['text'] is not None:
            return [(x, None, None) for x in k['text'].split('|') if x]
        return [(_mit_einheit(k[b], e), b, k[b]) for b, e in (('R', 'Ω'), ('U', 'V'), ('I', 'A')) if b in zeige and k['art'] in 'RL' and k[b] is not None]

    def groesse(k):                                              # Breite, Höhe über und unter dem Draht
        if 'teile' not in k:
            return weit if k['art'] in 'RL' else 56, 30 if k['art'] in 'RS' else 36, 15 + 17 * len(zeilen(k))
        g = [groesse(x) for x in k['teile']]
        if k['art'] == 'reihe':
            return sum(x[0] for x in g), max(x[1] for x in g), max(x[2] for x in g)
        h = sum(x[1] + x[2] for x in g) + 8 * (len(g) - 1)
        knoten = (g[0][1] + h - g[-1][2]) / 2                    # Mitte zwischen dem ersten und dem letzten Zweig
        return max(x[0] for x in g) + 28, knoten, h - knoten

    def male(k, x, y):                                           # vom linken Ende (x, y) aus; gibt die Zeichnung zurück
        b = groesse(k)[0]
        if 'teile' in k and k['art'] == 'reihe':
            s = ''
            for t in k['teile']:
                s += male(t, x, y)
                x += groesse(t)[0]
            return s
        if 'teile' in k:
            s, oben, mitten = '', y - groesse(k)[1], []
            for t in k['teile']:
                tb, to, tu = groesse(t)
                my = oben + to
                frei = (b - 28 - tb) / 2
                s += linie(x + 14, my, x + 14 + frei, my, TINTE, 1.8) + male(t, x + 14 + frei, my) + linie(x + b - 14 - frei, my, x + b - 14, my, TINTE, 1.8)
                mitten.append(my)
                oben += to + tu + 8
            for q in (x + 14, x + b - 14):
                s += linie(q, mitten[0], q, mitten[-1], TINTE, 1.8) + kreis(q, y, 2.6, TINTE)
            return s + linie(x, y, x + 14, y, TINTE, 1.8) + linie(x + b - 14, y, x + b, y, TINTE, 1.8)
        m, halb, art = x + b / 2, KLEMMEN[k['art']] / 2, k['art']
        s = linie(x, y, m - halb, y, TINTE, 1.8) + linie(m + halb, y, x + b, y, TINTE, 1.8)
        if art == 'R':
            s += recht(m - halb, y - 8, 2 * halb, 16, '#fff', TINTE, 0, 1.8)
        elif art == 'S':
            s += (linie(m - halb, y, m + halb, y, TINTE, 1.8) if k['R'] == 0 else linie(m - halb, y, m + halb - 5, y - 14, TINTE, 1.8)) + kreis(m - halb, y, 2.6, TINTE) + kreis(m + halb, y, 2.6, '#fff')
        else:
            s += kreis(m, y, halb, '#fff', TINTE, 1.8)
            q = halb * math.sqrt(0.5)
            s += linie(m - q, y - q, m + q, y + q, TINTE, 1.6) + linie(m - q, y + q, m + q, y - q, TINTE, 1.6) if art == 'L' else text(m, y + 5, art, gr=14, mehr=' font-weight="600"')
        if namen and k['name']:
            s += zeichen(m, y - (17 if art in 'RS' else 21), art, k['name'], 'middle')
        for i, (t, b_, w) in enumerate(zeilen(k)):
            s += text(m, y + 27 + 17 * i, t, gr=14, farbe={'U': BLAU, 'I': ROT}.get(b_, TINTE), mehr=f' data-mess="{b_};{w:.8g}"' if b_ else '')
        worte.append({'R': 'Widerstand', 'L': 'Lampe', 'A': 'Amperemeter', 'V': 'Voltmeter', 'S': 'Schalter ' + ('zu' if k['R'] == 0 else 'offen')}[art] + (f" {k['name']}" if k['name'] else ''))
        return s
    b, o, u = groesse(netz)
    b0 = max(b, 210 if 'I' in zeige else 130)                    # Platz für den Gesamtstrom neben der Quelle
    s = male(netz, (b0 - b) / 2, 0)
    for x1, x2 in ((0, (b0 - b) / 2), ((b0 + b) / 2, b0)):
        s += linie(x1, 0, x2, 0, TINTE, 1.8) if x2 > x1 else ''
    tief, m = u + 34, b0 / 2
    s += linie(0, 0, 0, tief, TINTE, 1.8) + linie(b0, 0, b0, tief, TINTE, 1.8) + linie(0, tief, m - 4, tief, TINTE, 1.8) + linie(m + 4, tief, b0, tief, TINTE, 1.8)
    s += linie(m - 4, tief - 14, m - 4, tief + 14, TINTE, 1.8) + linie(m + 4, tief - 7, m + 4, tief + 7, TINTE, 3.4)
    s += text(m - 13, tief - 6, '+', 'end', gr=14) + text(m + 13, tief - 6, '−', 'start', gr=14)
    s += text(m, tief + 32, quelle or _mit_einheit(U, 'V'), gr=14)
    if 'I' in zeige and ohm(baum):
        s += spitze(m - 34, tief, math.pi, 10, ROT)              # aussen herum fliesst der Strom vom Pluspol nach links oben
        s += text(m - 40, tief + 20, _mit_einheit(U / ohm(baum), 'A'), 'end', ROT, 14, f' data-mess="I;{U / ohm(baum):.8g}"')
    daten = json.dumps(dict(U=U, ganz=ganz, baum=netz), ensure_ascii=False).replace("'", '’')
    return svg(s, -12, -o - 8, b0 + 12, tief + 40, alt or 'Schaltung: ' + ', '.join(worte) + '.', f" data-schaltung='{daten}'")


# ── Wellen ────────────────────────────────────────────────────────────────────────────────────────
def welle(kurven, xmax, xschritt, ymax, yschritt, xname, yname, masse=(), punkte=(), alt=''):
    """Sinuslinien über Ort oder Zeit; xname und yname: (Zeichen, Index, Einheit) wie bei graph.
    kurven: [(Amplitude, Wellenlänge oder Periode, Phase in Grad, Farbe, Name, (x, y) des Namens)], ein siebter Eintrag (von, bis) zeichnet nur ein Stück.
    masse: [('x', von, bis, y, Beschriftung)] waagrecht, [('y', von, bis, x, Beschriftung)] senkrecht, in Achsenwerten.
    punkte: [(x, y, Name, Anker)]."""
    b, h = 260, 66
    px, py = b / xmax, h / ymax
    s = ''
    for i in range(round(xmax / xschritt) + 1):
        s += linie(i * xschritt * px, h, i * xschritt * px, -h, '#ddd5c6', 1) + text(i * xschritt * px, h + 17, z(round(i * xschritt, 6)), gr=13)
    for i in range(-round(ymax / yschritt), round(ymax / yschritt) + 1):
        s += linie(0, -i * yschritt * py, b, -i * yschritt * py, '#ddd5c6', 1) + text(-7, -i * yschritt * py + 4.5, z(round(i * yschritt, 6)).replace('-', '−'), 'end', gr=13)
    s += pfeil(0, 0, b + 16, 0, TINTE, 1.6) + pfeil(0, h, 0, -2 * h - 16, TINTE, 1.6)
    achse = lambda n: '<tspan font-style="italic"' + (' font-family="var(--serif)"' if n[0] == 'ϑ' else '') + f'>{n[0]}</tspan>' + (f'<tspan dy="4" font-size="11">{n[1]}</tspan><tspan dy="-4">' if n[1] else '<tspan>') + f' [{n[2]}]</tspan>'
    s += text(b + 16, h + 34, achse(xname), 'end') + text(8, -h - 12, achse(yname), 'start')
    for ampl, periode, phase, farbe, name, ort, *stueck in kurven:
        von, bis = stueck[0] if stueck else (0, xmax)
        n = max(40, round(40 * (bis - von) / periode))
        zug = [(von + (bis - von) * i / n, ampl * math.sin(2 * math.pi * (von + (bis - von) * i / n) / periode + math.radians(phase))) for i in range(n + 1)]
        s += ('<polyline points="' + ' '.join(f'{x * px:.2f},{-y * py:.2f}' for x, y in zug)
              + f'" fill="none" stroke="{farbe}" stroke-width="2.8" stroke-linejoin="round" data-sinus="{ampl};{periode};{phase};{von};{bis}"/>')
        if name:
            s += text(ort[0] * px, -ort[1] * py, name, farbe=farbe, mehr=' font-weight="600"')
    for art, von, bis, wo, name in masse:
        s += mass(von * px, bis * px, -wo * py, name) if art == 'x' else mass_senkrecht(wo * px, -bis * py, -von * py, name)
    for x, y, name, anker in punkte:
        s += kreis(x * px, -y * py, 3.8, TINTE) + (text(x * px + {'start': 8, 'end': -8, 'middle': 0}[anker], -y * py - 8, name, anker, mehr=' font-weight="600"') if name else '')
    links = max(36, 14 + 7.4 * max(len(z(round(i * yschritt, 6))) for i in range(-round(ymax / yschritt), 1)))
    return svg(s, -links, -h - 30, b + 22, h + 40, alt or f'Diagramm einer Welle, {yname[0]} über {xname[0]}.', f' data-welle="{px};{py};{xname[2]}"')


# ── Wurf ──────────────────────────────────────────────────────────────────────────────────────────
def bahn(vx, vy, h0, xmax, xschritt, ymax, yschritt, px, pfeile=(), pv=0, punkte=(), masse=(), bis=None, alt=''):
    """Bahnkurve ohne Luftwiderstand aus der Anfangsgeschwindigkeit (vx, vy) in m/s und der Starthöhe h0 in m, Achsen in Metern und gleich lang.
    px: Bildpunkte je Meter. pfeile: [(Zeit in s, 'v' oder 'vxy')], 'vxy' zeichnet auch die Komponenten; pv: Bildpunkte je m/s.
    punkte: [(Zeit, Name, Anker)]. masse wie bei welle. bis: Ende der Bahn in s, sonst der Boden."""
    ende = bis or (vy + math.sqrt(vy * vy + 2 * 9.81 * h0)) / 9.81
    ort = lambda t: (vx * t * px, -(h0 + vy * t - 9.81 * t * t / 2) * px)
    b, h, s = xmax * px, ymax * px, ''
    for i in range(round(xmax / xschritt) + 1):
        s += linie(i * xschritt * px, 0, i * xschritt * px, -h, '#ddd5c6', 1) + text(i * xschritt * px, 17, z(round(i * xschritt, 6)), gr=13)
    for i in range(round(ymax / yschritt) + 1):
        s += linie(0, -i * yschritt * px, b, -i * yschritt * px, '#ddd5c6', 1) + text(-7, -i * yschritt * px + 4.5, z(round(i * yschritt, 6)), 'end', gr=13)
    s += pfeil(0, 0, b + 16, 0, TINTE, 1.6) + pfeil(0, 0, 0, -h - 16, TINTE, 1.6)
    s += text(b + 16, 34, '<tspan font-style="italic">x</tspan> [m]', 'end') + text(8, -h - 12, '<tspan font-style="italic">y</tspan> [m]', 'start')
    s += '<polyline points="' + ' '.join('{:.2f},{:.2f}'.format(*ort(ende * i / 60)) for i in range(61)) + f'" fill="none" stroke="{BLAU}" stroke-width="2.6" data-kurve="1"/>'
    xs, ys = [b + 22], [-h - 30, 40]
    for t, art in pfeile:
        x, y = ort(t)
        teile = [('v', vx, vy - 9.81 * t)] + ([('vx', vx, 0), ('vy', 0, vy - 9.81 * t)] if art == 'vxy' else [])
        for name, a, c in reversed(teile):
            if math.hypot(a, c) * pv < 7:
                continue
            f_ = GRUEN if name == 'v' else ORANGE
            s += f'<g data-tempo="{name};{t}" data-n="{a:.5f};{c:.5f}">' + pfeil(x, y, a * pv, -c * pv, f_, 2.6 if name == 'v' else 2) + '</g>'
            n = math.hypot(a, c)
            nx, ny = -c / n, -a / n                              # Senkrechte nach oben: Die Tangente liegt über der Bahn, dort ist Platz für die Schrift
            if name == 'v':
                weit = 9 if art == 'vxy' and c < 0 else -4       # neben v_x hinter die Spitze, sonst neben den Pfeil
                tx, ty, anker = x + a * pv + weit * a / n + 12 * nx, y - c * pv - weit * c / n + 12 * ny + 5, 'middle' if weit < 0 else 'start'
                if x < 20 and abs(c) < 1e-9:                     # sonst stösst die Schrift an «y [m]»
                    tx, ty, anker = x + a * pv + 9, y + 5, 'start'
            elif name == 'vx':
                tx, ty, anker = x + a * pv - 6, y - 10 if vy - 9.81 * t < 0 else y + 18, 'middle'
            elif x < 20:                                         # neben der y-Achse stehen Zahlen
                tx, ty, anker = x + 8, y - c * pv + 9, 'start'
            else:
                tx, ty, anker = x - 8, y - c * pv + 5, 'end'
            s += f'<g stroke="#fff" stroke-width="4" paint-order="stroke" stroke-linejoin="round">{zeichen(tx, ty, "v", name[1:], anker, f_)}</g>'
            xs.append(tx + 26)
            ys += [ty - 16, ty + 10]
        s += kreis(x, y, 3.8, TINTE)
    for t, name, anker in punkte:
        x, y = ort(t)
        s += kreis(x, y, 3.8, TINTE) + (text(x + {'start': 8, 'end': -8, 'middle': 0}[anker], y - 9, name, anker, mehr=' font-weight="600"') if name else '')
    for art, von, bis_, wo, name in masse:
        s += mass(von * px, bis_ * px, -wo * px, name) if art == 'x' else mass_senkrecht(wo * px, -bis_ * px, -von * px, name)
    links = max(30, 14 + 7.4 * max(len(z(round(i * yschritt, 6))) for i in range(round(ymax / yschritt) + 1)))
    return svg(s, -links, min(ys), max(xs), max(ys), alt or 'Bahnkurve eines Wurfs.', f' data-bahn="{vx};{vy};{h0};{px};{pv};{ende / 60}"')
