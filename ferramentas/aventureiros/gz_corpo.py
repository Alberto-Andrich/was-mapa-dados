"""Perfil de Gustavo Ziller (aventureiro WAS), 14/12/2026: novo corpo nas 4 línguas a partir do dossiê editorial
(WAS_Gustavo_Ziller_Dossie_Perfil_e_Prompt.pdf) e da checagem de fontes. Mantém classes, IDs, fotos, cards e o mapa
do corpo anterior (backup-webflow/gustavo-ziller-2026-12-14/item-antes.json). Saída: /tmp/gz-novo.json"""
import json, re
FR = json.load(open('/tmp/gz-frag.json'))
T = {}
T['pt'] = dict(
 sub='Empreendedor que virou montanhista e levou as maiores montanhas do mundo para a TV',
 kick='Aventureiros WAS · Montanhas',
 lead='Gustavo Ziller construiu carreira na comunicação e na tecnologia, em Belo Horizonte, até decidir rever o próprio ritmo de vida. Foi buscar outro caminho nas montanhas: criou a série 7 Cumes para tentar subir a montanha mais alta de cada continente e, em 23 de maio de 2021, chegou ao cume do Everest, o primeiro mineiro no topo do mundo, segundo a imprensa de Minas.',
 facts=[('Nome','Gustavo Ziller'),('Origem','Belo Horizonte (MG)'),('Ofício','Montanhista, empreendedor, escritor e apresentador'),('Na TV','7 Cumes (desde 2015) e Viver pra Valer (desde 2024)'),('Everest','Cume em 23 de maio de 2021'),('Livros','Escalando Sonhos, Aconcágua, Kilimanjaro e Escalando sonhos: o que senti no topo do mundo')],
 nav=[('quem-e','Quem é'),('sete-cumes','O projeto 7 Cumes'),('aconcagua','Aconcágua'),('kilimanjaro','Kilimanjaro'),('elbrus','Elbrus'),('denali-vinson','Denali e Vinson'),('everest','Everest'),('livros','Livros'),('hoje','Hoje'),('serra-do-curral','Serra do Curral'),('mundo','Mapa'),('linha-do-tempo','Linha do tempo')],
 h_quem='Do escritório para a montanha',
 quem=['Gustavo Ziller nasceu em Belo Horizonte. Formou-se em Publicidade pela PUC Minas e estudou produção digital de rádio e TV no Brighton College of Technology, na Inglaterra. O primeiro contato com a montanha veio no Exército, como tenente do 11º Batalhão de Infantaria de Montanha, em São João del-Rei.',
       'Trabalhou em rádio e vídeo e foi sócio e diretor-geral da Aorta, empresa de soluções para celulares e tablets. A compra da Aorta pelo Grupo.Mobi foi anunciada em janeiro de 2012. Ele também escreveu sobre tecnologia na Folha de S.Paulo e é empreendedor Endeavor.',
       'Em entrevistas, Gustavo conta que um esgotamento, em 2012, o fez repensar a relação com o trabalho e com o tempo. Em 2013, caminhou até o Campo Base do Annapurna, no Nepal. A viagem virou o primeiro livro, <em>Escalando Sonhos</em> (2015).'],
 h_7='O projeto 7 Cumes',
 p7=['A meta era subir a montanha mais alta de cada um dos sete continentes, de preferência na primeira tentativa, e contar tudo numa série de TV. O plano original falava em 30 meses. Era uma intenção, não um recorde.',
     'A série <em>7 Cumes</em> estreou no Canal Off em 2015 e hoje está no Globoplay. O fotógrafo e cinegrafista Gabriel Tarso acompanhou as expedições, e cada etapa contou com guias e equipes de apoio. O treino incluiu escaladas no Dedo de Deus, na Serra dos Órgãos, em 2016.'],
 h_ac='Aconcágua, a primeira',
 ac='O primeiro cume do projeto foi o Aconcágua, na Argentina, o ponto mais alto das Américas, com 6.962 metros. Gustavo chegou ao topo em 15 de fevereiro de 2015, pela rota Normal. A expedição virou o livro <em>Aconcágua</em> (2016), da coleção 7 Cumes.',
 h_ki='Kilimanjaro',
 ki='Em 20 de junho de 2015, ele estava no topo do Kilimanjaro, na Tanzânia, a montanha mais alta da África, com 5.895 metros. O livro <em>Kilimanjaro</em> saiu em 2017.',
 h_el='Elbrus',
 el='Em 12 de setembro de 2015 veio o terceiro cume: o Elbrus, no Cáucaso russo, a montanha mais alta da Europa, com 5.642 metros. Foram três montanhas em menos de sete meses, cada uma com preparação, aclimatação e trabalho de equipe.',
 h_dv='Denali e Vinson',
 dv=['Em 2017, a equipe do 7 Cumes enfrentou o Denali, no Alasca, a montanha mais alta da América do Norte. No acampamento alto, às vésperas do ataque ao cume, o tempo fechou, e Gustavo e Gabriel Tarso decidiram voltar. A retirada faz parte da história: na montanha, saber a hora de descer é tão importante quanto subir.',
     'Depois veio o maciço Vinson, o ponto mais alto da Antártica, com 4.892 metros. O cume está registrado na lista de brasileiros no Vinson e na quinta temporada da série, que foi ao ar em 2019.'],
 h_ev='Everest',
 ev=['Em 23 de maio de 2021, Gustavo chegou ao cume do Everest, a 8.849 metros, com Gabriel Tarso, numa expedição brasileira que reuniu outros montanhistas. Ele aparece como o 26º brasileiro no topo na lista histórica publicada pelo ge, e a imprensa mineira o reconheceu como o primeiro mineiro a chegar lá.',
     'A expedição durou cerca de dois meses, com longas esperas por uma janela de bom tempo. O cume, a descida e a volta para casa viraram a última temporada da série e o livro de 2026.'],
 h_li='Livros',
 li_intro='As expedições viraram livros, quase todos com fotos de Gabriel Tarso:',
 livros=[('Escalando Sonhos','2015, Tuva. A caminhada ao Campo Base do Annapurna.'),('Aconcágua','2016, coleção 7 Cumes, Tuva.'),('Kilimanjaro','2017, coleção 7 Cumes.'),('Escalando sonhos: o que senti no topo do mundo','2026, Vestígio. Memórias do Everest e reflexões sobre o antes, o durante e o depois de uma grande subida.')],
 h_ho='Hoje',
 ho='Gustavo apresenta o programa <em>Viver pra Valer</em>, que estreou em 2024 na Globo Minas e está no Globoplay, e conduz o <em>Bucket List</em>, projeto criado com o Grupo Zelo sobre escolhas e sobre o que cada um quer viver. Também faz palestras e escreve. Em 2026, contou em entrevista que ainda falta uma montanha para fechar o projeto 7 Cumes.',
 h_sc='Serra do Curral',
 sc='Perto de casa, Gustavo está entre os fundadores do Instituto Serra do Curral, em Belo Horizonte, e aparece em 2024 como diretor-presidente da instituição, à frente da recuperação da Trilha da Crista. O instituto trabalha pela paisagem da serra, que é símbolo da cidade, com educação e atividades ao ar livre.',
 h_was='Na World Adventure Society',
 was='Gustavo Ziller é um dos aventureiros da WAS desde 2019. Conheça as montanhas desta história e outros aventureiros que estiveram nelas.',
 h_mu='As montanhas no mapa',
 mu='Cada marcador mostra o que aconteceu ali: cume, tentativa, trekking ou treino. De Belo Horizonte ao Everest, os lugares da virada de Gustavo Ziller.',
 h_tl='Linha do tempo',
 tl=[('2012','A compra da Aorta pelo Grupo.Mobi é anunciada. Começa a mudança de rumo.'),('2013','Caminha até o Campo Base do Annapurna, no Nepal.'),('2015','Lança Escalando Sonhos. Estreia o 7 Cumes. Cumes do Aconcágua (fevereiro), do Kilimanjaro (junho) e do Elbrus (setembro).'),('2016','Treino no Dedo de Deus. Lança o livro Aconcágua.'),('2017','Tentativa no Denali, interrompida pelo tempo. Lança o livro Kilimanjaro.'),('2019','Os episódios do Vinson, na Antártica, vão ao ar.'),('2021','Cume do Everest, em 23 de maio.'),('2024','Estreia o Viver pra Valer, na Globo Minas. Diretor-presidente do Instituto Serra do Curral.'),('2026','Lança Escalando sonhos: o que senti no topo do mundo.')],
 h_si='Siga Gustavo Ziller',
 si='As expedições, os programas e os textos dele estão nas redes e nos catálogos oficiais.',
 h_cr='Créditos e fontes',
 cr_fotos='Fotos: acervo WAS (retrato e Dedo de Deus); Gabriel Tarso (Aconcágua, Kilimanjaro e Elbrus); Serviço Nacional de Parques dos EUA (Denali), domínio público; Uwe Gille (Everest), CC BY-SA 3.0; estas duas via Wikimedia Commons. Mapa: World Adventure Society.',
 cr_fontes='Fontes: Himalayan Database (expedição EVER21140, 2021); ge (lista de brasileiros no Everest, 2022); Extremos (2015 a 2021); Exame (janeiro de 2012); Assembleia de Minas (2015); AltaMontanha (lista do Vinson); Hoje em Dia (2018 e novembro de 2024); Revista Encontro (2021 e abril de 2026); PublishNews (março de 2026); Rádio Senado (abril de 2026); Globoplay; SouBH (julho de 2024). Dossiê editorial da WAS, 14 de dezembro de 2026.',
 seo_t='Gustavo Ziller: montanhas, 7 Cumes e Everest | WAS',
 seo_d='Gustavo Ziller trocou o escritório pelas montanhas, criou a série 7 Cumes e chegou ao cume do Everest em 2021. Livros, expedições e projetos no mapa.',
 resumo='Empreendedor mineiro que virou montanhista, criou a série 7 Cumes e chegou ao cume do Everest em 2021. Une aventura, comunicação e cultura de montanha.',
 job='Montanhista, empreendedor, escritor e apresentador', lang='pt-BR', prefix='')
T['en'] = dict(
 sub='An entrepreneur turned mountaineer who brought the world’s highest peaks to television',
 kick='WAS Adventurers · Mountains',
 lead='Gustavo Ziller built a career in communications and technology in Belo Horizonte until he decided to rethink the pace of his life. He found a new path in the mountains: he created the 7 Cumes series to try to climb the highest mountain on every continent and, on 23 May 2021, reached the summit of Everest, the first climber from Minas Gerais on top of the world, according to the state’s press.',
 facts=[('Name','Gustavo Ziller'),('From','Belo Horizonte, Brazil'),('Work','Mountaineer, entrepreneur, author and TV presenter'),('On TV','7 Cumes (since 2015) and Viver pra Valer (since 2024)'),('Everest','Summit on 23 May 2021'),('Books','Escalando Sonhos, Aconcágua, Kilimanjaro and Escalando sonhos: o que senti no topo do mundo')],
 nav=[('quem-e','Who he is'),('sete-cumes','The 7 Cumes project'),('aconcagua','Aconcagua'),('kilimanjaro','Kilimanjaro'),('elbrus','Elbrus'),('denali-vinson','Denali and Vinson'),('everest','Everest'),('livros','Books'),('hoje','Today'),('serra-do-curral','Serra do Curral'),('mundo','Map'),('linha-do-tempo','Timeline')],
 h_quem='From the office to the mountains',
 quem=['Gustavo Ziller was born in Belo Horizonte. He studied advertising at PUC Minas and digital radio and TV production at Brighton College of Technology, in England. His first contact with mountains came in the Brazilian Army, as a lieutenant in the 11th Mountain Infantry Battalion, in São João del-Rei.',
       'He worked in radio and video and was a partner and managing director of Aorta, a company making solutions for phones and tablets. Grupo.Mobi’s purchase of Aorta was announced in January 2012. He also wrote about technology for Folha de S.Paulo and is an Endeavor entrepreneur.',
       'In interviews, Gustavo has described how burnout, in 2012, led him to rethink his relationship with work and time. In 2013 he trekked to Annapurna Base Camp, in Nepal. The journey became his first book, <em>Escalando Sonhos</em> (2015).'],
 h_7='The 7 Cumes project',
 p7=['The goal was to climb the highest mountain on each of the seven continents, ideally at the first attempt, and tell the whole story in a TV series. The original plan spoke of 30 months. It was an ambition, not a record.',
     'The <em>7 Cumes</em> series premiered on Canal Off in 2015 and is now on Globoplay. Photographer and cameraman Gabriel Tarso joined the expeditions, and every stage relied on guides and support teams. Training included climbs on the Dedo de Deus, in the Serra dos Órgãos, in 2016.'],
 h_ac='Aconcagua, the first',
 ac='The project’s first summit was Aconcagua, in Argentina, the highest point in the Americas at 6,962 metres. Gustavo reached the top on 15 February 2015, by the Normal route. The expedition became the book <em>Aconcágua</em> (2016), in the 7 Cumes collection.',
 h_ki='Kilimanjaro',
 ki='On 20 June 2015 he stood on top of Kilimanjaro, in Tanzania, the highest mountain in Africa at 5,895 metres. The book <em>Kilimanjaro</em> came out in 2017.',
 h_el='Elbrus',
 el='On 12 September 2015 came the third summit: Elbrus, in the Russian Caucasus, the highest mountain in Europe at 5,642 metres. Three mountains in less than seven months, each with preparation, acclimatisation and teamwork.',
 h_dv='Denali and Vinson',
 dv=['In 2017 the 7 Cumes team took on Denali, in Alaska, the highest mountain in North America. At high camp, on the eve of the summit push, the weather closed in, and Gustavo and Gabriel Tarso decided to turn back. Turning back is part of the story: in the mountains, knowing when to descend matters as much as climbing.',
     'Then came the Vinson Massif, the highest point in Antarctica at 4,892 metres. The summit appears in the list of Brazilians on Vinson and in the series’ fifth season, broadcast in 2019.'],
 h_ev='Everest',
 ev=['On 23 May 2021, Gustavo reached the summit of Everest, at 8,849 metres, with Gabriel Tarso, on a Brazilian expedition that brought together other climbers. He is the 26th Brazilian on the summit in the historical list published by ge, and the press in Minas Gerais hailed him as the first climber from the state to get there.',
     'The expedition lasted about two months, with long waits for a window of good weather. The summit, the descent and the journey home became the series’ final season and the 2026 book.'],
 h_li='Books',
 li_intro='The expeditions became books, almost all with photographs by Gabriel Tarso:',
 livros=[('Escalando Sonhos','2015, Tuva. The trek to Annapurna Base Camp.'),('Aconcágua','2016, 7 Cumes collection, Tuva.'),('Kilimanjaro','2017, 7 Cumes collection.'),('Escalando sonhos: o que senti no topo do mundo','2026, Vestígio. Memories of Everest and reflections on the before, during and after of a great climb.')],
 h_ho='Today',
 ho='Gustavo presents <em>Viver pra Valer</em>, which premiered in 2024 on Globo Minas and is on Globoplay, and hosts <em>Bucket List</em>, a project created with Grupo Zelo about choices and what each of us wants to live. He also gives talks and writes. In 2026 he said in an interview that one mountain is still missing to complete the 7 Cumes project.',
 h_sc='Serra do Curral',
 sc='Close to home, Gustavo is one of the founders of the Instituto Serra do Curral, in Belo Horizonte, and in 2024 was named as its president, leading the restoration of the Trilha da Crista ridge trail. The institute works for the landscape of the range, a symbol of the city, through education and outdoor activities.',
 h_was='At the World Adventure Society',
 was='Gustavo Ziller has been one of the WAS adventurers since 2019. Discover the mountains in this story and other adventurers who have been there.',
 h_mu='The mountains on the map',
 mu='Each marker shows what happened there: summit, attempt, trek or training. From Belo Horizonte to Everest, the places where Gustavo Ziller changed course.',
 h_tl='Timeline',
 tl=[('2012','Grupo.Mobi’s purchase of Aorta is announced. A change of course begins.'),('2013','Treks to Annapurna Base Camp, in Nepal.'),('2015','Publishes Escalando Sonhos. 7 Cumes premieres. Summits Aconcagua (February), Kilimanjaro (June) and Elbrus (September).'),('2016','Trains on the Dedo de Deus. Publishes Aconcágua.'),('2017','Attempt on Denali, called off because of the weather. Publishes Kilimanjaro.'),('2019','The Vinson episodes, in Antarctica, are broadcast.'),('2021','Everest summit, on 23 May.'),('2024','Viver pra Valer premieres on Globo Minas. President of the Instituto Serra do Curral.'),('2026','Publishes Escalando sonhos: o que senti no topo do mundo.')],
 h_si='Follow Gustavo Ziller',
 si='His expeditions, shows and writing are on social media and the official catalogues.',
 h_cr='Credits and sources',
 cr_fotos='Photos: WAS archive (portrait and Dedo de Deus); Gabriel Tarso (Aconcagua, Kilimanjaro and Elbrus); US National Park Service (Denali), public domain; Uwe Gille (Everest), CC BY-SA 3.0; these two via Wikimedia Commons. Map: World Adventure Society.',
 cr_fontes='Sources: Himalayan Database (expedition EVER21140, 2021); ge (list of Brazilians on Everest, 2022); Extremos (2015 to 2021); Exame (January 2012); Minas Gerais Legislative Assembly (2015); AltaMontanha (Vinson list); Hoje em Dia (2018 and November 2024); Revista Encontro (2021 and April 2026); PublishNews (March 2026); Rádio Senado (April 2026); Globoplay; SouBH (July 2024). WAS editorial dossier, 14 December 2026.',
 seo_t='Gustavo Ziller: mountaineering, 7 Cumes and Everest | WAS',
 seo_d='Gustavo Ziller swapped the office for the mountains, created the 7 Cumes series and reached the summit of Everest in 2021. Books, expeditions and projects on the map.',
 resumo='A Brazilian entrepreneur turned mountaineer, creator of the 7 Cumes series and Everest summiteer in 2021. His work connects adventure, storytelling and mountain culture.',
 job='Mountaineer, entrepreneur, author and TV presenter', lang='en', prefix='/en')
T['es'] = dict(
 sub='Emprendedor convertido en montañista que llevó las montañas más altas del mundo a la televisión',
 kick='Aventureros WAS · Montañas',
 lead='Gustavo Ziller hizo carrera en la comunicación y la tecnología, en Belo Horizonte, hasta que decidió replantearse su ritmo de vida. Buscó otro camino en las montañas: creó la serie 7 Cumes para intentar subir la montaña más alta de cada continente y, el 23 de mayo de 2021, llegó a la cumbre del Everest, el primer minero en la cima del mundo, según la prensa de Minas Gerais.',
 facts=[('Nombre','Gustavo Ziller'),('Origen','Belo Horizonte (Brasil)'),('Oficio','Montañista, emprendedor, escritor y presentador'),('En TV','7 Cumes (desde 2015) y Viver pra Valer (desde 2024)'),('Everest','Cumbre el 23 de mayo de 2021'),('Libros','Escalando Sonhos, Aconcágua, Kilimanjaro y Escalando sonhos: o que senti no topo do mundo')],
 nav=[('quem-e','Quién es'),('sete-cumes','El proyecto 7 Cumes'),('aconcagua','Aconcagua'),('kilimanjaro','Kilimanjaro'),('elbrus','Elbrus'),('denali-vinson','Denali y Vinson'),('everest','Everest'),('livros','Libros'),('hoje','Hoy'),('serra-do-curral','Serra do Curral'),('mundo','Mapa'),('linha-do-tempo','Cronología')],
 h_quem='De la oficina a la montaña',
 quem=['Gustavo Ziller nació en Belo Horizonte. Estudió Publicidad en la PUC Minas y producción digital de radio y televisión en el Brighton College of Technology, en Inglaterra. Su primer contacto con la montaña llegó en el Ejército brasileño, como teniente del 11.º Batallón de Infantería de Montaña, en São João del-Rei.',
       'Trabajó en radio y vídeo y fue socio y director general de Aorta, empresa de soluciones para móviles y tabletas. La compra de Aorta por Grupo.Mobi se anunció en enero de 2012. También escribió sobre tecnología en Folha de S.Paulo y es emprendedor Endeavor.',
       'En entrevistas, Gustavo cuenta que un agotamiento, en 2012, lo llevó a replantearse su relación con el trabajo y con el tiempo. En 2013 caminó hasta el Campo Base del Annapurna, en Nepal. El viaje se convirtió en su primer libro, <em>Escalando Sonhos</em> (2015).'],
 h_7='El proyecto 7 Cumes',
 p7=['La meta era subir la montaña más alta de cada uno de los siete continentes, a ser posible al primer intento, y contarlo todo en una serie de televisión. El plan original hablaba de 30 meses. Era una intención, no un récord.',
     'La serie <em>7 Cumes</em> se estrenó en el Canal Off en 2015 y hoy está en Globoplay. El fotógrafo y camarógrafo Gabriel Tarso acompañó las expediciones, y cada etapa contó con guías y equipos de apoyo. El entrenamiento incluyó escaladas en el Dedo de Deus, en la Serra dos Órgãos, en 2016.'],
 h_ac='Aconcagua, la primera',
 ac='La primera cumbre del proyecto fue el Aconcagua, en Argentina, el punto más alto de América, con 6.962 metros. Gustavo llegó a la cima el 15 de febrero de 2015, por la ruta Normal. La expedición se convirtió en el libro <em>Aconcágua</em> (2016), de la colección 7 Cumes.',
 h_ki='Kilimanjaro',
 ki='El 20 de junio de 2015 estaba en la cima del Kilimanjaro, en Tanzania, la montaña más alta de África, con 5.895 metros. El libro <em>Kilimanjaro</em> salió en 2017.',
 h_el='Elbrus',
 el='El 12 de septiembre de 2015 llegó la tercera cumbre: el Elbrus, en el Cáucaso ruso, la montaña más alta de Europa, con 5.642 metros. Tres montañas en menos de siete meses, cada una con preparación, aclimatación y trabajo en equipo.',
 h_dv='Denali y Vinson',
 dv=['En 2017, el equipo de 7 Cumes se enfrentó al Denali, en Alaska, la montaña más alta de América del Norte. En el campamento alto, en vísperas del ataque a la cumbre, el tiempo empeoró, y Gustavo y Gabriel Tarso decidieron regresar. La retirada forma parte de la historia: en la montaña, saber cuándo bajar importa tanto como subir.',
     'Después llegó el macizo Vinson, el punto más alto de la Antártida, con 4.892 metros. La cumbre figura en la lista de brasileños en el Vinson y en la quinta temporada de la serie, emitida en 2019.'],
 h_ev='Everest',
 ev=['El 23 de mayo de 2021, Gustavo llegó a la cumbre del Everest, a 8.849 metros, con Gabriel Tarso, en una expedición brasileña que reunió a otros montañistas. Figura como el 26.º brasileño en la cima en la lista histórica publicada por ge, y la prensa de Minas Gerais lo reconoció como el primer montañista del estado en llegar allí.',
     'La expedición duró unos dos meses, con largas esperas por una ventana de buen tiempo. La cumbre, el descenso y el regreso a casa se convirtieron en la última temporada de la serie y en el libro de 2026.'],
 h_li='Libros',
 li_intro='Las expediciones se convirtieron en libros, casi todos con fotos de Gabriel Tarso:',
 livros=[('Escalando Sonhos','2015, Tuva. La caminata al Campo Base del Annapurna.'),('Aconcágua','2016, colección 7 Cumes, Tuva.'),('Kilimanjaro','2017, colección 7 Cumes.'),('Escalando sonhos: o que senti no topo do mundo','2026, Vestígio. Recuerdos del Everest y reflexiones sobre el antes, el durante y el después de una gran ascensión.')],
 h_ho='Hoy',
 ho='Gustavo presenta el programa <em>Viver pra Valer</em>, estrenado en 2024 en Globo Minas y disponible en Globoplay, y conduce <em>Bucket List</em>, un proyecto creado con el Grupo Zelo sobre las decisiones y lo que cada uno quiere vivir. También da conferencias y escribe. En 2026 contó en una entrevista que aún le falta una montaña para cerrar el proyecto 7 Cumes.',
 h_sc='Serra do Curral',
 sc='Cerca de casa, Gustavo es uno de los fundadores del Instituto Serra do Curral, en Belo Horizonte, y en 2024 figuraba como su director-presidente, al frente de la recuperación del sendero Trilha da Crista. El instituto trabaja por el paisaje de la sierra, símbolo de la ciudad, con educación y actividades al aire libre.',
 h_was='En la World Adventure Society',
 was='Gustavo Ziller es uno de los aventureros de la WAS desde 2019. Conoce las montañas de esta historia y a otros aventureros que estuvieron en ellas.',
 h_mu='Las montañas en el mapa',
 mu='Cada marcador muestra lo que pasó allí: cumbre, intento, caminata o entrenamiento. De Belo Horizonte al Everest, los lugares del cambio de rumbo de Gustavo Ziller.',
 h_tl='Cronología',
 tl=[('2012','Se anuncia la compra de Aorta por Grupo.Mobi. Empieza el cambio de rumbo.'),('2013','Camina hasta el Campo Base del Annapurna, en Nepal.'),('2015','Publica Escalando Sonhos. Se estrena 7 Cumes. Cumbres del Aconcagua (febrero), el Kilimanjaro (junio) y el Elbrus (septiembre).'),('2016','Entrena en el Dedo de Deus. Publica Aconcágua.'),('2017','Intento en el Denali, interrumpido por el tiempo. Publica Kilimanjaro.'),('2019','Se emiten los episodios del Vinson, en la Antártida.'),('2021','Cumbre del Everest, el 23 de mayo.'),('2024','Se estrena Viver pra Valer en Globo Minas. Director-presidente del Instituto Serra do Curral.'),('2026','Publica Escalando sonhos: o que senti no topo do mundo.')],
 h_si='Sigue a Gustavo Ziller',
 si='Sus expediciones, programas y textos están en las redes y en los catálogos oficiales.',
 h_cr='Créditos y fuentes',
 cr_fotos='Fotos: archivo WAS (retrato y Dedo de Deus); Gabriel Tarso (Aconcagua, Kilimanjaro y Elbrus); Servicio de Parques Nacionales de EE. UU. (Denali), dominio público; Uwe Gille (Everest), CC BY-SA 3.0; estas dos vía Wikimedia Commons. Mapa: World Adventure Society.',
 cr_fontes='Fuentes: Himalayan Database (expedición EVER21140, 2021); ge (lista de brasileños en el Everest, 2022); Extremos (2015 a 2021); Exame (enero de 2012); Asamblea Legislativa de Minas Gerais (2015); AltaMontanha (lista del Vinson); Hoje em Dia (2018 y noviembre de 2024); Revista Encontro (2021 y abril de 2026); PublishNews (marzo de 2026); Rádio Senado (abril de 2026); Globoplay; SouBH (julio de 2024). Dosier editorial de la WAS, 14 de diciembre de 2026.',
 seo_t='Gustavo Ziller: montañismo, 7 Cumes y Everest | WAS',
 seo_d='Gustavo Ziller cambió la oficina por las montañas, creó la serie 7 Cumes y llegó a la cumbre del Everest en 2021. Libros, expediciones y proyectos en el mapa.',
 resumo='Emprendedor brasileño convertido en montañista, creador de la serie 7 Cumes y en la cumbre del Everest en 2021. Une aventura, comunicación y cultura de montaña.',
 job='Montañista, emprendedor, escritor y presentador', lang='es', prefix='/es')
T['fr'] = dict(
 sub='Un entrepreneur devenu alpiniste qui a porté les plus hautes montagnes du monde à la télévision',
 kick='Aventuriers WAS · Montagnes',
 lead='Gustavo Ziller a fait carrière dans la communication et les technologies, à Belo Horizonte, jusqu’au jour où il a décidé de revoir son rythme de vie. Il a trouvé un autre chemin en montagne : il a créé la série 7 Cumes pour tenter de gravir le plus haut sommet de chaque continent et, le 23 mai 2021, il a atteint le sommet de l’Everest, premier alpiniste du Minas Gerais sur le toit du monde, selon la presse de l’État.',
 facts=[('Nom','Gustavo Ziller'),('Origine','Belo Horizonte (Brésil)'),('Métier','Alpiniste, entrepreneur, auteur et présentateur'),('À la télévision','7 Cumes (depuis 2015) et Viver pra Valer (depuis 2024)'),('Everest','Sommet le 23 mai 2021'),('Livres','Escalando Sonhos, Aconcágua, Kilimanjaro et Escalando sonhos: o que senti no topo do mundo')],
 nav=[('quem-e','Qui est-il'),('sete-cumes','Le projet 7 Cumes'),('aconcagua','Aconcagua'),('kilimanjaro','Kilimandjaro'),('elbrus','Elbrouz'),('denali-vinson','Denali et Vinson'),('everest','Everest'),('livros','Livres'),('hoje','Aujourd’hui'),('serra-do-curral','Serra do Curral'),('mundo','Carte'),('linha-do-tempo','Chronologie')],
 h_quem='Du bureau à la montagne',
 quem=['Gustavo Ziller est né à Belo Horizonte. Il a étudié la publicité à la PUC Minas et la production numérique de radio et de télévision au Brighton College of Technology, en Angleterre. Son premier contact avec la montagne a eu lieu dans l’armée brésilienne, comme lieutenant du 11e bataillon d’infanterie de montagne, à São João del-Rei.',
       'Il a travaillé dans la radio et la vidéo et a été associé et directeur général d’Aorta, une entreprise de solutions pour téléphones et tablettes. Le rachat d’Aorta par Grupo.Mobi a été annoncé en janvier 2012. Il a aussi écrit sur les technologies pour la Folha de S.Paulo et il est entrepreneur Endeavor.',
       'Dans ses entretiens, Gustavo raconte qu’un épuisement professionnel, en 2012, l’a conduit à repenser son rapport au travail et au temps. En 2013, il a marché jusqu’au camp de base de l’Annapurna, au Népal. Ce voyage est devenu son premier livre, <em>Escalando Sonhos</em> (2015).'],
 h_7='Le projet 7 Cumes',
 p7=['L’objectif était de gravir le plus haut sommet de chacun des sept continents, si possible à la première tentative, et de tout raconter dans une série télévisée. Le plan initial parlait de 30 mois. C’était une ambition, pas un record.',
     'La série <em>7 Cumes</em> a débuté sur Canal Off en 2015 et se trouve aujourd’hui sur Globoplay. Le photographe et caméraman Gabriel Tarso a accompagné les expéditions, et chaque étape s’est appuyée sur des guides et des équipes de soutien. L’entraînement a compris des ascensions au Dedo de Deus, dans la Serra dos Órgãos, en 2016.'],
 h_ac='L’Aconcagua, le premier',
 ac='Le premier sommet du projet a été l’Aconcagua, en Argentine, le point culminant des Amériques, à 6 962 mètres. Gustavo a atteint le sommet le 15 février 2015, par la voie normale. L’expédition est devenue le livre <em>Aconcágua</em> (2016), de la collection 7 Cumes.',
 h_ki='Kilimandjaro',
 ki='Le 20 juin 2015, il se tenait au sommet du Kilimandjaro, en Tanzanie, la plus haute montagne d’Afrique, à 5 895 mètres. Le livre <em>Kilimanjaro</em> est paru en 2017.',
 h_el='Elbrouz',
 el='Le 12 septembre 2015 est venu le troisième sommet : l’Elbrouz, dans le Caucase russe, la plus haute montagne d’Europe, à 5 642 mètres. Trois montagnes en moins de sept mois, chacune avec préparation, acclimatation et travail d’équipe.',
 h_dv='Denali et Vinson',
 dv=['En 2017, l’équipe de 7 Cumes s’est attaquée au Denali, en Alaska, le point culminant de l’Amérique du Nord. Au camp d’altitude, à la veille de l’assaut final, le temps s’est gâté, et Gustavo et Gabriel Tarso ont décidé de redescendre. Le renoncement fait partie de l’histoire : en montagne, savoir quand descendre compte autant que monter.',
     'Est venu ensuite le massif Vinson, le point culminant de l’Antarctique, à 4 892 mètres. Le sommet figure dans la liste des Brésiliens au Vinson et dans la cinquième saison de la série, diffusée en 2019.'],
 h_ev='Everest',
 ev=['Le 23 mai 2021, Gustavo a atteint le sommet de l’Everest, à 8 849 mètres, avec Gabriel Tarso, au sein d’une expédition brésilienne qui réunissait d’autres alpinistes. Il figure comme le 26e Brésilien au sommet dans la liste historique publiée par ge, et la presse du Minas Gerais l’a salué comme le premier alpiniste de l’État à y parvenir.',
     'L’expédition a duré environ deux mois, avec de longues attentes d’une fenêtre de beau temps. Le sommet, la descente et le retour sont devenus la dernière saison de la série et le livre de 2026.'],
 h_li='Livres',
 li_intro='Les expéditions sont devenues des livres, presque tous illustrés par les photos de Gabriel Tarso :',
 livros=[('Escalando Sonhos','2015, Tuva. La marche jusqu’au camp de base de l’Annapurna.'),('Aconcágua','2016, collection 7 Cumes, Tuva.'),('Kilimanjaro','2017, collection 7 Cumes.'),('Escalando sonhos: o que senti no topo do mundo','2026, Vestígio. Souvenirs de l’Everest et réflexions sur l’avant, le pendant et l’après d’une grande ascension.')],
 h_ho='Aujourd’hui',
 ho='Gustavo présente l’émission <em>Viver pra Valer</em>, lancée en 2024 sur Globo Minas et disponible sur Globoplay, et anime <em>Bucket List</em>, un projet créé avec le Grupo Zelo sur les choix et sur ce que chacun veut vivre. Il donne aussi des conférences et écrit. En 2026, il a déclaré en entretien qu’il lui manque encore une montagne pour boucler le projet 7 Cumes.',
 h_sc='Serra do Curral',
 sc='Près de chez lui, Gustavo compte parmi les fondateurs de l’Instituto Serra do Curral, à Belo Horizonte, dont il était présenté en 2024 comme le président, à la tête de la restauration du sentier de crête Trilha da Crista. L’institut œuvre pour le paysage de la sierra, symbole de la ville, par l’éducation et les activités de plein air.',
 h_was='À la World Adventure Society',
 was='Gustavo Ziller fait partie des aventuriers de la WAS depuis 2019. Découvrez les montagnes de cette histoire et d’autres aventuriers qui y sont allés.',
 h_mu='Les montagnes sur la carte',
 mu='Chaque repère indique ce qui s’est passé à cet endroit : sommet, tentative, trek ou entraînement. De Belo Horizonte à l’Everest, les lieux du tournant de Gustavo Ziller.',
 h_tl='Chronologie',
 tl=[('2012','Le rachat d’Aorta par Grupo.Mobi est annoncé. Le changement de cap commence.'),('2013','Trek jusqu’au camp de base de l’Annapurna, au Népal.'),('2015','Publie Escalando Sonhos. Lancement de 7 Cumes. Sommets de l’Aconcagua (février), du Kilimandjaro (juin) et de l’Elbrouz (septembre).'),('2016','Entraînement au Dedo de Deus. Publie Aconcágua.'),('2017','Tentative au Denali, interrompue par la météo. Publie Kilimanjaro.'),('2019','Diffusion des épisodes du Vinson, en Antarctique.'),('2021','Sommet de l’Everest, le 23 mai.'),('2024','Lancement de Viver pra Valer sur Globo Minas. Président de l’Instituto Serra do Curral.'),('2026','Publie Escalando sonhos: o que senti no topo do mundo.')],
 h_si='Suivre Gustavo Ziller',
 si='Ses expéditions, émissions et textes sont sur les réseaux et dans les catalogues officiels.',
 h_cr='Crédits et sources',
 cr_fotos='Photos : archives WAS (portrait et Dedo de Deus) ; Gabriel Tarso (Aconcagua, Kilimandjaro et Elbrouz) ; Service des parcs nationaux des États-Unis (Denali), domaine public ; Uwe Gille (Everest), CC BY-SA 3.0 ; ces deux-ci via Wikimedia Commons. Carte : World Adventure Society.',
 cr_fontes='Sources : Himalayan Database (expédition EVER21140, 2021) ; ge (liste des Brésiliens à l’Everest, 2022) ; Extremos (2015 à 2021) ; Exame (janvier 2012) ; Assemblée législative du Minas Gerais (2015) ; AltaMontanha (liste du Vinson) ; Hoje em Dia (2018 et novembre 2024) ; Revista Encontro (2021 et avril 2026) ; PublishNews (mars 2026) ; Rádio Senado (avril 2026) ; Globoplay ; SouBH (juillet 2024). Dossier éditorial de la WAS, 14 décembre 2026.',
 seo_t='Gustavo Ziller : alpinisme, 7 Cumes et Everest | WAS',
 seo_d='Gustavo Ziller a quitté le bureau pour la montagne, créé la série 7 Cumes et atteint le sommet de l’Everest en 2021. Livres, expéditions et projets sur la carte.',
 resumo='Entrepreneur brésilien devenu alpiniste, créateur de la série 7 Cumes, au sommet de l’Everest en 2021. Il relie aventure, récit et culture de la montagne.',
 job='Alpiniste, entrepreneur, auteur et présentateur', lang='fr', prefix='/fr')

LINKS = [('Instagram','https://www.instagram.com/gziller/'),('LinkedIn','https://br.linkedin.com/in/gziller'),('Linktree','https://linktr.ee/gziller'),('Substack','https://substack.com/@gziller'),('7 Cumes · Globoplay','https://globoplay.globo.com/7-cumes/t/bpZc9CjJWX/'),('Viver pra Valer · Globoplay','https://globoplay.globo.com/viver-pra-valer/t/HcBhZgFvvm/')]
STYLE = "<style>.gz-retrato img{aspect-ratio:1/1;object-fit:cover;object-position:50% 40%;max-width:330px;width:100%}#av2 .w-richtext #mundo .dw-fig-map{max-width:1360px;width:100%}</style>"
def sec(cls, id_, inner): return f"<div class='{cls}' id='{id_}'><div class='dw-wrap'>{inner}</div></div>"
def P(t): return f"<p class='dw-p'>{t}</p>"
def H(t): return f"<h2 class='dw-h2'>{t}</h2>"
def build(lg):
    t, f = T[lg], FR[lg]
    fg = f['figs']
    facts = ''.join(f"<div class='dw-fact-l'>{a}</div><div class='dw-fact-v'>{b}</div>" for a, b in t['facts'])
    nav = ''.join(f"<a href='#{i}' class='dw-nav-a'>{n}</a>" for i, n in t['nav'])
    s = [f"<p class='av2-sub' data-subtitulo='1'>{t['sub']}</p>", STYLE]
    s.append(sec('dw-section', 'inicio', f"<div class='dw-kicker'>{t['kick']}</div><p class='dw-lead'>{t['lead']}</p><div class='dw-grid2'>{fg[0]}<div class='dw-facts'>{facts}</div></div><div class='dw-nav'>{nav}</div>"))
    s.append(sec('dw-alt', 'quem-e', H(t['h_quem']) + ''.join(P(x) for x in t['quem']) + fg[1]))
    s.append(sec('dw-section', 'sete-cumes', H(t['h_7']) + ''.join(P(x) for x in t['p7']) + fg[2]))
    s.append(sec('dw-alt', 'aconcagua', H(t['h_ac']) + P(t['ac']) + fg[3]))
    s.append(sec('dw-section', 'kilimanjaro', H(t['h_ki']) + P(t['ki']) + fg[4]))
    s.append(sec('dw-alt', 'elbrus', H(t['h_el']) + P(t['el']) + fg[5]))
    s.append(sec('dw-section', 'denali-vinson', H(t['h_dv']) + ''.join(P(x) for x in t['dv']) + fg[6]))
    s.append(sec('dw-alt', 'everest', H(t['h_ev']) + ''.join(P(x) for x in t['ev']) + fg[7]))
    lv = ''.join(f"<li class='ds-li'><em>{a}</em> ({b})</li>" for a, b in t['livros'])
    s.append(sec('dw-section', 'livros', H(t['h_li']) + P(t['li_intro']) + f"<ul class='ds-list'>{lv}</ul>"))
    s.append(sec('dw-alt', 'hoje', H(t['h_ho']) + P(t['ho']) + fg[8]))
    s.append(sec('dw-section', 'serra-do-curral', H(t['h_sc']) + P(t['sc'])))
    s.append(sec('dw-alt', 'na-was', H(t['h_was']) + P(t['was']) + f"<div class='dw-cards'>{f['cards']}</div>"))
    s.append(sec('dw-section', 'mundo', H(t['h_mu']) + P(t['mu']) + f['mapa']))
    tl = ''.join(f"<div class='dw-tl-item'><div class='dw-tl-dot'></div><div class='dw-tl-y'>{a}</div><div class='dw-tl-t'>{b}</div></div>" for a, b in t['tl'])
    s.append(sec('dw-alt', 'linha-do-tempo', H(t['h_tl']) + f"<div class='dw-tl'>{tl}</div>"))
    bt = ''.join(f"<a href='{u}' class='dw-btn' target=_blank rel=noopener>{n}</a>" for n, u in LINKS)
    s.append(sec('dw-section', 'siga', H(t['h_si']) + P(t['si']) + f"<div class='dw-btns'>{bt}</div>"))
    s.append(sec('dw-alt', 'creditos', H(t['h_cr']) + f"<p class='dw-small'>{t['cr_fotos']}</p><p class='dw-small'>{t['cr_fontes']}</p>"))
    img = 'https://cdn.prod.website-files.com/5c923f7917f49d6c349d9483/5c9e2e79c7170afdb7facb74_Gustavo%20Ziller.jpg'
    ld = {"@context": "https://schema.org", "@type": "ProfilePage", "inLanguage": t['lang'],
          "url": "https://www.worldadventuresociety.org" + t['prefix'] + "/aventureiros-e-exploradores/gustavo-ziller",
          "name": t['seo_t'].replace(' | WAS', ''), "description": t['seo_d'], "image": img,
          "publisher": {"@type": "Organization", "name": "World Adventure Society (WAS)", "url": "https://www.worldadventuresociety.org/"},
          "mainEntity": {"@type": "Person", "name": "Gustavo Ziller", "jobTitle": t['job'], "image": img,
                         "birthPlace": "Belo Horizonte, Minas Gerais, Brasil",
                         "sameAs": ["https://www.instagram.com/gziller/", "https://br.linkedin.com/in/gziller", "https://linktr.ee/gziller", "https://substack.com/@gziller"],
                         "knowsAbout": ["Mountaineering", "Seven Summits", "Mount Everest", "Entrepreneurship", "Television"]}}
    s.append("<script type='application/ld+json'>" + json.dumps(ld, ensure_ascii=False) + "</script>")
    return "<div data-rt-embed-type='true'>" + ''.join(s) + "</div>"
out = {lg: {'corpo': build(lg), 'resumo': T[lg]['resumo'], 'titulo-seo': T[lg]['seo_t'], 'descricao-seo': T[lg]['seo_d']} for lg in T}
for lg, v in out.items():
    assert v['corpo'].count('<figure') == 10, lg
    print(lg, len(v['corpo']), len(v['descricao-seo']), len(v['titulo-seo']))
json.dump(out, open('/tmp/gz-novo.json', 'w'), ensure_ascii=False)
