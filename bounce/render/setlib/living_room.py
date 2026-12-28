"""living_room: Finn's living room, bare enough to be robbed (furniture = props). In the back wall (y -10): a brick fireplace you can come down
(x -7.6, opening x -9.6..-5.6, z 0..6.2, someone stands inside at y -10.6), a front doorway (x -2.1..2.1, z 0..7.3: hang mail_leaf / home_leaf at
(-2.1, -10)) and an open window (x 5.0..9.6, z 3.2..8.4; sit on its sill at h 3.2). look "room" = sunrise outside, "room_night" = night."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, _noise_mat


def build(rng, lk):
    X, Y, H = 13.0, 10.0, 11.0
    night = bool(lk.get("night"))
    plane("li_floor", -X - 20, -Y - .4, X + 20, Y + 60, 0.0, _noise_mat("li_floor", "#c98f58", "#b77c48", scale=6.0, rough=.5, bump=.1, detail=2))
    plane("li_lawn", -90, -90, 90, -Y - .4, -.05, S.grass_mat())
    wall, low, trim = mat("li_wall", "#ffd9a0", .8), mat("li_low", "#ef9a66", .7), mat("trim", "#ffffff", .5)
    B = Batch("li_back")
    y = -Y - .25
    holes = [(-9.6, -5.6, 0, 6.2), (-2.1, 2.1, 0, 7.3), (5.0, 9.6, 3.2, 8.4)]
    x = -X
    for a, b, c, d in holes:
        B.box(((x + a) / 2, y, H / 2), (a - x, .5, H), wall)
        B.box(((x + a) / 2, -Y + .03, 1.2), (a - x, .12, 2.4), low)
        if c > 0:
            B.box(((a + b) / 2, y, c / 2), (b - a, .5, c), wall)
            B.box(((a + b) / 2, -Y + .03, 1.2), (b - a, .12, 2.4), low)
        B.box(((a + b) / 2, y, (d + H) / 2), (b - a, .5, H - d), wall)
        x = b
    B.box(((x + X) / 2, y, H / 2), (X - x, .5, H), wall)
    B.box(((x + X) / 2, -Y + .03, 1.2), (X - x, .12, 2.4), low)
    brick = [mat("li_br%d" % i, c, .9) for i, c in enumerate(("#b5533c", "#a34a35", "#c4624a"))]
    for i in range(11):                                                # chimney breast
        for sx in (-1, 1):
            B.box((-7.6 + sx * 2.65, -Y + .55, .5 + i), (1.25, 1.3, .94), brick[(i + (sx > 0)) % 3])
        if i >= 6:
            for j in range(3):
                B.box((-7.6 - 1.4 + j * 1.4, -Y + .55, .5 + i + .02), (1.34, 1.3, .94), brick[(i + j) % 3])
    B.box((-7.6, -Y + .75, 6.35), (7.4, 1.9, .5), mat("li_mantel", "#7a4a2c", .5))
    blk = mat("li_soot", "#241a18", 1)
    B.box((-7.6, -Y - 2.4, 5.0), (5.0, .3, 10.0), blk)                 # firebox
    for sx in (-1, 1):
        B.box((-7.6 + sx * 2.3, -Y - 1.2, 5.0), (.3, 2.4, 10.0), blk)
    B.box((-7.6, -Y - 1.2, .02), (4.6, 2.6, .06), blk)
    for px, c in ((-9.2, "#ffd23f"), (-6.2, "#7bdff2")):               # on the mantel
        B.box((px, -Y + .8, 7.2), (1.1, .2, 1.3), trim)
        B.box((px, -Y + .92, 7.2), (.85, .05, 1.0), mat("li_ph" + c[1:], c, .7))
    for sx in (-1, 1):                                                 # door and window frames
        B.box((sx * 2.3, -Y + .1, 3.75), (.4, .8, 7.6), trim)
        B.box((7.3 + sx * 2.45, -Y + .1, 5.8), (.4, .8, 5.8), trim)
        B.box((7.3 + sx * 3.3, -Y + .4, 5.8), (1.3, .4, 6.6), mat("li_curt", "#3a86ff", .8))
    B.box((0, -Y + .1, 7.5), (5.0, .8, .4), trim)
    for z in (3.05, 8.55):
        B.box((7.3, -Y + .15, z), (5.4, 1.1, .35), trim)
    B.box((3.55, -Y + .1, 8.6), (1.5, .15, 1.8), mat("li_pic", "#06d6a0", .7))
    cutaway(B.build(), (0, -Y, 0), (0, 1, 0))
    for nm, c, s, p, n in (("front", (0, Y + .25), (2 * X, .5), (0, Y, 0), (0, -1, 0)), ("left", (-X - .25, 0), (.5, 2 * Y), (-X, 0, 0), (1, 0, 0)),
                           ("right", (X + .25, 0), (.5, 2 * Y), (X, 0, 0), (-1, 0, 0))):
        B = Batch("li_" + nm)
        B.box((c[0], c[1], H / 2), (s[0], s[1], H), wall)
        B.box((c[0], c[1], 1.2), (s[0] + .1, s[1] + .1, 2.4), low)
        cutaway(B.build(), p, n)
    C = Batch("li_ceiling")
    C.box((0, 20, H + .2), (2 * X + 40, 60, .4), mat("ceiling", "#fbf6ee", .8))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    B = Batch("li_out")
    B.box((0, -48, 14), (200, 1, 60), emit_mat("li_sky", "#18214f" if night else "#ffb27a", 1.0))
    B.box((0, -26, 1.6), (90, 2, 3.2), mat("li_hedge", "#2f7a3d", .95))
    B.box((0, -16, .02), (4.4, 11, .1), mat("li_path", "#cfc7b8", .9))
    for i, x in enumerate((-22, -7, 9, 24)):                            # the neighbours, all awake
        B.box((x, -36, 4), (10, 6, 8), mat("li_h%d" % (i % 3), ("#8a6f8f", "#5f7fae", "#a08a5f")[i % 3], .9))
        for dx in (-2.6, 2.6):
            B.box((x + dx, -32.9, 4.6), (2, .2, 2), emit_mat("li_hw", "#ffe27a", 2.2))
    B.build()
    R = Batch("li_rug")
    R.box((0, -1.0, .03), (13, 8, .05), mat("li_rug", "#7b2cbf", 1))
    R.box((0, -1.0, .05), (11.6, 6.6, .05), mat("li_rug2", "#9d5be0", 1))
    R.build(shadows=False)
    q = 1.25 if night else 1.0
    S.point((0, -12.6, 6.6), "#bcd0ff" if night else "#ffd0a0", 420.0, .8)
    S.point((-7.6, -10.6, 7.8), "#ffb060", 260.0, .5)
    S.point((7.3, -12.6, 6.6), "#bcd0ff" if night else "#ffd0a0", 420.0, .8)
    K.area_light((0, 1.0, H - .4), (9.0, 8.0), 720.0 * q, "#ffe6c4", shadow=True, square=True)
    K.area_light((0, 7.0, 7.0), (14.0, 5.0), 260.0 * q, "#ffe8d0", shadow=False, rot=(math.radians(-70), 0, 0))
