"""Monta uma história das séries nas 4 línguas e grava a fila do CMS.
Uso: python3 ferramentas/series/monta.py sobreviventes ata"""
import importlib, json, os, sys, urllib.parse
R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R)
L=['pt','en','es','fr']
LOC={'pt':'64deae2f4b5dc28b318084c2','en':'6b084c5316d65d07bf2c66dc','es':'6b084c5316d65d07bf2c66dd','fr':'6b0db0cbbd280a2da6c9d11f'}
PRE={'pt':'','en':'/en','es':'/es','fr':'/fr'}
SER={'sobreviventes':{'col':'6b2c800d7b43ded2a36bdc8b','nome':{'pt':'Sobreviventes','en':'Survivors','es':'Supervivientes','fr':'Survivants'}},
 'misterios':{'col':'6b2c800ee0488ff0c5f956ec','nome':{'pt':'Mistérios sem Resposta','en':'Unsolved Mysteries','es':'Misterios sin Respuesta','fr':'Mystères sans réponse'}}}
FON={'pt':'Fontes','en':'Sources','es':'Fuentes','fr':'Sources'}
AS={'pt':'Escrito com IA, com fontes citadas. O Conselho Editorial lê uma amostra das páginas · Publicado em 24 dez. 2026',
 'en':'Written with AI, with sources cited. The Editorial Council reviews a sample of the pages · Published 24 Dec 2026',
 'es':'Escrito con IA, con fuentes citadas. El Consejo Editorial lee una muestra de las páginas · Publicado el 24 dic. 2026',
 'fr':'Écrit avec l’IA, sources citées. Le Conseil éditorial relit un échantillon des pages · Publié le 24 déc. 2026'}
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'
esc=lambda s:s.replace('&','&amp;').replace('"','&quot;')
def corpo(d,l,s):
    f=d['foto']; u=W+f['chave']
    pag='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f['arquivo'].replace(' ','_'))
    h='<div data-rt-embed-type="true"><section id="inicio" class="dw-section"><div class="dw-wrap">'
    h+=f'<figure class="dw-fig rd-abertura"><img src="{u}-1600.webp" srcset="{u}-800.webp 800w, {u}-1600.webp {f.get("w",1600)}w" sizes="(max-width:820px) 100vw, 820px" alt="{esc(f["alt"][l])}" class="dw-img" fetchpriority="high"><figcaption class="dw-cap">{f["leg"][l]} <a href="{pag}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>'
    h+=f'<div class="dw-kicker">{s["nome"][l]} · {d["onde"][l]} · {d["quando"][l]}</div><p class="dw-lead">{d["lead"][l]}</p>'
    for t,x in d['corpo'][l]:
        if t=='h': h+=f'<h2 class="dw-h2">{x}</h2>'
        elif t=='n': h+=f'<div class="ds-note">{x}</div>'
        elif t=='l': h+='<ul class="ds-list">'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
        else: h+=f'<p class="dw-p">{x.replace("href=\"/","href=\""+PRE[l]+"/")}</p>'
    h+=f'<p class="dw-small"><strong>{FON[l]}:</strong> '+' · '.join(f'<a href="{b}" class="dw-link" target="_blank" rel="noopener">{a}</a>' for a,b in d['fontes'])+'</p>'
    h+=f'<p class="dw-small">World Adventure Society · {AS[l]}</p></div></section>'
    ld={'@context':'https://schema.org','@type':'Article','headline':d['nome'][l],'description':d['seo_d'][l],'image':u+'-1600.webp','datePublished':'2026-12-24','inLanguage':{'pt':'pt-BR'}.get(l,l),'mainEntityOfPage':f'https://www.worldadventuresociety.org{PRE[l]}/{ {"sobreviventes":"survivors","misterios":"unsolved-mysteries"}[S] }/{d["slug"]}','author':{'@type':'Organization','name':'World Adventure Society'},'publisher':{'@type':'Organization','name':'World Adventure Society'}}
    return h+'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script></div>'
if __name__=='__main__':
    S,n=sys.argv[1:3]; s=SER[S]; d=importlib.import_module(f'{S}.{n}').D
    it=[]
    for l in L:
        assert len(d['seo_t'][l])<=65,(l,len(d['seo_t'][l])); assert len(d['seo_d'][l])<=160,(l,len(d['seo_d'][l])); assert len(d['resumo'][l])<=300,(l,len(d['resumo'][l]))
        fd={'name':d['nome'][l],'slug':d['slug'],'chapeu':f"{s['nome'][l]} · {d['onde'][l]}",'resumo':d['resumo'][l],'titulo-seo':d['seo_t'][l],'descricao-seo':d['seo_d'][l],'corpo':corpo(d,l,s),'quando':d['quando'][l],'onde':d['onde'][l],'foto-do-worker':W+d['foto']['chave']+'-1600.webp','atualizado-em':'2026-12-24T12:00:00.000Z'}
        it.append({'id':d['id'],'cmsLocaleId':LOC[l],'fieldData':fd}); print(l,len(fd['corpo']))
    json.dump({'colecao':s['col'],'itens':it},open(R+f'/../cms/fila/serie-{n}.json','w'),ensure_ascii=False)
