"""Testes locais, sem rede. Uso, na raiz: python3 -B ferramentas/consertos-2026-12-26-tarde2/testes/teste.py [pasta das telas] [partes: 1 quadro (a e b são as metades), 2 fotos, 3 filmes]"""
import glob, gzip, io, json, os, re, sys
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; R = os.path.abspath(A + '../..') + '/'; S = sys.argv[1] if len(sys.argv) > 1 else '/tmp/telas-tarde2'; os.makedirs(S, exist_ok=True); SO = sys.argv[2] if len(sys.argv) > 2 else '123'
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; ruim = 0; bons = 0; erros = []
def ok(c, *t):
    global ruim, bons; ruim += not c; bons += bool(c)
    if not c: print('RUIM', *t, flush=True)
def quadro(w=2400, h=1600):
    im = Image.new('RGB', (w, h), '#2b5d7a'); d = ImageDraw.Draw(im); d.rectangle((6, 6, w - 7, h - 7), outline='#ff0', width=12); b = io.BytesIO(); im.save(b, 'WEBP'); return b.getvalue()
Q32, Q169 = quadro(), quadro(2400, 1350); NOVAS = {l.strip() for l in open(A + 'galerias-lista-ACRESCENTAR.txt')}
def abre(b, url, html, w, h, tema, falta=False):
    c = b.new_context(viewport={'width': w, 'height': h}); c.add_init_script("try{localStorage.setItem('wasTema','%s')}catch(e){}" % tema); p = c.new_page(); p.ped = []; p.on('pageerror', lambda e: erros.append(url + ' ' + str(e)))
    def rota(r):
        u = r.request.url
        if u.startswith(W):
            q = u[len(W):].split('?')[0]; p.ped.append(q); k = {'access-control-allow-origin': '*'}
            for d in (A, R):
                if os.path.isfile(d + q): return r.fulfill(path=d + q, headers=k)
            if '/leves/' in q and not falta: return r.fulfill(body=Q169 if '16x9' in q else Q32, content_type='image/webp', headers=k)
            return r.fulfill(status=404, body='', headers=k)
        if 'uploads-ssl' in u: p.ped.append(u); return r.fulfill(body=Q32, content_type='image/webp')
        if u.startswith('http://was.test/') and r.request.resource_type == 'document': return r.fulfill(content_type='text/html; charset=utf-8', body=html)
        return r.abort()
    p.route('**/*', rota); p.goto('http://was.test' + url); return p
sc = lambda f: f'<script src="{W}v1/{f}"></script>'; CAB = '<!doctype html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width">'
CONTR = """()=>{const L=c=>{const m=c.match(/[\\d.]+/g).map(Number).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*m[0]+.7152*m[1]+.0722*m[2]};const fundo=e=>{for(;e;e=e.parentElement){const c=getComputedStyle(e).backgroundColor;if(c&&!/, 0\\)$|transparent/.test(c))return c}return 'rgb(255,255,255)'};return Math.min(...[...document.querySelectorAll('.wm-melhorar h2,.wm-melhorar p,.wm-melhorar button')].map(e=>{const a=L(getComputedStyle(e).color),b=L(fundo(e));return (Math.max(a,b)+.05)/(Math.min(a,b)+.05)}))}"""
ANTIGO = re.compile('redigido com|written with artificial|se redacta con|est rédigé'); IA = re.compile('ntelig[eê]n|ntelligence')
CASOS = [('/historias/paepalanthus', 'autor'), ('/world/one-photo-one-story', 'autor'), ('/galerias/salar-de-uyuni', 'galeria'), ('/galerias/valter-patrial', 'neutro'), ('/about/who-we-are', 'neutro'), ('/about/timeline', 'ia'), ('/historico-de-atividades/edital-de-convocacao', 'neutro'), ('/galerias/yellowstone', 'ia'), ('/aventureiros-e-exploradores/arthur-simoes', 'ia'), ('/destinations/petra', 'ia')]
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); pior = 99
    for cam, tipo in (CASOS[:5] if 'a' in SO else CASOS[5:] if 'b' in SO else CASOS if '1' in SO else ()):
        for l in ('', '/en', '/es', '/fr'):
            for tema in ('claro', 'escuro'):
                for w, h in ((1280, 800), (390, 844)):
                    extra = sc('uma-foto/historia-1.0.5.js') if 'historias' in cam else ''
                    p = abre(b, l + cam, CAB + sc('tema/tema-1.1.38.js') + '</head><body style="margin:0"><main class="cpg-umafoto-section"><h1>Teste</h1></main><footer class="footer-section">fim</footer>' + extra + '</body></html>', w, h, tema)
                    p.wait_for_selector('.wm-melhorar', timeout=9000); p.wait_for_timeout(350); t = p.inner_text('.wm-melhorar .tx p'); c = p.evaluate(CONTR); pior = min(pior, c)
                    ok(bool(ANTIGO.search(t)) == (tipo == 'ia') and (tipo != 'neutro' or not IA.search(t)) and not (l == '' and 'traduz' in t), cam, l, t); ok(c >= 4.5 and p.evaluate('document.documentElement.scrollWidth<=innerWidth'), 'contraste/largura', cam, l, tema, w, c)
                    ok('v1/melhorar/melhorar-1.0.6.js' in p.ped, 'carregador')
                    if l in ('', '/fr') and tipo != 'ia' and w == 390 and cam.count('one-photo') + cam.count('salar'): p.locator('.wm-melhorar').screenshot(path=f'{S}/quadro{l.replace("/", "-")}-{tipo}-{tema}.png')
                    p.context.close()
    print('quadro: contraste mínimo', round(pior, 2))
    VELHA = '<section class="pg-umafoto-section"><div class="pgcoll-head">antiga</div></section>'
    for v, n in (('1.1.2', 10), ('1.1.3', 11)) if '2' in SO else ():
        todos = re.findall(r'^    \{"s":"([^"]+)"', open(A + f'v1/uma-foto/entrada-{v}.js').read(), re.M); ok(len(todos) == n, v, len(todos))
        for i, x in enumerate(todos):
            tema, l = ('claro', 'escuro')[i % 2], ('', '/en', '/es', '/fr')[i % 4]
            for w in (1440, 390):
                for falta in (False, True):
                    c0 = json.dumps(json.dumps([s for s in todos if s != x])); html = CAB + f"<script>localStorage.setItem('wasUfVistas',{c0})</script>" + sc('tema/tema-1.1.38.js') + '</head><body style="margin:0">' + VELHA + sc(f'uma-foto/entrada-{v}.js') + '</body></html>'
                    p = abre(b, l + '/world/one-photo-one-story', html, w, 900, tema, falta); p.wait_for_function("(()=>{const i=document.querySelector('.uf-c img');return i&&i.complete&&i.naturalWidth>0})()"); p.evaluate("scrollTo(0,document.body.scrollHeight)"); p.wait_for_timeout(250)
                    r = p.evaluate("()=>{const i=document.querySelector('.uf-c img'),f=i.parentElement.getBoundingClientRect();return{s:i.currentSrc||i.src,nw:i.naturalWidth,fw:f.width,n:document.querySelectorAll('.uf-c').length,q:document.querySelector('.uf-h2 a').pathname.split('/').pop(),lat:document.documentElement.scrollWidth>innerWidth}}")
                    ok(r['q'] == x and r['n'] == n and not r['lat'], v, x, w, r); web = [u for u in p.ped if 'uploads-ssl' in u]
                    if not falta: ok('/v1/leves/' in r['s'] and not web, 'fotos leves', v, x, w, r, web[:2])
                    elif x in ('vestidos-e-tubaroes', 'paepalanthus', 'sol-sob-a-agua'): ok('uploads-ssl' in r['s'], 'sem a cópia, volta para a foto de hoje', v, x, r)
                    p.context.close()
    bk = json.load(gzip.open(sorted(glob.glob(R + 'backup-webflow/cms-gravar/filmes-capas-*.json.gz'))[-1])); SL = sorted({i['fieldData']['slug'] for i in bk}); ok(len(SL) == 14, 'filmes')
    for s in SL if '3' in SO else ():
        for w, h in ((1280, 720), (1920, 1080), (820, 1180), (844, 390), (390, 844)):
            m = []
            for v in ('1.0.2', '1.0.3'):
                for tema in (('claro', 'escuro') if s == 'grass' and v == '1.0.3' else ('claro',)):
                    p = abre(b, '/films/' + s, CAB + sc('tema/tema-1.1.38.js') + f'<link rel=stylesheet href="{W}v1/site/tpl-filmes-1.0.0.css"></head><body style="margin:0"><div data-fm=pg><div data-fm=wrap><a data-fm=voltar href="#">Filmoteca</a><h1 data-fm=h1>{s}</h1></div></div>{sc("filmes/filmes-capa-" + v + ".js")}</body></html>', w, h, tema)
                    p.wait_for_function("document.querySelector('.fmf-capa img')?.naturalWidth>0"); m.append(p.evaluate("(()=>{const i=document.querySelector('.fmf-capa img'),r=i.getBoundingClientRect(),c=getComputedStyle(i);return [Math.round(r.width),Math.round(r.height),c.objectPosition,i.alt,c.objectFit,c.backgroundColor]})()"))
                    if s == 'grass': p.wait_for_timeout(300); p.screenshot(path=f'{S}/grass-{v}-{tema}-{w}.png')
                    p.context.close()
            ok(all(x[:4] == m[0][:4] for x in m) and all(x[4] == ('contain' if s == 'grass' and w >= 768 else 'cover') and (s != 'grass' or w < 768 or x[5] == 'rgb(0, 0, 0)') for x in m[1:]), s, w, m)
    b.close()
ok(not erros, 'erros de script', erros[:5]); print('certos', bons, 'ruins', ruim); sys.exit(bool(ruim))
