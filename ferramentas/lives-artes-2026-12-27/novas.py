# -*- coding: utf-8 -*-
"""Lives 1.2.0: o que entra ou muda por cima do acervo. Tudo aqui é público e vem das artes oficiais de 2020, dos perfis do portal ou das respostas do Alberto (27/12/2026, 16h32).
Textos na ordem pt, en, es, fr. Usado por montar.py."""

# nomes que mudaram; um item pode ser texto ou uma lista com as 4 línguas
NOMES = {  # por perfil do Instagram, impressos nas artes (1.1.0)
 'andre_fuao': ['André Fuão'], 'ana_wanke': ['Ana Wanke'], 'ipadive': ['JP', 'Dri'], 'marianabritto.oficial': ['Mariana Britto'],
 'caitoqueiroz': ['Caio Queiroz'], 'mariulbrich': ['Maria Ulbrich'], 'oscarbressane': ['Oscar Bressane'], 'rosetrails': ['Rose Eidman'],
 # 1.2.0
 'extremos': [['Elias Luiz, do Extremos', 'Elias Luiz, of Extremos', 'Elias Luiz, de Extremos', 'Elias Luiz, d’Extremos']],
 'roraimaadventures': ['Magno Souza'],
 'rapharaine': ['Rapha Raine'],  # como na arte de 8/5 e na página dele em Autores
}
QUEM = {
 'extremos': ['Escritor, montanhista e fotógrafo; editor-chefe do portal brasileiro Extremos', 'Writer, mountaineer and photographer; editor-in-chief of the Brazilian website Extremos', 'Escritor, montañista y fotógrafo; jefe de redacción del portal brasileño Extremos', 'Écrivain, alpiniste et photographe ; rédacteur en chef du site brésilien Extremos'],
 'roraimaadventures': ['Diretor da Roraima Adventures, empresa que leva grupos ao Monte Roraima', 'Director of Roraima Adventures, a company that takes groups to Mount Roraima', 'Director de Roraima Adventures, empresa que lleva grupos al Monte Roraima', 'Directeur de Roraima Adventures, une entreprise qui emmène des groupes au mont Roraima'],
 'rapharaine': ['Montanhista e instrutor de escalada em rocha no Rio de Janeiro', 'Mountaineer and rock climbing instructor in Rio de Janeiro', 'Montañista e instructor de escalada en roca en Río de Janeiro', 'Alpiniste et moniteur d’escalade sur rocher à Rio de Janeiro'],
}
PAGINA = {'rapharaine': '/autores/rapha-raine'}
ANFITRIOES = {'ronaldo_aventura_viagem': 'Ronaldo Alves do Nascimento'}  # Ronaldo Alves e Ronaldo Nascimento são a mesma pessoa

# o tema impresso na arte, nas conversas que tinham só "Conversa com..."
TEMAS = {
 '2020-05-15-albanezvicente': ['Mergulhando na vida', 'Diving into life', 'Buceando en la vida', 'Plonger dans la vie'],
 '2020-05-15-pehauck': ['Escalando as 14x6k, na Bolívia', 'Climbing the 14x6k in Bolivia', 'Escalando las 14x6k, en Bolivia', 'L’ascension des 14x6k, en Bolivie'],
 '2020-05-16-marcelalinsexpedicoes': ['Trekking ao acampamento base do Everest', 'Trekking to Everest Base Camp', 'Trekking al campamento base del Everest', 'Le trek du camp de base de l’Everest'],
 '2020-05-16-extremos': ['Aventuras que viram histórias', 'Adventures that become stories', 'Aventuras que se vuelven historias', 'Des aventures qui deviennent des récits'],
 '2020-05-18-mulheresnatrilha': ['Mulheres na trilha', 'Women on the trail', 'Mujeres en el sendero', 'Les femmes sur les sentiers'],
 '2020-05-19-andre-fuao': ['PCT e Aconcágua', 'The PCT and Aconcagua', 'El PCT y el Aconcagua', 'Le PCT et l’Aconcagua'],
 '2020-05-19-sabrina-paschoal': ['Inspirada pela montanha', 'Inspired by the mountains', 'Inspirada por la montaña', 'Inspirée par la montagne'],
 '2020-05-20-silvioalpinista': ['Um montanhista no Programa Antártico Brasileiro', 'A mountaineer in the Brazilian Antarctic Programme', 'Un montañista en el Programa Antártico Brasileño', 'Un alpiniste dans le programme antarctique brésilien'],
 '2020-05-20-jucaygarape': ['Desvendando Bonito', 'Discovering Bonito', 'Descubriendo Bonito', 'À la découverte de Bonito'],
 '2020-05-20-carlossantalena': ['Guiando no Everest', 'Guiding on Everest', 'Guiando en el Everest', 'Guider sur l’Everest'],
 '2020-05-21-mnandamay': ['Mont Blanc 360°'] * 4,
 '2020-05-21-mundoporterra': ['Mundo por Terra', 'Mundo por Terra: the world by land', 'Mundo por Terra: el mundo por tierra', 'Mundo por Terra : le monde par la route'],
 '2020-05-22-ana-wanke': ['Caminho de Santiago de Compostela', 'The Camino de Santiago', 'El Camino de Santiago', 'Le chemin de Saint-Jacques-de-Compostelle'],
 '2020-05-23-ipadive': ['Largando tudo para morar em um veleiro', 'Giving up everything to live on a sailing boat', 'Dejarlo todo para vivir en un velero', 'Tout quitter pour vivre sur un voilier'],
 '2020-05-25-betopandiani': ['As aventuras de Beto Pandiani', 'The adventures of Beto Pandiani', 'Las aventuras de Beto Pandiani', 'Les aventures de Beto Pandiani'],
 '2020-05-26-patiantuness': ['Escalada esportiva', 'Sport climbing', 'Escalada deportiva', 'L’escalade sportive'],
 '2020-05-27-guilherme': ['Aventura é cultura', 'Adventure is culture', 'La aventura es cultura', 'L’aventure, c’est de la culture'],
 '2020-05-28-roraimaadventures': ['Expedição Pico da Neblina', 'The Pico da Neblina expedition', 'Expedición al Pico da Neblina', 'L’expédition au Pico da Neblina'],
 '2020-05-28-marianabritto': ['Everest sustentável', 'A sustainable Everest', 'Un Everest sostenible', 'Un Everest durable'],
 '2020-05-30-eliseufrechou': ['Escrevendo minha história na rocha', 'Writing my story on rock', 'Escribiendo mi historia en la roca', 'Écrire mon histoire sur le rocher'],
 '2020-05-30-mariulbrich': ['O que aprendi nos Andes', 'What I learned in the Andes', 'Lo que aprendí en los Andes', 'Ce que j’ai appris dans les Andes'],
 '2020-05-31-albanezvicente': ['Mergulho é “básico”', 'Diving is “basic”', 'El buceo es “básico”', 'La plongée, c’est « basique »'],
 '2020-06-01-oscarbressane': ['Aventuras naturalistas', 'Naturalist adventures', 'Aventuras naturalistas', 'Aventures naturalistes'],
 '2020-06-02-luizgadetto': ['Trilhas do Espinhaço', 'Trails of the Espinhaço Range', 'Senderos del Espinhaço', 'Les sentiers de l’Espinhaço'],
 '2020-06-03-freddyduclercexpedicao': ['Iniciação em alta montanha', 'Getting started in high mountains', 'Iniciación en alta montaña', 'L’initiation à la haute montagne'],
 '2020-06-03-carlossantalena': ['Trilogia Alpina', 'Alpine Trilogy', 'Trilogía Alpina', 'La trilogie alpine'],
 '2020-06-08-veribressane': ['Girls on board'] * 4,
 '2020-06-10-alexandre': ['Produzindo vídeos de aventura', 'Making adventure videos', 'Producir videos de aventura', 'Réaliser des vidéos d’aventure'],
 '2020-06-12-tonetti-guiademontanha': ['Universidade de montanha: a EPGAMT', 'A mountain university: EPGAMT', 'Universidad de montaña: la EPGAMT', 'L’université de la montagne : l’EPGAMT'],
 '2020-06-16-rosetrails': ['Longas travessias', 'Long-distance treks', 'Largas travesías', 'Les longues traversées'],
 '2020-06-17-guilherme': ['Aventura é cultura', 'Adventure is culture', 'La aventura es cultura', 'L’aventure, c’est de la culture'],
 '2020-06-29-marinabklink': ['Enfim, os imperadores', 'The emperors, at last', 'Por fin, los emperadores', 'Enfin, les empereurs'],
 '2020-07-01-guilherme': ['Aventura é cultura', 'Adventure is culture', 'La aventura es cultura', 'L’aventure, c’est de la culture'],
}
# com o tema conhecido, estas saem de "Outros" (ou mudam de assunto)
CATEGORIAS = {'2020-05-15-albanezvicente': 'mar', '2020-05-31-albanezvicente': 'mar', '2020-05-19-andre-fuao': 'trilha', '2020-05-21-mnandamay': 'trilha', '2020-05-22-ana-wanke': 'trilha', '2020-06-01-oscarbressane': 'natureza', '2020-05-20-silvioalpinista': 'frio'}
GUIAS = {
 'pico-da-neblina-national-park': ['/destinations/pico-da-neblina-national-park', ['Guia do Pico da Neblina', 'Pico da Neblina guide', 'Guía del Pico da Neblina', 'Guide du Pico da Neblina']],
 'pantanal-matogrossense-national-park': ['/destinations/pantanal-matogrossense-national-park', ['Guia do Pantanal', 'Pantanal guide', 'Guía del Pantanal', 'Guide du Pantanal']],
}
GUIA_DA_CONVERSA = {'2020-05-28-roraimaadventures': ['pico-da-neblina-national-park', 'mount-roraima']}  # o tema da arte; o guia do Roraima fica, sem dizer que foi o tema

A = '/aventureiros-e-exploradores/'
PESSOAS = {  # chave: nomes, quem é, página no portal
 'chicco': (['Chicco Mattos'], ['Fotógrafo e produtor de vídeos no Ártico e na Antártida', 'Photographer and video producer in the Arctic and Antarctica', 'Fotógrafo y productor de videos en el Ártico y en la Antártida', 'Photographe et producteur de vidéos dans l’Arctique et en Antarctique'], None),
 'dimitrius': (['Cristian Dimitrius'], ['Biólogo e mergulhador; filma a vida selvagem para a TV e o cinema', 'Biologist and diver; films wildlife for television and film', 'Biólogo y buzo; filma la vida silvestre para la TV y el cine', 'Biologiste et plongeur ; il filme la vie sauvage pour la télévision et le cinéma'], A + 'cristian-dimitrius'),
 'ritta': (['Tiago Santa Ritta'], ['Instrutor de mergulho e paraquedista; em 2020, embaixador da WAS na Nova Zelândia', 'Diving instructor and skydiver; WAS ambassador in New Zealand in 2020', 'Instructor de buceo y paracaidista; en 2020, embajador de la WAS en Nueva Zelanda', 'Moniteur de plongée et parachutiste ; en 2020, ambassadeur de la WAS en Nouvelle-Zélande'], None),
 'patrial': (['Valter Patrial'], ['Guia e fotógrafo de vida selvagem no Pantanal', 'Wildlife guide and photographer in the Pantanal', 'Guía y fotógrafo de vida silvestre en el Pantanal', 'Guide et photographe animalier dans le Pantanal'], A + 'valter-patrial'),
 'leite': (['Coronel Leite'], ['Da Força Aérea Brasileira; estrelou a série Desafio em Dose Dupla, no Discovery', 'Of the Brazilian Air Force; starred in the Discovery series Dual Survival Brazil', 'De la Fuerza Aérea Brasileña; protagonizó la serie Desafío x2, en Discovery', 'De l’armée de l’air brésilienne ; il a animé la série Dual Survival Brazil, sur Discovery'], A + 'coronel-leite'),
 'palhares': (['Marcos Palhares'], ['Futuro astronauta da Virgin Galactic; desceu a 660 metros num submergível', 'Future Virgin Galactic astronaut; dived to 660 metres in a submersible', 'Futuro astronauta de Virgin Galactic; bajó a 660 metros en un sumergible', 'Futur astronaute de Virgin Galactic ; descendu à 660 mètres en submersible'], A + 'marcos-palhares'),
 'bordo': (['Tatiana Zanardi', 'Alcides Falanghe'], ['Vivem desde 2011 no catamarã Ocean Eyes, no Caribe', 'Have lived aboard the catamaran Ocean Eyes, in the Caribbean, since 2011', 'Viven desde 2011 en el catamarán Ocean Eyes, en el Caribe', 'Vivent depuis 2011 sur le catamaran Ocean Eyes, dans les Caraïbes'], A + 'alcides-falanghe-e-tatiana-zanardi'),
 'brotto': (['Marco Brotto'], ['Persegue a aurora boreal desde 2008, com dezenas de expedições ao Ártico', 'Has chased the aurora borealis since 2008, with dozens of Arctic expeditions', 'Persigue la aurora boreal desde 2008, con decenas de expediciones al Ártico', 'Poursuit l’aurore boréale depuis 2008, avec des dizaines d’expéditions dans l’Arctique'], A + 'marco-brotto'),
 'machado': (['Claudio Machado'], ['Biólogo, especialista em serpentes e criador do projeto Papo de Cobra', 'Biologist, snake specialist and creator of the project Papo de Cobra', 'Biólogo, especialista en serpientes y creador del proyecto Papo de Cobra', 'Biologiste, spécialiste des serpents et créateur du projet Papo de Cobra'], None),
 'mourao': (['Henrique Mourão'], ['Diretor de fotografia em projetos científicos, humanitários e de natureza', 'Director of photography on scientific, humanitarian and nature projects', 'Director de fotografía en proyectos científicos, humanitarios y de naturaleza', 'Directeur de la photographie de projets scientifiques, humanitaires et sur la nature'], None),
 'muller': (['Cristiano Müller'], ['Montanhista; chegou ao cume do Everest e criou o projeto No Topo do Mundo', 'Mountaineer; reached the summit of Everest and created the project No Topo do Mundo', 'Montañista; llegó a la cumbre del Everest y creó el proyecto No Topo do Mundo', 'Alpiniste ; il a atteint le sommet de l’Everest et créé le projet No Topo do Mundo'], None),
 'sanner': (['Sanner Moraes'], ['Canionista; abriu cânions em Furnas e na Serra da Canastra', 'Canyoneer; opened canyons in Furnas and the Serra da Canastra', 'Barranquista; abrió cañones en Furnas y la Serra da Canastra', 'Canyoniste ; il a ouvert des canyons à Furnas et dans la Serra da Canastra'], A + 'sanner-moraes'),
 'piccinin': (['Allan Piccinin'], ['Instrutor de mergulho e fotógrafo subaquático', 'Diving instructor and underwater photographer', 'Instructor de buceo y fotógrafo submarino', 'Moniteur de plongée et photographe sous-marin'], A + 'allan-piccinin'),
 'lisa': (['Marcio Lisa'], ['Fotógrafo de natureza e guia de expedições na África', 'Nature photographer and expedition guide in Africa', 'Fotógrafo de naturaleza y guía de expediciones en África', 'Photographe de nature et guide d’expéditions en Afrique'], A + 'marcio-lisa'),
 'laila': (['Laila Galetti'], ['Montanhista e guia de trekking, criadora do projeto Mochila de Batom', 'Mountaineer and trekking guide, creator of the project Mochila de Batom', 'Montañista y guía de trekking, creadora del proyecto Mochila de Batom', 'Alpiniste et guide de trek, créatrice du projet Mochila de Batom'], None),
}
# antes de 13/5/2020: sem vídeo no Instagram. gravacao=1: há arquivo guardado, a página diz "Gravação em preparo". gravacao=0: só a arte, sem linha.
# id, convidado, categoria, gravacao, guias, tema. A data é a da arte; todas com apresentação do Alberto (nome nas artes)
NOVAS = [
 ('2020-04-20-chicco-mattos', 'chicco', 'frio', 0, [], ['Vivendo no Ártico', 'Living in the Arctic', 'Vivir en el Ártico', 'Vivre dans l’Arctique']),
 ('2020-04-21-cristian-dimitrius', 'dimitrius', 'natureza', 0, [], ['Brasil selvagem', 'Wild Brazil', 'Brasil salvaje', 'Le Brésil sauvage']),
 ('2020-04-22-tiago-santa-ritta', 'ritta', 'trilha', 0, [], ['Vivendo no país da aventura', 'Living in the land of adventure', 'Vivir en el país de la aventura', 'Vivre au pays de l’aventure']),
 ('2020-04-23-valter-patrial', 'patrial', 'natureza', 0, ['pantanal-matogrossense-national-park'], ['Pantanal e onça-pintada', 'The Pantanal and the jaguar', 'El Pantanal y el jaguar', 'Le Pantanal et le jaguar']),
 ('2020-04-24-coronel-leite', 'leite', 'outros', 1, [], ['Planejamento e segurança', 'Planning and safety', 'Planificación y seguridad', 'Planification et sécurité']),
 ('2020-04-25-marcos-palhares', 'palhares', 'outros', 1, [], ['O céu não é o limite', 'The sky is not the limit', 'El cielo no es el límite', 'Le ciel n’est pas la limite']),
 ('2020-04-25-vivendo-a-bordo', 'bordo', 'mar', 1, [], ['Vivendo a bordo', 'Living aboard', 'Vivir a bordo', 'Vivre à bord']),
 ('2020-04-27-marco-brotto', 'brotto', 'frio', 0, [], ['O extremo das expedições', 'Expeditions at the extreme', 'El extremo de las expediciones', 'Des expéditions à l’extrême']),
 ('2020-04-28-claudio-machado', 'machado', 'natureza', 1, [], ['Cobras e turismo de aventura', 'Snakes and adventure tourism', 'Serpientes y turismo de aventura', 'Serpents et tourisme d’aventure']),
 ('2020-04-28-cristian-dimitrius', 'dimitrius', 'trilha', 1, [], ['Turismo de aventura no Brasil', 'Adventure tourism in Brazil', 'Turismo de aventura en Brasil', 'Le tourisme d’aventure au Brésil']),
 ('2020-04-29-henrique-mourao', 'mourao', 'outros', 1, [], ['Filmando expedições', 'Filming expeditions', 'Filmar expediciones', 'Filmer les expéditions']),
 ('2020-04-30-valter-patrial', 'patrial', 'outros', 1, [], ['Fotografia noturna', 'Night photography', 'Fotografía nocturna', 'La photographie de nuit']),
 ('2020-05-01-cristiano-muller', 'muller', 'montanha', 1, [], ['O que as expedições nos ensinam', 'What expeditions teach us', 'Lo que nos enseñan las expediciones', 'Ce que les expéditions nous apprennent']),
 ('2020-05-04-sanner-moraes', 'sanner', 'trilha', 1, [], ['Canionismo', 'Canyoning', 'Barranquismo', 'Le canyoning']),
 ('2020-05-05-allan-piccinin', 'piccinin', 'mar', 0, [], ['Fotografia subaquática', 'Underwater photography', 'Fotografía submarina', 'La photographie sous-marine']),
 ('2020-05-06-celso-cavallini', 'celso', 'outros', 1, [], ['Sobrevivência', 'Survival', 'Supervivencia', 'La survie']),
 ('2020-05-07-cristian-dimitrius', 'dimitrius', 'natureza', 0, [], ['Foto e vídeo de natureza', 'Nature photography and video', 'Foto y video de naturaleza', 'Photo et vidéo de nature']),
 ('2020-05-08-rapha-raine', 'rapha', 'outros', 0, [], ['Inteligência emocional na aventura', 'Emotional intelligence in adventure', 'Inteligencia emocional en la aventura', 'L’intelligence émotionnelle dans l’aventure']),
 ('2020-05-11-marcio-lisa', 'lisa', 'natureza', 1, [], ['Expedições para a África', 'Expeditions to Africa', 'Expediciones a África', 'Des expéditions en Afrique']),
 ('2020-05-12-laila-galetti', 'laila', 'trilha', 0, [], ['Conexão trekking', 'The trekking connection', 'Conexión trekking', 'Connexion trekking']),
]
