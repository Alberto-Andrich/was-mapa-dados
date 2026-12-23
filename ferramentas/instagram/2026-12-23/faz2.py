# Carrossel "10 anos, 10 imagens", 5 do Alberto e 5 do Alexandre Socci (pedido do Alberto, 20h29) (Instagram, 23/12/2026). 1080x1350. python3 faz.py <pasta de saída>
import sys,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'; O=sys.argv[1]; W,H=1080,1350; RED=(185,0,0)
A=R+'ferramentas/baixar/arquivos/'
F=[('5ca2c0b315e9ae837b6e04dd_aa_20170604_060204.webp', 0.6, 'Via Láctea sobre o Salar de Uyuni', 'Milky Way over the Uyuni Salt Flat', 'BOLÍVIA · 2017', 'Alberto Andrich'),
('6b08701d4471991e841d134a_64b871d40c18691703e49efb_%2540Alexandre.Socci_Svalbard-0606.jpeg', 0.55, 'Céu rosado sobre as geleiras', 'Pink sky over the glaciers', 'SVALBARD, NORUEGA · NORWAY · 2012', 'Alexandre Socci'),
('6b089fcfa88e59e2b7396903_ipn-onca-tronco.webp', 0.4, 'Onça-pintada no Pantanal Mato-Grossense', 'Jaguar in the Pantanal', 'BRASIL · BRAZIL', 'Alberto Andrich'),
('6b08701e4471991e841d144e_5d4f3e08ee94c3f6ef02fdba__MG_9067.jpeg', 0.46, 'Caiaques no Ártico', 'Kayaks in the Arctic', 'SVALBARD, NORUEGA · NORWAY · 2012', 'Alexandre Socci'),
('5ca36e2aab12cd1961bd6c13_aa_20160307_093053-3.webp', 0.5, 'Fervedouro no Jalapão', 'Crystal-clear spring in Jalapão', 'BRASIL · BRAZIL · 2016', 'Alberto Andrich'),
('6b0870224471991e841d158b_5d4f3e588620ae24dc432c29__MG_0187.jpeg', 0.24, 'Com o caiaque no alto da geleira', 'Carrying a kayak along the glacier edge', 'SVALBARD, NORUEGA · NORWAY · 2012', 'Alexandre Socci'),
('6b08707faf8603712b0c910e_64b7fd1433321ff535ae651e_aa_20170603_174849-2.jpeg', 0.6, 'Acampamento no Salar de Uyuni', 'Camp on the Uyuni Salt Flat', 'BOLÍVIA · 2017', 'Alberto Andrich'),
('6b08701c4471991e841d12ee_5d4f4029a53fc702d5a96043__MG_9360.jpeg', 0.74, 'Morsa descansando no gelo', 'Walrus resting on the ice', 'SVALBARD, NORUEGA · NORWAY · 2012', 'Alexandre Socci'),
('64e62bc2d7a941b67b994788_aa_20160419_172011-3.webp', 0.3, 'Buritis na Lagoa das Araras, Mato Grosso', 'Buriti palms at Lagoa das Araras', 'BRASIL · BRAZIL · 2016', 'Alberto Andrich'),
('6b08701c4471991e841d1276_5d4f40208ab9f5dd110a439e__MG_9010.jpeg', 0.40, 'O veleiro e o iceberg', 'The sailboat and the iceberg', 'SVALBARD, NORUEGA · NORWAY · 2012', 'Alexandre Socci')]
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
for i,(arq,cx,pt,en,lu,fo) in enumerate(F,1):
    q=fundo(A+arq,cx,.22 if i==1 else 0); d=ImageDraw.Draw(q)
    if i==1:
        d.text((80,300),'10 ANOS,',font=ft(172,900),fill='white'); d.text((80,476),'10 IMAGENS',font=cabe('10 IMAGENS',120,900),fill='white')
        d.rectangle((84,640,234,650),fill=RED); d.text((80,680),'10 years, 10 images',font=ft(56,500),fill='white')
    d.rectangle((80,1096,140,1103),fill=RED); esp(d,80,1122,lu,ft(26,700),(225,228,232),3)
    d.text((80,1164),pt,font=cabe(pt,48,800),fill='white'); d.text((80,1226),en,font=cabe(en,36,500),fill=(235,237,240)); d.text((80,1281),'Foto · Photo: '+fo,font=ft(25,600),fill=(215,219,224))
    n=f'{i:02d}/10'; f=ft(30,700); d.text((W-80-f.getlength(n),64),n,font=f,fill='white'); esp(d,80,68,'WORLD ADVENTURE SOCIETY',ft(24,700),'white',2)
    q.save(f'{O}/WAS-10-imagens-{i:02d}.jpg',quality=95,subsampling=0)
q=fundo(R+'v1/home/mapa-capa-v2-2400.webp',.42,.75,.9); q=Image.blend(q,Image.new('RGB',(W,H)),.35); d=ImageDraw.Draw(q)
L=Image.open(R+'v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp').convert('RGBA'); L=L.resize((300,round(L.height*300/L.width)),Image.LANCZOS); q.paste(L,((W-300)//2,130),L)
def ce(y,s,t,p,cor='white'): f=cabe(s,t,p); d.text(((W-f.getlength(s))/2,y),s,font=f,fill=cor)
ce(500,'A PRÓXIMA DÉCADA',88,900); ce(600,'COMEÇA EM',88,900); ce(712,'31.12.2026',150,900); d.rectangle((465,908,615,918),fill=RED)
ce(950,'The next decade starts on December 31',38,500); ce(1012,'23h59 UTC · 20h59 Brasília',44,700); ce(1120,'worldadventuresociety.org',54,800); ce(1200,'Link na bio · Link in bio',38,500)
q.save(f'{O}/WAS-10-imagens-11.jpg',quality=95,subsampling=0)
