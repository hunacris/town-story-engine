"""museum_basement: "Recently Deleted", the dark basement under the camera roll museum (metadata in the .json)."""
import random

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, occluder

X0, X1, Y0, Y1, H = -16.0, 16.0, -9.0, 11.0, 13.0


def build(rng, lk):
    rng = random.Random(4)
    plane("bas_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0, K.checker_mat("bas_floor", "#7b8296", "#6b7186", 4.0, rough=0.7))
    dark = mat("bas_wall", "#4c5573", 0.9)
    bricks = [mat("bas_b%d" % i, c, 0.9) for i, c in enumerate(("#59638a", "#434c6b", "#626d96"))]
    pipe = mat("bas_pipe", "#b0713d", 0.35)

    def wall(name, c, size, p, n, axis):
        B = Batch(name)
        B.box((c[0], c[1], H / 2), (size[0], size[1], H), dark)
        for _ in range(60):
            z = 0.5 + int(rng.uniform(0, 12)) * 1.0
            if axis == "x":
                B.box((round(rng.uniform(X0 + 2, X1 - 2)), c[1] + (0.27 if n[1] > 0 else -0.27), z), (1.9, 0.12, 0.85), rng.choice(bricks))
            else:
                B.box((c[0] + (0.27 if n[0] > 0 else -0.27), round(rng.uniform(Y0 + 2, Y1 - 2)), z), (0.12, 1.9, 0.85), rng.choice(bricks))
        if axis == "x" and n[1] > 0:
            B.box((0, Y0 + 0.5, 12.2), (X1 - X0, 0.5, 0.5), pipe)
            B.box((-13.0, Y0 + 0.5, 6.0), (0.5, 0.5, 12.0), pipe)
        cutaway(B.build(), p, n)
    wall("bas_back", (0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), "x")
    wall("bas_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0), "x")
    wall("bas_left", (X0 - 0.25, 1), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0), "y")
    wall("bas_right", (X1 + 0.25, 1), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0), "y")
    card = [mat("bas_c%d" % i, c, 0.85) for i, c in enumerate(("#c08a5a", "#a87444", "#d0a06e"))]
    tape = mat("bas_tape", "#ead9b0", 0.6)
    for (x, y) in ((-12.5, -6.5), (-9.4, -7.0), (11.0, -6.8), (13.5, -5.2), (-13.5, -2.5), (13.6, 1.0)):
        B, z = Batch("bas_boxes"), 0.0
        for j in range(rng.choice((1, 2, 3))):
            s = 2.8 - j * 0.5
            yaw = rng.uniform(-14, 14)
            B.box((x, y, z + s * 0.4), (s, s, s * 0.8), rng.choice(card), yaw)
            B.box((x, y, z + s * 0.8 + 0.01), (0.4, s, 0.03), tape, yaw)
            z += s * 0.8
        occluder(B.build())
    C = Batch("bas_ceiling")
    C.box((0, 1, H + 0.2), (X1 - X0 + 60, Y1 - Y0 + 60, 0.4), mat("bas_ceil", "#2b3145", 0.9))
    for x in (-6.0, 6.0):
        C.box((x, 0.0, H - 1.2), (0.08, 0.08, 2.4), mat("bas_cord", "#111111", 0.5))
        C.box((x, 0.0, H - 2.6), (0.6, 0.6, 0.6), emit_mat("bas_bulb", "#ffe9b0", 8.0))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    for x in (-6.0, 6.0):
        S.point((x, 1.0, H - 3.2), "#ffdca0", 2600.0, 0.7)
    K.area_light((0, 6.0, H - 0.5), (12.0, 6.0), 1500.0, "#c3ccff", shadow=False)
