import sys,subprocess,time
from playwright.sync_api import sync_playwright
names=sys.argv[1].split(',')
p0=subprocess.Popen(["python3","-m","http.server","8797"],cwd="/home/claude/reel/caro",stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
from PIL import Image
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1400})
  pg.on("pageerror",lambda e:print("ERR",e))
  c=Image.new('RGB',(4*300,375*len(names)))
  for j,n in enumerate(names):
    pg.goto(f"http://localhost:8797/carousel.html#{n}"); pg.reload(); pg.wait_for_function("document.title==='ok'",timeout=15000); pg.wait_for_timeout(700)
    for i in range(1,5):
      f=f"/home/claude/reel/caro/{n}-{i}.jpg"; pg.locator(f"#s{i}").screenshot(path=f,type="jpeg",quality=93)
      c.paste(Image.open(f).resize((300,375)),((i-1)*300,j*375))
  b.close()
  c.save('/tmp/v_c2.png')
p0.kill()
