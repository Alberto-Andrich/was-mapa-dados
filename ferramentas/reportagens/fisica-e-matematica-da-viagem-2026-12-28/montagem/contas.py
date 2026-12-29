#!/usr/bin/env python3
"""Todas as contas da reportagem "Física e matemática da viagem", para conferir. Uso: python3 -B contas.py
Não depende de nada fora da biblioteca padrão. Se um número do texto mudar, mudar aqui primeiro."""
from math import *
R=6371.0088; G0=9.80665; C=299792.458; GM=398600.4418
def p(n,v): print(f'{n:.<74} {v}')
print('1. A sombra')
p('7,2 graus cabem no círculo',360/7.2); p('50 x 5.000 estádios',50*5000)
for e in(157.5,185): p(f'250.000 estádios de {e} m, em km',250000*e/1000)
p('meridiano terrestre real, km',40007.86)
lat=lambda a,b:abs(a-b); p('Alexandria (31,20) a Assuã (24,09), graus de latitude',lat(31.20,24.09))
def dist(a,b,c,d):
    a,b,c,d=map(radians,(a,b,c,d)); return 2*R*asin(sqrt(sin((c-a)/2)**2+cos(a)*cos(c)*sin((d-b)/2)**2))
p('distância em linha reta, km',dist(31.20,29.92,24.09,32.90)); p('diferença de longitude, graus',32.90-29.92)
h=.3215; dip=acos(R/(R+h)); p('mergulho do horizonte num morro de 321,5 m, minutos de arco',degrees(dip)*60)
f=lambda m:h*cos(radians(m/60))/(1-cos(radians(m/60))); p('raio com 34 minutos, km',f(34)); p('erro no raio com 1 minuto a mais, %',(f(35)/f(34)-1)*100)
print('2. Tempo e lugar')
p('graus por hora',360/24); p('km no equador por minuto de relógio',2*pi*6378.137/1440); p('por segundo, m',2*pi*6378.137/86400*1000)
p('5,1 s em minutos de arco',5.1*15/60); p('5,1 s na latitude da Jamaica (18), km',2*pi*6378.137*cos(radians(18))/86400*5.1)
p('meio grau no equador, km',2*pi*6378.137/720); p('meio grau em minutos de tempo',2)
p('Mestre João: 17 menos 16,35 graus, km',(17-16.35)*111.2); p('erro de 4 a 5 graus, km',(4*111.2,5*111.2))
print('3. Mar'); p('Havaí (Maui 20,9 N) ao Taiti (17,5 S), km',dist(20.9,-156.6,-17.53,-149.57)); p('1 de maio a 4 de junho, dias',34)
print('4. Mapas e triângulos')
p('África / Groenlândia em área',30.37/2.166); p('Mercator: esticão em área a 72 graus',1/cos(radians(72))**2); p('a 60 graus, em comprimento',1/cos(radians(60)))
x=[28991.6,29005.3,29001.8,28998.6,29026.1,28990.4]; m=sum(x)/6; p('média das seis estações, pés',m); p('em metros (29.002 pés)',29002*.3048); p('distância entre a maior e a menor, m',(max(x)-min(x))*.3048)
p('diferença até 8.848,86 m',8848.86-29002*.3048); p('em %',(8848.86-29002*.3048)/8848.86*100)
p('o que a curvatura esconde a 160 km (sem refração), m',(R/cos(160/R)-R)*1000)
print('5. Mar e vento')
T=20; p('ondulação de 20 s: velocidade da energia, km/h',G0*T/(4*pi)*3.6); p('dias para 16.000 km',16000/(G0*T/(4*pi)*3.6)/24)
p('maré: intervalo entre cheias, h',24.8412/2); p('zigue-zague a 45 graus: caminho a mais, %',(sqrt(2)-1)*100)
print('6. Pressão')
def agua(z,la=11.3):
    """pressão do mar (dbar) a z metros: inverte a fórmula UNESCO 1983 (Fofonoff e Millard)"""
    s=sin(radians(la))**2; prof=lambda P:((((-1.82e-15*P+2.279e-10)*P-2.2512e-5)*P+9.72659)*P)/(9.780318*(1+(5.2788e-3+2.36e-5*s)*s)+1.092e-6*P)
    a,b=0,20000
    for _ in range(80):
        c=(a+b)/2
        if prof(c)<z: a=c
        else: b=c
    return a
atm=lambda d:d*1e4/101325+1
for z in(10,4000,10916,10935): p(f'a {z} m no mar, atmosferas (com o ar em cima)',atm(agua(z)))
p('a 10.916 m, toneladas-força por cm2',agua(10916)*1e4/9.80665/1e4/1000)
def isa(h):
    if h<=11000: return (1-2.25577e-5*h)**5.25588
    return .223361*exp(-(h-11000)/6341.62)
for z in(4298,8849,15781): p(f'atmosfera padrão a {z} m, fração',isa(z))
p('Everest medido: 253/760',253/760); p('água ferve a (Antoine, 253 mmHg), graus C',1730.63/(8.07131-log10(253))-233.426)
p('27,1 dividido... mercúrio: 3 polegadas francesas em cm',3*2.707); p('fundo / topo do Everest',atm(agua(10916))/(253/760))
def frio(t,v): return 13.12+.6215*t-11.37*v**.16+.3965*t*v**.16
p('sensação a -20 com vento de 40 km/h (fórmula de 2001)',frio(-20,40)); p('Trieste: descida em 4h47, m/s',10916/(4*3600+47*60))
print('7. Ar'); p('14-bis: 220 m em 21,2 s, km/h',220/21.2*3.6); p('1709 a 1783, anos',1783-1709); p('ar acima de 15.781 m, %',isa(15781)*100)
rho=lambda t:101325/(287.05*(t+273.15)); p('1 m3 de ar a 20 e a 100 graus C, kg',(rho(20),rho(100),rho(20)-rho(100)))
print('8. Órbita'); a=R+400; v=sqrt(GM/a); p('velocidade a 400 km, km/s e km/h',(v,v*3600)); p('volta, min',2*pi*a/v/60); p('voltas por dia',86400/(2*pi*a/v))
p('gravidade a 400 km, fração',(R/a)**2); p('queda em 1 s, m',.5*GM/a**2*1000); p('energia por kg, MJ',v*v/2); p('litros de água evaporados por kg (de 20 graus)',v*v/2/(4.186e-3*80+2.257))
rg=26561.75; vg=sqrt(GM/rg); ger=GM/C**2*(1/6378.137-1/rg)*86400e6; esp=(vg**2-.4651**2)/(2*C**2)*86400e6
p('GPS: gravidade adianta, microssegundos/dia',ger); p('GPS: velocidade atrasa',esp); p('saldo',ger-esp); p('saldo em km/dia',38e-6*C); p('um microssegundo, m',C*1e-3)
p('altitude do GPS, km',rg-R)
