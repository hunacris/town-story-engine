"""Writes the scene plan for "I'll Wait" -> bounce/clips/ill_wait/plan.json"""
import json, os, sys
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
RED, GOLD, GRN, BLU, ORG = "#ef4444", "#facc15", "#22c55e", "#38bdf8", "#f97316"
def sign(text, show=0, over=None, pos=None, color=GOLD, sfx="ding", **k):
    d = dict(text=text, show=show, color=color, sfx=sfx, **k)
    if over: d["over"] = over
    if pos: d["pos"] = pos
    return d
sys.path[:0] = [os.path.join(R, "bounce", d) for d in ("core", "moves")]
import act, anim
DESK_ARMS = {"arms.raise": (5, 5), "arms.swing": (48, 48)}
def seat_fix(do):
    """People who sit keep their legs: poses only move their arms and head. Hands rest on the desk."""
    out = []
    sitting = {d["who"] for d in do if d["do"] == "sit"}
    for d in do:
        if d["do"] == "pose" and d["who"] in sitting:
            q = act.POSES[d["pose"]] if isinstance(d["pose"], str) else d["pose"]
            q = dict({"arms.swing": (0, 0), "arms.raise": (0, 0), "arms.twist": (0, 0), "head.nod": 0, "head.tilt": 0, "head.turn": 0} if isinstance(d["pose"], str) else {}, **q)
            q = {a: b for a, b in anim._expand(q).items() if a not in ("torso.pitch", "torso.twist")}
            d = dict(d, pose=q)
        out.append(d)
        if d["do"] == "sit" and isinstance(d["on"], dict): out.append(dict(who=d["who"], do="pose", at=0, pre=True, keep=True, pose=DESK_ARMS))
    return out
def beat(text, set_, place, do, shots, life=(0, 0), **k): do = seat_fix(do); B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))
wear = lambda who, item, at=0, **k: D(who, "wear", at, item=item, **k)
CL, HALL, HOME, OUT = "classroom", "school_hall", "driveway", "school_front"
WY = -4.0                                                    # where the door wall stands
def door(kind="class", y=WY, lock=True, yaw=0, path=None, wall=None, hide=None):
    """Wall + leaf (+ hanging padlock)."""
    w = {"class": "door_wall", "room12": "door_wall_hall", "home": "door_wall_home"}[kind]
    out = [pr(w, 0, y, 0, "frame"), pr(kind + "_leaf", -2.1, y, 0, "door", yaw=yaw, **({"path": path} if path else {}))]
    if lock: out.append(pr("padlock", 1.0, y + .62, .35, "lock"))
    return out
def leaf(kind, y, keys): return pr(kind + "_leaf", -2.1, y, 0, "door", yaw=keys[0][1], path=[[t, -2.1, y, a, 0, 0] for t, a in keys])
def lock_in(t, y=WY, x=1.0, top=9.5):
    """The padlock drops, slams on and bounces."""
    q = lambda d: (t + d) if not isinstance(t, str) else "%s%+.2f" % (t, d)
    return pr("padlock", x, y + .62, .35, "lock", show=q(-.2), path=[[q(-.2), x, y + 1.2, 0, top, 0, 1.3], [q(0), x, y + .62, 0, .35, 0, 1.0], [q(.06), x, y + .62, 0, .9, 9, 1.0], [q(.14), x, y + .62, 0, .35, 0, 1.0]])
def lock_off(w, t0, y=WY, x=1.0):
    q = lambda d: "%s%+.2f" % (w, t0 + d)
    t = q(0)
    return pr("padlock", x, y + .62, .35, "lock", path=[[0, x, y + .62, 0, .35, 0], [t, x, y + .62, 0, .6, -12], [q(.16), x + .7, y + 2.2, 30, .1, -80]])
SLAM = lambda t: [["metal_heavy", t, 1.0], ["punch", t, .7]]
DOORBOX = lambda y=WY: [fr("way out", [0, y, 0], [7.2, 1, 8.8])]
WIN = lambda y=WY: [fr("window", [0, y, 3.1], [4.4, 1, 3.3])]
# ---- the class: front row me + toby + luna, back row hazel + blaze
SX = dict(toby=(4.4, 0), me=(0, 0), luna=(-4.4, 0), blaze=(2.6, -5.0), hazel=(-2.6, -5.0))
def pupils(*who): return {w: [SX[w][0], SX[w][1] - 1.9, 0] for w in who}
def sit(*who): return [D(w, "sit", on=dict(x=SX[w][0], y=SX[w][1] - 1.9, yaw=0, h=1.6), pre=True) for w in who]
def desks(*who): return [pr("pupil_desk", SX[w][0], SX[w][1], 0, "table%d" % i) for i, w in enumerate(who)]
ALL = ("me", "toby", "luna", "blaze", "hazel"); ROW = ("me", "toby", "luna")
CLASS = [fr("class", [0, -1.2, 0], [12.4, 3, 7.6])]
ROWBOX = [fr("row", [0, -1.2, 1.4], [12.4, 3, 5.0])]
faces = lambda who, f, at=0: [F(w, f, at) for w in who]
look = lambda who, turn, at=.05, nod=0: [D(w, "look", at, turn=turn, nod=nod) for w in who]
TD = pr("study_desk", 0, 0, 0, "teacher desk")
WEBS = [pr("cobweb", -8.6, -8.8, 10.6, "web"), pr("cobweb", 8.4, -8.8, 10.6, "web", scale=1.1)]
SHH = {"rarm.swing": 103, "rarm.twist": 36, "head.nod": 2}
MOUTH = {"rarm.swing": 103, "rarm.twist": 38, "larm.swing": 40, "larm.raise": 5, "head.nod": 2}
TIMER = lambda n, x=0, y=1.0, z=0, **k: pr("wait_" + n, x, y, z, "clock", **k)
old = [wear("toby", "white_beard"), wear("blaze", "giant_beard")]

# ---- the rule
beat("In this town, when a grown-up says \"I'll wait,\"", CL, {"kid": [4.6, -1.7, 90], "os": [-4.6, .6, -20], "grown": [0, 6.2, 0]},
     [D("grown", "hide", 0), D("kid", "run", 0, to=[-.4, -1.7], stop=True), F("kid", "joy"), F("os", "shock", .3), D("os", "shock", .5), PO("os", "hands_on_head", .8, "terror"),
      D("kid", "turn", .5, yaw=0), D("kid", "flatten", .5, dur=.08), F("kid", "dizzy", .5)],
     [S(0, "prop:hookbox", "medium", 0, "chest", kick=.5), S("w3", ["kid", "os"], "medium", 0, "chest", punch="w5")], frames=[fr("hookbox", [1.3, WY + 1, 0], [9.6, 1, 7.6])],
     props=[pr("door_wall", 0, WY, 0, "frame"), leaf("class", WY, [(0, -95), (.26, -95), (.46, 0), (.54, -7), (.62, 0)])], sfx=[["whoosh", 0, 1.0], ["punch", .48, 1.0], ["wood_knock", .47, 1.0], ["boing", .6, .6]])
beat("the doors lock.", CL, {"grown": [3.9, -1.0, 20], "os": [-4.6, .2, -20]}, [PO("grown", "arms_crossed", 0, "smug", pre=True), F("grown", "smug"), F("os", "terror"), PO("os", "hands_on_head", 0, "terror", pre=True)],
     [S(0, ["grown", "prop:way out", "os"], "medium", 0, "chest", kick="w2")], frames=[fr("way out", [0, WY, 0], [4.4, 1, 7.4])], props=door(lock=False) + [lock_in("w2")], sfx=SLAM("w2"))
beat("Maybe forever.", CL, {"os": [0, -1.4, 0]}, [D("os", "sit", on="floor", pre=True), wear("os", "giant_beard"), F("os", "blank"), D("os", "look", "w1", turn=0, nod=8), F("os", "sad", "w1")],
     [S(0, "prop:stuck", "medium", 0, "chest", amount=.4, punch="w1")], frames=[fr("stuck", [0, -2, 0], [5.8, 2, 7.4])], props=door(), signs=[sign("40 YEARS LATER", .05, pos=[0, -1.6, 7.6], size=.4, sfx="thud")])
beat("The only way out is one full minute of silence.", CL, dict(kid=[-4.0, .2, -10], os=[4.0, .2, 10], maya=[0, -.9, 0]),
     [PO(w, MOUTH, 0, "worried", pre=True) for w in ("kid", "os", "maya")] + [F(w, "worried") for w in ("kid", "os", "maya")] + look(("kid",), 20, "w5") + look(("os",), -20, "w5"),
     [S(0, ["kid", "maya", "os"], "medium", 0, "chest", amount=.15), S("w3", "prop:clock", "medium", 0, "shoulder", amount=.04), S("w7", ["kid", "maya", "os"], "medium", 0)],
     props=door(lock=True) + [TIMER("100", 0, 5.0, 2.2, scale=.8, show="w3-0.03", hide="w7-0.02")], frames=DOORBOX(), signs=[sign("SHHH", "w9", over="maya", z=7.4, size=.8, color=BLU, sfx="ui_pop")])
# ---- room twelve
R12 = door("room12", lock=True)
beat("Room twelve has been stuck since 1987.", HALL, {"walt": [0, WY - 1.3, 0]}, [F("walt", "blank"), D("walt", "look", "w3", turn=18), D("walt", "look", "w5", turn=-14), F("walt", "teary", "w5")],
     [S(0, "prop:way out", "medium", 0, "chest", amount=.2), S("w3", "prop:window", "medium", 0, "chest", amount=.35, punch="w6")], props=R12, frames=DOORBOX() + WIN(), not_shown={"room": "it is the ROOM 12 door"}, signs=[sign("SINCE 1987", "w5", pos=[0, WY + .75, 2.75], size=.34, color=GOLD)])
beat("We slide them pizza under the door.", HALL, {"walt": [0, WY - 1.3, 0], "kid": [3.9, .5, 60]}, [F("walt", "joy", "w3"), F("walt", "teary"), PO("kid", {"torso.pitch": 26, "rarm.swing": 62, "head.nod": -8}, .02, "happy"), F("kid", "happy"), PO("kid", "hips", "w5", "grin")],
     [S(0, "prop:slot", "medium", 0, "chest", amount=.2), S("w1", ["prop:pizza", "prop:spot"], "medium", 0, "chest", amount=.1), S("w4", "prop:window", "medium", 0, punch="w6")], props=door("room12", lock=False) + [pr("pizza_box", 2.4, .9, .05, "pizza", path=[[0, 2.4, .9, 20, .05], ["w1", 2.2, .7, 20, .05], ["w3+0.2", 0, WY - 1.4, 200, .05], ["w3+0.3", 0, WY - 1.4, 200, .05]])],
     frames=[fr("slot", [1.4, -2, 0], [9.0, 2, 8.6]), fr("spot", [0, WY, 0], [4.4, 1, 6.6])] + WIN(), not_shown={"slide": "the pizza box slides under the door"}, sfx=[["whoosh", "w1", .8], ["cloth", "w3", .8]])
# ---- rule two
beat("And one more rule.", HALL, {"maya": [0, .8, 0]}, [F("maya", "talk"), PO("maya", {"rarm.swing": 165, "rarm.raise": -4}, .05, "smug"), F("maya", "smug", "w3")], [S(0, "maya", "medium", 8, punch="w3")], life=(2, 1), signs=[sign("RULE 2", "w1", over="maya", z=8.1, size=.6)])
PLT = [["w3-0.12", 1.2, 1.4, 0, 3.2, 0], ["w3+0.1", 1.3, 1.9, 40, .1, 0]]
beat("If the grown-up breaks the silence,", CL, {"dolly": [0, .4, 0], "os": [-4.6, -.6, -20], "maya": [4.6, -.6, 20]}, [D("dolly", "hold", 0, item="tray", until="w3-0.1"), F("dolly", "smug"), F("dolly", "shock", "w3"), D("dolly", "shock", "w3+0.05"), PO("dolly", "hands_on_head", "w5", "terror"), F("os", "worried"), F("maya", "worried"), F("os", "joy", "w5"), F("maya", "joy", "w5")],
     [S(0, "dolly", "medium", 6), S("w3-0.15", ["maya", "dolly", "os"], "medium", 0, kick="w3+0.1")], frames=[fr("crash", [0, 0, 0], [10.4, 2, 7.6])], props=[pr("plate_stack", 1.2, 1.4, 3.2, "plates", show="w3-0.12", hide="w3+0.1", path=PLT), pr("plates_broken", 1.0, 2.0, .02, "plates", show="w3+0.1")], sfx=[["plate", "w3+0.1", 1.0], ["plate", "w3+0.2", 1.0], ["plate", "w3+0.32", .8]])
beat("they stay instead.", CL, {"dolly": [0, WY - 1.3, 0], "os": [-4.1, -.6, -15], "maya": [4.1, -.6, 15]}, [F("dolly", "sob"), PO("dolly", "hands_on_face", 0, "sob", pre=True), F("os", "joy"), F("maya", "joy"), PO("os", "both_arms_up", .05, "joy"), PO("maya", "both_arms_up", .1, "joy"), D("os", "hop", "w1"), D("maya", "hop", "w2")],
     [S(0, ["os", "prop:stay", "maya"], "medium", 0, "chest", kick="w1")], frames=[fr("stay", [0, WY, 0], [4.4, 1, 7.4])], props=door(lock=False) + [lock_in("w1")], sfx=SLAM("w1"))
# ---- Finn
beat("I'm Finn. It was Friday.", CL, pupils("me", "hazel", "blaze"), sit("me", "hazel", "blaze") + [D("me", "wave", .1, face="happy"), F("me", "happy"), PO("me", "both_arms_up", "w4", "joy"), F("hazel", "happy"), F("blaze", "grin")], [S(0, "me", "medium", 6, "shoulder"), S("w2", "me", "medium", -8, "shoulder", punch="w4")], props=desks("me", "hazel", "blaze"), signs=[sign("FRIDAY", "w4", pos=[0, -3.9, 7.7], size=.5, color=GRN)])
beat("Last class. One minute left.", CL, pupils(*ALL), sit(*ALL) + faces(ALL, "happy") + faces(ALL, "joy", "w4") + [D("me", "look", .1, turn=12, nod=-8)], [S(0, list(ROW), "medium", 0, "shoulder", amount=.2), S("w2-0.03", "prop:clock", "medium", 0, "shoulder", amount=.04)],
     props=desks(*ALL) + [pr("clock_259", 0, 4.0, 2.4, "clock", scale=.8, show="w2-0.03")], frames=CLASS, sfx=[["wood_knock", "w2", .8], ["wood_knock", "w3", .8], ["wood_knock", "w4", .8]])
beat("Then Toby's chair made a noise.", CL, pupils("toby", "blaze"), sit("toby", "blaze") + [F("toby", "happy"), PO("toby", {"torso.roll": 11}, "w3", "sus"), F("toby", "shock", "w5+0.1"), F("blaze", "happy"), F("blaze", "sus", "w5+0.2")], [S(0, "toby", "medium", 6, "shoulder", punch="w5+0.05")], props=desks("toby", "blaze"), sfx=[["chair_toot", "w5-0.1", 1.0]], signs=[sign("TOBY", "w1", over="toby", z=6.6, size=.55, hide="w4", color=ORG)])
beat("It sounded exactly like a fart.", CL, pupils(*ROW), sit(*ROW) + [F("toby", "blushing"), F("me", "sus"), F("luna", "shock"), PO("luna", "hands_on_face", "w2", "worried"), D("me", "look", .1, turn=30), PO("me", MOUTH, "w4", "grin"), PO("toby", "shrug", "w1", "blushing")],
     [S(0, list(ROW), "medium", 0, "shoulder"), S("w3", "me", "close", 6, amount=.4), S("w5-0.05", "toby", "medium", 0, "shoulder", punch="w6")], props=desks(*ROW) + [pr("smoke_puff", 4.6, -2.9, .2, "puff", show="w5", path=[["w5", 4.6, -2.9, 0, .2, 0, .4], ["w6+0.3", 5.4, -3.0, 20, 2.0, 0, .9]])], frames=ROWBOX)
JO = {"arms.swing": (150, 150), "arms.raise": (-12, -12), "torso.pitch": -14, "head.nod": -18}
beat("Everybody lost it.", CL, pupils(*ALL), sit(*ALL) + faces(ALL, "joy") + [PO(w, JO, .05 + .07 * i, "joy") for i, w in enumerate(ALL)] + [PO("me", "facepalm", "w1", "joy"), PO("luna", "both_arms_up", "w2", "joy"), PO("blaze", "hands_on_head", "w1+0.2", "joy")], [S(0, list(ROW), "medium", 0, "shoulder", punch="w1"), S("w1+0.3", ["me", "toby"], "medium", 0, "shoulder", amount=.4)], props=desks(*ALL), frames=CLASS, signs=[sign("HA HA HA", .05, pos=[0, -4, 8.6], size=.7, color=GOLD, sfx="ui_pop")])
MUG = pr("warm_mug", 1.7, .2, 3.05, "coffee", scale=.62, show="w5")
beat("Mr. Peterson put down his coffee.", CL, {"teacher": [0, -2.0, 0]}, [D("teacher", "hold", 0, item="mug", until="w5"), F("teacher", "blank"), PO("teacher", {"torso.pitch": 10, "rarm.swing": 62, "rarm.raise": 8}, "w3+0.1", "blank"), PO("teacher", "neutral", "w5+0.1", "blank")], [S(0, "teacher", "medium", 6, "shoulder"), S("w3", ["teacher", "prop:coffee"], "medium", -6, "shoulder", punch="w5")], props=[TD, MUG], sfx=[["wood_knock", "w5", 1.0]])
COF = pr("warm_mug", 1.7, .2, 3.05, "coffee", scale=.62)
beat("\"I'll wait.\"", CL, {"teacher": [0, -2.0, 0]}, [PO("teacher", "arms_crossed", .02, "evil"), F("teacher", "evil")], [S(0, "teacher", "close", 0, "shoulder", amount=.8, punch="w1")], props=[TD, COF], sfx=[["rise", 0, .8]])
beat("Click.", CL, {}, [], [S(0, "prop:way out", "medium", 0, kick=.18, amount=.2)], frames=DOORBOX(), props=door(lock=False) + [lock_in(.2)], sfx=SLAM(.18))
beat("\"Okay,\" I whispered. \"Nobody laugh.\"", CL, pupils(*ROW), sit(*ROW) + [F("me", "worried"), PO("me", SHH, "w1", "worried"), PO("toby", MOUTH, "w3", "pain"), PO("luna", MOUTH, "w3+0.1", "pain"), F("toby", "grin"), F("luna", "grin")], [S(0, "me", "medium", 8, "shoulder"), S("w3-0.05", list(ROW), "medium", 0, "shoulder", amount=.4)], props=desks(*ROW), frames=ROWBOX)
beat("We lasted four seconds.", CL, pupils(*ROW), sit(*ROW) + [PO("toby", MOUTH, 0, "pain", pre=True), PO("luna", MOUTH, 0, "pain", pre=True), F("me", "pain"), F("toby", "pain"), F("luna", "pain"), PO("toby", JO, "w2+0.1", "joy"), F("me", "shock", "w2+0.3"), PO("luna", JO, "w2+0.3", "joy"), PO("me", "facepalm", "w3", "pain")],
     [S(0, "prop:clock", "medium", 0, "shoulder", amount=.04), S("w2", list(ROW), "medium", 0, "shoulder", kick="w2+0.1")], props=desks(*ROW) + [TIMER("056", 0, 4.0, 2.4, scale=.8, hide="w2-0.03")], frames=ROWBOX, sfx=[["ui_error", "w2+0.15", 1.0]])
# ---- the years
RESET = lambda at, **k: sign("1:00", at, pos=k.pop("pos", [0, -1.8, 7.5]), color=RED, sfx="ui_error", size=k.pop("size", .9), **k)
beat("Day three. Somebody's stomach growled. Start again.", CL, pupils("blaze", "hazel", *ROW), sit(*ALL) + faces(ALL, "blank") + [PO("toby", "hands_on_face", 0, "blank", pre=True), F("me", "shock", "w4"), D("me", "look", "w4+0.2", turn=30), D("luna", "look", "w4+0.2", turn=25), F("toby", "blushing", "w4"), PO("toby", {"arms.swing": (48, 48), "arms.twist": (50, 50)}, "w2", "worried")] + [PO(w, "facepalm", "w5", "pain") for w in ("me", "hazel", "blaze")],
     [S(0, list(ROW), "medium", 0, "shoulder"), S("w2", "toby", "medium", 6, "shoulder", punch="w4"), S("w5-0.03", list(ROW), "medium", 0, "shoulder", kick="w5")], props=desks(*ALL), frames=CLASS, signs=[sign("DAY 3", .02, pos=[0, -1.8, 7.5], size=.8, hide="w2"), RESET("w5")], sfx=[["tummy", "w3+0.3", 1.0]])
beat("Day ninety. Blaze opened a bag of chips.", CL, {"blaze": [0, -1.9, 0], "hazel": [-5.4, -6.8, 0]}, [D("blaze", "sit", on=dict(x=0, y=-1.9, yaw=0, h=1.6), pre=True)] + sit("hazel") + [F("blaze", "sad"), D("blaze", "hold", "w3-0.05", item="chips_bag", face="joy"), PO("blaze", {"larm.swing": 78, "larm.twist": 24}, "w3", "joy"), F("blaze", "worried", "w7"), F("hazel", "blank"), F("hazel", "furious", "w5")],
     [S(0, "blaze", "medium", -6, "shoulder"), S("w3-0.03", "blaze", "medium", 8, "shoulder", punch="w3+0.1"), S("w7-0.05", "blaze", "close", 0, amount=.5)], props=desks("me", "hazel"), signs=[sign("DAY 90", .02, pos=[0, -1.8, 7.0], size=.5, hide="w3-0.05")], sfx=[["ui_scratch", "w3", 1.0], ["ui_scratch", "w3+0.15", 1.0], ["ui_scratch", "w5", 1.0], ["cloth", "w3", 1.0], ["ui_error", "w7+0.2", .9]])
beat("We don't talk to Blaze anymore.", CL, {"blaze": [0, -4.6, 0], "me": [-3.7, -1.2, 28], "luna": [3.7, -1.2, -28]}, [D("blaze", "sit", on="floor", pre=True), F("blaze", "sob"), D("blaze", "hold", 0, item="chips_bag"), PO("me", "arms_crossed", 0, "furious", pre=True), F("me", "furious"), PO("luna", "arms_crossed", 0, "furious", pre=True), F("luna", "furious")] + look(("me",), -20, "w2") + look(("luna",), 20, "w2"),
     [S(0, ["me", "blaze", "luna"], "medium", 0, "chest"), S("w4-0.05", "blaze", "medium", 0, "chest", amount=.5)], frames=[fr("trio", [0, 0, 0], [11.0, 2, 7.4])], signs=[sign("BANNED", "w4", over="blaze", z=5.4, size=.55, color=RED, sfx="ui_drop")])
beat("Year five. My voice cracked. I wasn't even talking.", CL, pupils(*ALL), sit(*ALL) + faces(ALL, "blank") + [F("me", "shock", "w4"), PO("me", {"rarm.swing": 92, "rarm.twist": 38}, "w4+0.05", "shock"), F("me", "worried", "w5"), PO("me", "shrug", "w6", "worried")] + look(("toby", ), -35, "w4+0.2") + look(("luna",), 35, "w4+0.2") + faces(("toby", "luna", "hazel", "blaze"), "furious", "w4+0.2"),
     [S(0, list(ROW), "medium", 0, "shoulder"), S("w2", "me", "close", 6, punch="w4"), S("w5-0.05", list(ROW), "medium", 0, "shoulder", punch="w7")], props=desks(*ALL) + WEBS, frames=CLASS + ROWBOX, signs=[sign("YEAR 5", .02, pos=[0, -1.8, 7.5], size=.8, hide="w2"), RESET("w5", size=.7, pos=[0, -1.8, 7.6])], sfx=[["ui_glitch", "w4", 1.0], ["boing", "w4+0.1", .5]])
WED = {"toby": [2.2, -1.2, 40], "luna": [-2.2, -1.2, -40]}
wed = [wear("luna", "veil"), F("toby", "love"), F("luna", "love")]
beat("Year ten. Toby and Luna got married in the back row.", CL, dict(WED, me=[-5.4, 1.2, -25], hazel=[5.4, 1.2, 25]), wed + [F("me", "blank"), F("hazel", "teary"), PO("toby", {"arms.swing": (60, 60)}, "w3", "love"), PO("luna", {"arms.swing": (60, 60)}, "w3", "love"), F("me", "happy", "w5")],
     [S(0, "prop:arch", "medium", 0, "chest"), S("w4+0.1", ["toby", "luna"], "medium", 0, "chest", punch="w6"), S("w9-0.1", ["me", "toby", "luna", "hazel"], "medium", 0, "chest", amount=.2)], props=[pr("wedding_arch", 0, -2.8, 0, "arch")] + WEBS, frames=[fr("arch", [0, -2, 0], [7.8, 2, 8.4]), fr("wide", [0, -1, 0], [11.6, 2, 8.2])], signs=[sign("YEAR 10", .02, pos=[0, -.6, 7.4], size=.75, hide="w4")], sfx=[["sparkle", "w5", .7]], not_shown={"row": "the wedding is at the back of the classroom"})
SHAKE = lambda who: [PO(who, {"arms.swing": (165, 165), "arms.raise": (-20 - 14 * (i % 2), -20 - 14 * (i % 2)), "rarm.twist": 30 * (i % 2)}, .05 + .16 * i) for i in range(6)]
beat("Very quietly.", CL, {"me": [2.7, .8, 10], "hazel": [-2.7, .8, -10]}, [F("me", "joy"), F("hazel", "joy")] + SHAKE("me") + SHAKE("hazel"), [S(0, ["me", "hazel"], "medium", 0, "chest", amount=.3)], props=WEBS, signs=[sign("SILENT CLAPS", .05, pos=[0, -.6, 7.4], size=.55, color=BLU, sfx="ui_pop")])
beat("\"I do,\" he whispered. Start again.", CL, dict(WED, me=[-5.4, 1.2, -25], hazel=[5.4, 1.2, 25]), wed + [F("toby", "talk", .05), F("toby", "shock", "w4"), F("luna", "furious", "w4"), PO("me", "facepalm", "w4", "pain"), PO("hazel", "hands_on_head", "w4", "scream"), PO("luna", "hips", "w4+0.1", "furious"), F("me", "happy"), F("hazel", "happy")],
     [S(0, "toby", "medium", 28, amount=.3), S("w4-0.05", ["me", "toby", "luna", "hazel"], "medium", 0, "chest", kick="w4")], props=[pr("wedding_arch", 0, -2.8, 0, "arch")] + WEBS, frames=[fr("wide", [0, -1, 0], [11.6, 2, 8.4])], signs=[RESET("w4", pos=[0, -.8, 7.4], size=.75)])
beat("Year twenty-five. I'm forty. I have a beard.", CL, pupils(*ALL), sit(*ALL) + old + [wear("me", "finn_beard")] + faces(ALL, "blank") + [F("me", "sad", "w2"), F("me", "smug", "w4"), PO("me", {"rarm.swing": 86, "rarm.twist": 34}, "w5", "smug"), D("me", "look", "w4", turn=14), D("me", "look", "w6", turn=-10)],
     [S(0, list(ROW), "medium", 0, "shoulder", amount=.2), S("w2-0.04", "me", "medium", 8, "shoulder", punch="w3"), S("w4-0.04", "me", "close", -8, punch="w7")], props=desks(*ALL) + WEBS, frames=CLASS, signs=[sign("YEAR 25", .02, pos=[0, -1.8, 7.5], size=.8, hide="w2-0.05"), sign("AGE: 40", "w3", pos=[0, -1.8, 7.0], size=.45, color=ORG, hide="w4-0.05")])
beat("I still don't have a pencil.", CL, {"me": [3.2, .4, 15]}, [wear("me", "finn_beard"), F("me", "sad"), PO("me", "shrug", "w2", "sad"), D("me", "look", "w4", turn=-25)], [S(0, ["me", "prop:pencil"], "medium", 0, amount=.08)], props=[pr("no_pencil", -2.4, -.6, .9, "pencil")] + WEBS, sfx=[["ui_error", "w5", .7]])
TCH = [wear("teacher", "giant_beard"), PO("teacher", "neutral", 0, "blank", pre=True), F("teacher", "blank")]
beat("Mr. Peterson hasn't blinked once.", CL, {"teacher": [0, -2.0, 0]}, TCH, [S(0, "teacher", "medium", 6, "shoulder"), S("w3-0.05", "teacher", "close", 0, amount=.7)], props=[TD, COF] + WEBS, signs=[sign("BLINKS: 0", "w3", pos=[0, -2.0, 7.0], size=.5, color=RED, hide="w9")])
# ---- the minute
beat("But that day, it finally went quiet.", CL, pupils(*ALL), sit(*ALL) + old + [wear("me", "finn_beard")] + faces(ALL, "blank") + look(("me",), 25, "w2") + look(("me",), -25, "w4") + [F("me", "sus", "w2"), F("me", "shock", "w6"), D("me", "look", "w6", turn=0)], [S(0, list(ROW), "medium", 0, "shoulder", amount=.15), S("w4", "me", "medium", 6, "shoulder", punch="w6")], props=desks(*ALL) + WEBS, frames=CLASS)
beat("Ten seconds left. My nose started to itch.", CL, pupils("me"), sit("me") + [wear("me", "finn_beard"), F("me", "worried"), wear("me", "red_nose", "w4"), F("me", "pain", "w4"), PO("me", {"head.tilt": 10}, "w5", "pain"), PO("me", {"head.tilt": -10}, "w7", "terror")], [S(0, "prop:clock", "medium", 0, "shoulder", amount=.04), S("w3", "me", "close", 0, amount=.7, punch="w7")], props=desks("me") + [TIMER("010", 0, 4.0, 2.4, scale=.8, hide="w3-0.03")] + WEBS, sfx=[["wood_knock", 0, .9], ["wood_knock", "w1", .9], ["wood_knock", "w2", .9], ["rise", "w5", .5]])
STR = {"arms.swing": (64, 64), "arms.raise": (14, 14)}
beat("Five. My eyes were watering.", CL, pupils(*ROW), sit(*ROW) + [wear("me", "finn_beard"), wear("toby", "white_beard"), wear("me", "red_nose"), F("me", "teary"), PO("me", STR, "w1", "teary"), F("me", "cry", "w4"), F("toby", "terror"), F("luna", "terror")] + look(("toby",), -35, "w1") + look(("luna",), 35, "w1"), [S(0, "prop:clock", "medium", 0, "shoulder", amount=.04), S("w1-0.03", list(ROW), "medium", 0, "shoulder", amount=.5, punch="w4")], props=desks(*ROW) + [TIMER("005", 0, 4.0, 2.4, scale=.8, hide="w1-0.04")] + WEBS, frames=ROWBOX, sfx=[["wood_knock", 0, 1.0], ["wood_knock", "w2", .8], ["wood_knock", "w4", .8]])
beat("Three. Two. One.", CL, pupils("me"), sit("me") + [wear("me", "finn_beard"), wear("me", "red_nose"), PO("me", STR, 0, "cry", pre=True), F("me", "cry"), F("me", "pain", "w1"), D("me", "look", "w1", nod=-14), PO("me", dict(STR, **{"torso.pitch": -12, "head.nod": -24}), "w1", "pain")],
     [S(0, "prop:clock", "medium", 0, "shoulder", amount=.04), S("w1-0.03", "me", "close", 0, amount=.6, punch="w1"), S("w2-0.03", "prop:clock", "medium", 0, "shoulder", amount=.04)], props=desks("me") + [TIMER("003", 0, 4.0, 2.4, scale=.8, hide="w1-0.04"), TIMER("001", 0, 4.0, 2.4, scale=.8, show="w2-0.04")] + WEBS, signs=[sign("0:02", "w1", pos=[0, -1.8, 7.0], size=.42, color=GRN, hide="w2-0.04", sfx="ui_pop")], sfx=[["wood_knock", 0, 1.0], ["wood_knock", "w1", 1.0], ["wood_knock", "w2", 1.0], ["rise", "w1", .8]])
beat("\"Achoo!\"", CL, pupils(*ALL), sit(*ALL) + old + [wear("me", "finn_beard"), wear("me", "red_nose")] + faces(ALL, "scream") + [D(w, "shock", .04 + .02 * i) for i, w in enumerate(ALL)] + [PO(w, "hands_on_head", .3 + .03 * i, "scream") for i, w in enumerate(ALL)], [S(0, list(ROW), "medium", 0, "shoulder", kick=.06, punch=.3)], props=desks(*ALL) + WEBS + [pr("poof_cloud", 0, 5.0, 2.5, "cloud", path=[[0, 6.5, 1.6, 0, 6.4, 0, .5], [.25, 1.0, 1.2, 30, 7.0, 0, 1.0], [.6, -7, 1.0, 60, 7.6, 0, .6]], hide=.62)], frames=CLASS, sfx=[["whoosh", 0, 1.0], ["cloth", .05, 1.0]])
beat("Everybody looked at me. I shook my head.", CL, pupils(*ROW), sit(*ROW) + [wear("me", "finn_beard"), wear("me", "red_nose"), wear("toby", "white_beard"), F("me", "shock"), F("toby", "furious"), F("luna", "furious")] + look(("toby",), -45, .1) + look(("luna",), 45, .1) + [F("me", "terror", "w3")] + [D("me", "look", t, turn=v) for t, v in (("w5", 24), ("w5+0.22", -24), ("w6", 24), ("w7", -20), ("w7+0.25", 0))],
     [S(0, list(ROW), "medium", 0, "shoulder", amount=.3, punch="w3"), S("w4-0.04", "me", "close", 0)], props=desks(*ROW) + WEBS, frames=ROWBOX, sfx=[["ui_question", "w3", .6]])
beat("Slowly, we all looked at Mr. Peterson.", CL, dict(pupils(*ROW), teacher=[0, 8, 180]), [D("teacher", "hide", 0)] + sit(*ROW) + [wear("me", "finn_beard"), wear("me", "red_nose"), wear("toby", "white_beard")] + faces(ROW, "sus") + look(ROW, 42, "w0+0.2") + faces(ROW, "shock", "w5"), [S(0, list(ROW), "medium", 0, "shoulder", amount=.4, punch="w5")], props=desks(*ROW) + WEBS, frames=ROWBOX)
SNZ = [wear("teacher", "giant_beard"), wear("teacher", "red_nose")]
beat("He wiped his nose. \"Oh no.\"", CL, {"teacher": [0, -2.0, 0]}, SNZ + [F("teacher", "worried"), PO("teacher", {"rarm.swing": 128, "rarm.twist": 40, "head.nod": 8}, "w1-0.1", "worried"), PO("teacher", {"rarm.swing": 128, "rarm.twist": 18, "head.nod": 8}, "w3", "worried"), PO("teacher", "hands_on_head", "w5", "terror"), F("teacher", "terror", "w4")], [S(0, "teacher", "medium", 0, "shoulder", punch="w1"), S("w4-0.05", "teacher", "close", 0, amount=.7)], props=[TD, COF] + WEBS)
beat("Click. The door opened.", CL, {"me": [4.2, -1.4, 20], "luna": [-4.2, -1.4, -20]}, [wear("me", "finn_beard"), F("me", "shock"), F("luna", "shock")] + look(("me",), -40, .1) + look(("luna",), 40, .1) + [PO("me", "both_arms_up", "w3", "joy"), PO("luna", "both_arms_up", "w3+0.05", "joy")],
     [S(0, "prop:way out", "medium", 0, "chest", punch=.15), S("w2", ["me", "prop:exit", "luna"], "medium", 0, "chest", punch="w3")], props=[pr("door_wall", 0, WY, 0, "frame"), leaf("class", WY, [(0, 0), ("w2", 0), ("w3+0.2", -100)]), lock_off("w0", .1)], frames=DOORBOX() + [fr("exit", [0, WY, 0], [4.4, 1, 7.4])], sfx=[["ui_toggle", .08, 1.0], ["metal", .2, 1.0], ["metal", "w2", .7], ["sparkle", "w3", 1.0]])
# ---- free
beat("We ran outside. We cried.", OUT, {"me": [-10, 1.6, -90], "toby": [-14, .4, -90], "luna": [-17.5, 2.0, -90]}, [wear("me", "finn_beard"), wear("toby", "white_beard"), D("me", "run", 0, to=[2.8, 1.6], stop=True), D("toby", "run", 0, to=[-1.0, .4], stop=True), D("luna", "run", 0, to=[-4.8, 1.8], stop=True)] + faces(ROW, "joy") + [D(w, "turn", "w3-0.2", yaw=y) for w, y in (("me", 15), ("toby", 0), ("luna", -15))] + faces(ROW, "sob", "w3") + [PO("me", "both_arms_up", "w3+0.1", "sob"), PO("luna", "hands_on_head", "w3+0.1", "sob")],
     [S(0, "me", "wide", -25, follow=True, amount=.05), S("w3-0.05", ["me", "toby", "luna"], "medium", 0, punch="w4")], life=(0, 0))
beat("Toby hugged a tree.", OUT, {"toby": [1.3, 1.6, 40]}, [wear("toby", "white_beard"), F("toby", "love"), PO("toby", {"arms.swing": (88, 88), "arms.raise": (26, 26), "arms.twist": (30, 30), "head.tilt": 14}, .05, "love"), F("toby", "sob", "w3")], [S(0, "prop:treebox", "medium", 0, "chest", amount=.3, punch="w3")], life=(1, 0), props=[pr("tree", -.3, .4, 0, "tree")], frames=[fr("treebox", [0, 1, 0], [6.6, 2, 8.4])], not_shown={"hugged": "his arms are round the trunk"}, sfx=[["sparkle", "w1", .5]])
HY = -2.0
beat("I walked all the way home and knocked on the door.", HOME, {"me": [9.5, 1.2, 90]}, [wear("me", "finn_beard"), D("me", "walk", 0, to=[3.3, 1.0], stop=True), F("me", "happy"), D("me", "turn", "w6", yaw=68), F("me", "joy", "w7")] + [PO("me", {"rarm.swing": a, "rarm.raise": 0}, t) for t, a in (("w7-0.15", 100), ("w7", 74), ("w7+0.14", 100), ("w7+0.26", 74), ("w7+0.4", 100), ("w7+0.52", 74))],
     [S(0, "me", "medium", 50, follow=True, amount=.05), S("w6", "prop:porch", "medium", 0, "chest", punch="w10")], life=(1, 0), props=door("home", HY, lock=False), frames=[fr("porch", [1.2, HY + 1, 0], [8.4, 2, 8.6])], sfx=[["wood_knock", "w7", 1.0], ["wood_knock", "w7+0.26", 1.0], ["wood_knock", "w7+0.52", 1.0]])
OPEN = [pr("door_wall_home", 0, HY, 0, "frame"), leaf("home", HY, [(0, -100)])]
beat("Mom opened it.", HOME, {"mom": [0, HY - .9, 0], "me": [4.3, .7, 45]}, [wear("me", "finn_beard"), F("me", "joy"), F("mom", "blank"), F("mom", "shock", "w2")], [S(0, "prop:porch", "medium", 0, "chest", punch="w1+0.2")], props=[OPEN[0], leaf("home", HY, [(0, 0), (.08, 0), ("w1+0.15", -100)])], frames=[fr("porch", [1.6, HY + 1, 0], [9.0, 2, 8.6])], sfx=[["wood_knock", .1, .6], ["whoosh", .1, .5]])
MOM = {"mom": [0, HY + .6, 0]}
beat("She was eighty.", HOME, MOM, [F("mom", "sus"), D("mom", "look", "w1", turn=14)], [S(0, "mom", "medium", 6, punch="w2")], props=OPEN, signs=[sign("AGE: 80", "w2", pos=[0, HY + 1.0, 6.9], size=.5, color=ORG)])
beat("\"You're twenty-five years late,\" she said. \"Explain.\"", HOME, dict(MOM, me=[4.4, 1.6, 45]), [wear("me", "finn_beard"), F("mom", "furious"), D("mom", "point", .1, xy=[4.4, 3.5], face="furious"), F("me", "worried"), PO("mom", "hips", "w4", "furious"), F("mom", "evil", "w6")], [S(0, ["mom", "me"], "medium", 0, punch="w1"), S("w4", "mom", "medium", 8), S("w6-0.05", "mom", "close", 0, amount=.5, punch="w6")], props=OPEN)
beat("I didn't know what to say.", HOME, {"me": [1.6, 2.0, 10]}, [wear("me", "finn_beard"), F("me", "worried"), D("me", "look", .1, turn=20), D("me", "look", "w3", turn=-20), PO("me", "shrug", "w5", "terror")], [S(0, "me", "medium", 6, amount=.4, punch="w5")], props=OPEN)
beat("She folded her arms.", HOME, dict(MOM, me=[4.4, 1.6, 45]), [wear("me", "finn_beard"), F("mom", "smug"), PO("mom", "hips", 0, "smug", pre=True), PO("mom", "arms_crossed", "w1", "evil"), F("me", "worried"), F("me", "terror", "w2"), D("me", "shock", "w3")], [S(0, ["mom", "me"], "medium", 0, punch="w1+0.1"), S("w3-0.05", "me", "close", 14)], props=OPEN)
beat("\"I'll wait.\"", HOME, MOM, [PO("mom", "arms_crossed", 0, "evil", pre=True), F("mom", "evil")], [S(0, "mom", "close", 0, amount=.9, punch="w1")], props=OPEN, sfx=[["rise", 0, .8]])
beat("Click.", HOME, {"me": [0, HY - 1.3, 0]}, [wear("me", "finn_beard"), F("me", "scream"), PO("me", {"arms.swing": (150, 150), "arms.raise": (4, 4)}, 0, "scream", pre=True)], [S(0, "prop:way out", "medium", 0, kick=.14, amount=.4)], props=door("home", HY, lock=False) + [lock_in(.16, HY)], frames=[fr("way out", [0, HY, 0], [6.4, 1, 8.2])], sfx=SLAM(.14))

cast = dict(me="finn", toby="toby", luna="luna", blaze="blaze", hazel="hazel", teacher="mr_pickett", mom="elena_old", kid="cody", os="oscar", maya="sunny", grown="principal_stone", dolly="miss_dolly", walt="old_walt")
p = os.path.join(R, "bounce", "clips", "ill_wait")
want = open(os.path.join(p, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
# captions sit low, off the faces; higher over the big clocks and in the Room 12 window
LOW = .74
def cap(b):
    """Clock shots put the caption above the digits (the shot times are "wN-0.03" or 0)."""
    out = []
    for s in b["shots"]:
        f = s["on"]
        t = s["at"]; w = int(str(t).split("w")[1].split("-")[0].split("+")[0]) if "w" in str(t) else 0
        out.append(["w%d" % w, .61 if "prop:clock" in json.dumps(f) else LOW])
    return out
for b in B:
    if "prop:clock" in json.dumps(b["shots"]): b["caption_y"] = cap(b)
B[4]["caption_y"] = B[5]["caption_y"] = .58
B[47]["caption_y"] = .8
for q in (os.path.join(p, "plan.json"), os.path.join(R, "scripts", "ill_wait_plan.json")):
    json.dump(dict(title="I'll Wait", caption_y=LOW, cast=cast, beats=B), open(q, "w"), indent=1)
print(len(B), "beats")
