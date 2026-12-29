"""Faz terra.json (o mar do infográfico do chá) a partir da Natural Earth já guardada em v1/mini/mini-base.json. Domínio público. Rodar só se mudar o recorte: python3 -B costa.py"""
import json,os
A=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(A+'/../../../..')
X0,X1,Y0,Y1=-22,146,-14,66; S=1000/(X1-X0); K=1.15
def P(x,y): return ((x-X0)*S,(Y1-y)*S*K)
def corta(r):
    for eixo,lim,m in((0,X0,1),(0,X1,-1),(1,Y0,1),(1,Y1,-1)):
        o=[]
        for i in range(len(r)):
            a,b=r[i-1],r[i]; da,db=(a[eixo]-lim)*m,(b[eixo]-lim)*m
            if (da<0)!=(db<0):
                t=da/(da-db); o.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
            if db>=0: o.append(tuple(b))
        r=o
        if not r: return r
    return r
def rdp(p,e):
    fica=[False]*len(p); fica[0]=fica[-1]=True; pil=[(0,len(p)-1)]
    while pil:
        a,b=pil.pop()
        if b-a<2: continue
        (x1,y1),(x2,y2)=p[a],p[b]; dx,dy=x2-x1,y2-y1; n=(dx*dx+dy*dy)**.5; m=0;k=0
        for i in range(a+1,b):
            x,y=p[i]; d=abs(dy*(x-x1)-dx*(y-y1))/n if n else ((x-x1)**2+(y-y1)**2)**.5
            if d>m: m,k=d,i
        if m>e: fica[k]=True; pil+=[(a,k),(k,b)]
    return [q for q,f in zip(p,fica) if f]
def area(p): return abs(sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p))))/2
o=''
for f in json.load(open(R+'/v1/mini/mini-base.json'))['ocean']['features']:
    g=f['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for p in ps:
        for r in p:
            c=corta([q[:2] for q in r])
            if len(c)<3: continue
            c=rdp([P(*q) for q in c]+[P(*c[0])],1.3)
            if len(c)<4 or area(c)<25: continue
            o+='M'+'L'.join(f'{x:.0f} {y:.0f}' for x,y in c)+'Z'
json.dump({'mar':o,'h':round((Y1-Y0)*S*K)},open(A+'/terra.json','w')); print(len(o))
