"""cinema_stage: the stage and the giant screen, seen from the seats (saved set; metadata in cinema_stage.json).

Wooden stage at z 0 (y -9..5), steps down in the middle (y 5..9) to the carpet at z -2.4. Put a "movie_*" prop at
(0, -8.6, 4.2): it sits above the head of someone standing on the stage. Red velvet curtains on both sides.
"""
import math

import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, _noise_mat

X0, X1, Y0, Y1, H = -19.0, 19.0, -9.6, 26.0, 17.0


def build(rng, lk):
    plane("cst_pit", X0 - 30, 4.9, X1 + 30, Y1 + 30, -2.4, _noise_mat("cst_pit", "#5b1f2a", "#71303a", scale=9.0, rough=0.95))
    red, gold = mat("cst_red", "#a3202c", 0.85), mat("cst_gold", "#d9a531", 0.3)
    wood, wood2, side = mat("cst_wood", "#b8763f", 0.35), mat("cst_wood2", "#aa6a36", 0.35), mat("cst_side", "#4a1822", 0.9)
    B = Batch("cst_stage")
    for i in range(24):                                              # floor boards
        B.box((-23 + 2 * i, -7.5, -0.2), (1.97, 25.0, 0.4), wood if i % 2 else wood2)
    for sx in (-1, 1):
        B.box((sx * 14.0, 4.9, -1.3), (20.0, 0.3, 2.2), side)
        B.box((sx * 14.0, 5.0, -0.15), (20.0, 0.4, 0.3), gold)
    for i in range(4):                                               # steps
        z = -0.6 * i
        B.box((0, 5.5 + i, z / 2 - 1.2), (8.0, 1.02, 2.4 + z), side)
        B.box((0, 5.98 + i, z - 0.06), (8.0, 0.1, 0.12), gold)
    for x in range(-11, 12, 2):
        if abs(x) > 4:
            B.box((x, 4.6, 0.2), (0.8, 0.5, 0.4), emit_mat("cst_foot", "#ffe9b0", 3.0))
    B.build()

    def wall(name, c, size, p, n, extra=None):
        W = Batch(name)
        W.box((c[0], c[1], H / 2 - 1.2), (size[0], size[1], H + 2.4), extra or red)
        cutaway(W.build(), p, n)
    wall("cst_back", (0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), mat("cst_black", "#1d0f18", 0.9))
    wall("cst_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))
    wall("cst_left", (X0 - 0.25, 8), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0))
    wall("cst_right", (X1 + 0.25, 8), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0))
    V = Batch("cst_curtain")
    c1, c2 = mat("cst_c1", "#c4202f", 0.85), mat("cst_c2", "#8f1420", 0.85)
    for sx in (-1, 1):
        for i in range(15):
            V.box((sx * (6.6 + i * 0.82), -8.3 + 0.25 * (i % 2), 7.4), (0.86, 0.9, 14.8), c1 if i % 2 else c2, yaw=45 * (i % 2))
    for i in range(24):
        V.box((-18.4 + i * 1.6, -7.9, 15.2 - 0.3 * (i % 2)), (1.65, 0.8, 3.0), c1 if i % 2 else c2)
    V.box((0, -7.4, 13.75), (38, 0.2, 0.3), gold)
    cutaway(V.build(), (0, -8.2, 0), (0, 1, 0))
    C = Batch("cst_ceiling")
    C.box((0, 6, H + 0.2), (X1 - X0 + 40, Y1 - Y0 + 40, 0.4), mat("cst_ceil", "#33101a", 0.9))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 10.0, H - 1.0), (14.0, 8.0), 2600.0, "#fff1dc", rot=(math.radians(-35), 0, 0), shadow=True)
    K.area_light((0, 0.0, H - 0.5), (24.0, 12.0), 900.0, "#ffd9b8", shadow=False)
