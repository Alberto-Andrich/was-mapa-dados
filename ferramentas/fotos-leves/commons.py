"""Fotos leves de arquivos do Wikimedia Commons (para Neste dia, Linha do tempo e outros).
Uso: python3 commons.py <lista.txt: 1 nome de arquivo do Commons por linha> <pasta-saida>
Grava <chave>-480.webp e <chave>-960.webp (só reduz, nunca recorta) e indice.json (lista de chaves prontas).
chave(nome): decodifica %XX, espaço->_, tira a extensão, troca o que não for [A-Za-z0-9_-] por _, corta em 60
e junta '-' + hash djb2 (hex) do nome normalizado. A MESMA regra está em JS (WASLEVEC) nos scripts."""
import io, json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
UA = 'WAS-fotos-leves/1.0 (github.com/Alberto-Andrich/was-mapa-dados)'
LARGURAS = tuple(int(x) for x in os.environ.get('LARGURAS', '480,960').split(','))  # 13/12: LARGURAS=1600 para fotos de capa (lista commons-capas.txt -> v1/leves-h)

def norm(f):
    return urllib.parse.unquote(f).replace(' ', '_')

def djb2(s):
    h = 5381
    b = s.encode('utf-16-le')
    for i in range(0, len(b), 2):
        h = ((h * 33) ^ (b[i] | (b[i + 1] << 8))) & 0xFFFFFFFF
    return format(h, 'x')

def chave(f):
    n = norm(f)
    base = re.sub(r'[^A-Za-z0-9_-]', '_', re.sub(r'\.[A-Za-z0-9]+$', '', n))[:60]
    return base + '-' + djb2(n)

def pega(url, tent=4):
    for i in range(tent):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=60) as r:
                return r.read()
        except Exception as e:
            print('  tentativa', i + 1, e); time.sleep(20 * (i + 1) if '429' in str(e) else 5)
    raise RuntimeError('falhou: ' + url)

def thumb_url(f, w=1280):
    q = urllib.parse.urlencode({'action': 'query', 'titles': 'File:' + norm(f), 'prop': 'imageinfo',
                                'iiprop': 'url', 'iiurlwidth': w, 'format': 'json'})
    d = json.loads(pega('https://commons.wikimedia.org/w/api.php?' + q))
    ii = next(iter(d['query']['pages'].values()))['imageinfo'][0]
    return (ii.get('thumburl') or ii['url']).split('?')[0], ii['url']

def main(lista, saida, limite_min=80):
    os.makedirs(saida, exist_ok=True)
    t0 = time.time(); erros = 0
    nomes = sorted({l.strip() for l in open(lista) if l.strip()})
    for f in nomes:
        if time.time() - t0 > limite_min * 60: print('tempo esgotado; o resto fica para a próxima rodada'); break
        k = chave(f)
        alvos = [os.path.join(saida, f'{k}-{w}.webp') for w in LARGURAS]
        if all(os.path.exists(a) for a in alvos): continue
        try:
            th, orig = thumb_url(f)
            # 3ª rodada: miniatura gerada sob demanda dá 429 no GitHub; o original (já existe no CDN) quase não é limitado
            try:
                im = Image.open(io.BytesIO(pega(orig, 2))); im.load()
            except Exception as e0:
                print('  original falhou, tento miniatura:', e0); im = Image.open(io.BytesIO(pega(th)))
            im = im.convert('RGB')
            for w, a in zip(LARGURAS, alvos):
                x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                x.save(a, 'WEBP', quality=78, method=6)
            print(k, im.size)
        except Exception as e:
            erros += 1; print('ERRO', f, e)
        time.sleep(1.5)
    prontas = sorted({n[:-9] for n in os.listdir(saida) if n.endswith('-960.webp')})
    json.dump(prontas, open(os.path.join(saida, 'indice.json'), 'w'), separators=(',', ':'))
    print('prontas:', len(prontas), 'erros:', erros)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
