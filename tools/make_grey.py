"""Blank "no profile picture" people: all grey, no face, no hair.
    python tools/make_grey.py      -> assets/avatars_classic/grey and grey_jingle (keeps his elf hat)
Avatars whose name starts with "grey" never show a face (bounce/render/blender_render.py)."""
import json, os, shutil
from PIL import Image
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "avatars_classic")
BODY, HEAD = (150, 157, 170), (186, 192, 203)
for name, src, hat in (("grey", "rocco", False), ("grey_jingle", "jingle", True)):
    d = json.load(open(os.path.join(R, src, "avatar.json")))
    out = os.path.join(R, name)
    os.makedirs(out, exist_ok=True)
    d["name"] = name
    if hat:
        for a in d["accessories"]:
            shutil.copy(os.path.join(R, src, a["texture"]), out)
    else:
        d["accessories"] = []
    d["parts"]["Head"]["color"] = [c / 255 for c in HEAD]
    Image.new("RGB", (64, 64), BODY).save(os.path.join(out, "body.png"))
    Image.new("RGBA", (64, 64), (0, 0, 0, 0)).save(os.path.join(out, "face.png"))
    json.dump(d, open(os.path.join(out, "avatar.json"), "w"))
