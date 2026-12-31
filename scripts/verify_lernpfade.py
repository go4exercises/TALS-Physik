#!/usr/bin/env python3
r"""Selbsttest der Lernpfade (scripts/lernpfad_*.py), im Pre-Flight aufgerufen. Gegenstück zu Mathe, hier mit Einheiten.

  1. pruefung (Python mit Einheiten, aus dem Auftrag gebildet) gegen das Resultat, das hier aus seinem LaTeX gelesen wird:
     Zahl, Rundung und Einheit.
  2. Jede Gleichung im Lösungsweg wird aus dem LaTeX nachgerechnet. Formelzeichen bekommen ihren Wert aus werte. Beide Seiten
     müssen in Zahl und Einheit übereinstimmen, gerundete Werte auf die gezeigten Stellen.
  3. Reine Angaben in werte (Zahl mal Einheit) stehen im Aufgabentext oder werden im Lösungsweg berechnet, jene in pruefung
     stehen im Aufgabentext.
  4. Kräfteskizzen: Die Summe der Kräfte ist m · a, F_G ist m · g, und die gezeichneten Pfeile haben Länge und Richtung im
     Massstab (gemessen an den Koordinaten im SVG). Verkürzte Pfeile heben sich auf. Die Ausgangsfigur zeigt keine Kraft.
     Schiefe Ebene: Die gestrichelten Komponenten geben zusammen F_G und stehen senkrecht aufeinander. Kreisbahn von oben:
     Die Kraft zeigt zum Mittelpunkt, F_G steht nicht im Bild.
  5. Teile zum Ankreuzen: Die Antwort wird ausgerechnet und mit resultat verglichen. Jede Gleitreibungszahl steht in REIBUNG,
     jede Haftreibungszahl in HAFTUNG.
  6. Umfang (UMFANG), Pflichtfelder, eindeutige ids, kein ß, kein Dezimalkomma.
Was sich nicht auswerten lässt, ist ein Fehler, sonst würde ein unlesbarer Ausdruck still als geprüft gelten.

  python3 scripts/verify_lernpfade.py [--check] [--nur p4_3] [--lose]   --lose zeigt Teile, deren Wortlaut mit der Rechnung nicht verbunden ist
  python3 scripts/verify_lernpfade.py --gegenprobe   verfälscht jede Ziffer einzeln und zeigt, was der Test nicht merkt
                                                     (nach dem Bau von Hand aufrufen, nicht im Pre-Flight)
"""
import importlib
import json
import math
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lernpfad_einheiten import EINHEIT, EINHEITEN, N, NULLPUNKT, Einheit, K, Q, Unlesbar, arccos, arcsin, arctan, cos, g, grad, h, kg, m, s, sin, tan  # noqa: E402
from lernpfade_liste import PFADE  # noqa: E402

PFLICHT = ('id', 'abschnitt', 'kompetenz', 'stufe', 'titel', 'auftrag', 'teile')
MATHE = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)
fehler, lose, zahl = [], [], dict(resultate=0, wahl=0, gleichungen=0, terme=0, angaben=0, figuren=0, pfeile=0, bilder=0)


# ── Einheiten: lernpfad_einheiten.py ──────────────────────────────────────────────────────────────
def lesbar(tex):
    r"""Grad und Prozent als Einheit schreiben, Tausender ohne Abstand: 12° wird 12\;\text{grad}, 14\,000 wird 14000; \Omega und J/(kg·K) in lesbarer Form."""
    tex = re.sub(r'\\text\{([kM])\}\s*\\Omega(?![a-zA-Z])', r'\\text{\1Ω}', tex.replace('μ', 'µ').replace(r'\bar{v}', r'v_{\text{m}}'))
    tex = re.sub(r'\\Omega(?![a-zA-Z])', r'\\text{Ω}', tex)
    tex = re.sub(r'\\text\{(\w+)/\((\w+)(?:·|\}\s*\\cdot\s*\\text\{)(\w+)\)\}', r'\\text{\1}/(\\text{\2}\\cdot\\text{\3})', tex)
    return re.sub(r'(?<=\d)\\,(?=\d{3})', '', tex).replace(r'°\text{C}', r'\;\text{gradC}').replace('°', r'\;\text{grad}').replace(r'\%', r'\text{proz}')


def einheit(t):
    zaehler, _, nenner = t.partition('/')
    if zaehler not in EINHEIT or (nenner and nenner not in EINHEIT):
        raise Unlesbar(f'Einheit «{t}»')
    return EINHEIT[zaehler] / EINHEIT[nenner] if nenner else EINHEIT[zaehler]


# ── Bewegung in kleinen Zeitschritten, unabhängig von den Formeln des Lösungswegs ─────────────────
def bremsweg(F, m, v):
    a, dt = (F / m), Q(1e-4, (0, 0, 1))
    weg = Q(0, (0, 1, 0))
    while v.v > 0:
        neu = v - a * dt
        weg, v = weg + (v + neu) * dt / 2, neu
    return weg


def endtempo(F, m, s):
    """Tempo nach der Strecke s, aus der Ruhe mit der Gesamtkraft F."""
    a, dt = (F / m).v, 1e-5
    v = weg = 0
    while weg < s.v:
        weg, v = weg + (v + a * dt / 2) * dt, v + a * dt
    return Q(v, (0, 1, -1))


def grenzwinkel(mu):
    """Halbierungssuche: Ab welchem Winkel ist der Hangabtrieb grösser als die grösste Haftreibung?"""
    a, b = 0, math.pi / 2
    for _ in range(50):
        w = (a + b) / 2
        a, b = (a, w) if math.sin(w) > mu * math.cos(w) else (w, b)
    return Q(a)


def steigung(F, m):
    """Steigung (Höhe durch waagrechte Strecke), bei der der Hangabtrieb F beträgt, aus dem rechtwinkligen Dreieck."""
    hoehe = (F / (m * g)).v                                      # je Meter Strasse
    return Q(hoehe / (1 - hoehe ** 2) ** 0.5)


def grenztempo(F, k, m):
    """Tempo, bei dem der Luftwiderstand k · v² die Kraft F aufwiegt: Der Körper wird aus der Ruhe schneller, bis nichts mehr übrig ist."""
    F, k, m, v, dt = F.v, k.v, m.v, 0, 0.02
    while F - k * v * v > 1e-7 * F:
        v += (F - k * v * v) / m * dt
    return Q(v, (0, 1, -1))


def resttempo(F, m, v, s):
    """Tempo nach der Strecke s, wenn die Kraft F den Körper aus dem Tempo v bremst."""
    a, dt, v, weg = (F / m).v, 1e-5, v.v, 0
    while weg < s.v:
        weg, v = weg + (v - a * dt / 2) * dt, v - a * dt
    return Q(v, (0, 1, -1))


def bremsstrecke(F, m, v0, v1):
    """Strecke, auf der die Kraft F den Körper vom Tempo v0 auf v1 bremst."""
    a, dt, v, weg = (F / m).v, 1e-5, v0.v, 0
    while v > v1.v:
        weg, v = weg + (v - a * dt / 2) * dt, v - a * dt
    return Q(weg, (0, 1, 0))


def grenzlast(haftend, steigung, rollt):
    """Halbierungssuche: Welche Gesamtmasse hält die Haftreibung auf der Steigung gerade noch? haftend = Haftreibungszahl mal Masse auf den Antriebsrädern."""
    w, a, b = math.atan(steigung), 0, 1e6
    for _ in range(60):
        x = (a + b) / 2
        a, b = (x, b) if x * math.sin(w) + rollt * x * math.cos(w) < haftend.v * math.cos(w) else (a, x)
    return Q(a, (1, 0, 0))


def fahrzeit(weg, a, vmax):
    """Kürzeste Zeit von Halt zu Halt: Gebremst wird, sobald der Rest gerade noch zum Anhalten reicht."""
    s, v, t, dt = weg.v, 0, 0, 1e-4
    while s > 1e-6 and (v > 0 or t < 1):
        v = max(1e-9, v - a.v * dt) if v * v / (2 * a.v) >= s else min(vmax.v, v + a.v * dt)
        if v <= 1e-9:
            break
        s, t = s - v * dt, t + dt
    return Q(t, (0, 0, 1))


def anfahrt(F, m, t):
    v, dt = Q(0, (0, 1, -1)), t / 10000
    for _ in range(10000):
        v = v + F / m * dt
    return v


def reibungszahl(v, s):
    """Halbierungssuche: Bei welcher Gleitreibungszahl ist der Bremsweg s?"""
    a, b = 0.01, 2.0
    for _ in range(18):
        mu = (a + b) / 2
        a, b = (mu, b) if bremsweg(mu * 7 * kg * g, 7 * kg, v) > s else (a, mu)
    return Q(mu)


# ── Antworten zum Ankreuzen: werden hier ausgerechnet, nicht abgeschrieben ───────────────────────
def urteil(aussage):
    return 'Richtig' if aussage else 'Falsch'


def vergleich(x, y):
    d = (x - y).v
    return 'gleich gross' if abs(d) < 1e-9 * abs(y.v) else 'grösser' if d > 0 else 'kleiner'


def tempo(f_ges):
    """Körper fährt nach rechts (positiv), f_ges ist die waagrechte Gesamtkraft."""
    v1 = 5 + (f_ges / (250 * kg)).v * 0.1
    return 'bleibt gleich schnell' if v1 == 5 else 'wird schneller' if v1 > 5 else 'wird langsamer'


def seilkraft(v0, v1):
    """Seilkraft auf 500 kg, wenn sich die Geschwindigkeit (positiv nach oben) in 1 s von v0 auf v1 ändert."""
    return 500 * kg * g + 500 * kg * (v1 - v0) / (1 * s)


def anzeige(kraft):
    return f'{kraft.v:.0f} N'


def hang_gegen():
    """Hangabtrieb und Reibung auf 900 kg bei 14°, Beispielwerte für eine Frage ohne Zahlen."""
    return 900 * kg * g * sin(14 * grad) + 600 * N


def seil_hang(a):
    """Seilkraft, wenn der Körper die Rampe mit a (in m/s²) hinauf beschleunigt wird."""
    return hang_gegen() + 900 * kg * a * m / s ** 2


def summe_null(*kraefte):
    """Heben sich die Kräfte (mit Vorzeichen) auf?"""
    v = [Q.von(k).v for k in kraefte]
    return abs(sum(v)) < 1e-9 * max(map(abs, v))


def kraftart(beruehrung, laengs=False):
    """beruehrung: '' (wirkt ohne Berührung), 'seil' oder 'flaeche'; laengs der Fläche oder senkrecht dazu."""
    return {'': 'Gewichtskraft', 'seil': 'Seilkraft', 'flaeche': 'Reibungskraft' if laengs else 'Normalkraft'}[beruehrung]


def skizze(f_ges):
    return 'Skizze 1' if f_ges.v > 0 else 'Skizze 3' if f_ges.v < 0 else 'Skizze 2'


def koffer(vor=0, links=0):
    """Wohin rollt ein freier Koffer im Wagen, der nach vor/links beschleunigt? Er behält seine Geschwindigkeit, also entgegengesetzt."""
    if not vor and not links:
        return 'gar nicht'
    return ('nach hinten' if vor > 0 else 'nach vorne') if vor else ('nach rechts' if links > 0 else 'nach links')


def gegenkraft(wer, was, wen, wohin):
    """Wechselwirkungsgesetz: Die beiden Körper tauschen die Rollen, die Richtung kehrt um."""
    wer_, wen_ = {'Schwimmerin': 'Die', 'Wasser': 'Das', 'Erde': 'Die', 'Buch': 'Das', 'Tisch': 'Der', 'Reifen': 'Der', 'Strasse': 'Die'}, {'Der': 'den', 'Die': 'die', 'Das': 'das'}
    um = {'nach oben': 'nach unten', 'nach vorne': 'nach hinten'}
    um.update({b: a for a, b in um.items()})
    return f'{wer_[wen]} {wen} {was} {wen_[wer_[wer]]} {wer} {um[wohin]}'


def haftkraft(zug, m, mu):
    """Haftreibung hält genau so stark dagegen, wie gezogen wird, bis zum Höchstwert."""
    return zug if zug < mu * m * g else mu * m * g


def reibungsart(gleitet, rollt_aus=False):
    """Gleiten die Flächen aufeinander? Wenn nicht: Wird ein freies Rad gebremst, oder haften die Flächen?"""
    return 'Gleitreibung' if gleitet else 'Rollreibung' if rollt_aus else 'Haftreibung'


def skizze_hang(bewegung, reibung):
    """bewegung: 1 hinauf, -1 hinunter, 0 Ruhe. Reibung wirkt gegen die Bewegung, in Ruhe gegen das Abrutschen, also hangaufwärts."""
    r = reibung * (-1 if bewegung > 0 else 1)
    return {1: 'Skizze 1', 0: 'Skizze 2', -1: 'Skizze 3'}[r]


def pro_minute(n):
    return n / (60 * s)


def zentri(m, v, r):
    return m * v ** 2 / r


def faktor(x):
    return {0.25: 'ein Viertel', 0.5: 'halb so gross', 1: 'gleich gross', 2: 'doppelt so gross', 4: 'viermal so gross'}[round(x.v, 9)]


def kreispfeil(was):
    """Fahrt im Gegenuhrzeigersinn, Bus bei -35°. Richtung aus zwei Orten der Bahn; Pfeile von der Fahrtrichtung aus im Uhrzeigersinn."""
    ort = lambda t: (math.cos(math.radians(-35) + t), math.sin(math.radians(-35) + t))
    d = 1e-4
    v = [b - a for a, b in zip(ort(-d), ort(d))]
    a = [x - 2 * y + z for x, y, z in zip(ort(-d), ort(0), ort(d))]
    x, y = a if was == 'F' else v                                # ohne Kraft bleibt die Geschwindigkeit
    dreh = (math.degrees(math.atan2(v[1], v[0]) - math.atan2(y, x))) % 360
    return f'Pfeil {round(dreh / 90) % 4 + 1}'


def zentripetal(beruehrung, laengs=False):
    return kraftart(beruehrung, laengs).replace('Reibungskraft', 'Haftreibung')


def staerker(F, m1, m2):
    a1, a2 = (F / m1).v, (F / m2).v
    return 'beide gleich stark' if a1 == a2 else 'Person 1' if a1 > a2 else 'Person 2'


NAMEN = dict(EINHEITEN, sin=sin, cos=cos, tan=tan, arcsin=arcsin, arctan=arctan, arccos=arccos, pi=math.pi, grad_c=lambda x: Q(x + NULLPUNKT, K.d), grad=grad, endtempo=endtempo, grenzwinkel=grenzwinkel, steigung=steigung,
             grenztempo=grenztempo, resttempo=resttempo, bremsstrecke=bremsstrecke, grenzlast=grenzlast, fahrzeit=fahrzeit, anzeige=anzeige, seil_hang=seil_hang, hang_gegen=hang_gegen,
             skizze_hang=skizze_hang, pro_minute=pro_minute, zentri=zentri, faktor=faktor, kreispfeil=kreispfeil, zentripetal=zentripetal, summe_null=summe_null, kraftart=kraftart, skizze=skizze, koffer=koffer, gegenkraft=gegenkraft, haftkraft=haftkraft, reibungsart=reibungsart, staerker=staerker,
             urteil=urteil, vergleich=vergleich, tempo=tempo, seilkraft=seilkraft, g=g, bremsweg=bremsweg, anfahrt=anfahrt, reibungszahl=reibungszahl)


# ── LaTeX lesen ───────────────────────────────────────────────────────────────────────────────────
GROESSE = r'(?P<delta>\\Delta\s*)?(?P<buchst>\\mu(?![a-zA-Z])|\\rho(?![a-zA-Z])|\\alpha(?![a-zA-Z])|\\omega(?![a-zA-Z])|\\eta(?![a-zA-Z])|\\beta(?![a-zA-Z])|\\gamma(?![a-zA-Z])|\\lambda(?![a-zA-Z])|\\vartheta(?![a-zA-Z])|\\pi(?![a-zA-Z])|[a-zA-Z])(?:_(?:\{\\text\{(?P<i1>[\w,]+)\}\}|\{(?P<i2>\w+)\}|(?P<i3>\w)))?'
TOKEN = re.compile(r'(?P<befehl>\\cdot|\\frac|\\sqrt|\\(?:sin|cos|tan|arctan|arcsin|arccos)(?![a-z]))|\\text\{(?P<einh>[\w/]+)\}(?:\^(?P<hoch>\d))?|' + GROESSE + r'|\d+(?:\.\d+)?|[-+()^{}/]')


def zerlege(tex):
    r"""Tokens; @m/s^2@ ist eine Einheit (\text{m/s}^2 meint m/s²: der Exponent gehört zur letzten Einheit), #F_G# eine Grösse."""
    x = re.sub(r'\\left|\\right|\\[,;!]', ' ', tex)
    tok, i = [], 0
    while i < len(x):
        if x[i].isspace():
            i += 1
            continue
        k = TOKEN.match(x, i)
        if not k:
            raise Unlesbar(x[i:i + 16])
        if k.group('einh'):
            tok.append(f"@{k.group('einh')}^{k.group('hoch') or 1}@")
        elif k.group('buchst'):
            index = (k.group('i1') or '').replace(',', '') or k.group('i2') or k.group('i3')
            tok.append('#' + ('D' if k.group('delta') else '') + k.group('buchst').strip('\\') + ('_' + index if index else '') + '#')
        else:
            tok.append(k.group(0))
        i = k.end()
    # 20 °C ist eine Temperatur, keine Differenz: gleich in Kelvin umrechnen, ein Vorzeichen davor gehört zur Zahl
    while '@gradC^1@' in tok:
        i = tok.index('@gradC^1@')
        minus = i > 1 and tok[i - 2] == '-' and (i == 2 or tok[i - 3] in ('(', '{'))
        tok[i - 1 - minus:i + 1] = [f"{(-1 if minus else 1) * float(tok[i - 1]) + NULLPUNKT}", '@K^1@']
    return tok


class Leser:
    def __init__(self, tok, env):
        self.t, self.i, self.env = tok, 0, env

    def da(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def nimm(self, was=None):
        x = self.da()
        if x is None or (was and x != was):
            raise Unlesbar(f'{was or "Ausdruck"} erwartet, da ist {x}')
        self.i += 1
        return x

    def summe(self):
        v = -self.produkt() if self.da() == '-' and self.nimm() else self.produkt()
        while self.da() in ('+', '-'):
            v = v + self.produkt() if self.nimm() == '+' else v - self.produkt()
        return v

    def produkt(self):
        v = self.potenz()
        while True:
            x = self.da()
            if x == '\\cdot':
                self.nimm()
                v = v * self.potenz()
            elif x and x[0] == '@':                              # nur Zahl mal Einheit steht ohne Malpunkt
                v = v * self.potenz()
            elif x == '/' and (self.t[self.i + 1:self.i + 2] or ' ')[0][0] == '@':      # \text{m}^3/\text{s}
                self.nimm()
                v = v / self.potenz()
            elif x == '/' and self.t[self.i + 1:self.i + 2] == ['('] and self.t[self.i + 2][0] == '@':      # \text{J}/(\text{kg}\cdot\text{K})
                self.nimm()
                v = v / self.grund()
            elif x and (x in ('(', '\\frac', '\\sin', '\\cos', '\\tan') or x[0] in '#0123456789'):
                raise Unlesbar(f'Malpunkt fehlt vor {x}')
            else:
                return v

    def potenz(self):
        v = self.grund()
        if self.da() == '^':
            self.nimm()
            v = v ** self.gruppe()
        return v

    def gruppe(self):
        if self.da() != '{':
            return Q(float(self.nimm()))
        self.nimm()
        v = self.summe()
        self.nimm('}')
        return v

    def grund(self):
        x = self.nimm()
        if x[0].isdigit():
            return Q(float(x))
        if x[0] == '@':
            name, _, n = x.strip('@').partition('^')
            a, _, b = name.partition('/')
            return einheit(a) / einheit(b) ** int(n) if b else einheit(a) ** int(n)
        if x[0] == '#':
            if x.strip('#') not in self.env:
                raise Unlesbar(f'Grösse {x.strip("#")} fehlt in werte')
            return self.env[x.strip('#')]
        if x == '(':
            v = self.summe()
            self.nimm(')')
            return v
        if x == '\\frac':
            z = self.gruppe()
            return z / self.gruppe()
        if x[1:] in ('sin', 'cos', 'tan', 'arcsin', 'arctan', 'arccos'):   # das Argument ist ein Zeichen, eine Klammer oder eine Gradzahl
            v = self.grund()
            if self.da() and self.da()[0] == '@':
                v = v * self.grund()
            return NAMEN[x[1:]](v)
        if x == '\\sqrt':
            return self.gruppe() ** 0.5
        raise Unlesbar(x)


def wert(tex, env):
    leser = Leser(zerlege(tex), env)
    v = leser.summe()
    if leser.da() is not None:
        raise Unlesbar(f'Rest ab {leser.da()}')
    return v


# ── Vergleichen ───────────────────────────────────────────────────────────────────────────────────
REL = re.compile(r'(\\approx|\\lt(?![a-z])|\\gt(?![a-z])|=)')


_U = r'\\text\{\w+\}(?:\^\d)?'
_UP = _U + r'(?:\s*\\cdot\s*' + _U + ')*'
EINH = r'(?:\\text\{\w+/\w+\}(?:\^\d)?|' + _UP + r'(?:/' + _U + r'|/\(' + _UP + r'\))?)'                   # m/s², Ω·mm²/m, J/(kg·K)
ZAHL_EINHEIT = r'\d+(?:\.\d+)?(?:\s*\\cdot 10\^\{-?\d+\})?\s*\\;\s*' + EINH


def rundung(tex):
    """Halbe Einheit der letzten gezeigten Stelle in SI, None bei einem Term."""
    k = re.fullmatch(r'\s*-?(\d+(?:\.(\d+))?)\s*(?:\\cdot 10\^\{(-?\d+)\})?\s*(?:\\;\s*)*(' + EINH + r')?\s*', tex)
    if not k:
        return None
    faktor = 1 if not k.group(4) or 'gradC' in k.group(4) else wert('1' + k.group(4), {}).v
    return 0.5000001 * 10 ** (int(k.group(3) or 0) - len(k.group(2) or '')) * faktor


def kette(tex, env):
    """a = b \\approx c: jedes Glied gegen das erste; gibt die Zahl der Vergleiche zurück oder wirft."""
    teile = REL.split(tex)
    glieder, zeichen = teile[0::2], teile[1::2]
    werte = [wert(x, env) for x in glieder]
    for z, tex_i, v in zip(zeichen, glieder[1:], werte[1:]):
        erst = werte[0]
        erst._gleich(v, tex.strip())
        # Ein eingesetzter gerundeter Zwischenwert verschiebt das Ergebnis um höchstens 0.15 %
        tol = 1.5e-3 * max(abs(erst.v), abs(v.v)) if re.search(r'\d', tex_i) else 1e-9 * max(abs(erst.v), abs(v.v))
        if z == '\\approx':
            r = rundung(tex_i)
            if r is None:
                raise Unlesbar('nach \\approx steht kein Zahlenwert')
            tol = r
        if z == '\\lt' and not erst < v or z == '\\gt' and not erst > v or z in ('=', '\\approx') and abs(erst.v - v.v) > tol + 1e-12:
            raise ValueError(f'{tex.strip()} stimmt nicht: {erst} gegen {v}')
    return len(zeichen)


def formeln(t):
    return [a or b for a, b in MATHE.findall(t)]


hilfen = {}                                                      # HILFEN der gerade geprüften Datendatei


_E = '(?:' + '|'.join(sorted([*EINHEITEN, 'grad'], key=len, reverse=True)) + r')(?:\*\*\d)?'
_EP = _E + r'(?:\*' + _E + r'(?![\w(]))*'
PY_ANGABE = re.compile(r'(?<![\w.])\d+(?:\.\d+)?(?:e-?\d+)?\*' + _EP + r'(?:/' + _E + r'(?!\w)|/\(' + _EP + r'\))?(?![\w(])')


def rechne(ausdruck):
    return eval(ausdruck, {**NAMEN, **hilfen})


# ── Figuren ───────────────────────────────────────────────────────────────────────────────────────
KOMP = re.compile(r'<g data-komp="(\w+)" data-n="([^"]+)" data-kurz="(\d)">(.*?)</g>', re.S)
PFEIL = re.compile(r'<g data-kraft="(\w+)" data-n="([^"]+)" data-px="[^"]+" data-kurz="(\d)">(.*?)</g>', re.S)


def figur_pruefen(f, wo):
    """Jede Figur mit Messwerten wird nachgemessen; gibt die Kräfte der Kräfteskizze zurück."""
    zahl['bilder'] += 1
    for marke, pruefer in (('data-masse', kraefteskizze), ('data-hebel', hebelbild), ('data-vektoren', vektorbild), ('data-bilanz', bilanzbild), ('data-fluss', flussbild), ('data-schaltung', schaltbild), ('data-welle', wellenbild), ('data-bahn', bahnbild)):
        if marke in f:
            return pruefer(f, wo)
    if not any(x in f for x in ('data-vt', 'data-graph', 'data-ohne-mass')):
        fehler.append(f'{wo}: Figur der Lösung ohne Messwerte (graph, bilanz, hebel, …; sonst data-ohne-mass="1")')
    return {}


def melder(wo):
    return lambda t: fehler.append(f'{wo} Figur: {t}')


def gemessen(innen):
    """Pfeil, so wie er gezeichnet ist: Fuss der ersten Schaftlinie und Spitze des Dreiecks."""
    x1, y1 = map(float, re.search(r'<line x1="([^"]+)" y1="([^"]+)"[^>]+stroke-width="(?:1\.6|1\.8|2|2\.6|3|4)"', innen).groups())
    x2, y2 = map(float, re.search(r'points="([^ ]+) ', innen).group(1).split(','))
    return x1, y1, x2, y2


def hebelbild(f, wo):
    """Kräfte an einem Balken: Pfeile massstäblich, Angriffspunkte an der richtigen Stelle, Summe der Momente null (und der Kräfte, wenn alle da sind)."""
    zahl['figuren'] += 1
    melde = melder(wo)
    pxn, pxm, dreh, alle, gleich = map(float, re.search(r'data-hebel="([^"]+)"', f).group(1).split(';'))
    fx = fy = moment = gross = 0
    for name, daten, innen in re.findall(r'<g data-last="([^"]+)" data-n="([^"]+)"><g>(.*?)</g>', f, re.S):
        zahl['pfeile'] += 1
        ort, kx, ky = map(float, daten.split(';'))
        x1, y1, x2, y2 = gemessen(innen)
        if abs(x1 - ort * pxm) > 0.2:
            melde(f'{name} greift nicht bei {ort} m an')
        if math.hypot(x2 - x1 - kx * pxn, y2 - y1 + ky * pxn) > 0.4:
            melde(f'{name}: Pfeil {x2 - x1:.1f}, {y1 - y2:.1f} statt {kx * pxn:.1f}, {ky * pxn:.1f} Bildpunkte')
        if math.hypot(x2 - x1, y2 - y1) < 7:
            melde(f'{name} ist kaum sichtbar')
        fx, fy, moment, gross = fx + kx, fy + ky, moment + (ort - dreh) * ky, max(gross, math.hypot(kx, ky))
    spann = float(re.search(r'data-spann="([^"]+)"', f).group(1))
    if gleich and abs(moment) > 2e-3 * gross * spann:
        melde(f'Summe der Momente ist {moment:.4g} N·m statt null')
    if alle and math.hypot(fx, fy) > 2e-3 * gross:
        melde(f'Summe der Kräfte ist {fx:.4g}, {fy:.4g} N statt null')
    return {}


def vektorbild(f, wo):
    """Vektoren von einem Punkt aus oder aneinandergehängt: Länge und Richtung im Massstab, die Resultierende ist die Summe der übrigen."""
    zahl['figuren'] += 1
    melde = melder(wo)
    px, resu = re.search(r'data-vektoren="([^";]+);(\w*)"', f).groups()
    px, summe, res = float(px), [0, 0], None
    for name, n, art, innen in re.findall(r'<g data-vek="([^"]+)" data-n="([^"]+)" data-art="(\w+)">(?:<g>)?(.*?)</g>', f, re.S):
        zahl['pfeile'] += 1
        kx, ky = map(float, n.split(';'))
        x1, y1, x2, y2 = gemessen(innen)
        if math.hypot(x2 - x1 - kx * px, y2 - y1 + ky * px) > 0.4:
            melde(f'{name}: Pfeil {x2 - x1:.1f}, {y1 - y2:.1f} statt {kx * px:.1f}, {ky * px:.1f} Bildpunkte')
        if art == 'kraft':
            summe = [summe[0] + kx, summe[1] + ky]
        elif art == 'res':
            res = (kx, ky)
    gross = max(map(abs, summe + [1e-9]))
    if resu == 'null' and math.hypot(*summe) > 1e-2 * float(re.search(r'data-gross="([^"]+)"', f).group(1)):
        melde(f'Summe {summe} ist nicht null')
    if resu == 'summe' and (res is None or math.hypot(res[0] - summe[0], res[1] - summe[1]) > 5e-3 * gross):
        melde(f'Resultierende {res} ist nicht die Summe {summe}')
    return {}


def bilanzbild(f, wo):
    """Energiebalken: Höhe im Massstab, und alle Säulen sind gleich hoch (Energieerhaltung, auch mit Motor und Reibung)."""
    zahl['figuren'] += 1
    melde = melder(wo)
    px, gleich = map(float, re.search(r'data-bilanz="([^"]+)"', f).group(1).split(';'))
    summen = {}
    for saeule, wert_, hoehe in re.findall(r'<rect[^>]* data-saeule="(\d+)" data-j="([^"]+)" data-h="([^"]+)"', f):
        summen[saeule] = summen.get(saeule, 0) + float(wert_)
        if abs(float(wert_) * px - float(hoehe)) > 0.1:
            melde(f'Balken {float(wert_):.4g} J ist {hoehe} statt {float(wert_) * px:.1f} Bildpunkte hoch')
    if gleich and max(summen.values()) - min(summen.values()) > 3e-3 * max(summen.values()):
        melde(f'die Säulen sind verschieden hoch: {summen}')
    return {}


def flussbild(f, wo):
    """Energieflussbild: Breite im Massstab, was hineingeht, kommt heraus."""
    zahl['figuren'] += 1
    melde = melder(wo)
    ein, *aus = [(float(a), float(b)) for a, b in re.findall(r'data-strom="([^"]+)" data-breit="([^"]+)"', f)]
    if abs(ein[0] - sum(a for a, _ in aus)) > 2e-3 * ein[0]:
        melde(f'{ein[0]:.4g} hinein, {sum(a for a, _ in aus):.4g} hinaus')
    if any(abs(b / a - ein[1] / ein[0]) > 0.02 * ein[1] / ein[0] for a, b in aus):
        melde('ein Strom ist nicht im Massstab gezeichnet')
    return {}


def schaltbild(f, wo):
    """Schaltung: an jedem Bauteil gilt U = R · I, in Reihe fliesst derselbe Strom, parallel liegt dieselbe Spannung, die Quelle gibt alle Leistung ab."""
    zahl['figuren'] += 1
    melde = melder(wo)
    d = json.loads(re.search(r"data-schaltung='([^']+)'", f).group(1))
    gleich, leistung, werte = lambda x, y: abs(x - y) <= 1e-6 * max(abs(x), abs(y), 1e-9), [], {}

    def geh(k):                                                  # gibt (Spannung, Strom) des Zweigs zurück
        if 'teile' not in k:
            if k['R'] is not None and not gleich(k['U'], k['R'] * k['I']) or k['R'] is None and k['I']:
                melde(f"{k['name']}: {k['U']:.4g} V, {k['R']} Ω, {k['I']:.4g} A passen nicht zusammen")
            leistung.append(k['U'] * k['I'])
            if k['name']:
                werte.update({f"{b}_{k['name']}": (k[b],) for b in 'RUI' if k[b]})
            return k['U'], k['I']
        paare = [geh(x) for x in k['teile']]
        fest, summe = (1, 0) if k['art'] == 'reihe' else (0, 1)
        if any(not gleich(p[fest], paare[0][fest]) for p in paare):
            melde(f"{k['art']}: {paare} (Spannung, Strom)")
        return (sum(p[0] for p in paare), paare[0][1]) if summe == 0 else (paare[0][0], sum(p[1] for p in paare))
    U, I = geh(d['baum'])
    if not gleich(U, d['U']) or not gleich(sum(leistung), U * I):
        melde(f"Quelle {d['U']} V, Bauteile zusammen {U:.4g} V und {sum(leistung):.4g} W")
    werte.update({'I_ges': (I,), 'R_ges': (U / I,)} if I else {})
    for art, soll, schrift in re.findall(r'data-mess="(\w+);([^"]+)"[^>]*>(.*?)</text>', f):     # angeschriebene Werte
        q, w = re.search(r'([\d.]+) (\S+)$', re.sub('<[^>]+>', '', schrift)).groups()
        if abs(float(q) * EINHEIT[w].v - float(soll)) > 0.006 * float(soll):
            melde(f'{art}: angeschrieben {q} {w}, gerechnet {soll}')
    return werte if d['ganz'] else {}


def wellenbild(f, wo):
    """Sinuslinien: Amplitude und Wellenlänge (oder Periode) an der gezeichneten Linie gemessen."""
    zahl['figuren'] += 1
    melde = melder(wo)
    px, py, einheit_x = re.search(r'data-welle="([^"]+)"', f).group(1).split(';')
    px, py, werte = float(px), float(py), {}
    linien = re.findall(r'<polyline points="([^"]+)"[^>]* data-sinus="([^"]+)"', f)
    for zug, daten in linien:
        ampl, periode, phase, von, bis = map(float, daten.split(';'))
        punkte = [tuple(map(float, p.split(','))) for p in zug.split()]
        if any(abs(-y / py - ampl * math.sin(2 * math.pi * x / px / periode + math.radians(phase))) > 0.03 * ampl for x, y in punkte):
            melde('die Linie ist keine Sinuslinie mit den angegebenen Werten')
        null = [x1 + (x2 - x1) * y1 / (y1 - y2) for (x1, y1), (x2, y2) in zip(punkte, punkte[1:]) if y1 * y2 < 0]
        if len(null) > 2 and abs((null[2] - null[0]) / px - periode) > 0.02 * periode:
            melde(f'Abstand gleicher Durchgänge {(null[2] - null[0]) / px:.4g} statt {periode}')
        werte['T' if einheit_x in ('s', 'ms', 'µs') else 'lambda'] = (periode * EINHEIT[einheit_x].v,)
    return werte if len(linien) == 1 else {}


def bahnbild(f, wo):
    """Bahnkurve eines Wurfs: Punkte in gleich grossen Zeitschritten nachgerechnet, Geschwindigkeitspfeile im Massstab."""
    zahl['figuren'] += 1
    melde = melder(wo)
    vx, vy, h0, px, pv, dt = map(float, re.search(r'data-bahn="([^"]+)"', f).group(1).split(';'))
    x, y, v = 0, h0, vy
    punkte = [tuple(map(float, p.split(','))) for p in re.search(r'<polyline points="([^"]+)"[^>]* data-kurve="1"', f).group(1).split()]
    for qx, qy in punkte:
        if math.hypot(qx - x * px, qy + y * px) > 0.6:
            melde(f'Bahnpunkt {qx / px:.3g}, {-qy / px:.3g} statt {x:.3g}, {y:.3g} m')
            break
        x, y, v = x + vx * dt, y + (v - g.v * dt / 2) * dt, v - g.v * dt
    for name, t, a, b, innen in re.findall(r'<g data-tempo="([^";]+);([^";]+)" data-n="([^";]+);([^"]+)">(?:<g>)?(.*?)</g>', f, re.S):
        zahl['pfeile'] += 1
        a, b, t = float(a), float(b), float(t)
        x1, y1, x2, y2 = gemessen(innen)
        if math.hypot(x2 - x1 - a * pv, y2 - y1 + b * pv) > 0.4 or math.hypot(x1 - vx * t * px, y1 + (h0 + vy * t - g.v * t * t / 2) * px) > 0.6:
            melde(f'Pfeil {name} bei t = {t} s stimmt nicht')
        if abs(a - (0 if name == 'vy' else vx)) > 1e-3 or abs(b - (0 if name == 'vx' else vy - g.v * t)) > 1e-3:
            melde(f'{name} bei t = {t} s ist {a}, {b} m/s')
    return {}


ALIAS = {'F_Auf': 'F_A'}                                         # Name der Kraft im Text, wenn er vom Kurznamen der Figur abweicht


def kraefteskizze(f, wo):
    mit_ges, oben = 'data-ges="0"' not in f, 'data-oben="1"' in f
    melde = lambda t: fehler.append(f'{wo} Kräfteskizze: {t}')
    zahl['figuren'] += 1
    masse = float(re.search(r'data-masse="([^"]+)"', f).group(1))
    ax, ay = map(float, re.search(r'data-a="([^"]+)"', f).group(1).split(';'))
    pxn = float(re.search(r'data-pxn="([^"]+)"', f).group(1))
    x0, y0, breite, hoehe = map(float, re.search(r'viewBox="([^"]+)"', f).group(1).split())
    summe, bild, kurz, kraefte = [0, 0], [0, 0], [0, 0], {}
    for name, n, ist_kurz, innen in PFEIL.findall(f):
        zahl['pfeile'] += 1
        fx, fy = map(float, n.split(';'))
        kraefte[name] = (fx, fy)
        # Vom Fusspunkt der ersten Schaftlinie bis zur Spitze des Dreiecks, so wie es gezeichnet ist
        schaft = [tuple(map(float, l)) for l in re.findall(r'<line x1="([^"]+)" y1="([^"]+)" x2="([^"]+)" y2="([^"]+)" stroke="[^"]+" stroke-width="(?:1\.8|2\.6|4)"', innen)]
        sx, sy = map(float, re.search(r'points="([^ ]+) ', innen).group(1).split(','))
        dx, dy = sx - schaft[0][0], sy - schaft[0][1]
        if not (x0 <= sx <= x0 + breite and y0 <= sy <= y0 + hoehe):
            melde(f'{name} ragt aus dem Bild')
        if abs(fx * dy + fy * dx) > 0.02 * math.hypot(fx, fy) * math.hypot(dx, dy) or fx * dx - fy * dy <= 0:
            melde(f'{name} zeigt in die falsche Richtung')
        if ist_kurz == '1':
            kurz[0] += fx
            kurz[1] += fy
        elif abs(math.hypot(dx, dy) - math.hypot(fx, fy) * pxn) > 0.2:
            melde(f'{name}: {math.hypot(dx, dy):.1f} statt {math.hypot(fx, fy) * pxn:.1f} Bildpunkte')
        if math.hypot(dx, dy) < 7:
            melde(f'{name} ist mit {math.hypot(dx, dy):.1f} Bildpunkten kaum sichtbar')
        if name == 'F_ges':
            ges = (dx, -dy)
        else:
            summe[0] += fx
            summe[1] += fy
            if ist_kurz == '0':
                bild[0] += dx
                bild[1] -= dy
    gross = max(math.hypot(*k) for k in kraefte.values())
    if not oben and 'F_G' not in kraefte:
        summe[1] -= masse * 9.81
        kurz = [0, 0]
    if math.hypot(summe[0] - masse * ax, summe[1] - masse * ay) > 1e-3 * gross:
        melde(f'Summe {summe} ist nicht m · a = {(masse * ax, masse * ay)}')
    if oben:                                                     # Körper auf der Kreisbahn um (0, 0): Kraft und Ort sind entgegengesetzt
        (fx, fy), (kx, ky) = summe, map(float, re.search(r'<circle cx="([^"]+)" cy="([^"]+)" r="3" fill="#(?!1c1a17)', f).groups())
        if abs(fx * ky + fy * kx) > 0.01 * math.hypot(fx, fy) * math.hypot(kx, ky) or fx * kx - fy * ky >= 0:
            melde('die Kraft zeigt nicht zum Mittelpunkt')
    elif 'F_G' not in kraefte:                                   # am Hang verkürzt gezeichnet: Die Komponenten vertreten F_G
        if 'data-komp' not in f:
            melde('F_G fehlt')
    elif abs(kraefte['F_G'][1] + masse * 9.81) > 1e-3 * gross or kraefte['F_G'][0]:
        melde('F_G ist nicht m · g nach unten')
    komp = {}
    for name, n, kurz_, innen in KOMP.findall(f):
        zahl['pfeile'] += 1
        komp[name] = tuple(map(float, n.split(';')))
        sx, sy = map(float, re.search(r'points="([^ ]+) ', innen).group(1).split(','))
        q = math.hypot(sx, sy) / math.hypot(*komp[name]) if kurz_ == '1' else pxn
        if name == 'F_H' and 'F_G' not in kraefte:               # verkürzte Skizze: F_H steht statt F_G im Bild und gehört zur Summe
            bild[0] += sx
            bild[1] -= sy
        if math.hypot(sx - komp[name][0] * q, sy + komp[name][1] * q) > 0.2:
            melde(f'Komponente {name} ist falsch gezeichnet')
    if komp:
        (hx, hy), (qx, qy) = komp['F_H'], komp['F_Gs']
        nx, ny = kraefte['F_N']
        if math.hypot(hx + qx, hy + qy + masse * 9.81) > 1e-3 * gross or abs(hx * qx + hy * qy) > 1e-3 * gross ** 2 or math.hypot(nx + qx, ny + qy) > 1e-3 * gross:
            melde('die Komponenten passen nicht zu F_G und F_N')
        kraefte['F_H'] = komp['F_H']
    if math.hypot(*kurz) > 1e-6 * gross:
        melde('verkürzt gezeichnete Kräfte heben sich nicht auf')
    if mit_ges and ('F_ges' in kraefte) != (math.hypot(ax, ay) > 1e-9):
        melde('F_ges gehört genau dann ins Bild, wenn der Körper beschleunigt')
    if 'F_ges' in kraefte and math.hypot(ges[0] - bild[0], ges[1] - bild[1]) > 0.4:
        melde('der Pfeil F_ges ist nicht die Summe der gezeichneten Pfeile')
    return kraefte


def liste(f):
    return f if isinstance(f, list) else [f] if f else []


# ── Eine Teilaufgabe ──────────────────────────────────────────────────────────────────────────────
def teil_pruefen(a, wo, t, erster):
    melde = lambda x: fehler.append(f'{wo}: {x}')
    quelle = {**a.get('werte', {}), **t.get('werte', {})}
    env = {k: Q.von(rechne(v)) for k, v in quelle.items()}
    env.update(g=g, pi=Q(math.pi))

    # 1. Resultat
    zahl['resultate'] += 1
    soll = rechne(t['pruefung'])
    if 'wahl' in t:
        zahl['wahl'] += 1
        if len(set(t['wahl'])) < 2 or t['resultat'] not in t['wahl'] or soll != t['resultat']:
            melde(f'Antwort «{t["resultat"]}», ausgerechnet «{soll}», zur Wahl stehen {t["wahl"]}')
        soll = ()
    res = [] if 'wahl' in t else formeln(t['resultat'])
    if 'wahl' not in t and all(x is None or isinstance(x, bool) for x in (soll if isinstance(soll, tuple) else (soll,))):
        lose.append(f"{wo}: {t['resultat']}")                    # der Wortlaut ist mit der Rechnung nicht verbunden: selber lesen
    i = 0
    for x in soll if isinstance(soll, tuple) else (soll,):
        if isinstance(x, bool):
            if not x:
                melde('Bedingung in pruefung nicht erfüllt')
            continue
        if i >= len(res):
            melde(f'pruefung verlangt {i + 1} Zahlen, das Resultat hat {len(res)} Formeln')
            break
        letzt = REL.split(res[i])[-1]
        i += 1
        if x is None:
            continue
        x, v = Q.von(x), wert(letzt, env)
        x._gleich(v, 'Resultat')
        if abs(v.v - x.v) > (rundung(letzt) or 1e-3 * abs(x.v)):
            melde(f'Resultat {letzt.strip()} = {v}, pruefung = {x}')
        ziffern = re.match(r'\s*-?0*\.?0*(\d[\d.]*)', letzt)
        if rundung(letzt) and ziffern and len(ziffern.group(1).replace('.', '')) not in (2, 3) and not re.search(r'\d00\b', letzt) and not t.get('genau'):
            melde(f'Resultat {letzt.strip()} hat nicht 2 oder 3 signifikante Ziffern')

    # 2. alle Gleichungen, dazu einzelne Zahlen und Terme (sie müssen lesbar sein)
    for name, q in (('Resultat', t['resultat']), ('Lösung', t['loesung'])):
        for f in formeln(q):
            n = kette(f, env) if REL.search(f) else 0
            if not n and not re.fullmatch(GROESSE, f.strip()):            # ein Formelzeichen allein ist nichts zum Rechnen
                wert(f, env)
                zahl['terme'] += 1
            zahl['gleichungen'] += n

    # 3. Angaben
    text = a['auftrag'] + t['text']
    for k, v in quelle.items():
        if (re.fullmatch(r'-?[\d.]+(?:\*[\w/*]+)?', v) or re.fullmatch(r'grad_c\(-?[\d.]+\)', v)) and not v.startswith('0*') and not v.endswith('*g'):
            z = v.split('*')[0].lstrip('-')
            soll_v = Q.von(rechne(v))
            zahl['angaben'] += 1
            ganz = text + t['loesung']
            zahlen = re.findall(ZAHL_EINHEIT + r'|\d+(?:\.\d+)?', ganz)
            glieder = [x for f in formeln(ganz) for x in REL.split(f)[0::2]]
            gefunden = False
            for x in zahlen + glieder:
                try:
                    w = wert(x, {})
                except (Unlesbar, Einheit):
                    continue
                gefunden |= w.d == soll_v.d and abs(abs(w.v) - abs(soll_v.v)) <= 1e-6 * abs(soll_v.v)
            if not gefunden and k not in a.get('probe', ()):
                melde(f'{k} = {z}: steht weder im Auftrag noch im Lösungsweg')

    # 3b. Die pruefung rechnet mit den Zahlen der Aufgabenstellung (abgelesene Werte stehen im Diagramm)
    # Fragen zum Ankreuzen ohne Zahlen rechnen mit Beispielwerten
    if ('wahl' not in t or a.get('kraefte_gegeben') is True) and not any('data-vt' in f or 'data-graph' in f for f in liste(a.get('figur'))):
        da = [wert(x, {}) for x in re.findall(ZAHL_EINHEIT, a['auftrag'] + ''.join(x['text'] for x in a['teile']))]
        da += [Q.von(rechne(quelle[k])) for k in a.get('probe', ()) if k in quelle]      # Buchstaben der Aufgabe: Beispielwerte
        for x in PY_ANGABE.findall(t['pruefung']):
            q = Q.von(rechne(x))
            if '*' in x.split('*', 1)[1]:                        # Einheitenprodukt (Ω·mm²/m) oder Zahl mal Einheit mal weitere Einheit
                einzeln = Q.von(rechne(re.match(r'[^*]+\*' + _E, x).group(0)))
                q = einzeln if any(w.d == einzeln.d and abs(w.v - einzeln.v) <= 1e-9 * w.v for w in da) else q
            if q.v and not (x.endswith('*kg') and 'm' in a.get('probe', ())) and not any(w.d == q.d and abs(w.v - q.v) <= 1e-9 * w.v for w in da):
                melde(f'pruefung: {x} steht nicht im Auftrag')

    # 4. Figuren
    if a.get('skizze', True) and erster and not t.get('figur_loesung'):
        melde('der erste Teil braucht eine Kräfteskizze')
    if a.get('skizze', True) and not t.get('figur_loesung') and not re.search(r'Kräfte(skizze)? (sind|sieht|dieselben)', t['loesung']):
        melde('ohne Kräfteskizze muss stehen, dass die Kräfte dieselben sind')
    for f in liste(t.get('figur_loesung')):
        kraefte = figur_pruefen(f, wo)
        if len(liste(t['figur_loesung'])) == 1:
            for name, k in ((ALIAS.get(n, n), k) for n, k in kraefte.items()):
                if name in env and abs(math.hypot(*k) - abs(env[name].v)) > 1e-3 * math.hypot(*k):
                    melde(f'{name}: Figur {math.hypot(*k):.4g} (SI), Rechnung {env[name]}')
            # Zeigt eine Kraft verkehrt herum, stimmt ihr Betrag, aber nicht die Summe
            if 'a' in env and 'm' in env and 'F_G' in kraefte:
                summe, ma = math.hypot(*map(sum, zip(*(k for n, k in kraefte.items() if n not in ('F_ges', 'F_H', 'F_Gs'))))), abs(env['m'].v * env['a'].v)
                if abs(summe - ma) > 0.005 * max(math.hypot(*k) for k in kraefte.values()):
                    melde(f'Summe der gezeichneten Kräfte {summe:.1f} N, m · a = {ma:.1f} N')


def lade(pfad):
    """Datendatei; ohne Angabe bei der Aufgabe gilt SKIZZE der Datei (braucht jede Aufgabe eine Kräfteskizze?)."""
    modul = importlib.import_module('lernpfad_' + pfad)
    hilfen.clear()
    hilfen.update(getattr(modul, 'HILFEN', {}))
    for a in modul.AUFGABEN:
        a.setdefault('skizze', getattr(modul, 'SKIZZE', True))
    return modul


def gegen_aufgabe(auftrag):
    """Eine Aufgabe der Gegenprobe: (Zahl der Ziffern, nicht gemerkte Stellen)."""
    pfad, feld, nr = auftrag
    a, n, still = lade(pfad).AUFGABEN[nr], 0, []
    ohne = {**a, 'auftrag': lesbar(a['auftrag']), 'skizze': False, 'teile': [{**t, **{k: lesbar(t[k]) for k in ('text', 'resultat', 'loesung')}} for t in a['teile']]}
    for i, t in enumerate(ohne['teile']):
        t.pop('figur_loesung', None)
        s = t[feld]
        formel = [m.span() for m in MATHE.finditer(s)]
        for m in re.finditer(r'\d', s):
            if not any(x <= m.start() < y for x, y in formel):
                continue
            n += 1
            fehler.clear()
            falsch = {**t, feld: s[:m.start()] + str((int(m.group()) + 1) % 10) + s[m.end():]}
            teile = [*ohne['teile'][:i], falsch, *ohne['teile'][i + 1:]]
            try:
                teil_pruefen({**ohne, 'teile': teile}, pfad, falsch, i == 0)
            except Exception:                                    # nicht mehr auswertbar: ebenfalls gemerkt
                continue
            if not fehler:
                still.append(f"{a['id']}{'abcdefghij'[i]}: …{s[max(0, m.start() - 22):m.start()]}>{m.group()}<{s[m.end():m.end() + 12]}…")
    return n, still


def gegenprobe(pfade):
    """Jede Ziffer in den Formeln um 1 erhöhen: Merkt der Selbsttest es nicht, prüft er diese Stelle nicht. Figuren bleiben weg."""
    with ProcessPoolExecutor(max_workers=min(8, os.cpu_count() or 1)) as pool:
        for pfad in pfade:
            for feld in ('resultat', 'loesung', 'text'):
                auftraege = [(pfad, feld, nr) for nr in range(len(lade(pfad).AUFGABEN))]
                teile = list(pool.map(gegen_aufgabe, auftraege))
                still = [x for _, xs in teile for x in xs]
                print(f'{pfad} {feld}: {sum(n for n, _ in teile)} Ziffern verfälscht, {len(still)} nicht gemerkt', *still, sep='\n   ')
    return 0


def main(argv):
    fremd = [x for i, x in enumerate(argv) if x not in ('--nur', '--lose', '--gegenprobe', '--check') and argv[i - 1:i] != ['--nur']]
    if fremd or argv[-1:] == ['--nur']:
        print('Unbekannt oder unvollständig:', *(fremd or ['--nur KÜRZEL']), '— erlaubt:', '--nur KÜRZEL,', '--lose', '--gegenprobe')
        return 2
    pfade = [argv[argv.index('--nur') + 1]] if '--nur' in argv else PFADE
    if '--gegenprobe' in argv:
        return gegenprobe(pfade)
    for pfad in pfade:
        zahl.update(dict.fromkeys(zahl, 0))
        bisher = len(lose)
        modul = lade(pfad)
        aufgaben, REIB = modul.AUFGABEN, getattr(modul, 'REIBUNG', {})
        for a in aufgaben:                                       # Grad, Prozent und Tausender für den Leser unten
            a['auftrag'] = lesbar(a['auftrag'])
            for t in a['teile']:
                t.update({k: lesbar(t[k]) for k in ('text', 'resultat', 'loesung')})
        ids, ist = [a['id'] for a in aufgaben], {}
        if len(ids) != len(set(ids)):
            fehler.append(f'{pfad}: doppelte id')
        for a in aufgaben:
            wo = f"{pfad} {a['id']}"
            fehler.extend(f'{wo}: Feld {feld} fehlt' for feld in PFLICHT if feld not in a)
            if a['stufe'] == 'kern' and not a.get('lernen'):
                fehler.append(f'{wo}: Kernaufgabe ohne lernen')
            if (a['stufe'] == 'anwendung') != ('niveau' in a):
                fehler.append(f'{wo}: niveau gehört zu Anwendungsaufgaben und nur dorthin')
            n = ist.setdefault((a['abschnitt'], a['stufe']), [0, 0])
            n[0] += 1
            n[1] += len(a['teile'])
            alles = a['titel'] + a['auftrag'] + ''.join(t['text'] + t['resultat'] + t['loesung'] for t in a['teile'])
            if 'ß' in alles or '$' in alles or re.search(r'\d,\d', alles):
                fehler.append(f'{wo}: ß, $ oder Dezimalkomma')
            mu = re.findall(r'\\mu_\{\\text\{G\}\} = ([\d.]+)', a['auftrag'] + ''.join(t['text'] for t in a['teile']))
            haft = re.findall(r'\\mu_\{\\text\{H\}\} = ([\d.]+)', a['auftrag'] + ''.join(t['text'] for t in a['teile']))
            if any(float(x) not in getattr(modul, 'HAFTUNG', {}).get(a.get('quelle'), ()) for x in haft):
                fehler.append(f'{wo}: Haftreibungszahl {haft} ohne Beleg in HAFTUNG')
            if (mu or a.get('quelle')) and (a.get('quelle') not in (REIB if mu else {**REIB, **getattr(modul, 'HAFTUNG', {})}) or any(float(x) != REIB[a['quelle']] for x in mu)
                                            or not all(x in alles for x in re.split(' auf ', a['quelle']))):
                fehler.append(f'{wo}: Reibungszahl {mu} ohne Beleg in REIBUNG (quelle = {a.get("quelle")})')
            for f in liste(a.get('figur')):
                if a.get('kraefte_gegeben') and 'data-masse' in f:
                    # Die Pfeile müssen die Kräfte zeigen, die in der Aufgabe stehen
                    for k, (x, y) in figur_pruefen(f, wo).items():
                        if a['kraefte_gegeben'] != 'richtung' and x and f'{math.hypot(x, y):.0f}\\;\\text{{N}}' not in alles:
                            fehler.append(f'{wo}: {k} = {x} N steht nicht im Text')
                elif 'data-kraft' in f:
                    fehler.append(f'{wo}: Die Ausgangsfigur zeigt eine Kraft')
            for i, t in enumerate(a['teile']):
                teil = f"{wo}{'abcdefghij'[i]}"
                try:
                    teil_pruefen(a, teil, t, i == 0)
                except Exception as ex:                          # ein kaputter Ausdruck soll die übrigen nicht verdecken
                    fehler.append(f'{teil}: {type(ex).__name__} {ex}')
        for k, soll in modul.UMFANG.items():
            n = ist.get(k, (0, 0))
            if any(x < y for x, y in zip(n, soll)) if k[1] == 'kern' else any(abs(x - y) > max(1, 0.1 * y) for x, y in zip(n, soll)):
                fehler.append(f'{pfad}: {" ".join(k)} hat {n}, verlangt sind {soll}')
        print(f"Lernpfad {pfad}: {len(aufgaben)} Aufgaben, {sum(n[1] for n in ist.values())} Teilaufgaben; geprüft: "
              + ', '.join(f'{v} {k}' for k, v in zahl.items()) + f', lose {len(lose) - bisher}')
    if '--lose' in argv:
        print('Lose (Resultat selber lesen):', *lose, sep='\n  ')
    if fehler:
        print('FEHLER:', *dict.fromkeys(fehler), sep='\n  ')
        return 1
    print('Alle Resultate, Lösungswege, Einheiten und Figuren stimmen.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
