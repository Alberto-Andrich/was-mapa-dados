"""python3 -B teste-106.py [pasta das telas] [mapa] : ("mapa" roda só a parte 3) perfil montado aqui com os scripts reais de v1/ e o corpo do CMS (cópia em backup-webflow/cms-gravar).
O CSS do Webflow é imitado (ferramentas/livros/teste-pagina/classes.css + coluna centrada, deduzida do que se viu no espelho). Capas, autores e o MapLibre são substitutos. Nada sai para a rede."""
import logging; logging.getLogger("asyncio").setLevel(logging.CRITICAL)
import glob, gzip, io, json, mimetypes, os, sys
from PIL import Image
from playwright.sync_api import sync_playwright
R = '/home/claude/was-mapa-dados/'; W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://was-mirror.webflow.io'
T = sys.argv[1] if len(sys.argv) > 1 else '/tmp/perfil-livros-106'; os.makedirs(T, exist_ok=True)
LOC = {'pt': '64deae2f4b5dc28b318084c2', 'en': '6b084c5316d65d07bf2c66dc', 'es': '6b084c5316d65d07bf2c66dd', 'fr': '6b0db0cbbd280a2da6c9d11f'}
C = {}
def acha(o):
    if isinstance(o, dict):
        f = o.get('fieldData')
        if isinstance(f, dict) and f.get('slug') in ('marcos-palhares', 'carolina-schrappe', 'waldemar-niclevicz', 'igor-bely') and 'av2-sub' in str(f.get('corpo')): C[f['slug'], o.get('cmsLocaleId')] = f['corpo']
        for v in o.values(): acha(v)
    elif isinstance(o, list): [acha(v) for v in o]
for p in sorted(glob.glob(R + 'backup-webflow/cms-gravar/*.json.gz'), key=os.path.getmtime):
    t = gzip.open(p, 'rt').read()
    if 'av2-sub' in t: acha(json.loads(t))
IDX = {i['p'].split('/')[-1]: i for i in json.load(open(R + 'v1/busca/indice.json'))['itens'] if i['p'].startswith('/indicacoes-de-literatura/')}
AUT = {'my-life-at-the-limit': 'Reinhold Messner e Thomas Hüetlin', 'two-sides-of-the-moon': 'David Scott e Alexei Leonov', 'the-silent-world': 'Jacques-Yves Cousteau'}
bib = lambda lg: {'v': 1, 'l': lg, 'itens': [dict(s=s, n=x['l'][lg][2], e='', a=AUT.get(s, 'Autor (teste)'), y='2000', pq=x['l'][lg][1], i='en* pt', cr='', h='', f=W + 'foto/x.webp', o=1) for s, x in IDX.items()]}
b_ = io.BytesIO(); Image.open(R + 'v1/leves-h/EbonAtoll-7c0fa3ca-800.webp').convert('RGB').resize((400, 600)).save(b_, 'WEBP'); FOTO = b_.getvalue()
CSS = open(R + 'ferramentas/livros/teste-pagina/classes.css').read() + '#av2{display:flex;flex-direction:column;align-items:center}#av2>.pg-avex-section{align-self:stretch;padding:80px 0 20px}'
FIM = ['v1/site/site-registrados-1.0.2.js', 'v1/menu/menu-3.62.js', 'v1/site/avfundo-1.1.0.js', 'v1/sugestoes/wascontinue-1.1.5.js', 'v1/site/wasmapasfr-1.0.0.js', 'v1/site/wasmapatelacheia-1.1.0.js', 'v1/site/wasmapatoque-1.0.12.js']
def pagina(s, lg, cx):
    c = C.get((s, LOC[lg])) or C[s, LOC['pt']]
    return f'''<!doctype html><html lang="{lg}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style><script src="{W}v1/tema/tema-1.1.42.js"></script></head><body><header class="menu-topbar" style="height:69px;background:#000"></header><div id="av2"><header class="pg-avex-section"><h1 class="pg-avex-head-title">{s}</h1></header><div id="av2-corpo" class="w-richtext">{c}</div></div><footer class="footer-section">Rodapé</footer>{''.join(f'<script src="{W}{e}" defer></script>' for e in FIM + [f"v1/mini/mini-mapa-aventureiros-{cx['mapa']}.js", f"v1/livros/perfil-livros-{cx['livros']}.js"])}</body></html>'''
def rotas(ctx, cx):
    def rota(r):
        u = r.request.url.split('?')[0]; h = {'access-control-allow-origin': '*'}; c = u[len(W):] if u.startswith(W) else ''
        if u.startswith(S):
            p = u[len(S):].strip('/').split('/'); lg = p[0] if p[0] in LOC else 'pt'; cx['lg'] = lg
            return r.fulfill(body=pagina(p[-1], lg, cx), content_type='text/html; charset=utf-8')
        if 'maplibre-gl.js' in u and cx['ml'] == 'pende': return None  # o mapa fica em "Carregando": a caixa está na página, com o tamanho final
        if c == 'v1/cms/livros-bib-1.json': return r.fulfill(json=bib(cx['lg']), headers=h)
        if c == 'v1/cms/livros-perfil-1.json': return r.fulfill(json={'v': 1, 'n': 'Teste', 'autor': [x for x in bib(cx['lg'])['itens'] if x['s'] in cx['autor']], 'rel': []}, headers=h)
        if c.startswith(('foto/', 'v1/leves')) or 'website-files' in u: return r.fulfill(body=FOTO, content_type='image/webp', headers=h)
        if c and os.path.isfile(R + c): return r.fulfill(body=open(R + c, 'rb').read(), content_type=mimetypes.guess_type(c)[0] or 'text/plain', headers=h)
        r.abort()
    ctx.route('**/*', rota)
MED = r'''()=>{const lum=s=>{const m=s.match(/[\d.]+/g).map(Number).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*m[0]+.7152*m[1]+.0722*m[2]};
const k=e=>{let b=e;while(b&&/rgba\(0, 0, 0, 0\)|transparent/.test(getComputedStyle(b).backgroundColor))b=b.parentElement;const a=lum(getComputedStyle(e).color),d=lum(b?getComputedStyle(b).backgroundColor:'rgb(255,255,255)');return +((Math.max(a,d)+.05)/(Math.min(a,d)+.05)).toFixed(1)};
const s=document.getElementById('para-ler-temas'),q=x=>s.querySelector(x),X=e=>Math.round(e.getBoundingClientRect().left),D=e=>Math.round(e.getBoundingClientRect().right);
const cor=s?[...s.querySelectorAll('.dw-card,.dw-card *')].map(e=>{const c=getComputedStyle(e);return [c.backgroundColor,c.color,c.borderTopColor,c.boxShadow,c.textDecorationColor,c.stroke].join('|')}):[];
const t=s?[...s.querySelectorAll('.dw-h2,.dw-card-h,.dw-card-p,[data-bib=autor],[data-bib=ano],.was-idi-c,[data-bib=mais],.was-mos-cred')].filter(e=>e.textContent.trim()).map(k):[];
const h=document.querySelector('#linha-do-tempo .dw-h2'),dot=document.querySelector('#linha-do-tempo .dw-tl-dot'),p=document.querySelectorAll('.dw-alt .dw-p')[0],w=document.querySelector('.wmm');
return{tema:document.documentElement.getAttribute('data-tema'),n:s?s.querySelectorAll('.dw-card').length:0,autores:s?[...s.querySelectorAll('[data-bib=autor]')].map(e=>e.textContent):[],tit:s&&X(q('.dw-h2')),titd:s&&D(q('.dw-h2')),card:s&&X(q('.dw-card')),cardd:s&&D(q('.dw-card')),cor,pior:Math.min(...t),larg:[document.documentElement.scrollWidth,document.documentElement.clientWidth],tl:h&&X(h),bola:dot&&X(dot),p:p&&[X(p),D(p)],mapa:w&&[X(w),D(w)],faixa:document.querySelectorAll('.wmm-fw').length}}'''
ruim = []
def ok(c, m): print('ok   ' if c else 'FALHA', m); c or ruim.append(m)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or '/usr/bin/google-chrome')
    def abre(s, lg='pt', larg=1400, tema='claro', troca=False, livros='1.0.6', mapa='v2', ml='pende', autor=(), depois=None, tela=''):
        cx = dict(livros=livros, mapa=mapa, ml=ml, autor=autor, lg=lg); ctx = b.new_context(viewport={'width': larg, 'height': 900}, color_scheme='light', service_workers='block'); rotas(ctx, cx)
        ctx.add_init_script(f"if(!localStorage.getItem('wasTema'))localStorage.setItem('wasTema','{tema}');Math.random=()=>0.3")
        g = ctx.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:120]))
        g.goto(f"{S}{'' if lg == 'pt' else '/' + lg}/aventureiros-e-exploradores/{s}"); g.wait_for_timeout(1200)
        for f in (.6, .75, .9, 1): g.evaluate(f'scrollTo(0,document.body.scrollHeight*{f})'); g.wait_for_timeout(500)
        g.wait_for_timeout(1500)
        if troca:
            for _ in range(3):
                if g.evaluate("document.documentElement.getAttribute('data-tema-modo')") == 'claro': break
                g.click('button[aria-label*="tema" i],button[aria-label*="theme" i],button[aria-label*="thème" i]'); g.wait_for_timeout(1000)
        r = [g.evaluate(MED)]
        for w in depois or []: g.set_viewport_size({'width': w, 'height': 900}); g.wait_for_timeout(700); r.append(g.evaluate(MED))
        if tela:
            for q, n in (('#para-ler-temas', 'livros'), ('#linha-do-tempo', 'tempo')):
                e = g.query_selector(q); e and e.screenshot(path=f'{T}/{tela}-{n}.png')
        for m in r: m['er'] = er
        ctx.close(); return r if depois else r[0]
    SO = sys.argv[2] if len(sys.argv) > 2 else ''
    # 1. autores
    for lg, l in () if SO == 'mapa' else (('pt', 'e'), ('en', 'and'), ('es', 'y'), ('fr', 'et')):
        m = abre('waldemar-niclevicz', lg, autor=()); m2 = abre('marcos-palhares', lg); a = m['autores'] + m2['autores']; alvo = [x for x in a if 'Messner' in x or 'Leonov' in x]
        ok(alvo and all(f' {l} ' in x for x in alvo) and not m['er'], f'autores {lg}: {alvo}')
    # 2. um livro so, e a troca de tema
    for larg in () if SO == 'mapa' else (390, 500, 800, 1400):
        for lg in ('pt', 'en', 'es', 'fr'):
            cl = abre('carolina-schrappe', lg, larg, 'claro', tela=f'carolina-{lg}-{larg}-claro'); es = abre('carolina-schrappe', lg, larg, 'escuro', tela=f'carolina-{lg}-{larg}-escuro'); tr = abre('carolina-schrappe', lg, larg, 'escuro', troca=True)
            for m, n in ((cl, 'claro'), (es, 'escuro'), (tr, 'escuro->claro')):
                ok(m['n'] == 1 and m['tit'] == m['card'] and abs(m['titd'] - m['cardd']) < 2 and m['pior'] >= 4.5 and m['larg'][0] <= m['larg'][1] and not m['er'], f"1 livro {lg} {larg} {n}: titulo {m['tit']}-{m['titd']}, cartao {m['card']}-{m['cardd']}, contraste {m['pior']}")
            ok(tr['tema'] == 'claro' and tr['cor'] == cl['cor'], f'troca = aberto no claro, {lg} {larg}')
    for larg in () if SO == 'mapa' else (390, 1400):
        cl, tr = abre('marcos-palhares', 'en', larg, 'claro'), abre('marcos-palhares', 'en', larg, 'escuro', troca=True); ok(cl['n'] == 4 and tr['cor'] == cl['cor'], f'4 livros, troca igual, {larg}')
    m = abre('igor-bely', 'pt', 1400, autor=('atlantico-travessias',)); ok(m['n'] == 4 and not m['er'], 'Livros de <nome> com 1 livro e Para ler com 4: sem erro')
    a = abre('carolina-schrappe', livros='1.0.5'); at = abre('carolina-schrappe', tema='escuro', troca=True, livros='1.0.5'); print('antes (1.0.5): titulo', a['tit'], 'cartao', a['card'], '| troca igual?', a['cor'] == at['cor'])
    # 3. margem do perfil no celular
    for v in ('v1', 'v2'):
        for ml in ('pende', 'falha'):
            for larg in (390, 500):
                for tema in ('claro', 'escuro'):
                    m = abre('marcos-palhares', 'pt', larg, tema, mapa=v, ml=ml, tela=f'marcos-{v}-{ml}-{larg}-{tema}'); certo = m['tl'] == 20 and m['p'] == [20, larg - 20] and m['bola'] >= 0 and m['larg'][0] <= m['larg'][1] and (not m['mapa'] or m['mapa'] == [0, larg]) and (ml == 'pende' or not m['faixa'])
                    txt = f"mapa {v} {ml} {larg} {tema}: Linha do tempo em {m['tl']}, bolinha {m['bola']}, texto {m['p']}, mapa {m['mapa']}, faixa vazia {m['faixa']}"
                    print('antes', 'ok' if certo else 'DEFEITO', txt) if v == 'v1' else ok(certo and not m['er'], txt)
        r = abre('marcos-palhares', 'pt', 1400, mapa=v, depois=[500, 390, 360, 500, 1400]); txt = f"mapa {v} 1400 > 500 > 390 > 360 > 500 > 1400: {[(x['tl'], x['p']) for x in r]}"; certo = [x['p'] for x in r[1:5]] == [[20, 480], [20, 370], [20, 340], [20, 480]] and all(x['tl'] == 20 for x in r[1:5]) and r[5]['p'] == r[0]['p'] and all(x['mapa'] == [0, w] for x, w in zip(r[1:5], (500, 390, 360, 500)))
        print('antes', 'ok' if certo else 'DEFEITO', txt) if v == 'v1' else ok(certo, txt)
    for lg in ('en', 'es', 'fr'): m = abre('marcos-palhares', lg, 390); ok(m['tl'] == 20 and m['mapa'] == [0, 390], f'mapa v2 {lg} 390')
    for s in ('carolina-schrappe', 'waldemar-niclevicz', 'igor-bely'): m = abre(s, 'pt', 390); ok(m['tl'] in (20, None) and m['p'][0] == 20 and not m['er'], f"mapa v2 {s} 390: {m['tl']}, mapa {m['mapa']}")
    b.close()
print('TUDO CERTO' if not ruim else f'{len(ruim)} FALHAS: {ruim}')
