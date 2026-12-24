# Pirâmides de Gizé, Egito, conta 2, 23/12/2026. EUA nível 2 (24/11/2026); Reino Unido não cita as pirâmides, desaconselha parte do Deserto Ocidental; Gizé a nordeste de Bahariya e a estrada Gizé-Farafra são exceção (página de 04/12/2026; corrigido em 24/12/2026). Grande Pirâmide por dentro: 1.500 libras desde 01/01/2025 segundo decisão do Conselho de Antiguidades, mas a página do ministério ainda mostrava 1.000. Miquerinos fechada desde setembro de 2026, Quéfren reaberta; Quéfren sobe para 500 libras em 01/04/2027.
D = dict(
 data='2026-12-23', slug='pyramids-of-giza', cc='EG', geo=(29.9792, 31.1342), key='PENDENTE',
 continente='d52c4bb953694d98fa3dccaf1a298af1',
 photo_author='kallerna', photo_lic='CC BY-SA 3.0', photo_page='https://commons.wikimedia.org/wiki/File:Pyramids_of_Giza_and_boat_pit.jpg',
 photo_file='Pyramids of Giza and boat pit.jpg', icon='expedicao', explorers=[],
 sameAs=['https://en.wikipedia.org/wiki/Giza_pyramid_complex', 'https://en.wikipedia.org/wiki/Great_Pyramid_of_Giza', 'https://whc.unesco.org/en/list/86/'],
 alt_names=['Pyramids of Giza', 'Giza Pyramids', 'Great Pyramid', 'Great Pyramid of Giza', 'Pirâmides de Gizé', 'Pirâmides do Egito', 'Grande Pirâmide', 'Pirámides de Guiza', 'Pirámides de Giza', 'Gran Pirámide', 'Pyramides de Gizeh', 'Grande Pyramide', 'Khufu', 'Cheops', 'Quéops', 'Khafre', 'Menkaure', 'Great Sphinx', 'Esfinge', 'Sphinx', 'Grand Egyptian Museum', 'GEM', 'Saqqara', 'Dahshur'],
 mm={'k': 'D', 'c': [31.1342, 29.9792, 'Giza'], 'bb': [30.95, 31.50, 29.74, 30.14],
     'pts': [[31.2497, 30.0626, 'Cairo', 'poi'], [31.2164, 29.8713, 'Saqqara', 'poi'], [31.2058, 29.8083, 'Dahshur', 'poi']]},
 months=['hi', 'hi', 'hi', 'mid', 'mid', 'lo', 'lo', 'lo', 'lo', 'mid', 'hi', 'hi'],
 legend={'pt': ('Dias de 19 a 25 °C, nov. a mar.', 'Dias de 28 a 32 °C, abr., maio e out.; na primavera, vento de areia', 'Dias de 33 a 35 °C, jun. a set.'),
         'en': ('Days of 19 to 25 °C, Nov to Mar', 'Days of 28 to 32 °C, Apr, May and Oct; sand winds in spring', 'Days of 33 to 35 °C, Jun to Sep'),
         'es': ('Días de 19 a 25 °C, nov. a mar.', 'Días de 28 a 32 °C, abr., mayo y oct.; en primavera, viento de arena', 'Días de 33 a 35 °C, jun. a sept.'),
         'fr': ('Journées de 19 à 25 °C, nov. à mars', 'Journées de 28 à 32 °C, avr., mai et oct. ; vent de sable au printemps', 'Journées de 33 à 35 °C, juin à sept.')},
)
def _s(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
SRC = [
 ('https://travel.state.gov/en/international-travel/travel-advisories/destination.egy.html', _s(
  'Departamento de Estado dos EUA: aviso do Egito, nível 2 (24/11/2026), consultado em 23/12/2026',
  'U.S. Department of State: Egypt advisory, level 2 (24/11/2026), checked on 23/12/2026',
  'Departamento de Estado de EE. UU.: aviso de Egipto, nivel 2 (24/11/2026), consultado el 23/12/2026',
  'Département d’État des États-Unis : avis pour l’Égypte, niveau 2 (24/11/2026), consulté le 23/12/2026')),
 ('https://www.gov.uk/foreign-travel-advice/egypt', _s(
  'Governo do Reino Unido: conselhos para o Egito (04/12/2026), consultado em 23/12/2026', 'UK Government: Egypt travel advice (04/12/2026), checked on 23/12/2026',
  'Gobierno del Reino Unido: consejos para Egipto (04/12/2026), consultado el 23/12/2026', 'Gouvernement du Royaume-Uni : conseils pour l’Égypte (04/12/2026), consulté le 23/12/2026')),
 ('https://gov.uk/foreign-travel-advice/egypt/regional-risks', _s(
  'Governo do Reino Unido: riscos por região', 'UK Government: regional risks', 'Gobierno del Reino Unido: riesgos por región', 'Gouvernement du Royaume-Uni : risques par région')),
 ('https://www.gov.uk/foreign-travel-advice/egypt/safety-and-security', _s(
  'Governo do Reino Unido: segurança no Egito', 'UK Government: safety in Egypt', 'Gobierno del Reino Unido: seguridad en Egipto', 'Gouvernement du Royaume-Uni : sécurité en Égypte')),
 ('https://www.gov.uk/foreign-travel-advice/egypt/entry-requirements', _s(
  'Governo do Reino Unido: regras de entrada no Egito', 'UK Government: entry requirements for Egypt', 'Gobierno del Reino Unido: requisitos de entrada en Egipto', 'Gouvernement du Royaume-Uni : conditions d’entrée en Égypte')),
 ('https://egymonuments.gov.eg/archaeological-sites/giza-plateau/', _s(
  'Ministério do Turismo e das Antiguidades do Egito: planalto de Gizé, preço e horário, consultado em 23/12/2026', 'Egypt’s Ministry of Tourism and Antiquities: Giza plateau, price and hours, checked on 23/12/2026',
  'Ministerio de Turismo y Antigüedades de Egipto: meseta de Guiza, precio y horario, consultado el 23/12/2026', 'Ministère égyptien du Tourisme et des Antiquités : plateau de Gizeh, prix et horaires, consulté le 23/12/2026')),
 ('https://egymonuments.gov.eg/en/monuments/the-great-pyramid/', _s(
  'Ministério do Turismo e das Antiguidades do Egito: a Grande Pirâmide', 'Egypt’s Ministry of Tourism and Antiquities: the Great Pyramid', 'Ministerio de Turismo y Antigüedades de Egipto: la Gran Pirámide', 'Ministère égyptien du Tourisme et des Antiquités : la Grande Pyramide')),
 ('https://egymonuments.gov.eg/en/monuments/the-great-sphinx', _s(
  'Ministério do Turismo e das Antiguidades do Egito: a Esfinge', 'Egypt’s Ministry of Tourism and Antiquities: the Great Sphinx', 'Ministerio de Turismo y Antigüedades de Egipto: la Esfinge', 'Ministère égyptien du Tourisme et des Antiquités : le Sphinx')),
 ('https://egyptindependent.com/here-is-when-the-new-prices-for-khufu-pyramid-tickets-take-effect/', _s(
  'Egypt Independent: 1.500 libras para entrar na Grande Pirâmide desde 01/01/2025', 'Egypt Independent: 1,500 pounds to enter the Great Pyramid since 01/01/2025', 'Egypt Independent: 1500 libras para entrar en la Gran Pirámide desde el 01/01/2025', 'Egypt Independent : 1 500 livres pour entrer dans la Grande Pyramide depuis le 01/01/2025')),
 ('https://egyptindependent.com/egypt-announces-closure-of-the-pyramid-of-menkaure', _s(
  'Egypt Independent: Miquerinos fecha e Quéfren reabre (11/09/2026)', 'Egypt Independent: Menkaure closes and Khafre reopens (11/09/2026)', 'Egypt Independent: cierra Micerino y reabre Kefrén (11/09/2026)', 'Egypt Independent : Mykérinos ferme et Khéphren rouvre (11/09/2026)')),
 ('https://www.egyptindependent.com/?p=2839101', _s(
  'Egypt Independent: preços a partir de 01/04/2027 (26/11/2026)', 'Egypt Independent: prices from 01/04/2027 (26/11/2026)', 'Egypt Independent: precios desde el 01/04/2027 (26/11/2026)', 'Egypt Independent : prix à partir du 01/04/2027 (26/11/2026)')),
 ('https://www.egypttoursplus.com/how-much-to-visit-pyramids-in-egypt/', _s(
  'Egypt Tours Plus: preços conferidos em dezembro de 2026', 'Egypt Tours Plus: prices checked in December 2026', 'Egypt Tours Plus: precios comprobados en diciembre de 2026', 'Egypt Tours Plus : prix vérifiés en décembre 2026')),
 ('https://www.egypttoursportal.com/en-gb/blog/egypt-travel-guide/egypt-attractions-ticket-prices-and-opening-hours/', _s(
  'Egypt Tours Portal: preços, horários e cartão (12/11/2026)', 'Egypt Tours Portal: prices, hours and cards (12/11/2026)', 'Egypt Tours Portal: precios, horarios y tarjeta (12/11/2026)', 'Egypt Tours Portal : prix, horaires et carte (12/11/2026)')),
 ('https://english.ahram.org.eg/News/544666.aspx', _s(
  'Ahram Online: a nova entrada e os ônibus elétricos (17/04/2025)', 'Ahram Online: the new entrance and the electric buses (17/04/2025)', 'Ahram Online: la nueva entrada y los autobuses eléctricos (17/04/2025)', 'Ahram Online : la nouvelle entrée et les bus électriques (17/04/2025)')),
 ('https://pureniletours.com/pyramids-of-giza-revamp-tourism/', _s(
  'Pure Nile Tours: o que mudou no planalto em 2026', 'Pure Nile Tours: what changed on the plateau in 2026', 'Pure Nile Tours: qué cambió en la meseta en 2026', 'Pure Nile Tours : ce qui a changé sur le plateau en 2026')),
 ('https://www.pyramidsland.com/blog/giza-pyramids-guide', _s(
  'Pyramids Land: portões, camelos e o interior da pirâmide (10/06/2026)', 'Pyramids Land: gates, camels and the inside of the pyramid (10/06/2026)', 'Pyramids Land: puertas, camellos y el interior de la pirámide (10/06/2026)', 'Pyramids Land : portes, chameaux et intérieur de la pyramide (10/06/2026)')),
 ('https://africa.com/travel-africa/ethical-tourism-reshapes-visits-to-gizas-pyramids', _s(
  'Africa.com: restrição aos passeios de camelo e cavalo (06/07/2026)', 'Africa.com: limits on camel and horse rides (06/07/2026)', 'Africa.com: restricción de los paseos en camello y caballo (06/07/2026)', 'Africa.com : restrictions sur les balades à chameau et à cheval (06/07/2026)')),
 ('https://www.lonelyplanet.com/articles/visiting-pyramids-giza-guide-history-facts', _s(
  'Lonely Planet: guia das pirâmides', 'Lonely Planet: guide to the pyramids', 'Lonely Planet: guía de las pirámides', 'Lonely Planet : guide des pyramides')),
 ('https://egyptianstreets.com/2026/10/27/grand-egyptian-museum-announces-new-ticket-price-increase/', _s(
  'Egyptian Streets: novo preço do Grande Museu Egípcio (27/10/2026)', 'Egyptian Streets: new price at the Grand Egyptian Museum (27/10/2026)', 'Egyptian Streets: nuevo precio del Gran Museo Egipcio (27/10/2026)', 'Egyptian Streets : nouveau prix du Grand Musée égyptien (27/10/2026)')),
 ('https://www.lonelyplanet.com/articles/guide-to-grand-egyptian-museum', _s(
  'Lonely Planet: guia do Grande Museu Egípcio', 'Lonely Planet: guide to the Grand Egyptian Museum', 'Lonely Planet: guía del Gran Museo Egipcio', 'Lonely Planet : guide du Grand Musée égyptien')),
 ('https://visit-gem.com/en/home', _s(
  'Grande Museu Egípcio: site oficial de bilhetes', 'Grand Egyptian Museum: official ticket site', 'Gran Museo Egipcio: web oficial de entradas', 'Grand Musée égyptien : site officiel de billetterie')),
 ('https://egymonuments.gov.eg/en/archaeological-sites/saqqara/', _s(
  'Ministério do Turismo e das Antiguidades do Egito: Saqqara', 'Egypt’s Ministry of Tourism and Antiquities: Saqqara', 'Ministerio de Turismo y Antigüedades de Egipto: Saqqara', 'Ministère égyptien du Tourisme et des Antiquités : Saqqarah')),
 ('https://egymonuments.gov.eg/archaeological-sites/dahshur/', _s(
  'Ministério do Turismo e das Antiguidades do Egito: Dahshur', 'Egypt’s Ministry of Tourism and Antiquities: Dahshur', 'Ministerio de Turismo y Antigüedades de Egipto: Dahshur', 'Ministère égyptien du Tourisme et des Antiquités : Dahchour')),
 ('https://scenenow.com/News/Cairo-Metro-Line-4-First-Phase-to-Open-in-2028', _s(
  'SceneNow: a linha 4 do metrô fica para 2028 (02/05/2026)', 'SceneNow: metro line 4 set for 2028 (02/05/2026)', 'SceneNow: la línea 4 del metro queda para 2028 (02/05/2026)', 'SceneNow : la ligne 4 du métro prévue pour 2028 (02/05/2026)')),
 ('https://www.weseektravel.com/cairo-airport-to-giza-pyramids/', _s(
  'We Seek Travel: do aeroporto às pirâmides (dezembro de 2026)', 'We Seek Travel: from the airport to the pyramids (December 2026)', 'We Seek Travel: del aeropuerto a las pirámides (diciembre de 2026)', 'We Seek Travel : de l’aéroport aux pyramides (décembre 2026)')),
 ('https://daytrip.com/en/transfers/sphinx-international-airport-eg/giza-eg', _s(
  'Daytrip: do aeroporto Sphinx a Gizé', 'Daytrip: Sphinx airport to Giza', 'Daytrip: del aeropuerto Sphinx a Guiza', 'Daytrip : de l’aéroport Sphinx à Gizeh')),
 ('https://eclipseando.com/en/eclipse-in-egypt/cairo/', _s(
  'Eclipseando: o eclipse de 02/08/2027 no Cairo', 'Eclipseando: the 02/08/2027 eclipse in Cairo', 'Eclipseando: el eclipse del 02/08/2027 en El Cairo', 'Eclipseando : l’éclipse du 02/08/2027 au Caire')),
 ('https://science.nasa.gov/eclipses/safety/', _s(
  'NASA: como proteger os olhos num eclipse', 'NASA: protecting your eyes in an eclipse', 'NASA: cómo proteger los ojos en un eclipse', 'NASA : protéger ses yeux pendant une éclipse')),
 ('https://www.climatestotravel.com/climate/egypt/cairo', _s(
  'Climates to Travel: clima do Cairo', 'Climates to Travel: climate of Cairo', 'Climates to Travel: clima de El Cairo', 'Climates to Travel : climat du Caire')),
 ('https://blog.wego.com/ramadan-in-egypt/', _s(
  'Wego: Ramadã de 2027 no Egito', 'Wego: Ramadan 2027 in Egypt', 'Wego: Ramadán de 2027 en Egipto', 'Wego : ramadan 2027 en Égypte')),
 ('https://wikiwand.com/de/articles/Gizeh-Plateau', _s(
  'Wikipédia (em alemão): alturas das pirâmides e tamanho da Esfinge', 'Wikipedia (in German): heights of the pyramids and size of the Sphinx', 'Wikipedia (en alemán): alturas de las pirámides y tamaño de la Esfinge', 'Wikipédia (en allemand) : hauteurs des pyramides et taille du Sphinx')),
 ('https://www.wikiwand.com/en/articles/List_of_Egyptian_pyramids', _s(
  'Wikipédia: lista das pirâmides, alturas e posições', 'Wikipedia: list of pyramids, heights and positions', 'Wikipedia: lista de pirámides, alturas y posiciones', 'Wikipédia : liste des pyramides, hauteurs et positions')),
 ('https://www.pbs.org/wgbh/nova/article/who-built-the-pyramids/', _s(
  'PBS Nova: quem construiu as pirâmides', 'PBS Nova: who built the pyramids', 'PBS Nova: quién construyó las pirámides', 'PBS Nova : qui a construit les pyramides')),
 ('https://www.cbc.ca/technology/story/2010/01/11/tech-egypt-pyramid.html', _s(
  'CBC: tumbas de operários (11/01/2010)', 'CBC: workers’ tombs (11/01/2010)', 'CBC: tumbas de obreros (11/01/2010)', 'CBC : tombes d’ouvriers (11/01/2010)')),
 ('https://www.harvardmagazine.com/2003/07/who-built-the-pyramids-html?page=all', _s(
  'Harvard Magazine: a cidade dos construtores', 'Harvard Magazine: the builders’ town', 'Harvard Magazine: la ciudad de los constructores', 'Harvard Magazine : la ville des bâtisseurs')),
 ('https://nautil.us/travels-in-geology-the-pyramids-of-giza-237415', _s(
  'Nautilus: a geologia das pirâmides', 'Nautilus: the geology of the pyramids', 'Nautilus: la geología de las pirámides', 'Nautilus : la géologie des pyramides')),
 ('https://www.al-monitor.com/originals/2024/11/stray-dogs-giza-become-tourist-draw-after-pyramid-puppy-sensation', _s(
  'Al-Monitor: os cães das pirâmides (17/11/2024)', 'Al-Monitor: the dogs of the pyramids (17/11/2024)', 'Al-Monitor: los perros de las pirámides (17/11/2024)', 'Al-Monitor : les chiens des pyramides (17/11/2024)')),
 ('https://egyptianstreets.com/2026/12/21/italian-content-creator-deported-from-egypt-after-pyramid-climb/', _s(
  'Egyptian Streets: deportação por subir na pirâmide e a lei (21/12/2026)', 'Egyptian Streets: deported for climbing the pyramid, and the law (21/12/2026)', 'Egyptian Streets: deportación por subir a la pirámide y la ley (21/12/2026)', 'Egyptian Streets : expulsion pour avoir grimpé sur la pyramide, et la loi (21/12/2026)')),
 ('https://pureniletours.com/egypt-tourist-scams/', _s(
  'Pure Nile Tours: golpes comuns nas pirâmides (27/11/2026)', 'Pure Nile Tours: common scams at the pyramids (27/11/2026)', 'Pure Nile Tours: timos comunes en las pirámides (27/11/2026)', 'Pure Nile Tours : arnaques courantes aux pyramides (27/11/2026)')),
 ('https://travelhealthpro.org.uk/country/71/egypt', _s(
  'TravelHealthPro: raiva, vacinas e saúde no Egito', 'TravelHealthPro: rabies, vaccines and health in Egypt', 'TravelHealthPro: rabia, vacunas y salud en Egipto', 'TravelHealthPro : rage, vaccins et santé en Égypte')),
 ('https://en.wikipedia.org/wiki/Visa_policy_of_Egypt', _s(
  'Wikipédia: política de vistos do Egito', 'Wikipedia: visa policy of Egypt', 'Wikipedia: política de visados de Egipto', 'Wikipédia : politique des visas de l’Égypte')),
 ('https://whc.unesco.org/ES/list/86', _s(
  'UNESCO: Mênfis e as pirâmides de Gizé a Dahshur', 'UNESCO: Memphis and the pyramids from Giza to Dahshur', 'UNESCO: Menfis y las pirámides de Guiza a Dahshur', 'UNESCO : Memphis et les pyramides de Gizeh à Dahchour')),
]
def _src(lg): return [(u, t[lg]) for u, t in SRC]

D['pt'] = dict(
 name='Pirâmides de Gizé — a visita com a nova entrada e o Grande Museu Egípcio',
 headline='Pirâmides de Gizé: quanto custa, por onde entrar e qual está aberta por dentro',
 kick='Pirâmides · Egito',
 resumo='A entrada custa 700 libras egípcias e inclui a Esfinge. Entrar na Grande Pirâmide é à parte: 1.500. Dá para ir por conta própria, pela entrada nova da estrada de Fayoum. Só o Grande Museu Egípcio, ao lado, exige reserva on-line com hora marcada. Vá de novembro a março.',
 seo_t='Pirâmides de Gizé: preço, entrada nova e museu GEM | WAS',
 seo_d='Pirâmides de Gizé: preço em 2026 e 2027, qual está aberta por dentro, entrada nova, camelos e golpes, Grande Museu Egípcio, Saqqara, visto e segurança.',
 cats='Cultura, Patrimônio, Arqueologia',
 lead='O ônibus elétrico faz a curva e para. De um lado está o deserto, vazio até o horizonte. Do outro, a cidade do Cairo encosta na areia, com prédios e buzinas. No meio estão as três pirâmides. De perto você já não vê a ponta: vê uma parede de blocos, um degrau de pedra em cima do outro.',
 alt='Canto da Grande Pirâmide à direita, com blocos de pedra em degraus, a pirâmide de Quéfren atrás com o topo ainda revestido, uma pirâmide menor ao longe, três pessoas de casaco junto a uma grade e céu azul',
 cap='A Grande Pirâmide, à direita, e a de Quéfren, atrás.',
 intro=['São três pirâmides grandes, de Quéops, Quéfren e Miquerinos, e a Esfinge, na beira do Cairo. Têm uns 4.500 anos. A de Quéops, a Grande Pirâmide, tinha 146,6 metros. Perdeu o topo e o revestimento, e hoje tem perto de 138. Foi a construção mais alta do mundo por cerca de 3.800 anos.',
        'A visita mudou em 2025. A entrada antiga, junto ao hotel Mena House, fechou. Agora se entra por um centro de visitantes na estrada Cairo-Fayoum, ao sul. Carro não passa. Ônibus elétricos grátis param em sete pontos. Conte meio dia para as pirâmides e outro meio dia, ou mais, para o museu.'],
 facts=[('Onde', 'Gizé, ao lado do Cairo'), ('Entrada', '700 libras egípcias, com a Esfinge'), ('Dentro da Grande Pirâmide', '1.500 libras a mais'),
        ('Horário', 'abre às 7h; última entrada às 16h'), ('Temporada', 'novembro a março'), ('Museu GEM', '1.830 libras, só com reserva')],
 stats=[('146,6 m', 'a altura original de Quéops'), ('138 m', 'a altura de hoje, mais ou menos'), ('73 m', 'de comprimento tem a Esfinge'), ('4.500', 'anos, mais ou menos')],
 todo_p='Chegue às 7h: são duas ou três horas mais calmas até os grupos, por volta das 10h. Deixe o museu para a tarde.',
 todo=[('Por dentro', 'Entrar na pirâmide', 'Na de Quéops você sobe curvado por uma rampa íngreme, baixa e quente até uma câmara de granito com um sarcófago vazio. Não há tumba pintada. A de Quéfren custa 280 libras e é parecida, com menos gente. A de Miquerinos fechou em setembro de 2026 para manutenção, sem data de volta.'),
       ('Do lado de fora', 'Mirante e Esfinge', 'O ônibus leva ao mirante, de onde se veem as três juntas. Termine na Esfinge, cortada na própria rocha. Ela deve ser obra de Quéfren. O portão ao lado dela não tem bilheteria: só serve para quem já comprou.'),
       ('Ao lado', 'Grande Museu Egípcio', 'Abriu por completo em novembro de 2025. Mostra mais de 5.000 peças de Tutancâmon e os barcos de Quéops. As galerias abrem das 9h às 18h, e até 21h na quarta e no sábado. Não vende na porta: compre no site oficial, com dia e hora.'),
       ('Mais ao sul', 'Saqqara e Dahshur', 'Saqqara tem a pirâmide em degraus de Djoser, mais antiga que as de Gizé. Custa 600 libras. Dahshur tem duas pirâmides grandes, a Vermelha e a Curvada, com muito menos gente. Custa 200. Dá para ver as duas num dia, com motorista.'),
       ('2 de agosto de 2027', 'O eclipse no Cairo', 'Aqui ele é parcial: 94,7% do Sol coberto às 12h55, começando às 11h33. O dia escurece um pouco, mas não vira noite. Use óculos ISO 12312-2 o tempo todo. Para o eclipse total é preciso ir a Luxor.')],
 map_p='O mapa mostra as pirâmides de Gizé (Giza), o centro do Cairo e, ao sul, Saqqara e Dahshur. O Grande Museu Egípcio fica a uns 2 km das pirâmides. Posições aproximadas.',
 map_alt='Mapa da região do Cairo com Gizé (Giza), Cairo, Saqqara e Dahshur',
 when=['De novembro a março os dias ficam entre 19 e 25 °C, e as noites pedem casaco. Dezembro a fevereiro é a época mais cheia. Novembro e março têm menos gente. Em abril e maio pode soprar o khamsin, um vento quente cheio de areia. De junho a setembro a máxima média fica entre 33 e 35 °C, com quase nenhuma sombra.',
       'O Ramadã de 2027 deve ir de 9 de fevereiro a 10 de março, conforme a lua. Nesse período os locais costumam abrir mais tarde e fechar mais cedo. Guias dão o horário normal das 7h às 17h, e a página do ministério ainda dizia das 8h às 16h em dezembro. Confira na véspera.'],
 get_p='Diga ao motorista “visitor centre, Fayoum Road”, e não só “pirâmides”. Assim você não cai no portão errado.',
 get=[('Do centro do Cairo', 'São uns 13 a 15 km, em 30 a 45 minutos. O Uber é o mais simples, porque mostra o preço antes. A linha 4 do metrô, com estação nas pirâmides, só deve abrir em 2028. Por enquanto dá para ir de metrô até Gizé e seguir de carro ou van.'),
      ('Do aeroporto do Cairo', 'São cerca de 40 km. A viagem leva de 45 minutos a 2 horas, conforme o trânsito. O Uber custava de 400 a 700 libras em dezembro de 2026.'),
      ('Do aeroporto Sphinx', 'Alguns voos chegam ao Sphinx (SPX), a oeste da cidade. São uns 48 km e 50 minutos até Gizé. Não há metrô ali: conte com táxi, aplicativo ou transporte reservado.')],
 cost=['Pirâmides mais museu dão 2.530 libras, uns 45 dólares (dezembro de 2026). Estudante com carteira paga metade. Entrar na Grande Pirâmide custa 1.500 libras desde janeiro de 2025, mas a página do ministério ainda mostrava 1.000: leve o valor maior. São poucos bilhetes por dia, e podem acabar no meio da manhã. A de Quéfren sobe de 280 para 500 libras em 1º de abril de 2027. O bilhete do planalto se compra no site egymonuments ou na entrada. Leve cartão, porque a bilheteria costuma aceitar só cartão, e um pouco de libras.',
       'Americanos, britânicos, franceses, espanhóis e portugueses compram o visto na chegada: 30 dólares em dinheiro, ou 36 com cartão no aeroporto do Cairo desde agosto de 2026. Também há o e-visa, no site do governo egípcio. Brasileiros precisam de visto; as listas que vimos não dizem se podem usar o e-visa ou comprar na chegada: pergunte ao consulado do Egito. Quem chega de país com febre amarela, como o Brasil, precisa do certificado de vacina. O passaporte deve valer por mais 6 meses. Confirme com a imigração antes de comprar a passagem.'],
 safe=['Os Estados Unidos põem o Egito no nível 2, cautela maior, por terrorismo, crime, saúde e minas terrestres (24 de novembro de 2026). O Reino Unido diz que atentados são prováveis no país e desaconselha viagens não essenciais a parte do deserto a oeste do Nilo (4 de dezembro de 2026). Ficam fora desse alerta a província de Gizé a nordeste do oásis de Bahariya e a estrada de Gizé a Farafra. A estrada de Bahariya a Siwa continua desaconselhada. Para ir a Bahariya ou a Farafra é preciso pedir licença antes e ter guia oficial. A página não cita as pirâmides. Fique na área de visita e não aceite passeio pelo deserto.',
       'Camelos e cavalos foram levados para uma área própria, e em julho de 2026 o governo falava em restringir os passeios. Você não precisa deles: o ônibus é grátis. Se for montar, combine antes, por escrito, o preço total e a volta. Golpe comum: alguém diz que a entrada fechou, ou dá um “presente” e depois cobra. Ninguém da rua vende bilhete oficial.',
       'Não entre na pirâmide se você tem claustrofobia, problema no joelho ou nas costas, ou passa mal com calor. O corredor é estreito, o ar é abafado e há gente subindo e descendo. Do lado de fora, o risco é o sol: leve água, chapéu e sapato fechado.',
       'Não faça carinho nos cães nem nos camelos: há raiva no Egito. Se for mordido, lave bem e procure um médico na hora. Mulheres sozinhas devem evitar os cantos isolados, dizem os Estados Unidos. Subir nas pirâmides é crime: dá ao menos um mês de prisão, multa de até 100.000 libras, ou os dois. Em dezembro de 2026 um estrangeiro foi deportado por isso. Em emergência, ambulância 123, polícia 122, polícia de turismo 126.'],
 nature=['Olhe os blocos de perto. A maior parte é calcário cheio de conchas redondas, os numulites, que viveram num mar de cerca de 50 milhões de anos atrás. A pedra saiu dali mesmo, logo ao sul. O revestimento branco veio de Tura, do outro lado do Nilo, e o granito, de Assuã.',
         'Uma matilha de uns oito cães vive entre as ruínas. Um deles, Apollo, ficou famoso em 2024 ao ser filmado no alto da pirâmide de Quéfren. A Esfinge sofre com a água que sobe do solo: a umidade seca na pedra e solta grãos.'],
 hist=['Quem construiu? Trabalhadores egípcios, não escravos, segundo os arqueólogos que escavam ali. Eles acharam a cidade onde os operários viviam, com padarias e ossos de boi em quantidade. Acharam também o cemitério deles, com cerca de 600 esqueletos, ao lado das pirâmides. Um tinha a perna operada e viveu mais 14 anos. As equipes assinavam nomes, como “Amigos de Quéops”.',
       'Era um trabalho duro e, em parte, uma obrigação com o rei. As estimativas vão de uns poucos milhares a 36.000 pessoas. A obra de Quéops levou de 10 a 20 anos, segundo o ministério. Em 1954 apareceu ao lado dela um barco de cedro desmontado, de 42 metros. Ele hoje está no Grande Museu Egípcio.'],
 tl=[('c. 2589 a.C.', 'Começa o reinado de Quéops, que manda erguer a Grande Pirâmide.'), ('c. 2558 a.C.', 'Começa o reinado de Quéfren, da segunda pirâmide.'),
     ('1954', 'O barco de Quéops é achado ao lado da pirâmide.'), ('1979', 'A área entra na lista do Patrimônio Mundial.')],
 src=_src('pt'),
)
D['en'] = dict(
 name='Pyramids of Giza — visiting with the new entrance and the Grand Egyptian Museum',
 headline='Pyramids of Giza: what it costs, where to enter and which one is open inside',
 kick='Pyramids · Egypt',
 resumo='Entry costs 700 Egyptian pounds and includes the Sphinx. Going inside the Great Pyramid is extra: 1,500. You can go on your own, through the new entrance on the Fayoum road. Only the Grand Egyptian Museum, next door, needs a timed online booking. Go from November to March.',
 seo_t='Pyramids of Giza: tickets, new entrance and museum | WAS',
 seo_d='Pyramids of Giza: 2026 and 2027 prices, which one is open inside, the new entrance, camels and scams, Grand Egyptian Museum, Saqqara, visa and safety.',
 cats='Culture, Heritage, Archaeology',
 lead='The electric bus rounds the bend and stops. On one side is the desert, empty to the horizon. On the other, the city of Cairo comes right up to the sand, with blocks of flats and car horns. In between stand the three pyramids. Up close you no longer see the point: you see a wall of blocks, one stone step on top of another.',
 alt='Corner of the Great Pyramid on the right, with stone blocks in steps, the pyramid of Khafre behind with its top still cased, a smaller pyramid in the distance, three people in coats by a railing and blue sky',
 cap='The Great Pyramid, on the right, and Khafre’s, behind.',
 intro=['There are three large pyramids, those of Khufu, Khafre and Menkaure, and the Sphinx, on the edge of Cairo. They are some 4,500 years old. Khufu’s, the Great Pyramid, was 146.6 metres high. It has lost its top and its casing, and now stands at about 138. It was the tallest structure in the world for around 3,800 years.',
        'The visit changed in 2025. The old entrance, by the Mena House hotel, closed. You now go in through a visitor centre on the Cairo-Fayoum road, to the south. Cars are not let through. Free electric buses stop at seven points. Allow half a day for the pyramids and another half day, or more, for the museum.'],
 facts=[('Where', 'Giza, next to Cairo'), ('Entry', '700 Egyptian pounds, with the Sphinx'), ('Inside the Great Pyramid', '1,500 pounds more'),
        ('Hours', 'opens at 7am; last entry at 4pm'), ('Season', 'November to March'), ('GEM museum', '1,830 pounds, by booking only')],
 stats=[('146.6 m', 'the original height of Khufu’s'), ('138 m', 'the height today, more or less'), ('73 m', 'the length of the Sphinx'), ('4,500', 'years old, more or less')],
 todo_p='Get there at 7am: you have two or three quieter hours before the groups, at around 10am. Leave the museum for the afternoon.',
 todo=[('Inside', 'Entering the pyramid', 'In Khufu’s you climb bent over, up a steep, low, hot ramp, to a granite chamber with an empty sarcophagus. There is no painted tomb. Khafre’s costs 280 pounds and is similar, with fewer people. Menkaure’s closed in September 2026 for maintenance, with no reopening date.'),
       ('Outside', 'Viewpoint and Sphinx', 'The bus takes you to the viewpoint, where you see all three together. Finish at the Sphinx, cut from the bedrock itself. It is most likely the work of Khafre. The gate beside it has no ticket office: it is only for people who have already bought.'),
       ('Next door', 'Grand Egyptian Museum', 'It opened in full in November 2025. It shows more than 5,000 pieces from Tutankhamun and Khufu’s boats. The galleries open from 9am to 6pm, and until 9pm on Wednesday and Saturday. Nothing is sold at the door: buy on the official site, for a set day and time.'),
       ('Further south', 'Saqqara and Dahshur', 'Saqqara has the step pyramid of Djoser, older than those at Giza. It costs 600 pounds. Dahshur has two large pyramids, the Red and the Bent, with far fewer people. It costs 200. You can see both in a day, with a driver.'),
       ('2 August 2027', 'The eclipse in Cairo', 'Here it is partial: 94.7% of the Sun covered at 12.55pm, starting at 11.33am. The day dims a little, but it does not turn to night. Wear ISO 12312-2 glasses the whole time. For the total eclipse you have to go to Luxor.')],
 map_p='The map shows the pyramids of Giza, central Cairo and, to the south, Saqqara and Dahshur. The Grand Egyptian Museum is some 2 km from the pyramids. Positions are approximate.',
 map_alt='Map of the Cairo area with Giza, Cairo, Saqqara and Dahshur',
 when=['From November to March days run between 19 and 25 °C, and nights call for a coat. December to February is the busiest time. November and March have fewer people. In April and May the khamsin can blow, a hot wind full of sand. From June to September the average high is between 33 and 35 °C, with almost no shade.',
       'Ramadan 2027 should run from 9 February to 10 March, depending on the moon. In that period sites usually open later and close earlier. Guides give normal hours as 7am to 5pm, and the ministry’s page still said 8am to 4pm in December. Check the day before.'],
 get_p='Tell the driver “visitor centre, Fayoum Road”, not just “pyramids”. That way you do not end up at the wrong gate.',
 get=[('From central Cairo', 'It is some 13 to 15 km, in 30 to 45 minutes. Uber is the simplest, because it shows the price first. Metro line 4, with a station at the pyramids, is only due to open in 2028. For now you can take the metro to Giza and carry on by car or minibus.'),
      ('From Cairo airport', 'It is about 40 km. The trip takes from 45 minutes to 2 hours, depending on traffic. Uber cost 400 to 700 pounds in December 2026.'),
      ('From Sphinx airport', 'Some flights land at Sphinx (SPX), west of the city. It is some 48 km and 50 minutes to Giza. There is no metro there: count on a taxi, an app or a booked transfer.')],
 cost=['Pyramids plus museum come to 2,530 pounds, some 45 dollars (December 2026). Students with a card pay half. Going inside the Great Pyramid has cost 1,500 pounds since January 2025, but the ministry’s page still showed 1,000: plan for the higher figure. There are few tickets a day, and they can run out by mid-morning. Khafre’s goes from 280 to 500 pounds on 1 April 2027. You buy the plateau ticket on the egymonuments site or at the entrance. Bring a card, because the ticket office usually takes only cards, and a few pounds.',
       'British, American, French, Spanish and Portuguese visitors can buy a visa on arrival: 30 dollars in cash, or 36 by card at Cairo airport since August 2026. There is also an e-visa, on the Egyptian government’s site. Brazilians need a visa; the lists we saw do not say whether they can use the e-visa or buy on arrival: ask the Egyptian consulate. If you arrive from a country with yellow fever, such as Brazil, you need the vaccination certificate. Your passport must be valid for 6 more months. Confirm with immigration before you buy a ticket.'],
 safe=['The United States puts Egypt at level 2, increased caution, for terrorism, crime, health and landmines (24 November 2026). The United Kingdom says terrorist attacks are likely in the country and advises against non-essential travel to parts of the desert west of the Nile (4 December 2026). That warning leaves out Giza Governorate north-east of the Bahariya Oasis and the road from Giza to Farafra. The road from Bahariya to Siwa is still advised against. To visit Bahariya or Farafra you must apply for a permit in advance and use an official guide. The page does not mention the pyramids. Stay in the visitor area and do not accept a desert ride.',
       'Camels and horses have been moved to an area of their own, and in July 2026 the government was talking of limiting the rides. You do not need them: the bus is free. If you do ride, agree the full price and the way back beforehand, in writing. A common scam: someone says the entrance is closed, or hands you a “gift” and then asks for money. Nobody in the street sells official tickets.',
       'Do not go inside the pyramid if you have claustrophobia, a bad knee or back, or trouble with heat. The passage is narrow, the air is stuffy and people are going up and down. Outside, the risk is the sun: bring water, a hat and closed shoes.',
       'Do not pet the dogs or the camels: there is rabies in Egypt. If you are bitten, wash it well and see a doctor at once. Women on their own should avoid isolated corners, says the United States. Climbing the pyramids is a crime: at least one month in prison, a fine of up to 100,000 pounds, or both. In December 2026 a foreigner was deported for it. In an emergency, ambulance 123, police 122, tourist police 126.'],
 nature=['Look at the blocks up close. Most are limestone full of round shells, nummulites, which lived in a sea some 50 million years ago. The stone came from right there, just to the south. The white casing came from Tura, across the Nile, and the granite from Aswan.',
         'A pack of about eight dogs lives among the ruins. One of them, Apollo, became famous in 2024 when filmed on top of Khafre’s pyramid. The Sphinx suffers from water rising out of the ground: the damp dries on the stone and loosens grains.'],
 hist=['Who built them? Egyptian workers, not slaves, according to the archaeologists who dig there. They found the town where the workers lived, with bakeries and cattle bones in quantity. They also found their cemetery, with about 600 skeletons, beside the pyramids. One had had an operation on his leg and lived 14 more years. The gangs signed names, such as “Friends of Khufu”.',
       'It was hard work and, in part, a duty owed to the king. Estimates run from a few thousand to 36,000 people. Khufu’s took 10 to 20 years to build, says the ministry. In 1954 a dismantled cedar boat, 42 metres long, turned up beside it. It is now in the Grand Egyptian Museum.'],
 tl=[('c. 2589 BC', 'The reign of Khufu begins; he orders the Great Pyramid.'), ('c. 2558 BC', 'The reign of Khafre, of the second pyramid, begins.'),
     ('1954', 'Khufu’s boat is found beside the pyramid.'), ('1979', 'The area joins the World Heritage List.')],
 src=_src('en'),
)
D['es'] = dict(
 name='Pirámides de Guiza — la visita con la nueva entrada y el Gran Museo Egipcio',
 headline='Pirámides de Guiza: cuánto cuesta, por dónde entrar y cuál está abierta por dentro',
 kick='Pirámides · Egipto',
 resumo='La entrada cuesta 700 libras egipcias e incluye la Esfinge. Entrar en la Gran Pirámide va aparte: 1500. Puedes ir por tu cuenta, por la nueva entrada de la carretera de Fayún. Solo el Gran Museo Egipcio, al lado, exige reserva en línea con hora. Ve de noviembre a marzo.',
 seo_t='Pirámides de Guiza: precio, nueva entrada y museo | WAS',
 seo_d='Pirámides de Guiza: precios de 2026 y 2027, cuál está abierta por dentro, nueva entrada, camellos y timos, Gran Museo Egipcio, Saqqara, visado y seguridad.',
 cats='Cultura, Patrimonio, Arqueología',
 lead='El autobús eléctrico toma la curva y para. A un lado está el desierto, vacío hasta el horizonte. Al otro, la ciudad de El Cairo llega hasta la arena, con edificios y bocinas. En medio están las tres pirámides. De cerca ya no ves la punta: ves una pared de bloques, un escalón de piedra encima de otro.',
 alt='Esquina de la Gran Pirámide a la derecha, con bloques de piedra en escalones, la pirámide de Kefrén detrás con la cima aún revestida, una pirámide menor a lo lejos, tres personas con abrigo junto a una valla y cielo azul',
 cap='La Gran Pirámide, a la derecha, y la de Kefrén, detrás.',
 intro=['Son tres pirámides grandes, las de Keops, Kefrén y Micerino, y la Esfinge, al borde de El Cairo. Tienen unos 4500 años. La de Keops, la Gran Pirámide, medía 146,6 metros. Perdió la cima y el revestimiento, y hoy mide cerca de 138. Fue la construcción más alta del mundo durante unos 3800 años.',
        'La visita cambió en 2025. La entrada antigua, junto al hotel Mena House, cerró. Ahora se entra por un centro de visitantes en la carretera El Cairo-Fayún, al sur. Los coches no pasan. Unos autobuses eléctricos gratis paran en siete puntos. Calcula medio día para las pirámides y otro medio, o más, para el museo.'],
 facts=[('Dónde', 'Guiza, al lado de El Cairo'), ('Entrada', '700 libras egipcias, con la Esfinge'), ('Dentro de la Gran Pirámide', '1500 libras más'),
        ('Horario', 'abre a las 7 h; última entrada a las 16 h'), ('Temporada', 'de noviembre a marzo'), ('Museo GEM', '1830 libras, solo con reserva')],
 stats=[('146,6 m', 'la altura original de la de Keops'), ('138 m', 'la altura de hoy, más o menos'), ('73 m', 'de largo tiene la Esfinge'), ('4500', 'años, más o menos')],
 todo_p='Llega a las 7 h: tienes dos o tres horas más tranquilas hasta los grupos, hacia las 10 h. Deja el museo para la tarde.',
 todo=[('Por dentro', 'Entrar en la pirámide', 'En la de Keops subes agachado por una rampa empinada, baja y calurosa hasta una cámara de granito con un sarcófago vacío. No hay tumba pintada. La de Kefrén cuesta 280 libras y es parecida, con menos gente. La de Micerino cerró en septiembre de 2026 por mantenimiento, sin fecha de vuelta.'),
       ('Por fuera', 'Mirador y Esfinge', 'El autobús te lleva al mirador, desde donde se ven las tres juntas. Termina en la Esfinge, tallada en la propia roca. Lo más probable es que sea obra de Kefrén. La puerta de al lado no tiene taquilla: solo sirve a quien ya ha comprado.'),
       ('Al lado', 'Gran Museo Egipcio', 'Abrió por completo en noviembre de 2025. Muestra más de 5000 piezas de Tutankamón y los barcos de Keops. Las galerías abren de 9 h a 18 h, y hasta las 21 h el miércoles y el sábado. No vende en la puerta: compra en la web oficial, con día y hora.'),
       ('Más al sur', 'Saqqara y Dahshur', 'Saqqara tiene la pirámide escalonada de Zoser, más antigua que las de Guiza. Cuesta 600 libras. Dahshur tiene dos pirámides grandes, la Roja y la Acodada, con mucha menos gente. Cuesta 200. Puedes ver las dos en un día, con conductor.'),
       ('2 de agosto de 2027', 'El eclipse en El Cairo', 'Aquí es parcial: el 94,7 % del Sol cubierto a las 12:55, y empieza a las 11:33. El día se oscurece un poco, pero no se hace de noche. Usa gafas ISO 12312-2 todo el tiempo. Para el eclipse total hay que ir a Luxor.')],
 map_p='El mapa muestra las pirámides de Guiza (Giza), el centro de El Cairo (Cairo) y, al sur, Saqqara y Dahshur. El Gran Museo Egipcio está a unos 2 km de las pirámides. Posiciones aproximadas.',
 map_alt='Mapa de la zona de El Cairo con Guiza (Giza), El Cairo (Cairo), Saqqara y Dahshur',
 when=['De noviembre a marzo los días están entre 19 y 25 °C, y las noches piden abrigo. De diciembre a febrero es la época con más gente. Noviembre y marzo tienen menos. En abril y mayo puede soplar el jamsín, un viento caliente lleno de arena. De junio a septiembre la máxima media está entre 33 y 35 °C, casi sin sombra.',
       'El Ramadán de 2027 debería ir del 9 de febrero al 10 de marzo, según la luna. En ese periodo los sitios suelen abrir más tarde y cerrar antes. Las guías dan como horario normal de 7 h a 17 h, y la página del ministerio aún decía de 8 h a 16 h en diciembre. Compruébalo la víspera.'],
 get_p='Dile al conductor «visitor centre, Fayoum Road», y no solo «pirámides». Así no acabas en la puerta equivocada.',
 get=[('Desde el centro de El Cairo', 'Son unos 13 a 15 km, en 30 a 45 minutos. Uber es lo más sencillo, porque muestra el precio antes. La línea 4 del metro, con estación en las pirámides, no debería abrir hasta 2028. Por ahora puedes ir en metro hasta Guiza y seguir en coche o furgoneta.'),
      ('Desde el aeropuerto de El Cairo', 'Son unos 40 km. El viaje dura de 45 minutos a 2 horas, según el tráfico. Uber costaba de 400 a 700 libras en diciembre de 2026.'),
      ('Desde el aeropuerto Sphinx', 'Algunos vuelos llegan al Sphinx (SPX), al oeste de la ciudad. Son unos 48 km y 50 minutos hasta Guiza. Allí no hay metro: cuenta con un taxi, una aplicación o un traslado reservado.')],
 cost=['Pirámides más museo suman 2530 libras, unos 45 dólares (diciembre de 2026). Los estudiantes con carné pagan la mitad. Entrar en la Gran Pirámide cuesta 1500 libras desde enero de 2025, pero la página del ministerio aún mostraba 1000: calcula la cifra mayor. Hay pocas entradas al día, y pueden acabarse a media mañana. La de Kefrén sube de 280 a 500 libras el 1 de abril de 2027. La entrada de la meseta se compra en la web egymonuments o en el acceso. Lleva tarjeta, porque la taquilla suele aceptar solo tarjeta, y algunas libras.',
       'Españoles, franceses, portugueses, británicos y estadounidenses compran el visado al llegar: 30 dólares en efectivo, o 36 con tarjeta en el aeropuerto de El Cairo desde agosto de 2026. También existe el e-visa, en la web del gobierno egipcio. Los brasileños necesitan visado; las listas que vimos no dicen si pueden usar el e-visa o comprarlo al llegar: pregunta al consulado de Egipto. Quien llega de un país con fiebre amarilla, como Brasil, necesita el certificado de vacuna. El pasaporte debe valer 6 meses más. Confírmalo con inmigración antes de comprar el billete.'],
 safe=['Estados Unidos sitúa a Egipto en el nivel 2, mayor precaución, por terrorismo, delincuencia, salud y minas terrestres (24 de noviembre de 2026). El Reino Unido dice que es probable que haya atentados en el país y desaconseja los viajes no esenciales a parte del desierto al oeste del Nilo (4 de diciembre de 2026). Quedan fuera de esa alerta la provincia de Guiza al noreste del oasis de Bahariya y la carretera de Guiza a Farafra. La carretera de Bahariya a Siwa sigue desaconsejada. Para ir a Bahariya o a Farafra hay que pedir un permiso antes y llevar guía oficial. La página no cita las pirámides. Quédate en la zona de visita y no aceptes paseos por el desierto.',
       'Los camellos y caballos pasaron a una zona propia, y en julio de 2026 el gobierno hablaba de restringir los paseos. No los necesitas: el autobús es gratis. Si montas, acuerda antes, por escrito, el precio total y la vuelta. Un timo común: alguien dice que la entrada está cerrada, o te da un «regalo» y luego pide dinero. Nadie en la calle vende entradas oficiales.',
       'No entres en la pirámide si tienes claustrofobia, problemas de rodilla o de espalda, o llevas mal el calor. El pasillo es estrecho, el aire está cargado y hay gente que sube y baja. Fuera, el riesgo es el sol: lleva agua, sombrero y calzado cerrado.',
       'No acaricies a los perros ni a los camellos: hay rabia en Egipto. Si te muerden, lava bien la herida y ve al médico enseguida. Las mujeres solas deben evitar los rincones aislados, dice Estados Unidos. Subir a las pirámides es delito: al menos un mes de cárcel, multa de hasta 100 000 libras, o las dos cosas. En diciembre de 2026 deportaron a un extranjero por eso. En una emergencia, ambulancia 123, policía 122, policía de turismo 126.'],
 nature=['Mira los bloques de cerca. La mayoría son de caliza llena de conchas redondas, los nummulites, que vivieron en un mar de hace unos 50 millones de años. La piedra salió de allí mismo, justo al sur. El revestimiento blanco vino de Tura, al otro lado del Nilo, y el granito, de Asuán.',
         'Una manada de unos ocho perros vive entre las ruinas. Uno de ellos, Apollo, se hizo famoso en 2024 cuando lo grabaron en lo alto de la pirámide de Kefrén. La Esfinge sufre con el agua que sube del suelo: la humedad se seca en la piedra y suelta granos.'],
 hist=['¿Quién las construyó? Trabajadores egipcios, no esclavos, según los arqueólogos que excavan allí. Encontraron la ciudad donde vivían los obreros, con panaderías y huesos de vaca en cantidad. Encontraron también su cementerio, con unos 600 esqueletos, al lado de las pirámides. Uno tenía la pierna operada y vivió 14 años más. Las cuadrillas firmaban con nombres, como «Amigos de Keops».',
       'Era un trabajo duro y, en parte, una obligación con el rey. Las estimaciones van de unos pocos miles a 36 000 personas. La obra de Keops duró de 10 a 20 años, según el ministerio. En 1954 apareció a su lado un barco de cedro desmontado, de 42 metros. Hoy está en el Gran Museo Egipcio.'],
 tl=[('c. 2589 a. C.', 'Empieza el reinado de Keops, que manda levantar la Gran Pirámide.'), ('c. 2558 a. C.', 'Empieza el reinado de Kefrén, el de la segunda pirámide.'),
     ('1954', 'Se encuentra el barco de Keops junto a la pirámide.'), ('1979', 'La zona entra en la lista del Patrimonio Mundial.')],
 src=_src('es'),
)
D['fr'] = dict(
 name='Pyramides de Gizeh — la visite avec la nouvelle entrée et le Grand Musée égyptien',
 headline='Pyramides de Gizeh : combien ça coûte, par où entrer et laquelle est ouverte à l’intérieur',
 kick='Pyramides · Égypte',
 resumo='L’entrée coûte 700 livres égyptiennes, Sphinx compris. Entrer dans la Grande Pyramide est en plus : 1 500. Vous pouvez y aller seul, par la nouvelle entrée de la route du Fayoum. Seul le Grand Musée égyptien, à côté, exige une réservation en ligne avec horaire. Venez de novembre à mars.',
 seo_t='Pyramides de Gizeh : prix, nouvelle entrée et musée | WAS',
 seo_d='Pyramides de Gizeh : prix 2026 et 2027, laquelle est ouverte à l’intérieur, nouvelle entrée, chameaux et arnaques, Grand Musée égyptien, visa et sécurité.',
 cats='Culture, Patrimoine, Archéologie',
 lead='Le bus électrique prend le virage et s’arrête. D’un côté, le désert, vide jusqu’à l’horizon. De l’autre, la ville du Caire touche le sable, avec ses immeubles et ses klaxons. Au milieu se dressent les trois pyramides. De près, vous ne voyez plus la pointe : vous voyez un mur de blocs, une marche de pierre sur une autre.',
 alt='Angle de la Grande Pyramide à droite, avec ses blocs de pierre en gradins, la pyramide de Khéphren derrière au sommet encore revêtu, une pyramide plus petite au loin, trois personnes en manteau près d’une barrière et un ciel bleu',
 cap='La Grande Pyramide, à droite, et celle de Khéphren, derrière.',
 intro=['Il y a trois grandes pyramides, celles de Khéops, de Khéphren et de Mykérinos, et le Sphinx, au bord du Caire. Elles ont environ 4 500 ans. Celle de Khéops, la Grande Pyramide, mesurait 146,6 mètres. Elle a perdu son sommet et son revêtement, et mesure aujourd’hui près de 138. Elle fut la plus haute construction du monde pendant environ 3 800 ans.',
        'La visite a changé en 2025. L’ancienne entrée, près de l’hôtel Mena House, a fermé. On entre maintenant par un centre des visiteurs sur la route Le Caire-Fayoum, au sud. Les voitures ne passent pas. Des bus électriques gratuits s’arrêtent en sept points. Comptez une demi-journée pour les pyramides et une autre, ou plus, pour le musée.'],
 facts=[('Où', 'Gizeh, à côté du Caire'), ('Entrée', '700 livres égyptiennes, Sphinx compris'), ('Dans la Grande Pyramide', '1 500 livres de plus'),
        ('Horaires', 'ouvre à 7 h ; dernière entrée à 16 h'), ('Saison', 'de novembre à mars'), ('Musée GEM', '1 830 livres, sur réservation seulement')],
 stats=[('146,6 m', 'la hauteur d’origine de celle de Khéops'), ('138 m', 'la hauteur actuelle, à peu près'), ('73 m', 'la longueur du Sphinx'), ('4 500', 'ans, à peu près')],
 todo_p='Arrivez à 7 h : vous avez deux ou trois heures plus calmes avant les groupes, vers 10 h. Gardez le musée pour l’après-midi.',
 todo=[('À l’intérieur', 'Entrer dans la pyramide', 'Dans celle de Khéops, vous montez courbé par une rampe raide, basse et chaude jusqu’à une chambre de granit avec un sarcophage vide. Il n’y a pas de tombe peinte. Celle de Khéphren coûte 280 livres et se ressemble, avec moins de monde. Celle de Mykérinos a fermé en septembre 2026 pour entretien, sans date de retour.'),
       ('À l’extérieur', 'Belvédère et Sphinx', 'Le bus vous mène au belvédère, d’où l’on voit les trois ensemble. Finissez par le Sphinx, taillé dans la roche même. C’est très probablement l’œuvre de Khéphren. La porte à côté n’a pas de billetterie : elle ne sert qu’à ceux qui ont déjà acheté.'),
       ('À côté', 'Grand Musée égyptien', 'Il a ouvert entièrement en novembre 2025. Il montre plus de 5 000 pièces de Toutânkhamon et les barques de Khéops. Les galeries ouvrent de 9 h à 18 h, et jusqu’à 21 h le mercredi et le samedi. Rien ne se vend à la porte : achetez sur le site officiel, avec jour et heure.'),
       ('Plus au sud', 'Saqqarah et Dahchour', 'Saqqarah a la pyramide à degrés de Djéser, plus ancienne que celles de Gizeh. L’entrée coûte 600 livres. Dahchour a deux grandes pyramides, la Rouge et la Rhomboïdale, avec bien moins de monde. L’entrée coûte 200. Vous pouvez voir les deux en un jour, avec un chauffeur.'),
       ('2 août 2027', 'L’éclipse au Caire', 'Ici, elle est partielle : 94,7 % du Soleil couvert à 12 h 55, avec un début à 11 h 33. Le jour baisse un peu, mais la nuit ne tombe pas. Portez tout le temps des lunettes ISO 12312-2. Pour l’éclipse totale, il faut aller à Louxor.')],
 map_p='La carte montre les pyramides de Gizeh (Giza), le centre du Caire (Cairo) et, au sud, Saqqarah (Saqqara) et Dahchour (Dahshur). Le Grand Musée égyptien est à environ 2 km des pyramides. Positions approximatives.',
 map_alt='Carte de la région du Caire avec Gizeh (Giza), Le Caire (Cairo), Saqqarah (Saqqara) et Dahchour (Dahshur)',
 when=['De novembre à mars, les journées vont de 19 à 25 °C, et les nuits demandent un manteau. De décembre à février, c’est la période la plus chargée. Novembre et mars sont plus calmes. En avril et mai peut souffler le khamsin, un vent chaud plein de sable. De juin à septembre, la maximale moyenne va de 33 à 35 °C, presque sans ombre.',
       'Le ramadan 2027 devrait aller du 9 février au 10 mars, selon la lune. À cette période, les sites ouvrent souvent plus tard et ferment plus tôt. Les guides donnent comme horaires normaux de 7 h à 17 h, et la page du ministère indiquait encore de 8 h à 16 h en décembre. Vérifiez la veille.'],
 get_p='Dites au chauffeur « visitor centre, Fayoum Road », et pas seulement « pyramides ». Vous éviterez la mauvaise porte.',
 get=[('Du centre du Caire', 'Il y a environ 13 à 15 km, en 30 à 45 minutes. Uber est le plus simple, car le prix s’affiche avant. La ligne 4 du métro, avec une station aux pyramides, ne devrait ouvrir qu’en 2028. Pour l’instant, vous pouvez prendre le métro jusqu’à Gizeh, puis une voiture ou un minibus.'),
      ('De l’aéroport du Caire', 'Il y a environ 40 km. Le trajet dure de 45 minutes à 2 heures, selon la circulation. Uber coûtait de 400 à 700 livres en décembre 2026.'),
      ('De l’aéroport Sphinx', 'Certains vols arrivent à Sphinx (SPX), à l’ouest de la ville. Il y a environ 48 km et 50 minutes jusqu’à Gizeh. Il n’y a pas de métro : comptez sur un taxi, une application ou un transfert réservé.')],
 cost=['Pyramides et musée font 2 530 livres au total, environ 45 dollars (décembre 2026). Les étudiants avec une carte paient moitié prix. Entrer dans la Grande Pyramide coûte 1 500 livres depuis janvier 2025, mais la page du ministère affichait encore 1 000 : prévoyez le montant le plus élevé. Il y a peu de billets par jour, et ils peuvent partir avant la fin de la matinée. Celle de Khéphren passe de 280 à 500 livres le 1er avril 2027. Le billet du plateau s’achète sur le site egymonuments ou à l’entrée. Prenez une carte, car la billetterie n’accepte souvent que la carte, et quelques livres.',
       'Français, Espagnols, Portugais, Britanniques et Américains achètent le visa à l’arrivée : 30 dollars en espèces, ou 36 par carte à l’aéroport du Caire depuis août 2026. Il existe aussi un e-visa, sur le site du gouvernement égyptien. Les Brésiliens ont besoin d’un visa ; les listes que nous avons vues ne disent pas s’ils peuvent utiliser l’e-visa ou l’acheter à l’arrivée : demandez au consulat d’Égypte. Si vous arrivez d’un pays touché par la fièvre jaune, comme le Brésil, il faut le certificat de vaccination. Le passeport doit rester valable 6 mois. Vérifiez auprès de l’immigration avant d’acheter le billet.'],
 safe=['Les États-Unis placent l’Égypte au niveau 2, prudence accrue, pour terrorisme, criminalité, santé et mines terrestres (24 novembre 2026). Le Royaume-Uni juge des attentats probables dans le pays et déconseille les voyages non essentiels dans une partie du désert à l’ouest du Nil (4 décembre 2026). Cette alerte ne vise ni le gouvernorat de Gizeh au nord-est de l’oasis de Bahariya, ni la route de Gizeh à Farafra. La route de Bahariya à Siwa reste déconseillée. Pour aller à Bahariya ou à Farafra, il faut demander un permis à l’avance et avoir un guide officiel. La page ne cite pas les pyramides. Restez dans la zone de visite et refusez les balades dans le désert.',
       'Les chameaux et les chevaux ont été déplacés dans une zone à part, et en juillet 2026 le gouvernement parlait de limiter les balades. Vous n’en avez pas besoin : le bus est gratuit. Si vous montez, fixez avant, par écrit, le prix total et le retour. Une arnaque courante : quelqu’un dit que l’entrée est fermée, ou vous donne un « cadeau » puis réclame de l’argent. Personne dans la rue ne vend de billets officiels.',
       'N’entrez pas dans la pyramide si vous êtes claustrophobe, si vous avez mal au genou ou au dos, ou si vous supportez mal la chaleur. Le couloir est étroit, l’air est lourd et des gens montent et descendent. Dehors, le risque est le soleil : prenez de l’eau, un chapeau et des chaussures fermées.',
       'Ne caressez ni les chiens ni les chameaux : la rage existe en Égypte. En cas de morsure, lavez bien la plaie et voyez un médecin tout de suite. Les femmes seules doivent éviter les coins isolés, disent les États-Unis. Grimper sur les pyramides est un délit : au moins un mois de prison, jusqu’à 100 000 livres d’amende, ou les deux. En décembre 2026, un étranger a été expulsé pour cela. En cas d’urgence, ambulance 123, police 122, police touristique 126.'],
 nature=['Regardez les blocs de près. La plupart sont en calcaire plein de coquilles rondes, les nummulites, qui vivaient dans une mer il y a environ 50 millions d’années. La pierre vient de là même, juste au sud. Le revêtement blanc venait de Toura, de l’autre côté du Nil, et le granit, d’Assouan.',
         'Une meute d’environ huit chiens vit parmi les ruines. L’un d’eux, Apollo, est devenu célèbre en 2024 quand on l’a filmé au sommet de la pyramide de Khéphren. Le Sphinx souffre de l’eau qui monte du sol : l’humidité sèche sur la pierre et détache des grains.'],
 hist=['Qui les a construites ? Des travailleurs égyptiens, pas des esclaves, selon les archéologues qui fouillent le site. Ils ont trouvé la ville où vivaient les ouvriers, avec des boulangeries et des os de bœuf en quantité. Ils ont aussi trouvé leur cimetière, avec environ 600 squelettes, à côté des pyramides. L’un avait été opéré de la jambe et vécut encore 14 ans. Les équipes signaient de noms comme « Amis de Khéops ».',
       'C’était un travail dur et, en partie, une obligation envers le roi. Les estimations vont de quelques milliers à 36 000 personnes. Le chantier de Khéops dura de 10 à 20 ans, selon le ministère. En 1954, on trouva à côté une barque de cèdre démontée, de 42 mètres. Elle est aujourd’hui au Grand Musée égyptien.'],
 tl=[('v. 2589 av. J.-C.', 'Début du règne de Khéops, qui fait élever la Grande Pyramide.'), ('v. 2558 av. J.-C.', 'Début du règne de Khéphren, celui de la deuxième pyramide.'),
     ('1954', 'La barque de Khéops est trouvée à côté de la pyramide.'), ('1979', 'Le site entre sur la liste du patrimoine mondial.')],
 src=_src('fr'),
)
