"""Draws the giant phone's screens for "I AGREE" (assets/textures/terms_*.png)."""
import os, random
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(R, "assets", "textures")
W, H = 750, 1334
def font(s):
    f = ImageFont.truetype(os.path.join(R, "assets", "fonts", "Fredoka-var.ttf"), s)
    f.set_variation_by_axes([700, 100]) if len(f.get_variation_axes()) == 2 else f.set_variation_by_axes([700])
    return f
def fit(d, t, y, size, col, w=W - 80):
    while d.textlength(t, font=font(size)) > w: size -= 4
    d.text((W / 2, y), t, font=font(size), fill=col, anchor="mm")
def lines(d, y0, y1, seed=1, gap=26):
    r = random.Random(seed); y = y0
    while y < y1:
        x = 50
        end = W - 50 if r.random() > .2 else r.randint(250, 550)
        while x < end:
            w = min(r.randint(25, 95), end - x); d.rounded_rectangle((x, y, x + w, y + 11), 5, fill="#a3adbd"); x += w + 12
        y += gap
def screen(name, head, big=(), bg="#ffffff", bar="#1d4ed8", button=None, filler=True, pressed=False, seed=1):
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 190), fill=bar); fit(d, head, 105, 84, "#ffffff")
    n = len(big); y = 230
    bot = H - 230 if button else H - 40
    if n:
        bh = sum(s for _, s, _ in big) * 1.12 + 70; top = (y + bot) / 2 - bh / 2
        if filler: lines(d, y, top - 25, seed); lines(d, top + bh + 25, bot, seed + 1)
        d.rounded_rectangle((28, top, W - 28, top + bh), 40, fill="#fff3b0", outline="#f59e0b", width=9)
        cy = top + 35
        for t, s, c in big: fit(d, t, cy + s * .56, s, c, W - 110); cy += s * 1.12
    elif filler: lines(d, y, bot, seed)
    if button:
        c = "#15803d" if pressed else "#22c55e"
        if not pressed: d.rounded_rectangle((60, H - 178, W - 60, H - 38), 60, fill="#14532d")
        o = 0 if pressed else -12
        d.rounded_rectangle((60, H - 178 + o, W - 60, H - 38 + o), 60, fill=c); fit(d, button, H - 108 + o, 96, "#ffffff", W - 180)
    im.save(os.path.join(T, "terms_%s.png" % name))
K, RD, G = "#111827", "#dc2626", "#15803d"
screen("agree", "TERMS", button="I AGREE")
screen("agreed", "TERMS", button="I AGREE", pressed=True)
screen("light", "APP STORE", [("FREE", 170, RD), ("FLASHLIGHT", 120, K)], button="I AGREE", filler=False, bar="#0f172a", bg="#fef9c3")
screen("font", "FONTS", [("FREE", 170, RD), ("BOUNCY", 130, K), ("FONT", 170, K)], button="I AGREE", filler=False, bar="#be185d", bg="#fce7f3")
screen("p47", "PAGE 47", [("YOU OWN", 130, K), ("1/2", 250, RD), ("A GOAT", 160, K)])
screen("p48", "PAGE 48", [("WEDDING", 140, K), ("TODAY", 160, K), ("6:00", 260, RD)], seed=4)
screen("late", "PAGE 48", [("LATE?", 190, RD), ("YOU = GOAT", 130, K), ("FOREVER", 160, RD)], seed=6)
screen("add", "TERMS", [("+", 260, G), ("ADD PAGE", 140, G)], seed=8)
screen("own", "PAGE 47", [("HALF: FINN", 120, G), ("HALF: ???", 130, RD)], seed=9)
screen("p49", "PAGE 49", [("VINCE", 200, RD), ("IS THE", 130, K), ("GOAT", 220, RD)], seed=11)
screen("new", "UPDATE", [("NEW", 230, RD), ("TERMS", 200, K)], button="I AGREE", bar="#7c3aed", seed=12)
screen("wall", "PAGE 9,041", seed=14, bar="#7c3aed")
screen("last", "LAST PAGE", [("YOU HAD", 150, K), ("8", 330, RD), ("DAYS", 180, K)], bar="#7c3aed", seed=15)
im = Image.new("RGB", (W, H), "#0f172a"); d = ImageDraw.Draw(im)
d.text((W - 50, 300), "80085", font=font(200), fill="#ffffff", anchor="rm") if False else d.text((W - 50, 300), "2+2", font=font(220), fill="#ffffff", anchor="rm")
for i, k in enumerate("C /*789-456+123=0  "[:0] or ["C", "%", "/", "x", "7", "8", "9", "-", "4", "5", "6", "+", "1", "2", "3", "="]):
    x, y = 100 + (i % 4) * 183, 560 + (i // 4) * 195
    d.ellipse((x - 80, y - 80, x + 80, y + 80), fill="#f59e0b" if i % 4 == 3 else "#475569"); d.text((x, y), k, font=font(90), fill="#ffffff", anchor="mm")
im.save(os.path.join(T, "terms_calc.png"))
