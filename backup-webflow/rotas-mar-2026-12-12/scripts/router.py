import numpy as np, math, scipy.ndimage as nd
from skimage.graph import MCP_Geometric
import geo
from geo import M,R,H,W,km,unwrap
def window(a,b,pad):
    x0=min(a[0],b[0])-pad; x1=max(a[0],b[0])+pad
    y0=max(-85,min(a[1],b[1])-pad); y1=min(89.9,max(a[1],b[1])+pad)
    return x0,x1,y0,y1
def get_mask(x0,x1,y0,y1,k,extra_water=None):
    r0=int((90-y1)/R); r1=int((90-y0)/R)
    c0=int(math.floor((x0+180)/R)); c1=int(math.floor((x1+180)/R))
    r1=r0+((r1-r0)//k)*k; c1=c0+((c1-c0)//k)*k
    cols=np.arange(c0,c1)%W
    sub=M[r0:r1][:,cols]
    land=(sub!=0)
    if k>1:
        h=(r1-r0)//k; w=(c1-c0)//k
        land=land.reshape(h,k,w,k).mean(axis=(1,3))>0.5
    return land,r0,c0
def route(a,b,canais=(),maxcells=2.5e6,pad=None,coast_km=12.0,pen=3.0,depth=0):
    """sea path from a to b (lon,lat). returns list of [lon,lat] (inner points, a/b excluded), info"""
    b=unwrap(a,b)
    ext=max(abs(b[0]-a[0]),abs(b[1]-a[1]))
    if pad is None: pad=max(2.5,0.6*ext)
    for attempt in range(4):
        x0,x1,y0,y1=window(a,b,pad)
        area=(x1-x0)*(y1-y0)/(R*R)
        k=max(1,int(math.ceil(math.sqrt(area/maxcells))))
        land,r0,c0=get_mask(x0,x1,y0,y1,k)
        res=R*k
        y1=90-r0*R; x0=c0*R-180  # align to grid edges
        # canals burn (water) if allowed
        for cn in canais:
            line=geo.CANAIS[cn][1]
            for (p,q) in zip(line,line[1:]):
                for t in np.linspace(0,1,60):
                    lon=p[0]+t*(q[0]-p[0]); lat=p[1]+t*(q[1]-p[1])
                    for sh in (0,360,-360):
                        r=int((90-lat)/R-r0)//k; c=int(math.floor((lon+sh+180)/R)-c0)//k
                        if 0<=r<land.shape[0] and 0<=c<land.shape[1]: land[max(0,r-1):r+2,max(0,c-1):c+2]=False
        water=~land
        dist=nd.distance_transform_edt(water)*res*111.0  # km approx (lat units)
        cost=np.where(water,1.0+pen*np.exp(-dist/coast_km),np.inf)
        def cell(p):
            r=int((y1-p[1])/res); c=int((p[0]-x0)/res)
            r=min(max(r,0),land.shape[0]-1); c=min(max(c,0),land.shape[1]-1)
            if water[r,c]: return (r,c)
            # nearest water within 1 deg
            kk=max(2,int(1.5/res))
            rr0=max(0,r-kk); cc0=max(0,c-kk)
            s=water[rr0:r+kk+1,cc0:c+kk+1]
            if not s.any(): return None
            rs,cs=np.nonzero(s); latc=math.cos(math.radians(p[1]))
            dd=((rs+rr0-r))**2+((cs+cc0-c)*latc)**2; j=int(dd.argmin())
            if math.sqrt(dd[j])*res*111.0>30: return None
            return (int(rs[j]+rr0),int(cs[j]+cc0))
        lab,nl=nd.label(water,structure=np.ones((3,3)))
        if nl>1:
            cnt=np.bincount(lab.ravel()); cnt[0]=0; main=cnt.argmax()
            water=(lab==main)
            cost[~water]=np.inf
        sa=cell(a); sb=cell(b)
        if sa is None or sb is None: pad*=2; continue
        latm=math.cos(math.radians((y0+y1)/2))
        m=MCP_Geometric(cost,sampling=(1.0,max(0.15,latm)))
        cum,_=m.find_costs([sa],[sb])
        if not np.isfinite(cum[sb]): pad*=2; continue
        tb=m.traceback(sb)
        pts=[(x0+(c+.5)*res, y1-(r+.5)*res) for r,c in tb]
        out=pull(pts,a,b,land,x0,y1,res)
        if k>1 and depth==0:
            # refine hops that cross land at full resolution
            o=[out[0]]
            for p,q in zip(out,out[1:]):
                if geo.seg_land(p,q,end_ignore=0)[0]>1.0:
                    sub,_=route(p,q,canais,maxcells,None,coast_km,pen,depth=1)
                    if sub: o+=sub[1:-1]
                o.append(q)
            out=o
        return out, {'k':k,'res':res}
    return None,{'fail':True}
def free(p,q,land,x0,y1,res,dil=None):
    L=max(abs(q[0]-p[0]),abs(q[1]-p[1]))
    n=int(L/(res*0.5))+2
    t=np.linspace(0,1,n)
    xs=p[0]+t*(q[0]-p[0]); ys=p[1]+t*(q[1]-p[1])
    r=((y1-ys)/res).astype(int); c=((xs-x0)/res).astype(int)
    r=np.clip(r,0,land.shape[0]-1); c=np.clip(c,0,land.shape[1]-1)
    m=land if dil is None else dil
    return not m[r,c].any()
def pull(pts,a,b,land,x0,y1,res):
    """string pulling with clearance; returns smoothed inner points"""
    cl=max(1,int(round(3.0/(res*111))))  # ~3 km clearance in cells
    dil=nd.binary_dilation(land,iterations=cl)
    P=pts; out=[P[0]]; i=0; n=len(P)
    while i<n-1:
        # farthest j with clear LOS (try dilated first, then raw)
        j=n-1; best=i+1
        # binary-ish search by stepping backwards from far end in chunks
        lo=i+1
        cand=None
        step=max(1,(n-1-i)//64)
        for jj in range(n-1,i,-step):
            if free(P[i],P[jj],land,x0,y1,res,dil): cand=jj;break
        if cand is None:
            for jj in range(min(n-1,i+64),i,-1):
                if free(P[i],P[jj],land,x0,y1,res,dil): cand=jj;break
        if cand is None:
            for jj in range(min(n-1,i+64),i,-1):
                if free(P[i],P[jj],land,x0,y1,res): cand=jj;break
        if cand is None: cand=i+1
        # refine forward
        while cand+1<n and free(P[i],P[cand+1],land,x0,y1,res,dil): cand+=1
        out.append(P[cand]); i=cand
    # densify to <=1 deg
    o2=[out[0]]
    for p,q in zip(out,out[1:]):
        L=max(abs(q[0]-p[0]),abs(q[1]-p[1])); nn=int(L/1.0)
        for s in range(1,nn+1):
            t=s/(nn+1); o2.append((p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])))
        o2.append(q)
    return [[((x+180)%360)-180, y] for x,y in o2]
