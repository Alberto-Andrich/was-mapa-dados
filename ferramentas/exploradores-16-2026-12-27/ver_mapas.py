"""Desenho rápido dos mapas para conferir com os olhos, sem navegador: python3 -B ver_mapas.py <pasta> [perfil...]. É só prova: NÃO vai ao site."""
import json, math, os, sys
import comum, mapas
from shapely.geometry import shape, Point, LineString
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D = sys.argv[1]; os.makedirs(D, exist_ok=True); N = sys.argv[2:] or comum.ORDEM
base = json.load(open(comum.R + '/v1/mapa-base-natural-earth.json')); terra = [shape(f['geometry']) for f in base['land']['features']]
aneis = [r for g in terra for p in (g.geoms if g.geom_type == 'MultiPolygon' else [g]) for r in [list(p.exterior.coords)]]
Ps = comum.carrega(N)
for n in N:
    e = mapas.monta(n, Ps[n]); fig, ax = plt.subplots(figsize=(11, 7.3)); pol = e.get('globo') if e.get('pol') else None
    if pol:
        sg = 1 if pol[1] > 0 else -1
        def f(x, y): r = math.tan(math.radians(90 - sg * y) / 2); a = math.radians(x - pol[0]); return r * math.sin(a), -r * math.cos(a) * 1
        ax.set_aspect('equal'); lim = f(pol[0], 25 * sg)
    else:
        f = lambda x, y: (x, y)
    des = [0] if pol else [-360, 0, 360]
    for r in aneis:
        if pol and max(sg * y for _, y in r) < 15: continue
        for k in des: q = [f(x + k, y) for x, y in r]; ax.fill([a for a, _ in q], [b for _, b in q], fc='#33424f', ec='#5b6e80', lw=.4)
    for l in e.get('lin', []): q = [f(x, y) for x, y in l['p']]; ax.plot([a for a, _ in q], [b for _, b in q], c=l['c'], lw=2, ls='--' if l['t'] == 'dash' else '-', label=l['lg']['pt'])
    for i, p in enumerate(e['pts']):
        for k in des: a, b = f(p[0] + k, p[1]); ax.plot(a, b, 'wo', ms=5, mec='r'); ax.text(a, b, f' {i + 1}. ' + p[2]['pt'], color='w', fontsize=8, clip_on=True)
    if pol: ax.set_xlim(-.95, .95); ax.set_ylim(-.95, .95)
    elif 'bb' in e: ax.set_xlim(*e['bb'][:2]); ax.set_ylim(*e['bb'][2:]); ax.set_aspect(1 / math.cos(math.radians(sum(e['bb'][2:]) / 2)))
    else: ax.set_xlim(-250, 190) if n == 'enrique' else ax.set_xlim(-180, 190); ax.set_ylim(-60, 70)
    ax.set_facecolor('#0f1c28'); ax.set_title(n); (e.get('lin') and ax.legend(fontsize=7, loc='lower left')); fig.savefig(f'{D}/{n}.png', dpi=70, bbox_inches='tight'); plt.close(fig)
    em = []
    for p in e['pts']:
        if not any(g.contains(Point(p[0], p[1])) for g in terra): em.append(p[2]['pt'])
        if 'bb' in e and not e.get('vs'):
            x = p[0] + (360 if p[0] < e['bb'][0] and e['bb'][1] > 180 else 0)
            if not (e['bb'][0] <= x <= e['bb'][1] and e['bb'][2] <= p[1] <= e['bb'][3]): print('  FORA DA VISTA', n, p[2]['pt'])
    print(n, len(e['pts']), 'pontos,', len(e.get('lin', [])), 'linhas | no mar ou na costa:', em)
