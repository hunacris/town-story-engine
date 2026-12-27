"""beach: a sunny beach, the sea behind. beach_gone uses the same file: only sand and a huge crater are left."""
import math

import sets as S
from sets import Batch, mat, plane, _noise_mat


def build(rng, lk, gone=False):
    sand = _noise_mat("be_sand", "#f0d394", "#ffe9b5", scale=14.0, rough=.95, bump=.25, detail=5)
    plane("be_sand", -400, -400, 400, 400, 0.0, sand)
    B = Batch("be")
    wood, leaf = mat("be_wood", "#a8733f", .9), mat("be_leaf", "#38a34a", .8)
    if not gone:
        plane("be_sea", -400, -400, 400, -17, .06, mat("be_sea", "#22b4e6", .08, spec=.8))
        plane("be_sea2", -400, -400, 400, -34, .1, mat("be_sea2", "#1287c9", .08, spec=.8))
        for i in range(60):
            B.box((-120 + i * 4 + rng.uniform(-1, 1), -17 + rng.uniform(-.5, .5), .12), (4.6, 1.0, .14), mat("be_foam", "#ffffff", .6))
        for i in range(26):
            B.box((rng.uniform(-90, 90), rng.uniform(-70, -21), .16), (rng.uniform(3, 9), .4, .1), mat("be_foam", "#ffffff", .6))
        for x, y in ((-15, -10), (16, -12), (-27, -6), (30, -7)):
            for i in range(9):
                B.box((x + i * i * .035, y, .7 + i * 1.3), (1.1 - i * .05, 1.1 - i * .05, 1.4), wood)
            tx, tz = x + 2.8, 12.2
            for j in range(7):
                a = j * 2 * math.pi / 7
                for r_ in range(5):
                    B.box((tx + math.cos(a) * (.8 + r_ * 1.0), y + math.sin(a) * (.8 + r_ * 1.0), tz - r_ * r_ * .16), (1.3, 1.3, .3), leaf, yaw=math.degrees(a))
    else:
        for i in range(16):
            s = rng.uniform(.8, 2.4)
            B.box((rng.uniform(-40, 40), rng.uniform(-60, -30), s * .3), (s, s, s), mat("be_rock", "#b48a5a", .95), yaw=rng.uniform(0, 90))
    B.build()
