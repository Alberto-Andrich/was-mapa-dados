/* WAS 24/12/2026 v1.1.9: = 1.1.8 + descricao de Socotra sem convite a ir (os governos pedem para nao viajar), 4 linguas. Desfazer: 1.1.8. */
/* WAS 21/12/2026 v1.1.8: mesmo conteudo da 1.1.7 servida hoje pelo Worker; a 1.1.7 foi editada depois de registrada (07/12) e o navegador a recusava por SRI. Registrada com o hash novo. */
/* WAS 07/12/2026 v1.1.7: fotos em WebP leve (copias -p- do Webflow) com volta ao original. 06/12/2026 v1.1.6: + O tempo manda (previsao-do-tempo) e O risco calculado (risco-calculado). 05/12/2026 v1.1.5: + Fora da sala (aventura-na-educacao). 29/11/2026 · wasreportagenshome 1.1.0 (02/12/2026: francês + sem repetição em /fr/) · GRANDES REPORTAGENS NA HOME (pedido do Alberto)
   A cada visita: 1 capa grande sorteada entre TODAS as grandes reportagens da lista R,
   e abaixo 4 outras sorteadas (nunca a mesma da capa). PT/EN/ES/FR.
   Roda depois do rodízio (was-rodizio-home-js, footer da HOME): põe a faixa #faixa-reportagens no topo de #materias-home
   e tira da página (para #rodizio-reserva) as faixas das vagas fixa/segunda (joias-vivas, morcegos) e qualquer faixa
   que leve a uma reportagem já mostrada aqui, para nada repetir.
   Reportagem nova: acrescente uma linha em R (s = slug em /mundo-was/, i = foto de abertura horizontal >= ~1800 px,
   p = enquadramento, k/t/d = [PT,EN,ES], c = crédito [PT,EN,ES]). SORTEIO_ENTRE: 0 = todas; 10 = só as 10 mais recentes (data dt). */
(function(){
  var SORTEIO_ENTRE=0, ABAIXO=4, TIRAR=['joias-vivas','morcegos'];
  var CDN='https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/';
  /* 1.1.7 (07/12/2026, trafego do Webflow): usa a copia WebP que o Webflow ja gera (-p-800/1080/1600.webp, ~80% mais leve); se faltar, onerror volta ao original */
  function LV(i,w){var o=CDN+i;return CDN+i.replace(/\.(jpe?g|png)$/i,'-p-'+w+'.webp')+'" onerror="this.onerror=null;this.src=\''+o+'\''}
  var LG=(location.pathname.match(/^\/(en|es|fr)(?=\/|$)/)||[])[1]||'pt', L={pt:0,en:1,es:2,fr:3}[LG];
  var T={pt:{gr:'Grande reportagem',btn:'Leia a reportagem',mais:'Outras grandes reportagens'},
         en:{gr:'Feature story',btn:'Read the story',mais:'Other feature stories'},
         es:{gr:'Gran reportaje',btn:'Lee el reportaje',mais:'Otros grandes reportajes'},
         fr:{gr:'Grand reportage',btn:'Lire le reportage',mais:'Autres grands reportages'}}[LG];
  function wc(a,en,es){return [a+', via Wikimedia Commons.',a.replace(/^Foto:/,'Photo:')+', via Wikimedia Commons.',a+', via Wikimedia Commons.']}
  var R=[
   {s:'risco-calculado',dt:'2026-12-06T22',i:'6b14b6d02adf8032940a8488_rc-skitour.jpg',p:'50% 50%',
    k:['Aventura · Mundo','Adventure · World','Aventura · Mundo'],
    t:['O risco calculado: como os aventureiros decidem','Calculated risk: how adventurers decide','El riesgo calculado: cómo deciden los aventureros'],
    d:['O que os números dizem sobre o risco na montanha, as seis armadilhas da cabeça, a conta de Munter para avalanches e a lição de Shackleton, Amundsen e Scott.','What the numbers say about mountain risk, the six traps of the mind, Munter’s avalanche sum and the lesson of Shackleton, Amundsen and Scott.','Lo que dicen los números sobre el riesgo en la montaña, las seis trampas de la mente, la cuenta de Munter para avalanchas y la lección de Shackleton, Amundsen y Scott.'],
    c:wc('Foto: Webwizzard, CC BY-SA 4.0')},
   {s:'previsao-do-tempo',dt:'2026-12-06T01',i:'6b14aa84dc6471be30c4f08e_tm-hero.jpg',p:'50% 50%',
    k:['Aventura · Mundo','Adventure · World','Aventura · Mundo'],
    t:['O tempo manda: a previsão do tempo na aventura, de FitzRoy ao satélite','The weather decides: forecasting in adventure, from FitzRoy to the satellite','El tiempo manda: el pronóstico del tiempo en la aventura, de FitzRoy al satélite'],
    d:['Da tempestade do Royal Charter ao satélite: como FitzRoy criou a previsão do tempo e como ler hoje uma previsão de montanha e de mar.','From the Royal Charter storm to the satellite: how FitzRoy created the weather forecast, and how to read a mountain and a marine forecast today.','De la tormenta del Royal Charter al satélite: cómo FitzRoy creó el pronóstico del tiempo y cómo leer hoy un pronóstico de montaña y uno marino.'],
    c:wc('Foto: Almonroth, CC BY-SA 3.0')},
   {s:'aventura-na-educacao',dt:'2026-12-05T23',i:'6b148e085aeb351dd3821dc5_fs-hero.jpg',p:'50% 45%',
    k:['Educação · Mundo','Education · World','Educación · Mundo'],
    t:['Fora da sala: o que a aventura ensina às crianças','Outside the classroom: what adventure teaches children','Fuera del aula: lo que la aventura enseña a los niños'],
    d:['Do acampamento de Baden-Powell em 1907 às escolas de aventura de hoje: o que a ciência já sabe sobre natureza, risco e brincadeira livre na infância.','From Baden-Powell’s camp in 1907 to today’s adventure schools: what science already knows about nature, risk and free play in childhood.','Del campamento de Baden-Powell en 1907 a las escuelas de aventura de hoy: lo que la ciencia ya sabe sobre naturaleza, riesgo y juego libre en la infancia.'],
    c:wc('Foto: Virginia State Parks, CC BY 2.0')},
   {s:'joias-vivas-da-costa-rica',dt:'2026-11-28T13',i:'6b0acbde1f6346cca8fd4b7a_jv-frog-d.jpg',p:'50% 50%',
    k:['Natureza · Costa Rica','Nature · Costa Rica','Naturaleza · Costa Rica'],
    t:['As joias vivas da Costa Rica','Costa Rica’s living jewels','Las joyas vivas de Costa Rica'],
    d:['Rãs venenosas, pererecas de vidro, quetzais, tucanos, beija-flores e borboletas: a ciência das cores na floresta da Costa Rica.','Red-eyed tree frogs, poison frogs, glass frogs, quetzals, toucans, macaws, hummingbirds and morphos: the science of colour in the Costa Rican forest.','Ranas de ojos rojos, ranas venenosas, ranas de cristal, quetzales, tucanes, guacamayas, colibríes y morfos: la ciencia de los colores en el bosque de Costa Rica.'],
    c:wc('Foto: Bernard Gagnon, CC0')},
   {s:'castles',dt:'2026-11-28T00',i:'6b0a1972261cfcaebbf1f44b_cas-hero.jpg',p:'50% 50%',
    k:['História e paisagem · Mundo','History and landscape · World','Historia y paisaje · Mundo'],
    t:['Muralhas: mil anos de castelos, do penhasco ao deserto','Walls: a thousand years of castles, from cliff to desert','Murallas: mil años de castillos, del acantilado al desierto'],
    d:['30 castelos e fortalezas de quatro continentes que se fundiram com a paisagem, e os exploradores que passaram por eles.','30 castles and fortresses on four continents, from Sigiriya to Neuschwanstein, chosen for how they merge with the landscape, and the explorers who passed through them.','30 castillos y fortalezas de cuatro continentes, de Sigiriya a Neuschwanstein, elegidos por cómo se funden con el paisaje, y los exploradores que pasaron por ellos.'],
    c:wc('Foto: Giles Laurent, CC BY-SA 4.0')},
   {s:'morcegos',dt:'2026-11-28T00',i:'6b0a198fc9436c3d37b7d4bd_morc-hero.jpg',p:'50% 55%',
    k:['Natureza · Mundo','Nature · World','Naturaleza · Mundo'],
    t:['Quantos morcegos tem o mundo?','How many bats are there in the world?','¿Cuántos murciélagos hay en el mundo?'],
    d:['1.515 espécies, 56 milhões de anos de evolução, ecolocalização em 3D, gigantes, minúsculos e vampiros.','1,515 species and counting: evolution, echolocation in 3D, giants and tiny ones, vampires and why we need bats.','1.515 especies y contando: evolución, ecolocalización en 3D, gigantes y diminutos, vampiros y por qué los necesitamos.'],
    c:wc('Foto: Andrew Mercer (www.baldwhiteguy.co.nz), CC BY-SA 4.0')},
   {s:'costa-rica',dt:'2026-11-27T14',i:'6b09963e8f8abec10b6b6b2a_cr-hero.jpg',p:'50% 50%',
    k:['História e natureza · Costa Rica','History and nature · Costa Rica','Historia y naturaleza · Costa Rica'],
    t:['Costa Rica: a ponte entre dois oceanos','Costa Rica: the bridge between two oceans','Costa Rica: el puente entre dos océanos'],
    d:['Entre o Caribe e o Pacífico: vulcões, povos indígenas, as rotas de Colombo, Drake, Vancouver e Beebe, a Isla del Coco, os naturalistas e a virada da conservação.','Between the Caribbean and the Pacific: volcanoes, Indigenous peoples, the routes of Columbus, Drake, Vancouver and Beebe, Cocos Island, the naturalists and the conservation turn.','Entre el Caribe y el Pacífico: volcanes, pueblos indígenas, las rutas de Colón, Drake, Vancouver y Beebe, la Isla del Coco, los naturalistas y el giro de la conservación.'],
    c:wc('Foto: Rhododendrites, CC BY-SA 4.0')},
   {s:'cambridge-bay',dt:'2026-11-27T10',i:'6b0951e6a14199eab173e4be_cb-hero.jpg',p:'50% 50%',
    k:['Polos · Canadá','Poles · Canada','Polos · Canadá'],
    t:['Cambridge Bay: a vila inuíte que virou base da ciência no Ártico','Cambridge Bay: the Inuit hamlet that became a base for Arctic science','Cambridge Bay: la aldea inuit que se convirtió en base de la ciencia en el Ártico'],
    d:['No meio da Passagem Noroeste, uma vila de 1.760 pessoas guarda 4 mil anos de história, o navio de Amundsen e uma das estações de pesquisa mais modernas do Ártico.','In the middle of the Northwest Passage, a hamlet of 1,760 people holds 4,000 years of history, Amundsen’s ship and one of the most modern research stations in the Arctic.','En medio del Paso del Noroeste, una aldea de 1.760 personas guarda 4.000 años de historia, el barco de Amundsen y una de las estaciones de investigación más modernas del Ártico.'],
    c:wc('Foto: Quintin Soloviev, CC BY 4.0')},
   {s:'antarctica',dt:'2026-11-26T22',i:'6b08b0c990b5cfb1659ef705_ant-paradise.jpg',p:'50% 50%',
    k:['Polos · Antártica','Poles · Antarctica','Polos · Antártida'],
    t:['Antártica: o continente que não tem dono','Antarctica: the continent that belongs to no one','Antártida: el continente que no tiene dueño'],
    d:['Da descoberta à Era Heroica, de Amundsen e Scott ao Endurance de Shackleton, da vida no gelo ao tratado que fez do continente uma terra de ciência e paz.','From discovery to the Heroic Age, from Amundsen and Scott to Shackleton’s Endurance, from life on the ice to the treaty that made the continent a land of science and peace.','Del descubrimiento a la Edad Heroica, de Amundsen y Scott al Endurance de Shackleton, de la vida en el hielo al tratado que hizo del continente una tierra de ciencia y paz.'],
    c:wc('Foto: Liam Quinn, CC BY-SA 2.0')},
   {s:'incendios-do-pantanal-2020',dt:'2026-11-26T21',i:'6b08add626e07a36aa4b888c_ipn-abertura-fogo.jpg',p:'50% 50%',
    k:['Natureza · Pantanal','Nature · Pantanal','Naturaleza · Pantanal'],
    t:['O ano em que o Pantanal queimou','The year the Pantanal burned','El año en que el Pantanal ardió'],
    d:['Em 2020, cerca de um quarto do Pantanal brasileiro queimou. A seca, o fogo, os bichos, as pessoas que lutaram contra as chamas e a volta da chuva.','In 2020, about a quarter of the Brazilian Pantanal burned. The drought, the fire, the wildlife, the people who fought the flames and the return of the rain.','En 2020 ardió cerca de una cuarta parte del Pantanal brasileño. La sequía, el fuego, los animales, las personas que lucharon contra las llamas y el regreso de la lluvia.'],
    c:['Foto: André Zumak, Instituto Homem Pantaneiro.','Photo: André Zumak, Instituto Homem Pantaneiro.','Foto: André Zumak, Instituto Homem Pantaneiro.']},
   {s:'northwest-passage',dt:'2026-11-26T21',i:'6b089d2959c1ec41a0c71835_pnw-hero.jpg',p:'50% 50%',
    k:['Polos · Ártico canadense','Poles · Canadian Arctic','Polos · Ártico canadiense'],
    t:['Passagem Noroeste: o atalho de gelo entre dois oceanos','Northwest Passage: the ice shortcut between two oceans','Paso del Noroeste: el atajo de hielo entre dos océanos'],
    d:['Inuítes, Frobisher, Franklin, Amundsen e a travessia brasileira Rota Polar: a história da rota de gelo entre o Atlântico e o Pacífico.','Four centuries of searching for a route through the Canadian Arctic, from the Inuit and Franklin to Amundsen and the melting ice.','Cuatro siglos buscando un camino por el Ártico canadiense, de los inuit y Franklin a Amundsen y el hielo que se derrite.'],
    c:wc('Foto: Paul Gierszewski, CC BY-SA 3.0')},
   {s:'huni-kuin',dt:'2026-11-26T20',i:'6b089cbd4a2d3bd8a544528c_hk-abertura-rio.jpg',p:'50% 50%',
    k:['Povos · Acre','Peoples · Acre, Brazil','Pueblos · Acre, Brasil'],
    t:['Huni Kuin: a gente verdadeira do Rio Jordão','Huni Kuin: the true people of the Jordão River','Huni Kuin: la gente verdadera del río Jordão'],
    d:['Em 2015, a equipe do Sobre as Asas, com Alberto Andrich, subiu o Rio Jordão até a aldeia São Joaquim para filmar os Huni Kuin e o Livro da Cura.','In 2015, the Sobre as Asas team, with Alberto Andrich, went up the Jordão River to São Joaquim village to film the Huni Kuin and their Book of Healing.','En 2015, el equipo de Sobre as Asas, con Alberto Andrich, subió el río Jordão hasta la aldea São Joaquim para filmar a los Huni Kuin y su Libro de la Cura.'],
    c:['Imagem: Sobre as Asas, 2015 (Alberto Andrich e Max Fercondini).','Image: Sobre as Asas, 2015 (Alberto Andrich and Max Fercondini).','Imagen: Sobre as Asas, 2015 (Alberto Andrich y Max Fercondini).']},
   {s:'pantanal',dt:'2026-11-26T20',i:'6b1020bc3feb14bd4097afb7_pnt-abertura-tuiuiu-2.jpg',p:'50% 50%',
    k:['Territórios de aventura · Pantanal','Adventure territories · Pantanal','Territorios de aventura · Pantanal'],
    t:['Pantanal: o pulso das águas','Pantanal: the pulse of the waters','Pantanal: el pulso de las aguas'],
    d:['A maior planície alagável do planeta: história, natureza, onças, o fogo e a proteção do Pantanal.','The largest tropical wetland on Earth: history, nature, jaguars, fire and the protection of the Pantanal.','El mayor humedal tropical del planeta: historia, naturaleza, jaguares, el fuego y la protección del Pantanal.'],
    c:['Foto: Chuheng Xi, CC BY-SA 4.0, via Wikimedia Commons (recortada).','Photo: Chuheng Xi, CC BY-SA 4.0, via Wikimedia Commons (cropped).','Foto: Chuheng Xi, CC BY-SA 4.0, vía Wikimedia Commons (recortada).']},
   {s:'o-salto',dt:'2026-11-26T17',i:'6b0867c276175c63dc19bec5_salto-pedro-topo.jpg',p:'50% 40%',
    k:['Expedições · Svalbard','Expeditions · Svalbard','Expediciones · Svalbard'],
    t:['O Salto: um caiaque, uma geleira e o paralelo 80','O Salto: a kayak, a glacier and the 80th parallel','O Salto: un kayak, un glaciar y el paralelo 80'],
    d:['A expedição a Svalbard que desceu de caiaque uma cachoeira de gelo, com as fotos de Alexandre Socci.','The Svalbard expedition that kayaked down an ice waterfall, with photos by Alexandre Socci.','La expedición a Svalbard que bajó en kayak una cascada de hielo, con fotos de Alexandre Socci.'],
    c:['Foto: Alexandre Socci.','Photo: Alexandre Socci.','Foto: Alexandre Socci.']},
   {s:'northeast-greenland',dt:'2026-11-26T16',i:'6b0860392fba12256c55562e_grl-hero.jpg',p:'50% 50%',
    k:['Territórios de aventura · Groenlândia','Adventure territories · Greenland','Territorios de aventura · Groenlandia'],
    t:['Nordeste da Groenlândia: o parque no fim da terra','Northeast Greenland: the park at the end of the land','Noreste de Groenlandia: el parque en el fin de la tierra'],
    d:['O maior parque nacional do mundo: 972 mil km² de gelo, fiordes e história polar, dos primeiros caçadores à Patrulha Sirius.','The largest national park in the world: 972,000 km² of ice, fjords and polar history, from the first hunters to the Sirius Patrol.','El parque nacional más grande del mundo: 972.000 km² de hielo, fiordos e historia polar, de los primeros cazadores a la Patrulla Sirius.'],
    c:wc('Foto: Jerzy Strzelecki, CC BY-SA 3.0')},
   {s:'brejoes-connection',dt:'2026-11-26T11',i:'6b0812eba71108347a9f0393_brj-canion-boca.jpg',p:'50% 50%',
    k:['Expedições · Cavernas · Bahia','Expeditions · Caves · Bahia, Brazil','Expediciones · Cuevas · Bahía, Brasil'],
    t:['Brejões: a conexão debaixo da caverna','Brejões: the connection beneath the cave','Brejões: la conexión bajo la cueva'],
    d:['Em 2021, mergulhadores uniram as duas partes da Gruta dos Brejões, na Bahia, por um sifão de 463 metros. A história e o filme Brejões Connection, da WAS.','In 2021, divers joined the two parts of the Gruta dos Brejões, in Bahia, Brazil, through a 463-metre sump. The story and the WAS film Brejões Connection.','En 2021, buzos unieron las dos partes de la Gruta dos Brejões, en Bahía, Brasil, por un sifón de 463 metros. La historia y la película Brejões Connection, de la WAS.'],
    c:['Imagem do filme Brejões Connection, © World Adventure Society.','Still from the film Brejões Connection, © World Adventure Society.','Imagen de la película Brejões Connection, © World Adventure Society.']},
   {s:'rota-polar',dt:'2026-11-26T10',i:'6b086a89c8069d9e8b8e425a_rp-arctic-bay.jpg',p:'50% 50%',
    k:['Expedições · Ártico','Expeditions · Arctic','Expediciones · Ártico'],
    t:['Rota Polar: a Passagem Noroeste num catamarã sem motor','Rota Polar: the Northwest Passage in a catamaran with no engine','Rota Polar: el Paso del Noroeste en un catamarán sin motor'],
    d:['Beto Pandiani e Igor Bely atravessaram o Ártico canadense num barco aberto, movido a vento e a pedal. A WAS filmou a expedição.','Beto Pandiani and Igor Bely crossed the Canadian Arctic in an open boat powered by wind and pedals. WAS filmed the expedition.','Beto Pandiani e Igor Bely atravesaron el Ártico canadiense en un barco abierto, movido a viento y a pedal. La WAS filmó la expedición.'],
    c:['Foto: Igor Bely / Rota Polar.','Photo: Igor Bely / Rota Polar.','Foto: Igor Bely / Rota Polar.']},
   {s:'mundo-por-terra',dt:'2026-11-26T02',i:'6b100d3537690a2d1b2e01b3_mpt-r16-capa-home.jpg',p:'50% 25%',
    k:['Expedições de carro','Overland expeditions','Expediciones en coche'],
    t:['Mundo por Terra: duas voltas ao mundo num Land Rover','Mundo por Terra: twice around the world in a Land Rover','Mundo por Terra: dos vueltas al mundo en un Land Rover'],
    d:['A história de Roy Rudnick e Michelle Weiss, o casal catarinense que deu duas voltas ao mundo de carro e levou o Defender acima dos 70° norte.','The story of Roy Rudnick and Michelle Weiss, the couple from Santa Catarina, Brazil, who drove around the world twice and took their Defender above 70° north.','La historia de Roy Rudnick y Michelle Weiss, la pareja de Santa Catarina, Brasil, que dio dos vueltas al mundo en coche y llevó su Defender por encima de los 70° norte.'],
    c:['Foto: Roy Rudnick e Michelle Weiss / Mundo por Terra, uso autorizado.','Photo: Roy Rudnick and Michelle Weiss / Mundo por Terra, used with permission.','Foto: Roy Rudnick y Michelle Weiss / Mundo por Terra, uso autorizado.']},
   {s:'inuit',dt:'2026-11-26T02',i:'6b07932dc387e756c84ecb35_inu-hero.jpg',p:'50% 50%',
    k:['Povos do Ártico','Peoples of the Arctic','Pueblos del Ártico'],
    t:['Inuit: viver onde o mar congela','Inuit: living where the sea freezes','Inuit: vivir donde el mar se congela'],
    d:['Como os Inuit fizeram do Ártico a sua casa: história, caça, cultura, direitos e o gelo que está indo embora.','How the Inuit made the Arctic their home: history, hunting, culture, rights and the ice that is slipping away.','Cómo los inuit hicieron del Ártico su casa: historia, caza, cultura, derechos y el hielo que se va.'],
    c:['Foto: Edward S. Curtis, c. 1929, domínio público, via Wikimedia Commons.','Photo: Edward S. Curtis, c. 1929, public domain, via Wikimedia Commons.','Foto: Edward S. Curtis, c. 1929, dominio público, vía Wikimedia Commons.']},
   {s:'yellowstone',dt:'2026-11-26T01',i:'6b078d4eeadc3e66eef6c0e6_ysr-hero.jpg',p:'50% 50%',
    k:['Territórios de aventura · Estados Unidos','Adventure territories · United States','Territorios de aventura · Estados Unidos'],
    t:['Yellowstone: a vida sobre o supervulcão','Yellowstone: life on top of the supervolcano','Yellowstone: la vida sobre el supervolcán'],
    d:['O supervulcão, os gêiseres, os povos indígenas, a volta dos lobos e o primeiro parque nacional do mundo.','The supervolcano, the geysers, the Indigenous peoples, the return of the wolves and the world’s first national park.','El supervolcán, los géiseres, los pueblos indígenas, el regreso de los lobos y el primer parque nacional del mundo.'],
    c:['Foto: Jacob W. Frank, NPS, domínio público, via Wikimedia Commons.','Photo: Jacob W. Frank, NPS, public domain, via Wikimedia Commons.','Foto: Jacob W. Frank, NPS, dominio público, vía Wikimedia Commons.']},
   {s:'socotra',dt:'2026-11-25T21',i:'6b07573a9a1a121330fb7b24_socotra-hero.jpg',p:'50% 50%',
    k:['Ilhas e natureza · Iêmen','Islands and nature · Yemen','Islas y naturaleza · Yemen'],
    t:['Socotra: a ilha do sangue de dragão','Socotra: the dragon’s blood island','Socotra: la isla de la sangre de dragón'],
    d:['A ilha mais estranha do planeta: dragoeiros, árvores-garrafa e 2 mil anos de navegantes. Para ler de longe: os governos pedem para não viajar.','The strangest island on the planet: dragon’s blood trees, bottle trees and 2,000 years of seafarers. One to read from afar: governments say do not travel.','La isla más extraña del planeta: dragos, árboles botella y 2.000 años de navegantes. Para leer de lejos: los gobiernos piden no viajar.'],
    c:wc('Foto: Rod Waddington, CC BY-SA 2.0')},
   {s:'a-saga-da-navegacao-portuguesa',dt:'2026-11-25T16',i:'6b070ddde7e38fccca956312_nav-planisferio-cantino-1502.jpg',p:'50% 50%',
    k:['Oceanos e navegação','Oceans and navigation','Océanos y navegación'],
    t:['Além do Bojador: os portugueses que abriram os oceanos','Beyond Bojador: the Portuguese who opened the oceans','Más allá del Bojador: los portugueses que abrieron los océanos'],
    d:['Bartolomeu Dias, Vasco da Gama, Pedro Álvares Cabral e Fernão de Magalhães: a grande aventura oceânica dos séculos XV e XVI, com mapa das rotas.','Bartolomeu Dias, Vasco da Gama, Pedro Álvares Cabral and Ferdinand Magellan: the great ocean adventure of the 15th and 16th centuries, with a map of the routes.','Bartolomeu Dias, Vasco da Gama, Pedro Álvares Cabral y Fernando de Magallanes: la gran aventura oceánica de los siglos XV y XVI, con mapa de las rutas.'],
    c:['Planisfério de Cantino, 1502. Biblioteca Estense, Módena. Domínio público, via Wikimedia Commons.','Cantino planisphere, 1502. Biblioteca Estense, Modena. Public domain, via Wikimedia Commons.','Planisferio de Cantino, 1502. Biblioteca Estense, Módena. Dominio público, vía Wikimedia Commons.']},
   {s:'a-saga-da-aeropostale',dt:'2026-11-25T16',i:'6b0706c2b01087491bbe87f9_aero-cap-juby-raid-2019.jpg',p:'50% 50%',
    k:['Grandes exploradores · Aviação','Great explorers · Aviation','Grandes exploradores · Aviación'],
    t:['O correio tem de passar: a Aéropostale, do Saara aos Andes','The mail must go through: the Aéropostale, from the Sahara to the Andes','El correo tiene que pasar: la Aéropostale, del Sahara a los Andes'],
    d:['Da pista de Toulouse às dunas de Cap Juby, do Atlântico Sul aos ventos da Patagônia: a grande aventura dos pilotos que inventaram o correio aéreo intercontinental.','From the Toulouse airfield to the dunes of Cap Juby, from the South Atlantic to the winds of Patagonia: the great adventure of the pilots who invented intercontinental airmail.','De la pista de Toulouse a las dunas de Cabo Juby, del Atlántico Sur a los vientos de la Patagonia: la gran aventura de los pilotos que inventaron el correo aéreo intercontinental.'],
    c:wc('Foto: Timothée Audouin, CC BY-SA 4.0')}
  ];
  /* espanhol: "vía" */
  R.forEach(function(r){r.c[2]=r.c[2].replace(', via Wikimedia',', vía Wikimedia').replace('. Domínio público','. Dominio público');});

  /* FR (02/12/2026): textos em francês para as 20 reportagens; crédito FR derivado do PT quando não listado. */
  var FRX={"risco-calculado": ["Aventure · Monde", "Le risque calculé : comment décident les aventuriers", "Ce que disent les chiffres sur le risque en montagne, les six pièges de l’esprit, le calcul de Munter pour les avalanches et la leçon de Shackleton, Amundsen et Scott."], "previsao-do-tempo": ["Aventure · Monde", "C’est le temps qui commande : la prévision météo dans l’aventure, de FitzRoy au satellite", "De la tempête du Royal Charter au satellite : comment FitzRoy a créé la prévision météo, et comment lire aujourd’hui une prévision de montagne et une prévision marine."], "aventura-na-educacao": ["Éducation · Monde", "Hors de la classe : ce que l’aventure apprend aux enfants", "Du camp de Baden-Powell en 1907 aux écoles d’aventure d’aujourd’hui : ce que la science sait déjà de la nature, du risque et du jeu libre dans l’enfance."], "joias-vivas-da-costa-rica": ["Nature · Costa Rica", "Les joyaux vivants du Costa Rica", "Rainettes aux yeux rouges, dendrobates, grenouilles de verre, quetzals, toucans, aras, colibris et morphos : la science de la couleur dans la forêt costaricienne."], "castles": ["Histoire et paysage · Monde", "Murailles : mille ans de châteaux, de la falaise au désert", "30 châteaux et forteresses sur quatre continents, de Sigiriya à Neuschwanstein, choisis pour leur fusion avec le paysage, et les explorateurs qui y sont passés."], "morcegos": ["Nature · Monde", "Combien de chauves-souris compte le monde ?", "1 515 espèces, et ce n’est pas fini : évolution, écholocation en 3D, géantes et minuscules, vampires, et pourquoi nous avons besoin des chauves-souris."], "costa-rica": ["Histoire et nature · Costa Rica", "Costa Rica : le pont entre deux océans", "Entre les Caraïbes et le Pacifique : volcans, peuples autochtones, les routes de Colomb, Drake, Vancouver et Beebe, l’île Cocos, les naturalistes et le virage de la conservation."], "cambridge-bay": ["Pôles · Canada", "Cambridge Bay : le hameau inuit devenu base de la science arctique", "Au milieu du passage du Nord-Ouest, un hameau de 1 760 habitants garde 4 000 ans d’histoire, le navire d’Amundsen et l’une des stations de recherche les plus modernes de l’Arctique."], "antarctica": ["Pôles · Antarctique", "Antarctique : le continent qui n’appartient à personne", "De la découverte à l’âge héroïque, d’Amundsen et Scott à l’Endurance de Shackleton, de la vie sur la glace au traité qui a fait du continent une terre de science et de paix."], "incendios-do-pantanal-2020": ["Nature · Pantanal", "L’année où le Pantanal a brûlé", "En 2020, environ un quart du Pantanal brésilien a brûlé. La sécheresse, le feu, la faune, ceux qui ont combattu les flammes et le retour de la pluie."], "northwest-passage": ["Pôles · Arctique canadien", "Passage du Nord-Ouest : le raccourci de glace entre deux océans", "Quatre siècles de recherche d’une route à travers l’Arctique canadien, des Inuit et de Franklin à Amundsen et à la fonte des glaces."], "huni-kuin": ["Peuples · Acre, Brésil", "Huni Kuin : le vrai peuple du rio Jordão", "En 2015, l’équipe de Sobre as Asas, avec Alberto Andrich, a remonté le rio Jordão jusqu’au village de São Joaquim pour filmer les Huni Kuin et leur Livre de la guérison."], "pantanal": ["Territoires d’aventure · Pantanal", "Pantanal : le pouls des eaux", "La plus grande zone humide tropicale de la planète : histoire, nature, jaguars, feu et protection du Pantanal."], "o-salto": ["Expéditions · Svalbard", "O Salto : un kayak, un glacier et le 80e parallèle", "L’expédition au Svalbard qui a descendu en kayak une cascade de glace, avec les photos d’Alexandre Socci."], "northeast-greenland": ["Territoires d’aventure · Groenland", "Nord-est du Groenland : le parc au bout de la terre", "Le plus grand parc national du monde : 972 000 km² de glace, de fjords et d’histoire polaire, des premiers chasseurs à la patrouille Sirius."], "brejoes-connection": ["Expéditions · Grottes · Bahia, Brésil", "Brejões : la connexion sous la grotte", "En 2021, des plongeurs ont relié les deux parties de la Gruta dos Brejões, à Bahia, au Brésil, par un siphon de 463 mètres. Le récit et le film de la WAS Brejões Connection."], "rota-polar": ["Expéditions · Arctique", "Rota Polar : le passage du Nord-Ouest en catamaran sans moteur", "Beto Pandiani et Igor Bely ont traversé l’Arctique canadien sur un bateau ouvert, mû par le vent et les pédales. La WAS a filmé l’expédition."], "mundo-por-terra": ["Expéditions terrestres", "Mundo por Terra : deux tours du monde en Land Rover", "L’histoire de Roy Rudnick et Michelle Weiss, le couple de Santa Catarina, au Brésil, qui a fait deux fois le tour du monde en voiture et a mené son Defender au-delà du 70e parallèle nord."], "inuit": ["Peuples de l’Arctique", "Inuit : vivre là où la mer gèle", "Comment les Inuit ont fait de l’Arctique leur maison : histoire, chasse, culture, droits et la glace qui se dérobe."], "yellowstone": ["Territoires d’aventure · États-Unis", "Yellowstone : la vie sur le supervolcan", "Le supervolcan, les geysers, les peuples autochtones, le retour des loups et le premier parc national du monde."], "socotra": ["Îles et nature · Yémen", "Socotra : l’île du sang-dragon", "L’île la plus étrange de la planète : dragonniers, arbres-bouteilles et 2 000 ans de navigateurs. À lire de loin : les États demandent de ne pas y aller."], "a-saga-da-navegacao-portuguesa": ["Océans et navigation", "Au-delà du Bojador : les Portugais qui ouvrirent les océans", "Bartolomeu Dias, Vasco de Gama, Pedro Álvares Cabral et Fernand de Magellan : la grande aventure océanique des XVe et XVIe siècles, avec une carte des routes."], "a-saga-da-aeropostale": ["Grands explorateurs · Aviation", "Le courrier doit passer : l’Aéropostale, du Sahara aux Andes", "Du terrain de Toulouse aux dunes du cap Juby, de l’Atlantique Sud aux vents de Patagonie : la grande aventure des pilotes qui ont inventé la poste aérienne intercontinentale."]}, FRC={"pantanal": "Photo : Chuheng Xi, CC BY-SA 4.0, via Wikimedia Commons (recadrée).", "huni-kuin": "Image : Sobre as Asas, 2015 (Alberto Andrich et Max Fercondini).", "brejoes-connection": "Image du film Brejões Connection, © World Adventure Society.", "mundo-por-terra": "Photo : Roy Rudnick et Michelle Weiss / Mundo por Terra, utilisation autorisée.", "a-saga-da-navegacao-portuguesa": "Planisphère de Cantino, 1502. Biblioteca Estense, Modène. Domaine public, via Wikimedia Commons."};
  R.forEach(function(r){var f=FRX[r.s]||[r.k[1],r.t[1],r.d[1]];r.k[3]=f[0];r.t[3]=f[1];r.d[3]=f[2];r.c[3]=FRC[r.s]||String(r.c[0]).replace(/^Foto:\s*/,'Photo : ').replace(/^Imagem:\s*/,'Image : ').replace(/dom\u00ednio p\u00fablico/,'domaine public').replace(/Dom\u00ednio p\u00fablico/,'Domaine public').replace(/ e /g,' et ').replace(/uso autorizado/,'utilisation autoris\u00e9e');});
  var CSS='#faixa-reportagens .wrh-mais{max-width:var(--coluna-central,1440px);width:calc(100% - 8vw);margin:clamp(40px,4vw,64px) auto 0}'+
  '#faixa-reportagens .wrh-rot{font:400 12px/1.4 Lato,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#9aa3ad;padding-bottom:12px;border-bottom:1px solid #262d37}'+
  '#faixa-reportagens .wrh-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(18px,1.8vw,28px);margin-top:clamp(20px,2vw,28px)}'+
  '#faixa-reportagens .wrh-card{display:block;color:inherit;text-decoration:none}'+
  '#faixa-reportagens .wrh-card:focus-visible{outline:2px solid #fff;outline-offset:4px}'+
  '#faixa-reportagens .wrh-fig{margin:0;aspect-ratio:3/2;overflow:hidden;background:#11161d;border-bottom:3px solid #b90000}'+
  '#faixa-reportagens .wrh-fig img{display:block;width:100%;height:100%;max-width:none;object-fit:cover;transition:transform .5s ease}'+
  '#faixa-reportagens .wrh-txt{padding-top:14px}'+
  '#faixa-reportagens .wrh-k{font:400 12px/1.4 Lato,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#9aa3ad}'+
  '#faixa-reportagens .wrh-t{margin:8px 0 0;font:600 17px/1.3 Montserrat,sans-serif;color:#e6e6e6;text-transform:none;transition:color .2s}'+
  '#faixa-reportagens .wrh-d{margin:8px 0 0;font:300 15px/1.5 Lato,sans-serif;color:#9aa3ad;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}'+
  '#faixa-reportagens .wrh-c{margin-top:8px;font:400 11px/1.45 Lato,sans-serif;color:#6b747e}'+
  '@media (hover:hover){#faixa-reportagens .wrh-card:hover .wrh-t{color:#fff}#faixa-reportagens .wrh-card:hover .wrh-fig img{transform:scale(1.03)}}'+
  '@media (max-width:991px){#faixa-reportagens .wrh-grid{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:32px}}'+
  '@media (max-width:600px){#faixa-reportagens .wrh-grid{grid-template-columns:1fr;gap:0;margin-top:0}'+
   '#faixa-reportagens .wrh-card{display:grid;grid-template-columns:112px minmax(0,1fr);gap:14px;align-items:start;padding:16px 0;border-bottom:1px solid #262d37}'+
   '#faixa-reportagens .wrh-txt{padding-top:0}#faixa-reportagens .wrh-t{margin-top:4px;font-size:15px}#faixa-reportagens .wrh-d{display:none}#faixa-reportagens .wrh-c{display:none}}'+
  '@media (prefers-reduced-motion:reduce){#faixa-reportagens *{transition:none!important}}';

  function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
  function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
  function href(r){return (L?'/'+LG:'')+'/mundo-was/'+r.s}

  function run(){
    var box=document.getElementById('materias-home'); if(!box||document.getElementById('faixa-reportagens')) return;
    var pool=R.slice();
    if(SORTEIO_ENTRE>0) pool=pool.sort(function(a,b){return a.dt<b.dt?1:-1}).slice(0,SORTEIO_ENTRE);
    shuffle(pool);
    var capa=pool[0], abaixo=pool.slice(1,1+ABAIXO);
    var st=document.createElement('style'); st.id='was-reportagens-home-css'; st.textContent=CSS; document.head.appendChild(st);
    var f=document.createElement('div'); f.className='home-materia-faixa'; f.id='faixa-reportagens'; f.setAttribute('data-capa','reportagens-sorteio');
    var h='<section class="capa-hero" id="capa-reportagem-sorteada" data-reportagem="'+capa.s+'">'+
      '<div class="capa-mosaico capa-unica"><div class="capa-tile capa-tile-grande capa-unica">'+
      '<a href="'+href(capa)+'" tabindex="-1" aria-hidden="true" style="display:block;width:100%;height:100%"><img class="capa-img capa-unica" src="'+LV(capa.i,(window.innerWidth*(window.devicePixelRatio||1)>1300)?1600:1080)+'" alt="'+esc(capa.t[L])+'" style="object-position:'+capa.p+'" fetchpriority="high"></a></div></div>'+
      '<div class="capa-texto capa-unica"><div class="capa-kicker">'+esc(T.gr+' · '+capa.k[L])+'</div>'+
      '<h2 class="capa-titulo">'+esc(capa.t[L])+'</h2><p class="capa-lead">'+esc(capa.d[L])+'</p>'+
      '<a class="dw-btn" href="'+href(capa)+'">'+esc(T.btn)+'</a></div>'+
      '<div class="capa-cred capa-unica">'+esc(capa.c[L])+'</div></section>';
    if(abaixo.length){
      h+='<div class="wrh-mais"><div class="wrh-rot">'+esc(T.mais)+'</div><div class="wrh-grid">';
      abaixo.forEach(function(r){
        h+='<a class="wrh-card" href="'+href(r)+'" data-reportagem="'+r.s+'"><figure class="wrh-fig"><img src="'+LV(r.i,800)+'" alt="" loading="lazy" style="object-position:'+r.p+'"></figure>'+
           '<div class="wrh-txt"><div class="wrh-k">'+esc(r.k[L])+'</div><h3 class="wrh-t">'+esc(r.t[L])+'</h3><p class="wrh-d">'+esc(r.d[L])+'</p><div class="wrh-c">'+esc(r.c[L])+'</div></div></a>';
      });
      h+='</div></div>';
    }
    f.innerHTML=h;
    box.insertBefore(f,box.firstChild);
    /* sem repetição: faixas das vagas fixa/segunda e faixas que levam a reportagens já mostradas vão para a reserva oculta */
    var park=document.getElementById('rodizio-reserva');
    if(!park){park=document.createElement('div');park.id='rodizio-reserva';park.style.display='none';box.parentNode.insertBefore(park,box.nextSibling);}
    var shown=[capa].concat(abaixo).map(function(r){return '/mundo-was/'+r.s});
    [].slice.call(box.children).forEach(function(b){
      var n=b.getAttribute('data-capa'); if(!n||b===f) return;
      var tira=TIRAR.indexOf(n)>=0;
      if(!tira) [].forEach.call(b.querySelectorAll('a[href]'),function(a){var u=(a.getAttribute('href')||'').replace(/^\/(en|es|fr)(?=\/)/,'').replace(/\/$/,''); if(shown.indexOf(u)>=0) tira=true;});
      if(tira) park.appendChild(b);
    });
    var de=document.documentElement;
    de.setAttribute('data-reportagens',[capa].concat(abaixo).map(function(r){return r.s}).join(','));
    var o=[].map.call(box.children,function(el){return el.getAttribute('data-capa')||el.id}).join(',');
    de.setAttribute('data-rodizio',o);
  }
  try{ if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',run); else run(); }
  catch(e){ if(window.console) console.warn('wasreportagenshome',e); }
})();
