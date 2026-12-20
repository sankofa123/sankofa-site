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
# Ukraine : frontières reconnues par l'ONU (le fond de carte rattache la Crimée à la Russie : son polygone est fusionné avec l'Ukraine)
tpl=tpl.replace("if(CFG.gaza&&","if(CFG.iso==='804'){const gs=SRC_TOPO.objects.countries.geometries,ru=gs.find(g=>g.id==='643');const cr=ru.arcs.filter(a=>d3.geoContains(topojson.feature(SRC_TOPO,{type:'Polygon',arcs:a}),[34.1,45.2])).map(a=>({type:'Polygon',arcs:a}));F={type:'Feature',properties:{},geometry:topojson.merge(SRC_TOPO,gs.filter(g=>g.id==='804').concat(cr))};}\nif(CFG.gaza&&",1)
assert "'804'" in tpl
V={
'mauritanie':dict(iso='478',N=1000,K=32,V=1000,leave=False,cnt=CK,
 fr=dict(eb="MAURITANIE · ESCLAVAGE MODERNE",hook="Aboli en 1981.<br><em>Toujours là.</em>",one="1 POINT = 1 HABITANT SUR 1 000",n1="1 000",
  cap1="Imagine 1 000 habitants<br><em>de Mauritanie.</em>",src1="Échelle : 1 000 points pour 1 000 habitants",n2="32",
  cap2="vivent en esclavage moderne,<br><em>l'un des taux les plus élevés d'Afrique.</em>",src2="Walk Free · Global Slavery Index 2023",fin="Le dernier pays<br><em>à abolir l'esclavage.</em>"),
 en=dict(eb="MAURITANIA · MODERN SLAVERY",hook="Abolished in 1981.<br><em>Still here.</em>",one="1 DOT = 1 PERSON IN 1,000",n1="1,000",
  cap1="Imagine 1,000 people<br><em>in Mauritania.</em>",src1="Scale: 1,000 dots for 1,000 people",n2="32",
  cap2="live in modern slavery,<br><em>one of the highest rates in Africa.</em>",src2="Walk Free · Global Slavery Index 2023",fin="The last country<br><em>to abolish slavery.</em>")),
'palestine':dict(iso='275',N=600,K=0,V=6e6,leave=False,cnt=CM,
 fr=dict(eb="PALESTINE · RÉFUGIÉS",hook="<span class='rbig'>Palestine.</span><br><em>6 millions de réfugiés.</em>",one="1 POINT = 10 000 PERSONNES",n1="6 M",
  cap1="réfugiés palestiniens<br><em>sous mandat de l'UNRWA.</em>",src1="HCR · chiffres clés au 31 décembre 2025",n2="73 651",
  cap2="Palestiniens tués à Gaza<br><em>depuis octobre 2023.</em>",src2="Ministère de la Santé de Gaza · 5 septembre 2026",fin="Derrière chaque point,<br><em>10 000 vies.</em>"),
 en=dict(eb="PALESTINE · REFUGEES",hook="<span class='rbig'>Palestine.</span><br><em>6 million refugees.</em>",one="1 DOT = 10,000 PEOPLE",n1="6 M",
  cap1="Palestine refugees<br><em>under UNRWA's mandate.</em>",src1="UNHCR · key figures as of 31 December 2025",n2="73,651",
  cap2="Palestinians killed in Gaza<br><em>since October 2023.</em>",src2="Gaza Ministry of Health · 5 September 2026",fin="Behind every dot,<br><em>10,000 lives.</em>")),
'erythree':dict(iso='232',N=1000,K=90,V=1000,leave=False,cnt=CK,
 fr=dict(eb="ÉRYTHRÉE · ESCLAVAGE MODERNE",hook="Érythrée.<br><em>Près d'un sur dix esclave.</em>",one="1 POINT = 1 HABITANT SUR 1 000",n1="1 000",
  cap1="Imagine 1 000 habitants<br><em>d'Érythrée.</em>",src1="Échelle : 1 000 points pour 1 000 habitants",n2="90",
  cap2="vivent en esclavage moderne,<br><em>le 2e taux le plus élevé au monde.</em>",src2="Walk Free · Global Slavery Index 2023 · estimation 2021",fin="Un service national<br><em>sans fin.</em>"),
 en=dict(eb="ERITREA · MODERN SLAVERY",hook="Eritrea.<br><em>Almost one in ten enslaved.</em>",one="1 DOT = 1 PERSON IN 1,000",n1="1,000",
  cap1="Imagine 1,000 people<br><em>in Eritrea.</em>",src1="Scale: 1,000 dots for 1,000 people",n2="90",
  cap2="live in modern slavery,<br><em>the 2nd highest rate in the world.</em>",src2="Walk Free · Global Slavery Index 2023 · 2021 estimate",fin="A national service<br><em>with no end.</em>")),
'thailande':dict(iso='764',N=587,K=142,V=586500,leave=False,cnt=CK,
 fr=dict(eb="THAÏLANDE · APATRIDES",hook="Né en Thaïlande.<br><em>Citoyen de nulle part.</em>",one="1 POINT = 1 000 PERSONNES",n1="586 500",
  cap1="personnes apatrides en Thaïlande,<br><em>fin 2023.</em>",src1="HCR · Global Trends · apatridie fin 2023",n2="142 000",
  cap2="enfants apatrides doivent recevoir<br><em>la nationalité, décision de 2024.</em>",src2="fiche Thaïlande sur sankofa-atlas.org",fin="Derrière chaque point,<br><em>1 000 vies.</em>"),
 en=dict(eb="THAILAND · STATELESS",hook="Born in Thailand.<br><em>Citizen of nowhere.</em>",one="1 DOT = 1,000 PEOPLE",n1="586,500",
  cap1="stateless people in Thailand,<br><em>at the end of 2023.</em>",src1="UNHCR · Global Trends · statelessness end of 2023",n2="142,000",
  cap2="stateless children are set to get<br><em>citizenship, a 2024 decision.</em>",src2="Thailand file on sankofa-atlas.org",fin="Behind every dot,<br><em>1,000 lives.</em>")),
'arabie-saoudite':dict(iso='682',N=1000,K=21,V=1000,leave=False,cnt=CK,
 fr=dict(eb="ARABIE SAOUDITE · KAFALA",hook="Passeports confisqués.<br><em>Salaires impayés.</em>",one="1 POINT = 1 HABITANT SUR 1 000",n1="1 000",
  cap1="Imagine 1 000 habitants<br><em>d'Arabie saoudite.</em>",src1="Échelle : 1 000 points pour 1 000 habitants",n2="21",
  cap2="vivent en esclavage moderne<br><em>en Arabie saoudite.</em>",src2="Walk Free · Global Slavery Index 2023 · estimation 2021",fin="Le système<br><em>de la kafala.</em>"),
 en=dict(eb="SAUDI ARABIA · KAFALA",hook="Passports confiscated.<br><em>Wages unpaid.</em>",one="1 DOT = 1 PERSON IN 1,000",n1="1,000",
  cap1="Imagine 1,000 people<br><em>in Saudi Arabia.</em>",src1="Scale: 1,000 dots for 1,000 people",n2="21",
  cap2="live in modern slavery<br><em>in Saudi Arabia.</em>",src2="Walk Free · Global Slavery Index 2023 · 2021 estimate",fin="The kafala<br><em>system.</em>")),
'soudan':dict(iso='729',N=600,K=0,V=6000,leave=False,cnt=CK,
 fr=dict(eb="SOUDAN · EL-FASHER",hook="Soudan.<br><em>Un point, 10 vies.</em>",one="1 POINT = 10 PERSONNES",n1="6 000",
  cap1="personnes tuées en trois jours<br><em>lors de l'offensive sur El-Fasher.</em>",src1="Haut-Commissariat de l'ONU aux droits de l'homme · février 2026",n2="2026",
  cap2="une mission de l'ONU conclut<br><em>à un génocide à El-Fasher.</em>",src2="Mission d'établissement des faits de l'ONU · juillet 2026",fin="Une vie toutes<br><em>les 43 secondes.</em>"),
 en=dict(eb="SUDAN · EL FASHER",hook="Sudan.<br><em>One dot, 10 lives.</em>",one="1 DOT = 10 PEOPLE",n1="6,000",
  cap1="people killed in three days<br><em>during the offensive on El Fasher.</em>",src1="UN Human Rights Office · February 2026",n2="2026",
  cap2="a UN fact-finding mission finds<br><em>genocide in El Fasher.</em>",src2="UN Fact-Finding Mission on Sudan · July 2026",fin="One life every<br><em>43 seconds.</em>")),
'ouighours':dict(iso='156',N=1000,K=0,V=1e6,leave=False,cnt=CM,
 fr=dict(eb="OUÏGHOURS · XINJIANG, CHINE",hook="Ouïghours.<br><em>Un point, 1 000 détenus.</em>",one="1 POINT = 1 000 PERSONNES",n1="≈ 1 M",
  cap1="Ouïghours détenus dans des camps dits<br><em>d'« éducation politique ».</em>",src1="Human Rights Watch · 27 août 2026",n2="2022",
  cap2="l'ONU évoque de possibles<br><em>crimes contre l'humanité.</em>",src2="ONU droits de l'homme · août 2022 · rejeté par Pékin",fin="Des familles<br><em>sans nouvelles.</em>"),
 en=dict(eb="UYGHURS · XINJIANG, CHINA",hook="Uyghurs.<br><em>One dot, 1,000 detained.</em>",one="1 DOT = 1,000 PEOPLE",n1="≈ 1 M",
  cap1="Uyghurs detained in so-called<br><em>“political education” camps.</em>",src1="Human Rights Watch · 27 August 2026",n2="2022",
  cap2="the UN points to possible<br><em>crimes against humanity.</em>",src2="UN Human Rights · August 2022 · rejected by Beijing",fin="Families left<br><em>without news.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
