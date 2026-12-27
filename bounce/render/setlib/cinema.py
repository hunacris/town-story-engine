"""cinema: the audience, seen from the screen (saved set; metadata in cinema.json).

Four stepped rows of red seats facing the camera (+y). Seats "r0s0".."r3s8" (propinfo SEATS), r0 = front row, s4 = middle.
Everyone is lit by the blue glow of the screen. Open carpet in front of row 0 (y 2..9).
"""
import math

import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, _noise_mat

X0, X1, Y0, Y1, H = -19.0, 19.0, -18.5, 14.0, 17.0


def build(rng, lk):
    plane("cin_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0, _noise_mat("cin_floor", "#5b1f2a", "#71303a", scale=9.0, rough=0.95))
    red, dark, gold = mat("cin_red", "#a3202c", 0.85), mat("cin_dark", "#5c1019", 0.9), mat("cin_gold", "#d9a531", 0.3)
    seat, back, arm = mat("cin_seat", "#d92638", 0.8), mat("cin_seatb", "#b91c2e", 0.8), mat("cin_arm", "#2b2230", 0.5)
    B = Batch("cin_seats")
    for r in range(4):
        z, y = 1.3 * r, -4.2 * r
        if r:
            B.box((0, y - 0.05, z / 2), (X1 - X0, 4.2, z), mat("cin_step", "#4a1822", 0.95))
            B.box((0, y + 2.06, z - 0.08), (X1 - X0, 0.12, 0.16), gold)
        for i in range(9):
            x = -15.6 + 3.9 * i
            B.box((x, y - 0.35, z + 1.15), (3.2, 2.0, 0.7), seat)
            B.box((x, y - 0.35, z + 0.4), (2.6, 1.5, 0.8), arm)
            B.box((x, y - 1.55, z + 2.2), (3.2, 0.5, 3.0), back)
        for i in range(10):
            B.box((-17.55 + 3.9 * i, y - 0.4, z + 1.3), (0.4, 2.1, 2.0), arm)
    B.build()

    def wall(name, c, size, p, n, extra=None):
        W = Batch(name)
        W.box((c[0], c[1], H / 2), (size[0], size[1], H), red)
        W.box((c[0], c[1], H - 0.6), (size[0] + 0.3, size[1] + 0.3, 0.6), gold)
        if extra:
            extra(W)
        cutaway(W.build(), p, n)

    def rear(W):
        for i in range(-6, 7):
            if i:
                W.box((i * 2.9, Y0 + 0.2, H / 2), (0.7, 0.4, H), dark)
        W.box((0, Y0 + 0.3, 13.0), (4.6, 0.5, 2.6), gold)
        W.box((0, Y0 + 0.5, 13.0), (4.0, 0.3, 2.0), emit_mat("cin_beam", "#e8f2ff", 6.0))

    def side(x, s):
        def f(W):
            for y in range(-16, 13, 4):
                W.box((x + s * 0.2, y, H / 2), (0.4, 0.8, H), dark)
            for y in (-10, -2, 6):
                W.box((x + s * 0.45, y, 9.0), (0.6, 0.9, 1.6), gold)
                W.box((x + s * 0.6, y, 10.1), (0.7, 0.7, 0.8), emit_mat("cin_sconce", "#ffd79a", 4.0))
        return f
    wall("cin_back", (0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), rear)
    wall("cin_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))
    wall("cin_left", (X0 - 0.25, -2), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0), side(X0, 1))
    wall("cin_right", (X1 + 0.25, -2), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0), side(X1, -1))
    C = Batch("cin_ceiling")
    C.box((0, -2, H + 0.2), (X1 - X0 + 40, Y1 - Y0 + 40, 0.4), mat("cin_ceil", "#33101a", 0.9))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 12.5, 8.0), (16.0, 9.0), 2600.0 * lk.get("lights", 1.0), "#cfe0ff", rot=(math.radians(-90), 0, 0), shadow=False)
    K.area_light((0, -4.0, H - 0.5), (26.0, 16.0), 1500.0 * lk.get("lights", 1.0) ** 2, "#ffd9b8", shadow=True)
