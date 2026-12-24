import sys, os, re, mimetypes, json
from playwright.sync_api import sync_playwright
if len(sys.argv)<4: sys.argv+=['','','','']
R='/home/claude/was-mapa-dados/'; O='/home/claude/w74/buro201/'; V=sys.argv[1]; MINI=sys.argv[2]; TEMA=sys.argv[3]
H='''<!doctype html><html lang="pt-BR" data-tema="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;font-family:Montserrat,Arial,sans-serif}header{padding:30px 16px;background:#0d1117;color:#e6edf3}html[data-tema=claro] header{background:#e9e4d8;color:#1a1d21}</style></head><body><header role="banner"><h1>%s</h1></header><div data-buro="pagina"></div>
<script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/tema/%s"></script><script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/mini/%s" defer></script><script src="https://was-mapa-dados.albertoandrich.workers.dev/v1/burocracia/burocracia-%s.js" defer></script></body></html>'''
erros=[];falta=set()
def rota(tema,nome):
    def f(route):
        u=route.request.url.split('?')[0]
        if u.startswith('https://www.exemplo.test/'): return route.fulfill(content_type='text/html',body=H%(tema,nome,TEMA,MINI,V))
        m=re.match(r'https://was-mapa-dados\.albertoandrich\.workers\.dev/(.*)',u)
        if m:
            p=R+m[1]
            if os.path.isfile(p) and not (os.environ.get('SEMTERR') and 'territorios' in p): return route.fulfill(path=p,content_type=mimetypes.guess_type(p)[0] or 'application/json',headers={'access-control-allow-origin':'*'})
            falta.add(u); return route.fulfill(status=404,body='')
        m=re.match(r'https://cdn\.jsdelivr\.net/gh/Alberto-Andrich/was-mapa-dados@\w+/(.*)',u)
        if m and os.path.isfile(R+m[1]): return route.fulfill(path=R+m[1],content_type=mimetypes.guess_type(m[1])[0] or 'application/json',headers={'access-control-allow-origin':'*'})
        if 'gibs.earthdata' in u: return route.fulfill(status=204,body='')
        if 'maplibre' in u:
            p='/tmp/ml/package/dist/'+u.split('/')[-1]
            if os.path.isfile(p): return route.fulfill(path=p,content_type=mimetypes.guess_type(p)[0],headers={'access-control-allow-origin':'*'})
        falta.add(u[:90]); return route.abort()
    return f
if __name__=='__main__':
    casos=eval(sys.argv[4]) # (lingua, caminho, larg, tema, nome, cheia, espera)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
        for lg,q,w,tema,nome,cheia,esp in casos:
            c=b.new_context(viewport={'width':w,'height':900},locale='pt-BR'); c.add_init_script("try{localStorage.setItem('wasTema','%s')}catch(e){}"%tema)
            g=c.new_page(); g.on('console',lambda m:erros.append('C '+m.text[:160]) if m.type=='error' and 'Failed to load' not in m.text and 'gibs.' not in m.text else None); g.on('pageerror',lambda e:erros.append(str(e)[:200])); g.route('**/*',rota(tema,'Burocracia de viagem'))
            g.goto('https://www.exemplo.test%s/travel-requirements%s'%(lg,q)); g.wait_for_timeout(esp)
            i=g.evaluate('''()=>({t:document.documentElement.getAttribute('data-tema'),cards:document.querySelectorAll('.bu-c').length,mm:document.querySelectorAll('.bu-mm').length,h3:[...document.querySelectorAll('.bu h3')].map(e=>e.textContent).filter(t=>/\\(\\d+\\)/.test(t)),pil:(document.querySelectorAll('.bu-av p')[1]||{}).textContent,pn:(document.querySelector('.bu-pn')||{}).innerText,larg:document.documentElement.scrollWidth,canvas:document.querySelectorAll('canvas').length,
              baixo:(()=>{const lum=c=>{const v=c.map(x=>{x/=255;return x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4)});return .2126*v[0]+.7152*v[1]+.0722*v[2]},rgb=s=>(s.match(/[\\d.]+/g)||[]).map(Number),r=[];document.querySelectorAll('.bu p,.bu a,.bu li,.bu span,.bu h2,.bu h3,.bu strong,.bu summary,.bu button').forEach(e=>{if(![...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim())||!e.offsetParent||e.closest('.wmm'))return;let b=e,bg;while(b){const k=rgb(getComputedStyle(b).backgroundColor);if(k.length==3||k[3]>.9){bg=k;break}b=b.parentElement}if(!bg)return;const f=rgb(getComputedStyle(e).color),a=lum(f),d=lum(bg),q=(Math.max(a,d)+.05)/(Math.min(a,d)+.05);if(q<4.5&&!e.disabled)r.push(e.className+'|'+e.textContent.slice(0,30)+'|'+q.toFixed(1))});return [...new Set(r)].slice(0,8)})()})''')
            print(lg,q,w,json.dumps(i,ensure_ascii=False))
            g.screenshot(path=O+'%s%s-%d-%s.png'%((lg or '/pt')[1:],re.sub(r'\W+','_',q) or '_lista',w,tema),full_page=cheia); c.close()
        b.close()
    print('erros',erros,'faltam',sorted(falta)[:12])
