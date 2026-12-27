"""snow_yard: a snowy field with pines and a fence (the snowman is a prop)."""
import math

from sets import Batch, mat, plane, voxel_pine, _noise_mat


def build(rng, lk):
    plane("sy_snow", -400, -400, 400, 400, 0.0, _noise_mat("sy_snow", "#e6eefc", "#ffffff", scale=10.0, rough=.6, bump=.25, detail=5))
    B = Batch("sy")
    leaf, trunk, white = mat("sy_leaf", "#2f8f5b", .8), mat("sy_trunk", "#7a4a2c", .8), mat("sy_white", "#ffffff", .7)
    for i in range(46):
        a, d = rng.uniform(0, 6.28), rng.uniform(26, 80)
        voxel_pine(B, d * math.cos(a), d * math.sin(a), rng.uniform(1.2, 2.2), leaf if i % 3 else white, trunk)
    for x in range(-60, 61, 3):
        B.box((x, -19, 1.7), (.7, .4, 3.4), mat("sy_fence", "#c98f58", .8) if x == -60 else trunk)
    for z in (1.2, 2.6):
        B.box((0, -19, z), (122, .3, .4), trunk)
    for i in range(24):
        a, d = rng.uniform(0, 6.28), rng.uniform(11, 40)
        s = rng.uniform(.8, 2.6)
        B.cone((d * math.cos(a), d * math.sin(a), -.1), s, s * .5, s * .45, white, sides=10)
    B.build()
