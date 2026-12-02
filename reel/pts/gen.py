import json,sys
D='/home/claude/reel/ad/'
tpl=open(D+'pts_tpl.html').read().replace('#rhook{top:200px;font:400 104px','#rhook{top:200px;font:400 92px')
FR=dict(tag="Comprendre les peuples qu'on oublie.",ft="GRATUIT · SANS PUB · 42 PAYS",dec=',')
EN=dict(tag="Understand the peoples the world forgets.",ft="FREE · NO ADS · 42 COUNTRIES",dec='.')
V={
'venezuela':dict(iso='862',N=790,K=690,V=7.9e6,leave=True,
 fr=dict(eb="VENEZUELA · NOVEMBRE 2025",hook="Un pays<br><em>qui se vide.</em>",one="1 POINT = 10 000 PERSONNES",n1="7,9 M",
  cap1="Vénézuéliens ont<br><em>quitté leur pays.</em>",src1="HCR · situation au Venezuela · novembre 2025",n2="6,9 M",
  cap2="Plus de 6,9 millions vivent<br><em>en Amérique latine et aux Caraïbes.</em>",src2="HCR · situation au Venezuela · novembre 2025",fin="Derrière chaque point,<br><em>10 000 vies.</em>"),
 en=dict(eb="VENEZUELA · NOVEMBER 2025",hook="A country<br><em>emptying out.</em>",one="1 DOT = 10,000 PEOPLE",n1="7.9 M",
  cap1="Venezuelans have<br><em>left their country.</em>",src1="UNHCR · Venezuela situation · November 2025",n2="6.9 M",
  cap2="More than 6.9 million live<br><em>in Latin America and the Caribbean.</em>",src2="UNHCR · Venezuela situation · November 2025",fin="Behind every dot,<br><em>10,000 lives.</em>")),
'soudan-du-sud':dict(iso='728',N=780,K=220,V=7.8e6,leave=False,
 fr=dict(eb="SOUDAN DU SUD · AVRIL-JUILLET 2026",hook="La faim,<br><em>en silence.</em>",one="1 POINT = 10 000 PERSONNES",n1="7,8 M",
  cap1="personnes en<br><em>insécurité alimentaire sévère.</em>",src1="IPC · Soudan du Sud · avril 2026",n2="2,2 M",
  cap2="enfants<br><em>malnutris.</em>",src2="IPC · Soudan du Sud · avril 2026",fin="Derrière chaque point,<br><em>10 000 vies.</em>"),
 en=dict(eb="SOUTH SUDAN · APRIL-JULY 2026",hook="Hunger,<br><em>in silence.</em>",one="1 DOT = 10,000 PEOPLE",n1="7.8 M",
  cap1="people facing<br><em>severe food insecurity.</em>",src1="IPC · South Sudan · April 2026",n2="2.2 M",
  cap2="malnourished<br><em>children.</em>",src2="IPC · South Sudan · April 2026",fin="Behind every dot,<br><em>10,000 lives.</em>")),
'mali':dict(iso='466',N=510,K=150,V=5.1e6,leave=False,
 fr=dict(eb="MALI · 2026",hook="Le Sahel<br><em>qu'on ne regarde plus.</em>",one="1 POINT = 10 000 PERSONNES",n1="5,1 M",
  cap1="personnes ont besoin<br><em>d'aide humanitaire en 2026.</em>",src1="OCHA · plan de réponse humanitaire Mali 2026",n2="1,5 M",
  cap2="en insécurité alimentaire aiguë<br><em>pendant la soudure, juin-août 2026.</em>",src2="PAM · soudure juin-août 2026",fin="Derrière chaque point,<br><em>10 000 vies.</em>"),
 en=dict(eb="MALI · 2026",hook="The Sahel<br><em>no one watches anymore.</em>",one="1 DOT = 10,000 PEOPLE",n1="5.1 M",
  cap1="people need<br><em>humanitarian aid in 2026.</em>",src1="OCHA · Mali Humanitarian Response Plan 2026",n2="1.5 M",
  cap2="in acute food insecurity<br><em>during the June-August 2026 lean season.</em>",src2="WFP · June-August 2026 lean season",fin="Behind every dot,<br><em>10,000 lives.</em>")),
'mozambique':dict(iso='508',N=650,K=103,V=1.3e6,leave=False,
 fr=dict(eb="MOZAMBIQUE · CABO DELGADO",hook="Une guerre<br><em>dont personne ne parle.</em>",one="1 POINT = 2 000 PERSONNES",n1="1,3 M",
  cap1="personnes déplacées<br><em>depuis le début du conflit.</em>",src1="HCR · nord du Mozambique · 2026",n2="205 000",
  cap2="déplacés vivaient sur 84 sites<br><em>en octobre 2026.</em>",src2="OIM · Cabo Delgado · octobre 2026",fin="Derrière chaque point,<br><em>2 000 vies.</em>"),
 en=dict(eb="MOZAMBIQUE · CABO DELGADO",hook="A war<br><em>nobody talks about.</em>",one="1 DOT = 2,000 PEOPLE",n1="1.3 M",
  cap1="people displaced<br><em>since the conflict began.</em>",src1="UNHCR · northern Mozambique · 2026",n2="205,000",
  cap2="displaced people lived in 84 sites<br><em>in October 2026.</em>",src2="IOM · Cabo Delgado · October 2026",fin="Behind every dot,<br><em>2,000 lives.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":v=>(v/1e6).toFixed(1).replace(".","%s")+" M"}'%base['dec']
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
