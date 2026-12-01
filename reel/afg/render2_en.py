from playwright.sync_api import sync_playwright
import sys, os, subprocess
sys.path.insert(0,'/home/claude/ad')
from common import setup
FPS=30; DUR=23.0
OUT="/home/claude/reel/outp_en"; os.makedirs(OUT,exist_ok=True)
STILLS=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
AD="/home/claude/reel/ad/"
Q="""()=>{const f={q:"Que fait la loi talibane de 2024 sur « la promotion de la vertu » ?",o:["Elle rouvre les écoles aux filles","Elle autorise les femmes à travailler à l'ONU","Elle encadre jusqu'à la voix des femmes en public","Elle crée des élections"],a:2,e:"Elle encadre jusqu'à la voix des femmes en public."};
 C['004'].quiz.d=[f,...C['004'].quiz.d.filter(x=>x.q!==f.q)]; window._sh=window._sh||d3.shuffle; d3.shuffle=a=>a;}"""
def ez(x):
  x=max(0,min(1,x)); return 4*x*x*x if x<.5 else 1-(-2*x+2)**3/2
with sync_playwright() as p:
  b=p.chromium.launch(); ctx=b.new_context(locale="en-US",viewport={"width":390,"height":693},device_scale_factor=1080/390); pg=ctx.new_page(); setup(pg)
  pg.route("**/__reel/**",lambda r:r.fulfill(status=200,content_type="font/woff2",body=open(AD+r.request.url.split("/__reel/")[1],"rb").read()))
  pg.add_init_script("try{localStorage.setItem('skf-tuto','1')}catch(e){}")
  pg.goto("http://localhost:8765/"); pg.wait_for_timeout(6000)
  pg.evaluate("()=>document.getElementById('splash')?.remove()")
  pg.evaluate("()=>{state.account={uid:'test',email:'t@t'};}")
  def fiche(slug):
    pg.evaluate(f"()=>{{location.hash='#pays-{slug}'}}"); pg.wait_for_timeout(1800)
    try: pg.get_by_role("button",name="Show everything").first.click(timeout=2500); pg.wait_for_timeout(600)
    except Exception: pass
    for yy in range(0,2600,260): pg.evaluate(f"()=>scrollTo(0,{yy})"); pg.wait_for_timeout(160)
    y=pg.evaluate("""()=>{let e=[...document.querySelectorAll('div,p,span')].filter(x=>/^(les chiffres|the figures)/i.test((x.textContent||'').trim())).pop();return e?Math.round(e.getBoundingClientRect().top+scrollY):900}""")
    pg.wait_for_timeout(900); pg.evaluate("()=>scrollTo(0,0)"); pg.wait_for_timeout(700); pg.mouse.move(5,690)
    return y-70
  for s in ["palestine","congo"]: fiche(s)
  pg.evaluate("()=>{location.hash='#globe'}"); pg.wait_for_timeout(2000); pg.evaluate("()=>scrollTo(0,0)"); pg.mouse.move(5,690)
  pg.add_script_tag(path="/home/claude/reel/afg/overlay2_en.js"); pg.wait_for_timeout(800)
  S={'pal':None,'con':None,'quiz':False,'click':False,'home':False}
  def frame(t):
    if t>=11.8 and not S['home']:
      pg.evaluate("()=>{location.hash='#explorer'}"); pg.wait_for_timeout(500)
      pg.evaluate("()=>{location.hash='#globe'}"); pg.wait_for_timeout(1500); pg.evaluate("()=>scrollTo(0,0)"); pg.mouse.move(5,690); S['home']=True
    if t>=14.2 and S['pal'] is None: S['pal']=fiche("palestine")
    if t>=15.95 and S['con'] is None: S['con']=fiche("congo")
    if t>=17.7 and not S['quiz']:
      pg.evaluate("()=>{location.hash='#globe'}"); pg.wait_for_timeout(300)
      pg.evaluate("()=>{window._sh=window._sh||d3.shuffle; d3.shuffle=a=>a;}")
      pg.evaluate("()=>{location.hash='#quiz-congo'}"); pg.wait_for_timeout(1300)
      pg.locator('.lvl[data-i="0"]').click(); pg.wait_for_timeout(1000)
      pg.evaluate("()=>{const r=document.querySelector('#quizBox').getBoundingClientRect();scrollTo(0,scrollY+r.top-62);document.activeElement&&document.activeElement.blur()}")
      pg.mouse.move(5,690); pg.wait_for_timeout(700); S['quiz']=True
    if t>=18.55 and not S['click']:
      right=pg.evaluate("""()=>{const q=document.querySelector('#quizBox h3').innerText;const Z=C['180'].quiz;for(const k in Z)for(const x of Z[k]||[])if(x.q===q)return x.o[x.a];return null}""")
      opts=pg.locator("#quizBox .opt")
      for k in range(opts.count()):
        if right and right in opts.nth(k).inner_text(): opts.nth(k).click(); break
      pg.mouse.move(5,690); pg.wait_for_timeout(600); S['click']=True
    if S['home'] and t<14.2:
      pg.evaluate(f"()=>{{lastI=performance.now();rot[0]={-5-7*(t-11.8):.3f};rot[1]=-14;proj.rotate(rot);dirty=true;}}"); pg.wait_for_timeout(45)
    if S['con'] is not None and t<17.7: pg.evaluate(f"()=>scrollTo(0,{S['con']*ez((t-16.25)/1.0):.1f})")
    elif S['pal'] is not None and t<15.95: pg.evaluate(f"()=>scrollTo(0,{S['pal']*ez((t-14.45)/1.0):.1f})")
    pg.evaluate("t=>R(t)",t)
  if STILLS:
    f=0; i=0
    while i<len(STILLS):
      t=f/FPS
      if t>=STILLS[i]:
        frame(t); pg.screenshot(path=f"{OUT}/still_{STILLS[i]:05.2f}.jpg",type="jpeg",quality=85); i+=1
      elif (t>=14.2 and S['pal'] is None) or (t>=15.95 and S['con'] is None) or (t>=17.7 and not S['quiz']) or (t>=18.55 and not S['click']): frame(t)
      f+=1
  else:
    segs=[(0,4),(4,8),(8,12),(12,16),(16,20),(20,DUR)]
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
