# Certificado de agradecimento a fotógrafos (WAS), A4 deitado, 300 dpi, em inglês. 23/12/2026, pedido do Alberto 11h51.
# uso: python3 faz.py <foto> <nome do fotógrafo> <título da foto> <onde aparece no site> <licença> <número> <data> <saída sem extensão> [foco horizontal 0-1]
import sys,os,glob
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))+'/'; foto,nome,tit,onde,lic,num,data,sai=sys.argv[1:9]; cx=float(sys.argv[9]) if len(sys.argv)>9 else .5
W,H=3508,2480; FUNDO=(13,17,23); RED=(170,12,12); G='/usr/share/fonts/truetype/google-fonts/ofl/'
MONT=G+'montserrat/Montserrat[wght].ttf'; SERIF='/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf'; SI='/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf'
def ft(p,t,w):
    f=ImageFont.truetype(p,t); f.set_variation_by_axes([w]); return f
q=Image.new('RGB',(W,H),FUNDO); d=ImageDraw.Draw(q)
pw=1330; a=Image.open(foto).convert('RGB'); w,h=a.size; r=pw/H
if w/h>r: cw=round(h*r); x=round(min(max(w*cx-cw/2,0),w-cw)); a=a.crop((x,0,x+cw,h))
else: ch=round(w/r); y=(h-ch)//2; a=a.crop((0,y,w,y+ch))
a=np.asarray(a.resize((pw,H),Image.LANCZOS)).astype(float); y=np.linspace(0,1,H); a*=(1-.62*np.clip((y-.80)/.20,0,1))[:,None,None]; q.paste(Image.fromarray(a.astype(np.uint8)),(0,0)); d.rectangle((pw,0,pw+16,H),fill=RED)
def cabe(p,s,t,w,m):
    while ft(p,t,w).getlength(s)>m: t-=2
    return ft(p,t,w)
f=cabe(MONT,'“'+tit+'”',46,700,pw-200); d.text((100,H-190),'“'+tit+'”',font=f,fill='white'); s='© '+nome+' · '+lic; d.text((100,H-122),s,font=cabe(MONT,s,38,500,pw-200),fill=(232,235,239))
# 23/12 12h05: fundo escuro, molduras, curvas de nível e segundo logo, no padrão do certificado do Conselho Editorial
LATO=R+'ferramentas/certificado/fontes/Lato-%s.ttf'; BR=(255,255,255); TX=(226,230,235); CL=(168,176,186); VM=(224,48,48)
def lt(e,t): return ImageFont.truetype(LATO%e,t)
B=pw+16; PX=W-B
c=Image.new('RGB',(PX*2,H*2),FUNDO); dc=ImageDraw.Draw(c)
import math
for (ox,oy,r0,n) in ((PX*1.02,-H*.12,520,7),(-PX*.06,H*1.08,360,5)):
    for k in range(n):
        r=r0+k*150; dc.line([((ox+(r+36*math.sin(3*t+k*.5))*1.35*math.cos(t))*2,(oy+(r+36*math.sin(3*t+k*.5))*math.sin(t))*2) for t in (j*math.pi/180 for j in range(0,362,2))],fill=(30,37,46),width=6)
q.paste(c.resize((PX,H),Image.LANCZOS),(B,0)); d.rectangle((pw,0,pw+16,H),fill=RED)
d.rectangle((B+90,90,W-90,H-210),outline=(74,84,96),width=4); d.rectangle((B+118,118,W-118,H-238),outline=RED,width=4)
x0=B+220; L=W-220-x0; mid=B+PX/2
def logo(a,s,y):
    lg=Image.open(R+'v1/teaser/img/'+a).convert('RGBA'); lg=lg.crop(lg.getbbox()); lg=lg.resize((s,round(lg.height*s/lg.width)),Image.LANCZOS); q.paste(lg,(round(mid-s/2),round(y)),lg); return lg.height
logo('5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-1600.webp',330,185)
def ce(y,s,f,c=TX): d.text((mid-f.getlength(s)/2,y),s,font=f,fill=c)
def esp(y,s,f,c,e):
    x=mid-(sum(f.getlength(k)+e for k in s)-e)/2
    for k in s: d.text((x,y),k,font=f,fill=c); x+=f.getlength(k)+e
T='Certificate of Appreciation'; ce(560,T,cabe(MONT,T,112,600,L),BR); esp(712,'PHOTOGRAPHY',ft(MONT,40,700),VM,12); d.rectangle((mid-230,790,mid+230,793),fill=(110,119,130))
ce(880,'The World Adventure Society presents this certificate to',lt('Regular',48),CL); ce(955,nome,cabe(MONT,nome,124,700,L),BR); d.rectangle((mid-130,1130,mid+130,1142),fill=RED)
def par(y,txt,f,lh,c=TX):
    lin=[];cur=''
    for p in txt.split():
        if f.getlength((cur+' '+p).strip())>L: lin.append(cur);cur=p
        else: cur=(cur+' '+p).strip()
    for l in lin+[cur]: ce(y,l,f,c); y+=lh
    return y
y=par(1200,f'for the photograph “{tit}”, chosen for its beauty and quality to illustrate {onde} on the World Adventure Society website.',lt('Regular',54),76)
y=par(y+26,'By sharing your work freely, you help bring adventure, science and exploration to readers around the world. Thank you.',lt('Italic',50),70,CL)
assert y<1690,('texto longo',y)
h2=logo('5cb5ef6c6cf2f5ca394d36e0_logo_WAS_2-B-1600.webp',330,1775); esp(1775+h2+24,'EST. 2016',ft(MONT,30,600),CL,6)
yb=1990; lw=560; d.line((x0,yb,x0+lw,yb),fill=(190,197,205),width=4); d.text((x0,yb+24),'Alberto Andrich',font=ft(MONT,40,700),fill=BR); d.text((x0,yb+82),'Founder',font=lt('Regular',36),fill=CL); d.text((x0,yb+128),'World Adventure Society',font=lt('Regular',36),fill=CL)
def dr(y,s,f,c): d.text((x0+L-f.getlength(s),y),s,font=f,fill=c)
dr(yb+24,data,ft(MONT,40,700),BR); dr(yb+82,'No. '+num,lt('Regular',36),CL); dr(yb+128,'worldadventuresociety.org',lt('Regular',36),CL)
esp(H-170,'WORLD ADVENTURE SOCIETY · FOUNDED IN 2016',ft(MONT,28,600),CL,5)
n='A token of thanks. It does not change the licence or rights of the photograph, nor imply endorsement by its author.'; f=lt('Regular',30)
while f.getlength(n)>PX-200: f=lt('Regular',f.size-1)
ce(H-112,n,f,CL)
q.save(sai+'.png'); q.save(sai+'.pdf',resolution=300,quality=93)
