#!/usr/bin/env python3
"""Tarefa 2: monta ../../cms/fila/refeitos-1.json (Marajó e Uyuni, 4 línguas) com marajo.txt, uyuni.txt, fontes.py e a base do CMS.
Vêm da base sem mudança: linha do topo, foto e crédito, menu, mapa, 'Para continuar', dados para o Google (só a data muda) e os itens de segurança gravados hoje. Não grava no Webflow."""
import json,gzip,re,sys
sys.dont_write_bytecode=True
from motor import tipo
from fontes import F,TROCAS
B=json.load(gzip.open('base-cms.json.gz','rt',encoding='utf8'));LG=['pt','en','es','fr']
def le(p):
    D={}
    for b in open(p,encoding='utf8').read().split('\n@'):
        L=[x for x in b.strip().lstrip('@').split('\n') if x.strip()]; assert len(L)==5,(p,L[0],len(L)); assert L[0] not in D; D[L[0]]=L[1:]
    return D
def sec(h,i): a=re.search(r'<section id="%s"[^>]*>'%i,h).start(); return h[a:h.index('</section>',a)+10]
CONFIG={
'marajo-island':dict(txt='marajo.txt',cart=7,cheg=3,cus=2,q=2,nat=2,hist=4,tl=5,meses='lo lo lo lo lo mid mid hi hi hi hi mid'.split(),
  seg=['seg_mare',5,'seg_malaria','seg_chagas','seg_socorro',0,1,3,4,6],usa_antigo={0,1,3,4,5,6}),
'salar-de-uyuni':dict(txt='uyuni.txt',cart=6,cheg=5,cus=3,q=3,nat=3,hist=4,tl=5,meses='hi hi hi mid lo lo lo lo mid mid mid mid'.split(),
  seg=[0,'seg_onde','seg_remedio',3,2,1,4,'seg_sos'],usa_antigo={0,1,2,3,4}),
}
def monta(s,li):
    lg=LG[li]; C=CONFIG[s]; f=B[s+'|'+lg]['fieldData']; h=f['corpo']; D=le(C['txt'])
    x=lambda k:tipo(D[k][li],'’',lg) if lg=='fr' else D[k][li].replace("'",'’')
    cam=lambda k,n:[y.strip() for y in x(k).split(' | ' if ' | ' in x(k) else '|')] if len(x(k).split(' | '))==n else (_ for _ in ()).throw(AssertionError((s,lg,k)))
    P=lambda t:f'<p class="dw-p">{t}</p>'
    card=lambda m,t,p:'<div class="ds-card"><div class="ds-card-body">'+(f'<div class="ds-meta">{m}</div>' if m else '')+f'<h3 class="dw-card-h">{t}</h3><p class="dw-card-p">{p}</p></div></div>'
    S={i:sec(h,i) for i in('inicio','o-que-fazer','mapa','quando-ir','como-chegar','custos','seguranca','natureza','historia','relacionados','creditos')}
    H={i:re.search(r'<h2 class="dw-h2">.*?</h2>',S[i])[0] for i in S if i!='inicio'}
    abre=lambda i:re.match(r'<section[^>]*>',S[i])[0]+'<div class="dw-wrap">'+H[i]
    fecha='</div></section>'
    ini=S['inicio']; kick=re.search(r'<div class="dw-kicker">.*?</div>',ini)[0]; fig=re.search(r'<figure class="ds-hero">.*?</figure>',ini,re.S)[0]; nav=re.search(r'<div class="dw-nav">.*?</div>',ini)[0]
    fat=''.join('<div class="dw-fact-l">%s</div><div class="dw-fact-v">%s</div>'%tuple(cam(f'f{n}',2)) for n in range(1,7))
    st=''.join('<div class="dw-stat"><div class="dw-stat-n">%s</div><div class="dw-stat-t">%s</div></div>'%tuple(cam(f's{n}',2)) for n in range(1,5))
    o=f'<section id="inicio" class="dw-section"><div class="dw-wrap">{kick}<p class="dw-lead">{x("lead")}</p>{fig}<div class="dw-grid2"><div>{P(x("p1"))}{P(x("p2"))}</div><div class="dw-facts">{fat}</div></div><div class="dw-stats">{st}</div>{nav}{fecha}'
    o+=abre('o-que-fazer')+P(x('fazer'))+'<div class="dw-cards">'+''.join(card(*cam(f'c{n}',3)) for n in range(1,C['cart']+1))+'</div>'+fecha
    o+=S['mapa']
    nomes=re.findall(r'<div class="ds-m-\w+">(.*?)</div>',S['quando-ir']); assert len(nomes)==12
    lh,lm,ll=cam('leg',3)
    o+=abre('quando-ir')+''.join(P(x(f'q{n}')) for n in range(1,C['q']+1))+'<div class="ds-months">'+''.join(f'<div class="ds-m-{c}">{n}</div>' for c,n in zip(C['meses'],nomes))+'</div>'
    o+=f'<p class="dw-small"><span class="ds-key-hi">■</span> {lh}  ·  <span class="ds-key-mid">■</span> {lm}  ·  <span class="ds-key-lo">■</span> {ll}</p>'+fecha
    o+=abre('como-chegar')+P(x('chegar'))+'<div class="dw-cards">'+''.join(card('',*cam(f'g{n}',2)) for n in range(1,C['cheg']+1))+'</div>'+fecha
    o+=abre('custos')+''.join(P(x(f'cus{n}')) for n in range(1,C['cus']+1))+fecha
    old=re.findall(r'<li class="ds-li">(.*?)</li>',S['seguranca'],re.S)
    for k in range(len(old)):
        for a,b in TROCAS.get((s,k,lg),[]):
            if lg=='fr': a,b=tipo(a,'’',lg),tipo(b,'’',lg)
            v=old[k] if a in old[k] else old[k].replace('\xa0',' '); assert v.count(a)==1,(s,k,lg,a); old[k]=v.replace(a,b)
    o+=abre('seguranca')+'<ul class="ds-list">'+''.join(f'<li class="ds-li">{old[k] if isinstance(k,int) else x(k)}</li>' for k in C['seg'])+'</ul>'+fecha
    o+=abre('natureza')+''.join(P(x(f'nat{n}')) for n in range(1,C['nat']+1))+fecha
    tl=''.join('<div class="dw-tl-item"><div class="dw-tl-dot"></div><div class="dw-tl-y">%s</div><div class="dw-tl-t">%s</div></div>'%tuple(cam(f't{n}',2)) for n in range(1,C['tl']+1))
    o+=abre('historia')+''.join(P(x(f'h{n}')) for n in range(1,C['hist']+1))+f'<div class="dw-tl">{tl}</div>'+fecha
    o+=S['relacionados']
    cr=S['creditos']; conf=re.search(r'<p class="dw-p">(.*?)</p>',cr)[1]; c2=re.sub(r'\b17(?=[ \xa0](?:de )?(?:dezembro|December|diciembre|décembre))','24',conf,count=1); assert c2!=conf
    c2=re.sub(r'(?<=WAS\.)\s.*$','',c2); fim=cr[cr.rindex('<p class="dw-small">'):]; assert 'Natural Earth' in fim
    o+=abre('creditos')+P(c2)+''.join(f'<p class="dw-small"><a href="{u[0]}" class="dw-link" target="_blank" rel="noopener">{tipo(u[li+1],"’",lg) if lg=="fr" else u[li+1]}</a></p>' for u in F[s])+fim
    ld=h[h.index('</section>',h.index('id="creditos"'))+10:]; ld2=ld.replace('"dateModified":"2026-12-17"','"dateModified":"2026-12-24"'); assert ld2!=ld
    return {'corpo':'<div data-rt-embed-type="true">'+o+ld2,'resumo':x('resumo'),'descricao-seo':x('descricao'),'atualizado-em':'2026-12-24T18:00:00.000Z'}
if __name__=='__main__':
    I=[{'id':B[s+'|'+lg]['id'],'cmsLocaleId':B[s+'|'+lg]['cmsLocaleId'],'fieldData':monta(s,li)} for s in CONFIG for li,lg in enumerate(LG)]
    json.dump({'colecao':'6b0837c81c01a8c7356ac72e','itens':I},open('../../cms/fila/refeitos-1.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(len(I),[len(i['fieldData']['corpo']) for i in I],[(len(i['fieldData']['resumo']),len(i['fieldData']['descricao-seo'])) for i in I])
