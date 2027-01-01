/* Gemischt üben über alle Kapitel eines Leitprogramms (seit 01.01.2027).
   Steht im Abschnitt «Gesamttest» als <div id="gemischt"></div><script src="gemischt.js"></script>.
   Kopiert jede Zufallsübung (.uebung[data-typ]) der Kapitel einmal; die Kopien übernimmt das Grundskript der Seite,
   das danach läuft und jede .uebung einrichtet. Gezeigt wird eine Aufgabe auf einmal, in zufälliger Reihenfolge und
   möglichst nie zweimal nacheinander aus demselben Kapitel. Was nicht beim ersten Versuch gelingt oder übersprungen wird,
   kommt am Schluss der Runde nochmals. Danach steht je Kapitel, wie viel beim ersten Versuch gelungen ist und welche
   Übungen nicht, mit Verweis zum Kapitel. Zweimal Übersprungenes zählt nicht. */
(function(){
  'use strict';
  var platz = document.getElementById('gemischt'); if (!platz) return;
  var vorlagen = Array.prototype.slice.call(document.querySelectorAll('section.kap .uebung[data-typ]'));
  if (vorlagen.length < 4) return;

  var stil = document.createElement('style');
  stil.textContent =
    '#gemischt{border:1.5px solid var(--linie,#ccc);border-radius:11px;background:var(--papier,#fff);padding:14px 18px 16px;margin:0 0 22px}' +
    '#gemischt h3{margin:0 0 4px;font-size:1.08rem}#gemischt p{margin:6px 0 10px}' +
    '#gemischt .gem-stand{font-family:var(--sans);font-size:.82rem;color:var(--tinte-2,#555);margin:10px 0 0}' +
    '#gemischt .ue-serie,#gemischt .ue-neu{display:none}#gemischt [hidden]{display:none!important}' +
    '#gemischt .gem-knopf{font-family:var(--sans);font-size:.86rem;font-weight:600;cursor:pointer;border-radius:999px;padding:7px 16px;min-height:36px;' +
    'border:1.5px solid var(--orange-rand,#b85c00);background:var(--orange-hell,#fdf1e3);color:var(--orange,#b85c00);margin:0 8px 6px 0}' +
    '#gemischt .gem-knopf.leise{background:none;border-color:var(--linie,#ccc);color:var(--tinte-2,#555);font-weight:400}' +
    '#gemischt .gem-liste{list-style:none;margin:8px 0 12px;padding:0}#gemischt .gem-liste li{margin:4px 0}' +
    '@media print{#gemischt{display:none}}';
  document.head.appendChild(stil);

  function neu(name, klasse, text){ var e = document.createElement(name); if (klasse) e.className = klasse; if (text) e.textContent = text; return e; }
  function knopf(text, leise, tun){ var k = neu('button', 'gem-knopf' + (leise ? ' leise' : ''), text); k.type = 'button'; k.addEventListener('click', tun); return k; }

  var kopf = neu('h3', '', '🔀 Gemischt üben'), wort = neu('p'), stand = neu('p', 'gem-stand'), feld = neu('div'), ende = neu('div'), leiste = neu('div');
  kopf.id = 'gemischt-titel'; platz.setAttribute('role', 'group'); platz.setAttribute('aria-labelledby', kopf.id);
  wort.textContent = 'Freiwillig, vor dem Gesamttest: Aufgaben aus allen Kapiteln durcheinander, wie im Test. ' +
    'Was nicht beim ersten Versuch gelingt oder du überspringst, kommt am Schluss nochmals. ' +
    'Rund 15 bis 25 Minuten, zusätzlich zur Zeit oben auf der Seite.';
  ende.setAttribute('aria-live', 'polite'); stand.setAttribute('aria-live', 'polite');
  [kopf, wort, leiste, stand, feld, ende].forEach(function(e){ platz.appendChild(e); });

  var karten = vorlagen.map(function(v){
    var box = v.cloneNode(true), kap = v.closest('section.kap'), h = kap.querySelector('h2'), m = kap.querySelector('.marker');
    box.hidden = true; box.setAttribute('data-gemischt', ''); feld.appendChild(box);
    return { box: box, titel: box.querySelector('.ue-titel').textContent.replace(/^[^A-Za-zÄÖÜäöü0-9]+/, '').trim(), kap: kap.id, name: (m ? m.textContent.trim() + ' · ' : '') + (h ? h.textContent.trim() : ''), erst: null };
  });
  var reihe = [], jetzt = null, offen = false, nr = 0, gesamt = 0, mehr = [], vorher = null, sprung = knopf('Überspringen', true, weiter);

  function mischen(a){ for (var i = a.length - 1; i > 0; i--){ var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  /* Gemischt heisst: Nachbarn aus verschiedenen Kapiteln. Genommen wird immer aus dem Kapitel mit den meisten übrigen Aufgaben, nie zweimal dasselbe. */
  function ordnen(a){
    var rest = mischen(a.slice()), aus = [], vor = null;
    while (rest.length){
      var zahl = {}; rest.forEach(function(k){ zahl[k.kap] = (zahl[k.kap] || 0) + 1; });
      var frei = rest.filter(function(k){ return k.kap !== vor; }); if (!frei.length) frei = rest;
      var viel = Math.max.apply(null, frei.map(function(k){ return zahl[k.kap]; }));
      var eng = viel * 2 > rest.length ? frei.filter(function(k){ return zahl[k.kap] === viel; }) : frei;
      var w = eng[Math.floor(Math.random() * eng.length)]; aus.push(w); rest.splice(rest.indexOf(w), 1); vor = w.kap;
    }
    return aus;
  }
  function start(wahl){
    vorher = karten.map(function(k){ return [k.erst, k.dabei]; }); wahl.forEach(function(k){ k.erst = null; }); karten.forEach(function(k){ k.box.hidden = true; k.dabei = wahl.indexOf(k) >= 0; });
    reihe = ordnen(wahl); nr = 0; gesamt = reihe.length; mehr = []; ende.textContent = ''; leiste.textContent = '';
    leiste.appendChild(sprung);
    leiste.appendChild(knopf('Runde beenden', true, schluss));
    weiter();
  }
  function weiter(){
    if (jetzt){ jetzt.box.hidden = true;
      if (jetzt.erst !== true && !jetzt.zweit){ jetzt.zweit = true; mehr.push(jetzt); } }
    if (!reihe.length && mehr.length){ reihe = mehr; mehr = []; nr = 0; gesamt = reihe.length; }
    jetzt = reihe.shift() || null;
    if (!jetzt){ schluss(); return; }
    nr++; offen = true; sprung.textContent = 'Überspringen'; jetzt.box.hidden = false; jetzt.box.querySelector('.ue-neu').click();
    stand.textContent = (jetzt.zweit ? 'Nochmals, mit neuen Zahlen: ' : 'Aufgabe ') + nr + ' von ' + gesamt;
  }
  function schluss(){
    if (jetzt) jetzt.box.hidden = true;
    jetzt = null; reihe = []; mehr = []; stand.textContent = ''; leiste.textContent = ''; ende.textContent = '';
    function getan(){ return karten.filter(function(k){ return k.dabei && k.erst !== null; }); }
    if (!getan().length && vorher) karten.forEach(function(k, i){ k.erst = vorher[i][0]; k.dabei = vorher[i][1]; });   // nichts gelöst: letzte Auswertung bleibt
    var gemacht = getan(), kaps = [];
    karten.forEach(function(k){ k.zweit = false; });
    if (gemacht.length){
      ende.appendChild(neu('p', '', 'Beim ersten Versuch richtig:'));
      var liste = neu('ul', 'gem-liste'), schwach = gemacht.filter(function(k){ return !k.erst; });
      gemacht.forEach(function(k){ if (kaps.indexOf(k.kap) < 0) kaps.push(k.kap); });
      karten.forEach(function(k){ if (kaps.indexOf(k.kap) < 0 || k.kap === liste.letzt) return; liste.letzt = k.kap;
        var da = gemacht.filter(function(x){ return x.kap === k.kap; }), gut = da.filter(function(x){ return x.erst; }).length, li = neu('li');
        li.appendChild(document.createTextNode(gut === da.length ? '✓ ' : '→ '));
        var a = neu('a', '', k.name); a.href = '#' + k.kap; li.appendChild(a);
        li.appendChild(document.createTextNode(': ' + gut + ' von ' + da.length + (gut < da.length ? ', nochmals ansehen: ' + da.filter(function(x){ return !x.erst; }).map(function(x){ return '«' + x.titel + '»'; }).join(', ') : '')));
        liste.appendChild(li); });
      ende.appendChild(liste);
      if (schwach.length) ende.appendChild(knopf('Nur das Schwierige nochmals (' + schwach.length + ')', false, function(){ start(schwach); }));
    }
    ende.appendChild(knopf(gemacht.length ? 'Neue Runde' : 'Runde mit ' + karten.length + ' Aufgaben starten', gemacht.length > 0, function(){ start(karten); }));
    if (gemacht.length && window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([ende]);   // Kapiteltitel mit Formeln
  }

  /* «Nächste» in der Rückmeldung gehört hier zur gemischten Reihe, nicht zur Übung: darum vor dem Grundskript abfangen. */
  feld.addEventListener('click', function(ev){
    if (ev.target.closest('.ue-weiter')){ ev.stopPropagation(); ev.preventDefault(); weiter();
      var f = jetzt && jetzt.box.querySelector('.ue-eingabe input, .ue-eingabe select'); if (f) f.focus({ preventScroll: true }); }
  }, true);
  karten.forEach(function(k){
    new MutationObserver(function(){
      var r = k.box.querySelector('.ue-rueck');
      if (k !== jetzt || !offen) return;
      if (r.classList.contains('falsch')){ if (k.erst === null) k.erst = false; sprung.textContent = 'Weiter'; }
      else if (r.classList.contains('richtig')){ if (k.erst === null) k.erst = true; offen = false; }
    }).observe(k.box.querySelector('.ue-rueck'), { attributes: true, attributeFilter: ['class'] });
  });
  /* Nach dem Einrichten: data-typ weg, damit Prüfskripte jede Übung nur einmal zählen. */
  document.addEventListener('DOMContentLoaded', function(){ karten.forEach(function(k){ k.box.removeAttribute('data-typ'); }); });
  /* Eintrag in der Kapitelliste, vor dem Gesamttest */
  var ziel = document.querySelector('.schiene a[href="#gesamttest"]');
  if (ziel && ziel.parentNode.tagName === 'LI'){
    var li = ziel.parentNode.cloneNode(true), a = li.querySelector('a'), sp = a.querySelectorAll('span');
    a.href = '#gemischt'; if (sp.length === 2){ sp[0].textContent = '↻'; sp[1].textContent = 'Gemischt üben'; }
    ziel.parentNode.parentNode.insertBefore(li, ziel.parentNode);
  }
  schluss();
})();
