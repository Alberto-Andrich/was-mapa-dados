#!/usr/bin/env python3
"""Lote 8 (mar e água). Junta partes/p*.py em obras.json, lista-commons.txt e FONTES.md, e confere tudo, também contra EXISTENTES.md e os outros lotes. Uso: python3 -B montar.py"""
import glob, html, importlib.util, json, os, re, sys, urllib.parse
sys.dont_write_bytecode = True
D=os.path.dirname(os.path.abspath(__file__)); LG=['pt','en','es','fr']
EP='rupestre antiguidade medieval s15 s16 s17 s18 s19 s20'.split()
RE='americas africa europa oriente asia oceania artico antartica ceu'.split()
TE='gente animais plantas lugares montanha gelo mar navios ceu corpo maquinas mitos'.split()
TC='pintura-rupestre relevo mural iluminura desenho aquarela pintura xilogravura gravura litografia rolo ceramica mapa'.split()
PROIB=re.compile(r"[—–]|obra-prima|masterpiece|obra maestra|chef-d’œuvre|icônic|iconic|icónic|iconique|fascinant|fascinating",re.I)
n=lambda x: len([w for w in x.split() if re.search(r'\w',w)])
norm=lambda f: urllib.parse.unquote(html.unescape(f)).replace('_',' ').strip().lower()
def mod(p):
    s=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
chave=mod(os.path.join(D,'../../fotos-leves/commons.py')).chave
def epoca(a): return 'antiguidade' if a<500 else 'medieval' if a<1400 else 's%d'%((a-1)//100+1)
def main():
    ent=[]; av=[]; out=[]
    for p in sorted(glob.glob(os.path.join(D,'partes/p*.py'))): ent+=mod(p).OBRAS
    md=['# Fontes do lote 8 (mar e água)\n\n"confirma" é o que se leu na página ou no trecho da busca, em 28/12/2026. Nome, tamanho e licença vieram da API do Commons, aberta no navegador da nuvem. As imagens foram olhadas uma a uma, a 1600 px, em 28/12/2026 (ver IMAGENS.md).\n']
    for o in ent:
        i=o['id']
        for k in ('autor','data','lugar','acervo','t','c','i','a')+(('aviso',) if o.get('aviso') else ()):
            v=o[k]
            if not(isinstance(v,list) and len(v)==4 and all(isinstance(x,str) and x.strip() for x in v)): av.append(f'{i}: {k} sem 4 línguas')
            for x in v:
                if PROIB.search(x): av.append(f'{i}: palavra ou travessão proibido em {k}: {x[:60]}')
        for k,a,b in (('c',35,60),('i',20,40)):
            for l,x in zip(LG,o[k]):
                if not a<=n(x)<=b: av.append(f'{i}: {k} {l} com {n(x)} palavras')
        ep=epoca(o['ano'])
        for v,L in ((ep,EP),(o['regiao'],RE),(o['tema'],TE),(o['tecnica'],TC)):
            if v not in L: av.append(f'{i}: valor {v}')
        for k in ('id','artista'):
            if not re.fullmatch(r'[a-z0-9-]+',o[k]): av.append(f'{i}: {k}')
        if not re.fullmatch(r'[a-z0-9-]*',o['povo']): av.append(f'{i}: povo')
        if max(o['w'],o['h'])<1600: av.append(f'{i}: tamanho')
        if not o['fontes'] or len(o['conf'])!=len(o['fontes']): av.append(f'{i}: fontes/conf')
        r=o.get('recorte')
        if r and not(len(r)==4 and all(0<=x<=1 for x in r) and r[0]+r[2]<=1.0001 and r[1]+r[3]<=1.0001): av.append(f'{i}: recorte')
        L4=lambda v: dict(zip(LG,v))
        pg='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(o['arq'].replace(' ','_'),safe="(),!:'")
        x={'id':i,'arquivo':o['arq'],'w':o['w'],'h':o['h'],'pagina':pg,'autor':L4(o['autor']),'foto':o['foto'],'data':L4(o['data']),'ano':o['ano'],'seculo':'Século %d'%((o['ano']-1)//100+1),'epoca':ep,'regiao':o['regiao'],'tema':o['tema'],'tecnica':o['tecnica'],'artista':o['artista'],'povo':o['povo'],'lugar':L4(o['lugar']),'acervo':L4(o['acervo']),'licenca':o['lic'],'link':'','titulo':L4(o['t']),'legenda':L4(o['c']),'importa':L4(o['i']),'alt':L4(o['a']),'aviso':L4(o['aviso']) if o.get('aviso') else '','fontes':o['fontes'],'chave':chave(o['arq'])}
        if r: x['recorte']=r
        if o.get('fora'): x['fora']=True; x['motivo']=o['motivo']
        out.append(x)
        md.append(f"## {i}\n- Arquivo: {pg}\n- {o['lic']}, {o['w']} x {o['h']}"+(f", foto de {o['foto']}" if o['foto'] else '')+'\n'+'\n'.join(f'- {f}\n  confirma: {c}' for f,c in zip(o['fontes'],o['conf']))+(f"\n- A conferir: {o['conferir']}" if o.get('conferir') else '')+'\n')
    ids=[x['id'] for x in out]; arqs=[norm(x['arquivo']) for x in out]
    for L,k in ((ids,'id'),(arqs,'arquivo')):
        for v in {v for v in L if L.count(v)>1}: av.append(f'{k} repetido: {v}')
    for a in {x['artista'] for x in out if x['artista']!='anonimo'}:
        if sum(x['artista']==a for x in out)>4: av.append(f'mais de 4 de {a}')
    vi=set(); va=set()
    for l in open(os.path.join(D,'../EXISTENTES.md'),encoding='utf8'):
        if l.startswith('- '):
            p=l[2:].rstrip('\n').split(' | '); vi.add(p[0].strip()); va.add(norm(p[-1]))
    for x in out:
        if x['id'] in vi: av.append('id já existe: '+x['id'])
        if norm(x['arquivo']) in va: av.append('arquivo já existe: '+x['id'])
    for q in glob.glob(os.path.join(D,'../lote*/obras.json')):
        if os.path.basename(os.path.dirname(os.path.abspath(q)))==os.path.basename(D): continue
        d=json.load(open(q,encoding='utf8')); d=d if isinstance(d,list) else d['obras']
        for y in d:
            for x in out:
                if norm(y.get('arquivo',''))==norm(x['arquivo']) or y.get('id')==x['id']: av.append(f"choque com {q.split('/')[-2]}: {x['id']}")
    json.dump(out,open(os.path.join(D,'obras.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    open(os.path.join(D,'lista-commons.txt'),'w',encoding='utf8').write('\n'.join(x['arquivo'] for x in out)+'\n')
    open(os.path.join(D,'FONTES.md'),'w',encoding='utf8').write('\n'.join(md))
    print(len(out),'obras; comparadas com',len(vi),'existentes'); print('\n'.join(av) or 'sem avisos')
main()
