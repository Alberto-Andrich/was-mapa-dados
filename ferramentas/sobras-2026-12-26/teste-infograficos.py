"""Página de mentira com as imagens antigas: troca certa, língua, celular em pé, giro da tela, texto alternativo e volta quando falha (com e sem <picture>)."""
import os
import re
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../')+'/'; js=open(R+'v1/infograficos/infograficos-1.0.0.js').read()
C='https://cdn.prod.website-files.com/5c8fb586e1e6032286bcf1ef/'; W='https://was-mapa-dados.albertoandrich.workers.dev/v1/'
N=('numeros','diario','igloo','barcos','quatro')
H=''.join(f'<p>x</p><img id={n} style="border:0" src="{C}x_rp2-{n}-pt.webp" alt="velho {n}" data-en="{C}x_rp2-{n}-en.webp" data-es="{C}x_rp2-{n}-es.webp" data-fr="{C}x_rp2-{n}-fr.webp">' for n in N)
H='<html><meta charset=utf-8><meta name=viewport content="width=device-width"><body>'+H+f'<img id=gelo src="{C}x_rp2-gelo-pt.webp" alt="gelo"><picture><source media="(max-width:600px)" srcset="{C}x_mpt2m-numeros-pt.webp"><img id=mpt src="{C}x_mpt2-numeros-pt.webp" alt="v"></picture><a id=z href="{C}x_rp2-numeros-pt.webp">z</a><script>{js}</script>'
D={'numeros':'rota-polar-numeros','diario':'rota-polar-dia-a-dia','igloo':'rota-polar-igloo','barcos':'rota-polar-tres-barcos','quatro':'rota-polar-quatro','mpt':'mundo-por-terra-numeros'}
Q="Object.fromEntries([...document.images].map(i=>[i.id,[i.currentSrc.split('/').pop(),i.getAttribute('src').split('/').pop(),i.naturalWidth,Math.round(i.getBoundingClientRect().width),i.alt,i.getAttribute('style')]]))"
import json
with sync_playwright() as p:
    b=p.chromium.launch()
    for l in ('','/en','/es','/fr'):
      for w in (390,1280):
        for falha in (0,1):
          g=b.new_page(viewport={'width':w,'height':900})
          def rota(r):
            u=r.request.url; f=u.split('/')[-1]
            if u.startswith(W) and not falha: return r.fulfill(path=R+'v1/infograficos/'+f,content_type='image/webp')
            if '/world/' in u: return r.fulfill(body=H,content_type='text/html')
            if 'website-files' in u: return r.fulfill(path=R+'v1/leves/6b13027c88b303715f9737b0_rp2-barcos-pt-960.webp',content_type='image/webp')
            return r.fulfill(status=404,body='')
          g.route('**/*',rota); g.goto('https://exemplo.test'+l+'/world/x'); g.wait_for_timeout(400)
          if not falha: g.evaluate(f"document.querySelector('#numeros').src='{C}x_rp2-numeros-en.webp'"); g.wait_for_timeout(250)
          r=g.evaluate(Q); L=l[1:] or 'pt'
          for k,v in D.items():
            c=r[k]
            if falha: assert ('rp2-' in c[0] or 'mpt2' in c[0]) and c[2]>0 and c[4].startswith('v'),(l,w,k,c)
            else:
              assert re.match(v+('-celular-' if w==390 else '-')+L+'-',c[0]),(l,w,k,c); assert c[2]>0 and c[3]<=w
          assert 'rp2-gelo-pt' in r['gelo'][0] and r['gelo'][4]=='gelo'
          if not falha:
            assert r['numeros'][4].split('.')[0]=={'pt':'A viagem em números','en':'The voyage in numbers','es':'El viaje en cifras','fr':'Le voyage en chiffres'}[L]
            assert r['igloo'][4]=='velho igloo'
            g.set_viewport_size({'width':1280 if w==390 else 390,'height':900}); g.wait_for_timeout(300); r=g.evaluate(Q)
            assert ('celular' in r['igloo'][0])==(w==1280),(w,r['igloo'])
          g.close()
    b.close(); print('ok 16 casos + giro')
