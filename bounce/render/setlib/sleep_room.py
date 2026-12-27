"""sleep_room: a bedroom whose closet is a real walk-in hole in the back wall (x .3..7.1, z 0..8.2, y -8..-13): hang closet_l at (.3, -7.7)
and closet_r at (7.1, -7.7), people can stand inside at y -10.3. Bed with a sloped backrest: headboard on the back wall, centre x -3.4,
mattress top 2.5, y -7.4..1.2. Someone "asleep" lies propped up at about (-3.9, -3.9). A closed door is on the back wall at x -9.6."""
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, _noise_mat
from setlib.vince_room import _walls

X, Y, H = 12.5, 8.0, 10.5
KID = dict(pre="sr", wall="#7fa8e8", low="#5b83cf", cover="#ff8a3d", cover2="#ffd23f", frame="#8a5a33", rug="#ffd166", rug2="#ff9f5a", closet="#f3e2c2")


def build(rng, lk, c=KID):
    p, night = c["pre"], lk.get("night")
    plane(p + "_floor", -X - 20, -Y - 6, X + 20, Y + 24, 0.0, _noise_mat(p + "_planks", "#c98f58", "#b77c48", scale=6.0, rough=.5, bump=.1, detail=2))
    trim = mat("trim", "#ffffff", .5)

    def back(B):
        for x in (.3 - .2, 7.1 + .2):                                   # closet frame
            B.box((x, -Y + .1, 4.1), (.4, .8, 8.6), trim)
        B.box((3.7, -Y + .1, 8.4), (7.6, .8, .4), trim)
        B.box((-9.6, -Y + .1, 3.7), (4.2, .3, 7.6), trim)               # bedroom door
        B.box((-9.6, -Y + .28, 3.6), (3.5, .15, 7.1), mat(p + "_door", "#e9dcc6", .5))
        B.box((-8.3, -Y + .45, 3.5), (.28, .25, .28), mat("knob", "#d4a017", .3))
        B.box((-3.4, -Y + .2, 7.4), (4.4, .2, 2.5), trim)               # window over the bed
        B.box((-3.4, -Y + .3, 7.4), (4.0, .1, 2.1), emit_mat(p + "_sky", "#22357f" if night else "#bfe6ff", 1.0 if night else 1.7))
        if night:
            B.cone((-4.4, -Y + .35, 7.45), .0, .0, .0, trim)
            B.box((-4.5, -Y + .38, 7.7), (.75, .05, .75), emit_mat(p + "_moon", "#fff6c9", 2.4))
        B.box((-3.4, -Y + .35, 7.4), (.15, .12, 2.1), trim)
        for x, col in ((9.4, "#ff5d73"), (11.4, "#06d6a0")):
            B.box((x, -Y + .1, 6.4), (1.5, .1, 2.2), mat(p + "_po" + col[1:], col, .7))
        return []

    def left(B):
        for i, col in enumerate(("#ffd23f", "#ff5d73", "#4361ee")):
            B.box((-X + .1, -4 + i * 3.6, 6.6), (.1, 2.4, 2.8), mat(p + "_l" + col[1:], col, .7))
        return []

    def right(B):
        B.box((X - 1.0, -4.6, 3.2), (2.0, 4.4, 6.4), mat(p + "_shelf", "#e0a868", .5))
        for z in (1.2, 3.1, 5.0):
            B.box((X - 2.02, -4.6, z), (.1, 4.0, 1.5), mat(p + "_sh_in", "#8a5a33", .7))
            for i in range(6):
                B.box((X - 2.15, -6.2 + i * .62, z - .1), (.5, .42, 1.15), mat(p + "_bk%d" % (i % 4), ("#ff5d73", "#4361ee", "#06d6a0", "#ffd23f")[(i + int(z)) % 4], .6))
        return []
    _walls(p, X, Y, H, c["wall"], c["low"], back, left, right, hole=(.3, 7.1, 0, 8.2))
    B = Batch(p + "_closet")                                            # the closet: walls, rail, clothes
    cw = mat(p + "_cw", c["closet"], .8)
    B.box((3.7, -Y - 5.2, 4.3), (7.6, .3, 9.0), cw)
    for x in (-.1, 7.5):
        B.box((x, -Y - 2.8, 4.3), (.3, 5.0, 9.0), cw)
    B.box((3.7, -Y - 2.8, 8.75), (7.6, 5.0, .3), cw)
    B.box((3.7, -Y - 4.2, 7.7), (7.2, .16, .16), mat("ki_steel", "#cfd6dd", .3))
    for i in range(11):
        col = ("#ff5d73", "#4361ee", "#ffd23f", "#06d6a0", "#ff9f5a", "#7b2cbf")[(i * 5 + i // 3) % 6]
        B.box((.7 + i * .6, -Y - 4.3, 6.1), (.42, 1.5, 2.8), mat(p + "_c" + col[1:], col, .9))
    B.build()
    bx = -3.4
    B = Batch(p + "_bed")
    wood, sheet, cov, cov2 = mat(p + "_frame", c["frame"], .6), mat("mattress", "#ffffff", .7), mat(p + "_cov", c["cover"], .85), mat(p + "_cov2", c["cover2"], .85)
    B.box((bx, -3.1, .9), (5.9, 8.8, 1.8), wood)
    B.box((bx, -3.1, 2.1), (5.6, 8.5, .8), sheet)
    B.box((bx, -Y + .75, 3.0), (6.1, .4, 6.0), wood)
    B.box((bx, 1.25, 1.6), (6.0, .35, 2.4), wood)
    B.box((bx, -1.25, 2.55), (5.9, 4.8, .9), cov)
    B.box((bx, -3.5, 2.95), (5.95, .9, .35), cov2)
    B.build()
    B = Batch(p + "_rug")
    B.cone((3.6, -1.2, 0), 3.6, 3.6, .06, mat(p + "_rug", c["rug"], .95), sides=28)
    B.cone((3.6, -1.2, 0), 2.4, 2.4, .08, mat(p + "_rug2", c["rug2"], .95), sides=28)
    B.build(shadows=False)
    k = lk.get("lights", 1.0)
    K.area_light((0.0, 1.5, H - .4), (9.0, 7.0), 1000.0 * k, "#ffe9cf" if not night else "#cdd2ff", shadow=True, square=True)
    S.point((3.7, -Y - 1.6, 7.6), "#ffe2a8", 260.0 if night else 160.0, .6)     # the closet lamp: warm glow on whoever is in there
    S.point((3.7, -Y + 2.6, 7.4), "#ffdca0", 170.0 if night else 40.0, .8)
    S.point((-6.8, 2.5, 6.0), "#ffd9a6", 260.0 if night else 80.0, 1.0)
