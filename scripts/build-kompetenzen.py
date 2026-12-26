#!/usr/bin/env python3
"""Baut die Kompetenzmatrix in kompetenzen.html (zwischen <!-- MATRIX:ANFANG … --> und <!-- MATRIX:ENDE -->).

Gepflegt wird die Zuordnung in scripts/kompetenzen_daten.py. Der Wortlaut der
Kompetenzen kommt aus dem Block .rlp-kompetenzen der Themenseite und steht darum
nirgends ein zweites Mal.

  python3 scripts/build-kompetenzen.py            schreiben
  python3 scripts/build-kompetenzen.py --check    nur pruefen (so ruft der Pre-Flight es auf)
Exit 0 = aktuell, 1 = veraltet, 2 = Fehler: toter Link, fehlendes Material, Zahl der
Kompetenzen stimmt nicht mit der Themenseite ueberein.
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
from kompetenzen_daten import TEILGEBIETE  # noqa: E402

SEITE = os.path.join(ROOT, 'kompetenzen.html')
ANFANG = '<!-- MATRIX:ANFANG — generiert von scripts/build-kompetenzen.py, nicht von Hand ändern -->'
ENDE = '<!-- MATRIX:ENDE -->'
LERNEN = [('praesentation', 'Präsentation'), ('leitprogramm', 'Leitprogramm'),
          ('clips', 'Clips'), ('themenseite', 'Themenseite')]
STAND = ['noch nicht', 'mit Hilfe', 'meistens', 'sicher']
STUFEN = ['Verstehen', 'Anwenden', 'Übertragen']
fehler = []
_text = {}


def lesen(rel):
    if rel not in _text:
        p = os.path.join(ROOT, rel)
        _text[rel] = open(p, encoding='utf-8').read() if os.path.isfile(p) else None
    return _text[rel]


def pruefen(ziel, wo):
    rel, _, anker = ziel.partition('#')
    t = lesen(rel)
    if t is None:
        fehler.append(f'{wo}: {rel} gibt es nicht')
    elif anker and rel.startswith('praesentationen/'):
        n = len(re.findall(r'data-stichwort="', t))
        if not (anker.isdigit() and 1 <= int(anker) <= n):
            fehler.append(f'{wo}: {rel} hat keine Folie {anker} (1 bis {n})')
    elif anker and rel.endswith('-3d.html'):          # Modellwahl ueber die Adresse, kein id im HTML
        if not re.search(rf'["\']{re.escape(anker)}["\']', t):
            fehler.append(f'{wo}: {rel} kennt kein Modell «{anker}»')
    elif anker and f'id="{anker}"' not in t:
        fehler.append(f'{wo}: {ziel} — Anker gibt es nicht')


def link(text, ziel, wo):
    pruefen(ziel, wo)
    rel = ziel.partition('#')[0]
    # Seiten mit eigenem Aussehen ohne Menue oeffnen wie ueberall in neuem Fenster
    if rel.startswith('praesentationen/') or 'nav.js' not in (lesen(rel) or 'nav.js') \
            and rel.startswith('simulationen/'):
        return (f'<a href="{ziel}" target="_blank" rel="noopener" '
                f'title="öffnet in neuem Fenster">{html.escape(text)}&nbsp;<span aria-hidden="true">↗</span></a>')
    return f'<a href="{ziel}">{html.escape(text)}</a>'


def liste(links, wo):
    return ' · '.join(link(t, z, wo) for t, z in links)


def wortlaut(tg):
    t = lesen(tg['seite']) or ''
    m = re.search(r'<div class="rlp-kompetenzen">.*?<ul>(.*?)</ul>', t, re.S)
    return [' '.join(x.split()) for x in re.findall(r'<li>(.*?)</li>', m.group(1), re.S)] if m else []


def schritte(k, wo):
    """Naechster Schritt je Einschaetzung: 0 Lernen, 1 Ueben, 2 Automatisieren, 3 Verknuepfen."""
    lernen = k['lernen']
    if not (lernen.get('leitprogramm') and lernen.get('clips')):
        return []                                    # die Luecke meldet zeile()
    auto, ver = k['automatisieren'], k['verknuepfen']
    return [
        'Lernen: ' + link('Leitprogramm, ' + lernen['leitprogramm'][0][0], lernen['leitprogramm'][0][1], wo)
        + ' oder ' + link('Clip «' + lernen['clips'][0][0] + '»', lernen['clips'][0][1], wo),
        'Üben: ' + liste(k['uebergang'], wo) + ', danach die Prüfaufgabe der Stufe 2',
        ('Automatisieren: ' + liste(auto, wo)) if isinstance(auto, list)
        else 'Prüfaufgabe der Stufe 2 ohne Hilfe lösen',
        'Verknüpfen: ' + liste(ver, wo) + ', dazu die Prüfaufgabe der Stufe 3']


def zeile(tg, i, text, k):
    nr = f"{tg['nr']}-{i}"
    kid = 'k-' + nr.replace('.', '-')
    zellen = []
    for art, name in LERNEN:
        if not k['lernen'].get(art):
            fehler.append(f'{nr}: kein Material unter «{name}»')
            continue
        zellen.append(f'<div class="km-art"><span class="km-was">{name}</span> {liste(k["lernen"][art], nr)}</div>')
    auto = k['automatisieren']
    auto = (''.join(f'<div class="km-art">{link(t, z, nr)}</div>' for t, z in auto) if isinstance(auto, list)
            else f'<div class="km-art km-leer">{html.escape(auto)}</div>')
    if not k['verknuepfen']:
        fehler.append(f'{nr}: kein Material unter «Verknüpfen»')
    ver = ''.join(f'<div class="km-art">{link(t, z, nr)}</div>' for t, z in k['verknuepfen'])
    stand = ''.join(
        f'<label class="km-wahl"><input type="radio" name="{kid}" value="{s}">'
        f'<span class="km-kreis km-kreis-{s}" aria-hidden="true"></span><span>{n}</span></label>'
        for s, n in enumerate(STAND))
    naechst = ''.join(f'<span data-schritt="{s}" hidden>{t}</span>' for s, t in enumerate(schritte(k, nr)))
    if len(k['stufen']) != 3:
        fehler.append(f'{nr}: {len(k["stufen"])} Stufen statt 3')
    stufen = ''
    for s, (kann, aufgabe, loesung) in enumerate(k['stufen']):
        marke = ' <span class="km-marke">Ziel des Lehrplans</span>' if s == 1 else \
                ' <span class="km-marke km-weiter">Weiterführend</span>' if s == 2 else ''
        stufen += (f'\n        <div class="km-stufe"><div class="km-stufe-kopf">{s + 1} · {STUFEN[s]}{marke}</div>'
                   f'<p class="km-kann">{kann}</p><p>{aufgabe}</p>'
                   f'<details class="km-loesung"><summary>Lösung</summary><div>{loesung}</div></details></div>')
    return f'''
  <tbody class="km-komp" id="{kid}" data-nr="{nr}">
    <tr class="km-matrix">
      <th scope="row" data-spalte="Kompetenz"><span class="km-nr">{nr}</span> {text}</th>
      <td data-spalte="Lernen">{''.join(zellen)}</td>
      <td data-spalte="Üben"><div class="km-art km-leer">Lernpfad folgt</div></td>
      <td data-spalte="Automatisieren">{auto}</td>
      <td data-spalte="Verknüpfen">{ver}</td>
      <td data-spalte="Mein Stand"><fieldset class="km-stand"><legend class="km-sr">Mein Stand bei {nr}</legend>{stand}</fieldset></td>
    </tr>
    <tr class="km-mehr">
      <td colspan="6">
        <p class="km-schritt" aria-live="polite" hidden><strong>Nächster Schritt</strong> {naechst}</p>
        <details class="km-stufen"><summary>Drei Stufen mit Prüfaufgaben</summary>
        <div class="km-stufen-raster">{stufen}
        </div></details>
      </td>
    </tr>
  </tbody>'''


def teilgebiet(tg):
    texte = wortlaut(tg)
    if len(texte) != len(tg['kompetenzen']):
        fehler.append(f"{tg['nr']}: Themenseite hat {len(texte)} Kompetenzen, kompetenzen_daten.py {len(tg['kompetenzen'])}")
    zeilen = ''.join(zeile(tg, i, t, k) for i, (t, k) in enumerate(zip(texte, tg['kompetenzen']), 1))
    return f'''
<section class="km-tg" id="tg-{tg['nr'].replace('.', '-')}">
<h2 id="h-{tg['nr'].replace('.', '-')}">{tg['nr']} {tg['titel']}</h2>
<table class="km-tabelle">
  <thead><tr>
    <th scope="col">Kompetenz <small>Wortlaut des Lehrplans</small></th>
    <th scope="col">Lernen <small>Stoff erarbeiten</small></th>
    <th scope="col">Üben <small>Aufgaben lösen</small></th>
    <th scope="col">Automatisieren <small>sicher und schnell werden</small></th>
    <th scope="col">Verknüpfen <small>Zusammenhänge erkunden</small></th>
    <th scope="col">Mein Stand <small>so gut kann ich es</small></th>
  </tr></thead>{zeilen}
</table>
</section>'''


def main(argv):
    matrix = ''.join(teilgebiet(tg) for tg in TEILGEBIETE)
    alt = open(SEITE, encoding='utf-8').read()
    if alt.count(ANFANG) != 1 or alt.count(ENDE) != 1:
        fehler.append('kompetenzen.html: MATRIX-Marken fehlen oder stehen doppelt')
    if fehler:
        print('FEHLER in der Kompetenzmatrix:', *dict.fromkeys(fehler), sep='\n  ')
        return 2
    a, rest = alt.split(ANFANG)
    neu = a + ANFANG + matrix + '\n' + ENDE + rest.split(ENDE)[1]
    n = sum(len(tg['kompetenzen']) for tg in TEILGEBIETE)
    if neu == alt:
        print(f'Kompetenzmatrix aktuell ({n} Kompetenzen, {len(TEILGEBIETE)} Teilgebiet(e)).')
        return 0
    if '--check' in argv:
        print('Kompetenzmatrix VERALTET — python3 scripts/build-kompetenzen.py')
        return 1
    open(SEITE, 'w', encoding='utf-8').write(neu)
    print(f'Kompetenzmatrix geschrieben ({n} Kompetenzen, {len(TEILGEBIETE)} Teilgebiet(e)).')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
