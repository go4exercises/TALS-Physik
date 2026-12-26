"""Zuordnung der Kompetenzmatrix (kompetenzen.html) — gepflegt wird NUR hier.

Der Wortlaut der RLP-Kompetenzen steht nicht in dieser Datei: scripts/build-kompetenzen.py
liest ihn aus dem Block .rlp-kompetenzen der Themenseite (STYLEGUIDE §4.1). Hier steht je
Kompetenz, in der Reihenfolge des Blocks, das Material und die drei Stufen dieses Hauses.

Links sind (Text, Ziel). Ziele relativ zum Root, mit Anker; jeder Anker wird geprueft.
Spalten:  lernen         dict mit praesentation, leitprogramm, clips, themenseite
          automatisieren Liste von Links, oder ein Text, warum es nichts gibt
          verknuepfen    Liste von Links, oder (Text, Links) mit Begruendung
Die Spalte «Ueben» (Lernpfad) folgt mit der neuen Aufgabensammlung.
`uebergang` ist, was bis dahin zum Ueben dient.
Stufen: (Ich kann …, Aufgabe, Loesung) fuer 1 Verstehen, 2 Anwenden, 3 Uebertragen.
Zahlen vor dem Eintragen mit python3 nachrechnen.
"""

LP = 'leitprogramme/leitprogramm-energie.html'
TS = 'themen/p4-3-energie.html'
PR = 'praesentationen/energie.html'
CL = 'clips.html#clip-'

TEILGEBIETE = [
 dict(nr='4.3', titel='Energie', seite=TS, kompetenzen=[

  # ── 4.3-1 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Energie und ihre Formen', PR + '#5')],
    leitprogramm=[('Kapitel 1', LP + '#k1')],
    clips=[('Arbeit ist Kraft mal Weg', CL + 'p4-3-lp-arbeit'),
           ('Lage- und Bewegungsenergie', CL + 'p4-3-energieformen')],
    themenseite=[('Grundbegriffe', TS + '#definition')]),
   uebergang=[('Aufgabe 1a im Leitprogramm', LP + '#k1')],
   automatisieren=[('Energiebilanzen: Balken setzen', 'werkzeuge/energiebilanzen.html#aufgabe-balken'),
                   ('Einheitentrainer', 'werkzeuge/einheitentrainer.html#trainer')],
   verknuepfen=[('Bungee-Sprung', 'simulationen/bungee-sprung.html')],
   stufen=[
    (r'Ich kann sagen, was Energie ist, und die wesentlichen Energieformen nennen.',
     r'Was ist Energie? Und welche Energieform steckt vor allem im Wasser eines Stausees, in einem fahrenden Velo, in einem gespannten Bogen, in Benzin und in heissem Tee?',
     r'<p>Energie ist die Fähigkeit, Arbeit zu verrichten. Stausee: Lageenergie. Velo: Bewegungsenergie. Bogen: Spannenergie. Benzin: chemische Energie. Tee: Wärme (innere Energie).</p>'),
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
    praesentation=[('Goldene Regel', PR + '#2'), ('Arbeit als Fläche', PR + '#3')],
    leitprogramm=[('Kapitel 1', LP + '#k1')],
    clips=[('Warum Tragen keine Arbeit ist', CL + 'p4-3-arbeit'),
           ('Arbeit als Fläche', CL + 'p4-3-anim-arbeit-flaeche')],
    themenseite=[('Arbeit', TS + '#arbeit')]),
   uebergang=[('Aufgaben 1b bis 1d im Leitprogramm', LP + '#k1')],
   automatisieren=[('Formeln umstellen', 'werkzeuge/formeln-umstellen.html#aufgabe-einsetzen')],
   verknuepfen=[('Flaschenzug (3D)', 'simulationen/mechanik-3d.html#flaschenzug')],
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
    praesentation=[('Potentielle Energie', PR + '#6'), ('Kinetische Energie', PR + '#7'), ('Achterbahn', PR + '#10')],
    leitprogramm=[('Kapitel 2', LP + '#k2'), ('Kapitel 3', LP + '#k3')],
    clips=[('Die Summe bleibt', CL + 'p4-3-energieerhaltung'),
           ('Pendel mit Energiebalken', CL + 'p4-3-anim-pendel')],
    themenseite=[('Kinetische Energie', TS + '#kinetisch'), ('Energieerhaltung', TS + '#erhaltung')]),
   uebergang=[('Aufgaben 2a bis 3d im Leitprogramm', LP + '#k2')],
   automatisieren=[('Energiebilanzen: Mit der Bilanz rechnen', 'werkzeuge/energiebilanzen.html#aufgabe-rechnen'),
                   ('Was passiert, wenn …?', 'werkzeuge/was-passiert-wenn.html#aufgabe-faktor')],
   verknuepfen=[('Achterbahn (3D)', 'simulationen/mechanik-3d.html#achterbahn'),
                ('Bungee-Sprung', 'simulationen/bungee-sprung.html')],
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
    praesentation=[('Reibungsarbeit und Wärme', PR + '#13'), ('Lieferwagen am Berg', PR + '#15')],
    leitprogramm=[('Kapitel 4', LP + '#k4')],
    clips=[('Wohin die Energie geht', CL + 'p4-3-lp-reibung')],
    themenseite=[('Energieerhaltung', TS + '#erhaltung')]),
   uebergang=[('Aufgaben 4a bis 4d im Leitprogramm', LP + '#k4')],
   automatisieren=[('Energiebilanzen: Bilanz deuten', 'werkzeuge/energiebilanzen.html#aufgabe-deuten')],
   verknuepfen=[('Schiefe Ebene mit Reibung', 'simulationen/schiefe-ebene.html')],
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
    praesentation=[('Einstrahlung und Abstrahlung', PR + '#22')],
    leitprogramm=[('Kapitel 6', LP + '#k6')],
    clips=[('Die Bilanz der Erde', CL + 'p4-3-lp-erde')],
    themenseite=[('Energiebilanz der Erde', TS + '#strahlungsbilanz')]),
   uebergang=[('Aufgaben 6a bis 6d im Leitprogramm', LP + '#k6')],
   automatisieren='Kein Trainer: Hier geht es ums Beschreiben und Begründen.',
   verknuepfen=[('Simulation zur Erdbilanz im Leitprogramm', LP + '#k6')],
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
    praesentation=[('Leistung', PR + '#16'), ('Wirkungsgradkette', PR + '#19')],
    leitprogramm=[('Kapitel 5', LP + '#k5')],
    clips=[('Dieselbe Arbeit, kürzere Zeit', CL + 'p4-3-leistung'),
           ('Wirkungsgrad', CL + 'p5-2-wirkungsgrad')],
    themenseite=[('Leistung', TS + '#leistung'), ('Wirkungsgrad', TS + '#wirkungsgrad')]),
   uebergang=[('Aufgaben 5a bis 5d im Leitprogramm', LP + '#k5')],
   automatisieren=[('Einheitentrainer', 'werkzeuge/einheitentrainer.html#trainer'),
                   ('Formeln umstellen', 'werkzeuge/formeln-umstellen.html#aufgabe-einsetzen')],
   verknuepfen=[('Schweizer Stromnetz (3D)', 'simulationen/stromnetz-3d.html'),
                ('Flaschenzug (3D)', 'simulationen/mechanik-3d.html#flaschenzug')],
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
]
