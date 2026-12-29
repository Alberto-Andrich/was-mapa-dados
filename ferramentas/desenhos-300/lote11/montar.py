#!/usr/bin/env python3
"""Junta partes/p*.py em obras.json, lista-commons.txt e FONTES.md, e confere tudo, também contra EXISTENTES.md e os outros lotes. Uso: python3 -B montar.py"""
import glob, html, importlib.util, json, os, re, sys, urllib.parse
sys.dont_write_bytecode = True
D=os.path.dirname(os.path.abspath(__file__)); LG=['pt','en','es','fr']; TOTAL=42
EP='rupestre antiguidade medieval s15 s16 s17 s18 s19 s20'.split()
RE='americas africa europa oriente asia oceania artico antartica ceu'.split()
TE='gente animais plantas lugares montanha gelo mar navios ceu corpo maquinas mitos'.split()
TC='pintura-rupestre relevo mural iluminura desenho aquarela pintura xilogravura gravura litografia rolo ceramica mapa'.split()
LIC={'Domínio público','CC0','CC BY 2.0','CC BY 4.0','CC BY-SA 4.0'}
PROIB=re.compile(r"[—–]|obra-prima|masterpiece|obra maestra|chef-d’œuvre|icônic|iconic|icónic|iconique|fascinant|fascinating",re.I)
CAMPOS=('autor','data','lugar','acervo','t','c','i','a')
def n(x): return len([w for w in x.split() if re.search(r'\w',w)])
def carrega(p):
    s=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.OBRAS
def norma(a): return html.unescape(urllib.parse.unquote(a)).replace('_',' ').strip().lower()
def main():
    ent=[]; av=[]
    for p in sorted(glob.glob(os.path.join(D,'partes/p*.py'))): ent+=carrega(p)
    if len(ent)!=TOTAL: av.append(f'são {len(ent)} obras, e não {TOTAL}')
    ei=set(); ea=set()
    for l in open(os.path.join(D,'../EXISTENTES.md'),encoding='utf8'):
        if l.startswith('- '):
            c=l[2:].rstrip('\n').split(' | '); ei.add(c[0].strip()); ea.add(norma(c[-1]))
    if len(ei)<300: av.append(f'EXISTENTES.md lido pela metade: {len(ei)}')
    out=[]; md=['# Fontes do lote 11\n\n"confirma" é o que o trecho lido da página diz, por busca na internet em 28/12/2026. Nome do arquivo, tamanho e licença foram lidos na API do Commons, no navegador da nuvem, no mesmo dia. As imagens foram olhadas uma a uma, a 1600 px, em 28/12/2026 (ver IMAGENS.md).\n']
    for o in ent:
        i=o['id']
        for k in CAMPOS:
            v=o[k]=[o[k]]*4 if isinstance(o[k],str) else o[k]
            if not(len(v)==4 and all(isinstance(x,str) and x.strip() for x in v)): av.append(f'{i}: {k} sem 4 línguas')
            for x in v:
                if PROIB.search(x): av.append(f'{i}: palavra ou travessão proibido em {k}: {x[:60]}')
            if k in 'tcia' and len(set(v))<4: av.append(f'{i}: {k} repetido entre línguas')
        for k,a,b in (('c',35,60),('i',20,40)):
            for l,x in zip(LG,o[k]):
                if not a<=n(x)<=b: av.append(f'{i}: {k} {l} com {n(x)} palavras')
        for k,L in (('epoca',EP),('regiao',RE),('tema',TE),('tecnica',TC)):
            if o[k] not in L: av.append(f'{i}: {k}={o[k]}')
        if not re.fullmatch(r'[a-z0-9-]+',i) or not re.fullmatch(r'[a-z0-9-]*',o['povo']) or not re.fullmatch(r'[a-z0-9-]+',o['artista']): av.append(f'{i}: id, povo ou artista')
        if max(o['w'],o['h'])<1600: av.append(f'{i}: tamanho')
        if not isinstance(o['ano'],int): av.append(f'{i}: ano')
        if o['lic'] not in LIC: av.append(f"{i}: licença {o['lic']}")
        if not o['fontes'] or len(o['conf'])!=len(o['fontes']): av.append(f'{i}: fontes/conf')
        if i in ei: av.append(f'{i}: id já está na página')
        if norma(o['arq']) in ea: av.append(f'{i}: arquivo já está na página')
        L4=lambda v: dict(zip(LG,v))
        pg='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(o['arq'].replace(' ','_'),safe="(),!:'")
        x={'id':i,'arquivo':o['arq'],'w':o['w'],'h':o['h'],'pagina':pg,'autor':L4(o['autor']),'foto':o['foto'],'data':L4(o['data']),'ano':o['ano'],'seculo':o['sec'],'epoca':o['epoca'],'regiao':o['regiao'],'tema':o['tema'],'tecnica':o['tecnica'],'artista':o['artista'],'povo':o['povo'],'lugar':L4(o['lugar']),'acervo':L4(o['acervo']),'licenca':o['lic'],'link':'','titulo':L4(o['t']),'legenda':L4(o['c']),'importa':L4(o['i']),'alt':L4(o['a']),'aviso':'','fontes':o['fontes']}
        if o.get('recorte'): x['recorte']=o['recorte']
        if o.get('fora'): x['fora']=True; x['motivo']=o['motivo']
        out.append(x)
        md.append(f"## {i}\n- Arquivo: {pg}\n- {o['lic']}, {o['w']} x {o['h']}"+(f", foto de {o['foto']}" if o['foto'] else '')+'\n'+'\n'.join(f'- {f}\n  confirma: {c}' for f,c in zip(o['fontes'],o['conf']))+(f"\n- A conferir: {o['conferir']}" if o.get('conferir') else '')+'\n')
    ids=[x['id'] for x in out]; ars=[norma(x['arquivo']) for x in out]
    av+=[f'id repetido {x}' for x in set(ids) if ids.count(x)>1]+[f'arquivo repetido {x}' for x in set(ars) if ars.count(x)>1]
    for a in {x['artista'] for x in out if x['artista']!='anonimo'}:
        if sum(x['artista']==a for x in out)>4: av.append(f'mais de 4 obras de {a}')
    for q in glob.glob(os.path.join(D,'../lote*/obras.json')):
        if os.path.dirname(os.path.abspath(q))==D: continue
        d=json.load(open(q,encoding='utf8')); d=d if isinstance(d,list) else d['obras']
        for y in d:
            if y.get('id') in ids or norma(y.get('arquivo','')) in ars: av.append(f"choque com {q.split('/')[-2]}: {y.get('id')}")
    json.dump(out,open(os.path.join(D,'obras.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    open(os.path.join(D,'lista-commons.txt'),'w',encoding='utf8').write('\n'.join(x['arquivo'] for x in out)+'\n')
    open(os.path.join(D,'FONTES.md'),'w',encoding='utf8').write('\n'.join(md))
    print(len(out),'obras,',sum(1 for x in out if x.get('fora')),'fora;',len(ei),'existentes comparadas'); print('\n'.join(av) or 'sem avisos')
main()
