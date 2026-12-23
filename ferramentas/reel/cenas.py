from base import *
LOGO=None
def png(p,w):
    im=Image.open(p).convert('RGBA'); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); return np.array(im)
def carimba(q,a,x,y,al):
    h,w=a.shape[:2]; r=q[y:y+h,x:x+w].astype(np.float32); m=a[...,3:].astype(np.float32)/255*al; q[y:y+h,x:x+w]=(r*(1-m)+a[...,:3]*m).astype(np.uint8)
MAPA=rd(R+'v1/home/mapa-capa-v2-2400.webp'); MAPA=sharp(cv2.resize(MAPA,None,fx=1.75,fy=1.75,interpolation=cv2.INTER_LANCZOS4),.35)
def mapa(cx,cy,z):
    h,w=MAPA.shape[:2]; return cam(MAPA,z,cx-.5,cy-.5)
V1=veu(.66,.52,.2); V2=veu(.6,.66,.05); V3=veu(.66,.5,.3)
def c1(t):
    q=esc(mapa(.30+.075*t,.5,1.02+.03*t),V1)
    linha(q,'10 ANOS · 10 YEARS',34,640,t-.05,700,(255,255,255),esp=9)
    barra(q,712,t-.1)
    for k,(s,y) in enumerate((('A AVENTURA',760),('VAI GANHAR',880),('UM NOVO',1000),('MUNDO',1120))): linha(q,s,118,y,t-.15-.16*k,900)
    linha(q,'Adventure is getting',50,1300,t-1.0,500); linha(q,'a whole new world',50,1366,t-1.1,500)
    return q
HITS=[(306,.42,.4,'MONTANHAS','Mountains',.85),(102,.3,.5,'VIDA SELVAGEM','Wildlife',.85),(317,.6,.5,'CÉUS','Skies',.85),(313,.45,.5,'FLORESTAS','Forests',.85),(289,.415,.5,'E VOCÊ.','And you.',1.4)]
def c2(k):
    i,cx,cy,a,b,d=HITS[k]
    def f(t):
        q=esc(cam(foto(i,cx,cy),1.1-.09*eo(t/.9)-.012*t),V2); tm=150 if len(a)<8 else 128 if len(a)<10 else 102
        linha(q,a,tm,1160,t,900); linha(q,b,54,1160+int(tm*1.32),t-.1,500)
        if t<.1: q=cv2.addWeighted(q,1,np.full_like(q,255),.55*(1-t/.1),0)
        return q
    return f
def numero(q,t,pre,n,suf,a,b,y=800):
    v=int(round(n*eo(t/.75))); s=f'{v:,}'.replace(',','.')+suf
    if pre: linha(q,pre,52,y-70,t,600)
    linha(q,s,250 if len(s)<5 else 208,y,t,900); barra(q,y+318,t-.15); linha(q,a,62,y+366,t-.18,800); linha(q,b,48,y+450,t-.26,500)
def c3(t): q=esc(mapa(.53-.012*t,.36,1.9-.12*t),V3); numero(q,t,None,10000,'+','LUGARES NO MAPA','places on the map'); return q
RO=['roald-amundsen','candido-rondon','amelia-earhart','ernest-shackleton','marco-polo','charles-darwin','alberto-santos-dumont','christopher-columbus','neil-armstrong','robert-falcon-scott','fridtjof-nansen','vasco-da-gama','alexander-von-humboldt','james-cook','robert-peary']
def parede():
    cw,ch=360,480; A=np.zeros((ch*5,cw*3,3),np.uint8)
    for n,s in enumerate(RO):
        a=rd(R+f'v1/teaser/ex/{s}.webp'); a=cv2.resize(a,(cw-8,ch-8),interpolation=cv2.INTER_AREA if a.shape[1]>cw else cv2.INTER_CUBIC); g=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY); a=cv2.addWeighted(a,.25,cv2.merge([g,(g*.95).astype(np.uint8),(g*.88).astype(np.uint8)]),.75,0)
        y,x=n//3*ch,n%3*cw; A[y+4:y+ch-4,x+4:x+cw-4]=a
    return A
PAR=parede()
def c4(t):
    q=np.zeros((H,W,3),np.uint8)
    for c in range(3):
        o=int((60+130*t) if c%2==0 else (460-130*t)); q[:,c*360:(c+1)*360]=PAR[o:o+H,c*360:(c+1)*360]
    q=esc(q,veu(.55,.52,.12)); numero(q,t,None,240,'+','GRANDES EXPLORADORES','great explorers'); return q
FX=[(292,.55),(16,.5),(315,.5)]
def faixa(i,cy):
    a=rd(R+FT[str(i)][0]); h,w=a.shape[:2]; ww=1400; hh=640; s=max(ww/w,hh/h); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC); y=int(max(0,min(a.shape[0]-hh,a.shape[0]*cy-hh/2))); return a[y:y+hh,:ww]
FA=[faixa(*x) for x in FX]
def c5(t):
    q=np.zeros((H,W,3),np.uint8)
    for k,a in enumerate(FA):
        o=int(160+(-1)**k*(150*(1-eo((t+.25)/1.2))+22*t)); o=max(0,min(a.shape[1]-W,o)); q[k*640+3:(k+1)*640-3]=a[3:637,o:o+W]
    q=esc(q,V3); numero(q,t,'QUASE · NEARLY',300,'','DESTINOS DE AVENTURA','adventure destinations'); return q
def c6(t): q=esc(cam(foto(307,.5,.55),1.0+.03*t),V3); numero(q,t,'QUASE · NEARLY',500,'','LIVROS DE AVENTURA','adventure books'); return q
VR=veu(.5,.46,.12)
def c7(t):
    q=esc(cam(foto(321,.5,.5),1.0+.022*t,0,0),VR); D=3.9
    linha(q,'O último minuto',70,560,t,800); linha(q,'de uma década.',70,644,t-.08,800)
    linha(q,'O primeiro passo',70,1130,t-1.2,800); linha(q,'da próxima.',70,1214,t-1.28,800)
    linha(q,'The last minute of a decade.',40,1340,t-1.9,500); linha(q,'The first step of the next.',40,1394,t-2.0,500)
    s=min(60,57+int(t/ (D/4))); r='23:58:%02d'%s if s<60 else '23:59:00'
    f=fonte(170,800); L=max(f.getlength(c) for c in '0123456789'); x=(W-(L*6+2*70))/2
    for c in r:
        m,cc=txt(c,170,800,(255,255,255) if s<60 else (255,70,60)); w=70 if c==':' else L; cola(q,m,cc,x+(w-m.shape[1])/2,800,min(1,t/.2)); x+=w
    linha(q,'UTC · 31.12.2026',36,1010,t-.1,700,esp=8)
    return q
LG=png(R+'v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp',400)
def c8(t,fim=('Link na bio · Link in bio',44)):
    q=esc(mapa(.42+.006*t,.5,1.12-.012*t),veu(.7,.5,.34)); al=min(1,t/.35)
    if t>0:
        z=1+.12*(1-eo(t/.6)); a=cv2.resize(LG,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR); carimba(q,a,(W-a.shape[1])//2,560-a.shape[0]//2,al)
    linha(q,'31.12.2026',128,800,t-.25,900); barra(q,975,t-.35)
    linha(q,'23h59 UTC · 20h59 Brasília',48,1012,t-.45,700)
    linha(q,'worldadventuresociety.org',58,1140,t-.75,800)
    linha(q,fim[0],fim[1],1236,t-.95,600)
    linha(q,'PORTUGUÊS · ENGLISH · ESPAÑOL · FRANÇAIS',28,1330,t-1.15,700,(200,206,214),esp=2)
    if t<.22: q=cv2.addWeighted(q,1,np.full_like(q,255),.9*(1-t/.22),0)
    return q
CENAS=[('c1',3.2,c1)]+[(f'c2{k}',HITS[k][5],c2(k)) for k in range(5)]+[('c3',1.7,c3),('c4',1.7,c4),('c5',1.7,c5),('c6',1.7,c6),('c7',3.9,c7),('c8',4.4,c8)]
