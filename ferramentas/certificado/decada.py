# Certificado de Gratidão da Primeira Década (2016-2026), sem foto. 24/12/2026, pedido do Alberto 20h57.
# uso: WAS_ASSINATURA=/caminho/assinatura.png python3 -B decada.py "Nome da pessoa" NNN "31 de dezembro de 2026" saida [pt|en|es]
# A4 deitado, 300 dpi. Número WAS-10-NNN. O 13 nunca é usado. A assinatura NUNCA entra no repositório, que é público.
import sys, os, math
from PIL import Image, ImageDraw, ImageFont
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')) + '/'
nome, num, data, sai = sys.argv[1:5]; lg = sys.argv[5] if len(sys.argv) > 5 else 'pt'
if num.isdigit():
    if int(num) == 13: raise SystemExit('o número 13 não é usado nos certificados da WAS')
    num = f'{int(num):03d}'
T = {'pt': dict(tit='Certificado de Gratidão', sub='PRIMEIRA DÉCADA', ab='A World Adventure Society agradece, de coração, a',
        p1='que fez parte da construção da nossa história. Em algum momento destes dez primeiros anos, você nos ofereceu o seu tempo, o seu talento, a sua ajuda ou a sua confiança. Foi com gestos assim que um sonho virou caminho.',
        p2='Nenhuma expedição se faz sozinha. Obrigado por ter caminhado conosco: esta década também é sua.',
        cargo='Fundador, World Adventure Society', n='Nº', pe='WORLD ADVENTURE SOCIETY · FUNDADA EM 2016'),
     'en': dict(tit='Certificate of Gratitude', sub='OUR FIRST DECADE', ab='The World Adventure Society offers its heartfelt thanks to',
        p1='who helped build our story. At some point in these first ten years, you gave us your time, your talent, your help or your trust. Gestures like yours turned a dream into a path.',
        p2='No expedition is ever made alone. Thank you for walking with us: this decade is yours too.',
        cargo='Founder, World Adventure Society', n='No.', pe='WORLD ADVENTURE SOCIETY · FOUNDED IN 2016'),
     'es': dict(tit='Certificado de Gratitud', sub='PRIMERA DÉCADA', ab='La World Adventure Society agradece, de corazón, a',
        p1='quien formó parte de la construcción de nuestra historia. En algún momento de estos diez primeros años, nos ofreciste tu tiempo, tu talento, tu ayuda o tu confianza. Con gestos así, un sueño se hizo camino.',
        p2='Ninguna expedición se hace a solas. Gracias por caminar con nosotros: esta década también es tuya.',
        cargo='Fundador, World Adventure Society', n='N.º', pe='WORLD ADVENTURE SOCIETY · FUNDADA EN 2016')}[lg]
W, H = 3508, 2480; FUNDO = (10, 17, 34); RED = (170, 12, 12); VM = (224, 48, 48); BR = (255, 255, 255); TX = (226, 230, 235); CL = (168, 176, 186)
MONT = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def ft(t, w): f = ImageFont.truetype(MONT, t); f.set_variation_by_axes([w]); return f
def lt(e, t): return ImageFont.truetype(R + f'ferramentas/certificado/fontes/Lato-{e}.ttf', t)
def cabe(s, t, w, m):
    while ft(t, w).getlength(s) > m: t -= 2
    return ft(t, w)
c = Image.new('RGB', (W * 2, H * 2), FUNDO); dc = ImageDraw.Draw(c)
for ox, oy, r0, n in ((W * 1.0, -H * .10, 640, 9), (-W * .03, H * 1.08, 420, 8)):
    for k in range(n):
        r = r0 + k * 160
        dc.line([((ox + (r + 36 * math.sin(3 * t + k * .5)) * 1.35 * math.cos(t)) * 2, (oy + (r + 36 * math.sin(3 * t + k * .5)) * math.sin(t)) * 2) for t in (j * math.pi / 180 for j in range(0, 362, 2))], fill=(32, 44, 68), width=7)
# a rota da década: onze pontos, um por ano, de 2016 a 2026
X0, X1, Y = 560, W - 560, 1545
rota = lambda u: (X0 + (X1 - X0) * u, Y - 46 * math.sin(u * math.pi * 3) * (1 - .35 * u))
P = [rota(i / 600) for i in range(601)]
for i in range(0, 600, 10): dc.line([(P[i][0] * 2, P[i][1] * 2), (P[min(i + 6, 600)][0] * 2, P[min(i + 6, 600)][1] * 2)], fill=(120, 131, 148), width=8)
for a in range(11):
    x, y = rota(a / 10); g = a in (0, 10); r = 21 if g else 13
    dc.ellipse(((x - r) * 2, (y - r) * 2, (x + r) * 2, (y + r) * 2), fill=RED if g else FUNDO, outline=BR, width=9)
q = c.resize((W, H), Image.LANCZOS); d = ImageDraw.Draw(q); M = W / 2
d.rectangle((105, 105, W - 105, H - 165), outline=(80, 94, 116), width=4); d.rectangle((133, 133, W - 133, H - 193), outline=RED, width=4)
def cen(m, y, s, f, cor): d.text((m - f.getlength(s) / 2, y), s, font=f, fill=cor)
def esp(m, y, s, f, cor, e):
    x = m - (sum(f.getlength(k) + e for k in s) - e) / 2
    for k in s: d.text((x, y), k, font=f, fill=cor); x += f.getlength(k) + e
def logo(a, s, m, y):
    g = Image.open(R + 'v1/teaser/img/' + a).convert('RGBA'); g = g.crop(g.getbbox()); g = g.resize((s, round(g.height * s / g.width)), Image.LANCZOS); q.paste(g, (round(m - s / 2), round(y)), g); return g.height
def par(y, txt, f, lh, cor, L):
    lin, cur = [], ''
    for p in txt.split():
        if f.getlength((cur + ' ' + p).strip()) > L: lin.append(cur); cur = p
        else: cur = (cur + ' ' + p).strip()
    for l in lin + [cur]: cen(M, y, l, f, cor); y += lh
    return y
logo('5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-1600.webp', 330, M, 205)
cen(M, 575, T['tit'], ft(118, 600), BR); esp(M, 733, T['sub'], ft(42, 700), VM, 16); d.rectangle((M - 230, 815, M + 230, 818), fill=(110, 119, 130))
cen(M, 842 if os.environ.get('WAS_IN_MEMORIAM') else 860, T['ab'], lt('Regular', 54), CL); f = cabe(nome, 138, 700, 2700); MEM = os.environ.get('WAS_IN_MEMORIAM')  # 24/12: linha 'In Memoriam' sob o nome
cen(M, 922 if MEM else 940, nome, f, BR)
if MEM: cen(M, 1084, 'In Memoriam', lt('Italic', 54), CL)
yb0 = 1166 if MEM else 1130; d.rectangle((M - 150, yb0, M + 150, yb0 + 13), fill=RED)
y = par(1212 if MEM else 1190, T['p1'], lt('Regular', 56), 80, TX, 2350)
assert y < 1460, ('texto longo', y)
for a, tx in ((0, '2016'), (10, '2026')):
    x, yy = rota(a / 10); cen(x, yy + 38, tx, ft(38, 700), BR)
par(1665, T['p2'], lt('Italic', 58), 82, BR, 2500)
h2 = logo('5cb5ef6c6cf2f5ca394d36e0_logo_WAS_2-B-1600.webp', 330, M, 1905); esp(M, 1905 + h2 + 20, 'EST. 2016', ft(28, 600), CL, 6)
XA, yb = 260, 2030; ass = os.environ.get('WAS_ASSINATURA')
if ass:
    a = Image.open(ass).convert('RGBA'); a = a.crop(a.getbbox()); e = min(744 / a.width, 228 / a.height); a = a.resize((round(a.width * e), round(a.height * e)), Image.LANCZOS)
    b = Image.new('RGBA', a.size, (238, 242, 248, 255)); b.putalpha(a.getchannel('A')); q.paste(b, (XA + 110, yb + 20 - a.height), b)
d.line((XA, yb, XA + 760, yb), fill=(190, 197, 205), width=4); d.text((XA, yb + 22), 'Alberto Andrich', font=ft(40, 700), fill=BR); d.text((XA, yb + 80), T['cargo'], font=lt('Regular', 36), fill=CL)
def dr(y, s, f, cor): d.text((W - XA - f.getlength(s), y), s, font=f, fill=cor)
dr(yb - 36, data, ft(40, 700), BR); dr(yb + 22, f"{T['n']} WAS-10-{num}", lt('Regular', 36), CL); dr(yb + 68, 'worldadventuresociety.org', lt('Regular', 36), CL)
esp(M, H - 125, T['pe'], ft(26, 600), CL, 5)
q.save(sai + '.png'); q.save(sai + '.pdf', resolution=300, quality=93)
