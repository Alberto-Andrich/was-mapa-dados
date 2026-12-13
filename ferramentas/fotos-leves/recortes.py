"""Recortes de fotos do Commons (13/12/2026), para quando a foto inteira não serve de capa ou de card.
Uso: python3 recortes.py <commons-recortes.txt> <pasta-saida>
Cada linha: Nome do arquivo no Commons | x0,y0,x1,y1 (frações de 0 a 1) | chave-de-saida
Grava <chave>-1600.webp e <chave>-960.webp (só reduz) e não refaz o que já existe.
Como desfazer: apagar a linha da lista (o arquivo gerado pode ficar, não atrapalha)."""
import io, os, sys, time
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from commons import thumb_url, pega
Image.MAX_IMAGE_PIXELS = None

def main(lista, saida):
    os.makedirs(saida, exist_ok=True)
    for l in open(lista, encoding='utf-8'):
        l = l.strip()
        if not l or l.startswith('#'): continue
        nome, caixa, chave = [p.strip() for p in l.split('|')]
        alvos = {w: os.path.join(saida, f'{chave}-{w}.webp') for w in (1600, 960)}
        if all(os.path.exists(a) for a in alvos.values()): continue
        try:
            th, orig = thumb_url(nome)
            im = Image.open(io.BytesIO(pega(orig, 3))).convert('RGB')
            x0, y0, x1, y1 = [float(v) for v in caixa.split(',')]
            im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
            for w, a in alvos.items():
                x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                x.save(a, 'WEBP', quality=80, method=6)
            print(chave, im.size)
        except Exception as e:
            print('ERRO', nome, e)
        time.sleep(1.5)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
