# Carrossel "Para onde ir em 2027" (Instagram, 27/12/2026). 1080x1350, 10 telas: capa, 8 lugares, convite. python3 faz.py <pasta de saída>
# Nomes, épocas, meses e frases conferidos nos guias da WAS (backup-webflow/destinos-*/, um JSON por slug e língua).
import sys,os
from PIL import Image,ImageDraw,ImageFont
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../..'))+'/'; O=sys.argv[1]; W,H=1080,1350; M=80; HF=640
RED=(185,0,0); BG=(11,15,20); CZ=(205,211,218); OFF=(38,45,54)
# foto, centro horizontal, topo do corte (0 a 1), região, nome, país, frase (2 linhas), época, meses (1 a 12), crédito
L=[('Maletsunyanefalls-682a5508',.60,.0,'ÁFRICA','Maletsunyane','Lesoto',('A água cai 192 metros num só salto.','Dá para descer ao lado dela, de rapel.'),'novembro a março',(11,12,1,2,3),'BagelBelt, domínio público'),
('M_ns_Klint_chalk_cliffs_1-b9e18763',.62,.0,'EUROPA','Møns Klint','Dinamarca',('Paredes de giz branco de até 128 metros,','com fósseis soltos na praia.'),'maio a setembro',(5,6,7,8,9),'kallerna, CC BY-SA 4.0'),
('Charyn_Canyon__Kazakhstan_02-aaa16d66',.62,.5,'ÁSIA CENTRAL','Cânion Charyn','Cazaquistão',('Uma trilha pelo fundo do cânion,','entre torres de pedra, até o rio.'),'abril a junho, setembro e outubro',(4,5,6,9,10),'Bgag, CC0'),
('Bhutan-Paro-136-Taktshang-Tigernest-gje-72c07eb7',.55,.5,'HIMALAIA','Ninho do Tigre','Butão',('Um mosteiro de 1692 na beira do abismo.','No fim da trilha, mais de 700 degraus.'),'março a maio, outubro e novembro',(3,4,5,10,11),'Gerd Eichmann, CC BY-SA 4.0'),
('To_Sua_Ocean_Trench-574408d5',.5,.5,'OCEANIA','To Sua','Samoa',('Um poço de cerca de 30 metros, feito pela lava.','Você desce a escada e nada em água do mar.'),'maio a outubro',(5,6,7,8,9,10),'Gelu Purcelu, CC BY-SA 4.0'),
('Big_Spy_Hop__Laguna_San_Ignacio-f27bcb4c',.5,.12,'AMÉRICA DO NORTE','Laguna San Ignacio','México',('Aqui, muitas vezes é a baleia-cinzenta','que vem até o barco.'),'fevereiro e março',(2,3),'Joe McKenna, CC BY 2.0'),
('Virgin_Gorda_-_The_Baths_3-11a0f030',.5,.5,'CARIBE','The Baths','Ilhas Virgens Britânicas',('Rochas do tamanho de casas formam grutas','e piscinas de água salgada.'),'dezembro a abril',(12,1,2,3,4),'P. Hughes, CC BY-SA 4.0'),
('King_Penguins__50779765941_-e15170f5',.38,.45,'AMÉRICA DO SUL','Volunteer Point','Ilhas Malvinas (Falkland)',('Mais de 1.000 pinguins-rei adultos','ao lado de uma praia de areia branca.'),'novembro a fevereiro',(11,12,1,2),'kuhnmi, CC BY 2.0')]
# inglês: 2 linhas e época
EN=[('Lesotho. The water falls 192 metres in a single drop.', 'You can abseil down the cliff beside it.', 'November to March'),
('Denmark. White chalk cliffs up to 128 metres high,', 'with loose fossils on the beach.', 'May to September'),
('Kazakhstan. A trail along the canyon floor,', 'between towers of rock, down to the river.', 'April to June, September and October'),
('Tiger’s Nest, Bhutan. A 1692 monastery on a cliff edge.', 'The trail ends with over 700 steps.', 'March to May, October and November'),
('Samoa. A pool about 30 metres deep, formed by lava.', 'You climb down a ladder and swim in seawater.', 'May to October'),
('Mexico. Here, it is often the grey whale', 'that comes up to the boat.', 'February and March'),
('British Virgin Islands. House-sized boulders', 'form grottoes and saltwater pools.', 'December to April'),
('Falkland Islands (Malvinas). Over 1,000 adult', 'king penguins beside a white sand beach.', 'November to February')]
def ft(t,p):
    f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',t); f.set_variation_by_axes([p]); return f
def cabe(s,t,p,m=W-2*M):
    while ft(t,p).getlength(s)>m: t-=1
    return ft(t,p)
def esp(d,x,y,s,f,cor,e):
    for c in s: d.text((x,y),c,font=f,fill=cor); x+=f.getlength(c)+e
    return x
def foto(k,w,h,cx=.5,cy=.5):
    a=Image.open(f'{R}v1/leves-h/{k}-1600.webp').convert('RGB'); s=max(w/a.width,h/a.height); cw,ch=w/s,h/s
    x=min(max(a.width*cx-cw/2,0),a.width-cw); y=(a.height-ch)*cy; return a.resize((w,h),Image.LANCZOS,box=(x,y,x+cw,y+ch))
def sombra(q,h,forca):  # escurece só o alto da foto, atrás do nome da WAS e do número
    m=Image.new('L',(1,h)); m.putdata([round(forca*255*min(1,(1-i/h)*1.55)) for i in range(h)]); q.paste(Image.new('RGB',(W,h)),(0,0),m.resize((W,h)))
def salva(q,n): q.save(f'{O}/WAS-onde-ir-2027-{n:02d}.jpg',quality=90,subsampling=0)
# capa: 2027 recortado nas fotos
q=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(q); esp(d,M,76,'WORLD ADVENTURE SOCIETY',ft(26,700),'white',2)
d.text((M-3,128),'PARA ONDE IR EM',font=cabe('PARA ONDE IR EM',120,900),fill='white')
f=ft(560,900); cap=f.getbbox('0')
def digito(c,x,y,w,h,k,cx,cy):
    b=f.getbbox(c); m=Image.new('L',(b[2]-b[0],b[3]-b[1])); ImageDraw.Draw(m).text((-b[0],-b[1]),c,font=f,fill=255); q.paste(foto(k,w,h,cx,cy),(x,y),m.resize((w,h),Image.LANCZOS))
g=20; dw=(W-2*M-g)//2; dh=372; y1=276; y2=y1+dh+g
digito('2',M,y1,dw,dh,L[4][0],.45,.4); digito('0',M+dw+g,y1,dw,dh,L[6][0],.4,.5); digito('2',M,y2,dw,dh,L[1][0],.72,.3); digito('7',M+dw+g,y2,dw,dh,L[0][0],.6,.1)
d.rectangle((M,1070,M+150,1080),fill=RED); d.text((M,1092),'8 lugares fora do óbvio',font=ft(50,800),fill='white'); d.text((M,1160),'Where to go in 2027: 8 less obvious places',font=cabe('Where to go in 2027: 8 less obvious places',36,500),fill=CZ)
d.text((M,1230),'Fotos · Photos: Gelu Purcelu, P. Hughes e kallerna, CC BY-SA 4.0;',font=ft(26,500),fill=CZ); d.text((M,1262),'BagelBelt, domínio público',font=ft(26,500),fill=CZ); salva(q,1)
for i,(k,cx,cy,reg,nome,pais,fr,ep,ms,cr) in enumerate(L,1):
    q=Image.new('RGB',(W,H),BG); q.paste(foto(k,W,HF,cx,cy),(0,0)); sombra(q,320,.66); d=ImageDraw.Draw(q)
    esp(d,M,76,'WORLD ADVENTURE SOCIETY',ft(26,700),'white',2); n=f'{i}/8'; f=ft(34,800); d.text((W-M-f.getlength(n),70),n,font=f,fill='white')
    d.rectangle((0,HF,W,HF+8),fill=RED)
    esp(d,M,676,f'{reg} · {pais.upper()}',ft(28,700),CZ,2)
    fn=cabe(nome,96,900); d.text((M-3,768),nome,font=fn,fill='white',anchor='lm')
    ff=min((cabe(s,40,600) for s in fr),key=lambda f:f.size); d.text((M,826),fr[0],font=ff,fill='white'); d.text((M,876),fr[1],font=ff,fill='white')
    e=EN[i-1]; fe=min((cabe(s,33,500) for s in e[:2]),key=lambda f:f.size); d.text((M,940),e[0],font=fe,fill=CZ); d.text((M,982),e[1],font=fe,fill=CZ)
    s='Melhor época: '; f=ft(32,500); d.text((M,1046),s,font=f,fill=CZ); d.text((M+f.getlength(s),1046),ep,font=ft(32,800),fill='white')
    s='Best time: '; f=ft(29,500); d.text((M,1090),s,font=f,fill=CZ); d.text((M+f.getlength(s),1090),e[2],font=ft(29,700),fill=CZ)
    cw=(W-2*M-11*8)/12
    for j,c in enumerate('JFMAMJJASOND'):
        x=M+j*(cw+8); on=j+1 in ms; d.rounded_rectangle((x,1144,x+cw,1202),8,fill=RED if on else OFF); d.text((x+cw/2,1173),c,font=ft(30,800 if on else 600),fill='white' if on else (185,192,200),anchor='mm')
    d.text((M,1236),'Foto · Photo: '+cr,font=ft(26,500),fill=CZ); salva(q,i+1)
# convite
q=foto(L[2][0],W,H,.62,.5); q=Image.blend(q,Image.new('RGB',(W,H),BG),.80); d=ImageDraw.Draw(q)
G=Image.open(R+'v1/teaser/img/5d1fe4f5946d402d7b64eafc_logo_WAS_WEBCLIP_WEBFLOW-480.webp').convert('RGBA').resize((190,190),Image.LANCZOS); q.paste(G,(M,76),G)
d.text((M-3,290),'SALVE PARA',font=ft(112,900),fill='white'); d.text((M-3,404),'PLANEJAR 2027',font=cabe('PLANEJAR 2027',112,900),fill='white')
d.text((M,542),'Save this to plan your 2027',font=ft(42,500),fill=CZ); d.rectangle((M,618,M+150,628),fill=RED)
d.text((M,652),'Estes 8 guias e muitos outros',font=ft(42,600),fill='white'); d.text((M,704),'abrem no novo portal da WAS',font=ft(42,600),fill='white')
d.text((M,766),'These 8 guides and many more open on the new',font=ft(33,500),fill=CZ); d.text((M,806),'WAS website',font=ft(33,500),fill=CZ)
d.text((M-3,850),'31.12.2026',font=cabe('31.12.2026',170,900),fill='white'); d.text((M,1026),'20h59 em Brasília · 23:59 UTC',font=ft(42,700),fill='white')
d.text((M,1116),'worldadventuresociety.org',font=cabe('worldadventuresociety.org',60,800),fill='white'); d.text((M,1236),'Foto · Photo: Bgag, CC0',font=ft(26,500),fill=CZ); salva(q,10)
