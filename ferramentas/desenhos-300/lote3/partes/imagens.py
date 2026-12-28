# -*- coding: utf-8 -*-
# Correções feitas depois de olhar cada imagem (28/12/2026). Importar depois de p1 a p4. Vale por cima do que está neles.
import base
D={x["id"]:x for x in base.OB}
EXTRA={}
def c(id,**k):
    for a,v in k.items():
        D[id][a]=base.q(v) if a in ("autor","data","lugar","acervo","titulo","legenda","importa","alt") else v
def fora(id,m): c(id,fora=True,motivo=m)

c("passaros-do-sul-bayer",
legenda=("O pavão, o tucano, o grou e a fênix em chamas dividem um pedaço de céu que mal se vê da Europa. As estrelas foram medidas no mar pelo piloto holandês Pieter Keyser, que partiu para as Índias em 1595 com essa tarefa. Ele anotou cerca de 130 e morreu antes de voltar. Bayer as pôs no atlas em 1603.",
"The peacock, the toucan, the crane and the burning phoenix share a patch of sky that is hard to see from Europe. Their stars were measured at sea by the Dutch pilot Pieter Keyser, who sailed for the Indies in 1595 with that task. He recorded about 130 and died before returning. Bayer put them in his atlas in 1603.",
"El pavo real, el tucán, la grulla y el fénix en llamas comparten un cielo que apenas se ve desde Europa. Sus estrellas las midió en el mar el piloto holandés Pieter Keyser, que zarpó hacia las Indias en 1595 con esa tarea. Anotó unas 130 y murió antes de volver. Bayer las llevó a su atlas en 1603.",
"Le paon, le toucan, la grue et le phénix en flammes partagent un coin de ciel qu’on voit à peine d’Europe. Leurs étoiles furent mesurées en mer par le pilote hollandais Pieter Keyser, parti pour les Indes en 1595 avec cette mission. Il en nota environ 130 et mourut avant le retour. Bayer les mit dans son atlas en 1603."),
alt=("Gravura de mapa celeste com estrelas sobre figuras: um grou, um pavão, um tucano de cabeça para baixo, uma fênix em chamas, uma cobra-d’água e um homem com flechas",
"Engraved star map with stars set on figures: a crane, a peacock, an upside-down toucan, a phoenix in flames, a water snake and a man with arrows",
"Grabado de un mapa celeste con estrellas sobre figuras: una grulla, un pavo real, un tucán cabeza abajo, un fénix en llamas, una serpiente de agua y un hombre con flechas",
"Carte du ciel gravée, étoiles posées sur des figures : une grue, un paon, un toucan tête en bas, un phénix en flammes, un serpent d’eau et un homme tenant des flèches"))

c("estrela-kepler",recorte=[0,0,1,0.965],
alt=("Gravura de mapa do céu com um homem barbudo segurando uma serpente, um escorpião e um arqueiro ao lado, e uma estrela marcada com N no pé do homem",
"Engraved star map with a bearded man holding a serpent, a scorpion and an archer beside him, and a star marked N at the man’s foot",
"Grabado de un mapa del cielo con un hombre barbudo que sujeta una serpiente, un escorpión y un arquero al lado, y una estrella marcada con N en el pie del hombre",
"Carte du ciel gravée : un homme barbu tenant un serpent, un scorpion et un archer à côté, et une étoile marquée N au pied de l’homme"))

D["nova-franca-champlain"]["legenda"]["es"]=D["nova-franca-champlain"]["legenda"]["es"].replace("entonces llamado montañés","entonces llamados montagnais")
c("nova-franca-champlain",
alt=("Mapa gravado do leste do Canadá com rios, lagos, navios e animais do mar; embaixo, à esquerda, dois casais indígenas e uma faixa de plantas e frutos",
"Engraved map of eastern Canada with rivers, lakes, ships and sea animals; at lower left, two Indigenous couples above a strip of plants and fruit",
"Mapa grabado del este de Canadá con ríos, lagos, barcos y animales marinos; abajo a la izquierda, dos parejas indígenas y una franja de plantas y frutos",
"Carte gravée de l’est du Canada avec rivières, lacs, navires et animaux marins ; en bas à gauche, deux couples autochtones et une bande de plantes et de fruits"))

c("plantio-guaman-poma",
alt=("Desenho a tinta de um homem andino que abre a terra com um arado de pé, uma mulher curvada que põe a batata na cova e outra com um malho, sob o sol e a lua",
"Ink drawing of an Andean man opening the soil with a foot plough, a woman bending to place a potato and another holding a mallet, under the sun and the moon",
"Dibujo a tinta de un hombre andino que abre la tierra con un arado de pie, una mujer agachada que coloca la papa y otra con un mazo, bajo el sol y la luna",
"Dessin à l’encre d’un homme andin ouvrant la terre avec une bêche à pied, d’une femme penchée qui pose la pomme de terre et d’une autre tenant un maillet, sous le soleil et la lune"))

c("mapa-selden",
legenda=("Este é um pedaço do mapa, com o mar bem no meio. As linhas finas são rotas de navio, com o rumo da bússola anotado; no mapa inteiro elas saem do porto de Quanzhou, na China. O autor era provavelmente um chinês do Sudeste Asiático. Está em Oxford desde 1659, e só em 2008 notaram o que ele era.",
"This is one part of the map, with the sea right in the middle. The fine lines are shipping routes with compass bearings noted; on the whole map they leave the port of Quanzhou. Its maker was probably a Chinese living in Southeast Asia. It has been in Oxford since 1659, and its nature was noticed only in 2008.",
"Este es un trozo del mapa, con el mar justo en medio. Las líneas finas son rutas de barcos con el rumbo de la brújula anotado; en el mapa entero salen del puerto de Quanzhou, en China. Su autor era probablemente un chino del Sudeste Asiático. Está en Oxford desde 1659, y solo en 2008 notaron lo que era.",
"Voici une partie de la carte, avec la mer en plein milieu. Les fines lignes sont des routes de navires, cap de boussole noté ; sur la carte entière, elles partent du port de Quanzhou, en Chine. L’auteur était sans doute un Chinois d’Asie du Sud-Est. Elle est à Oxford depuis 1659 ; on n’a compris sa valeur qu’en 2008."),
alt=("Trecho de um mapa pintado, gasto pelo tempo, com o mar no centro, montanhas e árvores nas terras, nomes chineses em círculos e linhas finas de rotas",
"Part of a painted, time-worn map with the sea at the centre, mountains and trees on the land, Chinese names in circles and fine route lines",
"Parte de un mapa pintado, gastado por el tiempo, con el mar en el centro, montañas y árboles en las tierras, nombres chinos en círculos y líneas finas de rutas",
"Partie d’une carte peinte, usée par le temps, la mer au centre, montagnes et arbres sur les terres, noms chinois dans des cercles et fines lignes de routes"))

c("nilgai-mansur",
alt=("Pintura de um antílope cinza-escuro de perfil, com chifres curtos, garganta branca e um tufo de pelo no pescoço, dentro de uma moldura de flores coloridas",
"Painting of a dark grey antelope in profile, with short horns, a white throat and a tuft of hair on the neck, inside a border of colourful flowers",
"Pintura de un antílope gris oscuro de perfil, con cuernos cortos, garganta blanca y un mechón de pelo en el cuello, dentro de un marco de flores de colores",
"Peinture d’une antilope gris foncé de profil, à cornes courtes, gorge blanche et touffe de poils au cou, dans une bordure de fleurs colorées"))

c("dodo-savery",
alt=("Pintura de um dodô grande e cinzento no centro, com uma arara vermelha à esquerda, uma arara azul e amarela num galho à direita e patos no chão",
"Painting of a large grey dodo at the centre, with a red macaw on the left, a blue and yellow macaw on a branch on the right and ducks on the ground",
"Pintura de un dodo grande y gris en el centro, con un guacamayo rojo a la izquierda, otro azul y amarillo en una rama a la derecha y patos en el suelo",
"Peinture d’un grand dodo gris au centre, avec un ara rouge à gauche, un ara bleu et jaune sur une branche à droite et des canards au sol"))

c("elefante-rembrandt",
alt=("Desenho a giz preto de um elefante asiático de lado, com a pele cheia de rugas e a tromba dobrada, assinado e datado de 1637",
"Black chalk drawing of an Asian elephant seen from the side, with heavily wrinkled skin and folded trunk, signed and dated 1637",
"Dibujo a tiza negra de un elefante asiático de lado, con la piel muy arrugada y la trompa doblada, firmado y fechado en 1637",
"Dessin à la craie noire d’un éléphant d’Asie vu de côté, à la peau très ridée et à la trompe repliée, signé et daté de 1637"))

fora("mercado-recife-wagener","esperar o Alberto")
c("mercado-recife-wagener",
alt=("Aquarela de uma rua larga com sobrados, vista do alto: grupos de africanos escravizados, quase sem roupa, sentados e de pé, entre homens europeus de chapéu, dois cavalos e moradores nas sacadas",
"Watercolour of a wide street of tall houses, seen from above: groups of enslaved Africans, almost unclothed, sitting and standing, among European men in hats, two horses and residents on balconies",
"Acuarela de una calle ancha con casas altas, vista desde arriba: grupos de africanos esclavizados, casi sin ropa, sentados y de pie, entre hombres europeos con sombrero, dos caballos y vecinos en los balcones",
"Aquarelle d’une large rue bordée de hautes maisons, vue d’en haut : des groupes d’Africains réduits en esclavage, presque nus, assis et debout, parmi des Européens en chapeau, deux chevaux et des habitants aux balcons"))

fora("capivara-post","licença da foto não confirmada: a foto mostra a moldura e foi feita por um visitante (nota do lote: Sailko, conferir); a página do Commons não abriu. Confirmada a licença e o crédito, volta com o recorte")
c("capivara-post",recorte=[0.099,0.137,0.812,0.728],
legenda=("Uma capivara para numa pedra à beira do rio São Francisco, perto de um cacto alto. Na outra margem está o forte Maurício, erguido pelos holandeses em 1637, em Alagoas. Post pintou no Brasil, a serviço de Maurício de Nassau. No século 19 o Louvre registrou a tela como paisagem do Senegal.",
"A capybara stands on a rock at the edge of the São Francisco river, near a tall cactus. On the far bank stands Fort Maurits, built by the Dutch in 1637, in Alagoas. Post was painting in Brazil, in the service of Johan Maurits. In the 19th century the Louvre listed the canvas as a landscape of Senegal.",
"Un capibara se detiene en una piedra a la orilla del río São Francisco, cerca de un cactus alto. En la otra orilla está el fuerte Mauricio, levantado por los holandeses en 1637, en Alagoas. Post pintaba en Brasil, al servicio de Mauricio de Nassau. En el siglo XIX el Louvre registró el cuadro como paisaje de Senegal.",
"Un capybara se tient sur un rocher au bord du fleuve São Francisco, près d’un grand cactus. Sur l’autre rive se dresse le fort Maurice, bâti par les Hollandais en 1637, dans l’Alagoas. Post peignait au Brésil, au service de Jean-Maurice de Nassau. Au XIXe siècle, le Louvre inventoria la toile comme un paysage du Sénégal."),
alt=("Pintura de um rio largo sob céu nublado, com um cacto alto e uma capivara sobre pedras em primeiro plano e um forte no morro da outra margem",
"Painting of a wide river under a cloudy sky, with a tall cactus and a capybara on rocks in the foreground and a fort on the hill across the water",
"Pintura de un río ancho bajo un cielo nublado, con un cactus alto y un capibara sobre piedras en primer plano y un fuerte en el cerro de la otra orilla",
"Peinture d’un large fleuve sous un ciel nuageux, avec un grand cactus et un capybara sur des rochers au premier plan et un fort sur la colline d’en face"))

c("mohua-gilsemans",recorte=[0.005,0.025,0.985,0.955],
alt=("Desenho a tinta com uma canoa maori cheia de remadores em primeiro plano; ao fundo, dois navios holandeses que atiram, cercados de canoas, e montanhas em volta da baía",
"Ink drawing with a Māori canoe full of paddlers in the foreground; behind, two Dutch ships firing, surrounded by canoes, and mountains around the bay",
"Dibujo a tinta con una canoa maorí llena de remeros en primer plano; al fondo, dos barcos holandeses que disparan, rodeados de canoas, y montañas alrededor de la bahía",
"Dessin à l’encre avec une pirogue māori pleine de pagayeurs au premier plan ; derrière, deux navires hollandais qui tirent, entourés de pirogues, et des montagnes autour de la baie"))

c("frutas-do-brasil-eckhout",
importa=("Para quase todo europeu, abacaxi, caju e maracujá eram notícia de viajante. Eckhout mostrou as frutas inteiras e cortadas, com folha e flor, e a série virou um inventário pintado do que crescia na colônia.",
"To almost every European, pineapple, cashew and passion fruit were travellers’ tales. Eckhout showed fruit whole and cut open, with leaf and flower, and the series became a painted inventory of what grew in the colony.",
"Para casi todo europeo, piña, marañón y maracuyá eran cosa de viajeros. Eckhout mostró las frutas enteras y cortadas, con hoja y flor, y la serie quedó como inventario pintado de lo que crecía en la colonia.",
"Pour les Européens, ananas, cajou et fruit de la passion étaient des récits de voyageurs. Eckhout montra les fruits entiers et coupés, avec feuille et fleur, et la série devint un inventaire peint de la colonie."),
alt=("Pintura com melancia cortada, abacaxi, cajus, maracujás com a flor e um cesto de laranjas sobre uma mureta, diante de um céu nublado",
"Painting of a cut watermelon, a pineapple, cashew apples, passion fruit with its flower and a basket of oranges on a ledge, against a cloudy sky",
"Pintura con una sandía cortada, una piña, marañones, maracuyás con su flor y una cesta de naranjas sobre un muro bajo, ante un cielo nublado",
"Peinture d’une pastèque coupée, d’un ananas, de pommes de cajou, de fruits de la passion avec leur fleur et d’un panier d’oranges sur un muret, devant un ciel nuageux"))

fora("lua-hevelius","anjinhos nus de frente nos quatro cantos da prancha; as regras vetam nudez de criança e o recorte cortaria a Lua. Trocar por outra prancha do mesmo livro, ou o Alberto decide")
c("lua-hevelius",data="1645, publicado em 1647|1645, published in 1647|1645, publicado en 1647|1645, publiée en 1647".split("|"),
legenda=("Hevelius era de Gdansk e passou anos olhando a Lua do telhado de casa. Em 1647 publicou um livro inteiro sobre ela, a Selenographia. Neste mapa ele a tratou como um país: serras, ilhas e mares, com nomes tirados da Terra, como Sicília e Mar Mediterrâneo. Hoje se sabe que ali não há água.",
"Hevelius came from Gdansk and spent years watching the Moon from the roof of his house. In 1647 he published a whole book about it, the Selenographia. On this map he treated it like a country: ranges, islands and seas, with names taken from the Earth, such as Sicily and the Mediterranean. We now know there is no sea there.",
"Hevelius era de Gdansk y pasó años mirando la Luna desde el tejado de su casa. En 1647 publicó un libro entero sobre ella, la Selenographia. En este mapa la trató como un país: sierras, islas y mares, con nombres tomados de la Tierra, como Sicilia y mar Mediterráneo. Hoy se sabe que allí no hay mares.",
"Hevelius était de Gdansk et passa des années à regarder la Lune depuis le toit de sa maison. En 1647 il publia un livre entier sur elle, la Selenographia. Sur cette carte, il la traita comme un pays : montagnes, îles et mers, aux noms pris à la Terre, comme Sicile et Méditerranée. Il n’y a pourtant pas de mer."),
alt=("Mapa gravado da Lua como se fosse um país, com serras, ilhas e mares com nomes em latim, e anjinhos segurando faixas nos cantos",
"Engraved map of the Moon drawn like a country, with ranges, islands and seas named in Latin, and cherubs holding banners in the corners",
"Mapa grabado de la Luna como si fuera un país, con sierras, islas y mares con nombres en latín, y angelitos con telas en las esquinas",
"Carte gravée de la Lune dessinée comme un pays, avec montagnes, îles et mers nommées en latin, et des angelots tenant des draperies dans les coins"))

D["concha-rembrandt"]["legenda"]["pt"]=D["concha-rembrandt"]["legenda"]["pt"].replace("Um cone-marmoreado,","Um cone marmóreo,")
c("concha-rembrandt",
alt=("Gravura de uma concha em forma de cone, com manchas claras separadas por linhas escuras, deitada diante de um fundo preto",
"Etching of a cone-shaped shell with pale spots divided by dark lines, lying in front of a black background",
"Grabado de una caracola en forma de cono, con manchas claras separadas por líneas oscuras, tendida ante un fondo negro",
"Gravure d’un coquillage en forme de cône, à taches claires séparées par des lignes sombres, posé devant un fond noir"))

c("shah-jahan-rembrandt",
alt=("Desenho a pena e aguada marrom de um homem de barba e turbante com pluma, de pé e de perfil, apoiado numa espada, com um segundo estudo dos sapatos ao lado",
"Pen and brown wash drawing of a bearded man in a plumed turban, standing in profile and resting on a sword, with a second study of his shoes beside him",
"Dibujo a pluma y aguada marrón de un hombre con barba y turbante con pluma, de pie y de perfil, apoyado en una espada, con un segundo estudio de los zapatos al lado",
"Dessin à la plume et au lavis brun d’un homme barbu au turban à plume, debout de profil, appuyé sur une épée, avec une seconde étude de ses chaussures à côté"))

for l,a,b in (("pt","descia o Volga inteiro até","descia o Volga até"),("en","down the whole Volga to","down the Volga to"),("es","bajaba todo el Volga hasta","bajaba por el Volga hasta"),("fr","descendait toute la Volga jusqu’à","descendait la Volga jusqu’à")):
    assert a in D["volga-olearius"]["legenda"][l]; D["volga-olearius"]["legenda"][l]=D["volga-olearius"]["legenda"][l].replace(a,b)
c("volga-olearius",recorte=[0.012,0.012,0.972,0.968],
alt=("Mapa impresso e colorido à mão do rio Volga em dois trechos, com um quadro da foz em Astracã e uma cena de mercadores com camelos no alto",
"Printed, hand-coloured map of the Volga River in two sections, with an inset of its mouth at Astrakhan and a scene of merchants with camels at the top",
"Mapa impreso y coloreado a mano del río Volga en dos tramos, con un recuadro de la desembocadura en Astracán y una escena de mercaderes con camellos arriba",
"Carte imprimée et coloriée à la main de la Volga en deux tronçons, avec un encadré de son embouchure à Astrakhan et une scène de marchands et de chameaux en haut"))

c("saturno-huygens",recorte=[0.015,0.01,0.97,0.98],
legenda=("Galileu tinha visto Saturno com duas orelhas, que depois sumiram, e ninguém entendia por quê. Nesta folha, Huygens copiou à mão os desenhos que o francês Gassendi fez do planeta entre 1633 e 1645, com as datas. A resposta dele foi um anel inclinado, que da Terra se vê ora aberto, ora de lado. Publicou em 1659.",
"Galileo had seen Saturn with two ears that later vanished, and nobody understood why. On this sheet Huygens copied by hand the drawings that the Frenchman Gassendi made of the planet between 1633 and 1645, with their dates. His answer was a tilted ring, seen from Earth now open, now edge-on. He published it in 1659.",
"Galileo había visto a Saturno con dos orejas que luego desaparecieron, y nadie entendía por qué. En esta hoja, Huygens copió a mano los dibujos que el francés Gassendi hizo del planeta entre 1633 y 1645, con sus fechas. Su respuesta fue un anillo inclinado, que desde la Tierra se ve abierto o de canto. La publicó en 1659.",
"Galilée avait vu Saturne avec deux oreilles, qui disparurent ensuite, et personne ne comprenait pourquoi. Sur cette feuille, Huygens copia les dessins que le Français Gassendi fit de la planète entre 1633 et 1645, avec leurs dates. Sa réponse fut un anneau incliné, vu de la Terre tantôt ouvert, tantôt par la tranche. Il la publia en 1659."),
importa=("Aqui se vê alguém pensando com a pena. Um mistério de mais de quarenta anos se resolveu comparando o que outros tinham visto, e a sonda que pousou em Titã, em 2005, levou o nome de Huygens.",
"Here we watch someone thinking with a pen. A puzzle more than forty years old was solved by comparing what others had seen, and the probe that landed on Titan in 2005 carried Huygens’s name.",
"Aquí se ve a alguien pensando con la pluma. Un misterio de más de cuarenta años se resolvió comparando lo que otros habían visto, y la sonda que se posó en Titán en 2005 llevaba el nombre de Huygens.",
"On voit ici quelqu’un penser la plume à la main. Une énigme de plus de quarante ans se résolut en comparant ce que d’autres avaient vu, et la sonde posée sur Titan en 2005 portait le nom de Huygens."),
alt=("Folha manuscrita com um canto queimado e nove desenhos de Saturno a tinta: um disco com duas bolinhas, uma elipse, um disco com alças",
"Handwritten sheet with one burnt corner and ink drawings of Saturn: a disc with two small balls, an ellipse, a disc with handles",
"Hoja manuscrita con una esquina quemada y dibujos de Saturno a tinta: un disco con dos bolitas, una elipse, un disco con asas",
"Feuille manuscrite au coin brûlé avec des dessins de Saturne à l’encre : un disque et deux petites boules, une ellipse, un disque à anses"))
D["saturno-huygens"]["alt"]["pt"]=D["saturno-huygens"]["alt"]["pt"].replace("nove desenhos","desenhos")
EXTRA["saturno-huygens"]=[("https://dbnl.org/tekst/huyg003oeuv15_01/huyg003oeuv15_01_0064.php","Obras completas de Huygens: a folha em que ele copiou as figuras de Saturno de Gassendi, com as datas")]

fora("fogo-da-terra-kircher","o arquivo não é a prancha do fogo: o letreiro diz que é o sistema das águas subterrâneas; as cores são modernas e há marca-d’água apagada de banco de imagens. Trocar por uma digitalização limpa do Pyrophylaciorum")
c("fogo-da-terra-kircher",
alt=("Gravura com cores modernas da Terra em corte, com um fogo no centro, canais de água que se ramificam até o mar e cabeças que sopram ventos nos cantos",
"Engraving with modern colours of the Earth in section, with a fire at the centre, water channels branching out to the sea and heads blowing winds in the corners",
"Grabado con colores modernos de la Tierra en corte, con un fuego en el centro, canales de agua que se ramifican hasta el mar y cabezas que soplan vientos en las esquinas",
"Gravure aux couleurs modernes de la Terre en coupe, un feu au centre, des canaux d’eau ramifiés jusqu’à la mer et des têtes soufflant les vents dans les coins"))

c("vesuvio-kircher",
alt=("Gravura do Vesúvio aberto em corte, com fogo no fundo e três colunas de fumaça saindo da cratera, e embaixo árvores, o povoado de Portici e o mar",
"Engraving of Vesuvius cut open, with fire at the bottom and three columns of smoke leaving the crater, and below it trees, the village of Portici and the sea",
"Grabado del Vesubio abierto en corte, con fuego en el fondo y tres columnas de humo que salen del cráter, y abajo árboles, el pueblo de Portici y el mar",
"Gravure du Vésuve ouvert en coupe, du feu au fond et trois colonnes de fumée sortant du cratère, avec en bas des arbres, le village de Portici et la mer"))

c("torre-de-porcelana-nieuhof",recorte=[0.03,0.13,0.942,0.83],
alt=("Gravura de um pagode alto de muitos andares, com sinos nas pontas dos telhados, entre pátios murados cheios de gente miúda e montanhas pontudas ao fundo",
"Engraving of a tall many-storeyed pagoda with bells on the roof tips, among walled courtyards full of tiny people, with sharp mountains behind",
"Grabado de una pagoda alta de muchos pisos, con campanas en las puntas de los tejados, entre patios amurallados llenos de gente diminuta y montañas puntiagudas al fondo",
"Gravure d’une haute pagode à nombreux étages, des cloches au bout des toits, entre des cours murées pleines de petits personnages et des montagnes pointues au fond"))

c("paraiba-vingboons",tema="navios",
titulo=("A Paraíba vista do rio","Paraíba seen from the river","Paraíba vista desde el río","La Paraíba vue du fleuve"),
lugar=("Rio Paraíba e João Pessoa, Brasil","Paraíba River and João Pessoa, Brazil","Río Paraíba y João Pessoa, Brasil","Fleuve Paraíba et João Pessoa, Brésil"),
legenda=("Os holandeses tomaram a Paraíba em 1634 e deram à cidade o nome de Frederikstad. É a João Pessoa de hoje. As letras na paisagem mostram a cidade no alto, o convento de São Francisco, o forte e o armazém junto ao rio. Vingboons pintou a vista em Amsterdã, cerca de trinta anos depois da conquista.",
"The Dutch took Paraíba in 1634 and named its town Frederikstad. It is today’s João Pessoa. Letters in the landscape point out the town on the hill, the convent of Saint Francis, the fort and the warehouse by the river. Vingboons painted the view in Amsterdam, some thirty years after the conquest.",
"Los holandeses tomaron Paraíba en 1634 y llamaron a la ciudad Frederikstad. Es la actual João Pessoa. Las letras del paisaje señalan la ciudad en lo alto, el convento de San Francisco, el fuerte y el almacén junto al río. Vingboons pintó la vista en Ámsterdam, unos treinta años después de la conquista.",
"Les Hollandais prirent la Paraíba en 1634 et donnèrent à la ville le nom de Frederikstad. C’est João Pessoa aujourd’hui. Des lettres dans le paysage signalent la ville sur la hauteur, le couvent Saint-François, le fort et l’entrepôt au bord du fleuve. Vingboons peignit la vue à Amsterdam, une trentaine d’années après la conquête."),
alt=("Aquarela de um rio largo com navios e barcos a vela, uma palmeira à direita e, na outra margem, uma cidade baixa entre a mata",
"Watercolour of a wide river with ships and sailing boats, a palm tree on the right and, on the far bank, a low town among the woods",
"Acuarela de un río ancho con navíos y barcos de vela, una palmera a la derecha y, en la otra orilla, una ciudad baja entre el bosque",
"Aquarelle d’un large fleuve avec navires et voiliers, un palmier à droite et, sur l’autre rive, une ville basse au milieu des bois"))
EXTRA["paraiba-vingboons"]=[("https://www.atlasofmutualheritage.nl/page/7381/view-of-paraiba","a ficha desta vista: cidade, convento de São Francisco, forte junto ao rio e armazém")]

c("potala-grueber",recorte=[0.035,0.03,0.945,0.94],
importa=("Por muito tempo, quem na Europa quis imaginar Lhasa recorreu a esta folha. Por trás dela há 214 dias de estrada entre Pequim e Agra, por cima do Himalaia, pagos com a vida de um dos dois.",
"For a long time, Europeans who wanted to picture Lhasa turned to this sheet. Behind it lie 214 days on the road from Beijing to Agra, over the Himalaya, which cost one of the two his life.",
"Durante mucho tiempo, quien en Europa quiso imaginar Lhasa recurrió a esta hoja. Detrás de ella hay 214 días de camino entre Pekín y Agra, por encima del Himalaya, pagados con la vida de uno de los dos.",
"Longtemps, qui voulait en Europe imaginer Lhassa se tourna vers cette feuille. Derrière elle, il y a 214 jours de route entre Pékin et Agra, par-dessus l’Himalaya, payés de la vie de l’un des deux hommes."),
alt=("Gravura de um palácio fortificado no alto de um morro rochoso, com gente a pé e a cavalo e uma carruagem no caminho embaixo",
"Engraving of a fortified palace on top of a rocky hill, with people on foot and on horseback and a carriage on the road below",
"Grabado de un palacio fortificado en lo alto de un cerro rocoso, con gente a pie y a caballo y un carruaje en el camino de abajo",
"Gravure d’un palais fortifié au sommet d’une colline rocheuse, avec des gens à pied et à cheval et une voiture sur le chemin en contrebas"))

c("benin-dapper",
alt=("Gravura de um cortejo com um rei a cavalo, músicos, felinos presos por correntes e guerreiros com lanças, diante de um palácio com torres de pássaros no topo",
"Engraving of a procession with a king on horseback, musicians, big cats on chains and warriors with spears, in front of a palace whose towers are topped with birds",
"Grabado de un cortejo con un rey a caballo, músicos, felinos con cadenas y guerreros con lanzas, ante un palacio con torres rematadas por pájaros",
"Gravure d’un cortège avec un roi à cheval, des musiciens, des fauves enchaînés et des guerriers à lances, devant un palais aux tours surmontées d’oiseaux"))

c("tanger-hollar",
alt=("Gravura de Tânger vista de dentro, com casas de telhado bem juntas, cavalos numa rua e, no alto do morro, a muralha e o castelo",
"Etching of Tangier seen from inside, with tiled houses close together, horses in a street and, on top of the hill, the wall and the castle",
"Grabado de Tánger vista desde dentro, con casas de tejado muy juntas, caballos en una calle y, en lo alto del cerro, la muralla y el castillo",
"Gravure de Tanger vue de l’intérieur, avec des maisons à toit de tuiles serrées, des chevaux dans une rue et, en haut de la colline, le rempart et le château"))

for l,a,b in (("pt","Vermeer assinou a tela em 1669.","A tela traz a data de 1669."),("en","Vermeer dated the canvas 1669.","The canvas bears the date 1669."),("es","Vermeer fechó el cuadro en 1669.","El cuadro lleva la fecha de 1669."),("fr","Vermeer data la toile de 1669.","La toile porte la date de 1669.")):
    assert a in D["geografo-vermeer"]["legenda"][l]; D["geografo-vermeer"]["legenda"][l]=D["geografo-vermeer"]["legenda"][l].replace(a,b)

fora("eclipse-no-siao","licença da foto não confirmada: a página do Commons não abriu e a busca não achou prova. Se for mesmo CC BY-SA 4.0, com crédito a Françoise Foliot, volta como está")
c("eclipse-no-siao",
alt=("Aquarela com o rei do Sião numa janela, jesuítas de preto sentados em roda, cortesãos curvados até o chão e uma luneta que projeta o Sol meio coberto",
"Watercolour with the king of Siam at a window, Jesuits in black seated in a circle, courtiers bowing to the ground and a telescope projecting the half-covered Sun",
"Acuarela con el rey de Siam en una ventana, jesuitas de negro sentados en corro, cortesanos inclinados hasta el suelo y un telescopio que proyecta el Sol medio cubierto",
"Aquarelle avec le roi de Siam à une fenêtre, des jésuites en noir assis en cercle, des courtisans prosternés et une lunette qui projette le Soleil à demi couvert"))

c("baleeiros-storck",recorte=[0.012,0.02,0.98,0.953],
alt=("Pintura de uma baleia grande e escura na água, com um bote de arpoadores ao lado, um navio holandês atrás e montanhas nevadas com cabanas na praia",
"Painting of a large dark whale in the water, with a boat of harpooners beside it, a Dutch ship behind and snowy mountains with huts on the shore",
"Pintura de una ballena grande y oscura en el agua, con un bote de arponeros al lado, un barco holandés detrás y montañas nevadas con cabañas en la playa",
"Peinture d’une grande baleine sombre dans l’eau, avec un canot de harponneurs à côté, un navire hollandais derrière et des montagnes enneigées avec des cabanes sur le rivage"))

c("constantinopla-piri-reis",recorte=[0.045,0.083,0.872,0.852],
alt=("Mapa manuscrito de Constantinopla, com milhares de casinhas a tinta dos dois lados da água, ilhas de contorno colorido e uma rosa dos ventos no centro",
"Manuscript map of Constantinople, with thousands of tiny houses in ink on both sides of the water, islands outlined in colour and a compass rose at the centre",
"Mapa manuscrito de Constantinopla, con miles de casitas a tinta a ambos lados del agua, islas de contorno coloreado y una rosa de los vientos en el centro",
"Carte manuscrite de Constantinople, avec des milliers de petites maisons à l’encre des deux côtés de l’eau, des îles au contour coloré et une rose des vents au centre"))

c("mangazeia-witsen",ano=1710,seculo="Século 18",epoca="s18",
data=("início do século 18, publicada em 1785","early 18th century, published in 1785","comienzos del siglo XVIII, publicado en 1785","début du XVIIIe siècle, publiée en 1785"),
autor=("Gravador desconhecido, para o livro de Nicolaas Witsen","Unknown engraver, for Nicolaas Witsen’s book","Grabador desconocido, para el libro de Nicolaas Witsen","Graveur inconnu, pour le livre de Nicolaas Witsen"),
legenda=("Mangazeia enriqueceu no norte da Sibéria vendendo zibelina e marfim de morsa. Em 1619 o czar proibiu o caminho pelo mar gelado, e a cidade definhou. O povo se mudou para uma nova Mangazeia, no rio Ienissei, que é a desta gravura. Witsen encomendou pranchas para reeditar o livro, mas esta só saiu em 1785, depois da morte dele.",
"Mangazeya grew rich in northern Siberia selling sable and walrus ivory. In 1619 the tsar banned the route through the frozen sea, and the town withered. Its people moved to a new Mangazeya on the Yenisei river, the one in this print. Witsen ordered plates for a new edition, but this one came out only in 1785, after his death.",
"Mangazeya se enriqueció en el norte de Siberia vendiendo marta cibelina y marfil de morsa. En 1619 el zar prohibió la ruta por el mar helado, y la ciudad decayó. Su gente se mudó a una nueva Mangazeya, en el río Yeniséi, la de este grabado. Witsen encargó láminas para reeditar su libro; esta salió en 1785, tras su muerte.",
"Mangazeïa s’enrichit au nord de la Sibérie en vendant zibeline et ivoire de morse. En 1619 le tsar interdit la route de la mer glacée, et la ville dépérit. Ses habitants gagnèrent une nouvelle Mangazeïa, sur l’Ienisseï, celle de cette gravure. Witsen commanda des planches pour rééditer son livre, mais celle-ci ne parut qu’en 1785, après sa mort."),
alt=("Gravura de uma vila na Sibéria: um forte quadrado de madeira com torres, casas espalhadas, um rio largo com um veleiro e, na outra margem, um mosteiro cercado",
"Engraving of a town in Siberia: a square wooden fort with towers, scattered houses, a wide river with a sailing boat and, on the other bank, a fenced monastery",
"Grabado de una villa en Siberia: un fuerte cuadrado de madera con torres, casas dispersas, un río ancho con un velero y, en la otra orilla, un monasterio cercado",
"Gravure d’une bourgade de Sibérie : un fort carré en bois avec des tours, des maisons éparses, un large fleuve avec un voilier et, sur l’autre rive, un monastère enclos"))
EXTRA["mangazeia-witsen"]=[("https://resources.huygens.knaw.nl/retroboeken/witsen/english_illustrations.html","lista das pranchas do livro de Witsen: Turgansk ou Nova Mangazeia (nº 106) só na edição de 1785; pranchas encomendadas para a terceira edição")]

c("barco-shitao",recorte=[0.023,0.022,0.84,0.953],
alt=("Pintura a tinta e cores leves de uma pessoa de pé num barco pequeno, sob uma montanha enorme e inclinada, com um poema em chinês no alto",
"Painting in ink and light colours of a person standing in a small boat beneath a huge leaning mountain, with a poem in Chinese at the top",
"Pintura a tinta y colores suaves de una persona de pie en una barca pequeña, bajo una montaña enorme e inclinada, con un poema en chino arriba",
"Peinture à l’encre et couleurs légères d’une personne debout dans une petite barque, sous une énorme montagne penchée, avec un poème en chinois en haut"))

c("bichinhos-leeuwenhoek",data=("1695, observação de 1692","1695, observed in 1692","1695, observación de 1692","1695, observation de 1692"),
legenda=("Procure as figuras A, B, C e D, embaixo à direita: os risquinhos são bactérias. Leeuwenhoek, morador de Delft, sem diploma, as tirou de entre os próprios molares em 1692 e olhou com lente sua. Estavam no fundo da boca, onde, segundo ele, o café quente não chegava. O resto da prancha é o estudo de uma enguia.",
"Look for figures A to D at lower right: the little strokes are bacteria. Leeuwenhoek, a Delft man with no degree, took them from between his own molars in 1692 and used a lens he had made. They lived at the back, where, he said, hot coffee did not reach. The rest of the plate studies an eel.",
"Busque las figuras A a D, abajo a la derecha: las rayitas son bacterias. Leeuwenhoek, un vecino de Delft sin título, las sacó de entre sus propias muelas en 1692 y las miró con una lente suya. Estaban al fondo de la boca, donde, según él, no llegaba el café caliente. El resto de la lámina estudia una anguila.",
"Cherchez les figures A à D, en bas à droite : les petits traits sont des bactéries. Leeuwenhoek, un habitant de Delft sans diplôme, les prit entre ses propres molaires en 1692 et les regarda avec une lentille de sa fabrication. Elles vivaient au fond, où, disait-il, le café chaud n’arrivait pas. Le reste de la planche étudie une anguille."),
importa=("O microscópio abriu um mundo que cabia dentro da boca. Numa carta de 1683 ele fez a primeira descrição de bactérias que ninguém contesta; aqui, nove anos depois, voltou aos mesmos dentes para conferir.",
"The microscope opened a world that fitted inside the mouth. In a letter of 1683 he gave the first undisputed description of bacteria; here, nine years later, he went back to the same teeth to check.",
"El microscopio abrió un mundo que cabía en la boca. En una carta de 1683 hizo la primera descripción de bacterias que nadie discute; aquí, nueve años después, volvió a los mismos dientes para comprobar.",
"Le microscope ouvrit un monde qui tenait dans la bouche. Dans une lettre de 1683, il donna la première description incontestée de bactéries ; ici, neuf ans plus tard, il revint aux mêmes dents pour vérifier."),
alt=("Prancha gravada com várias figuras numeradas: um verme com ganchos, partes de uma enguia, uma seringa de vidro e, embaixo à direita, risquinhos marcados A, B, C e D",
"Engraved plate with several numbered figures: a worm with hooks, parts of an eel, a glass syringe and, at lower right, little strokes marked A, B, C and D",
"Lámina grabada con varias figuras numeradas: un gusano con ganchos, partes de una anguila, una jeringa de vidrio y, abajo a la derecha, rayitas marcadas A, B, C y D",
"Planche gravée avec plusieurs figures numérotées : un ver à crochets, des parties d’anguille, une seringue de verre et, en bas à droite, de petits traits marqués A, B, C et D"))
EXTRA["bichinhos-leeuwenhoek"]=[("https://dbnl.org/tekst/leeu027alle09_01/leeu027alle09_01_0005.php","a carta de 16 de setembro de 1692 e o que cada figura desta prancha mostra")]

c("castor-codex-canadensis",recorte=[0,0,0.972,1],
legenda=("O jesuíta Louis Nicolas passou onze anos na Nova França e aprendeu algonquino. Andou do lago Superior até Sept-Îles, no golfo do São Lourenço. No alto da página estão a lontra, nika, e o castor, amic, com os nomes que ouviu lá; embaixo, duas focas. Desenhou de volta à França, de memória e com a ajuda de gravuras.",
"The Jesuit Louis Nicolas spent eleven years in New France and learned Algonquin. He travelled from Lake Superior to Sept-Îles, on the Gulf of Saint Lawrence. At the top of the page are the otter, nika, and the beaver, amic, with the names he heard there; below, two seals. He drew them back in France, from memory and from prints.",
"El jesuita Louis Nicolas pasó once años en la Nueva Francia y aprendió algonquino. Anduvo del lago Superior hasta Sept-Îles, en el golfo de San Lorenzo. Arriba en la página están la nutria, nika, y el castor, amic, con los nombres que oyó allí; abajo, dos focas. Los dibujó de vuelta en Francia, de memoria y con ayuda de grabados.",
"Le jésuite Louis Nicolas passa onze ans en Nouvelle-France et apprit l’algonquin. Il alla du lac Supérieur à Sept-Îles, sur le golfe du Saint-Laurent. En haut de la page, la loutre, nika, et le castor, amic, avec les noms entendus sur place ; en bas, deux phoques. Il les dessina de retour en France, de mémoire et à l’aide de gravures."),
alt=("Página de manuscrito com desenhos a tinta e aguada azul: uma lontra comendo um peixe, um castor de dentes grandes e duas focas pintadas, com os nomes ao lado",
"Manuscript page with drawings in ink and blue wash: an otter eating a fish, a beaver with big teeth and two spotted seals, with their names beside them",
"Página de manuscrito con dibujos a tinta y aguada azul: una nutria que come un pez, un castor de dientes grandes y dos focas moteadas, con los nombres al lado",
"Page de manuscrit avec des dessins à l’encre et au lavis bleu : une loutre mangeant un poisson, un castor aux grandes dents et deux phoques tachetés, leurs noms à côté"))

c("selenga-remezov",recorte=[0.03,0.025,0.935,0.91],
legenda=("Remezov vivia em Tobolsk, na Sibéria. Era arquiteto e pintava ícones. Em 1696 veio a ordem do czar Pedro para mapear aquela terra enorme. Ele seguiu os rios, que eram as estradas dali. Este é o Selenga, que corre para o lago Baikal, com os afluentes, os fortes, as tendas em vermelho e os caminhos pontilhados.",
"Remezov lived in Tobolsk, in Siberia. He was an architect and painted icons. In 1696 came Tsar Peter’s order to map that vast land. He followed the rivers, which were its roads. This is the Selenga, which flows into Lake Baikal, with its tributaries, the forts, the tents in red and the dotted trails.",
"Remezov vivía en Tobolsk, en Siberia. Era arquitecto y pintaba iconos. En 1696 llegó la orden del zar Pedro de levantar mapas de aquella tierra enorme. Siguió los ríos, que eran sus caminos. Este es el Selenga, que corre hacia el lago Baikal, con los afluentes, los fuertes, las tiendas en rojo y las rutas punteadas.",
"Remezov vivait à Tobolsk, en Sibérie. Il était architecte et peignait des icônes. En 1696 vint l’ordre du tsar Pierre de cartographier cette terre immense. Il suivit les rivières, qui en étaient les routes. Voici la Selenga, qui se jette dans le lac Baïkal, avec ses affluents, les forts, les tentes en rouge et les pistes en pointillé."),
importa=("Um homem que vivia na Sibéria a desenhou por dentro, do jeito de quem viaja de barco. O rio atravessa a folha de ponta a ponta, e tudo o mais, afluente, forte ou acampamento, se acha a partir dele.",
"A man who lived in Siberia drew it from the inside, as someone who travels by boat. The river crosses the sheet from end to end, and everything else, tributary, fort or camp, is found by starting from it.",
"Un hombre que vivía en Siberia la dibujó por dentro, como quien viaja en barco. El río cruza la hoja de punta a punta, y todo lo demás, afluente, fuerte o campamento, se encuentra a partir de él.",
"Un homme qui vivait en Sibérie la dessina de l’intérieur, comme quelqu’un qui voyage en bateau. La rivière traverse la feuille de bout en bout, et tout le reste, affluent, fort ou campement, se trouve à partir d’elle."),
alt=("Mapa manuscrito num livro, com o rio Selenga em azul-escuro cruzando a página, muitos afluentes, lagos, tendas em vermelho e nomes em russo antigo",
"Manuscript map in a book, with the Selenga River in dark blue crossing the page, many tributaries, lakes, tents in red and names in old Russian",
"Mapa manuscrito en un libro, con el río Selenga en azul oscuro que cruza la página, muchos afluentes, lagos, tiendas en rojo y nombres en ruso antiguo",
"Carte manuscrite dans un livre, avec la Selenga en bleu foncé traversant la page, de nombreux affluents, des lacs, des tentes en rouge et des noms en russe ancien"))

D["terra-do-sul-vlamingh"]["legenda"]["es"]=D["terra-do-sul-vlamingh"]["legenda"]["es"].replace("En el mapa, Rottnest en un recuadro y la isla de Dirk Hartog al centro.","El mapa trae Rottnest en un recuadro y la isla de Dirk Hartog al centro.")
c("terra-do-sul-vlamingh",data="1697",recorte=[0.017,0.015,0.966,0.965],
alt=("Mapa manuscrito comprido da costa oeste da Austrália, deitada, com navios, uma faixa com o nome Terra do Sul em holandês e a ilha Rottnest num quadro à esquerda",
"Long manuscript chart of the west coast of Australia, laid on its side, with ships, a banner reading South Land in Dutch and Rottnest Island in an inset on the left",
"Mapa manuscrito alargado de la costa oeste de Australia, tumbada, con barcos, una cinta con el nombre Tierra del Sur en holandés y la isla Rottnest en un recuadro a la izquierda",
"Longue carte manuscrite de la côte ouest de l’Australie, couchée, avec des navires, une banderole portant Terre du Sud en néerlandais et l’île Rottnest dans un encadré à gauche"))

c("kangxi-monte-tai",
alt=("Trecho de rolo de seda pintado, com montanhas esverdeadas, um rio, cavaleiros numa trilha à beira do penhasco e uma aldeia à direita",
"Section of a painted silk scroll with greenish mountains, a river, riders on a cliffside trail and a village on the right",
"Tramo de un rollo de seda pintado, con montañas verdosas, un río, jinetes en un sendero junto al precipicio y una aldea a la derecha",
"Passage d’un rouleau de soie peint, avec des montagnes verdâtres, une rivière, des cavaliers sur un sentier à flanc de falaise et un village à droite"))

c("persepolis-de-bruijn",recorte=[0.055,0.013,0.856,0.937],tema="gente",
legenda=("De Bruijn passou onze semanas em Persépolis, de novembro de 1704 a janeiro de 1705. Este é um relevo da escadaria da Apadana, a sala de audiências: um funcionário leva pela mão o chefe de um povo do império, e os outros trazem tigelas, braceletes, cavalos e um carro. Hoje costumam ser identificados como lídios, da atual Turquia.",
"De Bruijn spent eleven weeks in Persepolis, from November 1704 to January 1705. This is a relief from the stairway of the Apadana, the audience hall: an official leads by the hand the chief of one of the empire’s peoples, and the others bring bowls, bracelets, horses and a chariot. They are usually identified today as Lydians, from present-day Turkey.",
"De Bruijn pasó once semanas en Persépolis, entre 1704 y 1705. Este es un relieve de la escalinata de la Apadana, la sala de audiencias: un funcionario lleva de la mano al jefe de un pueblo del imperio, y los demás traen cuencos, brazaletes, caballos y un carro. Se les suele identificar como lidios, de la actual Turquía.",
"De Bruijn passa onze semaines à Persépolis, de novembre 1704 à janvier 1705. Voici un relief de l’escalier de l’Apadana, la salle d’audience : un officier mène par la main le chef d’un peuple de l’empire, et les autres apportent des bols, des bracelets, des chevaux et un char. On y voit d’ordinaire des Lydiens, de l’actuelle Turquie."),
alt=("Gravura de um relevo persa com uma fila de homens de perfil: o primeiro, de chapéu alto, conduz os outros, que levam tigelas, um bracelete, cavalos e um carro de duas rodas",
"Engraving of a Persian relief with a row of men in profile: the first, in a tall hat, leads the others, who bring bowls, a bracelet, horses and a two-wheeled chariot",
"Grabado de un relieve persa con una fila de hombres de perfil: el primero, de sombrero alto, guía a los demás, que llevan cuencos, un brazalete, caballos y un carro de dos ruedas",
"Gravure d’un relief perse avec une file d’hommes de profil : le premier, à haute coiffe, conduit les autres, qui portent des bols, un bracelet, des chevaux et un char à deux roues"))
EXTRA["persepolis-de-bruijn"]=[("https://www.cabinet.ox.ac.uk/node/5844","os relevos: um funcionário leva pela mão o chefe de cada delegação; a identificação nem sempre é certa"),("https://doi.org/10.46535/ca.30.1.03","a delegação lídia: ânforas, tigelas, braceletes, cavalos e carro")]

D["aranhas-merian"]["legenda"]["es"]=D["aranhas-merian"]["legenda"]["es"].replace("una tarántula come un colibrí","una tarántula se come un colibrí")
c("aranhas-merian",recorte=[0.008,0.085,0.965,0.835],
alt=("Gravura colorida de uma goiabeira com duas caranguejeiras pretas, uma delas sobre um beija-flor caído ao lado do ninho, formigas em cadeia, uma barata e teias com aranhas menores",
"Coloured engraving of a guava tree with two black tarantulas, one of them on a fallen hummingbird beside its nest, a chain of ants, a cockroach and webs with smaller spiders",
"Grabado coloreado de un guayabo con dos tarántulas negras, una de ellas sobre un colibrí caído junto a su nido, hormigas en cadena, una cucaracha y telas con arañas más pequeñas",
"Gravure coloriée d’un goyavier avec deux mygales noires, dont une sur un colibri tombé près de son nid, une chaîne de fourmis, un cafard et des toiles avec des araignées plus petites"))

c("sereia-de-ambon-fallours",
titulo=("A sereia que guinchava como rato","The mermaid that squeaked like a rat","La sirena que chillaba como una rata","La sirène qui couinait comme un rat"),
legenda=("Fallours serviu à Companhia holandesa das Índias em Ambon, onde desenhava os peixes coloridos dos recifes. No meio deles pôs esta sereia. O texto ao lado diz que ela veio da ilha Buru, viveu quatro dias numa tina de água na casa dele e soltava gritinhos de rato. Louis Renard publicou a história em Amsterdã.",
"Fallours served the Dutch East India Company on Ambon, where he drew the bright fish of the reefs. Among them he put this mermaid. The text beside her says she came from the island of Buru, lived four days in a tub at his house and gave little cries like a rat. Louis Renard published the story in Amsterdam.",
"Fallours sirvió a la Compañía holandesa de las Indias en Ambon, donde dibujaba los peces de colores de los arrecifes. Entre ellos puso esta sirena. El texto de al lado dice que vino de la isla Buru, vivió cuatro días en una tina de agua en su casa y daba grititos de rata. Louis Renard publicó la historia en Ámsterdam.",
"Fallours servit la Compagnie hollandaise des Indes à Ambon, où il dessinait les poissons colorés des récifs. Parmi eux, il glissa cette sirène. Le texte à côté la dit venue de l’île de Buru, vivante quatre jours dans une cuve d’eau chez lui, et poussant de petits cris de rat. Louis Renard publia l’histoire à Amsterdam."),
alt=("Aquarela de uma sereia de cabelo cacheado e peito nu, com nadadeiras na cintura e uma cauda muito comprida de peixe, ao lado de um texto em francês",
"Watercolour of a mermaid with curly hair and bare chest, fins at her waist and a very long fish tail, beside a text in French",
"Acuarela de una sirena de pelo rizado y pecho desnudo, con aletas en la cintura y una cola de pez muy larga, junto a un texto en francés",
"Aquarelle d’une sirène aux cheveux bouclés et à la poitrine nue, des nageoires à la taille et une très longue queue de poisson, à côté d’un texte en français"))

D["santiago-frezier"]["legenda"]["fr"]=D["santiago-frezier"]["legenda"]["fr"].replace("des plants de la fraise chilienne, cultivée de longue date","des plants de fraisier du Chili, cultivé de longue date")
c("santiago-frezier",recorte=[0.058,0.08,0.878,0.845],
alt=("Planta impressa de Santiago, com quarteirões em xadrez, o rio Mapocho, o morro de Santa Lucía e a lista de igrejas no alto à esquerda",
"Printed plan of Santiago, with blocks in a grid, the Mapocho river, Santa Lucía hill and a list of churches at top left",
"Plano impreso de Santiago, con manzanas en damero, el río Mapocho, el cerro Santa Lucía y la lista de iglesias arriba a la izquierda",
"Plan imprimé de Santiago, avec ses îlots en damier, le fleuve Mapocho, la colline Santa Lucía et la liste des églises en haut à gauche"))

c("mapa-catawba",recorte=[0.01,0.008,0.978,0.96],
alt=("Mapa com o contorno de uma pele de veado: treze círculos com nomes de povos indígenas, ligados por linhas duplas, a cidade de Charleston em quadrados à esquerda e um caçador com um veado",
"Map in the outline of a deerskin: circles with the names of Native nations joined by double lines, the town of Charleston in squares on the left and a hunter with a deer",
"Mapa con el contorno de una piel de ciervo: círculos con nombres de pueblos indígenas unidos por líneas dobles, la ciudad de Charleston en cuadros a la izquierda y un cazador con un ciervo",
"Carte au contour d’une peau de cerf : des cercles portant les noms de nations autochtones, reliés par des lignes doubles, la ville de Charleston en carrés à gauche et un chasseur avec un cerf"))
D["mapa-catawba"]["alt"]["pt"]=D["mapa-catawba"]["alt"]["pt"].replace("treze círculos","círculos")

c("cem-cavalos-castiglione",
legenda=("Castiglione, jesuíta de Milão, chegou a Pequim no fim de 1715 e nunca mais saiu. Virou Lang Shining e serviu a três imperadores por 51 anos. Este é um trecho do rolo dos cem cavalos, de quase 8 metros: aqui a tropa atravessa o rio, com um tratador montado dentro da água.",
"Castiglione, a Jesuit from Milan, reached Beijing at the end of 1715 and never left. He became Lang Shining and served three emperors for 51 years. This is a section of the hundred horses scroll, almost 8 metres long: here the herd crosses the river, with one keeper riding in the water.",
"Castiglione, jesuita de Milán, llegó a Pekín a finales de 1715 y nunca se fue. Se volvió Lang Shining y sirvió a tres emperadores durante 51 años. Este es un tramo del rollo de los cien caballos, de casi 8 metros: aquí la manada cruza el río, con un cuidador montado dentro del agua.",
"Castiglione, jésuite de Milan, arriva à Pékin à la fin de 1715 et n’en repartit plus. Il devint Lang Shining et servit trois empereurs pendant 51 ans. Voici une partie du rouleau des cent chevaux, long de près de 8 mètres : ici, le troupeau traverse la rivière, un gardien à cheval dans l’eau."),
alt=("Trecho de um rolo pintado com cavalos de várias cores atravessando um rio, dois tratadores montados, uma árvore retorcida em primeiro plano e montanhas ao fundo",
"Section of a painted scroll with horses of several colours crossing a river, two mounted keepers, a twisted tree in the foreground and mountains behind",
"Tramo de un rollo pintado con caballos de varios colores que cruzan un río, dos cuidadores montados, un árbol retorcido en primer plano y montañas al fondo",
"Partie d’un rouleau peint avec des chevaux de plusieurs couleurs traversant une rivière, deux gardiens à cheval, un arbre tordu au premier plan et des montagnes au fond"))

fora("papagaio-catesby","licença da foto não confirmada: a página do Commons não abriu e a busca não achou a ficha L0035347 da Wellcome. A obra é de 1731; confirmada a licença, volta como está")
c("papagaio-catesby",
alt=("Gravura colorida de um papagaio verde de cabeça amarela e laranja, com uma semente no bico, num galho de cipreste com pinhas redondas",
"Coloured etching of a green parrot with a yellow and orange head, a seed in its beak, on a cypress branch with round cones",
"Grabado coloreado de un loro verde de cabeza amarilla y naranja, con una semilla en el pico, en una rama de ciprés con piñas redondas",
"Eau-forte coloriée d’un perroquet vert à tête jaune et orange, une graine dans le bec, sur une branche de cyprès aux cônes ronds"))

c("montanhas-de-diamante-jeong-seon",
alt=("Pintura vertical de uma serra vista do alto, com dezenas de picos claros e pontudos à direita, morros escuros com mata à esquerda e um poema no canto",
"Tall painting of a mountain range seen from above, with dozens of pale, pointed peaks on the right, dark wooded hills on the left and a poem in the corner",
"Pintura vertical de una sierra vista desde arriba, con decenas de picos claros y puntiagudos a la derecha, cerros oscuros con bosque a la izquierda y un poema en la esquina",
"Peinture verticale d’un massif vu d’en haut, avec des dizaines de pics clairs et pointus à droite, des collines sombres et boisées à gauche et un poème dans le coin"))

c("amazonas-la-condamine",recorte=[0.01,0.02,0.975,0.955])

c("clara-oudry",
titulo=("Clara, a rinoceronte que percorreu a Europa","Clara, the rhino who toured Europe","Clara, la rinoceronte que recorrió Europa","Clara, le rhinocéros qui parcourut l’Europe"),
alt=("Pintura grande de uma rinoceronte de perfil, com um chifre e pele marrom-escura em dobras, diante de colinas e de um rochedo",
"Large painting of a rhinoceros in profile, with one horn and dark brown skin in folds, in front of hills and a cliff",
"Pintura grande de una rinoceronte de perfil, con un cuerno y piel marrón oscura en pliegues, ante colinas y un peñasco",
"Grande peinture d’un rhinocéros de profil, avec une corne et une peau brun foncé à plis, devant des collines et un rocher"))
