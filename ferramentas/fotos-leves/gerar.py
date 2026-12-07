"""Fotos leves da WAS: baixa do Wikimedia Commons e grava WebP em 480 e 960 px de largura.
Mantém a foto inteira (só reduz, nunca recorta), então o enquadramento não muda.
Uso: python3 gerar.py <dados.json> <pasta-saida>
Hoje lê o formato do Recordes (d['r'][i]['id'] e ['img']['f']). Só cria o que falta."""
import io, json, os, sys, time, urllib.parse, urllib.request
from PIL import Image

UA = 'WAS-fotos-leves/1.0 (github.com/Alberto-Andrich/was-mapa-dados)'
LARGURAS = (480, 960)

def pega(url, tent=5):
    for i in range(tent):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:
            print('  tentativa', i + 1, e); time.sleep(5 * (i + 1))
    raise RuntimeError('falhou: ' + url)

def thumb_url(arquivo, w=1280):
    q = urllib.parse.urlencode({'action': 'query', 'titles': 'File:' + arquivo, 'prop': 'imageinfo',
                                'iiprop': 'url', 'iiurlwidth': w, 'format': 'json'})
    d = json.loads(pega('https://commons.wikimedia.org/w/api.php?' + q))
    p = next(iter(d['query']['pages'].values()))
    ii = p['imageinfo'][0]
    return ii.get('thumburl') or ii['url']

def main(dados, saida):
    os.makedirs(saida, exist_ok=True)
    d = json.load(open(dados))
    erros = 0
    for r in d['r']:
        f = (r.get('img') or {}).get('f')
        if not f: continue
        alvos = [os.path.join(saida, f"{r['id']}-{w}.webp") for w in LARGURAS]
        if all(os.path.exists(a) for a in alvos): continue
        print(r['id'], f)
        try:
            im = Image.open(io.BytesIO(pega(thumb_url(f)))).convert('RGB')
            for w, a in zip(LARGURAS, alvos):
                x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                x.save(a, 'WEBP', quality=78, method=6)
                print('  ', a, x.size, os.path.getsize(a) // 1024, 'KB')
        except Exception as e:
            erros += 1; print('  ERRO', e)
        time.sleep(1)
    print('erros:', erros)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
