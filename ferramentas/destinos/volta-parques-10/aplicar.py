"""Links de volta: dos guias já publicados para os dez parques novos (01/01/2027). No modelo de /home/claude/vizinhos/aplicar.py.
Uso: python3 -B aplicar.py <corpo-vivo-1.txt> [corpo-vivo-2.txt ...]   (respostas do list_collection_items, as 4 línguas de cada guia de ids-para-ler.json)
     python3 -B aplicar.py --repo PASTA ...   (ensaio, noutra cópia do repositório)
Lê o corpo vivo, confere tudo e só então escreve links-de-volta-N.json (até 12 guias, 48 textos cada) e LEIA.md ao lado deste arquivo. Se algo não bater, para sem escrever nada.
Link que o guia já tem é pulado. Não usa rede e não grava no CMS. A fila leva o corpo inteiro: se um guia mudar antes da gravação, ler o CMS de novo e rodar outra vez."""
import html, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); arg = sys.argv[1:]; REPO = '/home/claude/was-mapa-dados'
if arg[:1] == ['--repo']: REPO = arg[1]; arg = arg[2:]
NOVOS = REPO + '/ferramentas/destinos/parques-10-2027-01'; POR_FILA = 12; NOME = 'links-de-volta-parques-10-2027-01'
COL = '6b0837c81c01a8c7356ac72e'; L = ('pt', 'en', 'es', 'fr')
LOC = dict(zip(L, ('64deae2f4b5dc28b318084c2', '6b084c5316d65d07bf2c66dc', '6b084c5316d65d07bf2c66dd', '6b0db0cbbd280a2da6c9d11f')))
VER = dict(zip(L, ('Conheça o destino ›', 'Explore the destination ›', 'Conoce el destino ›', 'Découvrir la destination ›')))
VER2 = dict(zip(L, ('Conheça ›', 'Read more ›', 'Conoce más ›', 'Découvrir ›')))   # o dos guias com "Por perto e parecidos"
PERTO = ('O que há por perto', 'Por perto', "What's nearby", 'What’s nearby', 'Nearby attractions', 'Nearby', 'Qué hay cerca', 'Cerca', 'À proximité', 'Por perto e parecidos', 'Nearby and similar places', 'Cerca y parecidos', 'À proximité et lieux semblables')
JAU, IG, SHL, PB, SC, WS, PF, SD, LV, BB = NOVO = tuple(x + '-national-park' for x in ('jau', 'ilha-grande', 'saint-hilaire-lange', 'pau-brasil', 'serra-das-confusoes', 'white-sands', 'petrified-forest', 'great-sand-dunes', 'lassen-volcanic', 'big-bend'))

# cartão de cada guia novo: (nome, linha de cima, frase), cada um em 4 línguas
CARTAO = {
 IG: (('Ilha Grande (rio Paraná)', 'Ilha Grande (Paraná River)', 'Ilha Grande (río Paraná)', 'Ilha Grande (fleuve Paraná)'), ('Paraná e Mato Grosso do Sul', 'Paraná and Mato Grosso do Sul', 'Paraná y Mato Grosso do Sul', 'Paraná et Mato Grosso do Sul'),
      ('Um arquipélago de água doce no rio Paraná, que se vê de barco.', 'A freshwater archipelago in the Paraná River, seen by boat.', 'Un archipiélago de agua dulce en el río Paraná, que se ve en barco.', 'Un archipel d’eau douce sur le Paraná, qui se découvre en bateau.')),
 SHL: (('Saint-Hilaire/Lange',) * 4, ('Paraná',) * 4, ('A serra de Mata Atlântica atrás das praias de Matinhos e Guaratuba.', 'The Atlantic Forest mountains behind the beaches of Matinhos and Guaratuba.', 'La sierra de Mata Atlántica detrás de las playas de Matinhos y Guaratuba.', 'La montagne de forêt atlantique derrière les plages de Matinhos et Guaratuba.')),
 PB: (('Pau Brasil',) * 4, ('Porto Seguro, Bahia', 'Porto Seguro, Bahia', 'Porto Seguro, Bahía', 'Porto Seguro, Bahia'), ('A mata da árvore que deu nome ao país, com trilhas curtas e uma cachoeira.', 'The forest of the tree that named the country, with short trails and a waterfall.', 'El bosque del árbol que dio nombre al país, con senderos cortos y una cascada.', 'La forêt de l’arbre qui a donné son nom au pays, avec des sentiers courts et une cascade.')),
 SC: (('Serra das Confusões',) * 4, ('Sul do Piauí', 'Southern Piauí', 'Sur de Piauí', 'Sud du Piauí'), ('Mirantes, cânions e uma fenda que se atravessa de lanterna.', 'Viewpoints, canyons and a cleft you cross by torchlight.', 'Miradores, cañones y una grieta que se cruza con linterna.', 'Des belvédères, des canyons et une faille qu’on traverse à la lampe.')),
 WS: (('White Sands',) * 4, ('Novo México', 'New Mexico', 'Nuevo México', 'Nouveau-Mexique'), ('O maior campo de dunas de gesso do mundo.', 'The largest gypsum dune field in the world.', 'El mayor campo de dunas de yeso del mundo.', 'Le plus grand champ de dunes de gypse du monde.')),
 PF: (('Petrified Forest',) * 4, ('Arizona',) * 4, ('Troncos que viraram quartzo, no Deserto Pintado.', 'Logs turned to quartz, in the Painted Desert.', 'Troncos convertidos en cuarzo, en el Desierto Pintado.', 'Des troncs changés en quartz, dans le Désert peint.')),
 LV: (('Lassen Volcanic',) * 4, ('Norte da Califórnia', 'Northern California', 'Norte de California', 'Nord de la Californie'), ('Um vulcão que explodiu em 1915, com lama fervente, lagos e pouca gente.', 'A volcano that blew up in 1915, with boiling mud, lakes and few people.', 'Un volcán que explotó en 1915, con barro hirviendo, lagos y poca gente.', 'Un volcan qui a explosé en 1915, avec de la boue bouillante, des lacs et peu de monde.')),
 BB: (('Big Bend',) * 4, ('Texas',) * 4, ('Cânions do Rio Grande e montanhas no meio do deserto.', 'Rio Grande canyons, and mountains in the middle of the desert.', 'Cañones del Río Grande y montañas en medio del desierto.', 'Les canyons du Rio Grande et des montagnes en plein désert.')),
}
# guia publicado que já tem "Por perto": os cartões novos entram no fim. Com foto se os cartões de lá têm foto; só texto se não têm
CARTOES = {
 'iguazu-national-park': [IG], 'serra-da-bodoquena-national-park': [IG], 'superagui-national-park': [SHL], 'campos-gerais-national-park': [SHL, IG], 'monte-pascoal-national-park': [PB], 'chapada-diamantina-national-park': [PB], 'serra-da-bocaina-national-park': [PB],
 'sete-cidades-national-park': [SC], 'catimbau-national-park': [SC], 'chapada-das-mesas-national-park': [SC],
 'carlsbad-caverns': [WS, BB], 'chiricahua-national-park': [WS, PF, BB], 'saguaro-national-park': [WS, PF, BB], 'joshua-tree-national-park': [BB], 'grand-canyon-national-park': [PF, BB],
 'crater-lake-national-park': [LV], 'mount-rainier-national-park': [LV], 'redwood-national-and-state-parks': [LV], 'yosemite-national-park': [LV], 'yellowstone-national-park': [LV], 'kilauea': [LV],
}
# cartão que já existe, sem link, e vira link: guia: (guia novo, nome no cartão)
VIRA = {'serra-da-capivara-national-park': (SC, 'Serra das Confusões'), 'lencois-maranhenses-national-park': (WS, 'White Sands')}
# nome que já está no texto: (guia novo, seção, texto em volta com [[...]] no que vira link)
NOMES = {'anavilhanas': [
  (JAU, 'inicio', ('Com o [[Parque Nacional do Jaú]] e Airão Velho', 'With [[Jaú National Park]] and Airão Velho', 'Con el [[Parque Nacional de Jaú]] y Airão Velho', 'Avec le [[parc national de Jaú]] et Airão Velho')),
  (JAU, 'o-que-fazer', ('O [[Parque Nacional do Jaú]] é grátis', '[[Jaú National Park]] is free but', 'El [[Parque Nacional de Jaú]] es gratis', 'Le [[parc national de Jaú]] est gratuit'))]}
# parágrafo novo no fim de "Como chegar", nos guias sem "Por perto": [[guia|nome]]
FRASES = {
 'manaus-meeting-of-waters': (
  f'Para ir mais fundo no rio Negro, há o [[{JAU}|Parque Nacional do Jaú]], acima de Novo Airão. A entrada é de graça, mas precisa de autorização, pedida antes.',
  f'To go deeper into the Rio Negro, there is [[{JAU}|Jaú National Park]], above Novo Airão. Entry is free but needs a permit, requested in advance.',
  f'Para adentrarte más en el río Negro está el [[{JAU}|Parque Nacional del Jaú]], más arriba de Novo Airão. La entrada es gratis, pero necesita permiso, pedido antes.',
  f'Pour aller plus loin sur le rio Negro, il y a le [[{JAU}|parc national de Jaú]], en amont de Novo Airão. L’entrée est gratuite, mais il faut une autorisation, demandée à l’avance.'),
 'pico-da-neblina-national-park': (
  f'Outro parque do mesmo rio Negro, bem mais abaixo, é o [[{JAU}|Parque Nacional do Jaú]], aonde se vai de barco a partir de Novo Airão.',
  f'Another park on the same Rio Negro, much further downriver, is [[{JAU}|Jaú National Park]], reached by boat from Novo Airão.',
  f'Otro parque del mismo río Negro, mucho más abajo, es el [[{JAU}|Parque Nacional del Jaú]], adonde se va en barco desde Novo Airão.',
  f'Un autre parc du même rio Negro, bien plus en aval, est le [[{JAU}|parc national de Jaú]], où l’on va en bateau depuis Novo Airão.'),
 'jesuit-missions-of-the-guarani': (
  f'A história também passa rio acima: muitos Guarani desceram o Paraná fugindo dos ataques às missões do Guairá. Perto de Guaíra fica hoje o [[{IG}|Parque Nacional de Ilha Grande]], que se vê de barco.',
  f'The story also runs upriver: many Guarani came down the Paraná to escape the raids on the missions of Guairá. Near Guaíra today lies [[{IG}|Ilha Grande National Park]], seen by boat.',
  f'La historia también pasa río arriba: muchos guaraníes bajaron por el Paraná huyendo de los ataques a las misiones del Guairá. Cerca de Guaíra está hoy el [[{IG}|Parque Nacional de Ilha Grande]], que se ve en barco.',
  f'L’histoire passe aussi en amont\u00a0: beaucoup de Guarani ont descendu le Paraná pour fuir les attaques contre les missions du Guairá. Près de Guaíra se trouve aujourd’hui le [[{IG}|parc national d’Ilha Grande]], qui se découvre en bateau.'),
 'ilha-grande': (
  f'Não confunda com o [[{IG}|Parque Nacional de Ilha Grande]]: esse é um arquipélago de água doce no rio Paraná, entre o Paraná e o Mato Grosso do Sul.',
  f'Do not mix it up with [[{IG}|Ilha Grande National Park]]: that one is a freshwater archipelago in the Paraná River, between Paraná and Mato Grosso do Sul.',
  f'No la confundas con el [[{IG}|Parque Nacional de Ilha Grande]]: ese es un archipiélago de agua dulce en el río Paraná, entre Paraná y Mato Grosso do Sul.',
  f'Ne la confondez pas avec le [[{IG}|parc national d’Ilha Grande]]\u00a0: celui-là est un archipel d’eau douce sur le Paraná, entre le Paraná et le Mato Grosso do Sul.'),
 'petar-caves': (
  f'Para continuar na Mata Atlântica, já no litoral do Paraná, há o [[{SHL}|Parque Nacional de Saint-Hilaire/Lange]], com trilhas na Serra da Prata.',
  f'To stay in the Atlantic Forest, now on the coast of Paraná, there is [[{SHL}|Saint-Hilaire/Lange National Park]], with trails in the Serra da Prata.',
  f'Para seguir en la Mata Atlántica, ya en la costa de Paraná, está el [[{SHL}|Parque Nacional de Saint-Hilaire/Lange]], con senderos en la Serra da Prata.',
  f'Pour rester dans la forêt atlantique, cette fois sur la côte du Paraná, il y a le [[{SHL}|parc national de Saint-Hilaire/Lange]], avec des sentiers dans la Serra da Prata.'),
 'abrolhos-marine-national-park': (
  f'Se a viagem passar por Porto Seguro, o [[{PB}|Parque Nacional do Pau Brasil]] tem trilhas curtas na mata, a uns 45 minutos do centro da cidade.',
  f'If your trip goes through Porto Seguro, [[{PB}|Pau Brasil National Park]] has short forest trails about 45 minutes from the town centre.',
  f'Si el viaje pasa por Porto Seguro, el [[{PB}|Parque Nacional de Pau Brasil]] tiene senderos cortos en el bosque, a unos 45 minutos del centro de la ciudad.',
  f'Si votre voyage passe par Porto Seguro, le [[{PB}|parc national de Pau Brasil]] a des sentiers courts en forêt, à environ 45 minutes du centre-ville.'),
 'route-66': (
  f'No Arizona, a velha estrada passava por dentro do que hoje é o [[{PF}|Parque Nacional Petrified Forest]], o único parque nacional que guarda um trecho dela. Já as dunas brancas de [[{WS}|White Sands]] ficam no sul do Novo México, longe da rota: pedem um desvio.',
  f'In Arizona, the old road ran through what is now [[{PF}|Petrified Forest National Park]], the only national park that keeps a stretch of it. The white dunes of [[{WS}|White Sands]] are in southern New Mexico, far from the route, and call for a detour.',
  f'En Arizona, la vieja carretera pasaba por dentro de lo que hoy es el [[{PF}|Parque Nacional Petrified Forest]], el único parque nacional que guarda un tramo de ella. Las dunas blancas de [[{WS}|White Sands]] están en el sur de Nuevo México, lejos de la ruta: piden un desvío.',
  f'En Arizona, la vieille route traversait l’actuel [[{PF}|parc national de Petrified Forest]], le seul parc national qui en garde un tronçon. Les dunes blanches de [[{WS}|White Sands]], elles, sont dans le sud du Nouveau-Mexique, loin de la route\u00a0: elles demandent un détour.'),
 'antelope-canyon-horseshoe-bend': (
  f'Para seguir pelo Arizona, mais ao sul, o [[{PF}|Parque Nacional Petrified Forest]] tem troncos que viraram quartzo e as cores do Deserto Pintado.',
  f'To carry on through Arizona, further south, [[{PF}|Petrified Forest National Park]] has logs turned to quartz and the colours of the Painted Desert.',
  f'Para seguir por Arizona, más al sur, el [[{PF}|Parque Nacional Petrified Forest]] tiene troncos convertidos en cuarzo y los colores del Desierto Pintado.',
  f'Pour continuer en Arizona, plus au sud, le [[{PF}|parc national de Petrified Forest]] a des troncs changés en quartz et les couleurs du Désert peint.'),
 'monument-valley': (
  f'Para seguir viagem ao sul, pelo Arizona, o [[{PF}|Parque Nacional Petrified Forest]] guarda troncos que viraram quartzo. Muito mais longe, no Texas, o [[{BB}|Parque Nacional Big Bend]] junta deserto, montanha e os cânions do Rio Grande.',
  f'To carry on south through Arizona, [[{PF}|Petrified Forest National Park]] keeps logs turned to quartz. Much further away, in Texas, [[{BB}|Big Bend National Park]] brings together desert, mountains and the canyons of the Rio Grande.',
  f'Para seguir viaje al sur, por Arizona, el [[{PF}|Parque Nacional Petrified Forest]] guarda troncos convertidos en cuarzo. Mucho más lejos, en Texas, el [[{BB}|Parque Nacional Big Bend]] reúne desierto, montaña y los cañones del Río Grande.',
  f'Pour continuer vers le sud, en Arizona, le [[{PF}|parc national de Petrified Forest]] garde des troncs changés en quartz. Bien plus loin, au Texas, le [[{BB}|parc national de Big Bend]] réunit désert, montagne et canyons du Rio Grande.'),
 'mesa-verde-national-park': (
  f'Para seguir viagem, há mais dois parques: o [[{SD}|Great Sand Dunes]], também no Colorado, com as dunas mais altas da América do Norte, e o [[{PF}|Petrified Forest]], no Arizona, com troncos que viraram quartzo.',
  f'To carry on travelling, there are two more parks: [[{SD}|Great Sand Dunes]], also in Colorado, with the tallest dunes in North America, and [[{PF}|Petrified Forest]], in Arizona, with logs turned to quartz.',
  f'Para seguir el viaje hay otros dos parques: [[{SD}|Great Sand Dunes]], también en Colorado, con las dunas más altas de América del Norte, y [[{PF}|Petrified Forest]], en Arizona, con troncos convertidos en cuarzo.',
  f'Pour continuer le voyage, il y a deux autres parcs\u00a0: [[{SD}|Great Sand Dunes]], lui aussi dans le Colorado, avec les plus hautes dunes d’Amérique du Nord, et [[{PF}|Petrified Forest]], en Arizona, avec des troncs changés en quartz.'),
 'rocky-mountain-national-park': (
  f'No sul do mesmo estado, o [[{SD}|Parque Nacional Great Sand Dunes]] tem as dunas mais altas da América do Norte, ao pé de montanhas de mais de 4 mil metros.',
  f'In the south of the same state, [[{SD}|Great Sand Dunes National Park]] has the tallest dunes in North America, at the foot of mountains more than 4,000 metres high.',
  f'En el sur del mismo estado, el [[{SD}|Parque Nacional Great Sand Dunes]] tiene las dunas más altas de América del Norte, al pie de montañas de más de 4000 metros.',
  f'Dans le sud du même État, le [[{SD}|parc national de Great Sand Dunes]] a les plus hautes dunes d’Amérique du Nord, au pied de montagnes de plus de 4\u00a0000 mètres.'),
 'death-valley': (
  f'Se você gostou das dunas daqui, há outras, bem diferentes: as de [[{SD}|Great Sand Dunes]], no Colorado, são as mais altas da América do Norte, e as de [[{WS}|White Sands]], no Novo México, são brancas, de gesso.',
  f'If you liked the dunes here, there are others, quite different: those of [[{SD}|Great Sand Dunes]], in Colorado, are the tallest in North America, and those of [[{WS}|White Sands]], in New Mexico, are white, made of gypsum.',
  f'Si te gustaron las dunas de aquí, hay otras muy distintas: las de [[{SD}|Great Sand Dunes]], en Colorado, son las más altas de América del Norte, y las de [[{WS}|White Sands]], en Nuevo México, son blancas, de yeso.',
  f'Si les dunes d’ici vous ont plu, il y en a d’autres, bien différentes\u00a0: celles de [[{SD}|Great Sand Dunes]], dans le Colorado, sont les plus hautes d’Amérique du Nord, et celles de [[{WS}|White Sands]], au Nouveau-Mexique, sont blanches, en gypse.'),
}
GUIAS = list(dict.fromkeys([*CARTOES, *VIRA, *NOMES, *FRASES]))

def para(cond, *m):
    if not cond: raise SystemExit('PAROU, nada foi escrito: ' + ' | '.join(map(str, m)))
def url(slug, l): return ('' if l == 'pt' else '/' + l) + '/destinations/' + slug
def secao(c, nome, *onde):
    a = f'<section id="{nome}"'; para(c.count(a) == 1, *onde, f'{c.count(a)} vezes', a); i = c.index(a); return i, c.index('</section>', i)
def fecha(c, i):
    """posição do </div> que fecha o <div que começa em i"""
    n = 0
    for m in re.finditer(r'<div\b|</div>', c[i:]):
        n += 1 if m[0] != '</div>' else -1
        if n == 0: return i + m.start()
    para(False, 'div sem fim', i)
def liga(slug, nome, l): return f'<a href="{url(slug, l)}" class="dw-link">{nome}</a>'
def tem(c, z, l): return re.search(r'href=["\']' + re.escape(url(z, l)) + r'["\']', re.sub(r'<script.*?</script>', '', c, flags=re.S))

def foto(slug, l, _c={}):
    """endereço (800), texto alternativo e enquadramento da capa do guia novo, no JSON já gerado; confere o arquivo no repositório"""
    if slug not in _c:
        d = json.load(open(f'{NOVOS}/{slug}.json')); _c[slug] = {}
        for it in d['itens']:
            m = re.search(r'<img src="([^"]+)-1600\.webp"[^>]*? alt="([^"]+)" class="ds-hero-img" style="object-position:([^"]+)"', it['fieldData']['corpo']); para(m, slug, 'capa não achada')
            arq = m[1].split('workers.dev/')[1] + '-800.webp'; para('/leves-h/' in arq and os.path.exists(f'{REPO}/{arq}'), slug, 'foto não existe', arq)
            _c[slug][it['cmsLocaleId']] = (m[1] + '-800.webp', html.unescape(m[2]), m[3])
    return _c[slug][LOC[l]]

def cartao(slug, l, q, com_foto, ver):
    nome, meta, frase = (x[L.index(l)] for x in CARTAO[slug]); img = ''
    if com_foto:
        src, alt, pos = foto(slug, l); alt = alt.replace("'", '’').replace('"', '”'); para(not any(x in alt for x in '<>&'), slug, l, 'caractere que quebra o HTML')
        img = f'<img src={q}{src}{q} loading={q}lazy{q} alt={q}{alt}{q} class={q}ds-card-img{q} style={q}object-position:{pos}{q}>'
    return (f'<a href={q}{url(slug, l)}{q} class={q}ds-card ds-card-link{q}>{img}<div class={q}ds-card-body{q}><div class={q}ds-meta{q}>{meta}</div>'
            f'<h3 class={q}dw-card-h{q}>{nome}</h3><p class={q}dw-card-p{q}>{frase}</p><div class={q}ds-more{q}>{ver}</div></div></a>')

def troca(s, l, c, nota, pulou):
    k = L.index(l)
    def falta(z):
        if tem(c0, z, l): pulou.append((s, l, z)); return False
        return True
    c0 = c
    novos = [z for z in CARTOES.get(s, []) if falta(z)]
    if novos:
        hs = [m for m in re.finditer(r'<h2[^>]*>([^<]*)</h2>', c) if html.unescape(m[1]).strip() in PERTO]; para(len(hs) == 1, s, l, 'seção "Por perto"', len(hs))
        m = re.compile(r'<div class=(["\'])dw-cards\1>').search(c, hs[0].end()); h = c.find('<h2', hs[0].end()); para(m and (h < 0 or m.start() < h), s, l, 'sem cartões')
        f = fecha(c, m.start()); grade = c[m.start():f]; n = len(re.findall(r'class=["\']ds-card(?: ds-card-link)?["\']', grade)); para((h < 0 or f < h) and n, s, l, 'cartões', n)
        com_foto = 2 * len(re.findall(r'class=["\']ds-card-img["\']', grade)) >= n; ver = VER[l] if html.unescape(hs[0][1]).strip() in PERTO[:9] else VER2[l]
        c = c[:f] + ''.join(cartao(z, l, m[1], com_foto, ver) for z in novos) + c[f:]
        for z in novos: nota.append((z, f'cartão {"com foto" if com_foto else "só de texto"} em "{hs[0][1]}", que fica com {n + len(novos)}', '{} ({}). {}'.format(*(CARTAO[z][j][k] for j in (0, 1, 2)))))
    if s in VIRA and falta(VIRA[s][0]):
        z, nome = VIRA[s]
        ms = [x for x in re.finditer(r'<div class=(["\'])ds-card\1>((?:<img\b[^>]*>)?)<div class=\1ds-card-body\1>((?:<div class=\1ds-meta\1>[^<]*</div>)?<h3 class=\1dw-card-h\1>([^<]*)</h3><p class=\1dw-card-p\1>[^<]*</p>)</div></div>', c) if html.unescape(x[4]).strip() == nome]
        para(len(ms) == 1, s, l, 'cartão', nome, len(ms)); m = ms[0]; q = m[1]
        c = c[:m.start()] + f'<a href={q}{url(z, l)}{q} class={q}ds-card ds-card-link{q}>{m[2]}<div class={q}ds-card-body{q}>{m[3]}<div class={q}ds-more{q}>{VER[l]}</div></div></a>' + c[m.end():]
        nota.append((z, 'o cartão que já existia virou link', f'{nome}: {VER[l]}'))
    for z, sec, t in NOMES.get(s, []) if s in NOMES and falta(NOMES[s][0][0]) else []:
        a, n, d = re.fullmatch(r'(.*?)\[\[(.+?)\]\](.*)', t[k]).groups(); i, f = secao(c, sec, s, l); trecho = c[i:f]; para(trecho.count(a + n + d) == 1, s, l, sec, trecho.count(a + n + d), 'vezes', a + n + d)
        c = c[:i] + trecho.replace(a + n + d, a + liga(z, n, l) + d) + c[f:]; nota.append((z, f'link no texto que já existia, seção {sec}', f'{a}[{n}]{d}'))
    if s in FRASES:
        t = FRASES[s][k]; zs = re.findall(r'\[\[([^|]+)\|', t)
        if all([falta(z) for z in zs]):
            i, f = secao(c, 'como-chegar', s, l); para(c[i:f].endswith('</div></div>'), s, l, 'fim da seção'); p = f - len('</div>')
            c = c[:p] + '<p class="dw-p">' + re.sub(r'\[\[([^|]+)\|([^\]]+)\]\]', lambda m: liga(m[1], m[2], l), t) + '</p>' + c[p:]
            nota.append((', '.join(zs), 'parágrafo novo, seção como-chegar', re.sub(r'\[\[[^|]+\|([^\]]+)\]\]', r'[\1]', t)))
    return c

def main():
    para(arg, 'faltam os arquivos com o corpo vivo'); itens = []
    for p in arg:
        t = open(p, encoding='utf-8').read(); d = json.JSONDecoder().raw_decode(t[t.index('{'):])[0]; d = d.get('result', d); itens += d['items']
    lc = {v: k for k, v in LOC.items()}; vivo = {(x['fieldData']['slug'], lc[x['cmsLocaleId']]): x for x in itens}; quer = {(s, l) for s in GUIAS for l in L}
    para(len(itens) == len(vivo), 'item repetido nas respostas'); para(quer <= set(vivo), 'faltam textos', sorted(quer - set(vivo))[:8])
    sid = json.load(open(REPO + '/ferramentas/guias/ids.json')); fila, notas, pulou = [], {}, []
    for s in GUIAS:
        for l in L:
            x = vivo[s, l]; a = x['fieldData']['corpo']; para(not x.get('isDraft') and not x.get('isArchived'), s, l, 'rascunho'); para(sid.get(x['id']) == s, s, l, 'id diferente do repositório', x['id'])
            c = troca(s, l, a, notas.setdefault((s, l), []), pulou)
            if c == a: continue
            para(len(c) <= 60000, s, l, 'corpo grande demais', len(c))
            for tag in ('div', 'a', 'p', 'section', 'h3'): para(len(re.findall(rf'<{tag}\b', c)) - len(re.findall(rf'<{tag}\b', a)) == c.count(f'</{tag}>') - a.count(f'</{tag}>'), s, l, 'HTML aberto', tag)
            js = lambda y: re.findall(r'<script.*?</script>', y, re.S); para(js(c) == js(a), s, l, 'dados estruturados mudaram')
            fila.append({'id': x['id'], 'cmsLocaleId': LOC[l], 'fieldData': {'corpo': c}})
        n = {len(notas[s, l]) for l in L}; para(len(n) == 1, s, 'línguas com números diferentes de links', n)
    for z in NOVO: para(any(z in t[0] for v in notas.values() for t in v) or any(z == p[2] for p in pulou), z, 'ficou sem link de volta')
    gs = [fila[i:i + 4 * POR_FILA] for i in range(0, len(fila), 4 * POR_FILA)]
    for n, g in enumerate(gs, 1):
        with open(f'{AQUI}/{NOME}-{n}.json', 'w', encoding='utf-8') as h: json.dump({'colecao': COL, 'itens': g}, h, ensure_ascii=False, indent=0)
    with open(AQUI + '/LEIA.md', 'w', encoding='utf-8') as g:
        g.write(f'# Links de volta: dos guias publicados para os dez parques novos\n\n{len(GUIAS)} guias, {len(fila)} textos, {len(gs)} filas `{NOME}-N.json` (só o campo `corpo`). Gravar e publicar só depois que os dez estiverem no ar. Entre colchetes, o que é link.\n')
        if pulou: g.write('\nPulados, porque o guia já tem o link: ' + '; '.join(f'{s} ({l}) para {z}' for s, l, z in pulou) + '\n')
        for s in GUIAS:
            g.write(f'\n## {s}\n')
            for l in L:
                g.write(f'\n**{l}**\n'); [g.write(f'- {t}\n  - {onde}, para `{z}`\n') for z, onde, t in notas[s, l]]
    print('ok', len(GUIAS), 'guias,', len(fila), 'textos,', len(gs), 'filas, pulados', len(pulou))
if __name__ == '__main__': main()
