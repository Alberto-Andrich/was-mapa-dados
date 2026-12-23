# Carrossel "10 anos em 10 imagens" (Instagram, 23/12/2026). 1080x1350. python3 faz.py <pasta de saída>
import sys,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'; O=sys.argv[1]; W,H=1080,1350; RED=(185,0,0)
A=R+'ferramentas/baixar/arquivos/'
F=[('5ca2c0b315e9ae837b6e04dd_aa_20170604_060204.webp',.60,'Via Láctea sobre o Salar de Uyuni','Milky Way over the Uyuni Salt Flat','BOLÍVIA · 2017'),
('6b089fcfa88e59e2b7396903_ipn-onca-tronco.webp',.40,'Onça-pintada no Pantanal Mato-Grossense','Jaguar in the Pantanal','BRASIL · BRAZIL'),
('5ca36e2aab12cd1961bd6c13_aa_20160307_093053-3.webp',.5,'Fervedouro no Jalapão','Crystal-clear spring in Jalapão','BRASIL · BRAZIL · 2016'),
('6b08707faf8603712b0c910e_64b7fd1433321ff535ae651e_aa_20170603_174849-2.jpeg',.60,'Acampamento no Salar de Uyuni','Camp on the Uyuni Salt Flat','BOLÍVIA · 2017'),
('5ca377dbbd0509e76e0e032f_aa_20180502_174626-3.webp',.68,'Fim de tarde nas dunas do Jalapão','Sunset at the Jalapão dunes','BRASIL · BRAZIL · 2018'),
('5ca36fd1af774ac1de28dbbf_aa_20160308_153318.webp',.42,'Cachoeira no Jalapão','Waterfall in Jalapão','BRASIL · BRAZIL · 2016'),
('5ca2bdb33aece2e1708c6ced_aa_20170603_124603.webp',.5,'Cactos gigantes em Uyuni','Giant cacti in Uyuni','BOLÍVIA · 2017'),
('5ca37955db5d2e77bbe991df_aa_20180504_071504-2.webp',.27,'Rafting no Jalapão','Rafting in Jalapão','BRASIL · BRAZIL · 2018'),
('64e62bc2d7a941b67b994788_aa_20160419_172011-3.webp',.30,'Buritis na Lagoa das Araras, Mato Grosso','Buriti palms at Lagoa das Araras','BRASIL · BRAZIL · 2016'),
('5ca2b75a6fab67f4bc477d0f_aa_20170531_175159.webp',.5,'Último sol no Salar de Uyuni','Last light on the Uyuni Salt Flat','BOLÍVIA · 2017')]
def ft(t,p):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',t); f.set_variation_by_axes([p]); return f
def fundo(arq,cx,alto=0,baixo=.78):
    a=Image.open(arq).convert('RGB'); w,h=a.size; cw=round(h*W/H); x=round(min(max(w*cx-cw/2,0),w-cw)); a=a.crop((x,0,x+cw,h)).resize((W,H),Image.LANCZOS)
    y=np.linspace(0,1,H); g=1-baixo*np.clip((y-.66)/.34,0,1)**.8-.55*np.clip((.16-y)/.16,0,1)-alto*np.exp(-((y-.40)/.24)**2)
    return Image.fromarray((np.asarray(a)*np.clip(g,0,1)[:,None,None]).astype(np.uint8))
def esp(d,x,y,s,f,cor,e):
    for c in s: d.text((x,y),c,font=f,fill=cor); x+=f.getlength(c)+e
def cabe(s,t,p,m=W-160):
    while ft(t,p).getlength(s)>m: t-=1
    return ft(t,p)
for i,(arq,cx,pt,en,lu) in enumerate(F,1):
    q=fundo(A+arq,cx,.22 if i==1 else 0); d=ImageDraw.Draw(q)
    if i==1:
        d.text((80,300),'10 ANOS',font=ft(172,900),fill='white'); d.text((80,476),'EM 10 IMAGENS',font=cabe('EM 10 IMAGENS',120,900),fill='white')
        d.rectangle((84,640,234,650),fill=RED); d.text((80,680),'10 years in 10 images',font=ft(56,500),fill='white')
    d.rectangle((80,1096,140,1103),fill=RED); esp(d,80,1122,lu,ft(26,700),(225,228,232),3)
    d.text((80,1164),pt,font=cabe(pt,48,800),fill='white'); d.text((80,1230),en,font=cabe(en,36,500),fill=(235,237,240))
    n=f'{i:02d}/10'; f=ft(30,700); d.text((W-80-f.getlength(n),64),n,font=f,fill='white'); esp(d,80,68,'WORLD ADVENTURE SOCIETY',ft(24,700),'white',2)
    q.save(f'{O}/WAS-10-anos-{i:02d}.jpg',quality=95,subsampling=0)
q=fundo(R+'v1/home/mapa-capa-v2-2400.webp',.42,.75,.9); q=Image.blend(q,Image.new('RGB',(W,H)),.35); d=ImageDraw.Draw(q)
L=Image.open(R+'v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp').convert('RGBA'); L=L.resize((300,round(L.height*300/L.width)),Image.LANCZOS); q.paste(L,((W-300)//2,130),L)
def ce(y,s,t,p,cor='white'): f=cabe(s,t,p); d.text(((W-f.getlength(s))/2,y),s,font=f,fill=cor)
ce(500,'A PRÓXIMA DÉCADA',88,900); ce(600,'COMEÇA EM',88,900); ce(712,'31.12.2026',150,900); d.rectangle((465,908,615,918),fill=RED)
ce(950,'The next decade starts on December 31',38,500); ce(1012,'23h59 UTC · 20h59 Brasília',44,700); ce(1120,'worldadventuresociety.org',54,800); ce(1200,'Link na bio · Link in bio',38,500)
q.save(f'{O}/WAS-10-anos-11.jpg',quality=95,subsampling=0)
