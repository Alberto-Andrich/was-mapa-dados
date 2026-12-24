# Mont-Saint-Michel (França), conta 2, 23/12/2026. EUA nível 2 (21/10/2026: terrorismo e agitação social); Reino Unido não desaconselha (página de 18/12/2026). Abadia: preço de 2026 (13 e 16 euros); decreto de 13/12/2026 passa a gestão do CMN para o estabelecimento público do Monte, tarifa de 2027 não achada. Marés de 2027: Météo Consult (meses conferidos: jan. a abr. e ago. a out.); o livreto oficial de 2027 não foi achado. Monumento histórico: fontes dão 1862 ou 1874.
D = dict(
 data='2026-12-23', slug='mont-saint-michel', cc='FR', geo=(48.6360, -1.5110), key='Mont_St_Michel_in_the_afternoon-bb21072a',
 continente='8c4a3d02468585a110b74708155c59ae',
 photo_author='Lynx1211', photo_lic='CC BY-SA 4.0', photo_page='https://commons.wikimedia.org/wiki/File:Mont_St_Michel_in_the_afternoon.jpg',
 photo_file='Mont St Michel in the afternoon.jpg', icon='expedicao', explorers=[],
 sameAs=['https://en.wikipedia.org/wiki/Mont-Saint-Michel', 'https://whc.unesco.org/en/list/80/'],
 alt_names=['Mont-Saint-Michel', 'Mont Saint-Michel', 'Mont St Michel', 'Le Mont-Saint-Michel', 'Monte Saint-Michel', 'Monte São Miguel', 'Monte San Michel', 'Mont Saint Michel Abbey', 'Abbaye du Mont-Saint-Michel', 'Mont Tombe', 'La Merveille', 'Tombelaine', 'Baie du Mont-Saint-Michel', 'Pontorson', 'Genêts', 'Bec d’Andaine', 'Le Passeur', 'Grande Rue', 'La Mère Poulard'],
 mm={'k': 'D', 'c': [-1.5110, 48.6360, 'Mont-Saint-Michel'], 'bb': [-1.65, -1.33, 48.54, 48.72],
     'pts': [[-1.4863, 48.5715, 'Pontorson', 'poi'], [-1.4761, 48.6824, 'Genêts', 'poi']]},
 months=['lo', 'lo', 'mid', 'mid', 'hi', 'hi', 'mid', 'mid', 'hi', 'mid', 'lo', 'lo'],
 legend={'pt': ('Tempo ameno e dias longos, maio, jun. e set.', 'Fresco, mar., abr. e out., ou lotado, jul. e ago.', 'Frio e chuva, com pouca gente, nov. a fev.'),
         'en': ('Mild weather and long days, May, Jun and Sep', 'Cool, Mar, Apr and Oct, or packed, Jul and Aug', 'Cold and rain, few people, Nov to Feb'),
         'es': ('Tiempo suave y días largos, may., jun. y sept.', 'Fresco, mar., abr. y oct., o lleno, jul. y ago.', 'Frío y lluvia, con poca gente, nov. a feb.'),
         'fr': ('Temps doux et longues journées, mai, juin et sept.', 'Frais, mars, avr. et oct., ou bondé, juil. et août', 'Froid et pluie, peu de monde, nov. à févr.')},
)
def _s(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
SRC = [
 ('https://travel.state.gov/en/international-travel/travel-advisories/france.html', _s(
  'Departamento de Estado dos EUA: aviso da França, nível 2 (21/10/2026), consultado em 23/12/2026',
  'U.S. Department of State: France advisory, level 2 (21/10/2026), checked on 23/12/2026',
  'Departamento de Estado de EE. UU.: aviso de Francia, nivel 2 (21/10/2026), consultado el 23/12/2026',
  'Département d’État des États-Unis : avis pour la France, niveau 2 (21/10/2026), consulté le 23/12/2026')),
 ('https://visasnews.com/en/european-commission-now-plans-to-launch-etias-between-april-and-june-2027/', _s(
  'VisasNews: ETIAS previsto para o segundo trimestre de 2027 (21/12/2026)', 'VisasNews: ETIAS planned for the second quarter of 2027 (21/12/2026)', 'VisasNews: ETIAS previsto para el segundo trimestre de 2027 (21/12/2026)', 'VisasNews : ETIAS prévu au deuxième trimestre 2027 (21/12/2026)')),
 ('https://www.gov.uk/foreign-travel-advice/france', _s(
  'Governo do Reino Unido: conselhos para a França (18/12/2026), consultado em 23/12/2026',
  'UK Government: travel advice for France (18/12/2026), checked on 23/12/2026',
  'Gobierno del Reino Unido: consejos para Francia (18/12/2026), consultado el 23/12/2026',
  'Gouvernement du Royaume-Uni : conseils pour la France (18/12/2026), consulté le 23/12/2026')),
 ('https://www.gov.uk/foreign-travel-advice/france/entry-requirements', _s(
  'Governo do Reino Unido: regras de entrada na França', 'UK Government: entry requirements for France',
  'Gobierno del Reino Unido: requisitos de entrada en Francia', 'Gouvernement du Royaume-Uni : conditions d’entrée en France')),
 ('https://www.monuments-nationaux.fr/en/groups-tourism-professionals/what-is-advance-ticketing/rates-2026', _s(
  'Centre des monuments nationaux: preço da abadia em 2026', 'Centre des monuments nationaux: abbey price in 2026', 'Centre des monuments nationaux: precio de la abadía en 2026', 'Centre des monuments nationaux : tarif de l’abbaye en 2026')),
 ('https://www.lechotouristique.com/france/le-mont-saint-michel-ne-compte-plus-parmi-les-monuments-nationaux', _s(
  'L’Écho touristique: a abadia muda de gestor (13/12/2026)', 'L’Écho touristique: the abbey changes manager (13/12/2026)', 'L’Écho touristique: la abadía cambia de gestor (13/12/2026)', 'L’Écho touristique : l’abbaye change de gestionnaire (13/12/2026)')),
 ('https://www.letribunaldunet.fr/voyage/mont-saint-michel-quitte-monuments-nationaux-billet.html', _s(
  'Le Tribunal du Net: o que pode mudar no ingresso (15/12/2026)', 'Le Tribunal du Net: what may change with tickets (15/12/2026)', 'Le Tribunal du Net: qué puede cambiar en la entrada (15/12/2026)', 'Le Tribunal du Net : ce qui peut changer pour le billet (15/12/2026)')),
 ('https://www.ot-montsaintmichel.com/en/?p=137', _s(
  'Turismo do Mont-Saint-Michel: horário e fechamentos da abadia', 'Mont-Saint-Michel Tourist Office: abbey hours and closures', 'Turismo del Mont-Saint-Michel: horario y cierres de la abadía', 'Office de tourisme du Mont-Saint-Michel : horaires et fermetures de l’abbaye')),
 ('https://ot-montsaintmichel.com/en/?p=73', _s(
  'Turismo do Mont-Saint-Michel: reserva e última entrada', 'Mont-Saint-Michel Tourist Office: booking and last entry', 'Turismo del Mont-Saint-Michel: reserva y última entrada', 'Office de tourisme du Mont-Saint-Michel : réservation et dernière entrée')),
 ('https://www.ot-montsaintmichel.com/en/practical-information/faq-frequently-asked-questions/', _s(
  'Turismo do Mont-Saint-Michel: degraus, moradores, maré e acesso', 'Mont-Saint-Michel Tourist Office: steps, residents, tide and access', 'Turismo del Mont-Saint-Michel: escalones, vecinos, marea y acceso', 'Office de tourisme du Mont-Saint-Michel : marches, habitants, marée et accès')),
 ('https://www.ot-montsaintmichel.com/en/?p=138', _s(
  'Turismo do Mont-Saint-Michel: travessia da baía com guia', 'Mont-Saint-Michel Tourist Office: guided bay crossing', 'Turismo del Mont-Saint-Michel: travesía de la bahía con guía', 'Office de tourisme du Mont-Saint-Michel : traversée guidée de la baie')),
 ('https://decouvertebaie.com/wp-content/uploads/2026/03/2026_brochure_circuits_traversees_decouverte_baie.pdf', _s(
  'Découverte de la Baie: travessias, preços e temporada de 2026', 'Découverte de la Baie: crossings, prices and season in 2026', 'Découverte de la Baie: travesías, precios y temporada de 2026', 'Découverte de la Baie : traversées, tarifs et saison 2026')),
 ('https://montsaintmichel.gouv.fr/medias/information-tarifs-msm-2025-8701.pdf', _s(
  'Estabelecimento público do Monte: regras do estacionamento desde 2025', 'Mont-Saint-Michel public body: car park rules since 2025', 'Establecimiento público del Monte: reglas del aparcamiento desde 2025', 'Établissement public du Mont : règles du stationnement depuis 2025')),
 ('https://loudavymkrokem.cz/fr/?p=237164', _s(
  'Loudavým krokem: ingresso e estacionamento em 2026 (01/08/2026)', 'Loudavým krokem: ticket and parking in 2026 (01/08/2026)', 'Loudavým krokem: entrada y aparcamiento en 2026 (01/08/2026)', 'Loudavým krokem : billet et parking en 2026 (01/08/2026)')),
 ('https://www.voyageavecnous.fr/ou-dormir-au-mont-saint-michel/', _s(
  'Voyage avec nous: hotéis dentro dos muros e estacionamento (20/05/2026)', 'Voyage avec nous: hotels inside the walls and parking (20/05/2026)', 'Voyage avec nous: hoteles dentro de los muros y aparcamiento (20/05/2026)', 'Voyage avec nous : hôtels intra-muros et parking (20/05/2026)')),
 ('https://normandielovers.fr/hotels-sur-mont-saint-michel-intramuros/', _s(
  'Normandie Lovers: sete hotéis, malas e escadas', 'Normandie Lovers: seven hotels, luggage and stairs', 'Normandie Lovers: siete hoteles, maletas y escaleras', 'Normandie Lovers : sept hôtels, bagages et escaliers')),
 ('https://ulysse.com/news/mont-saint-michel-sature-surtourisme-2026', _s(
  'Ulysse: visitantes, multidão e melhores horas (11/05/2026)', 'Ulysse: visitors, crowds and best hours (11/05/2026)', 'Ulysse: visitantes, multitudes y mejores horas (11/05/2026)', 'Ulysse : visiteurs, affluence et meilleures heures (11/05/2026)')),
 ('https://marine.meteoconsult.fr/meteo-marine/horaires-des-marees/mont-saint-michel-948/septembre-2027', _s(
  'Météo Consult: marés de setembro de 2027', 'Météo Consult: tides in September 2027', 'Météo Consult: mareas de septiembre de 2027', 'Météo Consult : marées de septembre 2027')),
 ('https://marine.meteoconsult.fr/meteo-marine/horaires-des-marees/mont-saint-michel-948/fevrier-2027', _s(
  'Météo Consult: marés de fevereiro de 2027', 'Météo Consult: tides in February 2027', 'Météo Consult: mareas de febrero de 2027', 'Météo Consult : marées de février 2027')),
 ('https://marine.meteoconsult.fr/meteo-marine/horaires-des-marees/mont-saint-michel-948/mars-2027', _s(
  'Météo Consult: marés de março de 2027', 'Météo Consult: tides in March 2027', 'Météo Consult: mareas de marzo de 2027', 'Météo Consult : marées de mars 2027')),
 ('https://marine.meteoconsult.fr/meteo-marine/horaires-des-marees/mont-saint-michel-948/aout-2027', _s(
  'Météo Consult: marés de agosto de 2027', 'Météo Consult: tides in August 2027', 'Météo Consult: mareas de agosto de 2027', 'Météo Consult : marées d’août 2027')),
 ('https://marine.meteoconsult.fr/meteo-marine/horaires-des-marees/mont-saint-michel-948/octobre-2027', _s(
  'Météo Consult: marés de outubro de 2027', 'Météo Consult: tides in October 2027', 'Météo Consult: mareas de octubre de 2027', 'Météo Consult : marées d’octobre 2027')),
 ('https://montsaintmichel.gouv.fr/medias/livret-calendrier-marees-2026-epmsm-a5-exe-9048.pdf', _s(
  'Estabelecimento público do Monte: livreto das marés de 2026', 'Mont-Saint-Michel public body: 2026 tide booklet', 'Establecimiento público del Monte: folleto de mareas de 2026', 'Établissement public du Mont : livret des marées 2026')),
 ('https://www.manche-tourism.com/seaside-holidays/spring-tides/', _s(
  'Turismo da Manche: grandes marés e segurança', 'Manche Tourism: spring tides and safety', 'Turismo de la Manche: grandes mareas y seguridad', 'Tourisme de la Manche : grandes marées et sécurité')),
 ('https://www.ter.sncf.com/normandie/decouvrir/offres-estivales/mont-saint-michel', _s(
  'SNCF: trem com ônibus de Paris e da Normandia', 'SNCF: train plus bus from Paris and Normandy', 'SNCF: tren con autobús desde París y Normandía', 'SNCF : train plus car depuis Paris et la Normandie')),
 ('https://www.seat61.com/places-of-interest/paris-to-mont-st-michel.htm', _s(
  'Seat 61: Paris, Rennes e o ônibus', 'Seat 61: Paris, Rennes and the bus', 'Seat 61: París, Rennes y el autobús', 'Seat 61 : Paris, Rennes et le car')),
 ('https://montsaintmichel.gouv.fr/medias/kmsm-mkt-guidehoraires-300326au111026-810.pdf', _s(
  'Keolis: ônibus de Pontorson em 2026', 'Keolis: Pontorson bus in 2026', 'Keolis: autobús de Pontorson en 2026', 'Keolis : navette de Pontorson en 2026')),
 ('https://climatestotravel.com/climate/france/mont-st-michel', _s(
  'Climates to Travel: clima do Mont-Saint-Michel', 'Climates to Travel: climate of Mont-Saint-Michel', 'Climates to Travel: clima del Mont-Saint-Michel', 'Climates to Travel : climat du Mont-Saint-Michel')),
 ('https://infovaticana.com/en/2026/06/17/the-monks-of-the-jerusalem-fraternities-will-leave-the-mont-saint-michel-abbey-in-2027-after-25-years-of-presence/', _s(
  'InfoVaticana: os irmãos saem no verão de 2027 (17/06/2026)', 'InfoVaticana: the brothers leave in summer 2027 (17/06/2026)', 'InfoVaticana: los hermanos se van en el verano de 2027 (17/06/2026)', 'InfoVaticana : les frères partent à l’été 2027 (17/06/2026)')),
 ('https://questions.assemblee-nationale.fr/dyn/17/questions/QANR5L17QG1748.pdf', _s(
  'Assembleia Nacional da França: obras nos próximos anos', 'French National Assembly: works in the coming years', 'Asamblea Nacional de Francia: obras en los próximos años', 'Assemblée nationale : travaux dans les prochaines années')),
 ('https://www.ot-montsaintmichel.com/en/?p=72', _s(
  'Turismo do Mont-Saint-Michel: linha do tempo', 'Mont-Saint-Michel Tourist Office: timeline', 'Turismo del Mont-Saint-Michel: cronología', 'Office de tourisme du Mont-Saint-Michel : chronologie')),
 ('https://worldhistory.org/Mont-Saint-Michel/', _s(
  'World History Encyclopedia: eremitas, Aubert e a guerra', 'World History Encyclopedia: hermits, Aubert and the war', 'World History Encyclopedia: ermitaños, Aubert y la guerra', 'World History Encyclopedia : ermites, Aubert et la guerre')),
 ('https://artsandculture.google.com/story/fgWRo6GtNJTcKw', _s(
  'Google Arts & Culture: o ataque inglês de 1434', 'Google Arts & Culture: the English attack of 1434', 'Google Arts & Culture: el ataque inglés de 1434', 'Google Arts & Culture : l’attaque anglaise de 1434')),
 ('https://artsandculture.google.com/story/HAUBJ0v06UG5JQ?hl=en', _s(
  'Google Arts & Culture: Victor Hugo no Monte, 1836', 'Google Arts & Culture: Victor Hugo at the Mont, 1836', 'Google Arts & Culture: Victor Hugo en el Monte, 1836', 'Google Arts & Culture : Victor Hugo au Mont, 1836')),
 ('https://www.wikimanche.fr/Statue_de_saint_Michel_terrassant_le_dragon', _s(
  'Wikimanche: a estátua de São Miguel', 'Wikimanche: the statue of Saint Michael', 'Wikimanche: la estatua de San Miguel', 'Wikimanche : la statue de saint Michel')),
 ('https://www.wikimanche.fr/Le_Mont-Saint-Michel', _s(
  'Wikimanche: população, monumento histórico e dique', 'Wikimanche: population, historic monument and causeway', 'Wikimanche: población, monumento histórico y dique', 'Wikimanche : population, monument historique et digue')),
 ('https://en.wikipedia.org/wiki/Mont-Saint-Michel_Abbey', _s(
  'Wikipédia: abadia do Mont-Saint-Michel', 'Wikipedia: Mont-Saint-Michel Abbey', 'Wikipedia: abadía del Mont-Saint-Michel', 'Wikipédia : abbaye du Mont-Saint-Michel')),
 ('https://en.wikipedia.org/wiki/Mont-Saint-Michel', _s(
  'Wikipédia: Mont-Saint-Michel, ponte e moradores', 'Wikipedia: Mont-Saint-Michel, bridge and residents', 'Wikipedia: Mont-Saint-Michel, puente y vecinos', 'Wikipédia : Mont-Saint-Michel, pont et habitants')),
 ('https://rsis.ramsar.org/RISapp/files/RISrep/FR709RIS_2412_fr.pdf', _s(
  'Ramsar: aves, focas e prados salgados da baía', 'Ramsar: birds, seals and salt meadows of the bay', 'Ramsar: aves, focas y prados salados de la bahía', 'Ramsar : oiseaux, phoques et prés salés de la baie')),
 ('https://www.saint-malo-tourisme.co.uk/explore-our-destination/gastronomic-gems-of-brittany/mont-saint-michel-pdo-salt-meadow-lamb/', _s(
  'Turismo de Saint-Malo: cordeiro dos prados salgados', 'Saint-Malo Tourism: salt-meadow lamb', 'Turismo de Saint-Malo: cordero de prado salado', 'Tourisme de Saint-Malo : agneau de pré-salé')),
 ('https://whc.unesco.org/es/list/80', _s(
  'UNESCO: Mont-Saint-Michel e a sua baía', 'UNESCO: Mont-Saint-Michel and its Bay', 'UNESCO: Monte Saint-Michel y su bahía', 'UNESCO : Mont-Saint-Michel et sa baie')),
]
def _src(lg): return [(u, t[lg]) for u, t in SRC]

D['pt'] = dict(
 name='Mont-Saint-Michel — abadia, marés de 2027 e a baía que vira mar',
 headline='Mont-Saint-Michel: a abadia, as marés de 2027 e como chegar',
 kick='Abadia e ilha de maré · França',
 resumo='Entrar no monte é grátis. Só a abadia cobra: 13 euros no inverno e 16 de abril a setembro (2026), com hora reservada. As maiores marés que achamos em 2027 são em 22 de fevereiro e 2 de setembro. Venha antes das 10h ou depois das 16h. Na baía, só com guia.',
 seo_t='Mont-Saint-Michel: preço, marés 2027 e como chegar | WAS',
 seo_d='Mont-Saint-Michel: preço e horário da abadia, estacionamento, ônibus grátis, marés grandes de 2027, travessia com guia e trem desde Paris.',
 cats='História, Patrimônio Mundial, Cultura',
 lead='A passarela é comprida e o vento vem de lado. O monte cresce a cada passo, com as casas coladas na rocha e a abadia em cima. Embaixo há só areia molhada e riscos de água. Daqui a algumas horas, em dia de maré grande, tudo isso vai ser mar.',
 alt='O Mont-Saint-Michel inteiro com a maré baixa, a abadia e a flecha no alto, casas e muralha embaixo, areia na frente e céu azul', cap='O Mont-Saint-Michel com a maré baixa.',
 intro=['A aldeia, as muralhas e a rua principal ficam abertas o dia todo, sem ingresso. Na abadia, reserve a hora pela internet: até quem tem entrada grátis precisa de horário. De 2 de maio a 31 de agosto ela abre das 9h às 19h. No resto do ano, das 9h30 às 18h. A última entrada é uma hora antes. Fecha em 1º de janeiro, 1º de maio e 25 de dezembro.',
        'Um decreto de dezembro de 2026 tirou a abadia do órgão nacional de monumentos e a passou ao estabelecimento público do Monte. Preço, venda on-line e gratuidades podem mudar em 2027. Até 23 de dezembro de 2026 não achamos a tabela nova. Também não achamos calendário de obras: o governo só fala em grandes investimentos nos próximos anos.'],
 facts=[('Onde', 'Baía entre a Normandia e a Bretanha, França'), ('Aldeia', 'grátis, aberta o ano todo'), ('Abadia', '13 euros; 16 de abril a setembro (2026)'),
        ('Reserva', 'hora marcada para a abadia'), ('Tempo', 'um dia, ou uma noite lá dentro'), ('Temporada', 'maio, junho e setembro')],
 stats=[('112', 'coeficiente de 2 de setembro de 2027'), ('350', 'degraus até o alto'), ('2,8 milhões', 'de visitantes em 2025'), ('23', 'moradores em 2023')],
 todo_p='Cheque a tabela da maré antes de escolher o dia. Ela muda o que você vê e também a hora em que dá para entrar e sair.',
 todo=[('No alto', 'A abadia', 'São uns 350 degraus desde a entrada do monte: cerca de 200 na Grande Rue e 150 dentro da abadia. A entrada pelos Fanils corta a subida pela metade. Veja o claustro e as salas góticas da Merveille.'),
       ('Maré grande', 'Ver o monte virar ilha', 'Em 2027, os maiores coeficientes que achamos são 110 em 22 de fevereiro, 110 em 1º de setembro e 112 em 2 de setembro. Há também 106 em 23 de março, 108 em 4 de agosto e 108 em 1º de outubro. Chegue duas horas antes da maré cheia. A onda que sobe o rio passa nesse intervalo.'),
       ('Só com guia', 'Atravessar a baía', 'De Genêts ao monte e de volta são uns 14 km e mais de 6 horas, descalço. Há passeios curtos, de 1h30 a 2 horas. Custavam de 11 a 17 euros em 2026. A temporada vai de março ao começo de novembro.'),
       ('À noite', 'Dormir dentro', 'São sete hotéis na rua principal. Em maio de 2026 as diárias começavam entre 177 e 219 euros. Leve uma mochila: há rua de pedra e muita escada. Quando os ônibus de excursão vão embora, a rua esvazia.'),
       ('Por cima', 'A muralha e a passarela', 'Ande no alto da muralha, com a baía de um lado e os telhados do outro. A passarela é o melhor lugar para ver o monte inteiro. De bicicleta não se paga estacionamento.')],
 map_p='O mapa mostra o Mont-Saint-Michel, Pontorson, a estação de trem mais próxima, e Genêts, do outro lado da baía, de onde saem as travessias com guia. Posições aproximadas.',
 map_alt='Mapa da baía com o Mont-Saint-Michel, Pontorson e Genêts',
 when=['Maio, junho e setembro têm máximas de 16 a 19 °C e dias longos. Em julho e agosto pode haver mais de 30.000 pessoas num dia. Nesses meses, venha antes das 9h ou depois das 18h. No resto do ano, evite das 10h às 16h.',
       'No inverno há pouca gente, mas faz frio e chove: em janeiro a máxima média é de 9 °C, com 18 dias de chuva. Leve casaco em qualquer mês. As grandes marés vêm perto dos equinócios, em março e setembro, e enchem o monte de gente.'],
 get_p='O estacionamento fica em terra firme, a uns 2,5 km. Dali se segue a pé ou no ônibus grátis.',
 get=[('Do estacionamento', 'O ônibus Passeur é grátis e leva uns 12 minutos. A pé são 40. Guias de 2026 dão de 10 a 15 euros por 24 horas de carro, conforme a época. Pela regra de 2025, é grátis das 18h30 às 3h, menos em julho e agosto.'),
      ('De Paris', 'A SNCF vende trem com ônibus por 32 euros, só ida, desde Montparnasse. Leva de 4h a 4h30. De segunda a quinta passa por Villedieu; de sexta a domingo, por Pontorson. O ônibus de Pontorson custa 4,30 e leva uns 27 minutos.'),
      ('Por Rennes', 'O TGV de Paris a Rennes leva de 1h25 a 1h56. De lá, um ônibus vai ao monte em cerca de 1h15, por uns 15 euros, só 2 ou 3 vezes ao dia. Confira o horário antes de comprar o trem.')],
 cost=['Abadia em 2026: 13 euros de outubro a março e 16 de abril a setembro. Menores de 18 anos não pagam, nem cidadãos da União Europeia de até 25 anos. A nova gestão pode mudar isso em 2027. Um site francês falou, em maio de 2026, em preço maior para quem vem de fora da Europa a partir de 2027. Não achamos confirmação. Reservar a hora de chegada no estacionamento dá desconto de 1 a 2 euros. Não há taxa para entrar na aldeia.',
       'A França segue as regras do espaço Schengen: 90 dias em cada 180. Brasileiros, americanos e britânicos entram sem visto, com passaporte válido por mais três meses depois da saída, e passam pelo registro digital EES. Espanhóis e portugueses são cidadãos da UE e entram com a identidade. Franceses estão em casa. A autorização ETIAS ainda não funciona. Em dezembro de 2026 era esperada para o segundo trimestre de 2027, sem dia marcado. Confirme com a imigração antes de comprar a passagem.'],
 safe=['Os Estados Unidos põem a França no nível 2, cautela maior, por risco de terrorismo e agitação social (21 de outubro de 2026). O Reino Unido não desaconselha a viagem. A página, de 18 de dezembro de 2026, avisa sobre protestos que podem parar o transporte.',
       'Nunca atravesse a baía por conta própria. Há areia movediça, rios que mudam de lugar e uma barragem que solta água todo dia. A maré volta depressa. Vá só com guia certificado pela prefeitura do departamento. Vale também para uma volta em torno do monte.',
       'Em maré muito alta, a água cobre a chegada da passarela e o monte fica isolado por cerca de uma hora. O livreto oficial de 2026 dá como certo o isolamento a partir de 13 metros de água. Não tente passar: espere. Se a maré coincidir com o seu trem, saia antes.',
       'As escadas cansam e escorregam na chuva. Não há como subir de carrinho de bebê com conforto. Hospital fica fora do monte. Emergência geral: 112. Socorro no mar e na baía: 196.'],
 nature=['A baía tem uns 500 km², e a diferença entre maré alta e baixa passa de 10 metros. Focas-comuns vivem ali, umas 100 na contagem de 2019, no limite sul da espécie. Dezenas de milhares de aves passam o inverno. Não chegue perto das focas na areia.',
         'Em volta ficam os prados salgados, os mais extensos da França, que a maré grande cobre. Uns sessenta criadores soltam ovelhas ali. O cordeiro com selo de origem passa ao menos 70 dias nesse pasto. O capim é frágil: use as trilhas e feche as porteiras.'],
 hist=['A rocha se chamava Mont Tombe. Algumas tradições falam de eremitas ali já no século 6. Conta a lenda que em 708 o arcanjo Miguel apareceu em sonho a Aubert, bispo de Avranches, e pediu uma capela. Em 966 chegaram os beneditinos, e a aldeia cresceu embaixo para receber peregrinos. A igreja românica subiu no século 11, apoiada em criptas. Entre 1211 e 1228 os monges ergueram a Merveille, dois blocos góticos com um claustro no alto. Na Guerra dos Cem Anos os ingleses ocuparam o ilhéu vizinho de Tombelaine e cercaram o monte. Em 17 de junho de 1434 chegaram a entrar na aldeia, foram expulsos e deixaram canhões para trás. O monte nunca caiu.',
       'Depois da Revolução os monges saíram e a abadia virou prisão. Uns 14.000 presos passaram por lá. Victor Hugo visitou o lugar em 1836 e entrou na campanha para salvá-lo. A prisão fechou em 1863. As fontes divergem sobre o título de monumento histórico: 1862 ou 1874. Em 1879 um dique de terra ligou o monte ao continente, e a areia foi se acumulando. O arcanjo dourado de Emmanuel Frémiet foi montado na flecha em 6 de agosto de 1897. Em 2016 desceu de helicóptero e voltou com ouro novo. A passarela abriu em 2014, o dique sumiu em 2015 e uma barragem no rio Couesnon empurra a areia: o mar voltou a dar a volta. Moram ali umas vinte pessoas, mais uma pequena comunidade religiosa, presente desde 2001. Os irmãos partem no verão de 2027; as irmãs ficam.'],
 tl=[('966', 'Os beneditinos se instalam no monte.'), ('1434', 'O monte resiste ao ataque inglês.'),
     ('1863', 'A prisão da abadia é fechada.'), ('1979', 'O monte e a baía entram no Patrimônio Mundial.')],
 src=_src('pt'),
)
D['en'] = dict(
 name='Mont-Saint-Michel — the abbey, the 2027 tides and a bay that turns to sea',
 headline='Mont-Saint-Michel: the abbey, the 2027 tides and how to get there',
 kick='Abbey and tidal island · France',
 resumo='Entering the Mont is free. Only the abbey charges: 13 euros in winter and 16 from April to September (2026), with a booked time. The biggest 2027 tides we found are on 22 February and 2 September. Come before 10am or after 4pm. Cross the bay only with a guide.',
 seo_t='Mont-Saint-Michel: prices, 2027 tides, getting there | WAS',
 seo_d='Mont-Saint-Michel: abbey price and hours, parking, free shuttle, the big tides of 2027, guided bay crossings and the train from Paris.',
 cats='History, World Heritage, Culture',
 lead='The footbridge is long and the wind comes from the side. The Mont grows with every step, its houses stuck to the rock and the abbey on top. Below there is only wet sand and threads of water. In a few hours, on a day of big tides, all of this will be sea.',
 alt='The whole of Mont-Saint-Michel at low tide, with the abbey and spire on top, houses and ramparts below, sand in front and blue sky', cap='Mont-Saint-Michel at low tide.',
 intro=['The village, the ramparts and the main street are open all day, with no ticket. For the abbey, book a time online: even visitors with free entry need a slot. From 2 May to 31 August it opens from 9am to 7pm. The rest of the year, from 9:30am to 6pm. Last entry is one hour earlier. It closes on 1 January, 1 May and 25 December.',
        'A decree of December 2026 took the abbey away from the national monuments body and gave it to the Mont’s own public body. Prices, online sales and free entry may change in 2027. As of 23 December 2026 we had not found the new price list. Nor did we find a schedule of works: the government only speaks of major investment in the coming years.'],
 facts=[('Where', 'Bay between Normandy and Brittany, France'), ('Village', 'free, open all year'), ('Abbey', '13 euros; 16 from April to September (2026)'),
        ('Booking', 'a time slot for the abbey'), ('Time needed', 'one day, or a night inside'), ('Season', 'May, June and September')],
 stats=[('112', 'tide coefficient on 2 September 2027'), ('350', 'steps to the top'), ('2.8 million', 'visitors in 2025'), ('23', 'residents in 2023')],
 todo_p='Check the tide table before you pick a day. It changes what you see, and also when you can get in and out.',
 todo=[('At the top', 'The abbey', 'It is about 350 steps from the entrance to the Mont: roughly 200 on the Grande Rue and 150 inside the abbey. The Fanils entrance halves the climb. See the cloister and the Gothic halls of the Merveille.'),
       ('Big tides', 'Watch the Mont become an island', 'In 2027 the highest coefficients we found are 110 on 22 February, 110 on 1 September and 112 on 2 September. There is also 106 on 23 March, 108 on 4 August and 108 on 1 October. Arrive two hours before high water. The wave that runs up the river passes in that window.'),
       ('Guide only', 'Cross the bay', 'From Genêts to the Mont and back it is some 14 km and more than 6 hours, barefoot. There are short outings, of 1h30 to 2 hours. They cost 11 to 17 euros in 2026. The season runs from March to early November.'),
       ('After dark', 'Sleep inside', 'There are seven hotels on the main street. In May 2026 rooms started between 177 and 219 euros a night. Bring a small backpack: there are cobbles and many stairs. When the tour coaches leave, the street empties.'),
       ('Up high', 'The ramparts and the footbridge', 'Walk along the top of the ramparts, with the bay on one side and rooftops on the other. The footbridge is the best place to see the whole Mont. Cyclists pay no parking.')],
 map_p='The map shows Mont-Saint-Michel, Pontorson, the nearest railway station, and Genêts, across the bay, where the guided crossings start. Positions are approximate.',
 map_alt='Map of the bay with Mont-Saint-Michel, Pontorson and Genêts',
 when=['May, June and September have highs of 16 to 19 °C and long days. In July and August there can be more than 30,000 people in a day. In those months, come before 9am or after 6pm. The rest of the year, avoid 10am to 4pm.',
       'In winter there are few people, but it is cold and wet: in January the average high is 9 °C, with 18 days of rain. Bring a coat in any month. The big tides come near the equinoxes, in March and September, and fill the Mont with people.'],
 get_p='The car park is on the mainland, about 2.5 km away. From there you walk or take the free shuttle.',
 get=[('From the car park', 'The Passeur shuttle is free and takes about 12 minutes. On foot it is 40. Guides from 2026 quote 10 to 15 euros per 24 hours for a car, depending on the season. Under the 2025 rule, it is free from 6:30pm to 3am, except in July and August.'),
      ('From Paris', 'SNCF sells train plus bus for 32 euros one way, from Montparnasse. It takes 4h to 4h30. From Monday to Thursday it goes via Villedieu; from Friday to Sunday, via Pontorson. The Pontorson bus costs 4.30 and takes about 27 minutes.'),
      ('Via Rennes', 'The TGV from Paris to Rennes takes 1h25 to 1h56. From there a bus reaches the Mont in about 1h15, for some 15 euros, only 2 or 3 times a day. Check the timetable before you buy the train.')],
 cost=['Abbey in 2026: 13 euros from October to March and 16 from April to September. Under-18s do not pay, nor do European Union citizens up to 25. The new management may change this in 2027. A French website mentioned, in May 2026, a higher price for visitors from outside Europe from 2027. We found no confirmation. Booking your arrival time at the car park takes 1 to 2 euros off. There is no charge to enter the village.',
       'France follows the Schengen rules: 90 days in any 180. British, American and Brazilian visitors enter without a visa, on a passport valid for three months after they leave, and go through the EES digital register. Spanish and Portuguese visitors are EU citizens and enter with an identity card. The French are at home. The ETIAS permit is not in operation yet. In December 2026 it was expected in the second quarter of 2027, with no set day. Confirm with immigration before you buy a ticket.'],
 safe=['The United States puts France at level 2, increased caution, because of terrorism and unrest (21 October 2026). The United Kingdom does not advise against travel. Its page, dated 18 December 2026, warns of demonstrations that can disrupt transport.',
       'Never cross the bay on your own. There is quicksand, rivers that shift and a dam that releases water every day. The tide comes back fast. Go only with a guide certified by the local prefecture. The same goes for a walk around the Mont.',
       'At very high tides the water covers the end of the footbridge and the Mont is cut off for about an hour. The official 2026 booklet treats this as certain from 13 metres of water. Do not try to get through: wait. If the tide clashes with your train, leave earlier.',
       'The stairs are tiring, and slippery in the rain. There is no comfortable way up with a pushchair. The hospital is off the Mont. General emergency number: 112. Rescue at sea and in the bay: 196.'],
 nature=['The bay covers some 500 km², and the gap between high and low tide is more than 10 metres. Harbour seals live here, around 100 in the 2019 count, at the southern limit of the species. Tens of thousands of birds spend the winter. Do not go near seals on the sand.',
         'All around are the salt meadows, the largest in France, which the big tides cover. About sixty farmers graze sheep on them. Lamb with the protected label spends at least 70 days on this pasture. The turf is fragile: keep to the paths and close the gates.'],
 hist=['The rock was called Mont Tombe. Some traditions speak of hermits there as early as the 6th century. Legend says that in 708 the archangel Michael appeared in a dream to Aubert, bishop of Avranches, and asked for a chapel. In 966 the Benedictines arrived, and the village grew below to receive pilgrims. The Romanesque church went up in the 11th century, resting on crypts. Between 1211 and 1228 the monks raised the Merveille, two Gothic blocks with a cloister on top. In the Hundred Years’ War the English occupied the nearby islet of Tombelaine and besieged the Mont. On 17 June 1434 they got into the village, were driven out and left cannon behind. The Mont never fell.',
       'After the Revolution the monks left and the abbey became a prison. Some 14,000 prisoners passed through. Victor Hugo visited in 1836 and joined the campaign to save it. The prison closed in 1863. Sources disagree on when it became a historic monument: 1862 or 1874. In 1879 an earth causeway tied the Mont to the mainland, and sand began to build up. Emmanuel Frémiet’s golden archangel was assembled on the spire on 6 August 1897. In 2016 it came down by helicopter and returned with new gold. The footbridge opened in 2014, the causeway was gone in 2015 and a dam on the river Couesnon pushes the sand out: the sea goes all the way round again. About twenty people live there, plus a small religious community, present since 2001. The brothers leave in the summer of 2027; the sisters stay.'],
 tl=[('966', 'The Benedictines settle on the Mont.'), ('1434', 'The Mont holds out against the English attack.'),
     ('1863', 'The abbey prison is closed.'), ('1979', 'The Mont and its bay join the World Heritage List.')],
 src=_src('en'),
)
D['es'] = dict(
 name='Mont-Saint-Michel — la abadía, las mareas de 2027 y una bahía que se vuelve mar',
 headline='Mont-Saint-Michel: la abadía, las mareas de 2027 y cómo llegar',
 kick='Abadía e isla de marea · Francia',
 resumo='Entrar en el monte es gratis. Solo la abadía cobra: 13 euros en invierno y 16 de abril a septiembre (2026), con hora reservada. Las mayores mareas que encontramos en 2027 son el 22 de febrero y el 2 de septiembre. Ven antes de las 10 o después de las 16. En la bahía, solo con guía.',
 seo_t='Mont-Saint-Michel: precio, mareas 2027 y cómo llegar | WAS',
 seo_d='Mont-Saint-Michel: precio y horario de la abadía, aparcamiento, autobús gratis, grandes mareas de 2027, travesía con guía y tren desde París.',
 cats='Historia, Patrimonio Mundial, Cultura',
 lead='La pasarela es larga y el viento viene de lado. El monte crece a cada paso, con las casas pegadas a la roca y la abadía arriba. Debajo solo hay arena mojada e hilos de agua. Dentro de unas horas, en día de marea grande, todo esto será mar.',
 alt='El Mont-Saint-Michel entero con la marea baja, la abadía y la aguja en lo alto, casas y muralla abajo, arena delante y cielo azul', cap='El Mont-Saint-Michel con la marea baja.',
 intro=['El pueblo, las murallas y la calle principal están abiertos todo el día, sin entrada. En la abadía, reserva hora por internet: hasta quien entra gratis necesita horario. Del 2 de mayo al 31 de agosto abre de 9:00 a 19:00. El resto del año, de 9:30 a 18:00. La última entrada es una hora antes. Cierra el 1 de enero, el 1 de mayo y el 25 de diciembre.',
        'Un decreto de diciembre de 2026 quitó la abadía al organismo nacional de monumentos y la pasó al establecimiento público del Monte. El precio, la venta en línea y las gratuidades pueden cambiar en 2027. Hasta el 23 de diciembre de 2026 no encontramos la tarifa nueva. Tampoco encontramos calendario de obras: el gobierno solo habla de grandes inversiones en los próximos años.'],
 facts=[('Dónde', 'Bahía entre Normandía y Bretaña, Francia'), ('Pueblo', 'gratis, abierto todo el año'), ('Abadía', '13 euros; 16 de abril a septiembre (2026)'),
        ('Reserva', 'hora fijada para la abadía'), ('Tiempo', 'un día, o una noche dentro'), ('Temporada', 'mayo, junio y septiembre')],
 stats=[('112', 'coeficiente del 2 de septiembre de 2027'), ('350', 'escalones hasta arriba'), ('2,8 millones', 'de visitantes en 2025'), ('23', 'vecinos en 2023')],
 todo_p='Mira la tabla de mareas antes de elegir el día. Cambia lo que ves y también la hora a la que puedes entrar y salir.',
 todo=[('En lo alto', 'La abadía', 'Son unos 350 escalones desde la entrada del monte: cerca de 200 en la Grande Rue y 150 dentro de la abadía. La entrada de los Fanils reduce la subida a la mitad. Mira el claustro y las salas góticas de la Merveille.'),
       ('Marea grande', 'Ver el monte hecho isla', 'En 2027, los mayores coeficientes que encontramos son 110 el 22 de febrero, 110 el 1 de septiembre y 112 el 2 de septiembre. También hay 106 el 23 de marzo, 108 el 4 de agosto y 108 el 1 de octubre. Llega dos horas antes de la pleamar. La ola que sube por el río pasa en ese intervalo.'),
       ('Solo con guía', 'Cruzar la bahía', 'De Genêts al monte y vuelta son unos 14 km y más de 6 horas, descalzo. Hay salidas cortas, de 1 h 30 a 2 horas. Costaban de 11 a 17 euros en 2026. La temporada va de marzo a principios de noviembre.'),
       ('De noche', 'Dormir dentro', 'Hay siete hoteles en la calle principal. En mayo de 2026 las noches empezaban entre 177 y 219 euros. Lleva una mochila: hay empedrado y muchas escaleras. Cuando se van los autocares, la calle se vacía.'),
       ('Por arriba', 'La muralla y la pasarela', 'Camina por lo alto de la muralla, con la bahía a un lado y los tejados al otro. La pasarela es el mejor sitio para ver el monte entero. En bicicleta no se paga aparcamiento.')],
 map_p='El mapa muestra el Mont-Saint-Michel, Pontorson, la estación de tren más cercana, y Genêts, al otro lado de la bahía, de donde salen las travesías con guía. Posiciones aproximadas.',
 map_alt='Mapa de la bahía con el Mont-Saint-Michel, Pontorson y Genêts',
 when=['Mayo, junio y septiembre tienen máximas de 16 a 19 °C y días largos. En julio y agosto puede haber más de 30 000 personas en un día. En esos meses, ven antes de las 9 o después de las 18. El resto del año, evita de 10 a 16 h.',
       'En invierno hay poca gente, pero hace frío y llueve: en enero la máxima media es de 9 °C, con 18 días de lluvia. Lleva abrigo en cualquier mes. Las grandes mareas llegan cerca de los equinoccios, en marzo y septiembre, y llenan el monte de gente.'],
 get_p='El aparcamiento está en tierra firme, a unos 2,5 km. Desde allí sigues a pie o en el autobús gratis.',
 get=[('Desde el aparcamiento', 'El autobús Passeur es gratis y tarda unos 12 minutos. A pie son 40. Guías de 2026 dan de 10 a 15 euros por 24 horas en coche, según la época. Por la regla de 2025, es gratis de 18:30 a 3:00, menos en julio y agosto.'),
      ('Desde París', 'La SNCF vende tren con autobús por 32 euros, solo ida, desde Montparnasse. Tarda de 4 h a 4 h 30. De lunes a jueves pasa por Villedieu; de viernes a domingo, por Pontorson. El autobús de Pontorson cuesta 4,30 y tarda unos 27 minutos.'),
      ('Por Rennes', 'El TGV de París a Rennes tarda de 1 h 25 a 1 h 56. Desde allí, un autobús llega al monte en cerca de 1 h 15, por unos 15 euros, solo 2 o 3 veces al día. Mira el horario antes de comprar el tren.')],
 cost=['Abadía en 2026: 13 euros de octubre a marzo y 16 de abril a septiembre. Los menores de 18 años no pagan, ni los ciudadanos de la Unión Europea de hasta 25 años. La nueva gestión puede cambiarlo en 2027. Una web francesa habló, en mayo de 2026, de un precio mayor para quien viene de fuera de Europa a partir de 2027. No encontramos confirmación. Reservar la hora de llegada al aparcamiento descuenta de 1 a 2 euros. No se paga por entrar en el pueblo.',
       'Francia sigue las reglas del espacio Schengen: 90 días de cada 180. Españoles y portugueses son ciudadanos de la UE y entran con su documento de identidad. Los franceses están en casa. Brasileños, estadounidenses y británicos entran sin visado, con pasaporte válido por tres meses más después de la salida, y pasan por el registro digital EES. El permiso ETIAS todavía no funciona. En diciembre de 2026 se esperaba para el segundo trimestre de 2027, sin día fijado. Confírmalo con inmigración antes de comprar el billete.'],
 safe=['Estados Unidos sitúa a Francia en el nivel 2, mayor precaución, por riesgo de terrorismo y disturbios (21 de octubre de 2026). El Reino Unido no desaconseja el viaje. Su página, del 18 de diciembre de 2026, avisa de protestas que pueden parar el transporte.',
       'Nunca cruces la bahía por tu cuenta. Hay arenas movedizas, ríos que cambian de sitio y una presa que suelta agua cada día. La marea vuelve deprisa. Ve solo con un guía certificado por la prefectura. Vale también para dar la vuelta al monte.',
       'Con marea muy alta, el agua cubre el final de la pasarela y el monte queda aislado cerca de una hora. El folleto oficial de 2026 lo da por seguro a partir de 13 metros de agua. No intentes pasar: espera. Si la marea coincide con tu tren, sal antes.',
       'Las escaleras cansan y resbalan con la lluvia. No hay forma cómoda de subir con carrito de bebé. El hospital está fuera del monte. Emergencias: 112. Rescate en el mar y en la bahía: 196.'],
 nature=['La bahía mide unos 500 km², y la diferencia entre pleamar y bajamar pasa de 10 metros. Aquí viven focas comunes, unas 100 en el recuento de 2019, en el límite sur de la especie. Decenas de miles de aves pasan el invierno. No te acerques a las focas en la arena.',
         'Alrededor están los prados salados, los más extensos de Francia, que la marea grande cubre. Unos sesenta ganaderos sueltan allí sus ovejas. El cordero con sello de origen pasa al menos 70 días en ese pasto. La hierba es frágil: usa los senderos y cierra las cancelas.'],
 hist=['La roca se llamaba Mont Tombe. Algunas tradiciones hablan de ermitaños allí ya en el siglo VI. Cuenta la leyenda que en 708 el arcángel Miguel se apareció en sueños a Aubert, obispo de Avranches, y le pidió una capilla. En 966 llegaron los benedictinos, y el pueblo creció abajo para recibir peregrinos. La iglesia románica se alzó en el siglo XI, apoyada en criptas. Entre 1211 y 1228 los monjes levantaron la Merveille, dos bloques góticos con un claustro arriba. En la guerra de los Cien Años los ingleses ocuparon el islote vecino de Tombelaine y sitiaron el monte. El 17 de junio de 1434 llegaron a entrar en el pueblo, fueron expulsados y dejaron cañones atrás. El monte nunca cayó.',
       'Tras la Revolución los monjes se fueron y la abadía se volvió cárcel. Pasaron por ella unos 14 000 presos. Victor Hugo visitó el lugar en 1836 y se sumó a la campaña para salvarlo. La cárcel cerró en 1863. Las fuentes no coinciden sobre cuándo fue monumento histórico: 1862 o 1874. En 1879 un dique de tierra unió el monte al continente, y la arena se fue acumulando. El arcángel dorado de Emmanuel Frémiet se montó en la aguja el 6 de agosto de 1897. En 2016 bajó en helicóptero y volvió con oro nuevo. La pasarela abrió en 2014, el dique desapareció en 2015 y una presa en el río Couesnon empuja la arena: el mar vuelve a dar la vuelta entera. Viven allí unas veinte personas, más una pequeña comunidad religiosa, presente desde 2001. Los hermanos se van en el verano de 2027; las hermanas se quedan.'],
 tl=[('966', 'Los benedictinos se instalan en el monte.'), ('1434', 'El monte resiste el ataque inglés.'),
     ('1863', 'Se cierra la cárcel de la abadía.'), ('1979', 'El monte y su bahía entran en el Patrimonio Mundial.')],
 src=_src('es'),
)
D['fr'] = dict(
 name='Mont-Saint-Michel — l’abbaye, les marées de 2027 et une baie qui devient mer',
 headline='Mont-Saint-Michel : l’abbaye, les marées de 2027 et comment venir',
 kick='Abbaye et île de marée · France',
 resumo='Entrer sur le Mont est gratuit. Seule l’abbaye est payante : 13 euros en hiver et 16 d’avril à septembre (2026), à heure réservée. Les plus fortes marées trouvées pour 2027 : 22 février et 2 septembre. Venez avant 10 h ou après 16 h. Dans la baie, uniquement avec un guide.',
 seo_t='Mont-Saint-Michel : prix, marées 2027 et accès | WAS',
 seo_d='Mont-Saint-Michel : prix et horaires de l’abbaye, parking, navette gratuite, grandes marées de 2027, traversée avec guide et train depuis Paris.',
 cats='Histoire, Patrimoine mondial, Culture',
 lead='La passerelle est longue et le vent vient de côté. Le Mont grandit à chaque pas, avec ses maisons collées au rocher et l’abbaye en haut. En bas, il n’y a que du sable mouillé et des filets d’eau. Dans quelques heures, un jour de grande marée, tout cela sera la mer.',
 alt='Le Mont-Saint-Michel entier à marée basse, l’abbaye et la flèche au sommet, les maisons et les remparts en bas, du sable devant et un ciel bleu', cap='Le Mont-Saint-Michel à marée basse.',
 intro=['Le village, les remparts et la rue principale sont ouverts toute la journée, sans billet. Pour l’abbaye, réservez une heure en ligne : même les visiteurs à entrée gratuite ont besoin d’un créneau. Du 2 mai au 31 août, elle ouvre de 9 h à 19 h. Le reste de l’année, de 9 h 30 à 18 h. La dernière entrée est une heure avant. Elle ferme les 1er janvier, 1er mai et 25 décembre.',
        'Un décret de décembre 2026 a retiré l’abbaye au Centre des monuments nationaux pour la confier à l’établissement public du Mont. Les prix, la vente en ligne et les gratuités peuvent changer en 2027. Au 23 décembre 2026, nous n’avions pas trouvé la nouvelle grille. Nous n’avons pas trouvé non plus de calendrier de travaux : le gouvernement parle seulement de gros investissements dans les prochaines années.'],
 facts=[('Où', 'Baie entre Normandie et Bretagne, France'), ('Village', 'gratuit, ouvert toute l’année'), ('Abbaye', '13 euros ; 16 d’avril à septembre (2026)'),
        ('Réservation', 'un créneau pour l’abbaye'), ('Durée', 'une journée, ou une nuit sur place'), ('Saison', 'mai, juin et septembre')],
 stats=[('112', 'coefficient du 2 septembre 2027'), ('350', 'marches jusqu’en haut'), ('2,8 millions', 'de visiteurs en 2025'), ('23', 'habitants en 2023')],
 todo_p='Regardez l’horaire des marées avant de choisir le jour. Il change ce que vous voyez, et aussi l’heure où l’on peut entrer et sortir.',
 todo=[('Au sommet', 'L’abbaye', 'Il y a environ 350 marches depuis l’entrée du Mont : à peu près 200 dans la Grande Rue et 150 dans l’abbaye. L’entrée des Fanils réduit la montée de moitié. Voyez le cloître et les salles gothiques de la Merveille.'),
       ('Grande marée', 'Voir le Mont devenir une île', 'En 2027, les plus forts coefficients que nous avons trouvés sont 110 le 22 février, 110 le 1er septembre et 112 le 2 septembre. Il y a aussi 106 le 23 mars, 108 le 4 août et 108 le 1er octobre. Arrivez deux heures avant la pleine mer. La vague qui remonte le fleuve passe dans cet intervalle.'),
       ('Avec guide', 'Traverser la baie', 'De Genêts au Mont et retour, il y a environ 14 km et plus de 6 heures, pieds nus. Il existe des sorties courtes, de 1 h 30 à 2 heures. Elles coûtaient de 11 à 17 euros en 2026. La saison va de mars à début novembre.'),
       ('Le soir', 'Dormir sur place', 'Il y a sept hôtels dans la rue principale. En mai 2026, les nuits commençaient entre 177 et 219 euros. Prenez un sac à dos : il y a des pavés et beaucoup d’escaliers. Quand les cars repartent, la rue se vide.'),
       ('En hauteur', 'Les remparts et la passerelle', 'Marchez en haut des remparts, avec la baie d’un côté et les toits de l’autre. La passerelle est le meilleur endroit pour voir le Mont entier. À vélo, le stationnement est gratuit.')],
 map_p='La carte montre le Mont-Saint-Michel, Pontorson, la gare la plus proche, et Genêts, de l’autre côté de la baie, d’où partent les traversées guidées. Positions approximatives.',
 map_alt='Carte de la baie avec le Mont-Saint-Michel, Pontorson et Genêts',
 when=['Mai, juin et septembre ont des maximales de 16 à 19 °C et de longues journées. En juillet et août, il peut y avoir plus de 30 000 personnes en un jour. Ces mois-là, venez avant 9 h ou après 18 h. Le reste de l’année, évitez de 10 h à 16 h.',
       'En hiver, il y a peu de monde, mais il fait froid et il pleut : en janvier, la maximale moyenne est de 9 °C, avec 18 jours de pluie. Prenez un manteau en toute saison. Les grandes marées viennent près des équinoxes, en mars et en septembre, et remplissent le Mont.'],
 get_p='Le parking est sur la terre ferme, à environ 2,5 km. De là, vous continuez à pied ou en navette gratuite.',
 get=[('Depuis le parking', 'La navette Passeur est gratuite et met environ 12 minutes. À pied, comptez 40. Des guides de 2026 donnent de 10 à 15 euros les 24 heures en voiture, selon la saison. Selon la règle de 2025, c’est gratuit de 18 h 30 à 3 h, sauf en juillet et août.'),
      ('De Paris', 'La SNCF vend un train plus car à 32 euros l’aller, depuis Montparnasse. Il faut de 4 h à 4 h 30. Du lundi au jeudi, il passe par Villedieu ; du vendredi au dimanche, par Pontorson. La navette de Pontorson coûte 4,30 et met environ 27 minutes.'),
      ('Par Rennes', 'Le TGV de Paris à Rennes met de 1 h 25 à 1 h 56. De là, un car rejoint le Mont en 1 h 15 environ, pour quelque 15 euros, seulement 2 ou 3 fois par jour. Vérifiez l’horaire avant d’acheter le train.')],
 cost=['Abbaye en 2026 : 13 euros d’octobre à mars et 16 d’avril à septembre. Les moins de 18 ans ne paient pas, ni les citoyens de l’Union européenne jusqu’à 25 ans. La nouvelle gestion peut changer cela en 2027. Un site français évoquait, en mai 2026, un prix plus élevé pour les visiteurs venus de hors d’Europe à partir de 2027. Nous n’avons pas trouvé de confirmation. Réserver son heure d’arrivée au parking fait baisser le prix de 1 à 2 euros. L’entrée du village est gratuite.',
       'La France suit les règles de l’espace Schengen : 90 jours sur 180. Espagnols et Portugais sont citoyens de l’UE et entrent avec leur carte d’identité. Les Français sont chez eux. Brésiliens, Américains et Britanniques entrent sans visa, avec un passeport valable trois mois après leur départ, et passent par le registre numérique EES. L’autorisation ETIAS n’est pas encore en service. En décembre 2026, elle était attendue au deuxième trimestre 2027, sans jour fixé. Vérifiez auprès de l’immigration avant d’acheter le billet.'],
 safe=['Les États-Unis placent la France au niveau 2, prudence accrue, à cause du terrorisme et des troubles (21 octobre 2026). Le Royaume-Uni ne déconseille pas le voyage. Sa page, datée du 18 décembre 2026, signale des manifestations qui peuvent perturber les transports.',
       'Ne traversez jamais la baie seul. Il y a des sables mouvants, des rivières qui se déplacent et un barrage qui lâche de l’eau chaque jour. La mer remonte vite. Partez uniquement avec un guide agréé par la préfecture. C’est vrai aussi pour faire le tour du Mont.',
       'Par très grande marée, l’eau couvre l’arrivée de la passerelle et le Mont est coupé pendant une heure environ. Le livret officiel de 2026 donne l’isolement pour certain à partir de 13 mètres d’eau. N’essayez pas de passer : attendez. Si la marée tombe à l’heure de votre train, partez plus tôt.',
       'Les escaliers fatiguent et glissent sous la pluie. Il n’y a pas de montée confortable avec une poussette. L’hôpital est hors du Mont. Urgences : 112. Secours en mer et dans la baie : 196.'],
 nature=['La baie couvre environ 500 km², et l’écart entre haute et basse mer dépasse 10 mètres. Des phoques veaux marins y vivent, environ 100 au comptage de 2019, à la limite sud de l’espèce. Des dizaines de milliers d’oiseaux y passent l’hiver. N’approchez pas des phoques sur le sable.',
         'Autour s’étendent les prés salés, les plus vastes de France, que la grande marée recouvre. Une soixantaine d’éleveurs y mènent leurs brebis. L’agneau qui porte le label d’origine passe au moins 70 jours dans ces prés. L’herbe est fragile : suivez les sentiers et refermez les barrières.'],
 hist=['Le rocher s’appelait mont Tombe. Certaines traditions y placent des ermites dès le VIe siècle. La légende raconte qu’en 708 l’archange Michel apparut en songe à Aubert, évêque d’Avranches, et demanda une chapelle. En 966 arrivèrent les bénédictins, et le village grandit en bas pour recevoir les pèlerins. L’église romane monta au XIe siècle, posée sur des cryptes. Entre 1211 et 1228, les moines élevèrent la Merveille, deux corps gothiques avec un cloître en haut. Pendant la guerre de Cent Ans, les Anglais occupèrent l’îlot voisin de Tombelaine et assiégèrent le Mont. Le 17 juin 1434, ils entrèrent dans le village, furent chassés et laissèrent des canons derrière eux. Le Mont ne tomba jamais.',
       'Après la Révolution, les moines partirent et l’abbaye devint une prison. Quelque 14 000 détenus y passèrent. Victor Hugo visita les lieux en 1836 et rejoignit la campagne pour les sauver. La prison ferma en 1863. Les sources divergent sur le classement comme monument historique : 1862 ou 1874. En 1879, une digue de terre relia le Mont au continent, et le sable s’accumula. L’archange doré d’Emmanuel Frémiet fut assemblé sur la flèche le 6 août 1897. En 2016, il descendit en hélicoptère et revint avec un or neuf. La passerelle ouvrit en 2014, la digue disparut en 2015 et un barrage sur le Couesnon repousse le sable : la mer refait le tour complet. Une vingtaine de personnes y vivent, plus une petite communauté religieuse, présente depuis 2001. Les frères partent à l’été 2027 ; les sœurs restent.'],
 tl=[('966', 'Les bénédictins s’installent sur le Mont.'), ('1434', 'Le Mont résiste à l’attaque anglaise.'),
     ('1863', 'La prison de l’abbaye est fermée.'), ('1979', 'Le Mont et sa baie entrent au patrimoine mondial.')],
 src=_src('fr'),
)
