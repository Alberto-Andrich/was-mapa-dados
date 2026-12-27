"""python3 -B teste/teste-v145.py [pasta das telas] [pasta com os .js novos] [parte]: páginas montadas aqui com o corpo do CMS (/tmp/w/itens.json, de junta.py) e os scripts reais de v1/.
MapLibre 5.24.0 de verdade (/tmp/ml). Satélite (NASA, EOX) não abre aqui: no lugar vai um ladrilho liso. Nada sai para a rede. Um retrato a cada quadro da página registra se algum desenho apareceu."""
import glob, io, json, mimetypes, os, re, sys, urllib.parse
from PIL import Image
from playwright.sync_api import sync_playwright
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, '..')); import textos_v145 as X
R = '/home/claude/was-mapa-dados/'; W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://was-mirror.webflow.io'; ML = '/tmp/ml/package/dist/'
T = sys.argv[1] if len(sys.argv) > 1 else '/tmp/t/telas'; NOVO = sys.argv[2] if len(sys.argv) > 2 else R + 'v1/mini'; PARTE = sys.argv[3] if len(sys.argv) > 3 else ''; os.makedirs(T, exist_ok=True)
C = X.corpos(); IT = json.load(open('/tmp/w/itens.json')); DEST = {e['slug']: {l: e['L'][l].get('corpo', '') for l in e['L']} for e in IT['destinos'].values()}
EXP = {next((m for m in ('fram', 'beagle', 'kon-tiki') if m in json.dumps(e['L']['pt'])), i): {l: e['L'][l].get('corpo', '') for l in e['L']} for i, e in IT['expedicoes-historicas'].items()}
b_ = io.BytesIO(); Image.open(R + 'v1/leves-h/EbonAtoll-7c0fa3ca-800.webp').convert('RGB').resize((600, 400)).save(b_, 'WEBP'); FOTO = b_.getvalue(); b_ = io.BytesIO(); Image.new('RGB', (256, 256), (92, 104, 78)).save(b_, 'JPEG'); LADR = b_.getvalue()
CSS = open(R + 'ferramentas/livros/teste-pagina/classes.css').read(); ESPERA = open(os.path.join(AQ, '..', 'espera.html')).read()
FIM = ['v1/site/site-registrados-1.0.2.js', 'v1/menu/menu-3.62.js', 'v1/site/wasmapasfr-1.0.0.js', 'v1/site/wasmapatelacheia-1.1.0.js', 'v1/site/wasmapatoque-1.0.12.js']
UM = ('pantanal-fires-2020', 'aeropostale', 'portuguese-navigators', 'inuit', 'cambridge-bay', 'costa-rica')  # reportagens com um desenho só
def corpo(tipo, s, lg):
    if tipo == 'rep': return '<div class="dw-section"><div class="dw-wrap">' + ''.join(f'<h2 class="dw-h2">Mapa {i}</h2><figure class="dw-fig-map"><img loading="lazy" src="https://cdn.prod.website-files.com/x/teste-mapa-{i}.svg" alt="Mapa desenhado {i}" class="dw-img"><figcaption class="dw-cap">Mapa {i}</figcaption></figure>' for i in ((1,) if s in UM else (1, 2))) + '<figure class="dw-fig"><img src="https://cdn.prod.website-files.com/x/nav-cantino-1502-1600.webp" alt="Cantino" class="dw-img"></figure></div></div>'
    return {'exp': C, 'dest': DEST, 'hist': EXP}[tipo].get(s, {}).get(lg, '')
CAM = {'exp': 'explorers', 'dest': 'destinations', 'hist': 'historic-expeditions', 'rep': 'world'}
def pagina(tipo, s, lg, cx):
    antes = f'<script src="{W}v1/site/wasexphistmapas-1.11.0.js"></script><script>(function(){{var M=window.WAS_EXP_MM||{{}},s=location.pathname.replace(/\\/+$/,"").split("/").pop(),c=M[s],f=document.querySelector("figure.dw-fig-map");if(c&&f&&!f.hasAttribute("data-mm"))f.setAttribute("data-mm",JSON.stringify(c))}})();</script>' if tipo == 'hist' and not cx.get('semtab') else ''
    return f'''<!doctype html><html lang="{lg}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{{margin:0}}{CSS}</style><script src="{W}v1/tema/tema-1.1.42.js"></script></head><body><header class="menu-topbar" style="height:69px;background:#000"></header><h1>{s}</h1><div class="w-richtext">{corpo(tipo, s, lg)}</div><footer class="footer-section">Rodapé</footer>{''.join(f'<script src="{W}{e}" defer></script>' for e in FIM)}{ESPERA if cx['espera'] else ''}{antes}<script src="{W}v1/mini/{cx['js']}.js" defer onerror="window.wasSemMapa&&wasSemMapa()"></script></body></html>'''
def rotas(ctx, cx):
    def rota(r):
        u = urllib.parse.unquote(r.request.url.split('?')[0]); h = {'access-control-allow-origin': '*'}; arq = lambda f: r.fulfill(body=open(f, 'rb').read(), content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream', headers=h)
        if u.startswith(S):
            p = u[len(S):].strip('/').split('/'); lg = p[0] if p[0] in ('en', 'es', 'fr') else 'pt'; return r.fulfill(body=pagina(cx['tipo'], p[-1], lg, cx), content_type='text/html; charset=utf-8')
        if 'npm/maplibre-gl@' in u: return r.abort() if cx['modo'] == 'semml' else arq(ML + os.path.basename(u))
        if re.search(r'mapa[^/]*\.svg', u): cx['svg'].append(u.split('/')[-1]); return r.fulfill(body='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 600"><rect width="900" height="600" fill="#f0f"/></svg>', content_type='image/svg+xml', headers=h)
        c = u[len(W):] if u.startswith(W) else 'v1/' + u.split('/v1/', 1)[1] if 'cdn.jsdelivr.net/gh/Alberto-Andrich/was-mapa-dados' in u else ''
        if c.startswith('v1/mini/') and cx['js'] in c:
            if cx['modo'] == 'semjs': return r.abort()
            f = f"{NOVO}/{cx['js']}.js"; return arq(f if os.path.isfile(f) else R + c)
        if c.startswith(('foto/', 'v1/leves')) or ('website-files' in u and not u.endswith('.json')): return r.fulfill(body=FOTO, content_type='image/webp', headers=h)
        if c and os.path.isfile(R + c): return arq(R + c)
        k = re.search(r'website-files.*/[0-9a-f]{24}_(mapa-[a-z0-9-]+?)-v\d+\.json$', u)  # aventureiros: as camadas ainda vêm do Webflow, que não abre aqui; vale a cópia do Worker
        if k: g = sorted(glob.glob(R + 'v1/mapa-aventura/' + k[1] + '-v*.json')); return arq(g[-1])
        if 'gibs.earthdata' in u or 'maps.eox' in u: return r.fulfill(body=LADR, content_type='image/jpeg', headers=h)  # ladrilho liso no lugar do satélite
        cx['fora'].add(u.split('/')[2]); r.abort()
    ctx.route('**/*', rota)
LUM = r'''const lum=s=>{const m=s.match(/[\d.]+/g).map(Number).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*m[0]+.7152*m[1]+.0722*m[2]};const k=e=>{let b=e;while(b&&/rgba\(0, 0, 0, 0\)|transparent/.test(getComputedStyle(b).backgroundColor))b=b.parentElement;const a=lum(getComputedStyle(e).color),d=lum(b?getComputedStyle(b).backgroundColor:'rgb(255,255,255)');return +((Math.max(a,d)+.05)/(Math.min(a,d)+.05)).toFixed(1)};'''
MED = '()=>{' + LUM + r'''const vis=e=>e&&e.getClientRects().length>0&&getComputedStyle(e).visibility!=='hidden';const Ms=window.__wmm||[],M=Ms[0],w=document.querySelector('.wmm'),r=w&&w.getBoundingClientRect(),f=M?M.fig:document.querySelector('.wmm-falha')||document.querySelector('figure.dw-fig-map,figure.ds-fig-map'),q=s=>[...f.querySelectorAll(s)].filter(e=>e.textContent.trim()&&vis(e));const cv=M&&M.map&&M.map.getCanvas();
const hist=[...document.querySelectorAll('figure img')].filter(i=>/cantino|rondon-roosevelt-mapa-1914|modis|champlain-carte|Cantino|Juan_de_la_Cosa/.test(i.src));
const inf=[...document.querySelectorAll('img[src*="info-etapas"]')];
return{info:[inf.length,inf.filter(vis).length],tema:document.documentElement.getAttribute('data-tema'),mapas:document.querySelectorAll('.wmm').length,pronto:!!w&&w.classList.contains('pronto'),erros:window.__wmmErr||[],viuDesenho:window.__viu||0,cores:M&&M.linhas?M.linhas.length:0,cam:M&&M.S?M.S.pts.length:-1,pts:M&&M.S.cit?M.S.cit.length:0,plano:M&&!!M.plano,naTela:M&&M.S.cit?M.S.cit.filter(c=>{if(Math.abs(c.xy[1])>89) return true;const cx=M.map.getCenter().lng,p=M.map.project([c.xy[0]+360*Math.round((cx-c.xy[0])/360),c.xy[1]]);return p.x>=0&&p.y>=0&&p.x<=cv.clientWidth&&p.y<=cv.clientHeight}).length:0,
ficha:q('.wmm-f h3').map(e=>e.textContent)[0],tx:q('.wmm-f p').map(e=>e.textContent)[0],mt:q('.wmm-f .mt').map(e=>e.textContent)[0],caixa:r&&[Math.round(r.left),Math.round(r.right),Math.round(r.height)],aviso:q('.wmm-nao').map(e=>[e.querySelector('p').textContent,e.querySelector('a').textContent,e.querySelector('a').getAttribute('href')]),avisoAlt:(document.querySelector('.wmm-nao')||{offsetHeight:0}).offsetHeight,faixa:document.querySelectorAll('.wmm-fw').length,hist:[hist.length,hist.filter(vis).length],larg:[document.documentElement.scrollWidth,document.documentElement.clientWidth],p:[...document.querySelectorAll('.dw-p')].filter(vis).slice(-1).map(e=>{const a=e.getBoundingClientRect();return[Math.round(a.left),Math.round(a.right)]})[0],
pior:Math.min(99,...q('.wmm-f p,.wmm-f h3,.wmm-f .mt,.wmm-f .nv button,.wmm-key span,figcaption,.wmm-nao p,.wmm-nao a').map(k)),chave:q('.wmm-key span').map(e=>e.textContent),cap:q('figcaption').map(e=>e.textContent),vs:q('.wmm-vs button').map(e=>e.textContent)}}'''
# conta só quadro com o desenho já carregado: no 1º quadro da página, antes de o rodapé ser lido, o lugar dele existe por um instante, vazio (a imagem nem é pedida; ver 'svg')
VIU = r'''(()=>{const D=/mapa[^/]*\.svg|-mapa-(pt|en|es|fr)-1600\.webp/;const t=()=>{for(const i of document.querySelectorAll('figure img')){if(D.test(i.src)&&i.complete&&i.naturalWidth>0&&i.getClientRects().length&&getComputedStyle(i).visibility!=='hidden'){window.__viu=(window.__viu||0)+1;window.__viuq=i.src.split('/').pop()}}requestAnimationFrame(t)};requestAnimationFrame(t)})()'''
ruim = []
def ok(c, m): print('ok   ' if c else 'FALHA', m, flush=True); c or ruim.append(m)
class Nav:
    def __init__(s, pw): s.b = pw.chromium.launch(executable_path=os.environ.get('CHROME') or '/usr/bin/google-chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    def abre(s, slug, lg='pt', larg=1400, tema='claro', modo='', js='mini-mapa-v145', tipo='exp', espera=True, tela='', faz=None, semtab=False):
        cx = dict(tipo=tipo, modo=modo, js=js, espera=espera, svg=[], fora=set(), semtab=semtab); ctx = s.b.new_context(viewport={'width': larg, 'height': 900}, color_scheme='light', service_workers='block', reduced_motion='reduce', has_touch=larg < 700); rotas(ctx, cx)
        ctx.add_init_script(f"if(!localStorage.getItem('wasTema'))localStorage.setItem('wasTema','{tema}')"); ctx.add_init_script(VIU)
        if modo == 'semgl': ctx.add_init_script("const g0=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t){return /webgl/.test(t)?null:g0.apply(this,arguments)}")
        g = ctx.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:160])); g.goto(f"{S}{'' if lg == 'pt' else '/' + lg}/{CAM[tipo]}/{slug}"); g.wait_for_timeout(500)
        g.evaluate("([...document.querySelectorAll('figure.dw-fig-map,figure.ds-fig-map')].find(f=>getComputedStyle(f).display!=='none')||document.body).scrollIntoView({block:'center'})")
        if modo: g.wait_for_timeout(2500)
        else:
            try: g.wait_for_selector('.wmm.pronto', timeout=90000); g.wait_for_function("()=>{const M=(window.__wmm||[])[0];return M&&M.map.loaded()&&!M.map.isMoving()&&M.f&&!M.f.hidden&&(!M.S.cfg.pl||M.plano)}", timeout=60000); g.wait_for_timeout(1800)
            except Exception as e: er.append('espera: ' + str(e)[:80])
        g.evaluate("(document.querySelector('.wmm')||document.querySelector('.wmm-falha')||document.body).scrollIntoView({block:'center'})"); g.wait_for_timeout(300)
        m = g.evaluate(MED); m.update(er=er, svg=cx['svg'], fora=sorted(cx['fora']))
        if tela: g.screenshot(path=f'{T}/{tela}.png')
        if faz: m['faz'] = faz(g)
        ctx.close(); return m
def fichas(g):
    v = []
    for _ in range(45):
        x = g.evaluate("[document.querySelector('.wmm-f h3').textContent,(document.querySelector('.wmm-f p')||{}).textContent||'',(document.querySelector('.wmm-f .mt')||{}).textContent||'',document.querySelector('.wmm-f .nv span').textContent]")
        if x in v: break
        v.append(x); g.evaluate("document.querySelector('.wmm-f .nv button[data-v=\"1\"]').click()"); g.wait_for_timeout(120)
    return v
# ---------- os testes ----------
def certo(m, n, larg, tema, livre=False): return m['pronto'] and not m['erros'] and not m['er'] and m['mapas'] == 1 and m['viuDesenho'] == 0 and not m['svg'] and m['cam'] == 0 and m['pts'] == n and (m['naTela'] == (57 if n == 61 else n) or livre) and m['tema'] == tema and m['pior'] >= 4.5 and m['larg'][0] <= m['larg'][1] and not m['aviso'] and (larg > 600 or m['caixa'][:2] == [0, larg])
def falhou(m, tema): return m['mapas'] == 0 and len(m['aviso']) == 1 and '/world/adventure-map' in m['aviso'][0][2] and m['viuDesenho'] == 0 and not m['svg'] and not m['er'] and m['faixa'] == 0 and m['pior'] >= 4.5 and m['tema'] == tema and not m['cap'] and m['larg'][0] <= m['larg'][1]
RES = lambda m: json.dumps({k: m[k] for k in ('info', 'viuDesenho', 'svg', 'mapas', 'pts', 'naTela', 'cam', 'plano', 'ficha', 'caixa', 'p', 'pior', 'faixa', 'aviso', 'avisoAlt', 'hist', 'erros', 'er')}, ensure_ascii=False)
if __name__ == '__main__':
    s = open(NOVO + '/mini-mapa-v145.js', encoding='utf8').read(); CFG = json.JSONDecoder().raw_decode(s[s.index('const CFG=') + 10:])[0]; NP = lambda x: len((CFG[x][0] if isinstance(CFG[x], list) else CFG[x])['pts'])
    LOTE = ['alonso-de-hojeda', 'odoric-of-pordenone', 'ootah-egingwah-seegloo-ooqueah', 'ida-pfeiffer']; ANTES = ['ernest-shackleton', 'marie-tharp']
    with sync_playwright() as pw:
        n = Nav(pw)
        if PARTE in ('', '1'):
            for e in LOTE + ['richard-burton', 'flavio-leao'] + ANTES + ['candido-rondon']:
                for larg in (390, 1400):
                    for tema in ('claro', 'escuro'):
                        m = n.abre(e, larg=larg, tema=tema, tela=f'{e}-{larg}-{tema}'); ok(certo(m, NP(e), larg, tema, livre=e in ANTES or e == 'ida-pfeiffer' and larg < 600) and (e != 'candido-rondon' or m['hist'][0] == m['hist'][1] >= 1) and (e != 'flavio-leao' or m['info'] == [1, 0]), f'{e} {larg} {tema} abre: {RES(m)}')
                        f = n.abre(e, larg=larg, tema=tema, modo='semml', tela=f'{e}-{larg}-{tema}-falha'); ok(falhou(f, tema) and (e != 'candido-rondon' or f['hist'][0] == f['hist'][1] >= 1) and (e != 'flavio-leao' or f['info'] == [1, 1]), f'{e} {larg} {tema} sem MapLibre: {RES(f)}')
        if PARTE in ('', '2'):
            for e in ('alonso-de-hojeda', 'candido-rondon', 'daniel-janzen'):
                for modo in ('semgl', 'semjs'):
                    for lg in ('pt', 'en', 'es', 'fr'): tm = 'escuro' if lg in ('en', 'fr') else 'claro'; m = n.abre(e, lg, 390, tm, modo); ok(falhou(m, tm) and m['aviso'][0][2] == ('' if lg == 'pt' else '/' + lg) + '/world/adventure-map' and m['hist'][0] == m['hist'][1], f'{e} {lg} {modo}: {RES(m)}')
            m = n.abre('candido-rondon', modo='semgl', espera=False); print('sem a linha de espera, quadros em que o desenho apareceu:', m['viuDesenho'], m['svg'])
            for e in ('samuel-de-champlain', 'villas-boas-brothers', 'duarte-pacheco-pereira', 'alonso-de-hojeda'): m = n.abre(e); ok(m['hist'][0] == m['hist'][1] >= 1 and m['pronto'] and m['viuDesenho'] == 0, f'mapa histórico à vista: {e} {m["hist"]}')
        if PARTE in ('', '3'):
            for lg in ('en', 'es', 'fr'):
                for e in LOTE + ['richard-burton', 'flavio-leao', 'ernest-shackleton']: m = n.abre(e, lg, faz=fichas, tela=f'{e}-{lg}'); ok(certo(m, NP(e), 1400, 'claro', livre=e in ANTES), f"{e} {lg}: {m['chave']} {m['cap']} {m['vs']} {len(m['faz'])} fichas; cortadas: {[x[0] for x in m['faz'] if '…' in x[1]]} {RES(m)}")
        if PARTE in ('', '4'):
            for sl in ('polar-route', 'pantanal-fires-2020'):
                for modo in ('', 'semml'): m = n.abre(sl, larg=390, modo=modo, js='mini-mapa-reportagens-v7', tipo='rep', tela=f'rep-{sl}-{modo}'); ok((m['pronto'] if not modo else falhou({**m, 'svg': []}, 'claro')) and m['mapas'] == (0 if modo else 1) and not m['er'] and m['hist'][0] == m['hist'][1] >= 1 and m['viuDesenho'] == 0, f'reportagem {sl} {modo or "abre"}: {RES(m)}')
            for sl in ('aconcagua', 'kilimanjaro-national-park', 'mammoth-cave'):
                for modo in ('', 'semml'): m = n.abre(sl, modo=modo, js='mini-mapa-destinos-v89', tipo='dest', tela=f'dest-{sl}-{modo}'); v = n.abre(sl, modo=modo, js='mini-mapa-destinos-v88', tipo='dest', espera=False); ok(m['mapas'] == (0 if modo else 1) and m['viuDesenho'] == 0 and not m['er'] and m['hist'][0] == m['hist'][1], f'destino {sl} {modo or "abre"}: {RES(m)} | na v88, em português, o desenho apareceu em {v["viuDesenho"]} quadros')
            HS = {'fram-expedition': 'fram', 'beagle-voyage': 'beagle', 'kon-tiki': 'kon-tiki'}
            for sl, ch in HS.items():
                EXP[sl] = EXP.get(ch) or {}
                if not EXP[sl]: print('sem corpo', sl); continue
                for modo, st, lg in (('', False, 'pt'), ('', True, 'fr'), ('semml', True, 'en')): m = n.abre(sl, lg, modo=modo, tipo='hist', js='mini-mapa-expedicoes-v1', semtab=st, tela=f'hist-{sl}-{modo}-{lg}'); ok(m['mapas'] == (0 if modo else 1) and m['viuDesenho'] == 0 and not m['er'], f'expedição histórica {sl} {lg} {modo or "abre"} {"sem" if st else "com"} wasexphistmapas: {m["mt"]} {RES(m)}')
        if PARTE in ('', '6', '61', '62'):  # aventureiros-v6: todos os que têm desenho, e o ponto do Waldemar e o do Aconcágua
            AV = {e['slug']: {l: ''.join(v for v in e['L'][l].values() if 'dw-fig-map' in v) for l in e['L']} for e in IT['aventureiros'].values()}; C.update({k: v for k, v in AV.items() if v.get('pt')}); CAM['exp'] = 'aventureiros-e-exploradores'
            for i, e in enumerate(('al-andrich', 'alexandre-socci', 'beto-pandiani', 'guilherme-kodja', 'igor-bely', 'karina-oliani', 'leonardo-papini', 'roy-rudnick-e-michelle-weiss', 'valter-patrial', 'waldemar-niclevicz')):
                if '2' in PARTE[1:] and i < 5 or '1' in PARTE[1:] and i > 4 or e not in C: continue
                for modo in ('', 'semml'): lg = ('pt', 'en', 'es', 'fr')[i % 4]; larg = (1400, 390)[i % 2]; tm = ('claro', 'escuro')[i // 2 % 2]; m = n.abre(e, lg, larg, tm, modo, js='mini-mapa-aventureiros-v6', tela=f'av-{e}-{modo}'); ok((m['pronto'] and m['mapas'] == 1 and not m['aviso'] if not modo else falhou(m, tm)) and m['viuDesenho'] == 0 and not m['er'] and not m['erros'] and m['pior'] >= 4.5, f'aventureiro {e} {lg} {larg} {tm} {modo or "abre"}: {RES(m)}')
        if PARTE in ('', '7'):  # as 16 reportagens e as 37 expedições históricas (corpo de outra expedição, sem data-mm: o mapa vem da tabela); os botões de vista de Flávio Leão
            D = lambda f: json.JSONDecoder().raw_decode((q := open(f'{NOVO}/{f}.js', encoding='utf8').read())[q.index('const CFG=') + 10:])[0]; base = next(v for v in EXP.values() if 'dw-fig-map' in v.get('pt', '') and 'data-mm' not in v['pt']); L7 = [('rep', x, 'mini-mapa-reportagens-v7') for x in D('mini-mapa-reportagens-v7')] + [('hist', x, 'mini-mapa-expedicoes-v1') for x in D('mini-mapa-expedicoes-v1')]
            for i, (tp, e, js) in enumerate(L7):
                if tp == 'hist': EXP[e] = base
                lg = ('pt', 'en', 'es', 'fr')[i % 4]; larg = (1400, 390)[i // 2 % 2]; tm = ('claro', 'escuro')[i % 2]; m = n.abre(e, lg, larg, tm, js=js, tipo=tp, semtab=True, tela=f'{tp}-{e}'); ok(m['pronto'] and m['mapas'] == 1 and m['viuDesenho'] == 0 and not m['er'] and not m['erros'] and m['pior'] >= 4.5 and m['larg'][0] <= m['larg'][1] and (tp == 'hist' or m['hist'][0] == m['hist'][1]), f'{tp} {e} {lg} {larg} {tm}: {RES(m)}')
            def vistas(g):
                o = []
                for i in (1, 2, 0):
                    q = f'.wmm-vs button[data-i="{i}"]'; g.evaluate("q=>document.querySelector(q).scrollIntoView({block:'center',inline:'center'})", q); g.wait_for_timeout(300); c = g.locator(q).bounding_box(); x, y = c['x'] + c['width'] / 2, c['y'] + c['height'] / 2; g.touchscreen.tap(x, y) if g.viewport_size['width'] < 700 else g.mouse.click(x, y); g.wait_for_timeout(2500); o.append(g.evaluate("document.querySelector('.wmm-f h3').textContent.replace(/\u00a0/g,' ').match(/^[0-9–]+/)[0]"))
                return o
            for lg, larg, tm in (('pt', 1400, 'claro'), ('en', 1400, 'escuro'), ('es', 390, 'claro'), ('fr', 390, 'escuro')): m = n.abre('flavio-leao', lg, larg, tm, faz=vistas); ok(certo(m, NP('flavio-leao'), larg, tm) and m['faz'] == ['2011–2012', '1995', '2000'], f"flavio-leao {lg} {larg} {tm}, botões de vista: {m['faz']}")
        if PARTE in ('', '5'):  # os 23, um retrato cada
            for i, e in enumerate(X.T): lg = ('pt', 'en', 'es', 'fr')[i % 4]; larg = (1400, 390)[i // 2 % 2]; tm = ('claro', 'escuro')[i % 2]; m = n.abre(e, lg, larg, tm, tela=f'lote-{e}'); ok(certo(m, NP(e), larg, tm), f'{e} {lg} {larg} {tm}: {RES(m)}')
        n.b.close()
    print('TUDO CERTO' if not ruim else f'{len(ruim)} FALHAS')
