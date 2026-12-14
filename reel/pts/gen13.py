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
'burkina':dict(iso='854',N=824,K=0,V=2.06e6,leave=False,cnt=CB,
 fr=dict(eb="BURKINA FASO · DÉPLACÉS",hook="2 millions de déplacés.<br><em>Et le silence.</em>",one="1 POINT = 2 500 PERSONNES",n1="2,06 M",
  cap1="déplacés internes au dernier<br><em>recensement officiel, mars 2023.</em>",src1="HCR · Burkina Faso · mise à jour avril-juin 2025",n2="≈ 10 000",
  cap2="écoles fermées par les violences au Sahel,<br><em>plus de la moitié au Burkina Faso.</em>",src2="OCHA · Sahel · juin 2025",fin="Depuis 2023,<br><em>plus personne ne compte.</em>"),
 en=dict(eb="BURKINA FASO · DISPLACED",hook="2 million displaced.<br><em>And silence.</em>",one="1 DOT = 2,500 PEOPLE",n1="2.06 M",
  cap1="internally displaced people at the last<br><em>official count, March 2023.</em>",src1="UNHCR · Burkina Faso · April–June 2025 update",n2="≈ 10,000",
  cap2="schools closed by violence in the Sahel,<br><em>more than half in Burkina Faso.</em>",src2="OCHA · Sahel · June 2025",fin="Since 2023,<br><em>no one has counted.</em>")),
'venezuela':dict(iso='862',N=790,K=690,V=7.9e6,leave=True,cnt=CM,
 fr=dict(eb="VENEZUELA · NOVEMBRE 2025",hook="7,9 millions sont partis.<br><em>Un pays qui se vide.</em>",one="1 POINT = 10 000 PERSONNES",n1="7,9 M",
  cap1="Vénézuéliens ont<br><em>quitté leur pays.</em>",src1="HCR · situation au Venezuela · novembre 2025",n2="6,9 M",
  cap2="vivent en Amérique latine<br><em>et dans les Caraïbes.</em>",src2="HCR · situation au Venezuela · novembre 2025",fin="Derrière chaque point,<br><em>10 000 vies.</em>"),
 en=dict(eb="VENEZUELA · NOVEMBER 2025",hook="7.9 million have left.<br><em>A country emptying out.</em>",one="1 DOT = 10,000 PEOPLE",n1="7.9 M",
  cap1="Venezuelans have<br><em>left their country.</em>",src1="UNHCR · Venezuela situation · November 2025",n2="6.9 M",
  cap2="live in Latin America<br><em>and the Caribbean.</em>",src2="UNHCR · Venezuela situation · November 2025",fin="Behind every dot,<br><em>10,000 lives.</em>")),
'palestine':dict(iso='275',gaza=True,N=737,K=0,V=73651,leave=False,cnt=CK,
 fr=dict(eb="GAZA · DEPUIS OCTOBRE 2023",hook="<span class='rbig'>Palestine.</span><br><em>Chaque point compte.</em>",one="1 POINT = 100 PERSONNES",n1="73 651",
  cap1="Palestiniens tués à Gaza<br><em>depuis octobre 2023.</em>",src1="Ministère de la Santé de Gaza · 5 septembre 2026",n2="2,76 M",
  cap2="déplacements forcés en Palestine,<br><em>un toutes les 11 s en 2025.</em>",src2="IDMC · GRID 2026 · Palestine",fin="Derrière chaque point,<br><em>100 vies.</em>"),
 en=dict(eb="GAZA · SINCE OCTOBER 2023",hook="<span class='rbig'>Palestine.</span><br><em>Every dot counts.</em>",one="1 DOT = 100 PEOPLE",n1="73,651",
  cap1="Palestinians killed in Gaza<br><em>since October 2023.</em>",src1="Gaza Ministry of Health · 5 September 2026",n2="2.76 M",
  cap2="forced displacements in Palestine in 2025,<br><em>one every 11 seconds.</em>",src2="IDMC · GRID 2026 · Palestine",fin="Behind every dot,<br><em>100 lives.</em>")),
'cameroun':dict(iso='120',N=987,K=0,V=493402,leave=False,cnt=CK,
 fr=dict(eb="CAMEROUN · RÉGIONS ANGLOPHONES",hook="Cameroun.<br><em>8 écoles sur 10 fermées.</em>",one="1 POINT = 500 PERSONNES",n1="493 402",
  cap1="déplacés internes dans le Nord-Ouest<br><em>et le Sud-Ouest.</em>",src1="OCHA et HCR · Cameroun · 31 juillet 2026",n2="80 %",
  cap2="des écoles des régions anglophones<br><em>ont fermé à cause du conflit.</em>",src2="RFI · rentrée scolaire · septembre 2026",fin="Derrière chaque point,<br><em>500 vies.</em>"),
 en=dict(eb="CAMEROON · ANGLOPHONE REGIONS",hook="Cameroon.<br><em>8 in 10 schools closed.</em>",one="1 DOT = 500 PEOPLE",n1="493,402",
  cap1="internally displaced people<br><em>in the North-West and South-West.</em>",src1="OCHA and UNHCR · Cameroon · 31 July 2026",n2="80%",
  cap2="of schools in the anglophone regions<br><em>have closed because of the conflict.</em>",src2="RFI · school year · September 2026",fin="Behind every dot,<br><em>500 lives.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(gaza=v.get('gaza',False),iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
