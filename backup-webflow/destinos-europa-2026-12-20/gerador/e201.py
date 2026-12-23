# Arches e Canyonlands, Moab, Utah, conta 2, 23/12/2026. Os EUA não dão nível de aviso para si mesmos; Reino Unido não desaconselha nenhuma área (página de 20/11/2026). Arches sem reserva de horário em 2026 (NPS, 18/02/2026); nenhum anúncio achado para 2027. Nenhum dos dois parques está na lista da taxa de US$ 100 para não residentes (NPS, 08/12/2026).
D = dict(
 data='2026-12-23', slug='arches-canyonlands-moab', cc='US', geo=(38.7435, -109.4993), key='Delicate_Arch_sunset-62ef88d3',
 continente='238e0940e5cb58e657aef7cd81ef2c80',
 photo_author='Ymaup', photo_lic='CC BY-SA 3.0', photo_page='https://commons.wikimedia.org/wiki/File:Delicate_Arch_sunset.jpg',
 photo_file='Delicate Arch sunset.jpg', icon='parque-nacional', explorers=[],
 sameAs=['https://en.wikipedia.org/wiki/Arches_National_Park', 'https://en.wikipedia.org/wiki/Canyonlands_National_Park', 'https://www.nps.gov/arch/', 'https://www.nps.gov/cany/'],
 alt_names=['Arches National Park', 'Canyonlands National Park', 'Arches', 'Canyonlands', 'Parque Nacional dos Arcos', 'Parque Nacional de los Arcos', 'Parc national des Arches', 'Parque Nacional Canyonlands', 'Parque Nacional Tierra de Cañones', 'Moab', 'Delicate Arch', 'Mesa Arch', 'Landscape Arch', 'Fiery Furnace', 'Island in the Sky', 'The Needles', 'The Maze', 'White Rim Road', 'Dead Horse Point', 'Utah'],
 mm={'k': 'D', 'c': [-109.4993, 38.7435, 'Delicate Arch'], 'bb': [-110.05, -109.3, 38.25, 38.9],
     'pts': [[-109.8637, 38.3879, 'Mesa Arch', 'poi'], [-109.7422, 38.5083, 'Dead Horse Point', 'poi'], [-109.7535, 38.7577, 'CNY', 'poi']]},
 months=['lo', 'lo', 'mid', 'hi', 'hi', 'mid', 'lo', 'lo', 'hi', 'hi', 'mid', 'lo'],
 legend={'pt': ('Dias bons para caminhar, abr., maio, set. e out.', 'Mais frio, mar. e nov., ou já muito quente, jun.', 'Calorão com tempestades, jul. e ago., ou frio, dez. a fev.'),
         'en': ('Good days for walking, Apr, May, Sep and Oct', 'Colder, Mar and Nov, or already very hot, Jun', 'Fierce heat and storms, Jul and Aug, or cold, Dec to Feb'),
         'es': ('Buenos días para caminar, abr., mayo, sept. y oct.', 'Más frío, mar. y nov., o ya mucho calor, jun.', 'Mucho calor y tormentas, jul. y ago., o frío, dic. a feb.'),
         'fr': ('Bonnes journées pour marcher, avr., mai, sept. et oct.', 'Plus froid, mars et nov., ou déjà très chaud, juin', 'Forte chaleur et orages, juil. et août, ou froid, déc. à fév.')},
)
def _s(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
SRC = [
 ('https://www.gov.uk/foreign-travel-advice/usa', _s(
  'Governo do Reino Unido: conselhos para os Estados Unidos (20/11/2026), consultado em 23/12/2026',
  'UK Government: USA travel advice (20/11/2026), checked on 23/12/2026',
  'Gobierno del Reino Unido: consejos para Estados Unidos (20/11/2026), consultado el 23/12/2026',
  'Gouvernement du Royaume-Uni : conseils pour les États-Unis (20/11/2026), consulté le 23/12/2026')),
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
 ('https://www.nps.gov/arch/learn/news/news02182026.htm', _s(
  'Parque Nacional Arches: sem reserva de horário em 2026 (18/02/2026)', 'Arches National Park: no timed entry in 2026 (18/02/2026)', 'Parque Nacional Arches: sin reserva de horario en 2026 (18/02/2026)', 'Parc national des Arches : pas de réservation d’horaire en 2026 (18/02/2026)')),
 ('https://www.nps.gov/arch/planyourvisit/fees.htm', _s(
  'Parque Nacional Arches: taxas e passes, consultado em 23/12/2026', 'Arches National Park: fees and passes, checked on 23/12/2026', 'Parque Nacional Arches: tarifas y pases, consultado el 23/12/2026', 'Parc national des Arches : tarifs et pass, consulté le 23/12/2026')),
 ('https://www.nps.gov/cany/planyourvisit/fees.htm?pubDate=20250816', _s(
  'Parque Nacional Canyonlands: taxas e passes, consultado em 23/12/2026', 'Canyonlands National Park: fees and passes, checked on 23/12/2026', 'Parque Nacional Canyonlands: tarifas y pases, consultado el 23/12/2026', 'Parc national de Canyonlands : tarifs et pass, consulté le 23/12/2026')),
 ('https://www.nps.gov/aboutus/nonresident-fees.htm', _s(
  'Serviço Nacional de Parques: os 11 parques com taxa para não residentes (08/12/2026)', 'National Park Service: the 11 parks with a nonresident fee (08/12/2026)', 'Servicio de Parques Nacionales: los 11 parques con tarifa para no residentes (08/12/2026)', 'Service des parcs nationaux : les 11 parcs avec un tarif pour non-résidents (08/12/2026)')),
 ('https://www.nps.gov/arch/planyourvisit/conditions.htm', _s(
  'Parque Nacional Arches: filas e condições (18/03/2026)', 'Arches National Park: queues and conditions (18/03/2026)', 'Parque Nacional Arches: colas y condiciones (18/03/2026)', 'Parc national des Arches : files et conditions (18/03/2026)')),
 ('https://home.nps.gov/arch/planyourvisit/delicate-arch.htm', _s(
  'Parque Nacional Arches: Delicate Arch', 'Arches National Park: Delicate Arch', 'Parque Nacional Arches: Delicate Arch', 'Parc national des Arches : Delicate Arch')),
 ('https://www.nps.gov/places/wolfe-ranch-trailhead.htm', _s(
  'Serviço Nacional de Parques: início da trilha em Wolfe Ranch', 'National Park Service: Wolfe Ranch trailhead', 'Servicio de Parques Nacionales: inicio del sendero en Wolfe Ranch', 'Service des parcs nationaux : départ du sentier à Wolfe Ranch')),
 ('https://www.nps.gov/arch/planyourvisit/fiery-furnace-permit.htm', _s(
  'Parque Nacional Arches: permissão para a Fiery Furnace (07/12/2026)', 'Arches National Park: Fiery Furnace permits (07/12/2026)', 'Parque Nacional Arches: permiso para Fiery Furnace (07/12/2026)', 'Parc national des Arches : permis pour Fiery Furnace (07/12/2026)')),
 ('https://www.nps.gov/arch/planyourvisit/fiery-furnace-hike.htm', _s(
  'Parque Nacional Arches: Fiery Furnace com guarda-parque', 'Arches National Park: ranger-led Fiery Furnace hikes', 'Parque Nacional Arches: Fiery Furnace con guardaparque', 'Parc national des Arches : Fiery Furnace avec un ranger')),
 ('https://www.recreation.gov/ticket/facility/234668', _s(
  'Recreation.gov: reservas da Fiery Furnace', 'Recreation.gov: Fiery Furnace bookings', 'Recreation.gov: reservas de Fiery Furnace', 'Recreation.gov : réservations pour Fiery Furnace')),
 ('https://www.nps.gov/arch/planyourvisit/weather.htm', _s(
  'Parque Nacional Arches: clima mês a mês', 'Arches National Park: weather month by month', 'Parque Nacional Arches: clima mes a mes', 'Parc national des Arches : climat mois par mois')),
 ('https://www.nps.gov/arch/planyourvisit/safety.htm', _s(
  'Parque Nacional Arches: segurança', 'Arches National Park: safety', 'Parque Nacional Arches: seguridad', 'Parc national des Arches : sécurité')),
 ('https://www.nps.gov/arch/learn/news/08042026.htm', _s(
  'Parques Arches e Canyonlands: resgates por calor em 2026 (04/08/2026)', 'Arches and Canyonlands: heat rescues in 2026 (04/08/2026)', 'Parques Arches y Canyonlands: rescates por calor en 2026 (04/08/2026)', 'Parcs des Arches et de Canyonlands : secours liés à la chaleur en 2026 (04/08/2026)')),
 ('https://kutv.com/news/local/flooding-closes-delicate-arch-trail-and-viewpoints-at-arches-national-park', _s(
  'KUTV: enchente fecha a trilha de Delicate Arch (02/11/2026)', 'KUTV: flooding closes the Delicate Arch trail (02/11/2026)', 'KUTV: una riada cierra el sendero de Delicate Arch (02/11/2026)', 'KUTV : une crue ferme le sentier de Delicate Arch (02/11/2026)')),
 ('https://www.nps.gov/cany/planyourvisit/directions.htm', _s(
  'Parque Nacional Canyonlands: como chegar a cada parte', 'Canyonlands National Park: directions to each district', 'Parque Nacional Canyonlands: cómo llegar a cada zona', 'Parc national de Canyonlands : accès à chaque secteur')),
 ('https://home.nps.gov/cany/planyourvisit/canyonlands-planning-guide.htm', _s(
  'Parque Nacional Canyonlands: guia de planejamento (08/04/2026)', 'Canyonlands National Park: planning guide (08/04/2026)', 'Parque Nacional Canyonlands: guía de planificación (08/04/2026)', 'Parc national de Canyonlands : guide de préparation (08/04/2026)')),
 ('https://www.nps.gov/cany/planyourvisit/permitsandreservations.htm', _s(
  'Parque Nacional Canyonlands: permissões e reservas', 'Canyonlands National Park: permits and reservations', 'Parque Nacional Canyonlands: permisos y reservas', 'Parc national de Canyonlands : permis et réservations')),
 ('https://www.nps.gov/cany/planyourvisit/dayusepermits.htm', _s(
  'Parque Nacional Canyonlands: permissão de um dia (20/05/2026)', 'Canyonlands National Park: day-use permits (20/05/2026)', 'Parque Nacional Canyonlands: permiso de un día (20/05/2026)', 'Parc national de Canyonlands : permis à la journée (20/05/2026)')),
 ('https://www.recreation.gov/permits/4675315', _s(
  'Recreation.gov: permissão para dormir em Canyonlands', 'Recreation.gov: Canyonlands overnight permits', 'Recreation.gov: permiso para dormir en Canyonlands', 'Recreation.gov : permis pour la nuit à Canyonlands')),
 ('https://www.nps.gov/cany/planyourvisit/whiterimroad.htm', _s(
  'Parque Nacional Canyonlands: White Rim Road (13/07/2026)', 'Canyonlands National Park: White Rim Road (13/07/2026)', 'Parque Nacional Canyonlands: White Rim Road (13/07/2026)', 'Parc national de Canyonlands : White Rim Road (13/07/2026)')),
 ('https://home.nps.gov/cany/planyourvisit/road-conditions.htm', _s(
  'Parque Nacional Canyonlands: estado das estradas (nov. 2026)', 'Canyonlands National Park: road conditions (Nov 2026)', 'Parque Nacional Canyonlands: estado de las carreteras (nov. 2026)', 'Parc national de Canyonlands : état des routes (nov. 2026)')),
 ('https://home.nps.gov/cany/planyourvisit/hiking.htm', _s(
  'Parque Nacional Canyonlands: trilhas (18/03/2026)', 'Canyonlands National Park: hiking (18/03/2026)', 'Parque Nacional Canyonlands: senderos (18/03/2026)', 'Parc national de Canyonlands : sentiers (18/03/2026)')),
 ('https://www.nps.gov/places/mesa-arch.htm', _s(
  'Serviço Nacional de Parques: Mesa Arch', 'National Park Service: Mesa Arch', 'Servicio de Parques Nacionales: Mesa Arch', 'Service des parcs nationaux : Mesa Arch')),
 ('https://www.visitutah.com/Places-To-Go/Parks-Outdoors/Canyonlands/travel-tips', _s(
  'Visit Utah: estradas para Canyonlands', 'Visit Utah: roads to Canyonlands', 'Visit Utah: carreteras a Canyonlands', 'Visit Utah : routes vers Canyonlands')),
 ('https://stateparks.utah.gov/parks/dead-horse/park-fees/', _s(
  'Parques Estaduais de Utah: Dead Horse Point, preço e horário', 'Utah State Parks: Dead Horse Point, fees and hours', 'Parques Estatales de Utah: Dead Horse Point, precio y horario', 'Parcs d’État de l’Utah : Dead Horse Point, prix et horaires')),
 ('https://www.discovermoab.com/places-to-go/state-parks/dead-horse-point-state-park/', _s(
  'Discover Moab: Dead Horse Point', 'Discover Moab: Dead Horse Point', 'Discover Moab: Dead Horse Point', 'Discover Moab : Dead Horse Point')),
 ('https://www.kpcw.org/state-regional/2026-06-18/commercial-flights-from-salt-lake-to-moab-begin-oct-1', _s(
  'KPCW: voos de Salt Lake City e Denver para Moab (18/06/2026)', 'KPCW: flights from Salt Lake City and Denver to Moab (18/06/2026)', 'KPCW: vuelos de Salt Lake City y Denver a Moab (18/06/2026)', 'KPCW : vols de Salt Lake City et Denver vers Moab (18/06/2026)')),
 ('https://www.nps.gov/articles/arch-quick-facts.htm', _s(
  'Serviço Nacional de Parques: Arches em números', 'National Park Service: Arches quick facts', 'Servicio de Parques Nacionales: Arches en cifras', 'Service des parcs nationaux : Arches en chiffres')),
 ('https://home.nps.gov/arch/learn/nature/geologicformations.htm', _s(
  'Parque Nacional Arches: como nascem os arcos', 'Arches National Park: how arches form', 'Parque Nacional Arches: cómo nacen los arcos', 'Parc national des Arches : comment naissent les arches')),
 ('https://www.nps.gov/im/ncpn/bpd-arch.htm', _s(
  'Serviço Nacional de Parques: plantas e bichos de Arches', 'National Park Service: plants and animals of Arches', 'Servicio de Parques Nacionales: plantas y animales de Arches', 'Service des parcs nationaux : plantes et animaux des Arches')),
 ('https://www.nps.gov/articles/arch-timeline.htm', _s(
  'Serviço Nacional de Parques: linha do tempo de Arches', 'National Park Service: Arches timeline', 'Servicio de Parques Nacionales: cronología de Arches', 'Service des parcs nationaux : chronologie des Arches')),
 ('https://en.wikipedia.org/wiki/Arches_National_Park', _s(
  'Wikipédia: Parque Nacional Arches', 'Wikipedia: Arches National Park', 'Wikipedia: Parque Nacional Arches', 'Wikipédia : parc national des Arches')),
 ('https://en.wikipedia.org/wiki/Canyonlands_National_Park', _s(
  'Wikipédia: Parque Nacional Canyonlands', 'Wikipedia: Canyonlands National Park', 'Wikipedia: Parque Nacional Canyonlands', 'Wikipédia : parc national de Canyonlands')),
 ('https://en.wikipedia.org/wiki/Delicate_Arch', _s('Wikipédia: Delicate Arch', 'Wikipedia: Delicate Arch', 'Wikipedia: Delicate Arch', 'Wikipédia : Delicate Arch')),
]
def _src(lg): return [(u, t[lg]) for u, t in SRC]

D['pt'] = dict(
 name='Arches e Canyonlands — arcos de pedra e cânions sem fim em volta de Moab',
 headline='Arches e Canyonlands: reserva, preços e o que fazer a partir de Moab',
 kick='Parques nacionais · Utah',
 resumo='São dois parques vizinhos no deserto de Utah, com Moab como base. Arches não pediu reserva de horário em 2026, e até 23 de dezembro não achamos anúncio para 2027. Canyonlands também não pede. Cada parque custa 30 dólares por carro, e a taxa extra de 100 dólares para estrangeiros não vale em nenhum dos dois. Abril, maio, setembro e outubro são os melhores meses.',
 seo_t='Arches e Canyonlands, Moab: reserva, preços e trilhas | WAS',
 seo_d='Guia de Arches e Canyonlands: precisa de reserva em 2027? Preço, taxa de estrangeiro, Delicate Arch, Fiery Furnace, Mesa Arch, White Rim, calor e época.',
 cats='Desertos, Trilhas, Parques nacionais',
 lead='A trilha sobe por uma laje de pedra lisa, sem uma sombra. O sol já está baixo, e a rocha ainda devolve o calor do dia. Há gente sentada no chão, quase em silêncio, olhando para o mesmo lado. Ali está o arco, sozinho na borda da pedra. Dentro dele cabe um pedaço de céu e de montanha.',
 alt='Delicate Arch, um arco de arenito alaranjado com luz de fim de tarde, sobre uma laje de pedra, com montanhas nevadas ao fundo e céu azul com nuvens',
 cap='Delicate Arch no fim da tarde, no Parque Nacional Arches.',
 intro=['Arches tem mais de 2.000 arcos de arenito registrados, muitos perto da estrada. Canyonlands é maior e mais vazio: mirantes no alto, agulhas de pedra ao sul e um labirinto a oeste. Moab fica entre os dois, com hotel, comida e gasolina.',
        'Dá para ir por conta própria, de carro. Precisa de reserva? Para entrar, não. Para a Fiery Furnace e para a estrada White Rim, sim: as duas pedem permissão. Reserve um dia para Arches, um para Island in the Sky e um para Needles. Três ou quatro dias dão folga.'],
 facts=[('Onde', 'Moab, Utah, Estados Unidos'), ('Entrada', '30 dólares por carro em cada parque, por 7 dias (dez. 2026)'), ('Taxa de não residente', 'não vale em Arches nem em Canyonlands'),
        ('Reserva', 'nenhuma para entrar em 2026; 2027 sem anúncio'), ('Temporada', 'abril, maio, setembro e outubro'), ('Tempo', '3 a 4 dias')],
 stats=[('2.000', 'arcos registrados em Arches, ou mais'), ('93 m', 'de vão no Landscape Arch'), ('4,8 km', 'ida e volta até Delicate Arch'), ('161 km', 'na volta da White Rim')],
 todo_p='De março a outubro a fila na entrada de Arches pode passar de uma hora. Chegue bem cedo ou no fim da tarde.',
 todo=[('Arches', 'Delicate Arch', 'São 4,8 km de ida e volta, em 2 a 3 horas. O parque fala em 146 metros de subida numa página e em 164 em outra. Não há sombra nem água: leve pelo menos 2 litros por pessoa. Sem querer andar, há um mirante a 91 metros do estacionamento, de onde o arco aparece ao longe.'),
       ('Com permissão', 'Fiery Furnace', 'Um labirinto de paredes estreitas, sem trilha fácil. Sozinho custa 10 dólares por pessoa; com guarda-parque, 16. As vagas abrem 7 dias antes, às 8h de Utah, no Recreation.gov, e somem rápido na temporada. A permissão se retira no centro de visitantes, com todo o grupo. Menores de 5 anos não entram.'),
       ('Canyonlands', 'Island in the Sky e Mesa Arch', 'A parte mais fácil, a uns 56 km de Moab. Mesa Arch fica a 1 km de ida e volta e enche de fotógrafos ao nascer do sol. Grand View Point tem 2,9 km e uma vista longa sobre os cânions.'),
       ('Mais longe', 'The Needles e The Maze', 'Needles fica a uns 120 km de Moab e é para caminhar: até o mirante de Chesler Park são 9,3 km de ida e volta. O Maze só se alcança por terra, com 4x4 alto, e as trilhas não têm marcação. Deixe para quem tem experiência.'),
       ('Parque estadual', 'Dead Horse Point', 'Um mirante sobre uma curva do rio Colorado, a 48 km de Moab. Abre das 6h às 22h e custa 20 dólares por carro. O passe dos parques nacionais não vale aqui.')],
 map_p='O mapa mostra Delicate Arch, em Arches, Mesa Arch, em Canyonlands, Dead Horse Point e o aeroporto de Moab (CNY). Posições aproximadas.',
 map_alt='Mapa da região de Moab com Delicate Arch, Mesa Arch, Dead Horse Point e o aeroporto CNY',
 when=['O parque indica abril e maio, e depois de meados de setembro até outubro. A máxima média é de 22 °C em abril, 28 em maio, 31 em setembro e 23 em outubro. As noites são frias, então leve casaco.',
       'Em julho a máxima média chega a 38 °C, e as tempestades do fim do verão trazem enxurradas. Em janeiro a média vai de 7 °C de dia a 6 graus negativos à noite. Há menos gente, mas gelo e neve podem cobrir as trilhas.'],
 get_p='Você precisa de carro: nenhum transporte público vai até os parques. Entre as partes de Canyonlands não há ponte nem estrada direta.',
 get=[('De avião até Moab', 'O aeroporto Canyonlands (CNY) fica a 26 km da cidade. Desde 1º de outubro de 2026 a SkyWest voa de Denver e de Salt Lake City, com 12 idas e voltas por semana no total.'),
      ('Grand Junction ou Salt Lake City', 'Grand Junction, no Colorado, fica a 182 km de Moab e também tem trem da Amtrak. O aeroporto de Salt Lake City fica a 381 km e é a porta mais comum para voos longos. Vans ligam as duas cidades a Moab.'),
      ('Entre os parques', 'Ir de uma parte de Canyonlands a outra leva de 2 a 6 horas de carro. Use mapa: o parque avisa que o GPS erra por aqui. Encha o tanque em Moab.')],
 cost=['Em dezembro de 2026 cada parque cobrava 30 dólares por carro, 25 por moto ou 15 por pessoa a pé ou de bicicleta, por 7 dias. Menores de 16 não pagam. Os dois juntos, de carro, saem por 60. Só cartão. A taxa de 100 dólares para não residentes vale em 11 parques, e estes dois não estão na lista. O passe anual de 250 dólares para não residentes só compensa se você for também a parques como Zion ou Bryce Canyon. O passe local de 55 é só para quem mora no país. Não achamos preço novo anunciado para 2027.',
       'Brasileiros precisam de visto de turista, com taxa de 185 dólares. Britânicos, franceses, espanhóis e portugueses podem usar o ESTA, por até 90 dias, a 40,62 dólares. Quem esteve em certos países, como Irã ou Cuba, pode perder esse direito. Confirme com a imigração antes de comprar a passagem.'],
 safe=['Os Estados Unidos não dão nível de aviso para o próprio país, então usamos o Reino Unido. Ele não desaconselha nenhuma área. A página, atualizada em 20 de novembro de 2026 para retirar um alerta de atrasos nos voos, considera muito provável uma tentativa de atentado no país e diz que crime violento raramente atinge turistas.',
       'O calor é o maior perigo. Até o começo de agosto de 2026 os guardas dos dois parques já tinham feito 23 resgates por calor. Leve de 2 a 3 litros de água nas trilhas curtas e 4 ou mais nas longas. Não caminhe das 10h às 17h no verão, e volte quando metade da água acabar.',
       'Enxurrada chega rápido e sem chuva por perto. Se ouvir barulho de água, suba. Não atravesse leito cheio: 15 centímetros já derrubam uma pessoa. No começo de novembro de 2026 uma enchente fechou a trilha de Delicate Arch por um tempo.',
       'Na White Rim não há água, e um reboque pode passar de 1.000 dólares. Em novembro de 2026 o parque pedia para evitar o lado oeste, por lama e areia movediça, e várias estradas de terra de Needles estavam fechadas ou intransitáveis. Veja a página de estradas antes de sair. Não suba nos arcos. Em emergência, ligue 911.'],
 nature=['Tudo começa com sal. Uma camada grossa dele, lá embaixo, empurrou a rocha para cima e abriu rachaduras paralelas. Água e gelo gastaram as paredes até virarem lâminas finas, e nelas se abriram buracos. O Wall Arch caiu em 2008: os arcos também acabam.',
         'Há carneiro-selvagem-do-deserto, veado-mula, lince-pardo e raposa-cinzenta, além de águia-real e falcão-peregrino. A crosta escura do chão é viva, feita de cianobactérias, líquens e fungos. Uma pisada a estraga. Ande na trilha ou na pedra.'],
 hist=['Povos pueblo antigos plantaram na região até por volta de 1300, e depois ela foi terra dos utes e dos paiutes. Entre 1898 e 1910 o veterano John Wesley Wolfe criou gado aqui, e a trilha de Delicate Arch sai do rancho dele. Em 1922 o garimpeiro Alexander Ringhoffer percorreu a área e chamou a atenção da ferrovia.',
       'Arches virou monumento nacional em 1929 e parque em 1971. Nos anos 1950 seu chefe, Bates Wilson, começou a pedir proteção para os cânions vizinhos. Canyonlands nasceu em 12 de setembro de 1964, e ele foi o primeiro superintendente.'],
 tl=[('1929', 'O presidente Hoover cria o Monumento Nacional Arches.'), ('1964', 'O Congresso cria o Parque Nacional Canyonlands.'),
     ('1971', 'Arches passa a ser parque nacional.'), ('2008', 'O Wall Arch desaba.')],
 src=_src('pt'),
)
D['en'] = dict(
 name='Arches and Canyonlands — stone arches and endless canyons around Moab',
 headline='Arches and Canyonlands: reservations, prices and what to do from Moab',
 kick='National parks · Utah',
 resumo='These are two neighbouring parks in the Utah desert, with Moab as the base. Arches asked for no timed reservation in 2026, and as of 23 December we found no announcement for 2027. Canyonlands does not ask for one either. Each park costs 30 dollars per car, and the extra 100 dollar fee for foreign visitors applies in neither. April, May, September and October are the best months.',
 seo_t='Arches and Canyonlands, Moab: reservations and fees | WAS',
 seo_d='Arches and Canyonlands guide: do you need a reservation in 2027? Prices, the foreign visitor fee, Delicate Arch, Fiery Furnace, Mesa Arch, White Rim and heat.',
 cats='Deserts, Trails, National parks',
 lead='The trail climbs a slab of bare rock, without a scrap of shade. The sun is already low, and the stone still gives back the heat of the day. People are sitting on the ground, almost silent, all facing the same way. There is the arch, alone on the edge of the rock. It frames a piece of sky and mountain.',
 alt='Delicate Arch, an orange sandstone arch in late afternoon light, standing on a slab of rock, with snowy mountains behind and a blue sky with clouds',
 cap='Delicate Arch in the late afternoon, in Arches National Park.',
 intro=['Arches has more than 2,000 recorded sandstone arches, many of them close to the road. Canyonlands is larger and emptier: high viewpoints, stone needles to the south and a maze to the west. Moab sits between the two, with hotels, food and petrol.',
        'You can go on your own, by car. Do you need a reservation? To enter, no. For the Fiery Furnace and the White Rim Road, yes: both require a permit. Allow a day for Arches, one for Island in the Sky and one for the Needles. Three or four days give you some slack.'],
 facts=[('Where', 'Moab, Utah, United States'), ('Entry', '$30 per car in each park, for 7 days (Dec 2026)'), ('Non-resident fee', 'does not apply in Arches or Canyonlands'),
        ('Reservation', 'none to enter in 2026; nothing announced for 2027'), ('Season', 'April, May, September and October'), ('Time', '3 to 4 days')],
 stats=[('2,000', 'recorded arches in Arches, or more'), ('93 m', 'span of Landscape Arch'), ('4.8 km', 'to Delicate Arch and back'), ('161 km', 'around the White Rim')],
 todo_p='From March to October the queue at the Arches entrance can last more than an hour. Come very early or late in the afternoon.',
 todo=[('Arches', 'Delicate Arch', 'It is 4.8 km there and back, in 2 to 3 hours. The park gives 146 metres of ascent on one page and 164 on another. There is no shade and no water: bring at least 2 litres each. If you would rather not walk far, a viewpoint 91 metres from the car park shows the arch in the distance.'),
       ('With a permit', 'Fiery Furnace', 'A maze of narrow walls, with no easy trail. On your own it costs $10 per person; with a ranger, $16. Places open 7 days ahead, at 8am Utah time, on Recreation.gov, and go fast in season. You collect the permit at the visitor centre, with the whole group. Children under 5 may not enter.'),
       ('Canyonlands', 'Island in the Sky and Mesa Arch', 'The easiest part, about 56 km from Moab. Mesa Arch is a 1 km return walk and fills with photographers at sunrise. Grand View Point is 2.9 km, with a long view over the canyons.'),
       ('Further out', 'The Needles and The Maze', 'The Needles is about 120 km from Moab and made for walking: the Chesler Park viewpoint is 9.3 km there and back. The Maze is reached only on dirt roads, in a high-clearance 4x4, and its trails are unmarked. Leave it to the experienced.'),
       ('State park', 'Dead Horse Point', 'A viewpoint above a bend in the Colorado River, 48 km from Moab. It opens from 6am to 10pm and costs $20 per car. The national parks pass is not valid here.')],
 map_p='The map shows Delicate Arch, in Arches, Mesa Arch, in Canyonlands, Dead Horse Point and Moab’s airport (CNY). Positions are approximate.',
 map_alt='Map of the Moab area with Delicate Arch, Mesa Arch, Dead Horse Point and CNY airport',
 when=['The park suggests April and May, then mid-September to October. The average high is 22 °C in April, 28 in May, 31 in September and 23 in October. Nights are cold, so bring a coat.',
       'In July the average high reaches 38 °C, and late summer storms bring flash floods. In January the average goes from 7 °C by day to 6 degrees below zero at night. There are fewer people, but ice and snow can cover the trails.'],
 get_p='You need a car: no public transport goes to the parks. Between the parts of Canyonlands there is no bridge or direct road.',
 get=[('By air to Moab', 'Canyonlands airport (CNY) is 26 km from town. Since 1 October 2026 SkyWest has flown from Denver and Salt Lake City, with 12 return flights a week in total.'),
      ('Grand Junction or Salt Lake City', 'Grand Junction, in Colorado, is 182 km from Moab and also has an Amtrak train. Salt Lake City airport is 381 km away and is the usual gateway for long flights. Vans link both cities to Moab.'),
      ('Between the parks', 'Driving from one part of Canyonlands to another takes 2 to 6 hours. Use a map: the park warns against trusting GPS here. Fill the tank in Moab.')],
 cost=['In December 2026 each park charged $30 per car, $25 per motorcycle or $15 per person on foot or by bike, for 7 days. Under-16s go free. Both together, by car, come to $60. Cards only. The $100 fee for non-residents applies in 11 parks, and these two are not on the list. The $250 annual pass for non-residents pays off only if you also visit parks such as Zion or Bryce Canyon. The local $55 pass is only for people who live in the country. We found no new price announced for 2027.',
       'British, French, Spanish and Portuguese visitors can use an ESTA, for up to 90 days, at $40.62. If you have been to certain countries, such as Iran or Cuba, you may lose that right. Brazilians need a tourist visa, with a $185 fee. Confirm with immigration before you buy a ticket.'],
 safe=['The United States gives no advisory level for itself, so we use the United Kingdom. It does not advise against any area. Its page, updated on 20 November 2026 to remove a notice on flight disruption, considers an attempted terrorist attack in the country very likely and says violent crime rarely affects tourists.',
       'Heat is the greatest danger. By early August 2026 rangers in the two parks had already carried out 23 heat rescues. Take 2 to 3 litres of water on short trails and 4 or more on long ones. Do not walk from 10am to 5pm in summer, and turn back when half your water is gone.',
       'Flash floods arrive fast, even with no rain nearby. If you hear rushing water, climb. Do not cross a flooded wash: 15 centimetres is enough to knock you over. In early November 2026 a flood closed the Delicate Arch trail for a while.',
       'On the White Rim there is no water, and a tow can cost more than $1,000. In November 2026 the park advised against the west side because of mud and quicksand, and several dirt roads in the Needles were closed or impassable. Check the roads page before leaving. Do not climb on the arches. In an emergency, call 911.'],
 nature=['It all starts with salt. A thick layer of it, deep down, pushed the rock upwards and opened parallel cracks. Water and ice wore the walls into thin fins, and holes opened in them. Wall Arch fell in 2008: arches come to an end too.',
         'There are desert bighorn sheep, mule deer, bobcats and grey foxes, as well as golden eagles and peregrine falcons. The dark crust on the ground is alive, made of cyanobacteria, lichens and fungi. One footstep damages it. Walk on the trail or on rock.'],
 hist=['Ancestral Pueblo people farmed in the region until about 1300, and later it was Ute and Paiute land. Between 1898 and 1910 the veteran John Wesley Wolfe raised cattle here, and the Delicate Arch trail starts at his ranch. In 1922 the prospector Alexander Ringhoffer explored the area and drew the railway’s attention to it.',
       'Arches became a national monument in 1929 and a park in 1971. In the 1950s its chief, Bates Wilson, began to call for protection of the neighbouring canyons. Canyonlands was born on 12 September 1964, and he was its first superintendent.'],
 tl=[('1929', 'President Hoover creates Arches National Monument.'), ('1964', 'Congress creates Canyonlands National Park.'),
     ('1971', 'Arches becomes a national park.'), ('2008', 'Wall Arch collapses.')],
 src=_src('en'),
)
D['es'] = dict(
 name='Arches y Canyonlands — arcos de piedra y cañones sin fin alrededor de Moab',
 headline='Arches y Canyonlands: reserva, precios y qué hacer desde Moab',
 kick='Parques nacionales · Utah',
 resumo='Son dos parques vecinos en el desierto de Utah, con Moab como base. Arches no pidió reserva de horario en 2026, y hasta el 23 de diciembre no encontramos anuncio para 2027. Canyonlands tampoco la pide. Cada parque cuesta 30 dólares por coche, y la tarifa extra de 100 dólares para extranjeros no se aplica en ninguno de los dos. Abril, mayo, septiembre y octubre son los mejores meses.',
 seo_t='Arches y Canyonlands, Moab: reserva, precios y rutas | WAS',
 seo_d='Guía de Arches y Canyonlands: ¿hace falta reserva en 2027? Precio, tarifa de extranjeros, Delicate Arch, Fiery Furnace, Mesa Arch, White Rim, calor y época.',
 cats='Desiertos, Senderos, Parques nacionales',
 lead='El sendero sube por una losa de piedra lisa, sin una sombra. El sol ya está bajo, y la roca aún devuelve el calor del día. Hay gente sentada en el suelo, casi en silencio, mirando hacia el mismo lado. Ahí está el arco, solo en el borde de la piedra. Dentro cabe un trozo de cielo y de montaña.',
 alt='Delicate Arch, un arco de arenisca anaranjada con luz de atardecer, sobre una losa de piedra, con montañas nevadas al fondo y cielo azul con nubes',
 cap='Delicate Arch al final de la tarde, en el Parque Nacional Arches.',
 intro=['Arches tiene más de 2000 arcos de arenisca registrados, muchos cerca de la carretera. Canyonlands es más grande y más vacío: miradores en lo alto, agujas de piedra al sur y un laberinto al oeste. Moab queda entre los dos, con hotel, comida y gasolina.',
        'Puedes ir por tu cuenta, en coche. ¿Necesitas reserva? Para entrar, no. Para Fiery Furnace y la pista White Rim, sí: las dos piden permiso. Guarda un día para Arches, uno para Island in the Sky y uno para Needles. Con tres o cuatro días vas con holgura.'],
 facts=[('Dónde', 'Moab, Utah, Estados Unidos'), ('Entrada', '30 dólares por coche en cada parque, por 7 días (dic. 2026)'), ('Tarifa de no residente', 'no se aplica en Arches ni en Canyonlands'),
        ('Reserva', 'ninguna para entrar en 2026; 2027 sin anuncio'), ('Temporada', 'abril, mayo, septiembre y octubre'), ('Tiempo', '3 o 4 días')],
 stats=[('2000', 'arcos registrados en Arches, o más'), ('93 m', 'de luz en el Landscape Arch'), ('4,8 km', 'ida y vuelta a Delicate Arch'), ('161 km', 'en la vuelta de White Rim')],
 todo_p='De marzo a octubre la cola en la entrada de Arches puede pasar de una hora. Llega muy temprano o al final de la tarde.',
 todo=[('Arches', 'Delicate Arch', 'Son 4,8 km de ida y vuelta, en 2 a 3 horas. El parque habla de 146 metros de subida en una página y de 164 en otra. No hay sombra ni agua: lleva al menos 2 litros por persona. Si no quieres andar, hay un mirador a 91 metros del aparcamiento, desde donde el arco se ve a lo lejos.'),
       ('Con permiso', 'Fiery Furnace', 'Un laberinto de paredes estrechas, sin sendero fácil. Por tu cuenta cuesta 10 dólares por persona; con guardaparque, 16. Las plazas se abren 7 días antes, a las 8 h de Utah, en Recreation.gov, y vuelan en temporada. El permiso se recoge en el centro de visitantes, con todo el grupo. Los menores de 5 años no entran.'),
       ('Canyonlands', 'Island in the Sky y Mesa Arch', 'La parte más fácil, a unos 56 km de Moab. Mesa Arch está a 1 km de ida y vuelta y se llena de fotógrafos al amanecer. Grand View Point son 2,9 km, con una vista larga sobre los cañones.'),
       ('Más lejos', 'The Needles y The Maze', 'Needles queda a unos 120 km de Moab y es para caminar: al mirador de Chesler Park son 9,3 km de ida y vuelta. Al Maze solo se llega por pistas de tierra, con un 4x4 alto, y sus senderos no están marcados. Déjalo para gente con experiencia.'),
       ('Parque estatal', 'Dead Horse Point', 'Un mirador sobre una curva del río Colorado, a 48 km de Moab. Abre de 6 a 22 h y cuesta 20 dólares por coche. El pase de los parques nacionales no vale aquí.')],
 map_p='El mapa muestra Delicate Arch, en Arches, Mesa Arch, en Canyonlands, Dead Horse Point y el aeropuerto de Moab (CNY). Posiciones aproximadas.',
 map_alt='Mapa de la zona de Moab con Delicate Arch, Mesa Arch, Dead Horse Point y el aeropuerto CNY',
 when=['El parque recomienda abril y mayo, y luego de mediados de septiembre a octubre. La máxima media es de 22 °C en abril, 28 en mayo, 31 en septiembre y 23 en octubre. Las noches son frías, así que lleva abrigo.',
       'En julio la máxima media llega a 38 °C, y las tormentas de finales de verano traen riadas. En enero la media va de 7 °C de día a 6 grados bajo cero de noche. Hay menos gente, pero el hielo y la nieve pueden cubrir los senderos.'],
 get_p='Necesitas coche: ningún transporte público llega a los parques. Entre las partes de Canyonlands no hay puente ni carretera directa.',
 get=[('En avión a Moab', 'El aeropuerto Canyonlands (CNY) está a 26 km de la ciudad. Desde el 1 de octubre de 2026 SkyWest vuela desde Denver y Salt Lake City, con 12 vuelos de ida y vuelta por semana en total.'),
      ('Grand Junction o Salt Lake City', 'Grand Junction, en Colorado, está a 182 km de Moab y también tiene tren de Amtrak. El aeropuerto de Salt Lake City está a 381 km y es la puerta más común para vuelos largos. Hay furgonetas que unen las dos ciudades con Moab.'),
      ('Entre los parques', 'Ir de una parte de Canyonlands a otra lleva de 2 a 6 horas en coche. Usa un mapa: el parque advierte que no te fíes del GPS aquí. Llena el depósito en Moab.')],
 cost=['En diciembre de 2026 cada parque cobraba 30 dólares por coche, 25 por moto o 15 por persona a pie o en bici, por 7 días. Los menores de 16 no pagan. Los dos juntos, en coche, salen por 60. Solo tarjeta. La tarifa de 100 dólares para no residentes se aplica en 11 parques, y estos dos no están en la lista. El pase anual de 250 dólares para no residentes solo compensa si vas también a parques como Zion o Bryce Canyon. El pase local de 55 es solo para quien vive en el país. No encontramos un precio nuevo anunciado para 2027.',
       'Españoles, franceses, portugueses y británicos pueden usar el ESTA, por hasta 90 días, a 40,62 dólares. Si estuviste en ciertos países, como Irán o Cuba, puedes perder ese derecho. Los brasileños necesitan visado de turista, con una tasa de 185 dólares. Confírmalo con inmigración antes de comprar el billete.'],
 safe=['Estados Unidos no da nivel de aviso para su propio país, así que usamos el Reino Unido. Este no desaconseja ninguna zona. Su página, actualizada el 20 de noviembre de 2026 para retirar una alerta de retrasos en los vuelos, considera muy probable un intento de atentado en el país y dice que la delincuencia violenta rara vez afecta a turistas.',
       'El calor es el mayor peligro. Hasta principios de agosto de 2026 los guardas de los dos parques ya habían hecho 23 rescates por calor. Lleva de 2 a 3 litros de agua en senderos cortos y 4 o más en los largos. No camines de 10 a 17 h en verano, y vuelve cuando se acabe la mitad del agua.',
       'Una riada llega rápido, incluso sin lluvia cerca. Si oyes ruido de agua, sube. No cruces un cauce crecido: 15 centímetros bastan para tirarte. A principios de noviembre de 2026 una inundación cerró un tiempo el sendero de Delicate Arch.',
       'En White Rim no hay agua, y una grúa puede pasar de 1000 dólares. En noviembre de 2026 el parque pedía evitar el lado oeste, por barro y arenas movedizas, y varias pistas de tierra de Needles estaban cerradas o intransitables. Mira la página de carreteras antes de salir. No te subas a los arcos. En una emergencia, llama al 911.'],
 nature=['Todo empieza con sal. Una capa gruesa, muy abajo, empujó la roca hacia arriba y abrió grietas paralelas. El agua y el hielo gastaron las paredes hasta dejar láminas finas, y en ellas se abrieron huecos. El Wall Arch cayó en 2008: los arcos también se acaban.',
         'Hay borrego cimarrón del desierto, ciervo mulo, lince rojo y zorro gris, además de águila real y halcón peregrino. La costra oscura del suelo está viva, hecha de cianobacterias, líquenes y hongos. Una pisada la daña. Camina por el sendero o por la roca.'],
 hist=['Pueblos antiguos cultivaron en la región hasta cerca de 1300, y después fue tierra de los utes y los paiutes. Entre 1898 y 1910 el veterano John Wesley Wolfe crió ganado aquí, y el sendero de Delicate Arch sale de su rancho. En 1922 el buscador de minerales Alexander Ringhoffer recorrió la zona y llamó la atención del ferrocarril.',
       'Arches fue monumento nacional en 1929 y parque en 1971. En los años 1950 su jefe, Bates Wilson, empezó a pedir protección para los cañones vecinos. Canyonlands nació el 12 de septiembre de 1964, y él fue su primer superintendente.'],
 tl=[('1929', 'El presidente Hoover crea el Monumento Nacional Arches.'), ('1964', 'El Congreso crea el Parque Nacional Canyonlands.'),
     ('1971', 'Arches pasa a ser parque nacional.'), ('2008', 'El Wall Arch se derrumba.')],
 src=_src('es'),
)
D['fr'] = dict(
 name='Arches et Canyonlands — arches de pierre et canyons sans fin autour de Moab',
 headline='Arches et Canyonlands : réservation, prix et que faire depuis Moab',
 kick='Parcs nationaux · Utah',
 resumo='Ce sont deux parcs voisins dans le désert de l’Utah, avec Moab comme base. Arches n’a pas demandé de réservation d’horaire en 2026, et au 23 décembre nous n’avons trouvé aucune annonce pour 2027. Canyonlands n’en demande pas non plus. Chaque parc coûte 30 dollars par voiture, et le supplément de 100 dollars pour les étrangers ne s’applique dans aucun des deux. Avril, mai, septembre et octobre sont les meilleurs mois.',
 seo_t='Arches et Canyonlands, Moab : réservation et prix | WAS',
 seo_d='Guide d’Arches et Canyonlands : faut-il réserver en 2027 ? Prix, tarif des étrangers, Delicate Arch, Fiery Furnace, Mesa Arch, White Rim, chaleur et saisons.',
 cats='Déserts, Sentiers, Parcs nationaux',
 lead='Le sentier monte sur une dalle de pierre lisse, sans une ombre. Le soleil est déjà bas, et la roche rend encore la chaleur du jour. Des gens sont assis par terre, presque silencieux, tournés du même côté. L’arche est là, seule au bord de la pierre. Elle encadre un morceau de ciel et de montagne.',
 alt='Delicate Arch, une arche de grès orangé dans la lumière de fin d’après-midi, sur une dalle de pierre, avec des montagnes enneigées au fond et un ciel bleu nuageux',
 cap='Delicate Arch en fin d’après-midi, dans le parc national des Arches.',
 intro=['Arches compte plus de 2 000 arches de grès recensées, souvent proches de la route. Canyonlands est plus grand et plus vide : des belvédères en hauteur, des aiguilles de pierre au sud et un labyrinthe à l’ouest. Moab se trouve entre les deux, avec hôtels, repas et essence.',
        'On peut y aller seul, en voiture. Faut-il réserver ? Pour entrer, non. Pour Fiery Furnace et la piste White Rim, oui : les deux exigent un permis. Prévoyez un jour pour Arches, un pour Island in the Sky et un pour Needles. Trois ou quatre jours laissent de la marge.'],
 facts=[('Où', 'Moab, Utah, États-Unis'), ('Entrée', '30 dollars par voiture dans chaque parc, pour 7 jours (déc. 2026)'), ('Tarif des non-résidents', 'ne s’applique ni à Arches ni à Canyonlands'),
        ('Réservation', 'aucune pour entrer en 2026 ; rien d’annoncé pour 2027'), ('Saison', 'avril, mai, septembre et octobre'), ('Durée', '3 à 4 jours')],
 stats=[('2 000', 'arches recensées à Arches, ou plus'), ('93 m', 'de portée pour Landscape Arch'), ('4,8 km', 'aller-retour jusqu’à Delicate Arch'), ('161 km', 'pour le tour de White Rim')],
 todo_p='De mars à octobre, la file à l’entrée d’Arches peut dépasser une heure. Venez très tôt ou en fin d’après-midi.',
 todo=[('Arches', 'Delicate Arch', 'Comptez 4,8 km aller-retour, en 2 à 3 heures. Le parc indique 146 mètres de montée sur une page et 164 sur une autre. Il n’y a ni ombre ni eau : prenez au moins 2 litres par personne. Sans vraiment marcher, un belvédère à 91 mètres du parking montre l’arche au loin.'),
       ('Avec un permis', 'Fiery Furnace', 'Un labyrinthe de parois étroites, sans sentier facile. Seul, c’est 10 dollars par personne ; avec un ranger, 16. Les places ouvrent 7 jours avant, à 8 h heure de l’Utah, sur Recreation.gov, et partent vite en saison. Le permis se retire au centre des visiteurs, avec tout le groupe. Les moins de 5 ans n’entrent pas.'),
       ('Canyonlands', 'Island in the Sky et Mesa Arch', 'La partie la plus facile, à environ 56 km de Moab. Mesa Arch est à 1 km aller-retour et se remplit de photographes au lever du soleil. Grand View Point fait 2,9 km, avec une longue vue sur les canyons.'),
       ('Plus loin', 'The Needles et The Maze', 'Needles est à environ 120 km de Moab et se découvre à pied : le belvédère de Chesler Park demande 9,3 km aller-retour. Le Maze ne s’atteint que par des pistes de terre, avec un 4x4 surélevé, et ses sentiers ne sont pas balisés. Laissez-le aux habitués.'),
       ('Parc d’État', 'Dead Horse Point', 'Un belvédère sur une boucle du fleuve Colorado, à 48 km de Moab. Il ouvre de 6 h à 22 h et coûte 20 dollars par voiture. Le pass des parcs nationaux n’y est pas valable.')],
 map_p='La carte montre Delicate Arch, dans Arches, Mesa Arch, dans Canyonlands, Dead Horse Point et l’aéroport de Moab (CNY). Positions approximatives.',
 map_alt='Carte de la région de Moab avec Delicate Arch, Mesa Arch, Dead Horse Point et l’aéroport CNY',
 when=['Le parc conseille avril et mai, puis de la mi-septembre à octobre. La maximale moyenne est de 22 °C en avril, 28 en mai, 31 en septembre et 23 en octobre. Les nuits sont froides, prenez un manteau.',
       'En juillet, la maximale moyenne atteint 38 °C, et les orages de fin d’été amènent des crues soudaines. En janvier, la moyenne va de 7 °C le jour à 6 degrés sous zéro la nuit. Il y a moins de monde, mais la glace et la neige peuvent couvrir les sentiers.'],
 get_p='Il faut une voiture : aucun transport public ne dessert les parcs. Entre les parties de Canyonlands, il n’y a ni pont ni route directe.',
 get=[('En avion jusqu’à Moab', 'L’aéroport Canyonlands (CNY) est à 26 km de la ville. Depuis le 1er octobre 2026, SkyWest vole depuis Denver et Salt Lake City, avec 12 allers-retours par semaine au total.'),
      ('Grand Junction ou Salt Lake City', 'Grand Junction, dans le Colorado, est à 182 km de Moab et a aussi un train Amtrak. L’aéroport de Salt Lake City est à 381 km et sert le plus souvent de porte pour les longs vols. Des navettes relient les deux villes à Moab.'),
      ('Entre les parcs', 'Aller d’une partie de Canyonlands à une autre prend de 2 à 6 heures en voiture. Utilisez une carte : le parc conseille de ne pas se fier au GPS ici. Faites le plein à Moab.')],
 cost=['En décembre 2026, chaque parc demandait 30 dollars par voiture, 25 par moto ou 15 par personne à pied ou à vélo, pour 7 jours. Les moins de 16 ans ne paient pas. Les deux ensemble, en voiture, reviennent à 60. Carte uniquement. Le supplément de 100 dollars pour les non-résidents s’applique dans 11 parcs, et ces deux-là ne sont pas sur la liste. Le pass annuel à 250 dollars pour les non-résidents ne vaut le coup que si vous allez aussi dans des parcs comme Zion ou Bryce Canyon. Le pass local à 55 est réservé à ceux qui vivent dans le pays. Nous n’avons pas trouvé de nouveau prix annoncé pour 2027.',
       'Français, Espagnols, Portugais et Britanniques peuvent utiliser l’ESTA, pour 90 jours au plus, à 40,62 dollars. Si vous êtes allé dans certains pays, comme l’Iran ou Cuba, vous pouvez perdre ce droit. Les Brésiliens ont besoin d’un visa de tourisme, avec des frais de 185 dollars. Vérifiez auprès de l’immigration avant d’acheter le billet.'],
 safe=['Les États-Unis ne donnent pas de niveau d’avis pour leur propre pays, nous utilisons donc le Royaume-Uni. Il ne déconseille aucune zone. Sa page, mise à jour le 20 novembre 2026 pour retirer une alerte sur les retards aériens, juge très probable une tentative d’attentat dans le pays et dit que la criminalité violente touche rarement les touristes.',
       'La chaleur est le plus grand danger. Début août 2026, les rangers des deux parcs avaient déjà mené 23 secours liés à la chaleur. Prenez 2 à 3 litres d’eau sur les sentiers courts et 4 ou plus sur les longs. Ne marchez pas de 10 h à 17 h en été, et faites demi-tour quand la moitié de l’eau est bue.',
       'Une crue soudaine arrive vite, même sans pluie à côté. Si vous entendez l’eau gronder, montez. Ne traversez pas un lit en crue : 15 centimètres suffisent à vous renverser. Début novembre 2026, une inondation a fermé quelque temps le sentier de Delicate Arch.',
       'Sur White Rim, il n’y a pas d’eau, et un remorquage peut dépasser 1 000 dollars. En novembre 2026, le parc demandait d’éviter le côté ouest, à cause de la boue et des sables mouvants, et plusieurs pistes de Needles étaient fermées ou impraticables. Consultez la page des routes avant de partir. Ne grimpez pas sur les arches. En cas d’urgence, appelez le 911.'],
 nature=['Tout commence avec du sel. Une couche épaisse, tout en bas, a poussé la roche vers le haut et ouvert des fissures parallèles. L’eau et le gel ont usé les parois en lames fines, où des trous se sont ouverts. Wall Arch est tombée en 2008 : les arches ont aussi une fin.',
         'On y trouve le mouflon du désert, le cerf mulet, le lynx roux et le renard gris, ainsi que l’aigle royal et le faucon pèlerin. La croûte sombre du sol est vivante, faite de cyanobactéries, de lichens et de champignons. Un seul pas l’abîme. Marchez sur le sentier ou sur la roche.'],
 hist=['Des peuples pueblos anciens ont cultivé la région jusque vers 1300, puis elle fut la terre des Utes et des Paiutes. Entre 1898 et 1910, le vétéran John Wesley Wolfe éleva du bétail ici, et le sentier de Delicate Arch part de son ranch. En 1922, le prospecteur Alexander Ringhoffer parcourut la zone et attira l’attention du chemin de fer.',
       'Arches devint monument national en 1929 et parc en 1971. Dans les années 1950, son chef, Bates Wilson, commença à demander la protection des canyons voisins. Canyonlands naquit le 12 septembre 1964, et il en fut le premier surintendant.'],
 tl=[('1929', 'Le président Hoover crée le monument national des Arches.'), ('1964', 'Le Congrès crée le parc national de Canyonlands.'),
     ('1971', 'Arches devient parc national.'), ('2008', 'Wall Arch s’effondre.')],
 src=_src('fr'),
)
