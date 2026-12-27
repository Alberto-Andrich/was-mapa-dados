"""Recortes da WAS em 3:2 para os 13 exploradores (27/12/2026). Trabalha sobre as cópias de v1/leves-h; só corta e reduz, nunca amplia.
Regra do Alberto: nunca cortar a cabeça; se cortar, cortar os pés, até o meio das coxas. Quando o 3:2 não cabe assim, a foto fica inteira na altura escolhida,
sobre um fundo desfocado dela mesma (tipo 'fundo', como v1/series/encontros/cartao-bly-1.webp).
Uso, na raiz: python3 -B ferramentas/exploradores-13-2026-12-27/recortes.py [pasta-de-saida]   (sem pasta grava em v1/leves-h; não sobrescreve)
Desfazer: apagar as chaves de lote.json e as linhas de foto em ajustes.py; as fotos inteiras continuam no lugar."""
import os, sys
from PIL import Image, ImageFilter, ImageEnhance
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); H = R + '/v1/leves-h/'
# foto inteira | caixa em pixels da cópia de 1600 (x0, y0, x1, y1) | tipo | chave nova
LISTA = [
 ('JoaoRibeirodeBarros-7db0f04b', (4, 2, 418, 470), 'fundo', 'joao-ribeiro-de-barros-recorte'),
 ('Mrs__Oren_Root_LCCN2014692864-4063dad9', (306, 140, 1281, 790), 'corte', 'aida-de-acosta-bain-recorte'),
 ('Tom_Crean__Scott_s_Antarctic_Expedition__c1911-efe55ba8', (0, 10, 1600, 1400), 'fundo', 'tom-crean-ponting-1911-recorte'),
 ('Octavie_Coudreau-2591fed4', (2, 15, 404, 395), 'fundo', 'octavie-coudreau-recorte'),
 ('POMA1105-df0c2c40', (0, 440, 767, 1062), 'fundo', 'guaman-poma-camina-el-autor-recorte'),
 ('Amir_Mehdi_-_Hunza_Mehdi-60c23c64', (17, 24, 605, 690), 'fundo', 'amir-mehdi-medalhas-recorte'),
 ('Retrato_de_Agustin_Lizarraga-1d2cc249', (0, 0, 1174, 1106), 'fundo', 'agustin-lizarraga-recorte'),
 ('Maria_Reiche-8dc9618f', (0, 740, 1600, 1807), 'corte', 'maria-reiche-vista-alegre-recorte'),
 ('KatiaMauriceKrafft-f7cbe3e8', (0, 40, 221, 306), 'fundo', 'katia-krafft-usgs-1990-recorte'),
 ('KatiaMauriceKrafft-f7cbe3e8', (212, 0, 500, 306), 'fundo', 'maurice-krafft-usgs-1990-recorte')]
CLARO = ('agustin-lizarraga-recorte', 'guaman-poma-camina-el-autor-recorte')  # papel e fundo lisos: a emenda some sem escurecer
def fundo(im, luz=.82):
    w, h = round(im.height * 1.5), im.height; e = max(w / im.width, 1); f = im.resize((w, round(h * e)), Image.LANCZOS); y = (f.height - h) // 2; f = f.crop((0, y, w, y + h))
    p = f.resize((max(1, w // 4), max(1, h // 4)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(h / 40)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(h / 60))
    p = ImageEnhance.Brightness(p).enhance(luz); p.paste(im, ((w - im.width) // 2, 0)); return p
def main(saida):
    os.makedirs(saida, exist_ok=True)
    for k, cx, tipo, nova in LISTA:
        im = Image.open(f'{H}{k}-1600.webp').convert('RGB').crop(cx)
        if tipo == 'fundo': im = fundo(im, 1 if nova in CLARO else .82)
        assert abs(im.width / im.height - 1.5) < .01, (nova, im.size)
        for w in (1600, 800):
            a = f'{saida}/{nova}-{w}.webp'
            if os.path.exists(a): print('já existe', a); continue
            x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            x.save(a, 'WEBP', quality=88 if w == 1600 else 82, method=6); print(os.path.relpath(a, R), x.size, os.path.getsize(a) // 1024, 'KB')
if __name__ == '__main__': main(sys.argv[1] if len(sys.argv) > 1 else H.rstrip('/'))
