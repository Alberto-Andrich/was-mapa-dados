# Peças de 30/12 ("Falta 1 dia") e 31/12 ("É hoje", "Está no ar"): feed 1080x1350 e story 1080x1920. uso: python3 -B faz.py <pasta>
import sys,os,math; A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A+'/../2026-12-28'); sys.argv[1:]=sys.argv[1:] or ['.']
import faz as z, numpy as np, cv2
from PIL import Image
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
def logo(q,t,y):
    L=np.array(z.LOGO.resize((t,t),Image.LANCZOS)); x=(W-t)//2; a=L[...,3:]/255.; q[y:y+t,x:x+t]=(q[y:y+t,x:x+t]*(1-a)+L[...,:3]*a).astype(np.uint8)
def cen(q,s,t,p,y,cor=(255,255,255)):
    z.H=q.shape[0]; m=z.txt(s,t,p,cor); z.cola(q,m,cor,(W-m.shape[1])/2,y,1)
def barra(q,y): q[y:y+10,W//2-90:W//2+90]=(185,0,0)
def sal(q,n): Image.fromarray(q).save(f'{O}/{n}.jpg',quality=92,subsampling=0)
D='20h59 em Brasília · 23h59 UTC'; U='worldadventuresociety.org'
for H,suf in ((1350,'feed'),(1920,'story')):
    o=0 if H==1350 else 250
    q=globo(-42,8,760,H+250 if H==1350 else H+20,H,.95,.8); logo(q,190,80+o); cen(q,'Falta',92,800,292+o); cen(q,'1 dia',250,800,370+o); barra(q,700+o); cen(q,'para abrir o novo portal da WAS',50,700,740+o) if H==1350 else (cen(q,'para abrir o novo portal da WAS',50,700,740+o))
    sal(q,f'30-falta-1-dia-{suf}')
    q=globo(-30,14,470 if H==1350 else 500,H/2+(40 if H==1350 else 0),H,.30,.26); logo(q,200,90+o); cen(q,'É hoje',214,800,350+o); barra(q,640+o); cen(q,'20h59',150,800,690+o); cen(q,'horário de Brasília · 23h59 UTC',44,600,880+o); cen(q,'O novo portal da WAS',50,700,1010+o); cen(q,'abre para o mundo',50,700,1076+o); cen(q,U,44,700,1206+o,(255,205,120)); sal(q,f'31-e-hoje-{suf}')
    q=globo(-30,14,470 if H==1350 else 500,H/2+(40 if H==1350 else 0),H,.36,.30); logo(q,200,90+o); cen(q,'Está no ar',168,800,370+o); barra(q,610+o); cen(q,'Mais de 200 exploradores',52,700,680+o); cen(q,'Mais de 300 destinos',52,700,756+o); cen(q,'301 rotas em um só mapa',52,700,832+o); cen(q,'4 idiomas',52,700,908+o); cen(q,'Entre e explore',58,800,1060+o); cen(q,U,54,800,1150+o,(255,205,120)); sal(q,f'31-esta-no-ar-{suf}')
