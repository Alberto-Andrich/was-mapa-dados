# Certificado de agradecimento a fotógrafos (WAS), A4 deitado, 300 dpi, em inglês. 23/12/2026, pedido do Alberto 11h51.
# uso: python3 faz.py <foto> <nome do fotógrafo> <título da foto> <onde aparece no site> <licença> <número> <data> <saída sem extensão> [foco horizontal 0-1]
import sys,os,glob
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))+'/'; foto,nome,tit,onde,lic,num,data,sai=sys.argv[1:9]; cx=float(sys.argv[9]) if len(sys.argv)>9 else .5
W,H=3508,2480; PAPEL=(250,247,240); INK=(18,24,32); CZ=(92,98,106); RED=(170,12,12); G='/usr/share/fonts/truetype/google-fonts/ofl/'
MONT=G+'montserrat/Montserrat[wght].ttf'; SERIF=[f for f in glob.glob(G+'playfairdisplay/PlayfairDisplay*wght*.ttf') if 'Italic' not in f][0]; SI=glob.glob(G+'playfairdisplay/PlayfairDisplay-Italic*.ttf')[0]
def ft(p,t,w):
    f=ImageFont.truetype(p,t); f.set_variation_by_axes([w]); return f
q=Image.new('RGB',(W,H),PAPEL); d=ImageDraw.Draw(q)
pw=1330; a=Image.open(foto).convert('RGB'); w,h=a.size; r=pw/H
if w/h>r: cw=round(h*r); x=round(min(max(w*cx-cw/2,0),w-cw)); a=a.crop((x,0,x+cw,h))
else: ch=round(w/r); y=(h-ch)//2; a=a.crop((0,y,w,y+ch))
a=np.asarray(a.resize((pw,H),Image.LANCZOS)).astype(float); y=np.linspace(0,1,H); a*=(1-.62*np.clip((y-.80)/.20,0,1))[:,None,None]; q.paste(Image.fromarray(a.astype(np.uint8)),(0,0)); d.rectangle((pw,0,pw+16,H),fill=RED)
def cabe(p,s,t,w,m):
    while ft(p,t,w).getlength(s)>m: t-=2
    return ft(p,t,w)
f=cabe(MONT,'“'+tit+'”',46,700,pw-200); d.text((100,H-190),'“'+tit+'”',font=f,fill='white'); s='© '+nome+' · '+lic; d.text((100,H-122),s,font=cabe(MONT,s,38,500,pw-200),fill=(232,235,239))
x0=pw+170; L=W-x0-170; mid=x0+L/2
lg=Image.open(R+'v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-1600.webp').convert('RGBA'); s=330; lg=lg.resize((s,round(lg.height*s/lg.width)),Image.LANCZOS); q.paste(lg,(round(mid-s/2),150),lg)
def ce(y,s,f,c=INK): d.text((mid-f.getlength(s)/2,y),s,font=f,fill=c)
def esp(y,s,f,c,e):
    x=mid-(sum(f.getlength(k)+e for k in s)-e)/2
    for k in s: d.text((x,y),k,font=f,fill=c); x+=f.getlength(k)+e
esp(545,'WORLD ADVENTURE SOCIETY',ft(MONT,40,700),INK,9); ce(640,'Certificate of Appreciation',cabe(SERIF,'Certificate of Appreciation',136,700,L)); d.rectangle((mid-90,850,mid+90,860),fill=RED)
ce(915,'presented to',ft(SI,58,400),CZ); ce(1000,nome,cabe(SERIF,nome,150,700,L))
def par(y,txt,f,lh,c=INK):
    lin=[];cur=''
    for p in txt.split():
        if f.getlength((cur+' '+p).strip())>L: lin.append(cur);cur=p
        else: cur=(cur+' '+p).strip()
    for l in lin+[cur]: ce(y,l,f,c); y+=lh
    return y
y=par(1245,f'for the photograph “{tit}”, chosen for its beauty and quality to illustrate {onde} on the World Adventure Society website.',ft(MONT,48,500),76)
par(y+34,'By sharing your work freely, you help bring adventure, science and exploration to readers around the world, in four languages. Thank you.',ft(MONT,48,500),76)
yb=2010; f1=ft(MONT,40,700); f2=ft(MONT,34,500)
d.line((x0,yb,x0+820,yb),fill=INK,width=4); d.text((x0,yb+26),'Alberto Andrich',font=f1,fill=INK); d.text((x0,yb+80),'Founder, World Adventure Society',font=f2,fill=CZ)
def dr(y,s,f,c): d.text((x0+L-f.getlength(s),y),s,font=f,fill=c)
dr(yb+26,data,f1,INK); dr(yb+80,'Certificate No. '+num,f2,CZ)
ce(2290,'worldadventuresociety.org',ft(MONT,36,700),RED)
n='A token of thanks. It does not change the licence or the rights of the photograph, and does not imply endorsement by its author.'; ce(2358,n,cabe(MONT,n,28,500,L),CZ)
q.save(sai+'.png'); q.save(sai+'.pdf',resolution=300,quality=93)
