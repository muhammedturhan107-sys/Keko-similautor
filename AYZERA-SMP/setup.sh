#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p plugins backups
python3 install_plugins.py
if [ ! -f paper.jar ]; then
  python3 - <<'PY'
import json, urllib.request
base="https://api.papermc.io/v2/projects/paper/versions/1.21.11"
req=urllib.request.Request(base, headers={"User-Agent":"AYZERA-SMP-setup/1.0"})
with urllib.request.urlopen(req, timeout=30) as r: data=json.load(r)
build=max(data["builds"])
url=f"https://api.papermc.io/v2/projects/paper/versions/1.21.11/builds/{build}/downloads/paper-1.21.11-{build}.jar"
print("Paper indiriliyor:", url)
req=urllib.request.Request(url, headers={"User-Agent":"AYZERA-SMP-setup/1.0"})
with urllib.request.urlopen(req, timeout=120) as r, open("paper.jar","wb") as f:
    while True:
        chunk=r.read(1024*1024)
        if not chunk: break
        f.write(chunk)
print("Paper JAR indirildi.")
PY
fi
[ -f eula.txt ] || printf 'eula=false\n' > eula.txt
echo "Kurulum tamam. EULA'yı okuyup kabul ediyorsan eula=true yap, sonra bash start.sh."
