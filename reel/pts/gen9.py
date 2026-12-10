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
'mali':dict(iso='466',N=830,K=0,V=415000,leave=False,cnt=CK,
 fr=dict(eb="MALI · 2026",hook="Chassés de chez eux.<br><em>Et pourtant, ils accueillent.</em>",one="1 POINT = 500 PERSONNES",n1="415 000",
  cap1="déplacés internes au Mali<br><em>au premier trimestre 2026.</em>",src1="UNICEF · premier trimestre 2026",n2="≈ 280 000",
  cap2="réfugiés accueillis<br><em>par le Mali en même temps.</em>",src2="UNICEF · premier trimestre 2026",fin="Derrière chaque point,<br><em>500 vies.</em>"),
 en=dict(eb="MALI · 2026",hook="Driven from home.<br><em>And still taking others in.</em>",one="1 DOT = 500 PEOPLE",n1="415,000",
  cap1="internally displaced people in Mali<br><em>in the first quarter of 2026.</em>",src1="UNICEF · first quarter of 2026",n2="≈ 280,000",
  cap2="refugees hosted<br><em>by Mali at the same time.</em>",src2="UNICEF · first quarter of 2026",fin="Behind every dot,<br><em>500 lives.</em>")),
'syrie':dict(iso='760',N=900,K=0,V=9e6,leave=False,cnt=CM,
 fr=dict(eb="SYRIE · 2026",hook="Plus de 9 millions de Syriens<br><em>face à la faim.</em>",one="1 POINT = 10 000 PERSONNES",n1="> 9 M",
  cap1="personnes en insécurité<br><em>alimentaire aiguë.</em>",src1="UNFPA · fiche Syrie · février 2026",n2="16,5 M",
  cap2="personnes ont besoin<br><em>d'aide humanitaire en 2026.</em>",src2="HCR · mise à jour opérationnelle Syrie · janvier 2026",fin="Derrière chaque point,<br><em>10 000 vies.</em>"),
 en=dict(eb="SYRIA · 2026",hook="Over 9 million Syrians<br><em>facing hunger.</em>",one="1 DOT = 10,000 PEOPLE",n1="> 9 M",
  cap1="people facing acute<br><em>food insecurity.</em>",src1="UNFPA · Syria fact sheet · February 2026",n2="16.5 M",
  cap2="people need<br><em>humanitarian aid in 2026.</em>",src2="UNHCR · Syria operational update · January 2026",fin="Behind every dot,<br><em>10,000 lives.</em>")),
'liban':dict(iso='422',N=400,K=0,V=4000,leave=False,cnt=CK,
 fr=dict(eb="LIBAN · DEPUIS LE 2 MARS 2026",hook="Liban.<br><em>Plus de 4 000 morts.</em>",one="1 POINT = 10 PERSONNES",n1="> 4 000",
  cap1="morts depuis la reprise des combats<br><em>le 2 mars 2026.</em>",src1="Ministère libanais de la Santé publique · juillet 2026",n2="> 1 M",
  cap2="personnes déplacées de force,<br><em>presque un cinquième de la population.</em>",src2="Ministère libanais de la Santé publique · juillet 2026",fin="Derrière chaque point,<br><em>10 vies.</em>"),
 en=dict(eb="LEBANON · SINCE 2 MARCH 2026",hook="Lebanon.<br><em>Over 4,000 dead.</em>",one="1 DOT = 10 PEOPLE",n1="> 4,000",
  cap1="killed since fighting resumed<br><em>on 2 March 2026.</em>",src1="Lebanese Ministry of Public Health · July 2026",n2="> 1 M",
  cap2="people forcibly displaced,<br><em>almost one fifth of the population.</em>",src2="Lebanese Ministry of Public Health · July 2026",fin="Behind every dot,<br><em>10 lives.</em>")),
'nigeria':dict(iso='566',N=1280,K=0,V=2560,leave=False,cnt=CK,
 fr=dict(eb="NIGERIA · ENFANTS · 2025",hook="Nigeria.<br><em>Enfants en danger.</em>",one="1 POINT = 2 VIOLATIONS",n1="2 560",
  cap1="violations graves contre des enfants<br><em>vérifiées par l'ONU en 2025.</em>",src1="ONU · Enfants et conflits armés 2026",n2="3e",
  cap2="chiffre le plus élevé<br><em>au monde.</em>",src2="ONU · Enfants et conflits armés 2026 · pays les plus touchés",fin="Derrière chaque point,<br><em>des enfants.</em>"),
 en=dict(eb="NIGERIA · CHILDREN · 2025",hook="Nigeria.<br><em>Children in danger.</em>",one="1 DOT = 2 VIOLATIONS",n1="2,560",
  cap1="grave violations against children<br><em>verified by the UN in 2025.</em>",src1="UN · Children and Armed Conflict 2026",n2="3rd",
  cap2="highest figure<br><em>in the world.</em>",src2="UN · Children and Armed Conflict 2026 · most affected countries",fin="Behind every dot,<br><em>children.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
