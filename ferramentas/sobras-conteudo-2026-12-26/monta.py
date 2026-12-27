"""Monta as filas conteudo-solto-*.json. Uso: python3 -B monta.py"""
from comum import *
N = '\u00a0'; HOJE = '2026-12-26T12:00:00.000Z'
# 1. AMAN: só a hashtag
A = 'x-adventure-crossroads-academia-militar-agulhas-negras-aman-recebe-a-was-com-entusiasmo'
f = Fila('1-aman-hashtag', 'Hashtag #WaldemarNiclevicz na página da AMAN.')
for l in LS:
    t = ATUAL[A, l][2]['tags']; assert t.count('#WaldemarNiclewicz') == 1; f.poe(A, l, {'tags': t.replace('#WaldemarNiclewicz', '#WaldemarNiclevicz')})
f.salva()

# 2. Marcos Palhares: campos antigos, iguais ao perfil de hoje. Continua no Conselho (Alberto, 26/12, 19h44)
M = 'marcos-palhares'
TX = {
'pt': ['Marcos Palhares é empresário, escritor, palestrante e futuro astronauta da <em>Virgin Galactic</em>, empresa que o credenciou como agente espacial. É membro do conselho da World Adventure Society, da Fundação Astronauta Marcos Pontes e do Instituto Alberto Santos Dumont. Foi diretor da Agência Marcos Pontes e, em 2023, era consultor comercial da Virgin Galactic no Brasil.',
 'Em 2009, visitou o Centro de Treinamento de Cosmonautas, da agência espacial russa <em>Roscosmos</em>, e voou num caça supersônico até a estratosfera. Em 2012, esteve no <em>Jet Propulsion Laboratory</em>, da NASA, e comandou uma missão simulada de Marte na <em>Mars Desert Research Station</em>, em Utah. Em 2013, voou em gravidade zero e desceu num submergível a 2.170 pés, cerca de 660 metros. Entre 2015 e 2017, foi guia na subida ao planalto de Chajnantor, no Chile, a mais de 5 mil metros, onde fica o observatório ALMA. Em 2016, foi condutor da tocha olímpica. Em 2018, esteve no <em>Johnson Space Center</em> e no Centro de Lançamento da Barreira do Inferno. Também fez o <em>Astronaut Training Experience</em>, no <em>Kennedy Space Center</em>.',
 'Tem pós-graduação em Gestão de Marketing pela FGV. É autor de um livro com prefácio de Marcos Pontes e da palestra “O céu não é o limite”.'],
'en': ['Marcos Palhares is a businessman, author, speaker and future <em>Virgin Galactic</em> astronaut, accredited by the company as a space agent. He sits on the boards of the World Adventure Society, the Astronaut Marcos Pontes Foundation and the Alberto Santos Dumont Institute. He was a director of the Marcos Pontes Agency and, in 2023, Virgin Galactic’s commercial consultant in Brazil.',
 'In 2009, he visited the Cosmonaut Training Centre of the Russian space agency <em>Roscosmos</em> and flew to the stratosphere in a supersonic fighter jet. In 2012, he visited NASA’s <em>Jet Propulsion Laboratory</em> and commanded a simulated Mars mission at the <em>Mars Desert Research Station</em>, in Utah. In 2013, he took a zero-gravity flight and went down in a submersible to 2,170 feet, about 660 metres. Between 2015 and 2017, he was a guide on the climb to the Chajnantor plateau, in Chile, above 5,000 metres, home of the ALMA observatory. In 2016, he was an Olympic torchbearer. In 2018, he visited the <em>Johnson Space Center</em> and the Barreira do Inferno Launch Centre, in Brazil. He also did the <em>Astronaut Training Experience</em> at the <em>Kennedy Space Center</em>.',
 'He holds a postgraduate degree in Marketing Management from FGV. He is the author of a book with a foreword by Marcos Pontes and of the talk “The sky is not the limit”.'],
'es': ['Marcos Palhares es empresario, escritor, conferenciante y futuro astronauta de <em>Virgin Galactic</em>, empresa que lo acreditó como agente espacial. Es miembro del consejo de la World Adventure Society, de la Fundación Astronauta Marcos Pontes y del Instituto Alberto Santos Dumont. Fue director de la Agencia Marcos Pontes y, en 2023, consultor comercial de Virgin Galactic en Brasil.',
 'En 2009 visitó el Centro de Entrenamiento de Cosmonautas, de la agencia espacial rusa <em>Roscosmos</em>, y voló en un caza supersónico hasta la estratosfera. En 2012 estuvo en el <em>Jet Propulsion Laboratory</em>, de la NASA, y comandó una misión simulada a Marte en la <em>Mars Desert Research Station</em>, en Utah. En 2013 voló en gravedad cero y bajó en un sumergible a 2.170 pies, unos 660 metros. Entre 2015 y 2017 fue guía en la subida a la meseta de Chajnantor, en Chile, a más de 5.000 metros, donde está el observatorio ALMA. En 2016 fue portador de la antorcha olímpica. En 2018 estuvo en el <em>Johnson Space Center</em> y en el Centro de Lanzamiento de Barreira do Inferno, en Brasil. También hizo la <em>Astronaut Training Experience</em>, en el <em>Kennedy Space Center</em>.',
 'Tiene un posgrado en Gestión de Marketing por la FGV. Es autor de un libro con prólogo de Marcos Pontes y de la conferencia “El cielo no es el límite”.'],
'fr': [f'Marcos Palhares est chef d’entreprise, écrivain, conférencier et futur astronaute de <em>Virgin Galactic</em>, qui l’a accrédité comme agent spatial. Il siège au conseil de la World Adventure Society, de la Fondation Astronaute Marcos Pontes et de l’Institut Alberto Santos Dumont. Il a été directeur de l’agence Marcos Pontes et, en 2023, consultant commercial de Virgin Galactic au Brésil.',
 f'En 2009, il a visité le Centre d’entraînement des cosmonautes de l’agence spatiale russe <em>Roscosmos</em> et volé jusqu’à la stratosphère dans un avion de chasse supersonique. En 2012, il s’est rendu au <em>Jet Propulsion Laboratory</em> de la NASA et a commandé une mission martienne simulée à la <em>Mars Desert Research Station</em>, dans l’Utah. En 2013, il a fait un vol en apesanteur et est descendu en submersible à 2{N}170 pieds, soit environ 660 mètres. Entre 2015 et 2017, il a été guide lors de la montée au plateau de Chajnantor, au Chili, à plus de 5{N}000 mètres, où se trouve l’observatoire ALMA. En 2016, il a porté la flamme olympique. En 2018, il s’est rendu au <em>Johnson Space Center</em> et au centre de lancement de Barreira do Inferno, au Brésil. Il a aussi suivi l’<em>Astronaut Training Experience</em>, au <em>Kennedy Space Center</em>.',
 f'Il est diplômé de troisième cycle en gestion du marketing de la FGV. Il est l’auteur d’un livre préfacé par Marcos Pontes et de la conférence «{N}Le ciel n’est pas la limite{N}».']}
f = Fila('2-palhares-textos-antigos', 'Marcos Palhares, texto-de-apresentacao e -rtf iguais ao perfil de hoje.')
for l in LS: f.poe(M, l, {'texto-de-apresentacao-rtf': ''.join(f'<p>{p}</p>' for p in TX[l]), 'texto-de-apresentacao': re.sub('</?em>', '', ' '.join(TX[l]))})
f.salva()

# 3. Marcos Palhares: a foto das ruínas sai da seção do mar e vai para "Aventuras em terra", com legenda e alt verdadeiros
RU = {'pt': ('Homem de óculos escuros, com as mãos na cintura, diante de ruínas de barro no deserto', 'Diante de ruínas no deserto. Foto: acervo WAS.'),
      'en': ('Man in sunglasses, hands on his hips, in front of mud-brick ruins in the desert', 'In front of ruins in the desert. Photo: WAS archive.'),
      'es': ('Hombre con gafas de sol y las manos en la cintura, frente a unas ruinas de barro en el desierto', 'Frente a unas ruinas en el desierto. Foto: archivo WAS.'),
      'fr': ('Homme à lunettes de soleil, les mains sur les hanches, devant des ruines en terre dans le désert', f'Devant des ruines dans le désert. Photo{N}: archives de la WAS.')}
f = Fila('3-palhares-foto', 'Marcos Palhares, foto das ruínas no lugar certo.')
for l in LS:
    c = ATUAL[M, l][2]['corpo']; fig = [x for x in re.findall(r"<figure class='dw-fig'>.*?</figure>", c, flags=re.S) if '5cf5bfa01931d99362e4fb40' in x]; assert len(fig) == 1
    fig = fig[0]; alt, cap = RU[l]; novo = re.sub(r"alt='[^']*'", lambda m: f"alt='{alt}'", fig); novo = re.sub(r"(<figcaption class='dw-cap'>).*?(</figcaption>)", lambda m: m[1] + cap + m[2], novo)
    machu = [x for x in re.findall(r"<figcaption class='dw-cap'>[^<]*Machu[^<]*</figcaption></figure>", c)]; assert len(machu) == 1
    f.poe(M, l, {}, [(fig, ''), (machu[0], machu[0] + novo)])
f.salva()

# 4. Autores
f = Fila('4-livros-autores', 'Autores ligados por "e" fora do português.')
Z = {'en': 'Valeska Zanello and Ana Míriam Wuensch (illustrations by Maria Clara Palma)', 'es': 'Valeska Zanello y Ana Míriam Wuensch (ilustraciones de Maria Clara Palma)', 'fr': 'Valeska Zanello et Ana Míriam Wuensch (illustrations de Maria Clara Palma)'}
for l, v in Z.items(): f.poe('niede-guidon-a-arqueologa-da-humanidade', l, {'autor-es': v})
f.poe('una-isi-kayawa', 'fr', {'autor-es': 'Agostinho Manduca Mateus Ika Muru et le peuple Huni Kuin de la rivière Jordão'}); f.salva()

# 5. Puncak Jaya: capacete e queda de pedra
C = 'carstensz-pyramid'
NPS, KEH = 'https://www.nps.gov/subjects/climbing/staying-safe.htm', 'https://www.kehutanan.go.id/s/uploads/SOP_final_JS_13_Agustus_20_34_d35a6577a5.pdf'
PJ = {
'pt': ('Fique sempre clipado nas cordas fixas e confira as ancoragens antes de usar.', ' Use capacete do começo ao fim: quem escala pode ser atingido por pedra que cai, diz o Serviço Nacional de Parques dos Estados Unidos, numa regra geral para escalada (7 de junho de 2021). Não achamos aviso oficial sobre queda de pedra nesta parede; pergunte à agência. O Ministério das Florestas da Indonésia põe a subida pelo Vale Amarelo no grau V, o de maior risco da sua escala, e pede experiência em montanhas de grau menor e guia com certificado oficial (documento sem data, lido em 26 de dezembro de 2026).',
  ('em 24 de dezembro de 2026.', 'em 24 de dezembro de 2026. Capacete e grau da rota conferidos em 26 de dezembro de 2026.'), 'Serviço Nacional de Parques dos EUA, segurança na escalada (07/06/2021)', 'Ministério das Florestas da Indonésia, regras para subir montanhas em parques, em indonésio (sem data)'),
'en': ('check the anchors before you use them.', ' Wear a helmet from start to finish: any climber can be hit by falling rock, says the US National Park Service in its general climbing advice (7 June 2021). We found no official warning about rockfall on this face; ask your operator. Indonesia’s Ministry of Forestry puts the climb from Yellow Valley at grade V, the highest risk on its scale, and asks for experience on lower-grade mountains and an officially certified guide (undated document, read on 26 December 2026).',
  ('on 24 December 2026.', 'on 24 December 2026. Helmet advice and route grade checked on 26 December 2026.'), 'US National Park Service, climbing safety (07/06/2021)', 'Indonesian Ministry of Forestry, rules for climbing mountains in parks, in Indonesian (undated)'),
'es': ('revisa los anclajes antes de usarlos.', ' Usa casco de principio a fin: a quien escala le puede caer una piedra, dice el Servicio de Parques Nacionales de Estados Unidos, en una regla general para la escalada (7 de junio de 2021). No encontramos ningún aviso oficial sobre caída de piedras en esta pared; pregunta a la agencia. El Ministerio de Bosques de Indonesia pone la subida por el Valle Amarillo en el grado V, el de mayor riesgo de su escala, y pide experiencia en montañas de grado menor y un guía con certificado oficial (documento sin fecha, leído el 26 de diciembre de 2026).',
  ('el 24 de diciembre de 2026.', 'el 24 de diciembre de 2026. Casco y grado de la ruta verificados el 26 de diciembre de 2026.'), 'Servicio de Parques Nacionales de EE. UU., seguridad en la escalada (07/06/2021)', 'Ministerio de Bosques de Indonesia, reglas para subir montañas en parques, en indonesio (sin fecha)'),
'fr': ('vérifiez les ancrages avant de les utiliser.', f' Portez un casque du début à la fin{N}: tout grimpeur peut recevoir une pierre qui tombe, dit le Service des parcs nationaux des États-Unis dans une règle générale pour l’escalade (7 juin 2021). Nous n’avons trouvé aucun avis officiel sur les chutes de pierres dans cette paroi{N}; demandez à l’agence. Le ministère des Forêts d’Indonésie classe la montée par la Vallée Jaune au grade V, le plus risqué de son échelle, et demande une expérience de montagnes de grade inférieur et un guide au certificat officiel (document sans date, lu le 26 décembre 2026).',
  ('le 24 décembre 2026.', 'le 24 décembre 2026. Casque et grade de la voie vérifiés le 26 décembre 2026.'), f'Service des parcs nationaux des États-Unis, sécurité en escalade (07/06/2021)', 'Ministère des Forêts d’Indonésie, règles pour gravir les montagnes des parcs, en indonésien (sans date)')}
lk = lambda u, t: f'<p class="dw-small"><a href="{u}" class="dw-link" target="_blank" rel="noopener">{t}</a></p>'
f = Fila('5-puncak-jaya', 'Puncak Jaya, capacete e grau da rota. SÓ COM SEGUNDA LEITURA.')
for l, (a, mais, (d0, d1), t1, t2) in PJ.items():
    c = ATUAL[C, l][2]['corpo']; g = '<p class="dw-small"><a href="https://gripped.com/news/this-famous-peak-was-first-climbed-62-years-ago-today/"'
    f.poe(C, l, {'atualizado-em': HOJE}, [(a + '</p>', a + mais + '</p>'), (d0 + '</p>', d1 + '</p>'), (g, lk(NPS, t1) + lk(KEH, t2) + g)])
f.salva()

# 6. Ometepe: detenção e táxi
O = 'ometepe'; CAN = 'https://travel.gc.ca/destinations/nicaragua'
OM = {
'pt': ('como pede o Reino Unido.', ' O Canadá pede só táxi rosa, reservado antes, ou aplicativo de confiança.', 'Polícia: 118.</li>',
 'Detenção e política. Os Estados Unidos dizem que seus cidadãos correm risco sério de detenção indevida pelo governo da Nicarágua e que as leis são muitas vezes aplicadas de forma arbitrária contra quem é visto como opositor (14 de maio de 2026). O Canadá relata prisões arbitrárias e buscas em celulares e computadores atrás de conteúdo contra o governo (página sem data, lida em 26 de dezembro de 2026). Estrangeiro não pode participar de atividade política: não vá a protestos nem critique o governo, também nas redes sociais. O Reino Unido avisa que isso pode dar prisão ou deportação (5 de novembro de 2026).',
 'Governo do Canadá: aviso de viagem para a Nicarágua (sem data)'),
'en': ('as the UK advises.', ' Canada says to use only pink taxis booked in advance, or a trusted ride-hailing app.', 'Police: 118.</li>',
 'Detention and politics. The United States says its nationals are at serious risk of wrongful detention by the Nicaraguan government, and that laws are often applied arbitrarily to people seen as opponents (14 May 2026). Canada reports arbitrary arrests and searches of phones and computers for anti-government content (undated page, read on 26 December 2026). Foreigners may not take part in political activity: stay away from protests and do not criticise the government, on social media either. The UK warns that this can lead to arrest or deportation (5 November 2026).',
 'Government of Canada: travel advice for Nicaragua (undated)'),
'es': ('como aconseja el Reino Unido.', ' Canadá pide usar solo taxis rosados reservados con antelación o una aplicación de confianza.', 'Policía: 118.</li>',
 'Detención y política. Estados Unidos dice que sus ciudadanos corren un riesgo serio de detención indebida por el gobierno de Nicaragua y que las leyes se aplican muchas veces de forma arbitraria a quien es visto como opositor (14 de mayo de 2026). Canadá informa de arrestos arbitrarios y de registros de teléfonos y computadoras en busca de contenido contra el gobierno (página sin fecha, leída el 26 de diciembre de 2026). Los extranjeros no pueden participar en actividades políticas: no vaya a protestas ni critique al gobierno, tampoco en las redes sociales. El Reino Unido avisa que eso puede acabar en arresto o deportación (5 de noviembre de 2026).',
 'Gobierno de Canadá: recomendaciones de viaje para Nicaragua (sin fecha)'),
'fr': ('comme le conseille le Royaume-Uni.', ' Le Canada demande de n’utiliser que des taxis roses réservés à l’avance ou une application de confiance.', 'Police : 118.</li>',
 f'Détention et politique. Les États-Unis disent que leurs ressortissants courent un risque sérieux de détention injustifiée par le gouvernement du Nicaragua et que les lois sont souvent appliquées de façon arbitraire à ceux qui passent pour des opposants (14 mai 2026). Le Canada signale des arrestations arbitraires et des fouilles de téléphones et d’ordinateurs à la recherche de contenus hostiles au gouvernement (page sans date, lue le 26 décembre 2026). Les étrangers n’ont pas le droit de participer à une activité politique{N}: n’allez pas aux manifestations et ne critiquez pas le gouvernement, y compris sur les réseaux sociaux. Le Royaume-Uni avertit que cela peut mener à une arrestation ou à une expulsion (5 novembre 2026).',
 f'Gouvernement du Canada{N}: conseils aux voyageurs pour le Nicaragua (sans date)')}
f = Fila('6-ometepe', 'Ometepe, detenção indevida, política e táxi. SÓ COM SEGUNDA LEITURA.')
for l, (a, mais, pol, li, t) in OM.items():
    c = ATUAL[O, l][2]['corpo']; pol = pol if pol in c else pol.replace(' :', N + ':'); a2 = next(x for x in re.findall(r'<p class="dw-small"><a href="https://www.gov.uk/foreign-travel-advice/nicaragua/safety-and-security".*?</p>', c))
    f.poe(O, l, {}, [(a, a + mais), (pol, pol + f'<li class="ds-li">{li}</li>'), (a2, a2 + lk(CAN, t))])
f.salva()

