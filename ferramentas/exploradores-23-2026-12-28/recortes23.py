"""Recortes da WAS nas fotos dos 23 (28/12/2026). Trabalha sobre as cópias de v1/leves-h; só corta e reduz, nunca amplia. Grava em saida/v1/leves-h.
Dois tipos: o do CORPO tira margem de papel, moldura e carimbo; o do CARTÃO é sempre 3:2 (cartões, categorias e foto de compartilhamento).
Regra do Alberto: nunca cortar a cabeça; se cortar, cortar os pés, até o meio das coxas. Quando o 3:2 não cabe assim, a foto fica inteira na altura escolhida, sobre um fundo desfocado dela mesma ('fundo').
As caixas valem só para o arquivo do Commons que está ao lado: se a foto do perfil mudar, o script avisa e não corta.
Na raiz: python3 -B ferramentas/exploradores-23-2026-12-28/recortes23.py [refazer]"""
import os, sys
from PIL import Image, ImageEnhance, ImageFilter
import comum
H = comum.S + '/v1/leves-h'
# perfil: posição -> (nome do arquivo no Commons, tipo, caixa em pixels da cópia de 1600 (x0, y0, x1, y1), chave nova)
C = {
 'haeckel': {'card': ('Ernst Haeckel by Nicola Perscheid c1910.jpg', 'fundo', (0, 0, 819, 830), 'ernst-haeckel-perscheid-cartao')},
 'maclay': {'card': ('Nicholai Miklukho-Maklai-1880.jpg', 'fundo', (0, 50, 650, 575), 'miklouho-maclay-1880-cartao')},
 'serpa': {'main': ('Le major Serpa Pinto, PA04981.jpg', 'corte', (36, 34, 1568, 1598), 'serpa-pinto-mespless-recorte'), 'card': ('Le major Serpa Pinto, PA04981.jpg', 'fundo', (36, 34, 1568, 1330), 'serpa-pinto-mespless-cartao')},
 'capelo': {'main': ('Hermenegildo Carlos de Brito Capello - A. Fillon - btv1b8453047s (1 of 2).jpg', 'corte', (92, 78, 1524, 2050), 'hermenegildo-capelo-fillon-recorte'), 'card': ('Hermenegildo Carlos de Brito Capello - A. Fillon - btv1b8453047s (1 of 2).jpg', 'fundo', (92, 200, 1524, 1560), 'hermenegildo-capelo-fillon-cartao'),
   'sec': ('Stanley, Serpa Pinto, Roberto Ivens & Brito Capello - btv1b10500996v.jpg', 'corte', (204, 126, 1396, 1000), 'stanley-serpa-pinto-ivens-capelo-1877-recorte')},
 'ivens': {'card': ('Roberto Ivens (SGL).png', 'corte', (0, 290, 1504, 1293), 'roberto-ivens-sgl-cartao'),
   'sec': ('Commissao de cartographia junto do ministerio de marinha e ultramar. Carta do curso do Rio Zaire, de Stanley pool ao Oceano - coordenada por Capello ; e Ivens - btv1b53021198v.jpg', 'corte', (82, 82, 1506, 910), 'carta-rio-zaire-capelo-ivens-1883-recorte')},
 'lacondamine': {'card': ('Carmontelle, Monsieur de la Condamine (1760, détail).jpg', 'fundo', (0, 0, 400, 446), 'la-condamine-carmontelle-1760-cartao'), 'sec': ('Mapa la Condamine.jpg', 'corte', (42, 46, 1572, 756), 'la-condamine-mapa-amazonas-recorte')},
 'maupertuis': {'card': ('Pierre-Louis Moreau de Maupertuis (Levrac-Tournières).jpg', 'fundo', (0, 230, 1283, 1290), 'maupertuis-levrac-tournieres-cartao'), 'sec': ('PierreLouisMaupertuis.jpg', 'corte', (34, 44, 1566, 2262), 'maupertuis-daulle-1741-recorte')},
 'hooker': {'card': ('Joseph Dalton Hooker by George Richmond 1855.png', 'fundo', (0, 40, 1600, 1526), 'joseph-hooker-richmond-1855-cartao'), 'sec': ('Sir Joseph Dalton Hooker. Wood engraving by Butterworth & He Wellcome V0002862.jpg', 'corte', (112, 100, 1484, 1972), 'hooker-lepcha-butterworth-heath-recorte')},
 'catonthompson': {'card': ('Great Zimbabwe (Donjon).jpg', 'corte', (0, 0, 1600, 1067), 'grande-zimbabue-torre-conica-cartao')},
 'agassiz': {'card': ('Louis Agassiz H6.jpg', 'fundo', (0, 90, 1600, 1560), 'louis-agassiz-1865-cartao'), 'sec': ('CH-NB - Grafiken Orts- und Landschaftsansichten - GS-GRAF-ANSI-VS-572.tif', 'corte', (390, 291, 1206, 811), 'geleira-findel-1840-recorte')},
 'hartt': {'card': ('PSM V13 D140 Charles Frederic Hartt.jpg', 'fundo', (0, 170, 1600, 1840), 'charles-hartt-1878-cartao')},
 'muller': {'card': ('Fritz Müller.jpg', 'fundo', (0, 40, 1199, 1240), 'fritz-muller-1877-cartao')},
 'chagas': {'main': ('Carlos Chagas.png', 'corte', (19, 19, 640, 755), 'carlos-chagas-microscopio-recorte'), 'card': ('Carlos Chagas.png', 'fundo', (19, 50, 640, 590), 'carlos-chagas-microscopio-cartao')},
 'habeler': {'card': ('Peter Habeler.jpg', 'corte', (0, 20, 1024, 703), 'peter-habeler-2017-cartao'), 'sec': ('North face.jpg', 'corte', (0, 10, 1384, 904), 'eiger-face-norte-recorte')},
 'kellas': {'main': ('Image from page 74 of "Mount Everest, the reconnaissance, 1921" (1922).jpg', 'corte', (42, 34, 1322, 2090), 'kampa-dzong-1921-recorte'), 'card': ('Image from page 74 of "Mount Everest, the reconnaissance, 1921" (1922).jpg', 'corte', (42, 250, 1322, 1103), 'kampa-dzong-1921-cartao')},
 'roosevelt': {'card': ('Monte Alegre.JPG', 'corte', (0, 80, 1600, 1147), 'monte-alegre-para-cartao')},
 'meggers': {'card': ('Cultura Marajoara - Urna funerária MN 01.jpg', 'fundo', (0, 120, 1600, 1740), 'urna-marajoara-cartao')},
 'uhle': {'card': ('Max Uhle.jpg', 'fundo', (0, 0, 835, 820), 'max-uhle-cartao')},
 'kane': {'card': ('Elisha Kane.jpg', 'fundo', (0, 0, 560, 600), 'elisha-kane-cartao'), 'sec': ('Life in the brig.jpg', 'corte', (26, 14, 1132, 776), 'kane-inverno-no-brigue-recorte')},
 'hayes': {'card': ('Isaac Israel Hayes3.jpg', 'fundo', (0, 100, 1600, 1600), 'isaac-hayes-1863-cartao')},
 'delong': {'card': ('Portrait of George Washington De Long.png', 'fundo', (0, 60, 1548, 1560), 'george-de-long-cartao')},
 'finney': {'card': ("Hokule'aSailing2009.jpg", 'corte', (0, 34, 955, 671), 'hokulea-honolulu-2009-cartao')},
 'bretz': {'main': ('Dry Falls, near Coulee City, Washington - NARA - 294037.jpg', 'corte', (12, 8, 1590, 1112), 'dry-falls-1935-recorte'), 'card': ('Dry Falls, near Coulee City, Washington - NARA - 294037.jpg', 'corte', (12, 50, 1590, 1102), 'dry-falls-1935-cartao'),
   'sec': ('View showing the successive lava flows making up the escarpments of Grand Coulee. This photo made near Dry Falls - NARA - 294046.jpg', 'corte', (16, 24, 1588, 1134), 'grand-coulee-lavas-1935-recorte')}}
CLARO = ('charles-hartt-1878-cartao', 'max-uhle-cartao', 'george-de-long-cartao')  # fundo branco: a emenda some sem escurecer
def fundo(im, luz=.82):
    w, h = round(im.height * 1.5), im.height; e = max(w / im.width, 1); f = im.resize((w, round(h * e)), Image.LANCZOS); y = (f.height - h) // 2; f = f.crop((0, y, w, y + h))
    p = f.resize((max(1, w // 4), max(1, h // 4)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(h / 40)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(h / 60))
    p = ImageEnhance.Brightness(p).enhance(luz) if luz else Image.new('RGB', (w, h), 'white'); p.paste(im, ((w - im.width) // 2, 0)); return p
def chaves(n, P):
    "chaves usadas: main e sec no corpo, card nos cartões. Recorte só vale para o arquivo para o qual foi medido"
    import commons
    k = [commons.chave(c['arquivo']) for c in P['creditos']]; o = {'main': k[0], 'sec': k[1], 'card': k[0]}; av = []
    for pos, (arq, tipo, cx, nova) in C[n].items():
        i = 1 if pos == 'sec' else 0
        if P['creditos'][i]['arquivo'] == arq: o[pos] = nova
        else: av.append(f'{n} {pos}: a foto mudou para "{P["creditos"][i]["arquivo"]}"; sem recorte medido')
    return o, av
def main():
    import commons
    os.makedirs(H, exist_ok=True); falta = []
    for n, P in comum.carrega().items():
        av = chaves(n, P)[1]; print('\n'.join('AVISO ' + a for a in av)) if av else None
        for pos, (arq, tipo, cx, nova) in C[n].items():
            if P['creditos'][1 if pos == 'sec' else 0]['arquivo'] != arq: continue
            org = f'{comum.R}/v1/leves-h/{commons.chave(arq)}-1600.webp'
            if not os.path.exists(org): falta.append(arq); continue
            if os.path.exists(f'{H}/{nova}-800.webp') and 'refazer' not in sys.argv: continue
            im = Image.open(org).convert('RGB'); assert cx[2] <= im.width and cx[3] <= im.height, (nova, im.size); im = im.crop(cx)
            if tipo == 'fundo': im = fundo(im, 0 if nova in CLARO else .82)
            if pos == 'card': assert abs(im.width / im.height - 1.5) < .012, (nova, im.size)
            for w in (1600, 800):
                x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); a = f'{H}/{nova}-{w}.webp'
                teto = 480_000 if w == 1600 else 150_000  # gravura antiga pesa muito em WebP: baixa a qualidade e, se não bastar, a largura
                for ql, lg in ((88 if w == 1600 else 82, 1), (76, 1), (66, 1), (66, .8), (60, .7)):
                    (x if lg == 1 else x.resize((round(x.width * lg), round(x.height * lg)), Image.LANCZOS)).save(a, 'WEBP', quality=ql, method=6)
                    if os.path.getsize(a) <= teto: break
                x = Image.open(a); print(os.path.basename(a), x.size, os.path.getsize(a) // 1024, 'KB')
    print('\n'.join('FALTA em v1/leves-h: ' + a for a in sorted(set(falta))) or 'todos os recortes feitos')
if __name__ == '__main__': main()
