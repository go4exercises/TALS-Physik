---
name: einbau
description: Eine extern gebaute HTML-Datei (Simulation, Werkzeug/Trainer oder Präsentation/Foliensatz) prüfen und in die Site einbinden — einordnen, offene Entscheide gebündelt fragen, nach HOWTO-werkzeuge §9 bzw. HOWTO-praesentationen umbauen, Zahlen in python3 nachrechnen, Selbsttest mit Gegenprobe, im Browser ansehen, an allen Stellen einhängen, Pre-Flight und Commit. Gilt in Physik und Mathe (erkennt das Fach selbst). Aufruf mit dem Pfad der Datei, z. B. /einbau ../Schraegbild-Werkstatt.html. Auch für «prüfe … und binde es ein» oder «als was würdest du … einbinden?».
---

# Extern gebaute Datei einbinden

Argument: Pfad der Datei, meist `../<Name>.html` im Home-Ordner. Ohne Argument nachfragen.
Vom Repo-Wurzelverzeichnis arbeiten. Grundsatz aus `HOWTO-werkzeuge.md` §9: **eigenes Aussehen bleibt,
sonst gelten die Regeln der Site.** Was der Auftraggeber nicht verlangt, wird nicht verbessert; eine
Fassung des Auftraggebers bleibt im Wortlaut, angepasst wird nur, was Hausregeln verlangen.

**Diese Datei liegt in tals-physik und tals-mathe gleich** (`scripts/abgleich.py`, Klasse `GLEICH`).
Was nur für ein Fach gilt, steht in der Tabelle unten oder in den HOWTOs und `CLAUDE.md`-Dateien des
Repos — nicht als Sonderweg im Text. Wer den Skill ändert, ändert ihn für beide und trägt den Übertrag in
`OFFEN` ein (Schritt 5, letzter Punkt).

## 0 · Fach erkennen

```bash
test -f physiklib.js && echo Physik; test -f mathlib.js && echo Mathe
```

| | Physik | Mathe |
|---|---|---|
| Themenseiten | `themen/*.html` | `grundlagen/*.html`, `schwerpunkt/*.html` |
| Bibliothek | `physiklib.js` | `mathlib.js` |
| Adresse | `physik.begreifbar.ch` | `mathe.begreifbar.ch` |
| Speicher-Schlüssel | `tals-physik-<name>-v1` | `tals-mathe-<name>-v1` |
| Rubriken | Werkzeug, Simulation, Präsentation | Werkzeug, Simulation, Präsentation |
| Vorbild extern, eigenes Aussehen | `simulationen/virtuelles-elektrolabor.html` | `werkzeuge/schraegbild-werkstatt.html`, `werkzeuge/parabeltrainer.html` |
| Vorbild extern, mit `style.css`/`nav.js` | `simulationen/bungee-sprung.html`, `simulationen/schiefe-ebene.html` (Fassungen des Auftraggebers, Texte wörtlich) | `simulationen/standardabweichung.html` |
| Selbsttest-Muster | `scripts/verify_elektrolabor.js` (ganze Seite in jsdom) | `scripts/verify_parabeltrainer.js` (KERN in `node:vm`) |
| Skelett-Ausnahme im Pre-Flight | keine nötig — der Skelett-Check läuft nur auf `themen/` | Datei in `EIGENES_SKELETT` (`preflight.py`) |
| Suchindex | nichts eintragen — `build-suchindex.py` liest `werkzeuge/` und `simulationen/` selbst | Datei in `ZUSATZSEITEN` eintragen |
| Änderungsnotiz | nur die Commit-Message (kein CHANGELOG) | CHANGELOG-Zeile |
| Notation | SI (STYLEGUIDE §2), Liter klein, Vektorfarben wie auf der Themenseite | STYLEGUIDE §2, leere Menge `\{\,\}` |

Präsentationen haben in beiden Fächern dieselbe Rubrik (Physik seit dem 30.11.2026, Vorbild dort
`praesentationen/kinematik.html`).

Vorbilder, je nach Art (Pfade gelten in beiden Repos, die Vorbilder aus der Tabelle):

| Art | Anleitung | Ordnerregeln |
|---|---|---|
| Werkzeug | `HOWTO-werkzeuge.md` §9 | `werkzeuge/CLAUDE.md` |
| Simulation | `HOWTO-simulationen.md` §9 → §9 Werkzeuge | `simulationen/CLAUDE.md` |
| Präsentation | `HOWTO-praesentationen.md`; Vorbild Mathe `praesentationen/sinussatz-cosinussatz.html` (Folien), `einheitskreis.html` (Themenwahl); Physik `praesentationen/kinematik.html` | `praesentationen/CLAUDE.md` |

## 1 · Lesen und sichern

```bash
SP=<Scratchpad>; cp ../<Datei>.html $SP/original.html          # Original zum Vergleich, nie ins Repo
wc -lc ../<Datei>.html; grep -c "ß" ../<Datei>.html
grep -n -o -E "(https?:)?//[a-zA-Z0-9.-]+\.[a-z]{2,}[^\"' )]*" ../<Datei>.html | sort | uniq -c   # fremde Hosts
grep -n -o "localStorage\|sessionStorage\|indexedDB\|fetch(\|XMLHttpRequest\|sendBeacon\|createObjectURL\|FileReader" ../<Datei>.html | sort | uniq -c
grep -n -i "mathjax\|katex\|\\\\(" ../<Datei>.html | head
```

Hinweise auf Buch oder Lehrmittel suchen (ugrep verträgt die lange Alternative nicht, darum python3):

```bash
python3 - ../<Datei>.html <<'EOF'
import re, sys
t = open(sys.argv[1], encoding='utf8').read()
W = (r"buch|lehrmittel|verlag|auflage|isbn|kapitel|quelle|seite\s*\d|s\.\s*\d|nr\.\s*\d|band\s*\d|theorieteil|"
     r"übungsteil|arbeitsblatt|dossier|skript\b|heft\b|frommenwiler|marthaler|fundamentum|klett|orell|compendio|"
     r"lambacher|mathbu|metzler|dorn|tipler|hep\b|©|copyright|lizenz|cc[- ]by|autor")
for m in re.finditer(W, t, re.I):
    print(t.count('\n', 0, m.start()) + 1, repr(t[max(0, m.start() - 60):m.end() + 60]))
EOF
```

Jeden Treffer einordnen: Verweis auf ein Buch, eine Seite, eine Aufgabennummer oder einen fremden Urheber
gehört in Schritt 2 als offener Entscheid (streichen, umformulieren oder mit Quelle belassen). Unbedenklich sind
«im Heft» als Auftrag an die Klasse, eigene Aufgabennummern, die eigene Lizenzzeile und ein Arbeitsblatt, das die
Datei selbst mitbringt. Nach dem Einbau dieselbe Suche auf der eingebauten Datei: Neu dazu kommt nur die
Fusszeile der Site.

Die ganze Datei lesen (bei mehr als ~600 Zeilen in Teilen: Gerüst, Abschnittsköpfe mit
`grep -n "^// ----\|^function \|^const [A-Z]"`, dann die Teile, die rechnen oder Text erzeugen).
Wurde eine Datei schon einmal eingebaut, zuerst `cmp` gegen die eingebaute Fassung bzw. ihr Original.

## 2 · Einordnen und Entscheide bündeln — dann anhalten

Dem Auftraggeber in einer Antwort vorlegen und **erst nach seiner Antwort bauen**
(ausser er hat schon «binde ein» gesagt und es gibt keinen offenen Entscheid):

- **Art** mit Begründung: *führt die Lehrperson* (Präsentation) · *beobachten und Grössen verändern*
  (Simulation) · *selbst zeichnen, rechnen, messen, üben mit Rückmeldung* (Werkzeug). Passt keine Rubrik,
  das sagen und eine neue vorschlagen (so entstand `praesentationen/` in Mathe am 23.11.2026).
- **Eigenes Aussehen oder Site-Rahmen?** Eigenes Aussehen (kein `style.css`, kein `nav.js`, öffnet in neuem
  Fenster) ist der Normalfall für fremde Dateien. Den Site-Rahmen übernehmen nur auf Wunsch (Vorbilder in der
  Tabelle, Zeile «mit `style.css`/`nav.js`»).
- **Themenseiten und Abschnitte**, aus denen verlinkt wird: `grep -l -i "<Stichwort>" <Themenseiten>`
  (Ordner aus der Tabelle), dann `grep -o '<h[23] id="[^"]*">[^<]*'` auf den Treffern. Bei Teilübereinstimmung
  (z. B. Werkstatt kann Prismen, aber keine Zylinder) den Baustein-Text auf das beschränken, was die Datei kann.
- **Formeln**: Hat die Datei Formeln als HTML-Text (`a²`, `sin α`, `R₁`, Bruch-Spans), fragen: auf MathJax
  umstellen (Mathe-Präsentationen: ja, so entschieden) oder als vermerkte Ausnahme lassen (Schrägbild-Werkstatt,
  Elektrolabor).
- **Hinweise auf Buch oder Lehrmittel** aus Schritt 1, je mit Zeile und Vorschlag.
- **Notation und Begriffe**, die von der Themenseite abweichen (Formelzeichen, Einheiten, «Serieschaltung» statt
  «Reihenschaltung»): angleichen oder vermerken — der Auftraggeber entscheidet je Fall.
- **Aufwandstabelle**: was klein ist, was gross ist, was nicht behebbar ist (z. B. am Handy unlesbar).

## 3 · Umbauen

Datei nach `werkzeuge/`, `simulationen/` oder `praesentationen/` kopieren, Name klein, mit Bindestrich, ohne Nummer.
Nur diese Eingriffe, je mit einem Python-Skript, das jede Ersetzung mit `assert t.count(alt) == 1` absichert:

- `<html lang="de-CH">`, leere SEO- und FUSS-Marken **wörtlich** aus dem Vorbild (samt «— generiert von …»).
  Footer-CSS ins eigene `<style>` (Vorbild kopieren; einzeilig, Farbe aus den Variablen der Datei, im Vollbild/Druck aus).
- Kein fremder Host: Google Fonts → `../schriften.css` (Familien: `grep -o "font-family:'[^']*'" schriften.css | sort -u`;
  eine fehlende durch die nächstliegende ersetzen); MathJax nur `../vendor/mathjax/tex-svg.js`. Systemschriften dürfen bleiben.
- **Dezimalpunkt** auch in Live-Anzeigen und JS-Ausgaben (kein `toLocaleString('de')`, kein `','` in Zahlen), kein ß.
- **Rücklink** auf den Abschnitt der Themenseite (mit Anker), im Aussehen der Datei: Titelfolie, Kopfzeile oder Marke.
  Präsentationen zusätzlich: auf den Folien kein Name, kein Datum, keine Marke im Folienkopf; Fusszeile nur mit der
  Adresse als absolutem Link (hat die Datei keine Fusszeile: die Kopfzeile dafür nehmen), neben «Vollbild» die Taste
  «Präsentationen» zur Übersicht. Der Foliensatz braucht `id="deck"`, sonst liest `verify_praesentationen.js` den
  Skripttext mit.
- Kein Karoraster auf Präsentationsfolien.
- Speicher-Schlüssel nach der Tabelle (solange unveröffentlicht), Absatz in `rechtliches.html`,
  der genau sagt, was gespeichert wird — vorher im Code nachweisen, dass nichts übermittelt wird.
- Bedienbarkeit bei 360 px: Leisten umbrechen lassen (`@media (max-width:700px)`), sonst nichts am Aussehen.
- Rechnung zwischen `// ── KERN:ANFANG` und `// ── KERN:ENDE`, ohne DOM, wenn der Selbsttest sie in `node:vm` lädt.
  Liegt Rechnung verstreut, in einen Block zusammenziehen. Braucht der Test weitere Teile (Texte, Rechenwege),
  zweites Paar `KERN-ZUSATZ:ANFANG/ENDE`. Lädt der Test die ganze Seite in jsdom (Physik-Muster), braucht es keine
  Marken; dann die geprüften Funktionen nennen und sie im Seitenskript nicht umbenennen.
- Symbole, die mit der Bibliothek der Site kollidieren (`physiklib.js`/`mathlib.js`, `nav.js`), umbenennen — nur
  nötig, wenn die Datei die Bibliothek einbindet (Beispiel: `fmt` → `fnum` in der Schiefen Ebene).

**Fallen, die schon Zeit gekostet haben:**

- **Escaping**: TeX in JS-Strings braucht `\\(`. Ein einfacher `\` vor `; , ! :` verschwindet still. Python-Ersetzungen
  mit `r'''…'''`; Testkopien mit absichtlichen Fehlern **mit node bauen** und mit `od -c` kontrollieren — sed, perl und
  Python-Heredocs haben dabei schon falsch ersetzt, und der Test sah dann eine heile Datei.
- **MathJax**: Erweiterungen in `loader.load` vorladen (`tex2svg` arbeitet synchron); Farben in Makros mit `##`
  (`\\color{##1c6fb8}`), `[HTML]` gibt es nicht; `<option>` kann kein MathJax → Klartext in der Liste, TeX auf der Folie;
  Skript-Texte über `mjHTML` (Vorlage in Mathe: `praesentationen/einheitskreis.html`).
- **CSS des Originals** trifft auch MathJax-SVGs: `.fig svg`, `.karte svg` → `.fig>svg`, `.karte>svg`. Formeln in
  Flex-Leisten mit `gap` in ein `<span>` fassen.
- **Skript sucht ohne Einschränkung** (`querySelectorAll('svg')`): jedes zusätzliche SVG verschiebt die Zuordnung.
- **Text mit Formeln in Flex-Containern** (Legenden, Statuszeilen mit `display:flex`): Formel und Text werden
  eigene Flex-Elemente, Leerzeichen fallen weg oder `gap` reisst Lücken («\(s(t)\) , Parabel»). Text in ein `<span>`
  fassen oder den Container auf Fliesstext stellen; im Browser ansehen, die Prüfer sehen es nicht.
- **Markup aus JS-Vorlagen**: IDs in `${…}`-Vorlagen sind keine doppelten IDs; der Pre-Flight zählt IDs nur
  ausserhalb von `<script>` (Elektrolabor).

## 4 · Prüfen

1. **Jede Zahl** in Aufgaben, Lösungen, Beispielen, Musterlösungen und Toleranzen mit `python3` nachrechnen,
   bevor die Texte angefasst werden.
2. **Selbsttest** `scripts/verify_<name>.js` nach dem Muster aus der Tabelle (`Math.random` mit festem Startwert,
   Zustände von aussen setzen), Gegenrechnung in `python3` **auf einem anderen Weg** (Konstruktion aus Koordinaten,
   Abtasten und Halbieren, Energiebilanz, Knotenregel). Bei Werkzeugen mit «Prüfen»: die Musterlösung als Eingabe
   muss angenommen, eine verstümmelte abgelehnt werden. In `preflight.py` in die Liste der Selbsttests eintragen
   (`for name in (…)`).
3. **Gegenprobe**: zwei Fehler absichtlich einbauen (Prüfung immer «richtig», Rechnung um 1 % falsch), Test muss
   anschlagen, dann Original zurück (`cp … .bak` vorher).
4. Präsentationen: `node scripts/verify_praesentationen.js` (klickt jeden Knopf, jeden Regler, jede Option,
   setzt jede Formel).
5. **Browser**: Server `python3 -m http.server 8899 --bind 127.0.0.1`, Playwright aus `node_modules`
   (Option `viewport`, nicht `viewportSize`; `window.innerWidth` mitmessen); 1280×800 (hell und, falls die Datei es
   kann, dunkel), 1024, 360: Konsolenfehler, 404, seitliches Scrollen, Rücklink, Footer, kein rohes `\(`.
   `node .claude/tools/render-check.mjs <Datei>` und `node .claude/tools/pruef-mathjax.mjs <Datei>` (mit Formeln).
   **Jede Folie, jedes Thema, jede Übung, jeden Posten im letzten Schritt aufnehmen und die Bilder ansehen.**
   Server danach über den Port beenden (`ss -ltnp | grep :8899` → pid → `kill`), **nicht** mit `pkill -f`
   (trifft die eigene Shell).

## 5 · Einhängen

- Übersicht (`werkzeuge.html` / `simulationen.html` / `praesentationen.html`): Kachel unter Lerngebiet bzw. Fach und
  Themenbereich, je Themenseite eine Pille mit Anker; Link mit `target="_blank" rel="noopener"` und «(öffnet in neuem
  Fenster)» im `aria-label`, wenn die Datei kein `nav.js` hat.
- Baustein im Abschnitt jeder Themenseite, nach Definition/Beispiel, vor ❓ und Mini-Check
  (`🛠 Werkzeug:` / `🧪 Simulation:` / `📽 Präsentation:`, Link «Zum … (neues Fenster) →» bzw. «Zur Simulation (neues
  Fenster) →»). Je Aufgabenart höchstens ein Verweis pro Seite, gegebenenfalls mit Anker `#aufgabe-<art>`.
- `scripts/build-seo.py` (`SEITEN`, Beschreibung 140–165 Zeichen nachzählen, `ort=`), `scripts/build-suchindex.py`
  (Eintrag nach der Tabelle, Zeile «Suchindex»), beide laufen lassen.
- Skelett-Ausnahme nach der Tabelle.
- Absatz in der `CLAUDE.md` des Ordners: was es ist, wo verlinkt, was angepasst wurde, welche Ausnahmen
  (Klartext-Formeln, Notation, Aussehen) auf wessen Wunsch. Änderungsnotiz nach der Tabelle.
- Speichert die Datei etwas: Schlüssel in der Wurzel-`CLAUDE.md` nachführen, wo die `localStorage`-Nutzer aufgezählt sind.
- Änderung am geteilten Werkzeug (`preflight.py`, `nav.js`, Prüfskripte, **dieser Skill**): vorher
  `python3 scripts/abgleich.py --diff scripts/abgleich.py`, dann Eintrag in `OFFEN`. Ins Schwesterrepo wird nie
  geschrieben.

## 6 · Abschliessen

`python3 .claude/skills/preflight/preflight.py <neue Datei> <geänderte Themenseiten> <Übersicht>`; bei
`nav.js`/`style.css`-Änderungen über alle Seiten. Nur bei `ALLE CHECKS BESTANDEN` committen, danach
`build-seo.py` ein zweites Mal und die Datumsänderung mitcommitten. Die Commit-Message zählt auf, was angepasst
wurde, und sagt, dass sonst nichts geändert wurde (`diff` gegen `$SP/original.html`). Commit-Hashes im Bericht
mit `git log --oneline` nachsehen, nicht aus dem Gedächtnis. **Nie pushen.**

Bericht an den Auftraggeber: was angepasst wurde, was bewusst nicht, was geprüft wurde (mit Zahlen), welche Fehler
beim Einbau auftraten und behoben sind, was offen bleibt (Handy, Ausnahmen), und eine Frage, falls ein
weiterer Verlinkungsort naheliegt.
