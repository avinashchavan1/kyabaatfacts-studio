import json, sys, subprocess, glob, os
from PIL import Image
R = sys.argv[1]; base = f"/home/user/kyabaatfacts-studio/studio/series/kyabaatfacts/reels/{R}"
t = json.load(open(f"{base}/src/timeline.json"))
ts = []
for s in t["shots"][:-1]:
    for f in (0.3, 0.75): ts.append(round(s["start"] + s["dur"] * f, 2))
for f in glob.glob(f"{base}/frames/f*.jpg"): os.remove(f)
subprocess.run(["python3", "make_reel.py", "stills", f"series/kyabaatfacts/reels/{R}", ",".join(f"{x}s" for x in ts)], cwd="/home/user/kyabaatfacts-studio/studio",
               env={**os.environ, "NO_STATUS": "1"}, capture_output=True, timeout=400)
fs = sorted(glob.glob(f"{base}/frames/f*.jpg")); ims = [Image.open(f).resize((270, 480)) for f in fs]
n = len(ims); cols = 6; rows = (n + cols - 1) // cols
s = Image.new("RGB", (270 * cols, 480 * rows))
for i, im in enumerate(ims): s.paste(im, ((i % cols) * 270, (i // cols) * 480))
import os; out = os.environ.get("CHECK_OUT", "/tmp") + f"/{R}_check.jpg"; s.save(out); print(out, n, "frames")
