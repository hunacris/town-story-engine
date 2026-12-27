"""New Finn ("New Year, New Me"): copies Finn, dresses him in gym clothes, and draws the yawn face.
    python tools/make_new_finn.py"""
import json, os, shutil, subprocess, sys
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
new, base = "finn_new", "finn"
s = json.load(open(os.path.join(R, "avatars_classic", base + ".json"), encoding="utf8"))
json.dump(dict(s, name=new, role="new year, new Finn"), open(os.path.join(R, "avatars_classic", new + ".json"), "w"), indent=2)
d = os.path.join(R, "assets", "avatars_classic", new)
shutil.rmtree(d, ignore_errors=True)
shutil.copytree(os.path.join(R, "assets", "avatars_classic", base), d)
p = os.path.join(d, "avatar.json")
a = json.load(open(p)); a["name"] = new; json.dump(a, open(p, "w"))
F = os.path.join(R, "assets", "generated", "faces")
im = Image.open(os.path.join(F, "sleep.png")).convert("RGBA")
im.paste((0, 0, 0, 0), (440, 640, 584, 800))                     # the little sleeping mouth goes
g = ImageDraw.Draw(im)
g.ellipse((412, 610, 612, 880), fill="#3d0f18", outline="#15151a", width=20)
g.ellipse((452, 770, 572, 862), fill="#ff6b81")
im.save(os.path.join(F, "yawn.png"))
subprocess.run([sys.executable, os.path.join(R, "tools", "house_style.py"), new], check=True)
