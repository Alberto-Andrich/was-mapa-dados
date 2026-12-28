"""Junta as partes, confere e escreve obras.json, lista-commons.txt e FONTES.md. Uso: python3 -B montar.py [--parcial]"""
import importlib,json,re,sys,os,glob
from urllib.parse import quote
A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A+'/textos')
L=('pt','en','es','fr'); M=('autor','data','lugar','acervo','titulo','legenda','importa','alt')
V=dict(epoca='rupestre antiguidade medieval s15 s16 s17 s18 s19 s20',regiao='americas africa europa oriente asia oceania artico antartica ceu',
tema='gente animais plantas lugares montanha gelo mar navios ceu corpo maquinas mitos',
tecnica='pintura-rupestre relevo mural iluminura desenho aquarela pintura xilogravura gravura litografia rolo ceramica mapa')
IM=json.load(open(A+'/textos/imagens.json',encoding='utf8'))  # fora e motivo; recorte = x, y, largura e altura em fração da imagem
P=[]
for f in sorted(glob.glob(A+'/textos/parte*.py')): P+=importlib.import_module(os.path.basename(f)[:-3]).O
e=[]; R=[]
velhas=json.load(open(A+'/../../desenhos-ilustracoes-2026-12-28/obras.json'))['obras']
vi={x['id'] for x in velhas}; va={x['arquivo'] for x in velhas}; vistos=set(); arqs=set()
def n(s): return len([w for w in s.split() if re.search(r'\w',w)])
for x in P:
    i=x['id']; r={'id':i,'arquivo':x['arquivo'],'w':x['w'],'h':x['h'],'pagina':'https://commons.wikimedia.org/wiki/File:'+quote(x['arquivo'].replace(' ','_'),safe="(),:!;'/@-._")}
    if i in vistos or i in vi: e.append((i,'id repetido'))
    if x['arquivo'] in arqs or x['arquivo'] in va: e.append((i,'arquivo repetido'))
    vistos.add(i); arqs.add(x['arquivo'])
    if max(x['w'],x['h'])<1600: e.append((i,'pequeno'))
    for k,v in V.items():
        if x[k] not in v.split(): e.append((i,k,x[k]))
    for k in ('autor',): pass
    for k in M:
        t=x[k]
        if len(t)!=4 or any(not s.strip() for s in t): e.append((i,k,'linguas'))
        for l,s in zip(L,t):
            c=n(s)
            if k=='legenda' and not 35<=c<=60: e.append((i,k,l,c))
            if k=='importa' and not 20<=c<=40: e.append((i,k,l,c))
            if re.search('[—–]',s) or '  ' in s: e.append((i,k,l,'travessao ou espaco duplo'))
            if k in('legenda','importa') and re.search(r"obra-prima|masterpiece|obra maestra|chef-d.œuvre|icônic|iconic|icónic|fascina|não é só|not just|no es solo",s,re.I): e.append((i,k,l,'palavra vetada'))
            if "'" in s: e.append((i,k,l,'apostrofo reto'))
        r[k]=dict(zip(L,t))
    av=x.get('aviso','')
    for k in ('foto','ano','seculo','epoca','regiao','tema','tecnica','artista','povo','licenca'): r[k]=x[k]
    r['aviso']=dict(zip(L,av)) if av else ''; r['link']=''
    if not x['fontes']: e.append((i,'sem fonte'))
    r['fontes']=[u for u,_ in x['fontes']]
    if (x['ano']<0)!=(x['epoca']=='rupestre' or 'a.C.' in x['seculo']): e.append((i,'ano x seculo'))
    if x['epoca']=='medieval' and not 500<=x['ano']<=1399: e.append((i,'ano medieval'))
    if x['epoca']=='antiguidade' and x['ano']>499: e.append((i,'ano antigo'))
    r.update(IM.get(i,{}))
    if r.get('fora') and not r.get('motivo'): e.append((i,'fora sem motivo'))
    c=r.get('recorte')
    if c and not (len(c)==4 and min(c)>=0 and c[2]>0 and c[3]>0 and c[0]+c[2]<=1.0001 and c[1]+c[3]<=1.0001): e.append((i,'recorte',c))
    R.append(r)
if len(R)!=48 and '--parcial' not in sys.argv: e.append(('total',len(R)))
for k in IM:
    if k not in vistos: e.append((k,'imagens.json sem obra'))
json.dump(R,open(A+'/obras.json','w'),ensure_ascii=False,indent=1)
open(A+'/lista-commons.txt','w').write(''.join(x['arquivo']+'\n' for x in R))
F=['# Fontes do lote 1','','Arquivos: nome, tamanho e licença lidos na base do Wikimedia Commons em 28/12/2026. Fatos: páginas abertas ou trechos devolvidos pela busca, no mesmo dia.','']
for x in P:
    F+=['## '+x['id'],'- Arquivo: '+x['arquivo']+f" ({x['licenca']}, {x['w']} x {x['h']}"+(f", foto: {x['foto']}" if x['foto'] else '')+')']+[f'- {u} : {c}' for u,c in x['fontes']]+['']
open(A+'/FONTES.md','w').write('\n'.join(F))
print(len(R),'obras;',sum(1 for x in R if x.get('fora')),'fora;',len(e),'erros'); [print(z) for z in e]
