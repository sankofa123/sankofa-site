import numpy as np
from scipy import signal
from scipy.io import wavfile
SR=48000; DUR=17.0; N=int(DUR*SR)+SR*3; rng=np.random.default_rng(11)
wet=np.zeros((N,2)); dry=np.zeros((N,2))
def add(buf,t0,sig,g=1.0,pan=0.0):
    i=int(t0*SR)
    if i<0: sig=sig[-i:]; i=0
    sig=sig[:N-i]; l=np.cos((pan+1)*np.pi/4)*g; r=np.sin((pan+1)*np.pi/4)*g
    buf[i:i+len(sig),0]+=sig*l; buf[i:i+len(sig),1]+=sig*r
T=lambda d:np.arange(int(d*SR))/SR
lp=lambda x,f:signal.lfilter(*signal.butter(2,f/(SR/2)),x)
hp=lambda x,f:signal.lfilter(*signal.butter(2,f/(SR/2),btype='high'),x)
def impact(g=1.0,big=False):
    t=T(2.6 if big else 1.8)
    sub=np.sin(2*np.pi*np.cumsum(34+70*np.exp(-t*9))/SR)*np.exp(-t*(1.6 if big else 2.4))
    crack=hp(rng.normal(0,1,len(t)),1800)*np.exp(-t*38)*.7
    body=lp(rng.normal(0,1,len(t)),700)*np.exp(-t*6)*.9
    return (sub*1.1+crack+body)*g
def whoosh(d=.45):
    t=T(d); nz=rng.normal(0,1,len(t)); fc=np.geomspace(400,7000,len(t)); y=np.zeros(len(t)); s=0.
    a=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(t)): s+=a[i]*(nz[i]-s); y[i]=s
    return hp(y,150)*(t/d)**2*1.2
def riser(d):
    t=T(d); nz=rng.normal(0,1,len(t)); fc=np.geomspace(200,9000,len(t)); y=np.zeros(len(t)); s=0.
    a=1-np.exp(-2*np.pi*fc/SR)
    for i in range(len(t)): s+=a[i]*(nz[i]-s); y[i]=s
    tone=np.sin(2*np.pi*np.cumsum(np.geomspace(110,880,len(t)))/SR)*.25
    return (hp(y,150)+tone)*(t/d)**2.5
def tick(f=2600):
    t=T(.035); return np.sin(2*np.pi*f*t)*np.exp(-t*140)*.35
def clank():
    t=T(.9); o=sum(np.sin(2*np.pi*f*t)*np.exp(-t*d)*a for f,d,a in [(523,5,.5),(1312,7,.35),(2210,9,.25),(3170,12,.18)])
    return o*.7+hp(rng.normal(0,1,len(t)),3000)*np.exp(-t*60)*.3
def kick():
    t=T(.35); return np.sin(2*np.pi*np.cumsum(45+90*np.exp(-t*30))/SR)*np.exp(-t*9)*.7
def hat():
    t=T(.05); return hp(rng.normal(0,1,len(t)),8000)*np.exp(-t*70)*.18
def piano(n,dur,vel=1.):
    f=440*2**((n-69)/12); t=T(dur+2.5); o=np.zeros(len(t))
    for k in range(1,9): o+=(1/k**1.3)*np.sin(2*np.pi*k*f*t+rng.uniform(0,6.28))*np.exp(-t*(.7+.7*k))
    return o*np.minimum(1,t/.006)*vel*.22
IMP=[(0.12,1.0,False),(2.5,.9,False),(6.2,.95,False),(10.3,1.25,True),(14.15,.7,False)]
for t0,g,big in IMP:
    add(dry,t0,impact(g,big),1,0)
    add(wet,t0-.45,whoosh(),.45,(-.3 if t0<8 else .3))
add(dry,10.42,impact(.8,False),1,0)                       # double impact sur le n° 1
add(wet,8.7,riser(1.55),.7,0)                             # montée avant le n° 1
# tics du compteur, de plus en plus serrés, puis coup sec
for imp in (2.5,6.2,10.3):
    tt=imp+.6
    while tt<imp+1.9:
        add(wet,tt,tick(2400+int(800*(tt-imp-.6))),.8,rng.uniform(-.2,.2)); tt+=max(.035,.12-(tt-imp-.6)*.07)
    add(dry,imp+1.92,clank(),.9,0)
# pulsation de tension 120 BPM, coupée avant le n° 1
b=.5; tt=2.5
while tt<13.9:
    if not (9.7<tt<10.3): add(dry,tt,kick(),.6,0); add(dry,tt+.25,hat(),.6,.3)
    tt+=b
# basse tenue
for t0,t1,n in [(2.5,6.2,33),(6.2,9.7,31),(10.3,13.9,29)]:
    t=T(t1-t0); f=440*2**((n-69)/12); s=np.sin(2*np.pi*f*t)*.25*np.minimum(1,t/.05)*np.minimum(1,(t1-t0-t)/.1).clip(0,1); add(dry,t0,s,1,0)
# fin : accord de piano
for k,n in enumerate([57,64,69,72]): add(wet,14.2+k*.03,piano(n,2.6,.8),1,-.2+.13*k)
add(wet,15.5,tick(1800),.6,0)
L=int(2.4*SR); t=np.arange(L)/SR; I=[]
for _ in range(2):
    nz=lp(rng.normal(0,1,L)*np.exp(-t/.55),5000); I.append(nz/np.sqrt(np.sum(nz**2)))
rev=np.stack([signal.fftconvolve(wet[:,c],I[c])[:N] for c in range(2)],axis=1)
mix=(wet*.8+rev*.7+dry)[:int(DUR*SR)]
fo=int(1.2*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5
mix=np.tanh(mix/np.max(np.abs(mix))*1.6)/np.tanh(1.6)*.9
wavfile.write('/home/claude/reel/top3.wav',SR,(mix*32767).astype(np.int16)); print('ok')
