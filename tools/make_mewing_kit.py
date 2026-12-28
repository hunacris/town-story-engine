"""The jawline inspector, the mewing faces and the whistle sound ("Keep Mewing").
    python tools/make_mewing_kit.py"""
import json, math, os, shutil, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ---- the inspector: Hank's build in a black uniform
new, base = "jaw_inspector", "hank"
s = json.load(open(os.path.join(R, "avatars_classic", base + ".json"), encoding="utf8"))
json.dump(dict(s, name=new, role="the jawline inspector"), open(os.path.join(R, "avatars_classic", new + ".json"), "w"), indent=2)
d = os.path.join(R, "assets", "avatars_classic", new)
shutil.rmtree(d, ignore_errors=True); shutil.copytree(os.path.join(R, "assets", "avatars_classic", base), d)
p = os.path.join(d, "avatar.json"); a = json.load(open(p)); a["name"] = new; json.dump(a, open(p, "w"))
subprocess.run([sys.executable, os.path.join(R, "tools", "house_style.py"), new], check=True)
# ---- faces (1024 x 1024, clear background, same line style as the others)
K, Q = (22, 20, 24, 255), 2
OUT = os.path.join(R, "assets", "generated", "faces")


def face(kind):
    im = Image.new("RGBA", (1024 * Q, 1024 * Q), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def line(pts, w=24, c=K):
        d.line([(x * Q, y * Q) for x, y in pts], fill=c, width=w * Q, joint="curve")
        for x, y in (pts[0], pts[-1]): d.ellipse(((x - w / 2) * Q, (y - w / 2) * Q, (x + w / 2) * Q, (y + w / 2) * Q), fill=c)
    def oval(cx, cy, rx, ry, fill, w=22): d.ellipse(((cx - rx) * Q, (cy - ry) * Q, (cx + rx) * Q, (cy + ry) * Q), fill=fill, outline=K if w else None, width=w * Q)
    W = (255, 255, 255, 255)
    for m in (-1, 1):
        X = lambda x: 512 + m * x
        cx, cy = X(166), 476
        if kind == "yawn":
            line([(X(290), 470), (X(166), 512), (X(50), 470)], 26); line([(X(270), 330), (X(80), 290)])
            continue
        r = 146 if kind == "mew_shock" else 134
        oval(cx, cy, r, r if kind == "mew_shock" else 118, W)
        k = 22 if kind == "mew_shock" else 42
        oval(cx + (0 if kind in ("mew_shock", "blow") else 14), cy + (16 if kind == "mew" else 0), k, k, K, 0)
        if kind in ("mew", "blow"):
            d.rectangle(((cx - r - 14) * Q, (cy - 150) * Q, (cx + r + 14) * Q, (cy - 34) * Q), fill=(0, 0, 0, 0))
            line([(cx - r, cy - 34), (cx + r, cy - 34)], 24); line([(X(58), 372), (X(300), 320)], 28)
        elif kind == "mew_shock": line([(X(70), 250), (X(166), 220), (X(270), 250)])
        else: line([(X(60), 300), (X(280), 372)], 26)
        if kind != "blow":                                         # sucked-in cheeks and a jaw line
            line([(X(330), 650), (X(262), 730), (X(238), 800)], 18, (120, 66, 40, 170))
        else: oval(X(250), 740, 92, 84, (255, 130, 130, 190), 0)
    if kind == "yawn":
        oval(512, 750, 128, 156, (70, 14, 26, 255)); d.ellipse((436 * Q, 800 * Q, 588 * Q, 894 * Q), fill=(240, 96, 118, 255))
        d.polygon([(x * Q, y * Q) for x, y in ((800, 470), (770, 540), (830, 540))], fill=(107, 180, 255, 255)); d.ellipse((768 * Q, 512 * Q, 832 * Q, 576 * Q), fill=(107, 180, 255, 255))
    elif kind == "blow": oval(512, 742, 62, 58, (70, 14, 26, 255))
    elif kind == "mew_sad": line([(430, 770), (512, 748), (594, 770)], 26)
    else: line([(438, 752), (476, 742), (512, 750), (548, 742), (586, 752)], 28); line([(474, 792), (550, 792)], 12, (120, 66, 40, 170))
    im.resize((1024, 1024), Image.LANCZOS).save(os.path.join(OUT, kind + ".png"))


for n in ("mew", "mew_shock", "mew_sad", "yawn", "blow"): face(n)
# ---- referee whistle: two close tones chopped by the pea, with a little breath
SR, L = 48000, .62
t = np.arange(int(SR * L)) / SR
trill = .62 + .38 * np.sin(2 * np.pi * 34 * t)
f = 2780 + 60 * np.sin(2 * np.pi * 34 * t)
ph = 2 * np.pi * np.cumsum(f) / SR
x = (np.sin(ph) + .6 * np.sin(ph * 1.043) + .15 * np.sin(2 * ph)) * trill + .12 * np.random.RandomState(3).randn(len(t))
x *= np.minimum(1, t / .015) * np.minimum(1, (L - t) / .09); x = x / np.abs(x).max() * .8
w = wave.open(os.path.join(R, "assets", "sfx", "whistle.wav"), "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
