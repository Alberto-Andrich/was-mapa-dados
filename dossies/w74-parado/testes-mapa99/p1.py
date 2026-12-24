from base99 import *
with sync_playwright() as pw:
    br=pw.chromium.launch(args=ARGS); A=[]
    for lg,tema,larg,ns in (('pt','escuro',390,['Cristóvão Colombo','Ernest Shackleton','Junko Tabei','Marcos Pontes']),('fr','claro',360,['Jules Dumont','Samuel Ajayi','Zhang Qian','Chris Bonington']),('en','claro',1440,['Ernest Shackleton','Marcos Pontes'])):
        p,er,fa,t=abre(br,lg,tema=tema,larg=larg)
        for i,n in enumerate(ns): vai(p,n,1800); f=S+f'p1-{lg}-{larg}-{i}.png'; p.screenshot(path=f); A.append((f,larg))
        print([e for e in er if '404' not in e]); p.context.close()
m=Image.new('RGB',(4*395+4*365+2*440,900))
x=0
for f,l in A:
    im=Image.open(f).convert('RGB'); im=im.crop((1000,0,1440,900)) if l==1440 else im.resize((l,im.height*l//im.width)); m.paste(im,(x,0)); x+=im.width+5 if l!=1440 else 440
m.resize((m.width*2//3,600)).save(S+'m1.png'); print(m.size)
