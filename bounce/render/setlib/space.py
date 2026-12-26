"""space: outer space, for people launched off the planet (saved set; metadata in space.json).

No floor: actors float near the origin (plan verb "float"). A big bright Earth hangs low behind them (-y), a moon on
screen-left, stars all the way round. Built for "Zero RIZZ" (2026-12-26).
"""
import math

import bpy

from sets import _link, emit_mat, mat


def _ball(name, r, loc, m, sub=5, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=r, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.shade_smooth()
    o.data.materials.append(m)
    o.visible_shadow = False
    return o


def build(rng, lk):
    ex, ey, ez, R = 0.0, -95.0, -50.0, 58.0
    _ball("earth", R, (ex, ey, ez), mat("sp_sea", "#2f86f0", 0.6, emit=0.35))
    land, cloud = mat("sp_land", "#4fc24a", 0.9, emit=0.3), mat("sp_cloud", "#ffffff", 0.9, emit=0.4)
    for k in range(60):                                      # chunky land + clouds on the side we see
        a, e = rng.uniform(-1.2, 1.2), rng.uniform(-0.1, 1.5)
        d = (math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))
        w = rng.uniform(3.0, 8.5)
        is_cloud = k % 3 == 0
        rr = R + (0.9 if is_cloud else -0.6)
        o = _ball("cloud" if is_cloud else "land", 1.0, (ex + d[0] * rr, ey + d[1] * rr, ez + d[2] * rr),
                  cloud if is_cloud else land, 3, (w * (1.2 if is_cloud else 1.0), w * 0.6, 1.0))
        from mathutils import Vector
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = Vector(d).to_track_quat("Z", "Y")
    grey, dark = mat("sp_moon", "#d6d8e0", 0.95, emit=0.25), mat("sp_crater", "#a5a8b5", 0.95, emit=0.15)
    _ball("moon", 7.0, (26.0, -62.0, 34.0), grey)
    for (x, z, r) in ((-2.4, 2.0, 1.6), (2.2, -1.0, 1.2), (-0.6, -3.0, 1.0), (2.0, 3.4, 0.9)):
        _ball("crater", r, (26.0 + x, -62.0 + math.sqrt(max(0.1, 49 - x * x - z * z)) - r * 0.75, 34.0 + z), dark, 3)
    vs, fs = [], []                                          # stars: little diamonds all round
    for k in range(700):
        z = rng.uniform(-0.6, 1.0)
        a = rng.uniform(0, 2 * math.pi)
        c = math.sqrt(1 - z * z)
        D = 420.0
        p = (math.cos(a) * c * D, math.sin(a) * c * D, z * D)
        s = rng.choice((0.5, 0.5, 0.8, 1.3))
        n = len(vs)
        vs += [(p[0] + s, p[1], p[2]), (p[0] - s, p[1], p[2]), (p[0], p[1] + s, p[2]), (p[0], p[1] - s, p[2]),
               (p[0], p[1], p[2] + s * 1.5), (p[0], p[1], p[2] - s * 1.5)]
        fs += [(n + i, n + j, n + q) for (i, j) in ((0, 2), (2, 1), (1, 3), (3, 0)) for q in (4, 5)]
    me = bpy.data.meshes.new("stars")
    me.from_pydata(vs, [], fs)
    me.materials.append(emit_mat("sp_star", "#ffffff", 2.5))
    _link(bpy.data.objects.new("stars", me)).visible_shadow = False
