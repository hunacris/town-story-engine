"""Writes the scene plan for "The Screenshots Wing" -> bounce/clips/camera_roll/plan.json"""
import json, os, random
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = []
def D(who, do, at=0, **k): return dict(who=who, do=do, at=at, **k)
def F(who, face, at=0): return D(who, "face", at, face=face)
def PO(who, pose, at=0.05, face=None, keep=True): return D(who, "pose", at, pose=pose, keep=keep, **({"face": face} if face else {}))
def S(at, on, size="medium", az=0, height="chest", **k):
    if isinstance(on, (list, dict)) or (isinstance(on, str) and on.startswith("prop:")): k.setdefault("world_az", True)
    return dict(at=at, on=on, size=size, height=height, az=az, **k)
def pr(prop, x=0, y=0, z=0, name=None, yaw=0, **k): return dict(prop=prop, name=name or prop, pos=[x, y, z], yaw=yaw, **k)
def sign(text, show=0, over=None, pos=None, color="#facc15", sfx="ding", **k):
    d = dict(text=text, show=show, color=color, sfx=sfx, **k)
    if over: d["over"] = over
    if pos: d["pos"] = pos
    return d
def beat(text, set_, place, do, shots, life=(0, 0), **k):
    do = [y for d in do for y in ([d] + ([dict(who=d["who"], do="face", at=d["at"], face=d["face"])] if d["do"] == "hold" and d.get("face") else []))]
    B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))
RED, GR = "#ef4444", "#22c55e"
M, BA = "museum", "museum_basement"
wall = lambda n, name, **k: pr("wall_" + n, 0, -8.5, 0, name, **k)
ZN = dict(name="zone", pos=[-.6, -8.4, 1.5], size=[6.0, .3, 8.6])
zoom = lambda n, x, z, w: dict(name=n, pos=[x, -8.4, z], size=[w, .3, w])

# ---- the museum
beat("In this town, your camera roll becomes a museum.", "park", {"me": [1.2, 2.5, 0]},
     [D("me", "hold", 0, item="phone"), F("me", "happy"), D("me", "shock", .4), D("me", "hop", .42), PO("me", "hands_on_head", "w4", "scream")],
     [S(0, "me", "medium", 8, "ground", kick=.42), S("w4", "me", "medium", -14), S("w7-0.1", "prop:museum", "medium", 0, "ground")],
     props=[pr("museum_front", 0, -9, name="museum", path=[[0, 0, -9, 0, 17], [.42, 0, -9, 0, 0], [.5, 0, -9, 0, .8], [.6, 0, -9, 0, 0]])],
     sfx=[["whoosh", 0, .8], ["thud", .4, 1.0], ["bodyfall", .42, .9]], not_shown={"camera": "the giant phone with the camera roll is the museum's front door"})
beat("And everybody gets a ticket.", "park", {"hazel": [5.6, -2.2, 10], "dash": [2.1, .8, 0], "luna": [-2.1, -2.0, 0], "grandma": [-5.4, .8, -10]},
     [D(p, "hold", 0, item="ticket", face="joy") for p in ("hazel", "dash", "luna", "grandma")] + [D(p, "hop", w) for p, w in (("hazel", .1), ("luna", "w1"), ("dash", "w2"), ("grandma", "w4"))],
     [S(0, ["hazel", "dash", "luna", "grandma"], "medium", 0), S("w3", "grandma", "medium", 12)], props=[pr("museum_front", 0, -9, name="museum")])
beat("The mayor had six hundred gym selfies.", M, {"mayor": [2.6, -2.5, 0]},
     [D("mayor", "hold", 0, item="phone"), D("mayor", "pose", .05, pose="flex_r", face="smug"), D("mayor", "pose", "w3", pose="flex_l", face="wink"), D("mayor", "pose", "w5", pose="both_arms_up", face="joy")],
     [S(0, "mayor", "medium", 10), S("w3-0.05", ["mayor", "prop:zone"], "medium", 0)], props=[wall("mayor", "mayor wall")], frames=[ZN], signs=[sign("600", "w3", pos=[-1.7, -3, 2.0], color=RED, size=.85)])
beat("He's never been inside the gym.", "park", {"mayor": [1.4, 1, 0]},
     [D("mayor", "eat", 0, item="pizza_slice"), D("mayor", "look", "w4", turn=30), F("mayor", "worried", "w4")], [S(0, ["mayor", "prop:gym"], "medium", 0), S("w3", "mayor", "medium", 10)],
     props=[pr("gym_front", 0, -5.5, name="gym")], life=(1, 0))
beat("My teacher had nine hundred pictures of the same sandwich.", M, {"teacher": [2.6, -2.5, 0]},
     [D("teacher", "hold", 0, item="sandwich", face="love"), D("teacher", "nod", "w5"), F("teacher", "joy", "w8")],
     [S(0, "teacher", "medium", 10), S("w3-0.05", ["teacher", "prop:zone"], "medium", 0), S("w7", "teacher", "close", -8, punch="w9")],
     props=[wall("sandwich", "sandwich wall")], frames=[ZN], signs=[sign("900", "w3", pos=[-1.7, -3, 2.0], color=RED, size=.85)])
# ---- Finn's wing
beat("Then they opened mine.", M, {"me": [3.2, -2, 0]}, [F("me", "worried"), D("me", "look", .1, turn=20), F("me", "terror", "w2")],
     [S(0, ["me", "prop:zone"], "medium", 0)], props=[wall("finn", "finn wall"), pr("red_cover", 0, -7.9, path=[[0, 0, -7.9, 0, 0], ["w2", 0, -7.9, 0, 0], ["w2+0.35", 0, -7.9, 0, 17]])], frames=[ZN], sfx=[["whoosh", "w2", .9]])
beat("I'm Finn.", M, {"me": [0, 0, 0]}, [D("me", "wave", 0.02, face="worried")], [S(0, "me", "medium", 6)], signs=[sign("FINN", "w1", over="me", z=6.5, color="#f97316")])
beat("Sixty-three selfies.", M, {"me": [3.2, -3, 0]}, [D("me", "hold", 0, item="phone"), F("me", "pain")], [S(0, ["me", "prop:zone"], "medium", 0, amount=.35)],
     props=[wall("finn", "finn wall")], frames=[ZN], signs=[sign("63", "w0+0.3", pos=[-1.7, -3, 2.0], color=RED, size=.85)])
beat("Same face.", M, {}, [], [S(0, "prop:z1", "medium", 0, move="hold")], props=[wall("finn", "finn wall")], frames=[zoom("z1", 1.4, 7.5, 3.4)], sfx=[["ui_toggle", 0, .7]])
beat("Same day.", M, {}, [], [S(0, "prop:z2", "medium", 0, move="hold")], props=[wall("finn", "finn wall")], frames=[zoom("z2", -1.8, 4.5, 3.4)], sfx=[["ui_toggle", 0, .7]])
beat("The guide said, \"Here, we see Finn practicing his wink.\"", M, {"guide": [2.6, -2.5, 15], "daisy": [-3.0, 0, 30], "cody": [-7.0, -2.6, 25]},
     [F("guide", "talk"), D("guide", "pose", "w3", pose="ta-da", face="happy"), F("daisy", "sus"), D("cody", "pose", "w4", pose="think"), F("cody", "sus")],
     [S(0, "guide", "medium", -8), S("w3", ["guide", "daisy", "prop:finn wall"], "medium", 0), S("w7", "prop:z3", "medium", 0, move="push")], props=[wall("finn", "finn wall")], frames=[zoom("z3", .1, 5.8, 2.0)])
beat("My mom bought the poster.", M, {"mom": [2.3, 0.6, 5], "me": [-2.4, -.8, -15]}, [D("mom", "hold", 0, item="wink_poster", face="joy"), D("mom", "hop", "w2"), PO("me", "facepalm", "w2", "pain")],
     [S(0, "mom", "medium", 0), S("w3-0.1", ["mom", "me"], "medium", 0)])
# ---- rule two
beat("Oh, and there's a second rule.", M, {"me": [0, 0, 0]}, [F("me", "sus"), D("me", "look", 0, turn=20), D("me", "wave", "w4", face="sus")], [S(0, "me", "close", 12), S("w3", "me", "medium", -6, punch="w5")],
     life=(0, 2), signs=[sign("RULE #2", "w4", over="me", z=6.5, color=RED)])
beat("If you delete a photo, whatever's in it disappears.", M, {"teacher": [2.6, 0, 5]},
     [D("teacher", "hold", 0, item="sandwich", until="w8", face="love"), D("teacher", "shock", "w8")],
     [S(0, ["teacher", "prop:picture"], "medium", 0), S("w2", "prop:picture", "medium", 0, punch="w2+0.1"), S("w5", "teacher", "close", -8, punch="w8")],
     props=[pr("del_sandwich", -2.8, -1.2, .2, "picture")], sfx=[["ui_toggle", "w2+0.15", .9], ["ui_pop", "w8", .9], ["sparkle", "w8", .5]])
beat("For real.", M, {"teacher": [0, 0, 0]}, [PO("teacher", "hands_on_head", .02, "sob")], [S(0, "teacher", "medium", 5)], life=(0, 2))
beat("I only did it once.", "park", {"me": [0, 0, 0]}, [D("me", "hold", 0, item="phone"), F("me", "sus"), D("me", "look", "w2", turn=25), D("me", "look", "w4", turn=-20)], [S(0, "me", "medium", 10)], life=(1, 1))
random.seed(2)
beat("A turkey chased me, and I took forty pictures while screaming.", "park", {"me": [-15, 0, -90]},
     [D("me", "scurry", 0, to=[34, 0], stop=False), F("me", "scream"), D("me", "hold", 0, item="phone", arm="down")],
     [S(0, "me", "medium", 40, follow=True), S("w4", "me", "medium", 52, follow=True), S("w8", "me", "medium", 30, "ground", follow=True)],
     turkeys=[dict(id="t", at=[-19.5, -.6, -90], walk=[[0, 34, -.6]], speed=14.7, scale=1.15)], life=(0, 1), sfx=[["ui_toggle", w, .8] for w in ("w6", "w7", "w8", "w9", "w9+0.2")], flash_at="w7")
beat("Delete.", "park", {"me": [2.4, 0, 0]}, [D("me", "point", .02, xy=[-2, 3], face="angry")], [S(0, "prop:picture", "medium", 0, punch=.1, punch_amount=.2)], props=[pr("del_turkey", -2.6, -1, .2, "picture")], sfx=[["ui_toggle", .1, 1.0]])
beat("No more turkey.", "park", {"me": [-2.2, 0, -10]}, [F("me", "worried"), PO("me", "hips", "w2", "smug")], [S(0, ["me", "prop:tk"], "medium", 0)], frames=[dict(name="tk", pos=[2.6, -.5, 0], size=[3.4, 2, 4])],
     turkeys=[dict(id="t", at=[2.6, -.5, 25], hide=.25, scale=1.1)], sfx=[["ui_pop", .25, 1.0], ["sparkle", .25, .6]])
# ---- Rocco
beat("Then Rocco snatched my phone.", M, {"me": [2.4, 0, 25], "rocco": [-9, .2, -90]},
     [D("me", "hold", 0, item="phone", until="w2"), F("me", "happy"), D("rocco", "run", 0, to=[-2.6, .2], stop=True), F("rocco", "evil"), D("rocco", "hold", "w2", item="phone"), D("rocco", "turn", "w3", yaw=-15), D("me", "shock", "w2+0.1")],
     [S(0, ["me", "rocco"], "medium", -22), S("w3", "rocco", "medium", 5)], life=(0, 0), sfx=[["whoosh", "w2-0.1", .8]])
beat("\"Let's free up some storage.\"", M, {"rocco": [0, 0, 0]}, [D("rocco", "hold", 0, item="phone", face="evil"), D("rocco", "look", "w2", nod=10)], [S(0, "rocco", "close", -8, "ground", amount=.35)],
     signs=[sign("99% FULL", "w2", over="rocco", z=6.6, color=RED, sfx="ui_error", size=.8)])
beat("He deleted my best friend Sunny.", M, {"sunny": [2.5, 0, 0]}, [D("sunny", "wave", .05, face="happy"), F("sunny", "shock", "w4"), D("sunny", "shock", "w4")],
     [S(0, "prop:picture", "medium", 0, punch="w1"), S("w3", ["sunny", "prop:picture"], "medium", 0)], props=[pr("del_sunny", -2.7, -1, .2, "picture")], sfx=[["ui_toggle", "w1+0.05", 1.0]])
beat("Poof.", M, {"sunny": [2.5, 0, 0]}, [F("sunny", "terror"), D("sunny", "vanish", .12)], [S(0, "sunny", "medium", 0)], props=[pr("del_sunny", -2.7, -1, .2, "picture")])
beat("He deleted my mom.", M, {"mom": [2.5, 0, 0]}, [D("mom", "hold", 0, item="wink_poster", face="joy"), F("mom", "shock", "w3")],
     [S(0, "prop:picture", "medium", 0, punch="w1"), S("w2", "mom", "medium", 8)], props=[pr("del_mom", -2.7, -1, .2, "picture")], sfx=[["ui_toggle", "w1+0.05", 1.0]])
beat("Poof.", M, {"mom": [2.5, 0, 0]}, [D("mom", "hold", 0, item="wink_poster", until=.12, face="shock"), D("mom", "vanish", .12)], [S(0, "mom", "medium", 8)], props=[pr("wink_poster", 1.0, 1.2, 1.6, "poster", show=.12)])
beat("The poster hit the floor.", M, {"me": [2.6, -1.6, 15]}, [F("me", "shock"), D("me", "look", "w2", turn=10, nod=20), F("me", "teary", "w3")], [S(0, "prop:zf", "medium", 0, "high"), S("w3", "me", "medium", -5)],
     props=[pr("wink_poster_flat", -.8, 0, .05, "poster", yaw=12, path=[[0, -.4, 0, 0, 5, 25], [.25, -1.1, 0, 10, 3.4, -20], [.5, -.5, 0, 6, 1.7, 20], ["w2", -.8, 0, 12, .05, 0]])], frames=[dict(name="zf", pos=[-.8, 0, 0], size=[3.4, 3.4, 3.2])],
     sfx=[["cloth", 0, .6], ["hit_soft", "w2", .7]])
beat("I yelled, \"Rocco, stop!\"", M, {"me": [2.8, 0, 35], "rocco": [-2.8, 0, -20]}, [F("me", "angry"), D("me", "pose", "w2", pose="both_arms_up", face="scream", keep=True), D("rocco", "hold", 0, item="phone", face="smug")],
     [S(0, ["me", "rocco"], "medium", 0), S("w2-0.05", "me", "close", -20, punch="w3")])
beat("So he deleted me.", M, {"me": [2.6, 0, 0], "rocco": [-6.0, 1, -40]}, [F("me", "terror"), D("me", "shock", "w2"), D("rocco", "hold", 0, item="phone", face="evil")],
     [S(0, "rocco", "medium", -5), S("w1", "prop:picture", "medium", 0, punch="w2"), S("w3", "me", "medium", 0)], props=[pr("del_finn", -1.8, -1.4, .2, "picture")], sfx=[["ui_toggle", "w2", 1.0]])
beat("Poof.", M, {"me": [2.6, 0, 0]}, [F("me", "terror"), D("me", "vanish", .12)], [S(0, "me", "medium", 0)], props=[pr("del_finn", -1.8, -1.4, .2, "picture")])
# ---- the basement
beat("I landed in the museum basement.", BA, {"me": [0, 1, 0]}, [D("me", "drop", "w1", height=12, face="pain"), D("me", "get_up", "w2"), F("me", "dizzy", "w2")], [S(0, {"x": 0, "y": 1}, "wide", 25, "high", kick="w1"), S("w3", "me", "medium", -12)])
beat("The sign said, \"Recently Deleted.", BA, {"me": [3.0, -1.5, 20]}, [F("me", "worried"), D("me", "look", .1, turn=25, nod=-10), PO("me", "hands_on_head", "w4", "shock")], [S(0, ["me", "prop:sign"], "medium", 0), S("w3", "prop:sign", "medium", 0)],
     props=[pr("deleted_sign", 0, -8.3, 4.2, "sign")], sfx=[["ui_glitch", .05, .6], ["ui_glitch", "w3", .5]])
beat("Thirty days left.\"", BA, {"me": [0, 0, 0]}, [F("me", "worried"), D("me", "look", .1, turn=0, nod=-8), F("me", "terror", "w2")], [S(0, "me", "medium", 0)], props=[pr("deleted_sign", 0, -8.3, 5.6, "sign")])
beat("Sunny was there.", BA, {"sunny": [0, 0, 0]}, [D("sunny", "wave", .05, face="worried")], [S(0, "sunny", "medium", 10)], props=[pr("deleted_sign", 0, -8.3, 5.6, "sign")])
beat("Mom was there.", BA, {"mom": [0, 0, 0]}, [D("mom", "wave", .05, face="joy")], [S(0, "mom", "medium", -10)], props=[pr("deleted_sign", 0, -8.3, 5.6, "sign")])
beat("And behind us, in the dark, something went...", BA, {"me": [0, 1.4, 0], "sunny": [3.4, .4, 5], "mom": [-3.4, .4, -5]},
     [F(p, "worried") for p in ("me", "sunny", "mom")] + [D("me", "look", "w1", turn=30), D("sunny", "look", "w2", turn=-30), D("mom", "look", "w2", turn=30)] + [F(p, "terror", "w5") for p in ("me", "sunny", "mom")],
     [S(0, ["me", "sunny", "mom"], "medium", 0), S("w5-0.05", ["me", "sunny", "mom", "prop:eyes"], "medium", 0, "high", amount=.3)], props=[pr("dark_eyes", 0, -5.5, 4.6, name="eyes")], sfx=[["rise", "w5", .5]])
beat("gobble.", BA, {}, [], [S(0, "prop:tk", "medium", 0, move="hold")], turkeys=[dict(id="t", at=[0, 2.6, 8], pecks=[.12])], frames=[dict(name="tk", pos=[0, 2.6, .2], size=[3.4, 2, 4.2])], props=[pr("dark_eyes", 0, -4, name="eyes")])
beat("That's when I realized.", BA, {"me": [0, 0, 0]}, [F("me", "sus"), D("me", "look", 0, turn=22), D("me", "look", "w3", turn=0, nod=-8), F("me", "shock", "w3")], [S(0, "me", "medium", 12), S("w3-0.1", "me", "close", 0, punch="w3")], signs=[sign("!", "w3", over="me", z=6.4)])
beat("Forty pictures.", M, {}, [], [S(0, "prop:turkey wall", "medium", 0, amount=.4)], props=[wall("turkey", "turkey wall")], sfx=[["ui_toggle", 0, .9], ["ui_toggle", .15, .8], ["ui_toggle", .3, .8]])
def flock(n, x0, y0, cols, gx, gy, yaw=0, **k):
    r = random.Random(7); out = []
    for i in range(n):
        out.append(dict(id="f%d" % i, at=[x0 + (i % cols - (cols - 1) / 2) * gx + r.uniform(-.5, .5) + (gx / 2 if i // cols % 2 else 0), y0 - (i // cols) * gy, yaw + r.uniform(-15, 15)], pecks=[round(r.uniform(.1, 1.2), 2)], scale=round(r.uniform(.8, 1.05), 2), **k))
    return out
beat("Forty turkeys.", BA, {}, [], [S(0, "prop:tks", "medium", 0, "high", amount=.3)], turkeys=flock(20, -.8, 3.5, 4, 3.4, 2.4), frames=[dict(name="tks", pos=[0, 0, 0], size=[8, 8, 4])])
beat("And on the wall, one giant button.", BA, {"me": [3.6, -1.5, 15]}, [F("me", "shock"), D("me", "look", .1, turn=20), D("me", "pose", "w4", pose="ta-da", face="grin")], [S(0, "me", "medium", 0), S("w3", ["me", "prop:button"], "medium", 0, "ground")],
     props=[pr("big_button", 0, -8.3, 1.2, "button")], sfx=[["rise", "w3", .5]])
beat("\"Recover all.\"", BA, {}, [], [S(0, "prop:button", "medium", 0, "ground", amount=.35)], props=[pr("big_button", 0, -8.3, 1.2, "button")], sfx=[["ding", .1, .8]])
beat("I looked at Sunny.", BA, {"me": [2.2, 0, 25], "sunny": [-2.2, 0, -25]}, [F("me", "smug"), D("me", "look", .1, turn=25), F("sunny", "sus")], [S(0, ["me", "sunny"], "medium", 0)])
beat("I winked.", BA, {"me": [0, 0, 0]}, [F("me", "smug"), F("me", "wink", "w1")], [S(0, "me", "close", 0, "ground", punch="w1", punch_amount=.2)], sfx=[["ding", "w1", .9]])
beat("Perfectly.", BA, {"me": [0, 0, 0]}, [F("me", "wink")], [S(0, "me", "xclose", 0, "ground")], sfx=[["sparkle", .05, .9]])
beat("Sixty-three tries, and I finally nailed it.", BA, {"me": [0, .8, 0], "sunny": [4.1, -.8, 15], "mom": [-4.1, -.8, -15]},
     [F("me", "wink"), PO("me", "hips", .05, "wink"), F("sunny", "joy"), F("mom", "teary"), D("sunny", "hop", "w3"), PO("mom", "both_arms_up", "w5", "joy"), D("sunny", "pose", "w5", pose="both_arms_up", face="joy"), D("mom", "hop", "w5")],
     [S(0, ["me", "sunny", "mom"], "medium", 0), S("w4", "me", "medium", 8)], signs=[sign("TRY #63", 0, over="me", z=6.7, color=GR)])
beat("Then I hit the button.", BA, {"me": [-1.6, -4.7, -90]}, [F("me", "grin"), D("me", "hop", "w2-0.15"), PO("me", {"rarm.raise": 92, "larm.raise": 25, "torso.roll": 8}, "w2-0.1", "scream")], [S(0, "me", "medium", 45, amount=.3), S("w2-0.2", ["me", "prop:button"], "medium", -28, kick="w2")],
     props=[pr("big_button", 0, -8.3, 0, "button")], sfx=[["punch", "w2", 1.0], ["ding", "w4", .8]])
# ---- the turkeys strike back
def burst(n, seed, dt, tail=None):
    r = random.Random(seed); tk, holes = [], []
    pts = [(-6.4, -1.5), (-3.4, -4), (3.2, -3.6), (6.4, -1.2), (-6.0, 3), (5.8, 3.4), (0, -5.2), (-9, -4), (9, -4)]
    for i in range(n):
        x, y = pts[i % len(pts)]; t = .04 + dt * i; top = r.uniform(4.5, 9)
        x2, y2 = x + r.uniform(-1.6, 1.6), y + r.uniform(-1.2, 1.2)
        tk.append(dict(id="b%d" % i, at=[x, y, r.uniform(-40, 40)], z=-6, z_keys=[[0, -6], [t, -6], [t + .38, top], [t + .85, 0.1]], walk=[[t + .1, x2, y2]], speed=3, scale=round(r.uniform(.8, 1.05), 2)))
    return tk, [pr("floor_hole", x, y, name="hole", show=.04 + dt * i) for i, (x, y) in enumerate(pts[:min(n, len(pts))])]
tk, ho = burst(6, 3, .06)
beat("Boom!", M, {"rocco": [0, .6, 0]}, [D("rocco", "hold", 0, item="phone", arm="down"), D("rocco", "shock", .05), F("rocco", "scream", .1)], [S(0, "rocco", "wide", 5, "ground", kick=.06)], turkeys=tk, props=ho, sfx=[["thud", .03, 1.0], ["metal_heavy", .05, .5], ["bodyfall", .1, 1.0]])
tk, ho = burst(18, 4, .11); 
for h in ho: h.pop("show")
beat("Forty turkeys came flying up through the floor.", M, {"rocco": [0, .6, 0]}, [D("rocco", "hold", 0, item="phone", arm="down"), F("rocco", "scream"), D("rocco", "look", "w1", turn=35), D("rocco", "look", "w3", turn=-35), PO("rocco", "hands_on_head", "w5", "terror")],
     [S(0, "rocco", "wide", -8, "high"), S("w3", "rocco", "wide", 14, "ground")], turkeys=tk, props=ho, sfx=[["whoosh", 0, .8], ["whoosh", "w3", .8], ["bodyfall", "w4", .6], ["ui_pop", "w5", .6]], not_shown={"flying": "the turkeys themselves fly up out of the holes"})
beat("Rocco screamed, dropped my phone,", M, {"rocco": [0, 0, 0]}, [D("rocco", "hold", 0, item="phone", until="w2", face="scream"), PO("rocco", "both_arms_up", "w2", "scream")], [S(0, "rocco", "close", 0, "ground", punch=.1), S("w2-0.05", "rocco", "medium", 10)],
     turkeys=flock(6, 0, -4, 3, 4.2, 2.6), sfx=[["wood_knock", "w4", .8]])
beat("and they chased him right out of town.", "school_front", {"rocco": [-9, .5, -90]}, [D("rocco", "scurry", 0, to=[34, .5], stop=False), F("rocco", "sob")], [S(0, "rocco", "medium", 42, follow=True), S("w3", "rocco", "wide", 50, follow=True)],
     turkeys=[dict(id="c%d" % i, at=[-14 - 2.9 * (i // 3) - (i % 3) * .6, -2.4 + 2.7 * (i % 3), -90], walk=[[0, 40, -2.4 + 2.7 * (i % 3)]], speed=14.7, scale=.95) for i in range(12)])
P5 = {"me": [0, 1.4, 0], "sunny": [3.4, -1.4, 10], "mom": [-3.4, -1.4, -10], "mayor": [6.6, 1.2, 15], "teacher": [-6.6, 1.2, -15]}
beat("Everybody cheered.", M, P5, [PO("me", "hips", .02, "grin")] + [PO(p, "both_arms_up", .02, "joy") for p in ("sunny", "mom", "mayor", "teacher")] + [D(p, "hop", w) for p, w in (("sunny", .1), ("mom", .3), ("mayor", .2), ("teacher", .4))], [S(0, list(P5), "medium", 0)], life=(0, 3), sfx=[["sparkle", 0, .8]])
beat("I was a hero.", M, {"me": [0, 0, 0]}, [PO("me", "flex_r", .05, "wink")], [S(0, "me", "medium", 8, "ground", punch="w3")], life=(0, 3), signs=[sign("HERO", "w3", over="me", z=6.7, color=GR)])
beat("For about four seconds.", M, {"me": [0, 0, 0]}, [PO("me", "hips", 0, "smug"), F("me", "sus", "w3")], [S(0, "me", "medium", -8)], life=(0, 3),
     signs=[sign("4", .02, over="me", z=6.7, hide=.4, sfx="ui_toggle"), sign("3", .4, over="me", z=6.7, hide=.75, sfx="ui_toggle"), sign("2", .75, over="me", z=6.7, hide=1.1, sfx="ui_toggle"), sign("1", 1.1, over="me", z=6.7, color=RED, sfx="ui_toggle")])
beat("Then the guide tapped the microphone.", M, {"guide": [0, 0, 0]}, [F("guide", "smug"), D("guide", "pose", "w3", pose={"rarm.swing": 78, "rarm.raise": -8}, face="smug", keep=True)], [S(0, "guide", "wide", 12), S("w3", "guide", "medium", -6, punch="w3+0.1")],
     props=[pr("microphone", 1.0, 2.0, 0), pr("curtain", 0, -8, 0)], sfx=[["wood_knock", "w3", .9], ["wood_knock", "w3+0.25", .9], ["ui_glitch", "w5", .4]])
beat("\"And now, the screenshots wing.\"", M, {"guide": [3.6, -2, 15]}, [F("guide", "talk"), D("guide", "pose", "w1", pose="ta-da", face="evil", keep=True)], [S(0, ["guide", "prop:curtain"], "medium", 0), S("w3-0.05", "prop:screens", "medium", 0, amount=.4)],
     props=[pr("curtain", 0, -7.8, 0, path=[[0, 0, -7.8, 0, 0], ["w3", 0, -7.8, 0, 0], ["w3+0.35", 0, -7.8, 0, 17]]), wall("screens", "screens")], sfx=[["whoosh", "w3", 1.0], ["thud", "w3+0.3", .7]], not_shown={"wing": "a museum wing: the curtain opens on a wall of screenshots"})
beat("The whole town went silent.", M, P5, [F(p, "blank") for p in P5] + [F("me", "terror")] + [D("sunny", "look", "w2", turn=-15), D("mayor", "look", "w3", turn=-15), F("teacher", "shock", "w2"), F("mom", "sus", "w4")], [S(0, ["sunny", "mayor", "me"], "medium", 0, move="hold"), S("w3", list(P5), "medium", 0)], life=(0, 2), props=[wall("screens", "screens")])
beat("Grandma pulled out popcorn.", M, {"grandma": [0, 0, 0]}, [F("grandma", "smug"), D("grandma", "hold", "w1", item="popcorn", face="grin")], [S(0, ["grandma", "prop:pop"], "medium", 8, punch="w1")], frames=[dict(name="pop", pos=[2.1, .6, 1], size=[2.4, 1, 4])], life=(0, 2), sfx=[["ui_pop", "w1", .9]])
beat("I looked at Sunny.", M, {"me": [2.4, 0, 20], "sunny": [-2.4, 0, -20]}, [F("me", "worried"), D("me", "look", .1, turn=25), F("sunny", "shock"), PO("sunny", "hands_on_face", "w3", "shock")], [S(0, ["me", "sunny"], "medium", 0)], props=[wall("screens", "screens")])
beat("I looked at my mom.", M, {"me": [-2.4, 0, -20], "mom": [2.4, 0, 20]}, [F("me", "terror"), D("me", "look", .1, turn=-25), F("mom", "angry"), PO("mom", "arms_crossed", .1, "furious")], [S(0, ["me", "mom"], "medium", 0)], props=[wall("screens", "screens")])
beat("And I deleted myself.", M, {"me": [0, 0, 0]}, [D("me", "hold", 0, item="phone", until="w3", face="wink_bad2"), F("me", "wink", "w2"), D("me", "vanish", "w3+0.15")], [S(0, "me", "medium", 0, amount=.35)], props=[wall("screens", "screens")], sfx=[["ui_toggle", "w3", 1.0]])

cast = dict(me="finn", mom="elena", sunny="sunny", rocco="rocco", mayor="mayor_plum", teacher="mr_pickett", grandma="nana_bea", guide="hank_rain", hazel="hazel", dash="dash", luna="luna", daisy="daisy", cody="cody")
p = os.path.join(R, "bounce", "clips", "camera_roll")
want = open(os.path.join(p, "script.txt")).read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
json.dump(dict(cast=cast, beats=B), open(os.path.join(p, "plan.json"), "w"), indent=1)
print(len(B), "beats")
