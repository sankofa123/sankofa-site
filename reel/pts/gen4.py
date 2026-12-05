import json
D='/home/claude/reel/ad/'
tpl=open(D+'pts_tpl.html').read().replace('#rhook{top:200px;font:400 104px','#rhook{top:200px;font:400 92px')
tpl=tpl.replace('</style>','#rhook .rbig{font-size:1.6em;font-style:normal;color:#F2F3EF}\n</style>')
FR=dict(tag="Comprendre les peuples qu'on oublie.",ft="GRATUIT · SANS PUB · 42 PAYS")
EN=dict(tag="Understand the peoples the world forgets.",ft="FREE · NO ADS · 42 COUNTRIES")
CM={'fr':'v=>(v/1e6).toFixed(1).replace(".",",")+" M"','en':'v=>(v/1e6).toFixed(1)+" M"'}
CK={'fr':'v=>Math.round(v).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g," ")','en':'v=>Math.round(v).toLocaleString("en-US")'}
V={
'yemen':dict(iso='887',N=892,K=732,V=22.3e6,leave=False,cnt=CM,
 fr=dict(eb="YÉMEN · 2026",hook="Un pays entier<br><em>suspendu à l'aide.</em>",one="1 POINT = 25 000 PERSONNES",n1="22,3 M",
  cap1="personnes ont besoin<br><em>d'aide humanitaire en 2026.</em>",src1="OCHA · plan de réponse humanitaire Yémen 2026",n2="18,3 M",
  cap2="sont en insécurité<br><em>alimentaire aiguë.</em>",src2="OCHA · plan de réponse humanitaire Yémen 2026",fin="Derrière chaque point,<br><em>25 000 vies.</em>"),
 en=dict(eb="YEMEN · 2026",hook="A whole country<br><em>hanging on aid.</em>",one="1 DOT = 25,000 PEOPLE",n1="22.3 M",
  cap1="people need<br><em>humanitarian aid in 2026.</em>",src1="OCHA · Yemen Humanitarian Response Plan 2026",n2="18.3 M",
  cap2="face acute<br><em>food insecurity.</em>",src2="OCHA · Yemen Humanitarian Response Plan 2026",fin="Behind every dot,<br><em>25,000 lives.</em>")),
'afghanistan':dict(iso='004',N=740,K=0,V=3.7e6,leave=False,cnt=CM,
 fr=dict(eb="AFGHANISTAN · FIN 2025",hook="Chassés du pays,<br><em>puis renvoyés de force.</em>",one="1 POINT = 5 000 PERSONNES",n1="3,7 M",
  cap1="réfugiés afghans<br><em>fin 2025.</em>",src1="HCR · Global Trends 2026",n2="2,9 M",
  cap2="sont rentrés en 2025,<br><em>souvent renvoyés de force.</em>",src2="HCR · Global Trends 2026",fin="Derrière chaque point,<br><em>5 000 vies.</em>"),
 en=dict(eb="AFGHANISTAN · END OF 2025",hook="Forced out,<br><em>then forced back.</em>",one="1 DOT = 5,000 PEOPLE",n1="3.7 M",
  cap1="Afghan refugees<br><em>at the end of 2025.</em>",src1="UNHCR · Global Trends 2026",n2="2.9 M",
  cap2="returned in 2025,<br><em>often forcibly.</em>",src2="UNHCR · Global Trends 2026",fin="Behind every dot,<br><em>5,000 lives.</em>")),
'soudan':dict(iso='729',N=910,K=0,V=9.1e6,leave=False,cnt=CM,
 fr=dict(eb="SOUDAN · FIN 2025",hook="La plus grande crise<br><em>de déplacés au monde.</em>",one="1 POINT = 10 000 PERSONNES",n1="9,1 M",
  cap1="déplacés à l'intérieur du Soudan,<br><em>la plus grande situation au monde.</em>",src1="HCR · Global Trends 2026",n2="6 000",
  cap2="personnes tuées en trois jours<br><em>lors de l'offensive sur El-Fasher.</em>",src2="Haut-Commissariat de l'ONU aux droits de l'homme · février 2026",fin="Derrière chaque point,<br><em>10 000 vies.</em>"),
 en=dict(eb="SUDAN · END OF 2025",hook="The world's largest<br><em>displacement crisis.</em>",one="1 DOT = 10,000 PEOPLE",n1="9.1 M",
  cap1="people displaced inside Sudan,<br><em>the largest situation in the world.</em>",src1="UNHCR · Global Trends 2026",n2="6,000",
  cap2="people killed in three days<br><em>during the offensive on El Fasher.</em>",src2="UN Human Rights Office · February 2026",fin="Behind every dot,<br><em>10,000 lives.</em>")),
'syrie':dict(iso='760',N=825,K=0,V=16.5e6,leave=False,cnt=CM,
 fr=dict(eb="SYRIE · 2026",hook="La guerre recule.<br><em>Le besoin, non.</em>",one="1 POINT = 20 000 PERSONNES",n1="16,5 M",
  cap1="personnes ont besoin<br><em>d'aide humanitaire en 2026.</em>",src1="HCR · mise à jour opérationnelle Syrie · janvier 2026",n2="4,9 M",
  cap2="réfugiés syriens<br><em>vivent encore hors du pays.</em>",src2="HCR · Global Trends 2026 · fin 2025",fin="Derrière chaque point,<br><em>20 000 vies.</em>"),
 en=dict(eb="SYRIA · 2026",hook="The war recedes.<br><em>The need does not.</em>",one="1 DOT = 20,000 PEOPLE",n1="16.5 M",
  cap1="people need<br><em>humanitarian aid in 2026.</em>",src1="UNHCR · Syria operational update · January 2026",n2="4.9 M",
  cap2="Syrian refugees<br><em>still live outside the country.</em>",src2="UNHCR · Global Trends 2026 · end of 2025",fin="Behind every dot,<br><em>20,000 lives.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
