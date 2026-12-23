import cv2, numpy as np, json, math, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/was-mapa-dados/'; W,H,F=1080,1920,30
FT=json.load(open(''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/fotos.json')); RED=(185,0,0)
def rd(p): return np.array(Image.open(p).convert('RGB'))
def sharp(a,k=.45): b=cv2.GaussianBlur(a,(0,0),1.6); return cv2.addWeighted(a,1+k,b,-k,0)
_c={}
def foto(i,cx=.5,cy=.5,folga=1.14):
    k=(i,cx,cy,folga)
    if k not in _c:
        a=rd(R+(FT[str(i)][0] if not isinstance(i,str) else i)); h,w=a.shape[:2]; s=max(W*folga/w,H*folga/h); cw,ch=int(W*folga/s),int(H*folga/s)
        x=int(max(0,min(w-cw,w*cx-cw/2))); y=int(max(0,min(h-ch,h*cy-ch/2))); _c[k]=sharp(cv2.resize(a[y:y+ch,x:x+cw],(int(W*folga),int(H*folga)),interpolation=cv2.INTER_LANCZOS4))
    return _c[k]
def cam(a,z=1.,dx=0.,dy=0.):
    h,w=a.shape[:2]; s=max(W/w,H/h)*z; M=np.float32([[s,0,W/2-(w/2+dx*w)*s],[0,s,H/2-(h/2+dy*h)*s]])
    return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
yy=np.linspace(0,1,H)[:,None]
def veu(forte=.62,meio=.62,base=.18):
    g=base+forte*np.exp(-((yy-meio)/.26)**2)+.45*np.clip((yy-.8)/.2,0,1)+.3*np.clip((.14-yy)/.14,0,1); return np.clip(1-g,0,1).astype(np.float32)
def esc(a,v): return cv2.multiply(a,cv2.merge([np.repeat((v*255).astype(np.uint8),W,1)]*3),scale=1/255)
def fonte(t,peso,fam='Montserrat'):
    if fam=='Lato': return ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/lato/Lato-%s.ttf'%('Bold' if peso>600 else 'Regular'),t)
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',t); f.set_variation_by_axes([peso]); return f
_t={}
def txt(s,t,peso=800,cor=(255,255,255),fam='Montserrat',esp=0):
    k=(s,t,peso,cor,fam,esp)
    if k not in _t:
        f=fonte(t,peso,fam); w=int(sum(f.getlength(c)+esp for c in s) if esp else f.getlength(s))+8; asc,des=f.getmetrics(); im=Image.new('L',(w,asc+des+6)); d=ImageDraw.Draw(im)
        if esp:
            x=2
            for c in s: d.text((x,2),c,font=f,fill=255); x+=f.getlength(c)+esp
        else: d.text((2,2),s,font=f,fill=255)
        _t[k]=(np.array(im),cor)
    return _t[k]
def cola(q,m,cor,x,y,al=1.,clip=None,sombra=True):
    h,w=m.shape; x,y=int(round(x)),int(round(y)); y0,y1=max(0,y),min(H,y+h); x0,x1=max(0,x),min(W,x+w)
    if clip: y0,y1=max(y0,clip[0]),min(y1,clip[1])
    if y1<=y0 or x1<=x0 or al<=0: return
    a=m[y0-y:y1-y,x0-x:x1-x].astype(np.float32)/255*al; r=q[y0:y1,x0:x1].astype(np.float32)
    q[y0:y1,x0:x1]=(r*(1-a[...,None])+np.float32(cor)*a[...,None]).astype(np.uint8)
def eo(t): t=min(1,max(0,t)); return 1-(1-t)**4
def linha(q,s,t,y,tt,peso=800,cor=(255,255,255),fam='Montserrat',esp=0,x=None,sai=None):
    """entra subindo por trás de uma máscara; tt = segundos desde a entrada"""
    m,c=txt(s,t,peso,cor,fam,esp); e=eo(tt/.5); xx=(W-m.shape[1])/2 if x is None else x; al=min(1,max(0,tt/.18))
    if sai is not None: al*=1-min(1,max(0,sai/.2))
    cola(q,m,c,xx,y+(1-e)*m.shape[0]*.9,al,(int(y),int(y+m.shape[0])))
    return m.shape[0]
def barra(q,y,tt,w=150,h=10):
    e=eo(tt/.45); k=int(w*e)
    if k>0: q[y:y+h,(W-k)//2:(W+k)//2]=RED
def grava(nome,dur,fn):
    n=round(dur*F); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-vf','scale=out_color_matrix=bt709',nome+'.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(fn(i/F).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(nome+'.tmp.mp4',nome+'.mp4')
