"""funeral: the streak funeral in the park (saved set; metadata in funeral.json).

The park with a banner arch, flower wreaths and candles around the spot where the coffin prop goes (0, -3).
The coffin and its lid are plan props ("coffin", "coffin_lid") so the lid can move. Mourners stand behind, facing +y.
"""
import math

import proplib
import sets_school as K
from sets import Batch, mat, emit_mat


def build(rng, lk):
    K.park(rng, lk, benches=False)
    B = Batch("funeral")
    post, cloth, gold = mat("fn_post", "#f8fafc", 0.5), mat("fn_cloth", "#4c1d95", 0.8), mat("fn_gold", "#facc15", 0.4)
    for x in (-8.0, 8.0):
        B.box((x, -11.0, 5.0), (0.5, 0.5, 10.0), post)
        B.box((x, -11.0, 10.2), (0.9, 0.9, 0.5), gold)
    B.box((0.0, -11.0, 8.7), (15.6, 0.25, 2.4), cloth)
    B.box((0.0, -11.0, 7.45), (15.6, 0.3, 0.18), gold)
    B.box((0.0, -11.0, 9.95), (15.6, 0.3, 0.18), gold)
    B.box((0.0, -3.0, 0.1), (3.6, 30.0, 0.06), cloth)              # carpet to the coffin
    wax, glow = mat("fn_wax", "#fff7e6", 0.6), emit_mat("fn_flame", "#ffc857", 4.0)
    for x in (-3.4, 3.4):
        B.box((x, -4.2, 0.9), (0.4, 0.4, 1.8), gold)
        B.box((x, -4.2, 2.1), (0.3, 0.3, 0.7), wax)
        B.box((x, -4.2, 2.6), (0.16, 0.16, 0.3), glow)
    B.build()
    K.text("R.I.P. STREAK", (0.0, -10.8, 8.7), 1.55, "#ffffff", emit=0.6)
    for x, yaw in ((-6.0, -15), (6.0, 15)):
        r = proplib.build("funeral_flowers")
        r.location = (x, -6.2, 0.0)
        r.rotation_euler = (0, 0, math.radians(yaw))
