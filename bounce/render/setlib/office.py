"""office: the president's office: cream walls, tall windows, blue curtains, flags and a big desk (desk front edge at y -2.6, top z 3.2)."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, _noise_mat
from setlib.vince_room import _walls


def build(rng, lk):
    X, Y, H = 13.0, 10.0, 11.5
    plane("of_floor", -X - 20, -Y - .5, X + 20, Y + 30, 0.0, _noise_mat("of_carpet", "#22408f", "#2a4ba3", scale=24.0, rough=.95, bump=.1))
    trim, gold = mat("trim", "#ffffff", .5), mat("of_gold", "#ffcf3a", .25)
    wood, dark = mat("of_wood", "#8a4f28", .35), mat("of_dark", "#6b3a1c", .4)
    cur, red, blue = mat("of_cur", "#2f56c4", .8), mat("of_red", "#e0243c", .6), mat("of_blue", "#2f56c4", .6)

    def back(B):
        for x in (-6.0, 0.0, 6.0):
            B.box((x, -Y + .06, 6.0), (3.8, .2, 7.6), trim)
            B.box((x, -Y + .16, 6.0), (3.2, .1, 7.0), emit_mat("of_sky", "#bfe6ff", 1.5))
            B.box((x, -Y + .24, 6.0), (.2, .1, 7.0), trim)
            B.box((x, -Y + .24, 6.4), (3.2, .1, .2), trim)
            for s in (-1, 1):
                B.box((x + s * 2.0, -Y + .4, 5.6), (.9, .5, 8.8), cur)
            B.box((x, -Y + .5, 10.1), (5.2, .5, .6), gold)
        for x, a, b in ((-3.0, red, trim), (3.0, blue, trim)):          # flags
            B.box((x, -Y + 1.4, 4.6), (.16, .16, 9.2), gold)
            for i in range(5):
                B.box((x + .75, -Y + 1.4, 8.4 - i * .85), (1.5 - i * .12, .22, .85), a if i % 2 == 0 else b)
        return []
    _walls("of", X, Y, H, "#fff1cf", "#ffffff", back)
    B = Batch("of_desk")
    B.box((0, -4.4, 1.5), (8.6, 3.0, 3.0), wood)
    B.box((0, -4.4, 3.1), (9.2, 3.5, .3), dark)
    for x in (-2.9, 0, 2.9):
        B.box((x, -2.86, 1.6), (2.3, .12, 2.0), dark)
    B.box((-3.0, -3.8, 3.6), (1.4, 1.0, .7), mat("of_phone", "#ff2d2d", .2))
    B.box((3.0, -4.2, 3.4), (1.8, 1.4, .3), trim)
    B.build()
    n = K.text("MAIN BOSS", (0, -2.74, 1.5), .75, "#ffcf3a", emit=.3)
    K.area_light((0, 1.0, H - .4), (9.0, 8.0), 760.0, "#fff3df", shadow=True, square=True)
    K.area_light((0, 7.0, 7.0), (14.0, 5.0), 260.0, "#ffe8d0", shadow=False, rot=(math.radians(-70), 0, 0))
