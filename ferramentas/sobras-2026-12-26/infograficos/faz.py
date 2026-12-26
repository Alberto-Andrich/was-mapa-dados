"""Infográficos da Rota Polar (5) e de Mundo por Terra (1), refeitos em 4 línguas (26/12/2026): "Igor Bely", "A viagem..." e "302 mil km".
Os originais só existem no Webflow; aqui há a cópia em português de 960 px (v1/leves). Os três desenhos (barco, três barcos, quatro em trezentos) vêm dessa cópia, com o texto apagado; o resto é refeito com as fotos do repositório.
Uso: python3 -B faz.py <pasta das fontes: node_modules/@fontsource> <pasta de saída> [nome] [língua]"""
import base64, glob, html, json, os, sys
import cv2, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..') + '/'; LV = R + 'v1/leves/'
FO, SAI = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); SO = sys.argv[3:]; os.makedirs(SAI, exist_ok=True)
from textos import T, MARCA
def b64(p, t): return f'data:{t};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def foto(k): return b64(glob.glob(LV + f'*_{k}-1600.webp')[0], 'image/webp')
FF = ''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:{s};src:url({b64(f'{FO}/{p}/files/{p}-{sub}-{w}-{s}.woff2', 'font/woff2')});unicode-range:{u}}}"
    for n, p, w, s in (('PF', 'playfair-display', 900, 'normal'), ('LA', 'lato', 400, 'normal'), ('LA', 'lato', 700, 'normal'), ('MO', 'montserrat', 700, 'normal'), ('MO', 'montserrat', 800, 'normal'))
    for sub, u in (('latin', 'U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+2074,U+20AC,U+2122,U+2212'), ('latin-ext', 'U+0100-0130,U+0132-0151,U+0154-024F')))
def fundo_apagado(arq, rets):  # apaga o texto: preenche cada retângulo a partir das bordas (o fundo é um degradê liso)
    a = np.asarray(Image.open(glob.glob(LV + arq)[0]).convert('RGB')).astype(np.float32)
    for x0, y0, x1, y1 in rets:
        w, h = x1 - x0, y1 - y0; k = 3
        e = a[y0:y1, x0 - k:x0].mean(1); d = a[y0:y1, x1:x1 + k].mean(1); c = a[y0 - k:y0, x0:x1].mean(0); b = a[y1:y1 + k, x0:x1].mean(0)
        g = lambda v: cv2.GaussianBlur(v[None], (0, 0), 4, borderType=cv2.BORDER_REPLICATE)[0]; e, d, c, b = map(g, (e, d, c, b))
        u = np.linspace(0, 1, w)[None, :, None]; v = np.linspace(0, 1, h)[:, None, None]
        # média das duas interpolações, com peso maior para a borda mais próxima
        lx = e[:, None] * (1 - u) + d[:, None] * u; ly = c[None] * (1 - v) + b[None] * v
        px = 1 / np.minimum(u, 1 - u).clip(.5 / w); py = 1 / (np.minimum(v, 1 - v).clip(.5 / h) * h / w); a[y0:y1, x0:x1] = (lx * px + ly * py) / (px + py)
    p = '/tmp/_fundo.png'; Image.fromarray(a.round().clip(0, 255).astype(np.uint8)).save(p); return b64(p, 'image/png')
CSS = FF + '''*{box-sizing:border-box;margin:0;padding:0;font-variant-numeric:lining-nums!important}body{width:960px;background:#091019;font-family:LA;color:#c3ced8;-webkit-font-smoothing:antialiased}
#q{position:relative;width:960px;overflow:hidden;background:radial-gradient(ellipse 720px 420px at 70% 0,#143150 0,rgba(20,49,80,0) 100%),linear-gradient(#0b1b29,#091622 45%,#070f18)}
#q>*{position:absolute}.k{left:39px;font:700 9.4px/12px MO;letter-spacing:2.05px;color:#8fc9f5;padding-left:31px;white-space:nowrap}.k:before{content:"";position:absolute;left:0;top:4.6px;width:23px;height:2.6px;background:#e0483c}
h1{left:38px;font:900 40px/44px PF;color:#fff;letter-spacing:-.4px}.s{left:39px;font:400 13.7px/20px LA;color:#d3dde6;text-shadow:0 1px 5px rgba(5,11,17,.9)}h1{text-shadow:0 2px 12px rgba(5,11,17,.6)}b{font-weight:700;color:#fff}
.pe{left:39px;right:38px;border-top:1px solid #1c2a38;height:30px}.pe span{position:absolute;left:0;top:10px;font:400 8.5px/12px LA;color:#93a0ad}.pe i{position:absolute;right:0;top:10px;font:800 8.2px/12px MO;letter-spacing:1.65px;color:#fff}.pe i:after{content:"";display:inline-block;width:4px;height:4px;background:#e0483c;border-radius:1px;margin-left:4px;vertical-align:1px}
.t{border-top:1px solid #1f2d3b}.t u{display:block;text-decoration:none;font:700 8.1px/10px MO;letter-spacing:1.6px;color:#94a3b3}.t em{display:table;font:900 46px/50px PF;white-space:nowrap}.t p{font:400 10.4px/14.6px LA;color:#d5dde5}
.g{font:900 104px/110px PF;color:#fff;white-space:nowrap;text-shadow:0 2px 18px rgba(0,0,0,.45);letter-spacing:-1px}.gl{font:700 11.4px/14px MO;letter-spacing:1.6px;white-space:nowrap}.c{font:400 8.5px/11px LA;color:#c3ccd4;text-align:right}
.b{font:400 9.7px/13.3px LA;color:#d0d9e2}.bt{font:700 10.5px/14px MO;letter-spacing:.6px;white-space:nowrap}'''
COR = {'w': '#fff', 'r': '#ff6f61', 'a': '#8fd0ff', 'y': '#ffd76a', 's': '#ff8f80'}
E = lambda s: s  # os textos trazem <b> de propósito
pe = lambda y, t: f'<div class="pe" style="top:{y}px"><span>{t}</span><i>{MARCA}</i></div>'
cab = lambda t, y=36, h=55, s=105, w=575: f'<div class="k" style="top:{y}px">{t["k"]}</div><h1 style="top:{h}px">{t["h"]}</h1><div class="s" style="top:{s}px;width:{w}px">{t["s"]}</div>'
def grade(its, xs, w, ys, tam=46):
    o = ''
    for i, (r, n, tx, c) in enumerate(its):
        o += f'<div class="t" style="left:{xs[i % len(xs)]}px;top:{ys[i // len(xs)]}px;width:{w}px"><u style="padding-top:13px">{r}</u><em style="color:{COR[c]};font-size:{tam}px;line-height:{tam + 4}px;margin-top:3px" class="aj">{n}</em><p style="margin-top:0;padding-right:24px">{tx}</p></div>'
    return o
def foto_topo(f, larg, dy, esc, w=960): return f'<img src="{f}" style="left:0;top:{dy}px;width:{w}px"><div style="left:0;top:0;width:960px;height:{larg}px;background:{esc}"></div>'
def rp_numeros(t):
    return 870, foto_topo(foto('rp-igloo'), 560, -74, 'linear-gradient(rgba(6,13,21,.62) 0,rgba(6,13,21,.42) 70px,rgba(6,13,21,.12) 160px,rgba(6,13,21,0) 215px,rgba(8,16,26,.2) 260px,rgba(9,19,30,.62) 330px,rgba(10,22,34,.93) 400px,#0b1723 440px)') + '<div style="left:0;top:438px;width:960px;height:432px;background:linear-gradient(#0b1723,#091019)"></div>' + cab(t) + \
        f'<div class="g" style="left:36px;top:267px">{t["g"]}</div><div class="gl" style="left:39px;top:384px;color:#8fc9f5">{t["gl"]}</div><div class="c" style="right:38px;top:390px;width:400px">{t["c"]}</div>' + grade(t['n'], (39, 344, 650), 272, (444, 565, 687)) + pe(831, t['pe'])
def mpt_numeros(t):
    return 804, foto_topo(foto('mpt-r12'), 560, -163, 'linear-gradient(rgba(5,11,17,.68) 0,rgba(5,11,17,.64) 90px,rgba(5,11,17,.5) 135px,rgba(5,11,17,.2) 190px,rgba(5,11,17,.14) 235px,rgba(7,14,21,.35) 290px,rgba(8,17,26,.66) 370px,rgba(10,20,30,.95) 432px,#0b151d 450px)', 1075) + '<div style="left:0;top:448px;width:960px;height:356px;background:linear-gradient(#0b151d,#091019)"></div>' + cab(t, w=700) + \
        f'<div class="g" style="right:36px;top:256px;font-size:88px">{t["g"]}</div><div class="gl" style="right:38px;top:360px;color:#f4d3a6">{t["gl"]}</div><div class="c" style="right:38px;top:390px;width:345px">{t["c"]}</div>' + grade(t['n'], (39, 267, 494, 723), 199, (438, 535, 633), 40) + pe(766, t['pe'])
def mpt_numeros_celular(t):  # em pé, 540 px de largura, letra maior
    o = f'<img src="{foto("mpt-r12")}" style="left:-150px;top:-150px;width:960px"><div style="left:0;top:0;width:540px;height:520px;background:linear-gradient(rgba(5,11,17,.6) 0,rgba(5,11,17,.4) 90px,rgba(5,11,17,.05) 200px,rgba(5,11,17,.15) 270px,rgba(9,19,29,.7) 370px,#0b151d 460px)"></div><div style="left:0;top:458px;width:540px;height:760px;background:linear-gradient(#0b151d,#091019)"></div>'
    o += f'<div class="k" style="left:28px;top:34px;font-size:12px">{t["k"]}</div><h1 style="left:27px;top:56px;width:486px;font-size:41px;line-height:44px">{t["h"]}</h1><div class="s" style="left:28px;top:152px;width:470px;font-size:17px;line-height:23px;text-shadow:0 1px 6px #000">{t["s"]}</div>'
    o += f'<div class="g" style="left:26px;top:314px;font-size:92px">{t["g"]}</div><div class="gl" style="left:28px;top:430px;width:484px;white-space:normal;font-size:13px;line-height:18px;letter-spacing:1.2px;color:#f4d3a6">{t["gl"]}</div><div class="c" style="left:28px;top:474px;width:484px;text-align:left;font-size:12px;line-height:16px">{t["c"]}</div>'
    for i, (r, n, tx, c) in enumerate(t['n']):
        o += f'<div class="t" style="left:{28 + 250 * (i % 2)}px;top:{524 + 104 * (i // 2)}px;width:234px"><u style="padding-top:11px;font-size:11px;line-height:14px">{r}</u><em class="aj" style="color:{COR[c]};font-size:40px;line-height:44px">{n}</em><p style="font-size:14.5px;line-height:18px">{tx}</p></div>'
    return 1200, o + f'<div style="left:28px;top:1152px;width:484px;border-top:1px solid #1c2a38;padding-top:9px;font:400 11px/14px LA;color:#93a0ad">{t["pe"]}</div>'
def rp_diario(t):  # sem o mapa desenhado (regra de 26/12, 19h06): a rota está no mapa da WAS, na mesma página
    Y = 178; dia = lambda n: 66 + 18 * n; X = [dia(0), dia(2), 174, 264, dia(17), 660, dia(41), dia(43), dia(46)]; CX = [87 + 98.1 * i for i in range(9)]; CY = Y + 86
    fs = {0: ('rp-tuk', '49% 100%', 190), 6: ('rp-bellot', '80% 50%', 170), 7: ('rp-belugas', '50% 30%', 200), 8: ('rp-g12', '50% 50%', 170)}; cd = (2, 3, 5)
    o = cab(t, w=880) + f'<svg style="left:0;top:0" width="960" height="430" fill="none"><path d="M66 {Y}H894" stroke="#6b7a88" stroke-width="1.4"/>' + ''.join(f'<path d="M{dia(n)} {Y - 3}v6" stroke="#5a6977"/>' for n in range(0, 47))
    for n in (13, 44): o += f'<path d="M{dia(n)} {Y - 9}v18" stroke="#a9b6c2"/>'
    for i in range(9):
        o += f'<path d="M{X[i]} {Y}C{X[i]} {Y + 30} {CX[i]:.0f} {Y + 20} {CX[i]:.0f} {CY - 32}" stroke="#a5423c" stroke-width="1"/><circle cx="{X[i]}" cy="{Y}" r="4" fill="{"#0b1723" if i in cd else "#ff5d4f"}" stroke="#ff5d4f" stroke-width="1.4"/>'
        if i not in fs: o += f'<circle cx="{CX[i]:.0f}" cy="{CY}" r="27" fill="#0b1723" stroke="#c6d3de" stroke-width="1.2"{" stroke-dasharray=\'3 2.4\'" if i in cd else ""}/>'
    o += '</svg>' + ''.join(f'<div style="left:{x}px;top:{Y - 22}px;font:700 8.4px/10px MO;letter-spacing:1.7px;color:#a9b6c2">{m}</div>' for x, m in zip((69, dia(13) + 4, dia(44) + 4), t['m']))
    for i, (d, n, tx) in enumerate(t['n']):
        x = CX[i]
        if i in fs: f, pos, z = fs[i]; o += f'<div style="left:{x - 27:.0f}px;top:{CY - 27}px;width:54px;height:54px;border-radius:50%;border:2px solid #fff;background:url({foto(f)}) {pos}/{z}px auto"></div><div style="left:{x + 13:.0f}px;top:{CY - 30}px;width:17px;height:17px;border-radius:50%;background:#fff;color:#0b1723;font:800 8.4px/17px MO;text-align:center">{i + 1}</div>'
        else: o += f'<div style="left:{x - 27:.0f}px;top:{CY - 16}px;width:54px;text-align:center;font:900 24px/32px PF;color:#fff">{i + 1}</div>'
        o += f'<div style="left:{x - 47:.0f}px;top:{CY + 34}px;width:94px;text-align:center"><div style="font:700 8px/10px MO;letter-spacing:1px;color:#ff7a6e">{d}</div><div style="font:700 9.6px/12px MO;color:#fff;margin-top:3px;letter-spacing:-.1px">{n}</div><div style="font:400 8.9px/11.6px LA;color:#c3ced8;margin-top:4px">{tx}</div></div>'
    return 428, o + f'<div style="left:39px;top:373px;font:400 8.6px/11px LA;color:#93a0ad">{t["o"]}</div>' + pe(392, t['pe'])
def tx(x, y, w, s, cls='b', st=''): return f'<div class="{cls}" style="left:{x}px;top:{y}px;width:{w}px;{st}">{s}</div>'
def rp_igloo(t):
    f = fundo_apagado(*IGLOO)
    o = f'<img src="{f}" style="left:0;top:0;width:960px">' + cab(t, 38, 57, 107, 335)
    L = {0: (750, 206), 1: (750, 320), 2: (750, 428), 3: (38, 344), 4: (38, 452), 5: (38, 239)}; C = ['#a8d8ff', '#ff6f61', '#f5a83a', '#b79bff', '#7fe08a', '#ffd76a']
    for i, (n, s) in enumerate(t['n']): x, y = L[i]; o += tx(x + 21, y - 7, 200, n, 'bt aj2', f'color:{C[i]}') + tx(x, y + 11, 192 if x > 700 else 181, s)
    return 708, o + tx(138, 585, 220, t['v'][0], 'bt', 'font-size:8px;line-height:12px;letter-spacing:1.5px;color:#8fc9f5') + tx(138, 597, 218, t['v'][1], 'b', 'font-size:9.8px;line-height:12.6px') + tx(446, 609, 200, t['m'], 'bt', 'text-align:center;color:#fff;font-size:11.6px;letter-spacing:.2px') + pe(670, t['pe']).replace('border-top', 'x')
def rp_barcos(t):
    f = fundo_apagado(*BARCOS)
    o = f'<img src="{f}" style="left:0;top:0;width:960px">' + cab(t, 38, 57, 107, 560); C = ['#93a6b8', '#ffd76a', '#ff6f61']
    for (a, n, s, c), y, yc, k in zip(t['n'], (341, 695, 947), (479, 800, 1039), C): o += tx(39, y, 90, a, 'bt', 'font-size:8.4px;line-height:11px;letter-spacing:1.5px;color:#a9b6c2') + tx(38, y + 11, 260, n, '', f'font:900 28px/33px PF;color:{k}') + tx(39, y + 45, 258, s) + tx(39, yc, 160, c, '', 'font:400 8.8px/12px LA;color:#93a0ad')
    for m, x, y, k in zip(t['m'], (585, 502, 395), (518, 848, 1076), C): o += tx(x - 60, y, 120, m, 'bt', f'text-align:center;color:{k};font-size:10.6px;letter-spacing:.3px')
    return 1176, o + tx(496, 1016, 260, t['p'], '', 'font:400 9.4px/12px LA;color:#c3ced8') + ''.join(tx(316 + 78 * i, 1111, 40, f'{5 * i}' + ('&nbsp;m' if i == 7 else ''), '', 'text-align:center;font:400 8.6px/11px LA;color:#a9b6c2') for i in range(8)) + pe(1138, t['pe'])
def rp_quatro(t):
    f = fundo_apagado(*QUATRO)
    o = f'<img src="{f}" style="left:0;top:0;width:960px">' + cab(t, 38, 57, 284, 308).replace('<h1 style="', '<h1 style="width:310px;line-height:40px;').replace('class="s" style="', 'class="s" style="font-size:13.4px;line-height:18.4px;')
    o += '<div style="left:36px;top:134px;font:900 142px/152px PF;color:#fff">4</div>' + tx(60, 374, 90, t['l'][0], '', 'font:400 9.6px/12px LA;color:#a9b6c2') + tx(165, 374, 120, t['l'][1], '', 'font:400 9.6px/12px LA;color:#fff') + tx(360, 529, 560, t['o'], '', 'font:400 8.6px/11px LA;color:#93a0ad') + tx(915, 391, 40, 'Igloo', 'bt', 'color:#ff6f61;font-size:10px') + tx(915, 404, 40, '2022', '', 'font:400 9px/12px LA;color:#d0d9e2')
    return 600, o + pe(562, t['pe']).replace('border-top', 'x')
QUATRO = ('*_rp2-quatro-pt-960.webp', [(34, 34, 340, 142), (34, 166, 126, 286), (34, 294, 350, 356), (57, 372, 132, 389), (162, 372, 212, 389), (356, 527, 700, 542), (913, 391, 946, 416), (36, 568, 560, 585), (750, 568, 924, 585)])
BARCOS = ('*_rp2-barcos-pt-960.webp', [(34, 34, 604, 150), (34, 340, 298, 430), (34, 478, 140, 492), (34, 694, 298, 783), (34, 799, 110, 813), (34, 946, 298, 1022), (34, 1038, 110, 1052), (550, 517, 620, 534), (464, 847, 540, 864), (360, 1075, 430, 1092), (720, 1109, 840, 1123), (34, 1131, 926, 1144), (36, 1145, 545, 1161), (750, 1145, 924, 1161)])
IGLOO = ('*_rp2-igloo-pt-960.webp', [(34, 34, 376, 192), (57, 231, 216, 248), (34, 250, 216, 278), (57, 336, 216, 352), (34, 354, 216, 396), (57, 444, 216, 460), (34, 462, 216, 503), (769, 198, 946, 214), (748, 217, 946, 258), (769, 312, 946, 329), (748, 331, 946, 372), (769, 420, 946, 436), (748, 438, 946, 467), (134, 583, 356, 624), (496, 608, 596, 626), (36, 676, 924, 694)])
# Versões em pé para o celular (segunda leitura, 26/12): 540 px de largura, letra maior; a altura sai do conteúdo e é a mesma nas 4 línguas
FUNDO_C = 'radial-gradient(ellipse 480px 520px at 80% 0,#143150 0,rgba(20,49,80,0) 100%),linear-gradient(#0b1b29,#091622 45%,#070f18)'
CC = f"""<style>#q{{background:{FUNDO_C}!important}}.fl{{position:relative!important;padding:34px 28px 26px}}.fl .k{{position:relative;left:0;font-size:12px;line-height:15px}}.fl .k:before{{top:6px}}.fl h1{{position:relative;left:-1px;font-size:41px;line-height:45px;margin-top:8px}}
.fl .s{{position:relative;left:0;font-size:17px;line-height:23.5px;margin-top:8px}}.fl .o{{font:400 12.5px/17px LA;color:#a3b0bc;margin-top:18px}}.fl .z{{border-top:1px solid #1c2a38;margin-top:18px;padding-top:10px;font:400 12px/16px LA;color:#a3b0bc}}.fl .n{{font:700 17px/21px MO;color:#fff}}.fl .x{{font:400 16px/21.5px LA;color:#d5dde5;margin-top:4px}}</style>"""
cabc = lambda t: f'<div class="k">{t["k"]}</div><h1>{t["h"]}</h1><div class="s">{t["s"]}</div>'
flui = lambda t, meio, fora='': CC + fora + f'<div class="fl">{meio}<div class="z">{t["pe"]}</div></div>'
def recorte(f, x0, y0, x1, y1, larg, st=''): e = larg / (x1 - x0); return f'<div style="position:relative;width:{larg}px;height:{(y1 - y0) * e:.1f}px;background:url({f}) {-x0 * e:.1f}px {-y0 * e:.1f}px/{960 * e:.1f}px auto no-repeat;{st}">'
def rp_numeros_c(t):
    o = f'<img src="{foto("rp-igloo")}" style="left:-330px;top:20px;width:960px"><div style="left:0;top:0;width:540px;height:561px;background:linear-gradient(#0a1420 20px,rgba(8,16,26,.8) 90px,rgba(8,16,26,.5) 190px,rgba(8,16,26,0) 260px,rgba(8,16,26,0) 370px,rgba(9,19,30,.75) 450px,#0b1a28 540px)"></div>'
    g = ''.join(f'<div class="t" style="width:234px;padding-bottom:16px"><u style="padding-top:11px;font-size:12px;line-height:15px">{r}</u><em class="aj" style="color:{COR[c]};font-size:42px;line-height:46px">{n}</em><p style="font-size:16px;line-height:20.5px">{x}</p></div>' for r, n, x, c in t['n'])
    return 0, flui(t, cabc(t) + f'<div style="height:{{V}}px"></div><div class="g" style="font-size:96px;line-height:100px">{t["g"]}</div><div class="gl" style="font-size:14px;line-height:18px;letter-spacing:1.3px;color:#8fc9f5;margin-top:8px">{t["gl"]}</div><div class="c" style="font-size:12.5px;line-height:17px;text-align:left;margin:6px 0 20px">{t["c"]}</div><div style="display:grid;grid-template-columns:234px 234px;gap:0 16px">{g}</div>', o)
def rp_diario_c(t):
    fs = {0: ('rp-tuk', '49% 100%', 260), 6: ('rp-bellot', '80% 50%', 235), 7: ('rp-belugas', '50% 30%', 275), 8: ('rp-g12', '50% 50%', 235)}; cd = (2, 3, 5); o = ''
    for i, (d, n, x) in enumerate(t['n']):
        bola = f'border:2px solid #fff;background:url({foto(fs[i][0])}) {fs[i][1]}/{fs[i][2]}px auto' if i in fs else f'border:1.5px {"dashed" if i in cd else "solid"} #c6d3de;background:#0b1723;font:900 32px/69px PF;color:#fff;text-align:center'
        num = f'<div style="position:absolute;left:52px;top:-3px;width:24px;height:24px;border-radius:50%;background:#fff;color:#0b1723;font:800 12px/24px MO;text-align:center">{i + 1}</div>' if i in fs else ''
        fio = '' if i == 8 else '<div style="position:absolute;left:35px;top:72px;bottom:0;width:2px;background:#a5423c"></div>'
        o += f'<div style="position:relative;padding:0 0 {26 if i < 8 else 0}px 94px;min-height:{98 if i < 8 else 72}px">{fio}<div style="position:absolute;left:0;top:0;width:72px;height:72px;border-radius:50%;{bola}">{i + 1 if i not in fs else ""}</div>{num}' + (f'<div style="font:700 13px/16px MO;letter-spacing:1.2px;color:#ff7a6e;margin-bottom:3px">{d}</div>' if d != '&nbsp;' else '') + f'<div class="n">{n}</div><div class="x">{x}</div></div>'
    return 0, flui(t, cabc(t) + f'<div style="height:28px"></div>{o}<div class="o">{t["o"]}</div>')
def rp_igloo_c(t):
    f = fundo_apagado(IGLOO[0], IGLOO[1] + [(747, 196, 768, 216), (747, 310, 768, 331), (747, 418, 768, 438)]); C = ['#a8d8ff', '#ff6f61', '#f5a83a', '#b79bff', '#7fe08a', '#ffd76a']; P = {0: (738, 208), 1: (738, 322), 2: (738, 430), 3: (222, 345), 4: (222, 453), 5: (222, 240)}
    b = lambda i, x, y, k: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{k}px;height:{k}px;border-radius:50%;background:{C[i]};color:#0b1723;font:800 {k * .54:.0f}px/{k}px MO;text-align:center">{i + 1}</div>'
    e = 540 / 560; des = recorte(f, 205, 84, 765, 650, 540, 'margin:6px -28px 0;-webkit-mask-image:linear-gradient(transparent 0,#000 40px,#000 526px,transparent)') + ''.join(b(i, (x - 205) * e - 14, (y - 84) * e - 14, 28) for i, (x, y) in P.items()) + f'<div style="position:absolute;left:{(446 - 205) * e:.0f}px;top:{(607 - 84) * e:.0f}px;width:{200 * e:.0f}px;text-align:center;font:700 16px/20px MO;color:#fff">{t["m"]}</div></div>'
    l = ''.join(f'<div style="position:relative;padding:0 0 18px 42px">{b(i, 0, 0, 28)}<div class="n" style="color:{C[i]};line-height:28px">{n}</div><div class="x" style="margin-top:2px">{x}</div></div>' for i, (n, x) in enumerate(t['n']))
    v = recorte(f, 36, 556, 130, 650, 94, 'position:absolute;left:0;top:0;border-radius:50%') + '</div>'
    return 0, flui(t, cabc(t) + des + f'<div style="height:16px"></div>{l}<div style="position:relative;padding:14px 0 0 112px;min-height:94px">{v}<div style="font:700 12.5px/16px MO;letter-spacing:1.4px;color:#8fc9f5">{t["v"][0]}</div><div class="x" style="font-size:14.5px;line-height:19px">{t["v"][1]}</div></div>')
def rp_barcos_c(t):
    f = fundo_apagado(*BARCOS); C = ['#93a6b8', '#ffd76a', '#ff6f61']; e = 540 / 636; o = ''
    for (a, n, x, c), (y0, y1), mx, my, k in zip(t['n'], ((172, 536), (540, 866), (876, 1092)), (585, 502, 395), (518, 848, 1076), C):
        o += f'<div style="border-top:1px solid #1f2d3b;margin-top:20px;padding-top:16px;font:700 13px/16px MO;letter-spacing:1.6px;color:#a9b6c2">{a}</div><div style="font:900 38px/44px PF;color:{k}">{n}</div>' + recorte(f, 300, y0, 936, y1, 540, 'margin:2px -28px 0') + f'<div style="position:absolute;left:{(mx - 300) * e - 100:.0f}px;top:{(my - y0) * e:.0f}px;width:200px;text-align:center;font:700 15px/16px MO;color:{k}">{t["m"][C.index(k)]}</div></div><div class="x" style="margin-top:8px">{x}</div><div class="x" style="color:{k};font-weight:700">{c}</div>'
    return 0, flui(t, cabc(t) + o + f'<div class="o" style="color:#d5dde5;font-size:14px">{recorte(f, 476, 1008, 488, 1037, 14, "display:inline-block;vertical-align:middle;margin-right:8px")}</div>{t["p"]}</div>')
def rp_quatro_c(t):
    f = fundo_apagado(*QUATRO); ic = lambda x: recorte(f, x - 9, 371, x + 9, 389, 27, 'display:inline-block;vertical-align:middle;margin-right:6px') + '</div>'
    return 0, flui(t, f'<div class="k">{t["k"]}</div><h1 style="width:460px">{t["h"]}</h1><div style="font:900 170px/170px PF;color:#fff;margin:6px 0 0 -3px">4</div><div class="s" style="font-size:18.5px;line-height:25.5px">{t["s"]}</div>' + recorte(f, 345, 158, 897, 508, 540, 'margin:20px -28px 0;-webkit-mask-image:linear-gradient(transparent 0,#000 14px,#000 325px,transparent)') + f'</div><div style="font:400 15px/27px LA;color:#c3ced8;margin-top:12px">{ic(46)}{t["l"][0]} &nbsp; {ic(151)}<span style="color:#fff">{t["l"][1]}</span> &nbsp; {recorte(f, 862, 387, 897, 422, 30, "display:inline-block;vertical-align:middle;margin-right:6px;border-radius:50%")}</div><b style="color:#ff6f61">Igloo, 2022</b></div><div class="o">{t["o"]}</div>')
FAZ = {'rota-polar-numeros': rp_numeros, 'rota-polar-dia-a-dia': rp_diario, 'rota-polar-igloo': rp_igloo, 'rota-polar-tres-barcos': rp_barcos, 'rota-polar-quatro': rp_quatro, 'mundo-por-terra-numeros': mpt_numeros, 'mundo-por-terra-numeros-celular': mpt_numeros_celular,
    'rota-polar-numeros-celular': rp_numeros_c, 'rota-polar-dia-a-dia-celular': rp_diario_c, 'rota-polar-igloo-celular': rp_igloo_c, 'rota-polar-tres-barcos-celular': rp_barcos_c, 'rota-polar-quatro-celular': rp_quatro_c}
with sync_playwright() as p:
    nav = p.chromium.launch()
    def alto(corpo):  # altura do conteúdo que flui (só nas versões em pé da Rota Polar)
        pg = nav.new_page(viewport={'width': 540, 'height': 900}); pg.set_content(f'<style>{CSS}#q{{width:540px}}</style><div id="q">{corpo}</div>'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(120); a = pg.evaluate("[document.querySelector('.fl').offsetHeight,(document.querySelector('.fl .g')||{offsetTop:0}).offsetTop]"); pg.close(); return a
    for nome, fn in FAZ.items():
        if SO and SO[0] not in nome: continue
        H = {}
        if fn(T[nome.replace('-celular', '')]['pt'])[0] == 0:
            for l in ('pt', 'en', 'es', 'fr'): c = fn(T[nome.replace('-celular', '')][l])[1]; g = alto(c.replace('{V}', '0'))[1]; v = max(0, 408 - g); c = c.replace('{V}', str(v)); H[l] = [alto(c)[0], c]
            hm = max(h for h, _ in H.values()); H = {l: (hm, c) for l, (_, c) in H.items()}
        for l in ('pt', 'en', 'es', 'fr'):
            if len(SO) > 1 and l != SO[1]: continue
            h, corpo = H[l] if H else fn(T[nome.replace('-celular', '')][l]); w = 540 if 'celular' in nome else 960
            pg = nav.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2)
            pg.set_content(f'<html lang="{l}"><style>{CSS}#q{{width:{w}px;height:{h}px}}</style><div id="q">{corpo}</div></html>'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(150)
            # nenhum texto pode sair do quadro nem encostar no vizinho
            ruim = pg.evaluate('''()=>{const o=[];document.querySelectorAll('.g').forEach(g=>{let f=parseFloat(getComputedStyle(g).fontSize);const L=()=>{const r=document.createRange();r.selectNodeContents(g);return r.getBoundingClientRect()};while(L().right>document.querySelector('#q').offsetWidth-26&&f>40){f-=1;g.style.fontSize=f+'px'}});document.querySelectorAll('.t').forEach(t=>{const e=t.querySelector('em');let f=parseFloat(getComputedStyle(e).fontSize),f0=f;while(e.offsetWidth>t.clientWidth-4&&f>20){f-=1;e.style.fontSize=f+'px'}if(f<f0)o.push('letra '+f+' '+e.textContent)});
              const Q=document.querySelector('#q').getBoundingClientRect(),bx=[...document.querySelectorAll('#q>div,#q>h1')].filter(d=>d.textContent.trim()&&!d.classList.contains('pe')).map(d=>{const r=document.createRange();r.selectNodeContents(d);return [r.getBoundingClientRect(),d.textContent.slice(0,40)]});
              bx.forEach(([r,t],i)=>{if(r.left<Q.left||r.right>Q.right||r.bottom>Q.bottom)o.push('fora '+t);bx.slice(i+1).forEach(([s,u])=>{const x=Math.min(r.right,s.right)-Math.max(r.left,s.left),y=Math.min(r.bottom,s.bottom)-Math.max(r.top,s.top);if(x>1&&y>12)o.push('encosta '+t+' | '+u+' '+Math.round(y))})});return o}''')
            pg.screenshot(path='/tmp/_q.png'); pg.close(); im = Image.open('/tmp/_q.png').convert('RGB')
            g = 1080 if w == 540 else 1920; im.save(f'{SAI}/{nome}-{l}-{g}.webp', quality=84, method=6); im.resize((g // 2, round(im.height / 2)), Image.LANCZOS).save(f'{SAI}/{nome}-{l}-{g // 2}.webp', quality=86, method=6)
            print(nome, l, im.size, os.path.getsize(f'{SAI}/{nome}-{l}-{g}.webp') // 1024, 'KB', ruim or '')
    nav.close()
