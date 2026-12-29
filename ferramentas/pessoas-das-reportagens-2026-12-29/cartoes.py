"""Cartões 3:2 dos 12 perfis (cartões, categorias e compartilhamento). Lê v1/leves-h, só reduz ou corta, nunca amplia, e grava em saida/v1/leves-h (quem copia para v1/ é quem publica).
Regra: nunca cortar a cabeça. Retrato e foto de grupo ficam INTEIROS sobre um fundo desfocado da própria foto. Na raiz: python3 -B ferramentas/pessoas-das-reportagens-2026-12-29/cartoes.py"""
import os, sys
from PIL import Image, ImageEnhance, ImageFilter
B = os.path.dirname(os.path.abspath(__file__)); R = os.path.normpath(os.path.join(B, '../..')); H = B + '/saida/v1/leves-h'
sys.path.insert(0, R + '/ferramentas/fotos-leves')
import commons
# perfil: (arquivo do Commons para o qual foi medido, 'inteira' ou 'corte', caixa na cópia de 1600 ou None, chave nova). Quem não está aqui já tem a principal em 3:2
C = {'kimeu': ('LakeTurkanaSouthIsland.jpg', 'corte', (338, 0, 1600, 841), 'lago-turkana-ilha-south-cartao'),
 'morize': ('Eclipse instruments at Sobral.jpg', 'corte', (50, 0, 1581, 1021), 'sobral-1919-instrumentos-cartao'),
 'walcott': ('Charles Doolittle Walcott with Workers.jpg', 'inteira', None, 'charles-walcott-pedreira-cartao'),
 'janssen': ('Jules Janssen 2.jpg', 'inteira', None, 'jules-janssen-cartao'),
 'clack': ('Acanthostega gunnari - head.JPG', 'inteira', None, 'acanthostega-cabeca-cartao'),
 'sullivan': ('Kathryn D. Sullivan.jpg', 'inteira', None, 'kathryn-sullivan-nasa-cartao'),
 'lambton': ('William Lambton.jpg', 'inteira', (24, 18, 704, 858), 'william-lambton-cartao'),
 'angrita': ('Mount Everest, Nepal, Himalayas.jpg', 'corte', (0, 60, 1600, 1127), 'everest-lado-nepal-cartao'),
 'yeda': ('TerreiroJesus-Salvador1.jpg', 'corte', (0, 20, 1024, 703), 'terreiro-de-jesus-cartao')}
def inteira(im):
    w, h = im.size; W, A = (round(h * 1.5), h) if w / h < 1.5 else (w, round(w / 1.5)); e = max(W / w, A / h)
    f = im.resize((round(w * e) + 1, round(h * e) + 1), Image.LANCZOS); x, y = (f.width - W) // 2, (f.height - A) // 2; f = f.crop((x, y, x + W, y + A))
    p = ImageEnhance.Brightness(f.filter(ImageFilter.GaussianBlur(A / 26))).enhance(.82); p.paste(im, ((W - w) // 2, (A - h) // 2)); return p
def fonte(arq): return f'{R}/v1/leves-h/{commons.chave(arq)}-1600.webp'
def cartao(n, P):
    "chave do cartão; se a foto do perfil mudou, volta para a principal"
    arq = P['creditos'][0]['arquivo']; return C[n][3] if n in C and C[n][0] == arq else commons.chave(arq)
if __name__ == '__main__':
    os.makedirs(H, exist_ok=True)
    for n, (arq, tipo, cx, k) in C.items():
        if not os.path.exists(fonte(arq)): print('FALTA A FOTO', n, arq); continue
        im = Image.open(fonte(arq)).convert('RGB'); im = im.crop(cx) if cx else im; im = inteira(im) if tipo == 'inteira' else im
        for w in (1600, 800):
            g = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); g.save(f'{H}/{k}-{w}.webp', quality=82, method=6)
        print('ok', n, k, im.size, round(im.width / im.height, 3))
