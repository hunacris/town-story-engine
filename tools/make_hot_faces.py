"""Unfairly handsome faces ("Never Sit Next To CHAD"): strong brows, blue eyes, jaw line, dimpled chin.
    python tools/make_hot_faces.py  -> assets/generated/faces/hot*.png"""
import os
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K, SK, IR, IR2 = (22, 20, 24, 255), (150, 84, 50, 150), (43, 142, 232, 255), (140, 214, 255, 255)
Q = 2


def face(kind):
    im = Image.new("RGBA", (1024 * Q, 1024 * Q), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = lambda pts: [(x * Q, y * Q) for x, y in pts]
    line = lambda pts, w, c=K: (d.line(s(pts), fill=c, width=w * Q, joint="curve"), [d.ellipse((x * Q - w * Q / 2, y * Q - w * Q / 2, x * Q + w * Q / 2, y * Q + w * Q / 2), fill=c) for x, y in (pts[0], pts[-1])])
    up = {"hot_shock": 60, "hot_love": 34, "hot_sad": 0}.get(kind, 0)
    for m in (-1, 1):
        X = lambda x: 512 + m * x
        # cheekbone + jaw shading, the chiselled look
        line([(X(392), 610), (X(330), 672), (X(262), 706)], 20, SK)
        line([(X(400), 760), (X(330), 860), (X(215), 938)], 22, SK)
        # brow: a thick wedge
        t = 40 if kind == "hot_sad" else 0
        b = [(X(70), 338 - up + (-t if t else 14)), (X(190), 268 - up + t / 4), (X(322), 296 - up + t), (X(330), 330 - up + t), (X(200), 318 - up + t / 3), (X(76), 392 - up + (-t if t else 8))]
        d.polygon(s(b), fill=(74, 44, 20, 255))
        cx, cy, rx, ry = X(178), 470, 128, 92 if kind != "hot_shock" else 128
        d.ellipse((Q * (cx - rx), Q * (cy - ry), Q * (cx + rx), Q * (cy + ry)), fill=(255, 255, 255, 255), outline=K, width=18 * Q)
        px = cx + (0 if kind in ("hot_shock", "hot_love") else 18)
        r = 56 if kind != "hot_shock" else 34
        d.ellipse((Q * (px - r), Q * (cy + 6 - r), Q * (px + r), Q * (cy + 6 + r)), fill=IR)
        d.ellipse((Q * (px - r * .55), Q * (cy + 6 - r * .55), Q * (px + r * .55), Q * (cy + 6 + r * .55)), fill=K)
        d.ellipse((Q * (px + 6), Q * (cy - 34), Q * (px + 36), Q * (cy - 4)), fill=(255, 255, 255, 255))
        if kind != "hot_shock":                                   # heavy lid: erase the top of the eye, then a lid line
            lid = 26 if kind != "hot_love" else 58
            d.rectangle((Q * (cx - rx - 20), Q * (cy - ry - 24), Q * (cx + rx + 20), Q * (cy - lid)), fill=(0, 0, 0, 0))
            d.polygon(s(b), fill=(74, 44, 20, 255))
            line([(cx - rx + 4, cy - lid), (cx + rx - 4, cy - lid)], 26)
            line([(X(178 + rx - 6), cy - lid), (X(178 + rx + 32), cy - lid - 26)], 18)
    if kind in ("hot", "hot_love"):                                # white one-sided smile
        d.polygon(s([(388, 716), (640, 690), (664, 672), (640, 762), (560, 806), (462, 792)]), fill=(255, 255, 255, 255))
        line([(380, 716), (520, 716), (676, 662)], 20)
        line([(394, 720), (458, 792), (560, 808), (640, 764), (668, 672)], 18)
        for x, y in ((468, 716), (530, 714), (590, 698)):
            line([(x, y), (x + 4, 794 if x < 560 else 780)], 5, (170, 176, 190, 255))
    elif kind == "hot_talk":
        d.ellipse((Q * 420, Q * 676, Q * 604, Q * 822), fill=(70, 14, 26, 255), outline=K, width=18 * Q)
        d.chord((Q * 430, Q * 684, Q * 594, Q * 800), 190, 350, fill=(255, 255, 255, 255))
    elif kind == "hot_shock":
        d.ellipse((Q * 440, Q * 680, Q * 584, Q * 850), fill=(70, 14, 26, 255), outline=K, width=18 * Q)
    else:
        line([(420, 770), (470, 738), (554, 738), (604, 770)], 20)
    line([(512, 880), (512, 926)], 16, SK)                         # chin dimple
    im.resize((1024, 1024), Image.LANCZOS).save(os.path.join(R, "assets", "generated", "faces", kind + ".png"))


for n in ("hot", "hot_talk", "hot_shock", "hot_love", "hot_sad"):
    face(n)
