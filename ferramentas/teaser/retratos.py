# Recorta os retratos do teaser em 3:4 (rosto no alto, sem bordas, ovais nem tarjas). Caixa: x, y, largura, medida da folha (195 px de largura da foto).
import json,os
from urllib.parse import unquote
from PIL import Image
D={i['s']:i for i in json.load(open('ferramentas/teaser/dados/ex-pt.json'))['itens']}
C={'marco-polo':(40,28,115),'ibn-battuta':(10,10,165),'zheng-he':(20,0,160),'leif-erikson':(15,15,165),'christopher-columbus':(35,0,146),'vasco-da-gama':(15,10,165),'ferdinand-magellan':(25,28,150),'amerigo-vespucci':(28,0,146),'francis-drake':(44,2,140),'james-cook':(50,0,144),'pedro-alvares-cabral':(45,32,106),'alexander-von-humboldt':(45,10,145),'charles-darwin':(15,5,170),'david-livingstone':(35,10,155),'henry-morton-stanley':(25,5,150),'roald-amundsen':(32,8,134),'robert-falcon-scott':(17,24,142),'ernest-shackleton':(5,5,150),'robert-peary':(8,6,150),'fridtjof-nansen':(5,10,175),'edmund-hillary':(5,5,175),'tenzing-norgay':(5,2,155),'reinhold-messner':(10,5,170),'junko-tabei':(58,2,118),'amelia-earhart':(25,10,140),'alberto-santos-dumont':(15,20,145),'jacques-cousteau':(5,10,170),'thor-heyerdahl':(25,5,145),'jane-goodall':(5,5,180),'yuri-gagarin':(22,0,141),'valentina-tereshkova':(28,0,145),'neil-armstrong':(50,20,140),'candido-rondon':(8,15,150)}
os.makedirs('v1/teaser/ex',exist_ok=True)
S=Image.new('RGB',(11*155,3*205))
for n,(s,(x,y,w)) in enumerate(C.items()):
  k=unquote(D[s]['f']).rsplit('/',1)[1].rsplit('.',1)[0]
  p=[f'v1/leves/{k}-{a}.webp' for a in(1600,960) if os.path.exists(f'v1/leves/{k}-{a}.webp')][0]
  im=Image.open(p).convert('RGB'); q=im.width/min(195,270*im.width/im.height)
  h=w*4/3; b=[x*q,y*q,(x+w)*q,(y+h)*q]
  assert b[2]<=im.width+1 and b[3]<=im.height+1,(s,b,im.size)
  t=im.crop([round(v) for v in b]); W=min(600,t.width); t=t.resize((W,W*4//3),Image.LANCZOS); t.save(f'v1/teaser/ex/{s}.webp','WEBP',quality=80,method=6)
  S.paste(t.resize((150,200)),(n%11*155,n//11*205))
S.save('/tmp/ex2.png')
