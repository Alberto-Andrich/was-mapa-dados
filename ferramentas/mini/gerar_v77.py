"""Gera v1/mini/mini-mapa-v77.js a partir da v76 (15/12/2026). Regra do Alberto (07h05): todo mapa é o mapa interativo da WAS;
nada de mapa desenhado por nós. Os 10 perfis de grandes exploradores que tinham mapa desenhado (SVG) passam a ter o mapa
interativo, com as mesmas rotas e pontos: Langsdorff, J. Piccard, Ellsworth, Pizarro, Torres, Walsh (perfis/*.py) e
Johansen, Roosevelt, Weddell, Bonpland (lote-a1/conteudo_*.py). Desfazer = voltar o modelo Exploradores para a v76."""
import json, sys, importlib, os
B = os.path.dirname(os.path.abspath(__file__)) + '/../exploradores'
sys.path[:0] = [B + '/perfis', B + '/lote-a1']
src = open('v1/mini/mini-mapa-v76.js', encoding='utf8').read()
a = src.find('const CFG=') + len('const CFG=')
CFG, fim = json.JSONDecoder().raw_decode(src[a:]); fim += a
L = ('pt', 'en', 'es', 'fr')
COR = ['#ff5a4a', '#e3c463', '#7fc6ea', '#b48ef0']
def entrada(titulo, proj, rotas, pontos, bbox=None):
    e = {'k': 'V', 'nm': 1, 'kt': titulo, 'pts': [], 'lin': []}
    n = len(pontos['pt'])
    for i in range(n):
        p = pontos['pt'][i]
        e['pts'].append([round(p[0], 4), round(p[1], 4), {l: pontos[l][i][2] for l in L}, 'cid'])
    for j, r in enumerate(rotas):
        e['lin'].append({'c': COR[j % len(COR)], 't': 'line', 'p': [[round(x, 4), round(y, 4)] for x, y in r], 'n': titulo})
    if proj in ('pn', 'ps', 'sul', 'norte'):
        e.update({'pol': 1, 'globo': 2, 'gz': 0.8})
    elif bbox:
        x0, y0, x1, y1 = bbox; e['bb'] = [x0, x1, y0, y1]
    return e
feitos = []
for m, slug_attr in [('langsdorff', 0), ('jpiccard', 0), ('ellsworth', 0), ('pizarro', 0), ('torres', 0), ('walsh', 0)]:
    P = importlib.import_module(m).P; mp = P['mapa']; sp = mp['spec']
    t = {l: mp['h2'][l].replace('No mapa: ', '').replace('On the map: ', '').replace('En el mapa: ', '').replace('Sur la carte : ', '') for l in L}
    t = {l: t[l][0].upper() + t[l][1:] for l in L}
    bx = sp.get('bbox'); bx = (bx[0], bx[2], bx[1], bx[3]) if bx else None
    CFG[P['slug']] = [entrada(t, sp['proj'], sp['rotas'], sp['pts'], bx)]; feitos.append(P['slug'])
for m in ('conteudo_johansen', 'conteudo_roosevelt', 'conteudo_weddell', 'conteudo_bonpland'):
    M = importlib.import_module(m); D = M.D; MP = M.MAPA
    t = {l: D[l]['mapa_h'].split(': ', 1)[-1] for l in L}
    t = {l: t[l][0].upper() + t[l][1:] for l in L}
    rotas = [r['pts'] for r in MP['rotas']]
    xs = [p[0] for r in rotas for p in r] + [p[0] for p in MP['pontos']['pt']]; ys = [p[1] for r in rotas for p in r] + [p[1] for p in MP['pontos']['pt']]
    bb = (min(xs) - 3, min(ys) - 3, max(xs) + 3, max(ys) + 3)
    CFG[D['slug']] = [entrada(t, MP['proj'], rotas, MP['pontos'], bb)]; feitos.append(D['slug'])
# Nordeste da Groenlândia: os 2 mapas usam a mesma grade do desenho do parque; os pontos e rótulos do 2º (detalhe do sul)
# entram no 1º (o parque inteiro), sem seletor de vistas; o 2º some
import copy
G = CFG['northeast-greenland-national-park']; g0 = copy.deepcopy(G[0]); tem = {json.dumps(q[2], ensure_ascii=False) for q in g0.get('pts', [])}
for q in G[1].get('pts', []):
    if json.dumps(q[2], ensure_ascii=False) not in tem: g0['pts'].append(copy.deepcopy(q))
for k in ('tx', 'lin', 'ar', 'rio'):
    if isinstance(G[1].get(k), list): g0.setdefault(k, []).extend(copy.deepcopy(G[1][k]))
CFG['northeast-greenland-national-park'] = [g0, 'oculta']
# Darwin: os 2 mapas desenhados estão em figure.dw-fig; figsvg faz o 1º virar o mapa interativo e o 2º some ('oculta')
CFG['charles-darwin'][0]['figsvg'] = 1
head = src[:a].replace('/* WAS · mini mapa interativo · v76 (15/12/2026):', '/* WAS · mini mapa interativo · v77 (15/12/2026): = v76 + mapa interativo no lugar do mapa desenhado em 10 grandes exploradores e em Darwin; um mapa só no Nordeste da Groenlândia. v76:', 1)
open('v1/mini/mini-mapa-v77.js', 'w', encoding='utf8').write(head + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + src[fim:])
for s in feitos: e = CFG[s][0]; print(s, e['kt']['pt'], len(e['pts']), 'pts', len(e['lin']), 'lin', e.get('bb'), 'pol' in e)
