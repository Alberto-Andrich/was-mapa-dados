"""Traçados dos exploradores novos da v145: python3 -B rotas_v145.py -> rotas-v145.json.
Parte dos traçados dos desenhos (spec['rotas'] dos perfis). Trecho de navio: refeito só pelo mar do próprio mapa (rota_mar.py, do mapa do Léo). Mariette: o Nilo do próprio mapa.
A conferência usa a curva que o mapa desenha (suave). Tudo aproximado."""
import json, os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, '..', 'perfil-leonardo-papini', 'mapas')); sys.dont_write_bytecode = True
import rota_mar as M
from shapely.geometry import shape, Point, LineString
from shapely.ops import linemerge
def navio(vias, cx, longe, folga, livre=lambda x, y: False):
    T = lambda ps: [p for p in M.terra(ps, False) if not livre(*p)]
    cru = M.caminho(vias, cx, longe); todos = [vias[0], vias[-1]]
    for w in (30, 15, 8, 4, 2, 0):
        c = M.media(cru, w)
        if not T(c): break
    r = M.enxuga(c, todos, folga)
    while T(M.suave(r)) and folga > .003: folga /= 2; r = M.enxuga(c, todos, folga)
    t = T(M.suave(r)); print('  navio', vias[0], '->', vias[-1], '| média', w, '|', len(r), 'pontos | em terra:', len(t), t[:6]); return r
O = {}
# Hojeda, 1499: costa do golfo de Paria ao cabo de la Vela e passagem para a Hispaniola
O['alonso-de-hojeda'] = [navio([(-52.5, 6.7), (-57, 8.2), (-60.4, 9.4), (-61.95, 10.0), (-62.1, 10.4), (-61.75, 10.78), (-64, 11.45), (-67, 12.05), (-68.9, 12.6), (-70.2, 12.8), (-71.35, 11.75), (-72.3, 12.6), (-72.6, 15.5), (-72.5, 18.1)], (-78, -50, 5, 20, .03, .03), 25, .06)]
# Pacheco, 1503: Lisboa a Cochim pelo cabo da Boa Esperança
O['duarte-pacheco-pereira'] = [navio([(-9.35, 38.6), (-18, 28), (-24, 14), (-28, -5), (-28, -22), (-10, -35), (18, -37), (32, -33), (40.3, -20), (44, -9), (55, 5), (76.1, 9.95)], (-60, 90, -45, 50, .15, .15), 150, .3)]
# Odorico: mar até Trebizonda, terra até Ormuz, mar até Quanzhou, terra até Khanbaliq
estr = lambda x, y: (26 < x < 27.1 and 39.9 < y < 40.6) or (28.8 < x < 29.3 and 40.9 < y < 41.35)  # Dardanelos e Bósforo: estreitos demais para o mar do mapa
a = navio([(13.3, 45.6), (13.4, 44.6), (18.8, 40.2), (20.9, 36.6), (23.0, 36.2), (25.2, 38.6), (25.95, 39.95)], (11, 42, 34, 47, .04, .04), 25, .08, estr)
b = navio([(27.4, 40.6), (28.6, 40.8)], (11, 42, 34, 47, .04, .04), 10, .05, estr); c = navio([(29.2, 41.4), (34, 42.4), (39.7, 41.15)], (11, 42, 34, 47, .04, .04), 25, .08, estr)
d = navio([(56.6, 27.0), (57.2, 25.8), (60, 24.5), (68, 21), (72.6, 19.1)], (50, 82, 4, 30, .05, .05), 40, .1)
e = navio([(72.6, 19.1), (74, 13), (77, 7.3), (80.5, 5.4), (94.5, 6.2), (98.4, 4.7), (101.2, 2.5), (103.5, 1.05), (104.7, .6), (106, -2.2), (107.4, -5.2), (110.4, -6.2), (109.0, -2.2), (108, 3), (110, 12), (112, 18), (113.7, 21.9), (116.8, 22.7), (118.7, 24.5)], (70, 125, -9, 28, .05, .05), 40, .1)
O['odoric-of-pordenone'] = [[(13.24, 46.06)] + a + [(26.4, 40.2), (26.75, 40.42)] + b + [(28.95, 41.0), (29.1, 41.2)] + c + [(39.7, 41.0), (46.3, 38), (51, 34), (53, 30), (56.0, 27.4)] + d + e[1:] + [(118.6, 24.9), (119.3, 26.1), (120.2, 30.3), (118, 34), (116.8, 37), (116.4, 39.9)]]
# Ootah e os outros: navio de Etah ao cabo Sheridan; trenó ao cabo Columbia e para o norte
O['ootah-egingwah-seegloo-ooqueah'] = [navio([(-73.2, 78.3), (-72.5, 79.2), (-66, 80.9), (-61.2, 82.5)], (-80, -50, 77.5, 83.5, .06, .015), 12, .03) + [(-61.4, 82.46), (-65, 83.0), (-70, 83.12), (-70, 86), (-70, 89.6)]]
# Mariette: o Nilo do mapa, de Edfu para o norte até o braço de Roseta; dali a Alexandria
R = [shape(f['geometry']) for f in json.load(open(os.path.join(M.R, 'v1/mini/mini-base.json')))['rivers']['features']]
P = []
for g in R:
    if g.bounds[0] > 29.5 and g.bounds[2] < 34.5 and g.bounds[1] > 15 and g.bounds[3] < 32: P += list(g.geoms) if g.geom_type == 'MultiLineString' else [g]
m = linemerge(P); G = sorted((list(m.geoms) if m.geom_type == 'MultiLineString' else [m]), key=lambda l: l.distance(Point(31.92, 26.18)) + l.distance(Point(31.24, 30.0))); nil = list(G[0].coords); nil = nil if nil[0][1] > nil[-1][1] else nil[::-1]
norte = [list(l.coords) for l in G[1:] if l.distance(Point(nil[0])) < .1 and l.distance(Point(30.4, 31.4)) < .3]; print('  Nilo', nil[0], nil[-1], len(nil), 'braço', [(x[0], x[-1]) for x in norte])
br = norte[0] if norte else []; br = br if not br or br[0][1] > br[-1][1] else br[::-1]
rio = br + nil; i0 = min(range(len(rio)), key=lambda i: Point(rio[i][:2]).distance(Point(30.65, 31.05))); i1 = min(range(len(rio)), key=lambda i: Point(rio[i][:2]).distance(Point(32.87, 24.98)))
O['auguste-mariette'] = [[(29.92, 31.2)] + list(LineString([q[:2] for q in rio[i0:i1 + 1]]).simplify(.02).coords)]
O = {k: [[[round(float(x), 3), round(float(y), 3)] for x, y in r] for r in v] for k, v in O.items()}
json.dump(O, open(os.path.join(AQ, 'rotas-v145.json'), 'w'), separators=(',', ':')); print({k: [len(r) for r in v] for k, v in O.items()})
