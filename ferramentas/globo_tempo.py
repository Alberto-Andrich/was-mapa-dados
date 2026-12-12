"""Gera v1/globo-tempo/globo-tempo-dados.json a partir da Linha do tempo e das rotas do Mapa da aventura.
Itens com lugar: rotas (k=rota, id x-<rota>, traçado de rotas-indice.json) e fatos com ponto (campo p).
Uso: python3 ferramentas/globo_tempo.py   (rodar de novo sempre que a Linha do tempo ou as rotas mudarem)"""
import json, os
R = os.path.join(os.path.dirname(__file__), '..', 'v1')
def fnv(s):
    h = 0x811c9dc5
    for b in s.encode(): h ^= b; h = (h * 16777619) & 0xffffffff
    return '%08x' % h
D = json.load(open(f'{R}/linha-do-tempo/linha-do-tempo-dados.json'))
det = json.load(open(f'{R}/linha-do-tempo/linha-do-tempo-detalhes.json'))['det']
FR = json.load(open(f'{R}/linha-do-tempo/linha-do-tempo-fr.json'))['t']
RI = {r['id']: r for r in json.load(open(f'{R}/rotas-indice.json'))['rotas']}
def q(a, n=2): return [round(a[0], n), round(a[1], n)]
def simp(line, tol=0.5):
    out = [line[0]]
    for p in line[1:-1]:
        if abs(p[0]-out[-1][0]) + abs(p[1]-out[-1][1]) >= tol: out.append(p)
    out.append(line[-1]); return [q(p) for p in out]
def quatro(arr):
    a = list(arr[:3]); return a + [FR.get(fnv(a[0]), a[0])]
itens = []
for i in D['itens']:
    o = None
    if i['k'] == 'rota' and i['id'][2:] in RI:
        r = RI[i['id'][2:]]
        g = [simp(l) for l in r['g'] if len(l) > 1]
        if g: o = {'g': g, 'c': r['c']}
    elif 'p' in i:
        o = {'p': q(i['p'], 3)}
    if not o: continue
    d = det.get(i['id'], {})
    tt = d.get('h') or i['t']
    o.update({'id': i['id'], 'y': i['y'], 'y2': i.get('y2', i['y']), 'k': i['k'], 'th': i['th'], 'imp': i['imp'],
              't': quatro(tt) if len(tt) < 4 else tt[:4]})
    if 'per' in i: o['per'] = quatro(i['per'])
    elif 'dl' in i: o['per'] = quatro(i['dl'])
    elif 'd' in i: o['d'] = i['d']
    if d.get('x'):
        x = d['x']; o['x'] = x[:4] if len(x) > 3 else quatro(x)
    itens.append(o)
itens.sort(key=lambda o: o['y'])
out = {'v': 1, 'eras': D['eras'], 'itens': itens}
p = f'{R}/globo-tempo/globo-tempo-dados.json'
json.dump(out, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(itens), 'itens,', os.path.getsize(p)//1024, 'KB')
