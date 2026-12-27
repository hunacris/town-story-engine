"""school_roof: the flat roof of the school: stair hut, vents, a water tank, town and sky behind; a low ledge in front."""
from sets import Batch, concrete_mat, emit_mat, mat, plane
import sets_school as K


def build(rng, lk):
    plane("rf_ground", -600, -600, 600, 600, -26.0, mat("rf_grass", "#5fb548", .9))
    plane("rf_floor", -26, -15, 26, 30, 0.0, concrete_mat())
    B = Batch("roof")
    brick, trim, steel, dark = mat("rf_brick", "#c9583f", .8), mat("rf_trim", "#f4efe6", .6), mat("rf_steel", "#b8c2cf", .35), mat("rf_dark", "#475569", .5)
    B.box((0, -15.3, -12), (52.6, .6, 27.0), brick)
    for (c, s) in (((0, -15, 1.0), (53, 1.0, 2.0)), ((-26, 7, 1.0), (1.0, 45, 2.0)), ((26, 7, 1.0), (1.0, 45, 2.0))):
        B.box(c, s, brick)
        B.box((c[0], c[1], 2.15), (s[0] + .4, s[1] + .4, .35), trim)
    B.box((-11.5, -9.5, 4.0), (7.0, 6.0, 8.0), brick)                       # stair hut
    B.box((-11.5, -9.5, 8.2), (7.8, 6.8, .5), trim)
    B.box((-11.5, -6.4, 3.0), (3.4, .25, 6.0), dark)
    B.box((-10.4, -6.2, 3.0), (.3, .3, .3), mat("rf_gold", "#facc15", .3))
    for x, y in ((6.8, -9.0), (12.8, -6.5)):                                  # air conditioners
        B.box((x, y, 1.6), (4.0, 3.0, 3.2), steel)
        for i in range(4):
            B.box((x, y + 1.52, .8 + i * .55), (3.3, .1, .25), dark)
    B.cone((15.5, -11.5, 4.0), 3.2, 3.2, 5.0, mat("rf_tank", "#b0733f", .8), sides=18)   # water tank
    B.cone((15.5, -11.5, 9.0), 3.6, .2, 2.0, mat("rf_tanktop", "#7a4a2c", .8), sides=18)
    for dx in (-2, 2):
        for dy in (-2, 2):
            B.box((15.5 + dx, -11.5 + dy, 2.0), (.4, .4, 4.0), dark)
    walls = [mat("rf_w%d" % i, c, .8) for i, c in enumerate(("#ffd9a0", "#a8d8ff", "#ffb3b3", "#d7c4ff", "#fff0c9"))]
    roofs = [mat("rf_r%d" % i, c, .8) for i, c in enumerate(("#b5483a", "#4b6cb7", "#7a4a2c"))]
    glass = emit_mat("rf_glass", "#bfe6ff", 1.0)
    for i in range(34):                                                       # the town
        x, y, h, w = rng.uniform(-150, 150), rng.uniform(-150, -48), rng.uniform(16, 34), rng.uniform(9, 16)
        B.box((x, y, -26 + h / 2), (w, w, h), rng.choice(walls))
        B.box((x, y, -26 + h + .5), (w + 1.2, w + 1.2, 1.0), rng.choice(roofs))
        for q in (-.25, .25):
            for z in (4, 9):
                B.box((x + q * w, y + w / 2 + .05, -26 + h - z), (w * .22, .15, 2.4), glass)
    B.build()
