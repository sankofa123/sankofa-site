exec(open('/home/claude/reel/top3_sfx.py').read().split('IMP=[')[0].replace('DUR=17.0','DUR=22.0'))
# battement de cœur pendant l'intro
for tt in [0.4,1.25,2.1]: add(dry,tt,kick(),1.1,0); add(dry,tt+.26,kick(),.6,0)
add(dry,0.4,impact(.7),1,0)
add(wet,2.6,whoosh(.5),.4,0)
# remplissage : un tic par paquet de points, de plus en plus serré
import math
N=737; last=-1
for i in range(1,N):
    born=3.2+5.4*(i/(N-1))**(1/2.2)
    if born-last>0.035: add(wet,born,tick(1500+int(1500*i/N)),.55+.4*i/N,rng.uniform(-.4,.4)); last=born
add(wet,3.4,riser(5.2),.5,0)
# drone grave qui monte
t=T(5.4); f=55*2**(t/5.4*0.5); add(dry,3.2,np.sin(2*np.pi*np.cumsum(f)/SR)*.25*np.minimum(1,t/1.0),1,0)
add(dry,8.6,impact(1.3,True),1,0)
for k,n in enumerate([45,48,52]): add(wet,8.65+k*.03,piano(n,2.5,.8),1,-.2+.2*k)
# déplacement : ondes graves
add(wet,10.1,whoosh(.5),.7,0)
for tt in [10.3,11.4,12.5]: add(dry,tt,kick(),1.0,0); add(dry,tt,impact(.4),1,0)
# enfants : notes aiguës fragiles
add(dry,13.75,impact(.8),1,0)
for k,n in enumerate([76,79,83,79,76,74]): add(wet,13.9+k*.45,piano(n,1.6,.45),1,-.3+.12*k)
# fin
add(wet,16.8,whoosh(.5),.5,0)
for k,n in enumerate([57,60,64,67]): add(wet,17.15+k*.06,piano(n,3.5,.7),1,-.3+.2*k)
add(dry,19.0,impact(.9,True),1,0)
for k,n in enumerate([57,64,69,72]): add(wet,19.1+k*.05,piano(n,3,.6),1,-.3+.2*k)
L=int(2.8*SR); t=np.arange(L)/SR; I=[]
for _ in range(2):
    nz=lp(rng.normal(0,1,L)*np.exp(-t/.7),5000); I.append(nz/np.sqrt(np.sum(nz**2)))
rev=np.stack([signal.fftconvolve(wet[:,c],I[c])[:N_] for c in range(2)],axis=1) if False else np.stack([signal.fftconvolve(wet[:,c],I[c])[:wet.shape[0]] for c in range(2)],axis=1)
mix=(wet*.8+rev*.8+dry)[:int(DUR*SR)]
fo=int(1.5*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5
mix=np.tanh(mix/np.max(np.abs(mix))*1.5)/np.tanh(1.5)*.9
wavfile.write('/home/claude/reel/gaza.wav',SR,(mix*32767).astype(np.int16)); print('ok')
