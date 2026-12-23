# Garden Route e Otter Trail, África do Sul, conta 2, 23/12/2026. EUA nível 2 (27/05/2025, crime, terrorismo, agitação e sequestro); Reino Unido sem desaconselhar nenhuma área (página de 16/12/2026). Entrada SANParks 2026/27 oficial. Otter Trail: 2.411 rands vem de guia independente (26/11/2026), não achado em página oficial; mínimo de 2 pessoas NÃO confirmado. Ponte de Storms River reaberta em agosto de 2026 depois da reforma. Assalto em trilha de Wilderness: nota do SANParks sem data clara.
D = dict(
 data='2026-12-23', slug='garden-route-otter-trail', cc='ZA', geo=(-34.0208, 23.9028), key='Storms_River_Mouth-1b7adce3',
 continente='d52c4bb953694d98fa3dccaf1a298af1',
 photo_author='Russell James Smith', photo_lic='CC BY 2.0', photo_page='https://commons.wikimedia.org/wiki/File:Storms_River_Mouth.jpg',
 photo_file='Storms River Mouth.jpg', icon='parque-nacional', explorers=[],
 sameAs=['https://en.wikipedia.org/wiki/Garden_Route', 'https://en.wikipedia.org/wiki/Otter_Trail'],
 alt_names=['Garden Route', 'Rota Jardim', 'Rota dos Jardins', 'Ruta Jardín', 'Route des Jardins', 'Tuinroete', 'Otter Trail', 'Trilha Otter', 'Tsitsikamma', 'Storms River', 'Storms River Mouth', 'Nature’s Valley', 'Knysna', 'Knysna Heads', 'Plettenberg Bay', 'Plett', 'Robberg', 'Wilderness', 'Mossel Bay', 'Bloukrans', 'Bloukrans Bridge', 'Cango Caves', 'Oudtshoorn', 'Pinnacle Point', 'Garden Route National Park'],
 mm={'k': 'D', 'c': [23.9028, -34.0208, 'Storms River'], 'bb': [21.80, 24.40, -34.80, -33.40],
     'pts': [[22.0894, -34.2078, 'Pinnacle Point', 'poi'], [23.0465, -34.0351, 'Knysna', 'poi']]},
 months=['mid', 'hi', 'hi', 'hi', 'mid', 'mid', 'lo', 'lo', 'lo', 'hi', 'hi', 'mid'],
 legend={'pt': ('Tempo bom e menos gente, fev. a abr., out. e nov.', 'Cheio e caro, dez. e jan.; mais fresco, maio e jun.', 'Mais frio e chuvoso, mas com baleias, jul. a set.'),
         'en': ('Good weather and fewer people, Feb to Apr, Oct and Nov', 'Busy and dear, Dec and Jan; cooler, May and Jun', 'Colder and wetter, but with whales, Jul to Sep'),
         'es': ('Buen tiempo y menos gente, feb. a abr., oct. y nov.', 'Lleno y caro, dic. y ene.; más fresco, mayo y jun.', 'Más frío y lluvioso, pero con ballenas, jul. a sept.'),
         'fr': ('Beau temps et moins de monde, fév. à avr., oct. et nov.', 'Plein et cher, déc. et janv. ; plus frais, mai et juin', 'Plus froid et pluvieux, mais avec baleines, juil. à sept.')},
)
def _s(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
SRC = [
 ('https://travel.state.gov/en/international-travel/travel-advisories/south-africa.html', _s(
  'Departamento de Estado dos EUA: aviso da África do Sul, nível 2 (27/05/2025), consultado em 23/12/2026',
  'U.S. Department of State: South Africa advisory, level 2 (27/05/2025), checked on 23/12/2026',
  'Departamento de Estado de EE. UU.: aviso de Sudáfrica, nivel 2 (27/05/2025), consultado el 23/12/2026',
  'Département d’État des États-Unis : avis pour l’Afrique du Sud, niveau 2 (27/05/2025), consulté le 23/12/2026')),
 ('https://www.gov.uk/foreign-travel-advice/south-africa', _s(
  'Governo do Reino Unido: conselhos para a África do Sul (16/12/2026), consultado em 23/12/2026', 'UK Government: South Africa travel advice (16/12/2026), checked on 23/12/2026',
  'Gobierno del Reino Unido: consejos para Sudáfrica (16/12/2026), consultado el 23/12/2026', 'Gouvernement du Royaume-Uni : conseils pour l’Afrique du Sud (16/12/2026), consulté le 23/12/2026')),
 ('https://www.gov.uk/foreign-travel-advice/south-africa/safety-and-security', _s(
  'Governo do Reino Unido: crime, trilhas, praias e luz na África do Sul', 'UK Government: crime, hiking, beaches and power in South Africa',
  'Gobierno del Reino Unido: delincuencia, senderos, playas y luz en Sudáfrica', 'Gouvernement du Royaume-Uni : criminalité, sentiers, plages et électricité en Afrique du Sud')),
 ('https://www.sanparks.org/parks/garden-route/rates-entry-fees', _s(
  'SANParks: entradas de 01/11/2026 a 31/10/2027', 'SANParks: entry fees from 01/11/2026 to 31/10/2027', 'SANParks: entradas del 01/11/2026 al 31/10/2027', 'SANParks : entrées du 01/11/2026 au 31/10/2027')),
 ('https://www.sanparks.org/parks/garden-route/what-to-do/activities/otter-trail', _s(
  'SANParks: Otter Trail, etapas, idade, maré e saídas de emergência', 'SANParks: Otter Trail, stages, age, tide and escape routes', 'SANParks: Otter Trail, etapas, edad, marea y salidas de emergencia', 'SANParks : Otter Trail, étapes, âge, marée et sorties de secours')),
 ('https://www.sanparks.org/parks/garden-route/notifications', _s(
  'SANParks: avisos do parque, consultado em 23/12/2026', 'SANParks: park notices, checked on 23/12/2026', 'SANParks: avisos del parque, consultado el 23/12/2026', 'SANParks : avis du parc, consulté le 23/12/2026')),
 ('https://tsitsikammanationalpark.co.za/', _s(
  'Guia independente de Tsitsikamma: preço da Otter Trail e trilhas de um dia (26/11/2026)', 'Independent Tsitsikamma guide: Otter Trail price and day walks (26/11/2026)', 'Guía independiente de Tsitsikamma: precio del Otter Trail y rutas de un día (26/11/2026)', 'Guide indépendant de Tsitsikamma : prix de l’Otter Trail et balades d’un jour (26/11/2026)')),
 ('https://www.takeyourbackpack.com/backpacking-in-south-africa/hike-otter-trail/', _s(
  'Take Your Backpack: reserva da Otter Trail (22/12/2026)', 'Take Your Backpack: booking the Otter Trail (22/12/2026)', 'Take Your Backpack: reserva del Otter Trail (22/12/2026)', 'Take Your Backpack : réserver l’Otter Trail (22/12/2026)')),
 ('https://www.wanderlustmovement.org/?p=9724', _s(
  'Wanderlust Movement: vagas de última hora e a travessia do Bloukrans', 'Wanderlust Movement: last-minute places and the Bloukrans crossing', 'Wanderlust Movement: plazas de última hora y el cruce del Bloukrans', 'Wanderlust Movement : places de dernière minute et la traversée du Bloukrans')),
 ('https://www.sanparks.org/news/temporary-full-closure-of-the-storms-river-mouth-suspension-bridge-from-20-to-31-july-2026', _s(
  'SANParks: fim da reforma das pontes suspensas (16/07/2026)', 'SANParks: end of the suspension bridge works (16/07/2026)', 'SANParks: fin de la reforma de los puentes colgantes (16/07/2026)', 'SANParks : fin des travaux des ponts suspendus (16/07/2026)')),
 ('https://timeslive.co.za/news/south-africa/2026-12-10-iconic-garden-route-bridge-gets-a-r21m-makeover-after-six-decades', _s(
  'TimesLIVE: a ponte reformada (10/12/2026)', 'TimesLIVE: the renewed bridge (10/12/2026)', 'TimesLIVE: el puente renovado (10/12/2026)', 'TimesLIVE : le pont rénové (10/12/2026)')),
 ('https://untouchedadventures.activitar.com/services/1189', _s(
  'Untouched Adventures: caiaque e boia em Storms River', 'Untouched Adventures: kayak and lilo at Storms River', 'Untouched Adventures: kayak y colchoneta en Storms River', 'Untouched Adventures : kayak et matelas à Storms River')),
 ('https://www.capenature.co.za/robberg-nature-reserve-tariffs', _s(
  'CapeNature: preço de Robberg, consultado em 23/12/2026', 'CapeNature: Robberg fees, checked on 23/12/2026', 'CapeNature: precio de Robberg, consultado el 23/12/2026', 'CapeNature : tarifs de Robberg, consulté le 23/12/2026')),
 ('https://www.capenature.co.za/reserves/robberg-nature-reserve', _s(
  'CapeNature: trilhas e segurança em Robberg', 'CapeNature: trails and safety at Robberg', 'CapeNature: senderos y seguridad en Robberg', 'CapeNature : sentiers et sécurité à Robberg')),
 ('https://www.manawa.com/en-GB/activity/south-africa/plettenberg-bay/bungee-jumping/africas-highest-bridge-bungee-216m-from-bloukrans-bridge/3304', _s(
  'Manawa: bungee de Bloukrans, idade e peso', 'Manawa: Bloukrans bungee, age and weight', 'Manawa: bungee de Bloukrans, edad y peso', 'Manawa : saut de Bloukrans, âge et poids')),
 ('https://www.privatetourscapetown.com/blog/garden-route-trip-cost', _s(
  'Private Tours Cape Town: gasto por dia, carro e passeios (16/11/2026)', 'Private Tours Cape Town: daily cost, car and activities (16/11/2026)', 'Private Tours Cape Town: gasto por día, coche y actividades (16/11/2026)', 'Private Tours Cape Town : budget par jour, voiture et activités (16/11/2026)')),
 ('https://www.machupicchu.org/garden-route-south-africa-7-day-itinerary-complete-driving-guide-2026.htm', _s(
  'MachuPicchu.org: guia de carro de 2026, preços e épocas', 'MachuPicchu.org: 2026 driving guide, prices and seasons', 'MachuPicchu.org: guía en coche de 2026, precios y épocas', 'MachuPicchu.org : guide en voiture 2026, prix et saisons')),
 ('https://www.africanbudgetsafaris.com/blog/easy-garden-route-guide-to-best-towns-beaches/', _s(
  'African Budget Safaris: distâncias entre as cidades', 'African Budget Safaris: distances between towns', 'African Budget Safaris: distancias entre las ciudades', 'African Budget Safaris : distances entre les villes')),
 ('https://www.sanparks.org/parks/garden-route/travel/how-to-get-there', _s(
  'SANParks: aeroportos e distâncias', 'SANParks: airports and distances', 'SANParks: aeropuertos y distancias', 'SANParks : aéroports et distances')),
 ('https://en.wikipedia.org/wiki/George_Airport', _s(
  'Wikipédia: aeroporto de George', 'Wikipedia: George Airport', 'Wikipedia: aeropuerto de George', 'Wikipédia : aéroport de George')),
 ('https://www.westerncape.gov.za/your_gov/70/documents/public_info/E/37804', _s(
  'Governo do Cabo Ocidental: Cango Caves', 'Western Cape Government: Cango Caves', 'Gobierno del Cabo Occidental: Cango Caves', 'Gouvernement du Cap-Occidental : Cango Caves')),
 ('https://climatestotravel.com/climate/south-africa/plettenberg-bay', _s(
  'Climates to Travel: clima de Plettenberg Bay', 'Climates to Travel: climate of Plettenberg Bay', 'Climates to Travel: clima de Plettenberg Bay', 'Climates to Travel : climat de Plettenberg Bay')),
 ('https://www.manawa.com/en-GB/activity/south-africa/plettenberg-bay/whale-watching/whale-watching-excursion-in-plettenberg-bay-south-africa/3189', _s(
  'Manawa: baleias em Plettenberg Bay', 'Manawa: whales in Plettenberg Bay', 'Manawa: ballenas en Plettenberg Bay', 'Manawa : baleines à Plettenberg Bay')),
 ('https://www.dailymaverick.co.za/article/2026-06-03-garden-route-braces-for-more-flooding-as-second-major-storm-hits-in-a-month.md', _s(
  'Daily Maverick: a segunda tempestade em um mês (03/06/2026)', 'Daily Maverick: the second storm in a month (03/06/2026)', 'Daily Maverick: la segunda tormenta en un mes (03/06/2026)', 'Daily Maverick : la deuxième tempête en un mois (03/06/2026)')),
 ('https://knysnamuseums.co.za/pages/knysna-fires-2017', _s(
  'Museus de Knysna: os incêndios de 2017', 'Knysna Museums: the 2017 fires', 'Museos de Knysna: los incendios de 2017', 'Musées de Knysna : les incendies de 2017')),
 ('https://www.gardenroute.gov.za/category/wildfires/', _s(
  'Governo do distrito da Garden Route: incêndios e alerta para o verão (24/08/2026)', 'Garden Route District: wildfires and summer warning (24/08/2026)', 'Gobierno del distrito de Garden Route: incendios y alerta para el verano (24/08/2026)', 'District de Garden Route : incendies et alerte pour l’été (24/08/2026)')),
 ('https://www.sanparks.org/news/sanparks-rangers-on-high-alert-after-robbery-on-trail-in-wilderness', _s(
  'SANParks: assalto em trilha de Wilderness', 'SANParks: robbery on a Wilderness trail', 'SANParks: robo en un sendero de Wilderness', 'SANParks : vol sur un sentier de Wilderness')),
 ('https://sharkspotters.org.za/plett-shark-spotters/', _s(
  'Shark Spotters: vigias de tubarão em Plettenberg Bay', 'Shark Spotters: shark watch in Plettenberg Bay', 'Shark Spotters: vigías de tiburones en Plettenberg Bay', 'Shark Spotters : guetteurs de requins à Plettenberg Bay')),
 ('https://www.sanews.gov.za/node/86451', _s(
  'SAnews: 581 dias sem corte programado (21/12/2026)', 'SAnews: 581 days without load shedding (21/12/2026)', 'SAnews: 581 días sin cortes programados (21/12/2026)', 'SAnews : 581 jours sans délestage (21/12/2026)')),
 ('https://fitfortravel.nhs.uk/destinations/africa/south-africa', _s(
  'Fit for Travel (NHS): malária e febre amarela', 'Fit for Travel (NHS): malaria and yellow fever', 'Fit for Travel (NHS): malaria y fiebre amarilla', 'Fit for Travel (NHS) : paludisme et fièvre jaune')),
 ('https://visa.vfsglobal.com/one-pager/southafrica/uk/english/pdf/passport-holders-who-are-exempt-from-visas-for-zaf.pdf', _s(
  'VFS Global, para o governo sul-africano: passaportes isentos de visto', 'VFS Global, for the South African government: visa-exempt passports', 'VFS Global, para el gobierno sudafricano: pasaportes exentos de visado', 'VFS Global, pour le gouvernement sud-africain : passeports exemptés de visa')),
 ('https://visasnews.com/en/south-africa-eta-expands-to-53-countries-ahead-of-e-visa-shutdown/', _s(
  'VisasNews: a ETA para 53 países (06/11/2026)', 'VisasNews: the ETA for 53 countries (06/11/2026)', 'VisasNews: la ETA para 53 países (06/11/2026)', 'VisasNews : l’ETA pour 53 pays (06/11/2026)')),
 ('https://www.gov.za/faq/travel-tourism/what-are-requirements-travelling-children', _s(
  'Governo da África do Sul: documentos de crianças', 'South African Government: documents for children', 'Gobierno de Sudáfrica: documentos de menores', 'Gouvernement sud-africain : documents des enfants')),
 ('https://whc.unesco.org/document/208513', _s(
  'UNESCO: Pinnacle Point', 'UNESCO: Pinnacle Point', 'UNESCO: Pinnacle Point', 'UNESCO : Pinnacle Point')),
 ('https://en.wikipedia.org/wiki/Pinnacle_Point', _s(
  'Wikipédia: Pinnacle Point', 'Wikipedia: Pinnacle Point', 'Wikipedia: Pinnacle Point', 'Wikipédia : Pinnacle Point')),
 ('https://www.sa-venues.com/things-to-do/gardenroute/point-of-human-origins-experience', _s(
  'SA-Venues: visita guiada a Pinnacle Point', 'SA-Venues: guided visit to Pinnacle Point', 'SA-Venues: visita guiada a Pinnacle Point', 'SA-Venues : visite guidée de Pinnacle Point')),
 ('https://www.sanparks.org/parks/garden-route/explore/natural-cultural-history', _s(
  'SANParks: história do parque, san e khoekhoe', 'SANParks: history of the park, San and Khoekhoe', 'SANParks: historia del parque, san y khoekhoe', 'SANParks : histoire du parc, San et Khoekhoe')),
 ('https://sahistory.org.za/node/150374', _s(
  'South African History Online: Knysna e os Heads', 'South African History Online: Knysna and the Heads', 'South African History Online: Knysna y los Heads', 'South African History Online : Knysna et les Heads')),
 ('https://www.sanparks.org/news/sanparks-pursues-evidence-based-approach-on-knysna-elephant', _s(
  'SANParks: a última elefanta de Knysna (maio de 2026)', 'SANParks: the last Knysna elephant (May 2026)', 'SANParks: la última elefanta de Knysna (mayo de 2026)', 'SANParks : la dernière éléphante de Knysna (mai 2026)')),
 ('https://en.wikipedia.org/wiki/Tsitsikamma_National_Park', _s(
  'Wikipédia: Tsitsikamma', 'Wikipedia: Tsitsikamma', 'Wikipedia: Tsitsikamma', 'Wikipédia : Tsitsikamma')),
]
def _src(lg): return [(u, t[lg]) for u, t in SRC]

D['pt'] = dict(
 name='Garden Route e Otter Trail — costa, mata e trilhas na África do Sul',
 headline='Garden Route: o roteiro de carro e como conseguir vaga na Otter Trail',
 kick='Estrada e trilhas · África do Sul',
 resumo='Um trecho de costa para fazer de carro, de Mossel Bay a Storms River, em 5 a 7 dias. Não exige reserva, mas em dezembro e janeiro os hotéis enchem. Já a Otter Trail, de 5 dias, só leva 12 pessoas por dia e se reserva com até 12 meses. Vá de fevereiro a abril, ou em outubro e novembro.',
 seo_t='Garden Route e Otter Trail: roteiro, reserva e preço | WAS',
 seo_d='Garden Route: roteiro de carro e distâncias, reserva da Otter Trail, ponte de Storms River, Robberg, baleias, bungee, preços 2026/27, visto e segurança.',
 cats='Estrada, Trilhas, Praia',
 lead='A passarela de madeira entra na mata e o som do mar vai ficando mais forte. Uma curva, e a mata acaba. Embaixo, o rio Storms sai de um corte na rocha e bate de frente com as ondas. A ponte balança um pouco quando você pisa. No meio dela, o vento traz água salgada até o rosto.',
 alt='Foz do rio Storms, com praia de seixos redondos na frente, uma rocha grande e lisa à direita, ponte suspensa sobre a água agitada e encosta coberta de mata atrás',
 cap='A foz do rio Storms, com a ponte suspensa ao fundo.',
 intro=['A Garden Route vai de Mossel Bay a Storms River, no sul do país, entre o mar e as montanhas. Pela estrada N2 são pouco mais de 210 km. Com os desvios, os guias falam em 300. Quatro dias dão para o básico; com 5 a 7 você anda sem pressa. Dá para ir por conta própria, e o carro é o melhor jeito.',
        'A Otter Trail é outra coisa: 5 dias a pé pela costa de Tsitsikamma, de 42 a 45 km, dormindo em cabanas. A reserva abre com 12 meses e acaba logo, no site ou telefone do SANParks. Quem não conseguiu pode andar só o primeiro trecho, até a cachoeira, num dia. Ou olhar as desistências: para duas pessoas aparecem mais vagas que para um grupo.'],
 facts=[('Onde', 'costa sul da África do Sul, de Mossel Bay a Storms River'), ('Entrada em Storms River', '422 rands por adulto estrangeiro, até out. 2027'), ('Otter Trail', '2.411 rands, com 12 meses de antecedência'),
        ('Quantos dias', '5 a 7, de carro'), ('Temporada', 'fevereiro a abril, outubro e novembro'), ('Malária', 'risco baixo ou nenhum')],
 stats=[('212 km', 'de Mossel Bay a Storms River, pela N2'), ('12', 'pessoas começam a Otter Trail por dia'), ('216 m', 'de altura tem o bungee de Bloukrans'), ('77 m', 'de comprimento tem a ponte de Storms River')],
 todo_p='Preços em rands, vistos entre novembro e dezembro de 2026. O roteiro segue de oeste para leste.',
 todo=[('5 dias a pé', 'Otter Trail', 'O 4º dia é o mais duro: 10 km até o rio Bloukrans, que se atravessa na maré baixa, a pé ou nadando. Olhe a tabela da maré e chegue antes. Se a água passar da cintura, use a saída E6 e espere os guardas. De 12 a 65 anos, com atestado médico. Não há sinal de celular na trilha.'),
       ('Um dia em Tsitsikamma', 'Ponte, cachoeira e caiaque', 'A trilha da ponte suspensa tem 2 km, cerca de 1 hora. As três pontes foram refeitas em 2026 e já abriram. A cachoeira, no início da Otter Trail, são 6 km de ida e volta, umas 3 horas, sobre pedras. O caiaque pelo cânion dura umas 2 horas; a empresa não publica o preço.'),
       ('Caminhada', 'Robberg, em Plettenberg Bay', 'Uma península com focas embaixo do caminho. Há voltas de 2,1, 5,5 e 9,2 km. A maior leva 4 horas e cansa. Custa 80 rands por adulto e 60 por criança, abre das 7h às 18h. Fuja da beira com vento forte. O mar tem corrente.'),
       ('Lagoas e mirantes', 'Wilderness e Knysna', 'Em Wilderness, a trilha do martim-pescador gigante tem 7 km e cruza o rio Touw numa balsa. Em Knysna, suba ao mirante dos Heads, dois penhascos de arenito que guardam a entrada estreita da lagoa.'),
       ('Com mais tempo', 'Baleias, bungee e cavernas', 'De junho a novembro há baleias-francas e jubartes na baía de Plettenberg: barco por 900 a 1.500 rands. O bungee de Bloukrans custa de 1.200 a 2.100, a partir de 14 anos. As Cango Caves ficam a 29 km de Oudtshoorn, num desvio de 160 km: 225 a 355 rands.')],
 map_p='O mapa mostra Storms River, no fim da rota, Knysna, no meio, e Pinnacle Point, junto a Mossel Bay, no começo. Posições aproximadas.',
 map_alt='Mapa da costa sul da África do Sul com Storms River, Knysna e Pinnacle Point',
 when=['Chove em todos os meses. De fevereiro a abril a máxima fica entre 23 e 25 °C, e o mar, entre 20 e 22 °C. Outubro e novembro são bons para andar, e em geral ainda há baleias. Em dezembro e janeiro tudo lota, e a hospedagem sobe de 40 a 60%: reserve com 4 a 6 meses.',
       'De julho a setembro faz mais frio, com mínima de uns 11 °C, e agosto e setembro são os meses de mais chuva. É quando a estrada está mais vazia. Em qualquer época, olhe a previsão: duas tempestades fortes vieram em maio e junho de 2026, fora da época mais molhada.'],
 get_p='Alugue o carro no aeroporto. Aqui se dirige do lado esquerdo.',
 get=[('Pelo meio', 'O aeroporto de George (GRJ) fica a uns 70 km de Knysna e tem voos de Joanesburgo e locadoras. É o melhor para quem tem poucos dias.'),
      ('De ponta a ponta', 'Da Cidade do Cabo a Mossel Bay são 387 km. No outro lado, o aeroporto de Gqeberha, a antiga Port Elizabeth, fica a 195 km de Tsitsikamma. Pegar o carro numa ponta e deixar na outra custa de 1.500 a 2.500 rands a mais.'),
      ('Entre as paradas', 'De Mossel Bay a George, 54 km. A Wilderness, mais 10. A Knysna, mais 47. A Plettenberg Bay, mais 34. A Storms River, mais 67. Há um só pedágio, o de Tsitsikamma, de uns 73 rands. Quem termina a Otter Trail em Nature’s Valley precisa combinar a volta antes.')],
 cost=['Conte 1.000 a 1.500 rands por pessoa por dia no modo simples e 2.500 a 4.500 no médio, dividindo carro e quarto. O carro pequeno sai por 350 a 800 por dia. Entradas do SANParks por dia, para adulto estrangeiro, de 1º de novembro de 2026 a 31 de outubro de 2027: Storms River 422, Wilderness 270, Knysna 254 e Nature’s Valley 190. Criança de 2 a 11 anos paga metade. O preço da Otter Trail, 2.411 rands, vem de um guia independente. Confirme no SANParks, e pergunte se a entrada do parque é cobrada à parte.',
       'Brasileiros, americanos, britânicos, franceses, espanhóis e portugueses não precisam de visto para até 90 dias. O passaporte deve valer 30 dias além da saída e ter 2 páginas em branco. A autorização eletrônica ETA, de 500 rands, é opcional para quem é isento, e em novembro de 2026 o Brasil não estava na lista dela. Quem chega do Brasil precisa do certificado de febre amarela, com vacina 10 dias antes. Menores de 18: leve a certidão de nascimento e, se faltar um dos pais, a autorização assinada. Confirme com a imigração antes de comprar a passagem.'],
 safe=['Os Estados Unidos põem a África do Sul no nível 2, cautela maior, por crime, terrorismo, agitação social e sequestro (27 de maio de 2025). O Reino Unido não desaconselha nenhuma área. A página, atualizada em 16 de dezembro de 2026, fala de muito crime, com roubo de carro e quebra de vidro. Dirija só de dia, com portas travadas e nada à vista. À noite há também animais e carros parados na pista.',
       'Não ande sozinho nas trilhas: o Reino Unido sugere grupos de quatro. Um casal de turistas já foi assaltado numa trilha de Wilderness. Guarde câmera e celular, saia cedo e avise alguém. Em emergência, ligue 112 do celular; polícia, 10111; ambulância, 10177. Resgate no mar: 087 094 9774.',
       'Muita gente se afoga todo ano por causa das correntes. Nade só entre as bandeiras, em praia com salva-vidas. Tubarões existem: em 2022 duas pessoas morreram em Plettenberg Bay em três meses. Desde então há vigias todo dia em cinco praias. Pergunte pela bandeira antes de entrar.',
       'Em maio e junho de 2026 as chuvas alagaram a região, com dois mortos por queda de árvores, e a Otter Trail foi fechada. Em 23 de dezembro não havia aviso de fechamento dela no site do parque. No verão o risco é o fogo: em 2017 ele matou sete pessoas e destruiu 500 casas em Knysna. O distrito prevê mais risco neste verão. Os cortes programados de luz estavam parados havia 581 dias em 21 de dezembro.'],
 nature=['Tsitsikamma é um nome khoisan, traduzido como “lugar de muita água”. A mata daqui tem árvores de yellowwood, e no alto das montanhas cresce o fynbos. A trilha leva o nome da lontra-do-cabo, que vive ali e quase ninguém vê.',
         'Manadas de elefantes andavam por estas florestas. Hoje resta uma fêmea na mata de Knysna, que foge das pessoas. Se achar pegadas, não siga: quando alguém vai atrás dela, o estresse sobe. O estuário de Knysna está em primeiro lugar em importância para a conservação no país.'],
 hist=['Em Pinnacle Point, perto de Mossel Bay, gente como nós viveu em cavernas de frente para o mar desde uns 165 mil anos atrás. Ali se acharam sinais antigos do uso de mariscos, de tinta ocre e de pedra aquecida para fazer ferramentas. A UNESCO reconheceu o lugar em 2024. A visita é guiada, com hora marcada.',
       'Os san caçavam e colhiam nesta costa. Há cerca de 2.000 anos chegaram os khoekhoe, com rebanhos. Deixaram pinturas e montes de conchas. Os holandeses fundaram o Cabo em 1652, e as florestas daqui viraram madeira para casas, carroças e barcos. O corte por lenhadores só acabou em 1939. O parque de Tsitsikamma nasceu em 1964 e hoje faz parte do Garden Route National Park.'],
 tl=[('Há 165 mil anos', 'Gente vive nas cavernas de Pinnacle Point.'), ('1869', 'O Grande Incêndio vai de Humansdorp a Riversdale.'),
     ('1964', 'É criado o parque nacional de Tsitsikamma.'), ('2009', 'Tsitsikamma e Wilderness se juntam no Garden Route National Park.')],
 src=_src('pt'),
)
D['en'] = dict(
 name='Garden Route and Otter Trail — coast, forest and trails in South Africa',
 headline='Garden Route: the driving itinerary and how to get a place on the Otter Trail',
 kick='Road trip and trails · South Africa',
 resumo='A stretch of coast to drive, from Mossel Bay to Storms River, in 5 to 7 days. You need no booking, but in December and January hotels fill up. The 5-day Otter Trail is different: 12 people a day, booked up to 12 months ahead. Go from February to April, or in October and November.',
 seo_t='Garden Route and Otter Trail: itinerary, booking, cost | WAS',
 seo_d='Garden Route: driving itinerary and distances, Otter Trail booking, Storms River bridge, Robberg, whales, bungee, 2026/27 prices, visas and safety.',
 cats='Road trip, Trails, Beach',
 lead='The boardwalk goes into the forest and the sound of the sea grows louder. One bend, and the trees end. Below, the Storms River comes out of a cut in the rock and runs straight into the waves. The bridge sways a little when you step on it. Halfway across, the wind brings salt water to your face.',
 alt='Mouth of the Storms River, with a beach of round pebbles in front, a large smooth rock on the right, a suspension bridge over rough water and a forested slope behind',
 cap='The mouth of the Storms River, with the suspension bridge behind.',
 intro=['The Garden Route runs from Mossel Bay to Storms River, in the south of the country, between the sea and the mountains. On the N2 road it is just over 210 km. With the detours, guides speak of 300. Four days cover the basics; with 5 to 7 you can take your time. You can go on your own, and a car is the best way.',
        'The Otter Trail is something else: 5 days on foot along the Tsitsikamma coast, 42 to 45 km, sleeping in huts. Booking opens 12 months ahead and goes fast, on the SANParks website or by phone. If you miss out, you can walk just the first part, to the waterfall, in a day. Or watch for cancellations: places for two turn up more often than for a group.'],
 facts=[('Where', 'south coast of South Africa, Mossel Bay to Storms River'), ('Entry at Storms River', '422 rand per foreign adult, until Oct 2027'), ('Otter Trail', '2,411 rand, 12 months ahead'),
        ('How many days', '5 to 7, by car'), ('Season', 'February to April, October and November'), ('Malaria', 'low or no risk')],
 stats=[('212 km', 'from Mossel Bay to Storms River, on the N2'), ('12', 'people start the Otter Trail each day'), ('216 m', 'is the height of the Bloukrans bungee'), ('77 m', 'is the length of the Storms River bridge')],
 todo_p='Prices in rand, seen in November and December 2026. The route runs from west to east.',
 todo=[('5 days on foot', 'Otter Trail', 'Day 4 is the hardest: 10 km to the Bloukrans River, which you cross at low tide, wading or swimming. Check the tide table and get there early. If the water is above your waist, take exit E6 and wait for the rangers. Ages 12 to 65, with a medical form. There is no phone signal on the trail.'),
       ('A day in Tsitsikamma', 'Bridge, waterfall and kayak', 'The suspension bridge walk is 2 km, about 1 hour. The three bridges were rebuilt in 2026 and are open. The waterfall, at the start of the Otter Trail, is 6 km there and back, about 3 hours, over rocks. Kayaking up the gorge takes about 2 hours; the company does not publish its price.'),
       ('A walk', 'Robberg, in Plettenberg Bay', 'A peninsula with seals below the path. There are loops of 2.1, 5.5 and 9.2 km. The longest takes 4 hours and is tiring. It costs 80 rand per adult and 60 per child, and opens from 7am to 6pm. Keep off the edge in strong wind. The sea has currents.'),
       ('Lakes and viewpoints', 'Wilderness and Knysna', 'In Wilderness, the Giant Kingfisher trail is 7 km and crosses the Touw River on a pontoon. In Knysna, go up to the viewpoint at the Heads, two sandstone cliffs that guard the lagoon’s narrow entrance.'),
       ('With more time', 'Whales, bungee and caves', 'From June to November there are southern right and humpback whales in Plettenberg Bay: boats cost 900 to 1,500 rand. The Bloukrans bungee costs 1,200 to 2,100, from age 14. The Cango Caves are 29 km from Oudtshoorn, on a 160 km detour: 225 to 355 rand.')],
 map_p='The map shows Storms River, at the end of the route, Knysna, in the middle, and Pinnacle Point, beside Mossel Bay, at the start. Positions are approximate.',
 map_alt='Map of the south coast of South Africa with Storms River, Knysna and Pinnacle Point',
 when=['It rains in every month. From February to April highs are between 23 and 25 °C, and the sea between 20 and 22 °C. October and November are good for walking, and there are usually still whales. In December and January everything fills up, and rooms cost 40 to 60% more: book 4 to 6 months ahead.',
       'From July to September it is colder, with lows of about 11 °C, and August and September are the wettest months. That is when the road is emptiest. At any time, check the forecast: two big storms came in May and June 2026, outside the wettest season.'],
 get_p='Hire the car at the airport. People drive on the left here.',
 get=[('From the middle', 'George airport (GRJ) is about 70 km from Knysna and has flights from Johannesburg and car hire desks. It is the best choice if you have few days.'),
      ('End to end', 'From Cape Town to Mossel Bay it is 387 km. At the other end, the airport at Gqeberha, formerly Port Elizabeth, is 195 km from Tsitsikamma. Picking up the car at one end and leaving it at the other costs 1,500 to 2,500 rand more.'),
      ('Between stops', 'From Mossel Bay to George, 54 km. To Wilderness, 10 more. To Knysna, 47 more. To Plettenberg Bay, 34 more. To Storms River, 67 more. There is one toll, at Tsitsikamma, about 73 rand. If you finish the Otter Trail at Nature’s Valley, arrange your ride back beforehand.')],
 cost=['Allow 1,000 to 1,500 rand per person per day on a simple trip and 2,500 to 4,500 in the middle, sharing car and room. A small car costs 350 to 800 a day. SANParks daily entry for foreign adults, from 1 November 2026 to 31 October 2027: Storms River 422, Wilderness 270, Knysna 254 and Nature’s Valley 190. Children aged 2 to 11 pay half. The Otter Trail price, 2,411 rand, comes from an independent guide. Confirm with SANParks, and ask whether park entry is charged on top.',
       'British, American, Brazilian, French, Spanish and Portuguese visitors need no visa for up to 90 days. Your passport must be valid for 30 days after you leave and have 2 blank pages. The ETA, an electronic permit costing 500 rand, is optional if you are visa-exempt, and in November 2026 Brazil was not on its list. Anyone arriving from Brazil needs a yellow fever certificate, with the jab 10 days before. Under-18s: carry the birth certificate and, if a parent is missing, signed consent. Confirm with immigration before you buy a ticket.'],
 safe=['The United States puts South Africa at level 2, increased caution, because of crime, terrorism, unrest and kidnapping (27 May 2025). The United Kingdom does not advise against any area. Its page, updated on 16 December 2026, describes a lot of crime, with carjacking and smash-and-grab. Drive only by day, with doors locked and nothing on show. At night there are also animals and broken-down cars on the road.',
       'Do not walk the trails alone: the United Kingdom suggests groups of four. A tourist couple has already been robbed on a Wilderness trail. Put away your camera and phone, start early and tell someone. In an emergency, call 112 from a mobile; police, 10111; ambulance, 10177. Sea rescue: 087 094 9774.',
       'Many people drown every year because of the currents. Swim only between the flags, on a beach with lifeguards. There are sharks: in 2022 two people died in Plettenberg Bay within three months. Since then there have been daily spotters on five beaches. Ask about the flag before you go in.',
       'In May and June 2026 rain flooded the region, two people were killed by falling trees, and the Otter Trail was closed. On 23 December the park website showed no closure notice for it. In summer the risk is fire: in 2017 it killed seven people and destroyed 500 houses in Knysna. The district expects a higher risk this summer. Scheduled power cuts had been on hold for 581 days on 21 December.'],
 nature=['Tsitsikamma is a Khoisan name, translated as “place of much water”. The forest here has yellowwood trees, and up in the mountains grows the shrubland called fynbos. The trail is named after the Cape clawless otter, which lives here and is hardly ever seen.',
         'Herds of elephants once walked these forests. Today one female is left in the Knysna forest, and she avoids people. If you find tracks, do not follow them: when someone goes after her, her stress rises. The Knysna estuary ranks first in the country for overall conservation importance.'],
 hist=['At Pinnacle Point, near Mossel Bay, people like us lived in caves facing the sea from about 165,000 years ago. Early signs of eating shellfish, using ochre pigment and heating stone to make tools were found there. UNESCO recognised the site in 2024. Visits are guided and by appointment.',
       'The San hunted and gathered on this coast. About 2,000 years ago the Khoekhoe arrived, with herds. They left rock art and shell middens. The Dutch founded the Cape in 1652, and the forests here became timber for houses, wagons and boats. Woodcutters only stopped in 1939. The Tsitsikamma park was created in 1964 and is now part of Garden Route National Park.'],
 tl=[('165,000 years ago', 'People live in the caves of Pinnacle Point.'), ('1869', 'The Great Fire runs from Humansdorp to Riversdale.'),
     ('1964', 'Tsitsikamma National Park is created.'), ('2009', 'Tsitsikamma and Wilderness join to form Garden Route National Park.')],
 src=_src('en'),
)
D['es'] = dict(
 name='Garden Route y Otter Trail — costa, bosque y senderos en Sudáfrica',
 headline='Garden Route: la ruta en coche y cómo conseguir plaza en el Otter Trail',
 kick='Carretera y senderos · Sudáfrica',
 resumo='Un tramo de costa para hacer en coche, de Mossel Bay a Storms River, en 5 a 7 días. No exige reserva, pero en diciembre y enero los hoteles se llenan. El Otter Trail, de 5 días, admite 12 personas al día y se reserva hasta 12 meses antes. Ve de febrero a abril, o en octubre y noviembre.',
 seo_t='Garden Route y Otter Trail: ruta, reserva y precio | WAS',
 seo_d='Garden Route: ruta en coche y distancias, reserva del Otter Trail, puente de Storms River, Robberg, ballenas, bungee, precios 2026/27 y seguridad.',
 cats='Carretera, Senderos, Playa',
 lead='La pasarela de madera entra en el bosque y el ruido del mar se oye cada vez más. Una curva, y se acaban los árboles. Abajo, el río Storms sale de un corte en la roca y choca con las olas. El puente se mueve un poco cuando lo pisas. En el medio, el viento te trae agua salada a la cara.',
 alt='Desembocadura del río Storms, con una playa de cantos redondos delante, una roca grande y lisa a la derecha, un puente colgante sobre el agua agitada y una ladera con bosque detrás',
 cap='La desembocadura del río Storms, con el puente colgante al fondo.',
 intro=['La Garden Route va de Mossel Bay a Storms River, en el sur del país, entre el mar y las montañas. Por la carretera N2 son poco más de 210 km. Con los desvíos, las guías hablan de 300. Cuatro días dan para lo básico; con 5 a 7 vas sin prisa. Puedes ir por tu cuenta, y el coche es la mejor forma.',
        'El Otter Trail es otra cosa: 5 días a pie por la costa de Tsitsikamma, de 42 a 45 km, durmiendo en cabañas. La reserva abre con 12 meses y se agota pronto, en la web o el teléfono de SANParks. Si no la consigues, puedes andar solo el primer tramo, hasta la cascada, en un día. O mirar las cancelaciones: para dos personas salen más plazas que para un grupo.'],
 facts=[('Dónde', 'costa sur de Sudáfrica, de Mossel Bay a Storms River'), ('Entrada en Storms River', '422 rands por adulto extranjero, hasta oct. 2027'), ('Otter Trail', '2.411 rands, con 12 meses de antelación'),
        ('Cuántos días', '5 a 7, en coche'), ('Temporada', 'febrero a abril, octubre y noviembre'), ('Malaria', 'riesgo bajo o nulo')],
 stats=[('212 km', 'de Mossel Bay a Storms River, por la N2'), ('12', 'personas empiezan el Otter Trail cada día'), ('216 m', 'de altura tiene el bungee de Bloukrans'), ('77 m', 'de largo tiene el puente de Storms River')],
 todo_p='Precios en rands, vistos entre noviembre y diciembre de 2026. La ruta va de oeste a este.',
 todo=[('5 días a pie', 'Otter Trail', 'El 4.º día es el más duro: 10 km hasta el río Bloukrans, que se cruza con marea baja, a pie o nadando. Mira la tabla de mareas y llega antes. Si el agua pasa de la cintura, usa la salida E6 y espera a los guardas. De 12 a 65 años, con certificado médico. No hay cobertura en el sendero.'),
       ('Un día en Tsitsikamma', 'Puente, cascada y kayak', 'El camino del puente colgante tiene 2 km, cerca de 1 hora. Los tres puentes se rehicieron en 2026 y ya están abiertos. La cascada, al inicio del Otter Trail, son 6 km ida y vuelta, unas 3 horas, sobre rocas. El kayak por el cañón dura unas 2 horas; la empresa no publica el precio.'),
       ('Caminata', 'Robberg, en Plettenberg Bay', 'Una península con focas debajo del camino. Hay vueltas de 2,1, 5,5 y 9,2 km. La mayor lleva 4 horas y cansa. Cuesta 80 rands por adulto y 60 por niño, abre de 7 h a 18 h. Aléjate del borde con viento fuerte. El mar tiene corriente.'),
       ('Lagunas y miradores', 'Wilderness y Knysna', 'En Wilderness, el sendero del martín pescador gigante tiene 7 km y cruza el río Touw en una balsa. En Knysna, sube al mirador de los Heads, dos acantilados de arenisca que guardan la entrada estrecha de la laguna.'),
       ('Con más tiempo', 'Ballenas, bungee y cuevas', 'De junio a noviembre hay ballenas francas y jorobadas en la bahía de Plettenberg: barco por 900 a 1.500 rands. El bungee de Bloukrans cuesta de 1.200 a 2.100, desde los 14 años. Las Cango Caves están a 29 km de Oudtshoorn, en un desvío de 160 km: 225 a 355 rands.')],
 map_p='El mapa muestra Storms River, al final de la ruta, Knysna, en el medio, y Pinnacle Point, junto a Mossel Bay, al principio. Posiciones aproximadas.',
 map_alt='Mapa de la costa sur de Sudáfrica con Storms River, Knysna y Pinnacle Point',
 when=['Llueve en todos los meses. De febrero a abril la máxima está entre 23 y 25 °C, y el mar, entre 20 y 22 °C. Octubre y noviembre son buenos para andar, y en general aún hay ballenas. En diciembre y enero todo se llena, y el alojamiento sube de 40 a 60%: reserva con 4 a 6 meses.',
       'De julio a septiembre hace más frío, con mínima de unos 11 °C, y agosto y septiembre son los meses de más lluvia. Es cuando la carretera está más vacía. En cualquier época, mira el pronóstico: dos temporales fuertes llegaron en mayo y junio de 2026, fuera de la época más húmeda.'],
 get_p='Alquila el coche en el aeropuerto. Aquí se conduce por la izquierda.',
 get=[('Por el medio', 'El aeropuerto de George (GRJ) está a unos 70 km de Knysna y tiene vuelos desde Johannesburgo y alquiler de coches. Es lo mejor si tienes pocos días.'),
      ('De punta a punta', 'De Ciudad del Cabo a Mossel Bay son 387 km. Al otro lado, el aeropuerto de Gqeberha, la antigua Port Elizabeth, está a 195 km de Tsitsikamma. Recoger el coche en una punta y dejarlo en la otra cuesta de 1.500 a 2.500 rands más.'),
      ('Entre paradas', 'De Mossel Bay a George, 54 km. A Wilderness, 10 más. A Knysna, 47 más. A Plettenberg Bay, 34 más. A Storms River, 67 más. Hay un solo peaje, el de Tsitsikamma, de unos 73 rands. Si terminas el Otter Trail en Nature’s Valley, acuerda antes la vuelta.')],
 cost=['Cuenta de 1.000 a 1.500 rands por persona al día en plan sencillo y de 2.500 a 4.500 en el medio, compartiendo coche y habitación. Un coche pequeño sale por 350 a 800 al día. Entradas diarias de SANParks para adulto extranjero, del 1 de noviembre de 2026 al 31 de octubre de 2027: Storms River 422, Wilderness 270, Knysna 254 y Nature’s Valley 190. Los niños de 2 a 11 años pagan la mitad. El precio del Otter Trail, 2.411 rands, viene de una guía independiente. Confírmalo con SANParks, y pregunta si la entrada al parque se cobra aparte.',
       'Españoles, brasileños, estadounidenses, británicos, franceses y portugueses no necesitan visado para hasta 90 días. El pasaporte debe valer 30 días después de la salida y tener 2 páginas en blanco. La autorización electrónica ETA, de 500 rands, es opcional para quien está exento, y en noviembre de 2026 Brasil no estaba en su lista. Quien llega de Brasil necesita el certificado de fiebre amarilla, con la vacuna 10 días antes. Menores de 18: lleva la partida de nacimiento y, si falta uno de los padres, la autorización firmada. Confírmalo con inmigración antes de comprar el billete.'],
 safe=['Estados Unidos pone a Sudáfrica en el nivel 2, mayor precaución, por crimen, terrorismo, disturbios y secuestro (27 de mayo de 2025). El Reino Unido no desaconseja ninguna zona. Su página, actualizada el 16 de diciembre de 2026, habla de mucha delincuencia, con robo de coches y rotura de ventanillas. Conduce solo de día, con las puertas cerradas y nada a la vista. De noche hay también animales y coches parados en la vía.',
       'No andes solo por los senderos: el Reino Unido sugiere grupos de cuatro. A una pareja de turistas ya la robaron en un sendero de Wilderness. Guarda la cámara y el móvil, sal temprano y avisa a alguien. En una emergencia, llama al 112 desde el móvil; policía, 10111; ambulancia, 10177. Rescate en el mar: 087 094 9774.',
       'Mucha gente se ahoga cada año por las corrientes. Nada solo entre las banderas, en playas con socorrista. Hay tiburones: en 2022 murieron dos personas en Plettenberg Bay en tres meses. Desde entonces hay vigías a diario en cinco playas. Pregunta por la bandera antes de entrar.',
       'En mayo y junio de 2026 las lluvias inundaron la región, con dos muertos por caída de árboles, y el Otter Trail se cerró. El 23 de diciembre la web del parque no mostraba aviso de cierre del sendero. En verano el riesgo es el fuego: en 2017 mató a siete personas y destruyó 500 casas en Knysna. El distrito prevé más riesgo este verano. Los cortes programados de luz llevaban 581 días parados el 21 de diciembre.'],
 nature=['Tsitsikamma es un nombre khoisan, traducido como «lugar de mucha agua». El bosque de aquí tiene árboles de yellowwood, y en lo alto de las montañas crece el fynbos. El sendero lleva el nombre de la nutria de El Cabo, que vive allí y casi nadie ve.',
         'Manadas de elefantes andaban por estos bosques. Hoy queda una hembra en el bosque de Knysna, que huye de la gente. Si encuentras huellas, no las sigas: cuando alguien va detrás de ella, le sube el estrés. El estuario de Knysna ocupa el primer lugar en importancia para la conservación en el país.'],
 hist=['En Pinnacle Point, cerca de Mossel Bay, gente como nosotros vivió en cuevas frente al mar desde hace unos 165.000 años. Allí se hallaron señales antiguas del consumo de mariscos, del uso de ocre y de piedra calentada para hacer herramientas. La UNESCO reconoció el lugar en 2024. La visita es guiada y con cita.',
       'Los san cazaban y recolectaban en esta costa. Hace unos 2.000 años llegaron los khoekhoe, con rebaños. Dejaron pinturas y montones de conchas. Los holandeses fundaron El Cabo en 1652, y los bosques de aquí se volvieron madera para casas, carros y barcos. La tala de los leñadores solo acabó en 1939. El parque de Tsitsikamma nació en 1964 y hoy forma parte del Garden Route National Park.'],
 tl=[('Hace 165.000 años', 'Hay gente viviendo en las cuevas de Pinnacle Point.'), ('1869', 'El Gran Incendio va de Humansdorp a Riversdale.'),
     ('1964', 'Se crea el parque nacional de Tsitsikamma.'), ('2009', 'Tsitsikamma y Wilderness se unen en el Garden Route National Park.')],
 src=_src('es'),
)
D['fr'] = dict(
 name='Garden Route et Otter Trail — côte, forêt et sentiers en Afrique du Sud',
 headline='Garden Route : l’itinéraire en voiture et comment avoir une place sur l’Otter Trail',
 kick='Route et sentiers · Afrique du Sud',
 resumo='Un bout de côte à faire en voiture, de Mossel Bay à Storms River, en 5 à 7 jours. Pas de réservation, mais les hôtels se remplissent en décembre et janvier. L’Otter Trail, 5 jours, prend 12 personnes par jour et se réserve jusqu’à 12 mois avant. Partez de février à avril, ou en octobre-novembre.',
 seo_t='Garden Route et Otter Trail : itinéraire, prix | WAS',
 seo_d='Garden Route : itinéraire et distances, réservation de l’Otter Trail, pont de Storms River, Robberg, baleines, saut à l’élastique, prix 2026/27, sécurité.',
 cats='Route, Randonnée, Plage',
 lead='La passerelle en bois entre dans la forêt et le bruit de la mer grandit. Un virage, et les arbres s’arrêtent. En bas, la rivière Storms sort d’une entaille dans la roche et se jette droit dans les vagues. Le pont bouge un peu sous vos pas. Au milieu, le vent vous envoie de l’eau salée au visage.',
 alt='Embouchure de la rivière Storms, avec une plage de galets ronds devant, un grand rocher lisse à droite, un pont suspendu au-dessus de l’eau agitée et une pente boisée derrière',
 cap='L’embouchure de la rivière Storms, avec le pont suspendu au fond.',
 intro=['La Garden Route va de Mossel Bay à Storms River, dans le sud du pays, entre la mer et les montagnes. Par la route N2, il y a un peu plus de 210 km. Avec les détours, les guides parlent de 300. Quatre jours suffisent pour l’essentiel ; avec 5 à 7, vous roulez sans vous presser. Vous pouvez y aller par vous-même, et la voiture est le meilleur moyen.',
        'L’Otter Trail est autre chose : 5 jours à pied sur la côte de Tsitsikamma, 42 à 45 km, avec des nuits en cabane. La réservation ouvre 12 mois avant et part vite, sur le site ou au téléphone de SANParks. Sans place, vous pouvez marcher le premier tronçon seulement, jusqu’à la cascade, en une journée. Ou guetter les annulations : il se libère plus souvent des places pour deux que pour un groupe.'],
 facts=[('Où', 'côte sud de l’Afrique du Sud, de Mossel Bay à Storms River'), ('Entrée à Storms River', '422 rands par adulte étranger, jusqu’en oct. 2027'), ('Otter Trail', '2 411 rands, 12 mois à l’avance'),
        ('Combien de jours', '5 à 7, en voiture'), ('Saison', 'février à avril, octobre et novembre'), ('Paludisme', 'risque faible ou nul')],
 stats=[('212 km', 'de Mossel Bay à Storms River, par la N2'), ('12', 'personnes partent chaque jour sur l’Otter Trail'), ('216 m', 'de haut pour le saut de Bloukrans'), ('77 m', 'de long pour le pont de Storms River')],
 todo_p='Prix en rands, relevés en novembre et décembre 2026. L’itinéraire va d’ouest en est.',
 todo=[('5 jours à pied', 'Otter Trail', 'Le 4e jour est le plus dur : 10 km jusqu’à la rivière Bloukrans, que l’on traverse à marée basse, à pied ou à la nage. Regardez le tableau des marées et arrivez en avance. Si l’eau dépasse la taille, prenez la sortie E6 et attendez les gardes. De 12 à 65 ans, avec un formulaire médical. Il n’y a pas de réseau sur le sentier.'),
       ('Un jour à Tsitsikamma', 'Pont, cascade et kayak', 'Le sentier du pont suspendu fait 2 km, environ 1 heure. Les trois ponts ont été refaits en 2026 et sont ouverts. La cascade, au début de l’Otter Trail, c’est 6 km aller-retour, environ 3 heures, sur des rochers. Le kayak dans la gorge dure environ 2 heures ; l’entreprise ne publie pas son prix.'),
       ('Marche', 'Robberg, à Plettenberg Bay', 'Une péninsule avec des otaries en contrebas du chemin. Il y a des boucles de 2,1, 5,5 et 9,2 km. La plus longue prend 4 heures et fatigue. Comptez 80 rands par adulte et 60 par enfant, de 7 h à 18 h. Restez loin du bord par vent fort. La mer a des courants.'),
       ('Lagunes et belvédères', 'Wilderness et Knysna', 'À Wilderness, le sentier du martin-pêcheur géant fait 7 km et traverse la rivière Touw sur un ponton. À Knysna, montez au belvédère des Heads, deux falaises de grès qui gardent l’entrée étroite de la lagune.'),
       ('Avec plus de temps', 'Baleines, saut et grottes', 'De juin à novembre, il y a des baleines franches et des baleines à bosse dans la baie de Plettenberg : bateau de 900 à 1 500 rands. Le saut de Bloukrans coûte 1 200 à 2 100, dès 14 ans. Les Cango Caves sont à 29 km d’Oudtshoorn, sur un détour de 160 km : 225 à 355 rands.')],
 map_p='La carte montre Storms River, au bout de la route, Knysna, au milieu, et Pinnacle Point, près de Mossel Bay, au début. Positions approximatives.',
 map_alt='Carte de la côte sud de l’Afrique du Sud avec Storms River, Knysna et Pinnacle Point',
 when=['Il pleut tous les mois. De février à avril, les maximales vont de 23 à 25 °C, et la mer de 20 à 22 °C. Octobre et novembre sont bons pour marcher, et il y a en général encore des baleines. En décembre et janvier tout est plein, et les chambres coûtent 40 à 60 % de plus : réservez 4 à 6 mois avant.',
       'De juillet à septembre, il fait plus froid, avec des minimales d’environ 11 °C, et août et septembre sont les mois les plus pluvieux. C’est là que la route est la plus vide. En toute saison, regardez la météo : deux grosses tempêtes sont venues en mai et juin 2026, hors de la période la plus humide.'],
 get_p='Louez la voiture à l’aéroport. Ici, on roule à gauche.',
 get=[('Par le milieu', 'L’aéroport de George (GRJ) est à environ 70 km de Knysna et a des vols depuis Johannesburg et des loueurs. C’est le meilleur choix si vous avez peu de jours.'),
      ('D’un bout à l’autre', 'Du Cap à Mossel Bay, il y a 387 km. De l’autre côté, l’aéroport de Gqeberha, l’ancienne Port Elizabeth, est à 195 km de Tsitsikamma. Prendre la voiture d’un côté et la rendre de l’autre coûte 1 500 à 2 500 rands de plus.'),
      ('Entre les étapes', 'De Mossel Bay à George, 54 km. À Wilderness, 10 de plus. À Knysna, 47 de plus. À Plettenberg Bay, 34 de plus. À Storms River, 67 de plus. Il y a un seul péage, celui de Tsitsikamma, environ 73 rands. Si vous finissez l’Otter Trail à Nature’s Valley, organisez le retour avant.')],
 cost=['Comptez 1 000 à 1 500 rands par personne et par jour en version simple et 2 500 à 4 500 en gamme moyenne, en partageant voiture et chambre. Une petite voiture revient à 350 à 800 par jour. Entrées SANParks par jour, pour un adulte étranger, du 1er novembre 2026 au 31 octobre 2027 : Storms River 422, Wilderness 270, Knysna 254 et Nature’s Valley 190. Les enfants de 2 à 11 ans paient moitié prix. Le prix de l’Otter Trail, 2 411 rands, vient d’un guide indépendant. Vérifiez auprès de SANParks, et demandez si l’entrée du parc est en plus.',
       'Français, Brésiliens, Américains, Britanniques, Espagnols et Portugais n’ont pas besoin de visa pour 90 jours au plus. Le passeport doit être valable 30 jours après la sortie et avoir 2 pages vierges. L’autorisation électronique ETA, à 500 rands, est facultative si vous êtes exempté, et en novembre 2026 le Brésil n’était pas sur sa liste. Qui arrive du Brésil doit avoir le certificat de fièvre jaune, avec un vaccin fait 10 jours avant. Moins de 18 ans : emportez l’acte de naissance et, si un parent est absent, son autorisation signée. Vérifiez auprès de l’immigration avant d’acheter le billet.'],
 safe=['Les États-Unis placent l’Afrique du Sud au niveau 2, prudence accrue, pour criminalité, terrorisme, troubles et enlèvement (27 mai 2025). Le Royaume-Uni ne déconseille aucune zone. Sa page, mise à jour le 16 décembre 2026, décrit une forte criminalité, avec vols de voiture et vitres brisées. Roulez seulement de jour, portes verrouillées et rien en vue. La nuit, il y a aussi des animaux et des voitures arrêtées sur la route.',
       'Ne marchez pas seul sur les sentiers : le Royaume-Uni conseille des groupes de quatre. Un couple de touristes a déjà été volé sur un sentier de Wilderness. Rangez appareil photo et téléphone, partez tôt et prévenez quelqu’un. En cas d’urgence, appelez le 112 depuis un portable ; police, 10111 ; ambulance, 10177. Secours en mer : 087 094 9774.',
       'Beaucoup de gens se noient chaque année à cause des courants. Nagez seulement entre les drapeaux, sur une plage surveillée. Il y a des requins : en 2022, deux personnes sont mortes à Plettenberg Bay en trois mois. Depuis, des guetteurs sont là chaque jour sur cinq plages. Demandez la couleur du drapeau avant d’entrer dans l’eau.',
       'En mai et juin 2026, les pluies ont inondé la région, avec deux morts dues à des chutes d’arbres, et l’Otter Trail a fermé. Le 23 décembre, le site du parc n’affichait aucun avis de fermeture du sentier. En été, le risque est le feu : en 2017, il a tué sept personnes et détruit 500 maisons à Knysna. Le district prévoit un risque plus fort cet été. Les coupures de courant programmées étaient suspendues depuis 581 jours le 21 décembre.'],
 nature=['Tsitsikamma est un nom khoïsan, traduit par « lieu de beaucoup d’eau ». La forêt d’ici a des arbres yellowwood, et en haut des montagnes pousse le fynbos. Le sentier porte le nom de la loutre à joues blanches du Cap, qui vit là et que presque personne ne voit.',
         'Des troupeaux d’éléphants parcouraient ces forêts. Il reste aujourd’hui une femelle dans la forêt de Knysna, qui évite les gens. Si vous trouvez des traces, ne les suivez pas : quand on la poursuit, son stress monte. L’estuaire de Knysna est classé premier du pays pour son importance dans la conservation.'],
 hist=['À Pinnacle Point, près de Mossel Bay, des gens comme nous ont vécu dans des grottes face à la mer il y a déjà environ 165 000 ans. On y a trouvé des signes anciens de consommation de coquillages, d’usage de l’ocre et de pierre chauffée pour faire des outils. L’UNESCO a reconnu le site en 2024. La visite est guidée et sur rendez-vous.',
       'Les San chassaient et cueillaient sur cette côte. Il y a environ 2 000 ans, les Khoekhoe sont arrivés avec des troupeaux. Ils ont laissé des peintures et des amas de coquillages. Les Hollandais ont fondé Le Cap en 1652, et les forêts d’ici sont devenues du bois pour les maisons, les chariots et les bateaux. La coupe par les bûcherons n’a cessé qu’en 1939. Le parc de Tsitsikamma est né en 1964 et fait partie aujourd’hui du Garden Route National Park.'],
 tl=[('Il y a 165 000 ans', 'Des gens vivent dans les grottes de Pinnacle Point.'), ('1869', 'Le Grand Incendie va de Humansdorp à Riversdale.'),
     ('1964', 'Le parc national de Tsitsikamma est créé.'), ('2009', 'Tsitsikamma et Wilderness se réunissent dans le Garden Route National Park.')],
 src=_src('fr'),
)
