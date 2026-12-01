const PAL_MAP={id:'275',fit:[[34.15,31.15],[35.65,31.15],[35.65,32.6],[34.15,32.6],[34.15,31.15]],x0:300,x1:780,y0:140,y1:770,grat:0.5,ring:0.05,
  pts:[[34.45,31.5,'GAZA',-16,8,'end']],labels:[[35.25,32.05,'Cisjordanie',1,null,40],[34.33,31.28,'',1]],coord:'31°30′N · 34°27′E · MÉDITERRANÉE ORIENTALE'};
const LIB_MAP={id:'422',fit:[[34.9,32.9],[36.9,32.9],[36.9,34.8],[34.9,34.8],[34.9,32.9]],x0:260,x1:820,y0:140,y1:770,grat:0.5,ring:0.05,
  pts:[[35.50,33.89,'BEYROUTH',-16,8,'end']],labels:[[35.95,34.2,'Liban',1,null,50]],coord:'33°53′N · 35°30′E · MÉDITERRANÉE ORIENTALE'};
const RDC_MAP={id:'180',x0:180,x1:900,y0:140,y1:770,grat:5,ring:0.04,
  pts:[[15.31,-4.32,'KINSHASA',16,8],[29.22,-1.68,'GOMA',-16,8,'end']],labels:[[23.5,-2.0,'RDC',1,null,64]],coord:'4°19′S · 15°19′E · AFRIQUE CENTRALE'};
const en=(m,o)=>Object.assign({},m,o);
const SPECS={
palestine_fr:{swipe:'GLISSE &#8594;',bio:'Lien en bio',map:PAL_MAP,motif:{type:'dots',n:737,cols:41,step:20,r:5.5,y0:280,bigY:690,legend:'1 POINT = 100 VIES'},slides:[
 {top:'Sankofa · Palestine',kick:'Palestine · Gaza · 2023 – 2026',title:'Gaza : <em>ce que disent les chiffres.</em>'},
 {top:'Le bilan',kick:'Depuis octobre 2023',title:'',big:'73 651',unit:'Palestiniens tués à Gaza',text:"Selon le ministère de la Santé de Gaza, au 5 septembre 2026. Chaque point, en haut, représente cent personnes.",foot:'Fiche Palestine · sankofa-atlas.org'},
 {top:'Ce qu\'on ne voit pas',title:'La presse étrangère <em>n\'a pas le droit d\'entrer.</em>',label:'GAZA · 2025',ry:520,rh:118,rows:[
   ['2025',"<b>12 445</b> violations graves contre des enfants vérifiées par l'ONU, le chiffre le plus élevé au monde (Israël et Territoire palestinien occupé).",1],
   ['2025',"Plus de <b>60 %</b> des 86 journalistes tués par des tirs israéliens étaient des Palestiniens qui couvraient Gaza."],
   ['Août',"<b>Famine confirmée</b> dans le gouvernorat de Gaza par l'IPC."],
   ['2026',"Au printemps, <b>59 %</b> de la population restait en crise alimentaire ou pire."]],foot:'ONU · CPJ · IPC'},
 {top:'Septembre 2025',kick:'16 septembre 2025',title:"Une commission d'enquête de l'ONU conclut à un <em>génocide.</em>",sub:"La commission ne parle pas au nom de l'ONU. Israël rejette cette conclusion.",suby:500,big:'2,76 M',text:"déplacements forcés en Palestine en 2025 : <b>un toutes les 11 secondes</b>.",q:'Tu suis encore ce qui se passe à Gaza ? <em class="red">Dis-le en commentaire.</em>',src:"Commission d'enquête de l'ONU · IDMC 2026 · le dossier complet sur sankofa-atlas.org"}]},
palestine_en:{swipe:'SWIPE &#8594;',bio:'Link in bio',map:en(PAL_MAP,{labels:[[35.25,32.05,'West Bank',1,null,40]],coord:'31°30′N · 34°27′E · EASTERN MEDITERRANEAN'}),motif:{type:'dots',n:737,cols:41,step:20,r:5.5,y0:280,bigY:690,legend:'1 DOT = 100 LIVES'},slides:[
 {top:'Sankofa · Palestine',kick:'Palestine · Gaza · 2023 – 2026',title:'Gaza: <em>what the numbers say.</em>'},
 {top:'The toll',kick:'Since October 2023',title:'',big:'73,651',unit:'Palestinians killed in Gaza',text:"According to the Gaza Ministry of Health, as of 5 September 2026. Each dot above stands for a hundred people.",foot:'Palestine file · sankofa-atlas.org'},
 {top:'What you don\'t see',title:'The foreign press <em>is not allowed in.</em>',label:'GAZA · 2025',ry:520,rh:118,rows:[
   ['2025',"<b>12,445</b> grave violations against children verified by the UN, the highest figure in the world (Israel and the Occupied Palestinian Territory).",1],
   ['2025',"More than <b>60%</b> of the 86 journalists killed by Israeli fire were Palestinians covering Gaza."],
   ['August',"<b>Famine confirmed</b> in Gaza governorate by the IPC."],
   ['2026',"In spring, <b>59%</b> of the population was still in food crisis or worse."]],foot:'UN · CPJ · IPC'},
 {top:'September 2025',kick:'16 September 2025',title:"A UN commission of inquiry concludes it was <em>genocide.</em>",sub:"The commission does not speak on behalf of the UN. Israel rejects the conclusion.",suby:500,big:'2.76 M',text:"forced displacements in Palestine in 2025: <b>one every 11 seconds</b>.",q:'Are you still following what is happening in Gaza? <em class="red">Tell us below.</em>',src:"UN Commission of Inquiry · IDMC 2026 · the full file on sankofa-atlas.org"}]},
liban_fr:{swipe:'GLISSE &#8594;',bio:'Lien en bio',map:LIB_MAP,motif:{type:'clock',bigY:530},slides:[
 {top:'Sankofa · Liban',kick:'Liban · 2026',title:'Un Libanais sur cinq, <em>chassé de chez lui.</em>'},
 {top:'Mars 2026',kick:'Selon les agences de l\'ONU',title:'',big:'4,5 s',unit:'un enfant déplacé',text:"En mars 2026, au Liban, un enfant était chassé de chez lui toutes les 4,5 secondes : <b>19 000 par jour</b>.",foot:'Fiche Liban · sankofa-atlas.org'},
 {top:'Cinquante ans de guerres',title:'Un pays pris <em>dans les guerres des autres.</em>',label:'LIBAN · REPÈRES',ry:470,rh:98,rows:[
   ['1920',"La France proclame le Grand Liban, sous son mandat."],
   ['1975',"Début de quinze ans de guerre civile."],
   ['1982',"Invasion israélienne et siège de Beyrouth."],
   ['2006',"Guerre de 33 jours."],
   ['2020',"Explosion du port de Beyrouth, le 4 août."],
   ['2026',"Reprise de la guerre le 2 mars.",1]],foot:'Dossier Liban · sankofa-atlas.org'},
 {top:'Depuis le 2 mars 2026',kick:'Ministère libanais de la Santé',title:"Plus de 4 000 morts <em>depuis la reprise des combats.</em>",big:'> 1 M',text:"personnes déplacées de force, <b>presque un cinquième de la population</b>.",q:'Tu savais que la guerre avait repris au Liban ? <em class="red">Dis-le en commentaire.</em>',src:"Ministère libanais de la Santé · agences de l'ONU · le dossier complet sur sankofa-atlas.org"}]},
liban_en:{swipe:'SWIPE &#8594;',bio:'Link in bio',map:en(LIB_MAP,{pts:[[35.50,33.89,'BEIRUT',-16,8,'end']],labels:[[35.95,34.2,'Lebanon',1,null,50]],coord:'33°53′N · 35°30′E · EASTERN MEDITERRANEAN'}),motif:{type:'clock',bigY:530},slides:[
 {top:'Sankofa · Lebanon',kick:'Lebanon · 2026',title:'One in five Lebanese, <em>driven from home.</em>'},
 {top:'March 2026',kick:'According to UN agencies',title:'',big:'4.5 s',unit:'one child displaced',text:"In March 2026, in Lebanon, a child was driven from home every 4.5 seconds: <b>19,000 a day</b>.",foot:'Lebanon file · sankofa-atlas.org'},
 {top:'Fifty years of wars',title:'A country caught <em>in other people\'s wars.</em>',label:'LEBANON · KEY DATES',ry:470,rh:98,rows:[
   ['1920',"France proclaims Greater Lebanon, under its mandate."],
   ['1975',"Start of fifteen years of civil war."],
   ['1982',"Israeli invasion and siege of Beirut."],
   ['2006',"The 33-day war."],
   ['2020',"Beirut port explosion, 4 August."],
   ['2026',"War resumes on 2 March.",1]],foot:'Lebanon file · sankofa-atlas.org'},
 {top:'Since 2 March 2026',kick:'Lebanese Ministry of Health',title:"More than 4,000 dead <em>since fighting resumed.</em>",big:'> 1 M',text:"people forcibly displaced, <b>almost one fifth of the population</b>.",q:'Did you know war had resumed in Lebanon? <em class="red">Tell us below.</em>',src:"Lebanese Ministry of Health · UN agencies · the full file on sankofa-atlas.org"}]},
congo_fr:{swipe:'GLISSE &#8594;',bio:'Lien en bio',map:RDC_MAP,motif:{type:'dots',n:97,cols:13,step:40,r:12,y0:290,bigY:690,legend:'1 POINT = 100 000 DÉPLACEMENTS'},slides:[
 {top:'Sankofa · Congo',kick:'République démocratique du Congo',title:'La crise la plus lourde, <em>la moins regardée.</em>'},
 {top:'2025, un record',kick:'Selon l\'IDMC',title:'',big:'9,7 M',unit:'déplacements forcés en 2025',text:"Un record. En moyenne, <b>une personne chassée de chez elle toutes les 3,2 secondes</b>.",foot:'Fiche Congo · sankofa-atlas.org'},
 {top:'De Léopold II au M23',title:'140 ans <em>de violences autour d\'une richesse.</em>',label:'CONGO · REPÈRES',ry:450,rh:118,rows:[
   ['1885',"Le Congo devient la propriété personnelle du roi Léopold II. Le travail forcé du caoutchouc fait des millions de victimes.",1],
   ['1960',"Indépendance le 30 juin. Patrice Lumumba devient Premier ministre."],
   ['1961',"Assassinat de Lumumba, le 17 janvier."],
   ['1996',"Début des deux guerres du Congo, jusqu'en 2003."],
   ['2025',"Le M23 s'empare de Goma, puis de Bukavu.",1]],foot:'Dossier Congo · sankofa-atlas.org'},
 {top:'Aujourd\'hui',kick:'Janvier 2026',title:"La faim touche <em>un pays entier.</em>",big:'26,6 M',text:"personnes en insécurité alimentaire aiguë. <b>14,9 M</b> ont besoin d'aide : faute d'argent, la réponse n'en vise que 7,3 M.",q:'Pourquoi on n\'en parle presque jamais ? <em class="red">Dis-le en commentaire.</em>',src:"IDMC · ECHO · OCHA 2026 · le dossier complet sur sankofa-atlas.org"}]},
congo_en:{swipe:'SWIPE &#8594;',bio:'Link in bio',map:en(RDC_MAP,{labels:[[23.5,-2.0,'DRC',1,null,64]],coord:'4°19′S · 15°19′E · CENTRAL AFRICA'}),motif:{type:'dots',n:97,cols:13,step:40,r:12,y0:290,bigY:690,legend:'1 DOT = 100,000 DISPLACEMENTS'},slides:[
 {top:'Sankofa · Congo',kick:'Democratic Republic of the Congo',title:'The heaviest crisis, <em>the least watched.</em>'},
 {top:'2025, a record',kick:'According to IDMC',title:'',big:'9.7 M',unit:'forced displacements in 2025',text:"A record. On average, <b>one person driven from home every 3.2 seconds</b>.",foot:'Congo file · sankofa-atlas.org'},
 {top:'From Leopold II to the M23',title:'140 years <em>of violence around a fortune.</em>',label:'CONGO · KEY DATES',ry:450,rh:118,rows:[
   ['1885',"The Congo becomes the personal property of King Leopold II. Forced rubber labour claims millions of victims.",1],
   ['1960',"Independence on 30 June. Patrice Lumumba becomes Prime Minister."],
   ['1961',"Lumumba is assassinated, 17 January."],
   ['1996',"Start of the two Congo wars, until 2003."],
   ['2025',"The M23 seizes Goma, then Bukavu.",1]],foot:'Congo file · sankofa-atlas.org'},
 {top:'Today',kick:'January 2026',title:"Hunger grips <em>a whole country.</em>",big:'26.6 M',text:"people in acute food insecurity. <b>14.9 M</b> need aid: for lack of money, the response targets only 7.3 M.",q:'Why does almost nobody talk about it? <em class="red">Tell us below.</em>',src:"IDMC · ECHO · OCHA 2026 · the full file on sankofa-atlas.org"}]},
};
