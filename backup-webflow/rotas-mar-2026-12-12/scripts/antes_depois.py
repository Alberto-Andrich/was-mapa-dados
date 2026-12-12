import json,sys,numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,'/home/claude/work'); from geo import M,R,W
A={r['id']:r for r in json.load(open(sys.argv[1]))['rotas']}
B={r['id']:r for r in json.load(open(sys.argv[2]))['rotas']}
OUT=sys.argv[3]
def parts(r):
    P=r['pts']; pc=r.get('pc') or [[0,len(P)]]; s=0; out=[]
    for m,c in pc: out.append(P[s:s+c]); s+=c
    return out
def unwrap(seg,cx):
    """desloca cada ponto para perto do centro do quadro e quebra a linha onde ela salta de um lado ao outro"""
    out=[[]]
    for x,y in seg:
        while x-cx>180: x-=360
        while x-cx<-180: x+=360
        if out[-1] and abs(x-out[-1][-1][0])>180: out.append([])
        out[-1].append((x,y))
    return out
def panel(ax,rid,box,title):
    x0,x1,y0,y1=box
    r0=max(0,int((90-y1)/R)); r1=min(M.shape[0],int((90-y0)/R)); c0=int((x0+180)/R); c1=int((x1+180)/R)
    k=max(1,int(max(r1-r0,c1-c0)/1400))
    sub=M[r0:r1:k][:, np.arange(c0,c1,k)%W]
    img=np.where(np.isin(sub,(1,2)),0.82,1.0)
    ax.imshow(img,extent=(x0,x1,90-r1*R,90-r0*R),cmap='gray',vmin=0,vmax=1,interpolation='nearest',aspect='auto')
    cx=(x0+x1)/2
    for col,lw,lab,RR in (('#d1495b',1.4,'antes',A),('#1f5fa8',1.2,'depois',B)):
        for seg in parts(RR[rid]):
            for pc_ in unwrap(seg,cx):
                if len(pc_)>1: ax.plot([p[0] for p in pc_],[p[1] for p in pc_],'-',color=col,lw=lw,label=lab)
    ax.set_xlim(x0,x1); ax.set_ylim(y0,y1); ax.set_title(title,fontsize=10)
    ax.set_aspect(1/np.cos(np.radians((y0+y1)/2)))
    h,l=ax.get_legend_handles_labels(); ax.legend(h[:1]+h[-1:],['antes','depois'],loc='lower left',fontsize=8)
CASES=[
 ('gama','Vasco da Gama, 1497–1498',(-30,85,-42,45),'Chifre da África e costa leste',(35,60,-12,16)),
 ('magalhaes','Magalhães e Elcano, 1519–1522',(-100,260,-60,60),'Estreito de Magalhães',(-76,-64,-56,-50)),
 ('zhenghe','Zheng He, 7ª viagem, 1431–1433',(40,125,-10,35),'Malaca, Sumatra e Sri Lanka',(78,106,-1,12)),
 ('cook','Cook, 1ª viagem do Endeavour, 1768–1771',(-10,350,-60,60),'Nova Zelândia',(165,180,-48,-34)),
 ('franklin','Franklin, 1845–1848',(-110,5,45,80),'Groenlândia e Arquipélago Ártico',(-105,-40,58,78)),
 ('colombo','Colombo, 1ª viagem, 1492–1493',(-85,0,15,45),'Bahamas, Cuba e Hispaniola',(-80,-66,18,26)),
]
for rid,t,b1,t2,b2 in CASES:
    fig,axs=plt.subplots(1,2,figsize=(16,7))
    panel(axs[0],rid,b1,t); panel(axs[1],rid,b2,t2)
    fig.suptitle(f'{t} — vermelho: traçado antigo; azul: traçado corrigido (pelo mar)',fontsize=12)
    fig.tight_layout(); fig.savefig(f'{OUT}/{rid}.png',dpi=90); plt.close(fig)
    print(rid)
