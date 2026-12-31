#!/usr/bin/env python3
"""Uebertraegt geaenderte Karten aus scripts/build_apkg_p*.py in die bestehenden Decks (downloads/themen/*/ankideck.apkg).

Die Bauskripte vergeben bei jedem Lauf neue Deck- und Karten-IDs: Wer sein Deck schon gelernt hat, haette nach dem
Import alles doppelt. Dieses Skript behaelt die IDs und aendert nur den Text; Anki erkennt die Karte am guid und
am juengeren Aenderungsdatum und behaelt den Lernstand. Neue Karten gehoeren ans Ende der Liste im Bauskript.

  python3 scripts/anki-nachfuehren.py            alle Decks nachfuehren
  python3 scripts/anki-nachfuehren.py p6-1       nur dieses
  python3 scripts/anki-nachfuehren.py --check    nur pruefen (Exit 1 = Deck veraltet oder Steuerzeichen im Text)
"""
import glob
import importlib.util
import os
import re
import sqlite3
import sys
import tempfile
import time
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
check = '--check' in sys.argv
nur = [a for a in sys.argv[1:] if not a.startswith('--')]
sys.dont_write_bytecode = True
schlecht = 0

for skript in sorted(glob.glob(os.path.join(ROOT, 'scripts', 'build_apkg_p*.py'))):
    k = re.search(r'p\d-\d', os.path.basename(skript)).group(0)
    if nur and k not in nur:
        continue
    spec = importlib.util.spec_from_file_location('m', skript)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    karten = [v for n, v in vars(m).items() if n.endswith('_cards')][0]
    deck = glob.glob(os.path.join(ROOT, 'downloads', 'themen', k + '-*', 'ankideck.apkg'))[0]
    for v, r in karten:
        if re.search(r'\\u[0-9a-fA-F]{4}|ß', v + r):
            print(f'{k}: Escape-Folge oder ß im Kartentext: {v[:60]}')
            schlecht += 1
    with tempfile.TemporaryDirectory() as td:
        db = os.path.join(td, 'collection.anki2')
        with zipfile.ZipFile(deck) as z:
            z.extract('collection.anki2', td)
        con = sqlite3.connect(db)
        alt = con.execute('SELECT id, mid, flds FROM notes ORDER BY id').fetchall()
        did = con.execute('SELECT did FROM cards LIMIT 1').fetchone()[0]
        if len(alt) > len(karten):
            sys.exit(f'{k}: Deck hat mehr Karten als das Bauskript, bitte von Hand klaeren')
        jetzt = int(time.time())
        neu = 0
        for i, (v, r) in enumerate(karten):
            flds = v + '\x1f' + r
            if i < len(alt):
                if alt[i][2] == flds:
                    continue
                con.execute('UPDATE notes SET flds=?, sfld=?, csum=?, mod=?, usn=-1 WHERE id=?',
                            (flds, v, m.fnv32(v), jetzt, alt[i][0]))
            else:
                nid = alt[0][0] + i
                con.execute('INSERT INTO notes VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                            (nid, m.guid(), alt[0][1], jetzt, -1, '', flds, v, m.fnv32(v), 0, ''))
                con.execute('INSERT INTO cards VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                            (nid + 1000000, nid, did, 0, jetzt, -1, 0, 0, i + 1, 0, 0, 0, 0, 0, 0, 0, 0, ''))
            neu += 1
        con.commit()
        con.close()
        if neu and check:
            print(f'{k}: {neu} Karte(n) veraltet')
            schlecht += 1
        elif neu:
            with zipfile.ZipFile(deck, 'w', zipfile.ZIP_DEFLATED) as z:
                z.write(db, 'collection.anki2')
                z.writestr('media', '{}')
            print(f'{k}: {neu} Karte(n) nachgefuehrt')
        elif not check:
            print(f'{k}: aktuell')
sys.exit(1 if schlecht and check else 0)
