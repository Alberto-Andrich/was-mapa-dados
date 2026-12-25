"""Gera eventos.json (35 eventos, 4 línguas) a partir dos textos curtos abaixo e dos parágrafos dos perfis, já lidos por segunda pessoa.
Só datas com dia, mês e ano escritas no próprio perfil (lotes Mariette, W75b e W75c). Uso, na raiz: python3 -B ferramentas/linha-do-tempo-w75c/preparar.py"""
import json, os, re, sys
sys.dont_write_bytecode = True
AQ = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(AQ, '..', 'exploradores'); LG = ('pt', 'en', 'es', 'fr')
def perfil(lote, nome):
    d = os.path.abspath(f'{R}/lote-{lote}'); sys.path.insert(0, d); sys.modules.pop('comum', None)
    g = {'__file__': f'{d}/{nome}.py', '__name__': 'perfil'}; exec(compile(open(f'{d}/{nome}.py', encoding='utf-8').read(), nome, 'exec'), g); sys.path.pop(0); return g['P']
LOTE = {'mariette': 'mariette', **{n: 'w75b' for n in 'goneim herbert hojeda laming odorico wright'.split()}, **{n: 'w75c' for n in 'biruni buck garrod hassanein lauer leao pfeiffer plaisted racovita sikdar tello walikhanov'.split()}}
P = {n: perfil(l, n) for n, l in LOTE.items()}
# arquivo do Commons: (autor, licença), iguais ao crédito do perfil
CR = {'Auguste Mariette photography.jpg': ('Nadar', 'Public domain'), 'By ovedc - Serapeum of Saqqara - 04.jpg': ('Ovedc', 'CC BY-SA 4.0'),
 '62 Meter hoch ist die Stufenpyramide in Sakkara. 05.jpg': ('Holger Uwe Schmitt', 'CC BY-SA 4.0'), 'Khaemwaset Restoration Text on Pyramid of Unas 1.jpg': ('DominicPerryEgyptPodcast', 'CC0'),
 'North Pole, Arctic Ocean, sea ice 04.jpg': ('Lorenz King (Matti&Keti)', 'CC BY-SA 4.0'), 'Sea ice terrain.jpg': ('Harley D. Nygren (NOAA)', 'Public domain'),
 '1500 map by Juan de la Cosa-North up.jpg': ('Juan de la Cosa', 'Public domain'), 'Lascaux painting.jpg': ('Prof saxx', 'CC BY-SA 3.0'),
 'Relatio, Odorico da Pordenone.png': ('TheLonelyPatherr', 'CC BY-SA 4.0'), 'First flight2.jpg': ('John T. Daniels (Library of Congress)', 'Public domain'),
 'Wright Brothers in 1910.jpg': ('Library of Congress', 'Public domain'), 'Varanasi 2010 ghats1.jpg': ('Marcin Białek', 'CC BY-SA 3.0'), 'Registan 01.jpg': ('Bernard Gagnon', 'CC0'),
 'Maina Island, Aitutaki Lagoon, Cook Islands.jpg': ('Patrick Nunn', 'CC BY-SA 4.0'), 'Rock of Gibraltar South View.jpg': ('Joe Vinent', 'CC BY 3.0'), 'Roque Saint-Christophe.jpg': ('Wester', 'CC BY 2.5'),
 'Ourini Arch at sunset, Ennedi, Chad (40598172781).jpg': ('Valerian Guillot', 'CC BY 2.0'), 'Pyramids of Giza and boat pit.jpg': ('kallerna', 'CC BY-SA 3.0'),
 'Fez Medina, Morocco (6343784162).jpg': ('yeowatzup', 'CC BY 2.0'), 'Over borneo.jpg': ('Brendan', 'CC BY-SA 2.0'), 'La Belgica 1898.jpg': ('', 'Public domain'),
 'Cuevas del Drach (35534457390).jpg': ('Sergiy Galyonkin', 'CC BY-SA 2.0'), 'Everest North Face toward Base Camp Tibet Luca Galuzzi 2006.jpg': ('Luca Galuzzi, www.galuzzi.it', 'CC BY-SA 2.5'),
 'Kangchenjunga-from-Gangtok.jpg': ('Johannes Bahrdt', 'CC BY-SA 4.0'), 'Nevado Piramide de Garcilaso desde la laguna Parón.jpg': ('PercyDextre', 'CC BY-SA 4.0'),
 'Líneas de Nazca, Nazca, Perú, 2015-07-29, DD 52.JPG': ('Diego Delso', 'CC BY-SA 4.0'), 'Charyn Canyon, Kazakhstan 02.jpg': ('Bgag', 'CC0'), 'Riding at Song Kol lake.jpg': ('Kondephy', 'CC BY-SA 4.0')}
NOME = {'wright': ['Irmãos Wright', 'Wright brothers', 'Hermanos Wright', 'Frères Wright'], 'leao': ['Leão, o Africano', 'Leo Africanus', 'León el Africano', 'Léon l’Africain'],
 'odorico': ['Odorico de Pordenone', 'Odoric of Pordenone', 'Odorico de Pordenone', 'Odoric de Pordenone']}
nome4 = lambda p: NOME.get(p) or [P[p]['nome']] * 4
F = []
def E(p, d, k, th, imp, foto, secs, x, h, lug=None):
    "secs: 'seção:parágrafos' do perfil que entram no texto longo, depois da frase x"
    q = P[p]; arq = q['creditos'][foto]['arquivo']; alt = (q['foto'], q['foto2'])[foto]['alt']; lx = []
    for i, l in enumerate(LG):
        ps = [x[i]]
        for s in secs.split():
            nome, ns = s.split(':'); sec = next(z for z in q['secoes'] if z['id'] == nome)
            ps += [re.sub(r'\[\[([^|\]]+)\|[^\]]+\]\]', r'\1', sec['ps'][l][int(n)]) for n in ns.split(',')]
        assert not re.search(r'\[\[|\]\]|<|—', ' '.join(ps)), (p, d, l); lx.append('\n\n'.join(ps))
    F.append(dict(id=f'lt-w{len(F) + 1:02d}', d=d, k=k, th=th, imp=imp, x=x, h=h, lx=lx, l=[dict(u='/explorers/' + q['slug'], n=nome4(p))], img=arq, a=CR[arq][0], c=CR[arq][1], alt=[alt[l] for l in LG], lug=lug))
E('mariette', '1821-02-11', 'nasc', 'terras', 1, 0, 'boulogne:0,1',
 ['Nasce Auguste Mariette, em Boulogne-sur-Mer, na França. Achou o Serapeum de Saqqara em 1851 e depois criou, no Egito, o Serviço de Antiguidades e o museu de Bulaq.',
  'Auguste Mariette is born in Boulogne-sur-Mer, France. He found the Serapeum of Saqqara in 1851 and later set up Egypt’s Antiquities Service and the Bulaq museum.',
  'Nace Auguste Mariette, en Boulogne-sur-Mer, Francia. Halló el Serapeo de Saqqara en 1851 y después creó, en Egipto, el Servicio de Antigüedades y el museo de Bulaq.',
  'Naissance d’Auguste Mariette, à Boulogne-sur-Mer, en France. Il trouva le Sérapéum de Saqqarah en 1851, puis créa en Égypte le Service des antiquités et le musée de Boulaq.'],
 ['Nasce Auguste Mariette', 'Auguste Mariette is born', 'Nace Auguste Mariette', 'Naissance d’Auguste Mariette'])
E('mariette', '1858-06-01', 'marco', 'terras', 3, 1, 'bulaq:0,1 trabalhadores:0',
 ['O francês Auguste Mariette assume o novo Serviço de Antiguidades do Egito, nomeado pelo governante Said Paxá.',
  'Frenchman Auguste Mariette takes charge of Egypt’s new Antiquities Service, appointed by the ruler Said Pasha.',
  'El francés Auguste Mariette asume el nuevo Servicio de Antigüedades de Egipto, nombrado por el gobernante Said Pachá.',
  'Le Français Auguste Mariette prend la tête du nouveau Service des antiquités de l’Égypte, nommé par le souverain Saïd Pacha.'],
 ['O Egito ganha um Serviço de Antiguidades', 'Egypt gets an Antiquities Service', 'Egipto crea un Servicio de Antigüedades', 'L’Égypte se dote d’un Service des antiquités'], [31.23, 30.06, 'c'])
E('mariette', '1881-01-18', 'morte', 'terras', 1, 0, 'bulaq:2,4 trabalhadores:2',
 ['Morre Auguste Mariette, no Cairo. O arqueólogo francês criou o museu que deu origem ao atual Museu Egípcio, mas usou trabalho forçado e fechou portas a egiptólogos egípcios.',
  'Auguste Mariette dies in Cairo. The French archaeologist founded the museum that grew into today’s Egyptian Museum, but he used forced labour and shut doors to Egyptian Egyptologists.',
  'Muere Auguste Mariette, en El Cairo. El arqueólogo francés creó el museo que dio origen al actual Museo Egipcio, pero usó trabajo forzado y cerró puertas a egiptólogos egipcios.',
  'Mort d’Auguste Mariette, au Caire. L’archéologue français créa le musée d’où vient l’actuel Musée égyptien, mais il usa du travail forcé et ferma des portes aux égyptologues égyptiens.'],
 ['Morre Auguste Mariette', 'Auguste Mariette dies', 'Muere Auguste Mariette', 'Mort d’Auguste Mariette'])
E('goneim', '1954-06-26', 'descob', 'terras', 3, 0, 'piramide:0,1 vazio:0,1',
 ['O egípcio Zakaria Goneim abre em Saqqara o sarcófago lacrado da pirâmide do faraó Sekhemkhet. Não havia ninguém lá dentro.',
  'Egyptian archaeologist Zakaria Goneim opens the sealed sarcophagus in the pyramid of the pharaoh Sekhemkhet, at Saqqara. There was no one inside.',
  'El egipcio Zakaria Goneim abre en Saqqara el sarcófago sellado de la pirámide del faraón Sejemjet. No había nadie dentro.',
  'L’Égyptien Zakaria Goneim ouvre à Saqqarah le sarcophage scellé de la pyramide du pharaon Sekhemkhet. Il n’y avait personne à l’intérieur.'],
 ['O sarcófago vazio de Sekhemkhet', 'The empty sarcophagus of Sekhemkhet', 'El sarcófago vacío de Sejemjet', 'Le sarcophage vide de Sekhemkhet'], [31.213, 29.866, 'e'])
E('herbert', '1934-10-24', 'nasc', 'polos', 1, 1, 'antartica:0,1',
 ['Nasce Wally Herbert, em York, na Inglaterra. Atravessou o oceano Ártico a pé e com cães, do Alasca a Svalbard, em 1968 e 1969.',
  'Wally Herbert is born in York, England. He crossed the Arctic Ocean on foot and with dogs, from Alaska to Svalbard, in 1968 and 1969.',
  'Nace Wally Herbert, en York, Inglaterra. Cruzó el océano Ártico a pie y con perros, de Alaska a Svalbard, en 1968 y 1969.',
  'Naissance de Wally Herbert, à York, en Angleterre. Il traversa l’océan Arctique à pied et avec des chiens, de l’Alaska au Svalbard, en 1968 et 1969.'],
 ['Nasce Wally Herbert', 'Wally Herbert is born', 'Nace Wally Herbert', 'Naissance de Wally Herbert'])
E('herbert', '1968-02-21', 'exped', 'polos', 3, 1, 'travessia:0,1',
 ['Wally Herbert e três companheiros partem de Point Barrow, no Alasca, com trenós puxados por cães, para atravessar o oceano Ártico inteiro.',
  'Wally Herbert and three companions leave Point Barrow, Alaska, with dog sledges, to cross the whole Arctic Ocean.',
  'Wally Herbert y tres compañeros salen de Point Barrow, en Alaska, con trineos tirados por perros, para cruzar todo el océano Ártico.',
  'Wally Herbert et trois compagnons quittent Point Barrow, en Alaska, avec des traîneaux à chiens, pour traverser tout l’océan Arctique.'],
 ['A travessia do oceano Ártico começa', 'The crossing of the Arctic Ocean begins', 'Empieza la travesía del océano Ártico', 'Début de la traversée de l’océan Arctique'], [-156.5, 71.35, 'e'])
E('herbert', '2007-06-12', 'morte', 'polos', 1, 0, 'travessia:0,1',
 ['Morre Wally Herbert, na Escócia. O britânico passou 16 meses sobre o gelo em movimento para cruzar o oceano Ártico, com um inverno inteiro no escuro.',
  'Wally Herbert dies in Scotland. The Briton spent 16 months on moving ice to cross the Arctic Ocean, with a whole winter in the dark.',
  'Muere Wally Herbert, en Escocia. El británico pasó 16 meses sobre el hielo en movimiento para cruzar el océano Ártico, con un invierno entero a oscuras.',
  'Mort de Wally Herbert, en Écosse. Le Britannique passa 16 mois sur la glace en mouvement pour traverser l’océan Arctique, avec un hiver entier dans le noir.'],
 ['Morre Wally Herbert', 'Wally Herbert dies', 'Muere Wally Herbert', 'Mort de Wally Herbert'])
E('hojeda', '1499-08-24', 'exped', 'oceanos', 3, 0, 'viagem-1499:0,1,2',
 ['O capitão espanhol Alonso de Hojeda chega à entrada do lago de Maracaibo, na atual Venezuela, com Américo Vespúcio na viagem. Na volta, a expedição levou à força mais de 200 pessoas.',
  'Spanish captain Alonso de Hojeda reaches the mouth of Lake Maracaibo, in today’s Venezuela, on a voyage with Amerigo Vespucci. On the way back the expedition took more than 200 people by force.',
  'El capitán español Alonso de Hojeda llega a la entrada del lago de Maracaibo, en la actual Venezuela, en un viaje con Américo Vespucio. A la vuelta, la expedición se llevó por la fuerza a más de 200 personas.',
  'Le capitaine espagnol Alonso de Hojeda atteint l’entrée du lac de Maracaibo, dans l’actuel Venezuela, lors d’un voyage avec Amerigo Vespucci. Au retour, l’expédition emmena de force plus de 200 personnes.'],
 ['Hojeda chega ao lago de Maracaibo', 'Hojeda reaches Lake Maracaibo', 'Hojeda llega al lago de Maracaibo', 'Hojeda atteint le lac de Maracaibo'], [-71.6, 10.95, 'a'])
E('laming', '1917-10-22', 'nasc', 'terras', 1, 1, 'lascaux:0,1,2',
 ['Nasce Annette Laming-Emperaire, em Petrogrado, na Rússia. A arqueóloga francesa mudou a leitura da arte de Lascaux e dirigiu a missão que achou Luzia, em Minas Gerais.',
  'Annette Laming-Emperaire is born in Petrograd, Russia. The French archaeologist changed how the art of Lascaux is read and led the mission that found Luzia, in Minas Gerais, Brazil.',
  'Nace Annette Laming-Emperaire, en Petrogrado, Rusia. La arqueóloga francesa cambió la lectura del arte de Lascaux y dirigió la misión que halló a Luzia, en Minas Gerais, Brasil.',
  'Naissance d’Annette Laming-Emperaire, à Petrograd, en Russie. L’archéologue française changea la lecture de l’art de Lascaux et dirigea la mission qui trouva Luzia, dans le Minas Gerais, au Brésil.'],
 ['Nasce Annette Laming-Emperaire', 'Annette Laming-Emperaire is born', 'Nace Annette Laming-Emperaire', 'Naissance d’Annette Laming-Emperaire'])
E('odorico', '1331-01-14', 'morte', 'terras', 1, 0, 'ida:0 relato:0,1',
 ['Morre Odorico de Pordenone, em Udine, na Itália. O frade franciscano foi à China por mar, voltou por terra e ditou um relato copiado em toda a Europa.',
  'Odoric of Pordenone dies in Udine, Italy. The Franciscan friar went to China by sea, came back overland and dictated an account that was copied all over Europe.',
  'Muere Odorico de Pordenone, en Údine, Italia. El fraile franciscano fue a China por mar, volvió por tierra y dictó un relato copiado en toda Europa.',
  'Mort d’Odoric de Pordenone, à Udine, en Italie. Le frère franciscain alla en Chine par mer, revint par terre et dicta un récit copié dans toute l’Europe.'],
 ['Morre Odorico de Pordenone', 'Odoric of Pordenone dies', 'Muere Odorico de Pordenone', 'Mort d’Odoric de Pordenone'])
E('wright', '1867-04-16', 'nasc', 'ceu', 1, 1, 'oficina:0,1',
 ['Nasce Wilbur Wright, perto de Millville, em Indiana, nos Estados Unidos. Com o irmão Orville, fez os voos com motor de 1903 em Kitty Hawk.',
  'Wilbur Wright is born near Millville, Indiana, in the United States. With his brother Orville he made the powered flights of 1903 at Kitty Hawk.',
  'Nace Wilbur Wright, cerca de Millville, Indiana, en Estados Unidos. Con su hermano Orville hizo los vuelos con motor de 1903 en Kitty Hawk.',
  'Naissance de Wilbur Wright, près de Millville, dans l’Indiana, aux États-Unis. Avec son frère Orville, il fit les vols à moteur de 1903 à Kitty Hawk.'],
 ['Nasce Wilbur Wright', 'Wilbur Wright is born', 'Nace Wilbur Wright', 'Naissance de Wilbur Wright'])
E('wright', '1871-08-19', 'nasc', 'ceu', 1, 1, 'oficina:0,2 kitty-hawk:1',
 ['Nasce Orville Wright, em Dayton, Ohio, nos Estados Unidos. Era ele quem estava no comando do Flyer no primeiro voo de 17 de dezembro de 1903.',
  'Orville Wright is born in Dayton, Ohio, in the United States. He was at the controls of the Flyer on the first flight of 17 December 1903.',
  'Nace Orville Wright, en Dayton, Ohio, en Estados Unidos. Era él quien estaba a los mandos del Flyer en el primer vuelo del 17 de diciembre de 1903.',
  'Naissance d’Orville Wright, à Dayton, dans l’Ohio, aux États-Unis. C’est lui qui était aux commandes du Flyer lors du premier vol du 17 décembre 1903.'],
 ['Nasce Orville Wright', 'Orville Wright is born', 'Nace Orville Wright', 'Naissance d’Orville Wright'])
E('wright', '1912-05-30', 'morte', 'ceu', 1, 1, 'segredo:0,1,2',
 ['Morre Wilbur Wright, em Dayton, de febre tifoide, aos 45 anos. Quatro anos antes, em Le Mans, na França, tinha mostrado ao público que o avião dos irmãos voava.',
  'Wilbur Wright dies in Dayton of typhoid fever, aged 45. Four years earlier, at Le Mans, France, he had shown the public that the brothers’ aeroplane could fly.',
  'Muere Wilbur Wright, en Dayton, de fiebre tifoidea, a los 45 años. Cuatro años antes, en Le Mans, Francia, había mostrado al público que el avión de los hermanos volaba.',
  'Mort de Wilbur Wright, à Dayton, de la fièvre typhoïde, à 45 ans. Quatre ans plus tôt, au Mans, il avait montré au public que l’avion des deux frères volait.'],
 ['Morre Wilbur Wright', 'Wilbur Wright dies', 'Muere Wilbur Wright', 'Mort de Wilbur Wright'])
E('biruni', '0997-05-24', 'descob', 'ciencia', 3, 1, 'corasmia:1,0',
 ['Al-Biruni, em Kath, e Abu al-Wafa, em Bagdá, observam o mesmo eclipse da lua. A diferença de hora mostrou quanto uma cidade ficava a leste da outra.',
  'Al-Biruni, in Kath, and Abu al-Wafa, in Baghdad, observe the same eclipse of the moon. The difference in time showed how far east one city lay from the other.',
  'Al-Biruni, en Kath, y Abu al-Wafa, en Bagdad, observan el mismo eclipse de luna. La diferencia de hora mostró cuánto quedaba una ciudad al este de la otra.',
  'Al-Biruni, à Kath, et Abu al-Wafa, à Bagdad, observent la même éclipse de lune. La différence d’heure montra de combien une ville se trouvait à l’est de l’autre.'],
 ['Um eclipse mede a distância entre duas cidades', 'An eclipse measures the gap between two cities', 'Un eclipse mide la distancia entre dos ciudades', 'Une éclipse mesure l’écart entre deux villes'], [60.75, 41.69, 'c'])
E('buck', '1951-12-01', 'morte', 'oceanos', 1, 0, 'dois:0,1 ilhas:0,1',
 ['Morre Te Rangi Hīroa (Peter Buck), em Honolulu, no Havaí. O médico maori percorreu a Polinésia ilha por ilha para contar como seus antepassados povoaram o Pacífico.',
  'Te Rangi Hīroa (Peter Buck) dies in Honolulu, Hawaii. The Māori doctor went through Polynesia island by island to tell how his ancestors peopled the Pacific.',
  'Muere Te Rangi Hīroa (Peter Buck), en Honolulu, Hawái. El médico maorí recorrió la Polinesia isla por isla para contar cómo sus antepasados poblaron el Pacífico.',
  'Mort de Te Rangi Hīroa (Peter Buck), à Honolulu, à Hawaï. Le médecin maori parcourut la Polynésie île par île pour raconter comment ses ancêtres peuplèrent le Pacifique.'],
 ['Morre Te Rangi Hīroa', 'Te Rangi Hīroa dies', 'Muere Te Rangi Hīroa', 'Mort de Te Rangi Hīroa'])
E('garrod', '1892-05-05', 'nasc', 'terras', 1, 0, 'irmaos:0,1',
 ['Nasce Dorothy Garrod, em Londres. A arqueóloga inglesa escavou cavernas em Gibraltar, no Curdistão e no monte Carmelo, quase sempre com equipes de mulheres.',
  'Dorothy Garrod is born in London. The English archaeologist dug caves in Gibraltar, Kurdistan and Mount Carmel, almost always with teams of women.',
  'Nace Dorothy Garrod, en Londres. La arqueóloga inglesa excavó cuevas en Gibraltar, el Kurdistán y el monte Carmelo, casi siempre con equipos de mujeres.',
  'Naissance de Dorothy Garrod, à Londres. L’archéologue anglaise fouilla des grottes à Gibraltar, au Kurdistan et au mont Carmel, presque toujours avec des équipes de femmes.'],
 ['Nasce Dorothy Garrod', 'Dorothy Garrod is born', 'Nace Dorothy Garrod', 'Naissance de Dorothy Garrod'])
E('garrod', '1968-12-18', 'morte', 'terras', 1, 1, 'carmelo:0 cadeira:0,1',
 ['Morre Dorothy Garrod, em Cambridge. Em 1939, a arqueóloga tinha se tornado a primeira mulher professora titular daquela universidade.',
  'Dorothy Garrod dies in Cambridge. In 1939 the archaeologist had become the first woman to hold a chair at that university.',
  'Muere Dorothy Garrod, en Cambridge. En 1939, la arqueóloga se había convertido en la primera catedrática de esa universidad.',
  'Mort de Dorothy Garrod, à Cambridge. En 1939, l’archéologue était devenue la première femme professeure titulaire de cette université.'],
 ['Morre Dorothy Garrod', 'Dorothy Garrod dies', 'Muere Dorothy Garrod', 'Mort de Dorothy Garrod'])
E('hassanein', '1889-10-31', 'nasc', 'terras', 1, 1, 'kufra:0,1',
 ['Nasce Ahmed Hassanein, em Gizé, no Egito. Diplomata e esgrimista, atravessou o deserto da Líbia em 1923, por cerca de 3.500 quilômetros.',
  'Ahmed Hassanein is born in Giza, Egypt. A diplomat and fencer, he crossed the Libyan Desert in 1923, some 3,500 kilometres.',
  'Nace Ahmed Hassanein, en Guiza, Egipto. Diplomático y esgrimista, cruzó el desierto de Libia en 1923, unos 3.500 kilómetros.',
  'Naissance d’Ahmed Hassanein, à Gizeh, en Égypte. Diplomate et escrimeur, il traversa le désert de Libye en 1923, sur environ 3 500 kilomètres.'],
 ['Nasce Ahmed Hassanein', 'Ahmed Hassanein is born', 'Nace Ahmed Hassanein', 'Naissance d’Ahmed Hassanein'])
E('hassanein', '1923-04-23', 'exped', 'terras', 3, 0, 'uweinat:0,1 caravana:0',
 ['A caravana do egípcio Ahmed Hassanein avista Arkenu, montanha que faltava nos mapas do deserto da Líbia, onde o povo goran já vivia.',
  'The caravan of the Egyptian Ahmed Hassanein sights Arkenu, a mountain missing from the maps of the Libyan Desert, where the Goran people already lived.',
  'La caravana del egipcio Ahmed Hassanein avista Arkenu, montaña que faltaba en los mapas del desierto de Libia, donde ya vivía el pueblo goran.',
  'La caravane de l’Égyptien Ahmed Hassanein aperçoit Arkenou, montagne absente des cartes du désert de Libye, où vivait déjà le peuple goran.'],
 ['Arkenu entra no mapa', 'Arkenu enters the map', 'Arkenu entra en el mapa', 'Arkenou entre sur la carte'])
E('hassanein', '1946-02-19', 'morte', 'terras', 1, 0, 'caravana:0,1 sul:1',
 ['Morre Ahmed Hassanein, no Cairo. O explorador egípcio corrigiu a posição do oásis de Kufra e mostrou ao mundo gravuras de girafas em pleno Saara.',
  'Ahmed Hassanein dies in Cairo. The Egyptian explorer corrected the position of the Kufra oasis and showed the world carvings of giraffes in the middle of the Sahara.',
  'Muere Ahmed Hassanein, en El Cairo. El explorador egipcio corrigió la posición del oasis de Kufra y mostró al mundo grabados de jirafas en pleno Sahara.',
  'Mort d’Ahmed Hassanein, au Caire. L’explorateur égyptien corrigea la position de l’oasis de Koufra et montra au monde des girafes gravées en plein Sahara.'],
 ['Morre Ahmed Hassanein', 'Ahmed Hassanein dies', 'Muere Ahmed Hassanein', 'Mort d’Ahmed Hassanein'])
E('lauer', '1902-05-07', 'nasc', 'terras', 1, 0, 'chegada:0,1',
 ['Nasce Jean-Philippe Lauer, em Paris. O arquiteto foi ao Egito por oito meses, em 1926, e ficou ligado a Saqqara por 75 anos.',
  'Jean-Philippe Lauer is born in Paris. The architect went to Egypt for eight months in 1926 and stayed tied to Saqqara for 75 years.',
  'Nace Jean-Philippe Lauer, en París. El arquitecto fue a Egipto por ocho meses, en 1926, y siguió ligado a Saqqara durante 75 años.',
  'Naissance de Jean-Philippe Lauer, à Paris. L’architecte partit en Égypte pour huit mois en 1926 et resta lié à Saqqarah pendant 75 ans.'],
 ['Nasce Jean-Philippe Lauer', 'Jean-Philippe Lauer is born', 'Nace Jean-Philippe Lauer', 'Naissance de Jean-Philippe Lauer'])
E('lauer', '2001-05-15', 'morte', 'terras', 1, 0, 'pedras:0,1',
 ['Morre Jean-Philippe Lauer, em Paris, aos 99 anos. Pedra por pedra, ajudou a remontar o conjunto da pirâmide de degraus de Djoser, em Saqqara.',
  'Jean-Philippe Lauer dies in Paris, aged 99. Stone by stone, he helped to put back together the Step Pyramid complex of Djoser, at Saqqara.',
  'Muere Jean-Philippe Lauer, en París, a los 99 años. Piedra a piedra, ayudó a recomponer el conjunto de la pirámide escalonada de Zoser, en Saqqara.',
  'Mort de Jean-Philippe Lauer, à Paris, à 99 ans. Pierre par pierre, il aida à remonter l’ensemble de la pyramide à degrés de Djéser, à Saqqarah.'],
 ['Morre Jean-Philippe Lauer', 'Jean-Philippe Lauer dies', 'Muere Jean-Philippe Lauer', 'Mort de Jean-Philippe Lauer'])
E('leao', '1526-03-10', 'marco', 'terras', 3, 0, 'livro:0,1 roma:0',
 ['Em Roma, Leão, o Africano termina a Cosmografia e geografia da África, que por séculos foi a principal janela da Europa para o continente.',
  'In Rome, Leo Africanus finishes his Cosmography and geography of Africa, for centuries Europe’s main window on the continent.',
  'En Roma, León el Africano termina la Cosmografía y geografía de África, que durante siglos fue la principal ventana de Europa al continente.',
  'À Rome, Léon l’Africain achève sa Cosmographie et géographie de l’Afrique, pendant des siècles la grande fenêtre de l’Europe sur le continent.'],
 ['O livro de Leão, o Africano', 'The book of Leo Africanus', 'El libro de León el Africano', 'Le livre de Léon l’Africain'], [12.5, 41.9, 'c'])
E('pfeiffer', '1797-10-14', 'nasc', 'terras', 1, 0, 'viena:0,1',
 ['Nasce Ida Pfeiffer, em Viena. Começou a viajar aos 44 anos, com pouco dinheiro e sem companhia, e deu duas voltas ao mundo.',
  'Ida Pfeiffer is born in Vienna. She began to travel at 44, with little money and no companion, and went round the world twice.',
  'Nace Ida Pfeiffer, en Viena. Empezó a viajar a los 44 años, con poco dinero y sin compañía, y dio dos vueltas al mundo.',
  'Naissance d’Ida Pfeiffer, à Vienne. Elle commença à voyager à 44 ans, avec peu d’argent et sans compagnon, et fit deux fois le tour du monde.'],
 ['Nasce Ida Pfeiffer', 'Ida Pfeiffer is born', 'Nace Ida Pfeiffer', 'Naissance d’Ida Pfeiffer'])
E('plaisted', '1968-04-19', 'exped', 'polos', 3, 0, 'travessia:0,1 prova:0',
 ['Ralph Plaisted e três companheiros chegam ao Polo Norte de moto de neve. É a primeira chegada por cima do gelo confirmada por gente de fora.',
  'Ralph Plaisted and three companions reach the North Pole by snowmobile. It is the first arrival over the ice confirmed by outsiders.',
  'Ralph Plaisted y tres compañeros llegan al Polo Norte en moto de nieve. Es la primera llegada sobre el hielo confirmada por gente de fuera.',
  'Ralph Plaisted et trois compagnons atteignent le pôle Nord en motoneige. C’est la première arrivée par la glace confirmée par des tiers.'],
 ['De moto de neve ao Polo Norte', 'By snowmobile to the North Pole', 'En moto de nieve al Polo Norte', 'En motoneige jusqu’au pôle Nord'])
E('plaisted', '2008-09-08', 'morte', 'polos', 1, 1, 'desafio:0,1',
 ['Morre Ralph Plaisted, em Wyoming, Minnesota. O vendedor de seguros liderou, em 1968, a primeira chegada confirmada ao Polo Norte por cima do gelo.',
  'Ralph Plaisted dies in Wyoming, Minnesota. In 1968 the insurance salesman led the first confirmed arrival at the North Pole over the ice.',
  'Muere Ralph Plaisted, en Wyoming, Minnesota. El vendedor de seguros encabezó, en 1968, la primera llegada confirmada al Polo Norte sobre el hielo.',
  'Mort de Ralph Plaisted, à Wyoming, dans le Minnesota. Cet assureur mena, en 1968, la première arrivée confirmée au pôle Nord par la glace.'],
 ['Morre Ralph Plaisted', 'Ralph Plaisted dies', 'Muere Ralph Plaisted', 'Mort de Ralph Plaisted'])
E('racovita', '1920-04-26', 'marco', 'ciencia', 3, 1, 'cluj:0 grutas:0,1',
 ['O rei da Romênia assina a lei que cria, em Cluj, o primeiro instituto de espeleologia do mundo, dirigido por Emil Racoviță.',
  'The king of Romania signs the law creating, in Cluj, the world’s first institute of speleology, headed by Emil Racoviță.',
  'El rey de Rumanía firma la ley que crea, en Cluj, el primer instituto de espeleología del mundo, dirigido por Emil Racoviță.',
  'Le roi de Roumanie signe la loi qui crée, à Cluj, le premier institut de spéléologie du monde, dirigé par Emil Racoviță.'],
 ['O primeiro instituto só para cavernas', 'The first institute just for caves', 'El primer instituto solo para cuevas', 'Le premier institut consacré aux grottes'], [23.6, 46.77, 'c'])
E('racovita', '1947-11-19', 'morte', 'terras', 1, 0, 'cluj:0,1',
 ['Morre Emil Racoviță, em Cluj, na Romênia. O biólogo passou um inverno preso no gelo da Antártida com o Belgica e depois criou a ciência da vida nas cavernas.',
  'Emil Racoviță dies in Cluj, Romania. The biologist spent a winter trapped in Antarctic ice on the Belgica and later founded the science of life in caves.',
  'Muere Emil Racoviță, en Cluj, Rumanía. El biólogo pasó un invierno atrapado en el hielo de la Antártida con el Belgica y después creó la ciencia de la vida en las cuevas.',
  'Mort d’Emil Racoviță, à Cluj, en Roumanie. Le biologiste passa un hiver pris dans les glaces de l’Antarctique avec la Belgica, puis fonda la science de la vie dans les grottes.'],
 ['Morre Emil Racoviță', 'Emil Racoviță dies', 'Muere Emil Racoviță', 'Mort d’Emil Racoviță'])
E('sikdar', '1813-10-05', 'nasc', 'montanhas', 1, 1, 'menino:0,1',
 ['Nasce Radhanath Sikdar, em Calcutá. O matemático bengali chefiou os calculistas do grande levantamento da Índia, que mediu o Everest.',
  'Radhanath Sikdar is born in Calcutta. The Bengali mathematician headed the human computers of the great survey of India, which measured Everest.',
  'Nace Radhanath Sikdar, en Calcuta. El matemático bengalí dirigió a los calculistas del gran levantamiento de la India, que midió el Everest.',
  'Naissance de Radhanath Sikdar, à Calcutta. Le mathématicien bengali dirigea les calculateurs du grand relevé de l’Inde, qui mesura l’Everest.'],
 ['Nasce Radhanath Sikdar', 'Radhanath Sikdar is born', 'Nace Radhanath Sikdar', 'Naissance de Radhanath Sikdar'])
E('sikdar', '1870-05-17', 'morte', 'montanhas', 1, 0, 'pico:0,1 debate:0,1',
 ['Morre Radhanath Sikdar, em Chandernagor, perto de Calcutá. A tradição diz que foi ele quem descobriu que o Everest é a maior montanha do mundo; historiadores discutem essa parte.',
  'Radhanath Sikdar dies in Chandernagore, near Calcutta. Tradition says it was he who found that Everest is the highest mountain in the world; historians argue over that part.',
  'Muere Radhanath Sikdar, en Chandernagor, cerca de Calcuta. La tradición dice que fue él quien descubrió que el Everest es la montaña más alta del mundo; los historiadores discuten esa parte.',
  'Mort de Radhanath Sikdar, à Chandernagor, près de Calcutta. La tradition dit que c’est lui qui découvrit que l’Everest est la plus haute montagne du monde ; les historiens en débattent.'],
 ['Morre Radhanath Sikdar', 'Radhanath Sikdar dies', 'Muere Radhanath Sikdar', 'Mort de Radhanath Sikdar'])
E('tello', '1880-04-11', 'nasc', 'terras', 1, 0, 'huarochiri:0,1',
 ['Nasce Julio C. Tello, em Huarochirí, no Peru. Filho de camponeses falantes de quéchua, chegou a Harvard e voltou para estudar as antigas culturas dos Andes.',
  'Julio C. Tello is born in Huarochirí, Peru. The son of Quechua-speaking farmers, he reached Harvard and returned to study the ancient cultures of the Andes.',
  'Nace Julio C. Tello, en Huarochirí, Perú. Hijo de campesinos hablantes de quechua, llegó a Harvard y volvió para estudiar las antiguas culturas de los Andes.',
  'Naissance de Julio C. Tello, à Huarochirí, au Pérou. Fils de paysans parlant quechua, il arriva à Harvard et revint étudier les anciennes cultures des Andes.'],
 ['Nasce Julio C. Tello', 'Julio C. Tello is born', 'Nace Julio C. Tello', 'Naissance de Julio C. Tello'])
E('tello', '1927-10-25', 'descob', 'terras', 3, 1, 'paracas:0,1',
 ['A equipe de Julio C. Tello acha em Paracas, no Peru, o primeiro dos 429 fardos funerários de Wari Kayán, com mantos de cerca de dois mil anos.',
  'Julio C. Tello’s team finds at Paracas, Peru, the first of the 429 funerary bundles of Wari Kayán, with mantles about two thousand years old.',
  'El equipo de Julio C. Tello halla en Paracas, Perú, el primero de los 429 fardos funerarios de Wari Kayán, con mantos de unos dos mil años.',
  'L’équipe de Julio C. Tello trouve à Paracas, au Pérou, le premier des 429 ballots funéraires de Wari Kayán, avec des manteaux d’environ deux mille ans.'],
 ['Os mantos de Paracas saem da areia', 'The Paracas mantles come out of the sand', 'Los mantos de Paracas salen de la arena', 'Les manteaux de Paracas sortent du sable'], [-76.27, -13.85, 'a'])
E('tello', '1947-06-03', 'morte', 'terras', 1, 0, 'politica:0,1',
 ['Morre Julio C. Tello, em Lima. O arqueólogo indígena defendeu que as grandes culturas do Peru nasceram nos próprios Andes.',
  'Julio C. Tello dies in Lima. The Indigenous archaeologist argued that Peru’s great cultures were born in the Andes themselves.',
  'Muere Julio C. Tello, en Lima. El arqueólogo indígena defendió que las grandes culturas del Perú nacieron en los propios Andes.',
  'Mort de Julio C. Tello, à Lima. L’archéologue autochtone défendit l’idée que les grandes cultures du Pérou étaient nées dans les Andes mêmes.'],
 ['Morre Julio C. Tello', 'Julio C. Tello dies', 'Muere Julio C. Tello', 'Mort de Julio C. Tello'])
E('walikhanov', '1858-06-28', 'exped', 'terras', 3, 0, 'kashgar:0,1',
 ['O cazaque Shoqan Walikhanov parte disfarçado de mercador, numa caravana, para Kashgar, cidade fechada a estrangeiros.',
  'The Kazakh Shoqan Walikhanov sets out with a caravan, disguised as a merchant, for Kashgar, a city closed to foreigners.',
  'El kazajo Shoqan Walikhanov parte disfrazado de mercader, en una caravana, hacia Kasgar, ciudad cerrada a los extranjeros.',
  'Le Kazakh Shoqan Walikhanov part avec une caravane, déguisé en marchand, pour Kachgar, ville fermée aux étrangers.'],
 ['Disfarçado, rumo a Kashgar', 'In disguise, towards Kashgar', 'Disfrazado, rumbo a Kasgar', 'Déguisé, en route pour Kachgar'])
E('walikhanov', '1865-04-10', 'morte', 'terras', 1, 1, 'ruptura:0,1',
 ['Morre Shoqan Walikhanov, aos 29 anos, na região de Altyn-Emel, no atual Cazaquistão. Foi o primeiro a pôr no papel trechos do Manas, o grande poema dos quirguizes.',
  'Shoqan Walikhanov dies aged 29 in the Altyn-Emel area, in today’s Kazakhstan. He was the first to put on paper parts of Manas, the great poem of the Kyrgyz.',
  'Muere Shoqan Walikhanov, a los 29 años, en la zona de Altyn-Emel, en el actual Kazajistán. Fue el primero en poner por escrito partes del Manas, el gran poema de los kirguises.',
  'Mort de Shoqan Walikhanov, à 29 ans, dans la région d’Altyn-Emel, dans l’actuel Kazakhstan. Il fut le premier à mettre par écrit des passages du Manas, le grand poème des Kirghizes.'],
 ['Morre Shoqan Walikhanov', 'Shoqan Walikhanov dies', 'Muere Shoqan Walikhanov', 'Mort de Shoqan Walikhanov'])
# fatos que já existem: só entra o link do perfil novo. onde: (id na Linha do tempo, 'MM-DD ano' no Neste dia ou None)
N = lambda p: dict(u='/explorers/' + P[p]['slug'], n=nome4(p))
O = perfil('w75b', 'ootah'); NO = dict(u='/explorers/' + O['slug'], n=['Ootah, Egingwah, Seegloo e Ooqueah', 'Ootah, Egingwah, Seegloo and Ooqueah', 'Ootah, Egingwah, Seegloo y Ooqueah', 'Ootah, Egingwah, Seegloo et Ooqueah'])
LIGAR = [dict(lt='n59', nd='01-30 1948', tem='Orville Wright', l=N('wright')), dict(lt='n707', nd='12-17 1903', tem='Orville e Wilbur', l=N('wright')), dict(lt='n193', nd='04-06 1969', tem='Wally Herbert', l=N('herbert')),
 dict(lt='n192', nd='04-06 1909', tem='Peary', l=NO), dict(lt='n642', nd='11-15 1868', tem='Racoviță', l=N('racovita')), dict(lt='n605', nd='10-27 1858', tem='Ida Pfeiffer', l=N('pfeiffer')),
 dict(lt='n358', nd=None, tem='Ojeda', l=N('hojeda')), dict(lt='n116', nd=None, tem='Ojeda', l=N('hojeda')), dict(lt='n372', nd=None, tem='Sikdar', l=N('sikdar'))]
json.dump(dict(v=1, feito='2026-12-24', eventos=F, ligar=LIGAR), open(AQ + '/eventos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open(AQ + '/fotos-commons.txt', 'w', encoding='utf-8').write('\n'.join(sorted({f['img'].replace(' ', '_') for f in F})) + '\n')
print(len(F), 'eventos;', len(LIGAR), 'fatos para ligar;', len({f['img'] for f in F}), 'fotos')
