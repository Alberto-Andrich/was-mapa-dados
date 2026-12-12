import json,sys,math
sys.path.insert(0,'/home/claude/work')
import geo, router
from geo import seg_land, dist_ocean, km, unwrap
V='/home/claude/was-mapa-dados/v1'
SRC=sys.argv[1]; DST=sys.argv[2]; ONLY=set(sys.argv[3].split(',')) if len(sys.argv)>3 and sys.argv[3] else None
d=json.load(open(SRC))
PAR={}
for k,v in json.load(open(f'{V}/mapa-paradas.json'))['rotas'].items(): PAR.setdefault(k,[]).extend([p[:2] for p in v])
for k,v in json.load(open(f'{V}/rotas-paradas.json'))['paradas'].items(): PAR.setdefault(k,[]).extend([p[:2] for p in v])
EXTRA_SHIP={'especiarias','pa-pero-da-covilha-0-1','pa-vasco-nunez-de-balboa-0-0','nansen','shackleton'}
SHIP_RUNS={'mpt1':{1},'mpt2':{1}}
MIXED={'marcopolo','ibnbattuta','humboldt','pa-pero-da-covilha-0-0','pa-richard-burton-0-0','varegues'}  # rotas por terra com trechos de navio: só trechos com uma ponta no mar
CANAIS={'belov-1980':('panama',),'belov-2022':('panama',),'pa-william-beebe-0-0':('panama',)}
cfg=json.load(open('/home/claude/work/config.json')); FDROP={(x[0],tuple(x[1])) for x in cfg.get('forcedrop',[])}
PORTAGE=set(cfg['portage'])      # 'rid:lon,lat>lon,lat' segments kept as straight (real land crossings / portages)
NOSHIP=set(cfg.get('noship',[])); FORCE=set(cfg.get('force',[]))
CACHE={}
def rt(rid,a,b):
    key=(tuple(a),tuple(b),CANAIS.get(rid,()))
    if key not in CACHE:
        p,info=router.route(a,b,canais=CANAIS.get(rid,()))
        if p:
            seq=[a]+p+[b]; L=sum(km(x,unwrap(x,y)) for x,y in zip(seq,seq[1:]))
            CACHE[key]=(p,L)
        else: CACHE[key]=(None,None)
    return CACHE[key]
def skey(rid,a,b): return f'{rid}:{a[0]},{a[1]}>{b[0]},{b[1]}'
log={'snapped':{},'chain':{},'moved':{},'excursion_dropped':{},'excursion_kept':{},'fixed':{},'inland':{},'detour':{},'fail':{},'residual':{},'dropped':{},'portage_kept':{}}
for r in d['rotas']:
    rid=r['id']
    if ONLY and rid not in ONLY: continue
    if rid in NOSHIP or not (r['c']=='RM' or rid in EXTRA_SHIP or rid in SHIP_RUNS or rid in MIXED): continue
    P=r['pts']; n=len(P)
    pc=r.get('pc') or [[0,n]]
    run=[]
    for ri,(m,c) in enumerate(pc): run+=[ri]*c
    runstart={sum(c for m,c in pc[:k]) for k in range(len(pc))}; runend={s-1 for s in [sum(c for m,c in pc[:k+1]) for k in range(len(pc))]}
    par=PAR.get(rid,[])
    prot=[ (i in runstart or i in runend or any(km(P[i],q)<8 for q in par)) for i in range(n)]
    shipseg=lambda i: not (rid in SHIP_RUNS and pc[run[i]][0] not in SHIP_RUNS[rid])
    keep=[i for i in range(n) if (rid,tuple(P[i])) not in FDROP]; moved_once=set(); P=[list(p) for p in P]
    for i in range(n):
        if i not in keep: log['dropped'].setdefault(rid,[]).append(P[i])
    # 1) land excursions: consecutive inland points between two sea/coastal points, on a roughly straight line -> drop them (shortcut error)
    DO=[dist_ocean(p) for p in P]
    i=0
    while i<n:
        if DO[i]>15 and shipseg(i) and rid not in MIXED:
            j=i
            while j+1<n and DO[j+1]>15 and run[j+1]==run[i]: j+=1
            h,k=i-1,j+1
            if h>=0 and k<n and run[h]==run[i]==run[k] and shipseg(h):
                A,B=P[h],P[k]
                Le=sum(km(P[t],unwrap(P[t],P[t+1])) for t in range(h,k))
                Ls=km(A,unwrap(A,B)); mx=max(DO[i:j+1])
                info=dict(seg=[h,k],A=A,B=B,npts=j-i+1,Le=round(Le),Ls=round(Ls),maxkm=round(mx))
                if any(prot[t] for t in range(i,j+1)): info['why']='paradas'
                elif Le>1.35*Ls and Le-Ls>50: info['why']='not straight (river/land leg?)'
                elif skey(rid,A,B) in PORTAGE: info['why']='portage (whitelist)'
                else:
                    p,L=rt(rid,A,B)
                    info['Lsea']=round(L) if L else None
                    if p and (L<=max(10*Ls,Ls+1500) or skey(rid,A,B) in FORCE):
                        for t in range(i,j+1):
                            if t in keep: keep.remove(t)
                        log['excursion_dropped'].setdefault(rid,[]).append(info); i=j+1; continue
                    info['why']='sea path too long (portage?)'
                log['excursion_kept'].setdefault(rid,[]).append(info)
            i=j+1
        else: i+=1
    def eig(i): return 10.0 if (i in runstart or i in runend or geo.is_land_xy(*P[i])) else 1.0
    def status(i,j):
        a,b=P[i],P[j]
        tot,_,Ls=seg_land(a,b,eig(i),eig(j))
        if tot<=3: return ('ok',Ls,None)
        if rid in MIXED and max(geo.dist_land(a),geo.dist_land(b))<=5: return ('ok',Ls,None)
        if skey(rid,a,b) in PORTAGE: return ('portage',Ls,None)
        if dist_ocean(a)>15 or dist_ocean(b)>15: return ('inland',Ls,None)
        p,L=rt(rid,a,b)
        if not p: return ('fail',Ls,None)
        if L/max(Ls,1)>2.5 and L-Ls>100: return ('detour',L,p)
        return ('fix',L,p)
    for it in range(60):
        changed=False
        for x in range(len(keep)-1):
            i,j=keep[x],keep[x+1]
            if run[i]!=run[j] or not shipseg(i): continue
            st,L,p=status(i,j)
            if st not in ('detour','fail'): continue
            if st=='fail': L=1e5
            best=None
            # try dropping i (needs prev in same run) or j (needs next)
            if x>0 and not prot[i] and run[keep[x-1]]==run[i]:
                h=keep[x-1]; s1=status(h,i)[1]+L; s2=status(h,j)
                if s2[0] in ('ok','fix') and s2[1]<0.85*s1 and s1-s2[1]>80: best=(s2[1]/s1,x)
            if x+2<len(keep) and not prot[j] and run[keep[x+2]]==run[j]:
                k=keep[x+2]; s1=L+status(j,k)[1]; s2=status(i,k)
                if s2[0] in ('ok','fix') and s2[1]<0.85*s1 and s1-s2[1]>80 and (best is None or s2[1]/s1<best[0]): best=(s2[1]/s1,x+1)
            if best:
                log['dropped'].setdefault(rid,[]).append(P[keep[best[1]]]); del keep[best[1]]; changed=True; break
            # try moving an endpoint (not run start/end) to a nearby ocean cell
            cur=L
            for (y,prv,nxt) in ((j,i,keep[x+2] if x+2<len(keep) else None),(i,keep[x-1] if x>0 else None,j)):
                if y in runstart or y in runend or prv is None or nxt is None or run[prv]!=run[y] or run[nxt]!=run[y]: continue
                if (rid,y) in moved_once: continue
                base=status(prv,y)[1]+status(y,nxt)[1] if y==i else L+status(j,nxt)[1]
                orig=P[y]; bestc=None
                for cnd in geo.ocean_candidates(orig):
                    P[y]=cnd
                    s1=status(prv,y); s2=status(y,nxt)
                    if s1[0] in ('ok','fix') and s2[0] in ('ok','fix'):
                        tot=s1[1]+s2[1]
                        if tot<0.85*base and base-tot>80 and (bestc is None or tot<bestc[0]): bestc=(tot,cnd)
                P[y]=orig
                if bestc:
                    log['moved'].setdefault(rid,[]).append([orig,bestc[1],round(base),round(bestc[0])])
                    P[y]=bestc[1]; moved_once.add((rid,y)); changed=True; break
            if changed: break
        if not changed: break
    # 2a) intermediate waypoints slightly on land (ports) next to a bad segment: move them to the nearest water (avoids spurs)
    for x in range(1,len(keep)-1):
        i=keep[x]
        if i in runstart or i in runend or not shipseg(i) or rid in MIXED: continue
        if geo.is_land_xy(*P[i]) and dist_ocean(P[i])<=15:
            if True:  # every intermediate waypoint on land near the coast goes to the nearest water
                c=geo.ocean_candidates(P[i],maxkm=15)
                if c:
                    best=min(c,key=lambda q: km(q,P[i])); log['snapped'].setdefault(rid,[]).append([P[i],best]); P[i]=best
    # 2b) chains of consecutive bad segments: route straight from chain start to end if the per-segment version loops
    x=0
    while x<len(keep)-1:
        i,j=keep[x],keep[x+1]
        if run[i]!=run[j] or not shipseg(i) or status(i,j)[0] not in ('fix','detour'): x+=1; continue
        y=x+1
        while y+1<len(keep) and not prot[keep[y]] and run[keep[y+1]]==run[i]:
            if status(keep[y],keep[y+1])[0] in ('fix','detour'): y+=1; continue
            if y+2<len(keep) and not prot[keep[y+1]] and run[keep[y+2]]==run[i] and status(keep[y+1],keep[y+2])[0] in ('fix','detour'): y+=2; continue
            break
        if y-x>=2:
            A=sum(status(keep[t],keep[t+1])[1] for t in range(x,y))
            pB,LB=rt(rid,P[keep[x]],P[keep[y]])
            far=0
            if pB:
                seqB=[P[keep[x]]]+pB+[P[keep[y]]]; dense=[]
                for q1,q2 in zip(seqB,seqB[1:]):
                    q2=unwrap(q1,q2); nn=max(1,int(km(q1,q2)/8))
                    dense+=[[q1[0]+(q2[0]-q1[0])*t/nn,q1[1]+(q2[1]-q1[1])*t/nn] for t in range(nn)]
                dense.append(seqB[-1])
                far=max(min(km(P[keep[t]],q) for q in dense) for t in range(x+1,y))
            if pB and A>1.12*LB and far<=75:
                log['chain'].setdefault(rid,[]).append([keep[x],keep[y],y-x-1,round(A),round(LB),round(far)])
                del keep[x+1:y]
        x=y
    newP=[P[keep[0]]]; add=[0]*len(pc); nfix=0
    for x in range(len(keep)-1):
        i,j=keep[x],keep[x+1]; a,b=P[i],P[j]
        if run[i]!=run[j] or not shipseg(i): newP.append(b); continue
        st,L,p=status(i,j)
        if st in ('ok',): newP.append(b); continue
        if st in ('inland','fail','portage'):
            k={'inland':'inland','fail':'fail','portage':'portage_kept'}[st]
            log[k].setdefault(rid,[]).append([i,a,b,round(seg_land(a,b)[0])]); newP.append(b); continue
        if st=='detour': log['detour'].setdefault(rid,[]).append([i,a,b,round(seg_land(a,b)[2]),round(L)])
        seq=[a]+p+[b]
        res=sum(seg_land(q,s,end_ignore=0)[0] for q,s in zip(seq[1:-2],seq[2:-1]))
        if res>3: log['residual'].setdefault(rid,[]).append([i,round(res)])
        inner=[[round(x_,3),round(y_,3)] for x_,y_ in p]
        inner=[q for q in inner if q!=[round(a[0],3),round(a[1],3)] and q!=[round(b[0],3),round(b[1],3)]]
        newP+=inner; newP.append(b); add[run[i]]+=len(inner); nfix+=1
        log['fixed'].setdefault(rid,[]).append([i,round(seg_land(a,b)[0])])
    # dropped points reduce run counts
    for idx in set(range(n))-set(keep): add[run[idx]]-=1
    if nfix or len(keep)<n:
        r['pts']=newP
        if 'pc' in r: r['pc']=[[m,c+add[k]] for k,(m,c) in enumerate(r['pc'])]
        assert sum(c for m,c in r.get('pc',[[0,len(newP)]]))==len(newP), rid
    print(rid,'fixed',nfix,'dropped',n-len(keep),file=sys.stderr)
json.dump(d,open(DST,'w'),ensure_ascii=False,separators=(',',':'))
json.dump(log,open('/home/claude/work/fixlog.json','w'),ensure_ascii=False)
for k,v in log.items(): print(k,len(v),sum(len(x) for x in v.values()))
