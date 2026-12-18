"""Gera corpo e fieldData de uma Expedição histórica nas 4 línguas (18/12/2026), no padrão da página da Apollo 11
(kicker, lead, foto + ficha, navegação, seções, o que se sabe, mapa, em números, quem estava lá, linha do tempo, legado, créditos, JSON-LD Event).
P = dados da expedição (ver dados/*.py). Textos: dict {pt,en,es,fr}. Links em texto: [[texto|/explorers/slug]]."""
import html, json, re
PFX = {'pt': '', 'en': '/en', 'es': '/es', 'fr': '/fr'}
LB = {
 'pt': dict(ge='Expedições históricas', nav=['Mapa', 'Em números', 'Quem estava lá', 'Linha do tempo', 'Legado'], cert='O que se sabe e o que se discute',
            certi='Nem tudo sobre {n} é consenso. Aqui separamos o que as fontes confirmam, o que ainda não tem prova e o que depende de critério.',
            cc=['Confirmado', 'Não confirmado', 'Depende do critério'], num='Em números', quem='Quem estava lá', tl='Linha do tempo', leg='O legado',
            por='Por que ela é uma grande expedição para a WAS', todas='Veja todas as expedições históricas', cred='Créditos das imagens e fontes', ver='Ver no Commons',
            mapa_cred='Mapa: elaborado pela WAS com dados de domínio público do Natural Earth; posições aproximadas.', inlang='pt-BR'),
 'en': dict(ge='Historic expeditions', nav=['Map', 'In numbers', 'Who was there', 'Timeline', 'Legacy'], cert='What we know and what is debated',
            certi='Not everything about {n} is agreed. Here we separate what the sources confirm, what still lacks proof and what depends on the criterion.',
            cc=['Confirmed', 'Not confirmed', 'Depends on the criterion'], num='In numbers', quem='Who was there', tl='Timeline', leg='The legacy',
            por='Why it is a great expedition for WAS', todas='See all the historic expeditions', cred='Image credits and sources', ver='View on Commons',
            mapa_cred='Map: by WAS from public domain Natural Earth data; approximate positions.', inlang='en'),
 'es': dict(ge='Expediciones históricas', nav=['Mapa', 'En cifras', 'Quién estuvo allí', 'Cronología', 'Legado'], cert='Lo que se sabe y lo que se discute',
            certi='No todo sobre {n} es consenso. Aquí separamos lo que confirman las fuentes, lo que aún no tiene prueba y lo que depende del criterio.',
            cc=['Confirmado', 'No confirmado', 'Depende del criterio'], num='En cifras', quem='Quién estuvo allí', tl='Cronología', leg='El legado',
            por='Por qué es una gran expedición para la WAS', todas='Vea todas las expediciones históricas', cred='Créditos de las imágenes y fuentes', ver='Ver en Commons',
            mapa_cred='Mapa: elaborado por la WAS con datos de dominio público de Natural Earth; posiciones aproximadas.', inlang='es'),
 'fr': dict(ge='Expéditions historiques', nav=['Carte', 'En chiffres', 'Qui était là', 'Chronologie', 'Héritage'], cert='Ce que l’on sait et ce qui est débattu',
            certi='Tout n’est pas consensuel au sujet de {n}. Nous séparons ici ce que les sources confirment, ce qui n’est pas prouvé et ce qui dépend du critère.',
            cc=['Confirmé', 'Non confirmé', 'Selon le critère'], num='En chiffres', quem='Qui était là', tl='Chronologie', leg='L’héritage',
            por='Pourquoi c’est une grande expédition pour la WAS', todas='Voir toutes les expéditions historiques', cred='Crédits des images et sources', ver='Voir sur Commons',
            mapa_cred='Carte : réalisée par la WAS avec des données du domaine public Natural Earth ; positions approximatives.', inlang='fr'),
}
def t(x, lang): return x[lang] if isinstance(x, dict) else x
def e(s, lang):
    out = html.escape(s, quote=False)
    def lk(m):
        href = m.group(2)
        if href.startswith('/') and not href.startswith(('/en/', '/es/', '/fr/')): href = PFX[lang] + href
        return f"<a href='{href}' class='dw-link'>{m.group(1)}</a>"
    return re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', lk, out)
def a(s): return html.escape(s, quote=True).replace('&#x27;', '&#39;')


# 18/12/2026: o mapa da página é o mini mapa interativo da WAS (regra do Alberto: nunca mapa desenhado por nós).
# A config vai no atributo data-mm da figura; o rodapé do modelo de Expedições históricas (mini mapa v68) monta o mapa.
# O SVG fica só como reserva para quem abre sem JavaScript. Mesma lógica de ferramentas/mini/gerar_perfis.py (k='V').
COR = ['#ff5a4a', '#e3c463', '#7fc6ea', '#b48ef0']
def mm_cfg(P):
    sp = P['mapa']['spec']; L4 = ('pt', 'en', 'es', 'fr')
    kt = {l: t(P['nome_l'], l) for l in L4}
    e_ = {'k': 'V', 'nm': 1, 'kt': kt, 'pts': [], 'lin': [], 'tk': sp.get('tipo') or {'pt': 'Lugar', 'en': 'Place', 'es': 'Lugar', 'fr': 'Lieu'}, 'mg': 1}
    for i, p_ in enumerate(sp['pts']['pt']):
        e_['pts'].append([round(p_[0], 4), round(p_[1], 4), {l: sp['pts'][l][i][2] for l in L4}, 'cid'])
    for j, r in enumerate(sp['rotas']):
        e_['lin'].append({'c': (sp.get('cores') or COR)[j % len(sp.get('cores') or COR)], 't': 'line', 'p': [[round(x, 4), round(y, 4)] for x, y in r], 'n': (sp.get('rot') or [kt] * len(sp['rotas']))[j]})
    if sp.get('pl'): e_['pl'] = 1
    elif sp.get('bbox'): e_['bb'] = list(sp['bbox'])
    return e_

def corpo(P, lang, img_main, img_sec, map_url):
    B = LB[lang]; h = []; p = lambda x: f"<p class='dw-p'>{e(x, lang)}</p>"
    nav = [(s['id'], t(s['nav'], lang)) for s in P['secoes']] + [('certezas', B['cert']), ('mapa', B['nav'][0]), ('numeros', B['nav'][1]), ('quem-estava-la', B['nav'][2]), ('linha-do-tempo', B['nav'][3]), ('legado', B['nav'][4])]
    h.append("<div data-rt-embed-type='true'><div class='dw-section'><div class='dw-wrap'>")
    h.append(f"<div class='dw-kicker'>{B['ge']} · {e(t(P['tag'], lang), lang)}</div><p class='dw-lead'>{e(t(P['lead'], lang), lang)}</p>")
    h.append(f"<div class='dw-grid2'><figure class='dw-fig-sm'><img src='{img_main}' loading='lazy' alt='{a(t(P['foto']['alt'], lang))}' class='dw-img'><figcaption class='dw-cap dw-cap'>{e(t(P['foto']['cap'], lang), lang)}</figcaption></figure>")
    h.append("<div class='dw-facts'>" + ''.join(f"<div class='dw-fact-l'>{e(t(l_, lang), lang)}</div><div class='dw-fact-v'>{e(t(v_, lang), lang)}</div>" for l_, v_ in P['fatos']))
    h.append("<div class='dw-nav'>" + ''.join(f"<a href='#{i}' class='dw-nav-a'>{e(x, lang)}</a>" for i, x in nav) + "</div></div></div></div></div>")
    k = 0
    def cls():
        nonlocal k; k += 1
        return 'dw-alt' if k % 2 == 1 else 'dw-section'
    for s in P['secoes']:
        inner = ''.join(p(x) for x in t(s['ps'], lang))
        if s.get('foto'):
            inner += f"<figure class='dw-fig'><img src='{img_sec}' loading='lazy' alt='{a(t(P['foto2']['alt'], lang))}' class='dw-img'><figcaption class='dw-cap dw-cap'>{e(t(P['foto2']['cap'], lang), lang)}</figcaption></figure>"
        h.append(f"<div class='{cls()}' id='{s['id']}'><div class='dw-wrap'><h2 class='dw-h2'>{e(t(s['h2'], lang), lang)}</h2>{inner}</div></div>")
    cards = ''
    for i, key in enumerate(('confirmado', 'nao', 'espec')):
        cards += f"<div class='dw-card'><h3 class='dw-card-h'>{B['cc'][i]}</h3>" + ''.join(f"<p class='dw-card-p'>{e(x, lang)}</p>" for x in t(P['certezas'][key], lang)) + "</div>"
    h.append(f"<div class='{cls()}' id='certezas'><div class='dw-wrap'><h2 class='dw-h2'>{B['cert']}</h2>{p(re.sub(r'au sujet de ([AEIOUÉH])', r'au sujet d’\1', B['certi'].format(n=t(P['nome_curto'], lang))))}<div class='dw-cards'>{cards}</div></div></div>")
    h.append(f"<div class='{cls()}' id='mapa'><div class='dw-wrap'><h2 class='dw-h2'>{e(t(P['mapa']['h2'], lang), lang)}</h2>{p(t(P['mapa']['txt'], lang))}<figure class='dw-fig-map' data-mm='{a(json.dumps(mm_cfg(P), ensure_ascii=False, separators=(",", ":")))}'><img src='{map_url}' loading='lazy' alt='{a(t(P['mapa']['alt'], lang))}' class='dw-img'><figcaption class='dw-cap dw-cap'>{e(t(P['mapa']['cap'], lang), lang)}</figcaption></figure></div></div>")
    h.append(f"<div class='{cls()}' id='numeros'><div class='dw-wrap'><h2 class='dw-h2'>{B['num']}</h2><div class='dw-stats'>" + ''.join(f"<div class='dw-stat'><div class='dw-stat-n'>{e(t(a_, lang), lang)}</div><div class='dw-stat-t'>{e(t(b_, lang), lang)}</div></div>" for a_, b_ in P['stats']) + "</div></div></div>")
    qc = ''
    for nm, url, tx in P['quem']['cards']:
        nm_ = e(t(nm, lang), lang)
        if url: nm_ = f"<a href='{PFX[lang] + url}' class='dw-link'>{nm_}</a>"
        qc += f"<div class='dw-card'><h3 class='dw-card-h'>{nm_}</h3><p class='dw-card-p'>{e(t(tx, lang), lang)}</p></div>"
    h.append(f"<div class='{cls()}' id='quem-estava-la'><div class='dw-wrap'><h2 class='dw-h2'>{B['quem']}</h2>{p(t(P['quem']['intro'], lang))}<div class='dw-cards'>{qc}</div></div></div>")
    h.append(f"<div class='{cls()}' id='linha-do-tempo'><div class='dw-wrap'><h2 class='dw-h2'>{B['tl']}</h2><div class='dw-tl'>" + ''.join(f"<div class='dw-tl-item'><div class='dw-tl-dot'></div><div class='dw-tl-y'>{e(t(y, lang), lang)}</div><div class='dw-tl-t'>{e(t(x, lang), lang)}</div></div>" for y, x in P['tl']) + "</div></div></div>")
    btns = ''.join(f"<a href='{PFX[lang] + u}' class='dw-btn'>{e(t(x, lang), lang)}</a>" for x, u in P['botoes']) + f"<a href='{PFX[lang]}/mundo-was/expedicoes-historicas' class='dw-btn'>{B['todas']}</a>"
    h.append(f"<div class='{cls()}' id='legado'><div class='dw-wrap'><h2 class='dw-h2'>{B['leg']}</h2>" + ''.join(p(x) for x in t(P['legado'], lang)) + f"<h3 class='dw-h3'>{B['por']}</h3>{p(t(P['porque'], lang))}<div class='dw-btns'>{btns}</div></div></div>")
    cr = p(t(P['fontes'], lang))
    for c in P['creditos']:
        cr += f"<p class='dw-small'>{e(t(c['txt'], lang), lang)} <a href='https://commons.wikimedia.org/wiki/File%3A{a(c['arquivo'].replace(' ', '_'))}' class='dw-link'>{B['ver']}</a></p>"
    cr += f"<p class='dw-small'>{B['mapa_cred']}</p>"
    h.append(f"<div class='{cls()}' id='creditos'><div class='dw-wrap'><h2 class='dw-h2'>{B['cred']}</h2>{cr}</div></div>")
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": t(P['headline'], lang), "description": t(P['seo_d'], lang), "image": img_main, "inLanguage": B['inlang'],
          "about": {"@type": "Event", "name": t(P['nome_l'], lang), "startDate": P['ini'], "endDate": P['fim'], "location": {"@type": "Place", "name": t(P['lugar'], lang)}, "sameAs": P['sameAs']},
          "isPartOf": {"@type": "CollectionPage", "name": B['ge'], "url": f"https://www.worldadventuresociety.org{PFX[lang]}/mundo-was/expedicoes-historicas"},
          "publisher": {"@type": "Organization", "name": "World Adventure Society (WAS)", "url": "https://www.worldadventuresociety.org/"},
          "url": f"https://www.worldadventuresociety.org{PFX[lang]}/historic-expeditions/{P['slug']}"}
    h.append("<script type='application/ld+json'>" + json.dumps(ld, ensure_ascii=False) + "</script></div>")
    return ''.join(h)

def field_data(P, lang, img_main, img_sec, map_url, foto_field):
    fd = {'name': t(P['nome_l'], 'pt'), 'slug': P['slug'], 'resumo': t(P['resumo'], lang), 'titulo-seo': t(P['seo_t'], lang), 'descricao-seo': t(P['seo_d'], lang),
          'kicker-do-card': t(P['kicker'], lang), 'corpo': corpo(P, lang, img_main, img_sec, map_url), 'publicado-em': P['publicado_em'], 'atualizado-em': '2026-12-18T00:00:00.000Z'}
    if foto_field: fd['foto-principal'] = foto_field
    return fd
