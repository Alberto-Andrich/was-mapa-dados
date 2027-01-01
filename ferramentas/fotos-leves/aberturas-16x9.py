import json,sys
sys.argv=['x','none'];exec(open('/home/claude/misterios-26/monta26.py').read().split("if sys.argv[1]=='fotos'")[0])
from PIL import Image,ImageFilter,ImageDraw
kf=R+'ferramentas/perrengues/lote2/fotos.json';K=json.load(open(kf));prova=[]
def salva(k,i,n):
    s=k+'-abertura-was';i=i.resize((1600,900),Image.LANCZOS) if i.size!=(1600,900) else i
    i.save(f'{R}v1/leves-h/{s}-1600.webp',quality=86);i.resize((800,450),Image.LANCZOS).save(f'{R}v1/leves-h/{s}-800.webp',quality=84);prova.append((n,i.resize((320,180))));return s
def src(k): return Image.open(f'{R}v1/leves-h/{k}-1600.webp').convert('RGB')
def corte(i,x0,y0,w): return i.crop((x0,y0,x0+w,y0+round(w*9/16)))
def fundo(i):
    w,h=i.size;f=i.resize((round(w*900/h),900),Image.LANCZOS);bw=f.size[0];e=max(8,bw//12);W=Image.new('RGB',(1600,900));x=(1600-bw)//2
    W.paste(f.crop((0,0,e,900)).resize((x+4,900)).filter(ImageFilter.GaussianBlur(30)),(0,0));W.paste(f.crop((bw-e,0,bw,900)).resize((1600-x-bw+4,900)).filter(ImageFilter.GaussianBlur(30)),(x+bw-4,0));W.paste(f,(x,0));return W
def per(pre,fn):
    n=[f for f in K if f.startswith(pre)][0];k=ch(n);K[n]=salva(k,fn(src(k)),pre[:22])
per('Aviator Amy',lambda i:corte(i,0,290,1600))
per("Henriette d'Angeville, J",lambda i:corte(i,0,120,1600))
per('Maria, Lady Callcott',lambda i:fundo(i.crop((20,110,1580,1560))))
per('Portret van Edmond',lambda i:fundo(i.crop((276,232,1250,1180))))
per('Junko Tabei',lambda i:fundo(i))
per('Bathysphere.jpg',lambda i:fundo(i.crop((0,390,1600,2010))))
per('Drawing, album',lambda i:corte(i,165,215,1250))
per('RIAN archive',lambda i:corte(i,0,35,1024))
per('Benedito Calixto de Jesus - Retrato do Padre Bart',lambda i:corte(i,0,90,1600))
json.dump(K,open(kf,'w'),ensure_ascii=False,indent=1)
RC=json.load(open(A+'recortes.json'))
def mis(c,fn,base=None):
    k=ch(D(c)['foto']['arquivo']);RC[c]=salva(k,fn(src(base or k)),c)
mis('dyatlov',lambda i:corte(i,0,0,1600))
mis('slocum',fundo,RC.get('slocum'));mis('quipus',fundo,RC.get('quipus'))
k=ch(D('griffon')['foto']['arquivo']);i=src(k+'-cartao-was');RC['griffon']=salva(k,i.crop((89,0,1511,800)),'griffon')
json.dump(RC,open(A+'recortes.json','w'))
W=Image.new('RGB',(1650,3*205))
for n,(s,i) in enumerate(prova): W.paste(i,(330*(n%5),205*(n//5)+18));ImageDraw.Draw(W).text((330*(n%5)+3,205*(n//5)+3),s,fill='white')
W.save('/tmp/ab.png')
