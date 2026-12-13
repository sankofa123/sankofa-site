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
'mozambique':dict(iso='508',N=650,K=103,V=1.3e6,leave=False,cnt=CM,
 fr=dict(eb="MOZAMBIQUE · CABO DELGADO",hook="Mozambique.<br><em>Une guerre oubliée.</em>",one="1 POINT = 2 000 PERSONNES",n1="1,3 M",
  cap1="personnes déplacées<br><em>depuis le début du conflit.</em>",src1="HCR · nord du Mozambique · 2026",n2="205 000",
  cap2="déplacés vivaient sur 84 sites<br><em>en octobre 2026.</em>",src2="OIM · Cabo Delgado · octobre 2026",fin="Derrière chaque point,<br><em>2 000 vies.</em>"),
 en=dict(eb="MOZAMBIQUE · CABO DELGADO",hook="Mozambique.<br><em>A forgotten war.</em>",one="1 DOT = 2,000 PEOPLE",n1="1.3 M",
  cap1="people displaced<br><em>since the conflict began.</em>",src1="UNHCR · northern Mozambique · 2026",n2="205,000",
  cap2="displaced people lived in 84 sites<br><em>in October 2026.</em>",src2="IOM · Cabo Delgado · October 2026",fin="Behind every dot,<br><em>2,000 lives.</em>")),
'yezidis':dict(iso='368',N=642,K=253,V=6417,leave=False,cnt=CK,
 fr=dict(eb="YÉZIDIS · IRAK ET KURDISTAN",hook="6 417 enlevés en 2014.<br><em>2 526 manquent encore.</em>",one="1 POINT = 10 PERSONNES",n1="6 417",
  cap1="Yézidis enlevés lors de l'attaque<br><em>de l'État islamique sur le Sinjar.</em>",src1="Gouvernement régional du Kurdistan · 3 août 2026",n2="2 526",
  cap2="sont toujours<br><em>portés disparus.</em>",src2="Gouvernement régional du Kurdistan · 3 août 2026",fin="Derrière chaque point,<br><em>10 vies.</em>"),
 en=dict(eb="YAZIDIS · IRAQ AND KURDISTAN",hook="6,417 abducted in 2014.<br><em>2,526 still missing.</em>",one="1 DOT = 10 PEOPLE",n1="6,417",
  cap1="Yazidis abducted in the Islamic State<br><em>attack on Sinjar.</em>",src1="Kurdistan Regional Government · 3 August 2026",n2="2,526",
  cap2="are still<br><em>missing.</em>",src2="Kurdistan Regional Government · 3 August 2026",fin="Behind every dot,<br><em>10 lives.</em>")),
'nigeria':dict(iso='566',N=1280,K=0,V=2560,leave=False,cnt=CK,
 fr=dict(eb="NIGERIA · ENFANTS · 2025",hook="2 560 violations.<br><em>Contre des enfants.</em>",one="1 POINT = 2 VIOLATIONS",n1="2 560",
  cap1="violations graves contre des enfants<br><em>vérifiées par l'ONU en 2025.</em>",src1="ONU · Enfants et conflits armés 2026",n2="3e",
  cap2="chiffre le plus élevé<br><em>au monde.</em>",src2="ONU · Enfants et conflits armés 2026 · pays les plus touchés",fin="Derrière chaque point,<br><em>des enfants.</em>"),
 en=dict(eb="NIGERIA · CHILDREN · 2025",hook="2,560 violations.<br><em>Against children.</em>",one="1 DOT = 2 VIOLATIONS",n1="2,560",
  cap1="grave violations against children<br><em>verified by the UN in 2025.</em>",src1="UN · Children and Armed Conflict 2026",n2="3rd",
  cap2="highest figure<br><em>in the world.</em>",src2="UN · Children and Armed Conflict 2026 · most affected countries",fin="Behind every dot,<br><em>children.</em>")),
'soudan':dict(iso='729',N=910,K=0,V=9.1e6,leave=False,cnt=CM,
 fr=dict(eb="SOUDAN · 2025-2026",hook="La plus grande crise<br><em>de déplacés au monde.</em>",one="1 POINT = 10 000 PERSONNES",n1="9,1 M",
  cap1="Soudanais déplacés dans leur pays,<br><em>la plus grande situation au monde.</em>",src1="HCR · Global Trends 2026",n2="6 000",
  cap2="tués en trois jours à El-Fasher,<br><em>une vie toutes les 43 secondes.</em>",src2="Haut-Commissariat de l'ONU aux droits de l'homme · février 2026",fin="Génocide à El-Fasher :<br><em>Mission de l'ONU, juillet 2026.</em>"),
 en=dict(eb="SUDAN · 2025-2026",hook="The world's largest<br><em>displacement crisis.</em>",one="1 DOT = 10,000 PEOPLE",n1="9.1 M",
  cap1="Sudanese displaced inside their country,<br><em>the largest situation in the world.</em>",src1="UNHCR · Global Trends 2026",n2="6,000",
  cap2="killed in three days in El-Fasher,<br><em>one life every 43 seconds.</em>",src2="UN Human Rights Office · February 2026",fin="Genocide in El-Fasher:<br><em>UN Fact-Finding Mission, July 2026.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
