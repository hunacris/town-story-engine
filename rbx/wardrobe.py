"""The house wardrobe: original clothes, drawn by code (no catalog shirts or pants).

A character's recipe (avatars_classic/<name>.json) says what they wear:

  "wardrobe": {"top": {...}, "bottom": {...}}      see OUTFITS in tools/house_style.py for every option in use
  "recolor":  {"<accessory id>": {"tint": "#6B3E26"} | {"hue": 40} | {"sethue": 25}}

top:    color, sleeve_color, sleeves (long/short/none), trim, neck (crew/v/collar/hood), pattern, emblem, inner (open
        jacket over a shirt), lapel, zip, buttons, pocket, tie, belt, apron, vest, straps, sash, strap, fur, coat
bottom: color, length (long/shorts/skirt/longskirt), pattern, stripe, cuff, patch, socks, shoes, sole
pattern: {type: stripes/pinstripe/check/argyle/dots/band/yoke/zigzag/diagonal, color, on: all/body/sleeves}
"""
import numpy as np
from PIL import Image

SS = 2                      # paint at twice the size, then shrink: smooth edges
TOP_PARTS = ("Torso", "Left Arm", "Right Arm")
LEG_PARTS = ("Left Leg", "Right Leg")


def rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)])


def shade(c, k):
    c = np.asarray(c, dtype=float)
    return c * (1 + k) if k < 0 else c + (1 - c) * k


def polygon(x, y, pts):
    inside = np.zeros(len(x), dtype=bool)
    for (xa, ya), (xb, yb) in zip(pts, pts[1:] + pts[:1]):
        if ya != yb:
            inside ^= ((ya > y) != (yb > y)) & (x < (xb - xa) * (y - ya) / (yb - ya) + xa)
    return inside


def emblem(kind, x, y):
    """Mask of a small shape; x, y run from -1 to 1 across it."""
    r, a = np.hypot(x, y), np.arctan2(x, y)
    if kind == "star":
        pts = [(np.sin(i * np.pi / 5) * (1 if i % 2 == 0 else .45), np.cos(i * np.pi / 5) * (1 if i % 2 == 0 else .45))
               for i in range(10)]
        return polygon(x, y, pts)
    if kind == "heart":
        u, v = x * 1.2, y * 1.2 + .1
        return (u * u + v * v - 1) ** 3 - u * u * v ** 3 < 0
    if kind == "moon":
        return (r < 1) & (np.hypot(x - .45, y - .25) > .8)
    if kind == "bolt":
        return polygon(x, y, [(.15, 1), (-.6, -.1), (-.05, -.1), (-.25, -1), (.6, .2), (.05, .2), (.5, 1)])
    if kind == "sun":
        return (r < .52) | ((r > .64) & (r < 1) & (np.cos(a * 8) > .45))
    if kind == "flower":
        return (r < .62 + .36 * np.cos(a * 5)) & (r > .2)
    if kind == "mountain":
        return polygon(x, y, [(-1, -.7), (-.35, .6), (0, 0), (.3, .4), (1, -.7)])
    if kind == "envelope":
        box = (np.abs(x) < 1) & (np.abs(y) < .65)
        return box & (np.abs(y - (.65 - .85 * (1 - np.abs(x)))) > .1)
    if kind == "slice":
        tri = polygon(x, y, [(-.8, .6), (.8, .6), (0, -1)])
        holes = (np.hypot(x + .25, y - .2) < .17) | (np.hypot(x - .3, y - .25) < .15) | (np.hypot(x, y + .3) < .15)
        return (tri & ~holes) | ((np.abs(x) < .9) & (y > .7) & (y < 1))
    if kind == "cross":
        return ((np.abs(x) < .32) & (np.abs(y) < 1)) | ((np.abs(y) < .32) & (np.abs(x) < 1))
    if kind == "orbit":
        return (r < .42) | (np.abs(np.hypot(x * .75 + y * .55, (y * .8 - x * .6) * 2.6) - .95) < .13)
    return r < 1


def pattern(out, p, u, y, base):
    c = rgb(p["color"])
    t = p["type"]
    s = p.get("size", .25)
    if t == "stripes":
        m = np.mod(y + 1.0, s * 2) < s * p.get("fill", 1.0)
    elif t == "pinstripe":
        m = np.mod(u + 1.0, s) < .022
    elif t == "check":
        a, b = np.mod(u + 1.06, s) < s * .32, np.mod(y + 1.0, s) < s * .32
        out[a ^ b] = (c + base) / 2
        m = a & b
    elif t == "argyle":
        a, b = u / s, y / (s * 1.5)
        m = (np.mod(np.floor(a + b), 2) == 0) & (np.mod(np.floor(a - b), 2) == 0)
    elif t == "dots":
        row = np.floor(y / s)
        m = np.hypot(np.mod(u + (row % 2) * s / 2, s) - s / 2, np.mod(y, s) - s / 2) < s * .2
    elif t == "flowers":
        row = np.floor(y / s)
        m = emblem("flower", (np.mod(u + (row % 2) * s / 2, s) - s / 2) / (s * .34), (np.mod(y, s) - s / 2) / (s * .34))
    elif t == "band":
        at, w = p.get("at", .1), p.get("width", .2)
        m = np.abs(y - at) < w
        if p.get("edge"):
            out[np.abs(y - at) < w + .06] = rgb(p["edge"])
    elif t == "yoke":
        m = y > p.get("at", .3)
    elif t == "zigzag":
        m = np.abs(y - p.get("at", .2) - .09 * (np.abs(np.mod(u / .25, 2) - 1) * 2 - 1)) < p.get("width", .06)
    elif t == "diagonal":
        m = np.abs(y - u * .8 - p.get("at", 0)) < p.get("width", .14)
    else:
        raise ValueError("unknown pattern %r" % t)
    out[m] = c


def patterns(S):
    p = S.get("pattern") or []
    return [p] if isinstance(p, dict) else p


def paint_top(part, x, y, z, nx, ny, nz, t, skin):
    out = np.tile(rgb(t["color"]), (len(x), 1))
    base = rgb(t["color"])
    trim = rgb(t["trim"]) if t.get("trim") else shade(base, -.25)
    front, back, side = nz < -.5, nz > .5, np.abs(ny) < .5
    u = np.where(np.abs(nx) > .5, z, x)
    if part != "Torso":
        base = rgb(t.get("sleeve_color", t["color"]))
        out[:] = base
        cut = {"long": -.62, "short": .22, "none": 2.0}[t.get("sleeves", "long")]
        for p in patterns(t):
            if p.get("on", "all") in ("all", "sleeves"):
                pattern(out, p, u, y, base)
        if t.get("fur"):
            out[(y < cut + .24)] = rgb(t["fur"])
        else:
            out[y < cut + .11] = trim
        if t.get("elbow"):
            out[back & (np.hypot(x / .26, (y + .12) / .3) < 1)] = rgb(t["elbow"])
        if t.get("shoulder"):
            out[(y > .78)] = rgb(t["shoulder"])
        out[(y < cut)] = skin
        out[ny < -.5] = skin
        if t.get("gloves"):
            out[(y < -.62) | (ny < -.5)] = rgb(t["gloves"])
        return out

    ax = np.abs(x)
    for p in patterns(t):
        if p.get("on", "all") in ("all", "body"):
            pattern(out, p, u, y, base)
    vest = t.get("vest")
    if vest:                                                   # sleeveless knit or waistcoat over the shirt
        v = rgb(vest["color"])
        m = ~(front & (ax < (y - .15) * .62)) & (ny < .5)
        lay = np.tile(v, (len(x), 1))
        for p in patterns(vest):
            pattern(lay, p, u, y, v)
        out[m] = lay[m]
        out[front & (np.abs(ax - (y - .15) * .62) < .045) & (y > .12)] = shade(v, -.3)
    if t.get("apron"):
        ap = rgb(t["apron"])
        out[front & (((ax < .56) & (y < .45)) | ((np.abs(ax - .48) < .07) & (y >= .45)))] = ap
        out[front & (np.abs(ax - .56) < .025) & (y < .45)] = shade(ap, -.2)
        out[front & (ax < .56) & (np.abs(y - .43) < .03)] = shade(ap, -.2)
        out[~front & side & (np.abs(y + .25) < .06)] = ap
        out[front & (ax < .34) & (np.abs(y + .3) < .02)] = shade(ap, -.25)
    inner = t.get("inner")
    if inner:                                                  # open jacket: shirt shows down the middle
        w = np.where(y > 0, .24 + .22 * y, .24 + .05 * -y)
        out[front & (ax < w + .05)] = trim
        m = front & (ax < w)
        lay = np.tile(rgb(inner), (len(x), 1))
        if t.get("inner_pattern"):
            pattern(lay, t["inner_pattern"], u, y, rgb(inner))
        out[m] = lay[m]
    if t.get("lapel"):
        lp = rgb(t["lapel"])
        edge = np.clip((y + .1) * .5, 0, 1)
        out[front & (ax < edge + .17) & (y > -.1)] = lp
        out[front & (ax < edge) & (y > -.1)] = rgb(t.get("shirt", "#F4F1EA"))
        out[front & (ax < .018) & (y <= -.1)] = shade(base, -.4)
    if t.get("tie"):
        w = np.where(y > .62, .1, .055 + (.62 - y) * .075)
        out[front & (ax < w) & (y < .8) & (y > (-.1 if t.get("lapel") else -.45))] = rgb(t["tie"])
        out[front & (ax < .1) & (np.abs(y - .62) < .015)] = shade(rgb(t["tie"]), -.4)
    if t.get("bowtie"):
        out[front & (ax < .26) & (np.abs(y - .62) < .04 + ax * .38)] = rgb(t["bowtie"])
        out[front & (ax < .06) & (np.abs(y - .62) < .07)] = shade(rgb(t["bowtie"]), -.35)
    if t.get("zip"):
        out[front & (ax < .045)] = shade(base, -.35)
        out[front & (ax < .02)] = rgb(t["zip"])
    for by in (.42, .08, -.26, -.6):
        if t.get("buttons"):
            for bx in ((-.2, .2) if t.get("double") else (0,)):
                out[front & (np.hypot(x - bx, y - by) < .055)] = rgb(t["buttons"])
    if t.get("pocket"):
        pc = rgb(t["pocket"])
        if t.get("neck") == "hood":                            # kangaroo pocket
            pm = front & (y < -.32) & (y > -.8) & (ax < .62 - np.clip(y + .56, 0, 1) * .7)
            pe = front & (y < -.29) & (y > -.83) & (ax < .65 - np.clip(y + .56, 0, 1) * .7) & ~pm
        else:                                                  # two patch pockets
            pm = front & (np.abs(ax - .6) < .2) & (np.abs(y + .5) < .2)
            pe = front & (np.abs(ax - .6) < .225) & (np.abs(y + .5) < .225) & ~pm
        out[pm] = pc
        out[pe] = shade(pc, -.35)
    if t.get("straps"):                                        # dungaree bib and straps
        s = rgb(t["straps"])
        out[(front | back) & (np.abs(ax - .5) < .1)] = s
        out[(front & (ax < .6) & (y < .3)) | (side & (y < -.3))] = s
        out[front & (np.hypot(ax - .5, y - .2) < .065)] = rgb("#F2C94C")
        out[front & (ax < .28) & (np.abs(y - .08) < .015)] = shade(s, -.3)
    if t.get("sash"):
        sa = rgb(t["sash"])
        d = np.where(back, -x, x)
        m = (front | back) & (np.abs(y - d * .95) < .17)
        out[(front | back) & (np.abs(y - d * .95) < .21)] = shade(sa, -.3)
        out[m] = sa
    if t.get("strap"):                                         # shoulder-bag strap
        d = np.where(back, x, -x)
        out[(front | back) & (np.abs(y - d) < .1)] = rgb(t["strap"])
    if t.get("fur"):
        fur = rgb(t["fur"])
        out[front & (ax < .13)] = fur
        out[side & (y < -.78)] = fur
    if t.get("belt"):
        out[side & (np.abs(y + .55) < .11)] = rgb(t["belt"])
        bk = rgb(t.get("buckle", "#F2C94C"))
        out[front & (ax < .18) & (np.abs(y + .55) < .15)] = bk
        out[front & (ax < .1) & (np.abs(y + .55) < .07)] = rgb(t["belt"])
    e = t.get("emblem")
    if e:
        ex, ey = e.get("at", (0, .1))
        sz = e.get("size", .28)
        if e.get("disc"):
            out[front & (np.hypot(x - ex, y - ey) < sz * 1.35)] = rgb(e["disc"])
        out[front & emblem(e["kind"], (x - ex) / sz, (y - ey) / sz)] = rgb(e["color"])
    if not t.get("fur") and not t.get("straps"):
        out[side & (y < -.88)] = trim
    # necklines go on last
    neck = t.get("neck", "crew")
    if neck == "fur":
        out[(y > .74) & side] = rgb(t["fur"])
        out[ny > .5] = rgb(t["fur"])
    elif neck == "v":
        out[front & (ax < (y - .36) * .62 + .07) & (y > .3)] = trim
        out[front & (ax < (y - .42) * .62)] = skin
    elif neck == "collar":
        col = rgb(t.get("collar", t.get("trim", t["color"])))
        out[front & (ax < .52) & (y > .66 + .5 * np.abs(ax - .26)) & (ax > .02)] = col
        out[front & (ax < .56) & (np.abs(y - .635 - .5 * np.abs(ax - .26)) < .025) & (ax > .02)] = shade(col, -.3)
        if not t.get("tie") and not t.get("bowtie"):
            out[front & (ax < (y - .7) * .6)] = skin
        out[back & (ax < .55) & (y > .8)] = col
    elif neck == "hood":
        out[front & (y > .52 + .42 * (ax / .62) ** 2) & (ax < .66)] = shade(base, -.18)
        out[front & (y > .66 + .3 * (ax / .5) ** 2) & (ax < .5)] = skin
        out[back & (ax < .62) & (y > .25 + .45 * (ax / .62) ** 4)] = shade(base, -.14)
        for sx in (-.17, .17):
            out[front & (np.abs(x - sx) < .025) & (y < .6) & (y > .22)] = rgb(t.get("cord", "#F7F4EC"))
            out[front & (np.abs(x - sx) < .04) & (np.abs(y - .2) < .04)] = trim
    elif neck == "zigzag":                                     # elf collar
        tip = .42 + .3 * np.abs(np.mod(x / .25, 2) - 1)
        out[(front | back) & (y > tip)] = trim
        out[(np.abs(nx) > .5) & (y > .42 + .3 * np.abs(np.mod(z / .25, 2) - 1))] = trim
    elif not t.get("lapel"):
        out[front & (ax < .56) & (y > .72 + .75 * ax ** 2)] = trim
        out[front & (ax < .5) & (y > .8 + .75 * ax ** 2)] = skin
    return out


def paint_leg(part, x, y, z, nx, ny, nz, b, skin):
    base = rgb(b["color"])
    out = np.tile(base, (len(x), 1))
    front, back, sides = nz < -.5, nz > .5, np.abs(nx) > .5
    u = np.where(sides, z, x)
    for p in patterns(b):
        pattern(out, p, u, y, base)
    outer = (nx < -.5) if part == "Left Leg" else (nx > .5)
    length = b.get("length", "long")
    if length == "long":
        out[front & (np.abs(y - .74 - .25 * np.abs(x)) < .016)] = shade(base, -.3)      # pocket line
        if b.get("seam", True):
            out[sides & (np.abs(z) < .014)] = shade(base, -.25)
    if b.get("stripe"):
        out[outer & (np.abs(z) < .13)] = rgb(b["stripe"])
    if b.get("patch") and part == b.get("patch_leg", "Left Leg"):
        m = front & (np.abs(x) < .25) & (np.abs(y + .05) < .2)
        out[m] = rgb(b["patch"])
        out[m & ((np.abs(x) > .21) | (np.abs(y + .05) > .16)) & (np.mod((x + y) * 14, 2) < 1)] = rgb("#F7F4EC")
    cut = {"long": -.66, "longskirt": -.5, "shorts": .12, "skirt": .3}[length]
    hem = rgb(b["cuff"]) if b.get("cuff") else shade(base, -.25)
    out[y < cut + (.13 if b.get("cuff") else .05)] = hem
    leg = y < cut
    out[leg] = skin
    if b.get("socks"):
        top = b.get("sock_top", -.4)
        out[leg & (y < top)] = rgb(b["socks"])
        out[leg & (np.abs(y - top + .05) < .035)] = rgb(b.get("sock_band", b["socks"]))
    shoe, sole = rgb(b.get("shoes", "#F2F2F2")), rgb(b.get("sole", "#FFFFFF"))
    st = -.45 if b.get("boots") else -.68
    out[y < st] = shoe
    if b.get("boots"):
        out[np.abs(y - st + .05) < .05] = rgb(b.get("boot_trim", b["shoes"]))
    else:
        for ly in (-.73, -.79):
            out[front & (np.abs(x) < .16) & (np.abs(y - ly) < .014)] = sole
        out[front & (y < -.84)] = shade(shoe, .25)
    out[y < -.92] = sole
    out[ny < -.5] = shade(sole, -.5)
    out[ny > .5] = base
    return out


def paint(atlas, parts, top=None, bottom=None, skin="#F5CDB0"):
    """Draw clothes over a body picture. parts = avatar.json's parts (shapes and where each one sits in the picture)."""
    W, H = atlas.size[0] * SS, atlas.size[1] * SS
    img = np.asarray(atlas.convert("RGB").resize((W, H), Image.LANCZOS), dtype=np.float32) / 255.0
    img = img.copy()
    filled = np.zeros((H, W), dtype=bool)
    sk = rgb(skin)
    jobs = [(p, paint_top, top) for p in TOP_PARTS if top] + [(p, paint_leg, bottom) for p in LEG_PARTS if bottom]
    for part, fn, spec in jobs:
        m = parts[part]
        V, N = np.array(m["verts"]), np.array(m["normals"])
        P = np.array(m["uvs"]) * np.array([W, H])
        for f in m["faces"]:
            (x0, y0), (x1, y1), (x2, y2) = P[f[0]], P[f[1]], P[f[2]]
            area = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
            if abs(area) < 1e-9:
                continue
            pad = 6
            xa, xb = int(min(x0, x1, x2)) - pad, int(max(x0, x1, x2)) + pad
            ya, yb = int(min(y0, y1, y2)) - pad, int(max(y0, y1, y2)) + pad
            xa, ya, xb, yb = max(xa, 0), max(ya, 0), min(xb, W), min(yb, H)
            gx, gy = np.meshgrid(np.arange(xa, xb) + .5, np.arange(ya, yb) + .5)
            w1 = ((gx - x0) * (y2 - y0) - (x2 - x0) * (gy - y0)) / area
            w2 = ((x1 - x0) * (gy - y0) - (gx - x0) * (y1 - y0)) / area
            w0 = 1 - w1 - w2
            low = np.minimum(np.minimum(w0, w1), w2)
            sub = filled[ya:yb, xa:xb]
            exact = low >= -1e-6
            # a thin border outside each face stops seams, but never paints over a neighbouring face
            edge = min(.35, 5.0 / max(np.sqrt(abs(area)), 1))
            mask = exact | ((low >= -edge) & ~sub)
            if not mask.any():
                continue
            b = np.stack([w0[mask], w1[mask], w2[mask]], 1)
            pos = b @ V[list(f)]
            nrm = N[list(f)].mean(0)
            k = len(pos)
            x, y, z = pos.T
            col = fn(part, x, y, z, np.full(k, nrm[0]), np.full(k, nrm[1]), np.full(k, nrm[2]), spec, sk)
            half = 1.0 if part == "Torso" else .5
            across = np.abs(z) / .5 if abs(nrm[0]) > .5 else np.abs(x) / half
            light = 1 - .11 * (1 - (y + 1) / 2) - (.05 if abs(nrm[0]) > .5 else 0) - .10 * np.clip(across, 0, 1) ** 6
            folds = np.sin(y * 7 + x * 3 + z * 3) * np.sin(x * 5 - y * 2 + z * 4)
            col = col * (light + .022 * folds)[:, None]
            yy, xx = np.nonzero(mask)
            img[yy + ya, xx + xa] = col
            sub[exact] = True
    out = Image.fromarray((np.clip(img, 0, 1) * 255 + .5).astype(np.uint8), "RGB")
    return out.resize(atlas.size, Image.LANCZOS).convert("RGBA")


def recolor(im, how):
    """Change a hair/hat picture's colour. tint: one colour, keeps the strands. hue: turn every colour round the wheel.
    sethue: give every coloured part the same hue (white, grey and black stay)."""
    im = im.convert("RGBA")
    a = im.getchannel("A")
    if "tint" in how:
        L = np.asarray(im.convert("L"), dtype=float) / 255
        lo, hi = np.percentile(L, 3), np.percentile(L, 97)
        k = np.clip((L - lo) / max(hi - lo, .12), 0, 1) if how.get("strands", True) else np.full(L.shape, .5)
        rgb_ = rgb(how["tint"])[None, None] * (.72 + .5 * k)[:, :, None]
        res = Image.fromarray((np.clip(rgb_, 0, 1) * 255).astype(np.uint8), "RGB")
    else:
        h, s, v = im.convert("RGB").convert("HSV").split()
        ha = np.asarray(h, dtype=int)
        ha = (ha + int(how["hue"] * 256 / 360)) % 256 if "hue" in how else np.full(ha.shape, int(how["sethue"] * 256 / 360))
        res = Image.merge("HSV", (Image.fromarray(ha.astype(np.uint8), "L"), s, v)).convert("RGB")
    res.putalpha(a)
    return res
