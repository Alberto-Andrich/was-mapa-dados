#!/usr/bin/env python3
"""Junta partes/p*.py do lote 10 em obras.json, lista-commons.txt e FONTES.md, e confere tudo. Uso: python3 -B montar.py"""
import glob, html, importlib.util, json, os, re, sys, unicodedata, urllib.parse
sys.dont_write_bytecode=True
D=os.path.dirname(os.path.abspath(__file__)); LG=['pt','en','es','fr']; TOTAL=44
EP='rupestre antiguidade medieval s15 s16 s17 s18 s19 s20'.split()
RE='americas africa europa oriente asia oceania artico antartica ceu'.split()
TE='gente animais plantas lugares montanha gelo mar navios ceu corpo maquinas mitos'.split()
TC='pintura-rupestre relevo mural iluminura desenho aquarela pintura xilogravura gravura litografia rolo ceramica mapa'.split()
LIC={'Domínio público','CC0','CC BY-SA 2.0','CC BY-SA 3.0','CC BY-SA 4.0','CC BY 2.0','CC BY 3.0','CC BY 4.0'}
PROIB=re.compile(r"[—–]|obra-prima|masterpiece|obra maestra|chef-d’œuvre|icônic|iconic|icónic|iconique|fascinant|fascinating|não é só|\bnão só\b",re.I)
def n(x): return len([w for w in x.split() if re.search(r'\w',w)])
def chave(a): return unicodedata.normalize('NFC',html.unescape(urllib.parse.unquote(a))).replace('_',' ').strip()
def carrega(p):
    s=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.OBRAS
def epoca_do_ano(a):
    if a<500: return 'antiguidade'
    if a<1400: return 'medieval'
    return 's%d'%((a-1)//100+1)
def main():
    av=[]; out=[]; ent=[]
    for p in sorted(glob.glob(os.path.join(D,'partes/p*.py'))): ent+=carrega(p)
    md=['# Fontes do lote 10\n\n"Confirma" é o que se leu na página, no trecho da busca ou no texto do museu copiado na página do arquivo no Commons. Licença e tamanho vieram da API do Commons em 28/12/2026.\n']
    for o in ent:
        i=o['id']
        for k in ('autor','data','lugar','acervo'):
            if isinstance(o[k],str): o[k]=[o[k]]*4
        for k in ('autor','data','lugar','acervo','t','c','i','a')+(('aviso',) if o.get('aviso') else ()):
            v=o[k]
            if not(isinstance(v,list) and len(v)==4 and all(isinstance(x,str) and x.strip() for x in v)): av.append(f'{i}: {k} sem 4 línguas'); continue
            if k in('t','c','i','a','aviso') and len(set(v))<4: av.append(f'{i}: {k} com línguas iguais')
            for x in v:
                if PROIB.search(x): av.append(f'{i}: proibido em {k}: {PROIB.search(x).group()} em {x[:50]}')
        for k,a,b in (('c',35,60),('i',20,40)):
            for l,x in zip(LG,o[k]):
                if not a<=n(x)<=b: av.append(f'{i}: {k} {l} com {n(x)} palavras')
        for k,L in (('epoca',EP),('regiao',RE),('tema',TE),('tecnica',TC)):
            if o[k] not in L: av.append(f'{i}: {k}={o[k]}')
        if o['epoca']!=epoca_do_ano(o['ano']): av.append(f"{i}: ano {o['ano']} não bate com {o['epoca']}")
        if not re.fullmatch(r'[a-z0-9-]+',i): av.append(f'{i}: id')
        if not re.fullmatch(r'[a-z0-9-]*',o['povo']): av.append(f'{i}: povo')
        if not re.fullmatch(r'[a-z0-9-]+',o['artista']): av.append(f'{i}: artista')
        if max(o['w'],o['h'])<1600: av.append(f'{i}: tamanho')
        if o['lic'] not in LIC: av.append(f'{i}: licença')
        if o['lic'].startswith('CC BY') and not o.get('foto'): av.append(f'{i}: falta crédito da foto')
        if not o['fontes'] or len(o['conf'])!=len(o['fontes']): av.append(f'{i}: fontes/conf')
        L4=lambda v: dict(zip(LG,v))
        pg='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(o['arq'].replace(' ','_'),safe="(),!:'")
        out.append({'id':i,'arquivo':o['arq'],'w':o['w'],'h':o['h'],'pagina':pg,'autor':L4(o['autor']),'foto':o.get('foto',''),'data':L4(o['data']),'ano':o['ano'],'seculo':o['sec'],'epoca':o['epoca'],'regiao':o['regiao'],'tema':o['tema'],'tecnica':o['tecnica'],'artista':o['artista'],'povo':o['povo'],'lugar':L4(o['lugar']),'acervo':L4(o['acervo']),'licenca':o['lic'],'link':'','titulo':L4(o['t']),'legenda':L4(o['c']),'importa':L4(o['i']),'alt':L4(o['a']),'aviso':L4(o['aviso']) if o.get('aviso') else '','fontes':o['fontes']})
        if o.get('recorte'):
            r=o['recorte']; out[-1]['recorte']=r
            if not(len(r)==4 and all(0<=x<=1 for x in r) and r[0]+r[2]<=1.0001 and r[1]+r[3]<=1.0001): av.append(f'{i}: recorte')
        if o.get('fora'): out[-1]['fora']=True; out[-1]['motivo']=o['motivo']
        md.append(f"## {i}\n- Arquivo: {pg}\n- {o['lic']}, {o['w']} x {o['h']}"+(f", foto de {o['foto']}" if o.get('foto') else '')+'\n'+'\n'.join(f'- {f}\n  confirma: {c}' for f,c in zip(o['fontes'],o['conf']))+(f"\n- Dúvidas e conferência: {o['conferir']}" if o.get('conferir') else '')+'\n')
    if len(out)!=TOTAL: av.append(f'{len(out)} obras, e não {TOTAL}')
    ids=[x['id'] for x in out]; arq=[chave(x['arquivo']) for x in out]
    for x in set(ids):
        if ids.count(x)>1: av.append('id repetido '+x)
    for x in set(arq):
        if arq.count(x)>1: av.append('arquivo repetido '+x)
    vi=set(); va=set()
    for l in open(os.path.join(D,'../EXISTENTES.md'),encoding='utf8'):
        if l.startswith('- '):
            c=l[2:].rstrip('\n').split(' | '); vi.add(c[0].strip()); va.add(chave(c[-1]))
    if len(vi)<328: av.append(f'EXISTENTES.md lido só com {len(vi)} ids')
    for q in glob.glob(os.path.join(D,'../lote*/obras.json')):
        if os.path.dirname(os.path.abspath(q))==D: continue
        d=json.load(open(q,encoding='utf8')); d=d if isinstance(d,list) else d['obras']
        for y in d: vi.add(y.get('id')); va.add(chave(y.get('arquivo','')))
    for x,a in zip(ids,arq):
        if x in vi: av.append('id já existe '+x)
        if a in va: av.append('arquivo já existe '+x)
    for a in {o['artista'] for o in ent}-{'anonimo'}:
        if sum(o['artista']==a for o in ent)>4: av.append('mais de 4 de '+a)
    json.dump(out,open(os.path.join(D,'obras.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    open(os.path.join(D,'lista-commons.txt'),'w',encoding='utf8').write('\n'.join(x['arquivo'] for x in out)+'\n')
    open(os.path.join(D,'FONTES.md'),'w',encoding='utf8').write('\n'.join(md))
    import collections
    print(len(out),'obras,',sum(1 for x in out if x.get('fora')),'fora;',len(vi),'ids conferidos;',dict(collections.Counter(o['regiao'] for o in ent)))
    print('\n'.join(av) or 'sem avisos')
main()
