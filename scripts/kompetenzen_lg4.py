"""Kompetenzmatrix, Lerngebiet 4 Mechanik. Aufbau und Regeln: scripts/kompetenzen_daten.py."""
CL, WZ, SI = 'clips.html#clip-', 'werkzeuge/', 'simulationen/'
ET = WZ + 'einheitentrainer.html#aufgabe-'          # Vorauswahl: Gruppe[:Einheit.Einheit][-Gruppe …]
T1, L1, P1 = 'themen/p4-1-kinematik.html', 'leitprogramme/leitprogramm-kinematik.html', 'praesentationen/kinematik.html'
T2, L2, P2 = 'themen/p4-2-dynamik.html', 'leitprogramme/leitprogramm-dynamik.html', 'praesentationen/dynamik.html'
T3, L3, P3 = 'themen/p4-3-energie.html', 'leitprogramme/leitprogramm-energie.html', 'praesentationen/energie.html'
T4, L4, P4 = 'themen/p4-4-statik.html', 'leitprogramme/leitprogramm-statik.html', 'praesentationen/statik.html'
T5, L5, P5 = 'themen/p4-5-hydrostatik.html', 'leitprogramme/leitprogramm-hydrostatik.html', 'praesentationen/fluidstatik.html'
PK = 'praesentationen/kreisbewegung.html'

TEIL = [
 dict(nr='4.1', titel='Kinematik des Schwerpunkts', seite=T1, kompetenzen=[

  # ── 4.1-1 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Momentangeschwindigkeit', P1 + '#3'), ('Beschleunigung im Alltag', P1 + '#9')],
    leitprogramm=[('Kapitel 1', L1 + '#k1'), ('Kapitel 2', L1 + '#k2')],
    clips=[('Schwerpunkt und Bahnkurve', CL + 'p4-1-schwerpunkt-bahnkurve'),
           ('Mittlere und momentane Geschwindigkeit', CL + 'p4-1-geschwindigkeit'),
           ('Beschleunigung', CL + 'p4-1-beschleunigung')],
    themenseite=[('Grundbegriffe', T1 + '#definition')]),
   lernpfad=[('Lernpfad 4.1 Kinematik des Schwerpunkts', 'lernpfade/kinematik.html#k-4-1-1')],
   uebergang=[('Aufgaben 1a, 1b und 1d im Leitprogramm', L1 + '#k1')],
   automatisieren=[('Bewegungsdiagramme: zuordnen', WZ + 'bewegungsdiagramme.html#aufgabe-zuordnen'),
                   ('Einheitentrainer: km/h und m/s', ET + 'tempo')],
   verknuepfen=[('Luftkissenbahn (3D)', SI + 'mechanik-3d.html#bahn')],
   stufen=[
    (r'Ich kann Schwerpunkt, Bahnkurve, Geschwindigkeit und Beschleunigung in eigenen Worten erklären.',
     r'Eine Gondel fährt am Riesenrad mit konstantem Tempo im Kreis. Erkläre an ihr, was die vier Begriffe «Schwerpunkt», «Bahnkurve», «Geschwindigkeit» und «Beschleunigung» bedeuten.',
     r'<ul><li><strong>Schwerpunkt:</strong> der Punkt, in dem man sich die ganze Masse der Gondel vereinigt denken kann.</li><li><strong>Bahnkurve:</strong> die Linie, die der Schwerpunkt durchläuft, hier ein Kreis.</li><li><strong>Geschwindigkeit:</strong> die Ortsänderung pro Zeit. Sie ist ein Vektor und zeigt in Bewegungsrichtung, also entlang der Tangente.</li><li><strong>Beschleunigung:</strong> die Änderung der Geschwindigkeit pro Zeit. Das Tempo bleibt gleich, aber die Richtung ändert sich ständig. Darum ist die Gondel beschleunigt.</li></ul>'),
    (r'Ich kann eine mittlere Geschwindigkeit und eine Beschleunigung berechnen.',
     r'Ein Zug beschleunigt in \(40\;\text{s}\) gleichmässig aus dem Stand auf \(108\;\text{km/h}\). Für die ganze Fahrt über \(60\;\text{km}\) braucht er \(35\;\text{min}\). Wie gross sind die Beschleunigung beim Anfahren und die mittlere Geschwindigkeit der Fahrt?',
     r'<p><strong>Ansatz:</strong> Beschleunigung ist Geschwindigkeitsänderung pro Zeit. Zuerst umrechnen: \(108\;\text{km/h} = \dfrac{108}{3.6}\;\text{m/s} = 30\;\text{m/s}\).</p>\[ a = \frac{\Delta v}{\Delta t} \]\[ a = \frac{30\;\text{m/s}}{40\;\text{s}} = 0.75\;\text{m/s}^2 \]<p>Die mittlere Geschwindigkeit ist der ganze Weg durch die ganze Zeit, mit \(35\;\text{min} = \tfrac{35}{60}\;\text{h}\):</p>\[ \bar{v} = \frac{\Delta s}{\Delta t} \]\[ \bar{v} = \frac{60\;\text{km}}{\tfrac{35}{60}\;\text{h}} = 103\;\text{km/h} \]'),
    (r'Ich kann begründen, warum man Geschwindigkeiten nicht einfach mitteln darf.',
     r'Du fährst mit dem Velo zur Arbeit mit \(20\;\text{km/h}\) und auf demselben Weg zurück mit \(30\;\text{km/h}\). Warum ist die mittlere Geschwindigkeit nicht \(25\;\text{km/h}\)? Wie gross ist sie?',
     r'<p>Für den Hinweg brauchst du länger als für den Rückweg. Das kleinere Tempo gilt also während mehr Zeit und zählt stärker.</p><p><strong>Ansatz:</strong> ganzer Weg durch ganze Zeit, mit der Streckenlänge \(s\).</p>\[ \bar{v} = \frac{2 \cdot s}{\dfrac{s}{v_1} + \dfrac{s}{v_2}} \]<p>Die Strecke \(s\) kürzt sich weg:</p>\[ \bar{v} = \frac{2}{\dfrac{1}{20\;\text{km/h}} + \dfrac{1}{30\;\text{km/h}}} \]\[ \bar{v} = 24\;\text{km/h} \]'),
   ]),

  # ── 4.1-2 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Boot im Fluss', P1 + '#5')],
    leitprogramm=[('Kapitel 3', L1 + '#k3')],
    clips=[('Relativbewegung', CL + 'p4-1-relativbewegung'),
           ('Schwimmer im Fluss', CL + 'p4-1-anim-fluss')],
    themenseite=[('Relativbewegung', T1 + '#relativbewegung')]),
   lernpfad=[('Lernpfad 4.1 Kinematik des Schwerpunkts', 'lernpfade/kinematik.html#k-4-1-2')],
   uebergang=[('Aufgaben 3a bis 3d im Leitprogramm', L1 + '#k3')],
   automatisieren=[('Geschwindigkeitsvektoren: addieren', WZ + 'geschwindigkeitsvektoren.html#aufgabe-addieren'),
                   ('Geschwindigkeitsvektoren: Beobachter wechseln', WZ + 'geschwindigkeitsvektoren.html#aufgabe-beobachter')],
   verknuepfen=[('Simulation zum Boot im Leitprogramm', L1 + '#k3'),
                ('Wurf (3D): zwei Bewegungen überlagert', SI + 'mechanik-3d.html#wurf')],
   stufen=[
    (r'Ich kann erklären, warum eine Geschwindigkeit vom Beobachter abhängt.',
     r'Ein Zug fährt mit \(30\;\text{m/s}\). Du gehst darin mit \(1.5\;\text{m/s}\) nach hinten. Wie bewegst du dich für eine Person, die im Zug sitzt, und wie für eine Person am Bahndamm?',
     r'<p>Für die Person im Zug bewegst du dich mit \(1.5\;\text{m/s}\) nach hinten. Das ist deine Geschwindigkeit relativ zum Zug.</p><p>Für die Person am Bahndamm addieren sich die Vektoren von Zug und Gehen. Sie zeigen gegeneinander, also bewegst du dich mit \(30\;\text{m/s} - 1.5\;\text{m/s} = 28.5\;\text{m/s}\) in Fahrtrichtung.</p>'),
    (r'Ich kann Geschwindigkeiten als Vektoren addieren und Betrag und Richtung angeben.',
     r'Eine Drohne fliegt gegenüber der Luft mit \(12\;\text{m/s}\) nach Norden. Der Wind weht mit \(5.0\;\text{m/s}\) nach Osten. Wie schnell und in welche Richtung bewegt sie sich über dem Boden?',
     r'<p><strong>Ansatz:</strong> Die Geschwindigkeit über Grund ist die Vektorsumme, mit \(x\) nach Osten und \(y\) nach Norden.</p>\[ \vec{v} = \vec{v}_{\text{Drohne}} + \vec{v}_{\text{Wind}} \]\[ \vec{v} = \begin{pmatrix} 5.0 \\ 12 \end{pmatrix}\;\text{m/s} \]<p>Betrag nach Pythagoras:</p>\[ v = \sqrt{v_x^2 + v_y^2} \]\[ v = \sqrt{5.0^2 + 12^2}\;\text{m/s} = 13\;\text{m/s} \]<p>Abweichung von der Nordrichtung:</p>\[ \tan\beta = \frac{5.0}{12} \quad\text{also}\quad \beta = 22.6° \]<p>Die Drohne fliegt mit \(13\;\text{m/s}\) nach Norden, um \(22.6°\) nach Osten abgetrieben.</p>'),
    (r'Ich kann eine Richtung so wählen, dass die Summe der Geschwindigkeiten passt.',
     r'Ein Fluss ist \(80\;\text{m}\) breit und strömt mit \(2.4\;\text{m/s}\). Ein Boot fährt gegenüber dem Wasser mit \(4.0\;\text{m/s}\) und soll genau gegenüber ankommen. Wie muss es steuern, und wie lange braucht es? Wäre es schneller drüben, wenn es quer zum Fluss steuert?',
     r'<p><strong>Ansatz:</strong> Der Anteil des Boots gegen die Strömung muss die Strömung gerade aufheben.</p>\[ v_{\text{Boot}} \cdot \sin\beta = v_{\text{Strömung}} \]\[ \sin\beta = \frac{2.4\;\text{m/s}}{4.0\;\text{m/s}} = 0.60 \]\[ \beta = 36.9° \]<p>Das Boot steuert \(36.9°\) flussaufwärts. Quer zum Fluss bleibt:</p>\[ v_{\text{quer}} = \sqrt{4.0^2 - 2.4^2}\;\text{m/s} = 3.2\;\text{m/s} \]\[ t = \frac{80\;\text{m}}{3.2\;\text{m/s}} = 25\;\text{s} \]<p>Quer gesteuert wäre das Boot schon nach \(\dfrac{80\;\text{m}}{4.0\;\text{m/s}} = 20\;\text{s}\) drüben, aber \(2.4\;\text{m/s} \cdot 20\;\text{s} = 48\;\text{m}\) weiter flussabwärts.</p>'),
   ]),

  # ── 4.1-3 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Ort-Zeit-Gesetz', P1 + '#10'), ('Anhalteweg', P1 + '#13'), ('Horizontaler Wurf', P1 + '#21')],
    leitprogramm=[('Kapitel 2', L1 + '#k2'), ('Kapitel 4', L1 + '#k4')],
    clips=[('Die drei Bewegungsgleichungen', CL + 'p4-1-bewegungsgleichungen'),
           ('Freier Fall', CL + 'p4-1-freier-fall'),
           ('Der schiefe Wurf', CL + 'p4-1-wurfparabel')],
    themenseite=[('Gleichförmig', T1 + '#darstellungen'), ('Beschleunigt', T1 + '#theorie'),
                 ('Freier Fall', T1 + '#freier-fall'), ('Wurf', T1 + '#wurfparabel')]),
   lernpfad=[('Lernpfad 4.1 Kinematik des Schwerpunkts', 'lernpfade/kinematik.html#k-4-1-3')],
   uebergang=[('Aufgaben 2a bis 2d', L1 + '#k2'), ('Aufgaben 4a bis 4e im Leitprogramm', L1 + '#k4')],
   automatisieren=[('Bewegungsdiagramme: ablesen', WZ + 'bewegungsdiagramme.html#aufgabe-ablesen'),
                   ('Fall und Wurf', WZ + 'fall-und-wurf.html#aufgabe-ablesen'),
                   ('Formeln umstellen', WZ + 'formeln-umstellen.html#aufgabe-einsetzen')],
   verknuepfen=[('Anhalteweg', SI + 'anhalteweg.html'), ('Wurf (3D)', SI + 'mechanik-3d.html#wurf')],
   stufen=[
    (r'Ich kann die vier Bewegungsarten erkennen und sagen, was bei jeder konstant bleibt.',
     r'Welche Bewegungsart liegt vor, und welche Grösse bleibt konstant? Eine Person steht auf der Rolltreppe, ein Auto bremst gleichmässig, ein Apfel fällt vom Baum, ein Stein wird waagrecht geworfen (Luftwiderstand vernachlässigt).',
     r'<ul><li><strong>Rolltreppe:</strong> gleichförmig, die Geschwindigkeit ist konstant.</li><li><strong>Auto:</strong> gleichmässig beschleunigt, die Beschleunigung ist konstant (und gegen die Bewegung gerichtet).</li><li><strong>Apfel:</strong> freier Fall, die Beschleunigung ist \(g = 9.81\;\text{m/s}^2\).</li><li><strong>Stein:</strong> Wurf auf einer Parabel. Waagrecht ist die Geschwindigkeit konstant, senkrecht die Beschleunigung \(g\).</li></ul>'),
    (r'Ich kann Aufgaben zum Bremsen, zum freien Fall und zum Wurf berechnen.',
     r'a) Ein Auto bremst von \(72\;\text{km/h}\) gleichmässig mit \(5.0\;\text{m/s}^2\) bis zum Stillstand. Wie lang ist der Bremsweg? b) Von einer \(20\;\text{m}\) hohen Brücke wird ein Stein waagrecht mit \(8.0\;\text{m/s}\) geworfen. Nach welcher Zeit und wie weit von der Brücke entfernt trifft er auf (ohne Luftwiderstand)?',
     r'<p><strong>a) Ansatz:</strong> Die Zeit ist nicht gefragt, darum das Geschwindigkeit-Weg-Gesetz. Umgerechnet sind \(72\;\text{km/h} = 20\;\text{m/s}\).</p>\[ v_0^2 = 2 \cdot a \cdot s \]\[ s = \frac{v_0^2}{2 \cdot a} \]\[ s = \frac{(20\;\text{m/s})^2}{2 \cdot 5.0\;\text{m/s}^2} = 40\;\text{m} \]<p><strong>b) Ansatz:</strong> Senkrecht ist es ein freier Fall.</p>\[ h = \tfrac{1}{2} \cdot g \cdot t^2 \]\[ t = \sqrt{\frac{2 \cdot h}{g}} \]\[ t = \sqrt{\frac{2 \cdot 20\;\text{m}}{9.81\;\text{m/s}^2}} = 2.0\;\text{s} \]<p>Waagrecht fliegt der Stein in dieser Zeit gleichförmig:</p>\[ x = v_0 \cdot t \]\[ x = 8.0\;\text{m/s} \cdot 2.02\;\text{s} = 16\;\text{m} \]'),
    (r'Ich kann Bewegungen zusammensetzen und das Ergebnis deuten.',
     r'Zwei Autos fahren nebeneinander, eines mit \(30\;\text{km/h}\), eines mit \(50\;\text{km/h}\). Ein Kind rennt auf die Strasse. Beide Fahrer reagieren nach \(1.0\;\text{s}\) und bremsen mit \(7.0\;\text{m/s}^2\). Wie schnell ist das zweite Auto dort, wo das erste zum Stillstand kommt?',
     r'<p><strong>Ansatz:</strong> Anhalteweg = Reaktionsweg + Bremsweg.</p>\[ s = v_0 \cdot t_{\text{R}} + \frac{v_0^2}{2 \cdot a} \]<p>Für das erste Auto mit \(30\;\text{km/h} = 8.33\;\text{m/s}\):</p>\[ s = 8.33\;\text{m} + \frac{(8.33\;\text{m/s})^2}{2 \cdot 7.0\;\text{m/s}^2} \]\[ s = 8.33\;\text{m} + 4.96\;\text{m} = 13.3\;\text{m} \]<p>Das zweite Auto fährt mit \(50\;\text{km/h} = 13.89\;\text{m/s}\). Allein in der Reaktionszeit legt es \(13.9\;\text{m}\) zurück. Dort, wo das erste Auto schon steht, hat das zweite noch gar nicht zu bremsen begonnen: Es ist immer noch \(50\;\text{km/h}\) schnell.</p>'),
   ]),

  # ── 4.1-4 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Winkelgeschwindigkeit', PK + '#4'), ('Zentripetalbeschleunigung', PK + '#9')],
    leitprogramm=[('Kapitel 5', L1 + '#k5')],
    clips=[('Gleichförmige Kreisbewegung', CL + 'p4-1-kreisbewegung'),
           ('Kreisbahn', CL + 'p4-1-anim-kreis')],
    themenseite=[('Kreisbewegung', T1 + '#kreisbewegung')]),
   lernpfad=[('Lernpfad 4.1 Kinematik des Schwerpunkts', 'lernpfade/kinematik.html#k-4-1-4')],
   uebergang=[('Aufgaben 5a bis 5d im Leitprogramm', L1 + '#k5')],
   automatisieren=[('Geschwindigkeitsvektoren: Kreisbewegung', WZ + 'geschwindigkeitsvektoren.html#aufgabe-kreis'),
                   ('Was passiert, wenn …?', WZ + 'was-passiert-wenn.html#aufgabe-faktor')],
   verknuepfen=[('Kettenkarussell (3D)', SI + 'mechanik-3d.html#karussell')],
   stufen=[
    (r'Ich kann die Grössen der Kreisbewegung unterscheiden und vergleichen.',
     r'Auf einem Karussell sitzt Ana ganz aussen, Ben halb so weit von der Mitte entfernt. Vergleiche ihre Rotationsfrequenz, ihre Winkelgeschwindigkeit, ihre Bahngeschwindigkeit und ihre Zentripetalbeschleunigung.',
     r'<p>Beide brauchen für eine Runde gleich lang. Darum sind die Rotationsfrequenz \(f\) und die Winkelgeschwindigkeit \(\omega = 2 \cdot \pi \cdot f\) gleich.</p><p>Ben hat die halbe Bahngeschwindigkeit, denn \(v = \omega \cdot r\). Auch seine Zentripetalbeschleunigung ist halb so gross, denn \(a_z = \omega^2 \cdot r\). Sie zeigt bei beiden zur Mitte.</p>'),
    (r'Ich kann Rotationsfrequenz, Winkelgeschwindigkeit, Bahngeschwindigkeit und Zentripetalbeschleunigung berechnen.',
     r'Die Trommel einer Waschmaschine (Radius \(25\;\text{cm}\)) schleudert mit \(1200\) Umdrehungen pro Minute. Berechne \(f\), \(\omega\), \(v\) und \(a_z\) am Rand der Trommel. Das Wievielfache von \(g\) ist \(a_z\)?',
     r'<p><strong>Ansatz:</strong> Aus den Umdrehungen pro Sekunde folgt alles andere.</p>\[ f = \frac{1200}{60\;\text{s}} = 20\;\text{Hz} \]\[ \omega = 2 \cdot \pi \cdot f = 126\;\tfrac{1}{\text{s}} \]\[ v = \omega \cdot r \]\[ v = 125.7\;\tfrac{1}{\text{s}} \cdot 0.25\;\text{m} = 31\;\text{m/s} \]\[ a_z = \omega^2 \cdot r \]\[ a_z = \left(125.7\;\tfrac{1}{\text{s}}\right)^2 \cdot 0.25\;\text{m} = 3.9 \cdot 10^3\;\text{m/s}^2 \]<p>Das ist rund das \(400\)-fache von \(g\).</p>'),
    (r'Ich kann begründen, wie sich Tempo und Radius auf die Zentripetalbeschleunigung auswirken.',
     r'Eine Strasse wird so gebaut, dass die Zentripetalbeschleunigung in der Kurve höchstens \(6.0\;\text{m/s}^2\) beträgt. Wie schnell darf man durch eine Kurve mit \(60\;\text{m}\) Radius fahren? Darf man bei doppeltem Radius doppelt so schnell fahren?',
     r'<p><strong>Ansatz:</strong> Die Formel für die Zentripetalbeschleunigung nach \(v\) auflösen.</p>\[ a_z = \frac{v^2}{r} \]\[ v = \sqrt{a_z \cdot r} \]\[ v = \sqrt{6.0\;\text{m/s}^2 \cdot 60\;\text{m}} \]\[ v = 19.0\;\text{m/s} = 68\;\text{km/h} \]<p>Nein. Der Radius steht unter der Wurzel, bei doppeltem Radius wächst das Tempo nur um den Faktor \(\sqrt{2} \approx 1.41\), auf \(26.8\;\text{m/s}\) oder \(97\;\text{km/h}\). Umgekehrt braucht doppeltes Tempo den vierfachen Radius.</p>'),
   ]),
 ]),

 dict(nr='4.2', titel='Dynamik', seite=T2, kompetenzen=[

  # ── 4.2-1 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Grundgesetz', P2 + '#9'), ('Kraft, Masse, Beschleunigung', P2 + '#10')],
    leitprogramm=[('Kapitel 1', L2 + '#k1')],
    clips=[('Das Grundgesetz der Mechanik', CL + 'p4-2-grundgesetz'),
           ('Doppelte Masse, doppelte Kraft', CL + 'p4-2-anim-wagen')],
    themenseite=[('Das Grundgesetz', T2 + '#grundgesetz'), ('Trägheit', T2 + '#traegheit')]),
   lernpfad=[('Lernpfad 4.2 Dynamik', 'lernpfade/dynamik.html#k-4-2-1')],
   uebergang=[('Aufgaben 1a bis 1d im Leitprogramm', L2 + '#k1')],
   automatisieren=[('Was passiert, wenn …?', WZ + 'was-passiert-wenn.html#aufgabe-faktor'),
                   ('Einheitentrainer: Kraft und Masse', ET + 'kraft-masse')],
   verknuepfen=[('Luftkissenbahn (3D)', SI + 'mechanik-3d.html#bahn')],
   verbindet=[('4.4-3', 'Haftreibung')],
   stufen=[
    (r'Ich kann beschreiben, wie Kraft, Masse und Beschleunigung zusammenhängen.',
     r'Ein leerer und ein voller Einkaufswagen werden gleich stark geschoben (Reibung vernachlässigt). Welcher wird stärker beschleunigt? Was ändert sich bei doppelter Kraft? Was geschieht, wenn die Kraft aufhört?',
     r'<p>Es gilt \(a = \dfrac{F}{m}\). Der leere Wagen hat die kleinere Masse und wird stärker beschleunigt. Doppelte Kraft gibt bei beiden die doppelte Beschleunigung.</p><p>Hört die Kraft auf, wird der Wagen nicht mehr schneller. Er bleibt aber nicht stehen, sondern rollt mit konstanter Geschwindigkeit weiter: Kraft braucht es für die Änderung, nicht für die Bewegung.</p>'),
    (r'Ich kann aus einer Bewegung die Gesamtkraft berechnen.',
     r'Ein Auto (\(1400\;\text{kg}\)) beschleunigt in \(8.0\;\text{s}\) gleichmässig aus dem Stand auf \(100\;\text{km/h}\). Wie gross ist die Gesamtkraft auf das Auto?',
     r'<p><strong>Ansatz:</strong> Die Gesamtkraft folgt aus dem Grundgesetz, die Beschleunigung aus der Geschwindigkeitsänderung.</p>\[ F_{\text{ges}} = m \cdot a = m \cdot \frac{\Delta v}{\Delta t} \]<p>Mit \(100\;\text{km/h} = 27.8\;\text{m/s}\):</p>\[ a = \frac{27.8\;\text{m/s}}{8.0\;\text{s}} = 3.47\;\text{m/s}^2 \]\[ F_{\text{ges}} = 1400\;\text{kg} \cdot 3.47\;\text{m/s}^2 \]\[ F_{\text{ges}} = 4.9\;\text{kN} \]<p>Der Motor muss mehr leisten: Seine Antriebskraft muss auch noch Luft- und Rollwiderstand überwinden.</p>'),
    (r'Ich kann mit dem Zusammenhang Fahrzeuge vergleichen und das Ergebnis begründen.',
     r'Ein leerer Lastwagen (\(12\;\text{t}\)) kommt mit voller Antriebskraft in \(10\;\text{s}\) auf \(50\;\text{km/h}\). Wie lange braucht er mit Ladung (\(30\;\text{t}\)), wenn Fahrwiderstände vernachlässigt werden? Warum ist sein Bremsweg trotzdem etwa gleich lang wie leer, sofern die Bremsen stark genug sind?',
     r'<p><strong>Ansatz:</strong> Kraft und Geschwindigkeitsänderung sind gleich, also ist die Zeit proportional zur Masse.</p>\[ F = m \cdot \frac{\Delta v}{\Delta t} \quad\text{also}\quad \Delta t = \frac{m \cdot \Delta v}{F} \]\[ \Delta t = 10\;\text{s} \cdot \frac{30\;\text{t}}{12\;\text{t}} = 25\;\text{s} \]<p>Beim Bremsen ist die grösste Kraft die Haftreibung der Reifen, \(F_{\text{R}} = \mu_{\text{H}} \cdot m \cdot g\). Sie wächst mit der Masse. In \(a = \dfrac{F_{\text{R}}}{m} = \mu_{\text{H}} \cdot g\) kürzt sich die Masse weg.</p>'),
   ]),

  # ── 4.2-2 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Aufgabe: Tram fährt an', P2 + '#12'), ('Gekoppelte Körper', P2 + '#14'), ('Zentripetalkraft in der Kurve', P2 + '#19')],
    leitprogramm=[('Kapitel 2', L2 + '#k2'), ('Kapitel 3', L2 + '#k3'), ('Kapitel 4', L2 + '#k4'), ('Kapitel 5', L2 + '#k5')],
    clips=[('Antrieb gegen Widerstand', CL + 'p4-2-lp-gesamtkraft'),
           ('Was die Waage im Aufzug zeigt', CL + 'p4-2-lp-aufzug'),
           ('Zentripetalkraft in der Kurve', CL + 'p4-2-anim-kurve')],
    themenseite=[('Das Grundgesetz', T2 + '#grundgesetz'), ('Kreisbewegung', T2 + '#kreisbewegung')]),
   lernpfad=[('Lernpfad 4.2 Dynamik', 'lernpfade/dynamik.html#k-4-2-2')],
   uebergang=[('Aufgaben 2a bis 2d', L2 + '#k2'), ('Aufgaben 5a bis 5d im Leitprogramm', L2 + '#k5')],
   automatisieren=[('Freischneiden', WZ + 'freischneiden.html#aufgabe-freischneiden'),
                   ('Formeln umstellen', WZ + 'formeln-umstellen.html#aufgabe-einsetzen')],
   verknuepfen=[('Schiefe Ebene', SI + 'schiefe-ebene.html'), ('Kettenkarussell (3D)', SI + 'mechanik-3d.html#karussell')],
   verbindet=[('4.4-3', 'Haftreibung')],
   stufen=[
    (r'Ich kann bei einer Bewegung sagen, wohin die Gesamtkraft zeigt und ob sie null ist.',
     r'Du stehst im Lift auf einer Waage. Der Lift fährt nach oben an, fährt gleichmässig weiter und bremst dann ab. Zeigt die Waage jeweils mehr, gleich viel oder weniger als im Stillstand? Begründe mit der Gesamtkraft.',
     r'<ul><li><strong>Anfahren:</strong> Beschleunigung und Gesamtkraft zeigen nach oben. Die Waage muss stärker drücken, als dein Gewicht zieht: Sie zeigt mehr.</li><li><strong>Gleichmässig:</strong> keine Beschleunigung, Gesamtkraft null, gleiche Anzeige wie im Stillstand.</li><li><strong>Bremsen:</strong> Beschleunigung und Gesamtkraft zeigen nach unten: Sie zeigt weniger.</li></ul>'),
    (r'Ich kann das Grundgesetz auf eine geradlinige Bewegung und auf eine Kurvenfahrt anwenden.',
     r'a) Ein Schlitten mit Kind (zusammen \(35\;\text{kg}\)) wird waagrecht mit \(80\;\text{N}\) gezogen, die Reibungskraft beträgt \(24\;\text{N}\). Wie gross ist die Beschleunigung? b) Ein Auto (\(1200\;\text{kg}\)) fährt mit \(36\;\text{km/h}\) durch eine Kurve mit \(40\;\text{m}\) Radius. Wie gross ist die Zentripetalkraft, und welche Kraft übernimmt diese Rolle?',
     r'<p><strong>a) Ansatz:</strong> Die Gesamtkraft beschleunigt den Schlitten.</p>\[ F_{\text{Zug}} - F_{\text{R}} = m \cdot a \]\[ a = \frac{F_{\text{Zug}} - F_{\text{R}}}{m} \]\[ a = \frac{80\;\text{N} - 24\;\text{N}}{35\;\text{kg}} = 1.6\;\text{m/s}^2 \]<p><strong>b) Ansatz:</strong> Auf der Kreisbahn ist \(a = \dfrac{v^2}{r}\), mit \(36\;\text{km/h} = 10\;\text{m/s}\).</p>\[ F_z = \frac{m \cdot v^2}{r} \]\[ F_z = \frac{1200\;\text{kg} \cdot (10\;\text{m/s})^2}{40\;\text{m}} = 3000\;\text{N} \]<p>Diese Rolle übernimmt die Haftreibung zwischen Reifen und Strasse.</p>'),
    (r'Ich kann das Grundgesetz mit einem Kraftgesetz verbinden und eine Grenze berechnen.',
     r'Auf nasser Strasse beträgt die Haftreibungszahl \(\mu_{\text{H}} = 0.40\). Wie schnell kann ein Auto höchstens durch eine ebene Kurve mit \(50\;\text{m}\) Radius fahren? Hilft es, wenn das Auto schwerer ist?',
     r'<p><strong>Ansatz:</strong> Die nötige Zentripetalkraft darf höchstens so gross sein wie die grösste Haftreibung.</p>\[ \frac{m \cdot v^2}{r} = \mu_{\text{H}} \cdot m \cdot g \]<p>Die Masse kürzt sich weg:</p>\[ v = \sqrt{\mu_{\text{H}} \cdot g \cdot r} \]\[ v = \sqrt{0.40 \cdot 9.81\;\text{m/s}^2 \cdot 50\;\text{m}} \]\[ v = 14\;\text{m/s} = 50\;\text{km/h} \]<p>Ein schwereres Auto hat zwar mehr Haftreibung, braucht aber im gleichen Verhältnis mehr Zentripetalkraft. Die Grenze bleibt gleich.</p>'),
   ]),
 ]),

 dict(nr='4.3', titel='Energie', seite=T3, kompetenzen=[

  # ── 4.3-1 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Energie und ihre Formen', P3 + '#5')],
    leitprogramm=[('Kapitel 1', L3 + '#k1')],
    clips=[('Arbeit ist Kraft mal Weg', CL + 'p4-3-lp-arbeit'),
           ('Lage- und Bewegungsenergie', CL + 'p4-3-energieformen')],
    themenseite=[('Grundbegriffe', T3 + '#definition')]),
   lernpfad=[('Lernpfad 4.3 Energie', 'lernpfade/energie.html#k-4-3-1')],
   uebergang=[('Aufgabe 1a im Leitprogramm', L3 + '#k1')],
   automatisieren=[('Energiebilanzen: Balken setzen', WZ + 'energiebilanzen.html#aufgabe-balken'),
                   ('Einheitentrainer: Energie', ET + 'energie')],
   verknuepfen=[('Bungee-Sprung', SI + 'bungee-sprung.html')],
   stufen=[
    (r'Ich kann sagen, was Energie ist, und die wesentlichen Energieformen nennen.',
     r'Was ist Energie? Und welche Energieform steckt vor allem im Wasser eines Stausees, in einem fahrenden Velo, in einem gespannten Bogen, in Benzin und in heissem Tee?',
     r'<p>Energie ist die Fähigkeit, Arbeit zu verrichten. Stausee: Lageenergie. Velo: Bewegungsenergie. Bogen: Spannenergie. Benzin: chemische Energie. Tee: innere Energie (im Alltag oft «Wärme» genannt).</p>'),
    (r'Ich kann einen Vorgang als Kette von Energieumwandlungen beschreiben.',
     r'Ein Pumpspeicherwerk pumpt mit Strom Wasser in den oberen See und lässt es später durch eine Turbine hinunterfliessen. Beschreibe die Energieumwandlungen und begründe, warum das Wasser oben Energie besitzt.',
     r'<p>Elektrische Energie → Lageenergie des Wassers (Pumpe) → Bewegungsenergie (im Fallrohr) → elektrische Energie (Turbine und Generator). Bei jedem Schritt wird ein Teil zu Wärme.</p><p>Das Wasser oben besitzt Energie, weil es beim Hinunterfliessen Arbeit verrichten kann: Es dreht die Turbine.</p>'),
    (r'Ich kann Alltagssprache über Energie physikalisch richtigstellen.',
     r'«Der Föhn verbraucht Energie.» Was stimmt daran physikalisch nicht, und was geht tatsächlich verloren?',
     r'<p>Energie wird nicht verbraucht, sondern umgewandelt: Aus elektrischer Energie werden Wärme und Bewegungsenergie der Luft. Die Summe bleibt gleich.</p><p>Verloren geht die Nutzbarkeit. Die Wärme verteilt sich im Raum, und mit leicht erwärmter Zimmerluft lässt sich kaum noch Arbeit verrichten.</p>'),
   ]),

  # ── 4.3-2 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Goldene Regel', P3 + '#2'), ('Arbeit als Fläche', P3 + '#3')],
    leitprogramm=[('Kapitel 1', L3 + '#k1')],
    clips=[('Warum Tragen keine Arbeit ist', CL + 'p4-3-arbeit'),
           ('Arbeit als Fläche', CL + 'p4-3-anim-arbeit-flaeche')],
    themenseite=[('Arbeit', T3 + '#arbeit')]),
   lernpfad=[('Lernpfad 4.3 Energie', 'lernpfade/energie.html#k-4-3-2')],
   uebergang=[('Aufgaben 1b bis 1d im Leitprogramm', L3 + '#k1')],
   automatisieren=[('Formeln umstellen', WZ + 'formeln-umstellen.html#aufgabe-einsetzen')],
   verknuepfen=[('Flaschenzug (3D)', SI + 'mechanik-3d.html#flaschenzug')],
   stufen=[
    (r'Ich kann erklären, wann eine Kraft Arbeit verrichtet und wann nicht.',
     r'Du hebst eine Tasche hoch, hältst sie still und trägst sie dann waagrecht mit konstantem Tempo. Wann verrichtet deine Haltekraft Arbeit an der Tasche?',
     r'<p>Es gilt \(W = F \cdot s \cdot \cos\alpha\). Hochheben: Kraft und Weg zeigen beide nach oben, \(\alpha = 0°\), also Arbeit. Stillhalten: kein Weg, \(s = 0\), also keine Arbeit. Waagrecht tragen: Die Kraft steht senkrecht zum Weg, \(\cos 90° = 0\), also keine Arbeit.</p>'),
    (r'Ich kann die Arbeit berechnen, auch wenn die Kraft schräg zum Weg steht.',
     r'Du ziehst einen Rollkoffer \(50\;\text{m}\) weit. Die Zugkraft beträgt \(60\;\text{N}\) und zeigt \(35°\) schräg nach oben. Welche Arbeit verrichtet sie?',
     r'<p><strong>Ansatz:</strong> Nur der Anteil der Kraft längs des Weges zählt.</p>\[ W = F \cdot s \cdot \cos\alpha \]\[ W = 60\;\text{N} \cdot 50\;\text{m} \cdot \cos 35° \]\[ W = 2457\;\text{J} \approx 2.5\;\text{kJ} \]'),
    (r'Ich kann begründen, warum eine Rampe Kraft spart, aber keine Arbeit.',
     r'Eine Kiste (\(40\;\text{kg}\)) kommt auf eine \(1.2\;\text{m}\) hohe Ladefläche: einmal senkrecht gehoben, einmal über eine \(3.0\;\text{m}\) lange Rampe geschoben. Vergleiche Kraft und Arbeit, zuerst ohne Reibung, dann mit \(45\;\text{N}\) Reibungskraft auf der Rampe.',
     r'<p><strong>Ansatz:</strong> Ohne Reibung ist die Arbeit auf beiden Wegen gleich der Hubarbeit.</p>\[ W = m \cdot g \cdot h \]\[ W = 40\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 1.2\;\text{m} \]\[ W = 471\;\text{J} \]<p>Senkrecht braucht es \(F = m \cdot g = 392\;\text{N}\), auf der Rampe nur:</p>\[ F = \frac{W}{s} = \frac{471\;\text{J}}{3.0\;\text{m}} = 157\;\text{N} \]<p>Mit Reibung sind es \(157\;\text{N} + 45\;\text{N} = 202\;\text{N}\) und \(202\;\text{N} \cdot 3.0\;\text{m} = 606\;\text{J}\). Die Rampe spart also immer noch Kraft, kostet aber mehr Arbeit als das direkte Heben.</p>'),
   ]),

  # ── 4.3-3 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Potentielle Energie', P3 + '#6'), ('Kinetische Energie', P3 + '#7'), ('Achterbahn', P3 + '#10')],
    leitprogramm=[('Kapitel 2', L3 + '#k2'), ('Kapitel 3', L3 + '#k3')],
    clips=[('Die Summe bleibt', CL + 'p4-3-energieerhaltung'),
           ('Pendel mit Energiebalken', CL + 'p4-3-anim-pendel')],
    themenseite=[('Kinetische Energie', T3 + '#kinetisch'), ('Energieerhaltung', T3 + '#erhaltung')]),
   lernpfad=[('Lernpfad 4.3 Energie', 'lernpfade/energie.html#k-4-3-3')],
   uebergang=[('Aufgaben 2a bis 3d im Leitprogramm', L3 + '#k2')],
   automatisieren=[('Energiebilanzen: Mit der Bilanz rechnen', WZ + 'energiebilanzen.html#aufgabe-rechnen'),
                   ('Was passiert, wenn …?', WZ + 'was-passiert-wenn.html#aufgabe-faktor')],
   verknuepfen=[('Achterbahn (3D)', SI + 'mechanik-3d.html#achterbahn'),
                ('Bungee-Sprung', SI + 'bungee-sprung.html')],
   stufen=[
    (r'Ich kann beschreiben, wie sich Lage- und Bewegungsenergie ineinander umwandeln.',
     r'Ein Ball wird senkrecht hochgeworfen und wieder gefangen (ohne Luftwiderstand). Wo ist die Bewegungsenergie am grössten, wo die Lageenergie, und was gilt für die Summe?',
     r'<p>Die Bewegungsenergie ist beim Abwurf und beim Fangen am grössten, die Lageenergie am höchsten Punkt. Dort steht der Ball einen Moment still. Die Summe \(E_{\text{pot}} + E_{\text{kin}}\) ist in jedem Moment gleich gross.</p>'),
    (r'Ich kann mit der Energieerhaltung ein Tempo oder eine Höhe berechnen.',
     r'Eine Schaukel ist am höchsten Punkt \(1.2\;\text{m}\) höher als am tiefsten. Wie schnell ist sie am tiefsten Punkt? Reibung und Luftwiderstand sind vernachlässigt.',
     r'<p><strong>Ansatz:</strong> Die Lageenergie oben ist gleich der Bewegungsenergie unten.</p>\[ m \cdot g \cdot h = \tfrac{1}{2} \cdot m \cdot v^2 \]<p>Die Masse kürzt sich weg:</p>\[ v = \sqrt{2 \cdot g \cdot h} \]\[ v = \sqrt{2 \cdot 9.81\;\text{m/s}^2 \cdot 1.2\;\text{m}} \]\[ v = 4.9\;\text{m/s} \]'),
    (r'Ich kann mit der Energieerhaltung verschiedene Bewegungen vergleichen, ohne ihre Bahn zu berechnen.',
     r'Von einem \(12\;\text{m}\) hohen Turm wird ein Ball dreimal mit \(8.0\;\text{m/s}\) geworfen: waagrecht, schräg nach oben, senkrecht nach unten. Bei welchem Wurf trifft er am schnellsten auf (ohne Luftwiderstand)?',
     r'<p><strong>Ansatz:</strong> Die Energie beim Abwurf ist gleich der Energie beim Aufprall. Die Richtung kommt darin nicht vor.</p>\[ \tfrac{1}{2} \cdot m \cdot v_0^2 + m \cdot g \cdot h = \tfrac{1}{2} \cdot m \cdot v^2 \]\[ v = \sqrt{v_0^2 + 2 \cdot g \cdot h} \]\[ v = \sqrt{(8.0\;\text{m/s})^2 + 2 \cdot 9.81\;\text{m/s}^2 \cdot 12\;\text{m}} \]\[ v = 17.3\;\text{m/s} \]<p>Alle drei treffen gleich schnell auf. Verschieden sind nur Flugzeit, Ort und Richtung des Aufpralls.</p>'),
   ]),

  # ── 4.3-4 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Reibungsarbeit und Wärme', P3 + '#13'), ('Lieferwagen am Berg', P3 + '#15')],
    leitprogramm=[('Kapitel 4', L3 + '#k4')],
    clips=[('Wohin die Energie geht', CL + 'p4-3-lp-reibung')],
    themenseite=[('Energieerhaltung', T3 + '#erhaltung')]),
   lernpfad=[('Lernpfad 4.3 Energie', 'lernpfade/energie.html#k-4-3-4')],
   uebergang=[('Aufgaben 4a bis 4d im Leitprogramm', L3 + '#k4')],
   automatisieren=[('Energiebilanzen: Bilanz deuten', WZ + 'energiebilanzen.html#aufgabe-deuten')],
   verknuepfen=[('Schiefe Ebene mit Reibung', SI + 'schiefe-ebene.html')],
   verbindet=[('4.3-3', 'Lage- und Bewegungsenergie berechnen')],
   stufen=[
    (r'Ich kann das Prinzip der Energieerhaltung formulieren, auch wenn Reibung oder ein Motor mitspielt.',
     r'Ein Auto fährt auf ebener Strasse mit konstantem Tempo. Der Motor arbeitet ständig, trotzdem nimmt die Bewegungsenergie nicht zu. Ist das ein Widerspruch zur Energieerhaltung?',
     r'<p>Nein. Energie entsteht nicht und verschwindet nicht, sie wird umgewandelt. Die Arbeit des Motors wird durch Rollreibung und Luftwiderstand gleich schnell zu Wärme, wie er sie liefert. Zählt man die Wärme mit, stimmt die Bilanz.</p>'),
    (r'Ich kann eine Energiebilanz mit Reibung aufstellen und berechnen.',
     r'Eine Skifahrerin (\(65\;\text{kg}\)) startet aus dem Stand und fährt eine \(90\;\text{m}\) lange Piste mit \(20\;\text{m}\) Höhenunterschied hinunter. Unten ist sie \(14\;\text{m/s}\) schnell. Wie viel Energie wurde zu Wärme, und wie gross war die Reibungskraft im Mittel (Luftwiderstand eingerechnet)?',
     r'<p><strong>Ansatz:</strong> Lageenergie oben = Bewegungsenergie unten + Wärme.</p>\[ m \cdot g \cdot h = \tfrac{1}{2} \cdot m \cdot v^2 + E_{\text{Wärme}} \]<p>Zuerst die beiden mechanischen Energien:</p>\[ m \cdot g \cdot h = 65\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 20\;\text{m} \]\[ m \cdot g \cdot h = 12\,753\;\text{J} \]\[ \tfrac{1}{2} \cdot m \cdot v^2 = \tfrac{1}{2} \cdot 65\;\text{kg} \cdot (14\;\text{m/s})^2 \]\[ \tfrac{1}{2} \cdot m \cdot v^2 = 6370\;\text{J} \]<p>Die Differenz ist die Wärme:</p>\[ E_{\text{Wärme}} = 6383\;\text{J} \approx 6.4\;\text{kJ} \]<p>Diese Wärme ist die Arbeit der Reibungskraft, \(E_{\text{Wärme}} = F_{\text{R}} \cdot s\):</p>\[ F_{\text{R}} = \frac{E_{\text{Wärme}}}{s} = \frac{6383\;\text{J}}{90\;\text{m}} = 71\;\text{N} \]'),
    (r'Ich kann eine Bilanz mit Steigung, Beschleunigung und Reibung zugleich aufstellen und deuten.',
     r'Ein E-Bike mit Fahrerin (\(95\;\text{kg}\)) fährt mit \(5.0\;\text{m/s}\) in eine \(500\;\text{m}\) lange Steigung und ist \(30\;\text{m}\) höher \(7.0\;\text{m/s}\) schnell. Die Reibungskraft beträgt \(20\;\text{N}\). Wie viel Arbeit verrichten Fahrerin und Motor zusammen? Welcher Teil davon lässt sich bei der Abfahrt nicht mehr nutzen?',
     r'<p><strong>Ansatz:</strong> Zugeführte Arbeit = Zunahme der Lageenergie + Zunahme der Bewegungsenergie + Wärme.</p>\[ W = \Delta E_{\text{pot}} + \Delta E_{\text{kin}} + F_{\text{R}} \cdot s \]<p>Die drei Teile einzeln:</p>\[ \Delta E_{\text{pot}} = m \cdot g \cdot h \]\[ 95\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 30\;\text{m} = 27\,959\;\text{J} \]\[ \Delta E_{\text{kin}} = \tfrac{1}{2} \cdot m \cdot (v_2^2 - v_1^2) \]\[ \tfrac{1}{2} \cdot 95\;\text{kg} \cdot (49 - 25)\;\tfrac{\text{m}^2}{\text{s}^2} = 1140\;\text{J} \]\[ F_{\text{R}} \cdot s = 20\;\text{N} \cdot 500\;\text{m} = 10\,000\;\text{J} \]<p>Zusammen:</p>\[ W = 39\,099\;\text{J} \approx 39\;\text{kJ} \]<p>Nicht mehr nutzbar sind die \(10\;\text{kJ}\) Wärme, rund ein Viertel.</p>'),
   ]),

  # ── 4.3-5 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Einstrahlung und Abstrahlung', P3 + '#22')],
    leitprogramm=[('Kapitel 6', L3 + '#k6')],
    clips=[('Die Bilanz der Erde', CL + 'p4-3-lp-erde')],
    themenseite=[('Energiebilanz der Erde', T3 + '#strahlungsbilanz')]),
   lernpfad=[('Lernpfad 4.3 Energie', 'lernpfade/energie.html#k-4-3-5')],
   uebergang=[('Aufgaben 6a bis 6d im Leitprogramm', L3 + '#k6')],
   automatisieren='Kein Trainer: Hier geht es ums Beschreiben und Begründen.',
   verknuepfen=[('Simulation zur Erdbilanz im Leitprogramm', L3 + '#k6')],
   stufen=[
    (r'Ich kann die Energieströme zur Erde und von der Erde weg nennen und vergleichen.',
     r'Auf welchem Weg bekommt die Erde Energie, auf welchem gibt sie Energie ab? Was gilt, solange die mittlere Temperatur gleich bleibt?',
     r'<p>Sie bekommt Energie als Strahlung der Sonne und gibt sie als Wärmestrahlung ins Universum ab. Einen Teil der Sonnenstrahlung (rund \(30\;\%\)) werfen Wolken, Eis und Luft direkt zurück. Solange die Temperatur gleich bleibt, sind aufgenommene und abgestrahlte Leistung gleich gross.</p>'),
    (r'Ich kann die Gründe der Erderwärmung mit der Energiebilanz beschreiben.',
     r'Beschreibe Schritt für Schritt, warum mehr Kohlendioxid in der Luft die Erde erwärmt und warum die Temperatur nicht endlos steigt.',
     r'<ol><li>Beim Verbrennen von Kohle, Öl und Gas steigt der Anteil des Kohlendioxids in der Luft.</li><li>Es nimmt Wärmestrahlung der Erdoberfläche auf und strahlt einen Teil davon zurück nach unten: Es gelangt weniger ins Universum.</li><li>Die Erde nimmt nun mehr Energie auf, als sie abgibt, und wird wärmer.</li><li>Eine wärmere Erde strahlt stärker ab. Die Temperatur steigt, bis die Bilanz wieder ausgeglichen ist, nun bei höherer Temperatur.</li></ol>'),
    (r'Ich kann abschätzen, was eine Änderung in der Bilanz bewirkt.',
     r'Schmilzt helles Eis, sinkt die Albedo der Erde. Um wie viel steigt die aufgenommene Leistung je Quadratmeter, wenn die Albedo von \(0.30\) auf \(0.29\) sinkt (Solarkonstante \(S = 1361\;\text{W/m}^2\))? Was folgt daraus für die Erwärmung?',
     r'<p><strong>Ansatz:</strong> Aufgenommen wird im Mittel \((1 - a) \cdot \dfrac{S}{4}\).</p>\[ (1 - 0.30) \cdot \frac{1361\;\text{W/m}^2}{4} = 238.2\;\text{W/m}^2 \]\[ (1 - 0.29) \cdot \frac{1361\;\text{W/m}^2}{4} = 241.6\;\text{W/m}^2 \]<p>Das sind \(3.4\;\text{W/m}^2\) mehr. Die Erde wird wärmer, dadurch schmilzt weiteres Eis, und die Albedo sinkt nochmals: Die Erwärmung verstärkt sich selbst.</p>'),
   ]),

  # ── 4.3-6 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Leistung', P3 + '#16'), ('Wirkungsgradkette', P3 + '#19')],
    leitprogramm=[('Kapitel 5', L3 + '#k5')],
    clips=[('Dieselbe Arbeit, kürzere Zeit', CL + 'p4-3-leistung'),
           ('Wirkungsgrad', CL + 'p5-2-wirkungsgrad')],
    themenseite=[('Leistung', T3 + '#leistung'), ('Wirkungsgrad', T3 + '#wirkungsgrad')]),
   lernpfad=[('Lernpfad 4.3 Energie', 'lernpfade/energie.html#k-4-3-6')],
   uebergang=[('Aufgaben 5a bis 5d im Leitprogramm', L3 + '#k5')],
   automatisieren=[('Einheitentrainer: Leistung und Energie', ET + 'leistung-energie'),
                   ('Formeln umstellen', WZ + 'formeln-umstellen.html#aufgabe-einsetzen')],
   verknuepfen=[('Schweizer Stromnetz (3D)', SI + 'stromnetz-3d.html'),
                ('Flaschenzug (3D)', SI + 'mechanik-3d.html#flaschenzug')],
   verbindet=[('4.3-2', 'Arbeit berechnen')],
   stufen=[
    (r'Ich kann Leistung und Energieeffizienz erklären und auseinanderhalten.',
     r'Zwei gleich schwere Personen steigen dieselbe Treppe hoch, die eine in der halben Zeit. Vergleiche Hubarbeit und Leistung. Und was bedeutet es, wenn ein Gerät effizienter ist als ein anderes?',
     r'<p>Die Hubarbeit \(W = m \cdot g \cdot h\) ist gleich. Wegen \(P = \dfrac{W}{t}\) ist die Leistung der schnelleren Person doppelt so gross.</p><p>Effizienter heisst: Ein grösserer Anteil der zugeführten Energie wird zu Nutzenergie, der Wirkungsgrad \(\eta = \dfrac{E_{\text{nutz}}}{E_{\text{zu}}}\) ist grösser. Über die Leistung sagt das nichts aus.</p>'),
    (r'Ich kann Leistung und Wirkungsgrad eines Geräts berechnen.',
     r'Ein Bauaufzug hebt \(250\;\text{kg}\) Ziegel in \(20\;\text{s}\) um \(12\;\text{m}\). Der Motor nimmt dabei \(2.0\;\text{kW}\) auf. Wie gross sind Nutzleistung und Wirkungsgrad?',
     r'<p><strong>Ansatz:</strong> Die Nutzleistung ist die Hubarbeit pro Zeit.</p>\[ P_{\text{nutz}} = \frac{m \cdot g \cdot h}{t} \]\[ P_{\text{nutz}} = \frac{250\;\text{kg} \cdot 9.81\;\text{m/s}^2 \cdot 12\;\text{m}}{20\;\text{s}} \]\[ P_{\text{nutz}} = 1472\;\text{W} \]<p>Mit \(2.0\;\text{kW} = 2000\;\text{W}\):</p>\[ \eta = \frac{P_{\text{nutz}}}{P_{\text{zu}}} \]\[ \eta = \frac{1472\;\text{W}}{2000\;\text{W}} = 0.74 = 74\;\% \]'),
    (r'Ich kann technische Anwendungen über Leistung und Wirkungsgrad vergleichen.',
     r'Ein Auto braucht bei \(90\;\text{km/h}\) eine Antriebskraft von \(500\;\text{N}\). Wie viel Energie muss man auf \(100\;\text{km}\) zuführen: mit einem Elektroantrieb von \(\eta = 0.85\) und mit einem Benzinmotor von \(\eta = 0.25\)? Kraft und Wirkungsgrade sind angenommene Werte.',
     r'<p><strong>Ansatz:</strong> Zuerst die Nutzenergie am Rad, dann durch den Wirkungsgrad teilen.</p>\[ E_{\text{nutz}} = F \cdot s \]\[ E_{\text{nutz}} = 500\;\text{N} \cdot 100\,000\;\text{m} \]\[ E_{\text{nutz}} = 5.0 \cdot 10^7\;\text{J} \]<p>Mit \(1\;\text{kWh} = 3.6 \cdot 10^6\;\text{J}\) sind das \(13.9\;\text{kWh}\). Zugeführt wird:</p>\[ E_{\text{zu}} = \frac{E_{\text{nutz}}}{\eta} \]\[ \text{elektrisch: } \frac{13.9\;\text{kWh}}{0.85} = 16.3\;\text{kWh} \]\[ \text{Benzin: } \frac{13.9\;\text{kWh}}{0.25} = 55.6\;\text{kWh} \]<p>Der Benzinmotor braucht \(3.4\)-mal so viel. Für einen fairen Vergleich gehört auch dazu, wie gut Strom und Benzin hergestellt werden. Die Antriebsleistung \(P = F \cdot v = 500\;\text{N} \cdot 25\;\text{m/s} = 12.5\;\text{kW}\) ist bei beiden gleich.</p>'),
   ]),
 ]),

 dict(nr='4.4', titel='Statik von Festkörpern', seite=T4, kompetenzen=[

  # ── 4.4-1 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Angriffspunkt und Wirkungslinie', P4 + '#2'), ('Komponenten einer Kraft', P4 + '#3')],
    leitprogramm=[('Kapitel 1', L4 + '#k1')],
    clips=[('Die Kraft als Vektor', CL + 'p4-4-lp-vektor'),
           ('Die Komponenten eines Kraftvektors', CL + 'p4-4-anim-komponenten')],
    themenseite=[('Grundbegriffe', T4 + '#definition'), ('Komponenten', T4 + '#komponenten')]),
   lernpfad=[('Lernpfad 4.4 Statik von Festkörpern', 'lernpfade/statik.html#k-4-4-1'), ('Lernpfad 4.2 Dynamik', 'lernpfade/dynamik.html#k-4-4-1')],
   uebergang=[('Aufgaben 1a bis 1d im Leitprogramm', L4 + '#k1')],
   automatisieren=[('Freischneiden: Kräfteplan zeichnen', WZ + 'freischneiden.html#aufgabe-kraefteplan'),
                   ('Einheitentrainer: Kraft', ET + 'kraft')],
   verknuepfen=[('Schiefe Ebene: Kräfte als Pfeile', SI + 'schiefe-ebene.html')],
   verbindet=[('4.4-3', 'Normalkraft und Reibung')],
   stufen=[
    (r'Ich kann sagen, was eine Kraft ist, woran man sie erkennt und welche Angaben sie braucht.',
     r'Du drückst mit \(30\;\text{N}\) gegen eine Tür. Warum genügt diese Angabe nicht, um zu wissen, was mit der Tür geschieht? Woran erkennt man eine Kraft überhaupt?',
     r'<p>Eine Kraft ist die Ursache dafür, dass ein Körper beschleunigt oder verformt wird. An diesen beiden Wirkungen erkennt man sie.</p><p>Sie ist ein Vektor: Zum Betrag \(30\;\text{N}\) gehört die Richtung. In der Statik zählt auch der Angriffspunkt. Nahe bei den Angeln bewegt sich die Tür kaum, an der Klinke leicht, und wer gegen die Kante zu den Angeln hin drückt, dreht sie gar nicht.</p>'),
    (r'Ich kann eine Kraft massstäblich zeichnen und in Komponenten zerlegen.',
     r'Ein Seil zieht mit \(250\;\text{N}\) unter \(40°\) zur Waagrechten schräg nach oben. Wie lang wird der Pfeil im Massstab \(1\;\text{cm} \mathrel{\widehat{=}} 50\;\text{N}\)? Wie gross sind die waagrechte und die senkrechte Komponente?',
     r'<p>Der Pfeil wird \(\dfrac{250\;\text{N}}{50\;\text{N/cm}} = 5.0\;\text{cm}\) lang.</p><p><strong>Ansatz:</strong> Zerlegung im rechtwinkligen Dreieck.</p>\[ F_x = F \cdot \cos\varphi \]\[ F_x = 250\;\text{N} \cdot \cos 40° = 192\;\text{N} \]\[ F_y = F \cdot \sin\varphi \]\[ F_y = 250\;\text{N} \cdot \sin 40° = 161\;\text{N} \]<p>Kontrolle: \(\sqrt{192^2 + 161^2} \approx 250\).</p>'),
    (r'Ich kann mit Komponenten begründen, welche Kraftrichtung günstiger ist.',
     r'Du schiebst einen Rasenmäher mit \(120\;\text{N}\) schräg nach unten, der Stiel steht \(35°\) zur Waagrechten. Welcher Teil der Kraft schiebt, welcher drückt auf den Boden? Warum rollt der Mäher leichter, wenn du ihn unter demselben Winkel ziehst?',
     r'<p><strong>Ansatz:</strong> Die Kraft in Komponenten zerlegen.</p>\[ F_x = 120\;\text{N} \cdot \cos 35° = 98\;\text{N} \]\[ F_y = 120\;\text{N} \cdot \sin 35° = 69\;\text{N} \]<p>\(98\;\text{N}\) schieben vorwärts, \(69\;\text{N}\) drücken den Mäher zusätzlich in den Boden. Das vergrössert die Normalkraft und damit den Rollwiderstand.</p><p>Beim Ziehen zeigt dieselbe senkrechte Komponente nach oben. Sie entlastet die Räder, die Normalkraft ist um \(2 \cdot 69\;\text{N} = 138\;\text{N}\) kleiner als beim Schieben.</p>'),
   ]),

  # ── 4.4-2 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Drehmoment am Schraubenschlüssel', P4 + '#13'), ('Tretkurbel am Velo', P4 + '#15')],
    leitprogramm=[('Kapitel 4', L4 + '#k4')],
    clips=[('Warum der Griff weit von den Angeln sitzt', CL + 'p4-4-drehmoment'),
           ('Drehmoment und Angriffswinkel', CL + 'p4-4-anim-drehmoment')],
    themenseite=[('Drehmoment', T4 + '#drehmoment')]),
   lernpfad=[('Lernpfad 4.4 Statik von Festkörpern', 'lernpfade/statik.html#k-4-4-2')],
   uebergang=[('Aufgaben 4a bis 4d im Leitprogramm', L4 + '#k4')],
   automatisieren=[('Drehmoment: Hebelarm erkennen', WZ + 'drehmoment-und-gleichgewicht.html#aufgabe-hebelarm')],
   verknuepfen=[('Turmdrehkran', SI + 'turmdrehkran.html')],
   stufen=[
    (r'Ich kann das Drehmoment erklären und Anwendungen nennen.',
     r'Warum sitzt die Klinke einer Tür möglichst weit weg von den Angeln? Erkläre es mit dem Drehmoment und nenne drei weitere Anwendungen.',
     r'<p>Das Drehmoment \(M = F \cdot r\) ist das Produkt aus Kraft und Hebelarm. Der Hebelarm ist der senkrechte Abstand der Wirkungslinie von der Drehachse. Sitzt die Klinke weit aussen, ist \(r\) gross, und eine kleine Kraft genügt für dasselbe Drehmoment.</p><p>Weitere Anwendungen: Schraubenschlüssel, Tretkurbel am Velo, Wippe, Brecheisen, Wasserhahn, Kran.</p>'),
    (r'Ich kann ein Drehmoment berechnen, auch wenn die Kraft schräg angreift.',
     r'Du ziehst mit \(180\;\text{N}\) am Ende eines \(30\;\text{cm}\) langen Schraubenschlüssels, einmal senkrecht zum Schlüssel, einmal unter \(60°\) zum Schlüssel. Wie gross ist das Drehmoment jeweils?',
     r'<p><strong>Ansatz:</strong> Nur der senkrechte Abstand zur Wirkungslinie zählt.</p>\[ M = F \cdot l \cdot \sin\alpha \]<p>Senkrecht ist \(\sin 90° = 1\):</p>\[ M = 180\;\text{N} \cdot 0.30\;\text{m} = 54\;\text{Nm} \]<p>Unter \(60°\):</p>\[ M = 180\;\text{N} \cdot 0.30\;\text{m} \cdot \sin 60° = 47\;\text{Nm} \]'),
    (r'Ich kann Drehmomente über mehrere Bauteile verfolgen.',
     r'Am Velo drückst du mit \(300\;\text{N}\) senkrecht auf die waagrechte Tretkurbel (\(17\;\text{cm}\)). Das Kettenblatt vorne hat \(9.0\;\text{cm}\) Radius, das Ritzel hinten \(4.0\;\text{cm}\), das Hinterrad \(34\;\text{cm}\). Mit welcher Kraft treibt das Rad das Velo an? Warum ist sie so viel kleiner als deine Kraft?',
     r'<p><strong>Ansatz:</strong> Am Tretlager und am Hinterrad gilt je \(M = F \cdot r\). Die Kette überträgt die Kraft, nicht das Drehmoment.</p>\[ M_1 = 300\;\text{N} \cdot 0.17\;\text{m} = 51\;\text{Nm} \]\[ F_{\text{Kette}} = \frac{51\;\text{Nm}}{0.090\;\text{m}} = 567\;\text{N} \]\[ M_2 = 567\;\text{N} \cdot 0.040\;\text{m} = 22.7\;\text{Nm} \]\[ F_{\text{Rad}} = \frac{22.7\;\text{Nm}}{0.34\;\text{m}} = 67\;\text{N} \]<p>Das Rad legt pro Kurbelumdrehung einen viel grösseren Weg zurück als das Pedal. Was an Weg gewonnen wird, geht an Kraft verloren. In einem kleineren Gang (grösseres Ritzel) wäre die Antriebskraft grösser, das Tempo kleiner.</p>'),
   ]),

  # ── 4.4-3 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Kräfte am ruhenden Körper', P4 + '#7'), ('Haft- und Gleitreibung', P2 + '#4')],
    leitprogramm=[('Kapitel 3', L4 + '#k3')],
    clips=[('Gewicht, Normalkraft und Reibung', CL + 'p4-4-lp-ruhe'),
           ('Haften und Gleiten', CL + 'p4-2-reibung')],
    themenseite=[('Die wesentlichen Kräfte', T4 + '#definition'), ('Reibung', T2 + '#reibung')]),
   lernpfad=[('Lernpfad 4.4 Statik von Festkörpern', 'lernpfade/statik.html#k-4-4-3'), ('Lernpfad 4.2 Dynamik', 'lernpfade/dynamik.html#k-4-4-3')],
   uebergang=[('Aufgaben 3a bis 3d im Leitprogramm', L4 + '#k3')],
   automatisieren=[('Freischneiden', WZ + 'freischneiden.html#aufgabe-freischneiden')],
   verknuepfen=[('Schiefe Ebene mit Reibung', SI + 'schiefe-ebene.html')],
   stufen=[
    (r'Ich kann die Kräfte auf einen ruhenden Körper aufzählen und beschreiben.',
     r'Du schiebst waagrecht an einer schweren Kiste, sie bewegt sich nicht. Welche Kräfte wirken auf die Kiste? Gib je Richtung und Angriffsort an.',
     r'<ul><li><strong>Gewichtskraft</strong> \(F_G\): senkrecht nach unten, am Schwerpunkt.</li><li><strong>Auflager- oder Normalkraft</strong> \(F_N\): vom Boden auf die Kiste, senkrecht zur Auflagefläche nach oben.</li><li><strong>Schubkraft:</strong> waagrecht, dort, wo deine Hände drücken.</li><li><strong>Haftreibung</strong> \(F_R\): entlang der Auflagefläche, gegen die drohende Bewegung. Sie ist gerade so gross wie die Schubkraft.</li></ul>'),
    (r'Ich kann Gewichtskraft, Normalkraft und Reibung berechnen und entscheiden, ob ein Körper haftet.',
     r'Ein Schrank (\(80\;\text{kg}\)) steht auf waagrechtem Boden, \(\mu_H = 0.50\). Du schiebst waagrecht mit \(250\;\text{N}\). Bewegt er sich? Wie gross ist die Reibungskraft? Ab welcher Schubkraft rutscht er?',
     r'<p><strong>Ansatz:</strong> Die Haftreibung kann höchstens \(\mu_H \cdot F_N\) werden. Auf waagrechtem Boden ist \(F_N = F_G\).</p>\[ F_G = m \cdot g \]\[ F_G = 80\;\text{kg} \cdot 9.81\;\text{m/s}^2 = 785\;\text{N} \]\[ F_{R,\text{max}} = \mu_H \cdot F_N \]\[ F_{R,\text{max}} = 0.50 \cdot 785\;\text{N} = 392\;\text{N} \]<p>Der Schrank bleibt stehen. Die Reibungskraft beträgt nur \(250\;\text{N}\), so viel, wie es für das Gleichgewicht braucht. Erst ab \(392\;\text{N}\) rutscht er.</p>'),
    (r'Ich kann die Kräfte in einer ungewohnten Lage erkennen.',
     r'Ein Magnet (\(60\;\text{g}\)) haftet an der senkrechten Tür eines Kühlschranks. Welche Kraft hält ihn gegen die Schwerkraft? Wie stark muss er die Tür mindestens anziehen, wenn \(\mu_H = 0.30\) ist?',
     r'<p>Die Magnetkraft wirkt waagrecht, sie kann das Gewicht nicht direkt tragen. Sie presst den Magneten an die Tür. Die Haftreibung zwischen Magnet und Tür zeigt nach oben und hält das Gewicht.</p><p><strong>Ansatz:</strong> senkrecht \(F_R = F_G\), waagrecht \(F_N = F_{\text{Magnet}}\).</p>\[ \mu_H \cdot F_{\text{Magnet}} \ge m \cdot g \]\[ F_{\text{Magnet}} \ge \frac{m \cdot g}{\mu_H} \]\[ F_{\text{Magnet}} \ge \frac{0.060\;\text{kg} \cdot 9.81\;\text{m/s}^2}{0.30} = 2.0\;\text{N} \]<p>Das ist mehr als das Dreifache seiner Gewichtskraft von \(0.59\;\text{N}\).</p>'),
   ]),

  # ── 4.4-4 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Resultierende zweier Kräfte', P4 + '#4'), ('Lampe an zwei Seilen', P4 + '#8')],
    leitprogramm=[('Kapitel 2', L4 + '#k2')],
    clips=[('Zwei Kräfte, eine Resultierende', CL + 'p4-4-anim-addition'),
           ('Kräfte zerlegen und addieren', CL + 'p4-4-kraefte-zerlegen'),
           ('Kräftegleichgewicht am Punkt', CL + 'p4-4-kraeftegleichgewicht')],
    themenseite=[('Resultierende', T4 + '#resultierende'), ('Gleichgewicht am Punkt', T4 + '#punkt')]),
   lernpfad=[('Lernpfad 4.4 Statik von Festkörpern', 'lernpfade/statik.html#k-4-4-4'), ('Lernpfad 4.2 Dynamik', 'lernpfade/dynamik.html#k-4-4-4')],
   uebergang=[('Aufgaben 2a bis 2d im Leitprogramm', L4 + '#k2')],
   automatisieren=[('Freischneiden', WZ + 'freischneiden.html#aufgabe-freischneiden'),
                   ('Freischneiden: Kräfteplan zeichnen', WZ + 'freischneiden.html#aufgabe-kraefteplan')],
   verknuepfen=[('Schiefe Ebene', SI + 'schiefe-ebene.html'), ('Flaschenzug (3D)', SI + 'mechanik-3d.html#flaschenzug')],
   verbindet=[('4.4-5', 'Gleichgewicht der Kräfte')],
   stufen=[
    (r'Ich kann erklären, warum man Kräfte nicht einfach zusammenzählen darf.',
     r'Zwei Kräfte von \(30\;\text{N}\) und \(40\;\text{N}\) greifen am selben Punkt an. Welche Beträge kann ihre Resultierende haben? Wie gross ist sie, wenn die Kräfte senkrecht zueinander stehen?',
     r'<p>Es kommt auf die Richtungen an. Zeigen beide in dieselbe Richtung, sind es \(70\;\text{N}\), zeigen sie gegeneinander, \(10\;\text{N}\). Alle Werte dazwischen sind möglich.</p><p>Senkrecht zueinander: \(F_R = \sqrt{(30\;\text{N})^2 + (40\;\text{N})^2} = 50\;\text{N}\).</p>'),
    (r'Ich kann die Resultierende mehrerer Kräfte über die Komponenten berechnen.',
     r'An einem Ring ziehen drei Kräfte: \(60\;\text{N}\) nach rechts, \(20\;\text{N}\) nach links und \(45\;\text{N}\) schräg nach rechts oben unter \(50°\) zur Waagrechten. Wie gross ist die Resultierende, und wohin zeigt sie?',
     r'<p><strong>Ansatz:</strong> Komponenten einzeln addieren, rechts und oben positiv.</p>\[ F_{R,x} = \sum F_{i,x} \]\[ F_{R,x} = 60\;\text{N} - 20\;\text{N} + 45\;\text{N} \cdot \cos 50° = 68.9\;\text{N} \]\[ F_{R,y} = \sum F_{i,y} \]\[ F_{R,y} = 45\;\text{N} \cdot \sin 50° = 34.5\;\text{N} \]<p>Betrag und Richtung:</p>\[ F_R = \sqrt{F_{R,x}^2 + F_{R,y}^2} = 77\;\text{N} \]\[ \tan\varphi = \frac{34.5\;\text{N}}{68.9\;\text{N}} \quad\text{also}\quad \varphi = 27° \]<p>Sie zeigt unter \(27°\) nach rechts oben.</p>'),
    (r'Ich kann aus dem Kräftegleichgewicht auf unbekannte Kräfte schliessen und das Ergebnis deuten.',
     r'Eine Strassenlampe (\(8.0\;\text{kg}\)) hängt in der Mitte eines Seils zwischen zwei Häusern. Beide Seilhälften steigen unter \(10°\) zur Waagrechten an. Wie gross ist die Seilkraft? Warum lässt sich das Seil nie ganz waagrecht spannen?',
     r'<p><strong>Ansatz:</strong> Die senkrechten Komponenten der beiden Seilkräfte tragen zusammen die Gewichtskraft.</p>\[ 2 \cdot F_S \cdot \sin\alpha = m \cdot g \]\[ F_S = \frac{m \cdot g}{2 \cdot \sin\alpha} \]\[ F_S = \frac{8.0\;\text{kg} \cdot 9.81\;\text{m/s}^2}{2 \cdot \sin 10°} = 226\;\text{N} \]<p>Das ist fast das Dreifache der Gewichtskraft von \(78\;\text{N}\). Je flacher das Seil, desto kleiner ist \(\sin\alpha\) und desto grösser die Seilkraft. Ein waagrechtes Seil hätte gar keine senkrechte Komponente und könnte die Lampe nicht tragen.</p>'),
   ]),

  # ── 4.4-5 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Hebelgesetz', P4 + '#14'), ('Brücke auf zwei Lagern', P4 + '#18'), ('Schiefe Ebene', P4 + '#10'), ('Standfestigkeit und Kippen', P4 + '#20')],
    leitprogramm=[('Kapitel 5', L4 + '#k5'), ('Kapitel 6', L4 + '#k6'), ('Kapitel 3', L4 + '#k3')],
    clips=[('Das Hebelgesetz', CL + 'p4-4-hebelgesetz'),
           ('Zwei Bedingungen, zwei Auflagerkräfte', CL + 'p4-4-auflagerkraefte'),
           ('Klotz auf der schiefen Ebene', CL + 'p4-4-anim-ebene')],
    themenseite=[('Hebelgesetz', T4 + '#hebel'), ('Auflagerkräfte', T4 + '#auflager'), ('Schiefe Ebene', T4 + '#schiefe-ebene')]),
   lernpfad=[('Lernpfad 4.4 Statik von Festkörpern', 'lernpfade/statik.html#k-4-4-5'), ('Lernpfad 4.2 Dynamik', 'lernpfade/dynamik.html#k-4-4-5')],
   uebergang=[('Aufgaben 5a bis 5d', L4 + '#k5'), ('Aufgaben 6a bis 6d im Leitprogramm', L4 + '#k6')],
   automatisieren=[('Drehmoment: Wippe ausgleichen', WZ + 'drehmoment-und-gleichgewicht.html#aufgabe-wippe'),
                   ('Drehmoment: Auflagerkräfte', WZ + 'drehmoment-und-gleichgewicht.html#aufgabe-auflager')],
   verknuepfen=[('Turmdrehkran', SI + 'turmdrehkran.html'), ('Schiefe Ebene', SI + 'schiefe-ebene.html')],
   verbindet=[('4.4-3', 'Haftreibung')],
   stufen=[
    (r'Ich kann die beiden Bedingungen für das statische Gleichgewicht nennen und begründen, warum es beide braucht.',
     r'Welche zwei Bedingungen muss ein Körper im statischen Gleichgewicht erfüllen? Beschreibe eine Lage, in der die eine erfüllt ist, die andere aber nicht.',
     r'<p>Die Summe aller Kräfte und die Summe aller Drehmomente müssen null sein: \(\sum \vec{F}_i = \vec{0}\) und \(\sum M_i = 0\).</p><p>Beispiel: Beim Drehen eines Wasserhahns drücken zwei Finger gleich stark, aber in entgegengesetzte Richtung. Die Kräfte heben sich auf, der Hahn verschiebt sich nicht. Die Drehmomente wirken aber im gleichen Drehsinn, er dreht sich.</p>'),
    (r'Ich kann das Gleichgewicht auf waagrechter und auf schiefer Ebene berechnen.',
     r'a) Ein \(4.0\;\text{m}\) langes Brett (\(200\;\text{N}\), Schwerpunkt in der Mitte) liegt an beiden Enden auf den Stützen A und B. Eine Person (\(600\;\text{N}\)) steht \(1.0\;\text{m}\) von A entfernt. Wie gross sind die Auflagerkräfte? b) Eine Kiste steht auf einer Rampe mit \(20°\) Neigung, \(\mu_H = 0.45\). Rutscht sie?',
     r'<p><strong>a) Ansatz:</strong> Momentengleichgewicht mit Drehpunkt A, dann fällt \(F_A\) weg.</p>\[ F_B \cdot 4.0\;\text{m} = 600\;\text{N} \cdot 1.0\;\text{m} + 200\;\text{N} \cdot 2.0\;\text{m} \]\[ F_B = \frac{1000\;\text{Nm}}{4.0\;\text{m}} = 250\;\text{N} \]<p>Kräftegleichgewicht:</p>\[ F_A = 600\;\text{N} + 200\;\text{N} - 250\;\text{N} = 550\;\text{N} \]<p><strong>b) Ansatz:</strong> Die Kiste haftet, solange der Hangabtrieb nicht grösser ist als die grösste Haftreibung.</p>\[ F_G \cdot \sin\alpha \le \mu_H \cdot F_G \cdot \cos\alpha \quad\text{also}\quad \tan\alpha \le \mu_H \]<p>\(\tan 20° = 0.36\) ist kleiner als \(0.45\): Sie bleibt stehen.</p>'),
    (r'Ich kann entscheiden, wie ein Gleichgewicht verloren geht.',
     r'Eine gleichmässig gefüllte Kiste ist \(0.40\;\text{m}\) breit und \(0.80\;\text{m}\) hoch. Sie steht auf einer Ladefläche, die langsam gekippt wird (Kippachse parallel zur unteren Kante), \(\mu_H = 0.60\). Rutscht oder kippt sie zuerst, und bei welchem Winkel?',
     r'<p><strong>Ansatz Kippen:</strong> Die Kiste kippt, sobald die Wirkungslinie der Gewichtskraft an der unteren Kante vorbeigeht. Der Schwerpunkt liegt \(0.20\;\text{m}\) neben und \(0.40\;\text{m}\) über der Kante.</p>\[ \tan\alpha_{\text{Kippen}} = \frac{0.20\;\text{m}}{0.40\;\text{m}} = 0.50 \]\[ \alpha_{\text{Kippen}} = 26.6° \]<p><strong>Ansatz Rutschen:</strong> Grenze der Haftreibung.</p>\[ \tan\alpha_{\text{Rutschen}} = \mu_H = 0.60 \]\[ \alpha_{\text{Rutschen}} = 31.0° \]<p>Sie kippt zuerst, bei \(26.6°\). Bis dahin sind Kräfte und Drehmomente im Gleichgewicht, danach reicht das Moment der Auflagerkraft nicht mehr aus. Eine niedrigere Kiste mit derselben Breite würde zuerst rutschen.</p>'),
   ]),
 ]),

 dict(nr='4.5', titel='Hydrostatik', seite=T5, kompetenzen=[

  # ── 4.5-1 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Druck', P5 + '#4')],
    leitprogramm=[('Kapitel 1', L5 + '#k1')],
    clips=[('Kraft auf Fläche', CL + 'p4-5-lp-druck')],
    themenseite=[('Grundbegriffe', T5 + '#definition')]),
   lernpfad=[('Lernpfad 4.5 Hydrostatik', 'lernpfade/hydrostatik.html#k-4-5-1')],
   uebergang=[('Aufgaben 1a und 1d im Leitprogramm', L5 + '#k1')],
   automatisieren=[('Einheitentrainer: Druck', ET + 'druck')],
   verknuepfen=[('Hebebühne (3D)', SI + 'mechanik-3d.html#hebebuehne')],
   stufen=[
    (r'Ich kann den Druck erklären und seine Einheiten nennen.',
     r'Warum sinkst du mit Schneeschuhen weniger tief ein, obwohl du gleich schwer bist? Was ist Druck, und in welchen Einheiten gibt man ihn an?',
     r'<p>Druck ist Kraft pro Fläche: \(p = \dfrac{F}{A}\). Die Gewichtskraft bleibt gleich, aber sie verteilt sich auf eine grössere Fläche. Darum ist der Druck auf den Schnee kleiner.</p><p>SI-Einheit ist das Pascal, \(1\;\text{Pa} = 1\;\text{N/m}^2\). Üblich sind auch Hektopascal (Wetter), Kilopascal und Bar (Reifen, Wasserleitung), \(1\;\text{bar} = 100\,000\;\text{Pa}\).</p>'),
    (r'Ich kann Druckangaben zwischen den üblichen Einheiten umrechnen.',
     r'Ein Autoreifen hat \(2.4\;\text{bar}\) Überdruck. Gib ihn in Pascal, Kilopascal, Hektopascal und Newton pro Quadratzentimeter an.',
     r'<p><strong>Ansatz:</strong> \(1\;\text{bar} = 10^5\;\text{Pa}\) und \(1\;\text{Pa} = 1\;\text{N/m}^2\).</p>\[ 2.4\;\text{bar} = 240\,000\;\text{Pa} \]\[ 2.4\;\text{bar} = 240\;\text{kPa} = 2400\;\text{hPa} \]<p>Mit \(1\;\text{m}^2 = 10\,000\;\text{cm}^2\):</p>\[ 240\,000\;\frac{\text{N}}{\text{m}^2} = \frac{240\,000\;\text{N}}{10\,000\;\text{cm}^2} = 24\;\text{N/cm}^2 \]'),
    (r'Ich kann aus einem Druck auf eine Fläche schliessen.',
     r'Ein Auto (\(1400\;\text{kg}\)) steht auf vier Reifen mit je \(2.4\;\text{bar}\) Überdruck. Wie gross ist die Fläche, mit der jeder Reifen den Boden berührt? (Das Gewicht verteilt sich gleichmässig, die Steifigkeit der Reifen ist vernachlässigt.) Was geschieht, wenn der Reifen Luft verliert?',
     r'<p><strong>Ansatz:</strong> Der Überdruck im Reifen trägt die Gewichtskraft auf der Aufstandsfläche.</p>\[ p = \frac{F}{A} \quad\text{also}\quad A = \frac{F}{p} \]<p>Kraft auf einen Reifen:</p>\[ F = \frac{1400\;\text{kg} \cdot 9.81\;\text{m/s}^2}{4} = 3434\;\text{N} \]\[ A = \frac{3434\;\text{N}}{240\,000\;\text{Pa}} = 0.0143\;\text{m}^2 = 143\;\text{cm}^2 \]<p>Das ist etwa die Fläche einer Postkarte. Sinkt der Druck, muss die Fläche wachsen, damit das Gewicht getragen wird: Der Reifen wird unten platt.</p>'),
   ]),

  # ── 4.5-2 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Aufgabe: Bagger auf weichem Boden', P5 + '#5')],
    leitprogramm=[('Kapitel 1', L5 + '#k1')],
    clips=[('Kraft auf Fläche', CL + 'p4-5-lp-druck'),
           ('Kontrollfragen zum Druck', CL + 'p4-5-lp-kontrolle-druck')],
    themenseite=[('Druck zwischen Festkörpern', T5 + '#definition')]),
   lernpfad=[('Lernpfad 4.5 Hydrostatik', 'lernpfade/hydrostatik.html#k-4-5-2')],
   uebergang=[('Aufgaben 1b und 1c im Leitprogramm', L5 + '#k1')],
   automatisieren=[('Einheitentrainer: Fläche, Kraft und Druck', ET + 'flaeche:mm2.cm2.m2-kraft-druck'),
                   ('Formeln umstellen', WZ + 'formeln-umstellen.html#aufgabe-einsetzen')],
   verknuepfen=[('Simulation zum Druck im Leitprogramm', L5 + '#k1')],
   stufen=[
    (r'Ich kann vorhersagen, wie der Druck von Kraft und Auflagefläche abhängt.',
     r'Ein Ziegelstein liegt auf seiner grössten Fläche, dann wird er auf die kleinste gestellt. Wie ändern sich die Kraft auf den Tisch und der Druck? Was ändert sich, wenn ein zweiter gleicher Stein daraufliegt?',
     r'<p>Die Kraft ist in beiden Lagen die Gewichtskraft und bleibt gleich. Der Druck \(p = \dfrac{F}{A}\) ist auf der kleinsten Fläche am grössten.</p><p>Mit einem zweiten Stein obenauf verdoppelt sich die Kraft bei gleicher Fläche, also verdoppelt sich auch der Druck.</p>'),
    (r'Ich kann den Druck zwischen zwei Festkörpern berechnen.',
     r'Du drückst mit \(20\;\text{N}\) auf einen Reissnagel. Sein Kopf hat \(0.80\;\text{cm}^2\), seine Spitze \(0.010\;\text{mm}^2\). Wie gross ist der Druck auf deinen Daumen, wie gross der Druck auf die Wand?',
     r'<p><strong>Ansatz:</strong> Beide Male wirkt dieselbe Kraft.</p>\[ p = \frac{F}{A} \]<p>Daumen, mit \(0.80\;\text{cm}^2 = 0.80 \cdot 10^{-4}\;\text{m}^2\):</p>\[ p = \frac{20\;\text{N}}{0.80 \cdot 10^{-4}\;\text{m}^2} = 2.5 \cdot 10^5\;\text{Pa} = 2.5\;\text{bar} \]<p>Wand, mit \(0.010\;\text{mm}^2 = 1.0 \cdot 10^{-8}\;\text{m}^2\):</p>\[ p = \frac{20\;\text{N}}{1.0 \cdot 10^{-8}\;\text{m}^2} = 2.0 \cdot 10^9\;\text{Pa} \]<p>An der Spitze ist der Druck \(8000\)-mal grösser.</p>'),
    (r'Ich kann mit dem Druck eine Auflage bemessen.',
     r'Ein Kran (\(36\;\text{t}\)) steht auf vier Stützen, das Gewicht verteilt sich gleichmässig. Der Boden trägt höchstens \(200\;\text{kPa}\). Wie lang müssen die Seiten quadratischer Platten unter den Stützen mindestens sein?',
     r'<p><strong>Ansatz:</strong> Aus dem erlaubten Druck folgt die nötige Fläche.</p>\[ A = \frac{F}{p} \]<p>Kraft auf eine Stütze:</p>\[ F = \frac{36\,000\;\text{kg} \cdot 9.81\;\text{m/s}^2}{4} = 88\,290\;\text{N} \]\[ A = \frac{88\,290\;\text{N}}{200\,000\;\text{Pa}} = 0.44\;\text{m}^2 \]\[ a = \sqrt{0.44\;\text{m}^2} = 0.66\;\text{m} \]<p>Jede Platte braucht mindestens \(67\;\text{cm}\) Seitenlänge (aufgerundet). In der Praxis nimmt man grössere: Hebt der Kran eine Last auf einer Seite, tragen zwei Stützen deutlich mehr.</p>'),
   ]),

  # ── 4.5-3 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Schweredruck', P5 + '#7'), ('Hydrostatisches Paradoxon', P5 + '#8'), ('Barometer von Torricelli', P5 + '#12')],
    leitprogramm=[('Kapitel 2', L5 + '#k2'), ('Kapitel 3', L5 + '#k3')],
    clips=[('Schweredruck: nur die Tiefe zählt', CL + 'p4-5-schweredruck'),
           ('Die Luft drückt mit', CL + 'p4-5-lp-luftdruck')],
    themenseite=[('Schweredruck', T5 + '#schweredruck'), ('Paradoxon', T5 + '#paradoxon')]),
   lernpfad=[('Lernpfad 4.5 Hydrostatik', 'lernpfade/hydrostatik.html#k-4-5-3')],
   uebergang=[('Aufgaben 2a bis 2d', L5 + '#k2'), ('Aufgaben 3a bis 3d im Leitprogramm', L5 + '#k3')],
   automatisieren=[('Druck vergleichen', WZ + 'druck-und-auftrieb.html#aufgabe-vergleichen'),
                   ('Einheitentrainer: Druck', ET + 'druck:Pa.hPa.kPa.mbar.bar')],
   verknuepfen=[('Tauchfahrt', SI + 'tauchfahrt.html')],
   stufen=[
    (r'Ich kann erklären, wovon der Druck in einer Flüssigkeit abhängt.',
     r'Ein schmales, ein breites und ein trichterförmiges Gefäss sind gleich hoch mit Wasser gefüllt. In welchem ist der Druck am Boden am grössten? Welche Rolle spielt der Luftdruck?',
     r'<p>Er ist in allen gleich. Der Schweredruck \(p_S = \rho \cdot g \cdot h\) hängt nur von der Dichte, vom Ortsfaktor und von der Tiefe ab, nicht von der Form und nicht von der Wassermenge.</p><p>Auf das offene Wasser drückt zusätzlich die Luft. Der Gesamtdruck am Boden ist \(p = p_0 + p_S\), auch er ist überall gleich.</p>'),
    (r'Ich kann Schweredruck und Gesamtdruck berechnen.',
     r'Eine Taucherin ist im See (\(\rho = 1000\;\text{kg/m}^3\)) in \(15\;\text{m}\) Tiefe. Der Luftdruck beträgt \(970\;\text{hPa}\). Wie gross sind Schweredruck und Gesamtdruck in bar?',
     r'<p><strong>Ansatz:</strong> hydrostatische Grundgleichung.</p>\[ p_S = \rho \cdot g \cdot h \]\[ p_S = 1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2 \cdot 15\;\text{m} \]\[ p_S = 147\,150\;\text{Pa} = 1.47\;\text{bar} \]<p>Der Luftdruck kommt dazu, mit \(970\;\text{hPa} = 0.97\;\text{bar}\):</p>\[ p = p_0 + p_S \]\[ p = 0.97\;\text{bar} + 1.47\;\text{bar} = 2.44\;\text{bar} \]'),
    (r'Ich kann mit Luftdruck und Schweredruck eine Grenze begründen.',
     r'Wie hoch kannst du Wasser mit einem langen Schlauch höchstens ansaugen, wenn der Luftdruck \(950\;\text{hPa}\) beträgt? Warum ist «saugen» eigentlich das falsche Wort?',
     r'<p>Du ziehst das Wasser nicht hoch. Du verkleinerst nur den Druck im Schlauch, und der Luftdruck auf der Wasseroberfläche drückt das Wasser hinein.</p><p><strong>Ansatz:</strong> Im besten Fall ist der Schlauch oben luftleer. Dann hält der Luftdruck dem Schweredruck der Säule das Gleichgewicht.</p>\[ p_0 = \rho \cdot g \cdot h \]\[ h = \frac{p_0}{\rho \cdot g} \]\[ h = \frac{95\,000\;\text{Pa}}{1000\;\text{kg/m}^3 \cdot 9.81\;\text{m/s}^2} = 9.7\;\text{m} \]<p>Höher geht es auch mit der stärksten Pumpe nicht. Tiefe Brunnen haben die Pumpe darum unten.</p>'),
   ]),

  # ── 4.5-4 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Prinzip von Pascal', P5 + '#6'), ('Aufgabe: Hebebühne', P5 + '#11')],
    leitprogramm=[('Kapitel 4', L5 + '#k4')],
    clips=[('Kraft gewinnen, Weg bezahlen', CL + 'p4-5-hydraulik'),
           ('Hydraulische Presse nachgerechnet', CL + 'p4-5-anim-presse')],
    themenseite=[('Hydraulische Presse', T5 + '#pascal')]),
   lernpfad=[('Lernpfad 4.5 Hydrostatik', 'lernpfade/hydrostatik.html#k-4-5-4')],
   uebergang=[('Aufgaben 4a bis 4d im Leitprogramm', L5 + '#k4')],
   automatisieren=[('Druck und Auftrieb: Presse', WZ + 'druck-und-auftrieb.html#aufgabe-presse')],
   verknuepfen=[('Hebebühne (3D)', SI + 'mechanik-3d.html#hebebuehne')],
   verbindet=[('4.3-2', 'Arbeit berechnen')],
   stufen=[
    (r'Ich kann das Pascal’sche Gesetz erklären und sagen, was man bei der Presse gewinnt und bezahlt.',
     r'Zwei Zylinder mit verschieden grossen Kolben sind über eine Leitung voller Öl verbunden. Warum kann eine kleine Kraft am kleinen Kolben eine grosse Last am grossen heben? Bekommt man dabei Energie geschenkt?',
     r'<p>Ein Druck auf eine eingeschlossene Flüssigkeit breitet sich gleich stark in alle Richtungen aus. An beiden Kolben herrscht derselbe Druck (bei gleicher Höhe). Am grossen Kolben wirkt er auf eine grössere Fläche, darum ist die Kraft \(F = p \cdot A\) grösser.</p><p>Energie gibt es nicht geschenkt: Der kleine Kolben muss einen entsprechend längeren Weg zurücklegen, weil das verschobene Volumen gleich ist.</p>'),
    (r'Ich kann Kräfte an einer hydraulischen Presse berechnen.',
     r'Eine Hebebühne hebt ein Auto (\(1200\;\text{kg}\)) mit einem Kolben von \(500\;\text{cm}^2\). Der Pumpkolben hat \(4.0\;\text{cm}^2\). Wie gross ist der Druck im Öl, und welche Kraft braucht der Pumpkolben (Kolbengewicht und Reibung vernachlässigt)?',
     r'<p><strong>Ansatz:</strong> Der Druck ist an beiden Kolben gleich.</p>\[ \frac{F_1}{A_1} = \frac{F_2}{A_2} \]<p>Kraft am grossen Kolben:</p>\[ F_2 = m \cdot g = 1200\;\text{kg} \cdot 9.81\;\text{m/s}^2 = 11\,772\;\text{N} \]\[ p = \frac{F_2}{A_2} = \frac{11\,772\;\text{N}}{0.050\;\text{m}^2} = 235\;\text{kPa} \]<p>Kraft am Pumpkolben:</p>\[ F_1 = F_2 \cdot \frac{A_1}{A_2} \]\[ F_1 = 11\,772\;\text{N} \cdot \frac{4.0\;\text{cm}^2}{500\;\text{cm}^2} = 94\;\text{N} \]'),
    (r'Ich kann die Presse mit der Arbeit verknüpfen.',
     r'Das Auto aus Stufe 2 soll \(1.6\;\text{m}\) hoch. Der Pumpkolben (\(4.0\;\text{cm}^2\)) bewegt sich pro Hub \(20\;\text{cm}\) weit. Wie viele Hübe braucht es? Vergleiche die Arbeit am Pumpkolben mit der Hubarbeit.',
     r'<p><strong>Ansatz:</strong> Das Öl, das der Pumpkolben wegdrückt, füllt den grossen Zylinder.</p>\[ n \cdot A_1 \cdot s_1 = A_2 \cdot s_2 \]\[ n = \frac{A_2 \cdot s_2}{A_1 \cdot s_1} \]\[ n = \frac{500\;\text{cm}^2 \cdot 160\;\text{cm}}{4.0\;\text{cm}^2 \cdot 20\;\text{cm}} = 1000 \]<p>Der Pumpkolben legt insgesamt \(1000 \cdot 0.20\;\text{m} = 200\;\text{m}\) zurück:</p>\[ W_1 = F_1 \cdot s = 94.2\;\text{N} \cdot 200\;\text{m} = 18.8\;\text{kJ} \]\[ W_2 = F_2 \cdot s_2 = 11\,772\;\text{N} \cdot 1.6\;\text{m} = 18.8\;\text{kJ} \]<p>Die Arbeit ist gleich gross. \(125\)-mal weniger Kraft kostet \(125\)-mal mehr Weg. Darum übernimmt in der Garage ein Motor das Pumpen.</p>'),
   ]),

  # ── 4.5-5 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Prinzip von Archimedes', P5 + '#17'), ('Schwimmen, Schweben, Sinken', P5 + '#18')],
    leitprogramm=[('Kapitel 5', L5 + '#k5'), ('Kapitel 6', L5 + '#k6')],
    clips=[('Der Auftrieb', CL + 'p4-5-auftrieb'),
           ('Schwimmen, Schweben, Sinken', CL + 'p4-5-schwimmen')],
    themenseite=[('Auftrieb', T5 + '#auftrieb'), ('Schwimmen', T5 + '#schwimmen')]),
   lernpfad=[('Lernpfad 4.5 Hydrostatik', 'lernpfade/hydrostatik.html#k-4-5-5')],
   uebergang=[('Aufgaben 5a bis 5d', L5 + '#k5'), ('Aufgaben 6a bis 6d im Leitprogramm', L5 + '#k6')],
   automatisieren=[('Druck und Auftrieb: schwimmen oder sinken', WZ + 'druck-und-auftrieb.html#aufgabe-schwimmen'),
                   ('Einheitentrainer: Volumen und Dichte', ET + 'volumen-dichte')],
   verknuepfen=[('Tauchfahrt', SI + 'tauchfahrt.html')],
   stufen=[
    (r'Ich kann das archimedische Prinzip in eigenen Worten formulieren.',
     r'Eine Eisenkugel und eine gleich grosse Aluminiumkugel liegen auf dem Grund eines Beckens. Welche erfährt den grösseren Auftrieb? Begründe mit dem archimedischen Prinzip.',
     r'<p>Beide gleich viel. Der Auftrieb ist so gross wie die Gewichtskraft der verdrängten Flüssigkeit: \(F_A = \rho_{\text{Fl}} \cdot V_e \cdot g\). Beide Kugeln verdrängen gleich viel Wasser.</p><p>Woraus die Kugel besteht, spielt für den Auftrieb keine Rolle, wohl aber dafür, ob sie sinkt: Eisen und Aluminium haben beide eine grössere Dichte als Wasser.</p>'),
    (r'Ich kann den Auftrieb berechnen und mit der Gewichtskraft vergleichen.',
     r'Ein Stein hat \(5.4\;\text{kg}\) und \(2.0\;\text{l}\) Volumen. Mit welcher Kraft musst du ihn im Wasser halten?',
     r'<p><strong>Ansatz:</strong> Deine Kraft und der Auftrieb tragen zusammen das Gewicht.</p>\[ F = F_G - F_A \]<p>Gewichtskraft:</p>\[ F_G = m \cdot g = 5.4\;\text{kg} \cdot 9.81\;\text{m/s}^2 = 53.0\;\text{N} \]<p>Auftrieb, mit \(2.0\;\text{l} = 0.0020\;\text{m}^3\):</p>\[ F_A = \rho_{\text{Fl}} \cdot V_e \cdot g \]\[ F_A = 1000\;\text{kg/m}^3 \cdot 0.0020\;\text{m}^3 \cdot 9.81\;\text{m/s}^2 = 19.6\;\text{N} \]\[ F = 53.0\;\text{N} - 19.6\;\text{N} = 33.4\;\text{N} \]'),
    (r'Ich kann das Schwimmen eines Hohlkörpers berechnen und erklären.',
     r'Ein Ponton aus Stahl (\(600\;\text{kg}\)) ist \(4.0\;\text{m}\) lang und \(2.0\;\text{m}\) breit. Warum schwimmt er, obwohl Stahl sinkt? Wie tief taucht er leer ein? Wie viele Personen zu \(75\;\text{kg}\) darf er tragen, wenn er höchstens \(30\;\text{cm}\) eintauchen soll?',
     r'<p>Entscheidend ist die mittlere Dichte des ganzen Körpers samt der Luft darin. Sie ist kleiner als die von Wasser.</p><p><strong>Ansatz:</strong> Beim Schwimmen ist der Auftrieb gleich der Gewichtskraft, \(g\) kürzt sich weg.</p>\[ \rho_{\text{Fl}} \cdot A \cdot h = m \]\[ h = \frac{m}{\rho_{\text{Fl}} \cdot A} \]\[ h = \frac{600\;\text{kg}}{1000\;\text{kg/m}^3 \cdot 8.0\;\text{m}^2} = 0.075\;\text{m} = 7.5\;\text{cm} \]<p>Bei \(30\;\text{cm}\) Eintauchtiefe:</p>\[ m = 1000\;\text{kg/m}^3 \cdot 8.0\;\text{m}^2 \cdot 0.30\;\text{m} = 2400\;\text{kg} \]<p>Für die Last bleiben \(2400\;\text{kg} - 600\;\text{kg} = 1800\;\text{kg}\), das sind \(24\) Personen.</p>'),
   ]),
 ]),
]
