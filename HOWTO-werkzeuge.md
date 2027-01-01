# HOWTO — Werkzeuge

**Gilt seit 10.10.2026.** Wann ein Inhalt eine eigene Werkzeugseite bekommt — ein Trainer, ein
Rechner, eine Prüfhilfe —, wo sie liegt, wie sie gebaut, eingetragen und verlinkt wird. Das
Gegenstück für Simulationen ist `HOWTO-simulationen.md`; beide Anleitungen sind gleich
gegliedert und in Mathe gleich gebaut. Bei Widerspruch gilt `STYLEGUIDE.md` §6.6.

---

## 1 · Wozu und Abgrenzung

| Form | Wo | Was man tut | Beispiel |
|---|---|---|---|
| **Animation** | in der Themenseite, `.widget` | Regler bewegen, einen Zusammenhang sehen — ein Bildschirm | Schwingendes Pendel in 4.3 |
| **Simulation** | eigene Seite in `simulationen/` | einen Vorgang beobachten und Grössen verändern | Bungee-Sprung |
| **Werkzeug** | eigene Seite in `werkzeuge/` | eigene Aufgaben oder Messwerte eingeben, üben | Einheitentrainer; Standardabweichung mit eigenen Messwerten berechnen |

**Eine eigene Seite** bekommt ein Inhalt nur, wenn er mindestens eines erfüllt:

- er braucht mehr als einen Bildschirm,
- er hat eine eigene Abfolge (Modi, Runden, Lernstand),
- er wird auch ohne die Themenseite benutzt (zum Üben vor der Prüfung, im Unterricht).

**Gibt man eigene Daten ein**, ist es ein Werkzeug — auch wenn das Ergebnis als Diagramm
erscheint. Die Standardabweichung *zeigen* (Punkte verschieben, Streuung sehen) ist eine
Animation; die Standardabweichung *eigener Messwerte* Schritt für Schritt ausrechnen ist ein
Werkzeug.

## 2 · Ablage und Name

- Ordner `werkzeuge/` im Repo-Root, eine Ebene tief wie `themen/` und `leitprogramme/`.
- Dateiname kebab-case, sprechend, **ohne Nummer**: `einheitentrainer.html`,
  `standardabweichung.html`. Ein Werkzeug hat keine Kapitelnummer und steht nicht im
  Themen-Menü.

## 3 · Seitenaufbau

**Vorlage** (Trainer mit Aufgaben in Schritten: siehe §3a): `werkzeuge/einheitentrainer.html` — Skelett einer Themenseite (`#nav-root`,
`.page-wrap`, `main.content`, `aside.toc-wrap`, leere FUSS-Marken — den Footer schreibt `build-seo.py`) mit Kopf, Werkzeug,
Erklärungsverweisen, Tabellen, häufigen Fehlern und Zusammenfassung; ohne Aufgaben und
Ressourcen.
Die SEO- und FUSS-Marken **wörtlich** aus der Vorlage kopieren, samt «— generiert von scripts/build-seo.py, nicht von
Hand ändern»: Ein nacktes `<!-- SEO:ANFANG -->` erkennt das Skript nicht und setzt einen zweiten Kopf davor, nackte
FUSS-Marken bleiben leer.

Einbindungen, alle relativ eine Ebene hoch — **kein fremder Host**:

```html
<link rel="stylesheet" href="../schriften.css">
<link rel="stylesheet" href="../style.css">
<script src="../vendor/mathjax/tex-svg.js"></script>   <!-- nur mit Formeln -->
…
<script src="../nav.js"></script>
<script src="../suche.js"></script>
<script src="../physiklib.js"></script>
<script src="../anim-hinweise.js"></script>              <!-- mit .anim-hinweis -->
<script src="../minicheck.js"></script>                  <!-- mit .minicheck -->
<script>buildNav({ id:'werkzeuge' });</script>
```

- `buildNav` ohne `homepage`, `kapitelNr`, `prev`, `next` — das Menü markiert «Werkzeuge»
  unter «Nachschlagen».
- **Kopf:** `pt-bereich` «WZ · Werkzeuge», `h1` mit dem Titel, `pt-untertitel` mit einem Satz,
  was man tut. **Rücklink als letzter Satz von `pt-untertitel`**, per Anker auf den Abschnitt:
  «Erklärt wird das Umrechnen auf der Themenseite
  `<a href="../themen/p0-2-vorwissen-physik.html#umrechnen">0.2 Einheiten umrechnen</a>`.»
- **Daten in EINER Struktur.** Einheiten, Faktoren, Grenzen, Rückmeldetexte stehen an genau
  einer Stelle im Skript; Aufgaben, Diagnosen und Tabellen entstehen daraus. Vorbild:
  `ET_GRUPPEN` im Einheitentrainer. Nie einen Faktor an zweiter Stelle notieren.
- **Gespeicherter Zustand nur ausnahmsweise.** Wer `localStorage` braucht (Lernstand):
  eigener, versionierter Key nach dem Muster `tals-physik-<name>-<was>-v1`, ein sichtbarer
  Rücksetzknopf und ein Satz in `rechtliches.html` (Abschnitt Datenschutz, «Eine Ausnahme im
  Browser»). Keine Cookies, nichts verlässt das Gerät.
- **Selbsttest.** Ein Werkzeug, das rechnet oder bewertet, bringt eine Funktion mit, die sich
  selbst prüft (Referenzwerte, Hin- und Rückweg, Grenzfälle, Eingabeformate), und ein
  Skript `scripts/verify_<name>.js`, das die Seite in jsdom lädt und sie aufruft — Muster
  `scripts/verify_einheitentrainer.js`. Das Skript in den Pre-Flight (`run_deep`) aufnehmen.
- Eingaben akzeptieren Dezimalpunkt **und** Dezimalkomma; ausgegeben wird mit Punkt
  (STYLEGUIDE §2).
- **Ein Trainer, ein Bildschirm** (Entscheid des Auftraggebers, 11.10.2026; **physikspezifisch, nicht nach Mathe
  übertragen**). Bei 1280 px soll
  der ganze Trainer ohne Scrollen sichtbar sein. Muster `werkzeuge/fall-und-wurf.html`:
  - Steuerung in einer schmalen Spalte rechts (rund 170 px): Aufgabenart (Anker
    `#aufgabe-<art>` auf dem Knopf, Beschreibung nur im `title`), Auswahl (Bewegung, Stufe …),
    darunter Neue Aufgabe, Tipp, Lösung und Stand. Keine `btn-row` darunter.
  - Ist der Trainer schmaler (Container-Abfrage auf dem Rahmen, `container-type:inline-size`,
    Grenze meist 640 px), steht die Steuerung oben und die Knöpfe unten.
  - Die Aufgabe steht in **einer** Karte (Szene, Auftrag, Eingabe), neben der Skizze statt in
    mehreren Kästen.
  - Was die Grafik zeigt, steht nicht in jedem Aufgabentext. Fall und Wurf etwa: Bezugssystem und
    Luftwiderstand stehen am Achsenkreuz der Skizze (\(x\), \(y\), \(F_W = 0\)).
  - Ausnahme: der Einheitentrainer. Lern- und Prüfungsmodus passen schon; das Freie Üben ist ein
    Arbeitsblatt mit zwei Spalten.

## 3a · Trainer auf dem gemeinsamen Rahmen

Ein Trainer mit Aufgaben in Schritten braucht kein eigenes Oberflächen-Skript. `werkzeuge/trainer-rahmen.js` (global `TR`)
und `trainer-rahmen.css` (Präfix `tr-`) liefern Steuerspalte, Karte, Schritte, Tipp, Lösung, Rückmeldung, Tastatur, Anker
`#aufgabe-<art>`, die «Stolpersteine» (häufige Fehler dieser Sitzung, nur im Arbeitsspeicher) und die bevorzugte
Wiedervorlage. Die Seite liefert nur den Fachinhalt. **Vorlage:** `werkzeuge/wellenbilder.html`.

```js
TR.start({
  diagnosen: { halb: { n: 'Kurzname', t: 'Rückmeldung, die zum Fehler passt' } },
  erzeuge:   { ablesen: (stufe, z) => ({ titel, text, bild, daten, schritte: [ … ] }) }
});
```

- Schritttypen: `wahl` (Text), `bild` (Kacheln), `zahl` (Eingabe mit `soll`, `einheit`, `fehler:[[wert, diagnose]]`), `feld`
  (im SVG ziehen, mit `muster`, `pruefe`, `falsch`). Jeder Schritt hat `frage`, `tipp`, `weg`. Die genaue Beschreibung
  steht im Kopfkommentar von `trainer-rahmen.js`.
- **Jede falsche Antwort trägt eine Diagnose**, und jede steht für ein echtes Fehlerbild, nicht für eine beliebige Zahl.
- `z` ist der Zufall (`z.ganz`, `z.wahl`, `z.misch`, `z.optionen`); nie `Math.random`, sonst ist die Aufgabe nicht
  wiederholbar. `daten` enthält die Grössen für die Nachrechnung.
- **Fachprüfung:** zu jeder Seite gehört in `scripts/verify_trainer_fach.js` ein Eintrag `F['<name>']`, der die Lösung auf
  einem anderen Weg nachrechnet. Fehlt er, meldet `verify_trainer.js` einen Fehler.
- `node scripts/verify_trainer.js [name …] [--gross]` findet alle Seiten mit `trainer-rahmen.js` selbst; er prüft Lösung,
  Diagnosen (jede muss vorkommen), Eindeutigkeit der Optionen, Formelsatz und die Fachprüfung. Im Pre-Flight läuft er mit.
- Beschriftungen in Kacheln so gross wählen, dass sie auf der Seite mindestens rund 8.5 px messen: kleine `viewBox`
  statt kleiner Schrift.

## 4 · Eintragen

An vier Stellen, sonst fehlt die Seite in Übersicht, Suche, Sitemap oder Kompetenzmatrix:

1. **Übersicht `werkzeuge.html`**, zwischen `<!-- WERKZEUGE:ANFANG -->` und
   `<!-- WERKZEUGE:ENDE -->`, unter dem Lerngebiet (`<h2 id="lg0">` usw., bei Bedarf neu
   anlegen) oder unter `<h2 id="ausserhalb">`. Eine Kachel:

   ```html
   <div class="karte-lp">
     <a href="werkzeuge/einheitentrainer.html" class="karte" aria-label="Werkzeug Einheitentrainer"></a>
     <img class="lp-bild" src="werkzeuge/bilder/einheitentrainer.jpg" width="480" height="270" alt="" loading="lazy">
     <div class="lp-kopf">Einheitentrainer</div>
     <div class="lp-satz">Einheiten umrechnen üben.</div>
     <div class="lp-pillen"><a href="themen/p0-2-vorwissen-physik.html#umrechnen" class="ts-link" title="Themenseite 0.2 Grössen, Einheiten und Messen">0.2</a> <a href="themen/p0-5-si-einheiten.html" class="ts-link" title="Themenseite 0.5 Die sieben SI-Basiseinheiten">0.5</a></div>
   </div>
   ```

   Reihenfolge: je Lerngebiet nach dem fachlichen Aufbau der Themenseiten; Lerngebiet 6 ist in die Felder Wellen und
   Elektrizität getrennt. Vorschaubild: `node .claude/tools/build-sim-bilder.mjs einheitentrainer` (Aufgabe und
   Ausschnitt in der Tabelle `BILD`), danach ansehen.

   Ein kurzer Satz (eine Zeile). Darunter in einer Zeile `.lp-pillen` je Themenseite, die auf das Werkzeug
   verweist, eine Pille ohne Text, auf den ersten Abschnitt (Entscheid des Auftraggebers, 11.10.2026, wie in Mathe).
2. **`scripts/build-seo.py`**, Tabelle `SEITEN`: Schlüssel `'werkzeuge/<name>.html'`,
   `typ='article', lrt='Werkzeug'`, Beschreibung 140–165 Zeichen, `themen=[…]`,
   `ort='Werkzeuge · Einheitentrainer'` (Footer-Ortszeile). Dann
   `python3 scripts/build-seo.py` — zweimal, der zweite Lauf nach dem Commit (Git-Datum,
   Kopfkommentar des Skripts).
3. **Suchindex:** nichts einzutragen — `build-suchindex.py` liest `werkzeuge/` von selbst
   (Titel aus `<title>`). Nur `python3 scripts/build-suchindex.py` laufen lassen.
4. **Kompetenzmatrix** (nur Lerngebiete 4 bis 6): in `scripts/kompetenzen_lg4.py`, `_lg5.py` oder `_lg6.py` bei jeder
   Kompetenz, zu der das Werkzeug passt, unter `automatisieren` den Link mit Anker eintragen, je Aufgabenart
   (`#aufgabe-<art>`), dann
   `python3 scripts/build-kompetenzen.py`. Dass ein Eintrag fehlt, meldet der Pre-Flight nicht.

## 5 · Verlinken in der Themenseite

- **Im Abschnitt**, in den der Inhalt gehört — am Ende des Abschnitts, vor den
  Verständnisfragen (❓) und dem Mini-Check. **Nicht** am Seitenanfang (dort steht der
  Leitprogramm-Kasten) und **nicht** auf den Kacheln von `index.html`.
- Baustein, wörtlich:

  ```html
  <div class="block block-tipp">
    <div class="block-titel">🛠 Werkzeug: Einheitentrainer</div>
    <p>Ein Satz, was man dort tut. <a href="../werkzeuge/einheitentrainer.html">Zum Werkzeug →</a></p>
  </div>
  ```

  Vorbild: `themen/p0-2-vorwissen-physik.html`, Abschnitt `#umrechnen`.
- Ein Verweis im Fliesstext (`übt der <a href="../werkzeuge/…">Einheitentrainer</a>`) ist
  zusätzlich erlaubt; der Baustein steht trotzdem dort, wo das Werkzeug inhaltlich hingehört.
- Ein Leitprogramm darf im passenden Schritt auf das Werkzeug verweisen.
- **Regel (Auftraggeber, 10.10.2026): Aus dem Leitprogramm und aus der Themenseite wird auf ein
  Werkzeug verwiesen, und zwar jeweils dort, wo es thematisch passt — je Aufgabenart des Werkzeugs
  höchstens einmal pro Seite.** Hat ein Werkzeug mehrere Aufgabenarten, kann eine Seite also
  mehrere Verweise tragen, aber an verschiedenen Stellen und nie zweimal auf dieselbe Aufgabe.
  Hat es nur eine, gibt es pro Seite genau einen Verweis. Im Leitprogramm steht der Verweis in der
  Zeile «Mehr dazu» am Kapitelende (Bauskript `scripts/lp/<name>/seite.py`, danach neu bauen).
- Ein Verweis auf eine bestimmte Aufgabenart öffnet sie direkt: Der Anker heisst
  `#aufgabe-<art>` und ist die `id` des Reiters, das Werkzeug liest ihn beim Laden und bei
  `hashchange` (Vorbild `werkzeuge/schaltungen-zusammenfassen.html`, `szAusAdresse`). Keine
  Query-Parameter (`?aufgabe=…`): `check_sim_wz` liest den Dateinamen bis `"` oder `#` und hielte
  `datei.html?aufgabe=x` für eine fehlende Datei.
  Ein Werkzeug mit Auswahl (Bewegung, Stufe) darf zusätzlich `#aufgabe-<art>-<auswahl>` lesen (Vorbild
  `werkzeuge/fall-und-wurf.html`, `#aufgabe-stellen-schief`).
- **Einheitentrainer immer mit der Auswahl verlinken, die an der Stelle gebraucht wird** (Auftraggeber, 26.12.2026):
  `#aufgabe-druck`, `#aufgabe-kraft-masse`, `#aufgabe-laenge:nm.um.mm.m`. Schreibweise: `werkzeuge/CLAUDE.md`. Ohne Auswahl
  nur dort, wo es um das Umrechnen im Allgemeinen geht (Themenseite 0.2, Leitprogramme Rechnen und Vorwissen).
- **Fokus nach dem Anker lösen** (Auftraggeber, 11.10.2026): Chrome setzt den Fokus auf den angesprungenen
  Reiterknopf und zeigt den Fokusrahmen. Nach dem Laden und bei `hashchange` den Fokus wieder lösen (`blur`), ausser
  die Bedienung lief schon über die Tastatur; mit Tab erscheint der Rahmen wie gewohnt.

## 6 · Prüfen

- Pre-Flight mit der neuen Seite und den geänderten Themenseiten:
  `python3 .claude/skills/preflight/preflight.py werkzeuge/<name>.html themen/<seite>.html`.
  `check_sim_wz` meldet als **[FEHLER]**: Kachel fehlt in der Übersicht, Rücklink-Anker zeigt
  ins Leere, Themenseite verlinkt eine Datei, die es nicht gibt; als `[WARN]`: keine
  Themenseite verlinkt darauf. `verify_js_runtime.js` und der Selbsttest prüfen die Seite mit.
- `node .claude/tools/render-check.mjs werkzeuge/<name>.html` — 1280 und 360 px; Eingabefelder
  und Rückmeldungen auf dem Handy ansehen.
- Jede Referenzlösung, jeder Faktor mit `python3` nachgerechnet.

## 7 · Verschieben und Umbenennen

Eine veröffentlichte Adresse steht in Lesezeichen, Unterlagen und Suchmaschinen. Wer eine
Seite verschiebt oder umbenennt:

1. `git mv`, Pfade in der Seite anpassen (`../` je nach Tiefe), Einträge in `build-seo.py`,
   Übersicht, Selbsttest-Skript und allen Verweisen umstellen (`grep -rn alter-name`), auch in
   den Leitprogramm-Generatoren unter `scripts/lp/` — sonst kommt der alte Link beim nächsten
   Bau zurück.
2. **Alte Adresse in `404.html` eintragen**, Tabelle `WEITERLEITUNGEN`
   (`'/alter/pfad.html': '/neuer/pfad.html'`). GitHub Pages liefert `404.html` für jede
   fehlende Adresse aus, das Skript leitet weiter und behält den Anker. **Keine Hilfsseite an
   der alten Stelle** — sie läge in jedem `themen/*.html`-Glob der Prüfskripte.
3. **Den `localStorage`-Key nicht umbenennen** — sonst ist der Lernstand der Lernenden weg.
   Der Einheitentrainer heisst darum weiter `tals-physik-p0-4-lernstand-v1`.

Vorbild: der Umzug vom 10.10.2026 (`themen/p0-4-einheitentrainer.html` →
`werkzeuge/einheitentrainer.html`; die Nummer 0.4 bleibt frei).

## 8 · Checkliste

- [ ] Eigene Seite gerechtfertigt (§1)? Eigene Daten → Werkzeug, sonst vielleicht Simulation
      oder Animation.
- [ ] `werkzeuge/<name>.html`, kebab-case, ohne Nummer.
- [ ] Skelett, Einbindungen `../`, `buildNav({ id:'werkzeuge' })`.
- [ ] Kopf «WZ · Werkzeuge», Rücklink mit Anker am Ende von `pt-untertitel`.
- [ ] Daten in einer Struktur; Werte in Python nachgerechnet.
- [ ] `localStorage` nur mit eigenem Key, Rücksetzknopf und Satz in `rechtliches.html`.
- [ ] Selbsttest-Funktion und `scripts/verify_<name>.js`, im Pre-Flight.
- [ ] Kachel mit Vorschaubild in `werkzeuge.html`, Pille je verweisende Themenseite.
- [ ] `build-seo.py` eingetragen und gelaufen (zweimal), `build-suchindex.py` gelaufen.
- [ ] Lerngebiete 4 bis 6: in der Kompetenzmatrix unter `automatisieren` eingetragen, `build-kompetenzen.py` gelaufen.
- [ ] Baustein «🛠 Werkzeug: …» im Abschnitt der Themenseite.
- [ ] Pre-Flight `ALLE CHECKS BESTANDEN`, ohne `[WARN]` aus `check_sim_wz`.
- [ ] Render-Check 1280/360 px, Bilder angesehen.

## 9 · Extern gebaute Datei übernehmen

Den ganzen Ablauf (einordnen, Entscheide fragen, umbauen, prüfen, einhängen) führt der Skill **`/einbau`**
(`.claude/skills/einbau/SKILL.md`, in Physik und Mathe dieselbe Datei) Schritt für Schritt durch.

**Gilt seit 30.11.2026, auch für Simulationen** (`HOWTO-simulationen.md` §9 verweist hierher; aus
Mathe übernommen, dort seit 23.11.2026). Eine Seite, die ausserhalb des Repos gebaut wurde (Chat,
eigene Vorlage), wird so **wenig wie möglich** umgebaut. Sie behält ihr eigenes Aussehen, **muss
aber den Regeln der Site weitgehend folgen**. Vorbild: `simulationen/virtuelles-elektrolabor.html`
(Absatz in `simulationen/CLAUDE.md`). Eine Fassung des Auftraggebers bleibt im Wortlaut; angepasst
wird nur, was Hausregeln verlangen.

**Was nicht gilt — das Aussehen:**

- kein `../style.css`, kein Trainer-Rahmen (`trainer-rahmen.css`/`trainer-rahmen.js`), keine Klassen aus
  `style.css`, keine Regel «Ein Trainer, ein Bildschirm» (§3). Das eigene `<style>` der Datei
  bleibt, wie es ist.
- kein `nav.js` und kein Kopf `.page-titel`/`.pt-bereich`, denn beides braucht `style.css`.
- Im Pre-Flight ist dafür nichts einzutragen: Skelett, Bibliotheks-Einbindung und Ressourcen
  prüft er nur auf `themen/`. Alle anderen Prüfungen laufen auch hier (Tag-Bilanz, IDs, ß,
  Dezimalkomma, HTML im LaTeX, fremde Hosts). (Mathe braucht dafür die Liste `EIGENES_SKELETT`.)

**Neues Fenster statt Navigation.** Eine Seite ohne `nav.js` hat keinen Weg zurück zur Site. Sie
öffnet sich darum **in einem neuen Fenster**, und die Themenseite bleibt dahinter offen. Das gilt
für jeden Link auf die Seite, nämlich den Baustein auf der Themenseite und die Kachel in der
Übersicht:

```html
<a href="../werkzeuge/<name>.html" target="_blank" rel="noopener">Zum Werkzeug (neues Fenster) →</a>
<a href="werkzeuge/<name>.html" class="karte" target="_blank" rel="noopener"
   aria-label="Werkzeug <Titel> (öffnet in neuem Fenster)"></a>
```

Übernimmt die Datei dagegen `style.css` und `nav.js` (wie `simulationen/bungee-sprung.html` und
`simulationen/schiefe-ebene.html`, eigene Stile per `:where(.wrap)` gegen `style.css` geschützt),
ist sie eine gewöhnliche Seite nach §3 und öffnet sich im selben Fenster.

**Was gilt — alles andere:**

1. **Zuerst ganz lesen.** Die Datei ist fremder Code. Mit `grep -n 'http'` jede Adresse
   suchen: Schriften, CDN, Bilder, `fetch`, Analytics, `iframe`. Nichts davon darf bleiben.
2. **Kein fremder Host** (der Pre-Flight meldet ihn als `[FEHLER]`):
   - Google Fonts durch `<link rel="stylesheet" href="../schriften.css">` ersetzen.
     Vorhanden sind Source Sans 3, Source Serif 4 und JetBrains Mono. Eine andere Familie
     wird durch die nächstliegende ersetzt (im Elektrolabor Saira Condensed und IBM Plex Sans
     durch Source Sans 3, IBM Plex Mono durch JetBrains Mono).
   - MathJax-CDN durch `../vendor/mathjax/tex-svg.js` ersetzen.
   - Eine fremde Bibliothek nur lokal unter `vendor/` einbinden, mit Lizenz.
3. **Gerüst:** `<!DOCTYPE html>`, `<html lang="de-CH">`, `charset`, `viewport`. SEO- und
   FUSS-Marken wörtlich aus dem Vorbild kopieren (§3). Weil `style.css` fehlt, kommen die zwei
   Zeilen `.site-footer` aus dem Vorbild ins eigene `<style>`. Ohne `nav.js` braucht die Seite den Home-Knopf oben
   links: `../heim.css` einbinden und `a.heim` vor den Titel setzen (Vorbild `simulationen/virtuelles-elektrolabor.html`, STYLEGUIDE §6.1b).
4. **Sprache und Notation** wie überall (CLAUDE.md, STYLEGUIDE §2):
   - Schweizer Hochdeutsch, kein ß.
   - Dezimalpunkt auch in Live-Anzeigen und Messwerten. Also kein
     `toLocaleString('de')`/`'de-DE'` und keine Ausgabe mit `','`.
   - MathJax-Konfiguration nur mit `\(…\)` und `\[…\]`. Ein `$…$` in der Konfiguration oder im
     Text wird umgestellt.
   - Formelzeichen, Einheiten und Begriffe wie auf den Themenseiten (SI, Liter klein,
     «Reihenschaltung»). Abweichungen nur auf ausdrücklichen Wunsch des Auftraggebers, und
     dann mit Angabe in `werkzeuge/CLAUDE.md` bzw. `simulationen/CLAUDE.md`.
5. **Didaktische Farben behalten ihre Bedeutung** (STYLEGUIDE): grün für richtig und Lösung,
   rot für Fehler; Vektorfarben wie auf der Themenseite, wenn die Datei Kräfte zeichnet. Die
   Farbtöne der Datei bleiben. Nur eine *umgedeutete* Farbe wird getauscht.
6. **Rücklink** auf den Abschnitt der Themenseite (mit Anker) als ein Satz im Kopf der Datei,
   im Aussehen der Datei. `check_sim_wz` prüft den Anker.
7. **Selbsttest** `scripts/verify_<name>.js` mit Gegenrechnung in `python3`, wie in §3/§6.
   Muster: `scripts/verify_elektrolabor.js` (lädt die ganze Seite in jsdom, eigene Uhr für
   `tick()`, `Math.random` fest). Bei fremder Logik ist der Selbsttest besonders wichtig, denn
   niemand hier hat die Rechnung geschrieben. In `preflight.py` in die Liste der Selbsttests.
8. **Gespeicherter Stand** nach §3: eigener Schlüssel `tals-physik-<name>-v1`, `try/catch`,
   Knopf zum Zurücksetzen, Absatz in `rechtliches.html`, Schlüssel in der Wurzel-`CLAUDE.md`.
   Bringt die Datei einen eigenen Schlüssel mit, wird er umbenannt, solange sie noch nicht
   veröffentlicht ist (das Elektrolabor behielt `velab-messuebung-v1`).
9. **Bei 360 px kein seitliches Scrollen.** Fehlt das in der Datei, kommt eine CSS-Zeile ins
   eigene `<style>`. Mehr wird am Aussehen nicht geändert.
10. **Eintragen und verlinken** nach §4 und §5 (Übersicht, `build-seo.py`, `build-suchindex.py`,
    Baustein, Absatz in `werkzeuge/CLAUDE.md`), nur mit `target="_blank"` wie oben. Im Absatz
    steht ausdrücklich «bewusste Ausnahme vom Trainer-Rahmen» und was angepasst wurde.
11. **Prüfen** nach §6: Pre-Flight, Selbsttest, Render-Check 1280/360 mit Bildern ansehen.

**Commit:** Die Nachricht zählt auf, was angepasst wurde, und sagt, dass sonst nichts geändert
wurde. Am einfachsten ist das mit einem `diff` gegen die Originaldatei, die dafür im
Scratchpad liegt und nicht im Repo.

### Checkliste extern

- [ ] Datei ganz gelesen, jede `http`-Adresse entfernt oder lokal ersetzt
- [ ] `../schriften.css`, `../vendor/mathjax/tex-svg.js`, Schriftfamilien aus `schriften.css`
- [ ] `lang="de-CH"`, SEO- und FUSS-Marken wörtlich, `.site-footer` im eigenen `<style>`, ohne `nav.js` der Home-Knopf (`../heim.css`)
- [ ] kein ß, Dezimalpunkt (auch im JS), `\(…\)`, Notation der Themenseiten oder Abweichung vermerkt
- [ ] Farbbedeutungen wie auf der Site, Rücklink mit Anker
- [ ] `scripts/verify_<name>.js` mit `python3`-Gegenrechnung, im Pre-Flight eingetragen
- [ ] alle Links auf die Seite mit `target="_blank" rel="noopener"` und «(neues Fenster)»
- [ ] §4/§5 erledigt, Absatz in `CLAUDE.md` des Ordners, Pre-Flight und Render-Check bestanden
