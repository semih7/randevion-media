import numpy as np, sys
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
SR=44100; BPM=100; beat=60/BPM; DUR=15.0
N=int(SR*DUR); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
def mtof(m): return 440*2**((m-69)/12)
def env(n,a,d,s,r,sus):
    t=np.arange(n)/SR; e=np.zeros(n)
    A=int(a*SR); D=int(d*SR); S_=int(sus*SR)
    e[:A]=np.linspace(0,1,A,endpoint=False) if A else 0
    e[A:A+D]=np.linspace(1,s,len(e[A:A+D]))
    e[A+D:S_]=s
    rel=n-S_
    if rel>0: e[S_:]=s*np.exp(-np.arange(rel)/(r*SR))
    return e
def add(sig,t0,pan=0.0,gain=1.0):
    i=int(t0*SR)
    if i>=N: return
    j=min(N,i+len(sig)); s=sig[:j-i]*gain
    L[i:j]+=s*np.cos((pan+1)*np.pi/4); R[i:j]+=s*np.sin((pan+1)*np.pi/4)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def epiano(m,dur):
    n=int((dur+1.2)*SR); t=np.arange(n)/SR; f=mtof(m)
    mod=np.sin(2*np.pi*f*14*t)*np.exp(-t*6)*0.6
    x=np.sin(2*np.pi*f*t+mod)+0.25*np.sin(2*np.pi*2*f*t)*np.exp(-t*3)
    return x*env(n,0.005,0.6,0.35,0.5,dur)
def pluck(m,dur=0.6):
    f=mtof(m); n=int(dur*SR); p=int(SR/f)
    buf=rng.uniform(-1,1,p); out=np.zeros(n)
    for k in range(n):
        out[k]=buf[k%p]; buf[k%p]=0.5*(buf[k%p]+buf[(k+1)%p])*0.996
    return lp(out,5000)*np.exp(-np.arange(n)/SR*3)
def kick():
    n=int(0.45*SR); t=np.arange(n)/SR
    f=48+90*np.exp(-t*30); ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t*7)
def snap():
    n=int(0.25*SR); t=np.arange(n)/SR
    x=hp(rng.uniform(-1,1,n),1800)*np.exp(-t*28)
    return x
def hat(o=False):
    n=int((0.18 if o else 0.06)*SR); t=np.arange(n)/SR
    return hp(rng.uniform(-1,1,n),7000)*np.exp(-t*(18 if o else 70))
def sub(m,dur):
    n=int(dur*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*mtof(m)*t)*env(n,0.01,0.1,0.8,0.08,dur-0.05)
# progression Fmaj7 Am7 Dm7 Bbmaj7, 1 bar each (4 beats = 2.4s)
chords=[[53,57,60,64],[57,60,64,67],[50,57,60,65],[46,57,62,65]]
roots=[41,45,38,46]
bar=4*beat; nb=int(np.ceil(DUR/bar))
for b in range(nb):
    t0=b*bar; ch=chords[b%4]
    for k,m in enumerate(ch): add(epiano(m+12 if k>1 else m,bar*0.95),t0+k*0.012,pan=-0.3+0.2*k,gain=0.11)
    for i,(o,d) in enumerate([(0,1.5),(1.5,1.0),(2.5,1.5)]):
        add(sub(roots[b%4],d*beat),t0+o*beat,gain=0.32)
    arp=[ch[0]+12,ch[1]+12,ch[2]+12,ch[3]+12,ch[2]+12,ch[1]+12,ch[3]+12,ch[2]+24]
    if b>=1:
        for i,m in enumerate(arp): add(pluck(m),t0+i*beat/2,pan=0.45 if i%2 else -0.45,gain=0.16)
    if b>=1:
        for q in range(4):
            if q in (0,2): add(kick(),t0+q*beat,gain=0.55)
            if q in (1,3): add(snap(),t0+q*beat,pan=0.1,gain=0.15)
        for e8 in range(8): add(hat(e8%4==3),t0+e8*beat/2+(0.012 if e8%2 else 0),pan=0.25,gain=0.035 if e8%2 else 0.05)
# opening shimmer at t=0 (no silence at start)
for i,m in enumerate([77,81,84,88]): add(pluck(m,1.4),0.0+i*0.07,pan=-0.5+0.33*i,gain=0.13)
# riser into end scene (~10.85s)
n=int(1.0*SR); t=np.arange(n)/SR; add(hp(rng.uniform(-1,1,n),3000)*(t/1.0)**2*0.035,9.85,gain=1)
mix=np.stack([L,R],1)
fade=np.ones(N); fl=int(1.3*SR); fade[-fl:]=np.linspace(1,0,fl)**1.5
mix*=fade[:,None]; mix/=np.max(np.abs(mix))*1.12
wavfile.write(sys.argv[1],SR,(mix*32767).astype(np.int16))
