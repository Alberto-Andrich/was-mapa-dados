"""Mapa SVG simples para perfis de Grandes exploradores (13/12/2026, lote A2).
Fundo Natural Earth (v1/mapa-base-natural-earth.json). Projeções: 'merc' (Mercator) e 'sul' (estereográfica polar sul).
Uso: svg(spec) -> str. spec = dict(proj, bbox=(lon0,lon1,lat0,lat1) ou raio (sul), W, rotas=[[(lon,lat)...]], pts=[(lon,lat,rotulo,ancora)], titulo)."""
import json, math, os
BASE = json.load(open(os.path.join(os.path.dirname(__file__), '..', '..', 'v1', 'mapa-base-natural-earth.json')))

def _merc(lat): lat = max(min(lat, 85), -85); return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))

def proj_fn(s):
    W = s.get('W', 1000)
    if s['proj'] == 'sul':
        R = s['raio']  # graus de colatitude visíveis a partir do polo
        H = W
        def f(lon, lat):
            c = 90 + lat  # distância do polo sul em graus
            r = math.tan(math.radians(c) / 2) / math.tan(math.radians(R) / 2) * (W / 2)
            a = math.radians(lon)
            return W / 2 + r * math.sin(a), H / 2 - r * math.cos(a)  # 0° em cima
        return f, W, H
    lon0, lon1, lat0, lat1 = s['bbox']
    y0, y1 = _merc(lat0), _merc(lat1)
    H = round(W * (y1 - y0) / (lon1 - lon0))
    def f(lon, lat):
        if s.get('wrap') and lon < lon0: lon += 360
        return (lon - lon0) / (lon1 - lon0) * W, (y1 - _merc(lat)) / (y1 - y0) * H
    return f, W, H

def _rings(geom):
    t = geom['type']; c = geom['coordinates']
    if t == 'Polygon': return c
    if t == 'MultiPolygon': return [r for p in c for r in p]
    if t == 'LineString': return [c]
    if t == 'MultiLineString': return c
    return []

def _path(f, ring, close, wrap, s):
    if s['proj'] == 'sul' and min(p[1] for p in ring) > -90 + s['raio'] + 6: return ''
    pts = []
    for lon, lat in ring:
        if s['proj'] == 'merc' and wrap and lon < s['bbox'][0]: lon += 360
        pts.append(f(lon, lat))
    # descarta anéis totalmente fora
    W, H = s['_W'], s['_H']
    if all(x < -50 or x > W + 50 or y < -50 or y > H + 50 for x, y in pts): return ''
    # quebra saltos (antimeridiano)
    segs = [[]]; prev = None
    for x, y in pts:
        if s['proj'] == 'merc' and prev is not None and abs(x - prev[0]) > W * 0.5: segs.append([])
        segs[-1].append(f'{x:.1f},{y:.1f}'); prev = (x, y)
    segs = [g for g in segs if len(g) > 1]
    if not segs: return ''
    z = 'Z' if close and len(segs) == 1 else ''
    return ' '.join('M' + ' L'.join(g) + z for g in segs)

def svg(s):
    f, W, H = proj_fn(s); s['_W'], s['_H'] = W, H
    wrap = s.get('wrap', False)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{s["titulo"]}"><title>{s["titulo"]}</title>',
         f'<rect width="{W}" height="{H}" fill="#0f1c28"/>']
    for layer, fill, stroke, close in (('land', '#2a3644', '#3e4f61', True), ('ice', '#c9d4de', '#c9d4de', True), ('lakes', '#0f1c28', 'none', True)):
        ds = []
        for ft in BASE[layer]['features']:
            for ring in _rings(ft['geometry']):
                d = _path(f, ring, close, wrap, s)
                if d: ds.append(d)
        if ds:
            op = ''
            sw = '1.6' if layer == 'ice' else '0.6'
            o.append(f'<path d="{" ".join(ds)}" fill="{fill}"{op} stroke="{stroke}" stroke-width="{sw}"/>')
        if layer == 'ice' and s['proj'] == 'sul':
            cx, cy = f(0, -90); ex, ey = f(0, -83.5); r = abs(ey - cy)
            o.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#c9d4de"/>')
    for rota in s.get('rotas', []):
        pts = [f(lon, lat) for lon, lat in rota]
        o.append('<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '" fill="none" stroke="#e0473a" stroke-width="3" stroke-dasharray="' + ('8 5' if s.get('tracejado') else 'none') + '" stroke-linecap="round" stroke-linejoin="round"/>')
    for p in s.get('pts', []):
        lon, lat, rot = p[0], p[1], p[2]; anc = p[3] if len(p) > 3 else 'r'
        x, y = f(lon, lat)
        if len(p) > 4 and p[4]:  # 16/12: rótulo deslocado (lon, lat) com linha-guia, para pontos muito próximos
            lx, ly = f(p[4][0], p[4][1])
            o.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="#9fb0c2" stroke-width="1.3"/>')
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#fff" stroke="#e0473a" stroke-width="2.2"/>')
            ta = {'r': 'start', 'l': 'end', 'c': 'middle'}[anc[0]]; ddx = {'r': 4, 'l': -4, 'c': 0}[anc[0]]
            o.append(f'<text x="{lx + ddx:.1f}" y="{ly + 6:.1f}" font-family="Lato,Arial,sans-serif" font-size="17" font-weight="700" fill="#ffffff" text-anchor="{ta}" paint-order="stroke" stroke="#0f1c28" stroke-width="4">{rot}</text>')
            continue
        dx, ta = {'r': (10, 'start'), 'l': (-10, 'end'), 'c': (0, 'middle')}[anc[0]]
        dy = {'': 5, 'u': -10, 'd': 20}[anc[1:] if len(anc) > 1 else '']
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.5" fill="#fff" stroke="#e0473a" stroke-width="2.5"/>')
        o.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" font-family="Lato,Arial,sans-serif" font-size="17" font-weight="700" fill="#ffffff" text-anchor="{ta}" paint-order="stroke" stroke="#0f1c28" stroke-width="4">{rot}</text>')
    o.append(f'<text x="{W - 12}" y="{H - 12}" font-family="Lato,Arial,sans-serif" font-size="13" fill="#9fb0c2" text-anchor="end">WAS · Natural Earth</text>')
    o.append('</svg>')
    return '\n'.join(o)
