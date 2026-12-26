"""Contraste da legenda com o tema real (v1/tema) e as 3 fotos da Educação com conhecendo-alts-1.1.0."""
import runpy,sys,re
sys.argv=['x','nada']
src=open(__file__.replace('tema_e_fotos','teste')).read().split('with sync_playwright()')[0];g={'__file__':__file__};exec(src,g)
from playwright.sync_api import sync_playwright
T=open(g['R']+'/v1/tema/tema-1.1.38.js').read();A=open(g['P']+'/v1/site/conhecendo-alts-1.1.0.js').read()
LUM="""()=>{const L=c=>{const v=c.match(/[\\d.]+/g).slice(0,3).map(x=>{x/=255;return x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4)});return .2126*v[0]+.7152*v[1]+.0722*v[2]};const e=document.querySelector('.wmm-key span,.wmm-leg span');let b=e,bg='rgba(0, 0, 0, 0)';while(b&&/, 0\\)$/.test(bg)){bg=getComputedStyle(b).backgroundColor;b=b.parentElement}const c=getComputedStyle(e).color,a=L(c),d=L(bg);return [c,bg,((Math.max(a,d)+.05)/(Math.min(a,d)+.05)).toFixed(1)]}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    cx=b.new_context(reduced_motion='reduce',viewport={'width':1280,'height':1000});cx.route('**/*',g['rota'])
    for s in ('iguazu-national-park','serengeti-national-park','camino-de-santiago','fernando-de-noronha-marine-national-park'):
        for l in ('en','es','fr'):
            for t in ('claro','escuro'):
                pg=cx.new_page()
                pg.add_init_script("try{localStorage.setItem('was-tema','%s')}catch(e){}"%t)
                g['abre'](pg,l,s,87,t);pg.add_script_tag(content=T);pg.evaluate("t=>document.documentElement.setAttribute('data-tema',t)",t);pg.wait_for_timeout(500)
                d=pg.evaluate(g['COLETA']);print(s[:10],l,t,pg.evaluate(LUM),[x for x in d.get('ct',[])+d.get('tx',[]) if re.search('Porto|Victoria|Harb|Puerto$|^Port$',x)],d['err']);s=='iguazu-national-park' and l=='fr' and (pg.screenshot(path=g['OUT']+'tema-'+t+'.png'),print(pg.evaluate("[getComputedStyle(document.body).backgroundColor,getComputedStyle(document.documentElement).backgroundColor,getComputedStyle(document.querySelector('section')).backgroundColor,getComputedStyle(document.querySelector('figure')).backgroundColor]")));pg.close()
    cx.close()
    I=['64e3b4eca395dd52e8caa386_x-960.webp','64e3bb101cec7f3b405b4ddc_x.webp','64e3b9055c500056903dcf3e_x.webp']
    for l in ('pt-BR','en','es','fr'):
        pg=b.new_page();pg.set_content(f'<html lang="{l}"><body>'+''.join(f'<div class="about-edu" aria-label="Leave No Trace" style="background-image:url(data:,{i})">.</div>' for i in I)+f'<img class="about-heroimg" src="data:,64e63c3cf60b2291f07d3587" alt="Salar"></body></html>');pg.add_script_tag(content=A)
        print(l,pg.evaluate("[...document.querySelectorAll('div,img')].map(d=>(d.getAttribute('role')||'')+'|'+(d.getAttribute('aria-label')||d.alt))"));pg.close()
    b.close()
