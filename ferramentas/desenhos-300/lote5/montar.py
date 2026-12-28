#!/usr/bin/env python3
"""Junta textos/parteA..D.py em obras.json, lista-commons.txt e FONTES.md e confere tudo."""
import json,re,os,sys,urllib.parse,runpy
sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__));LG=['pt','en','es','fr']
SEC={'s19':'Século 19','s20':'Século 20'}
EP={'s19','s20'};RG='americas africa europa oriente asia oceania artico antartica ceu'.split()
TM='gente animais plantas lugares montanha gelo mar navios ceu corpo maquinas mitos'.split()
TC='pintura-rupestre relevo mural iluminura desenho aquarela pintura xilogravura gravura litografia rolo ceramica mapa'.split()
def l4(v): return dict(zip(LG,v)) if isinstance(v,list) else {l:v for l in LG}
IM=json.load(open(os.path.join(D,'textos/imagens.json'),encoding='utf8'))  # chave, w e h da imagem 1600; fora e motivo; recorte = x, y, largura e altura em fração
obras=[];F=['# Fontes do lote 5','','Nome, tamanho e licença dos arquivos: Wikimedia Commons, lidos pelo trecho que a busca devolve (o site não abriu nesta sessão). As páginas de museu também foram lidas pelo trecho da busca, sem abrir a página inteira. As imagens foram olhadas uma a uma em 28/12/2026 (ver IMAGENS.md). O tamanho abaixo é o do arquivo original.',''];av=[]
for p in 'ABCD':
    f=os.path.join(D,'textos/parte%s.py'%p)
    if not os.path.exists(f): continue
    for o in runpy.run_path(f)['O']:
        i=o['id']
        for k in('autor','data','lugar','acervo','t','c','i','a'):
            v=o[k]
            if isinstance(v,list) and len(v)!=4: av.append(f'{i}: {k} com {len(v)}')
            for x in(v if isinstance(v,list) else [v]):
                if not x.strip(): av.append(f'{i}: {k} vazio')
                if re.search('[—–]',x): av.append(f'{i}: travessão {k}')
                if re.search(r'obra-prima|icônic|fascinant|masterpiece|iconic|obra maestra|chef-d.œuvre|iconique',x,re.I): av.append(f'{i}: palavra vetada {k}: {x[:40]}')
        for k,a,b in(('c',35,60),('i',20,40)):
            for l,x in zip(LG,o[k]):
                n=len([w for w in x.split() if re.search(r'\w',w)])
                if not a<=n<=b: av.append(f'{i}: {k}/{l} {n} palavras')
        if max(o['w'],o['h'])<1600: av.append(f'{i}: tamanho {o["w"]}x{o["h"]}')
        for k,s in(('epoca',EP),('regiao',RG),('tema',TM),('tecnica',TC)):
            if o[k] not in s: av.append(f'{i}: {k}={o[k]}')
        if not re.fullmatch('[a-z0-9-]+',o['artista']): av.append(f'{i}: artista')
        if not o['fontes']: av.append(f'{i}: sem fonte')
        pg='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(o['arquivo'].replace(' ','_'),safe="(),:;!'*$/@")
        r=dict(id=i,arquivo=o['arquivo'],w=o['w'],h=o['h'],pagina=pg,autor=l4(o['autor']),foto=o.get('foto',''),data=l4(o['data']),ano=o['ano'],seculo=SEC[o['epoca']],epoca=o['epoca'],regiao=o['regiao'],tema=o['tema'],tecnica=o['tecnica'],artista=o['artista'],povo=o['povo'],lugar=l4(o['lugar']),acervo=l4(o['acervo']),licenca=o['lic'],titulo=l4(o['t']),legenda=l4(o['c']),importa=l4(o['i']),alt=l4(o['a']),aviso=l4(o['aviso']) if o.get('aviso') else '',link='',fontes=o['fontes'])
        g=IM.get(i)
        if not g: av.append(f'{i}: sem imagem em textos/imagens.json')
        else:
            r.update(g)
            for t in('1600','800'):
                if not os.path.exists(os.path.join(D,'../../../v1/leves-h/%s-%s.webp'%(g['chave'],t))): av.append(f'{i}: falta a imagem {t}')
        obras.append(r)
        F+=[f'## {i}',f'- Arquivo: {pg}',f'- {o["lic"]}, {o["w"]} x {o["h"]}']+['- '+u for u in o['fontes']]+['- Confirma: '+o['nota'],'']
ids=[o['id'] for o in obras]
velhas=json.load(open(os.path.join(D,'../../desenhos-ilustracoes-2026-12-28/obras.json')))['obras']
for x in set(ids):
    if ids.count(x)>1: av.append('id repetido '+x)
    if x in {v['id'] for v in velhas}: av.append('id já existe nas 60 '+x)
arq=[o['arquivo'] for o in obras]
for x in set(arq):
    if arq.count(x)>1 or x in {v['arquivo'] for v in velhas}: av.append('arquivo repetido '+x)
from collections import Counter
for a,n in Counter(o['artista'] for o in obras).items():
    if n>4 and a!='anonimo': av.append(f'artista {a} {n} vezes')
json.dump(obras,open(D+'/obras.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
open(D+'/lista-commons.txt','w',encoding='utf8').write('\n'.join(arq)+'\n')
open(D+'/FONTES.md','w',encoding='utf8').write('\n'.join(F))
print(len(obras),'obras,',sum(1 for o in obras if o.get('fora')),'fora');print('\n'.join(av) or 'sem avisos')
for k in('epoca','regiao','tema','tecnica','povo'): print(k,dict(Counter(o[k] for o in obras)))
