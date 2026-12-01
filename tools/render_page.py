# Rendu d'une page HTML autonome (avec window.seek(t)) en MP4 1080x1920 30 i/s.
# Usage : python3 render_page.py <page.html> <dossier_sortie> <durée_s>
from playwright.sync_api import sync_playwright
import subprocess, os, sys
page, OUT, DUR = sys.argv[1], sys.argv[2], float(sys.argv[3]); FPS=30
os.makedirs(OUT, exist_ok=True)
cuts=list(range(0,int(DUR),5))+[DUR]; segs=[(cuts[i],cuts[i+1]) for i in range(len(cuts)-1) if cuts[i+1]>cuts[i]]
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
  pg.goto("file://"+os.path.abspath(page)); pg.wait_for_timeout(1500)
  for k,(a,z) in enumerate(segs):
    tmp=f"{OUT}/seg{k}.tmp.mp4"
    ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-r",str(FPS),tmp],stdin=subprocess.PIPE)
    for f in range(round(a*FPS),round(z*FPS)):
      pg.evaluate(f"seek({f/FPS})"); ff.stdin.write(pg.screenshot(type="jpeg",quality=92))
    ff.stdin.close()
    if ff.wait()==0: os.replace(tmp,f"{OUT}/seg{k}.mp4")
  b.close()
with open(f"{OUT}/list.txt","w") as fh:
  for k in range(len(segs)): fh.write(f"file 'seg{k}.mp4'\n")
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{OUT}/list.txt","-c","copy",f"{OUT}/video.mp4"],check=True)
print("ok",OUT)
