"""Recortes da WAS nas fotos dos 30 (e dos 5 desligados) (1/1/2027): principal, segunda e cartão 3:2. Trabalha sobre as cópias de v1/leves-h; só corta e reduz, nunca amplia. Grava em saida/v1/leves-h.
Regra do Alberto: nunca cortar a cabeça; retrato em busto, até o peito, com respiro acima da cabeça. As caixas estão em caixas.json, em frações da imagem.
Na raiz, com P=ferramentas/exploradores-30b-2027-01-01:
  python3 -B $P/recortes30.py lista                 escreve FOTOS-A-PEDIR.txt (nomes do Commons, ou chaves de bustos em alta, que ainda não estão em v1/leves-h)
  python3 -B $P/recortes30.py atualizar             se a conferência trocou uma foto: põe uma caixa provisória, por olhar, para a foto nova
  python3 -B $P/recortes30.py fazer [letras]           corta o que já chegou e diz o que falta
  python3 -B $P/recortes30.py prova <pasta> [letras]   folha de prova (prova-1.png...), para OLHAR: a foto inteira com a caixa em vermelho, o cartão e o corpo
  python3 -B $P/recortes30.py visto <slug> [main|sec|card]   depois de olhar: marca como visto (sem isso "montar.py ids" não grava)"""
import json, os, re, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
import comum, commons
C = comum.J(comum.B + '/caixas.json'); H = comum.S + '/v1/leves-h'; POS = ('main', 'sec', 'card')
def posic(P): return POS if len(P['creditos']) > 1 else ('main', 'card')  # Orundellico, Yuranigh e Tommy Windich (D): uma foto só
def cx(n, P, p):
    "a caixa que vale: a da troca, se a foto nova chegou; e o recorte pedido do original (alta), quando já está em v1/leves-h"
    c = C[n].get('troca', {}).get(p); c = c if c and c['arquivo'] == nc(P, p) else C[n][p]
    if c.get('alta') and comum.tem(c['alta']): c = {**c, 'origem': c['alta'], 'caixa': [0, 0, 1, 1], 'visto': c.get('visto_alta', False), **({'tipo': 'pronta'} if c['tipo'] == 'corte' else {})}
    return c
def nc(P, pos): return P['creditos'][1 if pos == 'sec' else 0]['arquivo']
def org(arq, c=None): return comum.acha(f"v1/leves-h/{(c or {}).get('origem') or comum.chave(arq)}-1600.webp")  # com origem: o busto em alta
def fonte(n, P, pos): return org(nc(P, pos), cx(n, P, pos) if vale(n, P, pos) else None)
def vale(n, P, pos): return cx(n, P, pos)['arquivo'] == nc(P, pos)
def cortada(n, P, pos): return vale(n, P, pos) and cx(n, P, pos)['tipo'] != 'inteira'
def chaves(n, P):
    "chaves usadas: main e sec no corpo, card nos cartões. A caixa só vale para o arquivo para o qual foi medida"
    av = [f'{n} {p}: a foto mudou para "{nc(P, p)}"; rever caixas.json' for p in posic(P) if not vale(n, P, p)]
    k = {}
    for p in posic(P): c = cx(n, P, p); k[p] = (c['origem'] if c['tipo'] == 'pronta' else c['chave']) if cortada(n, P, p) else comum.chave(nc(P, p))
    return k, av
def cap_card(n, P):
    "legenda do cartão = a do corpo + como a foto foi cortada para o 3:2"
    c = comum.ajustes.CAP_CARD.get(n, P['foto']['cap']) if cortada(n, P, 'card') else P['foto']['cap']
    if not cortada(n, P, 'card') or cx(n, P, 'card')['tipo'] == 'iniciais': return dict(c)
    if c['pt'].endswith('Foto recortada.'): return dict(c)
    R_, D_ = comum.ajustes.REC, comum.ajustes.DESF; f = D_ if cx(n, P, 'card')['tipo'] == 'fundo' and not cx(n, P, 'card').get('claro') else R_
    return {l: (c[l][:-len(R_[l])] if c[l].endswith(R_[l]) else c[l]) + f[l] for l in comum.LG}
def legendas(n, P):
    "foto do corpo cortada: a legenda e o crédito dizem"
    if cortada(n, P, 'main') and cx(n, P, 'main')['tipo'] != 'ar': comum.ajustes.detalhe(n, P)
    for i, p in enumerate(posic(P)[:-1]):
        if cortada(n, P, p): comum.ajustes.recorte(P, i)
    return P
def papel(im):
    "cor do papel: a mediana da primeira faixa do alto"
    f = im.crop((0, 0, im.width, max(2, im.height // 60))).resize((64, 1), Image.BOX); px = [f.getpixel((i, 0)) for i in range(64)]; return tuple(sorted(p[i] for p in px)[32] for i in range(3))
def ar(im, k):
    "respiro acima da cabeça: faixa da cor do papel, com a emenda suavizada"
    if not k: return im
    h = round(im.height * k); x = Image.new('RGB', (im.width, im.height + h), papel(im)); x.paste(im, (0, h)); s = max(4, h // 3)
    m = Image.linear_gradient('L').resize((im.width, s)); x.paste(im.crop((0, 0, im.width, s)), (0, h)); x.paste(Image.composite(im.crop((0, 0, im.width, s)), Image.new('RGB', (im.width, s), papel(im)), m), (0, h)); return x
def fundo(im, luz=.82):
    w, h = round(im.height * 1.5), im.height
    if im.width >= w: x = (im.width - w) // 2; return im.crop((x, 0, x + w, h))  # já é larga: só tira dos lados
    e = w / im.width; f = im.resize((w, round(h * e)), Image.LANCZOS); y = (f.height - h) // 2; f = f.crop((0, y, w, y + h))
    p = f.resize((max(1, w // 4), max(1, h // 4)), Image.BILINEAR).filter(ImageFilter.GaussianBlur(h / 40)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(h / 60))
    p = ImageEnhance.Brightness(p).enhance(luz) if luz else Image.new('RGB', (w, h), papel(im)); m = Image.new('L', im.size, 255)
    if not luz:  # papel: some com a emenda dos lados
        b = im.width // 20; g = Image.linear_gradient('L').rotate(90, expand=True).resize((b, im.height)); m.paste(g, (0, 0)); m.paste(g.transpose(Image.FLIP_LEFT_RIGHT), (im.width - b, 0))
    p.paste(im, ((w - im.width) // 2, 0), m); return p
def fora_do_oval(im, o):
    "retrato oval sobre papel: pinta fora do oval com a cor do fundo do próprio retrato (a da borda de cima), para o busto não levar cantos de papel"
    W_, H_ = im.size; cx_, cy, rx, ry = o[0] * W_, o[1] * H_, o[2] * W_, o[3] * H_; import math
    px = sorted(im.getpixel((min(W_ - 1, max(0, round(cx_ + .93 * rx * math.sin(t)))), min(H_ - 1, max(0, round(cy - .93 * ry * math.cos(t)))))) for t in [x / 20 for x in range(-20, 21)]); cor = px[len(px) // 2]
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse([cx_ - rx, cy - ry, cx_ + rx, cy + ry], fill=255); m = m.filter(ImageFilter.GaussianBlur(W_ / 60)); m2 = Image.new('L', im.size, 0); ImageDraw.Draw(m2).ellipse([cx_ - rx, cy - ry, cx_ + rx, cy + ry], fill=255)
    m = Image.composite(m.point(lambda v: max(0, min(255, (v - 128) * 2))), Image.new('L', im.size, 0), m2); return Image.composite(im, Image.new('RGB', im.size, cor), m)
def iniciais(k, t):
    "arte com as iniciais, para quem não tem retrato que se possa usar (Tevake e Victor Hess)"
    os.makedirs(H, exist_ok=True); im = Image.new('RGB', (1600, 1067), '#1d2a33'); d = ImageDraw.Draw(im); p = next(x for x in ('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf') if os.path.exists(x))
    d.rectangle([60, 60, 1540, 1007], outline='#b98a4a', width=4); d.text((800, 533), t, font=ImageFont.truetype(p, 420), fill='#e6d3ae', anchor='mm')
    for w in (1600, 800): im.resize((w, round(1067 * w / 1600)), Image.LANCZOS).save(f'{H}/{k}-{w}.webp', 'WEBP', quality=88)
def corta(c, im):
    im = im.convert('RGB'); im = fora_do_oval(im, c['oval']) if c.get('oval') else im
    a, b, d, e = c['caixa']; im = im.crop((round(a * im.width), round(b * im.height), round(d * im.width), round(e * im.height))); im = ar(im, c.get('ar', 0))
    return fundo(im, 0 if c.get('claro') else .82) if c['tipo'] == 'fundo' else tres2(im, c.get('foco', .5)) if c['tipo'] == 'tres2' else im
def tres2(im, foco):
    "o maior 3:2 que cabe na caixa; foco diz de que lado encosta"
    w, h = (im.width, round(im.width / 1.5)) if im.width / im.height < 1.5 else (round(im.height * 1.5), im.height); x, y = round((im.width - w) * foco), round((im.height - h) * foco); return im.crop((x, y, x + w, y + h))
def no_32(im):
    "acerto fino do cartão: até 3% de sobra sai embaixo ou nos lados, nunca em cima"
    r = im.width / im.height; assert abs(r / 1.5 - 1) < .03, ('cartão longe de 3:2', im.size, round(r, 3))
    w, h = (im.width, round(im.width / 1.5)) if r < 1.5 else (round(im.height * 1.5), im.height); x = (im.width - w) // 2; return im.crop((x, 0, x + w, h))
def falta(ns, Ps): return sorted({(cx(n, Ps[n], p).get('origem') if vale(n, Ps[n], p) else '') or nc(Ps[n], p) for n in ns for p in posic(Ps[n]) if not os.path.exists(fonte(n, Ps[n], p))})
def nao_vistos(ns, Ps): return [f'{n} {p}' for n in ns for p in posic(Ps[n]) if not cx(n, Ps[n], p).get('visto') or not vale(n, Ps[n], p)]
def fazer(ns, Ps):
    os.makedirs(H, exist_ok=True); ruim = []
    for n in ns:
        for a in chaves(n, Ps[n])[1]: print('AVISO', a)
        for pos in posic(Ps[n]):
            c = cx(n, Ps[n], pos); o = fonte(n, Ps[n], pos)
            if vale(n, Ps[n], pos) and c['tipo'] == 'iniciais': iniciais(c['chave'], c['texto']); continue
            if c['tipo'] == 'pronta' and not comum.tem(c['origem'], 800): x = Image.open(o).convert('RGB'); x.thumbnail((800, 4000), Image.LANCZOS); x.save(f"{H}/{c['origem']}-800.webp", 'WEBP', quality=84); print(c['origem'] + '-800.webp feito da versão de 1600')
            if not cortada(n, Ps[n], pos) or c['tipo'] == 'pronta' or not os.path.exists(o): continue
            try:
                im = corta(c, Image.open(o))
                if pos == 'card': im = no_32(im)
            except AssertionError as x: ruim.append(f'{n} {pos}: {x}'); continue
            for w in (1600, 800):
                x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS); a = f"{H}/{c['chave']}-{w}.webp"; teto = 480_000 if w == 1600 else 150_000
                for ql, lg in ((88 if w == 1600 else 82, 1), (76, 1), (66, 1), (66, .8), (60, .7)):
                    (x if lg == 1 else x.resize((round(x.width * lg), round(x.height * lg)), Image.LANCZOS)).save(a, 'WEBP', quality=ql, method=6)
                    if os.path.getsize(a) <= teto: break
                print(os.path.basename(a), Image.open(a).size, os.path.getsize(a) // 1024, 'KB')
    f = falta(ns, Ps); print('\n'.join('FALTA em v1/leves-h: ' + a for a in f) or 'todas as fotos chegaram'); print('\n'.join('ERRO ' + x for x in ruim)); return ruim
def prova(D, ns, Ps):
    os.makedirs(D, exist_ok=True); F = ImageFont.load_default(size=15); tiras = []
    for n in ns:
        T = Image.new('RGB', (1500, 330), '#223'); d = ImageDraw.Draw(T); d.text((6, 4), n, fill='yellow', font=F); x = 6; k = chaves(n, Ps[n])[0]
        for pos in posic(Ps[n]):
            c = cx(n, Ps[n], pos); o = fonte(n, Ps[n], pos)
            if not os.path.exists(o): d.text((x, 150), f'{pos}: falta a foto', fill='#f99', font=F); x += 250; continue
            im = Image.open(o).convert('RGB'); im.thumbnail((240, 280)); q = ImageDraw.Draw(im)
            if 'caixa' in c: a, b, e, f = c['caixa']; q.rectangle([a * im.width, b * im.height, e * im.width - 1, f * im.height - 1], outline='red', width=2)
            T.paste(im, (x, 26)); d.text((x, 308), pos + (' ' + c['tipo']) + (' visto' if c.get('visto') else ' A OLHAR'), fill='white', font=F); x += im.width + 6
            r = comum.acha(f'v1/leves-h/{k[pos]}-800.webp')
            if c['tipo'] not in ('inteira', 'pronta') and os.path.exists(r): z = Image.open(r).convert('RGB'); z.thumbnail((270, 180) if pos == 'card' else (200, 200)); T.paste(z, (x, 26)); x += z.width + 12
        tiras.append(T)
    for i in range(0, len(tiras), 5): L = Image.new('RGB', (1500, 335 * len(tiras[i:i + 5]))); [L.paste(t, (0, 335 * j)) for j, t in enumerate(tiras[i:i + 5])]; L.save(f'{D}/prova-{i // 5 + 1}.png'); print(f'{D}/prova-{i // 5 + 1}.png')
if __name__ == '__main__':
    m = sys.argv[1] if len(sys.argv) > 1 else ''
    if m not in ('lista', 'atualizar', 'fazer', 'prova', 'visto'): raise SystemExit(__doc__)
    if m == 'visto':
        n = sys.argv[2]; P = comum.carrega([n])[n]
        for p in sys.argv[3:] or posic(P):
            tr = C[n].get('troca', {}).get(p); c = tr if tr and tr['arquivo'] == nc(P, p) else C[n][p]
            if not os.path.exists(fonte(n, P, p)): print('não marquei, a foto não chegou:', n, p); continue
            c['visto_alta' if c.get('alta') and comum.tem(c['alta']) else 'visto'] = True
        json.dump(C, open(comum.B + '/caixas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('por olhar:', nao_vistos([n], {n: P}) or 'nada'); raise SystemExit
    ns = comum.nomes(); Ps = comum.carrega(ns)
    if m == 'lista':
        f = falta(ns, Ps); fora = [x for x in f if x in comum.CHAVES_PROPRIAS]; f = [x for x in f if x not in fora]; open(comum.B + '/FOTOS-A-PEDIR.txt', 'w', encoding='utf-8').write(''.join(x + '\n' for x in f)); print(len(f), 'nomes em FOTOS-A-PEDIR.txt')
        for x in fora: print('arte própria, sai com "fazer":', x)
        for x in open(comum.B + '/RECORTES-EM-ALTA.txt', encoding='utf-8').read().split('\n'):
            if x and not comum.tem(x.split(' | ')[2]): print('recorte em alta que ainda não chegou:', x.split(' | ')[2])
    elif m == 'atualizar':
        for n in ns:
            for p in posic(Ps[n]):
                if vale(n, Ps[n], p): continue
                k = re.sub(r'[^a-z0-9-]', '', Ps[n].get('imgs', {}).get('sec' if p == 'sec' else 'main', '')) or n + '-2'
                C[n][p] = {'arquivo': nc(Ps[n], p), **({'tipo': 'fundo', 'caixa': [0, 0, 1, .85], 'chave': k + '-cartao'} if p == 'card' else {'tipo': 'inteira'}), 'visto': False, 'nota': 'caixa provisória: a foto mudou na conferência'}; print('nova caixa', n, p, C[n][p]['arquivo'])
        json.dump(C, open(comum.B + '/caixas.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    elif m == 'fazer': sys.exit(bool(fazer(ns, Ps)))
    else: prova(sys.argv[2], ns, Ps)
