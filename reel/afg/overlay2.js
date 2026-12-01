(function(){
const css = `
@font-face{font-family:RIS;src:url(/__reel/is.woff2)}
@font-face{font-family:RIS;font-style:italic;src:url(/__reel/isi.woff2)}
@font-face{font-family:RG;src:url(/__reel/g4.woff2)}
@font-face{font-family:RG;font-weight:500;src:url(/__reel/g5.woff2)}
@font-face{font-family:RGM;src:url(/__reel/gm.woff2)}
#rv{position:fixed;inset:0;z-index:2147483000;pointer-events:none;font-family:RG,sans-serif}
#rv,#rv *{transition:none!important;animation:none!important}
#veille{display:none!important}
#rv .rlay{position:absolute;inset:0;opacity:0}
#rdark{background:#0E0F10;color:#F2F3EF}
#rv .rcard{position:absolute;inset:0;opacity:0}
#rv .reb{position:absolute;left:0;right:0;top:196px;text-align:center;font:10.5px/1 RGM;letter-spacing:.24em;color:#9AA0A6}
#rv .reb i{display:inline-block;width:8px;height:8px;border-radius:50%;margin-right:9px;vertical-align:0}
#rv .rnum{position:absolute;left:0;right:0;top:226px;text-align:center;font:400 108px/1 RIS,serif;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
#rv .rsub{position:absolute;left:30px;right:30px;top:352px;text-align:center;font:400 19px/1.35 RG;color:#D9DCD6}
#rv .rsub em{font:italic 400 1.2em RIS,serif;color:#F2F3EF}
#rv .rsrc{position:absolute;left:0;right:0;bottom:34px;text-align:center;font:7.8px/1.5 RGM;letter-spacing:.15em;color:#80858C;text-transform:uppercase}
#rv .rl{position:absolute;left:16px;right:16px;text-align:center;font:400 46px/1.04 RIS,serif;letter-spacing:-.01em;opacity:0}
#rv .rl em{font-style:italic;color:#BFD3B6}
#rv .rsm{position:absolute;left:30px;right:30px;text-align:center;font:400 17px/1.35 RG;color:#B9BDB6;opacity:0}
#rv .rring{position:absolute;left:50%;top:282px;width:20px;height:20px;margin:-10px 0 0 -10px;border-radius:50%;border:2px solid #8B7CF6;opacity:0}
#rv .rchip{position:absolute;left:50%;top:66px;transform:translateX(-50%);background:#121315;color:#F2F3EF;white-space:nowrap;
  padding:10px 15px 9px;border-radius:9px;font:400 23px/1 RIS,serif;opacity:0;box-shadow:0 10px 26px rgba(0,0,0,.25)}
#rv .rchip small{display:block;font:7.5px/1 RGM;letter-spacing:.2em;color:#9AA0A6;margin-bottom:6px;text-transform:uppercase}
#rv .rbar{position:absolute;left:0;top:0;height:3px;background:#F2F3EF;opacity:.0}
#rend{background:#F2F3EF;color:#121315;text-align:center}
#rend svg.bird{position:absolute;left:50%;top:140px;width:96px;height:96px;margin-left:-48px}
#rend h1{position:absolute;left:0;right:0;top:252px;font:400 60px/1 RIS,serif;letter-spacing:-.01em}
#rend p{position:absolute;left:24px;right:24px;top:328px;font:italic 400 24px/1.2 RIS,serif;color:#121315}
#rend .rli{position:absolute;left:0;right:0;top:384px;font:400 14px/1.5 RG;color:#3C4046}
#rend .url{position:absolute;left:50%;top:450px;transform:translateX(-50%);background:#121315;color:#F2F3EF;font:500 15px/1 RG;padding:14px 20px;border-radius:12px;white-space:nowrap}
#rend .ft{position:absolute;left:0;right:0;top:508px;font:9px/1 RGM;letter-spacing:.2em;color:#6B6F76}
`;
const st=document.createElement('style'); st.textContent=css; document.head.appendChild(st);
const BIRD=`<svg class="bird" viewBox="-2.55 0.6 32 32"><path d="M4.5 17.5 1.8 13.2l4.4 2.1z" fill="#121315"/><ellipse cx="14.5" cy="20" rx="9.5" ry="6.2" transform="rotate(-12 14.5 20)" fill="#121315"/><path d="M12.5 25.5v4M17 25v4.5" stroke="#121315" stroke-width="1.6" stroke-linecap="round"/><ellipse cx="11.6" cy="14.6" rx="2.5" ry="1.9" fill="#C8962E"/><path d="M21.5 17.2C25.8 11 21 4.6 15.4 7.4" fill="none" stroke="#121315" stroke-width="3.4" stroke-linecap="round"/><circle cx="14.6" cy="8.6" r="3.3" fill="#121315"/><path d="M12.2 10.3 10.3 13.4l3.4-1.6z" fill="#121315"/><circle cx="15.6" cy="7.9" r=".9" fill="#F2F3EF"/></svg>`;
const d=document.createElement('div'); d.id='rv';
d.innerHTML=`
<div class="rlay" id="rdark">
  <div class="rl" id="h1" style="top:250px">Trois peuples.</div>
  <div class="rsm" id="h2" style="top:318px">Trois réalités qu'on ne t'apprend pas.</div>
  <div class="rcard" id="k1"><div class="reb"><i style="background:#E5484D"></i>PALESTINE · GAZA</div><div class="rnum" id="n1">0</div>
    <div class="rsub">Palestiniens tués<br>depuis <em>octobre 2023.</em></div>
    <div class="rsrc">Ministère de la Santé de Gaza · 5 septembre 2026</div></div>
  <div class="rcard" id="k2"><div class="reb"><i style="background:#8B7CF6"></i>CONGO · RDC</div><div class="rnum" id="n2">0</div>
    <div class="rring" id="ring"></div>
    <div class="rsub">personnes déplacées en 2025.<br><em>Une toutes les 3,2 secondes.</em></div>
    <div class="rsrc">IDMC · rapport mondial 2026</div></div>
  <div class="rcard" id="k3"><div class="reb"><i style="background:#E5484D"></i>AFGHANISTAN</div><div class="rnum" style="font-size:84px;top:236px">Seul pays</div>
    <div class="rsub">au monde où l'école est interdite<br>aux filles <em>après le primaire.</em></div>
    <div class="rsrc">Dossier Afghanistan · sankofa-atlas.org</div></div>
  <div class="rl" id="t1" style="top:236px">Leur histoire,</div>
  <div class="rl" id="t2" style="top:286px"><em>dans ta poche.</em></div>
</div>
<div class="rchip" id="c1"><small>Un globe interactif</small>42 peuples à découvrir</div>
<div class="rchip" id="c2"><small>Chaque chiffre a sa source</small>Et sa date</div>
<div class="rchip" id="c3"><small>Pas de pub, pas d'opinion</small>Des faits vérifiés</div>
<div class="rchip" id="c4"><small>5 niveaux par pays</small>Des quiz pour retenir</div>
<div class="rlay" id="rend">${BIRD}<h1>Sankofa</h1>
  <p>Comprendre les peuples qu'on oublie.</p>
  <div class="rli">Palestine, Congo, Afghanistan<br>et 39 autres pays.</div>
  <div class="url">sankofa-atlas.org</div><div class="ft">GRATUIT · SANS PUB · S'INSTALLE COMME UNE APPLI</div></div>`;
document.body.appendChild(d);
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ez=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eo=x=>1-Math.pow(1-cl(x),3);
const io=(t,a,b,fi=.3,fo=.25)=>eo((t-a)/fi)*(1-eo((t-b)/fo));
const fmt=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,' ');
function card(el,t,a,b){const k=io(t,a,b,.28,.18);el.style.opacity=k;
  const ch=el.children;for(let i=0;i<ch.length;i++){const kk=eo((t-a-i*.09)/.32);ch[i].style.opacity=Math.min(kk,1);
    if(!ch[i].classList.contains('rring'))ch[i].style.transform=`translateY(${(1-kk)*16}px)`;ch[i].style.filter=`blur(${(1-kk)*5}px)`;}
  if(t>b-.18&&t<b+.2){el.style.transform=`scale(${1+eo((t-b+.18)/.38)*.08})`;}else el.style.transform='';}
function line(el,t,a,b){const k=io(t,a,b,.3,.2);el.style.opacity=k;el.style.transform=`translateY(${(1-eo((t-a)/.3))*18}px) scale(${1+(1-eo((t-a)/.3))*.06})`;el.style.filter=`blur(${(1-eo((t-a)/.3))*6}px)`;}
window.R=function(t){
  const dk=$('rdark'); dk.style.opacity=t<12.15?1:0;
  const w=ez((t-11.85)/.3); dk.style.transform=`translateY(${-w*700}px)`;
  line($('h1'),t,.1,1.75); line($('h2'),t,.55,1.75);
  card($('k1'),t,1.85,4.55); card($('k2'),t,4.65,7.35); card($('k3'),t,7.45,10.15);
  $('n1').textContent=fmt(73651*eo((t-1.95)/1.0));
  const v=9.7*eo((t-4.75)/0.9); $('n2').textContent=v.toFixed(1).replace('.',',')+' M';
  const rg=$('ring'); const ph=((t-5.2)%3.24+3.24)%3.24/1.1; rg.style.opacity=(t>5.2&&t<7.3&&ph<1)?(1-ph)*.9:0; rg.style.transform=`scale(${1+ph*14})`;
  line($('t1'),t,10.25,12.0); line($('t2'),t,10.7,12.0);
  const chips=[['c1',12.45,13.95],['c2',14.3,15.75],['c3',16.05,17.5],['c4',17.8,19.3]];
  for(const [id,a,b] of chips){const el=$(id),k=io(t,a,b,.3,.22);el.style.opacity=k;el.style.transform=`translateX(-50%) translateY(${(1-k)*-10}px) scale(${.96+.04*k})`;}
  const en=$('rend'); const ek=ez((t-19.45)/.4); en.style.opacity=t>19.45?1:0; en.style.clipPath=`circle(${ek*130}% at 50% 55%)`;
  [...en.children].forEach((c,i)=>{const k=eo((t-19.7-i*.12)/.35); c.style.opacity=k; c.style.transform=(c.classList.contains('url')?'translateX(-50%) ':'')+`translateY(${(1-k)*16}px)`;});
};
})();
