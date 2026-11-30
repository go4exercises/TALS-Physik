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

div/details-Bilanz · doppelte HTML-`id` · kein `ß` · Dezimalkomma in Body-Math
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
  (`themen/`, `simulationen/`, `werkzeuge/`).
- **verify_einheitentrainer.js**, **verify_freischneiden.js**, **verify_schaltungen.js** u. a. — Selbsttests
  der Werkzeuge in `werkzeuge/` und der Simulation Bungee-Sprung (`verify_bungee.js`). Braucht `node_modules/jsdom`.
  **verify_praesentationen.js** prüft alle Präsentationen (Laufzeit, Knöpfe, Regler, Formelsatz der
  Skript-Texte) und läuft erst, wenn es `praesentationen/` gibt. **verify_kinematik.js** und
  **verify_kreisbewegung.js** rechnen die Szenen der Präsentationen gegen Sollwerte aus python3 nach.
- **build-animationen.py --check** — Animationsnummern und Textverweise; Abweichung
  ist ein **[FEHLER]**.
- **build-suchindex.py --check** und **build-seo.py --check** — veralteter Index
  beziehungsweise veraltete Metadaten sind ein `[WARN]`; neu bauen mit demselben
  Skript ohne `--check`.
- **check_identifier_collisions.py** — Inline-Symbole vs. physiklib/nav. Ohne npm.
- **check_todo_schwester** — liest `TODO-schwesterprojekt.md` im Schwesterrepo
  (Physik liest Mathes; Physik führt keine solche Datei, in Mathe schweigt der
  Check) und meldet offene Einträge unter «## Offen» als `[WARN]`. Schreibt nie.
- **check_sim_wz** — Seiten in `simulationen/`, `werkzeuge/` und `praesentationen/`: fehlt die Kachel in
  der Übersicht, zeigt ein Rücklink-Anker ins Leere oder verlinkt eine Themenseite
  eine Datei, die es nicht gibt, ist das ein **[FEHLER]**; verlinkt keine Themenseite
  auf die Seite (und steht sie nicht unter «Ausserhalb der Lerngebiete»), ein `[WARN]`.

Was der Pre-Flight **nicht** sieht: das Layout. Dafür `.claude/tools/render-check.mjs`
(1280 und 360 px, findet abgeschnittene Formeln und Tabellen) und
`.claude/tools/pruef-mathjax.mjs` gegen eine ausgelieferte Seite (findet fehlende
TeX-Erweiterungen in `vendor/mathjax/`).

Fehlt ein npm-Modul, meldet der Pre-Flight das als `[WARN]` und überspringt nur diesen
Teil. Einmalig installieren mit: `npm install mathjax-full jsdom` (im Repo-Root).
