"""Writes the scene plan for "Never Skip DEREK" -> bounce/clips/like_and_subscribe/plan.json"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = []
def D(who, do, at=0, **k): return dict(who=who, do=do, at=at, **k)
def F(who, face, at=0): return D(who, "face", at, face=face)
def PO(who, pose, at=0.05, face=None, **k): return D(who, "pose", at, pose=pose, keep=True, **({"face": face} if face else {}), **k)
def P0(who, pose, face=None): return PO(who, pose, 0, face, pre=True)
def S(at, on, size="medium", az=0, height="chest", **k): return dict(dict(at=at, on=on, size=size, height=height, az=az, world_az=True), **k)
def pr(prop, x=0, y=0, z=0, name=None, yaw=0, **k): return dict(prop=prop, name=name or prop, pos=[x, y, z], yaw=yaw, **k)
def fr(name, pos, size): return dict(name=name, pos=pos, size=size)
RED, GOLD, GRN, BLU, ORG = "#ef4444", "#facc15", "#22c55e", "#38bdf8", "#f97316"
def sign(text, show=0, over=None, pos=None, color=GOLD, sfx="ding", **k):
    d = dict(text=text, show=show, color=color, sfx=sfx, **k)
    if over: d["over"] = over
    if pos: d["pos"] = pos
    return d
sys.path[:0] = [os.path.join(R, "bounce", d) for d in ("core", "moves")]
import act, anim
def seat_fix(do):
    """People who sit keep their legs: named poses only move their arms and head."""
    sitting = {d["who"] for d in do if d["do"] == "sit"}
    out = []
    for d in do:
        if d["do"] == "pose" and d["who"] in sitting and isinstance(d["pose"], str):
            q = dict({"arms.swing": (0, 0), "arms.raise": (0, 0), "arms.twist": (0, 0), "head.nod": 0, "head.tilt": 0, "head.turn": 0}, **act.POSES[d["pose"]])
            d = dict(d, pose={a: v for a, v in anim._expand(q).items() if not a.startswith(("torso", "lleg", "rleg"))})
        out.append(d)
    return out
def beat(text, set_, place, do, shots, life=(0, 0), **k):
    do = seat_fix(do)
    B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))
def wear(who, item, at=0, **k): return D(who, "wear", at, item=item, **k)
def sitat(who, x, y, h, yaw=0): return D(who, "sit", on=dict(x=x, y=y, yaw=yaw, h=h), pre=True)
def look(who, turn=0, at=.05, nod=0): return D(who, "look", at, turn=turn, nod=nod)

ST, LIV, BED, KIT, BATH, VR, BP = "street", "living_room", "bedroom", "kitchen", "bathroom", "vince_room", "baseplate"
DAY, RN, RD = dict(look="day"), dict(look="room_night"), dict(look="room")
UP2 = {"arms.swing": (165, 165), "arms.raise": (14, 14)}
CARRY = {"arms.swing": (84, 84), "arms.raise": (0, 0)}
HX = dict(a=-13, b=0, c=13)
houses = lambda: [pr("house_%s_dark" % c, HX[c], -15, 0, "home" + c) for c in "abc"]
CAMPOSE = {"arms.swing": (128, 100), "arms.twist": (10, 24)}
def cam(who="cam", at=0, **k): return [wear(who, "video_camera_face", at, **k), P0(who, CAMPOSE)]
def leafkick(y=-10, x=-2.1, t=0.0, prop="mail_leaf", fall=-9.0):
    """The front door, kicked in at t: it falls flat toward the camera."""
    return pr(prop, x, y, 0, "door", path=[[0, x, y, 0, 0, 0], [t, x, y, 0, 0, 0], [t + .22, x, y + .8, 0, .1, -90], [t + .3, x, y + .9, 0, .3, -84], [t + .38, x, y + .9, 0, .1, -90]])
def drop(prop, x, y, z, at, name=None, h=9, yaw=0, **k):
    """Falls in from above and bounces; lands at `at` (seconds)."""
    a0 = max(0, at - .22)
    return pr(prop, x, y, z, name, yaw, path=[[0, x, y, yaw, z + h, 0], [a0, x, y, yaw, z + h, 0], [at, x, y, yaw, z, 0], [at + .09, x, y, yaw, z + .45, 0], [at + .18, x, y, yaw, z, 0]], **k)
def box(name, x, y, z, w, h): return fr(name, [x, y, z], [w, 2, h])
COUCH = lambda y=-3.4: pr("couch", 0, y, 0)
CH = 1.55
TABLE = [pr("kitchen_table", 0, -1.4, 0, "table")]
def atable(who="me", x=0): return sitat(who, x, -3.9, CH)

# ---------------------------------------------------------------- the rule
beat("In this town, if you don't like and subscribe,", LIV, {"me": [-3.4, .4, 20], "derek": [0, -12.4, 0]},
     [F("me", "shock"), D("me", "hold", 0, item="phone"), look("me", -40, .1), D("me", "shock", .12), F("me", "scream", "w3"), P0("derek", UP2), F("derek", "joy"), D("derek", "run", 0, to=[1.9, -1.0], stop=True), PO("derek", UP2, "w5", "joy")],
     [S(0, "prop:burst", "medium", 0, kick=.12, amount=.3), S("w5", "prop:push", "medium", 0, amount=.25, kick="w6")],
     frames=[box("burst", -1.0, -3, 0, 8.6, 8.0), box("push", -.6, -1, 0, 10.4, 11.6)],
     props=[leafkick(t=.0), pr("like_button", 2.9, -.6, 8.0, "like", show="w6", path=[["w6", 2.9, -.6, 0, 11, 0], ["w6+0.16", 2.9, -.6, 0, 7.5, 0], ["w6+0.26", 2.9, -.6, 0, 7.9, 0]]),
            pr("sub_button", -1.6, -.6, 9.6, "subscribe", show="w8-0.1", path=[["w8-0.1", -1.6, -.6, 0, 13, 0], ["w8+0.08", -1.6, -.6, 0, 9.5, 0], ["w8+0.2", -1.6, -.6, 0, 9.8, 0]])],
     sfx=[["punch", 0, 1.0], ["thud", .2, 1.0], ["ui_pop", "w6", .9], ["ding", "w8", .9]], **RN)
beat("the YouTuber moves in.", LIV, {"derek": [5.4, -1.6, 90], "me": [-3.0, .2, -25]},
     [D("derek", "walk", 0, to=[1.4, -1.6], stop=True), D("derek", "turn", "w2", yaw=-5), D("derek", "hold", 0, item="teddy"), F("derek", "joy"), F("me", "terror"), look("me", -30, 0)],
     [S(0, "prop:rm", "medium", 0, amount=.2, kick="w2")], frames=[box("rm", -.4, -2, 0, 11.4, 9.4)],
     props=[drop("moving_box", -5.4, -4.2, 0, .3, "box1"), drop("moving_box", -5.2, -4.2, 2.6, .6, "box2", yaw=14), drop("ring_light", 5.0, -4.6, 0, .9, "light"), pr("suitcase", 2.0, -4.6, 0, "bag")], sfx=[["thud", .3, .9], ["thud", .6, .9], ["metal", .9, .9]], **RN)
beat("Forever.", LIV, {"derek": [1.5, -2.9, 0], "me": [-3.2, -2.9, 0]}, [sitat("derek", 1.5, -2.9, 1.7), sitat("me", -3.2, -2.9, 1.7), F("derek", "grin"), PO("derek", {"arms.raise": (88, 88), "arms.swing": (0, 0)}, .05, "joy"), F("me", "blank"), look("me", -20, .25), F("me", "teary", .3)],
     [S(0, "prop:sofa", "medium", 0, amount=.5, punch=.25)], frames=[box("sofa", -.5, -2.6, 0, 9.0, 7.6)], props=[COUCH(-3.2), pr("ring_light", 5.4, -5.0, 0, "light")], sfx=[["boing", .05, .8]], **RN)
# ---------------------------------------------------------------- the mayor
def swipe(prop, x, y, z, t, name): return pr(prop, x, y, z, name, path=[[0, x, y, 0, z, 0], [t, x, y, 0, z, 0], [str(t) + "+0.3", x, y, 0, z + 14, 0]])
beat("The mayor skipped one fishing video.", LIV, {"mayor": [3.0, -1.6, -25]}, [F("mayor", "blank"), PO("mayor", {"rarm.swing": 78, "rarm.raise": -4}, 0, "blank", pre=True), PO("mayor", {"rarm.swing": 140, "rarm.raise": -4}, "w2", "smug")],
     [S(0, "prop:both", "medium", 0, amount=.2, punch="w2")], frames=[box("both", -.2, -1.6, 0, 10.6, 9.4)], props=[pr("phone_fish", -2.6, -2.2, .2, "fishing video", path=[[0, -2.6, -2.2, 0, .2, 0], ["w4", -2.6, -2.2, 0, .2, 0], ["w4+0.1", -2.6, -2.2, 0, -.3, 0], ["w4+0.4", -2.6, -2.2, 0, 13, 0]])], sfx=[["whoosh", "w4+0.1", 1.0]], **RD)
beat("Now a man fishes in his bathtub.", BATH, {"mayor": [1.6, .4, 0], "fisher": [-3.8, -1.2, -28]},
     [sitat("mayor", 1.9, .1, 1.15), F("mayor", "blank"), F("mayor", "sad", "w4"), look("mayor", 25, "w3"), D("fisher", "hold", 0, item="fishing_rod"), F("fisher", "happy"), PO("fisher", {"rarm.swing": 62}, 0, "happy", pre=True), PO("fisher", {"rarm.swing": 118}, "w3", "joy")],
     [S(0, "prop:tubs", "medium", 0, amount=.2, punch="w3")], frames=[box("tubs", -.6, 0, 0, 11.6, 8.8)],
     props=[pr("bathtub", 1.6, .4, 0), pr("fish_line", -1.4, 1.0, 1.6, "fish", path=[[0, -1.1, .6, 0, .6, 0], ["w3", -1.1, .6, 0, .6, 0], ["w3+0.2", -1.1, .6, 30, 4.4, 0], ["w4", -1.1, .6, -20, 3.9, 0], ["w6", -1.1, .6, 20, 4.2, 0]]), pr("rubber_duck", 3.9, 1.9, 2.75, "duck", scale=.8)], sfx=[["ui_drop", "w3", 1.0], ["cloth", "w3", .8]], **RD, not_shown={"fishing": "he has a rod"})
# ---------------------------------------------------------------- rule two
beat("And one more rule.", ST, {"me": [0, 0, 0]}, [F("me", "talk"), PO("me", {"rarm.swing": 165, "rarm.raise": -4}, .05, "smug")], [S(0, "me", "medium", 8, punch="w3")], props=houses(), signs=[sign("RULE 2", "w1", over="me", z=8.1, size=.6)], **DAY)
EV = {"mom": [-3.6, .2, -6], "nana": [3.6, .2, 6], "toby": [0, 1.0, 0], "blaze": [-6.0, -3.0, -10], "mayor": [6.0, -3.0, 10], "luna": [-2.0, -3.2, 0], "vince": [2.1, -3.2, 0]}
beat("It counts for everybody.", ST, EV, [F(w, "worried") for w in EV] + [D(w, "hold", 0, item="phone") for w in EV] + [PO(w, {"rarm.swing": 88, "rarm.raise": -12}, 0, "worried", pre=True) for w in EV] + [PO(w, {"rarm.swing": 120, "rarm.raise": -12}, "w3", "happy") for w in EV],
     [S(0, "prop:crowd", "medium", 0, "chest", amount=.3, punch="w3")], frames=[box("crowd", 0, 0, 0, 13.0, 9.6)], props=houses() + [pr("sub_button", 0, -1.0, 7.6, "subscribe")], sfx=[["ding", "w3", 1.0], ["ui_pop", "w3+0.1", .8]], **DAY)
beat("Even YouTubers.", ST, {"derek": [0, 0, 0]}, [wear("derek", "shades"), F("derek", "smug"), P0("derek", "arms_crossed", "smug"), look("derek", 18, "w1")], [S(0, "derek", "medium", -8, "chest", amount=.5, punch="w1")], props=houses() + [pr("ring_light", 3.6, -2.4, 0, "light")], sfx=[["rise", 0, .6], ["thud", "w1", .8]], **DAY)
# ---------------------------------------------------------------- Finn and Derek
beat("I'm Finn.", KIT, {"me": [0, -1.0, 0]}, [D("me", "wave", .02, face="happy"), F("me", "happy")], [S(0, "me", "medium", 6, "shoulder", punch="w1")], **RD)
PH = pr("phone_stand", 1.9, -1.0, 3.05, "phone", yaw=0)
beat("I was watching Derek.", KIT, {"me": [0, -3.9, 0]}, [atable(), F("me", "grin"), D("me", "hold", 0, item="phone"), PO("me", {"rarm.swing": 96, "rarm.raise": -14}, 0, "grin", pre=True)], [S(0, "prop:eatbox", "medium", 0, amount=.5, punch="w3")], frames=[box("eatbox", 0, -2, 1.6, 7.0, 6.0)], props=TABLE + [pr("cereal_bowl", -1.5, -1.2, 3.05)], **RN)
SCR = lambda *a: [pr("video_screen", 0, 0, 0, "screen", scale=.72), *a]
SB = [box("scr", 0, 0, .2, 7.6, 9.2)]
DV = {"derek": [0, -1.5, 0]}
beat("He has nine million subscribers.", LIV, DV, [F("derek", "grin"), PO("derek", UP2, .05, "joy")], [S(0, "prop:scr", "medium", 0, amount=.25, punch="w2")], frames=SB, props=SCR(), signs=[sign("9,000,000", "w2", pos=[0, .6, 8.5], size=.62, color=GOLD)], sfx=[["ui_confirm", "w2", 1.0], ["sparkle", "w3", .7]])
beat("And one volume.", LIV, DV, [F("derek", "scream"), PO("derek", UP2, 0, "scream"), D("derek", "hop", .05), D("derek", "hop", "w2")], [S(0, "prop:scr", "medium", 0, "chest", amount=.9, kick="w2")], frames=SB, props=SCR(), signs=[sign("MAX", "w2", pos=[0, .6, 8.5], size=.7, color=RED)], sfx=[["ui_glitch", 0, .9], ["ui_error", "w2", .9]])
beat("\"SMASH that like button!\"", LIV, {"derek": [1.2, -1.5, -10]}, [F("derek", "scream"), PO("derek", {"rarm.swing": 170}, 0, "scream", pre=True), PO("derek", {"rarm.swing": 62, "torso.pitch": 14}, .1, "scream"), PO("derek", {"rarm.swing": 165}, "w1", "joy"), PO("derek", {"rarm.swing": 62, "torso.pitch": 16}, "w2", "scream"), D("derek", "hop", "w3")],
     [S(0, "prop:scr", "medium", 0, amount=.5, kick=.14), S("w2", "prop:hit", "medium", 0, kick="w2+0.05", amount=.3)], frames=SB + [box("hit", .2, -1, 1.0, 6.0, 5.8)], props=SCR(pr("like_button", -.9, .6, 1.6, "like button", path=[[0, -.9, .6, 0, 1.6, 0], [.14, -.9, .6, 0, 1.1, 0], [.3, -.9, .6, 0, 1.6, 0], ["w2", -.9, .6, 0, 1.6, 0], ["w2+0.06", -.9, .6, 0, 1.0, 0], ["w2+0.25", -.9, .6, 0, 1.7, 0]])), sfx=[["punch", .12, 1.0], ["punch", "w2", 1.0]])
beat("I was eating cereal.", KIT, {"me": [0, -3.9, 0]}, [atable(), F("me", "happy"), D("me", "eat", 0, item="spoon")], [S(0, "prop:eatbox", "medium", 0, amount=.4)], frames=[box("eatbox", 0, -2, 1.6, 7.0, 6.0)], props=TABLE + [pr("cereal_bowl", -.9, -1.0, 3.05), PH], sfx=[["ui_scratch", "w2", .8], ["ui_scratch", "w3", .8]], **RN)
beat("So I skipped it.", KIT, {"me": [0, -3.9, 0]}, [atable(), F("me", "blank"), D("me", "point", "w1", xy=[1.9, -.8], face="blank"), F("me", "smug", "w3")], [S(0, "prop:eatbox", "medium", 0, amount=.5, punch="w2")], frames=[box("eatbox", .4, -2, 1.6, 7.0, 6.0)], props=TABLE + [pr("cereal_bowl", -1.6, -1.0, 3.05), PH], signs=[sign("SKIP >>", "w2", pos=[1.7, -.8, 6.2], size=.5, color=RED, sfx="ui_pop")], sfx=[["whoosh", "w2", .8]], **RN)
beat("One time.", KIT, {"me": [0, -3.9, 0]}, [atable(), F("me", "smug"), PO("me", "shrug", .08, "smug")], [S(0, "me", "medium", 0, "shoulder", amount=.6, punch="w1")], props=TABLE + [pr("cereal_bowl", -1.6, -1.0, 3.05)], **RN)
KL = lambda ts: pr("door_leaf", 4.0, -9.9, 0, "door", scale=1.2, path=[[0, 4.0, -9.9, 0, 0, 0]] + [q for t in ts for q in ([t, 4.0, -9.9, 0, 0, 0], [t + .05, 4.0, -9.7, 0, 0, -3], [t + .12, 4.0, -9.9, 0, 0, 0])])
KP = {"me": [1.0, -4.6, -20]}
beat("Knock.", KIT, KP, [F("me", "sus"), D("me", "hold", 0, item="spoon"), look("me", -45, .08), F("me", "shock", .15)], [S(0, "prop:kd", "medium", 0, amount=.2, kick=.05)], frames=[box("kd", 3.6, -7, 0, 9.4, 8.8)], props=[KL([.05, .25])], sfx=[["wood_knock", .05, 1.0], ["wood_knock", .25, 1.0]], **RN)
beat("Knock.", KIT, {}, [], [S(0, "prop:dd", "medium", 0, amount=.7, kick=.05)], frames=[box("dd", 6.1, -9, 0, 6.4, 8.4)], props=[KL([.05, .22, .4])], sfx=[["wood_knock", .05, 1.0], ["wood_knock", .22, 1.0], ["metal_heavy", .4, .8]], **RN)
# ---------------------------------------------------------------- he is here
beat("\"WHAT IS UP, GUYS!", KIT, {"derek": [6.1, -11.6, 0]}, [P0("derek", UP2), F("derek", "scream"), D("derek", "hop", "w1"), D("derek", "walk", "w2", to=[6.1, -7.6], stop=True), F("derek", "joy", "w3"), PO("derek", UP2, "w3", "joy")],
     [S(0, "prop:dd", "medium", 0, amount=.5, kick=.06)], frames=[box("dd", 6.1, -8, 0, 7.0, 8.8)], props=[pr("door_leaf", 4.0, -9.9, 0, "door", scale=1.2, path=[[0, 4.0, -9.9, 0, 0, 0], [.14, 4.0, -9.9, 105, 0, 0], [.22, 4.0, -9.9, 96, 0, 0], [.3, 4.0, -9.9, 102, 0, 0]])], sfx=[["punch", 0, 1.0], ["thud", .12, 1.0]], **RN)
beat("Welcome back to Finn's kitchen!\"", KIT, {"derek": [1.9, -.8, -4], "me": [-2.6, -3.4, -12]}, [F("derek", "joy"), D("derek", "point", "w3", xy=[-2.4, 2.5], face="joy"), PO("derek", {"arms.raise": (80, 80), "arms.swing": (10, 10)}, 0, "joy", pre=True), D("me", "hold", 0, item="spoon"), F("me", "blank"), F("me", "worried", "w3"), look("me", -25, "w3")],
     [S(0, "prop:vlog", "medium", 0, amount=.3, punch="w3")], frames=[box("vlog", -.4, -1, 0, 10.8, 8.8)], props=[pr("ring_light", 5.6, -3.4, 0, "light"), pr("cereal_bowl", -5.4, -3.4, 0, "bowl")], **RN)
FR = pr("fridge_open", 0, -4.6, 0, "fridge")
beat("His cameraman was already in our fridge.", KIT, {"cam": [0, -6.2, 0, 0]}, cam() + [F("cam", "blank"), D("cam", "look", "w3", turn=14), D("cam", "look", "w5", turn=-10)], [S(0, "prop:fbox", "medium", 0, amount=.5, kick="w6")], frames=[box("fbox", -.3, -4.4, .2, 7.6, 8.4)], props=[FR, pr("snow_puff", 0, 30, -20, "x")] if 0 else [FR], sfx=[["cloth", 0, .6], ["boing", "w6", .7]], **RN, not_shown={"camera": "on his shoulder"})
MB = [fr("mombed", [-5.2, -2.0, 0], [11.6, 4, 9.2])]
MOMB = dict(mom=[-8.4, -3.0, 0])
beat("\"Today, we're waking up his mom!", BED, {"mom": [-8.4, -3.0, 0], "derek": [-2.6, .2, 25], "cam": [1.9, -2.6, 50]}, [D("mom", "sleep", 0, on="bed", pre=True), F("derek", "talk"), PO("derek", SHH_ := {"rarm.swing": 103, "rarm.twist": 36}, 0, "grin", pre=True), D("derek", "point", "w2", xy=[-8, -1], face="joy")] + cam(),
     [S(0, "prop:mombed", "medium", -12, "high", amount=.05), S("w4-0.05", "prop:momz", "medium", -12, "high", amount=.4)], frames=[fr("mombed", [-3.6, -1.6, 0], [13.0, 4, 8.0]), fr("momz", [-7.6, -3.0, .6], [7.4, 4, 5.6])], props=[pr("ring_light", .9, -5.4, 0, "light")], **RN, not_shown={"bedroom": "x"})
beat("At 3 AM!\"", BED, {"derek": [0, .2, 0]}, [F("derek", "scream"), PO("derek", UP2, 0, "scream"), D("derek", "hop", "w1")], [S(0, "derek", "medium", 0, "chest", amount=.7, kick="w1")], props=[pr("ring_light", 3.4, -3.0, 0, "light")], signs=[sign("3:00 AM", 0, pos=[0, -.6, 7.8], size=.62, color=RED)], sfx=[["ui_error", "w1", .8]], **RN)
beat("\"Derek, no.\"", BED, {"me": [0, 0, 0]}, [F("me", "blank"), look("me", 0, "w1", 6)], [S(0, "me", "close", 0, amount=.5)], **RN)
beat("It went wrong.", LIV, {"derek": [5.6, -1.0, 90], "mom": [12.4, -1.0, 90]}, [F("derek", "scream"), P0("derek", UP2), D("derek", "run", 0, to=[-9, -1.0], stop=False), F("mom", "furious"), D("mom", "hold", 0, item="slipper"), D("mom", "run", 0, to=[-3, -1.0], stop=False), PO("mom", {"rarm.swing": 160}, 0, "furious", pre=True)],
     [S(0, "prop:chase", "medium", 0, amount=.15)], frames=[box("chase", .8, -1, 0, 13.0, 8.6)], sfx=[["whoosh", 0, 1.0]], **RN)
beat("She had a slipper.", LIV, {"mom": [3.4, -1.6, 70], "derek": [-3.0, -1.6, -20]}, [F("mom", "furious"), PO("mom", {"rarm.swing": 168, "torso.pitch": -8}, 0, "furious", pre=True), PO("mom", {"rarm.swing": 70, "torso.pitch": 14}, "w2", "furious"), wear("mom", "shades", 99) if 0 else F("mom", "furious", "w1"), D("mom", "hold", 0, item="slipper", until="w2", arm="down"), F("derek", "terror"), F("derek", "pain", "w3"), D("derek", "fall_back", "w3")],
     [S(0, "mom", "medium", 28, "shoulder", amount=.3), S("w2-0.02", "prop:hitb", "medium", 0, kick="w3+0.05", amount=.15)], frames=[box("hitb", .2, -1.4, 0, 13.4, 8.2)],
     props=[pr("slipper", 2.4, -.8, 5.0, "slipper", show="w2", path=[["w2", 2.0, -.8, 90, 5.4, 0], ["w3", -2.2, -.7, 90, 4.9, 400], ["w3+0.2", -1.0, .4, 60, 6.0, 620], ["w3+0.45", -.2, 1.0, 40, .2, 720]])], sfx=[["whoosh", "w2", 1.0], ["punch", "w3", 1.0]], **RN)
# ---------------------------------------------------------------- day two
beat("Day two.", BATH, {"me": [-1.0, -2.6, -12]}, [F("me", "sad"), D("me", "hold", 0, item="toothbrush"), look("me", 10, "w1")], [S(0, "me", "medium", 0, "shoulder", amount=.3)], signs=[sign("DAY 2", 0, over="me", z=8.0, size=.7)], **RD)
beat("A giant red arrow started following me.", LIV, {"me": [6.6, -1.2, 90]}, [F("me", "sus"), D("me", "walk", 0, to=[-6.5, -1.2], stop=False), look("me", 20, "w3", -20), F("me", "worried", "w4"), F("me", "terror", "w6")], [S(0, "me", "wide", 42, "chest", follow=True, amount=.02), S("w4", "prop:walkbox", "medium", 0, amount=.05)], frames=[box("walkbox", -2.6, -1, 0, 10.0, 11.0)], props=[pr("red_arrow_down", 6.6, -1.2, 9.2, "arrow", scale=.95, **{"with": ["me", 0, 0, 8.6]})], sfx=[["ui_question", "w1", .9], ["rise", "w4", .6]], **RD)
beat("I was just brushing my teeth.", BATH, {"me": [1.0, -2.0, 0]}, [D("me", "hold", 0, item="toothbrush"), D("me", "loop", 0, kind="scrub"), F("me", "blank"), F("me", "shock", "w4"), look("me", -35, "w4")], [S(0, "prop:thumb", "medium", 0, amount=.3, punch="w4")], frames=[box("thumb", -1.2, -1.6, .8, 11.4, 7.4)],
     props=[pr("red_arrow_right", -4.2, -1.8, 4.6, "arrow", scale=.85, path=[[0, -9.5, -1.8, 0, 4.6, 0], ["w1", -9.5, -1.8, 0, 4.6, 0], ["w2", -3.6, -1.8, 0, 4.6, 0], ["w3", -4.1, -1.8, 0, 4.6, 0], ["w4", -3.6, -1.8, 0, 4.6, 0], ["w5", -4.1, -1.8, 0, 4.6, 0], ["w5+0.3", -3.6, -1.8, 0, 4.6, 0]])], sfx=[["whoosh", "w1", .9], ["ui_scratch", 0, .8], ["ui_scratch", "w3", .8], ["thud", "w4", .8]], **RD)
# ---------------------------------------------------------------- day five
RC = pr("rocking_chair", 0, -3.0, 0, "chair", scale=1.1)
NS = sitat("nana", 0, -3.0, 1.6)
beat("Day five.", LIV, {"nana": [0, -3.0, 0]}, [NS, F("nana", "happy"), D("nana", "wave", .1, face="joy")], [S(0, "prop:nanab", "medium", 0, amount=.3)], frames=[box("nanab", 0, -2.6, .6, 7.4, 8.2)], props=[RC], signs=[sign("DAY 5", 0, pos=[0, -2.4, 7.6], size=.7)], **RD)
CANS = [(-3.8, -3.6, 0), (3.8, -3.6, 0), (-3.7, -3.6, 2.6), (3.9, -3.6, 2.6), (-3.8, -3.5, 5.2)]
beat("Grandma got a sponsor.", LIV, {"nana": [0, -3.0, 0]}, [NS, F("nana", "shock"), F("nana", "joy", "w3"), PO("nana", {"arms.swing": (150, 150), "arms.raise": (14, 14)}, "w3", "joy")], [S(0, "prop:spon", "medium", 0, amount=.2, kick="w3")], frames=[box("spon", 0, -2.8, 0, 10.6, 10.4)],
     props=[RC] + [drop("soup_can", x, y, z, .15 + .2 * i, "soup%d" % i, h=11) for i, (x, y, z) in enumerate(CANS)] + [pr("soup_banner", 0, -3.2, 8.0, "sponsor", show="w3-0.1", path=[["w3-0.1", 0, -3.2, 0, 12, 0], ["w3+0.06", 0, -3.2, 0, 7.7, 0], ["w3+0.18", 0, -3.2, 0, 8.0, 0]])], sfx=[["metal", .15 + .2 * i, .8] for i in range(5)] + [["ding", "w3", .9]], **RD)
SP = [pr("soup_can", x, y, z, "soup%d" % i) for i, (x, y, z) in enumerate(CANS)] + [RC, pr("soup_banner", 0, -3.2, 8.0, "sponsor")]
beat("\"This nap is brought to you by soup.\"", LIV, {"nana": [0, -3.0, 0]}, [NS, F("nana", "talk"), D("nana", "hold", 0, item="soup_hand"), F("nana", "happy", "w4"), F("nana", "sleep", "w7+0.25"), look("nana", 0, "w7+0.25", 22)], [S(0, "prop:spon", "medium", 0, amount=.7, punch="w7")], frames=[box("spon", 0, -2.8, 0, 10.4, 10.2)], props=SP, sfx=[["sparkle", "w7", .8]], signs=[sign("Z Z Z", "w7+0.25", pos=[-1.9, -2.2, 6.7], size=.4, color=BLU, sfx="ui_pop")], **RD)
# ---------------------------------------------------------------- day nine
BD = {"me": [0, -3.9, 0], "mom": [-4.7, -3.6, -14], "nana": [4.7, -3.6, 14]}
CAKE = pr("small_cake", 0, -.7, 3.05, "cake", scale=.72)
hats = [wear(w, "party_hat") for w in BD]
beat("Day nine was my birthday.", KIT, BD, hats + [atable(), F("me", "joy"), PO("me", {"arms.swing": (150, 150), "arms.raise": (12, 12)}, "w4", "joy"), F("mom", "joy"), F("nana", "joy"), D("mom", "clap", "w2"), D("nana", "clap", "w2")], [S(0, "prop:bday", "medium", 0, amount=.3, punch="w4")], frames=[box("bday", 0, -2, 0, 12.0, 9.6)], props=TABLE + [CAKE, pr("confetti", 0, -3.4, 3, "confetti", path=[[0, 0, -3.4, 0, 9, 0], ["w4+0.5", 0, -3.4, 40, .5, 0]])], signs=[sign("DAY 9", 0, pos=[0, -3.0, 8.6], size=.7)], sfx=[["sparkle", "w4", .9]], **RD)
beat("I leaned in to blow out the candles.", KIT, BD, hats + [atable(), F("me", "happy"), PO("me", {"torso.pitch": 10, "head.nod": 4}, "w1", "happy"), PO("me", {"torso.pitch": 20, "head.nod": -4}, "w4", "talk"), F("mom", "love"), F("nana", "love")], [S(0, "prop:cakeb", "medium", 0, amount=.7)], frames=[box("cakeb", 0, -2, 1.8, 7.6, 6.2)], props=TABLE + [CAKE], sfx=[["rise", "w1", .8]], **RD)
beat("\"Part two tomorrow!\"", KIT, dict(BD, derek=[3.5, 1.0, 20]), hats + [atable(), F("me", "shock"), F("me", "sob", "w2"), F("mom", "shock"), F("nana", "shock"), F("derek", "joy"), PO("derek", UP2, 0, "scream")], [S(0, "prop:p2", "medium", 0, amount=.2, kick=.14)], frames=[box("p2", -.1, -1, 0, 11.6, 10.0)], props=TABLE + [CAKE, pr("part_two", -1.9, .9, 1.0, "part two", scale=.8, path=[[0, -1.9, .9, 0, 10, 0], [.14, -1.9, .9, 0, .2, 0], [.24, -1.9, .9, 0, .6, 0], [.32, -1.9, .9, 0, .2, 0]])], sfx=[["thud", .14, 1.0], ["ui_error", .2, .9]], **RD)
# ---------------------------------------------------------------- too late
beat("\"Okay! I'll subscribe! Look!\"", LIV, {"me": [0, -1.0, 0]}, [F("me", "scream"), D("me", "hold", 0, item="phone"), PO("me", {"rarm.swing": 110, "rarm.raise": -6}, 0, "scream", pre=True), D("me", "hop", "w2"), PO("me", {"rarm.swing": 168, "rarm.raise": 8}, "w3", "joy")], [S(0, "prop:subb", "medium", 0, amount=.4, kick="w2+0.1")], frames=[box("subb", 0, -1, 0, 7.6, 10.4)],
     props=[pr("sub_button", 0, -1.2, 7.9, "subscribe", hide="w2+0.1"), pr("sub_done", 0, -1.2, 7.9, "subscribed", show="w2+0.1")], sfx=[["ui_confirm", "w2+0.1", 1.0], ["ding", "w3", .8]], **RN)
DM = {"derek": [2.2, -1.2, -18], "me": [-2.6, -1.2, 12]}
beat("\"Too late, bro.", LIV, DM, [F("derek", "smug"), PO("derek", {"head.tilt": 8, "rarm.swing": 30}, 0, "smug", pre=True), D("derek", "look", .1, turn=-18), D("derek", "look", "w1", turn=18), F("me", "worried"), look("me", 30, 0), D("me", "hold", 0, item="phone")], [S(0, "prop:duo", "medium", 0, amount=.5)], frames=[box("duo", -.2, -1, .6, 9.6, 7.4)], props=[pr("ring_light", 5.6, -4.6, 0, "light")], **RN)
beat("You're content now.\"", LIV, {"me": [0, -1.6, 0]}, [F("me", "terror"), D("me", "shock", "w1"), PO("me", "hands_on_face", "w1", "shock"), F("me", "terror", "w2")], [S(0, "prop:thumb3", "medium", 0, amount=.6, kick="w1")], frames=[box("thumb3", 0, -1.4, .2, 11.0, 10.6)],
     props=[pr("red_arrow", 5.0, -1.5, 3.4, "arrow l", scale=.7, path=[[0, 11, -1.5, 0, 3.4, 0], [.15, 11, -1.5, 0, 3.4, 0], [.35, 4.5, -1.5, 0, 3.4, 0], [.45, 4.9, -1.5, 0, 3.4, 0]]), pr("red_arrow_right", -5.0, -1.5, 3.4, "arrow r", scale=.7, path=[[0, -11, -1.5, 0, 3.4, 0], [.35, -11, -1.5, 0, 3.4, 0], [.55, -4.5, -1.5, 0, 3.4, 0], [.65, -4.9, -1.5, 0, 3.4, 0]]), pr("red_arrow_down", 0, -1.6, 8.6, "arrow d", scale=.7, path=[[0, 0, -1.6, 0, 15, 0], [.55, 0, -1.6, 0, 15, 0], [.75, 0, -1.6, 0, 7.9, 0], [.85, 0, -1.6, 0, 8.4, 0]])], sfx=[["whoosh", .2, .9], ["whoosh", .4, .9], ["thud", .75, 1.0]], **RN)
# ---------------------------------------------------------------- that night
NB = [fr("night", [-6.6, -2.8, 1.0], [9.4, 4, 8.0])]
ARB = pr("arrow_bed", -7.6, -.9, 4.5, "red arrow", yaw=-40, scale=.78)
SEATB = sitat("me", -5.7, -3.4, 2.5, -40)
beat("That night, the red arrow slept next to me.", BED, {"me": [-5.8, -5.2, -40]}, [sitat("me", -5.8, -5.2, 2.5, -40), F("me", "sleep"), F("me", "blank", .3), look("me", 22, "w5"), F("me", "worried", "w5")], [S(0, "prop:night", "medium", -40, "shoulder", amount=.2)], frames=NB, props=[ARB], signs=[sign("Z Z Z", "w4", pos=[-7.0, .2, 7.8], size=.42, color=BLU, sfx="ui_pop")], **RN)
beat("And that's when I realized.", BED, {"me": [-5.7, -3.4, -40]}, [SEATB, F("me", "sus"), F("me", "shock", "w4"), PO("me", {"rarm.swing": 165, "rarm.raise": -4}, "w4", "shock")], [S(0, "me", "medium", -40, "shoulder", amount=.5, punch="w4")], signs=[sign("!", "w4", over="me", z=8.9, size=.9, color=RED)], **RN)
beat("Even YouTubers.", BED, {"me": [-5.7, -3.4, -40]}, [SEATB, F("me", "smug"), F("me", "evil", "w1"), PO("me", {"arms.swing": (70, 70), "arms.twist": (38, 38)}, .05, "evil")], [S(0, "me", "close", -40, amount=.9, punch="w1")], sfx=[["rise", 0, .9]], **RN)
# ---------------------------------------------------------------- the toast video
beat("So I made one video.", KIT, {"me": [0, -3.9, 0]}, [atable(), F("me", "grin"), D("me", "hold", 0, item="phone"), PO("me", {"rarm.swing": 82, "rarm.raise": -14}, 0, "grin", pre=True)], [S(0, "prop:eatbox", "medium", 0, amount=.4, punch="w2")], frames=[box("eatbox", 0, -2, 1.4, 7.6, 6.8)], props=TABLE + [pr("toast_plate", -1.9, -.8, 3.05, "toast", scale=.8)], sfx=[["ui_toggle", "w2", 1.0]], **RD)
beat("It was four seconds long.", KIT, {"me": [3.2, -2.0, -14]}, [F("me", "joy"), D("me", "point", "w1", xy=[-1.6, .4], face="joy")], [S(0, "prop:ph", "medium", 0, amount=.25, punch="w2")], frames=[box("ph", -.2, -2, 0, 12.0, 9.6)], props=[pr("phone_toast", -2.4, -2.6, .1, "video")], sfx=[["ding", "w2", .9]], **RD)
beat("\"This is my toast.", LIV, {"me": [0, -1.5, 0]}, [F("me", "blank"), D("me", "hold", 0, item="toast_plate"), F("me", "talk", "w1"), F("me", "blank", "w3+0.2")], [S(0, "prop:scr", "medium", 0, amount=.3)], frames=SB, props=SCR(), signs=[sign("MY TOAST", 0, pos=[0, .6, 8.5], size=.55, color="#ffffff", sfx="ui_pop")])
beat("Please subscribe.\"", LIV, {"me": [0, -1.5, 0]}, [F("me", "blank"), D("me", "hold", 0, item="toast_plate"), F("me", "grin", "w1")], [S(0, "prop:scr", "medium", 0, amount=.5, punch="w1")], frames=SB, props=SCR(pr("sub_button", 0, .7, 7.8, "subscribe", show="w1")), sfx=[["ui_pop", "w1", .9]])
DS = {"derek": [2.6, -2.9, 0]}
DSIT = [sitat("derek", 2.6, -2.9, 1.7), D("derek", "hold", 0, item="phone"), PO("derek", {"rarm.swing": 84, "rarm.raise": -12}, 0, "blank", pre=True)]
beat("Derek watched it.", LIV, DS, DSIT + [F("derek", "blank"), look("derek", 24, "w1"), F("derek", "sus", "w1")], [S(0, "prop:wat", "medium", 0, amount=.3)], frames=[box("wat", -.6, -2.6, 0, 13.4, 9.6)], props=[pr("couch", 2.2, -3.2, 0), pr("phone_toast", -2.9, -2.0, .2, "toast video")], **RD)
beat("\"Mid.\"", LIV, DS, [sitat("derek", 2.6, -2.9, 1.7), F("derek", "smug"), PO("derek", {"head.tilt": 8}, 0, "smug")], [S(0, "derek", "close", 0, amount=.8, punch=.1)], props=[pr("couch", 2.2, -3.2, 0)], **RD)
beat("And he scrolled.", LIV, DS, DSIT + [PO("derek", {"rarm.swing": 130}, "w2", "smug"), F("derek", "grin", "w2+0.3")], [S(0, "prop:wat", "medium", 0, amount=.2, punch="w2")], frames=[box("wat", -.6, -2.6, 0, 13.4, 9.6)], props=[pr("couch", 2.2, -3.2, 0), pr("phone_toast", -2.9, -2.0, .2, "toast video", path=[[0, -2.9, -2.0, 0, .2, 0], ["w2", -2.9, -2.0, 0, .2, 0], ["w2+0.3", -2.9, -2.0, 0, 14, 0]]), pr("phone_next", -2.9, -2.0, .2, "next video", show="w2", path=[["w2", -2.9, -2.0, 0, -10, 0], ["w2+0.3", -2.9, -2.0, 0, .5, 0], ["w2+0.4", -2.9, -2.0, 0, .2, 0]])], sfx=[["whoosh", "w2", 1.0]], **RD)
SIL = {"derek": [0, -2.9, 0], "cam": [-5.2, -.8, -45], "nana": [5.2, -.8, 45], "me": [-2.5, -6.0, -8], "mom": [2.5, -6.0, 8]}
beat("Silence.", LIV, SIL, [sitat("derek", 0, -2.9, 1.7), D("derek", "hold", 0, item="phone"), F("derek", "grin"), F("derek", "sus", .35), F("me", "evil"), F("mom", "shock"), F("nana", "shock"), F("cam", "shock")] + cam() + [look("derek", -30, .3), look("derek", 30, .6)], [S(0, "prop:sil", "medium", 0, amount=.3)], frames=[box("sil", 0, -2, 0, 13.2, 11.0)],
     props=[pr("couch", 0, -3.2, 0), pr("red_arrow_down", 0, -2.9, 9.0, "arrow", scale=.8, path=[[0, 0, -2.9, 0, 15, 0], [.25, 0, -2.9, 0, 15, 0], [.5, 0, -2.9, 0, 8.6, 0], [.6, 0, -2.9, 0, 9.0, 0]])], sfx=[["ui_question", .3, .8]], **RD)
beat("The cameraman put down the camera.", LIV, {"cam": [0, -1.0, 0]}, [wear("cam", "video_camera_face", 0, until="w3"), P0("cam", CAMPOSE), F("cam", "blank"), PO("cam", {"arms.swing": (60, 60), "arms.twist": (26, 26)}, "w2", "worried"), PO("cam", {"arms.swing": (0, 0), "arms.twist": (0, 0)}, "w5", "worried"), D("cam", "hold", "w3", item="video_camera", until="w5", arm="down")], [S(0, "prop:cb", "medium", 0, amount=.4, punch="w5")], frames=[box("cb", 0, -1, 0, 7.4, 8.0)],
     props=[pr("video_camera", 1.5, .9, 0, "camera", show="w5")], sfx=[["hit_soft", "w5", 1.0]], **RD, not_shown={"camera": "his big camera"})
beat("\"Derek... did you subscribe?\"", LIV, {"cam": [0, -1.0, 0]}, [F("cam", "worried"), look("cam", 8, 0), F("cam", "terror", "w3"), PO("cam", {"rarm.swing": 78}, "w1", "worried")], [S(0, "cam", "medium", 0, "shoulder", amount=.8, punch="w3")], props=[pr("video_camera", 1.5, .9, 0, "camera")], **RD)
beat("\"Oh no.\"", LIV, {"derek": [0, -1.0, 0]}, [F("derek", "shock"), F("derek", "terror", "w1"), PO("derek", "hands_on_head", "w1", "terror")], [S(0, "derek", "medium", 0, "shoulder", amount=.9, kick="w1")], props=[pr("couch", 0, -4.2, 0)], sfx=[["thud", "w1", 1.0]], **RD)
# ---------------------------------------------------------------- Derek's house
beat("So now I live at Derek's house.", ST, {"me": [-1.8, 0, 0]}, [F("me", "grin"), PO("me", UP2, "w3", "joy")], [S(0, "prop:hs", "medium", 0, amount=.3, punch="w5")], frames=[box("hs", 0, -1, 0, 10.0, 10.8)], props=houses() + [pr("suitcase", 1.8, .2, 0, "bag"), pr("moving_box", 4.0, -1.4, 0, "box")], signs=[sign("DEREK'S HOUSE", "w5", pos=[0, -2.0, 9.0], size=.55, sfx="ding")], **DAY, not_shown={"house": "the houses behind him"})
DW = [pr("door_wall_derek", 0, -5.0, 0, "wall")]
KICK = {"rleg.swing": 88, "torso.pitch": -14, "arms.raise": (30, 30)}
beat("And every night, at 3 AM,", VR, {"derek": [-6.2, -3.0, -40]}, [sitat("derek", -5.6, -3.0, 2.5, -40), F("derek", "worried"), look("derek", 25, "w1"), look("derek", -25, "w3"), F("derek", "terror", "w3")], [S(0, "prop:dbed", "medium", -30, amount=.4, punch="w4")], frames=[fr("dbed", [-5.8, -2.6, .8], [7.2, 3, 7.8])], signs=[sign("3:00 AM", "w3", pos=[-5.6, -2.8, 8.0], size=.5, color=RED)], sfx=[["wood_knock", "w3", .8]])
beat("I kick open his door.", VR, {"me": [0, -7.4, 0]}, [P0("me", KICK), F("me", "scream"), PO("me", UP2, "w2+0.5", "joy")], [S(0, "prop:dw", "medium", 0, amount=.3, kick="w1+0.1")], frames=[box("dw", 0, -4, 0, 7.4, 9.0)],
     props=DW + [pr("home_leaf", -2.1, -4.9, 0, "door", path=[[0, -2.1, -4.9, 0, 0, 0], ["w1", -2.1, -4.9, 0, 0, 0], ["w1+0.22", -2.1, -4.0, 0, .1, -90], ["w1+0.3", -2.1, -4.0, 0, .35, -83], ["w1+0.38", -2.1, -4.0, 0, .1, -90]])], sfx=[["punch", "w1", 1.0], ["thud", "w1+0.22", 1.0]])
FV = {"me": [1.0, .6, 0], "cam": [5.6, -1.6, 62], "derek": [-5.6, -3.0, -30]}
DB = sitat("derek", -5.6, -3.0, 2.5, -30)
beat("\"WHAT IS UP, GUYS!", VR, {"me": [0, .4, 0]}, [F("me", "scream"), PO("me", UP2, 0, "scream"), D("me", "hop", .05), D("me", "hop", "w3")], [S(0, "me", "medium", 0, "chest", amount=.9, kick=.08)], props=[pr("ring_light", 3.6, -2.6, 0, "light")], **RD)
beat("Welcome back to Derek's bedroom!\"", VR, {"me": [.4, -.6, -6], "derek": [-5.6, -3.0, -20]}, [DB, F("derek", "sob"), PO("derek", "hands_on_head", "w3", "sob"), F("me", "joy"), D("me", "point", "w3", xy=[-5, 1.0], face="joy")], [S(0, "prop:dr", "medium", 0, amount=.3, punch="w3")], frames=[box("dr", -2.8, -1.6, 0, 11.6, 9.2)], props=[pr("ring_light", 3.4, -4.0, 0, "light")], **RD)
beat("Then the red arrow turned around.", VR, {}, [], [S(0, "prop:ab", "medium", 0, amount=.4, punch="w4")], frames=[box("ab", 0, -1, 1.0, 8.0, 7.6)], props=[pr("red_arrow", 0, -1.0, 4.8, "red arrow", hide="w5+0.15", path=[[0, 0, -1, 0, 4.8, 0], ["w3", 0, -1, 0, 4.8, 0], ["w4", 0, -1, 40, 4.8, 0], ["w5+0.15", 0, -1, 84, 4.8, 0]]), pr("red_arrow_you", 0, -1.0, 4.8, "arrow you", show="w5+0.15")], sfx=[["metal_heavy", "w4", .8], ["rise", "w3", .8]], **RD)
beat("It pointed at you.", VR, {}, [], [S(0, "prop:ab", "medium", 0, amount=.3, kick="w3")], frames=[box("ab", 0, 0, 1.0, 8.0, 7.6)], props=[pr("red_arrow_you", 0, -1.0, 4.8, "red arrow", path=[[0, 0, -1, 0, 4.8, 0], ["w1", .8, -3, 0, 5.2, 0], ["w3", -.6, 3.0, 0, 4.4, 0], ["w3+0.1", -.4, 2.3, 0, 4.5, 0], ["w3+0.2", -.6, 2.8, 0, 4.4, 0]])], sfx=[["whoosh", "w3-0.1", 1.0], ["thud", "w3", 1.0]], not_shown={"pointed": "the arrow points at the camera"}, **RD)
beat("Wait.", VR, {"me": [0, 0, 0]}, [F("me", "sus"), PO("me", {"head.tilt": 12}, .05, "sus")], [S(0, "me", "medium", 0, "shoulder", amount=.5)], **RD)
beat("Did you subscribe?", VR, {"me": [0, 0, 0]}, [F("me", "sus"), P0("me", {"head.tilt": 12}), D("me", "point", .1, xy=[0, 8], face="sus"), F("me", "evil", "w2")], [S(0, "me", "close", 0, amount=.9, punch="w2")], sfx=[["rise", 0, .8]], **RD)
GANG = {"me": [0, .4, 0], "derek": [3.7, -2.0, 10], "cam": [-3.7, -2.0, -10]}
def knockers(t): return [F("me", "grin"), F("derek", "joy"), F("cam", "blank"), P0("derek", UP2), D("me", "knock", t)][:4] + [P0("me", {"rarm.swing": 112, "rarm.twist": 10}), PO("me", {"rarm.swing": 96}, .05, "grin"), PO("me", {"rarm.swing": 116}, .16, "grin"), PO("me", {"rarm.swing": 96}, .26, "grin")]
for n_ in (0, 1):
    beat("Knock.", VR if 0 else ST, GANG, knockers(0) + cam(), [S(0, "prop:end", "medium", 0, amount=.3, kick=.06)], frames=[box("end", 0, 0, 0 if n_ == 0 else 1.0, 10.4 if n_ == 0 else 8.6, 8.4 if n_ == 0 else 6.8)], props=houses() + [pr("red_arrow_you", 0, -3.4, 8.4, "arrow", scale=.7, path=[[0, 0, -3.4, 0, 8.4, 0]])], sfx=[["wood_knock", .05, 1.0], ["wood_knock", .25, 1.0]])

for b in B:                                                        # wide groups: hardly any push in, so nobody is cropped at the edge
    wide = {"prop:" + f["name"] for f in b.get("frames", []) if f["size"][0] >= 9.6}
    for s in b["shots"]:
        if s["on"] in wide if isinstance(s["on"], str) else False: s["amount"] = min(s.get("amount", .1), .06); s.pop("punch", None)
cast = dict(me="finn", mom="elena", derek="derek", cam="cam_guy", nana="nana_bea", mayor="mayor_plum", fisher="hank_rain", toby="toby", blaze="blaze", luna="luna", vince="vince")
p = os.path.join(R, "bounce", "clips", "like_and_subscribe")
want = open(os.path.join(R, "scripts", "like_and_subscribe.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
for q in (os.path.join(p, "plan.json"), os.path.join(R, "scripts", "like_and_subscribe_plan.json")):
    json.dump(dict(title="Never Skip DEREK", caption_y=.74, cast=cast, beats=B), open(q, "w"), indent=1)
print(len(B), "beats")
