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
'yemen':dict(iso='887',N=520,K=0,V=5.2e6,leave=False,cnt=CM,
 fr=dict(eb="YÉMEN · 2026",hook="5,2 millions de Yéménites<br><em>chassés de chez eux.</em>",one="1 POINT = 10 000 PERSONNES",n1="5,2 M",
  cap1="déplacés internes<br><em>au Yémen.</em>",src1="OCHA · Plan de réponse humanitaire Yémen 2026",n2="18,3 M",
  cap2="personnes en insécurité<br><em>alimentaire aiguë.</em>",src2="OCHA · Plan de réponse humanitaire Yémen 2026",fin="Derrière chaque point,<br><em>10 000 vies.</em>"),
 en=dict(eb="YEMEN · 2026",hook="5.2 million Yemenis<br><em>driven from home.</em>",one="1 DOT = 10,000 PEOPLE",n1="5.2 M",
  cap1="internally displaced people<br><em>in Yemen.</em>",src1="OCHA · Yemen Humanitarian Response Plan 2026",n2="18.3 M",
  cap2="people facing acute<br><em>food insecurity.</em>",src2="OCHA · Yemen Humanitarian Response Plan 2026",fin="Behind every dot,<br><em>10,000 lives.</em>")),
'yezidis':dict(iso='368',N=900,K=0,V=90000,leave=False,cnt=CK,
 fr=dict(eb="YÉZIDIS · IRAK ET KURDISTAN",hook="12 ans après le génocide,<br><em>toujours dans des camps.</em>",one="1 POINT = 100 PERSONNES",n1="≈ 90 000",
  cap1="Yézidis vivent encore<br><em>dans treize camps de déplacés.</em>",src1="Yazda · douze ans après le génocide · 3 août 2026",n2="2 526",
  cap2="Yézidis toujours portés disparus<br><em>sur 6 417 enlevés.</em>",src2="Gouvernement régional du Kurdistan · 3 août 2026",fin="Derrière chaque point,<br><em>100 vies.</em>"),
 en=dict(eb="YAZIDIS · IRAQ AND KURDISTAN",hook="12 years after genocide,<br><em>still in camps.</em>",one="1 DOT = 100 PEOPLE",n1="≈ 90,000",
  cap1="Yazidis still live<br><em>in thirteen displacement camps.</em>",src1="Yazda · twelve years after the genocide · 3 August 2026",n2="2,526",
  cap2="Yazidis still missing<br><em>out of 6,417 abducted.</em>",src2="Kurdistan Regional Government · 3 August 2026",fin="Behind every dot,<br><em>100 lives.</em>")),
'palestine':dict(iso='275',N=1245,K=0,V=12445,leave=False,cnt=CK,
 fr=dict(eb="PALESTINE · ENFANTS · 2025",hook="<span class='rbig'>Palestine.</span><br><em>Les enfants les plus touchés<br>au monde.</em>",one="1 POINT = 10 VIOLATIONS",n1="12 445",
  cap1="violations graves contre des enfants<br><em>vérifiées par l'ONU en 2025, record mondial.</em>",src1="ONU · Enfants et conflits armés 2026 · Israël et Territoire palestinien occupé",n2="6 M",
  cap2="réfugiés palestiniens<br><em>sous mandat de l'UNRWA.</em>",src2="HCR · chiffres clés au 31 décembre 2025",fin="Derrière chaque point,<br><em>des enfants.</em>"),
 en=dict(eb="PALESTINE · CHILDREN · 2025",hook="<span class='rbig'>Palestine.</span><br><em>The children hit hardest<br>in the world.</em>",one="1 DOT = 10 VIOLATIONS",n1="12,445",
  cap1="grave violations against children<br><em>verified by the UN in 2025, the world's highest.</em>",src1="UN · Children and Armed Conflict 2026 · Israel and the Occupied Palestinian Territory",n2="6 M",
  cap2="Palestine refugees<br><em>under UNRWA's mandate.</em>",src2="UNHCR · key figures as of 31 December 2025",fin="Behind every dot,<br><em>children.</em>")),
'soudan':dict(iso='729',N=600,K=0,V=6000,leave=False,cnt=CK,
 fr=dict(eb="SOUDAN · EL-FASHER",hook="El-Fasher.<br><em>Une vie toutes les 43 secondes.</em>",one="1 POINT = 10 PERSONNES",n1="6 000",
  cap1="personnes tuées en trois jours<br><em>lors de l'offensive sur El-Fasher.</em>",src1="Haut-Commissariat de l'ONU aux droits de l'homme · février 2026",n2="9,1 M",
  cap2="déplacés à l'intérieur du Soudan,<br><em>la plus grande situation au monde.</em>",src2="HCR · Global Trends 2026",fin="Derrière chaque point,<br><em>10 vies.</em>"),
 en=dict(eb="SUDAN · EL FASHER",hook="El Fasher.<br><em>One life every 43 seconds.</em>",one="1 DOT = 10 PEOPLE",n1="6,000",
  cap1="people killed in three days<br><em>during the offensive on El Fasher.</em>",src1="UN Human Rights Office · February 2026",n2="9.1 M",
  cap2="people displaced inside Sudan,<br><em>the largest situation in the world.</em>",src2="UNHCR · Global Trends 2026",fin="Behind every dot,<br><em>10 lives.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
