# Arenal e Monteverde, Costa Rica, conta 2, 23/12/2026. EUA nível 2 por crime (02/04/2026); Reino Unido não desaconselha nenhuma área (página de 19/05/2026, válida em 15/12/2026). Parque Arenal: US$ 15 + 13% = 16,95, só na bilheteria e com cartão; tarifa de 2027 não encontrada. Brasil no Grupo 1 (até 180 dias, Tico Times 24/11/2025); alguns guias ainda dizem 90, que era a regra de 2023. Mortos de 1968: 87 (La Nación); cerca de cem (Teletica, El Observador).
D = dict(
 data='2026-12-23', slug='arenal-monteverde', cc='CR', geo=(10.463, -84.703), key='Arenal_Volcano_02-fdfa7b97',
 continente='238e0940e5cb58e657aef7cd81ef2c80',
 photo_author='Bernard Gagnon', photo_lic='CC0', photo_page='https://commons.wikimedia.org/wiki/File:Arenal_Volcano_02.jpg',
 photo_file='Arenal Volcano 02.jpg', icon='vulcao', explorers=[],
 sameAs=['https://en.wikipedia.org/wiki/Arenal_Volcano', 'https://en.wikipedia.org/wiki/Monteverde_Cloud_Forest_Reserve'],
 alt_names=['Arenal', 'Monteverde', 'Arenal Volcano', 'Volcán Arenal', 'Vulcão Arenal', 'Volcan Arenal', 'Arenal Volcano National Park', 'Parque Nacional Volcán Arenal', 'La Fortuna', 'Catarata Río Fortuna', 'La Fortuna Waterfall', 'Mistico Arenal Hanging Bridges', 'Lake Arenal', 'Lago Arenal', 'Tabacón', 'El Choyín', 'Monteverde Cloud Forest', 'Reserva Biológica Bosque Nuboso Monteverde', 'Santa Elena', 'Curi-Cancha', 'Costa Rica'],
 mm={'k': 'D', 'c': [-84.703, 10.463, 'Arenal'], 'bb': [-85.80, -83.80, 9.75, 10.95],
     'pts': [[-84.7956, 10.3025, 'Monteverde', 'poi'], [-85.4333, 10.6333, 'Liberia', 'poi'], [-84.0800, 9.9325, 'San José', 'poi']]},
 months=['hi', 'hi', 'hi', 'hi', 'mid', 'mid', 'mid', 'mid', 'lo', 'lo', 'mid', 'mid'],
 legend={'pt': ('Menos chuva e mais chance de ver o vulcão, jan. a abr.', 'Chuva, muitas vezes à tarde, mai. a ago., nov. e dez.', 'Os meses mais molhados, set. e out.'),
         'en': ('Less rain and a better chance of seeing the volcano, Jan to Apr', 'Rain, often in the afternoon, May to Aug, Nov and Dec', 'The wettest months, Sep and Oct'),
         'es': ('Menos lluvia y más opciones de ver el volcán, ene. a abr.', 'Lluvia, muchas veces por la tarde, may. a ago., nov. y dic.', 'Los meses más lluviosos, sept. y oct.'),
         'fr': ('Moins de pluie et plus de chances de voir le volcan, janv. à avr.', 'Pluie, souvent l’après-midi, mai à août, nov. et déc.', 'Les mois les plus arrosés, sept. et oct.')},
)
def _s(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
SRC = [
 ('https://travel.state.gov/en/international-travel/travel-advisories/costa-rica.html', _s(
  'Departamento de Estado dos EUA: aviso da Costa Rica, nível 2 (02/04/2026), consultado em 23/12/2026',
  'U.S. Department of State: Costa Rica advisory, level 2 (02/04/2026), checked on 23/12/2026',
  'Departamento de Estado de EE. UU.: aviso de Costa Rica, nivel 2 (02/04/2026), consultado el 23/12/2026',
  'Département d’État des États-Unis : avis pour le Costa Rica, niveau 2 (02/04/2026), consulté le 23/12/2026')),
 ('https://www.gov.uk/foreign-travel-advice/costa-rica/warnings-and-insurance', _s(
  'Governo do Reino Unido: avisos para a Costa Rica (19/05/2026), consultado em 23/12/2026', 'UK Government: warnings for Costa Rica (19/05/2026), checked on 23/12/2026',
  'Gobierno del Reino Unido: avisos para Costa Rica (19/05/2026), consultado el 23/12/2026', 'Gouvernement du Royaume-Uni : avertissements pour le Costa Rica (19/05/2026), consulté le 23/12/2026')),
 ('https://gov.uk/foreign-travel-advice/costa-rica/safety-and-security', _s(
  'Governo do Reino Unido: crime, estradas, mar e vulcões', 'UK Government: crime, roads, sea and volcanoes', 'Gobierno del Reino Unido: delincuencia, carreteras, mar y volcanes', 'Gouvernement du Royaume-Uni : criminalité, routes, mer et volcans')),
 ('https://www.gov.uk/foreign-travel-advice/costa-rica/entry-requirements', _s(
  'Governo do Reino Unido: regras de entrada na Costa Rica', 'UK Government: entry requirements for Costa Rica', 'Gobierno del Reino Unido: requisitos de entrada en Costa Rica', 'Gouvernement du Royaume-Uni : conditions d’entrée au Costa Rica')),
 ('https://gov.uk/foreign-travel-advice/costa-rica/health', _s(
  'Governo do Reino Unido: saúde e telefone 911', 'UK Government: health and the 911 number', 'Gobierno del Reino Unido: salud y teléfono 911', 'Gouvernement du Royaume-Uni : santé et numéro 911')),
 ('https://ticotimes.net/2025/11/24/costa-rica-updates-visa-requirements-for-foreign-visitors', _s(
  'The Tico Times: novas regras de visto, com o Brasil no Grupo 1 (24/11/2025)', 'The Tico Times: new visa rules, with Brazil in Group 1 (24/11/2025)', 'The Tico Times: nuevas reglas de visado, con Brasil en el Grupo 1 (24/11/2025)', 'The Tico Times : nouvelles règles de visa, avec le Brésil dans le Groupe 1 (24/11/2025)')),
 ('https://www.riotimesonline.com/brazil-costa-rica-guatemala-passport-entry-rules-update/', _s(
  'The Rio Times: Grupo 1, passagem de saída e 100 dólares por mês (27/08/2026)', 'The Rio Times: Group 1, onward ticket and 100 dollars a month (27/08/2026)', 'The Rio Times: Grupo 1, billete de salida y 100 dólares al mes (27/08/2026)', 'The Rio Times : Groupe 1, billet de sortie et 100 dollars par mois (27/08/2026)')),
 ('https://uned.ac.cr/planificacion/dic/images/internacionalizacion/DIRECTRICES_GENERALES_DE_VISAS_DE_INGRESO_Y_PERMANENCIA_PARA_NO_RESIDENTES_DG-55-03-2023.pdf', _s(
  'Migração da Costa Rica: diretriz de 2023, com as seis nacionalidades no primeiro grupo', 'Costa Rica immigration: 2023 directive, with all six nationalities in the first group', 'Migración de Costa Rica: directriz de 2023, con las seis nacionalidades en el primer grupo', 'Immigration du Costa Rica : directive de 2023, avec les six nationalités dans le premier groupe')),
 ('https://www.nacion.com/el-pais/para-cuales-paises-costa-rica-exige-la-vacuna-de/IYEUFMA5JBB7RCZUEYGNGEB7HE/story/', _s(
  'La Nación: vacina da febre amarela para quem vem do Brasil (11/02/2025)', 'La Nación: yellow fever vaccine for arrivals from Brazil (11/02/2025)', 'La Nación: vacuna de la fiebre amarilla para quien llega de Brasil (11/02/2025)', 'La Nación : vaccin contre la fièvre jaune pour qui arrive du Brésil (11/02/2025)')),
 ('https://www4.mundodosvistos.com.br/p/costa-rica-precisa-de-visto-documentos-para-turismo/', _s(
  'Mundo dos Vistos: documentos para brasileiros (19/11/2026)', 'Mundo dos Vistos: documents for Brazilians (19/11/2026)', 'Mundo dos Vistos: documentos para brasileños (19/11/2026)', 'Mundo dos Vistos : documents pour les Brésiliens (19/11/2026)')),
 ('https://www.sinac.go.cr/es/ac/acahn/pnva/paginas/default.aspx', _s(
  'SINAC, página oficial: Parque Nacional Volcán Arenal, tarifas', 'SINAC, official page: Arenal Volcano National Park, fees', 'SINAC, página oficial: Parque Nacional Volcán Arenal, tarifas', 'SINAC, page officielle : parc national du volcan Arenal, tarifs')),
 ('https://www.viajeroscallejeros.com/visitar-el-parque-nacional-volcan-arenal/', _s(
  'Viajeros Callejeros: Parque Nacional Volcán Arenal, preço, horário e trilhas (31/10/2026)', 'Viajeros Callejeros: Arenal Volcano National Park, price, hours and trails (31/10/2026)', 'Viajeros Callejeros: Parque Nacional Volcán Arenal, precio, horario y senderos (31/10/2026)', 'Viajeros Callejeros : parc national Volcán Arenal, prix, horaires et sentiers (31/10/2026)')),
 ('https://www.costaricavibes.com/costa-rica-national-park-tickets/', _s(
  'Costa Rica Vibes: ingressos dos parques nacionais (01/12/2026)', 'Costa Rica Vibes: national park tickets (01/12/2026)', 'Costa Rica Vibes: entradas de los parques nacionales (01/12/2026)', 'Costa Rica Vibes : billets des parcs nationaux (01/12/2026)')),
 ('https://crhoy.com/nacionales/4-personas-estrenan-multas-por-ingreso-ilegal-al-volcan-arenal', _s(
  'CRHoy: quatro pessoas detidas no topo do Arenal (05/05/2026)', 'CRHoy: four people detained on top of Arenal (05/05/2026)', 'CRHoy: cuatro personas detenidas en la cima del Arenal (05/05/2026)', 'CRHoy : quatre personnes interpellées au sommet de l’Arenal (05/05/2026)')),
 ('https://observador.cr/alertan-por-turismo-ilegal-en-el-volcan-arenal-con-riesgos-para-visitantes-y-la-biodiversidad/', _s(
  'El Observador: por que é proibido subir ao cone e ao Cerro Chato (15/07/2025)', 'El Observador: why the cone and Cerro Chato are off limits (15/07/2025)', 'El Observador: por qué está prohibido subir al cono y al Cerro Chato (15/07/2025)', 'El Observador : pourquoi le cône et le Cerro Chato sont interdits (15/07/2025)')),
 ('https://www.twoweeksincostarica.com/mistico-hanging-bridges/', _s(
  'Two Weeks in Costa Rica: pontes de Mistico (20/08/2026)', 'Two Weeks in Costa Rica: Mistico bridges (20/08/2026)', 'Two Weeks in Costa Rica: puentes de Mistico (20/08/2026)', 'Two Weeks in Costa Rica : ponts de Mistico (20/08/2026)')),
 ('https://www.twoweeksincostarica.com/la-fortuna-waterfall/', _s(
  'Two Weeks in Costa Rica: cachoeira de La Fortuna (09/09/2026)', 'Two Weeks in Costa Rica: La Fortuna waterfall (09/09/2026)', 'Two Weeks in Costa Rica: catarata de La Fortuna (09/09/2026)', 'Two Weeks in Costa Rica : cascade de La Fortuna (09/09/2026)')),
 ('https://delfino.cr/2026/02/cada-entrada-cuenta-catarata-rio-la-fortuna-financia-desarrollo-social-educativo-y-ambiental-de-toda-la-comunidad', _s(
  'Delfino: preço da cachoeira e para onde vai o dinheiro (02/2026)', 'Delfino: waterfall price and where the money goes (02/2026)', 'Delfino: precio de la catarata y adónde va el dinero (02/2026)', 'Delfino : prix de la cascade et destination de l’argent (02/2026)')),
 ('https://www.costaricavibes.com/la-fortuna-hot-springs/', _s(
  'Costa Rica Vibes: preços das águas termais (16/12/2026)', 'Costa Rica Vibes: hot spring prices (16/12/2026)', 'Costa Rica Vibes: precios de las aguas termales (16/12/2026)', 'Costa Rica Vibes : prix des sources chaudes (16/12/2026)')),
 ('https://ticotravel.com/?p=6448', _s(
  'Tico Travel: El Choyín, o rio termal grátis (22/10/2026)', 'Tico Travel: El Choyín, the free thermal river (22/10/2026)', 'Tico Travel: El Choyín, el río termal gratis (22/10/2026)', 'Tico Travel : El Choyín, la rivière thermale gratuite (22/10/2026)')),
 ('https://www.twoweeksincostarica.com/product/la-fortuna-monteverde-shared-shuttle/', _s(
  'Two Weeks in Costa Rica: van, barco e van até Monteverde, preço', 'Two Weeks in Costa Rica: van, boat and van to Monteverde, price', 'Two Weeks in Costa Rica: furgoneta, barco y furgoneta a Monteverde, precio', 'Two Weeks in Costa Rica : van, bateau et van vers Monteverde, prix')),
 ('https://www.arenal.net/tours/taxi-boat-taxi-arenal-monteverde', _s(
  'Arenal.net: horários do taxi-boat-taxi', 'Arenal.net: taxi-boat-taxi times', 'Arenal.net: horarios del taxi-boat-taxi', 'Arenal.net : horaires du taxi-boat-taxi')),
 ('https://www.roughguides.com/costa-rica/getting-around/la-fortuna-to-monteverde/', _s(
  'Rough Guides: de La Fortuna a Monteverde', 'Rough Guides: La Fortuna to Monteverde', 'Rough Guides: de La Fortuna a Monteverde', 'Rough Guides : de La Fortuna à Monteverde')),
 ('https://ticotimes.net/2026/03/25/monteverde-reserve-caps-daily-visitors-with-online-timed-entry-system', _s(
  'The Tico Times: entrada com hora marcada na Reserva Monteverde (25/03/2026)', 'The Tico Times: timed entry at the Monteverde reserve (25/03/2026)', 'The Tico Times: entrada con hora en la Reserva Monteverde (25/03/2026)', 'The Tico Times : entrée à heure fixe à la réserve de Monteverde (25/03/2026)')),
 ('https://www.costaricavibes.com/monteverde-cloud-forest-preserve/', _s(
  'Costa Rica Vibes: Reserva Monteverde, preço e horário (27/10/2026)', 'Costa Rica Vibes: Monteverde reserve, price and hours (27/10/2026)', 'Costa Rica Vibes: Reserva Monteverde, precio y horario (27/10/2026)', 'Costa Rica Vibes : réserve de Monteverde, prix et horaires (27/10/2026)')),
 ('https://www.viajeroscallejeros.com/visitar-reserva-biologica-del-bosque-nuboso-de-monteverde/amp/', _s(
  'Viajeros Callejeros: Reserva Monteverde, trilhas e quetzal (20/11/2026)', 'Viajeros Callejeros: Monteverde reserve, trails and quetzal (20/11/2026)', 'Viajeros Callejeros: Reserva Monteverde, senderos y quetzal (20/11/2026)', 'Viajeros Callejeros : réserve de Monteverde, sentiers et quetzal (20/11/2026)')),
 ('https://www.costaricavibes.com/santa-elena-reserve/', _s(
  'Costa Rica Vibes: Reserva Santa Elena (01/12/2026)', 'Costa Rica Vibes: Santa Elena reserve (01/12/2026)', 'Costa Rica Vibes: Reserva Santa Elena (01/12/2026)', 'Costa Rica Vibes : réserve de Santa Elena (01/12/2026)')),
 ('https://www.twoweeksincostarica.com/curi-cancha-reserve-monteverde/', _s(
  'Two Weeks in Costa Rica: Curi-Cancha (10/09/2026)', 'Two Weeks in Costa Rica: Curi-Cancha (10/09/2026)', 'Two Weeks in Costa Rica: Curi-Cancha (10/09/2026)', 'Two Weeks in Costa Rica : Curi-Cancha (10/09/2026)')),
 ('https://www.twoweeksincostarica.com/resplendent-quetzal-birds/', _s(
  'Two Weeks in Costa Rica: meses do quetzal', 'Two Weeks in Costa Rica: quetzal months', 'Two Weeks in Costa Rica: meses del quetzal', 'Two Weeks in Costa Rica : les mois du quetzal')),
 ('https://ticotravel.com/ziplining-in-costa-rica-canopy-tours-guide/', _s(
  'Tico Travel: tirolesa, preço e segurança', 'Tico Travel: ziplining, price and safety', 'Tico Travel: tirolesa, precio y seguridad', 'Tico Travel : tyrolienne, prix et sécurité')),
 ('https://www.teletica.com/sucesos/tras-mortal-accidente-en-canopy-canatur-pide-no-escatimar-recursos-en-seguridad_347287', _s(
  'Teletica: acidente com guia de tirolesa em Nosara (16/11/2023)', 'Teletica: zipline guide’s accident in Nosara (16/11/2023)', 'Teletica: accidente de un guía de tirolesa en Nosara (16/11/2023)', 'Teletica : accident d’un guide de tyrolienne à Nosara (16/11/2023)')),
 ('https://www.costaricavibes.com/weather-la-fortuna/', _s(
  'Costa Rica Vibes: clima de La Fortuna', 'Costa Rica Vibes: La Fortuna weather', 'Costa Rica Vibes: clima de La Fortuna', 'Costa Rica Vibes : climat de La Fortuna')),
 ('https://www.costaricavibes.com/weather-monteverde/', _s(
  'Costa Rica Vibes: clima de Monteverde', 'Costa Rica Vibes: Monteverde weather', 'Costa Rica Vibes: clima de Monteverde', 'Costa Rica Vibes : climat de Monteverde')),
 ('https://www.costaricavibes.com/san-jose-to-la-fortuna/', _s(
  'Costa Rica Vibes: de San José a La Fortuna (01/12/2026)', 'Costa Rica Vibes: San José to La Fortuna (01/12/2026)', 'Costa Rica Vibes: de San José a La Fortuna (01/12/2026)', 'Costa Rica Vibes : de San José à La Fortuna (01/12/2026)')),
 ('https://www.costaricavibes.com/liberia-to-la-fortuna/', _s(
  'Costa Rica Vibes: de Liberia a La Fortuna (01/12/2026)', 'Costa Rica Vibes: Liberia to La Fortuna (01/12/2026)', 'Costa Rica Vibes: de Liberia a La Fortuna (01/12/2026)', 'Costa Rica Vibes : de Liberia à La Fortuna (01/12/2026)')),
 ('https://mytanfeet.com/costa-rica-travel-tips/monteverde-road-conditions/comment-page-6/', _s(
  'Mytanfeet: estradas para Monteverde (05/04/2025)', 'Mytanfeet: roads to Monteverde (05/04/2025)', 'Mytanfeet: carreteras a Monteverde (05/04/2025)', 'Mytanfeet : routes vers Monteverde (05/04/2025)')),
 ('https://www.nacion.com/el-pais/construccion-de-nuevo-puente-en-importante-ruta/7MHRYKEZ4NHJNPJUUK6LWOGRGI/story/', _s(
  'La Nación: ponte provisória na Rota 606 (17/02/2026)', 'La Nación: temporary bridge on Route 606 (17/02/2026)', 'La Nación: puente provisional en la Ruta 606 (17/02/2026)', 'La Nación : pont provisoire sur la Route 606 (17/02/2026)')),
 ('https://ticotimes.net/2026/11/02/costa-rica-cambronero-highway-reopens', _s(
  'The Tico Times: Rota 1 reaberta em Cambronero (02/11/2026)', 'The Tico Times: Route 1 reopens at Cambronero (02/11/2026)', 'The Tico Times: reabre la Ruta 1 en Cambronero (02/11/2026)', 'The Tico Times : réouverture de la Route 1 à Cambronero (02/11/2026)')),
 ('https://ticotimes.net/2026/12/06/monteverde-holiday-police-patrols-car-break-ins', _s(
  'The Tico Times: furtos em carros em Monteverde (06/12/2026)', 'The Tico Times: car break-ins in Monteverde (06/12/2026)', 'The Tico Times: robos en coches en Monteverde (06/12/2026)', 'The Tico Times : vols dans les voitures à Monteverde (06/12/2026)')),
 ('https://ministeriodesalud.go.cr/index.php/biblioteca/material-educativo/material-publicado/boletines/boletines-vigilancia-vs-enfermedades-de-transmision-vectorial/boletines-epidemiologicos-2026/10455-boletin-epidemiologico-n-22-7/file', _s(
  'Ministério da Saúde da Costa Rica: boletim 22, dengue (19/06/2026)', 'Costa Rica Ministry of Health: bulletin 22, dengue (19/06/2026)', 'Ministerio de Salud de Costa Rica: boletín 22, dengue (19/06/2026)', 'Ministère de la Santé du Costa Rica : bulletin 22, dengue (19/06/2026)')),
 ('https://volcano.si.edu/volcano.cfm?vn=345033', _s(
  'Smithsonian: vulcão Arenal, altitude e erupções', 'Smithsonian: Arenal volcano, height and eruptions', 'Smithsonian: volcán Arenal, altitud y erupciones', 'Smithsonian : volcan Arenal, altitude et éruptions')),
 ('https://www.nacion.com/el-pais/servicios/diez-imagenes-para-recordar-de-la-tragedia-del/NNH4N6IVANGVPF5Y52UZNDOVMQ/story/', _s(
  'La Nación: a tragédia de 1968', 'La Nación: the 1968 tragedy', 'La Nación: la tragedia de 1968', 'La Nación : la tragédie de 1968')),
 ('https://www.teletica.com/amp/nacional/a-58-anos-de-potente-y-mortal-erupcion-sigue-dormido-el-arenal_414407', _s(
  'Teletica: o Arenal 58 anos depois (29/07/2026)', 'Teletica: Arenal 58 years on (29/07/2026)', 'Teletica: el Arenal 58 años después (29/07/2026)', 'Teletica : l’Arenal 58 ans après (29/07/2026)')),
 ('https://www.friendsjournal.org/fairhope-monteverde/', _s(
  'Friends Journal: os quakers de Fairhope em Monteverde', 'Friends Journal: the Fairhope Quakers in Monteverde', 'Friends Journal: los cuáqueros de Fairhope en Monteverde', 'Friends Journal : les quakers de Fairhope à Monteverde')),
 ('https://delfino.cr/2026/07/reserva-monteverde-ingresa-a-prestigiosa-lista-de-conservacion-internacional', _s(
  'Delfino: Reserva Monteverde na Lista Verde da IUCN (07/2026)', 'Delfino: Monteverde reserve on the IUCN Green List (07/2026)', 'Delfino: la Reserva Monteverde en la Lista Verde de la UICN (07/2026)', 'Delfino : la réserve de Monteverde sur la Liste verte de l’UICN (07/2026)')),
 ('https://www.ifaw.org/animals/golden-toads', _s(
  'IFAW: o sapo-dourado', 'IFAW: the golden toad', 'IFAW: el sapo dorado', 'IFAW : le crapaud doré')),
 ('https://en.wikipedia.org/wiki/Monteverde_Cloud_Forest_Reserve', _s(
  'Wikipédia: Reserva Monteverde, espécies e posição', 'Wikipedia: Monteverde reserve, species and position', 'Wikipedia: Reserva Monteverde, especies y posición', 'Wikipédia : réserve de Monteverde, espèces et position')),
 ('https://en.wikipedia.org/wiki/Lake_Arenal', _s(
  'Wikipédia: lago Arenal', 'Wikipedia: Lake Arenal', 'Wikipedia: lago Arenal', 'Wikipédia : lac Arenal')),
]
def _src(lg): return [(u, t[lg]) for u, t in SRC]

D['pt'] = dict(
 name='Arenal e Monteverde — vulcão, águas termais e floresta nublada na Costa Rica',
 headline='Arenal e Monteverde: preços, reservas e como ir de um ao outro',
 kick='Vulcão e floresta nublada · Costa Rica',
 resumo='O vulcão está quieto desde 2010, e subir é proibido. O parque custa 16,95 dólares e se paga na hora, com cartão. Na Reserva Monteverde, compre horário antes. De janeiro a abril chove menos. Quem vai do Brasil precisa da vacina da febre amarela.',
 seo_t='Arenal e Monteverde: preços, reservas e como ir | WAS',
 seo_d='Guia de Arenal e Monteverde: parque do vulcão, cachoeira, águas termais, barco no lago, floresta nublada, quetzal, melhor época, visto e segurança.',
 cats='Vulcão, Floresta nublada, Trilhas',
 lead='São seis da manhã em La Fortuna e o vulcão está inteiro, sem nuvem. Uma hora depois, só dá para ver a base. Você atravessa o lago de barco, sobe a serra numa van e, na mesma tarde, está de casaco, andando dentro de uma nuvem.',
 alt='Vulcão em forma de cone, com sulcos cinza na encosta e uma nuvem branca encostada no topo, atrás de mata verde e fechada, sob céu azul',
 cap='O vulcão Arenal, com nuvem no topo.',
 intro=['Dá para ver lava? Não. O Arenal parou em 2010, depois de 42 anos de erupções, e hoje solta só um pouco de vapor. Subir ao cone ou ao Cerro Chato, ao lado, é proibido: a encosta é solta e não há socorro. Em maio de 2026, quatro pessoas foram pegas no topo. A multa é de cerca de 1,4 milhão de colones.',
        'Precisa reservar? No parque do Arenal, não: o ingresso só é vendido na bilheteria. Na Reserva Monteverde, compre pela internet, com horário, sobretudo de dezembro a abril. Na Curi-Cancha entram só 50 pessoas por vez, então garanta antes na alta estação. Dá para fazer tudo por conta própria, mas um guia ajuda muito a achar bichos. Conte duas ou três noites em La Fortuna e duas em Monteverde.'],
 facts=[('Onde', 'Norte da Costa Rica, a 3 ou 4 horas de San José'), ('Parque do Arenal', '16,95 dólares, só com cartão (out. 2026)'), ('Reserva Monteverde', '25 dólares (out. 2026)'),
        ('Menos chuva', 'janeiro a abril'), ('Entre os dois', 'cerca de 3h30, com barco no lago'), ('Emergência', '911')],
 stats=[('1.670 m', 'no topo do Arenal'), ('2010', 'última erupção'), ('85 km²', 'no lago Arenal'), ('4.125 ha', 'na Reserva Monteverde')],
 todo_p='La Fortuna é quente e fica ao pé do vulcão. Monteverde é alta, fresca e cheia de neblina. As duas se completam bem na mesma viagem.',
 todo=[('Vulcão', 'Parque Nacional Volcán Arenal', 'Abre das 8h às 16h, com última entrada às 14h30. São dois setores com o mesmo ingresso. A trilha Coladas, de 1,7 km, chega à lava de 1993. A El Ceibo, de 2,3 km, passa por uma ceiba enorme.'),
       ('Cachoeira', 'Catarata Río Fortuna', 'A água cai cerca de 70 metros. São 530 degraus para descer e, depois, para subir. Custa 20 dólares e abre das 7h às 17h, com última entrada às 16h. Só nade quando os guarda-vidas deixarem.'),
       ('Pontes', 'Mistico Arenal Hanging Bridges', 'Um circuito de 3,2 km pela mata, com seis pontes suspensas e dez fixas. Custa 32 dólares de manhã e 28 à tarde, mais 13% de imposto. Abre às 6h. De dezembro a abril e em julho, compre antes.'),
       ('Águas termais', 'De graça ou em hotel', 'El Choyín é um rio morno e grátis, ao lado do Tabacón. Pagos, em dezembro de 2026: Los Laureles, 5.000 colones; Baldi e EcoTermales, 47 dólares; Tabacón, cerca de 80.'),
       ('Floresta nublada', 'Três reservas em Monteverde', 'Monteverde tem uns 13 km de trilhas e uma ponte suspensa. Santa Elena, de uma escola técnica, custa 18 dólares e é mais vazia: chegue antes das 14h. Curi-Cancha custa 25, abre das 7h às 15h e é boa para aves.')],
 map_p='O mapa mostra o vulcão Arenal, a Reserva Monteverde, ao sul dele, e as duas cidades com aeroporto internacional: Liberia e San José. Posições aproximadas.',
 map_alt='Mapa do norte da Costa Rica com o vulcão Arenal, Monteverde, Liberia e San José',
 when=['De janeiro a março La Fortuna recebe de 33 a 51 mm de chuva por mês, e o vulcão aparece mais, sobretudo cedo. É também a época mais cheia. Em Monteverde venta forte de dezembro a março. Leve casaco: de dia faz de 20 a 24 °C, e à noite cai para 14 a 17 °C.',
       'De maio a novembro é a estação verde. Muitas manhãs são limpas e a chuva vem à tarde. Setembro e outubro são os piores: outubro passa de 350 mm nos dois lugares. O quetzal faz ninho em Monteverde, e março e abril são os melhores meses para ver a ave. De setembro a novembro ela costuma ir embora.'],
 get_p='Há dois aeroportos: San José, no centro do país, e Liberia, no noroeste. A distância até La Fortuna é parecida.',
 get=[('Até La Fortuna', 'De San José ou de Liberia são cerca de 120 km e de 3 a 4 horas de carro. O ônibus direto sai da Terminal 7-10, em San José, perto das 8h40, leva de 4 a 6 horas e custa uns 10 dólares. A van compartilhada custa de 50 a 70 dólares.'),
      ('Taxi-boat-taxi', 'Van até o lago, barco e outra van até Monteverde, em 3 horas a 3h30. Uma agência cobra 65 dólares mais 13% de imposto (dez. 2026) e sai às 7h30. Outra sai às 8h30 e às 14h30. Pela estrada, dando a volta no lago, são de 3 a 4 horas.'),
      ('Estradas para Monteverde', 'A Rota 606, desde a Interamericana, é asfaltada: do aeroporto de San José são 133 km e cerca de 3h30. A 145, por Las Juntas ou Tilarán, tem cascalho e buracos. Um SUV alto basta na seca. Na chuva, prefira 4x4. Dirija de dia e veja o trânsito antes: em 2026 a 606 tinha uma ponte provisória, e a Rota 1, em Cambronero, reabriu em novembro com uma faixa só.')],
 cost=['O parque do Arenal cobra 15 dólares mais 13% de imposto, ou seja, 16,95. Não encontramos tarifa nova para 2027: confira no site do SINAC, que cuida dos parques. A Reserva Monteverde custa 25 dólares para adultos e 12 para crianças e estudantes, e abre das 7h às 16h. Chegue 15 minutos antes: um ônibus grátis leva até a trilha. A tirolesa custa de 50 a 100 dólares. Preços de 2026, por pessoa.',
       'Brasileiros, americanos, britânicos, franceses, espanhóis e portugueses entram sem visto para turismo, por até 180 dias. O agente decide quantos dias você ganha, e alguns guias ainda citam 90. O passaporte deve valer pelo menos um dia depois da saída. Leve passagem de volta ou de continuação e prova de 100 dólares por mês. Quem vem do Brasil precisa do certificado internacional da febre amarela, com a vacina tomada pelo menos 10 dias antes. A regra vale pelo país de onde você chega, não só pela nacionalidade. Confirme com a imigração antes de comprar a passagem.'],
 safe=['Os Estados Unidos põem a Costa Rica no nível 2, cautela maior, por causa de crime (2 de abril de 2026). O furto é comum no país todo, e há assaltos à mão armada. O Reino Unido não desaconselha nenhuma área. A página dele, de 19 de maio de 2026 e ainda válida em 15 de dezembro, fala de roubos e de tiroteios entre gangues nas cidades.',
       'O problema mais provável aqui é o furto em carro. Em maio, câmeras em Santa Elena filmaram arrombamentos, e a polícia reforçou as rondas no fim de 2026. Não deixe nada à vista, puxe a maçaneta para ver se trancou, porque há bloqueadores de sinal, e pare em lugar vigiado. Isso vale também em El Choyín.',
       'Rio de montanha sobe rápido. Se chover forte ou a água subir, saia, tanto no rio termal como na cachoeira. No mar, o país tem de 50 a 60 afogamentos por ano, um terço deles de turistas. Na estrada, não dirija à noite nem atravesse água sem saber a fundura.',
       'Na tirolesa, exija duas ligações ao cabo, guia em cada ponta e checagem do equipamento. Em 2023 um guia morreu numa queda em Nosara, no litoral. Veja o limite de peso, em geral perto de 110 kg, e se o seu seguro cobre. Há dengue: até o começo de junho de 2026 foram 38 casos na região norte e 1.192 no país. Use repelente. Emergência: 911.'],
 nature=['Floresta nublada é mata de montanha que vive dentro das nuvens. A água pinga das folhas mesmo sem chover, e tudo fica coberto de musgo, bromélia e orquídea. A Reserva Monteverde fica a uns 1.500 metros e tem mais de 2.500 espécies de plantas, 400 de aves e 100 de mamíferos. Em 2026 foi a primeira área do país na Lista Verde da IUCN.',
         'O sapo-dourado só existia aqui, em cerca de 4 km² de serra. O último foi visto em 15 de maio de 1989, e em 2004 a espécie foi declarada extinta. As causas prováveis são anos secos seguidos, com menos neblina, e um fungo. Fique na trilha, não toque nos bichos e não use gravação para chamar aves.'],
 hist=['O Arenal estava parado havia uns 500 anos. Em 29 de julho de 1968 ele explodiu para o lado e atingiu Tabacón e Pueblo Nuevo. Morreram 87 pessoas, segundo o jornal La Nación; outras fontes falam em cerca de cem. Várias eram voluntárias, que tinham ido ajudar. Umas 4.000 pessoas deixaram suas casas.',
       'Monteverde nasceu de um não à guerra. Quatro jovens quakers do Alabama foram presos por se recusar ao alistamento militar. Depois, famílias do grupo escolheram a Costa Rica, um país sem exército, e no começo de 1951 já eram 44 pessoas. Elas guardaram parte da mata, e daí veio a reserva, criada em 1972. O lago Arenal triplicou com a barragem de 1979, que cobriu dois povoados.'],
 tl=[('1951', 'Quakers do Alabama se instalam em Monteverde.'), ('1968', 'O Arenal explode em 29 de julho e mata dezenas de pessoas.'),
     ('1972', 'É criada a Reserva Monteverde.'), ('2010', 'O Arenal para, depois de 42 anos de erupções.')],
 src=_src('pt'),
)
D['en'] = dict(
 name='Arenal and Monteverde — volcano, hot springs and cloud forest in Costa Rica',
 headline='Arenal and Monteverde: prices, bookings and how to get between them',
 kick='Volcano and cloud forest · Costa Rica',
 resumo='The volcano has been quiet since 2010, and climbing it is banned. The park costs 16.95 dollars, paid at the gate by card. For the Monteverde reserve, buy a time slot ahead. January to April is drier. If you arrive from Brazil you need the yellow fever vaccine.',
 seo_t='Arenal and Monteverde: prices, booking, transport | WAS',
 seo_d='Guide to Arenal and Monteverde: volcano park, waterfall, hot springs, lake crossing, cloud forest, quetzal, best season, visas and safety.',
 cats='Volcano, Cloud forest, Hiking',
 lead='It is six in the morning in La Fortuna and the whole volcano is there, without a cloud. An hour later you can only see its base. You cross the lake by boat, ride up the mountains in a van and, that same afternoon, you are wearing a jacket and walking inside a cloud.',
 alt='Cone-shaped volcano with grey gullies on its slope and a white cloud resting on the summit, behind dense green forest, under a blue sky',
 cap='Arenal volcano, with a cloud on its summit.',
 intro=['Can you see lava? No. Arenal stopped in 2010, after 42 years of eruptions, and today it gives off only a little vapour. Climbing the cone, or Cerro Chato next to it, is banned: the slope is loose and there is no rescue service. In May 2026 four people were caught at the top. The fine is about 1.4 million colones.',
        'Do you need to book? Not for the Arenal park: tickets are only sold at the gate. For the Monteverde reserve, buy online, with a time slot, above all from December to April. Curi-Cancha lets in only 50 people at a time, so book ahead in high season. You can do it all on your own, but a guide helps a lot in finding animals. Allow two or three nights in La Fortuna and two in Monteverde.'],
 facts=[('Where', 'Northern Costa Rica, 3 or 4 hours from San José'), ('Arenal park', '16.95 dollars, card only (Oct 2026)'), ('Monteverde reserve', '25 dollars (Oct 2026)'),
        ('Less rain', 'January to April'), ('Between the two', 'about 3h30, with a boat on the lake'), ('Emergency', '911')],
 stats=[('1,670 m', 'at the top of Arenal'), ('2010', 'last eruption'), ('85 km²', 'of water in Lake Arenal'), ('4,125 ha', 'in the Monteverde reserve')],
 todo_p='La Fortuna is hot and sits at the foot of the volcano. Monteverde is high, cool and full of mist. They go well together in one trip.',
 todo=[('Volcano', 'Arenal Volcano National Park', 'It opens from 8:00 to 16:00, with last entry at 14:30. There are two sectors on the same ticket. The Coladas trail, 1.7 km, reaches the 1993 lava. El Ceibo, 2.3 km, passes a huge ceiba tree.'),
       ('Waterfall', 'La Fortuna Waterfall', 'The water drops about 70 metres. There are 530 steps down and then back up. It costs 20 dollars and opens from 7:00 to 17:00, with last entry at 16:00. Swim only when the lifeguards allow it.'),
       ('Bridges', 'Mistico Arenal Hanging Bridges', 'A 3.2 km loop through the forest, with six hanging bridges and ten fixed ones. It costs 32 dollars in the morning and 28 in the afternoon, plus 13% tax. It opens at 6:00. From December to April and in July, buy ahead.'),
       ('Hot springs', 'Free or at a resort', 'El Choyín is a warm, free river next to Tabacón. Paid ones, in December 2026: Los Laureles, 5,000 colones; Baldi and EcoTermales, 47 dollars; Tabacón, about 80.'),
       ('Cloud forest', 'Three reserves in Monteverde', 'Monteverde has some 13 km of trails and a hanging bridge. Santa Elena, run by a technical school, costs 18 dollars and is quieter: arrive before 14:00. Curi-Cancha costs 25, opens from 7:00 to 15:00 and is good for birds.')],
 map_p='The map shows Arenal volcano, the Monteverde reserve, to its south, and the two cities with an international airport: Liberia and San José. Positions are approximate.',
 map_alt='Map of northern Costa Rica with Arenal volcano, Monteverde, Liberia and San José',
 when=['From January to March La Fortuna gets 33 to 51 mm of rain a month, and the volcano shows itself more, above all early in the day. It is also the busiest time. In Monteverde the wind is strong from December to March. Bring a jacket: days are 20 to 24 °C, and nights drop to 14 to 17 °C.',
       'May to November is the green season. Many mornings are clear and the rain comes in the afternoon. September and October are the worst: October passes 350 mm in both places. The quetzal nests in Monteverde, and March and April are the best months to see the bird. From September to November it usually leaves.'],
 get_p='There are two airports: San José, in the centre of the country, and Liberia, in the north-west. The distance to La Fortuna is similar.',
 get=[('To La Fortuna', 'From San José or Liberia it is about 120 km and 3 to 4 hours by car. The direct bus leaves Terminal 7-10, in San José, at around 8:40, takes 4 to 6 hours and costs some 10 dollars. A shared van costs 50 to 70 dollars.'),
      ('Taxi-boat-taxi', 'A van to the lake, a boat and another van to Monteverde, in 3 hours to 3h30. One agency charges 65 dollars plus 13% tax (Dec 2026) and leaves at 7:30. Another leaves at 8:30 and 14:30. By road, going around the lake, it takes 3 to 4 hours.'),
      ('Roads to Monteverde', 'Route 606, from the Inter-American Highway, is paved: from San José airport it is 133 km and about 3h30. The 145, through Las Juntas or Tilarán, has gravel and potholes. A high SUV is enough in the dry season. In the rains, choose a 4x4. Drive by day and check the traffic first: in 2026 the 606 had a temporary bridge, and Route 1, at Cambronero, reopened in November with a single lane.')],
 cost=['The Arenal park charges 15 dollars plus 13% tax, which makes 16.95. We found no new price for 2027: check the website of SINAC, which runs the parks. The Monteverde reserve costs 25 dollars for adults and 12 for children and students, and opens from 7:00 to 16:00. Arrive 15 minutes early: a free shuttle takes you to the trail. Ziplining costs 50 to 100 dollars. Prices from 2026, per person.',
       'British, American, French, Spanish, Portuguese and Brazilian visitors enter without a visa for tourism, for up to 180 days. The officer decides how many days you get, and some guides still say 90. Your passport must be valid for at least one day after you leave. Bring a return or onward ticket and proof of 100 dollars a month. If you arrive from Brazil you need the international yellow fever certificate, with the vaccine taken at least 10 days before. The rule goes by the country you arrive from, not only by nationality. Confirm with immigration before you buy a ticket.'],
 safe=['The United States puts Costa Rica at level 2, increased caution, because of crime (2 April 2026). Theft is common all over the country, and there are armed robberies. The United Kingdom does not advise against any area. Its page, from 19 May 2026 and still current on 15 December, mentions muggings and gang shootings in the cities.',
       'The most likely problem here is theft from cars. In May, cameras in Santa Elena filmed break-ins, and the police stepped up patrols at the end of 2026. Leave nothing in sight, pull the handle to check it is locked, because thieves use signal blockers, and park where someone is watching. The same goes for El Choyín.',
       'Mountain rivers rise fast. If it rains hard or the water rises, get out, both at the thermal river and at the waterfall. At sea, the country has 50 to 60 drownings a year, a third of them tourists. On the road, do not drive at night or cross water without knowing its depth.',
       'On a zipline, insist on two connections to the cable, a guide at each end and an equipment check. In 2023 a guide died in a fall in Nosara, on the coast. Check the weight limit, usually around 110 kg, and whether your insurance covers you. There is dengue: by early June 2026 there had been 38 cases in the northern region and 1,192 in the country. Use repellent. Emergency: 911.'],
 nature=['A cloud forest is mountain forest that lives inside the clouds. Water drips from the leaves even when it is not raining, and everything is covered in moss, bromeliads and orchids. The Monteverde reserve is at some 1,500 metres and has more than 2,500 plant species, 400 of birds and 100 of mammals. In 2026 it became the country’s first area on the IUCN Green List.',
         'The golden toad lived only here, in about 4 km² of mountain. The last one was seen on 15 May 1989, and in 2004 the species was declared extinct. The likely causes are dry years in a row, with less mist, and a fungus. Stay on the trail, do not touch the animals and do not play recordings to call birds.'],
 hist=['Arenal had been still for some 500 years. On 29 July 1968 it blew out sideways and hit Tabacón and Pueblo Nuevo. It killed 87 people, according to the newspaper La Nación; other sources speak of about a hundred. Several were volunteers who had gone to help. Some 4,000 people left their homes.',
       'Monteverde was born from a no to war. Four young Quakers from Alabama were jailed for refusing military registration. Later, families from the group chose Costa Rica, a country without an army, and by early 1951 they were 44 people. They set aside part of the forest, and from that came the reserve, created in 1972. Lake Arenal tripled in size with the 1979 dam, which covered two villages.'],
 tl=[('1951', 'Quakers from Alabama settle in Monteverde.'), ('1968', 'Arenal explodes on 29 July and kills dozens of people.'),
     ('1972', 'The Monteverde reserve is created.'), ('2010', 'Arenal stops, after 42 years of eruptions.')],
 src=_src('en'),
)
D['es'] = dict(
 name='Arenal y Monteverde — volcán, aguas termales y bosque nuboso en Costa Rica',
 headline='Arenal y Monteverde: precios, reservas y cómo ir de uno a otro',
 kick='Volcán y bosque nuboso · Costa Rica',
 resumo='El volcán está tranquilo desde 2010 y subir está prohibido. El parque cuesta 16,95 dólares y se paga en taquilla, con tarjeta. En la Reserva Monteverde, compra hora antes. De enero a abril llueve menos. Si llegas de Brasil necesitas la vacuna de la fiebre amarilla.',
 seo_t='Arenal y Monteverde: precios, reservas y cómo ir | WAS',
 seo_d='Guía de Arenal y Monteverde: parque del volcán, catarata, aguas termales, barco por el lago, bosque nuboso, quetzal, mejor época, visado y seguridad.',
 cats='Volcán, Bosque nuboso, Senderismo',
 lead='Son las seis de la mañana en La Fortuna y el volcán se ve entero, sin una nube. Una hora después solo se ve la base. Cruzas el lago en barco, subes la sierra en una furgoneta y, esa misma tarde, llevas chaqueta y caminas dentro de una nube.',
 alt='Volcán con forma de cono, con surcos grises en la ladera y una nube blanca pegada a la cima, detrás de un bosque verde y cerrado, bajo un cielo azul',
 cap='El volcán Arenal, con una nube en la cima.',
 intro=['¿Se ve lava? No. El Arenal paró en 2010, después de 42 años de erupciones, y hoy solo suelta un poco de vapor. Subir al cono o al Cerro Chato, al lado, está prohibido: la ladera es suelta y no hay socorro. En mayo de 2026 pillaron a cuatro personas en la cima. La multa es de unos 1,4 millones de colones.',
        '¿Hay que reservar? En el parque del Arenal, no: la entrada solo se vende en taquilla. En la Reserva Monteverde, compra por internet, con hora, sobre todo de diciembre a abril. En Curi-Cancha entran solo 50 personas a la vez, así que asegúrala antes en temporada alta. Puedes hacerlo todo por tu cuenta, pero un guía ayuda mucho a encontrar animales. Calcula dos o tres noches en La Fortuna y dos en Monteverde.'],
 facts=[('Dónde', 'Norte de Costa Rica, a 3 o 4 horas de San José'), ('Parque del Arenal', '16,95 dólares, solo con tarjeta (oct. 2026)'), ('Reserva Monteverde', '25 dólares (oct. 2026)'),
        ('Menos lluvia', 'enero a abril'), ('Entre los dos', 'unas 3 h 30, con barco en el lago'), ('Emergencia', '911')],
 stats=[('1670 m', 'en la cima del Arenal'), ('2010', 'última erupción'), ('85 km²', 'en el lago Arenal'), ('4125 ha', 'en la Reserva Monteverde')],
 todo_p='La Fortuna es calurosa y está al pie del volcán. Monteverde es alta, fresca y está llena de niebla. Las dos encajan bien en el mismo viaje.',
 todo=[('Volcán', 'Parque Nacional Volcán Arenal', 'Abre de 8:00 a 16:00, con última entrada a las 14:30. Son dos sectores con la misma entrada. El sendero Coladas, de 1,7 km, llega a la lava de 1993. El Ceibo, de 2,3 km, pasa por una ceiba enorme.'),
       ('Catarata', 'Catarata Río Fortuna', 'El agua cae unos 70 metros. Hay 530 escalones para bajar y, después, para subir. Cuesta 20 dólares y abre de 7:00 a 17:00, con última entrada a las 16:00. Báñate solo cuando los socorristas lo permitan.'),
       ('Puentes', 'Mistico Arenal Hanging Bridges', 'Un circuito de 3,2 km por el bosque, con seis puentes colgantes y diez fijos. Cuesta 32 dólares por la mañana y 28 por la tarde, más 13% de impuesto. Abre a las 6:00. De diciembre a abril y en julio, compra antes.'),
       ('Aguas termales', 'Gratis o en un hotel', 'El Choyín es un río templado y gratuito, al lado de Tabacón. De pago, en diciembre de 2026: Los Laureles, 5000 colones; Baldi y EcoTermales, 47 dólares; Tabacón, unos 80.'),
       ('Bosque nuboso', 'Tres reservas en Monteverde', 'Monteverde tiene unos 13 km de senderos y un puente colgante. Santa Elena, de un colegio técnico, cuesta 18 dólares y está más vacía: llega antes de las 14:00. Curi-Cancha cuesta 25, abre de 7:00 a 15:00 y es buena para ver aves.')],
 map_p='El mapa muestra el volcán Arenal, la Reserva Monteverde, al sur, y las dos ciudades con aeropuerto internacional: Liberia y San José. Posiciones aproximadas.',
 map_alt='Mapa del norte de Costa Rica con el volcán Arenal, Monteverde, Liberia y San José',
 when=['De enero a marzo La Fortuna recibe de 33 a 51 mm de lluvia al mes, y el volcán se deja ver más, sobre todo temprano. También es la época más llena. En Monteverde sopla viento fuerte de diciembre a marzo. Lleva chaqueta: de día hay de 20 a 24 °C, y de noche baja a 14 a 17 °C.',
       'De mayo a noviembre es la estación verde. Muchas mañanas están despejadas y la lluvia llega por la tarde. Septiembre y octubre son los peores: octubre pasa de 350 mm en los dos lugares. El quetzal anida en Monteverde, y marzo y abril son los mejores meses para ver el ave. De septiembre a noviembre suele irse.'],
 get_p='Hay dos aeropuertos: San José, en el centro del país, y Liberia, en el noroeste. La distancia hasta La Fortuna es parecida.',
 get=[('Hasta La Fortuna', 'Desde San José o Liberia son unos 120 km y de 3 a 4 horas en coche. El autobús directo sale de la Terminal 7-10, en San José, hacia las 8:40, tarda de 4 a 6 horas y cuesta unos 10 dólares. La furgoneta compartida cuesta de 50 a 70 dólares.'),
      ('Taxi-boat-taxi', 'Furgoneta hasta el lago, barco y otra furgoneta hasta Monteverde, en 3 horas a 3 h 30. Una agencia cobra 65 dólares más 13% de impuesto (dic. 2026) y sale a las 7:30. Otra sale a las 8:30 y a las 14:30. Por carretera, rodeando el lago, son de 3 a 4 horas.'),
      ('Carreteras a Monteverde', 'La Ruta 606, desde la Interamericana, está asfaltada: desde el aeropuerto de San José son 133 km y unas 3 h 30. La 145, por Las Juntas o Tilarán, tiene grava y baches. Un SUV alto basta en la época seca. Con lluvia, mejor un 4x4. Conduce de día y mira antes el tráfico: en 2026 la 606 tenía un puente provisional, y la Ruta 1, en Cambronero, reabrió en noviembre con un solo carril.')],
 cost=['El parque del Arenal cobra 15 dólares más 13% de impuesto, es decir, 16,95. No encontramos tarifa nueva para 2027: mira la web del SINAC, que gestiona los parques. La Reserva Monteverde cuesta 25 dólares para adultos y 12 para niños y estudiantes, y abre de 7:00 a 16:00. Llega 15 minutos antes: un autobús gratuito te lleva al sendero. La tirolesa cuesta de 50 a 100 dólares. Precios de 2026, por persona.',
       'Españoles, portugueses, franceses, británicos, estadounidenses y brasileños entran sin visado para turismo, por hasta 180 días. El agente decide cuántos días te da, y algunas guías todavía hablan de 90. El pasaporte debe valer al menos un día después de la salida. Lleva billete de vuelta o de continuación y prueba de 100 dólares al mes. Si llegas de Brasil necesitas el certificado internacional de la fiebre amarilla, con la vacuna puesta al menos 10 días antes. La regla depende del país desde el que llegas, no solo de la nacionalidad. Confírmalo con inmigración antes de comprar el billete.'],
 safe=['Estados Unidos pone a Costa Rica en el nivel 2, mayor precaución, por la delincuencia (2 de abril de 2026). El hurto es común en todo el país, y hay atracos a mano armada. El Reino Unido no desaconseja ninguna zona. Su página, del 19 de mayo de 2026 y aún vigente el 15 de diciembre, habla de robos y de tiroteos entre bandas en las ciudades.',
       'El problema más probable aquí es el robo en coches. En mayo, unas cámaras en Santa Elena grabaron varios, y la policía reforzó las rondas a finales de 2026. No dejes nada a la vista, tira de la manija para ver si cerró, porque hay bloqueadores de señal, y aparca donde haya vigilancia. Vale también para El Choyín.',
       'Los ríos de montaña crecen rápido. Si llueve fuerte o el agua sube, sal, tanto en el río termal como en la catarata. En el mar, el país tiene de 50 a 60 ahogados al año, un tercio de ellos turistas. En la carretera, no conduzcas de noche ni cruces agua sin saber su profundidad.',
       'En la tirolesa, exige dos conexiones al cable, un guía en cada extremo y revisión del equipo. En 2023 un guía murió en una caída en Nosara, en la costa. Mira el límite de peso, en general cerca de 110 kg, y si tu seguro lo cubre. Hay dengue: hasta principios de junio de 2026 hubo 38 casos en la región norte y 1192 en el país. Usa repelente. Emergencia: 911.'],
 nature=['El bosque nuboso es bosque de montaña que vive dentro de las nubes. El agua gotea de las hojas aunque no llueva, y todo está cubierto de musgo, bromelias y orquídeas. La Reserva Monteverde está a unos 1500 metros y tiene más de 2500 especies de plantas, 400 de aves y 100 de mamíferos. En 2026 fue la primera área del país en la Lista Verde de la UICN.',
         'El sapo dorado solo vivía aquí, en unos 4 km² de sierra. El último se vio el 15 de mayo de 1989, y en 2004 la especie se declaró extinta. Las causas probables son varios años secos seguidos, con menos niebla, y un hongo. Quédate en el sendero, no toques a los animales y no uses grabaciones para llamar a las aves.'],
 hist=['El Arenal llevaba unos 500 años parado. El 29 de julio de 1968 explotó hacia un lado y alcanzó Tabacón y Pueblo Nuevo. Murieron 87 personas, según el diario La Nación; otras fuentes hablan de cerca de cien. Varias eran voluntarias que habían ido a ayudar. Unas 4000 personas dejaron sus casas.',
       'Monteverde nació de un no a la guerra. Cuatro jóvenes cuáqueros de Alabama fueron a la cárcel por negarse al registro militar. Después, familias del grupo eligieron Costa Rica, un país sin ejército, y a principios de 1951 ya eran 44 personas. Guardaron una parte del bosque, y de ahí salió la reserva, creada en 1972. El lago Arenal se triplicó con la presa de 1979, que cubrió dos pueblos.'],
 tl=[('1951', 'Cuáqueros de Alabama se instalan en Monteverde.'), ('1968', 'El Arenal explota el 29 de julio y mata a decenas de personas.'),
     ('1972', 'Se crea la Reserva Monteverde.'), ('2010', 'El Arenal se detiene, después de 42 años de erupciones.')],
 src=_src('es'),
)
D['fr'] = dict(
 name='Arenal et Monteverde — volcan, sources chaudes et forêt de nuages au Costa Rica',
 headline='Arenal et Monteverde : prix, réservations et comment aller de l’un à l’autre',
 kick='Volcan et forêt de nuages · Costa Rica',
 resumo='Le volcan est calme depuis 2010 et l’ascension est interdite. Le parc coûte 16,95 dollars, à payer sur place par carte. Pour la réserve de Monteverde, achetez un créneau avant. Il pleut moins de janvier à avril. Depuis le Brésil, le vaccin contre la fièvre jaune est exigé.',
 seo_t='Arenal et Monteverde : prix, réservations, trajets | WAS',
 seo_d='Guide d’Arenal et Monteverde : parc du volcan, cascade, sources chaudes, bateau sur le lac, forêt de nuages, quetzal, saison, visa et sécurité.',
 cats='Volcan, Forêt de nuages, Randonnée',
 lead='Il est six heures du matin à La Fortuna et le volcan se montre en entier, sans un nuage. Une heure plus tard, on n’en voit plus que la base. Vous traversez le lac en bateau, montez dans les collines en van et, le même après-midi, vous marchez en veste à l’intérieur d’un nuage.',
 alt='Volcan en forme de cône, avec des ravines grises sur le flanc et un nuage blanc posé sur le sommet, derrière une forêt verte et dense, sous un ciel bleu',
 cap='Le volcan Arenal, un nuage au sommet.',
 intro=['Peut-on voir de la lave ? Non. L’Arenal s’est arrêté en 2010, après 42 ans d’éruptions, et ne lâche plus qu’un peu de vapeur. Monter sur le cône ou sur le Cerro Chato, à côté, est interdit : la pente est instable et il n’y a pas de secours. En mai 2026, quatre personnes ont été prises au sommet. L’amende est d’environ 1,4 million de colones.',
        'Faut-il réserver ? Pour le parc de l’Arenal, non : le billet se vend seulement au guichet. Pour la réserve de Monteverde, achetez en ligne, avec un horaire, surtout de décembre à avril. À Curi-Cancha, 50 personnes seulement entrent à la fois : prenez votre billet avant en haute saison. Vous pouvez tout faire seul, mais un guide aide beaucoup à trouver les animaux. Comptez deux ou trois nuits à La Fortuna et deux à Monteverde.'],
 facts=[('Où', 'Nord du Costa Rica, à 3 ou 4 heures de San José'), ('Parc de l’Arenal', '16,95 dollars, par carte seulement (oct. 2026)'), ('Réserve de Monteverde', '25 dollars (oct. 2026)'),
        ('Moins de pluie', 'janvier à avril'), ('Entre les deux', 'environ 3 h 30, avec un bateau sur le lac'), ('Urgences', '911')],
 stats=[('1 670 m', 'au sommet de l’Arenal'), ('2010', 'dernière éruption'), ('85 km²', 'pour le lac Arenal'), ('4 125 ha', 'dans la réserve de Monteverde')],
 todo_p='La Fortuna est chaude, au pied du volcan. Monteverde est haute, fraîche et pleine de brume. Les deux vont bien ensemble dans un même voyage.',
 todo=[('Volcan', 'Parc national Volcán Arenal', 'Il ouvre de 8 h à 16 h, avec dernière entrée à 14 h 30. Il y a deux secteurs pour un même billet. Le sentier Coladas, de 1,7 km, atteint la lave de 1993. El Ceibo, de 2,3 km, passe devant un immense ceiba.'),
       ('Cascade', 'Catarata Río Fortuna', 'L’eau tombe d’environ 70 mètres. Il y a 530 marches à descendre, puis à remonter. Elle coûte 20 dollars et ouvre de 7 h à 17 h, avec dernière entrée à 16 h. Ne nagez que si les sauveteurs l’autorisent.'),
       ('Ponts', 'Mistico Arenal Hanging Bridges', 'Une boucle de 3,2 km en forêt, avec six ponts suspendus et dix ponts fixes. Elle coûte 32 dollars le matin et 28 l’après-midi, plus 13 % de taxe. Ouverture à 6 h. De décembre à avril et en juillet, achetez avant.'),
       ('Sources chaudes', 'Gratuites ou à l’hôtel', 'El Choyín est une rivière tiède et gratuite, à côté de Tabacón. Payantes, en décembre 2026 : Los Laureles, 5 000 colones ; Baldi et EcoTermales, 47 dollars ; Tabacón, environ 80.'),
       ('Forêt de nuages', 'Trois réserves à Monteverde', 'Monteverde a environ 13 km de sentiers et un pont suspendu. Santa Elena, gérée par un lycée technique, coûte 18 dollars et reste plus calme : arrivez avant 14 h. Curi-Cancha coûte 25, ouvre de 7 h à 15 h et convient bien aux oiseaux.')],
 map_p='La carte montre le volcan Arenal, la réserve de Monteverde, au sud, et les deux villes dotées d’un aéroport international : Liberia et San José. Positions approximatives.',
 map_alt='Carte du nord du Costa Rica avec le volcan Arenal, Monteverde, Liberia et San José',
 when=['De janvier à mars, La Fortuna reçoit de 33 à 51 mm de pluie par mois, et le volcan se montre davantage, surtout tôt le matin. C’est aussi la période la plus chargée. À Monteverde, le vent est fort de décembre à mars. Prenez une veste : il fait de 20 à 24 °C le jour et de 14 à 17 °C la nuit.',
       'De mai à novembre, c’est la saison verte. Beaucoup de matinées sont claires et la pluie arrive l’après-midi. Septembre et octobre sont les pires : octobre dépasse 350 mm aux deux endroits. Le quetzal niche à Monteverde, et mars et avril sont les meilleurs mois pour voir l’oiseau. De septembre à novembre, il s’en va le plus souvent.'],
 get_p='Il y a deux aéroports : San José, au centre du pays, et Liberia, au nord-ouest. La distance jusqu’à La Fortuna est à peu près la même.',
 get=[('Vers La Fortuna', 'De San José ou de Liberia, comptez environ 120 km et 3 à 4 heures en voiture. Le bus direct part du Terminal 7-10, à San José, vers 8 h 40, met 4 à 6 heures et coûte environ 10 dollars. Le van partagé coûte de 50 à 70 dollars.'),
      ('Taxi-boat-taxi', 'Un van jusqu’au lac, un bateau, puis un autre van jusqu’à Monteverde, en 3 heures à 3 h 30. Une agence demande 65 dollars plus 13 % de taxe (déc. 2026) et part à 7 h 30. Une autre part à 8 h 30 et à 14 h 30. Par la route, en contournant le lac, il faut 3 à 4 heures.'),
      ('Routes vers Monteverde', 'La Route 606, depuis l’Interaméricaine, est goudronnée : de l’aéroport de San José, il y a 133 km et environ 3 h 30. La 145, par Las Juntas ou Tilarán, a du gravier et des trous. Un SUV haut suffit en saison sèche. Sous la pluie, préférez un 4x4. Roulez de jour et vérifiez l’état des routes avant : en 2026, la 606 avait un pont provisoire, et la Route 1, à Cambronero, a rouvert en novembre sur une seule voie.')],
 cost=['Le parc de l’Arenal demande 15 dollars plus 13 % de taxe, soit 16,95. Nous n’avons pas trouvé de nouveau tarif pour 2027 : vérifiez sur le site du SINAC, qui gère les parcs. La réserve de Monteverde coûte 25 dollars pour les adultes et 12 pour les enfants et les étudiants, et ouvre de 7 h à 16 h. Arrivez 15 minutes avant : une navette gratuite mène au sentier. La tyrolienne coûte de 50 à 100 dollars. Prix de 2026, par personne.',
       'Français, Espagnols, Portugais, Britanniques, Américains et Brésiliens entrent sans visa pour le tourisme, jusqu’à 180 jours. L’agent décide du nombre de jours accordés, et certains guides parlent encore de 90. Le passeport doit être valable au moins un jour après la sortie. Prenez un billet de retour ou de continuation et la preuve de 100 dollars par mois. Si vous arrivez du Brésil, il faut le certificat international de fièvre jaune, avec le vaccin fait au moins 10 jours avant. La règle dépend du pays d’où vous arrivez, pas seulement de la nationalité. Vérifiez auprès de l’immigration avant d’acheter le billet.'],
 safe=['Les États-Unis placent le Costa Rica au niveau 2, prudence accrue, à cause de la criminalité (2 avril 2026). Le vol est courant dans tout le pays, et il y a des braquages. Le Royaume-Uni ne déconseille aucune zone. Sa page, du 19 mai 2026 et toujours valable le 15 décembre, parle d’agressions et de fusillades entre gangs dans les villes.',
       'Le problème le plus probable ici est le vol dans les voitures. En mai, des caméras en ont filmé à Santa Elena, et la police a renforcé ses rondes à la fin de 2026. Ne laissez rien en vue, tirez la poignée pour vérifier la fermeture, car il existe des brouilleurs, et garez-vous dans un lieu surveillé. Cela vaut aussi pour El Choyín.',
       'Les rivières de montagne montent vite. S’il pleut fort ou si l’eau monte, sortez, à la rivière thermale comme à la cascade. En mer, le pays compte de 50 à 60 noyades par an, dont un tiers de touristes. Sur la route, ne roulez pas de nuit et ne traversez pas l’eau sans en connaître la profondeur.',
       'Pour la tyrolienne, exigez deux attaches au câble, un guide à chaque bout et un contrôle du matériel. En 2023, un guide est mort d’une chute à Nosara, sur la côte. Regardez la limite de poids, en général près de 110 kg, et si votre assurance vous couvre. Il y a de la dengue : jusqu’au début de juin 2026, on comptait 38 cas dans la région nord et 1 192 dans le pays. Mettez du répulsif. Urgences : 911.'],
 nature=['La forêt de nuages est une forêt de montagne qui vit dans les nuages. L’eau goutte des feuilles même sans pluie, et tout est couvert de mousse, de broméliacées et d’orchidées. La réserve de Monteverde est à environ 1 500 mètres et compte plus de 2 500 espèces de plantes, 400 d’oiseaux et 100 de mammifères. En 2026, elle a été la première zone du pays sur la Liste verte de l’UICN.',
         'Le crapaud doré ne vivait qu’ici, sur environ 4 km² de montagne. Le dernier a été vu le 15 mai 1989, et l’espèce a été déclarée éteinte en 2004. Les causes probables sont des années sèches à la suite, avec moins de brume, et un champignon. Restez sur le sentier, ne touchez pas les animaux et n’utilisez pas d’enregistrements pour appeler les oiseaux.'],
 hist=['L’Arenal était immobile depuis quelque 500 ans. Le 29 juillet 1968, il explosa sur le côté et toucha Tabacón et Pueblo Nuevo. Il y eut 87 morts, selon le journal La Nación ; d’autres sources parlent d’une centaine. Plusieurs étaient des volontaires partis aider. Quelque 4 000 personnes quittèrent leur maison.',
       'Monteverde est née d’un non à la guerre. Quatre jeunes quakers de l’Alabama furent emprisonnés pour avoir refusé le recensement militaire. Ensuite, des familles du groupe choisirent le Costa Rica, un pays sans armée, et au début de 1951 elles étaient déjà 44 personnes. Elles protégèrent une partie de la forêt, et de là vint la réserve, créée en 1972. Le lac Arenal tripla avec le barrage de 1979, qui recouvrit deux villages.'],
 tl=[('1951', 'Des quakers de l’Alabama s’installent à Monteverde.'), ('1968', 'L’Arenal explose le 29 juillet et tue des dizaines de personnes.'),
     ('1972', 'La réserve de Monteverde est créée.'), ('2010', 'L’Arenal s’arrête, après 42 ans d’éruptions.')],
 src=_src('fr'),
)
