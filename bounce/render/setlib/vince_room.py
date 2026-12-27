"""vince_room: Vince's room: dark purple, skull posters, but a pink heart blanket and plushies. A real window hole in the back wall (x 2.2..8.2, z 3.2..8.6) looks out at the night: someone can stand outside at y -12."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, _noise_mat


def _walls(pre, X, Y, H, wallc, lowc, back=None, left=None, right=None, hole=None):
    """Four cutaway walls and a ceiling. back/left/right(B) -> extra objects. hole = (x0, x1, z0, z1) in the back wall."""
    wall, low, trim = mat(pre + "_wall", wallc, .8), mat(pre + "_low", lowc, .7), mat("trim", "#ffffff", .5)
    B = Batch(pre + "_back")
    if hole:
        a, b, c, d = hole
        for x0, x1, z0, z1 in ((-X, a, 0, H), (b, X, 0, H), (a, b, 0, c), (a, b, d, H)):
            B.box(((x0 + x1) / 2, -Y - .25, (z0 + z1) / 2), (x1 - x0, .5, z1 - z0), wall)
    else:
        B.box((0, -Y - .25, H / 2), (2 * X, .5, H), wall)
    for x0, x1 in (((-X, hole[0]), (hole[1], X)) if hole and hole[2] < 1 else ((-X, X),)):      # a hole down to the floor = a doorway
        B.box(((x0 + x1) / 2, -Y + .05, 1.4 if not hole else 1.0), (x1 - x0, .15, 2.8 if not hole else 2.0), low)
    ex = (back(B) if back else None) or []
    cutaway(B.build() + ex, (0, -Y, 0), (0, 1, 0))
    for nm, c, s, p, n, f in (("front", (0, Y + .25), (2 * X, .5), (0, Y, 0), (0, -1, 0), None),
                              ("left", (-X - .25, 0), (.5, 2 * Y), (-X, 0, 0), (1, 0, 0), left),
                              ("right", (X + .25, 0), (.5, 2 * Y), (X, 0, 0), (-1, 0, 0), right)):
        B = Batch(pre + "_" + nm)
        B.box((c[0], c[1], H / 2), (s[0], s[1], H), wall)
        B.box((c[0], c[1], 1.4), (s[0] + .1, s[1] + .1, 2.8), low)
        ex = (f(B) if f else None) or []
        cutaway(B.build() + ex, p, n)
    C = Batch(pre + "_ceiling")
    C.box((0, 0, H + .2), (2 * X + 40, 2 * Y + 40, .4), mat("ceiling", "#fbf6ee", .8))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))


def build(rng, lk):
    X, Y, H = 12.0, 10.0, 10.5
    plane("vi_floor", -X - 20, -Y, X + 20, Y + 20, 0.0, _noise_mat("vi_floor", "#4a3a5c", "#54436a", scale=20.0, rough=.95, bump=.1))
    plane("vi_lawn", -60, -70, 60, -Y - .5, -.05, S.grass_mat())
    trim, blk = mat("trim", "#ffffff", .5), mat("vi_black", "#1c1a26", .6)
    pink, red = mat("vi_pink", "#ff8fc0", .8), mat("vi_red", "#e0243c", .5)

    def back(B):
        a, b, c, d = 2.2, 8.2, 3.2, 8.6
        for x in (a - .15, b + .15):
            B.box((x, -Y + .1, (c + d) / 2), (.4, .8, d - c + .8), trim)
        for z in (c - .15, d + .15):
            B.box(((a + b) / 2, -Y + .1, z), (b - a + .8, .8, .4), trim)
        for x in (a - 1.0, b + 1.0):
            B.box((x, -Y + .35, 5.9), (1.4, .4, 6.4), red)
        for x, c1 in ((-9.6, "#e0243c"), (-5.6, "#ffd23f"), (-1.6, "#3a86ff")):     # posters: BAD, NO FUN, GRRR
            B.box((x, -Y + .1, 6.9), (3.2, .12, 3.6), blk)
            B.box((x, -Y + .18, 5.55), (2.6, .06, .3), mat("vi_p", c1, .5))
        return [K.text(t, (x, -Y + .22, 7.2), .95, c1, emit=.5) for t, x, c1 in (("BAD", -9.6, "#e0243c"), ("GRRR", -5.6, "#ffd23f"), ("NO", -1.6, "#3a86ff"))]
    _walls("vi", X, Y, H, "#5d4a86", "#3d2f5e", back, hole=(2.2, 8.2, 3.2, 8.6))
    B = Batch("vi_bed")
    B.box((-X + 3.4, -3.0, .9), (6.4, 10.5, 1.8), blk)
    B.box((-X + 3.4, -3.0, 2.1), (6.0, 10.0, .8), trim)
    B.box((-X + 3.4, -1.6, 2.45), (6.2, 7.4, .3), pink)
    B.box((-X + 3.4, -7.0, 2.8), (4.0, 1.6, .8), mat("vi_pil", "#ffe3f0", .8))
    B.box((9.6, -1.0, 1.6), (3.0, 3.0, 3.2), blk)                      # night stand with a lamp
    B.box((9.6, -1.0, 3.8), (.5, .5, 1.2), trim)
    B.cone((9.6, -1.0, 4.3), 1.1, .7, 1.2, emit_mat("vi_lamp", "#ffcf8a", 3.0), sides=16)
    B.build()
    S.point((9.4, -.4, 5.2), "#ffbf78", 420.0, .6)
    K.area_light((0, 1.0, H - .4), (7.0, 6.0), 900.0, "#e4d8ff", shadow=True, square=True)
    S.point((5.2, -12.0 + 2.2, 7.6), "#bcd0ff", 220.0, .5)             # moonlight on whoever is at the window
