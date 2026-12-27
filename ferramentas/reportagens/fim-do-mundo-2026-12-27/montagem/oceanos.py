#!/usr/bin/env python3
"""O ponto mais isolado de cada oceano (27/12/2026). Conta da WAS para "Onde é o fim do mundo?".
Base: GSHHG 2.3.6, resolução máxima, com as ilhas pequenas (Wessel e Smith), como vem no pacote basemap-data-hires 2.0.0.
Preparar, fora do repositório:
  pip install numpy scipy numba pyproj; pip download --no-deps basemap-data-hires -d x; unzip x/*.whl -d y
Uso: python3 -B oceanos.py y/mpl_toolkits/basemap_data [área mínima da ilha em km²]
Como faz: (1) toda a linha de costa de terra (nível 1), com ponto novo onde o trecho passa de 2 km; (2) grade de 0,25 grau com a distância à
costa mais próxima; (3) em cada máximo local, sobe até o topo com distância no elipsoide WGS84. Provas: Ponto Nemo (NOAA 2.688; Barnes 2019 com GSHHG 2.704,8), Atlântico Norte (2.033,9) e Índico (1.943,4).
Resultado de 27/12/2026: Atlântico Sul 1.794,4 km em 38,1055 S, 33,0727 O (a conta aberta Point Vova dá 1.789 numa grade). Longe de qualquer limite.
Limites (Organização Hidrográfica Internacional, S-23, 1953): Atlântico Norte e Sul se dividem no equador; Atlântico até o meridiano do cabo
Agulhas (20 L) e, a oeste, até o do cabo Horn (67°16' O); Índico de 20 L até o do cabo Sudeste da Tasmânia (perto de 147 L).
Ao sul paramos em 60 S (o Oceano Austral do rascunho de 2000); o programa diz se o ponto cai na borda."""
import sys,math,numpy as np
from scipy.spatial import cKDTree
from pyproj import Geod
P=sys.argv[1]; AMIN=float(sys.argv[2]) if len(sys.argv)>2 else 0
G=Geod(ellps='WGS84'); R=6371.0088
def xyz(lo,la):
    lo=np.radians(lo); la=np.radians(la); c=np.cos(la); return np.stack([c*np.cos(lo),c*np.sin(lo),np.sin(la)],-1)
raw=open(P+'/gshhs_f.dat','rb').read(); lon=[]; lat=[]; nome=[]; n=0
for i,l in enumerate(open(P+'/gshhsmeta_f.dat')):
    t,a,k,s,no,b,nb,d=l.split()[:8]
    if t not in('1','5') or float(a)<AMIN: continue
    q=np.frombuffer(raw,dtype='<f4',count=int(nb)//4,offset=int(b)).reshape(-1,2).astype(float)
    if len(q)>1:
        D=np.hypot((q[1:,0]-q[:-1,0])*np.cos(np.radians(q[:-1,1])),q[1:,1]-q[:-1,1])*111.2
        for j in np.nonzero(D>2)[0]:
            if abs(q[j+1,0]-q[j,0])>180 or q[j,1]<-89 or q[j+1,1]<-89: continue
            m=int(D[j]//2)+1; f=np.linspace(0,1,m+1)[1:-1]; lon.append(q[j,0]+f*(q[j+1,0]-q[j,0])); lat.append(q[j,1]+f*(q[j+1,1]-q[j,1])); nome.append(np.full(m-1,i))
    lon.append(q[:,0]); lat.append(q[:,1]); nome.append(np.full(len(q),i)); n+=1
lon=np.concatenate(lon); lat=np.concatenate(lat); lon=(lon+180)%360-180
print(f'{n} polígonos de terra, {len(lon)} pontos de costa, área mínima {AMIN} km2')
T=cKDTree(xyz(lon,lat)); arc=lambda d:2*np.arcsin(d/2)*R
def geo(lo,la,ix): return G.inv(np.full(len(ix),lo),np.full(len(ix),la),lon[ix],lat[ix])[2]/1000
def topo(lo,la):
    def perto():
        d0=arc(T.query(xyz(lo,la))[0]); return np.array(T.query_ball_point(xyz(lo,la),2*math.sin((d0+120)/R/2)))
    ix=perto(); lo0,la0=lo,la; best=geo(lo,la,ix).min(); p=.2
    while p>1e-5:
        if abs(la-la0)>.3 or abs(lo-lo0)*math.cos(math.radians(la))>.3: ix=perto(); lo0,la0=lo,la   # andou: refaz a lista de costas
        th=np.arange(16)*math.pi/8; c=[(lo+p*math.cos(t)/max(.05,math.cos(math.radians(la))),la+p*math.sin(t)) for t in th]
        v=[geo(a,b,ix).min() for a,b in c]; m=int(np.argmax(v))
        if v[m]>best: best=v[m]; lo,la=c[m]
        else: p/=2
    d=geo(lo,la,ix); o=np.argsort(d); toca=[]
    for j in o[:200000]:
        if d[j]>best+3: break
        if all(G.inv(lon[ix[j]],lat[ix[j]],x,y)[2]>150000 for x,y,_ in toca): toca.append((lon[ix[j]],lat[ix[j]],d[j]))
    return best,(lo+180)%360-180,la,toca
def maximos(lo0,lo1,la0,la1,k=2,mar=True):
    LO=np.arange(lo0,lo1+1e-9,.25); LA=np.arange(la0,la1+1e-9,.25); X,Y=np.meshgrid(LO,LA); Z=arc(T.query(xyz(X,Y),workers=-1)[0]); r=[]
    from scipy.ndimage import maximum_filter
    for i,j in zip(*np.nonzero((Z==maximum_filter(Z,25,mode='nearest'))&(Z>900))): r.append((Z[i,j],X[i,j],Y[i,j],i in(0,len(LA)-1) or j in(0,len(LO)-1)))
    return sorted(r,reverse=True)[:k]
if __name__=='__main__':
    def diz(nm,r,ref=None):
        if r[3]: print(f'{nm}: {r[0]:.0f} km na grade, em {r[2]:.2f}, {r[1]:.2f}: na borda da área, não é topo'); return
        b,lo,la,t=topo(r[1],r[2]); e=f' | publicado {ref}: diferença {100*(b/ref-1):+.2f}%' if ref else ''
        print(f'{nm}: {b:.1f} km em {la:.4f}, {lo:.4f}{e}\n   toca: '+'; '.join(f'{y:.3f},{x:.3f} ({d:.1f})' for x,y,d in t))
    # as provas e os oceanos; caixas sem terra firme no meio
    diz('PROVA Ponto Nemo',maximos(-150,-90,-60,-30,1)[0],2688)
    diz('PROVA Atlântico Norte',maximos(-60,-25,5,45,1)[0],2033.9)
    diz('PROVA Índico (Barnes 2019, GSHHG)',maximos(60,125,-60,-30,1)[0],1943.38)
    for nm,cx in (('Atlântico Sul',(-34,8,-60,0)),('Atlântico Sul, oeste',(-67.25,-34,-60,-42)),('Atlântico Sul, leste',(8,20,-60,-36)),('Índico, norte',(55,95,-30,5)),('Índico, sul',(20,146.9,-60,-30))):
        for k,r in enumerate(maximos(*cx,3)): diz(f'{nm} {k+1}',r)
    # conferência dos continentes que entram no mapa (Garcia-Castellanos e Lombardo, 2007)
    for nm,lo,la,ref in (('África',26.17,5.65,1814),('América do Norte',-101.97,43.36,1639),('América do Norte 43,46',-101.97,43.46,1639),('Austrália',132.27,-23.17,928)):
        d=arc(T.query(xyz(lo,la))[0]); print(f'{nm}: {d:.0f} km na esfera no ponto publicado ({ref})')
