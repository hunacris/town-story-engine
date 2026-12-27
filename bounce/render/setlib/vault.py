"""vault: the inside of a locked vault. The back wall already has the round opening (centre x 0, y -9); put the door in
it with a vault_door prop at pos [-4.4, -8.9, 0] (path yaw 0 = shut, 105 = open)."""
import proplib
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway

X0, X1, Y0, Y1, H = -13.0, 13.0, -9.0, 11.0, 10.5


def build(rng, lk):
    plane("va_floor", X0 - 30, Y0 - .5, X1 + 30, Y1 + 30, 0.0, K.checker_mat("va_floor", "#7f8ca6", "#74819b", 4.0, rough=0.5))
    base, p1, p2 = mat("va_wall", "#6f83a3", .5), mat("va_p1", "#8fa3bf", .45), mat("va_p2", "#8296b5", .45)
    riv, br, dk = mat("va_riv", "#b9c8dc", .3), mat("va_brass", "#f2b632", .35), mat("va_dark", "#22252f", .6)
    proplib.build("vault_frame").location = (0, Y0, 0)
    for sx in (-1, 1):                                              # back wall beside the door frame
        B = Batch("va_back")
        B.box((sx * 9.8, Y0 - .25, H / 2), (6.6, .5, H), base)
        for z in (1.8, 5.2, 8.6):
            B.box((sx * 9.8, Y0 + .06, z), (5.9, .16, 3.1), p1 if z == 5.2 else p2)
            for a in (-2.6, 2.6):
                for b in (-1.2, 1.2):
                    B.box((sx * 9.8 + a, Y0 + .2, z + b), (.22, .14, .22), riv)
        B.build()

    def side(name, x, sx):
        B = Batch(name)
        B.box((x + sx * .25, 1, H / 2), (.5, Y1 - Y0, H), base)
        for i in range(4):
            for z in (1.8, 5.2, 8.6):
                y = Y0 + 2.6 + i * 4.9
                B.box((x - sx * .06, y, z), (.16, 4.6, 3.1), p1 if (i + int(z)) % 2 else p2)
                for a in (-2.0, 2.0):
                    B.box((x - sx * .2, y + a, z + 1.2), (.14, .22, .22), riv)
        cutaway(B.build(), (x, 0, 0), (-sx, 0, 0))
    side("va_left", X0, -1)
    side("va_right", X1, 1)
    F = Batch("va_front")
    F.box((0, Y1 + .25, H / 2), (X1 - X0, .5, H), base)
    cutaway(F.build(), (0, Y1, 0), (0, -1, 0))
    O = Batch("va_outside")                                         # the bright way out behind the door
    O.box((0, Y0 - 5, 5), (22, .3, 14), emit_mat("va_out", "#c9f2ff", 2.2))
    O.box((0, Y0 - 3, -.05), (22, 5, .1), mat("va_grass", "#6cc434", .9))
    O.build()
    C = Batch("va_ceiling")
    C.box((0, 20.5, H + .2), (X1 - X0 + 60, 60, .4), mat("va_ceil", "#93a5c0", .7))
    for x in (-7.5, 7.5):
        C.box((x, 1, H - .1), (1.2, 12, .2), emit_mat("va_lamp", "#fff4d6", 3.0))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 3.0, H - .4), (12.0, 9.0), 1300.0, "#fff3dc", shadow=True, square=True)
    S.point((0, 7.0, 6.0), "#ffe9c4", 500.0, 1.0)
