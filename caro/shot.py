import sys,subprocess,time
from playwright.sync_api import sync_playwright
page=sys.argv[1]; pre=sys.argv[2]
p0=subprocess.Popen(["python3","-m","http.server","8797"],cwd="/home/claude/reel/caro",stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1400})
  pg.goto(f"http://localhost:8797/{page}"); pg.wait_for_function("document.title==='ok'"); pg.wait_for_timeout(800)
  for i in range(1,5): pg.locator(f"#s{i}").screenshot(path=f"/home/claude/reel/caro/{pre}-{i}.jpg",type="jpeg",quality=93)
  b.close()
p0.kill()
from PIL import Image
c=Image.new('RGB',(4*360,450))
for i in range(1,5): c.paste(Image.open(f"/home/claude/reel/caro/{pre}-{i}.jpg").resize((360,450)),((i-1)*360,0))
c.save('/tmp/v_caro.png')
