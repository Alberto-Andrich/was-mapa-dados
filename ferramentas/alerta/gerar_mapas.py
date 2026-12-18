# Alerta WAS: minimapas dos países (17/12/2026, pedido do Alberto 21h45: cada card do Alerta WAS com "um desenho de um mapa bem
# pequenininho, mostrando onde está o país"). Roda no GitHub Actions (.github/workflows/alerta-base.yml), que baixa o Natural Earth
# 1:50m (domínio público) e instala o shapely. Saída:
#   v1/alerta/mapas/<iso2>.svg  recorte da região, com o país em destaque (classes: o = mar, l = outros países, c = o país, r = anel)
#   v1/alerta/mapas/mundo.svg   mapa-múndi equiretangular 240x120 (para alertas sem país, com ponto posto pelo JS)
#   v1/alerta/paises-geo.json   ponto representativo de cada país [lon, lat] (para o ponto no mapa-múndi)
# Os SVG não têm cores: o JS põe o SVG dentro do card e o CSS pinta conforme o tema e a gravidade.
import json, math, os, sys
from shapely.geometry import shape, box, Polygon, MultiPolygon
from shapely.ops import unary_union

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NE = sys.argv[1] if len(sys.argv) > 1 else '/tmp/ne50.geojson'
OUT = os.path.join(RAIZ, 'v1/alerta/mapas'); os.makedirs(OUT, exist_ok=True)
PA = json.load(open(os.path.join(RAIZ, 'v1/alerta/paises.json')))['p']
W, H = 240, 140

feats = json.load(open(NE, encoding='utf-8'))['features']
geo = {}
for f in feats:
    pr = f['properties']
    c = None
    for k in ('ISO_A2_EH', 'ISO_A2', 'WB_A2'):
        v = (pr.get(k) or '').strip()
        if len(v) == 2 and v.isalpha() and v != '-9':
            c = v.lower(); break
    if not c:
        continue
    g = shape(f['geometry'])
    if not g.is_valid: g = g.buffer(0)
    geo[c] = unary_union([geo[c], g]) if c in geo else g
print('países com contorno:', len(geo))

def partes(g):
    return list(g.geoms) if isinstance(g, MultiPolygon) else [g]

def fmt(v): return ('%.1f' % v).rstrip('0').rstrip('.')

def caminho(g, proj):
    out = []
    for p in partes(g):
        if p.is_empty or not isinstance(p, Polygon): continue
        for anel in [p.exterior] + list(p.interiors):
            pts = [proj(x, y) for x, y in anel.coords]
            if len(pts) < 3: continue
            s = 'M' + fmt(pts[0][0]) + ' ' + fmt(pts[0][1])
            ult = pts[0]
            for x, y in pts[1:]:
                if abs(x - ult[0]) < 0.25 and abs(y - ult[1]) < 0.25: continue
                s += 'L' + fmt(x) + ' ' + fmt(y); ult = (x, y)
            out.append(s + 'Z')
    return ''.join(out)

TODOS = [(k, v, v.bounds) for k, v in geo.items()]
pontos = {}
n = 0
for c, g in geo.items():
    ps = sorted(partes(g), key=lambda p: -p.area)
    maior = ps[0]
    cx0 = maior.centroid.x
    sel = [p for p in ps if p.area >= 0.1 * maior.area and abs(p.centroid.x - cx0) <= 40]
    minx = min(p.bounds[0] for p in sel); miny = min(p.bounds[1] for p in sel)
    maxx = max(p.bounds[2] for p in sel); maxy = max(p.bounds[3] for p in sel)
    rp = maior.representative_point()
    pontos[c] = [round(rp.x, 2), round(rp.y, 2)]
    latc = (miny + maxy) / 2
    cs = max(0.25, math.cos(math.radians(latc)))
    pw = (maxx - minx) * cs; ph = (maxy - miny)
    pw, ph = max(pw * 1.7, 9.0), max(ph * 1.7, 9.0 * H / W)
    if pw / ph > W / H: ph = pw * H / W
    else: pw = ph * W / H
    lx, ly = (minx + maxx) / 2, (miny + maxy) / 2
    x0, x1 = lx - pw / cs / 2, lx + pw / cs / 2
    y0, y1 = ly - ph / 2, ly + ph / 2
    if y1 > 85: y0, y1 = y0 - (y1 - 85), 85
    if y0 < -85: y0, y1 = -85, y1 + (-85 - y0)
    k = H / (y1 - y0)
    proj = lambda x, y: ((x - x0) * cs * k, (y1 - y) * k)
    quadro = box(x0, y0, x1, y1)
    tol = (y1 - y0) / H * 0.6
    viz = []
    for c2, g2, b2 in TODOS:
        if c2 == c or b2[2] < x0 or b2[0] > x1 or b2[3] < y0 or b2[1] > y1 or not g2.intersects(quadro): continue
        try: viz.append(g2.intersection(quadro).simplify(tol, preserve_topology=True))
        except Exception: pass
    alvo = g.intersection(quadro).simplify(tol * 0.6, preserve_topology=True)
    d_l = ''.join(caminho(v, proj) for v in viz if not v.is_empty)
    d_c = caminho(alvo, proj)
    bx = [proj(*a) for a in [(minx, miny), (maxx, maxy)]]
    pequeno = abs(bx[1][0] - bx[0][0]) < 14 and abs(bx[1][1] - bx[0][1]) < 14
    ax, ay = proj(rp.x, rp.y)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="aw-svg" aria-hidden="true" focusable="false">'
           f'<rect class="o" width="{W}" height="{H}"/>'
           + (f'<path class="l" d="{d_l}"/>' if d_l else '')
           + (f'<path class="c" d="{d_c}"/>' if d_c else '')
           + (f'<circle class="r" cx="{fmt(ax)}" cy="{fmt(ay)}" r="9"/>' if pequeno else '')
           + '</svg>')
    open(os.path.join(OUT, c + '.svg'), 'w').write(svg)
    n += 1

# mapa-múndi
terra = unary_union([g for _, g, _b in TODOS]).simplify(0.5, preserve_topology=True)
WM, HM = 240, 120
projm = lambda x, y: ((x + 180) / 360 * WM, (90 - y) / 180 * HM)
open(os.path.join(OUT, 'mundo.svg'), 'w').write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WM} {HM}" class="aw-svg" aria-hidden="true" focusable="false">'
    f'<rect class="o" width="{WM}" height="{HM}"/><path class="l" d="{caminho(terra, projm)}"/></svg>')
json.dump({'v': 1, 'fonte': 'Natural Earth 1:50m (domínio público)', 'p': pontos},
          open(os.path.join(RAIZ, 'v1/alerta/paises-geo.json'), 'w'), separators=(',', ':'))
tam = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
print('minimapas:', n, '| tamanho total:', tam // 1024, 'KB | sem contorno:', sorted(set(PA) - set(geo))[:80])
