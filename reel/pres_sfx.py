exec(open('/home/claude/reel/top3_sfx.py').read().split('IMP=[')[0].replace('DUR=17.0','DUR=23.0'))
# accroche
add(dry,0.1,impact(1.0),1,0); add(dry,0.55,impact(.5),1,0)
add(wet,1.4,whoosh(.45),.6,0)
# trois cartes chiffres
for t0,big in [(1.85,True),(4.65,True),(7.45,True)]:
    add(dry,t0,impact(1.2,big),1,0)
# compteurs : tics accélérés
for a,z in [(1.95,2.95),(4.75,5.65)]:
    tt=a
    while tt<z: add(wet,tt,tick(2200+int(1200*(tt-a))),.8,rng.uniform(-.2,.2)); tt+=max(.03,.09-(tt-a)*.06)
    add(dry,z,clank(),.6,0)
# battement Congo toutes les 3,24 s
for tt in [5.2]: add(dry,tt,kick(),1.0,0); add(dry,tt+.28,kick(),.6,0)
# basse grave sous les cartes
for t0,t1,n in [(1.85,4.6,29),(4.65,7.4,27),(7.45,10.15,26)]:
    t=T(t1-t0); f=440*2**((n-69)/12); add(dry,t0,np.sin(2*np.pi*f*t)*.3*np.minimum(1,t/.05)*np.minimum(1,(t1-t0-t)/.2).clip(0,1),1,0)
add(wet,9.2,riser(1.0),.4,0)
add(dry,10.25,impact(.8),1,0)
for k,n in enumerate([57,60,64,69]): add(wet,10.3+k*.05,piano(n,2.0,.7),1,-.3+.2*k)
add(wet,11.7,whoosh(.45),.8,.2)
# partie site : pulsation, petits whoosh sur les coupes
b=.5; tt=12.15
while tt<19.4: add(dry,tt,kick(),.5,0); add(dry,tt+.25,hat(),.5,.3); tt+=b
for t0,t1,n in [(12.15,15.95,33),(15.95,19.4,31)]:
    t=T(t1-t0); f=440*2**((n-69)/12); add(dry,t0,np.sin(2*np.pi*f*t)*.2*np.minimum(1,t/.05)*np.minimum(1,(t1-t0-t)/.1).clip(0,1),1,0)
for tc in [14.2,15.95,17.7]: add(wet,tc-.3,whoosh(.35),.5,rng.uniform(-.3,.3))
add(dry,18.55,tick(1200),1.5,0)
for k,n in enumerate([72,76,79]): add(wet,18.6+k*.05,piano(n,1.0,.6),1,-.3+.3*k)
add(wet,18.6,riser(.85),.45,0)
add(dry,19.45,impact(1.1,True),1,0)
for k,n in enumerate([57,64,69,72,76]): add(wet,19.5+k*.04,piano(n,3,.8),1,-.3+.15*k)
L=int(2.4*SR); t=np.arange(L)/SR; I=[]
for _ in range(2):
    nz=lp(rng.normal(0,1,L)*np.exp(-t/.55),5000); I.append(nz/np.sqrt(np.sum(nz**2)))
rev=np.stack([signal.fftconvolve(wet[:,c],I[c])[:N] for c in range(2)],axis=1)
mix=(wet*.8+rev*.7+dry)[:int(DUR*SR)]
fo=int(1.5*SR); mix[-fo:]*=np.linspace(1,0,fo)[:,None]**1.5
mix=np.tanh(mix/np.max(np.abs(mix))*1.6)/np.tanh(1.6)*.9
wavfile.write('/home/claude/reel/pres.wav',SR,(mix*32767).astype(np.int16)); print('ok')
