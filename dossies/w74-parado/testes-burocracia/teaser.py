import teste,re
from playwright.sync_api import sync_playwright
T='/home/claude/was-mapa-dados/ferramentas/teaser/'
H='<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'+open(T+'head-3.1.10.html').read()+'</head><body>'+open(T+'footer-3.1.10.html').read()+'</body></html>'
teste.V=teste.MINI=teste.TEMA=''
with sync_playwright() as p:
    b=p.chromium.launch()
    for lg in ('','/en','/es','/fr'):
        for w in (390,1440):
            g=b.new_page(viewport={'width':w,'height':900}); f=teste.rota('escuro','')
            g.route('**/*',lambda r:r.fulfill(content_type='text/html',body=H) if r.request.url.startswith('https://www.exemplo.test') else f(r))
            g.goto('https://www.exemplo.test'+(lg or '/')); g.wait_for_timeout(1500); e=g.locator('[data-k=burocracia]'); e.scroll_into_view_if_needed(); g.wait_for_timeout(3200)
            print(lg,w,repr(e.evaluate('e=>e.parentNode.innerText')),g.evaluate('document.documentElement.scrollWidth')); g.screenshot(path='/home/claude/w74/buro201/teaser%s-%d.png'%(lg.replace('/','-') or '-pt',w)); g.close()
