"""party: Sunny's birthday party room (balloons, bunting, banner, presents). The cake is a prop: "birthday_cake"
(giant, stands on the floor), swapped for "cake_smashed". Indoor, every wall and the ceiling are cutaways."""
import math

import bpy

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, _noise_mat

COL = ("#ff4d6d", "#ffd23f", "#3a86ff", "#2ec27e", "#b45cff", "#ff8a1f")


def build(rng, lk):
    X0, X1, Y0, Y1, H = -17.0, 17.0, -13.0, 12.0, 12.0
    plane("pa_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0,
          _noise_mat("pa_planks", "#d79a5c", "#c98a4c", scale=6.0, rough=0.5, bump=0.08, detail=2))
    R = Batch("pa_rug")
    R.cone((0, 0, 0.02), 8.5, 8.5, 0.05, mat("pa_rug0", "#8fdcff", 0.95), sides=40)
    R.cone((0, 0, 0.05), 7.6, 7.6, 0.05, mat("pa_rug1", "#fff1c9", 0.95), sides=40)
    R.build(shadows=False)
    wall, low, trim = mat("pa_wall", "#c9b6ff", 0.8), mat("pa_low", "#8d6bf0", 0.7), mat("trim", "#ffffff", 0.5)
    cm = [mat("pa_c%d" % i, c, 0.45) for i, c in enumerate(COL)]

    def bunting(B, horiz, a0, a1, fixed, z, sgn):
        n = int((a1 - a0) / 1.5)
        for i in range(n):
            u = a0 + 0.75 + i * 1.5
            zz = z - 0.7 * math.sin(math.pi * ((i % 8) / 7.0))
            for q in range(4):
                w = 1.1 * (1 - q / 4)
                c = (u, fixed + sgn * 0.2, zz - q * 0.3) if horiz else (fixed + sgn * 0.2, u, zz - q * 0.3)
                B.box(c, (w, 0.08, 0.31) if horiz else (0.08, w, 0.31), cm[i % 6])

    def wg(name, c, size, p, n, extra):
        B = Batch(name)
        B.box((c[0], c[1], 1.6), (size[0], size[1], 3.2), low)
        B.box((c[0], c[1], 3.3), (size[0] + .06, size[1] + .06, 0.3), trim)
        B.box((c[0], c[1], (H + 3.4) / 2), (size[0], size[1], H - 3.4), wall)
        objs = extra(B) or []
        cutaway(B.build() + objs, p, n)

    def back(B):
        bunting(B, True, X0, X1, Y0, 11.4, 1)
        B.box((0, Y0 + 0.25, 8.2), (17.0, 0.2, 2.6), trim)
        out = []
        for i, ch in enumerate("HAPPY NEW YEAR" if lk.get("eve") else "HAPPY BIRTHDAY"):
            if ch != " ":
                out.append(K.text(ch, (7.4 - i * 1.14, Y0 + 0.42, 8.2), 1.7, COL[i % 6]))
        return out

    wg("pa_back", (0, Y0 - .25), (X1 - X0, .5), (0, Y0, 0), (0, 1, 0), back)
    wg("pa_front", (0, Y1 + .25), (X1 - X0, .5), (0, Y1, 0), (0, -1, 0), lambda B: bunting(B, True, X0, X1, Y1, 11.4, -1))
    wg("pa_left", (X0 - .25, -.5), (.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0), lambda B: bunting(B, False, Y0, Y1, X0, 11.4, 1))
    wg("pa_right", (X1 + .25, -.5), (.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0), lambda B: bunting(B, False, Y0, Y1, X1, 11.4, -1))
    for (x, y) in ((-14.5, -10.5), (14.5, -10.5), (-15.0, 6.5), (15.0, 6.5)):        # balloon bunches
        for i in range(6):
            a = i * 1.05
            bx, by, bz = x + 1.1 * math.cos(a), y + 0.9 * math.sin(a), 6.2 + (i % 3) * 1.1
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=0.85, location=(bx, by, bz))
            o = bpy.context.object
            o.scale = (1, 1, 1.2)
            bpy.ops.object.shade_smooth()
            o.data.materials.append(mat("pa_b%d" % i, COL[i], 0.15))
            G = Batch("pa_string")
            G.box((bx * .5 + x * .5, by * .5 + y * .5, bz / 2 - .4), (0.05, 0.05, bz - 1.0), trim)
            G.build(shadows=False)
    G = Batch("pa_gifts")
    for i, (x, y, s) in enumerate(((-13.5, -8.0, 2.2), (-11.6, -10.8, 1.7), (-13.8, -8.0, 1.2), (13.0, -7.6, 2.0), (12.0, -11.0, 2.4), (14.6, -5.4, 1.4))):
        z = 2.2 if i == 2 else 0.0
        G.box((x, y, z + s / 2), (s, s, s), cm[(i * 2 + 1) % 6], yaw=i * 13)
        G.box((x, y, z + s / 2), (s + .05, s * .2, s + .05), trim, yaw=i * 13)
        G.box((x, y, z + s / 2), (s * .2, s + .05, s + .05), trim, yaw=i * 13)
        G.box((x, y, z + s + .15), (s * .5, s * .25, .3), trim, yaw=i * 13 + 30)
    G.build()
    F = Batch("pa_confetti")
    for i in range(150):
        F.box((rng.uniform(-14, 14), rng.uniform(-11, 9), 0.12), (0.2, 0.12, 0.02), cm[i % 6], yaw=rng.uniform(0, 90))
    F.build(shadows=False)
    C = Batch("pa_ceiling")
    C.box((0, 0, H + .2), (X1 - X0 + 60, Y1 - Y0 + 60, .4), mat("ceiling", "#fbf6ee", 0.8))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 0.0, H - .4), (12.0, 10.0), 900.0, "#fff2e0", shadow=True, square=True)
    K.area_light((0, Y0 + 2.0, 8.0), (28.0, 5.0), 260.0, "#ffe6f5", shadow=False, rot=(math.radians(60), 0, 0))
