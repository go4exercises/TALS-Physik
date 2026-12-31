"""Kompetenzmatrix, Lerngebiet 6 Wellen und Elektrizitaet. Aufbau und Regeln: scripts/kompetenzen_daten.py."""
CL, WZ, SI = 'clips.html#clip-', 'werkzeuge/', 'simulationen/'
ET = WZ + 'einheitentrainer.html#aufgabe-'          # Vorauswahl: Gruppe[:Einheit.Einheit][-Gruppe …]
T1, L1, P1 = 'themen/p6-1-wellen.html', 'leitprogramme/leitprogramm-wellen.html', 'praesentationen/wellen.html'
T2, L2, P2 = 'themen/p6-2-elektrizitaet.html', 'leitprogramme/leitprogramm-elektrizitaet.html', 'praesentationen/elektrizitaet.html'
TA = 'themen/p6-1a-wellenexperimente.html'

TEIL = [
 dict(nr='6.1', titel='Wellen', seite=T1, kompetenzen=[

  # ── 6.1-1 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Periode, Frequenz, Amplitude', P1 + '#2'), ('Wellengleichung', P1 + '#6'), ('Momentbild und Zeitverlauf', P1 + '#7')],
    leitprogramm=[('Kapitel 1', L1 + '#k1'), ('Kapitel 2', L1 + '#k2'), ('Kapitel 3', L1 + '#k3')],
    clips=[('Von der Schwingung zur Welle', CL + 'p6-1-schwingung-welle'),
           ('Die Wellengleichung', CL + 'p6-1-wellengleichung'),
           ('Foto und Mitschrieb', CL + 'p6-1a-anim-gesichter')],
    themenseite=[('Grundbegriffe', T1 + '#definition'), ('Wellengleichung', T1 + '#wellengleichung'),
                 ('Die zwei Gesichter der Welle', TA + '#gesichter')]),
   lernpfad=[('Lernpfad 6.1 Wellen', 'lernpfade/wellen.html#k-6-1-1')],
   uebergang=[('Aufgaben 1b und 1c', L1 + '#k1'), ('Aufgaben 2a bis 2d im Leitprogramm', L1 + '#k2')],
   automatisieren=[('Wellenbilder: ablesen', WZ + 'wellenbilder.html#aufgabe-ablesen'),
                   ('Formeln umstellen', WZ + 'formeln-umstellen.html#aufgabe-einsetzen')],
   verknuepfen=[('Wellenwanne', SI + 'wellenwanne.html'), ('Wellenmaschine (3D)', SI + 'wellen-3d.html#maschine')],
   stufen=[
    (r'Ich kann die Grössen einer Welle erklären und im richtigen Diagramm zeigen.',
     r'Erkläre Periode, Frequenz, Wellenlänge und Phasengeschwindigkeit. Welche liest man aus einem Momentbild, welche aus einem Zeitdiagramm ab?',
     r'<ul><li><strong>Periode</strong> \(T\): Dauer einer vollen Schwingung, im Zeitdiagramm von Berg zu Berg.</li><li><strong>Frequenz</strong> \(f = \dfrac{1}{T}\): Anzahl Schwingungen pro Sekunde, folgt aus der Periode.</li><li><strong>Wellenlänge</strong> \(\lambda\): Abstand zweier benachbarter Berge, im Momentbild.</li><li><strong>Phasengeschwindigkeit</strong> \(c = \lambda \cdot f\): Tempo, mit dem ein Berg weiterläuft. Dafür braucht es beide Diagramme.</li></ul>'),
    (r'Ich kann Frequenz, Periode, Wellenlänge und Phasengeschwindigkeit berechnen.',
     r'Am Seeufer zählst du \(12\) Wellenberge pro Minute. Der Abstand zweier Berge beträgt \(8.0\;\text{m}\). Bestimme Frequenz, Periode und Phasengeschwindigkeit.',
     r'<p><strong>Ansatz:</strong> Die Frequenz ist die Anzahl Berge pro Zeit.</p>\[ f = \frac{12}{60\;\text{s}} = 0.20\;\text{Hz} \]\[ T = \frac{1}{f} = \frac{1}{0.20\;\text{Hz}} = 5.0\;\text{s} \]\[ c = \lambda \cdot f \]\[ c = 8.0\;\text{m} \cdot 0.20\;\text{Hz} = 1.6\;\text{m/s} \]'),
    (r'Ich kann begründen, welche Grösse der Sender bestimmt und welche das Medium.',
     r'Ein Ton von \(440\;\text{Hz}\) geht von der Luft (\(340\;\text{m/s}\)) ins Wasser (\(1500\;\text{m/s}\)) über. Welche Grössen ändern sich, welche nicht? Berechne die Wellenlänge in beiden Stoffen.',
     r'<p>Die Frequenz legt der Sender fest. An der Grenze regt jede Schwingung der Luft eine Schwingung des Wassers an, also bleibt \(f\) gleich. Die Geschwindigkeit legt das Medium fest. Darum ändert sich die Wellenlänge.</p><p><strong>Ansatz:</strong> Wellengleichung nach \(\lambda\) auflösen.</p>\[ \lambda = \frac{c}{f} \]\[ \lambda_{\text{Luft}} = \frac{340\;\text{m/s}}{440\;\text{Hz}} = 0.77\;\text{m} \]\[ \lambda_{\text{Wasser}} = \frac{1500\;\text{m/s}}{440\;\text{Hz}} = 3.4\;\text{m} \]'),
   ]),

  # ── 6.1-2 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Querwelle und Längswelle', P1 + '#5'), ('Schallgeschwindigkeit im Medium', P1 + '#10'), ('Elektromagnetische Wellen', P1 + '#19')],
    leitprogramm=[('Kapitel 1', L1 + '#k1'), ('Kapitel 3', L1 + '#k3'), ('Kapitel 4', L1 + '#k4')],
    clips=[('Quer oder längs', CL + 'p6-1-wellentypen'),
           ('Schall', CL + 'p6-1-schall'),
           ('Elektromagnetische Wellen', CL + 'p6-1-em-wellen')],
    themenseite=[('Transversal und longitudinal', T1 + '#typen'), ('Schall', T1 + '#schall'), ('Spektrum', T1 + '#spektrum')]),
   lernpfad=[('Lernpfad 6.1 Wellen', 'lernpfade/wellen.html#k-6-1-2')],
   uebergang=[('Aufgaben 3a bis 3c', L1 + '#k3'), ('4a im Leitprogramm', L1 + '#k4')],
   automatisieren=[('Wellenbilder: einordnen', WZ + 'wellenbilder.html#aufgabe-einordnen')],
   verknuepfen=[('Schall (3D)', SI + 'wellen-3d.html#schall'), ('Elektromagnetische Welle (3D)', SI + 'wellen-3d.html#emwelle')],
   verbindet=[('4.1-3', 'Gleichförmige Bewegung')],
   stufen=[
    (r'Ich kann Wellen nach Schwingungsrichtung und Medium einteilen.',
     r'Quer oder längs, mit oder ohne Medium: Seilwelle, Schall in Luft, Licht, Radiowelle?',
     r'<ul><li><strong>Seilwelle:</strong> quer (transversal), braucht das Seil als Medium.</li><li><strong>Schall in Luft:</strong> längs (longitudinal), braucht die Luft.</li><li><strong>Licht und Radiowelle:</strong> quer, beide sind elektromagnetische Wellen und brauchen kein Medium.</li></ul>'),
    (r'Ich kann die Unterschiede zwischen den Wellentypen erklären und nutzen.',
     r'a) Auf dem Mond explodiert ein Gesteinsbrocken. Kann eine Astronautin in der Nähe das sehen, kann sie es hören? b) Du siehst einen Blitz und hörst den Donner \(6.0\;\text{s}\) später (\(c = 340\;\text{m/s}\)). Wie weit weg war der Blitz?',
     r'<p><strong>a)</strong> Sehen ja, denn Licht braucht kein Medium. Hören nein: Auf dem Mond gibt es keine Luft, die den Schall weiterträgt. Eine Erschütterung des Bodens könnte sie aber in den Füssen spüren.</p><p><strong>b) Ansatz:</strong> Das Licht ist praktisch sofort da, der Schall braucht die gemessene Zeit.</p>\[ s = c \cdot t \]\[ s = 340\;\text{m/s} \cdot 6.0\;\text{s} = 2040\;\text{m} \approx 2\;\text{km} \]'),
    (r'Ich kann aus verschiedenen Wellentypen Rückschlüsse ziehen.',
     r'Ein Erdbeben schickt zwei Wellen aus: eine Längswelle mit \(6.0\;\text{km/s}\) und eine Querwelle mit \(3.5\;\text{km/s}\) (angenommene Werte). Eine Messstation empfängt sie im Abstand von \(20\;\text{s}\). Wie weit weg war das Beben? Durch flüssiges Gestein kommt nur eine der beiden. Welche, und warum?',
     r'<p><strong>Ansatz:</strong> Beide legen denselben Weg \(s\) zurück, die Querwelle braucht \(20\;\text{s}\) länger.</p>\[ \frac{s}{c_{\text{quer}}} - \frac{s}{c_{\text{längs}}} = \Delta t \]\[ s = \frac{\Delta t}{\dfrac{1}{c_{\text{quer}}} - \dfrac{1}{c_{\text{längs}}}} \]\[ s = \frac{20\;\text{s}}{\dfrac{1}{3.5\;\text{km/s}} - \dfrac{1}{6.0\;\text{km/s}}} = 168\;\text{km} \]<p>Durch die Flüssigkeit kommt die Längswelle, denn zusammendrücken lässt sich auch eine Flüssigkeit. Für eine Querwelle müssten die Teilchen einander seitlich mitziehen. In einer Flüssigkeit gleiten sie aneinander vorbei. So weiss man, dass der äussere Erdkern flüssig ist.</p>'),
   ]),

  # ── 6.1-3 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Von der Schwingung zur Welle', P1 + '#4')],
    leitprogramm=[('Kapitel 1', L1 + '#k1')],
    clips=[('Vom Wackeln zur Welle', CL + 'p6-1a-anim-wackeln'),
           ('Die Wasserwelle im Querschnitt', CL + 'p6-1-anim-wasserwelle')],
    themenseite=[('Grundbegriffe', T1 + '#definition'), ('Vom Wackeln zur Welle', TA + '#erreger')]),
   lernpfad=[('Lernpfad 6.1 Wellen', 'lernpfade/wellen.html#k-6-1-3')],
   uebergang=[('Aufgabe 1a im Leitprogramm', L1 + '#k1')],
   automatisieren=[('Wellenbilder: Bewegung vorhersagen', WZ + 'wellenbilder.html#aufgabe-bewegung')],
   verknuepfen=[('Wellenmaschine (3D)', SI + 'wellen-3d.html#maschine'), ('Wellenwanne', SI + 'wellenwanne.html')],
   stufen=[
    (r'Ich kann nennen, was es für eine mechanische Welle braucht.',
     r'Was braucht es, damit eine mechanische Welle entsteht? Was wird dabei transportiert, was nicht?',
     r'<p>Es braucht einen Erreger, der etwas zum Schwingen bringt, und ein Medium, dessen Teilchen miteinander gekoppelt sind. Jedes Teilchen zieht das nächste mit etwas Verzögerung mit.</p><p>Transportiert wird Energie. Die Teilchen selbst schwingen nur um ihre Ruhelage und wandern nicht mit.</p>'),
    (r'Ich kann die Entstehung einer Welle an einem Beispiel Schritt für Schritt beschreiben.',
     r'Wie erzeugt die Membran eines Lautsprechers eine Schallwelle? Beschreibe drei Schritte und sage, wovon die Tonhöhe und wovon die Lautstärke abhängt.',
     r'<ol><li>Die Membran bewegt sich nach vorn und drückt die Luftteilchen vor ihr zusammen: Es entsteht eine Verdichtung.</li><li>Die Teilchen stossen gegen ihre Nachbarn, die Verdichtung läuft weiter. Bewegt sich die Membran zurück, folgt eine Verdünnung.</li><li>Schwingt die Membran weiter, folgen sich Verdichtungen und Verdünnungen in gleichen Abständen: eine Längswelle.</li></ol><p>Schwingt sie schneller, ist die Frequenz grösser und der Ton höher. Schwingt sie weiter aus, ist die Amplitude grösser und der Ton lauter.</p>'),
    (r'Ich kann ein Modell mit einer echten Welle vergleichen.',
     r'Im Stadion läuft «La Ola» durch die Reihen: Alle stehen kurz auf und setzen sich wieder. Was stimmt mit einer mechanischen Welle überein, was nicht?',
     r'<p><strong>Gleich:</strong> Jede Person bewegt sich nur auf und ab, die Störung läuft quer dazu durch die Reihen: wie bei einer Querwelle. Niemand wandert mit. Jede Person startet etwas später als ihre Nachbarin.</p><p><strong>Anders:</strong> Die Personen sind nicht durch Kräfte gekoppelt, sie reagieren auf das, was sie sehen. Jede bringt ihre eigene Energie auf, es wird keine weitergegeben. Das Tempo hängt von der Reaktion der Leute ab, nicht von einem Medium.</p>'),
   ]),

  # ── 6.1-4 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Elektromagnetische Wellen', P1 + '#19'), ('Elektromagnetisches Spektrum', P1 + '#20'), ('Atomare Emission und Laser', P1 + '#21')],
    leitprogramm=[('Kapitel 4', L1 + '#k4'), ('Kapitel 5', L1 + '#k5')],
    clips=[('Ein Spektrum, eine Geschwindigkeit', CL + 'p6-1-em-wellen'),
           ('Wie Licht entsteht', CL + 'p6-1-licht-entsteht'),
           ('Elektronensprung und Laser', CL + 'p6-1-anim-laser')],
    themenseite=[('Spektrum', T1 + '#spektrum'), ('Emission und Laser', T1 + '#emission'), ('Absorption', T1 + '#absorption')]),
   lernpfad=[('Lernpfad 6.1 Wellen', 'lernpfade/wellen.html#k-6-1-4')],
   uebergang=[('Aufgaben 4b und 4c', L1 + '#k4'), ('Aufgaben 5a bis 5c im Leitprogramm', L1 + '#k5')],
   automatisieren=[('Wellenbilder: einordnen', WZ + 'wellenbilder.html#aufgabe-einordnen'),
                   ('Einheitentrainer: nm bis km', ET + 'laenge:nm.um.mm.cm.m.km')],
   verknuepfen=[('Elektromagnetische Welle (3D)', SI + 'wellen-3d.html#emwelle'), ('Doppelspalt (3D)', SI + 'wellen-3d.html#doppelspalt')],
   stufen=[
    (r'Ich kann elektromagnetische Wellen beschreiben und die Bereiche des Spektrums ordnen.',
     r'Was schwingt in einer elektromagnetischen Welle, und wie schnell ist sie? Ordne nach steigender Frequenz: Ultraviolett, Radiowellen, Röntgenstrahlung, Infrarot, sichtbares Licht.',
     r'<p>Es schwingen elektrische und magnetische Felder, quer zur Ausbreitungsrichtung. Ein Medium braucht es nicht. Im Vakuum sind alle gleich schnell: \(c = 3.0 \cdot 10^8\;\text{m/s}\).</p><p>Nach steigender Frequenz: Radiowellen, Infrarot, sichtbares Licht, Ultraviolett, Röntgenstrahlung. Die Wellenlänge nimmt in derselben Reihenfolge ab.</p>'),
    (r'Ich kann zwischen Wellenlänge und Frequenz umrechnen und die Strahlung einordnen.',
     r'Ein Radiosender sendet mit \(100\;\text{MHz}\), ein grüner Laserpointer mit \(532\;\text{nm}\). Berechne die fehlende Grösse. Das Wievielfache ist die Frequenz des Lichts?',
     r'<p><strong>Ansatz:</strong> Wellengleichung \(c = \lambda \cdot f\) mit \(c = 3.0 \cdot 10^8\;\text{m/s}\).</p>\[ \lambda = \frac{c}{f} \]\[ \lambda = \frac{3.0 \cdot 10^8\;\text{m/s}}{100 \cdot 10^6\;\text{Hz}} = 3.0\;\text{m} \]\[ f = \frac{c}{\lambda} \]\[ f = \frac{3.0 \cdot 10^8\;\text{m/s}}{532 \cdot 10^{-9}\;\text{m}} = 5.6 \cdot 10^{14}\;\text{Hz} \]<p>Die Frequenz des Lichts ist rund \(5.6\) Millionen Mal so gross.</p>'),
    (r'Ich kann Emission und Absorption mit Energiestufen erklären.',
     r'Die Farbe einer Leuchtweste strahlt gelbgrün, wenn ultraviolettes Licht darauf fällt, das du selbst nicht siehst. Unter rotem Licht leuchtet sie nicht. Erkläre beides mit Energiestufen. Worin unterscheidet sich ihr Licht von dem eines Lasers?',
     r'<p>Ein Photon wird nur aufgenommen, wenn seine Energie ein Elektron auf eine höhere Stufe heben kann. Ultraviolettes Licht hat eine höhere Frequenz als sichtbares, seine Photonen haben mehr Energie, sie genügen. Das Elektron fällt in mehreren Schritten zurück. Einen Teil der Energie gibt der Farbstoff als Wärme ab, den Rest als Photon mit weniger Energie: gelbgrünes Licht.</p><p>Photonen von rotem Licht haben zu wenig Energie, um das Elektron anzuheben.</p><p>In der Weste fallen die Elektronen unabhängig voneinander zurück, das Licht geht in alle Richtungen. Im Laser löst ein Photon das nächste aus (stimulierte Emission). Alle schwingen im Gleichtakt und laufen in dieselbe Richtung.</p>'),
   ]),

  # ── 6.1-5 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Absorption und Treibhauseffekt', P1 + '#22')],
    leitprogramm=[('Kapitel 6', L1 + '#k6')],
    clips=[('Absorption nach Wellenlänge', CL + 'p6-1-lp-treibhaus'),
           ('Der Treibhausgas-Regler', CL + 'p6-1-anim-atmosphaere')],
    themenseite=[('Absorption und Treibhauseffekt', T1 + '#absorption')]),
   lernpfad=[('Lernpfad 6.1 Wellen', 'lernpfade/wellen.html#k-6-1-5')],
   uebergang=[('Aufgaben 6a bis 6c im Leitprogramm', L1 + '#k6')],
   automatisieren='Kein Trainer: Hier geht es ums Beschreiben und Begründen.',
   verknuepfen=[('Simulation zu den Treibhausgasen im Leitprogramm', L1 + '#k6')],
   stufen=[
    (r'Ich kann Sonnenstrahlung und Wärmestrahlung nach der Wellenlänge unterscheiden.',
     r'Bei welchen Wellenlängen strahlt die Sonne am stärksten, bei welchen die Erde? Nenne drei Treibhausgase und sage, welche der beiden Strahlungen sie aufnehmen.',
     r'<p>Die Sonne strahlt am stärksten um \(0.5\;\mu\text{m}\), im sichtbaren Licht. Die viel kühlere Erde strahlt um \(10\;\mu\text{m}\), im Infrarot.</p><p>Treibhausgase sind zum Beispiel Wasserdampf, Kohlendioxid und Methan. Sie lassen das sichtbare Licht durch und nehmen Teile der Wärmestrahlung auf.</p>'),
    (r'Ich kann den Treibhauseffekt mit der Absorption je Wellenlänge erklären.',
     r'Berechne die Frequenz von Strahlung mit \(0.50\;\mu\text{m}\) und mit \(10\;\mu\text{m}\). Erkläre dann, warum die Atmosphäre die eine hereinlässt, die andere aber zu einem grossen Teil nicht hinaus, und was daraus folgt.',
     r'<p><strong>Ansatz:</strong> \(f = \dfrac{c}{\lambda}\) mit \(c = 3.0 \cdot 10^8\;\text{m/s}\).</p>\[ f_1 = \frac{3.0 \cdot 10^8\;\text{m/s}}{0.50 \cdot 10^{-6}\;\text{m}} = 6.0 \cdot 10^{14}\;\text{Hz} \]\[ f_2 = \frac{3.0 \cdot 10^8\;\text{m/s}}{10 \cdot 10^{-6}\;\text{m}} = 3.0 \cdot 10^{13}\;\text{Hz} \]<p>Die Moleküle der Treibhausgase schwingen mit Frequenzen im Infrarot. Sie nehmen nur Strahlung auf, die dazu passt. Das sichtbare Licht hat eine \(20\)-mal höhere Frequenz und geht fast ungehindert durch.</p><p>Ein Teil der aufgenommenen Wärmestrahlung wird zum Boden zurückgestrahlt. Der Boden wird wärmer als ohne Atmosphäre: der Treibhauseffekt.</p>'),
    (r'Ich kann begründen, warum kleine Mengen eines Gases viel bewirken können.',
     r'Trockene Luft besteht zu rund \(99\;\%\) aus Stickstoff und Sauerstoff, nur etwa \(0.04\;\%\) sind Kohlendioxid. «So wenig kann doch nichts ausmachen.» Was antwortest du?',
     r'<p>Entscheidend ist nicht der Anteil, sondern wer die Wärmestrahlung aufnimmt. Stickstoff und Sauerstoff nehmen sie praktisch nicht auf, egal wie viel davon da ist.</p><p>Auf dem Weg durch viele Kilometer Atmosphäre trifft die Strahlung trotz des kleinen Anteils auf sehr viele CO₂-Moleküle. Ein paar Tropfen Tinte färben auch ein ganzes Glas Wasser, obwohl ihr Anteil winzig ist.</p><p>Zudem wirkt Kohlendioxid auch bei Wellenlängen, bei denen der Wasserdampf viel Strahlung durchlässt. Mehr davon heisst, dass noch weniger Wärmestrahlung direkt ins Universum gelangt.</p>'),
   ]),
 ]),

 dict(nr='6.2', titel='Elektrizität', seite=T2, kompetenzen=[

  # ── 6.2-1 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Elektrische Ladung', P2 + '#2')],
    leitprogramm=[('Kapitel 1', L2 + '#k1')],
    clips=[('Vom Elektron zum Ampere', CL + 'p6-2-lp-ladung'),
           ('Ladung, Strom und Spannung', CL + 'p6-2-strom-spannung')],
    themenseite=[('Elektrische Ladung', T2 + '#definition')]),
   lernpfad=[('Lernpfad 6.2 Elektrizität', 'lernpfade/elektrizitaet.html#k-6-2-1')],
   uebergang=[('Aufgaben 1a und 1c im Leitprogramm', L2 + '#k1')],
   automatisieren='Kein Trainer: Hier geht es ums Beschreiben. Rechnen kannst du mit den Aufgaben im Leitprogramm.',
   verknuepfen=[('Ladungen trennen (3D)', SI + 'ladungen-trennen-3d.html')],
   stufen=[
    (r'Ich kann sagen, woher elektrische Ladung kommt und in welcher Einheit man sie misst.',
     r'Welche Teilchen im Atom tragen Ladung? Warum ist ein Gegenstand meist neutral, und was geschieht, wenn er sich auflädt? In welcher Einheit misst man Ladung?',
     r'<p>Protonen im Kern sind positiv, Elektronen in der Hülle negativ geladen, beide gleich stark. Neutronen sind ungeladen. Ein Körper mit gleich vielen Protonen und Elektronen ist neutral.</p><p>Beim Aufladen wechseln Elektronen den Körper. Der eine hat danach zu viele (negativ), der andere zu wenige (positiv). Erzeugt oder vernichtet wird keine Ladung. Die Einheit ist das Coulomb (C).</p>'),
    (r'Ich kann mit der Elementarladung rechnen.',
     r'Ein Ballon trägt nach dem Reiben die Ladung \(Q = -3.2\;\text{nC}\). Hat er Elektronen zu viel oder zu wenig, und wie viele?',
     r'<p>Die Ladung ist negativ, also hat er Elektronen zu viel.</p><p><strong>Ansatz:</strong> Jede Ladung ist ein Vielfaches der Elementarladung.</p>\[ |Q| = n \cdot e \]\[ n = \frac{|Q|}{e} \]<p>Mit \(3.2\;\text{nC} = 3.2 \cdot 10^{-9}\;\text{C}\):</p>\[ n = \frac{3.2 \cdot 10^{-9}\;\text{C}}{1.602 \cdot 10^{-19}\;\text{C}} = 2.0 \cdot 10^{10} \]<p>Das sind \(20\) Milliarden Elektronen, und doch nur ein winziger Bruchteil aller Elektronen im Ballon.</p>'),
    (r'Ich kann mit Ladungen eine Beobachtung erklären, die zuerst überrascht.',
     r'Ein negativ geladener Ballon haftet an einer Wand, obwohl die Wand neutral ist. Wie ist das möglich?',
     r'<p>Neutral heisst nicht, dass keine Ladungen da sind, sondern gleich viele von beiden. Der Ballon stösst die Elektronen in der Wand ab. Sie können in der Wand nicht frei wandern, verschieben sich aber in jedem Molekül ein wenig vom Ballon weg.</p><p>Nahe beim Ballon überwiegt nun positive Ladung, etwas weiter weg negative. Weil die Coulomb-Kraft mit dem Abstand abnimmt, ist die Anziehung durch die näheren positiven Ladungen stärker als die Abstossung. Der Ballon haftet.</p>'),
   ]),

  # ── 6.2-2 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Stromstärke', P2 + '#3'), ('Spannung', P2 + '#4'), ('Leistung, Energie, Kosten', P2 + '#17')],
    leitprogramm=[('Kapitel 1', L2 + '#k1'), ('Kapitel 2', L2 + '#k2')],
    clips=[('Ladung, Strom und Spannung', CL + 'p6-2-strom-spannung'),
           ('Leistung und Energie', CL + 'p6-2-leistung-energie'),
           ('Strom wird nicht verbraucht', CL + 'p6-2-strom-verbraucht')],
    themenseite=[('Grundbegriffe', T2 + '#definition'), ('Leistung und Energie', T2 + '#leistung')]),
   lernpfad=[('Lernpfad 6.2 Elektrizität', 'lernpfade/elektrizitaet.html#k-6-2-2')],
   uebergang=[('Aufgaben 1b und 1d', L2 + '#k1'), ('Aufgaben 2a bis 2e im Leitprogramm', L2 + '#k2')],
   automatisieren=[('Einheitentrainer: Energie, Leistung und Zeit', ET + 'energie:J.kJ.Wh.kWh-leistung:W.kW-zeit:s.min.h'),
                   ('Schaltungen: Messgeräte anschliessen', WZ + 'schaltungen-zusammenfassen.html#aufgabe-messen')],
   verknuepfen=[('Was Strom bewirkt (3D)', SI + 'wirkungen-des-stroms-3d.html'), ('Motoren und Generatoren (3D)', SI + 'motoren-generatoren-3d.html')],
   verbindet=[('6.2-3', 'Widerstand eines Leiters')],
   stufen=[
    (r'Ich kann die fünf Grössen erklären und ihre Einheiten nennen.',
     r'Erkläre Ladung, Stromstärke, Spannung, Energie und Leistung in je einem Satz und nenne die Einheit.',
     r'<ul><li><strong>Ladung</strong> \(Q\) in Coulomb: wie viel Ladung vorhanden ist oder geflossen ist.</li><li><strong>Stromstärke</strong> \(I = \dfrac{Q}{t}\) in Ampere: Ladung, die pro Sekunde durch den Leiter fliesst.</li><li><strong>Spannung</strong> \(U = \dfrac{W}{Q}\) in Volt: Energie pro Ladung. Sie liegt zwischen zwei Punkten an.</li><li><strong>Leistung</strong> \(P = U \cdot I\) in Watt: Energie, die pro Sekunde umgesetzt wird.</li><li><strong>Energie</strong> \(E = P \cdot t\) in Joule oder Kilowattstunden: was insgesamt umgesetzt wird.</li></ul>'),
    (r'Ich kann Stromstärke, Ladung, Energie und Kosten eines Geräts berechnen.',
     r'Ein Haartrockner (\(1800\;\text{W}\)) läuft \(10\;\text{min}\) an \(230\;\text{V}\). Berechne die Stromstärke, die geflossene Ladung, die umgesetzte Energie in Kilowattstunden und die Kosten bei \(25\) Rappen pro Kilowattstunde.',
     r'<p><strong>Ansatz:</strong> Aus Leistung und Spannung folgt die Stromstärke.</p>\[ I = \frac{P}{U} \]\[ I = \frac{1800\;\text{W}}{230\;\text{V}} = 7.8\;\text{A} \]<p>Ladung mit \(t = 600\;\text{s}\):</p>\[ Q = I \cdot t = 7.83\;\text{A} \cdot 600\;\text{s} = 4.7 \cdot 10^3\;\text{C} \]<p>Energie mit \(1.8\;\text{kW}\) und \(\tfrac{1}{6}\;\text{h}\):</p>\[ E = P \cdot t = 1.8\;\text{kW} \cdot \tfrac{1}{6}\;\text{h} = 0.30\;\text{kWh} \]\[ 0.30\;\text{kWh} \cdot 25\;\tfrac{\text{Rp.}}{\text{kWh}} = 7.5\;\text{Rp.} \]'),
    (r'Ich kann mit Leistung, Spannung und Strom eine technische Lösung beurteilen.',
     r'Der Akku eines Elektroautos fasst \(60\;\text{kWh}\). Wie lange dauert eine volle Ladung an einer Steckdose mit \(2.3\;\text{kW}\), an einer Wandstation mit \(11\;\text{kW}\) und an einem Schnelllader mit \(150\;\text{kW}\) (konstante Leistung, keine Verluste)? Warum hat das Kabel des Schnellladers so dicke Leiter, und was hilft eine höhere Spannung? Rechne mit \(400\;\text{V}\).',
     r'<p><strong>Ansatz:</strong> \(E = P \cdot t\) nach der Zeit auflösen.</p>\[ t = \frac{E}{P} \]\[ \frac{60\;\text{kWh}}{2.3\;\text{kW}} = 26\;\text{h} \]\[ \frac{60\;\text{kWh}}{11\;\text{kW}} = 5.5\;\text{h} \]\[ \frac{60\;\text{kWh}}{150\;\text{kW}} = 0.40\;\text{h} = 24\;\text{min} \]<p>Stromstärke am Schnelllader:</p>\[ I = \frac{P}{U} = \frac{150\,000\;\text{W}}{400\;\text{V}} = 375\;\text{A} \]<p>Im Kabel wird \(P_{\text{V}} = R \cdot I^2\) zu Wärme. Bei so grossem Strom muss der Widerstand klein sein, also der Querschnitt gross. Mit \(800\;\text{V}\) halbiert sich der Strom bei gleicher Leistung, die Wärme im selben Kabel sinkt auf einen Viertel.</p>'),
   ]),

  # ── 6.2-3 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Widerstand eines Leiters', P2 + '#9'), ('Aufgabe: Verlängerungskabel', P2 + '#11')],
    leitprogramm=[('Kapitel 3', L2 + '#k3')],
    clips=[('Material, Länge, Querschnitt', CL + 'p6-2-leiterwiderstand'),
           ('Drahtwiderstand', CL + 'p6-2-anim-leiter')],
    themenseite=[('Widerstand eines Leiters', T2 + '#leiter'), ('Ohmsches Gesetz', T2 + '#ohm')]),
   lernpfad=[('Lernpfad 6.2 Elektrizität', 'lernpfade/elektrizitaet.html#k-6-2-3')],
   uebergang=[('Aufgaben 3a bis 3e im Leitprogramm', L2 + '#k3')],
   automatisieren=[('Formeln umstellen', WZ + 'formeln-umstellen.html#aufgabe-einsetzen'),
                   ('Einheitentrainer: Länge und Querschnitt', ET + 'laenge:mm.cm.m.km-flaeche:mm2.cm2.m2')],
   verknuepfen=[('Leiterwiderstand (3D)', SI + 'strom-3d.html#leiter')],
   verbindet=[('6.2-2', 'Spannung, Stromstärke und Leistung')],
   stufen=[
    (r'Ich kann vorhersagen, wie der Widerstand von Länge, Querschnitt und Material abhängt.',
     r'Wie ändert sich der Widerstand eines Kupferdrahts, wenn er doppelt so lang ist, den doppelten Querschnitt hat, den doppelten Durchmesser hat?',
     r'<p>Es gilt \(R = \dfrac{\rho \cdot l}{A}\). Doppelte Länge: doppelter Widerstand. Doppelter Querschnitt: halber Widerstand.</p><p>Doppelter Durchmesser bedeutet vierfachen Querschnitt, denn \(A = \dfrac{\pi \cdot d^2}{4}\). Der Widerstand sinkt auf einen Viertel.</p>'),
    (r'Ich kann den Widerstand eines Leiters berechnen.',
     r'Ein \(25\;\text{m}\) langes Verlängerungskabel hat Kupferadern (\(\rho = 0.017\;\Omega\,\text{mm}^2/\text{m}\)) mit \(1.5\;\text{mm}^2\) Querschnitt. Wie gross ist der Widerstand von Hin- und Rückleiter zusammen?',
     r'<p><strong>Ansatz:</strong> Der Strom fliesst hin und zurück, die Leiterlänge ist \(l = 2 \cdot 25\;\text{m} = 50\;\text{m}\).</p>\[ R = \frac{\rho \cdot l}{A} \]\[ R = \frac{0.017\;\Omega\,\text{mm}^2/\text{m} \cdot 50\;\text{m}}{1.5\;\text{mm}^2} \]\[ R = 0.57\;\Omega \]'),
    (r'Ich kann die Folgen des Leiterwiderstands berechnen und beurteilen.',
     r'Durch das Kabel aus Stufe 2 fliessen \(10\;\text{A}\). Wie viel Spannung fällt am Kabel ab, und wie viel Leistung wird darin zu Wärme? Was bringt ein Querschnitt von \(2.5\;\text{mm}^2\)? Warum soll man eine Kabelrolle ganz abwickeln?',
     r'<p><strong>Ansatz:</strong> ohmsches Gesetz und Leistung am Widerstand, mit \(R = 0.567\;\Omega\).</p>\[ U_{\text{V}} = R \cdot I = 0.567\;\Omega \cdot 10\;\text{A} = 5.7\;\text{V} \]\[ P_{\text{V}} = R \cdot I^2 = 0.567\;\Omega \cdot (10\;\text{A})^2 = 57\;\text{W} \]<p>Mit \(2.5\;\text{mm}^2\):</p>\[ R = \frac{0.017\;\Omega\,\text{mm}^2/\text{m} \cdot 50\;\text{m}}{2.5\;\text{mm}^2} = 0.34\;\Omega \]\[ P_{\text{V}} = 0.34\;\Omega \cdot (10\;\text{A})^2 = 34\;\text{W} \]<p>Der Verlust sinkt um \(40\;\%\). Auf der Rolle liegen die Windungen dicht aneinander und geben die Wärme kaum ab. Die Isolation kann schmelzen und das Kabel Feuer fangen.</p>'),
   ]),

  # ── 6.2-4 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Reihenschaltung', P2 + '#12'), ('Parallelschaltung', P2 + '#13'), ('Gemischte Schaltung', P2 + '#14')],
    leitprogramm=[('Kapitel 5', L2 + '#k5'), ('Kapitel 6', L2 + '#k6')],
    clips=[('Reihenschaltung', CL + 'p6-2-reihenschaltung'),
           ('Parallelschaltung', CL + 'p6-2-parallelschaltung'),
           ('Gemischte Schaltungen', CL + 'p6-2-gemischte-schaltungen')],
    themenseite=[('Reihe', T2 + '#reihe'), ('Parallel', T2 + '#parallel'), ('Gemischt', T2 + '#gemischt')]),
   lernpfad=[('Lernpfad 6.2 Elektrizität', 'lernpfade/elektrizitaet.html#k-6-2-4')],
   uebergang=[('Aufgaben 5a bis 5f', L2 + '#k5'), ('Aufgaben 6a bis 6d im Leitprogramm', L2 + '#k6')],
   automatisieren=[('Schaltungen: als Formel schreiben', WZ + 'schaltungen-zusammenfassen.html#aufgabe-formel'),
                   ('Schaltungen: Strom und Spannung berechnen', WZ + 'schaltungen-zusammenfassen.html#aufgabe-tabelle')],
   verknuepfen=[('Virtuelles Elektrolabor', SI + 'virtuelles-elektrolabor.html'), ('Spannung als Höhe (3D)', SI + 'strom-3d.html#hoehe')],
   stufen=[
    (r'Ich kann Reihen- und Parallelschaltung unterscheiden und ihr Verhalten vorhersagen.',
     r'Zwei gleiche Lämpchen werden an dieselbe Batterie angeschlossen, einmal in Reihe, einmal parallel. Wann leuchten sie heller? Was geschieht jeweils, wenn du eines herausdrehst?',
     r'<p>In Reihe teilt sich die Spannung, jedes Lämpchen bekommt nur die Hälfte. Parallel liegt an jedem die volle Spannung, sie leuchten heller. Die Batterie muss dafür mehr Strom liefern.</p><p>In Reihe unterbricht das Herausdrehen den einzigen Stromweg, auch das andere geht aus. Parallel leuchtet das andere unverändert weiter.</p>'),
    (r'Ich kann Gesamtwiderstand, Ströme und Spannungen in einfachen Schaltungen berechnen.',
     r'\(R_1 = 100\;\Omega\) und \(R_2 = 150\;\Omega\) liegen an \(12\;\text{V}\). Berechne für die Reihen- und für die Parallelschaltung den Gesamtwiderstand, den Gesamtstrom und die Teilspannungen bzw. Teilströme.',
     r'<p><strong>In Reihe, Ansatz:</strong> Die Widerstände addieren sich, der Strom ist überall gleich.</p>\[ R = R_1 + R_2 = 250\;\Omega \]\[ I = \frac{U}{R} = \frac{12\;\text{V}}{250\;\Omega} = 48\;\text{mA} \]\[ U_1 = R_1 \cdot I = 4.8\;\text{V} \]\[ U_2 = R_2 \cdot I = 7.2\;\text{V} \]<p><strong>Parallel, Ansatz:</strong> An beiden liegen \(12\;\text{V}\), die Kehrwerte addieren sich.</p>\[ \frac{1}{R} = \frac{1}{R_1} + \frac{1}{R_2} \quad\text{also}\quad R = 60\;\Omega \]\[ I_1 = \frac{12\;\text{V}}{100\;\Omega} = 120\;\text{mA} \]\[ I_2 = \frac{12\;\text{V}}{150\;\Omega} = 80\;\text{mA} \]\[ I = I_1 + I_2 = 200\;\text{mA} \]<p>Kontrolle: \(4.8\;\text{V} + 7.2\;\text{V} = 12\;\text{V}\) und \(\dfrac{12\;\text{V}}{60\;\Omega} = 200\;\text{mA}\).</p>'),
    (r'Ich kann eine gemischte Schaltung berechnen und die Wirkung einer Änderung vorhersagen.',
     r'An \(12\;\text{V}\) liegt \(R_1 = 20\;\Omega\) in Reihe mit einer Parallelschaltung aus \(R_2 = 60\;\Omega\) und \(R_3 = 30\;\Omega\). Berechne alle Ströme und Spannungen. Wie ändert sich der Strom durch \(R_2\), wenn \(R_3\) entfernt wird?',
     r'<p><strong>Ansatz:</strong> von innen nach aussen zusammenfassen.</p>\[ \frac{1}{R_{23}} = \frac{1}{60\;\Omega} + \frac{1}{30\;\Omega} \quad\text{also}\quad R_{23} = 20\;\Omega \]\[ R = R_1 + R_{23} = 40\;\Omega \]\[ I = \frac{U}{R} = \frac{12\;\text{V}}{40\;\Omega} = 0.30\;\text{A} \]<p>Zurückrechnen:</p>\[ U_1 = 20\;\Omega \cdot 0.30\;\text{A} = 6.0\;\text{V} \]\[ U_{23} = 12\;\text{V} - 6.0\;\text{V} = 6.0\;\text{V} \]\[ I_2 = \frac{6.0\;\text{V}}{60\;\Omega} = 0.10\;\text{A} \]\[ I_3 = \frac{6.0\;\text{V}}{30\;\Omega} = 0.20\;\text{A} \]<p>Ohne \(R_3\) liegen \(R_1\) und \(R_2\) in Reihe:</p>\[ I = \frac{12\;\text{V}}{20\;\Omega + 60\;\Omega} = 0.15\;\text{A} \]<p>Der Gesamtstrom sinkt von \(0.30\;\text{A}\) auf \(0.15\;\text{A}\), der Strom durch \(R_2\) steigt aber von \(0.10\;\text{A}\) auf \(0.15\;\text{A}\). An \(R_1\) fällt weniger Spannung ab, für \(R_2\) bleibt mehr.</p>'),
   ]),

  # ── 6.2-5 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Strom durch den Körper', P2 + '#20'), ('FI und Leitungsschutzschalter', P2 + '#21')],
    leitprogramm=[('Kapitel 7', L2 + '#k7')],
    clips=[('Was wovor schützt', CL + 'p6-2-schutz'),
           ('Der FI-Schutzschalter', CL + 'p6-2-fi-stromvergleich'),
           ('Stromschlag', CL + 'p6-2-anim-stromwirkung')],
    themenseite=[('Gefahren des elektrischen Stroms', T2 + '#gefahren')]),
   lernpfad=[('Lernpfad 6.2 Elektrizität', 'lernpfade/elektrizitaet.html#k-6-2-5')],
   uebergang=[('Aufgaben 7a bis 7g im Leitprogramm', L2 + '#k7')],
   automatisieren='Kein Trainer: Hier geht es ums Erkennen und Begründen.',
   verknuepfen=[('Gefahren und Schutz (3D)', SI + 'gefahren-und-schutz-3d.html'), ('Schutzleiter und FI (3D)', SI + 'strom-3d.html#schutz')],
   stufen=[
    (r'Ich kann die wichtigsten Gefahren und die passenden Schutzmassnahmen nennen.',
     r'Nenne zwei Arten, wie elektrischer Strom gefährlich wird, und ordne zu, wovor diese Einrichtungen schützen: Leitungsschutzschalter, Schutzleiter, FI-Schutzschalter, Schutzisolation.',
     r'<p>Strom durch den Körper kann Muskeln verkrampfen und das Herz aus dem Takt bringen. Zu grosser Strom in einer Leitung erhitzt sie und kann einen Brand auslösen.</p><ul><li><strong>Leitungsschutzschalter:</strong> schützt die Leitung vor Überlast und Kurzschluss.</li><li><strong>Schutzleiter:</strong> leitet den Strom ab, wenn ein Metallgehäuse unter Spannung gerät.</li><li><strong>FI-Schutzschalter:</strong> schützt Menschen, er schaltet ab, wenn Strom über einen falschen Weg abfliesst.</li><li><strong>Schutzisolation:</strong> verhindert die Berührung unter Spannung stehender Teile.</li></ul>'),
    (r'Ich kann einen Körperstrom berechnen, einordnen und sagen, welcher Schutz anspricht.',
     r'Jemand berührt barfuss auf nassem Boden ein defektes Gerät unter \(230\;\text{V}\). Der Körperwiderstand beträgt \(2.3\;\text{k}\Omega\). Wie gross ist der Strom, und wie gefährlich ist er? Löst der Leitungsschutzschalter (\(13\;\text{A}\)) aus? Und ein FI-Schutzschalter (\(30\;\text{mA}\))?',
     r'<p><strong>Ansatz:</strong> Stromstärke aus Spannung und Widerstand.</p>\[ I = \frac{U}{R_{\text{K}}} \]\[ I = \frac{230\;\text{V}}{2300\;\Omega} = 0.10\;\text{A} = 100\;\text{mA} \]<p>Schon ab \(10\;\text{mA}\) verkrampfen die Muskeln, über rund \(40\;\text{mA}\) droht Herzkammerflimmern: Lebensgefahr.</p><p>Der Leitungsschutzschalter löst nicht aus, \(0.10\;\text{A}\) liegt weit unter \(13\;\text{A}\). Der FI-Schutzschalter löst aus: Die \(100\;\text{mA}\) fliessen über die Erde zurück statt durch den Neutralleiter. Er schaltet in Bruchteilen einer Sekunde ab.</p>'),
    (r'Ich kann das Zusammenspiel der Schutzmassnahmen an einem Fehler erklären.',
     r'In einem Toaster mit Metallgehäuse löst sich der Aussenleiter und berührt das Gehäuse. Was geschieht, wenn der Schutzleiter angeschlossen ist (Widerstand der Fehlerschleife \(0.50\;\Omega\))? Was geschieht, wenn er fehlt? Welchen Unfall verhindert auch ein FI-Schutzschalter nicht?',
     r'<p><strong>Mit Schutzleiter:</strong> Der Strom fliesst über das Gehäuse und den Schutzleiter ab.</p>\[ I = \frac{U}{R} = \frac{230\;\text{V}}{0.50\;\Omega} = 460\;\text{A} \]<p>Das ist ein Kurzschluss, der Leitungsschutzschalter trennt sofort. Noch bevor jemand das Gehäuse anfasst, ist es spannungsfrei.</p><p><strong>Ohne Schutzleiter:</strong> Es geschieht zuerst nichts, das Gehäuse steht unmerklich unter \(230\;\text{V}\). Erst wer es berührt, schliesst den Stromkreis über den eigenen Körper. Dann rettet nur noch der FI-Schutzschalter.</p><p>Wer Aussenleiter und Neutralleiter zugleich anfasst und isoliert steht, ist für den FI ein gewöhnliches Gerät: Hin- und Rückstrom sind gleich, er löst nicht aus. Darum gilt vor jeder Arbeit: Spannung abschalten.</p>'),
   ]),
 ]),
]
