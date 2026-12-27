"""cinema_lobby: red and gold cinema foyer (saved set; metadata in cinema_lobby.json).

The back wall (y = -8) is free in the middle for a "poster_dance" prop at (0, -7.6, 1.2). Popcorn counter on screen-right
(-x), a box office on screen-left (+x), a NOW SHOWING sign with bulbs on top.
"""
import random

import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway

X0, X1, Y0, Y1, H = -18.0, 18.0, -8.0, 14.0, 15.0


def build(rng, lk):
    plane("lob_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0, K.checker_mat("lob_floor", "#7c1d2b", "#96303c", 3.0, rough=0.25))
    red, cream, gold = mat("lob_red", "#b3263a", 0.8), mat("lob_cream", "#f6e3bd", 0.6), mat("lob_gold", "#d9a531", 0.3)
    bulb = emit_mat("lob_bulb", "#fff3c4", 4.0)

    def wall(name, c, size, p, n, extra=None):
        W = Batch(name)
        W.box((c[0], c[1], 1.3), (size[0], size[1], 2.6), cream)
        W.box((c[0], c[1], 2.6 + (H - 2.6) / 2), (size[0], size[1], H - 2.6), red)
        W.box((c[0], c[1], 2.65), (size[0] + 0.2, size[1] + 0.2, 0.3), gold)
        W.box((c[0], c[1], H - 0.5), (size[0] + 0.3, size[1] + 0.3, 0.6), gold)
        cutaway(W.build() + ((extra(W) if extra else None) or []), p, n)

    def back(_):
        N = Batch("lob_sign")
        N.box((0, Y0 + 0.35, 12.6), (13.0, 0.6, 2.4), gold)
        N.box((0, Y0 + 0.6, 12.6), (12.3, 0.3, 1.8), mat("lob_ink", "#1b1020", 0.5))
        for i in range(17):
            for z in (11.55, 13.65):
                N.box((-6.0 + 0.75 * i, Y0 + 0.75, z), (0.28, 0.2, 0.28), bulb)
        for x in (-7.2, 7.2, -14.6, 14.6):
            N.box((x, Y0 + 0.2, 7.5), (0.8, 0.4, 9.6), gold)
        for sx in (-1, 1):                                          # double doors to the cinema
            N.box((sx * 10.9, Y0 + 0.3, 4.6), (5.6, 0.4, 9.2), mat("lob_door", "#5b1a22", 0.5))
            N.box((sx * 10.9, Y0 + 0.55, 4.6), (0.15, 0.1, 9.0), gold)
            for d in (-1, 1):
                N.box((sx * 10.9 + d * 1.3, Y0 + 0.55, 6.3), (1.3, 0.1, 1.3), emit_mat("lob_win", "#ffd79a", 1.5))
                N.box((sx * 10.9 + d * 0.35, Y0 + 0.65, 4.0), (0.18, 0.2, 1.4), gold)
        return N.build() + [K.text("NOW SHOWING", (0, Y0 + 0.8, 12.6), 1.45, "#ffe27a", emit=2.2)]
    wall("lob_back", (0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), back)
    wall("lob_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))
    wall("lob_left", (X0 - 0.25, 3), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0))
    wall("lob_right", (X1 + 0.25, 3), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0))
    P = Batch("lob_popcorn")
    r = random.Random(3)
    P.box((-12.5, -3.6, 1.6), (6.0, 2.0, 3.2), cream)
    P.box((-12.5, -3.6, 3.3), (6.4, 2.4, 0.3), gold)
    P.box((-12.5, -3.8, 4.9), (3.4, 1.6, 3.0), mat("lob_glass", "#ffe9a8", 0.2))
    P.box((-12.5, -3.8, 6.7), (3.8, 1.9, 0.6), mat("lob_pr", "#dc2626", 0.4))
    for _ in range(60):
        P.box((-12.5 + r.uniform(-1.5, 1.5), -3.0, 3.6 + r.uniform(0, 1.6)), (0.35, 0.2, 0.35), mat("lob_pop", "#fffbe8", 0.9), yaw=r.uniform(0, 90))
    P.build()
    C = Batch("lob_ceiling")
    C.box((0, 3, H + 0.2), (X1 - X0 + 40, Y1 - Y0 + 40, 0.4), mat("lob_ceil", "#f6e3bd", 0.8))
    for x in (-9, 0, 9):
        C.box((x, 2, H - 0.05), (4.0, 4.0, 0.1), emit_mat("lob_panel", "#fff3dc", 3.0))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    for x in (-9, 0, 9):
        K.area_light((x, 2, H - 0.4), (4.0, 4.0), 1300.0, "#fff0dc", shadow=(x == 0), square=True)
