import sys
N=int(sys.argv[1]); OUTW=sys.argv[2]
exec(open('/home/claude/reel/top3_sfx.py').read().split('IMP=[')[0].replace('DUR=17.0','DUR=14.5'))
add(dry,0.1,impact(.7),1,0)
for tt in [0.1,0.95]: add(dry,tt,kick(),1.0,0); add(dry,tt+.26,kick(),.55,0)
T0,T1=.3,5.2; last=-1
for i in range(1,N):
    born=T0+(T1-T0)*((i+1)/N)**(1/1.8)
    if born-last>0.035: add(wet,born,tick(1500+int(1500*i/N)),.5+.4*i/N,rng.uniform(-.4,.4)); last=born
add(wet,.6,riser(4.6),.5,0)
t=T(4.9); f=55*2**(t/4.9*0.5); add(dry,.3,np.sin(2*np.pi*np.cumsum(f)/SR)*.25*np.minimum(1,t/1.0),1,0)
add(dry,5.2,impact(1.3,True),1,0)
for k,n in enumerate([45,48,52]): add(wet,5.25+k*.03,piano(n,2.5,.8),1,-.2+.2*k)
add(dry,6.05,impact(.8),1,0)
for k,n in enumerate([76,79,83,79,76,74,72]): add(wet,6.2+k*.5,piano(n,1.6,.45),1,-.3+.1*k)
add(wet,10.0,whoosh(.5),.5,0)
for k,n in enumerate([57,60,64,67]): add(wet,10.35+k*.06,piano(n,3.0,.7),1,-.3+.2*k)
add(dry,11.95,impact(.9,True),1,0)
for k,n in enumerate([57,64,69,72]): add(wet,12.05+k*.05,piano(n,2.4,.6),1,-.3+.2*k)
L=int(2.8*SR); t=np.arange(L)/SR; I=[]
for _ in range(2):
    nz=lp(rng.normal(0,1,L)*np.exp(-t/.7),5000); I.append(nz/np.sqrt(np.sum(nz**2)))
rev=np.stack([signal.fftconvolve(wet[:,c],I[c])[:wet.shape[0]] for c in range(2)],axis=1)
mix=(wet*.8+rev*.8+dry)[:int(DUR*SR)]
fo=int(1.2*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5
mix=np.tanh(mix/np.max(np.abs(mix))*1.5)/np.tanh(1.5)*.9
wavfile.write(OUTW,SR,(mix*32767).astype(np.int16)); print('ok')
