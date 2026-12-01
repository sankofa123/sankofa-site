from playwright.sync_api import sync_playwright
import sys, os, subprocess
sys.path.insert(0,'/home/claude/ad')
from common import setup
FPS=30; DUR=19.0
import json
CFG=json.load(open(sys.argv[1])); OUT="/home/claude/reel/out_"+CFG["name"]; os.makedirs(OUT,exist_ok=True)
STILLS=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
AD="/home/claude/reel/ad/"
def ez(x):
  x=max(0,min(1,x)); return 4*x*x*x if x<.5 else 1-(-2*x+2)**3/2
with sync_playwright() as p:
  b=p.chromium.launch(); ctx=b.new_context(locale=CFG.get("locale","fr-FR"),viewport={"width":390,"height":693},device_scale_factor=1080/390); pg=ctx.new_page(); setup(pg)
  pg.route("**/__reel/**",lambda r:r.fulfill(status=200,content_type="font/woff2",body=open(AD+r.request.url.split("/__reel/")[1],"rb").read()))
  pg.add_init_script("try{localStorage.setItem('skf-tuto','1')}catch(e){}")
  pg.goto("http://localhost:8765/"); pg.wait_for_timeout(6000)
  pg.evaluate("()=>document.getElementById('splash')?.remove()")
  pg.evaluate("()=>{state.account={uid:'test',email:'t@t'};}")
  slug=CFG["slug"]
  def card(sub):
    return pg.evaluate("""s=>{const all=[...document.querySelectorAll('div,section,article,li')].filter(e=>(e.textContent||'').includes(s)).map(e=>[e,e.getBoundingClientRect()]).filter(([e,r])=>r.height>=90&&r.height<=700&&r.width>250).sort((a,b)=>a[1].height-b[1].height);if(!all.length)return null;const r=all[0][1];return [r.left,r.top+scrollY,r.width,r.height]}""",sub)
  pg.evaluate(f"()=>{{location.hash='#pays-{slug}'}}"); pg.wait_for_timeout(2500)
  try: pg.get_by_text(CFG.get("showall","Tout afficher")).first.click(timeout=3000); pg.wait_for_timeout(1000)
  except Exception: pass
  for y in range(0,4200,300): pg.evaluate(f"()=>scrollTo(0,{y})"); pg.wait_for_timeout(250)
  pos={'cpi':card(CFG["card1"]),'sav':card(CFG["card2"])}
  print(pos)
  pg.evaluate("()=>{location.hash='#globe'}"); pg.wait_for_timeout(400)
  pg.evaluate("""c=>{const id=c.cid;let f=null;for(const k in C[id].quiz)for(const x of C[id].quiz[k]||[])if(x.q===c.q)f=x;
     const g={q:f.q,o:f.o.slice(),a:f.a,e:f.e};const right=g.o[g.a];const o=g.o.filter((_,i)=>i!==g.a);o.splice(c.pos,0,right);g.o=o;g.a=c.pos;
     C[id].quiz.d=[g,...C[id].quiz.d.filter(x=>x.q!==g.q)]; window._sh=window._sh||d3.shuffle; d3.shuffle=a=>a;}""",CFG)
  pg.evaluate(f"()=>{{location.hash='#quiz-{slug}'}}"); pg.wait_for_timeout(1300)
  pg.locator('.lvl[data-i="0"]').click(); pg.wait_for_timeout(1200)
  pg.evaluate("()=>{const r=document.querySelector('#quizBox').getBoundingClientRect();scrollTo(0,scrollY+r.top-62);document.activeElement&&document.activeElement.blur()}")
  pg.mouse.move(5,690); pg.wait_for_timeout(600)
  opt=pg.locator("#quizBox .opt").nth(CFG["pos"]); bb=opt.bounding_box(); tx,ty=bb['x']+bb['width']/2,bb['y']+bb['height']/2
  pg.evaluate("c=>{window.CFG=c}",CFG)
  pg.add_script_tag(path="/home/claude/reel/afg/overlay3.js"); pg.wait_for_timeout(800)
  Y0=None; YC=pos['cpi'][1]-128; YS=pos['sav'][1]-128
  state={'clicked':False,'fiche':False}
  def frame(t):
    hl=None
    if t>=6.33 and not state['clicked']:
      opt.click(); pg.mouse.move(5,690); state['clicked']=True; pg.wait_for_timeout(500)
    if t>=9.25 and not state['fiche']:
      pg.evaluate(f"()=>{{location.hash='#pays-{slug}'}}"); pg.wait_for_timeout(1500)
      try: pg.get_by_text(CFG.get("showall","Tout afficher")).first.click(timeout=800); pg.wait_for_timeout(600)
      except Exception: pass
      for yy in range(0,int(YS)+700,250): pg.evaluate(f"()=>scrollTo(0,{yy})"); pg.wait_for_timeout(200)
      pg.wait_for_timeout(1200); pg.evaluate("()=>scrollTo(0,0)"); pg.wait_for_timeout(800); state['fiche']=True
    if state['fiche']:
      if t<10.55: y=0
      elif t<11.6: y=YC*ez((t-10.55)/1.05)
      elif t<12.95: y=YC
      elif t<13.9: y=YC+(YS-YC)*ez((t-12.95)/.95)
      else: y=YS
      pg.evaluate(f"()=>scrollTo(0,{y:.1f})")
      hl=[pos['cpi'][0]-4,pos['cpi'][1]-YC-4,pos['cpi'][2]+8,pos['cpi'][3]+8] if t<13.4 else [pos['sav'][0]-4,pos['sav'][1]-YS-4,pos['sav'][2]+8,pos['sav'][3]+8]
    pg.evaluate("([t,o])=>R(t,o)",[t,{"tx":tx,"ty":ty,"hl":hl}])
  if STILLS:
    f=0; i=0
    while i<len(STILLS):
      t=f/FPS
      if t>=STILLS[i]:
        frame(t); pg.screenshot(path=f"{OUT}/still_{STILLS[i]:05.2f}.jpg",type="jpeg",quality=85); i+=1
      elif (t>=6.3 and not state['clicked']) or (t>=9.2 and not state['fiche']): frame(t)
      f+=1
  else:
    segs=[(0,4),(4,8),(8,12),(12,16),(16,DUR)]
    for k,(a,z) in enumerate(segs):
      f0,f1=round(a*FPS),round(z*FPS); tmp=f"{OUT}/seg{k}.tmp.mp4"
      ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-vf","scale=1080:1920:flags=lanczos","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-r",str(FPS),tmp],stdin=subprocess.PIPE)
      for fr in range(f0,f1):
        frame(fr/FPS); ff.stdin.write(pg.screenshot(type="jpeg",quality=92))
      ff.stdin.close()
      if ff.wait()==0: os.replace(tmp,f"{OUT}/seg{k}.mp4"); print("seg",k,"ok",flush=True)
    with open(f"{OUT}/list.txt","w") as fh:
      for k in range(len(segs)): fh.write(f"file 'seg{k}.mp4'\n")
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{OUT}/list.txt","-c","copy",f"{OUT}/video.mp4"],check=True)
  b.close()
