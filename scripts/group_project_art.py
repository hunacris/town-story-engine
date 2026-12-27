"""Draws the posters and the font picker for "The Group Project" -> assets/textures/gp_*.png"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(R, "assets", "textures")
F = lambda s: ImageFont.truetype(os.path.join(R, "assets", "fonts", "Fredoka-var.ttf"), s)
M = lambda s: ImageFont.truetype(os.path.join(R, "assets", "fonts", "Montserrat-800.ttf"), s)
COL = ["#ff4d6d", "#ff9f1c", "#2ec4b6", "#7b2cbf", "#3a86ff", "#06a94d"]


def wobble(im, text, cx, y, size, seed=1, cols=COL, max_w=None):
    """Finn's font: every letter its own colour, size and tilt."""
    r = random.Random(seed)
    f = F(size)
    f.set_variation_by_axes([700, 100]) if hasattr(f, "set_variation_by_axes") else None
    ws = [f.getlength(c) * 1.02 + size * .05 for c in text]
    k = min(1.0, (max_w or 1e9) / sum(ws))
    if k < 1:
        return wobble(im, text, cx, y, int(size * k), seed, cols)
    x = cx - sum(ws) / 2
    for i, c in enumerate(text):
        t = Image.new("RGBA", (size * 2, size * 2))
        d = ImageDraw.Draw(t)
        d.text((size, size), c, font=f, fill=cols[i % len(cols)], anchor="mm", stroke_width=max(2, size // 16), stroke_fill="#1d1d2b")
        t = t.rotate(r.uniform(-16, 16), resample=Image.BICUBIC)
        im.paste(t, (int(x + ws[i] / 2 - size), int(y - size + r.uniform(-.1, .1) * size)), t)
        x += ws[i]


def paper(seed):
    im = Image.new("RGB", (1200, 1050), "#fff8e4")
    d = ImageDraw.Draw(im)
    for x in range(0, 1200, 60):
        d.line((x, 0, x, 1050), fill="#e6eef7", width=3)
    for y in range(0, 1050, 60):
        d.line((0, y, 1200, y), fill="#e6eef7", width=3)
    c = COL[seed % len(COL)]
    for i in range(40):                      # scalloped border
        for (x, y) in ((i * 31, 0), (i * 31, 1050)):
            d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=c)
    for i in range(36):
        for (x, y) in ((0, i * 31), (1200, i * 31)):
            d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=c)
    return im, d


def volcano(d, x, y, s):
    d.polygon([(x - 190 * s, y), (x - 50 * s, y - 250 * s), (x + 50 * s, y - 250 * s), (x + 190 * s, y)], fill="#8a5a3c", outline="#1d1d2b", width=8)
    d.polygon([(x - 50 * s, y - 250 * s), (x + 50 * s, y - 250 * s), (x + 85 * s, y - 120 * s), (x + 40 * s, y - 170 * s), (x + 5 * s, y - 60 * s),
               (x - 35 * s, y - 170 * s), (x - 80 * s, y - 130 * s)], fill="#ff5a1f", outline="#1d1d2b", width=6)
    for a in range(-60, 61, 30):
        r = 95 * s
        ex, ey = x + math.sin(math.radians(a)) * r * 1.3, y - 260 * s - math.cos(math.radians(a)) * r
        d.ellipse((ex - 18 * s, ey - 18 * s, ex + 18 * s, ey + 18 * s), fill="#ffb020", outline="#1d1d2b", width=4)


def tree(d, x, y, s):
    d.rectangle((x - 12 * s, y - 40 * s, x + 12 * s, y), fill="#7a4a26")
    d.polygon([(x - 60 * s, y - 35 * s), (x, y - 170 * s), (x + 60 * s, y - 35 * s)], fill="#2fa84f", outline="#1d1d2b", width=5)


def dino(d, x, y, s):
    g = "#3fae5a"
    d.ellipse((x - 110 * s, y - 150 * s, x + 90 * s, y - 30 * s), fill=g)
    d.polygon([(x - 90 * s, y - 110 * s), (x - 230 * s, y - 40 * s), (x - 70 * s, y - 50 * s)], fill=g)
    d.rounded_rectangle((x + 45 * s, y - 270 * s, x + 90 * s, y - 80 * s), 20, fill=g)
    d.ellipse((x + 35 * s, y - 310 * s, x + 170 * s, y - 230 * s), fill=g)
    d.ellipse((x + 95 * s, y - 295 * s, x + 115 * s, y - 275 * s), fill="#111111")
    for lx in (-70, 30):
        d.rectangle((x + lx * s, y - 60 * s, x + (lx + 34) * s, y), fill=g)


def dashed(d, x, y, w, h, c="#ff4d6d"):
    """A dashed outline of a blocky person."""
    pts = [(-.5, 0), (-.5, .42), (-1, .42), (-1, .78), (-.3, .78), (-.3, 1), (.3, 1), (.3, .78), (1, .78), (1, .42), (.5, .42), (.5, 0), (-.5, 0)]
    pts = [(x + a * w / 2, y - b * h) for a, b in pts]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / 34))
        for i in range(n):
            a, b = i / n, (i + .6) / n
            d.line((x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b), fill=c, width=12)


im, d = paper(5); dino(d, 235, 930, .95); dino(d, 1010, 930, .62); tree(d, 930, 560, .9); wobble(im, "DINOSAURS", 600, 135, 190, 3, max_w=1060); im.save(T + "/gp_dino.png")
im, d = paper(1); volcano(d, 600, 640, .85); wobble(im, "VOLCANOES", 600, 135, 190, 5, max_w=1060); dashed(d, 285, 900, 330, 480); dashed(d, 915, 900, 330, 480)
wobble(im, "FINN?", 285, 965, 90, 7); wobble(im, "MAYA?", 915, 965, 90, 8); im.save(T + "/gp_maybe.png")
im, d = paper(0); volcano(d, 200, 900, .8); tree(d, 1080, 940, 1.0); tree(d, 975, 950, .7); wobble(im, "VOLCANOES", 600, 115, 160, 5, max_w=1000)
wobble(im, "VINCE", 600, 935, 150, 11); im.save(T + "/gp_vince.png")
im = Image.new("RGB", (1200, 860), "#f4f7ff"); d = ImageDraw.Draw(im); d.rectangle((0, 0, 1200, 120), fill="#3a86ff"); d.text((40, 60), "PICK A FONT", font=M(64), fill="#ffffff", anchor="lm")
for i, f in enumerate((M(120), F(130))):
    d.text((80, 215 + i * 175), "Volcano", font=f, fill="#a5adbf", anchor="lm")
d.rounded_rectangle((35, 500, 1165, 830), 40, fill="#fff3b0", outline="#ff9f1c", width=14)
wobble(im, "Volcano", 540, 665, 200, 5, max_w=880); d.line((1010, 680, 1050, 730, 1130, 600), fill="#06a94d", width=30, joint="curve"); im.save(T + "/gp_font.png")
