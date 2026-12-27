"""Writes the scene plan for "Don't Say LOCK IN" -> bounce/clips/lock_in/plan.json"""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = []
def D(who, do, at=0, **k):
    if do == "hold" and at == 0: k.setdefault("pre", True)
    return dict(who=who, do=do, at=at, **k)
def F(who, face, at=0): return D(who, "face", at, face=face)
def PO(who, pose, at=0.05, face=None, **k): return D(who, "pose", at, pose=pose, keep=True, **({"face": face} if face else {}), **k)
def S(at, on, size="medium", az=0, height="chest", **k): return dict(dict(at=at, on=on, size=size, height=height, az=az, world_az=True), **k)
def pr(prop, x=0, y=0, z=0, name=None, yaw=0, **k): return dict(prop=prop, name=name or prop, pos=[x, y, z], yaw=yaw, **k)
def fr(name, pos, size): return dict(name=name, pos=pos, size=size)
RED, GOLD, GRN, BLU = "#ef4444", "#facc15", "#22c55e", "#38bdf8"
def sign(text, show=0, over=None, pos=None, color=GOLD, sfx="ding", **k):
    d = dict(text=text, show=show, color=color, sfx=sfx, **k)
    if over: d["over"] = over
    if pos: d["pos"] = pos
    return d
def beat(text, set_, place, do, shots, life=(0, 0), **k): B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))
V, CL, BED = "vault", "classroom", "bedroom"
HX, OPEN = 4.4, 105
def door(y=-8.9, prop="vault_door", x=0, **k): return pr(prop, x - HX, y, 0, "lock", **k)
SHUT = door()
DESK = pr("study_desk", 0, 0, 0, "desk")
BOOK = lambda x=0, **k: pr("history_book", x, .2, 3.05, "book", **k)
PENC = pr("pencil_army", 0, .1, 3.05, "pencil_army")
SHAV = pr("shavings", 3.6, 1.0, 0, "shavings")
def seat(who, **k): return D(who, "sit", on=dict(x=0, y=-2.2, yaw=0, h=1.7), pre=True, **k)
def wall(sx, x0, x1=None, a="w2", b="w4+0.3"):
    x1 = x0 if x1 is None else x1
    return pr("steel_wall", sx * x0, 0, 0, "slab a" if sx < 0 else "slab b", yaw=90 * sx, path=[[0, sx * x0, 0, 90 * sx, 0, 0], [a, sx * x0, 0, 90 * sx, 0, 0], [b, sx * x1, 0, 90 * sx, 0, 0]])
def vault_drop(y, land, shut0, shut1, top=13):
    """The whole vault front falls out of the ceiling round somebody, then the door slams."""
    f = lambda x, yaws: [[0, x, y + (.1 if x else 0), yaws, top, 0], [land, x, y + (.1 if x else 0), yaws, 0, 0], [land + .07, x, y + (.1 if x else 0), yaws, .45, 0], [land + .15, x, y + (.1 if x else 0), yaws, 0, 0]]
    d = f(-HX, OPEN)
    d = [k for k in d if isinstance(shut0, str) or k[0] < shut0] + [[shut0, -HX, y + .1, OPEN, 0, 0], [shut1, -HX, y + .1, 0, 0, 0]]
    return [pr("vault_frame", 0, y, 0, "steel", path=f(0, 0)), pr("vault_door", -HX, y + .1, 0, "lock", path=d)]
def shut_front(y): return [pr("vault_frame", 0, y, 0, "vault"), door(y + .1)]
FRONT = lambda y: [fr("front", [0, y, 0], [11.5, 1, 10.5])]

# ---- the rule
beat("In this town, if you say \"lock in,\" they lock you in.", CL, {"kid": [0, -2.4, 0], "os": [4.7, 3.4, 30]},
     [PO("kid", "flex_r", 0, "smug", pre=True), F("kid", "shock", .3), D("kid", "shock", .32), F("kid", "worried", 1.0), PO("kid", "flex_r", "w5", "smug"), F("kid", "terror", "w8"), PO("kid", {"arms.swing": (92, 92), "arms.raise": (12, 12)}, "w8", "scream"),
      F("os", "shock"), D("os", "shock", .32), PO("os", "hands_on_head", "w8", "terror")],
     [S(0, "prop:front", "medium", 0, "chest", kick=.3, amount=.2), S("w4", "prop:hole", "medium", 0, "chest", punch="w6", amount=.3), S("w8-0.05", "prop:front", "medium", 0, "chest", kick="w11")],
     props=vault_drop(-1, .3, "w9", "w11"), frames=FRONT(-1) + [fr("hole", [0, -1.6, .2], [6, 1, 6.8])], sfx=[["whoosh", 0, 1.0], ["metal_heavy", .3, 1.0], ["thud", .3, 1.0], ["whoosh", "w9", .9], ["metal_heavy", "w11", 1.0], ["punch", "w11", .9]])
beat("Forever.", CL, {"os": [4.7, 3.4, 30]}, [F("os", "terror"), PO("os", "hands_on_head", 0, "terror", pre=True)], [S(0, "prop:front", "medium", 0, "chest", amount=.35)], props=shut_front(-1), frames=FRONT(-1),
     signs=[sign("FOREVER", .02, pos=[0, .9, 1.6], color=RED, sfx="thud")], sfx=[["metal", .1, .8]])
# ---- mayor
TAX = pr("tax_pile", 3.2, -1.4, 0, "taxes")
beat("The mayor said it about his taxes. In 2009.", V, {"mayor": [-2.2, .8, -10]},
     [F("mayor", "smug"), D("mayor", "point", "w4", xy=[3.2, .8], face="smug"), F("mayor", "worried", "w6"), D("mayor", "wear", "w7", item="white_beard"), PO("mayor", "shrug", "w7+0.1", "sad")],
     [S(0, ["mayor", "prop:taxes"], "medium", 0), S("w7-0.05", "mayor", "medium", -10, punch="w8")], props=[SHUT, TAX], signs=[sign("SINCE 2009", "w7", over="mayor", z=7.7, size=.55)], sfx=[["ui_pop", "w7", .8]])
SLIDE = lambda t0, t1, a, b: [[0, a[0], a[1], 0, .05, 0], [t0, a[0], a[1], 0, .05, 0], [t1, b[0], b[1], 200, .05, 0]]
beat("We slide him sandwiches.", V, {"mayor": [0, -2.0, -20]}, [D("mayor", "sit", on="floor", pre=True), D("mayor", "wear", 0, item="white_beard"), F("mayor", "sad"), D("mayor", "look", "w1", turn=30, nod=10), F("mayor", "joy", "w3"), PO("mayor", {"arms.swing": (165, 165), "arms.raise": (-30, -30)}, "w3", "joy")],
     [S(0, ["mayor", "prop:sandwich"], "medium", 0, punch="w3")], props=[SHUT, dict(TAX, pos=[-4.8, -5.0, 0]), pr("sandwich", 3.4, -1.0, .05, "sandwich", scale=1.5, path=SLIDE(.1, "w2+0.1", (5.5, -8.2), (3.4, -1.0)))], sfx=[["whoosh", .1, .8], ["plate", "w2+0.1", .7]], not_shown={"slide": "the sandwich slides across the floor"})
# ---- cousin
GYM = pr("gym_kit", 0, 0, 0, "gym_kit")
beat("My cousin said it about his abs.", V, {"cz": [0, 0, 0]}, [PO("cz", "flex_r", .05, "smug"), PO("cz", "flex_l", "w3", "grin"), PO("cz", {"arms.swing": (8, 8), "arms.raise": (14, 14), "arms.twist": (0, 0), "head.nod": 22, "head.turn": 0, "head.tilt": 0, "torso.twist": 0}, "w6", "worried")], [S(0, "cz", "medium", 8, "ground"), S("w4", "cz", "medium", -8, punch="w6")], props=[SHUT, GYM], signs=[sign("ABS: 0", "w6", over="cz", size=.75, color=RED, sfx="ui_error")], not_shown={"cousin": "he is the one on the mat"})
beat("He's still stretching.", V, {"cz": [0, 0, 0]}, [PO("cz", {"arms.swing": (172, 172), "arms.raise": (-6, -6), "torso.roll": 24}, 0, "pain", pre=True), PO("cz", {"arms.swing": (172, 172), "arms.raise": (-6, -6), "torso.roll": -24}, "w1", "pain"), PO("cz", {"arms.swing": (172, 172), "arms.raise": (-6, -6), "torso.roll": 24}, "w2+0.1", "dizzy")], [S(0, "cz", "medium", 0)], props=[SHUT, GYM], signs=[sign("2 YEARS LATER", .02, pos=[0, -.6, 7.9], size=.45)])
# ---- rule two
beat("But the door opens if you actually do the work.", V, {"os": [0, -2.2, 0]}, [seat("os"), D("os", "draw", .05, item="marker", until=2.85), F("os", "neutral"), F("os", "joy", "w3"), F("os", "happy", "w7")],
     [S(0, "prop:way out", "medium", 0, "chest", amount=.2, punch="w3"), S("w5", "os", "medium", 10, punch="w9")], frames=[fr("way out", [0, -8.5, 0], [9.6, 1, 8.4])],
     props=[DESK, door(prop="vault_door_green", path=[[0, -HX, -8.9, 0, 0, 0], ["w2+0.2", -HX, -8.9, 0, 0, 0], ["w4", -HX, -8.9, OPEN, 0, 0]])], signs=[sign("RULE 2", .03, pos=[0, -7.8, 9.0], hide="w5-0.05", size=.6)], sfx=[["ui_confirm", "w2", .7], ["metal", "w2+0.2", .9], ["sparkle", "w4", .8]])
beat("Nobody ever has.", "museum_basement", {}, [], [S(0, "prop:doors", "medium", 0, "chest", amount=.08)], frames=[fr("doors", [0, -4, 0], [11.4, 1, 6])],
     props=[p for x in (-1.8, 1.8) for p in (pr("vault_frame", x, -4, 0, "vault", scale=.26), pr("vault_door", x - HX * .26, -3.95, 0, "lock", scale=.26))],
     signs=[sign("1987", .05, pos=[-1.55, -3.2, 3.5], size=.27), sign("2009", "w1", pos=[1.75, -3.2, 3.5], size=.27)], sfx=[["metal", 0, .5]])
# ---- Finn
beat("I'm Finn.", BED, {"me": [0, 1.0, 0]}, [D("me", "wave", .02, face="happy")], [S(0, "me", "medium", 8)])
beat("My history exam was in three days.", BED, {"me": [-4.4, .6, -20]}, [D("me", "point", .1, xy=[2, 1], face="happy"), F("me", "worried", "w5"), PO("me", "hands_on_head", "w5", "worried")],
     [S(0, ["me", "prop:exam"], "medium", 0), S("w4", "prop:exam", "medium", 0, punch="w6")], props=[pr("exam_calendar", 1.4, -1.6, 0, "exam")])
beat("My best friend Maya came over.", BED, {"me": [-2.3, 1.0, -15], "maya": [1.6, -5.6, 0]}, [D("maya", "run", 0, to=[2.0, 1.2], stop=True), F("maya", "joy"), D("maya", "wave", "w4+0.15", face="joy"), F("me", "happy"), D("me", "hop", "w3")], [S(0, "maya", "medium", -10, follow=True), S("w3", ["me", "maya"], "medium", 0)])
beat("\"Okay. Time to lock in.\"", BED, {"me": [0, 1.0, 0]}, [PO("me", "hips", 0, "smug", pre=True), F("me", "talk"), PO("me", "flex_r", "w1", "smug"), PO("me", {"arms.swing": (80, 80), "arms.raise": (-22, -22)}, "w3", "grin")], [S(0, "me", "medium", -8), S("w1+0.1", "me", "medium", 12, "ground", punch="w3")])
beat("\"Finn, no!\"", BED, {"me": [-2.6, .8, -15], "maya": [2.4, .8, 20]}, [F("me", "smug"), F("maya", "terror"), D("maya", "shock", .05), PO("maya", {"arms.swing": (92, 92), "arms.raise": (6, 6)}, "w1", "scream"), F("me", "sus", "w1")], [S(0, ["me", "maya"], "medium", 0), S("w1-0.05", "maya", "close", 8, amount=.6)])
beat("Slam.", BED, {"me": [-1.95, -1.2, 0], "maya": [1.95, -1.2, 0]}, [F("me", "shock"), F("maya", "scream"), PO("maya", "hands_on_head", 0, "scream", pre=True)], [S(0, "prop:front", "medium", 0, kick=.36, amount=.15)], props=vault_drop(.4, .12, .2, .38, top=9), frames=FRONT(.4), sfx=[["metal_heavy", .1, 1.0], ["whoosh", .15, .9], ["metal_heavy", .36, 1.0], ["punch", .36, 1.0]])
# ---- inside
beat("A giant vault door.", V, {"me": [-3.7, -5.0, -35], "maya": [3.7, -5.0, 35]}, [F("me", "shock"), F("maya", "shock"), D("me", "look", .1, turn=-25, nod=-14), D("maya", "look", .1, turn=25, nod=-14)], [S(0, "prop:big door", "medium", 0, "ground", amount=.12, punch="w1")], props=[SHUT], frames=[fr("big door", [0, -7, 0], [13, 3, 8.6])], sfx=[["metal", "w1", .8]])
beat("One desk. One book. And Maya.", V, {"me": [-4.6, -.4, -20], "maya": [4.6, -.6, 22]}, [F("me", "sus"), PO("maya", "arms_crossed", 0, "furious", pre=True), F("maya", "furious")], [S(0, "prop:deskbox", "medium", 10), S("w2-0.05", "prop:book", "medium", -8), S("w4-0.05", "maya", "medium", 8, punch="w5")], props=[SHUT, DESK, BOOK(show="w2-0.05")], frames=[fr("deskbox", [0, 0, 0], [8.4, 3, 6])], sfx=[["thud", 0, .7], ["thud", "w2", .7], ["ui_error", "w5", .7]])
GD = [D("guard", "wear", 0, item="guard_cap")]
beat("\"Twelve pages,\" said the guard.", V, {"guard": [0, .8, 5]}, GD + [D("guard", "hold", 0, item="clipboard"), F("guard", "talk"), D("guard", "nod", "w2"), F("guard", "smug", "w3")], [S(0, "guard", "medium", 10, "ground", punch="w1"), S("w3-0.05", "guard", "close", 18)], props=[SHUT], signs=[sign("12 PAGES", "w0", pos=[0, .4, 8.4], size=.7, hide="w3-0.05")])
beat("\"Or you live here.\"", V, {"guard": [3.4, .4, 20]}, GD + [D("guard", "point", .05, xy=[-2, 1.6], face="evil")], [S(0, ["guard", "prop:home"], "medium", 0, kick="w2")], props=[SHUT, pr("home_sign", -2.6, -.4, 0, "home", path=[[0, -2.6, -.4, 0, 10, 0], ["w1", -2.6, -.4, 0, 10, 0], ["w2", -2.6, -.4, 0, 0, 0], ["w2+0.08", -2.6, -.4, 0, .4, 4], ["w2+0.18", -2.6, -.4, 0, 0, 0]])], sfx=[["thud", "w2", 1.0]])
# ---- day one
MX = [["w6", 0, .1, 0, 3.05, 0], ["w6+0.15", 2.6, .3, 40, 4.2, 0], ["w6+0.35", 7.5, .8, 120, 3.0, 0], ["w6+0.5", 11, 1.0, 160, .2, 0]]
beat("Easy. But first, I had to clean my desk.", V, {"me": [-4.0, .4, -30]}, [F("me", "smug"), PO("me", "hips", .02, "smug"), D("me", "hold", "w1", item="sponge", face="happy"), PO("me", {"rarm.swing": 70, "rarm.raise": -20}, "w3", "happy"), PO("me", {"rarm.swing": 62, "rarm.raise": 22}, "w5", "happy"), PO("me", {"rarm.swing": 74, "rarm.raise": -26}, "w6", "grin"), PO("me", {"rarm.swing": 60, "rarm.raise": 14}, "w7", "joy")],
     [S(0, "me", "medium", 10), S("w1", ["me", "prop:desk"], "medium", 0), S("w6-0.1", ["me", "prop:desk"], "medium", 8, "shoulder", punch="w8")], props=[SHUT, DESK, pr("desk_mess", 0, .1, 3.05, "mess", path=[[0, 0, .1, 0, 3.05, 0]] + MX)], sfx=[["whoosh", "w6", 1.0], ["plate", "w6+0.4", .8], ["sparkle", "w8", .9]])
beat("Then I sharpened every pencil I own.", V, {"me": [0, -2.2, 0], "maya": [-4.8, -1.6, -25]}, [seat("me"), D("me", "loop", 0, kind="scrub", until="w3-0.1"), F("me", "happy"), F("me", "joy", "w4"), PO("me", {"arms.swing": (60, 60), "arms.raise": (34, 34), "arms.twist": (0, 0)}, "w3-0.05", "joy"), PO("maya", "arms_crossed", 0, "sus", pre=True), F("maya", "blank", "w3")], [S(0, ["me", "maya"], "medium", 0), S("w3-0.05", "prop:army", "medium", -6, "shoulder", punch="w4", amount=.1)], frames=[fr("army", [0, 0, 2.6], [6.6, 2, 5])], props=[SHUT, DESK, PENC, SHAV], sfx=[["ui_scratch", 0, .8], ["ui_scratch", .5, .8], ["ui_scratch", 1.0, .8], ["ding", "w4", .5]])
beat("Day one. Zero pages.", V, {"me": [0, -2.2, 0], "maya": [4.8, -1.4, 25]}, [seat("me"), F("me", "smug"), PO("me", {"arms.swing": (20, 20), "arms.raise": (48, 48), "head.tilt": 8}, .05, "smug"), F("maya", "sus"), PO("maya", "facepalm", "w3", "pain")], [S(0, "me", "medium", 8, "shoulder"), S("w2-0.05", ["me", "maya"], "medium", 0, punch="w3")], props=[SHUT, DESK, PENC], signs=[sign("DAY 1", .02, pos=[0, -2.6, 7.2], size=.55, hide="w2-0.05"), sign("0 / 12 PAGES", "w2", pos=[1.8, -2.4, 7.6], size=.5, color=RED, sfx="ui_error")])
# ---- day two
PLAN = pr("study_plan", 1.6, -2.2, 0, "study_plan")
beat("Day two. I made a study plan.", V, {"me": [-4.4, .4, -20]}, [D("me", "hold", 0, item="marker", face="grin"), F("me", "grin"), D("me", "hop", "w3"), D("me", "point", "w5", xy=[1.6, .8], face="joy")], [S(0, "me", "medium", 6), S("w2-0.05", ["me", "prop:study_plan"], "medium", 0, punch="w6")], props=[SHUT, PLAN], signs=[sign("DAY 2", .02, over="me", z=7.5, size=.65, hide="w2-0.05")])
beat("It had eleven colors. It took nine hours.", V, {"me": [-4.4, .6, -15]}, [F("me", "joy"), F("me", "dizzy", "w4"), PO("me", {"torso.roll": 8, "head.tilt": 16, "arms.raise": (6, 6)}, "w4", "dizzy"), PO("me", "both_arms_up", "w7", "grin")], [S(0, "prop:study_plan", "medium", 0, "chest", amount=.35), S("w4-0.05", "me", "medium", 8, punch="w7")], props=[SHUT, PLAN], signs=[sign("9 HOURS", "w6", over="me", z=7.4, size=.55)], sfx=[["ding", "w2", .6], ["sparkle", "w3", .7]])
beat("Maya read it. \"This is just snacks.\"", V, {"maya": [-4.4, .6, -20], "me": [5.8, 1.4, 25]}, [F("maya", "sus"), D("maya", "look", .1, turn=25, nod=-6), D("maya", "look", "w3", turn=0), F("maya", "blank", "w3"), PO("maya", "shrug", "w5", "blank"), D("me", "eat", "w4", item="cookie"), F("me", "happy")], [S(0, ["maya", "prop:study_plan"], "medium", 0), S("w3-0.05", "maya", "medium", 8, amount=.3), S("w6-0.02", "me", "medium", -8, punch="w6+0.2")], props=[SHUT, PLAN], sfx=[["wood_knock", "w6+0.1", .7]])
# ---- the old man
CELL = pr("cell_wall", 0, -2.0, 0, "cell")
WIN = [fr("window", [0, -2, 1.2], [5.6, 1, 6.0])]
WALT = [D("walt", "wear", 0, item="giant_beard")]
beat("Then somebody knocked on the wall.", V, {"me": [-4.7, 1.0, -8], "maya": [4.7, 1.0, 8]}, [F("me", "happy"), F("maya", "sus"), D("me", "shock", "w2"), D("maya", "shock", "w2+0.05"), D("me", "look", "w3", turn=30), D("maya", "look", "w3", turn=-30), F("me", "terror", "w4"), F("maya", "terror", "w4")], [S(0, ["me", "maya"], "medium", 0, punch="w2"), S("w4-0.05", "prop:window", "medium", 0, amount=.5)], props=[CELL, SHUT], frames=WIN, signs=[sign("KNOCK", "w2", pos=[0, -1.2, 8.2], size=.6, sfx="ui_pop")], sfx=[["metal", "w2", 1.0], ["metal", "w2+0.18", 1.0], ["metal", "w2+0.36", 1.0]])
beat("An old man with a giant beard.", V, {"walt": [0, -3.4, 0]}, WALT + [D("walt", "zmove", .05, **{"from": -5.5, "to": 0, "dur": .3}), F("walt", "joy"), D("walt", "look", "w2", turn=14), D("walt", "look", "w4", turn=-10), F("walt", "happy", "w4")], [S(0, "prop:window", "medium", 0, "chest", punch=.3), S("w4-0.05", "prop:window", "medium", 14, "chest", amount=.4, punch="w6")], props=[CELL, SHUT], frames=WIN, sfx=[["boing", .2, .6]])
beat("\"I came in for a spelling test. I was nine.\"", V, {"walt": [0, -3.4, 0], "me": [-8.6, 1.4, -5], "maya": [-5.0, 1.4, 5]}, WALT + [F("walt", "talk"), D("walt", "nod", "w5"), F("walt", "sad", "w7"), D("walt", "look", "w8", nod=12), F("walt", "teary", "w9"), F("me", "terror"), F("maya", "terror"), PO("maya", "hands_on_head", 0, "terror", pre=True)], [S(0, "prop:window", "medium", -10, "chest"), S("w6", "prop:window", "medium", 6, amount=.45), S("w9+0.22", ["me", "maya"], "medium", 0, punch="w9+0.25")], props=[CELL, SHUT], frames=WIN, sfx=[["ui_question", "w9+0.2", .6]])
# ---- day three
beat("Day three. Ten minutes left.", V, {"me": [0, -2.2, 0]}, [seat("me"), F("me", "worried"), PO("me", "hands_on_head", "w2", "terror")], [S(0, "me", "medium", -8, "shoulder"), S("w2-0.05", "prop:clk", "medium", 0, punch="w2+0.1", amount=.15)], frames=[fr("clk", [7, 0, 0], [8.4, 2, 6])], props=[SHUT, DESK, PENC, pr("timer_10", 7.0, 0, 0, "clock")], signs=[sign("DAY 3", .02, pos=[0, -2.6, 7.2], size=.55, color=RED, hide="w2-0.05")], sfx=[["wood_knock", "w2", .9], ["wood_knock", "w2+0.33", .9], ["wood_knock", "w2+0.66", .9]])
beat("The walls started closing in.", V, {"me": [-1.9, .6, -5], "maya": [1.9, .6, 5]}, [F("me", "worried"), F("maya", "worried"), D("me", "look", "w1", turn=-35), D("maya", "look", "w1", turn=35), PO("me", {"larm.raise": 86}, "w3", "scream"), PO("maya", {"rarm.raise": 86}, "w3", "scream")], [S(0, "prop:room", "medium", 0, "chest", kick="w3+0.2", amount=.05)], props=[SHUT, wall(-1, 7.6, 4.9, "w0+0.1", "w3+0.2"), wall(1, 7.6, 4.9, "w0+0.1", "w3+0.2")], frames=[fr("room", [0, 0, 0], [11.5, 3, 9])], sfx=[["metal_heavy", "w0+0.1", 1.0], ["metal", "w2", .8], ["thud", "w3+0.2", .9]])
CL2 = [SHUT, wall(-1, 4.9), wall(1, 4.9)]
beat("So I panicked.", V, {"me": [0, 1.6, 0]}, [D("me", "shock", "w1"), PO("me", "hands_on_head", "w2", "scream"), F("me", "terror"), D("me", "look", .05, turn=20), D("me", "look", "w1", turn=-20)], [S(0, "me", "medium", 0, amount=.5, punch="w2")], props=CL2)
UP = lambda s, r: {"arms.swing": (172, 172), "rarm.raise": r, "larm.raise": -r, "head.nod": -16}
beat("I cleaned the ceiling.", V, {"me": [0, 0, 0], "maya": [-3.0, 1.8, -10]}, [D("me", "zmove", 0, **{"from": 3.05, "to": 3.05, "dur": .01}), D("me", "hold", 0, item="sponge", arm="down"), PO("me", UP(0, -14), 0, "grin", pre=True), PO("me", UP(0, 18), "w1", "grin"), PO("me", UP(0, -16), "w1+0.25", "grin"), PO("me", UP(0, 16), "w3", "joy"), F("me", "grin"), F("maya", "shock"), D("maya", "look", .1, turn=15, nod=-18), PO("maya", "facepalm", "w3+0.2", "pain")], [S(0, "prop:tall", "medium", 0, "chest", amount=.15, punch="w3")], props=CL2 + [DESK, pr("ceiling_shine", 0, .8, 10.3, "ceiling")], frames=[fr("tall", [0, 0, 0], [7, 3, 10.6])], sfx=[["ui_scratch", .1, .7], ["ui_scratch", .5, .7], ["sparkle", "w3", .9]])
beat("\"Finn!\" yelled Maya. \"Just open the book!\"", V, {"maya": [2.9, .6, 20]}, [PO("maya", {"arms.raise": (26, 26), "torso.pitch": 8}, .02, "scream"), F("maya", "furious", "w1"), D("maya", "point", "w3", xy=[-1.4, 1.6], face="scream")], [S(0, "maya", "medium", 8, "chest", kick=.06), S("w3-0.05", ["maya", "prop:book"], "medium", 0, punch="w6")], props=CL2 + [pr("study_desk", -1.7, 0, 0, "desk"), BOOK(-1.7)])
beat("So I opened it.", V, {"me": [0, -2.2, 0]}, [seat("me"), D("me", "hold", "w2", item="book_hand", face="worried"), F("me", "worried"), D("me", "look", "w2+0.1", nod=14)], [S(0, "me", "medium", 0, "shoulder", punch="w2")], props=CL2 + [DESK, BOOK(1.9, hide="w2", scale=.7)], sfx=[["cloth", "w2", 1.0]])
PG = lambda n, **k: pr("book_page_%d" % n, 0, .4, .3, "page %d" % n, **k)
beat("Page one. Page six. Page twelve.", V, {"me": [0, -1.6, 0]}, [D("me", "zmove", 0, **{"from": 4.7, "to": 4.7, "dur": .01}), F("me", "worried"), D("me", "look", 0, nod=16), F("me", "sus", "w2"), F("me", "joy", "w4"), D("me", "look", "w5", nod=0)], [S(0, "prop:spread", "medium", -8), S("w2-0.03", "prop:spread", "medium", 8), S("w4-0.03", "prop:spread", "medium", 0, punch="w5")], frames=[fr("spread", [0, 0, 0], [9.8, 2, 10.4])], props=[SHUT, PG(1, hide="w2-0.03"), PG(6, show="w2-0.03", hide="w4-0.03"), PG(12, show="w4-0.03")], sfx=[["cloth", 0, 1.0], ["cloth", "w2", 1.0], ["cloth", "w4", 1.0], ["ding", "w5", .8]])
beat("Click.", V, {}, [], [S(0, "prop:lamp", "medium", 0, "shoulder", punch=.12, amount=.4)], frames=[fr("lamp", [0, -8.0, 3.2], [5, 1, 5.0])], props=[door(hide=.1), door(prop="vault_door_green", show=.1)], sfx=[["ui_toggle", .08, 1.0], ["metal", .1, 1.0], ["ding", .2, .6]])
beat("The door swung open.", V, {"me": [5.6, 1.6, 5], "maya": [10.2, .6, 5]}, [F("me", "shock"), F("maya", "shock"), PO("me", "both_arms_up", "w3", "joy"), PO("maya", "both_arms_up", "w3+0.05", "joy"), D("me", "hop", "w3+0.1"), D("maya", "hop", "w3+0.15")], [S(0, "prop:way out", "medium", 0, "chest", amount=.25), S("w3-0.05", ["me", "maya"], "medium", -26)], frames=[fr("way out", [0, -8.5, 0], [9.6, 1, 8.4])], props=[door(prop="vault_door_green", path=[[0, -HX, -8.9, 0, 0, 0], [.1, -HX, -8.9, 0, 0, 0], ["w2+0.3", -HX, -8.9, OPEN, 0, 0]])], sfx=[["metal", .1, 1.0], ["whoosh", .2, .8], ["sparkle", "w3", 1.0]])
OPENED = door(prop="vault_door_green", yaw=OPEN)
beat("Three days in there. And it took four minutes.", V, {"me": [-3.6, .6, -12]}, [F("me", "blank"), PO("me", "shrug", "w1", "blank"), F("me", "sus", "w4"), PO("me", "facepalm", "w7+0.2", "pain")], [S(0, "me", "medium", 6), S("w4", ["me", "prop:clock"], "medium", 0, punch="w7", amount=.08)], props=[OPENED, pr("timer_4", 2.2, -.8, 0, "clock")], signs=[sign("3 DAYS", "w0", over="me", z=8.0, size=.7, hide="w4-0.02"), sign("12 PAGES", "w5", pos=[1.7, -.6, 6.0], size=.5, color=GRN)], sfx=[["ding", "w7", .8]])
# ---- school again
beat("We ran to school.", "school_front", {"me": [-9, 1.6, -90], "maya": [-12.6, .8, -90]}, [D("me", "run", 0, to=[5, 1.6]), D("maya", "run", 0, to=[1.4, .8]), F("me", "joy"), F("maya", "joy")], [S(0, "me", "wide", -30, follow=True, amount=.05)], life=(3, 2))
beat("I got an A plus.", CL, {"me": [3.6, 1.0, 10], "maya": [-3.6, 1.0, -10]}, [F("me", "happy"), F("maya", "happy"), PO("me", "both_arms_up", "w3", "joy"), PO("maya", "both_arms_up", "w3", "joy"), D("me", "hop", "w3+0.1"), D("maya", "hop", "w3+0.15")], [S(0, ["me", "prop:grade", "maya"], "medium", 0, punch="w3")], props=[pr("a_plus", 0, -1.6, .6, "grade", path=[[0, 0, -1.6, 0, 12, 0], [.1, 0, -1.6, 0, 12, 0], ["w3", 0, -1.6, 0, .3, 0], ["w3+0.1", 0, -1.6, 0, .9, 5], ["w3+0.2", 0, -1.6, 0, .6, 0]])], sfx=[["sparkle", "w3", 1.0], ["thud", "w3", .8]])
beat("\"Well done,\" said Mrs. Crump.", CL, {"crump": [2.3, .8, 12], "me": [-3.2, 1.0, -12]}, [D("crump", "clap", .05, until="w3", face="happy"), F("me", "grin"), PO("me", "hips", .05, "smug"), D("crump", "nod", "w3+0.2")], [S(0, ["crump", "me"], "medium", 0), S("w3-0.05", "crump", "medium", 6)])
beat("\"Math is tomorrow.\"", CL, {"crump": [0, .8, 0]}, [F("crump", "happy"), D("crump", "look", .1, nod=6), F("crump", "evil", "w2"), PO("crump", "hips", "w1", "evil")], [S(0, "crump", "medium", 0, "chest", punch="w2")], signs=[sign("MATH: TOMORROW", "w0", pos=[0, -2, 7.7], size=.4, color=RED, sfx="ui_error")])
beat("\"Don't worry,\" I said. \"This time, I'll really lock...\"", CL, {"me": [-1.8, 1.2, -6], "maya": [3.1, .2, 14]}, [F("me", "happy"), PO("me", {"rarm.raise": 60}, .05, "happy"), PO("me", "hips", "w4", "smug"), F("maya", "happy"), F("maya", "sus", "w4"), F("maya", "terror", "w7"), D("maya", "shock", "w7"), F("me", "grin", "w7"), PO("me", "flex_r", "w7", "grin")], [S(0, "me", "medium", 8), S("w4-0.05", ["me", "maya"], "medium", 0), S("w7-0.05", "me", "medium", -8, "ground", punch="w8")], sfx=[["rise", "w7", .6]])
beat("Maya covered my mouth.", CL, {"me": [.6, 1.0, 0], "maya": [-2.15, 2.05, 0]}, [F("me", "shock"), PO("maya", {"rarm.raise": 100, "head.turn": 12}, .1, "terror"), F("maya", "terror"), F("me", "blank", "w3")], [S(0, "prop:pair", "medium", 0, "shoulder", punch="w1", amount=.4)], frames=[fr("pair", [-.8, 1.4, .6], [6.0, 2, 5.6])], contacts=[["me", "maya", 0, "end"]], sfx=[["punch_light", .2, .9]], not_shown={"mouth": "her hand is on it"})
beat("Mrs. Crump laughed. \"What? Lock in?\"", CL, {"crump": [0, .8, 0], "me": [-9.4, 2.4, -5], "maya": [-5.9, 2.4, 5]}, [F("crump", "joy"), D("crump", "nod", .2), D("crump", "nod", "w2"), PO("crump", "shrug", "w3", "happy"), F("crump", "talk", "w4"), F("me", "terror"), F("maya", "terror"), PO("me", "hands_on_head", 0, "terror", pre=True), PO("maya", "hands_on_face", 0, "terror", pre=True)], [S(0, "crump", "medium", 8), S("w3-0.05", "crump", "close", -6, amount=.4), S("w5+0.12", ["me", "maya"], "medium", 0, punch="w5+0.15")])
beat("Slam.", CL, {"crump": [0, -2.4, 0], "me": [4.7, 3.4, 30]}, [F("crump", "shock"), PO("crump", "both_arms_up", .1, "scream"), F("me", "shock"), PO("me", "hands_on_head", 0, "shock", pre=True)], [S(0, "prop:front", "medium", 0, kick=.4, amount=.15)], props=vault_drop(-1, .12, .24, .42, top=9), frames=FRONT(-1), sfx=[["metal_heavy", .1, 1.0], ["whoosh", .2, .9], ["metal_heavy", .4, 1.0], ["punch", .4, 1.0]])
beat("We slide her sandwiches.", CL, {"me": [2.4, .6, -35], "maya": [-2.1, 1.2, -5]}, [F("me", "blank"), PO("me", {"torso.pitch": 26, "rarm.swing": 60, "head.nod": -8}, .02, "blank"), PO("maya", "shrug", "w2", "blank"), F("maya", "blank")], [S(0, "prop:end", "medium", 0, "chest", amount=.05), S("w2-0.03", ["me", "prop:sandwich"], "medium", 0, amount=.1)], props=shut_front(-2.2) + [pr("sandwich", 4.4, 1.4, .05, "sandwich", scale=1.3, path=SLIDE("w1", "w3", (4.0, 2.0), (5.5, -1.9)))], frames=[fr("end", [1.5, 0, 0], [13, 2, 9.4])], signs=[sign("SINCE TODAY", .1, pos=[2.4, -1.2, 8.2], size=.5)], not_shown={"slide": "the sandwich slides into the slot"}, sfx=[["whoosh", "w1", .8], ["plate", "w3", .8]])

cast = dict(me="finn", maya="sunny", crump="mrs_crump", kid="blaze", os="oscar", mayor="mayor_plum", cz="toby", guard="principal_stone", walt="old_walt")
p = os.path.join(R, "bounce", "clips", "lock_in")
want = open(os.path.join(p, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
for q in (os.path.join(p, "plan.json"), os.path.join(R, "scripts", "lock_in_plan.json")):
    json.dump(dict(title="Don't Say LOCK IN", cast=cast, beats=B), open(q, "w"), indent=1)
print(len(B), "beats")
