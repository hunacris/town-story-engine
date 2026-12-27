"""Chad, his older brother, the firefighter and Finn's good haircut ("Never Sit Next To CHAD").
    python tools/make_mogged_cast.py"""
import json, os, shutil, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WHO = {"chad": ("blaze", "the handsome new kid"), "chad_bro": ("blaze", "Chad's even more handsome older brother"),
       "firefighter": ("hank_rain", "a handsome firefighter"), "finn_cut": ("finn", "finn with one good haircut")}
for new, (base, role) in WHO.items():
    s = json.load(open(os.path.join(R, "avatars_classic", base + ".json"), encoding="utf8"))
    json.dump(dict(s, name=new, role=role), open(os.path.join(R, "avatars_classic", new + ".json"), "w"), indent=2)
    d = os.path.join(R, "assets", "avatars_classic", new)
    shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(os.path.join(R, "assets", "avatars_classic", base), d)
    p = os.path.join(d, "avatar.json")
    a = json.load(open(p)); a["name"] = new; json.dump(a, open(p, "w"))
subprocess.run([sys.executable, os.path.join(R, "tools", "house_style.py")] + list(WHO), check=True)
