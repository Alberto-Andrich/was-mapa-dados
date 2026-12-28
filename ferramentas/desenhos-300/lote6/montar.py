#!/usr/bin/env python3
"""Junta partes/p*.py em obras.json, lista-commons.txt e FONTES.md, e confere tudo. Uso: python3 -B montar.py"""
import glob, importlib.util, json, os, re, sys, urllib.parse
sys.dont_write_bytecode = True
D = os.path.dirname(os.path.abspath(__file__)); LG = ['pt','en','es','fr']
EP='rupestre antiguidade medieval s15 s16 s17 s18 s19 s20'.split()
RE='americas africa europa oriente asia oceania artico antartica ceu'.split()
TE='gente animais plantas lugares montanha gelo mar navios ceu corpo maquinas mitos'.split()
TC='pintura-rupestre relevo mural iluminura desenho aquarela pintura xilogravura gravura litografia rolo ceramica mapa'.split()
PROIB=re.compile(r"[—–]|obra-prima|masterpiece|obra maestra|chef-d’œuvre|icônic|iconic|icónic|iconique|fascinant|fascinating", re.I)
def n(x): return len([w for w in x.split() if re.search(r'\w', w)])
def carrega(p):
    s=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.OBRAS
# trocadas porque os lotes 1 e 2 já trazem a mesma obra (mapa da Babilônia, papiro de Turim, fólio 1 do Mendoza, corredores moches)
FORA={'corredores-moche','mapa-mundi-babilonico','mapa-minas-turim','fundacao-tenochtitlan'}
IM=json.load(open(os.path.join(D,'partes/imagens.json'),encoding='utf8'))  # chave, w e h da imagem 1600; fora e motivo; recorte = x, y, largura e altura em fração
def main():
    ent=[]; av=[]
    for p in sorted(glob.glob(os.path.join(D,'partes/p*.py')), key=lambda x:int(re.search(r'p(\d+)\.py',x).group(1))): ent+=carrega(p)
    ent=[o for o in ent if o['id'] not in FORA]
    out=[]; md=['# Fontes do lote 6\n\nTudo por busca na internet: "confirma" é o que o trecho lido da página diz. O Commons não abre nesta sessão: nome, tamanho e licença vieram do resultado da busca. As imagens foram olhadas uma a uma em 28/12/2026 (ver IMAGENS.md); o tamanho abaixo é o do arquivo original.\n']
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
        for k,L in (('epoca',EP),('regiao',RE),('tema',TE),('tecnica',TC)):
            if o[k] not in L: av.append(f'{i}: {k}={o[k]}')
        if not re.fullmatch(r'[a-z0-9-]+',o['povo']): av.append(f'{i}: povo')
        if not re.fullmatch(r'[a-z0-9-]+',o['artista']): av.append(f'{i}: artista')
        if o['w'] and max(o['w'],o['h'])<1600: av.append(f'{i}: tamanho')
        if not isinstance(o['ano'],int): av.append(f'{i}: ano')
        if not o['fontes'] or len(o['conf'])!=len(o['fontes']): av.append(f'{i}: fontes/conf')
        L4=lambda v: dict(zip(LG,v))
        pg='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(o['arq'].replace(' ','_'),safe="(),!:'")
        out.append({'id':i,'arquivo':o['arq'],'w':o['w'],'h':o['h'],'pagina':pg,'autor':L4(o['autor']),'foto':o['foto'],'data':L4(o['data']),'ano':o['ano'],'seculo':o['sec'],'epoca':o['epoca'],'regiao':o['regiao'],'tema':o['tema'],'tecnica':o['tecnica'],'artista':o['artista'],'povo':o['povo'],'lugar':L4(o['lugar']),'acervo':L4(o['acervo']),'licenca':o['lic'],'link':'','titulo':L4(o['t']),'legenda':L4(o['c']),'importa':L4(o['i']),'alt':L4(o['a']),'aviso':L4(o['aviso']) if o.get('aviso') else '','fontes':o['fontes']})
        g=IM.get(i)
        if not g: av.append(f'{i}: sem imagem em partes/imagens.json')
        else:
            out[-1].update(g)
            for z in ('1600','800'):
                if not os.path.exists(os.path.join(D,'../../../v1/leves-h/%s-%s.webp'%(g['chave'],z))): av.append(f'{i}: falta a imagem {z}')
            r=g.get('recorte')
            if r and not(len(r)==4 and all(0<=x<=1 for x in r) and r[0]+r[2]<=1.0001 and r[1]+r[3]<=1.0001): av.append(f'{i}: recorte')
            if not g.get('fora') and 'onferir' in o['lic']: av.append(f'{i}: licença sem prova')
        md.append(f"## {i}\n- Arquivo: {pg}\n- {o['lic']}, {o['w']} x {o['h']}"+(f", foto de {o['foto']}" if o['foto'] else '')+'\n'+'\n'.join(f'- {f}\n  confirma: {c}' for f,c in zip(o['fontes'],o['conf']))+(f"\n- Dúvidas e conferência (28/12): {o['conferir']}" if o.get('conferir') else '')+'\n')
    ids=[x['id'] for x in out]; velhas=json.load(open(os.path.join(D,'../../desenhos-ilustracoes-2026-12-28/obras.json'),encoding='utf8'))['obras']
    vi={x['id'] for x in velhas}; va={x['arquivo'] for x in velhas}
    for x in out:
        if ids.count(x['id'])>1 or x['id'] in vi: av.append('id repetido '+x['id'])
        if x['arquivo'] in va: av.append('arquivo já nas 60 '+x['id'])
    for x in {x['arquivo'] for x in out}:
        if [y['arquivo'] for y in out].count(x)>1: av.append('arquivo repetido '+x)
    for q in glob.glob(os.path.join(D,'../lote[!6]*/obras.json')):
        d=json.load(open(q,encoding='utf8')); d=d if isinstance(d,list) else d['obras']
        for y in d:
            for x in out:
                if y.get('arquivo')==x['arquivo'] or y.get('id')==x['id']: av.append(f"choque com {q.split('/')[-2]}: {x['id']}")
    json.dump(out,open(os.path.join(D,'obras.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    open(os.path.join(D,'lista-commons.txt'),'w',encoding='utf8').write('\n'.join(x['arquivo'] for x in out)+'\n')
    open(os.path.join(D,'FONTES.md'),'w',encoding='utf8').write('\n'.join(md))
    print(len(out),'obras,',sum(1 for x in out if x.get('fora')),'fora'); print('\n'.join(av) or 'sem avisos')
main()
