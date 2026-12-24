#!/usr/bin/env python3
"""Monta ferramentas/cms/fila/seg-decisoes-1.json a partir de base-cms.json.gz (CMS lido em 24/12/2026, só leitura). Não grava no Webflow."""
import json,gzip,re,os,sys
sys.dont_write_bytecode=True
from textos import *
AQUI=os.path.dirname(os.path.abspath(__file__)); LG=['pt','en','es','fr']
B=json.load(gzip.open(os.path.join(AQUI,'base-cms.json.gz'),'rt',encoding='utf8'))
def fr(s):
    s=re.sub(r' (?=[:;?!»%])','\xa0',s).replace('« ','«\xa0'); return re.sub(r'(?<=\d) (?=\d{3}\b)','\xa0',s)
def T(t,i): return fr(t[i]) if i==3 else t[i]
def sec(h,id):
    m=re.search(r'<section id="%s"[^>]*>'%id,h); assert m,id; return m.start(),h.index('</section>',m.end())+10
def tira(h,id): a,b=sec(h,id); return h[:a]+h[b:]
def classe(h,id,c): r,n=re.subn(r'(<section id="%s" class=")[^"]*'%id,r'\g<1>'+c,h); assert n==1,id; return r
def um(h,a,b): assert h.count(a)==1,(h.count(a),a[:120]); return h.replace(a,b)
def subst(h,a,b):   # aceita espaço comum ou fixo no texto antigo
    r=re.compile(''.join('(?: |\xa0|\u202f|&nbsp;)' if c in ' \xa0' else re.escape(c) for c in a)); assert len(r.findall(h))==1,(len(r.findall(h)),a[:120]); return r.sub(lambda m:b,h)
def bloco(tag,c,x): return f'<{tag} class="{c}">{x}</{tag}>'
def fato(l,v): return bloco('div','dw-fact-l',l)+bloco('div','dw-fact-v',v)
def cartao(img,meta,h,p): return '<div class="ds-card">'+img+'<div class="ds-card-body">'+(bloco('div','ds-meta',meta) if meta else '')+bloco('h3','dw-card-h',h)+bloco('p','dw-card-p',p)+'</div></div>'
EL=re.compile(r'<(p|li|div|h3|h2) class="(?:dw-lead|dw-p|dw-small|dw-card-p|dw-card-h|ds-li|ds-note|ds-meta)"[^>]*>(.*?)</\1>',re.S)
def nz(s): return re.sub(r'<[^>]*>','',s).replace('\xa0',' ').replace('\u202f',' ').replace('&nbsp;',' ')
def els(h): return [(m.start(2),m.end(2)) for m in EL.finditer(h)]
def nav(h,L): 
    a=h.index('<div class="dw-nav">'); b=h.index('</div>',a)+6; return h[:a]+'<div class="dw-nav">'+''.join(f'<a href="#{i}" class="dw-nav-a">{t}</a>' for i,t in L)+'</div>'+h[b:]
def rot(h,id): m=re.search(r'<a href="#%s" class="dw-nav-a">(.*?)</a>'%id,h); return m[1]
def aviso(D,i): return f'<section id="aviso" class="ds-sec-alt"><div class="dw-wrap">'+bloco('h2','dw-h2',SIT[i])+'<div class="dw-grid2"><div>'+''.join(bloco('p','dw-p',T(p,i)) for p in D['aviso'])+'</div><div class="dw-facts">'+''.join(fato(T(l,i),T(v,i)) for l,v in D['fatos'])+'</div></div></div></section>'
def fontes(D,i): return ''.join(f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{T(t,i)}</a></p>' for u,t in D['fontes'])
def ld(h,desc,head):
    a=h.index('<script type="application/ld+json">')+35; b=h.index('</script>',a); J=json.loads(h[a:b]); g=J['@graph']
    g[0]['description']=desc; g[0].pop('touristType',None); g[0].pop('isAccessibleForFree',None); g[1]['headline']=head; g[1]['dateModified']='2026-12-24'
    return h[:a]+json.dumps(J,ensure_ascii=False,separators=(',',':'))+h[b:]
def lead(h,novo): return re.sub(r'<p class="dw-lead">.*?</p>',lambda m:bloco('p','dw-lead',novo),h,count=1,flags=re.S)
def topo(h,nota):   # aviso logo depois da linha pequena do cabeçalho; tira o que havia
    m=re.search(r'<div class="ds-note">.*?</div>',h[:h.index('dw-grid2')],re.S); assert m; h=h[:m.start()]+h[m.end():]
    m=re.search(r'<div class="dw-kicker">.*?</div>',h); return h[:m.end()]+bloco('div','ds-note',nota)+h[m.end():]
def intro(h,ps):    # os dois parágrafos de abertura
    a=h.index('<div class="dw-grid2"><div>')+27; b=h.index('</div>',a); L=re.findall(r'<p class="dw-p">.*?</p>',h[a:b],re.S); assert len(L)==2 and ''.join(L)==h[a:b]
    return h[:a]+''.join(bloco('p','dw-p',p) if p else x for p,x in zip(ps,L))+h[b:]
def fatos1(h,fora,novo):  # quadro do começo: tira os n últimos e põe um
    a=h.index('<div class="dw-facts">')+22; b=h.index('</div></div>',a)+6; F=re.findall(r'<div class="dw-fact-l">.*?</div><div class="dw-fact-v">.*?</div>',h[a:b],re.S); assert ''.join(F)==h[a:b]
    return h[:a]+''.join(F[:len(F)-fora])+novo+h[b:]
def cred(h,D,i,fora):
    a,b=sec(h,'creditos'); s=h[a:b]; s=re.sub(r'<p class="dw-p">.*?</p>',lambda m:bloco('p','dw-p',T(D['creditos'],i))+fontes(D,i),s,count=1,flags=re.S)
    for u in fora: s,n=re.subn(r'<p class="dw-small"><a href="%s"[^>]*>.*?</a></p>'%re.escape(u),'',s); assert n==1,u
    # sem mapa na página: sai o crédito do mapa
    s,n=re.subn(r'(Commons, [^<]*?\.) (?:Mapa|Map|Carte)\xa0?\s?:? ?[^<]*?(?=</p>)',r'\1',s); assert n==1,n
    return h[:a]+s+h[b:]
def elbrus(h,i):
    N={k:rot(h,k) for k in('natureza','historia','no-mundo','galeria')}
    h=topo(lead(h,T(E['lead'],i)),T(E['nota'],i)); h=intro(h,[T(E['p1'],i),T(E['p2'],i)]); h=fatos1(h,2,fato(VIAGEM[i],T(E['viagem'],i)))
    a,b=sec(h,'o-que-fazer'); imgs=[]
    for c in h[a:b].split('<div class="ds-card">')[1:]: m=re.match(r'<img[^>]*>',c); imgs.append(m[0] if m else '')
    assert len(imgs)==7 and all(imgs[k] for k in E['cartoes'])
    mont='<section id="o-que-fazer" class="dw-section"><div class="dw-wrap">'+bloco('h2','dw-h2',T(E['montanha'],i))+bloco('p','dw-p',T(E['montanha_p'],i))+'<div class="dw-cards">'+''.join(cartao(imgs[k],T(c[0],i),T(c[1],i),T(c[2],i)) for k,c in E['cartoes'].items())+'</div>'+bloco('h3','dw-h3',T(E['perigos_h'],i))+'<div class="dw-cards">'+''.join(cartao('','',T(t,i),T(p,i)) for t,p in E['perigos'])+'</div></div></section>'
    h=h[:a]+aviso(E,i)+mont+h[b:]
    for s in('mapa','roteiros','quando-ir','como-chegar','custos','seguranca','por-perto'): h=tira(h,s)
    h=classe(h,'natureza','ds-sec-alt'); h=classe(h,'historia','dw-section')
    a,b=sec(h,'historia'); s=h[a:b]; it=re.findall(r'<div class="dw-tl-item">.*?</div></div>',s,re.S)[-1]; assert '2025' in it
    novo='<div class="dw-tl-item"><div class="dw-tl-dot"></div>'+bloco('div','dw-tl-y',E['tl'][0][i])+bloco('div','dw-tl-t',T(E['tl'][1],i))+'</div>'; h=h[:a]+um(s,it,it+novo)+h[b:]
    h=nav(h,[('aviso',SIT[i]),('o-que-fazer',T(E['montanha'],i)),('natureza',N['natureza']),('historia',N['historia']),('no-mundo',N['no-mundo']),('galeria',N['galeria'])])
    h=cred(h,E,i,['https://russiable.com/climbing-elbrus-visa-permits/','https://www.eng.kavkaz-uzel.eu/articles/74939'])
    # créditos das fotos dos cartões: nomes novos, sai a foto do teleférico
    p=re.search(r'<p class="dw-small">(?:Fotos dos|Card photos|Fotos de las|Photos des cartes).*?</p>',h,re.S)[0]; q=p
    ps=re.split(r'(?<=</a>)\xa0?\s?; ',q[len('<p class="dw-small">'):-5]); assert len(ps)==6,len(ps)
    ini,_,r0=re.match(r'([^:]*?\xa0?:) ([^:]*?\xa0?:) (.*)$',ps[0],re.S).groups()
    resto=lambda x:re.match(r'[^:]*?: (.*)$',x,re.S)[1]
    dois='\xa0:' if i==3 else ':'; sep='\xa0; ' if i==3 else '; '
    ks=[0,1,2,4,5]; tx=[r0]+[resto(ps[k]) for k in ks[1:]]
    q='<p class="dw-small">'+ini+' '+sep.join(T(E['cartoes'][k][1],i)+dois+' '+x for k,x in zip(ks,tx)).rstrip('.')+'.</p>'
    h=um(h,p,q)
    return ld(h,E['desc'][i],E['head'][i])
def asmara(h,i):
    hist=rot(h,'historia'); h=topo(lead(h,T(A['lead'],i)),T(A['nota'],i))
    o,n=A['p2fim'][i]; h=um(h,o,n); h=fatos1(h,0,fato(VIAGEM[i],T(A['viagem'],i)))
    a,b=sec(h,'o-que-fazer'); s=h[a:b]; c0=s.index('<div class="dw-cards">'); cards=s[c0:s.rindex('</div></section>')]
    M=re.findall(r'<div class="ds-meta">.*?</div>',cards); assert len(M)==4
    for m,x in zip(M,A['metas']): cards=um(cards,m,bloco('div','ds-meta',x[i]))
    cards=um(cards,A['impero'][i][0],A['impero'][i][1])
    a2,b2=sec(h,'natureza'); clima=re.findall(r'<p class="dw-p">.*?</p>',h[a2:b2],re.S)[0]
    h=h[:a]+aviso(A,i)+h[b:]
    for x in('mapa','quando-ir','como-chegar','custos','seguranca','natureza'): h=tira(h,x)
    a,b=sec(h,'historia'); s=h[a:b]; P=re.findall(r'<p class="dw-p">.*?</p>',s,re.S); assert len(P)==3
    s=um(s,P[0],P[0]+clima); s=um(s,P[1],P[1]+bloco('h3','dw-h3',A['predios'][i])+cards); h=h[:a]+s+h[b:]
    h=nav(h,[('aviso',SIT[i]),('historia',hist)]); h=cred(h,A,i,[])
    return ld(h,nz(T(A['lead'],i)),A['head'][i])
def cinco(s,H):
    for op,ini,D in G[s]:
        X=[els(h) for h in H]; assert len({len(x) for x in X})==1
        K=[k for k,(a,b) in enumerate(X[0]) if nz(H[0][a:b]).startswith(ini)]; assert len(K)==1,(s,ini,len(K))
        for i in range(4):
            a,b=X[i][K[0]]; el=H[i][a:b]
            if op=='app': el=el.rstrip()+T(D,i)
            elif op=='set': el=T(D,i)
            elif op=='sub': el=subst(el,D[i][0],T(D[i],1) if i!=3 else fr(D[i][1]))
            elif op=='cartao-fora':
                h=H[i]; p=h.rindex('<div class="ds-card">',0,a); q=h.index('</div></div>',b)+12; assert h[p:q].count('ds-card-body')==1; H[i]=h[:p]+h[q:]; continue
            H[i]=H[i][:a]+el+H[i][b:]
    return H
def monta():
    N={}
    for s,f,D in(('mount-elbrus',elbrus,E),('asmara',asmara,A)):
        for i,l in enumerate(LG): N[s+'|'+l]={'corpo':f(B[s+'|'+l]['fieldData']['corpo'],i),'resumo':T(D['resumo'],i),'titulo-seo':D['titulo'][i],'descricao-seo':D['desc'][i]}
    for s in G:
        for l,h in zip(LG,cinco(s,[B[s+'|'+l]['fieldData']['corpo'] for l in LG])): N[s+'|'+l]={'corpo':h}
    return N
if __name__=='__main__':
    N=monta(); it=[dict(id=B[k]['id'],cmsLocaleId=B[k]['cmsLocaleId'],fieldData={**v,'atualizado-em':'2026-12-24T12:00:00.000Z'}) for k,v in N.items()]
    p=os.path.join(AQUI,'..','..','cms','fila','seg-decisoes-1.json'); json.dump({'colecao':'6b0837c81c01a8c7356ac72e','itens':it},open(p,'w',encoding='utf8'),ensure_ascii=False); print(len(it),'itens',os.path.getsize(p))
