"""Kompetenzmatrix, Lerngebiet 5 Thermodynamik. Aufbau und Regeln: scripts/kompetenzen_daten.py."""
CL, WZ, SI = 'clips.html#clip-', 'werkzeuge/', 'simulationen/'
ET = WZ + 'einheitentrainer.html#aufgabe-'          # Vorauswahl: Gruppe[:Einheit.Einheit][-Gruppe …]
PR = 'praesentationen/thermodynamik.html'
T1, L1 = 'themen/p5-1-temperatur.html', 'leitprogramme/leitprogramm-temperatur.html'
T2, L2 = 'themen/p5-2-waerme.html', 'leitprogramme/leitprogramm-waerme.html'
T3, L3 = 'themen/p5-3-waermeausdehnung.html', 'leitprogramme/leitprogramm-ausdehnung.html'

TEIL = [
 dict(nr='5.1', titel='Temperatur', seite=T1, kompetenzen=[

  # ── 5.1-1 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Temperatur und Teilchenbewegung', PR + '#2'), ('Aggregatzustände', PR + '#3')],
    leitprogramm=[('Kapitel 1', L1 + '#k1'), ('Kapitel 2', L1 + '#k2')],
    clips=[('Was sich bewegt, wenn es wärmer wird', CL + 'p5-1-teilchenbewegung'),
           ('Aggregatzustände', CL + 'p5-1-aggregatzustaende')],
    themenseite=[('Teilchengeschwindigkeit', T1 + '#teilchen'), ('Aggregatzustände', T1 + '#aggregat')]),
   lernpfad=[('Lernpfad 5.1 Temperatur', 'lernpfade/temperatur.html#k-5-1-1')],
   uebergang=[('Aufgaben 1a bis 1e', L1 + '#k1'), ('Aufgaben 2a bis 2e im Leitprogramm', L1 + '#k2')],
   automatisieren=[('Teilchenbilder: zuordnen', WZ + 'teilchenbilder.html#aufgabe-bilder'),
                   ('Teilchenbilder: Aussagen prüfen', WZ + 'teilchenbilder.html#aufgabe-aussagen')],
   verknuepfen=[('Temperaturausgleich', SI + 'temperaturausgleich.html'), ('Gas im Kolben (3D)', SI + 'waerme-3d.html#gas')],
   stufen=[
    (r'Ich kann die Temperatur mit der Teilchenbewegung erklären und die drei Aggregatzustände beschreiben.',
     r'Was ist in heissem Wasser anders als in kaltem, wenn man die Teilchen betrachtet? Wie sind die Teilchen in einem festen, einem flüssigen und einem gasförmigen Stoff angeordnet?',
     r'<p>In heissem Wasser bewegen sich die Teilchen im Mittel schneller. Die Temperatur ist ein Mass für ihre mittlere Bewegungsenergie. Die Teilchen selbst werden weder heisser noch grösser.</p><ul><li><strong>Fest:</strong> Sie sitzen an festen Plätzen und schwingen.</li><li><strong>Flüssig:</strong> Sie berühren sich noch, können sich aber aneinander vorbei verschieben.</li><li><strong>Gasförmig:</strong> Sie sind weit voneinander entfernt und fliegen frei umher.</li></ul>'),
    (r'Ich kann einen Übergang zwischen den Aggregatzuständen im Teilchenbild erklären.',
     r'Ein Eiswürfel von \(-10\;°\text{C}\) wird langsam erwärmt, bis er geschmolzen ist. Beschreibe, was die Teilchen dabei tun und was das Thermometer zeigt.',
     r'<p>Bis \(0\;°\text{C}\) schwingen die Teilchen immer heftiger um ihre Plätze, das Thermometer steigt.</p><p>Bei \(0\;°\text{C}\) schmilzt das Eis. Die zugeführte Energie löst nun die Teilchen aus ihren festen Plätzen, statt sie schneller zu machen. Darum bleibt die Temperatur stehen, bis alles geschmolzen ist. Erst danach steigt sie wieder.</p>'),
    (r'Ich kann Beobachtungen aus dem Alltag mit Teilchen begründen.',
     r'Nasse Wäsche trocknet auch bei \(15\;°\text{C}\), weit unter dem Siedepunkt. Wie ist das möglich, und warum wird die Wäsche dabei kühler als die Luft?',
     r'<p>Nicht alle Teilchen sind gleich schnell. Einige sind auch bei \(15\;°\text{C}\) schnell genug, um die Oberfläche zu verlassen. Das Wasser verdunstet.</p><p>Es gehen gerade die schnellsten. Die mittlere Bewegungsenergie der zurückbleibenden Teilchen ist kleiner, also sinkt die Temperatur. Aus demselben Grund kühlt Schweiss die Haut.</p>'),
   ]),

  # ── 5.1-2 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Celsius und Kelvin', PR + '#4'), ('Absoluter Nullpunkt', PR + '#5')],
    leitprogramm=[('Kapitel 3', L1 + '#k3')],
    clips=[('Zwei Skalen', CL + 'p5-1-lp-skalen'),
           ('Den absoluten Nullpunkt finden', CL + 'p5-1-anim-nullpunkt')],
    themenseite=[('Celsius und Kelvin', T1 + '#skalen'), ('Absoluter Nullpunkt', T1 + '#nullpunkt')]),
   lernpfad=[('Lernpfad 5.1 Temperatur', 'lernpfade/temperatur.html#k-5-1-2')],
   uebergang=[('Aufgaben 3a bis 3d im Leitprogramm', L1 + '#k3')],
   automatisieren=[('Teilchenbilder: Skalen', WZ + 'teilchenbilder.html#aufgabe-skalen')],
   verknuepfen=[('Simulation zum Gasthermometer im Leitprogramm', L1 + '#k3')],
   stufen=[
    (r'Ich kann sagen, wie die beiden Skalen festgelegt sind.',
     r'Woran ist die Celsius-Skala festgemacht, wo beginnt die Kelvin-Skala? Warum gibt es keine negativen Temperaturen in Kelvin?',
     r'<p>Die Celsius-Skala beruht auf zwei Fixpunkten des Wassers bei Normaldruck: Es schmilzt bei \(0\;°\text{C}\) und siedet bei \(100\;°\text{C}\). Dazwischen liegen hundert gleiche Schritte.</p><p>Die Kelvin-Skala beginnt am absoluten Nullpunkt bei \(-273.15\;°\text{C}\) und hat dieselbe Schrittweite. Dort ist die Teilchenbewegung am kleinsten, tiefer geht es nicht. Darum gibt es keine negativen Werte.</p>'),
    (r'Ich kann begründen, welche Skala zu welcher Anwendung passt.',
     r'Celsius oder Kelvin? Entscheide und begründe: Wetterbericht, Berechnung des Drucks in einem erwärmten Reifen, Fieberthermometer, Oberfläche eines Sterns.',
     r'<ul><li><strong>Wetterbericht:</strong> Celsius. Die Werte sind vertraut, und \(0\;°\text{C}\) zeigt, wann Wasser gefriert.</li><li><strong>Reifen:</strong> Kelvin. Der Druck eines Gases ist nur zur absoluten Temperatur proportional.</li><li><strong>Fieber:</strong> Celsius, es geht um kleine Unterschiede in einem vertrauten Bereich.</li><li><strong>Stern:</strong> Kelvin, üblich in der Forschung. Bei \(5800\;\text{K}\) macht der Unterschied von \(273\) wenig aus.</li></ul>'),
    (r'Ich kann aus Messwerten auf den absoluten Nullpunkt schliessen.',
     r'In einem starren, dichten Behälter misst du bei \(0\;°\text{C}\) einen Druck von \(1.00\;\text{bar}\), bei \(100\;°\text{C}\) einen von \(1.37\;\text{bar}\). Bei welcher Temperatur wäre der Druck null, wenn er sich gleichmässig weiter ändert? Warum trifft man den genauen Wert nicht ganz?',
     r'<p><strong>Ansatz:</strong> Der Druck ändert sich pro Grad um einen festen Betrag.</p>\[ \frac{\Delta p}{\Delta\vartheta} = \frac{1.37\;\text{bar} - 1.00\;\text{bar}}{100\;\text{K}} = 0.0037\;\frac{\text{bar}}{\text{K}} \]<p>Von \(0\;°\text{C}\) aus muss der Druck um \(1.00\;\text{bar}\) sinken:</p>\[ \Delta\vartheta = \frac{1.00\;\text{bar}}{0.0037\;\text{bar/K}} = 270\;\text{K} \]<p>Der Druck wäre bei rund \(-270\;°\text{C}\) null. Der genaue Wert ist \(-273.15\;°\text{C}\). Schon ein Messfehler von \(0.01\;\text{bar}\) verschiebt das Ergebnis um mehrere Grad. Zudem wird jedes echte Gas vorher flüssig, die Gerade ist dort nur eine gedachte Verlängerung.</p>'),
   ]),

  # ── 5.1-3 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Celsius und Kelvin', PR + '#4')],
    leitprogramm=[('Kapitel 4', L1 + '#k4')],
    clips=[('Wann die Umrechnung nötig ist', CL + 'p5-1-celsius-kelvin'),
           ('Doppelter Zahlenstrahl', CL + 'p5-1-anim-zahlenstrahl')],
    themenseite=[('Umrechnen', T1 + '#umrechnen')]),
   lernpfad=[('Lernpfad 5.1 Temperatur', 'lernpfade/temperatur.html#k-5-1-3')],
   uebergang=[('Aufgaben 4a bis 4d im Leitprogramm', L1 + '#k4')],
   automatisieren=[('Einheitentrainer: °C und K', ET + 'temperatur'),
                   ('Teilchenbilder: Skalen', WZ + 'teilchenbilder.html#aufgabe-skalen')],
   verknuepfen=[('Gasgesetz im Motor (3D)', SI + 'verbrennungsmotor-3d.html')],
   stufen=[
    (r'Ich kann erklären, was beim Umrechnen geschieht und was mit Differenzen ist.',
     r'Warum wird beim Umrechnen einer Temperatur \(273.15\) addiert, beim Umrechnen einer Temperaturdifferenz aber nicht?',
     r'<p>Die beiden Skalen haben gleich grosse Schritte, nur der Nullpunkt ist verschoben: \(T = \vartheta + 273.15\) (Zahlenwerte in K und °C).</p><p>Bei einer Differenz hebt sich die Verschiebung auf, sie steckt in beiden Werten. Eine Erwärmung um \(5\;°\text{C}\) ist eine Erwärmung um \(5\;\text{K}\).</p>'),
    (r'Ich kann Temperaturen in beide Richtungen umrechnen.',
     r'Rechne um: Tiefkühler \(-18\;°\text{C}\), Körper \(37\;°\text{C}\), flüssiger Stickstoff \(77\;\text{K}\), Keramikofen \(1200\;\text{K}\). Um wie viel Kelvin erwärmt sich eine Pizza, die vom Tiefkühler in ein Zimmer von \(22\;°\text{C}\) kommt?',
     r'<p><strong>Ansatz:</strong> \(T = \vartheta + 273.15\), umgekehrt \(\vartheta = T - 273.15\) (Zahlenwerte).</p>\[ -18 + 273.15 = 255.15 \quad\text{also}\quad 255\;\text{K} \]\[ 37 + 273.15 = 310.15 \quad\text{also}\quad 310\;\text{K} \]\[ 77 - 273.15 = -196.15 \quad\text{also}\quad -196\;°\text{C} \]\[ 1200 - 273.15 = 926.85 \quad\text{also}\quad 927\;°\text{C} \]<p>Differenz ohne Umrechnung: \(\Delta T = 22 - (-18) = 40\), also \(40\;\text{K}\).</p>'),
    (r'Ich kann prüfen, ob ein Vergleich von Temperaturen sinnvoll ist.',
     r'«Gestern waren es \(10\;°\text{C}\), heute \(20\;°\text{C}\). Es ist doppelt so warm.» Stimmt das? Bei welcher Temperatur in Grad Celsius wäre die absolute Temperatur wirklich doppelt so hoch wie gestern?',
     r'<p>Nein. Die Celsius-Skala hat einen willkürlichen Nullpunkt, Verhältnisse sind darauf sinnlos.</p><p><strong>Ansatz:</strong> Verhältnisse in Kelvin bilden.</p>\[ \frac{T_2}{T_1} = \frac{293.15\;\text{K}}{283.15\;\text{K}} = 1.035 \]<p>Die absolute Temperatur ist nur \(3.5\;\%\) höher. Doppelt so hoch wäre sie bei:</p>\[ T = 2 \cdot 283.15\;\text{K} = 566.3\;\text{K} \]\[ 566.3 - 273.15 = 293.15 \quad\text{also}\quad 293\;°\text{C} \]'),
   ]),
 ]),

 dict(nr='5.2', titel='Wärme', seite=T2, kompetenzen=[

  # ── 5.2-1 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Wärme und Wärmekapazität', PR + '#14')],
    leitprogramm=[('Kapitel 1', L2 + '#k1')],
    clips=[('Wärme ist nicht Temperatur', CL + 'p5-2-waerme-temperatur'),
           ('Wärmemenge', CL + 'p5-2-waermemenge')],
    themenseite=[('Grundbegriffe', T2 + '#definition'), ('Wärmemenge', T2 + '#waermemenge')]),
   lernpfad=[('Lernpfad 5.2 Wärme', 'lernpfade/waerme.html#k-5-2-1')],
   uebergang=[('Aufgaben 1a bis 1c im Leitprogramm', L2 + '#k1')],
   automatisieren=[('Teilchenbilder: Aussagen prüfen', WZ + 'teilchenbilder.html#aufgabe-aussagen'),
                   ('Einheitentrainer: Energie und Masse', ET + 'energie:J.kJ.MJ-masse:g.kg.t')],
   verknuepfen=[('Temperaturausgleich', SI + 'temperaturausgleich.html')],
   verbindet=[('5.2-2', 'Mit der spezifischen Wärmekapazität rechnen')],
   stufen=[
    (r'Ich kann Wärme und Temperatur auseinanderhalten.',
     r'Ein Funke einer Wunderkerze ist rund \(1000\;°\text{C}\) heiss und tut auf der Haut kaum weh. Ein Glas Wasser von \(70\;°\text{C}\) verbrüht dich. Wie passt das zusammen?',
     r'<p>Die Temperatur sagt, wie schnell sich die Teilchen im Mittel bewegen. Die Wärme ist die Energie, die wegen eines Temperaturunterschieds übertragen wird.</p><p>Der Funke hat eine hohe Temperatur, aber eine winzige Masse. Er kann nur wenig Wärme abgeben. Das Wasser hat eine viel grössere Masse und gibt trotz tieferer Temperatur viel mehr Wärme an die Haut ab.</p>'),
    (r'Ich kann eine Wärmeübertragung mit Teilchen beschreiben.',
     r'Ein Tee von \(80\;°\text{C}\) steht in einem Zimmer von \(20\;°\text{C}\). Beschreibe mit Teilchen, was geschieht und wann es aufhört. Warum sagt man nicht, der Tee «enthalte Wärme»?',
     r'<p>Die schnelleren Teilchen des Tees stossen gegen die langsameren der Tasse, diese gegen die Teilchen der Luft. Bei jedem Stoss geht im Mittel Bewegungsenergie vom Heissen zum Kalten über. Diese übertragene Energie ist die Wärme.</p><p>Es hört auf, wenn Tee, Tasse und Luft dieselbe Temperatur haben: thermisches Gleichgewicht. Die Stösse gehen weiter, übertragen im Mittel aber nichts mehr.</p><p>Im Tee steckt innere Energie. Wärme heisst sie nur, während sie übergeht.</p>'),
    (r'Ich kann den Zusammenhang zwischen Wärme und Temperaturänderung für verschiedene Stoffe vergleichen.',
     r'Je \(0.50\;\text{kg}\) Wasser und Eisen bekommen \(10\;\text{kJ}\) Wärme zugeführt (\(c_{\text{W}} = 4182\;\text{J/(kg·K)}\), \(c_{\text{Fe}} = 450\;\text{J/(kg·K)}\)). Um wie viel erwärmen sie sich? Was heisst das für «viel Wärme gleich hohe Temperatur»?',
     r'<p><strong>Ansatz:</strong> Wärmemenge nach der Temperaturänderung auflösen.</p>\[ Q = m \cdot c \cdot \Delta T \]\[ \Delta T = \frac{Q}{m \cdot c} \]<p>Mit \(10\;\text{kJ} = 10\,000\;\text{J}\):</p>\[ \Delta T_{\text{W}} = \frac{10\,000\;\text{J}}{0.50\;\text{kg} \cdot 4182\;\text{J/(kg·K)}} = 4.8\;\text{K} \]\[ \Delta T_{\text{Fe}} = \frac{10\,000\;\text{J}}{0.50\;\text{kg} \cdot 450\;\text{J/(kg·K)}} = 44\;\text{K} \]<p>Dieselbe Wärme erwärmt das Eisen rund neunmal stärker. Die Gleichung «viel Wärme gleich hohe Temperatur» ist falsch: Es kommt auf die Masse und den Stoff an.</p>'),
   ]),

  # ── 5.2-2 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Mischtemperatur', PR + '#15'), ('Aufgabe: Wasserkocher', PR + '#16'), ('Aufgabe: Eiswürfel im Eistee', PR + '#19')],
    leitprogramm=[('Kapitel 2', L2 + '#k2'), ('Kapitel 3', L2 + '#k3'), ('Kapitel 4', L2 + '#k4')],
    clips=[('Wärmebilanz', CL + 'p5-2-mischtemperatur'),
           ('Latente Wärme', CL + 'p5-2-latente-waerme'),
           ('Heizleistung und Zeit', CL + 'p5-2-heizleistung')],
    themenseite=[('Mischtemperatur', T2 + '#mischung'), ('Latente Wärme', T2 + '#heizkurve'), ('Wirkungsgrad', T2 + '#wirkungsgrad')]),
   lernpfad=[('Lernpfad 5.2 Wärme', 'lernpfade/waerme.html#k-5-2-2')],
   uebergang=[('Aufgaben 2a bis 2c', L2 + '#k2'), ('3b', L2 + '#k3'), ('4b im Leitprogramm', L2 + '#k4')],
   automatisieren=[('Temperaturverläufe: Mischtemperatur', WZ + 'temperaturverlaeufe.html#aufgabe-mischen'),
                   ('Einheitentrainer: Energie, Leistung und Zeit', ET + 'energie:J.kJ.MJ.kWh-leistung:W.kW-zeit:s.min.h')],
   verknuepfen=[('Eis im Getränk', SI + 'eis-im-getraenk.html'), ('Temperaturausgleich', SI + 'temperaturausgleich.html')],
   stufen=[
    (r'Ich kann die Begriffe der Wärmebilanz erklären.',
     r'Erkläre in je einem Satz: spezifische Wärmekapazität, latente Wärme, Wirkungsgrad. Was sagt die Wärmebilanz, und wann endet der Austausch?',
     r'<ul><li><strong>Spezifische Wärmekapazität</strong> \(c\): die Wärme, die \(1\;\text{kg}\) eines Stoffes um \(1\;\text{K}\) erwärmt.</li><li><strong>Latente Wärme:</strong> die Wärme, die beim Schmelzen oder Verdampfen aufgenommen wird, ohne dass die Temperatur steigt.</li><li><strong>Wirkungsgrad</strong> \(\eta\): der Anteil der zugeführten Energie, der als Nutzenergie ankommt.</li></ul><p>Die Wärmebilanz sagt: Ohne Verluste nimmt das Kalte genau so viel Wärme auf, wie das Warme abgibt. Der Austausch endet im thermischen Gleichgewicht, bei gleicher Temperatur.</p>'),
    (r'Ich kann eine Mischtemperatur und eine Heizdauer mit Wirkungsgrad berechnen.',
     r'a) \(0.20\;\text{kg}\) Kaffee von \(90\;°\text{C}\) und \(0.050\;\text{kg}\) Milch von \(5\;°\text{C}\) werden gemischt (beide mit \(c\) von Wasser, keine Verluste). Welche Temperatur stellt sich ein? b) Ein Wasserkocher (\(2000\;\text{W}\), \(\eta = 0.85\)) erwärmt \(1.0\;\text{l}\) Wasser von \(15\;°\text{C}\) auf \(100\;°\text{C}\). Wie lange dauert das?',
     r'<p><strong>a) Ansatz:</strong> abgegebene Wärme = aufgenommene Wärme.</p>\[ m_1 \cdot c \cdot (\vartheta_1 - \vartheta_{\text{M}}) = m_2 \cdot c \cdot (\vartheta_{\text{M}} - \vartheta_2) \]<p>\(c\) kürzt sich weg:</p>\[ \vartheta_{\text{M}} = \frac{m_1 \cdot \vartheta_1 + m_2 \cdot \vartheta_2}{m_1 + m_2} \]\[ \vartheta_{\text{M}} = \frac{0.20 \cdot 90 + 0.050 \cdot 5}{0.25}\;°\text{C} = 73\;°\text{C} \]<p><strong>b) Ansatz:</strong> Nur der Anteil \(\eta\) der elektrischen Energie erwärmt das Wasser, \(1.0\;\text{l}\) hat \(1.0\;\text{kg}\).</p>\[ \eta \cdot P \cdot t = m \cdot c \cdot \Delta T \]\[ t = \frac{m \cdot c \cdot \Delta T}{\eta \cdot P} \]\[ t = \frac{1.0\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 85\;\text{K}}{0.85 \cdot 2000\;\text{W}} \]\[ t = 209\;\text{s} \approx 3.5\;\text{min} \]'),
    (r'Ich kann eine Wärmebilanz mit Zustandsänderung aufstellen und deuten.',
     r'\(0.30\;\text{kg}\) eines Getränks (\(c\) wie Wasser) sollen von \(25\;°\text{C}\) auf \(5\;°\text{C}\) gekühlt werden. Wie viel Eis von \(0\;°\text{C}\) braucht es, wenn alles schmilzt und keine Wärme von aussen kommt (\(L_{\text{f}} = 334\;\text{kJ/kg}\))? Wie viel Wasser von \(0\;°\text{C}\) bräuchte es stattdessen?',
     r'<p><strong>Ansatz:</strong> Das Getränk gibt Wärme ab. Das Eis braucht sie zum Schmelzen und danach, um sich auf \(5\;°\text{C}\) zu erwärmen.</p>\[ m_{\text{G}} \cdot c \cdot \Delta T_{\text{G}} = m_{\text{E}} \cdot L_{\text{f}} + m_{\text{E}} \cdot c \cdot \Delta T_{\text{E}} \]<p>Linke Seite:</p>\[ 0.30\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 20\;\text{K} = 25\,092\;\text{J} \]<p>Pro Kilogramm Eis:</p>\[ 334\,000\;\text{J/kg} + 4182\;\text{J/(kg·K)} \cdot 5\;\text{K} = 354\,910\;\text{J/kg} \]\[ m_{\text{E}} = \frac{25\,092\;\text{J}}{354\,910\;\text{J/kg}} = 0.071\;\text{kg} \]<p>Mit Wasser von \(0\;°\text{C}\) fällt das Schmelzen weg:</p>\[ m = \frac{25\,092\;\text{J}}{4182\;\text{J/(kg·K)} \cdot 5\;\text{K}} = 1.2\;\text{kg} \]<p>\(71\;\text{g}\) Eis kühlen so stark wie \(1.2\;\text{kg}\) eiskaltes Wasser. Fast die ganze Kühlwirkung kommt vom Schmelzen.</p>'),
   ]),

  # ── 5.2-3 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Heizkurve und latente Wärme', PR + '#18')],
    leitprogramm=[('Kapitel 3', L2 + '#k3')],
    clips=[('Die Heizkurve', CL + 'p5-2-heizkurve'),
           ('Vom Eis zum Dampf', CL + 'p5-2-anim-heizkurve')],
    themenseite=[('Der Temperaturverlauf', T2 + '#heizkurve')]),
   lernpfad=[('Lernpfad 5.2 Wärme', 'lernpfade/waerme.html#k-5-2-3')],
   uebergang=[('Aufgaben 3a und 3c im Leitprogramm', L2 + '#k3')],
   automatisieren=[('Temperaturverläufe: zuordnen', WZ + 'temperaturverlaeufe.html#aufgabe-zuordnen'),
                   ('Temperaturverläufe: zeichnen', WZ + 'temperaturverlaeufe.html#aufgabe-zeichnen')],
   verknuepfen=[('Heizkurve (3D)', SI + 'waerme-3d.html#heizen'), ('Eis im Getränk', SI + 'eis-im-getraenk.html')],
   verbindet=[('5.2-2', 'Spezifische Wärmekapazität und latente Wärme'), ('4.3-6', 'Leistung')],
   stufen=[
    (r'Ich kann den Verlauf einer Heizkurve skizzieren und jeden Abschnitt benennen.',
     r'Eis von \(-10\;°\text{C}\) wird gleichmässig erwärmt, bis Dampf von \(110\;°\text{C}\) entstanden ist. Skizziere die Temperatur über der Zeit. Wie viele Abschnitte gibt es, und warum sind zwei davon waagrecht?',
     r'<p>Fünf Abschnitte: Eis erwärmen (steigend), schmelzen bei \(0\;°\text{C}\) (waagrecht), Wasser erwärmen (steigend), verdampfen bei \(100\;°\text{C}\) (waagrecht, am längsten), Dampf erwärmen (steigend).</p><p>Waagrecht ist die Kurve, weil die Energie dort die Bindungen zwischen den Teilchen löst und die Teilchen nicht schneller macht.</p>'),
    (r'Ich kann die Knickpunkte berechnen und das Diagramm massstäblich zeichnen.',
     r'\(0.50\;\text{kg}\) Eis von \(-20\;°\text{C}\) werden mit \(500\;\text{W}\) erwärmt, ohne Verluste (\(c_{\text{Eis}} = 2100\;\text{J/(kg·K)}\), \(L_{\text{f}} = 334\;\text{kJ/kg}\), \(c_{\text{W}} = 4182\;\text{J/(kg·K)}\)). Nach welchen Zeiten beginnt das Schmelzen, endet es, siedet das Wasser? Zeichne das Diagramm.',
     r'<p><strong>Ansatz:</strong> Für jeden Abschnitt ist die Zeit Wärme durch Leistung.</p>\[ t = \frac{Q}{P} \]<p>Eis erwärmen:</p>\[ t_1 = \frac{0.50\;\text{kg} \cdot 2100\;\text{J/(kg·K)} \cdot 20\;\text{K}}{500\;\text{W}} = 42\;\text{s} \]<p>Schmelzen:</p>\[ t_2 = \frac{0.50\;\text{kg} \cdot 334\,000\;\text{J/kg}}{500\;\text{W}} = 334\;\text{s} \]<p>Wasser erwärmen:</p>\[ t_3 = \frac{0.50\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 100\;\text{K}}{500\;\text{W}} = 418\;\text{s} \]<p>Die Punkte im Diagramm: \((0\;\text{s}\,|\,{-20}\;°\text{C})\), \((42\;\text{s}\,|\,0\;°\text{C})\), \((376\;\text{s}\,|\,0\;°\text{C})\), \((794\;\text{s}\,|\,100\;°\text{C})\), dazwischen Strecken.</p>'),
    (r'Ich kann aus einem Temperaturverlauf auf den Stoff schliessen.',
     r'Je \(0.20\;\text{kg}\) zweier fester Stoffe A und B werden mit \(100\;\text{W}\) erwärmt. In \(60\;\text{s}\) steigt A um \(40\;\text{K}\), B um \(20\;\text{K}\). Danach bleibt die Temperatur von A \(150\;\text{s}\) lang stehen, die von B \(300\;\text{s}\). Bestimme \(c\) und \(L_{\text{f}}\) beider Stoffe. Was verraten Steigung und Länge des Plateaus?',
     r'<p><strong>Ansatz:</strong> Zugeführte Wärme \(Q = P \cdot t\), im Anstieg \(Q = m \cdot c \cdot \Delta T\).</p>\[ c = \frac{P \cdot t}{m \cdot \Delta T} \]\[ c_{\text{A}} = \frac{100\;\text{W} \cdot 60\;\text{s}}{0.20\;\text{kg} \cdot 40\;\text{K}} = 750\;\text{J/(kg·K)} \]\[ c_{\text{B}} = \frac{100\;\text{W} \cdot 60\;\text{s}}{0.20\;\text{kg} \cdot 20\;\text{K}} = 1500\;\text{J/(kg·K)} \]<p>Auf dem Plateau ist \(Q = m \cdot L_{\text{f}}\):</p>\[ L_{\text{f,A}} = \frac{100\;\text{W} \cdot 150\;\text{s}}{0.20\;\text{kg}} = 75\;\text{kJ/kg} \]\[ L_{\text{f,B}} = \frac{100\;\text{W} \cdot 300\;\text{s}}{0.20\;\text{kg}} = 150\;\text{kJ/kg} \]<p>Bei gleicher Masse und Leistung gilt: Je steiler der Anstieg, desto kleiner die Wärmekapazität. Je länger das Plateau, desto grösser die latente Wärme.</p>'),
   ]),

  # ── 5.2-4 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Heizwert und Wirkungsgrad', PR + '#22')],
    leitprogramm=[('Kapitel 4', L2 + '#k4')],
    clips=[('Heizwert', CL + 'p5-2-heizwert'),
           ('Vom Brennstoff zur Wärme', CL + 'p5-2-lp-heizwert')],
    themenseite=[('Heizwert', T2 + '#definition'), ('Wirkungsgrad', T2 + '#wirkungsgrad')]),
   lernpfad=[('Lernpfad 5.2 Wärme', 'lernpfade/waerme.html#k-5-2-4')],
   uebergang=[('Aufgaben 4a und 4c im Leitprogramm', L2 + '#k4')],
   automatisieren=[('Einheitentrainer: MJ und kWh', ET + 'energie:kJ.MJ.kWh'),
                   ('Formeln umstellen', WZ + 'formeln-umstellen.html#aufgabe-einsetzen')],
   verknuepfen=[('Simulation zum Heizkessel im Leitprogramm', L2 + '#k4'), ('Gasgesetz im Motor (3D)', SI + 'verbrennungsmotor-3d.html')],
   verbindet=[('5.2-2', 'Wärmemenge berechnen'), ('5.2-5', 'Wärmepumpe')],
   stufen=[
    (r'Ich kann erklären, was der Heizwert angibt und welche Rolle der Wirkungsgrad spielt.',
     r'Heizöl hat den Heizwert \(H = 42.6\;\text{MJ/kg}\). Was bedeutet das? Warum kommt in den Heizkörpern weniger an, wenn der Kessel \(\eta = 0.90\) hat?',
     r'<p>Beim Verbrennen von \(1\;\text{kg}\) Heizöl werden \(42.6\;\text{MJ}\) als Wärme frei. Die Energie wird dabei nicht erzeugt, sondern aus chemischer Energie umgewandelt.</p><p>Der Wirkungsgrad \(0.90\) heisst: \(90\;\%\) davon gehen ins Heizwasser, das sind \(38.3\;\text{MJ}\). Die übrigen \(10\;\%\) verlassen das Haus als warmes Abgas oder wärmen den Heizraum.</p>'),
    (r'Ich kann die Nutzwärme aus Brennstoffmenge, Heizwert und Wirkungsgrad berechnen.',
     r'Ein Kessel (\(\eta = 0.85\)) verbrennt an einem Tag \(12\;\text{kg}\) Holzpellets (\(H = 17.0\;\text{MJ/kg}\)). Wie viel Nutzwärme liefert er, in Megajoule und in Kilowattstunden?',
     r'<p><strong>Ansatz:</strong> Zugeführte Energie mal Wirkungsgrad.</p>\[ Q_{\text{nutz}} = \eta \cdot m \cdot H \]\[ Q_{\text{nutz}} = 0.85 \cdot 12\;\text{kg} \cdot 17.0\;\text{MJ/kg} \]\[ Q_{\text{nutz}} = 173\;\text{MJ} \]<p>Mit \(1\;\text{kWh} = 3.6\;\text{MJ}\):</p>\[ Q_{\text{nutz}} = \frac{173.4\;\text{MJ}}{3.6\;\text{MJ/kWh}} = 48\;\text{kWh} \]'),
    (r'Ich kann den Brennstoffbedarf berechnen und mit einem anderen System vergleichen.',
     r'\(200\;\text{l}\) Wasser im Boiler sollen von \(10\;°\text{C}\) auf \(60\;°\text{C}\) erwärmt werden. Wie viele Liter Heizöl braucht es (\(H = 42.6\;\text{MJ/kg}\), \(0.84\;\text{kg/l}\), \(\eta = 0.90\))? Wie viele Kilowattstunden Strom bräuchte eine Wärmepumpe mit \(\text{COP} = 3.5\)?',
     r'<p><strong>Ansatz:</strong> Zuerst die Nutzwärme, dann durch Wirkungsgrad und Heizwert teilen.</p>\[ Q_{\text{nutz}} = m \cdot c \cdot \Delta T \]\[ Q_{\text{nutz}} = 200\;\text{kg} \cdot 4182\;\text{J/(kg·K)} \cdot 50\;\text{K} = 41.8\;\text{MJ} \]\[ m_{\text{Öl}} = \frac{Q_{\text{nutz}}}{\eta \cdot H} \]\[ m_{\text{Öl}} = \frac{41.8\;\text{MJ}}{0.90 \cdot 42.6\;\text{MJ/kg}} = 1.09\;\text{kg} \]\[ V = \frac{1.09\;\text{kg}}{0.84\;\text{kg/l}} = 1.3\;\text{l} \]<p>Die Nutzwärme beträgt \(\dfrac{41.8\;\text{MJ}}{3.6\;\text{MJ/kWh}} = 11.6\;\text{kWh}\). Die Wärmepumpe braucht dafür:</p>\[ E_{\text{el}} = \frac{Q_{\text{nutz}}}{\text{COP}} = \frac{11.6\;\text{kWh}}{3.5} = 3.3\;\text{kWh} \]<p>Den Rest holt sie aus der Umgebung.</p>'),
   ]),

  # ── 5.2-5 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Wärmepumpe', PR + '#23'), ('Energiesysteme im Vergleich', PR + '#24')],
    leitprogramm=[('Kapitel 5', L2 + '#k5')],
    clips=[('Energiequellen im Vergleich', CL + 'p5-2-energiequellen'),
           ('Die Wärmepumpe', CL + 'p5-2-waermepumpe')],
    themenseite=[('Wärmepumpe', T2 + '#waermepumpe'), ('Wirkungsgrad', T2 + '#wirkungsgrad')]),
   lernpfad=[('Lernpfad 5.2 Wärme', 'lernpfade/waerme.html#k-5-2-5')],
   uebergang=[('Aufgaben 5a bis 5c im Leitprogramm', L2 + '#k5')],
   automatisieren='Kein Trainer: Hier geht es ums Beschreiben und Vergleichen.',
   verknuepfen=[('Schweizer Stromnetz (3D)', SI + 'stromnetz-3d.html'), ('Wärmepumpe (3D)', SI + 'waermepumpe-3d.html')],
   verbindet=[('4.3-6', 'Wirkungsgrad')],
   stufen=[
    (r'Ich kann erneuerbare Quellen, nicht erneuerbare Quellen und Techniken unterscheiden.',
     r'Erneuerbare Quelle, nicht erneuerbare Quelle oder Technik? Ordne zu und begründe kurz: Wasserkraft, Windenergie, Solarenergie, Biogas, Kernenergie, Wärmepumpe, Wärme-Kraft-Kopplung.',
     r'<ul><li><strong>Erneuerbare Quellen:</strong> Wasserkraft, Wind, Sonne, Biogas. Ihre Energie fliesst laufend nach, letztlich von der Sonne.</li><li><strong>Nicht erneuerbare Quelle:</strong> Kernenergie. Uran ist ein Vorrat, der abnimmt. Beim Betrieb entsteht kaum Kohlendioxid, aber radioaktiver Abfall.</li><li><strong>Techniken, keine Quellen:</strong> Die Wärmepumpe hebt Umgebungswärme mit Strom auf Heiztemperatur. Die Wärme-Kraft-Kopplung nutzt die Abwärme der Stromerzeugung zum Heizen.</li></ul>'),
    (r'Ich kann das Potential einer Anlage abschätzen und ihre Grenzen nennen.',
     r'Auf ein Dach passen \(40\;\text{m}^2\) Solarmodule (\(\eta = 0.20\)). Die Sonne liefert \(1100\;\text{kWh}\) je Quadratmeter und Jahr. Reicht das für einen Haushalt mit \(4500\;\text{kWh}\) im Jahr? Und im Winterhalbjahr, wenn die Anlage \(30\;\%\) ihres Jahresertrags liefert, der Haushalt aber \(55\;\%\) seines Bedarfs hat?',
     r'<p><strong>Ansatz:</strong> Ertrag = Wirkungsgrad mal Fläche mal Sonnenenergie je Quadratmeter.</p>\[ E = \eta \cdot A \cdot 1100\;\text{kWh/m}^2 \]\[ E = 0.20 \cdot 40\;\text{m}^2 \cdot 1100\;\text{kWh/m}^2 = 8800\;\text{kWh} \]<p>Übers Jahr ist das fast das Doppelte des Bedarfs. Im Winterhalbjahr:</p>\[ 0.30 \cdot 8800\;\text{kWh} = 2640\;\text{kWh} \]\[ 0.55 \cdot 4500\;\text{kWh} = 2475\;\text{kWh} \]<p>In der Summe reicht es knapp. Nachts und an trüben Tagen liefert die Anlage aber nichts oder wenig. Ohne Speicher oder Netz geht es nicht.</p>'),
    (r'Ich kann Systeme zu einer Kette verbinden und sie begründet vergleichen.',
     r'Aus \(100\;\text{kWh}\) Erdgas soll möglichst viel Heizwärme werden. Vergleiche: a) ein Heizkessel mit \(\eta = 0.95\), b) ein Gaskraftwerk mit \(\eta = 0.58\), dessen Strom eine Wärmepumpe mit \(\text{COP} = 3.5\) antreibt, c) eine Wärme-Kraft-Kopplung mit \(35\;\%\) Strom und \(55\;\%\) Wärme, deren Strom dieselbe Wärmepumpe antreibt. Die Werte sind Annahmen. Was wäre noch besser?',
     r'<p><strong>Ansatz:</strong> Entlang der Kette multiplizieren.</p>\[ \text{a) } 0.95 \cdot 100\;\text{kWh} = 95\;\text{kWh} \]\[ \text{b) } 0.58 \cdot 3.5 \cdot 100\;\text{kWh} = 203\;\text{kWh} \]\[ \text{c) } 55\;\text{kWh} + 0.35 \cdot 3.5 \cdot 100\;\text{kWh} = 178\;\text{kWh} \]<p>Die Wege mit Wärmepumpe liefern rund doppelt so viel Heizwärme, weil sie Umgebungswärme dazunehmen. Alle drei verbrennen aber Erdgas und geben Kohlendioxid ab. Besser ist eine Wärmepumpe mit Strom aus Wasser, Wind oder Sonne. Der Strom muss dann vor allem im Winter verfügbar sein.</p>'),
   ]),

  # ── 5.2-6 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Leitung, Konvektion, Strahlung', PR + '#20')],
    leitprogramm=[('Kapitel 6', L2 + '#k6')],
    clips=[('Die drei Wege der Wärme', CL + 'p5-2-waermetransport'),
           ('Warum sich Metall kälter anfühlt', CL + 'p5-2-metall-holz')],
    themenseite=[('Wärmetransport', T2 + '#transport')]),
   lernpfad=[('Lernpfad 5.2 Wärme', 'lernpfade/waerme.html#k-5-2-6')],
   uebergang=[('Aufgaben 6a bis 6c im Leitprogramm', L2 + '#k6')],
   automatisieren='Kein Trainer: Hier geht es ums Unterscheiden und Begründen.',
   verknuepfen=[('Thermosflasche (3D)', SI + 'waerme-3d.html#thermos')],
   stufen=[
    (r'Ich kann die drei Formen des Wärmetransports beschreiben und erkennen.',
     r'Auf welchem Weg kommt die Wärme jeweils an: Der Griff einer Metallpfanne wird heiss, ein Föhn trocknet die Haare, die Sonne wärmt dein Gesicht?',
     r'<ul><li><strong>Pfannengriff:</strong> Wärmeleitung. Die Teilchen geben ihre Bewegungsenergie durch Stösse weiter, ohne selbst zu wandern.</li><li><strong>Föhn:</strong> Konvektion. Erwärmte Luft strömt und nimmt die Energie mit.</li><li><strong>Sonne:</strong> Wärmestrahlung. Sie braucht keinen Stoff und kommt durch den leeren Weltraum.</li></ul>'),
    (r'Ich kann erklären, wie eine Isolation gegen jeden der drei Wege wirkt.',
     r'Eine Thermosflasche hat eine doppelte Wand, dazwischen fast keine Luft, verspiegelte Innenflächen und einen Deckel aus Kunststoff. Welcher Teil hemmt welchen Wärmetransport?',
     r'<ul><li><strong>Vakuum zwischen den Wänden:</strong> verhindert Leitung und Konvektion, denn beide brauchen Teilchen.</li><li><strong>Verspiegelung:</strong> wirft die Wärmestrahlung zurück.</li><li><strong>Deckel:</strong> verhindert, dass warme Luft und Dampf nach oben entweichen (Konvektion). Kunststoff leitet Wärme schlecht.</li></ul><p>Ganz verhindern lässt sich der Verlust nicht. Über den Hals und den Deckel fliesst weiter etwas Wärme.</p>'),
    (r'Ich kann Fehlvorstellungen über Wärme und Kälte berichtigen.',
     r'Zwei gleiche Eiswürfel liegen bei \(25\;°\text{C}\) auf Holzbrettchen, einer offen, einer in Wolle eingewickelt. Welcher schmilzt schneller? Gibt eine Wolldecke Wärme ab?',
     r'<p>Der offene schmilzt schneller. Die Wolle gibt keine Wärme ab, sie hemmt den Transport. Zwischen ihren Fasern ist Luft eingeschlossen, die schlecht leitet und nicht strömen kann.</p><p>Beim Eiswürfel hemmt sie den Weg von der warmen Luft zum Eis, darum bleibt er länger kalt. Beim Menschen hemmt dieselbe Decke den Weg vom warmen Körper zur Luft, darum bleibt er warm. «Kälte» dringt nie ein, es fliesst immer Wärme vom Warmen zum Kalten.</p>'),
   ]),

  # ── 5.2-7 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Treibhauseffekt', PR + '#21')],
    leitprogramm=[('Kapitel 7', L2 + '#k7')],
    clips=[('Hinein als Licht, hinaus als Wärmestrahlung', CL + 'p5-2-treibhauseffekt'),
           ('Zwölf Wärmestrahlen', CL + 'p5-2-anim-treibhaus')],
    themenseite=[('Der Treibhauseffekt', T2 + '#treibhaus')]),
   lernpfad=[('Lernpfad 5.2 Wärme', 'lernpfade/waerme.html#k-5-2-7')],
   uebergang=[('Aufgaben 7a bis 7c im Leitprogramm', L2 + '#k7')],
   automatisieren='Kein Trainer: Hier geht es ums Beschreiben und Begründen.',
   verknuepfen=[('Simulation zur Atmosphäre im Leitprogramm', L2 + '#k7')],
   verbindet=[('6.1-4', 'Elektromagnetisches Spektrum')],
   stufen=[
    (r'Ich kann sagen, welche Strahlung die Atmosphäre durchlässt und welche nicht.',
     r'Die Sonne scheint auf den Boden, der Boden strahlt zurück. Worin unterscheiden sich die beiden Strahlungen, und wie gut kommen sie durch die Atmosphäre?',
     r'<p>Von der Sonne kommt vor allem sichtbares Licht und nahes Infrarot. Die Atmosphäre ist dafür weitgehend durchlässig.</p><p>Der Boden ist viel kühler. Er gibt unsichtbare Wärmestrahlung (Infrarot) mit viel grösserer Wellenlänge ab. Wasserdampf, Kohlendioxid und andere Treibhausgase nehmen einen grossen Teil davon auf.</p>'),
    (r'Ich kann den Treibhauseffekt Schritt für Schritt beschreiben.',
     r'Ohne Treibhausgase läge die mittlere Temperatur am Boden bei \(-18\;°\text{C}\), tatsächlich sind es rund \(15\;°\text{C}\). Erkläre in vier Schritten, wie es dazu kommt. Was ist der Unterschied zwischen dem natürlichen und dem verstärkten Treibhauseffekt?',
     r'<ol><li>Sonnenlicht dringt durch die Atmosphäre und erwärmt den Boden.</li><li>Der Boden gibt die Energie als Wärmestrahlung ab.</li><li>Treibhausgase nehmen einen grossen Teil davon auf und strahlen in alle Richtungen, auch zurück zum Boden.</li><li>Der Boden erhält Sonnenlicht und Gegenstrahlung. Er wird wärmer, bis wieder gleich viel Energie abgegeben wie aufgenommen wird.</li></ol><p>Der natürliche Effekt macht rund \(33\;\text{K}\) aus und ermöglicht Leben. Verstärkt wird er durch zusätzliches Kohlendioxid und Methan, vor allem aus fossilen Brennstoffen und Landwirtschaft.</p>'),
    (r'Ich kann verbreitete Verwechslungen aufklären.',
     r'«Durch das Ozonloch kommt mehr Sonne herein, darum wird die Erde wärmer.» Was wird hier verwechselt? Stelle es richtig.',
     r'<p>Es sind zwei verschiedene Vorgänge bei verschiedenen Wellenlängen.</p><p>Die Ozonschicht hält einen grossen Teil der kurzwelligen Ultraviolettstrahlung ab. Ist sie dünner, kommt mehr davon am Boden an. Das schadet vor allem Haut und Augen, für die Erwärmung ist es kaum von Bedeutung.</p><p>Die Erwärmung kommt nicht daher, dass mehr Sonnenlicht hereinkommt, sondern daher, dass weniger langwellige Wärmestrahlung hinauskommt. Ursache sind Treibhausgase wie Kohlendioxid und Methan.</p>'),
   ]),
 ]),

 dict(nr='5.3', titel='Wärmeausdehnung', seite=T3, kompetenzen=[

  # ── 5.3-1 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Längenausdehnung', PR + '#7'), ('Volumenausdehnung', PR + '#8'), ('Aufgabe: Brücke und Meeresspiegel', PR + '#10')],
    leitprogramm=[('Kapitel 1', L3 + '#k1'), ('Kapitel 2', L3 + '#k2'), ('Kapitel 3', L3 + '#k3')],
    clips=[('Von der Länge zum Volumen', CL + 'p5-3-ausdehnung-feststoffe'),
           ('Warum Flüssigkeiten stärker zulegen', CL + 'p5-3-ausdehnung-fluessigkeiten'),
           ('Meeresspiegelanstieg', CL + 'p5-3-meeresspiegel')],
    themenseite=[('Längenausdehnung', T3 + '#laenge'), ('Volumenausdehnung', T3 + '#volumen'), ('Meeresspiegel', T3 + '#meeresspiegel')]),
   lernpfad=[('Lernpfad 5.3 Wärmeausdehnung', 'lernpfade/ausdehnung.html#k-5-3-1')],
   uebergang=[('Aufgaben 1a bis 1d', L3 + '#k1'), ('2a bis 2c', L3 + '#k2'), ('3b im Leitprogramm', L3 + '#k3')],
   automatisieren=[('Ausdehnung und Gase: Ausdehnung berechnen', WZ + 'ausdehnung-und-gase.html#aufgabe-ausdehnung'),
                   ('Einheitentrainer: Länge und Volumen', ET + 'laenge:mm.cm.m.km-volumen:cm3.ml.l.dm3.m3')],
   verknuepfen=[('Brücke und Kugel im Ring (3D)', SI + 'waerme-3d.html#bruecke')],
   stufen=[
    (r'Ich kann erklären, warum sich Stoffe beim Erwärmen ausdehnen und wovon die Ausdehnung abhängt.',
     r'Warum wird ein Metallstab beim Erwärmen länger? Wie ändert sich die Verlängerung, wenn der Stab doppelt so lang ist, wenn er doppelt so stark erwärmt wird, wenn er doppelt so dick ist?',
     r'<p>Die Teilchen schwingen heftiger und brauchen im Mittel mehr Abstand. Die Teilchen selbst werden nicht grösser.</p><p>Es gilt \(\Delta l = \alpha \cdot l_0 \cdot \Delta T\). Doppelte Länge und doppelte Erwärmung verdoppeln die Verlängerung je. Die Dicke spielt keine Rolle.</p>'),
    (r'Ich kann Längen- und Volumenausdehnung berechnen.',
     r'a) Eine \(3.0\;\text{m}\) lange Fassadenplatte aus Aluminium (\(\alpha = 23.8 \cdot 10^{-6}\;\text{K}^{-1}\)) erwärmt sich von \(-10\;°\text{C}\) auf \(60\;°\text{C}\). Wie viel Spielraum braucht sie? b) Um wie viel wächst das Volumen von \(50\;\text{l}\) Ethanol (\(\gamma = 1.10 \cdot 10^{-3}\;\text{K}^{-1}\)) bei einer Erwärmung um \(20\;\text{K}\)?',
     r'<p><strong>a) Ansatz:</strong> Längenausdehnung mit \(\Delta T = 70\;\text{K}\).</p>\[ \Delta l = \alpha \cdot l_0 \cdot \Delta T \]\[ \Delta l = 23.8 \cdot 10^{-6}\;\text{K}^{-1} \cdot 3000\;\text{mm} \cdot 70\;\text{K} \]\[ \Delta l = 5.0\;\text{mm} \]<p><strong>b) Ansatz:</strong> Volumenausdehnung.</p>\[ \Delta V = \gamma \cdot V_0 \cdot \Delta T \]\[ \Delta V = 1.10 \cdot 10^{-3}\;\text{K}^{-1} \cdot 50\;\text{l} \cdot 20\;\text{K} \]\[ \Delta V = 1.1\;\text{l} \]'),
    (r'Ich kann den Meeresspiegelanstieg abschätzen und die Annahmen beurteilen.',
     r'Die obersten \(700\;\text{m}\) des Meeres erwärmen sich um \(1.0\;\text{K}\) (\(\gamma = 0.21 \cdot 10^{-3}\;\text{K}^{-1}\)). Um wie viel steigt der Meeresspiegel allein durch die Ausdehnung? Nenne zwei Punkte, in denen das Modell vereinfacht.',
     r'<p><strong>Ansatz:</strong> Das Wasser kann nur nach oben ausweichen, die Grundfläche \(A\) bleibt gleich und kürzt sich weg.</p>\[ A \cdot \Delta h = \gamma \cdot A \cdot h_0 \cdot \Delta T \]\[ \Delta h = \gamma \cdot h_0 \cdot \Delta T \]\[ \Delta h = 0.21 \cdot 10^{-3}\;\text{K}^{-1} \cdot 700\;\text{m} \cdot 1.0\;\text{K} \]\[ \Delta h = 0.15\;\text{m} \]<p>Vereinfacht ist zum Beispiel: \(\gamma\) hängt von der Temperatur ab und ist in kaltem Wasser kleiner. Das Meer erwärmt sich nicht überall gleich. Schmelzendes Eis von Land kommt dazu, schwimmendes Meereis dagegen ändert den Spiegel fast nicht.</p>'),
   ]),

  # ── 5.3-2 ────────────────────────────────────────────────────
  dict(
   lernen=dict(
    praesentation=[('Gasgesetz im Kolben', PR + '#11'), ('Drei Spezialfälle im Diagramm', PR + '#12')],
    leitprogramm=[('Kapitel 4', L3 + '#k4'), ('Kapitel 5', L3 + '#k5')],
    clips=[('Der Zustand eines Gases', CL + 'p5-3-gas-zustand'),
           ('Die allgemeine Gasgleichung', CL + 'p5-3-gas-gleichung'),
           ('Hyperbel und Ursprungsgerade', CL + 'p5-3-anim-gasgesetze')],
    themenseite=[('Das ideale Gasgesetz', T3 + '#gasgesetz'), ('Diagramme', T3 + '#diagramme')]),
   lernpfad=[('Lernpfad 5.3 Wärmeausdehnung', 'lernpfade/ausdehnung.html#k-5-3-2')],
   uebergang=[('Aufgaben 4a bis 4d', L3 + '#k4'), ('Aufgaben 5a bis 5d im Leitprogramm', L3 + '#k5')],
   automatisieren=[('Ausdehnung und Gase: Zustände berechnen', WZ + 'ausdehnung-und-gase.html#aufgabe-rechnen'),
                   ('Ausdehnung und Gase: Diagramme zuordnen', WZ + 'ausdehnung-und-gase.html#aufgabe-zuordnen'),
                   ('Einheitentrainer: Druck, Temperatur', ET + 'druck:Pa.hPa.kPa.bar-temperatur')],
   verknuepfen=[('Wetterballon', SI + 'wetterballon.html'), ('Gasgesetz im Motor (3D)', SI + 'verbrennungsmotor-3d.html')],
   verbindet=[('5.1-3', 'In Kelvin umrechnen')],
   stufen=[
    (r'Ich kann das Modell des idealen Gases beschreiben und vorhersagen, wie sich ein Gas verhält.',
     r'Was stellt man sich unter einem idealen Gas vor? Sage voraus, was mit dem Druck geschieht: Das Volumen wird bei gleicher Temperatur halbiert. Oder das Gas wird im starren Behälter erwärmt.',
     r'<p>Die Teilchen sind so klein, dass ihr eigenes Volumen nicht zählt, und sie ziehen sich nicht an. Sie stossen nur untereinander und gegen die Wände. Diese Stösse sind der Druck.</p><p>Halbes Volumen bei gleicher Temperatur: Die Teilchen treffen doppelt so oft auf jede Fläche, der Druck verdoppelt sich. Erwärmen im starren Behälter: Die Teilchen stossen heftiger und öfter, der Druck steigt proportional zur Temperatur in Kelvin.</p>'),
    (r'Ich kann Druck, Volumen und Temperatur eines Gases nach einer Änderung berechnen.',
     r'Ein geschlossener Stahlbehälter enthält Luft mit \(8.0\;\text{bar}\) (absoluter Druck) bei \(15\;°\text{C}\). In der Sonne erwärmt er sich auf \(55\;°\text{C}\). Wie gross wird der Druck?',
     r'<p><strong>Ansatz:</strong> allgemeine Gasgleichung. Das Volumen bleibt gleich und kürzt sich weg.</p>\[ \frac{p_1 \cdot V_1}{T_1} = \frac{p_2 \cdot V_2}{T_2} \quad\text{mit}\quad V_1 = V_2 \]\[ p_2 = p_1 \cdot \frac{T_2}{T_1} \]<p>In Kelvin: \(T_1 = 288.15\;\text{K}\), \(T_2 = 328.15\;\text{K}\).</p>\[ p_2 = 8.0\;\text{bar} \cdot \frac{328.15\;\text{K}}{288.15\;\text{K}} = 9.1\;\text{bar} \]<p>Wer mit Grad Celsius rechnet, erhält \(29\;\text{bar}\) und liegt weit daneben.</p>'),
    (r'Ich kann eine Änderung mit drei Grössen berechnen und sagen, welcher Einfluss überwiegt.',
     r'Ein Wetterballon enthält am Boden \(3.0\;\text{m}^3\) Helium bei \(950\;\text{hPa}\) und \(15\;°\text{C}\). In \(10\;\text{km}\) Höhe sind es \(265\;\text{hPa}\) und \(-50\;°\text{C}\). Wie gross ist sein Volumen dort (die Hülle gibt frei nach)? Welcher Einfluss überwiegt?',
     r'<p><strong>Ansatz:</strong> allgemeine Gasgleichung nach \(V_2\) auflösen.</p>\[ \frac{p_1 \cdot V_1}{T_1} = \frac{p_2 \cdot V_2}{T_2} \]\[ V_2 = V_1 \cdot \frac{p_1}{p_2} \cdot \frac{T_2}{T_1} \]<p>In Kelvin: \(T_1 = 288.15\;\text{K}\), \(T_2 = 223.15\;\text{K}\).</p>\[ V_2 = 3.0\;\text{m}^3 \cdot \frac{950\;\text{hPa}}{265\;\text{hPa}} \cdot \frac{223.15\;\text{K}}{288.15\;\text{K}} \]\[ V_2 = 3.0\;\text{m}^3 \cdot 3.58 \cdot 0.774 = 8.3\;\text{m}^3 \]<p>Der sinkende Druck vergrössert das Volumen auf das \(3.6\)-Fache, die Kälte verkleinert es nur auf \(77\;\%\) davon. Der Druck überwiegt, darum platzt ein Wetterballon am Ende.</p>'),
   ]),
 ]),
]
