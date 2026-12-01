"""Construiește data/bank.js și data/bank.json din:
- data/radiotehnica.json (extras cu tools/parse.py din lista ANCOM)
- data/generate.json (întrebări generate cu tools/gen.py)
- tools/explicatii/*.py (explicații scrise de Claude, câte un dict E per fișier; pm_e.py are și lista PM_Q
  cu întrebările generate pentru protecția muncii)
Rulare: python3 tools/build_bank.py (din rădăcina repo-ului)."""
import json, os, sys, importlib.util, glob
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=os.path.join(ROOT,'data')
E={}; PMQ=[]
for f in sorted(glob.glob(os.path.join(ROOT,'tools','explicatii','*.py'))):
    spec=importlib.util.spec_from_file_location(os.path.basename(f)[:-3],f); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for k,v in m.E.items():
        if k in E: sys.exit('duplicat '+k)
        E[k]=v
    PMQ+=getattr(m,'PM_Q',[])
rt=json.load(open(os.path.join(D,'radiotehnica.json')))
gen=json.load(open(os.path.join(D,'generate.json')))
SRC="Lista de subiecte ANCOM – electronică și radiotehnică (09.02.2017)"
cap=lambda s:s[:1]+s[1:].lower() if s else s
rq=[]
for x in rt:
    t=f"{x['ch']}.{x['sub']} {cap(x['section'])}" if x['sub'] else f"{x['ch']}. {cap(x['chapter'])}"
    rq.append(dict(id=x['id'],t=t,s=cap(x['chapter']),q=x['q'],o=x['opts'],a=x['ans'],img=x['img'],
        src=f"{SRC}, pag. {x['page']}, cod {x['id']} (dificultate {x['diff']})",e=E.get(x['id'],'')))
def topic(id):
    n=int(id[1:])
    if id[0]=='P':
        return ('Apel, răspuns, încheiere' if n<=15 else 'Trafic de primejdie' if n<=20 else 'Alfabetul fonetic' if n<=26 else 'Codul Q' if n<=38 else 'Prescurtări' if n<=46 else 'Indicative și reguli de operare')
    return ('Certificare și examen' if n<=15 else 'Autorizare și indicative' if n<=31 else 'Benzi și puteri' if n in (32,33,34,35,36,37,38,39,59,60) else 'Norme de utilizare a stațiilor' if n<=51 else 'Legea 356/2018')
conv=lambda lst:[dict(id=x['id'],t=topic(x['id']),s='',q=x['q'],o=x['opts'],a=x['ans'],img=[],src=x['src'],gen=True,e=E.get(x['id'],'')) for x in lst]
bank=dict(version="2026-12-01c",probes=[
 dict(key='rt',name='Electronică și radiotehnică',exam=16,**{'pass':12},questions=rq),
 dict(key='pm',name='Protecția muncii',exam=10,**{'pass':7},questions=[dict(id=x['id'],t=x['t'],s='',q=x['q'],o=x['opts'],a=x['ans'],img=[],src=x['src'],gen=True,e=E.get(x['id'],'')) for x in PMQ]),
 dict(key='op',name='Reguli și proceduri de operare',exam=8,**{'pass':6},questions=conv(gen['proceduri'])),
 dict(key='rg',name='Reglementări interne și internaționale',exam=20,**{'pass':15},questions=conv(gen['reglementari'])),
])
s=json.dumps(bank,ensure_ascii=False)
open(os.path.join(D,'bank.json'),'w').write(s); open(os.path.join(D,'bank.js'),'w').write('window.BANK='+s+';')
miss=[q['id'] for p in bank['probes'] for q in p['questions'] if not q['e']]
print({p['key']:len(p['questions']) for p in bank['probes']},'fără explicație:',len(miss))
