"""bathroom: tub with a half curtain and shower (screen-left), sink and mirror (centre), and an EMPTY toilet corner
(screen-right, pipe + clean patch): put the "toilet" prop at (5.6, -6.0) when it is home. Indoor, walls are cutaways."""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway


def build(rng, lk):
    X0, X1, Y0, Y1, H = -12.0, 11.0, -8.6, 9.0, 10.0
    plane("ba_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0, mat("ba_f0", "#eaf6f8", 0.35))
    F = Batch("ba_tiles")
    dk = mat("ba_f1", "#8fd0d6", 0.35)
    for i in range(12):
        for j in range(18):
            if (i + j) % 2 == 0:
                F.box((X0 + 1 + i * 2, Y0 + 1 + j * 2, 0.012), (1.96, 1.96, 0.02), dk)
    F.build(shadows=False)
    wall, tile, line = mat("ba_wall", "#ffd9c2", 0.8), mat("ba_tile", "#ffffff", 0.3), mat("ba_line", "#cfe3ea", 0.6)
    trim = mat("ba_trim", "#38a3a5", 0.5)

    def wg(name, c, size, p, n, extra=None):
        B = Batch(name)
        B.box((c[0], c[1], 2.6), (size[0], size[1], 5.2), tile)
        B.box((c[0], c[1], 5.3), (size[0] + .04, size[1] + .04, 0.3), trim)
        B.box((c[0], c[1], (H + 5.4) / 2), (size[0], size[1], H - 5.4), wall)
        horiz = size[0] > size[1]
        L = size[0] if horiz else size[1]
        for k in range(1, 5):
            B.box((c[0], c[1], k * 1.05), (size[0] + .03, size[1] + .03, 0.05), line)
        for k in range(int(L / 1.4)):
            o = -L / 2 + 0.7 + k * 1.4
            B.box((c[0] + (o if horiz else 0), c[1] + (0 if horiz else o), 2.6),
                  ((0.05 if horiz else size[0] + .03), (size[1] + .03 if horiz else 0.05), 5.2), line)
        if extra:
            extra(B)
        cutaway(B.build(), p, n)

    def back(B):
        wood, chrome = mat("ba_cab", "#38a3a5", 0.5), mat("ba_chrome", "#c9d3dd", 0.2)
        B.box((0.4, Y0 + 1.1, 1.5), (3.6, 2.2, 3.0), wood)                                  # sink
        B.box((0.4, Y0 + 1.15, 3.1), (3.9, 2.4, 0.28), mat("ba_top", "#ffffff", 0.2))
        B.cone((0.4, Y0 + 1.3, 3.22), 0.75, 0.9, 0.12, mat("ba_basin", "#bfe6f2", 0.15), sides=18)
        B.box((0.4, Y0 + 0.5, 3.8), (0.22, 0.22, 1.2), chrome)
        B.box((0.4, Y0 + 0.8, 4.3), (0.2, 0.8, 0.18), chrome)
        B.box((0.4, Y0 + 0.2, 6.9), (3.4, 0.2, 3.0), mat("ba_mframe", "#ffffff", 0.5))
        B.box((0.4, Y0 + 0.32, 6.9), (3.0, 0.08, 2.6), emit_mat("ba_mirror", "#bfe9f7", 0.9))
        B.box((1.2, Y0 + 0.37, 7.3), (0.18, 0.04, 1.8), emit_mat("ba_glint", "#ffffff", 1.3), yaw=0)
        B.box((8.6, Y0 + 0.2, 7.4), (3.0, 0.2, 2.6), mat("ba_mframe", "#ffffff", 0.5))      # window
        B.box((8.6, Y0 + 0.32, 7.4), (2.6, 0.08, 2.2), emit_mat("ba_sky", "#bfe6ff", 1.6))
        B.box((5.6, Y0 + 0.35, 1.0), (0.4, 0.7, 0.4), chrome)                               # the lonely pipe
        B.box((5.6, Y0 + 0.75, 1.0), (0.62, 0.2, 0.62), chrome)
        B.box((8.1, Y0 + 0.3, 3.4), (0.9, 0.5, 0.8), mat("ba_roll", "#ffffff", 0.9))        # paper roll
        B.box((8.1, Y0 + 0.6, 2.8), (0.8, 0.05, 1.4), mat("ba_roll", "#ffffff", 0.9))

    wg("ba_back", (-0.5, Y0 - .25), (X1 - X0, .5), (0, Y0, 0), (0, 1, 0), back)
    wg("ba_front", (-0.5, Y1 + .25), (X1 - X0, .5), (0, Y1, 0), (0, -1, 0))
    wg("ba_left", (X0 - .25, .2), (.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0))
    wg("ba_right", (X1 + .25, .2), (.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0))
    P = Batch("ba_patch")                                   # where the toilet was: a dusty outline and a small puddle
    P.box((5.6, -6.2, 0.03), (2.3, 3.0, 0.03), mat("ba_dust", "#b59f86", 0.9))
    P.box((5.6, -6.2, 0.045), (1.8, 2.5, 0.03), mat("ba_clean", "#ffffff", 0.3))
    P.cone((5.9, -4.7, 0.03), 0.9, 0.9, 0.03, mat("ba_puddle", "#58bdf0", 0.05), sides=18)
    P.build(shadows=False)
    T = Batch("ba_tub")                                     # tub x -11.6..-4.0, y -8.2..-4.4
    w = mat("ba_tubw", "#ffffff", 0.15)
    T.box((-7.8, -4.5, 1.0), (7.6, 0.4, 2.0), w)
    T.box((-7.8, -8.2, 1.0), (7.6, 0.4, 2.0), w)
    for x in (-11.5, -4.1):
        T.box((x, -6.35, 1.0), (0.4, 4.0, 2.0), w)
    T.box((-7.8, -6.35, 0.2), (7.4, 3.8, 0.3), w)
    ch = mat("ba_chrome", "#c9d3dd", 0.2)
    T.box((-7.8, -8.35, 6.0), (0.22, 0.22, 5.0), ch)        # shower pipe + head
    T.box((-7.8, -7.4, 8.5), (0.22, 2.0, 0.22), ch)
    T.cone((-7.8, -6.4, 8.05), 0.95, 0.5, 0.35, ch, sides=18)
    T.box((-7.8, -4.3, 4.15), (8.0, 0.14, 0.14), ch)        # half curtain on a rail: heads stick out over it
    for x in (-11.7, -3.9):
        T.box((x, -4.3, 2.1), (0.16, 0.16, 4.2), ch)
    for k in range(26):
        T.box((-11.5 + k * 0.296, -4.3 + (0.1 if k % 2 else -0.06), 2.45), (0.31, 0.16, 3.3),
              mat("ba_cur%d" % (k % 4 // 2), ("#ff8fab", "#ffffff")[k % 4 // 2], 0.8))
    T.build()
    M = Batch("ba_mat")
    M.box((-7.6, -2.6, 0.08), (4.4, 2.4, 0.14), mat("ba_rug", "#ffb703", 0.95))
    M.build()
    C = Batch("ba_ceiling")
    C.box((0, 0, H + .2), (X1 - X0 + 60, Y1 - Y0 + 60, .4), mat("ceiling", "#fbf6ee", 0.8))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 0.0, H - .4), (9.0, 8.0), 480.0, "#fff4e6", shadow=True, square=True)
    S.point((-6, 3.0, 7.0), "#ffffff", 70.0, 1.0)
