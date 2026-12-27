"""Distância de um ponto à terra (Natural Earth 1:10 milhões, domínio público). dist(lng, lat) -> (km até a terra, km até a costa se estiver em terra).
Baixar antes para /tmp/t/ne: ne_10m_land.geojson e ne_10m_minor_islands.geojson (github.com/nvkelso/natural-earth-vector, pasta geojson)."""
import json, math
from shapely.geometry import shape, Point
from shapely.ops import nearest_points, transform
G = [p for n in ('ne_10m_land', 'ne_10m_minor_islands') for f in json.load(open(f'/tmp/t/ne/{n}.geojson'))['features'] for g in [shape(f['geometry'])] for p in (g.geoms if g.geom_type == 'MultiPolygon' else [g])]
def km(a, b): return math.hypot((a[0] - b[0]) * math.cos(math.radians((a[1] + b[1]) / 2)), a[1] - b[1]) * 111.2
def dist(x, y):
    x = (x + 180) % 360 - 180; p = Point(x, y); k = max(.05, math.cos(math.radians(y))); m = (1e9, None)
    for g in G:
        a, b, c, d = g.bounds
        if x < a - 3 / k or x > c + 3 / k or y < b - 3 or y > d + 3: continue
        if g.contains(p): return 0, g
        q = transform(lambda u, v: (u * k, v), g); r = nearest_points(q, Point(x * k, y))[0]; m = min(m, (km((r.x / k, r.y), (x, y)), g), key=lambda t: t[0])
    return m
