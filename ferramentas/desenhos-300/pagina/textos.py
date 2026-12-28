# Textos e nomes da página 2.0.0. Ordem: pt, en, es, fr. {n} é o total, posto pelo gera.py
T = dict(
h1=['Desenhos e ilustrações','Drawings and illustrations','Dibujos e ilustraciones','Dessins et illustrations'],
titulo=['Desenhos e ilustrações de exploradores | WAS','Explorers’ drawings and illustrations | WAS','Dibujos e ilustraciones de exploradores | WAS','Dessins et illustrations d’explorateurs | WAS'],
desc=['Das cavernas aos polos: {n} desenhos de quem foi, viu e mediu, e a arte de muitos povos. Livres, com zoom, autor, data e história.',
 'From caves to the poles: {n} drawings by people who went, saw and measured, and the art of many peoples. Free, with zoom, artist, date and story.',
 'De las cuevas a los polos: {n} dibujos de quienes fueron, vieron y midieron, y el arte de muchos pueblos. Libres, con zoom, autor e historia.',
 'Des grottes aux pôles : {n} dessins de ceux qui sont allés, ont vu et mesuré, et l’art de nombreux peuples. Libres, avec zoom, auteur et histoire.'],
abertura=[
'Aqui estão {n} imagens, das paredes das cavernas ao começo do século 20. Nenhuma entrou só porque o pintor é famoso. Cada desenho está aqui porque alguém foi, viu, mediu ou viveu. Há os desenhistas que iam nas expedições, com papel, tinta e pressa, tentando guardar um bicho que fugia ou uma montanha que sumia na névoa. E há a arte de cada povo, feita por quem era do lugar: o relevo, o tecido, o mapa de varetas, o livro pintado. Em cada obra contamos quem fez, por que ela importa, o que é verdade e o que é engano. Aproxime, olhe devagar e escolha a sua preferida.',
'Here are {n} images, from cave walls to the early 20th century. None is here just because the painter is famous. Each drawing is here because someone went, saw, measured or lived it. There are the artists who travelled with the expeditions, with paper, ink and little time, trying to keep an animal that ran away or a mountain fading into mist. And there is the art of each people, made by those who belonged to the place: the relief, the cloth, the stick chart, the painted book. For each work we tell you who made it, why it matters, what is true and what is mistaken. Zoom in, look slowly and choose your favourite.',
'Aquí hay {n} imágenes, de las paredes de las cuevas a comienzos del siglo XX. Ninguna entró solo porque el pintor es famoso. Cada dibujo está aquí porque alguien fue, vio, midió o vivió. Están los dibujantes que iban en las expediciones, con papel, tinta y prisa, tratando de guardar un animal que huía o una montaña que se perdía en la niebla. Y está el arte de cada pueblo, hecho por la gente del lugar: el relieve, el tejido, el mapa de varillas, el libro pintado. En cada obra contamos quién la hizo, por qué importa, qué es verdad y qué es error. Acérquese, mire despacio y elija su preferida.',
'Voici {n} images, des parois des grottes au début du XXe siècle. Aucune n’est là seulement parce que le peintre est célèbre. Chaque dessin est ici parce que quelqu’un y est allé, a vu, mesuré ou vécu. Il y a les dessinateurs des expéditions, avec du papier, de l’encre et peu de temps, qui tentaient de garder un animal en fuite ou une montagne perdue dans la brume. Et il y a l’art de chaque peuple, fait par les gens du lieu : le relief, le tissu, la carte en baguettes, le livre peint. Pour chaque œuvre, nous disons qui l’a faite, pourquoi elle compte, ce qui est vrai et ce qui est erroné. Agrandissez, regardez lentement et choisissez votre préférée.'],
indice=['Obras por época','Works by period','Obras por época','Œuvres par époque'],
fe=['Época','Period','Época','Époque'], fr=['Região','Region','Región','Région'], ft=['Tema','Theme','Tema','Thème'],
fc=['Técnica','Technique','Técnica','Technique'], fp=['Povo','People','Pueblo','Peuple'], fa=['Artista','Artist','Artista','Artiste'],
todas=['Todas','All','Todas','Toutes'], todos=['Todos','All','Todos','Tous'],
busca=['Buscar nas obras','Search the works','Buscar en las obras','Chercher dans les œuvres'],
exemplo=['baleia, Darwin, vulcão...','whale, Darwin, volcano...','ballena, Darwin, volcán...','baleine, Darwin, volcan...'],
filtrar=['Filtrar','Filter','Filtrar','Filtrer'], ver=['Ver as obras','See the works','Ver las obras','Voir les œuvres'],
nenhuma=['Nenhuma obra com essa escolha. Tire um filtro ou mude a palavra.','No work matches. Remove a filter or change the word.','Ninguna obra con esa elección. Quite un filtro o cambie la palabra.','Aucune œuvre ne correspond. Retirez un filtre ou changez le mot.'],
limpa=['Limpar filtros','Clear filters','Quitar filtros','Effacer les filtres'],
um=['{n} obra','{n} work','{n} obra','{n} œuvre'], varios=['{n} obras','{n} works','{n} obras','{n} œuvres'],
ampliar=['Ampliar','Enlarge','Ampliar','Agrandir'], foto=['Foto','Photo','Foto','Photo'],
sem=['Imagem a caminho','Image on its way','Imagen en camino','Image à venir'],
commons=['Arquivo no Wikimedia Commons','File on Wikimedia Commons','Archivo en Wikimedia Commons','Fichier sur Wikimedia Commons'],
inventada=['Imagem pouco fiel aos fatos: leia a legenda','Image not faithful to the facts: read the caption','Imagen poco fiel a los hechos: lea el texto','Image peu fidèle aux faits : lisez la légende'],
porque=['Por que importa','Why it matters','Por qué importa','Pourquoi c’est important'],
zoom=['Imagem ampliada','Enlarged image','Imagen ampliada','Image agrandie'], menos=['Afastar','Zoom out','Alejar','Dézoomer'], mais=['Aproximar','Zoom in','Acercar','Zoomer'],
ajusta=['Ajustar à tela','Fit to screen','Ajustar a la pantalla','Ajuster à l’écran'], fecha=['Fechar','Close','Cerrar','Fermer'], ant=['Anterior','Previous','Anterior','Précédente'], prox=['Próxima','Next','Siguiente','Suivante'],
fim_t=['Como escolhemos','How we chose','Cómo elegimos','Comment nous avons choisi'],
fim=[['Uma obra entra quando conta uma aventura, uma viagem, uma descoberta, um pedaço da história natural ou a cultura de um povo. Fama não basta. São todas de domínio público ou de licença livre, com o crédito de quem guarda e de quem fotografou. Os textos são nossos.','Muitas imagens de viagem foram feitas por quem estava no lado do poder. Quando uma delas inventa ou diminui um povo, dizemos isso na legenda. Não mostramos restos humanos nem objetos sagrados que os seus povos pedem para não expor, e nunca damos o local exato de pinturas rupestres. Achou um erro? Conte para nós.'],
 ['A work is included when it tells of an adventure, a journey, a discovery, a piece of natural history or the culture of a people. Fame is not enough. All are in the public domain or freely licensed, with credit to those who keep them and those who photographed them. The texts are our own.','Many travel images were made by people on the side of power. When one of them invents or belittles a people, we say so in the caption. We do not show human remains or sacred objects whose peoples ask that they not be displayed, and we never give the exact location of rock paintings. Found a mistake? Tell us.'],
 ['Una obra entra cuando cuenta una aventura, un viaje, un descubrimiento, un trozo de la historia natural o la cultura de un pueblo. La fama no basta. Todas son de dominio público o de licencia libre, con el crédito de quien las guarda y de quien las fotografió. Los textos son nuestros.','Muchas imágenes de viaje fueron hechas por quienes estaban del lado del poder. Cuando una de ellas inventa o rebaja a un pueblo, lo decimos en el texto. No mostramos restos humanos ni objetos sagrados que sus pueblos piden no exponer, y nunca damos el lugar exacto de las pinturas rupestres. ¿Encontró un error? Cuéntenos.'],
 ['Une œuvre entre quand elle raconte une aventure, un voyage, une découverte, un morceau d’histoire naturelle ou la culture d’un peuple. La célébrité ne suffit pas. Toutes sont du domaine public ou sous licence libre, avec le crédit de ceux qui les gardent et de ceux qui les ont photographiées. Les textes sont de nous.','Beaucoup d’images de voyage ont été faites par ceux qui étaient du côté du pouvoir. Quand l’une d’elles invente ou rabaisse un peuple, nous le disons dans la légende. Nous ne montrons ni restes humains ni objets sacrés que leurs peuples demandent de ne pas exposer, et nous ne donnons jamais le lieu exact des peintures rupestres. Une erreur ? Dites-le-nous.']],
)
EPOCAS = [
('rupestre',['Arte rupestre','Rock art','Arte rupestre','Art rupestre'],['Bichos, barcos e gente, feitos na pedra.','Animals, boats and people, made on stone.','Animales, barcos y gente, hechos en la piedra.','Animaux, bateaux et gens, faits sur la pierre.']),
('antiguidade',['Antiguidade','Antiquity','Antigüedad','Antiquité'],['Sumérios, egípcios, fenícios, gregos, chineses e povos dos Andes contam o seu mundo.','Sumerians, Egyptians, Phoenicians, Greeks, Chinese and Andean peoples tell of their world.','Sumerios, egipcios, fenicios, griegos, chinos y pueblos de los Andes cuentan su mundo.','Sumériens, Égyptiens, Phéniciens, Grecs, Chinois et peuples des Andes racontent leur monde.']),
('medieval',['Séculos 6 a 14','6th to 14th centuries','Siglos VI a XIV','Du VIe au XIVe siècle'],['Navios, caravanas, céus e livros pintados à mão.','Ships, caravans, skies and hand-painted books.','Barcos, caravanas, cielos y libros pintados a mano.','Navires, caravanes, ciels et livres peints à la main.']),
('s15',['Século 15','15th century','Siglo XV','XVe siècle'],['Os mapas crescem e o livro ilustrado começa a viajar.','Maps grow and the illustrated book starts to travel.','Los mapas crecen y el libro ilustrado empieza a viajar.','Les cartes grandissent et le livre illustré se met en voyage.']),
('s16',['Século 16','16th century','Siglo XVI','XVIe siècle'],['Mundos que se encontram, e o que cada um inventou do outro.','Worlds that meet, and what each invented about the other.','Mundos que se encuentran, y lo que cada uno inventó del otro.','Des mondes qui se rencontrent, et ce que chacun inventa de l’autre.']),
('s17',['Século 17','17th century','Siglo XVII','XVIIe siècle'],['Lunetas, microscópios e pintores no Brasil.','Telescopes, microscopes and painters in Brazil.','Telescopios, microscopios y pintores en Brasil.','Lunettes, microscopes et peintres au Brésil.']),
('s18',['Século 18','18th century','Siglo XVIII','XVIIIe siècle'],['O artista embarca com o naturalista.','The artist sails with the naturalist.','El artista embarca con el naturalista.','L’artiste embarque avec le naturaliste.']),
('s19',['Século 19','19th century','Siglo XIX','XIXe siècle'],['A grande época das expedições, do Saara aos polos.','The great age of expeditions, from the Sahara to the poles.','La gran época de las expediciones, del Sahara a los polos.','La grande époque des expéditions, du Sahara aux pôles.']),
('s20',['Começo do século 20','Early 20th century','Comienzos del siglo XX','Début du XXe siècle'],['A fotografia já existe, e ainda há quem prefira desenhar.','Photography already exists, and some still prefer to draw.','La fotografía ya existe, y todavía hay quien prefiere dibujar.','La photographie existe déjà, et certains préfèrent encore dessiner.']),
]
REGIOES = [('americas',['Américas','Americas','Américas','Amériques']),('africa',['África','Africa','África','Afrique']),('europa',['Europa','Europe','Europa','Europe']),('oriente',['Oriente Médio','Middle East','Oriente Medio','Moyen-Orient']),('asia',['Ásia','Asia','Asia','Asie']),('oceania',['Oceania','Oceania','Oceanía','Océanie']),('artico',['Ártico','Arctic','Ártico','Arctique']),('antartica',['Antártica','Antarctica','Antártida','Antarctique']),('ceu',['O céu','The sky','El cielo','Le ciel'])]
TEMAS = [('gente',['Gente e costumes','People and customs','Gente y costumbres','Gens et coutumes']),('animais',['Animais','Animals','Animales','Animaux']),('plantas',['Plantas','Plants','Plantas','Plantes']),('lugares',['Lugares','Places','Lugares','Lieux']),('montanha',['Montanha','Mountains','Montaña','Montagne']),('gelo',['Gelo','Ice','Hielo','Glace']),('mar',['Mar','Sea','Mar','Mer']),('navios',['Navios','Ships','Barcos','Navires']),('ceu',['Astros e clima','Stars and weather','Astros y clima','Astres et météo']),('corpo',['Corpo','Body','Cuerpo','Corps']),('maquinas',['Máquinas','Machines','Máquinas','Machines']),('mitos',['Mitos','Myths','Mitos','Mythes'])]
TECNICAS = {'pintura-rupestre':['Pintura rupestre','Rock painting','Pintura rupestre','Peinture rupestre'],'relevo':['Relevo e entalhe','Relief and carving','Relieve y talla','Relief et sculpture'],'mural':['Pintura mural','Mural painting','Pintura mural','Peinture murale'],'mosaico':['Mosaico','Mosaic','Mosaico','Mosaïque'],'iluminura':['Iluminura e livro pintado','Illumination and painted book','Iluminación y libro pintado','Enluminure et livre peint'],'desenho':['Desenho','Drawing','Dibujo','Dessin'],'aquarela':['Aquarela','Watercolour','Acuarela','Aquarelle'],'pintura':['Pintura','Painting','Pintura','Peinture'],'xilogravura':['Xilogravura','Woodcut','Xilografía','Gravure sur bois'],'gravura':['Gravura','Engraving','Grabado','Gravure'],'litografia':['Litografia','Lithograph','Litografía','Lithographie'],'rolo':['Rolo pintado','Painted scroll','Rollo pintado','Rouleau peint'],'ceramica':['Cerâmica','Ceramics','Cerámica','Céramique'],'mapa':['Mapa','Map','Mapa','Carte'],'tecido':['Tecido e bordado','Textile and embroidery','Tejido y bordado','Tissu et broderie']}
_P = '''ainu|Ainu|Ainu|Ainu|Aïnou
algonquino|Algonquinos da costa|Coastal Algonquian|Algonquinos de la costa|Algonquins de la côte
arabe|Árabe|Arab|Árabe|Arabe
arapaho|Arapaho|Arapaho|Arapaho|Arapaho
assirio|Assírio|Assyrian|Asirio|Assyrien
axumita|Axumita|Aksumite|Aksumita|Aksoumite
babilonio|Babilônio|Babylonian|Babilonio|Babylonien
balines|Balinês|Balinese|Balinés|Balinais
beduino|Beduíno|Bedouin|Beduino|Bédouin
cabila|Cabila|Kabyle|Cabila|Kabyle
catawba|Catawba|Catawba|Catawba|Catawba
cheyenne|Cheyenne|Cheyenne|Cheyenne|Cheyenne
chimu|Chimú|Chimú|Chimú|Chimú
chines|Chinês|Chinese|Chino|Chinois
cingales|Cingalês|Sinhalese|Cingalés|Cinghalais
coreano|Coreano|Korean|Coreano|Coréen
dine|Diné (navajo)|Diné (Navajo)|Diné (navajo)|Diné (Navajo)
edo|Edo (Benim)|Edo (Benin)|Edo (Benín)|Edo (Bénin)
egipcio|Egípcio|Egyptian|Egipcio|Égyptien
etiope|Etíope|Ethiopian|Etíope|Éthiopien
fenicio|Fenício|Phoenician|Fenicio|Phénicien
fijiano|Fijiano|Fijian|Fiyiano|Fidjien
grego|Grego|Greek|Griego|Grec
haida|Haida|Haida|Haida|Haïda
haussa|Haussá|Hausa|Hausa|Haoussa
havaiano|Havaiano|Hawaiian|Hawaiano|Hawaïen
hitita|Neo-hitita|Neo-Hittite|Neohitita|Néo-hittite
ilheus-do-estreito-de-torres|Ilhéus do estreito de Torres|Torres Strait Islanders|Isleños del estrecho de Torres|Insulaires du détroit de Torres
inca|Inca|Inca|Inca|Inca
indiano|Indiano|Indian|Indio|Indien
inughuit|Inughuit|Inughuit|Inughuit|Inughuit
inupiat|Iñupiat|Iñupiat|Iñupiat|Iñupiat
islandes|Islandês|Icelandic|Islandés|Islandais
japones|Japonês|Japanese|Japonés|Japonais
javanes|Javanês|Javanese|Javanés|Javanais
kadiweu|Kadiwéu|Kadiwéu|Kadiwéu|Kadiwéu
kainai|Kainai|Kainai|Kainai|Kainai
kalaallit|Kalaallit (Groenlândia)|Kalaallit (Greenland)|Kalaallit (Groenlandia)|Kalaallit (Groenland)
kenyah-kayan|Kenyah e kayan|Kenyah and Kayan|Kenyah y kayan|Kenyah et Kayan
kongo|Kongo|Kongo|Kongo|Kongo
kuba|Kuba|Kuba|Kuba|Kuba
kwatkwat|Kwatkwat|Kwatkwat|Kwatkwat|Kwatkwat
lakota|Lakota|Lakota|Lakota|Lakota
lampung|Lampung|Lampung|Lampung|Lampung
luvita|Luvita|Luwian|Luvita|Louvite
maia|Maia|Maya|Maya|Maya
malaio|Malaio|Malay|Malayo|Malais
maori|Maori|Māori|Maorí|Maori
marajoara|Marajoara|Marajoara|Marajoara|Marajoara
marshalles|Marshallês|Marshallese|Marshalés|Marshallais
massim|Massim|Massim|Massim|Massim
mexica|Mexica|Mexica|Mexica|Mexica
minoico|Minoico|Minoan|Minoico|Minoen
mixteco|Mixteco (Ñuu Savi)|Mixtec (Ñuu Savi)|Mixteco (Ñuu Savi)|Mixtèque (Ñuu Savi)
moche|Moche|Moche|Moche|Moche
mogol|Império Mogol|Mughal Empire|Imperio mogol|Empire moghol
mongol|Mongol|Mongolian|Mongol|Mongol
nahua|Nahua|Nahua|Nahua|Nahua
naire|Naire|Nair|Nair|Nair
nasca|Nasca|Nasca|Nasca|Nasca
ni-vanuatu|Ni-vanuatu|Ni-Vanuatu|Ni-vanuatu|Ni-Vanuatu
normando|Normando|Norman|Normando|Normand
nubio|Núbio|Nubian|Nubio|Nubien
otomano|Otomano|Ottoman|Otomano|Ottoman
paracas|Paracas|Paracas|Paracas|Paracas
persa|Persa|Persian|Persa|Persan
rapanui|Rapanui|Rapa Nui|Rapanui|Rapanui
romano|Romano|Roman|Romano|Romain
ryukyu|Ryukyu|Ryukyuan|Ryukyu|Ryukyu
samoano|Samoano|Samoan|Samoano|Samoan
sami|Sámi|Sámi|Sami|Sami
san|San|San|San|San
shoshone|Shoshone|Shoshone|Shoshone|Shoshone
suaili|Suaíli|Swahili|Suajili|Swahili
sumerio|Sumério|Sumerian|Sumerio|Sumérien
sundanes|Sundanês|Sundanese|Sundanés|Soundanais
taitiano|Taitiano|Tahitian|Tahitiano|Tahitien
tibetano|Tibetano|Tibetan|Tibetano|Tibétain
timucua|Timucua|Timucua|Timucua|Timucua
tuaregue|Tuaregue|Tuareg|Tuareg|Touareg
varegue|Varegue|Varangian|Varego|Varègue
viking|Viking|Viking|Vikingo|Viking
wurundjeri|Wurundjeri|Wurundjeri|Wurundjeri|Wurundjeri
yupik|Yupik|Yup’ik|Yupik|Yupik'''
POVOS = {l.split('|')[0]: l.split('|')[1:] for l in _P.split('\n')}
# Nomes de artista: o gerador tira do campo autor. Aqui só os que ele não acha sozinho ou que mudam de língua.
ARTISTAS = {'johannes-hevelius':['Johannes Hevelius']*4,'anonimo':['Sem nome registrado','No recorded name','Sin nombre registrado','Sans nom connu'],
'pintor-das-sereias':['Pintor das Sereias','Siren Painter','Pintor de las Sirenas','Peintre des Sirènes'],'exequias':['Exéquias','Exekias','Exequias','Exékias'],
'rafael':['Rafael (oficina)','Raphael (workshop)','Rafael (taller)','Raphaël (atelier)'],'galileu':['Galileu Galilei','Galileo Galilei','Galileo Galilei','Galilée'],
'leonardo-da-vinci':['Leonardo da Vinci','Leonardo da Vinci','Leonardo da Vinci','Léonard de Vinci'],'hildegarda-de-bingen':['Hildegarda de Bingen','Hildegard of Bingen','Hildegarda de Bingen','Hildegarde de Bingen'],
'description-de-l-egypte':['Comissão francesa no Egito','French Commission in Egypt','Comisión francesa en Egipto','Commission française d’Égypte'],
'expedicao-dumont-durville':['Expedição de Dumont d’Urville','Dumont d’Urville expedition','Expedición de Dumont d’Urville','Expédition de Dumont d’Urville'],
'expedicao-laperouse':['Expedição de La Pérouse','La Pérouse expedition','Expedición de La Pérouse','Expédition de La Pérouse'],
'henderson-ledger-artista-a':['Artista A do livro Henderson','Henderson Ledger Artist A','Artista A del libro Henderson','Artiste A du carnet Henderson'],
'igun-eronmwon':['Guilda Igun Eronmwon','Igun Eronmwon guild','Gremio Igun Eronmwon','Guilde Igun Eronmwon'],
'schlagintweit':['Irmãos Schlagintweit','Schlagintweit brothers','Hermanos Schlagintweit','Frères Schlagintweit'],
'huizong':['Imperador Huizong','Emperor Huizong','Emperador Huizong','Empereur Huizong'],
'pieter-bruegel':['Pieter Bruegel, o Velho','Pieter Bruegel the Elder','Pieter Bruegel el Viejo','Pieter Bruegel l’Ancien'],
'aron-de-kangeq':['Aron de Kangeq','Aron of Kangeq','Aron de Kangeq','Aron de Kangeq']}
for _s, _x in {'al-wasiti':'Al-Wasiti','al-sufi':'Al-Sufi','al-jazari':'Al-Jazari','al-idrisi':'Al-Idrisi','cresques-abraham':'Abraham Cresques','amedee-frezier':'Amédée-François Frézier','edward-wilson':'Edward Adrian Wilson',
  'frederic-church':'Frederic Edwin Church','guaman-poma':'Felipe Guamán Poma de Ayala','jacques-le-moyne':'Jacques Le Moyne de Morgues','johann-grueber':'Johann Grueber','la-condamine':'Charles-Marie de La Condamine',
  'leeuwenhoek':'Antoni van Leeuwenhoek','magnus-thorhallsson':'Magnús Þórhallsson','nicolaas-witsen':'Nicolaas Witsen','santiago-ramon-y-cajal':'Santiago Ramón y Cajal','sesshu':'Sesshū Tōyō','william-turner':'J. M. W. Turner',
  'sebastian-munster':'Sebastian Münster','mukunda':'Mukunda','roelant-savery':'Roelant Savery','johan-nieuhof':'Johan Nieuhof','kwon-kun':'Kwon Kun','edward-whymper':'Edward Whymper','andre-thevet':'André Thevet','mansur':'Ustad Mansur','hollar':'Wenceslaus Hollar','vermeer':'Johannes Vermeer'}.items():
    ARTISTAS[_s] = [_x]*4
LIC = {'Domínio público':(['Domínio público','Public domain','Dominio público','Domaine public'],'https://creativecommons.org/publicdomain/mark/1.0/'),'CC0':(['CC0']*4,'https://creativecommons.org/publicdomain/zero/1.0/')}
for _t in ('BY','BY-SA'):
    for _v in ('2.0','2.5','3.0','4.0'): LIC[f'CC {_t} {_v}'] = ([f'CC {_t} {_v}']*4, f'https://creativecommons.org/licenses/{_t.lower()}/{_v}/')
