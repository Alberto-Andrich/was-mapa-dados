"""Destaque do Plantão: Baffin (28/12/2026, chat 80). Lê TEXTO-{PT,EN,ES,FR}.md, grava a fila do CMS e completa o cartão em v1/plantao/destaques-1.json (sem ligar).
  python3 -B montar.py <id-do-item>     (sem id: usa __ID__ só para ver)
Não grava no Webflow, não publica, não usa git. Ligar: ferramentas/home-destaques-2026-12-26/destaque.py liga <slug>, só com a página no ar."""
import html, json, os, re, sys
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import info
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..')
LG = ('pt', 'en', 'es', 'fr'); LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
COL = '6b2dbfd092479ff5b0b93380'; SLUG = 'baffin-island-loop-ski-foot-packraft'; W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'; SITE = 'https://www.worldadventuresociety.org'
HORA = '2026-12-28T12:00:00-03:00'
L = lambda *a: dict(zip(LG, a)); pre = lambda l: '' if l == 'pt' else '/' + l
NOME = L('Destaque do Plantão', 'Newswire Feature', 'Destacado del Plantão', 'À la une du Fil WAS'); PL = L('Plantão WAS', 'WAS Newswire', 'Plantão WAS', 'Fil WAS')
VOLTA = L('Voltar ao Plantão WAS', 'Back to the WAS Newswire', 'Volver al Plantão WAS', 'Retour au Fil WAS'); TRI = L('Você está em', 'You are here', 'Está en', 'Vous êtes ici')
ASS = L('Aventura no Ártico', 'Arctic adventure', 'Aventura en el Ártico', 'Aventure en Arctique')
DATA = L('28 de dezembro de 2026', '28 December 2026', '28 de diciembre de 2026', '28 décembre 2026')
IA = L('Escrito com IA, com fontes citadas', 'Written with AI, with sources cited', 'Escrito con IA, con fuentes citadas', 'Écrit avec l’IA, sources citées')
REV = L('Revisado por {} em 28 de dezembro de 2026, às 11h21 (Brasília)', 'Reviewed by {} on 28 December 2026, at 11:21 a.m. (Brasília time)', 'Revisado por {} el 28 de diciembre de 2026, a las 11:21 (Brasilia)', 'Relu par {} le 28 décembre 2026 à 11\u00a0h\u00a021 (Brasília)'); ALB = lambda l: f'<a href="{pre(l)}/aventureiros-e-exploradores/al-andrich" class="dw-link">Alberto Andrich</a>'
FOTO = L('Foto: ', 'Photo: ', 'Foto: ', 'Photo\u00a0: '); VIA = L('via', 'via', 'vía', 'via'); LEIA = L('Leia também', 'Read also', 'Lee también', 'À lire aussi')
CONS = L('Fontes consultadas em 26 e 28 de dezembro de 2026.', 'Sources consulted on 26 and 28 December 2026.', 'Fuentes consultadas el 26 y el 28 de diciembre de 2026.', 'Sources consultées les 26 et 28 décembre 2026.')
ARQ = L('Foto de arquivo, não é da expedição.', 'Archive photo, not from the expedition.', 'Foto de archivo, no es de la expedición.', 'Photo d’archives, elle ne vient pas de l’expédition.')
F = {
 'capa': dict(k='Auyuittuq_ThorPeak_2007-fd7e8798', a='Paul Gierszewski', lic=L('domínio público', 'public domain', 'dominio público', 'domaine public'), p='https://commons.wikimedia.org/wiki/File:Auyuittuq_ThorPeak_2007.JPG',
  alt=L('Uma pessoa de mochila caminha sozinha num vale de areia, entre paredões, com o pico Thor ao fundo', 'A lone hiker with a backpack crosses a sandy valley between rock walls, with Thor Peak in the background', 'Una persona con mochila camina sola por un valle de arena, entre paredones, con el pico Thor al fondo', 'Une personne seule, sac au dos, traverse une vallée de sable entre des parois, avec le pic Thor au fond'),
  leg=L('Caminhada rumo ao pico Thor, no Parque Nacional Auyuittuq, em 2007.', 'Hiking towards Thor Peak, in Auyuittuq National Park, in 2007.', 'Caminata hacia el pico Thor, en el Parque Nacional Auyuittuq, en 2007.', 'Marche vers le pic Thor, dans le parc national Auyuittuq, en 2007.')),
 1: dict(k='DJI_0555__3_-d583ef26', a='Orjanopp', lic='CC BY-SA 4.0', p='https://commons.wikimedia.org/wiki/File:DJI_0555_(3).jpg',
  alt=L('Vista do alto, dois botes infláveis, um vermelho e um amarelo, parados num banco de cascalho junto a um rio verde-claro', 'Seen from above, two inflatable boats, one red and one yellow, rest on a gravel bar beside a pale green river', 'Vista desde arriba, dos botes inflables, uno rojo y otro amarillo, detenidos en un banco de grava junto a un río verde claro', 'Vus d’en haut, deux canots gonflables, un rouge et un jaune, posés sur un banc de gravier au bord d’une rivière vert pâle'),
  leg=L('Packrafts num rio de degelo na Noruega: o mesmo tipo de bote que a dupla levou.', 'Packrafts on a glacial river in Norway: the same type of boat the pair carried.', 'Packrafts en un río de deshielo en Noruega: el mismo tipo de bote que llevó la dupla.', 'Des packrafts sur une rivière glaciaire en Norvège\u00a0: le même type de bateau que celui du duo.')),
 3: dict(k='Baffin_Island_Northeast_Coast_1997-08-07-c150aac0', a='Ansgar Walk', lic='CC BY-SA 2.5', p='https://commons.wikimedia.org/wiki/File:Baffin_Island_Northeast_Coast_1997-08-07.jpg',
  alt=L('Vista aérea de um paredão à beira de um fiorde azul, com uma geleira que desce da montanha até perto da água', 'Aerial view of a cliff on the edge of a blue fjord, with a glacier running down from the mountain almost to the water', 'Vista aérea de un paredón al borde de un fiordo azul, con un glaciar que baja de la montaña hasta cerca del agua', 'Vue aérienne d’une falaise au bord d’un fjord bleu, avec un glacier qui descend de la montagne presque jusqu’à l’eau'),
  leg=L('A costa nordeste de Baffin, ao norte de Clyde River, em 1997. O fiorde se chama Kangiqtualuk Uqquqti, antes Sam Ford.', 'Baffin’s north-east coast, north of Clyde River, in 1997. The fjord is called Kangiqtualuk Uqquqti, formerly Sam Ford.', 'La costa noreste de Baffin, al norte de Clyde River, en 1997. El fiordo se llama Kangiqtualuk Uqquqti, antes Sam Ford.', 'La côte nord-est de Baffin, au nord de Clyde River, en 1997. Le fjord s’appelle Kangiqtualuk Uqquqti, autrefois Sam Ford.')),
 6: dict(k='Clyde_River-e6606e24', a='Slp1', lic=L('domínio público', 'public domain', 'dominio público', 'domaine public'), p='https://commons.wikimedia.org/wiki/File:Clyde_River.JPG',
  alt=L('Trenós de madeira e um barco virado descansam na margem, com o mar escuro e casas ao longe', 'Wooden sleds and an upturned boat rest on the shore, with dark sea and houses in the distance', 'Trineos de madera y un bote volcado descansan en la orilla, con el mar oscuro y casas a lo lejos', 'Des traîneaux en bois et un bateau retourné reposent sur le rivage, avec la mer sombre et des maisons au loin'),
  leg=L('Trenós inuítes, os komatiks, na margem em Clyde River.', 'Inuit sleds, called komatiks, on the shore at Clyde River.', 'Trineos inuit, los komatiks, en la orilla en Clyde River.', 'Des traîneaux inuits, les komatiks, sur le rivage à Clyde River.'))}
LEI = [('/world/polar-route', L('Rota Polar: a Passagem Noroeste num catamarã sem motor', 'Polar Route: the Northwest Passage on an engineless catamaran', 'Ruta Polar: el Paso del Noroeste en un catamarán sin motor', 'Route polaire\u00a0: le passage du Nord-Ouest sur un catamaran sans moteur')),
 ('/world/inuit', L('Inuit: viver onde o mar congela', 'Inuit: living where the sea freezes', 'Inuit: vivir donde el mar se congela', 'Inuit\u00a0: vivre là où la mer gèle')),
 ('/explorers/taqulittuq', L('Taqulittuq, a intérprete do Ártico', 'Taqulittuq, the interpreter of the Arctic', 'Taqulittuq, la intérprete del Ártico', 'Taqulittuq, l’interprète de l’Arctique')),
 ('/explorers/martin-frobisher', L('Martin Frobisher e as três viagens a Baffin', 'Martin Frobisher and his three voyages to Baffin', 'Martin Frobisher y sus tres viajes a Baffin', 'Martin Frobisher et ses trois voyages à Baffin')),
 ('/world/calculated-risk', L('O risco calculado: como os aventureiros decidem', 'Calculated risk: how adventurers decide', 'El riesgo calculado: cómo deciden los aventureros', 'Le risque calculé\u00a0: comment les aventuriers décident'))]
P = [(-68.52167, 63.74944, L(*['Iqaluit'] * 4), L('Partida em 28 de maio e chegada em 19 de outubro de 2026.', 'Start on 28 May and finish on 19 October 2026.', 'Salida el 28 de mayo y llegada el 19 de octubre de 2026.', 'Départ le 28 mai et arrivée le 19 octobre 2026.')),
 (-65.71528, 66.14444, L(*['Pangnirtung'] * 4), L('Panniqtuuq, “lugar do caribu macho”.', 'Panniqtuuq, “place of the bull caribou”.', 'Panniqtuuq, “lugar del caribú macho”.', 'Panniqtuuq, «\u00a0lieu du caribou mâle\u00a0».')),
 (-65.317, 66.533, L('Pico Thor', 'Thor Peak', 'Pico Thor', 'Pic Thor'), L('No Parque Nacional Auyuittuq.', 'In Auyuittuq National Park.', 'En el Parque Nacional Auyuittuq.', 'Dans le parc national Auyuittuq.')),
 (-64.02806, 67.55472, L(*['Qikiqtarjuaq'] * 4), L('“Ilha grande”.', '“Big island”.', '“Isla grande”.', '«\u00a0Grande île\u00a0».')),
 (-68.59444, 70.46806, L(*['Clyde River'] * 4), L('Kangiqtugaapik, “pequena enseada bonita”.', 'Kangiqtugaapik, “nice little inlet”.', 'Kangiqtugaapik, “pequeña ensenada bonita”.', 'Kangiqtugaapik, «\u00a0jolie petite anse\u00a0».')),
 (-77.96111, 72.7, L(*['Pond Inlet'] * 4), L('Mittimatalik, “onde Mittima está enterrado”.', 'Mittimatalik, “where Mittima is buried”.', 'Mittimatalik, “donde está enterrado Mittima”.', 'Mittimatalik, «\u00a0là où Mittima est enterré\u00a0».')),
 (-81.8, 69.383, L(*['Igloolik'] * 4), L('Última vila antes de 40 dias sem reabastecer.', 'The last community before 40 days with no resupply.', 'El último pueblo antes de 40 días sin reabastecerse.', 'Le dernier village avant 40 jours sans ravitaillement.')),
 (-71.3327, 66.6436, L('Lago Nettilling', 'Nettilling Lake', 'Lago Nettilling', 'Lac Nettilling'), L('O maior lago do mundo dentro de uma ilha.', 'The largest lake in the world on an island.', 'El lago más grande del mundo dentro de una isla.', 'Le plus grand lac du monde situé sur une île.'))]
ROTA = [[round(b, 3), round(a, 3)] for a, b, _ in info.PTS]  # 110 pontos do rastreador deles
MT = L('O caminho no mapa', 'The route on the map', 'El camino en el mapa', 'Le parcours sur la carte')
MC = L('A linha liga os 110 pontos que a dupla registrou, quase um por acampamento. Entre um ponto e outro, o caminho real faz mais curvas. Dados da rota: {}.', 'The line links the 110 points the pair recorded, almost one per camp. Between points, the real path winds more. Route data: {}.', 'La línea une los 110 puntos que registró la dupla, casi uno por campamento. Entre un punto y otro, el camino real tiene más curvas. Datos de la ruta: {}.', 'La ligne relie les 110 points enregistrés par le duo, presque un par campement. Entre deux points, le vrai chemin est plus sinueux. Données du parcours\u00a0: {}.')
MC = {l: v.format(f'<a href="{info.RAST}" class="dw-link" target="_blank" rel="noopener">Caleb McDaniels, Henry Penfold</a>') for l, v in MC.items()}
PES = [(-122.4567, 37.8735, L('Tiburon, Califórnia', 'Tiburon, California', 'Tiburon, California', 'Tiburon, Californie'), 'Caleb McDaniels'), (-68.6776, 44.2242, L(*['Deer Isle, Maine'] * 4), 'Henry Penfold')]
CID = L('Cidade de origem', 'Home town', 'Ciudad de origen', 'Ville d’origine'); CIT = L('Cidade de origem de {}, segundo a universidade dele, o Bowdoin College.', 'Home town of {}, according to his university, Bowdoin College.', 'Ciudad de origen de {}, según su universidad, el Bowdoin College.', 'Ville d’origine de {}, selon son université, le Bowdoin College.'); VS = L('Ilha de Baffin', 'Baffin Island', 'Isla de Baffin', 'Île de Baffin'), L('De onde eles vêm', 'Where they come from', 'De dónde vienen', 'D’où ils viennent')
ML = L('Rota da expedição', 'Expedition route', 'Ruta de la expedición', 'Parcours de l’expédition'); MK = L('Lugar da rota', 'Place on the route', 'Lugar de la ruta', 'Lieu du parcours')
MA = L('Mapa da ilha de Baffin com a rota da volta, que sai de Iqaluit e passa por Pangnirtung, Qikiqtarjuaq, Clyde River, Pond Inlet e Igloolik', 'Map of Baffin Island with the loop, from Iqaluit through Pangnirtung, Qikiqtarjuaq, Clyde River, Pond Inlet and Igloolik', 'Mapa de la isla de Baffin con la ruta de la vuelta, desde Iqaluit por Pangnirtung, Qikiqtarjuaq, Clyde River, Pond Inlet e Igloolik', 'Carte de l’île de Baffin avec le parcours, d’Iqaluit à Pangnirtung, Qikiqtarjuaq, Clyde River, Pond Inlet et Igloolik')
E = html.escape

def inl(s, l):
    s = re.sub(r'"([^"]+)"', r'“\1”', s); s = E(s, quote=False)
    def lk(m):
        if m[2].startswith('http'): return f'<a href="{m[2]}" class="dw-link" target="_blank" rel="noopener">{m[1]}</a>'
        return f'<a href="{pre(l)}{re.sub("^/(en|es|fr)(?=/)", "", m[2])}" class="dw-link">{m[1]}</a>'
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lk, s))
def fig(f, l, capa=False):
    b = W + 'leves-h/' + f['k']; lic = f['lic'][l] if isinstance(f['lic'], dict) else f['lic']
    im = f'<img src="{b}-1600.webp" srcset="{b}-800.webp 800w, {b}-1600.webp 1600w" sizes="(max-width:820px) 100vw, 820px" alt="{E(f["alt"][l])}" class="dw-img" ' + ('fetchpriority="high" style="object-position:50% 60%">' if capa else 'loading="lazy" decoding="async">')
    return f'<figure class="dw-fig{" rd-abertura" if capa else ""}" style="max-width:820px;margin-left:auto;margin-right:auto">{im}<figcaption class="dw-cap">{E(f["leg"][l], quote=False)} {ARQ[l]} {FOTO[l]}{f["a"]}, {lic}, {VIA[l]} <a href="{f["p"]}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>'
def mapa(l):
    cfg = {'k': 'X', 'so': 1, 'ord': 1, 'nm': 1, 'sel': 0, 'kt': MK[l], 'alt': MA[l], 'tk': CID[l], 'bb': [-83.5, -62.5, 63.0, 73.3], 'pts': [[x, y, n[l], 'poi', None, t[l]] for x, y, n, t in P] + [[x, y, n[l], 'cid', None, CIT[l].format(q)] for x, y, n, q in PES], 'lin': [{'n': ML[l], 'c': '#ff5a4a', 'p': ROTA, 'cru': 1}], 'vs': [{'n': VS[0][l], 'bb': [-83.5, -62.5, 63.0, 73.3]}, {'n': VS[1][l], 'bb': [-125, -60, 36, 72]}]}
    return f'<div id="mapa" style="margin-top:44px"><h2 class="dw-h2">{MT[l]}</h2></div><figure class="ds-fig-map" data-mm="{E(json.dumps(cfg, ensure_ascii=False, separators=(",", ":")))}"><figcaption class="dw-cap">{MC[l]}</figcaption></figure>'

def le(l):
    s = open(f'{A}/TEXTO-{l.upper()}.md', encoding='utf8').read()
    d = {'titulo': re.search(r'^# (.+)$', s, re.M)[1].strip()}; topo, resto = s.split('<!-- corpo:início -->'); corpo, fim = resto.split('<!-- corpo:fim -->')
    d['linha'] = re.findall(r'^\*\*[^*]+\*\*\s*(.+)$', topo, re.M)[1].strip()
    x = re.split(r'^## (.+)$', corpo, flags=re.M); par = lambda t: [p.strip() for p in re.split(r'\n\s*\n', t) if p.strip()]
    d['abre'] = par(x[0]); d['secs'] = [(x[i].strip(), par(x[i + 1])) for i in range(1, len(x), 2)]
    y = re.split(r'^### (.+)$', fim.split('<!-- seo -->')[0], flags=re.M); assert len(y) == 5, l
    d['risco'] = (y[1].strip(), par(y[2])); d['fontes'] = (y[3].strip(), [z[2:].strip() for z in y[4].strip().split('\n') if z.startswith('- ')])
    if l == 'pt': d['seo_t'], d['seo_d'] = 'Ilha de Baffin em 145 dias: esqui, bota e packraft', 'Dois americanos fecharam um circuito de 3.262 km pela ilha de Baffin, no Ártico: a rota, as vilas inuítes, os ursos-polares e 40 dias sem reabastecer.'
    else: d['seo_t'], d['seo_d'] = (re.search(rf'^{k}: (.+)$', s, re.M)[1].strip().strip('"') for k in ('seo_t', 'seo_d'))
    assert len(d['secs']) == 8 and len(d['seo_t']) <= 60 and len(d['seo_d']) <= 155, (l, len(d['secs']), len(d['seo_t']), len(d['seo_d'])); return d

def corpo(d, l):
    pr = lambda p: '<p class="dw-p">' + inl(p, l) + '</p>'
    o = [f'<div data-rt-embed-type="true"><style>.ds-head-icon{{content:url("{W}icones-cabecalho/explorar-polos-1.svg")}}</style>{info.CSS}<section id="inicio" class="dw-section"><div class="dw-wrap"><nav aria-label="{TRI[l]}"><p class="dw-small"><a href="{pre(l)}/news-now" class="dw-link">{PL[l]}</a> <span aria-hidden="true">›</span> {NOME[l]}</p></nav>', fig(F['capa'], l, True),
         f'<div class="dw-kicker">{NOME[l]} · {ASS[l]}</div><p class="dw-lead">{inl(d["linha"], l)}</p><p class="dw-small">{DATA[l]} · {IA[l]} · {REV[l].format(ALB(l))}</p>'] + [pr(p) for p in d['abre']]
    for i, (t, ps) in enumerate(d['secs'], 1):
        o.append(f'<div id="s{i}" style="margin-top:44px"><h2 class="dw-h2">{inl(t, l)}</h2></div>')
        for n, p in enumerate(ps):
            if p.startswith('|'):
                li = [[c.strip() for c in r.strip().strip('|').split('|')] for r in p.split('\n')][2:]; assert len(li) == 6 and all(len(r) == 2 for r in li), (l, li)
                o.append('<ul class="ds-list" style="margin-bottom:26px">' + ''.join(f'<li class="ds-li">{inl(a, l)}{chr(160) + ":" if l == "fr" else ":"} {inl(b, l)}</li>' for a, b in li) + '</ul>')
            else: o.append(pr(p))
            if n == 0 and i in F: o.append(fig(F[i], l))
            g = {(1, 1): info.modos, (3, 2): info.dia49, (4, 0): info.comida, (4, len(ps) - 1 if i == 4 else -1): info.claridade}.get((i, n))
            if g: o.append(g(l))
        if i == 3: o.append(mapa(l) + info.etapas(l))
    o.append(f'</div></section><section id="creditos" class="ds-sec-alt"><div class="dw-wrap"><div class="ds-note" style="max-width:820px;margin-left:auto;margin-right:auto;box-sizing:border-box"><strong>{inl(d["risco"][0], l)}.</strong> ' + '<br><br>'.join(inl(p, l) for p in d['risco'][1]) + f'</div><h2 class="dw-h2">{LEIA[l]}</h2><ul class="ds-list">' + ''.join(f'<li class="ds-li"><a href="{pre(l)}{u}" class="dw-link">{t[l]}</a></li>' for u, t in LEI) + f'</ul><div class="dw-btns"><a href="{pre(l)}/news-now" class="dw-btn">{VOLTA[l]}</a></div>')
    o.append(f'<h2 class="dw-h2" style="margin-top:44px">{d["fontes"][0]}</h2><ul class="ds-list">' + ''.join(f'<li class="ds-li">{inl(x, l)}</li>' for x in d['fontes'][1]) + f'</ul><p class="dw-small">{CONS[l]}</p></div></section>')
    url = f'{SITE}{pre(l)}/news-features/{SLUG}'; org = {'@type': 'Organization', 'name': 'World Adventure Society', 'url': SITE}; lang = 'pt-BR' if l == 'pt' else l; img = W + 'leves-h/' + F['capa']['k'] + '-1600.webp'
    ld = {'@context': 'https://schema.org', '@graph': [{'@type': 'NewsArticle', '@id': url + '#article', 'headline': d['titulo'], 'description': d['seo_d'], 'image': [img], 'datePublished': HORA, 'dateModified': HORA, 'inLanguage': lang, 'articleSection': NOME[l], 'author': org, 'publisher': org, 'mainEntityOfPage': {'@id': url + '#webpage'},
        'citation': re.findall(r'\((https?://[^)\s]+)\)', ' '.join(d['fontes'][1])), 'about': [{'@type': 'Person', 'name': 'Caleb McDaniels'}, {'@type': 'Person', 'name': 'Henry Penfold'}], 'contentLocation': {'@type': 'Place', 'name': 'Baffin Island', 'geo': {'@type': 'GeoCoordinates', 'latitude': 68.5, 'longitude': -70.0}}},
      {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': d['seo_t'], 'inLanguage': lang, **({'reviewedBy': {'@type': 'Person', 'name': 'Alberto Andrich'}, 'lastReviewed': '2026-12-28'} if l == 'pt' else {})}, {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'WAS', 'item': SITE + pre(l)}, {'@type': 'ListItem', 'position': 2, 'name': PL[l], 'item': f'{SITE}{pre(l)}/news-now'}, {'@type': 'ListItem', 'position': 3, 'name': d['titulo']}]}]}
    return ''.join(o) + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + f'</script><script defer src="{W}mini/mini-mapa-reportagens-v8.js"></script></div>'

if __name__ == '__main__':
    idi = sys.argv[1] if len(sys.argv) > 1 else '__ID__'; its = []; D = {l: le(l) for l in LG}; img = W + 'leves-h/' + F['capa']['k'] + '-1600.webp'
    n = {len(re.findall(r'\n', '\n'.join(sum([ps for _, ps in D[l]['secs']], [])))) for l in LG}; assert len(n) == 1, ('parágrafos diferentes', n)
    assert len({tuple(re.findall(r'\((https?://[^)\s]+)\)', ' '.join(D[l]['fontes'][1]))) for l in LG}) == 1, 'fontes diferentes'
    for l in LG:
        d = D[l]; c = corpo(d, l); assert '—' not in c and '**' not in c and '](' not in c, l
        its.append({'id': idi, 'cmsLocaleId': LOC[l], 'fieldData': {'name': d['titulo'], 'chapeu': f'{NOME[l]} · {ASS[l]}', 'resumo': d['linha'], 'titulo-seo': d['seo_t'], 'descricao-seo': d['seo_d'], 'corpo': c, 'revisado-por': REV[l].format('Alberto Andrich'), 'icone-do-worker': W + 'icones-cabecalho/explorar-polos-1.svg', 'foto-do-worker': img, 'foto-de-compartilhamento-worker': img, 'publicado-em': '2026-12-28T15:00:00.000Z', 'atualizado-em': '2026-12-28T15:00:00.000Z'}})
        open(f'/tmp/baffin-{l}.html', 'w').write(f'<!doctype html><html lang="{l}"><meta charset="utf8"><title>{d["titulo"]}</title><h1>{d["titulo"]}</h1>{c}')
    json.dump({'colecao': COL, 'itens': its}, open(R + '/ferramentas/cms/fila/destaque-baffin-1.json', 'w'), ensure_ascii=False, indent=1)
    p = R + '/v1/plantao/destaques-1.json'; j = json.load(open(p)); x = next(a for a in j['destaques'] if a['slug'] == SLUG)
    x['foto'] = W + 'leves-h/' + F['capa']['k']; x['foco'] = '50% 60%'; x['revisor'] = 'Alberto Andrich'
    if x.get('pendencias'): x['pendencias'] = ['página publicada nas 4 línguas']
    for l in LG: x['t'][l].update(titulo=D[l]['titulo'], alt=F['capa']['alt'][l], credito=f'{FOTO[l]}{F["capa"]["a"]}, {F["capa"]["lic"][l]}, {VIA[l]} Wikimedia Commons')
    json.dump(j, open(p, 'w'), ensure_ascii=False, indent=1); open(p, 'a').write('\n'); print('ok', [len(i['fieldData']['corpo']) for i in its])
