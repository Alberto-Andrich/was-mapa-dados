"""Gera corpo + fieldData dos perfis de Grandes exploradores do lote A1 (padrão de Daniel Boone, 06/12/2026).
13/12/2026 — Weddell, Roosevelt, Bonpland, Johansen, Aldrin. Seção extra "Fato, dúvida e lenda" (pedido do Alberto: separar confirmado, não confirmado e especulação).
Uso: from gerar_a1 import monta; monta(D, imgs) -> {lang: fieldData}. Texto: [[texto|/url]] vira link dw-link."""
import html, json, re

LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
INLANG = {'pt': 'pt-BR', 'en': 'en', 'es': 'es', 'fr': 'fr'}
CAT = {
    'polos': ('0ea20562d9cfa9314cda14cc36e3fd6a', 'Polos', 'Poles', 'Polos', 'Pôles', 'grandes-exploradores-polos'),
    'ciencia': ('2b0dc983e5e0e4cb6897f9b5a4cd2005', 'Ciência', 'Science', 'Ciencia', 'Science', 'grandes-exploradores-ciencia'),
    'sertao': ('e15070314f0a48a72124e97c2578ab42', 'Sertão e povos indígenas', "Brazil's interior and Indigenous peoples", 'Interior de Brasil y pueblos indígenas', 'Sertão et peuples autochtones', 'grandes-exploradores-sertao-e-povos-indigenas'),
    'espaco': ('87ab386067afcfb9cac2962fb857429e', 'Espaço e estratosfera', 'Space and stratosphere', 'Espacio y estratosfera', 'Espace et stratosphère', 'grandes-exploradores-espaco-e-estratosfera'),
}
LI = {'pt': 1, 'en': 2, 'es': 3, 'fr': 4}
FIX = {
    'pt': dict(ge='Grandes exploradores', nome='Nome', nasc='Nascimento', morte='Morte', oficio='Ofício', feito='Grande feito',
               mapa='Mapa', feitos='Feitos', tl='Linha do tempo', legado='Legado', duv='Fato, dúvida e lenda',
               h_feitos='Os maiores feitos de {n}', h_leg='O legado de {n}', h_por='Por que ele é um grande explorador para a WAS',
               h_cred='Créditos das imagens e fontes', conf='Confirmado', nconf='Não confirmado', esp='Especulação e lenda',
               duv_intro='O que as fontes confirmam, o que continua em aberto e o que é especulação ou lenda, separado com cuidado.',
               ver_cat='Veja os exploradores da categoria {c}', commons='Ver no Commons'),
    'en': dict(ge='Great explorers', nome='Name', nasc='Born', morte='Died', oficio='Occupation', feito='Greatest achievement',
               mapa='Map', feitos='Achievements', tl='Timeline', legado='Legacy', duv='Fact, doubt and legend',
               h_feitos='{n}’s greatest achievements', h_leg='The legacy of {n}', h_por='Why he is a great explorer for WAS',
               h_cred='Image credits and sources', conf='Confirmed', nconf='Not confirmed', esp='Speculation and legend',
               duv_intro='What the sources confirm, what remains open and what is speculation or legend, carefully separated.',
               ver_cat='See the explorers in the {c} category', commons='See on Commons'),
    'es': dict(ge='Grandes exploradores', nome='Nombre', nasc='Nacimiento', morte='Muerte', oficio='Oficio', feito='Gran hazaña',
               mapa='Mapa', feitos='Hazañas', tl='Línea de tiempo', legado='Legado', duv='Hecho, duda y leyenda',
               h_feitos='Las mayores hazañas de {n}', h_leg='El legado de {n}', h_por='Por qué es un gran explorador para la WAS',
               h_cred='Créditos de las imágenes y fuentes', conf='Confirmado', nconf='No confirmado', esp='Especulación y leyenda',
               duv_intro='Lo que las fuentes confirman, lo que sigue abierto y lo que es especulación o leyenda, separado con cuidado.',
               ver_cat='Ve los exploradores de la categoría {c}', commons='Ver en Commons'),
    'fr': dict(ge='Grands explorateurs', nome='Nom', nasc='Naissance', morte='Mort', oficio='Métier', feito='Grand exploit',
               mapa='Carte', feitos='Exploits', tl='Chronologie', legado='Héritage', duv='Fait, doute et légende',
               h_feitos='Les plus grands exploits de {n}', h_leg='L’héritage de {n}', h_por='Pourquoi c’est un grand explorateur pour la WAS',
               h_cred='Crédits des images et sources', conf='Confirmé', nconf='Non confirmé', esp='Spéculation et légende',
               duv_intro='Ce que les sources confirment, ce qui reste ouvert et ce qui relève de la spéculation ou de la légende, soigneusement séparés.',
               ver_cat='Voir les explorateurs de la catégorie {c}', commons='Voir sur Commons'),
}


def e(s):
    out = html.escape(s, quote=False)
    return re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', lambda m: f"<a href='{m.group(2)}' class='dw-link'>{m.group(1)}</a>", out)


def a(s):
    return html.escape(s, quote=True).replace('&#x27;', '&#39;')


def fig(cls, img, alt, cap):
    return f"<figure class='{cls}'><img src='{img}' loading='lazy' alt='{a(alt)}' class='dw-img'><figcaption class='dw-cap dw-cap'>{e(cap)}</figcaption></figure>"


def corpo(lang, D, imgs):
    T = D[lang]; F = FIX[lang]; c = CAT[D['cat']]; cn = c[LI[lang]]
    pre = '' if lang == 'pt' else '/' + lang
    P = lambda t: f"<p class='dw-p'>{e(t)}</p>"
    secs = T['secoes']
    nav = [(s['id'], s['t']) for s in secs] + ([('mapa', F['mapa'])] if D.get('mapa') else []) + [('feitos', F['feitos']), ('fato-duvida-lenda', F['duv']), ('linha-do-tempo', F['tl']), ('legado', F['legado'])]
    h = ["<div data-rt-embed-type='true'>"]
    h.append(f"<div class='dw-section'><div class='dw-wrap'><div class='dw-kicker'>{e(F['ge'])} · {e(cn)}</div><p class='dw-lead'>{e(T['lead'])}</p>")
    facts = [(F['nome'], T['nome_completo']), (F['nasc'], T['nasc'])] + ([(F['morte'], T['morte'])] if T.get('morte') else []) + [(F['oficio'], T['oficio']), (F['feito'], T['feito'])]
    h.append("<div class='dw-grid2'>" + fig('dw-fig-sm', imgs['retrato'], T['retrato_alt'], T['retrato_cap'])
             + "<div class='dw-facts'>" + ''.join(f"<div class='dw-fact-l'>{e(k)}</div><div class='dw-fact-v'>{e(v)}</div>" for k, v in facts)
             + "<div class='dw-nav'>" + ''.join(f"<a href='#{i}' class='dw-nav-a'>{e(t)}</a>" for i, t in nav) + "</div></div></div></div></div>")
    alt = ['dw-alt', 'dw-section']; k = 0
    for s in secs:
        inner = ''.join(P(p) for p in s['p'])
        if s.get('fig'):
            inner += fig('dw-fig', imgs['secao'], T['secao_alt'], T['secao_cap'])
        if s.get('stats'):
            inner += "<div class='dw-stats'>" + ''.join(f"<div class='dw-stat'><div class='dw-stat-n'>{e(n)}</div><div class='dw-stat-t'>{e(t)}</div></div>" for n, t in T['stats']) + "</div>"
        h.append(f"<div class='{alt[k % 2]}' id='{s['id']}'><div class='dw-wrap'><h2 class='dw-h2'>{e(s['t'])}</h2>{inner}</div></div>"); k += 1
    if D.get('mapa'):
        h.append(f"<div class='{alt[k % 2]}' id='mapa'><div class='dw-wrap'><h2 class='dw-h2'>{e(T['mapa_h'])}</h2>{P(T['mapa_p'])}"
                 + fig('dw-fig-map', imgs['mapa'][lang], T['mapa_alt'], T['mapa_cap']) + "</div></div>"); k += 1
    cards = ''.join(f"<div class='dw-card'><h3 class='dw-card-h'>{e(t)}</h3><p class='dw-card-p'>{e(p)}</p></div>" for t, p in T['feitos'])
    h.append(f"<div class='{alt[k % 2]}' id='feitos'><div class='dw-wrap'><h2 class='dw-h2'>{e(F['h_feitos'].format(n=T['nome_curto']))}</h2><div class='dw-cards'>{cards}</div></div></div>"); k += 1
    def lista(t, itens):
        return f"<div class='dw-card'><h3 class='dw-card-h'>{e(t)}</h3>" + ''.join(f"<p class='dw-card-p'>{e(x)}</p>" for x in itens) + "</div>"
    h.append(f"<div class='{alt[k % 2]}' id='fato-duvida-lenda'><div class='dw-wrap'><h2 class='dw-h2'>{e(F['duv'])}</h2>{P(F['duv_intro'])}<div class='dw-cards'>"
             + lista(F['conf'], T['confirmado']) + lista(F['nconf'], T['nao_confirmado']) + lista(F['esp'], T['especulacao']) + "</div></div></div>"); k += 1
    tl = ''.join(f"<div class='dw-tl-item'><div class='dw-tl-dot'></div><div class='dw-tl-y'>{e(y)}</div><div class='dw-tl-t'>{e(t)}</div></div>" for y, t in T['tl'])
    h.append(f"<div class='{alt[k % 2]}' id='linha-do-tempo'><div class='dw-wrap'><h2 class='dw-h2'>{e(F['tl'])}</h2><div class='dw-tl'>{tl}</div></div></div>"); k += 1
    btns = ''.join(f"<a href='{pre}{u}' class='dw-btn'>{e(t)}</a>" for t, u in T['botoes']) + f"<a href='{pre}/mundo-was/{c[5]}' class='dw-btn'>{e(F['ver_cat'].format(c=cn))}</a>"
    h.append(f"<div class='{alt[k % 2]}' id='legado'><div class='dw-wrap'><h2 class='dw-h2'>{e(F['h_leg'].format(n=T['nome_curto']))}</h2>" + ''.join(P(p) for p in T['legado'])
             + f"<h3 class='dw-h3'>{e(F['h_por'])}</h3>{P(T['por_que'])}<div class='dw-btns'>{btns}</div></div></div>"); k += 1
    cred = P(T['fontes']) + ''.join(f"<p class='dw-small'>{e(t)} <a href='https://commons.wikimedia.org/wiki/File:{a(f.replace(' ', '_'))}' class='dw-link'>{e(F['commons'])}</a></p>" for t, f in T['creditos'])
    if D.get('mapa'):
        cred += f"<p class='dw-small'>{e(T['mapa_cred'])}</p>"
    h.append(f"<div class='{alt[k % 2]}' id='creditos'><div class='dw-wrap'><h2 class='dw-h2'>{e(F['h_cred'])}</h2>{cred}</div></div>")
    about = {"@type": "Person", "name": T['nome_completo'], "jobTitle": T['oficio'], "nationality": T['nacionalidade'], "birthDate": D['nasc']}
    if D.get('morte'): about['deathDate'] = D['morte']
    about['sameAs'] = [D['wiki']]
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": T['headline'], "description": T['descricao_seo'], "image": imgs['retrato'],
          "inLanguage": INLANG[lang], "about": about,
          "isPartOf": {"@type": "CollectionPage", "name": F['ge'], "url": f"https://www.worldadventuresociety.org{pre}/mundo-was/grandes-exploradores"},
          "publisher": {"@type": "Organization", "name": "World Adventure Society (WAS)", "url": "https://www.worldadventuresociety.org/"},
          "url": f"https://www.worldadventuresociety.org{pre}/explorers/{D['slug']}"}
    h.append("<script type='application/ld+json'>" + json.dumps(ld, ensure_ascii=False) + "</script></div>")
    return ''.join(h)


def monta(D, imgs, lugares=()):
    out = {}
    for lang in ('pt', 'en', 'es', 'fr'):
        T = D[lang]; c = CAT[D['cat']]
        fd = {'name': T['nome_curto'], 'slug': D['slug'], 'resumo': T['resumo'], 'titulo-seo': T['titulo_seo'], 'descricao-seo': T['descricao_seo'],
              'foto-principal': imgs['foto_principal'], 'categorias': c[LI[lang]],
              'categoria-principal': c[0], 'corpo': corpo(lang, D, imgs), 'paises': D['paises'], 'pais-principal': D['pais'],
              'ordem': D.get('ordem', ''), 'publicado-em': D['publicado'], 'kicker-do-card': f"{c[LI[lang]]} · {D['anos']}",
              'atualizado-em': '2026-12-13T12:00:00.000Z'}
        fd['foto-principal'] = dict(fd['foto-principal'], alt=T['retrato_alt'])
        if lugares: fd['lugares-por-onde-passou'] = list(lugares)
        out[lang] = fd
    return out
