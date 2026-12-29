"""Teste do Plantão 1.0.29 e das páginas dos Destaques e das Notícias anteriores. Nada sai para a internet: tudo vem da pasta v1.
Uso: python3 -B testa.py [pasta das fotos, padrão /tmp/plantao29]"""
import asyncio, json, os, re, sys, datetime as dt
from playwright.async_api import async_playwright
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..'); O = sys.argv[1] if len(sys.argv) > 1 else '/tmp/plantao29'; os.makedirs(O, exist_ok=True)
NOTAS = json.load(open(R + '/v1/plantao/notas.json')); D = json.load(open(R + '/v1/plantao/destaques-1.json'))['destaques']; NO_AR = [d for d in D if d.get('noAr') is not False]
TZ = dt.timezone(dt.timedelta(hours=-3)); AGORA = dt.datetime(2026, 12, 29, 20, 0, tzinfo=TZ); PLA = 'plantao-1.0.29.js'; PAG = 'paginas-plantao-1.0.0.js'
TIPO = {'.js': 'text/javascript', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.json': 'application/json', '.woff2': 'font/woff2', '.css': 'text/css'}
def notas(n):
    """n notas hoje; as outras de ontem para trás"""
    d = json.loads(json.dumps(NOTAS)); v = sorted(d['notas'], key=lambda x: x['data'], reverse=True)
    if n is not None:
        for i, x in enumerate(v): x['data'] = (AGORA.replace(hour=19) - dt.timedelta(minutes=30 * i) if i < n else AGORA.replace(hour=12) - dt.timedelta(days=1 + (i - n) // 9, minutes=(i - n) % 9 * 20)).isoformat()
    return d
def muitos(q):
    v = []
    for i in range(q): x = json.loads(json.dumps(NO_AR[i % len(NO_AR)])); x['slug'] += f'-{i}'; x['data'] = (dt.datetime(2027, 1, 1, tzinfo=TZ) - dt.timedelta(days=20 * i + 5)).isoformat(); v.append(x)
    return {'destaques': v[::-1]}
def casca(js, l, tema): return f'''<!doctype html><html lang="{l or 'pt-BR'}" data-tema="{tema}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><script>try{{localStorage.setItem('was-tema','{tema}')}}catch(e){{}}</script><style>body{{margin:0;font-family:Arial,sans-serif;background:#000}}.pg-avex-section{{background:#000;padding:110px 0 0}}.pg-avex-container-a{{max-width:1440px;margin:auto;padding:0 16px}}.pg-avex-head-div{{display:flex;align-items:center;gap:14px;width:568px;max-width:100%}}.pg-avex-head-title{{color:#fff;font-size:34px;margin:0 0 14px}}.ds-head-icon{{width:44px;height:44px}}</style></head><body><header class="pg-avex-section"><div class="pg-avex-container-a"><div class="pg-avex-head-div"><img class="ds-head-icon" alt="" src="https://w.org/v1/plantao/icone-plantao-1.svg"><h1 class="pg-avex-head-title">Plantão WAS</h1></div></div></header><footer style="height:900px;background:#111"></footer><script src="https://w.org/v1/tema/tema-1.1.46.js"></script><script src="https://w.org/v1/menu/menu-3.81.js"></script><script src="https://w.org/v1/plantao/{js}"></script></body></html>'''
MEDE = """()=>{const q=s=>document.querySelector(s),r=e=>e&&e.getBoundingClientRect(),cards=[...document.querySelectorAll('.pl-feed .pl-card,.pl-feed .pl-hero')],u=r(cards[cards.length-1]),i=r(q('.pl-info')),o=r(q('.pl-old-box')),f=r(q('.pl-feed')),rol=r(q('.pl-rol'));
const topo=['.pl-dp:not([hidden])','.pl-d2s:not([hidden]) .pl-d2g','.pl-d2s:not([hidden]) .pl-btl','.pl-top','.pl-feed'].map(s=>r(q(s))).filter(x=>x&&x.height);let ordem=true;topo.forEach((x,k)=>{if(k&&x.top<topo[k-1].bottom-1)ordem=false});
const lis=[...document.querySelectorAll('.pl-old li')].filter(e=>e.offsetParent).map(r);
return {n:cards.length,dif:u?Math.round((i.bottom-u.bottom)*10)/10:null,topo:Math.round(o.top-f.top),sobre:i.top<o.bottom-1,ordem,old:Math.round(o.height),info:Math.round(i.height),feed:Math.round(f.height),fim:u?Math.round(u.bottom-f.top):0,curta:!!q('.pl-curta'),lis:lis.length,cortada:lis.some(x=>x.bottom>rol.bottom+1),sobraLista:rol&&lis.length?Math.round(rol.bottom-lis[lis.length-1].bottom):0,d2:document.querySelectorAll('.pl-d2').length,bdest:!!q('.pl-btl'),hero:!!q('.pl-hero')}}"""
GERAL = """()=>{const r=e=>e.getBoundingClientRect(),raiz='.pl';return {larg:document.documentElement.scrollWidth-innerWidth,
fora:[...document.querySelectorAll('.pl *')].filter(e=>{const x=r(e);return x.width&&(x.right>innerWidth+1||x.left<-1)&&!e.closest('.pl-chips,.pl-gtr')}).map(e=>e.className||e.tagName).slice(0,4),
cort:[...document.querySelectorAll('.pl-bt,.pl-d2b *,.pl-gr b,.pl-old a,.pl-cont *')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!=='inline').map(e=>e.textContent.slice(0,30)),
baixo:[...document.querySelectorAll('.pl button,.pl a.pl-bt,.pl a.pl-src,.pl input,.pl select')].filter(e=>e.offsetParent&&r(e).height<43.9).map(e=>e.className+' '+r(e).height)}}"""
CONTR = """()=>{const lum=c=>{const a=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]},p=s=>(s.match(/[\\d.]+/g)||[]).map(Number),out=[];
document.querySelectorAll('.pl *').forEach(e=>{const cp=e.matches('input,select');if(!e.offsetParent||!(cp||[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())))return;if(e.closest('.pl-gal')||e.tagName==='OPTION')return;let b=e,bg=null;while(b){const c=p(getComputedStyle(b).backgroundColor);if(c.length&&(c.length<4||c[3]>.99)){bg=c;break}b=b.parentElement}if(!bg||b===document.documentElement)bg=document.documentElement.dataset.tema==='claro'?[233,228,216]:[22,27,34];const cs=getComputedStyle(e),f=p(cs.color),A=lum(f.slice(0,3)),op=+cs.opacity,g=f.slice(0,3).map((v,i)=>v*op+bg[i]*(1-op)),X=lum(g),B=lum(bg.slice(0,3)),k=(Math.max(X,B)+.05)/(Math.min(X,B)+.05);if(k<4.5)out.push((e.className||e.tagName)+' '+k.toFixed(2)+' '+e.textContent.slice(0,20))});return [...new Set(out)].slice(0,6)}"""
FIM = "()=>{const e=document.querySelector('.pl-grid').getBoundingClientRect();scrollTo(0,scrollY+e.bottom-innerHeight+200)}"
VE = "id=>{const e=document.getElementById('n-'+id);if(!e)return null;const r=e.getBoundingClientRect();return [Math.round(r.top),document.querySelectorAll('.pl-alvo,.pl-ab').length]}"
async def main():
    falhas = []; feitos = 0
    def diz(ok, *x):
        nonlocal feitos; feitos += 1
        if not ok: falhas.append(' '.join(map(str, x)))
    async with async_playwright() as p:
        b = await p.chromium.launch()
        async def abre(l='', w=1280, tema='claro', n=None, cauda='', js=PLA, quebra=(), cam='/news-now', dest=None, h=800):
            c = await b.new_context(viewport={'width': w, 'height': h}, timezone_id='America/Sao_Paulo', has_touch=w < 900, color_scheme='light' if tema == 'claro' else 'dark'); g = await c.new_page(); g.erros = []; g.imgs = []
            g.on('pageerror', lambda e: g.erros.append(str(e))); await g.clock.set_fixed_time(AGORA)
            async def rota(r):
                u = r.request.url
                if r.request.resource_type == 'document': return await r.fulfill(content_type='text/html', body=casca(js, l, tema))
                if '/plantao/img/' in u: g.imgs.append(u)
                m = re.search(r'/v1/[^?#]+', u); a = m and R + m.group(0)
                if any(q in u for q in quebra): return await r.fulfill(status=500, body='')
                if 'notas.json' in u: return await r.fulfill(content_type='application/json', body=json.dumps(notas(n)))
                if dest and 'destaques-1.json' in u: return await r.fulfill(content_type='application/json', body=json.dumps(dest))
                if a and os.path.isfile(a): return await r.fulfill(content_type=TIPO.get(os.path.splitext(a)[1], 'application/octet-stream'), body=open(a, 'rb').read())
                await r.abort()
            await c.route('**/*', rota); await g.goto('https://x.org' + (f'/{l}' if l else '') + cam + cauda)
            await g.wait_for_selector('.pl-grid,.pl-empty,.pl-res'); await g.wait_for_timeout(500); return c, g
        async def foto(g, nome):
            await g.evaluate("async()=>{const h=document.documentElement.scrollHeight;for(let y=0;y<h;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}scrollTo(0,0)}"); await g.wait_for_timeout(300); await g.screenshot(path=f'{O}/{nome}.png', full_page=True)
        async def geral(g, nome, cor=True):
            m = await g.evaluate(GERAL); diz(m['larg'] <= 0 and not m['fora'], 'sobra lateral', nome, m['larg'], m['fora']); diz(not m['cort'], 'texto cortado', nome, m['cort']); diz(not m['baixo'], 'botão baixo', nome, m['baixo']); diz(not g.erros, 'erro JS', nome, g.erros)
            if cor: k = await g.evaluate(CONTR); diz(not k, 'contraste', nome, k)
        async def confere(g, w, nome, cor=False):
            await g.evaluate(FIM); await g.wait_for_timeout(200); m = await g.evaluate(MEDE); await geral(g, nome, cor); diz(not m['sobre'], 'sobreposição', nome); diz(m['ordem'], 'ordem', nome); diz(not m['cortada'], 'nota cortada', nome)
            if w >= 1060:
                diz(m['topo'] == 0, 'topo da coluna', nome, m['topo']); diz(m['old'] >= 380 or m['curta'], 'caixa espremida', nome, m['old']); cabe = m['fim'] >= 380 + 16 + m['info']
                if cabe: diz(abs(m['dif']) <= 2, 'borda de baixo', nome, m['dif'])
                else: diz(m['dif'] is None or m['dif'] > -2, 'direita mais curta', nome, m['dif'])
                diz(m['curta'] or m['lis'] < 6 or m['sobraLista'] <= 2, 'sobra na lista', nome, m['sobraLista'])
            else: diz(m['lis'] <= 8, 'lista longa no celular', nome, m['lis'])
            return m
        for l in ('', 'en', 'es', 'fr'):
            for tema in ('claro', 'escuro'):
                for w in (360, 390, 820, 1106, 1280, 1440):
                    if l in ('en', 'es') and (tema == 'escuro' or w not in (360, 1106)): continue
                    c, g = await abre(l, w, tema); nome = f'real-{l or "pt"}-{tema}-{w}'; m = await confere(g, w, nome, True)
                    if l == '' and tema == 'claro': print(w, m)
                    if l in ('', 'fr'): await foto(g, nome)
                    await c.close()
        for n in (18, 4, 2, 1, 0):
            for w in (390, 1106, 1440):
                c, g = await abre('', w, 'claro', n); nome = f'n{n}-{w}'; m = await confere(g, w, nome); diz(m['n'] == (n or 10), 'nº de pautas', nome, m['n']); print('hoje', n, w, {k: m[k] for k in ('dif', 'old', 'info', 'feed', 'curta', 'lis')})
                if w != 1106 and n in (0, 1): await foto(g, nome)
                await c.close()
        c, g = await abre('', 1280)
        for cat in ('terra', 'oceanos', 'espaco', 'aventura', 'historia', 'ciencia', 'tudo'):
            await g.click(f'.pl-chip[data-c={cat}]'); await g.wait_for_timeout(200); m = await confere(g, 1280, 'filtro-' + cat); print(cat, {k: m[k] for k in ('n', 'dif', 'old', 'feed', 'curta', 'lis', 'hero', 'd2')})
            if cat in ('oceanos', 'historia'): await foto(g, 'filtro-' + cat)
        await g.evaluate("()=>{document.querySelectorAll('.pl-card')[1].insertAdjacentHTML('beforeend','<div style=height:700px></div>')}"); await g.wait_for_timeout(200); await confere(g, 1280, 'cresceu')
        for w in (1440, 1070, 700, 1106): await g.set_viewport_size({'width': w, 'height': 800}); await g.wait_for_timeout(250); await confere(g, w, f'redim-{w}')
        await c.close()
        # links diretos, nas duas páginas
        ids = [x['id'] for x in sorted(NOTAS['notas'], key=lambda x: dt.datetime.fromisoformat(x['data']), reverse=True)]
        for w in (390, 1280):
            for js, cam in ((PLA, '/news-now'), (PAG, '/world/news-archive')):
                for k in (0, 5, 15, 60, len(ids) - 1):
                    for cauda in ('', '?cat=oceanos'):
                        c, g = await abre('', w, 'escuro', js=js, cam=cam, cauda=f'{cauda}#n-{ids[k]}'); await g.wait_for_timeout(900); v = await g.evaluate(VE, ids[k]); diz(v and 0 <= v[0] <= 160 and v[1] == 1, 'link direto', cam, w, k, cauda, v)
                        if k == 60 and not cauda:
                            await g.screenshot(path=f'{O}/link{cam.replace("/", "-")}-{w}.png'); await geral(g, 'link')
                            if js == PLA: await confere(g, w, f'link-{w}')
                        diz(not g.erros, 'erro JS link', g.erros); await c.close()
            c, g = await abre('', w); a = g.locator('.pl-old a').nth(4); hr = (await a.get_attribute('href'))[3:]; await a.click(); await g.wait_for_timeout(700); v = await g.evaluate(VE, hr); diz(v and 0 <= v[0] <= 160 and v[1] == 1, 'clique na caixa', w, v)
            diz(await g.get_attribute('.pl-vb a', 'href') == '/world/news-archive', 'ver todas'); await g.click('.pl-chip[data-c=terra]'); diz(await g.get_attribute('.pl-vb a', 'href') == '/world/news-archive?cat=terra', 'ver todas do tema'); await c.close()
        # falhas e outras quantidades de destaques
        c, g = await abre('', 1280, quebra=('destaques-1.json',)); m = await confere(g, 1280, 'sem-destaques'); diz(m['hero'] and not m['d2'], 'sem destaques', m); await foto(g, 'sem-destaques'); await c.close()
        for js, cam, q in ((PLA, '/news-now', 'notas.json'), (PAG, '/world/news-archive', 'notas.json'), (PAG, '/world/news-highlights', 'destaques-1.json')): c, g = await abre('', 390, js=js, cam=cam, quebra=(q,)); diz('Tente de novo' in await g.inner_text('.pl-empty'), 'sem dados', cam); diz(not g.erros, 'erro', g.erros); await c.close()
        for q in (1, 2, 3, 4, 30):
            x = muitos(q); c, g = await abre('', 1280, dest=x); m = await confere(g, 1280, f'destaques-{q}'); s = await g.evaluate("()=>[...document.querySelectorAll('.pl-dp h2 a,.pl-d2 h2 a')].map(a=>a.getAttribute('href').split('/').pop())"); diz(s == [d['slug'] for d in x['destaques'][::-1][:3]], 'ordem dos destaques', q, s); diz(m['bdest'] == (q > 3), 'botão anteriores', q, m['bdest'])
            if q == 4: await foto(g, 'destaques-4')
            await c.close()
        # páginas próprias
        for cam in ('/world/news-highlights', '/mundo-was/news-highlights', '/world/news-archive', '/mundo-was/news-archive'):
            arq = 'archive' in cam
            for l in ('', 'en', 'es', 'fr'):
                if 'mundo' in cam and l: continue
                for tema in ('claro', 'escuro'):
                    for w in (360, 390, 820, 1106, 1280, 1440):
                        if l in ('en', 'es') and w not in (360, 1106): continue
                        c, g = await abre(l, w, tema, js=PAG, cam=cam); nome = f'{"arq" if arq else "dest"}-{l or "pt"}-{tema}-{w}'; P = f'/{l}' if l else ''
                        r = await g.evaluate("()=>({n:document.querySelectorAll('.pl-gr a,.pl-dg a').length,ant:document.querySelector('.pl-pag').previousElementSibling.className,id:document.querySelector('.pl-pag').id,v:document.querySelector('.pl-fl .pl-bt').getAttribute('href')})")
                        diz(r['n'] == (24 if arq else min(12, len(NO_AR))) and 'pg-avex-section' in r['ant'] and r['id'] == ('was-noticias-plantao' if arq else 'was-destaques-plantao') and r['v'] == P + '/news-now', nome, r); await geral(g, nome); diz(len(g.imgs) <= 24, 'fotos demais', nome, len(g.imgs))
                        if 'world' in cam and l in ('', 'fr') and w in (360, 820, 1280): await foto(g, nome)
                        await c.close()
        CONTA = "()=>[+document.querySelector('.pl-num').textContent.match(/\\d+/)||0,document.querySelectorAll('.pl-res a').length,location.search+location.hash,document.querySelector('.pl-more').hidden]"
        c, g = await abre('', 390, js=PAG, cam='/world/news-archive'); t = await g.evaluate(CONTA); diz(t[0] == 118 and t[1] == 24, 'total do arquivo', t); await g.click('.pl-more'); t = await g.evaluate(CONTA); diz(t[1] == 48, 'mostrar mais', t)
        await g.click('.pl-chip[data-c=oceanos]'); t1 = await g.evaluate(CONTA); await g.fill('#pl-q', 'ATLANTICO'); await g.wait_for_timeout(350); t2 = await g.evaluate(CONTA); diz(0 < t2[0] < t1[0] and t2[2] == '?cat=oceanos&q=ATLANTICO', 'busca', t1, t2); print('busca', t1, t2); await foto(g, 'arq-busca')
        await g.reload(); await g.wait_for_selector('.pl-res'); diz((await g.evaluate(CONTA))[0] == t2[0], 'endereço guarda os filtros'); await g.click('.pl-lim'); await g.select_option('#pl-per', '2026-12'); diz((await g.evaluate(CONTA))[0] == 118, 'mês'); await g.select_option('#pl-per', '7'); t = await g.evaluate(CONTA); diz(0 < t[0] < 118, '7 dias', t); await g.fill('#pl-q', 'zzzz'); await g.wait_for_timeout(350); diz('Nada encontrado' in await g.inner_text('.pl-res'), 'vazio'); await g.click('.pl-lim')
        a = g.locator('.pl-gr a').nth(20); hr = (await a.get_attribute('href'))[3:]; await a.click(); await g.wait_for_timeout(700); v = await g.evaluate(VE, hr); diz(v and 0 <= v[0] <= 160, 'abre nota', v); await g.click('.pl-ab .pl-btl a'); await g.wait_for_timeout(500); diz(await g.locator('.pl-ab').count() == 0, 'fecha nota'); diz(not g.erros, 'erro', g.erros); await c.close()
        x = muitos(30); c, g = await abre('', 1280, js=PAG, cam='/world/news-highlights', dest=x); t = await g.evaluate(CONTA); diz(t[0] == 30 and t[1] == 12, 'destaques 30', t); s = await g.evaluate("()=>[...document.querySelectorAll('.pl-dg time')].map(e=>e.dateTime)"); diz(s == sorted(s, reverse=True), 'ordem', s); print(await g.inner_text('#pl-per')); await g.select_option('#pl-per', '2026-11'); diz((await g.evaluate(CONTA))[0] in (1, 2), 'mês dos destaques'); await foto(g, 'dest-mes'); await c.close(); await b.close()
    print(f'{feitos} conferências;', 'FALHAS:' if falhas else 'TUDO CERTO', *falhas, sep='\n'); sys.exit(bool(falhas))
asyncio.run(main())
