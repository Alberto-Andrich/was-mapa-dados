"""Teste local dos cortes de rosto (sem abrir o site): serve os arquivos do repositório no lugar do Worker, com o tema em uso.
   Usado por import: abre(b, largura, tema, caminho, corpo) devolve (contexto, página, erros). O Webflow e o Commons não abrem aqui."""
import mimetypes, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://www.exemplo.test'
CSS = open(R + 'ferramentas/livros/teste-pagina/classes.css', encoding='utf8').read()
TEMA = 'v1/tema/tema-1.1.37.js'
def abre(b, w, tema, caminho, corpo, espera=2500, extra=None, h=1000, cabeca=''):
    c = b.new_context(viewport={'width': w, 'height': h}, timezone_id='America/Sao_Paulo'); err = []; falta = set()
    c.add_init_script(f"try{{localStorage.setItem('wasTema','{tema}')}}catch(e){{}}"); g = c.new_page(); g.on('pageerror', lambda e: err.append(str(e)[:200]))
    html = f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style>{cabeca}<script src="{W}{TEMA}"></script></head><body><header role="banner"></header>{corpo}</body></html>'
    def rota(r):
        u = r.request.url.split('?')[0]
        if u.startswith(S): return r.fulfill(body=html if r.request.resource_type == 'document' else '', content_type='text/html; charset=utf-8')
        if extra:
            p = extra(r.request.url)
            if p and os.path.isfile(R + p): return r.fulfill(path=R + p, content_type=mimetypes.guess_type(p)[0] or 'image/webp', headers={'access-control-allow-origin': '*'})
        if u.startswith(W) and os.path.isfile(R + u[len(W):]): return r.fulfill(path=R + u[len(W):], content_type=mimetypes.guess_type(u)[0] or 'application/json', headers={'access-control-allow-origin': '*'})
        falta.add(u[:130]); r.abort()
    g.route('**/*', rota); g.goto(S + caminho); g.wait_for_timeout(espera); g.falta = falta
    return c, g, err
