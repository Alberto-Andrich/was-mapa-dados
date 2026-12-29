"""Prova rápida dos mapas, para olhar: python3 -B ver_mapas.py <pasta fora do repositório>. NÃO vai ao site. Também diz que pontos caem no mar ou fora da vista."""
import math, os, sys
import comum, mapas
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1]; os.makedirs(D, exist_ok=True); base = comum.J(comum.R + '/v1/mapa-base-natural-earth.json'); an = []
for f in base['land']['features']:
    g = f['geometry']; an += [p[0] for p in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']])]
def dentro(x, y):
    n = 0
    for r in an:
        c = False; j = len(r) - 1
        for i in range(len(r)):
            if (r[i][1] > y) != (r[j][1] > y) and x < (r[j][0] - r[i][0]) * (y - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]: c = not c
            j = i
        n += c
    return n > 0
F = ImageFont.load_default(size=13); tiles = []
for n, P in comum.carrega().items():
    e = mapas.monta(n, P); x0, x1, y0, y1 = e['bb']; k = 1 / math.cos(math.radians((y0 + y1) / 2)); esc = min(520 / (x1 - x0), 360 / ((y1 - y0) * k)); W, H = int((x1 - x0) * esc), int((y1 - y0) * k * esc)
    im = Image.new('RGB', (W, H), '#0f1c28'); dr = ImageDraw.Draw(im); X = lambda x, y: ((x - x0) * esc, (y1 - y) * k * esc)
    for r in an:
        for s in (0, 360): dr.polygon([X(a + s, b) for a, b in r], fill='#33424f', outline='#5b6e80')
    for l in e.get('lin', []): dr.line([X(*z) for z in l['p']], fill=l['c'], width=2)
    mar = []
    for i, q in enumerate(e['pts']):
        a = q[0] + (360 if q[0] < x0 and x1 > 180 else 0); u, v = X(a, q[1]); dr.ellipse([u - 4, v - 4, u + 4, v + 4], fill='white', outline='red'); dr.text((u + 6, v - 7), f"{i + 1} {q[2]['pt']}", fill='white', font=F)
        if not (x0 <= a <= x1 and y0 <= q[1] <= y1): print('FORA DA VISTA', n, q[2]['pt'])
        if not dentro(q[0], q[1]): mar.append(q[2]['pt'])
    dr.text((4, 4), n, fill='yellow', font=F); tiles.append(im); print(n, len(e['pts']), 'pontos | no mar ou na costa:', mar)
C = 4; L = Image.new('RGB', (C * 530, ((len(tiles) + C - 1) // C) * 370)); [L.paste(t, (i % C * 530, i // C * 370)) for i, t in enumerate(tiles)]; L.save(D + '/mapas.png')
