"""Prova visual e testes locais (Chromium, sem internet). Na raiz: python3 -B ferramentas/fotos-guias/thistlegorm-2026-12-26/prova.py
Real: corpo do guia (com as trocas da fila), tema 1.1.44, atlas 1.0.41 e CSS da Home. Suposto: o CSS da abertura, que está no Webflow (até 1380 x 560, medida de 13/12) e a tipografia em volta."""
import json, os, re, sys
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); S = A + '/prova'; sys.path.insert(0, A); sys.dont_write_bytecode = True
import monta as M
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; ruim = 0
CAIXA = (513, 211, 1139, 769)   # os 4 mergulhadores na foto de 1500 x 1046, do cabelo e da nadadeira mais à esquerda até as nadadeiras de baixo e da direita (medido na foto ampliada)
def ok(c, t):
    global ruim; ruim += not c; print('ok  ' if c else 'RUIM', t, flush=True)
def folga(w, h, x, y, iw=1500, ih=1046):
    """px da foto que sobram entre os mergulhadores e cada borda do recorte (esq, cima, dir, baixo); negativo = cortou"""
    e = max(w / iw, h / ih); vw, vh = w / e, h / e; l, t = (iw - vw) * x / 100, (ih - vh) * y / 100
    return [round(v) for v in (CAIXA[0] - l, CAIXA[1] - t, l + vw - CAIXA[2], t + vh - CAIXA[3])]
CSS = '''body{margin:0;background:#0d1117;color:#e6edf3;font:17px/1.6 Lato,"Open Sans",sans-serif}.dw-section{background:#0d1117;padding:48px 0}.dw-wrap{max-width:1380px;width:96vw;margin:0 auto}.dw-kicker,.dw-lead,.dw-p{max-width:820px;margin:0 auto 18px}
.dw-kicker{font-size:13px;color:#9aa4b2}.dw-lead{font-size:21px;line-height:1.5}.ds-hero{margin:28px 0}.ds-hero-img{display:block;width:100%;height:auto;max-height:560px;object-fit:cover;object-position:50% 20%}.dw-cap{font-size:14px;color:#9aa4b2;padding:8px 0}.dw-link{color:inherit}'''
def rota(r):
    u = r.request.url
    if u.startswith(W):
        q = u[len(W):].split('?')[0]
        for d in (A, R):
            if os.path.isfile(f'{d}/{q}'): return r.fulfill(path=f'{d}/{q}', headers={'access-control-allow-origin': '*'})
        return r.fulfill(status=404, body='')
    if u.startswith('http://was.test/') and r.request.resource_type == 'document': return r.fulfill(content_type='text/html; charset=utf-8', body=HTML)
    return r.abort()
C = M.corpos(); novo = {l: M.trocas(l, C[l])[1] for l in C}
with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--no-sandbox'])
    def abre(url, html, w, h, tema='escuro', dpr=1):
        global HTML; HTML = html; c = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dpr); c.add_init_script(f"try{{localStorage.setItem('wasTema','{tema}')}}catch(e){{}}"); p = c.new_page(); p.on('pageerror', lambda e: ok(False, f'{url}: {e}')); p.route('**/*', rota); p.goto('http://was.test' + url); return p
    # 1. abertura do guia
    for l in ('pt', 'en', 'es', 'fr'):
        topo = novo[l][:novo[l].index('</figure>') + 9]; fora = '<section class="dw-section">' if 'class="dw-section"' not in topo else ''   # em en e es o corpo não abre seção própria: quem dá o fundo é o modelo (suposto dw-section)
        pag = f'<!doctype html><html lang="{l}"><head><meta charset=utf-8><meta name=viewport content="width=device-width"><style>{CSS}</style><script src="{W}v1/tema/tema-1.1.44.js"></script></head><body>{fora}<div class="w-richtext">{topo}</div></section></div></body></html>'
        for tema in ('claro', 'escuro'):
            for w, h, d in ((390, 844, 2), (820, 1180, 1), (1440, 900, 1), (1920, 1080, 1)):
                if l != 'pt' and w not in (390, 1440): continue
                p = abre(('' if l == 'pt' else '/' + l) + '/destinations/ss-thistlegorm', pag, w, h, tema, d); p.wait_for_function("document.querySelector('.ds-hero-img').naturalWidth>0"); p.wait_for_timeout(500)
                r = p.evaluate("""()=>{const i=document.querySelector('.ds-hero-img'),q=i.getBoundingClientRect(),k=[...document.querySelectorAll('.dw-kicker,.dw-lead,.dw-cap')].some(e=>{const z=e.getBoundingClientRect();return z.bottom>q.top+1&&z.top<q.bottom-1});
                  const L=c=>{const m=c.match(/[\\d.]+/g).map(Number).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*m[0]+.7152*m[1]+.0722*m[2]};let e=document.querySelector('.dw-cap'),f=e;while(f&&/^rgba.*, 0\\)$|transparent/.test(getComputedStyle(f).backgroundColor))f=f.parentElement;const a=L(getComputedStyle(e).color),g=L(getComputedStyle(f).backgroundColor);
                  return {w:q.width,h:q.height,pos:getComputedStyle(i).objectPosition,src:i.currentSrc.split('/').pop(),texto:k,cap:e.textContent,ct:(Math.max(a,g)+.05)/(Math.min(a,g)+.05),tema:document.documentElement.getAttribute('data-tema'),rola:document.documentElement.scrollWidth>innerWidth}}""")
                fo = folga(r['w'], r['h'], 61, 43); ok(min(fo) >= 15 and r['pos'] == '61% 43%' and not r['texto'] and not r['rola'] and r['ct'] >= 4.5 and r['tema'] == tema, f"guia {l} {tema} {w}: {r['w']:.0f}x{r['h']:.0f}, folga {fo}, {r['src'][-9:]}, legenda {r['ct']:.1f}:1")
                if l == 'pt': p.locator('.ds-hero').scroll_into_view_if_needed(); p.screenshot(path=f'{S}/guia-{tema}-{w}.png', full_page=True)
                elif tema == 'claro' and w == 1440: print('     ', r['cap'])
                p.context.close()
    # 2. Home: atlas 1.0.41 com CSS real; item sem foto no CMS, como vai ficar
    it = lambda s, n, f: f'<div class="dst-item w-dyn-item"><a class="dst-link" data-slug="{s}" href="#"></a><img class="dst-foto{"" if f else " w-dyn-bind-empty"}" {f} alt=""><div class="dst-txt"><div class="dst-cont">África</div><div class="dst-cat">x</div><h3 class="dst-nome">{n}</h3><p class="dst-resumo">Resumo</p></div></div>'
    for l in ('pt', 'en', 'es', 'fr'):
        for w in (390, 1440):
            home = f'<!doctype html><html lang="{l}"><head><meta charset=utf-8><meta name=viewport content="width=device-width"><link rel=stylesheet href="{W}v1/site/home-head-1.0.1.css"></head><body><div id="faixa-destinos"><div id="destinos-home"><div class="dsa-tabs"></div><div class="dsa-body"><div class="dsa-stage"></div><div class="dsa-index"><div class="dsa-index-count"></div><div class="w-dyn-list"><div class="dst-list w-dyn-items">{it("ss-thistlegorm", "Thistlegorm", "")}{"".join(it(f"outro-{n}", f"Outro {n}", f'src="{W}v1/leves-h/Thistlegorm-red-sea-mar-rojo-mer-rouge__3_-3fb43205-1600.webp"') for n in range(4))}</div></div></div></div></div></div><script src="{W}v1/home/destinos-atlas-1.0.41.js"></script></body></html>'
            p = abre('/' if l == 'pt' else '/' + l, home, w, 900); p.wait_for_timeout(3500); p.evaluate("()=>{const a=document.querySelector('[data-slug=ss-thistlegorm]'),i=a.closest('.dst-item');i.hidden=false;a.dispatchEvent(new FocusEvent('focusin',{bubbles:true}))}"); p.wait_for_timeout(900)
            r = p.evaluate("()=>[...document.querySelectorAll('#destinos-home img')].filter(i=>!/mer-rouge/.test(i.src)).map(i=>{const q=i.getBoundingClientRect();return [i.className||'palco',(i.currentSrc||i.src).split('/').pop(),i.style.objectPosition,i.alt,Math.round(q.width),Math.round(q.height)]})")
            for x in r: ok('cor-was' in x[1] and x[2] == '61% 43%' and x[3] == M.ALT[l] and (not x[5] or min(folga(x[4], x[5], 61, 43)) >= 15), f'home {l} {w}: {x[0]} {x[4]}x{x[5]} {x[3][:40]}')
            ok(len(r) == 2, f'home {l} {w}: aparece no palco e na lista')
            if l == 'pt': p.screenshot(path=f'{S}/home-{w}.png')
            p.context.close()
    b.close()
# 3. todos os outros recortes, por conta e por imagem (caixa amarela = os 4 mergulhadores)
Q = [('Guia, computador 1440/1920 (1380x560)', 1380, 560, 61, 43), ('Guia, tablet 820 (787x549)', 787, 549, 61, 43), ('Guia, celular 390 (374x261)', 374, 261, 61, 43), ('Guia, celular deitado (810x560)', 810, 560, 61, 43),
     ('Se a faixa fosse 2,46:1 no celular', 374, 152, 61, 43), ('Cartao em pe 4:5, com foco', 400, 500, 61, 43), ('Home, palco e lista 3:2', 600, 400, 61, 43), ('Lista de guias 4:3, centro', 800, 600, 50, 50), ('Quadrado 1:1, centro (WhatsApp)', 500, 500, 50, 50),
     ('Compartilhar 1,91:1, centro', 1200, 628, 50, 50), ('Mapa, carrossel 3:4, com foco', 390, 520, 61, 43), ('Mapa, carrossel 3:4, SEM o foco', 390, 520, 50, 50), ('Mapa, foto unica 390:205, centro', 390, 205, 50, 50), ('Mapa, ficha 3:2, centro', 390, 260, 50, 50),
     ('Mapa, mini 16:9, centro', 320, 180, 50, 50), ('Quando ir 480x300', 480, 300, 61, 43)]
im = Image.open(f'{A}/v1/leves-h/{M.N}-1600.webp').convert('RGB'); F = Image.new('RGB', (4 * 400, 4 * 390), '#222'); d = ImageDraw.Draw(F)
for n, (t, w, h, x, y) in enumerate(Q):
    fo = folga(w, h, x, y); e = max(w / 1500, h / 1046); vw, vh = w / e, h / e; l, c = (1500 - vw) * x / 100, (1046 - vh) * y / 100
    q = im.crop((round(l), round(c), round(l + vw), round(c + vh))); z = min(380 / q.width, 330 / q.height); q = q.resize((round(q.width * z), round(q.height * z)), Image.LANCZOS)
    ImageDraw.Draw(q).rectangle([(CAIXA[0] - l) * z, (CAIXA[1] - c) * z, (CAIXA[2] - l) * z, (CAIXA[3] - c) * z], outline='yellow'); X, Y = n % 4 * 400 + 10, n // 4 * 390 + 8; F.paste(q, (X, Y)); d.text((X, Y + 336), f'{t}\nfolga (px da foto): esq {fo[0]}  cima {fo[1]}  dir {fo[2]}  baixo {fo[3]}', fill='white')
    ok(min(fo) >= (0 if 'SEM' in t else 15), f'{t}: folga {fo}')
F.save(S + '/recortes.jpg', quality=88)
for nome, x, y in (('61% 43%', 61, 43), ('50% 50%', 50, 50), ('50% 20% (padrão do guia)', 50, 20)):
    s = [r / 100 for r in range(40, 400) if min(folga(1000 * r / 100, 1000, x, y)) >= 0]; print(f'foco {nome}: os 4 inteiros de {min(s)}:1 a {max(s)}:1')
print('RUINS:', ruim)
