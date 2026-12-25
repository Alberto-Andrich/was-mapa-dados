"""Teste local, sem rede, da entrada 1.0.2 (10 histórias), do script das histórias 1.0.3 e do menu 3.59. Uso, na raiz: python3 -B ferramentas/decisoes-2026-12-25/testes/tela_teste.py <pasta das telas>
Reaproveita ferramentas/uma-foto/teste_entrada.py (funções abre, confere, tela), lendo os arquivos novos desta pasta."""
import json, os, re, sys
R = os.getcwd() + '/'; AQ = R + 'ferramentas/decisoes-2026-12-25/'; T = sys.argv[1]; NOVOS = {'v1/uma-foto/entrada-1.0.2.json': 'historias/entrada-1.0.2.json', 'v1/uma-foto/entrada-1.0.2.js': 'historias/entrada-1.0.2.js', 'v1/uma-foto/historia-1.0.3.js': 'historias/historia-1.0.3.js', 'v1/menu/menu-3.59.js': 'menu/menu-3.59.js'}
s = open(R + 'ferramentas/uma-foto/teste_entrada.py').read()
s = s.split('with sync_playwright() as p:')[0].replace("open(R + 'v1/uma-foto/entrada-1.0.0.json')", "open('" + AQ + "historias/entrada-1.0.2.json')").replace('entrada-1.0.0', 'entrada-1.0.2').replace('n == 7', 'n == 10').replace("p = R + u[len(W):]", "p = R + u[len(W):]; p = '" + AQ + "' + NOVOS[u[len(W):]] if u[len(W):] in NOVOS else p")
s = s.replace("AQUI = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(AQUI)) + '/'", '')
exec(compile(s, 'teste_entrada', 'exec')); RUINS = []
def diz(c, *a): RUINS.extend([] if c else [a]); print('ok' if c else 'FALHOU', *a, flush=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for w in (390, 768, 1440, 2560):
        for tema in ('escuro', 'claro'):
            c, g = abre(b, w, tema); confere(f'entrada {w} {tema}', g, 10); tela(g, f'entrada-{w}-{tema}'); c.close()
    for lg in ('/en', '/es', '/fr'):
        c, g = abre(b, 390, 'claro', lg); m = confere('entrada ' + lg, g, 10); diz(all(x.startswith(S + lg + '/historias/') for x in m['href']), 'links', lg); c.close()
    ITENS = json.load(open(R + 'ferramentas/cms/fila/historias-liberadas-2026-12-25.json'))['itens']
    def pagina(html, url, w, tema):
        c = b.new_context(viewport={'width': w, 'height': 1000}, has_touch=w < 500); c.add_init_script(f"localStorage.setItem('wasTema','{tema}')"); g = c.new_page(); g.err = []; g.on('pageerror', lambda e: g.err.append(str(e)))
        def rota(r):
            u = r.request.url.split('?')[0]
            if u == url: return r.fulfill(body=html, content_type='text/html; charset=utf-8')
            k = u[len(W):] if u.startswith(W) else ''; f = AQ + NOVOS[k] if k in NOVOS else R + k
            if k and os.path.isfile(f): return r.fulfill(path=f, content_type=TIPO.get(f.split('.')[-1], 'application/octet-stream'), headers={'access-control-allow-origin': '*'})
            r.abort()
        g.route('**/*', rota); g.goto(url); g.wait_for_timeout(900); return c, g
    CAB = '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>' + BASE + '</style><script src="' + W + 'v1/tema/tema-1.1.37.js"></script></head><body>'
    for it in ITENS:
        pre = '' if it['lingua'] == 'pt' else '/' + it['lingua']; f = it['fieldData']; lista = ''.join(f'<div class="w-dyn-item"><a href="{pre}/historias/{x}">{x}</a></div>' for x in ('onca-pintada', 'nos-trilhos-da-vida', 'de-volta-as-origens-da-terra', 'paepalanthus', 'caiaque-vs-lava', 'um-amigo-na-fronteira', 'escoltado-no-iemen'))
        html = CAB + f'<section class="cpg-umafoto-section" style="padding:60px 20px"><h1 class="cpg-umafoto-head">{f["name"]}</h1><div class="rtb-conteudogeral w-richtext">{f["historia"]}</div><div class="w-dyn-list">{lista}</div></section><script defer src="{W}v1/uma-foto/historia-1.0.3.js"></script></body></html>'
        tema = 'claro' if it['lingua'] in ('pt', 'es') else 'escuro'; c, g = pagina(html, f'{S}{pre}/historias/{it["slug"]}', 390 if it['lingua'] in ('pt', 'fr') else 1440, tema)
        v = g.evaluate("()=>({vis:[...document.querySelectorAll('.w-dyn-item')].filter(e=>e.style.display!='none').length,d:(document.querySelector('meta[name=description]')||{}).content,p:document.querySelectorAll('.rtb-conteudogeral p').length,lat:document.documentElement.scrollWidth-innerWidth})")
        diz(v['vis'] == 4 and v['d'] and v['lat'] <= 0 and not g.err, 'história', it['slug'], it['lingua'], v, g.err)
        if it['slug'] == 'nos-trilhos-da-vida': g.screenshot(path=f'{T}/trilhos-{it["lingua"]}-{tema}.png', full_page=True)
        c.close()
    PE = '<div class="footer-section" style="box-sizing:border-box;background:#111;padding:20px;display:flex;gap:12px"><a class="footer-iconlink-link w-inline-block" id="ig" href="https://www.instagram.com/x/">IG</a><a class="footer-iconlink-link w-inline-block" id="fb" href="https://www.facebook.com/worldadventuresociety/">FB</a><a id="cita" href="https://www.facebook.com/worldbyland/">outro</a></div>'
    for lg in ('', '/en', '/es', '/fr'):
        for w, tema in ((390, 'claro'), (1440, 'escuro'), (1440, 'claro')):
            c, g = pagina(CAB + '<main style="height:900px"></main>' + PE + f'<script src="{W}v1/menu/menu-3.59.js"></script></body></html>', S + lg + '/content/library', w, tema)
            if w == 390: g.click('#wn-ham'); g.wait_for_timeout(500)
            else: g.click('.wn-i[data-p="terr"]'); g.wait_for_timeout(700)
            m = g.evaluate("()=>({rot:[...document.querySelectorAll('.wn a')].filter(a=>/roteiros|itineraries/.test(a.href)).length,exp:(document.querySelector('#wn-p-terr .wn-col')||{querySelectorAll:()=>[]}).querySelectorAll('li').length,fb:fb.getClientRects().length,ig:ig.getClientRects().length,ou:cita.getClientRects().length,lat:document.documentElement.scrollWidth-innerWidth})")
            diz(m['rot'] == 0 and m['exp'] == 6 and m['fb'] == 0 and m['ig'] and m['ou'] and m['lat'] <= 0 and not g.err, 'menu', lg or 'pt', w, tema, m, g.err)
            if lg in ('', '/fr'): g.screenshot(path=f'{T}/menu-{w}-{tema}{lg.replace("/", "-")}.png')
            c.close()
    b.close()
print('TUDO CERTO' if not ruim and not RUINS else f'FALHAS: entrada {ruim}, resto {len(RUINS)}'); sys.exit(bool(ruim or RUINS))
