from base99 import *
with sync_playwright() as pw:
    br=pw.chromium.launch(args=ARGS); A=[]
    def f(p,n,cx=None): 
        a=S+f'p3-{n}.png'; p.screenshot(path=a); A.append((a,cx))
    p,er,fa,t=abre(br,'pt','v99','claro',390); vai(p,'Etosha',2500); f(p,'guia-claro'); vai(p,'Colca',2000); f(p,'uma'); vai(p,'Ernest Shackleton',2500); f(p,'shack'); p.context.close()
    p,er,fa,t=abre(br,'en','v99','claro',1440); vai(p,'Etosha',2500); f(p,'guia-pc',1); p.click('.gu-b.p'); p.wait_for_timeout(1200); f(p,'guia-pc2',1); p.evaluate("document.querySelectorAll('.gu-vp .fz')[3].click()"); p.wait_for_timeout(1500); f(p,'lupa-pc',2); p.keyboard.press('ArrowRight'); p.wait_for_timeout(1200); print(p.inner_text('#was-lupa .lg')); p.keyboard.press('Escape'); p.wait_for_timeout(300); print('foco',p.evaluate("document.activeElement.className+document.activeElement.getAttribute('aria-label')"),p.is_visible('#ficha'),p.locator('#was-lupa').count())
    vai(p,'Ernest Shackleton',2500); f(p,'shack-pc',2); p.click('#projecao'); p.wait_for_timeout(3500); f(p,'globo-pc',2); print([e for e in er if '404' not in e]); p.context.close()
m=Image.new('RGB',(3*395+2*440+3*980,844)); x=0
for a,c in A:
    im=Image.open(a).convert('RGB'); im=im.resize((390,844)) if not c else im.crop((1000,0,1440,844)) if c==1 else im.resize((975,609)); m.paste(im,(x,0)); x+=im.width+5
m.resize((m.width//2,422)).save(S+'m3.png')
