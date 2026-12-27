"""Footage for the cringe cinema's big screen (assets/textures/movie_*). First: python tools/cringe_photo_shoot.py
    <venv python> tools/make_movies.py"""
import glob, os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R)
import settings
T = os.path.join(R, "assets", "textures"); C = os.path.join(R, "bounce", "clips", "cc_shoot"); PY = sys.executable
JOBS = {0: (1, 15), 1: (20, 20), 2: (24, 24), 3: (20, 20), 4: (20, 20), 5: (20, 20)}   # beat -> frames
def bake(i):
    d = os.path.join(C, "mv", str(i))
    subprocess.run([PY, os.path.join(R, "bounce/run.py"), os.path.join(C, "story.py"), "--fps", "24", "--curves", "--out", d], env=dict(os.environ, SEG=str(i)), check=True, stdout=subprocess.DEVNULL)
def draw(j):
    i, a, b = j; d = os.path.join(C, "mv", str(i))
    subprocess.run([settings.blender_exe(), "-b", "--python", os.path.join(R, "bounce/render/blender_render.py"), "--", os.path.join(d, "bake.json"), os.path.join(d, "f"), "--res", "540x960", "--samples", "8", "--blur", "0", "--dof", "0", "--frames", "%d-%d" % (a, b)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
shutil.rmtree(os.path.join(C, "mv"), ignore_errors=True)
with ThreadPoolExecutor(4) as ex:
    list(ex.map(bake, JOBS))
    list(ex.map(draw, [(0, 1, 5), (0, 6, 10), (0, 11, 15)] + [(i, a, b) for i, (a, b) in JOBS.items() if i]))
print(len(glob.glob(os.path.join(C, "mv", "*", "f", "*.png"))), "frames")
