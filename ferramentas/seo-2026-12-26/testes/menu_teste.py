# Menu 3.60 num navegador de verdade, sem rede: clicar numa língua grava was_lg; o resto fica igual ao 3.59. Uso, na raiz: python3 ferramentas/seo-2026-12-26/testes/menu_teste.py
from playwright.sync_api import sync_playwright
import glob
W='https://was.test'; M={'3.59':open('v1/menu/menu-3.59.js').read(),'3.60':open('ferramentas/seo-2026-12-26/menu/menu-3.60.js').read()}
bom=ruim=0
def ok(n,c,x=''):
    global bom,ruim
    if c: bom+=1
    else: ruim+=1; print('FALHOU',n,x)
with sync_playwright() as p:
    exe=(glob.glob('/opt/pw-browsers/chromium*/chrome-linux*/chrome')+[None])[0]
    b=p.chromium.launch(executable_path=exe,args=['--disable-background-networking'])
    html={}
    for v,js in M.items():
        for lg in ('pt','en','es','fr'):
            for tela,(w,h) in {'computador':(1366,800),'celular':(390,844)}.items():
                c=b.new_context(viewport={'width':w,'height':h}); g=c.new_page(); erros=[]; g.on('pageerror',lambda e:erros.append(str(e)))
                def rota(r):
                    u=r.request.url
                    if u.endswith('/menu.js'): r.fulfill(body=js,content_type='text/javascript; charset=utf-8')
                    elif u.startswith(W) and r.request.resource_type=='document':
                        l=u[len(W):].split('/')[1]; l=l if l in('en','es','fr') else 'pt'
                        r.fulfill(body='<!doctype html><html lang="%s"><head><meta charset="utf-8"></head><body><h1>x</h1><script src="/menu.js"></script></body></html>'%('pt-BR' if l=='pt' else l),content_type='text/html; charset=utf-8')
                    else: r.abort()
                g.route('**/*',rota)
                g.goto(W+('' if lg=='pt' else '/'+lg)+'/library'); g.wait_for_selector('.wn',state='attached')
                html[v,lg,tela]=g.evaluate("document.querySelector('.wn').outerHTML"); n=f'{v} {lg} {tela}'
                ok(n+' sem cookie ao abrir','was_lg' not in g.evaluate('document.cookie'))
                for para in [x for x in ('pt','en','es','fr') if x!=lg]:
                    c.clear_cookies(); g.goto(W+('' if lg=='pt' else '/'+lg)+'/library'); g.wait_for_selector('.wn',state='attached')
                    if tela=='celular': g.click('#wn-ham'); s=f'.wn-dr .wn-lg a[hreflang="{para}"]'
                    else: g.click('.wn-lang>button'); s=f'.wn-lang a[hreflang="{para}"]'
                    g.click(s); g.wait_for_url('**'+('' if para=='pt' else '/'+para)+'/library')
                    k=[x for x in c.cookies() if x['name']=='was_lg']
                    ok(n+' chegou em '+para,g.url==W+('' if para=='pt' else '/'+para)+'/library',g.url)
                    if v=='3.60':
                        import time
                        ok(n+' gravou '+para,len(k)==1 and k[0]['value']==para and k[0]['path']=='/' and k[0]['sameSite']=='Lax' and 29*864e2<k[0]['expires']-time.time()<=30*864e2+5,k)
                    else: ok(n+' o 3.59 não grava',not k,k)
                if v=='3.60':
                    c.clear_cookies(); g.goto(W+'/library'); g.wait_for_selector('.wn',state='attached'); g.evaluate("document.querySelector('.wn-mega a').dispatchEvent(new MouseEvent('click',{bubbles:true,cancelable:true}))"); ok(n+' outro link não grava','was_lg' not in str(c.cookies()))
                ok(n+' sem erro no código',not erros,erros); c.close()
    for lg in ('pt','en','es','fr'):
        for t in ('computador','celular'): ok('menu igual ao 3.59 '+lg+' '+t,html['3.59',lg,t]==html['3.60',lg,t])
    b.close()
print('ok',bom,'falhas',ruim); raise SystemExit(1 if ruim else 0)
