#!/usr/bin/env python3
# ─────────────────────────────────────────────────────────────
#  Physik begreifbar — Auffindbarkeit: Seiten-Metadaten, sitemap.xml, robots.txt
#
#  Schreibt in jede Seite einen generierten Kopfblock zwischen den Marken
#      <!-- SEO:ANFANG … -->  …  <!-- SEO:ENDE -->
#  (Beschreibung, canonical, Favicons, Open Graph, JSON-LD nach schema.org).
#  Der Block wird bei jedem Lauf ersetzt — von Hand aendert man ihn nie,
#  sondern die Tabelle SEITEN weiter unten.
#
#  Die JSON-LD-Daten folgen schema.org/LearningResource (LRMI). Die
#  RLP-Kompetenzen werden direkt aus der Seite gelesen (.rlp-kompetenzen li),
#  damit Metadaten und sichtbarer Inhalt nicht auseinanderlaufen.
#
#  Aufruf vom Repo-Root:
#      python3 scripts/build-seo.py             # schreiben
#      python3 scripts/build-seo.py --check     # Gatter: Exit 1, wenn veraltet
#      python3 scripts/build-seo.py --dry-run   # Trockenlauf: zeigt, was sich
#                                               # aendern wuerde; Exit immer 0
#      python3 scripts/build-seo.py --dry-run --diff   # dazu die Zeilen selbst
#
#  --check und --dry-run unterscheiden sich in der Absicht: --check ist das
#  Gatter fuer den Pre-Flight und interessiert sich nur fuer den Exit-Code,
#  --dry-run ist zum Hinschauen, bevor man 32 Dateien anfasst.
#
#  Unbekannte Schalter brechen ab, statt durchzufallen. Frueher schrieb ein
#  `--help` die Metadaten, weil nur auf '--check' in argv geprueft wurde.
#
#  Achtung, zwei Laeufe: dateModified und lastmod kommen aus dem Git-Datum der
#  jeweiligen Datei. Ein Commit, der eine Seite anfasst, macht damit deren
#  eigenen Block um eine Generation veraltet. Nach dem Commit also noch einmal
#  laufen lassen und die Datumsaenderung mitcommitten — danach ist es stabil.
# ─────────────────────────────────────────────────────────────

import argparse
import difflib
import html
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASIS = 'https://physik.begreifbar.ch/'
SEITENNAME = 'Physik begreifbar'
AUTOR = 'Raphael Arnold Kohler'
LIZENZ = 'https://creativecommons.org/licenses/by-nc/4.0/deed.de'
RLP = ('Rahmenlehrplan für die Berufsmaturität RLP-BM 2030, '
       'Gruppe Technik, Architektur, Life Sciences')
STAND = '2026-08-01'

# Footer jeder Seite (seit 10.10.2026 erzeugt wie der SEO-Kopf). Eine Version fuer das
# ganze Lehrmittel; Korrekturen aendern nur VERSION_STAND, eine Gruppe neuer
# Leitprogramme/Simulationen/Werkzeuge die Nummer (2.1, 2.2 …).
VERSION = '2.0'
VERSION_STAND = '10. Oktober 2026'          # Anzeigeform, nicht ISO
FUSS_UNTERTITEL = 'Lernmaterial für die Berufsmaturität Technik, Architektur, Life Sciences · RLP-BM 2030'

# ── Seiten-Tabelle: hier wird gepflegt ───────────────────────────────
# beschreibung: 140–165 Zeichen, eigenstaendig lesbar, mit den Suchbegriffen,
#               die jemand tatsaechlich eingibt.
# themen:       Stichworte fuer schema.org/about
# ort:          zweite Footerzeile («Physik · 4.1 Kinematik des Schwerpunkts»); fehlt sie, entfaellt die Zeile.
# fuss:         False fuer Seiten ohne Footer (mit Kommentar warum).
SEITEN = {
 'index.html': dict(
   typ='website',
   titel='Physik begreifbar — interaktives Lehrmittel für die Berufsmaturität',
   beschreibung='Kostenloses interaktives Physik-Lehrmittel für die Berufsmaturität TALS nach RLP-BM 2030: Mechanik, Thermodynamik, Wellen und Elektrizität mit Animationen.',
   themen=['Physik', 'Berufsmaturität', 'RLP-BM 2030', 'Lehrmittel', 'Mechanik', 'Thermodynamik']),
 'glossar.html': dict(
   ort='Nachschlagen · Glossar',
   typ='article', lrt='Glossar',
   titel='Glossar — physikalische Begriffe von A bis Z',
   beschreibung='Physik-Glossar der Berufsmaturität: die zentralen Begriffe von Absolutem Nullpunkt bis Zentripetalbeschleunigung, kurz erklärt und mit Formel.',
   themen=['Physik', 'Glossar', 'Fachbegriffe']),
 'kompetenzen.html': dict(
   ort='Nachschlagen · Kompetenzmatrix',
   typ='article', lrt='Kompetenzmatrix',
   titel='Kompetenzmatrix — was der Lehrplan verlangt und wo du stehst',
   beschreibung='Kompetenzmatrix Physik nach RLP-BM 2030: je Kompetenz das Material zum Lernen, Üben, Automatisieren und Verknüpfen, Prüfaufgaben und der eigene Stand.',
   themen=['Physik', 'Kompetenzmatrix', 'RLP-BM 2030', 'Selbsteinschätzung']),
 'formelsammlung.html': dict(
   ort='Nachschlagen · Formelsammlung',
   typ='article', lrt='Formelsammlung',
   titel='Formelsammlung Physik — alle Formeln nach Lerngebieten',
   beschreibung='Alle Physik-Formeln der Berufsmaturität auf einer Seite: Mechanik, Thermodynamik, Wellen und Elektrizität, geordnet nach den Lerngebieten des RLP-BM 2030.',
   themen=['Physik', 'Formelsammlung', 'Formeln', 'Berufsmaturität']),
 'leitprogramme.html': dict(
   ort='Nachschlagen · Leitprogramme',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramme — Physik im eigenen Tempo erarbeiten',
   beschreibung='Selbstlerneinheiten der Physik-Berufsmaturität: Vortest, Erklärung, '
                'Beispiel und Selbstkontrolle nach jedem Schritt, am Schluss ein Kapiteltest. '
                'Zum Vertiefen, Nachholen und für den Fernunterricht.',
   themen=['Physik', 'Leitprogramm', 'Selbststudium', 'Berufsmaturität']),
 'leitprogramme/leitprogramm-rechnen.html': dict(
   ort='Leitprogramm · Rechnen und Schliessen',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Rechnen und Schliessen — Dreisatz, Umstellen, Zehnerpotenzen',
   beschreibung='Leitprogramm zum Rechnen in der Physik: Variablen und '
                'Konstanten, direkte und indirekte Proportionalität, der '
                'Dreisatz, Gleichungen umstellen, Zehnerpotenzen und die '
                'EE-Taste, Bedingungen und Fallunterscheidungen, Kreis und '
                'Bogenmass sowie die drei Plausibilitätsproben — in acht '
                'Schritten mit Erklärclip, Simulation, Vortest und Gesamttest '
                'zur Selbstkontrolle.',
   themen=['Proportionalität', 'Dreisatz', 'Gleichungen umstellen',
           'Zehnerpotenzen', 'Bogenmass', 'Kreiszahl', 'Plausibilität',
           'Grössenordnung', 'Einheitenprobe']),
 'leitprogramme/leitprogramm-heizen.html': dict(
   ort='Leitprogramm · Heizen, Dämmen, Umwandeln',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'], noindex=True,  # veraltet seit 08.10.2026, wird entfernt
   titel='Leitprogramm Heizen, Dämmen, Umwandeln — Wirkungsgrad, Heizwert, Wärmetransport (veraltet)',
   beschreibung='Leitprogramm zur Energienutzung: Energieerhaltung und '
                'Entwertung, Wirkungsgrad und Wirkungsgrade in Serie, '
                'Heizwert und Brennstoffmenge, Wärmepumpe und Leistungszahl, '
                'Energiequellen im Vergleich sowie Leitung, Konvektion und '
                'Strahlung samt Dämmung und Treibhauseffekt — in acht '
                'Schritten mit Erklärclip, Simulation, Vortest und Gesamttest '
                'zur Selbstkontrolle.',
   themen=['Wirkungsgrad', 'Heizwert', 'Wärmepumpe', 'Leistungszahl',
           'Energiequellen', 'Wärmeleitung', 'Konvektion', 'Wärmestrahlung',
           'Treibhauseffekt', 'Dämmung']),
 'leitprogramme/leitprogramm-experimente-waerme.html': dict(
   ort='Leitprogramm · Wärme im Experiment',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Wärme im Experiment — Einstieg und Wärmekapazität',
   beschreibung='Sieben einfache Schulversuche zur Wärmelehre, gerechnet und '
                'simuliert: warum sich Metall kälter anfühlt als Holz, warum '
                'der Eiswürfel auf Aluminium schneller schmilzt, wie die '
                'Büroklammer ohne Flamme warm wird, der Wasserkocher als '
                'Messgerät für den Wirkungsgrad, Wasser gegen Speiseöl bei '
                'gleicher Heizleistung, vier Metallzylinder gleicher Masse und '
                'der Wasserballon über der Kerze — mit Vortest, Erklärclips, '
                'Simulationen und Gesamttest.',
   themen=['Wärme', 'Temperatur', 'Innere Energie', 'Wärmestrom',
           'Spezifische Wärmekapazität', 'Wärmebilanz', 'Mischtemperatur',
           'Wirkungsgrad', 'Experiment', 'Wärmeeindringzahl']),
 'leitprogramme/leitprogramm-waermemenge.html': dict(
   ort='Leitprogramm · Wärmemenge und Wärmebilanz',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'], noindex=True,  # veraltet seit 08.10.2026, wird entfernt
   titel='Leitprogramm Wärmemenge und Wärmebilanz — Temperatur, Wärme, Heizkurve (veraltet)',
   beschreibung='Leitprogramm zur Wärmelehre: Temperatur als Teilchenbewegung, '
                'Celsius und Kelvin, Wärme als übertragene Energie, die '
                'Wärmemenge Q = m · c · ΔT, Wärmebilanz und Mischtemperatur, '
                'latente Wärme beim Schmelzen und Verdampfen, die Heizkurve '
                'sowie Leistung, Wirkungsgrad und Heizwert — in acht Schritten '
                'mit Erklärclip, Simulation, Vortest und Gesamttest zur '
                'Selbstkontrolle.',
   themen=['Wärmemenge', 'Spezifische Wärmekapazität', 'Wärmebilanz',
           'Mischtemperatur', 'Latente Wärme', 'Heizkurve', 'Wirkungsgrad',
           'Heizwert', 'Temperatur', 'Kelvin']),
 'leitprogramme/leitprogramm-waermeausdehnung.html': dict(
   ort='Leitprogramm · Wärmeausdehnung',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'], noindex=True,  # veraltet seit 08.10.2026, wird entfernt
   titel='Leitprogramm Wärmeausdehnung — Feststoffe und Flüssigkeiten (veraltet)',
   beschreibung='Leitprogramm zur Wärmeausdehnung: Längen-, Flächen- und '
                'Volumenausdehnung fester Körper, warum der Volumenkoeffizient '
                'rund dreimal so gross ist wie der Längenkoeffizient, die '
                'Volumenausdehnung von Flüssigkeiten, die scheinbare Ausdehnung '
                'im Gefäss, Dichte und Temperatur sowie die Anomalie des Wassers '
                '— in acht Schritten mit Erklärclip, Simulation, Vortest und '
                'Gesamttest zur Selbstkontrolle.',
   themen=['Wärmeausdehnung', 'Längenausdehnung', 'Volumenausdehnung',
           'Ausdehnungskoeffizient', 'Scheinbare Ausdehnung', 'Dichte',
           'Anomalie des Wassers', 'Bimetall']),
 'leitprogramme/leitprogramm-ideale-gase.html': dict(
   ort='Leitprogramm · Ideale Gase',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'], noindex=True,  # veraltet seit 08.10.2026, wird entfernt
   titel='Leitprogramm Ideale Gase — Gasgesetze selbst erarbeiten (veraltet)',
   beschreibung='Leitprogramm zu den idealen Gasen: Boyle-Mariotte, Amontons und Gay-Lussac '
                'in acht Schritten zur allgemeinen Gasgleichung, mit Normbedingungen, den '
                'Grenzen des Modells, Vortest und Kapiteltest zur Selbstkontrolle.',
   themen=['Ideale Gase', 'Gasgesetze', 'Allgemeine Gasgleichung', 'Boyle-Mariotte',
           'Gay-Lussac', 'Amontons', 'Thermodynamik']),
 'leitprogramme/leitprogramm-elektrizitaet.html': dict(
   ort='Leitprogramm · Elektrizität',
   # Freigeschaltet am 03.10.2026 (nach /lp-pruefung).
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Elektrizität — Ladung, Spannung, Widerstand, Messen, Schaltungen, Gefahren',
   beschreibung='Leitprogramm zur Elektrizität in sieben Kapiteln — Ladung und Stromstärke; '
                'Spannung, Leistung und Energie; Widerstand eines Leiters; Messen und Kennlinien; '
                'Reihen- und Parallelschaltung; Schaltungen erkennen und prüfen; Gefahren und '
                'Schutzmassnahmen — mit vorgerechneten Problemen in den Erklärclips, Simulationen '
                'mit Aufgaben, Kontrollfragen im Clip, Übungen mit Rückmeldung und Gesamttest als PDF.',
   themen=['Physik', 'Elektrizität', 'Ladung', 'Stromstärke', 'Widerstand', 'Messen', 'Kennlinie',
           'Reihenschaltung', 'Parallelschaltung', 'FI-Schutzschalter', 'Leitprogramm']),
 'leitprogramme/leitprogramm-widerstand-leistung.html': dict(
   ort='Leitprogramm · Widerstand, Leistung, Energie',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'], noindex=True,  # veraltet seit 06.10.2026, wird entfernt
   titel='Leitprogramm Widerstand, Leistung, Energie — ohmsches Gesetz bis Hochspannung (veraltet)',
   beschreibung='Leitprogramm zur Elektrizität: ohmsches Gesetz und Kennlinien, richtig messen '
                'mit Ampere- und Voltmeter, Widerstand eines Leiters, elektrische Leistung, '
                'Energie und Kosten, Verlustleistung und Hochspannung — in sieben Schritten '
                'mit Erklärclips, Simulationen, Vortest und Gesamttest.',
   themen=['Physik', 'Elektrizität', 'Ohmsches Gesetz', 'Widerstand', 'Leistung',
           'Energie', 'Leitprogramm']),
 'leitprogramme/leitprogramm-schaltungen.html': dict(
   ort='Leitprogramm · Schaltungen berechnen',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'], noindex=True,  # veraltet seit 06.10.2026, wird entfernt
   titel='Leitprogramm Schaltungen berechnen — Reihe, parallel, gemischt (veraltet)',
   beschreibung='Leitprogramm zur Elektrizität: Knoten- und Maschenregel, Reihenschaltung, '
                'Spannungsteiler, Parallelschaltung mit der Kehrwertformel, gemischte '
                'Schaltungen von innen nach aussen und die Leistung einzelner Bauteile — '
                'in sechs Schritten mit Erklärclip, Simulation, Vortest und Kapiteltest.',
   themen=['Physik', 'Elektrizität', 'Reihenschaltung', 'Parallelschaltung',
           'Spannungsteiler', 'Leitprogramm']),
 'leitprogramme/leitprogramm-gefahren.html': dict(
   ort='Leitprogramm · Gefahren und Schutzmassnahmen',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'], noindex=True,  # veraltet seit 06.10.2026, wird entfernt
   titel='Leitprogramm Gefahren und Schutzmassnahmen — FI, Schutzleiter, Sicherung (veraltet)',
   beschreibung='Leitprogramm zur Elektrizität: warum die Erde zum Rückleiter wird '
                '(der Neutralleiter ist am Transformator geerdet), '
                'Wirkung auf den Menschen, FI-Schutzschalter als zusätzlicher Schutz, '
                'Schutzleiter und Leitungsschutzschalter — in sechs Schritten mit '
                'Erklärclips, Simulationen, Vortest und Gesamttest.',
   themen=['Physik', 'Elektrizität', 'Elektrische Sicherheit', 'FI-Schutzschalter',
           'Schutzleiter', 'Leitungsschutzschalter', 'Leitprogramm']),
 'leitprogramme/leitprogramm-kinematik.html': dict(
   ort='Leitprogramm · Kinematik',
   # Freigeschaltet am 04.10.2026 (nach /lp-pruefung).
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Kinematik — Geschwindigkeit, Beschleunigung, Vektoren, Fall und Wurf, Kreisbewegung',
   beschreibung='Leitprogramm zur Kinematik in fünf Kapiteln — Ort, Bahn und Geschwindigkeit; '
                'Beschleunigung und Bremsweg; Geschwindigkeit als Vektor; freier Fall und Wurf; '
                'gleichförmige Kreisbewegung — mit Erklärclips, Simulationen mit Aufgaben, '
                'Kontrollfragen im Clip, Übungen mit Rückmeldung und Gesamttest als PDF.',
   themen=['Physik', 'Kinematik', 'Geschwindigkeit', 'Beschleunigung', 'freier Fall',
           'Wurf', 'Relativbewegung', 'Kreisbewegung', 'Leitprogramm']),
 'lernpfade.html': dict(
   ort='Nachschlagen · Lernpfade',
   typ='article', lrt='Aufgabensammlung',
   titel='Lernpfade — Übungsaufgaben mit Lösungsweg',
   beschreibung='Lernpfade zur Physik der Berufsmaturität: Übungsaufgaben zu einem Teilgebiet in vier Stufen, je mit Resultat und ganzem Lösungsweg, auch als Aufgabenblatt.',
   themen=['Physik', 'Aufgaben mit Lösungen', 'Übungen', 'Berufsmaturität']),
 'lernpfade/dynamik.html': dict(
   ort='Lernpfad · 4.2 Dynamik',
   typ='article', lrt='Aufgabensammlung',
   titel='Lernpfad 4.2 Dynamik: Aufgaben mit Lösungsweg',
   beschreibung='Aufgaben zur Dynamik mit Resultat, Kräfteskizze und ganzem Lösungsweg: Kräfte, Federkraft, Reibung, Grundgesetz, schiefe Ebene, gekoppelte Körper, Kreisbewegung und Anwendungen, Berufsmaturität TALS.',
   themen=['Dynamik', 'Grundgesetz der Mechanik', 'Kräfteskizze', 'Trägheitsgesetz', 'Federkraft', 'Reibung', 'Schiefe Ebene', 'Kreisbewegung', 'Aufgaben mit Lösungen', 'Lernpfad']),
 'lernpfade/energie.html': dict(
   ort='Lernpfad · 4.3 Energie',
   typ='article', lrt='Aufgabensammlung',
   titel='Lernpfad 4.3 Energie: Aufgaben mit Lösungsweg',
   beschreibung='Aufgaben zur Energie mit Resultat und ganzem Lösungsweg: Arbeit, Energieformen, Energieerhaltung, Reibung und Motor, Leistung, Wirkungsgrad, Energiebilanz der Erde, Berufsmaturität TALS.',
   themen=['Energie', 'Arbeit', 'Energieerhaltungssatz', 'Leistung', 'Wirkungsgrad', 'Reibung', 'Spannenergie', 'Aufgaben mit Lösungen', 'Lernpfad']),
 'lernpfade/statik.html': dict(
   ort='Lernpfad · 4.4 Statik von Festkörpern',
   typ='article', lrt='Aufgabensammlung',
   titel='Lernpfad 4.4 Statik von Festkörpern: Aufgaben mit Lösungsweg',
   beschreibung='Aufgaben zur Statik mit Resultat, Kräfteskizze und ganzem Lösungsweg: Kräfte zusammensetzen und zerlegen, Seile, Drehmoment und Hebel, Auflagerkräfte, Schwerpunkt und Kippen, Berufsmaturität TALS.',
   themen=['Statik', 'Drehmoment', 'Hebelgesetz', 'Auflagerkräfte', 'Kräfteparallelogramm', 'Schwerpunkt', 'Kippen', 'Aufgaben mit Lösungen', 'Lernpfad']),
 'lernpfade/hydrostatik.html': dict(
   ort='Lernpfad · 4.5 Hydrostatik',
   typ='article', lrt='Aufgabensammlung',
   titel='Lernpfad 4.5 Hydrostatik: Aufgaben mit Lösungsweg',
   beschreibung='Aufgaben zur Hydrostatik mit Resultat und ganzem Lösungsweg: Druck, Schweredruck, Luftdruck, Manometer, Pascal’sches Gesetz, hydraulische Presse, Auftrieb, Schwimmen und Sinken, Berufsmaturität TALS.',
   themen=['Hydrostatik', 'Druck', 'Schweredruck', 'Luftdruck', 'Pascal’sches Gesetz', 'Hydraulische Presse', 'Auftrieb', 'Archimedisches Prinzip', 'Aufgaben mit Lösungen', 'Lernpfad']),
 'lernpfade/wellen.html': dict(
   ort='Lernpfad · 6.1 Wellen',
   typ='article', lrt='Aufgabensammlung',
   titel='Lernpfad 6.1 Wellen: Aufgaben mit Lösungsweg',
   beschreibung='Aufgaben zu Wellen mit Resultat und Lösungsweg: Periode, Frequenz, Wellenlänge, Wellengleichung, Schall, elektromagnetisches Spektrum, Laser, Treibhauseffekt, Berufsmaturität TALS.',
   themen=['Wellen', 'Frequenz', 'Wellenlänge', 'Wellengleichung', 'Schall', 'Elektromagnetisches Spektrum', 'Treibhauseffekt', 'Aufgaben mit Lösungen', 'Lernpfad']),
 'lernpfade/elektrizitaet.html': dict(
   ort='Lernpfad · 6.2 Elektrizität',
   typ='article', lrt='Aufgabensammlung',
   titel='Lernpfad 6.2 Elektrizität: Aufgaben mit Lösungsweg',
   beschreibung='Aufgaben zur Elektrizität mit Resultat und ganzem Lösungsweg: Ladung, Stromstärke, Spannung, Widerstand, Reihen- und Parallelschaltung, Leistung und Energie, Gefahren und Schutz, Berufsmaturität TALS.',
   themen=['Elektrizität', 'Stromstärke', 'Spannung', 'Ohmsches Gesetz', 'Spezifischer Widerstand', 'Reihenschaltung', 'Parallelschaltung', 'Elektrische Leistung', 'Aufgaben mit Lösungen', 'Lernpfad']),
 'lernpfade/kinematik.html': dict(
   ort='Lernpfad · 4.1 Kinematik des Schwerpunkts',
   typ='article', lrt='Aufgabensammlung',
   titel='Lernpfad 4.1 Kinematik des Schwerpunkts: Aufgaben mit Lösungsweg',
   beschreibung='Aufgaben zur Kinematik mit Resultat und ganzem Lösungsweg: gleichförmige und beschleunigte Bewegung, Diagramme, freier Fall, Wurf, Geschwindigkeitsvektoren, Kreisbewegung, Berufsmaturität TALS.',
   themen=['Kinematik', 'Geschwindigkeit', 'Beschleunigung', 'Freier Fall', 'Waagrechter Wurf', 'Relativbewegung', 'Kreisbewegung', 'Aufgaben mit Lösungen', 'Lernpfad']),
 'lernpfade/temperatur.html': dict(
   ort='Lernpfad · 5.1 Temperatur',
   typ='article', lrt='Aufgabensammlung',
   titel='Lernpfad 5.1 Temperatur: Aufgaben mit Lösungsweg',
   beschreibung='Aufgaben zur Temperatur mit Resultat und Lösungsweg: Teilchenmodell, Aggregatzustände, Celsius und Kelvin, absoluter Nullpunkt, Berufsmaturität TALS.',
   themen=['Temperatur', 'Teilchenmodell', 'Aggregatzustände', 'Kelvin', 'Celsius', 'Absoluter Nullpunkt', 'Aufgaben mit Lösungen', 'Lernpfad']),
 'lernpfade/waerme.html': dict(
   ort='Lernpfad · 5.2 Wärme',
   typ='article', lrt='Aufgabensammlung',
   titel='Lernpfad 5.2 Wärme: Aufgaben mit Lösungsweg',
   beschreibung='Aufgaben zur Wärme mit Resultat und ganzem Lösungsweg: Wärmekapazität, Mischungstemperatur, Schmelzen und Verdampfen, Heizwert, Wärmetransport, Berufsmaturität TALS.',
   themen=['Wärme', 'Spezifische Wärmekapazität', 'Mischungstemperatur', 'Schmelzwärme', 'Verdampfungswärme', 'Heizwert', 'Wärmetransport', 'Aufgaben mit Lösungen', 'Lernpfad']),
 'lernpfade/ausdehnung.html': dict(
   ort='Lernpfad · 5.3 Wärmeausdehnung',
   typ='article', lrt='Aufgabensammlung',
   titel='Lernpfad 5.3 Wärmeausdehnung: Aufgaben mit Lösungsweg',
   beschreibung='Aufgaben zur Wärmeausdehnung mit Resultat und ganzem Lösungsweg: Längen- und Volumenausdehnung, Zustandsgleichung idealer Gase, Druck, Volumen und Temperatur, Berufsmaturität TALS.',
   themen=['Wärmeausdehnung', 'Längenausdehnung', 'Volumenausdehnung', 'Ideales Gas', 'Zustandsgleichung', 'Aufgaben mit Lösungen', 'Lernpfad']),
 'leitprogramme/leitprogramm-dynamik.html': dict(
   ort='Leitprogramm · Dynamik',
   # Freigeschaltet am 06.10.2026 (nach /lp-pruefung).
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Dynamik — Kraft, Masse, Beschleunigung, Aufzug, Faden, Kreisbahn',
   beschreibung='Leitprogramm zur Dynamik in fünf Kapiteln — Kraft, Masse und Beschleunigung; '
                'Gesamtkraft und Trägheitsgesetz; Gewichtskraft und Aufzug; zwei Körper an einem '
                'Faden; Zentripetalkraft — mit Erklärclips, laufenden Simulationen mit Aufgaben, '
                'Kontrollfragen im Clip, Übungen mit Rückmeldung und Gesamttest als PDF.',
   themen=['Physik', 'Dynamik', 'Kraft', 'Grundgesetz', 'Trägheitsgesetz', 'Gewichtskraft',
           'Normalkraft', 'Zentripetalkraft', 'Leitprogramm']),
 'leitprogramme/leitprogramm-energie.html': dict(
   ort='Leitprogramm · Energie',
   # Freigeschaltet am 06.10.2026 (nach /lp-pruefung).
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Energie — Arbeit, Energieerhaltung, Reibung und Motor, Leistung, Energiebilanz der Erde',
   beschreibung='Leitprogramm zur Energie in sechs Kapiteln — Energie und Arbeit; Lage- und '
                'Bewegungsenergie; Energieerhaltung; Reibung und Motor; Leistung und Wirkungsgrad; '
                'die Energiebilanz der Erde — mit Erklärclips, laufenden Simulationen mit Aufgaben, '
                'Kontrollfragen im Clip, Übungen mit Rückmeldung und Gesamttest als PDF.',
   themen=['Physik', 'Energie', 'Arbeit', 'Energieerhaltung', 'Leistung', 'Wirkungsgrad',
           'Energiebilanz der Erde', 'Treibhauseffekt', 'Leitprogramm']),
 'leitprogramme/leitprogramm-statik.html': dict(
   ort='Leitprogramm · Statik',
   # Freigeschaltet am 06.10.2026 (nach /lp-pruefung).
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Statik — Kraft als Vektor, Resultierende, Haftreibung, Drehmoment, Hebelgesetz, Auflagerkräfte',
   beschreibung='Leitprogramm zur Statik in sechs Kapiteln — Kraft als Vektor; die resultierende '
                'Kraft; Kräfte am ruhenden Körper und schiefe Ebene; Drehmoment; Hebelgesetz; '
                'Auflagerkräfte — mit Erklärclips, laufenden Simulationen mit Aufgaben, '
                'Kontrollfragen im Clip, Übungen mit Rückmeldung und Gesamttest als PDF.',
   themen=['Physik', 'Statik', 'Kraft', 'Vektor', 'Resultierende', 'Drehmoment', 'Hebelgesetz',
           'Auflagerkraft', 'schiefe Ebene', 'Leitprogramm']),
 'leitprogramme/leitprogramm-hydrostatik.html': dict(
   ort='Leitprogramm · Hydrostatik',
   # Freigeschaltet am 06.10.2026 (nach /lp-pruefung).
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Hydrostatik — Druck, Schweredruck, Luftdruck, Pascal, Auftrieb, Schwimmen',
   beschreibung='Leitprogramm zur Hydrostatik in sechs Kapiteln — Druck und Druckeinheiten; '
                'Schweredruck; Luftdruck; Pascal’sches Gesetz und hydraulische Presse; Auftrieb nach '
                'Archimedes; Schwimmen, Schweben, Sinken — mit Erklärclips, laufenden Simulationen mit '
                'Aufgaben, Kontrollfragen im Clip, Übungen mit Rückmeldung und Gesamttest als PDF.',
   themen=['Physik', 'Hydrostatik', 'Druck', 'Schweredruck', 'Luftdruck', 'Pascal', 'Hydraulik',
           'Auftrieb', 'Archimedes', 'Schwimmen', 'Leitprogramm']),
 'leitprogramme/leitprogramm-temperatur.html': dict(
   ort='Leitprogramm · Temperatur',
   # Freigeschaltet am 08.10.2026 (nach /lp-pruefung).
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Temperatur — Teilchenbewegung, Aggregatzustände, Celsius und Kelvin',
   beschreibung='Leitprogramm zur Temperatur — Temperatur und Teilchenbewegung; Aggregatzustände; '
                'Celsius- und Kelvin-Skala und das Umrechnen — mit Erklärclips, laufenden Simulationen '
                'mit Aufgaben, Kontrollfragen im Clip, Übungen mit Rückmeldung und Gesamttest als PDF.',
   themen=['Physik', 'Wärmelehre', 'Temperatur', 'Teilchenmodell', 'Aggregatzustand', 'Celsius',
           'Kelvin', 'absoluter Nullpunkt', 'Leitprogramm']),
 'leitprogramme/leitprogramm-waerme.html': dict(
   ort='Leitprogramm · Wärme',
   # Freigeschaltet am 08.10.2026 (nach /lp-pruefung).
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Wärme — Wärmemenge, Wärmebilanz, latente Wärme, Heizwert, Energiesysteme, Wärmetransport, Treibhauseffekt',
   beschreibung='Leitprogramm zur Wärme — Wärme und Temperatur; Wärmemenge und Wärmebilanz; '
                'latente Wärme und Heizkurve; Heizwert und Wirkungsgrad; erneuerbare und andere '
                'Energiesysteme; Wärmetransport; Treibhauseffekt — mit Erklärclips, laufenden '
                'Simulationen mit Aufgaben, Kontrollfragen im Clip, Übungen mit Rückmeldung und Gesamttest als PDF.',
   themen=['Physik', 'Wärmelehre', 'Wärme', 'Wärmemenge', 'Wärmebilanz', 'latente Wärme', 'Heizwert',
           'Wirkungsgrad', 'erneuerbare Energien', 'Wärmetransport', 'Treibhauseffekt', 'Leitprogramm']),
 'leitprogramme/leitprogramm-wellen.html': dict(
   ort='Leitprogramm · Wellen',
   # Freigeschaltet am 09.10.2026 (nach /lp-pruefung).
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Wellen — Schwingung und Welle, Wellengleichung, Wellentypen, Schall, elektromagnetisches Spektrum, Treibhauseffekt',
   beschreibung='Leitprogramm zu den Wellen — Schwingung und Welle; Frequenz, Periode, Wellenlänge '
                'und Wellengleichung; mechanische Wellen, Schall und elektromagnetische Wellen; '
                'Spektrum, atomare Emission und Laser; wellenlängenabhängige Absorption und '
                'Treibhauseffekt — mit Erklärclips, laufenden Simulationen mit Aufgaben, '
                'Kontrollfragen im Clip, Übungen mit Rückmeldung und Gesamttest als PDF.',
   themen=['Physik', 'Wellen', 'Schwingung', 'Frequenz', 'Wellenlänge', 'Wellengleichung',
           'Schall', 'elektromagnetisches Spektrum', 'Laser', 'Treibhauseffekt', 'Leitprogramm']),
 'leitprogramme/leitprogramm-ausdehnung.html': dict(
   ort='Leitprogramm · Wärmeausdehnung und Gase',
   # Freigeschaltet am 08.10.2026 (nach /lp-pruefung).
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Wärmeausdehnung und Gase — Längen- und Volumenausdehnung, ideales Gas',
   beschreibung='Leitprogramm zur Wärmeausdehnung — Längenausdehnung; Volumenausdehnung von '
                'Festkörpern und Flüssigkeiten; Anomalie des Wassers und Meeresspiegel; ideales Gas '
                'bei Druck-, Volumen- und Temperaturänderungen — mit Erklärclips, laufenden Simulationen '
                'mit Aufgaben, Kontrollfragen im Clip, Übungen mit Rückmeldung und Gesamttest als PDF.',
   themen=['Physik', 'Wärmelehre', 'Wärmeausdehnung', 'Längenausdehnung', 'Volumenausdehnung',
           'Anomalie des Wassers', 'ideales Gas', 'Boyle-Mariotte', 'Gay-Lussac', 'Leitprogramm']),
 'leitprogramme/uebungstest-waermelehre.html': dict(
   ort='Leitprogramm · Übungstest Wärmelehre',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit', 'Übungsaufgaben'],
   titel='Leitprogramm Übungstest Wärmelehre — fünfzehn Aufgaben mit Erklärclip',
   beschreibung='Ein vollständiger Übungsbogen zur Wärmelehre, Aufgabe für Aufgabe '
                'aufgelöst: Einheiten und Dichte, Längen-, Flächen- und '
                'Volumenausdehnung, das ideale Gasgesetz mit Prozenten und '
                'Normbedingungen, Wärmebilanz mit Phasenwechsel und die Heizkurve — '
                'fünfzehn Aufgaben mit je einem vertonten Erklärclip, Musterlösung '
                'und Hinweis auf den typischen Fehler.',
   themen=['Wärmelehre', 'Wärmeausdehnung', 'Ideales Gas', 'Wärmebilanz',
           'Heizkurve', 'Dichte', 'Übungsaufgaben', 'Leitprogramm']),
 'leitprogramme/leitprogramm-vorwissen.html': dict(
   ort='Leitprogramm · Grössen, Messen, Druck',
   typ='article', lrt=['Leitprogramm', 'Selbstlerneinheit'],
   titel='Leitprogramm Grössen, Messen, Druck — das Vorwissen selbst erarbeiten',
   beschreibung='Leitprogramm zum physikalischen Vorwissen: Zahlenwert und Einheit, '
                'Vorsilben als Zehnerpotenzen, Flächen und Volumen, Runden auf drei '
                'signifikante Stellen, Masse und Gewichtskraft, Dichte, Druck und '
                'Überdruck — in acht Schritten mit Erklärclip, Simulation, Vortest '
                'und Gesamttest zur Selbstkontrolle.',
   themen=['Vorwissen', 'Grössen und Einheiten', 'Vorsilben', 'Signifikante Stellen',
           'Dichte', 'Druck', 'Überdruck', 'Gewichtskraft']),
 'clips.html': dict(
   ort='Nachschlagen · Clips',
   typ='article', lrt=['Lernvideo', 'Animation'],
   titel='Clips — kurze Animationen zu den Rechenwegen',
   beschreibung='Kurze Animationen der Physik-Berufsmaturität: Ein Clip baut einen '
                'Gedankengang Schritt für Schritt auf, mit Farbführung und Text zum '
                'Mitlesen. Nach Lerngebieten geordnet.',
   themen=['Physik', 'Erklärclips', 'Animationen']),
 # Unverlinkt und nicht indexiert (HOWTO-uebungspruefung.md, Schritt 6b):
 # keine Karte, kein Eintrag im Suchindex, kein Sitemap-Eintrag — aber ein
 # Eintrag hier, damit Beschreibung, canonical und die Robots-Marke gesetzt
 # sind und die Seite beim naechsten Abgleich nicht vergessen wird.
 'loesungen/gravitation-und-elektronen-im-feld.html': dict(
   fuss=False,  # eigenstaendige Seite ohne style.css, eigener Abschluss; unverlinkt (noindex)
   typ='article', lrt=['Lösungsblatt', 'Übungsaufgaben'], noindex=True,
   titel='Lösungen: Gravitation und Elektronen im Feld',
   beschreibung='Zwei Aufgabenblätter Schritt für Schritt gelöst: Gravitationsfeldstärke '
                'mit der Höhe, halbe Fluchtgeschwindigkeit, der Asteroid Pulcova mit seinem '
                'Möndchen — und Aufgabe 262 zu Elektronen im Plattenkondensator, '
                'Geschwindigkeitsfilter und Kreisbahn. Mit Erklärclips und Simulationen.',
   themen=['Physik', 'Gravitation', 'Plattenkondensator', 'Lorentzkraft', 'Lösungen']),
 'rechtliches.html': dict(
   ort='Nachschlagen · Rechtliches &amp; Datenschutz',
   typ='website', noindex=False,
   titel='Rechtliches & Datenschutz',
   beschreibung='Verantwortlichkeit, Haftung, Lizenz und Datenschutz von Physik begreifbar — ohne Cookies, ohne Tracking.',
   themen=['Impressum', 'Datenschutz']),
 'feedback.html': dict(
   fuss=False,  # eigener kleiner Fuss in der Formularkarte; Datei mit Mathe geteilt (KERN)
   typ='website',
   titel='Kontakt & Feedback',
   beschreibung='Fehler melden, Verbesserungen vorschlagen oder Rückmeldung geben zu Physik begreifbar — ohne Anmeldung, Name und E-Mail freiwillig.',
   themen=['Kontakt', 'Feedback']),
 'simulationen.html': dict(
   ort='Nachschlagen · Simulationen',
   typ='article', lrt='Simulation',
   titel='Simulationen — Physik zum Beobachten und Verändern',
   beschreibung='Simulationen der Physik-Berufsmaturität auf eigenen Seiten: Vorgänge beobachten, Grössen verändern und die Wirkung sehen — je verlinkt aus dem passenden Abschnitt.',
   themen=['Physik', 'Simulation', 'Interaktiv', 'Berufsmaturität']),
 'praesentationen.html': dict(
   ort='Nachschlagen · Präsentationen',
   typ='article', lrt='Präsentation',
   titel='Präsentationen — Foliensätze für den Physikunterricht',
   beschreibung='Präsentationen der Physik-Berufsmaturität: Foliensätze für den Beamer mit bewegten Bildern, Reglern und typischen Aufgaben, verlinkt aus dem passenden Abschnitt.',
   themen=['Physik', 'Präsentation', 'Unterricht', 'Berufsmaturität']),
 'praesentationen/kinematik.html': dict(
   ort='Präsentationen · Kinematik',
   typ='article', lrt='Präsentation',
   titel='Kinematik — Präsentation: Bewegung, Fall und Wurf',
   beschreibung='Foliensatz zur Kinematik: Momentangeschwindigkeit, Galileis Rinne, Bewegungsgesetze, Anhalteweg, freier Fall und Würfe, mit Animationen und typischen Aufgaben.',
   themen=['Kinematik', 'Geschwindigkeit', 'Beschleunigung', 'Bewegungsdiagramme', 'Anhalteweg', 'Freier Fall', 'Wurf', 'Präsentation']),
 'praesentationen/kreisbewegung.html': dict(
   ort='Präsentationen · Kreisbewegungen',
   typ='article', lrt='Präsentation',
   titel='Kreisbewegungen — Präsentation: Drehzahl, Winkelgeschwindigkeit, Zentripetalbeschleunigung',
   beschreibung='Foliensatz zur Kreisbewegung: Drehzahl, Bogenmass, Winkelgeschwindigkeit, Zentripetalbeschleunigung und die Bahn der ISS, mit Animationen und typischen Aufgaben.',
   themen=['Kreisbewegung', 'Drehzahl', 'Bogenmass', 'Winkelgeschwindigkeit', 'Zentripetalbeschleunigung', 'Satellit', 'Präsentation']),
 'praesentationen/fluidstatik.html': dict(
   ort='Präsentationen · Fluidstatik',
   typ='article', lrt='Präsentation',
   titel='Fluidstatik — Präsentation: Dichte, Druck und Auftrieb',
   beschreibung='Foliensatz zur Hydrostatik: Dichte, Druck, Hebebühne, Schweredruck, Paradoxon, Barometer, Auftrieb und Schwimmen, mit Animationen und typischen Aufgaben.',
   themen=['Hydrostatik', 'Dichte', 'Druck', 'Schweredruck', 'Luftdruck', 'Pascal', 'Auftrieb', 'Archimedes', 'Präsentation']),
 'praesentationen/dynamik.html': dict(
   ort='Präsentationen · Dynamik',
   typ='article', lrt='Präsentation',
   titel='Dynamik — Präsentation: Kräfte, Newtons Gesetze und Kreisbewegung',
   beschreibung='Foliensatz zur Dynamik: Federkraft, Reibung, Luftwiderstand, Newtons Gesetze, Lift, schiefe Ebene und Zentripetalkraft, mit Animationen und typischen Aufgaben.',
   themen=['Dynamik', 'Federkraft', 'Reibung', 'Luftwiderstand', 'Newtonsche Gesetze', 'Schiefe Ebene', 'Zentripetalkraft', 'Präsentation']),
 'praesentationen/energie.html': dict(
   ort='Präsentationen · Energie',
   typ='article', lrt='Präsentation',
   titel='Energie — Präsentation: Arbeit, Energieerhaltung und Leistung',
   beschreibung='Foliensatz zur Energie: Arbeit, Energieformen, Energieerhaltung mit Reibung, Leistung, Wirkungsgrad und Energiebilanz der Erde, mit Animationen und Aufgaben.',
   themen=['Energie', 'Arbeit', 'Potentielle Energie', 'Kinetische Energie', 'Spannenergie', 'Energieerhaltung', 'Leistung', 'Wirkungsgrad', 'Energiebilanz der Erde', 'Präsentation']),
 'praesentationen/statik.html': dict(
   ort='Präsentationen · Statik',
   typ='article', lrt='Präsentation',
   titel='Statik — Präsentation: Kräfte, Drehmoment und Gleichgewicht',
   beschreibung='Foliensatz zur Statik: Kraftvektoren, Kräftegleichgewicht, schiefe Ebene, Drehmoment, Hebel, Auflagerkräfte und Schwerpunkt, mit Animationen und Aufgaben.',
   themen=['Statik', 'Kraftvektor', 'Resultierende', 'Kräftegleichgewicht', 'Drehmoment', 'Hebelgesetz', 'Auflagerkräfte', 'Schwerpunkt', 'Präsentation']),
 'praesentationen/thermodynamik.html': dict(
   ort='Präsentationen · Thermodynamik',
   typ='article', lrt='Präsentation',
   titel='Thermodynamik — Präsentation: Temperatur, Wärme und Gase',
   beschreibung='Foliensatz zur Wärmelehre: Teilchenmodell, Kelvin, Wärmeausdehnung, Gasgesetz, Wärmebilanz, Heizkurve, Wärmetransport und Wärmepumpe, mit Animationen.',
   themen=['Thermodynamik', 'Temperatur', 'Wärmeausdehnung', 'Gasgesetz', 'Wärmekapazität', 'Mischtemperatur', 'Heizkurve', 'Wärmetransport', 'Wirkungsgrad', 'Wärmepumpe', 'Präsentation']),
 'praesentationen/wellen.html': dict(
   ort='Präsentationen · Schwingungen und Wellen',
   typ='article', lrt='Präsentation',
   titel='Schwingungen und Wellen — Präsentation: Schall, Licht und stehende Wellen',
   beschreibung='Foliensatz zu Schwingungen und Wellen: laufende und stehende Wellen, Schall, Echo, elektromagnetisches Spektrum, Laser und Treibhauseffekt, mit Animationen.',
   themen=['Schwingung', 'Welle', 'Wellengleichung', 'Schall', 'Echo', 'Stehende Welle', 'Elektromagnetisches Spektrum', 'Laser', 'Treibhauseffekt', 'Präsentation']),
 'praesentationen/elektrizitaet.html': dict(
   ort='Präsentationen · Elektrizität',
   typ='article', lrt='Präsentation',
   titel='Elektrizität — Präsentation: Strom, Spannung, Widerstand und Schutz',
   beschreibung='Foliensatz zur Elektrizität: Ladung, Stromstärke, Spannung, Widerstand, Reihen- und Parallelschaltung, Leistung, Energie und FI-Schutzschalter, mit Animationen.',
   themen=['Elektrizität', 'Stromstärke', 'Spannung', 'Widerstand', 'Ohmsches Gesetz', 'Reihenschaltung', 'Parallelschaltung', 'Elektrische Leistung', 'FI-Schutzschalter', 'Präsentation']),
 'werkzeuge.html': dict(
   ort='Nachschlagen · Werkzeuge',
   typ='article', lrt='Werkzeug',
   titel='Werkzeuge — Trainer und Rechner für die Physik',
   beschreibung='Werkzeuge der Physik-Berufsmaturität: Trainer und Rechner für eigene Aufgaben und Messwerte — zum Üben mit Rückmeldung, je verlinkt aus dem passenden Abschnitt.',
   themen=['Physik', 'Übungsgenerator', 'Trainer', 'Berufsmaturität']),
 'werkzeuge/einheitentrainer.html': dict(
   ort='Werkzeuge · Einheitentrainer',
   typ='article', lrt='Werkzeug',
   beschreibung='Einheiten umrechnen üben: Übungsgenerator für Länge, Fläche, Volumen, Masse, Zeit, Tempo, Kraft, Druck, Energie, Leistung, Dichte und Temperatur.',
   themen=['Einheiten umrechnen', 'Übungsgenerator', 'Einheitenpräfixe', 'Zehnerpotenzen', 'SI-Einheiten']),
 'werkzeuge/bewegungsdiagramme.html': dict(
   ort='Werkzeuge · Bewegungsdiagramme',
   typ='article', lrt='Werkzeug',
   beschreibung='Bewegungsdiagramme üben: s-t-, v-t- und a-t-Diagramm zuordnen, Steigung und Fläche ablesen, Bewegungen aus Worten erkennen, mit Rückmeldung.',
   themen=['Bewegungsdiagramm', 's-t-Diagramm', 'v-t-Diagramm', 'Geschwindigkeit', 'Beschleunigung', 'Kinematik']),
 'werkzeuge/fall-und-wurf.html': dict(
   ort='Werkzeuge · Fall und Wurf',
   typ='article', lrt='Werkzeug',
   beschreibung='Fall und Wurf üben: Diagramme zu freiem Fall, senkrechtem, waagrechtem und schiefem Wurf zuordnen, Scheitel und Aufprall finden, Werte ablesen, mit Rückmeldung.',
   themen=['freier Fall', 'senkrechter Wurf', 'waagrechter Wurf', 'schiefer Wurf', 'Bahnkurve', 'Bewegungsdiagramm', 'Kinematik']),
 'werkzeuge/formeln-umstellen.html': dict(
   ort='Werkzeuge · Formeln umstellen',
   typ='article', lrt='Werkzeug',
   beschreibung='Formeln umstellen üben: rund 40 Physikformeln Schritt für Schritt nach jeder Grösse auflösen oder umstellen und einsetzen, mit Rückmeldung.',
   themen=['Formeln umstellen', 'Gleichungen umstellen', 'Waage-Prinzip', 'Einheitenprobe']),
 'werkzeuge/freischneiden.html': dict(
   ort='Werkzeuge · Freischneiden',
   typ='article', lrt='Werkzeug',
   beschreibung='Freischneiden und Kräfteplan üben: Kräfte auf Kiste, Rampe, Seil und Karussell einzeichnen, im Massstab Spitze an Fuss setzen und Beträge ablesen.',
   themen=['Freischneiden', 'Kräfteplan', 'Kräfte', 'Normalkraft', 'Reibungskraft', 'Resultierende Kraft', 'Schiefe Ebene']),
 'werkzeuge/schaltungen-zusammenfassen.html': dict(
   ort='Werkzeuge · Schaltungen zusammenfassen',
   typ='article', lrt='Werkzeug',
   beschreibung='Widerstandsschaltungen üben: Kurzformel, Ersatzwiderstand, Teilströme und Teilspannungen, Voltmeter und Amperemeter richtig einsetzen, mit Rückmeldung.',
   themen=['Reihenschaltung', 'Parallelschaltung', 'Ersatzwiderstand', 'Gemischte Schaltung', 'Ohmsches Gesetz', 'Voltmeter', 'Amperemeter']),
 'werkzeuge/was-passiert-wenn.html': dict(
   ort='Werkzeuge · Was passiert, wenn …?',
   typ='article', lrt='Werkzeug',
   beschreibung='Proportionales Denken üben: vorhersagen, wie sich Bremsweg, Energie, Druck oder Strom ändern, wenn eine Grösse verdoppelt oder halbiert wird, mit Rückmeldung.',
   themen=['Proportionalität', 'indirekt proportional', 'quadratischer Zusammenhang', 'Formeln verstehen', 'Graphen']),
 'werkzeuge/geschwindigkeitsvektoren.html': dict(
   ort='Werkzeuge · Geschwindigkeitsvektoren',
   typ='article', lrt='Werkzeug',
   beschreibung='Geschwindigkeitsvektoren üben: auf dem Gitter addieren, Relativgeschwindigkeit und Vorhaltewinkel finden, Kreisbewegung einzeichnen, mit Rückmeldung.',
   themen=['Vektoraddition', 'Relativbewegung', 'Geschwindigkeit', 'Kreisbewegung', 'Zentripetalbeschleunigung', 'Kinematik']),
 'werkzeuge/energiebilanzen.html': dict(
   ort='Werkzeuge · Energiebilanzen',
   typ='article', lrt='Werkzeug',
   beschreibung='Energiebilanzen üben: potentielle, kinetische, Spann- und innere Energie als Balken setzen, Vorgänge deuten und mit dem Energiesatz rechnen, mit Rückmeldung.',
   themen=['Energieerhaltung', 'potentielle Energie', 'kinetische Energie', 'Spannenergie', 'Reibung', 'Energiebilanz']),
 'werkzeuge/drehmoment-und-gleichgewicht.html': dict(
   ort='Werkzeuge · Drehmoment und Gleichgewicht',
   typ='article', lrt='Werkzeug',
   beschreibung='Drehmoment üben: Hebelarm erkennen, Wippe ausgleichen, Kräfte am Balken ansetzen, Momentenbilanz und Auflagerkräfte berechnen, mit Rückmeldung.',
   themen=['Drehmoment', 'Hebelarm', 'Hebelgesetz', 'Auflagerkräfte', 'Statik', 'Gleichgewicht']),
 'werkzeuge/druck-und-auftrieb.html': dict(
   ort='Werkzeuge · Druck und Auftrieb',
   typ='article', lrt='Werkzeug',
   beschreibung='Druck und Auftrieb üben: Schweredruck vergleichen, Schwimmen und Sinken vorhersagen, hydraulische Presse und U-Rohr berechnen, mit Rückmeldung.',
   themen=['Schweredruck', 'hydrostatisches Paradoxon', 'Auftrieb', 'Archimedes', 'hydraulische Presse', 'U-Rohr']),
 'werkzeuge/teilchenbilder.html': dict(
   ort='Werkzeuge · Teilchenbilder und Temperatur',
   typ='article', lrt='Werkzeug',
   beschreibung='Teilchenmodell und Temperatur üben: Teilchenbild zum Vorgang wählen, Aussagen zu Wärme und Temperatur prüfen, Celsius und Kelvin umrechnen, mit Rückmeldung.',
   themen=['Teilchenmodell', 'Temperatur', 'Aggregatzustände', 'Celsius', 'Kelvin', 'innere Energie']),
 'werkzeuge/temperaturverlaeufe.html': dict(
   ort='Werkzeuge · Temperaturverläufe',
   typ='article', lrt='Werkzeug',
   beschreibung='Heizkurven üben: Temperaturverläufe zuordnen, selbst zeichnen und auslesen, Mischtemperatur und latente Wärme berechnen, mit Rückmeldung zu typischen Fehlern.',
   themen=['Heizkurve', 'Temperaturverlauf', 'latente Wärme', 'spezifische Wärmekapazität', 'Mischtemperatur']),
 'werkzeuge/ausdehnung-und-gase.html': dict(
   ort='Werkzeuge · Ausdehnung und Gase',
   typ='article', lrt='Werkzeug',
   beschreibung='Gasgesetz und Wärmeausdehnung üben: p-V-, V-T- und p-T-Diagramm zuordnen, Druck und Volumen in Kelvin berechnen, Ausdehnung vorhersagen, mit Rückmeldung.',
   themen=['ideales Gas', 'Gasgesetz', 'isotherm', 'isobar', 'isochor', 'Wärmeausdehnung']),
 'werkzeuge/wellenbilder.html': dict(
   ort='Werkzeuge · Wellenbilder',
   typ='article', lrt='Werkzeug',
   beschreibung='Wellen üben: Momentbild und Zeitdiagramm unterscheiden, Wellenlänge und Periode ablesen, Teilchen verfolgen, Quer- und Längswellen einordnen, mit Rückmeldung.',
   themen=['Welle', 'Wellenlänge', 'Periode', 'Momentbild', 'Zeitdiagramm', 'Querwelle', 'Längswelle']),
 'simulationen/bungee-sprung.html': dict(
   ort='Simulationen · Bungee-Sprung',
   typ='article', lrt='Simulation',
   titel='Bungee-Jumping – Physik interaktiv',
   beschreibung='Bungee-Sprung simulieren: Gewichtskraft, Seilkraft, Geschwindigkeit, Beschleunigung und Energien am elastischen Seil verfolgen, Masse und Seil verändern.',
   themen=['Bungee-Sprung', 'Federkraft', 'Hookesches Gesetz', 'Grundgesetz der Mechanik', 'Energieerhaltung', 'Elastische Energie']),
 'simulationen/schiefe-ebene.html': dict(
   ort='Simulationen · Schiefe Ebene',
   typ='article', lrt='Simulation',
   titel='Schiefe Ebene – Kräfte, Reibung und Energie',
   beschreibung='Block auf der schiefen Ebene simulieren: Haften oder Rutschen, Gewichtskraft zerlegen, Normal- und Reibungskraft, Bremsweg und Energien mit Reibung verfolgen.',
   themen=['Schiefe Ebene', 'Hangabtriebskraft', 'Normalkraft', 'Haftreibung', 'Gleitreibung', 'Freischneiden', 'Energieerhaltung']),
 'simulationen/virtuelles-elektrolabor.html': dict(
   ort='Simulationen · Virtuelles Elektrolabor',
   typ='article', lrt='Simulation',
   titel='Virtuelles Elektrolabor',
   beschreibung='Messübung im virtuellen Elektrolabor: Widerstände, Spannungen und Kennlinien an Laborposten messen, Reihen-, Parallel- und gemischte Schaltungen auswerten.',
   themen=['Messen', 'Ohmmeter', 'Voltmeter', 'Netzgerät', 'Reihenschaltung', 'Parallelschaltung', 'Kennlinie', 'Spannungsteiler']),
 'simulationen/anhalteweg.html': dict(
   ort='Simulationen · Anhalteweg',
   typ='article', lrt='Simulation',
   titel='Anhalteweg – Reaktion und Bremsen',
   beschreibung='Anhalteweg simulieren: Reaktionsweg und Bremsweg eines Autos, Aufprallgeschwindigkeit am Hindernis, Vergleichsfahrzeug und Diagramme s(t), v(t), a(t), v(s).',
   themen=['Anhalteweg', 'Reaktionsweg', 'Bremsweg', 'Reaktionszeit', 'Gleichförmige Bewegung', 'Gleichmässig beschleunigte Bewegung', 'Bewegungsdiagramme']),
 'simulationen/turmdrehkran.html': dict(
   ort='Simulationen · Turmdrehkran',
   typ='article', lrt='Simulation',
   titel='Turmdrehkran – Gleichgewicht der Momente und Kippgrenze',
   beschreibung='Turmdrehkran simulieren: Die Laufkatze fährt mit der Last nach aussen. Auflagerkräfte, Drehmomente, Standsicherheit und Traglastkurve bis zur Kippgrenze verfolgen.',
   themen=['Turmdrehkran', 'Drehmoment', 'Hebelarm', 'Auflagerkräfte', 'Momentengleichgewicht', 'Kippgrenze', 'Standsicherheit', 'Traglastkurve']),
 'simulationen/tauchfahrt.html': dict(
   ort='Simulationen · Tauchfahrt',
   typ='article', lrt='Simulation',
   titel='Tauchfahrt – U-Boot zwischen Schwimmen, Schweben und Sinken',
   beschreibung='U-Boot steuern: Ballasttanks fluten und lenzen, Auftrieb, Gewichtskraft und Druck in jeder Tiefe verfolgen – Schwimmen, Schweben und Sinken in Echtzeit.',
   themen=['Auftrieb', 'Archimedisches Prinzip', 'Schwimmen Schweben Sinken', 'Schweredruck', 'Hydrostatischer Druck', 'U-Boot', 'Ballasttank', 'Mittlere Dichte']),
 'simulationen/temperaturausgleich.html': dict(
   ort='Simulationen · Temperaturausgleich',
   typ='article', lrt='Simulation',
   titel='Temperaturausgleich im Teilchenmodell – Wärme und Temperatur',
   beschreibung='Zwei Gase im Teilchenmodell: Trennwand isolierend, wärmeleitend oder entfernt. Temperatur als mittlere Bewegungsenergie, Wärme als durch Stösse übertragene Energie.',
   themen=['Temperatur', 'Wärme', 'Teilchenmodell', 'Thermisches Gleichgewicht', 'Mischtemperatur', 'Kelvin-Skala', 'Energieerhaltung']),
 'simulationen/eis-im-getraenk.html': dict(
   ort='Simulationen · Eis im Getränk',
   typ='article', lrt='Simulation',
   titel='Eis im Getränk – Wärmebilanz mit Schmelzen',
   beschreibung='Eiswürfel im Getränk simulieren: Wärmebilanz mit Schmelzen, Plateau bei 0 °C im Temperaturverlauf, Energiekonto, Mischtemperatur oder Resteis, Vergleich mit Metall.',
   themen=['Wärmebilanz', 'Mischtemperatur', 'Schmelzwärme', 'Latente Wärme', 'Spezifische Wärmekapazität', 'Thermisches Gleichgewicht', 'Phasenübergang']),
 'simulationen/wetterballon.html': dict(
   ort='Simulationen · Wetterballon',
   typ='article', lrt='Simulation',
   titel='Wetterballon – ein Gas steigt durch die Atmosphäre',
   beschreibung='Wetterballon steigt durch die Standardatmosphäre: Druck, Temperatur und Volumen ändern sich gleichzeitig – allgemeines Gasgesetz mit p-V-Diagramm und Teilchenbild.',
   themen=['Wetterballon', 'Ideales Gas', 'Allgemeines Gasgesetz', 'Standardatmosphäre', 'Luftdruck', 'Boyle-Mariotte', 'Kelvin']),
 'simulationen/wellenwanne.html': dict(
   ort='Simulationen · Wellenwanne',
   typ='article', lrt='Simulation',
   titel='Wellenwanne – Wellen in der Fläche',
   beschreibung='Wellenwanne von oben: Kreiswellen und ebene Wellen beobachten, Wellenlänge und Periode messen, c = λ · f prüfen, Interferenz zweier Quellen und Beugung am Spalt.',
   themen=['Wellenwanne', 'Kreiswelle', 'Wellenlänge', 'Phasengeschwindigkeit', 'Interferenz', 'Gangunterschied', 'Beugung']),
 'simulationen/mechanik-3d.html': dict(
   ort='Simulationen · Mechanik zum Anfassen',
   typ='article', lrt='Simulation',
   titel='Mechanik zum Anfassen (3D)',
   beschreibung='Sechs drehbare 3D-Modelle zur Mechanik: Wurf, Luftkissenbahn, Kettenkarussell, Achterbahn, Flaschenzug und Hebebühne, je mit Auftrag, Rechnung und Frage.',
   themen=['Schiefer Wurf', 'Bewegungsgesetz', 'Zentripetalkraft', 'Energieerhaltung', 'Flaschenzug', 'Prinzip von Pascal']),
 'simulationen/waerme-3d.html': dict(
   ort='Simulationen · Wärme zum Anfassen',
   typ='article', lrt='Simulation',
   titel='Wärme zum Anfassen (3D)',
   beschreibung='Sechs drehbare 3D-Modelle zur Wärme: Gaszylinder, Eis und Dampf, Thermosflasche, Viertaktmotor, Wärmepumpe und Dehnungsfuge, mit Aufträgen und Diagrammen.',
   themen=['Gasgesetz', 'Heizkurve', 'Wärmetransport', 'Wirkungsgrad', 'Wärmepumpe', 'Längenausdehnung']),
 'simulationen/waermepumpe-3d.html': dict(
   ort='Simulationen · Wärmepumpe',
   typ='article', lrt='Simulation',
   titel='Wärmepumpe im 3D-Modell',
   beschreibung='Wärmepumpe im drehbaren 3D-Modell: dem Kältemittel durch Verdampfer, Kompressor, Kondensator und Ventil folgen, heizen, kühlen und die Leistungszahl lesen.',
   themen=['Wärmepumpe', 'Leistungszahl', 'Kältemittel', 'Verdampfen', 'Kondensieren']),
 'simulationen/verbrennungsmotor-3d.html': dict(
   ort='Simulationen · Gasgesetz im Motor',
   typ='article', lrt='Simulation',
   titel='Gasgesetz im Motor (3D)',
   beschreibung='Viertakt- und Zweitaktmotor im drehbaren 3D-Modell: Druck, Volumen und Temperatur je Takt, p-V-Diagramm, Rechenaufgaben zum Gasgesetz und eigene Versuche.',
   themen=['Allgemeines Gasgesetz', 'Viertaktmotor', 'Zweitaktmotor', 'Druck-Volumen-Diagramm', 'Verdichtung']),
 'simulationen/wellen-3d.html': dict(
   ort='Simulationen · Wellen zum Anfassen',
   typ='article', lrt='Simulation',
   titel='Wellen zum Anfassen (3D)',
   beschreibung='Vier drehbare 3D-Modelle zu Wellen: Wellenmaschine mit Reflexion, Lautsprecher mit Interferenz, Doppelspalt mit Licht und elektromagnetische Welle im Spektrum.',
   themen=['Welle', 'Reflexion', 'Stehende Welle', 'Schall', 'Interferenz', 'Doppelspalt', 'Elektromagnetisches Spektrum']),
 'simulationen/strom-3d.html': dict(
   ort='Simulationen · Strom zum Anfassen',
   typ='article', lrt='Simulation',
   titel='Strom zum Anfassen (3D)',
   beschreibung='Drei drehbare 3D-Modelle zum Strom: Elektronen im Draht, Reihen- und Parallelschaltung mit Spannung als Höhe, Schutzleiter und FI-Schutzschalter im Haushalt.',
   themen=['Stromstärke', 'Ohmsches Gesetz', 'Leiterwiderstand', 'Reihenschaltung', 'Parallelschaltung', 'FI-Schutzschalter']),
 'simulationen/ladungen-trennen-3d.html': dict(
   ort='Simulationen · Ladungen trennen',
   typ='article', lrt='Simulation',
   titel='Ladungen trennen (3D)',
   beschreibung='Sechs Wege, Ladungen zu trennen, im drehbaren 3D-Modell: Reibung, Druck, Hitze, Licht, Chemie und Magnet, je mit Gerät aus dem Alltag, Rechnung und Frage.',
   themen=['Ladungstrennung', 'Spannung', 'Bandgenerator', 'Piezoeffekt', 'Thermoelement', 'Solarzelle', 'Akku', 'Generator']),
 'simulationen/wirkungen-des-stroms-3d.html': dict(
   ort='Simulationen · Was Strom bewirkt',
   typ='article', lrt='Simulation',
   titel='Was Strom bewirkt (3D)',
   beschreibung='Sieben Wirkungen des Stroms im drehbaren 3D-Modell: Trennung, Schall, Wärme, Kälte, Licht, Chemie und Bewegung, je mit Gerät, Blick ins Innere und Rechnung.',
   themen=['Wirkungen des Stroms', 'Wärmewirkung', 'Leuchtdiode', 'Elektrolyse', 'Peltier-Element', 'Ultraschall', 'Elektromotor']),
 'simulationen/motoren-generatoren-3d.html': dict(
   ort='Simulationen · Elektromotoren und Generatoren im Alltag',
   typ='article', lrt='Simulation',
   titel='Elektromotoren und Generatoren im Alltag (3D)',
   beschreibung='Sechs aufgeschnittene Geräte im 3D-Modell: Staubsauger, Kühlschrank, Waschmaschine, Velodynamo, Autolichtmaschine und Kurbellampe, mit Kraft und Induktion.',
   themen=['Elektromotor', 'Generator', 'Induktion', 'Drehfeld', 'Kommutator', 'Gleichrichter', 'Drehmoment']),
 'simulationen/gefahren-und-schutz-3d.html': dict(
   ort='Simulationen · Gefahren und Schutz',
   typ='article', lrt='Simulation',
   titel='Gefahren und Schutz (3D)',
   beschreibung='Acht gefährliche Situationen mit Strom im 3D-Modell: Tankwagen, Elektronik, Blitz, Rost, Kabelrolle, Kurzschluss, Stromschlag und Fernleitung, mit Schutz.',
   themen=['Elektrische Gefahren', 'Erdung', 'Blitzschutz', 'Kurzschluss', 'Leitungsschutzschalter', 'FI-Schutzschalter', 'Körperstrom', 'Leitungsverluste']),
 'simulationen/stromnetz-3d.html': dict(
   ort='Simulationen · Das Schweizer Stromnetz',
   typ='article', lrt='Simulation',
   titel='Das Schweizer Stromnetz (3D)',
   beschreibung='Das Schweizer Stromnetz im 3D-Modell: vom Stausee über die Spannungsstufen zur Steckdose, mit Netzfrequenz, Import und Export, Speichern, Störungen und Blackout.',
   themen=['Stromnetz', 'Hochspannung', 'Transformator', 'Netzfrequenz', 'Kraftwerk', 'Pumpspeicherkraftwerk', 'Leitungsverluste']),
 'simulationen/sonnenfinsternis-12-08-2026.html': dict(
   ort='Simulationen · Sonnenfinsternis vom 12. August 2026',
   typ='article', lrt='Simulation',
   titel='Sonnenfinsternis vom 12. August 2026 über Thun',
   beschreibung='Partielle Sonnenfinsternis am 12. August 2026 über Thun: Sicherheitsregeln zum Filter, Simulation der Netzhautschädigung und der Verlauf des Abends zum Selberbewegen.',
   themen=['Sonnenfinsternis', 'Astronomie', 'Optik', 'Thun']),

 'themen/p0-0-vorwissen-kompakt.html': dict(
   ort='Physik · 0.0 Vorwissen — die Alltagstour',
   beschreibung='Vorwissen Physik im Alltag: sieben Situationen vom Rucksack bis zum Wasserkocher zeigen, welche Werkzeuge aus der Sek I in der Berufsmaturität gebraucht werden.',
   themen=['Vorwissen', 'Alltagsphysik', 'Grössen', 'Einheiten']),
 'themen/p0-1-vorwissen-mathematik.html': dict(
   ort='Physik · 0.1 Rechnen und Schliessen',
   beschreibung='Rechnen und Schliessen für die Physik: Proportionalität, Formeln umstellen, Zehnerpotenzen, Runden und signifikante Stellen — mit interaktiven Übungen.',
   themen=['Proportionalität', 'Formel umstellen', 'Zehnerpotenzen', 'Signifikante Stellen', 'Dreisatz']),
 'themen/p0-2-vorwissen-physik.html': dict(
   ort='Physik · 0.2 Grössen, Einheiten und Messen',
   beschreibung='Grössen, Einheiten und Messen: von der Grösse zur SI-Einheit, Dichte, Kraft und Energie, Präfixe, Umrechnen und Abschätzen — mit Animationen.',
   themen=['SI-Einheiten', 'Grössen', 'Dichte', 'Einheitenpräfixe', 'Messen']),
 'themen/p0-3-messen-waagen-dichte.html': dict(
   ort='Physik · 0.3 Messen — Waagen, Dichte, Einheiten',
   beschreibung='Messen in der Physik: Masse und Gewichtskraft, Balkenwaage gegen Küchen- und Federwaage, direktes und indirektes Messen, Dichte bestimmen und Einheiten umrechnen.',
   themen=['Masse', 'Gewichtskraft', 'Waage', 'Dichte', 'Verdrängungsmethode', 'Dichte-Einheiten']),
 'themen/p0-5-si-einheiten.html': dict(
   ort='Physik · 0.5 Die sieben SI-Basiseinheiten',
   beschreibung='Die sieben SI-Basiseinheiten: Herkunft und heutige Definition von Sekunde, Meter, Kilogramm, Ampere, Kelvin, Mol und Candela — mit Simulationen.',
   themen=['SI-Basiseinheiten', 'Naturkonstanten', 'Meter', 'Kilogramm', 'Sekunde', 'Einheitenvorsilben']),
 'themen/p4-1-kinematik.html': dict(
   ort='Physik · 4.1 Kinematik des Schwerpunkts',
   beschreibung='Kinematik: Weg, Geschwindigkeit und Beschleunigung im v-t-Diagramm, gleichförmige und beschleunigte Bewegung, freier Fall, Wurf und Kreisbewegung.',
   themen=['Kinematik', 'Geschwindigkeit', 'Beschleunigung', 'v-t-Diagramm', 'Freier Fall', 'Kreisbewegung'],
   lg='Lerngebiet 4 Mechanik', tg='4.1 Kinematik des Schwerpunkts'),
 'themen/p4-2-dynamik.html': dict(
   ort='Physik · 4.2 Dynamik',
   beschreibung='Dynamik: die drei Newtonschen Gesetze, Kraft und Masse, Federkraft nach Hooke, Haft- und Gleitreibung sowie Kräfte an der schiefen Ebene.',
   themen=['Newtonsche Gesetze', 'Kraft', 'Reibung', 'Hookesches Gesetz', 'Schiefe Ebene'],
   lg='Lerngebiet 4 Mechanik', tg='4.2 Dynamik'),
 'themen/p4-3-energie.html': dict(
   ort='Physik · 4.3 Energie',
   beschreibung='Energie, Arbeit und Leistung: Energieformen, Energieerhaltung, Wirkungsgrad und der Zusammenhang W = F·s — mit interaktiven Diagrammen.',
   themen=['Energie', 'Arbeit', 'Leistung', 'Energieerhaltung', 'Wirkungsgrad'],
   lg='Lerngebiet 4 Mechanik', tg='4.3 Energie'),
 'themen/p4-4-statik.html': dict(
   ort='Physik · 4.4 Statik von Festkörpern',
   beschreibung='Statik: Kräfteaddition und -zerlegung, Drehmoment und Hebelgesetz, Schwerpunkt und Auflagerkräfte — von der Wippe bis zum Kran.',
   themen=['Statik', 'Drehmoment', 'Hebelgesetz', 'Kräftezerlegung', 'Schwerpunkt'],
   lg='Lerngebiet 4 Mechanik', tg='4.4 Statik von Festkörpern'),
 'themen/p4-5-hydrostatik.html': dict(
   ort='Physik · 4.5 Hydrostatik',
   beschreibung='Hydrostatik: Schweredruck, Pascalsches Prinzip, hydraulische Presse und Auftrieb nach Archimedes — von der Tauchbrille bis zum Frachtschiff.',
   themen=['Hydrostatik', 'Druck', 'Auftrieb', 'Archimedisches Prinzip', 'Hydraulik'],
   lg='Lerngebiet 4 Mechanik', tg='4.5 Hydrostatik'),
 'themen/p5-1-temperatur.html': dict(
   ort='Physik · 5.1 Temperatur',
   beschreibung='Temperatur: was sie auf Teilchenebene misst, Celsius- und Kelvin-Skala, absoluter Nullpunkt, Aggregatzustände und das Gasgesetz.',
   themen=['Temperatur', 'Kelvin', 'Absoluter Nullpunkt', 'Teilchenmodell', 'Gasgesetz'],
   lg='Lerngebiet 5 Thermodynamik', tg='5.1 Temperatur'),
 'themen/p5-2-waerme.html': dict(
   ort='Physik · 5.2 Wärme',
   beschreibung='Wärme als übertragene Energie: Wärmemenge Q = m·c·ΔT, spezifische Wärmekapazität, Mischungen, Phasenübergänge, Wärmetransport und Wirkungsgrad.',
   themen=['Wärme', 'Wärmemenge', 'Wärmekapazität', 'Phasenübergang', 'Wärmetransport'],
   lg='Lerngebiet 5 Thermodynamik', tg='5.2 Wärme'),
 'themen/p5-3-waermeausdehnung.html': dict(
   ort='Physik · 5.3 Wärmeausdehnung',
   beschreibung='Wärmeausdehnung von Festkörpern, Flüssigkeiten und Gasen: Längen- und Volumenausdehnung, Anomalie des Wassers und die Dehnungsfuge im Bauwesen.',
   themen=['Wärmeausdehnung', 'Längenausdehnung', 'Volumenausdehnung', 'Anomalie des Wassers'],
   lg='Lerngebiet 5 Thermodynamik', tg='5.3 Wärmeausdehnung'),
 'themen/p6-1-wellen.html': dict(
   ort='Physik · 6.1 Wellen',
   beschreibung='Wellen: von der Schwingung zur Welle, Wellenlänge, Frequenz und c = λ·f, Schall, stehende Wellen und das elektromagnetische Spektrum.',
   themen=['Wellen', 'Schwingung', 'Wellenlänge', 'Frequenz', 'Schall', 'Elektromagnetisches Spektrum'],
   lg='Lerngebiet 6 Einführung in andere Bereiche der Physik', tg='6.1 Wellen'),
 'themen/p6-1a-wellenexperimente.html': dict(
   ort='Physik · 6.1a Wellenexperimente',
   beschreibung='Sieben Wellenexperimente am Seil und an der Feder: Transversal- und Longitudinalwellen, Reflexion, Überlagerung und stehende Wellen zum Selbstprobieren.',
   themen=['Wellenexperimente', 'Transversalwelle', 'Longitudinalwelle', 'Reflexion', 'Stehende Welle'],
   lg='Lerngebiet 6 Einführung in andere Bereiche der Physik', tg='6.1a Wellenexperimente'),
 'themen/p6-2-elektrizitaet.html': dict(
   ort='Physik · 6.2 Elektrizität',
   beschreibung='Elektrizität: Ladung, Strom, Spannung und Widerstand, Ohmsches Gesetz, Reihen- und Parallelschaltung, elektrische Leistung und Stromgefahren.',
   themen=['Elektrizität', 'Ohmsches Gesetz', 'Stromstärke', 'Spannung', 'Widerstand', 'Reihenschaltung', 'Parallelschaltung'],
   lg='Lerngebiet 6 Einführung in andere Bereiche der Physik', tg='6.2 Elektrizität'),
}

MARKE_AUF = '<!-- SEO:ANFANG — generiert von scripts/build-seo.py, nicht von Hand ändern -->'
MARKE_ZU = '<!-- SEO:ENDE -->'
FUSS_AUF = '<!-- FUSS:ANFANG — generiert von scripts/build-seo.py, nicht von Hand ändern -->'
FUSS_ZU = '<!-- FUSS:ENDE -->'


MAKROS = {'cdot': '·', 'Delta': 'Δ', 'delta': 'δ', 'lambda': 'λ', 'alpha': 'α',
          'beta': 'β', 'gamma': 'γ', 'rho': 'ρ', 'omega': 'ω', 'pi': 'π', 'mu': 'µ',
          'circ': '°', 'approx': '≈', 'cdots': '…', 'times': '×',
          'vartheta': 'ϑ', 'Omega': 'Ω', 'eta': 'η', 'nu': 'ν', 'varphi': 'φ',
          'leftrightarrow': '↔', 'longrightarrow': '→', 'Rightarrow': '⇒',
          'leq': '≤', 'geq': '≥', 'neq': '≠', 'sqrt': '√',
          'sin': 'sin', 'cos': 'cos', 'tan': 'tan', 'log': 'log', 'ln': 'ln',
          'frac': '/', 'tfrac': '/', 'dfrac': '/',   # Rueckfall, s. bruch_auf()
          'vec': '', 'text': '', 'mathrm': '', 'left': '', 'right': '', 'quad': ' '}


def bruch_auf(x):
    """\\frac{a}{b} zu a/b aufloesen, von innen nach aussen.

    Ohne das wird aus \\tfrac{1}{2} erst «/{1}{2}» und dann «12» — in
    Metadaten ist das eine falsche Zahl, kein Bruch.
    """
    muster = re.compile(r'\\[dt]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}')
    for _ in range(4):
        x, n = muster.subn(r'\1/\2', x)
        if not n:
            break
    return x


def tex_weg(t):
    """LaTeX aus Fliesstext in lesbaren Klartext ueberfuehren."""
    def innen(m):
        x = bruch_auf(m.group(1))
        x = re.sub(r'\\[ ,;:!]', ' ', x)            # LaTeX-Abstaende
        x = re.sub(r'\^\s*\\circ', '°', x)         # ^\circ C -> °C, nicht ^°C
        x = re.sub(r'\\([a-zA-Z]+)', lambda k: MAKROS.get(k.group(1), ' '), x)
        # ^ und _ bleiben stehen: ohne sie wird aus v^2 ein «v2» und aus
        # F_G ein «FG» — in Metadaten waere das schlicht falsch.
        return re.sub(r'[{}$]', '', x).replace('\\', '')
    t = re.sub(r'\\\((.*?)\\\)', innen, t, flags=re.S)
    t = re.sub(r'<[^>]+>', '', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()


def kompetenzen(seite_html):
    # bis zum Ende der Liste lesen — das erste </div> schliesst nur .rlp-titel
    m = re.search(r'<div class="rlp-kompetenzen">(.*?)</ul>', seite_html, re.S)
    if not m:
        return []
    return [tex_weg(li) for li in re.findall(r'<li>(.*?)</li>', m.group(1), re.S)]


def titel_von(seite_html):
    m = re.search(r'<title>(.*?)</title>', seite_html, re.S)
    return html.unescape(re.sub(r'\s+', ' ', m.group(1))).strip() if m else ''


def git_datum(pfad):
    try:
        d = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', pfad],
                           cwd=ROOT, capture_output=True, text=True).stdout.strip()
        return d or STAND
    except Exception:
        return STAND


def jsonld(url, cfg, titel, komp, ist_thema):
    person = {'@type': 'Person', 'name': AUTOR}
    knoten = {
        '@type': ['LearningResource', 'WebPage'] if ist_thema else 'WebPage',
        '@id': url + '#inhalt',
        'url': url,
        'name': titel,
        'description': cfg['beschreibung'],
        'inLanguage': 'de-CH',
        'isAccessibleForFree': True,
        'license': LIZENZ,
        'creator': person,
        'publisher': person,
        'dateModified': cfg['datum'],
        'isPartOf': {'@id': BASIS + '#website'},
    }
    if cfg.get('themen'):
        knoten['about'] = [{'@type': 'DefinedTerm', 'name': t} for t in cfg['themen']]
        knoten['keywords'] = ', '.join(cfg['themen'])
    if ist_thema or cfg.get('lrt'):
        knoten['learningResourceType'] = cfg.get('lrt', ['Lerneinheit', 'interaktive Simulation', 'Aufgabensammlung'])
        knoten['educationalLevel'] = 'Sekundarstufe II — Berufsmaturität (Schweiz)'
        knoten['typicalAgeRange'] = '16-20'
        knoten['audience'] = {'@type': 'EducationalAudience',
                              'educationalRole': ['student', 'teacher']}
        knoten['interactivityType'] = 'active'
    if komp:
        knoten['teaches'] = komp
    if cfg.get('tg'):
        knoten['educationalAlignment'] = [{
            '@type': 'AlignmentObject',
            'alignmentType': 'teaches',
            'educationalFramework': RLP,
            'targetName': f"{cfg['lg']} · {cfg['tg']}",
        }]
    graph = [knoten]

    if cfg['datei'] == 'index.html':
        graph.append({
            '@type': 'WebSite', '@id': BASIS + '#website', 'url': BASIS,
            'name': SEITENNAME, 'inLanguage': 'de-CH', 'license': LIZENZ,
            'publisher': person,
            'potentialAction': {
                '@type': 'SearchAction',
                'target': {'@type': 'EntryPoint', 'urlTemplate': BASIS + '?q={search_term_string}'},
                'query-input': 'required name=search_term_string',
            },
        })
    else:
        graph.append({'@type': 'WebSite', '@id': BASIS + '#website', 'url': BASIS, 'name': SEITENNAME})

    if ist_thema:
        graph.append({
            '@type': 'BreadcrumbList',
            'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': SEITENNAME, 'item': BASIS},
                {'@type': 'ListItem', 'position': 2, 'name': cfg['lg'] if cfg.get('lg') else 'Vorwissen'},
                {'@type': 'ListItem', 'position': 3, 'name': cfg.get('tg', titel), 'item': url},
            ],
        })
    return {'@context': 'https://schema.org', '@graph': graph}


# Zeichen im Browser-Tab: Bild = Seitenart, Farbe = Fach. Die Dateien in zeichen/ sind Kopien aus dem Repo begreifbar
# (dort gezeichnet, zeichen/bauen.py). Was hier fehlt, behaelt das Fachzeichen favicon.svg.
ZEICHEN = (('kompetenzen.html', 'kompetenzmatrix'), ('praesentationen', 'praesentation'), ('grundlagen/', 'themenseite'),
           ('schwerpunkt/', 'themenseite'), ('themen/', 'themenseite'), ('leitprogramme', 'leitprogramm'),
           ('clips.html', 'clips'), ('lernpfade', 'lernpfad'), ('werkzeuge', 'werkzeug'), ('simulationen', 'simulation'),
           ('kurzserien/', 'pruefung'), ('formelsammlung.html', 'formelsammlung'), ('glossar.html', 'glossar'))


def zeichen(datei):
    """Pfad des Tab-Zeichens ohne Endung, vom Repo-Root aus."""
    return next(('zeichen/' + z for anfang, z in ZEICHEN if datei.startswith(anfang)), 'favicon')


def block(datei, cfg, seite_html):
    tief = datei.count('/')
    auf = '../' * tief
    url = BASIS + datei
    titel = cfg.get('titel') or titel_von(seite_html)
    ist_thema = datei.startswith('themen/')
    komp = kompetenzen(seite_html) if ist_thema else []
    cfg = dict(cfg, datei=datei, datum=git_datum(datei))
    b = cfg['beschreibung']
    z = [MARKE_AUF,
         f'<meta name="description" content="{html.escape(b, quote=True)}">',
         f'<meta name="author" content="{AUTOR}">']
    # noindex muss beides tun: aus der Sitemap nehmen UND die Robots-Marke
    # setzen. Die Sitemap allein haelt keine Suchmaschine ab, die die Adresse
    # anderswoher kennt — aus einem geteilten Link, einem Referrer, der
    # Browserleiste. Das nofollow haelt von der Seite aus auch die verlinkten
    # Dateien aus dem Index.
    if cfg.get('noindex'):
        z.append('<meta name="robots" content="noindex, nofollow">')
    z += [
         f'<link rel="canonical" href="{url}">',
         f'<link rel="icon" href="{auf}{zeichen(datei)}.svg" type="image/svg+xml">',
         f'<link rel="icon" href="{auf}{zeichen(datei)}-32.png" sizes="32x32" type="image/png">',
         f'<link rel="apple-touch-icon" href="{auf}apple-touch-icon.png">',
         f'<meta property="og:type" content="{cfg.get("typ", "article")}">',
         f'<meta property="og:site_name" content="{SEITENNAME}">',
         '<meta property="og:locale" content="de_CH">',
         f'<meta property="og:title" content="{html.escape(titel, quote=True)}">',
         f'<meta property="og:description" content="{html.escape(b, quote=True)}">',
         f'<meta property="og:url" content="{url}">',
         f'<meta property="og:image" content="{BASIS}og-bild.png">',
         '<meta name="twitter:card" content="summary_large_image">',
         '<script type="application/ld+json">',
         json.dumps(jsonld(url, cfg, titel, komp, ist_thema), ensure_ascii=False, indent=1),
         '</script>',
         MARKE_ZU]
    return '\n'.join(z)


def fuss(datei, cfg):
    """Footer der Seite, samt Marken. Fachneutral: was je Fach anders ist, steht in
    SEITENNAME, FUSS_UNTERTITEL und in SEITEN (ort)."""
    auf = '../' * datei.count('/')
    z = [FUSS_AUF, '<footer class="site-footer">',
         f'  <p><strong>{SEITENNAME}</strong> — {FUSS_UNTERTITEL}</p>']
    if cfg.get('ort'):
        z.append(f"  <p>{cfg['ort']}</p>")
    z.append('  <p>© 2026 Raphael Arnold Kohler · <a href="https://creativecommons.org/licenses/by-nc/4.0/deed.de" '
             'target="_blank" rel="noopener">CC BY-NC 4.0</a></p>')
    extra = (f'<a href="{auf}leitprogramme.html">Alle Leitprogramme</a> · <a href="{auf}clips.html">Clips</a> · '
             if datei.startswith('leitprogramme/') else '')
    z.append(f'  <p>{extra}<a href="{auf}feedback.html">Kontakt &amp; Feedback</a> · '
             f'<a href="{auf}rechtliches.html">Rechtliches &amp; Datenschutz</a></p>')
    z.append(f'  <p>Keine Cookies · Kein Tracking · Version {VERSION} · Stand {VERSION_STAND}</p>')
    z += ['</footer>', FUSS_ZU]
    return '\n'.join(z)


FUSS_MARKEN = re.compile(re.escape(FUSS_AUF) + r'.*?' + re.escape(FUSS_ZU), re.S)
FUSS_ALT = re.compile(r'<footer class="site-footer">.*?</footer>', re.S)


def fuss_ausserhalb(s):
    """site-footer, der nicht zwischen den FUSS-Marken steht (fuer --check)."""
    return bool(FUSS_ALT.search(FUSS_MARKEN.sub('', s)))


def einsetzen(datei, cfg):
    """Gibt (alter Stand, neuer Stand) zurueck. Beide, weil der Trockenlauf
    sie vergleichen will — und ein zweites Lesen der Datei sich so spart."""
    pfad = os.path.join(ROOT, datei)
    s = open(pfad, encoding='utf-8').read()
    neu = block(datei, cfg, s)
    if MARKE_AUF in s:
        s2 = re.sub(re.escape(MARKE_AUF) + r'.*?' + re.escape(MARKE_ZU), lambda _: neu, s, flags=re.S)
    else:
        m = re.search(r'</title>\n?', s)
        assert m, f'{datei}: kein <title>'
        s2 = s[:m.end()] + neu + '\n' + s[m.end():]
    if cfg.get('fuss', True):
        f = fuss(datei, cfg)
        if FUSS_AUF in s2:
            s2 = FUSS_MARKEN.sub(lambda _: f, s2, count=1)
        elif FUSS_ALT.search(s2):                       # einmalige Umstellung
            s2 = FUSS_ALT.sub(lambda _: f, s2, count=1)
    return s, s2


def zeilenbilanz(alt, neu):
    """Wie viele Zeilen kaemen dazu, wie viele fielen weg."""
    plus = minus = 0
    for z in difflib.unified_diff(alt.splitlines(), neu.splitlines(), lineterm='', n=0):
        if z.startswith('+') and not z.startswith('+++'):
            plus += 1
        elif z.startswith('-') and not z.startswith('---'):
            minus += 1
    return plus, minus


def sitemap():
    eintraege = []
    for datei in SEITEN:
        if SEITEN[datei].get('noindex'):
            continue
        eintraege.append((BASIS + datei, git_datum(datei),
                          '1.0' if datei == 'index.html' else
                          '0.8' if datei.startswith('themen/') else '0.5'))
    eintraege.append((BASIS + 'TALS-Physik-Formelsammlung.pdf', git_datum('TALS-Physik-Formelsammlung.pdf'), '0.6'))
    z = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url, datum, prio in eintraege:
        z += ['  <url>', f'    <loc>{url}</loc>', f'    <lastmod>{datum}</lastmod>',
              f'    <priority>{prio}</priority>', '  </url>']
    z.append('</urlset>')
    return '\n'.join(z) + '\n'


ROBOTS = f"""# {SEITENNAME} — alles darf indexiert werden.
User-agent: *
Allow: /

Sitemap: {BASIS}sitemap.xml
"""


def main(argv):
    ap = argparse.ArgumentParser(
        prog='build-seo.py',
        description='Setzt die generierten Kopfbloecke und Footer in die Seiten und schreibt '
                    'sitemap.xml und robots.txt. Gepflegt wird die Tabelle SEITEN '
                    'im Skript, nie der Block in der Seite.',
        epilog='Ohne Schalter wird geschrieben.')
    modus = ap.add_mutually_exclusive_group()
    modus.add_argument('--check', action='store_true',
                       help='nur pruefen, nichts schreiben; Exit 1, wenn etwas veraltet ist, '
                            'Exit 2 bei einem Footer ausserhalb der FUSS-Marken '
                            '(so ruft der Pre-Flight das Skript auf)')
    modus.add_argument('--dry-run', action='store_true',
                       help='Trockenlauf: zeigt, was sich aendern wuerde, und schreibt nichts')
    ap.add_argument('--diff', action='store_true',
                    help='nur mit --dry-run: zusaetzlich die betroffenen Zeilen zeigen')
    a = ap.parse_args(argv)
    if a.diff and not a.dry_run:
        ap.error('--diff gibt es nur zusammen mit --dry-run')

    schreiben = not (a.check or a.dry_run)
    aenderungen = []                         # (Name, alter Stand, neuer Stand)

    for datei, cfg in SEITEN.items():
        alt, neu = einsetzen(datei, cfg)
        if alt != neu:
            aenderungen.append((datei, alt, neu))
            if schreiben:
                open(os.path.join(ROOT, datei), 'w', encoding='utf-8').write(neu)

    for name, inhalt in (('sitemap.xml', sitemap()), ('robots.txt', ROBOTS)):
        pfad = os.path.join(ROOT, name)
        alt = open(pfad, encoding='utf-8').read() if os.path.exists(pfad) else ''
        if alt != inhalt:
            aenderungen.append((name, alt, inhalt))
            if schreiben:
                open(pfad, 'w', encoding='utf-8').write(inhalt)

    namen = [n for n, _, _ in aenderungen]

    ausserhalb = [d for d, c in SEITEN.items() if c.get('fuss', True)
                  and fuss_ausserhalb(open(os.path.join(ROOT, d), encoding='utf-8').read())]
    if a.check and ausserhalb:
        print('FEHLER: site-footer ausserhalb der FUSS-Marken:', ', '.join(ausserhalb))
        return 2                           # Pre-Flight: Fehler, nicht nur Warnung

    if a.check:
        if aenderungen:
            print('SEO-Metadaten/Footer VERALTET:', ', '.join(namen))
            return 1
        print(f'SEO-Metadaten aktuell ({len(SEITEN)} Seiten).')
        return 0

    if a.dry_run:
        if not aenderungen:
            print(f'[Trockenlauf] nichts zu tun — {len(SEITEN)} Seiten, sitemap.xml '
                  f'und robots.txt sind aktuell.')
            return 0
        print(f'[Trockenlauf] nichts geschrieben. {len(aenderungen)} Datei(en) '
              f'wuerden sich aendern:')
        for name, alt, neu in aenderungen:
            plus, minus = zeilenbilanz(alt, neu)
            print(f'  {name:<52s} +{plus} / -{minus} Zeilen')
            if a.diff:
                for z in difflib.unified_diff(
                        alt.splitlines(), neu.splitlines(),
                        fromfile=name + '  (jetzt)', tofile=name + '  (neu)',
                        lineterm='', n=1):
                    print('    ' + z)
        return 0

    print(f'{len(SEITEN)} Seiten mit Metadaten versehen, sitemap.xml und robots.txt geschrieben.')
    if aenderungen:
        print('  geändert:', ', '.join(namen))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
