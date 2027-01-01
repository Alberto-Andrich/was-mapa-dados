# Peças de 30/12 ("Falta 1 dia") e 31/12 ("É hoje", "Está no ar"): feed 1080x1350 e story 1080x1920. uso: python3 -B faz.py <pasta> (cria 30/ e 31/)
# Textos em português e inglês, como em 27, 28 e 29. Números: ferramentas/teaser/REGRA-NUMEROS.md (24/12/2026).
import sys,os,math; A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A+'/../2026-12-28'); sys.argv[1:]=sys.argv[1:] or ['.']
import faz as z, numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont
O=sys.argv[1]; W=1080
def globo(lo,la,Rr,cy,H,luz,k,espesso=2):
    q=np.zeros((H,W,3),np.uint8); q[:]=(6,9,16); s=z.FUNDO[:H]; q[:]=s
    z.C.globo(q.ctypes.data,W,H,z.MAPA.ctypes.data,z.MW,z.MH,W/2,cy,Rr,math.radians(lo),math.radians(la),luz)
    l,p=math.radians(lo),math.radians(la); cl,sl,cp,sp=math.cos(l),math.sin(l),math.cos(p),math.sin(p); M=np.array([[cl,0,-sl],[-sp*sl,cp,-sp*cl],[cp*sl,sp,cp*cl]]); f=np.zeros((H,W),np.uint8)
    for i,L,n in z.P:
        for s in L:
            v=s@M.T; vis=v[:,2]>.02; xy=np.round(np.stack([W/2+Rr*v[:,0],cy-Rr*v[:,1]],1)*16).astype(np.int32); ed=np.flatnonzero(np.diff(np.r_[0,vis.astype(np.int8),0]))
            for x,y in zip(ed[::2],ed[1::2]):
                if y-x>1: cv2.polylines(f,[xy[x:y]],False,190,espesso,cv2.LINE_AA,4)
    b=cv2.GaussianBlur(f,(0,0),11); q=cv2.add(q,cv2.merge([cv2.convertScaleAbs(b,alpha=c/255*.8*k) for c in z.OURO])); a=(f.astype(np.float32)*k/255)[...,None]*.9
    return (q*(1-a)+np.float32(z.OURO)*a).astype(np.uint8)
def logo(q,t,y,x=None):
    L=np.array(z.LOGO.resize((t,t),Image.LANCZOS)); x=(W-t)//2 if x is None else x; a=L[...,3:]/255.; q[y:y+t,x:x+t]=(q[y:y+t,x:x+t]*(1-a)+L[...,:3]*a).astype(np.uint8)
BR=(255,255,255); CZ=(225,229,234); AM=(255,205,120); M=80
def poe(q,s,t,p,x,y,cor=BR,anc='ma',m=W-2*M):  # texto que nunca passa da margem; y = topo da linha (ou meio, com anc 'lm')
    f=ImageFont.truetype(z.MONT,t); f.set_variation_by_axes([p])
    while f.getlength(s)>m: t-=1; f=ImageFont.truetype(z.MONT,t); f.set_variation_by_axes([p])
    im=Image.fromarray(q); ImageDraw.Draw(im).text((x,y),s,font=f,fill=cor,anchor=anc); q[:]=np.asarray(im)
def cen(q,s,t,p,y,cor=BR): poe(q,s,t,p,W//2,y,cor)
def barra(q,y,x=None): x=W//2-75 if x is None else x; q[y:y+10,x:x+150]=(185,0,0)
def pe(q,y0,y1,f):  # escurece de y0 a y1, para o texto do pé
    y=np.clip((np.arange(q.shape[0])-y0)/(y1-y0),0,1); q[:]=(q*(1-f*y)[:,None,None]).astype(np.uint8)
def sal(q,n): os.makedirs(os.path.dirname(f'{O}/{n}'),exist_ok=True); Image.fromarray(q).save(f'{O}/{n}.jpg',quality=92,subsampling=0)
D='20h59 em Brasília · 23:59 UTC'; U='www.worldadventuresociety.org'; CR='Mapa · Map: WAS, NASA, Natural Earth'
N=(('500+','exploradores e aventureiros','explorers and adventurers'),('500+','destinos de aventura','adventure destinations'),('500+','livros','books'),('10.500+','áreas protegidas','protected areas'),
('300+','rotas e caminhos','routes and trails'),('200+','países e territórios com|telefones de emergência','countries and territories|with emergency numbers'),('4','idiomas, com conteúdo próprio','languages, with original content'))
def lista(q,y,passo,t):  # os sete números: número à esquerda, português e inglês à direita; linha com texto dividido em dois é mais alta
    for i,(n,a,b) in enumerate(N):
        a,b=a.split('|'),b.split('|'); h=passo+(len(a)-1)*50; L=[(x,33,700,BR,38) for x in a]+[(x,28,500,CZ,34) for x in b]; c=y+h//2-sum(l[4] for l in L)//2; poe(q,n,t,900,M-3,y+h//2,BR,'lm')
        for x,k,p,cor,al in L: poe(q,x,k,p,470,c+al//2,cor,'lm',W-M-470); c+=al
        y+=h
        if i<len(N)-1: q[y-1:y+1,M:W-M]=(48,58,70)
def numeros(tit,en,n):
    H=1350; q=globo(-30,14,470,H/2+40,H,.16,.10); poe(q,'WORLD ADVENTURE SOCIETY',26,700,M,76,BR,'la'); poe(q,'2/2',34,800,W-M,70,BR,'ra')
    poe(q,tit,92,900,M-3,140,BR,'la'); poe(q,en,38,500,M,252,CZ,'la'); barra(q,322,M); lista(q,346,109,82)
    poe(q,U,46,800,M,1186,AM,'la'); poe(q,CR,26,500,M,1262,CZ,'la'); sal(q,n)
for H,suf in ((1350,'01'),(1920,'story')):
    S=H==1920; o=230 if S else 0
    q=globo(-42,8,760,H+(330 if not S else 110),H,.95,.8); pe(q,H-420 if not S else 1330,H-130 if not S else 1530,.88)
    logo(q,180,64+o); cen(q,'Falta',84,800,258+o); cen(q,'1 dia',240,900,330+o); cen(q,'One day to go',46,600,616+o,CZ); barra(q,692+o); cen(q,'O novo portal da WAS abre amanhã',50,700,724+o); cen(q,'The new WAS website opens tomorrow',38,500,792+o,CZ); cen(q,'31.12.2026 · '+D,38,700,852+o)
    y=1186 if not S else 1470; cen(q,U,52,800,y); cen(q,CR,26,500,y+80,CZ); sal(q,'30/WAS-falta-1-dia-'+suf)
    q=globo(-30,14,470 if not S else 500,H/2+(40 if not S else 0),H,.30,.26); logo(q,180,64+o); cen(q,'É hoje',214,900,262+o); cen(q,'It is today',50,600,528+o,CZ); barra(q,618+o); cen(q,'20h59',170,900,650+o); cen(q,'em Brasília · 23:59 UTC',46,700,850+o)
    cen(q,'O novo portal da WAS',50,700,950+o); cen(q,'abre para o mundo',50,700,1010+o); cen(q,'The new WAS website opens to the world',38,500,1082+o,CZ); cen(q,U,52,800,1172+o,AM); cen(q,CR,26,500,1262+o,CZ); sal(q,'31/WAS-e-hoje-'+suf)
    q=globo(-30,14,470 if not S else 500,H/2+(40 if not S else 0),H,.36 if not S else .20,.30 if not S else .12)
    if not S:
        logo(q,200,90); cen(q,'Está no ar',168,900,340); cen(q,'It is live',56,600,556,CZ); barra(q,656); cen(q,'O novo portal da WAS',56,700,700); cen(q,'abriu para o mundo',56,700,768); cen(q,'The new WAS website is open to the world',38,500,850,CZ)
        cen(q,'Entre e explore',64,800,970); cen(q,'Come in and explore',40,500,1052,CZ); cen(q,U,52,800,1152,AM); cen(q,CR,26,500,1262,CZ); sal(q,'31/WAS-esta-no-ar-01')
    else:
        logo(q,170,250); cen(q,'Está no ar',150,900,424); cen(q,'It is live',46,600,614,CZ); barra(q,690); lista(q,712,97,76); cen(q,U,52,800,1470,AM); cen(q,CR,26,500,1550,CZ); sal(q,'31/WAS-esta-no-ar-story')
numeros('O QUE ABRE AMANHÃ','What opens tomorrow','30/WAS-falta-1-dia-02')
numeros('O QUE HÁ NO PORTAL','What is on the new website','31/WAS-esta-no-ar-02')
