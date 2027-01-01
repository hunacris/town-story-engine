"""The banker, the noob and the banker as a noob ("No Refunds").
    python tools/make_robux_cast.py"""
import json, os, shutil, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YEL = "#F5CD30"
NEW = {"banker": ("mayor_plum", None, True), "noob": ("rocco", YEL, False), "noob_banker": ("mayor_plum", YEL, True)}
for new, (base, skin, keep) in NEW.items():
    s = json.load(open(os.path.join(R, "avatars_classic", base + ".json"), encoding="utf8"))
    s = dict(s, name=new, role=new.replace("_", " "))
    if skin: s["body_colors"] = {k: skin for k in s["body_colors"]}
    if not keep: s["accessories"], s["recolor"] = [], {}
    json.dump(s, open(os.path.join(R, "avatars_classic", new + ".json"), "w"), indent=2)
    d = os.path.join(R, "assets", "avatars_classic", new)
    shutil.rmtree(d, ignore_errors=True); shutil.copytree(os.path.join(R, "assets", "avatars_classic", base), d)
    p = os.path.join(d, "avatar.json"); a = json.load(open(p)); a["name"] = new
    if skin: a["parts"]["Head"]["color"] = [int(skin[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    if not keep: a["accessories"] = []
    json.dump(a, open(p, "w"))
subprocess.run([sys.executable, os.path.join(R, "tools", "house_style.py")] + list(NEW), check=True)
