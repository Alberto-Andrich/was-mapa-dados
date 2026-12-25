"""Mapa do Ártico visto de cima (0° embaixo, 90° L à direita), sem mudar mapa.py: espelha os dados e usa a projeção 'sul' dele.
Uso: svg(spec) com proj='norte', raio=graus a partir do polo, rotas e pts em lon/lat normais (deslocamento de rótulo também em lon/lat)."""
import copy, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import mapa
M = lambda p: [180 - p[0], -p[1]]
def _dens(rota):
    "pontos intermediários, para a linha seguir a curva"
    out = [rota[0]]
    for a, b in zip(rota, rota[1:]):
        for k in range(1, 9): out.append([a[0] + (b[0] - a[0]) * k / 8, a[1] + (b[1] - a[1]) * k / 8])
    return out
def _espelha(base):
    B = copy.deepcopy(base)
    def g(c): return c if not c else M(c) + list(c[2:]) if isinstance(c[0], (int, float)) else [g(x) for x in c]
    for camada in B.values():
        if isinstance(camada, dict):
            for f in camada.get('features', []): f['geometry']['coordinates'] = g(f['geometry']['coordinates'])
    return B
def svg(s):
    s = copy.deepcopy(s); s['proj'] = 'sul'; s['rotas'] = [[M(p) for p in (_dens(r) if not s.get('reta') else r)] for r in s['rotas']]
    s['pts'] = [M(p) + p[2:4] + ([M(p[4])] if len(p) > 4 and p[4] else []) for p in s['pts']]
    velho = mapa.BASE; mapa.BASE = _espelha(velho)
    try: o = mapa.svg(s)
    finally: mapa.BASE = velho
    o, n = re.subn(r'<circle cx="[\d.]+" cy="[\d.]+" r="[\d.]+" fill="#c9d4de"/>\n?', '', o)  # o disco branco do polo sul
    assert n == 1; return o
