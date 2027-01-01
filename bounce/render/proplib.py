"""Prop library (Blender side): chunky, bevelled, Roblox-style props built from code. Sizes and hand grips:
core/propinfo.py. Every builder makes its parts around a root empty: base at z = 0, front facing +y, 1 unit = 1 stud.

    root = build("cookie_jar")            # -> empty with the parts parented to it
"""
import math
import random

import bmesh
import bpy

import sets as S

_MATS = {}


def _m(color, rough=0.5, emit=0.0, spec=0.35):
    key = (color, rough, emit)
    if key not in _MATS:
        _MATS[key] = S.mat("prop_%s" % color.strip("#"), color, rough, emit, spec)
    return _MATS[key]


class Kit:
    def __init__(self, name):
        self.root = bpy.data.objects.new(name, None)
        bpy.context.scene.collection.objects.link(self.root)
        self.name = name

    def _ob(self, bm, color, loc, rot, rough, emit, bevel, smooth):
        me = bpy.data.meshes.new(self.name)
        bm.to_mesh(me)
        bm.free()
        if smooth:
            for p in me.polygons:
                p.use_smooth = True
        me.materials.append(_m(color, rough, emit))
        ob = bpy.data.objects.new(self.name + "_part", me)
        bpy.context.scene.collection.objects.link(ob)
        ob.parent = self.root
        ob.location = loc
        ob.rotation_euler = tuple(math.radians(a) for a in rot)
        if bevel:
            md = ob.modifiers.new("bevel", "BEVEL")
            md.width = bevel
            md.segments = 2
            md.limit_method = "ANGLE"
        return ob

    def box(self, size, loc, color, rot=(0, 0, 0), rough=0.5, emit=0.0, bevel=0.05):
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=size, verts=bm.verts)
        return self._ob(bm, color, loc, rot, rough, emit, min(bevel, min(size) * 0.3), False)

    def cyl(self, r, h, loc, color, rot=(0, 0, 0), r2=None, sides=24, rough=0.5, emit=0.0, bevel=0.03):
        """Cylinder / frustum centred on loc (axis = local z before rot)."""
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=sides, radius1=r,
                              radius2=r if r2 is None else r2, depth=h)
        return self._ob(bm, color, loc, rot, rough, emit, min(bevel, h * 0.3, r * 0.3), True)

    def torus(self, R, r, loc, color, rot=(0, 0, 0), seg=28, ring=10, rough=0.6, emit=0.0):
        bm = bmesh.new()
        rows = []
        for i in range(seg):
            a = 2 * math.pi * i / seg
            row = []
            for j in range(ring):
                b = 2 * math.pi * j / ring
                x = (R + r * math.cos(b)) * math.cos(a)
                y = (R + r * math.cos(b)) * math.sin(a)
                z = r * math.sin(b)
                row.append(bm.verts.new((x, y, z)))
            rows.append(row)
        for i in range(seg):
            for j in range(ring):
                a, b = rows[i][j], rows[(i + 1) % seg][j]
                c, d = rows[(i + 1) % seg][(j + 1) % ring], rows[i][(j + 1) % ring]
                bm.faces.new((a, b, c, d))
        return self._ob(bm, color, loc, rot, rough, emit, 0.0, True)

    def sphere(self, r, loc, color, scale=(1, 1, 1), rough=0.5, emit=0.0):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=r)
        bmesh.ops.scale(bm, vec=scale, verts=bm.verts)
        return self._ob(bm, color, loc, (0, 0, 0), rough, emit, 0.0, True)


    def pic(self, w, h, loc, image, glow=0.9):
        """A picture (assets/textures/<image>) on an upright rectangle facing +y, readable from the front."""
        import os
        me = bpy.data.meshes.new(self.name + "_pic")
        me.from_pydata([(w / 2, 0, -h / 2), (-w / 2, 0, -h / 2), (-w / 2, 0, h / 2), (w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
        uv = me.uv_layers.new(name="uv")
        for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
            uv.data[i].uv = c
        m = S.emit_mat(self.name + "_pic", "#ffffff", glow)
        nt = m.node_tree
        tx = nt.nodes.new("ShaderNodeTexImage")
        tx.image = bpy.data.images.load(os.path.join(S.ROOT, "assets", "textures", image), check_existing=True)
        em = next(n for n in nt.nodes if n.type == "EMISSION")
        nt.links.new(tx.outputs["Color"], em.inputs["Color"])
        me.materials.append(m)
        ob = bpy.data.objects.new(self.name + "_pic", me)
        bpy.context.scene.collection.objects.link(ob)
        ob.parent = self.root
        ob.location = loc
        return ob


# ------------------------------------------------------------------ hand props

def controller(k):
    k.box((1.1, 0.55, 0.32), (0, 0, 0.16), "#2b2f3a", bevel=0.12)
    for sx in (-1, 1):
        k.box((0.36, 0.5, 0.36), (sx * 0.52, -0.15, 0.16), "#2b2f3a", rot=(0, 0, sx * 18), bevel=0.14)
    k.cyl(0.11, 0.12, (-0.28, 0.08, 0.36), "#111318")                           # sticks
    k.cyl(0.11, 0.12, (0.12, -0.1, 0.36), "#111318")
    for (x, y, c) in ((0.38, 0.14, "#ef4444"), (0.48, 0.04, "#3b82f6"), (0.28, 0.04, "#22c55e"), (0.38, -0.06, "#facc15")):
        k.cyl(0.05, 0.06, (x, y, 0.34), c, bevel=0.01)
    k.box((0.3, 0.12, 0.04), (0, 0.12, 0.33), "#60a5fa", emit=0.8, bevel=0.01)  # light bar


def mug(k):
    k.cyl(0.32, 0.8, (0, 0, 0.4), "#f8fafc", sides=24)
    k.cyl(0.27, 0.05, (0, 0, 0.78), "#5b3a1e", bevel=0.0)                       # coffee
    k.torus(0.2, 0.06, (0.36, 0, 0.42), "#f8fafc", rot=(90, 0, 0))
    k.cyl(0.325, 0.12, (0, 0, 0.5), "#ef4444", bevel=0.01)                      # stripe


def knife(k):
    k.box((0.16, 0.8, 0.12), (0, -0.55, 0.06), "#3a2416", bevel=0.05)            # handle
    k.box((0.2, 0.08, 0.16), (0, -0.13, 0.06), "#9ca3af", bevel=0.02)            # bolster
    k.box((0.22, 1.05, 0.03), (0, 0.45, 0.06), "#e5e7eb", rough=0.2, bevel=0.01)  # blade
    k.box((0.12, 0.25, 0.03), (0.04, 0.95, 0.06), "#e5e7eb", rot=(0, 0, 20), rough=0.2, bevel=0.01)


def soda(k):
    k.cyl(0.26, 0.95, (0, 0, 0.475), "#dc2626", sides=24, rough=0.3)
    k.cyl(0.2, 0.05, (0, 0, 0.97), "#d1d5db", rough=0.25)
    k.cyl(0.265, 0.25, (0, 0, 0.55), "#f8fafc", bevel=0.0)                       # label band


def toothbrush(k):
    k.box((0.12, 1.2, 0.1), (0, 0, 0.05), "#38bdf8", bevel=0.04)
    k.box((0.16, 0.32, 0.12), (0, 0.55, 0.15), "#f8fafc", bevel=0.03)            # bristles
    k.box((0.14, 0.2, 0.05), (0, 0.6, 0.24), "#7dd3fc", bevel=0.02)             # toothpaste


def ticket(k):
    k.box((1.0, 0.03, 0.5), (0, 0, 0.25), "#fbbf24", bevel=0.01)
    k.box((0.04, 0.035, 0.5), (0.3, 0, 0.25), "#b45309", bevel=0.0)
    k.box((0.5, 0.035, 0.12), (-0.15, 0, 0.32), "#7c2d12", bevel=0.0)


def remote(k):
    k.box((0.36, 1.2, 0.16), (0, 0, 0.08), "#1f2937", bevel=0.08)
    k.cyl(0.07, 0.04, (0, 0.42, 0.17), "#ef4444", bevel=0.01)
    for i in range(3):
        for j in range(2):
            k.box((0.08, 0.08, 0.03), (-0.07 + j * 0.14, 0.1 - i * 0.16, 0.17), "#9ca3af", bevel=0.01)


def remote_floor(k):
    remote(k)


def cookie(k):
    k.cyl(0.28, 0.12, (0, 0, 0.06), "#c98a4b", sides=20, bevel=0.04)
    rng = random.Random(3)
    for _ in range(5):
        k.box((0.06, 0.06, 0.04), (rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15), 0.13), "#3b2314", bevel=0.01)


def pizza_slice(k):
    me = bmesh.new()
    v = [me.verts.new(p) for p in ((-0.5, 0.7, 0), (0.5, 0.7, 0), (0, -0.7, 0))]
    me.faces.new(v)
    ret = bmesh.ops.extrude_face_region(me, geom=me.faces[:])
    for vv in [g for g in ret["geom"] if isinstance(g, bmesh.types.BMVert)]:
        vv.co.z = 0.08
    k._ob(me, "#f59e0b", (0, 0, 0), (0, 0, 0), 0.6, 0.0, 0.02, False)
    k.box((1.0, 0.18, 0.14), (0, 0.66, 0.07), "#d97706", bevel=0.06)             # crust
    for (x, y) in ((-0.15, 0.3), (0.15, 0.25), (0.0, -0.05), (0.05, 0.45)):
        k.cyl(0.09, 0.03, (x, y, 0.1), "#b91c1c", bevel=0.0)                     # pepperoni


def homework(k):
    k.box((1.3, 1.7, 0.08), (0, 0, 0.04), "#2563eb", bevel=0.03)                 # notebook cover
    k.box((1.2, 1.6, 0.04), (0.02, 0, 0.09), "#f8fafc", bevel=0.01)
    for i in range(6):
        k.box((1.0, 0.025, 0.005), (0.05, 0.6 - i * 0.22, 0.112), "#93c5fd", bevel=0.0)
    k.box((0.08, 0.9, 0.08), (0.3, -0.1, 0.16), "#facc15", rot=(0, 0, 30), bevel=0.02)  # pencil


def clipboard(k):
    """The Rizz Inspector's clipboard: paper side (+y and -y both) with a big red X."""
    k.box((1.4, 0.1, 1.9), (0, 0, 0.95), "#8b5a2b", bevel=0.05)
    k.box((0.6, 0.2, 0.2), (0, 0, 1.86), "#9ca3af", bevel=0.04)
    for s in (-1, 1):
        k.box((1.18, 0.03, 1.55), (0, s * 0.06, 0.92), "#f8fafc", bevel=0.01)
        for r in (45, -45):
            k.box((1.15, 0.03, 0.17), (0, s * 0.085, 0.9), "#dc2626", rot=(0, r, 0), bevel=0.01)


def bouquet(k):
    k.cyl(0.12, 1.0, (0, 0, 0.5), "#16a34a", r2=0.42, bevel=0.02)
    for i, (x, y, z, c) in enumerate(((0, 0, 1.45, "#ef4444"), (0.32, 0.1, 1.25, "#f472b6"), (-0.32, 0.1, 1.25, "#ef4444"),
                                      (0.05, 0.34, 1.2, "#f472b6"), (0.0, -0.34, 1.2, "#ef4444"))):
        k.sphere(0.27, (x, y, z), c, rough=0.8)
        k.sphere(0.1, (x, y, z + 0.2), "#fde047")


def homework_desk(k):
    for i, (dx, dy, r) in enumerate(((0, 0, 0), (0.25, 0.1, 12), (-0.3, -0.05, -9))):
        k.box((1.2, 1.55, 0.02), (dx, dy, 0.012 + i * 0.022), "#f8fafc", rot=(0, 0, r), bevel=0.0)
    k.box((0.08, 0.9, 0.08), (0.5, 0.2, 0.1), "#facc15", rot=(0, 0, 30), bevel=0.02)


# ------------------------------------------------------------------ table / floor props

def lamp(k):
    k.cyl(0.55, 0.15, (0, 0, 0.075), "#374151", bevel=0.05)
    k.cyl(0.08, 2.2, (0, 0, 1.25), "#9ca3af")
    k.cyl(0.65, 0.8, (0, 0, 2.7), "#fde68a", r2=0.38, rough=0.8, emit=0.6)
    k.sphere(0.2, (0, 0, 2.45), "#fff7d6", emit=2.0)


def lamp_broken(k):
    k.cyl(0.55, 0.15, (-0.6, 0.2, 0.075), "#374151", bevel=0.05)                  # base on its side
    k.cyl(0.08, 2.0, (0.2, -0.1, 0.12), "#9ca3af", rot=(0, 90, 25))               # pole lying down
    k.cyl(0.65, 0.8, (1.2, -0.4, 0.45), "#fde68a", r2=0.38, rot=(80, 0, 40), rough=0.8)   # shade tipped over
    rng = random.Random(7)
    for _ in range(6):                                                             # bulb glass shards
        s = rng.uniform(0.1, 0.22)
        k.box((s, s * 0.7, 0.03), (rng.uniform(-1.2, 1.4), rng.uniform(-1.0, 1.0), 0.02), "#e0f2fe",
              rot=(0, 0, rng.uniform(0, 90)), rough=0.15, bevel=0.0)


def mud(k):
    k.cyl(1.4, 0.04, (0, 0, 0.02), "#5b3a1e", sides=14, rough=0.9, bevel=0.0)
    k.cyl(0.8, 0.045, (1.2, 0.6, 0.022), "#4a2e17", sides=11, rough=0.9, bevel=0.0)
    for i in range(4):                                                              # muddy footprints leading off
        side = 0.35 if i % 2 else -0.35
        k.box((0.45, 0.75, 0.02), (1.6 + i * 0.75, -0.6 + side * 0.3, 0.012), "#5b3a1e", rot=(0, 0, -70), rough=0.9,
              bevel=0.0)


def cookie_jar(k):
    k.cyl(0.6, 1.2, (0, 0, 0.6), "#bfe3f5", rough=0.15, sides=28)                  # glass
    k.cyl(0.66, 0.2, (0, 0, 1.3), "#b45309", sides=28)                             # lid
    k.sphere(0.16, (0, 0, 1.48), "#92400e")
    k.box((0.7, 0.04, 0.35), (0, 0.6, 0.65), "#fef3c7", bevel=0.02)                # label
    k.box((0.5, 0.045, 0.08), (0, 0.61, 0.7), "#b45309", bevel=0.0)


def plates_broken(k):
    rng = random.Random(11)
    for _ in range(9):
        s = rng.uniform(0.3, 0.7)
        x, y = rng.uniform(-1.4, 1.4), rng.uniform(-1.1, 1.1)
        k.box((s, s * 0.6, 0.05), (x, y, 0.03), "#f8fafc", rot=(rng.uniform(-8, 8), 0, rng.uniform(0, 180)), rough=0.7,
              bevel=0.01)
        k.box((s * 0.9, 0.04, 0.055), (x, y + s * 0.25, 0.035), "#2563eb", rot=(0, 0, rng.uniform(0, 180)), bevel=0.0)
    k.cyl(0.5, 0.06, (1.0, -0.8, 0.03), "#f8fafc", r2=0.4, rough=0.7)               # one plate still whole


def tray(k):
    k.box((1.8, 1.3, 0.1), (0, 0, 0.05), "#ff7a59", bevel=0.05)
    for sx in (-1, 1):
        k.box((0.08, 1.3, 0.16), (sx * 0.86, 0, 0.12), "#e8663f", bevel=0.03)
    k.cyl(0.35, 0.08, (-0.45, 0.15, 0.14), "#f8fafc", rough=0.6)                     # plate
    k.sphere(0.24, (-0.45, 0.15, 0.24), "#fbbf24", scale=(1, 1, 0.5))               # mac and cheese
    k.box((0.55, 0.4, 0.22), (0.35, 0.25, 0.21), "#7cb342", bevel=0.06)              # salad cup
    k.box((0.3, 0.3, 0.45), (0.45, -0.35, 0.32), "#f8fafc", bevel=0.05)              # milk carton
    k.box((0.31, 0.31, 0.12), (0.45, -0.35, 0.4), "#3b82f6", bevel=0.02)
    k.box((0.5, 0.35, 0.1), (-0.3, -0.35, 0.15), "#c98a4b", bevel=0.04)              # cookie


def plate_stack(k):
    for i in range(5):
        k.cyl(0.75, 0.08, (0, 0, 0.05 + i * 0.1), "#f8fafc", r2=0.65, rough=0.7)
        k.cyl(0.76, 0.02, (0, 0, 0.08 + i * 0.1), "#60a5fa", bevel=0.0)


def pizza_box(k):
    k.box((2.4, 2.4, 0.3), (0, 0, 0.15), "#d4a373", rough=0.8)
    k.box((2.4, 0.06, 2.4), (0, -1.2, 1.3), "#d4a373", rot=(-15, 0, 0), rough=0.8)  # open lid
    k.box((1.2, 0.07, 0.5), (0, -1.22, 1.6), "#dc2626", rot=(-15, 0, 0), rough=0.8)
    k.cyl(1.05, 0.08, (0, 0, 0.34), "#d97706")
    k.cyl(0.95, 0.06, (0, 0, 0.39), "#f59e0b")
    for a in range(8):
        r = 0.55 if a % 2 else 0.3
        k.cyl(0.13, 0.04, (r * math.cos(a), r * math.sin(a), 0.43), "#b91c1c", bevel=0.0)


def nest(k):
    for i in range(3):
        k.torus(0.7 - i * 0.05, 0.16, (0, 0, 0.18 + i * 0.13), ("#7a5230", "#8b6238", "#6b4423")[i])
    k.cyl(0.62, 0.12, (0, 0, 0.12), "#6b4423")
    for (x, y) in ((-0.18, 0.1), (0.15, 0.12), (0.0, -0.18)):
        k.sphere(0.17, (x, y, 0.32), "#bfdbfe", scale=(1, 1, 1.3))                   # eggs


def night_light(k):
    k.box((0.5, 0.15, 0.5), (0, 0, 0.25), "#f8fafc", bevel=0.06)
    k.sphere(0.2, (0, 0.1, 0.3), "#fff3a0", scale=(1, 0.6, 1), emit=4.0)


def console(k):
    k.box((3.0, 1.4, 1.2), (0, 0, 0.6), "#8b5a2b", rough=0.7)                    # TV stand
    k.box((2.8, 0.25, 1.6), (0, -0.2, 2.0), "#111318", rough=0.3, bevel=0.06)     # TV
    k.box((2.5, 0.05, 1.35), (0, -0.06, 2.0), "#38bdf8", emit=1.2, bevel=0.0)     # game on screen
    k.box((1.6, 0.06, 0.35), (0, -0.04, 2.25), "#22c55e", emit=1.4, bevel=0.0)
    k.box((0.9, 0.8, 0.25), (0.6, 0.1, 1.33), "#f8fafc", bevel=0.06)              # console


def skateboard(k):
    k.box((0.8, 2.6, 0.08), (0, 0, 0.36), "#7c3aed", bevel=0.04)
    k.box((0.78, 2.4, 0.01), (0, 0, 0.405), "#1f2937", bevel=0.0)                 # grip tape
    for y in (-0.85, 0.85):
        k.box((0.6, 0.12, 0.12), (0, y, 0.26), "#9ca3af", bevel=0.02)
        for x in (-0.33, 0.33):
            k.cyl(0.12, 0.12, (x, y, 0.13), "#facc15", rot=(0, 90, 0))


def bike(k):
    for y in (-1.6, 1.6):
        k.torus(0.8, 0.12, (0, y, 0.92), "#111318", rot=(0, 90, 0))
        k.cyl(0.08, 0.2, (0, y, 0.92), "#9ca3af", rot=(0, 90, 0))
        for a in range(0, 180, 45):                                                   # spokes
            k.box((0.03, 1.5, 0.03), (0, y, 0.92), "#d1d5db", rot=(a, 0, 0), bevel=0.0)
    col = "#ef4444"
    k.box((0.14, 2.1, 0.14), (0, 0.1, 1.75), col, rot=(-8, 0, 0), bevel=0.05)        # top tube
    k.box((0.14, 1.8, 0.14), (0, -0.6, 1.25), col, rot=(38, 0, 0), bevel=0.05)        # down tube
    k.box((0.14, 0.14, 1.3), (0, -0.55, 1.55), col, rot=(-15, 0, 0), bevel=0.05)      # seat tube
    k.box((0.14, 0.14, 1.2), (0, 1.35, 1.45), col, rot=(18, 0, 0), bevel=0.05)        # fork
    k.box((0.4, 0.8, 0.14), (0, -0.75, 2.27), "#1f2937", bevel=0.06)                   # seat
    k.box((1.4, 0.12, 0.12), (0, 1.15, 2.2), "#1f2937", bevel=0.04)                    # handlebar
    k.cyl(0.18, 0.2, (0, -0.1, 0.92), "#9ca3af", rot=(0, 90, 0))                        # pedals hub


def swing_set(k):
    wood, rope = "#8b5a2b", "#d6c4a8"
    for x in (-4.8, 4.8):
        for dy in (-1.6, 1.6):
            k.box((0.35, 0.35, 7.3), (x, dy * 0.5, 3.4), wood, rot=(math.degrees(math.atan2(dy, 7.0)) * -1, 0, 0),
                  bevel=0.06)
    k.box((10.0, 0.4, 0.4), (0, 0, 6.9), wood, bevel=0.06)
    for x in (-2.2, 2.2):
        for dx in (-0.55, 0.55):
            k.cyl(0.05, 5.2, (x + dx, 0, 4.25), rope, sides=8)
        k.box((1.4, 0.6, 0.12), (x, 0, 1.6), "#ef4444" if x < 0 else "#3b82f6", bevel=0.04)   # seats


def bleachers(k):
    for i in range(4):
        z = 0.9 + i * 1.0
        y = 2.0 - i * 1.3
        k.box((12.0, 1.0, 0.18), (0, y, z), "#cbd5e1", rough=0.3, bevel=0.03)              # bench plank
        k.box((12.0, 0.12, z - 0.1), (0, y + 0.55, (z - 0.1) / 2), "#64748b", bevel=0.0)      # riser
    for x in (-5.8, -2, 2, 5.8):
        k.box((0.2, 5.4, 0.2), (x, 0.0, 2.2), "#475569", rot=(-37, 0, 0), bevel=0.03)


def stairs(k):
    for i in range(6):
        k.box((5.0, 1.0, 0.5 * (i + 1)), (0, 2.5 - i * 1.0, 0.25 * (i + 1)), "#d6d3d1", rough=0.8, bevel=0.04)
    for x in (-2.6, 2.6):
        k.box((0.15, 6.4, 0.15), (x, 0, 3.4), "#9ca3af", rot=(-26, 0, 0), bevel=0.04)       # rails
        for i in range(4):
            k.box((0.12, 0.12, 1.2), (x, 2.2 - i * 1.6, 0.5 * (2 + i * 1.6) + 0.6), "#9ca3af", bevel=0.03)


# ------------------------------------------------------------------ cooties props (2026-11-19)

def marker(k):
    # chunky cartoon marker (about 1.7x real size, so it reads in a medium shot)
    k.cyl(0.24, 1.9, (0, 0, 0.95), "#f8fafc", sides=16, bevel=0.05)                    # barrel
    k.cyl(0.26, 0.7, (0, 0, 2.15), "#16a34a", sides=16, bevel=0.05)                     # cap
    k.cyl(0.25, 0.3, (0, 0, 0.6), "#16a34a", sides=16, bevel=0.03)                      # colour band
    k.cyl(0.11, 0.24, (0, 0, 2.62), "#16a34a", r2=0.04, sides=12, bevel=0.0)            # nib


def pool_noodle(k):
    k.cyl(0.32, 5.0, (0, 1.9, 0.32), "#f472b6", rot=(90, 0, 0), sides=10, rough=0.7, bevel=0.06)
    k.cyl(0.12, 5.02, (0, 1.9, 0.32), "#be185d", rot=(90, 0, 0), sides=10, bevel=0.0)   # hollow core


def oven_mitt(k):
    k.box((0.75, 0.6, 1.0), (0, 0, 0.5), "#ef4444", rough=0.9, bevel=0.22)
    k.box((0.3, 0.45, 0.55), (0.42, 0.05, 0.62), "#ef4444", rot=(0, 25, 0), rough=0.9, bevel=0.12)  # thumb
    k.box((0.8, 0.65, 0.25), (0, 0, 0.05), "#fde68a", rough=0.9, bevel=0.08)            # cuff


def mailbag(k):
    k.box((1.5, 0.6, 1.2), (0, 0, 0.6), "#1e3a8a", rough=0.8, bevel=0.15)
    k.box((1.52, 0.62, 0.45), (0, 0.02, 1.0), "#1e40af", rough=0.8, bevel=0.1)          # flap
    for i, c in enumerate(("#f8fafc", "#fde68a", "#f8fafc")):                            # letters poking out
        k.box((0.5, 0.06, 0.4), (-0.4 + i * 0.4, -0.1, 1.3), c, rot=(0, 0, 6 - i * 6), bevel=0.01)


def microphone(k):
    k.cyl(0.6, 0.12, (0, 0, 0.06), "#1f2937", sides=20)
    k.cyl(0.07, 4.2, (0, 0, 2.15), "#4b5563", sides=10, bevel=0.0)
    k.cyl(0.12, 0.6, (0, 0.1, 4.35), "#111827", rot=(-25, 0, 0), sides=12)
    k.sphere(0.2, (0, 0.25, 4.65), "#9ca3af", rough=0.3)


def soccer_ball(k):
    k.sphere(0.65, (0, 0, 0.65), "#f8fafc", rough=0.4)
    for i in range(12):                                   # small dark patches spread over the whole ball
        th = math.acos(1 - 2 * (i + 0.5) / 12)
        ph = math.pi * (1 + 5 ** 0.5) * i
        x, y, z = math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)
        k.sphere(0.13, (0.6 * x, 0.6 * y, 0.65 + 0.6 * z), "#111827", rough=0.4)


def cereal_bowl(k):
    k.cyl(0.65, 0.5, (0, 0, 0.25), "#60a5fa", r2=0.8, sides=24, bevel=0.04)
    k.cyl(0.72, 0.06, (0, 0, 0.47), "#fef3c7", sides=24, bevel=0.0)                     # milk
    for i in range(9):
        a = i * 0.7
        k.torus(0.1, 0.04, (math.cos(a) * 0.4 * (i % 3) / 2, math.sin(a) * 0.4 * (i % 3) / 2, 0.52),
                ("#f59e0b", "#ef4444", "#22c55e")[i % 3], seg=10, ring=6)
    k.box((0.12, 1.1, 0.06), (0.35, 0.2, 0.62), "#d1d5db", rot=(20, 0, 30), rough=0.25, bevel=0.02)  # spoon


def wedding_arch(k):
    for x in (-3.4, 3.4):
        k.box((0.4, 0.4, 6.0), (x, 0, 3.0), "#f8fafc", bevel=0.08)
    for i in range(9):                                                                   # arched top
        a = math.radians(180 * i / 8)
        k.box((0.5, 0.5, 0.9), (-3.4 * math.cos(a), 0, 6.0 + 1.6 * math.sin(a)), "#f8fafc", rot=(0, -90 + 180 * i / 8, 0), bevel=0.08)
    for i in range(14):                                                                  # flowers
        a = math.radians(180 * i / 13)
        k.sphere(0.32, (-3.4 * math.cos(a), 0.25, 6.0 + 1.6 * math.sin(a)), ("#f9a8d4", "#fde68a", "#f8fafc")[i % 3])
    for x in (-3.4, 3.4):
        for j in range(4):
            k.sphere(0.28, (x, 0.25, 1.2 + j * 1.3), ("#f9a8d4", "#86efac")[j % 2])


def rocking_chair(k):
    wood = "#92400e"
    for x in (-0.9, 0.9):
        k.box((0.2, 2.6, 0.2), (x, 0, 0.15), wood, rot=(0, 0, 0), bevel=0.06)           # rockers
        k.box((0.2, 0.2, 1.4), (x, 0.8, 0.85), wood, bevel=0.05)
        k.box((0.2, 0.2, 3.4), (x, -0.8, 1.9), wood, rot=(-8, 0, 0), bevel=0.05)
        k.box((0.18, 1.6, 0.18), (x, 0.05, 2.3), wood, bevel=0.05)                     # arms
    k.box((2.0, 1.8, 0.25), (0, 0, 1.55), wood, bevel=0.06)                             # seat
    k.box((1.6, 0.18, 2.0), (0, -0.85, 2.9), wood, rot=(-8, 0, 0), bevel=0.06)          # back
    k.box((1.7, 1.5, 0.2), (0, 0.05, 1.75), "#dc2626", rough=0.9, bevel=0.08)           # cushion


def shelf_photo(k):
    k.box((3.0, 0.9, 0.18), (0, 0, 0), "#a16207", bevel=0.04)
    k.box((1.0, 0.12, 1.2), (-0.6, 0.0, 0.7), "#78350f", rot=(-8, 0, 0), bevel=0.04)    # frame
    k.box((0.8, 0.04, 1.0), (-0.6, 0.07, 0.7), "#93c5fd", rot=(-8, 0, 0), bevel=0.0)    # photo
    k.box((0.3, 0.05, 0.45), (-0.6, 0.1, 0.6), "#ef4444", rot=(-8, 0, 0), bevel=0.0)    # kid in the photo
    k.box((0.22, 0.05, 0.22), (-0.6, 0.1, 0.92), "#facc15", rot=(-8, 0, 0), bevel=0.0)


def sandbox(k):
    for (sx, sy, x, y) in ((9.0, 0.6, 0, 3.9), (9.0, 0.6, 0, -3.9), (0.6, 8.4, 4.2, 0), (0.6, 8.4, -4.2, 0)):
        k.box((sx, sy, 0.9), (x, y, 0.45), "#a16207", rough=0.8, bevel=0.08)
    k.box((7.8, 7.2, 0.5), (0, 0, 0.3), "#f2d48a", rough=1.0, bevel=0.0)                # sand
    k.box((1.0, 1.0, 0.8), (-2.5, 1.5, 0.75), "#ef4444", rot=(0, 0, 20), bevel=0.12)    # toy bucket
    k.box((0.4, 1.2, 0.15), (2.0, -1.8, 0.6), "#3b82f6", rot=(10, 0, -30), bevel=0.05)  # spade
    for i in range(5):                                                                   # mounds
        k.sphere(0.9, (-2.6 + i * 1.3, -0.6 + (i % 2) * 1.4, 0.45), "#ebc877", scale=(1, 1, 0.45), rough=1.0)


def slide(k):
    k.box((3.0, 3.0, 0.3), (0, -3.0, 5.0), "#f59e0b", bevel=0.08)                       # deck
    for (x, y) in ((-1.4, -4.4), (1.4, -4.4), (-1.4, -1.6), (1.4, -1.6)):
        k.cyl(0.18, 5.0, (x, y, 2.5), "#2563eb", sides=12)
    for i in range(6):                                                                   # ladder
        k.box((2.0, 0.2, 0.2), (0, -4.6, 0.8 * (i + 1)), "#2563eb", bevel=0.05)
    k.box((2.4, 8.0, 0.25), (0, 2.4, 2.6), "#ef4444", rot=(-35, 0, 0), bevel=0.06)       # chute
    for x in (-1.25, 1.25):
        k.box((0.18, 8.0, 0.6), (x, 2.4, 2.9), "#dc2626", rot=(-35, 0, 0), bevel=0.05)
    for x in (-1.4, 1.4):
        k.box((0.15, 3.0, 0.15), (x, -3.0, 6.2), "#2563eb", bevel=0.04)                 # rails


def jungle_gym(k):
    blue, yel = "#2563eb", "#facc15"
    for x in (-3.0, 0.0, 3.0):
        for y in (-1.5, 1.5):
            k.cyl(0.14, 5.0, (x, y, 2.5), blue, sides=10)
    for z in (1.6, 3.2, 4.8):
        for y in (-1.5, 1.5):
            k.cyl(0.11, 6.0, (0, y, z), yel, rot=(0, 90, 0), sides=10)
        for x in (-3.0, 0.0, 3.0):
            k.cyl(0.11, 3.0, (x, 0, z), yel, rot=(90, 0, 0), sides=10)


def exam_bed(k):
    k.box((2.6, 6.0, 0.5), (0, 0, 2.6), "#93c5fd", rough=0.7, bevel=0.12)                # padded top
    k.box((2.7, 6.1, 0.2), (0, 0, 2.3), "#e5e7eb", bevel=0.05)
    for (x, y) in ((-1.1, -2.6), (1.1, -2.6), (-1.1, 2.6), (1.1, 2.6)):
        k.box((0.25, 0.25, 2.2), (x, y, 1.1), "#9ca3af", bevel=0.04)
    k.box((2.4, 1.6, 0.2), (0, -2.3, 3.1), "#bfdbfe", rot=(-20, 0, 0), bevel=0.08)       # pillow end
    k.box((2.5, 5.8, 0.04), (0, 0.3, 2.87), "#f8fafc", rough=0.9, bevel=0.0)           # paper sheet


def medical_cabinet(k):
    k.box((4.0, 1.6, 3.2), (0, 0, 1.6), "#f8fafc", bevel=0.06)
    k.box((4.1, 1.7, 0.15), (0, 0, 3.25), "#cbd5e1", bevel=0.04)
    for x in (-1.0, 1.0):
        k.box((1.85, 0.06, 2.8), (x, 0.82, 1.6), "#e2e8f0", bevel=0.02)
        k.box((0.12, 0.1, 0.6), (x * 0.2, 0.88, 1.8), "#94a3b8", bevel=0.02)
    k.box((1.2, 0.1, 1.2), (0, 0.85, 4.6), "#f8fafc", bevel=0.04)                       # red cross sign
    k.box((0.8, 0.12, 0.25), (0, 0.9, 4.6), "#ef4444", bevel=0.0)
    k.box((0.25, 0.12, 0.8), (0, 0.9, 4.6), "#ef4444", bevel=0.0)
    k.cyl(0.3, 0.7, (1.3, 0, 3.7), "#fbbf24", sides=12)                                  # jar of lollipops
    for i in range(4):
        k.sphere(0.13, (1.15 + i * 0.1, 0.1 * (i % 2), 4.25), ("#ef4444", "#22c55e", "#3b82f6", "#f472b6")[i])



# ------------------------------------------------------------------ the maze (2026-11-20)

STONE, STONE2, GROOVE, IVY = "#8a8e93", "#9da0a3", "#55595e", "#2f8f3a"


def maze_door(k):
    """One leaf of the great gate: a 36-stud stone slab with iron bands (slides sideways to shut)."""
    k.box((7.4, 2.0, 36.0), (0, 0, 18.0), STONE, rough=0.9, bevel=0.1)
    for z in range(3, 36, 3):
        k.box((7.5, 2.06, 0.18), (0, 0, z), GROOVE, rough=0.9, bevel=0.0)
    for z in (6.0, 18.0, 30.0):
        k.box((7.6, 2.3, 0.8), (0, 0, z), "#3a3f47", rough=0.45, bevel=0.06)
        for x in (-2.8, 0.0, 2.8):
            k.sphere(0.28, (x, 1.18, z), "#2b2f36", rough=0.4)
    k.box((1.2, 0.3, 14.0), (2.4, 1.05, 22.0), IVY, rough=0.9, bevel=0.05)


def maze_slab(k):
    """A moving maze wall segment, 16 long x 3 thick x 36 tall (slides across a hall at night)."""
    k.box((16.0, 3.0, 36.0), (0, 0, 18.0), STONE, rough=0.9, bevel=0.1)
    for z in range(3, 36, 3):
        k.box((16.1, 3.06, 0.18), (0, 0, z), GROOVE, rough=0.9, bevel=0.0)
    k.box((16.6, 3.6, 0.8), (0, 0, 36.4), "#b9bcbf", rough=0.85, bevel=0.05)
    k.box((16.5, 3.5, 1.2), (0, 0, 0.6), "#3f7d36", rough=0.95, bevel=0.05)
    for (x, L) in ((-5.0, 16.0), (3.5, 11.0)):
        k.box((2.2, 3.4, L), (x, 0, 36 - L / 2), IVY, rough=0.9, bevel=0.05)


def door_leaf(k):
    """The tiny door's wooden leaf, hinged at x = 0 and extending to +x (swing it with path yaw)."""
    k.box((3.5, 0.3, 5.5), (1.8, 0, 2.75), "#7c4a24", rough=0.7, bevel=0.06)
    for z in (1.0, 4.4):
        k.box((3.6, 0.42, 0.35), (1.8, 0, z), "#3a3f47", rough=0.45, bevel=0.04)
    k.sphere(0.2, (3.1, 0.28, 2.7), "#facc15", rough=0.3)


def statue_broken(k):
    """A broken stone statue on a pedestal: legs and half a torso standing, the head on the ground."""
    k.box((4.0, 4.0, 2.4), (0, 0, 1.2), STONE2, rough=0.9, bevel=0.15)
    k.box((4.4, 4.4, 0.4), (0, 0, 2.5), STONE, rough=0.9, bevel=0.1)
    for x in (-0.6, 0.6):
        k.box((1.0, 1.0, 3.0), (x, 0, 4.2), STONE2, rough=0.9, bevel=0.1)
    k.box((2.4, 1.2, 2.0), (0, 0, 6.6), STONE2, rough=0.9, bevel=0.1)
    k.box((1.2, 1.1, 0.8), (-0.4, 0.1, 7.9), STONE2, rot=(0, 25, 10), rough=0.9, bevel=0.1)
    k.box((1.0, 1.0, 1.0), (1.5, 0.2, 3.2), STONE2, rot=(30, 10, 0), rough=0.9, bevel=0.1)
    k.box((1.6, 1.6, 1.6), (2.6, 2.0, 0.8), STONE2, rot=(15, 0, 35), rough=0.9, bevel=0.2)
    for x in (2.3, 2.9):
        k.box((0.3, 0.1, 0.3), (x, 2.75, 1.05), "#3b3f45", rot=(15, 0, 35), rough=0.9, bevel=0.0)
    k.box((1.5, 0.35, 6.0), (-1.4, 2.0, 4.0), IVY, rough=0.9, bevel=0.05)


def puddle(k):
    """A dark, shiny puddle with two ripple rings (the stomps make it ripple)."""
    k.cyl(2.2, 0.05, (0, 0, 0.04), "#1e3a5f", rough=0.05, bevel=0.0, sides=28)
    k.cyl(1.4, 0.06, (0.4, -0.5, 0.045), "#27507d", rough=0.04, bevel=0.0, sides=24)
    k.torus(1.0, 0.05, (0.3, 0.2, 0.08), "#9cc3e6", rough=0.1)
    k.torus(1.6, 0.04, (0.3, 0.2, 0.08), "#7ea7cf", rough=0.1)


def fallen_slab(k):
    """A big wall slab fallen against the wall behind it (-y), leaving a low gap underneath to hide in."""
    k.box((9.0, 1.6, 9.5), (0, -1.8, 3.6), STONE, rot=(-48, 0, 0), rough=0.9, bevel=0.12)
    for (x, y, sz) in ((-4.0, 1.2, 1.2), (4.2, 0.8, 1.0), (3.4, 2.0, 0.7), (-3.0, 2.1, 0.6)):
        k.box((sz, sz, sz), (x, y, sz / 2), STONE2, rot=(0, 0, 25), rough=0.9, bevel=0.1)
    k.box((2.0, 0.4, 5.0), (-2.5, -0.2, 6.0), IVY, rot=(-48, 0, 0), rough=0.9, bevel=0.05)


def _maze_lines(k, w, h, y, z0, color="#3b2f2f", seed=3):
    r = random.Random(seed)
    for i in range(7):
        horiz = r.random() < 0.5
        L = r.uniform(0.25, 0.7) * (w if horiz else h)
        x, z = r.uniform(-w / 2 + 0.1, w / 2 - 0.1), r.uniform(z0 - h / 2 + 0.1, z0 + h / 2 - 0.1)
        sx, sz = (L, 0.05) if horiz else (0.05, L)
        x = max(-w / 2 + sx / 2, min(w / 2 - sx / 2, x))
        z = max(z0 - h / 2 + sz / 2, min(z0 + h / 2 - sz / 2, z))
        k.box((sx, 0.02, sz), (x, y, z), color, rough=0.8, bevel=0.0)


def map_paper(k):
    """A hand-drawn paper map of the maze (held up in the fist, face toward +y)."""
    k.box((1.5, 0.04, 1.15), (0, 0, 0.58), "#f3e3bf", rough=0.85, bevel=0.0)
    _maze_lines(k, 1.4, 1.05, 0.03, 0.58)


def map_stack(k):
    """A tall wobbly stack of paper maps (stack several to reach a ceiling)."""
    r = random.Random(9)
    z = 0.0
    while z < 9.6:
        t = r.uniform(0.25, 0.6)
        k.box((2.4, 1.8, t), (r.uniform(-0.15, 0.15), r.uniform(-0.12, 0.12), z + t / 2),
              r.choice(("#f3e3bf", "#efe0bb", "#f8ecd0", "#e9d6aa")), rot=(0, 0, r.uniform(-6, 6)), rough=0.9, bevel=0.0)
        z += t
    k.box((2.0, 0.02, 1.4), (0.1, 0.92, 9.0), "#f3e3bf", rot=(70, 0, 8), rough=0.9, bevel=0.0)


def map_pile(k):
    """Maps spread on a desk, the same corner circled in red on every one (top at z ~0.3)."""
    r = random.Random(4)
    for i in range(6):
        x, y = r.uniform(-1.1, 1.1), r.uniform(-0.6, 0.6)
        k.box((1.5, 1.15, 0.04), (x, y, 0.05 + i * 0.045), "#f3e3bf", rot=(0, 0, r.uniform(-20, 20)), rough=0.9, bevel=0.0)
        k.torus(0.18, 0.025, (x + 0.45, y - 0.3, 0.09 + i * 0.045), "#dc2626", rough=0.6)


def pizza_box_open(k):
    """An open pizza box, lid up, completely empty except crumbs."""
    k.box((2.4, 2.4, 0.3), (0, 0, 0.15), "#d4a373", rough=0.8)
    k.box((2.2, 2.2, 0.04), (0, 0, 0.31), "#c08a5a", rough=0.85, bevel=0.0)
    k.box((2.4, 0.06, 2.4), (0, -1.2, 1.3), "#d4a373", rot=(-15, 0, 0), rough=0.8)
    k.box((1.2, 0.07, 0.5), (0, -1.22, 1.6), "#dc2626", rot=(-15, 0, 0), rough=0.8)
    for (x, y) in ((0.3, 0.2), (-0.5, -0.1), (0.1, -0.6)):
        k.box((0.12, 0.12, 0.06), (x, y, 0.35), "#b45309", rough=0.9, bevel=0.0)


def finish_ribbon(k):
    """Two posts with a finish banner on top and a ribbon across (race finish line)."""
    for x in (-4.0, 4.0):
        k.box((0.35, 0.35, 4.6), (x, 0, 2.3), "#f8fafc", rough=0.5, bevel=0.05)
    k.box((8.4, 0.2, 1.0), (0, 0, 4.3), "#16a34a", rough=0.6, bevel=0.05)
    k.box((8.0, 0.06, 0.14), (0, 0, 2.7), "#ef4444", rough=0.6, bevel=0.0)
    for x in range(-3, 4):
        k.box((0.45, 0.22, 0.45), (x * 1.1, 0.02, 4.3), "#111827" if x % 2 else "#ffffff", rough=0.6, bevel=0.0)


# ------------------------------------------------------------------ the streak funeral (2026-12-26)

def coffin(k, awake=False):
    """A tiny open coffin on a draped stand, a sleepy streak flame tucked in. The lid is its own prop (coffin_lid)."""
    k.box((3.6, 1.7, 1.5), (0, 0, 0.75), "#6d28d9", rough=0.8, bevel=0.08)           # draped stand
    k.box((3.7, 1.8, 0.14), (0, 0, 1.45), "#facc15", rough=0.5, bevel=0.03)
    wood, W, D, H, z = "#7a4522", 4.4, 2.2, 1.15, 1.55
    k.box((W, D, 0.14), (0, 0, z + 0.07), wood)
    for y in (-D / 2 + 0.08, D / 2 - 0.08):
        k.box((W, 0.16, H), (0, y, z + H / 2), wood)
    for x in (-W / 2 + 0.08, W / 2 - 0.08):
        k.box((0.16, D, H), (x, 0, z + H / 2), wood)
    k.box((W - 0.3, D - 0.3, 0.5), (0, 0, z + 0.4), "#fdf2f8", rough=0.9, bevel=0.15)  # pillow
    for x in (-1.3, 1.3):                                                              # gold handles
        k.box((0.7, 0.12, 0.16), (x, D / 2 + 0.1, z + 0.6), "#facc15", rough=0.3)
    fz = z + 1.05
    k.sphere(0.62, (0, 0.1, fz), "#f97316", scale=(1, 0.8, 1), emit=0.5)               # the flame
    k.cyl(0.5, 0.8, (0.05, 0.1, fz + 0.62), "#f97316", r2=0.02, emit=0.5)
    k.sphere(0.36, (0, 0.42, fz - 0.12), "#fde047", scale=(1, 0.6, 1), emit=0.6)
    for x in (-0.22, 0.22):                                                            # x x eyes (awake: big round ones)
        if awake:
            k.sphere(0.17, (x, 0.62, fz + 0.12), "#1f2937", scale=(0.8, 0.5, 1.2))
            k.sphere(0.06, (x - 0.04, 0.72, fz + 0.2), "#ffffff", emit=1.0)
            continue
        for a in (45, -45):
            k.box((0.26, 0.05, 0.07), (x, 0.7, fz + 0.12), "#1f2937", rot=(0, a, 0), bevel=0.0)


def coffin_awake(k):
    """The coffin after the streak is saved: the flame is alive again."""
    coffin(k, awake=True)


def coffin_lid(k):
    """The lid: origin on the hinge (the coffin's back top edge). pitch 0 = shut, about 105 = wide open."""
    wood, W, D, H = "#8a5028", 4.6, 2.4, 0.95
    k.box((W, D, 0.16), (0, D / 2 - 0.1, H), wood)
    for y in (0.0, D - 0.2):
        k.box((W, 0.16, H), (0, y, H / 2), wood)
    for x in (-W / 2 + 0.08, W / 2 - 0.08):
        k.box((0.16, D, H), (x, D / 2 - 0.1, H / 2), wood)
    k.box((W - 0.4, D - 0.4, 0.06), (0, D / 2 - 0.1, H - 0.12), "#fbcfe8", rough=0.9, bevel=0.0)
    k.box((0.5, 0.08, 0.5), (0, D - 0.06, H / 2), "#facc15", rough=0.3, rot=(0, 45, 0))


def ceiling_photo(k):
    k.box((2.6, 0.1, 2.15), (0, 0, 1.075), "#ffffff", rough=0.6, bevel=0.03)
    k.pic(2.36, 1.88, (0, 0.06, 1.1), "streak_ceiling.png")


def ceiling_wall(k):
    """A big corkboard with rows and rows of blurry ceiling pictures."""
    k.box((12.4, 0.3, 8.4), (0, 0, 4.6), "#5b3a1e", rough=0.7, bevel=0.08)
    k.pic(12.0, 8.0, (0, 0.17, 4.6), "streak_wall.png")
    for x in (-5.0, 5.0):
        k.box((0.4, 0.4, 1.0), (x, -0.1, 0.5), "#5b3a1e", rough=0.7)


def last_photo(k):
    """A giant phone showing the last picture: blurry, crooked, half a thumb."""
    k.box((4.3, 0.4, 7.1), (0, 0, 3.55), "#15161a", rough=0.3, bevel=0.2)
    k.pic(3.9, 6.5, (0, 0.22, 3.55), "streak_final.png")


def funeral_flowers(k):
    """A round flower wreath on a stand."""
    for x in (-0.5, 0.5):
        k.box((0.12, 0.12, 3.4), (x, -0.25, 1.7), "#8a5a33", rot=(8, 0, 0), rough=0.7)
    k.torus(0.95, 0.3, (0, 0, 3.2), "#2f8f46", rot=(90, 0, 0), rough=0.8)
    for i in range(12):
        a = 2 * math.pi * i / 12
        k.sphere(0.27, (0.95 * math.cos(a), 0.22, 3.2 + 0.95 * math.sin(a)), ("#f9a8d4", "#ffffff", "#c4b5fd")[i % 3],
                 rough=0.7)


def _pfp(k, which):
    """A big profile-picture card: photo, name bar, blue tick."""
    k.box((4.4, 0.3, 5.4), (0, 0, 2.7), "#ffffff", rough=0.5, bevel=0.15)
    k.pic(4.0, 4.0, (0, 0.17, 3.2), "pfp_%s.png" % which, glow=0.85)
    k.box((2.3, 0.1, 0.3), (0.65, 0.14, 0.78), "#334155", bevel=0.05)
    k.box((1.5, 0.1, 0.2), (1.05, 0.14, 0.38), "#cbd5e1", bevel=0.05)
    k.cyl(0.26, 0.1, (-1.65, 0.16, 0.65), "#3b82f6", rot=(90, 0, 0), emit=0.3)


def balloons(k):
    for i, (x, y, z, c) in enumerate(((-0.9, 0, 6.0, "#ef4444"), (0.1, 0.3, 7.0, "#facc15"), (1.0, 0, 5.9, "#3b82f6"),
                                      (0.2, -0.5, 5.4, "#22c55e"))):
        k.sphere(0.72, (x, y, z), c, scale=(1, 1, 1.2), rough=0.25)
        k.cyl(0.03, z - 0.8, (x * 0.5, y * 0.5, (z - 0.8) / 2 + 0.1), "#f8fafc", rot=(0, math.degrees(math.atan2(x, z)), 0), sides=6, bevel=0)
    k.box((0.7, 0.7, 0.5), (0, 0, 0.25), "#a855f7")


def party_banner(k):
    """Two poles, a string of coloured flags."""
    for x in (-7.2, 7.2):
        k.box((0.35, 0.35, 9.4), (x, 0, 4.7), "#f8fafc", rough=0.5)
    cols = ("#ef4444", "#facc15", "#22c55e", "#3b82f6", "#ec4899")
    for i in range(13):
        x = -6.6 + i * 1.1
        z = 8.7 - 0.9 * (1 - (x / 7.2) ** 2)
        k.box((1.15, 0.06, 0.08), (x, 0, z), "#ffffff", bevel=0.0)
        k.cyl(0.55, 0.08, (x, 0.05, z - 0.5), cols[i % 5], rot=(90, 180, 0), sides=3, bevel=0)


for _n in "pigeon group none sunny vince teacher mayor principal blaze final turkey".split():
    globals()["pfp_" + _n] = (lambda w: lambda k: _pfp(k, w))(_n)

# ------------------------------------------------------------------ the camera roll museum (2026-12-26)

def _txt(k, body, loc, size, color, emit=0.8):
    import sets_school
    t = sets_school.text(body, loc, size, color, emit=emit)
    t.parent = k.root
    return t


def _gallery(k, which, w=9.0, h=11.57):
    """A giant gold frame holding a whole camera roll, hung on the wall."""
    z = 1.0 + h / 2
    for sx in (-1, 1):
        k.box((0.5, 0.45, h + 1.0), (sx * (w / 2 + 0.25), 0, z), "#d9a531", rough=0.3)
    for sz in (-1, 1):
        k.box((w + 1.0, 0.45, 0.5), (0, 0, z + sz * (h / 2 + 0.25)), "#d9a531", rough=0.3)
    k.box((w, 0.2, h), (0, -0.1, z), "#f7f2e6", bevel=0)
    k.pic(w, h, (0, 0.06, z), "museum_%s.png" % which, glow=0.85)


for _n, _wh in dict(finn=(9.0, 11.57), mayor=(9.0, 11.57), sandwich=(9.0, 11.57), turkey=(7.4, 11.8), screens=(8.4, 11.55)).items():
    globals()["wall_" + _n] = (lambda n, wh: lambda k: _gallery(k, n, *wh))(_n, _wh)


def _delphone(k, which):
    """A giant phone asking "Delete photo?"."""
    k.box((4.1, 0.4, 7.1), (0, 0, 3.55), "#15161a", rough=0.3, bevel=0.25)
    k.pic(3.75, 6.67, (0, 0.22, 3.55), "museum_%s.png" % which, glow=0.95)


for _n in "turkey sunny mom finn sandwich".split():
    globals()["del_" + _n] = (lambda n: lambda k: _delphone(k, "del_" + n))(_n)


def wink_poster(k):
    k.box((1.75, 0.05, 2.4), (0, 0, 1.2), "#111827", bevel=0)
    k.pic(1.7, 2.32, (0, 0.04, 1.2), "museum_poster.png")


def wink_poster_flat(k):
    k.box((2.6, 3.55, 0.06), (0, 0, 0.03), "#111827", bevel=0)
    p = k.pic(2.5, 3.42, (0, 0, 0.075), "museum_poster.png")
    p.rotation_euler = (math.radians(-90), 0, 0)
    p.rotation_euler = (math.radians(90), 0, 0)


def museum_front(k):
    """The museum's front: columns, a gold roof line and a giant phone (the camera roll) for a door."""
    st, wh, gold = "#e9e2d0", "#fbf7ec", "#d9a531"
    k.box((17.0, 4.0, 0.7), (0, 0.6, 0.35), st, rough=0.8)
    k.box((15.6, 2.8, 0.7), (0, 0.2, 1.0), st, rough=0.8)
    k.box((14.6, 1.4, 11.0), (0, -0.6, 6.4), "#c9bfa6", rough=0.85)
    for x in (-6.4, -4.0, 4.0, 6.4):
        k.cyl(0.62, 9.2, (x, 0.8, 5.95), wh, sides=20, rough=0.6)
        k.box((1.7, 1.7, 0.5), (x, 0.8, 1.55), wh)
        k.box((1.7, 1.7, 0.5), (x, 0.8, 10.6), wh)
    k.box((16.0, 3.4, 2.3), (0, 0.4, 12.0), wh, rough=0.6)
    k.box((16.6, 3.8, 0.4), (0, 0.4, 13.3), gold, rough=0.3)
    k.cyl(8.6, 3.4, (0, 0.4, 13.4), wh, rot=(90, 0, 0), sides=3, rough=0.6).scale = (1, 0.36, 1)
    _txt(k, "MUSEUM", (0, 2.2, 12.0), 2.1, "#b45309", emit=0.5)
    k.box((5.6, 0.5, 9.4), (0, 0.7, 6.0), "#15161a", rough=0.3, bevel=0.3)
    k.pic(5.1, 9.0, (0, 0.98, 6.0), "museum_roll.png", glow=0.95)


def gym_front(k):
    """A gym: brick front, glass door, a big sign, cobwebs on the handle (nobody has been in)."""
    k.box((13.0, 1.5, 10.0), (0, -0.6, 5.0), "#475569", rough=0.8)
    k.box((13.6, 1.9, 0.6), (0, -0.6, 10.2), "#1e293b")
    k.box((9.0, 0.4, 2.8), (0, 0.35, 8.2), "#dc2626", rough=0.4, bevel=0.15)
    _txt(k, "GYM", (0, 0.6, 8.2), 2.4, "#ffffff", emit=1.0)
    k.box((4.6, 0.3, 5.8), (0, 0.25, 2.9), "#1e293b")
    for sx in (-1, 1):
        k.box((1.9, 0.12, 5.2), (sx * 1.05, 0.42, 2.9), "#a5d8f3", rough=0.1, emit=0.25)
        k.box((0.12, 0.2, 1.4), (sx * 0.25, 0.55, 2.8), "#cbd5e1", rough=0.2)
        k.box((2.6, 0.12, 3.4), (sx * 4.6, 0.25, 4.0), "#a5d8f3", rough=0.1, emit=0.25)
        k.cyl(0.55, 0.4, (sx * 4.6 - 0.8, 0.6, 2.9), "#111827", rot=(0, 90, 0))
        k.cyl(0.55, 0.4, (sx * 4.6 + 0.8, 0.6, 2.9), "#111827", rot=(0, 90, 0))
        k.cyl(0.12, 1.8, (sx * 4.6, 0.6, 2.9), "#cbd5e1", rot=(0, 90, 0))


def big_button(k):
    """The giant RECOVER ALL button on its wall plate."""
    k.box((7.4, 0.5, 9.4), (0, 0, 4.9), "#334155", rough=0.4, bevel=0.3)
    for sx in (-1, 1):
        for z in (0.8, 9.0):
            k.cyl(0.2, 0.2, (sx * 3.2, 0.3, z), "#cbd5e1", rot=(90, 0, 0), rough=0.2)
    k.box((6.6, 0.2, 2.4), (0, 0.3, 7.8), "#0b0d12", bevel=0.15)
    _txt(k, "RECOVER", (0, 0.45, 8.3), 1.1, "#4ade80", emit=2.0)
    _txt(k, "ALL", (0, 0.45, 7.2), 1.1, "#4ade80", emit=2.0)
    k.cyl(2.7, 0.5, (0, 0.4, 3.5), "#facc15", rot=(90, 0, 0), sides=40, rough=0.35)
    k.cyl(2.2, 1.0, (0, 0.9, 3.5), "#22c55e", rot=(90, 0, 0), sides=40, rough=0.25, emit=0.5, bevel=0.15)


def floor_hole(k):
    """A burst hole in the floor: dark inside, broken tiles around the rim."""
    r = random.Random(3)
    k.cyl(2.0, 0.05, (0, 0, 0.045), "#0a0a0f", rough=1.0, bevel=0, sides=11)
    for i in range(12):
        a = 2 * math.pi * i / 12 + r.uniform(-0.1, 0.1)
        k.box((r.uniform(0.7, 1.1), r.uniform(0.5, 0.8), 0.25), (2.1 * math.cos(a), 2.1 * math.sin(a), 0.25), r.choice(("#f3ead6", "#8f3b46")),
              rot=(r.uniform(-25, 25), r.uniform(-25, 25), math.degrees(a) + 90), rough=0.6)


def popcorn(k):
    r = random.Random(1)
    k.cyl(0.42, 1.1, (0, 0, 0.55), "#ffffff", r2=0.62, sides=12, bevel=0.02)
    for i in range(6):
        a = math.pi * 2 * i / 6
        k.box((0.24, 0.05, 1.08), (0.53 * math.cos(a), 0.53 * math.sin(a), 0.55), "#dc2626", rot=(0, 0, math.degrees(a) + 90), bevel=0)
    for i in range(16):
        k.sphere(0.2, (r.uniform(-0.4, 0.4), r.uniform(-0.4, 0.4), 1.15 + r.uniform(0, 0.3)), r.choice(("#fff7d6", "#fde68a", "#ffffff")), rough=0.9)


def sandwich(k):
    for z, h, w, c in ((0.0, 0.25, 1.3, "#d9984f"), (0.25, 0.12, 1.4, "#e8788a"), (0.37, 0.08, 1.45, "#ffd23c"), (0.45, 0.14, 1.5, "#58b947"),
                       (0.59, 0.12, 1.35, "#e23a32"), (0.71, 0.4, 1.3, "#d9984f")):
        k.box((w, w * 0.8, h), (0, 0, z + h / 2), c, bevel=0.06)


def curtain(k):
    """A red velvet curtain over the forbidden wing, SCREENSHOTS in gold on top."""
    for i in range(16):
        k.cyl(0.42, 10.6, (-4.9 + i * 0.653, 0, 5.4), "#b91c1c" if i % 2 else "#991b1b", sides=10, rough=0.8, bevel=0)
    k.box((11.4, 1.4, 0.5), (0, 0, 10.8), "#d9a531", rough=0.3)
    k.box((10.6, 0.5, 1.9), (0, 0.6, 12.1), "#111827", bevel=0.1)
    _txt(k, "SCREENSHOTS", (0, 0.95, 12.1), 1.2, "#facc15", emit=1.6)


def red_cover(k):
    """A red velvet cover that is whipped off a giant frame."""
    for i in range(16):
        k.cyl(0.42, 12.6, (-4.9 + i * 0.653, 0, 6.6), "#b91c1c" if i % 2 else "#991b1b", sides=10, rough=0.8, bevel=0)


def deleted_sign(k):
    """Glowing sign: RECENTLY DELETED / 30 DAYS LEFT."""
    k.box((9.0, 0.4, 7.2), (0, 0, 3.6), "#ef4444", rough=0.4, emit=0.6, bevel=0.2)
    k.box((8.5, 0.5, 6.7), (0, 0.04, 3.6), "#0b0d12", rough=0.4, bevel=0.2)
    _txt(k, "RECENTLY", (0, 0.34, 5.8), 1.45, "#ffffff", emit=2.0)
    _txt(k, "DELETED", (0, 0.34, 4.2), 1.6, "#ff5a5a", emit=2.5)
    _txt(k, "30 DAYS LEFT", (0, 0.34, 1.8), 1.05, "#facc15", emit=2.0)


def dark_eyes(k):
    """Pitch black, and pairs of glowing eyes staring out of it."""
    r = random.Random(12)
    k.box((18.0, 0.3, 13.0), (0, 0, 6.5), "#05060a", rough=1.0, bevel=0)
    for i in range(17):
        x, z, s = -6.4 + (i % 6) * 2.5 + r.uniform(-0.5, 0.5), 1.6 + (i // 6) * 2.6 + r.uniform(-0.5, 0.5), r.uniform(0.8, 1.25)
        for sx in (-1, 1):
            k.sphere(0.3 * s, (x + sx * 0.42 * s, 0.25, z), "#fde047", scale=(1, 0.4, 1), emit=2.5)
            k.sphere(0.12 * s, (x + sx * 0.42 * s, 0.38, z), "#000000", scale=(1, 0.5, 1.4))


# ------------------------------------------------------------------ the cringe cinema (2026-12-27)

def _movie(name):
    """The picture on the big cinema screen: a still, or a folder of frames that plays (looping) at 24 fps."""
    def fn(k):
        import os
        k.box((11.6, 0.25, 8.9), (0, 0, 4.45), "#0b0d12", bevel=0.08)
        d = os.path.join(S.ROOT, "assets", "textures", "movie_" + name)
        if not os.path.isdir(d):
            k.pic(11.2, 8.4, (0, 0.16, 4.45), "movie_%s.png" % name, glow=1.0)
            return
        fr = sorted(os.listdir(d))
        ob = k.pic(11.2, 8.4, (0, 0.16, 4.45), os.path.join("movie_" + name, fr[0]), glow=1.0)
        tx = next(n for n in ob.data.materials[0].node_tree.nodes if n.type == "TEX_IMAGE")
        ims = [bpy.data.images.load(os.path.join(d, f), check_existing=True) for f in fr]

        def play(scn, *_):
            tx.image = ims[scn.frame_current % len(ims)]
        bpy.app.handlers.frame_change_pre.append(play)
    return fn


for _n in "mayor teacher worm vince mop next credits title black".split():
    globals()["movie_" + _n] = _movie(_n)


def poster_dance(k):
    """The movie poster in a gold light-bulb frame."""
    k.box((6.4, 0.3, 9.0), (0, 0, 4.5), "#d9a531", rough=0.3, bevel=0.1)
    k.pic(5.6, 8.2, (0, 0.17, 4.5), "movie_poster.png", glow=0.95)
    for i in range(8):
        for x in (-3.0, 3.0):
            k.sphere(0.17, (x, 0.2, 0.45 + i * 1.157), "#fff3c4", emit=3.0)
    for i in range(1, 6):
        for z in (0.2, 8.8):
            k.sphere(0.17, (-3.0 + i, 0.2, z), "#fff3c4", emit=3.0)


def pull_door(k):
    """A glass shop door that says PULL."""
    k.box((5.2, 0.8, 0.5), (0, 0, 7.95), "#7f1d1d")
    for x in (-2.4, 2.4):
        k.box((0.4, 0.8, 7.8), (x, 0, 3.9), "#7f1d1d")
    k.box((4.3, 0.22, 7.6), (0, 0, 3.85), "#8fd3ee", rough=0.15)
    k.box((4.3, 0.3, 0.6), (0, 0, 0.35), "#5b3a26")
    k.cyl(0.13, 2.0, (1.6, 0.35, 3.4), "#facc15", rough=0.2)
    k.box((3.7, 0.12, 1.7), (0, 0.2, 6.3), "#ffffff", bevel=0.04)
    _txt(k, "PULL", (0, 0.3, 6.3), 1.35, "#dc2626", emit=0.6)


def mop(k):
    """A mop standing on its handle, strings up top like hair."""
    r = random.Random(4)
    k.cyl(0.14, 4.6, (0, 0, 2.3), "#c98b4a")
    k.cyl(0.42, 0.5, (0, 0, 4.7), "#2563eb", r2=0.5)
    for i in range(26):
        a = math.pi * 2 * i / 26
        k.cyl(0.13, 1.5 + r.uniform(-0.2, 0.2), (0.62 * math.cos(a), 0.62 * math.sin(a), 4.7), "#f1ead9" if i % 2 else "#ded3b8",
              rot=(18 * math.sin(a), -18 * math.cos(a), 0), sides=8, rough=0.95)
    k.sphere(0.72, (0, 0, 5.15), "#f1ead9", scale=(1, 1, 0.7), rough=0.95)
    k.box((0.5, 0.2, 0.28), (-0.3, 0.72, 5.45), "#f472b6", rot=(0, 25, 0))                     # a little bow
    k.box((0.5, 0.2, 0.28), (0.3, 0.72, 5.45), "#f472b6", rot=(0, -25, 0))
    k.sphere(0.14, (0, 0.84, 5.45), "#db2777")


def refund_desk(k):
    k.box((6.0, 1.6, 3.0), (0, 0, 1.5), "#7f1d1d")
    k.box((6.3, 1.9, 0.25), (0, 0, 3.1), "#d9a531", rough=0.3)
    for x in (-2.8, 2.8):
        k.cyl(0.12, 4.0, (x, 0, 5.2), "#d9a531")
    k.box((6.2, 0.4, 1.7), (0, 0, 7.7), "#111827", bevel=0.1)
    _txt(k, "REFUNDS", (0, 0.28, 7.7), 1.25, "#facc15", emit=1.8)


def cape(k):
    """Superhero cape on the back of the torso (origin = torso centre, +y = chest)."""
    k.box((2.25, 0.22, 0.35), (0, -0.55, 0.95), "#b91c1c", bevel=0.08)
    for i, (w, y, z, rx) in enumerate(((2.2, -0.64, 0.35, -5), (2.4, -0.78, -0.7, -9), (2.6, -0.98, -1.75, -13), (2.8, -1.22, -2.7, -15))):
        k.box((w, 0.13, 1.15), (0, y, z), "#dc2626" if i % 2 == 0 else "#d42222", rot=(rx, 0, 0), rough=0.8, bevel=0.03)
    for x in (-0.6, 0.6):
        k.sphere(0.16, (x, 0.55, 0.85), "#facc15")


def glasses3d(k):
    """Red and blue paper 3D glasses (origin = head centre, +y = face)."""
    k.box((1.35, 0.08, 0.5), (0, 0.66, 0.1), "#ffffff", bevel=0.03)
    k.box((0.5, 0.1, 0.34), (0.33, 0.68, 0.1), "#ef4444", emit=0.5, bevel=0.02)
    k.box((0.5, 0.1, 0.34), (-0.33, 0.68, 0.1), "#2563eb", emit=0.5, bevel=0.02)
    for x in (-0.66, 0.66):
        k.box((0.06, 1.1, 0.16), (x, 0.12, 0.1), "#ffffff", bevel=0)


# ------------------------------------------------------------------ "On My Way" kit (teleports, bathroom, birthday)

def beam(k):
    """The teleport beam: a bright cyan column with two rings (scaled up and down by its path)."""
    k.cyl(1.55, 11.0, (0, 0, 5.5), "#8ff3ff", emit=2.6, bevel=0.0, sides=20)
    for z in (0.3, 3.4, 6.6):
        k.torus(2.1, 0.13, (0, 0, z), "#ffffff", emit=4.0)


def toilet(k):
    """Bowl + seat + tank, front +y. Seat top 1.5."""
    w, g = "#fbfdff", "#dbe4ec"
    k.box((1.3, 1.7, 0.35), (0, 0.1, 0.18), g, bevel=0.1)
    k.cyl(0.62, 0.8, (0, 0.15, 0.65), w, r2=0.85, rough=0.15)
    k.cyl(1.02, 0.35, (0, 0.2, 1.15), w, rough=0.12, bevel=0.08)
    k.torus(0.82, 0.2, (0, 0.2, 1.38), "#ffffff", rough=0.12)
    k.cyl(0.62, 0.04, (0, 0.2, 1.3), "#7fd4ff", rough=0.05, bevel=0.0)
    k.box((2.3, 0.85, 2.0), (0, -1.3, 2.5), w, rough=0.15, bevel=0.12)
    k.box((2.5, 1.05, 0.25), (0, -1.3, 3.6), "#ffffff", rough=0.15, bevel=0.08)
    k.box((0.6, 0.14, 0.18), (-0.65, -0.82, 3.0), "#c4ccd6", rough=0.2)


def toilet_paper(k):
    k.cyl(0.48, 0.9, (0, 0, 0.5), "#ffffff", rough=0.9)
    k.cyl(0.17, 0.94, (0, 0, 0.5), "#b98a5a", rough=0.9, bevel=0.0)
    k.box((0.04, 0.8, 1.5), (0.47, 0.0, -0.3), "#ffffff", rough=0.9, bevel=0.0)


def rubber_duck(k):
    y = "#ffd92e"
    b = k.sphere(0.62, (0, -0.1, 0.55), y, rough=0.25)
    b.scale = (1.0, 1.25, 0.85)
    k.sphere(0.42, (0, 0.38, 1.25), y, rough=0.25)
    k.box((0.42, 0.42, 0.16), (0, 0.85, 1.18), "#ff8a1f", rough=0.3, bevel=0.05)
    for x in (-0.2, 0.2):
        k.sphere(0.085, (x, 0.71, 1.4), "#15161a", rough=0.1)
    k.box((0.4, 0.35, 0.3), (0, -0.9, 0.85), y, rot=(35, 0, 0), rough=0.25, bevel=0.08)


CAKE = ("#ff9ccf", "#fff4e0", "#8fdcff")


def birthday_cake(k):
    """A giant three-tier birthday cake on a silver board (about 7 studs with the candles)."""
    k.cyl(3.3, 0.25, (0, 0, 0.13), "#dfe5ee", rough=0.2, sides=36)
    z = 0.25
    for r, h, c in ((2.8, 2.0, CAKE[0]), (2.05, 1.7, CAKE[1]), (1.3, 1.4, CAKE[2])):
        k.cyl(r, h, (0, 0, z + h / 2), c, rough=0.6, sides=36, bevel=0.12)
        k.torus(r - 0.03, 0.17, (0, 0, z + 0.12), "#ffffff", rough=0.6, seg=36)
        n = int(r * 6)
        for i in range(n):
            a = 2 * math.pi * i / n
            k.sphere(0.2, (r * math.cos(a) * 0.97, r * math.sin(a) * 0.97, z + h), "#ffffff", rough=0.6)
            k.box((0.1, 0.1, 0.3), ((r + 0.02) * math.cos(a + .2), (r + 0.02) * math.sin(a + .2), z + h * 0.5),
                  ("#ff4d6d", "#ffd23f", "#3a86ff", "#2ec27e")[i % 4], rot=(i * 40, 0, i * 25), bevel=0.0)
        z += h
    for i in range(5):
        a = 2 * math.pi * i / 5
        x, y = 0.75 * math.cos(a), 0.75 * math.sin(a)
        k.cyl(0.1, 0.9, (x, y, z + 0.45), ("#ff4d6d", "#ffd23f", "#3a86ff", "#2ec27e", "#b45cff")[i], bevel=0.0, sides=12)
        k.sphere(0.13, (x, y, z + 1.05), "#ffb52e", emit=5.0)


def cake_smashed(k):
    """What is left after two people land in it: a broken ring of cake with room to stand in the middle."""
    r = random.Random(5)
    k.cyl(3.5, 0.25, (0, 0, 0.13), "#dfe5ee", rough=0.2, sides=36)
    k.cyl(3.1, 0.35, (0, 0, 0.35), CAKE[1], rough=0.7, sides=30)
    for i in range(22):
        a = 2 * math.pi * i / 22
        h = r.uniform(0.7, 1.7)
        k.box((0.95, 0.8, h), (2.65 * math.cos(a), 2.65 * math.sin(a), 0.3 + h / 2), CAKE[i % 3],
              rot=(r.uniform(-14, 14), r.uniform(-14, 14), math.degrees(a)), rough=0.7, bevel=0.14)
        k.sphere(r.uniform(0.2, 0.42), (2.5 * math.cos(a + .1), 2.5 * math.sin(a + .1), 0.4 + h), "#ffffff", rough=0.6)
    for i in range(16):
        a, d = r.uniform(0, 6.28), r.uniform(3.7, 5.4)
        o = k.sphere(r.uniform(0.25, 0.6), (d * math.cos(a), d * math.sin(a), 0.1), r.choice(CAKE + ("#ffffff",)), rough=0.6)
        o.scale = (1.0, 1.0, 0.4)


def cake_chunk(k):
    k.box((0.8, 0.8, 0.7), (0, 0, 0.4), CAKE[0], rot=(15, 10, 20), rough=0.7, bevel=0.12)
    k.sphere(0.36, (0.05, 0, 0.85), "#ffffff", rough=0.6)


def _suds(k, spots):
    for (x, y, z, r) in spots:
        k.sphere(r, (x, y, z), "#ffffff", rough=0.25, emit=0.12)


def foam_blob(k):
    _suds(k, ((0, 0, .3, .42), (.35, .1, .25, .3), (-.3, .15, .25, .28), (.05, -.3, .3, .3), (.1, .1, .62, .25)))


def foam(k):
    """Worn on the head: a tall swirl of shampoo foam (origin = head centre)."""
    r = random.Random(8)
    sp = []
    for ring, (R, z, n, rad) in enumerate(((0.72, 0.5, 9, 0.36), (0.6, 0.88, 8, 0.36), (0.38, 1.2, 5, 0.34), (0.1, 1.5, 2, 0.3))):
        for i in range(n):
            a = 2 * math.pi * i / n + ring * 0.4
            sp.append((R * math.cos(a), R * math.sin(a) - 0.05, z + r.uniform(-.06, .06), rad * r.uniform(.85, 1.15)))
    sp += [(0.1, 0.02, 1.85, 0.2), (0.78, 0.1, 0.05, 0.24), (-0.78, 0.0, 0.0, 0.22), (0.0, 0.0, 0.8, 0.6)]
    _suds(k, sp)


def shower_water(k):
    r = random.Random(2)
    for i in range(34):
        x, y = r.uniform(-1.0, 1.0), r.uniform(-0.8, 0.8)
        k.box((0.05, 0.05, r.uniform(0.5, 1.1)), (x, y, r.uniform(0.6, 7.4)), "#a9e4ff", rough=0.1, emit=0.5, bevel=0.0)


def bed_cover(k):
    """The puffy blanket pulled over someone lying in the bedroom set's bed."""
    k.box((5.9, 6.4, 1.2), (0, 0, 0.6), "#7c5cff", rough=0.9, bevel=0.3)
    k.box((5.9, 1.2, 0.35), (0, -2.9, 1.15), "#efe9ff", rough=0.9, bevel=0.12)


def cake_hat(k):
    """Worn on the head after the landing: a lump of cake with one candle."""
    k.cyl(0.85, 0.55, (0, 0, 0.85), CAKE[0], rough=0.7, sides=20, bevel=0.1)
    for i in range(9):
        a = 2 * math.pi * i / 9
        k.sphere(0.2, (0.82 * math.cos(a), 0.82 * math.sin(a), 0.62 - 0.1 * (i % 3)), "#ffffff", rough=0.6)
    k.sphere(0.45, (0.1, 0, 1.15), "#ffffff", rough=0.6)
    k.cyl(0.09, 0.7, (0.1, 0, 1.75), "#3a86ff", sides=10, bevel=0.0)
    k.sphere(0.12, (0.1, 0, 2.18), "#ffb52e", emit=5.0)


def nightcap(k):
    k.cyl(0.8, 0.3, (0, 0, 0.62), "#ffffff", rough=0.95, sides=20)
    k.cyl(0.74, 1.1, (0.12, 0, 1.2), "#4f6fd8", r2=0.3, rot=(0, 14, 0), rough=0.9, sides=20)
    k.cyl(0.3, 0.9, (0.62, 0, 1.6), "#4f6fd8", r2=0.12, rot=(0, 110, 0), rough=0.9, sides=16)
    k.sphere(0.26, (1.08, 0, 1.42), "#ffffff", rough=0.95)


def blanket(k):
    """Worn round the shoulders (origin = torso centre): a purple blanket, open at the front, dragging behind."""
    c, e = "#7c5cff", "#efe9ff"
    k.box((3.3, 0.35, 4.3), (0, -0.78, -0.95), c, rot=(-4, 0, 0), rough=0.9, bevel=0.12)
    k.box((3.3, 0.37, 0.35), (0, -0.92, -2.95), e, rough=0.9, bevel=0.08)
    k.box((2.5, 1.5, 0.35), (0, -0.1, 1.02), c, rough=0.9, bevel=0.12)
    for x in (-0.82, 0.82):
        k.box((0.75, 0.22, 3.4), (x, 0.66, -0.6), c, rot=(0, 5 if x > 0 else -5, 0), rough=0.9, bevel=0.08)
        k.box((0.16, 0.25, 3.4), (x * 0.52, 0.67, -0.6), e, rot=(0, 5 if x > 0 else -5, 0), rough=0.9, bevel=0.04)


def party_hat(k):
    k.cyl(0.55, 1.2, (0, 0, 1.35), "#ff4d9d", r2=0.03, sides=20, bevel=0.0)
    for z, r in ((1.0, 0.47), (1.4, 0.29)):
        k.torus(r, 0.06, (0, 0, z), "#ffe14d")
    k.sphere(0.2, (0, 0, 1.98), "#ffffff", rough=0.9)


def sock_hat(k):
    """The missing sock (it has been on his head the whole time)."""
    k.box((0.55, 0.5, 1.0), (0.1, 0, 1.15), "#ffffff", rot=(0, 12, 0), rough=0.95, bevel=0.15)
    k.box((1.15, 0.52, 0.5), (0.5, 0, 0.78), "#ffffff", rot=(0, 14, 0), rough=0.95, bevel=0.18)
    for z in (1.35, 1.52):
        k.box((0.58, 0.53, 0.09), (0.16, 0, z), "#ff3b3b", rot=(0, 12, 0), rough=0.95, bevel=0.0)


# ------------------------------------------------------------------ "Love You, Bye" kit (2026-12-27)

def _txt(k, body, loc, size, color, emit=0.0, tilt=0.0):
    """Raised letters facing +y on a prop."""
    import sets_school
    o = sets_school.text(body, loc, size, color, rot=(math.radians(90), math.radians(tilt), math.radians(180)), extrude=0.03, emit=emit)
    o.parent = k.root
    return o


def heart(k):
    """A big glossy heart facing +y (origin = its middle)."""
    c = "#ff3d7f"
    k.box((1.5, 0.6, 1.5), (0, 0, 0), c, rot=(0, 45, 0), rough=0.2, emit=0.5, bevel=0.12)
    for x in (-0.53, 0.53):
        k.cyl(0.75, 0.6, (x, 0, 0.53), c, rot=(90, 0, 0), rough=0.2, emit=0.5, bevel=0.1)


def certificate(k):
    """A giant adoption certificate, facing +y."""
    k.box((6.6, 0.3, 8.0), (0, 0, 4.0), "#d9a520", rough=0.3, bevel=0.1)
    k.box((6.0, 0.34, 7.4), (0, 0.03, 4.0), "#fff7e0", rough=0.8, bevel=0.04)
    _txt(k, "ADOPTED", (0, 0.24, 6.5), 1.15, "#1d3f91")
    for z in (5.3, 4.7, 4.1):
        k.box((4.6, 0.05, 0.13), (0, 0.22, z), "#9aa3b5", bevel=0)
    for x in (-0.4, 0.4):
        k.cyl(0.55, 0.12, (1.6 + x * .95, 0.26, 2.35), "#e0242c", rot=(90, 0, 0))
    k.box((1.1, 0.12, 1.1), (1.6, 0.26, 1.95), "#e0242c", rot=(0, 45, 0))
    _txt(k, "FOREVER", (-1.15, 0.24, 1.7), 0.72, "#e0242c", tilt=12)


def lasagna(k):
    """A baking dish of lasagna; a flag with its grade stands in it."""
    k.box((3.4, 2.4, 0.75), (0, 0, 0.38), "#3a7bd5", rough=0.25, bevel=0.12)
    for i, c in enumerate(("#f3c667", "#c8321f", "#f3c667", "#b52a1a")):
        k.box((3.0, 2.0, 0.24), (0, 0, 0.62 + i * 0.22), c, rough=0.6, bevel=0.06)
    r = random.Random(4)
    for i in range(16):
        k.sphere(r.uniform(.14, .3), (r.uniform(-1.3, 1.3), r.uniform(-.85, .85), 1.42), r.choice(("#ffe9a8", "#ffd873", "#fff6da")), scale=(1.4, 1.2, .45))
    for x in (-.8, .3, 1.0):
        k.box((.3, .2, .05), (x, .3, 1.58), "#3f9a3a", rot=(0, 10, x * 60), bevel=0.02)


def grade_flag(k):
    """The red C+ on a paper flag."""
    k.cyl(0.07, 3.0, (0, 0, 1.5), "#f4f4f4", bevel=0)
    k.box((2.3, 0.1, 1.8), (0, 0.05, 3.0), "#ffffff", bevel=0.05)
    _txt(k, "C+", (0, 0.13, 3.0), 1.55, "#e01b24", tilt=-8)


def ice_block(k):
    """Someone frozen solid: a see-through block of ice round a standing person, with icicles and frost."""
    import sets_school  # noqa: F401
    m = S.emit_mat("ice", "#9fe4ff", 0.95, alpha=0.38)
    me = bpy.data.meshes.new("ice")
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(4.9, 3.0, 6.3), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0, 3.15), verts=bm.verts)
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=0.3, segments=1, affect="EDGES")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(m)
    o = bpy.data.objects.new("ice", me)
    bpy.context.scene.collection.objects.link(o)
    o.parent = k.root
    o.visible_shadow = False
    for (x, z, w, h) in ((-1.9, 5.0, .16, 1.5), (-1.45, 5.35, .12, .8), (1.8, 2.2, .14, 1.7)):
        k.box((w, .05, h), (x, 1.54, z), "#ffffff", rot=(0, 18, 0), emit=1.0, bevel=0)
    k.box((5.0, 3.1, .25), (0, 0, 6.32), "#eefaff", rough=.6, emit=.2, bevel=.1)
    for i in range(9):
        x = -2.1 + i * .53
        k.cyl(.02, .5 + .35 * (i * 7 % 4) / 2, (x, 1.5, 6.05 - .12 * (i * 7 % 4)), "#e6f8ff", r2=.17, sides=8, emit=.3, bevel=0)
    for i in range(8):
        a = i * .785
        k.sphere(.5, (2.4 * math.cos(a), 1.6 * math.sin(a), .1), "#f2fbff", scale=(1.3, 1.1, .5))


def suitcase(k):
    k.box((2.6, 1.1, 2.0), (0, 0, 1.15), "#8a4b2a", rough=.6, bevel=.15)
    for x in (-.75, .75):
        k.box((.25, 1.16, 2.06), (x, 0, 1.15), "#d9a05a", bevel=.04)
    k.torus(.42, .09, (0, 0, 2.3), "#3a2416", rot=(90, 0, 0))
    k.box((.9, .05, .55), (0, .58, 1.4), "#ffd23f", rot=(0, 8, 0), bevel=.02)


def moving_box(k):
    k.box((3.4, 2.6, 2.6), (0, 0, 1.3), "#c99a62", rough=.9, bevel=.06)
    k.box((.5, 2.64, 2.64), (0, 0, 1.3), "#e6c894", rough=.7, bevel=.02)
    _txt(k, "CHALK", (0, 1.36, 1.5), .75, "#4a2f17")


def _board(k, lines, w=8.6, h=5.4):
    for x in (-w * .36, w * .36):
        k.box((.25, .25, 8.2), (x, -.35, 4.0), "#8a5a33", rot=(5, 0, 0))
    k.box((w + .5, .3, h + .5), (0, 0, 5.2), "#8a5a33", bevel=.08)
    k.box((w, .32, h), (0, .03, 5.2), "#1f6b4a", rough=.85, bevel=.02)
    n = len(lines)
    for i, (t, sz, c) in enumerate(lines):
        _txt(k, t, (0, .24, 5.2 + (n - 1) * .72 - i * 1.44), sz, c, emit=.5)


def detention_board(k):
    _board(k, [("DETENTION", 1.25, "#ff8d8d"), ("I will not laugh", .92, "#ffffff"), ("at the lasagna", .92, "#ffffff")])


def homeschool_board(k):
    _board(k, [("HOMESCHOOL", 1.12, "#ffe98a"), ("SATURDAY", 1.1, "#ffffff"), ("+ SUNDAY", 1.1, "#ffffff")])


def fraction_book(k):
    """Held up in one hand: a picture book, its cover toward the viewer."""
    k.box((2.1, .35, 2.7), (0, 0, 1.35), "#7b2cbf", rough=.5, bevel=.05)
    k.box((1.95, .3, 2.55), (.1, 0, 1.35), "#fffbe8", bevel=0)
    for y, f in ((.2, 1), (-.2, -1)):
        k.box((1.6, .04, .08), (0, y * 1.02, 1.35), "#ffe14d", emit=.6, bevel=0)
    import sets_school
    for t, z in (("3", 1.95), ("4", .78)):
        for y, rz in ((.21, 180), (-.21, 0)):
            o = sets_school.text(t, (0, y, z), 1.1, "#ffe14d", rot=(math.radians(90), 0, math.radians(rz)), extrude=.02, emit=.6)
            o.parent = k.root


def _clock(label, color):
    def fn(k):
        """A chunky bedside clock (digits face +y)."""
        k.box((6.4, 1.6, 3.2), (0, 0, 1.7), "#23263a", rough=.4, bevel=.25)
        k.box((5.8, .1, 2.5), (0, .8, 1.7), "#0a0c16", rough=.2, bevel=.05)
        _txt(k, label, (0, .9, 1.7), 2.0, color, emit=3.0)
        for x in (-2.2, 2.2):
            k.cyl(.6, .5, (x, 0, 3.5), "#ffb02e", rough=.3)
            k.box((.5, .8, .4), (x, 0, .1), "#ffb02e")
    return fn


clock_1150, clock_1159 = _clock("11:50", "#ffb43a"), _clock("11:59", "#ff4040")


def snowman(k):
    """A heartbroken snowman, facing +y."""
    w = "#f7fbff"
    k.sphere(1.7, (0, 0, 1.45), w, rough=.8)
    k.sphere(1.25, (0, 0, 3.75), w, rough=.8)
    k.sphere(.95, (0, 0, 5.5), w, rough=.8)
    for x in (-.33, .33):
        k.sphere(.14, (x, .86, 5.72), "#15161a", rough=.2)
        k.box((.42, .1, .1), (x, .9, 6.0), "#15161a", rot=(0, 24 if x > 0 else -24, 0), bevel=0)
        k.sphere(.15, (x * 1.15, .92, 5.3), "#4db8ff", scale=(.8, .6, 1.7), rough=.05, emit=.6)
    for i in range(7):
        a = math.pi * (i / 6)
        k.sphere(.07, (.36 * math.cos(a), .87, 4.93 + .2 * math.sin(a)), "#15161a")
    k.cyl(.17, 1.0, (0, 1.3, 5.48), "#ff8a1f", r2=.02, rot=(-90, 0, 0), sides=12)
    for z in (3.3, 3.8, 4.3):
        k.sphere(.13, (0, 1.24 - abs(z - 3.8) * .3, z), "#15161a")
    k.torus(.85, .2, (0, 0, 4.75), "#e0242c")
    for sx in (-1, 1):
        k.cyl(.08, 2.1, (sx * 1.9, 0, 3.7), "#6b4426", rot=(0, sx * 125, 0), bevel=0)


def headset(k):
    """Worn on the head: a call-centre headset."""
    for i in range(9):
        a = math.pi * i / 8
        k.box((.32, .3, .16), (.93 * math.cos(a), 0, .15 + .98 * math.sin(a)), "#20232e", rot=(0, 90 - math.degrees(a), 0), bevel=.03)
    for sx in (-1, 1):
        k.cyl(.42, .3, (sx * .88, 0, .05), "#2f80ff", rot=(0, 90, 0))
    k.box((.09, .85, .09), (.92, .45, -.28), "#20232e", rot=(-14, 0, 0), bevel=0)
    k.sphere(.15, (.72, .86, -.38), "#20232e")


def teddy(k):
    b, l = "#b9783f", "#f0cf9f"
    k.sphere(.62, (0, 0, .6), b, rough=.95)
    k.sphere(.4, (0, .3, .55), l, rough=.95)
    k.sphere(.52, (0, .05, 1.5), b, rough=.95)
    k.sphere(.22, (0, .48, 1.38), l, rough=.95)
    k.sphere(.08, (0, .68, 1.45), "#15161a")
    for x in (-.4, .4):
        k.sphere(.2, (x, 0, 1.95), b, rough=.95)
        k.sphere(.07, (x * .5, .5, 1.62), "#15161a", rough=.1)
        k.sphere(.22, (x * 1.6, .1, .85), b, rough=.95)
        k.sphere(.26, (x * .9, .35, .15), b, rough=.95)


def pea_plate(k):
    """A little table with a licked-clean plate and one last pea."""
    k.cyl(1.35, .25, (0, 0, 2.5), "#e0a868", sides=28)
    k.cyl(.22, 2.4, (0, 0, 1.2), "#a86f3c")
    k.cyl(.9, .15, (0, 0, .08), "#a86f3c")
    k.cyl(1.0, .1, (0, 0, 2.7), "#ffffff", rough=.2, sides=28)
    k.torus(.85, .07, (0, 0, 2.77), "#3a86ff")
    for x, y in ((.2, .15), (-.25, .3), (.05, -.3)):
        k.sphere(.17, (x, y, 2.9), "#4fc02e", rough=.3)


def _bus_face(k, front, sleepy):
    """Cartoon eyes on the windshield and a grin over the bumper (bus front toward +y at y = front)."""
    for x in (-1.75, 1.75):
        k.sphere(1.5, (x, front - 4.95, 8.3), "#ffffff", scale=(1, .35, 1), rough=.15, emit=.25)
        if sleepy:
            k.box((3.1, .7, 1.9), (x, front - 4.75, 9.1), "#ffb81c", rot=(0, 6 if x > 0 else -6, 0), bevel=.25)
            k.box((2.7, .2, .22), (x, front - 4.35, 8.2), "#1b1b1f", bevel=.05)
        else:
            k.sphere(.8, (x * .82, front - 4.55, 8.2), "#ff3d7f", scale=(1, .4, 1), rough=.1, emit=.5)
            k.sphere(.28, (x * .82 - .28, front - 4.25, 8.55), "#ffffff", scale=(1, .4, 1), emit=1.0)
    for i in range(11):
        a = math.pi * (i / 10)
        k.sphere(.26, (2.3 * math.cos(a), front + .1, 5.35 - 1.15 * math.sin(a)), "#1b1b1f", rough=.3)
    for x in (-3.0, 3.0):
        k.sphere(.6, (x, front, 5.3), "#ff7fa8", scale=(1, .3, .7), rough=.6)


def love_bus(k, sleepy=False):
    """The school bus, in love: front toward +y, its nose at y = 18."""
    import sets_school
    r = sets_school.school_bus((0, 0, 0), 90)
    r.parent = k.root
    for o in list(r.children_recursive):
        if o.type == "FONT":                     # the eyes go where the letters were
            bpy.data.objects.remove(o)
    _bus_face(k, 18.0, sleepy)
    if sleepy:                                   # nightcap on the roof corner
        k.cyl(3.0, 1.0, (0, 10.6, 10.7), "#ffffff", rough=.95, sides=24)
        k.cyl(2.8, 3.6, (.5, 10.6, 12.6), "#4f6fd8", r2=1.0, rot=(0, 16, 0), rough=.9, sides=24)
        k.sphere(1.1, (2.0, 10.6, 14.2), "#ffffff", rough=.95)


def side_bus(k):
    """The school bus standing at the kerb, seen from the side (front toward +x, door at x = 12)."""
    import sets_school
    sets_school.school_bus((0, 0, 0), 0).parent = k.root


def sleepy_bus(k):
    love_bus(k, True)


def wall_rubble(k):
    """Broken wall round something that drove through it (opening 9 wide, facing +y)."""
    r = random.Random(11)
    for i in range(30):
        a = math.pi * i / 29
        x, z = 4.3 * math.cos(a), 1.0 + 7.0 * math.sin(a)
        k.box((r.uniform(.9, 1.8), r.uniform(.5, .9), r.uniform(.9, 1.7)), (x, r.uniform(-.1, .3), z),
              r.choice(("#bfe6dc", "#e9f5f1", "#c98f6b")), rot=(r.uniform(-25, 25), r.uniform(-40, 40), r.uniform(-20, 20)), bevel=.08)
    for i in range(26):
        s = r.uniform(.3, 1.0)
        x = r.choice((-1, 1)) * r.uniform(3.3, 6.2)
        k.box((s * 1.3, s, s * .8), (x, r.uniform(.3, 4.5), s * .4), r.choice(("#bfe6dc", "#e9f5f1", "#c98f6b", "#ffd166")),
              rot=(r.uniform(-20, 20), r.uniform(-20, 20), r.uniform(0, 90)), bevel=.06)


def blue_phone(k):
    """A giant phone screen: a contact card, NANA now rings Mr. Peterson."""
    k.box((5.0, .5, 8.4), (0, 0, 4.2), "#15161a", rough=.3, bevel=.3)
    k.box((4.5, .1, 7.7), (0, .25, 4.2), "#e8f1ff", rough=.4, emit=.5, bevel=.05)
    k.cyl(1.05, .1, (0, .34, 6.3), "#b99cff", rot=(90, 0, 0), emit=.4)
    _txt(k, "NANA", (0, .42, 6.3), .62, "#ffffff", emit=1.0)
    _txt(k, "calls", (0, .36, 4.6), .6, "#4a5570")
    k.box((4.2, .1, 1.2), (0, .32, 3.2), "#e01b24", emit=.4, bevel=.1)
    _txt(k, "PETERSON", (0, .42, 3.2), .72, "#ffffff", emit=1.0)
    k.cyl(.6, .1, (0, .34, 1.35), "#22c55e", rot=(90, 0, 0), emit=.6)


def _shards(k, seed, n, R, zmax=0.0):
    r = random.Random(seed)
    for i in range(n):
        a, d, s = r.uniform(0, 6.28), R * math.sqrt(r.random()), r.uniform(.28, .62)
        k.box((s, s * .7, .12), (d * math.cos(a), d * math.sin(a), .1 + r.uniform(0, zmax)), r.choice(("#2f7de1", "#2f7de1", "#ffffff", "#ffd23f")),
              rot=(r.uniform(-28, 28), r.uniform(-28, 28), r.uniform(0, 180)), rough=.15, bevel=.02)


def vase(k):
    """Mom's favorite vase: blue and gold, with flowers."""
    for z, h, a, b in ((.2, .4, .75, .85), (.9, 1.0, .85, 1.25), (1.8, .8, 1.25, .9), (2.45, .5, .9, .5), (2.85, .3, .5, .8)):
        k.cyl(a, h, (0, 0, z), "#2f7de1", r2=b, sides=28, rough=.12, bevel=0)
    k.torus(1.24, .09, (0, 0, 1.4), "#ffd23f", rough=.2)
    k.torus(.78, .09, (0, 0, 3.0), "#ffd23f", rough=.2)
    for x, y, z, c in ((-.55, 0, 4.3, "#ff5f8f"), (.55, .1, 4.5, "#ffd23f"), (0, .2, 5.0, "#ff8a3c")):
        k.cyl(.07, z - 2.8, (x * .7, y, (z + 2.8) / 2), "#3a9d4e", rot=(0, x * 18, 0), bevel=0)
        for i in range(6):
            a = math.pi * i / 3
            k.sphere(.26, (x + .34 * math.cos(a), y, z + .34 * math.sin(a)), c, rough=.7)
        k.sphere(.22, (x, y + .15, z), "#fff3c4")


def vase_stand(k):
    k.cyl(1.1, .3, (0, 0, 2.75), "#8a5a33", sides=28)
    k.cyl(.25, 2.6, (0, 0, 1.3), "#6e4526")
    k.cyl(.95, .2, (0, 0, .1), "#6e4526", sides=28)


def vase_broken(k):
    """A thousand pieces, with the bottom of the vase and its flowers in the middle."""
    _shards(k, 5, 85, 2.5)
    k.cyl(.75, .4, (0, 0, .2), "#2f7de1", r2=.9, sides=28, rough=.12, bevel=0)
    for i in range(7):
        a = 2 * math.pi * i / 7
        k.box((.5, .12, .5 + .3 * (i % 3)), (.8 * math.cos(a), .8 * math.sin(a), .6), "#2f7de1", rot=(0, 45, math.degrees(a) + 90), rough=.12, bevel=.01)
    for x, y, c, rz in ((-1.2, .9, "#ff5f8f", 40), (1.3, .7, "#ffd23f", -30), (.2, 1.5, "#ff8a3c", 80)):
        k.cyl(.07, 1.5, (x, y, .2), "#3a9d4e", rot=(0, 90, rz), bevel=0)
        for i in range(6):
            b = math.pi * i / 3
            k.sphere(.2, (x + .8 * math.cos(math.radians(rz)) + .24 * math.cos(b), y + .8 * math.sin(math.radians(rz)) + .24 * math.sin(b), .3), c)


def vase_glued(k):
    """The same vase, glued back together badly."""
    r = random.Random(3)
    for z, h, a, b, dx in ((.2, .4, .75, .85, 0), (.9, 1.0, .85, 1.25, .12), (1.8, .8, 1.25, .9, -.16), (2.45, .5, .9, .5, .14)):
        k.cyl(a, h, (dx, 0, z), "#2f7de1", r2=b, sides=28, rough=.12, bevel=0, rot=(0, dx * 30, 0))
    for i in range(26):
        a, z = r.uniform(0, 6.28), r.uniform(.4, 2.3)
        k.sphere(.16, (1.08 * math.cos(a), 1.08 * math.sin(a), z), "#fdfdf6", scale=(1.6, 1, .7), rough=.15)


def pacifier(k):
    """Worn on the head (origin = head centre)."""
    k.cyl(.27, .1, (0, .66, -.2), "#4cc3ff", rot=(90, 0, 0), rough=.3)
    k.torus(.16, .045, (0, .78, -.26), "#ffffff", rot=(90, 0, 0))


def chef_hat(k):
    k.cyl(.66, .7, (0, 0, .85), "#ffffff", rough=.9)
    for i in range(7):
        a = 2 * math.pi * i / 7
        k.sphere(.42, (.45 * math.cos(a), .45 * math.sin(a), 1.4), "#ffffff", rough=.95)
    k.sphere(.55, (0, 0, 1.6), "#ffffff", rough=.95)


def ankle_monitor(k):
    """Worn on the right leg: GROUNDED since 2026 (origin = leg centre)."""
    k.box((1.14, 1.14, .34), (0, 0, -.45), "#23262e", rough=.4, bevel=.04)
    k.box((.66, .2, .56), (0, .62, -.45), "#3a3f4a", rough=.4, bevel=.05)
    k.sphere(.13, (0, .75, -.4), "#ff2030", emit=8.0)


def _goo(k):
    r = random.Random(9)
    k.box((1.12, 1.12, .55), (0, 0, -.78), "#fdfdf4", rough=.12, bevel=.16)
    for i in range(9):
        a = 2 * math.pi * i / 9
        L = r.uniform(.3, .9)
        k.cyl(.13, L, (.52 * math.cos(a), .52 * math.sin(a), -1.0 - L / 2), "#fdfdf4", r2=.05, rot=(180, 0, 0), rough=.12)


def glue_hand_r(k):
    """Worn on the right arm: a fist covered in dripping glue (origin = arm centre)."""
    _goo(k)
    k.box((.5, .1, .4), (.15, .58, -.75), "#2f7de1", rot=(10, 20, 30), rough=.15)          # a piece of the vase, stuck


def glue_hand_l(k):
    _goo(k)
    k.box((.4, .1, .5), (-.1, .58, -.7), "#ffd23f", rot=(-10, 10, -30), rough=.15)


def white_beard(k):
    """Worn on the head: a fluffy white beard and moustache (origin = head centre)."""
    for x, y, z, q in ((-.5, .32, -.42, .24), (.5, .32, -.42, .24), (-.32, .5, -.62, .27), (.32, .5, -.62, .27), (0, .56, -.7, .3), (-.16, .54, -.95, .25), (.16, .54, -.95, .25), (0, .54, -1.2, .19)):
        k.sphere(q, (x, y, z), "#f1efea", rough=1.0)
    for sx in (-1, 1):
        k.sphere(.15, (sx * .13, .68, -.2), "#ffffff", scale=(1.5, .6, .7), rough=1.0)


def cane(k):
    k.cyl(.12, 3.4, (0, 0, 1.7), "#7a4a26")
    k.box((.24, 1.0, .24), (0, .2, 3.4), "#7a4a26", bevel=.1)


def poem_paper(k):
    """A sad poem, held up (readable from both sides)."""
    import sets_school
    k.box((2.2, .06, 2.7), (0, 0, 1.35), "#fff9ea", rough=.8, bevel=0)
    for i, t in enumerate(("DARK", "SO DARK", "WHERE IS", "MY VASE")):
        for y, rz in ((.05, 180), (-.05, 0)):
            o = sets_school.text(t, (0, y, 2.25 - i * .56), .42, "#c4122f" if i == 3 else "#1c1a26", rot=(math.radians(90), 0, math.radians(rz)), extrude=.01)
            o.parent = k.root


def spatula(k):
    k.cyl(.09, 1.6, (0, 0, 1.0), "#d9432f")
    k.box((.75, .08, .95), (0, 0, 2.2), "#cfd5dc", rough=.3, bevel=.04)


def _flame(k, x, y, z, s):
    for r, h, c, e in ((.8, 2.4, "#ff4a12", 2.6), (.55, 1.8, "#ff9d1c", 3.4), (.3, 1.1, "#ffe873", 5.0)):
        k.cyl(r * s, h * s, (x, y + (.8 - r) * 2.0 * s, z + h * s / 2), c, r2=.02, sides=14, emit=e, bevel=0)


def pan_fire(k):
    """A frying pan on fire."""
    k.cyl(1.3, .4, (0, 0, .2), "#22252c", r2=1.5, sides=28, rough=.35)
    k.box((.4, 2.0, .2), (1.4, 1.4, .3), "#22252c", rot=(0, 0, -45))
    for x, y, s in ((0, 0, 1.5), (-.8, .2, 1.0), (.8, .25, 1.1), (-.35, .6, .75), (.4, .65, .7)):
        _flame(k, x, y, .3, s)


def smoke_puff(k):
    r = random.Random(4)
    for i in range(9):
        k.sphere(r.uniform(.5, .95), (r.uniform(-1.2, 1.2), r.uniform(-.5, .5), r.uniform(0, 1.9)), r.choice(("#6d7079", "#85888f", "#575a63")), rough=1.0)


def poof_cloud(k):
    """The white puff someone appears in."""
    r = random.Random(6)
    for i in range(14):
        a = 2 * math.pi * i / 14
        k.sphere(r.uniform(.6, 1.0), (1.7 * math.cos(a), .4 * math.sin(a), 1.8 + 1.5 * math.sin(a * 2 + 1)), "#ffffff", rough=1.0, emit=.25)


def grounded_board(k):
    _board(k, [("GROUNDED", 1.3, "#ff8d8d"), ("FOREVER", 1.3, "#ffffff"), ("love, Mom", .8, "#ffe98a")])


def grounded_mom_board(k):
    _board(k, [("GROUNDED", 1.3, "#ff8d8d"), ("MOM  x 4", 1.3, "#ffffff"), ("love, Nana", .8, "#ffe98a")])


def vote_box(k):
    """An empty ballot box: 0 VOTES."""
    k.box((3.6, 2.4, 3.2), (0, 0, 1.6), "#f4f1e8", rough=.7, bevel=.08)
    k.box((3.8, 2.6, .4), (0, 0, 3.3), "#5b2a86", bevel=.06)
    k.box((1.8, .3, .1), (0, 0, 3.52), "#15161a", bevel=0)
    _txt(k, "VOTES", (0, 1.25, 2.3), .85, "#5b2a86")
    _txt(k, "0", (0, 1.25, 1.1), 1.4, "#e0243c")

# ------------------------------------------------------------------ "Don't Say 6-7" kit (2026-12-27)

DOT = "#ff1a1a"


def dodgeball(k):
    """The sniper's red rubber ball (base at z = 0)."""
    k.sphere(.8, (0, 0, .8), "#e0242c", rough=.45)
    k.torus(.79, .035, (0, 0, .8), "#8f1016", rot=(90, 0, 0))
    k.torus(.79, .035, (0, 0, .8), "#8f1016", rot=(0, 90, 0))


def _dot(y, z, r=.105):
    def fn(k):
        """A glowing laser dot worn on a head / torso (origin = that part's centre, +y = front)."""
        k.cyl(r * 1.7, .03, (0, y, z), "#ff5a5a", rot=(90, 0, 0), emit=1.2, bevel=0)
        k.cyl(r, .06, (0, y + .02, z), DOT, rot=(90, 0, 0), emit=7.0, bevel=0)
    return fn


dot_forehead, dot_nose, dot_tie = _dot(.98, .27), _dot(.9, -.02, .12), _dot(.6, .5, .13)


def red_dot(k):
    """The dot on its own: upright, facing +y (origin = its middle)."""
    k.cyl(.22, .03, (0, 0, 0), "#ff5a5a", rot=(90, 0, 0), emit=1.2, bevel=0)
    k.cyl(.13, .06, (0, .03, 0), DOT, rot=(90, 0, 0), emit=7.0, bevel=0)


def floor_dot(k):
    """The dot lying on the floor."""
    k.cyl(.75, .03, (0, 0, .03), "#ff5a5a", emit=1.2, bevel=0, sides=32)
    k.cyl(.45, .05, (0, 0, .05), DOT, emit=7.0, bevel=0, sides=32)


def shades(k):
    """Black sunglasses (origin = head centre)."""
    for x in (-.31, .31):
        k.box((.54, .1, .34), (x, .68, .12), "#0b0c10", rough=.1, bevel=.04)
        k.box((.06, 1.1, .1), (x * 2.12, .12, .16), "#0b0c10", bevel=0)
    k.box((1.3, .1, .09), (0, .68, .25), "#0b0c10", bevel=0)


def mouth_sandwich(k):
    """A whole sandwich sticking out of somebody's mouth (origin = head centre)."""
    for z, h, c in ((-.46, .16, "#d9984f"), (-.33, .1, "#e8788a"), (-.25, .06, "#ffd23c"), (-.17, .1, "#58b947"), (-.05, .18, "#d9984f")):
        k.box((1.0, .95, h), (0, 1.0, z), c, bevel=.04)


def rule_book(k):
    """Held up in one hand: THE RULES, cover toward the viewer."""
    k.box((2.3, .4, 2.9), (0, 0, 1.45), "#b91c1c", rough=.5, bevel=.05)
    k.box((2.15, .32, 2.75), (.12, 0, 1.45), "#fffbe8", bevel=0)
    import sets_school
    for t, z, sz in (("THE", 2.15, .55), ("RULES", 1.4, .66)):
        for y, rz in ((.23, 180), (-.23, 0)):
            o = sets_school.text(t, (0, y, z), sz, "#ffe14d", rot=(math.radians(90), 0, math.radians(rz)), extrude=.02, emit=.6)
            o.parent = k.root


def rule_page(k):
    """The open rule book page, as big as a door."""
    k.box((7.0, .4, 7.6), (0, 0, 3.8), "#b91c1c", bevel=.12)
    k.box((6.5, .44, 7.1), (0, .03, 3.8), "#fff7e0", rough=.8, bevel=.04)
    for t, z, c, sz in (("SIX SEVEN", 6.2, "#1f2937", .95), ("GONE", 5.0, "#e0242c", 1.15), ("MMMF", 3.0, "#1f2937", 1.15), ("LEGAL", 1.6, "#16a34a", 1.35)):
        _txt(k, t, (0, .3, z), sz, c, emit=.15)
    k.box((5.6, .05, .1), (0, .28, 4.05), "#9aa3b5", bevel=0)


def report_card(k):
    """COUNTING: F."""
    k.box((5.4, .3, 6.8), (0, 0, 3.4), "#3a6fd8", bevel=.1)
    k.box((4.9, .34, 6.3), (0, .03, 3.4), "#fffdf4", rough=.8, bevel=.04)
    _txt(k, "COUNTING", (0, .24, 5.5), .82, "#1f2937")
    _txt(k, "F", (0, .24, 2.7), 3.6, "#e0242c", tilt=-8)


def school_desk(k):
    """A pupil's desk, tall enough to hide under and stand on."""
    k.box((3.6, 2.8, .3), (0, 0, 3.75), "#e0a868", bevel=.07)
    k.box((3.7, 2.9, .12), (0, 0, 3.56), "#3a86ff", bevel=.03)
    for x in (-1.6, 1.6):
        for y in (-1.2, 1.2):
            k.box((.2, .2, 3.5), (x, y, 1.75), "#55627a", bevel=.03)


def pizza_hat(k):
    """Big Sal's green cap, all that is left of him."""
    k.sphere(1.0, (0, 0, .25), "#22c03c", scale=(1, 1, .9), rough=.8)
    k.box((1.7, 1.3, .16), (0, 1.0, .3), "#1a9a30", rot=(-8, 0, 0), bevel=.06)
    k.sphere(.13, (0, 0, 1.17), "#1a9a30")


def podium(k):
    k.box((3.0, 1.8, 3.4), (0, 0, 1.7), "#8a5a33", bevel=.1)
    k.box((3.4, 2.2, .3), (0, 0, 3.5), "#6b4426", bevel=.08)
    k.box((2.7, .1, 1.2), (0, .92, 2.2), "#5b21b6", bevel=.03)
    _txt(k, "MAYOR", (0, 1.0, 2.2), .72, "#facc15", emit=.6)


def doorway(k):
    """A classroom door frame with the bright hallway behind it (the leaf is door_leaf)."""
    k.box((4.6, .5, .5), (0, 0, 7.05), "#ffffff", bevel=.05)
    for x in (-2.05, 2.05):
        k.box((.5, .5, 7.0), (x, 0, 3.5), "#ffffff", bevel=.05)
    k.box((3.7, .1, 6.9), (0, -.15, 3.45), "#fff3b8", emit=1.2, bevel=0)


def warm_mug(k):
    """The last thing he left: a big steaming mug."""
    k.cyl(.64, 1.6, (0, 0, .8), "#f8fafc", sides=28)
    k.cyl(.54, .05, (0, 0, 1.6), "#5b3a1e", bevel=0)
    k.torus(.4, .12, (.74, 0, .84), "#f8fafc", rot=(90, 0, 0))
    k.cyl(.65, .26, (0, 0, 1.0), "#ef4444", bevel=.01)
    for x, ph in ((-.25, 0), (.2, 2)):
        for i in range(9):
            k.sphere(.13 - i * .009, (x + .13 * math.sin(i * .9 + ph), 0, 1.9 + i * .19), "#ffffff", rough=1, emit=.5)


def small_cake(k):
    """A birthday cake to carry on a plate."""
    k.cyl(1.25, .1, (0, 0, .05), "#dfe5ee", rough=.2, sides=30)
    k.cyl(1.0, .8, (0, 0, .5), CAKE[0], rough=.6, sides=30, bevel=.08)
    for i in range(12):
        a = 2 * math.pi * i / 12
        k.sphere(.14, (.92 * math.cos(a), .92 * math.sin(a), .92), "#ffffff", rough=.6)
    for i in range(6):
        a = 2 * math.pi * i / 6
        x, y = .5 * math.cos(a), .5 * math.sin(a)
        k.cyl(.06, .5, (x, y, 1.15), ("#ffd23f", "#3a86ff", "#2ec27e")[i % 3], bevel=0, sides=10)
        k.sphere(.09, (x, y, 1.48), "#ffb52e", emit=5.0)
# ------------------------------------------------------------------ "The Group Project" kit (2026-12-27)
LAVA, LAVA2 = "#ff4a12", "#ffb324"


def _volcano(k, hot=False):
    """The school volcano on a low table (crater at z 5.0)."""
    k.box((5.4, 3.8, .3), (0, 0, 1.75), "#e0a868")
    for x in (-2.3, 2.3):
        for y in (-1.5, 1.5):
            k.box((.3, .3, 1.6), (x, y, .8), "#a86f3c")
    k.box((5.0, 3.5, .25), (0, 0, 2.0), "#58b947", rough=.95)
    k.cyl(1.65, 2.9, (0, 0, 3.5), "#8a5a3c", r2=.62, sides=11, rough=.95, bevel=0)
    k.torus(.6, .17, (0, 0, 4.93), "#6b4028", seg=14)
    k.cyl(.55, .1, (0, 0, 4.93), LAVA2 if hot else "#3a1d12", emit=2.0 if hot else 0)
    r = random.Random(5)
    for i in range(9):                               # drips down the sides (painted, or real and glowing)
        a = 2 * math.pi * i / 9 + .3
        L = r.uniform(.9, 2.3)
        t = math.degrees(math.atan2(1.03, 2.9))
        e = k.box((.42, .2, L), (0, 0, 0), LAVA if i % 3 or not hot else LAVA2, emit=1.4 if hot else 0, bevel=.09)
        rr = .66 + (L / 2) * .355
        e.location = (rr * math.sin(a), rr * math.cos(a), 4.95 - L / 2)
        e.rotation_euler = (math.radians(t), 0, -a)
    for x, y, h in ((-2.0, 1.1, 1.0), (2.05, .9, 1.2), (1.6, -1.2, .9), (-1.75, -1.1, 1.1)):
        k.cyl(.09, .4, (x, y, 2.3), "#7a4a26", bevel=0)
        k.cyl(.38, h, (x, y, 2.45 + h / 2), "#2c9147", r2=.02, sides=9, bevel=0)
    if hot:
        for i in range(12):
            k.sphere(r.uniform(.2, .45), (r.uniform(-2.3, 2.3), r.uniform(-1.6, 1.8), 2.1), LAVA, scale=(1.4, 1.2, .35), emit=1.2)


def volcano(k):
    _volcano(k)


def volcano_hot(k):
    _volcano(k, True)


def lava_jet(k):
    """The eruption: grows out of the crater (animate its scale)."""
    k.cyl(.5, 5.4, (0, 0, 2.7), LAVA2, r2=1.0, sides=14, emit=1.8, bevel=0)
    k.cyl(.75, 4.6, (0, 0, 2.3), LAVA, r2=1.5, sides=14, emit=1.1, bevel=0)
    r = random.Random(8)
    for i in range(34):
        a, q = r.uniform(0, 6.28), r.uniform(.4, 3.0)
        k.sphere(r.uniform(.45, 1.05), (q * math.cos(a), q * .7 * math.sin(a), 5.8 - q * .35 + r.uniform(-.5, .8)), LAVA if i % 3 else LAVA2, emit=1.3)


def lava_blob(k):
    k.sphere(.62, (0, 0, 0), LAVA, emit=1.2)
    k.sphere(.36, (.28, .3, .3), LAVA2, emit=1.4)
    k.sphere(.34, (-.45, .1, -.3), LAVA, emit=1.2)


def lava_puddle(k):
    r = random.Random(2)
    for i in range(11):
        k.sphere(r.uniform(.6, 1.3), (r.uniform(-1.9, 1.9), r.uniform(-1.3, 1.3), .02), LAVA if i % 4 else LAVA2, scale=(1.2, 1, .14), emit=.9)


def lava_ceiling(k):
    """Ceiling tiles with lava dripping off them. Built as a panel facing +y: tip it with a path pitch of -60."""
    for i in range(6):
        for j in range(4):
            k.box((2.9, .3, 2.9), (-7.5 + i * 3, 0, -4.5 + j * 3), "#f4efe4", rough=.9, bevel=.06)
    for x in (-4.5, 4.5):
        k.box((2.6, .34, .9), (x, .04, 1.5), "#ffffff", emit=1.6)
    r = random.Random(6)
    for i in range(34):
        a, q = r.uniform(0, 6.28), r.uniform(0, 1) ** .6 * 4.0
        k.sphere(r.uniform(.5, 1.15), (q * 1.25 * math.cos(a), .2, q * .8 * math.sin(a)), LAVA if i % 4 else LAVA2, scale=(1, .35, 1), emit=1.1)
    for i in range(15):                              # drips
        x, z, L = r.uniform(-4.4, 4.4), r.uniform(-2.8, 2.6), r.uniform(.6, 1.9)
        k.cyl(.2, L, (x, .2 + L / 2, z), LAVA, r2=.1, rot=(-90, 0, 0), sides=10, emit=1.1, bevel=0)
        k.sphere(.27, (x, .2 + L, z), LAVA2 if i % 3 == 0 else LAVA, emit=1.2)


def _hamster(k, lava):
    """A big hamster in a cage on a stand, not impressed."""
    k.box((4.4, 2.8, 2.0), (0, 0, 1.0), "#7bdff2", rough=.6, bevel=.1)
    k.box((4.2, 2.6, .5), (0, 0, 2.2), "#ff70a6", rough=.4, bevel=.12)
    k.box((3.9, 2.3, .2), (0, 0, 2.5), "#ffe1a8", rough=1)
    for x in (-1.95, -1.2, 1.2, 1.95):
        k.cyl(.05, 3.0, (x, 1.15, 3.9), "#f3f6fb", sides=8, bevel=0)
    for i in range(8):
        k.cyl(.05, 3.0, (-1.95 + i * .557, -1.15, 3.9), "#f3f6fb", sides=8, bevel=0)
    k.box((4.2, 2.6, .22), (0, 0, 5.45), "#ff70a6", rough=.4, bevel=.1)
    k.torus(.85, .09, (1.15, -.5, 3.55), "#3a86ff", rot=(90, 0, 0))
    b, l = "#e8a75c", "#fff3e0"
    k.sphere(1.05, (-.2, .1, 3.35), b, scale=(1.08, .9, .95), rough=.95)
    k.sphere(.72, (-.2, .55, 3.1), l, scale=(1.05, .75, .9), rough=.95)
    for sx in (-1, 1):
        x = -.2 + sx * .62
        k.sphere(.3, (x, 0, 4.25), b, scale=(1, .5, 1), rough=.95)
        k.sphere(.17, (x, .12, 4.25), "#ff9fb2", scale=(1, .5, 1), rough=.9)
        k.sphere(.36, (-.2 + sx * .5, .78, 3.3), l, scale=(1, .8, .8), rough=.95)
        k.sphere(.16, (-.2 + sx * .42, .92, 3.72), "#15161a", rough=.05)
        k.sphere(.05, (-.2 + sx * .42 + .05, 1.06, 3.79), "#ffffff", emit=1)
        k.box((.44, .1, .1), (-.2 + sx * .42, 1.0, 3.92), b, rough=.95, bevel=.03)       # half-shut, tired of this
        k.sphere(.17, (-.2 + sx * .4, .95, 2.75), "#ff9fb2", rough=.9)
    k.sphere(.1, (-.2, 1.13, 3.45), "#ff6f91", rough=.4)
    k.box((.22, .06, .22), (-.2, 1.1, 3.17), "#ffffff", bevel=.02)
    if lava:
        k.sphere(.72, (-.2, .1, 4.25), LAVA, scale=(1.15, 1.0, .5), emit=1.0)
        for x, L in ((-.85, .8), (-.2, .3), (.35, .55)):
            k.cyl(.16, L, (x, .72 if abs(x + .2) < .3 else .5, 4.2 - L / 2), LAVA, r2=.12, sides=10, emit=1.0)
            k.sphere(.17, (x, .72 if abs(x + .2) < .3 else .5, 4.2 - L), LAVA, emit=1.0)
        r = random.Random(3)
        for i in range(13):
            k.sphere(r.uniform(.35, .6), (r.uniform(-1.9, 1.9), r.uniform(-1, 1.1), 5.62), LAVA if i % 4 else LAVA2, scale=(1.2, 1, .4), emit=1.0)
        for x, L in ((-2.0, 1.6), (-1.3, .7), (.9, .9), (1.7, 2.1)):
            k.cyl(.15, L, (x, 1.32, 5.5 - L / 2), LAVA, r2=.11, sides=10, emit=1.0)
            k.sphere(.18, (x, 1.32, 5.5 - L), LAVA2, emit=1.0)


def hamster(k):
    _hamster(k, False)


def hamster_lava(k):
    _hamster(k, True)


def lava_hat(k):
    """Worn on the head: lava on top, dripping round the face."""
    k.sphere(.82, (0, -.05, .62), LAVA, scale=(1.08, 1.05, .55), emit=.9)
    for x, y, L in ((-.62, .38, .75), (.62, .38, .55), (-.75, -.2, 1.0), (.75, -.2, .9), (.12, .62, .16)):
        k.cyl(.16, L, (x, y, .5 - L / 2), LAVA, r2=.11, sides=10, emit=.9)
        k.sphere(.16, (x, y, .5 - L), LAVA2 if L > .7 else LAVA, emit=.9)


def lava_specs(k):
    """Worn on the head: two splats right on the glasses."""
    for x in (-.28, .28):
        k.sphere(.27, (x, .66, .08), LAVA, scale=(1.05, .35, .95), emit=.9)
        k.cyl(.08, .36, (x + .06, .7, -.2), LAVA, r2=.05, sides=8, emit=.9)


def lava_vest(k):
    """Worn on the torso: splats over the shoulders and the front."""
    r = random.Random(9)
    for x in (-.8, 0, .8):
        k.sphere(.5, (x, .1, .95), LAVA, scale=(1.1, 1.15, .4), emit=.9)
    for i in range(11):
        k.sphere(r.uniform(.14, .34), (r.uniform(-.85, .85), .52, r.uniform(-.8, .8)), LAVA if i % 4 else LAVA2, scale=(1, .3, 1), emit=.9)
    for x, L in ((-.6, 1.0), (.15, .6), (.65, 1.3)):
        k.cyl(.13, L, (x, .54, .9 - L / 2), LAVA, r2=.09, sides=10, emit=.9)


def _paper_shoe(k):
    """Worn on a leg: a shoe folded out of lined paper."""
    w = "#fffdf4"
    k.box((.93, 1.4, .5), (0, .2, -.78), w, rough=1, bevel=.02)
    k.box((.95, 1.06, .75), (0, 0, -.5), w, rough=1, bevel=.02)
    k.box((.9, .75, .06), (0, .62, -.4), "#f1ead6", rot=(-32, 0, 0), rough=1, bevel=0)
    for z in (-.92, -.7):
        k.box((.95, 1.42, .04), (0, .2, z), "#6fa8ff", rough=1, bevel=0)
    k.box((.97, 1.08, .04), (0, 0, -.32), "#6fa8ff", rough=1, bevel=0)
    for z in (-.42, -.56):
        k.box((.5, .05, .06), (0, .56, z), "#ff5c7a", rot=(0, 18, 0), bevel=0)


def paper_shoe_l(k):
    _paper_shoe(k)


def paper_shoe_r(k):
    _paper_shoe(k)


def _poster(img):
    def fn(k):
        """A big project poster on an easel (board z 1.0-8.9), front at y .2."""
        for x in (-3.4, 3.4):
            k.box((.28, .28, 9.2), (x, -.45, 4.5), "#8a5a33", rot=(4, 0, 0))
        k.box((9.3, .25, 8.2), (0, 0, 4.95), "#c58b4e", bevel=.05)
        k.pic(9.0, 7.875, (0, .14, 4.95), img, glow=.92)
        for x in (-4.3, 4.3):
            for z in (1.2, 8.7):
                k.sphere(.16, (x, .2, z), "#e01b24", rough=.2)
    return fn


poster_dino, poster_maybe, poster_vince = _poster("gp_dino.png"), _poster("gp_maybe.png"), _poster("gp_vince.png")


def font_screen(k):
    """A big computer screen with Finn's font on it, on a stand."""
    k.box((7.0, .4, 5.2), (0, 0, 5.0), "#23263a", rough=.3, bevel=.15)
    k.pic(6.6, 4.73, (0, .22, 5.0), "gp_font.png", glow=.95)
    k.box((.8, .3, 1.6), (0, -.1, 1.7), "#55627a")
    k.box((2.8, 1.8, 1.0), (0, 0, .5), "#e0a868")


def tape_roll(k):
    k.torus(.62, .2, (0, 0, .85), "#ffd23f", rot=(90, 0, 0), ring=6, rough=.3)
    k.torus(.45, .07, (0, 0, .85), "#a86f3c", rot=(90, 0, 0))
    k.box((.1, .36, 1.3), (.72, 0, .2), "#ffe27a", rough=.2, bevel=0)


def rock(k):
    """A plain rock on a stool, one lonely stripe of paint."""
    k.cyl(1.0, .25, (0, 0, 2.2), "#e0a868")
    for a in (0, 2.1, 4.2):
        k.cyl(.1, 2.1, (.65 * math.cos(a), .65 * math.sin(a), 1.05), "#a86f3c", bevel=0)
    k.sphere(.95, (0, 0, 2.95), "#8d96a5", scale=(1.15, .95, .78), rough=1)
    k.sphere(.5, (.55, -.1, 3.3), "#7c8594", rough=1)
    k.sphere(.42, (-.2, .62, 3.1), "#ff4d6d", scale=(1.2, .75, .7), rough=.3)


def paint_brush(k):
    k.cyl(.1, 1.7, (0, 0, .85), "#e0a868", bevel=0)
    k.cyl(.14, .35, (0, 0, 1.8), "#cfd6e2", bevel=0)
    k.sphere(.24, (0, 0, 2.15), "#ff4d6d", scale=(.9, .9, 1.4), rough=.3)


def mini_tree(k):
    k.cyl(.12, .5, (0, 0, .25), "#7a4a26", bevel=0)
    for z, r_ in ((.75, .62), (1.2, .5), (1.6, .36)):
        k.cyl(r_, .75, (0, 0, z), "#2c9147", r2=.05, sides=10, bevel=0)


def vinegar(k):
    """A giant bottle of vinegar, held upside down to pour (cap end down)."""
    k.cyl(.62, 1.9, (0, 0, 1.9), "#d9f7ff", rough=.1)
    k.cyl(.62, .8, (0, 0, .62), "#d9f7ff", r2=.62, rough=.1)
    k.cyl(.24, .55, (0, 0, -.02), "#d9f7ff", r2=.55, rough=.1, bevel=0)
    k.box((1.0, 1.3, .9), (0, 0, 1.75), "#ff70a6", bevel=.05)
    import sets_school
    for y, rz in ((.68, 180), (-.68, 0)):
        o = sets_school.text("FIZZ", (0, y, 1.75), .44, "#ffffff", rot=(math.radians(90), 0, math.radians(rz)), extrude=.02, emit=.6)
        o.parent = k.root


def pour_stream(k):
    k.cyl(.17, 3.0, (0, 0, 1.5), "#bfefff", r2=.24, sides=12, rough=.1, emit=.6, bevel=0)
    for i in range(7):
        a = i * .9
        k.sphere(.22, (.5 * math.cos(a), .5 * math.sin(a), .1 + .1 * (i % 3)), "#ffffff", emit=.6)


def _timer(label, color):
    def fn(k):
        """A chunky countdown clock (digits face +y)."""
        k.box((6.0, 1.5, 3.2), (0, 0, 1.7), "#23263a", rough=.4, bevel=.25)
        k.box((5.4, .1, 2.5), (0, .76, 1.7), "#0a0c16", rough=.2, bevel=.05)
        _txt(k, label, (0, .86, 1.7), 2.2, color, emit=3.0)
        for x in (-1.5, 1.5):
            k.sphere(.75, (x, 0, 3.55), "#ffb02e", scale=(1, 1, .7), rough=.25)
        k.box((.25, .25, .9), (0, 0, 3.7), "#cfd6e2")
    return fn


timer_5, timer_1 = _timer("5:00", "#ffb43a"), _timer("1:00", "#ff4040")


def school_bell(k):
    """The big red wall bell."""
    k.box((3.4, .4, 3.4), (0, -.3, 2.2), "#f4efe4", bevel=.1)
    k.sphere(1.6, (0, .1, 2.2), "#e01b24", scale=(1, .55, 1), rough=.15)
    k.torus(1.55, .14, (0, -.05, 2.2), "#a80f18", rot=(90, 0, 0))
    k.sphere(.28, (0, 1.0, 2.2), "#ffd23f", rough=.15)
    k.box((.22, .22, 1.3), (1.35, .3, .7), "#3a3f4d", rot=(0, 28, 0))
    k.sphere(.3, (1.0, .4, 1.25), "#ffd23f", rough=.15)


def a_plus(k):
    """A giant A+ paper."""
    k.box((5.0, .2, 6.2), (0, 0, 3.1), "#ffffff", bevel=.06)
    for i in range(6):
        k.box((4.3, .05, .06), (0, .11, .8 + i * .8), "#9cc2ff", bevel=0)
    k.torus(1.95, .13, (0, .16, 3.4), "#e01b24", rot=(90, 0, 0))
    _txt(k, "A+", (0, .2, 3.4), 2.5, "#e01b24", tilt=-8)
    k.cyl(.75, .15, (1.75, .2, 5.5), "#ffd23f", rot=(90, 0, 0), sides=5, emit=.4)


def pluto(k):
    """Worn on the torso: you are the planet now. Head, hands and feet stick out."""
    k.sphere(1.85, (0, 0, -.35), "#d9c2a0", scale=(1.0, .95, .88), rough=.95, emit=.12)
    r = random.Random(4)
    for i in range(12):
        a, z = r.uniform(-1.4, 1.4), r.uniform(-1.2, .5)
        q = 1.85 * math.sqrt(max(.05, 1 - (z / 1.7) ** 2))
        k.sphere(r.uniform(.16, .34), (q * math.sin(a), q * .95 * math.cos(a), -.35 + z), "#b3936b", scale=(1, .35, 1), rough=1)
    _txt(k, "PLUTO", (0, 1.8, -.3), .62, "#ffffff", emit=1.0)


def _planet(c, c2, ring=False):
    def fn(k):
        k.sphere(2.0, (0, 0, 2.0), c, rough=.8, emit=.2)
        for z, r_ in ((1.2, 1.85), (2.1, 2.02), (2.9, 1.8)):
            k.cyl(r_, .28, (0, 0, z), c2, rough=.8, emit=.2, sides=36, bevel=.05)
        if ring:
            k.torus(3.0, .3, (0, 0, 2.0), "#ffe5a3", rot=(68, 0, 0), ring=4, seg=40, emit=.3)
    return fn


planet_red, planet_blue, planet_ring = _planet("#ff7043", "#ffab73"), _planet("#3a86ff", "#8ecaff"), _planet("#f4b860", "#d98e32", True)


def solar_system(k):
    """A classroom solar system: planets on sticks, one empty stick at the end."""
    k.box((13.0, 2.4, .5), (0, 0, .25), "#23263a", bevel=.1)
    k.sphere(1.6, (5.2, 0, 4.0), "#ffc21a", emit=1.0)
    k.cyl(.12, 3.0, (5.2, 0, 1.6), "#cfd6e2", bevel=0)
    for x, r_, z, c in ((2.7, .5, 3.6, "#b8a99a"), (1.2, .7, 4.5, "#3a86ff"), (-.5, .6, 3.5, "#ff5a3c"), (-2.5, 1.05, 4.6, "#f4b860")):
        k.sphere(r_, (x, 0, z), c, emit=.15)
        k.cyl(.09, z - .4, (x, 0, z / 2), "#cfd6e2", bevel=0)
    k.torus(1.6, .14, (-2.5, 0, 4.6), "#ffe5a3", rot=(70, 0, 0), ring=5)
    k.cyl(.09, 3.0, (-5.2, 0, 1.7), "#cfd6e2", bevel=0)
    k.box((1.9, .12, .9), (-5.2, .1, 3.5), "#ffffff", bevel=.03)
    _txt(k, "PLUTO?", (-5.2, .2, 3.5), .42, "#e01b24")


def bridge(k):
    """A new road bridge along x with a man-sized gap in the middle (gap x -3..3, road top z 2.6)."""
    k.box((46.0, 9.0, .1), (0, 0, .06), "#39a9f0", rough=.15, emit=.15, bevel=0)
    for i in range(16):
        k.box((1.6, .16, .04), (-20 + (i * 7.3) % 40, -3.4 + (i * 2.7) % 7, .13), "#c9efff", emit=.5, bevel=0)
    for s in (-1, 1):
        k.box((13.0, 4.6, .6), (s * 9.5, 0, 2.3), "#6b7280", rough=.9)
        k.box((13.0, .25, .5), (s * 9.5, 2.3, 2.45), "#ffffff")
        for i in range(5):
            k.box((1.3, .22, .05), (s * (4.6 + i * 2.6), 0, 2.62), "#ffd23f", bevel=0)
        for x in (4.0, 14.5):
            k.box((1.1, 4.0, 2.2), (s * x, 0, 1.1), "#c0c7d3")
        for i in range(6):
            k.box((.3, .3, 1.6), (s * (3.4 + i * 2.4), -2.2, 3.4), "#e0242c")
        k.box((13.0, .3, .3), (s * 9.5, -2.2, 4.2), "#e0242c")
    for x in (-9.0, 9.0):
        k.box((.4, .4, 9.0), (x, -2.7, 5.0), "#e0242c")
    k.box((19.0, .4, 2.2), (0, -2.7, 9.0), "#1f6b4a", bevel=.1)
    _txt(k, "NEW BRIDGE", (0, -2.45, 9.0), 1.6, "#ffffff", emit=.8)


def car(k):
    """A chunky red car, front toward +x."""
    c = "#ff3b5c"
    k.box((6.0, 3.0, 1.3), (0, 0, 1.25), c, rough=.2, bevel=.25)
    k.box((3.3, 2.7, 1.3), (-.4, 0, 2.45), c, rough=.2, bevel=.25)
    k.box((2.8, 2.76, .85), (-.4, 0, 2.5), "#bfe9ff", rough=.1, emit=.3, bevel=.05)
    k.box((.3, 2.8, 1.0), (-.4, 0, 2.5), c, bevel=.03)
    for x in (-1.9, 1.9):
        for y in (-1.4, 1.4):
            k.cyl(.72, .55, (x, y, .72), "#1b1b1f", rot=(90, 0, 0))
            k.cyl(.34, .6, (x, y, .72), "#e6ebf5", rot=(90, 0, 0))
    for y in (-1.0, 1.0):
        k.box((.15, .5, .4), (3.0, y, 1.45), "#fff3b0", emit=1.5)


BUILDERS = {name: fn for name, fn in globals().items() if callable(fn) and name in (
    "controller mug knife soda toothbrush ticket remote remote_floor cookie pizza_slice homework homework_desk lamp "
    "lamp_broken mud cookie_jar plates_broken plate_stack tray pizza_box nest night_light console skateboard bike "
    "swing_set bleachers stairs marker pool_noodle oven_mitt mailbag microphone soccer_ball cereal_bowl wedding_arch "
    "rocking_chair shelf_photo sandbox slide jungle_gym exam_bed medical_cabinet maze_door maze_slab door_leaf "
    "statue_broken puddle fallen_slab map_paper map_stack map_pile pizza_box_open finish_ribbon coffin coffin_awake coffin_lid ceiling_photo "
    "ceiling_wall last_photo funeral_flowers balloons party_banner pfp_pigeon pfp_group pfp_none pfp_sunny pfp_vince pfp_teacher "
    "pfp_mayor pfp_principal pfp_final pfp_turkey pfp_blaze clipboard bouquet "
    "wall_finn wall_mayor wall_sandwich wall_turkey wall_screens del_turkey del_sunny del_mom del_finn del_sandwich wink_poster wink_poster_flat museum_front gym_front big_button floor_hole popcorn sandwich curtain red_cover deleted_sign dark_eyes "
    "movie_mayor movie_teacher movie_worm movie_vince movie_mop movie_next movie_credits movie_black movie_title poster_dance pull_door mop "
    "refund_desk cape glasses3d "
    "beam toilet toilet_paper rubber_duck birthday_cake cake_smashed cake_chunk foam_blob shower_water bed_cover "
    "foam cake_hat nightcap blanket party_hat sock_hat "
    "heart certificate lasagna grade_flag ice_block suitcase moving_box detention_board homeschool_board fraction_book clock_1150 clock_1159 snowman headset teddy pea_plate love_bus side_bus sleepy_bus wall_rubble blue_phone "
    "vase vase_stand vase_broken vase_glued pacifier chef_hat ankle_monitor glue_hand_r glue_hand_l cane poem_paper poof_cloud spatula white_beard pan_fire smoke_puff grounded_board grounded_mom_board vote_box "
    "dodgeball dot_forehead dot_nose dot_tie red_dot floor_dot shades mouth_sandwich rule_book rule_page report_card school_desk pizza_hat podium doorway warm_mug small_cake "
    "volcano volcano_hot lava_jet lava_blob lava_puddle lava_ceiling hamster hamster_lava lava_hat lava_specs lava_vest paper_shoe_l paper_shoe_r "
    "poster_dino poster_maybe poster_vince font_screen tape_roll rock paint_brush mini_tree vinegar pour_stream timer_5 timer_1 school_bell a_plus "
    "pluto planet_red planet_blue planet_ring solar_system bridge car").split()}


def build(name, parent=None):
    k = Kit("prop_" + name)
    BUILDERS[name](k)
    if parent is not None:
        k.root.parent = parent
    return k.root


# ------------------------------------------------------------------ "Don't Say Lock In" (2026-12-28)
STEEL, STEEL2, STEEL3, BRASS = "#8fa3bf", "#6f83a3", "#b9c8dc", "#f2b632"
VR = 3.9                                          # radius of the round vault opening (centre z = VR)


def vault_frame(k):
    """A steel wall with a round hole for the vault door and a sandwich slot at the bottom right (front +y)."""
    W, H, D, n = 6.6, 10.5, .5, 64
    bm = bmesh.new()

    def ring(y):
        inn, out = [], []
        for i in range(n):
            a = 2 * math.pi * i / n
            c, s = math.cos(a), math.sin(a)
            inn.append(bm.verts.new((VR * c, y, VR + VR * s)))
            m = min([W / abs(c)] if abs(c) > 1e-6 else [1e9])
            m = min(m, ((H - VR) / s) if s > 1e-6 else (VR / -s) if s < -1e-6 else 1e9)
            out.append(bm.verts.new((m * c, y, VR + m * s)))
        return inn, out
    fi, fo = ring(D)
    bi, bo = ring(-D)
    for i in range(n):
        j = (i + 1) % n
        for q in ((fi[i], fi[j], fo[j], fo[i]), (bi[j], bi[i], bo[i], bo[j]), (fi[j], fi[i], bi[i], bi[j]), (fo[i], fo[j], bo[j], bo[i])):
            try:
                bm.faces.new(q)
            except ValueError:
                pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    k._ob(bm, STEEL2, (0, 0, 0), (0, 0, 0), .45, 0.0, 0, False)
    for sx in (-1, 1):                            # corner fillers (the ring is cut straight across the corners)
        k.box((1.0, .96, 1.6), (sx * 6.1, 0, 9.7), STEEL2, rough=.45, bevel=0)
        k.box((1.0, .96, 1.6), (sx * 6.1, 0, .8), STEEL2, rough=.45, bevel=0)
    k.torus(VR + .3, .34, (0, .5, VR), STEEL3, rot=(90, 0, 0), seg=56, rough=.3)
    for i in range(18):
        a = 2 * math.pi * i / 18
        z = VR + (VR + .95) * math.sin(a)
        if z > .3:
            k.sphere(.17, ((VR + .95) * math.cos(a), .52, z), BRASS, rough=.25)
    k.box((13.0, .3, .7), (0, .5, 10.1), BRASS, rough=.35, bevel=.05)
    for i in range(13):
        k.box((.5, .06, .95), (-6.0 + i, .66, 10.1), "#22252f", rot=(0, 35, 0), bevel=0)
    k.box((1.9, .3, 1.35), (5.5, .5, .85), "#22252f", rough=.6, bevel=.06)       # the slot
    k.box((2.1, .4, .25), (5.5, .55, 1.6), BRASS, rough=.3, bevel=.04)


def _vault_door(lamp):
    def fn(k):
        """The round door. Origin = its hinge on the left (x 0); path yaw 0 = shut, 105 = wide open toward +y."""
        cx, y = 4.4, .35
        k.cyl(VR - .06, 1.0, (cx, y, VR), STEEL, rot=(90, 0, 0), sides=64, rough=.35, bevel=.12)
        k.cyl(VR - .7, .35, (cx, y + .55, VR), STEEL3, rot=(90, 0, 0), sides=64, rough=.3, bevel=.08)
        k.cyl(VR - .7, .3, (cx, y - .55, VR), STEEL3, rot=(90, 0, 0), sides=64, rough=.3, bevel=.08)
        for i in range(12):
            a = 2 * math.pi * i / 12
            for yy in (y + .75, y - .72):
                k.sphere(.2, (cx + 2.75 * math.cos(a), yy, VR + 2.75 * math.sin(a)), BRASS, scale=(1, .6, 1), rough=.25)
        k.torus(1.35, .17, (cx, y + 1.25, VR), BRASS, rot=(90, 0, 0), rough=.2)       # the wheel
        for a in (0, 60, 120):
            k.box((2.7, .18, .2), (cx, y + 1.25, VR), BRASS, rot=(0, a, 0), rough=.25)
        k.cyl(.36, .9, (cx, y + .95, VR), BRASS, rot=(90, 0, 0), rough=.2)
        k.cyl(.62, .3, (cx, y + .8, VR + 2.35), "#22252f", rot=(90, 0, 0), rough=.4)
        k.sphere(.45, (cx, y + .95, VR + 2.35), lamp, scale=(1, .6, 1), emit=3.0)
        for z in (2.0, 5.8):
            k.box((1.3, .8, .8), (.35, y + .35, z), STEEL2, rough=.35, bevel=.1)
    return fn


vault_door, vault_door_green = _vault_door("#ff3030"), _vault_door("#35f06a")


def steel_wall(k):
    """A slab of riveted steel wall, front +y."""
    k.box((10.0, .8, 10.4), (0, 0, 5.2), STEEL2, rough=.5, bevel=.1)
    for x in (-2.5, 2.5):
        for z in (1.8, 5.2, 8.6):
            k.box((4.7, .16, 3.1), (x, .44, z), STEEL if (x > 0) == (z == 5.2) else "#8296b5", rough=.45, bevel=.08)
            for sx in (-2.0, 2.0):
                for sz in (-1.2, 1.2):
                    k.sphere(.13, (x + sx, .54, z + sz), STEEL3, rough=.3)
    for i in range(10):
        k.box((.62, .1, .9), (-4.5 + i, .5, .45), BRASS if i % 2 else "#22252f", bevel=0)


def cell_wall(k):
    """A steel wall with a barred window: whoever stands right behind it looks out."""
    for sx in (-1, 1):
        k.box((8.0, .7, 10.4), (sx * 6.2, 0, 5.2), STEEL2, rough=.5, bevel=.05)
        for z in (2.2, 5.2, 8.2):
            for x in (3.2, 5.8, 8.4):
                k.box((2.4, .16, 2.8), (sx * (x + .4), .38, z), STEEL if (int(x) + int(z)) % 2 else "#8296b5", rough=.45, bevel=.08)
    k.box((4.6, .7, 1.7), (0, 0, .85), STEEL2, rough=.5, bevel=.03)
    k.box((4.6, .7, 4.0), (0, 0, 8.4), STEEL2, rough=.5, bevel=.03)
    for x in (-2.25, 2.25):
        k.box((.35, .95, 5.2), (x, .05, 4.05), BRASS, rough=.35)
    for z in (1.6, 6.5):
        k.box((4.8, .95, .35), (0, .05, z), BRASS, rough=.35)
    for x in (-1.45, 1.45):
        k.cyl(.12, 4.8, (x, .15, 4.05), "#d8e2f0", rough=.2)


def study_desk(k):
    """A small desk, open at the front so the person behind it still shows."""
    k.box((5.4, 2.3, .28), (0, 0, 2.9), "#e0a868", bevel=.07)
    k.box((5.5, 2.4, .1), (0, 0, 2.72), "#c98b4a", bevel=.03)
    for x in (-2.45, 2.45):
        for y in (-.9, .9):
            k.box((.26, .26, 2.7), (x, y, 1.35), "#8a5a33", bevel=.03)
    k.box((1.6, 1.6, .22), (0, -2.35, 1.6), "#3a86ff", bevel=.05)
    for x in (-.65, .65):
        for y in (-3.0, -1.7):
            k.box((.16, .16, 1.5), (x, y, .75), "#55627a", bevel=0)


def desk_mess(k):
    """Rubbish for a desk top."""
    r = random.Random(5)
    for x, y, c in ((-2.1, .3, "#ff4d6d"), (-1.6, -.4, "#06d6a0"), (2.1, .1, "#3a86ff")):
        k.cyl(.24, .8, (x, y, .4), c, rough=.25)
    for i in range(9):
        k.box((1.0, 1.3, .05), (r.uniform(-1.4, 1.6), r.uniform(-.5, .5), .05 + i * .06), "#fffdf4" if i % 3 else "#ffe27a", rot=(0, 0, r.uniform(-60, 60)), bevel=0)
    for i in range(6):
        k.sphere(.26, (r.uniform(-1.8, 1.9), r.uniform(-.7, .8), .7), "#f1ead6", rough=1)
    k.box((1.4, 1.1, .3), (1.2, .3, .75), "#e0242c", rot=(0, 0, 25), bevel=.05)


def pencil_army(k):
    """Every pencil he owns, sharpened, standing in rows."""
    cols = ("#ffd23f", "#ff4d6d", "#3a86ff", "#06d6a0", "#ff8c42", "#7b2cbf")
    for i in range(12):
        for j in range(3):
            x, y = -2.3 + i * .42, -.6 + j * .55
            if abs(x) < 1.1 and j < 2 or abs(x) < .9:                # a gap, so the face behind still shows
                continue
            h = 1.35 + .15 * ((i * 7 + j * 3) % 4)
            k.cyl(.13, h, (x, y, h / 2), cols[(i + j * 2) % 6], sides=6, bevel=0)
            k.cyl(.13, .32, (x, y, h + .16), "#f3d3a2", r2=.035, sides=6, bevel=0)
            k.sphere(.045, (x, y, h + .33), "#23263a")


def shavings(k):
    r = random.Random(8)
    for i in range(46):
        a, q = r.uniform(0, 6.28), r.uniform(.2, 2.2)
        k.torus(.2, .06, (q * math.cos(a), .75 * q * math.sin(a), max(.08, .9 - q * .4) * r.uniform(.3, 1)), "#f3d3a2" if i % 3 else "#ff8c42", rot=(r.uniform(0, 90), r.uniform(0, 90), 0), seg=10, ring=4)


def _book_cover(k, w, h):
    k.box((w, .5, h), (0, 0, h / 2), "#c1272d", rough=.45, bevel=.06)
    k.box((w - .15, .42, h - .15), (.12, 0, h / 2), "#fffbe8", bevel=0)
    for z in (h * .12, h * .88):
        k.box((w - .4, .53, .1), (0, 0, z), BRASS, bevel=0)


def history_book(k):
    """The big history book, standing with its cover to the camera."""
    _book_cover(k, 3.0, 3.8)
    _txt(k, "HISTORY", (0, .29, 2.6), .62, "#ffe14d", emit=.8)
    _txt(k, "SO MUCH", (0, .29, 1.6), .42, "#ffffff", emit=.5)
    _txt(k, "OF IT", (0, .29, 1.1), .42, "#ffffff", emit=.5)


def book_hand(k):
    """The history book held open, cover toward the camera."""
    k.box((2.7, .12, 1.4), (0, 0, .7), "#c1272d", rough=.45, bevel=.04)
    k.box((2.55, .14, 1.32), (0, -.08, .72), "#fffbe8", bevel=.02)
    k.box((.2, .2, 1.4), (0, .03, .7), "#8e1b20", bevel=.03)
    _txt(k, "HISTORY", (0, .15, .7), .46, "#ffe14d", emit=.8)


def _book_page(n):
    def fn(k):
        """A giant open book, page number n."""
        k.box((9.4, .5, 6.6), (0, -.2, 3.3), "#c1272d", rough=.5, bevel=.1)
        for sx in (-1, 1):
            k.box((4.5, .45, 6.2), (sx * 2.28, .1, 3.3), "#fffbe8", rot=(0, 0, -sx * 4), bevel=.05)
            for i in range(6):
                if sx < 0 or i < 2:
                    k.box((3.5, .05, .16), (sx * 2.3, .42, 5.6 - i * .75), "#8d93a8", rot=(0, 0, -sx * 4), bevel=0)
        _txt(k, "PAGE", (2.3, .46, 3.7), .8, "#23263a")
        _txt(k, str(n), (2.3, .46, 2.0), 2.3, "#e01b24")
    return fn


book_page_1, book_page_6, book_page_12 = _book_page(1), _book_page(6), _book_page(12)


def study_plan(k):
    """The study plan: eleven colours, all snacks."""
    k.box((8.6, .3, 9.6), (0, 0, 5.2), "#ffffff", bevel=.1)
    k.box((8.9, .2, 9.9), (0, -.12, 5.2), "#23263a", bevel=.1)
    _txt(k, "STUDY PLAN", (0, .2, 9.2), .85, "#23263a")
    rows = (("SNACK", "#ff4d6d"), ("NAP", "#ff8c42"), ("SNACK", "#ffb400"), ("BIG SNACK", "#a6c307"), ("SNACK", "#2fbf4a"), ("WATER", "#06b6a0"),
            ("SNACK", "#22a7f0"), ("NAP 2", "#3a5bff"), ("SNACK", "#7b2cbf"), ("SNACK?", "#c837ab"), ("SNACK", "#8a5a33"))
    for i, (t, c) in enumerate(rows):
        z = 8.35 - i * .74
        k.box((7.9, .1, .66), (0, .18, z), c, rough=.5, bevel=.04)
        _txt(k, t, (0, .26, z), .5, "#23263a" if i in (1, 2, 3) else "#ffffff", emit=0 if i in (1, 2, 3) else .6)


def exam_calendar(k):
    """Wall calendar: today, two empty days, and the exam."""
    k.box((7.6, .3, 5.6), (0, 0, 4.6), "#ffffff", bevel=.08)
    k.box((7.6, .36, 1.2), (0, 0, 7.1), "#e0242c", bevel=.06)
    _txt(k, "HISTORY EXAM", (0, .22, 7.1), .72, "#ffffff", emit=.5)
    for i, (t, c) in enumerate((("1", "#dfe7f3"), ("2", "#dfe7f3"), ("3", "#ffd23f"))):
        k.box((2.15, .1, 3.2), (-(i - 1) * 2.4, .18, 4.5), c, bevel=.05)
        _txt(k, t, (-(i - 1) * 2.4, .26, 4.5), 1.9, "#23263a" if i < 2 else "#e01b24")
    k.torus(1.3, .13, (-2.4, .3, 4.5), "#e01b24", rot=(90, 0, 0))
    for x in (-3.0, 3.0):
        k.box((.25, .25, 5.0), (x, -.25, 2.5), "#8a5a33")


def tax_pile(k):
    """Seventeen years of tax forms."""
    r = random.Random(3)
    for x, n in ((-1.6, 20), (0, 30), (1.6, 15)):
        for i in range(n):
            k.box((1.45, 1.9, .16), (x + r.uniform(-.1, .1), r.uniform(-.1, .1), .08 + i * .17), "#fffdf4" if i % 4 else "#e8eefb", rot=(0, 0, r.uniform(-9, 9)), bevel=0)
    k.box((3.4, .2, 1.5), (0, 1.15, 1.5), "#e0242c", bevel=.05)
    _txt(k, "TAXES", (0, 1.27, 1.5), .85, "#ffffff", emit=.6)


def gym_kit(k):
    """An exercise mat and a pair of dumbbells nobody has used."""
    k.box((7.0, 3.4, .14), (0, 0, .07), "#7b2cbf", rough=.8, bevel=.04)
    for x, y in ((-4.6, .4), (4.7, .1)):
        k.cyl(.13, 1.7, (x, y, .55), "#cfd6e2", rot=(0, 90, 0))
        for s in (-.75, .75):
            k.cyl(.55, .45, (x + s, y, .55), "#23263a", rot=(0, 90, 0))


def home_sign(k):
    k.box((7.4, .3, 3.0), (0, 0, 1.5), "#8a5a33", bevel=.1)
    k.box((6.9, .34, 2.5), (0, .02, 1.5), "#fff3d6", bevel=.05)
    _txt(k, "HOME", (0, .24, 2.05), .85, "#e0242c", emit=.3)
    _txt(k, "SWEET HOME", (0, .24, 1.0), .75, "#e0242c", emit=.3)


def ceiling_shine(k):
    """The clean patch on the ceiling (hangs at the ceiling, seen from below), with sparkles."""
    k.cyl(3.4, .12, (0, 0, 0), "#e9fbff", sides=40, rough=.1, emit=.9)
    for x, y in ((1.9, 1.2), (-2.1, .8), (.4, -1.8)):
        for a in (0, 90):
            k.box((1.1, .16, .1), (x, y, -.12), "#ffffff", rot=(0, 0, a), emit=3.0, bevel=0)


def sponge(k):
    k.box((1.5, .8, .7), (0, 0, .5), "#ffd23f", rough=1, bevel=.08)
    k.box((1.5, .8, .22), (0, 0, .96), "#2fbf4a", rough=1, bevel=.04)
    for x in (-.5, 0, .5):
        k.sphere(.26, (x, .2, 1.15), "#ffffff", rough=.3)


def giant_beard(k):
    """Worn on the head: decades of beard, down to the knees (origin = head centre)."""
    c = ("#efece4", "#ddd8cc", "#ffffff")
    for i in range(46):                           # long wavy locks, widest at the chest, one point at the bottom
        u = i / 45
        z = -.62 - 3.4 * u
        w = (.55 + .75 * math.sin(math.pi * min(1, u * 1.25 + .1))) * (1 - max(0, u - .55) * 1.7)
        for j in range(5):
            q = (j - 2) / 2
            k.sphere(.27, (q * w + .07 * math.sin(i * .5 + j), .66 + .2 * (1 - q * q), z - .16 * (1 - q * q)), c[(j + i // 9) % 3], scale=(1, .8, 1.3), rough=1.0)
    for sx in (-1, 1):
        k.sphere(.2, (sx * .3, .66, -.44), "#ffffff", scale=(1.7, .6, .7), rough=1.0)
        k.sphere(.26, (sx * .58, .4, -.42), c[0], rough=1.0)


def guard_cap(k):
    k.cyl(.78, .4, (0, 0, .72), "#1d2a4d", rough=.6)
    k.cyl(.8, .4, (0, .05, 1.08), "#1d2a4d", r2=1.05, rough=.6)
    k.box((1.35, .65, .12), (0, .82, .58), "#0c0f1a", rot=(-14, 0, 0), rough=.2, bevel=.04)
    k.cyl(.27, .12, (0, .9, 1.02), BRASS, rot=(90, 0, 0), sides=6, emit=.3)


timer_4, timer_10 = _timer("4:00", "#35f06a"), _timer("10:00", "#ff4040")

BUILDERS.update({n: globals()[n] for n in (
    "vault_frame vault_door vault_door_green steel_wall cell_wall study_desk desk_mess pencil_army shavings history_book book_hand book_page_1 book_page_6 "
    "book_page_12 study_plan exam_calendar tax_pile gym_kit home_sign ceiling_shine sponge giant_beard guard_cap timer_4 timer_10").split()})


# ------------------------------------------------------------------ "I'll Wait" (2026-12-28)

def _door_wall(wall, low, back, brick=False):
    def fn(k):
        """A piece of wall with a doorway in it (opening x +-2.15, z 0..7.3); the leaf is a separate prop."""
        for sx in (-1, 1):
            k.box((4.4, .4, 7.0), (sx * 4.35, 0, 6.5), wall, rough=.8, bevel=0)
            k.box((4.4, .44, 3.0), (sx * 4.35, 0, 1.5), low, rough=.8, bevel=.02)
            k.box((.35, .7, 7.5), (sx * 2.32, 0, 3.75), "#ffffff", bevel=.05)
        k.box((4.4, .4, 2.6), (0, 0, 8.7), wall, rough=.8, bevel=0)
        k.box((5.0, .7, .35), (0, 0, 7.48), "#ffffff", bevel=.05)
        k.box((9.0, .1, 9.6), (0, -5.2, 4.8), back, emit=.75, bevel=0)
        for sx in (-1, 1):
            k.box((.1, 5.0, 9.6), (sx * 4.3, -2.7, 4.8), back, emit=.55, bevel=0)
        if brick:
            for i in range(9):
                for j in range(4):
                    for sx in (-1, 1):
                        k.box((.92, .08, .5), (sx * (2.95 + j * 1.05 + (.3 if i % 2 else 0) * (j < 3)), .24, .6 + i * 1.05), "#c96a4a" if (i + j) % 3 else "#b55a3c", rough=.9, bevel=.02)
            k.box((14.0, 1.6, .5), (0, .3, 10.1), "#7a3b2e", bevel=.08)
            k.box((3.6, 1.8, .12), (0, 1.4, .06), "#8a6a3a", rough=1, bevel=.03)
            _txt(k, "FINN'S HOUSE", (0, .22, 8.65), .72, "#23263a")
    return fn


door_wall = _door_wall("#ffeec2", "#f2a65a", "#fff3b8")
door_wall_hall = _door_wall("#cfe6f5", "#5b9bd5", "#fff0c0")
door_wall_home = _door_wall("#d97b58", "#c96a4a", "#ffe2ad", brick=True)


def _leaf(color, dark, label=None, rust=False):
    def fn(k):
        """Door leaf with a real window hole (x 1.05..3.15, z 3.6..5.9); hinged at x = 0, gap at the floor."""
        k.box((4.2, .34, 3.05), (2.1, 0, 2.08), color, rough=.5, bevel=.05)
        k.box((4.2, .34, 1.3), (2.1, 0, 6.55), color, rough=.5, bevel=.05)
        for x in (.5, 3.7):
            k.box((1.05, .34, 2.4), (x, 0, 4.75), color, rough=.5, bevel=.02)
        for z in (3.6, 5.9):
            k.box((2.4, .46, .18), (2.1, 0, z), dark, bevel=.03)
        for x in (1.0, 3.2):
            k.box((.18, .46, 2.4), (x, 0, 4.75), dark, bevel=.03)
        k.box((3.2, .4, .16), (2.1, 0, 1.0), dark, bevel=.03)
        k.sphere(.24, (3.75, .32, 3.1), "#facc15", rough=.3)
        if label:
            k.box((3.5, .08, .95), (2.1, .2, 6.55), "#ffffff", bevel=.03)
            _txt(k, label, (2.1, .27, 6.55), .68, "#1f2937")
        if rust:
            for i in range(17):                          # tally marks: decades of waiting
                x = .45 + (i % 9) * .42
                k.box((.08, .05, .5), (x, .19, 2.9 - (i // 9) * .75), "#fff7d6", rot=(0, 4 * ((i % 3) - 1), 0), bevel=0)
    return fn


class_leaf = _leaf("#2f80d0", "#1b4f8a")
room12_leaf = _leaf("#9a5b34", "#5f3519", "ROOM 12", rust=True)
home_leaf = _leaf("#2a9d6f", "#176348")


def padlock(k):
    """An enormous padlock (hangs on the door)."""
    k.torus(.72, .19, (0, 0, 1.95), "#d5dbe6", rot=(90, 0, 0), rough=.25)
    k.box((2.3, .75, 1.75), (0, 0, .9), "#f6b81a", rough=.3, bevel=.16)
    k.box((2.36, .5, .28), (0, .16, .32), "#c98a08", rough=.4, bevel=.05)
    k.cyl(.27, .1, (0, .4, 1.1), "#23180a", rot=(90, 0, 0), bevel=0)
    k.box((.2, .1, .6), (0, .4, .8), "#23180a", bevel=0)


def pupil_desk(k):
    k.box((3.0, 1.8, .25), (0, 0, 2.75), "#e0a868", bevel=.06)
    k.box((2.8, 1.5, .5), (0, -.05, 2.4), "#3a86ff", bevel=.05)
    for x in (-1.3, 1.3):
        for y in (-.7, .7):
            k.box((.18, .18, 2.3), (x, y, 1.15), "#55627a", bevel=.03)


def finn_beard(k):
    """Twenty-five years of beard: long, brown, down to the belly; the mouth stays visible (worn, origin = head centre)."""
    c = ("#5a3d28", "#634530", "#523722")
    for i in range(30):
        u = i / 29
        z = -.62 - 1.75 * u
        w = .5 * (1 - u) ** .6 + .05
        for j in range(5):
            q = (j - 2) / 2
            k.sphere(.19, (q * w, .5 + .14 * (1 - q * q), z - .1 * (1 - q * q)), c[j % 3], scale=(1, .8, 1.4), rough=1.0)
    for sx in (-1, 1):
        for q in range(5):
            k.sphere(.13, (sx * .6, .36, -.6 + q * .13), c[q % 3], scale=(.5, 1, 1.1), rough=1.0)


def red_nose(k):
    k.sphere(.14, (0, .66, -.1), "#ff5a4d", rough=.35)


def veil(k):
    """Bridal veil and flower crown (worn on the head)."""
    for i in range(12):
        a = math.pi * 2 * i / 12
        k.sphere(.15, (.66 * math.cos(a), .66 * math.sin(a), .55), ("#ffffff", "#ffb3cf", "#fff3b8")[i % 3], rough=.8)
    k.box((1.5, .12, 2.9), (0, -.82, -.8), "#ffffff", rough=.9, bevel=.05)
    for sx in (-1, 1):
        k.box((.1, 1.0, 2.4), (sx * .82, -.35, -.6), "#fbfbff", rough=.9, bevel=.04)


def chips_bag(k):
    k.box((1.05, .5, 1.33), (0, 0, .67), "#e63946", rough=.3, bevel=.2)
    k.box((1.1, .36, .12), (0, 0, 1.34), "#ffd23f", rough=.3, bevel=.03)
    import sets_school
    for y, rz in ((.26, 180), (-.26, 0)):
        k.cyl(.39, .04, (0, y, .66), "#ffd23f", rot=(90, 0, 0), bevel=0)
        o = sets_school.text("CHIPS", (0, y * 1.12, .66), .27, "#b0121e", rot=(math.radians(90), 0, math.radians(rz)), extrude=.02)
        o.parent = k.root
    for x, z, r in ((-.28, 1.47, 20), (.07, 1.54, -15), (.3, 1.47, 40)):
        k.cyl(.2, .05, (x, 0, z), "#ffc94d", rot=(70, r, 0), bevel=0)


def cobweb(k):
    """A big corner web: corner at the origin, spreading to +x and -z (a thin sheet facing +y)."""
    R = 3.2
    for i in range(6):
        a = math.radians(18 * i)
        k.box((R, .05, .05), (R / 2 * math.cos(a), 0, -R / 2 * math.sin(a)), "#ffffff", rot=(0, math.degrees(a), 0), rough=1, emit=.3, bevel=0)
    for q in (.9, 1.6, 2.3, 3.0):
        for i in range(5):
            a = math.radians(18 * i + 9)
            k.box((.045, .05, q * .32), (q * .97 * math.cos(a), 0, -q * .97 * math.sin(a)), "#ffffff", rot=(0, math.degrees(a), 0), rough=1, emit=.3, bevel=0)


def head_web(k):
    """Cobwebs grown over somebody who has not moved in years (worn on the torso, origin = its centre)."""
    for sx in (-1, 1):
        for i in range(5):
            a = math.radians(20 + 22 * i)
            k.box((1.5, .04, .04), (sx * (1.0 - .75 * math.cos(a)) + sx * .5, .62, 1.0 - .75 * math.sin(a) + .55), "#ffffff", rot=(0, sx * math.degrees(a), 0), rough=1, emit=.3, bevel=0)
        for q in (.5, .9, 1.3):
            for i in range(4):
                a = math.radians(31 + 22 * i)
                k.box((.04, .04, q * .42), (sx * 1.5 - sx * q * math.cos(a), .62, 1.55 - q * math.sin(a)), "#ffffff", rot=(0, sx * math.degrees(a), 0), rough=1, emit=.3, bevel=0)
    k.sphere(.16, (.95, .7, .2), "#1b1b22", rough=.5)
    for i in range(4):
        for sx in (-1, 1):
            k.box((.34, .04, .04), (.95 + sx * .22, .7, .3 - i * .07), "#1b1b22", rot=(0, sx * (30 - i * 20), 0), bevel=0)


def no_pencil(k):
    """A board: one pencil, crossed out."""
    k.box((5.0, .3, 5.0), (0, 0, 2.6), "#ffffff", bevel=.15)
    k.box((.75, .3, 2.6), (0, .2, 2.8), "#ffc52e", rot=(0, 35, 0), bevel=.05)
    k.box((.75, .3, .5), (.88, .2, 4.05), "#ff8fab", rot=(0, 35, 0), bevel=.05)
    k.cyl(.42, .9, (-1.0, .2, 1.38), "#f0cfa0", r2=.05, rot=(0, 215, 0), sides=4, bevel=0)
    k.torus(1.95, .2, (0, .42, 2.6), "#e0242c", rot=(90, 0, 0))
    k.box((3.8, .2, .4), (0, .5, 2.6), "#e0242c", rot=(0, 45, 0), bevel=.05)


def tree(k):
    k.cyl(.75, 6.0, (0, 0, 3.0), "#8a5a33", r2=.6, rough=.9)
    for x, y, z, r in ((0, 0, 8.0, 2.6), (-1.9, .3, 7.0, 1.7), (1.9, .2, 7.1, 1.8), (.2, -.8, 9.6, 1.8), (0, 1.2, 7.0, 1.5)):
        k.sphere(r, (x, y, z), "#3fa34d" if r > 1.75 else "#57bf63", rough=.9)


wait_100, wait_056, wait_010, wait_005, wait_003, wait_002, wait_001 = (_timer(t, c) for t, c in (
    ("1:00", "#ff4040"), ("0:56", "#35f06a"), ("0:10", "#35f06a"), ("0:05", "#35f06a"), ("0:03", "#35f06a"), ("0:02", "#35f06a"), ("0:01", "#35f06a")))
clock_259 = _timer("2:59", "#ffb43a")

BUILDERS.update({n: globals()[n] for n in (
    "door_wall door_wall_hall door_wall_home class_leaf room12_leaf home_leaf padlock pupil_desk finn_beard red_nose veil chips_bag cobweb head_web "
    "no_pencil tree wait_100 wait_056 wait_010 wait_005 wait_003 wait_002 wait_001 clock_259").split()})


# ------------------------------------------------------------------ "Steal a Brainrot" (2026-12-28)
CROC, CROC2, TOAST_RED, CHROME = "#4fbf4a", "#2f8f3a", "#ff5247", "#dfe6ee"


def _sub(k, fn, loc=(0, 0, 0), yaw=0.0, scale=1.0, *a, **kw):
    """Build another prop inside this one, moved / turned / scaled."""
    q = Kit(k.name + "_sub")
    fn(q, *a, **kw)
    q.root.parent = k.root
    q.root.location, q.root.rotation_euler, q.root.scale = loc, (0, 0, math.radians(yaw)), (scale,) * 3
    return q


def _toast(k, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    """A slice of toast standing up, broad side facing +y; loc = its bottom middle."""
    q = Kit(k.name + "_toast")
    q.box((1.5, .34, 1.35), (0, 0, .7), "#b06a2c", rough=.9, bevel=.1)
    q.box((1.66, .34, .55), (0, 0, 1.32), "#b06a2c", rough=.9, bevel=.16)
    q.box((1.24, .4, 1.1), (0, 0, .72), "#f4c777", rough=.95, bevel=.08)
    q.box((1.36, .4, .36), (0, 0, 1.32), "#f4c777", rough=.95, bevel=.1)
    q.root.parent = k.root
    q.root.location, q.root.rotation_euler, q.root.scale = loc, tuple(math.radians(v) for v in rot), (s,) * 3


def _kevin(k, toast=False, shut=False, tag=False):
    """Toasterino Crocodino: half crocodile, half toaster. Snout toward +y, tail toward -y."""
    for sx in (-1, 1):
        for y in (-.85, 1.0):
            k.box((.7, .8, .8), (sx * .82, y, .4), CROC, rough=.6, bevel=.14)
            for i in (-1, 0, 1):
                k.box((.16, .22, .16), (sx * .82 + i * .22, y + .46, .1), "#fffdf2", bevel=.04)
    k.box((2.2, 3.1, 1.75), (0, 0, 1.62), TOAST_RED, rough=.18, bevel=.38)              # the toaster
    k.box((2.26, 3.16, .3), (0, 0, .98), CHROME, rough=.15, bevel=.08)
    k.box((1.75, 2.5, .12), (0, 0, 2.5), CHROME, rough=.15, bevel=.05)
    for x in (-.42, .42):
        k.box((.42, 2.0, .06), (x, 0, 2.57), "#17181d", rough=.9, bevel=0)
    for sx in (-1, 1):                                                                    # lever and dial on both sides
        k.box((.06, .22, 1.0), (sx * 1.12, -.75, 1.75), "#17181d", bevel=0)
        k.box((.34, .5, .26), (sx * 1.26, -.75, 1.45 if not toast else 2.1), CHROME, rough=.15, bevel=.07)
        k.cyl(.34, .16, (sx * 1.14, .55, 1.7), CHROME, rot=(0, 90, 0), rough=.15)
        k.box((.1, .09, .34), (sx * 1.24, .55, 1.78), "#17181d", bevel=.01)
    if toast:
        for x in (-.42, .42):
            _toast(k, (x, 0, 2.4), (0, 0, 90), .95)
    k.box((1.75, 1.0, 1.35), (0, 1.75, 2.15), CROC, rough=.6, bevel=.3)                   # head
    k.box((1.45, 2.0, .55), (0, 3.0, 2.05), CROC, rough=.6, bevel=.2)
    k.box((1.3, 1.85, .32), (0, 2.95, 1.55), CROC2, rough=.6, bevel=.12)
    k.box((1.2, 1.7, .12), (0, 2.95, 1.74), "#ff8fa3", rough=.6, bevel=0)
    for sx in (-1, 1):
        for i in range(5):
            k.cyl(.12, .26, (sx * .64, 2.35 + i * .36, 1.72), "#ffffff", r2=.02, rot=(180, 0, 0), sides=4, bevel=0)
        k.sphere(.17, (sx * .36, 3.85, 2.33), CROC2, scale=(1, 1, .7))
        k.sphere(.07, (sx * .36, 3.98, 2.38), "#14301a")
        if shut:
            k.sphere(.47, (sx * .5, 1.95, 2.95), CROC, rough=.6)
            k.box((.66, .1, .1), (sx * .5, 2.4, 2.85), "#14301a", bevel=.03)
        else:
            k.sphere(.5, (sx * .5, 1.9, 3.0), "#ffffff", rough=.1)
            k.sphere(.23, (sx * .44, 2.26, 3.05), "#111217", rough=.05)
            k.sphere(.075, (sx * .44 + .09, 2.46, 3.15), "#ffffff", emit=1)
            k.box((.72, .2, .17), (sx * .54, 2.12, 3.56), CROC2, rot=(0, sx * 16, 0), bevel=.05)    # worried brows
    for i in (-.42, .42):
        k.box((.28, .05, .3), (i * .42, 4.02, 1.72), "#ffffff", bevel=.03)
    for i in range(5):                                                                     # tail, getting thinner, lifted
        w = 1.3 - .23 * i
        k.box((w, .82, w * .72), (0, -1.75 - i * .66, 1.3 + .1 * i * i), CROC, rough=.6, bevel=.14, rot=(-6 * i, 0, 0))
        k.cyl(.2, .4, (0, -1.75 - i * .66, 1.3 + .1 * i * i + w * .36 + .16), CROC2, r2=.02, sides=4, bevel=0)
    if tag:
        k.torus(.98, .1, (0, 1.42, 1.95), "#3a86ff", rot=(90, 0, 0))
        for sx, rz in ((1, -90), (-1, 90)):
            k.box((.12, 1.9, .8), (sx * 1.42, 0, 1.72), "#fff7d6", bevel=.04)
            _side_txt(k, "KEVIN", (sx * 1.5, 0, 1.72), .56, "#d62839", rz)


def _side_txt(k, body, loc, size, color, rz):
    """Text on a side wall: rz -90 reads from +x, 90 from -x."""
    import sets_school
    o = sets_school.text(body, loc, size, color, rot=(math.radians(90), 0, math.radians(180 + rz)), extrude=.02)
    o.parent = k.root


def kevin(k): _kevin(k)
def kevin_toast(k): _kevin(k, toast=True)
def kevin_tag(k): _kevin(k, tag=True)
def kevin_tag_toast(k): _kevin(k, tag=True, toast=True)
def kevin_sleep(k): _kevin(k, shut=True, tag=True)
def kevin_arms(k): _sub(k, _kevin, (.1, 1.75, -1.15), -90, .6)          # worn on the torso: carried across the chest, snout to +x
def kevin_arms_toast(k): _sub(k, _kevin, (.1, 1.75, -1.15), -90, .6, toast=True)
def kevin_up(k): _sub(k, _kevin, (0, .25, 3.15), -90, .6)              # worn on the torso: held high over the head


def banana_bro(k):
    """Another brainrot: a banana in sneakers and shades."""
    Y, W = "#ffd93b", "#ffffff"
    for i, (x, z, r) in enumerate(((0, 1.35, .62), (-.06, 1.9, .74), (-.1, 2.5, .78), (-.06, 3.1, .72), (.08, 3.65, .58), (.3, 4.1, .38))):
        k.sphere(r, (x, 0, z), Y, scale=(1, .9, 1), rough=.45)
    k.cyl(.17, .5, (.48, 0, 4.5), "#7a5a22", rot=(0, 25, 0), sides=8)
    for sx in (-1, 1):
        k.cyl(.12, .8, (sx * .35, 0, .6), "#23263a", sides=8, bevel=0)
        k.box((.5, .85, .35), (sx * .38, .14, .18), "#3a86ff", bevel=.1)
        k.box((.52, .87, .1), (sx * .38, .14, .05), W, bevel=.02)
        k.cyl(.1, 1.0, (sx * .95, .1, 2.2), "#23263a", rot=(0, sx * -35, 0), sides=8, bevel=0)
        k.sphere(.2, (sx * 1.25, .1, 1.82), W)
        k.box((.56, .14, .4), (-.06 + sx * .33, .68, 3.05), "#101116", rough=.05, bevel=.08)
    k.box((.3, .1, .08), (-.06, .7, 3.12), "#101116", bevel=0)
    k.box((.55, .08, .1), (-.06, .68, 2.42), "#7a3b1d", rot=(0, -10, 0), bevel=.03)


def _gerald(k, shut=False):
    """Gerald the raccoon, sitting up."""
    g, d, l = "#8d95a3", "#2c2f38", "#eef1f5"
    k.sphere(.95, (0, 0, .95), g, scale=(1, .9, 1.02), rough=.95)
    k.sphere(.7, (0, .38, .9), l, scale=(.9, .75, 1), rough=.95)
    k.sphere(.86, (0, .12, 2.3), g, scale=(1.12, .92, .9), rough=.95)
    k.sphere(.42, (0, .78, 2.1), l, scale=(1.05, .8, .75), rough=.95)
    k.sphere(.14, (0, 1.12, 2.22), "#15161a", rough=.1)
    for sx in (-1, 1):
        k.sphere(.3, (sx * .62, .05, 3.0), g, scale=(1, .5, 1.1), rough=.95)
        k.sphere(.17, (sx * .62, .17, 3.0), "#ffb3c1", scale=(1, .5, 1.1), rough=.95)
        k.sphere(.36, (sx * .4, .68, 2.42), d, scale=(1.2, .55, .85), rough=.95)
        if shut:
            k.box((.4, .08, .07), (sx * .38, .9, 2.42), "#ffffff", bevel=.02)
        else:
            k.sphere(.17, (sx * .37, .86, 2.45), "#ffffff", rough=.05)
            k.sphere(.1, (sx * .35, .97, 2.46), "#0c0d11", rough=.05)
        k.sphere(.27, (sx * .85, .42, 1.25), g, scale=(.8, .9, 1.4), rough=.95)
        k.sphere(.2, (sx * .72, .78, .95), d, rough=.95)
        k.sphere(.32, (sx * .55, .75, .22), d, scale=(.9, 1.3, .7), rough=.95)
    for i in range(6):
        k.sphere(.42 - .03 * i, (.75 + .3 * i, -.45, .5 + .3 * i), g if i % 2 == 0 else d, rough=.95)


def gerald(k): _gerald(k)
def gerald_sleep(k): _gerald(k, True)


def couch(k):
    c, c2 = "#2ea8a0", "#46c7be"
    k.box((7.6, 2.9, 1.2), (0, 0, .95), c, rough=.9, bevel=.15)
    k.box((7.6, .9, 3.0), (0, -1.2, 2.2), c, rough=.9, bevel=.3)
    for sx in (-1, 1):
        k.box((.95, 2.9, 2.3), (sx * 3.6, 0, 1.55), c, rough=.9, bevel=.3)
        k.box((2.95, 2.0, .6), (sx * 1.52, .35, 1.75), c2, rough=.9, bevel=.2)
        k.box((2.8, .5, 1.5), (sx * 1.5, -.62, 2.75), c2, rough=.9, bevel=.2)
        for y in (-1, 1):
            k.box((.35, .35, .45), (sx * 3.4, y * 1.05, .2), "#7a4a2c")
    k.box((1.3, .5, 1.3), (-2.3, .1, 2.6), "#ffd23f", rot=(14, 12, 0), rough=.9, bevel=.18)


def fridge(k):
    c, s = "#ff7b6b", "#e8edf3"
    k.box((3.4, 2.8, 7.2), (0, 0, 3.8), c, rough=.25, bevel=.2)
    k.box((3.44, .1, .12), (0, 1.38, 5.1), "#22252c", bevel=0)
    for z in (4.2, 6.1):
        k.box((.22, .3, 1.3), (1.25, 1.52, z), s, rough=.2, bevel=.06)
    for x, z, cc in ((-.7, 6.2, "#ffd23f"), (-.3, 3.6, "#7bdff2"), (-1.0, 2.6, "#ffffff")):
        k.box((.9, .06, .9), (x, 1.43, z), cc, rot=(0, 6, 0), bevel=0)
        k.sphere(.12, (x, 1.5, z + .4), "#d62839")
    for sx in (-1, 1):
        k.box((.5, 2.4, .3), (sx * 1.3, 0, .15), "#22252c")


def big_stairs(k):
    """A whole wooden staircase, going up toward +x: 7 steps, 7 studs high, 8.4 long."""
    for i in range(7):
        k.box((1.24, 3.0, .28), (-3.6 + 1.2 * i, 0, 1.0 * (i + 1) - .14), "#e0a868", rough=.6, bevel=.05)
        k.box((.2, 2.9, .86), (-4.12 + 1.2 * i, 0, 1.0 * i + .43), "#ffffff", bevel=.02)
        k.box((1.26, 1.5, .06), (-3.6 + 1.2 * i, 0, 1.0 * (i + 1) + .02), "#d62839", rough=1, bevel=.01)
        k.box((.16, .16, 2.4), (-3.6 + 1.2 * i, -1.35, 1.0 * (i + 1) + 1.2), "#ffffff", bevel=.03)
    a = math.degrees(math.atan2(6.0, 7.2))
    k.box((9.8, .3, .3), (0, -1.35, 6.3), "#a86a34", rot=(0, -a, 0), bevel=.08)
    for y in (-1.4, 1.4):
        k.box((10.6, .25, .9), (-.1, y, 3.1), "#c98f58", rot=(0, -a, 0), bevel=.03)


def landing(k):
    """The upstairs floor, cut open: a ledge at z 7 with a door behind it. Someone can sit on its edge (y 1.6)."""
    k.box((9.0, 3.4, .7), (0, 0, 6.65), "#c98f58", rough=.7, bevel=.05)
    k.box((9.06, .2, .8), (0, 1.7, 6.65), "#ffffff", bevel=.03)
    k.box((9.0, .3, 6.6), (0, -1.65, 10.3), "#bfe6dc", rough=.8, bevel=0)
    k.box((3.0, .2, 5.4), (2.2, -1.45, 9.7), "#ffffff", bevel=.03)
    k.box((2.4, .24, 5.0), (2.2, -1.42, 9.5), "#2f80d0", bevel=.03)
    k.sphere(.16, (1.3, -1.2, 9.3), "#facc15")
    k.box((1.8, .12, 1.8), (-2.4, -1.44, 10.6), "#ffd23f", bevel=.03)
    k.box((1.4, .16, 1.4), (-2.4, -1.42, 10.6), "#ff6f59", bevel=.02)
    k.box((9.0, .3, 6.4), (0, -1.65, 3.2), "#ffdca8", rough=.8, bevel=0)


def _mail_leaf(k):
    """Front door (hinge x = 0, 4.2 wide) with a big mail slot, z 3.0..3.75."""
    c, dk = "#d62839", "#8f1626"
    k.box((4.2, .34, 2.65), (2.1, 0, 1.6), c, bevel=.03)
    k.box((4.2, .34, 3.35), (2.1, 0, 5.5), c, bevel=.03)
    for x in (.12, 4.08):
        k.box((.24, .34, .95), (x, 0, 3.4), c, bevel=0)
    for z in (2.95, 3.85):
        k.box((4.0, .5, .16), (2.1, 0, z), "#f2b632", rough=.25, bevel=.04)
    k.box((2.6, .42, 1.7), (2.1, 0, 5.7), dk, bevel=.04)
    k.sphere(.24, (3.75, .34, 2.2), "#f2b632", rough=.25)
    _txt(k, "MAIL", (2.1, .3, 4.35), .55, "#fff3c4")


mail_leaf = _mail_leaf


def closet(k):
    """Inside a big closet, open toward +y: 8 wide, 3.4 deep, 9 high."""
    w, d = "#8a5a33", "#6e4526"
    k.box((8.4, .3, 9.0), (0, -1.8, 4.5), w, rough=.8, bevel=0)
    for i in range(7):
        k.box((.08, .06, 8.9), (-3.6 + i * 1.2, -1.63, 4.5), d, bevel=0)
    for sx in (-1, 1):
        k.box((.35, 3.7, 9.0), (sx * 4.1, 0, 4.5), w, rough=.8, bevel=.03)
    k.box((8.6, 3.8, .35), (0, 0, 9.0), w, bevel=.05)
    k.box((8.4, 3.6, .2), (0, 0, .1), d, bevel=0)
    k.cyl(.1, 7.9, (0, -.9, 8.1), CHROME, rot=(0, 90, 0), bevel=0)
    for i, c in enumerate(("#ff6f59", "#3a86ff", "#ffd23f", "#06d6a0", "#ff8fc0", "#ffffff", "#7b2cbf", "#ff9f1c")):
        x = -3.4 + i * .97
        k.box((.62, 1.3, 2.9), (x, -.95, 6.35), c, rough=.95, bevel=.12)
        k.torus(.16, .035, (x, -.9, 8.05), CHROME, rot=(90, 0, 0), seg=12, ring=5)
    for x, c in ((-3.1, "#ffffff"), (3.0, "#ff5247")):
        k.box((.75, 1.3, .55), (x, .7, .48), c, bevel=.12)


def closet_door(k):
    """One closet door, hinge at x = 0, 4.1 wide (scale x -1 is not needed: turn it by 180 for the other side)."""
    k.box((4.1, .3, 8.7), (2.05, 0, 4.5), "#a8703f", rough=.6, bevel=.05)
    for z in (2.6, 6.5):
        k.box((3.1, .4, 3.1), (2.05, 0, z), "#8a5a33", rough=.6, bevel=.08)
    for y in (-.32, .32):
        k.sphere(.2, (3.7, y, 4.4), "#f2b632", rough=.25)


def closet_gap(k):
    """Two nearly shut closet doors, seen from outside."""
    _sub(k, closet_door, (-4.2, 0, 0), 0)
    _sub(k, closet_door, (4.2, 0, 0), 180)


def bathtub(k):
    """A white tub on gold feet, long side along x; sit in it at h .75."""
    w, i = "#ffffff", "#dff1f8"
    for y in (-1.55, 1.55):
        k.box((6.6, .4, 2.1), (0, y, 1.55), w, rough=.12, bevel=.15)
        k.cyl(.24, 6.9, (0, y, 2.62), w, rot=(0, 90, 0), rough=.12)
    for x in (-3.3, 3.3):
        k.box((.4, 3.3, 2.1), (x, 0, 1.55), w, rough=.12, bevel=.15)
        k.cyl(.24, 3.5, (x, 0, 2.62), w, rot=(90, 0, 0), rough=.12)
        for y in (-1.2, 1.2):
            k.sphere(.32, (x * .85, y, .3), "#f2b632", rough=.2)
    k.box((6.3, 3.0, .3), (0, 0, .7), i, bevel=0)
    k.cyl(.13, 1.5, (3.3, 0, 3.2), "#f2b632", rough=.2)
    k.cyl(.13, .9, (2.95, 0, 3.9), "#f2b632", rot=(0, 90, 0), rough=.2)


def bathtub_foam(k):
    bathtub(k)
    r = random.Random(5)
    for i in range(34):
        k.sphere(r.uniform(.35, .62), (r.uniform(-2.8, 2.8), r.uniform(-1.1, 1.2), 2.45 + r.uniform(0, .25)), "#ffffff" if i % 3 else "#e4f5ff", rough=.9)


def toast_slice(k):
    """In the hand: a slice with a bite out of it."""
    _toast(k, (0, 0, 0), (0, 0, 0), .62)


def toast_fly(k):
    _toast(k, (0, 0, -.8), (0, 0, 0), 1.0)


def toast_plate(k):
    k.cyl(1.15, .14, (0, 0, .07), "#ffffff", r2=1.3, rough=.2)
    for i in range(4):
        k.box((1.4 - .05 * i, 1.4, .3), (.06 * (i % 2), 0, .3 + .32 * i), "#e2a552", rot=(0, 0, 14 * i), rough=.95, bevel=.12)
    k.box((.5, .5, .2), (0, 0, 1.6), "#fff176", rough=.3, bevel=.06)


def house_key(k):
    _sub(k, _house_key, (0, 0, 0), 0, .62)


def _house_key(k):
    g = "#f2b632"
    k.torus(.42, .13, (0, 0, 1.75), g, rot=(90, 0, 0), rough=.2)
    k.box((.2, .16, 1.4), (0, 0, .65), g, rough=.2, bevel=.03)
    for z in (.1, .42):
        k.box((.42, .16, .18), (.24, 0, z), g, rough=.2, bevel=.03)
    k.box((.5, .1, .6), (0, 0, 2.5), "#ff8fc0", rot=(0, 20, 0), bevel=.05)


def rare_stand(k):
    """A gold podium with a velvet top and a LEGENDARY plate."""
    k.box((5.4, 4.6, .5), (0, 0, .25), "#f2b632", rough=.2, bevel=.1)
    k.box((4.8, 4.0, 1.5), (0, 0, 1.2), "#7b2cbf", rough=.5, bevel=.08)
    k.box((5.2, 4.4, .35), (0, 0, 2.05), "#f2b632", rough=.2, bevel=.1)
    k.box((4.6, 3.8, .1), (0, 0, 2.25), "#d62839", rough=1, bevel=.02)
    _txt(k, "LEGENDARY", (0, 2.08, 1.2), .72, "#ffe169", emit=1.0)


def _house(k, wall, roof, lit):
    win = ("#ffe27a", 2.6) if lit else ("#25305a", .15)
    k.box((10.0, 6.0, 7.0), (0, 0, 3.5), wall, rough=.85, bevel=.05)
    for sy in (-1, 1):
        k.box((11.0, 4.6, .5), (0, sy * 1.75, 8.55), roof, rot=(-sy * 38, 0, 0), rough=.8, bevel=.05)
    for sx in (-1, 1):
        k.box((.6, 3.6, 1.6), (sx * 4.6, 0, 7.6), wall, bevel=.03)
        k.box((2.7, .3, 2.7), (sx * 3.0, 3.0, 4.3), "#ffffff", bevel=.04)
        k.box((2.2, .3, 2.2), (sx * 3.0, 3.1, 4.3), win[0], emit=win[1], bevel=0)
        k.box((2.2, .36, .16), (sx * 3.0, 3.12, 4.3), "#ffffff", bevel=0)
        k.box((.16, .36, 2.2), (sx * 3.0, 3.12, 4.3), "#ffffff", bevel=0)
        k.sphere(1.0, (sx * 3.4, 3.8, .7), "#3f9a46", scale=(1.6, .8, .9), rough=1)
    k.box((2.3, .3, 4.3), (0, 3.0, 2.15), "#ffffff", bevel=.04)
    k.box((1.8, .3, 3.9), (0, 3.1, 1.95), roof, bevel=.04)
    k.sphere(.13, (.6, 3.32, 1.9), "#f2b632")
    k.box((1.4, 1.4, 3.0), (3.2, -1.0, 9.6), "#a34a35", rough=.9, bevel=.03)
    k.sphere(.28, (0, 3.35, 4.8), "#fff3c4", emit=5.0 if lit else .1)


_HOUSES = dict(a=("#f7c59f", "#b5432f"), b=("#a9d6f5", "#3d5a98"), c=("#f6e27f", "#4b8b5a"))


def _mk_house(c, lit):
    return lambda k: _house(k, _HOUSES[c][0], _HOUSES[c][1], lit)


for _c in "abc":
    globals()["house_%s_dark" % _c] = _mk_house(_c, False)
    globals()["house_%s_lit" % _c] = _mk_house(_c, True)


def empty_lot(k):
    """Where a house was: dirt, a broken outline of the walls and a welcome mat."""
    k.box((13.0, 9.0, .08), (0, 0, .05), "#a77b50", rough=1, bevel=0)
    for x, y, sx, sy in ((-6, 0, .5, 8.5), (6, 0, .5, 8.5), (0, -4.2, 12.4, .5), (-4, 4.2, 4.5, .5), (4, 4.2, 4.5, .5)):
        k.box((sx, sy, .5), (x, y, .25), "#d7cdbd", rough=.9, bevel=.05)
    k.box((2.6, 1.5, .1), (0, 5.0, .1), "#c98f4e", rough=1)


def big_sun(k):
    """A cheerful rising sun (origin = its bottom)."""
    k.cyl(4.0, .3, (0, 0, 4.0), "#ffd23f", rot=(90, 0, 0), sides=40, emit=1.6)
    for i in range(12):
        a = math.radians(30 * i)
        k.box((.9, .25, 1.7), (5.4 * math.sin(a), -.1, 4 + 5.4 * math.cos(a)), "#ff9f1c", rot=(0, 30 * i, 0), emit=1.3, bevel=.1)


def family_photo(k):
    """An empty gold picture frame big enough to stand behind (opening 13 x 8.6)."""
    g = "#f2b632"
    for sx in (-1, 1):
        k.box((.8, .5, 10.2), (sx * 6.9, 0, 5.1), g, rough=.2, bevel=.12)
    for z in (.4, 9.8):
        k.box((14.6, .5, .8), (0, 0, z), g, rough=.2, bevel=.12)


def soot(k):
    """Worn on the head: chimney soot."""
    for x, y, z, r in ((-.45, .3, .62, .42), (.4, .1, .72, .45), (0, -.3, .7, .5), (.1, .45, .66, .33)):
        k.sphere(r, (x, y, z), "#23242b", rough=1, scale=(1, 1, .6))
    for x, z in ((-.42, -.18), (.45, .05)):
        k.sphere(.13, (x, .6, z), "#23242b", rough=1, scale=(1.3, .4, .8))


BUILDERS.update({n: globals()[n] for n in (
    "kevin kevin_toast kevin_tag kevin_tag_toast kevin_sleep kevin_arms kevin_arms_toast kevin_up banana_bro gerald gerald_sleep couch fridge big_stairs landing "
    "mail_leaf closet closet_door closet_gap bathtub bathtub_foam toast_slice toast_fly toast_plate house_key rare_stand house_a_dark house_a_lit house_b_dark "
    "house_b_lit house_c_dark house_c_lit empty_lot big_sun family_photo soot").split()})


# ------------------------------------------------------------------ "Never Skip DEREK" kit (2027-01-01)
RED_A = "#ff1f2e"


def _slab(k, pts, d, color, y=0.0, emit=0.0, rough=.35, bevel=.08):
    """A flat shape cut from a slab: pts = (x, z) outline, d = thickness along y."""
    bm = bmesh.new()
    f = [bm.verts.new((x, y + d / 2, z)) for x, z in pts]
    b = [bm.verts.new((x, y - d / 2, z)) for x, z in pts]
    n = len(pts)
    bm.faces.new(f)
    bm.faces.new(b[::-1])
    for i in range(n):
        bm.faces.new((f[i], b[i], b[(i + 1) % n], f[(i + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return k._ob(bm, color, (0, 0, 0), (0, 0, 0), rough, emit, bevel, False)


def _arrow(k, turn=0.0, face=None):
    """The red thumbnail arrow, 5 long. turn 0 points to -x, 90 points down, 180 points to +x; origin = its middle."""
    a = math.radians(turn)
    R = lambda q: (q[0] * math.cos(a) - q[1] * math.sin(a), q[0] * math.sin(a) + q[1] * math.cos(a))
    for s, d, c, e in ((1.0, .7, RED_A, .55), (1.13, .5, "#ffffff", .5)):
        o = .0 if s == 1 else -.0
        pts = [(-2.5, 0), (-.5, 1.7), (-.5, .75), (2.5, .75), (2.5, -.75), (-.5, -.75), (-.5, -1.7)]
        if s > 1:
            pts = [(-2.95, 0), (-.25, 2.25), (-.25, 1.0), (2.75, 1.0), (2.75, -1.0), (-.25, -1.0), (-.25, -2.25)]
        _slab(k, [R(q) for q in pts], d, c, emit=e)
    return k


def red_arrow(k): _arrow(k, 0)
def red_arrow_right(k): _arrow(k, 180)
def red_arrow_down(k): _arrow(k, 90)


def red_arrow_you(k):
    """The same arrow tipped forward: its point comes straight out of the screen at the viewer."""
    q = Kit(k.name + "_arrow")
    _arrow(q, 90)
    q.root.parent = k.root
    q.root.rotation_euler = (math.radians(52), 0, 0)


def arrow_bed(k):
    """The arrow lying in bed: on its side under a blanket, with a nightcap."""
    q = Kit(k.name + "_arrow")
    _arrow(q, 0)
    q.root.parent = k.root
    q.root.location = (0, 0, 0)
    k.sphere(.62, (2.2, .1, .95), "#7cc6f2", scale=(1.1, .9, .9), rough=.9)       # a nightcap on its tail end
    k.cyl(.55, 1.5, (2.75, .1, 1.5), "#7cc6f2", rot=(0, 58, 0), r2=.08, rough=.9)
    k.sphere(.26, (3.45, .1, 1.95), "#ffffff", rough=1)


def ring_light(k):
    for a in (0, 120, 240):
        k.box((.16, 1.5, .16), (.6 * math.sin(math.radians(a)), .6 * math.cos(math.radians(a)), .25), "#20232e", rot=(-18, 0, -a), bevel=0)
    k.cyl(.1, 5.0, (0, 0, 2.7), "#20232e")
    k.torus(1.5, .24, (0, .05, 6.6), "#ffffff", rot=(90, 0, 0), seg=36, emit=3.2)
    k.torus(1.5, .28, (0, -.1, 6.6), "#20232e", rot=(90, 0, 0), seg=36)


def video_camera(k):
    """In the hand / on the floor: a chunky video camera with a red REC light, lens to +y. Base at z 0."""
    k.box((1.1, 1.7, 1.15), (0, 0, .62), "#20232e", bevel=.1)
    k.cyl(.44, .8, (0, 1.15, .62), "#3a3f4d", rot=(90, 0, 0))
    k.cyl(.34, .1, (0, 1.57, .62), "#7bdff2", rot=(90, 0, 0), rough=.1, emit=.5)
    k.box((.2, 1.3, .2), (0, 0, 1.5), "#3a3f4d")
    for y in (-.5, .5):
        k.box((.2, .2, .35), (0, y, 1.3), "#3a3f4d", bevel=0)
    k.sphere(.14, (.38, .88, 1.05), RED_A, emit=3.0)
    k.box((.12, .9, .7), (-.75, -.2, .75), "#7bdff2", emit=.4)


def video_camera_face(k):
    """Worn on the head: the camera held up to one eye."""
    _sub(k, video_camera, (.35, 1.45, -.55), 0, .95)


def fishing_rod(k):
    k.cyl(.11, 1.3, (0, 0, .3), "#7a4a2c")
    k.cyl(.07, 5.6, (0, 0, 3.6), "#e8b04a", r2=.03)
    k.cyl(.28, .3, (.0, .22, .9), "#3a86ff", rot=(90, 0, 0))


def fish_line(k):
    """A line with a big orange fish on it (origin = the fish's middle; the line goes up 5)."""
    k.cyl(.03, 5.0, (0, 0, 3.0), "#ffffff", bevel=0, sides=8, emit=.4)
    k.sphere(.8, (0, 0, 0), "#ff8a1f", scale=(.55, .45, 1.1), rough=.25)
    _slab(k, [(0, -.6), (-.65, -1.5), (.65, -1.5)], .2, "#ff6a00")
    for sy in (-1, 1):
        k.sphere(.13, (.16, .3 * sy, .45), "#ffffff", rough=.1)
        k.sphere(.07, (.18, .4 * sy, .47), "#111111", rough=.1)


def slipper(k):
    k.box((.95, 2.1, .25), (0, 0, .13), "#ff8fc0", bevel=.1)
    k.box((1.05, .95, .55), (0, .45, .48), "#ff5fa8", bevel=.2)
    k.sphere(.26, (0, .5, .82), "#ffffff", rough=1)


def soup_can(k):
    k.cyl(1.0, 2.6, (0, 0, 1.3), "#e0243c", sides=32)
    k.cyl(1.03, 1.1, (0, 0, 1.75), "#ffffff", sides=32)
    for z in (.06, 2.56):
        k.cyl(1.07, .14, (0, 0, z), "#cfd6dd", rough=.2, sides=32)
    _txt(k, "SOUP", (0, 1.07, 1.72), .72, "#e0243c")


def soup_hand(k): _sub(k, soup_can, (0, 0, 0), 0, .62)


def soup_banner(k):
    k.box((7.6, .2, 1.7), (0, 0, .85), "#e0243c", bevel=.1)
    k.box((7.2, .24, 1.35), (0, 0, .85), "#ffd23f", bevel=.06)
    _txt(k, "SPONSORED BY SOUP", (0, .16, .85), .62, "#b0122a")


def video_screen(k):
    """An empty video player to stand behind: opening x +-4.6, z 1.9..9.6; red progress bar and buttons underneath."""
    d = "#14161d"
    for sx in (-1, 1):
        k.box((.5, .6, 10.4), (sx * 4.85, 0, 5.2), d, bevel=.1)
    k.box((10.2, .6, .6), (0, 0, 10.1), d, bevel=.1)
    k.box((10.2, .6, 2.0), (0, 0, 1.0), d, bevel=.1)
    k.box((9.0, .1, .2), (0, .33, 1.7), "#59606e", bevel=0)
    k.box((5.6, .14, .22), (1.7, .33, 1.7), RED_A, emit=.8, bevel=0)
    k.sphere(.24, (-1.1, .36, 1.7), RED_A, emit=.8)
    _slab(k, [(4.2, .5), (4.2, 1.3), (3.5, .9)], .1, "#ffffff", y=.36, emit=.5, bevel=0)
    k.box((40.0, .2, 40.0), (0, -4.6, 5.2), "#7b2cff", emit=.3, bevel=0)
    for i in range(7):
        k.box((40.0, .1, 1.3), (0, -4.4, -8 + i * 5.2), "#9a5cff", rot=(0, 24, 0), emit=.35, bevel=0)


def like_button(k):
    """A big red LIKE button with a thumb; base at z 0."""
    k.box((3.6, .5, 1.5), (0, 0, .75), RED_A, emit=.35, bevel=.25)
    k.box((.5, .2, .62), (1.2, .3, .68), "#ffffff", bevel=.06, emit=.4)
    k.box((.55, .2, .24), (.85, .3, .9), "#ffffff", bevel=.06, emit=.4)
    k.box((.22, .2, .5), (.95, .3, 1.08), "#ffffff", rot=(0, -14, 0), bevel=.05, emit=.4)
    _txt(k, "LIKE", (-.45, .29, .75), .82, "#ffffff")


def _sub_btn(k, label, color, fg, w=6.4):
    k.box((w, .5, 1.7), (0, 0, .85), color, emit=.3, bevel=.25)
    _txt(k, label, (0, .29, .85), .88, fg)


def sub_button(k): _sub_btn(k, "SUBSCRIBE", RED_A, "#ffffff")
def sub_done(k): _sub_btn(k, "SUBSCRIBED", "#c9ced8", "#3a3f4d", 7.0)


def sub_bell(k):
    k.cyl(.62, .95, (0, 0, .75), "#ffd23f", r2=.34, rough=.2)
    k.sphere(.36, (0, 0, 1.2), "#ffd23f", rough=.2)
    k.sphere(.18, (0, 0, .18), "#f2a51a", rough=.2)


def phone_toast(k):
    """A phone as big as a person: Finn's video, a slice of toast, 0:04."""
    k.box((5.4, .5, 8.8), (0, 0, 4.4), "#14161d", bevel=.3)
    k.box((4.9, .1, 7.8), (0, .24, 4.4), "#8fdcff", emit=.5, bevel=0)
    _toast(k, (0, .55, 3.3), (0, 0, 0), 1.5)
    k.box((4.9, .12, 1.0), (0, .27, 7.7), "#ffffff", emit=.4, bevel=0)
    _txt(k, "MY TOAST", (0, .36, 7.7), .75, "#14161d")
    k.box((1.5, .12, .7), (-1.5, .3, 1.9), "#14161d", bevel=0)
    _txt(k, "0:04", (-1.5, .39, 1.9), .52, "#ffffff")
    k.box((4.4, .12, .16), (0, .3, 1.15), RED_A, emit=.8, bevel=0)


def phone_next(k):
    """The next video: a cat in sunglasses."""
    k.box((5.4, .5, 8.8), (0, 0, 4.4), "#14161d", bevel=.3)
    k.box((4.9, .1, 7.8), (0, .24, 4.4), "#ffb3d9", emit=.5, bevel=0)
    k.sphere(1.45, (0, .2, 4.3), "#ff9f43", scale=(1.1, .35, 1), rough=.8)
    for sx in (-1, 1):
        _slab(k, [(sx * .45, 5.4), (sx * 1.45, 5.0), (sx * 1.35, 6.5)], .3, "#ff9f43", y=.4)
        k.box((1.0, .16, .6), (sx * .62, .8, 4.6), "#0b0c10", rough=.1, bevel=.08)
    k.box((.5, .16, .14), (0, .8, 4.75), "#0b0c10", bevel=0)
    k.sphere(.16, (0, .82, 3.95), "#ff5f8f")


def confetti(k):
    r = random.Random(3)
    for i in range(46):
        k.box((.26, .05, .34), (r.uniform(-5, 5), r.uniform(-2, 1), r.uniform(0, 9)), ("#ffd23f", "#ff4fb8", "#39e75f", "#38bdf8")[i % 4], rot=(r.uniform(0, 90), r.uniform(0, 90), r.uniform(0, 90)), bevel=0, emit=.3)


def part_two(k):
    """An end screen slammed in front of the cake."""
    k.box((8.0, .4, 4.4), (0, 0, 2.2), "#14161d", bevel=.15)
    k.box((7.5, .44, 3.9), (0, 0, 2.2), RED_A, emit=.35, bevel=.1)
    _txt(k, "PART 2", (0, .28, 2.85), 1.45, "#ffffff")
    _txt(k, "TOMORROW", (0, .28, 1.3), .95, "#ffd23f")


BUILDERS.update({n: globals()[n] for n in (
    "red_arrow red_arrow_right red_arrow_down red_arrow_you arrow_bed ring_light video_camera video_camera_face fishing_rod fish_line slipper soup_can soup_hand "
    "soup_banner video_screen like_button sub_button sub_done sub_bell phone_toast phone_next confetti part_two").split()})


def kitchen_table(k):
    k.box((7.0, 2.8, .3), (0, 0, 2.9), "#ffffff", rough=.3, bevel=.1)
    k.box((6.5, 2.4, .3), (0, 0, 2.62), "#ff9f43", bevel=.05)
    for x in (-3.0, 3.0):
        for y in (-1.0, 1.0):
            k.box((.4, .4, 2.6), (x, y, 1.3), "#ff9f43", bevel=.06)


def spoon(k):
    k.box((.14, .1, 1.5), (0, 0, .5), "#dfe5ee", rough=.15, bevel=.03)
    k.sphere(.26, (0, .02, 1.4), "#dfe5ee", scale=(.9, .4, 1.3), rough=.15)


def fridge_open(k):
    """A fridge without its door shut: somebody can stand inside (opening x +-2.5, z .5..7.6, floor at .5)."""
    c, i = "#ff7b6b", "#eaf7ff"
    k.box((6.0, .3, 8.6), (0, -3.2, 4.3), c, bevel=.05)
    k.box((5.4, .1, 8.0), (0, -3.0, 4.3), i, emit=.9, bevel=0)
    for sx in (-1, 1):
        k.box((.4, 3.4, 8.6), (sx * 2.8, -1.5, 4.3), c, bevel=.1)
        k.box((.06, 3.2, 7.8), (sx * 2.57, -1.5, 4.3), i, emit=.55, bevel=0)
    k.box((6.0, 3.4, .5), (0, -1.5, 8.5), c, bevel=.1)
    k.box((6.0, 3.4, .5), (0, -1.5, .25), c, bevel=.1)
    k.box((.4, 5.2, 8.4), (3.05, 2.5, 4.3), c, rot=(0, 0, -22), bevel=.12)
    for z in (2.2, 4.6, 6.6):
        k.box((.9, 4.0, .9), (2.45, 2.4, z), "#ffffff", rot=(0, 0, -22), bevel=.06)
    for y, z, col in ((1.4, 5.5, "#2f9e44"), (2.6, 5.5, "#ffd23f"), (3.6, 5.5, "#ff8fab"), (1.6, 3.1, "#3a86ff"), (3.0, 3.1, "#ff9f1c")):
        k.cyl(.3, .95, (2.42 + (y - 2.4) * .4, y, z), col, rough=.2)


def phone_fish(k):
    k.box((5.4, .5, 8.8), (0, 0, 4.4), "#14161d", bevel=.3)
    k.box((4.9, .1, 7.8), (0, .24, 4.4), "#3aa8ff", emit=.5, bevel=0)
    k.sphere(1.5, (-.2, .3, 4.4), "#ff8a1f", scale=(1.15, .3, .75), rough=.3)
    _slab(k, [(1.1, 4.4), (2.1, 5.4), (2.1, 3.4)], .3, "#ff6a00", y=.35)
    k.sphere(.28, (-1.0, .72, 4.75), "#ffffff", rough=.1)
    k.sphere(.15, (-1.05, .95, 4.76), "#111111", rough=.1)
    _txt(k, "FISHING", (0, .36, 7.4), .85, "#ffffff")
    k.box((4.4, .12, .16), (0, .3, 1.15), RED_A, emit=.8, bevel=0)


BUILDERS.update({n: globals()[n] for n in "kitchen_table spoon fridge_open phone_fish".split()})


def phone_stand(k):
    """A phone propped up on the table, playing Derek (pink hair, green hoodie)."""
    k.box((1.5, .16, 2.3), (0, 0, 1.2), "#14161d", rot=(8, 0, 0), bevel=.06)
    k.box((1.3, .05, 2.0), (0, -.1, 1.2), "#7b2cff", emit=.8, bevel=0)
    k.box((.5, .5, .2), (0, .2, .1), "#59606e")


BUILDERS["phone_stand"] = phone_stand


def door_wall_derek(k):
    _door_wall("#7b2cff", "#39e75f", "#3d2f5e")(k)
    k.box((7.4, .1, 1.1), (0, .28, 8.72), "#14161d", bevel=.05)
    _txt(k, "DEREK'S ROOM", (0, .36, 8.72), .78, "#39e75f", emit=.8)


BUILDERS["door_wall_derek"] = door_wall_derek
