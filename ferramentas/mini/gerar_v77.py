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
# Nordeste da Groenlândia: os 2 mapas antigos (grade em km, projeção azimutal de Lambert centrada em 30° O, 77° N, ajustada com 6 lugares conhecidos,
# erro < 1 km) viram UM mapa interativo da WAS em lon/lat, com duas vistas (o parque inteiro / a região dos fiordes)
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
def _inv(x, y, l0=-30.0, p0=77.0, R=6371.0):
    rho = math.hypot(x, y)
    if rho == 0: return l0, p0
    c = 2*math.asin(rho/(2*R)); f0 = math.radians(p0)
    lat = math.asin(math.cos(c)*math.sin(f0) + y*math.sin(c)*math.cos(f0)/rho)
    lon = math.radians(l0) + math.atan2(x*math.sin(c), rho*math.cos(f0)*math.cos(c) - y*math.sin(f0)*math.sin(c))
    return round(math.degrees(lon), 3), round(math.degrees(lat), 3)
_G = CFG['northeast-greenland-national-park']
_N = {'vila mais próxima': ('vila mais próxima', 'nearest village', 'pueblo más cercano', 'village le plus proche'),
      'Patrulha Sirius': ('Patrulha Sirius', 'Sirius Patrol', 'Patrulla Sirius', 'Patrouille Sirius'),
      'estação meteorológica': ('estação meteorológica', 'weather station', 'estación meteorológica', 'station météorologique'),
      'viagem desaconselhada (2025)': ('viagem desaconselhada (2025)', 'trips advised against (2025)', 'viajes desaconsejados (2025)', 'voyages déconseillés (2025)'),
      'antiga estação de caça': ('antiga estação de caça', 'former hunting station', 'antigua estación de caza', 'ancienne station de chasse'),
      'estação de pesquisa': ('estação de pesquisa', 'research station', 'estación de investigación', 'station de recherche'),
      'pista de pouso': ('pista de pouso', 'airstrip', 'pista de aterrizaje', 'piste d’atterrissage')}
_L4 = lambda t: dict(zip(('pt', 'en', 'es', 'fr'), t))
_pts, _vis = [], {}
for q in _G[0]['pts'] + _G[1]['pts']:
    nome = q[2]; nota = q[4] if len(q) > 4 else None
    if nome in _vis:
        if nota and nome == 'Mestersvig': _vis[nome][4:] = [_L4(_N[nota])]
        continue
    lo, la = _inv(q[0], q[1]); e = [lo, la, _L4((nome,)*4), 'cid' if q[3] == 'cid' else 'poi']
    if nota: e.append(_L4(_N[nota]))
    _vis[nome] = e; _pts.append(e)
_TX = {'ponto mais setentrional de terra firme': ('ponto mais setentrional de terra firme', 'northernmost point of land', 'punto más septentrional de tierra firme', 'point le plus septentrional des terres'),
       'manto de gelo': ('manto de gelo', 'ice sheet', 'capa de hielo', 'inlandsis'),
       'MAR DA GROENLÂNDIA': ('MAR DA GROENLÂNDIA', 'GREENLAND SEA', 'MAR DE GROENLANDIA', 'MER DU GROENLAND')}
_tx = []
for t in _G[0]['tx'] + _G[1].get('tx', []):
    txt = t[2]
    if txt in _TX: v = _TX[txt]
    elif txt in ('Ymer Ø', 'Kong Oscar Fjord', 'Kejser Franz Joseph Fjord', 'Scoresby Sund'): v = (txt,)*4
    else: continue   # rótulo do parque desenhado, seta para Nuuk e "PARQUE NACIONAL" do mapa 2 ficam fora
    lo, la = _inv(t[0], t[1]); _tx.append([lo, la, _L4(v), t[3]])
CFG['northeast-greenland-national-park'] = [{'k': 'V', 'nm': 1,
    'kt': _L4(('Parque Nacional do Nordeste da Groenlândia', 'Northeast Greenland National Park', 'Parque Nacional del Nordeste de Groenlandia', 'Parc national du Nord-Est du Groenland')),
    'vs': [{'n': _L4(('O parque inteiro', 'The whole park', 'El parque entero', 'Le parc entier')), 'bb': [-45, -8, 69.5, 84]},
           {'n': _L4(('Os fiordes do sul', 'The southern fjords', 'Los fiordos del sur', 'Les fjords du sud')), 'bb': [-29, -19, 70, 75]}],
    'cap': _L4(('O parque inteiro, do Scoresby Sund ao cabo Morris Jesup. A área verde mostra o limite do parque, que inclui mar e manto de gelo. Use as vistas para ir aos fiordes do sul, onde chegam quase todos os cruzeiros. ',
                'The whole park, from Scoresby Sund to Cape Morris Jesup. The green area shows the park boundary, which includes sea and ice sheet. Use the views to go to the southern fjords, where almost all cruises arrive. ',
                'El parque entero, del Scoresby Sund al cabo Morris Jesup. El área verde muestra el límite del parque, que incluye mar y capa de hielo. Use las vistas para ir a los fiordos del sur, adonde llegan casi todos los cruceros. ',
                'Le parc entier, du Scoresby Sund au cap Morris Jesup. La zone verte montre la limite du parc, qui comprend mer et inlandsis. Utilisez les vues pour aller aux fjords du sud, où arrivent presque toutes les croisières. ')),
    'ar': [{'n': _L4(('Parque Nacional do Nordeste da Groenlândia', 'Northeast Greenland National Park', 'Parque Nacional del Nordeste de Groenlandia', 'Parc national du Nord-Est du Groenland')),
            'lg': _L4(('Limite do parque (contorno aproximado)', 'Park boundary (approximate outline)', 'Límite del parque (contorno aproximado)', 'Limite du parc (contour approximatif)')),
            'c': '#5fbf7c', 'p': __import__('groenlandia_contorno').CONTORNO}],
    'bb': [-45, -8, 69.5, 84], 'pts': _pts, 'tx': _tx}, 'oculta']
print('groenlandia', [(e[2]['pt'], e[0], e[1]) for e in _pts])
# Darwin: os 2 mapas desenhados estão em figure.dw-fig; figsvg faz o 1º virar o mapa interativo e o 2º some ('oculta')
CFG['charles-darwin'][0]['figsvg'] = 1
head = src[:a].replace('/* WAS · mini mapa interativo · v76 (15/12/2026):', '/* WAS · mini mapa interativo · v77 (15/12/2026): = v76 + mapa interativo no lugar do mapa desenhado em 10 grandes exploradores e em Darwin; um mapa só no Nordeste da Groenlândia. v76:', 1)
open('v1/mini/mini-mapa-v77.js', 'w', encoding='utf8').write(head + json.dumps(CFG, ensure_ascii=False, separators=(',', ':')) + src[fim:])
for s in feitos: e = CFG[s][0]; print(s, e['kt']['pt'], len(e['pts']), 'pts', len(e['lin']), 'lin', e.get('bb'), 'pol' in e)
