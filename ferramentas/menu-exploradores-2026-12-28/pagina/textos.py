"""Textos da página Exploradores de hoje. Uma pessoa por linha: endereço do perfil, posição da foto no recorte quadrado ('inteira' = sem corte, para o rosto não perder pedaço), se a foto mostra a pessoa, e a frase em pt, en, es, fr."""
AREAS = [  # chave, nome no CMS, nome nas 4 línguas
 ('oceanos', 'Oceanos e navegação', ['Oceanos e navegação', 'Oceans and navigation', 'Océanos y navegación', 'Océans et navigation']),
 ('polos', 'Polos', ['Polos', 'Poles', 'Polos', 'Pôles']),
 ('montanhas', 'Montanhas', ['Montanhas', 'Mountains', 'Montañas', 'Montagnes']),
 ('espaco', 'Espaço e estratosfera', ['Espaço e estratosfera', 'Space and stratosphere', 'Espacio y estratosfera', 'Espace et stratosphère']),
 ('aviacao', 'Aviação', ['Aviação', 'Aviation', 'Aviación', 'Aviation']),
 ('ciencia', 'Ciência', ['Ciência', 'Science', 'Ciencia', 'Science']),
 ('cavernas', 'Cavernas e mundo subterrâneo', ['Cavernas e mundo subterrâneo', 'Caves and underground', 'Cuevas y mundo subterráneo', 'Grottes et monde souterrain']),
 ('selvas', 'Selvas e florestas tropicais', ['Selvas e florestas', 'Jungles and rainforests', 'Selvas y bosques', 'Jungles et forêts']),
 ('sertao', 'Sertão e povos indígenas', ['Sertão e povos indígenas', 'Backlands and Indigenous peoples', 'Sertón y pueblos indígenas', 'Sertão et peuples autochtones']),
]
P = [
 ('alan-eustace', '50% 0%', 1, [
  'Engenheiro de computação, subiu pendurado num balão a mais de 41 quilômetros, em 2014, e voltou de paraquedas.',
  'A computer engineer who rose more than 41 kilometres hanging from a balloon in 2014, and came back down by parachute.',
  'Ingeniero informático, subió colgado de un globo a más de 41 kilómetros, en 2014, y volvió en paracaídas.',
  'Ingénieur en informatique, il est monté à plus de 41 kilomètres suspendu à un ballon, en 2014, et il est redescendu en parachute.']),
 ('aleixo-belov', '71% 0%', 1, [
  'Chegou menino à Bahia, fugindo da guerra. Aos 83 anos, fechou a sexta volta ao mundo a vela, pelo Ártico russo.',
  'He came to Bahia as a boy, fleeing war. At 83 he completed his sixth voyage around the world under sail, by way of the Russian Arctic.',
  'Llegó de niño a Bahía, huyendo de la guerra. A los 83 años cerró su sexta vuelta al mundo a vela, por el Ártico ruso.',
  'Arrivé enfant à Bahia pour fuir la guerre, il a bouclé à 83 ans son sixième tour du monde à la voile, par l’Arctique russe.']),
 ('alexey-molchanov', '50% 0%', 1, [
  'Mergulha em apneia, com o ar de um só fôlego. Em 2023 desceu assim a 136 metros.',
  'He freedives, on a single breath of air. In 2023 he went down 136 metres that way.',
  'Bucea en apnea, con el aire de una sola respiración. En 2023 bajó así a 136 metros.',
  'Il plonge en apnée, sur une seule respiration. En 2023, il est descendu ainsi à 136 mètres.']),
 ('amyr-klink', '50% 0%', 1, [
  'Atravessou o Atlântico Sul a remo, sozinho, em 1984. Depois passou um inverno preso no gelo da Antártida.',
  'He rowed alone across the South Atlantic in 1984. Later he spent a winter locked in the ice of Antarctica.',
  'Cruzó el Atlántico Sur a remo, solo, en 1984. Después pasó un invierno atrapado en el hielo de la Antártida.',
  'Il a traversé l’Atlantique Sud à la rame, seul, en 1984. Plus tard, il a passé un hiver pris dans les glaces de l’Antarctique.']),
 ('anna-curtenius-roosevelt', '50% 50%', 0, [
  'Arqueóloga na Amazônia desde os anos 1980. Na Pedra Pintada, datou gente que vivia da floresta no fim da era do gelo.',
  'An archaeologist in the Amazon since the 1980s. At Pedra Pintada she dated people who lived off the forest at the end of the ice age.',
  'Arqueóloga en la Amazonia desde los años 1980. En Pedra Pintada dató a gente que vivía de la selva al final de la era del hielo.',
  'Archéologue en Amazonie depuis les années 1980. À Pedra Pintada, elle a daté la présence de gens qui vivaient de la forêt à la fin de l’ère glaciaire.']),
 ('bertrand-piccard', '50% 0%', 1, [
  'Psiquiatra e aeronauta. Deu a volta ao mundo num balão, em 1999, e num avião movido a energia solar, em 2016.',
  'A psychiatrist and aeronaut. He went around the world in a balloon in 1999 and in a solar-powered plane, completed in 2016.',
  'Psiquiatra y aeronauta. Dio la vuelta al mundo en globo, en 1999, y en un avión movido por energía solar, en 2016.',
  'Psychiatre et aéronaute. Il a fait le tour du monde en ballon, en 1999, puis dans un avion à énergie solaire, en 2016.']),
 ('bill-stone', '50% 50%', 0, [
  'Engenheiro, inventa aparelhos e robôs para seguir por cavernas alagadas. Há décadas procura o fundo do Sistema Cheve, no México.',
  'An engineer who builds breathing gear and robots to push through flooded caves. For decades he has been looking for the bottom of Sistema Cheve, in Mexico.',
  'Ingeniero, inventa aparatos y robots para avanzar por cuevas inundadas. Hace décadas que busca el fondo del Sistema Cheve, en México.',
  'Ingénieur, il invente des appareils et des robots pour avancer dans les grottes noyées. Depuis des décennies, il cherche le fond du Sistema Cheve, au Mexique.']),
 ('borge-ousland', '50% 0%', 1, [
  'Atravessou a Antártida inteira sozinho e sem apoio, em 64 dias, entre 1996 e 1997.',
  'He crossed the whole of Antarctica alone and without support in 64 days, between 1996 and 1997.',
  'Cruzó toda la Antártida solo y sin apoyo, en 64 días, entre 1996 y 1997.',
  'Il a traversé tout l’Antarctique seul et sans assistance, en 64 jours, entre 1996 et 1997.']),
 ('brian-jones', '50% 0%', 1, [
  'Cuidava da construção da gôndola e virou copiloto pouco antes da partida. Em 1999, deu a volta ao mundo em balão sem escalas.',
  'He was in charge of building the gondola and became co-pilot shortly before take-off. In 1999 he flew around the world in a balloon, non-stop.',
  'Dirigía la construcción de la góndola y pasó a copiloto poco antes de la salida. En 1999 dio la vuelta al mundo en globo sin escalas.',
  'Il suivait la construction de la nacelle et il est devenu copilote peu avant le départ. En 1999, il a fait le tour du monde en ballon sans escale.']),
 ('buzz-aldrin', '50% 0%', 1, [
  'Desceu à Lua na Apollo 11, em 20 de julho de 1969, e foi o segundo ser humano a caminhar nela.',
  'He landed on the Moon with Apollo 11 on 20 July 1969 and was the second human being to walk there.',
  'Llegó a la Luna en el Apolo 11, el 20 de julio de 1969, y fue el segundo ser humano en caminar sobre ella.',
  'Il s’est posé sur la Lune avec Apollo 11, le 20 juillet 1969, et il est le deuxième être humain à y avoir marché.']),
 ('chris-bonington', '50% 0%', 1, [
  'Alpinista das grandes paredes. Em 1963 fez com Don Whillans a primeira subida da Torre Central del Paine, no Chile, e depois chefiou expedições ao Annapurna e ao Everest.',
  'A climber of big walls. In 1963, with Don Whillans, he made the first ascent of the Central Tower of Paine, in Chile, and he later led expeditions to Annapurna and Everest.',
  'Alpinista de las grandes paredes. En 1963 hizo con Don Whillans la primera ascensión de la Torre Central del Paine, en Chile, y luego dirigió expediciones al Annapurna y al Everest.',
  'Alpiniste des grandes parois. En 1963, avec Don Whillans, il a réussi la première ascension de la tour centrale du Paine, au Chili, puis il a dirigé des expéditions à l’Annapurna et à l’Everest.']),
 ('daniel-janzen', '50% 0%', 1, [
  'Ecólogo. Com Winnie Hallwachs, trouxe de volta a floresta seca de Guanacaste, na Costa Rica.',
  'An ecologist. With Winnie Hallwachs, he brought back the dry forest of Guanacaste, in Costa Rica.',
  'Ecólogo. Con Winnie Hallwachs, hizo volver el bosque seco de Guanacaste, en Costa Rica.',
  'Écologue. Avec Winnie Hallwachs, il a fait renaître la forêt sèche du Guanacaste, au Costa Rica.']),
 ('felicity-aston', '40% 0%', 1, [
  'Foi meteorologista na Antártida e voltou para cruzá-la sozinha, de esqui: 1.744 quilômetros em 59 dias.',
  'She worked as a meteorologist in Antarctica and went back to cross it alone on skis: 1,744 kilometres in 59 days.',
  'Fue meteoróloga en la Antártida y volvió para cruzarla sola, con esquís: 1.744 kilómetros en 59 días.',
  'Elle a été météorologue en Antarctique, puis elle y est retournée pour le traverser seule, à skis : 1 744 kilomètres en 59 jours.']),
 ('francois-gabart', '45% 0%', 1, [
  'Deu a volta ao mundo sozinho e sem escalas, num trimarã, em 42 dias e 16 horas, em 2017.',
  'He sailed around the world alone and non-stop in a trimaran, in 42 days and 16 hours, in 2017.',
  'Dio la vuelta al mundo solo y sin escalas, en un trimarán, en 42 días y 16 horas, en 2017.',
  'Il a fait le tour du monde seul et sans escale, sur un trimaran, en 42 jours et 16 heures, en 2017.']),
 ('kristin-harila', '50% 0%', 1, [
  'Em 2023, com o guia Tenjen Lama Sherpa, subiu em 92 dias as 14 montanhas de mais de 8 mil metros.',
  'In 2023, with the guide Tenjen Lama Sherpa, she climbed the 14 mountains above 8,000 metres in 92 days.',
  'En 2023, con el guía Tenjen Lama Sherpa, subió en 92 días las 14 montañas de más de 8.000 metros.',
  'En 2023, avec le guide Tenjen Lama Sherpa, elle a gravi en 92 jours les 14 sommets de plus de 8 000 mètres.']),
 ('lynne-cox', '45% 0%', 1, [
  'Nadadora de águas geladas. Em plena Guerra Fria, em 1987, nadou do Alasca até a União Soviética.',
  'A cold-water swimmer. In 1987, in the middle of the Cold War, she swam from Alaska to the Soviet Union.',
  'Nadadora de aguas heladas. En plena Guerra Fría, en 1987, nadó de Alaska a la Unión Soviética.',
  'Nageuse d’eaux glacées. En 1987, en pleine guerre froide, elle a nagé de l’Alaska à l’Union soviétique.']),
 ('marcos-pontes', '50% 0%', 1, [
  'Piloto da Força Aérea. Em 2006, na Estação Espacial Internacional, foi o primeiro brasileiro no espaço.',
  'An Air Force pilot. In 2006, aboard the International Space Station, he became the first Brazilian in space.',
  'Piloto de la Fuerza Aérea. En 2006, en la Estación Espacial Internacional, fue el primer brasileño en el espacio.',
  'Pilote de l’armée de l’air. En 2006, à bord de la Station spatiale internationale, il a été le premier Brésilien dans l’espace.']),
 ('maya-gabeira', '50% 0%', 1, [
  'Quase morreu numa onda em Nazaré, em 2013. Voltou ao mesmo mar e, em 2020, surfou ali uma onda de 22,4 metros.',
  'She almost died in a wave at Nazaré in 2013. She went back to the same sea and, in 2020, surfed a 22.4-metre wave there.',
  'Casi murió en una ola en Nazaré, en 2013. Volvió al mismo mar y, en 2020, surfeó allí una ola de 22,4 metros.',
  'Elle a failli mourir dans une vague à Nazaré, en 2013. Elle est revenue dans la même mer et, en 2020, y a surfé une vague de 22,4 mètres.']),
 ('oleg-kononenko', '50% 0%', 1, [
  'Engenheiro e cosmonauta. Somou 1.111 dias no espaço, em cinco missões, entre 2008 e 2024.',
  'An engineer and cosmonaut. He spent a total of 1,111 days in space over five missions, between 2008 and 2024.',
  'Ingeniero y cosmonauta. Sumó 1.111 días en el espacio, en cinco misiones, entre 2008 y 2024.',
  'Ingénieur et cosmonaute. Il a passé en tout 1 111 jours dans l’espace, en cinq missions, entre 2008 et 2024.']),
 ('peter-habeler', '90% 0%', 1, [
  'Guia de montanha austríaco. Em 1978 chegou ao cume do Everest sem oxigênio engarrafado, depois voltou para casa e seguiu ensinando.',
  'An Austrian mountain guide. In 1978 he reached the summit of Everest without bottled oxygen, then went home and carried on teaching.',
  'Guía de montaña austríaco. En 1978 llegó a la cima del Everest sin oxígeno embotellado; después volvió a casa y siguió enseñando.',
  'Guide de montagne autrichien. En 1978, il a atteint le sommet de l’Everest sans oxygène en bouteille, puis il est rentré chez lui et a continué d’enseigner.']),
 ('reinhold-messner', '50% 0%', 1, [
  'Subiu as 14 montanhas de mais de 8 mil metros, todas sem oxigênio engarrafado. Terminou em 1986.',
  'He climbed the 14 mountains above 8,000 metres, all without bottled oxygen. He finished in 1986.',
  'Subió las 14 montañas de más de 8.000 metros, todas sin oxígeno embotellado. Terminó en 1986.',
  'Il a gravi les 14 sommets de plus de 8 000 mètres, tous sans oxygène en bouteille. Il a terminé en 1986.']),
 ('sydney-possuelo', '50% 0%', 1, [
  'Sertanista. Defendeu que os povos isolados da Amazônia sejam protegidos sem que ninguém force o contato.',
  'A Brazilian backlands explorer. He argued that the isolated peoples of the Amazon should be protected without anyone forcing contact.',
  'Explorador del interior de Brasil. Defendió que los pueblos aislados de la Amazonia sean protegidos sin que nadie fuerce el contacto.',
  'Explorateur de l’intérieur du Brésil. Il a défendu l’idée de protéger les peuples isolés d’Amazonie sans que personne force le contact.']),
 ('sylvia-earle', 'inteira', 1, [
  'Morou no fundo do mar e, em 1979, caminhou nele sozinha, a 381 metros. Criou a Mission Blue para proteger os oceanos.',
  'She lived at the bottom of the sea and, in 1979, walked there alone at 381 metres. She founded Mission Blue to protect the oceans.',
  'Vivió en el fondo del mar y, en 1979, caminó por él sola, a 381 metros. Creó Mission Blue para proteger los océanos.',
  'Elle a vécu au fond de la mer et, en 1979, elle y a marché seule, à 381 mètres. Elle a créé Mission Blue pour protéger les océans.']),
 ('valentina-tereshkova', '50% 0%', 1, [
  'Operária e paraquedista, deu 48 voltas na Terra em junho de 1963. Foi a primeira mulher no espaço.',
  'A factory worker and parachutist, she orbited the Earth 48 times in June 1963. She was the first woman in space.',
  'Obrera y paracaidista, dio 48 vueltas a la Tierra en junio de 1963. Fue la primera mujer en el espacio.',
  'Ouvrière et parachutiste, elle a fait 48 fois le tour de la Terre en juin 1963. Elle a été la première femme dans l’espace.']),
 ('victor-vescovo', '50% 50%', 0, [
  'Desceu ao ponto mais fundo dos cinco oceanos, em 2018 e 2019, no mesmo submarino.',
  'He went down to the deepest point of all five oceans, in 2018 and 2019, in the same submersible.',
  'Bajó al punto más profundo de los cinco océanos, en 2018 y 2019, en el mismo submarino.',
  'Il est descendu au point le plus profond des cinq océans, en 2018 et 2019, dans le même submersible.']),
]
LEG = {  # quando a foto não mostra a pessoa
 'anna-curtenius-roosevelt': ['Na foto, Monte Alegre, no Pará, onde fica a Pedra Pintada.', 'In the photo, Monte Alegre, in Pará, home of Pedra Pintada.', 'En la foto, Monte Alegre, en Pará, donde está Pedra Pintada.', 'Sur la photo, Monte Alegre, au Pará, où se trouve Pedra Pintada.'],
 'bill-stone': ['Na foto, uma descida no Sistema Huautla, no México.', 'In the photo, a descent in Sistema Huautla, in Mexico.', 'En la foto, un descenso en el Sistema Huautla, en México.', 'Sur la photo, une descente dans le Sistema Huautla, au Mexique.'],
 'victor-vescovo': ['Na foto, o submarino dele de volta à superfície.', 'In the photo, his submersible back at the surface.', 'En la foto, su submarino de vuelta en la superficie.', 'Sur la photo, son submersible de retour à la surface.'],
}
T = {
 'h1': ['Exploradores de hoje', 'Today’s explorers', 'Exploradores de hoy', 'Explorateurs d’aujourd’hui'],
 'titulo': ['Exploradores de hoje: quem são e o que fizeram | WAS', 'Today’s explorers: who they are, what they did | WAS', 'Exploradores de hoy: quiénes son y qué hicieron | WAS', 'Explorateurs d’aujourd’hui : qui sont-ils ? | WAS'],
 'desc': ['{n} exploradores vivos do nosso tempo, do fundo do mar ao espaço, com foto, uma frase e a história completa de cada um. Escolha por área.',
          '{n} living explorers of our time, from the bottom of the sea to space, each with a photo, a line and the full story. Browse by field.',
          '{n} exploradores vivos de nuestro tiempo, del fondo del mar al espacio, con foto, una frase y la historia completa. Elija por área.',
          '{n} explorateurs vivants de notre temps, du fond des mers à l’espace, avec une photo, une phrase et leur histoire. Choisissez par domaine.'],
 'abertura': [
  'São {n} pessoas do nosso tempo, do fundo do mar à órbita da Terra. Algumas ainda saem em expedição. Outras já pararam, e hoje escrevem, ensinam ou defendem os lugares que conheceram. Escolha uma área ou toque num nome para ler a história inteira.',
  'Here are {n} people of our own time, from the bottom of the sea to Earth orbit. Some still go on expeditions. Others have stopped, and now write, teach or defend the places they came to know. Choose a field, or tap a name to read the whole story.',
  'Son {n} personas de nuestro tiempo, del fondo del mar a la órbita de la Tierra. Algunas siguen saliendo de expedición. Otras ya pararon, y hoy escriben, enseñan o defienden los lugares que conocieron. Elija un área o toque un nombre para leer la historia completa.',
  'Voici {n} personnes de notre temps, du fond des mers à l’orbite terrestre. Certaines partent encore en expédition. D’autres se sont arrêtées et, aujourd’hui, écrivent, enseignent ou défendent les lieux qu’elles ont connus. Choisissez un domaine ou touchez un nom pour lire toute l’histoire.'],
 'area': ['Área', 'Field', 'Área', 'Domaine'],
 'todas': ['Todas', 'All', 'Todas', 'Tous'],
 'um': ['1 pessoa', '1 person', '1 persona', '1 personne'],
 'varios': ['{n} pessoas', '{n} people', '{n} personas', '{n} personnes'],
 'lista': ['Os exploradores', 'The explorers', 'Los exploradores', 'Les explorateurs'],
 'fim_t': ['Outros caminhos', 'Other paths', 'Otros caminos', 'Autres chemins'],
 'hist': ['Exploradores da História', 'Explorers in History', 'Exploradores de la Historia', 'Explorateurs de l’Histoire'],
 'was': ['Exploradores da WAS', 'WAS explorers', 'Exploradores de la WAS', 'Explorateurs de la WAS'],
 'conf': ['Lista conferida em 28 de dezembro de 2026.', 'List checked on 28 December 2026.', 'Lista revisada el 28 de diciembre de 2026.', 'Liste vérifiée le 28 décembre 2026.'],
}
