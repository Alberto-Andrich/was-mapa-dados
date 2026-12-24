# Carrossel "Livros para viajar sem sair de casa" (Instagram, 29/12/2026). 1080x1350, 8 telas. python3 faz.py <pasta de saída>
# Só "Diamante" é publicado pela WAS (perfil de Flávio Leão, 2024). Os outros quatro estão na Biblioteca do portal e a arte diz isso.
# Capas como estão em v1/leves, sem redesenho. Fatos: v1/busca/indice.json (Biblioteca) e backup-webflow/flavio-leao-2026-12-20/flavio-pt-novo.html.
import sys,os,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'; O=sys.argv[1]; W,H=1080,1350; M=80
RED=(185,0,0); BG=(11,15,20); CZ=(205,211,218); PG=(24,31,40)
C=dict(diamante='6b13fa262a22b248aed2751e_*capa-1600',volta='6b09839f6836a94a74f27ad7_*-960',ouro='6b09839f6b9d83fa072a6908_*-960',polar='6b095a105c7adb4dc322d36e_*-960',mundo='6b098438a8231d45c9d390a2_*-1600')
def capa(k): return Image.open(glob.glob(f'{R}v1/leves/{C[k]}.webp')[0]).convert('RGB')
def ft(t,p):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',t); f.set_variation_by_axes([p]); return f
def cabe(s,t,p,m=W-2*M):
    while ft(t,p).getlength(s)>m: t-=1
    return ft(t,p)
def esp(d,x,y,s,f,cor,e):
    for c in s: d.text((x,y),c,font=f,fill=cor); x+=f.getlength(c)+e
def topo(d,n=''): esp(d,M,76,'WORLD ADVENTURE SOCIETY',ft(26,700),'white',2); f=ft(34,800); d.text((W-M-f.getlength(n),70),n,font=f,fill='white')
def livro(q,k,x,y,h):  # capa inteira com sombra; devolve a largura
    c=capa(k); w=round(c.width*h/c.height); s=Image.new('L',(W//4,H//4)); ImageDraw.Draw(s).rectangle((x//4+4,y//4+6,(x+w)//4+4,(y+h)//4+4),fill=190)
    q.paste(Image.new('RGB',(W,H)),(0,0),s.filter(ImageFilter.GaussianBlur(6)).resize((W,H))); q.paste(c.resize((w,h),Image.LANCZOS),(x,y)); return w
def salva(q,n): q.save(f'{O}/WAS-livros-{n:02d}.jpg',quality=90,subsampling=0)
def rota(d,y,a,b,meio):  # a viagem do livro: de onde, até onde
    d.line((M+12,y,W-M-12,y),fill=RED,width=8)
    for x in (M+12,W-M-12): d.ellipse((x-14,y-14,x+14,y+14),fill='white')
    f=ft(30,800); w=f.getlength(meio); d.rounded_rectangle((W/2-w/2-26,y-30,W/2+w/2+26,y+30),30,fill=RED); d.text((W/2,y),meio,font=f,fill='white',anchor='mm')
    f=ft(34,800); d.text((M,y+30),a,font=f,fill='white'); d.text((W-M,y+30),b,font=f,fill='white',anchor='ra')
# 1 capa: os cinco livros numa prateleira
q=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(q); topo(d)
y=140
for s in ('LIVROS PARA','VIAJAR SEM','SAIR DE CASA'): d.text((M-4,y),s,font=cabe('SAIR DE CASA',124,900),fill='white'); y+=134
d.rectangle((0,680,W,H),fill=PG)
b=1090
for k,x,h in (('volta',80,380),('mundo',752,380),('ouro',215,445),('polar',545,445),('diamante',375,520)):
    livro(q,k,x if k not in('mundo','polar') else (W-80-round(capa(k).width*h/capa(k).height) if k=='mundo' else 520),b-h,h)
d=ImageDraw.Draw(q); d.rectangle((0,b,W,b+14),fill=RED)
d.text((M,1122),'5 viagens para ler',font=ft(46,800),fill='white'); d.text((M,1182),'5 books to travel without leaving home',font=ft(36,500),fill=CZ); s='Capas · Covers: Marcos Leão, Flávio Leão, Quanta, Terra Virgem, Mundo por Terra'; d.text((M,1250),s,font=cabe(s,26,500),fill=CZ); salva(q,1)
# telas de livro: português em cima, inglês embaixo em cinza
def tela(n,num,k,selo,seloen,tit,autor,fr,en,a,b,meio,meioen,cr,aen='',ben='',h=540):
    q=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(q); d.rectangle((0,150,W,150+80+h),fill=PG); topo(d,num)
    w=livro(q,k,M,150+40,h) ; d=ImageDraw.Draw(q); x=M+w+44; m=W-M-x
    f=ft(26,800); lw=f.getlength(selo); d.rounded_rectangle((x,196,x+lw+36,244),24,fill=RED if k=='diamante' else (70,80,92)); d.text((x+18+lw/2,220),selo,font=f,fill='white',anchor='mm')
    d.text((x,256),seloen,font=ft(27,500),fill=CZ)
    f=min((cabe(s,62,900,m) for s in tit),key=lambda f:f.size); y=306
    for s in tit: d.text((x-2,y),s,font=f,fill='white'); y+=round(f.size*1.14)
    y+=14
    for s in autor: d.text((x,y),s,font=cabe(s,32,600,m),fill=CZ); y+=42
    y=800; f=min((cabe(s,40,600) for s in fr),key=lambda f:f.size)
    for s in fr: d.text((M,y),s,font=f,fill='white'); y+=50
    y+=14; f=min((cabe(s,32,500) for s in en),key=lambda f:f.size)
    for s in en: d.text((M,y),s,font=f,fill=CZ); y+=40
    rota(d,1100,a,b,meio); d.text((W/2,1138),meioen,font=ft(27,500),fill=CZ,anchor='ma')
    if aen: d.text((M,1176),aen,font=ft(27,500),fill=CZ); d.text((W-M,1176),ben,font=ft(27,500),fill=CZ,anchor='ra')
    d.text((M,1244),cr,font=ft(26,500),fill=CZ); salva(q,n)
B=('NA NOSSA BIBLIOTECA','In our Library')
tela(2,'1/5','diamante','PUBLICADO PELA WAS','Published by WAS',('Diamante:','a história','de um','caminho'),('Flávio Leão, 2024',),('O diário de uma caminhada pela Estrada Real,','feita em seis temporadas.'),('The diary of a walk along Brazil’s Estrada Real,','the old Royal Road, in six seasons.'),'Ouro Branco','Diamantina','quase 1.000 km a pé','nearly 1,000 km on foot','Capa · Cover: Marcos Leão')
tela(4,'2/5','volta',*B,('De Volta','à Estrada','Real'),('Flávio Leão, 1999',),('A caminhada de 1997 pelo Caminho Novo,','um dos quatro caminhos da Estrada Real.'),('His 1997 walk along the Caminho Novo,','one of the four routes of the Estrada Real.'),'Rio de Janeiro','Ouro Preto','cerca de 480 km a pé','about 480 km on foot','Capa · Cover: edição de Flávio Leão')
tela(5,'3/5','ouro',*B,('Caminho','do Ouro,','Caminho','do Mar'),('Flávio Leão, 2006',),('A viagem pelo Caminho Velho, com a história','do ouro, dos tropeiros e dos escravizados.'),('A walk along the Caminho Velho, with the story','of gold, mule drivers and enslaved people.'),'Paraty','Ouro Preto','mais de 600 km a pé','over 600 km on foot','Capa · Cover: Quanta')
tela(6,'4/5','polar',*B,('Rota','Polar'),('Beto Pandiani','e Igor Bely'),('Pela Passagem Noroeste, num catamarã sem motor.','Fotos de Alberto Andrich,','Alexandre Socci e Igor Bely.'),('In the Northwest Passage, on an engineless catamaran.','Photos by Alberto Andrich, Alexandre Socci and Igor Bely.'),'Tuktoyaktuk','Arctic Bay','Ártico, 2022','The Arctic, 2022','Capa · Cover: Terra Virgem')
tela(7,'5/5','mundo',*B,('Mundo','por Terra:','cada canto','do mundo'),('Roy Rudnick e','Michelle Weiss'),('156 imagens de duas voltas ao mundo de carro.','Apresentação de Alberto Andrich.'),('156 images from two drives around the world.','Introduction by Alberto Andrich.'),'301 mil km','103 países','2 voltas ao mundo','twice around the world','Capa · Cover: Mundo por Terra','301,000 km','103 countries')
# 3 Diamante em números, sobre a Estrada Real
a=Image.open(glob.glob(R+'v1/leves/6b0986958968ece296f671f0_*-1600.webp')[0]).convert('RGB'); cw=a.height*W/H; q=a.resize((W,H),Image.LANCZOS,box=(130,0,130+cw,a.height))
q=Image.blend(q,Image.new('RGB',(W,H),BG),.10); m=Image.new('L',(1,H)); m.putdata([round(255*(.93*min(1,max(0,(y-400)/210))+(0 if y>260 else .68*min(1,(260-y)/130)))) for y in range(H)]); q.paste(Image.new('RGB',(W,H),BG),(0,0),m.resize((W,H)))
d=ImageDraw.Draw(q); topo(d,'1/5'); d.text((M-3,580),'A VIAGEM DE DIAMANTE',font=cabe('A VIAGEM DE DIAMANTE',90,900),fill='white'); d.text((M,664),'The journey behind the book',font=ft(36,500),fill=CZ); d.rectangle((M,726,M+150,736),fill=RED)
for i,(n,t,e) in enumerate((('29','etapas a pé, de 2011 a 2012','stages on foot, 2011 to 2012'),('2','caminhos: Sabarabuçu e Diamantes','routes: Sabarabuçu and Diamantes'),('1.000+','fotos, e o diário que virou livro','photos, and a diary that became a book'))):
    y=810+i*144; d.text((M-3,y),n,font=ft(96,900),fill='white',anchor='lm')
    d.text((434,y-22),t,font=ft(30,700),fill="white",anchor="lm"); d.text((434,y+24),e,font=ft(27,500),fill=CZ,anchor='lm')
d.text((M,1236),'Foto · Photo: Pedro Vilela / MTur Destinos, domínio público',font=ft(26,500),fill=CZ); salva(q,3)
# 8 convite
q=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(q); G=Image.open(R+'v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp').convert('RGBA').resize((190,190),Image.LANCZOS); q.paste(G,(M,76),G)
d.text((M-3,286),'QUAL VOCÊ',font=ft(118,900),fill='white'); d.text((M-3,406),'LERIA HOJE?',font=cabe('LERIA HOJE?',118,900),fill='white'); d.text((M,548),'Which one would you read today?',font=ft(42,500),fill=CZ); d.rectangle((M,622,M+150,632),fill=RED)
d.text((M,654),'Mais de 500 livros na Biblioteca',font=ft(42,600),fill='white'); d.text((M,706),'do novo portal da WAS. Abre em',font=ft(42,600),fill='white'); d.text((M,768),'Over 500 books in the Library of the new',font=ft(33,500),fill=CZ); d.text((M,808),'WAS website. Opening on',font=ft(33,500),fill=CZ)
d.text((M-3,852),'31.12.2026',font=cabe('31.12.2026',170,900),fill='white'); d.text((M,1026),'20h59 em Brasília · 23:59 UTC',font=ft(42,700),fill='white'); d.text((M,1116),'worldadventuresociety.org',font=cabe('worldadventuresociety.org',60,800),fill='white'); salva(q,8)
