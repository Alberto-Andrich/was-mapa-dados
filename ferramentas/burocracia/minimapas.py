#!/usr/bin/env python3
"""Mini mapas de localização dos cards da Burocracia (pedido do Alberto, 21/12/2026 08h13).
Para cada país: um recorte do continente com o país em destaque e os vizinhos com as fronteiras.
Fonte: Natural Earth 1:50m admin 0 (domínio público).
Uso: python3 -I minimapas.py ne_50m_admin_0_countries.geojson v1/burocracia/silhuetas.json v1/burocracia/minimapas-v1.json
Saída: {iso: [W, H, caminho_dos_vizinhos, caminho_do_país, raio_do_anel_ou_0, cx, cy]} numa grade de W x H (W=120, H=90).
"""
import json, math, sys
from shapely.geometry import shape, box, Polygon, MultiPolygon
from shapely.affinity import translate

ne, quer_f, out = sys.argv[1:4]
quer = set(json.load(open(quer_f, encoding='utf-8')))
W, H = 120, 90

feats = []
for f in json.load(open(ne, encoding='utf-8'))['features']:
    p = f['properties']
    iso = (p.get('ISO_A2_EH') or p.get('ISO_A2') or '').lower()
    if iso in ('-99', ''):
        iso = {'Kosovo': 'xk', 'N. Cyprus': 'zz-cy', 'Somaliland': 'zz-so'}.get(p.get('NAME'), '')
    feats.append((iso, shape(f['geometry']).buffer(0)))

# o Natural Earth repete o código de alguns países em ilhas e territórios (ex.: AU nas ilhas Ashmore e Cartier):
# junta todas as partes com o mesmo código num só país, para um não sobrescrever o outro
from shapely.ops import unary_union
_g = {}
for iso, g in feats:
    _g.setdefault(iso, []).append(g)
feats = [(iso, unary_union(gs) if len(gs) > 1 else gs[0]) for iso, gs in _g.items()]

def partes(g):
    return list(g.geoms) if isinstance(g, MultiPolygon) else [g]

SO_PRINCIPAL = {'us': 1}  # EUA: só os 48 estados contíguos no recorte (Alasca e Havaí ficam fora)
iso_atual = ['']

def regiao_principal(g):
    """Parte maior do país + partes próximas (descarta territórios distantes, como a Guiana Francesa)."""
    ps = sorted(partes(g), key=lambda q: -q.area)
    m = ps[0]
    x0, y0, x1, y1 = m.bounds
    s = max(x1 - x0, y1 - y0, 2.0)
    keep = [m]
    if SO_PRINCIPAL.get(iso_atual[0]):
        return m
    for q in ps[1:]:
        if q.distance(m) <= 0.6 * s:
            keep.append(q)
    return MultiPolygon(keep) if len(keep) > 1 else m

def polys(c):
    if c.is_empty: return []
    if c.geom_type in ('Polygon', 'MultiPolygon'): return [c]
    if c.geom_type == 'GeometryCollection': return [q for q in c.geoms if q.geom_type in ('Polygon', 'MultiPolygon')]
    return []

def path(g, fx, fy):
    out = []
    for q in partes(g):
        if q.is_empty or q.geom_type != 'Polygon':
            continue
        for ring in [q.exterior] + list(q.interiors):
            pts = []
            last = None
            for x, y in ring.coords:
                pt = (round(fx(x)), round(fy(y)))
                if pt != last:
                    pts.append(pt); last = pt
            if len(pts) < 3:
                continue
            s = 'M%d %d' % pts[0] + 'l'
            px, py = pts[0]
            for x, y in pts[1:]:
                dx, dy = x - px, y - py
                s += ('%d' % dx) + ('%d' % dy if dy < 0 else ' %d' % dy) + ' '
                px, py = x, y
            out.append(s.rstrip() + 'z')
    return ''.join(out)

res = {}
for iso, g in feats:
    if iso not in quer:
        continue
    iso_atual[0] = iso
    gx = g.bounds
    if gx[2] - gx[0] > 180:  # cruza o antimeridiano (ex.: Fiji, Rússia)
        g = MultiPolygon([translate(q, 360, 0) if q.bounds[2] < 0 else q for q in partes(g)])
    reg = regiao_principal(g)
    x0, y0, x1, y1 = reg.bounds
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    k = max(math.cos(math.radians(min(abs(cy), 75))), 0.25)  # equirretangular com escala no centro
    w, h = (x1 - x0) * k, (y1 - y0)
    span = max(w / (W / H), h)          # altura em graus que cabe o país
    vh = max(span / 0.42, 6.0)          # o país ocupa ~40% da altura; mínimo 6° para pequenos
    vh = min(vh, 120.0)
    vw = vh * W / H
    lx0, lx1 = cx - vw / 2 / k, cx + vw / 2 / k
    ly0, ly1 = max(cy - vh / 2, -89.9), min(cy + vh / 2, 89.9)
    fx = lambda x: (x - lx0) * k / vw * W
    fy = lambda y: (ly1 - y) / vh * H
    tol = vh / 200
    view = box(lx0, ly0, lx1, ly1)
    viz = []
    for iso2, g2 in feats:
        if iso2 == iso:
            continue
        for dx in (0, 360, -360):
            gg = translate(g2, dx, 0) if dx else g2
            if not gg.intersects(view):
                continue
            c = gg.intersection(view).simplify(tol, preserve_topology=True)
            if not c.is_empty:
                viz.append(c)
    vizp = ''.join(path(q, fx, fy) for c in viz for q in polys(c))
    pc = g.intersection(view).simplify(tol, preserve_topology=True)
    paisp = ''.join(path(q, fx, fy) for q in polys(pc))
    # anel para países pequenos (menos de ~6 unidades na tela)
    sw, sh = w / vw * W, h / vh * H
    anel = 0
    if max(sw, sh) < 10:
        anel = round(max(sw, sh) / 2 + 4)
    res[iso] = [W, H, vizp, paisp, anel, round(fx(cx)), round(fy(cy))]

faltam = sorted(quer - set(res))
json.dump(res, open(out, 'w', encoding='utf-8'), separators=(',', ':'))
import os
print(len(res), 'países;', os.path.getsize(out) // 1024, 'KB; faltam:', faltam)
