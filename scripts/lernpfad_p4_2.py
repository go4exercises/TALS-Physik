r"""Lernpfad 4.2 Dynamik: nur die Aufgaben. Darstellung: scripts/build-lernpfade.py, Figuren: scripts/lernpfad_figuren.py,
Nachrechnung: scripts/verify_lernpfade.py. Alle laufen im Pre-Flight.

Eigene Aufgaben: Nichts aus Lehrbüchern oder Sammlungen übernehmen (öffentliches Repo) und keine Zahlen aus Themenseite,
Leitprogramm, Präsentation oder Kompetenzmatrix wiederholen.

Gleiche Form wie Mathe (lernpfad_s1_3.py); Physik ergänzt abschnitt, figur und figur_loesung.
Aufgabe   id (Abschnitt und Stufe: ck1 = Abschnitt C, Kern), abschnitt, kompetenz (mehrere mit «, »), stufe (kern, vertiefung,
          anwendung, zusatz), titel (neutral, verrät keine Methode), lernen (Kürzel aus LERNEN, bei Kernaufgaben Pflicht),
          auftrag, figur (Ausgangsfigur, zeigt keine Kräfte), werte, teile. Nur Anwendung: niveau.
Teil      text, resultat, loesung (HTML mit MathJax), pruefung; freiwillig figur_loesung (Kräfteskizze oder Liste davon; fehlt,
          wenn die Kräfte dieselben sind wie im Teil davor) und werte.
werte     Grössen des Lösungswegs als Python-Ausdruck mit Einheiten: dict(m='1200*kg', a='300*N/(1200*kg)'). Der Selbsttest
          setzt sie in jede Formel ein und prüft Zahl und Einheit. Schlüssel wie im LaTeX ohne Klammern: F_ges, v_0, mu_G.
          Reine Angaben (Zahl mal Einheit) müssen im Text stehen; probe nennt Grössen, die in der Aufgabe Buchstaben bleiben.
pruefung  Python-Ausdruck mit Einheiten, aus dem AUFTRAG gebildet und nicht aus dem Lösungsweg abgeschrieben. Mehrere Resultate:
          Tupel. True/False ist eine Bedingung, None überspringt eine Formel. bremsweg() und anfahrt() rechnen die Bewegung in
          kleinen Zeitschritten nach.
"""
from lernpfad_figuren import (FEIN, FLAECHE, GRAU, GRUEN, HOLZ, STRICH, TINTE, boden, kreis, linie, mass, person, plan, rad, recht,
                              svg, tempo, text, vt, zeichen)

G = 9.81

SEITE = dict(
    datei='lernpfade/dynamik.html', nr='4.2', titel='Dynamik', matrix=['4.2', '4.4'], pilot=True,
    vorwissen=r'gleichmässig beschleunigte Bewegung mit \(a = \frac{\Delta v}{\Delta t}\), auch als Steigung im \(v\)-\(t\)-Diagramm. Aus der Ruhe gilt \(v = a \cdot t\), beim Bremsen bis zum Stillstand \(v_0^2 = 2 \cdot a \cdot s\).',
    vorlink=('Leitprogramm Kinematik', 'leitprogramme/leitprogramm-kinematik.html'),
)

# Die sechs Abschnitte in fester Reihenfolge; auf der Seite steht nur, was Aufgaben hat.
# lernen, werkzeuge, simulationen: Ziele aus der Kompetenzmatrix (kompetenzen_lg4.py), der Linktext kommt von dort.
_D, _LP, _T, _C = 'praesentationen/dynamik.html#', 'leitprogramme/leitprogramm-dynamik.html#', 'themen/p4-2-dynamik.html#', 'clips.html#clip-p4-2-'
ABSCHNITTE = [
    dict(id='A', titel='Kräfte erkennen, Trägheit, Wechselwirkung, Normalkraft'),
    dict(id='B', titel='Federkraft, Reibung, Luftwiderstand'),
    dict(id='C', titel='Grundgesetz auf gerader Bahn',
         kurz='Aus den Kräften folgt die Beschleunigung, aus der Bewegung folgt die Gesamtkraft. Danach kannst du beides berechnen und auch eine einzelne gesuchte Kraft bestimmen, bei gleitenden Körpern mit Reibung.',
         lernen=[_D + '9', _D + '10', _D + '12', _LP + 'k1', _LP + 'k2', _LP + 'k3', _C + 'grundgesetz', _C + 'anim-wagen',
                 _C + 'lp-gesamtkraft', _C + 'lp-aufzug', _T + 'grundgesetz', _T + 'reibung'],
         werkzeuge=['werkzeuge/was-passiert-wenn.html#aufgabe-faktor', 'werkzeuge/freischneiden.html#aufgabe-freischneiden',
                    'werkzeuge/formeln-umstellen.html#aufgabe-einsetzen', 'werkzeuge/einheitentrainer.html#aufgabe-kraft-masse'],
         simulationen=['simulationen/mechanik-3d.html#bahn']),
    dict(id='D', titel='Schiefe Ebene'),
    dict(id='E', titel='Gekoppelte Körper'),
    dict(id='F', titel='Kreisbewegung'),
]

LERNEN = {   # build-lernpfade.py prüft, dass die Ziele in der Kompetenzmatrix unter «Lernen» stehen
    'gesetz': ('Themenseite, Grundgesetz', _T + 'grundgesetz'),
    'reibung': ('Themenseite, Reibung', _T + 'reibung'),
    'k1': ('Leitprogramm, Kapitel 1', _LP + 'k1'),
    'k2': ('Leitprogramm, Kapitel 2', _LP + 'k2'),
    'k3': ('Leitprogramm, Kapitel 3', _LP + 'k3'),
    'waage': ('Clip, Waage im Aufzug', _C + 'lp-aufzug'),
}
# Minuten je Teilaufgabe (Annahme, nicht erprobt)
MINUTEN = dict(kern=2, vertiefung=4, anwendung=5, zusatz=7)


def t(text, resultat, loesung, pruefung, **mehr):
    return dict(text=text, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


# ── Ausgangsfiguren ───────────────────────────────────────────────────────────────────────────────
def f_luftkissen():
    s = boden(-20, 300)
    s += recht(100, -14, 150, 6, GRAU) + ''.join(recht(x, -8, 26, 7, FEIN, GRAU, 3) for x in (106, 162, 218))
    s += recht(108, -84, 134, 70) + recht(122, -72, 48, 34, '#fff', GRAU) + kreis(196, -55, 13, '#fff', GRAU) + recht(222, -72, 10, 44, '#fff', GRAU)
    s += person(100) + text(175, -92, 'Maschine') + text(262, -14, 'Luftkissen', 'start', GRAU, 13)
    return svg(s, -24, -108, 330, 14, 'Eine Person schiebt eine Maschine, die auf Luftkissen über dem ebenen Boden schwebt.')


def f_wagen():
    def einer(x, last):
        s = recht(x, -26, 104, 16) + rad(x + 20, 9) + rad(x + 84, 9) + recht(x + 90, -36, 14, 10, GRAU)
        return s + (recht(x + 12, -70, 62, 44, HOLZ) + linie(x + 43, -70, x + 43, -26, GRAU, 1.2) if last else '')
    s = boden(-10, 300) + einer(6, False) + einer(176, True) + text(58, -48, 'leer') + text(219, -80, 'mit Last')
    return svg(s, -14, -98, 304, 14, 'Ein flacher Transportwagen, links leer, rechts mit einer Kiste als Last.')


def f_stapler():
    def stapler(x, blass=False):
        o = ' opacity="0.35"' if blass else ''
        s = f'<g{o}>' + recht(x, -40, 58, 28, '#d9a441') + recht(x + 12, -78, 34, 38, 'none', GRAU, 3, 3) + rad(x + 12, 10) + rad(x + 48, 9)
        s += recht(x + 60, -86, 5, 82, GRAU, GRAU, 1) + linie(x + 62, -7, x + 98, -7, TINTE, 3) + recht(x + 67, -46, 32, 38, HOLZ)
        return s + '</g>'
    s = boden(-10, 320) + stapler(0) + stapler(196, True) + tempo(108, -58, 46, '0')
    s += text(252, -94, 'Stillstand', farbe=GRAU, gr=13) + mass(99, 295, 26, '2.50 m')
    return svg(s, -14, -112, 324, 54, 'Ein Gabelstapler mit Ladung fährt nach rechts und steht nach 2.50 Metern still.')


def f_lift():
    s = linie(0, -170, 0, 6, GRAU, 3) + linie(130, -170, 130, 6, GRAU, 3) + linie(65, -170, 65, -138, TINTE, 2)
    s += recht(10, -138, 110, 120, '#fff', TINTE, 2, 2.4) + recht(28, -30, 74, 9, '#cfd8e2', TINTE) + recht(36, -80, 58, 50, HOLZ)
    s += linie(65, -80, 65, -30, GRAU, 1.2) + text(140, -52, 'Kiste', 'start') + text(140, -21, 'Waage', 'start') + text(140, -118, 'Lift', 'start')
    return svg(s, -60, -174, 200, 10, 'Eine Kiste steht im Warenlift auf einer Waage.')


def f_rollcontainer():
    s = boden(-10, 220) + recht(100, -108, 84, 92, '#fff', GRAU) + ''.join(linie(x, -108, x, -16, GRAU, 1.2) for x in (121, 142, 163))
    s += recht(108, -62, 34, 46, HOLZ) + recht(144, -48, 34, 32, FLAECHE) + recht(97, -18, 90, 5, GRAU) + rad(110, 6) + rad(174, 6) + person(100)
    return svg(s, -14, -114, 224, 14, 'Eine Person schiebt einen beladenen Rollcontainer über den ebenen Boden.')


def f_balken():
    s = boden(-10, 300) + recht(6, -30, 180, 29, HOLZ) + linie(6, -20, 186, -20, '#b98f55', 1) + linie(6, -10, 186, -10, '#b98f55', 1)
    s += linie(186, -15, 290, -15, TINTE, 2.4) + kreis(186, -15, 3, TINTE) + text(240, -24, 'Seil') + text(96, -40, 'Balken')
    return svg(s, -14, -62, 304, 14, 'Ein Holzbalken liegt auf dem Holzboden. Rechts ist ein waagrechtes Seil befestigt.')


def f_foerderband():
    s = linie(0, 0, 96, 0, TINTE, 3) + linie(0, 20, 96, 20, TINTE, 3) + ''.join(kreis(x, 10, 9, FLAECHE, GRAU) for x in (8, 34, 60, 88))
    s += recht(102, 0, 210, 8, '#cfd8e2') + linie(118, 8, 118, 62, GRAU, 5) + linie(296, 8, 296, 62, GRAU, 5) + recht(106, -39, 42, 38, HOLZ)
    s += linie(127, -39, 127, -1, GRAU, 1.2) + tempo(156, -20, 48, '0') + text(40, 40, 'Förderband', gr=13) + text(207, 26, 'Blechtisch', gr=13) + mass(148, 312, -58, '')
    s += text(230, -66, '1.50 m')
    return svg(s, -8, -86, 320, 66, 'Ein Paket liegt am Anfang eines waagrechten Blechtischs und rutscht nach rechts. Links davon endet das Förderband. Von der Vorderseite des Pakets bis zur Tischkante sind es 1.50 Meter.')


def f_hubplattform():
    s = linie(20, -150, 20, 6, GRAU, 6) + linie(60, -132, 60, -84, TINTE, 2) + kreis(60, -140, 9, FLAECHE)
    s += linie(20, -148, 60, -148, GRAU, 5) + recht(14, -84, 82, 12, GRAU) + recht(36, -120, 48, 30, HOLZ) + recht(34, -90, 52, 6, '#b98f55')
    s += boden(0, 120, 6) + text(70, -56, 'Hubplattform', gr=13) + text(74, -138, 'Seil', 'start', gr=13)
    return svg(s, -6, -160, 126, 20, 'Eine Hubplattform mit Palette hängt an einem Seil und fährt an einem Mast senkrecht nach oben.')


def f_pruefkoerper():
    s = boden(-10, 300) + recht(-10, -5, 310, 5, '#cfd8e2') + recht(6, -39, 46, 34) + text(29, -17, 'm', mehr=' font-style="italic" font-family="var(--serif)"')
    s += recht(236, -39, 46, 34, 'none', GRAU, 2, 1.4, STRICH) + tempo(60, -24, 52, '0') + text(259, -46, 'Stillstand', farbe=GRAU, gr=13)
    s += linie(29, 18, 29, 32, TINTE, 1.2) + mass(29, 259, 25, '') + zeichen(144, 44, 's', anker='middle')
    return svg(s, -14, -64, 304, 52, 'Ein Prüfkörper der Masse m gleitet mit der Anfangsgeschwindigkeit v0 nach rechts und steht nach der Strecke s still.')


def f_stamm():
    s = boden(-10, 310) + recht(4, -37, 170, 36, '#c9a06a', TINTE, 12) + kreis(172, -19, 17, '#f0d9b0') + kreis(172, -19, 9, 'none', '#b98f55', 1.2) + kreis(172, -19, 3, '#b98f55', '#b98f55')
    s += linie(174, -19, 262, -19, TINTE, 2.2) + recht(250, -44, 44, 43, FLAECHE) + kreis(272, -26, 14, '#fff', GRAU, 3) + kreis(272, -26, 4, GRAU, GRAU)
    s += text(88, -46, 'Baumstamm') + text(272, -52, 'Seilwinde')
    return svg(s, -14, -70, 316, 14, 'Ein Baumstamm liegt auf dem Waldboden. Ein waagrechtes Seil führt zu einer Seilwinde rechts.')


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


AUFGABEN = [

 # ══ C Grundgesetz auf gerader Bahn: Kern (7 Aufgaben, 16 Teile) ══════════════════════════════════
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

 dict(id='ck2', abschnitt='C', kompetenz='4.2-1', stufe='kern', titel='Transportwagen in der Lagerhalle', lernen='k1', figur=f_wagen(),
  auftrag=r'Ein fahrerloser Transportwagen (leer \(160\;\text{kg}\)) fährt in einer ebenen Lagerhalle mit \(1.20\;\text{m/s}^2\) an. '
          r'Der Fahrwiderstand ist so klein, dass du ihn vernachlässigen darfst.', teile=[
  t(r'Wie gross ist die Antriebskraft?', r'\(F_A = 192\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Waagrecht wirkt nur die Antriebskraft. Sie ist die Gesamtkraft im Grundgesetz.</p>'
    r'\[ F_A = m \cdot a \]\[ F_A = 160\;\text{kg} \cdot 1.20\;\text{m/s}^2 = 192\;\text{N} \]'
    r'<p>Das ist etwa die Gewichtskraft einer Masse von \(20\;\text{kg}\). Sie genügt, weil der Wagen nicht gehoben, sondern nur schneller werden muss.</p>',
    '160*kg*1.20*m/s**2', werte=dict(m='160*kg', a='1.20*m/s**2', F_A='192*N'), figur_loesung=waagrecht(160, {'F_A': 192}, {}, 0.3)),
  t(r'Jetzt trägt der Wagen eine Last von \(240\;\text{kg}\). Die Antriebskraft bleibt gleich. Wie gross ist die Beschleunigung?', r'\(a = 0.48\;\text{m/s}^2\)',
    r'<p><strong>Ansatz:</strong> Die gleiche Kraft beschleunigt Wagen und Last zusammen.</p>'
    r'\[ m = 160\;\text{kg} + 240\;\text{kg} = 400\;\text{kg} \]\[ F_A = m \cdot a \]\[ a = \frac{F_A}{m} \]\[ a = \frac{192\;\text{N}}{400\;\text{kg}} = 0.48\;\text{m/s}^2 \]'
    r'<p>Kontrolle ohne Kraft: Die Masse ist \(2.5\)-mal so gross, die Beschleunigung also \(2.5\)-mal so klein.</p>',
    '1.20*m/s**2/((160 + 240)/160)', werte=dict(m='400*kg', F_A='192*N', a='192*N/(400*kg)'), figur_loesung=waagrecht(400, {'F_A': 192}, {}, 0.3)),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Gabelstapler hält an', lernen='k2', figur=f_stapler(),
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

 dict(id='ck4', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Kiste im Warenlift', lernen='waage', figur=f_lift(),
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

 dict(id='ck5', abschnitt='C', kompetenz='4.2-2', stufe='kern', titel='Rollcontainer', lernen='k2', figur=f_rollcontainer(),
  auftrag=r'In der Post wird ein beladener Rollcontainer (\(140\;\text{kg}\)) waagrecht über einen ebenen Boden geschoben. Die Rollreibungskraft beträgt \(40\;\text{N}\).',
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

 dict(id='ck6', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='kern', titel='Balken auf dem Holzboden', lernen='reibung', figur=f_balken(),
  auftrag=r'In einer Zimmerei gleitet ein Holzbalken (\(24.0\;\text{kg}\)) über den ebenen Holzboden. Ein waagrechtes Seil zieht mit \(100\;\text{N}\). '
          r'Die Gleitreibungszahl beträgt \(\mu_{\text{G}} = 0.30\).',
  werte=dict(m='24.0*kg', F_S='100*N', mu_G='0.30', F_N='24*kg*g', F_G='24*kg*g', F_R='0.3*24*kg*g', a='(100*N - 0.3*24*kg*g)/(24*kg)'), teile=[
  t(r'Wie gross ist die Reibungskraft?', r'\(F_R \approx 70.6\;\text{N}\)',
    r'<p><strong>Ansatz:</strong> Reibungsgesetz. Auf ebenem Boden mit waagrechtem Seil ist \(F_N = F_G\).</p>'
    r'\[ F_R = \mu_{\text{G}} \cdot F_N = \mu_{\text{G}} \cdot m \cdot g \]\[ F_R = 0.30 \cdot 24.0\;\text{kg} \cdot 9.81\;\text{m/s}^2 \approx 70.6\;\text{N} \]'
    r'<p>Solange der Balken gleitet und das Seil waagrecht zieht, hängt die Reibungskraft nicht von der Seilkraft ab.</p>',
    '0.30*(24.0*kg*g)', figur_loesung=waagrecht(24, {'F_S': 100}, {'F_R': 0.3 * 24 * G}, 0.42, kurz=())),
  t(r'Wie gross ist die Beschleunigung?', r'\(a \approx 1.22\;\text{m/s}^2\)',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Die Gesamtkraft ist die Differenz von Seilkraft und Reibungskraft.</p>'
    r'\[ F_S - F_R = m \cdot a \]\[ a = \frac{F_S - F_R}{m} \]\[ a = \frac{100\;\text{N} - 70.63\;\text{N}}{24.0\;\text{kg}} \approx 1.22\;\text{m/s}^2 \]'
    r'<p>Hier steht die Reibungskraft mit einer Stelle mehr als im Resultat von a). Mit \(70.6\;\text{N}\) käme gerundet \(1.23\;\text{m/s}^2\) heraus.</p>'
    r'<p>Ohne Reibung wären es \(4.17\;\text{m/s}^2\). Mehr als zwei Drittel der Seilkraft gleichen hier nur die Reibung aus.</p>',
    '100*N/(24.0*kg) - 0.30*g'),
 ]),

 dict(id='ck7', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='kern', titel='Paket auf dem Blechtisch', lernen='reibung', figur=f_foerderband(),
  auftrag=r'Ein Paket (\(6.0\;\text{kg}\)) ist vom Förderband auf einen waagrechten Blechtisch gerutscht. Jetzt liegt es ganz auf dem Tisch und hat noch die Geschwindigkeit \(2.4\;\text{m/s}\). '
          r'Die Gleitreibungszahl beträgt \(\mu_{\text{G}} = 0.25\).',
  werte=dict(m='6.0*kg', v_0='2.4*m/s', mu_G='0.25', F_N='6*kg*g', F_G='6*kg*g', F_R='0.25*6*kg*g', a='0.25*g', s='(2.4*m/s)**2/(2*0.25*g)'), teile=[
  t(r'Wie gross ist die Beschleunigung des Pakets, und wohin zeigt sie?', r'\(a \approx 2.45\;\text{m/s}^2\), gegen die Bewegung',
    r'<p>In Bewegungsrichtung wirkt keine Kraft: Das Band schiebt nicht mehr. Waagrecht bleibt nur die Reibung, sie zeigt nach hinten.</p><p><strong>Ansatz:</strong> Die Reibungskraft ist die Gesamtkraft (Beträge).</p>'
    r'\[ F_R = m \cdot a \]\[ \mu_{\text{G}} \cdot m \cdot g = m \cdot a \]\[ a = \mu_{\text{G}} \cdot g \]\[ a = 0.25 \cdot 9.81\;\text{m/s}^2 \approx 2.45\;\text{m/s}^2 \]'
    r'<p>Das Paket wird langsamer. Seine Masse kürzt sich weg: Ein schweres Paket wird gleich stark gebremst wie ein leichtes.</p>',
    '0.25*(6.0*kg*g)/(6.0*kg)', figur_loesung=waagrecht(6, {}, {'F_R': 0.25 * 6 * G}, 1.25, kurz=())),
  t(r'Von der Vorderseite des Pakets bis zur Tischkante sind es \(1.50\;\text{m}\). Kommt das Paket vorher zum Stillstand? Begründe mit einer Rechnung.', r'Ja, es rutscht nur noch \(s \approx 1.17\;\text{m}\) weit.',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Bremsweg bis zum Stillstand, mit \(a\) aus Teil a).</p>'
    r'\[ v_0^2 = 2 \cdot a \cdot s \]\[ s = \frac{v_0^2}{2 \cdot a} = \frac{v_0^2}{2 \cdot \mu_{\text{G}} \cdot g} \]\[ s = \frac{(2.4\;\text{m/s})^2}{2 \cdot 0.25 \cdot 9.81\;\text{m/s}^2} \approx 1.17\;\text{m} \]'
    r'<p>\(1.17\;\text{m}\) ist kürzer als \(1.50\;\text{m}\): Das Paket steht rund \(30\;\text{cm}\) vor der Kante still.</p>',
    '(bremsweg(F=0.25*6.0*kg*g, m=6.0*kg, v=2.4*m/s), bremsweg(F=0.25*6.0*kg*g, m=6.0*kg, v=2.4*m/s) < 1.50*m)'),
 ]),

 # ══ C: Vertiefung (3 Aufgaben, 6 Teile) ══════════════════════════════════════════════════════════
 dict(id='cv1', abschnitt='C', kompetenz='4.2-2', stufe='vertiefung', titel='Hubplattform im Hochregallager', lernen='k3',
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
    figur_loesung=[senkrecht(600, 'F_S', 1, 0.0185, 'Phase 1'), senkrecht(600, 'F_S', 0, 0.0185, 'Phase 2'), senkrecht(600, 'F_S', -2, 0.0185, 'Phase 3')]),
  t(r'Das Seil darf mit höchstens \(7.50\;\text{kN}\) belastet werden. Wie lange dauert es mindestens, bis die Plattform aus der Ruhe \(2.0\;\text{m/s}\) erreicht?', r'\(t \approx 0.743\;\text{s}\)',
    r'<p><strong>Ansatz:</strong> Die grösste erlaubte Seilkraft gibt die grösste Beschleunigung. Daraus folgt die kürzeste Zeit.</p>'
    r'\[ F_S - m \cdot g = m \cdot a \]\[ a = \frac{F_S}{m} - g \]\[ a = \frac{7500\;\text{N}}{600\;\text{kg}} - 9.81\;\text{m/s}^2 = 2.69\;\text{m/s}^2 \]\[ v = a \cdot t \]\[ t = \frac{v}{a} \]\[ t = \frac{2.0\;\text{m/s}}{2.69\;\text{m/s}^2} \approx 0.743\;\text{s} \]'
    r'<p>Im Diagramm dauert das Anfahren \(2.0\;\text{s}\), also gut zweieinhalbmal so lang. Die Seilkraft bleibt dort deutlich unter dem erlaubten Wert.</p>',
    '2.0*m/s/((7.50*kN - 600*kg*g)/(600*kg))', werte=dict(F_S='7.50*kN', a='7500*N/(600*kg) - g', v='2.0*m/s', t='2*m/s/(7500*N/(600*kg) - g)'),
    figur_loesung=senkrecht(600, 'F_S', 7500 / 600 - G, 0.0185)),
 ]),

 dict(id='cv2', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='vertiefung', titel='Bodenbelag im Prüflabor', lernen='reibung', figur=f_pruefkoerper(),
  auftrag=r'Ein Prüfkörper der Masse \(m\) wird angestossen und gleitet mit der Anfangsgeschwindigkeit \(v_0\) über einen waagrechten Bodenbelag. Nach der Strecke \(s\) steht er still.',
  werte=dict(m='4.0*kg', v_0='2.80*m/s', s='1.30*m', mu_G='(2.8*m/s)**2/(2*g*1.3*m)', a='(2.8*m/s)**2/(2*1.3*m)', F_R='4*kg*(2.8*m/s)**2/(2*1.3*m)', F_N='4*kg*g', F_G='4*kg*g'), probe=['m', 'v_0', 's'], teile=[
  t(r'Leite eine Formel her, mit der du aus \(v_0\) und \(s\) die Gleitreibungszahl berechnen kannst. Hängt das Ergebnis von der Masse ab?', r'\(\mu_{\text{G}} = \frac{v_0^2}{2 \cdot g \cdot s}\); sie hängt nicht von der Masse ab.',
    r'<p><strong>Ansatz:</strong> Waagrecht wirkt nur die Reibungskraft, sie ist die Gesamtkraft (Beträge). Die Beschleunigung folgt aus dem Bremsweg.</p>'
    r'\[ F_R = m \cdot a \]\[ \mu_{\text{G}} \cdot m \cdot g = m \cdot a \]\[ \mu_{\text{G}} = \frac{a}{g} \]\[ v_0^2 = 2 \cdot a \cdot s \]\[ a = \frac{v_0^2}{2 \cdot s} \]<p>Eingesetzt:</p>\[ \mu_{\text{G}} = \frac{v_0^2}{2 \cdot g \cdot s} \]'
    r'<p>Die Masse \(m\) steht auf beiden Seiten und kürzt sich weg: Ein schwerer Körper hat mehr Reibung, ist aber im gleichen Verhältnis träger. Zur Messung genügen Geschwindigkeit und Strecke.</p>',
    '(2.80*m/s)**2/(2*g*1.30*m)', figur_loesung=waagrecht(4, {}, {'F_R': 4 * 2.8 ** 2 / 2.6}, 1.9, kurz=())),
  t(r'Gemessen werden \(v_0 = 2.80\;\text{m/s}\) und \(s = 1.30\;\text{m}\). Wie gross ist die Gleitreibungszahl?', r'\(\mu_{\text{G}} \approx 0.307\)',
    r'<p>Die Kräfte sind dieselben wie bei a).</p><p><strong>Ansatz:</strong> Formel aus Teil a).</p>\[ \mu_{\text{G}} = \frac{v_0^2}{2 \cdot g \cdot s} \]\[ \mu_{\text{G}} = \frac{(2.80\;\text{m/s})^2}{2 \cdot 9.81\;\text{m/s}^2 \cdot 1.30\;\text{m}} \approx 0.307 \]'
    r'<p>Die Einheiten kürzen sich weg, wie es bei einer Reibungszahl sein muss.</p>',
    'reibungszahl(v=2.80*m/s, s=1.30*m)'),
 ]),

 dict(id='cv3', abschnitt='C', kompetenz='4.2-2, 4.4-3', stufe='vertiefung', titel='Baumstamm an der Seilwinde', lernen='reibung', figur=f_stamm(),
  auftrag=r'Eine Seilwinde zieht einen Baumstamm mit einem waagrechten Seil über ebenen Waldboden. Die Gleitreibungszahl beträgt \(\mu_{\text{G}} = 0.50\). '
          r'Der Stamm gleitet bereits und wird in \(1.50\;\text{s}\) gleichmässig von \(0.30\;\text{m/s}\) auf \(1.50\;\text{m/s}\) schneller.',
  werte=dict(mu_G='0.50', Dt='1.50*s', Dv='1.50*m/s - 0.30*m/s', a='0.80*m/s**2'), teile=[
  t(r'Der Stamm hat eine Masse von \(320\;\text{kg}\). Wie gross ist die Seilkraft?', r'\(F_S \approx 1.83\;\text{kN}\)',
    r'<p><strong>Ansatz:</strong> Die Beschleunigung folgt aus der Änderung der Geschwindigkeit. Die Gesamtkraft ist die Differenz von Seilkraft und Reibungskraft.</p>'
    r'\[ a = \frac{\Delta v}{\Delta t} \]\[ a = \frac{1.50\;\text{m/s} - 0.30\;\text{m/s}}{1.50\;\text{s}} = 0.80\;\text{m/s}^2 \]\[ F_S - \mu_{\text{G}} \cdot m \cdot g = m \cdot a \]\[ F_S = m \cdot (a + \mu_{\text{G}} \cdot g) \]'
    r'\[ F_S = 320\;\text{kg} \cdot (0.80\;\text{m/s}^2 + 0.50 \cdot 9.81\;\text{m/s}^2) \]\[ F_S \approx 1.83\;\text{kN} \]'
    r'<p>Davon sind \(1.57\;\text{kN}\) nötig, um die Reibung auszugleichen. Nur \(0.26\;\text{kN}\) beschleunigen den Stamm.</p>',
    '320*kg*(1.50*m/s - 0.30*m/s)/(1.50*s) + 0.50*320*kg*g', werte=dict(m='320*kg', F_S='320*kg*(0.8*m/s**2 + 0.5*g)'),
    figur_loesung=waagrecht(320, {'F_S': 320 * (0.8 + 0.5 * G)}, {'F_R': 0.5 * 320 * G}, 0.036, koerper=(100, 40), fuell=HOLZ)),
  t(r'Die Winde zieht mit höchstens \(2.50\;\text{kN}\). Welche Masse darf ein Stamm höchstens haben, damit er gleich stark beschleunigt wird?', r'\(m \approx 438\;\text{kg}\)',
    r'<p>Der Massstab der Skizze ist derselbe wie bei a): Alle Kräfte sind grösser, die Richtungen bleiben.</p><p><strong>Ansatz:</strong> Gleichung aus Teil a), nach der Masse umgestellt.</p>'
    r'\[ F_S = m \cdot (a + \mu_{\text{G}} \cdot g) \]\[ m = \frac{F_S}{a + \mu_{\text{G}} \cdot g} \]\[ m = \frac{2500\;\text{N}}{0.80\;\text{m/s}^2 + 0.50 \cdot 9.81\;\text{m/s}^2} \]\[ m \approx 438\;\text{kg} \]'
    r'<p>Kraft und Masse sind bei gleicher Beschleunigung proportional: \(1.37\)-mal so viel Kraft reicht für \(1.37\)-mal so viel Masse.</p>',
    '320*kg*(2.50*kN/(320*kg*((1.50*m/s - 0.30*m/s)/(1.50*s) + 0.50*g)))', werte=dict(F_S='2.50*kN', m='2500*N/(0.8*m/s**2 + 0.5*g)'),
    figur_loesung=waagrecht(2500 / (0.8 + 0.5 * G), {'F_S': 2500}, {'F_R': 0.5 * G * 2500 / (0.8 + 0.5 * G)}, 0.036, koerper=(100, 40), fuell=HOLZ)),
 ]),
]
