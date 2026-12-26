"""moon: standing on the moon. Grey dusty ground with craters, black starry sky, a big Earth behind (-y), a little
rocket on screen-left and a flag on screen-right."""
import math

import bpy

from sets import Batch, _link, emit_mat, mat, plane, _noise_mat


def _ball(r, loc, m, sub=4, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object
    o.scale = scale
    bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    o.visible_shadow = False
    return o


def build(rng, lk):
    dust = _noise_mat("mo_ground", "#c9ccd8", "#a9adbd", scale=9.0, rough=0.95, speck="#8a8ea0", bump=0.35)
    plane("mo_ground", -260, -260, 260, 260, 0.0, dust)
    rim, pit = mat("mo_rim", "#d9dce6", 0.95), mat("mo_pit", "#7f8396", 0.95)
    for (x, y, r) in ((-7, -9, 2.4), (6, -13, 3.4), (13, -5, 1.8), (-15, -3, 2.0), (-3, -22, 5), (20, -24, 6), (-24, -20, 5),
                      (-9, 9, 2.2), (10, 11, 2.8), (2, 20, 4), (-20, 14, 3), (22, 8, 3)):
        bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=r * 0.16, location=(x, y, 0.0), major_segments=36, minor_segments=8)
        o = bpy.context.object
        o.scale = (1, 1, 0.8)
        bpy.ops.object.shade_smooth()
        o.data.materials.append(rim)
        B = Batch("mo_pit")
        B.cone((x, y, 0.01), r * .92, r * .92, 0.02, pit, sides=30)
        B.build(shadows=False)
    for k in range(26):                                   # far hills on the horizon
        a = 2 * math.pi * k / 26 + rng.uniform(-.1, .1)
        d, w = rng.uniform(90, 130), rng.uniform(16, 30)
        _ball(1.0, (d * math.cos(a), d * math.sin(a), -2), rim, 3, (w, w, rng.uniform(7, 15)))
    K = Batch("mo_rocks")
    for k in range(40):
        a, d, s = rng.uniform(0, 6.28), rng.uniform(13, 60), rng.uniform(.3, 1.3)
        K.cone((d * math.cos(a), d * math.sin(a), 0), s, s * .6, s * .8, pit, sides=7, rot=a)
    K.build()
    ex, ey, ez, R = 26.0, -190.0, 66.0, 30.0
    _ball(R, (ex, ey, ez), mat("mo_sea", "#2f86f0", 0.6, emit=0.7), 5)
    land, cloud = mat("mo_land", "#4fc24a", 0.9, emit=0.6), mat("mo_cloud", "#ffffff", 0.9, emit=0.7)
    from mathutils import Vector
    for k in range(40):
        a, e = rng.uniform(-1.4, 1.4), rng.uniform(-1.3, 1.3)
        d = (math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))
        w = rng.uniform(3, 7.5)
        c = k % 3 == 0
        rr = R + (.5 if c else -.3)
        o = _ball(1.0, (ex + d[0] * rr, ey + d[1] * rr, ez + d[2] * rr), cloud if c else land, 3, (w, w * .6, .6))
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = Vector(d).to_track_quat("Z", "Y")
    vs, fs = [], []
    for k in range(700):
        z, a = rng.uniform(0.0, 1.0), rng.uniform(0, 2 * math.pi)
        c, D = math.sqrt(1 - z * z), 420.0
        p, s = (math.cos(a) * c * D, math.sin(a) * c * D, z * D), rng.choice((.5, .5, .8, 1.3))
        n = len(vs)
        vs += [(p[0] + s, p[1], p[2]), (p[0] - s, p[1], p[2]), (p[0], p[1] + s, p[2]), (p[0], p[1] - s, p[2]),
               (p[0], p[1], p[2] + s * 1.5), (p[0], p[1], p[2] - s * 1.5)]
        fs += [(n + i, n + j, n + q) for (i, j) in ((0, 2), (2, 1), (1, 3), (3, 0)) for q in (4, 5)]
    me = bpy.data.meshes.new("stars")
    me.from_pydata(vs, [], fs)
    me.materials.append(emit_mat("mo_star", "#ffffff", 2.5))
    _link(bpy.data.objects.new("stars", me)).visible_shadow = False
    B = Batch("mo_rocket")                                # chubby rocket
    wh, og, gr = mat("mo_white", "#f6f8fb", .35), mat("mo_orange", "#ff7a2f", .4), mat("mo_dark", "#465066", .4)
    x, y = -14.0, -15.0
    B.cone((x, y, 1.6), 2.0, 2.3, 3.5, wh, sides=24)
    B.cone((x, y, 5.1), 2.3, 1.9, 3.5, wh, sides=24)
    B.cone((x, y, 8.6), 1.9, 0.0, 3.4, og, sides=24)
    B.cone((x, y, 0.5), 1.4, 1.1, 1.1, gr, sides=18)
    B.box((x, y + 2.2, 5.6), (1.7, .3, 1.7), og)
    B.box((x, y + 2.35, 5.6), (1.2, .2, 1.2), emit_mat("mo_win", "#8fe6ff", 1.2))
    for yaw in (0, 120, 240):
        a = math.radians(yaw + 30)
        B.box((x + 2.5 * math.cos(a), y + 2.5 * math.sin(a), 1.6), (1.8, .35, 3.2), og, yaw=yaw + 30)
    B.box((9.5, -9.0, 3.5), (.18, .18, 7.0), wh)          # flag
    B.box((11.3, -9.0, 5.9), (3.5, .1, 2.1), mat("mo_flag", "#ffd23f", .7))
    B.box((11.3, -8.93, 5.9), (1.2, .06, 1.2), mat("mo_flag2", "#ff4d6d", .7))
    B.build()
