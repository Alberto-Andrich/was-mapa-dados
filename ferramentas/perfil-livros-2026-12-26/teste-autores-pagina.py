"""python3 -B teste-autores-pagina.py : autores-lingua-1.0.0.js nas marcas do cartao (Biblioteca), da pagina do livro e da home, com cartao que chega depois. Sem rede."""
from playwright.sync_api import sync_playwright
J = open('/home/claude/was-mapa-dados/v1/livros/autores-lingua-1.0.0.js').read(); ruim = 0
H = '<div class="dw-cards"><div data-bib="autor">Reinhold Messner e Thomas Hüetlin</div></div><div class="lv-meta"><div data-lv="autor">Vera Komarkova e Irene Beardsley</div></div><div class="lvh-autor">Paulo da Costa e Silva</div><p>Ana Lima e Rui Reis</p>'
E = {'': ['Reinhold Messner e Thomas Hüetlin', 'Vera Komarkova e Irene Beardsley', 'Ana Lima e Rui Reis'], 'en/': ['Reinhold Messner and Thomas Hüetlin', 'Vera Komarkova and Irene Beardsley', 'Ana Lima and Rui Reis'], 'es/': ['Reinhold Messner y Thomas Hüetlin', 'Vera Komarkova e Irene Beardsley', 'Ana Lima y Rui Reis'], 'fr/': ['Reinhold Messner et Thomas Hüetlin', 'Vera Komarkova et Irene Beardsley', 'Ana Lima et Rui Reis']}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for l, q in E.items():
        g = b.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e))); g.route('**/*', lambda r: r.fulfill(body=f'<!doctype html><meta charset=utf-8><body>{H}<script>{J}</script>', content_type='text/html'))
        g.goto(f'http://site.test/{l}x'); g.evaluate("document.querySelector('.dw-cards').insertAdjacentHTML('beforeend','<div data-bib=\"autor\" id=n>Ana Lima e Rui Reis</div>')"); g.wait_for_timeout(500)
        v = g.evaluate("['.dw-cards>[data-bib=autor]','[data-lv=autor]','#n','.lvh-autor','p'].map(s=>document.querySelector(s).textContent)"); c = v == q + ['Paulo da Costa e Silva', 'Ana Lima e Rui Reis'] and not er; ruim += not c; print('ok   ' if c else 'FALHA', l or 'pt', v, er)
    b.close()
print('TUDO CERTO' if not ruim else f'{ruim} FALHAS')
