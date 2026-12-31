---
name: preflight
description: "Pflicht-Qualitätscheck für die Themenseiten von «Physik begreifbar». IMMER ausführen, bevor Änderungen an einer Datei in themen/*.html committet werden. Zweistufig: schnelle Eigen-Checks (Tag-Bilanz, ß, Dezimalkomma in Math, doppelte IDs, Skelett, Phantom-Klassen, physiklib-Einbindung, Ressourcen-Marker inkl. Slot-Limits) plus Aufruf der autoritativen Repo-Skripte verify_mathjax.js (echte Render-Prüfung) und verify_js_runtime.js (JS-Laufzeit in jsdom). Fehlen die npm-Module mathjax-full/jsdom, werden die Tiefen-Checks sauber übersprungen."
---

# Pre-Flight für die Themenseiten von «Physik begreifbar»

Vor jedem Commit, der `themen/*.html` betrifft.
**Vom Repo-Wurzelverzeichnis aufrufen** (wegen `scripts/` und `node_modules/`).

## Ausführen

```bash
python3 .claude/skills/preflight/preflight.py themen/*.html
```

## Erwartetes Ergebnis

Letzte Zeile `ALLE CHECKS BESTANDEN`, Exit 0. Jede `[FEHLER]`-Zeile vor dem Commit
beheben. `[WARN]` ist kein Blocker (typisch: npm-Modul fehlt -> Tiefen-Check übersprungen).

## Stufe 1 — schnelle Eigen-Checks (ohne Abhängigkeiten)

div/details-Bilanz · doppelte HTML-`id` · kein `ß` · HTML in einem LaTeX-Ausdruck ·
keine Fremdhosts · Dezimalkomma in Body-Math
(Index-Listen `x_{1,2}` ausgenommen, Scripts ausgeklammert) · Skelett (`page-wrap`,
`main class="content"`, `nav.js` ohne `defer`) · Phantom-Klassen (`rlp` ist legitim) ·
`physiklib.js` eingebunden bei Lösungs-Toggles · Ressourcen-Strukturmarker (🎬/🧪/📝)
und Slot-Limit (≤4 Links je Sektion).

## Stufe 2 — autoritative Repo-Skripte (in scripts/)

- **verify_mathjax.js** — rendert jeden Ausdruck mit `mathjax-full`, findet echte
  TeX-Fehler. Braucht `node_modules/mathjax-full`. Achtung: Es liest den
  **Quelltext**, nicht den DOM — ein `&lt;` in einer Formel meldet es darum als
  Fehler; richtig sind `\lt` und `\gt`.
- **verify_js_runtime.js** — führt den Seiten-JS in jsdom aus, findet Laufzeitfehler.
  Braucht `node_modules/jsdom`. Bekommt nur Seiten eine Ebene tief zu sehen
  (`themen/`, `simulationen/`, `werkzeuge/`) und kennt `werkzeuge/trainer-rahmen.js`.
- **Selbsttests** (Liste in `run_deep`, brauchen `node_modules/jsdom`; sie laufen bei jedem Aufruf alle mit, gleich
  welche Datei genannt ist — darum mehrere Dateien in **einem** Aufruf prüfen und einige Minuten einrechnen):
  - Werkzeuge: `verify_einheitentrainer.js` (auch jeder Verweis im Repo mit Vorauswahl), `verify_freischneiden.js`, `verify_schaltungen.js`,
    `verify_bewegungsdiagramme.js`, `verify_formeln.js`, `verify_fall_und_wurf.js`; die neun Trainer auf dem
    gemeinsamen Rahmen zusammen über `verify_trainer.js` (Fachprüfungen in `verify_trainer_fach.js`).
  - Simulationen: `verify_bungee.js`, `verify_schiefe_ebene.js`, `verify_elektrolabor.js`, je ein
    `verify_sim_<name>.js` für die sieben im Haus gebauten, `verify_sim_3d.js` für die elf 3D-Simulationen.
  - Präsentationen: `verify_praesentationen.js` für alle (Laufzeit, Knöpfe, Regler, Formelsatz der Skript-Texte),
    dazu je Präsentation `verify_<name>.js` (Szenen gegen Sollwerte aus python3).
- **build-animationen.py --check** — Animationsnummern und Textverweise; Abweichung
  ist ein **[FEHLER]**.
- **build-kompetenzen.py --check** — Kompetenzmatrix: tote Links und Anker, eine leere Spalte, eine Vorauswahl, die der
  Einheitentrainer nicht kennt, veralteter Stand (`[FEHLER]`). Neues Material, das noch nicht eingetragen ist, meldet es nicht.
- **verify_kompetenzen.py** — Prüfaufgaben der Matrix: Resultate gegen eine Rechnung nur aus dem Auftrag (`kompetenzen_pruefung.py`), jede Gleichung mit
  Einheiten (`[FEHLER]`).
- **build-lernpfade.py --check** und **verify_lernpfade.py** — Lernpfade: veralteter Stand, tote Links, jede Gleichung mit Einheiten
  nachgerechnet, Kräftepfeile gegen die Beträge gemessen (`[FEHLER]`).
- **build-suchindex.py --check** und **build-seo.py --check** — veralteter Index
  beziehungsweise veraltete Metadaten sind ein `[WARN]`; neu bauen mit demselben
  Skript ohne `--check`.
- **check_identifier_collisions.py** — Inline-Symbole vs. physiklib/nav. Ohne npm.
- **check_clips** — Clip-Ablage gegen `clips/clips.json`: Clip ohne Eintrag, Eintrag ohne Datei, unbekannte
  `lektion` sind **[FEHLER]**; fehlender Sprechertext ist ein `[WARN]`.
- **abgleich.py --check** — neue Drift des geteilten Werkzeugs gegen Mathe, `[WARN]`.
- **check_todo_schwester** — liest `TODO-schwesterprojekt.md` im Schwesterrepo
  (Physik liest Mathes; Physik führt keine solche Datei, in Mathe schweigt der
  Check) und meldet offene Einträge unter «## Offen» als `[WARN]`. Schreibt nie.
  Als Eintrag zählt `### Datum · Titel` (seit 28.12.2026); nur wenn es keine solche Überschrift gibt, `- **…**`.
- **check_sim_wz** — Seiten in `simulationen/`, `werkzeuge/` und `praesentationen/`: fehlt die Kachel oder ihr
  Vorschaubild (`<ordner>/bilder/<name>.jpg`) in der Übersicht, zeigt ein Rücklink-Anker ins Leere oder verlinkt eine Themenseite
  eine Datei, die es nicht gibt, ist das ein **[FEHLER]**; verlinkt keine Themenseite
  auf die Seite (und steht sie nicht unter «Ausserhalb der Lerngebiete»), ein `[WARN]`.

Was der Pre-Flight **nicht** sieht: das Layout. Dafür `.claude/tools/render-check.mjs`
(1280 und 360 px, findet abgeschnittene Formeln und Tabellen) und
`.claude/tools/pruef-mathjax.mjs` gegen eine ausgelieferte Seite (findet fehlende
TeX-Erweiterungen in `vendor/mathjax/`).

Fehlt ein npm-Modul, meldet der Pre-Flight das als `[WARN]` und überspringt nur diesen
Teil. Einmalig installieren mit: `npm install mathjax-full jsdom` (im Repo-Root).
