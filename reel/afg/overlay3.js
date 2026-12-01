(function(){
const css = `
@font-face{font-family:RIS;src:url(/__reel/is.woff2)}
@font-face{font-family:RIS;font-style:italic;src:url(/__reel/isi.woff2)}
@font-face{font-family:RG;src:url(/__reel/g4.woff2)}
@font-face{font-family:RG;font-weight:500;src:url(/__reel/g5.woff2)}
@font-face{font-family:RGM;src:url(/__reel/gm.woff2)}
#rv{position:fixed;inset:0;z-index:2147483000;pointer-events:none;font-family:RG,sans-serif}
#rv .rlay{position:absolute;inset:0;opacity:0}
#hook{background:#0E0F10;color:#F2F3EF}
#hook .eb{position:absolute;left:0;right:0;top:150px;text-align:center;font:10.5px/1 RGM;letter-spacing:.22em;color:#8A8F96}
#hook .rl{display:block!important;position:absolute!important;left:18px!important;right:18px!important;width:auto!important;text-align:center!important;margin:0!important;font:400 46px/1.02 RIS,serif;letter-spacing:-.01em;opacity:0}
#hook .rl em{font-style:italic}
#dim{background:#0E0F10}
#big{color:#F2F3EF;text-align:center}
#big .ra{position:absolute;left:10px;right:10px;top:255px;font:400 52px/1 RIS,serif;opacity:0}
#big .rb{position:absolute;left:10px;right:10px;top:312px;font:italic 400 52px/1 RIS,serif;color:#BFD3B6;opacity:0}
#rv .rsrc{position:absolute;left:0;right:0;bottom:22px;text-align:center;font:8px/1.4 RGM;letter-spacing:.14em;color:#8A8F96;text-transform:uppercase}
#cdb{position:absolute;left:8px;right:8px;top:5px;height:50px;border-radius:25px;background:#121315;opacity:0;box-shadow:0 10px 24px rgba(0,0,0,.25);overflow:hidden}
#cdb .rbar{position:absolute;left:0;bottom:0;height:3px;background:#BFD3B6;width:100%}
#cdl{position:absolute;left:22px;top:0;line-height:50px;font:10px/50px RGM;letter-spacing:.2em;color:#F2F3EF}
#cd{position:absolute;right:6px;top:5px;width:40px;height:40px;border-radius:50%;background:#F2F3EF;color:#121315;font:400 30px/42px RIS,serif;text-align:center}
#rip{position:absolute;width:56px;height:56px;margin:-28px 0 0 -28px;border-radius:50%;border:3px solid #121315;opacity:0}
#dot{position:absolute;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:rgba(18,19,21,.35);opacity:0}
#rv .rchip{position:absolute;left:50%;transform:translateX(-50%);background:#121315;color:#F2F3EF;white-space:nowrap;
  padding:9px 14px 8px;border-radius:8px;font:400 22px/1 RIS,serif;opacity:0;box-shadow:0 10px 26px rgba(0,0,0,.22)}
#rv .rchip small{display:block;font:7.5px/1 RGM;letter-spacing:.18em;color:#9AA0A6;margin-bottom:6px;text-transform:uppercase}
#hl{position:absolute;border:2.5px solid #121315;border-radius:16px;opacity:0}
#end{background:#F2F3EF;color:#121315;text-align:center}
#end svg.bird{position:absolute;left:50%;top:150px;width:96px;height:96px;margin-left:-48px}
#end h1{position:absolute;left:0;right:0;top:262px;font:400 60px/1 RIS,serif;letter-spacing:-.01em}
#end p{position:absolute;left:24px;right:24px;top:338px;font:400 17px/1.35 RG;color:#3C4046}
#end p em{font:italic 400 1.25em RIS,serif;color:#121315}
#end .url{position:absolute;left:50%;top:430px;transform:translateX(-50%);background:#121315;color:#F2F3EF;font:500 15px/1 RG;padding:14px 20px;border-radius:12px;white-space:nowrap}
#end .ft{position:absolute;left:0;right:0;top:488px;font:9px/1 RGM;letter-spacing:.2em;color:#6B6F76}
`;
const st=document.createElement('style'); st.textContent=css+'#rv,#rv *{transition:none!important;animation:none!important}#veille{display:none!important}';const K=window.CFG; document.head.appendChild(st);
const BIRD=`<svg class="bird" viewBox="-2.55 0.6 32 32"><path d="M4.5 17.5 1.8 13.2l4.4 2.1z" fill="#121315"/><ellipse cx="14.5" cy="20" rx="9.5" ry="6.2" transform="rotate(-12 14.5 20)" fill="#121315"/><path d="M12.5 25.5v4M17 25v4.5" stroke="#121315" stroke-width="1.6" stroke-linecap="round"/><ellipse cx="11.6" cy="14.6" rx="2.5" ry="1.9" fill="#C8962E"/><path d="M21.5 17.2C25.8 11 21 4.6 15.4 7.4" fill="none" stroke="#121315" stroke-width="3.4" stroke-linecap="round"/><circle cx="14.6" cy="8.6" r="3.3" fill="#121315"/><path d="M12.2 10.3 10.3 13.4l3.4-1.6z" fill="#121315"/><circle cx="15.6" cy="7.9" r=".9" fill="#F2F3EF"/></svg>`;
const d=document.createElement('div'); d.id='rv';
d.innerHTML=`
<div class="rlay" id="dim"></div>
<div class="rlay" id="big"><div class="ra">${K.a}</div><div class="rb">${K.b}</div>
  <div class="rsrc">${K.src}</div></div>
<div id="cdb"><div id="cdl">${K.cd||"RÉPONDS EN 3 SECONDES"}</div><div id="cd"><span id="cdn" style="display:inline-block">3</span></div><div class="rbar" id="cdr"></div></div>
<div id="dot"></div><div id="rip"></div>
<div id="hl"></div>
<div class="rchip" id="c1" style="top:66px"><small>${K.c1s}</small>${K.c1}</div>
<div class="rchip" id="c2" style="top:66px"><small>${K.c2s}</small>${K.c2}</div>
<div class="rlay" id="hook"><div class="eb">${K.eb}</div>
  <div class="rl" id="rh1" style="top:225px">${K.h1}</div>
  <div class="rl" id="rh2" style="top:273px">${K.h2}</div>
  <div class="rl" id="rh3" style="top:321px">${K.h3}</div>
  <div class="rl" id="rh4" style="top:392px;font-size:30px;color:#BFD3B6"><em>${K.h4}</em></div></div>
<div class="rlay" id="end">${BIRD}<h1>Sankofa</h1>
  <p>${K.e1||"42 pays. Des quiz. Des chiffres sourcés."}<br><em>${K.e2||"Comprendre les peuples qu'on oublie."}</em></p>
  <div class="url">sankofa-atlas.org</div><div class="ft">${K.e3||"GRATUIT · SANS PUB · FR / EN"}</div></div>`;
document.body.appendChild(d);
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const ez=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const eo=x=>1-Math.pow(1-cl(x),3);
const pop=(el,t,t0,dur=.35,dy=14)=>{const k=eo((t-t0)/dur);el.style.opacity=k;el.style.transform=`translateY(${(1-k)*dy}px) scale(${1+(1-k)*.06})`;el.style.filter=`blur(${(1-k)*6}px)`;};
const chip=(el,t,a,b)=>{const k=eo((t-a)/.3)*(1-eo((t-b)/.25));el.style.opacity=k;el.style.transform=`translateX(-50%) translateY(${(1-k)*-10}px) scale(${.96+.04*k})`;};
window.R=function(t,opt){
  opt=opt||{};
  // hook 0-2.6, wipes up
  const hk=$('hook');
  if(t<2.62){hk.style.opacity=1;const w=ez((t-2.32)/.3);hk.style.transform=`translateY(${-w*700}px)`;}else hk.style.opacity=0;
  pop($('rh1'),t,.12,.3,18);pop($('rh2'),t,.72,.3,18);pop($('rh3'),t,1.3,.3,18);pop($('rh4'),t,1.85,.35,10);
  // countdown 2.9-6.3
  const cd=$('cd'),cb=$('cdb');
  const on=eo((t-2.95)/.3)*(1-eo((t-6.4)/.25));
  cb.style.opacity=on;cb.style.transform=`translateY(${(1-on)*-20}px)`;
  const left=cl(6.3-(t-0)-0,0,3); const n=Math.max(1,Math.ceil(cl(6.3-t,0,3)-1e-6));
  $('cdn').textContent= t<3.3?'3':(t<4.3?'3':(t<5.3?'2':'1'));
  const pr=cl((t-3.3)/3,0,1); $('cdr').style.width=((1-pr)*100).toFixed(2)+'%';
  const sec=t-3.3; if(sec>0&&sec<3){const f=sec%1;cd.querySelector('span').style.display='inline-block';cd.querySelector('span').style.transform=`scale(${1+.35*Math.max(0,1-f/.18)})`;}
  // tap
  const tx=opt.tx||195, ty=opt.ty||431;
  const dot=$('dot'),rip=$('rip');
  dot.style.left=rip.style.left=tx+'px';dot.style.top=rip.style.top=ty+'px';
  const dk=(t>6.1&&t<6.55)?(t<6.3?eo((t-6.1)/.15):1-eo((t-6.35)/.2)):0; dot.style.opacity=dk; dot.style.transform=`scale(${t<6.3?1.4-.4*dk:1})`;
  const rk=(t-6.3)/.55; rip.style.opacity=(rk>0&&rk<1)?(1-rk):0; rip.style.transform=`scale(${.4+1.6*eo(rk)})`;
  // big reveal 7.3-9.3
  const dm=$('dim'),bg=$('big');
  let dimk=eo((t-7.2)/.3)*.82; if(t>9.0) dimk=Math.min(1,.82+ (t-9.0)/.2*.18); if(t>9.4) dimk=1-eo((t-9.4)/.35);
  dm.style.opacity=t<15.2?Math.max(0,dimk):0;
  bg.style.opacity= t<7.2?0:(t<9.15?1:Math.max(0,1-(t-9.15)/.2));
  pop(bg.querySelector('.ra'),t,7.4,.3,20); pop(bg.querySelector('.rb'),t,7.95,.35,20);
  // fiche chips
  chip($('c1'),t,11.75,13.0); chip($('c2'),t,13.95,15.3);
  const hl=$('hl'); const H=opt.hl; if(H){hl.style.left=H[0]+'px';hl.style.top=H[1]+'px';hl.style.width=H[2]+'px';hl.style.height=H[3]+'px';}
  const hk2=(t>11.7&&t<13.0)||(t>13.9&&t<15.3)?1:0; const hkk=t<13.4?eo((t-11.75)/.3)*(1-eo((t-12.95)/.2)):eo((t-13.95)/.3)*(1-eo((t-15.25)/.2));
  hl.style.opacity=H?hkk:0; hl.style.transform=`scale(${1.04-.04*hkk})`;
  // end
  const en=$('end'); const ek=ez((t-15.3)/.4); en.style.opacity=t>15.3?1:0; en.style.clipPath=`circle(${ek*130}% at 50% 60%)`;
  const ch=[...en.children]; ch.forEach((c,i)=>{const k=eo((t-15.55-i*.12)/.35); c.style.opacity=k; c.style.transform=(c.classList.contains('url')?'translateX(-50%) ':'')+`translateY(${(1-k)*16}px)`;});
};
})();
