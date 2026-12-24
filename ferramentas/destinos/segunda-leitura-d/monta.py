#!/usr/bin/env python3
"""Aplica conta2/segunda-leitura.md + ajustes.py + es_tu.py sobre a cópia do CMS e gera as filas seg-leitura2d-N.json.
Uso: python3 monta.py [--so-trocas] ; não grava no Webflow. Exceções: imprime e para aquele item."""
import json,re,sys,os
from leitor import *; from motor import *; from segs import segs; from ajustes import E as AJ,CONF
sys.dont_write_bytecode=True
COL='6b0837c81c01a8c7356ac72e'; FILA=os.path.join(AQUI,'..','..','cms','fila')
# item novo com título próprio (o arquivo escreve "Título. texto" ou só diz o título em "Onde")
TITULO={}
NOVO_CARTAO=set()
ORDEM={'christoffelpark|4':0,'cumberland-gap-national-historical-park|1':9}
AVISO=re.compile(r'^((?:Avisos? oficia|Official advice|Avis officiel)[^.]{0,30})\. (.*)$',re.S)   # 'Avisos oficiais. …' em 'item novo' vira cartão
NEGRITO={}
NOVO_FATO=set()
def maiusc(s): return s[:1].upper()+s[1:]
def acrescenta(h,a,b,lg,ch,feitos,onde=''):
    p,t,ix,s,e=acha(h,a); b=tipo(b,h,lg); q="'" if "<div class='dw-wrap'>" in h else '"'; c=lambda n:f'class={q}{n}{q}'
    tag,a0,a1,f0,f1=bloco(h,s,e); ab=h[a0:a1]
    par=None; pre=''
    if ' // ' in b:   # "Título // texto. Outro título // texto"
        L=[x.strip() for x in b.split(' // ')]
        if '. ' in L[0]: pre,L[0]=L[0].rsplit('. ',1); pre=' '+pre+'.'   # frase antes do título: fica no cartão que já existe
        par=[L[0]]
        for x in L[1:-1]: t0,t1=x.rsplit('. ',1); par+=[t0+'.',t1]
        par.append(L[-1])
    elif 'dw-card-p' in ab and 'novo' in onde and AVISO.match(b): m=AVISO.match(b); par=[m[1],m[2]]
    if ch in TITULO: par=[TITULO[ch][lg],b]
    elif ch in NOVO_CARTAO:
        m=re.match(r'^([^.:]{3,60}?)(?:\.|\xa0?:) (.*)$',b,re.S); par=[m[1],maiusc(m[2])]
    elif ch in NOVO_FATO:
        m=re.match(r'^([^.:]{3,60}?)\xa0?: (.*)$',b,re.S); par=[m[1],m[2]]
    if 'dw-fact-v' in ab and par: assert len(par)==2; novo=f"<div {c('dw-fact-l')}>{par[0]}</div><div {c('dw-fact-v')}>{par[1]}</div>"; pos=f1
    elif 'dw-tl-t' in ab:
        m=re.match(r'^(\d{4})\xa0?: (.*)$',b); novo=f"<div {c('dw-tl-item')}><div {c('dw-tl-dot')}></div><div {c('dw-tl-y')}>{m[1]}</div><div {c('dw-tl-t')}>{maiusc(m[2])}</div></div>"; assert h[f1:f1+6]=='</div>'; pos=f1+6
    elif 'dw-card-p' in ab and par:
        assert h[f1:f1+12]=='</div></div>',h[f1:f1+40]; pos=f1+12
        assert len(par)%2==0,par
        novo=''.join(f"<div {c('ds-card')}><div {c('ds-card-body')}><h3 {c('dw-card-h')}>{par[i]}</h3><p {c('dw-card-p')}>{par[i+1]}</p></div></div>" for i in range(0,len(par),2))
    elif 'dw-fact-v' in ab and re.match(r'^\s*;',b): novo=b.lstrip() if lg!='fr' else '\xa0'+b.strip(); pos=e
    elif 'dw-lead' in ab and not par: novo=' '+b; pos=f0
    elif tag=='li' and par: assert len(par)==2; novo=f"{ab}{par[0]}. {par[1]}</li>"; pos=f1
    elif tag=='li' and not par: novo=f"{ab}{b}</li>"; pos=f1
    elif 'dw-p' in ab and not par: novo=f"{ab}{b}</p>"; pos=f1
    elif ('dw-card-p' in ab or 'ds-note' in ab) and not par: novo=' '+b; pos=e
    else: raise NaoCasou('acréscimo sem regra: '+ab)
    if pre: assert 'dw-card-p' in ab and (lg,nz(a)) not in feitos; h=h[:e]+pre+h[e:]; pos+=len(pre)
    k=(lg,nz(a))   # vários acréscimos na mesma frase: na ordem dos números
    if k in feitos and pos==h.index(feitos[k][0]): pos+=len(feitos[k][1])
    ant=feitos.get(k,('',''))[1]; feitos[k]=(ant+novo,ant+novo)
    return h[:pos]+novo+h[pos:]
EXATO={'cape-horn|1','eisriesenwelt|1'}   # valor curto que se repete: vale o elemento inteiro
SOLTA=set()                                                                       # negrito no miolo do texto que saiu
def troca_ch(h,a,b,lg,ch):
    if ch in EXATO:
        K=[x for x in segs(h) if x[2]==nz(a)]
        if len(K)!=1: raise NaoCasou(f'{len(K)} elementos iguais a {a}')
        i,j,_=K[0]; return h[:i]+tipo(b,h,lg)+h[j:]
    if ch in SOLTA: return troca(h,a,b,lg,True)
    if ch in NEGRITO:
        w=NEGRITO[ch][lg]; assert b.count(w)>=1; k=b.index(w); return troca(h,a,b,lg,True).replace(b[k-12:k]+w,b[k-12:k]+'<strong>'+w+'</strong>',1)
    return troca(h,a,b,lg)
def aplica(C,S,so=None,pula=()):
    """devolve {slug|lg: fieldData novo} e a lista de exceções"""
    N={};X=[]
    for s in ORD:
        for lg in LG: N[s+'|'+lg]=dict(C[s+'|'+lg]['fieldData'])
        feitos={}
        for t in sorted(S[s],key=lambda t:ORDEM.get(f"{s}|{t['n']}",t['n'])):
            ch=f"{s}|{t['n']}"
            if ch in pula: continue
            for i,(dep,a,b) in enumerate(t['pares']):
                for lg in LG:
                    f=N[s+'|'+lg]
                    try: f['corpo']=acrescenta(f['corpo'],a[lg],b[lg],lg,ch,feitos,t['onde']) if dep else troca_ch(f['corpo'],a[lg],b[lg],lg,ch)
                    except (NaoCasou,AssertionError,KeyError,AttributeError) as e: X.append((ch,i,lg,repr(e)[:400]))
    return N,X
MESES='January February March April May June July August September October November December'.split()
def data_en(txt,mdy):
    """datas em inglês no estilo da página; dd/mm/aaaa vira data por extenso (09/11 confunde leitor dos EUA)"""
    f=lambda dia,mes,ano:f'{mes} {dia}, {ano}' if mdy else f'{dia} {mes} {ano}'
    txt=re.sub(r'\b(\d{1,2})/(\d{1,2})/(20\d\d)\b',lambda m:f(int(m[1]),MESES[int(m[2])-1],m[3]) if int(m[2])<=12 else m[0],txt)
    if mdy: txt=re.sub(r'\b(\d{1,2}) (%s) (20\d\d)\b'%'|'.join(MESES),lambda m:f(int(m[1]),m[2],m[3]),txt)
    else: txt=re.sub(r'\b(%s) (\d{1,2}), (20\d\d)\b'%'|'.join(MESES),lambda m:f(int(m[2]),m[1],m[3]),txt)
    return txt
def estilo_mdy(h): return len(re.findall(r'\b(%s) \d{1,2}, 20\d\d'%'|'.join(MESES),h))>=len(re.findall(r'\b\d{1,2} (%s) 20\d\d'%'|'.join(MESES),h))
def ajusta(N,s,X):
    """aplica ajustes.py: o elemento é achado pelo começo em português e pela mesma posição nas outras línguas"""
    for n,(op,ini,T) in enumerate(AJ.get(s,[])):
        try:
            if op=='fld':
                for lg in LG:
                    v=N[s+'|'+lg][ini]; a,b=T[lg]; a2=next((x for x in (a,a.replace("'","’"),a.replace("’","'"),tipo(a,v,lg)) if v.count(x)==1),None)
                    if a2 is None: raise NaoCasou(f'{lg} campo {ini}: {a} | {v}')
                    N[s+'|'+lg][ini]=v.replace(a2,tipo(b,v,lg))
                continue
            if op=='pre':
                for lg in LG: N[s+'|'+lg][ini]=tipo(T[lg],'’',lg)+' '+N[s+'|'+lg][ini]
                continue
            if op=='mes':   # cor do mês na barra: ini='5' (maio), T='mid'
                for lg in LG:
                    h=N[s+'|'+lg]['corpo']; i=h.index('ds-months'); L=list(re.finditer(r'ds-m-(hi|mid|lo)',h[i:i+4000]))[:12]; assert len(L)==12
                    x=L[int(ini)-1]; assert x[1]!=T; N[s+'|'+lg]['corpo']=h[:i+x.start(1)]+T+h[i+x.end(1):]
                continue
            if op=='html':
                for lg in LG:
                    h=N[s+'|'+lg]['corpo']; assert h.count(T[lg][0])==1; N[s+'|'+lg]['corpo']=h.replace(*T[lg])
                continue
            if op=='topo':
                for lg in LG:
                    h=N[s+'|'+lg]['corpo']; q="'" if "<div class='dw-wrap'>" in h else '"'; m=re.search(r"""<div class=['"]dw-kicker['"]>[^<]*</div>""",h); assert m
                    r,resto=re.match(r'^([^:]*?\s?:) (.*)$',tipo(T[lg],h,lg)).groups()
                    N[s+'|'+lg]['corpo']=h[:m.end()]+f'<div class={q}ds-note{q}><strong>{r}</strong> {resto}</div>'+h[m.end():]
                continue
            Sg={lg:segs(N[s+'|'+lg]['corpo']) for lg in LG}; assert len({len(x) for x in Sg.values()})==1
            K=[i for i,x in enumerate(Sg['pt']) if (x[2]==ini if op=='sub1' else x[2].startswith(ini))]
            if len(K)!=1: raise NaoCasou(f'{len(K)} elementos: {ini}')
            for lg in LG:
                h=N[s+'|'+lg]['corpo']; a,b,t=Sg[lg][K[0]]; el=h[a:b]
                if op=='app': el=el.rstrip()+' '+tipo(T[lg],h,lg)
                elif op=='set': assert '<' not in re.sub(r'< ?\d','',el),el; el=tipo(T[lg],h,lg)
                else: el=troca(el,T[lg][0],T[lg][1],lg)
                N[s+'|'+lg]['corpo']=h[:a]+el+h[b:]
        except (NaoCasou,AssertionError) as e: X.append((s,'ajuste',n,ini[:40],repr(e)[:300]))
SEM_CONF={'port-lockroy','vernadsky-station'}   # páginas sem a frase de conferência no fim
def conferido(N,s,X):
    if s in SEM_CONF: return
    Sg={lg:segs(N[s+'|'+lg]['corpo']) for lg in LG}; K=[i for i,x in enumerate(Sg['pt']) if x[2].endswith('escreva para a WAS.') or x[2].startswith('Informações conferidas em fontes oficiais')]
    if len(K)!=1: X.append((s,'conferido',len(K))); return
    for lg in LG:
        h=N[s+'|'+lg]['corpo']; a,b,t=Sg[lg][K[0]]; N[s+'|'+lg]['corpo']=h[:b]+' '+CONF[lg]+h[b:]
def datas(N,C,s):
    k=s+'|en'; velho={x[2] for x in segs(C[k]['fieldData']['corpo'])}; h=N[k]['corpo']; mdy=estilo_mdy(C[k]['fieldData']['corpo'])
    for a,b,t in reversed(segs(h)):
        if t not in velho and 'escreva' not in t: h=h[:a]+data_en(h[a:b],mdy)+h[b:]
    N[k]['corpo']=h
def tudo():
    C=base();N,X=aplica(C,trocas())
    for s in ORD: ajusta(N,s,X); conferido(N,s,X); datas(N,C,s)
    try: import es_tu; es_tu.converte(N,C,ORD,X)
    except ModuleNotFoundError: pass
    return C,N,X
if __name__=='__main__':
    C,N,X=tudo()
    for x in X: print('EXCEÇÃO',*x)
    S=trocas(); print('trocas',sum(len(S[s]) for s in ORD),'pares',sum(len(t['pares']) for s in ORD for t in S[s]),'ajustes',sum(map(len,AJ.values())),'exceções',len(X))
    if X: sys.exit('há exceções: filas não geradas')
    if 'filas' in sys.argv:
        O=cms()
        for n,L in enumerate(LOTES):
            I=[]
            for s in L:
                for lg in LG:
                    k=s+'|'+lg; f0=O[k]['fieldData']; f={c:v for c,v in N[k].items() if v!=f0.get(c)}; assert 'corpo' in f; f['atualizado-em']='2026-12-24T15:00:00.000Z'
                    I.append({'id':C[k]['id'],'cmsLocaleId':C[k]['cmsLocaleId'],'fieldData':f})
            p=os.path.join(FILA,f'seg-leitura2d-{n+1}.json'); json.dump({'colecao':COL,'itens':I},open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1); print(os.path.basename(p),len(I),os.path.getsize(p))
