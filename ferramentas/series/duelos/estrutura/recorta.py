#!/usr/bin/env python3
"""Recortes nossos de fotos que já estão em v1/leves-h/. Só corta; não baixa nada. Cabeça sempre inteira; se cortar, corta os pés.
Uso, na raiz: python3 -B ferramentas/series/duelos/estrutura/recorta.py -> grava em v1-novos/leves-h/<nome>-1600.webp e -800.webp. O original que ainda não chegou é pulado.
Caixa em fração da foto: (esquerda, alto, direita, baixo). Menos de 500 px de lado: recusa."""
import os,sys
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../../..'); sys.path.insert(0,R+'/ferramentas/fotos-leves')
from commons import chave
RECORTES={
 'maclay-1880-recorte':('Nicholai Miklukho-Maklai-1880.jpg',(.0954,.06,.8646,.685)),   # da cabeça ao meio das coxas
 'john-muir-1909-recorte':('John Muir, three-quarter length portrait, seated, facing front LCCN93505505.jpg',(.304,.073,.889,.657)),   # tira a moldura preta e branca da digitalização. Conferir a olho quando a foto chegar
}
for nome,(arq,(a,b,c,d)) in RECORTES.items():
    f=f'{R}/v1/leves-h/{chave(arq)}-1600.webp'
    if not os.path.exists(f): print('falta o original:',arq); continue
    im=Image.open(f).convert('RGB'); w,h=im.size; r=im.crop((round(a*w),round(b*h),round(c*w),round(d*h)))
    if min(r.size)<500: print('pequeno demais, não gravei:',nome,r.size); continue
    r.save(f'{A}/v1-novos/leves-h/{nome}-1600.webp',quality=86,method=6)
    p=r.copy(); p.thumbnail((800,2000)); p.save(f'{A}/v1-novos/leves-h/{nome}-800.webp',quality=84,method=6); print(nome,r.size)
# lado B do duelo de Agassiz: duas pessoas num quadro só (4 x 5), cada uma na sua metade
f=[f'{R}/v1/leves-h/{chave(x)}-1600.webp' for x in ('PSM V13 D140 Charles Frederic Hartt.jpg','Fritz Müller.jpg')]
if all(map(os.path.exists,f)):
    o=Image.new('RGB',(960,1200),'#f7f5f0')
    for i,(x,(cx,larg)) in enumerate(zip(f,((.47,.60),(.54,.57)))):   # centro da cabeça e largura da faixa, em fração. Hartt sobra em cima e embaixo: o fundo da gravura é branco
        im=Image.open(x).convert('RGB'); w,h=im.size; L_=larg*w; H=round(L_*1200/477); t=Image.new('RGB',(round(L_),H),'#ffffff'); y=max(0,(H-h)//2)
        t.paste(im.crop((round(cx*w-L_/2),0,round(cx*w+L_/2),min(h,H))),(0,y)); o.paste(t.resize((477,1200),Image.LANCZOS),(i*483,0))
    o.save(f'{A}/v1-novos/leves-h/hartt-muller-recorte-1600.webp',quality=86,method=6); o.resize((800,1000),Image.LANCZOS).save(f'{A}/v1-novos/leves-h/hartt-muller-recorte-800.webp',quality=84,method=6); print('hartt-muller-recorte',o.size)
