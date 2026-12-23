# Vale de Hunza e Karakoram Highway, Paquistão, conta 2, 23/12/2026. Modelo normal: EUA nível 3 no país (16/06/2026; Khyber Pakhtunkhwa nível 4); Reino Unido (23/12/2026) não lista Hunza nem Gilgit-Baltistan, mas é contra toda viagem na KKH entre Mansehra e Chilas. Babusar fechada desde 24/11/2026.
D = dict(
 data='2026-12-23', slug='hunza-valley', cc='PK', geo=(36.3256, 74.6697), key='Hunza_Valley__view_from_Eagle_s_Nest-c0d62d6f',
 continente='0a3cdd631394d6dfc8e90c02ad27061a',
 photo_author='Alllexxxis', photo_lic='CC BY-SA 4.0', photo_page='https://commons.wikimedia.org/wiki/File:Hunza_Valley,_view_from_Eagle%27s_Nest.jpg',
 photo_file="Hunza Valley, view from Eagle's Nest.jpg", icon='expedicao', explorers=[],
 sameAs=['https://en.wikipedia.org/wiki/Hunza_Valley', 'https://en.wikipedia.org/wiki/Karakoram_Highway'],
 alt_names=['Hunza', 'Hunza Valley', 'Vale de Hunza', 'Valle de Hunza', 'Vallée de Hunza', 'ہنزہ', 'وادی ہنزہ', 'Karimabad', 'Baltit', 'Baltit Fort', 'Altit', 'Altit Fort', 'Aliabad', 'Duikar', 'Eagle’s Nest', 'Attabad', 'Attabad Lake', 'Lago Attabad', 'Hussaini', 'Passu', 'Passu Cones', 'Gojal', 'Sost', 'Khunjerab', 'Khunjerab Pass', 'Karakoram Highway', 'KKH', 'Rakaposhi', 'Gilgit', 'Gilgit-Baltistan', 'Paquistão', 'Pakistan', 'Pakistán'],
 mm={'k': 'D', 'c': [74.6697, 36.3256, 'Karimabad'], 'bb': [74.35, 75.65, 36.18, 36.98],
     'pts': [[74.8675, 36.3369, 'Attabad', 'poi'], [74.9336, 36.5572, 'Passu', 'poi'], [75.4283, 36.8500, 'Khunjerab', 'poi']]},
 months=['lo', 'lo', 'mid', 'hi', 'hi', 'mid', 'lo', 'lo', 'mid', 'hi', 'mid', 'lo'],
 legend={'pt': ('Flores em abr., dias amenos em maio e outono em out.', 'Meio-termo, mar., jun., set. e nov.', 'Cheias e deslizamentos, jul. e ago., ou neve e frio, dez. a fev.'),
         'en': ('Blossom in Apr, mild days in May and autumn colour in Oct', 'In between, Mar, Jun, Sep and Nov', 'Floods and landslides, Jul and Aug, or snow and cold, Dec to Feb'),
         'es': ('Flores en abr., días suaves en mayo y otoño en oct.', 'Término medio, mar., jun., sept. y nov.', 'Crecidas y desprendimientos, jul. y ago., o nieve y frío, dic. a feb.'),
         'fr': ('Fleurs en avr., jours doux en mai et automne en oct.', 'Entre-deux, mars, juin, sept. et nov.', 'Crues et glissements, juil. et août, ou neige et froid, déc. à fév.')},
)
def _s(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
SRC = [
 ('https://travel.state.gov/en/international-travel/travel-advisories/pakistan.html', _s(
  'Departamento de Estado dos EUA: aviso do Paquistão, nível 3 (16/06/2026), consultado em 23/12/2026',
  'U.S. Department of State: Pakistan advisory, level 3 (16/06/2026), checked on 23/12/2026',
  'Departamento de Estado de EE. UU.: aviso de Pakistán, nivel 3 (16/06/2026), consultado el 23/12/2026',
  'Département d’État des États-Unis : avis pour le Pakistan, niveau 3 (16/06/2026), consulté le 23/12/2026')),
 ('https://gov.uk/foreign-travel-advice/pakistan', _s(
  'Governo do Reino Unido: avisos para o Paquistão (23/12/2026), consultado em 23/12/2026',
  'UK Government: warnings for Pakistan (23/12/2026), checked on 23/12/2026',
  'Gobierno del Reino Unido: avisos para Pakistán (23/12/2026), consultado el 23/12/2026',
  'Gouvernement du Royaume-Uni : avertissements pour le Pakistan (23/12/2026), consulté le 23/12/2026')),
 ('https://www.gov.uk/foreign-travel-advice/pakistan/warnings-and-insurance', _s(
  'Governo do Reino Unido: áreas desaconselhadas e seguro', 'UK Government: areas advised against, and insurance', 'Gobierno del Reino Unido: zonas desaconsejadas y seguro', 'Gouvernement du Royaume-Uni : zones déconseillées et assurance')),
 ('https://gov.uk/foreign-travel-advice/pakistan/regional-risks', _s(
  'Governo do Reino Unido: Gilgit-Baltistan e a Karakoram Highway (15/12/2026)', 'UK Government: Gilgit-Baltistan and the Karakoram Highway (15/12/2026)',
  'Gobierno del Reino Unido: Gilgit-Baltistan y la Karakoram Highway (15/12/2026)', 'Gouvernement du Royaume-Uni : Gilgit-Baltistan et la Karakoram Highway (15/12/2026)')),
 ('https://www.gov.uk/foreign-travel-advice/pakistan/safety-and-security', _s(
  'Governo do Reino Unido: segurança, fotos, roupa e chuvas (15/12/2026)', 'UK Government: safety, photos, dress and monsoon (15/12/2026)',
  'Gobierno del Reino Unido: seguridad, fotos, ropa y lluvias (15/12/2026)', 'Gouvernement du Royaume-Uni : sécurité, photos, tenue et mousson (15/12/2026)')),
 ('https://gov.uk/foreign-travel-advice/pakistan/entry-requirements', _s(
  'Governo do Reino Unido: regras de entrada no Paquistão (15/12/2026)', 'UK Government: entry requirements for Pakistan (15/12/2026)', 'Gobierno del Reino Unido: requisitos de entrada en Pakistán (15/12/2026)', 'Gouvernement du Royaume-Uni : conditions d’entrée au Pakistan (15/12/2026)')),
 ('https://www.gov.uk/foreign-travel-advice/pakistan/health', _s(
  'Governo do Reino Unido: saúde e altitude no Paquistão', 'UK Government: health and altitude in Pakistan', 'Gobierno del Reino Unido: salud y altitud en Pakistán', 'Gouvernement du Royaume-Uni : santé et altitude au Pakistan')),
 ('https://www.thenews.pk/print/1404245-uk-asks-citizens-not-to-travel-to-restive-gb', _s(
  'The News: aviso britânico temporário para Gilgit-Baltistan (13/03/2026)', 'The News: temporary UK advice for Gilgit-Baltistan (13/03/2026)', 'The News: aviso británico temporal para Gilgit-Baltistan (13/03/2026)', 'The News : avis britannique temporaire pour Gilgit-Baltistan (13/03/2026)')),
 ('https://www.osac.gov/Content/Report/e6572612-4e3a-43dc-9711-29d07cc72cb1', _s(
  'OSAC: conflito entre Paquistão e Afeganistão (07/04/2026)', 'OSAC: Pakistan and Afghanistan conflict (07/04/2026)', 'OSAC: conflicto entre Pakistán y Afganistán (07/04/2026)', 'OSAC : conflit entre le Pakistan et l’Afghanistan (07/04/2026)')),
 ('https://dawn.com/news/2045680', _s(
  'Dawn: espaço aéreo fechado a aviões da Índia (19/11/2026)', 'Dawn: airspace closed to Indian aircraft (19/11/2026)', 'Dawn: espacio aéreo cerrado a aviones de la India (19/11/2026)', 'Dawn : espace aérien fermé aux avions indiens (19/11/2026)')),
 ('https://visasnews.com/en/pakistan-suspends-its-free-vpa-visa-for-126-nationalities/', _s(
  'VisasNews: fim do visto grátis para 126 países (06/01/2026)', 'VisasNews: end of the free visa for 126 countries (06/01/2026)', 'VisasNews: fin del visado gratis para 126 países (06/01/2026)', 'VisasNews : fin du visa gratuit pour 126 pays (06/01/2026)')),
 ('https://dgip.gov.pk/visa/fee.php', _s(
  'Imigração do Paquistão: tabela de preços do visto, consultada em 23/12/2026', 'Pakistan immigration: visa fee table, checked on 23/12/2026', 'Inmigración de Pakistán: tabla de precios del visado, consultada el 23/12/2026', 'Immigration du Pakistan : tarifs des visas, consultés le 23/12/2026')),
 ('https://mofa.gov.pk/brasilia-visa-for-pakistan', _s(
  'Embaixada do Paquistão em Brasília: visto para brasileiros', 'Embassy of Pakistan in Brasília: visa for Brazilians', 'Embajada de Pakistán en Brasilia: visado para brasileños', 'Ambassade du Pakistan à Brasilia : visa pour les Brésiliens')),
 ('https://www.saigatours.com/article/How-to-get-a-pakistan-e-visa-2026-update', _s(
  'Saiga Tours: visto eletrônico, prazo e documentos (09/07/2026)', 'Saiga Tours: e-visa, timing and documents (09/07/2026)', 'Saiga Tours: visado electrónico, plazo y documentos (09/07/2026)', 'Saiga Tours : visa électronique, délai et documents (09/07/2026)')),
 ('https://thepakistanconnect.com/babusar-top-road-closure/', _s(
  'The Pakistan Connect: estrada de Babusar fechada até o verão (24/11/2026)', 'The Pakistan Connect: Babusar road closed until summer (24/11/2026)', 'The Pakistan Connect: carretera de Babusar cerrada hasta el verano (24/11/2026)', 'The Pakistan Connect : route de Babusar fermée jusqu’à l’été (24/11/2026)')),
 ('https://www.pakistantoday.com.pk/2026/05/25/babusar-pass-opens-for-tourists-after-seasonal-closure', _s(
  'Pakistan Today: Babusar reabre em 25/05/2026', 'Pakistan Today: Babusar reopens on 25/05/2026', 'Pakistan Today: Babusar reabre el 25/05/2026', 'Pakistan Today : Babusar rouvre le 25/05/2026')),
 ('https://www.dawn.com/news/2052697/severe-cold-disrupts-life-in-gilgit-baltistan-balochistan', _s(
  'Dawn: frio, neve e estrada fechada (21/12/2026)', 'Dawn: cold, snow and road closed (21/12/2026)', 'Dawn: frío, nieve y carretera cerrada (21/12/2026)', 'Dawn : froid, neige et route coupée (21/12/2026)')),
 ('https://www.dawn.com/news/2020690/kkh-closed-ghizer-worst-hit-by-more-flash-floods', _s(
  'Dawn: cheias de agosto (05/08/2026)', 'Dawn: August floods (05/08/2026)', 'Dawn: crecidas de agosto (05/08/2026)', 'Dawn : crues d’août (05/08/2026)')),
 ('https://www.dawn.com/news/1929443/heavy-glacial-flood-rages-through-hunza', _s(
  'Dawn: cheia glacial em Hassanabad (08/08/2025)', 'Dawn: glacial flood at Hassanabad (08/08/2025)', 'Dawn: crecida glaciar en Hassanabad (08/08/2025)', 'Dawn : crue glaciaire à Hassanabad (08/08/2025)')),
 ('https://www.dawn.com/news/1928659', _s(
  'Dawn: vítimas da enchente de Babusar (04/08/2025)', 'Dawn: victims of the Babusar flood (04/08/2025)', 'Dawn: víctimas de la crecida de Babusar (04/08/2025)', 'Dawn : victimes de la crue de Babusar (04/08/2025)')),
 ('https://en.wikipedia.org/wiki/2026_Gilgit-Baltistan_earthquake', _s(
  'Wikipédia: terremotos de 2026 em Gilgit-Baltistan', 'Wikipedia: 2026 earthquakes in Gilgit-Baltistan', 'Wikipedia: terremotos de 2026 en Gilgit-Baltistan', 'Wikipédia : séismes de 2026 au Gilgit-Baltistan')),
 ('https://www.flightsfrom.com/ISB-GIL', _s(
  'FlightsFrom: voos de Islamabad a Gilgit (dez. 2026)', 'FlightsFrom: flights from Islamabad to Gilgit (Dec 2026)', 'FlightsFrom: vuelos de Islamabad a Gilgit (dic. 2026)', 'FlightsFrom : vols d’Islamabad à Gilgit (déc. 2026)')),
 ('https://nomad.watch/cities/PK/hunza/guide', _s(
  'Nomad.watch: custos, caixas, chip e transporte (02/12/2026)', 'Nomad.watch: costs, ATMs, SIM and transport (02/12/2026)', 'Nomad.watch: costes, cajeros, SIM y transporte (02/12/2026)', 'Nomad.watch : coûts, distributeurs, SIM et transport (02/12/2026)')),
 ('https://www.natureadventureclub.pk/blog/hunza-valley/', _s(
  'Nature Adventure Club: entrada dos fortes (2025 a 2026)', 'Nature Adventure Club: fort tickets (2025 to 2026)', 'Nature Adventure Club: entrada de los fuertes (2025 a 2026)', 'Nature Adventure Club : entrée des forts (2025 à 2026)')),
 ('https://tripmaker.pk/?p=12629', _s(
  'TripMaker: Khunjerab, entrada e distância (21/09/2026)', 'TripMaker: Khunjerab, fee and distance (21/09/2026)', 'TripMaker: Khunjerab, entrada y distancia (21/09/2026)', 'TripMaker : Khunjerab, entrée et distance (21/09/2026)')),
 ('https://www.dawn.com/news/1906063', _s(
  'Dawn: Khunjerab aberta o ano todo (23/04/2025)', 'Dawn: Khunjerab open all year (23/04/2025)', 'Dawn: Khunjerab abierto todo el año (23/04/2025)', 'Dawn : Khunjerab ouvert toute l’année (23/04/2025)')),
 ('https://tribune.com.pk/story/2600480/hunza-valley-gears-up-for-breathtaking-cherry-blossom-season', _s(
  'The Express Tribune: época das flores (01/04/2026)', 'The Express Tribune: blossom season (01/04/2026)', 'The Express Tribune: época de las flores (01/04/2026)', 'The Express Tribune : saison des fleurs (01/04/2026)')),
 ('https://blog.wego.com/hunza/', _s(
  'Wego: quando ir a Hunza', 'Wego: when to go to Hunza', 'Wego: cuándo ir a Hunza', 'Wego : quand aller à Hunza')),
 ('https://e-tourism.gbit.gov.pk/tourist-destinations/duikar-eagle%E2%80%99s-nest', _s(
  'Governo de Gilgit-Baltistan: Duikar, o Eagle’s Nest', 'Government of Gilgit-Baltistan: Duikar, the Eagle’s Nest', 'Gobierno de Gilgit-Baltistan: Duikar, el Eagle’s Nest', 'Gouvernement du Gilgit-Baltistan : Duikar, l’Eagle’s Nest')),
 ('https://www.cknp.org/hunza-valley-burusho-wakhi-karimabad/', _s(
  'Parque Nacional Karakoram Central: povos, línguas e picos de Hunza', 'Central Karakoram National Park: peoples, languages and peaks of Hunza', 'Parque Nacional Karakoram Central: pueblos, lenguas y picos de Hunza', 'Parc national du Karakoram central : peuples, langues et sommets de Hunza')),
 ('https://en.wikipedia.org/wiki/Baltit_Fort', _s(
  'Wikipédia: forte Baltit', 'Wikipedia: Baltit Fort', 'Wikipedia: fuerte Baltit', 'Wikipédia : fort de Baltit')),
 ('https://wikiwand.com/en/articles/Altit_Fort', _s(
  'Wikipédia: forte Altit', 'Wikipedia: Altit Fort', 'Wikipedia: fuerte Altit', 'Wikipédia : fort d’Altit')),
 ('https://wikiwand.com/en/articles/Gojal_Lake', _s(
  'Wikipédia: lago Attabad', 'Wikipedia: Attabad Lake', 'Wikipedia: lago Attabad', 'Wikipédia : lac Attabad')),
 ('https://en.wikipedia.org/wiki/Hussaini_Suspension_Bridge', _s(
  'Wikipédia: ponte de Hussaini', 'Wikipedia: Hussaini Suspension Bridge', 'Wikipedia: puente de Hussaini', 'Wikipédia : pont de Hussaini')),
 ('https://www.wikiwand.com/en/articles/Passu', _s(
  'Wikipédia: Passu', 'Wikipedia: Passu', 'Wikipedia: Passu', 'Wikipédia : Passu')),
 ('https://en.wikipedia.org/wiki/Khunjerab_Pass', _s(
  'Wikipédia: passo de Khunjerab', 'Wikipedia: Khunjerab Pass', 'Wikipedia: paso de Khunjerab', 'Wikipédia : col de Khunjerab')),
 ('https://en.wikipedia.org/wiki/Khunjerab_National_Park', _s(
  'Wikipédia: Parque Nacional Khunjerab', 'Wikipedia: Khunjerab National Park', 'Wikipedia: Parque Nacional Khunjerab', 'Wikipédia : parc national de Khunjerab')),
 ('https://en.wikipedia.org/wiki/Karakoram_Highway', _s(
  'Wikipédia: Karakoram Highway', 'Wikipedia: Karakoram Highway', 'Wikipedia: Karakoram Highway', 'Wikipédia : Karakoram Highway')),
 ('https://en.wikipedia.org/wiki/Hunza_(princely_state)', _s(
  'Wikipédia: o antigo Estado de Hunza', 'Wikipedia: the former state of Hunza', 'Wikipedia: el antiguo Estado de Hunza', 'Wikipédia : l’ancien État de Hunza')),
 ('https://en.wikipedia.org/wiki/Hunza_Valley', _s(
  'Wikipédia: vale de Hunza', 'Wikipedia: Hunza Valley', 'Wikipedia: valle de Hunza', 'Wikipédia : vallée de Hunza')),
 ('https://seecheck.org/?p=12285', _s(
  'SEE Check: o mito da longevidade de Hunza', 'SEE Check: the Hunza longevity myth', 'SEE Check: el mito de la longevidad de Hunza', 'SEE Check : le mythe de la longévité de Hunza')),
 ('https://www.lostwithpurpose.com/female-travel-pakistan/', _s(
  'Lost With Purpose: mulheres viajando no Paquistão (03/02/2024)', 'Lost With Purpose: female travel in Pakistan (03/02/2024)', 'Lost With Purpose: mujeres que viajan por Pakistán (03/02/2024)', 'Lost With Purpose : voyager au Pakistan quand on est une femme (03/02/2024)')),
]
def _src(lg): return [(u, t[lg]) for u, t in SRC]

D['pt'] = dict(
 name='Vale de Hunza — fortes, lago e picos na Karakoram Highway',
 headline='Vale de Hunza: é seguro ir? Como chegar, visto e quando ver as flores',
 kick='Vale de montanha · Paquistão',
 resumo='Os EUA pedem para reconsiderar viagens ao Paquistão (nível 3). O Reino Unido não lista Hunza, mas é contra toda viagem na estrada entre Mansehra e Chilas. O caminho que evita esse trecho é voar de Islamabad a Gilgit, com dias de folga. Vá em abril, maio ou outubro.',
 seo_t='Vale de Hunza: segurança, como chegar e visto | WAS',
 seo_d='Guia de Hunza, no Paquistão: avisos oficiais, voo a Gilgit, estrada, visto e preço, Karimabad, Attabad, Passu, Khunjerab, quando ir, custo e altitude.',
 cats='Montanhas, Estradas, Cultura',
 lead='O sol demora a chegar ao fundo do vale. Primeiro ele acende a neve do Rakaposhi, lá no alto, e desce devagar pela pedra. No terraço de Karimabad alguém traz chá e pão quente. Embaixo, o rio corre cinza entre paredões de terra. Os álamos estão amarelos, e a água dos canais passa ao lado da rua.',
 alt='Vale largo visto do alto, com um rio azul entre paredões de terra, campos e pomares verdes, álamos amarelados na frente e montanhas secas com picos de neve ao fundo',
 cap='O vale de Hunza visto do Eagle’s Nest.',
 intro=['Leia os avisos antes de tudo. O nível 3 dos Estados Unidos vale para o país inteiro. A província de Khyber Pakhtunkhwa, por onde passam as duas estradas que vêm de Islamabad, está no nível 4: não viajar. O Reino Unido desaconselhou viagens não essenciais a Gilgit-Baltistan em março de 2026, depois de protestos com mortes em Gilgit e Skardu. Em 23 de dezembro a região não aparecia mais na lista.',
        'Hunza fica em Gilgit-Baltistan, região administrada pelo Paquistão e reivindicada pela Índia. O vale está a uns 2.440 metros, e a base é Karimabad. Conte 4 ou 5 dias ali e mais dois de folga, porque o voo e a estrada falham. Não é uma viagem para data apertada.'],
 facts=[('Avisos', 'EUA nível 3; Reino Unido contra a estrada Mansehra a Chilas'), ('Base', 'Karimabad, a uns 2.440 m'), ('Acesso', 'voo Islamabad a Gilgit e 100 km de estrada'),
        ('Visto', 'eletrônico, pedido antes; 35 ou 60 dólares'), ('Melhor época', 'abril, maio e outubro'), ('Tempo', '4 a 5 dias, mais 2 de folga')],
 stats=[('4.693 m', 'no passo de Khunjerab, fronteira com a China'), ('7.788 m', 'tem o Rakaposhi, visto do vale'), ('1.300 km', 'de Karakoram Highway'), ('2010', 'ano em que se formou o lago Attabad')],
 todo_p='Karimabad se conhece a pé. Para o resto, contrate carro com motorista local. Trilhas em zona restrita e picos de mais de 6.000 metros pedem licença, que pode levar 2 meses.',
 todo=[('Karimabad', 'Fortes Baltit e Altit', 'O Baltit foi a casa dos mirs, os antigos governantes, até 1945. Hoje é museu. O Altit é mais velho: a torre tem cerca de 1.100 anos. Para estrangeiros, uma agência local dava 1.200 e 1.650 rúpias (2025 a 2026). Confirme na porta.'),
       ('Mirante', 'Eagle’s Nest, em Duikar', 'Fica a uns 2.850 metros, acima de Karimabad. Dali se vê o vale inteiro, com o Rakaposhi e o Ultar Sar. Vá cedo ou no fim da tarde.'),
       ('Lago', 'Attabad', 'A água azul cobre um desastre recente. Em 4 de janeiro de 2010 um deslizamento matou 20 pessoas e fechou o rio. Cerca de 6.000 tiveram de sair de casa. Passeie de barco, mas lembre que ali havia aldeias.'),
       ('Gojal', 'Hussaini e Passu', 'A ponte de Hussaini tem 194 metros, com tábuas espaçadas sobre o rio. Um estudante morreu ao cair dali em 2022. Olhar da margem já vale. Depois vêm os picos em ponta de Passu, com 6.106 metros.'),
       ('Fronteira', 'Passo de Khunjerab', 'São uns 180 km desde Karimabad, até 4.693 metros. Uma agência fala em 40 dólares de entrada para estrangeiros (setembro de 2026). A fronteira funciona o ano todo desde dezembro de 2024, mas a neve para o trânsito. Pergunte antes se é preciso autorização.')],
 map_p='O mapa mostra Karimabad, o lago Attabad, os picos de Passu e o passo de Khunjerab, na fronteira com a China. Posições aproximadas.',
 map_alt='Mapa do vale de Hunza com Karimabad, Attabad, Passu e Khunjerab',
 when=['As flores de cerejeira e damasco vão de meados de março a meados de abril, e abrem mais tarde nas partes altas. O outono pinta os álamos de amarelo da segunda à quarta semana de outubro. Maio tem dias amenos e costuma marcar o começo da temporada.',
       'De fim de junho ao começo de outubro há risco de cheias e deslizamentos. Em agosto de 2026 a água danificou a estrada perto de Gulmit. No inverno faz muito frio: em 20 de dezembro de 2026 partes da região chegaram a 20 graus negativos. Muitas pousadas fecham de novembro a março.'],
 get_p='Não há caminho sem problema. O avião evita a estrada desaconselhada, mas cancela muito.',
 get=[('De avião', 'A PIA voa de Islamabad a Gilgit em 1h15. Em dezembro de 2026 eram uns 3 voos por semana, por 25.000 a 35.000 rúpias. Com nuvem, o voo não sai. De Gilgit a Hunza são cerca de 100 km, em 2 a 3 horas.'),
      ('Pela estrada de Babusar', 'Passa por Naran e chega a Chilas sem usar o trecho de Kohistan. Só abre no verão: em 2026, desde 25 de maio. Fechou de novo em novembro e deve voltar no começo de maio de 2027. Cruza Khyber Pakhtunkhwa, nível 4 para os Estados Unidos.'),
      ('Pela Karakoram Highway', 'Entre Mansehra e Chilas, por Besham e Dasu, o Reino Unido é contra toda viagem. É também a única estrada no inverno. Em 20 de dezembro de 2026 um deslizamento a fechou em Kohistan. Não use esse trecho, nem de ônibus noturno.')],
 cost=['Pousadas simples custam de 2.000 a 4.500 rúpias por noite, e hotéis médios de 6.000 a 15.000 (novembro de 2026; 1 dólar valia cerca de 276 rúpias). No verão o preço quase dobra. Um jipe sai por 6.000 a 10.000 rúpias por dia. Os caixas ficam em Aliabad, abaixo de Karimabad: saque antes de subir para Gojal. O chip com melhor sinal é o da SCOM, vendido em Gilgit. Leve o passaporte para comprar.',
       'As seis nacionalidades precisam de visto, pedido antes pela internet no site do governo, visa.nadra.gov.pk. O visto grátis acabou em 1º de janeiro de 2026. O de turismo, de uma entrada e até 3 meses, custa 35 dólares para brasileiros, franceses, espanhóis e portugueses, e 60 para americanos e britânicos. Peça de 4 a 6 semanas antes: a análise leva de 7 a 10 dias úteis. O passaporte deve ter pelo menos 6 meses de validade. Confirme com a imigração antes de comprar a passagem.'],
 safe=['Os Estados Unidos põem o Paquistão no nível 3, reconsidere a viagem, por conflito armado, terrorismo, crime e sequestro (16 de junho de 2026). O Reino Unido, em 23 de dezembro de 2026, não cita Hunza entre as áreas desaconselhadas. Ele é contra toda viagem na Karakoram Highway entre Mansehra e Chilas, e a menos de 10 milhas (16 km) da fronteira afegã. Viajar contra o aviso pode anular o seguro.',
       'O ano foi tenso. Paquistão e Afeganistão entraram em guerra aberta em fevereiro de 2026, com conversas de paz em abril. Com a Índia, o espaço aéreo seguia fechado aos aviões do outro lado em novembro, e a passagem de Wagah também estava fechada. Todo estrangeiro deve se registrar com as autoridades de Gilgit-Baltistan. Leve várias cópias do passaporte e do visto e fique longe de protestos.',
       'O chão se mexe. Em janeiro de 2026 um terremoto de magnitude 5,6 matou duas pessoas e destruiu casas em Chipursan, no alto Hunza. Em julho de 2025 uma enchente pegou turistas na estrada de Babusar: sete mortes confirmadas e 12 desaparecidos. Viaje de dia, com motorista local. Karimabad já pede um primeiro dia calmo, e Khunjerab passa de 4.600 metros. Com dor de cabeça forte, enjoo ou tontura, desça.',
       'Ligue 1122 para ambulância e resgate e 15 para a polícia. Em área remota a ajuda pode levar mais de uma hora, então o seguro precisa cobrir retirada médica. Mulheres contam que Hunza é das partes mais tranquilas do país, mas olhares e assédio existem. Homens e mulheres cobrem ombros e pernas. Não fotografe pessoas sem pedir, nem pontes, aeroportos e postos militares.'],
 nature=['O vale é seco, e o verde vem dos canais que trazem água das geleiras. Em volta estão o Rakaposhi, o Diran e o Ultar. Perto de Passu fica a geleira Batura, com uns 56 km. O Parque Nacional Khunjerab, criado em 1975, protege o leopardo-das-neves, o íbex e o carneiro de Marco Polo. Destes, uma contagem de 2012 achou só 41.',
         'As geleiras também trazem perigo. A Shisper já soltou cheias que levaram parte da estrada e campos em Hassanabad, em agosto de 2025. Não acampe perto de rio, pergunte aos moradores sobre a água e mude o plano se eles pedirem.'],
 hist=['Hunza foi um pequeno Estado governado pelos mirs. Os britânicos tomaram o controle em 1891. O último mir aderiu ao Paquistão em 1947, e o Estado acabou em 1974. A Karakoram Highway ficou pronta em 1979 e abriu ao público em 1986. Cerca de 810 paquistaneses e 200 chineses morreram na obra. A maioria dos moradores é ismaelita e segue o Aga Khan. Fala-se burushaski no centro e wakhi em Gojal.',
       'E a fama de que ali se vive 120 anos? Não há prova. As pessoas não tinham registro de nascimento, e quem pesquisou viu idades aumentadas em dez ou vinte anos. Uma expedição japonesa de 1955 examinou 277 pessoas e achou doenças do coração e câncer. Vá pelos damascos e pela conversa, não por um segredo de saúde.'],
 tl=[('1891', 'Os britânicos tomam o controle de Hunza.'), ('1974', 'O Paquistão acaba com o Estado de Hunza e com o governo dos mirs.'),
     ('1986', 'A Karakoram Highway abre ao público.'), ('2010', 'Um deslizamento mata 20 pessoas e forma o lago Attabad.')],
 src=_src('pt'),
)
D['en'] = dict(
 name='Hunza Valley — forts, a lake and peaks on the Karakoram Highway',
 headline='Hunza Valley: is it safe to go? Getting there, visas and when to see the blossom',
 kick='Mountain valley · Pakistan',
 resumo='The US says to reconsider travel to Pakistan (level 3). The UK does not list Hunza, but advises against all travel on the road between Mansehra and Chilas. The way to avoid that stretch is to fly from Islamabad to Gilgit, with days to spare. Go in April, May or October.',
 seo_t='Hunza Valley: safety, getting there and visas | WAS',
 seo_d='Guide to Hunza, Pakistan: official advice, flights to Gilgit, the road, visa fees, Karimabad, Attabad, Passu, Khunjerab, when to go, costs and altitude.',
 cats='Mountains, Roads, Culture',
 lead='The sun takes its time to reach the valley floor. First it lights the snow on Rakaposhi, high above, then it creeps down the rock. On a terrace in Karimabad someone brings tea and warm bread. Below, the river runs grey between walls of earth. The poplars are yellow, and water from the channels flows beside the street.',
 alt='A wide valley seen from above, with a blue river between walls of earth, green fields and orchards, yellowing poplars in front and dry mountains with snowy peaks behind',
 cap='The Hunza Valley seen from the Eagle’s Nest.',
 intro=['Read the advisories first. The United States’ level 3 covers the whole country. The province of Khyber Pakhtunkhwa, crossed by both roads from Islamabad, is at level 4: do not travel. The United Kingdom advised against all but essential travel to Gilgit-Baltistan in March 2026, after protests with deaths in Gilgit and Skardu. By 23 December the region was no longer on the list.',
        'Hunza is in Gilgit-Baltistan, a region administered by Pakistan and claimed by India. The valley lies at some 2,440 metres, and the base is Karimabad. Allow 4 or 5 days there plus two to spare, because flights and roads fail. This is not a trip for tight dates.'],
 facts=[('Advisories', 'US level 3; UK against the Mansehra to Chilas road'), ('Base', 'Karimabad, at some 2,440 m'), ('Access', 'flight Islamabad to Gilgit, then 100 km by road'),
        ('Visa', 'electronic, in advance; 35 or 60 dollars'), ('Best time', 'April, May and October'), ('Time', '4 to 5 days, plus 2 to spare')],
 stats=[('4,693 m', 'at Khunjerab Pass, on the Chinese border'), ('7,788 m', 'is the height of Rakaposhi, seen from the valley'), ('1,300 km', 'of Karakoram Highway'), ('2010', 'the year Attabad Lake formed')],
 todo_p='You can see Karimabad on foot. For the rest, hire a car with a local driver. Treks in restricted zones and peaks above 6,000 metres need a permit, which can take 2 months.',
 todo=[('Karimabad', 'Baltit and Altit forts', 'Baltit was home to the mirs, the old rulers, until 1945. Today it is a museum. Altit is older: its tower is about 1,100 years old. For foreigners, a local agency gave 1,200 and 1,650 rupees (2025 to 2026). Check at the door.'),
       ('Viewpoint', 'Eagle’s Nest, at Duikar', 'It stands at about 2,850 metres, above Karimabad. From there you see the whole valley, with Rakaposhi and Ultar Sar. Go early or late in the afternoon.'),
       ('Lake', 'Attabad', 'The blue water covers a recent disaster. On 4 January 2010 a landslide killed 20 people and blocked the river. About 6,000 had to leave their homes. Take a boat, but remember that there were villages here.'),
       ('Gojal', 'Hussaini and Passu', 'The Hussaini bridge is 194 metres long, with gaps between the planks above the river. A student died after falling from it in 2022. The view from the bank is enough. Then come the pointed peaks of Passu, 6,106 metres high.'),
       ('Border', 'Khunjerab Pass', 'It is some 180 km from Karimabad, up to 4,693 metres. One agency quotes a 40 dollar entry fee for foreigners (September 2026). The border has worked all year since December 2024, but snow stops the traffic. Ask beforehand whether you need a permit.')],
 map_p='The map shows Karimabad, Attabad Lake, the peaks of Passu and Khunjerab Pass, on the Chinese border. Positions are approximate.',
 map_alt='Map of the Hunza Valley with Karimabad, Attabad, Passu and Khunjerab',
 when=['Cherry and apricot blossom runs from mid-March to mid-April, and opens later higher up. Autumn turns the poplars yellow from the second to the fourth week of October. May has mild days and usually marks the start of the season.',
       'From late June to early October there is a risk of floods and landslides. In August 2026 water damaged the road near Gulmit. Winter is very cold: on 20 December 2026 parts of the region fell to minus 20 degrees. Many guesthouses close from November to March.'],
 get_p='There is no trouble-free way in. The plane avoids the road you are advised against, but it is often cancelled.',
 get=[('By air', 'PIA flies from Islamabad to Gilgit in 1h15. In December 2026 there were about 3 flights a week, for 25,000 to 35,000 rupees. In cloud, the plane does not leave. Gilgit to Hunza is about 100 km, in 2 to 3 hours.'),
      ('On the Babusar road', 'It goes through Naran and reaches Chilas without the Kohistan stretch. It opens only in summer: in 2026, from 25 May. It closed again in November and should return in early May 2027. It crosses Khyber Pakhtunkhwa, level 4 for the United States.'),
      ('On the Karakoram Highway', 'Between Mansehra and Chilas, via Besham and Dasu, the United Kingdom advises against all travel. It is also the only road in winter. On 20 December 2026 a landslide closed it in Kohistan. Do not use this stretch, not even on a night bus.')],
 cost=['Simple guesthouses cost 2,000 to 4,500 rupees a night, and mid-range hotels 6,000 to 15,000 (November 2026; 1 dollar was worth about 276 rupees). In summer prices almost double. A jeep costs 6,000 to 10,000 rupees a day. The cash machines are in Aliabad, below Karimabad: take money out before you go up to Gojal. The SIM with the best signal is SCOM, sold in Gilgit. Bring your passport to buy one.',
       'All six nationalities need a visa, requested online beforehand on the government site, visa.nadra.gov.pk. The free visa ended on 1 January 2026. The tourist one, single entry and up to 3 months, costs 60 dollars for British and American visitors, and 35 for French, Spanish, Portuguese and Brazilian ones. Apply 4 to 6 weeks ahead: processing takes 7 to 10 working days. Your passport must be valid for at least 6 months. Confirm with immigration before you buy a ticket.'],
 safe=['The United States puts Pakistan at level 3, reconsider travel, because of armed conflict, terrorism, crime and kidnapping (16 June 2026). On 23 December 2026 the United Kingdom did not name Hunza among the areas it advises against. It advises against all travel on the Karakoram Highway between Mansehra and Chilas, and within 10 miles (16 km) of the Afghan border. Travelling against the advice may void your insurance.',
       'It has been a tense year. Pakistan and Afghanistan went into open war in February 2026, with peace talks in April. With India, airspace was still closed to the other side’s aircraft in November, and the Wagah crossing was closed too. Every foreigner must register with the authorities in Gilgit-Baltistan. Carry several copies of your passport and visa, and stay away from protests.',
       'The ground moves. In January 2026 a magnitude 5.6 earthquake killed two people and destroyed homes in Chipursan, in upper Hunza. In July 2025 a flood caught tourists on the Babusar road: seven confirmed deaths and 12 missing. Travel by day, with a local driver. Karimabad already calls for a quiet first day, and Khunjerab is above 4,600 metres. If you have a bad headache, nausea or dizziness, go down.',
       'Call 1122 for an ambulance and rescue, and 15 for the police. In remote areas help can take more than an hour, so your insurance must cover medical evacuation. Women say Hunza is one of the easiest parts of the country, but staring and harassment exist. Men and women cover shoulders and legs. Do not photograph people without asking, nor bridges, airports or military posts.'],
 nature=['The valley is dry, and the green comes from channels that bring water from the glaciers. Around it stand Rakaposhi, Diran and Ultar. Near Passu lies the Batura Glacier, some 56 km long. Khunjerab National Park, created in 1975, protects the snow leopard, the ibex and the Marco Polo sheep. Of the last, a 2012 count found just 41.',
         'The glaciers also bring danger. Shisper has sent down floods that took away part of the road and fields at Hassanabad, in August 2025. Do not camp by a river, ask local people about the water, and change your plan if they tell you to.'],
 hist=['Hunza was a small state ruled by the mirs. The British took control in 1891. The last mir joined Pakistan in 1947, and the state ended in 1974. The Karakoram Highway was finished in 1979 and opened to the public in 1986. About 810 Pakistanis and 200 Chinese died building it. Most people here are Ismaili and follow the Aga Khan. Burushaski is spoken in the centre and Wakhi in Gojal.',
       'And the story that people here live to 120? There is no proof. People had no birth records, and those who looked into it saw ages raised by ten or twenty years. A Japanese expedition in 1955 examined 277 people and found heart disease and cancer. Go for the apricots and the conversation, not for a secret of health.'],
 tl=[('1891', 'The British take control of Hunza.'), ('1974', 'Pakistan ends the state of Hunza and the rule of the mirs.'),
     ('1986', 'The Karakoram Highway opens to the public.'), ('2010', 'A landslide kills 20 people and forms Attabad Lake.')],
 src=_src('en'),
)
D['es'] = dict(
 name='Valle de Hunza — fuertes, un lago y picos en la Karakoram Highway',
 headline='Valle de Hunza: ¿es seguro ir? Cómo llegar, visado y cuándo ver las flores',
 kick='Valle de montaña · Pakistán',
 resumo='EE. UU. pide reconsiderar los viajes a Pakistán (nivel 3). El Reino Unido no cita Hunza, pero desaconseja todo viaje por la carretera entre Mansehra y Chilas. Para evitar ese tramo hay que volar de Islamabad a Gilgit, con días de margen. Ve en abril, mayo u octubre.',
 seo_t='Valle de Hunza: seguridad, cómo llegar y visado | WAS',
 seo_d='Guía de Hunza, Pakistán: avisos oficiales, vuelo a Gilgit, carretera, visado y precio, Karimabad, Attabad, Passu, Khunjerab, cuándo ir, coste y altitud.',
 cats='Montañas, Carreteras, Cultura',
 lead='El sol tarda en llegar al fondo del valle. Primero enciende la nieve del Rakaposhi, allá arriba, y baja despacio por la roca. En una terraza de Karimabad alguien trae té y pan caliente. Abajo, el río corre gris entre paredes de tierra. Los álamos están amarillos, y el agua de los canales pasa junto a la calle.',
 alt='Valle ancho visto desde lo alto, con un río azul entre paredes de tierra, campos y huertos verdes, álamos amarillentos delante y montañas secas con picos nevados al fondo',
 cap='El valle de Hunza visto desde el Eagle’s Nest.',
 intro=['Lee los avisos antes que nada. El nivel 3 de Estados Unidos vale para todo el país. La provincia de Khyber Pakhtunkhwa, por donde pasan las dos carreteras que vienen de Islamabad, está en el nivel 4: no viajar. El Reino Unido desaconsejó los viajes no esenciales a Gilgit-Baltistan en marzo de 2026, tras protestas con muertos en Gilgit y Skardu. El 23 de diciembre la región ya no figuraba en la lista.',
        'Hunza está en Gilgit-Baltistan, región administrada por Pakistán y reclamada por la India. El valle está a unos 2440 metros, y la base es Karimabad. Cuenta 4 o 5 días allí y dos más de margen, porque el vuelo y la carretera fallan. No es un viaje para fechas ajustadas.'],
 facts=[('Avisos', 'EE. UU. nivel 3; Reino Unido contra la carretera Mansehra a Chilas'), ('Base', 'Karimabad, a unos 2440 m'), ('Acceso', 'vuelo Islamabad a Gilgit y 100 km de carretera'),
        ('Visado', 'electrónico, con antelación; 35 o 60 dólares'), ('Mejor época', 'abril, mayo y octubre'), ('Tiempo', '4 a 5 días, más 2 de margen')],
 stats=[('4693 m', 'en el paso de Khunjerab, frontera con China'), ('7788 m', 'mide el Rakaposhi, visto desde el valle'), ('1300 km', 'de Karakoram Highway'), ('2010', 'año en que se formó el lago Attabad')],
 todo_p='Karimabad se conoce a pie. Para lo demás, contrata un coche con conductor local. Las rutas en zona restringida y los picos de más de 6000 metros piden permiso, que puede tardar 2 meses.',
 todo=[('Karimabad', 'Fuertes Baltit y Altit', 'El Baltit fue la casa de los mires, los antiguos gobernantes, hasta 1945. Hoy es museo. El Altit es más viejo: su torre tiene unos 1100 años. Para extranjeros, una agencia local daba 1200 y 1650 rupias (2025 a 2026). Confírmalo en la puerta.'),
       ('Mirador', 'Eagle’s Nest, en Duikar', 'Está a unos 2850 metros, por encima de Karimabad. Desde allí se ve el valle entero, con el Rakaposhi y el Ultar Sar. Ve temprano o al final de la tarde.'),
       ('Lago', 'Attabad', 'El agua azul cubre un desastre reciente. El 4 de enero de 2010 un desprendimiento mató a 20 personas y cerró el río. Unas 6000 tuvieron que dejar su casa. Pasea en barca, pero recuerda que allí había aldeas.'),
       ('Gojal', 'Hussaini y Passu', 'El puente de Hussaini mide 194 metros, con tablas separadas sobre el río. Un estudiante murió al caer de él en 2022. Mirarlo desde la orilla ya vale la pena. Después vienen los picos en punta de Passu, de 6106 metros.'),
       ('Frontera', 'Paso de Khunjerab', 'Son unos 180 km desde Karimabad, hasta 4693 metros. Una agencia habla de 40 dólares de entrada para extranjeros (septiembre de 2026). La frontera funciona todo el año desde diciembre de 2024, pero la nieve corta el tráfico. Pregunta antes si hace falta permiso.')],
 map_p='El mapa muestra Karimabad, el lago Attabad, los picos de Passu y el paso de Khunjerab, en la frontera con China. Posiciones aproximadas.',
 map_alt='Mapa del valle de Hunza con Karimabad, Attabad, Passu y Khunjerab',
 when=['Las flores de cerezo y albaricoque van de mediados de marzo a mediados de abril, y abren más tarde en las partes altas. El otoño pinta los álamos de amarillo de la segunda a la cuarta semana de octubre. Mayo tiene días suaves y suele marcar el comienzo de la temporada.',
       'De finales de junio a principios de octubre hay riesgo de crecidas y desprendimientos. En agosto de 2026 el agua dañó la carretera cerca de Gulmit. En invierno hace mucho frío: el 20 de diciembre de 2026 partes de la región llegaron a 20 grados bajo cero. Muchas posadas cierran de noviembre a marzo.'],
 get_p='No hay camino sin problemas. El avión evita la carretera desaconsejada, pero se cancela mucho.',
 get=[('En avión', 'PIA vuela de Islamabad a Gilgit en 1 h 15. En diciembre de 2026 había unos 3 vuelos por semana, por 25.000 a 35.000 rupias. Con nubes, el avión no sale. De Gilgit a Hunza son unos 100 km, en 2 a 3 horas.'),
      ('Por la carretera de Babusar', 'Pasa por Naran y llega a Chilas sin usar el tramo de Kohistan. Solo abre en verano: en 2026, desde el 25 de mayo. Cerró otra vez en noviembre y debería volver a principios de mayo de 2027. Cruza Khyber Pakhtunkhwa, nivel 4 para Estados Unidos.'),
      ('Por la Karakoram Highway', 'Entre Mansehra y Chilas, por Besham y Dasu, el Reino Unido desaconseja todo viaje. Es también la única carretera en invierno. El 20 de diciembre de 2026 un desprendimiento la cerró en Kohistan. No uses ese tramo, ni en autobús nocturno.')],
 cost=['Las posadas sencillas cuestan de 2000 a 4500 rupias por noche, y los hoteles medios de 6000 a 15.000 (noviembre de 2026; 1 dólar valía unas 276 rupias). En verano el precio casi se duplica. Un jeep sale por 6000 a 10.000 rupias al día. Los cajeros están en Aliabad, por debajo de Karimabad: saca dinero antes de subir a Gojal. La SIM con mejor señal es la de SCOM, que se vende en Gilgit. Lleva el pasaporte para comprarla.',
       'Las seis nacionalidades necesitan visado, pedido antes por internet en el sitio del gobierno, visa.nadra.gov.pk. El visado gratis terminó el 1 de enero de 2026. El de turismo, de una entrada y hasta 3 meses, cuesta 35 dólares para españoles, franceses, portugueses y brasileños, y 60 para estadounidenses y británicos. Pídelo de 4 a 6 semanas antes: el trámite tarda de 7 a 10 días hábiles. El pasaporte debe tener al menos 6 meses de validez. Confírmalo con inmigración antes de comprar el billete.'],
 safe=['Estados Unidos pone a Pakistán en el nivel 3, reconsiderar el viaje, por conflicto armado, terrorismo, delincuencia y secuestro (16 de junio de 2026). El Reino Unido, el 23 de diciembre de 2026, no cita Hunza entre las zonas desaconsejadas. Sí desaconseja todo viaje por la Karakoram Highway entre Mansehra y Chilas, y a menos de 10 millas (16 km) de la frontera afgana. Viajar contra el aviso puede anular tu seguro.',
       'El año ha sido tenso. Pakistán y Afganistán entraron en guerra abierta en febrero de 2026, con conversaciones de paz en abril. Con la India, el espacio aéreo seguía cerrado a los aviones del otro lado en noviembre, y el paso de Wagah también estaba cerrado. Todo extranjero debe registrarse ante las autoridades de Gilgit-Baltistan. Lleva varias copias del pasaporte y del visado y aléjate de las protestas.',
       'El suelo se mueve. En enero de 2026 un terremoto de magnitud 5,6 mató a dos personas y destruyó casas en Chipursan, en el alto Hunza. En julio de 2025 una crecida sorprendió a turistas en la carretera de Babusar: siete muertes confirmadas y 12 desaparecidos. Viaja de día, con conductor local. Karimabad ya pide un primer día tranquilo, y Khunjerab pasa de 4600 metros. Si tienes un dolor de cabeza fuerte, náuseas o mareo, baja.',
       'Llama al 1122 para ambulancia y rescate y al 15 para la policía. En zonas remotas la ayuda puede tardar más de una hora, así que el seguro debe cubrir la evacuación médica. Las viajeras cuentan que Hunza es de las partes más tranquilas del país, pero hay miradas y acoso. Hombres y mujeres se cubren hombros y piernas. No fotografíes a personas sin pedir permiso, ni puentes, aeropuertos o puestos militares.'],
 nature=['El valle es seco, y el verde viene de los canales que traen agua de los glaciares. Alrededor están el Rakaposhi, el Diran y el Ultar. Cerca de Passu queda el glaciar Batura, de unos 56 km. El Parque Nacional Khunjerab, creado en 1975, protege al leopardo de las nieves, al íbice y al carnero de Marco Polo. De este, un conteo de 2012 encontró solo 41.',
         'Los glaciares también traen peligro. El Shisper ya soltó crecidas que se llevaron parte de la carretera y campos en Hassanabad, en agosto de 2025. No acampes cerca de un río, pregunta a los vecinos por el agua y cambia el plan si te lo piden.'],
 hist=['Hunza fue un pequeño Estado gobernado por los mires. Los británicos tomaron el control en 1891. El último mir se unió a Pakistán en 1947, y el Estado terminó en 1974. La Karakoram Highway se acabó en 1979 y abrió al público en 1986. Unos 810 pakistaníes y 200 chinos murieron en la obra. La mayoría de los habitantes es ismailí y sigue al Aga Khan. Se habla burushaski en el centro y wakhi en Gojal.',
       '¿Y la fama de que allí se vive 120 años? No hay pruebas. La gente no tenía registro de nacimiento, y quienes lo investigaron vieron edades aumentadas en diez o veinte años. Una expedición japonesa de 1955 examinó a 277 personas y encontró enfermedades del corazón y cáncer. Ve por los albaricoques y la conversación, no por un secreto de salud.'],
 tl=[('1891', 'Los británicos toman el control de Hunza.'), ('1974', 'Pakistán pone fin al Estado de Hunza y al gobierno de los mires.'),
     ('1986', 'La Karakoram Highway abre al público.'), ('2010', 'Un desprendimiento mata a 20 personas y forma el lago Attabad.')],
 src=_src('es'),
)
D['fr'] = dict(
 name='Vallée de Hunza — des forts, un lac et des sommets sur la Karakoram Highway',
 headline='Vallée de Hunza : peut-on y aller ? Accès, visa et saison des fleurs',
 kick='Vallée de montagne · Pakistan',
 resumo='Les États-Unis conseillent de reconsidérer tout voyage au Pakistan (niveau 3). Le Royaume-Uni ne cite pas Hunza, mais déconseille toute la route entre Mansehra et Chilas. Pour l’éviter, prenez l’avion d’Islamabad à Gilgit, avec des jours de marge. Allez-y en avril, mai ou octobre.',
 seo_t='Vallée de Hunza : sécurité, accès et visa | WAS',
 seo_d='Guide de Hunza, Pakistan : avis officiels, vol pour Gilgit, route, visa et prix, Karimabad, Attabad, Passu, Khunjerab, saison, coût et altitude.',
 cats='Montagnes, Routes, Culture',
 lead='Le soleil met du temps à atteindre le fond de la vallée. Il allume d’abord la neige du Rakaposhi, tout en haut, puis descend lentement sur la roche. Sur une terrasse de Karimabad, quelqu’un apporte du thé et du pain chaud. En bas, la rivière coule, grise, entre des parois de terre. Les peupliers sont jaunes, et l’eau des canaux passe le long de la rue.',
 alt='Large vallée vue d’en haut, avec une rivière bleue entre des parois de terre, des champs et des vergers verts, des peupliers jaunis devant et des montagnes sèches aux sommets enneigés au fond',
 cap='La vallée de Hunza vue de l’Eagle’s Nest.',
 intro=['Lisez d’abord les avis. Le niveau 3 des États-Unis vaut pour tout le pays. La province de Khyber Pakhtunkhwa, que traversent les deux routes venant d’Islamabad, est au niveau 4 : ne pas voyager. Le Royaume-Uni a déconseillé les voyages non essentiels au Gilgit-Baltistan en mars 2026, après des manifestations meurtrières à Gilgit et à Skardu. Le 23 décembre, la région ne figurait plus sur la liste.',
        'Hunza se trouve au Gilgit-Baltistan, région administrée par le Pakistan et revendiquée par l’Inde. La vallée est à environ 2 440 mètres, et la base est Karimabad. Comptez 4 ou 5 jours sur place et deux de marge, car l’avion et la route font défaut. Ce n’est pas un voyage aux dates serrées.'],
 facts=[('Avis', 'États-Unis niveau 3 ; Royaume-Uni contre la route Mansehra à Chilas'), ('Base', 'Karimabad, à environ 2 440 m'), ('Accès', 'vol Islamabad à Gilgit, puis 100 km de route'),
        ('Visa', 'électronique, à l’avance ; 35 ou 60 dollars'), ('Meilleure saison', 'avril, mai et octobre'), ('Durée', '4 à 5 jours, plus 2 de marge')],
 stats=[('4 693 m', 'au col de Khunjerab, à la frontière chinoise'), ('7 788 m', 'pour le Rakaposhi, visible de la vallée'), ('1 300 km', 'de Karakoram Highway'), ('2010', 'année où s’est formé le lac Attabad')],
 todo_p='Karimabad se visite à pied. Pour le reste, louez une voiture avec un chauffeur local. Les treks en zone restreinte et les sommets de plus de 6 000 mètres demandent un permis, qui peut prendre 2 mois.',
 todo=[('Karimabad', 'Forts de Baltit et d’Altit', 'Baltit fut la demeure des mirs, les anciens souverains, jusqu’en 1945. C’est aujourd’hui un musée. Altit est plus ancien : sa tour a environ 1 100 ans. Pour les étrangers, une agence locale donnait 1 200 et 1 650 roupies (2025 à 2026). Vérifiez à l’entrée.'),
       ('Belvédère', 'Eagle’s Nest, à Duikar', 'Il est à environ 2 850 mètres, au-dessus de Karimabad. On y voit toute la vallée, avec le Rakaposhi et l’Ultar Sar. Allez-y tôt ou en fin d’après-midi.'),
       ('Lac', 'Attabad', 'L’eau bleue recouvre une catastrophe récente. Le 4 janvier 2010, un glissement de terrain a tué 20 personnes et barré la rivière. Environ 6 000 ont dû quitter leur maison. Faites un tour en bateau, mais souvenez-vous qu’il y avait là des villages.'),
       ('Gojal', 'Hussaini et Passu', 'Le pont de Hussaini mesure 194 mètres, avec des planches espacées au-dessus de la rivière. Un étudiant est mort en tombant en 2022. Le regarder depuis la rive suffit. Viennent ensuite les sommets en pointe de Passu, à 6 106 mètres.'),
       ('Frontière', 'Col de Khunjerab', 'Il est à environ 180 km de Karimabad, à 4 693 mètres. Une agence parle de 40 dollars d’entrée pour les étrangers (septembre 2026). La frontière fonctionne toute l’année depuis décembre 2024, mais la neige arrête la circulation. Demandez avant s’il faut une autorisation.')],
 map_p='La carte montre Karimabad, le lac Attabad, les sommets de Passu et le col de Khunjerab, à la frontière chinoise. Positions approximatives.',
 map_alt='Carte de la vallée de Hunza avec Karimabad, Attabad, Passu et Khunjerab',
 when=['Les cerisiers et les abricotiers fleurissent de la mi-mars à la mi-avril, plus tard en altitude. L’automne jaunit les peupliers de la deuxième à la quatrième semaine d’octobre. Mai a des journées douces et marque en général le début de la saison.',
       'De fin juin à début octobre, il y a un risque de crues et de glissements. En août 2026, l’eau a abîmé la route près de Gulmit. L’hiver est très froid : le 20 décembre 2026, il a fait jusqu’à moins 20 degrés dans certaines parties de la région. Beaucoup d’auberges ferment de novembre à mars.'],
 get_p='Aucun accès n’est sans problème. L’avion évite la route déconseillée, mais il est souvent annulé.',
 get=[('En avion', 'PIA vole d’Islamabad à Gilgit en 1 h 15. En décembre 2026, il y avait environ 3 vols par semaine, pour 25 000 à 35 000 roupies. Quand il y a des nuages, l’avion ne part pas. De Gilgit à Hunza, comptez environ 100 km, en 2 à 3 heures.'),
      ('Par la route de Babusar', 'Elle passe par Naran et arrive à Chilas sans emprunter le tronçon du Kohistan. Elle n’ouvre qu’en été : en 2026, à partir du 25 mai. Elle a refermé en novembre et devrait rouvrir début mai 2027. Elle traverse Khyber Pakhtunkhwa, niveau 4 pour les États-Unis.'),
      ('Par la Karakoram Highway', 'Entre Mansehra et Chilas, par Besham et Dasu, le Royaume-Uni déconseille tout voyage. C’est aussi la seule route en hiver. Le 20 décembre 2026, un glissement l’a coupée au Kohistan. N’empruntez pas ce tronçon, pas même en bus de nuit.')],
 cost=['Les auberges simples coûtent de 2 000 à 4 500 roupies la nuit, et les hôtels moyens de 6 000 à 15 000 (novembre 2026 ; 1 dollar valait environ 276 roupies). En été, les prix doublent presque. Une jeep revient à 6 000 à 10 000 roupies par jour. Les distributeurs sont à Aliabad, sous Karimabad : retirez de l’argent avant de monter à Gojal. La carte SIM au meilleur réseau est celle de SCOM, vendue à Gilgit. Prenez votre passeport pour l’acheter.',
       'Les six nationalités ont besoin d’un visa, demandé à l’avance en ligne sur le site du gouvernement, visa.nadra.gov.pk. Le visa gratuit a pris fin le 1er janvier 2026. Celui de tourisme, à une entrée et pour 3 mois au plus, coûte 35 dollars pour les Français, Espagnols, Portugais et Brésiliens, et 60 pour les Américains et les Britanniques. Demandez-le 4 à 6 semaines avant : l’examen prend 7 à 10 jours ouvrés. Le passeport doit être valable au moins 6 mois. Vérifiez auprès de l’immigration avant d’acheter le billet.'],
 safe=['Les États-Unis placent le Pakistan au niveau 3, reconsidérez le voyage, pour conflit armé, terrorisme, criminalité et enlèvements (16 juin 2026). Au 23 décembre 2026, le Royaume-Uni ne cite pas Hunza parmi les zones déconseillées. Il déconseille tout voyage sur la Karakoram Highway entre Mansehra et Chilas, et à moins de 10 miles (16 km) de la frontière afghane. Voyager contre l’avis peut annuler votre assurance.',
       'L’année a été tendue. Le Pakistan et l’Afghanistan sont entrés en guerre ouverte en février 2026, avec des pourparlers de paix en avril. Avec l’Inde, l’espace aérien restait fermé aux avions de l’autre camp en novembre, et le passage de Wagah était fermé lui aussi. Tout étranger doit s’enregistrer auprès des autorités du Gilgit-Baltistan. Ayez plusieurs copies du passeport et du visa, et tenez-vous loin des manifestations.',
       'Le sol bouge. En janvier 2026, un séisme de magnitude 5,6 a tué deux personnes et détruit des maisons à Chipursan, dans le haut Hunza. En juillet 2025, une crue a surpris des touristes sur la route de Babusar : sept morts confirmés et 12 disparus. Voyagez de jour, avec un chauffeur local. Karimabad demande déjà un premier jour calme, et Khunjerab dépasse 4 600 mètres. En cas de fort mal de tête, de nausée ou de vertige, redescendez.',
       'Appelez le 1122 pour l’ambulance et les secours, et le 15 pour la police. En zone isolée, l’aide peut mettre plus d’une heure : votre assurance doit donc couvrir l’évacuation médicale. Des voyageuses racontent que Hunza est l’une des parties les plus faciles du pays, mais les regards et le harcèlement existent. Hommes et femmes couvrent épaules et jambes. Ne photographiez personne sans demander, ni les ponts, les aéroports ou les postes militaires.'],
 nature=['La vallée est sèche, et la verdure vient des canaux qui amènent l’eau des glaciers. Autour se dressent le Rakaposhi, le Diran et l’Ultar. Près de Passu s’étend le glacier Batura, long d’environ 56 km. Le parc national de Khunjerab, créé en 1975, protège la panthère des neiges, le bouquetin et le mouflon de Marco Polo. Pour ce dernier, un comptage de 2012 n’en a trouvé que 41.',
         'Les glaciers apportent aussi le danger. Le Shisper a déjà lâché des crues qui ont emporté une partie de la route et des champs à Hassanabad, en août 2025. Ne campez pas près d’une rivière, interrogez les habitants sur l’eau et changez de plan s’ils vous le demandent.'],
 hist=['Hunza fut un petit État gouverné par les mirs. Les Britanniques en prirent le contrôle en 1891. Le dernier mir rejoignit le Pakistan en 1947, et l’État prit fin en 1974. La Karakoram Highway fut achevée en 1979 et ouverte au public en 1986. Environ 810 Pakistanais et 200 Chinois sont morts sur le chantier. La plupart des habitants sont ismaéliens et suivent l’Aga Khan. On parle bourouchaski au centre et wakhi à Gojal.',
       'Et l’idée qu’on y vit jusqu’à 120 ans ? Il n’y a pas de preuve. Les gens n’avaient pas d’acte de naissance, et ceux qui ont enquêté ont vu des âges gonflés de dix ou vingt ans. Une expédition japonaise de 1955 a examiné 277 personnes et trouvé des maladies du cœur et des cancers. Venez pour les abricots et la conversation, pas pour un secret de santé.'],
 tl=[('1891', 'Les Britanniques prennent le contrôle de Hunza.'), ('1974', 'Le Pakistan met fin à l’État de Hunza et au pouvoir des mirs.'),
     ('1986', 'La Karakoram Highway ouvre au public.'), ('2010', 'Un glissement de terrain tue 20 personnes et forme le lac Attabad.')],
 src=_src('fr'),
)
