#!/usr/bin/env python3
"""Baut die Kompetenzmatrix in kompetenzen.html (zwischen <!-- MATRIX:ANFANG … --> und <!-- MATRIX:ENDE -->).

Gepflegt wird die Zuordnung in scripts/kompetenzen_lg4.py, _lg5.py und _lg6.py
(Regeln: scripts/kompetenzen_daten.py). Der Wortlaut der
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
from kompetenzen_daten import LERNGEBIETE, TEILGEBIETE  # noqa: E402

SEITE = os.path.join(ROOT, 'kompetenzen.html')
ANFANG = '<!-- MATRIX:ANFANG — generiert von scripts/build-kompetenzen.py, nicht von Hand ändern -->'
ENDE = '<!-- MATRIX:ENDE -->'
AUSWAHL_A, AUSWAHL_E = '<!-- AUSWAHL:ANFANG — generiert -->', '<!-- AUSWAHL:ENDE -->'
LERNEN = [('praesentation', 'Präsentation'), ('leitprogramm', 'Leitprogramm'),
          ('clips', 'Clips'), ('themenseite', 'Themenseite')]
STAND = ['noch nicht', 'mit Hilfe', 'meistens', 'sicher']
STUFEN = ['Verstehen', 'Anwenden', 'Übertragen']
fehler, verweise, vorhanden = [], [], set()
_text = {}


def lesen(rel):
    if rel not in _text:
        p = os.path.join(ROOT, rel)
        _text[rel] = open(p, encoding='utf-8').read() if os.path.isfile(p) else None
    return _text[rel]


def et_kurz(e):
    """Einheit wie in der Adresse des Einheitentrainers (dort etKurz): µm -> um, mm² -> mm2, m/s -> ms."""
    for a, b in (('µ', 'u'), ('²', '2'), ('³', '3'), ('°', ''), ('/', '')):
        e = e.replace(a, b)
    return e


def et_gruppen():
    m = re.search(r'const ET_GRUPPEN = \[(.*?)\n\];', lesen('werkzeuge/einheitentrainer.html') or '', re.S)
    teile = re.split(r"\{ id:'", m.group(1))[1:] if m else []
    return {x.split("'")[0]: {et_kurz(e) for e in re.findall(r"\{e:'([^']+)'", x)} for x in teile}


def pruefen_vorauswahl(anker, wo):
    """#aufgabe-druck, #aufgabe-laenge:nm.um.m-kraft: jede Gruppe und jede Einheit muss es geben."""
    gruppen = et_gruppen()
    for teil in anker[len('aufgabe-'):].split('-'):
        name, _, eh = teil.partition(':')
        if name not in gruppen:
            fehler.append(f'{wo}: Einheitentrainer kennt keine Gruppe «{name}»')
            continue
        liste_eh = eh.split('.') if eh else []
        for e in liste_eh:
            if e not in gruppen[name]:
                fehler.append(f'{wo}: Einheitentrainer, Gruppe «{name}» kennt keine Einheit «{e}»')
        if len(liste_eh) == 1:
            fehler.append(f'{wo}: Einheitentrainer, Gruppe «{name}» braucht mindestens zwei Einheiten')


def pruefen(ziel, wo):
    rel, _, anker = ziel.partition('#')
    t = lesen(rel)
    if t is None:
        fehler.append(f'{wo}: {rel} gibt es nicht')
    elif anker and rel.startswith('praesentationen/'):
        n = len(re.findall(r'data-stichwort="', t))
        if not (anker.isdigit() and 1 <= int(anker) <= n):
            fehler.append(f'{wo}: {rel} hat keine Folie {anker} (1 bis {n})')
    elif rel == 'werkzeuge/einheitentrainer.html' and anker.startswith('aufgabe-'):
        pruefen_vorauswahl(anker, wo)
    elif anker and rel.endswith('-3d.html'):          # Modellwahl ueber die Adresse, kein id im HTML
        if not re.search(rf'["\']{re.escape(anker)}["\']', t):
            fehler.append(f'{wo}: {rel} kennt kein Modell «{anker}»')
    elif anker and rel.startswith('lernpfade/') and f'data-anker="{anker}"' in t:
        pass                                          # Ordnung nach Kompetenz: die Seite stellt sich beim Oeffnen darauf ein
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


def verbindung(k, wo):
    """Stufe 3 braucht manchmal eine weitere Kompetenz: verbindet=[('4.4-3', 'Haftreibung')] nennt sie."""
    teile = []
    for nr, name in k.get('verbindet', []):
        verweise.append((wo, nr))
        teile.append(f'<a href="#k-{re.sub("[.]", "-", nr)}">{nr}</a> {html.escape(name)}')
    return f'<p class="km-verbindet">Verbindet mit {", ".join(teile)}</p>' if teile else ''


def schritte(k, wo):
    """Naechster Schritt je Einschaetzung: 0 Lernen, 1 Ueben, 2 Automatisieren, 3 Verknuepfen."""
    lernen = k['lernen']
    if not (lernen.get('leitprogramm') and lernen.get('clips')):
        return []                                    # die Luecke meldet zeile()
    auto, ver = k['automatisieren'], k['verknuepfen']
    return [
        'Lernen: ' + link('Leitprogramm, ' + lernen['leitprogramm'][0][0], lernen['leitprogramm'][0][1], wo)
        + ' oder ' + link('Clip «' + lernen['clips'][0][0] + '»', lernen['clips'][0][1], wo),
        'Üben: ' + liste(k.get('lernpfad') or k['uebergang'], wo) + ', danach die Prüfaufgabe der Stufe 2',
        ('Automatisieren: ' + liste(auto, wo)) if isinstance(auto, list)
        else 'Prüfaufgabe der Stufe 2 ohne Hilfe lösen',
        'Verknüpfen: ' + liste(ver, wo) + ', dazu die Prüfaufgabe der Stufe 3']


def zeile(tg, i, text, k):
    nr = f"{tg['nr']}-{i}"
    kid = 'k-' + nr.replace('.', '-')
    vorhanden.add(nr)
    zellen = []
    for art, name in LERNEN:
        if not k['lernen'].get(art):
            fehler.append(f'{nr}: kein Material unter «{name}»')
            continue
        zellen.append(f'<div class="km-art"><span class="km-was">{name}</span> {liste(k["lernen"][art], nr)}</div>')
    auto = k['automatisieren']
    auto = (''.join(f'<div class="km-art">{link(t, z, nr)}</div>' for t, z in auto) if isinstance(auto, list)
            else f'<div class="km-art km-leer">{html.escape(auto)}</div>')
    ueben = (''.join(f'<div class="km-art">{link(t, z, nr)}</div>' for t, z in k['lernpfad']) if k.get('lernpfad')
             else '<div class="km-art km-leer">Lernpfad folgt</div>')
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
    for s, stufe in enumerate(k['stufen']):
        kann, aufgabe, loesung = map(binden, stufe)
        stufen += (f'\n        <div class="km-stufe"><div class="km-stufe-kopf">{s + 1} · {STUFEN[s]}</div>'
                   f'<p class="km-kann">{kann}</p>{verbindung(k, nr) if s == 2 else ""}<p>{aufgabe}</p>'
                   f'<details class="km-loesung"><summary>Lösung</summary><div>{loesung}</div></details></div>')
    return f'''
  <tbody class="km-komp" id="{kid}" data-nr="{nr}">
    <tr class="km-matrix">
      <th scope="row" data-spalte="Kompetenz"><span class="km-nr">{nr}</span> {text}</th>
      <td data-spalte="Lernen">{''.join(zellen)}</td>
      <td data-spalte="Üben">{ueben}</td>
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
        fehler.append(f"{tg['nr']}: Themenseite hat {len(texte)} Kompetenzen, die Datendatei {len(tg['kompetenzen'])}")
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


def binden(t):
    """Klammer oder Satzzeichen bleibt bei seiner Formel (MathJax-SVG laesst sonst davor und danach umbrechen)."""
    return re.sub(r'(?<!\\)(\(?)(\\\(.*?\\\))([).,;:?!]*)',
                  lambda m: f'<span class="km-nb">{m.group(0)}</span>' if m.group(1) or m.group(3) else m.group(0), t)


def auswahl():
    """Leiste der Teilgebiete: echte Links, das Seitenskript zeigt damit nur das gewaehlte."""
    h = '\n<nav class="km-auswahl" id="matrix" aria-label="Teilgebiet wählen">'
    h += '\n  <a class="km-tg-wahl" href="#matrix" data-tg="">Alle Teilgebiete <small></small></a>'
    for _, kurz, teil in LERNGEBIETE:
        h += f'\n  <div class="km-gruppe"><span class="km-gruppe-titel">{kurz}</span>'
        for tg in teil:
            tid = 'tg-' + tg['nr'].replace('.', '-')
            h += f'<a class="km-tg-wahl" href="#{tid}" data-tg="{tid}"><b>{tg["nr"]}</b> {tg["titel"]} <small></small></a>'
        h += '</div>'
    return h + '\n</nav>\n'


def main(argv):
    matrix = ''.join(teilgebiet(tg) for tg in TEILGEBIETE)
    fehler.extend(f'{wo}: verbindet {nr} gibt es nicht' for wo, nr in verweise if nr not in vorhanden)
    alt = open(SEITE, encoding='utf-8').read()
    if alt.count(ANFANG) != 1 or alt.count(ENDE) != 1:
        fehler.append('kompetenzen.html: MATRIX-Marken fehlen oder stehen doppelt')
    if fehler:
        print('FEHLER in der Kompetenzmatrix:', *dict.fromkeys(fehler), sep='\n  ')
        return 2
    a, rest = alt.split(ANFANG)
    neu = a + ANFANG + matrix + '\n' + ENDE + rest.split(ENDE)[1]
    if neu.count(AUSWAHL_A) != 1 or neu.count(AUSWAHL_E) != 1:
        print('FEHLER: kompetenzen.html: AUSWAHL-Marken fehlen oder stehen doppelt')
        return 2
    neu = neu.split(AUSWAHL_A)[0] + AUSWAHL_A + auswahl() + AUSWAHL_E + neu.split(AUSWAHL_E)[1]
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
