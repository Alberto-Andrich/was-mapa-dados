# Luxor e o Vale dos Reis, Egito, conta 2, 23/12/2026. EUA nível 2 (24/11/2026; nível 3 no Deserto Ocidental); Reino Unido não desaconselha Luxor nem o Vale dos Reis, citados como exceção no Deserto Ocidental (página de 04/12/2026). Eclipse total em 02/08/2027: horas calculadas para a cidade (6 min 21 s); 6 min 22 s em Karnak e Hatshepsut segundo o instituto NRIAG. Tumba de Nefertari: fontes em conflito, tratada como fechada até confirmação.
D = dict(
 data='2026-12-23', slug='luxor-valley-of-the-kings', cc='EG', geo=(25.6989, 32.6421), key='Luxor_Temple_R04-d87f739',
 continente='d52c4bb953694d98fa3dccaf1a298af1',
 photo_author='Marc Ryckaert', photo_lic='CC BY 3.0', photo_page='https://commons.wikimedia.org/wiki/File:Luxor_Temple_R04.jpg',
 photo_file='Luxor Temple R04.jpg', icon='expedicao', explorers=[],
 sameAs=['https://en.wikipedia.org/wiki/Luxor', 'https://en.wikipedia.org/wiki/Valley_of_the_Kings', 'https://whc.unesco.org/en/list/87/'],
 alt_names=['Luxor', 'Louxor', 'Lúxor', 'Valley of the Kings', 'Vale dos Reis', 'Valle de los Reyes', 'Vallée des Rois', 'Thebes', 'Tebas', 'Thèbes', 'Karnak', 'Luxor Temple', 'Templo de Luxor', 'Hatshepsut Temple', 'Deir el-Bahari', 'Tomb of Tutankhamun', 'Tumba de Tutancâmon', 'Valley of the Queens', 'Luxor eclipse 2027', 'Total solar eclipse of 2 August 2027'],
 mm={'k': 'D', 'c': [32.6421, 25.6989, 'Luxor'], 'bb': [29.6, 35.2, 24.6, 30.8],
     'pts': [[31.2497, 30.0626, 'Cairo', 'poi'], [33.8129, 27.2574, 'Hurghada', 'poi']]},
 months=['hi', 'hi', 'mid', 'mid', 'lo', 'lo', 'lo', 'lo', 'lo', 'mid', 'hi', 'hi'],
 legend={'pt': ('Dias de 23 a 29 °C, nov. a fev.', 'Dias de 30 a 36 °C, mar., abr. e out.', 'Dias de 39 a 42 °C, maio a set.; o eclipse é em 2 de agosto'),
         'en': ('Days of 23 to 29 °C, Nov to Feb', 'Days of 30 to 36 °C, Mar, Apr and Oct', 'Days of 39 to 42 °C, May to Sep; the eclipse is on 2 August'),
         'es': ('Días de 23 a 29 °C, nov. a feb.', 'Días de 30 a 36 °C, mar., abr. y oct.', 'Días de 39 a 42 °C, mayo a sept.; el eclipse es el 2 de agosto'),
         'fr': ('Journées de 23 à 29 °C, nov. à fév.', 'Journées de 30 à 36 °C, mars, avr. et oct.', 'Journées de 39 à 42 °C, mai à sept. ; l’éclipse est le 2 août')},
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
 ('https://www.gov.uk/foreign-travel-advice/egypt/safety-and-security', _s(
  'Governo do Reino Unido: segurança no Egito, com os balões', 'UK Government: safety in Egypt, including balloons', 'Gobierno del Reino Unido: seguridad en Egipto, con los globos', 'Gouvernement du Royaume-Uni : sécurité en Égypte, dont les montgolfières')),
 ('https://www.gov.uk/foreign-travel-advice/egypt/entry-requirements', _s(
  'Governo do Reino Unido: regras de entrada no Egito', 'UK Government: entry requirements for Egypt', 'Gobierno del Reino Unido: requisitos de entrada en Egipto', 'Gouvernement du Royaume-Uni : conditions d’entrée en Égypte')),
 ('https://eclipse.gsfc.nasa.gov/OH/OH2027.html', _s(
  'NASA: eclipses de 2027, com o ponto de maior duração', 'NASA: eclipses of 2027, with the point of longest duration', 'NASA: eclipses de 2027, con el punto de mayor duración', 'NASA : éclipses de 2027, avec le point de plus longue durée')),
 ('https://eclipseando.com/en/eclipse-in-egypt/luxor/', _s(
  'Eclipseando: horas do eclipse em Luxor, consultado em 23/12/2026', 'Eclipseando: eclipse times in Luxor, checked on 23/12/2026', 'Eclipseando: horas del eclipse en Luxor, consultado el 23/12/2026', 'Eclipseando : horaires de l’éclipse à Louxor, consulté le 23/12/2026')),
 ('https://orbitalradar.com/eclipse/2027-august-2/luxor', _s(
  'Orbital Radar: segunda conferência das horas em Luxor', 'Orbital Radar: second check of the times in Luxor', 'Orbital Radar: segunda comprobación de las horas en Luxor', 'Orbital Radar : seconde vérification des horaires à Louxor')),
 ('https://eclipseando.com/en/egypt/hurghada/', _s(
  'Eclipseando: eclipse parcial em Hurghada', 'Eclipseando: partial eclipse in Hurghada', 'Eclipseando: eclipse parcial en Hurghada', 'Eclipseando : éclipse partielle à Hurghada')),
 ('https://english.ahram.org.eg/News/583772.aspx', _s(
  'Ahram Online: inscrição em Karnak, Hatshepsut e Dendera e pacotes para o eclipse', 'Ahram Online: registration at Karnak, Hatshepsut and Dendera, and eclipse tours', 'Ahram Online: inscripción en Karnak, Hatshepsut y Dendera y paquetes para el eclipse', 'Ahram Online : inscription à Karnak, Hatchepsout et Dendérah, et voyages pour l’éclipse')),
 ('https://english.ahram.org.eg/News/577603.aspx', _s(
  'Ahram Online: preparação de Luxor e horários em estudo', 'Ahram Online: Luxor’s preparations and hours under review', 'Ahram Online: preparación de Luxor y horarios en estudio', 'Ahram Online : préparatifs de Louxor et horaires à l’étude')),
 ('https://aboutmsr.com/%d9%82%d8%a8%d9%84-%d8%b9%d8%a7%d9%85-%d9%85%d9%86-%d9%83%d8%b3%d9%88%d9%81-%d8%a7%d9%84%d8%b4%d9%85%d8%b3-2027/', _s(
  'About Msr: hotéis de Luxor quase cheios para o eclipse (06/08/2026, em árabe)', 'About Msr: Luxor hotels almost full for the eclipse (06/08/2026, in Arabic)', 'About Msr: hoteles de Luxor casi llenos para el eclipse (06/08/2026, en árabe)', 'About Msr : hôtels de Louxor presque complets pour l’éclipse (06/08/2026, en arabe)')),
 ('https://www.space.com/total-solar-eclipse-2027-complete-guide-where-when-how-to-see-it', _s(
  'Space.com: guia do eclipse, nuvens e calor em Luxor', 'Space.com: eclipse guide, cloud and heat in Luxor', 'Space.com: guía del eclipse, nubes y calor en Luxor', 'Space.com : guide de l’éclipse, nuages et chaleur à Louxor')),
 ('https://science.nasa.gov/eclipses/safety/', _s(
  'NASA: como proteger os olhos num eclipse', 'NASA: protecting your eyes in an eclipse', 'NASA: cómo proteger los ojos en un eclipse', 'NASA : protéger ses yeux pendant une éclipse')),
 ('https://www.timeanddate.com/time/change/egypt?year=2027', _s(
  'timeanddate: horário de verão do Egito em 2027', 'timeanddate: Egypt’s summer time in 2027', 'timeanddate: horario de verano de Egipto en 2027', 'timeanddate : heure d’été en Égypte en 2027')),
 ('https://egymonuments.gov.eg/archaeological-sites/valley-of-the-kings/', _s(
  'Ministério do Turismo e das Antiguidades do Egito: Vale dos Reis, preço e horário, consultado em 23/12/2026', 'Egypt’s Ministry of Tourism and Antiquities: Valley of the Kings, price and hours, checked on 23/12/2026',
  'Ministerio de Turismo y Antigüedades de Egipto: Valle de los Reyes, precio y horario, consultado el 23/12/2026', 'Ministère égyptien du Tourisme et des Antiquités : Vallée des Rois, prix et horaires, consulté le 23/12/2026')),
 ('https://egymonuments.gov.eg/archaeological-sites/karnak/', _s(
  'Ministério do Turismo e das Antiguidades do Egito: Karnak', 'Egypt’s Ministry of Tourism and Antiquities: Karnak', 'Ministerio de Turismo y Antigüedades de Egipto: Karnak', 'Ministère égyptien du Tourisme et des Antiquités : Karnak')),
 ('https://egymonuments.gov.eg/en/monuments/hatshepsut-temple', _s(
  'Ministério do Turismo e das Antiguidades do Egito: templo de Hatshepsut', 'Egypt’s Ministry of Tourism and Antiquities: Temple of Hatshepsut', 'Ministerio de Turismo y Antigüedades de Egipto: templo de Hatshepsut', 'Ministère égyptien du Tourisme et des Antiquités : temple d’Hatchepsout')),
 ('https://egymonuments.gov.eg/en/world-heritage/ancient-thebes-and-its-necropolis/', _s(
  'Ministério do Turismo e das Antiguidades do Egito: Tebas e a avenida das esfinges', 'Egypt’s Ministry of Tourism and Antiquities: Thebes and the Avenue of Sphinxes', 'Ministerio de Turismo y Antigüedades de Egipto: Tebas y la avenida de las esfinges', 'Ministère égyptien du Tourisme et des Antiquités : Thèbes et l’allée des sphinx')),
 ('https://exploreluxor.org/luxor-entrance-fees', _s(
  'Explore Luxor: tabela de preços e a tumba de Nefertari (16/10/2026)', 'Explore Luxor: price list and the tomb of Nefertari (16/10/2026)', 'Explore Luxor: tabla de precios y la tumba de Nefertari (16/10/2026)', 'Explore Luxor : liste des prix et tombe de Néfertari (16/10/2026)')),
 ('https://www.egypttoursportal.com/en-gb/blog/egypt-travel-guide/egypt-attractions-ticket-prices-and-opening-hours/', _s(
  'Egypt Tours Portal: preços, Luxor Pass e cartão (12/11/2026)', 'Egypt Tours Portal: prices, Luxor Pass and cards (12/11/2026)', 'Egypt Tours Portal: precios, Luxor Pass y tarjeta (12/11/2026)', 'Egypt Tours Portal : prix, Luxor Pass et carte (12/11/2026)')),
 ('https://www.weseektravel.com/best-tombs-in-valley-of-the-kings/', _s(
  'We Seek Travel: tumbas abertas e bilhetes extras (novembro de 2026)', 'We Seek Travel: open tombs and extra tickets (November 2026)', 'We Seek Travel: tumbas abiertas y entradas extra (noviembre de 2026)', 'We Seek Travel : tombes ouvertes et billets en plus (novembre 2026)')),
 ('https://www.egypttoday.com/Article/1/149489/Hot-air-balloon-flights-resume-in-Luxor-after-a-3', _s(
  'Egypt Today: balões voltam depois da pausa de verão (15/09/2026)', 'Egypt Today: balloons return after the summer pause (15/09/2026)', 'Egypt Today: los globos vuelven tras la pausa de verano (15/09/2026)', 'Egypt Today : reprise des montgolfières après la pause d’été (15/09/2026)')),
 ('https://pureniletours.com/luxor-hot-air-balloon/', _s(
  'Pure Nile Tours: preço e duração do voo de balão (09/11/2026)', 'Pure Nile Tours: balloon price and flight time (09/11/2026)', 'Pure Nile Tours: precio y duración del vuelo en globo (09/11/2026)', 'Pure Nile Tours : prix et durée du vol en montgolfière (09/11/2026)')),
 ('https://en.wikipedia.org/wiki/Hot_air_ballooning_in_Luxor', _s(
  'Wikipédia: balões em Luxor e acidentes', 'Wikipedia: ballooning in Luxor and accidents', 'Wikipedia: globos en Luxor y accidentes', 'Wikipédia : montgolfières à Louxor et accidents')),
 ('https://exploreluxor.org/?p=9947', _s(
  'Explore Luxor: balsa, bicicleta e táxi (16/10/2026)', 'Explore Luxor: ferry, bicycle and taxi (16/10/2026)', 'Explore Luxor: ferri, bicicleta y taxi (16/10/2026)', 'Explore Luxor : bac, vélo et taxi (16/10/2026)')),
 ('https://exploreluxor.org/luxor-travel-cost', _s(
  'Explore Luxor: quanto custa por dia', 'Explore Luxor: daily costs', 'Explore Luxor: cuánto cuesta al día', 'Explore Luxor : budget par jour')),
 ('https://exploreluxor.org/faq/', _s(
  'Explore Luxor: quantos dias e como lidar com vendedores', 'Explore Luxor: how many days and dealing with vendors', 'Explore Luxor: cuántos días y cómo tratar con vendedores', 'Explore Luxor : combien de jours et comment gérer les vendeurs')),
 ('https://www.seat61.com/cairo-to-luxor-and-aswan-by-sleeper-train.htm', _s(
  'Seat61: trem noturno do Cairo a Luxor', 'Seat61: sleeper train from Cairo to Luxor', 'Seat61: tren nocturno de El Cairo a Luxor', 'Seat61 : train de nuit du Caire à Louxor')),
 ('https://exploreluxor.org/?p=17755', _s(
  'Explore Luxor: do Cairo a Luxor de avião, trem e ônibus (25/08/2026)', 'Explore Luxor: Cairo to Luxor by plane, train and bus (25/08/2026)', 'Explore Luxor: de El Cairo a Luxor en avión, tren y autobús (25/08/2026)', 'Explore Luxor : du Caire à Louxor en avion, train et bus (25/08/2026)')),
 ('https://www.rome2rio.com/Bus/Luxor/Hurghada', _s(
  'Rome2Rio: ônibus entre Hurghada e Luxor', 'Rome2Rio: buses between Hurghada and Luxor', 'Rome2Rio: autobuses entre Hurghada y Luxor', 'Rome2Rio : bus entre Hurghada et Louxor')),
 ('https://climatestotravel.com/climate/egypt/luxor', _s(
  'Climates to Travel: clima de Luxor', 'Climates to Travel: climate of Luxor', 'Climates to Travel: clima de Luxor', 'Climates to Travel : climat de Louxor')),
 ('https://blog.wego.com/ramadan-in-egypt/', _s(
  'Wego: Ramadã de 2027 no Egito', 'Wego: Ramadan 2027 in Egypt', 'Wego: Ramadán de 2027 en Egipto', 'Wego : ramadan 2027 en Égypte')),
 ('https://travelhealthpro.org.uk/news/hus-and-stec-associated-with-travel-to-egypt', _s(
  'TravelHealthPro: casos de E. coli em viajantes (26/11/2026)', 'TravelHealthPro: E. coli cases in travellers (26/11/2026)', 'TravelHealthPro: casos de E. coli en viajeros (26/11/2026)', 'TravelHealthPro : cas d’E. coli chez des voyageurs (26/11/2026)')),
 ('https://travelhealthpro.org.uk/country/71/egypt', _s(
  'TravelHealthPro: vacinas e saúde no Egito', 'TravelHealthPro: vaccines and health in Egypt', 'TravelHealthPro: vacunas y salud en Egipto', 'TravelHealthPro : vaccins et santé en Égypte')),
 ('https://en.wikipedia.org/wiki/Visa_policy_of_Egypt', _s(
  'Wikipédia: política de vistos do Egito', 'Wikipedia: visa policy of Egypt', 'Wikipedia: política de visados de Egipto', 'Wikipédia : politique des visas de l’Égypte')),
 ('https://birdingplaces.eu/en/birdingplaces/egypt/luxor-crocodile-island', _s(
  'Birdingplaces: aves da Ilha do Crocodilo', 'Birdingplaces: birds of Crocodile Island', 'Birdingplaces: aves de la Isla del Cocodrilo', 'Birdingplaces : oiseaux de l’île du Crocodile')),
 ('https://exploreluxor.org/wildlife-in-luxor', _s(
  'Explore Luxor: animais da região', 'Explore Luxor: wildlife of the area', 'Explore Luxor: animales de la zona', 'Explore Luxor : faune de la région')),
 ('https://en.wikivoyage.org/wiki/Valley_of_the_Kings', _s(
  'Wikivoyage: Vale dos Reis e a descoberta de 1922', 'Wikivoyage: Valley of the Kings and the 1922 find', 'Wikivoyage: Valle de los Reyes y el hallazgo de 1922', 'Wikivoyage : Vallée des Rois et la découverte de 1922')),
 ('https://www.nationalgeographic.com/travel/best-of-the-world-2027/article/luxor-egypt', _s(
  'National Geographic: Luxor em 2027 (20/10/2026)', 'National Geographic: Luxor in 2027 (20/10/2026)', 'National Geographic: Luxor en 2027 (20/10/2026)', 'National Geographic : Louxor en 2027 (20/10/2026)')),
]
def _src(lg): return [(u, t[lg]) for u, t in SRC]

D['pt'] = dict(
 name='Luxor e o Vale dos Reis — tumbas, templos e o eclipse total de 2027',
 headline='Luxor: o eclipse de 2 de agosto de 2027, os bilhetes e as tumbas que valem o extra',
 kick='Templos e tumbas · Egito',
 resumo='Em 2 de agosto de 2027 o Sol some por mais de 6 minutos em Luxor. Os hotéis já estavam quase cheios em agosto de 2026: só vá com cama confirmada. Sem o eclipse, vá de novembro a fevereiro. O Vale dos Reis custa 750 libras egípcias, com três tumbas.',
 seo_t='Luxor e Vale dos Reis: eclipse 2027, preços e tumbas | WAS',
 seo_d='Luxor: horas do eclipse de 2/8/2027, hotéis, preço do Vale dos Reis e de Karnak, tumbas, balão, segurança, visto e como chegar do Cairo e do mar Vermelho.',
 cats='Cultura, Patrimônio, Eclipse',
 lead='Às seis da manhã a bilheteria abre e o vale ainda está na sombra. Você entra por um corredor inclinado na rocha. As paredes têm cor: azul, amarelo, vermelho, figuras em fila até o fundo. Ninguém fala alto. Quando você sai, a luz bate branca na pedra e o calor já começou.',
 alt='Templo de Luxor visto de lado, com duas torres de pedra da entrada à esquerda, uma fila de colunas à direita, um minarete branco e outro antigo atrás, areia na frente e céu azul', cap='O templo de Luxor visto de lado.',
 intro=['Luxor fica sobre a antiga Tebas, grande cidade dos faraós do Império Novo. Na margem leste do Nilo estão a cidade, Karnak e o templo de Luxor. Na margem oeste estão o Vale dos Reis e os templos funerários. Dá para ver tudo por conta própria. Reserve ao menos três dias.',
        'O eclipse total cai numa segunda-feira, 2 de agosto de 2027. Em Luxor, o Sol começa a sumir às 11h40. Fica todo coberto das 13h02 às 13h08, por 6 minutos e 21 segundos, e volta inteiro às 14h26. O Sol estará a 82 graus, quase em cima da cabeça. As horas já contam o horário de verão. O máximo do eclipse no mundo, 6 minutos e 23 segundos, fica a uns 60 km dali, segundo a NASA.'],
 facts=[('Onde', 'Luxor, Alto Egito, às margens do Nilo'), ('Eclipse total', '2 de agosto de 2027, das 13h02 às 13h08'), ('Vale dos Reis', '750 libras egípcias, com três tumbas'),
        ('Horário', 'das 6h às 17h no vale e em Karnak'), ('Temporada', 'novembro a fevereiro'), ('Quantos dias', 'três, no mínimo')],
 stats=[('6 min 21 s', 'de Sol coberto em Luxor'), ('41 °C', 'máxima média em agosto'), ('60+', 'tumbas reais no vale'), ('134', 'colunas na grande sala de Karnak')],
 todo_p='Comece cedo, na hora em que abre, e deixe o meio do dia para a sombra. Um dia para cada margem é o básico.',
 todo=[('2 de agosto de 2027', 'Ver o eclipse', 'O instituto de astronomia do Egito, NRIAG, abriu inscrição para assistir em Karnak, em Hatshepsut e em Dendera, até 30 de junho de 2027 ou até lotar. O preço desses três ainda não saiu, e o ingresso do templo é à parte. O governo ainda estuda o horário dos monumentos nesse dia.'),
       ('Margem oeste', 'Vale dos Reis', 'O bilhete vale para três tumbas da lista do dia, que muda. Pagam extra: Tutancâmon, 700 libras; Seti I, 2.000; Ramsés V e VI, 220. A de Ramsés dá muita cor por pouco dinheiro. A de Tutancâmon é pequena e tem menos pintura.'),
       ('Margem leste', 'Karnak e o templo de Luxor', 'Karnak tem uma sala com 134 colunas, e as doze do meio chegam a uns 21 metros. Custa 600 libras. O templo de Luxor custa 500 e fica aberto até a noite. Uma avenida de esfinges de 2,7 km liga os dois.'),
       ('Margem oeste', 'Hatshepsut e Nefertari', 'O templo de Hatshepsut sobe a encosta em três andares e custa 440 libras. A tumba de Nefertari fechou em março de 2024. Um guia local a dava como fechada em outubro de 2026, mas agências ainda anunciam bilhete. Confirme antes de contar com ela.'),
       ('Ao nascer do sol', 'Balão', 'O voo dura de 45 a 60 minutos e custa de 50 a 130 dólares. Em 2026 os balões pararam de junho a agosto, por causa do calor. Não conte com eles no eclipse. Leia a parte de segurança antes de comprar.')],
 map_p='O mapa mostra Luxor, no Nilo, a cidade do Cairo, ao norte, e Hurghada, no mar Vermelho. O Vale dos Reis fica do outro lado do rio, na frente de Luxor. Posições aproximadas.',
 map_alt='Mapa do Egito com Luxor, Cairo e Hurghada',
 when=['De novembro a fevereiro os dias ficam entre 23 e 29 °C. Em janeiro a noite cai para 7 °C. É também a época mais cheia. Março, abril e outubro são quentes, de 30 a 36 °C. De maio a setembro a máxima média passa de 39 °C. Quase nunca chove.',
       'Em agosto a máxima média é de 41 °C e o recorde é 47,8. O céu costuma estar limpo: um meteorologista calcula 0,7% de nuvens no começo do mês. O Ramadã de 2027 deve ir de 9 de fevereiro a 10 de março, e os locais costumam fechar mais cedo nesse período.'],
 get_p='A cidade tem aeroporto, estação de trem e ônibus. Para cruzar o Nilo, use a balsa pública.',
 get=[('Do Cairo', 'O voo leva cerca de 1 hora. O trem noturno sai por 110 a 170 dólares por pessoa e chega entre 5h35 e 9h; a venda abre 4 a 5 meses antes. De ônibus são 9 a 10 horas. Para o eclipse, compre assim que abrir.'),
      ('Do mar Vermelho', 'De Hurghada o ônibus leva cerca de 4 horas. Muita gente faz bate e volta, num dia muito longo. Atenção: em Hurghada o eclipse é parcial, com 98,5% do Sol coberto. Para ver o céu escurecer de vez é preciso vir até Luxor.'),
      ('Na margem oeste', 'A balsa pública custa de 5 a 10 libras e leva uns 10 minutos. Do outro lado há táxi, van e aluguel de bicicleta. Um motorista por meio dia custava de 250 a 350 libras em 2026. A bicicleta só é boa ideia no inverno. Combine o preço antes de sair.')],
 cost=['Vale dos Reis, Hatshepsut, Karnak e templo de Luxor somam 2.290 libras, uns 40 dólares (dezembro de 2026). Medinet Habu sobe de 220 para 300 libras em 1º de abril de 2027. O Luxor Pass vale 5 dias seguidos: 130 dólares, ou 250 com Seti I e com Nefertari, se estiver aberta. Paga-se em dinheiro. O governo vende bilhete on-line no site egymonuments. Leve cartão, porque a maioria das bilheterias só aceita cartão, e libras para gorjeta e balsa. Para o eclipse os preços são outros: em agosto de 2026 uma noite aparecia por 9.315 dólares, e pacotes de fora custam de 3.800 a mais de 11.000 por pessoa.',
       'Americanos, britânicos, franceses, espanhóis e portugueses compram o visto na chegada: 30 dólares em dinheiro, ou 36 com cartão no aeroporto do Cairo desde agosto de 2026. Também há o e-visa, no site do governo egípcio. Brasileiros precisam de visto; as listas que vimos não dizem se podem usar o e-visa ou comprar na chegada: pergunte ao consulado do Egito. Quem chega de país com febre amarela, como o Brasil, precisa do certificado de vacina. O passaporte deve valer por mais 6 meses. Confirme com a imigração antes de comprar a passagem.'],
 safe=['Os Estados Unidos põem o Egito no nível 2, cautela maior, por terrorismo, crime, saúde e minas terrestres (24 de novembro de 2026). O deserto a oeste do Nilo está no nível 3. O Reino Unido diz que atentados são prováveis no país. Desaconselha viagens não essenciais a esse deserto, mas deixa Luxor e o Vale dos Reis de fora do alerta (4 de dezembro de 2026). Não saia para o deserto por conta própria.',
       'No eclipse, use óculos com a norma ISO 12312-2 o tempo todo. Só tire quando o Sol sumir por completo, e ponha de volta no primeiro brilho. Óculos escuros não servem. Nunca olhe por câmera ou binóculo sem filtro próprio na frente da lente. O calor é o outro perigo: chegue cedo, fique na sombra, beba água sem parar e não planeje caminhada.',
       'Balão: um incêndio em 2013 matou 19 pessoas, e um acidente com vento forte matou um turista em 2018. O governo britânico diz que algumas agências do país deixaram de vender o voo porque não conseguiram verificar a segurança. Se for, escolha a empresa com calma e aceite o cancelamento por vento.',
       'Vendedores insistem muito. Diga “não, obrigado” e siga andando; “depois” vira sim. Presente grátis termina em cobrança. Em 2026 a Inglaterra contou 71 casos de E. coli em quem voltou do Egito: beba água fechada e coma comida quente. Mulheres sozinhas relatam assédio. Em emergência, ambulância 123, polícia 122, polícia de turismo 126.'],
 nature=['O Nilo corta a cidade, e o verde acaba onde a água não chega. Na Ilha do Crocodilo, logo ao sul, vivem a garça-branca-pequena, a garça-vermelha, a poupa e o martim-pescador-malhado. Dá para andar por lá em qualquer época. No inverno chegam patos.',
         'Na beira do rio aparecem o lagarto-do-nilo e o mangusto-egípcio. No deserto atrás das tumbas vivem raposas e ouriços. No vale quase não há sombra. Não toque nas paredes nem use flash: suor e luz estragam a pintura.'],
 hist=['O primeiro enterro real confirmado no vale é o de Tutemés I, por volta de 1500 a.C. Os faraós queriam tumbas escondidas na rocha, longe dos ladrões. São mais de sessenta tumbas reais. Hatshepsut, que governou como faraó, fez o seu templo perto dali, desenhado por Senenmut.',
       'Quase todos os reis do Império Novo deixaram obra em Karnak. Em 1922 Howard Carter achou a tumba de Tutancâmon quase intacta. O tesouro hoje está no Grande Museu Egípcio, em Gizé. A avenida das esfinges reabriu em 25 de novembro de 2021, depois de décadas de escavação.'],
 tl=[('c. 1473 a.C.', 'Hatshepsut assume o trono do Egito.'), ('1922', 'Howard Carter encontra a tumba de Tutancâmon.'),
     ('1979', 'Tebas entra na lista do Patrimônio Mundial.'), ('2021', 'A avenida das esfinges é reaberta.')],
 src=_src('pt'),
)
D['en'] = dict(
 name='Luxor and the Valley of the Kings — tombs, temples and the 2027 total eclipse',
 headline='Luxor: the eclipse of 2 August 2027, the tickets and the tombs worth paying extra for',
 kick='Temples and tombs · Egypt',
 resumo='On 2 August 2027 the Sun vanishes for over 6 minutes in Luxor. Hotels were already almost full in August 2026: go only with a confirmed bed. If you can skip the eclipse, come from November to February. The Valley of the Kings costs 750 Egyptian pounds, with three tombs.',
 seo_t='Luxor and Valley of the Kings: 2027 eclipse, tickets | WAS',
 seo_d='Luxor guide: times of the 2 August 2027 eclipse, hotels, Valley of the Kings and Karnak prices, tombs, balloons, safety, visa and how to get there.',
 cats='Culture, Heritage, Eclipse',
 lead='At six in the morning the ticket office opens and the valley is still in shadow. You walk in down a sloping corridor cut in the rock. The walls have colour: blue, yellow, red, figures in a line all the way down. Nobody speaks loudly. When you come out, the light is white on the stone and the heat has begun.',
 alt='Luxor Temple seen from the side, with the two stone towers of the entrance on the left, a row of columns on the right, a white minaret and an older one behind, sand in front and blue sky', cap='Luxor Temple seen from the side.',
 intro=['Luxor stands on ancient Thebes, the great city of the New Kingdom pharaohs. On the east bank of the Nile are the town, Karnak and Luxor Temple. On the west bank are the Valley of the Kings and the mortuary temples. You can see it all on your own. Allow at least three days.',
        'The total eclipse falls on a Monday, 2 August 2027. In Luxor the Sun starts to disappear at 11.40am. It is fully covered from 1.02pm to 1.08pm, for 6 minutes and 21 seconds, and is whole again at 2.26pm. The Sun will be 82 degrees up, almost overhead. These times already include summer time. The longest totality anywhere, 6 minutes and 23 seconds, is some 60 km away, according to NASA.'],
 facts=[('Where', 'Luxor, Upper Egypt, on the banks of the Nile'), ('Total eclipse', '2 August 2027, 1.02pm to 1.08pm'), ('Valley of the Kings', '750 Egyptian pounds, with three tombs'),
        ('Hours', '6am to 5pm in the valley and at Karnak'), ('Season', 'November to February'), ('How many days', 'three, at least')],
 stats=[('6 min 21 s', 'of covered Sun in Luxor'), ('41 °C', 'average high in August'), ('60+', 'royal tombs in the valley'), ('134', 'columns in Karnak’s great hall')],
 todo_p='Start early, at opening time, and keep the middle of the day for the shade. One day for each bank is the minimum.',
 todo=[('2 August 2027', 'See the eclipse', 'Egypt’s astronomy institute, NRIAG, has opened registration to watch at Karnak, Hatshepsut and Dendera, until 30 June 2027 or until full. The price for those three is not out yet, and temple admission is separate. The government is still looking at monument hours for that day.'),
       ('West bank', 'Valley of the Kings', 'The ticket covers three tombs from the day’s list, which changes. These cost extra: Tutankhamun, 700 pounds; Seti I, 2,000; Ramses V and VI, 220. The Ramses tomb gives a lot of colour for little money. Tutankhamun’s is small and has less painting.'),
       ('East bank', 'Karnak and Luxor Temple', 'Karnak has a hall of 134 columns, and the twelve in the middle reach some 21 metres. It costs 600 pounds. Luxor Temple costs 500 and stays open into the evening. An avenue of sphinxes 2.7 km long joins the two.'),
       ('West bank', 'Hatshepsut and Nefertari', 'The Temple of Hatshepsut climbs the hillside on three levels and costs 440 pounds. The tomb of Nefertari closed in March 2024. A local guide still listed it as closed in October 2026, but agencies go on advertising tickets. Check before you count on it.'),
       ('At sunrise', 'Balloon', 'The flight lasts 45 to 60 minutes and costs 50 to 130 dollars. In 2026 the balloons stopped from June to August because of the heat. Do not count on them for the eclipse. Read the safety section before you buy.')],
 map_p='The map shows Luxor, on the Nile, the city of Cairo, to the north, and Hurghada, on the Red Sea. The Valley of the Kings is across the river, opposite Luxor. Positions are approximate.',
 map_alt='Map of Egypt with Luxor, Cairo and Hurghada',
 when=['From November to February days run between 23 and 29 °C. In January nights drop to 7 °C. It is also the busiest time. March, April and October are hot, from 30 to 36 °C. From May to September the average high is above 39 °C. It almost never rains.',
       'In August the average high is 41 °C and the record is 47.8. The sky is usually clear: one meteorologist puts cloud at 0.7% early in the month. Ramadan 2027 should run from 9 February to 10 March, and sites usually close earlier in that period.'],
 get_p='The town has an airport, a railway station and buses. To cross the Nile, use the public ferry.',
 get=[('From Cairo', 'The flight takes about 1 hour. The sleeper train costs 110 to 170 dollars a person and arrives between 5.35am and 9am; sales open 4 to 5 months ahead. By bus it is 9 to 10 hours. For the eclipse, buy as soon as sales open.'),
      ('From the Red Sea', 'From Hurghada the bus takes about 4 hours. Many people come and go in one very long day. Take note: in Hurghada the eclipse is partial, with 98.5% of the Sun covered. To see the sky go properly dark you have to come to Luxor.'),
      ('On the west bank', 'The public ferry costs 5 to 10 pounds and takes some 10 minutes. On the other side there are taxis, minibuses and bicycles for hire. A driver for half a day cost 250 to 350 pounds in 2026. A bicycle is only a good idea in winter. Agree the price before you set off.')],
 cost=['The Valley of the Kings, Hatshepsut, Karnak and Luxor Temple add up to 2,290 pounds, some 40 dollars (December 2026). Medinet Habu goes from 220 to 300 pounds on 1 April 2027. The Luxor Pass is valid for 5 days in a row: 130 dollars, or 250 with Seti I and with Nefertari, if it is open. You pay in cash. The government sells tickets online on the egymonuments site. Bring a card, because most ticket offices take only cards, and pounds for tips and the ferry. For the eclipse prices are another matter: in August 2026 one night was listed at 9,315 dollars, and tours from abroad cost from 3,800 to more than 11,000 a person.',
       'British, American, French, Spanish and Portuguese visitors can buy a visa on arrival: 30 dollars in cash, or 36 by card at Cairo airport since August 2026. There is also an e-visa, on the Egyptian government’s site. Brazilians need a visa; the lists we saw do not say whether they can use the e-visa or buy on arrival: ask the Egyptian consulate. If you arrive from a country with yellow fever, such as Brazil, you need the vaccination certificate. Your passport must be valid for 6 more months. Confirm with immigration before you buy a ticket.'],
 safe=['The United States puts Egypt at level 2, increased caution, for terrorism, crime, health and landmines (24 November 2026). The desert west of the Nile is at level 3. The United Kingdom says terrorist attacks are likely in the country. It advises against non-essential travel to that desert, but leaves Luxor and the Valley of the Kings out of the warning (4 December 2026). Do not head into the desert on your own.',
       'For the eclipse, wear glasses that meet the ISO 12312-2 standard the whole time. Take them off only when the Sun is completely gone, and put them back on at the first glint. Sunglasses will not do. Never look through a camera or binoculars without a proper filter on the front of the lens. Heat is the other danger: arrive early, stay in the shade, keep drinking water and plan no walks.',
       'Balloons: a fire in 2013 killed 19 people, and an accident in high wind killed one tourist in 2018. The British government says some UK operators stopped selling the flights because they could not verify safety. If you go, choose the company with care and accept a cancellation for wind.',
       'Vendors are very persistent. Say “no, thank you” and keep walking; “later” is heard as yes. A free gift ends in a bill. In 2026 England counted 71 cases of E. coli in people back from Egypt: drink sealed water and eat hot food. Women on their own report harassment. In an emergency, ambulance 123, police 122, tourist police 126.'],
 nature=['The Nile runs through the town, and the green ends where the water stops. On Crocodile Island, just to the south, live the little egret, the purple heron, the hoopoe and the pied kingfisher. You can walk there at any time of year. Ducks arrive in winter.',
         'The Nile monitor and the Egyptian mongoose turn up along the river. Foxes and hedgehogs live in the desert behind the tombs. There is almost no shade in the valley. Do not touch the walls or use flash: sweat and light damage the paint.'],
 hist=['The first confirmed royal burial in the valley is that of Thutmose I, around 1500 BC. The pharaohs wanted tombs hidden in the rock, away from thieves. There are more than sixty royal tombs. Hatshepsut, who ruled as pharaoh, built her temple nearby, designed by Senenmut.',
       'Almost every king of the New Kingdom left work at Karnak. In 1922 Howard Carter found the tomb of Tutankhamun nearly intact. The treasure is now in the Grand Egyptian Museum, in Giza. The avenue of sphinxes reopened on 25 November 2021, after decades of digging.'],
 tl=[('c. 1473 BC', 'Hatshepsut takes the throne of Egypt.'), ('1922', 'Howard Carter finds the tomb of Tutankhamun.'),
     ('1979', 'Thebes joins the World Heritage List.'), ('2021', 'The avenue of sphinxes reopens.')],
 src=_src('en'),
)
D['es'] = dict(
 name='Luxor y el Valle de los Reyes — tumbas, templos y el eclipse total de 2027',
 headline='Luxor: el eclipse del 2 de agosto de 2027, las entradas y las tumbas que valen el extra',
 kick='Templos y tumbas · Egipto',
 resumo='El 2 de agosto de 2027 el Sol desaparece más de 6 minutos en Luxor. Los hoteles ya estaban casi llenos en agosto de 2026: ve solo con cama confirmada. Sin eclipse, ve de noviembre a febrero. El Valle de los Reyes cuesta 750 libras egipcias, con tres tumbas.',
 seo_t='Luxor y Valle de los Reyes: eclipse 2027 y precios | WAS',
 seo_d='Luxor: horas del eclipse del 2/8/2027, hoteles, precio del Valle de los Reyes y de Karnak, tumbas, globo, seguridad, visado y cómo llegar desde El Cairo.',
 cats='Cultura, Patrimonio, Eclipse',
 lead='A las seis de la mañana abre la taquilla y el valle sigue en sombra. Entras por un pasillo inclinado en la roca. Las paredes tienen color: azul, amarillo, rojo, figuras en fila hasta el fondo. Nadie habla alto. Cuando sales, la luz cae blanca sobre la piedra y el calor ya ha empezado.',
 alt='Templo de Luxor visto de lado, con las dos torres de piedra de la entrada a la izquierda, una fila de columnas a la derecha, un minarete blanco y otro antiguo detrás, arena delante y cielo azul', cap='El templo de Luxor visto de lado.',
 intro=['Luxor está sobre la antigua Tebas, gran ciudad de los faraones del Imperio Nuevo. En la orilla este del Nilo están la ciudad, Karnak y el templo de Luxor. En la orilla oeste están el Valle de los Reyes y los templos funerarios. Puedes verlo todo por tu cuenta. Reserva al menos tres días.',
        'El eclipse total cae en lunes, 2 de agosto de 2027. En Luxor el Sol empieza a desaparecer a las 11:40. Queda cubierto del todo de las 13:02 a las 13:08, durante 6 minutos y 21 segundos, y vuelve entero a las 14:26. El Sol estará a 82 grados, casi encima de la cabeza. Las horas ya cuentan el horario de verano. La mayor duración del mundo, 6 minutos y 23 segundos, queda a unos 60 km de allí, según la NASA.'],
 facts=[('Dónde', 'Luxor, Alto Egipto, a orillas del Nilo'), ('Eclipse total', '2 de agosto de 2027, de 13:02 a 13:08'), ('Valle de los Reyes', '750 libras egipcias, con tres tumbas'),
        ('Horario', 'de 6:00 a 17:00 en el valle y en Karnak'), ('Temporada', 'de noviembre a febrero'), ('Cuántos días', 'tres, como mínimo')],
 stats=[('6 min 21 s', 'de Sol cubierto en Luxor'), ('41 °C', 'máxima media en agosto'), ('60+', 'tumbas reales en el valle'), ('134', 'columnas en la gran sala de Karnak')],
 todo_p='Empieza temprano, a la hora de apertura, y deja el mediodía para la sombra. Un día para cada orilla es lo básico.',
 todo=[('2 de agosto de 2027', 'Ver el eclipse', 'El instituto de astronomía de Egipto, NRIAG, abrió inscripción para verlo en Karnak, en Hatshepsut y en Dendera, hasta el 30 de junio de 2027 o hasta llenar. El precio de esos tres aún no ha salido, y la entrada al templo va aparte. El gobierno todavía estudia el horario de los monumentos ese día.'),
       ('Orilla oeste', 'Valle de los Reyes', 'La entrada vale para tres tumbas de la lista del día, que cambia. Se pagan aparte: Tutankamón, 700 libras; Seti I, 2000; Ramsés V y VI, 220. La de Ramsés da mucho color por poco dinero. La de Tutankamón es pequeña y tiene menos pintura.'),
       ('Orilla este', 'Karnak y el templo de Luxor', 'Karnak tiene una sala con 134 columnas, y las doce del centro llegan a unos 21 metros. Cuesta 600 libras. El templo de Luxor cuesta 500 y abre hasta la noche. Una avenida de esfinges de 2,7 km une los dos.'),
       ('Orilla oeste', 'Hatshepsut y Nefertari', 'El templo de Hatshepsut sube la ladera en tres niveles y cuesta 440 libras. La tumba de Nefertari cerró en marzo de 2024. Una guía local la daba por cerrada en octubre de 2026, pero hay agencias que siguen anunciando entradas. Compruébalo antes de contar con ella.'),
       ('Al amanecer', 'Globo', 'El vuelo dura de 45 a 60 minutos y cuesta de 50 a 130 dólares. En 2026 los globos pararon de junio a agosto por el calor. No cuentes con ellos para el eclipse. Lee la parte de seguridad antes de comprar.')],
 map_p='El mapa muestra Luxor, en el Nilo, la ciudad de El Cairo (Cairo), al norte, y Hurghada, en el mar Rojo. El Valle de los Reyes está al otro lado del río, frente a Luxor. Posiciones aproximadas.',
 map_alt='Mapa de Egipto con Luxor, El Cairo (Cairo) y Hurghada',
 when=['De noviembre a febrero los días están entre 23 y 29 °C. En enero la noche baja a 7 °C. También es la época con más gente. Marzo, abril y octubre son calurosos, de 30 a 36 °C. De mayo a septiembre la máxima media pasa de 39 °C. Casi nunca llueve.',
       'En agosto la máxima media es de 41 °C y el récord es 47,8. El cielo suele estar limpio: un meteorólogo calcula un 0,7 % de nubes a principios de mes. El Ramadán de 2027 debería ir del 9 de febrero al 10 de marzo, y los sitios suelen cerrar antes en ese periodo.'],
 get_p='La ciudad tiene aeropuerto, estación de tren y autobuses. Para cruzar el Nilo, usa el ferri público.',
 get=[('Desde El Cairo', 'El vuelo dura alrededor de 1 hora. El tren nocturno cuesta de 110 a 170 dólares por persona y llega entre las 5:35 y las 9:00; la venta abre 4 a 5 meses antes. En autobús son 9 a 10 horas. Para el eclipse, compra en cuanto abra.'),
      ('Desde el mar Rojo', 'Desde Hurghada el autobús tarda unas 4 horas. Mucha gente va y vuelve en un día muy largo. Atención: en Hurghada el eclipse es parcial, con el 98,5 % del Sol cubierto. Para ver oscurecer el cielo de verdad hay que venir a Luxor.'),
      ('En la orilla oeste', 'El ferri público cuesta de 5 a 10 libras y tarda unos 10 minutos. Al otro lado hay taxis, furgonetas y alquiler de bicicletas. Un conductor por medio día costaba de 250 a 350 libras en 2026. La bicicleta solo es buena idea en invierno. Acuerda el precio antes de salir.')],
 cost=['El Valle de los Reyes, Hatshepsut, Karnak y el templo de Luxor suman 2290 libras, unos 40 dólares (diciembre de 2026). Medinet Habu sube de 220 a 300 libras el 1 de abril de 2027. El Luxor Pass vale 5 días seguidos: 130 dólares, o 250 con Seti I y con Nefertari, si está abierta. Se paga en efectivo. El gobierno vende entradas en línea en la web egymonuments. Lleva tarjeta, porque la mayoría de las taquillas solo acepta tarjeta, y libras para propinas y el ferri. Para el eclipse los precios son otros: en agosto de 2026 una noche aparecía por 9315 dólares, y los paquetes desde el extranjero cuestan de 3800 a más de 11 000 por persona.',
       'Españoles, franceses, portugueses, británicos y estadounidenses compran el visado al llegar: 30 dólares en efectivo, o 36 con tarjeta en el aeropuerto de El Cairo desde agosto de 2026. También existe el e-visa, en la web del gobierno egipcio. Los brasileños necesitan visado; las listas que vimos no dicen si pueden usar el e-visa o comprarlo al llegar: pregunta al consulado de Egipto. Quien llega de un país con fiebre amarilla, como Brasil, necesita el certificado de vacuna. El pasaporte debe valer 6 meses más. Confírmalo con inmigración antes de comprar el billete.'],
 safe=['Estados Unidos sitúa a Egipto en el nivel 2, mayor precaución, por terrorismo, delincuencia, salud y minas terrestres (24 de noviembre de 2026). El desierto al oeste del Nilo está en el nivel 3. El Reino Unido dice que es probable que haya atentados en el país. Desaconseja los viajes no esenciales a ese desierto, pero deja Luxor y el Valle de los Reyes fuera de la alerta (4 de diciembre de 2026). No te metas en el desierto por tu cuenta.',
       'En el eclipse, usa gafas con la norma ISO 12312-2 todo el tiempo. Quítatelas solo cuando el Sol desaparezca por completo, y vuelve a ponértelas con el primer brillo. Las gafas de sol no sirven. Nunca mires por una cámara o unos prismáticos sin un filtro adecuado delante de la lente. El calor es el otro peligro: llega temprano, quédate a la sombra, bebe agua sin parar y no planees caminatas.',
       'Globo: un incendio en 2013 mató a 19 personas, y un accidente con viento fuerte mató a un turista en 2018. El gobierno británico dice que algunas agencias del país dejaron de vender el vuelo porque no pudieron verificar la seguridad. Si vas, elige la empresa con calma y acepta la cancelación por viento.',
       'Los vendedores insisten mucho. Di «no, gracias» y sigue andando; «luego» se entiende como un sí. El regalo gratis acaba en cobro. En 2026 Inglaterra contó 71 casos de E. coli en personas que volvían de Egipto: bebe agua cerrada y come comida caliente. Mujeres que viajan solas cuentan casos de acoso. En una emergencia, ambulancia 123, policía 122, policía de turismo 126.'],
 nature=['El Nilo cruza la ciudad, y el verde acaba donde no llega el agua. En la Isla del Cocodrilo, justo al sur, viven la garceta común, la garza imperial, la abubilla y el martín pescador pío. Puedes pasear por allí en cualquier época. En invierno llegan patos.',
         'En la orilla del río aparecen el varano del Nilo y la mangosta egipcia. En el desierto, detrás de las tumbas, viven zorros y erizos. En el valle casi no hay sombra. No toques las paredes ni uses flash: el sudor y la luz estropean la pintura.'],
 hist=['El primer entierro real confirmado en el valle es el de Tutmosis I, hacia 1500 a. C. Los faraones querían tumbas escondidas en la roca, lejos de los ladrones. Hay más de sesenta tumbas reales. Hatshepsut, que gobernó como faraón, hizo su templo cerca de allí, diseñado por Senenmut.',
       'Casi todos los reyes del Imperio Nuevo dejaron obra en Karnak. En 1922 Howard Carter encontró la tumba de Tutankamón casi intacta. El tesoro está hoy en el Gran Museo Egipcio, en Guiza. La avenida de las esfinges reabrió el 25 de noviembre de 2021, tras décadas de excavación.'],
 tl=[('c. 1473 a. C.', 'Hatshepsut sube al trono de Egipto.'), ('1922', 'Howard Carter encuentra la tumba de Tutankamón.'),
     ('1979', 'Tebas entra en la lista del Patrimonio Mundial.'), ('2021', 'Se reabre la avenida de las esfinges.')],
 src=_src('es'),
)
D['fr'] = dict(
 name='Louxor et la Vallée des Rois — tombes, temples et l’éclipse totale de 2027',
 headline='Louxor : l’éclipse du 2 août 2027, les billets et les tombes qui valent le supplément',
 kick='Temples et tombes · Égypte',
 resumo='Le 2 août 2027, le Soleil disparaît plus de 6 minutes à Louxor. Les hôtels étaient déjà presque complets en août 2026 : ne partez qu’avec un lit confirmé. Hors éclipse, venez de novembre à février. La Vallée des Rois coûte 750 livres égyptiennes, avec trois tombes.',
 seo_t='Louxor et Vallée des Rois : éclipse 2027 et prix | WAS',
 seo_d='Louxor : horaires de l’éclipse du 2/8/2027, hôtels, prix de la Vallée des Rois et de Karnak, tombes, montgolfière, sécurité, visa et accès depuis Le Caire.',
 cats='Culture, Patrimoine, Éclipse',
 lead='À six heures du matin, la billetterie ouvre et la vallée est encore dans l’ombre. Vous entrez par un couloir en pente taillé dans la roche. Les murs ont des couleurs : bleu, jaune, rouge, des figures en file jusqu’au fond. Personne ne parle fort. À la sortie, la lumière est blanche sur la pierre et la chaleur a commencé.',
 alt='Temple de Louxor vu de côté, avec les deux tours de pierre de l’entrée à gauche, une rangée de colonnes à droite, un minaret blanc et un autre ancien derrière, du sable devant et un ciel bleu', cap='Le temple de Louxor vu de côté.',
 intro=['Louxor se trouve sur l’ancienne Thèbes, grande ville des pharaons du Nouvel Empire. Sur la rive est du Nil, il y a la ville, Karnak et le temple de Louxor. Sur la rive ouest, la Vallée des Rois et les temples funéraires. Vous pouvez tout voir par vous-même. Prévoyez au moins trois jours.',
        'L’éclipse totale tombe un lundi, le 2 août 2027. À Louxor, le Soleil commence à disparaître à 11 h 40. Il est entièrement couvert de 13 h 02 à 13 h 08, pendant 6 minutes et 21 secondes, et redevient entier à 14 h 26. Il sera à 82 degrés, presque au-dessus de votre tête. Ces heures tiennent déjà compte de l’heure d’été. La plus longue durée au monde, 6 minutes et 23 secondes, se situe à environ 60 km de là, selon la NASA.'],
 facts=[('Où', 'Louxor, Haute-Égypte, au bord du Nil'), ('Éclipse totale', '2 août 2027, de 13 h 02 à 13 h 08'), ('Vallée des Rois', '750 livres égyptiennes, avec trois tombes'),
        ('Horaires', 'de 6 h à 17 h dans la vallée et à Karnak'), ('Saison', 'de novembre à février'), ('Combien de jours', 'trois, au minimum')],
 stats=[('6 min 21 s', 'de Soleil couvert à Louxor'), ('41 °C', 'maximale moyenne en août'), ('60+', 'tombes royales dans la vallée'), ('134', 'colonnes dans la grande salle de Karnak')],
 todo_p='Commencez tôt, dès l’ouverture, et gardez le milieu de la journée pour l’ombre. Un jour par rive est le minimum.',
 todo=[('2 août 2027', 'Voir l’éclipse', 'L’institut d’astronomie égyptien, le NRIAG, a ouvert les inscriptions pour l’observer à Karnak, à Hatchepsout et à Dendérah, jusqu’au 30 juin 2027 ou jusqu’à épuisement des places. Le prix de ces trois sites n’est pas encore connu, et l’entrée du temple est en plus. Le gouvernement étudie encore les horaires des monuments ce jour-là.'),
       ('Rive ouest', 'Vallée des Rois', 'Le billet donne droit à trois tombes de la liste du jour, qui change. En supplément : Toutânkhamon, 700 livres ; Séthi Ier, 2 000 ; Ramsès V et VI, 220. Celle de Ramsès offre beaucoup de couleurs pour peu d’argent. Celle de Toutânkhamon est petite et moins peinte.'),
       ('Rive est', 'Karnak et le temple de Louxor', 'Karnak possède une salle de 134 colonnes, et les douze du centre atteignent environ 21 mètres. L’entrée coûte 600 livres. Le temple de Louxor coûte 500 et reste ouvert en soirée. Une allée de sphinx de 2,7 km relie les deux.'),
       ('Rive ouest', 'Hatchepsout et Néfertari', 'Le temple d’Hatchepsout monte la pente sur trois niveaux et coûte 440 livres. La tombe de Néfertari a fermé en mars 2024. Un guide local la donnait fermée en octobre 2026, mais des agences annoncent encore des billets. Vérifiez avant de compter dessus.'),
       ('Au lever du soleil', 'Montgolfière', 'Le vol dure de 45 à 60 minutes et coûte de 50 à 130 dollars. En 2026, les ballons se sont arrêtés de juin à août à cause de la chaleur. Ne comptez pas dessus pour l’éclipse. Lisez la partie sécurité avant d’acheter.')],
 map_p='La carte montre Louxor (Luxor), sur le Nil, la ville du Caire (Cairo), au nord, et Hurghada, sur la mer Rouge. La Vallée des Rois est de l’autre côté du fleuve, en face de Louxor. Positions approximatives.',
 map_alt='Carte de l’Égypte avec Louxor (Luxor), Le Caire (Cairo) et Hurghada',
 when=['De novembre à février, les journées vont de 23 à 29 °C. En janvier, la nuit descend à 7 °C. C’est aussi la période la plus fréquentée. Mars, avril et octobre sont chauds, de 30 à 36 °C. De mai à septembre, la maximale moyenne dépasse 39 °C. Il ne pleut presque jamais.',
       'En août, la maximale moyenne est de 41 °C et le record de 47,8. Le ciel est le plus souvent dégagé : un météorologue compte 0,7 % de nuages en début de mois. Le ramadan 2027 devrait aller du 9 février au 10 mars, et les sites ferment souvent plus tôt à cette période.'],
 get_p='La ville a un aéroport, une gare et des bus. Pour traverser le Nil, prenez le bac public.',
 get=[('Du Caire', 'Le vol dure environ 1 heure. Le train de nuit coûte de 110 à 170 dollars par personne et arrive entre 5 h 35 et 9 h ; la vente ouvre 4 à 5 mois avant. En bus, comptez 9 à 10 heures. Pour l’éclipse, achetez dès l’ouverture.'),
      ('De la mer Rouge', 'De Hurghada, le bus met environ 4 heures. Beaucoup font l’aller-retour dans une très longue journée. Attention : à Hurghada, l’éclipse est partielle, avec 98,5 % du Soleil couvert. Pour voir le ciel s’assombrir vraiment, il faut venir à Louxor.'),
      ('Sur la rive ouest', 'Le bac public coûte de 5 à 10 livres et met environ 10 minutes. De l’autre côté, il y a des taxis, des minibus et des vélos à louer. Un chauffeur pour une demi-journée coûtait de 250 à 350 livres en 2026. Le vélo n’est une bonne idée qu’en hiver. Fixez le prix avant de partir.')],
 cost=['La Vallée des Rois, Hatchepsout, Karnak et le temple de Louxor font 2 290 livres au total, environ 40 dollars (décembre 2026). Médinet Habou passe de 220 à 300 livres le 1er avril 2027. Le Luxor Pass vaut 5 jours de suite : 130 dollars, ou 250 avec Séthi Ier et avec Néfertari, si elle est ouverte. On paie en espèces. Le gouvernement vend des billets en ligne sur le site egymonuments. Prenez une carte, car la plupart des billetteries n’acceptent que la carte, et des livres pour les pourboires et le bac. Pour l’éclipse, les prix sont tout autres : en août 2026, une nuit était affichée à 9 315 dollars, et les voyages organisés depuis l’étranger coûtent de 3 800 à plus de 11 000 par personne.',
       'Français, Espagnols, Portugais, Britanniques et Américains achètent le visa à l’arrivée : 30 dollars en espèces, ou 36 par carte à l’aéroport du Caire depuis août 2026. Il existe aussi un e-visa, sur le site du gouvernement égyptien. Les Brésiliens ont besoin d’un visa ; les listes que nous avons vues ne disent pas s’ils peuvent utiliser l’e-visa ou l’acheter à l’arrivée : demandez au consulat d’Égypte. Si vous arrivez d’un pays touché par la fièvre jaune, comme le Brésil, il faut le certificat de vaccination. Le passeport doit rester valable 6 mois. Vérifiez auprès de l’immigration avant d’acheter le billet.'],
 safe=['Les États-Unis placent l’Égypte au niveau 2, prudence accrue, pour terrorisme, criminalité, santé et mines terrestres (24 novembre 2026). Le désert à l’ouest du Nil est au niveau 3. Le Royaume-Uni juge des attentats probables dans le pays. Il déconseille les voyages non essentiels dans ce désert, mais laisse Louxor et la Vallée des Rois hors de l’alerte (4 décembre 2026). Ne partez pas seul dans le désert.',
       'Pendant l’éclipse, portez tout le temps des lunettes à la norme ISO 12312-2. Ne les retirez que lorsque le Soleil a complètement disparu, et remettez-les au premier éclat. Des lunettes de soleil ne suffisent pas. Ne regardez jamais dans un appareil photo ou des jumelles sans filtre adapté devant l’objectif. La chaleur est l’autre danger : arrivez tôt, restez à l’ombre, buvez sans arrêt et ne prévoyez pas de marche.',
       'Montgolfière : un incendie a tué 19 personnes en 2013, et un accident par vent fort a tué un touriste en 2018. Le gouvernement britannique dit que certaines agences du pays ont cessé de vendre ce vol parce qu’elles n’ont pas pu vérifier la sécurité. Si vous y allez, choisissez la compagnie avec soin et acceptez l’annulation pour cause de vent.',
       'Les vendeurs insistent beaucoup. Dites « non, merci » et continuez à marcher ; « plus tard » est compris comme un oui. Le cadeau gratuit finit par une demande d’argent. En 2026, l’Angleterre a compté 71 cas d’E. coli chez des personnes revenues d’Égypte : buvez de l’eau en bouteille fermée et mangez chaud. Des femmes seules signalent du harcèlement. En cas d’urgence, ambulance 123, police 122, police touristique 126.'],
 nature=['Le Nil traverse la ville, et le vert s’arrête là où l’eau n’arrive plus. Sur l’île du Crocodile, juste au sud, vivent l’aigrette garzette, le héron pourpré, la huppe et le martin-pêcheur pie. Vous pouvez vous y promener en toute saison. Des canards arrivent en hiver.',
         'Au bord du fleuve, on croise le varan du Nil et la mangouste d’Égypte. Dans le désert, derrière les tombes, vivent des renards et des hérissons. Il n’y a presque pas d’ombre dans la vallée. Ne touchez pas les murs et n’utilisez pas de flash : la sueur et la lumière abîment la peinture.'],
 hist=['La première sépulture royale confirmée dans la vallée est celle de Thoutmôsis Ier, vers 1500 av. J.-C. Les pharaons voulaient des tombes cachées dans la roche, loin des voleurs. Il y a plus de soixante tombes royales. Hatchepsout, qui régna comme pharaon, fit bâtir son temple tout près, dessiné par Senenmout.',
       'Presque tous les rois du Nouvel Empire ont laissé une œuvre à Karnak. En 1922, Howard Carter trouva la tombe de Toutânkhamon presque intacte. Le trésor est aujourd’hui au Grand Musée égyptien, à Gizeh. L’allée des sphinx a rouvert le 25 novembre 2021, après des décennies de fouilles.'],
 tl=[('v. 1473 av. J.-C.', 'Hatchepsout monte sur le trône d’Égypte.'), ('1922', 'Howard Carter trouve la tombe de Toutânkhamon.'),
     ('1979', 'Thèbes entre sur la liste du patrimoine mondial.'), ('2021', 'L’allée des sphinx rouvre.')],
 src=_src('fr'),
)
