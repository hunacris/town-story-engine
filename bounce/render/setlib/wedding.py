"""wedding: Gerald's wedding in the park (metadata in wedding.json). White aisle along y, the flower arch at (0, -7.5),
the couple in front of it at y -5, guests both sides, a banner behind."""
import math

import proplib
import sets_school as K
from sets import Batch, mat


def build(rng, lk):
    K.park(rng, lk, benches=False)
    B = Batch("wedding")
    wh, pink, gold = mat("wd_white", "#ffffff", 0.6), mat("wd_pink", "#f9a8d4", 0.7), mat("wd_gold", "#facc15", 0.35)
    B.box((0, 1.0, 0.08), (4.6, 26.0, 0.06), wh)
    for x in (-2.45, 2.45):
        B.box((x, 1.0, 0.09), (0.3, 26.0, 0.08), pink)
    for x in (-9.0, 9.0):
        B.box((x, -13.0, 6.0), (0.5, 0.5, 12.0), wh)
        B.box((x, -13.0, 12.2), (0.9, 0.9, 0.5), gold)
    B.box((0, -13.0, 11.1), (17.6, 0.25, 2.3), pink)
    for z in (9.9, 12.3):
        B.box((0, -13.0, z), (17.6, 0.3, 0.18), gold)
    fl = [mat("wd_f%d" % i, c, 0.7) for i, c in enumerate(("#f472b6", "#fde047", "#ffffff"))]
    for x in (-4.4, 4.4):
        for y in (-5.5, -1.5):
            B.box((x, y, 0.9), (0.7, 0.7, 1.8), wh)
            for i in range(7):
                a = i * 0.9
                B.box((x + 0.45 * math.cos(a), y + 0.45 * math.sin(a), 2.0 + 0.18 * (i % 3)), (0.5, 0.5, 0.5), fl[i % 3], yaw=i * 25)
    B.build()
    K.text("GERALD + BRENDA", (0, -12.8, 11.1), 1.5, "#be185d", emit=0.5)
    r = proplib.build("wedding_arch")
    r.location = (0, -7.5, 0)
    r.scale = (1.15, 1.15, 1.15)
