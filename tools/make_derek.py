"""Derek and his cameraman ("Never Skip DEREK"): copies the base character, then dresses it (tools/house_style.py).
    python tools/make_derek.py"""
import json, os, shutil, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGES = {"derek": "blaze", "cam_guy": "toby"}
for new, base in AGES.items():
    s = json.load(open(os.path.join(R, "avatars_classic", base + ".json"), encoding="utf8"))
    json.dump(dict(s, name=new, role=new.replace("_", ", ")), open(os.path.join(R, "avatars_classic", new + ".json"), "w"), indent=2)
    d = os.path.join(R, "assets", "avatars_classic", new)
    shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(os.path.join(R, "assets", "avatars_classic", base), d)
    p = os.path.join(d, "avatar.json")
    a = json.load(open(p)); a["name"] = new; json.dump(a, open(p, "w"))
subprocess.run([sys.executable, os.path.join(R, "tools", "house_style.py")] + list(AGES), check=True)
