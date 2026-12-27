"""museum: the camera roll museum hall (saved set; metadata in museum.json).

Green gallery walls with gold trim, small gold-framed photos, red ropes, a marble floor. The big back wall (y = -9)
is free for a giant "wall_*" picture prop at (0, -8.5). "closed": the same hall. Walls and ceiling are cutaways.
"""
import random

import proplib
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway

X0, X1, Y0, Y1, H = -22.0, 22.0, -9.0, 13.0, 15.0


def _small(x, y, z, img, w=3.0, yaw=0.0):
    k = proplib.Kit("mus_small")
    k.box((w + 0.5, 0.3, w + 0.5), (0, 0, 0), "#d9a531", rough=0.3)
    k.pic(w, w, (0, 0.17, 0), img, glow=0.8)
    k.root.location = (x, y, z)
    k.root.rotation_euler = (0, 0, yaw)
    return [k.root] + list(k.root.children)


def build(rng, lk):
    rng = random.Random(8)
    plane("mus_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0, K.checker_mat("mus_floor", "#f3ead6", "#d8b9a0", 3.0, rough=0.14))
    green, wain, gold = mat("mus_green", "#1f6f66", 0.8), mat("mus_wain", "#f4ecd8", 0.6), mat("mus_gold", "#d9a531", 0.3)

    def wall(name, c, size, p, n, extra=()):
        B = Batch(name)
        B.box((c[0], c[1], 1.3), (size[0], size[1], 2.6), wain)
        B.box((c[0], c[1], 2.6 + (H - 2.6) / 2), (size[0], size[1], H - 2.6), green)
        B.box((c[0], c[1], 2.6), (size[0] + 0.15, size[1] + 0.15, 0.25), gold)
        B.box((c[0], c[1], H - 0.6), (size[0] + 0.3, size[1] + 0.3, 0.5), gold)
        cutaway(B.build() + list(extra), p, n)
    pics = ["pfp_sunny.png", "pfp_pigeon.png", "pfp_blaze.png", "pfp_mayor.png", "pfp_turkey.png", "pfp_teacher.png", "pfp_vince.png", "pfp_group.png"]
    back, front, side = [], [], []
    k = 0
    for x in (-19.5, -15.0, -10.0, 10.0, 15.0, 19.5):
        for z in (5.2, 9.8):
            back += _small(x, Y0 + 0.2, z + (0.5 if k % 3 else 0), pics[(k * 3) % 8], 2.6 + (k % 2) * 0.5)
            k += 1
    for x in range(-18, 19, 6):
        front += _small(x, Y1 - 0.2, 7.0, pics[k % 8], 3.4, 3.14159)
        k += 1
    for y in (-5.0, 0.0, 5.0, 10.0):
        side.append(_small(X0 + 0.2, y, 7.0, pics[k % 8], 3.2, -1.5708))
        side.append(_small(X1 - 0.2, y, 7.0, pics[(k + 3) % 8], 3.2, 1.5708))
        k += 1
    wall("mus_back", (0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), back)
    wall("mus_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0), front)
    wall("mus_left", (X0 - 0.25, 2), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0), sum(side[0::2], []))
    wall("mus_right", (X1 + 0.25, 2), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0), sum(side[1::2], []))
    # ropes in front of the back wall
    R = Batch("mus_ropes")
    rope = mat("mus_rope", "#b91c1c", 0.7)
    for x in range(-20, 21, 5):
        R.box((x, -6.6, 1.2), (0.25, 0.25, 2.4), gold)
        R.box((x, -6.6, 0.1), (1.0, 1.0, 0.2), gold)
        R.box((x, -6.6, 2.5), (0.45, 0.45, 0.35), gold)
        if x < 20:
            for j, dz in enumerate((0.0, -0.3, -0.42, -0.3, 0.0)):
                R.box((x + 0.5 + j, -6.6, 2.15 + dz), (1.05, 0.2, 0.2), rope)
    R.build()
    C = Batch("mus_ceiling")
    C.box((0, 2, H + 0.2), (X1 - X0 + 60, Y1 - Y0 + 60, 0.4), mat("mus_ceil", "#f4ecd8", 0.8))
    panel = emit_mat("mus_panel", "#fffaf0", 3.0)
    for x in (-14.0, 0.0, 14.0):
        for y in (-3.0, 5.0):
            C.box((x, y, H - 0.05), (6.0, 2.0, 0.1), panel)
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    for x in (-14.0, 0.0, 14.0):
        for y in (-3.0, 5.0):
            K.area_light((x, y, H - 0.3), (6.0, 2.0), 900.0 * lk.get("lights", 1.0), "#fff4e6", shadow=(x == 0))
