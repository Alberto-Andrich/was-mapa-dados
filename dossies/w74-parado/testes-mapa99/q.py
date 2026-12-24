from base99 import *
with sync_playwright() as pw:
    br=pw.chromium.launch(args=ARGS); p,er,fa,t=abre(br,'pt',larg=390); vai(p,'Torres del Paine',2500); print(p.inner_text('#ficha')[:200],er,fa); print(p.evaluate("document.querySelector('#fichaConteudo figure').outerHTML.slice(0,600)")); print(p.evaluate("fetch('https://was-mapa-dados.albertoandrich.workers.dev/v1/mapa-aventura/guias/fotos/pt-0.json').then(r=>r.status)"))
