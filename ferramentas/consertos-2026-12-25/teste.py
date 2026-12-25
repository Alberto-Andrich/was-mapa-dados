"""Teste local dos consertos de 25/12/2026 (sem abrir o site): galeria 1.0.2, caixa do Alerta 1.1.9, busca 1.1.5, burocracia 1.0.25.
  python3 -B ferramentas/consertos-2026-12-25/teste.py galeria|busca|buro [pasta das telas]
As classes do Designer são imitadas (classes.css do teste dos livros + padrão do Webflow para figure/figcaption); os scripts são os do repositório."""
import glob, io, json, mimetypes, os, re, sys
from playwright.sync_api import sync_playwright
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')) + '/'; T = (sys.argv + ['', ''])[2] or '/home/claude/w76/consertos'
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://www.exemplo.test'; os.makedirs(T, exist_ok=True)
le = lambda p: open(R + p, encoding='utf-8').read(); ERR = []; FALTA = set(); PAG = {}
CSS = le('ferramentas/livros/teste-pagina/classes.css') + '.w-richtext figure{max-width:60%;position:relative}.w-richtext figcaption{text-align:center;margin-top:5px}.ds-gal{display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px}.ds-gal-fig{margin:0}.w-richtext .ds-gal-fig{max-width:none}.ds-gal-img{width:100%;height:240px;object-fit:cover;display:block}html{--was-·-largura-de-leitura-texto:820px}@media(max-width:767px){.ds-gal{grid-template-columns:1fr}}'
def rota(r):
    u = r.request.url.split('?')[0]
    if u.startswith(S):
        c = u[len(S):]
        if c == '/sitemap.xml': return r.fulfill(body='<urlset></urlset>', content_type='text/xml')
        return r.fulfill(body=PAG.get(re.sub(r'^/(en|es|fr)(?=/)', '', c), ''), content_type='text/html; charset=utf-8')
    if u.startswith(W) and os.path.isfile(R + u[len(W):]): return r.fulfill(path=R + u[len(W):], content_type=mimetypes.guess_type(u)[0] or 'application/json', headers={'access-control-allow-origin': '*'})
    ml = os.environ.get('MAPLIBRE', '/home/claude/w76/mapa100/lib/package/dist/') + u.split('/')[-1]
    if 'maplibre' in u and os.path.isfile(ml): return r.fulfill(path=ml, content_type=mimetypes.guess_type(u)[0], headers={'access-control-allow-origin': '*'})
    FALTA.add(u[:110]); r.abort()
def html(corpo, tema): return f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>t</title><style>{CSS}</style><script>try{{localStorage.setItem("wasTema","{tema}")}}catch(e){{}}</script><script src="{W}v1/tema/tema-1.1.37.js"></script></head><body><header role="banner"><h1>Teste</h1></header>{corpo}</body></html>'
LUM = '''const lum=s=>{const v=(s.match(/[\\d.]+/g)||[0,0,0]).map(Number).slice(0,3).map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});return .2126*v[0]+.7152*v[1]+.0722*v[2]},fundo=e=>{const c=[];while(e){const m=(getComputedStyle(e).backgroundColor.match(/[\\d.]+/g)||[]).map(Number),k=m[3]==null?1:m[3];if(k){c.push([m,k]);if(k==1)break}e=e.parentElement}let r=[255,255,255];c.reverse().forEach(([m,k])=>r=r.map((v,i)=>v*(1-k)+m[i]*k));return 'rgb('+r+')'},con=e=>{const a=lum(getComputedStyle(e).color),b=lum(fundo(e));return +((Math.max(a,b)+.05)/(Math.min(a,b)+.05)).toFixed(2)};'''
def abre(b, w, tema, url, espera=1500):
    c = b.new_context(viewport={'width': w, 'height': 900}); c.add_init_script(f"try{{localStorage.setItem('wasTema','{tema}')}}catch(e){{}}"); g = c.new_page()
    g.on('pageerror', lambda e: ERR.append(str(e)[:200])); g.route('**/*', rota); g.goto(S + url); g.wait_for_timeout(espera); return c, g
def galeria(b):
    V = os.environ.get('VERSAO', '1.0.2'); gal = json.loads(json.dumps(re.findall(r'<figure class=\\"ds-gal-fig\\">.*?</figure>', le('ferramentas/cms/fila/guia-saqqara-1.json'), re.S)[:2])); gal = [json.loads('"' + x + '"') for x in gal]
    pes = re.search(r'<section id=\\"galeria\\".*?</section>', le('ferramentas/cms/fila/destinos-peruacu-lund-1.json'), re.S).group(0); pes = json.loads('"' + pes + '"')
    fotos = [os.path.basename(x) for x in sorted(glob.glob(R + 'v1/leves-h/*-1600.webp'))][5:400:23]
    fig = lambda i: gal[i % 2] if i < 2 else f'<figure class="ds-gal-fig"><img src="{W}v1/leves-h/{fotos[i % len(fotos)]}" alt="Foto {i+1}" class="ds-gal-img" loading="lazy"><figcaption class="dw-cap">Foto de teste {i+1}, com uma legenda de tamanho médio. Foto: Fulano, CC BY-SA 4.0, via <a href="#" class="dw-link">Wikimedia Commons</a>.</figcaption></figure>'
    # mesma galeria com o estilo do galeria.py (data-fg), para ver se os dois convivem
    sys.path.insert(0, R + 'ferramentas/fotos-guias'); sys.dont_write_bytecode = True; import galeria as GP
    sec = lambda n, fg=0: f'<section id="{"galeria" if fg else "g%d" % n}" class="{"ds-sec-alt" if n % 2 else "dw-section"}">{GP.estilo(n) if fg else ""}<div class="dw-wrap"><h2 class="dw-h2">{n} fotos</h2><div class="ds-gal" data-n="{n}">{"".join(fig(i) for i in range(n))}</div></div></section>'
    abre_ = '<section class="dw-section"><div class="dw-wrap"><p class="dw-lead">Texto de abertura do guia, na coluna de leitura.</p><p class="dw-p">Parágrafo do guia na coluna de leitura, para comparar a margem esquerda com a da caixa do Alerta WAS.</p></div></section>'
    scr = f'<script src="{W}v1/site/emb-galeria-{V}.js"></script><script src="{W}v1/legendas/waslegendas-1.0.25.js"></script><script src="{W}v1/alerta/alerta-was-1.1.9.js" defer></script>'
    todos = [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 13]; ruim = 0
    for w in (360, 390, 768, 1440, 2560):
        for tema in ('claro', 'escuro'):
            PAG['/destinations/saqqara'] = html('<div class="w-richtext">' + abre_ + ''.join(sec(n) for n in todos) + '</div>' + scr, tema)
            PAG['/destinations/peruacu'] = html('<div class="w-richtext">' + abre_ + pes + '</div>' + scr, tema)
            PAG['/destinations/lote'] = html('<div class="w-richtext">' + abre_ + sec(5, 1) + '</div>' + scr, tema)
            for pg in ('saqqara', 'peruacu', 'lote'):
                c, g = abre(b, w, tema, '/fr/destinations/' + pg if pg == 'lote' else '/destinations/' + pg, 1000)
                g.evaluate("()=>document.querySelectorAll('img').forEach(i=>{i.loading='eager'})"); g.wait_for_timeout(4500)
                m = g.evaluate('()=>{' + LUM + '''const o=[];document.querySelectorAll('.ds-gal').forEach(d=>{const D=d.getBoundingClientRect(),l={};d.querySelectorAll('.ds-gal-fig').forEach(f=>{const r=f.getBoundingClientRect(),i=f.querySelector('img').getBoundingClientRect();(l[Math.round(r.top)]=l[Math.round(r.top)]||[]).push([r.left,r.right,i.height,i.width-r.width])});const L=Object.values(l);
o.push({n:d.querySelectorAll('.ds-gal-fig').length,linhas:L.map(x=>x.length).join('+'),cheia:L.every(x=>Math.abs(x[0][0]-D.left)<1.5&&Math.abs(x[x.length-1][1]-D.right)<1.5&&x.every(y=>Math.abs(y[3])<1)),alt:L.map(x=>Math.round(x[0][2])).join(),esq:[...d.querySelectorAll('figcaption')].every(c=>getComputedStyle(c).textAlign=='left'),con:Math.min(...[...d.querySelectorAll('figcaption')].map(con))})});
const x=document.querySelector('.aw-cx'),p=document.querySelector('.dw-p:not(.aw-cx *)'),q=e=>{if(!e)return null;const r=e.getBoundingClientRect();return[Math.round(r.left),Math.round(r.right)]};return{g:o,alerta:q(x),texto:q(p),con_alerta:x?Math.min(...[...x.querySelectorAll('p,a')].map(con)):null,sobra:document.documentElement.scrollWidth-innerWidth,tema:document.documentElement.getAttribute('data-tema')}}''')
                for z in m['g']:
                    if not z['cheia'] or not z['esq'] or z['con'] < 4.5: ruim += 1; print('RUIM', w, tema, pg, z)
                print(w, tema, pg, 'sobra', m['sobra'], 'alerta', m['alerta'], 'texto', m['texto'], m['con_alerta'], m['tema'], ' '.join(f"{z['n']}={z['linhas']}({z['alt']})" for z in m['g']) if tema == 'claro' else '')
                if (w in (390, 1440) or tema == 'claro'): g.screenshot(path=f'{T}/galeria-{V}-{pg}-{w}-{tema}.png', full_page=True)
                if pg != 'peruacu' and w in (390, 1440):
                    g.set_viewport_size({'width': w + 40, 'height': 900}); g.wait_for_timeout(600)
                    if not g.evaluate("()=>[...document.querySelectorAll('.ds-gal figcaption')].every(c=>getComputedStyle(c).textAlign=='left')"): ruim += 1; print('RUIM legenda depois de mudar a largura')
                    g.locator('.ds-gal-img').nth(1).click(); g.wait_for_timeout(500); print('  ampliada', g.evaluate("()=>[document.querySelector('.ds-lb').classList.contains('on'),document.querySelector('.ds-lb-x').getAttribute('aria-label'),document.querySelector('.ds-lb-n').textContent,document.querySelector('.ds-lb-cap').textContent.slice(0,40),getComputedStyle(document.querySelector('.ds-lb-cap .wc-cred')||document.body).color]"))
                    g.screenshot(path=f'{T}/ampliada-{pg}-{w}-{tema}.png'); g.keyboard.press('ArrowRight'); g.keyboard.press('Escape'); assert not g.evaluate("()=>document.querySelector('.ds-lb').classList.contains('on')")
                c.close()
    print('ruins:', ruim)
def busca(b):
    Q = [('news-features', 'saqqara', 0), ('court-of-history', 'colombo', 0), ('survivors', 'tromelin', 0), ('unsolved-mysteries', 'fawcett', 0), ('travel-requirements-nepal', 'nepal', 1), ('when-to-go', {'': 'para onde ir', '/en': 'where to go', '/es': 'adónde ir', '/fr': 'où partir'}, 1)]
    for V in ('1.1.4', '1.1.5'):
        for w, tema in ((390, 'claro'), (390, 'escuro'), (1440, 'claro'), (1440, 'escuro')):
            if V == '1.1.4' and (w, tema) != (1440, 'claro'): continue
            for l in ('', '/en', '/es', '/fr'):
                PAG['/search'] = html(f'<div class="dw-section"><div id="was-busca" data-idx="{W}v1/busca/indice.json"></div></div><script src="{W}v1/busca/wasbusca-{V}.js"></script>', tema); o = []
                c, g = abre(b, w, tema, l + '/search', 300); g.wait_for_selector('.wasb-sc', timeout=60000); casa = g.locator('.wasb-sc').all_inner_texts()
                for sec, q, _ in Q:
                    q = q[l] if isinstance(q, dict) else q; g.fill('.wasb-in', q); g.keyboard.press('Enter'); g.wait_for_timeout(700)
                    o.append(sec + ': ' + str(g.evaluate("s=>{const a=[...document.querySelectorAll('.wasb-it')].find(a=>new URL(a.href).pathname.replace(/^\\/(en|es|fr)(?=\\/)/,'').startsWith('/'+s));return a?a.querySelector('.wasb-sec').textContent:null}", sec)))
                    if sec == 'news-features' and V == '1.1.5': g.screenshot(path=f'{T}/busca{l.replace("/", "-") or "-pt"}-{w}-{tema}.png'); k = g.evaluate('()=>{' + LUM + "return [Math.min(...[...document.querySelectorAll('.wasb-sec,.wasb-h,.wasb-p,.wasb-count,.wasb-chip')].map(con)),document.documentElement.scrollWidth-innerWidth]}")
                    else: k = k if V == '1.1.5' else None
                print(V, w, tema, l or '/pt', 'contraste/sobra', k, o if tema == 'claro' else [x.split(': ')[1] for x in o], [x.replace('\n', ' ') for x in casa] if w == 1440 and tema == 'claro' else ''); c.close()
def buro(b):
    for l, w, tema in (('', 1440, 'claro'), ('/en', 390, 'escuro'), ('/es', 1440, 'escuro'), ('/fr', 1440, 'claro'), ('/fr', 390, 'escuro')):
        PAG['/travel-requirements'] = html(f'<div data-buro="pagina"></div><script src="{W}v1/mini/mini-mapa-v133.js" defer></script><script src="{W}v1/burocracia/burocracia-1.0.25.js" defer></script>', tema); c, g = abre(b, w, tema, l + '/travel-requirements', 1500); g.evaluate("()=>{const f=document.querySelector('.bu figure,[data-mm],.wasmapa');f&&f.scrollIntoView()}"); g.wait_for_timeout(9000); o = []
        for q in ('BR', 'US', 'FR'):
            g.evaluate("q=>{const s=[...document.querySelectorAll('select')].find(s=>[...s.options].some(o=>o.value==q));if(s){s.value=q;s.dispatchEvent(new Event('change',{bubbles:true}))}}", q); g.wait_for_timeout(1500)
            o.append(g.evaluate("()=>[...document.querySelectorAll('.bu h4,h4')].map(e=>e.textContent).filter(t=>/^Pass?a?e?port|^Pasap/.test(t))"))
        e = g.locator('h4').first
        if e.count(): e.scroll_into_view_if_needed(); g.screenshot(path=f'{T}/buro{l.replace("/", "-") or "-pt"}-{w}-{tema}.png')
        print(l or '/pt', w, tema, o); c.close()
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'])
    try: {'galeria': galeria, 'busca': busca, 'buro': buro}[sys.argv[1]](b)
    finally: b.close()
print('erros de script:', sorted(set(ERR)), '\nnão servidos:', sorted(FALTA)[:12])
