#!/usr/bin/env python3
"""Faz as imagens do convite (JPG/PNG) a partir das que já existem em v1/. Rode: python3 imagens.py
Nenhuma imagem leva texto. Saída: v1-novos/newsletter/convite-1/ (copiar para v1/newsletter/convite-1/ no repositório)."""
import json, math, os
from PIL import Image, ImageDraw, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__))
V1 = os.path.join(AQUI, '../../../v1/')
SAI = os.path.join(AQUI, 'v1-novos/newsletter/convite-1/')
PRETO = (14, 14, 16)  # o mesmo #0e0e10 dos painéis do e-mail
os.makedirs(SAI, exist_ok=True)

def abre(f): return Image.open(V1 + f).convert('RGB')
def salva(im, nome, q=84):
    p = SAI + nome
    while True:
        im.save(p, quality=q, optimize=True, progressive=True, subsampling=0 if q > 86 else 2)
        if os.path.getsize(p) <= 190_000: break
        q -= 3
    print(f'{nome:28} {im.size} {os.path.getsize(p)//1024} KB q{q}')
def recorta(im, caixa, tam): return im.crop(caixa).resize(tam, Image.LANCZOS)
def funde(im, inicio):
    """Escurece o pé da foto até o preto do painel que vem logo abaixo."""
    w, h = im.size
    m = Image.new('L', (1, h))
    for y in range(h):
        t = max(0, (y / h - inicio) / (1 - inicio)); m.putpixel((0, y), int(255 * (t * t * (3 - 2 * t))))
    return Image.composite(Image.new('RGB', im.size, PRETO), im, m.resize((w, h)))

# Abertura e fecho: 600 px na tela, 1200 px no arquivo
a = abre('leves/6b1041965a4f728c258e53dd_capa-home-aconcagua-alberto-andrich-1600.webp')   # Alberto Andrich / WAS
salva(funde(recorta(a, (60, 0, 1500, 900), (1200, 750)), .60), 'abertura-aconcagua.jpg')
g = abre('leves/5cfc766471000ae19450a75f_WAS_EXPOMETRO_AL_ANDRICH_-_01-1600.webp')         # Alberto Andrich / WAS (pedido dele, 26/12, 23h44)
salva(funde(recorta(g, (0, 40, 1600, 1067), (1200, 770)), .80), 'fecho-la-payunia.jpg')

# Retratos 4:5
R = (360, 450)
def ret(f, cx, topo, larg, nome, pb=False):
    im = abre(f); alt = larg * 5 / 4
    im = recorta(im, (cx - larg / 2, topo, cx + larg / 2, topo + alt), R)
    if pb: im = im.convert('L').convert('RGB')
    salva(im, nome, 86)
ret('leves-c/ThorHeyerdahl-8708f755-960.webp', 173, 0, 260, 'thor-heyerdahl.jpg', True)
ret('leves/6b08ac3b664a553b2c39bda1_bp-retrato-2-960.webp', 480, 20, 660, 'beto-pandiani.jpg')
ret('leves-c/Amundsen_in_fur_skins-12e32ca8-960.webp', 500, 60, 760, 'roald-amundsen.jpg', True)
ret('leves/6b08adab7ed5d091bc868ca4_ib-retrato-3-960.webp', 420, 50, 560, 'igor-bely.jpg')
ret('teaser/ex/yuri-gagarin.webp', 325, 85, 470, 'yuri-gagarin.jpg', True)
ret('leves/5c9f9e1c4ccfeb5a56bce233_Marcos_Palhares-960.webp', 200, 0, 260, 'marcos-palhares.jpg')

# Logo real sobre o preto do cabeçalho (fundo sólido: não some se o aplicativo inverter as cores)
l = Image.open(V1 + 'teaser/img/5cb5ef6c6cf2f5ca394d36e0_logo_WAS_2-B-960.webp').convert('RGBA')
b = Image.new('RGBA', l.size, PRETO + (255,)); b.alpha_composite(l)
b = b.convert('RGB').resize((208, 144), Image.LANCZOS); b.save(SAI + 'logo-was.png'); print('logo', b.size, os.path.getsize(SAI + 'logo-was.png') // 1024, 'KB')

# Mapa: as duas rotas pela Passagem Noroeste, com os traçados do Mapa da aventura (projeção Patterson, regra do site)
def pat(lat):
    f = math.radians(lat); f2 = f * f
    return f * (1.0148 + f2 * f2 * (0.23185 + f2 * (-0.14499 + f2 * 0.02406)))
base = abre('mapa-visao-mundial-4096.jpg'); W, H = base.size
px = lambda lon, lat: ((lon + 180) / 360 * W, H / 2 - pat(lat) * W / (2 * math.pi))
rotas = {r['id']: r for r in json.load(open(V1 + 'mapa-rotas-v2.json'))['rotas']}
x0, y0 = px(-157, 78.6); x1, _ = px(-63, 60); y1 = y0 + (x1 - x0) * 400 / 1200
S = 2; w, h = 1200 * S, 400 * S; k = w / (x1 - x0)
m = base.crop((x0, y0, x1, y1)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2))
m = Image.blend(m, Image.new('RGB', m.size, PRETO), .42)
d = ImageDraw.Draw(m)
def pts(id): return [((X - x0) * k, (Y - y0) * k) for X, Y in (px(*p[:2]) for p in rotas[id]['pts'])]
def tracejada(p, cor, larg, cheio, vazio):
    resto, liga = cheio, True
    for (ax, ay), (bx, by) in zip(p, p[1:]):
        L = math.hypot(bx - ax, by - ay); s = 0
        if L > w: continue
        while s < L:
            e = min(L, s + resto)
            if liga:
                q = [(ax + (bx - ax) * t / L, ay + (by - ay) * t / L) for t in (s, e)]
                d.line(q, fill=cor, width=larg)
                for c in q: d.ellipse((c[0] - larg / 2, c[1] - larg / 2, c[0] + larg / 2, c[1] + larg / 2), fill=cor)
            resto -= e - s; s = e
            if resto <= 1e-6: liga = not liga; resto = cheio if liga else vazio
def cheia(p, cor, larg):
    d.line(p, fill=cor, width=larg, joint='curve')
    for c in (p[0], p[-1]): d.ellipse((c[0] - larg / 2, c[1] - larg / 2, c[0] + larg / 2, c[1] + larg / 2), fill=cor)
am, rp = pts('amundsen-gjoa'), pts('rotapolar')
cheia(rp, (14, 14, 16), 17 * S); cheia(rp, (240, 60, 48), 9 * S)
tracejada(am, (14, 14, 16), 9 * S, 13 * S, 15 * S); tracejada(am, (255, 255, 255), 5 * S, 13 * S, 15 * S)
for c in (rp[0], rp[-1]):
    for r, cor in ((13 * S, (255, 255, 255)), (8 * S, (240, 60, 48))): d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), fill=cor)
salva(m.resize((1200, 400), Image.LANCZOS), 'mapa-passagem-noroeste.jpg', 86)
