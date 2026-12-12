import json
D='/home/claude/reel/ad/'
tpl=open(D+'pts_tpl.html').read().replace('#rhook{top:200px;font:400 104px','#rhook{top:200px;font:400 92px')
tpl=tpl.replace("const F=feats.find(f=>String(f.id).padStart(3,'0')===CFG.iso);","let F=feats.find(f=>String(f.id).padStart(3,'0')===CFG.iso);\nif(CFG.gaza&&F.geometry.type==='MultiPolygon'){const P=F.geometry.coordinates.slice().sort((a,b)=>d3.min(a[0],c=>c[0])-d3.min(b[0],c=>c[0]))[0];F={type:'Feature',properties:{},geometry:{type:'Polygon',coordinates:P}};}")
assert 'CFG.gaza' in tpl
tpl=tpl.replace('</style>','#rhook .rbig{font-size:1.6em;font-style:normal;color:#F2F3EF}\n</style>')
FR=dict(tag="Comprendre les peuples qu'on oublie.",ft="GRATUIT · SANS PUB · 42 PAYS")
EN=dict(tag="Understand the peoples the world forgets.",ft="FREE · NO ADS · 42 COUNTRIES")
CM={'fr':'v=>(v/1e6).toFixed(1).replace(".",",")+" M"','en':'v=>(v/1e6).toFixed(1)+" M"'}
CK={'fr':'v=>Math.round(v).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g," ")','en':'v=>Math.round(v).toLocaleString("en-US")'}
CB={'fr':'v=>(v/1e6).toFixed(2).replace(".",",")+" M"','en':'v=>(v/1e6).toFixed(2)+" M"'}
V={
'cameroun':dict(iso='120',N=987,K=0,V=493402,leave=False,cnt=CK,
 fr=dict(eb="CAMEROUN · RÉGIONS ANGLOPHONES",hook="Une guerre<br><em>dont personne ne parle.</em>",one="1 POINT = 500 PERSONNES",n1="493 402",
  cap1="déplacés internes dans le Nord-Ouest<br><em>et le Sud-Ouest.</em>",src1="OCHA et HCR · Cameroun · 31 juillet 2026",n2="80 %",
  cap2="des écoles des régions anglophones<br><em>ont fermé à cause du conflit.</em>",src2="RFI · rentrée scolaire · septembre 2026",fin="Derrière chaque point,<br><em>500 vies.</em>"),
 en=dict(eb="CAMEROON · ANGLOPHONE REGIONS",hook="A war<br><em>no one talks about.</em>",one="1 DOT = 500 PEOPLE",n1="493,402",
  cap1="internally displaced people<br><em>in the North-West and South-West.</em>",src1="OCHA and UNHCR · Cameroon · 31 July 2026",n2="80%",
  cap2="of schools in the anglophone regions<br><em>have closed because of the conflict.</em>",src2="RFI · school year · September 2026",fin="Behind every dot,<br><em>500 lives.</em>")),
'ouighours':dict(iso='156',N=1000,K=0,V=1e6,leave=False,cnt=CM,
 fr=dict(eb="OUÏGHOURS · XINJIANG, CHINE",hook="Un million de détenus.<br><em>Le monde regarde ailleurs.</em>",one="1 POINT = 1 000 PERSONNES",n1="≈ 1 M",
  cap1="Ouïghours détenus arbitrairement<br><em>dans des camps dits d'« éducation politique ».</em>",src1="Human Rights Watch · 27 août 2026",n2="13,75 M",
  cap2="« transferts de main-d'œuvre » prévus<br><em>par le plan du Xinjiang 2021-2025.</em>",src2="Experts de l'ONU · fiche Ouïghours sur sankofa-atlas.org",fin="Derrière chaque point,<br><em>1 000 vies.</em>"),
 en=dict(eb="UYGHURS · XINJIANG, CHINA",hook="One million detained.<br><em>The world looks away.</em>",one="1 DOT = 1,000 PEOPLE",n1="≈ 1 M",
  cap1="Uyghurs arbitrarily detained<br><em>in so-called “political education” camps.</em>",src1="Human Rights Watch · 27 August 2026",n2="13.75 M",
  cap2="“labour transfers” planned<br><em>in Xinjiang's 2021-2025 plan.</em>",src2="UN experts · Uyghurs file on sankofa-atlas.org",fin="Behind every dot,<br><em>1,000 lives.</em>")),
'palestine':dict(iso='275',gaza=True,N=737,K=0,V=73651,leave=False,cnt=CK,
 fr=dict(eb="GAZA · DEPUIS OCTOBRE 2023",hook="<span class='rbig'>Palestine.</span><br><em>Un point, 100 vies.</em>",one="1 POINT = 100 PERSONNES",n1="73 651",
  cap1="Palestiniens tués à Gaza<br><em>depuis octobre 2023.</em>",src1="Ministère de la Santé de Gaza · 5 septembre 2026",n2="2,76 M",
  cap2="déplacements forcés en Palestine,<br><em>un toutes les 11 s en 2025.</em>",src2="IDMC · GRID 2026 · Palestine",fin="Derrière chaque point,<br><em>100 vies.</em>"),
 en=dict(eb="GAZA · SINCE OCTOBER 2023",hook="<span class='rbig'>Palestine.</span><br><em>One dot, 100 lives.</em>",one="1 DOT = 100 PEOPLE",n1="73,651",
  cap1="Palestinians killed in Gaza<br><em>since October 2023.</em>",src1="Gaza Ministry of Health · 5 September 2026",n2="2.76 M",
  cap2="forced displacements in Palestine in 2025,<br><em>one every 11 seconds.</em>",src2="IDMC · GRID 2026 · Palestine",fin="Behind every dot,<br><em>100 lives.</em>")),
'ethiopie':dict(iso='231',N=960,K=0,V=1.92e6,leave=False,cnt=CB,
 fr=dict(eb="ÉTHIOPIE · MAI 2026",hook="Déplacés chez eux.<br><em>Refuge pour les autres.</em>",one="1 POINT = 2 000 PERSONNES",n1="1,92 M",
  cap1="Éthiopiens déplacés<br><em>dans leur propre pays.</em>",src1="HCR · Éthiopie · 31 mai 2026",n2="1,01 M",
  cap2="réfugiés accueillis,<br><em>venus des pays voisins.</em>",src2="HCR · Éthiopie · 31 mai 2026",fin="Derrière chaque point,<br><em>2 000 vies.</em>"),
 en=dict(eb="ETHIOPIA · MAY 2026",hook="Displaced at home.<br><em>A refuge for others.</em>",one="1 DOT = 2,000 PEOPLE",n1="1.92 M",
  cap1="Ethiopians displaced<br><em>inside their own country.</em>",src1="UNHCR · Ethiopia · 31 May 2026",n2="1.01 M",
  cap2="refugees hosted,<br><em>mostly from neighbouring countries.</em>",src2="UNHCR · Ethiopia · 31 May 2026",fin="Behind every dot,<br><em>2,000 lives.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
