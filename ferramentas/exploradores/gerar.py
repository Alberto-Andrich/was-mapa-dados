"""Gera corpo (padrão de Daniel Boone, 06/12) e fieldData de um Grande explorador nas 4 línguas. 13/12/2026, lote A2.
P = dados do perfil (dict). Cada texto é dict {pt,en,es,fr}. Links em texto: [[texto|/explorers/slug]] (o prefixo de língua é posto sozinho)."""
import html, json, re
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
PFX = {'pt': '', 'en': '/en', 'es': '/es', 'fr': '/fr'}
LB = {
 'pt': dict(ge='Grandes exploradores', f=['Nome', 'Nascimento', 'Morte', 'Ofício', 'Grande feito'], nav=['Mapa', 'Feitos', 'Linha do tempo', 'Legado'],
            cert='O que se sabe e o que se discute', certi='Nem tudo na vida de {n} está documentado. Aqui separamos o que as fontes confirmam, o que ainda não tem prova e o que é especulação.',
            cc=['Confirmado', 'Não confirmado', 'Especulação'], feitos='Os maiores feitos de {n}', tl='Linha do tempo', leg='O legado de {n}',
            por='Por que {ele} é um grande explorador para a WAS', cred='Créditos das imagens e fontes', ver='Ver no Commons',
            mapa_cred='Mapa: elaborado pela WAS com dados de domínio público do Natural Earth.', inlang='pt-BR', wiki='pt', col='Grandes exploradores',
            ele={'m': 'ele', 'f': 'ela'}, via='via Wikimedia Commons'),
 'en': dict(ge='Great explorers', f=['Name', 'Born', 'Died', 'Occupation', 'Greatest achievement'], nav=['Map', 'Achievements', 'Timeline', 'Legacy'],
            cert='What we know and what is debated', certi='Not everything in the life of {n} is documented. Here we separate what the sources confirm, what still lacks proof and what is speculation.',
            cc=['Confirmed', 'Not confirmed', 'Speculation'], feitos='{n}’s greatest achievements', tl='Timeline', leg='The legacy of {n}',
            por='Why {ele} is a great explorer for WAS', cred='Image credits and sources', ver='View on Commons',
            mapa_cred='Map: by WAS from public domain Natural Earth data.', inlang='en', wiki='en', col='Grandes exploradores',
            ele={'m': 'he', 'f': 'she'}, via='via Wikimedia Commons'),
 'es': dict(ge='Grandes exploradores', f=['Nombre', 'Nacimiento', 'Muerte', 'Oficio', 'Gran hazaña'], nav=['Mapa', 'Hazañas', 'Cronología', 'Legado'],
            cert='Lo que se sabe y lo que se discute', certi='No todo en la vida de {n} está documentado. Aquí separamos lo que confirman las fuentes, lo que aún no tiene prueba y lo que es especulación.',
            cc=['Confirmado', 'No confirmado', 'Especulación'], feitos='Las mayores hazañas de {n}', tl='Cronología', leg='El legado de {n}',
            por='Por qué {ele} es un gran explorador para la WAS', cred='Créditos de las imágenes y fuentes', ver='Ver en Commons',
            mapa_cred='Mapa: elaborado por la WAS con datos de dominio público de Natural Earth.', inlang='es', wiki='es', col='Grandes exploradores',
            ele={'m': 'él', 'f': 'ella'}, via='vía Wikimedia Commons'),
 'fr': dict(ge='Grands explorateurs', f=['Nom', 'Naissance', 'Mort', 'Métier', 'Grand exploit'], nav=['Carte', 'Exploits', 'Chronologie', 'Héritage'],
            cert='Ce que l’on sait et ce qui est débattu', certi='Tout n’est pas documenté dans la vie de {n}. Nous séparons ici ce que les sources confirment, ce qui n’est pas prouvé et ce qui relève de la spéculation.',
            cc=['Confirmé', 'Non confirmé', 'Spéculation'], feitos='Les grands exploits de {n}', tl='Chronologie', leg='L’héritage de {n}',
            por='Pourquoi {ele} est un grand explorateur pour la WAS', cred='Crédits des images et sources', ver='Voir sur Commons',
            mapa_cred='Carte : réalisée par la WAS avec des données du domaine public Natural Earth.', inlang='fr', wiki='fr', col='Grandes exploradores',
            ele={'m': 'il', 'f': 'elle'}, via='via Wikimedia Commons'),
}

def t(x, lang): return x[lang] if isinstance(x, dict) else x

def e(s, lang):
    out = html.escape(s, quote=False)
    def lk(m):
        href = m.group(2)
        if href.startswith('/') and not href.startswith('/en/'): href = PFX[lang] + href
        return f"<a href='{href}' class='dw-link'>{m.group(1)}</a>"
    return re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', lk, out)

def a(s): return html.escape(s, quote=True).replace('&#x27;', '&#39;')

def corpo(P, lang, img_main, img_sec, map_url):
    B = LB[lang]; n = t(P['nome_curto'], lang); h = []
    p = lambda x: f"<p class='dw-p'>{e(x, lang)}</p>"
    secs = P['secoes']
    nav = [(s['id'], t(s['h2'], lang)) for s in secs] + [('certezas', B['cert']), ('mapa', B['nav'][0]), ('feitos', B['nav'][1]), ('linha-do-tempo', B['nav'][2]), ('legado', B['nav'][3])]
    h.append("<div data-rt-embed-type='true'><div class='dw-section'><div class='dw-wrap'>")
    h.append(f"<div class='dw-kicker'>{B['ge']} · {e(t(P['cat_nome'], lang), lang)}</div><p class='dw-lead'>{e(t(P['lead'], lang), lang)}</p>")
    h.append(f"<div class='dw-grid2'><figure class='dw-fig-sm'><img src='{img_main}' loading='lazy' alt='{a(t(P['foto']['alt'], lang))}' class='dw-img'><figcaption class='dw-cap dw-cap'>{e(t(P['foto']['cap'], lang), lang)}</figcaption></figure>")
    fv = [t(x, lang) for x in P['fatos']]
    h.append("<div class='dw-facts'>" + ''.join(f"<div class='dw-fact-l'>{B['f'][i]}</div><div class='dw-fact-v'>{e(fv[i], lang)}</div>" for i in range(5) if not (i == 2 and not P['morte'])))
    h.append("<div class='dw-nav'>" + ''.join(f"<a href='#{i}' class='dw-nav-a'>{e(x, lang)}</a>" for i, x in nav) + "</div></div></div></div></div>")
    k = 0
    def cls():
        nonlocal k; k += 1
        return 'dw-alt' if k % 2 == 1 else 'dw-section'
    for s in secs:
        inner = ''.join(p(x) for x in t(s['ps'], lang))
        if s.get('foto'):
            inner += f"<figure class='dw-fig'><img src='{img_sec}' loading='lazy' alt='{a(t(P['foto2']['alt'], lang))}' class='dw-img'><figcaption class='dw-cap dw-cap'>{e(t(P['foto2']['cap'], lang), lang)}</figcaption></figure>"
        if s.get('stats'):
            inner += "<div class='dw-stats'>" + ''.join(f"<div class='dw-stat'><div class='dw-stat-n'>{e(t(a_, lang), lang)}</div><div class='dw-stat-t'>{e(t(b_, lang), lang)}</div></div>" for a_, b_ in P['stats']) + "</div>"
        h.append(f"<div class='{cls()}' id='{s['id']}'><div class='dw-wrap'><h2 class='dw-h2'>{e(t(s['h2'], lang), lang)}</h2>{inner}</div></div>")
    # certezas
    cards = ''
    for i, key in enumerate(('confirmado', 'nao', 'espec')):
        itens = t(P['certezas'][key], lang)
        cards += f"<div class='dw-card'><h3 class='dw-card-h'>{B['cc'][i]}</h3>" + ''.join(f"<p class='dw-card-p'>{e(x, lang)}</p>" for x in itens) + "</div>"
    h.append(f"<div class='{cls()}' id='certezas'><div class='dw-wrap'><h2 class='dw-h2'>{B['cert']}</h2>{p(B['certi'].format(n=n))}<div class='dw-cards'>{cards}</div></div></div>")
    # mapa
    h.append(f"<div class='{cls()}' id='mapa'><div class='dw-wrap'><h2 class='dw-h2'>{e(t(P['mapa']['h2'], lang), lang)}</h2>{p(t(P['mapa']['txt'], lang))}<figure class='dw-fig-map'><img src='{map_url}' loading='lazy' alt='{a(t(P['mapa']['alt'], lang))}' class='dw-img'><figcaption class='dw-cap dw-cap'>{e(t(P['mapa']['cap'], lang), lang)}</figcaption></figure></div></div>")
    h.append(f"<div class='{cls()}' id='feitos'><div class='dw-wrap'><h2 class='dw-h2'>{B['feitos'].format(n=n)}</h2><div class='dw-cards'>" + ''.join(f"<div class='dw-card'><h3 class='dw-card-h'>{e(t(c[0], lang), lang)}</h3><p class='dw-card-p'>{e(t(c[1], lang), lang)}</p></div>" for c in P['feitos']) + "</div></div></div>")
    h.append(f"<div class='{cls()}' id='linha-do-tempo'><div class='dw-wrap'><h2 class='dw-h2'>{B['tl']}</h2><div class='dw-tl'>" + ''.join(f"<div class='dw-tl-item'><div class='dw-tl-dot'></div><div class='dw-tl-y'>{e(t(y, lang), lang)}</div><div class='dw-tl-t'>{e(t(x, lang), lang)}</div></div>" for y, x in P['tl']) + "</div></div></div>")
    btns = ''.join(f"<a href='{PFX[lang] + u}' class='dw-btn'>{e(t(x, lang), lang)}</a>" for x, u in P['botoes'])
    h.append(f"<div class='{cls()}' id='legado'><div class='dw-wrap'><h2 class='dw-h2'>{B['leg'].format(n=n)}</h2>" + ''.join(p(x) for x in t(P['legado'], lang)) + f"<h3 class='dw-h3'>{B['por'].format(ele=B['ele'][P.get('genero', 'm')])}</h3>{p(t(P['porque'], lang))}<div class='dw-btns'>{btns}</div></div></div>")
    cr = p(t(P['fontes'], lang))
    for c in P['creditos']:
        cr += f"<p class='dw-small'>{e(t(c['txt'], lang), lang)}" + (f" <a href='https://commons.wikimedia.org/wiki/File%3A{a(c['arquivo'].replace(' ', '_'))}' class='dw-link'>{B['ver']}</a>" if c.get('arquivo') else '') + "</p>"
    cr += f"<p class='dw-small'>{B['mapa_cred']}</p>"
    h.append(f"<div class='{cls()}' id='creditos'><div class='dw-wrap'><h2 class='dw-h2'>{B['cred']}</h2>{cr}</div></div>")
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": t(P['headline'], lang), "description": t(P['seo_d'], lang), "image": img_main, "inLanguage": B['inlang'],
          "about": {"@type": "Person", "name": P['nome'], "jobTitle": t(P['fatos'][3], lang), "nationality": t(P['nacionalidade'], lang), "birthDate": P['nasc'], "deathDate": P['morte'], "sameAs": P['sameAs']},
          "isPartOf": {"@type": "CollectionPage", "name": "Grandes exploradores", "url": f"https://www.worldadventuresociety.org{PFX[lang]}/mundo-was/grandes-exploradores"},
          "publisher": {"@type": "Organization", "name": "World Adventure Society (WAS)", "url": "https://www.worldadventuresociety.org/"},
          "url": f"https://www.worldadventuresociety.org{PFX[lang]}/explorers/{P['slug']}"}
    if not P['morte']: del ld['about']['deathDate']
    if not P['nasc']: del ld['about']['birthDate']
    h.append("<script type='application/ld+json'>" + json.dumps(ld, ensure_ascii=False) + "</script></div>")
    return ''.join(h)

def field_data(P, lang, img_main_url, img_sec, map_url, foto_field):
    fd = {'name': P['nome'], 'slug': P['slug'], 'resumo': t(P['resumo'], lang), 'titulo-seo': t(P['seo_t'], lang), 'descricao-seo': t(P['seo_d'], lang),
          'categorias': P['categorias'], 'categoria-principal': P['cat_id'], 'corpo': corpo(P, lang, img_main_url, img_sec, map_url),
          'paises': P['paises'], 'pais-principal': P['pais_principal'], 'ordem': t(P['ordem'], lang), 'publicado-em': P['publicado_em'],
          'kicker-do-card': t(P['kicker'], lang), 'atualizado-em': '2026-12-13T12:00:00.000Z'}
    if foto_field: fd['foto-principal'] = foto_field
    if P.get('lugares'): fd['lugares-por-onde-passou'] = P['lugares']
    return fd
