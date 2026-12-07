"""Fotos leves das imagens do Webflow (CDN cdn.prod.website-files.com).
Uso: python3 webflow.py <lista.txt com 1 URL por linha> <pasta-saida>
Grava <chave>-480.webp, -960.webp e -1600.webp (só reduz, nunca recorta nem amplia).
Chave = nome do arquivo sem extensão, decodificado, com tudo que não for letra/número/_/- trocado por _.
A mesma regra está em JS: leveKey(url) nos scripts da HOME."""
import io, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image
LARGURAS = (480, 960, 1600)

def chave(url):
    b = urllib.parse.unquote(url.split('?')[0].rsplit('/', 1)[-1])
    b = re.sub(r'\.[A-Za-z0-9]+$', '', b)
    return re.sub(r'[^A-Za-z0-9_-]', '_', b)

def main(lista, saida):
    os.makedirs(saida, exist_ok=True)
    erros = 0
    for url in [l.strip() for l in open(lista) if l.strip()]:
        k = chave(url)
        alvos = [os.path.join(saida, f'{k}-{w}.webp') for w in LARGURAS]
        if all(os.path.exists(a) for a in alvos): continue
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'WAS-fotos-leves/1.0'}), timeout=60) as r:
                im = Image.open(io.BytesIO(r.read()))
            im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB')
            for w, a in zip(LARGURAS, alvos):
                x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                x.save(a, 'WEBP', quality=78, method=6)
            print(k, im.size, [os.path.getsize(a) // 1024 for a in alvos])
        except Exception as e:
            erros += 1; print('ERRO', url, e)
    print('erros:', erros)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
