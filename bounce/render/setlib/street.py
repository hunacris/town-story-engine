"""street: Finn's street, night by default ("look": "day" / "dusk" also work). The houses are props: house_a|b|c_dark|lit at y -15 (x -13, 0, 13) so their
lights can switch on in a beat. Sidewalk y -6..2 (actors), road from y 3 on, hedge and sky behind."""
import math

import bpy
import sets as S
from sets import Batch, mat, emit_mat, plane, voxel_pine


def build(rng, lk):
    night = lk.get("name") == "night" or bool(lk.get("night"))
    plane("st_lawn", -220, -260, 220, -5.5, 0.0, S.grass_mat())
    plane("st_walk", -220, -5.5, 220, 5.5, 0.02, S.concrete_mat())
    plane("st_road", -220, 5.5, 220, 60, 0.0, S.asphalt_mat())
    B = Batch("st")
    wood = mat("st_fence", "#ffffff", .7)
    for x in range(-66, 67, 2):
        B.box((x, -25, 1.6), (1.3, .3, 3.2), wood)
    B.box((0, -25.2, 1.9), (134, .25, .35), wood)
    leaf, trunk = mat("st_leaf", "#2f8f5b", .85), mat("st_trunk", "#7a4a2c", .85)
    for i in range(26):
        voxel_pine(B, -78 + i * 6.2, -34 - rng.uniform(0, 16), rng.uniform(1.4, 2.4), leaf, trunk)
    for x in (-13, 0, 13):                                              # garden paths
        B.box((x, -8.6, .03), (2.2, 6.4, .06), mat("st_path", "#cfc7b8", .9))
    pole, glow = mat("st_pole", "#334155", .5), emit_mat("st_bulb", "#ffe8a3", 6.0 if night else .6)
    for x in (-19.8, -6.5, 6.5, 19.8):
        B.box((x, -7.2, 4.5), (.3, .3, 9.0), pole)
        B.box((x, -7.0, 9.1), (.9, 1.3, .4), glow)
    for k in range(-14, 15):
        B.box((k * 7, 14, .03), (3.2, .35, .02), mat("st_line", "#ffd23f", .8))
    B.build()
    if night:
        for x, y, z, e in ((-9, 13, 8, 1700), (9, 13, 8, 1700), (0, 5, 10, 900), (0, -4, 8, 700)):
            L = bpy.data.lights.new("st_fill", "POINT")
            L.energy, L.color, L.shadow_soft_size, L.use_shadow = e, (.8, .85, 1.0), 6.0, False
            o = bpy.data.objects.new("st_fill", L)
            bpy.context.scene.collection.objects.link(o)
            o.location = (x, y, z)
