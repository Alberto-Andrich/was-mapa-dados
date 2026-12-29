#!/usr/bin/env python3
"""Lote 7: junta partes/p*.py em obras.json, lista-commons.txt e FONTES.md, e confere tudo. Uso: python3 -B montar.py"""
import glob, html, json, os, re, runpy, sys, urllib.parse
from collections import Counter
sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); LG=['pt','en','es','fr']; N=44
EP='rupestre antiguidade medieval s15 s16 s17 s18 s19 s20'.split()
RE='americas africa europa oriente asia oceania artico antartica ceu'.split()
TE='gente animais plantas lugares montanha gelo mar navios ceu corpo maquinas mitos'.split()
TC='pintura-rupestre relevo mural iluminura desenho aquarela pintura xilogravura gravura litografia rolo ceramica mapa'.split()
PROIB=re.compile(r"[—–]|obra-prima|masterpiece|obra maestra|chef[-‑]d['’]œuvre|icônic|iconic|icónic|iconique|fascinant|fascinating|não é só|not just|no es solo|pas seulement",re.I)
n=lambda x:len([w for w in x.split() if re.search(r'\w',w)])
norm=lambda a:html.unescape(urllib.parse.unquote(html.unescape(a))).replace('_',' ').strip().casefold()
ent=[]
for p in sorted(glob.glob(os.path.join(D,'partes/p*.py'))): ent+=runpy.run_path(p)['OBRAS']
av=[]; out=[]
md=['# Fontes do lote 7: gelo e altura\n\nNome, tamanho, autor e licença lidos na API do Wikimedia Commons em 28/12/2026. "Confirma" é o que o trecho lido da página diz. As 44 imagens foram olhadas uma a uma em 28/12/2026 (ver IMAGENS.md).\n']
if len(ent)!=N: av.append(f'{len(ent)} obras, esperava {N}')
for o in ent:
    i=o['id']
    for k in ('autor','data','lugar','acervo','t','c','i','a')+(('aviso',) if o.get('aviso') else ()):
        v=o[k]
        if not(isinstance(v,list) and len(v)==4 and all(isinstance(x,str) and x.strip() for x in v)): av.append(f'{i}: {k} sem 4 línguas')
        for x in v:
            if PROIB.search(x): av.append(f'{i}: proibido em {k}: {PROIB.search(x).group()}')
    for k,a,b in (('c',35,60),('i',20,40)):
        for l,x in zip(LG,o[k]):
            if not a<=n(x)<=b: av.append(f'{i}: {k} {l} com {n(x)} palavras')
    for k,L in (('epoca',EP),('regiao',RE),('tema',TE),('tecnica',TC)):
        if o[k] not in L: av.append(f'{i}: {k}={o[k]}')
    if not re.fullmatch(r'[a-z0-9-]*',o['povo']): av.append(f'{i}: povo')
    if not re.fullmatch(r'[a-z0-9-]+',o['artista']) or not re.fullmatch(r'[a-z0-9-]+',i): av.append(f'{i}: artista/id')
    if max(o['w'],o['h'])<1600: av.append(f'{i}: tamanho')
    if not isinstance(o['ano'],int): av.append(f'{i}: ano')
    else:
        s=(o['ano']-1)//100+1
        if o['sec']!=f'Século {s}': av.append(f"{i}: {o['sec']} e ano {o['ano']}")
        if o['epoca']!=('medieval' if 500<=o['ano']<1400 else f's{s}'): av.append(f'{i}: época')
    if o['lic'] not in ('Domínio público','CC0','CC BY 4.0'): av.append(f'{i}: licença')
    if not o['fontes'] or len(o['conf'])!=len(o['fontes']): av.append(f'{i}: fontes/conf')
    L4=lambda v:dict(zip(LG,v))
    pg='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(o['arq'].replace(' ','_'),safe="(),!:'")
    out.append({'id':i,'arquivo':o['arq'],'w':o['w'],'h':o['h'],'pagina':pg,'autor':L4(o['autor']),'foto':o['foto'],'data':L4(o['data']),'ano':o['ano'],'seculo':o['sec'],'epoca':o['epoca'],'regiao':o['regiao'],'tema':o['tema'],'tecnica':o['tecnica'],'artista':o['artista'],'povo':o['povo'],'lugar':L4(o['lugar']),'acervo':L4(o['acervo']),'licenca':o['lic'],'link':'','titulo':L4(o['t']),'legenda':L4(o['c']),'importa':L4(o['i']),'alt':L4(o['a']),'aviso':L4(o['aviso']) if o.get('aviso') else '','fontes':o['fontes']})
    for k in ('recorte','fora','motivo'):
        if o.get(k): out[-1][k]=o[k]
    md.append(f"## {i}\n- Arquivo: {pg}\n- {o['lic']}, {o['w']} x {o['h']}"+(f", foto de {o['foto']}" if o['foto'] else '')+'\n'+'\n'.join(f'- {f}\n  confirma: {c}' for f,c in zip(o['fontes'],o['conf']))+(f"\n- Conferir: {o['conferir']}" if o.get('conferir') else '')+(f"\n- FORA: {o['motivo']}" if o.get('fora') else '')+'\n')
for nome,vals in (('id',[x['id'] for x in out]),('arquivo',[norm(x['arquivo']) for x in out])):
    av+= [f'{nome} repetido {k}' for k,v in Counter(vals).items() if v>1]
av+=[f'mais de 4 obras de {k}' for k,v in Counter(x['artista'] for x in out if x['artista']!='anonimo').items() if v>4]
ids={}; arqs={}; nex=0
for l in open(os.path.join(D,'../EXISTENTES.md'),encoding='utf8'):
    if l.startswith('- ') and l.count(' | ')>=3:
        c=l[2:].rstrip('\n').split(' | '); ids[c[0].strip()]='EXISTENTES'; arqs[norm(c[-1])]='EXISTENTES'; nex+=1
outros=[os.path.join(D,'../../desenhos-ilustracoes-2026-12-28/obras.json')]+[q for q in map(os.path.realpath,sorted(glob.glob(os.path.join(D,'../lote*/obras.json')))) if not q.startswith(D+os.sep)]
for q in outros:
    d=json.load(open(q,encoding='utf8')); d=d if isinstance(d,list) else d['obras']
    for y in d: ids[y['id']]=arqs[norm(y['arquivo'])]=q.split('/')[-2]
for x in out:
    if x['id'] in ids: av.append(f"id já existe em {ids[x['id']]}: {x['id']}")
    if norm(x['arquivo']) in arqs: av.append(f"arquivo já existe em {arqs[norm(x['arquivo'])]}: {x['id']}")
json.dump(out,open(os.path.join(D,'obras.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
open(os.path.join(D,'lista-commons.txt'),'w',encoding='utf8').write('\n'.join(x['arquivo'] for x in out)+'\n')
open(os.path.join(D,'FONTES.md'),'w',encoding='utf8').write('\n'.join(md))
print(len(out),'obras; comparadas com',nex,'de EXISTENTES e',len(outros),'arquivos'); print(Counter(x['regiao'] for x in out)); print('\n'.join(av) or 'sem avisos')
