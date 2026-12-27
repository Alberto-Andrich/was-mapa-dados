# Plantão WAS: carrossel de fotos nas notas (26/12/2026, pedido do Alberto: "mais fotos ... um pequeno carrossel em cada entrada").
# Lê ferramentas/plantao/galeria-termos.json: {"<id da nota>": ["File:Nome exato.jpg", ...]} (fotos EXTRAS, além da foto principal da nota).
# Só aceita domínio público, CC0, CC BY e CC BY-SA, com 1000 px ou mais. Grava em notas.json o campo
# "galeria": [{"img": "<id>-2", "src": ..., "credito": "Autor, Wikimedia Commons, licença", "ilustr": true}, ...]
# e baixa v1/plantao/img/<id>-2-480.webp e -960.webp (no Worker, nunca no CDN do Webflow). A página (plantao-1.0.28.js)
# mostra a foto principal + as da galeria num carrossel. Roda pelo workflow plantao-ilustrar.yml (o ambiente do Claude não alcança o Commons).
# Desfazer: tirar o id do galeria-termos.json (o campo "galeria" some da nota e as cópias são apagadas).
import json, os, re, io, html, urllib.request, urllib.parse
from PIL import Image
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NOTAS = os.path.join(RAIZ, 'v1/plantao/notas.json'); PASTA = os.path.join(RAIZ, 'v1/plantao/img')
UA = {'User-Agent': 'WAS-Plantao/1.0 (https://github.com/Alberto-Andrich/was-mapa-dados)'}
TERMOS = json.load(open(os.path.join(RAIZ, 'ferramentas/plantao/galeria-termos.json')))
OK = re.compile(r'^(public domain|no restrictions|pd|cc0|cc by(-sa)? \d(\.\d)?( [a-z]+)?)$', re.I)
def limpa(x): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x or ''))).strip()
def info(titulo):
    u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action': 'query', 'titles': titulo, 'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size', 'iiurlwidth': '1600', 'format': 'json'})
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60) as r: d = json.load(r)
    p = list(d['query']['pages'].values())[0]; ii = (p.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata') or {}
    lic = limpa((m.get('LicenseShortName') or {}).get('value'))
    if not OK.match(lic) or ii.get('width', 0) < 1000: raise ValueError('recusada: %s %s' % (lic, ii.get('width')))
    return ii.get('thumburl') or ii['url'], '%s, Wikimedia Commons, %s' % (limpa((m.get('Artist') or {}).get('value'))[:80] or 'autor desconhecido', lic)
def baixa(src, nome):
    if os.path.exists(os.path.join(PASTA, nome + '-960.webp')): return
    with urllib.request.urlopen(urllib.request.Request(src, headers=UA), timeout=60) as r: im = Image.open(io.BytesIO(r.read())).convert('RGB')
    for w in (480, 960):
        c = im.copy(); c.thumbnail((w, w * 2)); c.save(os.path.join(PASTA, '%s-%d.webp' % (nome, w)), 'WEBP', quality=78, method=6)
dados = json.load(open(NOTAS))
for n in dados['notas']:
    lista = TERMOS.get(n['id']); velha = n.get('galeria') or []
    if not lista:
        for g in velha:
            for w in (480, 960):
                f = os.path.join(PASTA, '%s-%d.webp' % (g['img'], w))
                if os.path.exists(f): os.remove(f)
        n.pop('galeria', None); continue
    nova = []
    for i, t in enumerate(lista):
        nome = '%s-%d' % (n['id'], i + 2)
        try:
            src, cred = info(t)
            antes = next((g for g in velha if g['img'] == nome), None)
            if antes and antes.get('src') != src:
                for w in (480, 960):
                    f = os.path.join(PASTA, '%s-%d.webp' % (nome, w))
                    if os.path.exists(f): os.remove(f)
            baixa(src, nome); nova.append({'img': nome, 'src': src, 'credito': cred, 'ilustr': True, 'arquivo': t}); print('ok', nome, t)
        except Exception as e: print('falhou', nome, t, repr(e)[:150])
    if nova: n['galeria'] = nova
    else: n.pop('galeria', None)
json.dump(dados, open(NOTAS, 'w'), ensure_ascii=False, indent=1)
