"""Teste da página Exploradores de hoje: 4 línguas, claro e escuro, 6 larguras, com e sem o corpo já no HTML. Uso: python3 -B pagina_t.py <pasta das fotos de tela>"""
import asyncio, os, re, sys
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../../..'); O = sys.argv[1]; H = '/v1/exploradores/hoje/'; P = D + '/../v1-novos/exploradores/hoje/'
tipos = {'.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.html': 'text/html'}
def pagina(l, tema, corpo):
    c = open(P + f'corpo-1.0.0-{l}.html', encoding='utf8').read() if corpo else ''
    return f'<!doctype html><html data-tema="{tema}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://was-mapa-dados.albertoandrich.workers.dev{H}exploradores-hoje-1.0.0.css"></head><body style="margin:0"><header class="pg-avex-section" style="height:160px;background:#222"><h1 style="color:#fff;margin:0;padding:50px 20px">H1 do Webflow</h1></header>{c}<script defer src="https://was-mapa-dados.albertoandrich.workers.dev{H}exploradores-hoje-1.0.0.js"></script></body></html>'
CONTRASTE = """()=>{const L=c=>{const a=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]},N=s=>(s.match(/[\\d.]+/g)||[]).map(Number);const ruim=[];
document.querySelectorAll('#was-exploradores-hoje p,#was-exploradores-hoje h2,#was-exploradores-hoje h3 a,#was-exploradores-hoje button,#was-exploradores-hoje legend,#was-exploradores-hoje a').forEach(e=>{if(!e.offsetParent||e.classList.contains('eh-h'))return;let b=e,f;while(b){f=N(getComputedStyle(b).backgroundColor);if(f.length===3||f[3]===1)break;b=b.parentElement}const t=N(getComputedStyle(e).color),x=L(t),y=L(f||[255,255,255]),r=(Math.max(x,y)+.05)/(Math.min(x,y)+.05);if(r<4.5)ruim.push(e.className+' '+e.textContent.slice(0,20)+' '+r.toFixed(2))});return ruim}"""
async def main():
    F = []
    def diz(ok, *x):
        if not ok: F.append(' '.join(map(str, x)))
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for l in ('pt', 'en', 'es', 'fr'):
            for tema in ('escuro', 'claro'):
                for w in (320, 390, 768, 1024, 1280, 1920):
                    corpo = w != 1024; g = await b.new_page(viewport={'width': w, 'height': 900}); er = []; g.on('pageerror', lambda e: er.append(str(e)))
                    async def rota(r):
                        if r.request.resource_type == 'document': return await r.fulfill(content_type='text/html', body=pagina(l, tema, corpo))
                        u = re.search(r'/v1/[^?#]+', r.request.url); f = u and next((x for x in (D + '/../v1-novos' + u.group(0)[3:], R + u.group(0)) if os.path.isfile(x)), None)
                        if f: return await r.fulfill(content_type=tipos[os.path.splitext(f)[1]], headers={'access-control-allow-origin': '*'}, body=open(f, 'rb').read())
                        diz(False, 'arquivo não achado', r.request.url); await r.abort()
                    await g.route('**/*', rota); onde = (l, tema, w)
                    await g.goto('https://x.org' + ('' if l == 'pt' else '/' + l) + '/world/explorers-today#montanhas'); await g.wait_for_selector('.eh-js'); 
                    vis = "()=>[...document.querySelectorAll('.eh-c')].filter(e=>!e.hidden).length"
                    diz(await g.evaluate(vis) == 5, 'filtro pelo endereço', *onde); await g.evaluate("()=>{location.hash='polos'}"); await g.wait_for_timeout(60); diz(await g.evaluate(vis) == 4 + 1, 'troca de endereço na mesma página', *onde, await g.evaluate(vis))
                    await g.click('.eh-gr button[data-v=""]'); diz(await g.evaluate(vis) == 25, 'botão Todas', *onde); diz('#' not in g.url, 'endereço sem limpar', g.url)
                    for v in await g.evaluate("()=>[...document.querySelectorAll('.eh-gr button')].map(b=>b.dataset.v)"):
                        if v: await g.click(f'.eh-gr button[data-v="{v}"]'); diz(await g.evaluate(vis) > 0, 'área vazia', v)
                        if v == 'sertao': diz(re.match(r'^1 ', await g.inner_text('.eh-ct')), 'singular', *onde)
                    await g.click('.eh-gr button[data-v=""]')
                    m = await g.evaluate("()=>({larg:document.documentElement.scrollWidth,corta:[...document.querySelectorAll('.eh-c *,.eh-fm *')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').map(e=>e.textContent.slice(0,30)),alvo:[...document.querySelectorAll('.eh-gr button,.eh-fm a')].filter(e=>e.getBoundingClientRect().height<44).length,links:[...document.querySelectorAll('#was-exploradores-hoje a')].map(a=>a.getAttribute('href')),h1:document.querySelectorAll('h1').length})")
                    diz(m['larg'] <= w, 'mais larga que a tela', *onde, m['larg']); diz(not m['corta'], 'texto cortado', *onde, m['corta']); diz(not m['alvo'], 'botão pequeno', *onde); diz(m['h1'] == 1, 'h1', *onde)
                    diz(all(x.startswith('/' if l == 'pt' else f'/{l}/') for x in m['links']), 'link sem a língua', *onde)
                    r = await g.evaluate(CONTRASTE); diz(not r, 'contraste', *onde, r[:4]); diz(not er, 'erro de script', *onde, er)
                    if (l == 'pt' and w in (390, 1280)) or (l == 'fr' and w == 1280 and tema == 'claro'):
                        await g.evaluate("async()=>{for(const i of document.images){i.loading='eager'}await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))}"); diz(await g.evaluate("()=>[...document.images].every(i=>i.naturalWidth>0)"), 'foto não abriu', *onde)
                        await g.screenshot(path=f'{O}/pagina-{l}-{tema}-{w}.png', full_page=True)
                    await g.close()
        await b.close()
    print('FALHAS:' if F else 'PÁGINA: tudo certo', *F, sep='\n'); sys.exit(bool(F))
asyncio.run(main())
