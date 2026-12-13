# Gera o campo "corpo" dos perfis de Heróis Invisíveis (coleção Grandes exploradores, mesmo template).
# Uso: python3 render.py  -> escreve saida/<slug>-<lang>.json com fieldData pronto para o CMS.
import json, html, os, importlib
W='https://was-mapa-dados.albertoandrich.workers.dev/v1/leves-h/'
L={
 'pt':dict(k='Heróis Invisíveis',nome='Nome',nasc='Nascimento',morte='Morte',oficio='Ofício',feito='Grande feito',mapa='Mapa',fato='Fato, dúvida e especulação',tl='Linha do tempo',leg='Legado',
   fh='O que é fato, o que é dúvida, o que é especulação',fi='Separamos o que as fontes confirmam do que ainda é discutido e do que é só hipótese ou lenda.',c1='Confirmado',c2='Não confirmado',c3='Especulação',
   porq='Por que é um herói invisível para a WAS',cred='Créditos das imagens e fontes',ver='Ver no Commons',btn1='Conheça os Heróis Invisíveis',url='/mundo-was/herois-invisiveis',inl='pt-BR'),
 'en':dict(k='Invisible Heroes',nome='Name',nasc='Born',morte='Died',oficio='Occupation',feito='Great achievement',mapa='Map',fato='Fact, doubt and speculation',tl='Timeline',leg='Legacy',
   fh='What is fact, what is doubt, what is speculation',fi='We separate what the sources confirm from what is still debated and from what is only a hypothesis or a legend.',c1='Confirmed',c2='Not confirmed',c3='Speculation',
   porq='Why WAS counts him as an invisible hero',cred='Image credits and sources',ver='View on Commons',btn1='Meet the Invisible Heroes',url='/en/mundo-was/herois-invisiveis',inl='en'),
 'es':dict(k='Héroes Invisibles',nome='Nombre',nasc='Nacimiento',morte='Muerte',oficio='Oficio',feito='Gran logro',mapa='Mapa',fato='Hecho, duda y especulación',tl='Cronología',leg='Legado',
   fh='Qué es hecho, qué es duda, qué es especulación',fi='Separamos lo que confirman las fuentes de lo que aún se discute y de lo que es solo hipótesis o leyenda.',c1='Confirmado',c2='No confirmado',c3='Especulación',
   porq='Por qué es un héroe invisible para la WAS',cred='Créditos de las imágenes y fuentes',ver='Ver en Commons',btn1='Conoce a los Héroes Invisibles',url='/es/mundo-was/herois-invisiveis',inl='es'),
 'fr':dict(k='Héros invisibles',nome='Nom',nasc='Naissance',morte='Mort',oficio='Métier',feito='Grande réalisation',mapa='Carte',fato='Fait, doute et spéculation',tl='Chronologie',leg='Héritage',
   fh='Ce qui est fait, ce qui est doute, ce qui est spéculation',fi='Nous séparons ce que les sources confirment de ce qui est encore débattu et de ce qui n’est qu’hypothèse ou légende.',c1='Confirmé',c2='Non confirmé',c3='Spéculation',
   porq='Pourquoi la WAS le compte parmi les héros invisibles',cred='Crédits des images et sources',ver='Voir sur Commons',btn1='Découvrir les Héros invisibles',url='/fr/mundo-was/herois-invisiveis',inl='fr'),
}
# 13/12: heroinas -> H['fem']=True usa a forma feminina (padrao: masculino).
PORQF={'pt':'Por que é uma heroína invisível para a WAS','en':'Why WAS counts her as an invisible hero','es':'Por qué es una heroína invisible para la WAS','fr':'Pourquoi la WAS la compte parmi les héros invisibles'}
e=lambda s: s.replace("'","&#39;")
def fig(src,alt,cap,cls='dw-fig'):
    return f"<figure class='{cls}'><img src='{src}' loading='lazy' alt='{e(alt)}' class='dw-img'><figcaption class='dw-cap dw-cap'>{cap}</figcaption></figure>"
def render(h,lg):
    t=L[lg]; d=h[lg]; o=[]
    alt=lambda i: 'dw-alt' if i%2 else 'dw-section'
    secs=d['secs']
    nav=''.join(f"<a href='#{s[0]}' class='dw-nav-a'>{s[1]}</a>" for s in secs)+f"<a href='#fato' class='dw-nav-a'>{t['fato']}</a><a href='#linha-do-tempo' class='dw-nav-a'>{t['tl']}</a><a href='#legado' class='dw-nav-a'>{t['leg']}</a>"
    f=d['facts']
    facts=''.join(f"<div class='dw-fact-l'>{t[k]}</div><div class='dw-fact-v'>{v}</div>" for k,v in zip(['nome','nasc','morte','oficio','feito'],f))
    o.append(f"<div class='dw-section'><div class='dw-wrap'><div class='dw-kicker'>{t['k']} · {d['area']}</div><p class='dw-lead'>{d['lead']}</p><div class='dw-grid2'>{fig(h['img'],d['alt'],d['cap'],'dw-fig-sm')}<div class='dw-facts'>{facts}<div class='dw-nav'>{nav}</div></div></div></div></div>")
    i=1
    for s in secs:
        body=''.join(f"<p class='dw-p'>{p}</p>" for p in s[2])
        if len(s)>3 and s[3]: body+=fig(*s[3])
        o.append(f"<div class='{alt(i)}' id='{s[0]}'><div class='dw-wrap'><h2 class='dw-h2'>{s[1]}</h2>{body}</div></div>"); i+=1
    cards=''.join(f"<div class='dw-card'><h3 class='dw-card-h'>{ti}</h3>"+''.join(f"<p class='dw-card-p'>{x}</p>" for x in xs)+"</div>" for ti,xs in [(t['c1'],d['conf']),(t['c2'],d['nconf']),(t['c3'],d['espec'])])
    o.append(f"<div class='{alt(i)}' id='fato'><div class='dw-wrap'><h2 class='dw-h2'>{t['fh']}</h2><p class='dw-p'>{t['fi']}</p><div class='dw-cards'>{cards}</div></div></div>"); i+=1
    tl=''.join(f"<div class='dw-tl-item'><div class='dw-tl-dot'></div><div class='dw-tl-y'>{y}</div><div class='dw-tl-t'>{x}</div></div>" for y,x in d['tl'])
    o.append(f"<div class='{alt(i)}' id='linha-do-tempo'><div class='dw-wrap'><h2 class='dw-h2'>{t['tl']}</h2><div class='dw-tl'>{tl}</div></div></div>"); i+=1
    leg=''.join(f"<p class='dw-p'>{p}</p>" for p in d['legado'])
    btns=f"<div class='dw-btns'><a href='{t['url']}' class='dw-btn'>{t['btn1']}</a>"+''.join(f"<a href='{u}' class='dw-btn'>{x}</a>" for u,x in d.get('btns',[]))+"</div>"
    o.append(f"<div class='{alt(i)}' id='legado'><div class='dw-wrap'><h2 class='dw-h2'>{d['legtit']}</h2>{leg}<h3 class='dw-h3'>{d.get('porq',PORQF[lg] if h.get('fem') else t['porq'])}</h3><p class='dw-p'>{d['porque']}</p>{btns}</div></div>"); i+=1
    cr=''.join(f"<p class='dw-small'>{x} <a href='https://commons.wikimedia.org/wiki/File%3A{u}' class='dw-link'>{t['ver']}</a></p>" for x,u in d['creditos'])
    o.append(f"<div class='{alt(i)}' id='creditos'><div class='dw-wrap'><h2 class='dw-h2'>{t['cred']}</h2><p class='dw-p'>{d['fontes']}</p>{cr}</div></div>")
    ld={"@context":"https://schema.org","@type":"Article","headline":d['headline'],"description":d['seod'],"image":h['img'],"inLanguage":t['inl'],
        "about":{"@type":"Person","name":h['ldname'],"jobTitle":d['facts'][3],"sameAs":[h['wiki']]},
        "isPartOf":{"@type":"CollectionPage","name":t['k'],"url":"https://www.worldadventuresociety.org"+t['url']},
        "publisher":{"@type":"Organization","name":"World Adventure Society (WAS)","url":"https://www.worldadventuresociety.org/"},
        "url":"https://www.worldadventuresociety.org"+('' if lg=='pt' else '/'+lg)+"/explorers/"+h['slug']}
    if h.get('birth'): ld['about']['birthDate']=h['birth']
    if h.get('death'): ld['about']['deathDate']=h['death']
    o.append("<script type='application/ld+json'>"+json.dumps(ld,ensure_ascii=False)+"</script>")
    return "<div data-rt-embed-type='true'>"+''.join(o)+"</div>"
def field(h,lg):
    d=h[lg]
    return {'name':d['nomecurto'],'slug':h['slug'],'resumo':d['resumo'],'titulo-seo':d['seot'],'descricao-seo':d['seod'],
            'categorias':L[lg]['k'],'corpo':render(h,lg),'ordem':d.get('ordem',''),'kicker-do-card':L[lg]['k']+' · '+d['anos'],
            'publicado-em':'2026-12-13T15:00','atualizado-em':'2026-12-13T12:00:00.000Z','paises':'','pais-principal':''}
if __name__=='__main__':
    import sys
    os.makedirs('saida',exist_ok=True)
    for mod in sys.argv[1:]:
        h=importlib.import_module(mod).H
        for lg in L:
            json.dump(field(h,lg),open(f"saida/{h['slug']}-{lg}.json",'w'),ensure_ascii=False)
            print(h['slug'],lg,len(field(h,lg)['corpo']))
