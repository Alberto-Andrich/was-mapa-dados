import json,math,cairocffi as cairo,numpy as np,cv2
R='/home/claude/was-mapa-dados/v1/'
img=cv2.imread(R+'mapa-visao-mundial-4096.jpg')  # Patterson, -180..180, 90..-90
H0,W0=img.shape[:2]
PAT=lambda f:f*(1.0148+f**4*(0.23185+f*f*(-0.14499+f*f*0.02406)))
YM=PAT(math.pi/2)
L0=-168.0  # longitude da borda esquerda
TOP=84.5
OW=4800; OH=round(OW/1.974)
S=W0/360.0  # px por grau na fonte
sc=OW/W0;ybot=(YM-PAT(math.radians(-77.5)))/(2*YM)*H0;ytop=ybot-(OW/1.974)/sc
import sys;print('top lat aprox',math.degrees(__import__('math').asin(0)))
sc=OW/W0
# rola a imagem para comecar em L0
sh=int(round((L0+180)*S))
base=np.concatenate([img[:,sh:],img[:,:sh]],axis=1)
hsrc=OH/sc
crop=base[int(round(ytop)):int(round(ytop+hsrc))]
lat_bot=None
out=cv2.resize(crop,(OW,OH),interpolation=cv2.INTER_AREA)
out=cv2.convertScaleAbs(out,alpha=0.92,beta=-6)
def XY(lon,lat):
    x=((lon-L0)%360)*S*sc
    y=((YM-PAT(math.radians(max(-90,min(90,lat)))))/(2*YM)*H0-ytop)*sc
    return x,y
# cairo por cima
rgba=cv2.cvtColor(out,cv2.COLOR_BGR2BGRA)
surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,OW,OH)
buf=np.ndarray((OH,OW,4),np.uint8,buffer=surf.get_data());buf[:]=rgba;surf.mark_dirty()
c=cairo.Context(surf);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND)
U=OW/2400
COR={'RM':(0.37,0.78,1),'RT':(1,0.81,0.42),'RA':(1,0.56,0.69),'RH':(0.88,0.66,0.43)}
rot=json.load(open(R+'mapa-rotas.json'))['rotas']
def linha(pts):
    segs=[];cur=[];px=None
    for lon,lat in [(p[0],p[1]) for p in pts]:
        x,y=XY(lon,lat)
        if px is not None and abs(x-px)>OW/2:
            segs.append(cur);cur=[]
        cur.append((x,y));px=x
    segs.append(cur);return [s for s in segs if len(s)>1]
for passo in (0,1):
    for r in rot:
        col=COR.get(r.get('c'),(1,1,1))
        for s in linha(r['pts']):
            c.move_to(*s[0])
            for q in s[1:]: c.line_to(*q)
            if passo==0: c.set_source_rgba(0.02,0.03,0.05,0.35);c.set_line_width(2.6*U)
            else:
                c.set_source_rgba(col[0],col[1],col[2],0.55)
                c.set_line_width(1.1*U)
                if r.get('c')=='RA': c.set_dash([4*U,3*U])
            c.stroke();c.set_dash([])
# pontos das camadas
def pts(d,acc):
    if isinstance(d,dict):
        if isinstance(d.get('x'),(int,float)) and isinstance(d.get('y'),(int,float)): acc.append((d['x'],d['y']));return
        for v in d.values(): pts(v,acc)
    elif isinstance(d,list):
        for v in d: pts(v,acc)
CAT={'mapa-cumes-v1.json':'#eef2f6','mapa-vulcoes-v2.json':'#ff6a2b','mapa-fauna-ativ-v1.json':'#ffb38a','mapa-naufragios-v1.json':'#e8c77a','mapa-cavernas-v3.json':'#d99bff','mapa-baleias-v1.json':'#7fd6d2','mapa-mergulho-trekking-v1.json':'#ffd23f','mapa-camadas2-v1.json':'#9be15d'}
def hexc(h):return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
n=0
for f,h in CAT.items():
    a=[];pts(json.load(open(R+'mapa-aventura/'+f)),a);col=hexc(h)
    for lon,lat in a:
        x,y=XY(lon,lat)
        if not(0<=y<=OH): continue
        c.arc(x,y,3.4*U,0,7);c.set_source_rgba(0.03,0.04,0.06,0.8);c.fill_preserve() if False else c.fill()
        c.arc(x,y,2.5*U,0,7);c.set_source_rgba(*col,0.95);c.fill();n+=1
# destaques: quadrados vermelhos
a=[];pts(json.load(open(R+'mapa-aventura/mapa-destaques-v1.json')),a)
for lon,lat in a:
    x,y=XY(lon,lat);s=6.5*U
    c.rectangle(x-s/2-1.6*U,y-s/2-1.6*U,s+3.2*U,s+3.2*U);c.set_source_rgb(1,1,1);c.fill()
    c.rectangle(x-s/2,y-s/2,s,s);c.set_source_rgb(0.725,0,0);c.fill()
surf.flush()
arr=np.ndarray((OH,OW,4),np.uint8,buffer=surf.get_data()).copy()
bgr=cv2.cvtColor(arr,cv2.COLOR_BGRA2BGR)
cv2.imwrite('/home/claude/work/capa/mapa-capa-4800.png',bgr)
print(OW,OH,n,len(a),'ytop',ytop)
