"""Finn after the microwave (hair blown back, soot), Finn the groom and Luna the bride ("Can You Microwave A Fork?").
    python tools/make_fork_cast.py"""
import json, math, os, shutil, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WHO = {"finn_fork": "finn", "finn_groom": "finn", "luna_bride": "luna"}
A = math.radians(50); c, s = math.cos(A), math.sin(A)
def blow(v):                                   # the fringe swings up and back, tips stretched into spikes
    x, y, z = v; y, z = y * c - z * s, z * c + y * s         # (the face is at -z)
    k = 1 + .42 * max(0, y - .55); return [round(x * (1 + .12 * max(0, y)), 5), round(y * k + .1, 5), round(z * .95 + .06, 5)]
def turn(v): x, y, z = v; return [x, round(y * c - z * s, 5), round(z * c + y * s, 5)]
for new, base in WHO.items():
    sp = json.load(open(os.path.join(R, "avatars_classic", base + ".json"), encoding="utf8"))
    json.dump(dict(sp, name=new, role=new.replace("_", ", ")), open(os.path.join(R, "avatars_classic", new + ".json"), "w"), indent=2)
    d = os.path.join(R, "assets", "avatars_classic", new); shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(os.path.join(R, "assets", "avatars_classic", base), d)
    p = os.path.join(d, "avatar.json"); a = json.load(open(p)); a["name"] = new
    if base == "finn":
        for h in a["accessories"]: h["verts"] = [blow(v) for v in h["verts"]]; h["normals"] = [turn(v) for v in h["normals"]]
    json.dump(a, open(p, "w"))
subprocess.run([sys.executable, os.path.join(R, "tools", "house_style.py")] + list(WHO), check=True)
