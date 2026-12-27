"""bus_inside: inside the school bus: windows behind, green benches (seat1-4), a driver's seat (seat "driver") on screen-left."""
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
    X, Y, H = 14.0, 4.6, 8.6
    plane("bi_floor", -X - 20, -Y - .2, X + 20, Y + 20, 0.0, mat("bi_floor", "#5a6270", .5))
    plane("bi_out", -90, -90, 90, -Y - 1, -2.5, S.grass_mat())
    yel, trim = mat("bi_yel", "#ffd05a", .5), mat("trim", "#ffffff", .5)

    def back(B):
        for i in range(6):
            x = -11.5 + i * 4.6
            B.box((x, -Y + .1, 5.7), (3.7, .2, 2.9), trim)
            B.box((x, -Y + .22, 5.7), (3.3, .1, 2.5), emit_mat("bi_sky", "#a9defc", 1.3))
            B.box((x, -Y + .3, 4.85), (3.3, .06, .8), emit_mat("bi_trees", "#67c25a", .9))
    _walls("bi", X, Y, H, "#ffe08a", "#e8a820", back)
    G = Batch("bi_seats")
    green, dark = mat("bi_seat", "#2f9e6e", .6), mat("bi_dark", "#2a2f3a", .5)
    for x in (-9.0, -4.5, 0.0, 4.5):
        G.box((x, -2.7, 1.3), (3.4, 2.0, .6), green)
        G.box((x, -3.7, 2.9), (3.4, .4, 3.0), green)
        G.box((x, -2.7, .5), (2.6, 1.2, 1.0), dark)
    G.box((9.6, -1.4, 1.3), (2.2, 2.0, .6), dark)                         # driver
    G.box((8.9, -2.2, 2.9), (2.0, .4, 3.0), dark, yaw=-50)
    G.box((12.2, .4, 2.0), (1.6, 3.6, 4.0), dark)
    G.cone((11.2, 0.1, 3.4), .95, .95, .18, mat("bi_wheel", "#111318", .4), sides=18)
    for x in (-6.7, 6.9):
        G.cone((x, -1.0, 0), .12, .12, H, mat("bi_pole", "#d6dbe2", .2), sides=10)
    G.build()
    K.area_light((0, 1.0, H - .4), (14.0, 5.0), 950.0, "#fff6e0", shadow=True, square=True)
