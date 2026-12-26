"""python3 -B teste-mapa.py [pasta das telas] : a página do Léo montada aqui (CAMPOS.json) com os scripts reais de v1/ e o mapa v5, como em ferramentas/perfil-livros-2026-12-26/teste-106.py.
MapLibre de verdade (pacote npm 5.24.0 em /tmp/ml). As imagens de satélite (NASA, EOX) não abrem aqui: o fundo é cor lisa, com o mar e o relevo do repositório. Nada sai para a rede."""
import io, json, mimetypes, os, sys, time, urllib.parse
from PIL import Image
from playwright.sync_api import sync_playwright
R = '/home/claude/was-mapa-dados/'; W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://was-mirror.webflow.io'; ML = '/tmp/ml/package/dist/'
T = sys.argv[1] if len(sys.argv) > 1 else '/tmp/lp-mapa'; os.makedirs(T, exist_ok=True)
C = {i['lingua']: i['fieldData'] for i in json.load(open(R + 'ferramentas/perfil-leonardo-papini/CAMPOS.json'))['itens']}
b_ = io.BytesIO(); Image.open(R + 'v1/leves-h/EbonAtoll-7c0fa3ca-800.webp').convert('RGB').resize((400, 600)).save(b_, 'WEBP'); FOTO = b_.getvalue()
b_ = io.BytesIO(); Image.new('RGB', (256, 256), (96, 104, 82)).save(b_, 'PNG'); CINZA = b_.getvalue()
CSS = open(R + 'ferramentas/livros/teste-pagina/classes.css').read() + '#av2{display:flex;flex-direction:column;align-items:center}#av2>.pg-avex-section{align-self:stretch;padding:80px 0 20px}'
FIM = ['v1/site/site-registrados-1.0.2.js', 'v1/menu/menu-3.62.js', 'v1/site/avfundo-1.1.0.js', 'v1/sugestoes/wascontinue-1.1.5.js', 'v1/site/wasmapasfr-1.0.0.js', 'v1/site/wasmapatelacheia-1.1.0.js', 'v1/site/wasmapatoque-1.0.12.js', 'v1/mini/mini-mapa-aventureiros-v5.js']
def pagina(lg): return f'''<!doctype html><html lang="{lg}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style><script src="{W}v1/tema/tema-1.1.42.js"></script></head><body><header class="menu-topbar" style="height:69px;background:#000"></header><div id="av2"><header class="pg-avex-section"><h1 class="pg-avex-head-title">Leonardo Papini</h1></header><div id="av2-corpo" class="w-richtext">{C[lg]['corpo']}</div></div><footer class="footer-section">Rodapé</footer>{''.join(f'<script src="{W}{e}" defer></script>' for e in FIM)}</body></html>'''
fora = set()
def rota(r):
    u = urllib.parse.unquote(r.request.url.split('?')[0]); h = {'access-control-allow-origin': '*'}
    if u.startswith(S): p = u[len(S):].strip('/').split('/'); return r.fulfill(body=pagina(p[0] if p[0] in C else 'pt'), content_type='text/html; charset=utf-8')
    arq = lambda f: r.fulfill(body=open(f, 'rb').read(), content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream', headers=h)
    if 'npm/maplibre-gl@' in u: return arq(ML + os.path.basename(u))
    c = u[len(W):] if u.startswith(W) else 'v1/' + u.split('/v1/', 1)[1] if 'cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados' in u else ''
    if 'website-files' in u and 'camadas2-v1' in u: return arq(R + 'v1/mapa-aventura/mapa-camadas2-v1.json')
    if c.startswith(('foto/', 'v1/leves')) or ('website-files' in u and not u.endswith('.json')): return r.fulfill(body=FOTO, content_type='image/webp', headers=h)
    if c and os.path.isfile(R + c): return arq(R + c)
    if 'gibs' in u or 'eox' in u: return r.fulfill(body=CINZA, content_type='image/png', headers=h)  # satélite de mentira, cor lisa
    fora.add(u.split('/')[2] if 'gibs' in u or 'eox' in u else u); r.abort()
LUM = r'''const lum=s=>{const m=s.match(/[\d.]+/g).map(Number).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*m[0]+.7152*m[1]+.0722*m[2]};
const k=e=>{let b=e;while(b&&/rgba\(0, 0, 0, 0\)|transparent/.test(getComputedStyle(b).backgroundColor))b=b.parentElement;const a=lum(getComputedStyle(e).color),d=lum(b?getComputedStyle(b).backgroundColor:'rgb(255,255,255)');return +((Math.max(a,d)+.05)/(Math.min(a,d)+.05)).toFixed(1)};'''
MED = '()=>{' + LUM + r'''const M=(window.__wmm||[])[0],f=document.querySelector('#mundo figure'),w=f.querySelector('.wmm'),r=w&&w.getBoundingClientRect(),q=s=>[...f.querySelectorAll(s)].filter(e=>e.textContent.trim()&&e.getClientRects().length);
const cv=M&&M.map.getCanvas();return{tema:document.documentElement.getAttribute('data-tema'),mapas:document.querySelectorAll('.wmm').length,figs:document.querySelectorAll('.dw-fig-map,.ds-fig-map').length,svg:document.querySelectorAll('img').length&&[...document.querySelectorAll('img')].filter(i=>/mapa[^/]*\.svg/.test(i.src)).length,pronto:!!w&&w.classList.contains('pronto'),erros:window.__wmmErr||[],caixa:r&&[Math.round(r.left),Math.round(r.right),Math.round(r.height)],
pts:M?M.S.cit.length:0,cam:M?M.S.pts.length:-1,naTela:M?M.S.cit.filter(c=>{const cx=M.map.getCenter().lng,p=M.map.project([c.xy[0]+360*Math.round((cx-c.xy[0])/360),c.xy[1]]);return p.x>=0&&p.y>=0&&p.x<=cv.clientWidth&&p.y<=cv.clientHeight}).length:0,linhas:M?M.linhas.length:0,ficha:(f.querySelector('.wmm-f h3')||{}).textContent,larg:[document.documentElement.scrollWidth,document.documentElement.clientWidth],
pior:Math.min(...q('.wmm-f p,.wmm-f h3,.wmm-f .mt,.wmm-f .nv button,.wmm-key span,figcaption').map(k),...[...document.querySelectorAll('#mundo .dw-h2,#mundo .dw-p')].map(k)),chave:q('.wmm-key span').map(e=>e.textContent),cap:q('figcaption').map(e=>e.textContent)}}'''
ruim = []
def ok(c, m): print('ok   ' if c else 'FALHA', m); c or ruim.append(m)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or '/usr/bin/google-chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    def abre(lg, larg, tema, anda=False):
        ctx = b.new_context(viewport={'width': larg, 'height': 900}, color_scheme='light', service_workers='block', reduced_motion='reduce', has_touch=larg < 700); ctx.route('**/*', rota)
        ctx.add_init_script(f"if(!localStorage.getItem('wasTema'))localStorage.setItem('wasTema','{tema}')"); g = ctx.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:160]))
        g.goto(f"{S}{'' if lg == 'pt' else '/' + lg}/aventureiros-e-exploradores/leonardo-papini"); g.wait_for_timeout(800); g.evaluate("document.querySelector('#mundo').scrollIntoView()")
        try: g.wait_for_selector('.wmm.pronto', timeout=90000)
        except Exception as e: print(str(e)[:80])
        t0 = time.time()
        while time.time() - t0 < 90 and not g.evaluate("(()=>{const M=(window.__wmm||[])[0];return !!(M&&M.plano)})()"): g.wait_for_timeout(1000)
        g.wait_for_timeout(9000); m = g.evaluate(MED); m['er'] = er; m['plano_s'] = round(time.time() - t0); g.locator('#mundo').screenshot(path=f'{T}/{lg}-{larg}-{tema}.png')
        if anda and lg == 'pt': g.evaluate("document.querySelector('.wmm-pj [data-p=g]').click()"); g.wait_for_timeout(5000); g.locator('#mundo').screenshot(path=f'{T}/{lg}-{larg}-{tema}-globo.png')
        if anda:  # passa por todas as fichas com o botão Próximo
            v = []
            for _ in range(18):
                v.append(g.evaluate("[document.querySelector('.wmm-f h3').textContent,document.querySelector('.wmm-f p').textContent]")); g.evaluate("document.querySelector('.wmm-f .nv button[data-v=\"1\"]').click()"); g.wait_for_timeout(150)
            m['fichas'] = v; g.evaluate("document.querySelector('.wmm-pj [data-p=p]').click()"); g.wait_for_timeout(1500); g.evaluate("()=>{const M=window.__wmm[0];M.map.jumpTo({center:[-108,70],zoom:2.9})}"); g.wait_for_timeout(6000); g.locator('#mundo').screenshot(path=f'{T}/{lg}-{larg}-{tema}-artico.png')
        ctx.close(); return m
    for larg in (390, 1400):
        for tema in ('claro', 'escuro'):
            m = abre('pt', larg, tema, larg == 1400 and tema == 'claro')
            ok(m['pronto'] and not m['erros'] and not m['er'] and m['mapas'] == m['figs'] == 1 and m['svg'] == 0 and m['pts'] == m['naTela'] == 16 and m['cam'] == 0 and m['linhas'] == 1 and m['tema'] == tema and m['pior'] >= 4.5 and m['larg'][0] <= m['larg'][1] and (larg > 600 or m['caixa'][:2] == [0, larg]), f"{larg} {tema}: " + json.dumps({k: v for k, v in m.items() if k != 'fichas'}, ensure_ascii=False))
            if 'fichas' in m: ok(len({x[0] for x in m['fichas']}) == 17 and not any('…' in x[1] for x in m['fichas']), f"fichas: {[x[0] for x in m['fichas']]}")
    for lg in ('en', 'es', 'fr'):
        m = abre(lg, 1400, 'claro', True); ok(m['pronto'] and not m['er'] and not m['erros'] and m['cam'] == 0 and len({x[0] for x in m['fichas']}) == 17 and not any('…' in x[1] for x in m['fichas']), f"{lg}: {m['chave']} {m['cap']} {[x[0] for x in m['fichas']]}")
    b.close()
print('pedidos sem resposta:', sorted(fora)[:12]); print('TUDO CERTO' if not ruim else f'{len(ruim)} FALHAS')
