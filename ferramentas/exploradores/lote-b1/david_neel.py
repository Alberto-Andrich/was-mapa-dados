from gerar_a3 import W
FEM = True
SLUG = 'alexandra-david-neel'; NOME = 'Alexandra David-Néel'; ICONE = 'travessia'
H = W + 'Alexandra_David-Neel_in_Lhassa_1924-11f2d82-1600.webp'
C1 = 'https://commons.wikimedia.org/wiki/File:Alexandra_David-Neel_in_Lhassa_1924.jpg'
BASE = dict(paises='fr', pais='fr', cat_id='75fa537366d532796c7205be5c4d0f79', birth='1868-10-24', death='1969-09-08',
            wiki='https://pt.wikipedia.org/wiki/Alexandra_David-N%C3%A9el', foto=H, ordem='David-Néel, Alexandra')
def _d(lg, cat, kicker, resumo, ts, ds, head, job, nac, lead, alt, cap, facts, secoes, stats, deb, cards, tl, leg, porque, btns, cred, smalls):
    return dict(BASE, cat=cat, categorias=cat, kicker=kicker, resumo=resumo, titulo_seo=ts, desc_seo=ds, headline=head, job=job, nac=nac,
                lead=lead, retrato=dict(src=H, alt=alt, cap=cap), facts=facts, secoes=secoes, stats=stats, debate=deb, cards=cards, tl=tl,
                legado=leg, porque=porque, btns=btns, creditos_p=cred, smalls=smalls)
D = {}
D['pt'] = _d('pt', 'Desertos e grandes travessias', 'Desertos e grandes travessias · 1868–1969',
  'Escritora e estudiosa francesa do budismo que, em 1924, foi a primeira mulher europeia a entrar em Lhasa, a cidade proibida do Tibete, disfarçada de mendiga peregrina.',
  'Alexandra David-Néel, a francesa que entrou em Lhasa disfarçada | WAS',
  'Alexandra David-Néel cruzou o Tibete a pé, disfarçada de mendiga, e entrou em Lhasa em 1924, a primeira mulher europeia a chegar à cidade proibida.',
  'Alexandra David-Néel, a peregrina disfarçada que chegou a Lhasa', 'Escritora, orientalista e viajante', 'França',
  'Alexandra David-Néel foi cantora de ópera, jornalista e estudiosa do budismo antes de se tornar uma das viajantes mais ousadas do século 20. Passou anos no Himalaia, aprendeu tibetano e viveu numa caverna como eremita. Em 1924, aos 55 anos, cruzou o Tibete a pé no inverno, disfarçada de mendiga, com o filho adotivo, o lama Aphur Yongden, e entrou em Lhasa, então fechada a estrangeiros. Viveu até os 100 anos.',
  'Fotografia antiga de Alexandra David-Néel com roupas tibetanas, sentada diante do palácio de Potala', 'Alexandra David-Néel em Lhasa, em 1924. Domínio público, via Wikimedia Commons.',
  [('Nome', 'Louise Eugénie Alexandrine Marie David'), ('Nascimento', '24 de outubro de 1868, em Saint-Mandé, França'), ('Morte', '8 de setembro de 1969, em Digne-les-Bains, França'), ('Ofício', 'Escritora, orientalista e viajante'), ('Grande feito', 'A primeira mulher europeia a entrar em Lhasa, em 1924')],
  [dict(id='inicio', nav='Da ópera ao Himalaia', h2='Da ópera ao Himalaia', ps=[
     'Alexandra nasceu em 1868 perto de Paris. Desde jovem fugia de casa para viajar e estudava religiões orientais no Museu Guimet. Foi cantora de ópera em Hanói e em Túnis, onde se casou com Philippe Néel, em 1904.',
     'Em 1911 partiu para a Índia, para uma viagem que seria de 18 meses e durou 14 anos. No Sikkim, conheceu o 13º Dalai Lama no exílio e passou dois anos como eremita numa caverna a 4.000 metros, estudando com um mestre budista.']),
   dict(id='lhasa', nav='A caminhada até Lhasa', h2='A caminhada até Lhasa', ps=[
     'O Tibete estava fechado aos estrangeiros, e ela já tinha sido expulsa uma vez pelos britânicos. Em 1923, partiu de Yunnan, na China, com Yongden, disfarçada de pedinte tibetana, com o rosto escurecido com fuligem e o cabelo pintado com tinta.',
     'Andaram meses pelo inverno, por passagens de montanha a mais de 5.000 metros, dormindo ao relento e pedindo comida. Em fevereiro de 1924 entraram em Lhasa e passaram dois meses na cidade sem ser descobertos. O livro "Viagem de uma parisiense a Lhasa", de 1927, fez dela uma celebridade.']),
   dict(id='digne', nav='Cem anos de vida', h2='Cem anos de vida', ps=[
     'De volta à França, instalou-se em Digne-les-Bains, numa casa a que chamou Samten Dzong, "fortaleza da meditação". Escreveu mais de 30 livros sobre o Tibete e o budismo.',
     'Ainda viajou à China nos anos 1930 e 1940. Aos 100 anos renovou o passaporte. Morreu em 1969, pouco antes de completar 101 anos.'])],
  [('1924', 'primeira mulher europeia em Lhasa'), ('14 anos', 'de viagem pela Ásia, de 1911 a 1925'), ('55 anos', 'a sua idade ao chegar a Lhasa'), ('100 anos', 'de vida')],
  dict(h2='O que é fato e o que é debate', intro='A viagem a Lhasa é contada pela própria Alexandra. Algumas partes dos seus livros pedem cuidado.', itens=[
    ('Confirmado', 'A estada em Lhasa em 1924, registrada em fotografias e em cartas, e os anos no Sikkim e no Tibete com Yongden.'),
    ('Não confirmado', 'Alguns detalhes da viagem foram contestados por críticos da época, que duvidavam que ela tivesse chegado a Lhasa; a fotografia diante do Potala ajudou a encerrar a dúvida.'),
    ('Especulação', 'Nos livros, ela descreve práticas tibetanas como o "tummo" (gerar calor do corpo) e corredores que pareciam flutuar. São relatos do que viu e ouviu, não fatos comprovados.')]),
  [('Lhasa', 'A primeira mulher europeia a entrar na cidade proibida.'), ('Eremita', 'Dois anos numa caverna no Himalaia.'), ('Os livros', 'Mais de 30 obras sobre o Tibete e o budismo.')],
  [('1868', 'Nasce em Saint-Mandé, França.'), ('1904', 'Casa-se com Philippe Néel, em Túnis.'), ('1911', 'Parte para a Índia.'), ('1914–1916', 'Vive como eremita no Sikkim.'), ('fev. 1924', 'Entra em Lhasa disfarçada.'), ('1927', 'Publica "Viagem de uma parisiense a Lhasa".'), ('1969', 'Morre em Digne-les-Bains, aos 100 anos.')],
  ['Alexandra David-Néel apresentou o Tibete e o budismo a milhões de leitores ocidentais e inspirou gerações de viajantes, sobretudo mulheres. A sua casa em Digne é hoje um museu.',
   'As suas cinzas e as de Yongden foram lançadas no rio Ganges, em 1973, como ela havia pedido.'],
  'Porque Alexandra David-Néel cruzou o Tibete a pé no inverno, aos 55 anos, disfarçada de mendiga, para chegar aonde nenhuma mulher europeia tinha chegado.',
  [('Veja os exploradores dos desertos', '/mundo-was/grandes-exploradores-desertos-e-grandes-travessias'), ('Conheça outros grandes exploradores', '/mundo-was/grandes-exploradores')],
  'A imagem vem do Wikimedia Commons, em domínio público. Os fatos foram conferidos em 13 de dezembro de 2026 na Maison Alexandra David-Néel, em Digne, na Encyclopaedia Britannica e na Wikipédia.',
  [('Alexandra David-Néel em Lhasa, 1924. Domínio público.', C1)])

D['en'] = _d('en', 'Deserts and great crossings', 'Deserts and great crossings · 1868–1969',
  'French writer and Buddhist scholar who, in 1924, became the first European woman to enter Lhasa, Tibet\'s forbidden city, disguised as a beggar pilgrim.',
  'Alexandra David-Néel, the Frenchwoman who entered Lhasa in disguise | WAS',
  'Alexandra David-Néel crossed Tibet on foot disguised as a beggar and entered Lhasa in 1924, the first European woman to reach the forbidden city.',
  'Alexandra David-Néel, the disguised pilgrim who reached Lhasa', 'Writer, orientalist and traveller', 'France',
  'Alexandra David-Néel was an opera singer, journalist and Buddhist scholar before becoming one of the boldest travellers of the 20th century. She spent years in the Himalayas, learned Tibetan and lived in a cave as a hermit. In 1924, aged 55, she crossed Tibet on foot in winter, disguised as a beggar, with her adopted son, the lama Aphur Yongden, and entered Lhasa, then closed to foreigners. She lived to 100.',
  'Old photograph of Alexandra David-Néel in Tibetan clothes, seated in front of the Potala Palace', 'Alexandra David-Néel in Lhasa in 1924. Public domain, via Wikimedia Commons.',
  [('Name', 'Louise Eugénie Alexandrine Marie David'), ('Born', '24 October 1868, in Saint-Mandé, France'), ('Died', '8 September 1969, in Digne-les-Bains, France'), ('Occupation', 'Writer, orientalist and traveller'), ('Greatest achievement', 'The first European woman to enter Lhasa, in 1924')],
  [dict(id='inicio', nav='From opera to the Himalayas', h2='From opera to the Himalayas', ps=[
     'Alexandra was born in 1868 near Paris. As a girl she ran away from home to travel, and she studied Eastern religions at the Musée Guimet. She sang opera in Hanoi and Tunis, where she married Philippe Néel in 1904.',
     'In 1911 she left for India on a journey meant to last 18 months that lasted 14 years. In Sikkim she met the 13th Dalai Lama in exile and spent two years as a hermit in a cave at 4,000 metres, studying with a Buddhist master.']),
   dict(id='lhasa', nav='The walk to Lhasa', h2='The walk to Lhasa', ps=[
     'Tibet was closed to foreigners, and the British had already expelled her once. In 1923 she set out from Yunnan, China, with Yongden, disguised as a Tibetan beggar, her face darkened with soot and her hair dyed with ink.',
     'They walked for months through the winter, over mountain passes above 5,000 metres, sleeping in the open and begging for food. In February 1924 they entered Lhasa and spent two months in the city undiscovered. Her book "My Journey to Lhasa" (1927) made her a celebrity.']),
   dict(id='digne', nav='A hundred years of life', h2='A hundred years of life', ps=[
     'Back in France she settled in Digne-les-Bains, in a house she called Samten Dzong, "fortress of meditation". She wrote more than 30 books on Tibet and Buddhism.',
     'She travelled again to China in the 1930s and 1940s. At 100 she renewed her passport. She died in 1969, shortly before her 101st birthday.'])],
  [('1924', 'first European woman in Lhasa'), ('14 years', 'travelling in Asia, 1911 to 1925'), ('55', 'her age on reaching Lhasa'), ('100 years', 'of life')],
  dict(h2='What is fact and what is debate', intro='The journey to Lhasa is told by Alexandra herself. Some parts of her books call for care.', itens=[
    ('Confirmed', 'Her stay in Lhasa in 1924, recorded in photographs and letters, and her years in Sikkim and Tibet with Yongden.'),
    ('Not confirmed', 'Some details of the journey were challenged by critics at the time, who doubted she had reached Lhasa; the photograph in front of the Potala helped settle the doubt.'),
    ('Speculation', 'In her books she describes Tibetan practices such as "tummo" (generating body heat) and runners who seemed to float. These are accounts of what she saw and heard, not proven facts.')]),
  [('Lhasa', 'The first European woman to enter the forbidden city.'), ('Hermit', 'Two years in a cave in the Himalayas.'), ('The books', 'More than 30 works on Tibet and Buddhism.')],
  [('1868', 'Born in Saint-Mandé, France.'), ('1904', 'Marries Philippe Néel in Tunis.'), ('1911', 'Leaves for India.'), ('1914–1916', 'Lives as a hermit in Sikkim.'), ('Feb 1924', 'Enters Lhasa in disguise.'), ('1927', 'Publishes "My Journey to Lhasa".'), ('1969', 'Dies in Digne-les-Bains, aged 100.')],
  ['Alexandra David-Néel introduced Tibet and Buddhism to millions of Western readers and inspired generations of travellers, especially women. Her house in Digne is now a museum.',
   'Her ashes and Yongden\'s were scattered in the Ganges in 1973, as she had asked.'],
  'Because Alexandra David-Néel crossed Tibet on foot in winter, at 55, disguised as a beggar, to reach where no European woman had been.',
  [('See the desert explorers', '/mundo-was/grandes-exploradores-desertos-e-grandes-travessias'), ('Meet other great explorers', '/mundo-was/grandes-exploradores')],
  'The image comes from Wikimedia Commons, in the public domain. Facts checked on 13 December 2026 with the Maison Alexandra David-Néel in Digne, the Encyclopaedia Britannica and Wikipedia.',
  [('Alexandra David-Néel in Lhasa, 1924. Public domain.', C1)])

D['es'] = _d('es', 'Desiertos y grandes travesías', 'Desiertos y grandes travesías · 1868–1969',
  'Escritora y estudiosa francesa del budismo que, en 1924, fue la primera mujer europea en entrar en Lhasa, la ciudad prohibida del Tíbet, disfrazada de mendiga peregrina.',
  'Alexandra David-Néel, la francesa que entró en Lhasa disfrazada | WAS',
  'Alexandra David-Néel cruzó el Tíbet a pie disfrazada de mendiga y entró en Lhasa en 1924, la primera mujer europea en llegar a la ciudad prohibida.',
  'Alexandra David-Néel, la peregrina disfrazada que llegó a Lhasa', 'Escritora, orientalista y viajera', 'Francia',
  'Alexandra David-Néel fue cantante de ópera, periodista y estudiosa del budismo antes de convertirse en una de las viajeras más audaces del siglo 20. Pasó años en el Himalaya, aprendió tibetano y vivió en una cueva como ermitaña. En 1924, a los 55 años, cruzó el Tíbet a pie en invierno, disfrazada de mendiga, con su hijo adoptivo, el lama Aphur Yongden, y entró en Lhasa, entonces cerrada a los extranjeros. Vivió hasta los 100 años.',
  'Fotografía antigua de Alexandra David-Néel con ropas tibetanas, sentada frente al palacio del Potala', 'Alexandra David-Néel en Lhasa, en 1924. Dominio público, vía Wikimedia Commons.',
  [('Nombre', 'Louise Eugénie Alexandrine Marie David'), ('Nacimiento', '24 de octubre de 1868, en Saint-Mandé, Francia'), ('Muerte', '8 de septiembre de 1969, en Digne-les-Bains, Francia'), ('Oficio', 'Escritora, orientalista y viajera'), ('Gran hazaña', 'La primera mujer europea en entrar en Lhasa, en 1924')],
  [dict(id='inicio', nav='De la ópera al Himalaya', h2='De la ópera al Himalaya', ps=[
     'Alexandra nació en 1868 cerca de París. De joven se escapaba de casa para viajar y estudiaba religiones orientales en el Museo Guimet. Fue cantante de ópera en Hanói y en Túnez, donde se casó con Philippe Néel en 1904.',
     'En 1911 partió hacia la India para un viaje que iba a durar 18 meses y duró 14 años. En Sikkim conoció al 13.º Dalái Lama en el exilio y pasó dos años como ermitaña en una cueva a 4.000 metros, estudiando con un maestro budista.']),
   dict(id='lhasa', nav='La caminata a Lhasa', h2='La caminata a Lhasa', ps=[
     'El Tíbet estaba cerrado a los extranjeros, y los británicos ya la habían expulsado una vez. En 1923 salió de Yunnan, en China, con Yongden, disfrazada de mendiga tibetana, con la cara oscurecida con hollín y el pelo teñido con tinta.',
     'Caminaron meses en pleno invierno, por pasos de montaña a más de 5.000 metros, durmiendo a la intemperie y pidiendo comida. En febrero de 1924 entraron en Lhasa y pasaron dos meses en la ciudad sin ser descubiertos. Su libro "Viaje de una parisina a Lhasa", de 1927, la hizo célebre.']),
   dict(id='digne', nav='Cien años de vida', h2='Cien años de vida', ps=[
     'De vuelta en Francia, se instaló en Digne-les-Bains, en una casa que llamó Samten Dzong, "fortaleza de la meditación". Escribió más de 30 libros sobre el Tíbet y el budismo.',
     'Volvió a viajar a China en los años 1930 y 1940. A los 100 años renovó el pasaporte. Murió en 1969, poco antes de cumplir 101 años.'])],
  [('1924', 'primera mujer europea en Lhasa'), ('14 años', 'de viaje por Asia, de 1911 a 1925'), ('55 años', 'su edad al llegar a Lhasa'), ('100 años', 'de vida')],
  dict(h2='Qué es hecho y qué es debate', intro='El viaje a Lhasa lo cuenta la propia Alexandra. Algunas partes de sus libros piden cuidado.', itens=[
    ('Confirmado', 'Su estancia en Lhasa en 1924, registrada en fotografías y cartas, y sus años en Sikkim y el Tíbet con Yongden.'),
    ('No confirmado', 'Algunos críticos de la época dudaron de que hubiera llegado a Lhasa; la fotografía frente al Potala ayudó a cerrar la duda.'),
    ('Especulación', 'En sus libros describe prácticas tibetanas como el "tummo" (generar calor corporal) y corredores que parecían flotar. Son relatos de lo que vio y oyó, no hechos comprobados.')]),
  [('Lhasa', 'La primera mujer europea en entrar en la ciudad prohibida.'), ('Ermitaña', 'Dos años en una cueva del Himalaya.'), ('Los libros', 'Más de 30 obras sobre el Tíbet y el budismo.')],
  [('1868', 'Nace en Saint-Mandé, Francia.'), ('1904', 'Se casa con Philippe Néel, en Túnez.'), ('1911', 'Parte hacia la India.'), ('1914–1916', 'Vive como ermitaña en Sikkim.'), ('feb. 1924', 'Entra en Lhasa disfrazada.'), ('1927', 'Publica "Viaje de una parisina a Lhasa".'), ('1969', 'Muere en Digne-les-Bains, a los 100 años.')],
  ['Alexandra David-Néel dio a conocer el Tíbet y el budismo a millones de lectores occidentales e inspiró a generaciones de viajeros, sobre todo mujeres. Su casa en Digne es hoy un museo.',
   'Sus cenizas y las de Yongden se esparcieron en el río Ganges en 1973, como ella había pedido.'],
  'Porque Alexandra David-Néel cruzó el Tíbet a pie en invierno, a los 55 años, disfrazada de mendiga, para llegar adonde ninguna mujer europea había llegado.',
  [('Ve los exploradores de los desiertos', '/mundo-was/grandes-exploradores-desertos-e-grandes-travessias'), ('Conoce a otros grandes exploradores', '/mundo-was/grandes-exploradores')],
  'La imagen viene de Wikimedia Commons, en dominio público. Los hechos se comprobaron el 13 de diciembre de 2026 en la Maison Alexandra David-Néel de Digne, la Encyclopaedia Britannica y Wikipedia.',
  [('Alexandra David-Néel en Lhasa, 1924. Dominio público.', C1)])

D['fr'] = _d('fr', 'Déserts et grandes traversées', 'Déserts et grandes traversées · 1868–1969',
  'Écrivaine et spécialiste française du bouddhisme qui, en 1924, fut la première femme européenne à entrer à Lhassa, la ville interdite du Tibet, déguisée en mendiante pèlerine.',
  'Alexandra David-Néel, la Française entrée déguisée à Lhassa | WAS',
  'Alexandra David-Néel traversa le Tibet à pied déguisée en mendiante et entra à Lhassa en 1924, première femme européenne à atteindre la ville interdite.',
  'Alexandra David-Néel, la pèlerine déguisée qui atteignit Lhassa', 'Écrivaine, orientaliste et voyageuse', 'France',
  'Alexandra David-Néel fut chanteuse d’opéra, journaliste et spécialiste du bouddhisme avant de devenir l’une des voyageuses les plus audacieuses du 20e siècle. Elle passa des années dans l’Himalaya, apprit le tibétain et vécut en ermite dans une grotte. En 1924, à 55 ans, elle traversa le Tibet à pied en plein hiver, déguisée en mendiante, avec son fils adoptif, le lama Aphur Yongden, et entra à Lhassa, alors fermée aux étrangers. Elle vécut jusqu’à 100 ans.',
  'Photographie ancienne d’Alexandra David-Néel en vêtements tibétains, assise devant le palais du Potala', 'Alexandra David-Néel à Lhassa, en 1924. Domaine public, via Wikimedia Commons.',
  [('Nom', 'Louise Eugénie Alexandrine Marie David'), ('Naissance', '24 octobre 1868, à Saint-Mandé, France'), ('Mort', '8 septembre 1969, à Digne-les-Bains, France'), ('Métier', 'Écrivaine, orientaliste et voyageuse'), ('Grande réalisation', 'La première femme européenne à entrer à Lhassa, en 1924')],
  [dict(id='inicio', nav='De l’opéra à l’Himalaya', h2='De l’opéra à l’Himalaya', ps=[
     'Alexandra naquit en 1868 près de Paris. Jeune, elle fuguait pour voyager et étudiait les religions orientales au musée Guimet. Elle chanta l’opéra à Hanoï et à Tunis, où elle épousa Philippe Néel en 1904.',
     'En 1911, elle partit pour l’Inde pour un voyage prévu pour 18 mois qui en dura 14 ans. Au Sikkim, elle rencontra le 13e dalaï-lama en exil et passa deux ans en ermite dans une grotte à 4 000 mètres, auprès d’un maître bouddhiste.']),
   dict(id='lhasa', nav='La marche vers Lhassa', h2='La marche vers Lhassa', ps=[
     'Le Tibet était fermé aux étrangers, et les Britanniques l’avaient déjà expulsée une fois. En 1923, elle partit du Yunnan, en Chine, avec Yongden, déguisée en mendiante tibétaine, le visage noirci de suie et les cheveux teints à l’encre.',
     'Ils marchèrent des mois en plein hiver, par des cols à plus de 5 000 mètres, dormant à la belle étoile et mendiant leur nourriture. En février 1924, ils entrèrent à Lhassa et y passèrent deux mois sans être découverts. Son livre « Voyage d’une Parisienne à Lhassa », de 1927, fit d’elle une célébrité.']),
   dict(id='digne', nav='Cent ans de vie', h2='Cent ans de vie', ps=[
     'Rentrée en France, elle s’installa à Digne-les-Bains, dans une maison qu’elle appela Samten Dzong, « forteresse de la méditation ». Elle écrivit plus de 30 livres sur le Tibet et le bouddhisme.',
     'Elle repartit en Chine dans les années 1930 et 1940. À 100 ans, elle fit renouveler son passeport. Elle mourut en 1969, peu avant ses 101 ans.'])],
  [('1924', 'première femme européenne à Lhassa'), ('14 ans', 'de voyage en Asie, de 1911 à 1925'), ('55 ans', 'son âge à son arrivée à Lhassa'), ('100 ans', 'de vie')],
  dict(h2='Faits et débats', intro='Le voyage à Lhassa est raconté par Alexandra elle-même. Certains passages de ses livres demandent de la prudence.', itens=[
    ('Confirmé', 'Son séjour à Lhassa en 1924, attesté par des photographies et des lettres, et ses années au Sikkim et au Tibet avec Yongden.'),
    ('Non confirmé', 'Des critiques de l’époque doutèrent qu’elle ait atteint Lhassa ; la photographie devant le Potala aida à lever le doute.'),
    ('Spéculation', 'Dans ses livres, elle décrit des pratiques tibétaines comme le « toumo » (produire de la chaleur corporelle) et des coureurs qui semblaient flotter. Ce sont des récits de ce qu’elle vit et entendit, pas des faits prouvés.')]),
  [('Lhassa', 'La première femme européenne à entrer dans la ville interdite.'), ('Ermite', 'Deux ans dans une grotte de l’Himalaya.'), ('Les livres', 'Plus de 30 ouvrages sur le Tibet et le bouddhisme.')],
  [('1868', 'Naît à Saint-Mandé, France.'), ('1904', 'Épouse Philippe Néel, à Tunis.'), ('1911', 'Part pour l’Inde.'), ('1914–1916', 'Vit en ermite au Sikkim.'), ('févr. 1924', 'Entre déguisée à Lhassa.'), ('1927', 'Publie « Voyage d’une Parisienne à Lhassa ».'), ('1969', 'Meurt à Digne-les-Bains, à 100 ans.')],
  ['Alexandra David-Néel fit découvrir le Tibet et le bouddhisme à des millions de lecteurs occidentaux et inspira des générations de voyageurs, en particulier des femmes. Sa maison de Digne est aujourd’hui un musée.',
   'Ses cendres et celles de Yongden furent dispersées dans le Gange en 1973, comme elle l’avait demandé.'],
  'Parce qu’Alexandra David-Néel traversa le Tibet à pied en plein hiver, à 55 ans, déguisée en mendiante, pour aller là où aucune femme européenne n’était allée.',
  [('Voir les explorateurs des déserts', '/mundo-was/grandes-exploradores-desertos-e-grandes-travessias'), ('Découvrez d’autres grands explorateurs', '/mundo-was/grandes-exploradores')],
  'L’image provient de Wikimedia Commons, dans le domaine public. Faits vérifiés le 13 décembre 2026 auprès de la Maison Alexandra David-Néel à Digne, de l’Encyclopaedia Britannica et de Wikipédia.',
  [('Alexandra David-Néel à Lhassa, 1924. Domaine public.', C1)])
