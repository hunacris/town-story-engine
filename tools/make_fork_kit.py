"""Pictures and faces for "Can You Microwave A Fork?": search bars, search pages, the dying phone, faces without eyebrows.
    python tools/make_fork_kit.py"""
import os
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T, FC = os.path.join(R, "assets", "textures"), os.path.join(R, "assets", "generated", "faces")
def font(s, w=600):
    f = ImageFont.truetype(os.path.join(R, "assets", "fonts", "Fredoka-var.ttf"), s)
    try: f.set_variation_by_axes([w, 100])
    except Exception:
        try: f.set_variation_by_axes([100, w])
        except Exception: pass
    return f
INK, BLUE = "#1f2937", "#2563eb"
def glass(d, x, y, r, c=BLUE, w=14):
    d.ellipse((x - r, y - r, x + r, y + r), outline=c, width=w); d.line((x + r * .7, y + r * .7, x + r * 1.7, y + r * 1.7), fill=c, width=w + 6)
BARS = dict(feet="why do my\nfeet smell", fish="do fish\nget thirsty", soup="is cereal\na soup", caps="HOW TO TURN OFF\nCAPS LOCK", none="? ? ?", finn="finn", pizza="pizza near me",
            pretty="am i the\npretty friend", fork="can you microwave\na fork", baby="my little\nstinky baby")
def fit(d, t, w, h, s0):
    s = s0
    while True:
        f = font(s); b = d.multiline_textbbox((0, 0), t, font=f, spacing=4, align="center")
        if b[2] - b[0] <= w and b[3] - b[1] <= h: return f
        s -= 4
for n, t in BARS.items():                                     # 1400 x 480, shown 7.0 x 2.4
    dark = n == "none"
    im = Image.new("RGB", (1400, 480), "#2a2d3a" if dark else "white"); d = ImageDraw.Draw(im)
    glass(d, 130, 215, 62, "#8b90a5" if dark else BLUE, 24)
    f = fit(d, t, 1090, 430, 250)
    d.multiline_text((810, 238), t, font=f, fill="#8b90a5" if dark else INK, anchor="mm", align="center", spacing=4)
    im.save(os.path.join(T, "fork_bar_%s.png" % n))
def page(n, t, sub, mic=False):                                # 1600 x 1000, shown 9.6 x 6
    im = Image.new("RGB", (1600, 1000), "white"); d = ImageDraw.Draw(im)
    d.text((800, 150), "LAST SEARCH" if not mic else "LISTENING...", font=font(120), fill=BLUE if not mic else "#dc2626", anchor="mm")
    d.rounded_rectangle((70, 270, 1530, 760), 120, outline="#94a3b8", width=12, fill="#f8fafc")
    if mic:
        d.rounded_rectangle((730, 320, 870, 570), 70, fill="#dc2626"); d.arc((680, 420, 920, 640), 0, 180, fill="#dc2626", width=24)
        d.line((800, 640, 800, 710), fill="#dc2626", width=24); d.line((720, 710, 880, 710), fill="#dc2626", width=24)
    else: d.multiline_text((800, 510), t, font=fit(d, t, 1330, 430, 210), fill=INK, anchor="mm", align="center", spacing=6)
    d.text((800, 875), sub, font=font(84, 500), fill="#64748b", anchor="mm")
    im.save(os.path.join(T, "fork_page_%s.png" % n))
page("teacher", "how to be\na teacher", "searched today, 7:58 AM"); page("mic", "", "say something!", True)
page("baby", "happy birthday\nmy little stinky baby", "saved as your name. forever.")
def phone(n, t, pc, dead=False):                               # 700 x 1240
    im = Image.new("RGB", (700, 1240), "#05060a" if dead else "#eef3ff"); d = ImageDraw.Draw(im)
    if dead:
        d.rounded_rectangle((180, 530, 500, 690), 26, outline="#ef4444", width=16); d.rectangle((505, 580, 530, 640), fill="#ef4444"); d.rectangle((204, 554, 226, 666), fill="#ef4444")
    else:
        d.rounded_rectangle((60, 70, 640, 330), 50, fill="#ef4444"); d.text((350, 200), pc, font=font(210), fill="white", anchor="mm")
        d.rounded_rectangle((40, 470, 660, 760), 90, fill="white", outline="#94a3b8", width=10); glass(d, 130, 605, 44, BLUE, 16)
        d.text((400, 612), t, font=font(210), fill=INK, anchor="mm")
        for r in range(3):
            for c in range(8 - r): d.rounded_rectangle((44 + r * 38 + c * 78, 850 + r * 118, 44 + r * 38 + c * 78 + 66, 850 + r * 118 + 98), 14, fill="#c3cde0")
    im.save(os.path.join(T, "fork_phone_%s.png" % n))
phone("one", "|", "1%"); phone("f", "f|", "1%"); phone("fi", "fi|", "1%"); phone("dead", "", "", True)
for n in "neutral worried sad shock sus blank smug terror teary cry happy joy scream talk love grin".split():      # eyebrows: gone
    im = Image.open(os.path.join(FC, n + ".png")).convert("RGBA"); W = im.width; k = W / 1024
    im.paste((0, 0, 0, 0), (0, 0, int(790 * k), int(322 * k)))
    so = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(so)
    for x, y, r, a in ((205, 690, 66, 90), (255, 735, 46, 110), (835, 660, 40, 90)): d.ellipse([v * k for v in (x - r, y - r * .6, x + r, y + r * .6)], fill=(45, 38, 36, a))
    Image.alpha_composite(so, im).save(os.path.join(FC, "nb_" + n + ".png"))
