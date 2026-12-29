"""Destaque do Plantão: Kamchatka–Chukotka de caiaque (29/12/2026). Lê TEXTO-{PT,EN,ES,FR}.md, grava a fila do CMS
(ferramentas/cms/fila/destaque-kamchatka-1.json) e o item em v1/plantao/destaques-1.json (via destaque.py novo).
  python3 -B montar.py
Não grava no Webflow, não publica, não usa git."""
import html, json, os, re, sys, urllib.parse
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..')
LG = ('pt', 'en', 'es', 'fr'); LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
COL = '6b2dbfd092479ff5b0b93380'; ID = '6b33e844394f5199fc4a38f2'; SLUG = 'kamchatka-bering-strait-solo-kayak'
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'; SITE = 'https://www.worldadventuresociety.org'
HORA = '2026-12-29T14:02:00-03:00'; ICONE = W + 'icones-cabecalho/explorar-oceanos-1.svg'
L = lambda *a: dict(zip(LG, a)); pre = lambda l: '' if l == 'pt' else '/' + l
def lvck(f):  # mesma chave de ferramentas/fotos-leves/commons.py
    f = urllib.parse.unquote(f).replace(' ', '_'); h = 5381
    for ch in [ord(c) for c in f]: h = ((h * 33) ^ ch) & 0xffffffff
    return re.sub(r'[^A-Za-z0-9_-]', '_', re.sub(r'\.[A-Za-z0-9]+$', '', f))[:60] + '-' + format(h, 'x')
NOME = L('Destaque do Plantão', 'Newswire Feature', 'Destacado del Plantão', 'À la une du Fil WAS'); PL = L('Plantão WAS', 'WAS Newswire', 'Plantão WAS', 'Fil WAS')
VOLTA = L('Voltar ao Plantão WAS', 'Back to the WAS Newswire', 'Volver al Plantão WAS', 'Retour au Fil WAS'); TRI = L('Você está em', 'You are here', 'Está en', 'Vous êtes ici')
ASS = L('Aventura no mar', 'Sea adventure', 'Aventura en el mar', 'Aventure en mer')
DATA = L('29 de dezembro de 2026', '29 December 2026', '29 de diciembre de 2026', '29 décembre 2026')
IA = L('Escrito com IA, com fontes citadas', 'Written with AI, with sources cited', 'Escrito con IA, con fuentes citadas', 'Écrit avec l’IA, sources citées')
REV = L('Revisado por {} em 29 de dezembro de 2026, às 14h02 (Brasília)', 'Reviewed by {} on 29 December 2026, at 2:02 p.m. (Brasília time)', 'Revisado por {} el 29 de diciembre de 2026, a las 14:02 (Brasilia)', 'Relu par {} le 29 décembre 2026 à 14\u00a0h\u00a002 (Brasília)')
ALB = lambda l: f'<a href="{pre(l)}/aventureiros-e-exploradores/al-andrich" class="dw-link">Alberto Andrich</a>'
FOTO = L('Foto: ', 'Photo: ', 'Foto: ', 'Photo\u00a0: '); VIA = L('via', 'via', 'vía', 'via'); LEIA = L('Leia também', 'Read also', 'Lee también', 'À lire aussi')
CONS = L('Fontes consultadas em 29 de dezembro de 2026.', 'Sources consulted on 29 December 2026.', 'Fuentes consultadas el 29 de diciembre de 2026.', 'Sources consultées le 29 décembre 2026.')
ARQ = L('Foto de arquivo, não é da expedição.', 'Archive photo, not from the expedition.', 'Foto de archivo, no es de la expedición.', 'Photo d’archives, elle ne vient pas de l’expédition.')
C = 'https://commons.wikimedia.org/wiki/File:'
F = {
 'capa': dict(f='Kap Deschnjow 4 2014-08-17.jpg', a='Ansgar Walk', lic='CC BY-SA 3.0',
  alt=L('Morros verdes e encostas claras descem até o mar azul no cabo Dejniov, sob um céu com poucas nuvens', 'Green hills and pale slopes run down to the blue sea at Cape Dezhnev, under a sky with a few clouds', 'Colinas verdes y laderas claras bajan hasta el mar azul en el cabo Dezhnev, bajo un cielo con pocas nubes', 'Des collines vertes et des pentes claires descendent vers la mer bleue au cap Dejnev, sous un ciel peu nuageux'),
  leg=L('O cabo Dejniov, ponto mais a leste da Ásia, visto do mar em 2014.', 'Cape Dezhnev, the easternmost point of Asia, seen from the sea in 2014.', 'El cabo Dezhnev, el punto más oriental de Asia, visto desde el mar en 2014.', 'Le cap Dejnev, point le plus oriental de l’Asie, vu de la mer en 2014.')),
 1: dict(f='Халактырский пляж (лето).jpg', a='Алексей Чернышев', lic='CC BY-SA 4.0',
  alt=L('Uma longa praia de areia escura segue reta ao lado do oceano, com morros ao fundo e o sol baixo', 'A long dark-sand beach runs straight beside the ocean, with hills behind and a low sun', 'Una larga playa de arena oscura sigue recta junto al océano, con colinas al fondo y el sol bajo', 'Une longue plage de sable sombre longe l’océan en ligne droite, avec des collines au fond et un soleil bas'),
  leg=L('A praia Khalaktyrsky, perto de Petropavlovsk-Kamchatsky, de onde ele saiu.', 'Khalaktyrsky Beach, near Petropavlovsk-Kamchatsky, where he set out.', 'La playa Jalaktirski, cerca de Petropávlovsk-Kamchatski, de donde salió.', 'La plage de Khalaktyrski, près de Petropavlovsk-Kamtchatski, d’où il est parti.')),
 3: dict(f='Вулканический пляж.jpg', a='Ted.ns', lic='CC BY 4.0',
  alt=L('Vista do alto, ondas brancas quebram numa praia de areia vulcânica preta', 'Seen from above, white waves break on a black volcanic-sand beach', 'Vista desde arriba, olas blancas rompen en una playa de arena volcánica negra', 'Vues d’en haut, des vagues blanches se brisent sur une plage de sable volcanique noir'),
  leg=L('Ondas do Pacífico numa praia de areia vulcânica da Kamchatka.', 'Pacific waves on a volcanic-sand beach in Kamchatka.', 'Olas del Pacífico en una playa de arena volcánica de Kamchatka.', 'Vagues du Pacifique sur une plage de sable volcanique du Kamtchatka.')),
 5: dict(f='Prowidenija 1 2013-07-25.jpg', a='Ansgar Walk', lic='CC BY-SA 3.0',
  alt=L('Prédios coloridos e uma chaminé à beira de uma baía, entre montanhas íngremes', 'Colourful buildings and a chimney on the shore of a bay, between steep mountains', 'Edificios de colores y una chimenea a orillas de una bahía, entre montañas empinadas', 'Des immeubles colorés et une cheminée au bord d’une baie, entre des montagnes abruptes'),
  leg=L('Provideniya, um dos portos da Chukotka onde ele tinha mantimentos, em 2013.', 'Provideniya, one of the Chukotka ports where he had supplies waiting, in 2013.', 'Providéniya, uno de los puertos de Chukotka donde tenía víveres, en 2013.', 'Providenia, l’un des ports de Tchoukotka où l’attendaient des vivres, en 2013.')),
 6: dict(f='Uelen beach.jpg', a='Dbmonde', lic='CC BY-SA 4.0',
  alt=L('Praia de cascalho cinza com casas baixas e um promontório ao fundo, sob céu nublado', 'A grey shingle beach with low houses and a headland behind, under a cloudy sky', 'Playa de grava gris con casas bajas y un promontorio al fondo, bajo un cielo nublado', 'Une plage de galets gris avec des maisons basses et un promontoire au fond, sous un ciel couvert'),
  leg=L('A praia de Uelen, onde a viagem terminou, em 2018.', 'The beach at Uelen, where the journey ended, in 2018.', 'La playa de Uelen, donde terminó el viaje, en 2018.', 'La plage d’Ouelen, où le voyage s’est terminé, en 2018.'))}
ET_T = L('A rota, de ponto em ponto', 'The route, point by point', 'La ruta, punto por punto', 'Le parcours, étape par étape')
ET = [L('1º de maio: praia Khalaktyrsky, Petropavlovsk-Kamchatsky. Partida, com o pai', '1 May: Khalaktyrsky Beach, Petropavlovsk-Kamchatsky. Start, with his father', '1 de mayo: playa Jalaktirski, Petropávlovsk-Kamchatski. Salida, con su padre', '1er mai : plage de Khalaktyrski, Petropavlovsk-Kamtchatski. Départ, avec son père'),
 L('Ust-Kamchatsk, cerca de 630 km: daqui em diante, sozinho', 'Ust-Kamchatsk, about 630 km: from here on, alone', 'Ust-Kamchatsk, unos 630 km: de aquí en adelante, solo', 'Oust-Kamtchatsk, environ 630 km : à partir d’ici, seul'),
 L('13 de julho: foz do rio Kamenka, divisa com a Chukotka, cerca de 2.400 km', '13 July: mouth of the Kamenka River, border with Chukotka, about 2,400 km', '13 de julio: desembocadura del río Kamenka, límite con Chukotka, unos 2400 km', '13 juillet : embouchure de la Kamenka, limite de la Tchoukotka, environ 2 400 km'),
 L('Khatyrka, Meinypilgyno, Beringovsky: depósitos de mantimentos', 'Khatyrka, Meinypilgyno, Beringovsky: supply caches', 'Jatyrka, Meinypilguino, Beringovski: depósitos de víveres', 'Khatyrka, Meïnypilgyno, Beringovski : dépôts de vivres'),
 L('Agosto: Provideniya e o estreito de Senyavin, com jubartes', 'August: Provideniya and the Senyavin Strait, with humpbacks', 'Agosto: Providéniya y el estrecho de Seniavin, con jorobadas', 'Août : Providenia et le détroit de Seniavine, avec des baleines à bosse'),
 L('Yanrakynnot, Lorino, Lavrentiya; 30 de agosto: parado perto de Naukan', 'Yanrakynnot, Lorino, Lavrentiya; 30 August: halted near Naukan', 'Yanrakynnot, Lorino, Lavréntiya; 30 de agosto: detenido cerca de Naukan', 'Ianrakynnot, Lorino, Lavrentia ; 30 août : arrêté près de Naoukan'),
 L('1º de setembro: cabo Dejniov e Uelen, cerca de 3.830 km em 124 dias', '1 September: Cape Dezhnev and Uelen, about 3,830 km in 124 days', '1 de septiembre: cabo Dezhnev y Uelen, unos 3830 km en 124 días', '1er septembre : cap Dejnev et Ouelen, environ 3 830 km en 124 jours')]
ET_N = L('Datas e distâncias segundo as fontes citadas; o rastro GPS completo não foi publicado.', 'Dates and distances from the sources cited; the full GPS track has not been published.', 'Fechas y distancias según las fuentes citadas; el rastro GPS completo no se ha publicado.', 'Dates et distances selon les sources citées ; la trace GPS complète n’a pas été publiée.')
LEI = [('/destinations/kamchatka-volcanoes', L('Kamchatka: vulcões, Vale dos Gêiseres e ursos', 'Kamchatka: volcanoes, the Valley of Geysers and bears', 'Kamchatka: volcanes, el Valle de los Géiseres y osos', 'Kamtchatka : volcans, vallée des Geysers et ours')),
 ('/destinations/bering-strait', L('Estreito de Bering: o que ver e como chegar', 'Bering Strait: what to see and how to get there', 'Estrecho de Bering: qué ver y cómo llegar', 'Détroit de Béring : que voir et comment y aller')),
 ('/explorers/semyon-dezhnev', L('Semyon Dejnev, o cossaco que separou a Ásia da América', 'Semyon Dezhnev, the Cossack who separated Asia from America', 'Semión Dezhnev, el cosaco que separó Asia de América', 'Semion Dejnev, le cosaque qui a séparé l’Asie de l’Amérique')),
 ('/explorers/vitus-bering', L('Vitus Bering, do estreito ao Alasca', 'Vitus Bering, from the strait to Alaska', 'Vitus Bering, del estrecho a Alaska', 'Vitus Béring, du détroit à l’Alaska')),
 ('/explorers/aleksander-doba', L('Aleksander Doba, três vezes o Atlântico de caiaque', 'Aleksander Doba, across the Atlantic by kayak three times', 'Aleksander Doba, tres veces el Atlántico en kayak', 'Aleksander Doba, trois fois l’Atlantique en kayak'))]
E = html.escape

def inl(s, l):
    s = re.sub(r'"([^"]+)"', (lambda m: f'« {m[1]} »') if l == 'fr' else (lambda m: f'“{m[1]}”'), s); s = E(s, quote=False)
    def lk(m):
        if m[2].startswith('http'): return f'<a href="{m[2]}" class="dw-link" target="_blank" rel="noopener">{m[1]}</a>'
        return f'<a href="{pre(l)}{m[2]}" class="dw-link">{m[1]}</a>'
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lk, s))
def fig(f, l, capa=False):
    b = W + 'leves-h/' + lvck(f['f'])
    im = f'<img src="{b}-1600.webp" srcset="{b}-800.webp 800w, {b}-1600.webp 1600w" sizes="(max-width:820px) 100vw, 820px" alt="{E(f["alt"][l])}" class="dw-img" ' + ('fetchpriority="high" style="object-position:50% 55%">' if capa else 'loading="lazy" decoding="async">')
    return f'<figure class="dw-fig{" rd-abertura" if capa else ""}" style="max-width:820px;margin-left:auto;margin-right:auto">{im}<figcaption class="dw-cap">{E(f["leg"][l], quote=False)} {ARQ[l]} {FOTO[l]}{E(f["a"])}, {f["lic"]}, {VIA[l]} <a href="{C}{urllib.parse.quote(f["f"].replace(" ", "_"))}" class="dw-link" target="_blank" rel="noopener">Wikimedia Commons</a>.</figcaption></figure>'
def etapas(l):
    return f'<div style="margin-top:34px"><h3 class="dw-h2" style="font-size:22px">{ET_T[l]}</h3></div><ul class="ds-list" style="margin-bottom:10px">' + ''.join(f'<li class="ds-li">{E(x[l])}</li>' for x in ET) + f'</ul><p class="dw-small">{ET_N[l]}</p>'

def le(l):
    s = open(f'{A}/TEXTO-{l.upper()}.md', encoding='utf8').read()
    d = {'titulo': re.search(r'^# (.+)$', s, re.M)[1].strip()}; topo, resto = s.split('<!-- corpo:início -->'); corpo, fim = resto.split('<!-- corpo:fim -->')
    d['linha'] = re.findall(r'^\*\*[^*]+\*\*\s*(.+)$', topo, re.M)[1].strip()
    d['seo_t'], d['seo_d'] = (re.search(rf'^{k}: (.+)$', topo, re.M)[1].strip() for k in ('seo_t', 'seo_d'))
    x = re.split(r'^## (.+)$', corpo, flags=re.M); par = lambda t: [p.strip() for p in re.split(r'\n\s*\n', t) if p.strip()]
    d['abre'] = par(x[0]); d['secs'] = [(x[i].strip(), par(x[i + 1])) for i in range(1, len(x), 2)]
    y = re.split(r'^### (.+)$', fim, flags=re.M); assert len(y) == 5, l
    d['risco'] = (y[1].strip(), par(y[2])); d['fontes'] = (y[3].strip(), [z[2:].strip() for z in y[4].strip().split('\n') if z.startswith('- ')])
    assert len(d['secs']) == 6 and len(d['seo_t']) <= 60 and len(d['seo_d']) <= 155, (l, len(d['secs']), len(d['seo_t']), len(d['seo_d'])); return d

def corpo(d, l):
    pr = lambda p: '<p class="dw-p">' + inl(p, l) + '</p>'
    o = [f'<div data-rt-embed-type="true"><style>.ds-head-icon{{content:url("{ICONE}")}}</style><section id="inicio" class="dw-section"><div class="dw-wrap"><nav aria-label="{TRI[l]}"><p class="dw-small"><a href="{pre(l)}/news-now" class="dw-link">{PL[l]}</a> <span aria-hidden="true">›</span> {NOME[l]}</p></nav>', fig(F['capa'], l, True),
         f'<div class="dw-kicker">{NOME[l]} · {ASS[l]}</div><p class="dw-lead">{inl(d["linha"], l)}</p><p class="dw-small">{DATA[l]} · {IA[l]} · {REV[l].format(ALB(l))}</p>'] + [pr(p) for p in d['abre']]
    for i, (t, ps) in enumerate(d['secs'], 1):
        o.append(f'<div id="s{i}" style="margin-top:44px"><h2 class="dw-h2">{inl(t, l)}</h2></div>')
        for n, p in enumerate(ps):
            o.append(pr(p))
            if n == 0 and i in F: o.append(fig(F[i], l))
        if i == 3: o.append(etapas(l))
    o.append(f'</div></section><section id="creditos" class="ds-sec-alt"><div class="dw-wrap"><div class="ds-note" style="max-width:820px;margin-left:auto;margin-right:auto;box-sizing:border-box"><strong>{inl(d["risco"][0], l)}.</strong> ' + '<br><br>'.join(inl(p, l) for p in d['risco'][1]) + f'</div><h2 class="dw-h2">{LEIA[l]}</h2><ul class="ds-list">' + ''.join(f'<li class="ds-li"><a href="{pre(l)}{u}" class="dw-link">{t[l]}</a></li>' for u, t in LEI) + f'</ul><div class="dw-btns"><a href="{pre(l)}/news-now" class="dw-btn">{VOLTA[l]}</a></div>')
    o.append(f'<h2 class="dw-h2" style="margin-top:44px">{d["fontes"][0]}</h2><ul class="ds-list">' + ''.join(f'<li class="ds-li">{inl(x, l)}</li>' for x in d['fontes'][1]) + f'</ul><p class="dw-small">{CONS[l]}</p></div></section>')
    url = f'{SITE}{pre(l)}/news-features/{SLUG}'; org = {'@type': 'Organization', 'name': 'World Adventure Society', 'url': SITE}; lang = 'pt-BR' if l == 'pt' else l; img = W + 'leves-h/' + lvck(F['capa']['f']) + '-1600.webp'
    ld = {'@context': 'https://schema.org', '@graph': [{'@type': 'NewsArticle', '@id': url + '#article', 'headline': d['titulo'], 'description': d['seo_d'], 'image': [img], 'datePublished': HORA, 'dateModified': HORA, 'inLanguage': lang, 'articleSection': NOME[l], 'author': org, 'publisher': org, 'mainEntityOfPage': {'@id': url + '#webpage'},
        'citation': re.findall(r'\((https?://[^)\s]+)\)', ' '.join(d['fontes'][1])), 'about': [{'@type': 'Person', 'name': 'Ivan Klochkov'}], 'contentLocation': {'@type': 'Place', 'name': 'Cape Dezhnev', 'geo': {'@type': 'GeoCoordinates', 'latitude': 66.083, 'longitude': -169.65}}},
      {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': d['seo_t'], 'inLanguage': lang, **({'reviewedBy': {'@type': 'Person', 'name': 'Alberto Andrich'}, 'lastReviewed': '2026-12-29'} if l == 'pt' else {})}, {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'WAS', 'item': SITE + pre(l)}, {'@type': 'ListItem', 'position': 2, 'name': PL[l], 'item': f'{SITE}{pre(l)}/news-now'}, {'@type': 'ListItem', 'position': 3, 'name': d['titulo']}]}]}
    return ''.join(o) + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script></div>'

if __name__ == '__main__':
    its = []; D = {l: le(l) for l in LG}; img = W + 'leves-h/' + lvck(F['capa']['f']) + '-1600.webp'
    assert len({tuple(len(ps) for _, ps in D[l]['secs']) for l in LG}) == 1, 'parágrafos diferentes'
    assert len({tuple(re.findall(r'\((https?://[^)\s]+)\)', ' '.join(D[l]['fontes'][1]))) for l in LG}) == 1, 'fontes diferentes'
    for l in LG:
        d = D[l]; c = corpo(d, l); assert '—' not in c and '**' not in c and '](' not in c, l
        its.append({'id': ID, 'cmsLocaleId': LOC[l], 'fieldData': {'name': d['titulo'], 'slug': SLUG, 'chapeu': f'{NOME[l]} · {ASS[l]}', 'resumo': d['linha'], 'titulo-seo': d['seo_t'], 'descricao-seo': d['seo_d'], 'corpo': c, 'revisado-por': REV[l].format('Alberto Andrich'), 'icone-do-worker': ICONE, 'foto-do-worker': img, 'foto-de-compartilhamento-worker': img, 'publicado-em': '2026-12-29T17:02:00.000Z', 'atualizado-em': '2026-12-29T17:02:00.000Z'}})
        open(f'/tmp/claude-0/-home-claude-was-mapa-dados/0885f588-6015-5086-ab5c-66d8d49f1641/scratchpad/kam-{l}.html', 'w').write(f'<!doctype html><html lang="{l}"><meta charset="utf8"><title>{E(d["titulo"])}</title><h1>{E(d["titulo"])}</h1>{c}')
    json.dump({'colecao': COL, 'itens': its}, open(R + '/ferramentas/cms/fila/destaque-kamchatka-1.json', 'w'), ensure_ascii=False, indent=1)
    item = {'slug': SLUG, 'ligado': False, 'noAr': False, 'data': HORA, 'cats': ['aventura', 'oceanos'], 'notas': ['d2b4c222e4'], 'foto': W + 'leves-h/' + lvck(F['capa']['f']), 'foco': '50% 55%', 'revisor': 'Alberto Andrich',
            't': {l: {'assunto': ASS[l], 'titulo': D[l]['titulo'], 'resumo': D[l]['linha'], 'alt': F['capa']['alt'][l], 'credito': f'{FOTO[l]}{F["capa"]["a"]}, {F["capa"]["lic"]}, {VIA[l]} Wikimedia Commons'} for l in LG}}
    json.dump(item, open(A + '/item.json', 'w'), ensure_ascii=False, indent=1)
    print('ok', [len(i['fieldData']['corpo']) for i in its], lvck(F['capa']['f']))
