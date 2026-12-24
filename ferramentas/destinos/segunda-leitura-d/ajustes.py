"""Ajustes depois das trocas: frases da mesma página que contradiziam a correção ou faltavam. Cada item: (op, começo do elemento em português, textos nas 4 línguas).
app = acrescenta no fim do elemento; sub = (antigo, novo) dentro do elemento; set = troca o elemento; fld = campo do CMS; topo = alerta no começo."""
from leitor import LG
def d(pt,en,es,fr): return dict(pt=pt,en=en,es=es,fr=fr)
E={
'le-morne-brabant':[
('fld','descricao-seo',d(('a subida à montanha de 556 m','a montanha de 556 m, com o cume fechado'),('the hike up the 556 m mountain','the 556 m mountain, with its summit closed'),('la subida a la montaña de 556 m','la montaña de 556 m, con la cima cerrada'),('l’ascension de la montagne de 556 m','la montagne de 556 m, au sommet fermé'))),
],
'cappadocia-hot-air-balloons':[
('app','Um conjunto de igrejas e mosteiros escavados',d('Em outubro de 2026, uma chaminé de fada caiu na entrada e matou três pessoas: confirme se está aberto.','In October 2026 a fairy chimney collapsed at the entrance and killed three people: check that it is open.','En octubre de 2026, una chimenea de hadas se derrumbó en la entrada y mató a tres personas: confirma si está abierto.','En octobre 2026, une cheminée de fée s’est effondrée à l’entrée et a tué trois personnes : vérifiez que le site est ouvert.')),
],
'banff-national-park':[
('app','O lago verde-turquesa sob a geleira Victoria',d('Às casas de chá, suba só no verão: de novembro a junho as trilhas cruzam terreno de avalanche.','Go up to the teahouses in summer only: from November to June the trails cross avalanche terrain.','A las casas de té, sube solo en verano: de noviembre a junio los senderos cruzan terreno de avalanchas.','Ne montez aux maisons de thé qu’en été : de novembre à juin, les sentiers traversent un terrain avalancheux.')),
('app','Dia 2: ônibus cedo para o Lago Moraine',d('A subida é só para o verão.','The hike is for summer only.','La subida es solo para el verano.','La montée est réservée à l’été.')),
('app','Dia 5: Plain of Six Glaciers ou Larch Valley',d('Plain of Six Glaciers, só no verão.','Plain of Six Glaciers in summer only.','Plain of Six Glaciers, solo en verano.','Plain of Six Glaciers en été seulement.')),
],
'utqiagvik':[
('app','Na beira da praia ficam barcos antigos',d('Não ande sozinho na praia: ursos-polares passam por ali. Pergunte antes no hotel se há urso por perto.','Do not walk the beach alone: polar bears pass through. Ask at your hotel first whether there is a bear nearby.','No camines solo por la playa: por allí pasan osos polares. Pregunta antes en el hotel si hay un oso cerca.','Ne marchez pas seul sur la plage : des ours polaires y passent. Demandez d’abord à l’hôtel s’il y a un ours à proximité.')),
],
'svalbard':[
('fld','descricao-seo',d(('regras de 2025','regras de 2026'),('the 2025 rules','the 2026 rules'),('normas de 2025','normas de 2026'),('règles de 2025','règles de 2026'))),
],
'el-yunque':[
('fld','descricao-seo',d(('reservas','regras de acesso'),('reservations','access rules'),('reservas','reglas de acceso'),('réservations','règles d’accès'))),
],
'bering-strait':[
('sub','Não há passagem regular de fronteira entre o Alasca',d(('Confirme as orientações do seu governo antes de pensar em ir.','Não vá: os Estados Unidos e o Reino Unido pedem para não viajar à Rússia.'),("Check your government's travel advice before thinking of going.",'Do not go: the United States and the United Kingdom advise against travel to Russia.'),('Consulta las recomendaciones de tu gobierno antes de pensar en ir.','No vayas: Estados Unidos y el Reino Unido piden no viajar a Rusia.'),("Vérifiez les recommandations de votre gouvernement avant d'envisager d'y aller.",'N’y allez pas : les États-Unis et le Royaume-Uni déconseillent tout voyage en Russie.'))),
],
'harrisons-cave':[
('sub','A caverna abre todos os dias, das 8h45',d(('confirme os valores antes de ir','confirme o horário e os valores antes de ir'),('check prices before you go','check the opening hours and prices before you go'),('confirme los precios antes de ir','confirma el horario y los precios antes de ir'),('vérifiez les prix avant de partir','vérifiez les horaires et les prix avant de partir'))),
],
'mammoth-cave':[
('app','Dia 1: Domes and Dripstones e Historic Tour',d('Nem todas as visitas funcionam no inverno: confira a grade antes.','Not every tour runs in winter: check the schedule first.','No todas las visitas funcionan en invierno: consulta antes el calendario.','Toutes les visites n’ont pas lieu en hiver : vérifiez d’abord le programme.')),
('sub','Pela rodovia I-65, saia em Park City',d(('o ano todo, menos no dia 25 de dezembro','quando o nível da água deixa, e não funciona em 25 de dezembro'),('all year, except on 25 December','when the water level allows, and does not run on 25 December'),('todo el año, salvo el 25 de diciembre','cuando el nivel del agua lo permite, y no funciona el 25 de diciembre'),("toute l'année, sauf le 25 décembre",'quand le niveau de l’eau le permet, et ne circule pas le 25 décembre'))),
('app','A balsa gratuita do rio Green liga',d('Ligue antes: a balsa para quando a água está alta ou baixa demais.','Call first: the ferry stops when the water is too high or too low.','Llama antes: el transbordador para cuando el agua está demasiado alta o baja.','Appelez d’abord : le bac s’arrête quand l’eau est trop haute ou trop basse.')),
],
'panama-canal':[
('app','A Panama Canal Railway, aberta em 1855',d('Confirme com a ferrovia se há trem de passageiros antes de contar com ele.','Check with the railway that passenger trains are running before you count on one.','Confirma con el ferrocarril si hay tren de pasajeros antes de contar con él.','Vérifiez auprès de la compagnie que des trains de voyageurs circulent avant de compter dessus.')),
],
'waitomo-caves':[
('sub','As cavernas abrem todos os dias, o ano todo',d(('A chuva comum não atrapalha; só cheias longas podem suspender o passeio de barco.','Depois de chuva forte, confirme antes de sair: a cheia pode suspender o passeio de barco. Em 25 de dezembro, confirme: a Aranui pode fechar.'),('Ordinary rain is no problem; only prolonged flooding can suspend the boat ride.','After heavy rain, check before you set out: high water can suspend the boat ride. On 25 December, check first: Aranui may be closed.'),('La lluvia común no molesta; solo las crecidas largas pueden suspender el paseo en bote.','Después de lluvia fuerte, confirma antes de salir: la crecida puede suspender el paseo en bote. El 25 de diciembre, confirma antes: Aranui puede cerrar.'),('La pluie ordinaire ne gêne pas ; seules les longues crues peuvent suspendre la promenade en barque.','Après de fortes pluies, vérifiez avant de partir : la crue peut suspendre la promenade en barque. Le 25 décembre, vérifiez d’abord : Aranui peut être fermée.'))),
('app','Dia 2: Te Anga Road, com a ponte natural',d('Confirme antes no DOC se a trilha da ponte reabriu.','Check with DOC first whether the bridge track has reopened.','Confirma antes con el DOC si el sendero del puente reabrió.','Vérifiez d’abord auprès du DOC si le sentier du pont a rouvert.')),
('app','Um arco duplo de calcário sobre um riacho',d('A trilha fechou em outubro de 2022, com risco de queda de pedras, e não achamos aviso de reabertura: confirme no Departamento de Conservação (DOC).','The track closed in October 2022 because of the risk of falling rock, and we found no notice of reopening: check with the Department of Conservation (DOC).','El sendero cerró en octubre de 2022 por riesgo de caída de piedras, y no encontramos aviso de reapertura: confírmalo con el Departamento de Conservación (DOC).','Le sentier a fermé en octobre 2022 en raison du risque de chutes de pierres, et nous n’avons trouvé aucun avis de réouverture : vérifiez auprès du Department of Conservation (DOC).')),
],
'zhangjiajie-national-forest-park':[
('sub','O Portal do Céu, o teleférico longo e a estrada',d(('o teleférico longo e','o teleférico longo (parado para reforma) e'),('the long cable car and','the long cable car (stopped for renovation) and'),('el teleférico largo y','el teleférico largo (parado por reforma) y'),('le long téléphérique et','le long téléphérique (arrêté pour rénovation) et'))),
],
'cape-horn':[
('sub','■ temporada de barcos',d(('inverno, parque fechado','inverno, trilha do farol fechada'),('winter, park closed','winter, lighthouse trail closed'),('invierno, parque cerrado','invierno, sendero del faro cerrado'),('hiver, parc fermé','hiver, sentier du phare fermé'))),
],
'denman-glacier':[
('sub','Siga as regras de biossegurança contra a gripe',d(('à fauna da região','à fauna da Antártida'),("the region's wildlife",'Antarctica’s wildlife'),('la fauna de la región','la fauna de la Antártida'),('la faune de la région','la faune de l’Antarctique'))),
],
'eisriesenwelt':[
('sub','A caverna abre de 1º de maio ao fim de outubro',d(('ao fim de outubro','a 1º de novembro em 2027'),('from 1 May to the end of October','from 1 May to 1 November in 2027'),('del 1 de mayo a finales de octubre','del 1 de mayo al 1 de noviembre en 2027'),('du 1er mai à la fin octobre','du 1er mai au 1er novembre en 2027'))),
],
}
CONF=d('Avisos e regras de segurança conferidos em 24 de dezembro de 2026.','Safety advice and rules checked on 24 December 2026.','Avisos y reglas de seguridad verificados el 24 de diciembre de 2026.','Avis et règles de sécurité vérifiés le 24 décembre 2026.')
