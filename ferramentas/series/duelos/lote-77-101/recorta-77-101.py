#!/usr/bin/env python3
"""Recortes nossos do lote 77 a 101, a partir de v1/leves-h/. Só corta. Cabeça sempre inteira. Grava em recortes/leves-h/ (aqui no lote).
Uso, na raiz: python3 -B ferramentas/series/duelos/lote-77-101/recorta-77-101.py
Na integração: copiar recortes/leves-h/* para v1/leves-h/ (ou v1-novos/<versão>/leves-h/), ou juntar RECORTES ao recorta.py da montagem."""
import os,sys
from PIL import Image
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../../..'); sys.path.insert(0,R+'/ferramentas/fotos-leves')
from commons import chave
SAI=A+'/recortes/leves-h'; os.makedirs(SAI,exist_ok=True)
RECORTES={
 'gertrude-bell-1909-recorte':('BellK 218 Gertrude Bell in Iraq in 1909 age 41.jpg',(.40,.05,.88,.66)),
 'george-curzon-elliott-fry-recorte':('George Nathaniel Curzon 1st Marquess Curzon of Kedleston cabinet photograph.jpeg',(.10,.07,.893,.845)),   # sem o cartão
 'isabella-bird-1899-recorte':('Isabella Bird Bishop Manchurian.jpg',(.18,.11,.84,.64)),
 'caranguejo-mangue-cardoso-recorte':('Caranguejo entre raízes do manguezal.jpg',(0,.27,1,.63)),
 'percy-fawcett-1911-retrato-recorte':('PercyFawcett.jpg',(.16,.04,.84,.66)),
 'charles-lever-1858-recorte':('Charles Lever.jpg',(.09,.09,.86,.62)),   # sem a assinatura
 'william-whitney-1897-recorte':('William Dwight Whitney.jpg',(.02,.012,.98,.832)),
 'fanny-workman-karakoram-recorte':('FannyBullockWorkmanVotesWomen.jpg',(.32,.09,.86,.62)),
 'richard-pratt-1904-recorte':('Richard Henry Pratt 1904.jpg',(.17,.05,.775,.76)),   # sem os desenhos do canto
 'zheng-he-semarang-recorte':('Zheng He statue.jpg',(.33,.035,.77,.42)),
}
for nome,(arq,(a,b,c,d)) in RECORTES.items():
    f=f'{R}/v1/leves-h/{chave(arq)}-1600.webp'
    if not os.path.exists(f): print('falta o original:',arq); continue
    im=Image.open(f).convert('RGB'); w,h=im.size; r=im.crop((round(a*w),round(b*h),round(c*w),round(d*h)))
    r.save(f'{SAI}/{nome}-1600.webp',quality=86,method=6); p=r.copy(); p.thumbnail((800,2000)); p.save(f'{SAI}/{nome}-800.webp',quality=84,method=6); print(nome,r.size)
