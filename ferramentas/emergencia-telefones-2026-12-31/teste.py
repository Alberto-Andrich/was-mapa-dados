"""Teste local: serve v1/ e, para telefones-3.json, a cópia desta pasta. Uso, na raiz: python3 -B .../teste.py"""
import json,os,subprocess
from playwright.sync_api import sync_playwright
D='ferramentas/emergencia-telefones-2026-12-31/'
A=json.load(open('v1/emergencia/paises-3.json'));B=json.load(open('v1/emergencia/paises-4.json'))
dif=[k for k in B['paises'] if A['paises'].get(k)!=B['paises'][k]]; assert list(A['paises'])==list(B['paises']) and dif==['na','uy']; print('países diferentes:',dif)
for k in dif: print(k,[c for c in B['paises'][k] if A['paises'][k].get(c)!=B['paises'][k][c]])
A=json.load(open('v1/plano/telefones-2.json'));B=json.load(open(D+'telefones-3.json')); assert [k for k in B['p'] if A['p'].get(k)!=B['p'][k]]==['na'] and list(A['p'])==list(B['p']); print('telefones diferentes: na')
W='https://was-mapa-dados.albertoandrich.workers.dev/'
def rota(r):
    u=r.request.url.split('?')[0]
    if u.startswith('https://teste.local/'): return r.fulfill(content_type='text/html',body=HTML)
    p=u.replace(W,''); p=D+'telefones-3.json' if p=='v1/plano/telefones-3.json' else p
    if u.startswith(W) and os.path.isfile(p): return r.fulfill(path=p,headers={'access-control-allow-origin':'*'})
    r.abort()
with sync_playwright() as pw:
    b=pw.chromium.launch(); 
    for l in ['pt','en','es','fr']:
        pre='' if l=='pt' else '/'+l
        for k in ['na','uy','ca']:
            HTML=f'<!DOCTYPE html><html lang="{l}"><meta charset="utf-8"><body><h1>t</h1><div id="was-emergencia" data-lang="{l}"></div><script src="{W}v1/emergencia/emergencia-1.0.5.js"></script></body></html>'
            c=b.new_context(); c.route('**/*',rota); p=c.new_page(); er=[]; p.on('pageerror',lambda e:er.append(str(e)))
            p.goto(f'https://teste.local{pre}/emergency-numbers?pais={k}'); p.wait_for_selector('.er-ft .er-hd')
            am=p.inner_text('[data-campo="ambulancia"]').replace('\n',' | '); tx=p.inner_text('.er-ft'); hr=p.eval_on_selector_all('[data-campo="ambulancia"] a','a=>a.map(x=>x.getAttribute("href"))')
            assert not er,er
            assert '02911' not in tx and '10177' not in tx
            if k=='na': assert hr==['tel:10111','tel:+26461211111'] and '211111' in tx
            if k!='ca': print(l,k,am,hr); print('   ',p.inner_text('.er-ft .er-g + .er-c').replace('\n',' '))
            c.close()
        HTML=f'<!DOCTYPE html><html lang="{l}"><meta charset="utf-8"><body><h1>t</h1><div id="was-plano" data-lang="{l}"></div><script src="{W}v1/plano/plano-1.0.3.js"></script></body></html>'
        c=b.new_context(); c.route('**/*',rota); p=c.new_page(); er=[]; p.on('pageerror',lambda e:er.append(str(e)))
        p.goto(f'https://teste.local{pre}/trip-plan'); p.wait_for_selector('#pl-pais option[value=na]',state='attached')
        for k in ['na','uy']:
            p.select_option('#pl-pais',k); v=p.input_value('#pl-tel'); assert v and '10177' not in v and '02911' not in v; print(l,'plano',k,v.replace('\n',' | '))
            if k=='na': assert '+264 61 211 111 (Windhoek)' in v
        assert not er,er; c.close()
    b.close()
for s in ['v1/emergencia/emergencia-1.0.5.js','v1/plano/plano-1.0.3.js']: subprocess.check_call(['node','--check',s])
print('TUDO OK')
