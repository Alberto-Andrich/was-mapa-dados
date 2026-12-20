# Plantão WAS: baixa as imagens das notas (só domínio público ou licença aberta, com crédito no notas.json)
# e grava cópias leves no Worker: v1/plantao/img/<id>-480.webp e -960.webp. Nunca no CDN do Webflow.
# Lê v1/plantao/notas.json (campo "img_src" de cada nota). Não baixa de novo o que já existe.
import json, os, io, sys, urllib.request
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTAS = os.path.join(RAIZ, 'v1/plantao/notas.json')
PASTA = os.path.join(RAIZ, 'v1/plantao/img')
UA = {'User-Agent': 'Mozilla/5.0 (compatible; WAS-Plantao/1.0; +https://github.com/Alberto-Andrich/was-mapa-dados)'}
os.makedirs(PASTA, exist_ok=True)
falhas = 0
for n in json.load(open(NOTAS))['notas']:
    src = n.get('img_src')
    if not src: continue
    alvo = os.path.join(PASTA, n['id'] + '-960.webp')
    if os.path.exists(alvo): continue
    try:
        with urllib.request.urlopen(urllib.request.Request(src, headers=UA), timeout=60) as r: b = r.read()
        im = Image.open(io.BytesIO(b)).convert('RGB')
        for w in (480, 960):
            c = im.copy(); c.thumbnail((w, w * 2))
            c.save(os.path.join(PASTA, '%s-%d.webp' % (n['id'], w)), 'WEBP', quality=78, method=6)
        print('ok', n['id'], im.size)
    except Exception as e:
        falhas += 1; print('falhou', n['id'], src[:90], repr(e)[:120])
print('falhas', falhas)
