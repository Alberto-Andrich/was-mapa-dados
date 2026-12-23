# trilha original sintetizada (sem amostras de terceiros)
import numpy as np, wave
from cenas import CENAS
SR=48000; D=sum(c[1] for c in CENAS); N=int(D*SR); L=np.zeros(N); Rr=np.zeros(N); rng=np.random.default_rng(7)
def poe(s,t,g=1,pan=0):
    i=int(t*SR); 
    if i<0: s=s[-i:]; i=0
    s=s[:max(0,N-i)]; L[i:i+len(s)]+=s*g*(1-max(0,pan)); Rr[i:i+len(s)]+=s*g*(1+min(0,pan))
def tt(d): return np.arange(int(d*SR))/SR
def lp(x,f): # um polo via FFT
    X=np.fft.rfft(x); fr=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(fr/f)**4),len(x))
def taiko(d=1.1,f0=120,f1=46,c=.55): t=tt(d); f=f1+(f0-f1)*np.exp(-t*22); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*4.2)+lp(rng.normal(size=len(t)),1400)*np.exp(-t*38)*c*3
def boom(): t=tt(3.4); f=30+58*np.exp(-t*5); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*1.35)*1.3+lp(rng.normal(size=len(t)),700)*np.exp(-t*3)*1.6
def sobe(d): t=tt(d); n=rng.normal(size=len(t)); a=lp(n,900); b=lp(n,5200); m=(t/d)**2; return (a*(1-m)+b*m)*m*1.1
def tic(f=2300): t=tt(.12); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.51*t))*np.exp(-t*60)
def pad(fs,d,at=.6,rl=1.):
    t=tt(d); s=sum(np.sin(2*np.pi*f*k*t+rng.uniform(0,6))/k**1.7*(1+.12*np.sin(2*np.pi*(.17+.05*k)*t)) for f in fs for k in range(1,6)); e=np.minimum(1,t/at)*np.minimum(1,(d-t)/rl); return s*e/len(fs)
def pulso(f,d): t=tt(d); return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*np.minimum(1,t/.004)
ini=np.cumsum([0]+[c[1] for c in CENAS]); A=55.
poe(boom(),0,.55); poe(pad([A,A*1.5,A*2,A*3],ini[6]+.4,.5,.6),0,.16)
poe(sobe(1.5),ini[1]-1.5,.32)
for k in range(1,6): poe(taiko(),ini[k],.8,(-1)**k*.12); 
poe(boom(),ini[5],.45)
for k in range(6,10): poe(taiko(),ini[k],.85); poe(taiko(.6,170,80,.4),ini[k]+.85,.35,.2)
prog=[A*1.189,A*.891*2/2*1.0,A*1.335,A*1.5]
for k,f in enumerate(prog): poe(pad([f,f*1.5,f*2,f*2.52 if k%2==0 else f*3],2.0,.08,.4),ini[6+k],.2)
t=ini[5]+1.4; 
while t<ini[10]-.05: poe(pulso(A*2,.21),t,.22); t+=1.7/8
D7=CENAS[10][1]; poe(pad([A,A*1.5,A*2.38],D7,.4,.15),ini[10],.14)
for k in range(4): poe(tic(),ini[10]+k*D7/4,.5); poe(tic(1500),ini[10]+k*D7/4+D7/8,.18)
poe(sobe(2.2),ini[11]-2.2,.5)
poe(boom(),ini[11],1.); poe(taiko(),ini[11],.6); poe(pad([A,A*1.5,A*2,A*2.52,A*3,A*4],CENAS[11][1],.03,2.2),ini[11],.34)
S=np.stack([L,Rr],1); im=np.zeros_like(S)
for d,g in((.031,.22),(.067,.17),(.113,.12),(.19,.09)): k=int(d*SR); im[k:]+=S[:-k][:,::-1]*g
S=S+im; S=np.tanh(S/np.percentile(np.abs(S),99.7)*.95); S*=.89/np.abs(S).max(); fi=int(.35*SR); S[-fi:]*=np.linspace(1,0,fi)[:,None]
w=wave.open('som.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((S*32767).astype('<i2').tobytes()); w.close(); print(D,ini)
