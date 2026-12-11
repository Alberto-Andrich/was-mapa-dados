"""Limpeza do mapa (11/12/2026): repetidas, extintas, reclassificadas e Vatnajökull.
Uso: python3 aplicar_limpeza.py REPO SAIDA_BACKUP.json"""
import json, glob, sys, re
REPO, BK = sys.argv[1], sys.argv[2]
NB = ' '

REPETIDAS = [10834050, 141695489, 6373357, 27260558, 27958708, 28975117, 29000331, 29000353, 29000370, 29000382, 29000399]
SUCESSORA = {428102: 1381341, 1652010: 1381341, 885549: 1965237, 1273126: 111238811, 1278568: 887049, 1851106: 1350499,
             2010669: 3364074, 5598675: 19873933, 10834068: 1532405, 20055320: 1206082, 21929289: 1159404, 21930340: 1588963,
             21935265: 68472, 21983946: 1993949, 49510501: 5461492, 21927329: 1291186, 21935832: 110232271}
EXTINTAS = [1001900, 7975597, 7397077, 6065365, 5875344, 49475276]
VATNA_ANTIGAS = [1133116, 1505991]
RECLASS = {  # qid: (nome no mapa, código)
    87172: ('Te Urewera', 'G'),
    895855: ('Reserva da Biosfera Elbtalaue', 'G'),
    1968796: ('Paisagem Protegida do Abeto de Drenovë-Sinicë', 'G'),
    1968995: ('Parque Natural do Passo de Shtamë', 'G'),
    3084675: ('Reserva Natural da Rusizi', 'G'),
    21935816: ('Sleaford Mere Conservation Park', 'S'),
}
TEXTO_RECLASS = {
 87172: {
  'pt': {'r': 'Te Urewera é uma grande área de florestas e montanhas no leste da Ilha Norte da Nova Zelândia, terra natal do povo maori tūhoe. Foi parque nacional de 1954 a 2014.',
         'h': 'Em 2014, uma lei deu a Te Urewera personalidade jurídica própria: a área deixou de ser propriedade do Estado e de ser parque nacional e passou a ser cuidada por um conselho com representantes tūhoe e do governo. Continua protegida e aberta a visitantes. O lago Waikaremoana fica dentro da área.',
         'at': ['Lago Waikaremoana', 'Trilha do lago Waikaremoana', 'Florestas nativas das serras de Te Urewera']},
  'en': {'r': 'Te Urewera is a large area of forest and mountains in the east of New Zealand’s North Island, the homeland of the Tūhoe Māori. It was a national park from 1954 to 2014.',
         'h': 'In 2014 a law gave Te Urewera its own legal personality: it stopped being Crown land and a national park and is now cared for by a board with Tūhoe and government members. It remains protected and open to visitors. Lake Waikaremoana lies within it.',
         'at': ['Lake Waikaremoana', 'Lake Waikaremoana track', 'Native forests of the Te Urewera ranges']},
  'es': {'r': 'Te Urewera es una gran zona de bosques y montañas en el este de la Isla Norte de Nueva Zelanda, tierra natal del pueblo maorí tūhoe. Fue parque nacional de 1954 a 2014.',
         'h': 'En 2014, una ley dio a Te Urewera personalidad jurídica propia: dejó de ser propiedad del Estado y parque nacional y pasó a estar a cargo de un consejo con representantes tūhoe y del gobierno. Sigue protegida y abierta a los visitantes. El lago Waikaremoana está dentro de la zona.',
         'at': ['Lago Waikaremoana', 'Sendero del lago Waikaremoana', 'Bosques nativos de las sierras de Te Urewera']},
  'fr': {'r': 'Te Urewera est une vaste région de forêts et de montagnes dans l’est de l’île du Nord, en Nouvelle-Zélande, terre ancestrale des Maoris tūhoe. Elle a été parc national de 1954 à 2014.',
         'h': 'En 2014, une loi a donné à Te Urewera une personnalité juridique propre. Elle a cessé d’appartenir à l’État et d’être un parc national, et elle est désormais gérée par un conseil réunissant des représentants tūhoe et du gouvernement. Elle reste protégée et ouverte aux visiteurs. Le lac Waikaremoana se trouve en son sein.',
         'at': ['Lac Waikaremoana', 'Sentier du lac Waikaremoana', 'Forêts indigènes des chaînes de Te Urewera']}},
 895855: {
  'pt': 'A Reserva da Biosfera Elbtalaue protege as várzeas do rio Elba na Baixa Saxônia, na Alemanha. A área chegou a ser parque nacional em 1998, mas a Justiça anulou o parque em 1999, e desde 2002 ela é reserva da biosfera, parte da Paisagem Fluvial do Elba reconhecida pela UNESCO.',
  'en': 'The Elbtalaue Biosphere Reserve protects the Elbe river floodplains in Lower Saxony, Germany. It was briefly a national park in 1998, but a court annulled the park in 1999, and since 2002 it has been a biosphere reserve, part of the UNESCO Elbe River Landscape.',
  'es': 'La Reserva de la Biosfera Elbtalaue protege las llanuras del río Elba en Baja Sajonia, Alemania. Fue parque nacional en 1998, pero la justicia anuló el parque en 1999, y desde 2002 es reserva de la biosfera, parte del Paisaje Fluvial del Elba reconocido por la UNESCO.',
  'fr': 'La réserve de biosphère Elbtalaue protège les plaines alluviales de l’Elbe en Basse-Saxe, en Allemagne. Elle a été brièvement parc national en 1998, mais la justice a annulé le parc en 1999, et depuis 2002 elle est réserve de biosphère, dans le paysage fluvial de l’Elbe reconnu par l’UNESCO.'},
 3084675: {
  'pt': 'A Reserva Natural da Rusizi fica no oeste do Burundi, junto ao rio Rusizi e ao lago Tanganica, cerca de 15 km ao norte de Bujumbura. Tem cerca de 90 km². Foi criada como parque nacional e depois reclassificada como reserva natural.',
  'en': 'Rusizi Natural Reserve lies in western Burundi, along the Rusizi River and Lake Tanganyika, about 15 km north of Bujumbura. It covers about 90 km². It was created as a national park and later reclassified as a natural reserve.',
  'es': 'La Reserva Natural del Rusizi está en el oeste de Burundi, junto al río Rusizi y el lago Tanganica, a unos 15 km al norte de Buyumbura. Tiene unos 90 km². Se creó como parque nacional y después se reclasificó como reserva natural.',
  'fr': 'La réserve naturelle de la Rusizi se trouve dans l’ouest du Burundi, le long de la rivière Rusizi et du lac Tanganyika, à environ 15 km au nord de Bujumbura. Elle couvre environ 90 km². Créée comme parc national, elle a ensuite été reclassée en réserve naturelle.'},
 21935816: {
  'pt': 'O Sleaford Mere Conservation Park fica na península de Eyre, na Austrália Meridional, perto de Port Lincoln. Tem 6 km² e está protegido desde 1972. Foi parque nacional e depois passou à categoria de parque de conservação.',
  'en': 'Sleaford Mere Conservation Park lies on the Eyre Peninsula in South Australia, near Port Lincoln. It covers 6 km² and has been protected since 1972. It was a national park and was later reclassified as a conservation park.',
  'es': 'El Sleaford Mere Conservation Park está en la península de Eyre, en Australia Meridional, cerca de Port Lincoln. Tiene 6 km² y está protegido desde 1972. Fue parque nacional y después pasó a la categoría de parque de conservación.',
  'fr': 'Le Sleaford Mere Conservation Park se trouve sur la péninsule d’Eyre, en Australie-Méridionale, près de Port Lincoln. Il couvre 6 km² et est protégé depuis 1972. Ancien parc national, il a ensuite été reclassé en parc de conservation.'},
}
VATNA_Q = 1353292
VATNA_MAPA = [VATNA_Q, 'Parque Nacional Vatnajökull', -17.0, 64.5, 'N', 'IS', 'pt:Parque_Nacional_Vatnajökull', 14967]
VATNA_T = {
 'pt': {'r': 'O Parque Nacional Vatnajökull é o maior da Islândia e ocupa cerca de 14% do país. Abrange toda a geleira Vatnajökull, a maior da Europa fora do Ártico, e uma vasta área em volta. É Patrimônio Mundial desde 2019.',
        'h': 'Foi criado em 7 de junho de 2008, juntando os antigos parques nacionais de Skaftafell, no sudoeste, e Jökulsárgljúfur, no norte. Depois ganhou Lakagígar, Langisjór e a lagoa Jökulsárlón, entre outras áreas. Rios, gelo, vulcões e calor geotérmico moldam a paisagem. Sob o gelo, que chega a 950 m de espessura, se escondem vulcões ativos como o Bárðarbunga e o Grímsvötn. No sul fica o Hvannadalshnjúkur, o ponto mais alto da Islândia. No norte, enchentes glaciais abriram o cânion de Jökulsárgljúfur, onde cai a cachoeira Dettifoss.',
        'ff': 'As áreas úmidas a leste, perto do Snæfell, são habitat importante de renas e gansos-de-bico-curto.',
        'at': ['Skaftafell e as línguas de gelo do sul', 'Lagoa glacial Jökulsárlón', 'Cachoeira Dettifoss e o cânion de Jökulsárgljúfur', 'Ásbyrgi, penhasco em forma de ferradura']},
 'en': {'r': 'Vatnajökull National Park is Iceland’s largest, covering about 14% of the country. It takes in the whole Vatnajökull glacier, the largest in Europe outside the Arctic, and a vast area around it. It has been a World Heritage Site since 2019.',
        'h': 'It was created on 7 June 2008 by joining the former national parks of Skaftafell, in the south-west, and Jökulsárgljúfur, in the north. Lakagígar, Langisjór and the Jökulsárlón lagoon were among later additions. Rivers, ice, volcanoes and geothermal heat shape the landscape. Under ice up to 950 m thick lie active volcanoes such as Bárðarbunga and Grímsvötn. In the south stands Hvannadalshnjúkur, Iceland’s highest peak. In the north, glacial floods carved the Jökulsárgljúfur canyon, where the Dettifoss waterfall plunges.',
        'ff': 'The wetlands to the east, near Snæfell, are important habitat for reindeer and pink-footed geese.',
        'at': ['Skaftafell and the southern outlet glaciers', 'Jökulsárlón glacier lagoon', 'Dettifoss waterfall and Jökulsárgljúfur canyon', 'Ásbyrgi, a horseshoe-shaped cliff']},
 'es': {'r': 'El Parque Nacional Vatnajökull es el mayor de Islandia y ocupa cerca del 14% del país. Abarca todo el glaciar Vatnajökull, el mayor de Europa fuera del Ártico, y una vasta zona a su alrededor. Es Patrimonio Mundial desde 2019.',
        'h': 'Se creó el 7 de junio de 2008, uniendo los antiguos parques nacionales de Skaftafell, en el suroeste, y Jökulsárgljúfur, en el norte. Después se sumaron Lakagígar, Langisjór y la laguna Jökulsárlón, entre otras zonas. Ríos, hielo, volcanes y calor geotérmico modelan el paisaje. Bajo un hielo de hasta 950 m de espesor se esconden volcanes activos como el Bárðarbunga y el Grímsvötn. En el sur está el Hvannadalshnjúkur, el punto más alto de Islandia. En el norte, las crecidas glaciares abrieron el cañón de Jökulsárgljúfur, donde cae la cascada Dettifoss.',
        'ff': 'Los humedales del este, cerca del Snæfell, son un hábitat importante para renos y ánsares piquicortos.',
        'at': ['Skaftafell y las lenguas glaciares del sur', 'Laguna glaciar Jökulsárlón', 'Cascada Dettifoss y cañón de Jökulsárgljúfur', 'Ásbyrgi, acantilado en forma de herradura']},
 'fr': {'r': 'Le parc national du Vatnajökull est le plus grand d’Islande et couvre environ 14 % du pays. Il englobe tout le glacier Vatnajökull, le plus grand d’Europe hors Arctique, et un vaste territoire alentour. Il est inscrit au patrimoine mondial depuis 2019.',
        'h': 'Il a été créé le 7 juin 2008 en réunissant les anciens parcs nationaux de Skaftafell, au sud-ouest, et de Jökulsárgljúfur, au nord. Lakagígar, Langisjór et la lagune de Jökulsárlón y ont été ajoutés ensuite, entre autres. Rivières, glace, volcans et chaleur géothermique façonnent le paysage. Sous une glace épaisse de 950 m au plus se cachent des volcans actifs comme le Bárðarbunga et le Grímsvötn. Au sud se dresse le Hvannadalshnjúkur, point culminant de l’Islande. Au nord, des crues glaciaires ont creusé le canyon de Jökulsárgljúfur, où se jette la chute de Dettifoss.',
        'ff': 'Les zones humides de l’est, près du Snæfell, sont un habitat important pour les rennes et les oies à bec court.',
        'at': ['Skaftafell et les glaciers émissaires du sud', 'Lagune glaciaire de Jökulsárlón', 'Chute de Dettifoss et canyon de Jökulsárgljúfur', 'Ásbyrgi, falaise en fer à cheval']}}

def frfix(o):
    if isinstance(o, str): return re.sub(r'(\d) (\d{3})(?!\d)', '\\1' + NB + '\\2', o)
    if isinstance(o, list): return [frfix(x) for x in o]
    if isinstance(o, dict): return {k: frfix(v) for k, v in o.items()}
    return o
for t in [VATNA_T] + list(TEXTO_RECLASS.values()):
    t['fr'] = frfix(t['fr'])
    def _vals(o):
        if isinstance(o, str): yield o
        elif isinstance(o, list):
            for x in o: yield from _vals(x)
        elif isinstance(o, dict):
            for x in o.values(): yield from _vals(x)
    for x in _vals(t['fr']): assert not re.search(r'[;:!?«»]', x), x

# ---------- carregar ----------
mp = f'{REPO}/v1/mapa-areas-protegidas.json'
linhas = open(mp).read().split('\n')
FICH = {}
for f in glob.glob(f'{REPO}/v1/fichas/*.json'):
    if f.endswith('indice.json'): continue
    FICH[f.split('/')[-1][:-5]] = json.load(open(f))
ARQ = {int(k): a for a, d in FICH.items() for k in d if k.isdigit()}
IDX = json.load(open(f'{REPO}/v1/fichas/indice.json'))
bk = {'mapa': {}, 'fichas': {}, 'mudadas': {}}

def ficha(q): return FICH[ARQ[q]].get(str(q)) if q in ARQ else None

# ---------- fotos que passam para a sucessora ----------
transf = []
for old, new in SUCESSORA.items():
    fo, fn = ficha(old), ficha(new)
    if fo and fo.get('f') and fn is not None and not fn.get('f'):
        bk['mudadas'].setdefault(str(new), json.loads(json.dumps(fn)))
        fn['f'] = fo['f'][:5]; transf.append((old, new))
# Vatnajökull: fotos das duas antigas, sem repetir
fv = []
for q in VATNA_ANTIGAS:
    for x in (ficha(q) or {}).get('f', []):
        if x[0] not in [y[0] for y in fv]: fv.append(x)
fv = fv[:5]

# ---------- remover ----------
REMOVER = set(REPETIDAS) | set(SUCESSORA) | set(EXTINTAS) | set(VATNA_ANTIGAS)
novas = []
for l in linhas:
    m = re.match(r'\[(\d+),', l)
    if m and int(m.group(1)) in REMOVER:
        bk['mapa'][m.group(1)] = l; continue
    if m and int(m.group(1)) in RECLASS:
        a = json.loads(l.rstrip(','))
        bk['mapa'][m.group(1)] = l
        a[1], a[4] = RECLASS[a[0]]
        l = json.dumps(a, ensure_ascii=False, separators=(',', ':')) + (',' if l.endswith(',') else '')
    novas.append(l)
for q in REMOVER:
    if q in ARQ:
        a = ARQ[q]; bk['fichas'][str(q)] = {a: FICH[a].pop(str(q))}
        IDX[a] = [x for x in IDX[a] if str(x) != str(q)]
assert len(bk['mapa']) == len(REMOVER) + len(RECLASS), (len(bk['mapa']), len(REMOVER))

# ---------- reclassificadas: textos ----------
for q, t in TEXTO_RECLASS.items():
    v = ficha(q); bk['mudadas'].setdefault(str(q), json.loads(json.dumps(v)))
    v['t'] = t
    if q == 87172: v.pop('ta', None); v['fim'] = '2014'

# ---------- Vatnajökull ----------
assert 'IS' in FICH and str(VATNA_Q) not in FICH['IS']
FICH['IS'][str(VATNA_Q)] = {'pv': [], 'km': 14967, 'cr': '2008-06-07', 'iucn': 'II', 'wp': 'pt:Parque_Nacional_Vatnajökull', 'fn': 'w', 'f': fv, 't': VATNA_T}
if not FICH['IS'][str(VATNA_Q)]['pv']: del FICH['IS'][str(VATNA_Q)]['pv']
IDX['IS'].append(VATNA_Q if isinstance(IDX['IS'][0], int) else str(VATNA_Q))
# insere a linha do mapa antes do fim, perto das outras da Islândia
ult = max(i for i, l in enumerate(novas) if l.startswith('['))
nova = json.dumps(VATNA_MAPA, ensure_ascii=False, separators=(',', ':'))
if not novas[ult].endswith(','): novas[ult] += ','
novas.insert(ult + 1, nova)

# ---------- gravar ----------
s = '\n'.join(novas); json.loads(s); open(mp, 'w').write(s)
for a, d in FICH.items():
    open(f'{REPO}/v1/fichas/{a}.json', 'w').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
open(f'{REPO}/v1/fichas/indice.json', 'w').write(json.dumps(IDX, ensure_ascii=False, separators=(',', ':')))
json.dump(bk, open(BK, 'w'), ensure_ascii=False, indent=1)
print('removidas', len(REMOVER), '| reclassificadas', len(RECLASS), '| fotos transferidas', transf, '| fotos Vatnajökull', len(fv))
