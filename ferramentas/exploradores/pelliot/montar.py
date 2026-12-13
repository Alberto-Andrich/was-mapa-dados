import json,sys,html
sys.path.insert(0,'ferramentas/exploradores/pelliot')
from dados import *
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'
def e(s): return html.escape(s,quote=True).replace('&#x27;','&#39;')
def corpo(l,d,img1,stein):
    ids=['origem','pequim','travessia','gruta-17','feitos','fato-duvida-debate','linha-do-tempo','legado']
    nav=''.join(f"<a href='#{i}' class='dw-nav-a'>{e(t)}</a>" for i,t in zip(ids,d['nav']))
    facts=''.join(f"<div class='dw-fact-l'>{e(a)}</div><div class='dw-fact-v'>{e(b)}</div>" for a,b in d['facts'])
    P=lambda xs:''.join(f"<p class='dw-p'>{e(x)}</p>" for x in xs)
    sec=lambda cls,i,h,body:f"<div class='{cls}' id='{i}'><div class='dw-wrap'><h2 class='dw-h2'>{e(h)}</h2>{body}</div></div>"
    fig2=f"<figure class='dw-fig'><img src='{W}{IMG2}' loading='lazy' alt='{e(d['alt2'])}' class='dw-img'><figcaption class='dw-cap dw-cap'>{e(d['cap2'])}</figcaption></figure>"
    s4=P(d['s4'])
    s4=s4.replace('Aurel Stein', "<a href='/explorers/aurel-stein' class='dw-link'>Aurel Stein</a>",1) if stein else s4
    cards=lambda xs:''.join(f"<div class='dw-card'><h3 class='dw-card-h'>{e(a)}</h3><p class='dw-card-p'>{e(b)}</p></div>" for a,b in xs)
    cp=lambda h,xs:f"<div class='dw-card'><h3 class='dw-card-h'>{e(h)}</h3>"+''.join(f"<p class='dw-card-p'>{e(x)}</p>" for x in xs)+"</div>"
    tl=''.join(f"<div class='dw-tl-item'><div class='dw-tl-dot'></div><div class='dw-tl-y'>{a}</div><div class='dw-tl-t'>{e(b)}</div></div>" for a,b in d['tl'])
    btns=f"<a href='/accidental-discoveries/dunhuang-library-cave' class='dw-btn'>{e(d['btn_d'])}</a>"+(f"<a href='/explorers/aurel-stein' class='dw-btn'>{e(d['btn_s'])}</a>" if stein else '')+f"<a href='/mundo-was/grandes-exploradores-desertos-e-grandes-travessias' class='dw-btn'>{e(d['catpage'])}</a>"
    ld={"@context":"https://schema.org","@type":"Article","headline":d['headline'],"description":d['seo_d'],"image":img1,"inLanguage":d['lang'],"about":{"@type":"Person","name":"Paul Eugène Pelliot","jobTitle":d['job'],"nationality":d['nat'],"birthDate":"1878-05-28","deathDate":"1945-10-26","sameAs":[d['wiki']]},"isPartOf":{"@type":"CollectionPage","name":"Grandes exploradores","url":"https://www.worldadventuresociety.org/mundo-was/grandes-exploradores"},"publisher":{"@type":"Organization","name":"World Adventure Society (WAS)","url":"https://www.worldadventuresociety.org/"},"url":"https://www.worldadventuresociety.org/explorers/paul-pelliot"}
    h=("<div data-rt-embed-type='true'><div class='dw-section'><div class='dw-wrap'>"
       f"<div class='dw-kicker'>{e(d['kicker'])}</div><p class='dw-lead'>{e(d['lead'])}</p><div class='dw-grid2'>"
       f"<figure class='dw-fig-sm'><img src='{img1}' loading='lazy' alt='{e(d['alt1'])}' class='dw-img'><figcaption class='dw-cap dw-cap'>{e(d['cap1'])}</figcaption></figure>"
       f"<div class='dw-facts'>{facts}<div class='dw-nav'>{nav}</div></div></div></div></div>"
       +sec('dw-alt','origem',d['s1h'],P(d['s1'])+fig2)
       +sec('dw-section','pequim',d['s2h'],P(d['s2']))
       +sec('dw-alt','travessia',d['s3h'],P(d['s3']))
       +sec('dw-section','gruta-17',d['s4h'],s4)
       +sec('dw-alt','feitos',d['feitosh'],f"<div class='dw-cards'>{cards(d['feitos'])}</div>")
       +sec('dw-section','fato-duvida-debate',d['fd'],f"<p class='dw-p'>{e(d['fato_intro'])}</p><div class='dw-cards'>"+cp(d['confh'],d['conf'])+cp(d['nconfh'],d['nconf'])+cp(d['debh'],d['debate'])+cp(d['espech'],d['espec'])+"</div>")
       +sec('dw-alt','linha-do-tempo',d['tlh'],f"<div class='dw-tl'>{tl}</div>")
       +sec('dw-section','legado',d['legh'],P(d['leg'])+f"<h3 class='dw-h3'>{e(d['porqueh'])}</h3><p class='dw-p'>{e(d['porque'])}</p><div class='dw-btns'>{btns}</div>")
       +sec('dw-alt','creditos',d['credh'],f"<p class='dw-p'>{e(d['cred'])}</p><p class='dw-small'>{e(d['c1'])} <a href='{C1}' class='dw-link'>{e(d['ver'])}</a></p><p class='dw-small'>{e(d['c2'])} <a href='{C2}' class='dw-link'>{e(d['ver'])}</a></p>")
       +"<script type='application/ld+json'>"+json.dumps(ld,ensure_ascii=False)+"</script></div>")
    return h
def fd(l,img1,foto,stein):
    d=L[l]
    return {'name':'Paul Pelliot','slug':'paul-pelliot','resumo':d['resumo'],'titulo-seo':d['seo_t'],'descricao-seo':d['seo_d'],
      'foto-principal':dict(foto,alt=d['alt1']),'categorias':d['cat'],'categoria-principal':'75fa537366d532796c7205be5c4d0f79',
      'paises':'fr','pais-principal':'fr','publicado-em':'2026-12-13T17:00','kicker-do-card':d['cat']+' · 1878–1945',
      'atualizado-em':'2026-12-13T17:00:00.000Z','icone-do-cabecalho':{'fileId':'6b0c6be4a39f7805db18bf67','url':'https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/6b0c6be4a39f7805db18bf67_6b0c68ce5e8ff86f0c37e348_perereca-travessia.svg'},
      'corpo':corpo(l,d,img1,stein)}
if __name__=='__main__':
    for l in L: print(l,len(corpo(l,L[l],'X',True)))
