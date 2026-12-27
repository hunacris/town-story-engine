"""Crops the footage from tools/make_movies.py and draws the poster and title cards."""
import os
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(R, "assets", "textures"); C = os.path.join(R, "bounce", "clips", "cc_shoot", "mv")
F = lambda s: ImageFont.truetype(os.path.join(R, "assets", "fonts", "Montserrat-800.ttf"), s)
im = lambda i, f: Image.open(os.path.join(C, str(i), "f", "%04d.png" % f)).convert("RGB")
crop = lambda p, y: p.crop((0, y, 540, y + 405)).resize((640, 480), Image.LANCZOS)
os.makedirs(os.path.join(T, "movie_worm"), exist_ok=True)
for f in range(1, 16):
    crop(im(0, f), 330).save(os.path.join(T, "movie_worm", "%02d.jpg" % f), quality=88)
for n, i, f, y in (("mayor", 1, 20, 330), ("vince", 2, 24, 300), ("mop", 3, 20, 330), ("teacher", 5, 20, 270)):
    crop(im(i, f), y).save(os.path.join(T, "movie_%s.png" % n))
def card(n, lines, bg="#07070c"):
    c = Image.new("RGB", (640, 480), bg); d = ImageDraw.Draw(c)
    for t, y, s, col in lines: d.text((320, y), t, font=F(s), fill=col, anchor="mm")
    c.save(os.path.join(T, "movie_%s.png" % n))
card("next", [("UP NEXT:", 160, 84, "#ffffff"), ("VINCE", 310, 150, "#ff3b3b")])
card("credits", [("THE END", 130, 90, "#ffffff"), ("WAIT!", 270, 120, "#facc15"), ("there's more", 390, 60, "#ffffff")])
card("black", [])
card("title", [("FINN", 120, 130, "#ff8a2b"), ("THE DANCE", 265, 92, "#facc15"), ("2019", 380, 84, "#ffffff")])
p = im(4, 20); P = Image.new("RGB", (560, 820), "#12081c"); P.paste(p.crop((0, 230, 540, 890)).resize((560, 684)), (0, 0)); d = ImageDraw.Draw(P)
d.rectangle((0, 560, 560, 820), fill="#12081c"); d.text((280, 615), "FINN", font=F(120), fill="#ff8a2b", anchor="mm")
d.text((280, 712), "THE DANCE", font=F(76), fill="#facc15", anchor="mm"); d.text((280, 782), "2019", font=F(58), fill="#ffffff", anchor="mm")
P.save(os.path.join(T, "movie_poster.png"))
S = Image.new("RGB", (1280, 1100), "#333"); 
for k, n in enumerate(("mayor", "vince", "mop", "teacher", "next", "credits", "title")): S.paste(Image.open(os.path.join(T, "movie_%s.png" % n)).resize((320, 240)), (k % 4 * 320, k // 4 * 240))
for k in range(0, 15, 4): S.paste(Image.open(os.path.join(T, "movie_worm", "%02d.jpg" % (k + 1))).resize((320, 240)), (k // 4 * 320, 480))
S.paste(P.resize((250, 366)), (0, 730)); S.save(os.path.join(C, "sheet.jpg"))
