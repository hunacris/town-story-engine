"""kitchen: Finn's kitchen. Counter with sink and stove along the back wall (stove top at x -3, y -8.4, z 3.3), fridge on the left,
and a real doorway in the back wall (x 4.0..8.2, z 0..7.0): hang prop door_leaf (scale 1.2) at (4.0, -9.9), someone can stand outside at y -12."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway
from setlib.vince_room import _walls


def build(rng, lk):
    X, Y, H = 13.0, 10.0, 11.0
    plane("ki_floor", -X - 20, -Y - .5, X + 30, Y + 70, 0.0, K.checker_mat("ki_tiles", "#e2cfae", "#c98f55", 2.0))
    plane("ki_lawn", -70, -80, 70, -Y - .5, -.05, S.grass_mat())
    trim, cab, top = mat("trim", "#ffffff", .5), mat("ki_cab", "#3fa7a0", .5), mat("ki_top", "#fff8ec", .25)
    steel, blk = mat("ki_steel", "#cfd6dd", .3), mat("ki_blk", "#22252c", .35)
    gold = mat("ki_knob", "#ffc93c", .3)

    def back(B):
        for x0, x1 in ((-9.4, 3.2),):                                   # lower cabinets + counter
            B.box(((x0 + x1) / 2, -Y + 1.6, 1.5), (x1 - x0, 3.0, 3.0), cab)
            B.box(((x0 + x1) / 2, -Y + 1.6, 3.12), (x1 - x0 + .2, 3.3, .3), top)
        for x in (-8.3, -6.2, .4, 2.2):
            B.box((x, -Y + 3.14, 1.5), (1.7, .1, 2.4), mat("ki_cab2", "#56bdb5", .5))
            B.box((x + .6, -Y + 3.24, 1.9), (.16, .16, .6), gold)
        B.box((-3.0, -Y + 1.65, 1.6), (3.8, 3.2, 3.2), steel)           # stove
        B.box((-3.0, -Y + 3.3, 1.5), (3.0, .1, 1.7), blk)
        B.box((-3.0, -Y + 3.4, 2.55), (3.0, .16, .16), trim)
        B.box((-3.0, -Y + 1.65, 3.3), (3.6, 3.0, .1), blk)
        for x in (-4.1, -3.4, -2.6, -1.9):
            B.box((x, -Y + 3.35, 2.9), (.3, .15, .3), gold)
        B.box((-3.0, -Y + 1.0, 8.6), (3.8, 2.0, 1.2), steel)            # hood
        B.box((-3.0, -Y + .8, 10.0), (1.6, 1.4, 2.0), steel)
        for x in (-7.4, 1.4):                                           # wall cupboards
            B.box((x, -Y + .8, 8.3), (3.8, 1.6, 2.9), cab)
            for dx in (-.95, .95):
                B.box((x + dx, -Y + 1.64, 8.3), (1.65, .1, 2.5), mat("ki_cab2", "#56bdb5", .5))
        for i in range(12):                                             # tile splashback
            for j in range(2):
                B.box((-8.9 + i * 1.05, -Y + .08, 4.0 + j * 1.05), (.98, .1, .98), trim if (i + j) % 2 else mat("ki_t2", "#ffd9a0", .3))
        B.box((1.4, -Y + 1.6, 3.32), (2.2, 1.8, .08), steel)            # sink + tap
        B.box((1.4, -Y + .7, 3.9), (.2, .2, 1.1), steel)
        B.box((1.4, -Y + 1.1, 4.4), (.2, 1.0, .2), steel)
        for z in (3.5,):                                                # door frame
            for x in (4.0 - .2, 8.2 + .2):
                B.box((x, -Y + .05, z), (.4, .8, 7.2), trim)
        B.box((6.1, -Y + .05, 7.2), (5.0, .8, .4), trim)
        B.box((10.8, -Y + .1, 6.4), (3.2, .15, 3.6), mat("ki_cork", "#c98f4e", .9))     # family drawings
        for x, z, c in ((10.1, 7.0, "#ffffff"), (11.5, 6.8, "#bfe6ff"), (10.7, 5.5, "#ffd1e0")):
            B.box((x, -Y + .2, z), (1.1, .05, 1.1), mat("ki_pp" + c[1:], c, .8))
        return []

    def left(B):                                                         # fridge + window
        B.box((-X + 1.8, -7.6, 3.9), (3.4, 3.6, 7.8), mat("ki_fridge", "#ff7b6b", .3))
        B.box((-X + 3.55, -7.6, 5.0), (.1, 3.5, .1), blk)
        for z in (3.8, 6.2):
            B.box((-X + 3.7, -6.3, z), (.25, .25, 1.5), steel)
        B.box((-X + .1, 1.5, 6.2), (.2, 6.0, 4.6), trim)
        B.box((-X + .2, 1.5, 6.2), (.2, 5.4, 4.0), emit_mat("ki_sky", "#1b2a6b" if lk.get("eve") else "#bfe6ff", 1.0 if lk.get("eve") else 1.5))
        return []
    _walls("ki", X, Y, H, "#ffe3a8", "#ffd07a", back, left, hole=(4.0, 8.2, -.1, 7.0))
    B = Batch("ki_out")                                                  # outside the door: a path and a hedge
    B.box((6.1, -20, .02), (4.4, 19, .1), mat("ki_path", "#cfc7b8", .9))
    B.box((0, -34, 2.5), (90, 3, 5.0), mat("ki_hedge", "#4c9a45", .95))
    B.box((0, -60, 14), (160, 1, 34), emit_mat("ki_skyout", "#1a2460" if lk.get("eve") else "#a9d9ff", 1.0))
    B.build()
    S.point((6.1, -12.5, 6.6), "#fff1d0", 500.0, .8)
    K.area_light((0, 1.0, H - .4), (9.0, 8.0), 720.0, "#fff0d8", shadow=True, square=True)
    K.area_light((0, 7.0, 7.0), (14.0, 5.0), 260.0, "#ffe8d0", shadow=False, rot=(math.radians(-70), 0, 0))

