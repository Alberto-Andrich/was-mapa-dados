#!/usr/bin/env python3
"""Junta partes/p*.py em obras.json, lista-commons.txt e FONTES.md, e confere tudo. Uso: python3 -B montar.py"""
import glob, html, importlib.util, json, os, re, sys, urllib.parse
from collections import Counter
sys.dont_write_bytecode = True
D=os.path.dirname(os.path.abspath(__file__)); LG=['pt','en','es','fr']; TOTAL=44
EP='rupestre antiguidade medieval s15 s16 s17 s18 s19 s20'.split()
RE='americas africa europa oriente asia oceania artico antartica ceu'.split()
TE='gente animais plantas lugares montanha gelo mar navios ceu corpo maquinas mitos'.split()
TC='pintura-rupestre relevo mural iluminura desenho aquarela pintura xilogravura gravura litografia rolo ceramica mapa'.split()
SEC={'medieval':None,'s15':'Século 15','s16':'Século 16','s17':'Século 17','s18':'Século 18','s19':'Século 19','s20':'Século 20'}
PROIB=re.compile(r"[—–]|obra-prima|masterpiece|obra maestra|chef-d’œuvre|icônic|iconic|icónic|iconique|fascinant|fascinating|não é só|sem precedentes",re.I)
def n(x): return len([w for w in x.split() if re.search(r'\w',w)])
def norm(a): return html.unescape(urllib.parse.unquote(html.unescape(a))).replace('_',' ').strip().lower()
def carrega(p):
    s=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.OBRAS
def q(v): return [v]*4 if isinstance(v,str) else v
def main():
    ent=[]; av=[]; out=[]
    for p in sorted(glob.glob(os.path.join(D,'partes/p*.py'))): ent+=carrega(p)
    md=['# Fontes do lote 9: história natural\n\n"Confirma" é o que o trecho lido da página, no resultado da busca, diz. Nome, tamanho e licença vieram da API do Commons em 28/12/2026, pelo navegador da nuvem. As 44 imagens foram olhadas uma a uma em 28/12/2026 (ver IMAGENS.md).\n']
    for o in ent:
        i=o['id']; o['autor']=q(o['autor']); o['data']=q(o['data'])
        for k in ('autor','data','lugar','acervo','t','c','i','a'):
            v=o[k]
            if not(isinstance(v,list) and len(v)==4 and all(isinstance(x,str) and x.strip() for x in v)): av.append(f'{i}: {k} sem 4 línguas'); continue
            for x in v:
                if PROIB.search(x): av.append(f'{i}: palavra ou travessão proibido em {k}: {x[:60]}')
                if x!=x.strip() or '  ' in x: av.append(f'{i}: espaço sobrando em {k}')
        for k,a,b in (('c',35,60),('i',20,40)):
            if len(set(o[k]))<4: av.append(f'{i}: {k} igual em duas línguas')
            for l,x in zip(LG,o[k]):
                if not a<=n(x)<=b: av.append(f'{i}: {k} {l} com {n(x)} palavras')
        for k,L in (('epoca',EP),('regiao',RE),('tema',TE),('tecnica',TC)):
            if o[k] not in L: av.append(f'{i}: {k}={o[k]}')
        for k in ('id','artista'):
            if not re.fullmatch(r'[a-z0-9-]+',o[k]): av.append(f'{i}: {k}')
        if not isinstance(o['ano'],int): av.append(f'{i}: ano')
        elif o['epoca'][0]=='s' and (o['ano']-1)//100+1!=int(o['epoca'][1:]): av.append(f'{i}: ano fora da época')
        if max(o['w'],o['h'])<1600: av.append(f'{i}: tamanho')
        if not re.match(r'Domínio público|CC0|CC BY|KOGL',o['lic']): av.append(f'{i}: licença')
        if not o['f'] or any(not u.startswith('https://') or not c for u,c in o['f']): av.append(f'{i}: fontes')
        L4=lambda v: dict(zip(LG,v))
        pg='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(o['arq'].replace(' ','_'),safe="(),!:'")
        out.append({'id':i,'arquivo':o['arq'],'w':o['w'],'h':o['h'],'pagina':pg,'autor':L4(o['autor']),'foto':o.get('foto',''),'data':L4(o['data']),'ano':o['ano'],'seculo':SEC[o['epoca']] or 'Século %d'%((o['ano']-1)//100+1),'epoca':o['epoca'],'regiao':o['regiao'],'tema':o['tema'],'tecnica':o['tecnica'],'artista':o['artista'],'povo':o.get('povo',''),'lugar':L4(o['lugar']),'acervo':L4(o['acervo']),'licenca':o['lic'],'link':'','titulo':L4(o['t']),'legenda':L4(o['c']),'importa':L4(o['i']),'alt':L4(o['a']),'aviso':'','fontes':[u for u,_ in o['f']]})
        for k in ('recorte','fora','motivo'):
            if o.get(k): out[-1][k]=o[k]
        md.append(f"## {i}\n- Arquivo: {pg}\n- {o['lic']}, {o['w']} x {o['h']}"+(f", foto de {o['foto']}" if o.get('foto') else '')+'\n'+'\n'.join(f'- {u}\n  confirma: {c}' for u,c in o['f'])+(f"\n- Dúvidas e conferência (28/12): {o['conferir']}" if o.get('conferir') else '')+(f"\n- FORA: {o['motivo']}" if o.get('fora') else '')+'\n')
    if len(out)!=TOTAL: av.append(f'{len(out)} obras, e não {TOTAL}')
    for k in ('id','arquivo'):
        for x,c in Counter(o[k] for o in out).items():
            if c>1: av.append(f'{k} repetido: {x}')
    for x,c in Counter(o['artista'] for o in out if o['artista']!='anonimo').items():
        if c>4: av.append(f'mais de 4 obras de {x}')
    vi=set(); va=set()
    for l in open(os.path.join(D,'../EXISTENTES.md'),encoding='utf8'):
        if l.startswith('- '):
            c=l[2:].rstrip('\n').split(' | '); vi.add(c[0]); va.add(norm(c[-1]))
    if len(vi)<300: av.append('EXISTENTES.md lido pela metade')
    for o in out:
        if o['id'] in vi: av.append('id já existe: '+o['id'])
        if norm(o['arquivo']) in va: av.append('arquivo já existe: '+o['id'])
    for p in glob.glob(os.path.join(D,'../lote*/obras.json')):
        L=os.path.basename(os.path.dirname(p))
        if L=='lote9': continue
        d=json.load(open(p,encoding='utf8')); d=d if isinstance(d,list) else d['obras']
        for y in d:
            for o in out:
                if norm(y.get('arquivo',''))==norm(o['arquivo']) or y.get('id')==o['id']: av.append(f"choque com {L}: {o['id']}")
    json.dump(out,open(os.path.join(D,'obras.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    open(os.path.join(D,'lista-commons.txt'),'w',encoding='utf8').write('\n'.join(o['arquivo'] for o in out)+'\n')
    open(os.path.join(D,'FONTES.md'),'w',encoding='utf8').write('\n'.join(md))
    print(len(out),'obras;',len(vi),'existentes conferidas'); 
    for k in ('tema','regiao','epoca','tecnica'): print(k,dict(Counter(o[k] for o in out)))
    print('\n'.join(av) or 'sem avisos')
main()
