r"""Lernpfad 4.2 Dynamik: nur die Aufgaben. Darstellung: scripts/build-lernpfade.py, Figuren: scripts/lernpfad_figuren.py,
Nachrechnung: scripts/verify_lernpfade.py. Alle laufen im Pre-Flight.

Massstab für das Niveau sind der RLP-BM (4.2-1, 4.2-2, 4.4-3) und die Berufsmaturitätsprüfungen: kurze Verständnisfragen mit
Auswahl (Kern) und Rechnungen über etwa drei Schritte mit eigenem Ansatz (Vertiefung).

Eigene Aufgaben: Nichts aus Lehrbüchern oder Sammlungen übernehmen (öffentliches Repo) und keine Zahlen aus Themenseite,
Leitprogramm, Präsentation oder Kompetenzmatrix wiederholen.

Gleiche Form wie Mathe (lernpfad_s1_3.py); Physik ergänzt abschnitt, figur und figur_loesung.
Aufgabe   id (Abschnitt und Stufe: ck1 = Abschnitt C, Kern), abschnitt, kompetenz (mehrere mit «, »), stufe (kern, vertiefung,
          anwendung, zusatz), titel (neutral, verrät keine Methode), lernen (Kürzel aus LERNEN, bei Kernaufgaben Pflicht), quelle (Materialpaar aus REIBUNG),
          auftrag, figur (Ausgangsfigur, zeigt keine Kräfte), werte, teile. Nur Anwendung: niveau.
Teil      text, resultat, loesung (HTML mit MathJax), pruefung; freiwillig figur_loesung (Kräfteskizze oder Liste davon; fehlt,
          wenn die Kräfte dieselben sind wie im Teil davor) und werte.
werte     Grössen des Lösungswegs als Python-Ausdruck mit Einheiten: dict(m='1200*kg', a='300*N/(1200*kg)'). Der Selbsttest
          setzt sie in jede Formel ein und prüft Zahl und Einheit. Schlüssel wie im LaTeX ohne Klammern: F_ges, v_0, mu_G.
          Reine Angaben (Zahl mal Einheit) müssen im Text stehen; probe nennt Grössen, die in der Aufgabe Buchstaben bleiben.
wahl      Teil zum Antippen (Helfer w): Antworten; resultat ist die richtige. Zwei Antworten: ein Versuch, sonst mehrere. skizze=False: Aufgabe ohne Kräfteskizze im
          Lösungsweg. kraefte_gegeben=True: Die Ausgangsfigur zeigt Kräfte, weil die Aufgabe danach fragt, was folgt.
pruefung  Python-Ausdruck mit Einheiten, aus dem AUFTRAG gebildet und nicht aus dem Lösungsweg abgeschrieben. Mehrere Resultate:
          Tupel. True/False ist eine Bedingung, None überspringt eine Formel. bremsweg() und anfahrt() rechnen die Bewegung in
          kleinen Zeitschritten nach.
"""
from lernpfad_figuren import (FEIN, FLAECHE, GRAU, GRUEN, HOLZ, STRICH, TINTE, boden, fachwerk, gleich, kreis, linie, mass, person, plan, rad, recht,
                              svg, tempo, text, vt, winde, zeichen)

G = 9.81

SEITE = dict(
    datei='lernpfade/dynamik.html', nr='4.2', titel='Dynamik', matrix=['4.2', '4.4'], pilot=True,
    vorwissen=r'gleichmässig beschleunigte Bewegung mit \(a = \frac{\Delta v}{\Delta t}\), auch als Steigung im \(v\)-\(t\)-Diagramm. Aus der Ruhe gilt \(v = a \cdot t\), beim Bremsen bis zum Stillstand \(v_0^2 = 2 \cdot a \cdot s\).',
    praesentation='praesentationen/dynamik.html', vorlink=('Präsentation Kinematik', 'praesentationen/kinematik.html'),
)

# Die sechs Abschnitte in fester Reihenfolge; auf der Seite steht nur, was Aufgaben hat.
# lernen: Folien der Präsentation. themenseite, werkzeuge, simulationen: Ziele aus der Kompetenzmatrix (kompetenzen_lg4.py).
ABSCHNITTE = [
    dict(id='A', titel='Kräfte erkennen, Trägheit, Wechselwirkung, Normalkraft'),
    dict(id='B', titel='Federkraft, Reibung, Luftwiderstand'),
    dict(id='C', titel='Grundgesetz auf gerader Bahn',
         kurz='Aus den Kräften folgt die Beschleunigung, aus der Bewegung folgt die Gesamtkraft. Danach kannst du beides berechnen und auch eine einzelne gesuchte Kraft bestimmen, bei gleitenden Körpern mit Reibung.',
         lernen=[8, 9, 10, 4, 12, 13],
         themenseite=['themen/p4-2-dynamik.html#traegheit', 'themen/p4-2-dynamik.html#grundgesetz', 'themen/p4-2-dynamik.html#reibung'],
         werkzeuge=['werkzeuge/was-passiert-wenn.html#aufgabe-faktor', 'werkzeuge/freischneiden.html#aufgabe-freischneiden',
                    'werkzeuge/formeln-umstellen.html#aufgabe-einsetzen', 'werkzeuge/einheitentrainer.html#aufgabe-kraft-masse'],
         simulationen=['simulationen/mechanik-3d.html#bahn']),
    dict(id='D', titel='Schiefe Ebene'),
    dict(id='E', titel='Gekoppelte Körper'),
    dict(id='F', titel='Kreisbewegung'),
]

# Kurztitel für die Ordnung nach Kompetenzen; eine Aufgabe steht dort bei ihrer ersten Kompetenz
KOMPETENZEN = {'4.2-1': 'Kraft, Masse und Beschleunigung', '4.2-2': 'Grundgesetz anwenden'}

# Zum Nachlesen bei der Aufgabe dienen die Folien der Präsentation (Entscheid des Auftraggebers, 30.12.2026); die Zahl ist die Foliennummer,
# den Titel holt build-lernpfade.py aus der Präsentation.
LERNEN = {'traegheit': 8, 'gesetz': 9, 'faktor': 10, 'tram': 12, 'lift': 13, 'reibung': 4}

# Gleitreibungszahlen (Richtwerte, trocken). Gelesen am 30.12.2026 in der deutschen Wikipedia, «Reibungskoeffizient».
# Nur Paare aus dieser Tabelle verwenden, verify_lernpfade.py vergleicht jede Angabe damit.
REIBUNG = {'Holz auf Holz': 0.4, 'Stahl auf Holz': 0.4, 'Stahl auf Beton': 0.20, 'Leder auf Metall': 0.4, 'Stahl auf Stahl': 0.1}
QUELLE = ('Gleitreibungszahlen: Richtwerte für trockene Oberflächen aus Rainer Müller, Klassische Mechanik, de Gruyter 2009, S. 115, zitiert nach '
          '<a href="https://de.wikipedia.org/wiki/Reibungskoeffizient" target="_blank" rel="noopener">Wikipedia, Reibungskoeffizient</a> '
          '(30.12.2026). Gemessene Werte können deutlich abweichen.')

# Minuten je Teilaufgabe mit Kräfteskizze (Annahme, nicht erprobt); Teile zum Ankreuzen zählen WAHL_MINUTEN
MINUTEN = dict(kern=3, vertiefung=6, anwendung=8, zusatz=10)
WAHL_MINUTEN = 1


def t(text, resultat, loesung, pruefung, **mehr):
    return dict(text=text, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


def w(text, wahl, resultat, loesung, pruefung, **mehr):
    """Teil zum Ankreuzen: wahl sind die Antworten, resultat ist die richtige; pruefung rechnet sie aus."""
    return dict(text=text, wahl=wahl, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


RF = ('Richtig', 'Falsch')
TEMPO = ('wird schneller', 'bleibt gleich schnell', 'wird langsamer')
GROSS = ('grösser', 'gleich gross', 'kleiner')


# ── Ausgangsfiguren ───────────────────────────────────────────────────────────────────────────────
def f_luftkissen():
    s = boden(-10, 340)
    s += recht(100, -14, 150, 6, GRAU) + ''.join(recht(x, -8, 26, 7, FEIN, GRAU, 3) for x in (106, 162, 218))
    s += recht(108, -84, 134, 70) + recht(122, -72, 48, 34, '#fff', GRAU) + kreis(196, -55, 13, '#fff', GRAU) + recht(222, -72, 10, 44, '#fff', GRAU)
    s += person(108) + text(175, -92, 'Maschine') + linie(240, -4.5, 264, -20, GRAU, 1.2) + text(268, -20, 'Luftkissen', 'start', gr=13)
    return svg(s, -14, -108, 344, 14, 'Eine Person schiebt eine Maschine, die auf Luftkissen über dem ebenen Boden schwebt.')


def f_stapler():
    def stapler(x, blass=False):
        o = ' opacity="0.35"' if blass else ''
        dick = f' stroke="{GRAU}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
        s = f'<g{o} transform="translate({x} 0)">' + linie(20, -58, 20, -38, GRAU, 4)                                     # Rückenlehne
        s += f'<polyline points="27,-54 27,-37 38,-37"{dick} stroke-width="7"/><polyline points="28,-51 34,-45 41,-47"{dick} stroke-width="4"/>'
        s += kreis(27, -65, 6, GRAU, GRAU) + linie(40, -51, 45, -38, TINTE, 2)                                              # Kopf, Lenkrad
        s += recht(0, -36, 58, 27, '#d9a441', TINTE, 5) + linie(9, -36, 13, -80, GRAU, 3) + linie(53, -36, 47, -80, GRAU, 3) + linie(8, -80, 52, -80, GRAU, 4)
        s += recht(60, -90, 5, 86, GRAU, GRAU, 1) + linie(67.5, -34, 67.5, -5, TINTE, 3) + linie(66, -5.5, 102, -5.5, TINTE, 3)  # Mast, Gabel
        return s + recht(70, -47, 32, 39.5, HOLZ) + rad(12, 8.5) + rad(46, 11) + '</g>'
    s = boden(-10, 316) + stapler(0) + stapler(196, True) + tempo(114, -56, 46, '0')
    s += text(254, -98, 'Stillstand', farbe=GRAU, gr=13) + mass(102, 298, 26, '2.50 m')
    return svg(s, -14, -114, 320, 54, 'Ein Gabelstapler mit Ladung fährt nach rechts und steht nach 2.50 Metern still.')


def f_lift():
    s = linie(0, -186, 0, 8, GRAU, 3) + linie(130, -186, 130, 8, GRAU, 3) + boden(-12, 142, 8)                             # Schacht mit Führungsschienen
    s += recht(-12, -192, 154, 7, GRAU) + kreis(76, -209, 11, FLAECHE) + kreis(76, -209, 7, 'none', FEIN, 1.4)               # Decke, Trommel
    s += linie(65, -209, 65, -140, TINTE, 2.2) + linie(62, -192, 76, -209, GRAU, 4) + linie(90, -192, 76, -209, GRAU, 4) + kreis(76, -209, 3, TINTE)
    s += ''.join(recht(x, y, 9, 9, GRAU, GRAU, 1) for x in (1, 120) for y in (-134, -22)) + recht(10, -138, 110, 126, '#fff', TINTE, 2, 2.4)
    s += recht(58, -144, 14, 6, GRAU, GRAU, 1) + recht(26, -25, 78, 12, '#cfd8e2') + recht(36, -83, 58, 58, HOLZ) + linie(65, -83, 65, -68, GRAU, 1.2)
    s += text(65, -46, 'Kiste') + text(65, -114, 'Lift') + linie(98, -19, 146, -19, GRAU, 1.2) + kreis(98, -19, 2, GRAU, GRAU) + text(150, -14, 'Waage', 'start')
    return svg(s, -18, -226, 200, 22, 'Eine Kiste steht im Warenlift auf einer Waage. Der Lift hängt an einem Seil.')


def f_rollcontainer():
    s = boden(-10, 220) + recht(100, -108, 84, 92, '#fff', GRAU) + ''.join(linie(x, -108, x, -16, GRAU, 1.2) for x in (121, 142, 163))
    s += recht(108, -62, 34, 46, HOLZ) + recht(144, -48, 34, 32, FLAECHE) + recht(97, -18, 90, 5, GRAU) + rad(110, 6) + rad(174, 6) + person(100)
    return svg(s, -14, -114, 224, 14, 'Eine Person schiebt einen beladenen Rollcontainer über den ebenen Boden.')


def f_balken():
    s = boden(-10, 312) + recht(6, -30, 180, 29, HOLZ) + linie(6, -20, 186, -20, '#b98f55', 1) + linie(6, -10, 186, -10, '#b98f55', 1)
    s += linie(186, -15, 278, -15, TINTE, 2.4) + kreis(187, -15, 3, TINTE) + winde(278, -15) + text(224, -23, 'Seil') + text(96, -40, 'Balken') + text(278, -50, 'Winde')
    return svg(s, -14, -66, 316, 14, 'Ein Holzbalken liegt auf dem Holzboden. Ein waagrechtes Seil führt nach rechts zu einer Winde.')


def f_foerderband():
    s = boden(-10, 324, 62) + linie(14, 16, 14, 61, GRAU, 5) + linie(82, 16, 82, 61, GRAU, 5) + recht(0, 0, 96, 20, '#fff', TINTE, 10, 3)
    s += ''.join(kreis(x, 10, 6.5, FLAECHE, GRAU) for x in (11, 29.5, 48, 66.5, 85))
    s += linie(118, 8, 118, 61, GRAU, 5) + linie(296, 8, 296, 61, GRAU, 5) + recht(102, 0, 210, 8, '#cfd8e2') + recht(106, -39, 42, 38, HOLZ)
    s += linie(127, -39, 127, -28, GRAU, 1.2) + tempo(156, -20, 48, '0') + text(46, -10, 'Förderband', gr=13) + text(207, 26, 'Stahltisch', gr=13) + mass(148, 312, -58, '')
    s += text(230, -66, '1.00 m')
    return svg(s, -14, -86, 328, 76, 'Eine Holzkiste liegt am Anfang eines waagrechten Stahltischs und rutscht nach rechts. Links davon endet das Förderband. Von der Vorderseite der Kiste bis zur Tischkante sind es 1.00 Meter.')


def f_hubplattform():
    s = boden(-24, 124) + recht(24, -178, 8, 177, GRAU, GRAU, 0) + recht(-12, -186, 98, 7, GRAU)                              # Mast, Ausleger
    for x in (4, 64):
        s += linie(x, -180, x, -165, GRAU, 4) + kreis(x, -165, 9, FLAECHE)
    s += kreis(4, -17, 9, FLAECHE) + linie(-9, -5, 4, -17, GRAU, 4) + linie(17, -5, 4, -17, GRAU, 4) + recht(-14, -6, 36, 5, GRAU)
    s += f'<path d="M73 -124 V-165 A9 9 0 0 0 64 -174 H4 A9 9 0 0 0 -5 -165 V-17" fill="none" stroke="{TINTE}" stroke-width="2.2"/>'
    s += ''.join(kreis(x, y, 2.6, TINTE) for x, y in ((4, -165), (64, -165), (4, -17)))
    s += recht(38, -124, 70, 66, 'none', GRAU, 2, 4) + recht(67, -130, 12, 7, GRAU) + recht(50, -66, 46, 6, '#b98f55') + recht(53, -102, 40, 36, HOLZ)
    s += recht(34, -60, 78, 9, GRAU) + recht(19, -76, 18, 27, '#8d8069') + text(74, -34, 'Hubplattform', gr=13) + text(80, -142, 'Seil', 'start', gr=13)
    return svg(s, -28, -192, 128, 14, 'Ein Seil läuft von einer Winde am Boden über zwei Rollen zu einer Hubplattform mit Palette. Die Plattform fährt an einem Mast senkrecht nach oben.')


def f_pruefkoerper():
    s = boden(-10, 300) + recht(-10, -6, 310, 6, HOLZ, TINTE, 0, 1.2) + ''.join(linie(x, -6, x, 0, '#b98f55', 1) for x in (68, 146, 224))
    s += recht(6, -40, 46, 34, HOLZ) + text(29, -18, 'm', mehr=' font-style="italic" font-family="var(--serif)"')
    s += recht(236, -40, 46, 34, 'none', GRAU, 2, 1.4, STRICH) + tempo(60, -24, 52, '0') + text(259, -47, 'Stillstand', farbe=GRAU, gr=13)
    s += mass(29, 259, 25, '') + zeichen(144, 44, 's', anker='middle')
    return svg(s, -14, -64, 304, 52, 'Ein Prüfkörper der Masse m gleitet mit der Anfangsgeschwindigkeit v0 nach rechts und steht nach der Strecke s still.')


def f_traeger():
    s = boden(-10, 320) + recht(4, -40, 176, 39, '#d5dbe2') + recht(4, -40, 176, 6, '#aab4bf', TINTE, 1) + recht(4, -7, 176, 6, '#aab4bf', TINTE, 1)
    s += linie(180, -20, 282, -20, TINTE, 2.4) + kreis(181, -20, 3, TINTE) + winde(282, -20, 14)
    s += text(92, -48, 'Stahlträger') + text(222, -28, 'Seil') + text(282, -58, 'Seilwinde')
    return svg(s, -14, -74, 326, 14, 'Ein Stahlträger liegt auf dem Betonboden. Ein waagrechtes Seil führt nach rechts zu einer Seilwinde.')


def f_kran():
    s = boden(-10, 222) + recht(24, -7, 32, 6, GRAU) + fachwerk(40, -7, 40, -152, 14, 10)                                    # Turm
    s += linie(33, -164, 40, -198, GRAU, 2.6) + linie(47, -164, 40, -198, GRAU, 2.6)                                         # Turmspitze
    s += linie(40, -198, 158, -166, GRAU, 1.8) + linie(40, -198, 2, -164, GRAU, 1.8) + kreis(40, -198, 2.4, GRAU, GRAU)      # Abspannung
    s += fachwerk(47, -159, 206, -159, 11, 18) + fachwerk(33, -159, -6, -159, 11, 4) + recht(31, -166, 18, 14, GRAU)         # Ausleger, Gegenausleger
    s += recht(-6, -153, 20, 22, '#aab4bf') + recht(49, -152, 17, 17, '#fff', GRAU, 2, 2.4) + recht(53, -149, 10, 7, '#cfd8e2', GRAU, 1, 1)
    s += recht(131, -153, 18, 5, TINTE) + linie(140, -148, 140, -92, TINTE, 2.2) + recht(135, -93, 10, 9, GRAU)              # Laufkatze, Seil, Haken
    s += linie(140, -84, 113, -60, TINTE, 1.6) + linie(140, -84, 167, -60, TINTE, 1.6) + kreis(140, -84, 2.4, TINTE)
    s += recht(106, -60, 68, 26, '#cfd3d6') + kreis(113, -60, 2, TINTE) + kreis(167, -60, 2, TINTE)
    s += text(148, -116, 'Seil', 'start') + text(181, -42, 'Betonelement', 'start')
    return svg(s, -14, -206, 276, 14, 'Ein Betonelement hängt am Seil eines Baukrans.')


# ── Kräfteskizzen: Beträge in N, daraus zeichnet plan() die Pfeile ───────────────────────────────
KURZ = ('F_G', 'F_N')


def waagrecht(m, vor, zurueck, px, titel='', kurz=KURZ, **mehr):
    """Körper auf ebener Unterlage: Kräfte in Fahrtrichtung (rechts) und dagegen, je {Name: Betrag}."""
    k = {'F_G': (0, -m * G), 'F_N': (0, m * G)}
    k.update({n: (f, 0) for n, f in vor.items()})
    k.update({n: (-f, 0) for n, f in zurueck.items()})
    return plan(m, ((sum(vor.values()) - sum(zurueck.values())) / m, 0), k, px, titel, kurz=kurz, **mehr)


def senkrecht(m, name, a, px, titel=''):
    return plan(m, (0, a), {'F_G': (0, -m * G), name: (0, m * (G + a))}, px, titel, koerper=(66, 40), boden=name == 'F_N')


def elektrowagen(nr, antrieb, reibung):
    return waagrecht(250, {'F_A': antrieb} if antrieb else {}, {'F_R': reibung}, 0.17, f'Skizze {nr}', koerper=(84, 40), boden=96, ges=False)


AUFGABEN = [

 # ══ C Grundgesetz auf gerader Bahn: Kern ══════════════════════════════════════════════════════════
 dict(id='ck8', abschnitt='C', kompetenz='4.2-1, 4.2-2', stufe='kern', titel='Kraft und Bewegung', lernen='traegheit', skizze=False,
  auftrag=r'Richtig oder falsch? Begründe oder nenne ein Gegenbeispiel.',
  werte=dict(F_ges='0*N', m='1000*kg', a='0*m/s**2'), probe=['m'], teile=[
  w(r'Ein Zug fährt mit konstanter Geschwindigkeit geradeaus. Die Gesamtkraft auf ihn ist null.', RF, 'Richtig',
    r'<p>Die Geschwindigkeit ändert sich nicht, also ist \(a = 0\) und damit auch \(F_{\text{ges}} = m \cdot a = 0\). Antrieb und Fahrwiderstand heben sich auf.</p>',
    'urteil(((30*m/s - 30*m/s)/(10*s)*400*kg).v == 0)'),
  w(r'Ein Körper bewegt sich immer in die Richtung, in die die Gesamtkraft zeigt.', RF, 'Falsch',
    r'<p>Beim Bremsen zeigt die Gesamtkraft gegen die Bewegung. Sie gibt die Richtung der Beschleunigung an, nicht die Richtung der Bewegung.</p>',
    'urteil(not (10*m/s - 500*N/(1000*kg)*(1*s)).v > 0)'),
  w(r'Die Masse bleibt gleich, die Gesamtkraft wird verdoppelt. Dann verdoppelt sich die Beschleunigung.', RF, 'Richtig',
    r'<p>Kraft und Beschleunigung sind bei gleicher Masse proportional.</p>', 'urteil((1200*N/(300*kg)).v == 2*(600*N/(300*kg)).v)'),
  w(r'Die Gesamtkraft bleibt gleich, die Masse wird verdoppelt. Dann verdoppelt sich die Beschleunigung.', RF, 'Falsch',
    r'<p>Sie halbiert sich. Die doppelte Masse ist doppelt so träge.</p>', 'urteil((600*N/(600*kg)).v == 2*(600*N/(300*kg)).v)'),
  w(r'Um eine Kiste mit konstanter Geschwindigkeit zu schieben, muss die Schubkraft grösser sein als die Reibungskraft.', RF, 'Falsch',
    r'<p>Sie muss gleich gross sein. Wäre sie grösser, würde die Kiste schneller. Nur beim Anfahren braucht es mehr.</p>', 'urteil((40*N + 20*kg*(0*m/s**2)).v > 40)'),
  w(r'Ein Wagen rollt ganz ohne Reibung geradeaus auf ebenem Boden. Niemand schiebt ihn. Er bleibt gleich schnell.', RF, 'Richtig',
    r'<p>In Fahrtrichtung wirkt keine Kraft, also ändert sich die Geschwindigkeit nicht (Trägheitsgesetz).</p>', 'urteil(anfahrt(F=0*N, m=900*kg, t=10*s).v == 0)'),
 ]),

 dict(id='ck11', abschnitt='C', kompetenz='4.2-1', stufe='kern', titel='Drei kurze Rechnungen', lernen='gesetz', skizze=False,
  auftrag=r'Die drei Aufgaben sind voneinander unabhängig.', teile=[
  t(r'Ein E-Scooter mit Person (\(95\;\text{kg}\)) fährt mit \(0.80\;\text{m/s}^2\) an. Wie gross ist die Gesamtkraft?', r'\(F_{\text{ges}} = 76\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz.</p>\[ F_{\text{ges}} = m \cdot a \]\[ F_{\text{ges}} = 95\;\text{kg} \cdot 0.80\;\text{m/s}^2 = 76\;\text{N} \]'
    r'<p>Die Einheit passt: \(1\;\text{N} = 1\;\text{kg} \cdot 1\;\text{m/s}^2\).</p>',
    '95*kg*0.80*m/s**2', werte=dict(m='95*kg', a='0.80*m/s**2', F_ges='76*N')),
  t(r'Auf ein Motorrad mit Fahrer (\(240\;\text{kg}\)) wirkt die Gesamtkraft \(600\;\text{N}\). Wie gross ist die Beschleunigung?', r'\(a = 2.5\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz, nach der Beschleunigung umgestellt.</p>\[ F_{\text{ges}} = m \cdot a \]\[ a = \frac{F_{\text{ges}}}{m} \]\[ a = \frac{600\;\text{N}}{240\;\text{kg}} = 2.5\;\text{m/s}^2 \]'
    r'<p>Das ist gut ein Viertel der Fallbeschleunigung.</p>',
    '600*N/(240*kg)', werte=dict(m='240*kg', F_ges='600*N', a='2.5*m/s**2')),
  t(r'Eine Gesamtkraft von \(45\;\text{N}\) beschleunigt einen Koffer auf Rollen mit \(1.5\;\text{m/s}^2\). Welche Masse hat er?', r'\(m = 30\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz, nach der Masse umgestellt.</p>\[ F_{\text{ges}} = m \cdot a \]\[ m = \frac{F_{\text{ges}}}{a} \]\[ m = \frac{45\;\text{N}}{1.5\;\text{m/s}^2} = 30\;\text{kg} \]'
    r'<p>Kontrolle: \(30\;\text{kg} \cdot 1.5\;\text{m/s}^2\) gibt wieder \(45\;\text{N}\).</p>',
    '45*N/(1.5*m/s**2)', werte=dict(m='30*kg', a='1.5*m/s**2', F_ges='45*N')),
 ]),

 dict(id='ck1', abschnitt='C', kompetenz='4.2-1', stufe='kern', titel='Maschine auf Luftkissen', lernen='gesetz', figur=f_luftkissen(),
  auftrag=r'Eine Werkzeugmaschine (\(1200\;\text{kg}\)) schwebt auf Luftkissen und lässt sich über den ebenen Boden schieben. Die Reibung ist vernachlässigbar. '
          r'Die Schubkraft ist waagrecht und beträgt \(300\;\text{N}\).',
  werte=dict(m='1200*kg', F_Schub='300*N', F_ges='300*N', a='300*N/(1200*kg)'), teile=[
  t(r'Wie gross ist die Beschleunigung der Maschine?', r'\(a = 0.25\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> \(F_G\) und \(F_N\) heben sich auf. Die Schubkraft ist die Gesamtkraft im Grundgesetz.</p>'
    r'\[ F_{\text{Schub}} = m \cdot a \]\[ a = \frac{F_{\text{Schub}}}{m} \]\[ a = \frac{300\;\text{N}}{1200\;\text{kg}} = 0.25\;\text{m/s}^2 \]'
    r'<p>Jede Sekunde wird die Maschine um \(0.25\;\text{m/s}\) schneller. Das ist wenig, weil ihre Masse gross ist.</p>',
    '300*N/(1200*kg)', figur_loesung=waagrecht(1200, {'F_Schub': 300}, {}, 0.24)),
  t(r'Wie schnell ist sie \(4.0\;\text{s}\) nach dem Start aus der Ruhe?', r'\(v = 1.0\;\text{m/s}\)',
    r'<p>Die Kräfte sind dieselben wie bei a), also bleibt auch die Beschleunigung gleich.</p><p><strong>Ansatz:</strong> gleichmässig beschleunigte Bewegung aus der Ruhe.</p>'
    r'\[ v = a \cdot t \]\[ v = 0.25\;\text{m/s}^2 \cdot 4.0\;\text{s} = 1.0\;\text{m/s} \]'
    r'<p>Das ist langsames Gehen. Um die Maschine wieder anzuhalten, braucht es eine Kraft nach hinten, sonst gleitet sie weiter.</p>',
    'anfahrt(F=300*N, m=1200*kg, t=4*s)', werte=dict(t='4.0*s', v='300*N/(1200*kg)*4*s')),
  t(r'Eine andere Maschine erreicht mit derselben Schubkraft nur \(0.15\;\text{m/s}^2\). Welche Masse hat sie?', r'\(m = 2000\;\text{kg}\)',
    r'<p>Die Kräfteskizze sieht gleich aus wie bei a): Waagrecht wirkt nur die Schubkraft.</p><p><strong>Ansatz:</strong> Grundgesetz, nach der Masse umgestellt.</p>'
    r'\[ F_{\text{Schub}} = m \cdot a \]\[ m = \frac{F_{\text{Schub}}}{a} \]\[ m = \frac{300\;\text{N}}{0.15\;\text{m/s}^2} = 2000\;\text{kg} \]'
    r'<p>Kleinere Beschleunigung bei gleicher Kraft heisst grössere Masse.</p>',
    '300*N/(0.15*m/s**2)', werte=dict(m='2000*kg', a='0.15*m/s**2')),
 ]),

 dict(id='ck9', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Vier Kräfteskizzen', lernen='gesetz', kraefte_gegeben=True, skizze=False,
  figur=gleich([elektrowagen(1, 100, 300), elektrowagen(2, 250, 250), elektrowagen(3, 450, 200), elektrowagen(4, 0, 200)]),
  auftrag=r'Ein Elektrowagen (\(250\;\text{kg}\)) fährt in allen vier Fällen nach rechts. Ordne jeder Skizze die passende Bewegung zu.', teile=[
  w(r'Skizze 1: \(F_A = 100\;\text{N}\), \(F_R = 300\;\text{N}\)', TEMPO, 'wird langsamer',
    r'<p>Die Gesamtkraft beträgt \(200\;\text{N}\) und zeigt nach links, gegen die Bewegung. Der Wagen wird langsamer, obwohl der Antrieb nach rechts wirkt.</p>',
    'tempo(100*N - 300*N)', werte=dict(F_A='100*N', F_R='300*N')),
  w(r'Skizze 2: \(F_A = 250\;\text{N}\), \(F_R = 250\;\text{N}\)', TEMPO, 'bleibt gleich schnell',
    r'<p>Die waagrechten Kräfte heben sich auf, die Gesamtkraft ist null. Der Wagen fährt gleich schnell weiter, er bleibt nicht stehen.</p>',
    'tempo(250*N - 250*N)', werte=dict(F_A='250*N', F_R='250*N')),
  w(r'Skizze 3: \(F_A = 450\;\text{N}\), \(F_R = 200\;\text{N}\)', TEMPO, 'wird schneller',
    r'<p>Die Gesamtkraft beträgt \(250\;\text{N}\) und zeigt nach rechts, in die Bewegungsrichtung.</p>',
    'tempo(450*N - 200*N)', werte=dict(F_A='450*N', F_R='200*N')),
  w(r'Skizze 4: kein Antrieb, \(F_R = 200\;\text{N}\)', TEMPO, 'wird langsamer',
    r'<p>Nur die Reibung wirkt waagrecht, sie zeigt gegen die Bewegung. In Fahrtrichtung wirkt keine Kraft: Der Wagen fährt weiter, weil er träge ist.</p>',
    'tempo(0*N - 200*N)', werte=dict(F_R='200*N')),
 ]),

 dict(id='ck5', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Rollcontainer', lernen='tram', figur=f_rollcontainer(),
  auftrag=r'In der Post wird ein beladener Rollcontainer (\(140\;\text{kg}\)) waagrecht über einen ebenen Boden geschoben. Gemessen wird eine Rollreibungskraft von \(40\;\text{N}\).',
  werte=dict(m='140*kg', F_R='40*N'), teile=[
  t(r'Der Container rollt mit konstant \(0.80\;\text{m/s}\). Wie gross ist die Schubkraft?', r'\(F_{\text{Schub}} = 40\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Konstante Geschwindigkeit heisst \(a = 0\), also heben sich die waagrechten Kräfte auf.</p>'
    r'\[ F_{\text{Schub}} - F_R = 0 \]\[ F_{\text{Schub}} = F_R = 40\;\text{N} \]'
    r'<p>Die Schubkraft muss nicht grösser sein als die Reibung. Wäre sie grösser, würde der Container schneller. Masse und Geschwindigkeit braucht es hier nicht.</p>',
    '40*N', werte=dict(F_Schub='40*N', a='0*m/s**2'), figur_loesung=waagrecht(140, {'F_Schub': 40}, {'F_R': 40}, 0.8)),
  t(r'Jetzt beträgt die Schubkraft \(110\;\text{N}\). Wie gross ist die Beschleunigung?', r'\(a = 0.50\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Die Gesamtkraft ist die Differenz von Schubkraft und Reibungskraft.</p>'
    r'\[ F_{\text{Schub}} - F_R = m \cdot a \]\[ a = \frac{F_{\text{Schub}} - F_R}{m} \]\[ a = \frac{110\;\text{N} - 40\;\text{N}}{140\;\text{kg}} = 0.50\;\text{m/s}^2 \]'
    r'<p>Von den \(110\;\text{N}\) gleichen \(40\;\text{N}\) nur die Reibung aus. Die übrigen \(70\;\text{N}\) beschleunigen.</p>',
    '(110*N - 40*N)/(140*kg)', werte=dict(F_Schub='110*N', a='70*N/(140*kg)'), figur_loesung=waagrecht(140, {'F_Schub': 110}, {'F_R': 40}, 0.8)),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Gabelstapler hält an', lernen='gesetz', figur=f_stapler(),
  auftrag=r'Ein Gabelstapler fährt auf ebenem Boden mit \(10.8\;\text{km/h}\) und bremst gleichmässig bis zum Stillstand. Ausser der Bremskraft wirkt waagrecht keine Kraft.', teile=[
  t(r'Mit Ladung hat er eine Masse von \(4200\;\text{kg}\) und steht nach \(2.50\;\text{m}\) still. Wie gross ist die Bremskraft?', r'\(F_B = 7.56\;\text{kN}\)',
    r'<p>Die Gesamtkraft zeigt gegen die Fahrtrichtung. Gerechnet wird mit den Beträgen.</p><p><strong>Ansatz:</strong> Die Beschleunigung folgt aus dem Bremsweg, die Kraft aus dem Grundgesetz.</p>'
    r'\[ v_0 = 10.8\;\text{km/h} = \frac{10.8 \cdot 1000\;\text{m}}{3600\;\text{s}} = 3.00\;\text{m/s} \]\[ v_0^2 = 2 \cdot a \cdot s \]\[ a = \frac{v_0^2}{2 \cdot s} \]'
    r'\[ a = \frac{(3.00\;\text{m/s})^2}{2 \cdot 2.50\;\text{m}} = 1.80\;\text{m/s}^2 \]\[ F_B = m \cdot a \]\[ F_B = 4200\;\text{kg} \cdot 1.80\;\text{m/s}^2 = 7560\;\text{N} = 7.56\;\text{kN} \]'
    r'<p>Das ist knapp ein Fünftel der Gewichtskraft. Ein Stapler bremst sanft, damit die Ladung auf der Gabel bleibt.</p>',
    '4200*kg*(10.8*km/h)**2/(2*2.50*m)', werte=dict(v_0='3.00*m/s', s='2.50*m', m='4200*kg', a='1.80*m/s**2', F_B='7560*N'),
    figur_loesung=waagrecht(4200, {}, {'F_B': 7560}, 0.0105)),
  t(r'Ohne Ladung hat der Stapler eine Masse von \(2700\;\text{kg}\). Er bremst aus derselben Geschwindigkeit mit derselben Kraft. Wie lang ist jetzt der Bremsweg?', r'\(s \approx 1.61\;\text{m}\)',
    r'<p><strong>Ansatz:</strong> umgekehrte Reihenfolge, zuerst das Grundgesetz, dann der Bremsweg.</p>'
    r'\[ a = \frac{F_B}{m} \]\[ a = \frac{7560\;\text{N}}{2700\;\text{kg}} = 2.80\;\text{m/s}^2 \]\[ v_0^2 = 2 \cdot a \cdot s \]\[ s = \frac{v_0^2}{2 \cdot a} \]\[ s = \frac{(3.00\;\text{m/s})^2}{2 \cdot 2.80\;\text{m/s}^2} \approx 1.61\;\text{m} \]'
    r'<p>Weniger Masse, gleiche Kraft: Der Stapler wird stärker gebremst und steht früher still.</p>',
    'bremsweg(F=4200*kg*(10.8*km/h)**2/(2*2.50*m), m=2700*kg, v=10.8*km/h)', werte=dict(v_0='3.00*m/s', m='2700*kg', F_B='7560*N', a='7560*N/(2700*kg)', s='(3*m/s)**2/(2*2.8*m/s**2)'),
    figur_loesung=waagrecht(2700, {}, {'F_B': 7560}, 0.0105)),
 ]),

 dict(id='ck10', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Last am Kran', lernen='lift', skizze=False, figur=f_kran(),
  auftrag=r'Ein Baukran bewegt ein Betonelement senkrecht. Der Luftwiderstand ist vernachlässigbar. Ist die Seilkraft \(F_S\) grösser, gleich gross oder kleiner als die Gewichtskraft \(F_G\)?', teile=[
  w(r'Das Element hängt ruhig.', GROSS, 'gleich gross', r'<p>Keine Beschleunigung, also ist die Gesamtkraft null.</p>',
    'vergleich(seilkraft(0*m/s, 0*m/s), 500*kg*g)', figur_loesung=senkrecht(500, 'F_S', 0, 0.013)),
  w(r'Es fährt nach oben und wird schneller.', GROSS, 'grösser', r'<p>Die Beschleunigung zeigt nach oben, also auch die Gesamtkraft.</p>',
    'vergleich(seilkraft(0*m/s, 2*m/s), 500*kg*g)', figur_loesung=senkrecht(500, 'F_S', 2, 0.013)),
  w(r'Es fährt mit konstanter Geschwindigkeit nach unten.', GROSS, 'gleich gross', r'<p>Konstante Geschwindigkeit heisst keine Beschleunigung. Die Kräfte sind gleich gross wie bei a), die Richtung der Fahrt spielt keine Rolle.</p>',
    'vergleich(seilkraft(-1*m/s, -1*m/s), 500*kg*g)'),
  w(r'Es fährt nach unten und wird schneller.', GROSS, 'kleiner', r'<p>Die Beschleunigung zeigt nach unten, also überwiegt die Gewichtskraft.</p>',
    'vergleich(seilkraft(0*m/s, -2*m/s), 500*kg*g)', figur_loesung=senkrecht(500, 'F_S', -2, 0.013)),
  w(r'Es fährt nach unten und wird langsamer.', GROSS, 'grösser', r'<p>Beim Abbremsen zeigt die Beschleunigung gegen die Bewegung, hier also nach oben. Die Kräfte sind darum dieselben wie bei b), obwohl das Element nach unten fährt.</p>',
    'vergleich(seilkraft(-2*m/s, 0*m/s), 500*kg*g)'),
 ]),

 dict(id='ck4', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Kiste im Warenlift', lernen='lift', figur=f_lift(),
  auftrag=r'In einem Warenlift steht eine Kiste (\(45.0\;\text{kg}\)) auf einer Waage. Die Waage zeigt an, mit welcher Kraft die Kiste auf sie drückt. Wie gross ist diese Kraft in den drei Fällen?',
  werte=dict(m='45.0*kg'), teile=[
  t(r'Der Lift fährt mit konstant \(1.50\;\text{m/s}\) nach oben.', r'\(F_N \approx 441\;\text{N}\)',
    r'<p>Die Kiste drückt gleich stark auf die Waage wie die Waage auf die Kiste (Wechselwirkungsgesetz). Gesucht ist also die Normalkraft \(F_N\) auf die Kiste.</p><p><strong>Ansatz:</strong> Konstante Geschwindigkeit heisst \(a = 0\). Die Gesamtkraft ist null.</p>'
    r'\[ F_N - F_G = 0 \]\[ F_N = F_G = m \cdot g \]\[ F_N = 45.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 441\;\text{N} \]'
    r'<p>Dasselbe zeigt die Waage im Stillstand. Auf die Geschwindigkeit kommt es nicht an.</p>',
    '45.0*kg*g', werte=dict(a='0*m/s**2', F_G='45*kg*g', F_N='45*kg*g'), figur_loesung=senkrecht(45, 'F_N', 0, 0.24)),
  t(r'Der Lift fährt nach oben an, seine Beschleunigung beträgt \(1.10\;\text{m/s}^2\).', r'\(F_N \approx 491\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz, positive Richtung nach oben. Die Gesamtkraft zeigt nach oben, also muss \(F_N\) grösser sein als \(F_G\).</p>'
    r'\[ F_N - F_G = m \cdot a \]\[ F_N = m \cdot g + m \cdot a = m \cdot (g + a) \]\[ F_N = 45.0\;\text{kg} \cdot (9.81\;\text{m/s}^2 + 1.10\;\text{m/s}^2) \approx 491\;\text{N} \]'
    r'<p>Die Waage zeigt rund \(50\;\text{N}\) mehr als im Stillstand. Dieser Teil der Kraft beschleunigt die Kiste.</p>',
    '45.0*kg*g + 45.0*kg*1.10*m/s**2', werte=dict(a='1.10*m/s**2', F_G='45*kg*g', F_N='45*kg*(g + 1.1*m/s**2)'), figur_loesung=senkrecht(45, 'F_N', 1.10, 0.24)),
  t(r'Der Lift fährt nach unten an, seine Beschleunigung beträgt \(1.40\;\text{m/s}^2\).', r'\(F_N \approx 378\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> wieder positiv nach oben. Die Beschleunigung zeigt jetzt nach unten: \(a = -1.40\;\text{m/s}^2\).</p>'
    r'\[ F_N - F_G = m \cdot a \]\[ F_N = m \cdot (g + a) \]\[ F_N = 45.0\;\text{kg} \cdot (9.81\;\text{m/s}^2 - 1.40\;\text{m/s}^2) \approx 378\;\text{N} \]'
    r'<p>Die Waage zeigt \(63\;\text{N}\) weniger als im Stillstand. Ein Teil der Gewichtskraft beschleunigt die Kiste nach unten.</p>',
    '45.0*kg*g - 45.0*kg*1.40*m/s**2', werte=dict(a='-1.40*m/s**2', F_G='45*kg*g', F_N='45*kg*(g - 1.4*m/s**2)'), figur_loesung=senkrecht(45, 'F_N', -1.40, 0.24)),
 ]),

 dict(id='ck6', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='kern', titel='Balken auf dem Holzboden', lernen='reibung', quelle='Holz auf Holz', figur=f_balken(),
  auftrag=r'In einer Zimmerei gleitet ein Holzbalken (\(24.0\;\text{kg}\)) über den ebenen Holzboden. Das waagrechte Seil einer Winde zieht mit \(130\;\text{N}\). '
          r'Die Gleitreibungszahl von Holz auf Holz beträgt \(\mu_{\text{G}} = 0.40\).',
  werte=dict(m='24.0*kg', F_S='130*N', mu_G='0.40', F_N='24*kg*g', F_G='24*kg*g', F_R='0.4*24*kg*g', a='(130*N - 0.4*24*kg*g)/(24*kg)'), teile=[
  t(r'Wie gross ist die Reibungskraft?', r'\(F_R \approx 94.2\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Reibungsgesetz. Auf ebenem Boden mit waagrechtem Seil ist \(F_N = F_G\).</p>'
    r'\[ F_R = \mu_{\text{G}} \cdot F_N = \mu_{\text{G}} \cdot m \cdot g \]\[ F_R = 0.40 \cdot 24.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 94.2\;\text{N} \]'
    r'<p>Solange der Balken gleitet und das Seil waagrecht zieht, hängt die Reibungskraft nicht von der Seilkraft ab.</p>',
    '0.40*(24.0*kg*g)', figur_loesung=waagrecht(24, {'F_S': 130}, {'F_R': 0.4 * 24 * G}, 0.42, kurz=())),
  t(r'Wie gross ist die Beschleunigung?', r'\(a \approx 1.49\;\text{m/s}^2\)',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Die Gesamtkraft ist die Differenz von Seilkraft und Reibungskraft.</p>'
    r'\[ F_S - F_R = m \cdot a \]\[ a = \frac{F_S - F_R}{m} \]\[ a = \frac{130\;\text{N} - 94.2\;\text{N}}{24.0\;\text{kg}} \approx 1.49\;\text{m/s}^2 \]'
    r'<p>Ohne Reibung wären es \(5.42\;\text{m/s}^2\). Mehr als zwei Drittel der Seilkraft gleichen hier nur die Reibung aus.</p>',
    '130*N/(24.0*kg) - 0.40*g'),
 ]),

 dict(id='ck7', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='kern', titel='Holzkiste auf dem Stahltisch', lernen='reibung', quelle='Stahl auf Holz', figur=f_foerderband(),
  auftrag=r'Eine Holzkiste (\(6.0\;\text{kg}\)) ist vom Förderband auf einen waagrechten Stahltisch gerutscht. Jetzt liegt sie ganz auf dem Tisch und hat noch die Geschwindigkeit \(2.4\;\text{m/s}\). '
          r'Die Gleitreibungszahl von Stahl auf Holz beträgt \(\mu_{\text{G}} = 0.40\).',
  werte=dict(m='6.0*kg', v_0='2.4*m/s', mu_G='0.40', F_N='6*kg*g', F_G='6*kg*g', F_R='0.40*6*kg*g', a='0.40*g', s='(2.4*m/s)**2/(2*0.40*g)'), teile=[
  t(r'Wie gross ist die Beschleunigung der Kiste, und wohin zeigt sie?', r'\(a \approx 3.92\;\text{m/s}^2\), gegen die Bewegung',
    r'<p>In Bewegungsrichtung wirkt keine Kraft: Das Band schiebt nicht mehr. Waagrecht bleibt nur die Reibung, sie zeigt nach hinten.</p><p><strong>Ansatz:</strong> Die Reibungskraft ist die Gesamtkraft (Beträge).</p>'
    r'\[ F_R = m \cdot a \]\[ \mu_{\text{G}} \cdot m \cdot g = m \cdot a \]\[ a = \mu_{\text{G}} \cdot g \]\[ a = 0.40 \cdot 9.81\;\text{m/s}^2 \approx 3.92\;\text{m/s}^2 \]'
    r'<p>Die Kiste wird langsamer. Ihre Masse kürzt sich weg: Eine schwere Kiste wird gleich stark gebremst wie eine leichte.</p>',
    '0.40*(6.0*kg*g)/(6.0*kg)', figur_loesung=waagrecht(6, {}, {'F_R': 0.40 * 6 * G}, 1.25, kurz=())),
  t(r'Von der Vorderseite der Kiste bis zur Tischkante sind es \(1.00\;\text{m}\). Kommt die Kiste vorher zum Stillstand? Begründe mit einer Rechnung.', r'Ja, sie rutscht nur noch \(s \approx 0.734\;\text{m}\) weit.',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Bremsweg bis zum Stillstand, mit \(a\) aus Teil a).</p>'
    r'\[ v_0^2 = 2 \cdot a \cdot s \]\[ s = \frac{v_0^2}{2 \cdot a} = \frac{v_0^2}{2 \cdot \mu_{\text{G}} \cdot g} \]\[ s = \frac{(2.4\;\text{m/s})^2}{2 \cdot 0.40 \cdot 9.81\;\text{m/s}^2} \approx 0.734\;\text{m} \]'
    r'<p>\(0.734\;\text{m}\) ist kürzer als \(1.00\;\text{m}\): Die Kiste steht rund \(27\;\text{cm}\) vor der Kante still.</p>',
    '(bremsweg(F=0.40*6.0*kg*g, m=6.0*kg, v=2.4*m/s), bremsweg(F=0.40*6.0*kg*g, m=6.0*kg, v=2.4*m/s) < 1.00*m)'),
 ]),

 # ══ C: Vertiefung (3 Aufgaben, 6 Teile) ══════════════════════════════════════════════════════════
 dict(id='cv1', abschnitt='C', kompetenz='4.2-2', stufe='vertiefung', titel='Hubplattform im Hochregallager', lernen='lift',
  figur=[f_hubplattform(), vt([(0, 0), (2, 2), (6, 2), (7, 0)], 7, 2, 0.5, 'v-t-Diagramm: Die Geschwindigkeit steigt in 2 Sekunden gleichmässig auf 2.0 Meter pro Sekunde, '
                           'bleibt bis 6 Sekunden konstant und sinkt bis 7 Sekunden gleichmässig auf null.', [(1.4, '1'), (4, '2'), (6.36, '3')])],
  auftrag=r'Ein Seil zieht eine Hubplattform mit Palette (zusammen \(600\;\text{kg}\)) senkrecht nach oben. Das Diagramm zeigt ihre Geschwindigkeit. Reibung und Masse des Seils sind vernachlässigbar.',
  werte=dict(m='600*kg'), teile=[
  t(r'Wie gross ist die Seilkraft in jeder der drei Phasen?', r'Phase 1: \(6.49\;\text{kN}\); Phase 2: \(5.89\;\text{kN}\); Phase 3: \(4.69\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Grundgesetz, positiv nach oben. Die Beschleunigung ist die Steigung im \(v\)-\(t\)-Diagramm.</p>'
    r'\[ F_S - F_G = m \cdot a \]\[ F_S = m \cdot (g + a) \]'
    r'<p>\(F_1\), \(F_2\) und \(F_3\) sind die Seilkräfte in den drei Phasen. Phase 1, von \(0\) bis \(2\;\text{s}\):</p>\[ a_1 = \frac{2.0\;\text{m/s}}{2.0\;\text{s}} = 1.0\;\text{m/s}^2 \]\[ F_1 = 600\;\text{kg} \cdot (9.81\;\text{m/s}^2 + 1.0\;\text{m/s}^2) \approx 6.49\;\text{kN} \]'
    r'<p>Phase 2, von \(2\) bis \(6\;\text{s}\): Die Geschwindigkeit ist konstant, \(a_2 = 0\).</p>\[ F_2 = 600\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 5.89\;\text{kN} \]'
    r'<p>Phase 3, von \(6\) bis \(7\;\text{s}\):</p>\[ a_3 = \frac{0 - 2.0\;\text{m/s}}{1.0\;\text{s}} = -2.0\;\text{m/s}^2 \]\[ F_3 = 600\;\text{kg} \cdot (9.81\;\text{m/s}^2 - 2.0\;\text{m/s}^2) \approx 4.69\;\text{kN} \]'
    r'<p>Die Plattform fährt immer nach oben, auch in Phase 3. Trotzdem ist die Seilkraft dort kleiner als die Gewichtskraft: Nur so wird die Plattform langsamer.</p>',
    '(600*kg*(g + 2.0*m/s/(2*s)), 600*kg*g, 600*kg*(g - 2.0*m/s/(1*s)))',
    werte=dict(F_G='600*kg*g', a='1*m/s**2', F_S='600*kg*(g + 1*m/s**2)', a_1='1*m/s**2', a_2='0*m/s**2', a_3='-2*m/s**2', F_1='600*kg*(g + 1*m/s**2)', F_2='600*kg*g', F_3='600*kg*(g - 2*m/s**2)'),
    figur_loesung=gleich([senkrecht(600, 'F_S', 1, 0.0185, 'Phase 1'), senkrecht(600, 'F_S', 0, 0.0185, 'Phase 2'), senkrecht(600, 'F_S', -2, 0.0185, 'Phase 3')])),
  t(r'Das Seil darf mit höchstens \(7.50\;\text{kN}\) belastet werden. Wie lange dauert es mindestens, bis die Plattform aus der Ruhe \(2.0\;\text{m/s}\) erreicht?', r'\(t \approx 0.743\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Die grösste erlaubte Seilkraft gibt die grösste Beschleunigung. Daraus folgt die kürzeste Zeit.</p>'
    r'\[ F_S - m \cdot g = m \cdot a \]\[ a = \frac{F_S}{m} - g \]\[ a = \frac{7500\;\text{N}}{600\;\text{kg}} - 9.81\;\text{m/s}^2 = 2.69\;\text{m/s}^2 \]\[ v = a \cdot t \]\[ t = \frac{v}{a} \]\[ t = \frac{2.0\;\text{m/s}}{2.69\;\text{m/s}^2} \approx 0.743\;\text{s} \]'
    r'<p>Im Diagramm dauert das Anfahren \(2.0\;\text{s}\), also gut zweieinhalbmal so lang. Die Seilkraft bleibt dort deutlich unter dem erlaubten Wert.</p>',
    '2.0*m/s/((7.50*kN - 600*kg*g)/(600*kg))', werte=dict(F_S='7.50*kN', a='7500*N/(600*kg) - g', v='2.0*m/s', t='2*m/s/(7500*N/(600*kg) - g)'),
    figur_loesung=senkrecht(600, 'F_S', 7500 / 600 - G, 0.0185)),
 ]),


 dict(id='cv2', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='vertiefung', titel='Holzboden im Prüflabor', lernen='reibung', quelle='Holz auf Holz', figur=f_pruefkoerper(),
  auftrag=r'Ein Prüfkörper aus Holz mit der Masse \(m\) wird angestossen und gleitet mit der Anfangsgeschwindigkeit \(v_0\) über einen waagrechten Holzboden. Nach der Strecke \(s\) steht er still.',
  werte=dict(m='4.0*kg', v_0='2.80*m/s', s='1.02*m', mu_G='(2.8*m/s)**2/(2*g*1.02*m)', a='(2.8*m/s)**2/(2*1.02*m)', F_R='4*kg*(2.8*m/s)**2/(2*1.02*m)', F_N='4*kg*g', F_G='4*kg*g'), probe=['m', 'v_0', 's'], teile=[
  t(r'Leite eine Formel her, mit der du aus \(v_0\) und \(s\) die Gleitreibungszahl berechnen kannst. Hängt das Ergebnis von der Masse ab?', r'\(\mu_{\text{G}} = \frac{v_0^2}{2 \cdot g \cdot s}\); sie hängt nicht von der Masse ab.',
    r'<p><strong>Ansatz:</strong> Waagrecht wirkt nur die Reibungskraft, sie ist die Gesamtkraft (Beträge). Die Beschleunigung folgt aus dem Bremsweg.</p>'
    r'\[ F_R = m \cdot a \]\[ \mu_{\text{G}} \cdot m \cdot g = m \cdot a \]\[ \mu_{\text{G}} = \frac{a}{g} \]\[ v_0^2 = 2 \cdot a \cdot s \]\[ a = \frac{v_0^2}{2 \cdot s} \]<p>Eingesetzt:</p>\[ \mu_{\text{G}} = \frac{v_0^2}{2 \cdot g \cdot s} \]'
    r'<p>Die Masse \(m\) steht auf beiden Seiten und kürzt sich weg: Ein schwerer Körper hat mehr Reibung, ist aber im gleichen Verhältnis träger. Zur Messung genügen Geschwindigkeit und Strecke.</p>',
    '(2.80*m/s)**2/(2*g*1.02*m)', figur_loesung=waagrecht(4, {}, {'F_R': 4 * 2.8 ** 2 / 2.04}, 1.9, kurz=())),
  t(r'Gemessen werden \(v_0 = 2.80\;\text{m/s}\) und \(s = 1.02\;\text{m}\). Wie gross ist die Gleitreibungszahl? Vergleiche mit dem Richtwert \(0.4\) für Holz auf Holz.', r'\(\mu_{\text{G}} \approx 0.392\), nahe beim Richtwert',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Formel aus Teil a).</p>\[ \mu_{\text{G}} = \frac{v_0^2}{2 \cdot g \cdot s} \]\[ \mu_{\text{G}} = \frac{(2.80\;\text{m/s})^2}{2 \cdot 9.81\;\text{m/s}^2 \cdot 1.02\;\text{m}} \approx 0.392 \]'
    r'<p>Die Einheiten kürzen sich weg, wie es bei einer Reibungszahl sein muss. Der Wert passt zum Richtwert, die Abweichung beträgt etwa zwei Prozent.</p>',
    'reibungszahl(v=2.80*m/s, s=1.02*m)'),
 ]),

 dict(id='cv3', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='vertiefung', titel='Stahlträger an der Seilwinde', lernen='reibung', quelle='Stahl auf Beton', figur=f_traeger(),
  auftrag=r'Eine Seilwinde zieht in einer Werkhalle einen Stahlträger mit einem waagrechten Seil über den ebenen Betonboden. Die Gleitreibungszahl von Stahl auf Beton beträgt \(\mu_{\text{G}} = 0.20\). '
          r'Der Träger gleitet bereits und wird in \(1.50\;\text{s}\) gleichmässig von \(0.30\;\text{m/s}\) auf \(1.50\;\text{m/s}\) schneller.',
  werte=dict(mu_G='0.20', Dt='1.50*s', Dv='1.50*m/s - 0.30*m/s', a='0.80*m/s**2'), teile=[
  t(r'Der Träger hat eine Masse von \(640\;\text{kg}\). Wie gross ist die Seilkraft?', r'\(F_S \approx 1.77\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Die Beschleunigung folgt aus der Änderung der Geschwindigkeit. Die Gesamtkraft ist die Differenz von Seilkraft und Reibungskraft.</p>'
    r'\[ a = \frac{\Delta v}{\Delta t} \]\[ a = \frac{1.50\;\text{m/s} - 0.30\;\text{m/s}}{1.50\;\text{s}} = 0.80\;\text{m/s}^2 \]\[ F_S - \mu_{\text{G}} \cdot m \cdot g = m \cdot a \]\[ F_S = m \cdot (a + \mu_{\text{G}} \cdot g) \]'
    r'\[ F_S = 640\;\text{kg} \cdot (0.80\;\text{m/s}^2 + 0.20 \cdot 9.81\;\text{m/s}^2) \]\[ F_S \approx 1.77\;\text{kN} \]'
    r'<p>Davon sind \(1.26\;\text{kN}\) nötig, um die Reibung auszugleichen. Nur \(0.51\;\text{kN}\) beschleunigen den Träger.</p>',
    '640*kg*(1.50*m/s - 0.30*m/s)/(1.50*s) + 0.20*640*kg*g', werte=dict(m='640*kg', F_S='640*kg*(0.8*m/s**2 + 0.2*g)'),
    figur_loesung=waagrecht(640, {'F_S': 640 * (0.8 + 0.2 * G)}, {'F_R': 0.2 * 640 * G}, 0.036, koerper=(100, 40), fuell='#d5dbe2')),
  t(r'Die Winde zieht mit höchstens \(2.50\;\text{kN}\). Welche Masse darf ein Träger höchstens haben, damit er gleich stark beschleunigt wird?', r'\(m \approx 905\;\text{kg}\)',
    r'<p>Der Massstab der Skizze ist derselbe wie bei a): Alle Kräfte sind grösser, die Richtungen bleiben.</p><p><strong>Ansatz:</strong> Gleichung aus Teil a), nach der Masse umgestellt.</p>'
    r'\[ F_S = m \cdot (a + \mu_{\text{G}} \cdot g) \]\[ m = \frac{F_S}{a + \mu_{\text{G}} \cdot g} \]\[ m = \frac{2500\;\text{N}}{0.80\;\text{m/s}^2 + 0.20 \cdot 9.81\;\text{m/s}^2} \]\[ m \approx 905\;\text{kg} \]'
    r'<p>Kraft und Masse sind bei gleicher Beschleunigung proportional: \(1.41\)-mal so viel Kraft reicht für \(1.41\)-mal so viel Masse.</p>',
    '640*kg*(2.50*kN/(640*kg*((1.50*m/s - 0.30*m/s)/(1.50*s) + 0.20*g)))', werte=dict(F_S='2.50*kN', m='2500*N/(0.8*m/s**2 + 0.2*g)'),
    figur_loesung=waagrecht(2500 / (0.8 + 0.2 * G), {'F_S': 2500}, {'F_R': 0.2 * G * 2500 / (0.8 + 0.2 * G)}, 0.036, koerper=(100, 40), fuell='#d5dbe2')),
 ]),
]
