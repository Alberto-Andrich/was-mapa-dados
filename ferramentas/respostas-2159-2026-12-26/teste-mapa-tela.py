"""Segunda leitura: a mapa-aventura-v110 inteira na tela, nas 4 línguas, em claro e escuro, com MapLibre 5.24.0. A ficha da caverna diz que o ponto é a vila; sem erro novo em relação à v109. Na tela só há dois pinos, guia (A) e caverna (Y): com a camada Cavernas carregada, o mapa tira as cavernas da camada Atividades. O satélite não abre aqui.
Uso: MAPLIBRE=<pasta dist> python3 -B teste-mapa-tela.py <pasta das telas>"""
import mimetypes, os, re, sys
from playwright.sync_api import sync_playwright
AQ = os.path.dirname(os.path.abspath(__file__)); RZ = os.path.abspath(AQ + '/../..') + '/'; T = sys.argv[1]; ML = os.environ['MAPLIBRE'].rstrip('/') + '/'; os.makedirs(T, exist_ok=True)
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://www.exemplo.test'; EMB = open(RZ + 'ferramentas/frances-2026-12-25/mapa-embed-depois.html', encoding='utf8').read()
AV = {'pt': 'marca a vila de Phong Nha', 'en': 'marks the village of Phong Nha', 'es': 'marca el pueblo de Phong Nha', 'fr': 'indique le village de Phong Nha'}
def abre(b, l, v, tema, w):
    c = b.new_context(viewport={'width': w, 'height': 900}); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:200])); pagina = f'<!doctype html><html lang="{l}" data-tema="{tema}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="{W}ml/maplibre-gl.css"><link rel="stylesheet" href="{W}v1/mapa-aventura/mapa-aventura-v11.css"></head><body style="margin:0">{EMB}<script src="{W}ml/maplibre-gl.js"></script><script src="{W}v1/mapa-aventura/mapa-aventura-{v}.js"></script></body></html>'
    def rota(r):
        u = r.request.url.split('?')[0]
        if u.startswith(S): return r.fulfill(body=pagina, content_type='text/html; charset=utf-8')
        p = u[len(W):] if u.startswith(W) else ''
        for q in (ML + p[3:] if p.startswith('ml/') else '', f'{AQ}/v1-novos/{p[3:]}' if p.startswith('v1/') else '', RZ + p if p else ''):
            if q and os.path.isfile(q) and re.search(r'mapa-aventura-v\d+\.js$', q): x = open(q, encoding='utf8').read(); assert x.count('const MKF=[]') == 1; return r.fulfill(body=x.replace('const MKF=[]', 'const MKF=window.__MKF=[]'), content_type='text/javascript; charset=utf-8')  # só para o teste alcançar os pinos
            if q and os.path.isfile(q): return r.fulfill(path=q, content_type=mimetypes.guess_type(q)[0] or 'application/octet-stream', headers={'access-control-allow-origin': '*'})
        r.abort()
    g.route('**/*', rota); g.goto(S + ('' if l == 'pt' else '/' + l) + '/world/adventure-map'); g.wait_for_selector('#subf-I', state='attached', timeout=90000); g.wait_for_timeout(1500); return c, g, er
def fichas(g):
    """abre a ficha de cada pino de Sơn Đoòng: camada, posição e texto"""
    n = g.evaluate("()=>(window.__S=window.__MKF.filter(f=>/Do+ng|Đoòng/.test(f.nome))).length"); out = []
    for i in range(n): k = g.evaluate("i=>{const f=window.__S[i];f.abre(f.el);return [f.k,...f.xy]}", i); g.wait_for_timeout(500); out.append(k + [g.evaluate("()=>document.querySelector('#fichaConteudo').innerText")])
    return sorted(out)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or '/usr/bin/google-chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    for l, tema, w in (('pt', 'claro', 390), ('en', 'escuro', 1440), ('es', 'escuro', 390), ('fr', 'claro', 1440)):
        r = {}
        for v in ('v109', 'v110'):
            c, g, er = abre(b, l, v, tema, w); f = fichas(g); r[v] = (f, er)
            if v == 'v110': g.screenshot(path=f'{T}/{l}-{tema}-{w}.png')
            c.close()
        a, d = r['v109'][0], r['v110'][0]; assert [x[0] for x in a] == [x[0] for x in d] == ['A', 'Y'] and r['v109'][1] == r['v110'][1] == [], (l, [x[0] for x in d], r['v110'][1])
        cam = [x for x in d if x[0] != 'A']; assert len(cam) == 1 and all(x[1:3] == [106.3053, 17.6119] and AV[l] in x[3] for x in cam) and not any(AV[l] in x[3] for x in a), (l, [x[1:3] for x in cam])
        print('ok', l, tema, w, '| pinos', [x[0] for x in d], '| a ficha da caverna com o aviso, na vila | sem erro', flush=True)
    b.close()
