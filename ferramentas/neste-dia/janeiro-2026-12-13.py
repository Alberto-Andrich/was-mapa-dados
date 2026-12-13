# Lote de janeiro do "Neste dia" (13/12/2026). Fontes de cada fato: LEIA.md do backup neste-dia-113-2026-12-13.
import json, sys
B = 'v1/neste-dia/'
def fnv(s):
    x = 0x811c9dc5; b = s.encode('utf-16-le')
    for i in range(0, len(b), 2):
        x ^= b[i] | (b[i+1] << 8); x = (x * 0x01000193) & 0xffffffff
    return '%08x' % x

L = {
 'ant': {"u": "/mundo-was/antarctica", "n": ["Antártica", "Antarctica", "Antártida"]},
 'scott': {"u": "/explorers/robert-falcon-scott", "n": ["Robert Falcon Scott"]*3},
 'rondon': {"u": "/explorers/candido-rondon", "n": ["Marechal Rondon", "Marshal Rondon", "Mariscal Rondon"]},
 'gc': {"u": "/destinations/grand-canyon-national-park", "n": ["Parque Nacional do Grand Canyon", "Grand Canyon National Park", "Parque Nacional del Gran Cañón"]},
 'k2': {"u": "/destinations/k2", "n": ["K2"]*3},
 'amund': {"u": "/explorers/roald-amundsen", "n": ["Roald Amundsen"]*3},
 'shack': {"u": "/explorers/ernest-shackleton", "n": ["Ernest Shackleton"]*3},
}
# d, y, k, [pt,en,es,fr], links, (arquivo, w, h, autor, licença)
F = [
("01-02",1886,"nasc",[
 "Nasce Apsley Cherry-Garrard, um dos mais jovens da expedição Terra Nova de Scott, que enfrentou a noite polar para buscar ovos de pinguim-imperador e contou tudo no livro “A pior viagem do mundo”.",
 "Apsley Cherry-Garrard is born; one of the youngest members of Scott's Terra Nova expedition, he crossed the polar night to fetch emperor penguin eggs and told the whole story in “The Worst Journey in the World”.",
 "Nace Apsley Cherry-Garrard, uno de los más jóvenes de la expedición Terra Nova de Scott, que atravesó la noche polar en busca de huevos de pingüino emperador y lo contó en “El peor viaje del mundo”.",
 "Naissance d’Apsley Cherry-Garrard, l’un des plus jeunes de l’expédition Terra Nova de Scott, qui affronta la nuit polaire pour rapporter des œufs de manchot empereur et raconta tout dans « Le Pire Voyage au monde »."],
 ['scott','ant'],("Terra Nova Southern Party by Ponting, 1911.jpg",1600,1216,"Herbert Ponting","Public domain")),
("01-03",1810,"nasc",[
 "Nasce em Dublin Antoine d’Abbadie, que passou cerca de dez anos na Etiópia com o irmão Arnaud medindo montanhas, registrando línguas e mapeando um país então quase desconhecido na Europa.",
 "Antoine d'Abbadie is born in Dublin; he spent about ten years in Ethiopia with his brother Arnaud, measuring mountains, recording languages and mapping a country almost unknown in Europe.",
 "Nace en Dublín Antoine d’Abbadie, que pasó cerca de diez años en Etiopía con su hermano Arnaud midiendo montañas, registrando lenguas y cartografiando un país casi desconocido en Europa.",
 "Naissance à Dublin d’Antoine d’Abbadie, qui passa une dizaine d’années en Éthiopie avec son frère Arnaud à mesurer les montagnes, noter les langues et cartographier un pays presque inconnu en Europe."],
 [],("Recueil. Portraits d'Antoine Thompson d'Abbadie (1810-1897), voyageur - btv1b8509961w.jpg",2934,4296,"Bibliothèque nationale de France","Public domain")),
("01-04",2004,"espaco",[
 "O jipe-robô Spirit, da NASA, pousa na cratera Gusev, em Marte, protegido por airbags; planejado para 90 dias, rodou mais de seis anos e percorreu 7,7 km.",
 "NASA's Spirit rover lands in Gusev crater on Mars, cushioned by airbags; planned for 90 days, it worked for more than six years and drove 7.7 km.",
 "El róver Spirit, de la NASA, aterriza en el cráter Gusev, en Marte, protegido por airbags; previsto para 90 días, funcionó más de seis años y recorrió 7,7 km.",
 "Le rover Spirit de la NASA se pose dans le cratère Gusev, sur Mars, protégé par des airbags ; prévu pour 90 jours, il a fonctionné plus de six ans et parcouru 7,7 km."],
 [],("Gusev Spirit 01.jpg",3787,2823,"NASA/JPL/Cornell","Public domain")),
("01-05",1779,"nasc",[
 "Nasce Zebulon Pike, oficial americano que explorou o alto Mississippi e as Montanhas Rochosas; o Pikes Peak, no Colorado, leva o nome dele, embora ele não tenha chegado ao cume.",
 "Zebulon Pike is born; the American officer explored the upper Mississippi and the Rocky Mountains, and Pikes Peak in Colorado bears his name, although he never reached its summit.",
 "Nace Zebulon Pike, oficial estadounidense que exploró el alto Misisipi y las Montañas Rocosas; el Pikes Peak, en Colorado, lleva su nombre, aunque él no llegó a la cumbre.",
 "Naissance de Zebulon Pike, officier américain qui explora le haut Mississippi et les Rocheuses ; le Pikes Peak, au Colorado, porte son nom, bien qu’il n’en ait jamais atteint le sommet."],
 [],("The brave brigadier general Zebulon M. Pike, who gloriously fell in his countrys (sic) cause April 27th 1813 - J. Kennedy s. LCCN2012645339.jpg",1123,1536,"J. Kennedy (Library of Congress)","Public domain")),
("01-06",1919,"morte",[
 "Morre Theodore Roosevelt em sua casa de Sagamore Hill, Nova York; cinco anos antes, desceu com Rondon o Rio da Dúvida, na Amazônia, viagem que quase lhe custou a vida e deu ao rio o nome de Roosevelt.",
 "Theodore Roosevelt dies at his Sagamore Hill home in New York; five years earlier he had descended the River of Doubt in the Amazon with Rondon, a journey that nearly killed him and gave the river his name.",
 "Muere Theodore Roosevelt en su casa de Sagamore Hill, Nueva York; cinco años antes descendió con Rondon el Río de la Duda, en la Amazonia, un viaje que casi le cuesta la vida y dio al río su nombre.",
 "Mort de Theodore Roosevelt dans sa maison de Sagamore Hill, à New York ; cinq ans plus tôt, il avait descendu avec Rondon le Rio da Dúvida, en Amazonie, un voyage qui faillit lui coûter la vie et donna son nom au fleuve."],
 ['rondon'],("River-doubt-team.jpg",1039,694,"Autor desconhecido","Public domain")),
("01-07",1610,"descob",[
 "Em Pádua, Galileu aponta seu telescópio para Júpiter e vê três “estrelinhas” ao lado do planeta; dias depois, percebe que são luas girando em volta dele, prova de que nem tudo gira em torno da Terra.",
 "In Padua, Galileo points his telescope at Jupiter and sees three small “stars” beside the planet; days later he realises they are moons circling it, proof that not everything revolves around the Earth.",
 "En Padua, Galileo apunta su telescopio a Júpiter y ve tres “estrellitas” junto al planeta; días después comprende que son lunas que giran a su alrededor, prueba de que no todo gira en torno a la Tierra.",
 "À Padoue, Galilée pointe sa lunette vers Jupiter et voit trois petites « étoiles » près de la planète ; quelques jours plus tard, il comprend que ce sont des lunes qui tournent autour d’elle, preuve que tout ne tourne pas autour de la Terre."],
 [],("Justus Sustermans - Portrait of Galileo Galilei, 1636.jpg",2500,3176,"Justus Sustermans","Public domain")),
("01-08",1994,"espaco",[
 "O médico e cosmonauta russo Valeri Polyakov parte para a estação Mir, onde fica 437 dias seguidos estudando o corpo humano no espaço, recorde de permanência contínua que ainda não foi batido.",
 "Russian physician and cosmonaut Valeri Polyakov launches to the Mir station, where he stays 437 days in a row studying the human body in space, a continuous-stay record still unbroken.",
 "El médico y cosmonauta ruso Valeri Polyakov parte hacia la estación Mir, donde permanece 437 días seguidos estudiando el cuerpo humano en el espacio, récord de estancia continua aún no superado.",
 "Le médecin et cosmonaute russe Valeri Poliakov part pour la station Mir, où il reste 437 jours d’affilée à étudier le corps humain dans l’espace, un record de séjour continu toujours invaincu."],
 [],("Cosmonaut Polyakov Watches Discovery's Rendezvous With Mir - GPN-2002-000078.jpg",4116,4176,"NASA","Public domain")),
("01-09",1793,"voo",[
 "O francês Jean-Pierre Blanchard sobe de balão do pátio da prisão de Walnut Street, na Filadélfia, levando uma carta de George Washington, e pousa 46 minutos depois em Nova Jersey: o primeiro voo tripulado das Américas.",
 "Frenchman Jean-Pierre Blanchard rises by balloon from the Walnut Street prison yard in Philadelphia, carrying a letter from George Washington, and lands in New Jersey 46 minutes later: the first crewed flight in the Americas.",
 "El francés Jean-Pierre Blanchard asciende en globo desde el patio de la prisión de Walnut Street, en Filadelfia, con una carta de George Washington, y aterriza 46 minutos después en Nueva Jersey: el primer vuelo tripulado de América.",
 "Le Français Jean-Pierre Blanchard s’élève en ballon depuis la cour de la prison de Walnut Street, à Philadelphie, porteur d’une lettre de George Washington, et se pose 46 minutes plus tard dans le New Jersey : le premier vol habité des Amériques."],
 [],("Goal (i.e., Gaol?), in Walnut Street, Philadelphia LCCN2002718887.jpg",1536,1232,"William Birch & Son (Library of Congress)","Public domain")),
("01-10",1970,"morte",[
 "Morre Pavel Belyayev, piloto de caça que comandou a Voskhod 2, a missão de 1965 em que Alexei Leonov fez a primeira caminhada espacial e foi o primeiro comandante do grupo de cosmonautas soviéticos.",
 "Pavel Belyayev dies; the fighter pilot commanded Voskhod 2, the 1965 mission on which Alexei Leonov made the first spacewalk, and was the first commander of the Soviet cosmonaut corps.",
 "Muere Pavel Beliáyev, piloto de caza que comandó la Vosjod 2, la misión de 1965 en la que Alexéi Leonov hizo la primera caminata espacial y fue el primer comandante del cuerpo de cosmonautas soviéticos.",
 "Mort de Pavel Beliaïev, pilote de chasse qui commanda Voskhod 2, la mission de 1965 où Alexeï Leonov fit la première sortie dans l’espace et fut le premier commandant du corps des cosmonautes soviétiques."],
 [],("Pavel Belyayev and Alexey Leonov 2.jpg",1566,1213,"Sergeev L.V.","CC BY-SA 3.0")),
("01-11",1908,"parque",[
 "Theodore Roosevelt declara o Grand Canyon monumento nacional, protegendo mais de 3.300 km² contra mineração e loteamento; “deixem esta maravilha como está”, defendia. O parque nacional viria em 1919.",
 "Theodore Roosevelt proclaims the Grand Canyon a national monument, shielding more than 3,300 km² from mining and development; “leave it as it is”, he urged. The national park followed in 1919.",
 "Theodore Roosevelt declara el Gran Cañón monumento nacional y protege más de 3.300 km² de la minería y la urbanización; “déjenlo como está”, pedía. El parque nacional llegaría en 1919.",
 "Theodore Roosevelt fait du Grand Canyon un monument national, protégeant plus de 3 300 km² contre les mines et le lotissement ; « laissez-le tel qu’il est », plaidait-il. Le parc national suivit en 1919."],
 ['gc'],("Grand Canyon Mather Point 2013.jpg",4928,3264,"Tuxyso","CC BY-SA 3.0")),
("01-13",1888,"marco",[
 "Trinta e três cientistas, geógrafos e exploradores se reúnem no Cosmos Club, em Washington, e fundam a National Geographic Society para “aumentar e difundir o conhecimento geográfico”.",
 "Thirty-three scientists, geographers and explorers meet at the Cosmos Club in Washington and found the National Geographic Society “for the increase and diffusion of geographic knowledge”.",
 "Treinta y tres científicos, geógrafos y exploradores se reúnen en el Cosmos Club, en Washington, y fundan la National Geographic Society para “aumentar y difundir el conocimiento geográfico”.",
 "Trente-trois scientifiques, géographes et explorateurs se réunissent au Cosmos Club, à Washington, et fondent la National Geographic Society pour « accroître et diffuser le savoir géographique »."],
 [],("Gardiner Greene Hubbard, LCCN2010645713 (cropped).jpg",2991,4512,"Otto Renard","Public domain")),
("01-16",2021,"cume",[
 "Dez montanhistas nepaleses chegam juntos ao cume do K2 e fazem a primeira escalada de inverno da segunda montanha mais alta do mundo, a última das catorze acima de 8.000 m que faltava no inverno; cantaram o hino do Nepal no topo.",
 "Ten Nepali climbers reach the summit of K2 together, making the first winter ascent of the world's second-highest mountain, the last of the fourteen 8,000-metre peaks still unclimbed in winter; they sang Nepal's anthem on top.",
 "Diez montañistas nepalíes llegan juntos a la cumbre del K2 y logran el primer ascenso invernal de la segunda montaña más alta del mundo, la última de las catorce de más de 8.000 m que faltaba en invierno; cantaron el himno de Nepal en la cima.",
 "Dix alpinistes népalais atteignent ensemble le sommet du K2 et signent la première ascension hivernale de la deuxième montagne du monde, le dernier des quatorze 8 000 encore vierge en hiver ; ils ont chanté l’hymne du Népal au sommet."],
 ['k2'],("K2 2006b.jpg",1600,1200,"Svy123","CC BY 3.0")),
("01-17",2002,"vulcao",[
 "O Nyiragongo, no Congo, abre fendas no flanco e esvazia seu lago de lava: rios de lava muito fluida descem até a cidade de Goma, destroem milhares de casas e forçam centenas de milhares a fugir.",
 "Nyiragongo, in Congo, splits open on its flank and drains its lava lake: rivers of very fluid lava run into the city of Goma, destroying thousands of homes and forcing hundreds of thousands to flee.",
 "El Nyiragongo, en el Congo, abre fisuras en su ladera y vacía su lago de lava: ríos de lava muy fluida bajan hasta la ciudad de Goma, destruyen miles de casas y obligan a huir a cientos de miles.",
 "Le Nyiragongo, au Congo, se fend sur son flanc et vide son lac de lave : des coulées très fluides dévalent jusqu’à la ville de Goma, détruisent des milliers de maisons et font fuir des centaines de milliers d’habitants."],
 [],("Lava Lake Nyiragongo 2.jpg",4324,2820,"Cai Tjeenk Willink","CC BY-SA 3.0")),
("01-18",1788,"exped",[
 "O HMS Supply, com Arthur Phillip a bordo, é o primeiro navio da Primeira Frota a entrar na Baía de Botany, na Austrália, depois de oito meses de viagem desde a Inglaterra; a colônia acabaria fundada em Sydney Cove, dias depois.",
 "HMS Supply, carrying Arthur Phillip, is the first ship of the First Fleet to enter Botany Bay, Australia, after eight months at sea from England; the colony would instead be founded at Sydney Cove days later.",
 "El HMS Supply, con Arthur Phillip a bordo, es el primer barco de la Primera Flota en entrar en la bahía de Botany, en Australia, tras ocho meses de viaje desde Inglaterra; la colonia se fundaría días después en Sydney Cove.",
 "Le HMS Supply, avec Arthur Phillip à bord, est le premier navire de la First Fleet à entrer dans Botany Bay, en Australie, après huit mois de mer depuis l’Angleterre ; la colonie sera finalement fondée à Sydney Cove quelques jours plus tard."],
 [],("First Fleet 1788.jpg",5173,3654,"William Bradley","Public domain")),
("01-19",1937,"voo",[
 "Howard Hughes cruza os Estados Unidos, de Los Angeles a Newark, em 7 h 28 min a bordo do H-1, avião de corrida que ele mesmo encomendou; quase desmaiou quando a máscara de oxigênio falhou, mas bateu o próprio recorde por duas horas.",
 "Howard Hughes crosses the United States, from Los Angeles to Newark, in 7 h 28 min in the H-1, a racer he had built for himself; he nearly blacked out when his oxygen mask failed, but beat his own record by two hours.",
 "Howard Hughes cruza Estados Unidos, de Los Ángeles a Newark, en 7 h 28 min a bordo del H-1, avión de carreras que él mismo encargó; casi se desmaya cuando falló su máscara de oxígeno, pero batió su propio récord por dos horas.",
 "Howard Hughes traverse les États-Unis, de Los Angeles à Newark, en 7 h 28 min à bord du H-1, l’avion de course qu’il avait fait construire ; il faillit perdre connaissance quand son masque à oxygène lâcha, mais battit son propre record de deux heures."],
 [],("Hughes H-1 Racer R258Y.jpg",4883,2658,"SDASM Archives","No restrictions")),
("01-20",1910,"nasc",[
 "Nasce em Troppau (hoje Opava, Tchéquia) Joy Adamson, que criou a leoa Elsa no Quênia e a devolveu à natureza; o livro “Nascida livre” mudou a forma como o mundo via os animais selvagens.",
 "Joy Adamson is born in Troppau (now Opava, Czechia); in Kenya she raised the lioness Elsa and returned her to the wild, and her book “Born Free” changed how the world saw wild animals.",
 "Nace en Troppau (hoy Opava, Chequia) Joy Adamson, que crió a la leona Elsa en Kenia y la devolvió a la naturaleza; su libro “Nacida libre” cambió la forma en que el mundo veía a los animales salvajes.",
 "Naissance à Troppau (aujourd’hui Opava, Tchéquie) de Joy Adamson, qui éleva la lionne Elsa au Kenya et la rendit à la vie sauvage ; son livre « Vivre libre » changea le regard du monde sur les animaux sauvages."],
 [],("Meru National Park, Kenya.jpg",3393,1767,"Nina R","CC BY 2.0")),
("01-22",1968,"espaco",[
 "A Apollo 5 leva ao espaço, sem tripulação, o primeiro módulo lunar; em órbita, os motores de descida e de subida são testados com sucesso, e a NASA dispensa um segundo voo de teste a caminho da Lua.",
 "Apollo 5 carries the first lunar module into space, uncrewed; in orbit its descent and ascent engines are tested successfully, and NASA drops a second test flight on the way to the Moon.",
 "La Apolo 5 lleva al espacio, sin tripulación, el primer módulo lunar; en órbita se prueban con éxito los motores de descenso y ascenso, y la NASA prescinde de un segundo vuelo de prueba rumbo a la Luna.",
 "Apollo 5 emporte dans l’espace, sans équipage, le premier module lunaire ; en orbite, ses moteurs de descente et de remontée sont testés avec succès, et la NASA renonce à un second vol d’essai sur la route de la Lune."],
 [],("Early evening launch of Apollo 5 from pad 37B.jpg",2088,2561,"NASA","Public domain")),
("01-24",1848,"descob",[
 "James Marshall vê flocos brilhantes no canal da serraria de John Sutter, em Coloma, na Califórnia: é ouro. A notícia escapa, e no ano seguinte cerca de 100 mil pessoas chegam na Corrida do Ouro.",
 "James Marshall spots shiny flakes in the channel of John Sutter's sawmill at Coloma, California: it is gold. The news gets out, and the next year about 100,000 people pour in for the Gold Rush.",
 "James Marshall ve copos brillantes en el canal del aserradero de John Sutter, en Coloma, California: es oro. La noticia se filtra y al año siguiente llegan unas 100.000 personas con la Fiebre del Oro.",
 "James Marshall repère des paillettes brillantes dans le canal de la scierie de John Sutter, à Coloma, en Californie : c’est de l’or. La nouvelle s’ébruite et, l’année suivante, quelque 100 000 personnes affluent pour la ruée vers l’or."],
 [],("James Marshall, discoverer of gold, at Sutter's Mill LCCN2007676072.jpg",6480,5129,"Library of Congress","Public domain")),
("01-25",1912,"exped",[
 "Amundsen e seus quatro companheiros voltam a Framheim, a base na Baía das Baleias, depois de 99 dias e cerca de 3.000 km de trenó até o polo sul e de volta, sem perder nenhum homem.",
 "Amundsen and his four companions return to Framheim, their base at the Bay of Whales, after 99 days and about 3,000 km by sledge to the South Pole and back, without losing a single man.",
 "Amundsen y sus cuatro compañeros regresan a Framheim, la base en la bahía de las Ballenas, tras 99 días y unos 3.000 km en trineo hasta el polo sur y de vuelta, sin perder a ningún hombre.",
 "Amundsen et ses quatre compagnons rentrent à Framheim, leur base de la baie des Baleines, après 99 jours et environ 3 000 km de traîneau jusqu’au pôle Sud et retour, sans perdre un seul homme."],
 ['amund','ant'],("Amundsen Expedition 1911-1912.jpg",3882,2240,"Autor desconhecido","No restrictions")),
("01-26",1892,"nasc",[
 "Nasce no Texas Bessie Coleman, que, impedida de aprender a voar nos EUA, estudou francês, foi à França e em 1921 se tornou a primeira mulher negra com brevê de piloto; voltou para fazer acrobacias aéreas e inspirar gerações.",
 "Bessie Coleman is born in Texas; barred from flight school in the US, she learned French, went to France and in 1921 became the first Black woman to hold a pilot's licence, returning home to fly air shows and inspire generations.",
 "Nace en Texas Bessie Coleman, que, sin poder aprender a volar en EE. UU., estudió francés, viajó a Francia y en 1921 se convirtió en la primera mujer negra con licencia de piloto; volvió para hacer acrobacias y inspirar a generaciones.",
 "Naissance au Texas de Bessie Coleman qui, privée d’école de pilotage aux États-Unis, apprit le français, partit en France et devint en 1921 la première femme noire titulaire d’un brevet de pilote ; elle revint faire de la voltige et inspirer des générations."],
 [],("Bessie Coleman, c1922.jpg",2544,3774,"Dove & Porter","Public domain")),
("01-27",1967,"espaco",[
 "Um incêndio na cápsula da Apollo 1, durante um ensaio na plataforma em Cabo Kennedy, mata os astronautas Gus Grissom, Ed White e Roger Chaffee; a tragédia levou a NASA a redesenhar a nave antes de voltar a voar com tripulação.",
 "A fire in the Apollo 1 capsule during a launch-pad rehearsal at Cape Kennedy kills astronauts Gus Grissom, Ed White and Roger Chaffee; the tragedy led NASA to redesign the spacecraft before flying crews again.",
 "Un incendio en la cápsula del Apolo 1, durante un ensayo en la plataforma de Cabo Kennedy, mata a los astronautas Gus Grissom, Ed White y Roger Chaffee; la tragedia llevó a la NASA a rediseñar la nave antes de volver a volar con tripulación.",
 "Un incendie dans la capsule d’Apollo 1, lors d’une répétition sur le pas de tir de Cap Kennedy, coûte la vie aux astronautes Gus Grissom, Ed White et Roger Chaffee ; le drame poussa la NASA à repenser le vaisseau avant de refaire voler des équipages."],
 [],("Apollo 1 Grissom, Chaffee and White in simulator.jpg",3806,5423,"NASA","Public domain")),
("01-28",1858,"nasc",[
 "Nasce no País de Gales Edgeworth David, geólogo que, aos 50 anos, liderou a primeira escalada do Monte Érebo, o vulcão ativo da Antártica, e depois chegou ao polo sul magnético com Mawson e Mackay na expedição Nimrod.",
 "Edgeworth David is born in Wales; at 50 the geologist led the first ascent of Mount Erebus, Antarctica's active volcano, and then reached the South Magnetic Pole with Mawson and Mackay on the Nimrod expedition.",
 "Nace en Gales Edgeworth David, geólogo que a los 50 años dirigió la primera ascensión al monte Erebus, el volcán activo de la Antártida, y luego llegó al polo sur magnético con Mawson y Mackay en la expedición Nimrod.",
 "Naissance au pays de Galles d’Edgeworth David, géologue qui, à 50 ans, mena la première ascension du mont Erebus, le volcan actif de l’Antarctique, puis atteignit le pôle Sud magnétique avec Mawson et Mackay lors de l’expédition Nimrod."],
 ['shack','ant'],("Mt Erebus, Antarctica (ASTER).jpg",4224,4846,"NASA/METI/AIST/Japan Space Systems","Public domain")),
("01-29",1873,"nasc",[
 "Nasce em Madri Luigi Amedeo, duque dos Abruzos, alpinista e explorador italiano que fez a primeira escalada do Monte Santo Elias, no Alasca, chegou ao Ártico mais ao norte que qualquer um até então e explorou o Ruwenzori e o K2.",
 "Luigi Amedeo, Duke of the Abruzzi, is born in Madrid; the Italian climber and explorer made the first ascent of Mount Saint Elias in Alaska, pushed farther north in the Arctic than anyone before and explored the Rwenzori and K2.",
 "Nace en Madrid Luis Amadeo, duque de los Abruzos, alpinista y explorador italiano que hizo el primer ascenso al monte San Elías, en Alaska, llegó en el Ártico más al norte que nadie hasta entonces y exploró el Ruwenzori y el K2.",
 "Naissance à Madrid de Louis-Amédée, duc des Abruzzes, alpiniste et explorateur italien qui réussit la première ascension du mont Saint-Élie, en Alaska, poussa dans l’Arctique plus au nord que quiconque avant lui et explora le Ruwenzori et le K2."],
 ['k2'],("Luigi Amedeo, Duke of the Abruzzi.jpg",4836,5980,"Bain News Service","Public domain")),
("01-31",1961,"espaco",[
 "O chimpanzé Ham voa 16 minutos numa cápsula Mercury, a 250 km de altura, e volta vivo ao Atlântico depois de puxar alavancas no espaço; o voo abriu caminho para os astronautas do Projeto Mercury.",
 "Ham the chimpanzee flies 16 minutes in a Mercury capsule, 250 km high, and returns alive to the Atlantic after pulling levers in space; the flight paved the way for the Project Mercury astronauts.",
 "El chimpancé Ham vuela 16 minutos en una cápsula Mercury, a 250 km de altura, y vuelve vivo al Atlántico tras accionar palancas en el espacio; el vuelo abrió camino a los astronautas del Proyecto Mercury.",
 "Le chimpanzé Ham vole 16 minutes dans une capsule Mercury, à 250 km d’altitude, et retombe vivant dans l’Atlantique après avoir actionné des leviers dans l’espace ; ce vol ouvrit la voie aux astronautes du programme Mercury."],
 [],("Chimpanzee Ham in Biopack Couch for MR-2 flight MSFC-6100114.jpg",3000,2287,"NASA","Public domain")),
]
FRN = {'/explorers/robert-falcon-scott':'Robert Falcon Scott','/explorers/candido-rondon':'Maréchal Rondon',
 '/destinations/grand-canyon-national-park':'Parc national du Grand Canyon','/destinations/k2':'K2','/explorers/roald-amundsen':'Roald Amundsen',
 '/explorers/ernest-shackleton':'Ernest Shackleton','/mundo-was/antarctica':'Antarctique'}

d = json.load(open(B+'neste-dia-dados.json')); fr = json.load(open(B+'neste-dia-fr.json'))
have = {(x['d'], x['y']) for x in d['fatos']}
n = 0
for dd, y, k, t, ls, (f, w, h, a, c) in F:
    assert (dd, y) not in have, (dd, y)
    d['fatos'].append({"d": dd, "y": y, "k": k, "t": t[:3], "l": [L[x] for x in ls],
                       "p": {"f": f.replace(' ', '_'), "r": round(w/h, 3), "a": a, "c": c}})
    fr['t'][fnv(t[0])] = t[3]; n += 1
for u, nm in FRN.items(): fr['l'].setdefault(u, nm)
# Explorer 3 (26/03/1958): foto de 528 px trocada pelo gravador de voo reserva da missao (5472 px)
for x in d['fatos']:
    if x['d'] == '03-26' and x['p']['f'] in ('Explorer_III.jpg','Explorer III.jpg'):
        x['p'] = {"f": "Explorer_3_Flight_Recorder.jpg", "r": round(5472/3648, 3), "a": "Sanjay Acharya", "c": "CC BY-SA 4.0"}; print('explorer3 ok')
d['fatos'].sort(key=lambda x: (x['d'], x['y']))
json.dump(d, open(B+'neste-dia-dados.json', 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(fr, open(B+'neste-dia-fr.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('adicionados', n, 'total', len(d['fatos']))
