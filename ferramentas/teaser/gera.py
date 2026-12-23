# Gera v1/teaser/teaser-<V>.js e .css e o HTML da página do teaser, a partir da versão 2.0.12 (backup) e dos dados daqui.
# Uso: python3 ferramentas/teaser/gera.py   (nunca regravar uma versão já publicada: suba V)
import json,os,re
V='3.1.3'; TELAS='5'
BK='backup-webflow/teaser-3.0.0-2026-12-22/'
old=open(BK+'6b166d9d3d7daba1067adc15_wasteaser-2.0.12.js').read()
css=open(BK+'6b166d9dcb69bc08eacc6451_wasteaser-2.0.9.css').read()
# .wt-strip fica dentro de .wt-sec e .wt-foot dentro de .wt-end: sem isto o aumento de tela larga valia duas vezes (item 43, 23/12/2026)
css=css.replace('.wt-row,.wt-strip,.wt-end,.wt-lgtop,.wt-foot{zoom','.wt-row,.wt-end,.wt-lgtop{zoom')
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
have=set(os.listdir('v1/leves')); mine=set(os.listdir('v1/teaser/img'))
def leve(f,w):
    k=re.sub(r'\.\w+$','',f)
    for a in ([w]+[x for x in(960,1600,480) if x!=w]):
        for d,s in(('leves/',have),('teaser/img/',mine)):
            if f'{k}-{a}.webp' in s: return f'{d}{k}-{a}.webp'
    raise SystemExit('sem foto leve: '+f)
def bloco(ini,fim):
    a=old.index(ini); return a,old.index(fim,a)
# ---------- textos ----------
T={
'kmo':['Veja o mundo','See the world','Mira el mundo','Voir le monde'],
'hmo':['As fotos que fazem a gente querer partir','The photos that make you want to set off','Las fotos que dan ganas de partir','Les photos qui donnent envie de partir'],
'omo':['Ver outras fotos','See other photos','Ver otras fotos','Voir d’autres photos'],
'k2':['O portal novo','The new website','El nuevo portal','Le nouveau portail'],
'i2':['Um portal feito para explorar: cada lugar leva a um explorador, cada explorador a uma rota, cada rota a uma história e a um livro.','A website made for exploring: every place leads to an explorer, every explorer to a route, every route to a story and a book.','Un portal hecho para explorar: cada lugar lleva a un explorador, cada explorador a una ruta, cada ruta a una historia y a un libro.','Un portail fait pour explorer : chaque lieu mène à un explorateur, chaque explorateur à une route, chaque route à une histoire et à un livre.'],
'done':['Chegou o dia: o novo portal da WAS está no ar.','The day has come: the new WAS website is live.','Llegó el día: el nuevo portal de la WAS ya está en línea.','Le jour est arrivé : le nouveau portail de la WAS est en ligne.'],
'lead':['Em 2026, a World Adventure Society celebra 10 anos de atividade. Para fechar essa primeira década, um presente para quem vive a aventura: o novo portal da WAS abre em 31 de dezembro, às 23h59 UTC (20h59 em Belo Horizonte). Mapas, exploradores, destinos, reportagens, notícias, livros e filmes, em quatro idiomas.',
 'In 2026, the World Adventure Society celebrates 10 years of activity. To close this first decade, a gift for everyone who lives for adventure: the new WAS website opens on December 31, at 23:59 UTC (8:59 PM in Belo Horizonte). Maps, explorers, destinations, feature stories, news, books and films, in four languages.',
 'En 2026, la World Adventure Society celebra 10 años de actividad. Para cerrar esta primera década, un regalo para quienes viven la aventura: el nuevo portal de la WAS abre el 31 de diciembre, a las 23:59 UTC (20:59 en Belo Horizonte). Mapas, exploradores, destinos, reportajes, noticias, libros y películas, en cuatro idiomas.',
 'En 2026, la World Adventure Society fête ses 10 ans d’activité. Pour clore cette première décennie, un cadeau à tous ceux qui vivent l’aventure : le nouveau portail de la WAS ouvre le 31 décembre, à 23 h 59 UTC (20 h 59 à Belo Horizonte). Cartes, explorateurs, destinations, reportages, actualités, livres et films, en quatre langues.'],
'mx':['E mais de duzentos outros esperam por você.','And more than two hundred others are waiting for you.','Y más de doscientos otros te esperan.','Et plus de deux cents autres vous attendent.'],
'outros':['Sortear outros','Draw others','Sortear otros','En tirer d’autres au sort'],
'ksv':['Serviços da WAS','WAS services','Servicios de la WAS','Les services de la WAS'],
'hsv':['Antes de partir, passe por aqui','Before you set off, stop by here','Antes de partir, pasa por aquí','Avant de partir, passez par ici'],
'isv':['O que acontece agora no mundo da aventura e o que você precisa saber antes de fazer a mala.','What is happening right now in the world of adventure, and what you need to know before you pack.','Lo que ocurre ahora en el mundo de la aventura y lo que necesitas saber antes de hacer la maleta.','Ce qui se passe en ce moment dans le monde de l’aventure, et ce qu’il faut savoir avant de boucler sa valise.'],
'kac':['Acervo','Archive','Acervo','Archives'],
'hac':['A história, contada por quem estava lá','History, told by those who were there','La historia, contada por quienes estuvieron allí','L’histoire, racontée par ceux qui y étaient'],
'iac':['Livros, jornais e filmes de época, reunidos e explicados para quem gosta de ir à fonte.','Books, period newspapers and films, gathered and explained for those who like to go to the source.','Libros, periódicos y películas de época, reunidos y explicados para quienes van a la fuente.','Livres, journaux et films d’époque, réunis et expliqués pour ceux qui aiment remonter aux sources.'],
'ia':['Deixe seu contato e a WAS avisa você quando o portal novo entrar no ar. Depois, você passa a receber as newsletters da WAS.','Leave your contact details and WAS will let you know when the new website goes live. After that, you will receive the WAS newsletters.','Deja tu contacto y la WAS te avisará cuando el nuevo portal esté en línea. Después, recibirás los boletines de la WAS.','Laissez vos coordonnées et la WAS vous préviendra quand le nouveau portail sera en ligne. Ensuite, vous recevrez les newsletters de la WAS.'],
'fte':['WhatsApp com código do país (opcional)','WhatsApp with country code (optional)','WhatsApp con código de país (opcional)','WhatsApp avec indicatif du pays (facultatif)'],
'fwa':['Autorizo a WAS a me avisar também por WhatsApp. Posso cancelar quando quiser.','I allow WAS to contact me on WhatsApp too. I can opt out at any time.','Autorizo a la WAS a avisarme también por WhatsApp. Puedo cancelar cuando quiera.','J’autorise la WAS à me prévenir aussi par WhatsApp. Je peux annuler quand je veux.'],
'ftx':['Confira o telefone: use o código do país, como em +55 31 99999-9999.','Check the phone number: include the country code, as in +1 212 555 0100.','Revisa el teléfono: usa el código de país, como en +34 600 000 000.','Vérifiez le numéro : indiquez l’indicatif du pays, comme +33 6 00 00 00 00.'],
'fwx':['Para receber o aviso por WhatsApp, marque a autorização do WhatsApp.','To be notified on WhatsApp, tick the WhatsApp permission box.','Para recibir el aviso por WhatsApp, marca la autorización de WhatsApp.','Pour être prévenu par WhatsApp, cochez l’autorisation WhatsApp.'],
'fok':['Pronto! Seu contato está cadastrado. A WAS avisa você no lançamento.','Done! Your details are registered. WAS will let you know at launch.','¡Listo! Tu contacto está registrado. La WAS te avisará en el lanzamiento.','C’est fait ! Vos coordonnées sont enregistrées. La WAS vous préviendra au lancement.'],
}
a,b=bloco('var T={','var TELA='); t=old[a:b]
for k,v in T.items():
    m=re.search(r"(?<=[\n,{])"+k+r":\[",t)
    if m:
        i=m.end(); dep=1; q=None
        while dep:
            c=t[i]
            if q:
                if c=='\\': i+=1
                elif c==q: q=None
            elif c in '\'"': q=c
            elif c=='[': dep+=1
            elif c==']': dep-=1
            i+=1
        t=t[:m.start()]+k+':'+J(v)+t[i:]
    else: t=t.replace('var T={','var T={\n'+k+':'+J(v)+',',1)
# ---------- números (k = chave da contagem ao vivo) ----------
N=[[10500,'+',['áreas protegidas no mapa','protected areas on the map','áreas protegidas en el mapa','aires protégées sur la carte'],''],
[353,'',['destinos de aventura','adventure destinations','destinos de aventura','destinations d’aventure'],'destinos'],
[246,'',['exploradores','explorers','exploradores','explorateurs'],'exploradores'],
[486,'',['livros','books','libros','livres'],'livros'],
[300,'+',['rotas e caminhos no mapa','routes and trails on the map','rutas y caminos en el mapa','routes et chemins sur la carte'],''],
[589,'',['fotos em galerias','photos in galleries','fotos en galerías','photos en galeries'],'fotos'],
[199,'',['países na Burocracia de viagem','countries in Travel paperwork','países en Burocracia de viaje','pays dans Formalités de voyage'],''],
[4,'',['idiomas','languages','idiomas','langues'],'']]
# ---------- blocos com tela ----------
# aproveita os textos da 2.x e troca o que mudou
a,b=bloco('var F=[','var P='); fsrc=old[a:b]
def F(g,k,t_,p,bs,sc=1,**x): return dict(g=g,k=k,sc=sc,t=t_,p=p,b=bs,**x)
rows=[
F(0,'mapa',['Mapa da aventura','The Adventure Map','Mapa de la aventura','La carte de l’aventure'],
 ['O coração do portal novo: um mapa-múndi vivo para girar, aproximar e descobrir o planeta da aventura.','The heart of the new website: a living world map to spin, zoom and discover the planet of adventure.','El corazón del nuevo portal: un mapamundi vivo para girar, acercar y descubrir el planeta de la aventura.','Le cœur du nouveau portail : une carte du monde vivante pour tourner, zoomer et découvrir la planète de l’aventure.'],
 [['Mais de 10 mil pontos, em mais de 170 países e territórios','More than 10,000 points, in over 170 countries and territories','Más de 10 mil puntos, en más de 170 países y territorios','Plus de 10\u00a0000 points, dans plus de 170 pays et territoires'],
  ['Camadas de grandes cumes, cavernas, vulcões, castelos, naufrágios, mergulho, trekkings e baleias','Layers of great summits, caves, volcanoes, castles, shipwrecks, diving, treks and whales','Capas de grandes cumbres, cuevas, volcanes, castillos, naufragios, buceo, trekkings y ballenas','Couches de grands sommets, grottes, volcans, châteaux, épaves, plongée, treks et baleines'],
  ['Mais de 300 rotas de expedições e caminhos antigos, do passado e de hoje','More than 300 expedition routes and ancient trails, past and present','Más de 300 rutas de expediciones y caminos antiguos, del pasado y de hoy','Plus de 300 routes d’expéditions et chemins anciens, d’hier et d’aujourd’hui']],0),
F(0,'explorador',['Grandes exploradores','Great explorers','Grandes exploradores','Grands explorateurs'],
 ['Mais de 240 perfis de quem abriu o mapa do mundo, de Marco Polo a Neil Armstrong, contados com rigor e muitas imagens.','More than 240 profiles of those who opened up the map of the world, from Marco Polo to Neil Armstrong, told with rigour and plenty of images.','Más de 240 perfiles de quienes abrieron el mapa del mundo, de Marco Polo a Neil Armstrong, contados con rigor y muchas imágenes.','Plus de 240 portraits de ceux qui ont ouvert la carte du monde, de Marco Polo à Neil Armstrong, racontés avec rigueur et beaucoup d’images.'],
 [['Mapa interativo com as rotas de cada explorador','Interactive map with each explorer’s routes','Mapa interactivo con las rutas de cada explorador','Carte interactive avec les routes de chaque explorateur'],
  ['Linha do tempo da vida e os lugares por onde passou','Life timeline and the places visited','Línea de tiempo de la vida y los lugares por donde pasó','Chronologie de la vie et lieux visités'],
  ['Heróis Invisíveis: guias, cartógrafos e cientistas que fizeram tudo acontecer','Invisible Heroes: the guides, cartographers and scientists who made it all happen','Héroes Invisibles: guías, cartógrafos y científicos que lo hicieron posible','Héros invisibles : guides, cartographes et savants qui ont tout rendu possible']]),
'LINHA',
F(0,'destino',['Destinos de aventura','Adventure destinations','Destinos de aventura','Destinations d’aventure'],
 ['Mais de 350 parques, montanhas, mares e caminhos pelo mundo, prontos para inspirar a próxima viagem.','More than 350 parks, mountains, seas and trails around the world, ready to inspire your next trip.','Más de 350 parques, montañas, mares y caminos por el mundo, listos para inspirar el próximo viaje.','Plus de 350 parcs, montagnes, mers et chemins du monde entier, prêts à inspirer votre prochain voyage.'],
 [['Como chegar, melhor época, custos e o que fazer','How to get there, best season, costs and what to do','Cómo llegar, mejor época, costos y qué hacer','Accès, meilleure saison, budget et que faire'],
  ['Mapa, espécies do lugar e os exploradores que passaram por lá','Map, local wildlife and the explorers who passed through','Mapa, especies del lugar y los exploradores que pasaron por allí','Carte, espèces du lieu et explorateurs qui y sont passés'],
  ['Lugares parecidos no mundo, para comparar e sonhar','Similar places around the world, to compare and dream','Lugares parecidos en el mundo, para comparar y soñar','Des lieux semblables dans le monde, pour comparer et rêver']]),
F(0,'reportagem',['Grandes reportagens','Feature stories','Grandes reportajes','Grands reportages'],
 ['Histórias longas e ilustradas sobre lugares, povos e expedições, da Antártica ao Pantanal, de Socotra à Groenlândia.','Long, illustrated stories about places, peoples and expeditions, from Antarctica to the Pantanal, from Socotra to Greenland.','Historias largas e ilustradas sobre lugares, pueblos y expediciones, de la Antártida al Pantanal, de Socotra a Groenlandia.','De longues histoires illustrées sur des lieux, des peuples et des expéditions, de l’Antarctique au Pantanal, de Socotra au Groenland.'],
 [['Mais de 25 reportagens, com mapas e infográficos','More than 25 stories, with maps and infographics','Más de 25 reportajes, con mapas e infografías','Plus de 25 reportages, avec cartes et infographies'],
  ['Fotos com crédito e fatos conferidos em fonte aberta','Credited photos and facts checked against open sources','Fotos con crédito y datos verificados en fuente abierta','Photos créditées et faits vérifiés dans des sources ouvertes'],
  ['“Para ler”: os livros para ir mais fundo em cada tema','“Further reading”: books to go deeper into each subject','“Para leer”: los libros para profundizar en cada tema','« À lire » : les livres pour aller plus loin sur chaque sujet']]),
F(0,'andrich2',['Aventureiros','Adventurers','Aventureros','Aventuriers'],
 ['Quem vive a aventura hoje: velejadores, montanhistas, mergulhadores, pilotos, cineastas e as expedições da WAS.','Those living adventure today: sailors, mountaineers, divers, pilots, filmmakers and the WAS expeditions.','Quienes viven la aventura hoy: navegantes, montañistas, buzos, pilotos, cineastas y las expediciones de la WAS.','Ceux qui vivent l’aventure aujourd’hui : navigateurs, alpinistes, plongeurs, pilotes, cinéastes et les expéditions de la WAS.'],
 [['Perfis longos, com mapa das expedições','In-depth profiles, with expedition maps','Perfiles extensos, con mapa de las expediciones','Portraits détaillés, avec la carte des expéditions'],
  ['Fotos e vídeos das viagens','Photos and videos of the journeys','Fotos y videos de los viajes','Photos et vidéos des voyages'],
  ['Da Passagem Noroeste à Antártica, das cavernas ao Himalaia','From the Northwest Passage to Antarctica, from caves to the Himalaya','Del Paso del Noroeste a la Antártida, de las cuevas al Himalaya','Du passage du Nord-Ouest à l’Antarctique, des grottes à l’Himalaya']]),
F(1,'plantao',['Plantão WAS','WAS Newswire','Plantão WAS','Fil WAS'],
 ['As notícias de agora da exploração e da aventura, em notas rápidas, todos os dias.','Exploration and adventure news as it happens, in quick notes, every day.','Las noticias de ahora de la exploración y la aventura, en notas rápidas, todos los días.','L’actualité de l’exploration et de l’aventure, en brèves, tous les jours.'],
 [['Terra, oceanos, espaço, aventura, história e ciência','Earth, oceans, space, adventure, history and science','Tierra, océanos, espacio, aventura, historia y ciencia','Terre, océans, espace, aventure, histoire et science'],
  ['Curadoria da WAS, com link para a fonte original','Curated by WAS, with a link to the original source','Curaduría de la WAS, con enlace a la fuente original','Sélection de la WAS, avec lien vers la source originale'],
  ['O que aconteceu neste mesmo dia, em outros tempos','What happened on this same day, in other times','Lo que ocurrió este mismo día, en otros tiempos','Ce qui s’est passé ce même jour, en d’autres temps']]),
F(1,'radar',['Radar WAS','WAS Radar','Radar WAS','Radar WAS'],
 ['Os altos e baixos do mundo da aventura: o que está mudando para quem viaja e explora.','The ups and downs of the adventure world: what is changing for those who travel and explore.','Los altos y bajos del mundo de la aventura: lo que está cambiando para quien viaja y explora.','Les hauts et les bas du monde de l’aventure : ce qui change pour ceux qui voyagent et explorent.'],
 [['O que mudou, o que fazer e quando conferir de novo','What changed, what to do and when to check again','Qué cambió, qué hacer y cuándo volver a revisar','Ce qui a changé, que faire et quand revérifier'],
  ['Temporadas, regras, clima, fauna e custos','Seasons, rules, climate, wildlife and costs','Temporadas, reglas, clima, fauna y costos','Saisons, règles, climat, faune et coûts'],
  ['Com data de atualização e fontes','With update dates and sources','Con fecha de actualización y fuentes','Avec date de mise à jour et sources']]),
F(1,'alerta',['Alerta WAS','WAS Alert','Alerta WAS','Alerte WAS'],
 ['Os lugares que pedem cuidado extra agora. Confira antes de embarcar.','The places that need extra care right now. Check before you set off.','Los lugares que piden cuidado extra ahora. Consúltalo antes de embarcar.','Les endroits qui demandent une prudence accrue en ce moment. Vérifiez avant de partir.'],
 [['Conflitos e avisos de viagem de governos','Conflicts and government travel advisories','Conflictos y avisos de viaje de gobiernos','Conflits et avis aux voyageurs des gouvernements'],
  ['Terremotos, vulcões, furacões, inundações e epidemias','Earthquakes, volcanoes, hurricanes, floods and epidemics','Terremotos, volcanes, huracanes, inundaciones y epidemias','Séismes, volcans, ouragans, inondations et épidémies'],
  ['Atualizado várias vezes por dia, a partir de fontes oficiais','Updated several times a day, from official sources','Actualizado varias veces al día, a partir de fuentes oficiales','Mis à jour plusieurs fois par jour, à partir de sources officielles']]),
F(1,'burocracia',['Burocracia de viagem','Travel paperwork','Burocracia de viaje','Formalités de voyage'],
 ['O que você precisa para entrar em cada país, com o seu passaporte.','What you need to enter each country, with your own passport.','Lo que necesitas para entrar en cada país, con tu pasaporte.','Ce qu’il faut pour entrer dans chaque pays, avec votre passeport.'],
 [['Visto, validade do passaporte, vacinas, seguro e formulários','Visa, passport validity, vaccinations, insurance and forms','Visado, validez del pasaporte, vacunas, seguro y formularios','Visa, validité du passeport, vaccins, assurance et formulaires'],
  ['199 países e territórios, num globo que muda de cor com o seu passaporte','199 countries and territories, on a globe that changes colour with your passport','199 países y territorios, en un globo que cambia de color con tu pasaporte','199 pays et territoires, sur un globe qui change de couleur selon votre passeport'],
  ['Fonte oficial e data em cada informação','Official source and date for every item','Fuente oficial y fecha en cada dato','Source officielle et date pour chaque information']]),
F(2,'livros',['Biblioteca da aventura','The adventure library','Biblioteca de la aventura','La bibliothèque de l’aventure'],
 ['Os livros que fizeram e contaram a história da aventura, com capa, resumo e onde encontrar.','The books that made and told the story of adventure, with cover, summary and where to find them.','Los libros que hicieron y contaron la historia de la aventura, con portada, resumen y dónde encontrarlos.','Les livres qui ont fait et raconté l’histoire de l’aventure, avec couverture, résumé et où les trouver.'],
 [['Mais de 450 livros, em estantes por tema','More than 450 books, on shelves by theme','Más de 450 libros, en estanterías por tema','Plus de 450 livres, rangés par thème'],
  ['Primeiras edições, clássicos e o que vale ler hoje','First editions, classics and what is worth reading today','Primeras ediciones, clásicos y lo que vale leer hoy','Premières éditions, classiques et ce qui vaut d’être lu aujourd’hui'],
  ['“Monte a sua coleção”: escolha e guarde os seus livros','“Build your collection”: pick and keep your books','“Arma tu colección”: elige y guarda tus libros','« Composez votre collection » : choisissez et gardez vos livres']],bk=1),
F(2,'jornais',['Hemeroteca: quando a aventura virou notícia','Newspaper archive: when adventure made the news','Hemeroteca: cuando la aventura fue noticia','Archives de presse : quand l’aventure faisait la une'],
 ['As páginas de jornal que o mundo leu, no dia seguinte, sobre as grandes conquistas e tragédias da exploração.','The newspaper pages the world read, the day after, about the great feats and tragedies of exploration.','Las páginas de periódico que el mundo leyó, al día siguiente, sobre las grandes hazañas y tragedias de la exploración.','Les pages de journaux que le monde a lues, le lendemain, sur les grands exploits et les tragédies de l’exploration.'],
 [['A corrida ao Polo Sul, o Endurance, a travessia de Lindbergh, o Everest','The race to the South Pole, the Endurance, Lindbergh’s crossing, Everest','La carrera al Polo Sur, el Endurance, la travesía de Lindbergh, el Everest','La course au pôle Sud, l’Endurance, la traversée de Lindbergh, l’Everest'],
  ['Mais de 120 páginas, de jornais de cinco países','More than 120 pages, from newspapers in five countries','Más de 120 páginas, de periódicos de cinco países','Plus de 120 pages, de journaux de cinq pays'],
  ['Busca por jornal, cidade, pessoa ou assunto','Search by newspaper, city, person or subject','Búsqueda por periódico, ciudad, persona o tema','Recherche par journal, ville, personne ou sujet']]),
F(2,'filmes',['Filmoteca da WAS','WAS Film Library','Filmoteca de la WAS','Filmothèque de la WAS'],
 ['Gelo, selva, deserto, alto-mar e Lua: os filmes que registraram a aventura humana, com a história por trás de cada imagem.','Ice, jungle, desert, high seas and the Moon: the films that recorded the human adventure, with the story behind each image.','Hielo, selva, desierto, alta mar y Luna: las películas que registraron la aventura humana, con la historia detrás de cada imagen.','Glace, jungle, désert, haute mer et Lune : les films qui ont enregistré l’aventure humaine, avec l’histoire derrière chaque image.'],
 [['Mais de meio século de filmagem, de 1914 a 1969','More than half a century of filming, from 1914 to 1969','Más de medio siglo de filmación, de 1914 a 1969','Plus d’un demi-siècle de tournages, de 1914 à 1969'],
  ['Ficha técnica, contexto e sinopse da WAS','Credits, context and a WAS synopsis','Ficha técnica, contexto y sinopsis de la WAS','Fiche technique, contexte et synopsis de la WAS'],
  ['Origem e direitos de cada filme conferidos','Origin and rights checked for every film','Origen y derechos de cada película verificados','Origine et droits de chaque film vérifiés']]),
]
# bloco da linha do tempo vem inteiro da 2.x
i=fsrc.index('{info:1'); j=fsrc.index('{k:2,',i); linha='{g:0,'+fsrc[i+1:j].rstrip().rstrip(',')
linha=re.sub(r"i:C1\+'[^']*',",'',linha)
Fjs='var F=[\n'+',\n'.join(linha if r=='LINHA' else J(r) for r in rows)+'];\n'
# ---------- exploradores ----------
feito={'marco-polo':['Rota da Seda, século XIII','Silk Road, 13th century','Ruta de la Seda, siglo XIII','Route de la soie, XIIIe siècle'],
'zheng-he':['As frotas do tesouro, 1405–1433','The treasure fleets, 1405–1433','Las flotas del tesoro, 1405–1433','Les flottes du trésor, 1405–1433'],
'leif-erikson':['América do Norte, por volta do ano 1000','North America, around the year 1000','América del Norte, hacia el año 1000','Amérique du Nord, vers l’an 1000'],
'amerigo-vespucci':['O nome da América','The name of America','El nombre de América','Le nom de l’Amérique'],
'francis-drake':['Volta ao mundo, 1577–1580','Around the world, 1577–1580','Vuelta al mundo, 1577–1580','Tour du monde, 1577–1580'],
'pedro-alvares-cabral':['Brasil, 1500','Brazil, 1500','Brasil, 1500','Brésil, 1500'],
'henry-morton-stanley':['O rio Congo, 1874–1877','The Congo River, 1874–1877','El río Congo, 1874–1877','Le fleuve Congo, 1874–1877'],
'robert-falcon-scott':['Polo Sul, 1912','South Pole, 1912','Polo Sur, 1912','Pôle Sud, 1912'],
'robert-peary':['A corrida ao Polo Norte, 1909','The race to the North Pole, 1909','La carrera al Polo Norte, 1909','La course au pôle Nord, 1909'],
'fridtjof-nansen':['Deriva do Fram, 1893–1896','The drift of the Fram, 1893–1896','La deriva del Fram, 1893–1896','La dérive du Fram, 1893–1896'],
'edmund-hillary':['Everest, 1953']*4,'tenzing-norgay':['Everest, 1953']*4,
'valentina-tereshkova':['A primeira mulher no espaço, 1963','The first woman in space, 1963','La primera mujer en el espacio, 1963','La première femme dans l’espace, 1963'],
'candido-rondon':['O sertão e a Amazônia, 1890–1930','The Brazilian backlands and the Amazon, 1890–1930','El sertón y la Amazonia, 1890–1930','Le sertão et l’Amazonie, 1890–1930']}
a,b=bloco('var P=[','var M='); ps=old[a:b]
for m in re.finditer(r"\[(['\"])([a-z-]+)\1,.*?\.(?:jpe?g|webp)\1?['\"],\s*(\[[^\]]*\])",ps):
    s=m.group(2); v=m.group(3)
    feito.setdefault(s,[y or z for y,z in re.findall(r"'([^']*)'|\"([^\"]*)\"",v)])
D=[{i['s']:i for i in json.load(open(f'ferramentas/teaser/dados/ex-{l}.json'))['itens']} for l in 'pt en es fr'.split()]
P=[]
rec=['Imagem recortada.','Image cropped.','Imagen recortada.','Image recadrée.']
for f in sorted(os.listdir('v1/teaser/ex')):
    s=f[:-5]; assert len(feito[s])==4,s
    n=[d[s]['n'] for d in D]; c=[d[s]['cr'] for d in D]
    if s=='marco-polo': c=[re.sub(r'^.*?: .*?\. (?=\w+ )','',x) for x in c]
    assert all(c),s
    if 'ecortad' not in c[0]: c=[x+' '+r for x,r in zip(c,rec)]
    P.append([s,n[0] if len(set(n))==1 else n,feito[s],c])
print(len(P),'exploradores'); print(P[[p[0] for p in P].index('marco-polo')][3])
# ---------- E tem mais ----------
a,b=bloco('var M=[','var R='); msrc=old[a:b].rstrip()
extra=[
['exp',['Expedições históricas','Historic expeditions','Expediciones históricas','Expéditions historiques'],['Das frotas de Zheng He à Kon-Tiki: as viagens que mudaram o mapa.','From Zheng He’s fleets to Kon-Tiki: the voyages that changed the map.','De las flotas de Zheng He a la Kon-Tiki: los viajes que cambiaron el mapa.','Des flottes de Zheng He au Kon-Tiki : les voyages qui ont changé la carte.']],
['hero',['Heróis Invisíveis','Invisible Heroes','Héroes Invisibles','Héros invisibles'],['Quem fez as grandes explorações acontecerem e quase ninguém conhece.','The people who made the great explorations happen, and whom few remember.','Quienes hicieron posibles las grandes exploraciones y casi nadie conoce.','Ceux qui ont rendu possibles les grandes explorations, et que presque personne ne connaît.']],
['map',['Mapas históricos','Historic maps','Mapas históricos','Cartes historiques'],['O mundo como era imaginado, de Hereford a Mercator, com zoom.','The world as it was imagined, from Hereford to Mercator, with zoom.','El mundo como se lo imaginaba, de Hereford a Mercator, con zoom.','Le monde tel qu’on l’imaginait, de Hereford à Mercator, avec zoom.']],
['doc',['Cartas e diários','Letters and journals','Cartas y diarios','Lettres et journaux de bord'],['Colombo, Cook, Darwin, Amundsen e outros, nas próprias palavras.','Columbus, Cook, Darwin, Amundsen and others, in their own words.','Colón, Cook, Darwin, Amundsen y otros, en sus propias palabras.','Colomb, Cook, Darwin, Amundsen et d’autres, dans leurs propres mots.']],
['aud',['Vozes da aventura','Voices of adventure','Voces de la aventura','Voix de l’aventure'],['Shackleton em 1910, o sinal do Sputnik, Gagarin e a Apollo 11, em áudio original.','Shackleton in 1910, the Sputnik signal, Gagarin and Apollo 11, in original audio.','Shackleton en 1910, la señal del Sputnik, Gagarin y el Apolo 11, en audio original.','Shackleton en 1910, le signal de Spoutnik, Gagarine et Apollo 11, en audio original.']],
['cruz',['Saúde do viajante','Travel health','Salud del viajero','Santé du voyageur'],['Vacinas, malária e guias curtos de saúde, país por país, com fontes oficiais.','Vaccines, malaria and short health guides, country by country, with official sources.','Vacunas, malaria y guías cortas de salud, país por país, con fuentes oficiales.','Vaccins, paludisme et guides santé courts, pays par pays, avec des sources officielles.']],
['boia',['Resgate e emergência','Rescue and emergency','Rescate y emergencia','Secours et urgences'],['Os telefones de emergência de 243 países e territórios, com fonte e data.','Emergency numbers for 243 countries and territories, with source and date.','Los teléfonos de emergencia de 243 países y territorios, con fuente y fecha.','Les numéros d’urgence de 243 pays et territoires, avec source et date.']],
['paw',['Fauna dos destinos','Wildlife of the destinations','Fauna de los destinos','La faune des destinations'],['As espécies que você pode encontrar em cada lugar.','The species you may come across in each place.','Las especies que puedes encontrar en cada lugar.','Les espèces que vous pouvez croiser dans chaque lieu.']]]
M=msrc[:-2]+',\n'+',\n'.join(J(e) for e in extra)+'];\n'
# ---------- reportagens ----------
a,b=bloco('var R=[','var SH='); r=old[a:b]
caps=[]
def tr(m):
    f=m.group(1); p=leve(f,960); caps.append((f,p)); return '["'+p+'"'
r=re.sub(r'\["([0-9a-f]{24}_[^"]+)"',tr,r)
def wc(a): return [a+', via Wikimedia Commons.',a.replace('Foto:','Photo:').replace('domínio público','public domain').replace('Força Aérea dos EUA','US Air Force')+', via Wikimedia Commons.',a.replace('domínio público','dominio público').replace('Força Aérea dos EUA','Fuerza Aérea de EE. UU.')+', vía Wikimedia Commons.',a.replace('Foto:','Photo :').replace('domínio público','domaine public').replace('Força Aérea dos EUA','US Air Force')+', via Wikimedia Commons.']
B={x['p']:x for x in json.load(open('v1/busca/indice.json'))['itens']}
def tit(s): return [B['/world/'+s]['l'][l][2] for l in 'pt en es fr'.split()]
novas=[['leves-h/Waldseemuller_map_2-28fdfc9a-1600.webp',tit('continents'),['Mapa de Martin Waldseemüller, 1507. Domínio público, via Wikimedia Commons.','Map by Martin Waldseemüller, 1507. Public domain, via Wikimedia Commons.','Mapa de Martin Waldseemüller, 1507. Dominio público, vía Wikimedia Commons.','Carte de Martin Waldseemüller, 1507. Domaine public, via Wikimedia Commons.'],'50% 50%'],
['leves-h/Aurora_borealis_over_Eielson_Air_Force_Base__Alaska-5c9837cc-1600.webp',tit('auroras'),wc('Foto: Joshua Strang, Força Aérea dos EUA, domínio público'),'50% 50%'],
['leves-h/ESO_-_Milky_Way-db692ce8-1600.webp',tit('astrophotography'),wc('Foto: ESO/S. Brunier, CC BY 4.0'),'50% 50%'],
['leves-c/PSM_V57_D097_Hms_beagle_in_the_straits_of_magellan-5eef7f5f-960.webp',tit('science-ships'),['O HMS Beagle no Estreito de Magalhães, revista Popular Science Monthly, 1900. Domínio público, via Wikimedia Commons.','HMS Beagle in the Strait of Magellan, Popular Science Monthly, 1900. Public domain, via Wikimedia Commons.','El HMS Beagle en el estrecho de Magallanes, revista Popular Science Monthly, 1900. Dominio público, vía Wikimedia Commons.','Le HMS Beagle dans le détroit de Magellan, revue Popular Science Monthly, 1900. Domaine public, via Wikimedia Commons.'],'50% 50%']]
from PIL import Image
for n in novas:
    p=n[0]; im=Image.open('v1/'+p); print(p,im.size)
    if '-1600' in p:
        q='v1/teaser/img/'+os.path.basename(p).replace('-1600','-960'); os.path.exists(q) or im.convert('RGB').resize((960,round(im.height*960/im.width)),Image.LANCZOS).save(q,'WEBP',quality=78,method=6); n[0]=q[3:]
r='var R=[\n'+',\n'.join(J(n) for n in novas)+','+r[len('var R=['):]
print(r.count('\n["'),'reportagens')
# capa: mapa novo + fotos fortes, em ordem sorteada
fortes=['ant-paradise','pnw-hero','grl-hero','tm-hero','ysr-hero','socotra-hero','cas-hero','rc-skitour']
hero=[]
for f,p in caps:
    if any(x in f for x in fortes): hero.append([p.rsplit('/',1)[0]+'/'+os.path.basename(p),leve(f,1600)])
hero.append(['teaser/img/Aurora_borealis_over_Eielson_Air_Force_Base__Alaska-5c9837cc-960.webp','leves-h/Aurora_borealis_over_Eielson_Air_Force_Base__Alaska-5c9837cc-1600.webp'])
hero.append(['teaser/img/ESO_-_Milky_Way-db692ce8-960.webp','leves-h/ESO_-_Milky_Way-db692ce8-1600.webp'])
print(len(hero),'fotos de capa')
# ---------- resto do código ----------
a=old.index('var SH='); b=old.index('var SV='); sh=old[a:b]
sh=sh[sh.index('\ns:[')+1:]
SH="var SH={t:"+J(['A World Adventure Society faz 10 anos e abre o seu novo portal em 31 de dezembro, às 23h59 UTC (20h59 em Belo Horizonte): o último minuto de uma década, o primeiro passo da próxima. Mapas, exploradores, destinos, reportagens e livros para quem vive a aventura. Veja o que vem por aí:','The World Adventure Society turns 10 and opens its new website on December 31, at 23:59 UTC (8:59 PM in Belo Horizonte): the last minute of a decade, the first step of the next. Maps, explorers, destinations, stories and books for those who live for adventure. See what is coming:','La World Adventure Society cumple 10 años y abre su nuevo portal el 31 de diciembre, a las 23:59 UTC (20:59 en Belo Horizonte): el último minuto de una década, el primer paso de la próxima. Mapas, exploradores, destinos, reportajes y libros para quienes viven la aventura. Mira lo que viene:','La World Adventure Society fête ses 10 ans et ouvre son nouveau portail le 31 décembre, à 23 h 59 UTC (20 h 59 à Belo Horizonte) : la dernière minute d’une décennie, le premier pas de la suivante. Cartes, explorateurs, destinations, reportages et livres pour ceux qui vivent l’aventure. Découvrez ce qui arrive :'])+',\n'+sh
SH=SH.rstrip(); assert SH.endswith('};')
SH=SH[:-2]+""",
exp:G+'<path d="M20 6v20M20 8c7 2 10 7 11 14H20M20 11c-5 2-8 6-9 11h9"/><path d="M6 27h28c-1 4-4 7-8 7H14c-4 0-7-3-8-7z" stroke="#b90000"/></g>',
hero:G+'<circle cx="20" cy="13" r="7"/><path d="M7 35c0-8 6-12 13-12s13 4 13 12" stroke-dasharray="4 4" stroke="#b90000"/></g>',
map:G+'<path d="M5 10l10-4 10 4 10-4v24l-10 4-10-4-10 4z"/><path d="M15 6v24M25 10v24" stroke="#b90000"/></g>',
doc:G+'<path d="M10 5h15l6 6v24H10z"/><path d="M25 5v6h6"/><path d="M15 18h11M15 23h11M15 28h7" stroke="#b90000"/></g>',
aud:G+'<path d="M15 9a5 5 0 0 1 10 0v10a5 5 0 0 1-10 0z"/><path d="M9 18a11 11 0 0 0 22 0M20 29v6M14 35h12" stroke="#b90000"/></g>',
paw:G+'<ellipse cx="20" cy="27" rx="8" ry="6.500" stroke="#b90000"/><circle cx="9" cy="18" r="3"/><circle cx="16" cy="11" r="3"/><circle cx="24" cy="11" r="3"/><circle cx="31" cy="18" r="3"/></g>',
cruz:G+'<circle cx="20" cy="20" r="15"/><path d="M20 12v16M12 20h16" stroke="#b90000"/></g>',
boia:G+'<circle cx="20" cy="20" r="15"/><circle cx="20" cy="20" r="6.500" stroke="#b90000"/><path d="M9.400 9.400l6 6M30.600 9.400l-6 6M9.400 30.600l6-6M30.600 30.600l-6-6"/></g>'};
"""
a=old.index('var TL='); b=old.index('var BKC='); TL=old[a:b]
a=old.index('var BKC='); b=old.index('function BOOKS'); BKC=re.sub(r'"([0-9a-f]{24}_capa[^"]+)"',lambda m:'"'+leve(m.group(1),480)+'"',old[a:b])
tail=old[old.index('function BOOKS'):]
def sub(x,y,n=1):
    global tail
    assert tail.count(x)>=1,x[:80]; tail=tail.replace(x,y)
sub("C1+c[0]","W+c[0]")
a=tail.index('var TOP=['); b=tail.index('\n',a); tail=tail[:a]+"R=shuf(R);"+tail[b:]
# números
a=tail.index("var h='';N.forEach"); b=tail.index("h='';P.forEach"); tail=tail[:a]+r"""var h='';N.forEach(function(n){h+='<div class="wt-num wt-rv z"><b data-n="'+n[0]+'"'+(n[3]?' data-k="'+n[3]+'"':'')+'><span>0</span><i>'+n[1]+'</i></b><span>'+esc(x(n[2]))+'</span></div>'});$('wt-numsin').innerHTML=h;
/* números ao vivo: vêm do nosso Worker; se falhar, ou vier um número estranho, ficam os de cima */
try{fetch(W+'cms/contagens-1.json').then(function(r){return r.json()}).then(function(j){root.querySelectorAll('[data-k]').forEach(function(b){var v=j.total&&+j.total[b.getAttribute('data-k')],o=+b.getAttribute('data-n');if(v&&v>=o*.8&&v<o*5){b.setAttribute('data-n',v);if(b.getAttribute('data-ok'))countUp(b)}})}).catch(function(){})}catch(e){}
[0,1,2].forEach(function(g){h='';F.filter(function(f){return f.g==g}).forEach(function(f,k){var rev=(k+g)%2==1,fig=f.info?TLINFO():'<div class="wt-dev"><div class="wt-bar"><i></i><i></i><i></i><span>worldadventuresociety.org</span></div><div class="wt-scr '+(f.sc?'sc':'kb')+'"><img src="'+W+'teaser/telas-"""+TELAS+r"""/'+f.k+'-'+LG+'.webp" alt="'+esc(x(TELA))+': '+esc(x(f.t))+'" loading="lazy" decoding="async"></div></div><figcaption>'+esc(x(TELA))+'</figcaption>';
h+='<section class="wt-row'+(rev?' rev':'')+'"><figure class="wt-rfig wt-rv '+(rev?'r':'l')+'">'+fig+'</figure><div class="wt-rtx wt-rv"><span class="wt-tag">'+x(NOVO)+'</span><h3>'+esc(x(f.t))+'</h3><p>'+esc(x(f.p))+'</p><ul>'+f.b.map(function(b,j){return '<li style="transition-delay:'+(.25+j*.15)+'s">'+esc(x(b))+'</li>'}).join('')+'</ul></div>'+(f.bk?BOOKS():'')+'</section>'});$('wt-rows'+g).innerHTML=h});
"""+tail[b:]
# mosaico (22/12 10h25): 10 fotos (6 no celular), cada uma de um tema; a cada 5 s uma delas troca
a=tail.index("[0,1,2].forEach(function(g){h='';F.filter"); tail=tail[:a]+r"""(function(){var s=document.createElement('section');s.className='wt-sec wt-mos';s.innerHTML='<p class="wt-k2 wt-rv">'+esc(x(T.kmo))+'</p><h2 class="wt-h2 wt-rv">'+esc(x(T.hmo))+'</h2><div class="wt-mo wt-rv" id="wt-mo"></div><div class="wt-outros"><button type="button" class="wt-sb" id="wt-omo">'+esc(x(T.omo))+'</button></div>';$('wt-nums').parentNode.insertBefore(s,$('wt-nums').nextSibling);
var N=innerWidth<768?6:10,q={},g=$('wt-mo'),vis=false,cur=[],ult=-1;
/* 22/12 12h06, Alberto: nunca dois quadros do mesmo fotógrafo ao mesmo tempo */
var espera=false;function autor(m){return m[3].split(',')[0].trim().toLowerCase()}
function tira(t){var au=cur.map(autor);function livre(m){return au.indexOf(autor(m))<0}
for(var v=0;v<2;v++){if(v||!q[t]||!q[t].length)q[t]=shuf(MO.filter(function(m){return m[1]==t&&cur.indexOf(m)<0}));for(var i=q[t].length-1;i>=0;i--)if(livre(q[t][i]))return q[t].splice(i,1)[0]}
return null}
var temas=[];MO.forEach(function(m){if(temas.indexOf(m[1])<0)temas.push(m[1])});
function fig(m){return '<img src="'+W+'teaser/mos/'+m[0]+'.webp" alt="'+esc(nm(m[2]))+'" width="720" height="540" decoding="async"><div class="wt-moc"><b>'+esc(nm(m[2]))+'</b><span>'+esc(m[3])+'</span></div>'}
function tudo(){cur=[];espera=false;var ts=shuf(temas),j=0;while(cur.length<N&&j<ts.length*3){var m=tira(ts[j++%ts.length]);if(m)cur.push(m)}g.innerHTML=cur.map(function(m){return '<div class="wt-mof"><div class="wt-moi on">'+fig(m)+'</div></div>'}).join('')}
function troca(){if(!vis||document.hidden||espera)return;var c=g.children,k;do{k=Math.floor(Math.random()*c.length)}while(k==ult||(c[k].matches&&c[k].matches(':hover')));ult=k;
var em=cur.map(function(m){return m[1]}),livres=temas.filter(function(t){return em.indexOf(t)<0}),m=tira(livres.length&&Math.random()<.7?livres[Math.floor(Math.random()*livres.length)]:em[k]);if(!m)return;
var d=document.createElement('div');d.className='wt-moi';d.innerHTML=fig(m);var im=d.querySelector('img'),cel=c[k];espera=d;im.onerror=function(){if(espera==d)espera=false};im.onload=function(){if(espera==d)espera=false;if(!cel.parentNode)return;cur[k]=m;cel.appendChild(d);void d.offsetWidth;d.classList.add('on');setTimeout(function(){while(cel.children.length>1)cel.removeChild(cel.firstChild)},1500)}}
function comeca(){if(!cur.length)tudo()}
if('IntersectionObserver' in window)new IntersectionObserver(function(e){vis=e[0].isIntersecting;if(vis)comeca()},{rootMargin:'300px'}).observe(g);else{vis=true;comeca()}
setInterval(troca,5000);$('wt-omo').addEventListener('click',tudo)})();
"""+tail[a:]
# exploradores: dez sorteados entre os mais famosos, sem repetir até acabar a lista
a=tail.index("h='';P.forEach"); b=tail.index("h='';M.forEach"); tail=tail[:a]+r"""var fila=[],QTD=innerWidth<768?4:10; /* 22/12 08h02, Alberto: no celular, 4 */
function dez(){var s=[];while(s.length<QTD){if(!fila.length)fila=shuf(P.filter(function(p){return s.indexOf(p)<0}));s.push(fila.pop())}return s}
function cards(vis){$('wt-pgrid').innerHTML=dez().map(function(p,k){return '<figure class="wt-p wt-rv" style="transition-delay:'+(k%5)*.1+'s"><div class="wt-pw"><img src="'+W+'teaser/ex/'+p[0]+'.webp" alt="'+esc(nm(p[1]))+'" width="600" height="800"'+(vis?'':' loading="lazy"')+' decoding="async"></div><h3>'+esc(nm(p[1]))+'</h3><span class="d">'+esc(x(p[2]))+'</span><figcaption>'+esc(x(p[3]))+'</figcaption></figure>'}).join('');if(vis)setTimeout(function(){$('wt-pgrid').querySelectorAll('.wt-rv').forEach(function(c){c.classList.add('vis')})},60)}
cards();$('wt-outros').addEventListener('click',function(){cards(1)});
"""+tail[b:]
sub("src=\"'+C1+o[0]+'\"","src=\"'+W+o[0]+'\"")
sub('alt="\'+esc(x(o[1]))+\'" loading="lazy">','alt="\'+esc(x(o[1]))+\'" loading="lazy" decoding="async">')
a=tail.index('var HERO='); b=tail.index('\n',a); tail=tail[:a]+"""var big=innerWidth*(window.devicePixelRatio||1)>1000;
var CAPA=W+'home/mapa-capa-v2-'+(innerWidth>850?2400:1600)+'.webp';
var HERO=[[CAPA,CRM]].concat(shuf(HF).slice(0,6).map(function(f){var c='';R.forEach(function(r){if(r[0].split('/').pop().replace(/-\\d+\\.webp$/,'')==f[0].split('/').pop().replace(/-\\d+\\.webp$/,''))c=r[2]});return [W+f[big?1:0],c]}));"""+tail[b:]
sub("var b=e.target.querySelector('[data-n]');if(b)countUp(b)","var b=e.target.querySelector('[data-n]');if(b){b.setAttribute('data-ok','1');countUp(b)}")
a=tail.index("root.querySelectorAll('.wt-scr.sc img')"); b=tail.index('\n',a); tail=tail[:a]+"root.querySelectorAll('.wt-scr.sc img').forEach(function(im){function f(){if(im.clientHeight)im.style.setProperty('--d',Math.min(0,im.parentNode.clientHeight-im.clientHeight)+'px')}if(im.complete)f();im.addEventListener('load',f);addEventListener('resize',f)});"+tail[b:]
# formulário: telefone opcional e autorização do WhatsApp
sub("ok.hidden=true;er.hidden=true;bt.disabled=true;","""var tel=f.elements['Telefone'].value.trim(),wa=f.elements['WhatsApp'].checked,dg=tel.replace(/\\D/g,'');
if(L==0&&tel&&!/^(\\+|00)/.test(tel)&&/^0?[1-9]\\d{9,10}$/.test(dg)){tel='+55 '+dg.replace(/^0/,'');dg=tel.replace(/\\D/g,'');f.elements['Telefone'].value=tel}
if(tel&&(dg.length<8||dg.length>15||!/^(\\+|00)/.test(tel))){er.textContent=x(T.ftx);er.hidden=false;f.elements['Telefone'].focus();return}
if(tel&&!wa){er.textContent=x(T.fwx);er.hidden=false;f.elements['WhatsApp'].focus();return}er.textContent=x(T.fer);
ok.hidden=true;er.hidden=true;bt.disabled=true;""")
sub("d.append('fields[Autorização]','true');","d.append('fields[Autorização]','true');if(tel){d.append('fields[Telefone]',tel);d.append('fields[Autorização WhatsApp]',T.fwa[L])}")
sub("var cap=f.querySelector('.wt-cap')","var wb=f.querySelector('.wt-wa');f.elements['Telefone'].addEventListener('input',function(){wb.hidden=!this.value.trim()});\nvar cap=f.querySelector('.wt-cap')")
# reCAPTCHA só quando o formulário chega perto (menos peso e menos rastreio)
sub("gs.async=true;document.head.appendChild(gs);","gs.async=true;var pos=0;function cg(){if(!pos){pos=1;document.head.appendChild(gs)}}if('IntersectionObserver' in window)new IntersectionObserver(function(e,o){if(e[0].isIntersecting){cg();o.disconnect()}},{rootMargin:'900px'}).observe(f);else cg();")
sub("ok.hidden=true;er.hidden=true;bt.disabled=true;bt.textContent","ok.hidden=true;er.hidden=true;bt.disabled=true;bt.textContent")
head=old[:old.index('function fr(s)')]
head=re.sub(r"^/\*.*?\*/","/* WAS · página teaser do lançamento · v"+V+" · 22/12/2026 · contagem até 31/12/2026 23h59 UTC (20h59 em Belo Horizonte)\n   Gerado por ferramentas/teaser/gera.py. Fotos, telas e números vêm do nosso Worker. Nunca editar: versão nova = arquivo novo.\n   Desfazer: voltar o código da página guardado em backup-webflow/teaser-3.0.0-2026-12-22/. */",head,flags=re.S)
head=re.sub(r"var C1=.*?;\n","var W=window.WAS_TESTE||'https://was-mapa-dados.albertoandrich.workers.dev/v1/';\n",head)
mid=old[old.index('function fr(s)'):old.index('var T={')]
CR="var CRM="+J(['Imagem: Mapa da aventura, World Adventure Society.','Image: Adventure Map, World Adventure Society.','Imagen: Mapa de la aventura, World Adventure Society.','Image : Carte de l’aventure, World Adventure Society.'])+";\n"
tela=old[old.index('var TELA='):old.index('var N=')]
MOS='var MO='+J(json.load(open('ferramentas/teaser/mosaico.json')))+';\n'
js=head+mid+t+tela+MOS+'var N='+J(N)+';\n'+Fjs+'var P='+J(P).replace('],["','],\n["')+';\n'+M+r+SH+CR+'var HF='+J(hero)+';\n'+TL+BKC+tail
js=js.replace("function wc(a)","function wc_(a)") if 'wc(' not in js.replace('function wc(a)','') else js
js=js.replace('<figcaption>','<div class="wt-fc">').replace('</figcaption>','</div>') # o script de legendas do site alinha todo figcaption; aqui não
assert 'website-files' not in js, re.findall(r'.{40}website-files.{60}',js)
assert not re.search(r"\bC[12]\+",js), re.findall(r".{30}\bC[12]\+.{40}",js)
css+="""
/* 3.0.0 (22/12/2026) */
.wt-numsin{grid-template-columns:repeat(4,1fr);row-gap:clamp(26px,3vw,48px)}
.wt figcaption,.wt figcaption *,.wt-rc p{text-align:left!important}
.wt-p img{object-position:50% 0}
.wt-p{display:flex;flex-direction:column}.wt-p figcaption{margin-top:auto}
.wt-p .wt-pw{flex:none;aspect-ratio:auto;height:auto}.wt-p .wt-pw img{aspect-ratio:3/4;height:auto;min-height:100%}
.wt-outros{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:16px;margin-top:28px}.wt-outros .wt-more{margin:0}
.wt-outros .wt-sb{min-height:48px;height:auto;line-height:1.2;padding:12px 24px}
.wt-sb:focus-visible,.wt-btn:focus-visible,.wt-arws button:focus-visible,.wt-lg a:focus-visible{outline:3px solid #fff;outline-offset:2px}
.wt-grp{padding-top:clamp(90px,11vw,170px)}
.wt-cons[hidden]{display:none}
.wt-mgrid{grid-template-columns:repeat(4,1fr)}
/* 22/12 08h04, Alberto: setas das reportagens à esquerda, vermelhas, laranja no hover */
.wt-arws{justify-content:flex-start;gap:14px;margin:30px 0 26px}
.wt .wt-arws button{width:60px;height:60px;border:0;background:var(--r);color:#fff;font-size:36px;font-weight:700;display:flex;align-items:center;justify-content:center;padding:0 0 5px;box-shadow:0 6px 22px rgba(185,0,0,.4);transition:background .2s,transform .2s}
.wt .wt-arws button:hover,.wt .wt-arws button:focus-visible{background:#f0641e;transform:scale(1.08)}
@media (max-width:767px){.wt .wt-arws{display:none}}
@media (max-width:1199px){.wt-mgrid{grid-template-columns:repeat(3,1fr)}}
@media (max-width:991px){.wt-mgrid{grid-template-columns:repeat(2,1fr)}.wt-numsin{grid-template-columns:repeat(2,1fr)}}
@media (max-width:767px){.wt-herocred{font-size:11px}.wt-rfig figcaption,.wt-p figcaption,.wt-rc p,.wt-bk figcaption{font-size:11px}.wt-m{padding:18px 14px 20px}.wt-m h3{font-size:17px}.wt-m p{font-size:15px}.wt-m svg{width:32px;height:32px}.wt-lg a{padding:10px 14px;font-size:13px}}
@media (max-width:991px){.wt-row{gap:22px}.wt-rtx{padding-top:4px}}
@media (max-width:480px){.wt-mgrid{gap:10px}}
.wt-mo{display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(6px,.7vw,12px);margin-top:36px;min-height:200px}
.wt-mof{position:relative;aspect-ratio:4/3;overflow:hidden;border-radius:5px;background:#11161d}
.wt-moi{position:absolute;inset:0;opacity:0;transition:opacity 1.3s ease}.wt-moi.on{opacity:1}
.wt-moi img{width:100%;height:100%;object-fit:cover;display:block;transition:transform 6s ease}.wt-mof:hover img{transform:scale(1.07)}
.wt-moc{position:absolute;left:0;right:0;bottom:0;padding:34px 12px 9px;background:linear-gradient(transparent,rgba(0,0,0,.82));color:#fff;text-align:left}
.wt-moc b{display:block;font-family:Montserrat,Arial,sans-serif;font-weight:600;font-size:13px;line-height:1.25}.wt-moc span{display:block;font-size:9px;line-height:1.35;color:#d5dae0;margin-top:2px}
.wt-mos .wt-outros{justify-content:flex-start;margin-top:20px}
@media (max-width:767px){.wt-mo{grid-template-columns:repeat(2,1fr);margin-top:24px}.wt-moc{padding:26px 8px 6px}.wt-moc b{font-size:12px}}
/* 22/12 09h22, Alberto: créditos menores (reportagens 12 -> 9, exploradores 11 -> 9) */
.wt .wt-rc p,.wt .wt-p figcaption{font-size:9px;line-height:1.4}
"""
css=css.replace('figcaption','.wt-fc')
B0='https://was-mapa-dados.albertoandrich.workers.dev/v1/'
LG1=B0+'teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp'; LG2=B0+'teaser/img/5cb5ef6c6cf2f5ca394d36e0_logo_WAS_2-B-480.webp'
foot=open(BK+'footer.html').read(); hd=open(BK+'head.html').read()
def s2(x,y):
    global foot
    assert foot.count(x)==1,(foot.count(x),x); foot=foot.replace(x,y)
foot=re.sub(r'https://cdn[^"]*WEBCLIP[^"]*',LG1,foot); foot=re.sub(r'https://cdn[^"]*2-B\.png',LG2,foot)
sec=lambda k,h,i:f'<section class="wt-sec wt-grp"><p class="wt-k2 wt-rv" data-t="{k}"></p><h2 class="wt-h2 wt-rv" data-t="{h}"></h2><p class="wt-lead2 wt-rv" data-t="{i}"></p></section>\n'
s2('<div id="wt-rows"></div>','<div id="wt-rows0"></div>')
s2('<section class="wt-sec"><p class="wt-k2 wt-rv" data-t="ke">',sec('ksv','hsv','isv')+'<div id="wt-rows1"></div>\n'+sec('kac','hac','iac')+'<div id="wt-rows2"></div>\n<section class="wt-sec"><p class="wt-k2 wt-rv" data-t="ke">')
s2('<p class="wt-more wt-rv" data-t="mx"></p>','<div class="wt-outros wt-rv"><p class="wt-more" data-t="mx"></p><button type="button" class="wt-sb" id="wt-outros" data-t="outros"></button></div>')
s2('      <label class="wt-cons"><input type="checkbox" name="Autorizacao"','      <input class="wt-in" type="tel" name="Telefone" maxlength="30" autocomplete="tel" inputmode="tel" data-ph="fte">\n      <label class="wt-cons"><input type="checkbox" name="Autorizacao"')
s2('<div class="wt-cap"></div>','<label class="wt-cons wt-wa" hidden><input type="checkbox" name="WhatsApp"><span data-t="fwa"></span></label>\n      <div class="wt-cap"></div>')
for k in('fnm','fem','fte'): foot=foot.replace(f'data-ph="{k}"',f'data-ph="{k}" aria-label="{ {"fnm":"Nome","fem":"E-mail","fte":"WhatsApp"}[k] }"')
# texto em português já no HTML (busca e quem está sem JavaScript)
tt=dict(T); 
for k in('h1','h2','hx','he','h3'):
    m=re.search(r"\n"+k+r":\['([^']*)'",t) or re.search(r"[,\n]"+k+r":\['([^']*)'",t); tt[k]=[m.group(1)]
for k in('h1','lead','h2','hx','hsv','hac','he','h3'): foot=re.sub(r'(<(h1|h2|p)[^>]*data-t="'+k+r'"[^>]*>)(</\2>)',lambda m:m.group(1)+tt[k][0]+m.group(3),foot,count=1)
foot=re.sub(r'\s*<script src="[^"]*wasteaser[^"]*"></script>','',foot)
hd=re.sub(r'<link rel="preload"[^>]*>',f'<link rel="preload" as="image" href="{B0}home/mapa-capa-v2-1600.webp" media="(max-width:850px)">\n<link rel="preload" as="image" href="{B0}home/mapa-capa-v2-2400.webp" media="(min-width:851px)">',hd)
hd=re.sub(r'https://[^"]*wasteaser-2\.0\.9\.css',f'{B0}teaser/teaser-{V}.css',hd)
hd+="\n<style>@media (max-width:991px){.wt .wt-rtx{margin-top:14px}}</style>\n<script>/* teaser sempre escuro, qualquer que seja o tema do aparelho */(function(){var H=document.documentElement;function e(){if(H.getAttribute('data-tema')!=='escuro')H.setAttribute('data-tema','escuro')}e();new MutationObserver(e).observe(H,{attributes:true,attributeFilter:['data-tema']})})()</script>"
hd+=f'\n<script defer src="{B0}teaser/teaser-{V}.js"></script>'
assert 'website-files' not in foot+hd
open(f'v1/teaser/teaser-{V}.js','w').write(js); open(f'v1/teaser/teaser-{V}.css','w').write(css)
open(f'ferramentas/teaser/head-{V}.html','w').write(hd); open(f'ferramentas/teaser/footer-{V}.html','w').write(foot)
print(len(js)//1024,'KB js',len(css)//1024,'KB css'); print(hd)
