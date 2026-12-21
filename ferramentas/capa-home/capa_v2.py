# Capa v2 da home (21/12/2026): mesmo enquadramento da v1 (capa.py), mas cada camada com o
# simbolo e a cor do Mapa da aventura (POL/DIMS/forma() do mini-mapa v133).
# Uso: python3 capa_v2.py [saida.png]   (gera 4800 px de largura)
import json, math, sys, cairocffi as cairo, numpy as np, cv2
R = '/home/claude/was-mapa-dados/v1/'
SAIDA = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/work/capa/mapa-capa-v2-4800.png'
img = cv2.imread(R + 'mapa-visao-mundial-4096.jpg')  # Patterson, -180..180, 90..-90
H0, W0 = img.shape[:2]
PAT = lambda f: f * (1.0148 + f**4 * (0.23185 + f*f * (-0.14499 + f*f * 0.02406)))
YM = PAT(math.pi / 2)
L0 = -168.0
OW = 4800; OH = round(OW / 1.974)
S = W0 / 360.0; sc = OW / W0
ybot = (YM - PAT(math.radians(-77.5))) / (2 * YM) * H0
ytop = ybot - (OW / 1.974) / sc
sh = int(round((L0 + 180) * S))
base = np.concatenate([img[:, sh:], img[:, :sh]], axis=1)
crop = base[int(round(ytop)):int(round(ytop + OH / sc))]
out = cv2.resize(crop, (OW, OH), interpolation=cv2.INTER_AREA)
out = cv2.convertScaleAbs(out, alpha=0.92, beta=-6)

def XY(lon, lat):
    x = ((lon - L0) % 360) * S * sc
    y = ((YM - PAT(math.radians(max(-90, min(90, lat))))) / (2 * YM) * H0 - ytop) * sc
    return x, y

rgba = cv2.cvtColor(out, cv2.COLOR_BGR2BGRA)
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH)
buf = np.ndarray((OH, OW, 4), np.uint8, buffer=surf.get_data()); buf[:] = rgba; surf.mark_dirty()
c = cairo.Context(surf); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
U = OW / 2400

# ---------- rotas (igual a v1) ----------
COR = {'RM': (0.37, 0.78, 1), 'RT': (1, 0.81, 0.42), 'RA': (1, 0.56, 0.69), 'RH': (0.88, 0.66, 0.43)}
rot = json.load(open(R + 'mapa-rotas.json'))['rotas']
def linha(pts):
    segs = []; cur = []; px = None
    for lon, lat in [(p[0], p[1]) for p in pts]:
        x, y = XY(lon, lat)
        if px is not None and abs(x - px) > OW / 2: segs.append(cur); cur = []
        cur.append((x, y)); px = x
    segs.append(cur); return [s for s in segs if len(s) > 1]
for passo in (0, 1):
    for r in rot:
        col = COR.get(r.get('c'), (1, 1, 1))
        for s in linha(r['pts']):
            c.move_to(*s[0])
            for q in s[1:]: c.line_to(*q)
            if passo == 0: c.set_source_rgba(0.02, 0.03, 0.05, 0.35); c.set_line_width(2.6 * U)
            else:
                c.set_source_rgba(col[0], col[1], col[2], 0.55); c.set_line_width(1.1 * U)
                if r.get('c') == 'RA': c.set_dash([4 * U, 3 * U])
            c.stroke(); c.set_dash([])

# ---------- simbolos (copiados do mini-mapa v133) ----------
CAT = {'D': '#b90000', 'C': '#eef2f6', 'G': '#ff7a45', 'T': '#ffd23f', 'L': '#9be15d', 'P': '#e8f4ff',
       'X': '#c792ea', 'K': '#ff5fa2', 'O': '#d4a373', 'V': '#7b8cff', 'Z': '#ff6a2b', 'W': '#ffb38a',
       'Q': '#3fe0f0', 'Y': '#d99bff', 'H': '#e8c77a', 'B': '#7fd6d2'}
DIMS = {'D': [16, 16], 'B': [15, 15], 'G': [15, 15], 'C': [20, 18], 'T': [18, 18], 'P': [19, 19], 'L': [22, 11],
        'X': [19, 19], 'K': [16, 16], 'O': [19, 19], 'V': [16, 20], 'Z': [20, 16], 'W': [19, 18], 'Q': [16, 22],
        'H': [22, 14], 'Y': [18, 16]}
POL = {'P': '50 0,61 35,98 35,68 57,79 91,50 70,21 91,32 57,2 35,39 35', 'X': '0 0,100 50,0 100',
       'O': '25 3,75 3,100 50,75 97,25 97,0 50', 'Z': '30 0,70 0,100 100,0 100',
       'W': '50 0,100 38,82 100,18 100,0 38', 'Q': '58 0,8 58,44 58,32 100,92 40,56 40,72 0',
       'H': '0 30,100 30,80 100,20 100', 'T': '50 0,100 50,50 100,0 50'}
E = (0x14/255, 0x18/255, 0x1d/255)
def hx(h): return tuple(int(h[i:i+2], 16) / 255 for i in (1, 3, 5))
def poli(k, l, t, w, h):
    c.new_path()
    for i, s in enumerate(POL[k].split(',')):
        a, b = map(float, s.split()); X = l + a / 100 * w; Y = t + b / 100 * h
        (c.line_to if i else c.move_to)(X, Y)
    c.close_path()
def rret(l, t, w, h, r):
    c.new_path(); r = min(r, w / 2, h / 2)
    c.arc(l + w - r, t + r, r, -math.pi / 2, 0); c.arc(l + w - r, t + h - r, r, 0, math.pi / 2)
    c.arc(l + r, t + h - r, r, math.pi / 2, math.pi); c.arc(l + r, t + r, r, math.pi, 3 * math.pi / 2); c.close_path()
def cor(rgb): c.set_source_rgb(*rgb)
def forma(k, o):
    """Desenha o simbolo k com canto superior esquerdo em (o,o) nas unidades do mini-mapa."""
    w, h = DIMS[k]; cc = hx(CAT[k])
    if k == 'Y':
        def arco(l, t, ww, hh):
            r = ww / 2; c.new_path(); c.move_to(l, t + hh); c.line_to(l, t + r); c.arc(l + r, t + r, r, math.pi, 2 * math.pi)
            c.line_to(l + ww, t + hh); c.close_path()
        cor(E); arco(o, o, w, h); c.fill(); cor(cc); arco(o + 2, o + 2, w - 4, h - 3); c.fill()
        cor(E); arco(o + w / 2 - 3.5, o + h - 8, 7, 8); c.fill()
    elif k == 'D':
        cor((1, 1, 1)); c.rectangle(o, o, w, h); c.fill(); cor(cc); c.rectangle(o + 2, o + 2, w - 4, h - 4); c.fill()
    elif k == 'B':
        cor((1, 1, 1)); c.new_path(); c.arc(o + w / 2, o + h / 2, w / 2, 0, 7); c.fill()
        cor(cc); c.new_path(); c.arc(o + w / 2, o + h / 2, w / 2 - 2, 0, 7); c.fill()
    elif k == 'G':
        cor((1, 1, 1)); rret(o, o, w, h, 3); c.fill()
        g = cairo.LinearGradient(o + 1.5, o + 1.5, o + w - 1.5, o + h - 1.5)
        for a, col in [(0, cc), (.36, cc), (.36, (1, 1, 1)), (.64, (1, 1, 1)), (.64, cc), (1, cc)]: g.add_color_stop_rgb(a, *col)
        c.set_source(g); rret(o + 1.5, o + 1.5, w - 3, h - 3, 1.5); c.fill()
    elif k == 'C':
        cor(cc); c.new_path(); c.move_to(o, o + 18); c.line_to(o + 10, o); c.line_to(o + 20, o + 18); c.close_path(); c.fill()
        cor(hx('#5c6a78')); c.new_path(); c.move_to(o + 6, o + 14); c.line_to(o + 10, o + 7); c.line_to(o + 14, o + 14); c.close_path(); c.fill()
    elif k == 'L':
        cor(E); rret(o, o, w, h, 6); c.fill(); cor(cc); rret(o + 2, o + 2, w - 4, h - 4, 4); c.fill()
    elif k == 'K':
        cor(E); c.new_path(); c.arc(o + 8, o + 8, 9.5, 0, 7); c.fill(); cor(cc); c.new_path(); c.arc(o + 8, o + 8, 8, 0, 7); c.fill()
        cor(E); c.new_path(); c.arc(o + 8, o + 8, 4, 0, 7); c.fill()
    elif k == 'V':
        cor(E); c.rectangle(o - 1, o - 1, 5, 22); c.fill(); cor((1, 1, 1)); c.rectangle(o, o, 3, 20); c.fill()
        cor(cc); poli('X', o + 3, o + 1, 13, 11); c.fill()
    else:
        n = {'X': [3, 4, 3, 2], 'Z': [3, 3, 2, 3], 'H': [3, 3, 2, 3]}.get(k, [3, 3, 3, 3])
        cor(E); poli(k, o, o, w, h); c.fill()
        if k == 'Z':
            g = cairo.LinearGradient(0, o + n[0], 0, o + h - n[2])
            for a, col in [(0, hx('#ffd23f')), (.26, hx('#ffd23f')), (.26, cc), (1, cc)]: g.add_color_stop_rgb(a, *col)
            c.set_source(g)
        else: cor(cc)
        poli(k, o + n[3], o + n[0], w - n[1] - n[3], h - n[0] - n[2]); c.fill()

# Contorno escuro suave (sombra de 1,5 px do mini-mapa): desenha a forma deslocada em preto translucido.
def simbolo(k, x, y, esc):
    w, h = DIMS[k]
    for dx, dy, a in ((0, 0, 0),):
        pass
    c.save(); c.translate(x, y); c.scale(esc, esc); c.translate(-w / 2, -h / 2)
    # halo: mesma forma, maior e escura
    c.push_group(); forma(k, 0); pat = c.pop_group()
    c.save(); c.set_source_rgba(0, 0, 0, 0.55)
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (0.8, 0.8)):
        c.save(); c.translate(dx, dy); c.mask(pat); c.restore()
    c.restore()
    c.set_source(pat); c.paint()
    c.restore()

# ---------- pontos por camada ----------
A = R + 'mapa-aventura/'
def carrega(f): return json.load(open(A + f))
cam = []  # (chave, lista de (lon,lat))
def pp(lst): return [(p['x'], p['y']) for p in lst if isinstance(p, dict) and isinstance(p.get('x'), (int, float))]
cm = carrega('mapa-camadas2-v1.json')
for k, kk in (('P', 'P'), ('L', 'L'), ('X', 'X'), ('O', 'O'), ('B2', 'K'), ('E2', 'V')):
    if k in cm: cam.append((kk, pp(cm[k]['pontos'])))
mt = carrega('mapa-mergulho-trekking-v1.json')
cam.append(('T', pp(mt['trek']['pontos']))); cam.append(('G', pp(mt['merg']['pontos'])))
fa = carrega('mapa-fauna-ativ-v1.json'); cam.append(('W', pp(fa['FA']['pontos']))); cam.append(('Q', pp(fa['AT']['pontos'])))
cam.append(('B', pp(carrega('mapa-baleias-v1.json')['pontos'])))
cam.append(('Y', pp(carrega('mapa-cavernas-v3.json')['CV']['pontos'])))
cam.append(('H', pp(carrega('mapa-naufragios-v1.json')['NF']['pontos'])))
cam.append(('Z', pp(carrega('mapa-vulcoes-v2.json')['VU']['pontos'])))
cam.append(('C', pp(carrega('mapa-cumes-v1.json')['pontos'])))
cam.append(('D', pp(carrega('mapa-destaques-v1.json'))))

ESC = float(__import__('os').environ.get('ESC', '1.45')) * U   # 1 unidade do mini-mapa = ESC px na imagem de 4800
cont = {}
for k, lst in cam:
    for lon, lat in lst:
        x, y = XY(lon, lat)
        if not (-20 <= y <= OH + 20): continue
        simbolo(k, x, y, ESC); cont[k] = cont.get(k, 0) + 1
surf.flush()
arr = np.ndarray((OH, OW, 4), np.uint8, buffer=surf.get_data()).copy()
cv2.imwrite(SAIDA, cv2.cvtColor(arr, cv2.COLOR_BGRA2BGR))
print(OW, OH, cont, sum(cont.values()))
