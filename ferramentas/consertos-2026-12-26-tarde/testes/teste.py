#!/usr/bin/env python3
"""Testes locais (Chromium, sem internet). Uso, na raiz: python3 -B ferramentas/consertos-2026-12-26-tarde/testes/teste.py [pasta das telas]
A página de filme usa o CSS e o script reais do modelo com os dados do CMS de 20/12; a Filmoteca usa CSS, dados e interface reais num corpo vazio; o CSS da abertura dos guias é suposto (até 1380 x 560)."""
import gzip, io, json, os, re, sys, glob
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R = os.path.abspath(A + '/../..'); S = sys.argv[1] if len(sys.argv) > 1 else '/tmp/telas-tarde'; os.makedirs(S, exist_ok=True)
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; LS = ['pt', 'en', 'es', 'fr']; pre = lambda l: '' if l == 'pt' else '/' + l
ruim = 0; erros = []
def ok(c, t):
    global ruim; ruim += not c; print('ok  ' if c else 'RUIM', t, flush=True)
LX = json.load(open(A + '/fotos/lisboa.json'))
def mini_lisboa():  # só para testar o recorte: a miniatura da folha de 24/12 (400 px), ampliada. NÃO é a foto final
    im = Image.open(R + '/ferramentas/fotos-guias/folhas-antigas/lote-01/belem-lisbon-and-sagres-1.jpg').crop((0, 758, 400, 1044)).resize((1600, 1142)); b = io.BytesIO(); im.save(b, 'WEBP'); return b.getvalue()
MINI = mini_lisboa()
def abre(b, url, html, w=1280, h=900, tema='claro'):
    c = b.new_context(viewport={'width': w, 'height': h}); c.add_init_script("try{localStorage.setItem('wasTema','%s')}catch(e){}" % tema); p = c.new_page(); p.on('pageerror', lambda e: erros.append(url + ' ' + str(e)))
    def rota(r):
        u = r.request.url
        if u.startswith(W):
            q = u[len(W):].split('?')[0]
            if 'Lisbon_Torre_de_Bel_m_BW' in q: return r.fulfill(body=MINI, content_type='image/webp')
            for d in (A, R):
                f = os.path.join(d, q)
                if os.path.isfile(f): return r.fulfill(path=f, headers={'access-control-allow-origin': '*'})
            return r.fulfill(status=404, body='')
        if u.startswith('http://was.test/') and r.request.resource_type == 'document': return r.fulfill(content_type='text/html; charset=utf-8', body=html)
        return r.abort()
    p.route('**/*', rota); p.goto('http://was.test' + url); return p
sc = lambda f: f'<script src="{W}v1/{f}"></script>'
CAB = '<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width">' + sc('tema/tema-1.1.37.js')
bk = json.load(gzip.open(sorted(glob.glob(R + '/backup-webflow/cms-gravar/filmes-capas-*.json.gz'))[-1])); LOC = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
F = {(i['fieldData']['slug'], LOC[i['cmsLocaleId']]): i['fieldData'] for i in bk}; SL = sorted({s for s, _ in F})
at = lambda s: str(s or '').replace('&', '&amp;').replace('"', '&quot;')
def filme(f, v):
    g = lambda k: at(f.get(k))
    return f'''{CAB}<link rel=stylesheet href="{W}v1/site/tpl-filmes-1.0.0.css"></head><body style="margin:0"><div data-fm=pg><div data-fm=wrap><a data-fm=voltar href="#"></a><div data-fm=codigo>{g('codigo-was')}</div><h1 data-fm=h1>{g('name')}</h1><p data-fm=orig>{g('titulo-original')}</p><div data-fm=aviso></div><p data-fm=sin>{g('sinopse')}</p><div data-fm=ctx></div><div data-fm=mais></div><div data-fm=dados data-video="" data-fonte="{g('ficha-de-origem')}"></div></div></div>{sc('site/tpl-filmes-1.0.0.js')}{sc('filmes/filmes-capa-' + v + '.js')}</body></html>'''
TELAS = [('pc 1280x720', 1280, 720), ('pc 1920x1080', 1920, 1080), ('tablet 820x1180', 820, 1180), ('tablet deitado 1180x820', 1180, 820), ('celular 390x844', 390, 844), ('celular deitado 844x390', 844, 390)]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    # 1. capas dos 14 filmes
    ok(len(SL) == 14, f'{len(SL)} filmes'); P = json.load(open(A + '/posicoes-filmes.json')); assert set(P) <= set(SL)
    for nome, w, h in TELAS:
        fo = Image.new('RGB', (1240, 14 * 215)); dr = ImageDraw.Draw(fo)
        for i, s in enumerate(SL):
            m = []
            for j, v in enumerate(('1.0.1', '1.0.2')):
                p = abre(b, '/films/' + s, filme(F[s, 'pt'], v), w, h); p.wait_for_function("document.querySelector('.fmf-capa img')?.naturalWidth>0"); im = p.locator('.fmf-capa img')
                m.append(p.evaluate("(()=>{const i=document.querySelector('.fmf-capa img'),r=i.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height),getComputedStyle(i).objectPosition,i.alt,document.querySelector('.fmf-capa figcaption').textContent,document.documentElement.scrollWidth>innerWidth]})()"))
                q = Image.open(io.BytesIO(im.screenshot())).convert('RGB'); q.thumbnail((600, 195)); fo.paste(q, (j * 620, i * 215)); p.context.close()
            dr.text((2, i * 215 + 197), f'{s}  {nome}  antes | depois', fill='white')
            a, d = m
            if not (a[:2] == d[:2] and a[3:] == d[3:] and not d[5] and d[2] == (f'50% {P[s]}%' if s in P else '50% 50%')): ok(False, f'capa {s} {nome} {m}')
        fo.save(f'{S}/capas-{nome.replace(" ", "-")}.jpg', quality=85); ok(True, f'capas {nome}: 14 filmes, mesma medida e mesmos textos, só muda a posição; caixa {d[0]}x{d[1]}')
    for l in LS:
        for t in ('claro', 'escuro'):
            for w, h in ((1280, 720), (390, 844)):
                p = abre(b, pre(l) + '/films/preparativos-kon-tiki', filme(F['preparativos-kon-tiki', l], '1.0.2'), w, h, t); p.wait_for_function("document.querySelector('.fmf-capa img')?.naturalWidth>0"); p.wait_for_timeout(300)
                ok(p.evaluate("getComputedStyle(document.querySelector('.fmf-capa img')).objectPosition") == '50% 12%', f'kon-tiki {l} {t} {w}')
                if l == 'pt': p.screenshot(path=f'{S}/kontiki-{t}-{w}.png')
                p.context.close()
    # 2. Filmoteca
    def fil(v, com=''): return f'''{CAB}<link rel=stylesheet href="{W}v1/filmes/filmoteca-1.4.0.css"></head><body style="margin:0"><header id=inicio></header>{sc('filmes/filmoteca-dados-1.4.0.js')}{com}{sc('filmes/filmoteca-' + v + '.js')}</body></html>'''
    VOLTA = "<script>window.__FMD.F[0].v={i:Object.keys(window.__FMD.INST)[0],w:'https://x.test/a.webm',m:'https://x.test/a.mov',p:''}</script>"
    PROMETE = re.compile(r'para assistir|to watch, always|para ver, siempre|pour regarder|com player|with player|con reproductor|avec lecteur|em breve\.|Screening soon|Exhibición pronto|Projection bientôt', re.I)
    TX = "()=>{const o=[document.querySelector('.fm').innerText];document.querySelectorAll('.fm [title]').forEach(e=>o.push(e.title));return o.join('\\n')}"
    for l in LS:
        T = {}
        for v in ('1.4.0', '1.4.1'):
            p = abre(b, pre(l) + '/content/film-library', fil(v)); p.wait_for_selector('.fm-card'); t = p.evaluate(TX); p.click('.fm-card'); t += '\n' + p.inner_text('.fm-dl'); T[v] = t.split('\n'); nv = p.evaluate("document.querySelectorAll('video').length"); p.context.close()
        dif = [(x, y) for x, y in zip(T['1.4.0'], T['1.4.1']) if x != y]
        ok(len(T['1.4.0']) == len(T['1.4.1']) and PROMETE.search('\n'.join(T['1.4.0'])) and not PROMETE.search('\n'.join(T['1.4.1'])) and nv == 0, f'filmoteca {l}: nenhuma promessa, {len(set(dif))} textos diferentes'); [print('      ', y) for y in dict.fromkeys(y for _, y in dif)]
        p = abre(b, pre(l) + '/content/film-library', fil('1.4.1', VOLTA)); p.wait_for_selector('.fm-card'); t = p.evaluate(TX); p.evaluate("document.querySelector('.fm-card .fm-st-t').closest('.fm-card').click()"); ok(p.locator('.fm-dl video').count() == 1 and not PROMETE.search(t), f'filmoteca {l}: com um filme de volta o player abre e os textos continuam certos'); p.context.close()
        for tm in ('claro', 'escuro'):
            for w in (1280, 390):
                p = abre(b, pre(l) + '/content/film-library', fil('1.4.1'), w, 900, tm); p.wait_for_selector('.fm-card'); p.wait_for_timeout(500)
                r = p.evaluate("""()=>{const L=c=>{const m=c.match(/[\\d.]+/g).map(Number).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*m[0]+.7152*m[1]+.0722*m[2]};const fundo=e=>{for(;e;e=e.parentElement){const c=getComputedStyle(e).backgroundColor;if(c&&!/, 0\\)$|transparent/.test(c))return c}return 'rgb(255,255,255)'};const o=[];for(const e of document.querySelectorAll('.fm-stats b,.fm-stats span,.fm-fun b,.fm-fun span,.fm-mut')){const a=L(getComputedStyle(e).color),b=L(fundo(e));o.push((Math.max(a,b)+.05)/(Math.min(a,b)+.05))}return [Math.min(...o),document.documentElement.scrollWidth>innerWidth]}""")
                ok(r[0] >= 4.5 and not r[1], f'filmoteca {l} {tm} {w}: contraste mínimo {r[0]:.1f}, rolagem lateral {r[1]}')
                if l == 'pt': p.screenshot(path=f'{S}/filmoteca-{tm}-{w}.png')
                p.context.close()
    # 3. aberturas de Éfeso e Lisboa
    CX = '<style>.ds-hero{margin:0 auto;max-width:1380px;width:96vw}.ds-hero-img{display:block;width:100%;height:auto;max-height:560px;object-fit:cover}.dw-cap{font:14px Lato,sans-serif;padding:8px 0}</style>'
    corpo = {}
    for s, a in (('belem-lisbon-and-sagres', 'e253-belem-lisbon-and-sagres'),): corpo[s] = {l: re.search(r'<figure class="ds-hero">.*?</figure>', i['fieldData']['corpo'], re.S).group(0) for i in json.load(open(f'{R}/ferramentas/cms/fila/{a}.json'))['itens'] for l in [LOC[i['cmsLocaleId']]]}
    corpo['ephesus'] = {l: f'<figure class="ds-hero"><img src="{W}v1/leves-h/Ephesus_Celsus_Library_Fa_ade-e4af5d44-1600.webp" srcset="{W}v1/leves-h/Ephesus_Celsus_Library_Fa_ade-e4af5d44-800.webp 800w, {W}v1/leves-h/Ephesus_Celsus_Library_Fa_ade-e4af5d44-1600.webp 1600w" sizes="(max-width: 1440px) 96vw, 1380px" alt="x" class="ds-hero-img"><figcaption class="dw-cap">Benh LIEU SONG</figcaption></figure>' for l in LS}
    for s, v, autor, arq in (('ephesus', '1.0.5', 'Dennis G. Jarvis, CC BY-SA 2.0', 'Turkey-2805'), ('ephesus', '1.0.6', 'Dennis G. Jarvis, CC BY-SA 2.0', 'Turkey-2805'), ('belem-lisbon-and-sagres', '1.0.5', 'Diego Delso', 'DD_16'), ('belem-lisbon-and-sagres', '1.0.6', 'Berthold Werner, CC BY-SA 4.0', 'Lisbon_Torre')):
        for l in LS:
            for t in ('claro', 'escuro'):
                for w, h in ((1920, 1080), (1280, 800), (820, 1180), (390, 844)):
                    p = abre(b, pre(l) + '/destinations/' + s, f'{CAB}{CX}</head><body style="margin:0;background:{"#f4efe4" if t == "claro" else "#0b0f14;color:#ddd"}">{corpo[s].get(l) or corpo[s]["pt"]}{sc("capas/capa-foco-" + v + ".js")}</body></html>', w, h, t)
                    p.wait_for_function("document.querySelector('.ds-hero-img').naturalWidth>0"); p.wait_for_timeout(150)
                    r = p.evaluate("(()=>{const i=document.querySelector('.ds-hero-img');return [i.currentSrc,i.alt,document.querySelector('figcaption').textContent,getComputedStyle(i).objectPosition,document.querySelector('figcaption a')?.href]})()")
                    bom = arq in r[0] and autor in r[2] and len(r[1]) > 20 and r[2].strip().endswith('Wikimedia Commons.') and (w != 390 or '-800.webp' in r[0])
                    if not bom: ok(False, f'{s} {v} {l} {t} {w} {r}')
                    if l == 'pt' and t == 'claro': p.screenshot(path=f'{S}/{s}-{v}-{w}.png', clip={'x': 0, 'y': 0, 'width': w, 'height': min(h, 640)})
                    p.context.close()
        ok(True, f'{s} {v}: conferido em 4 línguas, 2 temas, 4 larguras')
    for s in ('petra', 'hunza-valley', 'tijuca-national-park'):
        z = []
        for v in ('1.0.4', '1.0.5', '1.0.6'):
            p = abre(b, '/destinations/' + s, f'{CAB}</head><body>{corpo["ephesus"]["pt"]}{sc("capas/capa-foco-" + v + ".js")}</body></html>'); p.wait_for_timeout(3200); z.append(p.evaluate("document.querySelector('figure').outerHTML")); p.context.close()
        ok(z[0] == z[1] == z[2], f'{s}: igual entre 1.0.4, 1.0.5 e 1.0.6')
        if not z[0] == z[1] == z[2]: print(*z, sep='\n')
    b.close()
print('erros de script:', len(erros), erros[:3], '| ruins:', ruim); sys.exit(1 if ruim or erros else 0)
