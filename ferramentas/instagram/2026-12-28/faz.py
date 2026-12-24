# Reel 28/12/2026: "As grandes viagens da história num só mapa". 1080x1920, 30 fps. uso: python3 -B faz.py <pasta> [quadro t1 t2 ...]
import sys,os,json,math,re,ctypes,subprocess,multiprocessing as mp
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont
A=os.path.dirname(os.path.abspath(__file__)); R0=os.path.abspath(A+'/../../..')+'/'; W,H,F=1080,1920,30
if not os.path.exists('/tmp/globo.so'): subprocess.run(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC',A+'/globo.c','-o','/tmp/globo.so','-lm'],check=True)
C=ctypes.CDLL('/tmp/globo.so'); MAPA=np.array(Image.open(R0+'v1/mapa-visao-mundial-4096.jpg').convert('RGB')); MH,MW=MAPA.shape[:2]
f32=ctypes.c_float; C.globo.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_void_p,ctypes.c_int,ctypes.c_int]+[f32]*6
# (id, ano mostrado, título, quem, lon, lat do centro, raio)
DEST=[('marcopolo','1271','Rota da Seda','Marco Polo',72,34,520,'The Silk Road'),('colombo','1492','Travessia do Atlântico','Cristóvão Colombo',-42,24,520,'Columbus crosses the Atlantic'),
('magalhaes','1519','Primeira volta ao mundo','Magalhães e Elcano',-118,-14,500,'First voyage around the world'),('cook','1768','Mares do Sul','James Cook',-190,-24,500,'The South Seas'),
('darwin','1831','A volta do Beagle','Charles Darwin',-68+0,-28,520,'The voyage of the Beagle'),('amundsen','1911','Polo Sul','Roald Amundsen',-160,-72,620,'The South Pole'),
('kontiki','1947','Kon-Tiki, de jangada','Thor Heyerdahl',-112,-12,560,'Kon-Tiki, by raft'),('rotapolar','2022','Rota Polar, à vela no Ártico','Beto Pandiani e Igor Bely',-105,68,620,'Under sail in the Arctic')]
T0,DW=1.7,1.62; TF=T0+DW*len(DEST); FIM=TF+3.4; TOT=FIM+4.3
rot=json.load(open(R0+'v1/mapa-rotas.json'))['rotas']; NR=len(rot)
def ano(r):
    p=r['per']; m=re.search(r'(\d{3,4})',p)
    if m: a=int(m.group(1)); return -a if re.search(r'a\.\s?C',p) else a
    m=re.search(r'\d{3,4}',r['n']); return int(m.group()) if m else 0
anos=[int(d[1]) for d in DEST]; did={d[0]:i for i,d in enumerate(DEST)}; g=[[] for _ in range(len(DEST)+1)]; ini={}
for r in rot:
    a=ano(r)
    if r['id'] in did: ini[r['id']]=(T0+DW*did[r['id']]+.05,1.15); continue
    g[sum(a>=x for x in anos)].append((a,r['id']))
for i,l in enumerate(g):
    l.sort(); t0=(.5 if i==0 else T0+DW*(i-1)+.5); dur=(1.3 if i==0 else DW)
    for k,(a,i_) in enumerate(l): ini[i_]=(t0+dur*k/max(1,len(l)),.9)
P=[]
for r in rot:
    seg=r['pts']; seg=seg if isinstance(seg[0][0],(list,tuple)) else [seg]
    L=[]
    for s in seg:
        q=np.radians(np.array([x[:2] for x in s],dtype=np.float64)); 
        if len(q)<2: continue
        lo,la=q[:,0],q[:,1]; v=np.stack([np.cos(la)*np.sin(lo),np.sin(la),np.cos(la)*np.cos(lo)],1); o=[v[0]]
        for a,b in zip(v[:-1],v[1:]):
            w=math.acos(max(-1,min(1,a@b))); n=max(1,int(w/math.radians(1.2)))
            for k in range(1,n+1):
                f=k/n; o.append((math.sin((1-f)*w)*a+math.sin(f*w)*b)/math.sin(w) if w>1e-6 else b)
        L.append(np.array(o))
    if L: P.append((r['id'],L,sum(map(len,L))))
def suave(x): x=min(1,max(0,x)); return x*x*x*(x*(6*x-15)+10)
def cam(t):
    K=[(0,95,30,470)]+[(T0+DW*i+.35,d[4],d[5],d[6]) for i,d in enumerate(DEST)]
    if t>=TF-.15: b=K[-1]; u=t-(TF-.15); e=suave(u/1.8); return b[1]+(-40-b[1])*e+max(0,u-.9)*9*min(1,max(0,u-.9)/1.0), b[2]+(12-b[2])*e, b[3]+(490-b[3])*e
    for a,b in zip(K[:-1],K[1:]):
        if t<b[0]:
            e=suave((t-(b[0]-1.0))/1.0) if a[0]>0 else suave(t/b[0]); return tuple(a[j]+(b[j]-a[j])*e+(1.5*(t-a[0]) if j==1 and 0 else 0) for j in (1,2,3))
    return K[-1][1:]
rng=np.random.default_rng(4); FUNDO=np.zeros((H,W,3),np.uint8); FUNDO[:]=(6,9,16)
for _ in range(520):
    x,y=rng.integers(0,W),rng.integers(0,H); b=int(rng.integers(40,170)); cv2.circle(FUNDO,(int(x),int(y)),int(rng.random()<.12)+1,(b,b,min(255,b+18)),-1,cv2.LINE_AA)
MONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'; _t={}
def txt(s,t,p,cor=(255,255,255),esp=0):
    k=(s,t,p,cor,esp)
    if k not in _t:
        f=ImageFont.truetype(MONT,t); f.set_variation_by_axes([p]); w=int(sum(f.getlength(c)+esp for c in s))+20; a,d=f.getmetrics(); im=Image.new('L',(w,a+d+8)); dr=ImageDraw.Draw(im)
        if esp:
            x=6
            for c in s: dr.text((x,2),c,font=f,fill=255); x+=f.getlength(c)+esp
        else: dr.text((6,2),s,font=f,fill=255)
        _t[k]=np.array(im)
    return _t[k]
def cola(q,m,cor,x,y,al):
    if al<=0: return
    h,w=m.shape; x,y=int(x),int(y); x0,x1,y0,y1=max(0,x),min(W,x+w),max(0,y),min(H,y+h); a=m[y0-y:y1-y,x0-x:x1-x].astype(np.float32)[...,None]/255*min(1,al); r=q[y0:y1,x0:x1]; r[:]=(r*(1-a)+np.float32(cor)*a).astype(np.uint8)
def cen(q,s,t,p,y,al,cor=(255,255,255),esp=0,dy=0): m=txt(s,t,p,cor,esp); cola(q,m,cor,(W-m.shape[1])/2,y+dy,al)
def io(t,a,b,e=.28,s=.22): return min(1,max(0,(t-a)/e))*min(1,max(0,(b-t)/s))
LOGO=Image.open(R0+'v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-1600.webp').convert('RGBA').resize((330,330),Image.LANCZOS); LA=np.array(LOGO)
OURO=(255,190,70); FOGO=(255,92,52)
def quadro(t):
    q=FUNDO.copy(); lo,la,Rr=cam(t); cy=1085+max(0,Rr-500)*.9; fin=suave((t-FIM)/.6); luz=suave(t/.7)*(1-.72*fin); C.globo(q.ctypes.data,W,H,MAPA.ctypes.data,MW,MH,W/2,cy,Rr,math.radians(lo),math.radians(la),luz)
    l,p=math.radians(lo),math.radians(la); cl,sl,cp,sp=math.cos(l),math.sin(l),math.cos(p),math.sin(p)
    M=np.array([[cl,0,-sl],[-sp*sl,cp,-sp*cl],[cp*sl,sp,cp*cl]]); cam_=np.zeros((H//2,W//2,3),np.uint8); frente=np.zeros((H,W),np.uint8); quente=np.zeros((H,W),np.uint8); cab=[]
    for i,L,n in P:
        a,d=ini[i]; u=(t-a)/d
        if u<=0: continue
        m=int(n*(1-(1-min(1,u))**2)); hot=i in did and t<a+DW*1.0; alvo=quente if hot else frente; rec=max(0,1-(t-a-d)/1.2) if u>1 else 1
        for s in L:
            if m<=1: break
            v=s[:m]@M.T; m-=len(s); vis=v[:,2]>.02; xy=np.round(np.stack([W/2+Rr*v[:,0],cy-Rr*v[:,1]],1)*16).astype(np.int32)
            ed=np.flatnonzero(np.diff(np.r_[0,vis.astype(np.int8),0])); 
            for x,y in zip(ed[::2],ed[1::2]):
                if y-x>1: cv2.polylines(alvo,[xy[x:y]],False,255 if hot else int(120+110*rec),6 if hot else 2,cv2.LINE_AA,4)
            if m<=0 and hot and vis[-1] and u<1: cab.append(xy[-1]/16)
    k=1-.75*fin; br=cv2.resize(cv2.GaussianBlur(cv2.resize(frente,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),3),(W,H)); bq=cv2.resize(cv2.GaussianBlur(cv2.resize(quente,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),5),(W,H))
    for m,cor,g_ in ((br,OURO,.9),(bq,FOGO,1.5)): q=cv2.add(q,cv2.merge([cv2.convertScaleAbs(m,alpha=c/255*g_*k) for c in cor]))
    for m,cor in ((frente,OURO),(quente,(255,120,84))):
        aa=(m.astype(np.float32)*k/255)[...,None]; q=(q*(1-aa*.92)+np.float32(cor)*aa*.92).astype(np.uint8)
    for x,y in cab: cv2.circle(q,(int(x),int(y)),13,(255,255,255),-1,cv2.LINE_AA)
    a=io(t,.12,T0+.1); cen(q,'As grandes viagens da história',58,800,262,a,dy=18*(1-a)); a=io(t,.42,T0+.1); cen(q,'num só mapa',104,800,330,a,dy=18*(1-a)); cen(q,'History’s great journeys on a single map',38,600,470,a,(225,229,234),dy=18*(1-a))
    for i,d in enumerate(DEST):
        s=T0+DW*i; e=s+DW; a=io(t,s+.06,e+.04,.2,.16)
        if a>0: cen(q,d[1],176,800,196,a); cen(q,d[2],56,700,404,a,dy=14*(1-a)); cen(q,d[7],38,600,470,a,(225,229,234),dy=14*(1-a)); cen(q,d[3],36,600,522,a,(255,205,120))
    s=TF+.1; a=io(t,s,FIM+.1); cen(q,f'{NR//100*100}+ rotas',150,800,196,a,dy=20*(1-a)); a=io(t,s+.35,FIM+.1); cen(q,'mais de 2.300 anos de viagens',50,700,382,a); cen(q,'300+ routes · over 2,300 years of journeys',38,600,456,a,(225,229,234)); 
    if fin>0:
        a=fin; al=(LA[...,3:]/255.*a).astype(np.float32); x,y=(W-330)//2,420; q[y:y+330,x:x+330]=(q[y:y+330,x:x+330]*(1-al)+LA[...,:3]*al).astype(np.uint8)
        a=io(t,FIM+.35,99); cen(q,'Mapa da Aventura',88,800,812,a,dy=16*(1-a)); a=io(t,FIM+.6,99); cen(q,'no novo portal da WAS',50,600,918,a); cen(q,'The Adventure Map, on the new WAS website',36,500,984,a,(225,229,234))
        a=io(t,FIM+.95,99); w=int(180*a); q[1052:1062,(W-w)//2:(W+w)//2]=(185,0,0); cen(q,'31.12.2026',132,800,1086,a); cen(q,'20h59 em Brasília · 23:59 UTC',44,600,1254,a); a=io(t,FIM+1.3,99); cen(q,'worldadventuresociety.org',54,700,1362,a); cen(q,'Mapa · Map: WAS, NASA, Natural Earth',30,500,1466,a,(215,221,229))
    return q
def parte(a):
    k,i0,i1,o=a; n=f'{o}/p{k}'; p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',n+'.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(i0,i1): p.stdin.write(quadro(i/F).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(n+'.tmp.mp4',n+'.mp4')
if __name__=='__main__':
    o=sys.argv[1]; cv2.setNumThreads(1)
    if len(sys.argv)>2:
        for t in sys.argv[3:]: Image.fromarray(quadro(float(t))).save(f'{o}/q{t}.png')
    else:
        N=round(TOT*F); m=N//2
        with mp.get_context('fork').Pool(2) as p: p.map(parte,[(0,0,m,o),(1,m,N,o)])
        open(o+'/l.txt','w').write("file 'p0.mp4'\nfile 'p1.mp4'\n")
    print('duração',TOT,'rotas',NR,len(P))
