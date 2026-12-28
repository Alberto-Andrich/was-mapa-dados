"""Altura guardada da faixa dos Encontros, calculada pela medida das letras (sem navegador). As outras três séries entram na conta para aferir o método contra as alturas já medidas na tela em 27/12.
Uso: python3 -B alturas.py    Precisa do Pillow, da Lato (ferramentas/certificado/fontes) e da Montserrat do sistema."""
import json,os,re
from PIL import ImageFont
A=os.path.dirname(os.path.abspath(__file__)); D=os.path.dirname(A); R=os.path.dirname(os.path.dirname(D)); F={}
MO='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def fonte(q):
    if q not in F:
        F[q]=ImageFont.truetype(MO if q=='m' else R+'/ferramentas/certificado/fontes/Lato-Regular.ttf',100)
        if q=='m': F[q].set_variation_by_axes([700])
    return F[q]
def linhas(t,q,px,w):
    n,x=1,0; f=fonte(q); esp=f.getlength(' ')*px/100
    for p in t.replace('\u00a0','_').split(' '):
        a=f.getlength(p)*px/100
        if x and x+esp+a>w: n+=1; x=a
        else: x+=(esp if x else 0)+a
    return n
cl=lambda a,b,c:max(a,min(b,c))
def altura(L,W,selo):
    w=min(1440,W*.92); cel=W<=640; tab=W<=991 and not cel
    h=2*cl(40,.05*W,72)+max(44,cl(24,.023*W,34)*1.18+4+23.2)+22
    h3=cl(20,.016*W,23); ch=16 if cel else 17; px,py=(32,32) if cel else (40,40)
    def corpo(x,larg):
        i=larg-2-px; r=linhas(x['n'],'m',h3,i)*h3*1.24+(8+linhas(x['fr'],'l',ch,i)*ch*1.45 if x['fr'] else 0)
        if selo and x['t']: r+=14+12+18.2*linhas(x['t'],'m',14,i-26-(37 if selo=='bal' else 0)); r=max(r,r+(6.3 if selo=='bal' else 0))
        return r+py
    foto=lambda l:(l-2)/1.6+2
    if cel: c=min(300,.82*(w+12)); h+=max(foto(c)+corpo(x,c) for x in L[:3])+18-12   # margem -6 em cima e embaixo, 6+12 de respiro
    elif tab:
        a=(w-2)*1.2/2.2; h+=max((a)/1.6,corpo(L[0],(w-2)/2.2+2))+2+20; c=(w-20)/2; h+=max(foto(c)+corpo(x,c) for x in L[1:3])
    else: c=(w-40)/3; h+=max(foto(c)+corpo(x,c) for x in L[:3])
    k=1 if cel else 2 if tab else 3; c=w if cel else (w-20*(k-1))/k; pe=(32,25) if cel else (40,32); g=8 if cel else 12
    H=[linhas(x['n'],'m',16,c-2-pe[0])*20.8+(4+linhas(x['fr'],'l',15,c-2-pe[0])*21 if x['fr'] else 0)+pe[1]+2 for x in L[3:]]
    G=[max(H[i:i+k]) for i in range(0,len(H),k)]; h+=(12 if cel else 20)+sum(G)+g*(len(G)-1)
    return round(h+20+46)
J=json.load(open(R+'/v1/series/listas-home-1.json'))['c']; J.update(json.load(open(D+'/v1-novos/series/lista-encontros-home-1.json'))['c'])
def lista(c,i): x=J[c]; return [{'n':x['L'][q]['n'][i],'fr':x['L'][q]['fr'][i],'t':(x['L'][q].get('t') or ['']*4)[i]} for q in (x['o'][i] if len(x['o'])>1 else x['o'][0])]
def guardada(c,W):
    v={'tribunal':(1015,945,895+.54*W,1310),'sobreviventes':(985,950,1170+.2*W,1300),'misterios':(1060,1050,1430,1430),'encontros':VALE(W)}[c]
    return round(v[3] if W<=640 else v[2] if W<=991 else v[1] if W<=1180 else v[0])

_m=[int(x) for x in re.findall(r"wsh-enc\.wsh-vz\{min-height:(\d+)px",open(D+'/v1-novos/home/serie-home-1.6.0.js').read())]   # computador, computador estreito, tablet, celular
def VALE(W): return _m
print('largura | conta em pt, en, es, fr e, entre parênteses, a altura guardada')
for W in (1920,1440,1280,1181,1180,1100,992,991,820,700,641,640,480,430,390,360):
    print(W,' '.join(f"{c[:4]} {[altura(lista(c,i),W,{'tribunal':'bal','sobreviventes':''}.get(c,'s')) for i in range(4)]} ({guardada(c,W)})" for c in ('tribunal','sobreviventes','misterios','encontros')))
