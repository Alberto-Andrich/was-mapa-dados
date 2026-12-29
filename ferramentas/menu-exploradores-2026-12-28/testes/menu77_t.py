"""Teste do menu 3.76, a partir do /tmp/menu_t.py da 3.75. Nada sai para a internet: o que é do Worker vem da pasta v1 (e de v1-novos).
Uso: python3 -B menu_t.py <pasta das fotos de tela>"""
import asyncio, os, re, sys, json
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../../..'); O = sys.argv[1]
LEVES = os.listdir(R + '/v1/leves'); NOVO = '/v1/menu/menu-3.79.js'; ANT = '/v1/menu/menu-3.75.js'; tipos = {'.js': 'text/javascript', '.css': 'text/css', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.json': 'application/json', '.woff2': 'font/woff2', '.html': 'text/html'}
def pagina(menu, sug): return f'<!doctype html><html data-tema="escuro"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><script src="https://w.org/v1/tema/tema-1.1.46.js"></script></head><body style="background:#111;margin:0;color:#ccc"><header class="pg-avex-section" style="height:300px"></header><script src="https://w.org{menu}"></script>' + ('<script src="https://w.org/v1/sugestao/sugestao-1.0.11.js"></script>' if sug else '') + '</body></html>'
async def main():
    falhas = []
    def diz(ok, *x):
        if not ok: falhas.append(' '.join(map(str, x)))
    async with async_playwright() as p:
        b = await p.chromium.launch()
        async def abre(l, menu, sug, w, h, toque=False):
            c = await b.new_context(viewport={'width': w, 'height': h}, has_touch=toque, is_mobile=toque); g = await c.new_page(); erros = []
            g.on('pageerror', lambda e: erros.append(str(e)))
            async def rota(r):
                u = r.request.url
                if r.request.resource_type == 'document': return await r.fulfill(content_type='text/html', body=pagina(menu, sug))
                m = re.search(r'/v1/[^?#]+', u)
                for base in (D + '/../v1-novos/' , R + '/v1/'):
                    f = m and base + m.group(0)[4:]
                    if f and os.path.isfile(f): return await r.fulfill(content_type=tipos.get(os.path.splitext(f)[1], 'application/octet-stream'), body=open(f, 'rb').read())
                k = re.search(r'/([0-9a-f]{24})_[^/]+$', u); f = k and next((R + '/v1/leves/' + x for x in LEVES if k.group(1) in x and x.endswith('-1600.webp')), None)
                if f: return await r.fulfill(content_type='image/webp', body=open(f, 'rb').read())
                await r.abort()
            await g.route('**/*', rota); await g.goto('https://x.org' + l + '/abc'); await g.wait_for_selector('.wn', state='attached'); await g.wait_for_timeout(700); return c, g, erros
        for sug in (True, False):
            for l in ('', '/en', '/es', '/fr'):
                c, g, erros = await abre(l, NOVO, sug, 1280, 800)
                for w in (1150, 1180, 1280, 1366, 1440, 1920):
                    await g.set_viewport_size({'width': w, 'height': 800}); await g.keyboard.press('Escape')
                    barra = await g.evaluate("()=>{const v=[...document.querySelectorAll('.wn-in>.wn-g')].map(e=>{const q=[...e.children].filter(c=>c.offsetParent!==null).map(c=>c.getBoundingClientRect());return [Math.min(...q.map(x=>x.left)),Math.max(...q.map(x=>x.right))]});return [v[0][0],v[0][1],v[1][0],v[1][1],innerWidth]}")
                    diz(barra[0] >= 0 and barra[1] < barra[2] and barra[3] <= barra[4], 'barra', l, w, barra)
                    for k in ('expl', 'conh', 'acer'):
                        await g.click(f'.wn-i[data-p={k}]'); await g.wait_for_timeout(120)
                        r = await g.evaluate("""k=>{const m=document.querySelector('#wn-p-'+k),W=innerWidth,out=[];m.querySelectorAll('a,h4,span,small,strong').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&(q.left<-1||q.right>W+1||e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline'))out.push(e.textContent.slice(0,40))});
                          const cs=[...m.querySelectorAll('.wn-col:not(.wn-sug)')].map(e=>e.getBoundingClientRect()).concat([...m.querySelectorAll('.wn-card')].filter(e=>e.offsetParent).map(e=>e.getBoundingClientRect()));let bate=0;cs.forEach((a,i)=>cs.forEach((b,j)=>{if(i<j&&a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)bate++}));
                          return {out,bate,alt:m.scrollHeight,cab:m.clientHeight,cols:m.querySelectorAll('.wn-col:not(.wn-sug)').length,topos:new Set([...m.querySelectorAll('.wn-col:not(.wn-sug)')].map(e=>Math.round(e.getBoundingClientRect().top))).size,sug:!!m.querySelector('.wn-sug')}}""", k)
                        diz(not r['out'], 'texto cortado', l, w, k, r['out']); diz(not r['bate'], 'blocos sobrepostos', l, w, k); diz(r['topos'] == 1, 'colunas em mais de uma linha', l, w, k)
                        diz(r['alt'] <= r['cab'] + 1, 'painel mais alto que a tela', l, w, k, r['alt'], r['cab'])
                        if k == 'expl' and w in (1180, 1280): print('sug' if sug else 'sem', l or '/pt', w, r)
                        if k == 'expl' and w in (1180, 1280, 1440) or w == 1280 and sug: await g.screenshot(path=f'{O}/{k}{l.replace("/", "-") or "-pt"}-{w}{"" if sug else "-sem"}.png')
                diz(not erros, 'erro de script', l, erros)
                if sug:
                    tx = await g.evaluate("()=>['expl','conh','acer'].map(k=>[...document.querySelectorAll('#wn-p-'+k+' .wn-col:not(.wn-sug)')].map(c=>c.querySelector('h4').textContent+': '+[...c.querySelectorAll('li,.wn-ver')].map(x=>x.textContent).join(' | ')).join('\\n')).join('\\n')"); print(tx, '\n')
                    ends = await g.evaluate("()=>[...document.querySelectorAll('#wn-p-expl .wn-col:not(.wn-sug) a')].map(a=>a.getAttribute('href'))"); diz(all(x.startswith((l or '') + '/world/') for x in ends), 'endereço sem a língua', ends); diz(len(set(ends)) == len(ends) , 'endereço repetido', ends)
                await c.close()
        for l in ('', '/en', '/es', '/fr'):
            for w, h in ((320, 640), (360, 740), (390, 844), (768, 1024), (1149, 800)):
                c, g, erros = await abre(l, NOVO, True, w, h, True); await g.click('#wn-ham'); await g.wait_for_timeout(200)
                n = await g.evaluate("""()=>{const a=[...document.querySelectorAll('.wn-ac')];const q=a.map(e=>e.querySelector('button').textContent);[2,4,5].forEach(i=>{const b=a[i].querySelector('button');if(b.getAttribute('aria-expanded')!=='true')b.click()});const out=[];document.querySelectorAll('.wn-acc:not([hidden]) a,.wn-acc:not([hidden]) p,.wn-acc:not([hidden]) .wn-sb').forEach(e=>{const r=e.getBoundingClientRect();if(r.left<-1||r.right>innerWidth+1||e.scrollWidth>e.clientWidth+1||(e.tagName==='A'&&r.height<40))out.push(e.textContent.slice(0,40)+' '+Math.round(r.height))});return {out,larg:document.documentElement.scrollWidth,q}}""")
                diz(not n['out'], 'gaveta cortada', l, w, n['out']); diz(n['larg'] <= w, 'página mais larga que a tela', l, w, n['larg']); diz(not erros, 'erro de script', l, w, erros)
                if w == 360:
                    await g.evaluate("()=>document.querySelectorAll('.wn-ac')[2].scrollIntoView()"); await g.screenshot(path=f'{O}/gaveta{l.replace("/", "-") or "-pt"}.png')
                await c.close()
        cor = {}
        for menu in (ANT, NOVO):
            c, g, _ = await abre('', menu, True, 1280, 800); cor[menu] = await g.evaluate("()=>[...document.querySelectorAll('.wn-i,.wn-bar')].map(e=>getComputedStyle(e).color+getComputedStyle(e).backgroundColor+Math.round(e.getBoundingClientRect().width)).join()"); await c.close()
        diz(cor[ANT] == cor[NOVO], 'a barra mudou em relação à 3.75')
        await b.close()
    print('FALHAS:' if falhas else 'MENU: tudo certo', *falhas, sep='\n'); sys.exit(bool(falhas))
asyncio.run(main())
