#!/usr/bin/env python3
"""Lote 4: junta textos/parte*.py, confere e grava obras.json, lista-commons.txt e FONTES.md. Uso: python3 -B montar.py"""
import json,os,re,sys,urllib.parse,collections
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'textos')); sys.dont_write_bytecode=True
import base,parte1,parte2,parte3,parte4
LG=['pt','en','es','fr']; av=[]
EP=[(1500,1599,'s16'),(1600,1699,'s17'),(1700,1799,'s18'),(1800,1899,'s19')]
REG='americas africa europa oriente asia oceania artico antartica ceu'.split()
TEM='gente animais plantas lugares montanha gelo mar navios ceu corpo maquinas mitos'.split()
TEC='pintura-rupestre relevo mural iluminura desenho aquarela pintura xilogravura gravura litografia rolo ceramica mapa'.split()
def l4(v,i,k):
    if isinstance(v,str): return {l:v for l in LG}
    if len(v)!=4: av.append(f'{i}: {k} com {len(v)} línguas')
    return dict(zip(LG,v))
def n(t): return len([w for w in t.split() if re.search(r'\w',w)])
velhas={o['arquivo'] for o in json.load(open(os.path.join(D,'../../desenhos-ilustracoes-2026-12-28/obras.json')))['obras']}
velhos={o['id'] for o in json.load(open(os.path.join(D,'../../desenhos-ilustracoes-2026-12-28/obras.json')))['obras']}
out=[]
for o in base.OBRAS:
    i=o['id']; r=dict(id=i,arquivo=o['arquivo'],w=o['w'],h=o['h'],pagina='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(o['arquivo'].replace(' ','_'),safe="(),!:'"))
    r['autor']=l4(o['autor'],i,'autor'); r['foto']=o['foto']; r['data']=l4(o['data'],i,'data'); r['ano']=o['ano']
    r['seculo']='Século 18' if o['ano']<1800 else 'Século 19'
    r['epoca']=next(e for a,b,e in EP if a<=o['ano']<=b)
    for k in ('regiao','tema','tecnica','artista','povo'): r[k]=o[k]
    for k in ('lugar','acervo'): r[k]=l4(o[k],i,k)
    r['licenca']=o['licenca']
    for k in ('titulo','legenda','importa','alt'): r[k]=l4(o[k],i,k)
    r['aviso']=l4(o['aviso'],i,'aviso') if o['aviso'] else ''
    r['link']=''; r['fontes']=o['fontes']
    if o['fora']: r['fora']=True; r['motivo']=o['fora']
    if not 1750<=o['ano']<=1849: av.append(f'{i}: ano')
    if max(o['w'],o['h'])<1600: av.append(f'{i}: tamanho')
    if o['regiao'] not in REG or o['tema'] not in TEM or o['tecnica'] not in TEC: av.append(f'{i}: valor fora da lista')
    if o['arquivo'] in velhas or i in velhos: av.append(f'{i}: já está nas 60')
    if not re.fullmatch('[a-z0-9-]+',i) or not re.fullmatch('[a-z0-9-]+',o['artista']): av.append(f'{i}: apelido')
    for k,a,b in (('legenda',35,60),('importa',20,40)):
        for l in LG:
            c=n(r[k][l])
            if not a<=c<=b: av.append(f'{i}: {k} {l} {c}')
    for k in ('titulo','legenda','importa','alt','autor','data','lugar','acervo'):
        for l in LG:
            t=r[k][l]
            if not t.strip(): av.append(f'{i}: {k} {l} vazio')
            if re.search('[—–]',t): av.append(f'{i}: travessão {k} {l}')
            if re.search(r"obra-prima|icônic|fascinant|iconic|masterpiece|chef-d|obra maestra",t,re.I): av.append(f'{i}: palavra proibida {k} {l}')
            if "'" in t: av.append(f'{i}: apóstrofo reto {k} {l}')
    out.append(r)
for k in ('id','arquivo'):
    for x,c in collections.Counter(o[k] for o in out).items():
        if c>1: av.append(f'{k} repetido {x}')
for x,c in collections.Counter(o['artista'] for o in out if o['artista']!='anonimo').items():
    if c>4: av.append(f'artista {x} {c}')
out.sort(key=lambda o:(o['ano'],o['id']))
json.dump(out,open(os.path.join(D,'obras.json'),'w'),ensure_ascii=False,indent=1)
open(os.path.join(D,'lista-commons.txt'),'w').write('\n'.join(o['arquivo'] for o in out)+'\n')
print(len(out),'obras');print('\n'.join(av) or 'sem avisos')
for k in ('regiao','tema','tecnica','povo'): print(k,dict(collections.Counter(o[k] for o in out)))
