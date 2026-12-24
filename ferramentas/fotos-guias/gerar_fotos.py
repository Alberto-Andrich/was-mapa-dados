"""Baixa do Wikimedia Commons SÓ as fotos escolhidas e grava as cópias leves (24/12/2026). Roda no GitHub Actions (fotos-guias-gerar.yml).
Uso: python3 gerar_fotos.py 01
Lê    escolhidas/lote-01*.json (feitas à mão), autores.json
Grava v1/leves-h/<chave>-800.webp e -1600.webp (foto inteira, cores em sRGB; o corte é só na tela, pelo foco)
      prontas/lote-01.json (medidas, nitidez, licença e autor lidos de novo no Commons, e o que deu problema)
      conferencia/lote-01/<slug>.jpg (folha para olhar: a foto atual, as novas inteiras com o corte 3:4 do mapa marcado, e um pedaço em tamanho real)
Rodar de novo não refaz o que já existe. No 429 espera o que o Commons mandar; no 403 para e guarda o que já fez."""
import sys; sys.dont_write_bytecode = True
import io, os, sys, time
from PIL import Image, ImageCms, ImageDraw, ImageFilter, ImageFont, ImageOps, ImageStat
import base as B, json
from buscar_guias import api, limpa, pega, Bloqueio  # mesma espera e mesma identificação da busca
Image.MAX_IMAGE_PIXELS = 400_000_000
LIMITE_MIN = float(os.environ.get('LIMITE_MIN', '80')); PAUSA = float(os.environ.get('PAUSA', '1.5'))

def dados(titulos):
    """{título: imageinfo} de 25 em 25: endereço da cópia de 1920, licença, autor e crédito pedido pelo autor"""
    o = {}
    for i in range(0, len(titulos), 25):
        p = titulos[i:i + 25]; pag = {}; volta = {}; extra = {}
        for _ in range(6):
            d = api(prop='imageinfo', titles='|'.join('File:' + t for t in p), iiprop='url|size|mime|extmetadata', iiurlwidth=1920, redirects=1, iiextmetadatalanguage='en',
                    iiextmetadatafilter='LicenseShortName|LicenseUrl|Artist|Attribution|Restrictions', **extra)
            q = d.get('query') or {}
            for x in q.get('normalized', []) + q.get('redirects', []): volta[x['to']] = volta.get(x['from'], x['from'])  # renomeado no Commons: vale o nome que está na escolha
            for x in q.get('pages', []):
                if x.get('imageinfo'): pag.setdefault(x['title'], x)
            extra = d.get('continue') or {}
            if not extra: break
        for t, x in pag.items():
            o[B.norm(volta.get(t, t)[5:])] = x['imageinfo'][0]
    return o

def abre(b, w, h):
    im = Image.open(io.BytesIO(b)); im.load(); icc = im.info.get('icc_profile')
    if (w > h) != (im.width > im.height) and w != h: im = ImageOps.exif_transpose(im)
    if icc:
        try: im = ImageCms.profileToProfile(im, ImageCms.ImageCmsProfile(io.BytesIO(icc)), ImageCms.createProfile('sRGB'), outputMode='RGB')
        except Exception as e: print('  perfil de cor ignorado:', e, flush=True)
    return im.convert('RGB')

def nitidez(im):
    """variância das bordas no meio da foto; serve só para apontar as mais moles, não decide nada"""
    w, h = im.size; c = im.crop((w // 5, h // 5, w * 4 // 5, h * 4 // 5)).convert('L')
    return round(ImageStat.Stat(c.filter(ImageFilter.Kernel((3, 3), (0, 1, 0, 1, -4, 1, 0, 1, 0), 1, 128))).var[0])

def corte(w, h, fx, fy, r):
    """caixa do corte de proporção r (largura/altura), igual ao object-fit:cover + object-position"""
    cw, ch = (w, w / r) if w / h < r else (h * r, h); x, y = (w - cw) * fx, (h - ch) * fy
    return tuple(round(v) for v in (x, y, x + cw, y + ch))

def folha(slug, fotos, atual, saida):
    """uma foto por linha de célula; a célula tem a foto inteira (até 400 px) e um pedaço de 370 px em tamanho real da cópia de 1600"""
    cel = ([('atual', None, atual)] if atual else []) + [(f"n {z['n']}", z, B.arq(B.chave(z['t']), 1600)) for z in fotos]
    CW, CH = 784, 432; lin = -(-len(cel) // 2); fo = Image.new('RGB', (CW * 2, CH * lin), 'white'); dr = ImageDraw.Draw(fo); ft = ImageFont.load_default(size=17)
    for i, (nome, z, p) in enumerate(cel):
        x, y = i % 2 * CW, i // 2 * CH; im = Image.open(p).convert('RGB'); m = im.copy(); m.thumbnail((400, 400), Image.LANCZOS)
        fx, fy = z['foco'] if z else (.5, .5); d = ImageDraw.Draw(m)
        if z:
            k = corte(*m.size, fx, fy, .75); d.rectangle((k[0], k[1], k[2] - 1, k[3] - 1), outline=(255, 230, 0), width=2)
        cx = min(max(round(im.width * fx) - 185, 0), max(im.width - 370, 0)); cy = min(max(round(im.height * fy) - 185, 0), max(im.height - 370, 0))
        fo.paste(m, (x + 2, y + 26)); fo.paste(im.crop((cx, cy, min(cx + 370, im.width), min(cy + 370, im.height))), (x + 408, y + 26))
        dr.text((x + 4, y + 3), f"{slug}  {nome}  {im.width}x{im.height}" + (f"  nitidez {nitidez(im)}" if z else ''), fill='black', font=ft)
    os.makedirs(os.path.dirname(saida), exist_ok=True); fo.save(saida, quality=84, optimize=True)

def main(n):
    t0 = time.time(); esc = B.escolhidas(n); saida = os.path.join(B.D, 'prontas', f'lote-{n}.json'); R = B.J(saida) if os.path.exists(saida) else {}
    os.makedirs(os.path.dirname(saida), exist_ok=True); os.makedirs(B.PASTA, exist_ok=True); rc = 0; novas = 0; erros = 0; mexeu = set()
    grava = lambda: json.dump(R, open(saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    tem = lambda k: all(os.path.exists(B.arq(k, w)) for w in B.LARG)
    falta = [(s, z) for s, z in esc if not (tem(B.chave(z['t'])) and B.chave(z['t']) in R)]
    print(f'escolhidas {len(esc)}, faltam {len(falta)}', flush=True)
    try:
        info = dados(sorted({z['t'] for _, z in falta})) if falta else {}
        for s, z in falta:
            if time.time() - t0 > LIMITE_MIN * 60: print('PAREI pelo tempo; rodar de novo continua daqui', flush=True); rc = 1; break
            k = B.chave(z['t']); ii = info.get(B.norm(z['t']))
            if not ii: R[k] = {'slug': s, 'n': z['n'], 't': z['t'], 'problema': 'arquivo não achado no Commons'}; print('PROBLEMA', s, z['n'], R[k]['problema'], flush=True); continue
            m = ii.get('extmetadata') or {}; v = lambda c, q: limpa((m.get(c) or {}).get('value'), q); lic = v('LicenseShortName', 60); r = {'slug': s, 'n': z['n'], 't': z['t'], 'lic': lic, 'autor': v('Artist', 200)}
            if v('Attribution', 300): r['credito_pedido'] = v('Attribution', 300)
            if lic.lower() != z['lic'].lower(): r['problema'] = f"a licença mudou: era {z['lic']}, agora {lic}"
            if v('Restrictions', 80): r['restricoes'] = v('Restrictions', 80)
            try:
                if not tem(k):
                    try: im = abre(pega((ii.get('thumburl') or ii['url']).split('?')[0]), ii['width'], ii['height'])
                    except (Bloqueio, KeyboardInterrupt): raise
                    except Exception as e: print('  cópia de 1920 falhou, tento o original:', e, flush=True); time.sleep(5); im = abre(pega(ii['url'].split('?')[0]), ii['width'], ii['height'])
                    for w in B.LARG:
                        x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
                        x.save(B.arq(k, w) + '.novo', 'WEBP', quality=78, method=6); os.replace(B.arq(k, w) + '.novo', B.arq(k, w))
                    novas += 1; time.sleep(PAUSA)
                with Image.open(B.arq(k, 1600)) as g: r['w'], r['h'] = g.size; r['nitidez'] = nitidez(g.convert('RGB'))
                r['kb'] = [round(os.path.getsize(B.arq(k, w)) / 1024) for w in B.LARG]; R[k] = r; mexeu.add(s); grava()
                print('ok', s, z['n'], r['w'], r['h'], r['kb'], r.get('problema', ''), flush=True)
            except Bloqueio: raise
            except Exception as e: erros += 1; print('ERRO', s, z['n'], z['t'], repr(e), flush=True); time.sleep(5)
    except Bloqueio as e: print('PAREI: o Commons recusou:', e, flush=True); rc = 1
    grava(); atual = {x['slug']: x['foto_atual'] for x in B.J(os.path.join(B.D, 'prioridade.json'))['guias']}; por = {}
    for s, z in esc:
        if tem(B.chave(z['t'])): por.setdefault(s, []).append(z)
    for s, l in por.items():
        p = os.path.join(B.D, 'conferencia', f'lote-{n}', s + '.jpg')
        if s not in mexeu and os.path.exists(p): continue
        a = B.arq(B.chave(atual.get(s, '')), 1600); folha(s, l, a if os.path.exists(a) else None, p)
    for k, r in sorted(R.items(), key=lambda x: x[1].get('nitidez', 0))[:15]:
        if 'nitidez' in r: print('olhar primeiro (bordas mais moles):', r['slug'], r['n'], r['nitidez'], flush=True)
    for r in R.values():
        if r.get('credito_pedido'): print('crédito pedido pelo autor:', r['slug'], r['n'], '|', r['credito_pedido'], flush=True)
        if r.get('problema') or r.get('restricoes'): print('ATENÇÃO', r['slug'], r['n'], r.get('problema', ''), r.get('restricoes', ''), flush=True)
    print(f'novas {novas}, prontas {sum(tem(B.chave(z["t"])) for _, z in esc)} de {len(esc)}, erros {erros}', flush=True); return rc or (1 if erros else 0)

if __name__ == '__main__': sys.exit(main(B.lote(sys.argv[1] if len(sys.argv) > 1 else '')))
