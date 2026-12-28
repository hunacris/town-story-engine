"""living_room: Finn's living room. Front door hole in the back wall at x 2.9..7.1, z 0..7.2 (hang prop home_leaf at (2.9, -6.9)),
someone can stand outside at y -9.5. The left half (x -9..1) is free for the big_couch prop at (-3.6, -4)."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane
from setlib.vince_room import _walls


def build(rng, lk):
    X, Y, H = 13.0, 7.0, 11.0
    plane("lr_floor", -X - 20, -Y - .5, X + 30, Y + 70, 0.0, K.checker_mat("lr_wood", "#c98a52", "#b97a44", 2.0))
    plane("lr_lawn", -70, -80, 70, -Y - .5, -.05, S.grass_mat())
    trim, wood = mat("trim", "#ffffff", .5), mat("lr_shelf", "#8a5a33", .7)
    R = Batch("lr_rug")
    R.box((-3.4, .6, .03), (11.0, 6.6, .06), mat("lr_rug", "#ff9f5a", .95)); R.box((-3.4, .6, .05), (9.8, 5.4, .06), mat("lr_rug2", "#fff0d2", .95))
    R.build()

    def back(B):
        for x in (2.7, 7.3): B.box((x, -Y + .05, 3.6), (.4, .8, 7.4), trim)
        B.box((5.0, -Y + .05, 7.4), (5.0, .8, .4), trim)
        B.box((-3.6, -Y + .1, 7.6), (5.4, .2, 3.6), trim); B.box((-3.6, -Y + .2, 7.6), (4.9, .1, 3.1), emit_mat("lr_sky", "#bfe6ff", 1.3)); B.box((-3.6, -Y + .28, 7.6), (.2, .1, 3.1), trim)
        for sx in (-1, 1): B.box((-3.6 + sx * 3.0, -Y + .3, 7.4), (1.2, .3, 4.6), mat("lr_curt", "#ff6b81", .95))
        for x, z, c in ((9.6, 7.6, "#ffd23f"), (11.2, 6.2, "#7ad0ff"), (9.7, 5.2, "#ff9ab8"), (0.9, 7.6, "#8be28b"), (.9, 5.6, "#ffd23f")):
            B.box((x, -Y + .12, z), (1.5, .16, 1.6), wood); B.box((x, -Y + .22, z), (1.15, .06, 1.25), mat("lr_p" + c[1:], c, .7))
        B.box((10.8, -Y + 1.0, 1.4), (3.2, 1.6, 2.8), wood); B.box((10.8, -Y + 1.0, 3.5), (.7, .7, 1.3), mat("lr_vase", "#38bdf8", .3))
        return []

    def left(B):
        B.box((-X + 1.0, -2.0, 1.3), (1.8, 5.6, 2.6), wood); B.box((-X + .7, -2.0, 4.6), (.4, 5.2, 3.2), mat("lr_tv", "#16181f", .3))
        return []
    _walls("lr", X, Y, H, "#bfe3d0", "#8fc7ad", back, left, hole=(2.9, 7.1, -.1, 7.2))
    B = Batch("lr_out")
    B.box((5.0, -18, .02), (4.4, 19, .1), mat("lr_path", "#cfc7b8", .9)); B.box((0, -32, 2.5), (90, 3, 5.0), mat("lr_hedge", "#4c9a45", .95)); B.box((0, -58, 14), (160, 1, 34), emit_mat("lr_skyout", "#a9d9ff", 1.0))
    B.build()
    S.point((5.0, -10.0, 7.5), "#fff1d0", 500.0, .8)
    K.area_light((0, 1.0, H - .4), (9.0, 7.0), 700.0, "#fff0d8", shadow=True, square=True)
    K.area_light((0, 6.0, 7.0), (14.0, 5.0), 260.0, "#ffe8d0", shadow=False, rot=(math.radians(-70), 0, 0))
