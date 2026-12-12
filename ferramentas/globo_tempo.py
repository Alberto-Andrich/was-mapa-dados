"""Gera v1/globo-tempo/globo-tempo-dados.json a partir da Linha do tempo e das rotas do Mapa da aventura.
Itens com lugar: rotas (k=rota, id x-<rota>, traçado de rotas-indice.json), fatos com ponto (campo p) e fatos com lugar em globo-tempo/lugares-fatos.json (campo pr = precisão, quando não é exata).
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
LUG = json.load(open(f'{R}/globo-tempo/lugares-fatos.json'))['f']  # lugar dos fatos sem ponto (precisão e/c/r/a/s/g)
FORA = ('nasc', 'morte')  # nascimentos e mortes: ficam de fora por enquanto; depois viram uma camada própria
def q(a, n=2): return [round(a[0], n), round(a[1], n)]
def simp(line, tol=0.5):
    out = [line[0]]
    for p in line[1:-1]:
        if abs(p[0]-out[-1][0]) + abs(p[1]-out[-1][1]) >= tol: out.append(p)
    out.append(line[-1]); return [q(p) for p in out]
def corta(line):
    """Divide a linha onde ela cruza o meridiano de 180°: sem isso o globo liga os dois lados pelo caminho longo e desenha um 'paralelo' falso."""
    partes = [[line[0]]]
    for a, b in zip(line, line[1:]):
        if abs(b[0] - a[0]) > 180:
            b2 = b[0] + (360 if a[0] > 0 else -360)  # b no mesmo lado de a
            lado = 180 if a[0] > 0 else -180
            t = (lado - a[0]) / (b2 - a[0]) if b2 != a[0] else 0
            lat = round(a[1] + t * (b[1] - a[1]), 2)
            partes[-1].append([lado, lat]); partes.append([[-lado, lat]])
        partes[-1].append(b)
    return [p for p in partes if len(p) > 1]
def quatro(arr):
    a = list(arr[:3]); return a + [FR.get(fnv(a[0]), a[0])]
itens = []
for i in D['itens']:
    o = None
    if i['k'] == 'rota' and i['id'][2:] in RI:
        r = RI[i['id'][2:]]
        g = [p for l in r['g'] if len(l) > 1 for p in corta(simp(l))]
        if g: o = {'g': g, 'c': r['c']}
    elif i['k'] in FORA:
        continue
    elif 'p' in i:
        o = {'p': q(i['p'], 3)}
    elif i['id'] in LUG and LUG[i['id']][2] != 'g':
        L = LUG[i['id']]; o = {'p': q(L[:2], 3)}
        if L[2] != 'e': o['pr'] = L[2]
    if not o: continue
    d = det.get(i['id'], {})
    tt = d.get('h') or i['t']
    o.update({'id': i['id'], 'y': i['y'], 'y2': i.get('y2', i['y']), 'k': i['k'], 'th': i['th'], 'imp': i['imp'],
              't': quatro(tt) if len(tt) < 4 else tt[:4]})
    if i.get('per'): o['per'] = quatro(i['per'])
    elif i.get('dl'): o['per'] = quatro(i['dl'])
    elif 'd' in i: o['d'] = i['d']
    if d.get('x'):
        x = d['x']; o['x'] = x[:4] if len(x) > 3 else quatro(x)
    itens.append(o)
itens.sort(key=lambda o: o['y'])
out = {'v': 1, 'eras': D['eras'], 'itens': itens}
p = f'{R}/globo-tempo/globo-tempo-dados.json'
json.dump(out, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(itens), 'itens,', os.path.getsize(p)//1024, 'KB')
