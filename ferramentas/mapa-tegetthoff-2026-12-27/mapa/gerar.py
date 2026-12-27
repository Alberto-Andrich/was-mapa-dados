"""A descoberta da Terra de Francisco José (viagem do Tegetthoff, 1872-1874): dados e scripts novos do Mapa da aventura, do globo e da linha do tempo.
Troca cirúrgica: cada trecho antigo tem de aparecer uma vez só; o resto do arquivo sai igual, byte a byte. Não mexe em arquivo que já existe.
Uso: python3 gerar.py            (grava em v1/; se o arquivo já existe com outro conteúdo, para)
     python3 gerar.py --refazer  (só antes de publicar: grava por cima do que este mesmo gerador fez)"""
import base64, hashlib, json, math, os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(AQ + '/../../../v1') + '/'
LG = ('pt', 'en', 'es', 'fr'); J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
NOME = ['A descoberta da Terra de Francisco José', 'The discovery of Franz Josef Land', 'El descubrimiento de la Tierra de Francisco José', 'La découverte de la Terre François-Joseph']
QUEM = ['Karl Weyprecht e Julius Payer', 'Karl Weyprecht and Julius Payer', 'Karl Weyprecht y Julius Payer', 'Karl Weyprecht et Julius Payer']
ROTULO = ['Weyprecht e Payer · Descoberta da Terra de Francisco José', 'Weyprecht and Payer · Discovery of Franz Josef Land', 'Weyprecht y Payer · Descubrimiento de la Tierra de Francisco José', 'Weyprecht et Payer · Découverte de la Terre François-Joseph']
PER = '1872–1874'; GELO = [62.5, 76.4]
TXT = [
 'A viagem do Tegetthoff, o navio da expedição austro-húngara de Karl Weyprecht e Julius Payer, começou em Tromsø em julho de 1872, em busca da Passagem Nordeste. No fim de agosto o gelo prendeu o navio perto de Nova Zembla, e ele passou um ano à deriva, levado para o norte. Em 30 de agosto de 1873 a tripulação avistou uma terra que não estava nos mapas e deu a ela o nome do imperador da Áustria, Francisco José. Em 20 de maio de 1874 os homens abandonaram o navio, ainda preso, e seguiram para o sul, arrastando os botes pelo gelo e depois remando, até serem resgatados por pescadores russos em agosto de 1874.',
 'The voyage of the Tegetthoff, the ship of the Austro-Hungarian expedition led by Karl Weyprecht and Julius Payer, began in Tromsø in July 1872, in search of the Northeast Passage. At the end of August the ice trapped the ship near Novaya Zemlya, and it spent a year adrift, carried north. On 30 August 1873 the crew sighted a land that was on no map and named it after the Emperor of Austria, Franz Joseph. On 20 May 1874 the men abandoned the ship, still trapped, and headed south, hauling the boats over the ice and then rowing, until Russian fishermen rescued them in August 1874.',
 'El viaje del Tegetthoff, el barco de la expedición austrohúngara de Karl Weyprecht y Julius Payer, empezó en Tromsø en julio de 1872, en busca del Paso del Noreste. A finales de agosto el hielo atrapó el barco cerca de Nueva Zembla, y pasó un año a la deriva, llevado hacia el norte. El 30 de agosto de 1873 la tripulación avistó una tierra que no estaba en los mapas y le dio el nombre del emperador de Austria, Francisco José. El 20 de mayo de 1874 los hombres abandonaron el barco, todavía atrapado, y fueron hacia el sur, arrastrando los botes por el hielo y luego remando, hasta que los rescataron pescadores rusos en agosto de 1874.',
 'Le voyage du Tegetthoff, le navire de l’expédition austro-hongroise de Karl Weyprecht et Julius Payer, commence à Tromsø en juillet 1872, à la recherche du passage du Nord-Est. Fin août, la glace emprisonne le navire près de la Nouvelle-Zemble, et il passe un an à la dérive, emporté vers le nord. Le 30 août 1873, l’équipage aperçoit une terre qui ne figure sur aucune carte et lui donne le nom de l’empereur d’Autriche, François-Joseph. Le 20 mai 1874, les hommes abandonnent le navire, toujours prisonnier, et partent vers le sud en traînant les canots sur la glace, puis à la rame, jusqu’à ce que des pêcheurs russes les secourent en août 1874.']
TERRA = ['Terra de Francisco José', 'Franz Josef Land', 'Tierra de Francisco José', 'Terre François-Joseph']
q4 = lambda *a: dict(zip(LG, a if len(a) == 4 else a * 4))
# parada: (data, texto, nome novo ou None)
PARADAS = [
 (q4('1872'), q4('Partida, em julho de 1872.', 'Departure, in July 1872.', 'Salida, en julio de 1872.', 'Départ, en juillet 1872.'), None),
 (q4('1872'), None, None),
 (q4('1873–1874'), q4('Terra avistada em 30 de agosto de 1873. O Tegetthoff ficou preso no gelo perto daqui até ser abandonado, em 20 de maio de 1874.', 'Land sighted on 30 August 1873. The Tegetthoff stayed locked in the ice near here until it was abandoned on 20 May 1874.', 'Tierra avistada el 30 de agosto de 1873. El Tegetthoff quedó atrapado en el hielo cerca de aquí hasta que lo abandonaron, el 20 de mayo de 1874.', 'Terre aperçue le 30 août 1873. Le Tegetthoff est resté pris dans la glace près d’ici jusqu’à son abandon, le 20 mai 1874.'), q4(*TERRA)),
 (q4('1874'), None, None),
 (q4('1874'), q4('Chegada, em setembro de 1874.', 'Arrival, in September 1874.', 'Llegada, en septiembre de 1874.', 'Arrivée, en septembre 1874.'), None)]
SOMAS = {}
def le(p): return open(V + p, encoding='utf8', newline='').read()
def troca(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:120]); return s.replace(a, b)
def grava(p, s):
    if p.endswith('.json'): json.loads(s)
    d = s.encode(); c = V + p
    if os.path.exists(c) and open(c, 'rb').read() != d and '--refazer' not in sys.argv: sys.exit('já existe, diferente: ' + p)
    open(c, 'wb').write(d); SOMAS[p] = 'sha384-' + base64.b64encode(hashlib.sha384(d).digest()).decode()

# 1. rotas do Mapa da aventura ("bu" = palavras a mais para a busca do mapa: quem digitar Tegetthoff continua achando a rota)
s = le('mapa-rotas-v2.json'); R = {r['id']: r for r in json.loads(s)['rotas']}; a, t = R['payer-tegetthoff'], R['payer-treno']
b = {**a, 'n': NOME[0], 'per': PER, 'quem': QUEM[0], 'txt': TXT[0], 'bu': 'Tegetthoff'}; TV = t['txt']
# a linha tinha um buraco de uns 130 km entre "Preso no gelo" e o começo da deriva: a deriva passa a começar no ponto em que o gelo prendeu o navio
assert a['pc'] == [[0, 57], [1, 30], [1, 89]] and a['pts'][56] == GELO and a['pts'][57] == [62, 77.6]; b['pts'] = a['pts'][:57] + [GELO] + a['pts'][57:]; b['pc'] = [[0, 57], [1, 31], [1, 89]]
TN = troca(TV, '81°50′', '81°51′')
grava('mapa-rotas-v3.json', troca(troca(s, J(a), J(b)), J(t), J({**t, 'txt': TN})))
# 2. paradas
s = le('mapa-paradas.json'); P = json.loads(s)['rotas']; o = P['payer-tegetthoff']; n = json.loads(J(o)); assert len(n) == len(PARADAS) == 5
for x, (d, tx, nm) in zip(n, PARADAS):
    x[4] = d
    if tx: x[5] = tx
    if nm: x[3] = nm
o2 = P['payer-treno']; s = troca(s, '"payer-tegetthoff":' + J(o), '"payer-tegetthoff":' + J(n))
grava('mapa-paradas-v2.json', troca(s, '"payer-treno":' + J(o2), '"payer-treno":' + J(o2).replace('81° 50′', '81° 51′')))
# 3. dicionários do mapa: a chave é o texto em português
for i, l in enumerate(LG[1:], 1):
    s = le(f'i18n/dados-v7-{l}.json'); D = json.loads(s); assert not any(k in D for k in (NOME[0], QUEM[0], TXT[0], TN))
    par = lambda k, v: J(k) + ':' + J(v)
    s = troca(s, par(a['txt'], D[a['txt']]), par(TXT[0], TXT[i])); s = troca(s, par(TV, D[TV]), par(TN, troca(D[TV], '81°50′', '81°51′')))
    s = troca(s, par(a['n'], D[a['n']]), par(NOME[0], NOME[i]) + ',' + par(QUEM[0], QUEM[i])); grava(f'i18n/dados-v8-{l}.json', s)
# 4. script do mapa: 3 endereços e a palavra a mais da busca
s = le('mapa-aventura/mapa-aventura-v110.js'); G = 'ferramentas/mapa-tegetthoff-2026-12-27/mapa/'
s = troca(s, "GHB+'mapa-rotas-v2.json'", "GHB+'mapa-rotas-v3.json'"); s = troca(s, "pegaJ(GHB+'mapa-paradas.json')", "pegaJ(GHB+'mapa-paradas-v2.json')"); s = troca(s, '/v1/i18n/dados-v7-', '/v1/i18n/dados-v8-')
s = troca(s, "' rota expedição viagem '+r.per)", "' rota expedição viagem '+r.per+' '+(r.bu||''))")
grava('mapa-aventura/mapa-aventura-v111.js', f'/* mapa-aventura-v111 (27/12/2026): = v110 + dados novos: mapa-rotas-v3, mapa-paradas-v2 e dados-v8 (rota "A descoberta da Terra de Francisco José", 1872–1874, Karl Weyprecht e Julius Payer; cabo Fligely a 81°51′ N). A busca lê também o campo "bu" da rota. Gerador e guia: {G}. Desfazer: voltar para mapa-aventura-v110.js. */\n' + s)
# 5. globo: os dados ficam iguais; o texto entra ao carregar, como na 1.8.6
s = le('globo-tempo/globo-tempo-1.8.6.js'); I = {i['id']: i for i in json.loads(le('globo-tempo/globo-tempo-dados.json'))['itens']}
assert I['x-payer-tegetthoff']['st'][2][3] == 'Tegetthoff'
g = I['x-payer-tegetthoff']['g']; assert g[0][-1] == GELO and g[1][0] == [62, 77.6]; g2 = [g[0], [GELO] + g[1], g[2]]
comp = lambda l: sum(math.hypot((q[0] - p[0]) * math.cos(math.radians((p[1] + q[1]) / 2)), q[1] - p[1]) for p, q in zip(l, l[1:]))  # igual à geoRota do globo
c0, c1 = sum(map(comp, g)), sum(map(comp, g2)); st = I['x-payer-tegetthoff']['st']; assert abs(comp(g[0]) / c0 - st[1][2]) < 1e-4
FR = [0.0] + [round((x[2] * c0 + (c1 - c0 if k > 1 else 0)) / c1, 4) for k, x in enumerate(st) if k]; assert abs((comp(g2[0]) + comp(g2[1])) / c1 - FR[2]) < 2e-4 and FR[4] == 1
N = {'x-payer-tegetthoff': {'t': NOME, 'per': [PER] * 4, 'y2': 1874.999, 'x': TXT}, 'x-payer-treno': {'x': [troca(x, '81°50′', '81°51′') for x in I['x-payer-treno']['x']]}}
s = troca(s, 'DATA=j;corrige(j);monta();', 'DATA=j;corrige(j);tegetthoff(j);monta();')
s = troca(s, 'function carrega(){if(DATA)', '/* 1.8.7: a descoberta da Terra de Francisco José (viagem do Tegetthoff) */\nfunction tegetthoff(j){var N=' + J(N) + ';(j.itens||[]).forEach(function(i){var n=N[i.id];if(!n)return;for(var k in n)i[k]=n[k];if(n.t&&i.st&&i.st[2]&&i.st[2][3]==\'Tegetthoff\'){i.st[2][3]=' + J(TERRA) + ';i.g[1].unshift(' + J(GELO) + ');' + J(FR) + '.forEach(function(f,k){i.st[k][2]=f})}})}\nfunction carrega(){if(DATA)')
grava('globo-tempo/globo-tempo-1.8.7.js', f'/* WAS globo-tempo 1.8.7 (27/12/2026) = 1.8.6 + a rota do Tegetthoff vira "A descoberta da Terra de Francisco José", 1872–1874, e o cabo Fligely fica a 81°51′ N, no carregamento (4 linguas). Dados iguais. Gerador e guia: {G}. Desfazer: 1.8.6. Base: */\n' + s)
# 6. linha do tempo: o mesmo
s = le('linha-do-tempo/linha-do-tempo-1.10.2.js'); D = json.loads(le('linha-do-tempo/linha-do-tempo-detalhes.json'))['det']
IT = {'t': NOME, 'lb': ROTULO, 'per': [PER] * 4, 'y2': 1874.999}; DT = {'h': NOME, 'x': TXT, 'quem': QUEM}
C = [['x-payer-tegetthoff', 'lx', 0, 'em maio de 1874 a tripulação', 'em 20 de maio de 1874 a tripulação'], ['x-payer-tegetthoff', 'lx', 1, 'in May 1874 the crew', 'on 20 May 1874 the crew'], ['x-payer-tegetthoff', 'lx', 2, 'en mayo de 1874 la tripulación', 'el 20 de mayo de 1874 la tripulación'], ['x-payer-tegetthoff', 'lx', 3, 'abandonna en mai 1874 le navire', 'abandonna le 20 mai 1874 le navire'],
     ['x-payer-treno', 'lx', 0, '81 graus e 50 minutos', '81 graus e 51 minutos'], ['x-payer-treno', 'lx', 1, '81 degrees 50 minutes', '81 degrees 51 minutes'], ['x-payer-treno', 'lx', 2, '81 grados y 50 minutos', '81 grados y 51 minutos'], ['x-payer-treno', 'lx', 3, '81 degrés 50 minutes', '81 degrés 51 minutes']]
for f, k, i, x, y in C: assert D[f][k][i].count(x) == 1, (f, i)
C += [['x-payer-treno', 'x', i, '81°50′', '81°51′'] for i in range(4)]
s = troca(s, 'corrige(j.det);credito(j.det);', 'corrige(j.det);credito(j.det);tegDet(j.det);')
s = troca(s, 'frAp(j.itens);frAp(j.eras);\n', 'frAp(j.itens);frAp(j.eras);tegItens(j.itens);\n')
s = troca(s, 'function carregaDet(){', '/* 1.10.3: a descoberta da Terra de Francisco José (viagem do Tegetthoff) */\nfunction tegItens(I){var N=' + J(IT) + ';I.forEach(function(i){if(i.id==\'x-payer-tegetthoff\')for(var k in N)i[k]=N[k]})}\nfunction tegDet(D){var N=' + J(DT) + ',C=' + J(C) + ',o=D[\'x-payer-tegetthoff\'];if(o){for(var k in N)o[k]=N[k];if(o.g&&o.g[1])o.g[1].unshift(' + J(GELO) + ')}C.forEach(function(c){var t=D[c[0]]&&D[c[0]][c[1]];if(t&&typeof t[c[2]]==\'string\')t[c[2]]=t[c[2]].replace(c[3],c[4])})}\nfunction carregaDet(){')
grava('linha-do-tempo/linha-do-tempo-1.10.3.js', f'/* WAS linha do tempo 1.10.3 (27/12/2026) = 1.10.2 + a rota do Tegetthoff vira "A descoberta da Terra de Francisco José", 1872–1874, Karl Weyprecht e Julius Payer, e o cabo Fligely fica a 81°51′ N, no carregamento (4 linguas). Dados iguais. Gerador e guia: {G}. Desfazer: 1.10.2. Base: */\n' + s)
json.dump(SOMAS, open(AQ + '/somas.json', 'w'), indent=1); print(json.dumps(SOMAS, indent=1))
