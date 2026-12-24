#!/usr/bin/env python3
"""Teste das filas seg-leitura2c-*.json contra a cópia do CMS. Sai com erro se algo falhar. Uso: python3 testa.py"""
import json,re,sys,glob,os,difflib
sys.dont_write_bytecode=True
from html.parser import HTMLParser
from leitor import *; from motor import nz,mapa; from segs import segs; from ajustes import E as AJ,CONF
import es_tu
FILA=os.path.join(AQUI,'..','..','cms','fila'); C=base(); S=trocas(); IX={(v['id'],v['cmsLocaleId']):k for k,v in C.items()}
VOID={'img','br','hr','input','meta','link','source'}
class H(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=False); s.p=[];s.e=[]
    def handle_starttag(s,t,a):
        if t not in VOID: s.p.append(t)
    def handle_endtag(s,t):
        if t in VOID: return
        if s.p and s.p[-1]==t: s.p.pop()
        else: s.e.append(t)
def abertas(x): h=H(); h.feed(x); return h.p,h.e
ld=lambda x:re.findall(r'<script type=.application/ld\+json.>(.*?)</script>',x,re.S)
tags=lambda x:re.findall(r'<[a-zA-Z/][^>]*>',x)
txt=lambda x:re.sub(r'\s+',' ',nz(mapa(x)[0]))
erros=[]; vis={}; tot=0
def er(*a): erros.append(a); print('ERRO',*a)
for p in sorted(glob.glob(os.path.join(FILA,'seg-leitura2c-[456].json'))):
    d=json.load(open(p,encoding='utf8')); assert d['colecao']=='6b0837c81c01a8c7356ac72e' and len(d['itens'])<=50,p
    for it in d['itens']:
        k=IX[(it['id'],it['cmsLocaleId'])]
        if k in vis: er(k,'repetido')
        vis[k]=it['fieldData']
if set(vis)!={s+'|'+l for s in ORD for l in LG}: er('itens a mais ou a menos',len(vis))
if any('tassili' in k for k in vis): er('tassili na fila')
MES='january|february|march|april|may|june|july|august|september|october|november|december'
pal=lambda z:set(re.findall(r'\w{4,}',z.lower()))
for s in ORD:
    idx={}
    for l in LG:
        k=s+'|'+l; f=vis[k]; f0=C[k]['fieldData']; a,b=f0['corpo'],f['corpo']; tot+=1
        if not set(f)<={'corpo','atualizado-em','resumo','descricao-seo'}: er(k,'campo',set(f))
        if any(f[c]==f0.get(c) for c in f): er(k,'campo igual na fila')
        if abertas(b)!=([],[]): er(k,'tags',abertas(b))
        if ld(a)!=ld(b): er(k,'json-ld mudou')
        for j in ld(b): json.loads(j)
        i=re.findall(r'''\bid=['"]([^'"]+)''',b)
        if len(i)!=len(set(i)): er(k,'id repetido')
        M_=[(i_,t_) for o_,i_,t_ in AJ.get(s,[]) if o_=='mes']   # barra dos meses: só estas cores mudam
        if M_:
            q=a.index('ds-months'); L_=[x for x in re.finditer(r'ds-m-(hi|mid|lo)',a[q:q+4000])][:12]
            for i_,t_ in sorted(M_,key=lambda z:-int(z[0])): x=L_[int(i_)-1]; a=a[:q+x.start(1)]+t_+a[q+x.end(1):]
        A,B=tags(a),tags(b)   # nenhuma tag some, menos o link da fonte trocada no Rinjani
        for o,i0,i1,j0,j1 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
            # de propósito: negrito das datas antigas (aconcagua 1) e link da notícia de 2017 (villarrica 10)
            if o in('delete','replace') and not (s=='aconcagua' and all('strong' in x for x in A[i0:i1])) and not (s=='villarrica-volcano' and all('cnnchile' in x for x in A[i0:i1])): er(k,'tag perdida',A[i0:i1][:4])
        if l=='es':
            for v_,n_ in es_tu.BOTOES: a=a.replace(v_,n_)
        if l=='es' and ('escriba a la WAS' in a or s=='salvador'): a=es_tu.html_tu(a)   # a passagem para tú é conferida à parte
        T=txt(b); x0=[x[2] for x in segs(a)]; x1=[x[2] for x in segs(b)]; idx[l]=(x0,x1); y0=set(x0)
        novo=' \n'.join(x for x in x1 if x not in y0)
        for ruim in ('(sem mudan',' // ','(acrescentar','  ','**'):
            if ruim in novo: er(k,'sobra',ruim)
        for t in S[s]:
            nn=' '.join(nz(x) for y in t['pares'] for x in y[2].values())+' '.join(nz(TT[l] if isinstance(TT[l],str) else TT[l][1]) for _,_,TT in AJ.get(s,[]) if isinstance(TT,dict))
            for dep,v,n in t['pares']:
                v,n=nz(v[l]),nz(n[l])
                if not dep and v!=n and len(v)>25 and v in T and v not in nn: er(k,t['n'],'texto antigo ainda na página:',v[:80])
        if l=='es':
            for m in re.finditer(r'\b(ustedes|usted|escriba a|lleve|confirme|consulte|explore|conozca|su país|su pasaporte)\b',T,re.I): 
                if not re.search(r'\bque( cada tramo)?$',T[:m.start()].strip()): er(k,'usted:',T[max(0,m.start()-40):m.end()+30])
    if len({len(v[1]) for v in idx.values()})!=1: er(s,'elementos desalinhados'); continue
    mud={}
    for l in LG:   # toda palavra nova tem de vir de uma troca, de um ajuste, da conferência ou da passagem para "tú"
        F=[nz(n[l]) for t in S[s] for _,_,n in t['pares']]+[nz(TT[l] if isinstance(TT[l],str) else TT[l][1]) for _,_,TT in AJ.get(s,[]) if isinstance(TT,dict)]+[nz(CONF[l])]+(['Avisos oficiais Official advice Avisos oficiales Avis officiels'] if s=='kaziranga-national-park' else [])+(['Segurança no país Safety in the country Seguridad en el país Sécurité dans le pays'])
        W=set().union(*map(pal,F))|set(MES.split('|')); x0,x1=idx[l]; m=set()
        for o,i0,i1,j0,j1 in difflib.SequenceMatcher(None,[nz(z) for z in x0],[nz(z) for z in x1],autojunk=False).get_opcodes():
            if o=='equal': continue
            if o=='delete': er(s,l,'elemento sumiu',x0[i0:i1])
            for j in range(j0,j1):
                m.add(j); v=x0[i0+j-j0] if j-j0<i1-i0 else ''
                sobra=pal(nz(x1[j]))-pal(nz(v))-W
                if sobra: er(s,l,'palavra sem origem',sobra,x1[j][:80])
        mud[l]=m
    for l in LG[1:]:
        if mud[l]!=mud['pt']: print('aviso',s,l,'mudou só aqui:',[idx[l][1][j][:90] for j in sorted(mud[l]-mud['pt'])][:4],'| só no pt:',[idx['pt'][1][j][:90] for j in sorted(mud['pt']-mud[l])][:4])
print('itens',tot,'guias',tot//4,'erros',len(erros)); sys.exit(bool(erros))
