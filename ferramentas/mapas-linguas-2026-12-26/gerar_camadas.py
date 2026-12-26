"""mapa-cavernas-v4 -> v5 (camada Cavernas ganha francês) e dados-v4 -> dados-v5 (en, es, fr: os 9 continentes/regiões da ficha dos Destaques). Francês da camada: cavernas-fr.txt (94, conferidos) + cavernas-fr-resto.txt (215, sem segunda leitura; '=' igual ao português) + nomes de países de dados-v4-fr. Uso: python3 gerar_camadas.py"""
import json,re,os,hashlib,base64
A=os.path.dirname(os.path.abspath(__file__));V=A+'/../../v1/'
N='\u00a0'
def fr(s):
    s=re.sub(r'(?<!\d)(\d{1,3}) (\d{3})(?!\d)','\\1\u202f\\2',s)
    return re.sub(r' ([:;»!?%]|°C)',N+r'\1',s).replace('« ','«'+N)
T={}
for f in ('cavernas-fr.txt','cavernas-fr-resto.txt'):
    for l in open(A+'/'+f,encoding='utf8'):
        a,b=l.rstrip('\n').split('|'); assert a not in T,a; T[a]=a if b=='=' else fr(b)
d=json.load(open(V+'mapa-aventura/mapa-cavernas-v4.json',encoding='utf8')); D4=json.load(open(V+'i18n/dados-v4-fr.json',encoding='utf8'))
S=[]
def w(v):
    if isinstance(v,str): v.strip() and v.strip() not in S and S.append(v.strip())
    elif isinstance(v,list): [w(x) for x in v]
    elif isinstance(v,dict): [w(x) for x in v.values()]
c=d['CV']; w([c['nome'],c['sing'],c['dif'],c['grupos'],c['fazer']])
for p in c['pontos']: w([p.get(k) for k in ('n','pais','reg','info','fazer','hist')])
falta=[t for t in S if t not in T and t not in D4]; assert not falta,falta
d['i18n']['fr']={t:T.get(t) or D4[t] for t in S if (T.get(t) or D4[t])!=t}
def grava(p,o):
    os.makedirs(os.path.dirname(p),exist_ok=True); b=json.dumps(o,ensure_ascii=False,separators=(',',':')).encode(); open(p,'wb').write(b)
    print(os.path.relpath(p,A),len(b),'sha384-'+base64.b64encode(hashlib.sha384(b).digest()).decode())
grava(A+'/v1/mapa-aventura/mapa-cavernas-v5.json',d); print('textos',len(S),'em fr',len(d['i18n']['fr']))
DIC=json.load(open(A+'/dicionario.json',encoding='utf8'))
R=sorted({x['reg'] for x in json.load(open(V+'mapa-aventura/mapa-destaques-v5.json',encoding='utf8'))})
for i,l in enumerate(('en','es','fr')):
    o=json.load(open(V+f'i18n/dados-v4-{l}.json',encoding='utf8'))
    for r in R:
        assert r not in o and r in DIC,r; o[r]=DIC[r][i] or r
    print(l,{r:o[r] for r in R}); grava(A+f'/v1/i18n/dados-v5-{l}.json',o)
