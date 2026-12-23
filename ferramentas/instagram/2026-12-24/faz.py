# Mensagem de Natal (Instagram, 24/12/2026): post 1080x1350 e story 1080x1920. python3 faz.py <pasta de saída>
import sys,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'; O=sys.argv[1]; RED=(185,0,0)
FOTO=R+'ferramentas/baixar/arquivos/5ca2c0b315e9ae837b6e04dd_aa_20170604_060204.webp'
def ft(t,p):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',t); f.set_variation_by_axes([p]); return f
def faz(W,H,cx,y0,nome,yp):
    a=Image.open(FOTO).convert('RGB'); w,h=a.size; cw=round(h*W/H); x=round(min(max(w*cx-cw/2,0),w-cw)); q=a.crop((x,0,x+cw,h)).resize((W,H),Image.LANCZOS)
    y=np.linspace(0,1,H); m=(y0+230)/H; g=1-.42*np.exp(-((y-m)/.2)**2)-.6*np.clip((y-.72)/.28,0,1)
    q=Image.fromarray((np.asarray(q)*np.clip(g,0,1)[:,None,None]).astype(np.uint8)); d=ImageDraw.Draw(q)
    L=Image.open(R+'v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp').convert('RGBA'); s=170; L=L.resize((s,round(L.height*s/L.width)),Image.LANCZOS); q.paste(L,((W-s)//2,y0-250),L)
    def ce(y,s,t,p,cor='white'):
        while ft(t,p).getlength(s)>W-160: t-=1
        f=ft(t,p); d.text(((W-f.getlength(s))/2,y),s,font=f,fill=cor)
    ce(y0,'FELIZ NATAL',150,900); ce(y0+165,'Merry Christmas',64,600); d.rectangle((W//2-75,y0+278,W//2+75,y0+288),fill=RED)
    ce(y0+325,'Que nunca falte um céu para guiar o caminho.',38,600); ce(y0+385,'May there always be a sky to guide your way.',32,500,(225,229,236))
    ce(yp,'Via Láctea sobre o Salar de Uyuni, Bolívia',28,700); ce(yp+42,'Foto · Photo: Alberto Andrich',26,500,(225,229,236)); ce(yp+82,'World Adventure Society',26,700)
    q.save(f'{O}/{nome}',quality=95,subsampling=0)
faz(1080,1350,.60,390,'WAS-Natal-2026-post.jpg',1170)
faz(1080,1920,.62,640,'WAS-Natal-2026-story.jpg',1560)
