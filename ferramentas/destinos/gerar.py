"""Gera o corpo HTML (padrão dw-/ds- dos guias de destino) e o fieldData de um destino nas 4 línguas.
Uso: from gerar import monta; monta(meta, textos) -> {lang: fieldData}
13/12/2026 — lote 2 do Caribe. Mesmo HTML de Tikal/Copán (backup-webflow/destinos-2026-12-13/publicado)."""
import html, json

L = {
 'pt': dict(mapa='Mapa da aventura', nav=['O que fazer','Mapa','Quando ir','Como chegar','Custos','Segurança','Natureza','História'],
   h2=['O que fazer','Mapa da WAS','Quando ir','Como chegar','Custos','Segurança','Natureza','História','Fontes e créditos'],
   btn='Explore o Mapa da aventura', btn2='Conheça grandes exploradores', key=['Melhor época','Possível','Evitar'],
   meses='Jan Fev Mar Abr Mai Jun Jul Ago Set Out Nov Dez', capmap='Toque no mapa para mover e aproximar. Mapa: WAS, sobre Natural Earth e OpenStreetMap.',
   cred='Informações práticas conferidas em 13 de dezembro de 2026. Horários, regras, preços e reservas mudam; confirme nos canais oficiais antes de ir. Se encontrar algo desatualizado, escreva para a WAS.',
   fotos='Fotos: Wikimedia Commons, com autor e licença na legenda. Mapa: World Adventure Society, sobre Natural Earth e OpenStreetMap.',
   foto='Foto', via='via', regiao='América Central e Caribe', inlang='pt-BR', wiki='pt'),
 'en': dict(mapa='Adventure Map', nav=['What to do','Map','When to go','Getting there','Costs','Safety','Nature','History'],
   h2=['What to do','WAS map','When to go','Getting there','Costs','Safety','Nature','History','Sources and credits'],
   btn='Explore the Adventure Map', btn2='Meet great explorers', key=['Best time','Possible','Avoid'],
   meses='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec', capmap='Tap the map to move and zoom. Map: WAS, based on Natural Earth and OpenStreetMap.',
   cred='Practical information checked on 13 December 2026. Opening times, rules, prices and bookings change; check the official channels before you go. If you find something out of date, write to the WAS.',
   fotos='Photos: Wikimedia Commons, with author and licence in the caption. Map: World Adventure Society, based on Natural Earth and OpenStreetMap.',
   foto='Photo', via='via', regiao='Central America & the Caribbean', inlang='en', wiki='en'),
 'es': dict(mapa='Mapa de la aventura', nav=['Qué hacer','Mapa','Cuándo ir','Cómo llegar','Costos','Seguridad','Naturaleza','Historia'],
   h2=['Qué hacer','Mapa de la WAS','Cuándo ir','Cómo llegar','Costos','Seguridad','Naturaleza','Historia','Fuentes y créditos'],
   btn='Explore el Mapa de la aventura', btn2='Conozca a grandes exploradores', key=['Mejor época','Posible','Evitar'],
   meses='Ene Feb Mar Abr May Jun Jul Ago Sep Oct Nov Dic', capmap='Toque el mapa para moverlo y acercarlo. Mapa: WAS, sobre Natural Earth y OpenStreetMap.',
   cred='Información práctica verificada el 13 de diciembre de 2026. Horarios, reglas, precios y reservas cambian; confirme en los canales oficiales antes de ir. Si encuentra algo desactualizado, escriba a la WAS.',
   fotos='Fotos: Wikimedia Commons, con autor y licencia en el pie de foto. Mapa: World Adventure Society, sobre Natural Earth y OpenStreetMap.',
   foto='Foto', via='vía', regiao='Centroamérica y el Caribe', inlang='es', wiki='es'),
 'fr': dict(mapa='Carte de l’aventure', nav=['Que faire','Carte','Quand partir','Comment y aller','Coûts','Sécurité','Nature','Histoire'],
   h2=['Que faire','Carte de la WAS','Quand partir','Comment y aller','Coûts','Sécurité','Nature','Histoire','Sources et crédits'],
   btn='Explorez la Carte de l’aventure', btn2='Découvrez de grands explorateurs', key=['Meilleure période','Possible','À éviter'],
   meses='Jan Fév Mar Avr Mai Juin Juil Aoû Sep Oct Nov Déc', capmap='Touchez la carte pour la déplacer et zoomer. Carte : WAS, d’après Natural Earth et OpenStreetMap.',
   cred='Informations pratiques vérifiées le 13 décembre 2026. Horaires, règles, prix et réservations changent ; vérifiez auprès des canaux officiels avant de partir. Si vous trouvez une information périmée, écrivez à la WAS.',
   fotos='Photos : Wikimedia Commons, avec auteur et licence dans la légende. Carte : World Adventure Society, d’après Natural Earth et OpenStreetMap.',
   foto='Photo ', via='via', regiao='Amérique centrale et Caraïbes', inlang='fr', wiki='fr'),
}
IDS = ['o-que-fazer','mapa','quando-ir','como-chegar','custos','seguranca','natureza','historia']
LOC = {'pt':'64deae2f4b5dc28b318084c2','en':'6b084c5316d65d07bf2c66dc','es':'6b084c5316d65d07bf2c66dd','fr':'6b0db0cbbd280a2da6c9d11f'}
CAT = {'pt':'categorias_pt','en':'categorias_en','es':'categorias_es','fr':'categorias_fr'}

def e(s):  # texto já vem sem HTML; permite <a> marcados como [[texto|url]]
    out = html.escape(s, quote=False)
    import re
    return re.sub(r'\[\[([^|\]]+)\|([^\]]+)\]\]', lambda m: f'<a href="{m.group(2)}" class="dw-link">{m.group(1)}</a>', out)

def a(s): return html.escape(s, quote=True)

def corpo(lang, M, T, img):
    B = L[lang]; h = []
    P = lambda t: f'<p class="dw-p">{e(t)}</p>'
    h.append('<div data-rt-embed-type="true"><section id="inicio" class="dw-section"><div class="dw-wrap">')
    h.append(f'<div class="dw-kicker">{e(B["mapa"])} · {e(T["kicker"])} · {e(B["regiao"])}</div><p class="dw-lead">{e(T["lead"])}</p>')
    h.append(f'<figure class="ds-hero"><img src="{img}" alt="{a(T["alt"])}" class="ds-hero-img" loading="lazy"><figcaption class="dw-cap">{e(T["cap"])} {B["foto"]}: {e(T.get("autor", M["autor"]))}, {e(T.get("licenca", M["licenca"]))}, {B["via"]} <a href="https://commons.wikimedia.org/wiki/File:{a(M["arquivo"].replace(" ","_"))}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>')
    h.append('<div class="dw-grid2"><div>' + ''.join(P(x) for x in T['intro']) + '</div><div class="dw-facts">' + ''.join(f'<div class="dw-fact-l">{e(k)}</div><div class="dw-fact-v">{e(v)}</div>' for k, v in T['facts']) + '</div></div>')
    h.append('<div class="dw-stats">' + ''.join(f'<div class="dw-stat"><div class="dw-stat-n">{e(n)}</div><div class="dw-stat-t">{e(t)}</div></div>' for n, t in T['stats']) + '</div>')
    h.append('<div class="dw-nav">' + ''.join(f'<a href="#{i}" class="dw-nav-a">{e(n)}</a>' for i, n in zip(IDS, B['nav'])) + '</div></div></section>')
    alt = ['ds-sec-alt', 'dw-section']
    def sec(k, inner):
        cls = alt[IDS.index(k) % 2]
        return f'<section id="{k}" class="{cls}"><div class="dw-wrap"><h2 class="dw-h2">{e(B["h2"][IDS.index(k)])}</h2>{inner}</div></section>'
    cards = lambda cs: '<div class="dw-cards">' + ''.join('<div class="ds-card"><div class="ds-card-body">' + (f'<div class="ds-meta">{e(c[0])}</div>' if c[0] else '') + f'<h3 class="dw-card-h">{e(c[1])}</h3><p class="dw-card-p">{e(c[2])}</p></div></div>' for c in cs) + '</div>'
    h.append(sec('o-que-fazer', P(T['fazer_intro']) + cards(T['fazer'])))
    mmd = json.loads(json.dumps(M['mm']))
    for i, lb in enumerate(T.get('pts_lbl') or []):
        if lb: mmd['pts'][i][2] = lb
    mm = json.dumps(mmd, ensure_ascii=False, separators=(',', ':'))
    h.append(sec('mapa', P(T['mapa']) + f"<figure class=\"ds-fig-map\" data-mm='{mm}'><img src=\"{img}\" alt=\"{a(T['mapalt'])}\" class=\"dw-img\" loading=\"lazy\"><figcaption class=\"dw-cap\">{e(B['capmap'])}</figcaption></figure><div class=\"dw-btns\"><a href=\"/mundo-was/mapa-da-aventura\" class=\"dw-btn\">{e(B['btn'])}</a></div>"))
    ms = B['meses'].split(); cl = {'h': 'ds-m-hi', 'm': 'ds-m-mid', 'l': 'ds-m-lo'}
    months = '<div class="ds-months">' + ''.join(f'<div class="{cl[c]}">{m}</div>' for m, c in zip(ms, M['meses'])) + '</div>'
    key = f'<p class="dw-small"><span class="ds-key-hi">■</span> {B["key"][0]}  ·  <span class="ds-key-mid">■</span> {B["key"][1]}  ·  <span class="ds-key-lo">■</span> {B["key"][2]}</p>'
    h.append(sec('quando-ir', ''.join(P(x) for x in T['quando']) + months + key))
    h.append(sec('como-chegar', P(T['chegar']) + cards([('',) + tuple(c) for c in T['chegar_cards']])))
    h.append(sec('custos', ''.join(P(x) for x in T['custos'])))
    h.append(sec('seguranca', '<ul class="ds-list">' + ''.join(f'<li class="ds-li">{e(x)}</li>' for x in T['seguranca']) + '</ul>'))
    h.append(sec('natureza', ''.join(P(x) for x in T['natureza'])))
    tl = '<div class="dw-tl">' + ''.join(f'<div class="dw-tl-item"><div class="dw-tl-dot"></div><div class="dw-tl-y">{e(y)}</div><div class="dw-tl-t">{e(t)}</div></div>' for y, t in T['tl']) + '</div>'
    h.append(sec('historia', ''.join(P(x) for x in T['historia']) + tl))
    src = ''.join(f'<p class="dw-small"><a href="{a(u)}" class="dw-link" target="_blank" rel="noopener">{e(t)}</a></p>' for t, u in T['fontes'])
    h.append(f'<section id="creditos" class="ds-sec-alt"><div class="dw-wrap"><h2 class="dw-h2">{e(B["h2"][8])}</h2><p class="dw-p">{e(B["cred"])}</p>{src}<p class="dw-small">{e(B["fotos"])}</p><div class="dw-btns"><a href="/mundo-was/mapa-da-aventura" class="dw-btn">{e(B["btn"])}</a><a href="/mundo-was/grandes-exploradores" class="dw-btn">{e(B["btn2"])}</a></div></div></section>')
    c = M['mm']['c']
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "TouristAttraction", "name": T['nome'], "description": T['lead'], "geo": {"@type": "GeoCoordinates", "latitude": c[1], "longitude": c[0]},
         "image": img, "url": ('https://worldadventuresociety.org' + ('' if lang == 'pt' else '/' + lang) + '/destinations/' + M['slug']),
         "address": {"@type": "PostalAddress", "addressCountry": M['pais']}, "sameAs": [T['wiki']], "alternateName": T.get('alt_names', [])},
        {"@type": "Article", "headline": T['headline'], "image": img, "inLanguage": B['inlang'], "dateModified": "2026-12-13",
         "author": {"@type": "Organization", "name": "World Adventure Society"}, "publisher": {"@type": "Organization", "name": "World Adventure Society", "url": "https://worldadventuresociety.org"}}]}
    h.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')) + '</script></div>')
    return ''.join(h)

def campos(lang, M, T, img, fileid=None):
    fd = {'name': T['nome'], 'slug': M['slug'], 'resumo': T['resumo'], 'titulo-seo': T['seo_t'], 'descricao-seo': T['seo_d'],
          'categorias': M['cat'][lang], 'continente': 'b1781d39465414bac2f2d14da0d8927e',
          'icone-do-cabecalho': M['icone'], 'publicado-em': '2026-12-13T12:00:00.000Z', 'atualizado-em': '2026-12-13T12:00:00.000Z',
          'corpo': corpo(lang, M, T, img)}
    fd['foto-principal'] = ({'fileId': fileid, 'url': img, 'alt': T['alt']} if fileid else {'url': img, 'alt': T['alt']})
    if M.get('exploradores'): fd['exploradores-que-passaram-por-aqui'] = M['exploradores']
    return fd
