"""Página local dos três guias, sem rede: corpo do JSON + tema do site (v1/tema) + CSS de base IMITADO (as classes dw- e ds- vivem no Webflow e não há cópia no repositório; cores de backup-webflow/tema-claro-2026-12-13/estilos-cores.md).
Uso, na raiz: python3 -B ferramentas/destinos/fauna-2026-12-29/teste/tela.py <pasta das telas> [pt,en,es,fr]"""
import glob, json, mimetypes, os, sys
from urllib.parse import unquote
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; R = os.path.abspath(A + '../../..') + '/'; T = sys.argv[1]; os.makedirs(T, exist_ok=True)
LG = (sys.argv[2] if len(sys.argv) > 2 else 'pt').split(','); W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; S = 'https://www.exemplo.test'
LOC = {'64deae2f4b5dc28b318084c2': 'pt', '6b084c5316d65d07bf2c66dc': 'en', '6b084c5316d65d07bf2c66dd': 'es', '6b0db0cbbd280a2da6c9d11f': 'fr'}
FI = {r['t'][5:].replace(' ', '_'): r['k'] for r in json.load(open(A + 'fichas-commons.json'))}
TEMA = sorted(glob.glob(R + 'v1/tema/tema-1.1.*.js'), key=lambda p: int(p.split('.')[-2]))[-1]
CSS = '''*{box-sizing:border-box}body{margin:0;background:#000;color:#fff;font-family:Lato,Arial,sans-serif}.dw-section{background:#000}.ds-sec-alt{background:#06080b}.dw-section,.ds-sec-alt{padding:56px 0}
.dw-wrap{max-width:1240px;margin:0 auto;padding:0 20px}.dw-h2{font-size:32px;line-height:1.2;color:#fff;border-left:4px solid #b90000;padding-left:14px;margin:0 0 22px}.dw-lead{font-size:23px;line-height:1.5;color:#fff}.dw-kicker{color:#9aa3ad;font-size:13px;letter-spacing:1px}
.dw-p,.ds-list{font-size:18px;line-height:1.65;color:#e6e6e6}.ds-list{color:#d0d0d0}.ds-list li{margin-bottom:12px}.dw-cap,.dw-small{color:#9aa3ad;font-size:14px;line-height:1.5}.ds-more{color:#fff}.ds-card{display:block;background:#11161d;border-top:3px solid #b90000;padding:20px;color:inherit;text-decoration:none}.ds-meta{color:#9aa3ad;font-size:13px}.dw-link{color:#64aaff}figure{margin:0 0 24px}.ds-hero-img{display:block;width:100%;height:560px;object-fit:cover}
.dw-grid2{display:grid;grid-template-columns:2fr 1fr;gap:32px}.dw-facts,.dw-stat,.dw-card{background:#11161d;border-top:3px solid #b90000;padding:20px}.dw-fact-l{color:#9aa3ad;font-size:13px}.dw-fact-v{color:#fff;margin-bottom:12px}.dw-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:24px 0}.dw-stat-n{font-size:30px;color:#fff}.dw-stat-t{color:#b5b5b5}
.dw-nav{display:flex;flex-wrap:wrap;gap:8px}.dw-nav-a{color:#fff;border:1px solid #444;padding:10px 14px;text-decoration:none}.dw-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}.dw-card{display:block;color:inherit;text-decoration:none}.dw-card-h{color:#fff;font-size:20px;margin:6px 0}.dw-card-p{color:#d0d0d0;line-height:1.55}
.ds-months{display:grid;grid-template-columns:repeat(12,1fr);gap:4px}.ds-months>div{background:#11161d;border-top:3px solid #444;padding:10px 2px;text-align:center;font-size:14px}.ds-m-hi{color:#fff}.dw-img{max-width:100%;max-height:320px}.dw-btn{display:inline-block;background:#b90000;color:#fff;padding:12px 18px;margin:8px 8px 0 0;text-decoration:none}.dw-tl{border-left:2px solid #b90000;padding-left:18px}.dw-tl-y{color:#ef5a48;font-weight:700}.dw-tl-t{color:#e6e6e6;margin-bottom:12px}
@media(max-width:767px){.dw-grid2{grid-template-columns:1fr}.dw-stats{grid-template-columns:1fr 1fr}.ds-months{grid-template-columns:repeat(6,1fr)}}'''
MEDE = '''()=>{const L=c=>{const a=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*a[0]+.7152*a[1]+.0722*a[2]},K=s=>{const m=s.match(/[\\d.]+/g).map(Number);return m.length<4?[...m,1]:m},F=e=>{while(e){const c=K(getComputedStyle(e).backgroundColor);if(c[3]>.95)return c.slice(0,3);e=e.parentElement}return [255,255,255]};
const o={min:99,onde:'',lado:document.documentElement.scrollWidth-innerWidth,quebradas:[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src.split('/').pop())};for(const e of document.querySelectorAll('section *')){if(![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())||!e.getClientRects().length||['STYLE','SCRIPT'].includes(e.tagName))continue;const a=L(K(getComputedStyle(e).color).slice(0,3)),b=L(F(e)),k=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);if(k<o.min){o.min=+k.toFixed(2);o.onde=e.className+' | '+e.textContent.slice(0,40)}}
o.fora=[...document.querySelectorAll('section *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).length;return o}'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get('CHROME') or '/usr/bin/google-chrome', args=['--no-sandbox'])
    for s in ('porto-jofre-jaguars', 'gombe-chimpanzees', 'andasibe-indri-lemurs'):
        for i in json.load(open(A + s + '.json', encoding='utf8'))['itens']:
            l = LOC[i['cmsLocaleId']]
            if l not in LG: continue
            h = f'<!doctype html><html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style><script src="{W}v1/tema/{os.path.basename(TEMA)}"></script></head><body><h1 style="padding:20px">{i["fieldData"]["name"]}</h1>{i["fieldData"]["corpo"]}</body></html>'
            for w in (390, 1280):
                for tema in ('claro', 'escuro'):
                    c = b.new_context(viewport={'width': w, 'height': 900}); c.add_init_script(f"localStorage.setItem('wasTema','{tema}')"); g = c.new_page(); er = []; sub = []; g.on('pageerror', lambda e: er.append(str(e)[:120]))
                    def rota(r):
                        u = unquote(r.request.url.split('?')[0])
                        if u.startswith(S): return r.fulfill(body=h, content_type='text/html; charset=utf-8')
                        f = R + u[len(W):] if u.startswith(W) else ''
                        if f and os.path.isfile(f): return r.fulfill(path=f, content_type=mimetypes.guess_type(f)[0] or 'image/webp', headers={'access-control-allow-origin': '*'})
                        if f and 'leves-h' in f: sub.append(os.path.basename(f))
                        r.abort()
                    g.route('**/*', rota); g.goto(f'{S}{"" if l == "pt" else "/" + l}/destinations/{s}')
                    g.evaluate("()=>document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(1200); g.evaluate("()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))"); g.wait_for_timeout(300); m = g.evaluate(MEDE); z = f'{T}/{s}-{l}-{w}-{tema}'
                    g.locator('.ds-hero').screenshot(path=z + '-capa.png'); g.locator('#galeria').screenshot(path=z + '-galeria.png'); g.screenshot(path=z + '-inteira.png', full_page=True)
                    print(s, l, w, tema, g.evaluate("()=>document.documentElement.getAttribute('data-tema')"), '| contraste', m['min'], m['onde'], '| lado', m['lado'], '| fora', m['fora'], '| quebradas', m['quebradas'], '| faltam', len(set(sub)), '| erros', er, flush=True); c.close()
    b.close()
