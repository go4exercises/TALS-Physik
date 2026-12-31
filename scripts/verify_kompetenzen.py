#!/usr/bin/env python3
r"""Selbsttest der Prüfaufgaben in der Kompetenzmatrix (Feld stufen in kompetenzen_lg4.py bis _lg6.py), im Pre-Flight aufgerufen.

  1. Jeder in kompetenzen_pruefung.py aus dem Auftrag gerechnete Wert steht in der Lösung, mit passender Einheit und Rundung.
  2. Jede Zahl der Lösung ist gedeckt: Sie steht im Auftrag, ist dort gerechnet, als bekannt aufgeführt oder Teil einer nachgerechneten Gleichung.
     Eine Zahl mit Einheit muss immer im Auftrag stehen, gerechnet oder bekannt sein.
  3. Jede Zahl des Auftrags kommt in der Lösung oder in der Rechnung vor. So fällt auf, wenn nur eine Seite geändert wurde.
  4. Jede Gleichung mit Zahlen auf beiden Seiten wird mit Einheiten nachgerechnet, auf die gezeigten Stellen. Steht das Resultat erst in der
     nächsten Zeile, muss der Term einen gerechneten Wert ergeben.
Exponenten in reinen Buchstabenformeln prüft der Test nicht.
Was sich nicht auswerten lässt, ist ein Fehler.

  python3 scripts/verify_kompetenzen.py                prüfen (Exit 1 bei Fehlern)
  python3 scripts/verify_kompetenzen.py --gegenprobe   verfälscht jede Ziffer einzeln und zeigt, was der Test nicht merkt (von Hand)
"""
import re
import sys

import kompetenzen_daten
import kompetenzen_pruefung as kp
from lernpfad_einheiten import EINHEIT, K, NULLPUNKT, Q
from verify_lernpfade import EINH, MATHE, Einheit, Unlesbar, lesbar, rundung, wert

EINHEIT['proK'], EINHEIT['Ωmm'] = 1 / K, EINHEIT['Ω'] * EINHEIT['mm'] ** 2 / EINHEIT['m']
SCHNITT = re.compile(r'\\quad|\\text\{(?:also|mit|elektrisch: |Benzin: |[abc]\) )\}|\\,\|\\,|\\q?quad')
ZAHL = re.compile(r'(?<![\d.])(\d+(?:\.\d+)?)((?:\s*\\cdot)?\s*10\^\{?(-?\d+)\}?)?(?:\s*(?:\\[;,!])*\s*(' + EINH + r'))?')
QUER = r'(\\text\{\w+\}(?:\^\d)?)'


def norm(t):
    """Schreibweisen der Matrix auf jene, die der Leser der Lernpfade kennt."""
    t = lesbar(t).replace(r'\dfrac', r'\frac').replace(r'\tfrac', r'\frac').replace(r'\,\text', r'\;\text')
    for a, b in ((r'\mu\text{m}', r'\text{µm}'), (r'\text{Ω}\;\text{mm}^2/\text{m}', r'\text{Ωmm}'),
                 (r'\text{K}^{-1}', r'\text{proK}'), (r'\frac{1}{\text{s}}', r'\text{Hz}'),
                 (r'\text{Rp.}', r'\text{Rp}'), (r'\left', ''), (r'\right', ''), (r'\lvert', ''), (r'\widehat{=}', ' '), ('{-20}', '-20')):
        t = t.replace(a, b)
    t = re.sub(r'10\^(\d)', r'10^{\1}', t)
    t = re.sub(r'\\frac\{' + QUER + r'\}\{' + QUER + r'\}', r'\1/\2', t)
    return re.sub(r'\\text\{(\w+)\}/\\text\{(\w+)\}', r'\\text{\1/\2}', t)


def formeln(html):
    return [norm(a or b) for a, b in MATHE.findall(html)]


def zahlen(tex):
    """(Text, Wert, Rundung, hat eine Einheit) je Zahl; °C als absolute Temperatur, Exponenten und Indizes zählen nicht."""
    ohne = re.sub(r'(?<!10)\^(?:\{[^}]*\}|\d)', lambda k: ' ' * len(k.group()), tex)                            # v^2, nicht 10^{-6}
    ohne = re.sub(r'_(?:\{(?:[^{}]|\{[^}]*\})*\}|\d)', lambda k: ' ' * len(k.group()), ohne)
    for k in ZAHL.finditer(ohne):
        roh = tex[k.start():k.end()]
        einh = roh[k.start(4) - k.start():] if k.group(4) else ''
        if einh:                                                 # der Exponent der letzten Einheit (m/s^2) ist oben ausgeblendet
            e = re.match(EINH, tex[k.start(4):])
            einh = e.group()
        v, r = float(k.group(1)), 0.5000001 * 10 ** (int(k.group(3) or 0) - len((k.group(1) + '.').split('.')[1]))
        v *= 10 ** int(k.group(3) or 0)
        if 'gradC' in einh:
            vor = tex[:k.start()].rstrip()
            minus = vor.endswith('-') and not re.search(r'[\d}]\s*-$', vor)
            yield roh, Q(-v if minus else v) * K + Q(NULLPUNKT) * K, r, True
        elif einh:
            f = wert('1' + einh, {})
            yield roh, f * v, r * f.v, True
        else:
            yield roh, Q(v), r, False


def passt(x, r, w):
    return (x.d == w.d or not x.v) and abs(x.v - w.v) <= r * 1.0001 + 1e-9 * abs(w.v)


def zahlglied(t):
    """Ein Glied nur aus Zahlen und Einheiten (keine Formelzeichen)?"""
    rest = re.sub(r'\\text\{[^}]*\}|\\(?:frac|sqrt|cdot|sin|cos|tan|[;,!])', ' ', t)
    return re.search(r'\d', t) and not re.search(r'[A-Za-z\\|]', rest)


def glied(t):
    """\\frac{…}{…} °C: erst die Zahl ausrechnen, dann als Temperatur lesen."""
    k = re.fullmatch(r'(.*\})\s*(?:\\;\s*)*\\text\{gradC\}', t, re.S)
    return Q(wert(k.group(1), {}).v + NULLPUNKT) * K if k else wert(t, {})


def gleichungen(tex, melde, soll):
    """Rechnet die Zahlglieder einer Kette nach und gibt den Text der geprüften Glieder zurück."""
    geprueft, umrechnung = [], []
    for teil in SCHNITT.split(tex):
        teil = re.sub(r'^\s*\((?=[^()]*$)|(?<!\))\)\s*$', '', teil) if '|' in tex else teil                # Punkt im Diagramm (42 s | 0 °C)
        stuecke = re.split(r'\\approx|=|\\(?:le|ge|lt|gt)(?![a-z])', teil)
        glieder = [x.strip().rstrip('.,') for x in stuecke if zahlglied(x)]
        try:
            werte = [glied(x) for x in glieder]
            if len(glieder) == 1 and rundung(glieder[0]) is None and not any(w.d == werte[0].d and abs(w.v - werte[0].v) <= 5e-3 * abs(w.v) for w in soll):
                melde(f'{teil.strip()} ergibt {werte[0]}, das ist kein gerechneter Wert')      # das Resultat steht erst in der nächsten Zeile
            if len(glieder) < 2:
                continue
            for a, ta, b, tb in zip(werte, glieder, werte[1:], glieder[1:]):
                ra, rb = rundung(ta), rundung(tb)
                tol = 1.2 * (rb or ra or 0)                      # 1.2: der Zwischenwert davor ist auch gerundet, das Resultat selbst prüft Punkt 1
                if a.d != b.d:
                    melde(f'verschiedene Einheiten in {teil.strip()}')
                elif abs(a.v - b.v) > tol + 1e-9 * abs(a.v):
                    melde(f'{teil.strip()} stimmt nicht: {a} gegen {b}')
            geprueft += glieder
            if any(re.match(r'1\s*\\;', x) for x in glieder):      # Umrechnung 1 bar = 100 000 Pa
                umrechnung += [roh for x in glieder for roh, *_ in zahlen(x)]
        except (Unlesbar, Einheit, ValueError, TypeError, ZeroDivisionError) as e:
            melde(f'nicht auswertbar: {teil.strip()} ({e})')
    return geprueft, umrechnung


def pruefe(wo, auftrag, loesung):
    fehler = []
    melde = lambda t: fehler.append(f'{wo}: {t}')
    rechnung, bekannt = kp.RECHNUNG.get(wo, []), kp.BEKANNT.get(wo, [])
    fa, fl = formeln(auftrag), formeln(loesung)
    angaben = [z for f in fa for z in zahlen(f)]
    in_loesung, summe = [], 0
    for f in fl:
        geprueft, umrechnung = gleichungen(f, melde, rechnung + bekannt)
        geprueft = ' '.join(geprueft)
        for roh, x, r, mit in zahlen(f):
            summe += 1
            in_loesung.append((x, r))
            gedeckt = (any(passt(x, r, w) or x.d == w.d and abs(x.v + w.v) <= r for w in rechnung + bekannt + kp.NATURWERTE)
                       or roh in umrechnung
                       or any(x.d == a.d and abs(x.v - a.v) <= 1e-9 * abs(a.v) for _, a, _, _ in angaben)
                       or roh.startswith(('1\\', '1 ')) or not mit and x.v in (0, 1, 2)
                       or not mit and (roh.strip() in geprueft or any(re.match(r'\d+(\.\d+)?', a).group() == roh.strip() for a, *_ in angaben)))
            if not gedeckt:
                melde(f'{roh} steht weder im Auftrag noch in der Rechnung ({f.strip()[:90]})')
    for w in rechnung:
        if not any(passt(x, r, w) and r < 0.11 * max(abs(w.v), 1e-30) for x, r in in_loesung):
            melde(f'gerechnet {w}, fehlt in der Lösung')
    quelle = QUELLE.get(wo, '')
    for roh, a, r, _ in angaben:
        zahl = re.match(r'\d+(\.\d+)?', roh).group()
        if not any(passt(x, rr, a) for x, rr in in_loesung) and not any(float(z) == float(zahl) for z in re.findall(r'(?<![\w.])\d+(?:\.\d+)?', quelle)):
            melde(f'Angabe {roh} kommt weder in der Lösung noch in der Rechnung vor')
    for t in (auftrag, loesung):                                 # Zahlen ausserhalb der Formeln würden nicht geprüft
        frei = re.sub(r'<[^>]+>', ' ', MATHE.sub(' ', t)).replace('Stufe 2', '')
        if re.search(r'\d', frei):
            melde(f'Zahl ausserhalb einer Formel: {re.search(r".{0,20}[0-9].{0,20}", frei).group()}')
    return fehler, summe


def quellen():
    """Text jeder Rechnung samt den Hilfszeilen davor."""
    text = open(kp.__file__, encoding='utf-8').read()
    aus, puffer = {}, ''
    for zeile in text.split('\n# ── 4.1')[1].split('\n'):
        puffer += zeile + '\n'
        k = re.match(r"p\('([^']+)'(.*)", zeile)
        if k:
            aus[k.group(1)], puffer = puffer.replace(k.group(1), ''), ''
    return aus


QUELLE = quellen()
AUFGABEN = {f"{tg['nr']}-{i} S{j}": st[1:] for tg in kompetenzen_daten.TEILGEBIETE
            for i, k in enumerate(tg['kompetenzen'], 1) for j, st in enumerate(k['stufen'], 1)}


def gegenprobe():
    unbemerkt = summe = 0
    for wo, (auftrag, loesung) in AUFGABEN.items():
        for welche, text in (('Auftrag', auftrag), ('Lösung', loesung)):
            for k in MATHE.finditer(text):
                for z in re.finditer(r'\d', k.group()):
                    i = k.start() + z.start()
                    neu = text[:i] + str((int(z.group()) + 3) % 10) + text[i + 1:]
                    summe += 1
                    if not pruefe(wo, *((neu, loesung) if welche == 'Auftrag' else (auftrag, neu)))[0]:
                        unbemerkt += 1
                        print(f'{wo} {welche}: {text[max(0, i - 25):i]}»{z.group()}«{text[i + 1:i + 20]}')
    print(f'{unbemerkt} von {summe} verfälschten Ziffern unbemerkt')


def main():
    if '--gegenprobe' in sys.argv:
        return gegenprobe()
    fehler = [f'{wo}: Rechnung ohne Aufgabe' for wo in kp.RECHNUNG if wo not in AUFGABEN]
    summe = 0
    for wo, (auftrag, loesung) in AUFGABEN.items():
        f, n = pruefe(wo, auftrag, loesung)
        fehler, summe = fehler + f, summe + n
    if fehler:
        print('\n'.join(fehler))
        print(f'{len(fehler)} Fehler in den Prüfaufgaben der Kompetenzmatrix')
        return 1
    print(f'Kompetenzmatrix: {len(AUFGABEN)} Prüfaufgaben, {sum(map(len, kp.RECHNUNG.values()))} Werte unabhängig gerechnet, {summe} Zahlen der Lösungen gedeckt.')


if __name__ == '__main__':
    sys.exit(main())
