"""Writes the scene plan for "Don't Say 6-7" -> bounce/clips/six_seven/plan.json"""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = []
def D(who, do, at=0, **k):
    if do == "hold" and at == 0: k.setdefault("pre", True)          # already in the hand on the first frame
    return dict(who=who, do=do, at=at, **k)
def F(who, face, at=0): return D(who, "face", at, face=face)
def PO(who, pose, at=0.05, face=None, **k): return D(who, "pose", at, pose=pose, keep=True, **({"face": face} if face else {}), **k)
def S(at, on, size="medium", az=0, height="chest", **k): return dict(dict(at=at, on=on, size=size, height=height, az=az, world_az=True), **k)
def pr(prop, x=0, y=0, z=0, name=None, yaw=0, **k): return dict(prop=prop, name=name or prop, pos=[x, y, z], yaw=yaw, **k)
def sign(text, show=0, over=None, pos=None, color="#ff5c9d", sfx="ding", **k):
    d = dict(text=text, show=show, color=color, sfx=sfx, **k)
    if over: d["over"] = over
    if pos: d["pos"] = pos
    return d
def beat(text, set_, place, do, shots, life=(0, 0), **k): B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))
sit = lambda who, on, **k: D(who, "sit", on=on, pre=True, **k)
PH = {"rarm.swing": 95, "rarm.raise": -10, "head.nod": 10}
EAR = {"rarm.swing": 134, "rarm.raise": -13, "rarm.twist": 12, "head.tilt": -6}
OPEN = {"arms.swing": (70, 70), "arms.raise": (52, 52), "torso.pitch": 6}
def phone(who, pose=EAR, face=None, at=0): return [D(who, "hold", at, item="phone"), D(who, "pose", at, pose=pose, keep=True, **({"pre": True} if at == 0 else {}))] + ([F(who, face, at)] if face else [])
RED, GOLD = "#ef4444", "#facc15"
CAF, HALL, DW, CL, DR, ROOF, SPACE = "cafeteria", "school_hall", "driveway", "classroom", "dining_room", "school_roof", "space"
BLUE = "#3b9dff"
wear = lambda who, item, at=0, **k: D(who, "wear", at, item=item, **k)
mug = lambda who="teacher", **k: D(who, "hold", 0, item="mug", **k)
def num(t, at, who, hide=None, dx=-1.7, z=6.6, color=GOLD, size=1.0, **k): return sign(t, at, over=who, dx=dx, z=z, color=color, size=size, **({"hide": hide} if hide else {}), **k)
def ball(t, x, y, z=3.6, frm=(9, 5, 5.5), out=(-7, 4, 7), dt=.2):
    """The dodgeball flies in, hits (x, y, z) at beat time `t` ("wN+0.1" or seconds) and bounces off."""
    q = (lambda d: "%s%+.2f" % (t, d)) if isinstance(t, str) and "+" not in t and "-" not in t else (lambda d: t + d)
    x, y1 = x + (1.5 if frm[0] > x else -1.5), y + .5             # hits from the side, so it never covers the face
    return pr("dodgeball", *frm, name="dodgeball", show=max(0, q(-dt)) if not isinstance(t, str) else q(-dt),
              path=[[q(-dt), *frm[:2], 0, frm[2], 0, 1], [q(0), x, y1, 90, z, 0, 1], [q(.06), x, y1 + .1, 100, z, 0, .85], [q(.4), x + out[0], y1 + out[1], 300, out[2], 0, 1], [q(.8), x + out[0] * 2, y1 + out[1] * 1.5, 500, 0, 0, 1]])
HIT = lambda t: [["punch", t, 1.0], ["boing", t, .5]]

CAKE_PATH = [[0.0, 4.32, 0.68, 70.0, 2.2, 0, 0.95], [0.1, 4.21, 0.19, 84.5, 2.2, 0, 0.95], [0.2, 3.9, 0.22, 84.5, 2.2, 0, 0.95], [0.3, 2.97, 0.31, 84.5, 2.2, 0, 0.95], [0.4, 2.04, 0.4, 84.5, 2.2, 0, 0.95], [0.5, 1.11, 0.49, 84.5, 2.2, 0, 0.95], [0.6, 0.18, 0.58, 84.5, 2.2, 0, 0.95], [0.7, -0.75, 0.67, 84.5, 2.2, 0, 0.95], [0.8, -1.61, 0.76, 84.5, 2.2, 0, 0.95], [0.9, -1.98, 0.79, 84.5, 2.2, 0, 0.95], [1.0, -1.99, 0.79, 84.5, 2.2, 0, 0.95], [1.1, -1.99, 0.79, 84.5, 2.2, 0, 0.95], [1.2, -1.99, 0.79, 84.5, 2.2, 0, 0.95], [1.3, -1.99, 0.79, 84.5, 2.2, 0, 0.95], [1.4, -1.99, 0.79, 84.5, 2.2, 0, 0.95]]       # follows her walk
# ---- the rule
beat("In this town, if you say", CAF, {"toby": [0, .6, 0], "cody": [-4.8, -.8, -25], "hazel": [4.8, -.8, 25]},
     [F("toby", "shock"), D("toby", "launch", .14, face="scream", v=9, acc=30), F("cody", "shock"), F("hazel", "shock"), D("cody", "look", .2, nod=-25), D("hazel", "look", .2, nod=-25), PO("hazel", "hands_on_head", .3, "terror"), D("cody", "shock", .35)],
     [S(0, "toby", "medium", 0, "ground", kick=.12), S(.72, ["cody", "hazel"], "medium", 0, "chest")], life=(2, 2), life_faces=["shock"],
     props=[ball(.12, 0, .6, dt=.12, frm=(4, 4, 4.6))], sfx=HIT(.12) + [["whoosh", 0, 1.0]])
beat("six seven, you're gone.", HALL, {"cody": [0, .8, 0]},
     [F("cody", "grin"), D("cody", "wave", 0, face="grin"), wear("cody", "dot_forehead", "w1+0.1", until="w3+0.05"), F("cody", "worried", "w1+0.3"), F("cody", "terror", "w2"), D("cody", "launch", "w3+0.05", face="scream")],
     [S(0, "cody", "medium", 4, amount=.45), S("w2-0.02", "cody", "medium", 0, "ground", kick="w3")], life=(2, 1),
     signs=[num("6", 0, "cody", "w2-0.05", dx=1.3, z=7.2, size=.8), num("7", "w1", "cody", "w2-0.05", dx=-1.3, z=7.2, size=.8, color=RED)], props=[ball("w3", 0, .8)], sfx=HIT("w3"))
beat("Forever.", SPACE, {"cody": [-2.0, 0, 10], "toby": [2.6, -1.5, -20]}, [D("cody", "float", 0, seed=3), D("toby", "float", 0, seed=8), F("cody", "sad"), F("toby", "blank")],
     [S(0, ["toby", "cody"], "medium", 0, amount=.3)], props=[pr("dodgeball", 0, .5, 7.2, "ball", path=[[0, -.5, .5, 0, 7.0], [1.0, .6, .5, 120, 7.6]])], sfx=[["sparkle", 0, .5]])
# ---- the mayor, the pizza guy
beat("The mayor read out his phone number.", DW, {"mayor": [0, .8, 0]}, phone("mayor", PH, "talk") + [wear("mayor", "dot_forehead", "w6+0.12"), F("mayor", "shock", "w6+0.25")],
     [S(0, "mayor", "medium", 10), S("w4", "mayor", "medium", -8, amount=.2, punch="w6+0.12")], life=(3, 0), signs=[num("555 - 01", "w2", "mayor", "w6", dx=0, z=8.0, color=BLUE, size=.55), num("67", "w6", "mayor", dx=0, z=8.0, color=RED, size=.7)], not_shown={"number": "it pops up digit by digit over the mayor"})
beat("We have a new mayor.", DW, {"neighbor": [-4.8, .4, -25], "walt": [4.8, .4, 25]}, [D("neighbor", "clap", .1), F("walt", "sus")],
     [S(0, ["neighbor", "prop:bird", "walt"], "medium", 0, "chest"), S("w3-0.02", "prop:bird", "medium", 0, "chest", punch="w4")], life=(2, 0), props=[pr("podium", 0, 0, 0)], frames=[dict(name="bird", pos=[0, 0, 0], size=[4, 2, 6.8])],
     turkeys=[dict(id="p", at=[0, -.1, 0], z=3.65, style="pigeon", scale=.8, pecks=["w2", "w4+0.1"])], sfx=[["ui_question", "w3", .6]])
beat("The pizza guy said, \"That'll be six seventy-five.\"", DW, {"sal": [-1.8, .8, -25], "walt": [2.9, .8, 35]},
     [D("sal", "hold", 0, item="pizza_box_open", face="happy"), F("sal", "talk", "w4"), F("walt", "happy"), F("walt", "terror", "w6"), wear("sal", "dot_forehead", "w7+0.2"), F("sal", "shock", "w7+0.3"), D("sal", "launch", "w7+0.62", face="scream"), D("walt", "shock", "w7+0.62")],
     [S(0, ["sal", "walt"], "medium", 0), S("w4", "sal", "medium", 6), S("w7+0.15", ["sal", "walt"], "medium", 0, "ground", kick="w7+0.6")], life=(2, 0),
     signs=[num("$6.75", "w6", "sal", "w7+0.6", dx=0, z=7.4, color=RED, size=.8)], props=[dict(ball("w7", -1.8, .8, frm=(-10, 5, 6), out=(5, 5, 6)), show="w7+0.4", path=[["w7+0.4", -10, 5, 0, 6, 0, 1], ["w7+0.6", -1.8, 2.4, 90, 3.6, 0, 1], ["w7+0.95", 3, 8, 300, 7, 0, 1]])], sfx=HIT("w7+0.6"))
beat("We still have his hat.", DW, {"walt": [4.4, .2, 30], "neighbor": [-4.4, .2, -30]}, [F("walt", "sad"), F("neighbor", "teary"), D("walt", "look", 0, turn=20, nod=18), D("neighbor", "look", 0, turn=-20, nod=18)],
     [S(0, ["neighbor", "prop:hat", "walt"], "medium", 0), S("w4-0.05", "prop:hat", "medium", 0, "high", amount=.4)], life=(1, 0), props=[pr("pizza_hat", 0, 1.4, 0, "hat", scale=1.5)])
# ---- the loophole
RB = {"dash": [-2.6, .8, -30], "vince": [2.8, .8, 35]}
beat("There's only one way out.", HALL, {"dash": [0, .8, 0]}, [wear("dash", "dot_forehead"), F("dash", "terror"), D("dash", "look", .1, turn=25), D("dash", "look", .8, turn=-25), PO("dash", "both_arms_up", 0, "terror", pre=True)],
     [S(0, "dash", "medium", -8, punch="w2")], life=(1, 0), signs=[sign("RULE 2", .05, over="dash", z=7.9, color=GOLD, size=.55)])
beat("If somebody makes you say it,", HALL, RB, [F("vince", "evil"), D("vince", "hop", "w2"), PO("vince", "hips", 0, "evil"), F("dash", "worried"), F("dash", "talk", "w4"), wear("dash", "dot_forehead", 0, until="w5")],
     [S(0, ["dash", "vince"], "medium", 0, punch="w4")], life=(2, 1), signs=[num("6 7", "w4", "dash", dx=0, z=7.6, color=RED, size=.7)])
beat("they go instead.", HALL, RB, [F("vince", "shock"), wear("vince", "dot_forehead", 0, until="w1"), D("vince", "launch", "w1+0.03", face="scream"), F("dash", "shock"), D("dash", "look", "w1", turn=-20, nod=-15), PO("dash", "both_arms_up", "w2", "joy")],
     [S(0, ["dash", "vince"], "medium", 0, "ground", kick="w1"), S("w2+0.05", "dash", "medium", -6)], life=(2, 1), props=[ball("w1", 2.8, .8, frm=(10, 5, 6), out=(6, 5, 6))], sfx=HIT("w1"))
# ---- Finn
K3 = {"hazel": [-6, -1.5, -40], "oscar": [6, -1.5, 40]}
kids = [sit("hazel", "chair1"), sit("oscar", "chair2")]
beat("I'm Finn. And on Monday,", CL, {"me": [0, 1.4, 0]}, [D("me", "wave", .02, face="happy"), D("me", "hop", "w4")], [S(0, "me", "medium", 8), S("w2", "me", "close", -8)], signs=[sign("MONDAY", "w4", over="me", z=6.9, size=.6, color="#f97316")])
beat("my math teacher pointed at me.", CL, {"teacher": [0, -2.2, 0], "me": [5.6, 1.4, 30]}, [mug(until="w3-0.1"), F("teacher", "neutral"), D("teacher", "point", "w3", xy=[0, 9], face="evil"), F("me", "happy"), D("me", "shock", "w3+0.1")],
     [S(0, "teacher", "medium", -8, punch="w3"), S("w4", "me", "medium", 8)])
beat("\"Finn. Count to ten.\"", CL, {"teacher": [0, -1.0, 0]}, [mug(), F("teacher", "talk"), F("teacher", "smug", "w3")], [S(0, "teacher", "close", 6), S("w2", "teacher", "medium", -6, punch="w3")], signs=[sign("1 - 10", "w3", over="teacher", z=7.4, size=.6)])
beat("The whole class stopped breathing.", CL, dict(K3, me=[0, 1.8, 0], coral=[-2.8, -4.6, 0], blaze=[2.8, -4.6, 0]), kids + [F(w, "terror") for w in ("hazel", "oscar", "me", "coral", "blaze")] + [PO("coral", "hands_on_face", "w3", "terror"), PO("blaze", "hands_on_head", "w3", "terror"), PO("me", "hands_on_head", "w3", "terror")],
     [S(0, ["coral", "me", "blaze"], "medium", 0, "chest", amount=.35), S("w3-0.05", "me", "close", -6, punch="w4")])
SN = [wear("sniper", "shades")]
beat("There's a sniper on the roof.", ROOF, {"sniper": [0, 0, 0]}, SN + [F("sniper", "neutral"), PO("sniper", "hips", 0, "neutral", pre=True), D("sniper", "look", "w2", turn=25), D("sniper", "look", "w5", turn=-10)],
     [S(0, "sniper", "medium", 18, "ground", amount=.3), S("w3", "sniper", "medium", -10, "chest", punch="w5")], sfx=[["bird", 0, .5]])
beat("With a dodgeball.", ROOF, {"sniper": [0, 0, 0]}, SN + [D("sniper", "hold", 0, item="dodgeball", face="smug"), D("sniper", "nod", "w2+0.3")], [S(0, "sniper", "medium", 14, punch="w2")], sfx=[["boing", "w2", .6]])
beat("He never misses.", ROOF, {"sniper": [0, 0, 0]}, SN + [D("sniper", "hold", 0, item="dodgeball", until="w2-0.1", face="angry"), D("sniper", "pose", .05, pose={"rarm.swing": 170, "torso.pitch": -12}, face="angry", keep=True), D("sniper", "pose", "w2-0.12", pose={"rarm.swing": 70, "torso.pitch": 20}, face="scream", keep=True, dur=.1) if False else D("sniper", "pose", "w2-0.12", pose={"rarm.swing": 70, "torso.pitch": 20}, face="angry", keep=True)],
     [S(0, "sniper", "medium", 0, "chest")], props=[pr("dodgeball", 1.5, 1.5, 5.5, show="w2-0.1", path=[["w2-0.1", 1.5, 1.5, 0, 5.5, 0, 1], ["w2+0.3", .3, 14, 300, 4.6, 0, 1.3]])], sfx=[["whoosh", "w2-0.1", 1.0]])
# ---- counting
beat("\"One. Two. Three. Four. Five.\"", CL, dict(K3, me=[0, 1.2, 0]), kids + [F("me", "talk"), F("me", "worried", "w1+0.3"), F("me", "talk", "w2"), F("me", "worried", "w3"), PO("me", "hands_on_head", "w4", "terror"), F("hazel", "worried"), F("oscar", "worried"), F("hazel", "terror", "w3"), F("oscar", "terror", "w3")],
     [S(0, "me", "medium", 8), S("w2-0.03", "me", "medium", -14, amount=.3), S("w3-0.03", "me", "medium", 0, amount=.4, punch="w4")],
     signs=[num(str(i + 1), "w%d" % i if i else 0, "me", "w%d-0.02" % (i + 1) if i < 4 else None, dx=0, z=7.0, color=[BLUE, BLUE, GOLD, "#f97316", RED][i]) for i in range(5)])
beat("A red dot landed on my forehead.", CL, {"me": [0, 1.2, 0]}, [F("me", "worried"), wear("me", "dot_forehead", "w3"), F("me", "terror", "w3+0.15"), D("me", "look", "w5", nod=-14)], [S(0, "me", "medium", -6), S("w3-0.1", "me", "close", 0, punch="w3+0.05")], sfx=[["ui_toggle", "w3", 1.0]], not_shown={"landed": "it is the dot that lands"})
beat("\"Eight!\"", CL, {"me": [0, 1.2, 0]}, [wear("me", "dot_forehead"), F("me", "scream"), PO("me", "both_arms_up", .02, "scream")], [S(0, "me", "medium", 0, kick=.05)], signs=[num("8", 0, "me", dx=0, z=8.6, color="#22c55e", size=1.1)])
beat("The dot went away.", CL, {"me": [0, 1.2, 0]}, [wear("me", "dot_forehead", 0, until="w2+0.1"), F("me", "terror"), F("me", "sus", "w2+0.2"), F("me", "happy", "w3+0.1")], [S(0, "me", "close", -4, amount=.3)], sfx=[["ui_drop", "w2+0.1", .8]])
beat("\"Wrong,\" said Mr. Peterson.", CL, {"teacher": [-1.8, -1.0, -20], "me": [3.4, 1.0, 40]}, [mug(), F("teacher", "smug"), D("teacher", "nod", "w1"), F("me", "sad")], [S(0, "teacher", "medium", 4, punch=.05), S("w2", ["me", "teacher"], "medium", 0)], sfx=[["ui_error", 0, .8]])
beat("\"Again. Slower.\"", CL, {"teacher": [0, -1.0, 0]}, [mug(), F("teacher", "evil"), D("teacher", "look", "w1", turn=-12, nod=8)], [S(0, "teacher", "medium", -14), S("w1-0.05", "teacher", "close", 4, amount=.5)])
beat("I'm fifteen. I was failing counting.", CL, {"me": [-3.2, 1.2, -15]}, [F("me", "sad"), PO("me", "shrug", "w1", "sad"), PO("me", "facepalm", "w4", "pain")], [S(0, "me", "medium", 8), S("w2", ["me", "prop:grade"], "medium", 0, punch="w4+0.05")],
     props=[pr("report_card", 2.6, -.4, 0, "grade", yaw=-6, path=[["w2-0.1", 2.6, -.4, 20, 9, 0], ["w3", 2.6, -.4, -6, 0, 0]], show="w2-0.1")], sfx=[["thud", "w3", .9], ["ui_error", "w4", .6]])
# ---- Poppy
DOOR = lambda path=None, **k: [pr("doorway", 0, -4.2, 0, "doorway"), pr("door_leaf", -1.85, -3.9, 0, "door", scale=1.12, **({"path": path} if path else k))]
beat("Then the door flew open.", CL, {"poppy": [0, -2.6, 0]}, [D("poppy", "hide", 0), D("poppy", "show", "w3+0.08"), PO("poppy", "both_arms_up", "w3+0.1", "joy")], [S(0, "prop:doorway", "medium", 0, "chest", kick="w3+0.1")],
     props=DOOR([[0, -1.85, -3.9, 0, 0], ["w3", -1.85, -3.9, 0, 0], ["w3+0.12", -1.85, -3.9, 128, 0], ["w3+0.22", -1.85, -3.9, 112, 0], ["w3+0.32", -1.85, -3.9, 120, 0]]), sfx=[["door_open", "w3", 1.0], ["thud", "w3+0.1", 1.0]], not_shown={"flew": "the door does"})
beat("It was my little sister, Poppy.", CL, {"poppy": [0, -.8, 0]}, [D("poppy", "wave", 0, face="joy"), D("poppy", "hop", "w3"), D("poppy", "hop", "w5")], [S(0, "poppy", "medium", 6), S("w4", "poppy", "close", -6, punch="w5")], props=DOOR(yaw=120), signs=[sign("POPPY", "w5", over="poppy", z=6.9, size=.6, color="#ff5c9d")], sfx=[["sparkle", 0, .6]])
beat("\"Finn! I learned to count!\"", CL, {"poppy": [-3, -.8, -10], "me": [3.4, 1.0, 20]}, [F("poppy", "joy"), PO("poppy", "both_arms_up", "w1", "joy"), D("poppy", "hop", "w2"), F("me", "happy"), F("me", "terror", "w4"), PO("me", "hands_on_head", "w4", "terror")], [S(0, "poppy", "medium", 0), S("w4-0.05", "me", "close", 4, punch="w4+0.1")])
DSK = [-4.1, 0, 4.1]
beat("Everybody dove", CL, {w: [x, -3.6, 0] for w, x in zip(("hazel", "blaze", "oscar"), DSK)}, [D(w, "fall", .42 + .08 * i, face="scream") for i, w in enumerate(("hazel", "blaze", "oscar"))] + [F(w, "scream") for w in ("hazel", "blaze", "oscar")], [S(0, ["hazel", "blaze", "oscar"], "medium", 0, "chest", kick=.45)])
DSK = [-5.2, 0, 5.2]
beat("under their desks.", CL, {w: [x, -.6, 0] for w, x in zip(("hazel", "blaze", "oscar"), DSK)}, [x for w in ("hazel", "blaze", "oscar") for x in (sit(w, "floor"), F(w, "terror"))] + [D("blaze", "look", .3, turn=25), D("hazel", "look", .4, turn=-20)], [S(0, "prop:two", "medium", 0, "chest", amount=.2), S(.6, "prop:one", "medium", 0, "chest", amount=.3)], frames=[dict(name="two", pos=[2.6, 0, 0], size=[8.6, 2, 4]), dict(name="one", pos=[-5.2, 0, 0], size=[4, 2, 4])], props=[pr("school_desk", x, -.2, 0, "desk%d" % i) for i, x in enumerate(DSK)])
PSIGN = lambda n, at, hide=None, c=GOLD: num(str(n), at, "poppy", hide, dx=0, z=7.2, color=c)
beat("\"One! Two! Three!\"", CL, {"poppy": [0, -.8, 0]}, [F("poppy", "joy"), D("poppy", "hop", .02), D("poppy", "hop", "w1"), D("poppy", "hop", "w2")], [S(0, "poppy", "medium", 0, "ground", punch=.05), S("w1-0.03", "poppy", "medium", -16), S("w2-0.03", "poppy", "close", 8, punch="w2")], props=DOOR(yaw=120), signs=[PSIGN(1, 0, "w1-0.02", BLUE), PSIGN(2, "w1", "w2-0.02", BLUE), PSIGN(3, "w2")])
beat("I ran.", CL, {"me": [6.5, 1.0, 90]}, [D("me", "run", 0, to=[-7, 1.0], stop=False), F("me", "scream")], [S(0, "me", "wide", 40, "chest", follow=True)], sfx=[["whoosh", 0, .9]])
beat("\"Four! Five!\"", CL, {"poppy": [0, -.8, 0]}, [F("poppy", "joy"), D("poppy", "hop", .02), D("poppy", "hop", "w1")], [S(0, "poppy", "medium", 10), S("w1-0.03", "poppy", "close", -4, punch="w1")], props=DOOR(yaw=120), signs=[PSIGN(4, 0, "w1-0.02", "#f97316"), PSIGN(5, "w1", None, RED)])
beat("The dot was on her nose.", CL, {"poppy": [0, -.8, 0]}, [F("poppy", "happy"), wear("poppy", "dot_nose", .05), D("poppy", "look", "w4", nod=8), F("poppy", "joy", "w5")], [S(0, "poppy", "close", 0, amount=.7)], props=DOOR(yaw=120), sfx=[["ui_toggle", .05, 1.0]])
PM = {"poppy": [-1.7, .4, -40], "me": [1.7, .4, 50]}
beat("\"Six!\"", CL, {"poppy": [-2.0, 0, -14], "me": [6.2, -5.0, 40]}, [F("poppy", "joy"), PO("poppy", "both_arms_up", .02, "joy"), wear("poppy", "dot_nose"), D("me", "run", 0, to=[2.2, .2], stop=True), F("me", "scream")], [S(0, ["poppy", "me"], "medium", 0, punch=.05)], signs=[PSIGN(6, 0, None, RED)])
beat("I shoved a whole sandwich in her mouth.", CL, PM, [D("me", "hold", 0, item="sandwich", until="w1+0.12", face="scream"), D("me", "pose", "w1+0.13", pose={"rarm.swing": 92, "rarm.raise": -12, "torso.pitch": 8}, keep=True), F("poppy", "joy"), wear("poppy", "dot_nose", 0, until="w1+0.1"), wear("poppy", "dot_forehead", "w1+0.1"), wear("poppy", "mouth_sandwich", "w1+0.12"), F("poppy", "shock", "w1+0.12"), F("me", "angry", "w3")],
     [S(0, ["poppy", "me"], "medium", 0, kick="w1+0.12"), S("w4-0.03", "poppy", "close", -14, punch="w7")], contacts=[["me", "poppy", 0, "end"]], sfx=[["hit_soft", "w1+0.12", 1.0]])
beat("\"Mmmf.\"", CL, {"poppy": [0, .4, 0]}, [wear("poppy", "mouth_sandwich"), wear("poppy", "dot_forehead"), F("poppy", "blank"), D("poppy", "nod", .1)], [S(0, "poppy", "close", 16, amount=.3)], signs=[sign("MMMF", .02, over="poppy", z=6.9, size=.6)])
# ---- the rule book
beat("The sniper checked the rule book.", ROOF, {"sniper": [0, 0, 0]}, SN + [D("sniper", "hold", 0, item="rule_book", face="sus"), D("sniper", "look", "w2", turn=-14, nod=10), D("sniper", "look", "w4", turn=10, nod=10)], [S(0, "sniper", "medium", -14, amount=.35)], props=[pr("dodgeball", -2.6, .2, 0)], sfx=[["cloth", "w2", 1.0]])
beat("Mmmf is legal.", ROOF, {"sniper": [-5.0, .4, -20]}, SN + [F("sniper", "sus"), PO("sniper", "shrug", "w2", "neutral")], [S(0, "prop:page", "medium", 0, amount=.15), S("w2-0.05", ["sniper", "prop:page"], "medium", 0, punch="w2+0.05")], props=[pr("rule_page", 1.2, -1.2, 0, "page")], sfx=[["ui_confirm", "w2", 1.0]])
# ---- the realisation
beat("\"Keep counting, Finn,\" said Mr. Peterson.", CL, {"teacher": [0, -1.2, 0], "me": [4.6, .8, 35]}, [mug(), F("teacher", "talk"), F("teacher", "evil", "w3"), D("teacher", "nod", "w1"), F("me", "sad"), F("me", "worried", "w3")], [S(0, "teacher", "medium", -6, amount=.35), S("w3", ["me", "teacher"], "medium", 0)])
beat("That's when I realized.", CL, {"me": [0, 1.2, 0]}, [F("me", "worried"), D("me", "look", .1, turn=18, nod=4), D("me", "look", "w3", turn=0), F("me", "sus", "w1"), F("me", "shock", "w3")], [S(0, "me", "close", 6, amount=.55)], signs=[sign("!", "w3", over="me", z=6.9, size=.9)])
beat("He was making me.", CL, {"me": [2.4, 1.0, 14], "teacher": [-3.0, -2.8, -14]}, [mug(), F("teacher", "smug"), F("me", "smug"), D("me", "look", .1, turn=-30), F("me", "evil", "w2")], [S(0, ["me", "teacher"], "medium", 0, punch="w2")], signs=[sign("RULE 2", "w2", over="teacher", dx=1.0, z=7.9, size=.55)])
DESK = [pr("school_desk", 0, 0, 0, "desk")]
UP = D("me", "zmove", -1, **{"from": 3.9, "to": 3.9, "dur": .01, "pre": True})
beat("So I climbed on my desk.", CL, dict(me=[-.2, -3.2, 0], **K3), kids + [F("hazel", "shock"), F("oscar", "shock"), F("me", "angry"), D("me", "jump", "w2-0.05", dy=3.2, height=2.6), D("me", "zmove", "w2+0.05", **{"from": 0, "to": 3.9, "dur": .35}), PO("me", "hips", "w5", "smug")],
     [S(0, "prop:up", "medium", 0, "chest", amount=.2, kick="w2+0.45")], props=DESK, frames=[dict(name="up", pos=[0, 0, 0], size=[5, 3, 9.8])], sfx=[["wood_knock", "w2+0.45", 1.0]], contacts=[])
HIGH = [dict(name="up", pos=[0, 0, 3.9], size=[4.4, 2, 5.6])]
beat("\"Are you sure?\"", CL, {"me": [0, 0, 0]}, [UP, PO("me", "hips", 0, "smug", pre=True), F("me", "smug"), wear("me", "dot_forehead", "w2")], [S(0, "prop:up", "medium", 6, "ground", punch="w2")], props=DESK, frames=HIGH, sfx=[["ui_toggle", "w2", 1.0]])
beat("\"Say it, Finn!\"", CL, {"teacher": [0, -1.0, 0]}, [mug(), F("teacher", "furious"), F("teacher", "scream", "w2"), D("teacher", "hop", "w2")], [S(0, "teacher", "close", 0, amount=.5, punch="w2")])
beat("\"Six. Seven.\"", CL, {"me": [0, 0, 0]}, [UP, wear("me", "dot_forehead"), F("me", "talk"), F("me", "evil", "w1"), PO("me", "hips", 0, "talk", pre=True)], [S(0, "prop:up", "medium", -8, "ground"), S("w1-0.04", "prop:up", "medium", 8, "ground", punch="w1")], props=DESK, frames=HIGH, signs=[num("6", 0, "me", None, dx=1.9, z=11.0, size=.9), num("7", "w1", "me", None, dx=-1.9, z=11.0, size=.9, color=RED)], sfx=[["thud", 0, .8], ["thud", "w1", 1.0]])
beat("The dot left my forehead.", CL, {"me": [0, 1.0, 0]}, [wear("me", "dot_forehead", 0, until="w2"), F("me", "worried"), F("me", "smug", "w3"), D("me", "look", "w2", nod=14)], [S(0, "me", "close", 0)], props=[pr("red_dot", 0, 1.9, 4.8, "dot", show="w2", path=[["w2", 0, 1.9, 0, 4.8, 0, 1], ["w3+0.1", .3, 1.9, 0, 3.6, 0, 1], ["w4", .9, 1.9, 0, 1.0, 0, 1]])], sfx=[["ui_drop", "w2", .8]])
beat("It slid across the floor.", CL, {"teacher": [-4.2, -2.0, -20], "hazel": [3.6, -3.2, 15]}, [mug(), F("teacher", "neutral"), F("hazel", "shock"), D("hazel", "look", "w1", turn=-20, nod=20)], [S(0, ["teacher", "hazel"], "wide", 0, "high", amount=.3)],
     props=[pr("floor_dot", 6, 1.2, 0, "dot", path=[[0, 6.5, 1.4, 0, 0], ["w1", 5, 1.4, 0, 0], ["w3", .5, .8, 0, 0], ["w4+0.4", -4.0, -.6, 0, 0]])], sfx=[["whoosh", "w1", .5]])
beat("It climbed up his tie.", CL, {"teacher": [0, -1.0, 0]}, [mug(), F("teacher", "smug"), F("teacher", "sus", "w4")], [S(0, "teacher", "medium", 0, amount=.4)], props=[pr("red_dot", 0, -.2, .6, "dot", path=[[0, .5, -.2, 0, .4, 0, 1], ["w1", .4, -.2, 0, 1.2, 0, 1], ["w4+0.2", 0, -.2, 0, 3.6, 0, 1]])], sfx=[["rise", 0, .7]])
beat("He looked down. \"Oh no.\"", CL, {"teacher": [0, -1.0, 0]}, [mug(), wear("teacher", "dot_tie"), F("teacher", "sus"), D("teacher", "look", "w1", nod=24), D("teacher", "look", "w3-0.1", nod=-4), F("teacher", "terror", "w3-0.1")], [S(0, "teacher", "medium", 0), S("w3-0.08", "teacher", "close", 0, amount=.5)])
beat("Bonk.", CL, {"teacher": [0, -1.0, 0]}, [mug(until=.1), F("teacher", "terror"), D("teacher", "launch", .1, face="scream", v=10, acc=60)], [S(0, "teacher", "medium", 0, "ground", kick=.08)], props=[ball(.08, 0, -1.0, dt=.08, frm=(2.5, 3.5, 5.0)), pr("mug", 1.0, .8, 2.4, "mug", show=.1, path=[[.1, 1.0, .8, 0, 2.6], [.35, 1.1, .9, 60, 0], [.45, 1.1, .9, 60, .3], [.52, 1.1, .9, 60, 0]])], sfx=HIT(.08) + [["plate", .35, .7]])
beat("All they found was his coffee.", CL, {"hazel": [-3.6, -1.4, -20], "blaze": [0, -3.6, 0], "oscar": [3.6, -1.4, 20]}, [F(w, "shock") for w in ("hazel", "blaze", "oscar")] + [D("hazel", "look", .1, turn=-15, nod=20), D("oscar", "look", .1, turn=15, nod=20), D("blaze", "look", .1, nod=20)], [S(0, ["hazel", "prop:coffee", "oscar"], "medium", 0, amount=.35)], props=[pr("warm_mug", 0, 1.0, 0, "coffee")])
beat("Still warm.", CL, {"blaze": [2.6, -1.2, 20]}, [sit("blaze", "floor"), F("blaze", "sus"), D("blaze", "nod", "w1"), F("blaze", "blushing", "w1")], [S(0, ["prop:coffee", "blaze"], "medium", 0, amount=.3)], props=[pr("warm_mug", -.6, .6, 0, "coffee", scale=1.15)])
beat("I was a hero.", HALL, {"me": [0, 2.0, 0]}, [PO("me", "both_arms_up", 0, "joy", pre=True), F("me", "joy"), D("me", "hop", .1), D("me", "hop", .75)], [S(0, "me", "wide", 0, "high", amount=.4, punch="w3")], followers=[dict(leader="me", n=14, cols=4, gap=3.9, back=3.4, row=3.2, faces=["joy", "love", "happy"])], sfx=[["sparkle", 0, .9]])
# ---- the birthday
HATS = lambda *w: [wear(x, "party_hat") for x in w]
CARRY = {"arms.swing": (52, 52), "arms.raise": (-4, -4)}
def cake(x, y, yaw=0, **k):
    """The cake in Mom's arms, low enough to see her face."""
    import math
    a = math.radians(yaw)
    return pr("small_cake", x - math.sin(a) * 2.0, y + math.cos(a) * 2.0, 2.2, "cake", scale=.95, **k)
BAL = [pr("balloons", -7.4, -1.2, 0, "balloons"), pr("balloons", 7.4, -1.2, 0, "balloons2")]
beat("That night was Poppy's birthday.", DR, {"poppy": [0, .4, 0], "me": [-4.6, -.8, -20]}, HATS("poppy", "me") + [PO("poppy", "both_arms_up", .1, "joy"), D("poppy", "hop", "w3"), F("poppy", "joy"), F("me", "happy"), D("me", "clap", .2)], [S(0, ["poppy", "me"], "medium", 0), S("w3-0.05", "poppy", "medium", 6, punch="w4")], props=BAL, sfx=[["sparkle", 0, .7]])
beat("Mom brought out the cake.", DR, {"mom": [6.2, 0, 70]}, HATS("mom") + [F("mom", "joy"), D("mom", "carry", 0, to=[0, .6], stop=True)], [S(0, "mom", "medium", 38, follow=True)], props=BAL[:1] + [cake(6.2, 0, 85, path=CAKE_PATH)])
beat("\"How old are you now, sweetie?\"", DR, {"mom": [2.2, .4, 30], "poppy": [-2.4, .4, -30]}, HATS("mom", "poppy") + [PO("mom", CARRY, 0, "talk", pre=True), F("mom", "talk"), F("mom", "love", "w5"), F("poppy", "happy")], [S(0, "mom", "medium", 6), S("w3", ["poppy", "mom"], "medium", 0, punch="w5")], props=BAL + [cake(2.2, .4, 30)])
beat("\"Well, yesterday I was six.", DR, {"poppy": [0, .8, 0]}, HATS("poppy") + [F("poppy", "talk"), D("poppy", "look", 0, turn=14), F("poppy", "joy", "w4"), D("poppy", "hop", "w4")], [S(0, "poppy", "medium", -8), S("w3", "poppy", "medium", 6, punch="w4")], props=BAL, signs=[sign("6", "w4", over="poppy", z=8.3, size=.8, color=GOLD)])
beat("And today, I'm...\"", DR, {"poppy": [-2.6, .8, -10], "me": [3.0, .8, 20]}, HATS("poppy", "me") + [F("poppy", "joy"), PO("poppy", "think", 0, "happy", pre=True), F("me", "happy"), F("me", "terror", "w2-0.1"), PO("me", "hands_on_head", "w2", "scream")], [S(0, "poppy", "close", 6), S("w2-0.1", "me", "close", 0, punch="w2+0.1")], props=BAL)
beat("The red dot landed on Mom.", DR, {"mom": [0, .8, 0]}, HATS("mom") + [PO("mom", CARRY, 0, "joy", pre=True), F("mom", "joy"), wear("mom", "dot_forehead", "w3"), F("mom", "worried", "w5-0.1")], [S(0, "mom", "medium", 0), S("w3-0.08", "mom", "close", 0, amount=.5)], props=BAL + [cake(0, .8)], sfx=[["ui_toggle", "w3", 1.0]], not_shown={"landed": "it is the dot that lands"})

cast = dict(me="finn", mom="elena", teacher="mr_pickett", poppy="poppy", sniper="principal_stone", mayor="mayor_plum", sal="big_sal", neighbor="joy", walt="old_walt",
            vince="vince", dash="dash", toby="toby", cody="cody", hazel="hazel", oscar="oscar", coral="coral", blaze="blaze")
p = os.path.join(R, "bounce", "clips", "six_seven")
want = open(os.path.join(p, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
json.dump(dict(title="Don't Say 6-7", cast=cast, beats=B), open(os.path.join(p, "plan.json"), "w"), indent=1)
print(len(B), "beats")
