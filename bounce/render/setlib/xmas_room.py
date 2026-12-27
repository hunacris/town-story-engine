"""xmas_room: a living room at Christmas: tree on screen-left, fireplace, presents, garland."""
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
    B.box((0, -Y + .05, 1.4 if not hole else 1.0), (2 * X, .15, 2.8 if not hole else 2.0), low)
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
    X, Y, H = 17.0, 12.0, 12.0
    plane("xm_floor", -X - 30, -Y - 30, X + 30, Y + 30, 0.0, _noise_mat("xm_planks", "#b97a48", "#a96b3c", scale=6.0, rough=.5, bump=.08, detail=2))
    cs = ("#e0242c", "#ffd23f", "#3a86ff", "#ffffff", "#2ec27e")
    col = [mat("xm_c%d" % i, c, .4) for i, c in enumerate(cs)]
    glow = [emit_mat("xm_g%d" % i, c, 3.0) for i, c in enumerate(cs)]
    leaf = mat("xm_leaf", "#1f7a3f", .8)

    def back(B):
        for i in range(34):
            x = -X + .5 + i
            B.box((x, -Y + .3, 10.7 + .4 * math.sin(i * .9)), (1.1, .4, .6), leaf)
            B.box((x, -Y + .6, 10.3 + .4 * math.sin(i * .9)), (.3, .3, .3), glow[i % 5])
        B.box((5, -Y + .6, 3.0), (9, 1.2, 6.0), mat("xm_brick", "#a84a35", .8))
        B.box((5, -Y + 1.2, 2.2), (5.4, .2, 4.0), mat("xm_dark", "#1a1210", .9))
        B.box((5, -Y + 1.35, 1.2), (3.6, .2, 1.8), emit_mat("xm_fire", "#ff8a1f", 4.0))
        B.box((5, -Y + 1.0, 6.2), (10, 2.0, .5), mat("trim", "#ffffff", .5))
        for i in range(4):
            B.box((2.3 + i * 1.8, -Y + 1.6, 5.1), (.7, .3, 1.5), col[0])
            B.box((2.3 + i * 1.8, -Y + 1.6, 5.9), (.8, .35, .4), col[3])
    _walls("xm", X, Y, H, "#f3d7a0", "#9c3b2e", back)
    T = Batch("xm_tree")
    T.cone((-14.0, -9.6, 0), .6, .6, 1.6, mat("xm_trunk", "#6b4426", .8))
    for i in range(5):
        T.cone((-14.0, -9.6, 1.2 + i * 1.7), 3.6 - i * .62, 1.5 - i * .3, 2.2, leaf, sides=14)
        for j in range(9 - i):
            a = j * 2 * math.pi / (9 - i) + i
            r = 3.3 - i * .62
            T.box((-14.0 + r * math.cos(a), -9.6 + r * math.sin(a), 1.6 + i * 1.7), (.45, .45, .45), glow[(i + j) % 5])
    T.box((-14.0, -9.6, 10.6), (.9, .9, .9), emit_mat("xm_star", "#ffe14d", 5.0), yaw=45)
    for i, (x, y, s) in enumerate(((-15.6, -5.6, 1.8), (-9.4, -11, 1.4), (13.5, -10.6, 2.2), (15.6, -9, 1.5))):
        T.box((x, y, s / 2), (s, s, s), col[i % 3], yaw=i * 17)
        T.box((x, y, s / 2), (s + .05, s * .2, s + .05), col[3], yaw=i * 17)
        T.box((x, y, s / 2), (s * .2, s + .05, s + .05), col[3], yaw=i * 17)
    T.build()
    K.area_light((0, 0, H - .4), (11.0, 9.0), 1200.0, "#ffe9c8", shadow=True, square=True)
