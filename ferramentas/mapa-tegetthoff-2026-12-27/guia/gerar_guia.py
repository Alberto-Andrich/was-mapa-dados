"""Guia "Terra de Francisco José" (franz-josef-land): rota da descoberta, 1872-1874, no mapa pequeno.
Faz mini-mapa-destinos-v91.js (= v90 + só este mapa) e a fila destinos-russia-norte-5.json.
Uso: python3 -B gerar_guia.py [pasta de saída do .js] [arquivo da fila]
Sem argumentos escreve em v1/mini/ e em ferramentas/cms/fila/. Não escreve por cima de arquivo que já existe."""
import base64, hashlib, json, os, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..') + '/'
FILA = R + 'ferramentas/cms/fila/destinos-russia-norte-%d.json'
SAI = (sys.argv[1] if len(sys.argv) > 1 else R + 'v1/mini').rstrip('/') + '/mini-mapa-destinos-v91.js'
SAIF = sys.argv[2] if len(sys.argv) > 2 else FILA % 5
SLUG = 'franz-josef-land'; LG = ('pt', 'en', 'es', 'fr')
T = lambda *v: dict(zip(LG, v[:3] + (fr(v[3]),)))
fr = lambda x: tuple(map(fr, x)) if isinstance(x, tuple) else x.replace(' :', '\u00a0:')  # espaço que não quebra antes de dois-pontos, como no CMS
J = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':'))

# ---------- geometria: a mesma do Mapa da aventura e do globo, v1/mapa-rotas-v3.json, sem mudar nenhum ponto ----------
RT = {r['id']: r for r in json.load(open(R + 'v1/mapa-rotas-v3.json'))['rotas'] if r['id'].startswith('payer-')}
v = [list(p) for p in RT['payer-tegetthoff']['pts']]; n1, n2, n3 = [q[1] for q in RT['payer-tegetthoff']['pc']]; assert n1 + n2 + n3 == len(v)
ida, deriva, volta = v[:n1], v[n1:n1 + n2], v[n1 + n2:]; treno = [list(p) for p in RT['payer-treno']['pts']]
PRESO, NAVIO, RESGATE = [62.5, 76.4], [58.9, 79.85], [52.6, 73.3]
assert ida[-1] == deriva[0] == PRESO and deriva[-1] == volta[0] == NAVIO and NAVIO in treno and RESGATE in volta  # sem buraco entre os trechos

APR = T('Traçado aproximado.', 'Approximate route.', 'Trazado aproximado.', 'Tracé approximatif.')
def lin(n, lg, c, t, p, d): return {'n': n, 'lg': lg, 'c': c, 't': t, 'p': p, 'cru': 1, 'd': {l: d[l] + ' ' + APR[l] for l in LG}}
LIN = [
 lin(T('Navio, de Tromsø ao gelo (julho e agosto de 1872)', 'Ship, from Tromsø to the ice (July and August 1872)', 'Barco, de Tromsø al hielo (julio y agosto de 1872)', 'Navire, de Tromsø aux glaces (juillet et août 1872)'),
  T('De Tromsø ao gelo, 1872', 'Tromsø to the ice, 1872', 'De Tromsø al hielo, 1872', 'De Tromsø aux glaces, 1872'), '#ffd23f', 'line', ida,
  T('O navio austro-húngaro Tegetthoff saiu de Tromsø em julho de 1872 com 24 homens, chefiado por Karl Weyprecht e Julius Payer. Procurava a Passagem Nordeste. Em agosto, o gelo o prendeu ao norte de Nova Zembla.',
    'The Austro-Hungarian ship Tegetthoff left Tromsø in July 1872 with 24 men, led by Karl Weyprecht and Julius Payer. It was looking for the Northeast Passage. In August the ice trapped it north of Novaya Zemlya.',
    'El barco austrohúngaro Tegetthoff salió de Tromsø en julio de 1872 con 24 hombres, al mando de Karl Weyprecht y Julius Payer. Buscaba el Paso del Noreste. En agosto, el hielo lo atrapó al norte de Nueva Zembla.',
    'Le navire austro-hongrois Tegetthoff quitta Tromsø en juillet 1872 avec 24 hommes, sous les ordres de Karl Weyprecht et de Julius Payer. Il cherchait le passage du Nord-Est. En août, les glaces l’emprisonnèrent au nord de la Nouvelle-Zemble.')),
 lin(T('À deriva no gelo até as ilhas (1872–1873)', 'Adrift in the ice to the islands (1872–1873)', 'A la deriva en el hielo hasta las islas (1872–1873)', 'Dérive dans les glaces jusqu’aux îles (1872–1873)'),
  T('À deriva, 1872–1873', 'Adrift, 1872–1873', 'A la deriva, 1872–1873', 'Dérive, 1872–1873'), '#7fe0ff', 'dash', deriva,
  T('Preso no gelo, o navio foi levado para onde o gelo ia. Em 30 de agosto de 1873, a tripulação avistou uma terra que não estava nos mapas e lhe deu o nome do imperador Francisco José I. O navio parou de vez no fim de 1873, junto à ilha Wilczek.',
    'Locked in the ice, the ship went wherever the ice went. On 30 August 1873 the crew sighted land that was on no map and named it after Emperor Franz Joseph I. The ship came to a final stop in late 1873, close to Wilczek Island.',
    'Atrapado en el hielo, el barco fue adonde iba el hielo. El 30 de agosto de 1873, la tripulación avistó una tierra que no estaba en los mapas y le dio el nombre del emperador Francisco José I. El barco se detuvo del todo a fines de 1873, junto a la isla Wilczek.',
    'Pris dans les glaces, le navire alla où elles allaient. Le 30 août 1873, l’équipage aperçut une terre absente des cartes et lui donna le nom de l’empereur François-Joseph Ier. Le navire s’arrêta pour de bon à la fin de 1873, près de l’île Wilczek.')),
 lin(T('Payer de trenó até o cabo Fligely (primavera de 1874)', 'Payer by sledge to Cape Fligely (spring 1874)', 'Payer en trineo hasta el cabo Fligely (primavera de 1874)', 'Payer en traîneau jusqu’au cap Fligely (printemps 1874)'),
  T('Payer de trenó, 1874', 'Payer by sledge, 1874', 'Payer en trineo, 1874', 'Payer en traîneau, 1874'), '#ff6a5a', 'line', treno,
  T('Na primavera de 1874, Payer explorou as ilhas de trenó e fez o primeiro mapa do arquipélago. Em abril chegou ao cabo Fligely, o ponto mais ao norte. O mapa mostra só a ida dessa viagem.',
    'In spring 1874 Payer explored the islands by sledge and drew the first map of the archipelago. In April he reached Cape Fligely, the northernmost point. The map shows only the outward leg of that journey.',
    'En la primavera de 1874, Payer exploró las islas en trineo y dibujó el primer mapa del archipiélago. En abril llegó al cabo Fligely, el punto más al norte. El mapa muestra solo la ida de ese viaje.',
    'Au printemps 1874, Payer explora les îles en traîneau et dressa la première carte de l’archipel. En avril, il atteignit le cap Fligely, le point le plus au nord. La carte ne montre que l’aller de ce voyage.')),
 lin(T('A volta, a pé e de barco (20 de maio a 24 de agosto de 1874), e Vardø', 'The return, on foot and by boat (20 May to 24 August 1874), and Vardø', 'La vuelta, a pie y en bote (20 de mayo a 24 de agosto de 1874), y Vardø', 'Le retour, à pied et en canot (20 mai au 24 août 1874), et Vardø'),
  T('A volta, 1874', 'The return, 1874', 'La vuelta, 1874', 'Le retour, 1874'), '#ff9a3c', 'dash', volta,
  T('Em 20 de maio de 1874, a tripulação largou o navio e seguiu para o sul, arrastando os botes sobre o gelo. Em meados de agosto chegou ao mar aberto e passou a remar e a velejar. Em 24 de agosto, pescadores russos a encontraram em Nova Zembla. A escuna Nikolai levou todos a Vardø, na Noruega.',
    'On 20 May 1874 the crew left the ship and headed south, hauling the boats over the ice. In mid-August they reached open water and went on by oar and sail. On 24 August Russian fishermen came across them off Novaya Zemlya. The schooner Nikolai took them all to Vardø, Norway.',
    'El 20 de mayo de 1874, la tripulación dejó el barco y fue hacia el sur, arrastrando los botes sobre el hielo. A mediados de agosto llegó al mar abierto y siguió a remo y a vela. El 24 de agosto, pescadores rusos la encontraron en Nueva Zembla. La goleta Nikolai llevó a todos a Vardø, en Noruega.',
    'Le 20 mai 1874, l’équipage quitta le navire et partit vers le sud en traînant les canots sur la glace. À la mi-août, il atteignit la mer libre et continua à la rame et à la voile. Le 24 août, des pêcheurs russes le trouvèrent en Nouvelle-Zemble. La goélette Nikolai emmena tout le monde à Vardø, en Norvège.'))]

cabo = lambda n: T('Cabo ' + n, 'Cape ' + n, 'Cabo ' + n, 'Cap ' + n)
PTS = [  # [lng, lat, nome, tipo, data, texto, rotas]; \n no nome só quebra o rótulo, para caber no celular; os 4 cabos são os do data-mm, nas mesmas posições
 [18.96, 69.65, T('Tromsø', 'Tromsø', 'Tromsø', 'Tromsø'), 'cid', T('Partida, julho de 1872', 'Departure, July 1872', 'Salida, julio de 1872', 'Départ, juillet 1872'),
  T('Porto do norte da Noruega de onde o Tegetthoff saiu para o Ártico.', 'Port in northern Norway where the Tegetthoff set out for the Arctic.', 'Puerto del norte de Noruega de donde el Tegetthoff salió hacia el Ártico.', 'Port du nord de la Norvège d’où le Tegetthoff partit vers l’Arctique.'), [0]],
 [*PRESO, T('Preso no gelo', 'Trapped\nin the ice', 'Atrapado\nen el hielo', 'Pris dans\nles glaces'), 'poi', T('Agosto de 1872', 'August 1872', 'Agosto de 1872', 'Août 1872'),
  T('Aqui o gelo se fechou em volta do navio, perto da costa norte de Nova Zembla. O Tegetthoff nunca mais navegou livre.', 'Here the ice closed around the ship, near the north coast of Novaya Zemlya. The Tegetthoff never sailed free again.', 'Aquí el hielo se cerró alrededor del barco, cerca de la costa norte de Nueva Zembla. El Tegetthoff nunca volvió a navegar libre.', 'Ici, la glace se referma sur le navire, près de la côte nord de la Nouvelle-Zemble. Le Tegetthoff ne navigua plus jamais librement.'), [0, 1]],
 # o ponto do próprio arquipélago não é desenhado (o alfinete da página já está ali): serve para a ficha abrir com a descoberta, e a lupa aproximar das ilhas
 [55.0, 80.7, T('Terra de Francisco José', 'Franz Josef Land', 'Tierra de Francisco José', 'Terre François-Joseph'), 'poi', T('Avistada em 30 de agosto de 1873', 'Sighted on 30 August 1873', 'Avistada el 30 de agosto de 1873', 'Aperçue le 30 août 1873'),
  T('A tripulação do Tegetthoff avistou estas ilhas quando o navio estava preso no gelo e lhes deu o nome do imperador Francisco José I. Siga a rota da descoberta com as setas.', 'The crew of the Tegetthoff sighted these islands while the ship was locked in the ice and named them after Emperor Franz Joseph I. Follow the route of the discovery with the arrows.', 'La tripulación del Tegetthoff avistó estas islas cuando el barco estaba atrapado en el hielo y les dio el nombre del emperador Francisco José I. Siga la ruta del descubrimiento con las flechas.', 'L’équipage du Tegetthoff aperçut ces îles alors que le navire était pris dans les glaces et leur donna le nom de l’empereur François-Joseph Ier. Suivez la route de la découverte avec les flèches.'), [1]],
 [*NAVIO, T('Onde o navio parou', 'Where the ship stopped', 'Donde se detuvo el barco', 'Où le navire s’est arrêté'), 'poi', T('Fim de 1873 a maio de 1874', 'Late 1873 to May 1874', 'Fines de 1873 a mayo de 1874', 'Fin 1873 à mai 1874'),
  T('O Tegetthoff parou no gelo junto à ilha Wilczek e ali foi abandonado em 20 de maio de 1874. Não confunda com o cabo Tegetthoff, mais ao norte, que só leva o nome do navio.', 'The Tegetthoff came to rest in the ice near Wilczek Island and was abandoned there on 20 May 1874. Cape Tegetthoff, farther north, is another place that only bears the ship’s name.', 'El Tegetthoff se detuvo en el hielo junto a la isla Wilczek y allí fue abandonado el 20 de mayo de 1874. No es el cabo Tegetthoff, más al norte, que solo lleva el nombre del barco.', 'Le Tegetthoff s’arrêta dans les glaces près de l’île Wilczek et y fut abandonné le 20 mai 1874. À ne pas confondre avec le cap Tegetthoff, plus au nord, qui porte seulement le nom du navire.'), [1, 2, 3]],
 [*RESGATE, T('Resgate em Nova Zembla', 'Rescue off Novaya Zemlya', 'Rescate en Nueva Zembla', 'Sauvetage en Nouvelle-Zemble'), 'poi', T('24 de agosto de 1874', '24 August 1874', '24 de agosto de 1874', '24 août 1874'),
  T('Perto do cabo Britvin, ao sul do estreito de Matochkin, a tripulação encontrou pescadores russos. A escuna Nikolai, do capitão Voronin, a levou para a Noruega. Posição aproximada.', 'Near Cape Britvin, south of the Matochkin Strait, the crew met Russian fishermen. The schooner Nikolai, under Captain Voronin, took them to Norway. Approximate position.', 'Cerca del cabo Britvin, al sur del estrecho de Matochkin, la tripulación encontró pescadores rusos. La goleta Nikolai, del capitán Voronin, la llevó a Noruega. Posición aproximada.', 'Près du cap Britvine, au sud du détroit de Matotchkine, l’équipage rencontra des pêcheurs russes. La goélette Nikolai, du capitaine Voronin, l’emmena en Norvège. Position approximative.'), [3]],
 [31.1, 70.37, T('Vardø', 'Vardø', 'Vardø', 'Vardø'), 'cid', T('Chegada, setembro de 1874', 'Arrival, September 1874', 'Llegada, septiembre de 1874', 'Arrivée, septembre 1874'),
  T('Aqui a tripulação chegou à Noruega. Dos 24 homens, 23 voltaram: o maquinista Otto Krisch morreu em março de 1874 e foi enterrado na ilha Wilczek.', 'Here the crew reached Norway. Of the 24 men, 23 came home: the engineer Otto Krisch died in March 1874 and was buried on Wilczek Island.', 'Aquí la tripulación llegó a Noruega. De los 24 hombres volvieron 23: el maquinista Otto Krisch murió en marzo de 1874 y fue enterrado en la isla Wilczek.', 'Ici, l’équipage arriva en Norvège. Sur 24 hommes, 23 rentrèrent : le mécanicien Otto Krisch mourut en mars 1874 et fut enterré sur l’île Wilczek.'), [3]],
 [50.1, 79.95, cabo('Flora'), 'poi', None, None, -1],
 [55.6, 81.2, cabo('Norvegia'), 'poi', None, None, -1],
 [58.0, 80.1, cabo('Tegetthoff'), 'poi', None, T('Este cabo da ilha Hall leva o nome do navio austro-húngaro. O navio não parou aqui: ficou preso no gelo mais ao sul, junto à ilha Wilczek. Payer subiu ao cabo na primeira viagem de trenó, em 1874.', 'This cape on Hall Island bears the name of the Austro-Hungarian ship. The ship did not stop here: it lay in the ice farther south, near Wilczek Island. Payer climbed the cape on his first sledge journey, in 1874.', 'Este cabo de la isla Hall lleva el nombre del barco austrohúngaro. El barco no se detuvo aquí: quedó atrapado en el hielo más al sur, junto a la isla Wilczek. Payer subió al cabo en su primer viaje en trineo, en 1874.', 'Ce cap de l’île Hall porte le nom du navire austro-hongrois. Le navire ne s’est pas arrêté ici : il resta pris dans les glaces plus au sud, près de l’île Wilczek. Payer gravit le cap lors de son premier raid en traîneau, en 1874.'), -1],
 [59.2, 81.85, cabo('Fligely'), 'poi', T('Abril de 1874', 'April 1874', 'Abril de 1874', 'Avril 1874'), T('Ponto mais ao norte do arquipélago, na ilha Rudolf. Payer chegou aqui de trenó e achou ter visto mais terra ao norte, mas ela não existia.', 'Northernmost point of the archipelago, on Rudolf Island. Payer came here by sledge and thought he saw more land to the north, but it did not exist.', 'Punto más al norte del archipiélago, en la isla Rudolf. Payer llegó aquí en trineo y creyó ver más tierra al norte, pero no existía.', 'Point le plus au nord de l’archipel, sur l’île Rodolphe. Payer y arriva en traîneau et crut voir d’autres terres au nord, mais elles n’existaient pas.'), [2]]]
PTS = [[x if x is not None else '' for x in p] for p in PTS]

ALT = T('Mapa da rota da descoberta da Terra de Francisco José, de 1872 a 1874: de Tromsø ao gelo, à deriva até as ilhas, de trenó até o cabo Fligely e a volta por Nova Zembla até Vardø, com os cabos Flora, Norvegia, Tegetthoff e Fligely',
 'Map of the route that led to Franz Josef Land, 1872 to 1874: from Tromsø to the ice, adrift to the islands, by sledge to Cape Fligely and back by way of Novaya Zemlya to Vardø, with capes Flora, Norvegia, Tegetthoff and Fligely',
 'Mapa de la ruta del descubrimiento de la Tierra de Francisco José, de 1872 a 1874: de Tromsø al hielo, a la deriva hasta las islas, en trineo hasta el cabo Fligely y la vuelta por Nueva Zembla hasta Vardø, con los cabos Flora, Norvegia, Tegetthoff y Fligely',
 'Carte de la route de la découverte de la Terre François-Joseph, de 1872 à 1874 : de Tromsø aux glaces, à la dérive jusqu’aux îles, en traîneau jusqu’au cap Fligely et le retour par la Nouvelle-Zemble jusqu’à Vardø, avec les caps Flora, Norvegia, Tegetthoff et Fligely')
CAP = T('Toque no mapa para mover e aproximar. Traçado aproximado, não serve para navegação. Mapa: WAS, sobre Natural Earth e OpenStreetMap.',
 'Tap the map to pan and zoom. Approximate route, not for navigation. Map: WAS, based on Natural Earth and OpenStreetMap.',
 'Toca el mapa para moverlo y acercarlo. Trazado aproximado, no sirve para la navegación. Mapa: WAS, sobre Natural Earth y OpenStreetMap.',
 'Touchez la carte pour la déplacer et zoomer. Tracé approximatif, ne convient pas à la navigation. Carte : WAS, d’après Natural Earth et OpenStreetMap.')
# g '-': nenhum grupo tem esse nome, então os outros destaques (parques da Suécia, da Groenlândia…) ficam de fora e sobra só o alfinete desta página
# sel 2: a ficha abre no arquipélago; Próximo segue a rota e a lupa aproxima das ilhas
MAPA = {'k': 'D', 'px': 1, 'pol': 1, 'ord': 1, 'g': ['-'], 'sel': 2, 'c': [55.0, 80.7, T('Terra de Francisco José', 'Franz Josef Land', 'Tierra de Francisco José', 'Terre\nFrançois-Joseph')],
 'globo': [38.5, 76.3], 'gz': 2.6, 'gzc': 4.6,
 'vs': [{'n': T('Rota inteira', 'Whole route', 'Ruta entera', 'Tout l’itinéraire'), 'bb': [12.0, 64.0, 68.6, 82.1]}, {'n': T('Arquipélago', 'Archipelago', 'Archipiélago', 'Archipel'), 'bb': [44.0, 66.0, 79.6, 81.95]}],
 'pts': PTS, 'lin': LIN, 'alt': ALT, 'cap': CAP}

# ---------- textos do CMS (sem os nomes Tromsø, Vardø e "cabo Fligely": o botão "Ler na página" das fichas tem de levar à seção História) ----------
P = T(('O mapa mostra o arquipélago e quatro cabos ligados à história: Flora, Norvegia, Tegetthoff e Fligely, o ponto mais ao norte. Posições aproximadas.',
  'O mapa mostra a rota da descoberta, de 1872 a 1874: o navio Tegetthoff da Noruega até o gelo prendê-lo, a deriva até as ilhas, a viagem de Payer de trenó e a volta da tripulação, a pé e de barco. Mostra também quatro cabos ligados à história: Flora, Norvegia, Tegetthoff e Fligely, o ponto mais ao norte. Traçado e posições aproximados.'),
 ('The map shows the archipelago and four capes tied to its history: Flora, Norvegia, Tegetthoff and Fligely, the northernmost point. Positions are approximate.',
  'The map shows the route of the discovery, 1872 to 1874: the ship Tegetthoff from Norway until the ice trapped it, the drift to the islands, Payer’s sledge journey and the crew’s return on foot and by boat. It also shows four capes tied to the history of the islands: Flora, Norvegia, Tegetthoff and Fligely, the northernmost point. The route and positions are approximate.'),
 ('El mapa muestra el archipiélago y cuatro cabos unidos a su historia: Flora, Norvegia, Tegetthoff y Fligely, el punto más al norte. Posiciones aproximadas.',
  'El mapa muestra la ruta del descubrimiento, de 1872 a 1874: el barco Tegetthoff desde Noruega hasta que el hielo lo atrapó, la deriva hasta las islas, el viaje de Payer en trineo y la vuelta de la tripulación, a pie y en bote. Muestra también cuatro cabos unidos a la historia de las islas: Flora, Norvegia, Tegetthoff y Fligely, el punto más al norte. Trazado y posiciones aproximados.'),
 ('La carte montre l’archipel et quatre caps liés à son histoire : Flora, Norvegia, Tegetthoff et Fligely, le point le plus au nord. Positions approximatives.',
  'La carte montre la route de la découverte, de 1872 à 1874 : le navire Tegetthoff depuis la Norvège jusqu’aux glaces qui l’emprisonnèrent, la dérive jusqu’aux îles, le voyage de Payer en traîneau et le retour de l’équipage, à pied et en canot. Elle montre aussi quatre caps liés à l’histoire des îles : Flora, Norvegia, Tegetthoff et Fligely, le point le plus au nord. Tracé et positions approximatifs.'))
ALT0 = T('Mapa da Terra de Francisco José com os cabos Flora, Norvegia, Tegetthoff e Fligely', 'Map of Franz Josef Land with capes Flora, Norvegia, Tegetthoff and Fligely', 'Mapa de la Tierra de Francisco José con los cabos Flora, Norvegia, Tegetthoff y Fligely', 'Carte de la Terre François-Joseph avec les caps Flora, Norvegia, Tegetthoff et Fligely')

sha = lambda c: hashlib.sha256(json.dumps(c, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
def corpos():
    """Corpo de hoje = fila 1 + trocas da 3 + trocas da 4. Devolve [(item da fila 1, corpo)]."""
    itens = lambda n: [i for i in json.load(open(FILA % n))['itens'] if i['slug'] == SLUG]; o = []
    for it in itens(1):
        c = it['fieldData']['corpo']
        for n in (3, 4):
            q, = [x for x in itens(n) if x['cmsLocaleId'] == it['cmsLocaleId']]; assert sha(c) == q['antes_sha256']['corpo'], (n, it['lingua'])
            for t in q['trocas']: assert c.count(t['antes']) == 1; c = c.replace(t['antes'], t['depois'])
        o.append((it, c))
    return o
def fila():
    o = []
    for it, c in corpos():
        l = it['lingua']; tr = [{'antes': P[l][0], 'depois': P[l][1]}, {'antes': f'data-mapa-alt="{ALT0[l]}"', 'depois': f'data-mapa-alt="{ALT[l]}"'}]; h = sha(c)
        for t in tr: assert c.count(t['antes']) == 1, (l, t['antes']); assert t['depois'] not in c
        o.append({'id': it['id'], 'cmsLocaleId': it['cmsLocaleId'], 'slug': SLUG, 'lingua': l, 'antes_sha256': {'corpo': h}, 'fieldData': {}, 'trocas': tr})
    assert [x['lingua'] for x in o] == list(LG); return {'colecao': '6b0837c81c01a8c7356ac72e', 'aviso': 'Terra de Francisco José: a frase do mapa e o data-mapa-alt citam a rota da descoberta (só depois da destinos-v91 no rodapé)', 'itens': o}
def script():
    t = open(R + 'v1/mini/mini-mapa-destinos-v90.js', encoding='utf8', newline='').read(); a = t.index('const CFG=') + 10
    C, n = json.JSONDecoder().raw_decode(t[a:]); assert SLUG not in C and t[a + n - 1] == '}'
    cab = '/* mini-mapa-destinos-v91 (27/12/2026): = mini-mapa-destinos-v90 + 1 mapa, franz-josef-land, com a rota da descoberta (Weyprecht e Payer, navio Tegetthoff, 1872-1874). Guia: ferramentas/mapa-tegetthoff-2026-12-27/guia/LEIA.md. Desfazer: voltar para mini-mapa-destinos-v90.js. */\n'
    novo = ',' + J(SLUG) + ':' + J(MAPA); s = cab + t[:a + n - 1] + novo + t[a + n - 1:]
    # prova: tirando o cabeçalho e a entrada nova, sobra a v90 byte por byte; e a tabela lida tem as mesmas páginas, iguais, mais esta
    assert s.replace(cab, '', 1).replace(novo, '', 1) == t; D = json.JSONDecoder().raw_decode(s[s.index('const CFG=') + 10:])[0]; assert D.pop(SLUG) == MAPA and D == C and list(D) == list(C)
    return s
if __name__ == '__main__':
    b = script().encode(); f = fila()
    for x in (SAI, SAIF): assert not os.path.exists(x), x + ' já existe'
    open(SAI, 'wb').write(b); subprocess.run(['node', '--check', SAI], check=True); open(SAIF, 'w', encoding='utf8').write(json.dumps(f, ensure_ascii=False, indent=1) + '\n')
    print(SAI, len(b), 'sha384-' + base64.b64encode(hashlib.sha384(b).digest()).decode()); print(SAIF, len(f['itens']), 'itens')
