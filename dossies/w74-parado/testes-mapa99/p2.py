from base99 import *
with sync_playwright() as pw:
    br=pw.chromium.launch(args=ARGS); A=[]
    def f(p,n,l): 
        a=S+f'p2-{n}.png'; p.screenshot(path=a); A.append((a,l))
    p,er,fa,t=abre(br,'pt',larg=390); vai(p,'Cristóvão Colombo',2500); f(p,'card',390); p.evaluate("document.querySelector('.ev-li').scrollIntoView()"); p.wait_for_timeout(300); f(p,'lista',390)
    p.click('.ev-li .tudo'); p.wait_for_timeout(3000); f(p,'todos',390); p.evaluate("document.querySelector('.ev-li [data-v=\"1\"]').click()"); p.wait_for_timeout(2500); f(p,'lugar',390)
    p.click('.ev-volta'); p.wait_for_timeout(500); p.evaluate("document.querySelector('.ev-li [data-t]').click()"); p.wait_for_timeout(2500); f(p,'tese',390); print(p.inner_text('#ficha')[:900])
    vai(p,'Torres del Paine',2500); f(p,'guia',390); p.evaluate("document.querySelector('.gu-vp .fz:nth-child(2)').click()"); p.wait_for_timeout(1500); f(p,'lupa',390); p.go_back(); p.wait_for_timeout(400); print('voltou',p.locator('#was-lupa').count(),p.url,p.is_visible('#ficha')); p.evaluate("document.querySelector('.ev-quem')&&document.querySelector('.ev-quem').scrollIntoView()"); f(p,'quem',390)
    vai(p,'Machu Picchu',2000); f(p,'guia1',390); print([e for e in er if '404' not in e],fa[:5]); p.context.close()
m=Image.new('RGB',(395*9,844))
for i,(a,l) in enumerate(A): m.paste(Image.open(a).convert('RGB').resize((390,844)),(i*395,0))
m.crop((395*4,0,395*9,844)).save(S+'m2b.png')
