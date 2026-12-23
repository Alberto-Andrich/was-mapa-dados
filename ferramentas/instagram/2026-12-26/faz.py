# Carrossel "Quem foi o primeiro a...?" (Instagram, 26/12/2026). 1080x1350, 12 telas: capa, 5 perguntas, 5 respostas, convite. python3 faz.py <pasta de saída>
import sys,os
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'; O=sys.argv[1]; W,H=1080,1350; RED=(185,0,0); CZ=(225,229,234)
Q=[(('Quem chegou','primeiro ao','Polo Sul?'),'Who first reached the South Pole?','Pista: foi de trenó, com cães.','Clue: he went by sled, with dogs.',['roald-amundsen'],'Roald Amundsen','14 de dezembro de 1911','December 14, 1911','O norueguês e mais quatro homens chegaram','cinco semanas antes de Robert Scott.','The Norwegian and four others got there five weeks before Scott.','Foto: Harris & Ewing, Biblioteca do Congresso dos EUA'),
(('Quem pisou','primeiro no topo','do Everest?'),'Who first stood on top of Everest?','Pista: a resposta são duas pessoas.','Clue: the answer is two people.',['edmund-hillary','tenzing-norgay'],'Hillary e Tenzing','29 de maio de 1953','May 29, 1953','Um apicultor da Nova Zelândia e um sherpa.','Chegaram juntos, na mesma corda.','A New Zealand beekeeper and a Sherpa, on the same rope.','Fotos: domínio público · Horowhenua Historical Society, CC BY-SA 3.0'),
(('Quem foi','primeiro ao','espaço?'),'Who was first in space?','Pista: a viagem durou 108 minutos.','Clue: the trip lasted 108 minutes.',['yuri-gagarin'],'Yuri Gagarin','12 de abril de 1961','April 12, 1961','Deu uma volta na Terra e desceu de paraquedas,','separado da nave.','One orbit, then down by parachute, apart from the capsule.','Foto: Arto Jousi, domínio público'),
(('Qual mulher','chegou primeiro','ao Everest?'),'Who was the first woman on Everest?','Pista: ela fundou um clube só de mulheres.','Clue: she founded a women-only climbing club.',['junko-tabei'],'Junko Tabei','16 de maio de 1975','May 16, 1975','Doze dias antes do cume, uma avalanche','soterrou a barraca dela.','Twelve days earlier an avalanche had buried her tent.','Foto: Jaan Künnap, CC BY-SA 4.0'),
(('Quem fez o','primeiro voo','oficial de avião','na Europa?'),'Who made Europe’s first official airplane flight?','Pista: era brasileiro.','Clue: he was Brazilian.',['alberto-santos-dumont'],'Santos-Dumont','23 de outubro de 1906','October 23, 1906','Em Paris, o 14-bis voou cerca de 60 metros','diante da multidão.','In Paris, the 14-bis flew about 60 metres before a crowd.','Foto: ateliê Nadar, domínio público')]
def ft(t,p):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',t); f.set_variation_by_axes([p]); return f
def cabe(s,t,p,m=W-160):
    while ft(t,p).getlength(s)>m: t-=1
    return ft(t,p)
def esp(d,x,y,s,f,cor,e):
    for c in s: d.text((x,y),c,font=f,fill=cor); x+=f.getlength(c)+e
def mapa(cx,g):
    a=Image.open(R+'v1/home/mapa-capa-v2-2400.webp').convert('RGB'); w,h=a.size; cw=round(h*W/H); x=round(min(max(w*cx-cw/2,0),w-cw))
    return Image.fromarray((np.asarray(a.crop((x,0,x+cw,h)).resize((W,H),Image.LANCZOS))*g).astype(np.uint8))
def topo(d,n): esp(d,80,68,'WORLD ADVENTURE SOCIETY',ft(24,700),'white',2); f=ft(30,700); d.text((W-80-f.getlength(n),64),n,font=f,fill='white')
def salva(q,n): q.save(f'{O}/WAS-primeiros-{n:02d}.jpg',quality=95,subsampling=0)
def seta(d,s='Arraste · Swipe'):
    f=ft(32,700); d.text((80,1240),s,font=f,fill='white'); x=80+f.getlength(s)+24; d.line((x,1262,x+70,1262),fill=RED,width=7); d.polygon([(x+66,1246),(x+96,1262),(x+66,1278)],fill=RED)
# capa
q=mapa(.55,.42); d=ImageDraw.Draw(q)
ps=['roald-amundsen','yuri-gagarin','junko-tabei','alberto-santos-dumont']
for i,k in enumerate(ps):
    im=Image.open(f'{R}v1/teaser/ex/{k}.webp').convert('L').convert('RGB'); w,h=im.size; im=im.crop((0,0,w,round(w*1.18))).resize((230,271),Image.LANCZOS); im=Image.fromarray((np.asarray(im)*.30).astype(np.uint8)); x=80+i*230; q.paste(im,(x,170))
    f=ft(170,900); d.text((x+115-f.getlength('?')/2,205),'?',font=f,fill='white')
d.text((80,520),'QUEM FOI',font=cabe('QUEM FOI',150,900),fill='white'); d.text((80,670),'O PRIMEIRO',font=cabe('O PRIMEIRO',150,900),fill='white'); d.text((80,810),'A…?',font=ft(150,900),fill='white')
d.rectangle((84,1005,234,1015),fill=RED); d.text((80,1045),'Who was the first to…?',font=ft(54,600),fill='white'); d.text((80,1125),'5 perguntas · 5 questions',font=ft(36,500),fill=CZ)
esp(d,80,68,'WORLD ADVENTURE SOCIETY',ft(24,700),'white',2); seta(d); salva(q,1)
for i,(p,en,dica,clue,ret,nome,dt,dten,l1,l2,ren,cred) in enumerate(Q,1):
    q=mapa((.2,.5,.8,.62,.42)[i-1],.34); d=ImageDraw.Draw(q); topo(d,f'{i}/5')
    f=min((cabe(s,122,900) for s in p),key=lambda f:f.size); y=300
    for s in p: d.text((80,y),s,font=f,fill='white'); y+=round(f.size*1.16)
    d.rectangle((84,y+34,234,y+44),fill=RED); d.text((80,y+74),en,font=cabe(en,44,500),fill='white')
    d.text((80,y+170),dica,font=cabe(dica,38,700),fill='white'); d.text((80,y+222),clue,font=cabe(clue,32,500),fill=CZ); seta(d,'Resposta · Answer'); salva(q,2*i)
    q=Image.new('RGB',(W,H),(11,15,20)); hf=790; n=len(ret)
    if n==1:  # retrato inteiro, sobre o proprio retrato desfocado
        im=Image.open(f'{R}v1/teaser/ex/{ret[0]}.webp').convert('L').convert('RGB'); w,h=im.size; c=round(w*hf/W); b=im.crop((0,round(h*.12),w,round(h*.12)+c)).resize((W,hf),Image.LANCZOS).filter(ImageFilter.GaussianBlur(38)); q.paste(Image.fromarray((np.asarray(b)*.38).astype(np.uint8)),(0,0)); lw=round(w*(hf-110)/h); q.paste(im.resize((lw,hf-110),Image.LANCZOS),((W-lw)//2,110))
    for j,k in enumerate(ret if n>1 else []):
        im=Image.open(f'{R}v1/teaser/ex/{k}.webp').convert('L').convert('RGB'); w,h=im.size; lw=W//n; r=lw/hf
        if w/h>r: cw=round(h*r); x0=(w-cw)//2; im=im.crop((x0,0,x0+cw,h))
        else: im=im.crop((0,0,w,round(w/r)))
        q.paste(im.resize((lw,hf),Image.LANCZOS),(j*lw,0))
    a=np.asarray(q).astype(float); y=np.arange(H); g=np.where(y<hf,1-(.75*np.clip((y-hf+260)/260,0,1) if n>1 else .35*np.clip((y-hf+90)/90,0,1))-(.85*np.clip((190-y)/120,0,1) if n>1 else 0),1); q=Image.fromarray((a*g[:,None,None]).astype(np.uint8)); d=ImageDraw.Draw(q)
    if n==2: d.rectangle((W//2-2,0,W//2+2,hf),fill=(11,15,20))
    topo(d,f'{i}/5'); d.rectangle((84,800,234,810),fill=RED); d.text((80,830),nome,font=cabe(nome,92,900),fill='white')
    s=f'{dt} · {dten}'; d.text((80,948),s,font=cabe(s,36,700),fill='white')
    d.text((80,1020),l1,font=cabe(l1,38,500),fill='white'); d.text((80,1070),l2,font=cabe(l2,38,500),fill='white'); d.text((80,1138),ren,font=cabe(ren,31,500),fill=CZ); d.text((80,1262),cred,font=cabe(cred,24,500),fill=(190,196,203)); salva(q,2*i+1)
q=mapa(.42,.36); d=ImageDraw.Draw(q); L=Image.open(R+'v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp').convert('RGBA'); L=L.resize((280,round(L.height*280/L.width)),Image.LANCZOS); q.paste(L,((W-280)//2,120),L)
def ce(y,s,t,p,cor='white'): f=cabe(s,t,p); d.text(((W-f.getlength(s))/2,y),s,font=f,fill=cor)
ce(460,'QUANTAS VOCÊ',92,900); ce(562,'ACERTOU?',92,900); ce(684,'How many did you get right?',42,500); d.rectangle((465,775,615,785),fill=RED)
ce(830,'Mais de 200 exploradores no novo portal',42,700); ce(888,'Over 200 explorers on the new website',34,500,CZ); ce(985,'31.12.2026',120,900); ce(1130,'worldadventuresociety.org',50,800); ce(1205,'Link na bio · Link in bio',36,500); salva(q,12)
