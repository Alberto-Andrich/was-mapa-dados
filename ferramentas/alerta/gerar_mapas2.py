# Alerta WAS, minimapas versão 2 (18/12/2026, pedido do Alberto 13h29): = gerar_mapas.py + o país deslocado para a esquerda e um
# pouco para baixo, e um minimapa do continente no alto à direita, com o país marcado (classes novas: io = fundo do quadro,
# ib = borda do quadro, il = terras do quadro, ic = o país no quadro, ip = ponto do país no quadro). Saída em v1/alerta/mapas2 (a pasta mapas fica como está,
# usada pela 1.0.9). Desfazer: voltar ao alerta-was-1.0.9.js.
# Base: Alerta WAS: minimapas dos países (17/12/2026, pedido do Alberto 21h45: cada card do Alerta WAS com "um desenho de um mapa bem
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
OUT = os.path.join(RAIZ, 'v1/alerta/mapas2'); os.makedirs(OUT, exist_ok=True)
PA = json.load(open(os.path.join(RAIZ, 'v1/alerta/paises.json')))['p']
W, H = 240, 140

feats = json.load(open(NE, encoding='utf-8'))['features']
geo = {}
cont = {}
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
    ct = pr.get('CONTINENT') or ''
    if ct.startswith('Seven'): ct = {'Americas':'South America'}.get(pr.get('REGION_UN'), pr.get('REGION_UN'))
    cont.setdefault(c, ct)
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

# quadros dos continentes (lon0, lat0, lon1, lat1); a Oceania passa de 180° (lon < 0 somam 360)
QUADROS = {'Africa': (-20, -36, 54, 38), 'Europe': (-25, 34, 46, 72), 'Asia': (25, -12, 150, 56),
           'North America': (-170, 5, -50, 76), 'South America': (-84, -57, -33, 14), 'Oceania': (110, -50, 195, 2),
           'Antarctica': (-180, -90, 180, -60)}
ESPECIAL = {'ru': (-12, 0, 192, 82)}  # 18/12 16h15 (Alberto): a Rússia ganha o quadro da Eurásia (Chukotka somada de 360°)
SEM_QUADRO = set()
POS_QUADRO = {'ru': (78, 'baixo', 56)}  # x, posição e largura do quadro: na Rússia vai embaixo, sobre a Mongólia e a China, para não cobrir o país
from shapely import affinity
def desloca(g, lim=0):  # para a Oceania: hemisfério oeste somado de 360° (Rússia: só a oeste de -100°)
    return unary_union([affinity.translate(p, 360, 0) if p.centroid.x < lim else p for p in partes(g)])
TERRA_Q = {}
def quadro_cont(c, g, rp):
    ct = cont.get(c, '')
    q = ESPECIAL.get(c) or QUADROS.get(ct)
    if not q or ct == 'Antarctica' or c in SEM_QUADRO: return ''
    ox = (ct == 'Oceania' and c not in ESPECIAL) or c == 'ru'
    lo0, la0, lo1, la1 = q
    QW = POS_QUADRO[c][2] if c in POS_QUADRO else 70.0; csq = max(0.35, math.cos(math.radians((la0 + la1) / 2)))
    QH = min(58.0, QW * (la1 - la0) / ((lo1 - lo0) * csq))
    kx, ky = QW / (lo1 - lo0), QH / (la1 - la0)
    X0, Y0 = W - QW - 5, 5
    if c in POS_QUADRO: X0, Y0 = POS_QUADRO[c][0], H - QH - 4
    pj = lambda x, y: (X0 + (x - lo0) * kx, Y0 + (la1 - y) * ky)
    qb = box(lo0, la0, lo1, la1)
    if q not in TERRA_Q:
        lim = -100 if c == 'ru' else 0
        gs = [desloca(v, lim) if ox else v for _k, v, _b in TODOS]
        terra = unary_union([x.intersection(qb) for x in gs if x.intersects(qb)])
        TERRA_Q[q] = caminho(terra.simplify((la1 - la0) / QH * 0.7, preserve_topology=True), pj)
    gg = (desloca(g, -100 if c == 'ru' else 0)) if ox else g
    alvo = gg.intersection(qb).simplify((la1 - la0) / QH * 0.4, preserve_topology=True)
    px, py = (rp.x + 360 if ox and rp.x < 0 else rp.x), rp.y
    ax, ay = pj(px, py)
    dentro = lo0 <= px <= lo1 and la0 <= py <= la1
    return (f'<g class="iq"><rect class="io" x="{fmt(X0)}" y="{Y0}" width="{fmt(QW)}" height="{fmt(QH)}" rx="3"/>'
            f'<path class="il" d="{TERRA_Q[q]}"/>'
            + (f'<path class="ic" d="{caminho(alvo, pj)}"/>' if not alvo.is_empty else '')
            + (f'<circle class="ip" cx="{fmt(ax)}" cy="{fmt(ay)}" r="2.6"/>' if dentro else '')
            + f'<rect class="ib" x="{fmt(X0)}" y="{Y0}" width="{fmt(QW)}" height="{fmt(QH)}" rx="3"/></g>')
pontos = {}
n = 0
for c, g in geo.items():
    if c == 'ru':  # 18/12 16h15: a Rússia cruza 180°; soma 360° na Chukotka e enquadra justo (pedido do Alberto: a Rússia grande, a África fora)
        g = unary_union([affinity.translate(p, 360, 0) if p.centroid.x < -100 else p for p in partes(g)])
    ps = sorted(partes(g), key=lambda p: -p.area)
    maior = ps[0]
    cx0 = maior.centroid.x
    sel = [p for p in ps if p.area >= 0.1 * maior.area and abs(p.centroid.x - cx0) <= 40]
    if c == 'ru': sel = ps  # todas as ilhas (Terra de Francisco José, Kaliningrado)
    minx = min(p.bounds[0] for p in sel); miny = min(p.bounds[1] for p in sel)
    maxx = max(p.bounds[2] for p in sel); maxy = max(p.bounds[3] for p in sel)
    rp = maior.representative_point()
    pontos[c] = [round(rp.x, 2), round(rp.y, 2)]
    latc = (miny + maxy) / 2
    cs = max(0.25, math.cos(math.radians(latc)))
    pw = (maxx - minx) * cs; ph = (maxy - miny)
    fol = 1.04 if c == 'ru' else 1.85
    pw, ph = max(pw * fol, 9.0), max(ph * fol, 9.0 * H / W)
    if pw / ph > W / H: ph = pw * H / W
    else: pw = ph * W / H
    lx, ly = (minx + maxx) / 2 + 0.08 * pw / cs, (miny + maxy) / 2 + 0.05 * ph
    if c == 'ru': lx, ly = (minx + maxx) / 2, maxy + 0.6 - ph / 2  # o país encostado no alto; embaixo, a faixa da Mongólia e da China
    x0, x1 = lx - pw / cs / 2, lx + pw / cs / 2
    y0, y1 = ly - ph / 2, ly + ph / 2
    if y1 > 85: y0, y1 = y0 - (y1 - 85), 85
    if y0 < -85: y0, y1 = -85, y1 + (-85 - y0)
    k = H / (y1 - y0)
    proj = lambda x, y: ((x - x0) * cs * k, (y1 - y) * k)
    quadro = box(x0, y0, x1, y1)
    tol = (y1 - y0) / H * 0.6
    viz = []
    VZ = TODOS
    if c == 'ru':
        VZ = []
        for c2, g2, b2 in TODOS:
            g3 = unary_union([affinity.translate(p, 360, 0) if p.centroid.x < -100 else p for p in partes(g2)]) if b2[0] < -100 else g2
            VZ.append((c2, g3, g3.bounds))
    for c2, g2, b2 in VZ:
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
           + quadro_cont(c, g, rp)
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
          open('/tmp/paises-geo-mapas2.json', 'w'), separators=(',', ':'))
tam = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
print('minimapas:', n, '| tamanho total:', tam // 1024, 'KB | sem contorno:', sorted(set(PA) - set(geo))[:80])
