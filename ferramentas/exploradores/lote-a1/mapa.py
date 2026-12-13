"""Mapas SVG simples dos perfis de Grandes exploradores, lote A1 (13/12/2026: Weddell, Roosevelt, Bonpland, Johansen).
mapa(arquivo, proj, rotas, pontos) -> grava SVG. proj: 'eq' (equiretangular), 'ps'/'pn' (estereográfica polar sul/norte).
A extensão é calculada a partir dos pontos. Base: v1/mapa-base-natural-earth.json (Natural Earth, domínio público)."""
import json, math, html, os
from shapely.geometry import shape, box
from shapely.ops import transform
R = os.path.dirname(os.path.abspath(__file__)) + '/../../../v1/'
BASE = json.load(open(R + 'mapa-base-natural-earth.json'))
W, H = 1000, 640


def proj_fn(proj, lat0=0):
    if proj == 'eq':
        k = math.cos(math.radians(lat0))
        return lambda lon, lat: (lon * k, -lat)
    s = -1 if proj == 'ps' else 1
    def f(lon, lat):
        lat = max(min(lat, 89.999), -89.999)
        c = math.tan(math.radians(45 - s * lat / 2))
        a = math.radians(lon)
        return (c * math.sin(a), (c * math.cos(a)) * (1 if s == 1 else -1))
    return f


def mapa(arq, proj, rotas, pontos, lat0=0, rot=0, pad=0.18, extra=()):
    f = proj_fn(proj, lat0)
    P = lambda lon, lat: f(((lon + rot + 180) % 360) - 180 if proj != 'eq' else lon, lat)
    xy = [P(a, b) for r in rotas for a, b in r['pts']] + [P(p[0], p[1]) for p in pontos] + [P(a, b) for a, b in extra]
    xs = [p[0] for p in xy]; ys = [p[1] for p in xy]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    dx, dy = (x1 - x0) or 1, (y1 - y0) or 1
    x0 -= dx * pad; x1 += dx * pad; y0 -= dy * pad; y1 += dy * pad
    if (x1 - x0) / (y1 - y0) < W / H:
        c = (x0 + x1) / 2; half = (y1 - y0) * W / H / 2; x0, x1 = c - half, c + half
    else:
        c = (y0 + y1) / 2; half = (x1 - x0) * H / W / 2; y0, y1 = c - half, c + half
    sc = W / (x1 - x0)
    T = lambda x, y: ((x - x0) * sc, (y - y0) * sc)
    def tco(xs, ys, z=None):
        o = [T(*P(a, b)) for a, b in zip(xs, ys)]
        return [p[0] for p in o], [p[1] for p in o]
    clip = box(-5, -5, W + 5, H + 5)
    def path(g):
        if g.is_empty: return ''
        t = g.geom_type
        if t == 'Polygon':
            return ''.join('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in r.coords) + 'Z' for r in [g.exterior, *g.interiors])
        if t == 'LineString':
            return 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in g.coords)
        if hasattr(g, 'geoms'):
            return ''.join(path(p) for p in g.geoms)
        return ''
    hemi = box(-180, -90, 180, -10) if proj == 'ps' else box(-180, 10, 180, 90) if proj == 'pn' else box(-180, -90, 180, 90)
    def layer(name, fill, stroke, sw, linhas=False):
        ps = []
        for ft in BASE[name]['features']:
            try:
                g = shape(ft['geometry']).intersection(hemi)
                if g.is_empty: continue
                tg = transform(tco, g)
                if not linhas: tg = tg.buffer(0)
                tg = tg.intersection(clip)
            except Exception:
                continue
            d = path(tg)
            if d: ps.append(d)
        if not ps: return ''
        return f'<path d="{"".join(ps)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" fill-rule="evenodd"/>'
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Lato,Helvetica,Arial,sans-serif">',
         f'<rect width="{W}" height="{H}" fill="#dde6ec"/>',
         layer('land', '#f3eee3', '#9aa6ae', 0.8), layer('ice', '#ffffff', '#b9c6ce', 0.5),
         layer('shelves', '#eef3f6', '#b9c6ce', 0.5), layer('lakes', '#dde6ec', '#9aa6ae', 0.4),
         layer('rivers', 'none', '#a9bcc8', 0.7, True), layer('borders', 'none', '#c4bcae', 0.6, True)]
    for r in rotas:
        pts = [T(*P(a, b)) for a, b in r['pts']]
        d = 'M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        dash = ' stroke-dasharray="8 6"' if r.get('trac') else ''
        s.append(f'<path d="{d}" fill="none" stroke="#a3180f" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"{dash}/>')
    for p in pontos:
        x, y = T(*P(p[0], p[1])); lbl = html.escape(p[2]); anc = p[3] if len(p) > 3 else 'start'
        dx = {'start': 9, 'end': -9, 'middle': 0}[anc]; dy = 5 if anc != 'middle' else -11
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="#1a1d21" stroke="#fff" stroke-width="1.8"/>')
        s.append(f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" text-anchor="{anc}" font-size="17" font-weight="700" fill="#1a1d21" stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{lbl}</text>')
    s.append(f'<text x="{W-12}" y="{H-12}" text-anchor="end" font-size="13" fill="#5f6873">World Adventure Society · Natural Earth</text></svg>')
    open(arq, 'w').write('\n'.join(x for x in s if x))
