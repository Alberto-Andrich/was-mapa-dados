# -*- coding: utf-8 -*-
"""Destaque da Semana do Plantão WAS: Saqqara, Khaemwaset e Isetnofret (24/12/2026).
Fonte única do texto. `python3 destaque_saqqara_khaemwaset.py` gera o .json (para a página) e o .md (para ler).
[[texto|/caminho]] = link interno. A página não leva para fora: as fontes entram só pelo nome; as URLs ficam em `verificacao`."""
import json, os, re

LG = ('pt', 'en', 'es', 'fr')
def L(pt, en, es, fr): return dict(pt=pt, en=en, es=es, fr=fr)

ALT_CAPA = L('Face de uma pirâmide em ruínas, com grandes blocos lisos de pedra clara no centro e pedras soltas dos lados, sob céu azul com nuvens',
             'Face of a ruined pyramid, with large smooth blocks of pale stone in the centre and loose rubble on both sides, under a blue sky with clouds',
             'Cara de una pirámide en ruinas, con grandes bloques lisos de piedra clara en el centro y piedras sueltas a los lados, bajo un cielo azul con nubes',
             'Face d’une pyramide en ruine, avec de grands blocs lisses de pierre claire au centre et des pierres éboulées de chaque côté, sous un ciel bleu nuageux')

D = dict(
 id='destaque-2026-12-24-saqqara-khaemwaset',
 slug='saqqara-khaemwaset-isetnofret',
 secao='plantao', formato='destaque-da-semana', cat='terra',
 data='2026-12-24', atualizado='2026-12-24',
 etiqueta=L('Plantão WAS · Destaque da Semana', 'WAS Newswire · Story of the Week', 'Plantão WAS · Destacado de la semana', 'Fil WAS · Le sujet de la semaine'),
 assunto=L('Arqueologia e história', 'Archaeology and history', 'Arqueología e historia', 'Archéologie et histoire'),
 titulo=L('Egito anuncia três sarcófagos ligados a um filho de Ramsés II',
          'Egypt unveils three sarcophagi linked to a son of Ramses II',
          'Egipto anuncia tres sarcófagos ligados a un hijo de Ramsés II',
          'L’Égypte dévoile trois sarcophages liés à un fils de Ramsès II'),
 linha_fina=L('Um poço de 11 metros em Saqqara guardava os nomes de Khaemwaset, filho de Ramsés II, e da rainha Isetnofret. Especialistas já discutem de quem era cada peça, e se aquele era o túmulo original.',
              'An 11-metre shaft at Saqqara held the names of Khaemwaset, son of Ramses II, and Queen Isetnofret. Experts are already debating who owned each piece, and whether this was the original tomb.',
              'Un pozo de 11 metros en Saqqara guardaba los nombres de Khaemwaset, hijo de Ramsés II, y de la reina Isetnofret. Los especialistas ya discuten de quién era cada pieza y si aquella era la tumba original.',
              'Un puits de 11 mètres à Saqqarah gardait les noms de Khâemouaset, fils de Ramsès II, et de la reine Isetnofret. Les spécialistes se demandent déjà à qui était chaque pièce, et si c’était bien la tombe d’origine.'),
 abertura=L(
  ['No sul de Saqqara, a grande necrópole perto do Cairo, um poço de 11 metros leva a duas câmaras. Nelas, arqueólogos egípcios acharam três sarcófagos de cerca de 3.200 anos. Segundo o governo, um traz o nome da rainha Isetnofret I, mulher de Ramsés II. Os outros dois trazem o nome do filho deles, Khaemwaset, que mandou gravar inscrições em pirâmides quando elas já eram antigas. O anúncio foi feito em 21 de dezembro de 2026, com o primeiro-ministro Mostafa Madbouly.'],
  ['In southern Saqqara, the great necropolis near Cairo, an 11-metre shaft leads to two chambers. In them, Egyptian archaeologists found three sarcophagi about 3,200 years old. According to the government, one bears the name of Queen Isetnofret I, wife of Ramses II. The other two bear the name of their son, Khaemwaset, who had inscriptions carved on pyramids that were already ancient in his day. The find was announced on 21 December 2026, with Prime Minister Mostafa Madbouly present.'],
  ['En el sur de Saqqara, la gran necrópolis cercana a El Cairo, un pozo de 11 metros lleva a dos cámaras. En ellas, arqueólogos egipcios hallaron tres sarcófagos de unos 3.200 años. Según el Gobierno, uno lleva el nombre de la reina Isetnofret I, esposa de Ramsés II. Los otros dos llevan el nombre del hijo de ambos, Khaemwaset, que hizo grabar inscripciones en pirámides cuando ya eran antiguas. El anuncio se hizo el 21 de diciembre de 2026, con el primer ministro Mostafa Madbouly.'],
  ['Dans le sud de Saqqarah, la grande nécropole proche du Caire, un puits de 11 mètres mène à deux chambres. Des archéologues égyptiens y ont trouvé trois sarcophages vieux d’environ 3 200 ans. Selon le gouvernement, l’un porte le nom de la reine Isetnofret Ire, épouse de Ramsès II. Les deux autres portent celui de leur fils, Khâemouaset, qui fit graver des inscriptions sur des pyramides déjà anciennes à son époque. L’annonce a eu lieu le 21 décembre 2026, en présence du Premier ministre Mostafa Madbouly.']),
 secoes=[
  dict(id='poco', foto=1,
   h2=L('O que havia no fundo do poço', 'What lay at the bottom of the shaft', 'Qué había en el fondo del pozo', 'Ce qu’il y avait au fond du puits'),
   ps=L(
   ['A missão é do Conselho Supremo de Antiguidades com a Universidade Misr de Ciência e Tecnologia. A equipe de Adel El-Toukhy escava desde 2020 em Tabbet al-Geish, uma área bem menos explorada que a da Pirâmide de Degraus. O poço apareceu cerca de dois meses antes do anúncio.',
    'Na primeira câmara, cheia de entulho, estavam dois sarcófagos de granito rosa: o da rainha e, a oeste dele, um atribuído a Khaemwaset. A segunda câmara estava lacrada. Dentro havia outro sarcófago de granito rosa, com o nome e os títulos do príncipe, vasos canópicos de alabastro, feitos para guardar os órgãos dos mortos, e amuletos de cornalina, turquesa e faiança.',
    'A Associated Press cita ainda um sarcófago e “restos” em outro setor, sob a rampa. HeritageDaily e Egyptian Streets dizem que são humanos, sem indicar quem os identificou. Também não fica claro se é uma quarta peça ou uma das três.'],
   ['The dig is run by the Supreme Council of Antiquities with Misr University for Science and Technology. Adel El-Toukhy’s team has been working since 2020 at Tabbet al-Geish, an area far less explored than the ground around the Step Pyramid. The shaft came to light about two months before the announcement.',
    'The first chamber, full of rubble, held two pink granite sarcophagi: the queen’s and, to its west, one attributed to Khaemwaset. The second chamber was sealed. Inside were another pink granite sarcophagus, with the prince’s name and titles, alabaster canopic jars, made to hold the organs of the dead, and amulets of carnelian, turquoise and faience.',
    'The Associated Press also mentions a sarcophagus and “remains” in another section, under the ramp. HeritageDaily and Egyptian Streets say they are human, without saying who identified them. Nor is it clear whether this is a fourth piece or one of the three.'],
   ['La misión es del Consejo Supremo de Antigüedades con la Universidad Misr de Ciencia y Tecnología. El equipo de Adel El-Toukhy excava desde 2020 en Tabbet al-Geish, una zona mucho menos explorada que la de la Pirámide Escalonada. El pozo apareció unos dos meses antes del anuncio.',
    'En la primera cámara, llena de escombros, había dos sarcófagos de granito rosa: el de la reina y, al oeste, uno atribuido a Khaemwaset. La segunda cámara estaba sellada. Dentro había otro sarcófago de granito rosa, con el nombre y los títulos del príncipe, vasos canopos de alabastro, hechos para guardar los órganos de los muertos, y amuletos de cornalina, turquesa y fayenza.',
    'Associated Press menciona además un sarcófago y “restos” en otro sector, bajo la rampa. HeritageDaily y Egyptian Streets dicen que son humanos, sin indicar quién los identificó. Tampoco queda claro si es una cuarta pieza o una de las tres.'],
   ['La mission réunit le Conseil suprême des antiquités et l’université Misr pour la science et la technologie. L’équipe d’Adel El-Toukhy fouille depuis 2020 à Tabbet al-Geish, un secteur bien moins exploré que les abords de la pyramide à degrés. Le puits est apparu environ deux mois avant l’annonce.',
    'La première chambre, pleine de gravats, abritait deux sarcophages de granit rose : celui de la reine et, à l’ouest, un autre attribué à Khâemouaset. La seconde chambre était scellée. Elle contenait un autre sarcophage de granit rose, au nom et aux titres du prince, des vases canopes en albâtre, faits pour garder les organes des morts, et des amulettes de cornaline, de turquoise et de faïence.',
    'L’Associated Press signale aussi un sarcophage et des « restes » dans un autre secteur, sous la rampe. HeritageDaily et Egyptian Streets les disent humains, sans préciser qui les a identifiés. On ne sait pas non plus s’il s’agit d’une quatrième pièce ou de l’une des trois.'])),
  dict(id='principe', foto=0,
   h2=L('O príncipe que pôs nomes nas pirâmides', 'The prince who labelled the pyramids', 'El príncipe que puso nombres a las pirámides', 'Le prince qui mit des noms sur les pyramides'),
   ps=L(
   ['Khaemwaset foi o quarto filho de Ramsés II, o faraó de [[Abu Simbel|/destinations/abu-simbel]]. Nunca reinou: morreu antes do pai. Foi sumo sacerdote do deus Ptah, em Mênfis, e fez obras no Serapeum, as galerias onde eram enterrados os touros sagrados de Ápis.',
    'Também mandou gravar inscrições em monumentos com mais de mil anos, como as pirâmides de Djoser e de Unas, para lembrar de quem era cada um. Por isso é chamado de “primeiro egiptólogo”. O título é discutido. Para Campbell Price, egiptólogo da Universidade de Manchester, aquilo era também política e religião, e não restauração no sentido de hoje.',
    'Onde ele foi enterrado é uma dúvida antiga. No século 19, o francês Auguste Mariette pensou ter achado o túmulo no Serapeum. O material era do enterro de um touro Ápis.'],
   ['Khaemwaset was the fourth son of Ramses II, the pharaoh of [[Abu Simbel|/destinations/abu-simbel]]. He never reigned: he died before his father. He was high priest of the god Ptah at Memphis and carried out works at the Serapeum, the galleries where the sacred Apis bulls were buried.',
    'He also had inscriptions carved on monuments more than a thousand years old, such as the pyramids of Djoser and Unas, to recall who each belonged to. That is why he is called the “first Egyptologist”. The title is debated. For Campbell Price, an Egyptologist at the University of Manchester, this was also politics and religion, not restoration in today’s sense.',
    'Where he was buried is an old question. In the 19th century, the Frenchman Auguste Mariette thought he had found the tomb in the Serapeum. The material came from the burial of an Apis bull.'],
   ['Khaemwaset fue el cuarto hijo de Ramsés II, el faraón de [[Abu Simbel|/destinations/abu-simbel]]. Nunca reinó: murió antes que su padre. Fue sumo sacerdote del dios Ptah, en Menfis, e hizo obras en el Serapeo, las galerías donde se enterraba a los toros sagrados de Apis.',
    'También mandó grabar inscripciones en monumentos de más de mil años, como las pirámides de Zoser y de Unas, para recordar de quién era cada uno. Por eso se le llama “el primer egiptólogo”. El título se discute. Para Campbell Price, egiptólogo de la Universidad de Mánchester, aquello era también política y religión, no restauración en el sentido actual.',
    'Dónde fue enterrado es una vieja incógnita. En el siglo XIX, el francés Auguste Mariette creyó haber hallado la tumba en el Serapeo. El material era del entierro de un toro Apis.'],
   ['Khâemouaset était le quatrième fils de Ramsès II, le pharaon d’[[Abou Simbel|/destinations/abu-simbel]]. Il n’a jamais régné : il est mort avant son père. Grand prêtre du dieu Ptah à Memphis, il fit des travaux au Sérapéum, les galeries où l’on enterrait les taureaux sacrés Apis.',
    'Il fit aussi graver des inscriptions sur des monuments vieux de plus de mille ans, comme les pyramides de Djéser et d’Ounas, pour rappeler à qui chacun appartenait. D’où son surnom de « premier égyptologue ». Le titre est discuté. Pour Campbell Price, égyptologue à l’université de Manchester, il s’agissait aussi de politique et de religion, et non de restauration au sens actuel.',
    'Le lieu de sa sépulture est une vieille énigme. Au XIXe siècle, le Français Auguste Mariette crut avoir trouvé la tombe au Sérapéum. Le matériel provenait de l’enterrement d’un taureau Apis.'])),
  dict(id='duvidas', foto=2,
   h2=L('Túmulo ou esconderijo?', 'Tomb or hiding place?', '¿Tumba o escondite?', 'Tombe ou cachette ?'),
   ps=L(
   ['O próprio chefe interino do Conselho de Antiguidades, Hisham El-Leithy, disse na televisão que o poço foi reusado como esconderijo de caixões, como outro famoso, em [[Luxor|/destinations/luxor-valley-of-the-kings]]. Segundo ele, o túmulo original do príncipe ainda não foi encontrado. Peter Brand, da Universidade de Memphis, nos Estados Unidos, acha o túmulo pequeno e tosco. Para ele, é possível que o original tenha sido saqueado e os sarcófagos, levados para lá depois.',
    'Os nomes também geram dúvida. Susanna Thomas, do Grande Museu Egípcio, lê em alguns vasos o nome de outro filho de Ramsés II, o príncipe Ramsés. Segundo ela, um dos sarcófagos parece ter sido doado a ele por Khaemwaset. O egiptólogo Mansour Boraik acha provável que seja desse irmão o sarcófago ao lado do da rainha. Para ele, o anúncio saiu antes de uma leitura cuidadosa das inscrições.'],
   ['The acting head of the Council of Antiquities himself, Hisham El-Leithy, said on television that the shaft was reused as a hiding place for coffins, like a famous one in [[Luxor|/destinations/luxor-valley-of-the-kings]]. He says the prince’s original tomb has yet to be found. Peter Brand, of the University of Memphis in the United States, finds the tomb small and crude. He thinks it possible that the original one was robbed and the sarcophagi were moved here later.',
    'The names raise questions too. Susanna Thomas, of the Grand Egyptian Museum, reads on some of the jars the name of another son of Ramses II, Prince Ramses. One of the sarcophagi, she says, seems to have been donated to him by Khaemwaset. The Egyptologist Mansour Boraik thinks the sarcophagus beside the queen’s probably belongs to that brother. In his view, the announcement came before the inscriptions had been read carefully.'],
   ['El propio jefe interino del Consejo de Antigüedades, Hisham El-Leithy, dijo en televisión que el pozo se reutilizó como escondite de ataúdes, como otro famoso en [[Lúxor|/destinations/luxor-valley-of-the-kings]]. Según él, la tumba original del príncipe aún no se ha encontrado. A Peter Brand, de la Universidad de Memphis, en Estados Unidos, la tumba le parece pequeña y tosca. Cree posible que la original fuera saqueada y que los sarcófagos se llevaran allí después.',
    'Los nombres también generan dudas. Susanna Thomas, del Gran Museo Egipcio, lee en algunos vasos el nombre de otro hijo de Ramsés II, el príncipe Ramsés. Según ella, uno de los sarcófagos parece haber sido donado a este por Khaemwaset. El egiptólogo Mansour Boraik cree probable que sea de ese hermano el sarcófago que está junto al de la reina. Para él, el anuncio llegó antes de una lectura cuidadosa de las inscripciones.'],
   ['Le chef par intérim du Conseil des antiquités lui-même, Hisham El-Leithy, a dit à la télévision que le puits avait été réutilisé comme cachette de cercueils, à l’image d’une autre, célèbre, à [[Louxor|/destinations/luxor-valley-of-the-kings]]. Selon lui, la tombe d’origine du prince n’a pas encore été trouvée. Peter Brand, de l’université de Memphis, aux États-Unis, juge la tombe petite et grossière. Il estime possible que l’originale ait été pillée et que les sarcophages aient été déplacés ici plus tard.',
    'Les noms posent aussi question. Susanna Thomas, du Grand Musée égyptien, lit sur certains vases le nom d’un autre fils de Ramsès II, le prince Ramsès. Selon elle, l’un des sarcophages semble lui avoir été offert par Khâemouaset. Pour l’égyptologue Mansour Boraik, le sarcophage voisin de celui de la reine est probablement celui de ce frère. À ses yeux, l’annonce est venue avant une lecture attentive des inscriptions.'])),
 ],
 box=dict(
  h2=L('O que a ciência ainda precisa confirmar', 'What science still has to confirm', 'Lo que la ciencia aún debe confirmar', 'Ce que la science doit encore confirmer'),
  itens=L(
   ['**Corpos.** O governo não disse se há restos mortais dentro dos três sarcófagos. Boraik afirma que os dois da primeira câmara estavam vazios. Ibrahem Badr, conservador da equipe, disse à Scientific American que os sarcófagos seriam abertos na semana seguinte e que nenhuma câmara foi saqueada.',
    '**Donos.** Para a missão, um dos dois sarcófagos do príncipe pode ter sido feito ainda no começo da vida dele. Falta publicar a leitura completa das inscrições dos sarcófagos e dos vasos.',
    '**Lugar.** Falta um estudo que comprove que o poço foi esconderijo, e não o túmulo original.',
    '**Estudo.** Ainda não há artigo revisado por outros cientistas. Para a egiptóloga Monica Hanna, é essa publicação, e não a entrevista coletiva, que dirá quanto vale a descoberta.',
    '**Visita.** O poço está fechado ao público, sem data de abertura. Também não se decidiu se as peças vão para um museu.'],
   ['**Bodies.** The government has not said whether there are remains inside the three sarcophagi. Boraik says the two in the first chamber were empty. Ibrahem Badr, a conservator on the team, told Scientific American that the sarcophagi would be opened the following week and that neither chamber had been looted.',
    '**Owners.** The mission says one of the prince’s two sarcophagi may have been made early in his life. A full reading of the inscriptions on the sarcophagi and jars has yet to be published.',
    '**Place.** No study has yet shown that the shaft was a hiding place rather than the original tomb.',
    '**Study.** There is no peer-reviewed paper yet. For the Egyptologist Monica Hanna, it is that publication, not the press conference, that will show how much the find matters.',
    '**Visits.** The shaft is closed to the public, with no opening date. Nor has it been decided whether the pieces will go to a museum.'],
   ['**Cuerpos.** El Gobierno no ha dicho si hay restos mortales dentro de los tres sarcófagos. Boraik afirma que los dos de la primera cámara estaban vacíos. Ibrahem Badr, conservador del equipo, dijo a Scientific American que los sarcófagos se abrirían la semana siguiente y que ninguna cámara fue saqueada.',
    '**Dueños.** Según la misión, uno de los dos sarcófagos del príncipe pudo hacerse al comienzo de su vida. Falta publicar la lectura completa de las inscripciones de los sarcófagos y de los vasos.',
    '**Lugar.** Falta un estudio que demuestre que el pozo fue un escondite y no la tumba original.',
    '**Estudio.** Aún no hay un artículo revisado por otros científicos. Para la egiptóloga Monica Hanna, es esa publicación, y no la rueda de prensa, la que dirá cuánto vale el hallazgo.',
    '**Visita.** El pozo está cerrado al público, sin fecha de apertura. Tampoco se ha decidido si las piezas irán a un museo.'],
   ['**Corps.** Le gouvernement n’a pas dit s’il y a des restes humains dans les trois sarcophages. Boraik affirme que les deux de la première chambre étaient vides. Ibrahem Badr, restaurateur de l’équipe, a dit à Scientific American que les sarcophages seraient ouverts la semaine suivante et qu’aucune chambre n’avait été pillée.',
    '**Propriétaires.** Selon la mission, l’un des deux sarcophages du prince a pu être fabriqué au début de sa vie. La lecture complète des inscriptions des sarcophages et des vases reste à publier.',
    '**Lieu.** Aucune étude n’a encore montré que le puits était une cachette, et non la tombe d’origine.',
    '**Étude.** Aucun article relu par des pairs n’existe encore. Pour l’égyptologue Monica Hanna, c’est cette publication, et non la conférence de presse, qui dira ce que vaut la découverte.',
    '**Visite.** Le puits est fermé au public, sans date d’ouverture. On n’a pas non plus décidé si les pièces iront dans un musée.'])),

 coord=dict(lat=29.8713, lon=31.2164, rotulo=L('Saqqara', 'Saqqara', 'Saqqara', 'Saqqarah'), nota='Ponto da necrópole, na Pirâmide de Degraus de Djoser. NÃO é o do poço, que está fechado.'),
 linha_do_tempo=[
  (L('c. 1280 a.C.', 'c. 1280 BC', 'c. 1280 a. C.', 'v. 1280 av. J.-C.'), L('Nasce Khaemwaset, quarto filho de Ramsés II.', 'Khaemwaset, fourth son of Ramses II, is born.', 'Nace Khaemwaset, cuarto hijo de Ramsés II.', 'Naissance de Khâemouaset, quatrième fils de Ramsès II.'), 'Live Science; Ahram Online'),
  (L('c. 1225 a.C.', 'c. 1225 BC', 'c. 1225 a. C.', 'v. 1225 av. J.-C.'), L('Ele morre antes do pai. O irmão Merneptah será o faraó seguinte.', 'He dies before his father. His brother Merneptah will be the next pharaoh.', 'Muere antes que su padre. Su hermano Merneptah será el siguiente faraón.', 'Il meurt avant son père. Son frère Mérenptah sera le pharaon suivant.'), 'Live Science; Scientific American'),
  (L('1851', '1851', '1851', '1851'), L('Auguste Mariette acha o Serapeum.', 'Auguste Mariette finds the Serapeum.', 'Auguste Mariette halla el Serapeo.', 'Auguste Mariette retrouve le Sérapéum.'), 'The Past'),
  (L('2020', '2020', '2020', '2020'), L('A equipe egípcia começa a escavar em Tabbet al-Geish.', 'The Egyptian team starts digging at Tabbet al-Geish.', 'El equipo egipcio empieza a excavar en Tabbet al-Geish.', 'L’équipe égyptienne commence à fouiller à Tabbet al-Geish.'), 'Smithsonian Magazine; Youm7'),
  (L('21/12/2026', '21 December 2026', '21/12/2026', '21/12/2026'), L('O governo anuncia o poço e os três sarcófagos.', 'The government announces the shaft and the three sarcophagi.', 'El Gobierno anuncia el pozo y los tres sarcófagos.', 'Le gouvernement annonce le puits et les trois sarcophages.'), 'Ahram Online'),
 ],
 aviso=L('O poço está fechado ao público. Se você for a Saqqara, confirme antes os horários, as áreas abertas e a segurança com as autoridades locais, guias e agências.',
         'The shaft is closed to the public. If you go to Saqqara, first check opening hours, open areas and safety with local authorities, guides and agencies.',
         'El pozo está cerrado al público. Si vas a Saqqara, confirma antes los horarios, las zonas abiertas y la seguridad con las autoridades locales, guías y agencias.',
         'Le puits est fermé au public. Si vous allez à Saqqarah, vérifiez d’abord les horaires, les zones ouvertes et la sécurité auprès des autorités locales, des guides et des agences.'),
 og_alt=ALT_CAPA,
 ultima_checagem='2026-12-28T09:30:00-03:00',
 checagem_nota='28/12/2026, 9h30: buscas em inglês e árabe. Sem notícia da abertura dos sarcófagos, de restos humanos dentro deles, de estudo publicado ou de visita ao poço. O texto continua certo. A abertura estava prevista para esta semana (Ibrahem Badr, Scientific American, 22/12). Um site italiano (Fanpage, citado por outro) diz que o terceiro sarcófago é de granodiorito e continua fechado; não confirmado. A página no ar tem a versão da Conta 1 sobre o sarcófago sob a rampa, mais nova que esta. Próxima busca: 30/12.',
 numeros=[('11 m', L('de profundidade tem o poço', 'the depth of the shaft', 'de profundidad tiene el pozo', 'la profondeur du puits')),
          ('3', L('sarcófagos de granito rosa, em duas câmaras', 'pink granite sarcophagi, in two chambers', 'sarcófagos de granito rosa, en dos cámaras', 'sarcophages de granit rose, dans deux chambres')),
          ('3200', L('anos, mais ou menos, é a idade do conjunto', 'years, roughly, is the age of the group', 'años, más o menos, tiene el conjunto', 'ans environ, l’âge de l’ensemble'))],
 imagens=[
  dict(posicao='capa', arquivo='Khaemwaset Restoration Text on Pyramid of Unas 1.jpg', pagina='https://commons.wikimedia.org/wiki/File:Khaemwaset_Restoration_Text_on_Pyramid_of_Unas_1.jpg', px='4000×3000',
   autor='DominicPerryEgyptPodcast', licenca='CC0 1.0', credito='Foto: DominicPerryEgyptPodcast, CC0, via Wikimedia Commons',
   conferida='Página aberta e foto vista em 24/12/2026. A inscrição fica nesta face, mas quase não se lê no tamanho da tela.',
   legenda=L('A face sul da pirâmide de Unas, em Saqqara, em fevereiro de 2025. É nela que está a inscrição de Khaemwaset. O poço anunciado agora fica mais ao sul.',
             'The south face of the pyramid of Unas at Saqqara in February 2025. This is where Khaemwaset’s inscription stands. The newly announced shaft lies further south.',
             'La cara sur de la pirámide de Unas, en Saqqara, en febrero de 2025. En ella está la inscripción de Khaemwaset. El pozo anunciado ahora está más al sur.',
             'La face sud de la pyramide d’Ounas, à Saqqarah, en février 2025. C’est là que se trouve l’inscription de Khâemouaset. Le puits annoncé aujourd’hui est plus au sud.'),
   alt=ALT_CAPA),
  dict(posicao='secao principe', arquivo='Standing statue of Khaemweset in the British Museum.jpg', pagina='https://commons.wikimedia.org/wiki/File:Standing_statue_of_Khaemweset_in_the_British_Museum.jpg', px='1322×3524 (vertical)',
   autor='Szilas', licenca='CC BY-SA 4.0', credito='Foto: Szilas, CC BY-SA 4.0, via Wikimedia Commons',
   legenda=L('Estátua de Khaemwaset, de cerca de 1260 a.C., no Museu Britânico, em Londres.', 'Statue of Khaemwaset, about 1260 BC, in the British Museum, London.', 'Estatua de Khaemwaset, de hacia 1260 a. C., en el Museo Británico, en Londres.', 'Statue de Khâemouaset, vers 1260 av. J.-C., au British Museum, à Londres.'),
   conferida='Página aberta e foto vista em 24/12/2026. Vertical e estreita.',
   alt=L('Estátua de pedra avermelhada de um homem de pé, de peruca curta e saiote, com o pé esquerdo à frente e um estandarte de cada lado', 'Reddish stone statue of a standing man in a short wig and kilt, left foot forward, with a standard on each side', 'Estatua de piedra rojiza de un hombre de pie, con peluca corta y faldellín, el pie izquierdo adelantado y un estandarte a cada lado', 'Statue de pierre rougeâtre d’un homme debout, perruque courte et pagne, pied gauche en avant, une enseigne de chaque côté')),
  dict(posicao='secao duvidas', arquivo='By ovedc - Serapeum of Saqqara - 04.jpg', pagina='https://commons.wikimedia.org/wiki/File:By_ovedc_-_Serapeum_of_Saqqara_-_04.jpg', px='5312×2988',
   autor='Ovedc', licenca='CC BY-SA 4.0', credito='Foto: Ovedc, CC BY-SA 4.0, via Wikimedia Commons',
   legenda=L('Sarcófago de um touro Ápis no Serapeum de Saqqara, em outubro de 2017. No século 19, chegou-se a pensar que Khaemwaset estivesse enterrado ali.', 'Sarcophagus of an Apis bull in the Serapeum of Saqqara, October 2017. In the 19th century, Khaemwaset was thought to be buried there.', 'Sarcófago de un toro Apis en el Serapeo de Saqqara, en octubre de 2017. En el siglo XIX se llegó a pensar que Khaemwaset estaba enterrado allí.', 'Sarcophage d’un taureau Apis au Sérapéum de Saqqarah, en octobre 2017. Au XIXe siècle, on a cru que Khâemouaset y était enterré.'),
   conferida='Página aberta e foto vista em 24/12/2026.',
   alt=L('Enorme sarcófago de pedra escura numa câmara subterrânea de paredes rústicas, iluminada por luz amarela', 'Huge dark stone sarcophagus in an underground chamber with rough walls, lit by yellow light', 'Enorme sarcófago de piedra oscura en una cámara subterránea de paredes toscas, iluminada con luz amarilla', 'Énorme sarcophage de pierre sombre dans une chambre souterraine aux parois brutes, éclairée d’une lumière jaune')),
 ],
 leia_tambem=[('/destinations/pyramids-of-giza', L('Pirâmides de Gizé', 'Pyramids of Giza', 'Pirámides de Guiza', 'Pyramides de Gizeh')),
              ('/destinations/luxor-valley-of-the-kings', L('Luxor e Vale dos Reis', 'Luxor and the Valley of the Kings', 'Lúxor y el Valle de los Reyes', 'Louxor et la Vallée des Rois')),
              ('/accidental-discoveries/tutankhamun-water-boy', L('Tutancâmon e o menino aguadeiro', 'Tutankhamun and the water boy', 'Tutankamón y el niño aguador', 'Toutânkhamon et le petit porteur d’eau'))],
 fontes=L('Fontes consultadas em 24 de dezembro de 2026: Ahram Online; Associated Press; CBS News; Youm7; Scientific American; Live Science; Smithsonian Magazine; Egyptian Streets; HeritageDaily; The Past; Bab Misr; Archaeology Wiki; Museu Britânico; e Campbell Price, na revista Heritage (2022). Imagens: Wikimedia Commons.',
          'Sources consulted on 24 December 2026: Ahram Online; Associated Press; CBS News; Youm7; Scientific American; Live Science; Smithsonian Magazine; Egyptian Streets; HeritageDaily; The Past; Bab Misr; Archaeology Wiki; British Museum; and Campbell Price in the journal Heritage (2022). Images: Wikimedia Commons.',
          'Fuentes consultadas el 24 de diciembre de 2026: Ahram Online; Associated Press; CBS News; Youm7; Scientific American; Live Science; Smithsonian Magazine; Egyptian Streets; HeritageDaily; The Past; Bab Misr; Archaeology Wiki; Museo Británico; y Campbell Price, en la revista Heritage (2022). Imágenes: Wikimedia Commons.',
          'Sources consultées le 24 décembre 2026 : Ahram Online ; Associated Press ; CBS News ; Youm7 ; Scientific American ; Live Science ; Smithsonian Magazine ; Egyptian Streets ; HeritageDaily ; The Past ; Bab Misr ; Archaeology Wiki ; British Museum ; et Campbell Price, dans la revue Heritage (2022). Images : Wikimedia Commons.'),
 seo_t=L('Saqqara: três sarcófagos e o filho de Ramsés II | WAS', 'Saqqara: three sarcophagi and a son of Ramses II | WAS', 'Saqqara: tres sarcófagos y el hijo de Ramsés II | WAS', 'Saqqarah : trois sarcophages, un fils de Ramsès II | WAS'),
 seo_d=L('Poço de 11 metros em Saqqara tem sarcófagos com os nomes de Khaemwaset e da rainha Isetnofret. O que foi achado e o que falta confirmar.',
         'An 11-metre shaft at Saqqara holds sarcophagi naming Prince Khaemwaset and Queen Isetnofret. What was found, and what is still unconfirmed.',
         'Un pozo de 11 metros en Saqqara guarda sarcófagos con los nombres de Khaemwaset y la reina Isetnofret. Qué se halló y qué falta confirmar.',
         'À Saqqarah, un puits de 11 mètres abrite des sarcophages aux noms de Khâemouaset et d’Isetnofret. Ce qui est trouvé, ce qui reste à confirmer.'),
 nota=dict(  # nota curta para a lista do Plantão, no formato de v1/plantao/notas.json, com link interno para o destaque
  titulo=L('Saqqara: três sarcófagos ligados à família de Ramsés II', 'Saqqara: three sarcophagi linked to the family of Ramses II', 'Saqqara: tres sarcófagos ligados a la familia de Ramsés II', 'Saqqarah : trois sarcophages liés à la famille de Ramsès II'),
  resumo=L(
   ['O Egito anunciou em 21 de dezembro um poço de 11 metros no sul de Saqqara com três sarcófagos de cerca de 3.200 anos. Segundo o governo, um é da rainha Isetnofret I, e dois trazem o nome do filho dela, o príncipe Khaemwaset.',
    'Ele é chamado de “primeiro egiptólogo” por ter mandado gravar inscrições em pirâmides já antigas. Outros especialistas perguntam se todas as peças são dele e se o poço foi túmulo ou esconderijo.'],
   ['On 21 December, Egypt announced an 11-metre shaft in southern Saqqara with three sarcophagi about 3,200 years old. According to the government, one is Queen Isetnofret I’s and two bear the name of her son, Prince Khaemwaset.',
    'He is called the “first Egyptologist” for having inscriptions carved on pyramids that were already ancient. Other experts ask whether every piece is his, and whether the shaft was a tomb or a hiding place.'],
   ['Egipto anunció el 21 de diciembre un pozo de 11 metros en el sur de Saqqara con tres sarcófagos de unos 3.200 años. Según el Gobierno, uno es de la reina Isetnofret I y dos llevan el nombre de su hijo, el príncipe Khaemwaset.',
    'Se le llama “el primer egiptólogo” por haber hecho grabar inscripciones en pirámides ya antiguas. Otros especialistas se preguntan si todas las piezas son suyas y si el pozo fue tumba o escondite.'],
   ['L’Égypte a annoncé le 21 décembre un puits de 11 mètres dans le sud de Saqqarah, avec trois sarcophages vieux d’environ 3 200 ans. Selon le gouvernement, l’un est celui de la reine Isetnofret Ire et deux portent le nom de son fils, le prince Khâemouaset.',
    'On l’appelle le « premier égyptologue » pour avoir fait graver des inscriptions sur des pyramides déjà anciennes. D’autres spécialistes se demandent si toutes les pièces lui appartenaient, et si le puits était une tombe ou une cachette.'])),
 verificacao=[  # não vai para a página
  ('Ahram Online, 22/12/2026 (anúncio)', 'https://english.ahram.org.eg/NewsContent/1/1238/586390/Egypt/Tourism/Egypt-unearths-three-sarcophagi-linked-to-Ramses-I.aspx', 'Três sarcófagos; quinta temporada; câmara lacrada; não diz se há restos humanos'),
  ('Ahram Online, 22/12/2026 (perfil)', 'https://english.ahram.org.eg/News/586449.aspx', 'Quarto filho; Serapeum; monumentos; o que falta saber'),
  ('Al-Ahram, em árabe (comunicado do ministério)', 'https://gate.ahram.org.eg/News/6037516.aspx', 'Vasos canópicos, cornalina, turquesa e faiança'),
  ('Associated Press, na ABC News, 21/12/2026', 'https://abcnews.com/Technology/wireStory/archaeologists-egypt-discover-burial-shaft-linked-son-king-139093329', '11 metros; cerca de dois meses antes; sarcófago e “remains” sob a rampa (não diz “human”); Monica Hanna'),
  ('CBS News, 21/12/2026', 'https://www.cbsnews.com/news/burial-shaft-treasures-king-ramses-ii-son-found-egypt/', 'Conta dois sarcófagos na câmara e outro sob a rampa: pode ser o terceiro, não um quarto'),
  ('Youm7, em árabe, 22/12/2026 (Adel El-Toukhy)', 'https://www.youm7.com/story/2026/12/22/%D8%B1%D8%A6%D9%8A%D8%B3-%D8%A8%D8%B9%D8%AB%D8%A9-%D8%AC%D8%A7%D9%85%D8%B9%D8%A9-%D9%85%D8%B5%D8%B1-%D9%84%D9%84%D8%B9%D9%84%D9%88%D9%85-%D9%8A%D9%83%D8%B4%D9%81-%D9%85%D8%B5%D9%8A%D8%B1-%D8%B9%D8%B1%D8%B6-%D8%AA%D9%88%D8%A7%D8%A8%D9%8A%D8%AA-%D9%85%D9%82%D8%A8%D8%B1%D8%A9/7664824', 'Três sarcófagos de granito rosa; corredor inclinado de uns 4 m; entulho; desde 2020'),
  ('El Balad, em árabe, 21/12/2026', 'https://www.elbalad.news/7227091', 'El-Leithy: poço usado como esconderijo em época tardia'),
  ('Scientific American, no Yahoo, 22/12/2026', 'https://www.yahoo.com/news/science/articles/newly-discovered-burial-shaft-egypt-142700176.html', 'Duas câmaras; conservador Ibrahem Badr; outros especialistas'),
  ('Live Science, no Yahoo, 23/12/2026', 'https://www.yahoo.com/news/science/articles/3-200-old-tomb-egyptian-191732046.html', 'Peter Brand, Susanna Thomas, Nico Staring, Campbell Price'),
  ('Smithsonian Magazine', 'https://www.smithsonianmag.com/smart-news/archaeologists-in-egypt-unearthed-a-3200-year-old-burial-shaft-and-three-sarcophagi-linked-to-the-royal-family-of-ramses-ii-180990106/', 'Escavação desde 2020; visita sem data'),
  ('Egyptian Streets, 24/12/2026', 'https://egyptianstreets.com/2026/12/24/three-sarcophagi-ramses-ii-wife-son-khaemwaset-saqqara/', 'Hipótese do esconderijo, por El-Leithy; entulho; Boraik; diz “human remains” e credita à AP, que só escreveu “remains”'),
  ('Bab Misr, em árabe', 'https://babmsr.com/the-temptation-of-prince-khaemwaset', 'Mansour Boraik: príncipe Ramsés, sarcófagos vazios'),
  ('Archaeology Wiki, 22/12/2026', 'https://www.archaeology.wiki/blog/2026/12/22/burial-crypt-of-the-egyptologist-prince-found-in-saqqara/', 'Descrição das duas câmaras; Mariette e o touro Ápis'),
  ('Campbell Price, Heritage 5(3), 2022 (revisado por pares)', 'https://mdpi.com/2571-9408/5/3/115', 'Inscrições nas pirâmides; crítica ao rótulo de primeiro egiptólogo'),
  ('HeritageDaily, 22/12/2026', 'https://www.heritagedaily.com/2026/12/burial-chamber-linked-to-son-of-ramses-ii-uncovered-at-saqqara/160456', 'Fala em restos humanos sob a rampa, sem dizer quem os identificou'),
  ('Youm7, 21/12/2026, em árabe', 'https://www.youm7.com/story/2026/12/21/%D9%87%D8%B4%D8%A7%D9%85-%D8%A7%D9%84%D9%84%D9%8A%D8%AB%D9%8A-%D9%8A%D9%83%D8%B4%D9%81-%D8%AA%D9%81%D8%A7%D8%B5%D9%8A%D9%84-%D8%A7%D9%84%D9%83%D8%B4%D9%81-%D8%A7%D9%84%D8%A3%D8%AB%D8%B1%D9%8A-%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%AB%D9%86%D8%A7%D8%A6%D9%8A-%D9%81%D9%8A-%D8%B3%D9%82%D8%A7%D8%B1%D8%A9/7664005', 'El-Leithy: o túmulo original do príncipe ainda não foi achado'),
  ('Al-Shorouk, em árabe, 21/12/2026', 'https://www.shorouknews.com/news/view.aspx?cdate=21122026&id=f6750784-9ac6-4544-82c6-daa9eb75d14d', 'El-Leithy, de novo: o túmulo do príncipe ainda não foi achado; o poço é um esconderijo'),
  ('El Balad, em árabe, 23/12/2026', 'https://www.elbalad.news/7228610', 'Fala em restos humanos sob a passagem, a partir da AP; sem resultado sobre múmias nos três sarcófagos'),
  ('The Past, Mariette e o Serapeum', 'https://the-past.com/ancient-egypt/137/the-picture-desk/the-discovery-of-the-serapeum-of-saqqara/', 'Serapeum em 1851'),
  ('Museu Britânico, EA947', 'https://www.britishmuseum.org/collection/object/Y_EA947', 'Descrição e data da estátua'),
 ],
)

def palavras(s): return len(re.sub(r'\[\[([^|]+)\|[^\]]+\]\]', r'\1', s).replace('*', '').split())
def corpo(l): return D['abertura'][l] + [p for s in D['secoes'] for p in [s['h2'][l]] + s['ps'][l]]

if __name__ == '__main__':
    aqui = os.path.dirname(os.path.abspath(__file__)); base = os.path.join(aqui, 'saqqara-khaemwaset')
    json.dump(D, open(base + '.json', 'w'), ensure_ascii=False, indent=1)
    nome = dict(pt='Português', en='English', es='Español', fr='Français')
    o = ['# Destaque da Semana · Saqqara, Khaemwaset e Isetnofret', '', 'Gerado de `destaque_saqqara_khaemwaset.py`. Não editar aqui.', '']
    for l in LG:
        o += ['---', '', '## ' + nome[l], '', D['etiqueta'][l] + ' · ' + D['assunto'][l], '', '# ' + D['titulo'][l], '', '*' + D['linha_fina'][l] + '*', ''] 
        for p in D['abertura'][l]: o += [p, '']
        for s in D['secoes']:
            o += ['### ' + s['h2'][l], '']
            for p in s['ps'][l]: o += [p, '']
        o += ['### ' + D['box']['h2'][l], ''] + ['- ' + i for i in D['box']['itens'][l]] + ['']
        o += ['Números: ' + ' · '.join(a + ' ' + b[l] for a, b in D['numeros']), '', D['fontes'][l], '']
        o += ['Linha do tempo:', ''] + ['- **%s** %s (%s)' % (a[l], b[l], f) for a, b, f in D['linha_do_tempo']] + ['', 'Aviso: ' + D['aviso'][l], '', 'og_alt: ' + D['og_alt'][l], '', 'Leia também: ' + ' · '.join('%s (%s)' % (n[l], u) for u, n in D['leia_tambem']), '']
        o += ['Legendas:'] + [''] + ['- `%s`: %s (%s)' % (i['arquivo'], i['legenda'][l], i['credito']) for i in D['imagens']] + ['']
        o += ['SEO: **%s** (%d) · %s (%d)' % (D['seo_t'][l], len(D['seo_t'][l]), D['seo_d'][l], len(D['seo_d'][l])), '', 'Nota curta: **' + D['nota']['titulo'][l] + '** ' + ' '.join(D['nota']['resumo'][l]), '']
        tot = sum(map(palavras, corpo(l))); bx = sum(map(palavras, D['box']['itens'][l])); nt = sum(map(palavras, D['nota']['resumo'][l]))
        print(l, 'texto', tot, 'box', bx, 'nota', nt, 'seo', len(D['seo_t'][l]), len(D['seo_d'][l]))
        assert len(D['seo_t'][l]) <= 60 and len(D['seo_d'][l]) <= 155 and nt <= 120
    o += ['---', '', 'Última checagem: ' + D['ultima_checagem'] + '. ' + D['checagem_nota'], '', 'Coordenadas: %s, %s. %s' % (D['coord']['lat'], D['coord']['lon'], D['coord']['nota']), '', '## Fontes verificadas (não vão para a página)', ''] + ['- %s: %s — %s' % f for f in D['verificacao']]
    open(base + '.md', 'w').write('\n'.join(o) + '\n')
