# Fotografa as telas reais do site (espelho) para o teaser, nas 4 línguas. Um navegador só por rodada, com cache, para gastar pouca banda.
import json, sys, os, time
from playwright.sync_api import sync_playwright
from PIL import Image
B='https://was-mirror.webflow.io'
cfg=json.load(open('ferramentas/teaser/telas.json'))
out='v1/teaser/telas-'+cfg['v']; os.makedirs(out,exist_ok=True)
tot=0
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':1280,'height':800},locale='pt-BR',timezone_id='America/Sao_Paulo')
    c.add_init_script("try{localStorage.setItem('wasTema','escuro');localStorage.setItem('wasLtTut1','visto')}catch(e){}")
    c.route('**/*',lambda r:r.abort() if any(k in r.request.url for k in('googletagmanager','google-analytics','recaptcha','facebook','doubleclick')) else r.continue_())
    pg=c.new_page()
    def soma(r):
        global tot
        try: tot+=int(r.headers.get('content-length') or 0) if 'website-files' in r.url or 'webflow.io' in r.url else 0
        except Exception: pass
    pg.on('response',soma)
    for l in cfg['linguas']:
        for t in cfg['telas']:
            f='%s/%s-%s.webp'%(out,t['k'],l)
            if os.path.exists(f) and not cfg.get('refazer'): continue
            try:
                pg.goto(B+('' if l=='pt' else '/'+l)+t['u'],wait_until='domcontentloaded',timeout=60000)
                pg.wait_for_timeout(t.get('espera',6000))
                if t.get('css'): pg.add_style_tag(content=t['css'])
                if t.get('js'): pg.evaluate(t['js']); pg.wait_for_timeout(2500)  # 27/12: ajuste antes da foto
                if t.get('clicar'):
                    r=pg.evaluate('''n=>{const b=[...document.querySelectorAll('button,a')].filter(e=>e.offsetParent&&e.closest('[class*=tut],[id*=tut],[role=dialog]'));const x=b.find(e=>/^(×|✕|x)$/i.test(e.textContent.trim())||/fechar|close|cerrar|fermer/i.test(e.getAttribute('aria-label')||''));if(x){x.click();return 'fechou'}return b.map(e=>e.className+':'+e.textContent.trim()).join('|')}''',t['clicar']); print('tutorial:',r)
                    pg.wait_for_timeout(4000)
                h=t.get('h',800)
                for y in range(0,h+t.get('y',0),600): pg.evaluate('y=>scrollTo(0,y)',y); pg.wait_for_timeout(500)
                if t.get('sel'): pg.evaluate("s=>{const e=document.querySelector(s);if(e)scrollTo(0,e.getBoundingClientRect().top+scrollY-(%d))}"%t.get('folga',90),t['sel'])
                else: pg.evaluate('scrollTo(0,%d)'%t.get('y',0))
                pg.wait_for_timeout(1500)
                y0=pg.evaluate('scrollY')
                tiles=[]
                if h<=800: pg.screenshot(path='/tmp/a.png'); im=Image.open('/tmp/a.png').convert('RGB')
                else:
                    pg.screenshot(path='/tmp/a.png',full_page=True); y0=t.get('y',0); im=Image.open('/tmp/a.png').convert('RGB'); y0=int(y0*im.width/1280); im=im.crop((0,y0,im.width,min(im.height,y0+h)))
                im=im.resize((1000,round(im.height*1000/im.width)),Image.LANCZOS); im.save(f,'WEBP',quality=74,method=6)
                print(f,im.size,os.path.getsize(f)//1024,'KB')
            except Exception as e: print('ERRO',f,str(e)[:200])
    b.close()
print('Webflow, soma dos content-length: %.1f MB'%(tot/1e6))
