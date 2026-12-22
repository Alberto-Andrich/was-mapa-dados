import sys;sys.path.insert(0,'/home/claude/was-mapa-dados/ferramentas/fotos-leves')
from PIL import Image,ImageDraw
import commons
fs=[l.strip() for l in open(sys.argv[2]) if l.strip()] if len(sys.argv)==3 else sys.argv[2:]
n=len(fs);cols=4;W=480;H=330;rows=-(-n//cols)
m=Image.new('RGB',(W*cols,H*rows))
for i,f in enumerate(fs):
  k=commons.chave(f)
  im=Image.open(f'/home/claude/was-mapa-dados/v1/leves-h/{k}-800.webp').convert('RGB');im.thumbnail((W,H));x,y=(i%cols)*W,(i//cols)*H;m.paste(im,(x,y));ImageDraw.Draw(m).text((x+6,y+6),str(i+1),fill='red',font_size=34)
  print(i+1,k,'|',f)
m.save(sys.argv[1],quality=80)
