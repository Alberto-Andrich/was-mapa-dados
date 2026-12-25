# Cortes de rosto (25/12/2026): funções comuns. Acha rostos (YuNet, o mesmo modelo do Plantão) e calcula o object-position
# que os mantém dentro de um quadro com object-fit:cover. Usado pelos geradores desta pasta. Ver ferramentas/consertos-2026-12-25/CORTES.md
import os, cv2
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODELO = os.path.join(RAIZ, 'ferramentas/plantao/face_detection_yunet_2023mar.onnx')

def rostos(caminho, nota=0.8, minimo=0.05):
    """(razão largura/altura, [(x0,y0,x1,y1) em fração, o maior primeiro]); None se a foto não abre"""
    im = cv2.imread(caminho)
    if im is None: return None
    h, w = im.shape[:2]; e = 640 / max(h, w); im = cv2.resize(im, (max(1, round(w * e)), max(1, round(h * e)))); H, W = im.shape[:2]
    # margem preta: rosto que encosta na borda da foto também é achado
    B = 60; im2 = cv2.copyMakeBorder(im, B, B, B, B, cv2.BORDER_REPLICATE)
    _, r = cv2.FaceDetectorYN.create(MODELO, '', (W + 2 * B, H + 2 * B), nota, 0.3, 50).detect(im2)
    c = []
    for f in (r if r is not None else []):
        x, y, fw, fh = [float(v) for v in f[:4]]; x -= B; y -= B
        if fh < minimo * min(H, W): continue
        c.append((max(0, x / W), max(0, y / H), min(1, (x + fw) / W), min(1, (y + fh) / H)))
    c.sort(key=lambda b: -(b[2] - b[0]) * (b[3] - b[1]))
    if c: c = [b for b in c if b[3] - b[1] > 0.4 * (c[0][3] - c[0][1])]
    return w / h, c

def eixo(r, caixa): return 1 if r < caixa else 0  # 1 = corta em cima e embaixo; 0 = corta dos lados
def janela(r, caixa): return min(1, r / caixa if r < caixa else caixa / r)

def corte(r, bs, caixa, pos=50):
    """quanto do rosto principal (0 a 1) fica de fora do quadro, no eixo que corta; conta o cabelo (20% acima)"""
    if not bs: return 0
    j = janela(r, caixa)
    if j >= .999: return 0
    e = eixo(r, caixa); a, b = bs[0][e], bs[0][e + 2]
    if e == 1: a = max(0, a - .2 * (b - a))
    t = (1 - j) * pos / 100
    return max(0, (max(0, t - a) + max(0, b - t - j)) / (b - a))

def foco(r, bs, caixa):
    """object-position (0 a 100) no eixo que corta"""
    j = janela(r, caixa)
    if j >= .999 or not bs: return 50
    e = eixo(r, caixa); t, b = bs[0][e], bs[0][e + 2]; alt = b - t
    T, B = min(x[e] for x in bs), max(x[e + 2] for x in bs)
    if B - T < j * .85: t, b = T, B           # grupo que cabe: mostra todos
    topo = (t + b) / 2 - j / 2
    if e == 1:
        topo = min(topo, t - .45 * alt)       # cabelo ou chapéu
        topo = max(topo, b + .06 * alt - j)   # rosto grande demais: o queixo vale mais que o cabelo
    return round(100 * min(max(topo / (1 - j), 0), 1))
