"""desk_top: the top of a school desk seen by somebody four inches tall. Desk = z 0, back edge at y -13; giants stand
behind it (plan "scales": {"chad": 6} at y about -19, with a zmove to about -15). The classroom is a huge soft backdrop."""
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, _noise_mat


def build(rng, lk):
    top = _noise_mat("dt_wood", "#e3ad6c", "#cf9450", scale=1.2, rough=.45, bump=.03)
    B = Batch("dt_top")
    B.box((0, 23.5, -.6), (90, 73, 1.2), top)
    B.box((0, 23.5, -1.7), (91, 74, 1.0), mat("dt_edge", "#3a86ff", .5))
    for x in range(-40, 45, 11):                                    # plank seams
        B.box((x, 23.5, .005), (.09, 73, .02), mat("dt_seam", "#a8713a", .8))
    B.build()
    W = Batch("dt_room")
    Y = -72
    W.box((0, Y, 65), (400, 1, 220), mat("dt_wall", "#ffeec2", .9))
    W.box((0, Y + .8, -28), (300, 1, 46), mat("dt_low", "#f2a65a", .9))
    W.box((0, Y + 1.2, 26), (104, 1, 44), mat("dt_frame", "#8a5a33", .7))
    W.box((0, Y + 2, 26), (98, 1, 38), mat("dt_board", "#1f6b4a", .9))
    for i, c in enumerate(("#ff6f59", "#4361ee", "#ffd23f", "#06d6a0", "#7b2cbf", "#ff8fab")):
        W.box((-62 + i * 25, Y + 1, 60), (17, .6, 6), mat("dt_flag%d" % i, c, .7))
    for x in (-78, 78):
        W.box((x, Y + 1, 26), (34, 1, 40), emit_mat("dt_sky", "#bfe6ff", 1.5))
    W.box((0, -30, -52), (300, 90, 1), mat("dt_floor", "#d9b98c", .9))
    W.build()
    K.text("2 + 2 = 4", (0, Y + 3, 32), 13, "#ffffff", emit=.4)
    K.area_light((0, 14, 40), (50, 40), 26000.0, "#fffaf0", shadow=True, square=True)
    K.area_light((0, -30, 60), (60, 40), 24000.0, "#fff3dc", shadow=False, square=True)
