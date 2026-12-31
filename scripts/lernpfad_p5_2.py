r"""Lernpfad 5.2 Wärme: nur die Aufgaben. Darstellung: scripts/build-lernpfade.py, Figuren: scripts/lernpfad_figuren.py und
scripts/lernpfad_bild.py, Nachrechnung: scripts/verify_lernpfade.py. Felder je Aufgabe und Teil: Kopf von lernpfad_p4_2.py.

Massstab für das Niveau sind der RLP-BM (5.2-1 bis 5.2-7) und die Berufsmaturitätsprüfungen. 5.2-1, 5.2-5, 5.2-6 und 5.2-7 sind
beschreibende Kompetenzen: antippen, zuordnen, kurz begründen, keine eigenen Rechenaufgaben.
Eigene Aufgaben: Nichts aus Lehrbüchern oder Sammlungen übernehmen (öffentliches Repo) und keine Zahlen aus Themenseite,
Leitprogramm, Präsentation oder Kompetenzmatrix wiederholen.

Notation wie Themenseite: Q Wärme, c spezifische Wärmekapazität, vartheta Temperatur in °C, Delta T Temperaturdifferenz in K,
vartheta_m Mischtemperatur, L_f Schmelzwärme, L_v Verdampfungswärme, H Heizwert. In Bilanzen stehen Beträge: Q_ab = Q_auf.
"""
import math

from lernpfad_bild import BERNSTEIN, BLAU, LILA, ORANGE, ROT, fluss
from lernpfad_einheiten import NULLPUNKT, Q
from lernpfad_figuren import FLAECHE, GRAU, GRUEN, HOLZ, STRICH, TINTE, graph, kreis, linie, mass, pfeil, recht, spitze, svg, text, z, zeichen

G = 9.81
SKIZZE = False                                                   # Temperaturverläufe und Energieflüsse statt Kräfteskizzen

SEITE = dict(
    datei='lernpfade/waerme.html', nr='5.2', titel='Wärme', matrix=['5.2'],
    vorwissen=r'Celsius und Kelvin: Eine Temperaturdifferenz ist in beiden Skalen gleich gross. Leistung \(P = \frac{E}{t}\), Wirkungsgrad \(\eta = \frac{E_{\text{nutz}}}{E_{\text{zu}}}\) und \(1\;\text{kWh} = 3.6\;\text{MJ}\).',
    praesentation='praesentationen/thermodynamik.html', vorlink=('Präsentation Energie', 'praesentationen/energie.html'),
    vorher='Schreibe auf, welcher Körper Wärme abgibt und welcher sie aufnimmt, und schätze das Ergebnis.',
    skizzen=r'<strong>Temperaturverläufe:</strong> Nach rechts ist die Zeit oder die zugeführte Wärme aufgetragen, nach oben die Temperatur. Wo die Linie waagrecht verläuft, schmilzt oder siedet der Stoff. '
            r'In den Flussbildern zeigt die Breite eines Stroms, wie viel Energie er trägt.',
    rechnen=r'Spezifische Wärmekapazitäten: Wasser \(4182\;\text{J/(kg·K)}\), Eis \(2100\;\text{J/(kg·K)}\), Wasserdampf \(2010\;\text{J/(kg·K)}\). Schmelzwärme von Eis \(L_{\text{f}} = 334\;\text{kJ/kg}\), '
            r'Verdampfungswärme von Wasser \(L_{\text{v}} = 2256\;\text{kJ/kg}\). \(1\;\text{l}\) Wasser hat die Masse \(1\;\text{kg}\). Eis schmilzt bei \(0\;°\text{C}\), Wasser siedet bei \(100\;°\text{C}\).',
    druck=r'\(c\): Wasser \(4182\), Eis \(2100\), Dampf \(2010\;\text{J/(kg·K)}\); Wasser: \(L_{\text{f}} = 334\;\text{kJ/kg}\), \(L_{\text{v}} = 2256\;\text{kJ/kg}\); \(1\;\text{l}\) Wasser: \(1\;\text{kg}\)',
)

# lernen: Folien der Präsentation. themenseite, werkzeuge, simulationen: Ziele aus der Kompetenzmatrix (kompetenzen_lg5.py).
T5 = 'themen/p5-2-waerme.html'
ABSCHNITTE = [
    dict(id='A', titel='Wärme und Erwärmen',
         kurz=r'Wärme ist Energie, die wegen eines Temperaturunterschieds von einem Körper zum anderen fliesst. Solange der Stoff dabei nicht schmilzt oder siedet, gilt \(Q = m \cdot c \cdot \Delta T\). '
              r'Die spezifische Wärmekapazität \(c\) sagt, wie viel Energie \(1\;\text{kg}\) des Stoffs für \(1\;\text{K}\) braucht. '
              r'<strong>Werte in \(\text{J/(kg·K)}\):</strong> Wasser \(4182\), Eis \(2100\), Wasserdampf \(2010\). \(1\;\text{l}\) Wasser hat die Masse \(1\;\text{kg}\).',
         lernen=[14, 16], themenseite=[T5 + '#definition', T5 + '#waermemenge'],
         werkzeuge=['werkzeuge/teilchenbilder.html#aufgabe-aussagen', 'werkzeuge/formeln-umstellen.html#aufgabe-einsetzen', ('Einheitentrainer: Energie', 'werkzeuge/einheitentrainer.html#aufgabe-energie')],
         simulationen=['simulationen/waerme-3d.html#heizen']),
    dict(id='B', titel='Mischen und Ausgleich',
         kurz=r'Zwei Körper in Kontakt tauschen Wärme aus, bis beide dieselbe Temperatur \(\vartheta_{\text{m}}\) haben. Ohne Verluste ist die abgegebene Wärme so gross wie die aufgenommene: \(Q_{\text{ab}} = Q_{\text{auf}}\).',
         lernen=[15, 17], themenseite=[T5 + '#mischung'], werkzeuge=['werkzeuge/temperaturverlaeufe.html#aufgabe-mischen'],
         simulationen=['simulationen/temperaturausgleich.html']),
    dict(id='C', titel='Schmelzen, Verdampfen und Temperaturverlauf',
         kurz=r'Beim Schmelzen und Sieden bleibt die Temperatur gleich, obwohl Wärme zugeführt wird. Diese latente Wärme beträgt \(Q = m \cdot L_{\text{f}}\) beim Schmelzen und \(Q = m \cdot L_{\text{v}}\) beim Verdampfen. '
              r'Beim Erstarren und Kondensieren wird gleich viel wieder frei. <strong>Werte für Wasser:</strong> \(L_{\text{f}} = 334\;\text{kJ/kg}\), \(L_{\text{v}} = 2256\;\text{kJ/kg}\); \(c\) in \(\text{J/(kg·K)}\): Wasser \(4182\), Eis \(2100\), Dampf \(2010\).',
         lernen=[18, 19], themenseite=[T5 + '#heizkurve'],
         werkzeuge=['werkzeuge/temperaturverlaeufe.html#aufgabe-zuordnen', 'werkzeuge/temperaturverlaeufe.html#aufgabe-zeichnen'],
         simulationen=['simulationen/eis-im-getraenk.html']),
    dict(id='D', titel='Heizwert und Wirkungsgrad',
         kurz=r'Der Heizwert \(H\) sagt, wie viel Energie beim Verbrennen von \(1\;\text{kg}\) Brennstoff frei wird: \(Q_{\text{zu}} = m \cdot H\). Davon kommt nur der Anteil \(\eta\) dort an, wo er gebraucht wird: \(Q_{\text{nutz}} = \eta \cdot Q_{\text{zu}}\).',
         lernen=[22], themenseite=[T5 + '#wirkungsgrad'], werkzeuge=[('Einheitentrainer: Energie', 'werkzeuge/einheitentrainer.html#aufgabe-energie')],
         simulationen=['simulationen/verbrennungsmotor-3d.html']),
    dict(id='E', titel='Energiequellen, Wärmetransport und Treibhauseffekt',
         kurz='Hier ordnest du zu, vergleichst und begründest, gerechnet wird nicht. Mehr Aufgaben zum Treibhauseffekt stehen in Lernpfad 4.3 Energie (Abschnitt F) und Lernpfad 6.1 Wellen (Abschnitt E).',
         lernen=[20, 21, 23, 24], themenseite=[T5 + '#waermepumpe', T5 + '#transport', T5 + '#treibhaus', ('Lernpfad 4.3 Energie', 'lernpfade/energie.html'), ('Lernpfad 6.1 Wellen', 'lernpfade/wellen.html')],
         werkzeuge=[], simulationen=['simulationen/waerme-3d.html#thermos', 'simulationen/waermepumpe-3d.html']),
]

KOMPETENZEN = {'5.2-1': 'Wärme und Temperatur', '5.2-2': 'Wärmebilanz und thermisches Gleichgewicht', '5.2-3': 'Temperaturverlauf', '5.2-4': 'Heizwert und Wirkungsgrad',
               '5.2-5': 'Erneuerbare Energien', '5.2-6': 'Wärmetransport', '5.2-7': 'Atmosphäre und Treibhauseffekt'}

# Foliennummer der Präsentation Thermodynamik
LERNEN = {'waerme': 14, 'misch': 15, 'kocher': 16, 'eisen': 17, 'heizkurve': 18, 'eistee': 19, 'transport': 20, 'treibhaus': 21, 'heizwert': 22, 'pumpe': 23, 'systeme': 24}

_W = lambda name, wort: f'<a href="https://de.wikipedia.org/wiki/{name}" target="_blank" rel="noopener">{wort}</a>'
QUELLE = ('Stoffwerte und Heizwerte wie auf der Themenseite Wärme und in der Formelsammlung. Tabellenwerte schwanken je nach Quelle um einige Prozent, die Wärmekapazitäten von Aluminium, Kupfer, Eisen, Beton, Ziegel, Glas, Eis und Wasser '
          'stehen zum Vergleich in ' + _W('Spezifische_Wärmekapazität', 'Wikipedia, Spezifische Wärmekapazität') + '. Heizwerte: ' + _W('Heizwert', 'Wikipedia, Heizwert') + '. Unterkühltes Wasser: ' + _W('Unterkühlung_(Thermodynamik)', 'Wikipedia, Unterkühlung')
          + '. Strahlung vom Himmel: ' + _W('Atmosphärische_Gegenstrahlung', 'Wikipedia, Atmosphärische Gegenstrahlung') + '. Wirkungsgrade der Anlagen auf der Insel: ' + _W('Wirkungsgrad', 'Wikipedia, Wirkungsgrad')
          + ' (gewählt innerhalb der dort genannten Bereiche), ihre Treibhausgase: <a href="https://en.wikipedia.org/wiki/Life-cycle_greenhouse_gas_emissions_of_energy_sources" target="_blank" rel="noopener">Wikipedia (englisch), Life-cycle greenhouse gas emissions of energy sources</a>, Medianwerte des Weltklimarats (IPCC) von 2014'
          + ' (alle gelesen am 31.12.2026). Alle übrigen Daten der Aufgaben, auch die anderen Wirkungsgrade und die Verluste, sind frei gewählt.')

# (Abschnitt, Stufe): (Aufgaben, Teilaufgaben); im Kern Mindestwerte
UMFANG = {('A', 'kern'): (6, 16), ('A', 'vertiefung'): (1, 3), ('B', 'kern'): (5, 12), ('B', 'vertiefung'): (2, 5), ('C', 'kern'): (6, 16), ('C', 'vertiefung'): (3, 7),
          ('D', 'kern'): (4, 10), ('D', 'vertiefung'): (1, 3), ('E', 'kern'): (6, 16), ('', 'anwendung'): (7, 18), ('', 'zusatz'): (4, 8)}

# Minuten je Teilaufgabe (Annahme, nicht erprobt); Teile zum Antippen zählen WAHL_MINUTEN
MINUTEN = dict(kern=4, vertiefung=6, anwendung=7, zusatz=10)
WAHL_MINUTEN = 2


def t(text, resultat, loesung, pruefung, **mehr):
    return dict(text=text, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


def w(text, wahl, resultat, loesung, pruefung, **mehr):
    """Teil zum Antippen: wahl sind die Antworten, resultat ist die richtige; pruefung rechnet sie aus."""
    return dict(text=text, wahl=wahl, resultat=resultat, loesung=loesung, pruefung=pruefung, **mehr)


RF = ('Richtig', 'Falsch')
WEGE = ('Wärmeleitung', 'Konvektion', 'Wärmestrahlung')

# ── Rechenhilfen für pruefung: Energieinhalt gegenüber flüssigem Wasser von 0 °C, danach die Endtemperatur suchen ─────────────
_c = lambda x: Q(x, (0, 2, -2, -1))
_L = lambda x: Q(x, (0, 2, -2))
CW, CEIS, CDAMPF, LF, LV, DICHTE = _c(4182), _c(2100), _c(2010), _L(334e3), _L(2256e3), Q(1000, (1, -3))
ENERGIE = (1, 2, -2)


def wasser(m, grad, zustand=''):
    """Wasser als (Energieinhalt J, Wassermasse kg, übrige Wärmekapazität J/K). Unter 0 °C ist es Eis, über 100 °C Dampf, sonst sagt es zustand."""
    m = m.v
    if grad < 0 or zustand == 'eis':
        return (m * (CEIS.v * grad - LF.v), m, 0)
    if grad > 100 or zustand == 'dampf':
        return (m * (CW.v * 100 + LV.v + CDAMPF.v * (grad - 100)), m, 0)
    return (m * CW.v * grad, m, 0)


def koerper(m, c, grad):
    """Körper ohne Umwandlung: Masse, spezifische Wärmekapazität, Temperatur in °C."""
    return ((m * c).v * grad, 0, (m * c).v)


def inhalt(*teile):
    return Q(sum(x[0] for x in teile), ENERGIE)


def aufheizen(a, e):
    """Energie von Zustand a nach Zustand e (gleiche Masse)."""
    return Q(e[0] - a[0], ENERGIE)


def ende(*teile, was='T', dazu=0):
    """Gemeinsamer Endzustand ohne Verluste (dazu: zugeführte Energie in J), durch Halbierungssuche: Temperatur, 'eis' oder 'dampf' (Masse)."""
    E, m, C = (sum(x[i] for x in teile) for i in range(3))
    E += Q.von(dazu).v

    def bedarf(x, stufe):                                        # Energie des Ganzen bei x °C; stufe 0 Eis, 1 Wasser, 2 Dampf
        return m * (CEIS.v * x - LF.v if stufe == 0 else CW.v * x if stufe == 1 else CW.v * 100 + LV.v + CDAMPF.v * (x - 100)) + C * x
    if m and bedarf(0, 0) <= E <= 0:
        T, eis, dampf = 0, -E / LF.v, 0
    elif m and bedarf(100, 1) <= E <= bedarf(100, 2):
        T, eis, dampf = 100, 0, (E - bedarf(100, 1)) / LV.v
    else:
        stufe, u, o = (1, -200, 3000) if not m else (0, -200, 0) if E < 0 else (1, 0, 100) if E < bedarf(100, 1) else (2, 100, 3000)
        for _ in range(60):
            T = (u + o) / 2
            u, o = (T, o) if bedarf(T, stufe) < E else (u, T)
        eis, dampf = (m if stufe == 0 else 0), (m if stufe == 2 else 0)
    return {'T': Q(T + NULLPUNKT, (0, 0, 0, 1)), 'eis': Q(eis, (1,)), 'dampf': Q(dampf, (1,))}[was]


def richtung(a, b, namen):
    """Wärme fliesst vom wärmeren zum kälteren Körper."""
    return namen[0] if a > b else namen[1] if a < b else namen[2]


def mehr(x, y, namen):
    """Name zum grösseren Wert; der dritte Name bei Gleichheit."""
    x, y = Q.von(x).v, Q.von(y).v
    return namen[2] if math.isclose(x, y, rel_tol=1e-9) else namen[0] if x > y else namen[1]


def groesste(werte, namen):
    return namen[max(range(len(werte)), key=lambda i: Q.von(werte[i]).v)]


def hoch(x, y):
    return mehr(x, y, ('höher', 'tiefer', 'gleich hoch'))


def c_gemessen(grad):
    """bk3: spezifische Wärmekapazität, die man mit 120 °C ausrechnet, wenn das Gestein in Wirklichkeit mit grad °C ins Wasser kommt."""
    m, mw, c = Q(0.62, (1,)), Q(1.10, (1,)), _c(833)
    T = ende(koerper(m, c, grad), wasser(mw, 17.0)).v - NULLPUNKT
    return CW * mw * (T - 17.0) / (m * (120 - T))


def suche(f, u, o):
    """Halbierungssuche: Nullstelle der steigenden Funktion f zwischen u und o."""
    for _ in range(60):
        x = (u + o) / 2
        u, o = (x, o) if f(x) < 0 else (u, x)
    return x


def wasser_fuer(m, c, heiss, kalt, schluss):
    """Kleinste Masse Wasser von kalt °C, die einen Körper von heiss °C aufnimmt und dabei höchstens schluss °C erreicht."""
    return Q(suche(lambda x: schluss + NULLPUNKT - ende(koerper(m, c, heiss), wasser(Q(x, (1,)), kalt)).v, 0.01, 100), (1,))


def gefaess_aus(E, bad, schluss):
    """Wärmekapazität des Gefässes (J/K), mit der die Energie E Wasser und Gefäss von derselben Temperatur auf schluss °C bringt."""
    start = bad[0] / bad[1] / CW.v
    return Q(suche(lambda C: schluss + NULLPUNKT - ende(bad, (C * start, 0, C), dazu=E).v, 0, 1e5), (1, 2, -2, -1))


def dampf_bis(schluss, *kalt):
    """Masse Dampf von 100 °C, die beim Einleiten alles auf schluss °C bringt."""
    return Q(suche(lambda x: ende(*kalt, wasser(Q(x, (1,)), 100, 'dampf')).v - NULLPUNKT - schluss, 0, 1000), (1,))


def liefert(wind, sonne):
    """Einzige Anlage der Insel, die bei diesem Wetter Strom liefert."""
    da = [n for n, x in (('Windturbine', wind), ('Solaranlage', sonne), ('Gaskraftwerk', True)) if x]
    return da[0] if len(da) == 1 else da


GEGENSTRAHLUNG = {'klar': 300, 'bedeckt': 370}                     # W/m², Beispiel aus Wikipedia, Atmosphärische Gegenstrahlung


def zugabe(m, vorher, dazu, schluss):
    """Masse Wasser von dazu °C, die man zu m Wasser von vorher °C geben muss, damit schluss °C herauskommen."""
    s = 1 if dazu > vorher else -1
    return Q(suche(lambda x: s * (ende(wasser(m, vorher), wasser(Q(x, (1,)), dazu)).v - NULLPUNKT - schluss), 0, 1000), (1,))


def fluessig(punkte):
    """Abschnitte der Heizkurve, in denen Flüssigkeit da ist: vom ersten waagrechten Stück bis und mit dem zweiten."""
    flach = [i for i, (p, q) in enumerate(zip(punkte, punkte[1:])) if p[1] == q[1]]
    n = [f'{"ABCDEF"[i]}–{"ABCDEF"[i + 1]}' for i in range(flach[0], flach[1] + 1)]
    return ', '.join(n[:-1]) + ' und ' + n[-1]


def stufe(punkte, hoehe):
    """Länge des waagrechten Stücks auf dieser Höhe, in Achseneinheiten."""
    return next(q[0] - p[0] for p, q in zip(punkte, punkte[1:]) if p[1] == q[1] == hoehe)


def verdunsten(m, C, grad):
    """Temperatur eines Körpers mit der Wärmekapazität C (J/K), nachdem er m Wasser verdunstet hat, in 1000 Portionen."""
    T = grad
    for _ in range(1000):
        T -= m.v / 1000 * LV.v / C.v
    return Q(T + NULLPUNKT, (0, 0, 0, 1))


def unterkuehlt(m, grad):
    """Flüssiges Wasser unter 0 °C."""
    return (m.v * CW.v * grad, m.v, 0)


def eisgrenze(m, warm, kalt):
    """Grösste Eismasse von kalt °C, die in m Wasser von warm °C noch ganz schmilzt."""
    return Q(suche(lambda x: 1 if ende(wasser(m, warm), wasser(Q(x, (1,)), kalt), was='eis').v > 1e-9 else -1, 0.001, 10), (1,))


def herkunft(quelle):
    """Woher die Energie stammt: Alter des gespeicherten Sonnenlichts in Jahren, None ohne Sonne."""
    alter = {'Biogas': 1, 'Holz': 50, 'Erdgas': 1e8, 'Uran': None}[quelle]
    return HERKUNFT[2 if alter is None else 0 if alter < 1000 else 1]


def system(**merkmale):
    """Einziges System mit diesen Merkmalen."""
    alle = {'Speichersee': dict(strom=True, brennstoff=False, abruf=True, heizt=False), 'Photovoltaik': dict(strom=True, brennstoff=False, abruf=False, heizt=False),
            'Wärmepumpe': dict(strom=False, brennstoff=False, abruf=True, heizt=True), 'WKK': dict(strom=True, brennstoff=True, abruf=True, heizt=True)}
    passt = [n for n, x in alle.items() if all(x.get(k) == v for k, v in merkmale.items())]
    return passt[0] if len(passt) == 1 else passt


def transportweg(beruehrung, stoff_wandert):
    return 'Wärmestrahlung' if not beruehrung else 'Konvektion' if stoff_wandert else 'Wärmeleitung'


def topf(P):
    """z3: Topf in Zeitschritten. Verlust proportional zum Unterschied gegen 20 °C, bei 70 °C sind es 1.6 von 4.0 K/min. Ergebnis: höchste Temperatur."""
    C = 1.2 * CW.v
    k = C * (4.0 - 2.4) / 60 / 50
    T = 20.0
    for _ in range(200000):
        T += (P.v - k * (T - 20)) / C
    return Q(T + NULLPUNKT, (0, 0, 0, 1))


def eis_fuer(C, warm, kalt, schluss):
    """Eismasse von kalt °C, die einen Körper mit der Wärmekapazität C von warm auf schluss °C kühlt."""
    return Q(suche(lambda x: schluss + NULLPUNKT - ende((C.v * warm, 0, C.v), wasser(Q(x, (1,)), kalt)).v, 0, 30), (1,))


def dampf_fuer(m):
    """Kleinste Masse Dampf von 100 °C, nach der von m Eis (0 °C) nichts mehr übrig ist."""
    return Q(suche(lambda x: -1 if ende(wasser(m, 0, 'eis'), wasser(Q(x, (1,)), 100, 'dampf'), was='eis').v > 1e-9 else 1, 0, 1), (1,))


# ── Bausteine der Ausgangsfiguren ─────────────────────────────────────────────────────────────────
NASS, NASSRAND, METALL, OEL, HEISS, STEIN = '#cfe3ee', '#7fa8bd', '#c3cad1', '#f0d28a', '#e08a5b', '#cfc8ba'


def zug(p, farbe=GRAU, b=5, mehr=''):
    return '<polyline points="' + ' '.join(f'{z(x)},{z(y)}' for x, y in p) + f'" fill="none" stroke="{farbe}" stroke-width="{b}" stroke-linecap="round" stroke-linejoin="round"{mehr}/>'


def rohr(p, innen=NASS, b=9):
    """Rohr mit Wand und Inhalt."""
    return (zug(p, TINTE, b) + zug(p, innen, b - 3.4)).replace('stroke-linecap="round"', 'stroke-linecap="butt"')


def pfad(d, rand=TINTE, b=1.6, fuell='none'):
    return f'<path d="{d}" fill="{fuell}" stroke="{rand}" stroke-width="{b}" stroke-linejoin="round" stroke-linecap="round"/>'


def gefaess(x1, x2, oben, unten, voll, inhalt=NASS, rand=TINTE, b=3.4, spiegel=NASSRAND):
    """Offenes Gefäss im Schnitt: Wände bei x1 und x2 (Wandmitte), Boden bei unten, gefüllt bis voll."""
    return recht(x1, voll, x2 - x1, unten - voll, inhalt, 'none', 0, 0) + linie(x1, voll, x2, voll, spiegel, 1.8) + pfad(f'M{z(x1)} {z(oben)} V{z(unten - 6)} Q{z(x1)} {z(unten)} {z(x1 + 6)} {z(unten)} H{z(x2 - 6)} Q{z(x2)} {z(unten)} {z(x2)} {z(unten - 6)} V{z(oben)}', rand, b)


def thermometer(x, oben, unten, stand=0.5):
    """Thermometer, Kugel unten; stand: Anteil der Säule."""
    y = unten - 6 - (unten - oben - 14) * stand
    return recht(x - 3.6, oben, 7.2, unten - oben - 4, '#fff', TINTE, 3.6, 1.3) + linie(x, y, x, unten, ROT, 2.6) + kreis(x, unten, 5.6, ROT, TINTE, 1.3)


def flamme(x, y, h=24):
    """Gasflamme, Fuss bei (x, y)."""
    k = h * 0.32
    return (pfad(f'M{z(x)} {z(y - h)} Q{z(x + k * 1.5)} {z(y - h * 0.45)} {z(x + k * 0.7)} {z(y)} H{z(x - k * 0.7)} Q{z(x - k * 1.5)} {z(y - h * 0.45)} {z(x)} {z(y - h)} Z', '#d9772b', 1.2, '#f4b04a')
            + pfad(f'M{z(x)} {z(y - h * 0.5)} Q{z(x + k * 0.7)} {z(y - h * 0.2)} {z(x + k * 0.3)} {z(y)} H{z(x - k * 0.3)} Q{z(x - k * 0.7)} {z(y - h * 0.2)} {z(x)} {z(y - h * 0.5)} Z', 'none', 0, '#5f8fc4'))


def zeiger(x1, y1, x2, y2, name, anker='', gr=13):
    """Hinweislinie von einem Teil (x1, y1) zu seiner Beschriftung bei (x2, y2)."""
    a = anker or ('start' if x2 >= x1 else 'end')
    return kreis(x1, y1, 1.8, TINTE, TINTE, 0.5) + linie(x1, y1, x2, y2, TINTE, 1) + text(x2 + {'start': 4, 'end': -4, 'middle': 0}[a], y2 + (4.5 if a != 'middle' else -5), name, a, gr=gr)


def grund(x1, x2, y=0):
    """Unterlage als Linie."""
    return linie(x1, y, x2, y, GRAU, 2.4)


def welle(x, y, dx, dy, farbe=ROT, n=4, a=3.4, b=2):
    """Gewellter Pfeil: Strahlung."""
    l, c = math.hypot(dx, dy), math.atan2(dy, dx)
    p = [(i / 40 * (l - 8), a * math.sin(i / 40 * n * 2 * math.pi)) for i in range(41)] + [(l - 6, 0)]
    q = [(x + u * math.cos(c) - v * math.sin(c), y + u * math.sin(c) + v * math.cos(c)) for u, v in p]
    return zug(q, farbe, b) + spitze(x + dx, y + dy, c, 9, farbe)


NM = lambda x, y: text(x, y, 'nicht massstäblich', gr=12, farbe=GRAU)


# ── Ausgangsfiguren zu A ──────────────────────────────────────────────────────────────────────────
def f_bolzen():
    s = grund(-20, 318) + gefaess(0, 200, -122, -3, -104)
    s += recht(66, -17, 12, 13, METALL, TINTE, 1, 1.4) + recht(78, -14, 38, 7, METALL, TINTE, 1, 1.4) + ''.join(linie(x, -13.4, x - 2, -7.6, GRAU, 1) for x in range(94, 116, 5))
    s += text(100, -62, 'Wasser 35 °C') + zeiger(110, -10.5, 216, -40, 'Bolzen 80 °C') + NM(266, -10)
    return svg(s, -24, -132, 324, 8, 'Ein Stahlbolzen mit 80 Grad liegt auf dem Boden eines Wasserbehälters mit 35 Grad. Nicht massstäblich.')


def f_betonboden():
    s = recht(-14, 0, 288, 34, STEIN) + ''.join(kreis(x, y, 1.6, GRAU, GRAU, 0.4) for x, y in ((10, 12), (44, 24), (62, 8), (206, 11), (236, 25), (262, 12), (24, 27), (190, 26)))
    s += recht(262, -110, 12, 110, '#e9e2d2') + recht(-14, -110, 12, 14, '#e9e2d2') + recht(-14, -20, 12, 20, '#e9e2d2') + recht(-10.5, -96, 5, 76, '#dcebf3', NASSRAND, 0, 1.2)
    s += f'<polygon points="-20,-110 280,-110 268,-126 -8,-126" fill="#c98b6b" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    s += ''.join(linie(-60, y - 32.2, -8 - (y + 6) / 0.62, -6, '#e0a92e', 2) + spitze(-8 - (y + 2) / 0.62, -2, math.atan(0.62), 9, '#e0a92e') for y in (-86, -60, -34))
    s += kreis(-84, -126, 15, '#f2c94c', '#d99a1c') + text(126, 22, 'Betonboden 8.0 t') + text(204, -40, 'Wohnraum', gr=13) + zeiger(-8, -44, 176, -84, 'Fenster')
    return svg(s, -104, -146, 290, 40, 'Schnitt durch ein Haus: Die Sonne scheint durch ein grosses Fenster auf einen Betonboden mit der Masse 8.0 Tonnen.')


def f_metallblock():
    s = grund(-20, 300) + recht(20, -108, 128, 105, '#ead9b0', '#b89a5e', 6) + recht(38, -90, 92, 72, METALL)
    s += zug([(108.5, -126), (108.5, -142), (188, -142), (188, -46), (206, -46)], TINTE, 2) + recht(104, -128, 9, 92, HEISS, TINTE, 3) + thermometer(62, -146, -40, 0.35)
    s += recht(206, -72, 78, 69, FLAECHE) + recht(216, -62, 58, 22, '#fff', GRAU, 2, 1.2) + text(245, -46, '200 W', mehr=' font-weight="600"') + text(245, -17, 'Netzgerät', gr=13)
    s += text(84, -24, 'Metall 1.50 kg', gr=12) + zeiger(28, -60, 2, -78, 'Isolation', 'end') + zeiger(110, -118, 122, -122, 'Heizstab') + zeiger(62, -136, 36, -146, 'Thermometer', 'end')
    return svg(s, -66, -160, 304, 8, 'Ein Metallblock steckt in einer Isolation. In einer Bohrung sitzt ein Heizstab, der an einem Netzgerät mit 200 Watt hängt, in einer zweiten ein Thermometer.')


def f_whirlpool():
    s = grund(-20, 320) + rohr([(196, -66), (250, -66), (250, -50)]) + rohr([(196, -22), (228, -22)])
    s += recht(-6, -96, 206, 93, HOLZ) + ''.join(linie(x, -96, x, -3, '#b98f55', 1.2) for x in range(20, 200, 26))
    s += pfad('M10 -96 V-60 H40 V-14 H154 V-60 H184 V-96 Z', TINTE, 2, '#f4f1ea') + pfad('M11 -84 V-61 H41 V-15 H153 V-61 H183 V-84 Z', 'none', 0, NASS) + linie(11, -84, 183, -84, NASSRAND, 2)
    s += rohr([(183, -66), (200, -66)]) + rohr([(153, -22), (200, -22)]) + recht(228, -50, 72, 47, FLAECHE) + text(264, -30, 'Heizung', gr=13) + text(264, -13, '3.0 kW', gr=13, mehr=' font-weight="600"')
    s += pfeil(240, -80, -26, 0, BLAU, 1.8) + text(96, -48, '900 l Wasser')
    return svg(s, -24, -112, 324, 8, 'Whirlpool im Schnitt mit 900 Litern Wasser. Zwei Rohre verbinden ihn mit einer Heizung von 3.0 Kilowatt.')


def f_dusche():
    """Warmwasser mit Rückgewinnung als Schema: Kaltwasser läuft durch den Wärmetauscher, das Abwasser in Gegenrichtung."""
    kalt, warm, ab = NASS, '#f0b99a', '#d3dbc8'
    # Abwasser: Dusche -> Tauscher -> Kanalisation
    s = rohr([(34, -34), (34, 52), (120, 52)], ab, 11) + rohr([(210, 52), (325, 52)], ab, 11)
    # Frischwasser: rechts herein -> Tauscher -> Erhitzer -> Brause
    s += rohr([(325, 24), (210, 24)], kalt) + rohr([(120, 24), (98, 24), (98, -64)], kalt) + rohr([(98, -112), (98, -142), (34, -142), (34, -132)], warm)
    s += recht(116, 10, 98, 56, '#f4f1ea') + text(165, 34, 'Wärme-', gr=13) + text(165, 50, 'tauscher', gr=13) + recht(60, -112, 78, 48, FLAECHE) + text(99, -92, 'Durchlauf-', gr=13) + text(99, -76, 'erhitzer', gr=13)
    s += pfad('M24 -132 H44 L50 -124 H18 Z', TINTE, 1.6, METALL) + ''.join(linie(x, -121, 34 + (x - 34) * 1.3, -42, NASSRAND, 1.5, STRICH) for x in (22, 30, 38, 46)) + pfad('M2 -46 V-34 H28 M40 -34 H56 V-46', TINTE, 3)
    s += recht(318, -14, 14, 90, STEIN) + text(268, -6, 'Kaltwasser', gr=13) + text(268, 10, '10 °C', gr=13) + text(312, -20, 'Hauswand', gr=13) + text(266, 78, 'Kanalisation', gr=13) + text(110, -26, '21 °C', 'start', gr=13) + text(60, -152, '38 °C', gr=13) + text(-8, -20, 'Abwasser', 'middle', gr=13)
    s += pfeil(300, 24, -30, 0, BLAU, 1.6) + pfeil(232, 52, 30, 0, GRAU, 1.6) + pfeil(98, -10, 0, -26, BLAU, 1.6) + pfeil(34, 0, 0, 28, GRAU, 1.6)
    return svg(s, -44, -172, 344, 88, 'Schema einer Dusche: Kaltwasser fliesst durch einen Wärmetauscher, kommt mit 21 Grad heraus, wird im Durchlauferhitzer auf 38 Grad geheizt und kommt zur Brause. Das Abwasser fliesst durch denselben Wärmetauscher in die Kanalisation.')


# ── Ausgangsfiguren zu B ──────────────────────────────────────────────────────────────────────────
def f_oelbad():
    s = grund(-20, 340) + gefaess(0, 210, -98, -3, -72, OEL, '#6d7680', 6, '#c99a2e')
    s += ''.join(recht(x, y, 34, 13, METALL, TINTE, 3, 1.4) + kreis(x + 9, y + 6.5, 2.6, OEL, TINTE, 1) + kreis(x + 25, y + 6.5, 2.6, OEL, TINTE, 1) for x, y in ((52, -20), (90, -20), (128, -20), (71, -34), (109, -34)))
    s += text(105, -50, 'Öl 6.0 kg') + zeiger(150, -14, 230, -34, 'Aluminiumteile') + zeiger(210, -88, 230, -84, 'Stahlwanne')
    return svg(s, -24, -108, 344, 8, 'Fünf Aluminiumteile liegen in einer Stahlwanne mit Öl.')


def f_gestein():
    s = grund(-20, 300) + recht(0, -128, 150, 125, '#ead9b0', '#b89a5e', 8) + gefaess(20, 130, -118, -16, -92, b=2.4)
    s += recht(-4, -140, 158, 14, '#d9c48e', '#b89a5e', 4) + thermometer(48, -166, -64, 0.4)
    s += pfad('M66 -20 Q62 -40 78 -46 Q92 -56 106 -44 Q120 -36 115 -20 Z', TINTE, 1.6, '#a9a297') + pfad('M78 -40 L88 -33 M98 -42 L104 -32', GRAU, 1)
    s += zeiger(108, -32, 176, -40, 'Gestein 0.62 kg') + zeiger(120, -80, 176, -76, 'Wasser 1.10 kg') + zeiger(142, -112, 176, -112, 'Isolation') + zeiger(48, -156, 72, -164, 'Thermometer')
    return svg(s, -24, -180, 304, 8, 'Isoliertes Gefäss mit Deckel. Im Wasser liegt ein Gesteinsbrocken, ein Thermometer steckt durch den Deckel.')


def f_kupferbad():
    s = grund(-20, 300) + gefaess(0, 130, -112, -3, -80, b=2.8)
    s += zug([(28, -13), (62, -13), (76, -13), (84, -21), (84, -60)], TINTE, 15) + zug([(28, -13), (62, -13), (76, -13), (84, -21), (84, -60)], '#c77b4a', 12)
    s += f'<ellipse cx="84" cy="-66" rx="6" ry="2.4" fill="#7d4524" stroke="{TINTE}" stroke-width="1"/>'
    s += zeiger(84, -40, 154, -44, 'Kupferbogen 0.35 kg') + zeiger(114, -70, 154, -76, 'Wasser')
    return svg(s, -24, -120, 304, 8, 'Ein Kupferbogen liegt in einem Gefäss mit Wasser.')


def f_eimer():
    s = recht(-6, -206, 10, 203, STEIN) + grund(-6, 250)
    s += rohr([(4, -186), (92, -186), (92, -152)], '#f0b99a', 11) + rohr([(4, -152), (92, -152)], NASS, 11) + rohr([(92, -152), (138, -152), (138, -126)], '#dfd6d2', 11)
    s += ''.join(linie(x, y - 6, x, y - 15, TINTE, 3) + linie(x - 9, y - 15, x + 9, y - 15, f, 5) for x, y, f in ((66, -186, ROT), (66, -152, BLAU)))
    s += linie(135, -119, 135, -46, NASSRAND, 1.6) + linie(141, -119, 141, -46, NASSRAND, 1.6)
    s += f'<polygon points="99,-46 177,-46 169,-3 107,-3" fill="{NASS}"/>' + linie(99, -46, 177, -46, NASSRAND, 1.8) + pfad('M92 -82 L107 -3 H169 L184 -82', '#4f7f5c', 4)
    s += text(24, -196, '60 °C', 'middle', ROT, 13) + text(24, -133, '9 °C', 'middle', BLAU, 13) + zeiger(178, -64, 202, -70, 'Eimer')
    return svg(s, -12, -220, 262, 8, 'Ein Wasserhahn an der Wand mischt heisses Wasser von 60 Grad und kaltes von 9 Grad. Das Wasser läuft in einen Eimer am Boden.')


def f_kalorimeter():
    s = grund(-20, 268) + recht(0, -132, 140, 129, '#ead9b0', '#b89a5e', 8) + gefaess(22, 118, -122, -18, -84, b=4, rand='#6d7680') + recht(-4, -142, 148, 12, '#d9c48e', '#b89a5e', 4)
    s += zug([(94, -158), (94, -172), (220, -172), (220, -66)], TINTE, 2) + recht(89.5, -160, 9, 128, HEISS, TINTE, 3) + thermometer(48, -170, -40, 0.4)
    s += recht(180, -66, 80, 63, FLAECHE) + recht(191, -57, 58, 22, '#fff', GRAU, 2, 1.2) + text(220, -41, '60 W', mehr=' font-weight="600"') + text(220, -15, 'Netzgerät', gr=13)
    s += zeiger(22, -62, -14, -62, 'Metallgefäss') + zeiger(34, -28, -14, -28, 'Wasser') + zeiger(8, -112, -14, -98, 'Isolation') + zeiger(98, -152, 126, -152, 'Heizstab') + zeiger(48, -160, 24, -160, 'Thermometer')
    return svg(s, -98, -182, 272, 8, 'Kalorimeter: ein Metallgefäss mit Wasser in einer Isolation. Durch den Deckel stecken ein Thermometer und ein Heizstab, der an einem Netzgerät mit 60 Watt hängt.')


def f_zwei_wege():
    def bad(x, dosen, name):
        q = gefaess(x, x + 84, -64, -3, -50, '#f3c4a8', b=2.8, spiegel=HEISS)
        for u, n in dosen:
            q += recht(x + u, -44, 24, 36, NASS, TINTE, 2, 1.6) + text(x + u + 12, -21, n, mehr=' font-weight="600"')
        return q + text(x + 42, 20, name, gr=13)
    s = grund(-12, 332) + bad(0, [(12, 'A'), (48, 'B')], 'gleichzeitig') + bad(122, [(30, 'A')], 'zuerst A') + bad(236, [(30, 'B')], 'danach B') + linie(103, -86, 103, 24, GRAU, 1.2, STRICH) + pfeil(211, -30, 20, 0, TINTE, 2)
    s += text(42, -74, 'Weg 1', mehr=' font-weight="600"') + text(221, -74, 'Weg 2', mehr=' font-weight="600"')
    return svg(s, -14, -94, 334, 28, 'Weg 1: Dose A und Dose B stehen gleichzeitig im heissen Bad. Weg 2: Zuerst steht Dose A im Bad, danach Dose B im selben Bad.')


# ── Ausgangsfiguren zu C ──────────────────────────────────────────────────────────────────────────
STOFF = [(0, 0), (50, 100), (150, 100), (300, 200), (500, 200), (600, 300)]              # (kJ, °C), 0.50 kg eines Stoffs
WAERMEACHSE, ZEITACHSE, GRADACHSE = ('Q', '', 'kJ'), ('t', '', 'min'), ('ϑ', '', '°C')


def f_stoff():
    namen = [(x, y, n, 'end' if n in 'ACE' else 'start') for (x, y), n in zip(STOFF, 'ABCDEF')]
    return graph([(STOFF, BLAU, '', (0, 0))], 600, 100, 300, 50, WAERMEACHSE, GRADACHSE,
                 'Temperatur gegen zugeführte Wärme: von A bei 0 Grad ansteigend zu B bei 50 Kilojoule und 100 Grad, waagrecht bis C bei 150 Kilojoule, ansteigend zu D bei 300 Kilojoule und 200 Grad, waagrecht bis E bei 500 Kilojoule, ansteigend zu F bei 600 Kilojoule und 300 Grad.',
                 punkte=[(x, y, '', 'start') for x, y, _, _ in namen]).replace('</svg>', ''.join(
                     text(x / 600 * 250 + dx, -y / 300 * 140 + dy, n, mehr=' font-weight="600"') for (x, y, n, _), (dx, dy) in zip(namen, ((12, -5), (-8, -7), (0, 18), (-8, -7), (0, 18), (-11, 4)))) + '</svg>')


def f_zinn():
    s = grund(-20, 300) + linie(30, -58, 22, -2, '#6d7680', 4) + linie(130, -58, 138, -2, '#6d7680', 4) + linie(24, -58, 136, -58, '#6d7680', 5)
    s += recht(66, -9, 28, 6, METALL) + recht(74, -26, 12, 18, METALL) + flamme(80, -26, 27) + zug([(94, -6), (176, -6)], '#b85a00', 4) + recht(176, -52, 34, 49, '#7f9fb8', TINTE, 6) + recht(186, -60, 14, 9, METALL)
    s += f'<polygon points="50,-84 110,-84 105,-64 55,-64" fill="#d3d7db"/>' + pfad('M44 -108 L54 -62 H106 L116 -108', '#5b5349', 5) + linie(50, -84, 110, -84, GRAU, 1.6)
    s += recht(70, -79, 20, 14, '#f1f3f5', TINTE, 2, 1.3) + zug([(113, -96), (158, -104)], '#5b5349', 5)
    s += zeiger(84, -74, 96, -124, 'Zinn', 'start') + zeiger(48, -92, 22, -104, 'Tiegel', 'end') + zeiger(204, -30, 222, -36, 'Gas')
    return svg(s, -24, -138, 304, 8, 'Zinn schmilzt in einem Tiegel mit Griff. Der Tiegel steht auf einem Gestell über einem Gasbrenner, der an einer Gasflasche hängt.')


def f_kolben():
    s = grund(-20, 290) + recht(0, -14, 120, 11, HEISS) + pfad('M8 -150 V-14 H112 V-150', TINTE, 3.4) + recht(10, -40, 100, 24, NASS, 'none', 0, 0) + linie(10, -40, 110, -40, NASSRAND, 1.8)
    s += recht(10.5, -98, 99, 12, METALL, TINTE, 1) + linie(60, -98, 60, -158, '#6d7680', 5) + recht(40, -166, 40, 8, METALL)
    s += ''.join(kreis(x, y, 1.9, '#9db8c9', '#7fa8bd', 0.8) for x, y in ((24, -72), (40, -58), (52, -76), (66, -54), (78, -70), (92, -60), (32, -50), (98, -78)))
    s += zeiger(92, -92, 146, -104, 'Kolben, beweglich') + zeiger(84, -64, 146, -72, 'Wasserdampf') + zeiger(96, -28, 146, -40, 'Wasser') + zeiger(112, -8.5, 146, -12, 'Heizplatte 300 W')
    s += text(135, 18, 'während des Siedens, nicht massstäblich', gr=12, farbe=GRAU)
    return svg(s, -24, -174, 294, 26, 'Zylinder mit beweglichem Kolben auf einer Heizplatte während des Siedens. Unten ist Wasser, darüber Wasserdampf. Nicht massstäblich.')


def f_bowle():
    s = grund(-20, 300) + pfad('M4 -88 Q6 -12 66 -8 H104 Q164 -12 166 -88', TINTE, 3) + pfad('M8.5 -66 Q18 -14 66 -10.5 H104 Q152 -14 161.5 -66 Z', 'none', 0, '#f0c9b4') + linie(8.5, -66, 161.5, -66, '#c98a6a', 1.8) + recht(56, -7, 58, 4, TINTE, TINTE, 1, 1)
    s += f'<g transform="rotate(-6 84 -58)">' + recht(56, -72, 56, 30, '#eaf5fb', NASSRAND, 4, 1.8) + pfad('M64 -64 L74 -50 M84 -66 L90 -54 M98 -62 L104 -52', '#b9d6e6', 1.4) + '</g>'
    s += ''.join(kreis(x, y, 4.6, f, TINTE, 1) for x, y, f in ((34, -46, '#c9543f'), (130, -48, '#e0a92e'), (118, -26, '#c9543f'), (56, -24, '#e0a92e')))
    s += zeiger(100, -66, 186, -88, 'Eisblock 0.35 kg') + zeiger(140, -34, 186, -44, 'Bowle 1.8 kg')
    return svg(s, -24, -100, 304, 8, 'Ein Eisblock schwimmt in einer Glasschüssel mit Bowle.')


def f_faerbebad():
    bad = '#cdb6d8'
    s = grund(-20, 300) + linie(74, -20, 74, -2, '#6d7680', 5) + linie(226, -20, 226, -2, '#6d7680', 5) + gefaess(60, 240, -112, -20, -88, bad, '#6d7680', 5, '#9478a5')
    s += recht(-20, -168, 10, 166, STEIN) + rohr([(-10, -146), (96, -146), (96, -34), (190, -34)], '#f4f7f9', 10) + linie(190, -39, 190, -29, TINTE, 2)
    s += linie(36, -151, 36, -162, TINTE, 3) + linie(26, -162, 46, -162, ROT, 5)
    s += ''.join(kreis(x + d, y, r, '#fff', '#9478a5', 1) for x in (116, 138, 160, 182) for d, y, r in ((0, -45, 2.4), (3, -56, 2), (-2, -67, 1.6)))
    s += text(118, -142, 'Dampf 100 °C', 'start', gr=13) + zeiger(212, -70, 256, -78, 'Wasser') + zeiger(240, -44, 256, -44, 'Bottich')
    return svg(s, -24, -176, 316, 8, 'Aus der Wand kommt ein Rohr mit Ventil. Es führt Dampf in das gefärbte Wasser in einem Stahlbottich. Dort steigen Blasen aus dem waagrechten Rohrstück.')


def f_tuch():
    s = grund(-20, 250) + recht(0, -34, 130, 31, STEIN) + linie(0, -23, 130, -23, GRAU, 1) + ''.join(linie(x, -34, x, -23, GRAU, 1) for x in (22, 64, 106))
    s += recht(46, -124, 36, 90, '#7fa88c', TINTE, 8) + recht(54, -138, 20, 14, '#5b5349', TINTE, 2)
    s += pfad('M43 -112 Q64 -106 85 -112 L86 -44 Q64 -38 42 -44 Z', TINTE, 1.4, '#e9eef2') + ''.join(pfad(f'M46 {y} Q64 {y + 6} 83 {y}', '#aebfca', 1.2) for y in (-98, -84, -70, -56))
    s += ''.join(pfad(f'M-14 {y} q10 -7 20 0 t20 0', '#7fa8bd', 1.8) + spitze(33, y, 0.35, 8, '#7fa8bd') for y in (-96, -72))
    s += zeiger(76, -78, 112, -84, 'nasses Tuch') + zeiger(70, -131, 112, -128, 'Flasche 1.5 l') + text(2, -110, 'Wind', gr=13) + text(65, -9, 'Mauer', gr=13)
    return svg(s, -24, -148, 224, 8, 'Eine Trinkflasche steht auf einer Mauer im Wind. Um sie ist ein nasses Tuch gewickelt.')


def f_fischkiste():
    s = grund(-20, 300) + pfad('M0 -86 V-3 H180 V-86 H164 V-19 H16 V-86 Z', '#8b97a1', 1.8, '#f1f3f4') + recht(17, -50, 146, 30, NASS, 'none', 0, 0) + linie(17, -50, 163, -50, NASSRAND, 1.8)
    ort = ((29, -31, 12), (52, -29, -9), (76, -31, 21), (101, -29, -6), (126, -31, 14), (150, -30, -12), (38, -50, -14), (63, -51, 8), (88, -50, -18), (113, -51, 11), (138, -50, -5), (52, -70, 17), (77, -71, -10), (102, -70, 6), (126, -70, -16))
    s += ''.join(f'<g transform="translate({x} {y}) rotate({w_})">' + recht(-9, -8, 18, 16, '#eaf5fb', NASSRAND, 3, 1.5) + '</g>' for x, y, w_ in ort)
    s += zeiger(132, -72, 200, -84, 'Eis 2.5 kg') + zeiger(158, -40, 200, -52, 'Wasser 1.6 l') + zeiger(172, -14, 200, -20, 'isolierte Kiste')
    return svg(s, -24, -98, 304, 8, 'Isolierte Kiste im Schnitt mit Eisstücken und Wasser.')


EISHEIZEN = [(0, -20), (120000 / 334e3 * 2100 * 20 / 200 / 60, 0), (120000 / 334e3 * 2100 * 20 / 200 / 60 + 10, 0)]     # (min, °C), 200 W, Schmelzen 10 min
EISWEITER = EISHEIZEN + [(EISHEIZEN[-1][0] + 120000 / 334e3 * 4182 * 50 / 200 / 60, 50)]


# ── Ausgangsfiguren zu D ──────────────────────────────────────────────────────────────────────────
def f_flasche_holz():
    s = grund(-20, 320) + recht(20, -98, 56, 94, '#7f9fb8', TINTE, 12) + recht(26, -6, 44, 4, GRAU) + recht(42, -108, 12, 12, METALL) + pfad('M32 -98 V-114 H64 V-98', TINTE, 2.4) + text(48, -56, 'Propan', farbe='#fff', gr=13) + text(48, -38, '11 kg', farbe='#fff', gr=13)
    reihen = [(132 + 24 * i, -14) for i in range(6)] + [(144 + 24 * i, -34) for i in range(5)] + [(156 + 24 * i, -54) for i in range(4)] + [(168 + 24 * i, -74) for i in range(3)]
    s += ''.join(kreis(x, y, 11.4, HOLZ, '#8a6a3c', 1.6) + kreis(x, y, 6, 'none', '#b98f55', 1) + kreis(x, y, 1.6, '#b98f55', '#b98f55', 0.5) for x, y in reihen)
    s += recht(116, -44, 5, 41, GRAU) + recht(263, -44, 5, 41, GRAU) + text(192, -98, 'trockenes Holz', gr=13)
    return svg(s, -24, -122, 324, 8, 'Links steht eine Gasflasche mit 11 Kilogramm Propan, rechts liegt ein Stapel trockenes Holz.')


def f_aggregat():
    s = grund(-20, 330) + recht(0, -14, 210, 11, GRAU) + recht(8, -100, 100, 28, '#d9a441', TINTE, 4) + text(58, -81, 'Dieseltank', gr=13) + recht(8, -72, 5, 58, GRAU) + recht(103, -72, 5, 58, GRAU)
    s += recht(20, -58, 74, 44, '#c9543f', TINTE, 4) + text(57, -31, 'Motor', farbe='#fff', gr=13) + rohr([(57, -72), (57, -58)], '#d9a441', 7) + recht(94, -40, 22, 7, METALL) + recht(116, -62, 82, 48, '#7f9fb8', TINTE, 6) + text(157, -33, 'Generator', gr=13)
    s += zug([(198, -38), (238, -38)], TINTE, 2.4) + recht(238, -98, 82, 95, '#f4f1ea') + pfad('M232 -98 L279 -122 L326 -98 Z', TINTE, 1.6, '#c98b6b') + ''.join(recht(x, y, 16, 16, '#f6dc8a', GRAU, 1, 1.1) for x in (247, 271, 295) for y in (-88, -64)) + text(279, -24, '12 kW', mehr=' font-weight="600"')
    return svg(s, -24, -130, 334, 8, 'Notstromaggregat: Aus einem Tank fliesst Diesel in einen Motor. Dieser treibt einen Generator an, der ein Gebäude mit 12 Kilowatt versorgt.')


def f_rechaud():
    s = grund(-20, 290) + linie(24, -62, 14, -2, '#6d7680', 4) + linie(136, -62, 146, -2, '#6d7680', 4) + linie(16, -62, 144, -62, '#6d7680', 5)
    s += recht(56, -24, 48, 20, METALL, TINTE, 4) + recht(66, -28, 28, 5, GRAU) + ''.join(flamme(x, -28, 24) for x in (72, 88))
    s += gefaess(30, 130, -118, -66, -100, b=4, rand='#8a5a3a') + zug([(28, -108), (10, -108), (10, -98), (28, -98)], '#8a5a3a', 3.4) + zug([(132, -108), (150, -108), (150, -98), (132, -98)], '#8a5a3a', 3.4)
    s += zeiger(116, -84, 174, -88, 'Wasser 0.80 l') + zeiger(98, -12, 174, -26, 'Brenner mit Ethanol')
    return svg(s, -24, -128, 324, 8, 'Auf einem Rechaud steht ein Topf mit Wasser. Darunter brennt Ethanol in einem Brenner.')


def f_schreinerei():
    s = grund(-20, 300) + recht(0, -118, 8, 115, STEIN) + recht(272, -118, 8, 115, STEIN) + pfad('M-12 -118 L140 -166 L292 -118 Z', TINTE, 1.6, '#c98b6b')
    s += rohr([(92, -80), (92, -192)], '#6d7680', 12) + rohr([(116, -62), (188, -62), (188, -46)], '#e08a5b', 8) + rohr([(116, -14), (184, -14)], '#a9c8da', 8)
    s += recht(62, -80, 58, 77, '#5b5f63', TINTE, 5) + recht(72, -52, 38, 34, '#f8e3c0', TINTE, 3) + ''.join(flamme(x, -20, h) for x, h in ((83, 20), (92, 26), (101, 19)))
    s += recht(178, -50, 78, 40, '#eef0f2', TINTE, 3) + ''.join(linie(x, -46, x, -14, GRAU, 1.4) for x in range(188, 254, 11)) + recht(184, -10, 6, 7, GRAU) + recht(244, -10, 6, 7, GRAU)
    s += ''.join(f'<g transform="translate({x} {y}) rotate({w_})">' + recht(-l / 2, -4, l, 7, HOLZ, '#8a6a3c', 1, 1.2) + '</g>' for x, y, l, w_ in ((34, -7, 40, 0), (32, -14, 34, 0), (36, -21, 36, 0), (33, -28, 26, 0)))
    s += text(34, -42, 'Restholz', gr=12) + text(226, -62, 'Heizkörper', gr=13) + text(152, -96, 'Halle', gr=13) + zeiger(114, -72, 130, -80, 'Ofen') + zeiger(92, -180, 112, -182, 'Abgas')
    return svg(s, -24, -204, 304, 8, 'Schnitt durch eine Halle: Neben einem Ofen liegt Restholz. Zwei Rohre verbinden den Ofen mit einem Heizkörper, das Abgas geht durch ein Rohr im Dach ins Freie.')


def f_waermeverbund():
    rot, blau = '#e08a5b', '#a9c8da'
    s = grund(-20, 330) + rohr([(80, -3), (80, 14), (287, 14), (287, -3)], rot, 9) + rohr([(50, -3), (50, 28), (303, 28), (303, -3)], blau, 9)
    s += recht(0, -72, 100, 69, '#f4f1ea') + pfad('M-6 -72 L50 -98 L106 -72 Z', TINTE, 1.6, '#c98b6b') + recht(16, -124, 12, 40, STEIN) + recht(24, -46, 66, 43, '#c9543f', TINTE, 4) + text(57, -20, 'Kessel', farbe='#fff', gr=13)
    for x in (178, 236, 294):
        s += (rohr([(x - 7, -3), (x - 7, 12)], rot, 7) + rohr([(x + 9, -3), (x + 9, 26)], blau, 7) if x < 290 else '') + recht(x - 20, -42, 40, 39, '#f4f1ea') + pfad(f'M{x - 25} -42 L{x} -62 L{x + 25} -42 Z', TINTE, 1.6, '#c98b6b') + recht(x - 6, -32, 12, 12, '#cfd8e2', GRAU, 1, 1.1)
    s += text(236, -72, 'Häuser', gr=13) + text(200, 50, 'Leitungen im Boden', gr=13) + text(66, -106, 'Heizzentrale', 'start', gr=13)
    return svg(s, -24, -134, 334, 58, 'Eine Heizzentrale mit Kessel versorgt drei Häuser über zwei Leitungen im Boden mit Wärme.')


# ── Ausgangsfiguren zu E ──────────────────────────────────────────────────────────────────────────
def nummer(x, y, n):
    return kreis(x, y, 10, '#fff', TINTE, 1.4) + text(x, y + 4.8, str(n), mehr=' font-weight="600"')


def f_kollektor():
    s = f'<path d="M-24 0 H96 V74 H262 V0 H292 V88 H-24 Z" fill="#e3dccd"/>' + zug([(-24, 0), (96, 0)], GRAU, 2.4) + zug([(262, 0), (292, 0)], GRAU, 2.4)
    s += recht(90, -86, 8, 160, STEIN) + recht(260, -86, 8, 160, STEIN) + recht(90, 70, 178, 8, STEIN) + recht(98, -3, 162, 6, STEIN)
    s += zug([(76, -80), (179, -152), (282, -80)], '#a8553a', 7)
    # Leitungen vom Kollektor durch das Dach und den Boden in den Speicher
    s += rohr([(150, -145), (150, 28), (190, 28)], '#e08a5b', 8) + rohr([(110, -118), (110, 58), (190, 58)], '#a9c8da', 8)
    # Kollektor liegt mit zwei Haltern auf dem Dach
    s += zug([(104, -108), (100, -115)], TINTE, 3) + zug([(152, -141.5), (148, -148.5)], TINTE, 3) + zug([(92, -109), (158, -155)], TINTE, 9) + zug([(92, -109), (158, -155)], '#35597a', 5.5)
    s += recht(188, 12, 60, 58, NASS) + text(218, 46, 'Speicher', gr=12) + kreis(110, 30, 9, '#fff', TINTE, 1.8) + f'<polygon points="104.5,34 115.5,34 110,22.5" fill="{TINTE}"/>'
    s += kreis(-2, -178, 14, '#f2c94c', '#d99a1c') + ''.join(linie(x, y, x + 58, y + 20, '#e0a92e', 2) + spitze(x + 62, y + 21.4, math.atan2(20, 58), 9, '#e0a92e') for x, y in ((40, -164), (28, -142)))
    # Lupe: Blech mit aufgelötetem Rohr
    s += linie(46, -82, 101, -114, GRAU, 1.2) + kreis(20, -52, 40, '#fff', TINTE, 1.8) + linie(-17, -66, 57, -66, '#35597a', 6) + kreis(20, -48, 16, '#c77b4a', TINTE, 1.4) + kreis(20, -48, 11, '#e9b79a', '#7d4524', 1)
    s += nummer(82, -166, 1) + nummer(67, -26, 2) + nummer(168, -40, 3) + text(214, -50, 'Haus', gr=13) + zeiger(153, -151.5, 176, -174, 'Kollektor') + text(124, 48, 'Pumpe', 'start', gr=12)
    return svg(s, -28, -198, 296, 90, 'Haus im Schnitt mit einem Sonnenkollektor auf dem Dach. 1 bezeichnet den Weg von der Sonne zum Kollektor, 2 in der Vergrösserung den Weg vom dunklen Blech in das aufgelötete Rohr, 3 die Leitung vom Dach zum Speicher im Keller. In der zweiten Leitung sitzt eine Pumpe.')


def f_dach():
    s = f'<polygon points="0,0 150,-104 300,0 270,0 150,-83 30,0" fill="#e8cf8e" stroke="{TINTE}" stroke-width="1.5" stroke-linejoin="round"/>' + pfad('M-14 2 L150 -112 L314 2', '#a8553a', 7) + pfad('M31 0 L150 -82 L269 0', '#aab4bf', 3)
    s += recht(20, 0, 260, 12, HOLZ) + recht(28, 12, 12, 44, '#e9e2d2') + recht(260, 12, 12, 44, '#e9e2d2') + text(150, 40, 'warmer Wohnraum', gr=13) + text(150, -26, 'Dachzimmer', gr=13)
    s += zeiger(82, -46, 40, -86, 'Dämmung', 'end') + zeiger(210, -40.6, 262, -90, 'Folie') + zeiger(268, -33, 292, -62, 'Ziegel') + recht(20, 56, 260, 7, HOLZ)
    return svg(s, -34, -122, 342, 66, 'Schnitt durch ein Dach: aussen Ziegel, darunter eine dicke Dämmschicht, innen eine dünne Folie. Unter dem Dach liegt ein Zimmer.')


def f_naechte(loesung=False):
    """Klare und bedeckte Nacht; die Strahlung des Bodens ist in beiden Bildern gleich gezeichnet. loesung: dazu die Strahlung vom Himmel (3 und 4 Pfeile, etwa wie 300 und 370 W/m²)."""
    def feld(x, wolken):
        q = recht(x, -132, 150, 132, '#2f3e55', TINTE, 0) + recht(x, 0, 150, 16, '#8fa57a', TINTE, 0)
        if wolken:
            q += pfad(f'M{x + 1} -131 H{x + 149} V-100 Q{x + 138} -88 {x + 124} -97 Q{x + 108} -86 {x + 92} -96 Q{x + 74} -86 {x + 58} -96 Q{x + 42} -87 {x + 27} -97 Q{x + 12} -88 {x + 1} -99 Z', '#8f99a6', 1.4, '#c6ccd4')
        else:
            q += ''.join(kreis(x + a, b, 1.5, '#fff', '#fff', 0.4) for a, b in ((18, -118), (52, -108), (90, -121), (132, -112), (112, -99), (30, -96)))
        ort = (20, 54, 88, 122) if loesung else (20, 45, 70)
        q += ''.join(welle(x + a, -4, 0, -62, '#ef8a72', n=3) for a in ort)
        if loesung:
            q += ''.join(welle(x + a, -72, 0, 66, '#f2c94c', n=3) for a in ((37, 71, 105) if not wolken else (37, 71, 105, 139)))
        else:
            q += linie(x + 114, 0, x + 114, -22, METALL, 3) + recht(x + 101, -30, 26, 9, '#f4f1ea', TINTE, 2, 1.4) + pfad(f'M{x + 106} -30 Q{x + 114} -42 {x + 122} -30 Z', TINTE, 1.4, '#9fc0de')
        return q + text(x + 75, 36, 'bedeckt' if wolken else 'klar', gr=13)
    s = feld(0, False) + feld(166, True)
    if loesung:
        s += text(158, 60, 'rot: vom Boden, gelb: vom Himmel', gr=13)
        return svg(s, -6, -140, 322, 68, 'Zwei Nächte. Der Boden strahlt in beiden Bildern mit vier Pfeilen nach oben. Vom klaren Himmel kommen drei Pfeile zurück, vom bedeckten vier.', ' data-ohne-mass="1"')
    s += text(280, -50, 'Messgerät', 'middle', '#fff', 12) + text(114, -50, 'Messgerät', 'middle', '#fff', 12)
    return svg(s, -6, -140, 322, 44, 'Zwei Nächte. Links ist der Himmel klar, rechts liegt eine geschlossene Wolkendecke über dem Boden. In beiden Bildern gibt der Boden gleich viel Wärmestrahlung nach oben ab, und ein Messgerät ist zum Himmel gerichtet.')


def f_insel():
    s = f'<path d="M-20 0 Q-6 0 6 -3 H296 Q308 0 322 0 V14 H-20 Z" fill="#cbd8b8"/>' + recht(-20, 10, 342, 12, NASS, 'none', 0, 0) + linie(-20, 10, 322, 10, NASSRAND, 1.6)
    s += f'<polygon points="47,-3 53,-3 51.5,-104 48.5,-104" fill="#eef0f2" stroke="{TINTE}" stroke-width="1.4"/>'
    s += ''.join(f'<polygon points="50,-104 {z(50 + 12 * math.cos(w_ + 0.3))},{z(-104 + 12 * math.sin(w_ + 0.3))} {z(50 + 42 * math.cos(w_))},{z(-104 + 42 * math.sin(w_))}" fill="#fff" stroke="{TINTE}" stroke-width="1.3" stroke-linejoin="round"/>' for w_ in (-math.pi / 2, math.pi / 6, 5 * math.pi / 6)) + kreis(50, -104, 3.6, METALL)
    for x in (112, 158):
        s += zug([(x + 30, -26), (x + 34, -3)], GRAU, 3.4) + f'<polygon points="{x},-3 {x + 34},-3 {x + 50},-42 {x + 16},-42" fill="#35597a" stroke="{TINTE}" stroke-width="1.5" stroke-linejoin="round"/>' + ''.join(linie(x + 16 * k + 11.3 * j, -3 - 39 * k, x + 16 * k + 11.3 * j, -3 - 39 * k, '#fff', 1) for k in (0, 1) for j in (1, 2))
        s += ''.join(linie(x + 11.3 * j, -3, x + 16 + 11.3 * j, -42, '#b9cbe0', 1) for j in (1, 2)) + ''.join(linie(x + 16 * k, -3 - 39 * k, x + 34 + 16 * k, -3 - 39 * k, '#b9cbe0', 1) for k in (1 / 3, 2 / 3))
    s += recht(236, -48, 64, 45, '#e9e2d2') + recht(272, -94, 13, 46, STEIN) + recht(272, -84, 13, 7, '#c9543f', TINTE, 0, 1) + recht(248, -24, 14, 21, '#8a7a5c') + recht(272, -36, 18, 12, '#cfd8e2', GRAU, 1, 1.1)
    s += text(50, 40, 'Windturbine', gr=13) + text(160, 40, 'Solaranlage', gr=13) + text(268, 40, 'Gaskraftwerk', gr=13)
    return svg(s, -24, -152, 326, 48, 'Auf einer Insel stehen eine Windturbine, eine Solaranlage und ein Gaskraftwerk mit Kamin.')


# ── Ausgangsfiguren zu Anwendung und Zusatz ───────────────────────────────────────────────────────
def f_bettflasche():
    s = grund(-20, 290) + recht(0, -34, 200, 31, '#e9e2d2', TINTE, 6) + pfad('M30 -38 Q24 -62 44 -64 H136 Q146 -64 150 -58 H166 V-44 H150 Q146 -38 136 -38 Z', TINTE, 1.8, '#c9543f') + recht(166, -61, 9, 20, '#5b5349')
    s += ''.join(linie(x, -60, x, -42, '#a8402f', 1.4) for x in range(56, 132, 13)) + text(100, -14, 'Matratze', gr=13) + zeiger(110, -58, 150, -84, 'Bettflasche, 1.5 l Wasser')
    return svg(s, -24, -98, 314, 8, 'Eine gefüllte Bettflasche liegt auf einer Matratze.')


def f_teeglas():
    s = grund(-20, 270) + pfad('M32 -100 L42 -8 Q43 -3 50 -3 H92 Q99 -3 100 -8 L110 -100', TINTE, 6) + pfad('M32 -100 L42 -8 Q43 -3 50 -3 H92 Q99 -3 100 -8 L110 -100', '#dcebf3', 3.4)
    s += f'<polygon points="37,-84 105,-84 97.5,-9 95,-6 47,-6 44.5,-9" fill="#c98a3a" fill-opacity="0.85"/>' + linie(37, -84, 105, -84, '#8a5a1e', 1.6) + ''.join(pfad(f'M{x} -106 q-6 -10 0 -18 t0 -18', '#b9ae9c', 2) for x in (58, 72, 86))
    s += zeiger(84, -46, 140, -52, 'Tee 0.25 kg') + zeiger(107.6, -76, 140, -86, 'Glas 0.22 kg')
    return svg(s, -24, -150, 274, 8, 'Ein Glas mit heissem Tee.')


def f_gewaechshaus():
    glas = '#e6f1f5'
    s = recht(-14, 0, 300, 14, '#cbb58c') + f'<polygon points="0,0 0,-86 130,-138 260,-86 260,0" fill="{glas}" stroke="{TINTE}" stroke-width="2.6" stroke-linejoin="round"/>' + linie(0, -86, 260, -86, NASSRAND, 1.6) + linie(130, -138, 130, -86, NASSRAND, 1.6)
    s += recht(30, -62, 48, 62, '#4f7fa8', TINTE, 4) + ''.join(linie(30, y, 78, y, '#35597a', 1.8) for y in (-44, -20)) + recht(36, -66, 36, 5, '#35597a')
    s += recht(120, -34, 118, 7, HOLZ) + recht(126, -27, 6, 27, HOLZ) + recht(226, -27, 6, 27, HOLZ)
    for x in (140, 172, 204):
        s += f'<polygon points="{x - 8},-48 {x + 8},-48 {x + 6},-34 {x - 6},-34" fill="#c27a4e" stroke="{TINTE}" stroke-width="1.2"/>' + pfad(f'M{x} -48 V-64 M{x} -56 Q{x - 12} -58 {x - 11} -68 Q{x - 1} -66 {x} -56 M{x} -58 Q{x + 12} -60 {x + 11} -70 Q{x + 1} -68 {x} -58', '#3f7a3f', 1.6, '#7fb06c')
    s += text(54, -74, 'Fass 200 l', gr=13)
    return svg(s, -20, -148, 292, 18, 'In einem Gewächshaus steht neben einem Tisch mit Pflanzen ein Fass mit 200 Litern Wasser.')


def f_dampfreiniger():
    s = grund(-20, 320) + recht(10, -74, 120, 60, '#d9a441', TINTE, 14) + kreis(34, -14, 11, GRAU) + kreis(108, -14, 11, GRAU) + recht(24, -62, 84, 36, '#fff', TINTE, 8, 1.4) + recht(25.5, -50, 81, 23, NASS, 'none', 6, 0) + linie(25, -50, 107, -50, NASSRAND, 1.4) + recht(30, -31, 72, 5, HEISS, TINTE, 1, 1)
    s += zug([(122, -66), (160, -92), (206, -84)], '#4a4f55', 7) + zug([(206, -84), (252, -18)], '#6d7680', 6) + f'<polygon points="238,-14 270,-14 262,-26 246,-26" fill="#4a4f55" stroke="{TINTE}" stroke-width="1.2"/>' + ''.join(pfad(f'M{x} -8 q-5 -2 -10 0', '#9db8c9', 1.8) for x in (236, 230)) + ''.join(pfad(f'M{x} -8 q5 -2 10 0', '#9db8c9', 1.8) for x in (272, 280))
    s += text(72, -37, 'Wasser', gr=12) + zeiger(38, -28.5, 42, -90, 'Heizung 1500 W', 'middle') + zeiger(256, -22, 276, -48, 'Düse')
    return svg(s, -24, -128, 324, 8, 'Dampfreiniger im Schnitt: ein Wassertank mit Heizung auf Rädern, ein Schlauch und ein Rohr führen zur Düse am Boden.')


def f_dosen():
    s = grund(-20, 290) + f'<polygon points="14,-58 186,-58 178,-4 22,-4" fill="{NASS}"/>' + linie(14, -58, 186, -58, NASSRAND, 1.8)
    for x, y, w_ in ((44, -34, 0), (84, -32, 0), (124, -34, 0), (160, -40, 0), (64, -62, 0), (106, -62, 0), (144, -66, 0)):
        s += recht(x - 9, y - 16, 18, 32, '#c9543f', TINTE, 3, 1.3) + recht(x - 7, y - 19, 14, 4, METALL, TINTE, 1, 1)
    s += ''.join(f'<g transform="translate({x} {y}) rotate({w_})">' + recht(-6, -6, 12, 12, '#eaf5fb', NASSRAND, 2, 1.3) + '</g>' for x, y, w_ in ((26, -52, 12), (28, -30, -8), (64, -28, 18), (104, -28, -12), (142, -26, 8), (84, -60, 20), (124, -62, -10), (166, -64, 14), (34, -14, 25), (68, -12, -6), (106, -11, 9), (150, -13, -14), (46, -62, -18)))
    s += pfad('M4 -84 L21 -3 H179 L196 -84', '#6d7680', 4) + zeiger(148, -72, 206, -92, 'Dosen') + zeiger(150, -13, 212, -30, 'Eis')
    return svg(s, -24, -104, 294, 8, 'Eine Wanne mit Getränkedosen, Eis und Schmelzwasser.')


def f_backofen():
    s = grund(-20, 300) + recht(0, -44, 220, 41, STEIN) + ''.join(linie(0, y, 220, y, GRAU, 0.9) for y in (-30, -17)) + ''.join(linie(x, y, x, y + 13, GRAU, 0.9) for y, r in ((-44, range(28, 220, 40)), (-30, range(48, 220, 40)), (-17, range(28, 220, 40))) for x in r)
    s += recht(142, -172, 32, 60, '#c98b6b', TINTE, 0, 2) + pfad('M10 -46 Q12 -136 110 -138 Q208 -136 210 -46 Z', TINTE, 2, '#c98b6b') + recht(143, -140, 30, 30, '#c98b6b', 'none', 0, 0) + pfad('M36 -46 Q40 -110 110 -112 Q180 -110 184 -46 Z', TINTE, 1.8, '#4a3a30')
    s += recht(151, -171, 14, 79, '#4a3a30', 'none', 0, 0) + linie(151, -172, 151, -104, TINTE, 1.8) + linie(165, -172, 165, -93, TINTE, 1.8)
    s += ''.join(f'<ellipse cx="{x}" cy="-53" rx="17" ry="8" fill="#d9a45c" stroke="#8a5a1e" stroke-width="1.4"/>' + pfad(f'M{x - 7} -57 l4 5 M{x + 1} -58 l4 5', '#8a5a1e', 1) for x in (68, 110, 152))
    s += zeiger(28, -88, -2, -120, 'Ziegel', 'end') + zeiger(160, -56, 232, -78, 'Brote') + zeiger(158, -160, 192, -160, 'Kamin')
    return svg(s, -56, -180, 304, 8, 'Holzbackofen im Schnitt: ein Gewölbe aus Ziegeln auf einem gemauerten Sockel, darin drei Brote. Oben führt ein Kamin aus dem Innenraum ins Freie.')


def f_hagel():
    s = recht(-10, 0, 270, 12, '#cbd8b8', TINTE, 0) + pfad('M50 -168 Q36 -190 64 -198 Q74 -222 108 -210 Q136 -226 160 -206 Q192 -212 196 -190 Q216 -178 200 -168 Z', '#6d7885', 1.8, '#aeb7c2')
    s += ''.join(kreis(x, y, r, '#eaf5fb', NASSRAND, 1.5) for x, y, r in ((92, -146, 5), (124, -118, 9), (158, -138, 5), (80, -76, 5), (148, -62, 5), (108, -38, 5))) + pfeil(124, -104, 0, 40, GRUEN, 2.2)
    s += zeiger(130, -120, 176, -110, 'Hagelkorn −8 °C') + linie(20, -163, 20, -5, TINTE, 1.2) + spitze(20, -167, -math.pi / 2, 8, TINTE) + spitze(20, 0, math.pi / 2, 8, TINTE) + linie(12, -168, 48, -168, TINTE, 1, STRICH) + text(12, -80, 'Höhe', 'end', gr=13) + NM(214, -14)
    return svg(s, -32, -226, 290, 16, 'Aus einer Wolke fallen Hagelkörner mit minus 8 Grad zum Boden. Nicht massstäblich.')


def f_herd():
    s = grund(-20, 300) + recht(0, -24, 170, 21, FLAECHE) + recht(38, -30, 94, 7, HEISS) + gefaess(42, 128, -92, -33, -76, b=4, rand='#6d7680') + zug([(128, -80), (166, -80)], '#4a4f55', 6) + thermometer(70, -124, -46, 0.55)
    s += welle(34, -60, -40, 0) + welle(110, -98, 14, -34, n=3) + zeiger(108, -60, 184, -58, 'Wasser 1.2 l') + zeiger(70, -114, 46, -130, 'Thermometer', 'end') + zeiger(120, -26.5, 184, -32, 'Herdplatte')
    return svg(s, -48, -146, 290, 8, 'Ein Topf mit Wasser und Thermometer steht auf einer Herdplatte. Er gibt nach allen Seiten Wärme ab.')


def f_durchfluss():
    s = recht(10, -36, 290, 34, '#ead9b0', '#b89a5e', 5) + rohr([(-8, -19), (318, -19)], NASS, 16) + zug([(116, -19)] + [(124 + 8 * i, -19 + (5 if i % 2 else -5)) for i in range(10)] + [(204, -19)], ROT, 2) 
    s += zug([(116, -19), (116, -76), (126, -76)], TINTE, 1.8) + zug([(204, -19), (204, -76), (194, -76)], TINTE, 1.8) + recht(126, -98, 68, 40, FLAECHE) + text(160, -81, 'Netzgerät', gr=13) + zeichen(160, -64, 'P', '', 'middle')
    s += thermometer(62, -88, -19, 0.3) + thermometer(258, -88, -19, 0.6) + pfeil(-46, -19, 30, 0, BLAU, 2) + pfeil(324, -19, 28, 0, BLAU, 2) + text(62, -96, 'Eingang', gr=13) + text(258, -96, 'Ausgang', gr=13) + text(160, 18, 'isoliertes Rohr mit Heizdraht', gr=13)
    return svg(s, -50, -110, 356, 26, 'Eine Flüssigkeit fliesst durch ein isoliertes Rohr. Darin sitzt ein Heizdraht an einem Netzgerät mit Leistungsanzeige. Vor und nach dem Heizdraht steckt je ein Thermometer.')


def f_bleche():
    s = grund(-20, 330) + kreis(20, -132, 15, '#f2c94c', '#d99a1c')
    for x, n, f in ((40, 'Aluminium', '#d5dadf'), (140, 'Kupfer', '#c77b4a'), (240, 'Stahl', '#8f99a3')):
        s += f'<polygon points="{x},-3 {x + 60},-3 {x + 82},-54 {x + 22},-54" fill="{f}" stroke="{TINTE}" stroke-width="1.6" stroke-linejoin="round"/>' + zug([(x + 71, -28), (x + 79, -3)], GRAU, 3.4) + text(x + 34, 16, n, gr=13)
        s += ''.join(linie(x + a, -100, x + a + 14, -65, '#e0a92e', 2) + spitze(x + a + 16, -60, math.atan2(35, 14), 9, '#e0a92e') for a in (4, 32))
    return svg(s, -24, -152, 334, 24, 'Drei gleich schwere Bleche aus Aluminium, Kupfer und Stahl stehen schräg auf einer Stütze in der Sonne.')


def f_unterkuehlt():
    def flasche(x, eis):
        q = pfad(f'M{x + 8} -104 V-92 Q{x} -86 {x} -76 V-10 Q{x} -3 {x + 7} -3 H{x + 37} Q{x + 44} -3 {x + 44} -10 V-76 Q{x + 44} -86 {x + 36} -92 V-104 Z', TINTE, 2, '#f4f8fa')
        q += pfad(f'M{x + 1.5} -72 V-10 Q{x + 1.5} -4.5 {x + 7} -4.5 H{x + 37} Q{x + 42.5} -4.5 {x + 42.5} -10 V-72 Z', 'none', 0, NASS) + linie(x + 1.5, -72, x + 42.5, -72, NASSRAND, 1.6) + recht(x + 7, -112, 30, 9, '#4f7fa8', TINTE, 2)
        for a, b in ((10, -62), (24, -56), (35, -64), (14, -44), (31, -42), (22, -30), (11, -18), (34, -20)) if eis else ():
            q += ''.join(linie(x + a - 5 * math.cos(k * math.pi / 3), b - 5 * math.sin(k * math.pi / 3), x + a + 5 * math.cos(k * math.pi / 3), b + 5 * math.sin(k * math.pi / 3), '#5f8fb0', 1.2) for k in range(3))
        return q
    s = grund(-20, 270) + flasche(30, False) + flasche(170, True) + pfeil(98, -46, 48, 0, TINTE, 2) + text(122, -56, 'Stoss', gr=13) + text(52, 18, 'flüssig, −6 °C', gr=13) + text(192, 18, 'Wasser mit Eis', gr=13)
    return svg(s, -24, -122, 274, 26, 'Links eine Flasche mit flüssigem Wasser von minus 6 Grad. Nach einem Stoss sind rechts überall kleine Eiskristalle im Wasser.')


def f_becken():
    s = f'<path d="M-20 0 H20 V56 H206 V0 H320 V72 H-20 Z" fill="#e3dccd"/>' + recht(21, 8, 184, 47, NASS, 'none', 0, 0) + linie(21, 8, 205, 8, NASSRAND, 1.8) + zug([(-20, 0), (20, 0), (20, 56), (206, 56), (206, 0), (320, 0)], TINTE, 2.4)
    s += rohr([(250, -20), (226, -20), (226, 30), (205, 30)], '#f0b99a', 9) + rohr([(312, -20), (296, -20)], NASS, 9) + recht(312, -78, 8, 78, STEIN) + recht(250, -56, 46, 55, '#c9543f', TINTE, 4) + text(273, -24, 'Kessel', farbe='#fff', gr=13)
    s += ''.join(pfad(f'M{x} 2 q-6 -10 0 -18 t0 -18', '#9db8c9', 2) for x in (50, 74, 98)) + text(74, -44, 'Wasserdampf', gr=13) + text(112, 36, 'Becken 28 °C', gr=13) + text(306, -86, 'Frischwasser 10 °C', 'end', gr=13) + linie(303, -82, 303, -26, TINTE, 1)
    return svg(s, -24, -104, 324, 76, 'Schwimmbecken im Schnitt. Frischwasser von 10 Grad fliesst durch einen Kessel ins Becken mit 28 Grad. Aus dem Becken verdunstet Wasser.')


def f_eisdampf():
    s = grund(-20, 330) + recht(8, -86, 76, 83, FLAECHE, TINTE, 6) + text(46, -52, 'Dampf-', gr=13) + text(46, -36, 'kessel', gr=13) + recht(20, -24, 52, 10, HEISS)
    s += recht(166, -100, 130, 97, '#ead9b0', '#b89a5e', 7) + gefaess(182, 280, -94, -15, -21, b=2.6, rand='#6d7680')
    s += ''.join(f'<g transform="translate({x} {y}) rotate({w_})">' + recht(-9, -9, 18, 18, '#eaf5fb', NASSRAND, 3, 1.5) + '</g>' for x, y, w_ in ((197, -28, 6), (219, -27, -8), (243, -28, 14), (266, -28, -5), (206, -47, 20), (256, -48, -12)))
    s += recht(162, -112, 138, 13, '#d9c48e', '#b89a5e', 4) + rohr([(46, -86), (46, -130), (231, -130), (231, -50)], '#f4f7f9', 8)
    s += text(140, -142, 'Dampf 100 °C', gr=13) + zeiger(266, -28, 304, -40, 'Eis') + linie(150, -66, 172, -66, TINTE, 1) + kreis(172, -66, 1.8, TINTE) + text(147, -61.5, 'Isolation', 'end', gr=13)
    return svg(s, -24, -160, 340, 8, 'Aus einem Dampfkessel führt ein Rohr in ein isoliertes Gefäss mit Eisstücken.')


HILFEN = dict(wasser=wasser, koerper=koerper, inhalt=inhalt, aufheizen=aufheizen, ende=ende, richtung=richtung, mehr=mehr, groesste=groesste, hoch=hoch, c_gemessen=c_gemessen, wasser_fuer=wasser_fuer, gefaess_aus=gefaess_aus, dampf_bis=dampf_bis, liefert=liefert, GEGENSTRAHLUNG=GEGENSTRAHLUNG, zugabe=zugabe, fluessig=fluessig, stufe=stufe,
              verdunsten=verdunsten, unterkuehlt=unterkuehlt, eisgrenze=eisgrenze, eis_fuer=eis_fuer, dampf_fuer=dampf_fuer, herkunft=herkunft, system=system,
              transportweg=transportweg, topf=topf, STOFF=STOFF, EISHEIZEN=EISHEIZEN,
              CW=CW, CEIS=CEIS, CDAMPF=CDAMPF, LF=LF, LV=LV, DICHTE=DICHTE,
              KG=Q(1, (1,)), MINUTE=Q(60, (0, 0, 1)), KWH=Q(3.6e6, ENERGIE))

LAGE = ('näher bei der tieferen Temperatur', 'genau in der Mitte', 'näher bei der höheren Temperatur')
HERKUNFT = ('Sonnenlicht der letzten Jahre', 'Sonnenlicht aus der Urzeit', 'Atomkerne aus einem Erz')
SYSTEME = ('Speichersee', 'Photovoltaik', 'Wärmepumpe', 'WKK')
BLECHE = ('Aluminium', 'Kupfer', 'Stahl')
FLIESST = ('vom Bolzen zum Wasser', 'vom Wasser zum Bolzen', 'es fliesst keine')

AUFGABEN = [
 # ── A Wärme und Erwärmen ──
 dict(id='ak1', abschnitt='A', kompetenz='5.2-1', stufe='kern', titel='Aussagen über Wärme', lernen='waerme',
  auftrag='Richtig oder falsch?', teile=[
  w(r'Ein Backblech und ein Teig liegen seit gestern im selben Kühlschrank. Sie berühren sich, aber zwischen ihnen fliesst keine Wärme.', RF, 'Richtig',
    r'<p>Beide haben dieselbe Temperatur angenommen. Ohne Temperaturunterschied fliesst keine Wärme, auch wenn sich Masse und Stoff unterscheiden.</p>', "urteil(richtung(5, 5, ('hin', 'her', 'keine')) == 'keine')"),
  w(r'Wer einem Körper Wärme zuführt, erhöht damit immer seine Temperatur.', RF, 'Falsch',
    r'<p>Während ein Stoff schmilzt oder siedet, bleibt seine Temperatur gleich, obwohl er Wärme aufnimmt. Die Energie ändert dann den Aggregatzustand.</p>', "urteil(ende(wasser(1*kg, 0, 'eis'), dazu=1000) > ende(wasser(1*kg, 0, 'eis')))"),
  w(r'Ein heisser Stein liegt auf einer kalten Steinplatte. Dabei wandern schnelle Teilchen aus dem Stein in die Platte hinüber.', RF, 'Falsch',
    r'<p>Die Teilchen bleiben in ihrem Körper. An der Berührungsfläche stossen die schnelleren Teilchen des Steins die langsameren der Platte an und geben ihnen Bewegungsenergie weiter. Wärme ist diese übertragene Energie und kein Stoff.</p>',
    "urteil(transportweg(beruehrung=True, stoff_wandert=False) == 'Konvektion')"),
 ]),

 dict(id='ak2', abschnitt='A', kompetenz='5.2-1', stufe='kern', titel='Bolzen im Wassertank', lernen='waerme', figur=f_bolzen(),
  auftrag=r'Ein Stahlbolzen (\(0.10\;\text{kg}\), \(80\;°\text{C}\)) fällt in einen Tank mit \(200\;\text{kg}\) Wasser von \(35\;°\text{C}\). Stahl hat die spezifische Wärmekapazität \(470\;\text{J/(kg·K)}\).', teile=[
  w(r'In welche Richtung fliesst Wärme?', FLIESST, 'vom Bolzen zum Wasser',
    r'<p>Wärme fliesst von selbst vom Körper mit der höheren zum Körper mit der tieferen Temperatur. Wie viel Energie in den beiden Körpern steckt, spielt dafür keine Rolle.</p>',
    "richtung(80, 35, ('vom Bolzen zum Wasser', 'vom Wasser zum Bolzen', 'es fliesst keine'))"),
  w(r'Wessen Temperatur ändert sich stärker?', ('die des Bolzens', 'die des Wassers', 'beide gleich stark'), 'die des Bolzens',
    r'<p>Beide tauschen gleich viel Wärme aus, aber die Masse und die Wärmekapazität des Wassers sind viel grösser. Der Bolzen kühlt fast auf \(35\;°\text{C}\) ab, die Erwärmung des Tanks ist kaum messbar.</p>',
    "mehr(80 - (ende(koerper(0.10*kg, 470*J/(kg*K), 80), wasser(200*kg, 35)).v - 273.15), ende(koerper(0.10*kg, 470*J/(kg*K), 80), wasser(200*kg, 35)).v - 273.15 - 35, ('die des Bolzens', 'die des Wassers', 'beide gleich stark'))"),
  w(r'Statt sie zusammenzubringen, lässt man den Bolzen und den Tank einzeln auf \(20\;°\text{C}\) abkühlen. Wer gibt dabei mehr Wärme ab?', ('der Bolzen', 'das Wasser', 'beide gleich viel'), 'das Wasser',
    r'<p><strong>Ansatz:</strong> \(Q = m \cdot c \cdot \Delta T\) für beide.</p>\[ Q_{\text{B}} = 0.10\;\text{kg} \cdot 470\;\text{J/(kg·K)} \cdot 60\;\text{K} \]\[ Q_{\text{B}} = 2.82\;\text{kJ} \]\[ Q_{\text{W}} = 200\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 15\;\text{K} \]\[ Q_{\text{W}} \approx 12.5\;\text{MJ} \]'
    r'<p>Das kühlere Wasser gibt mehr als viertausendmal so viel Wärme ab wie der heisse Bolzen. Eine hohe Temperatur bedeutet nicht viel Energie.</p>',
    "mehr(aufheizen(koerper(0.10*kg, 470*J/(kg*K), 20), koerper(0.10*kg, 470*J/(kg*K), 80)), aufheizen(wasser(200*kg, 20), wasser(200*kg, 35)), ('der Bolzen', 'das Wasser', 'beide gleich viel'))",
    werte=dict(Q_B='2820*J', Q_W='200*kg*4182*J/(kg*K)*15*K', Q='2820*J', m='0.10*kg', c='470*J/(kg*K)', DT='60*K')),
 ]),

 dict(id='ak3', abschnitt='A', kompetenz='5.2-2, 5.2-1', stufe='kern', titel='Drei Bleche in der Sonne', lernen='waerme', figur=f_bleche(),
  auftrag=r'Drei gleich schwere Bleche nehmen in der Sonne gleich viel Wärme auf. Sie geben noch keine Wärme an die Umgebung ab. Spezifische Wärmekapazitäten: Aluminium \(896\;\text{J/(kg·K)}\), Kupfer \(385\;\text{J/(kg·K)}\), Stahl \(470\;\text{J/(kg·K)}\).', teile=[
  w(r'Welches Blech erwärmt sich am stärksten?', BLECHE, 'Kupfer',
    r'<p><strong>Ansatz:</strong> \(Q = m \cdot c \cdot \Delta T\) nach der Temperaturänderung auflösen.</p>\[ \Delta T = \frac{Q}{m \cdot c} \]<p>Bei gleicher Wärme und gleicher Masse ist \(\Delta T\) dort am grössten, wo \(c\) am kleinsten ist, also bei Kupfer.</p>',
    "groesste([1/(896*J/(kg*K)), 1/(385*J/(kg*K)), 1/(470*J/(kg*K))], ('Aluminium', 'Kupfer', 'Stahl'))", werte=dict(Q='(18*kJ)', m='(1.2*kg)', c='(385*J/(kg*K))', DT='18*kJ/(1.2*kg*385*J/(kg*K))')),
  t(r'Das Kupferblech wiegt \(1.2\;\text{kg}\) und nimmt \(18\;\text{kJ}\) auf. Um wie viel steigt seine Temperatur?', r'\(\Delta T \approx 39.0\;\text{K}\)',
    r'<p><strong>Ansatz:</strong> \(Q = m \cdot c \cdot \Delta T\) nach \(\Delta T\) auflösen. Die Wärme in Joule einsetzen: \(18\;\text{kJ} = 18\,000\;\text{J}\).</p>\[ \Delta T = \frac{Q}{m \cdot c} \]\[ \Delta T = \frac{18\,000\;\text{J}}{1.2\;\text{kg} \cdot 385\;\text{J/(kg·K)}} \]\[ \Delta T \approx 39.0\;\text{K} \]',
    'ende(koerper(1.2*kg, 385*J/(kg*K), 0), dazu=18*kJ) - grad_c(0)', werte=dict(Q='18*kJ', m='1.2*kg', c='385*J/(kg*K)', DT='18*kJ/(1.2*kg*385*J/(kg*K))')),
  w(r'Ein anderes Kupferblech ist gleich gross, aber doppelt so dick. Es nimmt ebenfalls \(18\;\text{kJ}\) auf. Wie gross ist seine Temperaturänderung im Vergleich zu b)?', ('doppelt so gross', 'gleich gross', 'halb so gross'), 'halb so gross',
    r'<p>Das doppelt so dicke Blech hat die doppelte Masse. In \(\Delta T = \frac{Q}{m \cdot c}\) steht die Masse im Nenner: Doppelte Masse gibt halbe Temperaturänderung.</p>',
    "faktor(((18*kJ)/(2*1.2*kg*385*J/(kg*K)))/((18*kJ)/(1.2*kg*385*J/(kg*K))))", werte=dict(Q='(18*kJ)', m='(2.4*kg)', c='(385*J/(kg*K))', DT='18*kJ/(2.4*kg*385*J/(kg*K))')),
 ]),

 dict(id='ak4', abschnitt='A', kompetenz='5.2-2', stufe='kern', titel='Betonboden als Speicher', lernen='waerme', figur=f_betonboden(),
  auftrag=r'In einem Solarhaus scheint die Sonne auf einen Betonboden mit der Masse \(8.0\;\text{t}\). Er erwärmt sich am Nachmittag von \(19\;°\text{C}\) auf \(26\;°\text{C}\). Beton hat die spezifische Wärmekapazität \(880\;\text{J/(kg·K)}\).',
  werte=dict(m='8000*kg', c='880*J/(kg*K)', DT='(7*K)', Q='8000*kg*880*J/(kg*K)*7*K', c_W='4182*J/(kg*K)'), teile=[
  t(r'Wie viel Wärme speichert der Boden dabei?', r'\(Q \approx 49.3\;\text{MJ}\)',
    r'<p><strong>Ansatz:</strong> \(Q = m \cdot c \cdot \Delta T\) mit der Masse in Kilogramm: \(8.0\;\text{t} = 8000\;\text{kg}\).</p>\[ \Delta T = 26\;°\text{C} - 19\;°\text{C} = 7\;\text{K} \]\[ Q = 8000\;\text{kg} \cdot 880\;\text{J/(kg·K)} \cdot 7\;\text{K} \]\[ Q = 49\,280\,000\;\text{J} \approx 49.3\;\text{MJ} \]'
    r'<p>Das sind fast \(14\;\text{kWh}\), obwohl der Boden nur wenig wärmer wird. Es liegt an der grossen Masse.</p>',
    'aufheizen(koerper(8.0*t, 880*J/(kg*K), 19), koerper(8.0*t, 880*J/(kg*K), 26))'),
  t(r'Welche Masse Wasser würde bei derselben Erwärmung gleich viel Wärme speichern?', r'\(m_{\text{W}} \approx 1.68\;\text{t}\)',
    r'<p><strong>Ansatz:</strong> dieselbe Wärme, dieselbe Temperaturänderung, anderer Stoff.</p>\[ m_{\text{W}} \cdot c_{\text{W}} \cdot \Delta T = m \cdot c \cdot \Delta T \]\[ m_{\text{W}} = \frac{m \cdot c}{c_{\text{W}}} \]\[ m_{\text{W}} = \frac{8000\;\text{kg} \cdot 880\;\text{J/(kg·K)}}{4182\;\text{J/(kg·K)}} \]\[ m_{\text{W}} \approx 1683\;\text{kg} \approx 1.68\;\text{t} \]'
    r'<p>Wasser speichert pro Kilogramm fast fünfmal so viel Wärme wie Beton.</p>',
    'aufheizen(koerper(8.0*t, 880*J/(kg*K), 19), koerper(8.0*t, 880*J/(kg*K), 26))/(aufheizen(wasser(KG, 19), wasser(KG, 26))/KG)', werte=dict(m_W='8000*kg*880/4182')),
 ]),

 dict(id='ak5', abschnitt='A', kompetenz='5.2-2', stufe='kern', titel='Welches Metall ist es?', lernen='waerme', figur=f_metallblock(),
  auftrag=r'In einem gut isolierten Metallblock (\(1.50\;\text{kg}\)) steckt ein Heizstab mit der Leistung \(200\;\text{W}\). Nach \(3.0\;\text{min}\) ist die Temperatur des Blocks von \(21.0\;°\text{C}\) auf \(47.7\;°\text{C}\) gestiegen. Verluste und die Wärme im Heizstab sind vernachlässigbar.',
  werte=dict(m='1.50*kg', P='200*W', t='(180*s)', Q='(36000*J)', DT='(26.7*K)', c='36000*J/(1.50*kg*26.7*K)'), teile=[
  t(r'Berechne die spezifische Wärmekapazität des Metalls.', r'\(c \approx 899\;\text{J/(kg·K)}\)',
    r'<p><strong>Ansatz:</strong> Die elektrische Energie \(P \cdot t\) wird vollständig zu Wärme im Block. Die Zeit in Sekunden: \(3.0\;\text{min} = 180\;\text{s}\).</p>\[ Q = P \cdot t \]\[ Q = 200\;\text{W} \cdot 180\;\text{s} = 36\,000\;\text{J} \]\[ \Delta T = 47.7\;°\text{C} - 21.0\;°\text{C} = 26.7\;\text{K} \]'
    r'<p>\(Q = m \cdot c \cdot \Delta T\) nach \(c\) auflösen:</p>\[ c = \frac{Q}{m \cdot \Delta T} \]\[ c = \frac{36\,000\;\text{J}}{1.50\;\text{kg} \cdot 26.7\;\text{K}} \]\[ c \approx 899\;\text{J/(kg·K)} \]',
    '200*W*3.0*minute/(1.50*kg)/(grad_c(47.7) - grad_c(21.0))'),
  w(r'Zu welchem Metall passt der Wert? Kupfer \(385\;\text{J/(kg·K)}\), Chromnickelstahl \(500\;\text{J/(kg·K)}\), Aluminium \(896\;\text{J/(kg·K)}\)', ('Kupfer', 'Chromnickelstahl', 'Aluminium'), 'Aluminium',
    r'<p>Der gemessene Wert \(899\;\text{J/(kg·K)}\) weicht nur um \(0.3\;\%\) vom Tabellenwert für Aluminium ab. Die beiden anderen Werte sind etwa halb so gross.</p>',
    "groesste([-abs((200*W*180*s/(1.50*kg*26.7*K)).v - x) for x in (385, 500, 896)], ('Kupfer', 'Chromnickelstahl', 'Aluminium'))"),
 ]),

 dict(id='ak6', abschnitt='A', kompetenz='5.2-2, 5.2-4', stufe='kern', titel='Whirlpool aufheizen', lernen='kocher', figur=f_whirlpool(),
  auftrag=r'Ein Whirlpool mit \(900\;\text{l}\) Wasser wird von \(14\;°\text{C}\) auf \(38\;°\text{C}\) geheizt. Die elektrische Heizung nimmt \(3.0\;\text{kW}\) auf. Vom Strom kommen \(92\;\%\) als Wärme im Wasser an.',
  werte=dict(m='(900*kg)', c_W='4182*J/(kg*K)', DT='(24*K)', Q='900*kg*4182*J/(kg*K)*24*K', P='3.0*kW', eta='0.92'), teile=[
  t(r'Wie viel Wärme braucht das Wasser? Gib das Ergebnis in Megajoule und in Kilowattstunden an.', r'\(Q \approx 90.3\;\text{MJ}\), das sind \(25.1\;\text{kWh}\)',
    r'<p><strong>Ansatz:</strong> \(Q = m \cdot c_{\text{W}} \cdot \Delta T\). \(900\;\text{l}\) Wasser haben die Masse \(900\;\text{kg}\).</p>\[ \Delta T = 38\;°\text{C} - 14\;°\text{C} = 24\;\text{K} \]\[ Q = 900\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 24\;\text{K} \]\[ Q = 90\,331\,200\;\text{J} \approx 90.3\;\text{MJ} \]'
    r'<p>Umrechnen mit \(1\;\text{kWh} = 3.6\;\text{MJ}\):</p>\[ Q = \frac{90.33}{3.6}\;\text{kWh} \approx 25.1\;\text{kWh} \]',
    '(aufheizen(wasser(900*liter*DICHTE, 14), wasser(900*liter*DICHTE, 38)), aufheizen(wasser(900*liter*DICHTE, 14), wasser(900*liter*DICHTE, 38)))'),
  t(r'Wie lange dauert das Aufheizen?', r'\(t \approx 9.09\;\text{h}\)',
    r'<p><strong>Ansatz:</strong> Nur der Anteil \(\eta\) der elektrischen Energie \(P \cdot t\) erwärmt das Wasser.</p>\[ \eta \cdot P \cdot t = Q \]\[ t = \frac{Q}{\eta \cdot P} \]\[ t = \frac{90.33 \cdot 10^6\;\text{J}}{0.92 \cdot 3000\;\text{W}} \]\[ t \approx 32\,729\;\text{s} \approx 9.09\;\text{h} \]',
    'aufheizen(wasser(900*liter*DICHTE, 14), wasser(900*liter*DICHTE, 38))/(3.0*kW - 0.08*(3.0*kW))', werte=dict(t='900*kg*4182*J/(kg*K)*24*K/(0.92*3.0*kW)')),
  t(r'Was kostet das Aufheizen bei einem Strompreis von \(0.28\;\text{CHF}\) pro Kilowattstunde?', r'rund \(7.64\;\text{CHF}\)',
    r'<p><strong>Ansatz:</strong> Bezahlt wird die elektrische Energie, nicht die Wärme im Wasser.</p>\[ E_{\text{el}} = \frac{Q}{\eta} \]\[ E_{\text{el}} = \frac{25.09\;\text{kWh}}{0.92} \approx 27.27\;\text{kWh} \]\[ 27.27 \cdot 0.28\;\text{CHF} \approx 7.64\;\text{CHF} \]',
    'aufheizen(wasser(900*liter*DICHTE, 14), wasser(900*liter*DICHTE, 38))/0.92/KWH*0.28', werte=dict(E_el='900*kg*4182*J/(kg*K)*24*K/0.92')),
 ]),

 dict(id='av1', abschnitt='A', kompetenz='5.2-2, 5.2-4', stufe='vertiefung', titel='Dusche mit Rückgewinnung', figur=f_dusche(),
  auftrag=r'Eine Dusche braucht \(9.0\;\text{l}\) Wasser pro Minute. Der Durchlauferhitzer erwärmt es auf \(38\;°\text{C}\). Das Kaltwasser kommt mit \(10\;°\text{C}\) ins Haus. Verluste sind vernachlässigbar.',
  werte=dict(m='(9.0*kg)', t='(60*s)', c_W='4182*J/(kg*K)', DT='(28*K)'), teile=[
  t(r'Welche Heizleistung braucht der Durchlauferhitzer ohne Wärmetauscher?', r'\(P \approx 17.6\;\text{kW}\)',
    r'<p><strong>Ansatz:</strong> Betrachte eine Minute. In \(t = 60\;\text{s}\) fliessen \(9.0\;\text{kg}\) Wasser durch das Gerät und werden um \(28\;\text{K}\) wärmer.</p>\[ P = \frac{Q}{t} = \frac{m \cdot c_{\text{W}} \cdot \Delta T}{t} \]\[ P = \frac{9.0\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 28\;\text{K}}{60\;\text{s}} \]\[ P \approx 17\,564\;\text{W} \approx 17.6\;\text{kW} \]',
    'aufheizen(wasser(9.0*liter*DICHTE, 10), wasser(9.0*liter*DICHTE, 38))/MINUTE', werte=dict(P='9.0*kg*4182*J/(kg*K)*28*K/(60*s)', Q='9.0*kg*4182*J/(kg*K)*28*K')),
  t(r'Im Winter kommt das Kaltwasser mit \(6\;°\text{C}\) ins Haus. Einen Wärmetauscher gibt es noch nicht, und die Heizleistung aus a) ist das Maximum. Wie viele Liter pro Minute können noch mit \(38\;°\text{C}\) fliessen?', r'\(7.88\;\text{l}\) pro Minute',
    r'<p><strong>Ansatz:</strong> Die Wärme pro Minute bleibt gleich, die Temperaturänderung wird grösser.</p>\[ m_2 \cdot c_{\text{W}} \cdot \Delta T_2 = m \cdot c_{\text{W}} \cdot \Delta T \]\[ m_2 = m \cdot \frac{\Delta T}{\Delta T_2} \]\[ m_2 = 9.0\;\text{kg} \cdot \frac{28\;\text{K}}{32\;\text{K}} \approx 7.88\;\text{kg} \]'
    r'<p>\(7.88\;\text{kg}\) Wasser sind \(7.88\;\text{l}\).</p>', '9.0*liter*(aufheizen(wasser(KG, 10), wasser(KG, 38))/aufheizen(wasser(KG, 6), wasser(KG, 38)))', werte=dict(m_2='9.0*kg*28/32', DT_2='32*K')),
  t(r'Ein Wärmetauscher nutzt das warme Abwasser. Er erwärmt das Kaltwasser von \(10\;°\text{C}\) auf \(21\;°\text{C}\), bevor es in den Durchlauferhitzer fliesst. Wie viel Prozent der Leistung aus a) spart das?', r'\(39.3\;\%\)',
    r'<p><strong>Ansatz:</strong> Die Leistung ist proportional zur Temperaturänderung im Durchlauferhitzer. Menge und Stoff bleiben gleich.</p>\[ \frac{\Delta T_{\text{gespart}}}{\Delta T} = \frac{11\;\text{K}}{28\;\text{K}} \approx 39.3\;\% \]'
    r'<p>In Watt sind das rund \(6.90\;\text{kW}\). Der Durchlauferhitzer muss nur noch von \(21\;°\text{C}\) auf \(38\;°\text{C}\) heizen.</p>',
    '1 - aufheizen(wasser(9.0*liter*DICHTE, 21), wasser(9.0*liter*DICHTE, 38))/aufheizen(wasser(9.0*liter*DICHTE, 10), wasser(9.0*liter*DICHTE, 38))', werte=dict(DT_gespart='11*K')),
 ]),

 # ── B Mischen und Ausgleich ──
 dict(id='bk1', abschnitt='B', kompetenz='5.2-2', stufe='kern', titel='Wo liegt die Mischtemperatur?', lernen='misch',
  auftrag=r'Zwei Körper werden zusammengebracht und gleichen ihre Temperaturen aus. Gefäss und Verluste sind vernachlässigbar. Wo liegt die gemeinsame Endtemperatur? Schätze ohne lange Rechnung.', teile=[
  w(r'\(3.0\;\text{kg}\) Wasser von \(10\;°\text{C}\) und \(1.0\;\text{kg}\) Wasser von \(70\;°\text{C}\)', LAGE, 'näher bei der tieferen Temperatur',
    r'<p>In der Mitte läge \(40\;°\text{C}\). Die kalte Portion hat mehr Masse, darum liegt die Mischtemperatur näher bei \(10\;°\text{C}\).</p><p>Genau gerechnet: Die kalte Portion ist dreimal so schwer, also ändert sich ihre Temperatur dreimal weniger, um \(15\;\text{K}\) statt \(45\;\text{K}\).</p>\[ \vartheta_{\text{m}} = 25\;°\text{C} \]',
    "mehr(ende(wasser(3.0*kg, 10), wasser(1.0*kg, 70)), grad_c(40), ('näher bei der höheren Temperatur', 'näher bei der tieferen Temperatur', 'genau in der Mitte'))", werte=dict(vartheta_m='ende(wasser(3.0*kg, 10), wasser(1.0*kg, 70))')),
  w(r'\(0.50\;\text{kg}\) Wasser von \(15\;°\text{C}\) und \(0.50\;\text{kg}\) Wasser von \(65\;°\text{C}\)', LAGE, 'genau in der Mitte',
    r'<p>Gleiche Masse und gleicher Stoff: Die Temperatur der einen Portion sinkt so stark, wie die der anderen steigt. Darum liegt die Mischtemperatur genau in der Mitte.</p>',
    "mehr(ende(wasser(0.50*kg, 15), wasser(0.50*kg, 65)), grad_c(40), ('näher bei der höheren Temperatur', 'näher bei der tieferen Temperatur', 'genau in der Mitte'))"),
  w(r'\(0.80\;\text{kg}\) Wasser von \(20\;°\text{C}\) und ein Kupferstück von \(0.80\;\text{kg}\) und \(60\;°\text{C}\). Kupfer hat \(c = 385\;\text{J/(kg·K)}\).', LAGE, 'näher bei der tieferen Temperatur',
    r'<p>Die Massen sind gleich, aber Kupfer hat eine rund elfmal kleinere spezifische Wärmekapazität. Es kühlt stark ab, während das Wasser nur wenig wärmer wird. Die gemeinsame Temperatur beträgt rund \(23\;°\text{C}\).</p>',
    "mehr(ende(wasser(0.80*kg, 20), koerper(0.80*kg, 385*J/(kg*K), 60)), grad_c(40), ('näher bei der höheren Temperatur', 'näher bei der tieferen Temperatur', 'genau in der Mitte'))", werte=dict(c='385*J/(kg*K)')),
 ]),

 dict(id='bk2', abschnitt='B', kompetenz='5.2-2', stufe='kern', titel='Aluminiumteile im Ölbad', lernen='eisen', figur=f_oelbad(),
  auftrag=r'Aluminiumteile (zusammen \(1.5\;\text{kg}\)) kommen mit \(160\;°\text{C}\) aus einem Ofen und kühlen in einer Stahlwanne (\(2.5\;\text{kg}\)) mit \(6.0\;\text{kg}\) Öl ab. Öl und Wanne haben vorher \(22\;°\text{C}\). '
          r'Spezifische Wärmekapazitäten: Aluminium \(896\;\text{J/(kg·K)}\), Öl \(2000\;\text{J/(kg·K)}\), Stahl \(470\;\text{J/(kg·K)}\). Verluste an die Umgebung sind vernachlässigbar, die Wanne wird mitgerechnet.', teile=[
  t(r'Berechne die gemeinsame Endtemperatur.', r'\(\vartheta_{\text{m}} \approx 34.8\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Wärmebilanz \(Q_{\text{ab}} = Q_{\text{auf}}\). Rechne zuerst für jeden Körper \(m \cdot c\) aus, das ist die Wärme pro Kelvin.</p>\[ 1.5\;\text{kg} \cdot 896\;\text{J/(kg·K)} = 1344\;\text{J/K} \]\[ 6.0\;\text{kg} \cdot 2000\;\text{J/(kg·K)} = 12\,000\;\text{J/K} \]\[ 2.5\;\text{kg} \cdot 470\;\text{J/(kg·K)} = 1175\;\text{J/K} \]'
    r'<p>Öl und Wanne nehmen zusammen \(13\,175\;\text{J}\) pro Kelvin auf. In die Bilanz eingesetzt:</p>\[ Q_{\text{ab}} = 1344\;\text{J/K} \cdot (160\;°\text{C} - \vartheta_{\text{m}}) \]\[ Q_{\text{auf}} = 13\,175\;\text{J/K} \cdot (\vartheta_{\text{m}} - 22\;°\text{C}) \]<p>Beide sind gleich gross. Gleichsetzen und nach \(\vartheta_{\text{m}}\) auflösen:</p>'
    r'\[ \vartheta_{\text{m}} = \frac{1344 \cdot 160\;°\text{C} + 13\,175 \cdot 22\;°\text{C}}{1344 + 13\,175} \]\[ \vartheta_{\text{m}} \approx 34.8\;°\text{C} \]<p>Kontrolle: Der Wert liegt zwischen \(22\;°\text{C}\) und \(160\;°\text{C}\), näher beim Ölbad.</p>',
    'ende(koerper(1.5*kg, 896*J/(kg*K), 160), koerper(6.0*kg, 2000*J/(kg*K), 22), koerper(2.5*kg, 470*J/(kg*K), 22))', werte=dict(m='(1.5*kg)', c='(896*J/(kg*K))', Q_ab='1344*(160 - (1344*160 + 13175*22)/14519)*J', Q_auf='13175*((1344*160 + 13175*22)/14519 - 22)*J', vartheta_m='(1344*grad_c(160) + 13175*grad_c(22))/14519')),
  w(r'Jemand vergisst die Stahlwanne in der Bilanz. Wie fällt die berechnete Endtemperatur aus?', ('zu hoch', 'gleich', 'zu tief'), 'zu hoch',
    r'<p>Ohne Wanne müsste das Öl die ganze Wärme allein aufnehmen. Die Rechnung gibt dann rund \(35.9\;°\text{C}\), also etwa ein Kelvin zu viel.</p>',
    "mehr(ende(koerper(1.5*kg, 896*J/(kg*K), 160), koerper(6.0*kg, 2000*J/(kg*K), 22)), ende(koerper(1.5*kg, 896*J/(kg*K), 160), koerper(6.0*kg, 2000*J/(kg*K), 22), koerper(2.5*kg, 470*J/(kg*K), 22)), ('zu hoch', 'zu tief', 'gleich'))"),
 ]),

 dict(id='bk3', abschnitt='B', kompetenz='5.2-2', stufe='kern', titel='Gestein aus dem Bohrkern', lernen='misch', figur=f_gestein(),
  auftrag=r'Eine Geologin untersucht ein Gestein. Ein Stück von \(0.62\;\text{kg}\) wird im Ofen auf \(120\;°\text{C}\) erwärmt und dann in \(1.10\;\text{kg}\) Wasser von \(17.0\;°\text{C}\) gelegt. Die gemeinsame Endtemperatur ist \(27.4\;°\text{C}\). '
          r'Das Gefäss ist isoliert und nimmt fast keine Wärme auf, es verdampft kein Wasser.',
  werte=dict(m_W='1.10*kg', c_W='4182*J/(kg*K)', DT_W='(10.4*K)', Q_auf='(1.10*kg*4182*J/(kg*K)*10.4*K)'), teile=[
  t(r'Wie viel Wärme hat das Wasser aufgenommen?', r'\(Q_{\text{auf}} \approx 47.8\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> \(Q_{\text{auf}} = m_{\text{W}} \cdot c_{\text{W}} \cdot \Delta T_{\text{W}}\)</p>\[ \Delta T_{\text{W}} = 27.4\;°\text{C} - 17.0\;°\text{C} = 10.4\;\text{K} \]\[ Q_{\text{auf}} = 1.10\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 10.4\;\text{K} \]\[ Q_{\text{auf}} \approx 47\,842\;\text{J} \approx 47.8\;\text{kJ} \]',
    'aufheizen(wasser(1.10*kg, 17.0), wasser(1.10*kg, 27.4))'),
  t(r'Bestimme die spezifische Wärmekapazität des Gesteins.', r'\(c_{\text{G}} \approx 833\;\text{J/(kg·K)}\)',
    r'<p><strong>Ansatz:</strong> Das Gestein hat genau diese Wärme abgegeben, \(Q_{\text{ab}} = Q_{\text{auf}}\).</p>\[ m_{\text{G}} \cdot c_{\text{G}} \cdot \Delta T_{\text{G}} = Q_{\text{auf}} \]\[ \Delta T_{\text{G}} = 120\;°\text{C} - 27.4\;°\text{C} = 92.6\;\text{K} \]\[ c_{\text{G}} = \frac{Q_{\text{auf}}}{m_{\text{G}} \cdot \Delta T_{\text{G}}} \]\[ c_{\text{G}} = \frac{47\,842\;\text{J}}{0.62\;\text{kg} \cdot 92.6\;\text{K}} \]\[ c_{\text{G}} \approx 833\;\text{J/(kg·K)} \]'
    r'<p>Achtung: Beide Temperaturänderungen zählen bis zur Endtemperatur, darum sind sie verschieden.</p>',
    'aufheizen(wasser(1.10*kg, 17.0), wasser(1.10*kg, 27.4))/(0.62*kg)/(grad_c(120) - grad_c(27.4))', werte=dict(m_G='0.62*kg', DT_G='(92.6*K)', c_G='1.10*kg*4182*J/(kg*K)*10.4*K/(0.62*kg*92.6*K)', Q_ab='(1.10*kg*4182*J/(kg*K)*10.4*K)')),
  w(r'Auf dem Weg vom Ofen ins Wasser kühlt das Gestein schon etwas ab. Die Geologin rechnet trotzdem mit \(120\;°\text{C}\). Wie wird der berechnete Wert für \(c_{\text{G}}\)?', ('zu gross', 'gleich', 'zu klein'), 'zu klein',
    r'<p>Das Gestein bringt weniger Wärme ins Wasser, die Endtemperatur ist tiefer als ohne Verlust. In die Rechnung gehen darum ein zu kleines \(Q_{\text{auf}}\) und ein zu grosses \(\Delta T_{\text{G}}\) ein. Beides macht \(c_{\text{G}}\) zu klein.</p>',
    "mehr(c_gemessen(120), c_gemessen(115), ('zu klein', 'zu gross', 'gleich'))", werte=dict(DT_G='(92.6*K)', c_G='(833*J/(kg*K))')),
 ]),

 dict(id='bk4', abschnitt='B', kompetenz='5.2-2', stufe='kern', titel='Weiches Kupfer', lernen='eisen', figur=f_kupferbad(),
  auftrag=r'Damit sich ein Kupferbogen (\(0.35\;\text{kg}\), \(c_{\text{Cu}} = 385\;\text{J/(kg·K)}\)) leicht biegen lässt, macht ihn die Spenglerin heiss und kühlt ihn dann in Wasser von \(18\;°\text{C}\) ab. Er kommt mit \(420\;°\text{C}\) ins Wasser. Damit sie ihn von Hand herausnehmen kann, soll das Wasser höchstens \(40\;°\text{C}\) warm werden. '
          r'Verluste, das Gefäss und der wenige Dampf sind vernachlässigbar.', teile=[
  t(r'Wie viele Liter Wasser braucht es mindestens?', r'\(V \approx 0.557\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> \(Q_{\text{ab}} = Q_{\text{auf}}\). Im Grenzfall haben am Schluss beide \(40\;°\text{C}\).</p>\[ Q_{\text{ab}} = m_{\text{Cu}} \cdot c_{\text{Cu}} \cdot \Delta T_{\text{Cu}} \]\[ \Delta T_{\text{Cu}} = 420\;°\text{C} - 40\;°\text{C} = 380\;\text{K} \]\[ Q_{\text{ab}} = 0.35\;\text{kg} \cdot 385\;\text{J/(kg·K)} \cdot 380\;\text{K} \]\[ Q_{\text{ab}} = 51\,205\;\text{J} \]'
    r'<p>Das Wasser wird dabei um \(22\;\text{K}\) wärmer:</p>\[ m_{\text{W}} = \frac{Q_{\text{auf}}}{c_{\text{W}} \cdot \Delta T_{\text{W}}} \]\[ m_{\text{W}} = \frac{51\,205\;\text{J}}{4182\;\text{J/(kg·K)} \cdot 22\;\text{K}} \]\[ m_{\text{W}} \approx 0.557\;\text{kg} \]<p>Das sind \(0.557\;\text{l}\). Häufiger Fehler: Das Kupfer kühlt nicht auf \(18\;°\text{C}\) ab, sondern nur bis zur gemeinsamen Endtemperatur.</p>',
    'wasser_fuer(0.35*kg, 385*J/(kg*K), 420, 18, 40)/DICHTE',
    werte=dict(m_W='51205/(4182*22)*kg', c_W='4182*J/(kg*K)', DT_W='(22*K)', Q_auf='(51205*J)', Q_ab='0.35*kg*385*J/(kg*K)*380*K', m_Cu='0.35*kg', c_Cu='385*J/(kg*K)', DT_Cu='(380*K)', V='51205/(4182*22)*liter')),
  w(r'An einem heissen Tag hat das Wasser schon am Anfang \(29\;°\text{C}\). Wie viel Wasser braucht es dann im Vergleich zu a)?', ('halb so viel', 'gleich viel', 'doppelt so viel'), 'doppelt so viel',
    r'<p>Das Kupfer gibt gleich viel Wärme ab wie vorher. Das Wasser darf aber nur noch um \(11\;\text{K}\) statt um \(22\;\text{K}\) wärmer werden. Für halb so viel Erwärmung braucht es die doppelte Masse.</p>',
    "{0.5: 'halb so viel', 1: 'gleich viel', 2: 'doppelt so viel'}[round((wasser_fuer(0.35*kg, 385*J/(kg*K), 420, 29, 40)/wasser_fuer(0.35*kg, 385*J/(kg*K), 420, 18, 40)).v, 6)]"),
 ]),

 dict(id='bk5', abschnitt='B', kompetenz='5.2-2', stufe='kern', titel='Wasser für die Orchideen', lernen='misch', figur=f_eimer(),
  auftrag=r'Orchideen sollen mit \(22\;°\text{C}\) warmem Wasser gegossen werden. Aus der Leitung kommt kaltes Wasser von \(9\;°\text{C}\) und heisses von \(60\;°\text{C}\). Im Eimer sind schon \(8.0\;\text{l}\) kaltes Wasser. Eimer und Verluste sind vernachlässigbar.',
  werte=dict(m_k='(8.0*kg)', c_W='4182*J/(kg*K)'), teile=[
  t(r'Wie viel heisses Wasser muss dazu, damit das Wasser \(22\;°\text{C}\) hat?', r'\(m_{\text{h}} \approx 2.74\;\text{kg}\), also \(2.74\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> \(Q_{\text{ab}} = Q_{\text{auf}}\). Das heisse Wasser kühlt um \(38\;\text{K}\) ab, das kalte wird um \(13\;\text{K}\) wärmer.</p>\[ m_{\text{h}} \cdot c_{\text{W}} \cdot 38\;\text{K} = m_{\text{k}} \cdot c_{\text{W}} \cdot 13\;\text{K} \]<p>\(c_{\text{W}}\) kürzt sich weg:</p>\[ m_{\text{h}} = m_{\text{k}} \cdot \frac{13\;\text{K}}{38\;\text{K}} \]\[ m_{\text{h}} = 8.0\;\text{kg} \cdot \frac{13\;\text{K}}{38\;\text{K}} \]\[ m_{\text{h}} \approx 2.74\;\text{kg} \]',
    '(zugabe(8.0*liter*DICHTE, 9, 60, 22), zugabe(8.0*liter*DICHTE, 9, 60, 22)/DICHTE)', werte=dict(m_h='8.0*kg*13/38', Q_ab='8.0*kg*4182*J/(kg*K)*13*K', Q_auf='8.0*kg*4182*J/(kg*K)*13*K')),
  t(r'An einem anderen Tag ist der Boiler abgekühlt. Jetzt braucht es \(4.0\;\text{l}\) Wasser aus dem Boiler, damit die \(8.0\;\text{l}\) kaltes Wasser im Eimer auf \(22\;°\text{C}\) kommen. Wie warm ist das Wasser aus dem Boiler?', r'\(\vartheta_{\text{h}} = 48\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> dieselbe Bilanz, gesucht ist nun die Abkühlung \(\Delta T_{\text{h}}\) des warmen Wassers. \(c_{\text{W}}\) kürzt sich wieder weg.</p>\[ 4.0\;\text{kg} \cdot \Delta T_{\text{h}} = 8.0\;\text{kg} \cdot 13\;\text{K} \]\[ \Delta T_{\text{h}} = \frac{8.0\;\text{kg} \cdot 13\;\text{K}}{4.0\;\text{kg}} = 26\;\text{K} \]<p>Um so viel war das Wasser vorher wärmer als die Mischung:</p>\[ \vartheta_{\text{h}} = 22\;°\text{C} + 26\;\text{K} = 48\;°\text{C} \]',
    'grad_c(22) + (grad_c(22) - grad_c(9))*(8.0*liter)/(4.0*liter)', werte=dict(DT_h='(26*K)', vartheta_h='grad_c(48)')),
 ]),

 dict(id='bv1', abschnitt='B', kompetenz='5.2-2', stufe='vertiefung', titel='Was das Gefäss aufnimmt', figur=f_kalorimeter(),
  auftrag=r'Im Metallgefäss eines Kalorimeters sind \(0.250\;\text{kg}\) Wasser. Ein Heizstab gibt \(5.0\;\text{min}\) lang \(60\;\text{W}\) ab. Dabei steigt die Temperatur von Wasser und Gefäss von \(21.0\;°\text{C}\) auf \(36.4\;°\text{C}\). Verluste an die Umgebung und die Wärme im Heizstab sind vernachlässigbar.',
  werte=dict(c_W='4182*J/(kg*K)', C_G='(18000/15.4 - 1045.5)*J/K'), teile=[
  t(r'Wie viel Wärme nimmt das Gefäss pro Kelvin auf? Diese Grösse heisst Wärmekapazität \(C_{\text{G}}\) des Gefässes.', r'\(C_{\text{G}} \approx 123\;\text{J/K}\)',
    r'<p><strong>Ansatz:</strong> Die Energie aus dem Heizstab erwärmt das Wasser und das Gefäss.</p>\[ P \cdot t = (m_{\text{W}} \cdot c_{\text{W}} + C_{\text{G}}) \cdot \Delta T \]\[ P \cdot t = 60\;\text{W} \cdot 300\;\text{s} = 18\,000\;\text{J} \]\[ \Delta T = 36.4\;°\text{C} - 21.0\;°\text{C} = 15.4\;\text{K} \]<p>Pro Kelvin brauchen Wasser und Gefäss zusammen:</p>\[ \frac{18\,000\;\text{J}}{15.4\;\text{K}} \approx 1168.8\;\text{J/K} \]'
    r'<p>Das Wasser allein braucht:</p>\[ 0.250\;\text{kg} \cdot 4182\;\text{J/(kg·K)} = 1045.5\;\text{J/K} \]<p>Der Rest entfällt auf das Gefäss:</p>\[ C_{\text{G}} = 1168.8\;\text{J/K} - 1045.5\;\text{J/K} \]\[ C_{\text{G}} \approx 123\;\text{J/K} \]',
    'gefaess_aus(60*W*(5.0*minute), wasser(0.250*kg, 21.0), 36.4)',
    werte=dict(P='60*W', t='(300*s)', m_W='0.250*kg', DT='(15.4*K)')),
  t(r'Das Gefäss wird geleert, der Heizstab entfernt. Jetzt sind \(0.300\;\text{kg}\) Wasser darin, Wasser und Gefäss haben \(20.0\;°\text{C}\). Ein Metallstück (\(0.150\;\text{kg}\), \(95.0\;°\text{C}\)) kommt hinein, und die Temperatur steigt auf \(23.0\;°\text{C}\). Berechne die spezifische Wärmekapazität des Metalls und berücksichtige das Gefäss.', r'\(c \approx 383\;\text{J/(kg·K)}\)',
    r'<p><strong>Ansatz:</strong> Wasser und Gefäss werden beide um \(3.0\;\text{K}\) wärmer, das Metall kühlt um \(72.0\;\text{K}\) ab.</p>\[ m \cdot c \cdot 72.0\;\text{K} = (m_{\text{W}} \cdot c_{\text{W}} + C_{\text{G}}) \cdot 3.0\;\text{K} \]\[ m_{\text{W}} \cdot c_{\text{W}} = 0.300\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \]\[ m_{\text{W}} \cdot c_{\text{W}} = 1254.6\;\text{J/K} \]\[ m_{\text{W}} \cdot c_{\text{W}} + C_{\text{G}} \approx 1377.9\;\text{J/K} \]'
    r'\[ c = \frac{1377.9\;\text{J/K} \cdot 3.0\;\text{K}}{0.150\;\text{kg} \cdot 72.0\;\text{K}} \]\[ c \approx 383\;\text{J/(kg·K)} \]<p>Ohne das Gefäss käme rund \(350\;\text{J/(kg·K)}\) heraus, rund \(9\;\%\) zu wenig. Der Wert passt zu Kupfer (\(385\;\text{J/(kg·K)}\)) und auch zu Messing (\(380\;\text{J/(kg·K)}\)).</p>',
    '(aufheizen(wasser(0.300*kg, 20.0), wasser(0.300*kg, 23.0)) + gefaess_aus(60*W*(5.0*minute), wasser(0.250*kg, 21.0), 36.4)*(grad_c(23.0) - grad_c(20.0)))/(0.150*kg)/(grad_c(95.0) - grad_c(23.0))',
    werte=dict(m='0.150*kg', m_W='0.300*kg', c='(1254.6 + 18000/15.4 - 1045.5)*J/K*3.0*K/(0.150*kg*72.0*K)')),
 ]),

 dict(id='bv2', abschnitt='B', kompetenz='5.2-2', stufe='vertiefung', titel='Zwei Dosen im heissen Bad', figur=f_zwei_wege(),
  auftrag=r'Zwei Dosen A und B enthalten je \(0.20\;\text{kg}\) Wasser von \(20\;°\text{C}\). Zum Aufwärmen steht ein Bad mit \(0.40\;\text{kg}\) Wasser von \(80\;°\text{C}\) bereit. Man wartet jedes Mal, bis die Temperaturen ausgeglichen sind. Die Wände der Dosen, das Gefäss und Verluste sind vernachlässigbar.', teile=[
  t(r'Weg 1: Beide Dosen stehen gleichzeitig im Bad. Welche Temperatur haben sie am Schluss?', r'\(\vartheta_{\text{m}} = 50\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> In beiden Dosen zusammen sind \(0.40\;\text{kg}\) Wasser, gleich viel wie im Bad. Bei gleicher Masse und gleichem Stoff liegt die Endtemperatur in der Mitte.</p>\[ \vartheta_{\text{m}} = \frac{80\;°\text{C} + 20\;°\text{C}}{2} = 50\;°\text{C} \]',
    'ende(wasser(0.40*kg, 80), wasser(0.20*kg, 20), wasser(0.20*kg, 20))', werte=dict(vartheta_m='grad_c(50)')),
  t(r'Weg 2: Zuerst steht nur Dose A im Bad. Dann wird sie herausgenommen, und Dose B kommt ins selbe Bad. Welche Temperaturen haben die Dosen A und B am Schluss?', r'\(\vartheta_{\text{A}} = 60\;°\text{C}\), \(\vartheta_{\text{B}} \approx 46.7\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> zweimal eine Wärmebilanz. \(c_{\text{W}}\) kürzt sich jedes Mal weg.</p><p>Dose A im Bad von \(80\;°\text{C}\):</p>\[ \vartheta_{\text{A}} = \frac{0.40\;\text{kg} \cdot 80\;°\text{C} + 0.20\;\text{kg} \cdot 20\;°\text{C}}{0.60\;\text{kg}} \]\[ \vartheta_{\text{A}} = 60\;°\text{C} \]'
    r'<p>Das Bad hat danach ebenfalls \(60\;°\text{C}\). Dose B:</p>\[ \vartheta_{\text{B}} = \frac{0.40\;\text{kg} \cdot 60\;°\text{C} + 0.20\;\text{kg} \cdot 20\;°\text{C}}{0.60\;\text{kg}} \]\[ \vartheta_{\text{B}} \approx 46.7\;°\text{C} \]',
    '(ende(wasser(0.40*kg, 80), wasser(0.20*kg, 20)), ende(wasser(0.40*kg, ende(wasser(0.40*kg, 80), wasser(0.20*kg, 20)).v - 273.15), wasser(0.20*kg, 20)))', werte=dict(vartheta_A='grad_c(60)', vartheta_B='(2*grad_c(60) + grad_c(20))/3', c_W='4182*J/(kg*K)')),
  t(r'Nach Weg 2 giesst man den Inhalt der beiden Dosen zusammen. Vergleiche seine Temperatur mit der des Bades am Schluss. Widerspricht das der Regel, dass Wärme vom wärmeren zum kälteren Körper fliesst?', r'Die Dosen haben zusammen \(53.3\;°\text{C}\), das Bad nur noch \(46.7\;°\text{C}\). Es ist kein Widerspruch.',
    r'<p><strong>Ansatz:</strong> gleiche Massen, also der Mittelwert.</p>\[ \vartheta = \frac{60\;°\text{C} + 46.67\;°\text{C}}{2} \approx 53.3\;°\text{C} \]<p>Das Wasser aus den Dosen ist am Schluss wärmer als das Bad, das es geheizt hat. Trotzdem war in jedem Schritt das Bad wärmer als die Dose, die gerade darin stand. '
    r'Die Reihenfolge nutzt die Wärme besser aus als Weg 1. Wärmetauscher, in denen zwei Flüssigkeiten in Gegenrichtung aneinander vorbeifliessen, arbeiten nach demselben Prinzip.</p>',
    '(ende(wasser(0.20*kg, 60), wasser(0.20*kg, 140/3)), ende(wasser(0.40*kg, 60), wasser(0.20*kg, 20)))', werte=dict(vartheta='(grad_c(60) + (2*grad_c(60) + grad_c(20))/3)/2')),
 ]),

 # ── C Schmelzen, Verdampfen und Temperaturverlauf ──
 dict(id='ck1', abschnitt='C', kompetenz='5.2-3, 5.2-2', stufe='kern', titel='Ein Stoff wird erwärmt', lernen='heizkurve', figur=f_stoff(),
  auftrag=r'Bei A liegen \(0.50\;\text{kg}\) eines Stoffs als Festkörper vor. Er wird bis F erwärmt. Das Diagramm zeigt die Temperatur gegen die zugeführte Wärme.', teile=[
  w(r'In welchen Abschnitten ist der Stoff ganz oder teilweise flüssig?', ('nur C–D', 'B–C und C–D', 'B–C, C–D und D–E', 'C–D und D–E'), 'B–C, C–D und D–E',
    r'<p>Von B bis C schmilzt der Stoff: Festes und Flüssiges sind nebeneinander da. Von C bis D ist er ganz flüssig. Von D bis E siedet er: Flüssiges und Gas sind nebeneinander da.</p>', 'fluessig(STOFF)'),
  w(r'In welchem Zustand hat der Stoff die grössere spezifische Wärmekapazität?', ('fest (A–B)', 'flüssig (C–D)', 'in beiden gleich'), 'flüssig (C–D)',
    r'<p>In beiden Abschnitten steigt die Temperatur um \(100\;\text{K}\). Fest braucht der Stoff dafür \(50\;\text{kJ}\), flüssig \(150\;\text{kJ}\). Je flacher die Linie steigt, desto grösser ist \(c\).</p>',
    "mehr(50*kJ/(100*K), 150*kJ/(100*K), ('fest (A–B)', 'flüssig (C–D)', 'in beiden gleich'))"),
  t(r'Bestimme aus dem Diagramm die spezifische Schmelzwärme \(L_{\text{f}}\) des Stoffs.', r'\(L_{\text{f}} = 200\;\text{kJ/kg}\)',
    r'<p><strong>Ansatz:</strong> Der Stoff schmilzt von B bis C. Die Wärme dafür ist die Länge des waagrechten Stücks.</p>\[ Q = 150\;\text{kJ} - 50\;\text{kJ} = 100\;\text{kJ} \]\[ Q = m \cdot L_{\text{f}} \]\[ L_{\text{f}} = \frac{Q}{m} = \frac{100\;\text{kJ}}{0.50\;\text{kg}} \]\[ L_{\text{f}} = 200\;\text{kJ/kg} \]'
    r'<p>Das obere waagrechte Stück ist doppelt so lang: Die Verdampfungswärme dieses Stoffs ist doppelt so gross wie seine Schmelzwärme.</p>', 'stufe(STOFF, 100)*(1000*J)/(0.50*kg)',
    werte=dict(Q='(100*kJ)', m='0.50*kg', L_f='100*kJ/(0.50*kg)')),
 ]),

 dict(id='ck2', abschnitt='C', kompetenz='5.2-2', stufe='kern', titel='Zinnfiguren giessen', lernen='heizkurve', figur=f_zinn(),
  auftrag=r'In einem Tiegel werden \(0.25\;\text{kg}\) Zinn von \(20\;°\text{C}\) erwärmt und vollständig geschmolzen. Zinn hat die spezifische Wärmekapazität \(230\;\text{J/(kg·K)}\), schmilzt bei \(232\;°\text{C}\) und hat die Schmelzwärme \(59\;\text{kJ/kg}\).',
  werte=dict(m='0.25*kg', c='230*J/(kg*K)', L_f='59*kJ/kg', Q_1='0.25*kg*230*J/(kg*K)*212*K', Q_2='(0.25*kg*59*kJ/kg)', Q='0.25*kg*230*J/(kg*K)*212*K + 0.25*kg*59*kJ/kg'), teile=[
  t(r'Wie viel Wärme braucht es, um das Zinn bis zum Schmelzpunkt zu erwärmen?', r'\(Q_1 \approx 12.2\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> \(Q_1 = m \cdot c \cdot \Delta T\)</p>\[ \Delta T = 232\;°\text{C} - 20\;°\text{C} = 212\;\text{K} \]\[ Q_1 = 0.25\;\text{kg} \cdot 230\;\text{J/(kg·K)} \cdot 212\;\text{K} \]\[ Q_1 = 12\,190\;\text{J} \approx 12.2\;\text{kJ} \]',
    'aufheizen(koerper(0.25*kg, 230*J/(kg*K), 20), koerper(0.25*kg, 230*J/(kg*K), 232))', werte=dict(DT='(212*K)')),
  t(r'Wie viel Wärme braucht es insgesamt, bis alles Zinn flüssig ist?', r'\(Q \approx 26.9\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> Zum Erwärmen kommt das Schmelzen bei konstanter Temperatur dazu.</p>\[ Q_2 = m \cdot L_{\text{f}} \]\[ Q_2 = 0.25\;\text{kg} \cdot 59\;\text{kJ/kg} = 14.75\;\text{kJ} \]\[ Q = Q_1 + Q_2 \]\[ Q = 12.19\;\text{kJ} + 14.75\;\text{kJ} \]\[ Q \approx 26.9\;\text{kJ} \]<p>Das Schmelzen allein braucht mehr Wärme als das Erwärmen um \(212\;\text{K}\).</p>',
    '0.25*kg*((232 - 20)*K*(230*J/(kg*K)) + 59*kJ/kg)'),
 ]),

 dict(id='ck3', abschnitt='C', kompetenz='5.2-3, 5.2-2', stufe='kern', titel='Vom Wasser zum heissen Dampf', lernen='heizkurve', figur=f_kolben(),
  auftrag=r'In einem Zylinder mit beweglichem Kolben sind am Anfang \(0.15\;\text{kg}\) Wasser von \(30\;°\text{C}\). Die Heizplatte liefert \(300\;\text{W}\), alles geht ins Wasser und später in den Dampf. Der Druck bleibt gleich, das Wasser siedet bei \(100\;°\text{C}\).',
  werte=dict(m='0.15*kg', c_W='4182*J/(kg*K)', L_v='(2256*kJ/kg)', P='300*W', t_1='(0.15*4182*70/300*s)', t_2='(0.15*2256000/300*s)', t_3='(0.15*2010*40/300*s)'), teile=[
  t(r'Nach welcher Zeit beginnt das Wasser zu sieden?', r'\(t_1 \approx 146\;\text{s} \approx 2.44\;\text{min}\)',
    r'<p><strong>Ansatz:</strong> \(Q_1 = m \cdot c_{\text{W}} \cdot \Delta T\) und \(t_1 = \frac{Q_1}{P}\)</p>\[ Q_1 = 0.15\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 70\;\text{K} \]\[ Q_1 = 43\,911\;\text{J} \]\[ t_1 = \frac{43\,911\;\text{J}}{300\;\text{W}} \]\[ t_1 \approx 146\;\text{s} \approx 2.44\;\text{min} \]',
    'aufheizen(wasser(0.15*kg, 30), wasser(0.15*kg, 100))/(300*W)', werte=dict(Q_1='0.15*kg*4182*J/(kg*K)*70*K', DT='70*K')),
  t(r'Wie lange dauert das Sieden, bis alles Wasser verdampft ist?', r'\(t_2 = 1128\;\text{s} = 18.8\;\text{min}\)',
    r'<p><strong>Ansatz:</strong> Beim Sieden bleibt die Temperatur gleich, \(Q_2 = m \cdot L_{\text{v}}\).</p>\[ Q_2 = 0.15\;\text{kg} \cdot 2256\;\text{kJ/kg} = 338.4\;\text{kJ} \]\[ t_2 = \frac{Q_2}{P} = \frac{338\,400\;\text{J}}{300\;\text{W}} \]\[ t_2 = 1128\;\text{s} = 18.8\;\text{min} \]<p>Das Verdampfen dauert fast achtmal so lange wie das Erwärmen um \(70\;\text{K}\).</p>',
    "aufheizen(wasser(0.15*kg, 100), wasser(0.15*kg, 100, 'dampf'))/(300*W)", genau=True, werte=dict(Q_2='0.15*kg*2256*kJ/kg')),
  t(r'Danach wird der Dampf weiter erwärmt, bis \(140\;°\text{C}\). Zeichne das Temperatur-Zeit-Diagramm von Anfang an. Nach welcher Zeit ist der Versuch zu Ende?', r'\(t \approx 21.9\;\text{min}\)',
    r'<p><strong>Ansatz:</strong> Für den Dampf gilt \(c_{\text{D}} = 2010\;\text{J/(kg·K)}\), die Temperatur steigt um \(40\;\text{K}\).</p>\[ Q_3 = 0.15\;\text{kg} \cdot 2010\;\text{J/(kg·K)} \cdot 40\;\text{K} \]\[ Q_3 = 12\,060\;\text{J} \]\[ t_3 = \frac{12\,060\;\text{J}}{300\;\text{W}} \approx 40\;\text{s} = 0.67\;\text{min} \]\[ t = 2.44\;\text{min} + 18.8\;\text{min} + 0.67\;\text{min} \]\[ t \approx 21.9\;\text{min} \]'
    r'<p>Das Diagramm besteht aus drei Geraden. Der Dampf erwärmt sich schneller als das Wasser, weil seine spezifische Wärmekapazität kleiner ist: Die dritte Gerade ist steiler als die erste.</p>',
    'aufheizen(wasser(0.15*kg, 30), wasser(0.15*kg, 140))/(300*W)', karo=60, werte=dict(c_D='2010*J/(kg*K)', Q_3='0.15*kg*2010*J/(kg*K)*40*K', t='(0.15*4182*70 + 338400 + 12060)/300*s'),
    figur_loesung=graph([([(0, 30), (2.4395, 100), (21.2395, 100), (21.9095, 140)], BLAU, '', (0, 0))], 24, 4, 160, 40, ZEITACHSE, GRADACHSE,
                        'Temperatur-Zeit-Diagramm: von 30 Grad in rund 2.4 Minuten auf 100 Grad, dann 18.8 Minuten waagrecht, dann steil bis 140 Grad bei 21.9 Minuten.')),
 ]),

 dict(id='ck4', abschnitt='C', kompetenz='5.2-2', stufe='kern', titel='Eisblock in der Bowle', lernen='eistee', figur=f_bowle(),
  auftrag=r'In \(1.8\;\text{kg}\) Bowle von \(22\;°\text{C}\) kommt ein Eisblock von \(0.35\;\text{kg}\) und \(-8\;°\text{C}\). Er schmilzt vollständig. Die Bowle hat dieselbe spezifische Wärmekapazität wie Wasser. Schüssel und Umgebung sind vernachlässigbar.',
  werte=dict(m_E='0.35*kg', m_B='1.8*kg', c_E='2100*J/(kg*K)', c_W='4182*J/(kg*K)', L_f='(334*kJ/kg)', Q_1='0.35*kg*2100*J/(kg*K)*8*K', Q_2='(0.35*kg*334*kJ/kg)'), teile=[
  t(r'Wie viel Wärme braucht das Eis, bis es zu Wasser von \(0\;°\text{C}\) geworden ist?', r'\(Q \approx 123\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> zwei Schritte. Zuerst wird das Eis auf \(0\;°\text{C}\) erwärmt, dann schmilzt es.</p>\[ Q_1 = m_{\text{E}} \cdot c_{\text{E}} \cdot \Delta T \]\[ Q_1 = 0.35\;\text{kg} \cdot 2100\;\text{J/(kg·K)} \cdot 8\;\text{K} \]\[ Q_1 = 5880\;\text{J} \]\[ Q_2 = m_{\text{E}} \cdot L_{\text{f}} \]\[ Q_2 = 0.35\;\text{kg} \cdot 334\;\text{kJ/kg} = 116.9\;\text{kJ} \]\[ Q = 5.88\;\text{kJ} + 116.9\;\text{kJ} \approx 123\;\text{kJ} \]',
    "aufheizen(wasser(0.35*kg, -8), wasser(0.35*kg, 0))", werte=dict(DT='8*K', Q='(122780*J)')),
  t(r'Welche Temperatur hat die Bowle am Schluss?', r'\(\vartheta_{\text{m}} \approx 4.76\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Die Bowle gibt Wärme ab. Damit wird das Eis zu Wasser von \(0\;°\text{C}\), und dieses Schmelzwasser erwärmt sich bis \(\vartheta_{\text{m}}\).</p>\[ Q_{\text{ab}} = m_{\text{B}} \cdot c_{\text{W}} \cdot (22\;°\text{C} - \vartheta_{\text{m}}) \]\[ Q_{\text{auf}} = Q + m_{\text{E}} \cdot c_{\text{W}} \cdot (\vartheta_{\text{m}} - 0\;°\text{C}) \]'
    r'<p>Würde die Bowle allein auf \(0\;°\text{C}\) abkühlen, gäbe sie so viel Wärme ab:</p>\[ 1.8\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 22\;\text{K} \approx 165.6\;\text{kJ} \]<p>Davon verbraucht das Eis \(122.78\;\text{kJ}\). Der Rest erwärmt alles zusammen, \(2.15\;\text{kg}\), von \(0\;°\text{C}\) aus:</p>\[ \Delta T_{\text{m}} = \frac{165\,607\;\text{J} - 122\,780\;\text{J}}{2.15\;\text{kg} \cdot 4182\;\text{J/(kg·K)}} \]\[ \Delta T_{\text{m}} \approx 4.76\;\text{K} \]\[ \vartheta_{\text{m}} \approx 4.76\;°\text{C} \]',
    'ende(wasser(1.8*kg, 22), wasser(0.35*kg, -8))', werte=dict(Q='(122780*J)', Q_ab='1.8*4182*(22 - (1.8*4182*22 - 122780)/(2.15*4182))*J', Q_auf='1.8*4182*(22 - (1.8*4182*22 - 122780)/(2.15*4182))*J', DT_m='(1.8*4182*22 - 122780)/(2.15*4182)*K', vartheta_m='grad_c((1.8*4182*22 - 122780)/(2.15*4182))')),
  w(r'Jemand rechnet nur mit der Wärme aus a) und vergisst, dass auch das Schmelzwasser noch wärmer wird. Wie fällt die berechnete Temperatur aus?', ('zu hoch', 'gleich', 'zu tief'), 'zu hoch',
    r'<p>In dieser Rechnung fehlt ein Teil der Wärme, die das Eis und sein Schmelzwasser aufnehmen. Die Bowle scheint darum weniger stark abzukühlen. Es kämen rund \(5.7\;°\text{C}\) heraus statt \(4.76\;°\text{C}\).</p>',
    "mehr((aufheizen(wasser(1.8*kg, 0), wasser(1.8*kg, 22)) - aufheizen(wasser(0.35*kg, -8), wasser(0.35*kg, 0)))/(1.8*kg*CW), ende(wasser(1.8*kg, 22), wasser(0.35*kg, -8)) - grad_c(0), ('zu hoch', 'zu tief', 'gleich'))"),
 ]),

 dict(id='ck5', abschnitt='C', kompetenz='5.2-2', stufe='kern', titel='Dampf für das Färbebad', lernen='heizkurve', figur=f_faerbebad(),
  auftrag=r'Eine Färberei heizt \(160\;\text{kg}\) Wasser in einem Stahlbottich (\(45\;\text{kg}\), \(c_{\text{St}} = 470\;\text{J/(kg·K)}\)) von \(15\;°\text{C}\) auf \(60\;°\text{C}\). Dazu leitet sie Wasserdampf von \(100\;°\text{C}\) direkt ins Wasser, wo er ganz kondensiert. Verluste und der Einfluss des Farbstoffs sind vernachlässigbar.',
  werte=dict(m_W='160*kg', m_St='45*kg', c_St='470*J/(kg*K)', c_W='4182*J/(kg*K)', L_v='(2256*kJ/kg)', Q_auf='(31062150*J)', Q_W='(30110400*J)', Q_St='(951750*J)', DT='(45*K)', DT_D='(40*K)', m_D='31062150/2423280*kg', Q_ab='(31062150*J)'), teile=[
  t(r'Wie viel Wärme müssen Wasser und Bottich zusammen aufnehmen?', r'\(Q_{\text{auf}} \approx 31.1\;\text{MJ}\)',
    r'<p><strong>Ansatz:</strong> Beide werden um dieselbe Temperaturdifferenz wärmer.</p>\[ Q_{\text{auf}} = (m_{\text{W}} \cdot c_{\text{W}} + m_{\text{St}} \cdot c_{\text{St}}) \cdot \Delta T \]\[ m_{\text{W}} \cdot c_{\text{W}} = 160\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \]\[ m_{\text{W}} \cdot c_{\text{W}} = 669\,120\;\text{J/K} \]\[ m_{\text{St}} \cdot c_{\text{St}} = 45\;\text{kg} \cdot 470\;\text{J/(kg·K)} \]\[ m_{\text{St}} \cdot c_{\text{St}} = 21\,150\;\text{J/K} \]\[ Q_{\text{auf}} = 690\,270\;\text{J/K} \cdot 45\;\text{K} \]\[ Q_{\text{auf}} \approx 31.1\;\text{MJ} \]',
    'aufheizen(wasser(160*kg, 15), wasser(160*kg, 60)) + aufheizen(koerper(45*kg, 470*J/(kg*K), 15), koerper(45*kg, 470*J/(kg*K), 60))'),
  t(r'Wie viel Dampf braucht es dafür?', r'\(m_{\text{D}} \approx 12.8\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Der Dampf gibt in zwei Schritten Wärme ab. Er kondensiert bei \(100\;°\text{C}\), dann kühlt das entstandene Wasser auf \(60\;°\text{C}\) ab.</p>\[ m_{\text{D}} \cdot L_{\text{v}} + m_{\text{D}} \cdot c_{\text{W}} \cdot \Delta T_{\text{D}} = Q_{\text{auf}} \]\[ m_{\text{D}} = \frac{Q_{\text{auf}}}{L_{\text{v}} + c_{\text{W}} \cdot \Delta T_{\text{D}}} \]<p>Ein Kilogramm Dampf liefert:</p>\[ c_{\text{W}} \cdot \Delta T_{\text{D}} = 4182\;\text{J/(kg·K)} \cdot 40\;\text{K} \]\[ c_{\text{W}} \cdot \Delta T_{\text{D}} \approx 167.3\;\text{kJ/kg} \]'
    r'\[ L_{\text{v}} + c_{\text{W}} \cdot \Delta T_{\text{D}} \approx 2423.3\;\text{kJ/kg} \]\[ m_{\text{D}} = \frac{31\,062\;\text{kJ}}{2423.3\;\text{kJ/kg}} \]\[ m_{\text{D}} \approx 12.8\;\text{kg} \]<p>Fast die ganze Wärme stammt aus dem Kondensieren, nur rund \(7\;\%\) aus dem Abkühlen des entstandenen Wassers.</p>',
    'dampf_bis(60, wasser(160*kg, 15), koerper(45*kg, 470*J/(kg*K), 15))'),
  w(r'Damit das Färbebad nicht verdünnt wird, strömt der Dampf jetzt durch ein Rohr, das im Wasser liegt. Er kondensiert im Rohr und fliesst als Wasser von \(100\;°\text{C}\) wieder hinaus. Wie viel Dampf braucht es im Vergleich zu b)?', ('mehr', 'gleich viel', 'weniger'), 'mehr',
    r'<p>Das Färbebad braucht gleich viel Wärme wie vorher. Das kondensierte Wasser nimmt aber die Wärme mit, die es beim Abkühlen auf \(60\;°\text{C}\) noch abgegeben hätte. Ein Kilogramm Dampf liefert also weniger, es braucht rund \(13.8\;\text{kg}\).</p>',
    "mehr((aufheizen(wasser(160*kg, 15), wasser(160*kg, 60)) + 45*kg*470*J/(kg*K)*(45*K))/LV, dampf_bis(60, wasser(160*kg, 15), koerper(45*kg, 470*J/(kg*K), 15)), ('mehr', 'weniger', 'gleich viel'))"),
 ]),

 dict(id='ck6', abschnitt='C', kompetenz='5.2-2', stufe='kern', titel='Kühles Wasser ohne Kühlschrank', lernen='heizkurve', figur=f_tuch(),
  auftrag=r'Beim Wandern wickelst du ein nasses Tuch um deine Trinkflasche mit \(1.5\;\text{l}\) Wasser und stellst sie in den Wind. Die Flasche selbst ist vernachlässigbar.', teile=[
  t(r'Aus dem Tuch verdunsten \(20\;\text{g}\) Wasser. Die Energie dafür kommt vollständig aus dem Wasser in der Flasche. Um wie viel kühlt es ab? Rechne auch für das Verdunsten mit \(L_{\text{v}} = 2256\;\text{kJ/kg}\).', r'\(\Delta T \approx 7.19\;\text{K}\)',
    r'<p><strong>Ansatz:</strong> Die Wärme, die das Wasser in der Flasche abgibt, lässt das Wasser im Tuch verdunsten. Die Massen: \(20\;\text{g} = 0.020\;\text{kg}\), \(1.5\;\text{l}\) entsprechen \(1.5\;\text{kg}\).</p>\[ m_{\text{F}} \cdot c_{\text{W}} \cdot \Delta T = m_{\text{T}} \cdot L_{\text{v}} \]\[ \Delta T = \frac{m_{\text{T}} \cdot L_{\text{v}}}{m_{\text{F}} \cdot c_{\text{W}}} \]'
    r'\[ \Delta T = \frac{0.020\;\text{kg} \cdot 2\,256\,000\;\text{J/kg}}{1.5\;\text{kg} \cdot 4182\;\text{J/(kg·K)}} \]\[ \Delta T \approx 7.19\;\text{K} \]<p>In Wirklichkeit ist es weniger, weil auch die warme Luft Energie liefert.</p>',
    'grad_c(30) - verdunsten(20*gramm, 1.5*liter*DICHTE*CW, 30)', werte=dict(m_F='1.5*kg', m_T='0.020*kg', c_W='4182*J/(kg*K)', L_v='2256*kJ/kg', DT='0.020*2256000/(1.5*4182)*K')),
  w(r'Am nächsten Tag ist es gleich warm und windig, aber die Luft ist schon fast mit Feuchtigkeit gesättigt. Wie gut kühlt das nasse Tuch dann?', ('besser', 'gleich gut', 'schlechter'), 'schlechter',
    r'<p>Aus dem Tuch verdunstet dann in derselben Zeit weniger Wasser. Damit wird der Flasche auch weniger Wärme entzogen. Nicht die Nässe kühlt, sondern das Verdunsten.</p>',
    "mehr(verdunsten(0.005*KG, 1.5*KG*CW, 30), verdunsten(0.020*KG, 1.5*KG*CW, 30), ('schlechter', 'besser', 'gleich gut'))"),
 ]),

 dict(id='cv1', abschnitt='C', kompetenz='5.2-2', stufe='vertiefung', titel='Eis in der Fischkiste', figur=f_fischkiste(),
  auftrag=r'Bevor der Fang in eine isolierte Kiste kommt, füllt die Fischerin \(2.5\;\text{kg}\) Eis von \(-6\;°\text{C}\) und \(1.6\;\text{l}\) Wasser von \(14\;°\text{C}\) ein. Kiste und Verluste sind vernachlässigbar.',
  werte=dict(m_W='(1.6*kg)', m_E='2.5*kg', c_W='4182*J/(kg*K)', c_E='2100*J/(kg*K)', L_f='(334*kJ/kg)', Q_W='1.6*kg*4182*J/(kg*K)*14*K', Q_E='2.5*kg*2100*J/(kg*K)*6*K'), teile=[
  t(r'Schmilzt alles Eis? Welche Temperatur stellt sich ein?', r'Nein, es bleibt Eis übrig: \(\vartheta_{\text{m}} = 0\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Vergleiche, was das Wasser bis \(0\;°\text{C}\) abgeben kann, mit dem, was das Eis zum Erwärmen und Schmelzen bräuchte.</p>\[ Q_{\text{W}} = 1.6\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 14\;\text{K} \]\[ Q_{\text{W}} \approx 93.7\;\text{kJ} \]\[ Q_{\text{E}} = 2.5\;\text{kg} \cdot 2100\;\text{J/(kg·K)} \cdot 6\;\text{K} \]\[ Q_{\text{E}} = 31.5\;\text{kJ} \]\[ m_{\text{E}} \cdot L_{\text{f}} = 2.5\;\text{kg} \cdot 334\;\text{kJ/kg} = 835\;\text{kJ} \]'
    r'<p>Die \(93.7\;\text{kJ}\) reichen, um das Eis auf \(0\;°\text{C}\) zu erwärmen, aber bei Weitem nicht, um alles zu schmelzen. Am Schluss sind Eis und Wasser nebeneinander da. Das geht im Gleichgewicht bei \(0\;°\text{C}\).</p>',
    "(ende(wasser(1.6*liter*DICHTE, 14), wasser(2.5*kg, -6)) if ende(wasser(1.6*liter*DICHTE, 14), wasser(2.5*kg, -6), was='eis') > 0*kg else None)", genau=True, werte=dict(vartheta_m='grad_c(0)')),
  t(r'Wie viel Eis und wie viel flüssiges Wasser sind am Schluss in der Kiste?', r'\(2.31\;\text{kg}\) Eis und \(1.79\;\text{kg}\) Wasser',
    r'<p><strong>Ansatz:</strong> Zuerst wird das Eis auf \(0\;°\text{C}\) erwärmt. Mit dem Rest der Wärme schmilzt die Masse \(m\).</p>\[ m \cdot L_{\text{f}} = Q_{\text{W}} - Q_{\text{E}} \]\[ m = \frac{93.68\;\text{kJ} - 31.5\;\text{kJ}}{334\;\text{kJ/kg}} \]\[ m \approx 0.186\;\text{kg} \]<p>Um so viel nimmt das Eis ab und das Wasser zu:</p>\[ 2.5\;\text{kg} - 0.186\;\text{kg} \approx 2.31\;\text{kg} \]\[ 1.6\;\text{kg} + 0.186\;\text{kg} \approx 1.79\;\text{kg} \]',
    "(ende(wasser(1.6*liter*DICHTE, 14), wasser(2.5*kg, -6), was='eis'), 1.6*liter*DICHTE + 2.5*kg - ende(wasser(1.6*liter*DICHTE, 14), wasser(2.5*kg, -6), was='eis'))", werte=dict(m='(1.6*4182*14 - 31500)/334000*kg')),
  t(r'Wie viel Eis von \(-6\;°\text{C}\) dürfte man höchstens nehmen, damit das Wasser in der Kiste alles schmelzen kann?', r'\(m_{\text{max}} \approx 0.270\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Im Grenzfall reicht die Wärme gerade, um das Eis zu erwärmen und ganz zu schmelzen. Die Endtemperatur ist dann \(0\;°\text{C}\).</p>\[ m_{\text{max}} \cdot (c_{\text{E}} \cdot \Delta T + L_{\text{f}}) = Q_{\text{W}} \]<p>Ein Kilogramm Eis braucht:</p>\[ 12.6\;\text{kJ/kg} + 334\;\text{kJ/kg} = 346.6\;\text{kJ/kg} \]\[ m_{\text{max}} = \frac{93.68\;\text{kJ}}{346.6\;\text{kJ/kg}} \]\[ m_{\text{max}} \approx 0.270\;\text{kg} \]',
    'eisgrenze(1.6*liter*DICHTE, 14, -6)', werte=dict(m_max='(1.6*4182*14/346600*kg)', DT='(6*K)')),
 ]),

 dict(id='cv2', abschnitt='C', kompetenz='5.2-2, 5.2-3', stufe='vertiefung', titel='Plötzlich Eis in der Flasche', figur=f_unterkuehlt(),
  auftrag=r'Sehr reines Wasser kann unter \(0\;°\text{C}\) abkühlen, ohne zu gefrieren (Unterkühlung). In einer Flasche sind \(0.50\;\text{l}\) solches Wasser von \(-6\;°\text{C}\), alles flüssig. Ein Stoss genügt, und innert Sekunden bilden sich Eiskristalle. In dieser kurzen Zeit tauscht das Wasser keine Wärme mit Flasche und Umgebung aus. '
          r'Rechne auch für das unterkühlte Wasser mit \(c_{\text{W}} = 4182\;\text{J/(kg·K)}\).', beleg='Unterkühlung und Auslösen durch Erschütterung: Wikipedia, Unterkühlung (Thermodynamik), 31.12.2026', teile=[
  w(r'Wie ändert sich die Temperatur, während sich das Eis bildet?', ('Sie steigt', 'Sie bleibt gleich', 'Sie sinkt'), 'Sie steigt',
    r'<p>Beim Erstarren wird Schmelzwärme frei. Sie bleibt im Wasser und erwärmt es, bis Eis und Wasser bei \(0\;°\text{C}\) im Gleichgewicht sind.</p>',
    "mehr(ende(unterkuehlt(KG, -6)), grad_c(-6), ('Sie steigt', 'Sie sinkt', 'Sie bleibt gleich'))"),
  t(r'Wie viel Eis bildet sich?', r'\(m_{\text{E}} \approx 37.6\;\text{g}\)',
    r'<p><strong>Ansatz:</strong> Die frei werdende Schmelzwärme erwärmt den ganzen Inhalt von \(-6\;°\text{C}\) auf \(0\;°\text{C}\).</p>\[ m_{\text{E}} \cdot L_{\text{f}} = m \cdot c_{\text{W}} \cdot \Delta T \]\[ m_{\text{E}} = \frac{m \cdot c_{\text{W}} \cdot \Delta T}{L_{\text{f}}} \]\[ m_{\text{E}} = \frac{0.50\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 6\;\text{K}}{334\,000\;\text{J/kg}} \]\[ m_{\text{E}} \approx 0.0376\;\text{kg} = 37.6\;\text{g} \]'
    r'<p>Das sind nur \(7.5\;\%\) des Wassers. Es entsteht ein Eisbrei, kein Eisblock.</p>',
    "ende(unterkuehlt(0.50*liter*DICHTE, -6), was='eis')", werte=dict(m='0.50*kg', c_W='4182*J/(kg*K)', DT='6*K', L_f='(334*kJ/kg)', m_E='0.50*4182*6/334000*kg')),
 ]),

 dict(id='cv3', abschnitt='C', kompetenz='5.2-3, 5.2-2', stufe='vertiefung', titel='Eis mit unbekannter Masse',
  figur=graph([(EISHEIZEN, BLAU, '', (0, 0))], 20, 4, 60, 20, ZEITACHSE, GRADACHSE, 'Temperatur-Zeit-Diagramm: von minus 20 Grad in gut einer Minute auf 0 Grad, danach waagrecht bis rund 11 Minuten.', ymin=-20),
  auftrag=r'Eis von \(-20\;°\text{C}\) wird in einem isolierten Gefäss mit \(200\;\text{W}\) geheizt. Alle Wärme geht ins Eis und ins Wasser. Das Diagramm zeigt den Verlauf, bis alles geschmolzen ist. Das Schmelzen selbst dauert genau \(10\;\text{min}\).',
  werte=dict(P='200*W', m='200*W*600*s/(334*kJ/kg)', L_f='(334*kJ/kg)'), teile=[
  t(r'Wie viel Eis war im Gefäss?', r'\(m \approx 0.359\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Während des waagrechten Stücks wird die ganze Wärme zum Schmelzen gebraucht. \(10\;\text{min} = 600\;\text{s}\).</p>\[ m \cdot L_{\text{f}} = P \cdot t \]\[ m = \frac{P \cdot t}{L_{\text{f}}} \]\[ m = \frac{200\;\text{W} \cdot 600\;\text{s}}{334\,000\;\text{J/kg}} \]\[ m \approx 0.359\;\text{kg} \]',
    "200*W*stufe(EISHEIZEN, 0)*MINUTE/LF", werte=dict(t='600*s')),
  t(r'Es wird mit derselben Leistung weiter geheizt. Wie lange dauert es ab dem Ende des Schmelzens, bis das Wasser \(50\;°\text{C}\) hat? Ergänze das Diagramm.', r'\(t_2 \approx 6.26\;\text{min}\)',
    r'<p><strong>Ansatz:</strong> \(P \cdot t_2 = m \cdot c_{\text{W}} \cdot \Delta T\)</p>\[ t_2 = \frac{m \cdot c_{\text{W}} \cdot \Delta T}{P} \]\[ t_2 = \frac{0.3593\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 50\;\text{K}}{200\;\text{W}} \]\[ t_2 \approx 376\;\text{s} \approx 6.26\;\text{min} \]'
    r'<p>Die Linie steigt jetzt nur etwa halb so steil wie am Anfang, weil Wasser eine rund doppelt so grosse spezifische Wärmekapazität hat wie Eis.</p>',
    'stufe(EISHEIZEN, 0)*MINUTE*(CW/LF)*(grad_c(50) - grad_c(0))', werte=dict(c_W='4182*J/(kg*K)', DT='50*K', t_2='(200*600/334000*4182*50/200*s)'),
    figur_loesung=graph([(EISWEITER, BLAU, '', (0, 0))], 20, 4, 60, 20, ZEITACHSE, GRADACHSE, 'Temperatur-Zeit-Diagramm: wie in der Aufgabe, danach steigt die Temperatur von 0 Grad bei 11.3 Minuten auf 50 Grad bei 17.5 Minuten.', ymin=-20)),
 ]),

 # ── D Heizwert und Wirkungsgrad ──
 dict(id='dk1', abschnitt='D', kompetenz='5.2-4', stufe='kern', titel='Gasflasche und Holzstapel', lernen='heizwert', figur=f_flasche_holz(),
  auftrag=r'Heizwerte: trockenes Holz \(15.0\;\text{MJ/kg}\), Propan \(46.4\;\text{MJ/kg}\), Wasserstoff \(120\;\text{MJ/kg}\).', teile=[
  w(r'Von welchem Brennstoff brauchst du am wenigsten Kilogramm, um eine bestimmte Wärme zu erzeugen?', ('Holz', 'Propan', 'Wasserstoff'), 'Wasserstoff',
    r'<p>Der Heizwert sagt, wie viel Energie in einem Kilogramm steckt. Beim grössten Heizwert genügt die kleinste Masse.</p>', "groesste([-(1/15.0), -(1/46.4), -(1/120)], ('Holz', 'Propan', 'Wasserstoff'))"),
  t(r'Wie viel Energie wird frei, wenn die \(11\;\text{kg}\) Propan einer Gasflasche verbrennen? Gib das Ergebnis in Megajoule und in Kilowattstunden an.', r'\(Q \approx 510\;\text{MJ}\), das sind \(142\;\text{kWh}\)',
    r'<p><strong>Ansatz:</strong> \(Q = m \cdot H\)</p>\[ Q = 11\;\text{kg} \cdot 46.4\;\text{MJ/kg} \]\[ Q = 510.4\;\text{MJ} \]\[ Q = \frac{510.4}{3.6}\;\text{kWh} \approx 142\;\text{kWh} \]', '(11*kg*46.4*MJ/kg, 11*46.4*KWH/3.6)',
    werte=dict(m='11*kg', H='46.4*MJ/kg', Q='11*kg*46.4*MJ/kg')),
  t(r'Wie viel trockenes Holz liefert gleich viel Energie wie die Gasflasche?', r'\(m_{\text{Holz}} \approx 34.0\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> gleiche Energie, \(Q = m_{\text{Holz}} \cdot H_{\text{Holz}}\).</p>\[ m_{\text{Holz}} = \frac{Q}{H_{\text{Holz}}} \]\[ m_{\text{Holz}} = \frac{510.4\;\text{MJ}}{15.0\;\text{MJ/kg}} \]\[ m_{\text{Holz}} \approx 34.0\;\text{kg} \]<p>Holz hat einen rund dreimal kleineren Heizwert als Propan, darum braucht es rund dreimal so viel Masse.</p>',
    '11*kg*(46.4/15.0)', werte=dict(Q='11*kg*46.4*MJ/kg', H_Holz='15.0*MJ/kg', m_Holz='11*46.4/15.0*kg')),
 ]),

 dict(id='dk2', abschnitt='D', kompetenz='5.2-4', stufe='kern', titel='Notstrom für ein Pflegeheim', lernen='heizwert', figur=f_aggregat(),
  auftrag=r'Bei einem Stromausfall versorgt ein Dieselaggregat ein Pflegeheim \(6.0\;\text{h}\) lang mit einer elektrischen Leistung von \(12\;\text{kW}\). Sein Wirkungsgrad beträgt \(32\;\%\). Diesel hat den Heizwert \(42.6\;\text{MJ/kg}\), \(1\;\text{l}\) wiegt \(0.84\;\text{kg}\).',
  werte=dict(P='12*kW', t='6.0*h', eta='0.32', H='42.6*MJ/kg', E_el='12*kW*6.0*h', E_zu='12*kW*6.0*h/0.32'), teile=[
  t(r'Welche Masse Diesel verbraucht das Aggregat?', r'\(m \approx 19.0\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Der Diesel muss mehr Energie liefern, als elektrisch genutzt wird: \(E_{\text{zu}} = \frac{E_{\text{el}}}{\eta}\)</p>\[ E_{\text{el}} = P \cdot t = 12\;\text{kW} \cdot 6.0\;\text{h} \]\[ E_{\text{el}} = 72\;\text{kWh} \]\[ E_{\text{zu}} = \frac{72\;\text{kWh}}{0.32} = 225\;\text{kWh} \]\[ E_{\text{zu}} = 225 \cdot 3.6\;\text{MJ} = 810\;\text{MJ} \]'
    r'<p>Mit \(E_{\text{zu}} = m \cdot H\):</p>\[ m = \frac{E_{\text{zu}}}{H} = \frac{810\;\text{MJ}}{42.6\;\text{MJ/kg}} \]\[ m \approx 19.0\;\text{kg} \]', '12*kW*6.0*h/(0.32*42.6*MJ/kg)', werte=dict(m='12*kW*6.0*h/(0.32*42.6*MJ/kg)'),
    figur_loesung=fluss(('Diesel', 225), [('Strom', 72), ('Abwärme', 153)], 74, 'Energiefluss: 225 Kilowattstunden aus dem Diesel teilen sich auf in 72 Kilowattstunden Strom und 153 Kilowattstunden Abwärme.', 'kWh')),
  t(r'Wie viele Liter sind das?', r'\(V \approx 22.6\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> \(\rho = \frac{m}{V}\) nach dem Volumen auflösen.</p>\[ V = \frac{m}{\rho} \]\[ V = \frac{19.01\;\text{kg}}{0.84\;\text{kg/l}} \]\[ V \approx 22.6\;\text{l} \]<p>Weil ein Liter Diesel weniger als ein Kilogramm wiegt, ist die Zahl der Liter grösser als die Zahl der Kilogramm.</p>',
    '12*kW*6.0*h/(0.32*42.6*MJ/kg)/((0.84*kg)/liter)', werte=dict(m='12*kW*6.0*h/(0.32*42.6*MJ/kg)', rho='0.84*kg/liter', V='12*kW*6.0*h/(0.32*42.6*MJ/kg)/(0.84*kg/liter)')),
 ]),

 dict(id='dk3', abschnitt='D', kompetenz='5.2-4, 5.2-2', stufe='kern', titel='Wasser auf dem Rechaud', lernen='heizwert', figur=f_rechaud(),
  auftrag=r'Auf einem Rechaud werden \(0.80\;\text{l}\) Wasser von \(16\;°\text{C}\) auf \(88\;°\text{C}\) erwärmt. Dabei verbrennen \(25\;\text{g}\) Ethanol mit dem Heizwert \(26.8\;\text{MJ/kg}\). Nutzen ist die Wärme im Wasser.', teile=[
  t(r'Bestimme den Wirkungsgrad.', r'\(\eta \approx 36.0\;\%\)',
    r'<p><strong>Ansatz:</strong> \(\eta = \frac{Q_{\text{nutz}}}{Q_{\text{zu}}}\)</p>\[ Q_{\text{nutz}} = 0.80\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 72\;\text{K} \]\[ Q_{\text{nutz}} \approx 240.9\;\text{kJ} \]\[ Q_{\text{zu}} = m \cdot H = 0.025\;\text{kg} \cdot 26.8\;\text{MJ/kg} \]\[ Q_{\text{zu}} = 0.67\;\text{MJ} = 670\;\text{kJ} \]\[ \eta = \frac{240.9\;\text{kJ}}{670\;\text{kJ}} \approx 0.360 = 36.0\;\% \]',
    'aufheizen(wasser(0.80*liter*DICHTE, 16), wasser(0.80*liter*DICHTE, 88))/(25*gramm*26.8*MJ/kg)', werte=dict(m='0.025*kg', H='26.8*MJ/kg', Q_nutz='0.80*kg*4182*J/(kg*K)*72*K', Q_zu='0.025*kg*26.8*MJ/kg', eta='(0.80*4182*72/670000)'),
    figur_loesung=fluss(('Ethanol', 670), [('Wasser', 241), ('Umgebung, Topf', 429)], 74, 'Energiefluss: 670 Kilojoule aus dem Ethanol, davon 241 Kilojoule ins Wasser und 429 Kilojoule an Umgebung und Topf.', 'kJ')),
  w(r'Beim zweiten Mal liegt ein Deckel auf dem Topf. Es braucht dafür nur \(21\;\text{g}\) Ethanol. Wie ändert sich der Wirkungsgrad?', ('Er wird grösser', 'Er bleibt gleich', 'Er wird kleiner'), 'Er wird grösser',
    r'<p>Der Nutzen ist gleich gross, die zugeführte Energie kleiner. Mit Deckel verdunstet weniger Wasser, und es entweicht weniger warme Luft. Der Wirkungsgrad steigt auf rund \(43\;\%\).</p>',
    "mehr(1/(21*gramm), 1/(25*gramm), ('Er wird grösser', 'Er wird kleiner', 'Er bleibt gleich'))"),
 ]),

 dict(id='dk4', abschnitt='D', kompetenz='5.2-4', stufe='kern', titel='Restholz in der Schreinerei', lernen='heizwert', figur=f_schreinerei(),
  auftrag=r'Eine Schreinerei heizt ihre Halle mit trockenem Restholz (Heizwert \(15.0\;\text{MJ/kg}\)). An einem Morgen verbrennen \(17\;\text{kg}\). Davon gelangen \(80\;\%\) der Energie als Wärme in die Halle.',
  werte=dict(m='17*kg', H='15.0*MJ/kg', eta='0.80', Q_nutz='17*kg*15.0*MJ/kg*0.80'), teile=[
  t(r'Wie viel Wärme bekommt die Halle?', r'\(Q_{\text{nutz}} = 204\;\text{MJ}\)',
    r'<p><strong>Ansatz:</strong> \(Q_{\text{nutz}} = \eta \cdot m \cdot H\)</p>\[ Q_{\text{nutz}} = 0.80 \cdot 17\;\text{kg} \cdot 15.0\;\text{MJ/kg} \]\[ Q_{\text{nutz}} = 204\;\text{MJ} \]<p>Der Rest, \(51\;\text{MJ}\), geht vor allem mit dem heissen Abgas ins Freie.</p>',
    '17*kg*15.0*MJ/kg - 0.20*(17*kg*15.0*MJ/kg)'),
  t(r'Die Halle verliert \(12\;\text{kW}\) an die kalte Umgebung. Wie lange kann das Holz diesen Verlust decken?', r'\(t \approx 4.72\;\text{h}\)',
    r'<p><strong>Ansatz:</strong> In der Zeit \(t\) verliert die Halle \(P \cdot t\). Diese Energie liefert der Ofen.</p>\[ t = \frac{Q_{\text{nutz}}}{P} \]\[ t = \frac{204\,000\;\text{kJ}}{12\;\text{kW}} \]\[ t = 17\,000\;\text{s} \approx 4.72\;\text{h} \]', '17*kg*15.0*MJ/kg*0.80/(12*kW)', werte=dict(P='12*kW', t='(17000*s)')),
  w(r'Beim alten Ofen kamen nur \(40\;\%\) der Energie in der Halle an. Wie viel Holz brauchte er für dieselbe Wärme?', ('halb so viel', 'gleich viel', 'doppelt so viel'), 'doppelt so viel',
    r'<p>Bei gleicher Nutzwärme gilt \(m = \frac{Q_{\text{nutz}}}{\eta \cdot H}\). Der Wirkungsgrad war halb so gross, also brauchte es doppelt so viel Holz, \(34\;\text{kg}\) statt \(17\;\text{kg}\).</p>',
    "{0.5: 'halb so viel', 1: 'gleich viel', 2: 'doppelt so viel'}[round(0.80/0.40, 6)]", werte=dict(m='(34*kg)', eta='0.40')),
 ]),

 dict(id='dv1', abschnitt='D', kompetenz='5.2-4', stufe='vertiefung', titel='Wärme für ein Quartier', figur=f_waermeverbund(),
  auftrag=r'Eine Heizzentrale verbrennt Holzpellets (Heizwert \(17.0\;\text{MJ/kg}\)). Der Kessel hat den Wirkungsgrad \(92\;\%\). Die Leitungen im Boden verlieren das ganze Jahr \(8.0\;\text{kW}\) Wärme. An einem Wintertag brauchen die Häuser im Durchschnitt \(120\;\text{kW}\).',
  werte=dict(eta='0.92', P_zu='128*kW/0.92'), teile=[
  t(r'Welche Leistung müssen die Pellets liefern?', r'\(P_{\text{zu}} \approx 139\;\text{kW}\)',
    r'<p><strong>Ansatz:</strong> Der Kessel muss die Häuser und die Leitungsverluste versorgen.</p>\[ P_{\text{Kessel}} = 120\;\text{kW} + 8.0\;\text{kW} = 128\;\text{kW} \]\[ P_{\text{zu}} = \frac{P_{\text{Kessel}}}{\eta} = \frac{128\;\text{kW}}{0.92} \]\[ P_{\text{zu}} \approx 139\;\text{kW} \]', '(120*kW + 8.0*kW)/(1 - 0.08)', werte=dict(P_Kessel='(128*kW)'),
    figur_loesung=fluss(('Pellets', 139.1), [('Häuser', 120), ('Leitung', 8), ('Abgas', 11.1)], 74, 'Leistungsfluss: 139.1 Kilowatt aus den Pellets, 120 Kilowatt für die Häuser, 8 Kilowatt Verlust in den Leitungen, 11.1 Kilowatt mit dem Abgas.', 'kW')),
  t(r'Wie viele Tonnen Pellets verbrennt die Zentrale an diesem Tag (\(24\;\text{h}\))?', r'\(m \approx 0.707\;\text{t}\)',
    r'<p><strong>Ansatz:</strong> \(m \cdot H = P_{\text{zu}} \cdot t\) mit \(t = 86\,400\;\text{s}\)</p>\[ E_{\text{zu}} = 139.13\;\text{kW} \cdot 86\,400\;\text{s} \]\[ E_{\text{zu}} \approx 12\,021\;\text{MJ} \]\[ m = \frac{E_{\text{zu}}}{H} = \frac{12\,021\;\text{MJ}}{17.0\;\text{MJ/kg}} \]\[ m \approx 707\;\text{kg} = 0.707\;\text{t} \]',
    '(120*kW + 8.0*kW)/0.92*(24*h)/(17.0*MJ/kg)', werte=dict(H='17.0*MJ/kg', t='86400*s', E_zu='128*kW/0.92*24*h', m='128*kW/0.92*24*h/(17.0*MJ/kg)')),
  t(r'Im Sommer brauchen die Häuser nur noch \(15\;\text{kW}\) für Warmwasser. Welcher Anteil der Energie der Pellets kommt dann in den Häusern an?', r'\(\eta_{\text{ges}} = 60.0\;\%\)',
    r'<p><strong>Ansatz:</strong> dieselbe Rechnung mit \(15\;\text{kW}\) Nutzen, die Leitungsverluste bleiben.</p>\[ P_{\text{zu}} = \frac{15\;\text{kW} + 8.0\;\text{kW}}{0.92} = 25\;\text{kW} \]\[ \eta_{\text{ges}} = \frac{15\;\text{kW}}{25\;\text{kW}} = 60.0\;\% \]<p>Am Wintertag sind es rund \(86\;\%\). Der feste Leitungsverlust fällt im Sommer viel stärker ins Gewicht.</p>',
    '0.92*(15*kW)/(15*kW + 8.0*kW)', werte=dict(P_zu='(25*kW)', eta_ges='0.60')),
 ]),

 # ── E Energiequellen, Wärmetransport und Treibhauseffekt ──
 dict(id='ek1', abschnitt='E', kompetenz='5.2-5', stufe='kern', titel='Woher kommt die Energie?', lernen='systeme',
  auftrag='Drei Anlagen liefern Strom. Aus welcher Quelle stammt die Energie ursprünglich?', teile=[
  w('Eine Biogasanlage vergärt Mist und Grünabfälle und verbrennt das Gas in einem Motor.', HERKUNFT, 'Sonnenlicht der letzten Jahre',
    '<p>Pflanzen haben die Energie des Sonnenlichts gespeichert, der Mist enthält Reste davon. Die Pflanzen wachsen nach, darum gehört Biogas zu den erneuerbaren Energien.</p>', "herkunft('Biogas')"),
  w('Ein Gaskraftwerk verbrennt Erdgas.', HERKUNFT, 'Sonnenlicht aus der Urzeit',
    '<p>Erdgas ist aus Lebewesen entstanden, die vor vielen Millionen Jahren gelebt haben. Es wird viel schneller verbraucht, als es sich neu bilden kann, und ist darum nicht erneuerbar.</p>', "herkunft('Erdgas')"),
  w('Ein Kernkraftwerk spaltet Uran.', HERKUNFT, 'Atomkerne aus einem Erz',
    '<p>Die Energie steckt in den Kernen des Urans und hat mit der Sonne nichts zu tun. Uran ist ein Vorrat, der abnimmt. Kernenergie ist darum nicht erneuerbar, auch wenn beim Betrieb kaum Kohlendioxid entsteht.</p>', "herkunft('Uran')"),
 ]),

 dict(id='ek2', abschnitt='E', kompetenz='5.2-5', stufe='kern', titel='Vier Systeme im Vergleich', lernen='systeme',
  auftrag='Zur Auswahl stehen Speichersee mit Turbine, Photovoltaik auf dem Dach, Wärmepumpe und Wärme-Kraft-Kopplung (WKK). Welches System ist gemeint?', teile=[
  w('Es liefert auch in einer Winternacht Strom, sobald man ihn braucht, und verbrennt dafür nichts.', SYSTEME, 'Speichersee',
    '<p>Das Wasser im See ist gespeicherte Lageenergie. Man lässt es dann durch die Turbine, wenn man Strom braucht. Die Photovoltaik liefert in der Nacht nichts.</p>', 'system(strom=True, brennstoff=False, abruf=True)'),
  w('Es verbrennt einen Brennstoff, macht daraus Strom und heizt mit der Abwärme Gebäude.', SYSTEME, 'WKK',
    '<p>Ein Motor oder eine Turbine kann nur einen Teil der zugeführten Wärme in Strom umwandeln. WKK nutzt auch den grossen Rest. Ob sie erneuerbar ist, hängt vom Brennstoff ab: Mit Biogas ja, mit Erdgas nein.</p>', 'system(strom=True, heizt=True)'),
  w('Es braucht Strom und gibt mehr Wärme ab, als es Strom aufnimmt.', SYSTEME, 'Wärmepumpe',
    '<p>Die Wärmepumpe nimmt den grösseren Teil der Wärme aus der Luft, dem Boden oder dem Grundwasser. Sie erzeugt keine Energie aus dem Nichts: Umgebungswärme und Strom zusammen ergeben die Heizwärme.</p>', 'system(strom=False, heizt=True)'),
 ]),

 dict(id='ek6', abschnitt='E', kompetenz='5.2-5', stufe='kern', titel='Strom für eine Insel', lernen='systeme', figur=f_insel(),
  auftrag=r'Eine Insel vergleicht drei Anlagen. Von der zugeführten Energie wird so viel zu Strom: Windturbine \(45\;\%\), Solaranlage \(20\;\%\), Gaskraftwerk \(55\;\%\). Pro Kilowattstunde Strom entstehen, mit Bau und Brennstoff gerechnet, so viele Treibhausgase (umgerechnet in Kohlendioxid): Windturbine \(11\;\text{g}\), Solaranlage \(48\;\text{g}\), Gaskraftwerk \(490\;\text{g}\).',
  beleg='Wirkungsgrade: Wikipedia, Wirkungsgrad. Treibhausgase: Wikipedia (englisch), Life-cycle greenhouse gas emissions, Medianwerte des Weltklimarats 2014. Beide 31.12.2026', teile=[
  w('Richtig oder falsch? «Das Gaskraftwerk hat den grössten Wirkungsgrad, also schont es das Klima am besten.»', RF, 'Falsch',
    r'<p>Der Wirkungsgrad sagt nur, welcher Teil der zugeführten Energie zu Strom wird, nicht woher sie kommt. Das Gaskraftwerk verbrennt Erdgas und gibt dabei Kohlendioxid ab. Wind und Sonne liefern ihre Energie ohne Brennstoff. Was die Anlagen davon nicht nutzen, schadet dem Klima nicht.</p>',
    'urteil(min((490, 55), (48, 20), (11, 45))[1] == max(55, 20, 45))'),
  w('In einer Winternacht weht kein Wind. Einen Speicher hat die Insel nicht. Welche Anlage liefert dann Strom?', ('Windturbine', 'Solaranlage', 'Gaskraftwerk'), 'Gaskraftwerk',
    '<p>Das Gaskraftwerk läuft, wann man will, solange Erdgas da ist. Wind und Sonne liefern nur bei passendem Wetter, dafür erneuern sie sich laufend. Wer das Klima schonen will, ergänzt sie darum mit Speichern oder mit Anlagen, die sich steuern lassen, etwa mit Biogas oder Wasser aus einem Stausee.</p>',
    "liefert(wind=False, sonne=False)"),
 ]),

 dict(id='ek3', abschnitt='E', kompetenz='5.2-6', stufe='kern', titel='Warmes Wasser von der Sonne', lernen='transport', figur=f_kollektor(),
  auftrag='Ein Kollektor auf dem Dach heizt eine Flüssigkeit, die durch einen Speicher im Keller fliesst. Wie gelangt die Wärme an den drei nummerierten Stellen hauptsächlich weiter?', teile=[
  w('Stelle 1: von der Sonne zum dunklen Blech im Kollektor', WEGE, 'Wärmestrahlung',
    '<p>Zwischen Sonne und Erde ist fast leerer Raum. Leitung und Konvektion brauchen Stoff, Strahlung nicht. Das dunkle Blech nimmt den grössten Teil davon auf und wird heiss.</p>', 'transportweg(beruehrung=False, stoff_wandert=False)'),
  w('Stelle 2: vom heissen Blech durch die Rohrwand bis zur Flüssigkeit', WEGE, 'Wärmeleitung',
    '<p>Blech und Rohr berühren sich. Ihre Teilchen geben Bewegungsenergie durch Stösse an die Nachbarn weiter, ohne selbst zu wandern. Darum sind Blech und Rohr aus Metall, das Wärme gut leitet.</p>', 'transportweg(beruehrung=True, stoff_wandert=False)'),
  w('Stelle 3: vom Dach in den Keller', WEGE, 'Konvektion',
    '<p>Die heisse Flüssigkeit strömt durch die Leitung und nimmt ihre Energie mit. Dass hier eine Pumpe die Strömung antreibt und nicht der Auftrieb, ändert daran nichts. Durch Leitung allein käme auf diesem langen Weg fast nichts an.</p>', 'transportweg(beruehrung=True, stoff_wandert=True)'),
 ]),

 dict(id='ek4', abschnitt='E', kompetenz='5.2-6', stufe='kern', titel='Ein Dachzimmer dämmen', lernen='transport', figur=f_dach(),
  auftrag='Ein Dachzimmer soll im Winter weniger Wärme verlieren.', teile=[
  w('Die Dämmschicht aus Holzfaserplatten wird doppelt so dick gemacht. Welcher Transport durch die Schicht wird dadurch hauptsächlich kleiner?', WEGE, 'Wärmeleitung',
    '<p>In den Platten ist viel Luft in kleinen Hohlräumen eingeschlossen. Sie kann kaum strömen, die Wärme geht vor allem durch Leitung hindurch. Je dicker die Schicht, desto weniger Wärme fliesst.</p>', 'transportweg(beruehrung=True, stoff_wandert=False)'),
  w('Eine luftdichte Folie verschliesst Fugen, durch die es zieht. Welcher Transport wird dadurch hauptsächlich kleiner?', WEGE, 'Konvektion',
    '<p>Durch die Fugen strömt warme Luft hinaus und kalte herein. Die Wärme wandert mit der Luft mit. Sind die Fugen dicht, hört diese Strömung auf.</p>', 'transportweg(beruehrung=True, stoff_wandert=True)'),
  t('Jemand schlägt vor, die Holzfaserplatten wegzulassen und nur einen breiten, leeren Luftspalt zu machen, weil Luft ja schlecht leitet. Warum dämmt das schlechter?', 'In einem breiten Spalt kann die Luft strömen und Wärme durch Konvektion transportieren.',
    '<p>Die Luft wird an der warmen Seite erwärmt und steigt auf, an der kalten Seite kühlt sie ab und sinkt. So entsteht ein Kreislauf, der Wärme von innen nach aussen trägt. Dazu kommt Wärmestrahlung quer durch den Spalt. '
    'In den kleinen Hohlräumen der Platten kann die Luft fast nicht strömen, darum bleibt dort vor allem die schwache Wärmeleitung.</p>', "transportweg(beruehrung=True, stoff_wandert=True) == 'Konvektion'"),
 ]),

 dict(id='ek5', abschnitt='E', kompetenz='5.2-7', stufe='kern', titel='Strahlung vom Nachthimmel', lernen='treibhaus', figur=f_naechte(),
  auftrag='In zwei Nächten hat der Boden dieselbe Temperatur und strahlt gleich viel Wärmestrahlung ab (rote Pfeile). Ein Messgerät ist zum Himmel gerichtet. Es misst die Wärmestrahlung, die von oben kommt.',
  beleg='Strahlung vom Himmel bei klarem und bedecktem Wetter: Wikipedia, Atmosphärische Gegenstrahlung, 31.12.2026', teile=[
  w('In welcher Nacht zeigt das Messgerät mehr an?', ('in der klaren', 'in der bedeckten', 'in beiden gleich viel'), 'in der bedeckten',
    '<p>Eine dichte Wolkendecke nimmt die Wärmestrahlung des Bodens fast ganz auf und strahlt selbst nach oben und nach unten. Bei klarem Himmel kommt weniger zurück, der Boden verliert also mehr Energie.</p>',
    "mehr(GEGENSTRAHLUNG['klar'], GEGENSTRAHLUNG['bedeckt'], ('in der klaren', 'in der bedeckten', 'in beiden gleich viel'))"),
  t('Auch bei klarem Himmel zeigt das Messgerät nicht null an. Woher kommt diese Strahlung, und welche Folge hat sie für die Temperatur am Boden?', 'Sie kommt von den Treibhausgasen in der Luft, zum Beispiel von Wasserdampf und Kohlendioxid. Der Boden bleibt dadurch wärmer.',
    '<p>Das sichtbare Licht der Sonne kommt am Tag grösstenteils durch die klare Atmosphäre. Die Wärmestrahlung des Bodens nehmen Treibhausgase dagegen zu einem grossen Teil auf. Sie strahlen in alle Richtungen wieder ab, auch zum Boden zurück.</p>'
    '<p>Das ist der Treibhauseffekt. Er wirkt bei jedem Wetter, am Tag und in der Nacht. Je mehr Treibhausgase in der Luft sind, desto wärmer wird es am Boden im Durchschnitt.</p>', "GEGENSTRAHLUNG['klar'] > 0",
    figur_loesung=f_naechte(True)),
 ]),

 # ── Anwendungsaufgaben ──
 dict(id='w1', abschnitt='', kompetenz='5.2-2', stufe='anwendung', niveau='einfach', titel='Bettflasche', figur=f_bettflasche(),
  auftrag=r'Eine Bettflasche enthält \(1.5\;\text{l}\) Wasser von \(65\;°\text{C}\). Nach \(4.0\;\text{h}\) im Bett hat das Wasser noch \(35\;°\text{C}\). Die Gummihülle ist vernachlässigbar.',
  werte=dict(m='(1.5*kg)', c_W='4182*J/(kg*K)', DT='(30*K)', Q='1.5*kg*4182*J/(kg*K)*30*K'), teile=[
  t(r'Wie viel Wärme hat das Wasser abgegeben?', r'\(Q \approx 188\;\text{kJ}\)',
    r'<p><strong>Ansatz:</strong> \(Q = m \cdot c_{\text{W}} \cdot \Delta T\), \(1.5\;\text{l}\) Wasser haben die Masse \(1.5\;\text{kg}\).</p>\[ \Delta T = 65\;°\text{C} - 35\;°\text{C} = 30\;\text{K} \]\[ Q = 1.5\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 30\;\text{K} \]\[ Q = 188\,190\;\text{J} \approx 188\;\text{kJ} \]',
    'aufheizen(wasser(1.5*liter*DICHTE, 35), wasser(1.5*liter*DICHTE, 65))'),
  t(r'Mit welcher Leistung hat die Bettflasche im Durchschnitt geheizt?', r'\(P \approx 13.1\;\text{W}\)',
    r'<p><strong>Ansatz:</strong> \(P = \frac{Q}{t}\) mit \(4.0\;\text{h} = 14\,400\;\text{s}\)</p>\[ P = \frac{188\,190\;\text{J}}{14\,400\;\text{s}} \]\[ P \approx 13.1\;\text{W} \]<p>Am Anfang ist die Leistung grösser, weil der Temperaturunterschied zur Umgebung grösser ist.</p>',
    'aufheizen(wasser(1.5*liter*DICHTE, 35), wasser(1.5*liter*DICHTE, 65))/(4.0*h)', werte=dict(P='1.5*4182*30/14400*W', t='(14400*s)')),
 ]),

 dict(id='w2', abschnitt='', kompetenz='5.2-2', stufe='anwendung', niveau='einfach', titel='Tee im kalten Glas', figur=f_teeglas(),
  auftrag=r'In ein Glas (\(0.22\;\text{kg}\), \(c_{\text{Glas}} = 800\;\text{J/(kg·K)}\)) von \(20\;°\text{C}\) werden \(0.25\;\text{kg}\) Tee von \(92\;°\text{C}\) gegossen. Tee hat dieselbe spezifische Wärmekapazität wie Wasser. Verluste an die Umgebung sind vernachlässigbar.', teile=[
  t(r'Welche gemeinsame Temperatur stellt sich ein?', r'\(\vartheta_{\text{m}} \approx 81.6\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> \(Q_{\text{ab}} = Q_{\text{auf}}\). Die Wärme pro Kelvin für Tee und Glas:</p>\[ 0.25\;\text{kg} \cdot 4182\;\text{J/(kg·K)} = 1045.5\;\text{J/K} \]\[ 0.22\;\text{kg} \cdot 800\;\text{J/(kg·K)} = 176\;\text{J/K} \]\[ Q_{\text{ab}} = 1045.5\;\text{J/K} \cdot (92\;°\text{C} - \vartheta_{\text{m}}) \]\[ Q_{\text{auf}} = 176\;\text{J/K} \cdot (\vartheta_{\text{m}} - 20\;°\text{C}) \]'
    r'<p>Gleichsetzen und nach \(\vartheta_{\text{m}}\) auflösen:</p>\[ \vartheta_{\text{m}} = \frac{1045.5 \cdot 92\;°\text{C} + 176 \cdot 20\;°\text{C}}{1045.5 + 176} \]\[ \vartheta_{\text{m}} \approx 81.6\;°\text{C} \]', 'ende(wasser(0.25*kg, 92), koerper(0.22*kg, 800*J/(kg*K), 20))',
    werte=dict(vartheta_m='(1045.5*grad_c(92) + 176*grad_c(20))/1221.5', Q_ab='1045.5*(92 - (1045.5*92 + 176*20)/1221.5)*J', Q_auf='176*((1045.5*92 + 176*20)/1221.5 - 20)*J')),
  t(r'Das Glas wird vorher mit heissem Wasser auf \(55\;°\text{C}\) vorgewärmt. Um wie viel ist die gemeinsame Temperatur dadurch höher als bei a)?', r'um \(5.04\;\text{K}\)',
    r'<p><strong>Ansatz:</strong> dieselbe Bilanz mit \(55\;°\text{C}\) statt \(20\;°\text{C}\).</p>\[ \vartheta_{\text{m}} = \frac{1045.5 \cdot 92\;°\text{C} + 176 \cdot 55\;°\text{C}}{1045.5 + 176} \]\[ \vartheta_{\text{m}} \approx 86.67\;°\text{C} \]\[ 86.67\;°\text{C} - 81.63\;°\text{C} = 5.04\;\text{K} \]',
    'ende(wasser(0.25*kg, 92), koerper(0.22*kg, 800*J/(kg*K), 55)) - ende(wasser(0.25*kg, 92), koerper(0.22*kg, 800*J/(kg*K), 20))', werte=dict(vartheta_m='(1045.5*grad_c(92) + 176*grad_c(55))/1221.5')),
 ]),

 dict(id='w3', abschnitt='', kompetenz='5.2-2, 5.2-3', stufe='anwendung', niveau='mittel', titel='Wasserfass gegen den Frost', figur=f_gewaechshaus(),
  auftrag=r'In einem Gewächshaus steht ein Fass mit \(200\;\text{l}\) Wasser von \(8\;°\text{C}\). In einer Frostnacht verliert das Gewächshaus \(350\;\text{W}\) an die Umgebung. Nimm an, dass das Wasser diese Wärme vollständig liefert. Das Fass selbst ist vernachlässigbar.',
  werte=dict(m='(200*kg)', c_W='4182*J/(kg*K)', L_f='(334*kJ/kg)', P='350*W', Q_1='200*kg*4182*J/(kg*K)*8*K'), teile=[
  t(r'Wie viel Wärme gibt das Wasser ab, bis es \(0\;°\text{C}\) erreicht?', r'\(Q_1 \approx 6.69\;\text{MJ}\)',
    r'<p><strong>Ansatz:</strong> \(Q_1 = m \cdot c_{\text{W}} \cdot \Delta T\)</p>\[ Q_1 = 200\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 8\;\text{K} \]\[ Q_1 = 6\,691\,200\;\text{J} \approx 6.69\;\text{MJ} \]', 'aufheizen(wasser(200*liter*DICHTE, 0), wasser(200*liter*DICHTE, 8))', werte=dict(DT='8*K')),
  t(r'Nach welcher Zeit beginnt das Wasser zu gefrieren?', r'\(t_1 \approx 5.31\;\text{h}\)',
    r'<p><strong>Ansatz:</strong> \(Q_1 = P \cdot t_1\)</p>\[ t_1 = \frac{Q_1}{P} = \frac{6\,691\,200\;\text{J}}{350\;\text{W}} \]\[ t_1 \approx 19\,118\;\text{s} \approx 5.31\;\text{h} \]', 'aufheizen(wasser(200*liter*DICHTE, 0), wasser(200*liter*DICHTE, 8))/(350*W)', werte=dict(t_1='(200*4182*8/350*s)')),
  t(r'Die Frostnacht dauert \(10\;\text{h}\). Wie viel Eis ist am Morgen im Fass, und welche Temperatur hat der Inhalt?', r'\(m_{\text{E}} \approx 17.7\;\text{kg}\) Eis, Temperatur \(0\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Beim Gefrieren bleibt die Temperatur bei \(0\;°\text{C}\), und das Wasser gibt Schmelzwärme ab.</p>\[ Q = P \cdot t = 350\;\text{W} \cdot 36\,000\;\text{s} \]\[ Q = 12.6\;\text{MJ} \]\[ m_{\text{E}} \cdot L_{\text{f}} = Q - Q_1 \]\[ m_{\text{E}} = \frac{12.6\;\text{MJ} - 6.691\;\text{MJ}}{0.334\;\text{MJ/kg}} \]\[ m_{\text{E}} \approx 17.7\;\text{kg} \]'
    r'<p>Weniger als ein Zehntel des Wassers gefriert. Solange Wasser und Eis nebeneinander da sind, kann das Fass Wärme liefern, ohne kälter als \(0\;°\text{C}\) zu werden.</p>',
    "(ende(wasser(200*liter*DICHTE, 8), dazu=-(350*W*(10*h)), was='eis'), ende(wasser(200*liter*DICHTE, 8), dazu=-(350*W*(10*h))))", genau=True, werte=dict(Q='(12.6*MJ)', t='36000*s', m_E='(12600000 - 6691200)/334000*kg')),
 ]),

 dict(id='w4', abschnitt='', kompetenz='5.2-2, 5.2-4', stufe='anwendung', niveau='mittel', titel='Dampfreiniger', figur=f_dampfreiniger(),
  auftrag=r'Der Tank eines Dampfreinigers fasst \(1.0\;\text{l}\) Wasser von \(15\;°\text{C}\). Die Heizung nimmt \(1500\;\text{W}\) auf, \(90\;\%\) davon gelangen ins Wasser. Das Wasser siedet bei \(100\;°\text{C}\).',
  werte=dict(m='(1.0*kg)', c_W='4182*J/(kg*K)', L_v='(2256*kJ/kg)', eta='0.90', P='1500*W', P_nutz='(1350*W)'), teile=[
  t(r'Wie viele Minuten dauert es, bis das Wasser siedet?', r'\(t \approx 4.39\;\text{min}\)',
    r'<p><strong>Ansatz:</strong> \(P_{\text{nutz}} \cdot t = m \cdot c_{\text{W}} \cdot \Delta T\)</p>\[ P_{\text{nutz}} = \eta \cdot P = 0.90 \cdot 1500\;\text{W} = 1350\;\text{W} \]\[ t = \frac{1.0\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 85\;\text{K}}{1350\;\text{W}} \]\[ t \approx 263\;\text{s} \approx 4.39\;\text{min} \]', 'aufheizen(wasser(1.0*liter*DICHTE, 15), wasser(1.0*liter*DICHTE, 100))/(1500*W - 0.10*(1500*W))', werte=dict(DT='85*K', t='(4182*85/1350*s)')),
  t(r'Wie viel Gramm Dampf liefert das Gerät danach pro Minute?', r'\(35.9\;\text{g}\) pro Minute',
    r'<p><strong>Ansatz:</strong> In einer Minute (\(60\;\text{s}\)) fliesst die Energie \(P_{\text{nutz}} \cdot t\) ins Verdampfen.</p>\[ m_{\text{D}} = \frac{P_{\text{nutz}} \cdot t}{L_{\text{v}}} \]\[ m_{\text{D}} = \frac{1350\;\text{W} \cdot 60\;\text{s}}{2\,256\,000\;\text{J/kg}} \]\[ m_{\text{D}} \approx 0.0359\;\text{kg} = 35.9\;\text{g} \]',
    "ende(wasser(1.0*liter*DICHTE, 100), dazu=0.90*(1500*W)*MINUTE, was='dampf')", werte=dict(t='60*s', m_D='1350*60/2256000*kg')),
  t(r'Bei \(0.20\;\text{l}\) Restwasser schaltet das Gerät ab. Wie lange kann man ab dem Sieden reinigen?', r'\(t \approx 22.3\;\text{min}\)',
    r'<p><strong>Ansatz:</strong> \(1.0\;\text{kg} - 0.20\;\text{kg} = 0.80\;\text{kg}\) Wasser werden zu Dampf.</p>\[ t = \frac{0.80\;\text{kg} \cdot 2\,256\,000\;\text{J/kg}}{1350\;\text{W}} \]\[ t \approx 1337\;\text{s} \approx 22.3\;\text{min} \]<p>Das Verdampfen von \(0.80\;\text{kg}\) dauert rund fünfmal so lange wie das Aufheizen des ganzen Tanks.</p>',
    "(1.0*liter - 0.20*liter)*DICHTE*LV/(0.90*(1500*W))", werte=dict(t='(0.80*2256000/1350*s)')),
 ]),

 dict(id='w5', abschnitt='', kompetenz='5.2-4, 5.2-2', stufe='anwendung', niveau='mittel', titel='Heizöl für das Hallenbad', figur=f_becken(),
  auftrag=r'Ein Hallenbad ersetzt jeden Tag \(30\;\text{m}^3\) Wasser durch Frischwasser. Dieses wird von \(10\;°\text{C}\) auf \(28\;°\text{C}\) erwärmt. Der Heizkessel hat den Wirkungsgrad \(92\;\%\). Heizöl hat den Heizwert \(42.6\;\text{MJ/kg}\), \(1\;\text{l}\) wiegt \(0.84\;\text{kg}\).',
  werte=dict(c_W='4182*J/(kg*K)', L_v='(2256*kJ/kg)', eta='0.92', H='42.6*MJ/kg', rho='0.84*kg/liter', Q_nutz='30000*kg*4182*J/(kg*K)*18*K'), teile=[
  t(r'Wie viele Liter Heizöl braucht das Erwärmen des Frischwassers pro Tag?', r'\(V \approx 68.6\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> \(Q_{\text{nutz}} = \eta \cdot m \cdot H\), wobei \(m\) die Masse des Heizöls ist. Das Wasser hat die Masse \(30\,000\;\text{kg}\).</p>\[ Q_{\text{nutz}} = 30\,000\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 18\;\text{K} \]\[ Q_{\text{nutz}} \approx 2258\;\text{MJ} \]\[ m = \frac{Q_{\text{nutz}}}{\eta \cdot H} = \frac{2258\;\text{MJ}}{0.92 \cdot 42.6\;\text{MJ/kg}} \]\[ m \approx 57.6\;\text{kg} \]\[ V = \frac{m}{\rho} = \frac{57.62\;\text{kg}}{0.84\;\text{kg/l}} \]\[ V \approx 68.6\;\text{l} \]',
    'aufheizen(wasser(30*m**3*DICHTE, 10), wasser(30*m**3*DICHTE, 28))/(0.92*42.6*MJ/kg)/((0.84*kg)/liter)', werte=dict(m='(30000*4182*18/(0.92*42.6e6)*kg)', V='(30000*4182*18/(0.92*42.6e6)/0.84*liter)')),
  t(r'Zusätzlich verdunsten pro Tag \(400\;\text{kg}\) Wasser aus den Becken. Die Energie dafür kommt aus dem Beckenwasser, das der Kessel nachheizt. Wie viele Liter Heizöl kostet das? Rechne mit der Verdampfungswärme \(2256\;\text{kJ/kg}\).', r'\(V_2 \approx 27.4\;\text{l}\)',
    r'<p><strong>Ansatz:</strong> \(Q_2 = m_{\text{D}} \cdot L_{\text{v}}\), danach wie bei a).</p>\[ Q_2 = 400\;\text{kg} \cdot 2256\;\text{kJ/kg} \]\[ Q_2 = 902.4\;\text{MJ} \]\[ m_2 = \frac{902.4\;\text{MJ}}{0.92 \cdot 42.6\;\text{MJ/kg}} \approx 23.0\;\text{kg} \]\[ V_2 = \frac{23.03\;\text{kg}}{0.84\;\text{kg/l}} \approx 27.4\;\text{l} \]'
    r'<p>Eine Abdeckung in der Nacht verringert das Verdunsten und spart darum Heizöl.</p>',
    '400*kg*(2256*kJ/kg)/(0.92*42.6*MJ/kg)/((0.84*kg)/liter)', werte=dict(m_D='400*kg', Q_2='400*kg*2256*kJ/kg', m_2='(902.4/(0.92*42.6)*kg)', V_2='(902.4/(0.92*42.6)/0.84*liter)')),
 ]),

 dict(id='w6', abschnitt='', kompetenz='5.2-2', stufe='anwendung', niveau='anspruchsvoll', titel='Getränke für das Vereinsfest', figur=f_dosen(),
  auftrag=r'\(40\) Dosen Limonade sollen in einer Wanne mit Eis von \(28\;°\text{C}\) auf \(5\;°\text{C}\) abkühlen. Eine Dose besteht aus \(15\;\text{g}\) Aluminium (\(c_{\text{Al}} = 896\;\text{J/(kg·K)}\)) und \(0.33\;\text{kg}\) Limonade (\(c\) wie Wasser). Das Eis hat am Anfang \(-5\;°\text{C}\). Es schmilzt ganz, und das Schmelzwasser hat am Schluss ebenfalls \(5\;°\text{C}\). In a) und b) sind Wanne und Umgebung vernachlässigbar.',
  werte=dict(c_W='4182*J/(kg*K)', c_E='2100*J/(kg*K)', L_f='(334*kJ/kg)', Q_ab='40*(0.015*896 + 0.33*4182)*23*J'), teile=[
  t(r'Wie viel Wärme geben alle Dosen zusammen ab?', r'\(Q_{\text{ab}} \approx 1.28\;\text{MJ}\)',
    r'<p><strong>Ansatz:</strong> Limonade und Aluminium kühlen beide um \(23\;\text{K}\) ab. \(15\;\text{g} = 0.015\;\text{kg}\).</p><p>Wärme pro Kelvin für eine Dose:</p>\[ 0.015\;\text{kg} \cdot 896\;\text{J/(kg·K)} \approx 13.4\;\text{J/K} \]\[ 0.33\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \approx 1380.1\;\text{J/K} \]<p>Für 40 Dosen:</p>\[ Q_{\text{ab}} = 40 \cdot 1393.5\;\text{J/K} \cdot 23\;\text{K} \]\[ Q_{\text{ab}} \approx 1282\;\text{kJ} \approx 1.28\;\text{MJ} \]'
    r'<p>Das Aluminium macht nur rund \(1\;\%\) aus.</p>', '40*(aufheizen(koerper(15*gramm, 896*J/(kg*K), 5), koerper(15*gramm, 896*J/(kg*K), 28)) + aufheizen(wasser(0.33*kg, 5), wasser(0.33*kg, 28)))'),
  t(r'Wie viel Eis braucht es dafür mindestens?', r'\(m \approx 3.51\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> \(Q_{\text{ab}} = Q_{\text{auf}}\). Das Eis nimmt in drei Schritten Wärme auf: erwärmen auf \(0\;°\text{C}\), schmelzen, Schmelzwasser auf \(5\;°\text{C}\) erwärmen. Für \(1\;\text{kg}\) Eis:</p>\[ 2100\;\text{J/(kg·K)} \cdot 5\;\text{K} = 10.5\;\text{kJ/kg} \]\[ L_{\text{f}} = 334\;\text{kJ/kg} \]\[ 4182\;\text{J/(kg·K)} \cdot 5\;\text{K} \approx 20.9\;\text{kJ/kg} \]'
    r'<p>Zusammen sind das \(365.4\;\text{kJ/kg}\).</p>\[ m = \frac{1282\;\text{kJ}}{365.4\;\text{kJ/kg}} \]\[ m \approx 3.51\;\text{kg} \]', 'eis_fuer(40*(15*gramm*(896*J/(kg*K)) + 0.33*kg*CW), 28, -5, 5)', werte=dict(m='(1282020/365410*kg)', Q_auf='40*(0.015*896 + 0.33*4182)*23*J')),
  t(r'Am Fest waren \(8.0\;\text{kg}\) Eis nötig, bis die Dosen \(5\;°\text{C}\) hatten. Das ganze Eis war dann geschmolzen. Welcher Anteil der Wärme, die das Eis aufgenommen hat, kam aus der Umgebung?', r'\(56.1\;\%\)',
    r'<p><strong>Ansatz:</strong> Das Eis nimmt Wärme von den Dosen und von der Umgebung auf. Was nicht von den Dosen stammt, kam von aussen.</p>\[ Q_{\text{auf}} = 8.0\;\text{kg} \cdot 365.4\;\text{kJ/kg} \]\[ Q_{\text{auf}} \approx 2923\;\text{kJ} \]\[ Q_{\text{Umg}} = 2923\;\text{kJ} - 1282\;\text{kJ} = 1641\;\text{kJ} \]\[ \frac{Q_{\text{Umg}}}{Q_{\text{auf}}} = \frac{1641\;\text{kJ}}{2923\;\text{kJ}} \approx 56.1\;\% \]'
    r'<p>Mehr als die Hälfte des Eises ging also für die Wanne und die warme Sommerluft drauf. Eine Kühlbox mit Deckel spart viel Eis.</p>',
    '1 - eis_fuer(40*(15*gramm*(896*J/(kg*K)) + 0.33*kg*CW), 28, -5, 5)/(8.0*kg)', werte=dict(Q_auf='(8.0*365410*J)', Q_Umg='(8.0*365410 - 1282020)*J')),
 ]),

 dict(id='w7', abschnitt='', kompetenz='5.2-2, 5.2-4', stufe='anwendung', niveau='anspruchsvoll', titel='Brot aus dem Dorfbackofen', figur=f_backofen(),
  auftrag=r'Das Gewölbe eines Holzbackofens besteht aus \(800\;\text{kg}\) Ziegel (\(c_{\text{Z}} = 840\;\text{J/(kg·K)}\)). Zuerst heizt ein Holzfeuer das Gewölbe von \(15\;°\text{C}\) auf \(280\;°\text{C}\). Dann wird die Glut entfernt, und die heissen Ziegel backen das Brot.', teile=[
  t(r'Wie viel trockenes Holz (Heizwert \(15.0\;\text{MJ/kg}\)) braucht das Aufheizen, wenn \(45\;\%\) der Energie in den Ziegeln ankommen?', r'\(m \approx 26.4\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> \(Q_{\text{nutz}} = \eta \cdot m \cdot H\)</p>\[ Q_{\text{nutz}} = 800\;\text{kg} \cdot 840\;\text{J/(kg·K)} \cdot 265\;\text{K} \]\[ Q_{\text{nutz}} \approx 178.1\;\text{MJ} \]\[ m = \frac{Q_{\text{nutz}}}{\eta \cdot H} = \frac{178.1\;\text{MJ}}{0.45 \cdot 15.0\;\text{MJ/kg}} \]\[ m \approx 26.4\;\text{kg} \]',
    'aufheizen(koerper(800*kg, 840*J/(kg*K), 15), koerper(800*kg, 840*J/(kg*K), 280))/(0.45*15.0*MJ/kg)', werte=dict(m='(800*840*265/(0.45*15.0e6)*kg)', eta='0.45', H='15.0*MJ/kg', Q_nutz='800*840*265*J')),
  t(r'In den Ofen kommen \(10\;\text{kg}\) Teig von \(20\;°\text{C}\) mit \(c_{\text{T}} = 3000\;\text{J/(kg·K)}\). Er wird im Mittel \(95\;°\text{C}\) warm, und \(1.2\;\text{kg}\) Wasser verdampfen daraus. Wie viel Wärme braucht das Backen? Rechne für das Verdampfen mit \(L_{\text{v}} = 2256\;\text{kJ/kg}\).', r'\(Q_{\text{T}} \approx 4.96\;\text{MJ}\)',
    r'<p><strong>Ansatz:</strong> Den ganzen Teig erwärmen und einen Teil des Wassers verdampfen.</p>\[ Q_1 = 10\;\text{kg} \cdot 3000\;\text{J/(kg·K)} \cdot 75\;\text{K} \]\[ Q_1 = 2.25\;\text{MJ} \]\[ Q_2 = 1.2\;\text{kg} \cdot 2256\;\text{kJ/kg} \approx 2.707\;\text{MJ} \]\[ Q_{\text{T}} = Q_1 + Q_2 \approx 4.96\;\text{MJ} \]<p>Das Verdampfen braucht mehr als die Hälfte der Wärme.</p>',
    'aufheizen(koerper(10*kg, 3000*J/(kg*K), 20), koerper(10*kg, 3000*J/(kg*K), 95)) + 1.2*kg*LV', werte=dict(L_v='2256*kJ/kg', Q_1='(2.25*MJ)', Q_2='(1.2*2256*kJ)', Q_T='(2250 + 1.2*2256)*kJ')),
  t(r'Um wie viel Kelvin kühlen die Ziegel durch das Backen ab, wenn man andere Verluste vernachlässigt?', r'\(\Delta T \approx 7.38\;\text{K}\)',
    r'<p><strong>Ansatz:</strong> Die Ziegel geben genau die Wärme \(Q_{\text{T}}\) ab.</p>\[ \Delta T = \frac{Q_{\text{T}}}{m_{\text{Z}} \cdot c_{\text{Z}}} \]\[ \Delta T = \frac{4\,957\,200\;\text{J}}{800\;\text{kg} \cdot 840\;\text{J/(kg·K)}} \]\[ \Delta T \approx 7.38\;\text{K} \]<p>Der Ofen speichert so viel Wärme, dass man nach dem ersten Brot noch weitere backen kann. In Wirklichkeit kühlt er schneller ab, weil er auch Wärme an die Umgebung verliert.</p>',
    'grad_c(280) - ende(koerper(800*kg, 840*J/(kg*K), 280), dazu=-(10*kg*(3000*J/(kg*K))*(grad_c(95) - grad_c(20)) + 1.2*kg*LV))', werte=dict(Q_T='(4957200*J)', m_Z='800*kg', c_Z='840*J/(kg*K)', DT='4957200/672000*K')),
 ]),

 # ── Zusatzaufgaben ──
 dict(id='z1', abschnitt='', kompetenz='5.2-2', stufe='zusatz', titel='Eis und Dampf treffen sich', figur=f_eisdampf(),
  auftrag=r'In einem isolierten Gefäss liegt \(1.0\;\text{kg}\) Eis von \(0\;°\text{C}\). Man leitet Wasserdampf von \(100\;°\text{C}\) ein. Der Druck bleibt gleich, das Gefäss ist vernachlässigbar.',
  werte=dict(m_E='1.0*kg', c_W='4182*J/(kg*K)', L_f='(334*kJ/kg)', L_v='(2256*kJ/kg)'), teile=[
  t(r'Wie viel Dampf braucht es mindestens, um das ganze Eis zu Wasser von \(0\;°\text{C}\) zu schmelzen?', r'\(m_{\text{D}} \approx 0.125\;\text{kg}\)',
    r'<p><strong>Ansatz:</strong> Der Dampf kondensiert und kühlt dann als Wasser von \(100\;°\text{C}\) auf \(0\;°\text{C}\) ab.</p>\[ m_{\text{D}} \cdot (L_{\text{v}} + c_{\text{W}} \cdot 100\;\text{K}) = m_{\text{E}} \cdot L_{\text{f}} \]\[ c_{\text{W}} \cdot 100\;\text{K} = 418.2\;\text{kJ/kg} \]\[ m_{\text{D}} = \frac{1.0\;\text{kg} \cdot 334\;\text{kJ/kg}}{2256\;\text{kJ/kg} + 418.2\;\text{kJ/kg}} \]\[ m_{\text{D}} \approx 0.125\;\text{kg} \]<p>Ein Kilogramm Dampf könnte also rund \(8\;\text{kg}\) Eis schmelzen.</p>',
    'dampf_fuer(1.0*kg)', werte=dict(m_D='(334/2674.2*kg)')),
  t(r'Nun leitet man stattdessen \(0.50\;\text{kg}\) Dampf ein. Welche Temperatur stellt sich ein, und woraus besteht der Inhalt am Schluss?', r'\(\vartheta_{\text{m}} = 100\;°\text{C}\), \(1.33\;\text{kg}\) Wasser und \(0.167\;\text{kg}\) Dampf',
    r'<p><strong>Ansatz:</strong> Prüfe zuerst, ob der ganze Dampf kondensiert. Um das Eis zu schmelzen und das Wasser auf \(100\;°\text{C}\) zu erwärmen, braucht es:</p>\[ Q_{\text{auf}} = m_{\text{E}} \cdot (L_{\text{f}} + c_{\text{W}} \cdot 100\;\text{K}) \]\[ Q_{\text{auf}} = 334\;\text{kJ} + 418.2\;\text{kJ} = 752.2\;\text{kJ} \]<p>So viel Dampf muss dafür kondensieren:</p>\[ m_{\text{kond}} = \frac{752.2\;\text{kJ}}{2256\;\text{kJ/kg}} \approx 0.333\;\text{kg} \]'
    r'<p>Das ist weniger als die \(0.50\;\text{kg}\), die da sind. Wenn \(100\;°\text{C}\) erreicht sind, kondensiert nichts mehr:</p>\[ m_{\text{Rest}} = 0.50\;\text{kg} - 0.3334\;\text{kg} \approx 0.167\;\text{kg} \]<p>Das kondensierte Wasser kommt zum geschmolzenen Eis dazu:</p>\[ 1.0\;\text{kg} + 0.333\;\text{kg} \approx 1.33\;\text{kg} \]<p>Wer blind eine Mischtemperatur ausrechnet, bekommt einen Wert über \(100\;°\text{C}\). Daran merkt man, dass die Annahme falsch war.</p>',
    "(ende(wasser(1.0*kg, 0, 'eis'), wasser(0.50*kg, 100, 'dampf')), 1.0*kg + 0.50*kg - ende(wasser(1.0*kg, 0, 'eis'), wasser(0.50*kg, 100, 'dampf'), was='dampf'), ende(wasser(1.0*kg, 0, 'eis'), wasser(0.50*kg, 100, 'dampf'), was='dampf'))", genau=True, werte=dict(vartheta_m='grad_c(100)', Q_auf='(752.2*kJ)', m_kond='(752.2/2256*kg)', m_Rest='(0.50 - 752.2/2256)*kg')),
 ]),

 dict(id='z2', abschnitt='', kompetenz='5.2-2', stufe='zusatz', titel='Hagelkorn im Fall', figur=f_hagel(),
  auftrag=r'Ein Hagelkorn von \(-8\;°\text{C}\) fällt mit konstanter Geschwindigkeit zum Boden. Seine Lageenergie wird dabei durch den Luftwiderstand zu Wärme. Nimm an, dass die Hälfte davon das Hagelkorn erwärmt und der Rest in der Luft bleibt. Wärme aus der wärmeren Umgebungsluft lassen wir weg. Rechne mit \(g = 9.81\;\text{m/s}^2\).',
  werte=dict(c_E='2100*J/(kg*K)', L_f='(334*kJ/kg)'), teile=[
  t(r'Aus welcher Höhe muss es fallen, damit es am Boden gerade \(0\;°\text{C}\) hat?', r'\(h \approx 3.43\;\text{km}\)',
    r'<p><strong>Ansatz:</strong> Die Hälfte der Lageenergie erwärmt das Eis.</p>\[ \frac{1}{2} \cdot m \cdot g \cdot h = m \cdot c_{\text{E}} \cdot \Delta T \]<p>Die Masse kürzt sich weg:</p>\[ h = \frac{2 \cdot c_{\text{E}} \cdot \Delta T}{g} \]\[ h = \frac{2 \cdot 2100\;\text{J/(kg·K)} \cdot 8\;\text{K}}{9.81\;\text{m/s}^2} \]\[ h \approx 3425\;\text{m} \approx 3.43\;\text{km} \]',
    '2*aufheizen(wasser(KG, -8), wasser(KG, 0, "eis"))/(KG*g)', werte=dict(m='(0.01*kg)', h='2*2100*8/9.81*m', DT='8*K')),
  t(r'Das Hagelkorn fällt aus \(5.0\;\text{km}\) Höhe. Wie viel Prozent davon sind am Boden geschmolzen?', r'\(2.31\;\%\)',
    r'<p><strong>Ansatz:</strong> Rechne mit der Wärme pro Kilogramm. Was nach dem Erwärmen auf \(0\;°\text{C}\) übrig bleibt, schmilzt Eis.</p>\[ \frac{1}{2} \cdot 9.81\;\text{m/s}^2 \cdot 5000\;\text{m} = 24\,525\;\text{J/kg} \]\[ 2100\;\text{J/(kg·K)} \cdot 8\;\text{K} = 16\,800\;\text{J/kg} \]\[ 24\,525\;\text{J/kg} - 16\,800\;\text{J/kg} = 7725\;\text{J/kg} \]\[ \frac{7725\;\text{J/kg}}{334\,000\;\text{J/kg}} \approx 2.31\;\% \]'
    r'<p>Der Fall allein schmilzt Hagel also kaum. In Wirklichkeit trägt die warme Luft in Bodennähe zum Schmelzen bei.</p>',
    '1 - ende(wasser(KG, -8), dazu=0.5*KG*g*(5.0*km), was="eis")/KG'),
 ]),

 dict(id='z3', abschnitt='', kompetenz='5.2-3, 5.2-2', stufe='zusatz', titel='Das Wasser will nicht kochen', figur=f_herd(),
  auftrag=r'Ein offener Topf mit \(1.2\;\text{l}\) Wasser steht in einem Raum von \(20\;°\text{C}\) auf einer Herdplatte mit konstanter Leistung. Bei \(20\;°\text{C}\) steigt die Temperatur des Wassers um \(4.0\;\text{K}\) pro Minute, bei \(70\;°\text{C}\) nur noch um \(2.4\;\text{K}\) pro Minute. '
          r'Die Verluste sind proportional zum Temperaturunterschied zwischen Wasser und Raum. Der Topf selbst ist vernachlässigbar.',
  werte=dict(m='(1.2*kg)', c_W='4182*J/(kg*K)', P='1.2*4182*4.0/60*W', P_V='1.2*4182*1.6/60*W'), teile=[
  t(r'Welche Leistung verliert das Wasser bei \(70\;°\text{C}\) an die Umgebung?', r'\(P_{\text{V}} \approx 134\;\text{W}\)',
    r'<p><strong>Ansatz:</strong> Bei \(20\;°\text{C}\) gibt es keinen Temperaturunterschied zum Raum und keine Verluste. Dort sieht man die ganze Leistung \(P\) der Platte. In einer Minute:</p>\[ P = \frac{1.2\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 4.0\;\text{K}}{60\;\text{s}} \]\[ P \approx 334.6\;\text{W} \]'
    r'<p>Bei \(70\;°\text{C}\) fehlen \(4.0\;\text{K} - 2.4\;\text{K} = 1.6\;\text{K}\) pro Minute. Das ist der Verlust:</p>\[ P_{\text{V}} = \frac{1.2\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 1.6\;\text{K}}{60\;\text{s}} \]\[ P_{\text{V}} \approx 134\;\text{W} \]', '1.2*liter*DICHTE*CW*(4.0*K - 2.4*K)/MINUTE'),
  t(r'Die Platte wird auf die halbe Leistung gestellt. Welche Temperatur erreicht das Wasser höchstens?', r'\(\vartheta_{\text{max}} \approx 82.5\;°\text{C}\)',
    r'<p><strong>Ansatz:</strong> Die Temperatur steigt nicht mehr, wenn der Verlust so gross ist wie die zugeführte Leistung.</p>\[ \frac{P}{2} = \frac{334.6\;\text{W}}{2} \approx 167.3\;\text{W} \]<p>Bei \(50\;\text{K}\) Unterschied zum Raum beträgt der Verlust \(133.8\;\text{W}\). Er ist proportional zum Unterschied:</p>\[ \Delta T = 50\;\text{K} \cdot \frac{167.3\;\text{W}}{133.8\;\text{W}} \]\[ \Delta T \approx 62.5\;\text{K} \]\[ \vartheta_{\text{max}} = 20\;°\text{C} + 62.5\;\text{K} \]\[ \vartheta_{\text{max}} \approx 82.5\;°\text{C} \]'
    r'<p>Mit halber Leistung kocht das Wasser nie, egal wie lange man wartet. Ein Deckel verkleinert die Verluste und hilft.</p>',
    'topf(1.2*liter*DICHTE*CW*(4.0*K)/MINUTE/2)', werte=dict(DT='62.5*K', vartheta_max='grad_c(82.5)')),
 ]),

 dict(id='z4', abschnitt='', kompetenz='5.2-2', stufe='zusatz', titel='Messen im fliessenden Strom', figur=f_durchfluss(),
  auftrag=r'Eine Flüssigkeit fliesst durch ein Rohr mit Heizdraht. Im ersten Versuch fliessen \(3.0\;\text{g}\) pro Sekunde. Damit sie um \(4.0\;\text{K}\) wärmer wird, braucht es \(35.0\;\text{W}\). Im zweiten Versuch fliessen \(6.0\;\text{g}\) pro Sekunde, und für dieselbe Erwärmung braucht es \(63.8\;\text{W}\). '
          r'Die Temperaturen im Rohr sind in beiden Versuchen dieselben. Trotz Isolation geht in beiden Versuchen gleich viel Leistung verloren.',
  werte=dict(P_1='35.0*W', P_2='63.8*W', DT='4.0*K', c='2400*J/(kg*K)', P_V='(6.2*W)'), teile=[
  t(r'Bestimme die spezifische Wärmekapazität der Flüssigkeit, ohne den Verlust zu kennen.', r'\(c \approx 2.40\;\text{kJ/(kg·K)}\)',
    r'<p><strong>Ansatz:</strong> Betrachte eine Sekunde. Die Energie erwärmt die Flüssigkeit und deckt den Verlust \(P_{\text{V}}\). Zieht man die beiden Bilanzen voneinander ab, fällt der Verlust weg.</p>\[ P_2 - P_1 = 63.8\;\text{W} - 35.0\;\text{W} = 28.8\;\text{W} \]<p>Diese \(28.8\;\text{J}\) pro Sekunde erwärmen die zusätzlichen \(3.0\;\text{g}\) um \(4.0\;\text{K}\):</p>\[ c = \frac{28.8\;\text{J}}{0.0030\;\text{kg} \cdot 4.0\;\text{K}} \]\[ c = 2400\;\text{J/(kg·K)} = 2.40\;\text{kJ/(kg·K)} \]',
    '(63.8*W - 35.0*W)/((6.0*gramm - 3.0*gramm)*(4.0*K))*s'),
  t(r'Wie gross ist der Verlust? Welchen Wert für \(c\) bekäme man, wenn man ihn im ersten Versuch vergisst?', r'\(P_{\text{V}} = 6.2\;\text{W}\), \(c_{\text{falsch}} \approx 2.92\;\text{kJ/(kg·K)}\)',
    r'<p><strong>Ansatz:</strong> Bilanz des ersten Versuchs für eine Sekunde.</p>\[ 0.0030\;\text{kg} \cdot 2400\;\text{J/(kg·K)} \cdot 4.0\;\text{K} = 28.8\;\text{J} \]\[ P_{\text{V}} = 35.0\;\text{W} - 28.8\;\text{W} = 6.2\;\text{W} \]<p>Ohne Verlust gerechnet:</p>\[ c_{\text{falsch}} = \frac{35.0\;\text{J}}{0.0030\;\text{kg} \cdot 4.0\;\text{K}} \]\[ c_{\text{falsch}} \approx 2917\;\text{J/(kg·K)} \]'
    r'<p>Das wären \(2.92\;\text{kJ/(kg·K)}\), über \(20\;\%\) zu viel. Zwei Messungen mit verschiedener Durchflussmenge sind genauer als eine.</p>',
    '(2*(35.0*W) - 63.8*W, 35.0*W/((3.0*gramm)*(4.0*K))*s)', werte=dict(c_falsch='35.0/0.012*J/(kg*K)')),
 ]),
]
