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
'mexique':dict(iso='484',N=650,K=0,V=130000,leave=False,cnt=CK,
 fr=dict(eb="MEXIQUE · DISPARUS",hook="Pas de guerre.<br><em>130 000 disparus.</em>",one="1 POINT = 200 PERSONNES",n1="> 130 000",
  cap1="personnes portées disparues au Mexique,<br><em>la plupart depuis 2006.</em>",src1="Registre national · Reuters · mars 2026",n2="43",
  cap2="étudiants d'Ayotzinapa, septembre 2014.<br><em>La plupart jamais retrouvés.</em>",src2="fiche Mexique sur sankofa-atlas.org",fin="Derrière chaque point,<br><em>200 familles.</em>"),
 en=dict(eb="MEXICO · THE MISSING",hook="No war.<br><em>130,000 missing.</em>",one="1 DOT = 200 PEOPLE",n1="> 130,000",
  cap1="people listed as missing in Mexico,<br><em>most of them since 2006.</em>",src1="National registry · Reuters · March 2026",n2="43",
  cap2="Ayotzinapa students, in September 2014.<br><em>Most were never found.</em>",src2="Mexico file on sankofa-atlas.org",fin="Behind every dot,<br><em>200 families.</em>")),
'koweit':dict(iso='414',N=710,K=0,V=71000,leave=False,cnt=CK,
 fr=dict(eb="KOWEÏT · DEPUIS MARS 2024",hook="Un matin,<br><em>tu n'as plus de pays.</em>",one="1 POINT = 100 PERSONNES",n1="> 71 000",
  cap1="retraits de nationalité au Koweït,<br><em>sans compter les proches.</em>",src1="ADHRB · bilan à la mi-avril 2026",n2="≈ 120 000",
  cap2="« bidoun » nés et élevés là,<br><em>sans aucune nationalité.</em>",src2="fiche Koweït sur sankofa-atlas.org",fin="Derrière chaque point,<br><em>100 vies.</em>"),
 en=dict(eb="KUWAIT · SINCE MARCH 2024",hook="One morning,<br><em>you have no country.</em>",one="1 DOT = 100 PEOPLE",n1="> 71,000",
  cap1="nationalities revoked in Kuwait,<br><em>not counting relatives.</em>",src1="ADHRB · count as of mid-April 2026",n2="≈ 120,000",
  cap2="Bidoon born and raised there<br><em>without any nationality.</em>",src2="Kuwait file on sankofa-atlas.org",fin="Behind every dot,<br><em>100 lives.</em>")),
'ukraine':dict(iso='804',N=822,K=40,V=16431,leave=False,cnt=CK,
 fr=dict(eb="FÉVRIER 2022 · JUIN 2026",hook="Ukraine.<br><em>Un point, 20 vies.</em>",one="1 POINT = 20 PERSONNES",n1="16 431",
  cap1="civils tués en Ukraine, au moins.<br><em>Le vrai bilan est sans doute plus lourd.</em>",src1="Mission de l'ONU en Ukraine · juillet 2026",n2="803",
  cap2="étaient des enfants.<br><em>Ce sont les points blancs.</em>",src2="Mission de l'ONU en Ukraine · juillet 2026",fin="Derrière chaque point,<br><em>20 vies.</em>"),
 en=dict(eb="FEBRUARY 2022 · JUNE 2026",hook="Ukraine.<br><em>One dot, 20 lives.</em>",one="1 DOT = 20 PEOPLE",n1="16,431",
  cap1="civilians killed in Ukraine, at least.<br><em>The real toll is likely higher.</em>",src1="UN mission in Ukraine · July 2026",n2="803",
  cap2="were children.<br><em>They are the white dots.</em>",src2="UN mission in Ukraine · July 2026",fin="Behind every dot,<br><em>20 lives.</em>")),
# pays mesuré en pour mille : 1 000 points = 1 000 habitants, les personnes concernées s'allument en blanc
'coree-du-nord':dict(iso='408',N=1000,K=105,V=1000,leave=False,cnt=CK,
 fr=dict(eb="CORÉE DU NORD · ESCLAVAGE MODERNE",hook="Corée du Nord.<br><em>Un sur dix est esclave.</em>",one="1 POINT = 1 HABITANT SUR 1 000",n1="1 000",
  cap1="Imagine 1 000 habitants<br><em>de Corée du Nord.</em>",src1="Échelle : 1 000 points pour 1 000 habitants",n2="105",
  cap2="vivent en esclavage moderne,<br><em>la plus forte proportion au monde.</em>",src2="Walk Free · Global Slavery Index 2023 · estimation 2021",fin="Environ un habitant<br><em>sur dix.</em>"),
 en=dict(eb="NORTH KOREA · MODERN SLAVERY",hook="North Korea.<br><em>One in ten is enslaved.</em>",one="1 DOT = 1 PERSON IN 1,000",n1="1,000",
  cap1="Imagine 1,000 people<br><em>in North Korea.</em>",src1="Scale: 1,000 dots for 1,000 people",n2="105",
  cap2="live in modern slavery,<br><em>the highest proportion in the world.</em>",src2="Walk Free · Global Slavery Index 2023 · 2021 estimate",fin="About one person<br><em>in ten.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
