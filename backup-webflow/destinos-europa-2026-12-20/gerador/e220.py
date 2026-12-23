# Parque Nacional Bryce Canyon, Utah, conta 2, 23/12/2026. Sem reserva para entrar (NPS). Taxa extra de US$ 100 para não residentes: Bryce ESTÁ na lista de 11 (NPS, 08/12/2026). Os EUA não dão nível de aviso para si mesmos; Reino Unido não desaconselha nenhuma área (20/11/2026). Ônibus de 2027: só "abril", sem dia. Festival de astronomia de 2027: sem data.
D = dict(
 data='2026-12-23', slug='bryce-canyon-national-park', cc='US', geo=(37.64, -112.17), key='Bryce_Amphitheater_from_Sunrise_Point__Bryce_Canyon_National-830bedfa',
 continente='238e0940e5cb58e657aef7cd81ef2c80',
 photo_author='Christian David', photo_lic='CC BY-SA 4.0', photo_page='https://commons.wikimedia.org/wiki/File:Bryce_Amphitheater_from_Sunrise_Point,_Bryce_Canyon_National_Park,_Utah.jpg',
 photo_file='Bryce Amphitheater from Sunrise Point, Bryce Canyon National Park, Utah.jpg', icon='parque-nacional', explorers=[],
 sameAs=['https://en.wikipedia.org/wiki/Bryce_Canyon_National_Park', 'https://www.nps.gov/brca/'],
 alt_names=['Bryce Canyon', 'Bryce Canyon National Park', 'Parque Nacional Bryce Canyon', 'Parque Nacional del Cañón Bryce', 'Parc national de Bryce Canyon', 'Bryce', 'Bryce Amphitheater', 'Navajo Loop', 'Queen’s Garden', 'Wall Street', 'Two Bridges', 'Fairyland Loop', 'Peekaboo Loop', 'Rim Trail', 'Mossy Cave', 'Sunrise Point', 'Sunset Point', 'Inspiration Point', 'Bryce Point', 'Rainbow Point', 'Utah'],
 mm={'k': 'D', 'c': [-112.17, 37.64, 'Bryce Canyon'], 'bb': [-113.40, -111.80, 37.05, 37.95],
     'pts': [[-112.2408, 37.4767, 'Rainbow Point', 'poi'], [-112.9871, 37.2002, 'Zion', 'poi'], [-113.0953, 37.6775, 'Cedar City', 'poi']]},
 months=['lo', 'lo', 'lo', 'mid', 'hi', 'hi', 'mid', 'mid', 'hi', 'mid', 'lo', 'lo'],
 legend={'pt': ('Dias amenos para as trilhas, maio, jun. e set.', 'Neve ainda possível, abr. e out., ou tempestades à tarde, jul. e ago.', 'Frio forte, neve e trechos fechados, nov. a mar.'),
         'en': ('Mild days for the trails, May, Jun and Sep', 'Snow still possible, Apr and Oct, or afternoon storms, Jul and Aug', 'Hard cold, snow and closed sections, Nov to Mar'),
         'es': ('Días suaves para los senderos, mayo, jun. y sept.', 'Aún puede nevar, abr. y oct., o tormentas por la tarde, jul. y ago.', 'Mucho frío, nieve y tramos cerrados, nov. a mar.'),
         'fr': ('Journées douces pour les sentiers, mai, juin et sept.', 'Neige encore possible, avr. et oct., ou orages l’après-midi, juil. et août', 'Grand froid, neige et tronçons fermés, nov. à mars')},
)
def _s(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
SRC = [
 ('https://home.nps.gov/brca/planyourvisit/hours.htm', _s(
  'Parque Bryce Canyon: horários, meses cheios e entrada sem reserva', 'Bryce Canyon National Park: hours, busy months and entry without a reservation',
  'Parque Bryce Canyon: horarios, meses llenos y entrada sin reserva', 'Parc de Bryce Canyon : horaires, mois chargés et entrée sans réservation')),
 ('https://www.nps.gov/brca/planyourvisit/fees.htm', _s(
  'Parque Bryce Canyon: preços e passes, consultado em 23/12/2026', 'Bryce Canyon National Park: fees and passes, checked on 23/12/2026',
  'Parque Bryce Canyon: precios y pases, consultado el 23/12/2026', 'Parc de Bryce Canyon : tarifs et pass, consulté le 23/12/2026')),
 ('https://www.nps.gov/aboutus/nonresident-fees.htm', _s(
  'Serviço Nacional de Parques: os 11 parques com taxa para não residentes (08/12/2026)', 'National Park Service: the 11 parks with a nonresident fee (08/12/2026)',
  'Servicio de Parques Nacionales: los 11 parques con tarifa para no residentes (08/12/2026)', 'Service des parcs nationaux : les 11 parcs avec un tarif pour non-résidents (08/12/2026)')),
 ('https://www.doi.gov/node/68416', _s(
  'Departamento do Interior dos EUA: a mudança de 2027 para excursões', 'U.S. Department of the Interior: the 2027 change for tours',
  'Departamento del Interior de EE. UU.: el cambio de 2027 para excursiones', 'Département de l’Intérieur des États-Unis : le changement de 2027 pour les excursions')),
 ('https://www.nps.gov/brca/planyourvisit/shuttle.htm', _s(
  'Parque Bryce Canyon: ônibus gratuito em 2026', 'Bryce Canyon National Park: free shuttle in 2026', 'Parque Bryce Canyon: autobús gratuito en 2026', 'Parc de Bryce Canyon : navette gratuite en 2026')),
 ('https://nps.gov/brca', _s(
  'Parque Bryce Canyon: o ônibus volta em abril de 2027', 'Bryce Canyon National Park: the shuttle returns in April 2027', 'Parque Bryce Canyon: el autobús vuelve en abril de 2027', 'Parc de Bryce Canyon : la navette revient en avril 2027')),
 ('https://home.nps.gov/brca/planyourvisit/qgnavajocombo.htm', _s(
  'Parque Bryce Canyon: Queen’s Garden e Navajo Loop', 'Bryce Canyon National Park: Queen’s Garden and Navajo Loop', 'Parque Bryce Canyon: Queen’s Garden y Navajo Loop', 'Parc de Bryce Canyon : Queen’s Garden et Navajo Loop')),
 ('https://home.nps.gov/thingstodo/the-rim-trail.htm', _s(
  'Serviço Nacional de Parques: Rim Trail', 'National Park Service: Rim Trail', 'Servicio de Parques Nacionales: Rim Trail', 'Service des parcs nationaux : Rim Trail')),
 ('https://www.nps.gov/thingstodo/peekaboo-loop.htm', _s(
  'Serviço Nacional de Parques: Peekaboo Loop', 'National Park Service: Peekaboo Loop', 'Servicio de Parques Nacionales: Peekaboo Loop', 'Service des parcs nationaux : Peekaboo Loop')),
 ('https://www.nps.gov/thingstodo/fairyland-loop.htm', _s(
  'Serviço Nacional de Parques: Fairyland Loop', 'National Park Service: Fairyland Loop', 'Servicio de Parques Nacionales: Fairyland Loop', 'Service des parcs nationaux : Fairyland Loop')),
 ('https://www.nps.gov/thingstodo/mossy-cave-trail.htm', _s(
  'Serviço Nacional de Parques: Mossy Cave', 'National Park Service: Mossy Cave', 'Servicio de Parques Nacionales: Mossy Cave', 'Service des parcs nationaux : Mossy Cave')),
 ('https://www.nps.gov/places/mossy-cave-trailhead-wayside.htm', _s(
  'Serviço Nacional de Parques: o canal de 1892 em Mossy Cave', 'National Park Service: the 1892 canal at Mossy Cave', 'Servicio de Parques Nacionales: el canal de 1892 en Mossy Cave', 'Service des parcs nationaux : le canal de 1892 à Mossy Cave')),
 ('https://www.nps.gov/brca/planyourvisit/viewpoints.htm', _s(
  'Parque Bryce Canyon: mirantes', 'Bryce Canyon National Park: viewpoints', 'Parque Bryce Canyon: miradores', 'Parc de Bryce Canyon : points de vue')),
 ('https://home.nps.gov/tripideas/hiking-in-winter.htm', _s(
  'Serviço Nacional de Parques: trilhas de inverno em Bryce', 'National Park Service: winter hiking at Bryce', 'Servicio de Parques Nacionales: senderos de invierno en Bryce', 'Service des parcs nationaux : randonnée d’hiver à Bryce')),
 ('https://www.nps.gov/brca/planyourvisit/winter.htm?fullweb=1', _s(
  'Parque Bryce Canyon: visita no inverno', 'Bryce Canyon National Park: visiting in winter', 'Parque Bryce Canyon: visita en invierno', 'Parc de Bryce Canyon : visite en hiver')),
 ('https://www.nps.gov/brca/planyourvisit/weather.htm', _s(
  'Parque Bryce Canyon: médias do tempo por mês', 'Bryce Canyon National Park: monthly weather averages', 'Parque Bryce Canyon: medias del tiempo por mes', 'Parc de Bryce Canyon : moyennes météo par mois')),
 ('https://home.nps.gov/brca/planyourvisit/lightningsafety.htm', _s(
  'Parque Bryce Canyon: raios', 'Bryce Canyon National Park: lightning', 'Parque Bryce Canyon: rayos', 'Parc de Bryce Canyon : foudre')),
 ('https://home.nps.gov/brca/planyourvisit/hiking-at-high-altitudes.htm', _s(
  'Parque Bryce Canyon: caminhar na altitude', 'Bryce Canyon National Park: hiking at high altitude', 'Parque Bryce Canyon: caminar en altura', 'Parc de Bryce Canyon : marcher en altitude')),
 ('https://www.nps.gov/brca/planyourvisit/safety.htm', _s(
  'Parque Bryce Canyon: segurança', 'Bryce Canyon National Park: safety', 'Parque Bryce Canyon: seguridad', 'Parc de Bryce Canyon : sécurité')),
 ('https://www.fox13now.com/news/local-news/utahs-national-parks/popular-bryce-canyon-national-park-trail-closed-due-to-mudslides-rockfall', _s(
  'Fox 13: deslizamento fecha a trilha Two Bridges (26/02/2026)', 'Fox 13: slides close the Two Bridges trail (26/02/2026)', 'Fox 13: un desprendimiento cierra el sendero Two Bridges (26/02/2026)', 'Fox 13 : un glissement ferme le sentier Two Bridges (26/02/2026)')),
 ('https://www.kpcw.org/state-regional/2026-08-25/flash-flooding-rockfall-closes-southern-utah-national-park-trails', _s(
  'KPCW: enxurrada fecha trilhas e a Highway 12 (25/08/2026)', 'KPCW: flash flood closes trails and Highway 12 (25/08/2026)', 'KPCW: una riada cierra senderos y la Highway 12 (25/08/2026)', 'KPCW : une crue éclair ferme des sentiers et la Highway 12 (25/08/2026)')),
 ('https://nps.gov/brca/learn/nature/hoodoos.htm', _s(
  'Parque Bryce Canyon: como nascem os hoodoos', 'Bryce Canyon National Park: how hoodoos form', 'Parque Bryce Canyon: cómo nacen los hoodoos', 'Parc de Bryce Canyon : comment naissent les hoodoos')),
 ('https://www.nps.gov/brca/planyourvisit/astrofest.htm', _s(
  'Parque Bryce Canyon: festival de astronomia de 2026', 'Bryce Canyon National Park: 2026 astronomy festival', 'Parque Bryce Canyon: festival de astronomía de 2026', 'Parc de Bryce Canyon : festival d’astronomie 2026')),
 ('https://home.nps.gov/brca/planyourvisit/astronomyprograms.htm', _s(
  'Parque Bryce Canyon: noites de astronomia', 'Bryce Canyon National Park: astronomy programs', 'Parque Bryce Canyon: noches de astronomía', 'Parc de Bryce Canyon : soirées d’astronomie')),
 ('https://www.nps.gov/brca/planyourvisit/campgrounds.htm', _s(
  'Parque Bryce Canyon: campings em 2026', 'Bryce Canyon National Park: campgrounds in 2026', 'Parque Bryce Canyon: campings en 2026', 'Parc de Bryce Canyon : campings en 2026')),
 ('https://www.nps.gov/brca/planyourvisit/directions.htm', _s(
  'Parque Bryce Canyon: como chegar', 'Bryce Canyon National Park: directions', 'Parque Bryce Canyon: cómo llegar', 'Parc de Bryce Canyon : comment venir')),
 ('https://www.visitutah.com/places-to-go/parks-outdoors/bryce-canyon/travel-tips', _s(
  'Turismo de Utah: dicas e caminho para Zion', 'Visit Utah: tips and the road to Zion', 'Turismo de Utah: consejos y camino a Zion', 'Tourisme de l’Utah : conseils et route vers Zion')),
 ('https://www.nps.gov/zion/learn/news/2026-01-05-large-vehicles.htm', _s(
  'Parque Zion: limite para veículos grandes desde 07/06/2026', 'Zion National Park: large vehicle limits since 07/06/2026', 'Parque Zion: límite para vehículos grandes desde el 07/06/2026', 'Parc de Zion : limites pour les grands véhicules depuis le 07/06/2026')),
 ('https://www.nps.gov/brca/learn/news/2026-03-17-visitation-stats.htm', _s(
  'Parque Bryce Canyon: visitantes em 2025 (17/03/2026)', 'Bryce Canyon National Park: visitors in 2025 (17/03/2026)', 'Parque Bryce Canyon: visitantes en 2025 (17/03/2026)', 'Parc de Bryce Canyon : visiteurs en 2025 (17/03/2026)')),
 ('https://www.nps.gov/brca/learn/nature/wildlife.htm', _s(
  'Parque Bryce Canyon: animais', 'Bryce Canyon National Park: wildlife', 'Parque Bryce Canyon: animales', 'Parc de Bryce Canyon : faune')),
 ('https://www.nps.gov/places/000/the-legend-people-wayside.htm', _s(
  'Serviço Nacional de Parques: a lenda dos paiutes', 'National Park Service: the Paiute legend', 'Servicio de Parques Nacionales: la leyenda de los paiutes', 'Service des parcs nationaux : la légende des Paiutes')),
 ('https://www.nps.gov/brca/learn/historyculture/pioneerstory.htm', _s(
  'Parque Bryce Canyon: a história dos colonos', 'Bryce Canyon National Park: a pioneer story', 'Parque Bryce Canyon: la historia de los colonos', 'Parc de Bryce Canyon : l’histoire des colons')),
 ('https://www.nps.gov/brca/learn/historyculture/park_history.htm', _s(
  'Parque Bryce Canyon: história do parque', 'Bryce Canyon National Park: park history', 'Parque Bryce Canyon: historia del parque', 'Parc de Bryce Canyon : histoire du parc')),
 ('https://en.wikipedia.org/wiki/Bryce_Canyon', _s(
  'Wikipédia: Bryce Canyon', 'Wikipedia: Bryce Canyon', 'Wikipedia: Bryce Canyon', 'Wikipédia : Bryce Canyon')),
 ('https://www.gov.uk/foreign-travel-advice/usa', _s(
  'Governo do Reino Unido: conselhos para os Estados Unidos (20/11/2026), consultado em 23/12/2026', 'UK Government: USA travel advice (20/11/2026), checked on 23/12/2026',
  'Gobierno del Reino Unido: consejos para Estados Unidos (20/11/2026), consultado el 23/12/2026', 'Gouvernement du Royaume-Uni : conseils pour les États-Unis (20/11/2026), consulté le 23/12/2026')),
 ('https://www.gov.uk/foreign-travel-advice/usa/safety-and-security', _s(
  'Governo do Reino Unido: segurança nos Estados Unidos', 'UK Government: safety in the USA', 'Gobierno del Reino Unido: seguridad en Estados Unidos', 'Gouvernement du Royaume-Uni : sécurité aux États-Unis')),
 ('https://www.gov.uk/foreign-travel-advice/usa/entry-requirements', _s(
  'Governo do Reino Unido: regras de entrada nos Estados Unidos', 'UK Government: entry requirements for the USA', 'Gobierno del Reino Unido: requisitos de entrada en Estados Unidos', 'Gouvernement du Royaume-Uni : conditions d’entrée aux États-Unis')),
 ('https://travel.state.gov/content/travel/en/us-visas/tourism-visit/visa-waiver-program.html', _s(
  'Departamento de Estado dos EUA: países com isenção de visto', 'U.S. Department of State: Visa Waiver Program countries', 'Departamento de Estado de EE. UU.: países con exención de visado', 'Département d’État des États-Unis : pays exemptés de visa')),
 ('https://travel.state.gov/content/travel/en/us-visas/visa-information-resources/fees/fees-visa-services.html', _s(
  'Departamento de Estado dos EUA: taxas de visto', 'U.S. Department of State: visa fees', 'Departamento de Estado de EE. UU.: tasas de visado', 'Département d’État des États-Unis : frais de visa')),
 ('https://public-inspection.federalregister.gov/2026-20185.pdf', _s(
  'Federal Register: taxa do ESTA para 2027 (01/10/2026)', 'Federal Register: ESTA fee for 2027 (01/10/2026)', 'Federal Register: tasa del ESTA para 2027 (01/10/2026)', 'Federal Register : frais de l’ESTA pour 2027 (01/10/2026)')),
]
def _src(lg): return [(u, t[lg]) for u, t in SRC]

D['pt'] = dict(
 name='Bryce Canyon — os pilares de pedra que o gelo esculpiu',
 headline='Bryce Canyon: preço, trilhas, ônibus grátis e melhor época',
 kick='Parque nacional · Utah',
 resumo='Não precisa reservar para entrar. O carro paga 35 dólares por 7 dias, e quem mora fora dos Estados Unidos soma 100 por pessoa a partir dos 16 anos. Maio, junho e setembro são os melhores meses. O parque passa dos 2.400 metros: suba as trilhas devagar.',
 seo_t='Bryce Canyon: preço, trilhas e melhor época | WAS',
 seo_d='Guia de Bryce Canyon: sem reserva, 35 dólares por carro, taxa de 100 para estrangeiros, Navajo Loop, Queen’s Garden, inverno, altitude e Zion.',
 cats='Trilhas, Parques nacionais, Céu escuro',
 lead='Você chega por uma floresta de pinheiros, plana, sem sinal do que vem depois. Então o chão acaba. Lá embaixo há centenas de pilares cor de laranja, uns grudados nos outros. A trilha desce em zigue-zague entre eles, e em poucos minutos as paredes ficam mais altas que você.',
 alt='Anfiteatro cheio de pilares de pedra laranja, rosa e branca sob a luz baixa do sol, com uma trilha clara à esquerda, pinheiros escuros no fundo e céu azul-claro',
 cap='O anfiteatro de Bryce visto de Sunrise Point.',
 intro=['Bryce fica no sul de Utah. Apesar do nome, não é um cânion: nenhum rio cavou aquilo pelo meio. É uma fila de anfiteatros naturais na beira de um planalto. Os pilares se chamam hoodoos. Dá para visitar por conta própria, de carro.',
        'Com um dia inteiro você vê os quatro mirantes principais e faz a trilha mais famosa. Com dois, cabem Rainbow Point, no fim da estrada, e uma noite de estrelas. Muita gente junta Bryce com Zion, a uma hora e meia ou duas de carro.'],
 facts=[('Onde', 'Sul de Utah, Estados Unidos'), ('Reserva', 'Não precisa para entrar'), ('Entrada', '35 dólares por carro, 7 dias, mais 100 por não residente de 16 anos ou mais (dez. 2026)'),
        ('Temporada', 'maio, junho e setembro'), ('Tempo', '1 a 2 dias'), ('Ônibus grátis', 'de 3 de abril a 18 de outubro em 2026; volta em abril de 2027')],
 stats=[('2.778 m', 'em Rainbow Point, o ponto mais alto'), ('170 noites', 'por ano com gelo e degelo, mais ou menos'), ('60 m', 'a altura a que um hoodoo pode chegar'), ('1,97 milhão', 'visitantes em 2025')],
 todo_p='Toda trilha do anfiteatro começa descendo. A subida fica para o fim, e no ar fino ela pesa mais.',
 todo=[('A mais famosa', 'Queen’s Garden e Navajo Loop', 'São 4,6 km em 2 ou 3 horas, com 191 metros de subida. Desça por Sunrise Point e suba até Sunset Point, no sentido horário. O lado chamado Wall Street, um corredor entre paredões, fecha na época de gelo. O outro, Two Bridges, costuma ficar aberto.'),
       ('Sem descer', 'Rim Trail', 'Segue pela borda por 8,9 km, de Fairyland Point a Bryce Point, e dá para fazer só um pedaço. Entre Sunrise e Sunset Point são 0,8 km de piso liso, quase plano. Inspiration e Bryce Point mostram o anfiteatro do alto.'),
       ('Dia de perna', 'Peekaboo Loop', 'Volta de 8,9 km e 474 metros de subida, em 3 ou 4 horas. Sai de Bryce Point. No verão você divide o caminho com cavalos e mulas.'),
       ('Mais longa', 'Fairyland Loop', 'São 12,9 km e 579 metros de subida, em 4 ou 5 horas. O ônibus não passa em Fairyland Point. Leve toda a água.'),
       ('Curta, fora da entrada', 'Mossy Cave', 'Fica na Highway 12 e tem 1,3 km de ida e volta. No verão há uma cachoeira; no inverno, pingentes de gelo. Não passa pela portaria, mas a entrada vale ali também: deixe o recibo no carro.')],
 map_p='O mapa mostra Bryce Canyon, Rainbow Point, no fim da estrada do parque, Zion, a sudoeste, e Cedar City, que tem o aeroporto mais perto. Posições aproximadas.',
 map_alt='Mapa do sul de Utah com Bryce Canyon, Rainbow Point, Zion e Cedar City',
 when=['Em junho a máxima média é de 24 °C e a mínima, de 7 °C. Em setembro, 21 e 6. Em maio, 18 e 3. Julho chega a 27 °C, mas julho e agosto têm tempestade em 11 ou 12 dias do mês. De maio a setembro o parque enche: chegue cedo.',
       'No inverno há neve sobre a pedra laranja e pouca gente. Janeiro tem máxima de 3 °C, mínima de −9 °C e uns 43 cm de neve. O parque não fecha. Fecham Wall Street, a borda entre Inspiration e Bryce Point e a estrada de Fairyland, só para carros. Depois de nevasca, a estrada principal para na milha 3 até a limpeza. Leve grampos para a sola.'],
 get_p='Não há transporte público até o parque. Quase todos chegam de carro.',
 get=[('De avião', 'Os aeroportos de Las Vegas e de Salt Lake City ficam a cerca de 435 km cada um. Cedar City está a 129 km e St. George, a 201 km. Alugue o carro no aeroporto.'),
      ('Vindo de Zion', 'Conte de uma hora e meia a duas horas, pela UT-9, pela US-89 e pela Highway 12. Veículos com mais de 10,9 metros de comprimento ou 3,45 de altura não cruzam a estrada do túnel de Zion desde 7 de junho de 2026. O desvio soma de 10 a 45 minutos.'),
      ('Dentro do parque', 'O ônibus grátis passa a cada 15 minutos e para nos quatro mirantes. Em 2026 rodou das 8h às 18h, e até as 20h de 9 de maio a 20 de setembro. Não é obrigatório. Carro com 7 metros ou mais não estaciona em vários mirantes nesse horário.')],
 cost=['São 35 dólares por carro, 30 por moto ou 20 por pessoa a pé ou de bicicleta, por 7 dias. Bryce está na lista oficial de 11 parques com taxa extra de 100 dólares para quem não mora no país. Um casal de fora paga 235. O passe anual de não residente custa 250 e livra dessa taxa. Se você vai a Bryce e a Zion, o casal gastaria 470 nas duas entradas: o passe sai bem mais barato. Em 1º de janeiro de 2027, ele deixa de cobrir a taxa nas excursões comerciais por estrada. O parque não aceita dinheiro. O camping custava 30 dólares por noite em 2026, com reserva até 6 meses antes no North Campground. Não achamos preços novos para 2027.',
       'Brasileiros precisam de visto de turista, com taxa de 185 dólares. Britânicos, franceses, espanhóis e portugueses podem viajar com o ESTA, por até 90 dias, a 40,62 dólares. O passaporte tem de valer por toda a estadia. Confirme com a imigração antes de comprar a passagem.'],
 safe=['Os Estados Unidos não classificam o próprio país, então vale o aviso do Reino Unido, que não desaconselha nenhuma área. A página mudou em 20 de novembro de 2026 para retirar um alerta de atrasos nos voos. Ela considera muito provável uma tentativa de atentado no país e diz que o crime violento raramente atinge turistas.',
       'O centro de visitantes está a 2.406 metros e Rainbow Point, a 2.778. Ali o ar tem cerca de 70% do oxigênio do nível do mar. Beba bastante água, evite álcool e volte antes de cansar. Com tontura, dor de cabeça ou enjoo, desça para um lugar mais baixo. Quem tem problema de coração ou pulmão deve falar antes com o médico.',
       'Raios mataram três pessoas no parque em cerca de 20 anos. As tempestades se formam à tarde, sobretudo em julho e agosto. Ouviu trovão? Entre num prédio ou no carro e espere 30 minutos depois do último. Árvore não protege.',
       'A chuva também derruba pedra. Em fevereiro de 2026 um deslizamento fechou Two Bridges. No fim de agosto, uma enxurrada atingiu quatro trilhas, fechou a Highway 12 por algumas horas e deixou duas pessoas no hospital com hipotermia. Veja a página de condições do parque no dia. Use bota com sola de garra. Em emergência, ligue 911.'],
 nature=['A pedra se formou no fundo de um lago antigo, há cerca de 50 milhões de anos. Depois a terra subiu. A água entra nas fendas, congela à noite e cresce 9%, até rachar a rocha. O planalto vira parede, a parede ganha janelas, e a janela que cai deixa um pilar. A chuva arredonda o resto.',
         'O parque lista 59 espécies de mamíferos, 175 de aves e 11 de répteis. Há uapitis, antilocapras e falcões-peregrinos. De noite, sem lua, aparecem milhares de estrelas. São cerca de 100 encontros de astronomia por ano. O festival de 2026 foi de 11 a 13 de junho; a data de 2027 ainda não saiu.'],
 hist=['Os paiutes viveram aqui por centenas de anos. Na história deles, os hoodoos são um povo antigo que o Coiote transformou em pedra por mau comportamento. O nome do parque vem de Ebenezer Bryce, colono que se instalou na região em 1874 e abriu uma estrada para tirar madeira. Dizem que ele achava aquilo um lugar terrível para perder uma vaca.',
       'Em 1892 os colonos terminaram um canal que trouxe água do planalto. Ele passa por Mossy Cave até hoje. O presidente Harding criou o monumento nacional em 8 de junho de 1923, e em 25 de fevereiro de 1928 ele virou parque. O túnel que liga Zion a este lado ficou pronto em 1930.'],
 tl=[('1874', 'Ebenezer Bryce se instala na região.'), ('1923', 'Bryce Canyon vira monumento nacional.'),
     ('1928', 'O monumento vira parque nacional.'), ('2019', 'O parque recebe o título de Parque Internacional de Céu Escuro.')],
 src=_src('pt'),
)
D['en'] = dict(
 name='Bryce Canyon — the stone pillars that ice carved',
 headline='Bryce Canyon: fees, trails, free shuttle and best time to go',
 kick='National park · Utah',
 resumo='You do not need a reservation to enter. A car pays $35 for 7 days, and people who live outside the United States add $100 each from the age of 16. May, June and September are the best months. The park lies above 2,400 metres: take the climbs slowly.',
 seo_t='Bryce Canyon: fees, trails and best time to visit | WAS',
 seo_d='Bryce Canyon guide: no reservation, $35 per car, $100 fee for non-residents, Navajo Loop, Queen’s Garden, winter, altitude and how to add Zion.',
 cats='Trails, National parks, Dark skies',
 lead='You arrive through a flat pine forest, with no hint of what comes next. Then the ground stops. Down below stand hundreds of orange pillars, pressed close together. The trail zigzags down among them, and within minutes the walls are taller than you are.',
 alt='An amphitheatre full of orange, pink and white stone pillars in low sunlight, with a pale trail on the left, dark pines at the back and a light blue sky',
 cap='The Bryce amphitheatre seen from Sunrise Point.',
 intro=['Bryce is in southern Utah. Despite the name, it is not a canyon: no river cut it down the middle. It is a row of natural amphitheatres on the edge of a plateau. The pillars are called hoodoos. You can visit on your own, by car.',
        'In one full day you can see the four main viewpoints and walk the best-known trail. With two, you can add Rainbow Point, at the end of the road, and a night of stars. Many people pair Bryce with Zion, an hour and a half to two hours away by car.'],
 facts=[('Where', 'Southern Utah, United States'), ('Reservation', 'Not needed to enter'), ('Entry', '$35 per car, 7 days, plus $100 per non-resident aged 16 or over (Dec 2026)'),
        ('Season', 'May, June and September'), ('Time', '1 to 2 days'), ('Free shuttle', '3 April to 18 October in 2026; back in April 2027')],
 stats=[('2,778 m', 'at Rainbow Point, the highest spot'), ('170 nights', 'a year of freeze and thaw, roughly'), ('60 m', 'the height a hoodoo can reach'), ('1.97 million', 'visitors in 2025')],
 todo_p='Every trail in the amphitheatre starts by going down. The climb comes last, and thin air makes it harder.',
 todo=[('The best known', 'Queen’s Garden and Navajo Loop', 'It is 4.6 km in 2 to 3 hours, with 191 metres of climbing. Go down at Sunrise Point and come up at Sunset Point, clockwise. The side called Wall Street, a corridor between high walls, closes in the icy season. The other, Two Bridges, normally stays open.'),
       ('Without going down', 'Rim Trail', 'It follows the edge for 8.9 km, from Fairyland Point to Bryce Point, and you can walk just a piece. Between Sunrise and Sunset Point there are 0.8 km of smooth, almost flat path. Inspiration and Bryce Point show the amphitheatre from above.'),
       ('A leg day', 'Peekaboo Loop', 'A circuit of 8.9 km with 474 metres of climbing, in 3 to 4 hours. It starts at Bryce Point. In summer you share the path with horses and mules.'),
       ('Longer', 'Fairyland Loop', 'It is 12.9 km with 579 metres of climbing, in 4 to 5 hours. The shuttle does not go to Fairyland Point. Carry all your water.'),
       ('Short, outside the gate', 'Mossy Cave', 'It is on Highway 12 and measures 1.3 km there and back. In summer there is a waterfall; in winter, icicles. You do not pass the gate, but the entry fee applies here too: leave your receipt in the car.')],
 map_p='The map shows Bryce Canyon, Rainbow Point at the end of the park road, Zion to the south-west and Cedar City, which has the nearest airport. Positions are approximate.',
 map_alt='Map of southern Utah with Bryce Canyon, Rainbow Point, Zion and Cedar City',
 when=['In June the average high is 24 °C and the low 7 °C. In September, 21 and 6. In May, 18 and 3. July reaches 27 °C, but July and August have thunderstorms on 11 or 12 days of the month. From May to September the park is busy: arrive early.',
       'In winter there is snow on the orange rock and few people. January has a high of 3 °C, a low of −9 °C and about 43 cm of snow. The park does not close. What closes is Wall Street, the rim between Inspiration and Bryce Point, and the Fairyland road, to cars only. After a snowstorm the main road stops at mile 3 until it is cleared. Bring grips for your boots.'],
 get_p='There is no public transport to the park. Almost everyone comes by car.',
 get=[('By air', 'Las Vegas and Salt Lake City airports are about 435 km away each. Cedar City is 129 km away and St. George 201 km. Hire a car at the airport.'),
      ('From Zion', 'Allow an hour and a half to two hours, on UT-9, US-89 and Highway 12. Vehicles over 10.9 metres long or 3.45 high have been kept off Zion’s tunnel road since 7 June 2026. The detour adds 10 to 45 minutes.'),
      ('Inside the park', 'The free shuttle comes every 15 minutes and stops at the four viewpoints. In 2026 it ran from 8am to 6pm, and until 8pm from 9 May to 20 September. It is not compulsory. Vehicles of 7 metres or more cannot park at several viewpoints during those hours.')],
 cost=['It is $35 per car, $30 per motorcycle or $20 per person on foot or by bike, for 7 days. Bryce is on the official list of 11 parks with an extra $100 fee for people who do not live in the country. A couple from abroad pays $235. The non-resident annual pass costs $250 and spares you that fee. If you visit both Bryce and Zion, a couple would spend $470 on the two entries: the pass is far cheaper. From 1 January 2027, it no longer covers the fee on commercial road tours. The park takes no cash. Camping cost $30 a night in 2026, with bookings up to 6 months ahead at North Campground. We found no new prices for 2027.',
       'British, French, Spanish and Portuguese visitors can travel on an ESTA, for up to 90 days, at $40.62. Brazilians need a tourist visa, with a $185 fee. Your passport must be valid for the whole stay. Confirm with immigration before you buy a ticket.'],
 safe=['The United States does not rate itself, so we use the United Kingdom’s advice, which does not warn against any area. Its page changed on 20 November 2026 to remove a notice about flight delays. It considers an attempted attack in the country very likely and says violent crime rarely affects tourists.',
       'The visitor centre is at 2,406 metres and Rainbow Point at 2,778. Up there the air holds about 70% of the oxygen at sea level. Drink plenty of water, avoid alcohol and turn back before you tire. If you feel dizzy or sick, or your head aches, go down to lower ground. Anyone with heart or lung trouble should see a doctor first.',
       'Lightning killed three people in the park in about 20 years. Storms build in the afternoon, above all in July and August. Heard thunder? Get into a building or your car and wait 30 minutes after the last clap. Trees do not protect you.',
       'Rain brings down rock too. In February 2026 a slide closed Two Bridges. In late August a flash flood hit four trails, closed Highway 12 for a few hours and put two people in hospital with hypothermia. Check the park’s conditions page on the day. Wear boots with a gripping sole. In an emergency, call 911.'],
 nature=['The rock formed at the bottom of an ancient lake, about 50 million years ago. Then the land rose. Water gets into the cracks, freezes at night and swells by 9%, until the rock splits. The plateau becomes a wall, the wall gets windows, and a window that collapses leaves a pillar. Rain rounds off the rest.',
         'The park lists 59 species of mammals, 175 of birds and 11 of reptiles. There are elk, pronghorn and peregrine falcons. On a moonless night you can see thousands of stars. There are about 100 astronomy sessions a year. The 2026 festival ran from 11 to 13 June; the 2027 date is not out yet.'],
 hist=['The Paiute lived here for hundreds of years. In their story, the hoodoos are an ancient people whom Coyote turned to stone for behaving badly. The park is named after Ebenezer Bryce, a settler who made his home in the area in 1874 and built a road to haul timber. He is said to have called it a terrible place to lose a cow.',
       'In 1892 the settlers finished a canal that brought water from the plateau. It still runs past Mossy Cave. President Harding created the national monument on 8 June 1923, and on 25 February 1928 it became a park. The tunnel linking Zion with this side was completed in 1930.'],
 tl=[('1874', 'Ebenezer Bryce settles in the area.'), ('1923', 'Bryce Canyon becomes a national monument.'),
     ('1928', 'The monument becomes a national park.'), ('2019', 'The park is named an International Dark Sky Park.')],
 src=_src('en'),
)
D['es'] = dict(
 name='Bryce Canyon — los pilares de piedra que talló el hielo',
 headline='Bryce Canyon: precio, senderos, autobús gratis y mejor época',
 kick='Parque nacional · Utah',
 resumo='No hace falta reservar para entrar. El coche paga 35 dólares por 7 días, y quien vive fuera de Estados Unidos suma 100 por persona desde los 16 años. Mayo, junio y septiembre son los mejores meses. El parque pasa de 2400 metros: sube los senderos despacio.',
 seo_t='Bryce Canyon: precio, senderos y mejor época | WAS',
 seo_d='Guía de Bryce Canyon: sin reserva, 35 dólares por coche, tasa de 100 para extranjeros, Navajo Loop, Queen’s Garden, invierno, altura y Zion.',
 cats='Senderos, Parques nacionales, Cielo oscuro',
 lead='Llegas por un bosque de pinos, llano, sin señal de lo que viene después. Entonces el suelo se acaba. Allá abajo hay cientos de pilares de color naranja, pegados unos a otros. El sendero baja en zigzag entre ellos, y en pocos minutos las paredes son más altas que tú.',
 alt='Anfiteatro lleno de pilares de piedra naranja, rosa y blanca con luz baja del sol, con un sendero claro a la izquierda, pinos oscuros al fondo y cielo azul claro',
 cap='El anfiteatro de Bryce visto desde Sunrise Point.',
 intro=['Bryce está en el sur de Utah. A pesar del nombre, no es un cañón: ningún río lo excavó por el medio. Es una fila de anfiteatros naturales en el borde de una meseta. Los pilares se llaman hoodoos. Puedes visitarlo por tu cuenta, en coche.',
        'Con un día entero ves los cuatro miradores principales y haces el sendero más famoso. Con dos, caben Rainbow Point, al final de la carretera, y una noche de estrellas. Mucha gente une Bryce con Zion, a una hora y media o dos en coche.'],
 facts=[('Dónde', 'Sur de Utah, Estados Unidos'), ('Reserva', 'No hace falta para entrar'), ('Entrada', '35 dólares por coche, 7 días, más 100 por no residente de 16 años o más (dic. 2026)'),
        ('Temporada', 'mayo, junio y septiembre'), ('Tiempo', '1 a 2 días'), ('Autobús gratis', 'del 3 de abril al 18 de octubre en 2026; vuelve en abril de 2027')],
 stats=[('2778 m', 'en Rainbow Point, el punto más alto'), ('170 noches', 'al año con hielo y deshielo, más o menos'), ('60 m', 'la altura que puede alcanzar un hoodoo'), ('1,97 millones', 'visitantes en 2025')],
 todo_p='Todos los senderos del anfiteatro empiezan bajando. La subida queda para el final, y con el aire fino pesa más.',
 todo=[('El más famoso', 'Queen’s Garden y Navajo Loop', 'Son 4,6 km en 2 o 3 horas, con 191 metros de subida. Baja por Sunrise Point y sube hasta Sunset Point, en el sentido de las agujas del reloj. El lado llamado Wall Street, un pasillo entre paredones, cierra en la época de hielo. El otro, Two Bridges, suele seguir abierto.'),
       ('Sin bajar', 'Rim Trail', 'Sigue el borde durante 8,9 km, de Fairyland Point a Bryce Point, y puedes hacer solo un trozo. Entre Sunrise y Sunset Point hay 0,8 km de piso liso, casi llano. Inspiration y Bryce Point enseñan el anfiteatro desde arriba.'),
       ('Día de piernas', 'Peekaboo Loop', 'Vuelta de 8,9 km y 474 metros de subida, en 3 o 4 horas. Sale de Bryce Point. En verano compartes el camino con caballos y mulas.'),
       ('Más largo', 'Fairyland Loop', 'Son 12,9 km y 579 metros de subida, en 4 o 5 horas. El autobús no pasa por Fairyland Point. Lleva toda el agua.'),
       ('Corto, fuera de la entrada', 'Mossy Cave', 'Está en la Highway 12 y tiene 1,3 km de ida y vuelta. En verano hay una cascada; en invierno, carámbanos. No pasas por la caseta, pero allí también se paga la entrada: deja el recibo en el coche.')],
 map_p='El mapa muestra Bryce Canyon, Rainbow Point, al final de la carretera del parque, Zion, al suroeste, y Cedar City, que tiene el aeropuerto más cercano. Posiciones aproximadas.',
 map_alt='Mapa del sur de Utah con Bryce Canyon, Rainbow Point, Zion y Cedar City',
 when=['En junio la máxima media es de 24 °C y la mínima, de 7 °C. En septiembre, 21 y 6. En mayo, 18 y 3. Julio llega a 27 °C, pero julio y agosto tienen tormenta en 11 o 12 días del mes. De mayo a septiembre el parque se llena: llega temprano.',
       'En invierno hay nieve sobre la piedra naranja y poca gente. Enero tiene una máxima de 3 °C, una mínima de −9 °C y unos 43 cm de nieve. El parque no cierra. Cierran Wall Street, el borde entre Inspiration y Bryce Point y la carretera de Fairyland, solo para coches. Tras una nevada fuerte, la carretera principal se corta en la milla 3 hasta que la limpian. Lleva crampones ligeros para la suela.'],
 get_p='No hay transporte público hasta el parque. Casi todos llegan en coche.',
 get=[('En avión', 'Los aeropuertos de Las Vegas y de Salt Lake City están a unos 435 km cada uno. Cedar City queda a 129 km y St. George, a 201 km. Alquila el coche en el aeropuerto.'),
      ('Desde Zion', 'Calcula de una hora y media a dos horas, por la UT-9, la US-89 y la Highway 12. Los vehículos de más de 10,9 metros de largo o 3,45 de alto no cruzan la carretera del túnel de Zion desde el 7 de junio de 2026. El desvío suma de 10 a 45 minutos.'),
      ('Dentro del parque', 'El autobús gratis pasa cada 15 minutos y para en los cuatro miradores. En 2026 circuló de 8 a 18 h, y hasta las 20 h del 9 de mayo al 20 de septiembre. No es obligatorio. Los vehículos de 7 metros o más no pueden aparcar en varios miradores en ese horario.')],
 cost=['Son 35 dólares por coche, 30 por moto o 20 por persona a pie o en bicicleta, por 7 días. Bryce está en la lista oficial de 11 parques con tasa extra de 100 dólares para quien no vive en el país. Una pareja de fuera paga 235. El pase anual de no residente cuesta 250 y te libra de esa tasa. Si vas a Bryce y a Zion, una pareja gastaría 470 en las dos entradas: el pase sale mucho más barato. Desde el 1 de enero de 2027, deja de cubrir la tasa en las excursiones comerciales por carretera. El parque no acepta efectivo. El camping costaba 30 dólares por noche en 2026, con reserva hasta 6 meses antes en North Campground. No encontramos precios nuevos para 2027.',
       'Españoles, franceses, portugueses y británicos pueden viajar con el ESTA, por hasta 90 días, a 40,62 dólares. Los brasileños necesitan visado de turista, con una tasa de 185 dólares. El pasaporte debe valer para toda la estancia. Confírmalo con inmigración antes de comprar el billete.'],
 safe=['Estados Unidos no clasifica a su propio país, así que vale el aviso del Reino Unido, que no desaconseja ninguna zona. Su página cambió el 20 de noviembre de 2026 para quitar una alerta de retrasos en los vuelos. Considera muy probable un intento de atentado en el país y dice que el crimen violento rara vez afecta a turistas.',
       'El centro de visitantes está a 2406 metros y Rainbow Point, a 2778. Allí el aire tiene cerca del 70% del oxígeno del nivel del mar. Bebe mucha agua, evita el alcohol y vuelve antes de cansarte. Con mareo, dolor de cabeza o náuseas, baja a un lugar menos alto. Quien tenga problemas de corazón o de pulmón debe hablar antes con su médico.',
       'Los rayos mataron a tres personas en el parque en unos 20 años. Las tormentas se forman por la tarde, sobre todo en julio y agosto. ¿Oíste un trueno? Entra en un edificio o en el coche y espera 30 minutos después del último. Un árbol no protege.',
       'La lluvia también tira piedras. En febrero de 2026 un desprendimiento cerró Two Bridges. A finales de agosto, una riada alcanzó cuatro senderos, cerró la Highway 12 unas horas y dejó a dos personas en el hospital con hipotermia. Mira la página de condiciones del parque ese mismo día. Usa botas con suela de agarre. En una emergencia, llama al 911.'],
 nature=['La piedra se formó en el fondo de un lago antiguo, hace unos 50 millones de años. Después la tierra subió. El agua entra en las grietas, se congela de noche y crece un 9%, hasta partir la roca. La meseta se vuelve pared, la pared gana ventanas, y la ventana que cae deja un pilar. La lluvia redondea el resto.',
         'El parque cuenta 59 especies de mamíferos, 175 de aves y 11 de reptiles. Hay uapitíes, berrendos y halcones peregrinos. De noche, sin luna, aparecen miles de estrellas. Hay unas 100 sesiones de astronomía al año. El festival de 2026 fue del 11 al 13 de junio; la fecha de 2027 aún no ha salido.'],
 hist=['Los paiutes vivieron aquí durante cientos de años. En su relato, los hoodoos son un pueblo antiguo que el Coyote convirtió en piedra por portarse mal. El nombre del parque viene de Ebenezer Bryce, un colono que se instaló en la zona en 1874 y abrió un camino para sacar madera. Dicen que le parecía un lugar terrible para perder una vaca.',
       'En 1892 los colonos terminaron un canal que trajo agua de la meseta. Todavía pasa por Mossy Cave. El presidente Harding creó el monumento nacional el 8 de junio de 1923, y el 25 de febrero de 1928 pasó a ser parque. El túnel que une Zion con este lado se terminó en 1930.'],
 tl=[('1874', 'Ebenezer Bryce se instala en la zona.'), ('1923', 'Bryce Canyon se convierte en monumento nacional.'),
     ('1928', 'El monumento pasa a ser parque nacional.'), ('2019', 'El parque recibe el título de Parque Internacional de Cielo Oscuro.')],
 src=_src('es'),
)
D['fr'] = dict(
 name='Bryce Canyon — les piliers de pierre que le gel a sculptés',
 headline='Bryce Canyon : prix, sentiers, navette gratuite et meilleure saison',
 kick='Parc national · Utah',
 resumo='Aucune réservation pour entrer. Une voiture paie 35 dollars pour 7 jours, et qui vit hors des États-Unis ajoute 100 par personne dès 16 ans. Mai, juin et septembre sont les meilleurs mois. Le parc dépasse 2 400 mètres : montez doucement.',
 seo_t='Bryce Canyon : prix, sentiers et meilleure saison | WAS',
 seo_d='Guide de Bryce Canyon : sans réservation, 35 dollars par voiture, 100 de plus pour les étrangers, Navajo Loop, Queen’s Garden, hiver, altitude, Zion.',
 cats='Sentiers, Parcs nationaux, Ciel étoilé',
 lead='Vous arrivez par une forêt de pins, plate, sans rien qui annonce la suite. Puis le sol s’arrête. En bas se dressent des centaines de piliers orange, serrés les uns contre les autres. Le sentier descend en lacets entre eux, et en quelques minutes les parois sont plus hautes que vous.',
 alt='Amphithéâtre rempli de piliers de pierre orange, rose et blanche sous une lumière rasante, avec un sentier clair à gauche, des pins sombres au fond et un ciel bleu clair',
 cap='L’amphithéâtre de Bryce vu de Sunrise Point.',
 intro=['Bryce se trouve dans le sud de l’Utah. Malgré son nom, ce n’est pas un canyon : aucune rivière ne l’a creusé par le milieu. C’est une rangée d’amphithéâtres naturels au bord d’un plateau. Les piliers s’appellent des hoodoos. Vous pouvez le visiter seul, en voiture.',
        'En une journée entière, vous voyez les quatre grands points de vue et faites le sentier le plus connu. En deux, vous ajoutez Rainbow Point, au bout de la route, et une nuit d’étoiles. Beaucoup associent Bryce à Zion, à une heure et demie ou deux heures de voiture.'],
 facts=[('Où', 'Sud de l’Utah, États-Unis'), ('Réservation', 'Pas nécessaire pour entrer'), ('Entrée', '35 dollars par voiture, 7 jours, plus 100 par non-résident de 16 ans ou plus (déc. 2026)'),
        ('Saison', 'mai, juin et septembre'), ('Durée', '1 à 2 jours'), ('Navette gratuite', 'du 3 avril au 18 octobre en 2026 ; retour en avril 2027')],
 stats=[('2 778 m', 'à Rainbow Point, le point le plus haut'), ('170 nuits', 'par an de gel et de dégel, à peu près'), ('60 m', 'la hauteur que peut atteindre un hoodoo'), ('1,97 million', 'de visiteurs en 2025')],
 todo_p='Tous les sentiers de l’amphithéâtre commencent par descendre. La montée vient à la fin, et l’air rare la rend plus dure.',
 todo=[('Le plus connu', 'Queen’s Garden et Navajo Loop', 'Il y a 4,6 km en 2 ou 3 heures, avec 191 mètres de montée. Descendez à Sunrise Point et remontez à Sunset Point, dans le sens des aiguilles d’une montre. Le côté appelé Wall Street, un couloir entre de hautes parois, ferme à la saison du gel. L’autre, Two Bridges, reste en général ouvert.'),
       ('Sans descendre', 'Rim Trail', 'Il suit le bord sur 8,9 km, de Fairyland Point à Bryce Point, et vous pouvez n’en faire qu’un morceau. Entre Sunrise et Sunset Point, il y a 0,8 km de chemin lisse, presque plat. Inspiration et Bryce Point montrent l’amphithéâtre d’en haut.'),
       ('Pour les jambes', 'Peekaboo Loop', 'Une boucle de 8,9 km avec 474 mètres de montée, en 3 ou 4 heures. Elle part de Bryce Point. En été, vous partagez le chemin avec des chevaux et des mules.'),
       ('Plus long', 'Fairyland Loop', 'Il y a 12,9 km et 579 mètres de montée, en 4 ou 5 heures. La navette ne dessert pas Fairyland Point. Emportez toute votre eau.'),
       ('Court, hors de l’entrée', 'Mossy Cave', 'Il se trouve sur la Highway 12 et fait 1,3 km aller-retour. En été, il y a une cascade ; en hiver, des stalactites de glace. Vous ne passez pas au guichet, mais l’entrée est due ici aussi : laissez le reçu dans la voiture.')],
 map_p='La carte montre Bryce Canyon, Rainbow Point, au bout de la route du parc, Zion, au sud-ouest, et Cedar City, qui a l’aéroport le plus proche. Positions approximatives.',
 map_alt='Carte du sud de l’Utah avec Bryce Canyon, Rainbow Point, Zion et Cedar City',
 when=['En juin, la maximale moyenne est de 24 °C et la minimale de 7 °C. En septembre, 21 et 6. En mai, 18 et 3. Juillet atteint 27 °C, mais juillet et août ont des orages 11 ou 12 jours par mois. De mai à septembre, le parc se remplit : arrivez tôt.',
       'En hiver, il y a de la neige sur la pierre orange et peu de monde. Janvier a une maximale de 3 °C, une minimale de −9 °C et environ 43 cm de neige. Le parc ne ferme pas. Ferment Wall Street, le bord entre Inspiration et Bryce Point et la route de Fairyland, aux voitures seulement. Après une tempête de neige, la route principale s’arrête au mile 3 jusqu’au déneigement. Prenez des crampons légers pour vos semelles.'],
 get_p='Aucun transport public ne va jusqu’au parc. Presque tout le monde vient en voiture.',
 get=[('En avion', 'Les aéroports de Las Vegas et de Salt Lake City sont à environ 435 km chacun. Cedar City est à 129 km et St. George à 201 km. Louez la voiture à l’aéroport.'),
      ('Depuis Zion', 'Comptez une heure et demie à deux heures, par l’UT-9, l’US-89 et la Highway 12. Les véhicules de plus de 10,9 mètres de long ou 3,45 de haut ne passent plus sur la route du tunnel de Zion depuis le 7 juin 2026. Le détour ajoute 10 à 45 minutes.'),
      ('Dans le parc', 'La navette gratuite passe toutes les 15 minutes et s’arrête aux quatre points de vue. En 2026, elle a roulé de 8 h à 18 h, et jusqu’à 20 h du 9 mai au 20 septembre. Elle n’est pas obligatoire. Les véhicules de 7 mètres ou plus ne peuvent pas stationner à plusieurs points de vue à ces heures.')],
 cost=['C’est 35 dollars par voiture, 30 par moto ou 20 par personne à pied ou à vélo, pour 7 jours. Bryce figure sur la liste officielle des 11 parcs avec un supplément de 100 dollars pour qui ne vit pas dans le pays. Un couple venu de l’étranger paie 235. Le pass annuel des non-résidents coûte 250 et vous évite ce supplément. Si vous allez à Bryce et à Zion, un couple dépenserait 470 pour les deux entrées : le pass revient bien moins cher. À partir du 1er janvier 2027, il ne couvre plus le supplément dans les excursions commerciales par la route. Le parc n’accepte pas les espèces. Le camping coûtait 30 dollars la nuit en 2026, avec réservation jusqu’à 6 mois à l’avance à North Campground. Nous n’avons pas trouvé de nouveaux prix pour 2027.',
       'Français, Espagnols, Portugais et Britanniques peuvent voyager avec l’ESTA, pour 90 jours au plus, à 40,62 dollars. Les Brésiliens ont besoin d’un visa de tourisme, avec des frais de 185 dollars. Le passeport doit être valable pendant tout le séjour. Vérifiez auprès de l’immigration avant d’acheter le billet.'],
 safe=['Les États-Unis ne classent pas leur propre pays ; nous prenons donc l’avis du Royaume-Uni, qui ne déconseille aucune zone. Sa page a changé le 20 novembre 2026 pour retirer une alerte sur des retards de vols. Elle juge très probable une tentative d’attentat dans le pays et dit que les crimes violents touchent rarement les touristes.',
       'Le centre des visiteurs est à 2 406 mètres et Rainbow Point à 2 778. Là-haut, l’air contient environ 70 % de l’oxygène du niveau de la mer. Buvez beaucoup d’eau, évitez l’alcool et faites demi-tour avant d’être fatigué. En cas de vertige, de mal de tête ou de nausée, descendez plus bas. Si vous avez un problème de cœur ou de poumons, parlez-en d’abord à votre médecin.',
       'La foudre a tué trois personnes dans le parc en environ 20 ans. Les orages se forment l’après-midi, surtout en juillet et en août. Vous entendez le tonnerre ? Entrez dans un bâtiment ou dans la voiture et attendez 30 minutes après le dernier coup. Un arbre ne protège pas.',
       'La pluie fait aussi tomber des pierres. En février 2026, un glissement a fermé Two Bridges. Fin août, une crue éclair a touché quatre sentiers, fermé la Highway 12 quelques heures et envoyé deux personnes à l’hôpital en hypothermie. Regardez la page des conditions du parc le jour même. Portez des chaussures à semelle crantée. En cas d’urgence, appelez le 911.'],
 nature=['La pierre s’est formée au fond d’un ancien lac, il y a environ 50 millions d’années. Puis la terre s’est soulevée. L’eau entre dans les fissures, gèle la nuit et gonfle de 9 %, jusqu’à fendre la roche. Le plateau devient un mur, le mur se perce de fenêtres, et la fenêtre qui s’effondre laisse un pilier. La pluie arrondit le reste.',
         'Le parc recense 59 espèces de mammifères, 175 d’oiseaux et 11 de reptiles. Il y a des wapitis, des antilopes d’Amérique et des faucons pèlerins. La nuit, sans lune, on voit des milliers d’étoiles. Il y a environ 100 soirées d’astronomie par an. Le festival de 2026 a eu lieu du 11 au 13 juin ; la date de 2027 n’est pas encore sortie.'],
 hist=['Les Paiutes ont vécu ici pendant des centaines d’années. Dans leur récit, les hoodoos sont un peuple ancien que Coyote changea en pierre pour sa mauvaise conduite. Le parc tient son nom d’Ebenezer Bryce, un colon installé dans la région en 1874, qui ouvrit une route pour sortir le bois. On raconte qu’il y voyait un endroit terrible pour perdre une vache.',
       'En 1892, les colons achevèrent un canal qui amena l’eau du plateau. Il passe encore à Mossy Cave. Le président Harding créa le monument national le 8 juin 1923, et le 25 février 1928 il devint un parc. Le tunnel qui relie Zion à ce côté fut terminé en 1930.'],
 tl=[('1874', 'Ebenezer Bryce s’installe dans la région.'), ('1923', 'Bryce Canyon devient monument national.'),
     ('1928', 'Le monument devient parc national.'), ('2019', 'Le parc reçoit le titre de Parc international de ciel étoilé.')],
 src=_src('fr'),
)
