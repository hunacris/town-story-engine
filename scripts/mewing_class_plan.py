"""Writes the scene plan for "Keep Mewing" -> bounce/clips/mewing_class/plan.json"""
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

import re
def plus(t, d):
    """"w3+0.2" or seconds, moved by d."""
    if not isinstance(t, str): return round(t + d, 3)
    m = re.match(r"(w\d+)([+-][\d.]+)?$", t)
    return "%s%+.3f" % (m[1], float(m[2] or 0) + d)
ROOF, SPACE = "school_roof", "space"
SX = dict(me=(0, 0), luna=(-4.4, 0), blaze=(4.4, 0), toby=(0, 0), hazel=(-2.6, -5.0), os=(2.6, -5.0), maya=(0, 0))
def pupils(*who): return {w: [SX[w][0], SX[w][1] - 1.9, 0] for w in who}
def sit(*who): return [D(w, "sit", on=dict(x=SX[w][0], y=SX[w][1] - 1.9, yaw=0, h=1.6), pre=True) for w in who]
def desks(*who): return [pr("pupil_desk", SX[w][0], SX[w][1], 0, "table%d" % i) for i, w in enumerate(who)]
def chairs(*who): return [pr("eject_chair", SX[w][0], SX[w][1] - 1.9, 0, "seat%d" % i) for i, w in enumerate(who)]
def launch(who, t, x=None, y=None, face="scream"):
    """The ejector: chair and pupil shoot up, the spring stays. -> (do, props)"""
    if x is None: x, y = SX[who][0], SX[who][1] - 1.9
    ks = [[0, x, y, 0, 0, 0]] + [[plus(t, u), x, y, 0, 7 * u + 34 * u * u, 0] for u in (0, .08, .16, .24, .34, .46, .6, .8)]
    if t == 0: ks = ks[1:]
    return [D(who, "launch", t, face=face)], [pr("eject_chair", x, y, 0, "chair", path=ks), pr("eject_spring", x, y, 0, "spring", show=plus(t, .04))]
faces = lambda who, f, at=0: [F(w, f, at) for w in who]
look = lambda who, turn, at=.05, nod=0: [D(w, "look", at, turn=turn, nod=nod) for w in who]
SHH = {"rarm.swing": 103, "rarm.twist": 36, "head.nod": 2}
TRACE = {"rarm.swing": 112, "rarm.twist": 20, "rarm.raise": -6, "head.turn": -14, "head.nod": -6}
MOUTH = {"rarm.swing": 103, "rarm.twist": 38, "larm.swing": 40, "larm.raise": 5, "head.nod": 2}
CHIN_I, CHIN_B, SPUD = wear("insp", "chin_insp"), wear("blaze", "chin_blaze"), wear("me", "potato_jaw")
ROW = ("luna", "me", "blaze"); ALL = ROW + ("hazel", "os")
ROWBOX = [fr("row", [0, -1.2, 1.4], [12.4, 3, 5.0])]
TALL = [fr("tall", [0, -1.2, .4], [10.4, 3, 9.8])]
TD = pr("study_desk", 0, 0, 0, "teacher desk")
WH = lambda t, g=.8: ["whistle", t, g]
HB = [fr("hatchbox", [0, -3.0, 0], [7.4, 4, 9.0]), fr("sky", [0, -3.0, 0], [8.4, 4, 13.0])]
HX, HY = 0, -3.0
def hatch(keys):
    """Roof hatch; keys = [(time, how far open in degrees)]"""
    return [pr("roof_hatch", HX, HY, 0, "hatch"), pr("hatch_lid", HX, HY - 2.8, 1.05, "lid", path=[[t, HX, HY - 2.8, 0, 1.05, a] for t, a in keys])]
VM = {n: "nobody says it out loud" for n in ()}

# ---- the rule
do, p = launch("maya", .12)
beat("In this town, if you stop mewing in class,", CL, pupils("luna", "maya", "blaze"), sit("luna", "maya", "blaze") + [F("maya", "joy"), PO("maya", "both_arms_up", 0, "joy", pre=True), CHIN_B] + do + faces(("luna", "blaze"), "mew") + faces(("luna", "blaze"), "mew_shock", .3) + [D("luna", "look", .35, turn=-20, nod=-24), D("blaze", "look", .4, turn=20, nod=-24), PO("luna", SHH, "w6", "mew"), PO("blaze", TRACE, "w6+0.15", "mew")],
     [S(0, "prop:tall", "medium", 0, "chest", kick=.14), S("w5-0.05", ["luna", "blaze"], "medium", 0, "shoulder", punch="w8")], props=desks("luna", "maya", "blaze") + chairs("luna", "blaze") + p, frames=TALL + ROWBOX, sfx=[["boing", .12, 1.0]])
beat("you get expelled. Through the roof.", ROOF, {"maya": [HX, HY, 0]}, [D("maya", "hide", 0), D("maya", "show", "w3+0.05"), D("maya", "launch", "w3+0.05", v=9, acc=6), F("maya", "scream")],
     [S(0, "prop:hatchbox", "medium", 0, "chest", amount=.2), S("w3-0.08", "prop:sky", "medium", 0, "ground", kick="w3")], frames=HB, props=hatch([(0, 0), ("w1", 0), ("w1+0.08", 9), ("w1+0.16", 0), ("w2", 0), ("w2+0.08", 14), ("w2+0.18", 0), ("w3-0.04", 0), ("w3+0.08", 112), ("w3+0.2", 98), ("w3+0.3", 104)]),
     signs=[sign("EXPELLED", "w2", pos=[HX, HY + 1.5, 5.4], size=.75, color=RED, sfx="punch", hide="w3-0.08")], sfx=[["metal", "w1", .8], ["metal", "w2", 1.0], ["metal_heavy", "w3", 1.0], ["whoosh", "w3", 1.0]])
beat("Mewing means mouth shut, jaw sharp, no talking.", CL, pupils("luna", "me", "blaze"), sit(*ROW) + [CHIN_B, SPUD] + faces(ROW, "mew") + [PO("luna", SHH, "w2", "mew"), PO("blaze", TRACE, "w4", "mew"), PO("luna", MOUTH, "w6", "mew"), PO("me", MOUTH, "w6+0.08", "mew"), PO("blaze", MOUTH, "w6+0.16", "mew")],
     [S(0, "luna", "medium", 8, "shoulder", punch="w3"), S("w4-0.04", "blaze", "close", -8, punch="w5"), S("w6-0.04", list(ROW), "medium", 0, "shoulder")], props=desks(*ROW) + chairs(*ROW), frames=ROWBOX, signs=[sign("SHH", "w2", over="luna", z=6.7, size=.7, color=BLU, hide="w4-0.05"), sign("NO TALKING", "w6", pos=[0, -1.8, 7.3], size=.7, color=RED)], sfx=[["sparkle", "w5", .8]])
beat("So attendance takes four hours.", CL, {"crump": [0, -2.0, 0]}, [D("crump", "hold", 0, item="clipboard", until=9), F("crump", "mew_sad"), D("crump", "look", "w2", turn=16, nod=6), F("crump", "sleep", "w4")], [S(0, "crump", "medium", 6, "shoulder"), S("w3-0.05", ["crump", "prop:clock"], "medium", 0, "chest", punch="w4")], props=[TD, pr("timer_4", 0, .1, 5.9, "clock", scale=.62, show="w3-0.05")])
UP = lambda s=1: {"rarm.swing": 172, "rarm.raise": 6 * s, "head.nod": -8}
beat("Nobody can say \"here.\"", CL, pupils(*ALL), sit(*ALL) + [CHIN_B, SPUD] + faces(ALL, "mew_shock") + [PO(w, UP(1 if (i + j) % 2 else -2), .03 + .22 * j + .04 * i, "mew_shock") for i, w in enumerate(ALL) for j in range(6)], [S(0, list(ROW), "medium", 0, "shoulder", punch="w3"), S("w3", "me", "close", 6)], props=desks(*ALL) + chairs(*ALL), frames=[fr("row", [0, -1.2, 1.4], [12.4, 3, 6.4])], signs=[sign("MMMF!", "w1", pos=[0, -4.6, 8.8], size=.8, color=GOLD, sfx="ui_pop")])
do, p = launch("toby", "w3+0.42")
beat("On Tuesday, Toby yawned.", CL, pupils("toby", "hazel", "os"), sit("toby", "hazel", "os") + [F("toby", "sleep"), F("toby", "yawn", "w2+0.2"), PO("toby", {"arms.swing": (160, 160), "arms.raise": (24, 24), "head.nod": -16}, "w2+0.25", "yawn")] + do + faces(("hazel", "os"), "mew") + faces(("hazel", "os"), "mew_shock", "w3"), [S(0, "toby", "medium", 6, "shoulder", punch="w2+0.2"), S("w3+0.3", "prop:tall", "medium", 0, "chest", kick="w3+0.42")], props=desks("toby", "hazel", "os") + chairs("hazel", "os") + p, frames=TALL, signs=[sign("TUESDAY", .05, pos=[0, -3.4, 7.4], size=.6, color=GRN, hide="w3+0.3")], sfx=[["boing", "w3+0.42", 1.0]])
beat("He's still going up.", SPACE, {"toby": [0, 0, 0]}, [D("toby", "zmove", 0, **{"from": -9, "to": 1.0, "dur": 1.3}), F("toby", "yawn"), F("toby", "mew_shock", "w2"), D("toby", "float", 0, amp=.7)], [S(0, "prop:orbit", "medium", 0, "chest", amount=.1)], frames=[fr("orbit", [0, 0, 0], [6.4, 2, 7.4])], signs=[sign("DAY 6", "w2", pos=[0, -1.5, 9.0], size=.9, color=GOLD)])
# ---- rule two
beat("And it counts for everybody in the room. Even teachers.", CL, {"crump": [-4.6, .3, -14], "os": [4.6, .3, 14]}, [F("crump", "mew"), F("os", "mew"), PO("crump", {"rarm.raise": 78, "head.turn": -20}, "w2", "mew"), PO("os", TRACE, "w4", "mew"), F("crump", "mew_shock", "w8"), PO("crump", "hands_on_face", "w8+0.1", "mew_shock")], [S(0, ["crump", "prop:board", "os"], "medium", 0, "chest", amount=.2, punch="w4"), S("w5-0.05", "prop:board", "medium", 0, "chest", amount=.2), S("w8-0.05", "crump", "medium", -8, "shoulder", punch="w9")], props=[pr("mew_board", 0, -2.6, 0, "board", scale=.92)], sfx=[["ding", "w4", .7]])
do, p = launch("joy", "w5+0.5", 0, -2.0)
beat("Our last one said \"good morning.\"", CL, {"joy": [0, -2.0, 0], "luna": [-4.8, .4, -30], "blaze": [4.8, .4, 30]}, [D("joy", "sit", on=dict(x=0, y=-2.0, yaw=0, h=1.6), pre=True), CHIN_B, F("joy", "happy"), D("joy", "wave", "w2", face="happy"), F("joy", "talk", "w4"), F("joy", "joy", "w5")] + do + faces(("luna", "blaze"), "mew") + faces(("luna", "blaze"), "mew_shock", "w4"), [S(0, "joy", "medium", 6, "shoulder", punch="w4"), S("w5+0.3", "prop:tall", "medium", 0, "chest", kick="w5+0.5")], props=[TD] + p, frames=TALL, sfx=[["boing", "w5+0.5", 1.0]])
beat("We miss her.", CL, {"luna": [-3.6, .9, -14], "blaze": [3.6, .9, 14]}, [CHIN_B, F("luna", "mew_sad"), F("blaze", "mew_sad"), D("luna", "hold", 0, item="bouquet")] + look(("luna", "blaze"), 0, "w1", 14), [S(0, ["luna", "prop:spring", "blaze"], "medium", 0, "chest", amount=.2)], props=[pr("eject_spring", 0, -1.6, 0, "spring")])
# ---- Finn
beat("I'm Finn. My jaw is shaped like a potato.", CL, {"me": [0, 0, 0], "hazel": [-6.4, -4.4, -20], "os": [6.4, -4.4, 20]}, [SPUD, F("me", "mew"), D("me", "wave", .1, face="mew"), D("me", "hold", "w5-0.1", item="potato"), PO("me", {"rarm.swing": 96, "rarm.raise": -16, "rarm.twist": 8}, "w5+0.05", "mew"), F("hazel", "mew"), F("os", "mew"), F("me", "mew_sad", "w8")], [S(0, "me", "medium", 6), S("w2-0.05", "me", "close", 0, amount=.4), S("w5-0.1", "me", "medium", -12, "shoulder", punch="w8")], signs=[sign("FINN", "w1", over="me", z=7.2, size=.7, color=ORG, hide="w2-0.05")], sfx=[["boing", "w8", .7]])
# ---- the inspector
beat("On Monday, the jawline inspector came.", CL, {"insp": [0, WY - 2.2, 0], "luna": [-3.9, .2, -20], "blaze": [3.9, .2, 20]}, [CHIN_I, CHIN_B, F("insp", "mew"), D("insp", "walk", "w1", to=[0, -.4]), PO("insp", "hips", "w4", "mew"), F("luna", "mew_shock"), F("blaze", "mew_shock")], [S(0, "prop:way out", "medium", 0, "chest", punch=.3), S("w3-0.05", "insp", "medium", 8, "ground"), S("w4+0.05", ["luna", "insp", "blaze"], "medium", 0, "chest", punch="w5")],
     props=[pr("door_wall", 0, WY, 0, "frame"), leaf("class", WY, [(0, 0), (.12, 0), (.3, -104), (.42, -94)])], frames=DOORBOX(), signs=[sign("INSPECTOR", "w4+0.05", over="insp", z=8.0, size=.65, color=RED, sfx="punch")], sfx=[["wood_knock", .28, 1.0], ["metal_heavy", .28, .6]])
CUT = "w9+0.1"
beat("He has a whistle, and a chin that can cut cheese.", CL, {"insp": [0, -1.75, 0]}, [CHIN_I, F("insp", "mew"), D("insp", "hold", 0, item="whistle", until="w4-0.1"), D("insp", "look", "w4", turn=22), D("insp", "look", "w6", turn=-22), D("insp", "look", "w8", turn=0, nod=-22), PO("insp", {"torso.pitch": 34, "head.nod": 26, "arms.swing": (-20, -20)}, CUT, "mew")], [S(0, "insp", "medium", 8, "shoulder", punch="w3"), S("w4-0.05", "insp", "close", 0, amount=.4), S("w8-0.1", "prop:chop", "medium", 0, "shoulder", kick="w9+0.2")],
     props=[dict(TD, show="w8-0.1"), pr("cheese_l", 0, .1, 3.05, "cheese", scale=.85, show="w8-0.1", path=[[0, 0, .1, 0, 3.05, 0], ["w9+0.2", 0, .1, 0, 3.05, 0], ["w9+0.4", -1.1, .2, 14, 3.05, 0]]), pr("cheese_r", 0, .1, 3.05, "cheese", scale=.85, show="w8-0.1", path=[[0, 0, .1, 0, 3.05, 0], ["w9+0.2", 0, .1, 0, 3.05, 0], ["w9+0.4", 1.1, .2, -14, 3.05, 0]])], frames=[fr("chop", [0, -.8, 1.9], [6.2, 2, 5.2])], sfx=[["wood_knock", "w9+0.2", 1.0], ["punch", "w9+0.2", .8], ["sparkle", "w5", .6]])
MEAS = {"rarm.swing": 92, "rarm.raise": -2}
beat("He checked Blaze. Ten. His chin popped a balloon.", CL, {"insp": [-2.3, 0, -58], "blaze": [2.3, .3, 20]}, [CHIN_I, CHIN_B, F("insp", "mew"), F("blaze", "mew"), D("insp", "hold", 0, item="ruler", until="w3-0.45"), D("insp", "turn", "w3-0.3", yaw=0), D("insp", "hold", "w3-0.08", item="card_10"), PO("insp", {"rarm.swing": 88, "rarm.raise": -4}, "w3", "mew"), D("blaze", "look", "w4", turn=0, nod=-10), PO("blaze", "hips", "w4", "mew"), D("blaze", "look", "w6-0.1", nod=16), D("blaze", "turn", "w4-0.2", yaw=0)],
     [S(0, ["insp", "blaze"], "medium", 0, "chest", punch="w2"), S("w3-0.1", "insp", "medium", 0, "shoulder", punch="w3"), S("w4-0.05", "blaze", "medium", 0, "shoulder", punch="w6")], props=[pr("balloon", 6.0, 1.6, 1.0, "balloon", show="w4-0.05", hide="w6+0.05", path=[[0, 5.6, 1.5, 0, .2, 0], ["w4-0.05", 5.0, 1.5, 0, .2, 0], ["w6", 2.6, 1.3, 0, .35, 0]]), pr("balloon_bits", 2.6, 1.7, .5, "bits", show="w6+0.05", hide="w6+0.3", path=[["w6+0.05", 2.6, 1.7, 0, .9, 0, .75], ["w6+0.3", 2.6, 1.8, 0, .2, 0, 1.15]])], sfx=[["ding", "w3", 1.0], ["punch", "w6+0.05", 1.0], ["ui_pop", "w6+0.05", 1.0]])
TWO = {"insp": [-2.2, 0, -58], "me": [2.2, .3, 20]}
beat("Then he checked me. He measured my chin.", CL, TWO, [CHIN_I, SPUD, F("insp", "mew"), F("me", "mew_shock"), D("insp", "hold", 0, item="ruler"), PO("insp", dict(MEAS, **{"torso.pitch": 14}), "w5", "mew"), D("me", "look", "w4", turn=12), F("me", "mew_sad", "w6")], [S(0, ["insp", "me"], "medium", 0, "chest", punch="w3"), S("w4-0.05", "me", "close", -10, amount=.4, punch="w7")])
beat("He turned the ruler around. He measured again.", CL, TWO, [CHIN_I, SPUD, F("insp", "mew_shock"), F("me", "mew_sad"), D("insp", "turn", 0, yaw=0), PO("insp", {"arms.swing": (72, 72), "arms.raise": (-14, -14), "head.nod": 10}, 0, "mew_shock", pre=True), D("insp", "turn", "w5-0.2", yaw=-58), D("insp", "hold", "w5", item="ruler"), PO("insp", dict(MEAS, **{"torso.pitch": 24, "head.nod": -6}), "w6", "mew_shock"), PO("me", "shrug", "w7", "mew_sad")],
     [S(0, ["insp", "prop:ruler"], "medium", 0, "shoulder", punch="w4"), S("w5-0.05", ["insp", "me"], "medium", 0, "chest", punch="w7")], props=[pr("ruler", -2.2, 1.9, 1.2, "ruler", hide="w5-0.05", path=[[0, -2.2, 1.9, 0, 1.2, 0], ["w1", -2.2, 1.9, 0, 1.2, 0], ["w2+0.1", -2.2, 1.9, 180, 1.2, 0], ["w4", -2.2, 1.9, 360, 1.2, 0], ["w4+0.3", -2.2, 1.9, 540, 1.2, 0]])], sfx=[["whoosh", "w1", .8]])
beat("Two.", CL, {"insp": [0, 0, 0]}, [CHIN_I, F("insp", "mew_shock"), D("insp", "hold", 0, item="card_2")], [S(0, "insp", "medium", 0, "shoulder", kick=.06)], sfx=[["ui_error", .05, 1.0], ["punch", .05, .8]])
beat("But my mouth was shut. I was safe.", CL, pupils(*ROW), sit(*ROW) + [SPUD, CHIN_B, F("me", "mew"), PO("me", SHH, "w2", "mew"), F("luna", "mew"), F("blaze", "mew"), PO("me", "hands_on_head", "w5", "mew"), PO("luna", "both_arms_up", "w7", "mew")], [S(0, "me", "close", 6, amount=.4, punch="w4"), S("w5-0.05", list(ROW), "medium", 0, "shoulder", punch="w7")], props=desks(*ROW) + chairs(*ROW), frames=ROWBOX, signs=[sign("SAFE", "w7", over="me", z=6.9, size=.9, color=GRN)])
CP = [[0, -4.0, -2.0, 0, 0, 0]] + [[.12 * i, -4.0 + .37 * i, -2.0, 5 * (-1) ** i, .16 * (i % 2), 0] for i in range(1, 14)]
beat("Then a cat walked in.", CL, {}, [], [S(0, "prop:catwalk", "medium", 0, "chest", amount=.15, punch="w3+0.1")], props=[pr("cat", -4.0, -2.0, 0, "cat", path=CP), pr("door_wall", 0, WY, 0, "frame"), leaf("class", WY, [(0, -96)])], frames=[fr("catwalk", [0, -2.0, 0], [5.4, 2, 6.4])], signs=[sign("MEW", "w3", pos=[.6, -1.9, 4.6], size=.7, color=ORG, sfx="ui_question")])
beat("I'm allergic to cats.", CL, pupils("me", "luna", "blaze"), sit(*ROW) + [SPUD, CHIN_B, F("me", "mew_shock"), F("luna", "mew"), F("blaze", "mew"), wear("me", "red_nose", "w2+0.3"), D("me", "look", .1, turn=20), PO("me", {"head.tilt": 9, "head.turn": 0}, "w3", "mew_sad")], [S(0, "me", "medium", 6, "shoulder"), S("w3-0.05", "me", "close", 0, punch="w3+0.1")], props=desks(*ROW) + chairs(*ROW), sfx=[["boing", "w2+0.3", .8]])
NOSE = {"rarm.swing": 112, "rarm.twist": 38, "head.nod": 4}
beat("I held my nose. My eyes watered.", CL, pupils("me", "luna", "blaze"), sit(*ROW) + [SPUD, CHIN_B, wear("me", "red_nose"), F("me", "mew_shock"), PO("me", NOSE, "w1", "pain"), F("me", "teary", "w4"), F("me", "cry", "w6"), PO("me", {"arms.swing": (64, 64), "head.nod": -16}, "w5", "teary"), F("luna", "mew"), F("blaze", "mew"), F("luna", "mew_shock", "w4"), F("blaze", "mew_shock", "w4")] + look(("luna",), -40, "w4") + look(("blaze",), 40, "w4"), [S(0, "me", "medium", 6, "shoulder", punch="w3"), S("w4-0.05", list(ROW), "medium", 0, "shoulder", amount=.5, punch="w6")], props=desks(*ROW) + chairs(*ROW), frames=ROWBOX, sfx=[["rise", "w5", .8]])
CLOUD = pr("poof_cloud", 0, 2.4, 2.5, "cloud", path=[[0, 0, .6, 0, 3.4, 0, .3], [.2, -2.4, 1.6, 30, 3.6, 0, .9], [.5, -5.6, 1.8, 60, 5.6, 0, 1.0]], hide=.55)
beat("\"ACHOO!\"", CL, pupils(*ALL), sit(*ALL) + [SPUD, CHIN_B, wear("me", "red_nose"), F("me", "scream"), PO("me", {"head.nod": 24, "arms.swing": (70, 70), "arms.raise": (30, 30)}, .03, "scream")] + faces(ALL[:1] + ALL[2:], "mew_shock") + [PO(w, "hands_on_head", .15 + .05 * i, "mew_shock") for i, w in enumerate(("luna", "blaze", "hazel", "os"))], [S(0, "me", "medium", 0, "shoulder", kick=.06, punch=.3)], props=desks(*ALL) + chairs(*ALL) + [CLOUD], frames=ROWBOX, sfx=[["whoosh", 0, 1.0], ["boing", .3, .8]])
# ---- the jaw
JP = [["w1-0.04", 0, -1.45, 0, 3.0, 0], ["w1+0.2", 0, -.9, 0, 3.9, -12], ["w2+0.2", 0, -.3, 20, 4.3, -30], ["w3", 0, 0, 30, 4.0, -20], ["w4", 0, .1, 0, 2.88, 0], ["w4+0.12", 0, .1, 0, 3.35, 8], ["w4+0.25", 0, .1, 0, 2.88, 0], ["w7-0.02", 0, .1, 0, 2.88, 0], ["w8", -.8, .2, -40, 4.6, 40], ["w8+0.2", -2.2, .3, -120, 5.1, 160], ["w8+0.42", -4.0, .2, -180, 2.88, 360], ["w8+0.55", -4.3, .2, -200, 3.4, 380], ["w8+0.7", -4.4, .2, -200, 2.88, 360]]
beat("My jaw dropped. It hit the desk. It bounced.", CL, pupils(*ROW), sit(*ROW) + [CHIN_B, wear("me", "potato_jaw", until="w1"), F("me", "scream"), F("me", "shock", "w1"), D("me", "look", "w3", nod=14), F("luna", "mew_shock"), F("blaze", "mew_shock"), PO("me", {"arms.swing": (60, 60), "arms.raise": (40, 40)}, "w1+0.1", "shock"), D("luna", "look", "w8", turn=-20), D("luna", "look", "w8+0.4", turn=0, nod=18), D("blaze", "look", "w8", turn=30)], [S(0, "me", "medium", 0, "shoulder", punch="w1"), S("w3-0.05", "prop:landing", "medium", 0, "chest", kick="w4"), S("w7-0.1", list(ROW), "medium", 0, "shoulder", punch="w8+0.42")],
     props=desks(*ROW) + chairs(*ROW) + [pr("loose_jaw", 0, -1.45, 3.0, "jaw", show="w1", path=JP)], frames=[fr("row", [0, -1.2, 1.4], [12.4, 3, 5.0]), fr("landing", [0, -.8, 1.8], [4.6, 2, 4.0])], sfx=[["ui_pop", "w1", 1.0], ["wood_knock", "w4", 1.0], ["thud", "w4", 1.0], ["boing", "w8", 1.0], ["wood_knock", "w8+0.42", 1.0]])
beat("Everybody gasped. Through their noses.", CL, pupils("luna", "me", "blaze", "hazel", "os"), sit(*ALL) + [CHIN_B, F("me", "shock"), F("me", "worried", "w2")] + faces(("luna", "blaze", "hazel", "os"), "mew_shock") + [D(w, "shock", .15 + .06 * i) for i, w in enumerate(("luna", "blaze", "hazel", "os"))] + [PO("blaze", {"head.nod": -20, "arms.raise": (20, 20)}, "w2", "mew_shock"), PO("blaze", {"head.nod": 4, "arms.raise": (4, 4)}, "w4+0.1", "mew")], [S(0, list(ROW), "medium", 0, "shoulder", punch=.2), S("w2-0.05", "blaze", "close", 0, "shoulder", amount=.4, punch="w4")], props=desks(*ALL) + chairs(*ALL) + [pr("loose_jaw", -4.4, .2, 2.88, "jaw", yaw=160)], frames=ROWBOX, signs=[sign("*SNIFF*", "w2", over="blaze", z=8.3, size=.5, color=BLU, sfx="ui_scratch")])
BLOW = {"arms.raise": (26, 26), "arms.swing": (-14, -14), "torso.pitch": -7, "head.nod": 0}
beat("The inspector blew his whistle.", CL, {"insp": [0, 0, 0]}, [CHIN_I, F("insp", "mew"), D("insp", "hold", 0, item="whistle", until="w2-0.1"), wear("insp", "whistle_mouth", "w2-0.1"), F("insp", "blow", "w2-0.1"), PO("insp", BLOW, "w2", "blow")], [S(0, "insp", "medium", 6, "shoulder"), S("w2-0.1", "insp", "close", 0, amount=.6, kick="w2")], sfx=[WH("w2-0.02", .9)])
beat("The roof opened.", ROOF, {}, [], [S(0, "prop:hatchbox", "medium", 0, "chest", kick="w1+0.2", amount=.3)], frames=HB, props=hatch([(0, 0), ("w1", 0), ("w1+0.25", 114), ("w1+0.38", 98), ("w1+0.5", 104)]), sfx=[["metal_heavy", "w1+0.2", 1.0], ["fire_alarm", 0, .35], ["whoosh", "w1", .8]], signs=[sign("READY", "w2", pos=[HX, HY + 1.5, 5.6], size=.7, color=RED, sfx="ui_error")])
SK = [[.07 * i, .13 * (-1) ** i, -1.9, 4 * (-1) ** (i // 2), .1 * (i % 2), 0] for i in range(26)]
SHAFT = pr("light_shaft", 0, -4.6, 0, "light")
beat("My chair started shaking.", CL, {"me": [0, -1.9, 0], "luna": [-4.8, -.3, -35], "blaze": [4.8, -.3, 35]}, [D("me", "sit", on=dict(x=0, y=-1.9, yaw=0, h=1.6), pre=True), CHIN_B, F("me", "terror")] + [PO("me", {"torso.roll": 5 * (-1) ** i, "head.tilt": -6 * (-1) ** i, "arms.swing": (35, 35), "arms.raise": (20, 20)}, .05 + .11 * i, "terror" if i > 5 else "scream") for i in range(14)] + [F("luna", "mew_shock"), F("blaze", "mew_shock"), PO("luna", "hands_on_head", "w2", "mew_shock")], [S(0, "me", "medium", 0, "chest", amount=.3), S("w2", ["luna", "me", "blaze"], "medium", 0, "chest", amount=.3, punch="w3")], props=[pr("eject_chair", 0, -1.9, 0, "chair", path=SK), SHAFT], sfx=[["metal", .05, .8], ["metal", "w1", .8], ["metal", "w2", .8], ["metal", "w3", 1.0], ["rise", "w3", .8]])
beat("That's when I realized.", CL, {"me": [0, -1.9, 0]}, [D("me", "sit", on=dict(x=0, y=-1.9, yaw=0, h=1.6), pre=True), F("me", "shock"), F("me", "sus", "w1+0.2"), D("me", "look", "w1", turn=16), F("me", "grin", "w3")], [S(0, "me", "close", 0, amount=.8, punch="w3")], props=[pr("eject_chair", 0, -1.9, 0, "chair"), SHAFT], sfx=[["ding", "w3", 1.0]])
INB = [CHIN_I, wear("insp", "whistle_mouth"), F("insp", "blow"), PO("insp", BLOW, 0, "blow", pre=True)]
beat("You can't blow a whistle with your mouth shut.", CL, {"insp": [0, 0, 0]}, [q for q in INB] + [wear("insp", "mouth_ring", "w7")], [S(0, "insp", "medium", 14, "shoulder", punch="w4"), S("w5-0.05", "insp", "close", 0, amount=.4, kick="w7")], signs=[sign("OPEN!", "w7", over="insp", z=6.9, size=.45, color=RED, sfx="ui_error")], sfx=[WH(.05, .3)])
d1, p1 = launch("toby", "w1", -4.6, -2.4); d2, p2 = launch("maya", "w3+0.1", 4.6, -2.4); d3, p3 = launch("os", "w5+0.1", -4.6, -2.4)
YR = lambda n, a, h=None: sign("YEAR %d" % n, a, pos=[0, -1.6, 8.4], size=.75, color=GOLD, sfx="ui_pop", **({"hide": h} if h else {}))
beat("He'd been breaking the rule for nine years.", CL, {"insp": [0, .4, 0], "toby": [-4.6, -2.4, 0], "maya": [4.6, -2.4, 0], "os": [-4.6, -2.4, 0]}, INB + [D(w, "sit", on=dict(x=x, y=-2.4, yaw=0, h=1.6), pre=True) for w, x in (("toby", -4.6), ("maya", 4.6), ("os", -4.6))] + faces(("toby", "maya", "os"), "scream") + d1 + d2 + d3 + [D("os", "hide", 0), D("os", "show", "w4"), PO("insp", dict(BLOW, **{"head.turn": 24}), "w3", "blow"), PO("insp", dict(BLOW, **{"head.turn": -24}), "w5", "blow")],
     [S(0, "prop:years", "medium", 0, "chest", amount=.2, kick="w1"), S("w5", "prop:years", "medium", 0, "ground", kick="w5+0.1")], props=p1 + p2 + p3[:0], frames=[fr("years", [0, -1, 0], [11.6, 3, 9.6])], signs=[YR(1, .03, "w3"), YR(5, "w3", "w6"), YR(9, "w6")], sfx=[WH("w1-0.05", .5), WH("w3", .5), WH("w5", .5)])
beat("Nobody told him. Because nobody could talk.", CL, {"insp": [0, -1.2, 0], "luna": [-4.4, .5, -25], "blaze": [4.4, .5, 25]}, INB + [CHIN_B, wear("insp", "mouth_ring", 0, until="w3-0.05"), F("luna", "mew_shock"), F("blaze", "mew_shock")] + [PO("luna", {"arms.swing": (60 + 60 * (i % 2), 120 - 60 * (i % 2)), "arms.raise": (20, 20)}, .03 + .17 * i, "mew_shock") for i in range(7)] + [PO("blaze", {"arms.swing": (120 - 60 * (i % 2), 60 + 60 * (i % 2)), "arms.raise": (20, 20)}, .1 + .17 * i, "mew_shock") for i in range(6)] + [PO("luna", MOUTH, "w3+0.05", "mew_sad"), PO("blaze", MOUTH, "w3+0.1", "mew_sad")],
     [S(0, ["luna", "insp", "blaze"], "medium", 0, "chest", punch="w1"), S("w3-0.05", "luna", "medium", -25, "shoulder"), S("w5-0.05", "blaze", "medium", 25, "shoulder", punch="w6")], signs=[sign("MMMF!!", .05, pos=[0, -1.0, 8.4], size=.7, color=GOLD, hide="w3-0.05", sfx="ui_pop")])
# ---- the climax
SEAT = [D("me", "sit", on=dict(x=0, y=-1.9, yaw=0, h=1.6), pre=True)]
beat("But I was already expelled.", CL, {"me": [0, -1.9, 0]}, SEAT + [F("me", "sus"), PO("me", {"arms.swing": (35, 35), "head.nod": 8}, .05, "sus"), F("me", "evil", "w3"), D("me", "look", "w3", nod=-6)], [S(0, "me", "medium", 8, "chest"), S("w3-0.05", "me", "close", 0, amount=.7, punch="w4")], props=[pr("eject_chair", 0, -1.9, 0, "chair", path=SK), SHAFT], sfx=[["rise", "w2", .7]])
beat("\"YOUR MOUTH IS OPEN!\"", CL, {"me": [3.0, .4, 34], "insp": [-3.0, -.6, -20]}, [CHIN_I, F("me", "scream"), PO("me", {"larm.swing": 92, "larm.raise": 14, "torso.pitch": 8}, .02, "scream"), wear("insp", "whistle_mouth"), F("insp", "blow"), F("insp", "terror", "w2"), wear("insp", "mouth_ring", "w1")], [S(0, "me", "medium", 26, "ground", kick=.06), S("w1+0.15", ["insp", "me"], "medium", 0, "chest", kick="w3")], signs=[sign("OPEN!", "w3", over="insp", z=7.9, size=.8, color=RED, sfx="punch")], sfx=[["punch", .03, 1.0]])
WPX = lambda: [["w5-0.1", -.0, 1.15, 0, 3.75, 0], ["w5+0.12", 0, 1.9, 40, 4.3, 60], ["w6+0.05", .2, 2.0, 120, 2.2, 160], ["w6+0.35", .8, 2.0, 200, .1, 300]]
beat("He gasped. The whistle fell out.", CL, {"insp": [0, 0, 0]}, [CHIN_I, wear("insp", "whistle_mouth", until="w4"), F("insp", "blow"), F("insp", "scream", .15), D("insp", "shock", .15), D("insp", "look", "w4", nod=16), PO("insp", "hands_on_head", "w5", "scream")], [S(0, "insp", "close", 0, amount=.4, punch=.15), S("w3-0.05", "prop:fallbox", "medium", 0, "chest", punch="w4")], props=[pr("whistle", 0, 1.15, 3.75, "whistle", show="w4", path=[["w4", 0, 1.15, 0, 3.8, 0], ["w4+0.15", 0, 1.8, 40, 4.4, 60], ["w4+0.45", .4, 2.0, 120, 2.6, 160], ["w4+0.7", .9, 2.0, 200, .1, 300]])], frames=[fr("fallbox", [0, .4, 0], [4.8, 2, 6.8])], sfx=[["ui_pop", "w4", 1.0], ["plate", "w4+0.7", .7]])
beat("I caught it. And I blew.", CL, {"me": [0, 0, 0], "insp": [-5.2, -3.4, -30]}, [CHIN_I, F("insp", "scream"), PO("insp", "hands_on_head", 0, "scream", pre=True), F("me", "shock"), PO("me", {"rarm.swing": 165, "rarm.raise": 4}, .02, "shock"), D("me", "hold", "w1+0.1", item="whistle", until="w4", face="grin"), wear("me", "whistle_mouth", "w4"), F("me", "blow", "w4"), PO("me", BLOW, "w5-0.05", "blow")], [S(0, "me", "medium", 6, "chest", punch="w1+0.1"), S("w3+0.05", "me", "close", 0, amount=.6, kick="w5")], props=[pr("whistle", -2.4, 1.2, 4.8, "whistle", hide="w1+0.1", path=[[0, -3.4, 1.0, 0, 4.6, 0], ["w1", -1.3, 1.4, 180, 5.4, 220], ["w1+0.1", -1.1, 1.4, 200, 5.0, 260]])], sfx=[["cloth", "w1+0.1", 1.0], WH("w5-0.02", 1.0)])
do, p = launch("insp", .1, 0, -2.0)
beat("Whoosh.", CL, {"insp": [0, -2.0, 0], "luna": [-4.8, .2, -30], "blaze": [4.8, .2, 30]}, [CHIN_I, CHIN_B, F("insp", "scream")] + do + faces(("luna", "blaze"), "mew_shock") + [D("luna", "look", .25, nod=-26), D("blaze", "look", .25, nod=-26)], [S(0, "prop:tall", "medium", 0, "chest", kick=.12)], props=p[1:] + [pr("light_shaft", 0, -4.6, 0, "light")], frames=TALL, sfx=[["boing", .1, 1.0]])
beat("Bye, inspector.", SPACE, {"insp": [0, 0, 0]}, [CHIN_I, F("insp", "mew_shock"), D("insp", "zmove", 0, **{"from": -8, "to": .8, "dur": .7}), D("insp", "float", 0, amp=.7), D("insp", "wave", .5, face="mew_sad")], [S(0, "prop:orbit", "medium", 0, "chest", amount=.1)], frames=[fr("orbit", [0, 0, 0], [6.4, 2, 8.4])], signs=[sign("DAY 1", "w1", pos=[0, -1.5, 9.4], size=.8, color=GOLD)])
beat("I saved the whole school!", CL, {"me": [0, 0, 0]}, [F("me", "joy"), PO("me", "both_arms_up", .03, "joy"), D("me", "jump", "w2", height=1.6), PO("me", {"arms.swing": (170, 170), "arms.raise": (22, 22)}, "w4", "joy"), D("me", "hold", 0, item="whistle", arm="down")], [S(0, "me", "medium", 8, "ground", punch="w1"), S("w3", "me", "medium", -8, "chest", punch="w4")], signs=[sign("HERO", "w4", over="me", z=6.9, size=.7, color=GOLD, sfx="sparkle")], props=[pr("balloons", -4.6, -2.6, 0, "party"), pr("balloons", 4.6, -2.6, 0, "party2")], sfx=[["sparkle", "w1", .8]])
STARE = dict(luna=[-3.6, .7, -35], blaze=[3.6, .7, 35], hazel=[-3.4, -3.6, -25], os=[3.4, -3.6, 25])
beat("Nobody clapped. They were all looking at my mouth.", CL, dict(STARE, me=[0, -1.0, 0]), [CHIN_B, F("me", "joy"), PO("me", "both_arms_up", 0, "joy", pre=True), F("me", "grin", "w2"), PO("me", {"arms.swing": (120, 120), "arms.raise": (18, 18)}, "w3", "worried"), F("me", "shock", "w6"), wear("me", "mouth_ring", "w7"), PO("me", {"arms.swing": (20, 20), "arms.raise": (8, 8)}, "w7", "shock")] + faces(("luna", "blaze", "hazel", "os"), "mew") + look(("luna", "hazel"), 0, .05), [S(0, ["luna", "me", "blaze"], "medium", 0, "chest", amount=.2), S("w2-0.05", "luna", "close", -30, amount=.3), S("w4-0.05", "blaze", "close", 30, amount=.3), S("w6-0.05", "me", "close", 0, amount=.4, kick="w8")], not_shown={"clapped": "nobody claps, that is the joke"}, sfx=[["ui_scratch", .1, .9], ["ui_error", "w8", 1.0]])
OUTH = {"rarm.swing": 88, "rarm.raise": -4, "head.nod": 0}
beat("Slowly, Luna held out her hand. For the whistle.", CL, {"luna": [-2.5, 0, -30], "me": [2.5, 0, 30]}, [F("luna", "mew"), PO("luna", OUTH, "w2", "mew"), F("me", "shock"), D("me", "hold", 0, item="whistle"), PO("me", {"rarm.swing": 58}, .05, "shock"), F("me", "terror", "w6"), PO("me", {"rarm.swing": 40, "torso.pitch": -8}, "w6", "terror")], [S(0, "luna", "medium", -20, "shoulder", amount=.3, punch="w3"), S("w4", ["luna", "me"], "medium", 0, "chest", amount=.2), S("w6-0.05", "me", "close", 24, amount=.4, punch="w8")])
beat("\"Luna, no.\"", CL, {"luna": [-2.5, 0, -10], "me": [2.5, 0, 30]}, [F("me", "terror"), F("me", "scream", "w1"), PO("me", {"arms.swing": (80, 80), "arms.raise": (18, 18)}, .03, "worried"), wear("luna", "whistle_mouth", "w1+0.25"), F("luna", "mew"), F("luna", "blow", "w1+0.25"), PO("luna", BLOW, "w1+0.25", "blow")], [S(0, "me", "medium", 24, "shoulder", punch="w1"), S("w1+0.2", "luna", "close", 0, amount=.5, kick="w1+0.35")], sfx=[WH("w1+0.32", 1.0)])
do, p = launch("me", .1, 0, -1.9)
beat("Whoosh.", CL, {"me": [0, -1.9, 0], "luna": [-4.8, .2, -30], "blaze": [4.8, .2, 30]}, SEAT + [CHIN_B, F("me", "scream")] + do + [wear("luna", "whistle_mouth"), F("luna", "blow"), F("blaze", "mew"), D("luna", "look", .25, nod=-26), D("blaze", "look", .25, nod=-26)], [S(0, "prop:tall", "medium", 0, "chest", kick=.12)], props=p + [SHAFT], frames=TALL, sfx=[["boing", .1, 1.0]])
# ---- up here
JF = [[0, 2.5, .8, 0, 1.6, 0], [1.3, 2.2, .8, 60, 2.3, 40]]
beat("It's quiet up here.", SPACE, {"me": [0, 0, 0]}, [F("me", "blank"), D("me", "float", 0, amp=.8), D("me", "look", "w2", turn=20), D("me", "look", "w3", turn=-16)], [S(0, "prop:orbit", "medium", 0, "chest", amount=.2)], frames=[fr("orbit", [0, 0, 0], [7.6, 2, 7.4])], props=[pr("loose_jaw", 2.5, .8, 1.6, "jaw", path=JF)])
TOB = [wear("toby", "nest_hat"), D("toby", "float", 0, amp=.45, seed=3)]
beat("Then somebody floated past me.", SPACE, {"me": [2.6, -.6, 12], "toby": [-9.6, -2.4, -65]}, TOB + [F("me", "blank"), D("me", "float", 0, amp=.7), D("toby", "slide", .1, dist=9.0, dur=1.7), F("toby", "blank"), D("me", "look", "w2", turn=30), F("me", "shock", "w3")], [S(0, ["me", "prop:pass"], "medium", 0, "chest", amount=.1, punch="w4")], frames=[fr("pass", [-2.8, 0, 0], [2.4, 2, 6.8])])
beat("\"First time?\" said Toby.", SPACE, {"me": [2.6, -.6, 25], "toby": [-2.4, .2, -14]}, TOB + [F("toby", "talk"), F("toby", "smug", "w1+0.3"), F("me", "blank"), D("me", "float", 0, amp=.5), D("me", "look", "w2", turn=16)], [S(0, "toby", "medium", 6, "shoulder", punch="w1"), S("w2", ["toby", "me"], "medium", 0, "chest", amount=.3)])

cast = dict(me="finn", toby="toby", luna="luna", blaze="blaze", hazel="hazel", os="oscar", maya="sunny", crump="mrs_crump", joy="joy", insp="jaw_inspector")
p = os.path.join(R, "bounce", "clips", "mewing_class")
want = open(os.path.join(p, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
for q in (os.path.join(p, "plan.json"), os.path.join(R, "scripts", "mewing_class_plan.json")):
    json.dump(dict(title="Keep Mewing", caption_y=.74, cast=cast, beats=B), open(q, "w"), indent=1)
print(len(B), "beats")
