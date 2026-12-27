"""python3 -B ferramentas/exploradores/weyprecht-2026-12-27/teste.py <pasta das telas>
Página montada aqui com o corpo da fila (saida/), o tema e os scripts reais de v1/, 4 línguas, 1440 e 390, claro e escuro. Nada sai para a rede: MapLibre 5.24.0 de /tmp/ml; satélite e fotos são ladrilhos lisos."""
import io, json, mimetypes, os, re, sys, urllib.parse
from PIL import Image
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..') + '/'; TELAS = sys.argv[1]; LG = ('pt', 'en', 'es', 'fr')
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://was-mirror.webflow.io'; ML = '/tmp/ml/package/dist/'; os.makedirs(TELAS, exist_ok=True)
CORPO = dict(zip(LG, [i['fieldData']['corpo'] for i in json.load(open(A + '/saida/exploradores-weyprecht-1.json', encoding='utf-8'))['itens']]))
def img(cor, fmt): b = io.BytesIO(); Image.new('RGB', (256, 256), cor).save(b, fmt); return b.getvalue()
LADR, FOTO = img((74, 92, 104), 'JPEG'), img((120, 130, 140), 'WEBP')
CSS = open(R + 'ferramentas/livros/teste-pagina/classes.css').read(); ESPERA = open(R + 'ferramentas/mapas-desenhados-2026-12-26/espera.html').read()
FIM = ['v1/site/site-registrados-1.0.2.js', 'v1/site/wasmapatelacheia-1.1.0.js', 'v1/site/wasmapatoque-1.0.12.js']; FORA = set()
def pagina(lg): return f'<!doctype html><html lang="{lg}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Karl Weyprecht"><style>body{{margin:0}}{CSS}</style><script src="{W}v1/tema/tema-1.1.42.js"></script></head><body><header class="menu-topbar" style="height:69px;background:#000"></header><div class="w-richtext">{CORPO[lg]}</div>{"".join(f"""<script src="{W}{e}" defer></script>""" for e in FIM)}{ESPERA}<script src="{W}v1/mini/mini-mapa-v147.js" defer></script></body></html>'
def rota(r):
    u = urllib.parse.unquote(r.request.url.split('?')[0]); h = {'access-control-allow-origin': '*'}; arq = lambda f: r.fulfill(body=open(f, 'rb').read(), content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream', headers=h)
    if u.startswith(S): p = u[len(S):].strip('/').split('/'); return r.fulfill(body=pagina(p[0] if p[0] in LG else 'pt'), content_type='text/html; charset=utf-8')
    if 'npm/maplibre-gl@' in u: return arq(ML + os.path.basename(u))
    if u.endswith('mini-mapa-v147.js'): return arq(R + 'v1/mini/mini-mapa-v147.js')
    c = u[len(W):] if u.startswith(W) else 'v1/' + u.split('/v1/', 1)[1] if 'was-mapa-dados@' in u else ''
    if re.search(r'mapa[^/]*[.]svg', u): return arq(A + '/mapas/' + os.path.basename(u))
    if c and os.path.isfile(R + c): return arq(R + c)
    if 'gibs.earthdata' in u or 'maps.eox' in u: return r.fulfill(body=LADR, content_type='image/jpeg', headers=h)
    if 'website-files' in u and not u.endswith('.json') or c.startswith(('foto/', 'v1/leves')): return r.fulfill(body=FOTO, content_type='image/webp', headers=h)
    FORA.add(u.split('/')[2] + ' ' + c); r.abort()
ESTADO = r'''()=>{const M=window.__wmm[0],cv=M.map.getCanvas(),w=cv.clientWidth,h=cv.clientHeight,q=s=>[...M.fig.querySelectorAll(s)].map(e=>e.textContent.trim());
const P=p=>{const a=M.map.project(p);return[Math.round(a.x),Math.round(a.y)]},cs=[...M.S.cfg.pts.map(p=>[p[0],p[1]]),...M.linhas.flatMap(l=>l.geometry.coordinates)].map(P);
const xs=cs.map(p=>p[0]),ys=cs.map(p=>p[1]);
const lum=s=>{const m=s.match(/[\d.]+/g).map(Number).slice(0,3).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*m[0]+.7152*m[1]+.0722*m[2]},fundo=e=>{let b=e;while(b&&/rgba\(0, 0, 0, 0\)|transparent/.test(getComputedStyle(b).backgroundColor))b=b.parentElement;return b?getComputedStyle(b).backgroundColor:'rgb(255,255,255)'},ct=(a,b)=>{a=lum(a);b=lum(b);return +((Math.max(a,b)+.05)/(Math.min(a,b)+.05)).toFixed(1)};
return{tema:document.documentElement.getAttribute('data-tema'),tela:[w,h],rota:[Math.min(...xs),Math.max(...xs),Math.min(...ys),Math.max(...ys)],cabe:Math.min(...xs)>=0&&Math.max(...xs)<=w&&Math.min(...ys)>=0&&Math.max(...ys)<=h,zoom:+M.map.getZoom().toFixed(2),ficha:q('.wmm-f h3')[0],nomes:[...new Set(M.map.queryRenderedFeatures({layers:['ct-n','mk-eu','mk-n'].filter(l=>M.map.getLayer(l))}).map(f=>f.properties.n))],
camada:M.S.pts.filter(p=>!p.eu).filter(p=>{const a=P(p.xy);return a[0]>0&&a[1]>0&&a[0]<w&&a[1]<h}).map(p=>p.d.n),chave:q('.wmm-key span'),cap:q('figcaption'),sr:q('.wmm-sr'),erros:window.__wmmErr||[],larg:[document.documentElement.scrollWidth,document.documentElement.clientWidth],
contraste:Math.min(...[...M.fig.querySelectorAll('.wmm-key span,figcaption,.wmm-f p,.wmm-f h3,.wmm-f .nv button,.wmm-vs button')].filter(e=>e.textContent.trim()).map(e=>ct(getComputedStyle(e).color,fundo(e)))),fundoChave:fundo(M.fig.querySelector('.wmm-key'))}}'''
def vai(g, n): g.evaluate("n=>document.querySelectorAll('.wmm-vs button')[n].click()", n); g.wait_for_timeout(2500)
if __name__ == '__main__':
    ruim = 0
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for lg in (os.environ.get('LINGUAS') or 'pt en es fr').split():
            for larg in (1440, 390):
                for tema in ('claro', 'escuro'):
                    x = b.new_context(viewport={'width': larg, 'height': 900 if larg > 600 else 844}, reduced_motion='reduce', has_touch=larg < 600, service_workers='block'); x.route('**/*', rota); x.add_init_script(f"localStorage.setItem('wasTema','{tema}')"); g = x.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:200])); n = f'{lg}-{larg}-{tema}'
                    g.goto(f"{S}{'' if lg == 'pt' else '/' + lg}/explorers/karl-weyprecht"); g.evaluate("document.querySelector('figure.dw-fig-map').scrollIntoView({block:'center'})"); g.wait_for_selector('.wmm.pronto', timeout=90000); g.wait_for_timeout(3500)
                    g.evaluate("document.querySelector('.wmm').scrollIntoView({block:'center'})"); g.wait_for_timeout(300); m = g.evaluate(ESTADO); g.locator('figure.dw-fig-map').screenshot(path=f'{TELAS}/{n}-1.png')
                    vs = []
                    for k in range(3): vai(g, k); e = g.evaluate(ESTADO); vs.append([k, e['zoom'], e['cabe'], e['nomes']]); g.locator('.wmm').screenshot(path=f'{TELAS}/{n}-v{k}.png')
                    fr_ = g.evaluate("""()=>{const v=[];const M=window.__wmm[0];return M.S.cit.length+' pontos, '+M.linhas.length+' linhas'}""")
                    if os.environ.get('PAGINA') and lg in ('pt', 'fr'): g.evaluate("document.querySelector('.wmm').style.display='none'"); g.screenshot(path=f'{TELAS}/{n}-pagina.png', full_page=True)
                    ok = m['cabe'] and m['tema'] == tema and not er and not m['erros'] and m['contraste'] >= 4.5 and m['larg'][0] <= m['larg'][1]; ruim += not ok
                    print('ok   ' if ok else 'FALHA', n, fr_, json.dumps({k: m[k] for k in ('tela', 'rota', 'cabe', 'zoom', 'ficha', 'nomes', 'chave', 'erros', 'contraste', 'larg')} | {'er': er, 'vs': vs}, ensure_ascii=False), flush=True); x.close()
        b.close()
    print('fora da rede:', sorted(FORA)); print('TUDO CERTO' if not ruim else f'{ruim} FALHAS')
