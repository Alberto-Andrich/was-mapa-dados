
"""Linhas de estrada e rio do Natural Earth. Baixar antes os 3 arquivos ne_10m_roads, ne_10m_rivers_europe e ne_10m_rivers_north_america para a pasta D. Uso: python3 linhas_ne.py linhas-ne.json"""
import json,sys
D='/tmp/lote3/ne/'
def feats(f): return json.load(open(D+f+'.geojson'))['features']
def dp(p,e):
    if len(p)<3: return p
    (x0,y0),(x1,y1)=p[0],p[-1]; dx,dy=x1-x0,y1-y0; n=(dx*dx+dy*dy)**.5 or 1e-9
    d=[(abs(dy*(x-x0)-dx*(y-y0))/n if n>1e-8 else ((x-x0)**2+(y-y0)**2)**.5) for x,y in p[1:-1]]; k=max(range(len(d)),key=d.__getitem__)
    return dp(p[:k+2],e)[:-1]+dp(p[k+1:],e) if d[k]>e else [p[0],p[-1]]
def linhas(f): 
    for x in feats(f):
        g=x['geometry']
        if g: 
            for l in ([g['coordinates']] if g['type']=='LineString' else g['coordinates']): yield x['properties'],[p[:2] for p in l]
def corta(l,b): return [p for p in l if b[0]<=p[0]<=b[1] and b[2]<=p[1]<=b[3]]
r=lambda l:[[round(a,3),round(b,3)] for a,b in l]
o={}
rd=list(linhas('ne_10m_roads'))
near=lambda p,q,e=.004: abs(p[0]-q[0])<e and abs(p[1]-q[1])<e
def seg(a,b):
    for _,l in rd:
        if near(l[0],a) and near(l[-1],b): return l
        if near(l[0],b) and near(l[-1],a): return l[::-1]
    raise SystemExit((a,b))
A,B,C_,S,FB=(-70.326427,-27.379509),(-70.190321,-27.292896),(-69.641773,-26.983564),(-68.301336,-26.884578),(-67.641428,-27.688841)
r31=seg(A,B)+seg(B,C_)[1:]+seg(C_,S)[1:]
o['ruta31']=r(dp(r31,.008)); o['ruta60']=r(dp(seg(S,FB),.008))
us=[l for p,l in rd if p.get('name')=='62' and corta(l,(-104.98,-104.12,31.84,32.48))]
L=[]
print([(l[0],l[-1],len(l)) for l in us])
us.sort(key=lambda l:-max(q[0] for q in l))
for l in us:
    if l[0][0]<l[-1][0]: l=l[::-1]
    L+=l
o['us62']=r(dp(corta(L,(-105.0,-104.1,31.8,32.5)),.002))
sz=[corta(l,(13.0,13.35,47.36,47.6)) for p,l in linhas('ne_10m_rivers_europe') if p.get('name')=='Salzach']; o['salzach']=r(max(sz,key=len))
gr=[corta(l,(-86.52,-85.83,36.95,37.36)) for p,l in linhas('ne_10m_rivers_north_america') if p.get('name')=='Green']; gr=[g for g in gr if len(g)>1]; print([len(g) for g in gr],[ (g[0],g[-1]) for g in gr]); o['green']=r(dp(max(gr,key=len),.003))
json.dump(o,open(sys.argv[1],'w'))
for k,v in o.items(): print(k,len(v),v[0],v[-1])
