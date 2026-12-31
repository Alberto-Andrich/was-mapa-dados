"""python3 -B teste.py 1.0.0 /tmp/telas   Página simulada: classes com as medidas lidas do Webflow em 30/12, scripts reais de v1/ (Worker simulado)."""
import html, json, mimetypes, os, subprocess, sys, re, hashlib, base64
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(A + '/../../..'); V, S = sys.argv[1:3]; os.makedirs(S, exist_ok=True)
W = 'https://was-mapa-dados.albertoandrich.workers.dev/'; O = 'https://www.worldadventuresociety.org'; T = json.load(open(A + '/textos.json')); PG = 'a' * 24
P = open(A + '/PASSOS.md').read(); bl = [json.loads(x) for x in re.findall(r'```json\n(.*?)\n```', P, re.S)]
code = {a['set_page_freeform_code']['location']: a['set_page_freeform_code']['content'] for b in bl for a in b if 'set_page_freeform_code' in a}
arv = next(b for b in bl if 'element_schema' in b[0])[0]['element_schema']
for u, i in re.findall(r'(?:src|href)="%s([^"]+)" integrity="([^"]+)"' % W, ''.join(code.values())):
    assert i == 'sha384-' + base64.b64encode(hashlib.sha384(open(f'{R}/{u}', 'rb').read()).digest()).decode(), u
# ids inventados + tradução pela linguas.py, para testar também o passo 7
nos = [{'type': 'text', 'id': T['h1_id'], 'text': {'html': f'<h1 class="pg-avex-head-title">{T["h1"]["pt"]}</h1>', 'text': T['h1']['pt']}}]
def anda(e):
    t = {'Heading': 'h2', 'Paragraph': 'p'}.get(e['type'], 'div'); a = ''.join(f' {x["name"]}="{x["value"]}"' for x in e.get('set_attributes', {}).get('attributes', [])); c = e.get('set_style', {}).get('style_names', [''])[0]
    if 'children' in e: return f'<{t}{a}>' + ''.join(map(anda, e['children'])) + f'</{t}>'
    i = f'n{len(nos)}'; x = e['set_text']['text']; nos.append({'type': 'text', 'id': i, 'text': {'html': f'<{t} class="{c}">{html.escape(x, quote=False)}</{t}>', 'text': x}}); return f'<{t} class="{c}"{a}>[[{i}]]</{t}>'
M = anda(arv); open('/tmp/_pt.json', 'w').write(json.dumps({'label': 'pt', 'action': 'get_page_content', 'result': {'nodes': nos}}, ensure_ascii=False))
L = {a['label']: a['update_static_content']['nodes'] for a in json.loads(subprocess.check_output([sys.executable, '-B', A + '/linguas.py', PG, '/tmp/_pt.json']))}
L['pt'] = [{'nodeId': n['id'], 'text': n['text']['html']} for n in nos]
BASE = '''*{box-sizing:border-box}@font-face{font-family:Lato;src:url(%(W)s__r.ttf)}@font-face{font-family:Lato;font-weight:700;src:url(%(W)s__b.ttf)}body{margin:0;background:#000;color:#fff;font:14px/20px Lato}h2{margin:20px 0 10px}p{margin:0 0 10px}
.pg-avex-section{display:flex;padding-top:100px;flex-direction:column;align-items:center;background:#000}.pg-avex-container-a{width:100%%;max-width:1280px}.pg-avex-head-div{position:relative;display:flex;width:100%%;max-width:1280px;min-height:96px;margin:0 auto 20px;padding-left:126px;flex-direction:column;justify-content:flex-end;align-items:flex-start}.pg-avex-head-div::before{content:'';position:absolute;left:0;top:0;width:96px;height:96px;background-color:#b90000}.pg-avex-head-title{margin:0;padding:0 156px 0 30px;font:700 52px/1.1em Montserrat;color:#fff}.ds-head-icon{position:absolute;left:0;top:0;z-index:2;width:96px;height:96px;padding:18px}
.dw-section{padding:60px 0;background:#000}.dw-wrap{max-width:1280px;margin:0 auto;padding:0 30px}.dw-h2{max-width:820px;margin:0 auto 30px;padding-left:20px;border-left:8px solid #B90000;font:600 36px/1.2em Montserrat;color:#fff}.dw-p{max-width:820px;margin:0 auto 20px;font:300 19px/1.6em Lato;color:#e6e6e6}
@media(max-width:991px){.pg-avex-section{padding-top:60px}.pg-avex-head-div{min-height:66px;padding-left:86px}.pg-avex-head-div::before,.ds-head-icon{width:66px;height:66px}.pg-avex-head-title{padding-right:116px}}@media(max-width:767px){.pg-avex-section{padding-top:80px}.pg-avex-head-div{min-height:0;padding-left:22px}.pg-avex-head-div::before{width:6px;height:100%%}.ds-head-icon{display:none}.pg-avex-head-title{padding:0 20px 0 10px;font-size:32px}.dw-wrap{padding:0 20px}.dw-h2{font-size:28px}}''' % {'W': W}
def pag(l, tema):
    m = M
    for n in L[l][1:]: m = m.replace(f'[[{n["nodeId"]}]]', re.sub(r'^<[^>]+>|</\w+>$', '', n['text']))
    return f'''<!DOCTYPE html><html lang="{l}" data-wf-page="{PG}"><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>t</title><style>{BASE}</style><script src="{W}v1/tema/tema-1.1.47.js"></script><link rel="stylesheet" href="{W}v1/site/site-head-1.0.0.css"><link rel="stylesheet" href="{W}v1/icones-cabecalho/icones-cabecalho-1.0.0.css"><link rel="stylesheet" href="{W}v1/icones-cabecalho/icones-cabecalho-trocas-1.0.0.css"><script src="{W}v1/site/site-head-1.0.0.js"></script>{code['head']}</head><body><header class="pg-avex-section"><div class="pg-avex-container-a"><div class="pg-avex-head-div" id="XXX">{L[l][0]['text']}<img class="ds-head-icon" alt="" src="{W}v1/icones-cabecalho/explorar-montanhas-1.svg"></div></div></header><section class="dw-section" id="inicio"><div class="dw-wrap">{m}</div></section><footer class="footer-section" style="padding:40px">rodapé</footer>{code['footer']}<script src="{W}v1/menu/menu-3.81.js"></script><script src="{W}v1/site/site-footer-1.0.0.js"></script></body></html>'''
MED = r'''()=>{const n=s=>(s.match(/[\d.]+/g)||[]).map(Number),l=a=>{const[r,g,b]=a.map(v=>(v/=255)<=.03928?v/12.92:((v+.055)/1.055)**2.4);return .2126*r+.7152*g+.0722*b},o={ruim:[],fora:[],min:99};
o.rolagem=document.documentElement.scrollWidth-innerWidth;o.h1=document.querySelectorAll('h1').length;o.esq=!!document.querySelector('#inicio>#was-acompanhe:first-child .wna-r');o.copiar=document.querySelectorAll('.wna-x button').length;const ids=[...document.querySelectorAll('#inicio [id]')].map(e=>e.id);o.dup=ids.length-new Set(ids).size;
const ic=document.querySelector('.ds-head-icon');o.icone=getComputedStyle(ic).display==='none'&&(innerWidth<768||getComputedStyle(ic.parentElement,'::before').backgroundImage.includes('acompanhe-1.svg'));
document.querySelectorAll('#inicio *,h1').forEach(e=>{const q=e.getBoundingClientRect();if(q.width&&(q.right>innerWidth+1||q.left<-1))o.fora.push(e.className);if(e.closest('svg')||![...e.childNodes].some(x=>x.nodeType===3&&x.nodeValue.trim()))return;const cs=getComputedStyle(e);let f=e,b;do{b=n(getComputedStyle(f).backgroundColor);f=f.parentElement}while(f&&b.length>3&&b[3]===0);const a=l(n(cs.color).slice(0,3)),c=l(b.slice(0,3)),r=(Math.max(a,c)+.05)/(Math.min(a,c)+.05);o.min=Math.min(o.min,r);if(r<4.5)o.ruim.push(e.textContent.slice(0,25)+' '+r.toFixed(1));if(e.scrollWidth>e.clientWidth+1&&cs.display!=='inline')o.fora.push('corte '+e.textContent.slice(0,25))});return o}'''
mal = n = 0
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for w, a in ((1440, 900), (390, 844), (820, 1100), (320, 640)):
        for tema in ('escuro', 'claro'):
            for l in ('pt', 'en', 'es', 'fr'):
                for js in ((True, False) if w == 390 and tema == 'escuro' else (True,)):
                    cx = b.new_context(viewport={'width': w, 'height': a}, color_scheme='dark' if tema == 'escuro' else 'light', java_script_enabled=js, permissions=['clipboard-read', 'clipboard-write']); p = cx.new_page(); er = []
                    p.on('pageerror', lambda e: er.append(str(e)[:160])); p.on('console', lambda m: er.append(m.text[:160]) if 'integrity' in m.text or 'acompanhe' in m.text else None)
                    url = f"{O}{'' if l == 'pt' else '/' + l}/about/follow-the-was"
                    def rota(r):
                        u = r.request.url
                        if u.startswith(W):
                            f = {'__r.ttf': '/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf', '__b.ttf': '/usr/share/fonts/truetype/crosextra/Carlito-Bold.ttf'}.get(u.rsplit('/', 1)[1]) or R + urlparse(u).path
                            return r.fulfill(path=f, headers={'access-control-allow-origin': '*', 'content-type': mimetypes.guess_type(f)[0] or 'text/plain'}) if os.path.isfile(f) else r.fulfill(status=404, body='')
                        return r.fulfill(content_type='text/html', body=pag(l, tema)) if u.split('#')[0] == url else r.abort()
                    cx.route('**/*', rota); p.goto(url); p.wait_for_timeout(700); n += 1; nome = f'{l}-{tema}-{w}' + ('' if js else '-semjs')
                    if not js:
                        t = p.locator('#inicio').inner_text(); ok = 'rss.xml' in t and T['textos'][l][-1] in t
                        if not ok: mal += 1; print('FALHOU', nome)
                        cx.close(); continue
                    p.evaluate("t=>document.documentElement.setAttribute('data-tema',t)", tema); p.wait_for_timeout(300); o = p.evaluate(MED)
                    p.locator('.wna-x button').click(); p.wait_for_timeout(150); av = p.locator('.wna-x [role=status]').inner_text(); cp = p.evaluate('navigator.clipboard.readText()')
                    p.locator('a[href="#rss"]').click(); p.wait_for_timeout(700); y = p.evaluate("document.getElementById('rss').getBoundingClientRect().top")
                    f = [k for k in ('ruim', 'fora', 'dup') if o[k]] + [k for k in ('esq', 'icone') if not o[k]] + (['rolagem'] if o['rolagem'] > 0 else []) + (['h1'] if o['h1'] != 1 else []) + ([] if cp == f"{O}{'' if l == 'pt' else '/' + l}/rss.xml" and av and o['copiar'] == 1 else ['copiar']) + ([] if 60 <= y < a else ['ancora']) + (['erro'] if er else [])
                    if f: mal += 1; print('FALHOU', nome, f, o, er, y, cp, av)
                    elif l == 'pt': print(nome, 'contraste', round(o['min'], 1), 'ancora', round(y))
                    if w in (1440, 390): p.evaluate('scrollTo(0,0)'); p.wait_for_timeout(300); p.screenshot(path=f'{S}/{nome}.png', full_page=True)
                    cx.close()
    b.close()
print(n, 'casos,', mal, 'com problema')
