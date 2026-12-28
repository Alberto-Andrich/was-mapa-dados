import json,sys,os,re,glob,importlib
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.dont_write_bytecode=True
from base import L
R=dict(epoca='rupestre antiguidade medieval s15 s16 s17 s18 s19 s20'.split(),regiao='americas africa europa oriente asia oceania artico antartica ceu'.split(),tema='gente animais plantas lugares montanha gelo mar navios ceu corpo maquinas mitos'.split(),tecnica='pintura-rupestre relevo mural iluminura desenho aquarela pintura xilogravura gravura litografia rolo ceramica mapa'.split())
O=[]
for n in ('p1','p2','p3','p4'):
    if os.path.exists(f'{H}/{n}.py'): O+=importlib.import_module(n).O
err=[]
ids=[o['id'] for o in O]; arq=[o['arquivo'] for o in O]
v=json.load(open(H+'/../../../desenhos-ilustracoes-2026-12-28/obras.json'))['obras']
outros=[]
for f in glob.glob(H+'/../../lote[1345]/obras.json'):
    d=json.load(open(f)); outros+=(d if isinstance(d,list) else d['obras'])
for i in set(ids):
    if ids.count(i)>1: err.append(('id repetido',i))
for a in set(arq):
    if arq.count(a)>1: err.append(('arquivo repetido',a))
for x in v+outros:
    if x['id'] in ids: err.append(('id ja existe',x['id']))
    if x['arquivo'] in arq: err.append(('arquivo ja existe',x['arquivo']))
for o in O:
    for k,c in (('legenda',(35,60)),('importa',(20,40))):
        for l in L:
            n=len(re.sub(r'\s+([:;!?])',r'\1',o[k][l]).split())
            if not c[0]<=n<=c[1]: err.append((o['id'],k,l,n))
    for k in ('autor','data','lugar','acervo','titulo','legenda','importa','alt'):
        if set(o[k])!=set(L) or not all(o[k].values()): err.append((o['id'],k,'linguas'))
    if o['aviso'] and set(o['aviso'])!=set(L): err.append((o['id'],'aviso'))
    for k,vv in R.items():
        if o[k] not in vv: err.append((o['id'],k,o[k]))
    s=json.dumps(o,ensure_ascii=False)
    for b in ('—','–','obra-prima','icônic','fascinante','masterpiece','iconic'):
        if b in s: err.append((o['id'],'palavra',b))
    if max(o['w'],o['h'])<1600: err.append((o['id'],'tamanho',o['w'],o['h']))
print(len(O),'obras'); [print(e) for e in err]
if '--grava' in sys.argv:
    D=H+'/..'
    json.dump([{k:x for k,x in o.items() if k!='_f'} for o in O],open(D+'/obras.json','w'),ensure_ascii=False,indent=1)
    open(D+'/lista-commons.txt','w').write('\n'.join(arq)+'\n')
    T=['# Fontes do lote 2 (1400 a 1599)','','Nome e tamanho dos arquivos: ficha do Commons lida pela busca. Licença: ver as dúvidas no fim.','']
    for o in O:
        T+=[f"## {o['id']}: {o['titulo']['pt']}",f"- Arquivo: {o['pagina']} ({o['w']} x {o['h']}, {o['licenca']})"]+[f'- {u} : {c}' for u,c in o['_f']]+['']
    if os.path.exists(H+'/duvidas.md'): T+=[open(H+'/duvidas.md').read()]
    open(D+'/FONTES.md','w').write('\n'.join(T))
