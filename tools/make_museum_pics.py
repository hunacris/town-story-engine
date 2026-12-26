"""Pictures for the camera roll museum (assets/textures/museum_*.png) from the photo shoot frames.
    python tools/make_museum_pics.py <folder with <i>/f/0020.png>"""
import os, random, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(R, "assets", "textures"); SRC = sys.argv[1]
rng = random.Random(5)
font = lambda s: ImageFont.truetype(os.path.join(R, "assets", "fonts", "Montserrat-800.ttf"), s)
sh = lambda i: Image.open(os.path.join(SRC, str(i), "f", "0020.png")).convert("RGB")
def sq(i, y0, n=540, x0=0): return sh(i).crop((x0, y0, x0 + n, y0 + n)).resize((512, 512), Image.LANCZOS)
def save(im, n): im.save(os.path.join(T, "museum_%s.png" % n)); print(n, im.size)
def wall(name, pics, cols, rows, cell=150, tilt=0, blur=0):
    g = 12; im = Image.new("RGB", (cols * cell + g, rows * cell + g), "#f7f2e6")
    for k in range(cols * rows):
        p = pics[k % len(pics)] if name != "finn" else pics[rng.randrange(len(pics))]
        if tilt:
            a = rng.uniform(-tilt, tilt); p = p.rotate(a, Image.BICUBIC).crop((70, 70, 442, 442))
        if blur and rng.random() < .5: p = p.filter(ImageFilter.GaussianBlur(rng.uniform(4, blur)))
        p = ImageEnhance.Brightness(p).enhance(rng.uniform(.92, 1.08)).resize((cell - g, cell - g), Image.LANCZOS)
        im.paste(p, (k % cols * cell + g, k // cols * cell + g))
    save(im, name)
fin = [sq(i, 305, 370, 65) for i in range(5)]
wall("finn", fin, 7, 9)
wall("mayor", [sq(i, 210, 500, 20) for i in range(6, 12)], 7, 9)
wall("turkey", [sq(i, 260) for i in range(12, 17)], 5, 8, 190, 14, 9)
def sandwich():
    im = Image.new("RGB", (512, 512), "#9ad1f0"); d = ImageDraw.Draw(im)
    d.rectangle((0, 360, 512, 512), fill="#b9773f"); d.ellipse((50, 340, 462, 430), fill="#ffffff"); d.ellipse((90, 350, 422, 412), fill="#e5e7eb")
    d.rounded_rectangle((110, 320, 402, 380), 22, fill="#d9984f"); d.rounded_rectangle((122, 326, 390, 366), 16, fill="#f6dba6")
    d.rounded_rectangle((100, 292, 412, 330), 12, fill="#e8788a"); d.polygon([(110, 292), (402, 292), (330, 322), (250, 296), (170, 326)], fill="#ffd23c")
    for x in range(100, 400, 36): d.ellipse((x, 262, x + 56, 304), fill="#58b947")
    d.rounded_rectangle((116, 246, 396, 276), 12, fill="#e23a32")
    d.rounded_rectangle((104, 160, 408, 256), 46, fill="#d9984f"); d.rounded_rectangle((122, 176, 390, 246), 34, fill="#efc27e")
    return im
wall("sandwich", [sandwich()], 7, 9)
def poster(p, top, bot, n):
    im = Image.new("RGB", (600, 820), "#111827"); im.paste(p.resize((540, 540)), (30, 130)); d = ImageDraw.Draw(im)
    d.text((300, 66), top, font=font(76), fill="#facc15", anchor="mm"); d.text((300, 745), bot, font=font(60), fill="#ffffff", anchor="mm"); save(im, n)
poster(fin[0], "THE WINK", "(ATTEMPT 1)", "poster")
def phone(p, n):
    im = Image.new("RGB", (540, 960), "#0b0d12"); im.paste(p.resize((540, 540)), (0, 150)); d = ImageDraw.Draw(im)
    d.text((270, 80), "Delete photo?", font=font(54), fill="#ffffff", anchor="mm")
    d.rounded_rectangle((60, 750, 480, 890), 60, fill="#ef4444"); d.text((270, 820), "DELETE", font=font(76), fill="#ffffff", anchor="mm"); save(im, "del_" + n)
phone(sq(12, 260), "turkey"); phone(sq(17, 330), "sunny"); phone(sq(18, 330), "mom"); phone(sq(19, 300), "finn"); phone(sandwich(), "sandwich")
# the front door: a giant phone showing the camera roll
im = Image.new("RGB", (540, 960), "#0b0d12"); d = ImageDraw.Draw(im); d.text((270, 70), "Camera Roll", font=font(62), fill="#ffffff", anchor="mm")
mix = fin + [sq(i, 210, 500, 20) for i in (6, 8)] + [sq(i, 260) for i in (12, 14)] + [sandwich(), sq(17, 330), sq(18, 330)]
for k in range(15): im.paste(mix[(k * 5) % len(mix)].resize((172, 162)), (6 + k % 3 * 178, 130 + k // 3 * 166))
save(im, "roll")
# the screenshots wing
chats = [("hey", "who is this", "ur mom"), ("i miss u", "wrong chat"), ("lol", "that was my", "dentist"), ("he liked it", "from 2019", "AAAAA"), ("do i look ok", "seen 3:04"), ("delete this", "never")]
im = Image.new("RGB", (5 * 200 + 12, 6 * 230 + 12), "#1f2937")
for k in range(30):
    c = Image.new("RGB", (188, 218), rng.choice(["#ffffff", "#0b0d12", "#f1f5f9"])); d = ImageDraw.Draw(c); d.rectangle((0, 0, 188, 26), fill="#94a3b8"); y = 38
    for j, t in enumerate(chats[(k * 7) % 6]):
        w = int(font(21).getlength(t)) + 18; x = 8 if j % 2 == 0 else 180 - w
        d.rounded_rectangle((x, y, x + w, y + 38), 16, fill="#cbd5e1" if j % 2 == 0 else "#3b82f6"); d.text((x + 9, y + 19), t, font=font(21), fill="#111827" if j % 2 == 0 else "#ffffff", anchor="lm"); y += 50
    im.paste(c, (12 + k % 5 * 200, 12 + k // 5 * 230))
save(im, "screens")
