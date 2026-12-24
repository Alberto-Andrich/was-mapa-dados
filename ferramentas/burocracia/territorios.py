#!/usr/bin/env python3
"""Territórios da Burocracia WAS (24/12/2026, pedido do Alberto: passar de 200 e completar a lista).
Uso: python3 territorios.py <N> <pasta-com-natural-earth>   (N = último bloco que entra: 1, 2, 3…)
Gera em v1/burocracia/: territorios-N.json (fichas), territorios-N.geojson (contornos) e minimapas-territorios-N.json.
Arquivos à parte de propósito: gerar.py (rotina de segunda-feira) e gerar2.py reescrevem dados.json e v2/, e nunca tocam nestes.
Nunca regravar um N já publicado: mudou alguma coisa, use o N seguinte."""
import sys, os, json, importlib, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from territorios_base import RAIZ, HOJE, TODOS
from shapely.geometry import shape, mapping, box
from shapely.ops import unary_union
N, NE = int(sys.argv[1]), sys.argv[2]
OUT = os.path.join(RAIZ, 'v1/burocracia')
P, ATA = {}, {}
for i in range(1, N + 1):
    m = importlib.import_module('bloco%d' % i); P.update(m.P); ATA.update(m.ATA)
for k, c in P.items(): c['ata'] = ATA.get(k, 'q')
# conferência: 4 línguas em todo texto, fonte em todo campo afirmado
def quatro(x, onde):
    if isinstance(x, list) and x and all(isinstance(i, str) for i in x): assert len(x) == 4 and all(x), onde
    elif isinstance(x, list): [quatro(i, onde) for i in x]
    elif isinstance(x, dict): [quatro(v, onde + '.' + a) for a, v in x.items() if a not in ('g', 'tipos')]
nc = {}
for k, c in P.items():
    quatro(c, k); [quatro(r, k) for r, _ in c['g']]
    f = [a for a in ('passaporte', 'seguro', 'volta', 'dinheiro', 'multa') if c[a].get('nc')] + [a for a in ('vac', 'forms') if c.get(a + 'nc')]
    np = sum(len(q.split()) for r, q in c['g'] if r['r'] == 'unconfirmed')
    nc[k] = (f, np)
    for a in ('passaporte', 'seguro', 'volta', 'dinheiro', 'multa'): assert c[a].get('nc') or c[a]['fonte']['url'], (k, a)
json.dump({'v': N, 'gerado': HOJE, 'credito': 'Pesquisa da WAS em fontes oficiais, com endereço e data em cada campo', 'p': P}, open(f'{OUT}/territorios-{N}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# geometria
iso = lambda p: {'Kosovo': 'xk'}.get(p.get('NAME'), (p.get('ISO_A2_EH') or p.get('ISO_A2') or '').lower())
le = lambda n: json.load(open(f'{NE}/{n}.geojson', encoding='utf-8'))['features']
f50, mu = le('50m_admin_0_countries'), le('10m_admin_0_map_units')
tem = {iso(f['properties']) for f in f50}
extra = {}
for f in mu:
    k = iso(f['properties'])
    if k in P and k not in tem: extra.setdefault(k, []).append(shape(f['geometry']).buffer(0))
extra = {k: unary_union(v) for k, v in extra.items()}
feats = []
for f in f50:
    g = shape(f['geometry']).buffer(0)
    for e in extra.values():
        if g.intersects(e): g = g.difference(e.buffer(0.12))
    if not g.is_empty: feats.append({'type': 'Feature', 'properties': {'ISO_A2_EH': iso(f['properties']), 'NAME': f['properties'].get('NAME')}, 'geometry': mapping(g)})
for k, g in extra.items(): feats.append({'type': 'Feature', 'properties': {'ISO_A2_EH': k}, 'geometry': mapping(g)})
def r(c): return [round(c[0], 2), round(c[1], 2)] if isinstance(c[0], (int, float)) else [r(x) for x in c]
fs, pts = [], []
for k in P:
    g = unary_union([shape(f['geometry']) for f in feats if f['properties']['ISO_A2_EH'] == k])
    if g.is_empty: print('sem contorno:', k); continue
    x0, y0, x1, y1 = g.bounds; s = max(x1 - x0, y1 - y0)
    g = g.simplify(0.05 if s > 20 else 0.01 if s > 2 else 0.002)
    fs.append({'type': 'Feature', 'properties': {'iso': k}, 'geometry': {'type': g.geom_type, 'coordinates': r(json.loads(json.dumps(mapping(g)['coordinates'])))}})
json.dump({'type': 'FeatureCollection', 'fonte': 'Natural Earth 1:50m e 1:10m (domínio público)', 'features': fs}, open(f'{OUT}/territorios-{N}.geojson', 'w', encoding='utf-8'), separators=(',', ':'))
with tempfile.TemporaryDirectory() as t:
    json.dump({'features': feats}, open(t + '/ne.json', 'w')); json.dump({k: 1 for k in P}, open(t + '/q.json', 'w'))
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'minimapas.py'), t + '/ne.json', t + '/q.json', f'{OUT}/minimapas-territorios-{N}.json'], check=True)
for a in ('territorios-%d.json', 'territorios-%d.geojson', 'minimapas-territorios-%d.json'): print(a % N, os.path.getsize(f'{OUT}/' + a % N))
print(len(P), 'territórios; total', 199 + len(P))
for k, (f, n) in nc.items(): print(f'{k}: campos sem fonte aberta {f}; passaportes não confirmados {n} de {len(TODOS)}')
