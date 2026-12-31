# HOWTO — Neue Themenseite anlegen

Schritt-für-Schritt-Anleitung für das Hinzufügen einer neuen RLP-Themenseite zu Physik begreifbar. Folgt dem Master-Schema aus `STYLEGUIDE.md` §4.

> **Projektstand (Dezember 2026):** Alle 10 RLP-Teilgebiete (p4-1 bis p6-2) sind vollständig ausgebaut, dazu die fünfteilige Vorwissen-Reihe (p0-0 bis p0-3 und p0-5) und die Vertiefungsseite p6-1a. Jede Themenseite der Lerngebiete 4 bis 6 trägt eine Reihe vertonter Erklärclips, und jede Animation der Themen- und Vorwissenseiten hat ihren eigenen Clip (Abschnitt 7). Diese Anleitung dient damit als Referenz für **zusätzliche oder optionale** Seiten über die RLP-Grundlagen hinaus (z.B. Magnetismus / Elektromagnetismus, Schwingungen) sowie als Nachschlagewerk für Aufbau und Konventionen. Als gespiegelte Vorlage eignet sich jede fertige Themenseite; als Referenzmuster für Animationsstruktur dient `p4-5-hydrostatik.html`.

---

## 1. Vorbereitung

### 1.1 RLP-Kompetenzen extrahieren

Aus dem RLP (`../physik.pdf` — SBFI, 13.06.2025, Abschnitt **7.5.4.1 Gruppe 1**,
S. 85–88) die Kompetenzen des Teilgebiets **wörtlich** herausziehen. Wörtlich
heisst wörtlich: keine Kürzung, keine Formel, keine Ergänzung. Für 4.2 Dynamik
sind es genau zwei:

- den Zusammenhang zwischen Kraft, Masse und Beschleunigung beschreiben
- das zweite Newton’sche Gesetz in einfachen Fällen (gleichmässig beschleunigte
  geradlinige Bewegung und gleichförmige Kreisbewegung) anwenden

Was die Seite darüber hinaus behandelt — bei 4.2 etwa Hooke, Haft- und
Gleitreibung und die schiefe Ebene — gehört in die **Lernziele** darunter, nicht
in den Kompetenzblock (STYLEGUIDE §4.1). Bis zum 08.09.2026 stand hier ein
Beispiel, das genau diesen Fehler vormachte.

**Vorsicht bei der Textextraktion:** Zwei Halbsätze des PDF stehen in einem
Subset-Font und fehlen in jeder naiven Extraktion — der Kern von 4.2 und das
Pascal’sche Gesetz in 4.5. Und der RLP führt Physik viermal, je Berufsgruppe;
nur Gruppe 1 gilt. Beides steht mit Beleg in STYLEGUIDE §4.1.

### 1.2 Skript-Kapitel überfliegen

Das entsprechende PDF aus dem Project-Knowledge ansehen (z.B. `2_PhysikBMDynamik.pdf` für 4.2):
- Welche Begriffe deckt das Skript ab, die im RLP nicht expliziert sind, aber didaktisch dazugehören?
- Welche Beispielszenarien sind in der BM üblich? (Auto auf Strasse, Lift, schiefe Ebene, …)
- Welche Spezialfälle und Aufgabenstellungen werden behandelt?

Ergebnis ist eine Vollständigkeits-Checkliste, KEINE Vorlage zum Abschreiben.

### 1.3 Animationsplan skizzieren

5-10 Canvas-Animationen pro Themenseite. Beispielplan für 4.2 Dynamik:
1. Trägheit (Auto bremst, Insasse fährt weiter)
2. F=m·a mit Schiebern für m und F
3. Aktio = Reaktio (zwei Kugeln, Impulserhaltung)
4. Reibung auf schiefer Ebene (Winkel-Schieber)
5. Federkraft (Hookesches Gesetz mit Schieber für x)
6. Atwoodsche Fallmaschine (zwei Massen, Beschleunigung)

---

## 2. HTML-Datei erstellen

### 2.1 Pfad und Benennung

```
themen/p<lerngebiet>-<nr>-<kurzname>.html
```

Beispiele:
- `themen/p4-1-kinematik.html`
- `themen/p4-2-dynamik.html`
- `themen/p5-1-temperatur.html`

Kurzname: in Kleinbuchstaben, mit Bindestrichen, ohne Umlaute (statt `wärmeausdehnung` → `waermeausdehnung`).

### 2.2 Skelett

Mindestens muss vorhanden sein:

```html
<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>X.Y Themenname — Physik begreifbar</title>
  <link rel="stylesheet" href="../schriften.css">
  <link rel="stylesheet" href="../style.css">
  <!-- MathJax-Setup wie in p4-1-kinematik.html; Skript lokal:
       <script src="../vendor/mathjax/tex-svg.js"></script> -->
  <style>/* Widget-Styles spezifisch für diese Seite */</style>
</head>
<body>
  <div id="nav-root"></div>
  <div class="page-wrap">
    <main class="content">
      <!-- 13-Punkte-Master-Schema -->
    </main>
    <aside class="toc-wrap"><div id="toc"></div></aside>
  </div>
  <!-- FUSS:ANFANG — generiert von scripts/build-seo.py, nicht von Hand ändern -->
  <!-- FUSS:ENDE -->
  <script src="../nav.js"></script>
  <script src="../suche.js"></script>
  <script src="../physiklib.js"></script>
  <script src="../anim-hinweise.js"></script>
  <script>
    buildNav({ id: 'p4-2', kapitelNr: '4.2', kapitelTitel: 'Dynamik',
               prev: { nr: '4.1', titel: 'Kinematik des Schwerpunkts', url: 'p4-1-kinematik.html' },
               next: { nr: '4.3', titel: 'Energie', url: 'p4-3-energie.html' } });
    // … Animationscode …
  </script>
</body>
</html>
```

**Keine Fremdhosts.** Schriften kommen aus `../schriften.css`, MathJax aus
`../vendor/mathjax/tex-svg.js` — nie von `fonts.googleapis.com` oder
`cdn.jsdelivr.net`. Sonst geht bei jedem Seitenaufruf die IP-Adresse der
Besucherin an einen Dritten, während der Fussbereich «Keine Cookies · Kein
Tracking» verspricht. Der Pre-Flight meldet einen Fremdhost als `[FEHLER]`.
Wer eine alte Datei kopiert, stellt sie mit
`python3 scripts/schriften-lokal.py --schreiben` und
`python3 scripts/mathjax-lokal.py --schreiben` um (beide sind wiederholbar und
rechnen die `../`-Tiefe selbst aus).

### 2.2b Vorwissen-Kasten

Direkt unter den `.rlp-kompetenzen` steht auf jeder Themenseite der Lerngebiete
4 bis 6 ein Kasten mit dem Vorwissen, das die Seite voraussetzt:

```html
<div class="block block-tipp">
  <div class="block-titel">💡 Vorwissen zu dieser Seite</div>
  <p>Diese Seite setzt die <a href="p0-3-messen-waagen-dichte.html#dichte">Dichte</a>
  und die <a href="p0-2-vorwissen-physik.html#praefixe">Druckeinheiten mit ihren
  Vorsilben</a> voraus. Beides steht im
  <a href="../leitprogramme/leitprogramm-vorwissen.html">Leitprogramm «Grössen, Messen,
  Druck»</a> als Kurs.</p>
</div>
```

Zwei bis drei Abschnitte, nicht mehr, und **immer mit Anker** — ein blosser
Seitenlink lässt die Leserin in einer 200-kB-Seite stehen. Die Gegenrichtung
pflegt die Vorwissenseite selbst (Kasten «💡 Lieber geführt durcharbeiten?»).

### 2.2c Verweis auf die Kompetenzmatrix

Zwischen Kompetenzblock und Vorwissen-Kasten steht die Zeile «🎯 Meinen Stand einschätzen» mit dem Link auf das
Teilgebiet (`../kompetenzen.html#tg-4-2`, STYLEGUIDE §4.1; Vorlage: eine der zehn Themenseiten). Eine Seite über den
RLP hinaus hat keinen Kompetenzblock und darum auch diese Zeile nicht.

### 2.3 Vorlage zum Spiegeln

Die beste Vorlage ist `themen/p4-1-kinematik.html`. Reihenfolge zum Bauen:

1. Skelett kopieren, IDs anpassen
2. Punkt 1 (Titel + RLP) ausfüllen
3. Punkt 2 (Einstieg) — ein kurzer Phänomen-Block
4. Punkt 3 (Definitionen) — pro Begriff ein `.block-def`
5. Animationen anlegen (jeweils mit `<canvas id="aN-cv">` + zugehörige `drawAN()`-Funktion)
6. Aufgaben A1-A6 — **alle** im einheitlichen `block-aufg`-Muster (STYLEGUIDE §5.5), nie das alte `aw`-System
7. Zusammenfassung
8. Zusatzmaterial — die Druckseiten-Links zeigen auf `../downloads/themen/p4-2-dynamik/...`
   (Handout, Anki-Deck, Teste-dich-selbst, Aufgabenserie)
9. Externe Ressourcen — Sektion 13 nach HOWTO-externe-ressourcen.md

---

## 3. Animationscode

### 3.1 Standardmuster für Schieber-Animation

```js
function drawA1() {
  const v  = +document.getElementById('a1-v').value;
  document.getElementById('a1-v-val').textContent = v + ' m/s';

  const cv = initCanvas('a1-cv', 280, false);
  const grid = drawGrid(cv.ctx, cv.W, cv.H, -1, 11, -5, 50);
  drawAxesUnits(cv.ctx, cv.W, cv.H, grid.cx, grid.cy, 't [s]', 's [m]');

  // ... eigentliche Zeichnung
  cv.ctx.strokeStyle = '#8a4a0e';
  cv.ctx.lineWidth = 2.8;
  // ...
}
document.getElementById('a1-v').addEventListener('input', drawA1);
```

**Achsen-Wertebereich klug wählen** (`drawGrid` wählt Tick-Schritte automatisch — siehe STYLEGUIDE §3.4):
- Etwas Reserve links/unten: `-0.5, hMax+0.5, -pMax*0.05, pMax*1.05` statt `0, hMax, 0, pMax`
- Werte in passender Einheit aufbereiten (Pa → kPa, N → kN, m → cm), damit Tick-Werte ein- bis dreistellig bleiben
- Bei sehr grossen Bereichen (z.B. `0..1334 kPa`) ist nichts zu tun — `niceStep` wählt 200er-Schritte automatisch

### 3.2 Standardmuster für RAF-Animation (Play/Pause)

Siehe Animation 3 (Freier Fall) und Animation 5 (Kreisbewegung) in `p4-1-kinematik.html`.

### 3.3 Globale renderAll() + resize

Alle Animationen müssen sich nach Fenstergrösse anpassen:

```js
function renderAll() {
  drawA1(); drawA2(); drawA3(); /* ... */
}
document.addEventListener('DOMContentLoaded', renderAll);
window.addEventListener('resize', renderAll);
```

**Formeln neu rendern:** Wer per `innerHTML` LaTeX in die Seite schreibt, ruft
danach `mjTypeset([ziel])` aus `physiklib.js` auf — nie direkt
`MathJax.typesetPromise(…)`. Der Helfer serialisiert alle Durchläufe und wartet
zuerst auf `MathJax.startup.promise` (STYLEGUIDE §2.8).

> **Fehlerbild «Formeln rendern sporadisch leer»** — tritt beim Hard-Refresh auf,
> nicht beim Zurückblättern aus dem bfcache. Ursache ist fast immer ein eigener
> `MathJax.typesetPromise(…)`-Aufruf beim Laden, der mit MathJax' initialem Render
> kollidiert, oder zwei überlappende Re-Typesets auf demselben Element. Abhilfe:
> den Aufruf durch `mjTypeset(…)` ersetzen.

### 3.4 Animations-Hinweise in der Titelzeile

Jede Animation erhält statt der Bedienungszeile unter dem Titel eine `<div class="widget-titelzeile">`, die den `<h3>`-Titel und die beiden Rollover-Hinweise «💡 Worauf achten?» und «✓ Erkenntnis» auf einer Zeile bündelt (Muster und Inhaltsregeln: STYLEGUIDE §5.6). Gestaltung kommt aus `style.css`, die Logik aus `anim-hinweise.js` — also nichts pro Seite duplizieren, nur das Markup einsetzen. Wichtig: sichtbarer Text in Projekt-Notation `\(…\)`.

Der `<h3>` trägt einen **Anker**, die Nummer schreibt der Generator (STYLEGUIDE §5.9):

```html
<h3 id="anim-schiefer-wurf">Animation 4 · Schiefer Wurf</h3>
…
Probe mit <a class="anim-ref" href="#anim-schiefer-wurf">Animation 4</a> (Winkel 40°) …
```

Nach jedem Einfügen, Löschen oder Verschieben einer Animation `python3 scripts/build-animationen.py` laufen lassen — er zieht Titel- und Verweisnummern gemeinsam nach, sodass ein Einschub keinen Textverweis mehr brechen kann. Nummern nie von Hand setzen; der Pre-Flight meldet Abweichungen als `[FEHLER]`.

---

### 3.5 Höhe und Bedienung im Bild

- **Bedienung und Bild zugleich sichtbar.** Sind Bedienelemente und Bild einer
  Animation bei 1280×720 zusammen höher als etwa 650 px, kommt sie in
  `.anim-layout`: Bild links, Bedienung rechts, Formelzeile und Live-Box darunter
  (STYLEGUIDE §5.11; Referenz: Anim. 1 und 10 auf `p6-2`).
- **Gerät im Bild bedienen**, wo die Zeichnung ein Bedienteil zeigt (Drehschalter,
  Buchse, Schalter): Klickflächen beim Zeichnen registrieren, ein Klick ruft
  `.click()` auf den vorhandenen Knopf, die Knöpfe bleiben als Tastatur-Ersatz im
  Aufklapper (STYLEGUIDE §5.12; Referenz: Anim. 4 auf `p6-2`).

## 4. Navigation aktualisieren

### 4.1 nav.js

In `nav.js` sind alle bestehenden Themenseiten der Sidebar über die zentrale Seitenliste (`id`/`nr`/`titel`/`url`) erfasst; ein Status-Feld („fertig\"/„geplant\") führt `nav.js` nicht — der Status lebt allein in den Karten von `index.html`. **Für eine zusätzliche Seite genügt ein neuer Listeneintrag** mit korrekter `url`, sobald die HTML-Datei am erwarteten Pfad existiert. Das «Ausblick»-Panel in `nav.js` (Menü «Über», Abschnitte „Erstellt\"/„Ideen für den Ausbau\") nachführen, wenn sich ändert, was dort steht: die Zahl der Teilgebiete, der Vorwissenseiten oder der Kompetenzen und die Rubriken. Umgesetzte Ideen dort streichen.

### 4.2 index.html

Auf der Startseite im Feld des Lerngebiets (`<div class="tc" id="tc-…">`) eine Karte ergänzen:

```html
<a href="themen/p4-2-dynamik.html" class="karte fertig">
  <span class="k-id">4.2</span>
  <span class="k-tit">Dynamik</span>
</a>
```

Nummer und Titel stehen auf einer Zeile, die Karte ist nur so breit wie ihr Text (seit 27.12.2026) — kurze Titel halten ein
Lerngebiet in einer Reihe. Im Kopf des Lerngebiets die Zahl der Teilgebiete nachführen («100 Lektionen · 5 Teilgebiete»); einen Zahlenblock
mit «fertig» und «geplant» gibt es nicht mehr. Die Leiste unter den Lerngebieten (Lernen, Üben, Automatisieren, Verknüpfen) zeigt auf
die Übersichten und bleibt, wie sie ist, ebenso der Knopf «Kompetenzmatrix» neben dem Seitentitel.

### 4.3 prev/next in Nachbar-Seiten

Die buildNav-Aufrufe der Nachbar-Themenseiten anpassen, sodass sie auf die neue Seite zeigen.

---

## 5. Druckseiten (Zusatzmaterial)

Pro Themenseite werden 3 Druckseiten und 1 Anki-Deck angelegt unter:

```
downloads/themen/p<lg>-<nr>-<kurzname>/
├── handout.html
├── ankideck.apkg
├── teste-dich-selbst.html
└── aufgabenserie.html
```

Skelett aus der Pilot-Themenseite p4-1 holen (`downloads/themen/p4-1-kinematik/...`) und anpassen:
- Header umtitulieren („Handout — Theorie zu Dynamik")
- Backlink ändern: `../../../themen/p4-2-dynamik.html#downloads`
- Inhalte 1:1 aus der Themenseite übernehmen (nur Theorie-Teile, keine Animationen — die Druckseiten sind reine A4-Theorie)

CSS in `downloads/print.css` (gespiegelt aus Mathe mit Bernstein-Akzent).

Die Karten des Anki-Decks stehen in `scripts/build_apkg_p<lg>-<nr>.py`. Das Bauskript legt ein **neues** Deck an; für
Änderungen an einem veröffentlichten Deck den Text dort anpassen und `python3 scripts/anki-nachfuehren.py` laufen lassen:
Es überträgt nur die geänderten Karten und behält die Kennungen, damit Lernende beim erneuten Import ihren Lernstand
behalten. `--check` meldet veraltete Decks und Zeichencodes im Kartentext. Neue Karten kommen ans Ende der Liste.

---

## 6. Pre-Flight

Die Handprüfungen von früher sind abgelöst: Alles, was hier stand — Skelett,
Klassen, physiklib-Abhängigkeit, buildNav, LaTeX-Konventionen —, prüft das
Skript automatisch und gründlicher.

```bash
python3 .claude/skills/preflight/preflight.py themen/<datei>.html
# oder über alle: python3 .claude/skills/preflight/preflight.py themen/*.html
```

Erwartete Ausgabe: `ALLE CHECKS BESTANDEN`. Jede `[FEHLER]`-Meldung wird vor dem
Commit behoben, `[WARN]` ist kein Blocker. Was geprüft wird, steht in `CLAUDE.md`
im Abschnitt Pre-Flight; die Details stehen im Skript selbst.

Vor dem Pre-Flight laufen bei Bedarf die Generatoren:

```bash
python3 scripts/build-animationen.py   # Animationsnummern aus der Dokumentreihenfolge
python3 scripts/build-suchindex.py     # Volltextindex; suchindex.js gehört in den Commit
python3 scripts/build-seo.py           # Metadaten, Footer, sitemap.xml, robots.txt
```

Neue Seite? Dann zusätzlich: Eintrag in `nav.js` (SITE und GROUPS), Karte in
`index.html`, `prev`/`next` der Nachbarseiten und die Tabelle `SEITEN` in
`scripts/build-seo.py` (mit `ort='Physik · ⟪Nr⟫ ⟪Titel⟫'`, der Ortszeile im Footer).

---

## 7. Clipreihe

Zu jeder Themenseite der Lerngebiete 4 bis 6 gehört eine Reihe vertonter
Erklärclips. Zwei Handgriffe an der Seite selbst:

1. **Markerpaar setzen**, nach der Zusammenfassung und vor dem Zusatzmaterial
   (`<h2 id="downloads">`; ohne Zusatzmaterial direkt nach der Zusammenfassung,
   STYLEGUIDE §4 Zeile 11b) — den Rest schreibt der Generator, samt
   `<h2 id="clips">Clips</h2>` und den Transkripten:

   ```html
   <!-- CLIPS:ANFANG — generiert von scripts/build-clips-einbau.py, nicht von Hand ändern -->
   <!-- CLIPS:ENDE -->
   ```

   Fehlt es, meldet `build-clips-einbau.py` `[WARN] pX-Y hat n Clip(s), aber
   keine CLIPS-Marker` und lässt die Seite in Ruhe.

2. **Reihe planen — nach dem Kompetenzblock der Seite**, nicht nach den
   Abschnitten. Jede RLP-Kompetenz braucht einen Clip, der sie trägt; was nicht
   im Block steht, gehört auch nicht in die Reihe. Bauanleitung, Drehbuch-Grammatik
   und Prüfliste: `HOWTO-clips.md`.

3. **Zu jeder Animation ein Clip** (Reihe «Animationen erklärt», Drehbuch-Feld
   `animation`): Er zeigt Aufnahmen der Animation selbst und fasst zusammen,
   was sie zeigt. Der Generator setzt dazu «▶ Clip» in ihre Titelzeile. Beim
   Bau fallen erfahrungsgemäss Darstellungsfehler der Animation auf — die
   gehören an der Animation behoben. Ablauf: `HOWTO-clips.md`, Abschnitt
   «Clips zu einer einzelnen Animation».

---

## 8. Ausliefern

Es gibt keine ZIP-Lieferung mehr. Der Git-Verlauf ist die Dokumentation, und die
Veröffentlichung läuft über GitHub Pages unter `physik.begreifbar.ch` (siehe `SETUP.md` §5):

```bash
git add -A
git commit -m "p4-2: … "   # Seite + was geändert wurde
```

`git push` bleibt beim Auftraggeber (siehe `CLAUDE.md`).
