import numpy as np
from scipy import signal
from scipy.io import wavfile
SR=48000; DUR=18.5; N=int(DUR*SR)+SR*3; rng=np.random.default_rng(3)
wet=np.zeros((N,2)); dry=np.zeros((N,2))
def add(buf,t0,sig,g=1.0,pan=0.0):
    i=int(t0*SR); sig=sig[:N-i]; l=np.cos((pan+1)*np.pi/4)*g; r=np.sin((pan+1)*np.pi/4)*g
    buf[i:i+len(sig),0]+=sig*l; buf[i:i+len(sig),1]+=sig*r
hz=lambda n:440*2**((n-69)/12)
def piano(n,dur,vel=1.0):
    f=hz(n); L=int((dur+3)*SR); t=np.arange(L)/SR; o=np.zeros(L)
    for k in range(1,9):
        fk=k*f*np.sqrt(1+.0003*k*k); a=(1/k**1.3)*(.55 if k%2==0 else 1)
        o+=a*np.sin(2*np.pi*fk*t+rng.uniform(0,6.28))*np.exp(-t*(.6+.6*k))
    return o*np.minimum(1,t/.006)*vel*.2
def drone(notes,dur):
    L=int(dur*SR); t=np.arange(L)/SR; o=np.zeros(L)
    for n in notes:
        for c in (-6,0,6): o+=signal.sawtooth(2*np.pi*hz(n)*2**(c/1200)*t+rng.uniform(0,6.28))
    o=signal.lfilter(*signal.butter(4,420/(SR/2)),o)
    env=np.minimum(1,t/3.0)*np.minimum(1,(dur-t)/2.5).clip(0,1)
    return o*env*.03
def thump(g=1.0):
    L=int(1.2*SR); t=np.arange(L)/SR
    return (np.sin(2*np.pi*(42+30*np.exp(-t*8))*t)*np.exp(-t*3.2)+signal.lfilter(*signal.butter(2,500/(SR/2)),rng.normal(0,1,L))*np.exp(-t*7)*.3)*.8*g
def tick():
    L=int(.05*SR); t=np.arange(L)/SR; return np.sin(2*np.pi*1800*t)*np.exp(-t*110)*.12
add(wet,0,drone([33,40,45],DUR),1.0)                      # la mineur grave
for t0,n,v in [(0.25,69,.7),(3.0,72,.6),(6.2,64,.6),(9.6,65,.65),(12.9,67,.55),(15.6,57,.7),(15.62,64,.5),(15.64,69,.5)]:
    add(wet,t0,piano(n,2.5,v),1,-.2+.4*rng.random())
for t0,g in [(0.2,.6),(6.2,1.0),(9.6,1.0),(12.9,.7)]:
    add(dry,t0,thump(g),1,0)
for t0 in np.arange(6.25,7.6,.11): add(wet,t0,tick(),.6,0)
for t0 in np.arange(9.65,11.0,.11): add(wet,t0,tick(),.6,0)
L=int(3.2*SR); t=np.arange(L)/SR; I=[]
for _ in range(2):
    nz=signal.lfilter(*signal.butter(1,4000/(SR/2)),rng.normal(0,1,L)*np.exp(-t/0.9)); I.append(nz/np.sqrt(np.sum(nz**2)))
rev=np.stack([signal.fftconvolve(wet[:,c],I[c])[:N] for c in range(2)],axis=1)
mix=(wet*.7+rev*1.0+dry)[:int(DUR*SR)]
fo=int(2.0*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5
mix=np.tanh(mix/np.max(np.abs(mix))*1.3)/np.tanh(1.3)*.89
wavfile.write('/home/claude/reel/dark.wav',SR,(mix*32767).astype(np.int16)); print('ok')
