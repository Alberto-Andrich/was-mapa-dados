import json,testa,os
from playwright.sync_api import sync_playwright
d=json.load(open('dois.json')); d['destaques'][0]['notas']=['0e5293cb17']; json.dump(d,open('/tmp/ex.json','w'))
import shutil; shutil.copy('/tmp/ex.json','excl.json')
with sync_playwright() as pw:
    b=pw.chromium.launch()
    m,_=testa.rodar(b,'excl.json','pt',1440,'claro'); print('exclui a nota:',[r for r in m['row'] if r[0]=='aventura'],'(era 0e5293cb17)')
    for arq in('so-saqqara.json','dois.json'):
        js=open(testa.R+'/v1/plantao/plantao-1.0.28.js').read()
        c=b.new_context(viewport={'width':1440,'height':1000}); p=c.new_page()
        def rota(r):
            u=r.request.url.split('?')[0]
            if 'site.test' in u: return r.fulfill(body='<html data-tema=claro><body><div data-plantao="pagina"></div><script>'+js+'</script></body></html>',content_type='text/html')
            f=u.replace(testa.W,''); f2=testa.H+'/'+arq if f.endswith('destaques-1.json') else testa.R+'/'+f
            return r.fulfill(path=f2,headers={'access-control-allow-origin':'*'}) if os.path.exists(f2) else r.abort()
        p.route('**/*',rota); p.goto('https://site.test/news-now'); p.wait_for_timeout(2000)
        print('/news-now',arq,'| topo:',p.evaluate("[...document.querySelectorAll('.pl-dp h2 a')].map(a=>a.textContent)"),'| anteriores:',p.evaluate("[...document.querySelectorAll('.pl-dpa a')].map(a=>a.textContent)"),'| baffin feature no HTML:',p.evaluate("document.body.innerHTML.includes('news-features/baffin')")); c.close()
    b.close()
