"""Baut simulationen/*-3d.html aus den elf Originalen (extern gebaut, minifiziert, mit three.js).

Aufruf:  python3 scripts/sim3d/bauen.py ORDNER [name …]      ORDNER = entpackte Originale BM2_Physik_*.html
Danach:  python3 scripts/build-seo.py · python3 scripts/build-suchindex.py · node scripts/verify_sim_3d.js

         python3 scripts/sim3d/bauen.py --heim                   Home-Knopf in die bestehenden Seiten nachtragen (ohne Originale)

Die Originale liegen beim Auftraggeber, nicht im Repo. Korrekturen stehen je Seite in patch_<name>.py als Liste
P = [(alt, neu), (alt, neu, anzahl) …]; jede Stelle muss genau so oft vorkommen, sonst bricht der Bau ab.
So lässt sich eine neue Fassung des Originals mit denselben Korrekturen wieder einbauen.
"""
import re,sys,importlib.util,os
H=os.path.dirname(os.path.abspath(__file__)); SRC=sys.argv[1].rstrip('/')+'/BM2_Physik_' if len(sys.argv)>1 and sys.argv[1]!='--heim' else ''; ZIEL=os.path.normpath(H+'/../../simulationen')+'/'
SEO='<!-- SEO:ANFANG — generiert von scripts/build-seo.py, nicht von Hand ändern -->\n<!-- SEO:ENDE -->'
FUSS='<!-- FUSS:ANFANG — generiert von scripts/build-seo.py, nicht von Hand ändern -->\n<!-- FUSS:ENDE -->'
K,D,E,S,H4='p4-1-kinematik','p4-2-dynamik','p4-3-energie','p4-4-statik','p4-5-hydrostatik'
T,W,A='p5-1-temperatur','p5-2-waerme','p5-3-waermeausdehnung'
L,X,Z='p6-1-wellen','p6-1a-wellenexperimente','p6-2-elektrizitaet'
N={K:'4.1 Kinematik',D:'4.2 Dynamik',E:'4.3 Energie',S:'4.4 Statik',H4:'4.5 Hydrostatik',T:'5.1 Temperatur',W:'5.2 Wärme',A:'5.3 Wärmeausdehnung',L:'6.1 Wellen',X:'6.1a Wellenexperimente',Z:'6.2 Elektrizität'}
# name: (Quelle, Titel, [je Modell (Name, Seite, Anker, Abschnitt)])
SEITEN={
'mechanik-3d':('Mechanik_Simulationen_3D_v1','Mechanik zum Anfassen',[
  ('Wurf',K,'wurfparabel','Schiefer Wurf'),('Luftkissenbahn',D,'grundgesetz','Das Grundgesetz'),('Kettenkarussell',D,'kreisbewegung','Kreisbewegung'),
  ('Achterbahn',E,'erhaltung','Energieerhaltung'),('Flaschenzug',E,'arbeit','Arbeit'),('Hebebühne',H4,'pascal','Prinzip von Pascal')]),
'waerme-3d':('Thermodynamik_Simulationen_3D_v2','Wärme zum Anfassen',[
  ('Gaszylinder',A,'gasgesetz','Gasgesetz'),('Eis und Dampf',W,'heizkurve','Temperaturverlauf'),('Thermosflasche',W,'transport','Wärmetransport'),
  ('Viertaktmotor',W,'wirkungsgrad','Wirkungsgrad'),('Wärmepumpe',W,'waermepumpe','Wärmepumpe'),('Dehnungsfuge',A,'laenge','Längenausdehnung')]),
'wellen-3d':('Wellen_Simulationen_3D_v2','Wellen zum Anfassen',[
  ('Wellenmaschine',X,'reflexion','Reflexion und stehende Wellen'),('Lautsprecher',L,'typen','Transversal- und Longitudinalwellen'),('Doppelspalt',X,'superposition','Superposition'),
  ('Elektromagnetische Welle',L,'spektrum','Das elektromagnetische Spektrum')]),
'strom-3d':('Elektrizitaet_Simulationen_3D_v2','Strom zum Anfassen',[
  ('Strom im Draht',Z,'leiter','Der Widerstand eines Leiters'),('Schaltungen',Z,'reihe','Reihenschaltung'),('Schutz im Haushalt',Z,'gefahren','Gefahren des elektrischen Stroms')]),
'motoren-generatoren-3d':('Elektrizitaet_Motoren-Generatoren_3D_v2','Elektromotoren und Generatoren im Alltag',[('alle',Z,'leistung','Leistung und Energie')]),
'ladungen-trennen-3d':('Elektrizitaet_Ladungen-trennen_3D_v1','Ladungen trennen',[('alle',Z,'definition','Grundbegriffe')]),
'wirkungen-des-stroms-3d':('Elektrizitaet_Was-Strom-bewirkt_3D_v1','Was Strom bewirkt',[('alle',Z,'leistung','Leistung und Energie')]),
'gefahren-und-schutz-3d':('Elektrizitaet_Gefahren-und-Schutz_3D_v1','Gefahren und Schutz',[
  ('Benzin',Z,'gefahren','Gefahren des elektrischen Stroms'),('Elektronik',Z,'gefahren','Gefahren des elektrischen Stroms'),('Blitz',Z,'gefahren','Gefahren des elektrischen Stroms'),('Rost',Z,'gefahren','Gefahren des elektrischen Stroms'),
  ('Kabelrolle',Z,'gefahr-alltag','Mehrfachsteckdose und Kabelrolle'),('Kurzschluss',Z,'gefahr-ls','Leitungsschutzschalter'),('Stromschlag',Z,'gefahr-mensch','Wirkung auf den Menschen'),('Fernleitung',Z,'leitungsverluste','Leitungsverluste und Hochspannung')]),
'verbrennungsmotor-3d':('Thermodynamik_Motor_3D_v1','Gasgesetz im Motor',[('alle',A,'gasgesetz','Gasgesetz')]),
'waermepumpe-3d':('Thermodynamik_Waermepumpe_3D_v2','Die Wärmepumpe: heizen und kühlen',[('alle',W,'waermepumpe','Wärmepumpe')]),
'stromnetz-3d':('Elektrizitaet_Stromnetz_3D_v3','Das Schweizer Stromnetz',[('alle',Z,'leitungsverluste','Leitungsverluste und Hochspannung')]),
}
CSS='''<style>
/* Rahmen der Site: Link zur Themenseite, Fusszeile (Fassung im eigenen Aussehen der Datei, kein style.css) */
.theorie{font:600 15px var(--sans);color:var(--tinte);text-decoration:none;border-bottom:1.5px solid var(--tinte);padding:3px 1px;white-space:nowrap}
.theorie:hover{background:#e9ecf3}
.erklaert{max-width:1100px;margin:14px auto 0;padding:0 16px;font-size:15px;text-align:center}.erklaert a{color:inherit}
.site-footer{max-width:1100px;margin:14px auto 0;padding:12px 16px 20px;border-top:1px solid var(--rahmen);color:var(--grau);font-size:13px;text-align:center}
.site-footer p{margin:2px 0}.site-footer a{color:inherit}
@media(max-width:600px){header button,aside button{white-space:normal!important;hyphens:auto;overflow-wrap:break-word}}
#hinw{left:12px!important;right:276px!important;transform:none!important;width:fit-content!important;max-width:none!important;white-space:normal!important}
@media print{.erklaert,.site-footer{display:none}}
</style>
'''
HEIM='<a class="heim" href="https://begreifbar.ch/" aria-label="begreifbar.ch" title="begreifbar.ch"><img src="../zeichen/begreifbar.svg" alt=""></a>'
def heim(t):
    """Home-Knopf zu begreifbar.ch (seit 01.01.2027): ../heim.css einbinden, a.heim als Erstes in die Kopfzeile."""
    if 'class="heim"' in t: return t
    a='<link rel="stylesheet" href="../schriften.css">'; assert t.count(a)==1 and t.count('<header><h1>')==1
    return t.replace(a,a+'\n<link rel="stylesheet" href="../heim.css">').replace('<header><h1>','<header>'+HEIM+'<h1>')
def lade(name):
    p=f'{H}/patch_{name.replace("-","_")}.py'
    if not os.path.exists(p): return []
    s=importlib.util.spec_from_file_location('p',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.P
def muster(a):
    """Leerzeichen treffen auch geschützte (auch als \xA0), Umlaute auch \xE4, § ein beliebiges Formel-SVG, ⟦label⟧ das mit diesem aria-label."""
    r=[]
    for s in re.split(r'(⟦[^⟧]*⟧)',a):
        if s.startswith('⟦'): r.append('<svg class="tx" aria-label="'+re.escape(s[1:-1])+'"(?:(?!</svg>).)*</svg>'); continue
        for c in s:
            if c==' ': r.append(r'(?:[ \xa0\u202f\u2009]|\\xA0|\\u202F)')
            elif c=='§': r.append('<svg class="tx"(?:(?!</svg>).)*</svg>')
            elif ord(c)>126: r.append(r'(?:%s|\\x%02X|\\u%04X)'%(c,ord(c),ord(c)) if ord(c)<256 else r'(?:%s|\\u%04X)'%(c,ord(c)))
            else: r.append(re.escape(c))
    return re.compile(''.join(r),re.S)
def eins(t,a,b,n=1):
    """Ersetzt a durch b; ~ in b wird geschütztes Leerzeichen, $…$ in b wird Formel-SVG."""
    m=muster(a); k=len(m.findall(t)); assert k==n,(k,a[:160])
    b=re.sub(r'\$([^$]+)\$',lambda x:formel(x.group(1)),b).replace('~','\xa0')
    return m.sub(lambda _:b,t)
import subprocess,json
_F={}
def formel(s):
    if s not in _F: _F.update(json.loads(subprocess.run(['node',H+'/tex.mjs'],input=json.dumps([s]),capture_output=True,text=True,check=True).stdout))
    return _F[s]
def allgemein(t):
    """Verweise zwischen den Seiten: Dateiname wird Link; Begriffe wie auf der Site."""
    for n,z in [('Ladungen trennen','ladungen-trennen-3d'),('Was Strom bewirkt','wirkungen-des-stroms-3d'),('Gefahren und Schutz','gefahren-und-schutz-3d'),('Strom zum Anfassen','strom-3d'),('Motoren und Generatoren','motoren-generatoren-3d')]:
        t=re.sub(f'Datei[ \xa0]«{n}»',f'Simulation <a href={z}.html target=_blank>{n}</a>',t)
    assert 'Datei «' not in t
    return t.replace('Serieschaltung','Reihenschaltung').replace('Serie-, Parallel-','Reihen-, Parallel-')
def bau(name):
    q,titel,mod=SEITEN[name]
    t=open(SRC+q+'.html',encoding='utf8').read()
    # Schriften lokal
    t=re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>\n?','',t)
    t=re.sub(r"@font-face\{font-family:'[^']+';[^{}]*?url\(data:[^)]*\)[^{}]*\}\s*",'',t)
    assert 'data:font' not in t and 'googleapis' not in t
    t=re.sub(r'<style>\s*</style>\n?','',t)
    t=re.sub(r'<meta name="claude:search"[^>]*>\n?','',t)
    t,n=re.subn(r'<title>.*?</title>',f'<title>{titel}</title>\n{SEO}\n<link rel="stylesheet" href="../schriften.css">',t,count=1); assert n==1
    # geschützte Leerzeichen im Shader-Code (GLSL kennt sie nicht)
    t=re.sub('(vec[234]|mat[234]|float)\xa0(?=[A-Za-z])',r'\1 ',t)
    # Rahmen
    i=t.index('</head>'); t=t[:i]+CSS+t[i:]
    grup={}
    for idx,(m,s,a,ab) in enumerate(mod): grup.setdefault((s,a,ab),[]).append((idx,m))
    links=[(', '.join(m for _,m in v),f'<a data-m="{" ".join(str(i) for i,_ in v)}" data-n="{N[s]}" href="../themen/{s}.html#{a}">{N[s]}, {ab}</a>') for (s,a,ab),v in grup.items()]
    erk=('Erklärt wird das auf der Themenseite '+links[0][1]+'.') if len(mod)==1 else 'Erklärt wird das auf den Themenseiten: '+' · '.join(f'{m}: {l}' for m,l in links)+'.'
    s0,a0=mod[0][1],mod[0][2]
    kopf=f'<a class="theorie" id="theorie" href="../themen/{s0}.html#{a0}">Theorie: {N[s0]}</a>'
    if name in('verbrennungsmotor-3d','stromnetz-3d','waermepumpe-3d'):
        t=re.sub(r'(<header><h1>.*?</h1>)',lambda m:m.group(1)+kopf,t,count=1,flags=re.S)
    else:
        t=re.sub(r'(<button id="vergl">)',lambda m:kopf+m.group(1),t,count=1)
    assert t.count('id="theorie"')==1,name
    # Fuss vor dem Skript (Skript baut sofort auf dem DOM auf)
    j=t.rindex('</script>')+9
    sk=''
    if len(mod)>1:
        sk='''<script>
/* Der Link «Theorie» in der Kopfzeile folgt dem gewählten Modell. */
(() => {
  const ziel = document.getElementById('theorie');
  const folge = () => {
    const nr = document.querySelector('[data-t][aria-pressed="true"]')?.dataset.t ?? '0';
    const a = document.querySelector(`.erklaert a[data-m~="${nr}"]`);
    if (a) { ziel.href = a.getAttribute('href'); ziel.textContent = 'Theorie: ' + a.dataset.n; }
  };
  document.querySelectorAll('[data-t]').forEach(k => k.addEventListener('click', folge));
  folge();
})();
</script>
'''
    t=t[:j]+f'\n{sk}<p class="erklaert">{erk}</p>\n{FUSS}\n'+t[j:].lstrip('\n')
    if sk: # Skript braucht die Liste
        t=t.replace(sk,'',1); t=t.replace('</body>',sk+'</body>',1) if t.count('</body>')==1 else t[:t.rindex('</body>')]+sk+t[t.rindex('</body>'):]
    lic='<!-- 3D-Darstellung mit three.js r160 (Copyright 2010-2024 Three.js Authors, MIT-Lizenz: ../vendor/three/LICENSE), im Skript unten enthalten. -->\n'
    k=t.index('<script>',t.index('</head>')); t=t[:k]+lic+t[k:]
    t=allgemein(t)
    for p in lade(name): t=eins(t,*p)
    t=heim(t)
    open(ZIEL+name+'.html','w',encoding='utf8').write(t); print(name,len(t.encode()))
if __name__=='__main__':
    if sys.argv[1:]==['--heim']:
        for n in SEITEN:
            t=open(ZIEL+n+'.html',encoding='utf8').read(); open(ZIEL+n+'.html','w',encoding='utf8').write(heim(t)); print(n)
        sys.exit()
    if not SRC: sys.exit(__doc__)
    for n in (sys.argv[2:] or SEITEN): bau(n)
