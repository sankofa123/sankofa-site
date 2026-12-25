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
# Russie : frontières reconnues par l'ONU (on retire la Crimée, rattachée à la Russie dans le fond de carte) ; projection tournée pour l'antiméridien
tpl=tpl.replace("if(CFG.gaza&&","if(CFG.iso==='643'){const gs=SRC_TOPO.objects.countries.geometries,ru=gs.find(g=>g.id==='643');const keep=ru.arcs.filter(a=>!d3.geoContains(topojson.feature(SRC_TOPO,{type:'Polygon',arcs:a}),[34.1,45.2]));F={type:'Feature',properties:{},geometry:topojson.feature(SRC_TOPO,{type:'MultiPolygon',arcs:keep}).geometry};}\nif(CFG.gaza&&",1)
tpl=tpl.replace("const proj=d3.geoMercator().fitExtent","const proj=d3.geoMercator().rotate(CFG.iso==='643'?[-100,0]:[0,0]).fitExtent",1)
assert "rotate(CFG.iso" in tpl
exec(open('/home/claude/reel/pts/v26.py').read())
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
