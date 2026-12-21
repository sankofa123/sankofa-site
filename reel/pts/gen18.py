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
'tadjikistan':dict(iso='762',N=1000,K=14,V=1000,leave=False,cnt=CK,
 fr=dict(eb="TADJIKISTAN · ESCLAVAGE MODERNE",hook="Tadjikistan.<br><em>Partir pour survivre.</em>",one="1 POINT = 1 HABITANT SUR 1 000",n1="1 000",
  cap1="Imagine 1 000 habitants<br><em>du Tadjikistan.</em>",src1="Échelle : 1 000 points pour 1 000 habitants",n2="14",
  cap2="vivent en esclavage moderne,<br><em>travail forcé et traite des migrants.</em>",src2="Walk Free · Global Slavery Index 2023",fin="L'un des dix pays<br><em>les plus touchés.</em>"),
 en=dict(eb="TAJIKISTAN · MODERN SLAVERY",hook="Tajikistan.<br><em>Leave to survive.</em>",one="1 DOT = 1 PERSON IN 1,000",n1="1,000",
  cap1="Imagine 1,000 people<br><em>in Tajikistan.</em>",src1="Scale: 1,000 dots for 1,000 people",n2="14",
  cap2="live in modern slavery,<br><em>forced labour and migrant trafficking.</em>",src2="Walk Free · Global Slavery Index 2023",fin="One of the ten<br><em>worst-hit countries.</em>")),
'emirats':dict(iso='784',N=1000,K=13,V=1000,leave=False,cnt=CK,
 fr=dict(eb="ÉMIRATS ARABES UNIS · KAFALA",hook="Dubaï brille.<br><em>Qui a construit les tours ?</em>",one="1 POINT = 1 HABITANT SUR 1 000",n1="1 000",
  cap1="Imagine 1 000 habitants<br><em>des Émirats arabes unis.</em>",src1="Échelle : 1 000 points pour 1 000 habitants",n2="13",
  cap2="vivent en esclavage moderne<br><em>aux Émirats arabes unis.</em>",src2="Walk Free · Global Slavery Index 2023",fin="Le système<br><em>de la kafala.</em>"),
 en=dict(eb="UNITED ARAB EMIRATES · KAFALA",hook="Dubai shines.<br><em>Who built the towers?</em>",one="1 DOT = 1 PERSON IN 1,000",n1="1,000",
  cap1="Imagine 1,000 people<br><em>in the United Arab Emirates.</em>",src1="Scale: 1,000 dots for 1,000 people",n2="13",
  cap2="live in modern slavery<br><em>in the United Arab Emirates.</em>",src2="Walk Free · Global Slavery Index 2023",fin="The kafala<br><em>system.</em>")),
'turquie':dict(iso='792',N=1000,K=16,V=1000,leave=False,cnt=CK,
 fr=dict(eb="TURQUIE · ESCLAVAGE MODERNE",hook="Turquie.<br><em>16 sur 1 000 en esclavage.</em>",one="1 POINT = 1 HABITANT SUR 1 000",n1="1 000",
  cap1="Imagine 1 000 habitants<br><em>de Turquie.</em>",src1="Échelle : 1 000 points pour 1 000 habitants",n2="16",
  cap2="vivent en esclavage moderne,<br><em>les réfugiés sont les plus exposés.</em>",src2="Walk Free · Global Slavery Index 2023 · 15,6 pour 1 000",fin="L'un des dix pays<br><em>les plus touchés.</em>"),
 en=dict(eb="TURKEY · MODERN SLAVERY",hook="Turkey.<br><em>16 in 1,000 enslaved.</em>",one="1 DOT = 1 PERSON IN 1,000",n1="1,000",
  cap1="Imagine 1,000 people<br><em>in Turkey.</em>",src1="Scale: 1,000 dots for 1,000 people",n2="16",
  cap2="live in modern slavery,<br><em>refugees are the most exposed.</em>",src2="Walk Free · Global Slavery Index 2023 · 15.6 per 1,000",fin="One of the ten<br><em>worst-hit countries.</em>")),
'koweit':dict(iso='414',N=1000,K=13,V=1000,leave=False,cnt=CK,
 fr=dict(eb="KOWEÏT · KAFALA",hook="Koweït, pays très riche.<br><em>13 sur 1 000 en esclavage.</em>",one="1 POINT = 1 HABITANT SUR 1 000",n1="1 000",
  cap1="Imagine 1 000 habitants<br><em>du Koweït.</em>",src1="Échelle : 1 000 points pour 1 000 habitants",n2="13",
  cap2="vivent en esclavage moderne,<br><em>employées de maison, les plus exposées.</em>",src2="Walk Free · Global Slavery Index 2023",fin="Le système<br><em>de la kafala.</em>"),
 en=dict(eb="KUWAIT · KAFALA",hook="Kuwait, a very rich country.<br><em>13 in 1,000 enslaved.</em>",one="1 DOT = 1 PERSON IN 1,000",n1="1,000",
  cap1="Imagine 1,000 people<br><em>in Kuwait.</em>",src1="Scale: 1,000 dots for 1,000 people",n2="13",
  cap2="live in modern slavery,<br><em>domestic workers most exposed.</em>",src2="Walk Free · Global Slavery Index 2023",fin="The kafala<br><em>system.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
