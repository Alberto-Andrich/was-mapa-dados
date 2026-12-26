"""Trocas do lote 15 (26/12/2026). Cada mudança: (motivo, {língua: [(campo, antes, depois), ...]}).
Campo com '|' vale para os dois. TUDO em "antes" troca o campo inteiro. NENHUM e-mail neste arquivo: onde o texto tem um, vai "(e-mail)"."""
R, H, D, DH = 'texto-rte', 'texto-html', 'descricao', 'descricao-html'; RH, DD = R + '|' + H, D + '|' + DH; TUDO = None
NPS = 'https://www.nps.gov/cany/planyourvisit/riverscale.htm'
NMA = 'https://sdir.no/en/shipping/vessels/vessel-types/passenger-vessels/rules-for-passenger-ships-on-svalbard'
GOV = 'https://www.regjeringen.no/en/whats-new/amendments-to-the-svalbard-environmental-protection-act-provides-better-protection-for-polar-bears-and-seabirds/id3040472/'
VS = '[Visit Svalbard](https://en.visitsvalbard.com/visitor-information/destinations/longyearbyen)'
SSB = '[Statistics Norway, 2012](https://www.ssb.no/a/histstat/svalbard/this-is-svalbard2012.pdf)'
a = lambda u, t: f'<a id="" href="{u}">{t}</a>'
AVISO = {
 'pt': f'<p id=""><strong id="">Aviso da WAS:</strong> este salto foi feito por profissionais. Não repita. No nível mais alto da canoagem em corredeiras, um erro pode ter consequências muito graves e o resgate pode ser impossível. Chegar perto da frente de uma geleira também é perigoso: em Svalbard, os barcos com até 12 passageiros têm de ficar a uma distância de pelo menos cinco vezes a altura do gelo, e nunca a menos de 200 metros. Dos ursos polares, a lei exige 300 metros, ou 500 metros de 1º de março a 30 de junho. Antes de ir, confirme as regras com o Governador de Svalbard. Fontes: {a(NPS, "Serviço de Parques Nacionais dos EUA, 18 de abril de 2025")}; {a(NMA, "Autoridade Marítima da Noruega, consultada em 26 de dezembro de 2026")}; {a(GOV, "Governo da Noruega, 30 de maio de 2024")}.</p>',
 'en': f'<p id=""><strong id="">WAS safety notice:</strong> this jump was made by professionals. Do not repeat it. At the highest level of whitewater difficulty, a mistake can have very severe consequences and rescue may be impossible. Going near a glacier front is also dangerous: in Svalbard, boats carrying up to 12 passengers must keep a distance of at least five times the height of the ice, and never less than 200 metres. For polar bears, the law requires 300 metres, or 500 metres from 1 March to 30 June. Before you go, check the rules with the Governor of Svalbard. Sources: {a(NPS, "US National Park Service, 18 April 2025")}; {a(NMA, "Norwegian Maritime Authority, consulted on 26 December 2026")}; {a(GOV, "Government of Norway, 30 May 2024")}.</p>',
 'es': f'<p id=""><strong id="">Aviso de la WAS:</strong> este salto lo hicieron profesionales. No lo repitas. En el nivel más alto de dificultad en aguas bravas, un error puede tener consecuencias muy graves y el rescate puede ser imposible. Acercarse al frente de un glaciar también es peligroso: en Svalbard, los barcos con hasta 12 pasajeros deben mantenerse a una distancia de al menos cinco veces la altura del hielo, y nunca a menos de 200 metros. De los osos polares, la ley exige 300 metros, o 500 metros del 1 de marzo al 30 de junio. Antes de ir, confirma las reglas con el Gobernador de Svalbard. Fuentes: {a(NPS, "Servicio de Parques Nacionales de EE. UU., 18 de abril de 2025")}; {a(NMA, "Autoridad Marítima de Noruega, consultada el 26 de diciembre de 2026")}; {a(GOV, "Gobierno de Noruega, 30 de mayo de 2024")}.</p>',
 'fr': f'<p id=""><strong id="">Avertissement de la WAS :</strong> ce saut a été réalisé par des professionnels. Ne les imitez pas. Au plus haut niveau de difficulté en eaux vives, une erreur peut avoir des conséquences très graves et le sauvetage peut être impossible. S’approcher du front d’un glacier est également dangereux : au Svalbard, les bateaux transportant jusqu’à 12 passagers doivent rester à une distance d’au moins cinq fois la hauteur de la glace, et jamais à moins de 200 mètres. Pour les ours polaires, la loi impose 300 mètres, ou 500 mètres du 1er mars au 30 juin. Avant de partir, vérifiez les règles auprès du gouverneur du Svalbard. Sources : {a(NPS, "Service des parcs nationaux des États-Unis, 18 avril 2025")} ; {a(NMA, "Autorité maritime norvégienne, consultée le 26 décembre 2026")} ; {a(GOV, "Gouvernement norvégien, 30 mai 2024")}.</p>'}
S1, S2, MPT, OML = 'o-salto-parte-1', 'o-salto-parte-2', 'mundo-por-terra', 'o-mundo-ao-lado'
T = {}
S = '<em id="">Svalbard</em>'; L = '<em id="">Longyearbyen</em>'
T[S1] = [
('O paralelo 80 não fica a 900 km do polo: são 10 graus, cerca de 1.100 km (conta: Longyearbyen, a 78°13\', fica a 1.316 km, segundo ' + VS + ')', {
 'pt': [(R, 'localizado apenas 900 quilômetros abaixo do Polo Norte da Terra', 'a cerca de 1.100 quilômetros do Polo Norte')],
 'en': [(R, 'only 900 kilometres south of the Earth’s North Pole', 'about 1,100 kilometres from the North Pole')],
 'es': [(R, 'a solo 900 kilómetros del Polo Norte de la Tierra', 'a unos 1100 kilómetros del Polo Norte')],
 'fr': [(R, 'à 900 kilomètres seulement du pôle Nord terrestre', 'à environ 1 100 kilomètres du pôle Nord')]}),
('Idem: Longyearbyen fica a 1.316 km do polo (' + VS + '), e há bases militares e científicas mais ao norte; o certo é "comunidades civis" ([lista das povoações mais ao norte](https://www.wikipedia.org/wiki/Northernmost_settlements))', {
 'pt': [(R, 'é considerado o ponto da Terra permanentemente habitado mais próximo do Polo Norte e fica a menos de 900 quilômetros de distância do centro do marco geográfico', 'tem as comunidades civis permanentes mais próximas do Polo Norte; a principal delas, Longyearbyen, fica a cerca de 1.300 quilômetros do polo')],
 'en': [(R, 'is considered the permanently inhabited place on Earth closest to the North Pole, less than 900 kilometres from the geographic marker', 'has the permanent civilian communities closest to the North Pole; the main one, Longyearbyen, is about 1,300 kilometres from the pole'), (R, 'It is bordered by the Arctic Ocean', 'The archipelago is bordered by the Arctic Ocean')],
 'es': [(R, 'está considerado el lugar permanentemente habitado de la Tierra más cercano al Polo Norte y se encuentra a menos de 900 kilómetros del punto geográfico', 'tiene las comunidades civiles permanentes más cercanas al Polo Norte; la principal, Longyearbyen, está a unos 1300 kilómetros del polo')],
 'fr': [(R, 'est considéré comme le lieu habité en permanence le plus proche du pôle Nord, à moins de 900 kilomètres du point géographique', 'compte les communautés civiles permanentes les plus proches du pôle Nord ; la principale, Longyearbyen, se trouve à environ 1 300 kilomètres du pôle')]}),
('Moradores antigos: não há prova de povos árticos no arquipélago nem de "território sagrado". Primeira descoberta confirmada: Barentsz, 1596 ([BarentsWatch](https://barentswatch.no/en/articles/svalbard-history-and-significance), [World History Encyclopedia](https://www.worldhistory.org/article/1922/a-history-of-svalbard), ' + SSB + ')', {
 'pt': [(R, 'O arquipélago foi habitado durante muito tempo por povos das regiões árticas europeias e asiáticas, aparecendo em referências históricas medievais dos povos da Lapônia e dos <em id="">vikings</em>, que o consideravam um território sagrado. Até o final do século XVI, mesmo sendo conhecidas, as ilhas foram ignoradas durante muito tempo por potenciais colonizadores, provavelmente por constituir um território inóspito e remoto.',
  'Não há prova de que povos antigos tenham vivido no arquipélago. Anais islandeses registram a descoberta de <em id="">Svalbarði</em> em 1194, mas não se sabe se era este lugar. A primeira descoberta confirmada é a do navegador holandês Willem Barentsz, em 1596. Depois vieram caçadores de baleias, focas e morsas, mas por muito tempo ninguém se fixou ali, provavelmente por ser um território inóspito e remoto.')],
 'en': [(R, 'For a long time the archipelago was inhabited by peoples of the European and Asian Arctic regions, and it appears in medieval historical references of the peoples of Lapland and of the <em id="">Vikings</em>, who considered it sacred ground. Until the end of the 16th century, although they were known, the islands were long ignored by potential colonisers, probably because they were such a remote and inhospitable territory.',
  'There is no proof that ancient peoples lived in the archipelago. Icelandic annals record the discovery of <em id="">Svalbarði</em> in 1194, but it is not known whether it was this place. The first confirmed discovery is that of the Dutch navigator Willem Barentsz, in 1596. Whale, seal and walrus hunters came afterwards, but for a long time no one settled there, probably because it was such a remote and inhospitable territory.')],
 'es': [(R, 'El archipiélago estuvo habitado durante mucho tiempo por pueblos de las regiones árticas europeas y asiáticas, y aparece en referencias históricas medievales de los pueblos de Laponia y de los <em id="">vikingos</em>, que lo consideraban un territorio sagrado. Hasta finales del siglo XVI, aunque eran conocidas, las islas fueron ignoradas durante mucho tiempo por posibles colonizadores, probablemente por tratarse de un territorio inhóspito y remoto.',
  'No hay pruebas de que pueblos antiguos vivieran en el archipiélago. Unos anales islandeses registran el descubrimiento de <em id="">Svalbarði</em> en 1194, pero no se sabe si era este lugar. El primer descubrimiento confirmado es el del navegante holandés Willem Barentsz, en 1596. Después llegaron cazadores de ballenas, focas y morsas, pero durante mucho tiempo nadie se estableció allí, probablemente por tratarse de un territorio inhóspito y remoto.')],
 'fr': [(R, 'L’archipel a longtemps été habité par des peuples des régions arctiques européennes et asiatiques, et il apparaît dans des références historiques médiévales des peuples de Laponie et des <em id="">Vikings</em>, qui le considéraient comme un territoire sacré. Jusqu’à la fin du XVIᵉ siècle, bien que connues, les îles ont longtemps été ignorées par d’éventuels colonisateurs, sans doute parce qu’elles formaient un territoire inhospitalier et isolé.',
  'Rien ne prouve que des peuples anciens aient vécu dans l’archipel. Des annales islandaises mentionnent la découverte de <em id="">Svalbarði</em> en 1194, mais on ne sait pas s’il s’agissait de ce lieu. La première découverte confirmée est celle du navigateur néerlandais Willem Barentsz, en 1596. Des chasseurs de baleines, de phoques et de morses sont venus ensuite, mais pendant longtemps personne ne s’y est installé, sans doute parce que c’était un territoire inhospitalier et isolé.')]}),
('1943: os alemães destruíram as povoações (Barentsburg, Grumant e Longyearbyen), não o arquipélago ([Museu de Svalbard](https://svalbardmuseum.no/en/world-war-ii))', {
 'pt': [(R, S + ' foi quase totalmente destruída em setembro de 1943, durante a Segunda Guerra Mundial, bombardeada pelos alemães. Mesmo reconstruída, alguns', S + ' teve suas principais povoações quase totalmente destruídas em setembro de 1943, durante a Segunda Guerra Mundial, bombardeadas pelos alemães. Mesmo com a reconstrução, alguns')],
 'en': [(R, S + ' was almost completely destroyed in September 1943, during the Second World War, when it was bombarded by the Germans. Although it was rebuilt, some', S + ' had its main settlements almost completely destroyed in September 1943, during the Second World War, when they were bombarded by the Germans. Although they were rebuilt, some')],
 'es': [(R, S + ' fue casi totalmente destruido en septiembre de 1943, durante la Segunda Guerra Mundial, bombardeado por los alemanes. Aunque fue reconstruido, algunos', S + ' vio sus principales poblaciones casi totalmente destruidas en septiembre de 1943, durante la Segunda Guerra Mundial, bombardeadas por los alemanes. Pese a la reconstrucción, algunos')],
 'fr': [(R, 'le ' + S + ' a été presque entièrement détruit en septembre 1943, pendant la Seconde Guerre mondiale, sous les bombardements allemands', 'le ' + S + ' a vu ses principales localités presque entièrement détruites en septembre 1943, pendant la Seconde Guerre mondiale, sous les bombardements allemands')]}),
('Longyearbyen não é a localidade mais ao norte: Ny-Ålesund fica mais acima. É a mais ao norte com mais de mil moradores (' + VS + ')', {
 'pt': [(R, 'é a localidade mais setentrional do planeta, situada', 'é a localidade mais setentrional do planeta com mais de mil moradores, situada')],
 'en': [(R, 'it is the northernmost town on the planet, set', 'it is the northernmost settlement on the planet with more than 1,000 residents, set')],
 'es': [(R, 'es la localidad más septentrional del planeta, situada', 'es la localidad más septentrional del planeta con más de mil habitantes, situada')],
 'fr': [(R, 'c’est la localité la plus septentrionale de la planète, située', 'c’est la localité la plus septentrionale de la planète comptant plus de 1 000 habitants, située')]}),
('A mínima já medida no aeroporto é −46,3 °C, em março de 1986, e não −50 °C todo inverno; a média de março é −15,7 °C ([Instituto Polar Norueguês](https://nettarkiv.npolar.no/www.arcticsystem.no/en/outsideworld/climate))', {
 'pt': [(R, 'no inverno elas atingem 50 graus negativos', 'no inverno elas já chegaram a 46 graus negativos')],
 'en': [(R, 'in winter they reach minus 50 degrees', 'in winter they have dropped as low as minus 46 degrees')],
 'es': [(R, 'en invierno llegan a 50 grados bajo cero', 'en invierno han llegado a 46 grados bajo cero')],
 'fr': [(R, 'en hiver, elles atteignent moins 50 degrés', 'en hiver, elles sont déjà descendues à moins 46 degrés')]}),
('A população não cai para 200 no inverno: eram 2.504 no arquipélago em 1/1/2012 ([SSB](https://www.ssb.no/en/befolkning/statistikker/befsvalbard/arkiv/2012-04-19)) e 2.642 em 1/7/2012 ([SSB](https://ssb.no/en/befolkning/statistikker/befsvalbard/arkiv/2012-09-20)). O trecho sai', {
 'pt': [(R, 'vive uma estação à noite, quando a população de 2.7 mil habitantes cai para cerca de 200 pessoas.', 'vive uma estação à noite.')],
 'en': [(R, 'living a whole season in darkness, when the population of 2,700 drops to about 200 people.', 'living a whole season in darkness.')],
 'es': [(R, 'vive una estación entera de noche, cuando la población de 2700 habitantes cae a unas 200 personas.', 'vive una estación entera de noche.')],
 'fr': [(R, 'il vit toute une saison dans la nuit, quand la population de 2 700 habitants tombe à environ 200 personnes.', 'il vit toute une saison dans la nuit.')]}),
('A maioria não era de cientistas e estudantes: a mineração era 26% do trabalho (' + SSB + ')', {
 'pt': [(R, 'na sua maioria formada por uma comunidade de cientistas e estudantes', 'entre elas mineiros, cientistas e estudantes')],
 'en': [(R, 'mostly a community of scientists and students', 'among them miners, scientists and students')],
 'es': [(R, 'en su mayoría una comunidad de científicos y estudiantes', 'entre ellas mineros, científicos y estudiantes')],
 'fr': [(R, 'en majorité une communauté de scientifiques et d’étudiants', 'parmi lesquels des mineurs, des scientifiques et des étudiants')]}),
('A universidade ensina biologia, geologia, geofísica e tecnologia do Ártico; agricultura e turismo não ([UNIS](https://www.unis.no/about/strategy-and-plans/strategy-2030/), [governo da Noruega](https://www.regjeringen.no/en/dep/kd/organisation/kunnskapsdepartementets-etater-og-virksomheter/Subordinate-agencies/the-university-centre-in-svalbard/id440390))', {
 'pt': [(R, 'como geologia, agricultura e turismo, além', 'como biologia, geologia e tecnologia, além')],
 'en': [(R, 'such as geology, agriculture and tourism, as', 'such as biology, geology and technology, as')],
 'es': [(R, 'como geología, agricultura y turismo, además', 'como biología, geología y tecnología, además')],
 'fr': [(R, 'comme la géologie, l’agriculture et le tourisme, ainsi', 'comme la biologie, la géologie et la technologie, ainsi')]}),
('Nome da empresa: Arctic, não Artic (' + SSB + ')', {l: [(R, '>Artic Coal Company<', '>Arctic Coal Company<')] for l in ('pt', 'en', 'es', 'fr')}),
('Nome do programa: Kaiak, como no Canal OFF e nas outras páginas da WAS', {l: [(R, '<em id="">Kayak,</em>', '<em id="">Kaiak,</em>')] for l in ('pt', 'en', 'es', 'fr')}),
('Promessa não cumprida: dos 10 capítulos semanais, saíram duas partes', {
 'pt': [(R, 'Este relato, dividido em 10 capítulos, mostrará semanalmente todos os detalhes da missão:', 'Este relato conta os detalhes da missão:')],
 'en': [(R, 'This account, divided into 10 chapters, will show every detail of the mission week by week:', 'This account tells the details of the mission:')],
 'es': [(R, 'Este relato, dividido en 10 capítulos, mostrará cada semana todos los detalles de la misión:', 'Este relato cuenta los detalles de la misión:')],
 'fr': [(R, 'Ce récit, divisé en 10 chapitres, montrera chaque semaine tous les détails de la mission :', 'Ce récit raconte les détails de la mission :')]}),
('"Continua..." passa a levar à parte 2; logo abaixo entra o aviso de risco (fontes oficiais no próprio texto)', {
 'pt': [(R, '<p id="">Continua...</p>', '<p id="">' + a('/expedicoes/o-salto-parte-2', 'Continua na parte 2') + '</p>' + AVISO['pt'])],
 'en': [(R, '<p id="">To be continued...</p>', '<p id="">' + a('/en/expedicoes/o-salto-parte-2', 'Continued in part 2') + '</p>' + AVISO['en'])],
 'es': [(R, '<p id="">Continuará...</p>', '<p id="">' + a('/es/expedicoes/o-salto-parte-2', 'Continúa en la parte 2') + '</p>' + AVISO['es'])],
 'fr': [(R, '<p id="">À suivre...</p>', '<p id="">' + a('/fr/expedicoes/o-salto-parte-2', 'Suite dans la partie 2') + '</p>' + AVISO['fr'])]}),
('Francês: "au Svalbard"', {'fr': [(R, 'commence à ' + S, 'commence au ' + S)]}),
('Só português: acento, concordância, vírgula, espaço e palavra truncada', {'pt': [
 (R, 'Quatro aventureiros que tem em comum', 'Quatro aventureiros que têm em comum'),
 (R, 'nas geleiras do ártico, quando parte da superfície dela sofre', 'nas geleiras do Ártico, quando parte da superfície delas sofre'),
 (R, 'ancorado na baia para', 'ancorado na baía para'),
 (R, 'Olav, nosso ajudante geral fazendo o reconhecimento loca em "Bone Beach".', 'Olav, nosso ajudante geral, fazendo o reconhecimento do local em “Bone Beach”.'),
 (R, 'considerado a “Disneylândia" do', 'considerado a “Disneylândia” do'),
 (R, 'até as geleiras, custaria 45', 'até as geleiras custaria 45'),
 (R, 'ir por água a baixo era', 'ir por água abaixo era'),
 (R, 'Casas a distancia em Longyearbyen (summer time view).', 'Casas a distância em Longyearbyen (vista de verão).'),
 (R, 'França,Canadá', 'França, Canadá'), (R, 'Depois,União', 'Depois, União'),
 (R, 'para registar tudo', 'para registrar tudo')]}),
]
DUP = {'pt': ('Na continuação desta expedição', 'cachoeira glacial.'), 'en': ('Continuing this unique', 'glacial waterfall.'), 'es': ('Siguiendo con esta', 'cascada glaciar.'), 'fr': ('Dans la suite de cette', 'cascade glaciaire.')}
T[S2] = [
('O mesmo erro de distância: o paralelo 80 fica a cerca de 1.100 km do polo', {
 'pt': [(RH, 'a menos de 900 quilômetros do Polo Norte de nosso Planeta', 'a cerca de 1.100 quilômetros do Polo Norte')],
 'en': [(RH, 'less than 900 kilometres from our planet’s North Pole', 'about 1,100 kilometres from the North Pole')],
 'es': [(RH, 'a menos de 900 kilómetros del Polo Norte de nuestro planeta', 'a unos 1100 kilómetros del Polo Norte')],
 'fr': [(RH, 'à moins de 900 kilomètres du pôle Nord de notre planète', 'à environ 1 100 kilomètres du pôle Nord')]}),
('National Geographic, 2016: foi uma seleção de fotos de aventura do ano, não um prêmio ([lista em inglês, 6/12/2016](https://www.nationalgeographic.com/photography/article/best-adventure-photos-of-2016); a edição polonesa dá o crédito ao Socci; as duas abertas no lote 11, não reabertas)', {
 'pt': [(RH, 'do nosso trabalho, premiando nossas fotos como algumas das melhores do ano', 'do nosso trabalho ao incluí-lo entre as melhores fotos de aventura do ano'), ('tags', 'Fotos premiadas', 'Fotografia de aventura')],
 'en': [(RH, 'of our work, honouring our photos as some of the best of the year', 'of our work by including it among the best adventure photos of the year'), ('tags', 'Award-winning photos', 'Adventure photography')],
 'es': [(RH, 'de nuestro trabajo y premió nuestras fotos como algunas de las mejores del año', 'de nuestro trabajo al incluirlo entre las mejores fotos de aventura del año'), ('tags', 'Fotos premiadas', 'Fotografía de aventura')],
 'fr': [(RH, 'de notre travail en distinguant nos photos parmi les meilleures de l’année', 'de notre travail en le retenant parmi les meilleures photos d’aventure de l’année'), ('tags', 'Photos primées', 'Photographie d’aventure')]}),
('Entra o aviso de risco, antes do convite para ler a parte 1; e o convite passa a abrir a parte 1 na língua do leitor', {
 'pt': [(R, '<p id=""><strong id="">Se você perdeu', AVISO['pt'] + '<p id=""><strong id="">Se você perdeu')],
 'en': [(R, '<p id=""><strong id="">If you missed', AVISO['en'] + '<p id=""><strong id="">If you missed'), (R, 'https://www.worldadventuresociety.org/expedicoes/o-salto-parte-1', '/en/expedicoes/o-salto-parte-1')],
 'es': [(R, '<p id=""><strong id="">Si te perdiste', AVISO['es'] + '<p id=""><strong id="">Si te perdiste'), (R, 'https://www.worldadventuresociety.org/expedicoes/o-salto-parte-1', '/es/expedicoes/o-salto-parte-1')],
 'fr': [(R, '<p id=""><strong id="">Si vous avez manqué', AVISO['fr'] + '<p id=""><strong id="">Si vous avez manqué'), (R, 'https://www.worldadventuresociety.org/expedicoes/o-salto-parte-1', '/fr/expedicoes/o-salto-parte-1')]}),
('Só português: baleira, descança, concordância e repetição', {'pt': [
 (R, 'restos de uma baleira', 'restos de uma baleia'),
 (R, 'Aleyga descança à', 'Aleyga descansa à'),
 (R, 'Navegando com Cautela.', 'Navegando com cautela.'),
 (H, 'uma das regiões extremas do planeta', 'uma das regiões mais extremas do planeta'), (R, 'uma das regiões extremas do planeta', 'uma das regiões mais extremas do planeta'),
 (RH, 'estava unida em busca de unir o esporte radical à fotografia extrema', 'estava unida na busca de juntar o esporte radical e a fotografia extrema')]}),
]
REP = 'https://www.worldadventuresociety.org%s/world/world-by-land'; PRE = {'pt': '', 'en': '/en', 'es': '/es', 'fr': '/fr'}
T[MPT] = [
('**Francês: a apresentação do livro estava inteira em português.** Entra a tradução francesa que já existia em `descricao-html`', {'fr': [(D, TUDO, '%DO-HTML%')]}),
('Francês: palavras-chave, texto da foto e "e" do nome dos autores também em português', {'fr': [
 ('tags', TUDO, 'Mundo por Terra, livre Mundo por Terra, tour du monde, tour du monde en voiture, voyage en voiture, Roy et Michelle, Roy Rudnick, Michelle Weiss'),
 ('autor-es', 'Rudnick e Michelle', 'Rudnick et Michelle'),
 ('foto-do-card-livre', TUDO, 'Le Land Rover Defender de Mundo por Terra sur une rivière gelée en Sibérie, avec des montagnes enneigées à l’arrière-plan')]}),
('**O botão da reportagem levava ao espelho de testes** (`was-mirror.webflow.io`), e o do cartão, ao endereço antigo', {
 l: [('reportagem-ligada', TUDO, REP % PRE[l]), ('link-do-card', TUDO, '/world/world-by-land')] for l in PRE}),
('Site do casal com conexão segura (aberto em 26/12)', {l: [('site-oficial', TUDO, 'https://www.mundoporterra.com.br/')] for l in PRE}),
('Há edição digital em inglês, World by Land ([Apple Books](https://books.apple.com/us/book/world-by-land/id1397565703))', {
 'en': [('analise', 'The book is in Portuguese.', 'The book is in Portuguese; there is also an English e-book, World by Land.')],
 'es': [('analise', 'El libro está en portugués.', 'El libro está en portugués; también hay una edición digital en inglés, World by Land.')],
 'fr': [('analise', 'Le livre est en portugais.', 'Le livre est en portugais ; il existe aussi une édition numérique en anglais, World by Land.')]}),
('Inglês: "reimpressão" é reprint', {'en': [(DD, '5th printing', '5th reprint')]}),
('Só português: vírgula entre sujeito e verbo, crase, espaço, ordinal e palavra errada', {'pt': [
 (DD, 'volta ao mundo de carro, é um relato', 'volta ao mundo de carro é um relato'),
 (DD, '160.733km, em 1.033', '160.733 km, em 1.033'),
 (DD, 'relacionados a viagem', 'relacionados à viagem'),
 (DD, 'enfim, todos assuntos de grande', 'enfim, assuntos de grande'),
 (DD, 'são traduzidas de uma forma', 'são contadas de uma forma'),
 (DD, 'impresso (5° reimpressão)', 'impresso (5ª reimpressão)')]}),
]
CULT = '[Jurinews, 27/2/2026](https://jurinews.com.br/index.php/brasil/tj-sp-confirma-falencia-e-livraria-cultura-encerra-atividades-divida-soma-r-285-milhoes), [GiroNews](https://gironews.com/redes-shopping/livraria-cultura-tem-falencia-decretada-e-encerra-definitivamente-operacoes/)'
PT = ['Para realizar seu sonho, Arthur Simões deixou para trás trabalho, família e amigos e optou pela liberdade e pelo desapego para viajar pedalando sua bicicleta durante três anos e dois meses, percorrendo 46 países em cinco continentes.',
 'Com sua reduzida bagagem, em sua bicicleta ele palmilhou estradas e trilhas por 40 mil quilômetros, muitas vezes atravessando um túnel do tempo: de cidades modernas ao mais deserto dos desertos, do frio extremo de −30 °C ao calor de 48 °C, de civilizações longínquas e exóticas às mais movimentadas das metrópoles.',
 'Armado de persistência e coragem, esse jovem viveu aventuras e desventuras enquanto pedalava descobrindo o mundo e superando o desgaste físico, emocional e mental. As mudanças e dificuldades da viagem se alternaram à medida que ele descobria o mundo e enfrentava o desconhecido, e o fizeram encarar e vencer seus medos, a solidão, a saudade e os imprevistos com sua saúde.',
 'Em <em>O Mundo ao Lado</em>, você irá viajar a todos esses lugares incríveis percorridos por Simões, em uma envolvente narrativa em que você torce para que tudo dê certo para o aventureiro.',
 'Em seus relatos, o autor conta como conheceu as mais diferentes pessoas ao redor do mundo, mas também sua importante descoberta de uma pessoa desconhecida para ele, nessa mágica viagem ao fundo de si mesmo: um novo Arthur Simões.',
 'O livro <em>O Mundo ao Lado</em> está disponível em algumas livrarias, entre elas a Amazon, tanto na versão física quanto na versão digital.',
 'Também é possível comprar o livro diretamente com Arthur pelo e-mail: (e-mail)']
T[OML] = [
('**Francês: a apresentação do livro estava inteira em português.** Entra a tradução francesa que já existia em `descricao-html`, em parágrafos', {'fr': [(D, TUDO, '%DO-HTML%')]}),
('**"Três anos e dois" sem a palavra "meses"**, e muitos erros de português no mesmo texto: o texto inteiro, corrigido', {'pt': [(DD, TUDO, PT)]}),
('**A Livraria Cultura fechou** e o site saiu do ar, com a falência confirmada em fevereiro de 2026 (' + CULT + '): sai do texto e sai o botão de compra', {
 'pt': [('onde-comprar-link-1', TUDO, None)],
 'en': [(DD, 'including Amazon and Livraria Cultura, in', 'including Amazon, in'), ('onde-comprar-link-1', TUDO, None)],
 'es': [(DD, 'entre ellas Amazon y Livraria Cultura, en', 'entre ellas Amazon, en'), ('onde-comprar-link-1', TUDO, None)],
 'fr': [(DH, 'dont Amazon et Livraria Cultura, en', 'dont Amazon, en'), ('onde-comprar-link-1', TUDO, None)]}),
('Francês: palavras-chave e texto da foto em português', {'fr': [
 ('tags', TUDO, 'Livre, parution, O Mundo ao Lado, aventure, voyage, récit, tour du monde, vélo, pays, en solitaire'),
 ('foto-do-card-livre', TUDO, 'Arthur Simões allongé sur une voie ferrée de l’altiplano bolivien, avec des volcans enneigés à l’arrière-plan')]}),
('Capa sem texto alternativo', {
 'pt': [('img-thumb-1x1-600x600', TUDO, 'Capa do livro O Mundo ao Lado')], 'en': [('img-thumb-1x1-600x600', TUDO, 'Cover of the book O Mundo ao Lado')],
 'es': [('img-thumb-1x1-600x600', TUDO, 'Portada del libro O Mundo ao Lado')], 'fr': [('img-thumb-1x1-600x600', TUDO, 'Couverture du livre O Mundo ao Lado')]}),
]
