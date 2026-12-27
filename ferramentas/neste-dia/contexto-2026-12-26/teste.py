"""Teste local (não abre o site): python3 -B .../teste.py [pasta-v1 com o lote aplicado]. Serve os arquivos do repositório no lugar do Worker; telas em telas/."""
import json, mimetypes, os, sys
from playwright.sync_api import sync_playwright
AQ = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(AQ + '/../../..'); LOTE = sys.argv[1] if len(sys.argv) > 1 else R + '/v1'
W = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/'; S = 'https://www.exemplo.test'
CSS = open(R + '/ferramentas/livros/teste-pagina/classes.css', encoding='utf8').read(); TEMA = W + 'tema/tema-1.1.44.js'
HOME = '<header role="banner"></header><main><section><div data-neste-dia="home" id="neste-dia"></div></section>%s</main><script src="' + W + 'site/home-registrados-1.0.2.js"></script>'
CAL = '<header id="inicio" class="pg-avex-section"></header><script src="' + W + 'neste-dia/calendario-1.2.4.js"></script>'
LT = '<section id="linha-do-tempo"><div data-linha-tempo></div></section><script src="' + W + 'linha-do-tempo/linha-do-tempo-1.10.2.js"></script>'
CONTRASTE = """sel=>{const P=c=>{const m=c.match(/[\\d.]+/g).map(Number);return m.length<4?[...m,1]:m};const lum=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
return [...document.querySelectorAll(sel)].map(e=>{let b=[255,255,255,1],n=e;while(n){const c=P(getComputedStyle(n).backgroundColor);if(c[3]>.9){b=c;break}n=n.parentElement}const a=lum(P(getComputedStyle(e).color)),d=lum(b);return +((Math.max(a,d)+.05)/(Math.min(a,d)+.05)).toFixed(2)})}"""
def abre(b, w, h, tema, dia, cam, corpo, falha=False):
    c = b.new_context(viewport=dict(width=w, height=h), timezone_id='America/Sao_Paulo', has_touch=w < 800); g = c.new_page(); g.err = []; g.ped = []
    m, d = dia.split('-'); g.clock.install(time=f'2026-{m}-{d}T15:00:00Z')
    c.add_init_script(f"try{{localStorage.setItem('wasTema','{tema}')}}catch(e){{}}"); g.on('pageerror', lambda e: g.err.append(str(e)[:200]))
    html = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style><script src="{TEMA}"></script></head><body>{corpo}</body></html>'
    def rota(r):
        u = r.request.url.split('?')[0]
        if u.startswith(S): return r.fulfill(body=html if r.request.resource_type == 'document' else '', content_type='text/html; charset=utf-8')
        if u.startswith(W):
            q = u[len(W):]; g.ped.append(q)
            if falha and 'contexto/' in q: return r.fulfill(status=404, body='')
            for base in (AQ + '/para-v1/', LOTE + '/', R + '/v1/'):
                if os.path.isfile(base + q): return r.fulfill(path=base + q, content_type=mimetypes.guess_type(q)[0] or 'application/octet-stream', headers={'access-control-allow-origin': '*'})
        r.abort()
    g.route('**/*', rota); g.goto(S + cam); g.clock.run_for(4000); g.wait_for_timeout(1200); g.clock.run_for(2000); g.wait_for_timeout(500); return c, g
with sync_playwright() as p:
    b = p.chromium.launch(); ruim = 0
    def diz(ok, *a):
        global ruim; ruim += not ok; print('ok ' if ok else 'ERRO', *a)
    for L, pre in enumerate(['', '/en', '/es', '/fr']):
        for tema in ('escuro', 'claro'):
            for w, h in ((390, 844), (768, 1024), (1440, 900)):
                c, g = abre(b, w, h, tema, '05-20', pre + '/', HOME % ''); a = g.query_selector('.ndd-ctx a'); t = g.query_selector('.ndd-ctx p')
                ct = g.evaluate(CONTRASTE, '.ndd-ctx p,.ndd-ctx a'); cx = [x for x in g.ped if 'contexto/' in x]; larg = g.evaluate('document.documentElement.scrollWidth-innerWidth')
                diz(bool(a and t) and min(ct or [0]) >= 4.5 and larg <= 0 and len(cx) == 1 and not g.err and a.bounding_box()['height'] >= 44, 'home', pre or '/pt', tema, w, 'contraste', ct, cx, a and a.get_attribute('href'), g.err, larg)
                if L in (0, 3) and w != 768: g.query_selector('.ndd').screenshot(path=f'{AQ}/telas/home-{["pt","en","es","fr"][L]}-{tema}-{w}.png')
                c.close()
                if w == 768: continue
                c, g = abre(b, w, h, tema, '05-20', pre + '/on-this-day#05-20', CAL); n = len(g.query_selector_all('.ndc-ctx p')); ct = g.evaluate(CONTRASTE, '.ndc-ctx p,.ndc-ctx a')
                diz(n > 0 and min(ct or [0]) >= 4.5 and not g.err and g.evaluate("(()=>{const d=document.querySelector('.ndc-dl');return d.scrollWidth-d.clientWidth})()") <= 0, 'calendário', pre or '/pt', tema, w, n, 'contraste', min(ct or [0]), [x for x in g.ped if 'contexto/' in x], g.err)
                if L == 0: g.screenshot(path=f'{AQ}/telas/calendario-pt-{tema}-{w}.png')
                c.close()
    # troca de mês na home: até 7 dias à frente; o contexto do mês seguinte chega depois
    c, g = abre(b, 390, 844, 'escuro', '05-29', '/', HOME % '')
    for _ in range(5): g.click('.ndd-nav-home [data-a="1"]'); g.wait_for_timeout(250)
    diz([x for x in g.ped if 'contexto/' in x] == ['neste-dia/contexto/05-pt.json', 'neste-dia/contexto/06-pt.json'], 'virada de mês', [x for x in g.ped if 'contexto/' in x]); c.close()
    # sem o arquivo de contexto
    for cam, corpo, cls in (('/', HOME % '', '.ndd-card'), ('/on-this-day#05-20', CAL, '.ndc-fato')):
        c, g = abre(b, 390, 844, 'claro', '05-20', cam, corpo, falha=True); diz(len(g.query_selector_all(cls)) > 0 and not g.err and not g.query_selector_all('.ndd-ctx p,.ndc-ctx p'), 'sem o arquivo', cam, g.err); c.close()
    # cada um dos fatos curtos encontra o seu contexto no navegador
    c, g = abre(b, 1440, 900, 'escuro', '05-20', '/on-this-day', CAL); fatos = json.load(open(LOTE + '/neste-dia/neste-dia-dados.json', encoding='utf-8'))['fatos']; quer = tem = 0
    for d in sorted({f['d'] for f in fatos}):
        g.evaluate('d=>{location.hash=d}', d); g.wait_for_timeout(25); q = sum(len(f['t'][0].encode('utf-16-le')) // 2 < 120 for f in fatos if f['d'] == d); quer += q
        try: g.wait_for_function('([d,q])=>document.querySelectorAll(".ndc-ctx").length==q&&document.querySelectorAll(".ndc-ctx p").length==q', arg=[d, q], timeout=4000)
        except Exception: print('  faltou', d, q)
        tem += len(g.query_selector_all('.ndc-ctx p'))
    diz(quer == tem, 'ano inteiro: fatos curtos', quer, 'com contexto na tela', tem, g.err); c.close()
    # o link leva ao fato na Linha do tempo, na própria home
    c, g = abre(b, 1440, 900, 'escuro', '05-20', '/', HOME % LT); g.wait_for_timeout(1500); g.clock.run_for(3000); href = g.query_selector('.ndd-ctx a').get_attribute('href'); g.click('.ndd-ctx a'); g.clock.run_for(3000); g.wait_for_timeout(1000)
    txt = g.evaluate("(document.querySelector('#linha-do-tempo')||{}).innerText||''"); y = g.evaluate("document.querySelector('#linha-do-tempo').getBoundingClientRect().top")
    diz('Colombo' in txt and href.startswith('#lt-') and abs(y) < 300, 'clique na home', href, 'topo da seção', round(y), g.err); g.screenshot(path=f'{AQ}/telas/clique-linha-do-tempo.png'); c.close(); b.close()
    print('ERROS', ruim)
