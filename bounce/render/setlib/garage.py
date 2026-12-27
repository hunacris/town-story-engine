"""garage: dad's garage: roller door, tool wall, shelves, a tiny school desk (seat "desk")."""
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
    X, Y, H = 14.0, 10.0, 11.0
    plane("ga_floor", -X - 30, -Y - 30, X + 30, Y + 30, 0.0, _noise_mat("ga_floor", "#a9adb5", "#999da6", scale=8.0, rough=.6, bump=.05))
    col = [mat("ga_c%d" % i, c, .5) for i, c in enumerate(("#e63946", "#ffb703", "#3a86ff", "#2ec27e", "#8a5a33"))]
    grey, dark = mat("ga_metal", "#cfd6df", .3), mat("ga_dark", "#4b5563", .5)

    def back(B):                                   # peg board full of tools on the left, roller door on the right
        for i in range(8):
            B.box((7.0, -Y + .2, .65 + i * 1.12), (10.4, .25, 1.04), grey)
        B.box((-7.0, -Y + .15, 6.4), (10.6, .2, 5.6), mat("ga_peg", "#e8c48e", .8))
        for i in range(7):
            x = -11.4 + i * 1.5
            B.box((x, -Y + .4, 7.6), (.22, .2, 2.2), col[4])
            B.box((x, -Y + .45, 8.7), (.95 if i % 2 else .5, .3, .5), col[i % 4])
        for i in range(5):
            B.box((-11 + i * 2.0, -Y + .4, 4.9), (.9, .3, .9), col[(i + 2) % 4], yaw=0)

    def side(sx):
        def f(B):
            for z in (3.0, 5.6, 8.2):
                B.box((sx * (X - 1.0), -3.0, z), (2.0, 10.0, .25), col[4])
                for i in range(5):
                    B.box((sx * (X - 1.0), -7 + i * 2.0, z + .8), (1.3, 1.3, 1.3), col[(i + int(z)) % 4])
        return f
    _walls("ga", X, Y, H, "#dfe5ec", "#8fa3b8", back, side(-1), side(1))
    D = Batch("ga_desk")
    wood = mat("ga_wood", "#e0a868", .5)
    D.box((0, -1.2, 1.35), (1.8, 1.8, .3), col[2])
    D.box((0, -2.05, 2.7), (1.8, .25, 2.6), col[2])
    D.box((0, -1.2, .6), (.5, .5, 1.2), dark)
    D.build()
    P = Batch("ga_tyres")
    for i in range(3):
        P.cone((10.0, -6.0, i * .95), 1.7, 1.7, .85, mat("ga_tyre", "#22242a", .8), sides=20)
    P.build()
    K.area_light((0, 0, H - .4), (10.0, 6.0), 950.0, "#fff3dc", shadow=True, square=True)
