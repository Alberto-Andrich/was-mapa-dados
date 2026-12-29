"""Teste da página Mestres: 4 línguas, claro e escuro, 6 larguras, com e sem o corpo já no HTML, com e sem script. Uso: python3 -B pagina_t.py <pasta das fotos de tela>"""
import asyncio, json, os, re, sys
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../../..'); O = sys.argv[1]; P = D + '/../v1-novos/mestres/'
WK = 'https://was-mapa-dados.albertoandrich.workers.dev/v1/mestres/'; V = '1.2.1'
tipos = {'.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.html': 'text/html'}
IDX = {i['p'] for i in json.load(open(R + '/v1/busca/indice.json', encoding='utf8'))['itens']}
def pagina(l, tema, corpo, js=True):
    c = open(P + f'corpo-{V}-{l}.html', encoding='utf8').read() if corpo else ''
    return f'<!doctype html><html data-tema="{tema}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="{WK}mestres-{V}.css"></head><body style="margin:0"><header class="pg-avex-section" style="height:160px;background:#222"><h1 style="color:#fff;margin:0;padding:50px 20px">H1 do Webflow</h1></header>{c}' + (f'<script defer src="{WK}mestres-{V}.js"></script>' if js else '') + '</body></html>'
CONTRASTE = """()=>{const L=c=>{const a=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]},N=s=>(s.match(/[\\d.]+/g)||[]).map(Number);const ruim=[];
document.querySelectorAll('#was-mestres :is(p,h2,h3,h4,a,a span,button,legend,label,dt,dd,summary,input,.mt-in span)').forEach(e=>{if(!e.offsetParent)return;let b=e,f;while(b){f=N(getComputedStyle(b).backgroundColor);if(f.length===3||f[3]===1)break;b=b.parentElement}const t=N(getComputedStyle(e).color),x=L(t),y=L(f||[255,255,255]),r=(Math.max(x,y)+.05)/(Math.min(x,y)+.05);if(r<4.5)ruim.push(e.className+' '+e.textContent.slice(0,20)+' '+r.toFixed(2))});return ruim}"""
VIS = "()=>[...document.querySelectorAll('.mt-c')].filter(e=>e.offsetParent).length"
async def main():
    F = []; B = {}
    def diz(ok, *x):
        if not ok: F.append(' '.join(map(str, x)))
    for l in ('pt', 'en', 'es', 'fr'):
        c = open(P + f'corpo-{V}-{l}.html', encoding='utf8').read(); ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', c, re.S).group(1).replace('<\\/', '</'))
        it = ld['@graph'][0]['mainEntity']; B[l] = N = c.count('class="mt-c"'); ids = re.findall(r' id="([^"]+)"', c)
        diz(it['numberOfItems'] == len(it['itemListElement']) == N, 'JSON-LD', l); diz(len(ids) == len(set(ids)), 'id repetido', l)
        diz(all(any(x['item']['@id'].endswith('#' + i) for i in ids) for x in it['itemListElement']), 'JSON-LD aponta para id que não existe', l)
        for h in re.findall(r'href="(/[^"]*)"', c): diz(re.sub(r'^/(en|es|fr)(?=/)', '', h) in IDX, 'link fora do índice', l, h)
    diz(len(set(B.values())) == 1, 'línguas com número diferente', B); N = B['pt']
    async with async_playwright() as p:
        b = await p.chromium.launch()
        async def abre(l, tema, w, corpo=True, js=True, h=''):
            g = await b.new_page(viewport={'width': w, 'height': 900}, java_script_enabled=True); er = []; g.on('pageerror', lambda x: er.append(str(x)))
            async def rota(r):
                if r.request.resource_type == 'document': return await r.fulfill(content_type='text/html', body=pagina(l, tema, corpo, js))
                u = re.search(r'/v1/[^?#]+', r.request.url); f = u and next((x for x in (D + '/../v1-novos' + u.group(0)[3:], R + u.group(0)) if os.path.isfile(x)), None)
                if f: return await r.fulfill(content_type=tipos[os.path.splitext(f)[1]], headers={'access-control-allow-origin': '*'}, body=open(f, 'rb').read())
                if 'favicon' not in r.request.url: diz(False, 'arquivo não achado', r.request.url)
                await r.abort()
            await g.route('**/*', rota); await g.goto('https://x.org' + ('' if l == 'pt' else '/' + l) + '/world/masters' + h); return g, er
        for l in ('pt', 'en', 'es', 'fr'):
            for tema in ('escuro', 'claro'):
                for w in (320, 390, 768, 1024, 1280, 1920):
                    onde = (l, tema, w); g, er = await abre(l, tema, w, corpo=w != 1024, h='#cosmologia'); await g.wait_for_selector('.mt-js')
                    q = await g.evaluate(VIS); diz(0 < q < N, 'filtro pelo endereço', *onde, q)
                    await g.click('.mt-lp'); diz(await g.evaluate(VIS) == N, 'limpar', *onde); diz('#' not in g.url, 'endereço sem limpar', g.url)
                    if w in (390, 1280):
                        for k in ('campo', 'epoca'):
                            som = 0
                            for v in await g.evaluate(f"()=>[...document.querySelectorAll('.mt-gr button[data-g={k}]')].map(b=>b.dataset.v)"):
                                await g.click(f'.mt-gr button[data-g="{k}"][data-v="{v}"]'); x = await g.evaluate(VIS); diz(x > 0, 'filtro vazio', k, v); som += x if v else 0
                                diz(str(x) in await g.inner_text('.mt-ct'), 'contagem', *onde, v)
                            if k == 'epoca': diz(som == N, 'épocas não somam o total', som)
                            await g.click(f'.mt-gr button[data-g="{k}"][data-v=""]')
                        await g.fill('#mt-q', 'DOBEREINER'); await g.wait_for_timeout(180); diz(await g.evaluate(VIS) == 1, 'busca sem acento', *onde)
                        await g.fill('#mt-q', 'zzzz'); await g.wait_for_timeout(180); diz(await g.evaluate(VIS) == 0 and len(await g.inner_text('.mt-ct')) > 20, 'busca vazia', *onde)
                        await g.click('.mt-lp')
                        await g.evaluate("()=>{location.hash='carl-sagan'}"); await g.wait_for_timeout(120); y = await g.evaluate("()=>document.getElementById('carl-sagan').getBoundingClientRect().top"); diz(0 <= y < 400, 'âncora da pessoa', *onde, y)
                    await g.evaluate("()=>document.querySelectorAll('details').forEach(d=>d.open=true)")
                    m = await g.evaluate("()=>({larg:document.documentElement.scrollWidth,corta:[...document.querySelectorAll('.mt-c *:not(img):not(.mt-rt):not(.mt-in *),.mt-fm *,.mt-df *,.mt-bu *')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').map(e=>e.className+' '+e.textContent.slice(0,30)),alvo:[...document.querySelectorAll('#was-mestres :is(button,a,summary,input)')].filter(e=>e.offsetParent&&(e.getBoundingClientRect().height<43.9||e.getBoundingClientRect().width<44)).map(e=>e.textContent.slice(0,20)),h1:document.querySelectorAll('h1').length,n:[...document.querySelectorAll('#was-mestres a[href^=\"/\"]')].map(a=>a.getAttribute('href'))})")
                    diz(m['larg'] <= w, 'mais larga que a tela', *onde, m['larg']); diz(not m['corta'], 'texto cortado', *onde, m['corta'][:4]); diz(not m['alvo'], 'alvo pequeno', *onde, m['alvo'][:5]); diz(m['h1'] == 1, 'h1', *onde)
                    diz(all(x.startswith('/' if l == 'pt' else f'/{l}/') for x in m['n']), 'link sem a língua', *onde)
                    r = await g.evaluate(CONTRASTE); diz(not r, 'contraste', *onde, r[:4]); diz(not er, 'erro de script', *onde, er)
                    if (l == 'pt' and w in (390, 1280)) or (l == 'fr' and w == 390 and tema == 'claro'):
                        await g.evaluate("async()=>{scrollTo(0,0);document.querySelectorAll('details').forEach(d=>d.open=false);for(const i of document.images){i.loading='eager'}await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))}"); diz(await g.evaluate("()=>[...document.images].every(i=>i.naturalWidth>0)"), 'foto não abriu', *onde)
                        await g.screenshot(path=f'{O}/mestres-{l}-{tema}-{w}.png', full_page=True)
                    await g.close()
        g, _ = await abre('pt', 'escuro', 390, js=False); diz(await g.evaluate(VIS) == N, 'sem script a lista some'); diz(not await g.evaluate("()=>document.querySelector('.mt-fl').offsetParent"), 'filtro aparece sem script'); await g.close()
        await b.close()
    print('FALHAS:' if F else f'MESTRES: tudo certo, {N} pessoas', *dict.fromkeys(F), sep='\n'); sys.exit(bool(F))
asyncio.run(main())
