"""mini-mapa-aventureiros-v4 -> v5: entra o mapa de Leonardo Papini (26/12/2026). Guia: MAPA.md. Uso: python3 -B gerar-v5.py [pasta de saída] (sem pasta: v1/mini/).
Não toca na v4. A ficha do mapa corta texto de ponto em 280 letras: aqui isso é erro, para nenhum aviso sumir. O texto da rota não é cortado."""
import base64, hashlib, json, os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(AQ, '..', '..', 'v1', 'mini') + '/'; SAI = sys.argv[1] if len(sys.argv) > 1 else V; N = '\u00a0'; L = ('pt', 'en', 'es', 'fr')
src = open(V + 'mini-mapa-aventureiros-v4.js', encoding='utf8', newline='').read()
a = src.index('const CFG=') + 10; C, n = json.JSONDecoder().raw_decode(src[a:])
D = lambda c: json.dumps(c, ensure_ascii=False, separators=(',', ':')); assert D(C) == src[a:a + n] and 'leonardo-papini' not in C
T = lambda pt, en, es, fr: dict(zip(L, (pt, en, es, fr.replace(' :', N + ':').replace(' ;', N + ';').replace('« ', '«' + N).replace(' »', N + '»'))))
I = lambda s: T(s, s, s, s)
SEG = T('segundo ele', 'by his account', 'según él', 'selon lui')
P = []
def p(x, y, nome, tipo, meta, tx, rota):
    for l in L: assert 0 < len(tx[l]) <= 280, (nome['pt'], l, len(tx[l]))
    P.append([x, y, nome, tipo, meta, tx, rota])
# --- a viagem de 2022 (grupo da rota) ---
p(-38.52, -12.97, I('Salvador'), 'cid', T('5 fev. e 12 nov. 2022', '5 Feb and 12 Nov 2022', '5 feb. y 12 nov. 2022', '5 févr. et 12 nov. 2022'), T(
 'Partida e chegada da viagem do Fraternidade ao Ártico. Léo estava na equipe fixa, com Aleixo Belov, Lito, Larissa Nogueira e Ellen Brito. Fontes: Correio e Bahia Notícias.',
 'Start and finish of the Fraternidade’s voyage to the Arctic. Léo was in the permanent crew, with Aleixo Belov, Lito, Larissa Nogueira and Ellen Brito. Sources: Correio and Bahia Notícias.',
 'Salida y llegada del viaje del Fraternidade al Ártico. Léo estaba en el equipo fijo, con Aleixo Belov, Lito, Larissa Nogueira y Ellen Brito. Fuentes: Correio y Bahia Notícias.',
 'Départ et arrivée du voyage du Fraternidade dans l’Arctique. Léo faisait partie de l’équipage permanent, avec Aleixo Belov, Lito, Larissa Nogueira et Ellen Brito. Sources : Correio et Bahia Notícias.'), 0)
p(-35.2, -5.78, I('Natal'), 'cid', I('2022'), T(
 'Parada no Rio Grande do Norte, ainda na costa do Brasil, antes do Caribe. Fonte: Bahia Notícias.',
 'A stop in Rio Grande do Norte, still on the Brazilian coast, before the Caribbean. Source: Bahia Notícias.',
 'Escala en Rio Grande do Norte, todavía en la costa de Brasil, antes del Caribe. Fuente: Bahia Notícias.',
 'Escale dans le Rio Grande do Norte, encore sur la côte du Brésil, avant les Caraïbes. Source : Bahia Notícias.'), 0)
p(-79.72, 9.12, T('Canal do Panamá', 'Panama Canal', 'Canal de Panamá', 'Canal de Panama'), 'poi', I('2022'), T(
 'Depois do Caribe, a passagem do Atlântico para o Pacífico, a caminho do Havaí. Fonte: Bahia Notícias.',
 'After the Caribbean, the way from the Atlantic to the Pacific, bound for Hawaii. Source: Bahia Notícias.',
 'Después del Caribe, el paso del Atlántico al Pacífico, rumbo a Hawái. Fuente: Bahia Notícias.',
 'Après les Caraïbes, le passage de l’Atlantique au Pacifique, en route vers Hawaï. Source : Bahia Notícias.'), 0)
p(-155.08, 19.73, T('Hilo, Havaí', 'Hilo, Hawaii', 'Hilo, Hawái', 'Hilo, Hawaï'), 'cid', T('maio de 2022', 'May 2022', 'mayo de 2022', 'mai 2022'), T(
 'O Fraternidade saiu de Hilo em maio, com Léo a bordo, para mais de 2 mil milhas de Pacífico Norte até o Alasca. Fonte: Jornal Grande Bahia.',
 'The Fraternidade left Hilo in May, with Léo aboard, for more than 2,000 miles of North Pacific to Alaska. Source: Jornal Grande Bahia.',
 'El Fraternidade zarpó de Hilo en mayo, con Léo a bordo, para más de 2.000 millas de Pacífico Norte hasta Alaska. Fuente: Jornal Grande Bahia.',
 f'Le Fraternidade a quitté Hilo en mai, avec Léo à bord, pour plus de 2{N}000 milles de Pacifique Nord jusqu’en Alaska. Source : Jornal Grande Bahia.'), 0)
p(-166.53, 53.89, I('Dutch Harbor'), 'cid', I('2022'), T(
 'Porto das ilhas Aleutas, no Alasca, onde terminou a travessia desde o Havaí. Fonte: Jornal Grande Bahia.',
 'A port in the Aleutian Islands, Alaska, at the end of the crossing from Hawaii. Source: Jornal Grande Bahia.',
 'Puerto de las islas Aleutianas, en Alaska, final de la travesía desde Hawái. Fuente: Jornal Grande Bahia.',
 'Port des îles Aléoutiennes, en Alaska, au terme de la traversée depuis Hawaï. Source : Jornal Grande Bahia.'), 0)
p(-165.41, 64.5, T('Nome, Alasca', 'Nome, Alaska', 'Nome, Alaska', 'Nome, Alaska'), 'cid', I('2022'), T(
 'Aqui a tripulação esperou o gelo abrir. As fotos de Léo dessa espera, uma delas com a estátua de Roald Amundsen, foram publicadas pela B&G Yacht Design, autora do projeto do barco.',
 'Here the crew waited for the ice to open. Léo’s photos of the wait, one of them with the statue of Roald Amundsen, were published by B&G Yacht Design, the boat’s designers.',
 'Aquí la tripulación esperó a que se abriera el hielo. Las fotos de Léo de esa espera, una de ellas con la estatua de Roald Amundsen, las publicó B&G Yacht Design, autora del proyecto del barco.',
 'Ici, l’équipage a attendu l’ouverture des glaces. Les photos de cette attente prises par Léo, dont une avec la statue de Roald Amundsen, ont été publiées par B&G Yacht Design, l’architecte du bateau.'), 0)
p(-105.06, 69.12, I('Cambridge Bay'), 'cid', I('2022'), T(
 'No norte do Canadá, a tripulação encontrou Beto Pandiani e Igor Bely, que faziam a Rota Polar, segundo o Bahia Notícias. Léo conta que conheceu Beto e Alexandre Socci nessa expedição.',
 'In northern Canada, the crew met Beto Pandiani and Igor Bely, who were sailing the Polar Route, according to Bahia Notícias. Léo says he met Beto and Alexandre Socci on this expedition.',
 'En el norte de Canadá, la tripulación encontró a Beto Pandiani e Igor Bely, que hacían la Ruta Polar, según Bahia Notícias. Léo cuenta que conoció a Beto y a Alexandre Socci en esa expedición.',
 'Dans le nord du Canada, l’équipage a croisé Beto Pandiani et Igor Bely, engagés dans la Rota Polar, selon Bahia Notícias. Léo raconte avoir rencontré Beto et Alexandre Socci lors de cette expédition.'), 0)
p(-96.8, 71.2, T('Passagem Noroeste', 'Northwest Passage', 'Paso del Noroeste', 'Passage du Nord-Ouest'), 'poi', T('set. 2022', 'Sep. 2022', 'sep. 2022', 'sept. 2022'), T(
 'O Fraternidade completou a passagem em setembro, depois de ficar parado no gelo. Bonito e perigoso: em 2022, dois barcos ficaram dez dias cercados pelo gelo e três desistiram, segundo o Ocean Cruising Club.',
 'The Fraternidade completed the passage in September, after being held up by the ice. Beautiful and dangerous: in 2022, two boats were surrounded by ice for ten days and three gave up, says the Ocean Cruising Club.',
 'El Fraternidade completó el paso en septiembre, tras quedar detenido en el hielo. Hermoso y peligroso: en 2022, dos barcos quedaron diez días cercados por el hielo y tres desistieron, según el Ocean Cruising Club.',
 'Le Fraternidade a achevé le passage en septembre, après un arrêt dans les glaces. Beau et dangereux : en 2022, deux bateaux sont restés cernés dix jours par la glace et trois ont renoncé, selon l’Ocean Cruising Club.'), 0)
p(-54.2, 64.4, T('Groenlândia', 'Greenland', 'Groenlandia', 'Groenland'), 'poi', I('2022'), T(
 'Já no Atlântico, a volta para casa passou pela Groenlândia. O ponto no mapa é aproximado. Fonte: Bahia Notícias.',
 'Back in the Atlantic, the way home went by Greenland. The spot on the map is approximate. Source: Bahia Notícias.',
 'Ya en el Atlántico, el regreso a casa pasó por Groenlandia. El punto en el mapa es aproximado. Fuente: Bahia Notícias.',
 'De retour dans l’Atlantique, la route du retour est passée par le Groenland. Le point sur la carte est approximatif. Source : Bahia Notícias.'), 0)
p(-28.63, 38.53, T('Açores', 'Azores', 'Azores', 'Açores'), 'poi', I('2022'), T(
 'As ilhas portuguesas no meio do Atlântico, no caminho de volta a Salvador. Fonte: Bahia Notícias.',
 'The Portuguese islands in the middle of the Atlantic, on the way back to Salvador. Source: Bahia Notícias.',
 'Las islas portuguesas en medio del Atlántico, en el camino de vuelta a Salvador. Fuente: Bahia Notícias.',
 'Les îles portugaises au milieu de l’Atlantique, sur le chemin du retour vers Salvador. Source : Bahia Notícias.'), 0)
# --- outros lugares ---
p(-38.504, -12.966, T('Museu do Mar Aleixo Belov', 'Aleixo Belov Sea Museum', 'Museo del Mar Aleixo Belov', 'Musée de la mer Aleixo Belov'), 'poi', T('Salvador, desde 2021', 'Salvador, since 2021', 'Salvador, desde 2021', 'Salvador, depuis 2021'), T(
 'O museu abriu em 1º de dezembro de 2021, com imagens feitas por Léo nas viagens. Em 4 de julho de 2023, recebeu a mostra dele, Aleixo Belov na Passagem Noroeste, com 44 fotos. Fontes: Bahia Marina e Portal Umbu.',
 'The museum opened on 1 December 2021, with images Léo made on the voyages. On 4 July 2023 it opened his exhibition, Aleixo Belov na Passagem Noroeste, with 44 photos. Sources: Bahia Marina and Portal Umbu.',
 'El museo abrió el 1 de diciembre de 2021, con imágenes hechas por Léo en los viajes. El 4 de julio de 2023 recibió su muestra, Aleixo Belov na Passagem Noroeste, con 44 fotos. Fuentes: Bahia Marina y Portal Umbu.',
 'Le musée a ouvert le 1er décembre 2021, avec des images prises par Léo pendant les voyages. Le 4 juillet 2023, il a accueilli son exposition, Aleixo Belov na Passagem Noroeste, avec 44 photos. Sources : Bahia Marina et Portal Umbu.'), -1)
p(-29.32, -20.51, T('Ilha da Trindade', 'Trindade Island', 'Isla de Trindade', 'Île de Trindade'), 'poi', T('anos 2000, segundo ele', '2000s, by his account', 'años 2000, según él', 'années 2000, selon lui'), T(
 'Léo conta que fotografou aqui uma homenagem ao velejador Peter Blake, na regata Eldorado-Brasilis, para a revista Náutica. A ilha tem acesso restrito a militares e pesquisadores, segundo a Marinha do Brasil.',
 'Léo says he photographed a tribute to the sailor Peter Blake here, during the Eldorado-Brasilis race, for Náutica magazine. Access to the island is restricted to military staff and researchers, says the Brazilian Navy.',
 'Léo cuenta que fotografió aquí un homenaje al navegante Peter Blake, en la regata Eldorado-Brasilis, para la revista Náutica. La isla tiene acceso restringido a militares e investigadores, según la Marina de Brasil.',
 'Léo raconte avoir photographié ici un hommage au navigateur Peter Blake, pendant la régate Eldorado-Brasilis, pour le magazine Náutica. L’accès à l’île est réservé aux militaires et aux chercheurs, selon la Marine du Brésil.'), -1)
p(-64.0, -64.8, T('Península Antártica', 'Antarctic Peninsula', 'Península Antártica', 'Péninsule Antarctique'), 'poi', T('2013–2014, segundo ele', '2013–2014, by his account', '2013–2014, según él', '2013–2014, selon lui'), T(
 'Segundo ele, foi o fotógrafo da viagem do Fraternidade à Antártica, a convite de Aleixo Belov. Mar gelado e isolado: ir até lá pede autorização, barco preparado e tripulação experiente.',
 'By his account, he was the photographer on the Fraternidade’s voyage to Antarctica, at Aleixo Belov’s invitation. Icy, remote seas: going there takes a permit, a well-prepared boat and an experienced crew.',
 'Según él, fue el fotógrafo del viaje del Fraternidade a la Antártida, por invitación de Aleixo Belov. Mar helado y aislado: ir hasta allí exige autorización, un barco preparado y una tripulación experta.',
 'Selon lui, il a été le photographe du voyage du Fraternidade en Antarctique, à l’invitation d’Aleixo Belov. Mer glacée et isolée : y aller exige une autorisation, un bateau préparé et un équipage expérimenté.'), -1)
p(-67.5, -20.2, T('Salar de Uyuni', 'Salar de Uyuni', 'Salar de Uyuni', 'Salar d’Uyuni'), 'poi', T('abril de 2016, segundo ele', 'April 2016, by his account', 'abril de 2016, según él', 'avril 2016, selon lui'), T(
 'Léo explorou o salar numa viagem de moto pela Bolívia. Cuidado: há risco de mal de altitude, e na época de chuva, de novembro a março, estradas podem fechar. Vá com agência de confiança (governo britânico, 2026).',
 'Léo explored the salt flat on a motorcycle trip through Bolivia. Take care: altitude sickness is a risk, and in the rainy season, November to March, roads can be blocked. Use a reputable company (UK government, 2026).',
 'Léo exploró el salar en un viaje en moto por Bolivia. Cuidado: hay riesgo de mal de altura, y en la época de lluvias, de noviembre a marzo, puede haber rutas cortadas. Vaya con una agencia de confianza (gobierno británico, 2026).',
 'Léo a exploré le salar lors d’un voyage à moto en Bolivie. Attention : risque de mal des montagnes et, à la saison des pluies, de novembre à mars, routes parfois coupées. Choisissez une agence fiable (gouvernement britannique, 2026).'), -1)
p(-57.5, -38.04, I('Mar del Plata'), 'cid', SEG, T(
 'Léo navegou ao largo desta cidade da costa da Argentina, segundo o material que ele enviou à WAS.',
 'Léo has sailed off this city on the coast of Argentina, according to the material he sent to WAS.',
 'Léo navegó frente a esta ciudad de la costa argentina, según el material que envió a la WAS.',
 'Léo a navigué au large de cette ville de la côte argentine, d’après les documents qu’il a envoyés à la WAS.'), -1)
p(139.75, 35.68, T('Tóquio', 'Tokyo', 'Tokio', 'Tokyo'), 'cid', T('anos 2000, segundo ele', '2000s, by his account', 'años 2000, según él', 'années 2000, selon lui'), T(
 'Numa viagem de trabalho, conta Léo, nasceu aqui a parceria com a agência Unitour: três guias sobre o Brasil para o viajante japonês. Foram sete idas ao Japão, segundo ele.',
 'On a work trip, says Léo, his partnership with the Unitour agency began here: three guides to Brazil for Japanese travellers. He went to Japan seven times, by his account.',
 'En un viaje de trabajo, cuenta Léo, nació aquí la colaboración con la agencia Unitour: tres guías sobre Brasil para el viajero japonés. Fueron siete viajes a Japón, según él.',
 'Lors d’un voyage de travail, raconte Léo, est né ici le partenariat avec l’agence Unitour : trois guides sur le Brésil pour les voyageurs japonais. Selon lui, il est allé sept fois au Japon.'), -1)
rota = json.load(open(os.path.join(AQ, 'mapas', 'rota-2022-mar.json')))
CFG = {'k': 'X', 'so': 1, 'ord': 1, 'pl': 1, 'globo': [-85, 25], 'gz': 0.1,
 'kt': T('Lugares de Leonardo Papini', 'Leonardo Papini’s places', 'Lugares de Leonardo Papini', 'Les lieux de Leonardo Papini'),
 'pts': P,
 'lin': [{'n': T('2022: o Fraternidade pela Passagem Noroeste', '2022: the Fraternidade through the Northwest Passage', '2022: el Fraternidade por el Paso del Noroeste', '2022 : le Fraternidade par le passage du Nord-Ouest'),
  'lg': I('Fraternidade, 2022'), 'c': '#ff9f43', 't': 'dash', 'cru': 1, 'p': rota, 'd': T(
  'Léo foi o fotógrafo da viagem de Aleixo Belov ao Ártico, no veleiro-escola Fraternidade. Saída de Salvador em 5 de fevereiro de 2022, Natal, Caribe, Panamá, Havaí e Alasca. Em setembro, a Passagem Noroeste. A volta foi pela Groenlândia e pelos Açores, até Salvador, em 12 de novembro: cerca de 20 mil milhas náuticas. Traçado aproximado. Fontes: Correio, Jornal Grande Bahia, B&G Yacht Design e Bahia Notícias.',
  'Léo was the photographer on Aleixo Belov’s voyage to the Arctic, aboard the sail-training yacht Fraternidade. They left Salvador on 5 February 2022 for Natal, the Caribbean, Panama, Hawaii and Alaska. In September came the Northwest Passage. The way home went by Greenland and the Azores to Salvador, on 12 November: about 20,000 nautical miles. Approximate route. Sources: Correio, Jornal Grande Bahia, B&G Yacht Design and Bahia Notícias.',
  'Léo fue el fotógrafo del viaje de Aleixo Belov al Ártico, en el velero escuela Fraternidade. Salida de Salvador el 5 de febrero de 2022, Natal, Caribe, Panamá, Hawái y Alaska. En septiembre, el Paso del Noroeste. La vuelta fue por Groenlandia y las Azores, hasta Salvador, el 12 de noviembre: unas 20.000 millas náuticas. Trazado aproximado. Fuentes: Correio, Jornal Grande Bahia, B&G Yacht Design y Bahia Notícias.',
  f'Léo a été le photographe du voyage d’Aleixo Belov dans l’Arctique, sur le voilier-école Fraternidade. Départ de Salvador le 5 février 2022, puis Natal, les Caraïbes, Panama, Hawaï et l’Alaska. En septembre, le passage du Nord-Ouest. Le retour s’est fait par le Groenland et les Açores, jusqu’à Salvador, le 12 novembre : environ 20{N}000 milles nautiques. Tracé approximatif. Sources : Correio, Jornal Grande Bahia, B&G Yacht Design et Bahia Notícias.')}],
 'tx': [[-118, -22, T('Viagem de 2022: traçado aproximado', '2022 voyage: approximate route', 'Viaje de 2022: trazado aproximado', 'Voyage de 2022 : tracé approximatif'), 'nota']]}
novo = dict(C); novo['leonardo-papini'] = CFG
assert '—' not in D(CFG)
topo = ('/* mini-mapa-aventureiros-v5 (26/12/2026): SÓ para o modelo Aventureiros. = v4 + mapa de Leonardo Papini nas 4 línguas (um só, com a viagem de 2022 no Fraternidade e os lugares dele). Código igual; os outros mapas idênticos. '
        'Gerador e guia: ferramentas/perfil-leonardo-papini/ (gerar-v5.py, MAPA.md). Desfazer: voltar o rodapé do modelo para mini-mapa-aventureiros-v4.js. */\n')
saida = topo + src[:a] + D(novo) + src[a + n:]
# prova: tirando o cabeçalho e a chave nova, é a v4 byte a byte
b = saida.index('const CFG=') + 10; X, m = json.JSONDecoder().raw_decode(saida[b:]); X.pop('leonardo-papini')
assert saida[len(topo):b] + D(X) + saida[b + m:] == src and list(X) == list(C); print('fora o cabeçalho e leonardo-papini, idêntico à v4;', len(X), 'mapas iguais;', len(P), 'pontos')
f = os.path.join(SAI, 'mini-mapa-aventureiros-v5.js'); open(f, 'w', encoding='utf8', newline='').write(saida)
print(os.path.normpath(f), len(saida.encode()), 'sha384-' + base64.b64encode(hashlib.sha384(saida.encode()).digest()).decode())
