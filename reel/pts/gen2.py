import json
D='/home/claude/reel/ad/'
tpl=open(D+'pts_tpl.html').read().replace('#rhook{top:200px;font:400 104px','#rhook{top:200px;font:400 92px')
FR=dict(tag="Comprendre les peuples qu'on oublie.",ft="GRATUIT · SANS PUB · 42 PAYS")
EN=dict(tag="Understand the peoples the world forgets.",ft="FREE · NO ADS · 42 COUNTRIES")
CM={'fr':'v=>(v/1e6).toFixed(1).replace(".",",")+" M"','en':'v=>(v/1e6).toFixed(1)+" M"'}
CK={'fr':'v=>Math.round(v).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g," ")','en':'v=>Math.round(v).toLocaleString("en-US")'}
V={
'ethiopie':dict(iso='231',N=768,K=304,V=1.92e6,leave=False,cnt=CM,
 fr=dict(eb="ÉTHIOPIE · MAI 2026",hook="Chassés de chez eux,<br><em>dans leur propre pays.</em>",one="1 POINT = 2 500 PERSONNES",n1="1,92 M",
  cap1="déplacés internes<br><em>au 31 mai 2026.</em>",src1="HCR · Éthiopie · 31 mai 2026",n2="760 000",
  cap2="restent déplacés au Tigré,<br><em>après la guerre de 2020-2022.</em>",src2="HCR · Tigré · fin 2025",fin="Derrière chaque point,<br><em>2 500 vies.</em>"),
 en=dict(eb="ETHIOPIA · MAY 2026",hook="Driven from home,<br><em>inside their own country.</em>",one="1 DOT = 2,500 PEOPLE",n1="1.92 M",
  cap1="internally displaced people<br><em>as of 31 May 2026.</em>",src1="UNHCR · Ethiopia · 31 May 2026",n2="760,000",
  cap2="remain displaced in Tigray,<br><em>after the 2020-2022 war.</em>",src2="UNHCR · Tigray · late 2025",fin="Behind every dot,<br><em>2,500 lives.</em>")),
'sahraouis':dict(iso='732',N=868,K=694,V=173600,leave=False,cnt=CK,
 fr=dict(eb="SAHARA OCCIDENTAL · RÉFUGIÉS",hook="Un demi-siècle<br><em>d'exil.</em>",one="1 POINT = 200 PERSONNES",n1="173 600",
  cap1="réfugiés sahraouis vivent<br><em>dans cinq camps près de Tindouf.</em>",src1="UNRIC · chiffre de planification de l'ONU",n2="80 à 88 %",
  cap2="sont en insécurité alimentaire<br><em>ou risquent de l'être.</em>",src2="UNRIC · Sahara occidental · réfugiés depuis un demi-siècle",fin="Derrière chaque point,<br><em>200 vies.</em>"),
 en=dict(eb="WESTERN SAHARA · REFUGEES",hook="Half a century<br><em>in exile.</em>",one="1 DOT = 200 PEOPLE",n1="173,600",
  cap1="Sahrawi refugees live<br><em>in five camps near Tindouf.</em>",src1="UNRIC · UN planning figure",n2="80 to 88%",
  cap2="are food insecure<br><em>or at risk of becoming so.</em>",src2="UNRIC · Western Sahara · refugees for half a century",fin="Behind every dot,<br><em>200 lives.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
