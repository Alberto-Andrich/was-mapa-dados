# trilha original sintetizada (sem amostras de terceiros). uso: python3 -B som.py <pasta>
import sys,os,wave,numpy as np
from faz import DEST,T0,DW,TF,FIM,TOT
src=open(os.path.dirname(os.path.abspath(__file__))+'/../../reel/som.py').read(); src=src[src.index('SR=48000'):src.index('ini=np.cumsum')].replace('sum(c[1] for c in CENAS)',str(TOT)); exec(src)
A=55.; poe(boom(),0,.5); poe(sobe(1.6),T0-1.6,.3); poe(pad([A,A*1.5,A*2,A*3],T0+DW*4+.6,.8,.8),0,.13); poe(pad([A*.891,A*1.335,A*1.782,A*2.67],DW*4+.8,.6,.8),T0+DW*4,.15)
for i in range(len(DEST)):
    poe(taiko(),T0+DW*i,.85,(-1)**i*.12); poe(taiko(.6,170,80,.4),T0+DW*i+DW*.5,.28,.2); poe(tic(),T0+DW*i+.1,.22)
t=T0
while t<TF-.05: poe(pulso(A*(2 if t<T0+DW*4 else 1.782),.2),t,.2+.06*(t-T0)/(TF-T0)); t+=DW/8
poe(sobe(1.4),TF-1.4,.42); poe(boom(),TF,.7); poe(pad([A,A*1.5,A*2,A*2.52,A*3],3.8,.08,1.2),TF,.24)
poe(boom(),FIM,.55); poe(pad([A,A*1.5,A*2,A*2.52,A*4],TOT-FIM,.1,1.6),FIM,.2); poe(taiko(),FIM+.95,.6)
s=np.stack([L,Rr],1); s=np.tanh(s/np.abs(s).max()*1.7)*.86; n=int(.5*SR); s[-n:]*=np.linspace(1,0,n)[:,None]
w=wave.open(sys.argv[1]+'/som.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((s*32767).astype('<i2').tobytes()); w.close()
