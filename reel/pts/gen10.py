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
'burkina':dict(iso='854',N=824,K=0,V=2.06e6,leave=False,cnt=CB,
 fr=dict(eb="BURKINA FASO · DÉPLACÉS",hook="2 millions de déplacés.<br><em>Puis on a arrêté de compter.</em>",one="1 POINT = 2 500 PERSONNES",n1="2,06 M",
  cap1="déplacés internes au dernier<br><em>recensement officiel, mars 2023.</em>",src1="HCR · Burkina Faso · mise à jour avril-juin 2025",n2="≈ 10 000",
  cap2="écoles fermées par les violences au Sahel,<br><em>plus de la moitié au Burkina Faso.</em>",src2="OCHA · Sahel · juin 2025",fin="Depuis 2023,<br><em>plus personne ne compte.</em>"),
 en=dict(eb="BURKINA FASO · DISPLACED",hook="2 million displaced.<br><em>Then they stopped counting.</em>",one="1 DOT = 2,500 PEOPLE",n1="2.06 M",
  cap1="internally displaced people at the last<br><em>official count, March 2023.</em>",src1="UNHCR · Burkina Faso · April–June 2025 update",n2="≈ 10,000",
  cap2="schools closed by violence in the Sahel,<br><em>more than half in Burkina Faso.</em>",src2="OCHA · Sahel · June 2025",fin="Since 2023,<br><em>no one has counted.</em>")),
'afghanistan':dict(iso='004',N=580,K=0,V=2.9e6,leave=False,cnt=CM,
 fr=dict(eb="AFGHANISTAN · 2025",hook="2,9 millions de retours.<br><em>Souvent forcés.</em>",one="1 POINT = 5 000 PERSONNES",n1="≈ 2,9 M",
  cap1="Afghans revenus au pays,<br><em>souvent de force.</em>",src1="HCR · Global Trends 2026",n2="3,7 M",
  cap2="réfugiés afghans<br><em>encore à l'étranger fin 2025.</em>",src2="HCR · Global Trends 2026",fin="Derrière chaque point,<br><em>5 000 vies.</em>"),
 en=dict(eb="AFGHANISTAN · 2025",hook="2.9 million returns.<br><em>Often forced.</em>",one="1 DOT = 5,000 PEOPLE",n1="≈ 2.9 M",
  cap1="Afghans who returned home,<br><em>often by force.</em>",src1="UNHCR · Global Trends 2026",n2="3.7 M",
  cap2="Afghan refugees<br><em>still abroad at the end of 2025.</em>",src2="UNHCR · Global Trends 2026",fin="Behind every dot,<br><em>5,000 lives.</em>")),
'soudan':dict(iso='729',N=910,K=0,V=9.1e6,leave=False,cnt=CM,
 fr=dict(eb="SOUDAN · 2025-2026",hook="Soudan.<br><em>L'ONU parle de génocide.</em>",one="1 POINT = 10 000 PERSONNES",n1="9,1 M",
  cap1="déplacés dans leur propre pays,<br><em>la plus grande crise au monde.</em>",src1="HCR · Global Trends 2026",n2="6 000",
  cap2="tués en trois jours à El-Fasher,<br><em>une vie toutes les 43 secondes.</em>",src2="Haut-Commissariat de l'ONU aux droits de l'homme · février 2026",fin="Génocide à El-Fasher :<br><em>Mission de l'ONU, juillet 2026.</em>"),
 en=dict(eb="SUDAN · 2025-2026",hook="Sudan.<br><em>The UN calls it genocide.</em>",one="1 DOT = 10,000 PEOPLE",n1="9.1 M",
  cap1="displaced inside their own country,<br><em>the largest crisis in the world.</em>",src1="UNHCR · Global Trends 2026",n2="6,000",
  cap2="killed in three days in El-Fasher,<br><em>one life every 43 seconds.</em>",src2="UN Human Rights Office · February 2026",fin="Genocide in El-Fasher:<br><em>UN Fact-Finding Mission, July 2026.</em>")),
'congo':dict(iso='180',N=1029,K=0,V=4114,leave=False,cnt=CK,
 fr=dict(eb="RD CONGO · ENFANTS · 2025",hook="Congo.<br><em>Enfants en pleine guerre.</em>",one="1 POINT = 4 VIOLATIONS",n1="4 114",
  cap1="violations graves contre des enfants<br><em>vérifiées par l'ONU en 2025.</em>",src1="ONU · Enfants et conflits armés 2026",n2="2e",
  cap2="chiffre le plus élevé<br><em>au monde.</em>",src2="ONU · Enfants et conflits armés 2026 · pays les plus touchés",fin="Derrière chaque point,<br><em>des enfants.</em>"),
 en=dict(eb="DR CONGO · CHILDREN · 2025",hook="Congo.<br><em>Children caught in the war.</em>",one="1 DOT = 4 VIOLATIONS",n1="4,114",
  cap1="grave violations against children<br><em>verified by the UN in 2025.</em>",src1="UN · Children and Armed Conflict 2026",n2="2nd",
  cap2="highest figure<br><em>in the world.</em>",src2="UN · Children and Armed Conflict 2026 · most affected countries",fin="Behind every dot,<br><em>children.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
