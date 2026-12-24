# Lago Titicaca (Peru e Bolívia), conta 2, 23/12/2026. O alerta deve valer para pe E bo. EUA: Peru nível 2 (04/09/2026) e Bolívia nível 2 (18/08/2026, crime e agitação social; Chapare nível 4). Reino Unido: Peru (26/11/2026) e Bolívia (02/12/2026, greve de transporte; estado de emergência). Horário de Kasani: as fontes divergem. Taxas da Isla del Sol: as fontes divergem. Amantaní: sem preço atual confiável.
D = dict(
 data='2026-12-23', slug='lake-titicaca', cc='PE', geo=(-15.8250, -69.3250), key='Vista_del_Lago_Titicaca_desde_la_Isla_del_Sol__marzo_2025-2a5cf751',
 continente='f4da0caf1f775c104b6fbc06bc609dd1',
 photo_author='Jawira', photo_lic='CC BY-SA 4.0', photo_page='https://commons.wikimedia.org/wiki/File:Vista_del_Lago_Titicaca_desde_la_Isla_del_Sol,_marzo_2025.jpg',
 photo_file='Vista del Lago Titicaca desde la Isla del Sol, marzo 2025.jpg', icon='expedicao', explorers=[],
 sameAs=['https://en.wikipedia.org/wiki/Lake_Titicaca'],
 alt_names=['Lago Titicaca', 'Lake Titicaca', 'Lac Titicaca', 'Titicaca', 'Titiqaqa', 'Puno', 'Copacabana', 'Copacabana Bolivia', 'Uros', 'Islas Flotantes de los Uros', 'Ilhas flutuantes dos Uros', 'Taquile', 'Amantaní', 'Isla del Sol', 'Ilha do Sol', 'Island of the Sun', 'Île du Soleil', 'Isla de la Luna', 'Island of the Moon', 'Sillustani', 'Tiwanaku', 'Tiahuanaco', 'Kasani', 'Yavari', 'Virgen de la Candelaria'],
 mm={'k': 'D', 'c': [-69.3250, -15.8250, 'Titicaca'], 'bb': [-70.50, -68.20, -16.90, -15.10],
     'pts': [[-70.0236, -15.8433, 'Puno', 'poi'], [-69.0833, -16.1667, 'Copacabana', 'poi'], [-68.6733, -16.5547, 'Tiwanaku', 'poi']]},
 months=['lo', 'mid', 'lo', 'mid', 'hi', 'hi', 'hi', 'hi', 'hi', 'hi', 'mid', 'lo'],
 legend={'pt': ('Seco, sol forte e noite fria, mai. a out.', 'Transição, abr. e nov., e a festa de Puno, em fev.', 'Mais chuva, dez., jan. e mar.'),
         'en': ('Dry, strong sun and cold nights, May to Oct', 'In between, Apr and Nov, and the Puno festival, in Feb', 'More rain, Dec, Jan and Mar'),
         'es': ('Seco, sol fuerte y noche fría, may. a oct.', 'Transición, abr. y nov., y la fiesta de Puno, en feb.', 'Más lluvia, dic., ene. y mar.'),
         'fr': ('Sec, soleil fort et nuits froides, mai à oct.', 'Transition, avr. et nov., et la fête de Puno, en fév.', 'Plus de pluie, déc., janv. et mars')},
 xl={'pt': [('Jacques Cousteau', '/explorers/jacques-cousteau'), ('Thor Heyerdahl', '/explorers/thor-heyerdahl')],
     'en': [('Jacques Cousteau', '/explorers/jacques-cousteau'), ('Thor Heyerdahl', '/explorers/thor-heyerdahl')],
     'es': [('Jacques Cousteau', '/explorers/jacques-cousteau'), ('Thor Heyerdahl', '/explorers/thor-heyerdahl')],
     'fr': [('Jacques Cousteau', '/explorers/jacques-cousteau'), ('Thor Heyerdahl', '/explorers/thor-heyerdahl')]},
)
def _s(pt, en, es, fr): return {'pt': pt, 'en': en, 'es': es, 'fr': fr}
SRC = [
 ('https://travel.state.gov/en/international-travel/travel-advisories/peru.html', _s(
  'Departamento de Estado dos EUA: aviso do Peru, nível 2 (04/09/2026), consultado em 23/12/2026',
  'U.S. Department of State: Peru advisory, level 2 (04/09/2026), checked on 23/12/2026',
  'Departamento de Estado de EE. UU.: aviso de Perú, nivel 2 (04/09/2026), consultado el 23/12/2026',
  'Département d’État des États-Unis : avis pour le Pérou, niveau 2 (04/09/2026), consulté le 23/12/2026')),
 ('https://travel.state.gov/en/international-travel/travel-advisories/bolivia.html', _s(
  'Departamento de Estado dos EUA: aviso da Bolívia, nível 2 (18/08/2026), consultado em 23/12/2026',
  'U.S. Department of State: Bolivia advisory, level 2 (18/08/2026), checked on 23/12/2026',
  'Departamento de Estado de EE. UU.: aviso de Bolivia, nivel 2 (18/08/2026), consultado el 23/12/2026',
  'Département d’État des États-Unis : avis pour la Bolivie, niveau 2 (18/08/2026), consulté le 23/12/2026')),
 ('https://www.gov.uk/foreign-travel-advice/peru', _s(
  'Governo do Reino Unido: conselhos para o Peru (26/11/2026), consultado em 23/12/2026',
  'UK Government: travel advice for Peru (26/11/2026), checked on 23/12/2026',
  'Gobierno del Reino Unido: consejos para Perú (26/11/2026), consultado el 23/12/2026',
  'Gouvernement du Royaume-Uni : conseils pour le Pérou (26/11/2026), consulté le 23/12/2026')),
 ('https://www.gov.uk/foreign-travel-advice/peru/regional-risks', _s(
  'Governo do Reino Unido: riscos por região no Peru, com o lago Titicaca', 'UK Government: regional risks in Peru, including Lake Titicaca',
  'Gobierno del Reino Unido: riesgos por región en Perú, con el lago Titicaca', 'Gouvernement du Royaume-Uni : risques par région au Pérou, dont le lac Titicaca')),
 ('https://www.gov.uk/foreign-travel-advice/bolivia/warnings-and-insurance', _s(
  'Governo do Reino Unido: avisos para a Bolívia (02/12/2026), consultado em 23/12/2026',
  'UK Government: warnings for Bolivia (02/12/2026), checked on 23/12/2026',
  'Gobierno del Reino Unido: avisos para Bolivia (02/12/2026), consultado el 23/12/2026',
  'Gouvernement du Royaume-Uni : avertissements pour la Bolivie (02/12/2026), consulté le 23/12/2026')),
 ('https://gov.uk/foreign-travel-advice/bolivia/safety-and-security', _s(
  'Governo do Reino Unido: segurança na Bolívia, barcos e estradas', 'UK Government: safety in Bolivia, boats and roads',
  'Gobierno del Reino Unido: seguridad en Bolivia, barcos y carreteras', 'Gouvernement du Royaume-Uni : sécurité en Bolivie, bateaux et routes')),
 ('https://correodelsur.com/seguridad/20261209/cinco-puntos-de-bloqueo-se-mantienen-activos-en-santa-cruz-pese-al-acuerdo-por-el-diesel.html', _s(
  'Correo del Sur: bloqueios só em Santa Cruz após o acordo (09/12/2026)', 'Correo del Sur: roadblocks only in Santa Cruz after the deal (09/12/2026)',
  'Correo del Sur: bloqueos solo en Santa Cruz tras el acuerdo (09/12/2026)', 'Correo del Sur : barrages seulement à Santa Cruz après l’accord (09/12/2026)')),
 ('https://cdn.www.gob.pe/uploads/document/file/3284513/2315744-exoneracion-de-visas-pas-ordinario-16-07-2026-v2.pdf', _s(
  'Relações Exteriores do Peru: tabela de isenção de visto (16/07/2026)', 'Peru’s foreign ministry: visa exemption table (16/07/2026)',
  'Cancillería del Perú: tabla de exoneración de visas (16/07/2026)', 'Ministère péruvien des Affaires étrangères : tableau des exemptions de visa (16/07/2026)')),
 ('https://migracion.gob.bo/marco_legal', _s(
  'Imigração da Bolívia: legislação e países isentos de visto', 'Bolivia’s immigration service: law and visa-free countries',
  'Migración de Bolivia: legislación y países sin visado', 'Immigration bolivienne : loi et pays exemptés de visa')),
 ('https://gov.uk/foreign-travel-advice/bolivia/entry-requirements', _s(
  'Governo do Reino Unido: entrada na Bolívia (15/12/2026)', 'UK Government: entry requirements for Bolivia (15/12/2026)',
  'Gobierno del Reino Unido: entrada en Bolivia (15/12/2026)', 'Gouvernement du Royaume-Uni : entrée en Bolivie (15/12/2026)')),
 ('https://www.diplomatie.gouv.fr/fr/information-par-pays/bolivie/conseils-aux-voyageurs-entree-sejour', _s(
  'Diplomacia francesa: entrada na Bolívia (23/11/2026)', 'French foreign ministry: entry to Bolivia (23/11/2026)',
  'Diplomacia francesa: entrada en Bolivia (23/11/2026)', 'France Diplomatie : entrée en Bolivie (23/11/2026)')),
 ('https://www.exteriores.gob.es/es/ServiciosAlCiudadano/Paginas/Detalle-recomendaciones-de-viaje.aspx?trc=bolivia', _s(
  'Ministério espanhol das Relações Exteriores: Bolívia (16/10/2026)', 'Spanish foreign ministry: Bolivia (16/10/2026)',
  'Ministerio español de Asuntos Exteriores: Bolivia (16/10/2026)', 'Ministère espagnol des Affaires étrangères : Bolivie (16/10/2026)')),
 ('https://www.mochileiros.com/blog/entrar-na-bolivia', _s(
  'Mochileiros: documentos para brasileiros na Bolívia (24/06/2026)', 'Mochileiros: documents for Brazilians in Bolivia (24/06/2026)',
  'Mochileiros: documentos para brasileños en Bolivia (24/06/2026)', 'Mochileiros : documents pour les Brésiliens en Bolivie (24/06/2026)')),
 ('https://elperuano.pe/noticia/287819-migraciones-refuerza-atencion-en-puestos-de-control-fronterizo-con-bolivia', _s(
  'El Peruano: horário do posto de Kasani (24/01/2026)', 'El Peruano: opening hours of the Kasani post (24/01/2026)',
  'El Peruano: horario del puesto de Kasani (24/01/2026)', 'El Peruano : horaires du poste de Kasani (24/01/2026)')),
 ('https://bushop.com/bolivia/guides/puno-to-copacabana-how-to-cross-from-peru-into-bolivia/', _s(
  'Bolivia Hop: de Puno a Copacabana (30/05/2026)', 'Bolivia Hop: from Puno to Copacabana (30/05/2026)', 'Bolivia Hop: de Puno a Copacabana (30/05/2026)', 'Bolivia Hop : de Puno à Copacabana (30/05/2026)')),
 ('https://en.wikipedia.org/wiki/Titicaca', _s(
  'Wikipédia: lago Titicaca', 'Wikipedia: Lake Titicaca', 'Wikipedia: lago Titicaca', 'Wikipédia : lac Titicaca')),
 ('https://andina.pe/agencia/noticia-warning-lake-titicacas-water-level-has-dropped-by-62-cm-and-this-trend-will-continue-1097520.aspx', _s(
  'Agência Andina: nível do lago (27/10/2026)', 'Andina news agency: lake level (27/10/2026)', 'Agencia Andina: nivel del lago (27/10/2026)', 'Agence Andina : niveau du lac (27/10/2026)')),
 ('https://panamericana.pe/buenosdiasperu/nacionales/477640-descenso-lago-titicaca-deja-embarcaciones-varadas-obliga-ampliar-puertos-puno', _s(
  'Panamericana: barcos parados e novos embarcadouros em Puno (19/11/2026)', 'Panamericana: stranded boats and new jetties in Puno (19/11/2026)',
  'Panamericana: barcos varados y nuevos embarcaderos en Puno (19/11/2026)', 'Panamericana : bateaux échoués et nouveaux pontons à Puno (19/11/2026)')),
 ('https://eo.belspo.be/news/drought-lake-titicaca-south-america', _s(
  'Belspo: a seca de 2023 vista por satélite', 'Belspo: the 2023 drought seen by satellite', 'Belspo: la sequía de 2023 vista por satélite', 'Belspo : la sécheresse de 2023 vue par satellite')),
 ('https://www.actualidadambiental.pe/mineria-ilegal-residuos-solidos-y-aguas-residuales-las-principales-amenazas-del-lago-titicaca/', _s(
  'Actualidad Ambiental: poluição do lago (03/11/2025)', 'Actualidad Ambiental: pollution of the lake (03/11/2025)', 'Actualidad Ambiental: contaminación del lago (03/11/2025)', 'Actualidad Ambiental : pollution du lac (03/11/2025)')),
 ('https://andina.pe/agencia/noticia-reserva-nacional-del-titicaca-cumple-40-anos-y-preserva-una-biodiversidad-singular-731858.aspx', _s(
  'Agência Andina: Reserva Nacional do Titicaca', 'Andina news agency: Titicaca National Reserve', 'Agencia Andina: Reserva Nacional del Titicaca', 'Agence Andina : réserve nationale du Titicaca')),
 ('https://talesfromthelens.com/floating-uros-islands-peru/', _s(
  'Tales from the Lens: Uros por conta própria (15/12/2025)', 'Tales from the Lens: Uros on your own (15/12/2025)', 'Tales from the Lens: los Uros por tu cuenta (15/12/2025)', 'Tales from the Lens : les Uros par soi-même (15/12/2025)')),
 ('https://www.explorandes.com/blog/amantani-island', _s(
  'Explorandes: Amantaní (01/09/2026)', 'Explorandes: Amantaní (01/09/2026)', 'Explorandes: Amantaní (01/09/2026)', 'Explorandes : Amantaní (01/09/2026)')),
 ('https://www.explorandes.com/blog/taquile-island', _s(
  'Explorandes: Taquile (01/09/2026)', 'Explorandes: Taquile (01/09/2026)', 'Explorandes: Taquile (01/09/2026)', 'Explorandes : Taquile (01/09/2026)')),
 ('https://guides.travel.sygic.com/production/en/Isla_Amantani', _s(
  'Sygic Travel: casas de família em Amantaní (sem data)', 'Sygic Travel: homestays on Amantaní (undated)', 'Sygic Travel: casas de familia en Amantaní (sin fecha)', 'Sygic Travel : chez l’habitant à Amantaní (sans date)')),
 ('https://www.tur.com/en/puno-136/tour-islas-uros-amantani-taquile-desde-puno-6084', _s(
  'Tur.com: o que inclui o passeio de dois dias', 'Tur.com: what the two-day trip includes', 'Tur.com: qué incluye la excursión de dos días', 'Tur.com : ce que comprend l’excursion de deux jours')),
 ('https://en.wikipedia.org/wiki/Puno', _s(
  'Wikipédia: Puno', 'Wikipedia: Puno', 'Wikipedia: Puno', 'Wikipédia : Puno')),
 ('https://en.wikipedia.org/wiki/Copacabana,_Bolivia', _s(
  'Wikipédia: Copacabana, Bolívia', 'Wikipedia: Copacabana, Bolivia', 'Wikipedia: Copacabana, Bolivia', 'Wikipédia : Copacabana, Bolivie')),
 ('https://ich.unesco.org/en/RL/taquile-and-its-textile-art-00166', _s(
  'UNESCO: Taquile e sua arte têxtil', 'UNESCO: Taquile and its textile art', 'UNESCO: Taquile y su arte textil', 'UNESCO : Taquile et son art textile')),
 ('https://www.bolivianlife.com/visiting-isla-del-sol-lake-titicaca/', _s(
  'Bolivian Life: Isla del Sol, barcos, trilha e acesso (01/08/2026)', 'Bolivian Life: Isla del Sol, boats, walk and access (01/08/2026)',
  'Bolivian Life: Isla del Sol, barcos, caminata y acceso (01/08/2026)', 'Bolivian Life : Isla del Sol, bateaux, marche et accès (01/08/2026)')),
 ('https://talesfromthelens.com/how-to-visit-isla-del-sol-north-and-south/', _s(
  'Tales from the Lens: norte e sul da Isla del Sol (09/11/2024)', 'Tales from the Lens: north and south of Isla del Sol (09/11/2024)',
  'Tales from the Lens: norte y sur de la Isla del Sol (09/11/2024)', 'Tales from the Lens : nord et sud de l’Isla del Sol (09/11/2024)')),
 ('https://www.machupicchu.org/lake-titicaca-bolivia-2026-copacabana-isla-del-sol-guide.htm', _s(
  'Machupicchu.org: Copacabana e ilhas, preços (28/02/2026)', 'Machupicchu.org: Copacabana and islands, prices (28/02/2026)',
  'Machupicchu.org: Copacabana e islas, precios (28/02/2026)', 'Machupicchu.org : Copacabana et îles, tarifs (28/02/2026)')),
 ('https://theculturetrip.com/south-america/bolivia/articles/its-prohibited-to-visit-this-popular-south-american-island-heres-why', _s(
  'Culture Trip: o conflito na Isla del Sol (2018)', 'Culture Trip: the conflict on Isla del Sol (2018)', 'Culture Trip: el conflicto en la Isla del Sol (2018)', 'Culture Trip : le conflit sur l’Isla del Sol (2018)')),
 ('https://trexperienceperu.com/blog/sillustani', _s(
  'TreXperience: Sillustani (12/09/2026)', 'TreXperience: Sillustani (12/09/2026)', 'TreXperience: Sillustani (12/09/2026)', 'TreXperience : Sillustani (12/09/2026)')),
 ('https://bushop.com/bolivia/guides/tiwanaku-ruins-from-la-paz-bolivia-s-pre-inca-wonder-2/', _s(
  'Bolivia Hop: Tiwanaku, preço e horário (04/10/2026)', 'Bolivia Hop: Tiwanaku, price and hours (04/10/2026)', 'Bolivia Hop: Tiwanaku, precio y horario (04/10/2026)', 'Bolivia Hop : Tiwanaku, tarif et horaires (04/10/2026)')),
 ('https://whc.unesco.org/en/list/0567', _s(
  'UNESCO: Tiwanaku', 'UNESCO: Tiwanaku', 'UNESCO: Tiwanaku', 'UNESCO : Tiwanaku')),
 ('https://pixidia.com/es/candelaria-puno-2027-fechas/', _s(
  'Pixidia: datas da Candelária de 2027', 'Pixidia: 2027 Candelaria dates', 'Pixidia: fechas de la Candelaria 2027', 'Pixidia : dates de la Candelaria 2027')),
 ('https://elbuho.pe/?p=443076', _s(
  'El Búho: festa de 30/01 a 09/02/2027, segundo a federação (15/11/2026)', 'El Búho: festival from 30/01 to 09/02/2027, says the federation (15/11/2026)',
  'El Búho: fiesta del 30/01 al 09/02/2027, según la federación (15/11/2026)', 'El Búho : fête du 30/01 au 09/02/2027, selon la fédération (15/11/2026)')),
 ('https://ich.unesco.org/en/RL/festivity-of-virgen-de-la-candelaria-of-puno-00956?RL=00956+', _s(
  'UNESCO: festa da Virgem da Candelária de Puno', 'UNESCO: Festivity of Virgen de la Candelaria of Puno', 'UNESCO: festividad de la Virgen de la Candelaria de Puno', 'UNESCO : fête de la Vierge de la Candelaria de Puno')),
 ('https://www.weather-atlas.com/en/peru/puno-climate', _s(
  'Weather Atlas: clima de Puno', 'Weather Atlas: climate of Puno', 'Weather Atlas: clima de Puno', 'Weather Atlas : climat de Puno')),
 ('https://www.rome2rio.com/s/Puno/Juliaca-Airport', _s(
  'Rome2Rio: de Puno ao aeroporto de Juliaca', 'Rome2Rio: Puno to Juliaca airport', 'Rome2Rio: de Puno al aeropuerto de Juliaca', 'Rome2Rio : de Puno à l’aéroport de Juliaca')),
 ('https://bushop.com/peru/guides/puno-to-cusco-travel-options-the-route-that-maximizes-scenery-and-minimizes-hassle/', _s(
  'Peru Hop: entre Puno e Cusco (27/05/2026)', 'Peru Hop: between Puno and Cusco (27/05/2026)', 'Peru Hop: entre Puno y Cusco (27/05/2026)', 'Peru Hop : entre Puno et Cusco (27/05/2026)')),
 ('https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/high-altitude-travel-and-altitude-illness.html', _s(
  'CDC, saúde pública dos EUA: mal de altitude', 'CDC, U.S. public health: altitude illness', 'CDC, salud pública de EE. UU.: mal de altura', 'CDC, santé publique des États-Unis : mal des montagnes')),
 ('https://www.wikiwand.com/en/articles/Isla_del_Sol', _s(
  'Wikiwand: história da Isla del Sol', 'Wikiwand: history of Isla del Sol', 'Wikiwand: historia de la Isla del Sol', 'Wikiwand : histoire de l’Isla del Sol')),
 ('https://pmc.ncbi.nlm.nih.gov/articles/PMC6486741', _s(
  'PNAS, 2019: oferendas submersas no recife Khoa', 'PNAS, 2019: underwater offerings at Khoa reef', 'PNAS, 2019: ofrendas sumergidas en el arrecife Khoa', 'PNAS, 2019 : offrandes immergées du récif de Khoa')),
 ('https://divingalmanac.com/highest-altitude-dive-submersible', _s(
  'Diving Almanac: mergulho da equipe de Cousteau em 1968', 'Diving Almanac: the Cousteau team’s 1968 dive', 'Diving Almanac: inmersión del equipo de Cousteau en 1968', 'Diving Almanac : plongée de l’équipe Cousteau en 1968')),
 ('https://kon-tiki.no/en/heyerdahls-expeditions/ra-1969-ra-ii-1970', _s(
  'Museu Kon-Tiki: Ra II, construído por quatro aimarás', 'Kon-Tiki Museum: Ra II, built by four Aymara men', 'Museo Kon-Tiki: Ra II, construido por cuatro aimaras', 'Musée du Kon-Tiki : Ra II, construit par quatre Aymaras')),
 ('https://www.csmonitor.com/The-Culture/2009/0225/last-of-a-breed-who-make-boats-out-of-reeds', _s(
  'Christian Science Monitor: os construtores do lago, Marrocos e Iraque (25/02/2009)', 'Christian Science Monitor: the lake’s boatbuilders, Morocco and Iraq (25/02/2009)',
  'Christian Science Monitor: los constructores del lago, Marruecos e Irak (25/02/2009)', 'Christian Science Monitor : les constructeurs du lac, Maroc et Irak (25/02/2009)')),
 ('https://en.wikipedia.org/wiki/Reed_boat', _s(
  'Wikipédia: barcos de junco, Ra II e Tigris', 'Wikipedia: reed boats, Ra II and Tigris', 'Wikipedia: barcos de junco, Ra II y Tigris', 'Wikipédia : bateaux de roseaux, Ra II et Tigris')),
 ('https://en.wikipedia.org/wiki/Yavari_(ship)', _s(
  'Wikipédia: navio Yavari', 'Wikipedia: Yavari ship', 'Wikipedia: barco Yavari', 'Wikipédia : navire Yavari')),
 ('https://www.yavari.org/', _s(
  'Yavari, site oficial: visita com hora marcada', 'Yavari official site: visits by appointment', 'Yavari, sitio oficial: visita con cita', 'Yavari, site officiel : visite sur rendez-vous')),
]
def _src(lg): return [(u, t[lg]) for u, t in SRC]

D['pt'] = dict(
 name='Lago Titicaca — ilhas, fronteira e altitude entre Peru e Bolívia',
 headline='Lago Titicaca: Puno ou Copacabana, que ilhas visitar e como cruzar a fronteira',
 kick='Lago dos Andes · Peru e Bolívia',
 resumo='Dá para ir por conta própria e sem reserva, fora a festa de fevereiro. Escolha Puno para Uros, Taquile e Amantaní, ou Copacabana para a Isla del Sol. O lago está a 3.812 metros: chegue já adaptado. A melhor época é de maio a outubro. Veja se há bloqueio na estrada boliviana.',
 seo_t='Lago Titicaca: Puno, Copacabana, ilhas e fronteira | WAS',
 seo_d='Lago Titicaca: Uros, Taquile, Amantaní, Isla del Sol, preços, fronteira de Kasani, visto da Bolívia, altitude, frio e a festa da Candelária 2027.',
 cats='Cultura, História, Arqueologia',
 lead='O barco sai cedo, e o ar arde no nariz. A água é escura e o sol já queima. Dos dois lados passam os juncos, mais altos que uma pessoa sentada. Depois eles acabam, e o lago se abre até uma linha de montanhas brancas.',
 alt='Lago Titicaca visto da Isla del Sol, com encosta verde na frente e montanhas ao fundo',
 cap='O lago Titicaca visto da Isla del Sol, na Bolívia.',
 intro=['O Titicaca fica no altiplano, a 3.812 metros, dividido entre Peru e Bolívia. Tem 8.372 km², cerca de 190 km de comprimento e até 281 metros de fundo. Em volta vivem quíchuas e aimarás, que pescam, cultivam a terra e tecem. Não é um cenário vazio: quase toda ilha é a casa de alguém.',
        'Puno ou Copacabana? Puno, no Peru, tem 135 mil moradores e é o porto para Uros, Taquile e Amantaní. Copacabana, na Bolívia, é bem menor, tem uma basílica do século 17 e o barco para a Isla del Sol. Com dois dias, escolha um lado e durma numa ilha. Com quatro, faça os dois.'],
 facts=[('Onde', 'altiplano, entre Peru e Bolívia'), ('Altitude', '3.812 m'), ('Temporada', 'maio a outubro'),
        ('Tempo', '2 dias de um lado; 4 nos dois'), ('Reserva', 'só para a Candelária, em fevereiro'), ('Fronteira', 'Kasani, a 8 km de Copacabana')],
 stats=[('3.812 m', 'de altitude'), ('8.372 km²', 'de água'), ('281 m', 'no ponto mais fundo'), ('10 a 14 °C', 'na água da superfície')],
 todo_p='Ilhas dos dois lados e dois sítios antigos em terra firme.',
 todo=[('Saindo de Puno', 'Uros', 'São ilhas feitas de junco totora, a uns 25 minutos de barco. Em 2025 o barco comunitário custava 10 soles, e a entrada, 5. A visita comum é montada para turista, e isso é o ganha-pão deles. Compre direto de quem fez, pergunte antes de fotografar e não entre em casa sem convite.'),
       ('Lado peruano, dia inteiro', 'Taquile', 'O barco leva de 2h30 a 3 horas. A praça fica perto dos 3.950 metros, e a subida é lenta. Homens e mulheres tricotam e tecem, uma arte que a UNESCO reconhece desde 2005. Fala-se quíchua. Não há carros.'),
       ('Para dormir em família', 'Amantaní', 'Fica de 3 a 4 horas de Puno. São dez comunidades, e o rodízio decide em que casa você dorme, com as refeições incluídas. Não achamos preço atual confiável: um guia sem data fala em 20 soles. Combine antes, pague direto à família e leve agasalho.'),
       ('Lado boliviano', 'Isla del Sol e Isla de la Luna', 'De Copacabana, o barco leva cerca de 1h30 até o sul e 2 horas até o norte. A trilha entre as duas pontas tem de 8 a 12 km e leva de 3 a 5 horas. Na Isla de la Luna fica o templo das Virgens, com entrada de 20 bolivianos.'),
       ('Em terra', 'Sillustani e Tiwanaku', 'Sillustani, a 34 km de Puno, tem torres funerárias dos collas; a maior mede 12 metros. A entrada custa 15 soles, e segunda fecha. Tiwanaku, a 72 km de La Paz, cobra cerca de 100 bolivianos e abre das 9h às 17h.')],
 map_p='O mapa mostra o lago Titicaca, Puno, Copacabana e Tiwanaku. Posições aproximadas.',
 map_alt='Mapa do lago Titicaca com Puno, no Peru, e Copacabana e Tiwanaku, na Bolívia',
 when=['De maio a outubro chove pouco e o céu fica limpo. Em Puno a máxima fica entre 12 e 14 °C, e em junho e julho a mínima média fica abaixo de zero. De dezembro a março chove mais, e o céu pode fechar à tarde. Leve gorro, luva e protetor solar em qualquer mês.',
       'A festa da Virgem da Candelária de 2027 vai de 30 de janeiro a 9 de fevereiro, segundo a federação que a organiza. As danças de origem são em 30 e 31 de janeiro, a procissão em 2 de fevereiro, o concurso de trajes no dia 7 e o desfile nos dias 8 e 9. Milhares dançam em Puno. Reserve hotel com meses de antecedência.'],
 get_p='Chega-se a Puno por Juliaca ou por Cusco. A Copacabana, por Puno ou por La Paz.',
 get=[('Até Puno', 'O aeroporto é o de Juliaca, a uns 47 km e cerca de 50 minutos. De Cusco são 388 km de estrada. O ônibus com paradas turísticas leva de 8 a 10 horas; o direto é mais rápido.'),
      ('De Puno a Copacabana', 'São cerca de 3 horas de ônibus, mais 30 a 90 minutos na fronteira de Kasani. Em janeiro de 2026 o governo peruano anunciava atendimento das 7h às 20h; uma empresa de ônibus fala em 7h30 às 18h. Cruze entre 10h e 15h. A Bolívia está uma hora à frente.'),
      ('Barco para a Isla del Sol', 'Sai de Copacabana às 8h30 e às 13h30. Em 2026 custava de 30 a 50 bolivianos; pergunte se o valor é só de ida. Confira se há colete para todos.')],
 cost=['O lago não tem ingresso único. Cada ilha cobra a sua taxa, em dinheiro, e as fontes não batem na Isla del Sol: de 10 a 50 bolivianos. Leve notas pequenas, em soles de um lado e em bolivianos do outro. O passeio de dois dias com noite em Amantaní, vendido em Puno, costuma juntar barco, taxas, cama e refeições. O Yavari, navio de 1862, recebe visitas com hora marcada, das 9h às 17h.',
       'Para o Peru, brasileiros, americanos, britânicos, franceses, espanhóis e portugueses não precisam de visto, por até 90 dias. Para a Bolívia também não. A novidade é para os americanos: a exigência caiu em dezembro de 2025. O oficial boliviano pode carimbar 30 dias; o Reino Unido diz que valem os 90. França e Espanha avisam que é preciso registrar o endereço na imigração em 48 horas. Leve passaporte com seis meses de validade. Brasileiros podem usar RG em bom estado. Carimbe a saída de um país e a entrada no outro, ou paga multa. Confirme com a imigração antes de comprar a passagem.'],
 safe=['Os Estados Unidos põem os dois países no nível 2, cautela maior. No Peru, por crime, terrorismo, agitação social e sequestro (4 de setembro de 2026). Na Bolívia, por crime e agitação social (18 de agosto de 2026). O Reino Unido só aceita viagem essencial a partes dos dois, mas nenhuma fica no lago: a faixa da Colômbia e o VRAEM, no Peru (26 de novembro de 2026), e o Chapare, na Bolívia (2 de dezembro de 2026).',
       'Na Bolívia, o estado de exceção acabou em 17 de dezembro de 2026, depois de seis meses. Os últimos bloqueios, em Santa Cruz, caíram no dia 12. O governo decide em janeiro se pede outro: veja as notícias na semana da viagem. Não tente furar bloqueio. Entre Copacabana e La Paz, tome ônibus direto e de dia: há casos de sequestro relâmpago. No lado peruano, não ande sozinho na margem, sobretudo à noite.',
       'O lago está a 3.812 metros, e as ilhas passam de 4.000. Venha depois de uns dias em altitude menor. Nas primeiras 48 horas, nada de álcool nem esforço. Confusão, andar torto ou falta de ar parado pedem descida e médico. Se piorar, desça. A água fria e o vento pedem colete no barco.',
       'Na Isla del Sol, as comunidades do norte e do centro brigaram em 2017, e o norte ficou anos fechado. Hoje guias de 2026 dizem que se atravessa a ilha, mas um deles avisa que o extremo norte ainda fecha às vezes. Pergunte na véspera. Emergência no Peru: polícia 105, ambulância 106, bombeiros 116. Na Bolívia: polícia 110, ambulância 118, bombeiros 119.'],
 nature=['A Reserva Nacional do Titicaca, no Peru, protege 36.180 hectares desde 1978, com muito junco totora. Só no lago e perto dele vivem o mergulhão-do-titicaca, que não voa, e a rã-gigante, que fica quase sempre no fundo. Não compre rã nem suco de rã.',
         'O lago encolhe e está doente. Em 10 de novembro de 2023 desceu a 3.808 metros. Em 26 de outubro de 2026 estava em 3.808,36, depois de perder 62 cm em seis meses, e havia barcos parados na lama em Puno. A baía da cidade recebe esgoto e é uma das áreas mais degradadas. Não nade ali, leve seu lixo de volta e use pouca água nas ilhas.'],
 hist=['Há gente na Isla del Sol desde pelo menos 2200 a.C. Tiwanaku, perto da margem sul, foi uma cidade poderosa, com auge entre 500 e 900, e se apagou no século 12. O povo dela afundava oferendas no recife Khoa: ouro, conchas, incensários em forma de puma e lhamas jovens. Mergulhadores japoneses acharam as primeiras em 1977, e um estudo de 2019 datou o conjunto entre os séculos 8 e 10. Os incas chegaram no século 15 e fizeram da ilha um centro de peregrinação. Conta a lenda que Manco Cápac, o primeiro inca, saiu dali. Quem ficou foram os aimarás e os quíchuas, que ainda vivem do lago.',
       'O Yavari foi feito em Londres, em 1862. O navio veio desmontado, mulas levaram as peças de Tacna até Puno, e ele só foi lançado em 1870. Em 1968 a equipe de Jacques Cousteau desceu a 120 metros em dois minissubmarinos e achou marcas de rãs no fundo. Quem mais ensinou aos de fora foram os construtores de barcos de junco. Em 1970, quatro aimarás do lago fizeram no Marrocos o Ra II, com que Thor Heyerdahl foi até Barbados em 57 dias. Artesãos da ilha Suriqui também ajudaram no Tigris, montado no Iraque em 1977.'],
 tl=[('500 a 900', 'Tiwanaku vive o seu auge perto do lago.'), ('Século 15', 'Os incas erguem templos na Isla del Sol.'),
     ('1870', 'O navio Yavari é lançado em Puno.'), ('1970', 'Quatro aimarás do lago constroem o Ra II.')],
 src=_src('pt'),
)
D['en'] = dict(
 name='Lake Titicaca — islands, border and altitude between Peru and Bolivia',
 headline='Lake Titicaca: Puno or Copacabana, which islands to visit and how to cross the border',
 kick='Andean lake · Peru and Bolivia',
 resumo='You can go on your own and without booking, except for the February festival. Choose Puno for Uros, Taquile and Amantaní, or Copacabana for Isla del Sol. The lake is at 3,812 metres: arrive acclimatised. May to October is best. Check for roadblocks on the Bolivian side.',
 seo_t='Lake Titicaca: Puno, Copacabana, islands, border | WAS',
 seo_d='Lake Titicaca: Uros, Taquile, Amantaní, Isla del Sol, prices, the Kasani border, Bolivia visas, altitude, cold and the 2027 Candelaria festival.',
 cats='Culture, History, Archaeology',
 lead='The boat leaves early, and the air stings your nose. The water is dark and the sun already burns. Reeds go by on both sides, taller than a seated person. Then they end, and the lake opens up to a line of white mountains.',
 alt='Lake Titicaca seen from Isla del Sol, with a green slope in front and mountains in the distance',
 cap='Lake Titicaca seen from Isla del Sol, in Bolivia.',
 intro=['Titicaca lies on the high plateau, at 3,812 metres, split between Peru and Bolivia. It covers 8,372 km², is about 190 km long and up to 281 metres deep. Quechua and Aymara people live around it; they fish, farm and weave. This is not an empty backdrop: almost every island is somebody’s home.',
        'Puno or Copacabana? Puno, in Peru, has 135,000 people and is the port for Uros, Taquile and Amantaní. Copacabana, in Bolivia, is much smaller, with a 17th-century basilica and the boat to Isla del Sol. With two days, choose one side and sleep on an island. With four, do both.'],
 facts=[('Where', 'high plateau, between Peru and Bolivia'), ('Altitude', '3,812 m'), ('Season', 'May to October'),
        ('Time', '2 days on one side; 4 for both'), ('Booking', 'only for Candelaria, in February'), ('Border', 'Kasani, 8 km from Copacabana')],
 stats=[('3,812 m', 'above sea level'), ('8,372 km²', 'of water'), ('281 m', 'at the deepest point'), ('10 to 14 °C', 'surface water')],
 todo_p='Islands on both sides and two ancient sites on dry land.',
 todo=[('From Puno', 'Uros', 'These islands are made of totora reed, some 25 minutes away by boat. In 2025 the community boat cost 10 soles and entry 5. The usual visit is staged for tourists, and it is how they earn a living. Buy straight from the maker, ask before taking photos and do not enter a home uninvited.'),
       ('Peruvian side, full day', 'Taquile', 'The boat takes from 2h30 to 3 hours. The square is close to 3,950 metres, and the climb is slow. Men and women knit and weave, an art recognised by UNESCO since 2005. People speak Quechua. There are no cars.'),
       ('To stay with a family', 'Amantaní', 'It is 3 to 4 hours from Puno. There are ten communities, and a rota decides which house you sleep in, meals included. We found no reliable current price: an undated guide says 20 soles. Agree beforehand, pay the family directly and bring warm clothes.'),
       ('Bolivian side', 'Isla del Sol and Isla de la Luna', 'From Copacabana the boat takes about 1h30 to the south and 2 hours to the north. The walk between the two ends is 8 to 12 km and takes 3 to 5 hours. Isla de la Luna has the temple of the Virgins, with a 20 boliviano entry.'),
       ('On land', 'Sillustani and Tiwanaku', 'Sillustani, 34 km from Puno, has burial towers of the Colla people; the tallest is 12 metres. Entry costs 15 soles, and it closes on Mondays. Tiwanaku, 72 km from La Paz, charges about 100 bolivianos and opens from 9:00 to 17:00.')],
 map_p='The map shows Lake Titicaca, Puno, Copacabana and Tiwanaku. Positions are approximate.',
 map_alt='Map of Lake Titicaca with Puno, in Peru, and Copacabana and Tiwanaku, in Bolivia',
 when=['From May to October there is little rain and the sky is clear. In Puno highs stay between 12 and 14 °C, and in June and July the average low is below zero. From December to March it rains more, and the sky can close in after noon. Bring a hat, gloves and sunscreen in any month.',
       'The 2027 festival of the Virgin of Candelaria runs from 30 January to 9 February, says the federation that organises it. The native dances are on 30 and 31 January, the procession on 2 February, the costume contest on the 7th and the parade on the 8th and 9th. Thousands dance in Puno. Book a hotel months ahead.'],
 get_p='You reach Puno through Juliaca or Cusco. Copacabana, through Puno or La Paz.',
 get=[('To Puno', 'The airport is at Juliaca, some 47 km and about 50 minutes away. From Cusco it is 388 km by road. The bus with sightseeing stops takes 8 to 10 hours; the direct one is faster.'),
      ('From Puno to Copacabana', 'It is about 3 hours by bus, plus 30 to 90 minutes at the Kasani border. In January 2026 the Peruvian government announced opening hours of 7:00 to 20:00; a bus company says 7:30 to 18:00. Cross between 10:00 and 15:00. Bolivia is one hour ahead.'),
      ('Boat to Isla del Sol', 'It leaves Copacabana at 8:30 and 13:30. In 2026 it cost 30 to 50 bolivianos; ask whether that is one way only. Check there are life jackets for everyone.')],
 cost=['There is no single ticket for the lake. Each island charges its own fee, in cash, and sources disagree on Isla del Sol: from 10 to 50 bolivianos. Carry small notes, in soles on one side and bolivianos on the other. The two-day trip with a night on Amantaní, sold in Puno, usually combines boat, fees, bed and meals. The Yavari, a ship of 1862, takes visitors by appointment, from 9:00 to 17:00.',
       'For Peru, British, American, French, Spanish, Portuguese and Brazilian visitors need no visa, for up to 90 days. For Bolivia they need none either. The news is for Americans: the requirement was dropped in December 2025. The Bolivian officer may stamp 30 days; the UK says the full 90 still apply. France and Spain warn that you must register your address with immigration within 48 hours. Carry a passport valid for six months. Brazilians may use an identity card in good condition. Get an exit stamp from one country and an entry stamp from the other, or you will pay a fine. Confirm with immigration before you buy a ticket.'],
 safe=['The United States puts both countries at level 2, increased caution. For Peru, because of crime, terrorism, unrest and kidnapping (4 September 2026). For Bolivia, because of crime and unrest (18 August 2026). The United Kingdom advises against all but essential travel to parts of both, but none is on the lake: the Colombian border strip and the VRAEM, in Peru (26 November 2026), and Chapare, in Bolivia (2 December 2026).',
       'In Bolivia, the state of emergency ended on 17 December 2026, after six months. The last roadblocks, in Santa Cruz, came down on the 12th. The government will decide in January whether to ask for another: check the news in the week you travel. Do not try to cross a blockade. Between Copacabana and La Paz take a direct bus, by day: express kidnappings have happened. On the Peruvian side, do not walk alone along the shore, above all at night.',
       'The lake is at 3,812 metres, and the islands rise above 4,000. Come after a few days at a lower altitude. In the first 48 hours, no alcohol and no hard effort. Confusion, unsteady walking or breathlessness at rest mean going down and seeing a doctor. If you get worse, go down. Cold water and wind call for a life jacket on the boat.',
       'On Isla del Sol, the northern and central communities clashed in 2017, and the north stayed closed for years. Guides from 2026 say you can now walk across the island, but one of them warns that the far north still closes at times. Ask the day before. Emergency in Peru: police 105, ambulance 106, fire brigade 116. In Bolivia: police 110, ambulance 118, fire brigade 119.'],
 nature=['The Titicaca National Reserve, in Peru, has protected 36,180 hectares since 1978, much of it totora reed. In and around the lake live the Titicaca grebe, which cannot fly, and the giant frog, which mostly stays in deep water. Do not buy frogs or frog juice.',
         'The lake is shrinking and sick. On 10 November 2023 it fell to 3,808 metres. On 26 October 2026 it stood at 3,808.36, after losing 62 cm in six months, and boats sat in the mud at Puno. The city’s bay receives sewage and is among the most degraded areas. Do not swim there, take your rubbish back and use little water on the islands.'],
 hist=['People have lived on Isla del Sol since at least 2200 BC. Tiwanaku, near the southern shore, was a powerful city, at its height from 500 to 900, and faded in the 12th century. Its people sank offerings at the Khoa reef: gold, shells, puma-shaped incense burners and young llamas. Japanese divers found the first ones in 1977, and a study of 2019 dated the set to between the 8th and 10th centuries. The Incas came in the 15th century and turned the island into a place of pilgrimage. Legend says that Manco Cápac, the first Inca, came out of there. Those who stayed are the Aymara and the Quechua, who still live from the lake.',
       'The Yavari was made in London, in 1862. The ship came in pieces, mules carried them from Tacna to Puno, and she was launched only in 1870. In 1968 the team of Jacques Cousteau went down 120 metres in two small submarines and found frog tracks on the bottom. Those who taught outsiders most were the reed-boat builders. In 1970 four Aymara men from the lake built Ra II in Morocco, and Thor Heyerdahl sailed her to Barbados in 57 days. Craftsmen from Suriqui island also helped with the Tigris, put together in Iraq in 1977.'],
 tl=[('500 to 900', 'Tiwanaku is at its height near the lake.'), ('15th century', 'The Incas build temples on Isla del Sol.'),
     ('1870', 'The ship Yavari is launched at Puno.'), ('1970', 'Four Aymara men from the lake build Ra II.')],
 src=_src('en'),
)
D['es'] = dict(
 name='Lago Titicaca — islas, frontera y altitud entre Perú y Bolivia',
 headline='Lago Titicaca: Puno o Copacabana, qué islas visitar y cómo cruzar la frontera',
 kick='Lago de los Andes · Perú y Bolivia',
 resumo='Puedes ir por tu cuenta y sin reserva, salvo en la fiesta de febrero. Elige Puno para los Uros, Taquile y Amantaní, o Copacabana para la Isla del Sol. El lago está a 3812 metros: llega ya adaptado. La mejor época es de mayo a octubre. Mira si hay bloqueos en la carretera boliviana.',
 seo_t='Lago Titicaca: Puno, Copacabana, islas y frontera | WAS',
 seo_d='Lago Titicaca: Uros, Taquile, Amantaní, Isla del Sol, precios, frontera de Kasani, visado de Bolivia, altitud, frío y la Candelaria 2027.',
 cats='Cultura, Historia, Arqueología',
 lead='El barco sale temprano, y el aire escuece en la nariz. El agua es oscura y el sol ya quema. A los dos lados pasan los juncos, más altos que una persona sentada. Luego se acaban, y el lago se abre hasta una línea de montañas blancas.',
 alt='Lago Titicaca visto desde la Isla del Sol, con una ladera verde delante y montañas al fondo',
 cap='El lago Titicaca visto desde la Isla del Sol, en Bolivia.',
 intro=['El Titicaca está en el altiplano, a 3812 metros, repartido entre Perú y Bolivia. Tiene 8372 km², unos 190 km de largo y hasta 281 metros de fondo. Alrededor viven quechuas y aimaras, que pescan, cultivan la tierra y tejen. No es un decorado vacío: casi toda isla es la casa de alguien.',
        '¿Puno o Copacabana? Puno, en Perú, tiene 135 000 habitantes y es el puerto para los Uros, Taquile y Amantaní. Copacabana, en Bolivia, es mucho más pequeña, con una basílica del siglo XVII y el barco a la Isla del Sol. Con dos días, elige un lado y duerme en una isla. Con cuatro, haz los dos.'],
 facts=[('Dónde', 'altiplano, entre Perú y Bolivia'), ('Altitud', '3812 m'), ('Temporada', 'mayo a octubre'),
        ('Tiempo', '2 días en un lado; 4 en los dos'), ('Reserva', 'solo para la Candelaria, en febrero'), ('Frontera', 'Kasani, a 8 km de Copacabana')],
 stats=[('3812 m', 'de altitud'), ('8372 km²', 'de agua'), ('281 m', 'en el punto más hondo'), ('10 a 14 °C', 'en el agua de la superficie')],
 todo_p='Islas a los dos lados y dos sitios antiguos en tierra firme.',
 todo=[('Desde Puno', 'Uros', 'Son islas hechas de junco totora, a unos 25 minutos en barco. En 2025 el barco comunitario costaba 10 soles y la entrada, 5. La visita común está montada para turistas, y de eso viven. Compra a quien lo hizo, pregunta antes de hacer fotos y no entres en una casa sin invitación.'),
       ('Lado peruano, día entero', 'Taquile', 'El barco tarda de 2h30 a 3 horas. La plaza está cerca de los 3950 metros, y la subida es lenta. Hombres y mujeres tejen, un arte que la UNESCO reconoce desde 2005. Se habla quechua. No hay coches.'),
       ('Para dormir en familia', 'Amantaní', 'Está a 3 o 4 horas de Puno. Son diez comunidades, y un turno decide en qué casa duermes, con las comidas incluidas. No encontramos un precio actual fiable: una guía sin fecha habla de 20 soles. Acuerda antes, paga directamente a la familia y lleva abrigo.'),
       ('Lado boliviano', 'Isla del Sol e Isla de la Luna', 'Desde Copacabana, el barco tarda cerca de 1h30 al sur y 2 horas al norte. El camino entre las dos puntas tiene de 8 a 12 km y lleva de 3 a 5 horas. En la Isla de la Luna está el templo de las Vírgenes, con entrada de 20 bolivianos.'),
       ('En tierra', 'Sillustani y Tiwanaku', 'Sillustani, a 34 km de Puno, tiene torres funerarias de los collas; la mayor mide 12 metros. La entrada cuesta 15 soles, y cierra los lunes. Tiwanaku, a 72 km de La Paz, cobra unos 100 bolivianos y abre de 9:00 a 17:00.')],
 map_p='El mapa muestra el lago Titicaca, Puno, Copacabana y Tiwanaku. Posiciones aproximadas.',
 map_alt='Mapa del lago Titicaca con Puno, en Perú, y Copacabana y Tiwanaku, en Bolivia',
 when=['De mayo a octubre llueve poco y el cielo queda limpio. En Puno la máxima está entre 12 y 14 °C, y en junio y julio la mínima media baja de cero. De diciembre a marzo llueve más, y el cielo puede cerrarse por la tarde. Lleva gorro, guantes y protector solar en cualquier mes.',
       'La fiesta de la Virgen de la Candelaria de 2027 va del 30 de enero al 9 de febrero, según la federación que la organiza. Las danzas originarias son el 30 y 31 de enero, la procesión el 2 de febrero, el concurso de trajes el día 7 y el desfile los días 8 y 9. Miles de personas bailan en Puno. Reserva hotel con meses de antelación.'],
 get_p='A Puno se llega por Juliaca o por Cusco. A Copacabana, por Puno o por La Paz.',
 get=[('Hasta Puno', 'El aeropuerto es el de Juliaca, a unos 47 km y cerca de 50 minutos. Desde Cusco son 388 km de carretera. El autobús con paradas turísticas tarda de 8 a 10 horas; el directo es más rápido.'),
      ('De Puno a Copacabana', 'Son unas 3 horas de autobús, más 30 a 90 minutos en la frontera de Kasani. En enero de 2026 el gobierno peruano anunciaba atención de 7:00 a 20:00; una empresa de autobuses dice de 7:30 a 18:00. Cruza entre las 10:00 y las 15:00. Bolivia va una hora por delante.'),
      ('Barco a la Isla del Sol', 'Sale de Copacabana a las 8:30 y a las 13:30. En 2026 costaba de 30 a 50 bolivianos; pregunta si es solo ida. Comprueba que haya chaleco para todos.')],
 cost=['El lago no tiene una entrada única. Cada isla cobra su tasa, en efectivo, y las fuentes no coinciden en la Isla del Sol: de 10 a 50 bolivianos. Lleva billetes pequeños, en soles de un lado y en bolivianos del otro. La excursión de dos días con noche en Amantaní, vendida en Puno, suele juntar barco, tasas, cama y comidas. El Yavari, barco de 1862, recibe visitas con cita, de 9:00 a 17:00.',
       'Para Perú, españoles, brasileños, estadounidenses, británicos, franceses y portugueses no necesitan visado, hasta 90 días. Para Bolivia tampoco. La novedad es para los estadounidenses: el requisito cayó en diciembre de 2025. El agente boliviano puede sellar 30 días; el Reino Unido dice que valen los 90. Francia y España avisan de que hay que registrar tu dirección en Migración en 48 horas. Lleva pasaporte con seis meses de validez. Los brasileños pueden usar su documento de identidad en buen estado. Sella la salida de un país y la entrada en el otro, o pagarás multa. Confirma con inmigración antes de comprar el billete.'],
 safe=['Estados Unidos sitúa a los dos países en el nivel 2, mayor precaución. En Perú, por delincuencia, terrorismo, disturbios y secuestro (4 de septiembre de 2026). En Bolivia, por delincuencia y disturbios (18 de agosto de 2026). El Reino Unido solo acepta viajes esenciales a partes de ambos, pero ninguna está en el lago: la franja de Colombia y el VRAEM, en Perú (26 de noviembre de 2026), y el Chapare, en Bolivia (2 de diciembre de 2026).',
       'En Bolivia, el estado de excepción terminó el 17 de diciembre de 2026, después de seis meses. Los últimos bloqueos, en Santa Cruz, se levantaron el día 12. El gobierno decidirá en enero si pide otro: mira las noticias la semana del viaje. No intentes cruzar un bloqueo. Entre Copacabana y La Paz, toma un autobús directo y de día: ha habido secuestros exprés. En el lado peruano, no camines a solas por la orilla, sobre todo de noche.',
       'El lago está a 3812 metros, y las islas pasan de 4000. Ven después de unos días a menor altitud. En las primeras 48 horas, nada de alcohol ni esfuerzo. Confusión, andar torcido o falta de aire en reposo piden bajar y ver a un médico. Si empeoras, baja. El agua fría y el viento piden chaleco en el barco.',
       'En la Isla del Sol, las comunidades del norte y del centro se enfrentaron en 2017, y el norte estuvo años cerrado. Guías de 2026 dicen que ya se cruza la isla, pero una avisa de que el extremo norte aún cierra a veces. Pregunta la víspera. Emergencias en Perú: policía 105, ambulancia 106, bomberos 116. En Bolivia: policía 110, ambulancia 118, bomberos 119.'],
 nature=['La Reserva Nacional del Titicaca, en Perú, protege 36 180 hectáreas desde 1978, con mucho junco totora. En el lago y su entorno viven el zambullidor del Titicaca, que no vuela, y la rana gigante, que vive casi siempre en el fondo. No compres ranas ni jugo de rana.',
         'El lago encoge y está enfermo. El 10 de noviembre de 2023 bajó a 3808 metros. El 26 de octubre de 2026 estaba en 3808,36, tras perder 62 cm en seis meses, y había barcos varados en el barro en Puno. La bahía de la ciudad recibe aguas residuales y es una de las zonas más degradadas. No nades allí, llévate tu basura y usa poca agua en las islas.'],
 hist=['Vive gente en la Isla del Sol desde al menos el 2200 a. C. Tiwanaku, cerca de la orilla sur, fue una ciudad poderosa, con auge entre 500 y 900, y se apagó en el siglo XII. Su gente hundía ofrendas en el arrecife Khoa: oro, conchas, incensarios en forma de puma y llamas jóvenes. Buzos japoneses hallaron las primeras en 1977, y un estudio de 2019 fechó el conjunto entre los siglos VIII y X. Los incas llegaron en el siglo XV e hicieron de la isla un centro de peregrinación. Cuenta la leyenda que Manco Cápac, el primer inca, salió de allí. Quienes se quedaron son los aimaras y los quechuas, que aún viven del lago.',
       'El Yavari se hizo en Londres, en 1862. El barco vino desmontado, unas mulas llevaron las piezas de Tacna a Puno, y no se botó hasta 1870. En 1968 el equipo de Jacques Cousteau bajó 120 metros en dos minisubmarinos y halló huellas de ranas en el fondo. Quienes más enseñaron a los de fuera fueron los constructores de barcos de junco. En 1970, cuatro aimaras del lago hicieron en Marruecos el Ra II, con el que Thor Heyerdahl llegó a Barbados en 57 días. Artesanos de la isla Suriqui ayudaron también en el Tigris, montado en Irak en 1977.'],
 tl=[('500 a 900', 'Tiwanaku vive su auge cerca del lago.'), ('Siglo XV', 'Los incas levantan templos en la Isla del Sol.'),
     ('1870', 'El barco Yavari se bota en Puno.'), ('1970', 'Cuatro aimaras del lago construyen el Ra II.')],
 src=_src('es'),
)
D['fr'] = dict(
 name='Lac Titicaca — îles, frontière et altitude entre Pérou et Bolivie',
 headline='Lac Titicaca : Puno ou Copacabana, quelles îles visiter et comment passer la frontière',
 kick='Lac des Andes · Pérou et Bolivie',
 resumo='Vous pouvez y aller par vous-même, sans réserver, sauf pour la fête de février. Choisissez Puno pour les Uros, Taquile et Amantaní, ou Copacabana pour l’Isla del Sol. Le lac est à 3 812 mètres : arrivez acclimaté. Venez de mai à octobre. Vérifiez les barrages routiers côté bolivien.',
 seo_t='Lac Titicaca : Puno, Copacabana, îles et frontière | WAS',
 seo_d='Lac Titicaca : Uros, Taquile, Amantaní, Isla del Sol, prix, frontière de Kasani, visa bolivien, altitude, froid et fête de la Candelaria 2027.',
 cats='Culture, Histoire, Archéologie',
 lead='Le bateau part tôt, et l’air pique le nez. L’eau est sombre et le soleil brûle déjà. Des deux côtés défilent les roseaux, plus hauts qu’une personne assise. Puis ils s’arrêtent, et le lac s’ouvre jusqu’à une ligne de montagnes blanches.',
 alt='Le lac Titicaca vu depuis l’Isla del Sol, avec une pente verte devant et des montagnes au fond',
 cap='Le lac Titicaca vu depuis l’Isla del Sol, en Bolivie.',
 intro=['Le Titicaca se trouve sur l’altiplano, à 3 812 mètres, partagé entre le Pérou et la Bolivie. Il couvre 8 372 km², s’étire sur environ 190 km et descend jusqu’à 281 mètres. Autour vivent des Quechuas et des Aymaras, qui pêchent, cultivent la terre et tissent. Ce n’est pas un décor vide : presque chaque île est la maison de quelqu’un.',
        'Puno ou Copacabana ? Puno, au Pérou, compte 135 000 habitants et sert de port pour les Uros, Taquile et Amantaní. Copacabana, en Bolivie, est bien plus petite, avec une basilique du XVIIe siècle et le bateau pour l’Isla del Sol. Avec deux jours, choisissez un côté et dormez sur une île. Avec quatre, faites les deux.'],
 facts=[('Où', 'altiplano, entre Pérou et Bolivie'), ('Altitude', '3 812 m'), ('Saison', 'mai à octobre'),
        ('Durée', '2 jours d’un côté ; 4 pour les deux'), ('Réservation', 'seulement pour la Candelaria, en février'), ('Frontière', 'Kasani, à 8 km de Copacabana')],
 stats=[('3 812 m', 'd’altitude'), ('8 372 km²', 'd’eau'), ('281 m', 'au point le plus profond'), ('10 à 14 °C', 'pour l’eau de surface')],
 todo_p='Des îles des deux côtés et deux sites anciens sur la terre ferme.',
 todo=[('Depuis Puno', 'Uros', 'Ces îles sont faites de roseau totora, à environ 25 minutes de bateau. En 2025, le bateau communautaire coûtait 10 soles et l’entrée, 5. La visite habituelle est mise en scène pour les touristes, et c’est leur gagne-pain. Achetez à celui qui fabrique, demandez avant de photographier et n’entrez pas dans une maison sans invitation.'),
       ('Côté péruvien, une journée', 'Taquile', 'Le bateau met de 2 h 30 à 3 heures. La place est près de 3 950 mètres, et la montée est lente. Hommes et femmes tricotent et tissent, un art que l’UNESCO reconnaît depuis 2005. On parle quechua. Il n’y a pas de voitures.'),
       ('Pour dormir en famille', 'Amantaní', 'L’île est à 3 ou 4 heures de Puno. Elle compte dix communautés, et un tour de rôle décide de la maison où vous dormez, repas compris. Nous n’avons pas trouvé de prix actuel fiable : un guide sans date parle de 20 soles. Convenez du prix avant, payez directement la famille et prenez des vêtements chauds.'),
       ('Côté bolivien', 'Isla del Sol et Isla de la Luna', 'Depuis Copacabana, le bateau met environ 1 h 30 pour le sud et 2 heures pour le nord. Le chemin entre les deux bouts fait de 8 à 12 km et prend de 3 à 5 heures. Sur l’Isla de la Luna se trouve le temple des Vierges, avec une entrée à 20 bolivianos.'),
       ('À terre', 'Sillustani et Tiwanaku', 'Sillustani, à 34 km de Puno, a des tours funéraires des Collas ; la plus haute mesure 12 mètres. L’entrée coûte 15 soles, et le site ferme le lundi. Tiwanaku, à 72 km de La Paz, demande environ 100 bolivianos et ouvre de 9 h à 17 h.')],
 map_p='La carte montre le lac Titicaca, Puno, Copacabana et Tiwanaku. Positions approximatives.',
 map_alt='Carte du lac Titicaca avec Puno, au Pérou, et Copacabana et Tiwanaku, en Bolivie',
 when=['De mai à octobre, il pleut peu et le ciel est clair. À Puno, la maximale reste entre 12 et 14 °C et, en juin et juillet, la minimale moyenne passe sous zéro. De décembre à mars, il pleut davantage, et le ciel peut se couvrir l’après-midi. Prenez bonnet, gants et crème solaire en toute saison.',
       'La fête de la Vierge de la Candelaria de 2027 va du 30 janvier au 9 février, selon la fédération qui l’organise. Les danses autochtones ont lieu les 30 et 31 janvier, la procession le 2 février, le concours de costumes le 7 et le défilé les 8 et 9. Des milliers de personnes dansent à Puno. Réservez l’hôtel des mois à l’avance.'],
 get_p='On rejoint Puno par Juliaca ou par Cusco. Copacabana, par Puno ou par La Paz.',
 get=[('Jusqu’à Puno', 'L’aéroport est celui de Juliaca, à environ 47 km et 50 minutes. Depuis Cusco, il y a 388 km de route. Le bus avec arrêts touristiques met de 8 à 10 heures ; le direct est plus rapide.'),
      ('De Puno à Copacabana', 'Comptez environ 3 heures de bus, plus 30 à 90 minutes à la frontière de Kasani. En janvier 2026, le gouvernement péruvien annonçait une ouverture de 7 h à 20 h ; une compagnie de bus parle de 7 h 30 à 18 h. Passez entre 10 h et 15 h. La Bolivie a une heure d’avance.'),
      ('Bateau pour l’Isla del Sol', 'Il part de Copacabana à 8 h 30 et à 13 h 30. En 2026, il coûtait de 30 à 50 bolivianos ; demandez si c’est l’aller seul. Vérifiez qu’il y a un gilet pour chacun.')],
 cost=['Le lac n’a pas de billet unique. Chaque île perçoit sa taxe, en espèces, et les sources divergent pour l’Isla del Sol : de 10 à 50 bolivianos. Prenez de petites coupures, en soles d’un côté et en bolivianos de l’autre. L’excursion de deux jours avec une nuit à Amantaní, vendue à Puno, réunit en général bateau, taxes, lit et repas. Le Yavari, navire de 1862, reçoit sur rendez-vous, de 9 h à 17 h.',
       'Pour le Pérou, Français, Espagnols, Portugais, Britanniques, Américains et Brésiliens n’ont pas besoin de visa, jusqu’à 90 jours. Pour la Bolivie non plus. La nouveauté concerne les Américains : l’obligation est tombée en décembre 2025. L’agent bolivien peut tamponner 30 jours ; selon le Royaume-Uni, les 90 restent valables. La France et l’Espagne préviennent qu’il faut déclarer votre adresse à l’immigration sous 48 heures. Prenez un passeport valable six mois. Les Brésiliens peuvent utiliser une carte d’identité en bon état. Faites tamponner la sortie d’un pays et l’entrée dans l’autre, sous peine d’amende. Vérifiez auprès de l’immigration avant d’acheter le billet.'],
 safe=['Les États-Unis placent les deux pays au niveau 2, prudence accrue. Pour le Pérou, à cause de la criminalité, du terrorisme, des troubles et des enlèvements (4 septembre 2026). Pour la Bolivie, à cause de la criminalité et des troubles (18 août 2026). Le Royaume-Uni n’accepte que les voyages essentiels dans certaines parties des deux, mais aucune n’est sur le lac : la bande de la Colombie et le VRAEM, au Pérou (26 novembre 2026), et le Chapare, en Bolivie (2 décembre 2026).',
       'En Bolivie, l’état d’exception a pris fin le 17 décembre 2026, après six mois. Les derniers barrages, à Santa Cruz, ont été levés le 12. Le gouvernement décidera en janvier s’il en demande un autre : suivez les nouvelles la semaine du voyage. N’essayez pas de franchir un barrage. Entre Copacabana et La Paz, prenez un bus direct, de jour : des enlèvements éclair ont eu lieu. Côté péruvien, ne marchez pas seul au bord de l’eau, surtout la nuit.',
       'Le lac est à 3 812 mètres, et les îles dépassent 4 000. Venez après quelques jours à une altitude plus basse. Les premières 48 heures, ni alcool ni gros effort. Une confusion, une démarche instable ou un essoufflement au repos imposent de descendre et de voir un médecin. Si cela s’aggrave, descendez. L’eau froide et le vent justifient le gilet à bord.',
       'Sur l’Isla del Sol, les communautés du nord et du centre se sont affrontées en 2017, et le nord est resté fermé des années. Des guides de 2026 disent que l’on traverse de nouveau l’île, mais l’un d’eux prévient que l’extrême nord ferme encore parfois. Renseignez-vous la veille. Urgences au Pérou : police 105, ambulance 106, pompiers 116. En Bolivie : police 110, ambulance 118, pompiers 119.'],
 nature=['La réserve nationale du Titicaca, au Pérou, protège 36 180 hectares depuis 1978, avec beaucoup de roseau totora. Dans le lac et tout près vivent le grèbe du Titicaca, qui ne vole pas, et la grenouille géante, qui vit surtout en eau profonde. N’achetez ni grenouille ni jus de grenouille.',
         'Le lac rétrécit et il est malade. Le 10 novembre 2023, il est descendu à 3 808 mètres. Le 26 octobre 2026, il était à 3 808,36, après avoir perdu 62 cm en six mois, et des bateaux gisaient dans la boue à Puno. La baie de la ville reçoit des eaux usées et compte parmi les zones les plus dégradées. Ne vous y baignez pas, remportez vos déchets et utilisez peu d’eau sur les îles.'],
 hist=['Des gens vivent sur l’Isla del Sol depuis au moins 2200 av. J.-C. Tiwanaku, près de la rive sud, fut une cité puissante, à son apogée entre 500 et 900, et s’éteignit au XIIe siècle. Son peuple immergeait des offrandes au récif de Khoa : or, coquillages, encensoirs en forme de puma et jeunes lamas. Des plongeurs japonais trouvèrent les premières en 1977, et une étude de 2019 a daté l’ensemble entre le VIIIe et le Xe siècle. Les Incas arrivèrent au XVe siècle et firent de l’île un lieu de pèlerinage. La légende raconte que Manco Cápac, le premier Inca, en sortit. Ceux qui sont restés sont les Aymaras et les Quechuas, qui vivent encore du lac.',
       'Le Yavari fut construit à Londres, en 1862. Le navire arriva en pièces, des mules les portèrent de Tacna à Puno, et il ne fut lancé qu’en 1870. En 1968, l’équipe de Jacques Cousteau descendit à 120 mètres dans deux petits sous-marins et trouva des traces de grenouilles au fond. Ceux qui ont le plus appris aux gens de l’extérieur sont les constructeurs de bateaux de roseaux. En 1970, quatre Aymaras du lac firent au Maroc le Ra II, avec lequel Thor Heyerdahl gagna la Barbade en 57 jours. Des artisans de l’île Suriqui aidèrent aussi au Tigris, monté en Irak en 1977.'],
 tl=[('500 à 900', 'Tiwanaku est à son apogée près du lac.'), ('XVe siècle', 'Les Incas élèvent des temples sur l’Isla del Sol.'),
     ('1870', 'Le navire Yavari est lancé à Puno.'), ('1970', 'Quatre Aymaras du lac construisent le Ra II.')],
 src=_src('fr'),
)
