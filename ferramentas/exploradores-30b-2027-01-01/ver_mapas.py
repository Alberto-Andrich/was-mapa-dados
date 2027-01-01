"""Prova dos mapas, para OLHAR: python3 -B ver_mapas.py <pasta fora do repositório> [letras] [slug]. NÃO vai ao site.
Um PNG por perfil: a vista com que o mapa abre e cada vista com nome (vs). Os rótulos imitam o mini-mapa: tentam esquerda, alto, baixo, direita e cantos; rótulo que não cabe some lá e aqui sai em vermelho e no aviso.
Também diz que pontos caem no mar ou fora de todas as vistas."""
import math, os, sys
import comum, mapas
from PIL import Image, ImageDraw, ImageFont
args = [a for a in sys.argv[1:] if not set(a) <= set(comum.LOTES)]; D = args[0]; so = args[1:]; os.makedirs(D, exist_ok=True); base = comum.J(comum.R + '/v1/mapa-base-natural-earth.json'); an = []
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
def fonte(t):
    for p in ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'):
        if os.path.exists(p): return ImageFont.truetype(p, t)
    return ImageFont.load_default(size=t)
F = fonte(12); W, H = 760, 480
my = lambda y: math.degrees(math.log(math.tan(math.pi / 4 + math.radians(max(-85, min(85, y))) / 2)))
def liso(p):
    "mesma longitude contínua que o mini-mapa usa: nenhum salto maior que 180"
    o = []
    for x, y in p:
        while o and x - o[-1][0] > 180: x -= 360
        while o and x - o[-1][0] < -180: x += 360
        o.append((x, y))
    return o
def vista(n, e, bb, titulo):
    im = Image.new('RGB', (W, H), '#0f1c28'); dr = ImageDraw.Draw(im)
    if e.get('pol'):
        lo, la = (bb[0], bb[1]) if bb else e['globo']; lo0, la0 = math.radians(lo), math.radians(la); esc = 512 * 2 ** bb[2] / 2 / math.pi / max(math.cos(la0), .09) if bb else .9 * H / 2 * 2 ** e['gz']  # globo; na vista com nome, o zoom é absoluto
        def X(x, y):
            a, b = math.radians(x) - lo0, math.radians(y); c = math.sin(la0) * math.sin(b) + math.cos(la0) * math.cos(b) * math.cos(a)
            return None if c < .05 else (W / 2 + esc * math.cos(b) * math.sin(a), H / 2 - esc * (math.cos(la0) * math.sin(b) - math.sin(la0) * math.cos(b) * math.cos(a)))
        voltas = (0,)
    else:
        x0, x1, y0, y1 = bb[0], bb[1], my(bb[2]), my(bb[3]); k = min((W - 110) / (x1 - x0), (H - 50) / (y1 - y0)); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        X = lambda x, y: (W / 2 + (x - cx) * k, H / 2 - (my(y) - cy) * k); voltas = (-360, 0, 360)
    for r in an:
        for v in voltas:
            p = [X(a + v, b) for a, b in r]; p = [z for z in p if z]
            if len(p) > 2 and (max(z[0] for z in p) > 0 and min(z[0] for z in p) < W): dr.polygon(p, fill='#33424f', outline='#5b6e80')
    for l in e.get('lin', []):
        for v in voltas:
            p = [X(a + v, b) for a, b in liso(l['p'])]
            for a, b in zip(p, p[1:]):
                if a and b: dr.line([a, b], fill=l['c'], width=3 if l['t'] == 'line' else 1)
    cx_, fora = [], []; ps = []
    for i, q in enumerate(e['pts']):
        for v in voltas:
            z = X(q[0] + v, q[1])
            if z and 0 <= z[0] <= W and 0 <= z[1] <= H: ps.append((i, q, z))
    caixas = [(z[0] - 7, z[1] - 7, z[0] + 7, z[1] + 7) for _, _, z in ps]
    for i, q, (u, v) in ps:
        t = f"{i + 1} {q[2]['pt']}"; w = dr.textlength(t, font=F); h = 13; c = None
        for a in ((u + 10, v - h / 2), (u - w / 2, v + 9), (u - w / 2, v - h - 9), (u - w - 10, v - h / 2), (u + 7, v + 6), (u + 7, v - h - 6), (u - w - 7, v + 6), (u - w - 7, v - h - 6)):
            b = (a[0] - 1, a[1] - 1, a[0] + w + 1, a[1] + h + 1)
            if b[0] < 0 or b[2] > W or b[1] < 0 or b[3] > H: continue
            if all(b[2] <= o[0] or b[0] >= o[2] or b[3] <= o[1] or b[1] >= o[3] for o in cx_ + [x for x, pp in zip(caixas, ps) if pp[2] != (u, v)]): c = b; break
        dr.ellipse([u - 5, v - 5, u + 5, v + 5], fill='white' if c else 'red', outline='#b90000', width=2)
        if c: cx_.append(c); dr.text((c[0] + 1, c[1]), t, fill='white', font=F, stroke_width=2, stroke_fill='#0f1c28')
        else: fora.append(t)
    junto = [f"{a[1][2]['pt']} x {b[1][2]['pt']}" for k_, a in enumerate(ps) for b in ps[k_ + 1:] if math.dist(a[2], b[2]) < 14]
    dr.text((6, 4), f'{n} · {titulo}', fill='yellow', font=F); dr.text((6, H - 18), 'sem lugar para o nome: ' + ', '.join(fora) if fora else '', fill='#ff8080', font=F); return im, fora, junto
if __name__ == '__main__':
    for n, P in comum.carrega(comum.nomes()).items():
        if so and n not in so: continue
        e = mapas.monta(n, P); vs = ([('abre assim', None)] if e.get('pol') else []) + [(x['n']['pt'], x.get('bb') or [*x['c'], x['z']]) for x in e.get('vs', [])] or [('abre assim', e.get('bb'))]; ims = []; sumidos = None; col = []
        for t, bb in vs: im, f, j = vista(n, e, bb, t); ims.append(im); f = set(f); col += [(t, j)] if j else []; sumidos = f if sumidos is None else sumidos & f
        C = 2 if len(ims) > 1 else 1; L = Image.new('RGB', (C * (W + 6), ((len(ims) + C - 1) // C) * (H + 6)), '#000'); [L.paste(t, (i % C * (W + 6), i // C * (H + 6))) for i, t in enumerate(ims)]; L.save(f'{D}/{n}.png')
        bbs = [b for _, b in vs if b]; longe = [q[2]['pt'] for q in e['pts'] if not e.get('pol') and not any(b[0] <= q[0] + v <= b[1] and b[2] <= q[1] <= b[3] for b in bbs for v in (-360, 0, 360))]
        print(n, len(e['pts']), 'pontos |', len(e.get('lin', [])), 'traçados | no mar ou na costa:', [q[2]['pt'] for q in e['pts'] if not dentro(q[0], q[1])], '| FORA DA VISTA ' + str(longe) if longe else '', '| SEM NOME em nenhuma vista ' + str(sorted(sumidos)) if sumidos else '', '| colados ' + str(col) if col else '')
