"""Dados escritos à mão da camada "Grandes reportagens" (29/12/2026).
NOVAS: reportagens com o corpo em v1/reportagens; os pontos saem do próprio corpo que está no ar (worker/corpos.js diz a versão).
ANTIGAS: reportagens com o mapa na mini-mapa-reportagens-v8; aqui ficam só os lugares que têm um fato para contar."""
def q(pt,en,es,fr): return {'pt':pt,'en':en,'es':es,'fr':fr}
# nome curto, para o filtro
CURTO={
'where-is-the-end-of-the-world':q('O fim do mundo','The end of the world','El fin del mundo','Le bout du monde'),
'aeropostale':q('Aéropostale','Aéropostale','Aéropostale','Aéropostale'),
'portuguese-navigators':q('Navegadores portugueses','Portuguese navigators','Navegantes portugueses','Navigateurs portugais'),
'northwest-passage':q('Passagem Noroeste','Northwest Passage','Paso del Noroeste','Passage du Nord-Ouest'),
'polar-route':q('Rota Polar','Rota Polar','Rota Polar','Rota Polar'),
'cambridge-bay':q('Cambridge Bay','Cambridge Bay','Cambridge Bay','Cambridge Bay'),
'inuit':q('Inuit','Inuit','Inuit','Inuits'),
'northeast-greenland':q('Nordeste da Groenlândia','Northeast Greenland','Noreste de Groenlandia','Nord-est du Groenland'),
'the-leap':q('O Salto','The Leap','El Salto','O Salto'),
'antarctica':q('Antártica','Antarctica','Antártida','Antarctique'),
'world-by-land':q('Mundo por Terra','Mundo por Terra','Mundo por Terra','Mundo por Terra'),
'pantanal':q('Pantanal','Pantanal','Pantanal','Pantanal'),
'pantanal-fires-2020':q('Pantanal, fogo de 2020','Pantanal, 2020 fires','Pantanal, fuego de 2020','Pantanal, incendies de 2020'),
'brejoes-connection':q('Brejões','Brejões','Brejões','Brejões'),
'costa-rica':q('Costa Rica','Costa Rica','Costa Rica','Costa Rica'),
'yellowstone':q('Yellowstone','Yellowstone','Yellowstone','Yellowstone'),
'socotra':q('Socotra','Socotra','Socotra','Socotra'),
'from-the-first-elements-to-the-stars':q('Primeiros elementos','First elements','Primeros elementos','Premiers éléments'),
'the-origin-of-life':q('Origem da vida','Origin of life','Origen de la vida','Origine de la vie'),
'the-great-extinctions':q('Grandes extinções','Great extinctions','Grandes extinciones','Grandes extinctions'),
'languages-in-contact':q('Línguas em contato','Languages in contact','Lenguas en contacto','Langues en contact'),
'physics-and-mathematics-of-travel':q('Física da viagem','Physics of travel','Física del viaje','Physique du voyage'),
'the-exploration-of-space':q('Exploração espacial','Space exploration','Exploración espacial','Exploration spatiale'),
}
# capítulo em que cada lugar aparece, na ordem dos pontos do mapa da reportagem; '' = vai para o mapa da página
NOVAS={
'where-is-the-end-of-the-world':('fim-do-mundo','1 1 1 1 1 1 2 2 3 3 3 3 4 4 4 4 4 5 5 5 5 5 5 5 7 7 7 7 7 7 8 9 9'),
'from-the-first-elements-to-the-stars':('primeiros-elementos','3 3 3 5 3 3 3 3 4 1 5 4 1 2 2 6 6 1 5'),
'the-origin-of-life':('origem-da-vida','1 1 1 2 2 2 3 3 4 4 4 4 4 5 5 6 6 6 6 6 7 7 7 8 8 8'),
'the-great-extinctions':('grandes-extincoes','2 2 3 3 4 4 4 5 5 5 6 6 6 6 6 6 7 7 7 8 8 8 8 8'),
'languages-in-contact':('linguas-em-contato','1 1 2 2 2 2 3 3 3 3 4 4 4 5 6 6 6 7 7 7 7 7 7 8'),
'physics-and-mathematics-of-travel':('fisica-da-viagem','1 1 1 2 2 2 3 3 3 3 4 4 5 5 6 6 6 6 6 7 7 7 8 8'),
'the-exploration-of-space':('exploracao-espacial','2 2 1 1 1 2 2 3 3 7 5 5 5 5 4 4 6 5 9'),
}
# ajustes a pontos das novas, pelo nome em português: [lon, lat] e/ou n = quantas frases ficam
AJUSTE={'Polo Sul: IceCube':{'xy':[0,-89.9],'frases':2}}
# aviso oficial do país, quando o texto do ponto não fala dele (códigos de guias-1-*.json, "av")
AVISO={'Mar Branco, Rússia':'ru','Trapps da Sibéria, Rússia':'ru'}
# ANTIGAS: slug -> lista de (fonte, frase). fonte: ('m',i) = ponto i do mapa da reportagem; ('p',rota,i) = parada i da rota em mapa-paradas (Mapa da aventura).
# frase: None = o texto que já está lá; n = só as n primeiras frases dele; q(...) = texto daqui, tirado da legenda do próprio mapa da reportagem.
m=lambda i,t=None,**k:(('m',i),t,k)
p=lambda r,i,t=None,**k:(('p',r,i),t,k)
ANTIGAS={
'aeropostale':[p('aeropostale',0),p('aeropostale',1),p('aeropostale',2),p('aeropostale',3),p('aeropostale',4),p('aeropostale',5),p('aeropostale',6),p('aeropostale',7,1)],
'portuguese-navigators':[p('gama',0,q('Vasco da Gama partiu daqui com quatro navios em 8 de julho de 1497.','Vasco da Gama set sail from here with four ships on 8 July 1497.','Vasco da Gama partió de aquí con cuatro barcos el 8 de julio de 1497.','Vasco de Gama partit d’ici avec quatre navires le 8 juillet 1497.')),p('pa-prince-henry-the-navigator-0-0',1),p('dias',2,q('Bartolomeu Dias avistou o cabo em 1488, quando já voltava para casa.','Bartolomeu Dias sighted the cape in 1488, on his way back home.','Bartolomeu Dias avistó el cabo en 1488, cuando ya volvía a casa.','Bartolomeu Dias aperçut le cap en 1488, sur le chemin du retour.')),p('gama',5,q('Vasco da Gama chegou aqui por mar em 20 de maio de 1498.','Vasco da Gama arrived here by sea on 20 May 1498.','Vasco da Gama llegó aquí por mar el 20 de mayo de 1498.','Vasco de Gama arriva ici par la mer le 20 mai 1498.')),p('cabral',2,q('A frota de Cabral avistou este monte alto e redondo em 22 de abril de 1500.','Cabral’s fleet sighted this tall, round hill on 22 April 1500.','La flota de Cabral avistó este monte alto y redondo el 22 de abril de 1500.','La flotte de Cabral aperçut cette haute colline ronde le 22 avril 1500.')),p('cabral',3,1),p('magalhaes',3,q('Em 1520, três naus de Fernão de Magalhães levaram 38 dias para passar por aqui, do Atlântico ao Pacífico.','In 1520, three of Ferdinand Magellan’s ships took 38 days to pass through here, from the Atlantic to the Pacific.','En 1520, tres naves de Fernando de Magallanes tardaron 38 días en pasar por aquí, del Atlántico al Pacífico.','En 1520, trois navires de Fernand de Magellan mirent 38 jours à passer par ici, de l’Atlantique au Pacifique.')),p('magalhaes',5,1),p('especiarias',1)],
'northwest-passage':[m(0,q('A expedição de John Franklin passou aqui o inverno de 1845 para 1846.','John Franklin’s expedition spent the winter of 1845–1846 here.','La expedición de John Franklin pasó aquí el invierno de 1845 a 1846.','L’expédition de John Franklin passa ici l’hiver 1845-1846.')),
  m(1,q('William Parry passou aqui o inverno de 1819 para 1820.','William Parry wintered here in 1819–1820.','William Parry pasó aquí el invierno de 1819 a 1820.','William Parry hiverna ici en 1819-1820.')),
  m(2,q('O gelo prendeu aqui o navio Investigator, de 1851 a 1853.','Ice held the ship Investigator here from 1851 to 1853.','El hielo atrapó aquí al barco Investigator, de 1851 a 1853.','La glace retint ici le navire Investigator de 1851 à 1853.')),
  p('amundsen-gjoa',3,q('Amundsen ficou aqui de 1903 a 1905 e aprendeu com os Netsilik a usar peles, fazer iglus e conduzir cães.','Amundsen stayed here from 1903 to 1905 and learned from the Netsilik how to wear furs, build igloos and drive dogs.','Amundsen se quedó aquí de 1903 a 1905 y aprendió de los netsilik a usar pieles, hacer iglús y guiar perros.','Amundsen resta ici de 1903 à 1905 et apprit des Netsilik à porter des fourrures, à construire des igloos et à conduire des chiens.')),m(11),m(12),m(13),
  m(15,q('Em 1854, os inuítes contaram a John Rae o que tinha acontecido com os homens de Franklin.','In 1854, the Inuit told John Rae what had become of Franklin’s men.','En 1854, los inuit contaron a John Rae qué había sido de los hombres de Franklin.','En 1854, les Inuits racontèrent à John Rae ce qu’étaient devenus les hommes de Franklin.')),
  m(16,q('Em 1831, James Clark Ross chegou aqui ao polo norte magnético, que muda de lugar com o tempo.','In 1831, James Clark Ross reached the north magnetic pole here; the pole has moved since.','En 1831, James Clark Ross llegó aquí al polo norte magnético, que cambia de lugar con el tiempo.','En 1831, James Clark Ross atteignit ici le pôle Nord magnétique, qui se déplace avec le temps.')),
  m(9,q('Amundsen terminou aqui, em 1906, a travessia da Passagem Noroeste.','Amundsen ended his crossing of the Northwest Passage here in 1906.','Amundsen terminó aquí, en 1906, la travesía del Paso del Noroeste.','Amundsen acheva ici, en 1906, sa traversée du passage du Nord-Ouest.'))],
'polar-route':[p('rotapolar',0,q('O catamarã Igloo partiu daqui em 19 de julho de 2022, depois de cerca de 20 dias à espera de que o gelo saísse da baía.','The catamaran Igloo left here on 19 July 2022, after about 20 days waiting for the ice to clear the bay.','El catamarán Igloo partió de aquí el 19 de julio de 2022, tras unos 20 días de espera a que el hielo saliera de la bahía.','Le catamaran Igloo partit d’ici le 19 juillet 2022, après une vingtaine de jours à attendre que la glace quitte la baie.')),p('rotapolar',3),p('rotapolar',4,q('A dupla da Rota Polar ficou presa em terra aqui, à espera de que os ventos fortes passassem.','The Rota Polar pair were stuck ashore here, waiting for strong winds to pass.','La pareja de la Rota Polar quedó retenida en tierra aquí, a la espera de que pasaran los vientos fuertes.','Le duo de la Rota Polar resta bloqué à terre ici, en attendant que les vents forts passent.')),p('rotapolar',5),p('rotapolar',6),p('rotapolar',7)],
'cambridge-bay':[m(0),m(1),m(3),m(4)],
'inuit':[m(0,q('Vila do norte do Alasca citada na reportagem sobre a vida dos inuítes.','A town in northern Alaska that appears in the story on Inuit life.','Pueblo del norte de Alaska citado en el reportaje sobre la vida de los inuit.','Village du nord de l’Alaska cité dans le reportage sur la vie des Inuits.')),
  m(13,q('Capital de Nunavut, no Ártico do Canadá.','The capital of Nunavut, in the Canadian Arctic.','Capital de Nunavut, en el Ártico de Canadá.','Capitale du Nunavut, dans l’Arctique canadien.')),
  m(19,q('Capital da Groenlândia.','The capital of Greenland.','Capital de Groenlandia.','Capitale du Groenland.'))],
'northeast-greenland':[m(1,q('Foi a base da Expedição Danmark e hoje é uma estação meteorológica.','Once the base of the Danmark Expedition, today a weather station.','Fue la base de la Expedición Danmark y hoy es una estación meteorológica.','Ancienne base de l’expédition Danmark, aujourd’hui une station météorologique.')),
  m(2),
  m(7,q('O navio Hansa afundou aqui em 22 de outubro de 1869.','The ship Hansa sank here on 22 October 1869.','El barco Hansa se hundió aquí el 22 de octubre de 1869.','Le navire Hansa coula ici le 22 octobre 1869.'),nome=q('Naufrágio do Hansa','Wreck of the Hansa','Naufragio del Hansa','Naufrage du Hansa')),
  m(9,q('Mikkelsen e Iversen esperaram resgate nesta região entre 1910 e 1912.','Mikkelsen and Iversen waited for rescue in this area between 1910 and 1912.','Mikkelsen e Iversen esperaron el rescate en esta zona entre 1910 y 1912.','Mikkelsen et Iversen attendirent les secours dans cette région entre 1910 et 1912.')),
  m(11,q('Base da Patrulha Sirius, que percorre o parque.','Base of the Sirius Patrol, which travels the park.','Base de la Patrulla Sirius, que recorre el parque.','Base de la patrouille Sirius, qui parcourt le parc.')),
  m(12,q('Estação de pesquisa aberta em 1997.','A research station opened in 1997.','Estación de investigación abierta en 1997.','Station de recherche ouverte en 1997.')),
  m(17,q('Os primeiros povos passaram por aqui por volta de 2400 a.C.','The first peoples came through here around 2400 BC.','Los primeros pueblos pasaron por aquí hacia 2400 a. C.','Les premiers peuples passèrent par ici vers 2400 av. J.-C.')),
  m(20,q('Em 2023, um tsunami se formou dentro deste fiorde.','In 2023, a tsunami formed inside this fjord.','En 2023 se formó un tsunami dentro de este fiordo.','En 2023, un tsunami se forma dans ce fjord.')),
  m(23,q('É a vila mais próxima do parque, do lado de fora.','The village nearest to the park, just outside it.','Es el pueblo más cercano al parque, fuera de sus límites.','Le village le plus proche du parc, hors de ses limites.'))],
'the-leap':[m(0,q('Em 2012, saiu daqui o veleiro da expedição brasileira que passou do paralelo 80 para descer uma cachoeira de caiaque.','In 2012, the sailboat of a Brazilian expedition left from here, passing the 80th parallel to kayak down a waterfall.','En 2012 salió de aquí el velero de la expedición brasileña que pasó del paralelo 80 para bajar una cascada en kayak.','En 2012, le voilier d’une expédition brésilienne partit d’ici et passa le 80e parallèle pour descendre une cascade en kayak.'))],
'antarctica':[m(16,q('Base de inverno de Amundsen, de onde cinco homens saíram para o Polo Sul em outubro de 1911.','Amundsen’s winter base, from which five men set out for the South Pole in October 1911.','Base de invierno de Amundsen, de donde cinco hombres salieron hacia el Polo Sur en octubre de 1911.','Base d’hiver d’Amundsen, d’où cinq hommes partirent vers le pôle Sud en octobre 1911.')),p('scott',0,1),p('scott',5,1,nome=q('Última barraca de Scott','Scott’s last tent','Última tienda de Scott','La dernière tente de Scott')),m(14,q('Shackleton teve aqui a sua base em 1908.','Shackleton had his base here in 1908.','Shackleton tuvo aquí su base en 1908.','Shackleton eut ici sa base en 1908.')),
  p('shackleton',2),p('shackleton',3),p('shackleton',4),
  m(2,q('Estação de pesquisa do Brasil na Antártica.','Brazil’s research station in Antarctica.','Estación de investigación de Brasil en la Antártida.','La station de recherche du Brésil en Antarctique.'))],
'world-by-land':[p('mpt1',7,q('A primeira volta ao mundo do casal terminou aqui em 2009: 1.033 dias, 60 países e 160.733 km.','The couple’s first trip around the world ended here in 2009: 1,033 days, 60 countries and 160,733 km.','La primera vuelta al mundo de la pareja terminó aquí en 2009: 1.033 días, 60 países y 160.733 km.','Le premier tour du monde du couple s’acheva ici en 2009 : 1 033 jours, 60 pays et 160 733 km.')),p('mpt2',1),
  p('mpt2',2,q('A estrada acaba aqui, acima de 70° N, o primeiro dos três pontos que o casal queria alcançar tão ao norte.','The road ends here, above 70° N, the first of the three points that far north the couple wanted to reach.','La carretera acaba aquí, por encima de los 70° N, el primero de los tres puntos tan al norte que la pareja quería alcanzar.','La route s’arrête ici, au-delà de 70° N, le premier des trois points aussi au nord que le couple voulait atteindre.')),
  p('mpt2',4,q('O casal passou 89 dias na Sibéria e rodou 900 km sobre o gelo até Ust-Kuiga, com até −55 °C.','The couple spent 89 days in Siberia and drove 900 km over ice to Ust-Kuiga, in cold down to −55 °C.','La pareja pasó 89 días en Siberia y recorrió 900 km sobre el hielo hasta Ust-Kuiga, con hasta −55 °C.','Le couple passa 89 jours en Sibérie et roula 900 km sur la glace jusqu’à Ust-Kuiga, par des froids allant jusqu’à −55 °C.'),cc='ru'),
  p('mpt2',7,q('Foi o terceiro ponto acima de 70° N da segunda volta ao mundo do casal.','The third point above 70° N on the couple’s second trip around the world.','Fue el tercer punto por encima de los 70° N de la segunda vuelta al mundo de la pareja.','Le troisième point au-delà de 70° N du second tour du monde du couple.'))],
'pantanal':[m(0,q('Aqui terminavam as monções, as viagens de canoa que vinham de São Paulo.','The monções, the canoe journeys from São Paulo, ended here.','Aquí terminaban las monções, los viajes en canoa que venían de São Paulo.','Ici s’achevaient les monções, les voyages en pirogue venus de São Paulo.')),
  m(13,q('Daqui saíam as monções, as viagens de canoa rumo a Cuiabá.','The monções, the canoe journeys to Cuiabá, set out from here.','De aquí salían las monções, los viajes en canoa hacia Cuiabá.','D’ici partaient les monções, les voyages en pirogue vers Cuiabá.')),
  m(4,q('Aqui termina a Transpantaneira.','The Transpantaneira road ends here.','Aquí termina la Transpantaneira.','Ici se termine la Transpantaneira.')),m(18),m(19),m(20)],
'pantanal-fires-2020':[m(6),m(8)],
'brejoes-connection':[m(0)],
'costa-rica':[m(1,1),m(2,1),m(3,1),m(4,1),m(5,2),m(6,1),m(7,1),m(9,1),m(11,q('Praia de desova da tartaruga-verde, estudada pelo biólogo Archie Carr desde 1955.','A green turtle nesting beach, studied by the biologist Archie Carr from 1955.','Playa de anidación de la tortuga verde, estudiada por el biólogo Archie Carr desde 1955.','Plage de ponte de la tortue verte, étudiée par le biologiste Archie Carr à partir de 1955.')),m(13)],
'yellowstone':[m(0),m(18),m(19,q('No Buffalo Ranch, de 1907, os bisões foram salvos; em 1995, os lobos voltaram ao vale.','At the Buffalo Ranch, from 1907, the bison were saved; in 1995, wolves returned to the valley.','En el Buffalo Ranch, de 1907, se salvó a los bisontes; en 1995, los lobos volvieron al valle.','Au Buffalo Ranch, créé en 1907, les bisons furent sauvés ; en 1995, les loups revinrent dans la vallée.')),m(20)],
'socotra':[m(0,q('Capital da ilha, terra do povo soqotri.','The island’s capital, home of the Soqotri people.','Capital de la isla, tierra del pueblo soqotri.','La capitale de l’île, terre du peuple soqotri.'),cc='ye',nome=q('Hadibo','Hadibo','Hadibo','Hadibo')),
  m(7,q('Floresta de dragoeiros, as árvores do sangue de dragão.','A forest of dragon’s blood trees.','Bosque de dragos, los árboles de la sangre de dragón.','Une forêt de dragonniers, les arbres au sang-dragon.'),cc='ye'),
  m(11,q('Caverna citada na reportagem sobre a ilha.','A cave that appears in the story on the island.','Cueva citada en el reportaje sobre la isla.','Une grotte citée dans le reportage sur l’île.'),cc='ye')],
}
