"""Capas dos filmes da Filmoteca (20/12/2026, chat WAS Inicial 57, pedido do Alberto 13h45).
Para cada filme de filmes.json [id, slug, arquivo do Commons]: lê a duração no Commons, baixa 6 quadros
(miniaturas "seek" do Commons, 1280 px) em 12%, 25%, 38%, 50%, 62% e 75% do vídeo, escolhe o mais nítido
e claro (desvio-padrão do cinza, sem quadro escuro ou de letreiro) e grava em v1/filmes/capas/<slug>-1280.webp
e -480.webp, mais os candidatos em v1/filmes/capas/cand/<slug>-<i>.jpg (480 px) e capas.json com a escolha.
Bordas pretas (tarjas) são cortadas (apara).
Uso: python3 capas.py [slug forçado=indice ...]"""
import io, json, os, sys, time, urllib.parse, urllib.request, hashlib
from PIL import Image, ImageStat, ImageFilter
UA = 'WAS-filmes-capas/1.0 (https://github.com/Alberto-Andrich/was-mapa-dados; https://worldadventuresociety.org) python-urllib'
OUT = 'v1/filmes/capas'; os.makedirs(OUT + '/cand', exist_ok=True)
FORCA = dict(x.split('=') for x in sys.argv[1:])
def pega(u):
    for i in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': UA}), timeout=90) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404: raise
            print('  ', e.code, 'espero', 10 * (i + 1), flush=True); time.sleep(10 * (i + 1))
        except Exception as e:
            print('  ', e, flush=True); time.sleep(5)
    raise RuntimeError(u)
def info(f):
    q = urllib.parse.urlencode({'action': 'query', 'titles': 'File:' + f, 'prop': 'imageinfo', 'iiprop': 'url|size|mediatype|extmetadata', 'iiextmetadatafilter': 'LicenseShortName|Artist|Credit|DateTimeOriginal', 'format': 'json'})
    d = json.loads(pega('https://commons.wikimedia.org/w/api.php?' + q))
    p = next(iter(d['query']['pages'].values()))
    ii = p['imageinfo'][0]
    global META; META = {k: (v or {}).get('value') for k, v in (ii.get('extmetadata') or {}).items()}
    return float(ii.get('duration') or 0), ii['url']
def apara(im, lim=22):
    g = im.convert('L'); w, h = g.size; px = g.load()
    def col(x): return sum(px[x, y] for y in range(0, h, 4)) / len(range(0, h, 4))
    def lin(y): return sum(px[x, y] for x in range(0, w, 4)) / len(range(0, w, 4))
    x0 = 0
    while x0 < w // 3 and col(x0) < lim: x0 += 1
    x1 = w - 1
    while x1 > w * 2 // 3 and col(x1) < lim: x1 -= 1
    y0 = 0
    while y0 < h // 3 and lin(y0) < lim: y0 += 1
    y1 = h - 1
    while y1 > h * 2 // 3 and lin(y1) < lim: y1 -= 1
    return im.crop((x0 + 2, y0 + 2, x1 - 1, y1 - 1)) if (x0 or y0 or x1 < w - 1 or y1 < h - 1) else im
def nota(im):
    g = im.convert('L'); st = ImageStat.Stat(g); m, s = st.mean[0], st.stddev[0]
    bordas = ImageStat.Stat(g.filter(ImageFilter.FIND_EDGES)).mean[0]
    pen = 0 if 45 < m < 205 else 40
    return s + bordas * 2 - pen
res = json.load(open(OUT + '/capas.json')) if os.path.exists(OUT + '/capas.json') else {}
for iid, slug, f in json.load(open('ferramentas/filmes/filmes.json')):
    dur, url = info(f)
    print(slug, 'duração', dur, flush=True)
    md5 = hashlib.md5(f.encode()).hexdigest(); arq = urllib.parse.quote(f)
    cands = []
    for i, fr in enumerate((0.12, 0.25, 0.38, 0.50, 0.62, 0.75)):
        t = max(1, int(dur * fr)) if dur else 1 + i * 5
        u = f'https://upload.wikimedia.org/wikipedia/commons/thumb/{md5[0]}/{md5[:2]}/{arq}/1280px-seek%3D{t}-{arq}.jpg'
        try: im = apara(Image.open(io.BytesIO(pega(u))).convert('RGB'))
        except Exception as e: print('  falhou', t, e, flush=True); continue
        n = nota(im); cands.append((n, i, t, im)); print('  ', i, t, round(n, 1), flush=True)
        c = im.copy(); c.thumbnail((480, 480)); c.save(f'{OUT}/cand/{slug}-{i}.jpg', quality=80)
        time.sleep(1.5)
    if not cands: print('  SEM QUADRO', flush=True); continue
    esc = [c for c in cands if str(c[1]) == FORCA.get(slug)] or [max(cands, key=lambda c: c[0])]
    n, i, t, im = esc[0]
    for w in (1280, 480):
        c = im.copy(); c.thumbnail((w, w)); c.save(f'{OUT}/{slug}-{w}.webp', quality=82)
    res[slug] = {'id': iid, 'arquivo': f, 'segundo': t, 'indice': i, 'duracao': dur, 'ficha': 'https://commons.wikimedia.org/wiki/File:' + f.replace(' ', '_'), 'meta': META}
    json.dump(res, open(OUT + '/capas.json', 'w'), ensure_ascii=False, indent=1)
