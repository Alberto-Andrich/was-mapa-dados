"""Faz <id>-640.webp (640x800) e <id>-320.webp (320x400) das artes das conversas.
Uso: python3 -I ferramentas/lives-artes-2026-12-27/fotos.py CASAMENTO.json ORIGINAIS SAIDA [--teste]
ORIGINAIS: pasta em que cada arte está pelo caminho do CASAMENTO ou só pelo hash (<hash>.png, <hash>.jpg).
Arte 4:5 entra inteira. Arte de stories (corte "encaixar") também entra inteira, no meio, com os lados feitos dela mesma, desfocada. Sem --teste, para se o tamanho não for o do original."""
import json,os,sys
from io import BytesIO
from PIL import Image,ImageCms,ImageEnhance,ImageFilter,ImageOps
cas,ori,sai=sys.argv[1:4]; teste='--teste' in sys.argv; C=json.load(open(cas,encoding='utf8')); os.makedirs(sai,exist_ok=True); falta=[]; tot=0
for i,r in C.items():
    c=[os.path.join(ori,p) for p in [r['caminho'],*r['outros_caminhos'],r['hash']+'.png',r['hash']+'.jpg',r['hash']+'.jpeg',r['hash']]]
    f=next((p for p in c if os.path.isfile(p)),None)
    if not f: falta.append((i,r['caminho'])); continue
    im=ImageOps.exif_transpose(Image.open(f)); icc=im.info.get('icc_profile')
    im=im.convert('RGBA'); fundo=Image.new('RGBA',im.size,'#000'); im=Image.alpha_composite(fundo,im).convert('RGB')
    if icc:
        try: im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(BytesIO(icc)),ImageCms.createProfile('sRGB'),outputMode='RGB')
        except ImageCms.PyCMSError as e: print('perfil de cor ignorado:',i,e)
    w,h=r['tamanho']; assert teste or im.size==(w,h),(i,im.size,(w,h))
    if r['corte']=='encaixar':
        G=(1536,1920); f0=ImageOps.fit(im.resize((192,341)),(192,240)).filter(ImageFilter.GaussianBlur(9)).resize(G,Image.BICUBIC); g=ImageEnhance.Brightness(f0).enhance(.72)
        m=im.resize((round(im.width*1920/im.height),1920),Image.LANCZOS); g.paste(m,((G[0]-m.width)//2,0)); im=g
    assert abs(im.width/im.height-.8)<.005,(i,im.size)
    for L in (640,320):
        p=f'{sai}/{i}-{L}.webp'; im.resize((L,L*5//4),Image.LANCZOS).save(p,'WEBP',quality=82,method=6); tot+=os.path.getsize(p)
print('feitas',len(C)-len(falta),'de',len(C),'KB',tot//1024)
for x in falta: print('FALTA',*x)
sys.exit(bool(falta))
