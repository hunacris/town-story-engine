"""Draw a clip scene by scene, and carry on where it stopped last time.

  PY scripts/render_resume.py <name> [--minutes 105] [--jobs 4]

Same settings as `make_video.py preview`. Scenes already drawn are skipped; after --minutes no new scene is started.
Exit 0 = every scene is drawn (then run `make_video.py post <name>`), 3 = more left, run it again, 1 = a scene failed.
"""
import argparse, glob, importlib.util, os, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument("name"); ap.add_argument("--minutes", type=float, default=105); ap.add_argument("--jobs", type=int, default=4)
a = ap.parse_args()
clip = os.path.join(R, "bounce", "clips", a.name)
for d in ("bounce", "bounce/tools", "bounce/core", "bounce/moves"): sys.path.insert(0, os.path.join(R, d))
sp = importlib.util.spec_from_file_location("story", os.path.join(clip, "story.py"))
story = importlib.util.module_from_spec(sp); sp.loader.exec_module(story)
end = time.time() + a.minutes * 60

def draw(i):
    name, t0, t1 = story.SEGMENTS[i][:3]
    f0, f1 = story.frames_of(t0, t1)
    out = os.path.join(clip, "segs", str(i)); mark = os.path.join(out, "drawn")
    if os.path.exists(mark): return "ok"
    if time.time() > end: return "later"
    for f in glob.glob(os.path.join(out, "frames", "*.png")): os.remove(f)
    r = subprocess.run([sys.executable, os.path.join(R, "bounce", "run.py"), os.path.join(clip, "story.py"), "--fps", str(story.FPS),
                        "--res", "540x960", "--samples", "8", "--sheet-only", "--out", out],
                       env=dict(os.environ, SEG=str(i)), capture_output=True, text=True)
    n = len(glob.glob(os.path.join(out, "frames", "*.png")))
    if "done ->" in r.stdout and n == f1 - f0:
        open(mark, "w").write(str(n)); print(time.strftime("%H:%M"), "scene", i, n, "frames", flush=True); return "ok"
    print("scene", i, "FAILED", n, "of", f1 - f0, r.stdout[-1500:], r.stderr[-1500:], flush=True); return "failed"

with ThreadPoolExecutor(a.jobs) as ex: res = list(ex.map(draw, range(len(story.SEGMENTS))))
# A scene whose first frame falls just before its start time still shows the default face there: hold frame 2 instead.
if set(res) == {"ok"}:
    held = []
    for i, seg in enumerate(story.SEGMENTS):
        f0, f1 = story.frames_of(seg[1], seg[2]); fr = os.path.join(clip, "segs", str(i), "frames")
        if f0 / story.FPS < seg[1] - 1e-6 and f1 - f0 > 2:
            shutil.copyfile(os.path.join(fr, "0002.png"), os.path.join(fr, "0001.png")); held.append(i)
    print("first frame replaced in scenes", held, flush=True)
print({k: res.count(k) for k in set(res)}, flush=True)
sys.exit(1 if "failed" in res else 3 if "later" in res else 0)
