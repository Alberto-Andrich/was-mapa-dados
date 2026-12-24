from base99 import *
with sync_playwright() as pw:
    br=pw.chromium.launch(args=ARGS); p,er,fa,t=abre(br,'pt',larg=390); vai(p,'Ernest Shackleton',2500); p.screenshot(path=S+'q0.png'); p.evaluate("document.querySelector('.ev-li .tudo').click()"); p.wait_for_timeout(3000); p.screenshot(path=S+'q1.png'); print(p.evaluate("[...document.querySelectorAll('.ev-p')].map(b=>{const r=b.getBoundingClientRect(),e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return [b.textContent,b.hidden,r.left,r.top,e&&(e.className||e.tagName)]})"))
    p.evaluate("document.querySelector('.ev-li [data-v=\"0\"]').click()"); p.wait_for_timeout(3000); p.screenshot(path=S+'q2.png'); print(p.evaluate('__wasmapa.getZoom()'));vai(p,'Robert Peary',1500); p.evaluate("document.querySelector('.ev-li [data-t]').click()"); p.wait_for_timeout(3000); p.screenshot(path=S+'q3.png'); print(p.evaluate("document.querySelector('.ev-t').style.transform"))
    vai(p,'Torres del Paine',3000); p.screenshot(path=S+'q4.png'); p.context.close()
m=Image.new('RGB',(395*5,844))
for i in range(5): m.paste(Image.open(S+f'q{i}.png').convert('RGB').resize((390,844)),(i*395,0))
m.save(S+'m4.png')
