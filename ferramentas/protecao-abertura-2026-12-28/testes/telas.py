# Abre as páginas gravadas por telas.mjs no Chrome: contraste, sobra lateral, altura, botão, tema guardado e nova tentativa sozinha. Uso: python3 telas.py /pasta/das/telas /raiz/do/repositorio
import sys, os, glob
from playwright.sync_api import sync_playwright
T, R = sys.argv[1], sys.argv[2]; URL = 'http://espera.test/'  # endereço de mentira: nada sai para a internet
LOGO = open(os.path.join(R, 'v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp'), 'rb').read()
bom = 0; ruim = []; piso = 99
MEDE = '''()=>{const L=c=>{const v=c.match(/[\\d.]+/g).slice(0,3).map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]},K=(a,b)=>{a=L(a);b=L(b);return(Math.max(a,b)+.05)/(Math.min(a,b)+.05)},g=(s,p)=>getComputedStyle(document.querySelector(s))[p],f=g('html','backgroundColor'),a=document.querySelector('a').getBoundingClientRect(),i=document.querySelector('img');
return {f,k:Math.min(K(g('h1','color'),f),K(g('p','color'),f),K(g('a','color'),g('a','backgroundColor'))),sobra:document.documentElement.scrollWidth-innerWidth,alto:document.documentElement.scrollHeight-innerHeight,bot:a.height,logo:i.complete&&i.naturalWidth>0}}'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--no-proxy-server', '--host-resolver-rules=MAP * ~NOTFOUND'])
    def nova(w, h, tema, html, guardado=None, js=True):
        c = b.new_context(viewport={'width': w, 'height': h}, color_scheme=tema, java_script_enabled=js); pedidos = []
        def rota(r):
            if '/v1/teaser/img/' in r.request.url: return r.fulfill(body=LOGO, content_type='image/webp')
            if r.request.is_navigation_request(): pedidos.append(1); return r.fulfill(status=503, body=html, content_type='text/html; charset=utf-8')
            r.abort()
        c.route('**/*', rota)
        if guardado: c.add_init_script("localStorage.setItem('wasTema','%s')" % guardado)
        g = c.new_page(); return c, g, pedidos
    for f in sorted(glob.glob(T + '/*.html')):
        html = open(f, encoding='utf-8').read(); nome = os.path.basename(f)[:-5]
        for w, h in ((320, 568), (390, 844), (844, 390), (820, 1180), (1440, 900)):
            for tema, guardado, claro in (('light', None, 1), ('dark', None, 0), ('light', 'escuro', 0), ('dark', 'claro', 1)):
                c, g, _ = nova(w, h, tema, html, guardado); g.goto(URL); g.wait_for_function("document.querySelector('img').complete"); m = g.evaluate(MEDE); piso = min(piso, m['k'])
                certo = m['k'] >= 4.5 and m['sobra'] <= 0 and m['bot'] >= 44 and m['logo'] and (m['f'] == 'rgb(247, 245, 240)') == bool(claro) and (w == 844 or m['alto'] <= 0)
                if certo: bom += 1
                else: ruim.append((nome, w, tema, guardado, m))
                if w in (390, 1440) and not guardado and nome.endswith(('pt', 'fr')): g.screenshot(path='%s/%s-%d-%s.png' % (T, nome, w, tema))
                c.close()
    c, g, n = nova(390, 844, 'light', open(T + '/festa-pt.html', encoding='utf-8').read()); g.clock.install(); g.goto(URL); g.clock.run_for(9000); a = len(n); g.clock.run_for(12000); g.wait_for_timeout(500); d = len(n)
    g.clock.run_for(19000); g.wait_for_timeout(300); e = len(n); g.clock.run_for(22000); g.wait_for_timeout(500); z = len(n)
    if (a, d, e, z) == (1, 2, 2, 3): bom += 1
    else: ruim.append(('tenta sozinha', a, d, e, z))
    b.close()
for x in ruim: print('  FALHOU', x)
print('telas: %d certos, %d falhas; menor contraste %.1f' % (bom, len(ruim), piso)); sys.exit(bool(ruim))
