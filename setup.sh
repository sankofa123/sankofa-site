#!/bin/bash
# Remet le moteur de reels Sankofa en place aux chemins absolus attendus par les scripts.
set -e
E="$(cd "$(dirname "$0")" && pwd)"
mkdir -p /home/claude/ad /home/claude/reel /home/claude/sankofa/v7
cp -r "$E/ad/." /home/claude/ad/
cp -r "$E/reel/." /home/claude/reel/
# Site publié (branche main) servi en local sur le port 8765
if [ ! -d /home/claude/sankofa/v7/web/.git ]; then
  rm -rf /home/claude/sankofa/v7/web
  git clone -q --depth 1 -b main https://github.com/sankofa123/sankofa-site /home/claude/sankofa/v7/web
else
  (cd /home/claude/sankofa/v7/web && git pull -q)
fi
# Branche des vidéos (hébergement) dans /tmp/reels
if [ ! -d /tmp/reels/.git ]; then git clone -q --depth 1 -b reels https://github.com/sankofa123/sankofa-site /tmp/reels; else (cd /tmp/reels && git pull -q); fi
# Outils
python3 -c "import playwright" 2>/dev/null || pip install -q --break-system-packages playwright
python3 -c "from playwright.sync_api import sync_playwright" || python3 -m playwright install chromium >/dev/null 2>&1 || true
python3 -c "import numpy, scipy, PIL" 2>/dev/null || pip install -q --break-system-packages numpy scipy pillow
which ffmpeg >/dev/null || (apt-get install -y -qq ffmpeg >/dev/null 2>&1 || true)
cat > /tmp/srv.sh <<'S'
curl -s -o /dev/null localhost:8765/ || (cd /home/claude/sankofa/v7/web && setsid nohup python3 -m http.server 8765 >/dev/null 2>&1 < /dev/null & sleep 1)
S
. /tmp/srv.sh
echo "moteur prêt"
