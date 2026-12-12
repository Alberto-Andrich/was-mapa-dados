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
def _partes_pc(r):
    """pc = [[estilo, n_pontos], ...]: o traçado do mapa é feito de partes separadas (ida/volta, terra/navio); não ligar uma parte à seguinte."""
    P = r['pts']
    if not r.get('pc'): return [P]
    out, s = [], 0
    for _, c in r['pc']: out.append(P[s:s + c]); s += c
    return [x for x in out if len(x) > 1]
MR = {r['id']: _partes_pc(r) for r in json.load(open(f'{R}/mapa-rotas.json'))['rotas'] if r.get('pts')}  # traçado do Mapa da aventura (o mesmo que o mapa desenha), já dividido nas partes de 'pc'
LUG = json.load(open(f'{R}/globo-tempo/lugares-fatos.json'))['f']  # lugar dos fatos sem ponto (precisão e/c/r/a/s/g)
FORA = ('nasc', 'morte')  # nascimentos e mortes: ficam de fora por enquanto; depois viram uma camada própria
def q(a, n=2): return [round(a[0], n), round(a[1], n)]
def rdp(line, eps=0.03):
    """Douglas-Peucker (eps em graus, ~3 km): mantém cabos, estreitos e o contorno da costa e tira só os pontos quase alinhados.
    Antes o globo usava simp(0,35°), que pulava pontos e fazia as rotas de navio cortarem penínsulas."""
    if len(line) < 3: return [q(p) for p in line]
    mark = [False] * len(line); mark[0] = mark[-1] = True; st = [(0, len(line) - 1)]
    while st:
        i, j = st.pop(); (x1, y1), (x2, y2) = line[i], line[j]; dx, dy = x2 - x1, y2 - y1; L2 = dx * dx + dy * dy
        best, bk = -1.0, -1
        for k in range(i + 1, j):
            x, y = line[k]
            t = 0 if L2 == 0 else max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / L2))
            dd = ((x - x1 - t * dx) ** 2 + (y - y1 - t * dy) ** 2) ** .5
            if dd > best: best, bk = dd, k
        if best > eps: mark[bk] = True; st += [(i, bk), (bk, j)]
    return [q(p) for p, m in zip(line, mark) if m]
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
def desenrola(pts):
    """Igual ao rtDesenrola do mapa-aventura: deixa a longitude contínua (sem pulos de 360°)."""
    o = []; p = None
    for x, y in pts:
        if p is not None:
            while x - p > 180: x -= 360
            while x - p < -180: x += 360
        o.append([x, y]); p = x
    return o
def densa(pts, passo=2.0):
    """Insere pontos pelo arco de círculo máximo a cada ~2°: no globo, as rotas sobre o polo passam por cima dele em vez de contorná-lo."""
    import math
    def v(p):
        lo, la = math.radians(p[0]), math.radians(p[1]); return (math.cos(la)*math.cos(lo), math.cos(la)*math.sin(lo), math.sin(la))
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        A, B = v(a), v(b); d = math.acos(max(-1, min(1, sum(x*y for x, y in zip(A, B)))))
        n = int(math.degrees(d) // passo)
        if n >= 1 and d > 1e-9:
            for k in range(1, n + 1):
                t = k / (n + 1); s1 = math.sin((1 - t) * d) / math.sin(d); s2 = math.sin(t * d) / math.sin(d)
                x, y, z = (s1*A[i] + s2*B[i] for i in range(3))
                out.append([round(math.degrees(math.atan2(y, x)), 3), round(math.degrees(math.atan2(z, math.hypot(x, y))), 3)])
        out.append(b)
    return out
def partes180(u):
    """Igual ao rtPartes do mapa-aventura: corta a linha contínua onde ela passa de um 'mundo' (-180..180) para o seguinte."""
    import math
    k = lambda x: math.floor((x + 180) / 360); cl = lambda y: y  # no globo não se corta a latitude em 85° (isso é só do mapa plano)
    segs = []; cur = []
    for i, (x, y) in enumerate(u):
        if i:
            x0, y0 = u[i-1]; k0, k1 = k(x0), k(x)
            if k0 != k1:
                b = (k1 if k1 > k0 else k0) * 360 - 180; t = (b - x0) / (x - x0); yb = y0 + t * (y - y0)
                cur.append([b - k0 * 360, cl(yb)]); segs.append(cur); cur = [[b - k1 * 360, cl(yb)]]
        cur.append([x - k(x) * 360, y])
    if len(cur) > 1: segs.append(cur)
    return [s for s in segs if len(s) > 1]
def quatro(arr):
    a = list(arr[:3]); return a + [FR.get(fnv(a[0]), a[0])]

# ---------- paradas das rotas (globo 1.7.2): st = [[lon, lat, fração do caminho, nome], ...] na ordem da rota ----------
# nome = texto quando é igual nas 4 línguas, senão [pt, en, es, fr]. A fração é medida como no globo (geoRota: dx escalado por cos(lat)),
# no ponto mais próximo do traçado já simplificado, andando sempre para a frente (rotas de ida e volta não confundem a volta com a ida).
try:
    PAR = json.load(open(f'{R}/rotas-paradas.json'))['paradas']
except Exception:
    PAR = {}
def paradas_rota(rid, g, maxi=12):
    import math
    S = PAR.get(rid) or []
    if not S or not g: return None
    seg, tot = [], 0.0
    for l in g:
        for a, b in zip(l, l[1:]):
            dx = (b[0] - a[0]) * math.cos(math.radians((a[1] + b[1]) / 2)); dy = b[1] - a[1]; d = math.hypot(dx, dy)
            seg.append((a, b, tot, d)); tot += d
    if tot <= 0: return None
    def perto(p, k0):
        best = None
        for k in range(k0, len(seg)):
            a, b, acc, d = seg[k]; c = math.cos(math.radians(p[1]))
            ax = ((a[0] - p[0] + 540) % 360 - 180) * c; ay = a[1] - p[1]; bx = ((b[0] - p[0] + 540) % 360 - 180) * c; by = b[1] - p[1]
            vx, vy = bx - ax, by - ay; L2 = vx * vx + vy * vy; tt = 0 if L2 == 0 else max(0, min(1, -(ax * vx + ay * vy) / L2))
            e = math.hypot(ax + tt * vx, ay + tt * vy)
            if best is None or e < best[0] - 1e-9: best = (e, k, acc + tt * d)
        return best
    out, k0 = [], 0
    for s in S:
        b = perto(s, k0)
        if b is None or b[0] > 3: b = perto(s, 0)  # parada fora da ordem: procura no traçado inteiro
        if b is None: continue
        if b[0] <= 3: k0 = b[1]
        nm = s[3] if isinstance(s[3], dict) else {'pt': s[3]}
        v = [nm.get(x) or nm.get('pt') or '' for x in ('pt', 'en', 'es', 'fr')]
        out.append([round(s[0], 3), round(s[1], 3), round(min(1, b[2] / tot), 4), v[0] if len(set(v)) == 1 else v, s[2]])
    if len(out) > maxi:  # muitas paradas: fica o início, o fim e as de meio mais espaçadas
        ini = [o for o in out if o[4] in ('i', 'f')]; meio = [o for o in out if o[4] not in ('i', 'f')]; n = max(0, maxi - len(ini))
        meio = [meio[round(j * (len(meio) - 1) / max(1, n - 1))] for j in range(n)] if n else []
        keep = {id(o) for o in ini + meio}; out = [o for o in out if id(o) in keep]
    return [o[:4] for o in out] or None
itens = []
for i in D['itens']:
    o = None
    if i['k'] == 'rota' and i['id'][2:] in RI:
        r = RI[i['id'][2:]]
        g = [rdp(l, 0.03) for parte in MR[r['id']] for l in partes180(desenrola(densa(parte)))] if r['id'] in MR else [p for l in r['g'] if len(l) > 1 for p in corta(simp(l))]
        g = [l for l in g if len(l) > 1]
        if g: o = {'g': g, 'c': r['c']}
        if g and paradas_rota(r['id'], g): o['st'] = paradas_rota(r['id'], g)  # paradas da rota (globo 1.7.2)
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
    if i.get('th2'): o['th2'] = list(i['th2'])  # camadas secundárias (opcional; ex.: voos polares = polos + ceu)
    if i.get('per'): o['per'] = quatro(i['per'])
    elif i.get('dl'): o['per'] = quatro(i['dl'])
    elif 'd' in i: o['d'] = i['d']
    if d.get('x'):
        x = d['x']; o['x'] = x[:4] if len(x) > 3 else quatro(x)
    itens.append(o)
itens.sort(key=lambda o: o['y'])
out = {'v': 1, 'temas': D['temas'], 'eras': D['eras'], 'itens': itens}  # temas: lista de camadas (a última é 'ciencia')
p = f'{R}/globo-tempo/globo-tempo-dados.json'
json.dump(out, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(itens), 'itens,', os.path.getsize(p)//1024, 'KB')
