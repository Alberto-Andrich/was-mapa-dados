# Plantão WAS: foco das fotos (25/12/2026, pedido do Alberto: "não aparece o rosto da pessoa").
# Os cartões cortam a foto (16:10, 16:9, 16:8,5...). Sem isto, o corte é sempre pelo meio e o rosto de um retrato em pé fica de fora.
# Para cada nota com foto mais alta que 16:10 e sem "foco", acha o rosto (YuNet, OpenCV Zoo, licença MIT) e grava em notas.json
# "foco": 0 a 100 = object-position vertical usado por plantao-1.0.25.js e home-plantao-1.0.7.js.
# Sem rosto achado: nota de História em foto de pé = 12 (retratos têm a cabeça no alto); as outras = 50 (meio).
# 27/12/2026, pedido do Alberto (astronauta com a cabeça cortada): se tiver de cortar, corta os pés, nunca a cabeça. Capacete não tem rosto:
# foto alta sem rosto achado, com palavra de pessoa no alt, no título ou no nome do arquivo = 4 (alto da foto); as outras altas = 35.
# Foco posto à mão nunca é trocado. Uso: python3 ferramentas/plantao/foco.py
import json, os, re
GENTE = re.compile(r'astronaut|cosmonaut|apollo|moonwalk|spacewalk|homem|mulher|pessoa|escalador|alpinist|mergulhador|explorador|piloto|pescador|climber|diver|hiker|sailor|portrait|retrato|scoops', re.I)
# 1/1/2027, pedido do Alberto (K2 com o cume cortado): foto de montanha mostra o alto; o corte fica embaixo. Vale também para as fotos do carrossel.
MONTE = re.compile(r'\bK2\b|everest|montanh|\bmonte\b|\bpico\b|cume|\bpeak\b|\bmount\b|mountain|summit|\bridge\b|himala|karakor|carac[oó]r|lhotse|makalu|annapurna|parbat|gasherbrum|rakaposhi|dhaulagiri|vulc[aã]o|volcano|patag', re.I)
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(RAIZ, 'v1/plantao/notas.json'); IMG = os.path.join(RAIZ, 'v1/plantao/img')
MODELO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'face_detection_yunet_2023mar.onnx')

def rosto(caminho):
    """[(topo, base), ...] dos rostos, o maior primeiro, em fração da altura; ou None"""
    import cv2
    im = cv2.imread(caminho)
    if im is None: return None
    h, w = im.shape[:2]; e = 640 / max(h, w); im = cv2.resize(im, (round(w * e), round(h * e))); H, W = im.shape[:2]
    det = cv2.FaceDetectorYN.create(MODELO, '', (W, H), 0.75, 0.3, 50)
    _, r = det.detect(im)
    if r is None: return None
    r = [f for f in r if f[3] > H * 0.04]
    if not len(r): return None
    m = max(r, key=lambda f: f[2] * f[3])
    return [(float(f[1]) / H, float(f[1] + f[3]) / H) for f in [m] + [x for x in r if x is not m and x[3] > m[3] * 0.4]]

def foco(caminho, cat, texto=''):
    from PIL import Image
    w, h = Image.open(caminho).size
    if w / h >= 1.6: return None
    try: r = rosto(caminho)
    except Exception as e: print('sem detector:', repr(e)[:120]); return None
    if not r:
        if MONTE.search(texto): return 8
        if w / h < 1.35 and GENTE.search(texto): return 4
        return 12 if cat == 'historia' and w / h < 1 else 35 if w / h < 1.35 else 50
    jan = min(1, (w / 1.78) / h); t, b = r[0]; alt = b - t
    T, B = min(x[0] for x in r), max(x[1] for x in r)
    if B - T < jan * 0.8: t, b = T, B  # grupo que cabe na janela: mostra todos
    topo = min((t + b) / 2 - jan / 2, t - 0.45 * alt)  # rosto no meio, sem cortar o cabelo ou o chapéu
    topo = max(topo, b + 0.06 * alt - jan)             # rosto grande demais: o queixo vale mais que o cabelo
    return round(100 * min(max(topo / (1 - jan), 0), 1)) if jan < 1 else 50

if __name__ == '__main__':
    d = json.load(open(P)); n0 = 0
    for n in d['notas']:
        c = os.path.join(IMG, '%s-960.webp' % n.get('img'))
        if not n.get('img') or 'foco' in n or not os.path.exists(c): continue
        f = foco(c, n.get('cat'), ' '.join([n['t']['pt'].get('alt') or '', n['t']['pt'].get('titulo') or '', n.get('img_src') or '']))
        if f is None: continue
        n['foco'] = f; n0 += 1; print(n['id'], f)
    for n in d['notas']:
        for g in n.get('galeria') or []:
            c = os.path.join(IMG, '%s-960.webp' % g.get('img'))
            if 'foco' in g or not os.path.exists(c): continue
            f = foco(c, n.get('cat'), ' '.join([g.get('arquivo') or '', g.get('src') or '']))
            if f is None: continue
            g['foco'] = f; n0 += 1
    if n0: json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
    print('fotos com foco novo:', n0)
