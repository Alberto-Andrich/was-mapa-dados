"""Teste local da página de entrada (não abre o site). python3 ferramentas/uma-foto/teste_entrada.py [pasta das telas, padrão /tmp/uma-foto-telas]
A seção antiga é imitada; o tema em uso roda de verdade. As fotos que só existem no CDN do Webflow viram um quadro 3:2 com moldura:
se a moldura aparecer inteira na tela, nada foi cortado."""
import io, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(AQUI)) + '/'
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://www.exemplo.test'; T = sys.argv[1] if len(sys.argv) > 1 else '/tmp/uma-foto-telas'
os.makedirs(T, exist_ok=True); D = json.load(open(R + 'v1/uma-foto/entrada-1.0.0.json'))
TIPO = {'webp': 'image/webp', 'svg': 'image/svg+xml', 'js': 'text/javascript', 'json': 'application/json', 'css': 'text/css'}
VELHA = '''<section class="pg-umafoto-section"><div class="pg-umafoto-container"><div class="pgcoll-umafoto-headercoll-wrapper w-dyn-list"><div class="pgcoll-head">Uma foto,<br>uma história</div></div>
<div class="w-dyn-list"><div class="w-dyn-items"><div class="w-dyn-item">lista antiga</div></div></div><div class="w-dyn-empty">No items found.</div><a class="was-button-default" href="#">Voltar ao topo</a></div></section>'''
BASE = '''body{margin:0;font:14px/20px Lato,Arial,sans-serif;background:#000;color:#fff}h1,h2,h3{margin:20px 0 10px}ul{padding-left:40px;margin-bottom:10px}img{max-width:100%;vertical-align:middle}
.pg-umafoto-section{display:flex;flex-direction:column;align-items:center;padding:60px 20px 0;background:#000}.pg-umafoto-container{width:100%;max-width:1200px}'''
def quadro(tam):
    a = Image.new('RGB', tam, '#35607a'); d = ImageDraw.Draw(a); w, h = tam; d.rectangle((6, 6, w - 7, h - 7), outline='#ffd23f', width=10); d.line((0, 0, w, h), fill='#5d8aa6', width=3); b = io.BytesIO(); a.save(b, 'JPEG'); return b.getvalue()
Q = quadro((720, 480)); QL = quadro((1700, 900))
def dados(n):
    d = json.loads(json.dumps(D))
    if n != 'real':
        while len(d['itens']) < n: d['itens'].append(dict(d['itens'][5]))
        for i, x in enumerate(d['itens']): x['pronta'] = i < n
    return json.dumps(d)
def abre(b, w, tema, pre='', n='real', falha=False, sem_leves=False, thumb=Q, cdn=True):
    c = b.new_context(viewport={'width': w, 'height': 900}); c.add_init_script(f"localStorage.setItem('wasTema','{tema}');window.__cls=0;new PerformanceObserver(l=>l.getEntries().forEach(e=>window.__cls+=e.value)).observe({{type:'layout-shift',buffered:true}})")
    g = c.new_page(); g.err = []; g.on('pageerror', lambda e: g.err.append(str(e)))
    html = f'<!doctype html><html lang="pt-BR" data-wf-page="64deae254b5dc28b31804315"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{BASE}</style><script src="{W}v1/tema/tema-1.1.37.js"></script></head><body>{VELHA}<script defer src="{W}v1/uma-foto/entrada-1.0.0.js"></script></body></html>'
    def rota(r):
        u = r.request.url.split('?')[0]; h = {'access-control-allow-origin': '*'}
        if u.startswith(S): return r.fulfill(body=html, content_type='text/html; charset=utf-8')
        if u.endswith('uma-foto/entrada-1.0.0.json'): return r.fulfill(status=500, body='x', headers=h) if falha else r.fulfill(body=dados(n), content_type='application/json', headers=h)
        if 'uploads-ssl' in u: return r.fulfill(body=thumb if any(x['f'] == u for x in D['itens']) else QL, content_type='image/jpeg') if cdn else r.abort()
        p = R + u[len(W):]
        if u.startswith(W) and os.path.isfile(p) and not (sem_leves and '/leves/' in u): return r.fulfill(path=p, content_type=TIPO[p.split('.')[-1]], headers=h)
        r.abort()
    g.route('**/*', rota); g.goto(S + pre + '/world/one-photo-one-story'); g.wait_for_timeout(900); return c, g
MEDE = '''()=>{const q=s=>[...document.querySelectorAll(s)],vis=e=>e.getClientRects().length>0;
const g=document.querySelector('.uf-grade');if(!g)return{montou:false,velho:vis(document.querySelector('.pgcoll-head')),ld:!!document.querySelector('#uf-ld')};
const G=g.getBoundingClientRect(),cs=getComputedStyle(g),L=G.left+parseFloat(cs.paddingLeft),Rr=G.right-parseFloat(cs.paddingRight),cols=cs.gridTemplateColumns.split(' ').length;
const c=q('.uf-c').map(e=>e.getBoundingClientRect()),lin={};c.forEach(r=>{(lin[Math.round(r.top)]=lin[Math.round(r.top)]||[]).push(r)});
const vao=Object.values(lin).filter(l=>Math.abs(Math.min(...l.map(r=>r.left))-L)>1.5||Math.abs(Math.max(...l.map(r=>r.right))-Rr)>1.5||Math.abs(l.reduce((s,r)=>s+r.width,0)+24*(l.length-1)-(Rr-L))>2).length;
const rgb=s=>s.match(/[\\d.]+/g).map(Number),lum=c=>{const f=c.slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*f[0]+.7152*f[1]+.0722*f[2]};
const fundo=e=>{for(;e;e=e.parentElement){const b=rgb(getComputedStyle(e).backgroundColor);if(b.length<4||b[3]>.9)return b}return[0,0,0]};
let min=99;q('.uf-h1,.uf-intro,.uf-h2 a,.uf-cr,.uf-r,.uf-l,.uf-topo').forEach(e=>{const a=lum(rgb(getComputedStyle(e).color)),b=lum(fundo(e));min=Math.min(min,(Math.max(a,b)+.05)/(Math.min(a,b)+.05))});
const corta=q('.uf-c').filter(e=>e.querySelector('.uf-b').scrollHeight>e.clientHeight+1||e.scrollWidth>e.clientWidth+1).length;
const im=q('.uf-f img'),ld=JSON.parse(document.querySelector('#uf-ld').textContent);
return{montou:true,n:c.length,cols,vao,min:+min.toFixed(2),corta,lateral:document.documentElement.scrollWidth-innerWidth,velho:q('.pgcoll-head,.w-dyn-empty,.was-button-default').filter(vis).length,h1:q('h1').length,h1t:q('h1')[0].textContent,
lazy:im.map(i=>i.loading=='lazy'?'l':'e').join(''),alt:im.every(i=>i.alt),dim:im.every(i=>i.width&&i.height),ld:ld.mainEntity.numberOfItems,ldt:ld.mainEntity.itemListElement.map(x=>x.url),href:q('.uf-h2 a').map(a=>a.href),tema:document.documentElement.dataset.tema,cls:+window.__cls.toFixed(3),
quebradas:im.filter(i=>i.complete&&!i.naturalWidth&&i.style.visibility!='hidden').length,inteiras:q('.uf-inteira').length,jsonHtml:document.documentElement.outerHTML}}'''
ruim = 0
def confere(rot, g, n, extra=''):
    global ruim
    m = g.evaluate(MEDE); h = m.pop('jsonHtml'); cor = {'n': m['n'] == n, 'vao': m['vao'] == 0, 'AA': m['min'] >= 4.5, 'texto': m['corta'] == 0, 'lateral': m['lateral'] <= 0, 'velho': m['velho'] == 0, 'h1': m['h1'] == 1, 'lazy': m['lazy'] == 'ee' + 'l' * (n - 2), 'alt': m['alt'] and m['dim'], 'ld': m['ld'] == n and m['ldt'] == m['href'], 'erros': not g.err, 'img': m['quebradas'] == 0}
    if n == 7: cor['retidas'] = not any(x[l]['t'] in h or '/' + x['s'] in h for x in D['itens'] if not x['pronta'] for l in ('pt',))
    f = [k for k, v in cor.items() if not v]; ruim += bool(f); print('FALHOU ' + str(f) if f else 'ok', rot, 'col', m['cols'], 'AA', m['min'], 'cls', m['cls'], 'inteiras', m['inteiras'], m['h1t'], extra, flush=True); return m
def tela(g, nome):
    g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(500); g.screenshot(path=f'{T}/{nome}.jpg', type='jpeg', quality=75, full_page=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for w in (390, 768, 1040, 1440, 2560):
        for tema in ('escuro', 'claro'):
            for n in ('real', 8, 12):
                c, g = abre(b, w, tema, n=n); confere(f'{w} {tema} {n}', g, 7 if n == 'real' else n); tela(g, f'{w}-{tema}-{7 if n == "real" else n}'); c.close()
    for n in range(1, 17):  # qualquer quantidade, nas larguras de cada faixa e nas bordas delas
        for w in (320, 599, 600, 991, 992, 1359, 1360, 1920):
            c, g = abre(b, w, 'escuro', n=n); m = g.evaluate(MEDE); m.pop('jsonHtml')
            if m['vao'] or m['corta'] or m['lateral'] > 0 or m['n'] != n: ruim += 1; print('FALHOU', n, w, m['vao'], m['corta'], m['lateral'])
            if n == 13 and w in (600, 992, 1360): tela(g, f'{w}-escuro-13')
            c.close()
    for lg in ('/en', '/es', '/fr'):
        for w in (390, 768, 1440):
            c, g = abre(b, w, 'claro' if w == 390 else 'escuro', lg); m = confere(f'{lg} {w}', g, 7); assert all(x.startswith(S + lg + '/historias/') for x in m['href']); tela(g, f'{w}{lg.replace("/", "-")}'); c.close()
    c, g = abre(b, 1440, 'escuro'); g.evaluate("document.documentElement.setAttribute('data-tema','claro')"); g.wait_for_timeout(700); confere('troca de tema na página', g, 7); c.close()
    c, g = abre(b, 1440, 'escuro', falha=True); m = g.evaluate(MEDE); print('JSON fora do ar:', m, g.err); ruim += m['montou'] or not m['velho'] or m['ld']; tela(g, 'json-fora'); c.close()
    c, g = abre(b, 1440, 'claro', sem_leves=True); confere('sem fotos leves (usa o CDN)', g, 7); c.close()
    c, g = abre(b, 1440, 'claro', thumb=quadro((600, 600))); g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(400); print('foto quadrada no CDN, inteiras:', g.evaluate("document.querySelectorAll('.uf-inteira').length")); tela(g, 'cdn-quadrada'); c.close()
    c, g = abre(b, 1440, 'claro', cdn=False); g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(600); print('CDN fora: escondidas', g.evaluate("[...document.querySelectorAll('.uf-f img')].filter(i=>i.style.visibility=='hidden').length"), g.err); c.close()
    b.close()
print('TUDO CERTO' if not ruim else f'{ruim} FALHAS'); sys.exit(bool(ruim))
