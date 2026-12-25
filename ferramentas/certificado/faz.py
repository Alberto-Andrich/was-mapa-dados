# Certificado de agradecimento a fotógrafos (WAS), formato 3: a foto aparece INTEIRA, sem corte, num espaço reservado. 23/12/2026, pedido do Alberto 12h15.
# uso: python3 -B faz.py <foto> <autor> <título da foto> <onde aparece no site> <licença> <número> <data> <saída sem extensão>
# A4 deitado, 300 dpi. Serve para foto horizontal, vertical, quadrada e panorâmica. Número: WAS-FT-00.001 a WAS-FT-99.999 (Alberto, 24/12/2026 21h08; o padrão não muda mais). Passe só o número (1 ou 00.001). O 13 nunca é usado.
import sys,os,math
from PIL import Image,ImageDraw,ImageFont
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'))+'/'; foto,nome,tit,onde,lic,num,data,sai=sys.argv[1:9]
nn=int(num.upper().replace('WAS-FT-','').replace('.',''))
if not 1<=nn<=99999 or nn==13: sys.exit('número fora do padrão (1 a 99.999, sem o 13)')
num=f'WAS-FT-{nn//1000:02d}.{nn%1000:03d}'
W,H=3508,2480; FUNDO=(10,17,34); RED=(170,12,12); VM=(224,48,48); BR=(255,255,255); TX=(226,230,235); CL=(168,176,186)
MONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def ft(t,w): f=ImageFont.truetype(MONT,t); f.set_variation_by_axes([w]); return f
def lt(e,t): return ImageFont.truetype(R+'ferramentas/certificado/fontes/Lato-%s.ttf'%e,t)
def cabe(s,t,w,m):
    while ft(t,w).getlength(s)>m: t-=2
    return ft(t,w)
c=Image.new('RGB',(W*2,H*2),FUNDO); dc=ImageDraw.Draw(c)
for (ox,oy,r0,n) in ((W*1.0,-H*.10,640,8),(-W*.03,H*1.08,420,6)):
    for k in range(n):
        r=r0+k*160; dc.line([((ox+(r+36*math.sin(3*t+k*.5))*1.35*math.cos(t))*2,(oy+(r+36*math.sin(3*t+k*.5))*math.sin(t))*2) for t in (j*math.pi/180 for j in range(0,362,2))],fill=(32,44,68),width=7)
q=c.resize((W,H),Image.LANCZOS); d=ImageDraw.Draw(q)
d.rectangle((105,105,W-105,H-165),outline=(80,94,116),width=4); d.rectangle((133,133,W-133,H-193),outline=RED,width=4)
# foto inteira
im=Image.open(foto).convert('RGB'); X0,Y0,BW,BH=260,270,1560,1400; e=min(BW/im.width,BH/im.height); fw,fh=round(im.width*e),round(im.height*e)
fx=X0+(BW-fw)//2; fy=Y0+(BH-fh)//2; M=16
d.rectangle((fx-M,fy-M,fx+fw+M-1,fy+fh+M-1),fill=(240,242,245)); q.paste(im.resize((fw,fh),Image.LANCZOS),(fx,fy))
cx=X0+BW/2
def cen(m,y,s,f,c): d.text((m-f.getlength(s)/2,y),s,font=f,fill=c)
s='“'+tit+'”'; cen(cx,fy+fh+44,s,cabe(s,40,700,BW),BR); s='© '+nome+' · '+lic; cen(cx,fy+fh+100,s,cabe(s,32,500,BW),CL)
x0=1950; L=W-260-x0; mid=x0+L/2
def logo(a,s,m,y):
    lg=Image.open(R+'v1/teaser/img/'+a).convert('RGBA'); lg=lg.crop(lg.getbbox()); lg=lg.resize((s,round(lg.height*s/lg.width)),Image.LANCZOS); q.paste(lg,(round(m-s/2),round(y)),lg); return lg.height
logo('5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-1600.webp',320,mid,215)
def esp(m,y,s,f,c,e):
    x=m-(sum(f.getlength(k)+e for k in s)-e)/2
    for k in s: d.text((x,y),k,font=f,fill=c); x+=f.getlength(k)+e
T='Certificate of Appreciation'; cen(mid,580,T,cabe(T,96,600,L),BR); esp(mid,712,'PHOTOGRAPHY',ft(38,700),VM,12); d.rectangle((mid-210,786,mid+210,789),fill=(110,119,130))
cen(mid,850,'The World Adventure Society presents this certificate to',lt('Regular',46),CL); f=cabe(nome,108,700,L); cen(mid,925,nome,f,BR); d.rectangle((mid-130,1085,mid+130,1097),fill=RED)
def par(y,txt,f,lh,c):
    lin=[];cur=''
    for p in txt.split():
        if f.getlength((cur+' '+p).strip())>L: lin.append(cur);cur=p
        else: cur=(cur+' '+p).strip()
    for l in lin+[cur]: cen(mid,y,l,f,c); y+=lh
    return y
y=par(1150,f'for the photograph “{tit}”, chosen for its beauty and quality to illustrate {onde} on the World Adventure Society website.',lt('Regular',50),72,TX)
y=par(y+26,'By sharing your work freely, you help bring adventure, science and exploration to readers around the world. Thank you.',lt('Italic',46),66,CL)
assert y<1860,('texto longo',y)
h2=logo('5cb5ef6c6cf2f5ca394d36e0_logo_WAS_2-B-1600.webp',330,W/2,1905); esp(W/2,1905+h2+20,'EST. 2016',ft(28,600),CL,6)
yb=2030
# assinatura do Alberto: PNG transparente, caminho em WAS_ASSINATURA. NUNCA guardar no repositório, que é público.
ass=os.environ.get('WAS_ASSINATURA')
if ass:
    a=Image.open(ass).convert('RGBA'); a=a.crop(a.getbbox()); e=min(744/a.width,228/a.height); a=a.resize((round(a.width*e),round(a.height*e)),Image.LANCZOS)
    branca=Image.new('RGBA',a.size,(238,242,248,255)); branca.putalpha(a.getchannel('A')); q.paste(branca,(X0+110,yb+20-a.height),branca)
d.line((X0,yb,X0+760,yb),fill=(190,197,205),width=4); d.text((X0,yb+22),'Alberto Andrich',font=ft(40,700),fill=BR); d.text((X0,yb+80),'Founder, World Adventure Society',font=lt('Regular',36),fill=CL)
def dr(y,s,f,c): d.text((W-X0-f.getlength(s),y),s,font=f,fill=c)
dr(yb-36,data,ft(40,700),BR); dr(yb+22,'No. '+num,lt('Regular',36),CL); dr(yb+68,'worldadventuresociety.org',lt('Regular',36),CL)
esp(W/2,H-140,'WORLD ADVENTURE SOCIETY · FOUNDED IN 2016',ft(26,600),CL,5)
cen(W/2,H-92,'A token of thanks. It does not change the licence or rights of the photograph, nor imply endorsement by its author.',lt('Regular',30),CL)
q.save(sai+'.png'); q.save(sai+'.pdf',resolution=300,quality=93)
