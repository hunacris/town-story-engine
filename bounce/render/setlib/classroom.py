"""classroom: chalkboard with a sum on the back wall, teacher's desk, two pupils' chairs ("chair1", "chair2")."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, _noise_mat


def build(rng, lk):
    X0, X1, Y0, Y1, H = -15.0, 15.0, -10.0, 10.0, 11.0
    plane("cl_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0,
          _noise_mat("cl_floor", "#d9b98c", "#cba877", scale=6.0, rough=0.5, bump=0.05))
    wall, low, trim = mat("cl_wall", "#ffeec2", .8), mat("cl_low", "#f2a65a", .7), mat("trim", "#ffffff", .5)

    def wg(name, c, size, p, n, extra=None):
        B = Batch(name)
        B.box((c[0], c[1], 1.5), (size[0], size[1], 3.0), low)
        B.box((c[0], c[1], (H + 3.0) / 2), (size[0], size[1], H - 3.0), wall)
        objs = (extra(B) if extra else None) or []
        cutaway(B.build() + objs, p, n)

    def back(B):
        B.box((0, Y0 + .2, 6.2), (16.0, .3, 5.4), mat("cl_frame", "#8a5a33", .6))
        B.box((0, Y0 + .38, 6.2), (15.3, .1, 4.8), mat("cl_board", "#1f6b4a", .8))
        B.box((0, Y0 + .7, 3.5), (15.3, .5, .15), mat("cl_frame", "#8a5a33", .6))
        for i, c in enumerate(("#ff6f59", "#4361ee", "#ffd23f", "#06d6a0", "#7b2cbf", "#ff8fab")):
            B.box((-13 + i * 5.2, Y0 + .1, 10.0), (3.6, .12, 1.0), mat("cl_flag%d" % i, c, .6))
        return [K.text("2 + 2 = 4", (0, Y0 + .5, 7.4), 1.7, "#ffffff", emit=.4),
                K.text("4 - 1 = 3", (0, Y0 + .5, 5.3), 1.3, "#ffe98a", emit=.3)]

    wg("cl_back", (0, Y0 - .25), (X1 - X0, .5), (0, Y0, 0), (0, 1, 0), back)
    wg("cl_front", (0, Y1 + .25), (X1 - X0, .5), (0, Y1, 0), (0, -1, 0))
    for sx, nm in ((-1, "cl_left"), (1, "cl_right")):
        x = X0 if sx < 0 else X1

        def win(B, x=x, sx=sx):
            for y in (-5, 2):
                B.box((x - sx * .3, y, 6.4), (.2, 5.0, 4.4), trim)
                B.box((x - sx * .42, y, 6.4), (.1, 4.4, 3.8), emit_mat("cl_sky", "#bfe6ff", 1.6))
        wg(nm, (x + sx * .25, 0), (.5, Y1 - Y0), (x, 0, 0), (-sx, 0, 0), win)
    D = Batch("cl_desks")
    wood, leg = mat("cl_wood", "#e0a868", .5), mat("cl_leg", "#55627a", .4)
    D.box((-6.8, -7.4, 1.5), (4.4, 2.0, 3.0), wood)
    D.box((-5.8, -7.4, 3.4), (.8, .8, .8), mat("cl_apple", "#e63946", .3))
    for (x, y, yaw) in ((-6.0, -1.5, -40.0), (6.0, -1.5, 40.0)):       # chairs
        c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
        blue = mat("cl_chair", "#3a86ff", .5)
        D.box((x, y, 1.35), (1.8, 1.8, .3), blue, yaw=yaw)
        D.box((x + .85 * s, y - .85 * c, 2.7), (1.8, .25, 2.6), blue, yaw=yaw)
        D.box((x, y, .6), (.5, .5, 1.2), leg, yaw=yaw)
    D.build()
    C = Batch("cl_ceiling")
    C.box((0, 0, H + .2), (X1 - X0 + 60, Y1 - Y0 + 60, .4), mat("ceiling", "#fbf6ee", .8))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 0, H - .4), (10.0, 8.0), 1000.0, "#fffaf0", shadow=True, square=True)
