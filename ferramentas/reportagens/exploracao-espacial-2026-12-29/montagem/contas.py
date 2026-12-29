#!/usr/bin/env python3
"""Todas as contas do texto e dos desenhos de "Da pipa ao foguete que volta". Rodar: python3 -B contas.py"""
from math import asin,sin,cos,radians,pi,log10,exp,sqrt
C=299792.458; AL=C*86400*365.25
# ---- Starlink por faixa de latitude (órbita circular; satélites em operação por camada, McDowell, 28/12/2026) ----
CAMADAS={53:892+303+1890,43:1482+327+1045,70:41+523,97.6:1301}
R=6371.0
def fracao(i,a,b):
    """fração do tempo que um satélite de inclinação i passa entre as latitudes a e b (graus, um hemisfério)"""
    i=min(i,180-i); f=lambda x: asin(min(1,sin(radians(min(x,i)))/sin(radians(i))))/pi
    return f(b)-f(a)
def faixas(passo=10):
    o=[]
    for a in range(0,90,passo):
        b=a+passo; n=sum(q*fracao(i,a,b) for i,q in CAMADAS.items())          # satélites, um hemisfério
        area=2*pi*R*R*(sin(radians(b))-sin(radians(a)))/1e6                     # milhões de km2 no chão
        o.append((a,b,n,n/area))
    return o
if __name__=='__main__':
    print('operacionais',sum(CAMADAS.values()),CAMADAS,'nos dois hemisférios',round(2*sum(x[2] for x in faixas())))
    for a,b,n,d in faixas(): print(f'{a}-{b} graus: {n:6.0f} satélites, {d:5.1f} por milhão de km2')
    m=max(faixas(),key=lambda x:x[3]); u=faixas()[-1]; print('razão máximo/polo',round(m[3]/u[3],1),'equador',round(faixas()[0][3],1))
    print('Starlink entre os ativos (18/11/2026)',round(11195/17247*100,1),'%')
    print('Voyager 1: km/s',round(61155/3600,1),'| anos até Proxima (4,24 anos-luz)',round(4.24*AL/(61155*24*365.25)),'| voltas da Terra por dia-luz km',round(C*86400/1e9,2),'bi')
    for n,k in dict(lua=384400,marte=56e6,jupiter=590e6,saturno=1.2e9,plutao=4.77e9,voyager=25.9e9).items(): print('luz até',n,round(k/C,1),'s',round(k/C/60,1),'min',round(k/C/3600,2),'h')
    print('Proxima em km',4.24*AL)
    D=12742; e=8.0 # ervilha de 8 mm
    for n,k in dict(lua=384400,sol=149.6e6,voyager=25.9e9).items(): print('ervilha:',n,round(k/D*e/1000,2),'m')
    print('Sol',round(1391000/D*e/10),'cm')
    print('equação do foguete, parte da massa que é combustível:',[round((1-exp(-x))*100) for x in(1,2,3)])
    print('Orville 120 pés',120*.3048,'| 852 pés',852*.3048,'| 27 mph',27*1.609,'| 60 mph',60*1.609)
    print('Isp: NERVA 841 s',841*9.80665/1000,'RS-25 452 s',452*9.80665/1000,'NEXT-C 4220 s',4220*9.80665/1000,'RDE 290 s',290*9.80665/1000)
    print('dias entre 1783 e 2026',2026-1783,'| Tereshkova a Savitskaia',1982-1963)
