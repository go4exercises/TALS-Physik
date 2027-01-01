# HOWTO — Präsentationen

**Gilt seit 30.11.2026** (aus Mathe übernommen, dort seit 23.11.2026). Wann ein Foliensatz eine
Präsentation unter `praesentationen/` wird, wie er eingebaut und mit den Themenseiten verbunden wird.
Die Gegenstücke sind `HOWTO-simulationen.md` und `HOWTO-werkzeuge.md`; alle drei sind gleich
gegliedert. Bei Widerspruch gilt `STYLEGUIDE.md` (§6.6).

Ablauf als Skill: **`/einbau ../<Datei>.html`** (`.claude/skills/einbau/SKILL.md`).

Präsentationen werden **extern gebaut** und hier mit wenig Eingriff übernommen (Kinematik, Kreisbewegung) oder **im Haus
gebaut** nach dem Muster von `praesentationen/fluidstatik.html` (die sieben seit 24.12.2026; Einzelheiten in
`praesentationen/CLAUDE.md`). Für beide gilt der Grundsatz von `HOWTO-werkzeuge.md` §9: eigenes Aussehen, sonst die Regeln
der Site.

**Vorbild:** `praesentationen/kinematik.html` (seit 30.11.2026, die erste Physik-Präsentation; Formeln schon
im Original in MathJax, auch in den SVG-Beschriftungen; Selbsttest `scripts/verify_kinematik.js` gegen python3).
Weitere Vorbilder in Mathe (nur lesen, nie dort schreiben): `../tals-mathe/praesentationen/sinussatz-cosinussatz.html`
(Rechenkern zwischen KERN-Marken), `rechtwinkliges-dreieck.html` (Farbmakros in MathJax, `mjHTML`),
`einheitskreis.html` und `planimetrie.html` (Themenwahl über eine Auswahlliste).

---

## 1 · Wozu und Abgrenzung

| | wer führt | wo | Beispiel |
|---|---|---|---|
| **Simulation** | die Lernenden beobachten und verändern einen Vorgang | `simulationen/` | Bungee-Sprung |
| **Werkzeug** | die Lernenden üben oder rechnen mit eigenen Aufgaben und Messwerten | `werkzeuge/` | Einheitentrainer |
| **Präsentation** | die Lehrperson führt Folie für Folie durch ein Thema | `praesentationen/` | Kinematik |

Kennzeichen einer Präsentation: feste Folien im Format 16:9, Schritte mit Pfeiltaste oder Leertaste,
Vollbild, gedacht für den Beamer. Interaktive Teile (Punkt ziehen, Regler) dürfen vorkommen. Sie
ersetzen aber nicht die Animation auf der Themenseite.

**Nicht fürs Handy.** Die Folie ist eine feste Bühne (in Mathe 1600 × 900 px), die auf den Bildschirm
skaliert wird. Bei 360 px Breite wird die Schrift unlesbar. Das ist so gewollt und wird nicht
«repariert». Die Übersicht sagt es den Lernenden.

## 2 · Ablage und Name

- `praesentationen/<name>.html`, Kleinbuchstaben mit Bindestrich, **ohne Nummer**
  (`waermeausdehnung.html`).
- Die externe Originaldatei kommt **nicht** ins Repo. Für den Vergleich liegt sie im Scratchpad;
  die Commit-Nachricht zählt auf, was angepasst wurde.

## 3 · Seitenaufbau

Der ganze Foliensatz bleibt, wie er ist: eigenes `<style>`, eigene Navigationsleiste, eigene Folien.
Angepasst werden nur die Punkte hier.

- **Kopf:** `<html lang="de-CH">`. Die leeren SEO-Marken wörtlich aus einem Vorbild kopieren (etwa
  `simulationen/virtuelles-elektrolabor.html`), Google Fonts durch
  `<link rel="stylesheet" href="../schriften.css">` ersetzen (vorhanden: Source Sans 3, Source Serif 4,
  JetBrains Mono; eine andere Familie durch die nächstliegende). **Kein fremder Host.**
- **Footer:** die leeren FUSS-Marken nach der Navigationsleiste (`</nav>`). Weil `style.css` fehlt,
  kommen diese Zeilen ins eigene `<style>`. Sie halten den Footer einzeilig, und im Vollbild verschwindet er:
  ```css
  .site-footer{flex:none;color:#9aa3b8;font-size:11px;line-height:1.5;text-align:center;padding:0 16px 6px}
  .site-footer p{display:inline;margin:0 .45em}.site-footer a{color:inherit}
  html:fullscreen .site-footer{display:none}
  ```
- **Skript sucht Elemente ohne Einschränkung** (`querySelectorAll('svg')`): Dann zählt jedes zusätzliche SVG der
  Folie mit, auch eine Formel oder ein Symbol, und die Zuordnung verrutscht. Auf das Gemeinte einschränken
  (`.karte>svg`); der Selbsttest meldet so etwas als Laufzeitfehler.
- **Fusszeile jeder Folie:** links nach dem Namen `· <a href="https://physik.begreifbar.ch/">physik.begreifbar.ch</a>`,
  absolut, damit der Link auch in einer heruntergeladenen Datei zur Site führt.
- **Rücklink** auf der Titelfolie, als Satz unter dem Tastenhinweis, mit Anker auf den Abschnitt:
  `Der Stoff dazu steht in <a href="../themen/…html#abschnitt">5.3 …</a>.` Dazu
  `.stage a{color:inherit}`. In der Tastensteuerung `e.target.matches('button,a')`, damit Enter
  auf dem Link dem Link folgt und nicht weiterblättert.
- **MathJax** statt Formeln aus HTML (`v²`, `Δϑ`, `R₁`, Bruch-Spans). Einstellung vor
  `../vendor/mathjax/tex-svg.js`:
  ```js
  window.MathJax={loader:{load:['[tex]/boldsymbol','[tex]/color']},
    tex:{packages:{'[+]':['boldsymbol','color']},inlineMath:[['\\(','\\)']],displayMath:[['\\[','\\]']],
         macros:{B:['\\boldsymbol{#1}',1], ca:['{\\color{##8a4a0e}{#1}}',1]}},
    svg:{fontCache:'local'},options:{enableMenu:false},startup:{typeset:false}};
  ```
  - `startup:{typeset:false}`: Die Folien entstehen erst im Skript. Gesetzt wird danach, in einem Zug.
  - **Erweiterungen vorladen** (`loader.load`). `MathJax.tex2svg` arbeitet synchron und kann eine
    Erweiterung nicht nachladen. Fehlt sie, bleibt die Formel roh stehen.
  - **Farben in Makros mit `##`**: `{\\color{##8a4a0e}{#1}}`. Ein einfaches `#8a4a0e` liest
    MathJax als Parameter `#8` («Illegal macro parameter reference»). Das Modell `[HTML]` kennt MathJax 3
    nicht.
  - `fontCache:'local'`: Jede Formel trägt ihre Glyphen selbst. Das ist nötig, weil `mjHTML` die SVG als
    Text einsetzt.
- **Formeln, die das Skript erst setzt** (Live-Anzeigen, Werte der Regler, Rechenwege), gehen durch
  `mjHTML(el, html)`. Die Funktion ersetzt jedes `\(…\)` im Text durch die SVG von `MathJax.tex2svg`.
  Vor dem Start von MathJax schreibt sie den Text roh und merkt sich das Element; beim Start wird alles
  nachgesetzt. Vorlage aus Mathes `rechtwinkliges-dreieck.html` kopieren (mit Abbruch, wenn sich nichts
  geändert hat: Das spart bei Tweens 60 Neusetzungen je Sekunde). Am Ende des Skripts:
  ```js
  {const zeigen=()=>document.body.classList.add('mj');
    if(window.MathJax&&MathJax.startup&&MathJax.startup.promise){
      MathJax.startup.promise.then(()=>{MJ=true;MJ_EL.forEach(el=>mjHTML(el,el._mj));return MathJax.typesetPromise([deck])})
        .catch(e=>console.error(e)).finally(zeigen)}
    else zeigen();
    setTimeout(zeigen,4000)}
  ```
  Dazu `body:not(.mj) #deck{visibility:hidden}`, damit beim Laden kein rohes TeX aufblitzt.
- **TeX in JS-Strings mit doppeltem Backslash**: `'\\(\\alpha\\)'`. Ein einfacher Backslash vor `;`, `,`,
  `!` oder `:` verschwindet still: Aus `\;` wird `;`, und das ist gültiges TeX. Der Selbsttest (§6) sucht
  danach.
- **Fallen im CSS des Originals:**
  - Regeln wie `.karte svg{height:280px}` oder `.fig svg{width:860px;height:640px}` gelten auch für die SVGs von
    MathJax. Auf das gemeinte Element einschränken (`.karte>svg`, `.fig>svg`).
  - Text in `<option>` kann MathJax nicht setzen: In Auswahllisten bleibt Klartext, auf der Folie
    steht dieselbe Angabe in TeX (Muster `t`/`tt` in Mathes `einheitskreis.html`).
  - Ist ein Container `display:flex` mit `gap` (Bedienleiste `.ctl`), wird jede Formel ein eigenes
    Flex-Element mit Abstand. Den Text in ein `<span>` fassen.
- **Beschriftungen in Figuren** (SVG-`<text>`, Canvas) bleiben Text mit `α`, `²`, `·`, wie in den
  Animationen der Themenseiten. Eine Meldung, die in der Figur *und* im Text steht, wird einmal mit
  `\(…\)` geschrieben und für die Figur umgewandelt (Muster `klartext()` in Mathes `sinussatz-cosinussatz.html`).
- **Notation und Begriffe:** Hausregeln gelten wie überall (Dezimalpunkt, kein ß, SI-Einheiten, Liter
  klein, `·` nur als Malpunkt in Wertanzeigen). Weicht die Notation sonst von der Themenseite ab
  (Formelzeichen, Begriffe), legt `/einbau` das dem Auftraggeber vor; der Entscheid steht in
  `praesentationen/CLAUDE.md`. Freigegebene Texte des Auftraggebers bleiben wörtlich.
- **Rahmen wie die Mathe-Präsentationen** (Wunsch des Auftraggebers, 30.11.2026; Vorbild Mathe
  `praesentationen/rechtwinkliges-dreieck.html`, in Physik `praesentationen/kinematik.html`): dunkler Rand, die Folie als
  Blatt 16:9 auf die freie Fläche eingepasst, im Blatt oben rechts der Abschnitt, unten links
  `<a href="https://physik.begreifbar.ch/">physik.begreifbar.ch</a>` und rechts «n / N»; kein Name, kein Datum, keine
  Marke. Unten die Leiste: ‹ Zurück · Folie n / N · Weiter › · Index · Vollbild · Präsentationen (Link auf
  `../praesentationen.html`). Rechts der **Folienindex**, nach Abschnitten gegliedert, Klick springt zur Folie, die Taste
  «Index» blendet ihn aus (unter 700 px immer aus). Keine Folienpunkte, der Index ersetzt sie. Ist der Index aus
  (etwa im Vollbild), steht rechts neben «Präsentationen» eine Auswahlliste der Folien (`#wahl`, nach Abschnitten,
  «n · Stichwort»), die immer die aktuelle Folie zeigt (Wunsch des Auftraggebers, 30.11.2026). Beim Wechsel ins
  Vollbild blendet sich der Index aus (grösseres Blatt, lesbarer am Beamer), beim Verlassen kommt der vorige Zustand
  zurück; ein Anker `#n` springt auch bei offener Präsentation (`hashchange`) (check-quali, 08.12.2026). «‹ Zurück» ist auf der ersten,
  «Weiter ›» auf der letzten Folie grau (`disabled`, wie in Mathe; 09.12.2026).
  Sind die Folien in `rem` gesetzt (Vorlage der Kinematik), setzt das Navigationsskript die Schriftgrösse aus der
  Blatthöhe (`1 rem = 0.02 · Höhe`), so skaliert der Inhalt mit wie die Bühne 1600 × 900 in Mathe.
- **Home-Knopf** (seit 01.01.2027): nach `schriften.css` auch `<link rel="stylesheet" href="../heim.css">`, dazu `a.heim.hell` als erstes
  Element in `#buehne` und die Regel `#buehne>.heim` im eigenen `<style>`; beides aus `kinematik.html` kopieren. Der Knopf steht oben links
  im dunklen Rand; `passe()` rückt das Blatt nach unten, wenn der Rand zu schmal ist. Auf der Folie selbst steht er nie.
- **Abschnitt und Stichwort je Folie:** Jede `<section class="folie">` trägt `data-abschnitt="…"` (Kopfzeile des Blatts,
  Gruppe im Index) und `data-stichwort="…"` (Eintrag im Index; zwei bis fünf Wörter, ohne Formel, Aufgaben als
  «Aufgabe: …», die erste Folie «Titelfolie»). Im Navigationsskript keinen `//`-Kommentar ans Ende einer Zeile setzen,
  auf der weiterer Code folgt: Die Skripte der Vorlage stehen teils einzeilig.
- **Kein Karoraster** auf den Folien (Entscheid des Auftraggebers in Mathe, 23.11.2026, gilt für jede
  neue Präsentation): Die `background-image`-Zeilen mit dem Raster in `.stage` entfernen, die
  Papierfarbe bleibt.
- **Farben** behalten ihre Bedeutung (STYLEGUIDE): grün richtig, rot Fehler; Vektorfarben wie auf der
  Themenseite. Getauscht wird nur eine umgedeutete Farbe.
- **Rechnung** zwischen `// ── KERN:ANFANG` und `// ── KERN:ENDE`, ohne DOM, sobald die Präsentation
  aus Eingaben rechnet (Fallauswahl, Regler mit Rechenweg). Feste Aufgaben brauchen keinen Kern, aber
  jede Lösung wird vor dem Einbau mit `python3` nachgerechnet.

## 4 · Eintragen

### 4a · Erste Präsentation: Rubrik freischalten

Erledigt am 30.11.2026 mit `praesentationen/kinematik.html`; steht hier als Protokoll, falls die Rubrik je neu
aufgebaut werden muss. Einmalig, zusammen mit der ersten Präsentation (Vorbild jeweils der Eintrag «Werkzeuge»; die Stellen
in Mathe zeigt `git show 17a39e2b` im Mathe-Repo, nur lesen):

1. **`praesentationen.html`** im Root, Gerüst von `werkzeuge.html` kopieren: `buildNav({ id:'praesentationen' })`,
   Marken `<!-- PRAESENTATIONEN:ANFANG -->`/`<!-- PRAESENTATIONEN:ENDE -->`, Lerngebiete als `<h2 id="lg4">` usw.
   und `<h2 id="ausserhalb">`, ein Satz, dass Präsentationen für den Beamer gedacht und am Handy nicht lesbar sind.
2. **`nav.js`**: in der Liste «Nachschlagen» nach `werkzeuge.html` ein Eintrag
   `{ href:\`${prefix}praesentationen.html\`, nr:'PRÄ', tit:'Präsentationen', cur:(cfg.id==='praesentationen') }`
   und `'praesentationen'` in `refAktiv`. Danach Pre-Flight über alle Seiten (`nav.js` ändert jede).
3. **`index.html`**: Kachel `clip-hinweis` in der Gruppe «Lernen» (seit 27.12.2026 ohne Symbol `ch-ic`).
4. **`scripts/build-seo.py`**: `'praesentationen.html'` mit `ort='Nachschlagen · Präsentationen'`,
   `typ='article'`, `lrt='Präsentation'`, Beschreibung 140–165 Zeichen.
5. **Suchindex:** nichts einzutragen. `build-suchindex.py` kennt `praesentationen.html` und den Ordner
   schon und nimmt beide auf, sobald es sie gibt.
6. **`STYLEGUIDE.md` §6.6** und **Wurzel-`CLAUDE.md`**: «vorbereitet» durch die erste Präsentation
   ersetzen; den Absatz «Stand» oben in dieser Datei streichen.

### 4b · Jede Präsentation

Eine Präsentation hängt an fünf Stellen:

1. **Übersicht** `praesentationen.html`, zwischen den Marken: eine Kachel unter dem Lerngebiet, wie in
   `werkzeuge.html`, der Link mit `target="_blank" rel="noopener"` und
   `aria-label="Präsentation … (öffnet in neuem Fenster)"`, darunter je Themenseite eine Pille mit Anker.
   Vorschaubild `praesentationen/bilder/<name>.jpg` mit `node .claude/tools/build-sim-bilder.mjs <name>` (Folie und
   Ausschnitt in der Tabelle `BILD`), danach ansehen. Der Titel ist das Thema allein («Kinematik»), ohne Zusatz
   (Entscheid des Auftraggebers, 26.12.2026).
2. **`scripts/build-seo.py`**, Tabelle `SEITEN`: `'praesentationen/<name>.html'`, `typ='article'`,
   `lrt='Präsentation'`, Beschreibung 140–165 Zeichen, `ort='Präsentationen · <Titel>'`. Dann
   `python3 scripts/build-seo.py`, nach dem Commit ein zweites Mal.
3. **Suchindex:** nichts einzutragen (Titel aus `<title>`); `python3 scripts/build-suchindex.py` laufen lassen.
4. **Themenseite**, siehe §5.
5. **Kompetenzmatrix** (nur Lerngebiete 4 bis 6): in `scripts/kompetenzen_lg4.py`, `_lg5.py` oder `_lg6.py` bei jeder
   Kompetenz, zu der der Foliensatz passt, unter `lernen` den Link mit Anker eintragen (Feld
   `praesentation`), mit `#n` auf die erste passende Folie, dann
   `python3 scripts/build-kompetenzen.py`. Dass ein Eintrag fehlt, meldet der Pre-Flight nicht.

Dazu ein Absatz in **`praesentationen/CLAUDE.md`** (beim ersten Mal anlegen, Kopf wie in
`simulationen/CLAUDE.md`): Inhalt, Folien, Besonderheiten, Abweichungen.

## 5 · Verlinken in der Themenseite

Im Abschnitt, zu dem die Präsentation gehört, am Ende vor ❓ und Mini-Check, mit dem Baustein
(Wortlaut fest):

```html
<div class="block block-tipp">
  <div class="block-titel">📽 Präsentation: Titel</div>
  <p>Ein Satz, was der Foliensatz zeigt. <a href="../praesentationen/<name>.html" target="_blank" rel="noopener">Zur Präsentation (neues Fenster) →</a></p>
</div>
```

Nicht am Seitenanfang, nicht auf den Kacheln von `index.html`. Deckt der Foliensatz mehrere
Themenseiten ab, bekommt jede ihren Baustein.

**Leitprogramm:** in der Zeile «Mehr dazu» des passenden Kapitels (Bauskript `scripts/lp/<name>/seite.py`, danach
neu bauen), als «Präsentation (neues Fenster): <a … target="_blank" rel="noopener">Teil</a>». Deckt ein Foliensatz
mehrere Kapitel ab, springt jeder Verweis mit `#n` auf die erste Folie seines Teils (Wunsch des Auftraggebers,
30.11.2026; Vorbild Leitprogramm Kinematik).

## 6 · Prüfen

- **Pre-Flight** über die Präsentation und jede geänderte Themenseite. Skelett, Bibliothek und
  Ressourcen prüft er nur auf `themen/`; alle anderen Checks laufen (ß, Dezimalkomma, IDs, fremde Hosts …).
  `check_sim_wz` prüft Kachel, Verweise und Rücklink-Anker.
- **`scripts/verify_praesentationen.js`** (im Pre-Flight, sobald es `praesentationen/` gibt; dieselbe
  Datei wie in Mathe): lädt jede Seite in jsdom, drückt jeden Knopf, stellt jeden Regler auf Minimum,
  Mitte und Maximum, blättert alle Schritte durch, wählt jede Option und setzt jedes `\(…\)`, das dabei
  entsteht, mit `mathjax-full`, mit den Makros der Seite. Meldet Laufzeitfehler, MathJax-Fehler,
  `undefined`/`NaN`, Dezimalkomma und einfache Backslashes im Skript. Nötig, weil `verify_mathjax.js`
  `<script>` überspringt und eine Präsentation fast alle Formeln im Skript hat.
- **Eigener Selbsttest** `scripts/verify_<name>.js`, sobald ein Kern rechnet, mit Gegenrechnung in
  `python3` auf einem *anderen* Weg (Muster in Mathe: `verify_sinussatz-cosinussatz.js`, Dreieck aus
  Koordinaten konstruieren statt Sinus- und Cosinussatz). In die Liste der Selbsttests in `preflight.py`
  aufnehmen. Einmal absichtlich einen Fehler einbauen und sehen, dass der Test anschlägt.
- **Im Browser** bei 1280 × 800 jede Folie im letzten Schritt ansehen: Lädt MathJax ohne 404, bleibt kein
  rohes `\(` stehen, passt jede Formel in ihren Kasten? Die Bilder ansehen; ein Prüfer sieht
  Überlappung, aber nicht, ob eine Formel riesig geraten ist. `node .claude/tools/pruef-mathjax.mjs` dazu.
- `node .claude/tools/scan-live.mjs` für Wertanzeigen und Canvas-Beschriftungen (Malpunkt als Trennzeichen).

## 7 · Verschieben und Umbenennen

Wie `HOWTO-werkzeuge.md` §7: `git mv`, alte Adresse in `404.html` (`WEITERLEITUNGEN`), alle Verweise
umstellen.

**Die Foliennummer ist eine Adresse.** Lernpfade, Kompetenzmatrix und das Leitprogramm Kinematik verweisen mit `<name>.html#16` auf einzelne
Folien, die Themenseiten 5.1 bis 5.3 nennen die Nummern im Text.
Wird eine Folie eingefügt, gestrichen oder verschoben: `scripts/lernpfad_*.py` (Felder `LERNEN` und `lernen`), `scripts/kompetenzen_lg*.py`,
`themen/` und `leitprogramme/` nach dem Dateinamen durchsuchen und die Nummern nachführen. Der Pre-Flight merkt bei den Lernpfaden nur, wenn es die
Nummer nicht mehr gibt, nicht wenn sie auf eine andere Folie zeigt.

## 8 · Checkliste

- [ ] Präsentation, nicht Simulation oder Werkzeug (§1)
- [ ] erste Präsentation: Rubrik freigeschaltet (§4a)
- [ ] `praesentationen/<name>.html`, `lang="de-CH"`, SEO- und FUSS-Marken, Footer-CSS, `../schriften.css`, Home-Knopf mit `../heim.css`, kein fremder Host
- [ ] MathJax-Einstellung mit vorgeladenen Erweiterungen, `mjHTML` für Skript-Texte, Start am Skriptende, keine Formel mehr als HTML
- [ ] CSS-Fallen: `svg`-Regeln eingeschränkt, Formeln in Flex-Leisten in `<span>`; Karoraster entfernt
- [ ] Rücklink mit Anker auf der Titelfolie, Enter auf Links; Fusszeile mit physik.begreifbar.ch
- [ ] Lösungen in `python3` nachgerechnet; bei Rechenkern: `KERN`-Marken und eigener Selbsttest im Pre-Flight
- [ ] Kachel mit Vorschaubild in `praesentationen.html`, Titel ohne Zusatz, `build-seo.py` (zweimal laufen lassen), `build-suchindex.py`
- [ ] Baustein «📽 Präsentation:» im Abschnitt jeder Themenseite, mit `target="_blank"`
- [ ] in der Kompetenzmatrix unter `lernen`/`praesentation` eingetragen, `build-kompetenzen.py` gelaufen
- [ ] Absatz in `praesentationen/CLAUDE.md`
- [ ] Pre-Flight `ALLE CHECKS BESTANDEN`, jede Folie im Browser angesehen
