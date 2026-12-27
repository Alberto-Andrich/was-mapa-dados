"""Resgate da expedição do Tegetthoff no cabo Britvin e parada de Bellingshausen em 27 jan. 1820: versões novas do mapa, do globo e da linha do tempo (27/12/2026).
Troca cirúrgica: cada trecho antigo tem de aparecer o número certo de vezes; o resto sai igual, byte a byte.
Uso: python3 -B gerar.py            (arquivos novos: não escreve por cima de conteúdo diferente; textos sem versão no nome: troca no lugar, só uma vez)
     python3 -B gerar.py --refazer  (só antes de publicar)
Os três mini-mapas saem de ferramentas/tribunal/perfis-antartica/gerar_minis.py."""
import base64, hashlib, json, math, os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); RZ = os.path.abspath(AQ + '/../../..') + '/'; V = RZ + 'v1/'; G = 'ferramentas/mapa-tegetthoff-2026-12-27/resgate/'
LG = ('pt', 'en', 'es', 'fr'); J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')); q4 = lambda *a: dict(zip(LG, a)); SOMAS = {}
VELHO, PASSA, NOVO = [52.6, 73.3], [52.5, 73.0], [52.4, 72.71]
le = lambda p, r=V: open(r + p, encoding='utf-8', newline='').read()
def troca(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:140]); return s.replace(a, b)
def grava(p, s):
    if p.endswith('.json'): json.loads(s)
    d = s.encode(); c = V + p
    if os.path.exists(c) and open(c, 'rb').read() != d and '--refazer' not in sys.argv: sys.exit('já existe, diferente: ' + p)
    open(c, 'wb').write(d); SOMAS[p] = 'sha384-' + base64.b64encode(hashlib.sha384(d).digest()).decode()
def nolugar(p, pares, r=V):
    s = le(p, r)
    if all(s.count(b) == n and (a in b or a not in s) for a, b, n in pares): return print('já trocado:', p)
    for a, b, n in pares: s = troca(s, a, b, n)
    json.loads(s); open(r + p, 'w', encoding='utf-8', newline='').write(s); print('trocado no lugar:', p)

# 1. rotas
s = le('mapa-rotas-v3.json'); a = next(r for r in json.loads(s)['rotas'] if r['id'] == 'payer-tegetthoff'); p = a['pts']; i = 88 + p[88:].index(VELHO)
assert a['pc'] == [[0, 57], [1, 31], [1, 89]] and p[i + 1] == [52.556, 73.279] and p[i + 13] == [45.413, 72.072] and p[i + 14] == [45.243, 72.043]
b = {**a, 'pts': p[:i + 1] + [PASSA, NOVO] + p[i + 14:], 'pc': [[0, 57], [1, 31], [1, 78]]}; assert len(p) == 177 and len(b['pts']) == 166 == 57 + 31 + 78
grava('mapa-rotas-v4.json', troca(s, J(a), J(b)))
# 2. paradas
BV = [-2.3, -69.4, 'p', q4('Primeira vista do continente', 'First sight of the continent', 'Primera vista del continente', 'Première vue du continent'), q4('28 jan. 1820', '28 Jan. 1820', '28 ene. 1820', '28 janv. 1820'), q4('Barreira de gelo a 69° S, perto de 2° O.', 'An ice barrier at 69° S, near 2° W.', 'Barrera de hielo a 69° S, cerca de 2° O.', 'Barrière de glace par 69° S, vers 2° O.')]
BN = [-2.3, -69.4, 'p', q4('À vista do continente', 'Within sight of the continent', 'A la vista del continente', 'En vue du continent'), q4('27 jan. 1820', '27 Jan. 1820', '27 ene. 1820', '27 janv. 1820'), q4('Muito gelo a 69° S, perto de 2° O. A Rússia comemora no dia 28.', 'A great deal of ice at 69° S, near 2° W. Russia marks the 28th.', 'Mucho hielo a 69° S, cerca de 2° O. Rusia celebra el día 28.', 'Beaucoup de glace par 69° S, vers 2° O. La Russie retient le 28.')]
RES = lambda ano, xy: J([*xy, 'p', q4('Pescadores russos', 'Russian fishermen', 'Pescadores rusos', 'Pêcheurs russes'), q4(*[ano] * 4)])
grava('mapa-paradas-v3.json', troca(troca(le('mapa-paradas-v2.json'), J(BV), J(BN)), RES('1874', VELHO)[:-1], RES('1874', NOVO)[:-1]))
nolugar('rotas-paradas.json', [(J(BV), J(BN), 1), (RES('1872', VELHO)[:-1], RES('1874', NOVO)[:-1], 1)])  # só os geradores leem
# 3. mapa
s = le('mapa-aventura/mapa-aventura-v111.js'); s = troca(s, "GHB+'mapa-rotas-v3.json'", "GHB+'mapa-rotas-v4.json'"); s = troca(s, "pegaJ(GHB+'mapa-paradas-v2.json')", "pegaJ(GHB+'mapa-paradas-v3.json')")
grava('mapa-aventura/mapa-aventura-v112.js', f'/* mapa-aventura-v112 (27/12/2026): = v111 + dados novos: mapa-rotas-v4 e mapa-paradas-v3 (resgate da expedição do Tegetthoff no cabo Britvin, em Nova Zembla; Bellingshausen "à vista do continente" em 27 jan. 1820). Código igual. Gerador e guia: {G}. Desfazer: voltar para mapa-aventura-v111.js. */\n' + s)
# 4. globo: geometria corrigida ao carregar, como na 1.8.7 (o dado fica igual, senão a 1.8.7 no ar erra as frações das paradas)
I = {x['id']: x for x in json.loads(le('globo-tempo/globo-tempo-dados.json'))['itens']}['x-payer-tegetthoff']; g, st = I['g'], I['st']; GELO = [62.5, 76.4]; VIRA = [52.56, 73.28]
assert g[2].count(VIRA) == 1 and st[3][:2] == VELHO; k = g[2].index(VIRA)
comp = lambda l: sum(math.hypot((v[0] - u[0]) * math.cos(math.radians((u[1] + v[1]) / 2)), v[1] - u[1]) for u, v in zip(l, l[1:]))  # igual à geoRota do globo
volta = g[2][:k] + [VELHO, PASSA, NOVO] + g[2][k + 1:]; t = [comp(g[0]), comp([GELO] + g[1]), comp(volta[:k + 3]), comp(volta[k + 2:])]; T = sum(t)
FR = [0.0, round(t[0] / T, 4), round((t[0] + t[1]) / T, 4), round((t[0] + t[1] + t[2]) / T, 4), 1.0]; print('frações do globo:', FR)
s = le('globo-tempo/globo-tempo-1.8.7.js')
s = troca(s, 'i.g[1].unshift([62.5,76.4]);[0.0,0.4475,0.5603,0.77,1.0].forEach(', "i.g[1].unshift([62.5,76.4]);i.g[2].forEach(function(p,k){if(p[0]==52.56&&p[1]==73.28)i.g[2].splice(k,1," + J(VELHO) + ',' + J(PASSA) + ',' + J(NOVO) + ")});i.st[3][0]=52.4;i.st[3][1]=72.71;" + J(FR) + '.forEach(')
grava('globo-tempo/globo-tempo-1.8.8.js', f'/* WAS globo-tempo 1.8.8 (27/12/2026) = 1.8.7 + o resgate da expedicao do Tegetthoff no cabo Britvin (72,71 N 52,4 E), no carregamento: parada, linha e fracoes. Dados da rota iguais. Gerador e guia: {G}. Desfazer: 1.8.7. Base: */\n' + s)
# 5. linha do tempo: idem (desenho com 1 casa)
D = json.loads(le('linha-do-tempo/linha-do-tempo-detalhes.json'))['det']['x-payer-tegetthoff']['g'][2]; k = D.index([52.5, 73.3]); assert D[k - 1] == VELHO and D[k + 11] == [45.4, 72.1] and D[k + 12] == [45.2, 72.0]
s = le('linha-do-tempo/linha-do-tempo-1.10.3.js')
s = troca(s, 'if(o.g&&o.g[1])o.g[1].unshift([62.5,76.4])}', "if(o.g&&o.g[1])o.g[1].unshift([62.5,76.4]);var r=o.g&&o.g[2],m=" + str(k) + ";if(r&&r[m]&&r[m][0]==52.5&&r[m][1]==73.3&&r[m+11]&&r[m+11][0]==45.4)r.splice(m,12,[52.5,73],[52.4,72.7])}")
grava('linha-do-tempo/linha-do-tempo-1.10.4.js', f'/* WAS linha do tempo 1.10.4 (27/12/2026) = 1.10.3 + o desenho da volta da expedicao do Tegetthoff passa pelo cabo Britvin (resgate), no carregamento. Dados da rota iguais. Gerador e guia: {G}. Desfazer: 1.10.3. Base: */\n' + s)
# 6. textos do n53 (27/01/1820), sem versão no nome: no lugar
TV = ['Os russos avistam a barreira de gelo da Antártida', 'The Russians sight the Antarctic ice shelf', 'Los rusos avistan la barrera de hielo de la Antártida', 'Les Russes aperçoivent la barrière de glace de l’Antarctique']
TN = ['Os russos encontram muito gelo perto da Antártida', 'The Russians meet a great deal of ice near Antarctica', 'Los rusos encuentran mucho hielo cerca de la Antártida', 'Les Russes rencontrent beaucoup de glace près de l’Antarctique']
LX = [('Hoje se sabe que era uma plataforma de gelo presa ao continente antártico. Por isso, muitos historiadores consideram que os russos foram', 'Muitos historiadores identificam esse gelo como uma plataforma presa ao continente antártico e, por isso, consideram que os russos foram'),
 ('It is now known that it was an ice shelf attached to the Antarctic continent. For that reason many historians consider the Russians', 'Many historians identify that ice as a shelf attached to the Antarctic continent and for that reason consider the Russians'),
 ('Hoy se sabe que era una barrera de hielo unida al continente antártico. Por eso muchos historiadores consideran que', 'Muchos historiadores identifican ese hielo como una barrera unida al continente antártico y por eso consideran que'),
 ('On sait aujourd’hui qu’il s’agissait d’une plateforme de glace rattachée au continent antarctique. C’est pourquoi de nombreux historiens considèrent les Russes', 'De nombreux historiens identifient cette glace comme une plateforme rattachée au continent antarctique et considèrent donc les Russes')]
nolugar('globo-tempo/globo-tempo-dados.json', [(J(TV), J(TN), 1)])
nolugar('linha-do-tempo/linha-do-tempo-detalhes.json', [(J(TV), J(TN), 1)] + [(x, y, 1) for x, y in LX])
# 7. fontes da ficha do explorador: a rotina diária "Mapa: exploradores" refaz exploradores-2-* e exploradores-vida-2-* a partir delas
F = 'ferramentas/mapa-exploradores/fichas/'
nolugar(F + 'fichas.json', [(x, y, 1) for x, y in (('Avistou a Antártida em 28 de janeiro de 1820, com', 'Avistou a Antártida em janeiro de 1820, com'), ('Sighted Antarctica on 28 January 1820, with', 'Sighted Antarctica in January 1820, with'), ('Avistó la Antártida el 28 de enero de 1820, con', 'Avistó la Antártida en enero de 1820, con'), ('Aperçut l’Antarctique le 28 janvier 1820, avec', 'Aperçut l’Antarctique en janvier 1820, avec'))], RZ)
W = [json.dumps(x, ensure_ascii=False) for x in ('Costa da Antártida: primeira vista', 'Antarctic coast: first sighting', 'Costa de la Antártida: primer avistamiento', 'Côte de l’Antarctique\u00a0: première vue', '28 jan. 1820', '28 Jan. 1820', '28 ene. 1820', '28 janv. 1820',
 'Em 28 de janeiro de 1820 os russos avistaram uma barreira de gelo sólido no que hoje é a plataforma Fimbul.', 'On 28 January 1820 the Russians sighted a wall of solid ice at what is now the Fimbul Ice Shelf.', 'El 28 de enero de 1820 los rusos avistaron una barrera de hielo sólido en lo que hoy es la plataforma Fimbul.', 'Le 28 janvier 1820, les Russes aperçurent une barrière de glace compacte à l’emplacement de l’actuelle plate-forme Fimbul.')]
N = [json.dumps(x, ensure_ascii=False) for x in ('Costa da Antártida', 'Antarctic coast', 'Costa de la Antártida', 'Côte de l’Antarctique', '27 jan. 1820', '27 Jan. 1820', '27 ene. 1820', '27 janv. 1820',
 'Em 27 de janeiro de 1820 (28, na data comemorada na Rússia) os russos avistaram muito gelo no que hoje é a plataforma Fimbul.', 'On 27 January 1820 (the 28th, the date marked in Russia) the Russians sighted a great deal of ice at what is now the Fimbul Ice Shelf.', 'El 27 de enero de 1820 (el 28, en la fecha que celebra Rusia) los rusos avistaron mucho hielo en lo que hoy es la plataforma Fimbul.', 'Le 27 janvier 1820 (le 28, à la date que retient la Russie), les Russes aperçurent beaucoup de glace à l’emplacement de l’actuelle plate-forme Fimbul.')]
nolugar(F + 'vida.json', [(x, y, 1) for x, y in zip(W, N)] + [('"lon": 52.6,\n   "lat": 73.3,', '"lon": 52.4,\n   "lat": 72.71,', 1)], RZ)
json.dump(SOMAS, open(AQ + '/somas.json', 'w'), indent=1); print(json.dumps(SOMAS, indent=1))
