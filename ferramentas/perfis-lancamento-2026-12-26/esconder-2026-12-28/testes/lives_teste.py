"""Abre /lives simulada com as versões 1.7.0 e 1.7.1, sem rede. Uso, na raiz: python3 -B ferramentas/perfis-lancamento-2026-12-26/esconder-2026-12-28/testes/lives_teste.py"""
import os, sys
from playwright.sync_api import sync_playwright
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/..') + '/'; R = os.path.abspath(P + '../../..') + '/'; W = 'https://was-mapa-dados.albertoandrich.workers.dev/'
OITO = 'alcides-falanghe-e-tatiana-zanardi allan-piccinin alvanir-jornada-oliveira carolina-schrappe fernando-barros gustavo-ziller liz-parkinson madhusudan-deepak-patidar'.split(); ruim = 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for l in ('pt', 'en', 'es', 'fr'):
        res = {}
        for v in ('1.7.0', '1.7.1'):
            pg = b.new_page(); erros = []; pg.on('pageerror', lambda e: erros.append(str(e)))
            def rota(r):
                u = r.request.url.split('?')[0]
                if u.startswith(W + 'v1/lives/'):
                    f = P + 'v1-novos/' + u[len(W) + 3:]; f = f if os.path.exists(f) else R + u[len(W):]
                    return r.fulfill(path=f, headers={'access-control-allow-origin': '*'}) if os.path.exists(f) else r.abort()
                if u.startswith('https://www.worldadv') and 'lives' in u: return r.fulfill(content_type='text/html', body=f'<!doctype html><meta charset=utf-8><body><div class="sobre-bottom-menu-div"></div><script src="{W}v1/lives/pagina-{v}-{l}.js"></script></body>')
                return r.abort()
            pg.route('**/*', rota); pg.goto('https://www.worldadventuresociety.org' + ('' if l == 'pt' else '/' + l) + '/lives'); pg.wait_for_timeout(1200)
            for _ in range(20):
                m = pg.query_selector('#was-lives button.wlv-mais, #was-lives .wlv-mais button, #was-lives .wlv-mais')
                if not m or not m.is_visible(): break
                m.click(); pg.wait_for_timeout(120)
            res[v] = (pg.eval_on_selector_all('#was-lives li.wlv-c', 'x=>x.map(a=>a.id)'), pg.eval_on_selector_all('#was-lives .wlv-l a', 'x=>x.map(a=>a.getAttribute("href"))'), erros); pg.close()
        a, n = res['1.7.0'], res['1.7.1']; saiu = [h for h in a[1] if h not in n[1]]
        ok = len(n[0]) > 12 and a[0] == n[0] and not n[2] and len(a[1]) - len(n[1]) == len(saiu) == 2 and all(h.split('/')[-1] in OITO for h in saiu) and not any(h.split('/')[-1] in OITO for h in n[1])
        ruim += not ok; print('ok' if ok else 'FALHOU', l, 'conversas', len(a[0]), '->', len(n[0]), '| links que saíram', saiu, '| erros', n[2])
    b.close()
sys.exit(1 if ruim else 0)
