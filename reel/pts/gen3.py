import json
D='/home/claude/reel/ad/'
tpl=open(D+'pts_tpl.html').read().replace('#rhook{top:200px;font:400 104px','#rhook{top:200px;font:400 92px')
tpl=tpl.replace('</style>','#rhook .rbig{font-size:1.6em;font-style:normal;color:#F2F3EF}\n</style>')
FR=dict(tag="Comprendre les peuples qu'on oublie.",ft="GRATUIT · SANS PUB · 42 PAYS")
EN=dict(tag="Understand the peoples the world forgets.",ft="FREE · NO ADS · 42 COUNTRIES")
CM={'fr':'v=>(v/1e6).toFixed(1).replace(".",",")+" M"','en':'v=>(v/1e6).toFixed(1)+" M"'}
CK={'fr':'v=>Math.round(v).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g," ")','en':'v=>Math.round(v).toLocaleString("en-US")'}
V={
'cameroun':dict(iso='120',N=987,K=0,V=493402,leave=False,cnt=CK,
 fr=dict(eb="CAMEROUN · RÉGIONS ANGLOPHONES",hook="La crise oubliée<br><em>du Cameroun anglophone.</em>",one="1 POINT = 500 PERSONNES",n1="493 402",
  cap1="déplacés internes dans le Nord-Ouest<br><em>et le Sud-Ouest.</em>",src1="OCHA et HCR · Cameroun · 31 juillet 2026",n2="80 %",
  cap2="des écoles des régions anglophones<br><em>ont fermé à cause du conflit.</em>",src2="RFI · rentrée scolaire · septembre 2026",fin="Derrière chaque point,<br><em>500 vies.</em>"),
 en=dict(eb="CAMEROON · ANGLOPHONE REGIONS",hook="The forgotten crisis<br><em>of anglophone Cameroon.</em>",one="1 DOT = 500 PEOPLE",n1="493,402",
  cap1="internally displaced people<br><em>in the North-West and South-West.</em>",src1="OCHA and UNHCR · Cameroon · 31 July 2026",n2="80%",
  cap2="of schools in the anglophone regions<br><em>have closed because of the conflict.</em>",src2="RFI · school year · September 2026",fin="Behind every dot,<br><em>500 lives.</em>")),
'cote-d-ivoire':dict(iso='384',N=931,K=0,V=931000,leave=False,cnt=CK,
 fr=dict(eb="CÔTE D'IVOIRE · APATRIDES",hook="Nés ici.<br><em>Citoyens de nulle part.</em>",one="1 POINT = 1 000 PERSONNES",n1="931 000",
  cap1="personnes apatrides<br><em>fin 2023.</em>",src1="HCR · Global Trends · apatridie fin 2023",n2="0",
  cap2="pays ne les reconnaît comme citoyens.<br><em>École, travail, papiers : tout devient difficile.</em>",src2="HCR · fiche Côte d'Ivoire sur sankofa-atlas.org",fin="Derrière chaque point,<br><em>1 000 vies.</em>"),
 en=dict(eb="CÔTE D'IVOIRE · STATELESS",hook="Born here.<br><em>Citizens of nowhere.</em>",one="1 DOT = 1,000 PEOPLE",n1="931,000",
  cap1="stateless people<br><em>at the end of 2023.</em>",src1="UNHCR · Global Trends · statelessness, end 2023",n2="0",
  cap2="countries recognise them as citizens.<br><em>School, work, papers: everything gets harder.</em>",src2="UNHCR · Côte d'Ivoire file on sankofa-atlas.org",fin="Behind every dot,<br><em>1,000 lives.</em>")),
'palestine':dict(iso='275',N=1104,K=0,V=2.76e6,leave=False,cnt=CM,
 fr=dict(eb="PALESTINE · 2025",hook="<span class='rbig'>Palestine.</span><br><em>Chassés toutes les 11 secondes.</em>",one="1 POINT = 2 500 DÉPLACEMENTS",n1="2,76 M",
  cap1="déplacements forcés en Palestine en 2025.<br><em>Un toutes les 11 secondes.</em>",src1="IDMC · GRID 2026 · Palestine",n2="6 M",
  cap2="réfugiés palestiniens<br><em>sous mandat de l'UNRWA.</em>",src2="HCR · chiffres clés au 31 décembre 2025",fin="Derrière chaque point,<br><em>2 500 exils.</em>"),
 en=dict(eb="PALESTINE · 2025",hook="<span class='rbig'>Palestine.</span><br><em>Driven out every 11 seconds.</em>",one="1 DOT = 2,500 DISPLACEMENTS",n1="2.76 M",
  cap1="forced displacements in Palestine in 2025.<br><em>One every 11 seconds.</em>",src1="IDMC · GRID 2026 · Palestine",n2="6 M",
  cap2="Palestinian refugees<br><em>under UNRWA's mandate.</em>",src2="UNHCR · key figures as of 31 December 2025",fin="Behind every dot,<br><em>2,500 lives uprooted.</em>")),
'iran':dict(iso='364',N=800,K=0,V=3.2e6,leave=False,cnt=CM,
 fr=dict(eb="IRAN · 2026",hook="Deux semaines de guerre.<br><em>Des millions sur les routes.</em>",one="1 POINT = 4 000 PERSONNES",n1="3,2 M",
  cap1="personnes déplacées à l'intérieur<br><em>de l'Iran en 2026.</em>",src1="HCR · Global Trends 2026",n2="2 semaines",
  cap2="après le début de la guerre, le 28 février,<br><em>jusqu'à 3,2 millions de déplacés.</em>",src2="HCR · fiche Iran sur sankofa-atlas.org",fin="Derrière chaque point,<br><em>4 000 vies.</em>"),
 en=dict(eb="IRAN · 2026",hook="Two weeks of war.<br><em>Millions on the road.</em>",one="1 DOT = 4,000 PEOPLE",n1="3.2 M",
  cap1="people displaced<br><em>inside Iran in 2026.</em>",src1="UNHCR · Global Trends 2026",n2="2 weeks",
  cap2="after the war began on 28 February,<br><em>up to 3.2 million displaced.</em>",src2="UNHCR · Iran file on sankofa-atlas.org",fin="Behind every dot,<br><em>4,000 lives.</em>")),
}
for k,v in V.items():
  for L,base in (('fr',FR),('en',EN)):
    c=dict(v[L]);c.update(iso=v['iso'],N=v['N'],K=v['K'],V=v['V'],leave=v['leave'],tag=base['tag'],ft=base['ft'])
    js=json.dumps(c,ensure_ascii=False)
    js=js[:-1]+',"count":'+v['cnt'][L]+'}'
    open(D+f'pts_{k}_{L}.html','w').write(tpl.replace('/*CFG*/null',js))
print('ok')
