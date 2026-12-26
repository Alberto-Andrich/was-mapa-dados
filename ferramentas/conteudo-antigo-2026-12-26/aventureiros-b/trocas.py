"""Trocas do lote 11. Cada mudança: (motivo com link, {lingua: (antes, depois)}). Texto do campo "corpo"."""
EXW = '[ExplorersWeb](https://explorersweb.com/catamaran-journey-through-northwest-passage-ends-just-400km-short/)'
NW = 'A viagem parou em Arctic Bay, a menos de 400 km do fim da passagem (' + EXW + '). Decisão do Alberto de 14/12, 14h40: "navegou pela Passagem Noroeste até Arctic Bay"'
SST = '[The Southern Star, 7/7/2015](https://www.southernstar.ie/news/bandon-woman-skis-across-greenlands-570km-ice-cap-4094150)'
TJ = '[TheJournal.ie, 14/1/2016](https://thejournal.ie/mike-oshea-shackleton-expedition-2546173-Jan2016)'
T = {}
T['al-andrich'] = [
('O mapa da página não tem nenhum ponto na Patagônia: o mais ao sul é Mendoza e Aconcágua (conferido em `v1/mini/mini-mapa-v142.js`)', {
 'pt': ("Do Ártico canadense à Patagônia, passando", "Do Ártico canadense ao Aconcágua, passando"),
 'en': ("From the Canadian Arctic to Patagonia, by way", "From the Canadian Arctic to Aconcagua, by way"),
 'es': ("Del Ártico canadiense a la Patagonia, pasando", "Del Ártico canadiense al Aconcagua, pasando"),
 'fr': ("De l’Arctique canadien à la Patagonie, en passant", "De l’Arctique canadien à l’Aconcagua, en passant")}),
('Inglês: "the The" no texto alternativo da foto', {
 'en': ("from the The hidden beauty of nature gallery", "from the gallery The hidden beauty of nature")}),
]
T['alexandre-socci'] = [
('Francês dizia o contrário: "a câmera nunca foi nada além de ferramenta de trabalho"', {
 'fr': ("L’appareil photo n’a jamais été qu’un outil de travail.", "L’appareil photo n’a jamais été seulement un outil de travail.")}),
('A expedição foi em 2022; o filme é de 2023 ([Pragda](https://pragda.docuseek2.com/pr-polarr)), como já diz o perfil do Alberto', {
 'pt': ("Rota Polar</em> (2022)", "Rota Polar</em> (2023)"), 'en': ("Rota Polar</em> (2022)", "Rota Polar</em> (2023)"),
 'es': ("Rota Polar</em> (2022)", "Rota Polar</em> (2023)"), 'fr': ("Rota Polar</em> (2022)", "Rota Polar</em> (2023)")}),
('Segurança: frase curta, tirada do aviso da WAS já aprovado para "Caiaque vs Lava" (26/12, 13h13). Fonte aberta: [USGS, 28/7/2016](https://www.usgs.gov/news/volcano-watch-beware-perilous-beauty-lava-entering-ocean)', {
 'pt': ("a lava do Kilauea encontrava o mar. A imagem", "a lava do Kilauea encontrava o mar. Não repita: a lava que entra no mar solta vapor ácido e pode causar explosões. A imagem"),
 'en': ("Kilauea’s lava met the sea. The image", "Kilauea’s lava met the sea. Do not try this: lava entering the ocean gives off acidic steam and can cause explosions. The image"),
 'es': ("la lava del Kilauea llegaba al mar. La imagen", "la lava del Kilauea llegaba al mar. No lo repitas: la lava que entra en el mar desprende vapor ácido y puede causar explosiones. La imagen"),
 'fr': ("la lave du Kīlauea rejoignait la mer. L’image", "la lave du Kīlauea rejoignait la mer. À ne pas imiter : la lave qui entre dans la mer dégage une vapeur acide et peut provoquer des explosions. L’image")}),
('O português diz "tubarões-martelo"; inglês e francês davam uma espécie que ele não citou', {
 'en': ("as well as great hammerheads and wild dolphins", "as well as hammerhead sharks and wild dolphins"),
 'fr': ("ainsi que des grands requins-marteaux et des dauphins", "ainsi que des requins-marteaux et des dauphins")}),
('Caverna não é mar: "submersa", como no resto da página', {
 'es': ("los espeleobuzos de la conexión submarina entre", "los espeleobuzos de la conexión sumergida entre"),
 'fr': ("les plongeurs spéléo de la jonction sous-marine entre", "les plongeurs spéléo de la jonction immergée entre")}),
('Idem, no cartão da reportagem', {
 'fr': ("Le film de la jonction sous-marine, réalisé", "Le film de la jonction immergée, réalisé")}),
('Idem, na linha do tempo', {
 'es': ("Acompaña la conexión submarina de", "Acompaña la conexión sumergida de"),
 'fr': ("Suit la jonction sous-marine de", "Suit la jonction immergée de")}),
('Fonte da frase de segurança', {
 'pt': ("Turismo Bonito MS (2026);", "Turismo Bonito MS (2026); USGS (28/07/2016, sobre lava no mar);"),
 'en': ("Turismo Bonito MS (2026);", "Turismo Bonito MS (2026); USGS (28 Jul 2016, on lava entering the ocean);"),
 'es': ("Turismo Bonito MS (2026);", "Turismo Bonito MS (2026); USGS (28/07/2016, sobre la lava en el mar);"),
 'fr': ("Turismo Bonito MS (2026) ;", "Turismo Bonito MS (2026) ; USGS (28 juillet 2016, sur la lave dans la mer) ;")}),
]
T['beto-pandiani'] = [
(NW + '. Estava registrada como "a fazer" e a cópia de 24/12 ainda traz "cruzou"', {
 'pt': ("em 2022, cruzou com Igor Bely a Passagem Noroeste, no Ártico canadense.", "em 2022, navegou com Igor Bely pela Passagem Noroeste até Arctic Bay, no Ártico canadense."),
 'en': ("in 2022, sailed the Northwest Passage in the Canadian Arctic with Igor Bely.", "in 2022, sailed through the Northwest Passage as far as Arctic Bay, in the Canadian Arctic, with Igor Bely."),
 'es': ("en 2022, cruzó con Igor Bely el Paso del Noroeste, en el Ártico canadiense.", "en 2022, navegó con Igor Bely por el Paso del Noroeste hasta Arctic Bay, en el Ártico canadiense."),
 'fr': ("en 2022, franchi avec Igor Bely le passage du Nord-Ouest, dans l’Arctique canadien.", "en 2022, navigué avec Igor Bely dans le passage du Nord-Ouest jusqu’à Arctic Bay, dans l’Arctique canadien.")}),
('A conta de 3.100 km é da expedição; a ' + EXW + ' fala em 2.500 km', {
 'pt': ("depois de cerca de 3.100 quilômetros pela Passagem Noroeste, sem barco de apoio.", "depois de cerca de 3.100 quilômetros pela Passagem Noroeste, segundo a expedição, sem barco de apoio."),
 'en': ("after about 3,100 kilometres through the Northwest Passage, with no support boat.", "after about 3,100 kilometres through the Northwest Passage, by the expedition’s own count, with no support boat."),
 'es': ("tras unos 3.100 kilómetros por el Paso del Noroeste, sin barco de apoyo.", "tras unos 3.100 kilómetros por el Paso del Noroeste, según la expedición, sin barco de apoyo."),
 'fr': ("après environ 3 100 kilomètres dans le passage du Nord-Ouest, sans bateau d’assistance.", "après environ 3 100 kilomètres dans le passage du Nord-Ouest, selon l’expédition, sans bateau d’assistance.")}),
('Mesma correção, onde fala do filme', {
 'pt': ("mostra a travessia da Passagem Noroeste e as mudanças", "mostra a viagem pela Passagem Noroeste e as mudanças"),
 'en': ("shows the Northwest Passage crossing and the changing", "shows the voyage through the Northwest Passage and the changing"),
 'es': ("muestra la travesía del Paso del Noroeste y los cambios", "muestra el viaje por el Paso del Noroeste y los cambios"),
 'fr': ("montre la traversée du passage du Nord-Ouest et les changements", "montre le voyage dans le passage du Nord-Ouest et les changements")}),
('O filme é de 2023: ficou pronto em julho ([FilmFreeway](https://filmfreeway.com/PolarRoute)) e passou em BH em [11/10/2023](https://www.em.com.br/app/noticia/cultura/2023/10/10/interna_cultura,1574167/documentario-sobre-travessia-maritima-tem-sessao-gratuita-e-comentada-em-bh.shtml). Em março de 2025 o que houve foi a divulgação do vídeo no YouTube ([Catsailing News, 13/3/2025](https://www.catsailingnews.com/?p=51302))', {
 'pt': ("Lançamento do documentário <em>Rota Polar</em>.", "O documentário <em>Rota Polar</em>, de 2023, é divulgado no YouTube."),
 'en': ("Release of the documentary <em>Rota Polar</em>.", "The documentary <em>Rota Polar</em>, from 2023, is shared on YouTube."),
 'es': ("Estreno del documental <em>Rota Polar</em>.", "El documental <em>Rota Polar</em>, de 2023, se difunde en YouTube."),
 'fr': ("Sortie du documentaire <em>Rota Polar</em>.", "Le documentaire <em>Rota Polar</em>, de 2023, est diffusé sur YouTube.")}),
('Francês: faltava dizer que a frase é tradução, como nas outras línguas', {
 'fr': ("au magazine ISTOÉ, en 2022", "au magazine ISTOÉ, en 2022 (traduction de la WAS)")}),
('Idem, na segunda frase dele', {
 'fr': ("dans le magazine UNQUIET, en 2022", "dans le magazine UNQUIET, en 2022 (traduction de la WAS)")}),
('Descrição nos dados estruturados, igual à nova descrição de busca', {
 'pt': ("o Pacífico, o Atlântico e a Passagem Noroeste em catamarãs sem cabine. Rotas, mapas e linha do tempo.", "o Pacífico e o Atlântico e navegou pela Passagem Noroeste em catamarãs sem cabine. Rotas e mapas."),
 'en': ("the Pacific, the Atlantic and the Northwest Passage in cabinless catamarans. Routes, maps and timeline.", "the Pacific and the Atlantic and sailed the Northwest Passage to Arctic Bay in cabinless catamarans. With maps."),
 'es': ("el Pacífico, el Atlántico y el Paso del Noroeste en catamaranes sin cabina. Rutas, mapas y cronología.", "el Pacífico y el Atlántico y navegó por el Paso del Noroeste en catamaranes sin cabina. Rutas y mapas."),
 'fr': ("le Pacifique, l’Atlantique et le passage du Nord-Ouest en catamarans sans cabine. Routes, cartes et chronologie.", "le Pacifique et l’Atlantique, et navigué dans le passage du Nord-Ouest en catamarans sans cabine.")}),
]
T['igor-bely'] = [
('A conta de 20 expedições é de 2008, ano em que ele fez 25 (a ficha diz 1983): "antes dos 25" não se prova', {
 'pt': ("Antes dos 25 anos já tinha mais", "Até 2008, ano em que fez 25 anos, já tinha mais"),
 'en': ("Before he was 25 he already had more", "By 2008, the year he turned 25, he already had more"),
 'es': ("Antes de los 25 años ya sumaba más", "Hasta 2008, año en que cumplió 25, ya sumaba más"),
 'fr': ("Avant 25 ans, il comptait déjà plus", "En 2008, l’année de ses 25 ans, il comptait déjà plus")}),
(NW + '. Aqui, a mesma correção no perfil do parceiro', {
 'pt': ("em 2022, a Passagem Noroeste, no Ártico canadense.", "em 2022, a Passagem Noroeste até Arctic Bay, no Ártico canadense."),
 'en': ("in 2022, the Northwest Passage in the Canadian Arctic.", "in 2022, the Northwest Passage as far as Arctic Bay, in the Canadian Arctic."),
 'es': ("en 2022, el Paso del Noroeste, en el Ártico canadiense.", "en 2022, el Paso del Noroeste hasta Arctic Bay, en el Ártico canadiense."),
 'fr': ("en 2022, le passage du Nord-Ouest, dans l’Arctique canadien.", "en 2022, le passage du Nord-Ouest jusqu’à Arctic Bay, dans l’Arctique canadien.")}),
('A ficha dizia "cerca de 300 mil" e o texto "passava de 300 mil em 2023"', {
 'pt': ("Cerca de 300 mil milhas navegadas", "Mais de 300 mil milhas navegadas até 2023"),
 'en': ("About 300,000 miles sailed", "More than 300,000 miles sailed by 2023"),
 'es': ("Unas 300.000 millas navegadas", "Más de 300.000 millas navegadas hasta 2023"),
 'fr': ("Environ 300 000 milles parcourus", "Plus de 300 000 milles parcourus jusqu’en 2023")}),
('Número sem registro independente: o texto passa a dizer de onde vem', {
 'pt': ("Em 2008 somava mais", "Em 2008, segundo o material de imprensa da Travessia do Pacífico, somava mais"),
 'en': ("By 2008 he had sailed more than 200,000 miles, almost 400,000 kilometres, and made", "By 2008, according to the Pacific Crossing press material, he had sailed more than 200,000 miles, almost 400,000 kilometres, and made"),
 'es': ("En 2008 sumaba más", "En 2008, según el material de prensa de la Travesía del Pacífico, sumaba más"),
 'fr': ("En 2008, il totalisait plus", "En 2008, selon le dossier de presse de la Travessia do Pacífico, il totalisait plus")}),
('Idem, para 2023', {
 'pt': ("Em 2023 a conta passava", "Em 2023, segundo o ABC Repórter, a conta passava"),
 'en': ("By 2023 the count was over", "By 2023, according to ABC Repórter, the count was over"),
 'es': ("En 2023 la cuenta pasaba", "En 2023, según el ABC Repórter, la cuenta pasaba"),
 'fr': ("En 2023, le compteur dépassait", "En 2023, selon ABC Repórter, le compteur dépassait")}),
('Espanhol: "la pareja" parece casal', {
 'es': ("el primer viaje de la pareja sin ninguna tierra", "el primer viaje del dúo sin ninguna tierra")}),
('A conta de 3.100 km é da expedição; a ' + EXW + ' fala em 2.500 km', {
 'pt': ("depois de cerca de 3.100 quilômetros pela Passagem Noroeste, sem barco de apoio.", "depois de cerca de 3.100 quilômetros pela Passagem Noroeste, segundo a expedição, sem barco de apoio."),
 'en': ("after about 3,100 kilometres through the Northwest Passage, with no support boat.", "after about 3,100 kilometres through the Northwest Passage, by the expedition’s own count, with no support boat."),
 'es': ("tras unos 3.100 kilómetros por el Paso del Noroeste, sin barco de apoyo.", "tras unos 3.100 kilómetros por el Paso del Noroeste, según la expedición, sin barco de apoyo."),
 'fr': ("après environ 3 100 kilomètres dans le passage du Nord-Ouest, sans bateau d’assistance.", "après environ 3 100 kilomètres dans le passage du Nord-Ouest, selon l’expédition, sans bateau d’assistance.")}),
('A viagem parou em Arctic Bay: "viagem", como no perfil do Beto (segunda leitura: antes só o inglês mudava)', {
 'pt': ("completo sobre a travessia de Igor e Beto pela Passagem Noroeste", "completo sobre a viagem de Igor e Beto pela Passagem Noroeste"),
 'en': ("about Igor and Beto’s crossing of the Northwest Passage", "about Igor and Beto’s voyage through the Northwest Passage"),
 'es': ("completo sobre la travesía de Igor y Beto por el Paso del Noroeste", "completo sobre el viaje de Igor y Beto por el Paso del Noroeste"),
 'fr': ("complet sur la traversée d’Igor et Beto par le passage du Nord-Ouest", "complet sur le voyage d’Igor et Beto dans le passage du Nord-Ouest")}),
('O endereço nos dados estruturados era o antigo, com "belly"; o certo desde 15/12 é igor-bely', {
 'pt': ("exploradores/igor-belly", "exploradores/igor-bely"), 'en': ("exploradores/igor-belly", "exploradores/igor-bely"),
 'es': ("exploradores/igor-belly", "exploradores/igor-bely"), 'fr': ("exploradores/igor-belly", "exploradores/igor-bely")}),
('Descrição nos dados estruturados, com a mesma correção', {
 'pt': ("e cruzou com Beto Pandiani o Pacífico, o Atlântico e a Passagem Noroeste.", "e, com Beto Pandiani, cruzou o Pacífico e o Atlântico e navegou pela Passagem Noroeste."),
 'en': ("and crossed the Pacific, the Atlantic and the Northwest Passage with Beto Pandiani.", "and, with Beto Pandiani, crossed the Pacific and the Atlantic and sailed the Northwest Passage to Arctic Bay."),
 'es': ("y cruzó con Beto Pandiani el Pacífico, el Atlántico y el Paso del Noroeste.", "y, con Beto Pandiani, cruzó el Pacífico y el Atlántico y navegó por el Paso del Noroeste."),
 'fr': ("et traversé avec Beto Pandiani le Pacifique, l’Atlantique et le passage du Nord-Ouest.", "et, avec Beto Pandiani, traversé le Pacifique et l’Atlantique et navigué dans le passage du Nord-Ouest.")}),
]
T['gustavo-ziller'] = [
('Espanhol: "el primer minero" quer dizer "o primeiro trabalhador de mina"', {
 'es': ("el primer minero en la cima del mundo, según la prensa de Minas Gerais", "el primer montañista de Minas Gerais en la cima del mundo, según la prensa de ese estado")}),
('Dados estruturados: "Brasil" em português nas versões inglesa e francesa', {
 'en': ("Belo Horizonte, Minas Gerais, Brasil", "Belo Horizonte, Minas Gerais, Brazil"),
 'fr': ("Belo Horizonte, Minas Gerais, Brasil", "Belo Horizonte, Minas Gerais, Brésil")}),
]
T['mike-oshea'] = [
('Ele cruzou de esqui, com trenós de cães: ' + SST, {
 'pt': ("cruzou a Groenlândia de trenó e foi", "cruzou a Groenlândia com esquis e trenós de cães e foi"),
 'en': ("crossed Greenland by dog sled and was", "crossed Greenland on skis with dog sleds and was"),
 'es': ("atravesó Groenlandia en trineo de perros y fue", "atravesó Groenlandia con esquís y trineos de perros y fue"),
 'fr': ("franchi le Groenland en traîneau et a été", "franchi le Groenland à ski, avec des traîneaux à chiens, et a été")}),
('Quem chegou ao cume do Ama Dablam em 1991 foi só Mick Murphy: [Pat Falvey, da mesma expedição](https://patfalvey.com/picture-gallery-accidental-rebel/), [Wikipedia](https://en.wikipedia.org/wiki/Mike_O%27Shea_(adventurer))', {
 'pt': ("uma das montanhas mais bonitas do Himalaia. Em 1993", "uma das montanhas mais bonitas do Himalaia. Quem chegou ao cume foi um colega de equipe, Mick Murphy. Em 1993"),
 'en': ("one of the most beautiful mountains in the Himalaya. In 1993", "one of the most beautiful mountains in the Himalaya. It was a teammate, Mick Murphy, who reached the summit. In 1993"),
 'es': ("una de las montañas más bellas del Himalaya. En 1993", "una de las montañas más bellas del Himalaya. Quien llegó a la cumbre fue un compañero de equipo, Mick Murphy. En 1993"),
 'fr': ("l’une des plus belles montagnes de l’Himalaya. En 1993", "l’une des plus belles montagnes de l’Himalaya. C’est un coéquipier, Mick Murphy, qui atteint le sommet. En 1993")}),
('A legenda dizia que ele escalou o Ama Dablam; pelas mesmas fontes, não chegou ao cume', {
 'pt': ("Ama Dablam, no Nepal, escalado por Mike O’Shea numa expedição irlandesa em 1991.", "Ama Dablam, no Nepal, destino da expedição irlandesa de 1991 com Mike O’Shea na equipe."),
 'en': ("Ama Dablam, Nepal, climbed by Mike O’Shea on an Irish expedition in 1991.", "Ama Dablam, Nepal, the goal of the 1991 Irish expedition with Mike O’Shea on the team."),
 'es': ("Ama Dablam, en Nepal, escalado por Mike O’Shea en una expedición irlandesa en 1991.", "Ama Dablam, en Nepal, destino de la expedición irlandesa de 1991 con Mike O’Shea en el equipo."),
 'fr': ("L’Ama Dablam, au Népal, gravi par Mike O’Shea lors d’une expédition irlandaise en 1991.", "L’Ama Dablam, au Népal, but de l’expédition irlandaise de 1991 avec Mike O’Shea dans l’équipe.")}),
('Inglês: a frase estava quebrada ("climbed ... as well as seasons")', {
 'en': ("Mount Kenya and Kilimanjaro, as well as seasons in the Alps.", "Mount Kenya and Kilimanjaro, and spent several seasons in the Alps.")}),
('O voo foi de 18 a 21 de maio; junho é a data da notícia ([Joe.ie, 4/6/2014](https://www.joe.ie/sport/video-watch-as-an-irishman-flies-the-length-of-ireland-using-a-paraglider-435591)). O ponto mais ao sul é Brow Head; Mizen Head é o mais a sudoeste ([The Irish Times](https://www.irishtimes.com/life-and-style/travel/walk-for-the-weekend-brow-head-mizen-head-co-cork-1.4089826))', {
 'pt': ("Em junho de 2014 fez o primeiro voo de paramotor de Mizen Head, o ponto mais ao sul da Irlanda, a Malin Head, o mais ao norte:", "Em maio de 2014 fez o primeiro voo de paramotor de Mizen Head, no extremo sudoeste da Irlanda, a Malin Head, no extremo norte:"),
 'en': ("In June 2014 he made the first paramotor flight from Mizen Head, Ireland’s most southerly point, to Malin Head, its most northerly:", "In May 2014 he made the first paramotor flight from Mizen Head, in the far southwest of Ireland, to Malin Head, in the far north:"),
 'es': ("En junio de 2014 hizo el primer vuelo en paramotor de Mizen Head, el punto más al sur de Irlanda, a Malin Head, el más al norte:", "En mayo de 2014 hizo el primer vuelo en paramotor de Mizen Head, en el extremo suroeste de Irlanda, a Malin Head, en el extremo norte:"),
 'fr': ("En juin 2014, il réalise le premier vol en paramoteur de Mizen Head, le point le plus au sud de l’Irlande, à Malin Head, le plus au nord :", "En mai 2014, il réalise le premier vol en paramoteur de Mizen Head, à l’extrême sud-ouest de l’Irlande, à Malin Head, à l’extrême nord :")}),
('Groenlândia: o que o texto dava era o plano de antes da partida ([Irish Examiner, 4/5/2015](https://www.irishexaminer.com/news/arid-20328587.html)); entra o que foi feito (' + SST + '). O tamanho da equipe sai: um jornal diz seis, o outro oito', {
 'pt': ("da Groenlândia de trenó puxado por cães, cerca de 575 km, numa equipe de seis.", "da Groenlândia com esquis e trenós de cães, cerca de 570 km em 24 dias."),
 'en': ("the Greenland ice cap by dog sled, about 575 km, in a team of six.", "the Greenland ice cap on skis with dog sleds, about 570 km in 24 days."),
 'es': ("de Groenlandia en trineo de perros, unos 575 km, en un equipo de seis.", "de Groenlandia con esquís y trineos de perros, unos 570 km en 24 días."),
 'fr': ("du Groenland en traîneau à chiens, environ 575 km, au sein d’une équipe de six.", "du Groenland à ski, avec des traîneaux à chiens, environ 570 km en 24 jours.")}),
('Saíram em meados de novembro e no Natal já tinham voltado; janeiro é a data da notícia: ' + TJ, {
 'pt': ("Entre novembro de 2015 e janeiro de 2016, Mike navegou", "No fim de 2015, Mike navegou"),
 'en': ("Between November 2015 and January 2016 Mike sailed", "In late 2015 Mike sailed"),
 'es': ("Entre noviembre de 2015 y enero de 2016, Mike navegó", "A fines de 2015, Mike navegó"),
 'fr': ("Entre novembre 2015 et janvier 2016, Mike navigue", "Fin 2015, Mike navigue")}),
('Idem, na legenda', {
 'pt': ("fim da travessia de 2015–2016.", "fim da travessia de 2015."),
 'en': ("the end of the 2015–2016 crossing.", "the end of the 2015 crossing."),
 'es': ("final de la travesía de 2015–2016.", "final de la travesía de 2015."),
 'fr': ("fin de la traversée de 2015-2016.", "fin de la traversée de 2015.")}),
('Idem, na linha do tempo', {
 'pt': (">2015–2016<", ">Fim de 2015<"), 'en': (">2015–2016<", ">Late 2015<"),
 'es': (">2015–2016<", ">Fines de 2015<"), 'fr': (">2015–2016<", ">Fin 2015<")}),
('Groenlândia, no cartão do destino', {
 'pt': ("na ilha que Mike cruzou de trenó.", "na ilha que Mike cruzou com esquis e trenós de cães."),
 'en': ("on the island Mike crossed by dog sled.", "on the island Mike crossed on skis with dog sleds."),
 'es': ("en la isla que Mike cruzó en trineo.", "en la isla que Mike cruzó con esquís y trineos de perros."),
 'fr': ("sur l’île que Mike a traversée en traîneau.", "sur l’île que Mike a traversée à ski, avec des traîneaux à chiens.")}),
('Groenlândia, na linha do tempo', {
 'pt': ("Cruza a Groenlândia de trenó de cães;", "Cruza a Groenlândia com esquis e trenós de cães;"),
 'en': ("Crosses Greenland by dog sled;", "Crosses Greenland on skis with dog sleds;"),
 'es': ("Cruza Groenlandia en trineo de perros;", "Cruza Groenlandia con esquís y trineos de perros;"),
 'fr': ("Traverse le Groenland en traîneau à chiens ;", "Traverse le Groenland à ski, avec des traîneaux à chiens ;")}),
('Fontes novas', {
 'pt': ("Outsider.ie (2018).", "Outsider.ie (2018); Joe.ie (junho de 2014); The Southern Star (julho de 2015); Pat Falvey (sobre o Ama Dablam em 1991)."),
 'en': ("Outsider.ie (2018).", "Outsider.ie (2018); Joe.ie (June 2014); The Southern Star (July 2015); Pat Falvey (on Ama Dablam in 1991)."),
 'es': ("Outsider.ie (2018).", "Outsider.ie (2018); Joe.ie (junio de 2014); The Southern Star (julio de 2015); Pat Falvey (sobre el Ama Dablam en 1991)."),
 'fr': ("Outsider.ie (2018).", "Outsider.ie (2018) ; Joe.ie (juin 2014) ; The Southern Star (juillet 2015) ; Pat Falvey (sur l’Ama Dablam en 1991).")}),
]
SEO = {
'beto-pandiani': {'pt': T['beto-pandiani'][-1][1]['pt'], 'en': T['beto-pandiani'][-1][1]['en'], 'es': T['beto-pandiani'][-1][1]['es'],
 'fr': ("le Pacifique, l’Atlantique et le passage du Nord-Ouest en catamarans sans cabine. Routes et cartes.", "le Pacifique et l’Atlantique, et navigué dans le passage du Nord-Ouest en catamarans sans cabine.")},
'igor-bely': {
 'pt': ("Nascido num veleiro na Ilha da Reunião, Igor Bely fez mais de 20 expedições polares e cruzou com Beto Pandiani o Pacífico, o Atlântico e a Passagem Noroeste.", "Nascido num veleiro, Igor Bely fez mais de 20 expedições polares. Com Beto Pandiani, cruzou o Pacífico e o Atlântico e navegou pela Passagem Noroeste."),
 'en': ("Born on a sailboat on Réunion, Igor Bely made more than 20 polar expeditions and crossed the Pacific, the Atlantic and the Northwest Passage with Beto Pandiani.", "Born on a sailboat, Igor Bely made more than 20 polar expeditions. With Beto Pandiani he crossed two oceans and sailed the Northwest Passage to Arctic Bay."),
 'es': ("Nacido en un velero en la Reunión, Igor Bely hizo más de 20 expediciones polares y cruzó con Beto Pandiani el Pacífico, el Atlántico y el Paso del Noroeste.", "Nacido en un velero, Igor Bely hizo más de 20 expediciones polares. Con Beto Pandiani cruzó el Pacífico y el Atlántico y navegó por el Paso del Noroeste."),
 'fr': ("Né sur un voilier à La Réunion, Igor Bely a mené plus de 20 expéditions polaires et traversé avec Beto Pandiani le Pacifique, l’Atlantique et le Nord-Ouest.", "Né sur un voilier, Igor Bely a mené plus de 20 expéditions polaires. Avec Beto Pandiani, il a traversé deux océans et navigué dans le passage du Nord-Ouest.")},
}
# Segunda leitura (26/12/2026): resumo do cartão, lido no backup do teste
RESUMO = {'mike-oshea': {
 'pt': ("atravessou a Groenlândia de trenó e voou", "atravessou a Groenlândia com esquis e trenós de cães e voou"),
 'en': ("Greenland by dog sled and flew", "Greenland on skis with dog sleds and flew"),
 'es': ("atravesó Groenlandia en trineo y voló", "atravesó Groenlandia con esquís y trineos de perros y voló"),
 'fr': ("franchi le Groenland en traîneau et survolé", "franchi le Groenland à ski avec des chiens de traîneau et survolé")}}
