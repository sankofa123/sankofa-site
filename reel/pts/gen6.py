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
'yezidis':dict(iso='368',N=642,K=253,V=6417,leave=False,cnt=CK,
 fr=dict(eb="YÉZIDIS · IRAK ET KURDISTAN",hook="Enlevés en 2014.<br><em>Toujours disparus.</em>",one="1 POINT = 10 PERSONNES",n1="6 417",
  cap1="Yézidis enlevés lors de l'attaque<br><em>de l'État islamique sur le Sinjar.</em>",src1="Gouvernement régional du Kurdistan · 3 août 2026",n2="2 526",
  cap2="sont toujours<br><em>portés disparus.</em>",src2="Gouvernement régional du Kurdistan · 3 août 2026",fin="Derrière chaque point,<br><em>10 vies.</em>"),
 en=dict(eb="YAZIDIS · IRAQ AND KURDISTAN",hook="Abducted in 2014.<br><em>Still missing.</em>",one="1 DOT = 10 PEOPLE",n1="6,417",
  cap1="Yazidis abducted in the Islamic State<br><em>attack on Sinjar.</em>",src1="Kurdistan Regional Government · 3 August 2026",n2="2,526",
  cap2="are still<br><em>missing.</em>",src2="Kurdistan Regional Government · 3 August 2026",fin="Behind every dot,<br><em>10 lives.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
