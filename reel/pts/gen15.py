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
# Somalie : frontières reconnues par l'ONU (le Somaliland est un tracé séparé, sans identifiant, dans le fond de carte)
tpl=tpl.replace("if(CFG.gaza&&","if(CFG.iso==='706'){F={type:'Feature',properties:{},geometry:topojson.merge(SRC_TOPO,SRC_TOPO.objects.countries.geometries.filter(g=>g.id==='706'||(g.properties&&g.properties.name==='Somaliland')))};}\nif(CFG.gaza&&",1)
assert "topojson.merge" in tpl
V={
'colombie':dict(iso='170',N=720,K=0,V=7.2e6,leave=False,cnt=CM,
 fr=dict(eb="COLOMBIE · FIN 2025",hook="Un accord de paix.<br><em>7,2 millions de déplacés.</em>",one="1 POINT = 10 000 PERSONNES",n1="7,2 M",
  cap1="déplacés internes en Colombie,<br><em>le record des Amériques.</em>",src1="HCR · Global Trends 2026",n2="46 %",
  cap2="des déplacés internes du monde sont dans<br><em>cinq pays, dont la Colombie.</em>",src2="HCR · Global Trends 2026 · fin 2025",fin="Derrière chaque point,<br><em>10 000 vies.</em>"),
 en=dict(eb="COLOMBIA · END OF 2025",hook="A peace deal.<br><em>7.2 million displaced.</em>",one="1 DOT = 10,000 PEOPLE",n1="7.2 M",
  cap1="people displaced inside Colombia,<br><em>the most in the Americas.</em>",src1="UNHCR · Global Trends 2026",n2="46%",
  cap2="of the world's internally displaced are in<br><em>five countries, including Colombia.</em>",src2="UNHCR · Global Trends 2026 · end of 2025",fin="Behind every dot,<br><em>10,000 lives.</em>")),
'cote-d-ivoire':dict(iso='384',N=931,K=0,V=931000,leave=False,cnt=CK,
 fr=dict(eb="CÔTE D'IVOIRE · APATRIDES",hook="Pas de papiers.<br><em>Pas de pays.</em>",one="1 POINT = 1 000 PERSONNES",n1="931 000",
  cap1="personnes apatrides en Côte d'Ivoire<br><em>fin 2023.</em>",src1="HCR · Global Trends · apatridie fin 2023",n2="2020",
  cap2="une des premières procédures d'Afrique<br><em>pour reconnaître les apatrides.</em>",src2="fiche Côte d'Ivoire sur sankofa-atlas.org",fin="Derrière chaque point,<br><em>1 000 vies.</em>"),
 en=dict(eb="CÔTE D'IVOIRE · STATELESS",hook="No papers.<br><em>No country.</em>",one="1 DOT = 1,000 PEOPLE",n1="931,000",
  cap1="stateless people in Côte d'Ivoire<br><em>at the end of 2023.</em>",src1="UNHCR · Global Trends · statelessness, end 2023",n2="2020",
  cap2="the country creates one of Africa's first<br><em>procedures to recognise them.</em>",src2="Côte d'Ivoire file on sankofa-atlas.org",fin="Behind every dot,<br><em>1,000 lives.</em>")),
'liban':dict(iso='422',N=950,K=0,V=19000,leave=False,cnt=CK,
 fr=dict(eb="LIBAN · MARS 2026",hook="Liban, enfants en fuite.<br><em>19 000 par jour.</em>",one="1 POINT = 20 ENFANTS",n1="19 000",
  cap1="enfants déplacés par jour en mars 2026.<br><em>Un toutes les 4,5 secondes.</em>",src1="Agences de l'ONU · mars 2026",n2="> 1 M",
  cap2="personnes déplacées de force,<br><em>presque un cinquième de la population.</em>",src2="Ministère libanais de la Santé publique · juillet 2026",fin="Derrière chaque point,<br><em>20 enfances.</em>"),
 en=dict(eb="LEBANON · MARCH 2026",hook="Lebanon, children fleeing.<br><em>19,000 a day.</em>",one="1 DOT = 20 CHILDREN",n1="19,000",
  cap1="children displaced a day in March 2026.<br><em>One every 4.5 seconds.</em>",src1="UN agencies · March 2026",n2="> 1 M",
  cap2="people forcibly displaced,<br><em>almost one fifth of the population.</em>",src2="Lebanese Ministry of Public Health · July 2026",fin="Behind every dot,<br><em>20 childhoods.</em>")),
'haiti':dict(iso='332',N=980,K=0,V=1.47e6,leave=False,cnt=CB,
 fr=dict(eb="HAÏTI · JUIN 2026",hook="Haïti a vaincu l'esclavage.<br><em>Aujourd'hui, son peuple fuit.</em>",one="1 POINT = 1 500 PERSONNES",n1="1,47 M",
  cap1="déplacés internes en juin 2026,<br><em>12 % de la population.</em>",src1="OIM · juin 2026",n2="32 s",
  cap2="En 2025, un déplacement forcé<br><em>toutes les 32 secondes en moyenne.</em>",src2="IDMC · GRID 2026 · Amériques",fin="Derrière chaque point,<br><em>1 500 vies.</em>"),
 en=dict(eb="HAITI · JUNE 2026",hook="Haiti defeated slavery.<br><em>Today, its people flee.</em>",one="1 DOT = 1,500 PEOPLE",n1="1.47 M",
  cap1="internally displaced in June 2026,<br><em>12% of the population.</em>",src1="IOM · June 2026",n2="32 s",
  cap2="In 2025, one forced displacement<br><em>every 32 seconds on average.</em>",src2="IDMC · GRID 2026 · Americas",fin="Behind every dot,<br><em>1,500 lives.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
