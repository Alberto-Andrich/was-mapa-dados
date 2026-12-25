"""Segunda leitura de wildlife-comebacks-2026 e preço da licença no guia de Bwindi (25/12/2026).
Aplica as correções sobre trocas.json (primeiro autor, intocado), monta as filas do gravar.py e prova tudo por script.
Uso: python3 ferramentas/radar-comebacks-2026-12-25/montar-fila.py   (não acessa a rede, não grava no CMS, não toca em v1/)
Gera: trocas-final.json, radar-dados-novo.json, radar-fr-novo.json e 3 filas em ferramentas/cms/fila/"""
import copy, gzip, json, os, re
from html.parser import HTMLParser
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P, F = R + '/ferramentas/radar-comebacks-2026-12-25/', R + '/ferramentas/cms/fila/'
COL, ID, SLUG = '6b0980a99af63138cccd2430', '6b09997209fedcf35e42de87', 'wildlife-comebacks-2026'
COLB, IDB = '6b0837c81c01a8c7356ac72e', '6b0855176a23d1a0bcf7e118'
LG = ['pt', 'en', 'es', 'fr']
LOC = dict(zip(LG, ['64deae2f4b5dc28b318084c2', '6b084c5316d65d07bf2c66dc', '6b084c5316d65d07bf2c66dd', '6b0db0cbbd280a2da6c9d11f']))
def nb(s): return re.sub(r'(?<=\d) (?=\d{3}\b)', '\u00a0', re.sub(r'(?<=\S) (?=[:;?!%»])', '\u00a0', s.replace('« ', '«\u00a0')))
def li(s): return '<li class="ds-li">' + s + '</li>'
def fonte(u, r): return f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{r}</a></p>'
base = json.load(open(P + 'trocas.json', encoding='utf-8'))
G = {l: [copy.deepcopy(x) for x in base if x['lingua'] == l and x['campo'] == 'corpo'] for l in LG}
assert all(len(G[l]) == 13 for l in LG)
def ajusta(i, pares):
    for l, (a, d) in zip(LG, pares):
        x = G[l][i]
        if l == 'fr': a, d = (a if a in x['depois'] else nb(a)), nb(d)
        assert x['depois'].count(a) == 1, (i, l, a, x['depois'].count(a)); x['depois'] = x['depois'].replace(a, d)
def nova(pares):
    for l, (a, d) in zip(LG, pares):
        G[l].append({**{k: G[l][0][k] for k in ('slug', 'id', 'lingua', 'cmsLocaleId', 'campo')}, 'antes': a, 'depois': nb(d) if l == 'fr' else d})

# baleia-sei: a cota é só desta espécie
ajusta(6, [('de 56 baleias.', 'de 56 baleias-sei.'), ('is 56 whales.', 'is 56 sei whales.'), ('de 56 ballenas.', 'de 56 ballenas sei.'), ('de 56 baleines.', 'de 56 rorquals boréaux.')])
# órix saudita: 11 áreas de reintrodução, número do Centro Nacional de Vida Selvagem (Ajel)
ajusta(6, [('fala em mais de 3 mil animais só no país.', 'fala em mais de 3 mil animais, em 11 áreas, só na Arábia Saudita.'),
           ('speaks of more than 3,000 animals in that country alone.', 'speaks of more than 3,000 animals, across 11 sites, in Saudi Arabia alone.'),
           ('habla de más de 3.000 animales solo en ese país.', 'habla de más de 3.000 animales, en 11 áreas, solo en Arabia Saudita.'),
           ('parle de plus de 3 000 animaux rien que dans ce pays.', 'parle de plus de 3 000 animaux, répartis sur 11 sites, rien qu’en Arabie saoudite.')])
# 73%: 7% estáveis + 43% crescendo
ajusta(10, [('animais: metade das', 'animais: cerca de metade das'), ('animals: half of the', 'animals: about half of the'),
            ('animales: la mitad de las poblaciones seguidas está estable o crece', 'animales: cerca de la mitad de las poblaciones seguidas está estable o crece'),
            ('en moins : la moitié des populations suivies est stable ou augmente', 'en moins : environ la moitié des populations suivies sont stables ou en hausse')])
# Malvinas: há saídas, mas raras
ajusta(8, [('mas em 2024 o plano local de conservação ainda tratava o turismo de observação como algo a desenvolver.', 'mas, segundo o plano local de conservação de 2024, os passeios de barco para vê-la ainda eram raros.'),
           ('but in 2024 the local conservation plan still described whale watching there as something to be developed.', 'but according to the 2024 local conservation plan, boat trips to see it were still rare.'),
           ('pero en 2024 el plan local de conservación todavía trataba el turismo de observación como algo por desarrollar.', 'pero, según el plan local de conservación de 2024, las salidas en barco para verla todavía eran raras.'),
           ('mais en 2024 le plan local de conservation présentait encore le tourisme d’observation comme une activité à développer.', 'mais, selon le plan local de conservation de 2024, les sorties en bateau pour le voir restaient rares.')])
# Oriente Médio: nível do aviso, com data
ajusta(8, [('A região vive tensão militar: consulte', 'A região vive tensão militar: em 25 de dezembro de 2026, os Estados Unidos pediam para reconsiderar viagens à Jordânia e aos Emirados (nível 3 de 4). Consulte'),
           ('The region is under military tension: check', 'The region is under military tension: on 25 December 2026, the United States was advising people to reconsider travel to Jordan and the UAE (level 3 of 4). Check'),
           ('La región vive tensión militar: consulta', 'La región vive tensión militar: el 25 de diciembre de 2026, Estados Unidos pedía reconsiderar los viajes a Jordania y a Emiratos (nivel 3 de 4). Consulta'),
           ('La région connaît des tensions militaires : consultez', 'La région connaît des tensions militaires : au 25 décembre 2026, les États-Unis demandaient de reconsidérer tout voyage en Jordanie et aux Émirats (niveau 3 sur 4). Consultez')])
# Gorilas: a página convidava para Uganda e Ruanda sem dizer o aviso de viagem
A = [('fica uma hora com os animais.</li>', 'fica uma hora com os animais. Atenção: em 25 de dezembro de 2026, os Estados Unidos pediam para não viajar a Uganda (nível 4 de 4) e para reconsiderar a ida a Ruanda (nível 3). O Canadá pedia para evitar viagens não essenciais a Uganda. Entre os motivos estão o ebola na região e a criminalidade e, em Uganda, também o terrorismo. O surto em Uganda acabou em agosto, mas continua na República Democrática do Congo. Quem passa por Uganda pode ter restrição ou quarentena ao entrar em outros países. Leia o aviso oficial do seu país antes de reservar e não aceite passeio que entre no Congo.</li>'),
     ('spends one hour with the animals.</li>', 'spends one hour with the animals. Warning: on 25 December 2026, the United States was advising people not to travel to Uganda (level 4 of 4) and to reconsider travel to Rwanda (level 3). Canada was advising against non-essential travel to Uganda. The reasons include Ebola in the region and crime and, in Uganda, terrorism as well. The outbreak in Uganda ended in August but continues in the Democratic Republic of the Congo. People who have been in Uganda may face restrictions or quarantine when entering other countries. Read your country’s official travel advice before you book, and do not accept a tour that crosses into the Congo.</li>'),
     ('pasa una hora con los animales.</li>', 'pasa una hora con los animales. Atención: el 25 de diciembre de 2026, Estados Unidos pedía no viajar a Uganda (nivel 4 de 4) y reconsiderar los viajes a Ruanda (nivel 3). Canadá pedía evitar los viajes no esenciales a Uganda. Entre los motivos están el ébola en la región y la delincuencia y, en Uganda, también el terrorismo. El brote en Uganda terminó en agosto, pero continúa en la República Democrática del Congo. Quien pasa por Uganda puede tener restricciones o cuarentena al entrar en otros países. Lee el aviso oficial de tu país antes de reservar y no aceptes una excursión que entre en el Congo.</li>'),
     ('passe une heure avec les animaux.</li>', 'passe une heure avec les animaux. Attention : au 25 décembre 2026, les États-Unis demandaient de ne pas aller en Ouganda (niveau 4 sur 4) et de reconsidérer tout voyage au Rwanda (niveau 3). Le Canada demandait d’éviter les voyages non essentiels en Ouganda. Parmi les raisons figurent Ebola dans la région et la criminalité et, en Ouganda, le terrorisme. La flambée en Ouganda a pris fin en août, mais elle continue en République démocratique du Congo. Un passage par l’Ouganda peut entraîner des restrictions ou une quarantaine à l’entrée d’autres pays. Lisez les conseils officiels de votre pays avant de réserver et refusez toute excursion qui entre au Congo.</li>')]
nova(A)
# Fecho da seção "Onde ver": vale para todos os lugares citados
nova([('distância mínima dos animais.</li>', 'distância mínima dos animais.</li>' + li('Antes de decidir, confirme com as autoridades locais, com o parque e com guias e agências experientes se o lugar está aberto e seguro e se é a época certa. As condições mudam depressa, e este texto não substitui essa conferência.')),
      ('minimum distances from the animals.</li>', 'minimum distances from the animals.</li>' + li('Before you decide, check with local authorities, the park and experienced guides and agencies that the place is open and safe and that it is the right season. Conditions change fast, and this text does not replace that check.')),
      ('distancia mínima a los animales.</li>', 'distancia mínima a los animales.</li>' + li('Antes de decidir, confirma con las autoridades locales, con el parque y con guías y agencias con experiencia si el lugar está abierto y es seguro, y si es la época adecuada. Las condiciones cambian rápido, y este texto no sustituye esa comprobación.')),
      ('distance minimale avec les animaux.</li>', 'distance minimale avec les animaux.</li>' + li('Avant de décider, vérifiez auprès des autorités locales, du parc et de guides et agences expérimentés que le lieu est ouvert et sûr et que c’est la bonne saison. Les conditions changent vite, et ce texte ne remplace pas cette vérification.'))])
# Fontes: Ajel no lugar de Sabq (diz de quem é o número) e os avisos de viagem
AJ = ['Ajel, 27/8/2026: 3.064 órix em 11 áreas, dado do órgão saudita (em inglês)', 'Ajel, 27 Aug 2026: 3,064 oryx at 11 sites, Saudi agency data', 'Ajel, 27/8/2026: 3.064 órix en 11 áreas, dato del organismo saudí (en inglés)', 'Ajel, 27/8/2026 : 3 064 oryx sur 11 sites, donnée de l’organisme saoudien (en anglais)']
AV = [('https://travel.state.gov/en/international-travel/travel-advisories/uganda.html', ['EUA: aviso de viagem de Uganda, nível 4 (4/6/2026)', 'US travel advisory for Uganda, level 4 (4 Jun 2026)', 'EE. UU.: aviso de viaje de Uganda, nivel 4 (4/6/2026)', 'États-Unis : avis de voyage pour l’Ouganda, niveau 4 (4/6/2026)']),
      ('https://travel.state.gov/en/international-travel/travel-advisories/rwanda.html', ['EUA: aviso de viagem de Ruanda, nível 3 (4/6/2026)', 'US travel advisory for Rwanda, level 3 (4 Jun 2026)', 'EE. UU.: aviso de viaje de Ruanda, nivel 3 (4/6/2026)', 'États-Unis : avis de voyage pour le Rwanda, niveau 3 (4/6/2026)']),
      ('https://travel.gc.ca/destinations/uganda', ['Canadá: aviso de viagem de Uganda (1/12/2026)', 'Canada: travel advice for Uganda (1 Dec 2026)', 'Canadá: aviso de viaje de Uganda (1/12/2026)', 'Canada : conseils aux voyageurs pour l’Ouganda (1/12/2026)']),
      ('https://www.gov.uk/foreign-travel-advice/uganda/regional-risks', ['Reino Unido: Bwindi e a fronteira com o Congo (6/11/2026)', 'UK: Bwindi and the Congo border (6 Nov 2026)', 'Reino Unido: Bwindi y la frontera con el Congo (6/11/2026)', 'Royaume-Uni : Bwindi et la frontière du Congo (6/11/2026)']),
      ('https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown', ['OMS África, 27/8/2026: fim do surto de ebola em Uganda', 'WHO Africa, 27 Aug 2026: end of the Ebola outbreak in Uganda', 'OMS África, 27/8/2026: fin del brote de ébola en Uganda', 'OMS Afrique, 27/8/2026 : fin de la flambée d’Ebola en Ouganda']),
      ('https://travel.state.gov/en/international-travel/travel-advisories/jordan.html', ['EUA: aviso de viagem da Jordânia, nível 3 (23/10/2026)', 'US travel advisory for Jordan, level 3 (23 Oct 2026)', 'EE. UU.: aviso de viaje de Jordania, nivel 3 (23/10/2026)', 'États-Unis : avis de voyage pour la Jordanie, niveau 3 (23/10/2026)']),
      ('https://www.thenationalnews.com/news/uae/2026/12/24/latest-advice-on-travel-to-uae-as-us-updates-guidance-over-regional-war/', ['The National, 24/12/2026: avisos de viagem para os Emirados', 'The National, 24 Dec 2026: travel advice for the UAE', 'The National, 24/12/2026: avisos de viaje para Emiratos', 'The National, 24/12/2026 : avis de voyage pour les Émirats'])]
for n, l in enumerate(LG):
    x = G[l][12]; m = re.findall(r'<p class="dw-small"><a href="https://sabq\.org.*?</p>', x['depois']); assert len(m) == 1
    f = (lambda s: nb(s)) if l == 'fr' else (lambda s: s)
    x['depois'] = x['depois'].replace(m[0], fonte('https://english.ajel.sa/saudi-arabia/86zgzizi7', f(AJ[n])))
    a = x['antes']; k = x['depois'].rindex('<p class="dw-small">'); assert nb(x['depois'][k:]) == nb(a); x['depois'] = x['depois'][:k] + ''.join(fonte(u, f(r[n])) for u, r in AV) + a

# ---------- Bwindi: tarifa oficial 1/2027 a 6/2028 ----------
UWA = 'https://ugandawildlife.org/wp-content/uploads/2026/10/UWA-Revised-Conservation-Tariff.pdf'
X4 = 'https://www.4x4uganda.com/gorilla-tourism/gorilla-permit-to-cost-1000-effective-1st-january-2027.html'
W = {'pt': [('>A partir de 2027<', '>De janeiro de 2027 a junho de 2028<'), ('há fontes que anunciam US$ 1.000; confirme com a autoridade do parque', 'US$ 800; US$ 600 em abril, maio e novembro (tarifa oficial)'),
            ('US$ 1.500 a 1.800, conforme a fonte', 'US$ 1.800 a partir de janeiro de 2027 (tarifa oficial); até dezembro de 2026, US$ 1.500, segundo operadoras'),
            ('4x4 Uganda, 03/02/2026; Uganda Safari', 'Uganda Wildlife Authority, tarifa 2027 a 2028; Uganda Safari'), ('Valores conferidos pela WAS em 26 de novembro de 2026.', 'Valores conferidos pela WAS em 25 de dezembro de 2026. Confirme o preço com a operadora antes de pagar.'),
            ('conferidas em 26 de novembro de 2026. As fontes divergem sobre o preço de 2027 e da experiência de habituação; confirme com', 'conferidas em 26 de novembro de 2026; preços, em 25 de dezembro de 2026. Alguns sites ainda anunciam US$ 1.000 para 2027, mas a tarifa oficial manteve US$ 800; confirme com'),
            ('4x4 Uganda, permissão de 2027 (03/02/2026)', 'Uganda Wildlife Authority, tarifa oficial de janeiro de 2027 a junho de 2028')],
     'en': [('>From 2027<', '>January 2027 to June 2028<'), ('some sources announce US$1,000; confirm with the park authority', 'US$800; US$600 in April, May and November (official tariff)'),
            ('US$1,500 to 1,800, depending on the source', 'US$1,800 from January 2027 (official tariff); until December 2026, US$1,500, according to operators'),
            ('4x4 Uganda, 03/02/2026; Uganda Safari', 'Uganda Wildlife Authority, 2027 to 2028 tariff; Uganda Safari'), ('Prices checked by WAS on 26 November 2026.', 'Prices checked by WAS on 25 December 2026. Confirm the price with your operator before you pay.'),
            ('checked on 26 November 2026. Sources disagree on the 2027 price and on the habituation experience; confirm with', 'checked on 26 November 2026; prices, on 25 December 2026. Some websites still announce US$1,000 for 2027, but the official tariff kept US$800; confirm with'),
            ('4x4 Uganda, 2027 permit (03/02/2026)', 'Uganda Wildlife Authority, official tariff for January 2027 to June 2028')],
     'es': [('>A partir de 2027<', '>De enero de 2027 a junio de 2028<'), ('algunas fuentes anuncian US$1.000; confírmalo con la autoridad del parque', 'US$800; US$600 en abril, mayo y noviembre (tarifa oficial)'),
            ('US$1.500 a 1.800, según la fuente', 'US$1.800 a partir de enero de 2027 (tarifa oficial); hasta diciembre de 2026, US$1.500, según las agencias'),
            ('4x4 Uganda, 03/02/2026; Uganda Safari', 'Uganda Wildlife Authority, tarifa 2027 a 2028; Uganda Safari'), ('Valores comprobados por la WAS el 26 de noviembre de 2026.', 'Valores comprobados por la WAS el 25 de diciembre de 2026. Confirma el precio con la agencia antes de pagar.'),
            ('comprobada el 26 de noviembre de 2026. Las fuentes no coinciden sobre el precio de 2027 ni sobre la experiencia de habituación; confírmalo con', 'comprobada el 26 de noviembre de 2026; precios, el 25 de diciembre de 2026. Algunos sitios todavía anuncian US$1.000 para 2027, pero la tarifa oficial mantuvo US$800; confírmalo con'),
            ('4x4 Uganda, permiso de 2027 (03/02/2026)', 'Uganda Wildlife Authority, tarifa oficial de enero de 2027 a junio de 2028')],
     'fr': [('>À partir de 2027<', '>De janvier 2027 à juin 2028<'), ('certaines sources annoncent 1 000 USD ; vérifiez auprès de l’autorité du parc', '800 USD ; 600 USD en avril, mai et novembre (tarif officiel)'),
            ('1 500 à 1 800 USD, selon la source', '1 800 USD à partir de janvier 2027 (tarif officiel) ; jusqu’en décembre 2026, 1 500 USD, selon les voyagistes'),
            ('4x4 Uganda, 03/02/2026 ; Uganda Safari', 'Uganda Wildlife Authority, tarif 2027 à 2028 ; Uganda Safari'), ('Tarifs vérifiés par la WAS le 26 novembre 2026.', 'Tarifs vérifiés par la WAS le 25 décembre 2026. Confirmez le prix auprès du voyagiste avant de payer.'),
            ('vérifiées le 26 novembre 2026. Les sources divergent sur le tarif de 2027 et sur celui de l’expérience d’habituation ; vérifiez auprès', 'vérifiées le 26 novembre 2026 ; tarifs, le 25 décembre 2026. Certains sites annoncent encore 1 000 USD pour 2027, mais le tarif officiel a maintenu 800 USD ; vérifiez auprès'),
            ('4x4 Uganda, permis 2027 (03/02/2026)', 'Uganda Wildlife Authority, tarif officiel de janvier 2027 à juin 2028')]}
for l in LG: W[l].append((X4, UWA))
W['fr'] = [(a, nb(d) if 'http' not in d else d) for a, d in W['fr']]

# ---------- provas ----------
VAZIAS = {'img', 'br', 'hr', 'input', 'meta', 'link', 'source', 'path', 'circle', 'line', 'rect', 'polyline'}
class Eq(HTMLParser):
    def __init__(s): super().__init__(); s.p = []; s.ruim = []
    def handle_starttag(s, g, a):
        if g not in VAZIAS: s.p.append(g)
    def handle_endtag(s, g):
        if s.p and s.p[-1] == g: s.p.pop()
        else: s.ruim.append(g)
def equilibrio(h): e = Eq(); e.feed(h); return (e.p, e.ruim)
def prova(velho, trocas, rot):
    c = velho; ponta = []
    for a, d in trocas:
        assert velho.count(a) == 1, (rot, 'antes no original', velho.count(a), a[:80]); assert c.count(a) == 1, (rot, 'antes na sequência', c.count(a), a[:80])
        assert '—' not in d and '–' not in d, (rot, 'travessão', d[:80])
        c = c.replace(a, d); ponta.append((velho.index(a), a, d))
    ponta.sort(); k = 0; r = ''
    for p, a, d in ponta: assert p >= k, (rot, 'trocas sobrepostas', a[:80]); r += velho[k:p] + d; k = p + len(a)
    assert r + velho[k:] == c, (rot, 'mudou algo fora das trocas'); assert equilibrio(velho) == equilibrio(c), (rot, 'etiquetas')
    assert re.findall(r'<img[^>]*>', velho) == re.findall(r'<img[^>]*>', c); return c
cp = {x['loc']: x['valor'] for x in json.load(gzip.open(R + '/backup-webflow/trafego-corpos-otimiza-2026-12-22-0144/' + COL + '.json.gz')) if x['campo'] == 'corpo' and x['id'] == ID}
bw = {x['cmsLocaleId']: x['fieldData']['corpo'] for x in json.load(open(F + 'avisos-abertura-1.json', encoding='utf-8'))['itens'] if x['id'] == IDB}  # texto mais novo no repo (24/12)
fila, filab, final, sai = [], [], [], {}
for l in LG:
    tr = [(x['antes'], x['depois']) for x in G[l]]; sai['radar', l] = c = prova(cp[LOC[l]], tr, 'radar ' + l); final += G[l]
    assert not re.search(r'1[.,\s\u00a0]100|27 de nov|27 Nov|27 nov|sabq', c), l
    fila.append({'id': ID, 'cmsLocaleId': LOC[l], 'slug': SLUG, 'lingua': l, 'fieldData': {}, 'trocas': [{'antes': a, 'depois': d} for a, d in tr]})
    sai['bwindi', l] = c = prova(bw[LOC[l]], W[l], 'bwindi ' + l); assert '4x4' not in c
    filab.append({'id': IDB, 'cmsLocaleId': LOC[l], 'slug': 'bwindi-mountain-gorillas', 'lingua': l, 'fieldData': {}, 'trocas': [{'antes': a, 'depois': d} for a, d in W[l]]})
# título, descrição e datas: fila à parte; ler o CMS antes
campos = []
for l in LG:
    v = {x['campo']: x for x in base if x['lingua'] == l and x['campo'] != 'corpo'}
    fd = {'titulo-seo': v['titulo-seo']['depois'], 'descricao-seo': v['descricao-seo']['depois'], 'atualizado-em': '2026-12-25T12:00:00.000Z', 'revisar-ate': '2027-01-24T12:00:00.000Z'}
    if l == 'fr': fd['descricao-seo'] = 'Le rorqual boréal et l’oryx d’Arabie sont moins menacés, selon la Liste rouge de décembre 2026. Les chiffres, aussi pour tigres et gorilles, et où les voir.'
    assert len(fd['titulo-seo']) <= 68 and len(fd['descricao-seo']) <= 160, (l, len(fd['titulo-seo']), len(fd['descricao-seo']))
    campos.append({'id': ID, 'cmsLocaleId': LOC[l], 'slug': SLUG, 'lingua': l, 'antes_esperado': {k: v[k]['antes'] for k in ('titulo-seo', 'descricao-seo', 'atualizado-em')}, 'fieldData': fd})
def grava(f, o, **k): json.dump(o, open(f, 'w', encoding='utf-8'), ensure_ascii=False, **k)
grava(F + 'radar-comebacks-2026-12-25.json', {'colecao': COL, 'itens': fila})
grava(F + 'radar-comebacks-campos-2026-12-25.json', {'colecao': COL, 'aviso': 'LER O CMS ANTES: antes_esperado foi deduzido de v1/busca/indice.json e radar-dados.json, não do CMS', 'itens': campos})
grava(F + 'bwindi-licenca-2026-12-25.json', {'colecao': COLB, 'itens': filab}); grava(P + 'trocas-final.json', final, indent=1)

# ---------- cartão do Radar ----------
CART = [('Para quem viaja para ver bichos, mais chances de encontros e mais responsabilidade.', 'Boa notícia para quem gosta de ver animais na natureza, e mais um motivo para viajar com responsabilidade.'),
        ('For wildlife travellers, better odds of sightings and more responsibility.', 'Good news for anyone who loves seeing animals in the wild, and one more reason to travel responsibly.'),
        ('Para quien viaja a ver fauna, más posibilidades de encuentros y más responsabilidad.', 'Buena noticia para quien disfruta viendo animales en la naturaleza, y un motivo más para viajar con responsabilidad.')]
rd = json.load(open(R + '/v1/radar/radar-dados.json', encoding='utf-8')); novo = copy.deepcopy(rd); xs = [x for x in novo['ativos'] if x['slug'] == SLUG]; assert len(xs) == 1
x = xs[0]; assert x['atu'] == '2026-12-12'; x['atu'] = '2026-12-25'
for i, (a, d) in enumerate(CART): assert x['x'][i].count(a) == 1; x['x'][i] = x['x'][i].replace(a, d)
assert x['x'][2].count('órice árabe') == 1; x['x'][2] = x['x'][2].replace('el órice árabe', 'el órix de Arabia')
assert [y for y in novo['ativos'] if y['slug'] != SLUG] == [y for y in rd['ativos'] if y['slug'] != SLUG] and novo['memoria'] == rd['memoria'] and novo['versao'] == rd['versao']
grava(P + 'radar-dados-novo.json', novo, separators=(',', ':'))
fr = json.load(open(R + '/v1/radar/radar-fr.json', encoding='utf-8')); fn = copy.deepcopy(fr); ks = [k for k, v in fn['t'].items() if any('oryx d’Arabie' in str(y) for y in v)]; assert len(ks) == 1, ks
v = fn['t'][ks[0]]; m = re.search(r'Pour ceux qui voyagent pour voir des animaux, plus de chances de rencontres, et plus de responsabilités\.$', v[2]); assert m, v
v[2] = v[2][:m.start()] + 'Bonne nouvelle pour ceux qui aiment voir des animaux dans la nature, et une raison de plus de voyager de manière responsable.'
assert {k: y for k, y in fn['t'].items() if k != ks[0]} == {k: y for k, y in fr['t'].items() if k != ks[0]}
cru = open(R + '/v1/radar/radar-fr.json', encoding='utf-8').read(); grava(P + 'radar-fr-novo.json', fn, **({'separators': (',', ':')} if '{"v":2' in cru[:12] else {}))
if os.path.isdir('/tmp/w'):
    for (n, l), c in sai.items(): open(f'/tmp/w/{n}-{l}.html', 'w', encoding='utf-8').write(c)
print('ok | radar: itens', len(fila), 'trocas por língua', [len(y['trocas']) for y in fila], '| bwindi:', [len(y['trocas']) for y in filab], '| campos:', [(len(y['fieldData']['titulo-seo']), len(y['fieldData']['descricao-seo'])) for y in campos])
