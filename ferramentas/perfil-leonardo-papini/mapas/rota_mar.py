"""Refaz o traçado de 2022 só pelo mar: python3 -B rota_mar.py -> rota-2022-mar.json (a rota-2022.json, do SVG, cortava terra).
Pontos de passagem ligados pelo caminho mais curto na água, longe da costa quando dá (Dijkstra numa grade feita do mar do próprio mapa, v1/mini/mini-base.json).
Exceção: o canal do Panamá, que no mapa é terra. A conferência usa a mesma curva do mapa (função suave do script, com 8 passos)."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
AQ = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(AQ, '..', '..', '..')
MAR = [f['geometry'] for f in json.load(open(os.path.join(R, 'v1/mini/mini-base.json')))['ocean']['features']]
POL = [p for g in MAR for p in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates'])]
def grade(o, l, s, n, px, py):  # máscara do mar: px e py em graus
    W, H = round((l - o) / px), round((n - s) / py); im = Image.new('1', (W, H), 0); d = ImageDraw.Draw(im); f = lambda r: [((x - o) / px, (n - y) / py) for x, y in (q[:2] for q in r)]
    for p in POL:
        xs = [q[0] for q in p[0]]; ys = [q[1] for q in p[0]]
        if max(xs) < o or min(xs) > l or max(ys) < s or min(ys) > n: continue
        q = Image.new('1', (W, H), 0); e = ImageDraw.Draw(q); e.polygon(f(p[0]), fill=1, outline=1)
        for h in p[1:]: e.polygon(f(h), fill=0)
        im.paste(1, (0, 0), q)
    return np.array(im)
def caminho(vias, cx, longe):  # vias: pontos; cx: caixa e passo; longe: km a partir dos quais a costa não pesa mais
    o, l, s, n, px, py = cx; m = grade(*cx); H, W = m.shape; lat = n - (np.arange(H) + .5) * py; kx = 111.2 * np.cos(np.radians(lat)) * px; ky = 111.2 * py
    dc = distance_transform_edt(m, sampling=(ky, float(np.median(kx)))); custo = 1 + 6 * np.clip(1 - dc / longe, 0, 1) ** 2
    idx = np.arange(H * W).reshape(H, W); A, B, V = [], [], []
    for di, dj in ((0, 1), (1, 0), (1, 1), (1, -1), (1, 2), (2, 1), (1, -2), (2, -1)):
        a = (slice(0, H - di), slice(max(0, -dj), W - max(0, dj))); b = (slice(di, H), slice(max(0, dj), W + min(0, dj))); ok = m[a] & m[b]
        d = np.hypot(di * ky, (dj * kx[:H - di])[:, None] * np.ones(ok.shape)); A.append(idx[a][ok]); B.append(idx[b][ok]); V.append((d * (custo[a] + custo[b]) / 2)[ok])
    G = coo_matrix((np.concatenate(V), (np.concatenate(A), np.concatenate(B))), shape=(H * W, H * W)).tocsr()
    def cel(x, y):
        i, j = int((n - y) / py), int((x - o) / px); ys, xs = np.where(m[max(0, i - 25):i + 26, max(0, j - 25):j + 26]); ys += max(0, i - 25); xs += max(0, j - 25); k = np.argmin(((ys - i) * ky) ** 2 + ((xs - j) * kx[i]) ** 2); return ys[k] * W + xs[k]
    out = []
    for a, b in zip(vias, vias[1:]):
        u, v = cel(*a), cel(*b); _, pr = dijkstra(G, directed=False, indices=u, return_predecessors=True); c = [v]
        while c[-1] != u: assert pr[c[-1]] >= 0, (a, b); c.append(pr[c[-1]])
        t = [[o + (q % W + .5) * px, n - (q // W + .5) * py] for q in c[::-1]]; out += t if not out else t[1:]
    return out
def dentro(r, x, y):
    c = False; j = len(r) - 1
    for i in range(len(r)):
        (xi, yi), (xj, yj) = r[i][:2], r[j][:2]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi: c = not c
        j = i
    return c
CX = [(min(q[0] for q in p[0]), max(q[0] for q in p[0]), min(q[1] for q in p[0]), max(q[1] for q in p[0])) for p in POL]
def mar(x, y): return any(a <= x <= b and c <= y <= d and dentro(p[0], x, y) and not any(dentro(h, x, y) for h in p[1:]) for p, (a, b, c, d) in zip(POL, CX))
def suave(P0, n=8):  # igual à do mini mapa (Catmull-Rom centrípeta)
    o = []; P = [P0[0]] + P0 + [P0[-1]]; D = lambda a, b: math.hypot(b[0] - a[0], b[1] - a[1]) ** .5 or 1e-6
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1:i + 3]; t1 = D(p0, p1); t2 = t1 + D(p1, p2); t3 = t2 + D(p2, p3)
        for j in range(n):
            t = t1 + (t2 - t1) * j / n; L = lambda a, b, ta, tb: [(tb - t) / (tb - ta) * a[k] + (t - ta) / (tb - ta) * b[k] for k in (0, 1)]
            o.append(L(L(L(p0, p1, 0, t1), L(p1, p2, t1, t2), 0, t2), L(L(p1, p2, t1, t2), L(p2, p3, t2, t3), t1, t3), t1, t2))
    return o + [P0[-1]]
def terra(ps, canal=True):  # pontos em terra na curva desenhada, amostrada a cada 2 km
    ruim = []
    for a, b in zip(ps, ps[1:]):
        k = max(1, int(math.hypot((b[0] - a[0]) * math.cos(math.radians(a[1])), b[1] - a[1]) * 111 / 2))
        for i in range(k + 1):
            x, y = a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k
            if canal and -80.05 < x < -79.3 and 8.75 < y < 9.5: continue
            if not mar(x, y): ruim.append((round(float(x), 2), round(float(y), 2)))
    return ruim
def enxuga(c, fixos, folga):  # menos pontos, sem deixar a curva entrar em terra
    def dp(a, b):
        if b - a < 2: return []
        (x0, y0), (x1, y1) = c[a], c[b]; q = math.cos(math.radians((y0 + y1) / 2)); vx, vy = (x1 - x0) * q, y1 - y0; n = math.hypot(vx, vy) or 1e-9
        ds = [abs(vx * (c[k][1] - y0) - vy * (c[k][0] - x0) * q) / n for k in range(a + 1, b)]; k = int(np.argmax(ds)); return [] if ds[k] < folga else dp(a, a + 1 + k) + [a + 1 + k] + dp(a + 1 + k, b)
    f = sorted(set([0, len(c) - 1] + [min(range(len(c)), key=lambda k: math.hypot(c[k][0] - x, c[k][1] - y)) for x, y in fixos])); ids = []
    for a, b in zip(f, f[1:]): ids += [a] + dp(a, b)
    return [c[k] for k in ids + [f[-1]]]
def media(c, w):  # tira os degraus da grade; as pontas ficam
    return [c[0]] + [[sum(p[k] for p in c[max(0, i - min(w, i, len(c) - 1 - i)):i + min(w, i, len(c) - 1 - i) + 1]) / (2 * min(w, i, len(c) - 1 - i) + 1) for k in (0, 1)] for i in range(1, len(c) - 1)] + [c[-1]]
ATL = (-90, -15, -20, 74, .1, .1); PAC = (-180, -75, 0, 66, .1, .1); ART = (-172, -52, 60, 76, .06, .025)
TRECHOS = [  # um por parada: (pontos de passagem, caixa da grade, km de folga da costa, simplificação em graus)
    ([(-38.52, -13.02), (-35.05, -5.75)], ATL, 90, .1), ([(-35.05, -5.75), (-50, 7.5), (-66, 14), (-79.92, 9.42)], ATL, 120, .12),
    ([(-79.52, 8.88), (-83, 6), (-120, 13.5), (-155.0, 19.78)], PAC, 120, .12), ([(-155.0, 19.78), (-160, 27), (-164.9, 54.1)], PAC, 150, .12), ([(-164.9, 54.1), (-166.4, 54.15)], PAC, 20, .05), ([(-166.4, 54.15), (-170, 59), (-165.5, 64.42)], PAC, 90, .1),
    ([(-165.5, 64.42), (-168.6, 65.75), (-157, 71.7), (-137, 70.0), (-117, 69.6), (-105.1, 69.03)], ART, 25, .04),
    ([(-105.1, 69.03), (-97.6, 68.53), (-95.45, 68.9), (-96.8, 71.2), (-96, 73.2), (-80, 74.1), (-62, 71.0)], ART, 25, .04),
    ([(-62, 71.0), (-55.5, 65.5), (-50, 60.5), (-28.9, 38.6)], ATL, 120, .12), ([(-28.9, 38.6), (-27.5, 20), (-32.0, -5), (-38.52, -13.02)], ATL, 150, .12)]
if __name__ == '__main__':
    todo = []
    for vias, cx, longe, folga in TRECHOS:
        cru = caminho(vias, cx, longe)
        for w in (40, 25, 15, 8, 4, 2):  # a média mais larga que não encosta em terra
            c = media(cru, w)
            if not terra(c): break
        r = enxuga(c, [vias[0], vias[-1]], folga)
        while terra(suave(r)) and folga > .004: folga /= 2; r = enxuga(c, [vias[0], vias[-1]], folga)
        print(vias[0], '->', vias[-1], 'média', w, len(r), 'pontos; em terra:', len(terra(suave(r)))); todo += r if not todo or vias[0] == (-79.52, 8.88) else r[1:]
    todo = [[round(x, 3), round(y, 3)] for x, y in todo]; t = terra(suave(todo)); print(len(todo), 'pontos; na curva inteira, em terra fora do canal:', len(t), t[:20])
    json.dump(todo, open(os.path.join(AQ, 'rota-2022-mar.json'), 'w'))
