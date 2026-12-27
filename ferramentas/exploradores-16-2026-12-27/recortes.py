"""Recortes da WAS nas fotos do lote dos 16 (27/12/2026). Trabalha sobre as cópias de v1/leves-h; só corta e reduz, nunca amplia.
Uso, na raiz: python3 -B ferramentas/exploradores-16-2026-12-27/recortes.py [pasta-de-saida]   (sem pasta grava em v1/leves-h; não sobrescreve)
Desfazer: apagar as chaves de lote.json e as linhas de recorte() em ajustes.py; as fotos inteiras continuam no lugar."""
import os, sys
from PIL import Image
R = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); H = R + '/v1/leves-h/'
# foto inteira | caixa em pixels da cópia de 1600 (x0, y0, x1, y1) | chave nova
LISTA = [
 ('H__Barth_-_Otto_Speckter_lith__-_btv1b105015633-408db55d', (250, 440, 1318, 1612), 'heinrich-barth-speckter-1853-recorte'),
 ('Frederick_Buxton_Abbega_and_James_Henry_Dorugu-4650f3e0', (68, 142, 900, 1242), 'abbega-dorugu-1868-recorte'),
 ('Crules__i_e__Cruls__-_btv1b53100783s-1a30a718', (102, 152, 1506, 2108), 'luiz-cruls-nadar-recorte'),
 ('Marianne_North_in_Mrs_Cameron_s_house_in_Ceylon__by_Julia_Ma-fcf58e4c', (30, 125, 1570, 1896), 'marianne-north-cameron-1877-recorte'),
 ('Tahuata_CoteHapatoni_20061113-1151c2d5', (391, 0, 1389, 499), 'tahuata-hapatoni-2006-recorte'),
 ('Wilhelm_von_R_mann_-_Prinzessin_Therese_von_Bayern-5926a9de', (0, 0, 1521, 1014), 'therese-bayern-ruemann-recorte')]
def main(saida):
    for k, cx, nova in LISTA:
        im = Image.open(f'{H}{k}-1600.webp').convert('RGB').crop(cx)
        for w in (1600, 800):
            a = f'{saida}/{nova}-{w}.webp'
            if os.path.exists(a): print('já existe', a); continue
            x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            x.save(a, 'WEBP', quality=88 if w == 1600 else 82, method=6); print(os.path.relpath(a, R), x.size, os.path.getsize(a) // 1024, 'KB')
if __name__ == '__main__': main(sys.argv[1] if len(sys.argv) > 1 else H.rstrip('/'))
