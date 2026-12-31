# teste no Chrome: 10 páginas x 4 línguas x 2 temas x 3 larguras, com os scripts reais de v1/ (o Worker é simulado com os arquivos do repositório)
# uso: python3 teste.py <versao> <pasta das capturas> [so estas paginas, com virgula]
import sys, os, json, mimetypes
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
RA = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../..'); V, SAI = sys.argv[1:3]; SO = sys.argv[3].split(',') if len(sys.argv) > 3 else None
os.makedirs(SAI, exist_ok=True); W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; SITE = 'https://www.worldadventuresociety.org'
PG = {'emergency-numbers': ('Resgate e emergência', ['emergencia/emergencia-1.0.4']), 'travel-health': ('Saúde do viajante', ['saude/saude-1.0.8']), 'trip-plan': ('Se eu não voltar', ['plano/plano-1.0.2']), 'packing-lists': ('Listas de equipamento', ['listas/listas-1.0.0']), 'when-to-go': ('Para onde ir em cada mês', ['quando/quando-1.0.1']), 'adventure-calendar': ('Calendário da aventura 2027', ['calendario/calendario-1.0.0']), 'adventure-calculators': ('Calculadoras de aventura', ['calculadoras/calculadoras-1.0.1']), 'travel-requirements': ('Antes de embarcar', ['mini/mini-mapa-v133', 'burocracia/burocracia-1.0.28']), 'alerts': ('Alerta WAS', ['alerta/alerta-was-1.2.0']), 'radar': ('Radar WAS', [])}
BASE = '''@font-face{font-family:Lato;src:url(https://was-mapa-dados.albertoandrich.workers.dev/__r.ttf)}@font-face{font-family:Lato;font-weight:700;src:url(https://was-mapa-dados.albertoandrich.workers.dev/__b.ttf)}body{margin:0;background:#000;color:#fff;font-family:Lato}header.pg-avex-section{display:block;background:#000;padding:100px 0 65px}.pg-avex-head-title{margin:0 0 0 157px;font:700 56px/1.2 Montserrat;color:#fff;padding:20px 0}.ds-head-icon{display:none}.dw-section{background:#000;padding:20px 0 30px}.dw-wrap{max-width:820px;margin:0 auto;padding:0 20px}.dw-lead{font:300 24px/1.5 Lato;margin:0 0 30px}.dw-small{color:#aab;font-size:14px}h2{color:#fff}ul,ol{padding-left:40px;margin-bottom:10px}li{color:#ddd}svg{overflow:hidden}@media(max-width:767px){header.pg-avex-section{padding:80px 0 50px}.pg-avex-head-title{margin-left:52px;font-size:36px}}'''
def html(pg, l, tema):
    t, sc = PG[pg]; s = ''.join(f'<script src="{W}v1/{x}.js" defer></script>' for x in sc)
    corpo = '<div data-wf-embed="true"><div id="neste-dia" data-recordes="pagina"></div></div>' if pg != 'radar' else '<div data-radar-app="radar" style="min-height:300px"><div class="rdh-tabs"><button>Radar</button></div></div>'
    return f'''<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>t</title><script>try{{localStorage.setItem('was-tema','{tema}');localStorage.setItem('wasTema','{tema}')}}catch(e){{}}</script><script src="{W}v1/tema/tema-1.1.46.js"></script><style>{BASE}</style><link rel="stylesheet" href="{W}v1/site/site-head-1.0.0.css"></head><body><header class="pg-avex-section"><div><div id="XXX"><h1 class="pg-avex-head-title">{t}</h1><img class="ds-head-icon" alt=""></div></div></header><section id="inicio" class="dw-section"><div class="dw-wrap"><p class="dw-lead">TEXTO DE ABERTURA da página, com mais de vinte letras para o teste, em duas linhas como no site de verdade hoje.</p><p class="dw-small">TEXTO PEQUENO da página, com mais de vinte letras.</p></div></section>{corpo}<footer class="footer-section">rodapé</footer>
<script src="{W}v1/servicos-abertura/servicos-abertura-{V}.js" defer></script>{s}<script src="{W}v1/servicos/outros-servicos-1.0.12.js" defer></script></body></html>'''
MED = '''()=>{const d=document.getElementById('was-abre');if(!d)return null;const c=s=>(s.match(/[\\d.]+/g)||[]).map(Number),l=a=>{const[r,g,b]=a.map(v=>(v/=255)<=.03928?v/12.92:((v+.055)/1.055)**2.4);return .2126*r+.7152*g+.0722*b};
const o={h:Math.round(d.querySelector('.wns-cx').getBoundingClientRect().height),rolagem:document.documentElement.scrollWidth-innerWidth,ruim:[],corte:[],mini:[],tc:d.querySelectorAll('[data-tct],[data-tcf],[data-tcs],[data-tc]').length};
d.querySelectorAll('*').forEach(e=>{const sv=e.closest('svg');if(![...e.childNodes].some(x=>x.nodeType===3&&x.nodeValue.trim()))return;const cs=getComputedStyle(e);if(sv){const k=sv.getBoundingClientRect().width/sv.viewBox.baseVal.width;if(parseFloat(cs.fontSize)*k<13.9)o.mini.push(e.textContent);return}
if(parseFloat(cs.fontSize)<14)o.mini.push(e.textContent+cs.fontSize);let f=e,bg;do{bg=c(getComputedStyle(f).backgroundColor);f=f.parentElement}while(f&&bg.length>3&&bg[3]===0);const a=l(c(cs.color).slice(0,3)),b=l(bg.slice(0,3)),r=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);if(r<4.5)o.ruim.push(e.textContent.slice(0,30)+' '+r.toFixed(2))});
d.querySelectorAll('b,span,li,h2,button,a,strong').forEach(e=>{if(e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline'&&!e.querySelector('svg'))o.corte.push(e.textContent.slice(0,40));const q=e.getBoundingClientRect();if(q.right>innerWidth+1||q.left<-1)o.corte.push('fora '+e.textContent.slice(0,30))});
const p=document.querySelectorAll('.dw-lead')[0],t=document.querySelector('#er-in');o.lead=p&&p.textContent.slice(0,14);o.ordem=p?!!(d.compareDocumentPosition(p)&4):null;if(t)o.busca=Math.round(t.getBoundingClientRect().bottom);return o}'''
mal = n = 0; alt = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for w, h in ((1440, 900), (768, 1024), (390, 844)):
        if os.environ.get('LARG') and str(w) != os.environ['LARG']: continue
        for tema in ('escuro', 'claro'):
            for l in ('pt', 'en', 'es', 'fr'):
                for pg in PG:
                    if SO and pg not in SO: continue
                    cx = b.new_context(viewport={'width': w, 'height': h}, color_scheme='dark' if tema == 'escuro' else 'light'); p = cx.new_page(); er = []
                    p.on('pageerror', lambda e: er.append(str(e)[:200])); url = f"{SITE}{'' if l == 'pt' else '/' + l}/{pg}"
                    def rota(r):
                        u = r.request.url
                        if u.startswith(W):
                            f = {'__r.ttf': '/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf', '__b.ttf': '/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf'}.get(u.rsplit('/', 1)[1]) or RA + urlparse(u).path
                            return r.fulfill(path=f, headers={'access-control-allow-origin': '*', 'content-type': mimetypes.guess_type(f)[0] or 'text/plain'}) if os.path.isfile(f) else r.fulfill(status=404, body='')
                        return r.fulfill(content_type='text/html', body=html(pg, l, tema)) if u == url else r.abort()
                    cx.route('**/*', rota); p.goto(url); p.wait_for_timeout(900)
                    p.evaluate("t=>document.documentElement.setAttribute('data-tema',t)", tema); p.wait_for_timeout(250)
                    o = p.evaluate(MED); n += 1; nome = f'{pg}-{l}-{tema}-{w}'
                    if not o: mal += 1; print('SEM DIAGRAMA', nome, er); cx.close(); continue
                    alt.setdefault((pg, w), []).append(o['h']); lim = {1440: 260 if pg == 'emergency-numbers' else 420}.get(w, 9999)
                    f = [k for k in ('ruim', 'corte', 'mini') if o[k]] + (['rolagem'] if o['rolagem'] > 0 else []) + (['tema'] if o['tc'] else []) + (['altura'] if o['h'] > lim else []) + (['ordem'] if not o['ordem'] else []) + (['erro'] if er else [])
                    if pg == 'emergency-numbers' and w == 1440 and o.get('busca', 0) > 900: f.append('busca')
                    if f: mal += 1; print('FALHOU', nome, f, {k: o[k] for k in o if k in f or k in ('h', 'busca')}, er)
                    if l == 'pt' or w == 390 and l == 'fr': p.locator('#was-abre').screenshot(path=f'{SAI}/{nome}.png')
                    if pg in ('emergency-numbers', 'alerts', 'trip-plan') and l == 'pt': p.screenshot(path=f'{SAI}/tela-{nome}.png')
                    cx.close()
    b.close()
for k, v in sorted(alt.items()): print(k, min(v), max(v))
print(n, 'telas,', mal, 'com problema')
