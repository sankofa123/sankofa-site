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
V={
'thailande':dict(iso='764',N=1173,K=284,V=586500,leave=False,cnt=CK,
 fr=dict(eb="THAÏLANDE · APATRIDES",hook="Nés en Thaïlande.<br><em>Citoyens de nulle part.</em>",one="1 POINT = 500 PERSONNES",n1="586 500",
  cap1="personnes apatrides<br><em>fin 2023.</em>",src1="HCR · Global Trends · apatridie fin 2023",n2="142 000",
  cap2="enfants apatrides à qui la nationalité<br><em>a enfin été ouverte en 2024.</em>",src2="Décision du 29 octobre 2024 · fiche Thaïlande sur sankofa-atlas.org",fin="Derrière chaque point,<br><em>500 vies.</em>"),
 en=dict(eb="THAILAND · STATELESS",hook="Born in Thailand.<br><em>Citizens of nowhere.</em>",one="1 DOT = 500 PEOPLE",n1="586,500",
  cap1="stateless people<br><em>at the end of 2023.</em>",src1="UNHCR · Global Trends · statelessness, end 2023",n2="142,000",
  cap2="stateless children finally offered<br><em>citizenship in 2024.</em>",src2="Decision of 29 October 2024 · Thailand file on sankofa-atlas.org",fin="Behind every dot,<br><em>500 lives.</em>")),
'rohingyas':dict(iso='050',N=972,K=700,V=971900,leave=False,cnt=CK,
 fr=dict(eb="ROHINGYAS · BANGLADESH",hook="Le plus grand peuple<br><em>apatride du monde.</em>",one="1 POINT = 1 000 PERSONNES",n1="971 900",
  cap1="Rohingyas apatrides installés<br><em>au Bangladesh fin 2023.</em>",src1="HCR · Global Trends · apatridie fin 2023",n2="> 700 000",
  cap2="ont fui la Birmanie en quelques mois,<br><em>en 2017.</em>",src2="Fiche Bangladesh sur sankofa-atlas.org",fin="Derrière chaque point,<br><em>1 000 vies.</em>"),
 en=dict(eb="ROHINGYA · BANGLADESH",hook="The largest stateless<br><em>people in the world.</em>",one="1 DOT = 1,000 PEOPLE",n1="971,900",
  cap1="stateless Rohingya living<br><em>in Bangladesh at the end of 2023.</em>",src1="UNHCR · Global Trends · statelessness, end 2023",n2="> 700,000",
  cap2="fled Myanmar within a few months,<br><em>in 2017.</em>",src2="Bangladesh file on sankofa-atlas.org",fin="Behind every dot,<br><em>1,000 lives.</em>")),
'ouighours':dict(iso='156',N=1000,K=0,V=1e6,leave=False,cnt=CM,
 fr=dict(eb="OUÏGHOURS · XINJIANG, CHINE",hook="Un million de Ouïghours<br><em>passés par des camps.</em>",one="1 POINT = 1 000 PERSONNES",n1="≈ 1 M",
  cap1="Ouïghours détenus arbitrairement<br><em>dans des camps dits d'« éducation politique ».</em>",src1="Human Rights Watch · 27 août 2026",n2="13,75 M",
  cap2="« transferts de main-d'œuvre » prévus<br><em>par le plan du Xinjiang 2021-2025.</em>",src2="Experts de l'ONU · fiche Ouïghours sur sankofa-atlas.org",fin="Derrière chaque point,<br><em>1 000 vies.</em>"),
 en=dict(eb="UYGHURS · XINJIANG, CHINA",hook="One million Uyghurs<br><em>sent through camps.</em>",one="1 DOT = 1,000 PEOPLE",n1="≈ 1 M",
  cap1="Uyghurs arbitrarily detained<br><em>in so-called \u201cpolitical education\u201d camps.</em>",src1="Human Rights Watch · 27 August 2026",n2="13.75 M",
  cap2="\u201clabour transfers\u201d planned<br><em>in Xinjiang's 2021-2025 plan.</em>",src2="UN experts · Uyghurs file on sankofa-atlas.org",fin="Behind every dot,<br><em>1,000 lives.</em>")),
'ethiopie':dict(iso='231',N=1010,K=0,V=1.01e6,leave=False,cnt=CM,
 fr=dict(eb="ÉTHIOPIE · MAI 2026",hook="Ils fuient vers un pays<br><em>qui fuit lui aussi.</em>",one="1 POINT = 1 000 PERSONNES",n1="1,01 M",
  cap1="réfugiés venus du Soudan du Sud,<br><em>de Somalie, d'Érythrée et du Soudan.</em>",src1="HCR · Éthiopie · 31 mai 2026",n2="1,92 M",
  cap2="Éthiopiens déplacés<br><em>dans leur propre pays.</em>",src2="HCR · Éthiopie · 31 mai 2026",fin="Derrière chaque point,<br><em>1 000 vies.</em>"),
 en=dict(eb="ETHIOPIA · MAY 2026",hook="They flee to a country<br><em>that is fleeing too.</em>",one="1 DOT = 1,000 PEOPLE",n1="1.01 M",
  cap1="refugees hosted, mostly from<br><em>South Sudan, Somalia, Eritrea and Sudan.</em>",src1="UNHCR · Ethiopia · 31 May 2026",n2="1.92 M",
  cap2="Ethiopians displaced<br><em>inside their own country.</em>",src2="UNHCR · Ethiopia · 31 May 2026",fin="Behind every dot,<br><em>1,000 lives.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
