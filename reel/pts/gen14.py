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
'soudan-du-sud':dict(iso='728',N=780,K=0,V=7.8e6,leave=False,cnt=CM,
 fr=dict(eb="SOUDAN DU SUD · AVRIL-JUILLET 2026",hook="Soudan du Sud.<br><em>7,8 millions face à la faim.</em>",one="1 POINT = 10 000 PERSONNES",n1="7,8 M",
  cap1="personnes en insécurité<br><em>alimentaire sévère.</em>",src1="IPC · Soudan du Sud · avril 2026",n2="2,2 M",
  cap2="d'enfants<br><em>malnutris.</em>",src2="IPC · Soudan du Sud · avril 2026",fin="Derrière chaque point,<br><em>10 000 vies.</em>"),
 en=dict(eb="SOUTH SUDAN · APRIL-JULY 2026",hook="South Sudan.<br><em>7.8 million facing hunger.</em>",one="1 DOT = 10,000 PEOPLE",n1="7.8 M",
  cap1="people in severe<br><em>food insecurity.</em>",src1="IPC · South Sudan · April 2026",n2="2.2 M",
  cap2="malnourished<br><em>children.</em>",src2="IPC · South Sudan · April 2026",fin="Behind every dot,<br><em>10,000 lives.</em>")),
'somalie':dict(iso='706',N=1100,K=0,V=3.3e6,leave=False,cnt=CM,
 fr=dict(eb="SOMALIE · 2026",hook="Trente ans de guerre.<br><em>3,3 millions de déplacés.</em>",one="1 POINT = 3 000 PERSONNES",n1="3,3 M",
  cap1="déplacés à l'intérieur<br><em>de la Somalie.</em>",src1="Conseil norvégien pour les réfugiés (NRC) · 2026",n2="2 195",
  cap2="violations graves contre des enfants<br><em>vérifiées par l'ONU en 2025.</em>",src2="ONU · Enfants et conflits armés 2026",fin="Derrière chaque point,<br><em>3 000 vies.</em>"),
 en=dict(eb="SOMALIA · 2026",hook="Thirty years of war.<br><em>3.3 million displaced.</em>",one="1 DOT = 3,000 PEOPLE",n1="3.3 M",
  cap1="people displaced<br><em>inside Somalia.</em>",src1="Norwegian Refugee Council (NRC) · 2026",n2="2,195",
  cap2="grave violations against children<br><em>verified by the UN in 2025.</em>",src2="UN · Children and Armed Conflict 2026",fin="Behind every dot,<br><em>3,000 lives.</em>")),
'ouighours':dict(iso='156',N=1000,K=0,V=1e6,leave=False,cnt=CM,
 fr=dict(eb="OUÏGHOURS · XINJIANG, CHINE",hook="Un million de Ouïghours.<br><em>Détenus arbitrairement.</em>",one="1 POINT = 1 000 PERSONNES",n1="≈ 1 M",
  cap1="Ouïghours détenus dans des camps dits<br><em>d'« éducation politique ».</em>",src1="Human Rights Watch · 27 août 2026",n2="2022",
  cap2="l'ONU évoque de possibles<br><em>crimes contre l'humanité.</em>",src2="ONU droits de l'homme · août 2022 · rejeté par Pékin",fin="Derrière chaque point,<br><em>1 000 vies.</em>"),
 en=dict(eb="UYGHURS · XINJIANG, CHINA",hook="One million Uyghurs.<br><em>Arbitrarily detained.</em>",one="1 DOT = 1,000 PEOPLE",n1="≈ 1 M",
  cap1="Uyghurs detained in so-called<br><em>“political education” camps.</em>",src1="Human Rights Watch · 27 August 2026",n2="2022",
  cap2="the UN points to possible<br><em>crimes against humanity.</em>",src2="UN Human Rights · August 2022 · rejected by Beijing",fin="Behind every dot,<br><em>1,000 lives.</em>")),
'congo':dict(iso='180',N=970,K=0,V=9.7e6,leave=False,cnt=CM,
 fr=dict(eb="CONGO (RDC) · 2025",hook="Congo.<br><em>Fuir, encore et encore.</em>",one="1 POINT = 10 000 DÉPLACEMENTS",n1="9,7 M",
  cap1="déplacements forcés par les conflits<br><em>en 2025, un record.</em>",src1="IDMC · GRID 2026 · Afrique",n2="14,9 M",
  cap2="personnes ont besoin d'aide en 2026.<br><em>La réponse n'en vise que 7,3 millions.</em>",src2="OCHA · plan de réponse humanitaire RDC 2026",fin="Un départ forcé<br><em>toutes les 3,2 secondes.</em>"),
 en=dict(eb="CONGO (DRC) · 2025",hook="Congo.<br><em>Fleeing, again and again.</em>",one="1 DOT = 10,000 DISPLACEMENTS",n1="9.7 M",
  cap1="forced displacements by conflict<br><em>in 2025, a record.</em>",src1="IDMC · GRID 2026 · Africa",n2="14.9 M",
  cap2="people need aid in 2026.<br><em>The response targets only 7.3 million.</em>",src2="OCHA · DRC humanitarian response plan 2026",fin="One forced flight<br><em>every 3.2 seconds.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
