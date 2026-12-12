import numpy as np, json, math
R=0.02; H=9000; W=18000
M=np.load('/home/claude/work/mask002.npy')
# burn Bosporus as water (raster breaks it)
def burn(line, val, width=1):
    for (x0,y0),(x1,y1) in zip(line,line[1:]):
        n=int(max(abs(x1-x0),abs(y1-y0))/R*3)+2
        for t in np.linspace(0,1,n):
            r=int((90-(y0+t*(y1-y0)))/R); c=int((x0+t*(x1-x0)+180)/R)
            M[r-width+1:r+width, c-width+1:c+width]=val if not callable(val) else val(M[r-width+1:r+width, c-width+1:c+width])
BOSPORUS=[(29.14,41.26),(29.10,41.20),(29.07,41.15),(29.06,41.10),(29.04,41.06),(29.00,41.02),(28.99,40.96)]
burn(BOSPORUS,0,2)
CANAIS={'suez':(1869,[(32.31,31.29),(32.33,30.9),(32.33,30.6),(32.45,30.3),(32.55,30.0),(32.57,29.9)]),
        'panama':(1914,[(-79.93,9.40),(-79.92,9.30),(-79.85,9.15),(-79.70,9.10),(-79.60,8.98),(-79.55,8.90),(-79.52,8.82)])}
def ocean(r,c): return M[r, c%W]==0
def rcol(lon,lat):
    return min(H-1,max(0,int((90-lat)/R))), int(math.floor((lon+180)/R))%W
def is_land_xy(lon,lat):
    r,c=rcol(lon,lat); return M[r,c] in (1,2)
def unwrap(a,b):
    x=b[0]
    while x-a[0]>180: x-=360
    while x-a[0]<-180: x+=360
    return [x,b[1]]
def km(a,b):
    la1,la2=math.radians(a[1]),math.radians(b[1]); dl=math.radians(b[0]-a[0])
    return 6371*math.acos(max(-1,min(1,math.sin(la1)*math.sin(la2)+math.cos(la1)*math.cos(la2)*math.cos(dl))))
def seg_land(a,b,end_ignore=10.0,end_b=None):
    """km of land along straight lon/lat segment a->b, ignoring end_ignore km at both ends; also longest run"""
    b=unwrap(a,b); L=km(a,b)
    if L<1e-6: return 0,0,L
    n=max(2,int(L/1.0)+1)
    t=np.linspace(0,1,n); xs=a[0]+t*(b[0]-a[0]); ys=a[1]+t*(b[1]-a[1])
    rr=np.clip(((90-ys)/R).astype(int),0,H-1); cc=np.floor((xs+180)/R).astype(int)%W
    land=np.isin(M[rr,cc],(1,2))
    eb=end_ignore if end_b is None else end_b
    d=t*L; ok=(d>end_ignore)&(d<L-eb)
    step=L/(n-1); lk=land&ok
    tot=lk.sum()*step
    run=0;best=0
    for v in lk:
        run=run+1 if v else 0; best=max(best,run)
    return tot,best*step,L
def dist_ocean(p,maxdeg=1.0):
    """km to nearest ocean cell (approx) within maxdeg"""
    r,c=rcol(*p)
    if M[r,c]==0: return 0.0
    k=int(maxdeg/R)
    r0=max(0,r-k); r1=min(H,r+k+1)
    cols=np.arange(c-k,c+k+1)%W
    sub=M[r0:r1][:,cols]==0
    if not sub.any(): return 999.0
    rs,cs=np.nonzero(sub)
    lat=90-(rs+r0+.5)*R; dy=(rs+r0-r)*R*111.2; dx=(cs-k)*R*111.2*math.cos(math.radians(p[1]))
    return float(np.sqrt(dx*dx+dy*dy).min())
def ocean_candidates(p,maxkm=25.0,sectors=12):
    r,c=rcol(*p); k=int(0.35/R)
    r0=max(0,r-k); r1=min(H,r+k+1); cols=np.arange(c-k,c+k+1)%W
    sub=M[r0:r1][:,cols]==0
    rs,cs=np.nonzero(sub)
    if not len(rs): return []
    dy=-(rs+r0-r)*R*111.2; dx=(cs-k)*R*111.2*math.cos(math.radians(p[1]))
    d=np.sqrt(dx*dx+dy*dy); ang=np.arctan2(dy,dx)
    sec=((ang+math.pi)/(2*math.pi)*sectors).astype(int)%sectors
    out=[]
    for s in range(sectors):
        m=(sec==s)&(d<=maxkm)&(d>0.5)
        if m.any():
            j=np.argmin(np.where(m,d,1e9))
            out.append([round(p[0]+dx[j]/(111.2*math.cos(math.radians(p[1]))),3), round(p[1]+dy[j]/111.2,3)])
    return out
def dist_land(p,maxdeg=1.0):
    r,c=rcol(*p)
    if M[r,c]!=0: return 0.0
    k=int(maxdeg/R); r0=max(0,r-k); r1=min(H,r+k+1); cols=np.arange(c-k,c+k+1)%W
    sub=M[r0:r1][:,cols]!=0
    if not sub.any(): return 999.0
    rs,cs=np.nonzero(sub); dy=(rs+r0-r)*R*111.2; dx=(cs-k)*R*111.2*math.cos(math.radians(p[1]))
    return float(np.sqrt(dx*dx+dy*dy).min())
