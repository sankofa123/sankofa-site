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
'congo':dict(iso='180',N=970,K=0,V=9.7e6,leave=False,cnt=CM,
 fr=dict(eb="CONGO · 2025",hook="Une personne chassée<br><em>toutes les 3,2 secondes.</em>",one="1 POINT = 10 000 DÉPLACEMENTS",n1="9,7 M",
  cap1="déplacements forcés par les conflits<br><em>en 2025, un record.</em>",src1="IDMC · GRID 2026 · Afrique",n2="26,6 M",
  cap2="personnes en insécurité<br><em>alimentaire aiguë en janvier 2026.</em>",src2="Commission européenne (ECHO) · fiche RDC",fin="Derrière chaque point,<br><em>10 000 exils.</em>"),
 en=dict(eb="CONGO · 2025",hook="One person driven out<br><em>every 3.2 seconds.</em>",one="1 DOT = 10,000 DISPLACEMENTS",n1="9.7 M",
  cap1="conflict displacements<br><em>in 2025, a record.</em>",src1="IDMC · GRID 2026 · Africa",n2="26.6 M",
  cap2="people facing acute<br><em>food insecurity in January 2026.</em>",src2="European Commission (ECHO) · DRC factsheet",fin="Behind every dot,<br><em>10,000 lives uprooted.</em>")),
'liban':dict(iso='422',N=1000,K=0,V=1e6,leave=False,cnt=CM,
 fr=dict(eb="LIBAN · 2026",hook="Un enfant déplacé<br><em>toutes les 4,5 secondes.</em>",one="1 POINT = 1 000 PERSONNES",n1="> 1 M",
  cap1="personnes déplacées de force,<br><em>presque un cinquième de la population.</em>",src1="Ministère libanais de la Santé publique · juillet 2026",n2="19 000",
  cap2="enfants déplacés par jour<br><em>en mars 2026.</em>",src2="Agences de l'ONU · mars 2026",fin="Derrière chaque point,<br><em>1 000 vies.</em>"),
 en=dict(eb="LEBANON · 2026",hook="A child displaced<br><em>every 4.5 seconds.</em>",one="1 DOT = 1,000 PEOPLE",n1="> 1 M",
  cap1="people forcibly displaced,<br><em>almost one fifth of the population.</em>",src1="Lebanese Ministry of Public Health · July 2026",n2="19,000",
  cap2="children displaced per day<br><em>in March 2026.</em>",src2="UN agencies · March 2026",fin="Behind every dot,<br><em>1,000 lives.</em>")),
'palestine':dict(iso='275',gaza=True,N=737,K=0,V=73651,leave=False,cnt=CK,
 fr=dict(eb="GAZA · DEPUIS OCTOBRE 2023",hook="<span class='rbig'>Palestine.</span><br><em>Chaque point, 100 vies.</em>",one="1 POINT = 100 PERSONNES",n1="73 651",
  cap1="Palestiniens tués à Gaza<br><em>depuis octobre 2023.</em>",src1="Ministère de la Santé de Gaza · 5 septembre 2026",n2="59 %",
  cap2="de la population de Gaza restait<br><em>en crise alimentaire ou pire au printemps 2026.</em>",src2="IPC · Bande de Gaza · 2026",fin="Derrière chaque point,<br><em>100 vies.</em>"),
 en=dict(eb="GAZA · SINCE OCTOBER 2023",hook="<span class='rbig'>Palestine.</span><br><em>Every dot, 100 lives.</em>",one="1 DOT = 100 PEOPLE",n1="73,651",
  cap1="Palestinians killed in Gaza<br><em>since October 2023.</em>",src1="Gaza Ministry of Health · 5 September 2026",n2="59%",
  cap2="of Gaza's population was still<br><em>in food crisis or worse in spring 2026.</em>",src2="IPC · Gaza Strip · 2026",fin="Behind every dot,<br><em>100 lives.</em>")),
'haiti':dict(iso='332',N=980,K=0,V=1.47e6,leave=False,cnt=CM,
 fr=dict(eb="HAÏTI · 2026",hook="1,47 million d'Haïtiens<br><em>chassés de chez eux.</em>",one="1 POINT = 1 500 PERSONNES",n1="1,47 M",
  cap1="déplacés internes<br><em>en juin 2026.</em>",src1="OIM · juin 2026",n2="12 %",
  cap2="de la population du pays,<br><em>sans foyer à cause des violences.</em>",src2="OIM · juin 2026",fin="Derrière chaque point,<br><em>1 500 vies.</em>"),
 en=dict(eb="HAITI · 2026",hook="1.47 million Haitians<br><em>driven from home.</em>",one="1 DOT = 1,500 PEOPLE",n1="1.47 M",
  cap1="internally displaced people<br><em>in June 2026.</em>",src1="IOM · June 2026",n2="12%",
  cap2="of the country's population,<br><em>uprooted by violence.</em>",src2="IOM · June 2026",fin="Behind every dot,<br><em>1,500 lives.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
