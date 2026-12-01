import numpy as np
from scipy import signal
from scipy.io import wavfile
SR=48000; DUR=19.0; N=int(DUR*SR)+SR*3; rng=np.random.default_rng(11)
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

# accroche : trois coups, puis la question
for t0,g in [(0.12,.9),(0.72,.9),(1.30,1.05)]: add(dry,t0,impact(g),1,0)
for k,n in enumerate([45,52,57]): add(wet,1.85+k*.02,piano(n,1.6,.7),1,-.2+.2*k)
add(wet,2.0,whoosh(.45),.7,.2)                       # balayage vers le quiz
# compte à rebours : battement + tic à chaque seconde
for k,tt in enumerate([3.3,4.3,5.3]):
    add(wet,tt,tick(1800+300*k),1.2,0); add(dry,tt,kick(),.9,0); add(dry,tt+.28,kick(),.5,0)
tt=5.8
while tt<6.28: add(wet,tt,tick(2600),.7,rng.uniform(-.2,.2)); tt+=.06
add(wet,4.0,riser(2.3),.35,0)
# clic + bonne réponse
add(dry,6.3,tick(1200),1.5,0); add(dry,6.3,hat(),2,0)
for k,n in enumerate([72,76,79,84]): add(wet,6.36+k*.05,piano(n,1.2,.75),1,-.3+.2*k)
# révélation
add(wet,6.95,whoosh(.45),.6,-.2)
add(dry,7.4,impact(1.25,True),1,0); add(dry,7.95,impact(.7),1,0)
for t0,t1,n in [(7.4,9.2,29)]:
    t=T(t1-t0); f=440*2**((n-69)/12); add(dry,t0,np.sin(2*np.pi*f*t)*.3*np.minimum(1,(t1-t0-t)/.3).clip(0,1),1,0)
add(wet,8.8,whoosh(.45),.7,.3)
# fiche : pulsation douce
b=.5; tt=9.4
while tt<15.2: add(dry,tt,kick(),.45,0); add(dry,tt+.25,hat(),.45,.3); tt+=b
for t0,t1,n in [(9.4,12.95,33),(12.95,15.2,31)]:
    t=T(t1-t0); f=440*2**((n-69)/12); add(dry,t0,np.sin(2*np.pi*f*t)*.2*np.minimum(1,t/.05)*np.minimum(1,(t1-t0-t)/.1).clip(0,1),1,0)
add(wet,10.15,whoosh(.4),.4,-.3); add(wet,12.55,whoosh(.4),.4,.3)
add(dry,11.75,impact(.65),1,0); add(dry,13.95,impact(.95),1,0)
add(wet,14.0,riser(1.3),.5,0)
add(dry,15.3,impact(1.1,True),1,0)
for k,n in enumerate([57,64,69,72,76]): add(wet,15.35+k*.04,piano(n,3,.8),1,-.3+.15*k)
add(wet,16.6,tick(1800),.6,0)
L=int(2.4*SR); t=np.arange(L)/SR; I=[]
for _ in range(2):
    nz=lp(rng.normal(0,1,L)*np.exp(-t/.55),5000); I.append(nz/np.sqrt(np.sum(nz**2)))
rev=np.stack([signal.fftconvolve(wet[:,c],I[c])[:N] for c in range(2)],axis=1)
mix=(wet*.8+rev*.7+dry)[:int(DUR*SR)]
fo=int(1.2*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5
mix=np.tanh(mix/np.max(np.abs(mix))*1.6)/np.tanh(1.6)*.9
wavfile.write('/home/claude/reel/afg.wav',SR,(mix*32767).astype(np.int16)); print('ok')
