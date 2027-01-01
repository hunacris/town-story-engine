"""Writes the scene plan for "Can You Microwave A Fork?" -> bounce/clips/google_name/plan.json"""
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

KI, PK = "kitchen", "park"
SX = dict(me=(0, 0), luna=(-4.4, 0), blaze=(4.4, 0), hazel=(-2.6, -5.0), toby=(2.6, -5.0))
def pupils(*who): return {w: [SX[w][0], SX[w][1] - 1.9, 0] for w in who}
def sit(*who): return [D(w, "sit", on=dict(x=SX[w][0], y=SX[w][1] - 1.9, yaw=0, h=1.6), pre=True) for w in who]
def desks(*who): return [pr("pupil_desk", SX[w][0], SX[w][1], 0, "desk%d" % i) for i, w in enumerate(who)]
faces = lambda who, f, at=0: [F(w, f, at) for w in who]
look = lambda who, turn, at=.05, nod=0: [D(w, "look", at, turn=turn, nod=nod) for w in who]
ROW = ("luna", "me", "blaze"); ALL = ROW + ("hazel", "toby")
def plus(t, d):
    if not isinstance(t, str): return round(t + d, 3)
    q = re.match(r"(w\d+)([+-][\d.]+)?$", t); return "%s%+.3f" % (q[1], float(q[2] or 0) + d)
def bar(n, x, y, z, s=1.0, drop=None, name=None, h=7.0, **k):
    """A name bar; drop = the moment it slams into place."""
    if drop is None: return pr("bar_" + n, x, y, z, name or "bar", scale=s, **k)
    q = lambda d: plus(drop, d)
    return pr("bar_" + n, x, y, z, name or "bar", scale=s, show=q(-.16) if isinstance(drop, str) or drop > .17 else None, path=[[q(-.16) if isinstance(drop, str) or drop > .17 else 0, x, y, 0, z + h, 0, s], [drop, x, y, 0, z - .35, 0, s], [q(.09), x, y, 0, z + .35, 5, s], [q(.18), x, y, 0, z, 0, s]], **k)
def lock(x, y, z, drop, s=.8):
    q = lambda d: plus(drop, d)
    return pr("padlock", x, y, z, "lock", show=q(-.15), path=[[q(-.15), x, y, 0, z + 6, 0, s * 1.5], [drop, x, y, 0, z, 0, s], [q(.07), x, y, 0, z + .4, 8, s], [q(.15), x, y, 0, z, 0, s]])
def slam(t, g=1.0): return [["punch", t, g], ["wood_knock", t, .7 * g]]
BN = wear("me", "beanie")
def box(n, x, y, z, w, h): return fr(n, [x, y, z], [w, 2, h])
VM = {}
TEA = [D("teacher", "hold", 0, item="clipboard")]
UPR = {"rarm.swing": 172, "rarm.raise": 6, "head.nod": -4}

# ---- the rule
beat("In this town, your last Google search is your name.", HALL, {"kid": [0, 0, 0], "hazel": [-4.3, -1.6, -25], "os": [4.3, -1.6, 25]}, [F("kid", "joy"), PO("kid", "both_arms_up", 0, "joy", pre=True), F("kid", "shock", .2), PO("kid", "hands_on_head", .22, "shock"), D("kid", "look", "w4", nod=-22), F("kid", "terror", "w6"), F("hazel", "happy"), F("os", "happy"), F("hazel", "joy", "w4"), F("os", "joy", "w4"), PO("hazel", "point", "w5", "joy"), PO("os", "hands_on_face", "w5", "joy")],
     [S(0, "prop:drop", "medium", 0, "chest", kick=.2, amount=.3), S("w4-0.05", "prop:trio", "medium", 0, "chest", punch="w8")], props=[bar("feet", 0, .2, 5.9, .9, .2)], frames=[box("drop", 0, 0, .9, 6.8, 8.0), box("trio", 0, 0, .2, 10.6, 8.6)], sfx=slam(.2) + [["boing", .3, .6]], life=(1, 2))
beat("And when you turn sixteen, it's forever.", HALL, {"maya": [0, 0, 0]}, [wear("maya", "party_hat"), D("maya", "hold", 0, item="small_cake"), F("maya", "joy"), F("maya", "shock", "w6-0.02"), D("maya", "look", "w6", nod=-18), F("maya", "sob", "w6+0.45")], [S(0, "maya", "medium", 6, "chest", punch="w4", amount=.3), S("w5-0.05", "prop:drop", "medium", 0, "chest", kick="w6")],
     props=[bar("fish", 0, .2, 6.5, .85), lock(2.6, .7, 6.0, "w6")], frames=[box("drop", 0, 0, 1.2, 7.0, 8.2)], signs=[sign("16!", "w4", pos=[0, .9, 1.5], size=.8, color=ORG, hide="w5-0.05")], sfx=[["metal_heavy", "w6", 1.0], ["punch", "w6", .7]], life=(0, 1))
# ---- friends and family
beat("My best friend is Is Cereal A Soup.", KI, {"toby": [0, -1.2, 0]}, [F("toby", "happy"), D("toby", "wave", .1, face="happy"), F("toby", "sus", "w6"), PO("toby", "think", "w5", "sus"), D("toby", "look", "w6", nod=16)], [S(0, "toby", "medium", 6, "shoulder", punch="w2"), S("w4-0.1", "prop:drop", "medium", 0, "chest", kick="w5-0.1")],
     props=[bar("soup", 0, -1.0, 6.3, .85, "w5-0.1"), pr("study_desk", 0, 1.3, 0, "table"), pr("cereal_bowl", 0, 1.5, 3.05, "cereal", scale=1.0)], frames=[box("drop", 0, 0, .9, 6.8, 8.0)], sfx=slam("w5-0.1", .8))
beat("My grandma is HOW TO TURN OFF CAPS LOCK.", KI, {"nana": [0, 0, 0]}, [F("nana", "happy"), D("nana", "wave", .05, face="happy"), F("nana", "scream", "w3"), PO("nana", {"arms.swing": (30, 30), "arms.raise": (40, 40), "torso.pitch": -6, "head.nod": -8}, "w3", "scream")], [S(0, "nana", "medium", 6, "shoulder"), S("w3-0.05", "prop:drop", "medium", 0, "chest", kick="w3+0.05", punch="w7")], props=[bar("caps", 0, .2, 6.0, .9, "w3+0.05")], frames=[box("drop", 0, 0, .9, 6.9, 7.8)], sfx=slam("w3+0.05") + [["ui_error", "w7", .6]])
beat("She can only yell it.", KI, {"nana": [-2.3, .2, -42], "me": [2.5, 0, 24]}, [BN, F("nana", "scream"), F("me", "pain"), PO("me", "hands_on_face", 0, "pain", pre=True), PO("me", {"torso.pitch": -14, "head.nod": -6}, "w3", "terror"), PO("nana", {"arms.swing": (40, 40), "arms.raise": (30, 30), "torso.pitch": 14}, 0, "scream", pre=True)] + [D("nana", "hop", .15), D("nana", "hop", .6)], [S(0, ["nana", "me"], "medium", 0, "chest", kick="w3")], signs=[sign("GOOD MORNING!!!", "w2", pos=[0, -.4, 7.2], size=.5, color=RED, sfx="punch")])
beat("Never use incognito. Then you have no name, and everybody forgets you.", HALL, {"cz": [0, 0, 0], "ghost": [0, 0, 0], "hazel": [-4.2, .4, -25], "os": [4.2, .4, 25]}, [D("cz", "hold", 0, item="phone", until="w3"), PO("cz", {"rarm.swing": 82, "rarm.twist": 20, "head.nod": 12}, 0, "sus", pre=True), F("cz", "smug", "w1"), D("cz", "become", "w6", to="ghost"), F("ghost", "shock"), PO("ghost", "hands_on_head", "w7", "shock"), D("hazel", "hide", 0), D("hazel", "show", "w8-0.05"), D("os", "hide", 0), D("os", "show", "w8-0.05"), F("hazel", "blank"), F("os", "blank"), PO("hazel", "shrug", "w9", "sus"), PO("os", "shrug", "w9+0.15", "sus"), PO("ghost", {"arms.swing": (150, 150), "arms.raise": (-20, -20)}, "w9", "cry")],
     [S(0, "cz", "medium", 6, "shoulder", punch="w2"), S("w3-0.05", "prop:drop", "medium", 0, "chest", kick="w6"), S("w8-0.05", ["hazel", "ghost", "os"], "medium", 0, "chest", punch="w9")], props=[bar("none", 0, .2, 6.0, .85, "w6")], frames=[box("drop", 0, 0, .9, 6.8, 8.0)], signs=[sign("WHO?", "w9", over="hazel", z=6.6, size=.6, color=GOLD, sfx="ui_question"), sign("WHO?", "w10", over="os", z=6.6, size=.6, color=GOLD, sfx="ui_question")], sfx=[["ui_glitch", "w6", 1.0]])
beat("Somebody used to sit there. I think.", CL, dict(pupils("luna", "blaze"), ghost=[0, -1.9, 0]), sit("luna", "blaze") + [D("ghost", "sit", on=dict(x=0, y=-1.9, yaw=0, h=1.6), pre=True), F("ghost", "sad"), F("luna", "sus"), F("blaze", "sus"), D("luna", "look", 0, turn=-42), D("blaze", "look", 0, turn=42), D("ghost", "wave", "w3", face="happy"), F("luna", "blank", "w5"), F("blaze", "blank", "w5"), PO("luna", {"arms.raise": (40, 40), "arms.swing": (10, 10), "head.tilt": 12}, "w5", "blank"), D("ghost", "look", "w5", nod=20), F("ghost", "cry", "w5")],
     [S(0, "prop:row", "medium", 0, "shoulder", amount=.3, punch="w4"), S("w5-0.15", "ghost", "medium", 0, "shoulder", punch="w6")], props=desks("luna", "me", "blaze") + [bar("none", 0, -1.6, 6.3, .7)], frames=[box("row", 0, 0, 1.0, 13.6, 7.4)])
# ---- Finn
beat("I'm Finn. For now.", HALL, {"me": [0, 0, 0]}, [BN, F("me", "happy"), D("me", "wave", .05, face="happy"), F("me", "worried", "w2"), D("me", "look", "w2+0.1", nod=-18)], [S(0, "prop:drop", "medium", 0, "chest", amount=.35), S("w2-0.05", "me", "close", 0, "shoulder", punch="w3")],
     props=[pr("bar_finn", 0, .2, 6.1, "bar", scale=.8, path=[[0, 0, .2, 0, 6.1, 0, .8], ["w2", 0, .2, 0, 6.1, 0, .8], ["w2+0.1", 0, .2, 7, 6.0, 7, .8], ["w3", 0, .2, -6, 6.1, -6, .8], ["w3+0.15", 0, .2, 5, 6.0, 5, .8]])], frames=[box("drop", 0, 0, 1.1, 6.4, 7.6)], sfx=[["metal", "w2+0.1", .7], ["metal", "w3", .7]], life=(0, 2))
beat("Today I turn sixteen. My name locks at the bell. I just had to search \"Finn.\"", CL, {"me": [0, 0, 0]}, [BN, F("me", "joy"), PO("me", "both_arms_up", .1, "joy"), F("me", "worried", "w4"), D("me", "hold", "w10-0.1", item="phone"), PO("me", {"rarm.swing": 84, "rarm.twist": 20, "larm.swing": 74, "larm.twist": 20, "head.nod": 12}, "w10-0.1", "happy"), F("me", "smug", "w14")],
     [S(0, "me", "medium", 6, "shoulder", punch="w3"), S("w4-0.1", "prop:bell", "medium", 0, "shoulder", kick="w6"), S("w10-0.1", "prop:drop", "medium", 0, "chest", punch="w14"), S("w14-0.1", "me", "close", -8, amount=.4)], props=[pr("balloons", -4.2, -3, 0, "party"), pr("school_bell", 6.4, -7.0, 3.6, "bell", scale=1.15), pr("padlock", 6.4, -5.9, 3.1, "lock", show="w6-0.15", path=[["w6-0.15", 6.4, -5.9, 0, 8, 0, 1], ["w6", 6.4, -5.9, 0, 3.1, 0, .8], ["w6+0.08", 6.4, -5.9, 0, 3.5, 8, .8], ["w6+0.16", 6.4, -5.9, 0, 3.1, 0, .8]])], frames=[box("drop", 0, 0, .6, 6.2, 6.6)], signs=[sign("16 TODAY", "w3", over="me", z=7.0, size=.7, color=ORG, hide="w4-0.1")], sfx=[["metal_heavy", "w6", 1.0], ["sparkle", "w3", .6]])
beat("But last night, I got hungry.", KI, {"me": [-2.2, .3, -28]}, [F("me", "sus"), D("me", "hold", 0, item="fork"), F("me", "grin", "w3"), D("me", "look", "w2", turn=-14), F("me", "scream", "w5+0.18"), PO("me", {"arms.swing": (150, 150), "arms.raise": (30, 30), "torso.pitch": -14}, "w5+0.18", "scream")], [S(0, "me", "medium", 14, "shoulder"), S("w2-0.05", "prop:cook", "medium", 0, "chest", kick="w5+0.18")],
     props=[pr("study_desk", 2.5, -1.2, 0, "table", scale=.9), pr("microwave", 2.5, -1.1, 2.75, "microwave", hide="w5+0.18"), pr("microwave_zap", 2.5, -1.1, 2.75, "zap", show="w5+0.18")], frames=[box("cook", 0, 0, .4, 10.2, 7.0)], look="room_night", flash_at="w5+0.18", sfx=[["ui_glitch", "w5+0.18", 1.0], ["punch", "w5+0.2", 1.0], ["ding", "w3", .6]])
# ---- attendance
beat("Mr. Peterson took attendance.", CL, {"teacher": [0, -1.0, 0]}, TEA + [F("teacher", "neutral"), D("teacher", "nod", "w2"), D("teacher", "look", "w3", nod=14)], [S(0, "teacher", "medium", -6, "chest", punch="w3")])
beat("\"Pizza Near Me?\" \"Here,\" said Blaze.", CL, dict(pupils("blaze", "toby"), teacher=[-7.5, -4, -40]), [D("teacher", "hide", 0)] + sit("blaze", "toby") + [F("blaze", "blank"), F("blaze", "joy", "w3-0.1"), D("blaze", "hold", 0, item="pizza_slice"), PO("blaze", {"larm.swing": 172, "larm.raise": 6, "head.nod": -4}, "w3-0.1", "joy"), F("toby", "happy")], [S(0, "prop:drop", "medium", 0, "chest", kick="w0+0.1"), S("w4-0.1", "blaze", "medium", 8, "shoulder", punch="w5")], props=desks("blaze", "toby") + [bar("pizza", 4.4, -1.6, 6.5, .85, .12)], frames=[box("drop", 4.4, -1, 1.4, 6.8, 7.8)], sfx=slam(.12, .8))
beat("\"Am I The Pretty Friend?\" \"Here,\" said Luna.", CL, pupils("luna", "hazel"), sit("luna", "hazel") + [F("luna", "blank"), F("luna", "smug", "w3"), PO("luna", UPR, "w5-0.1", "smug"), F("hazel", "sad"), D("luna", "look", "w6", turn=18), F("luna", "wink", "w7"), F("hazel", "sus", "w5")], [S(0, "prop:drop", "medium", 0, "chest", kick=.12), S("w5-0.1", "luna", "medium", -8, "shoulder", punch="w7")], props=desks("luna", "hazel") + [bar("pretty", -4.4, -1.6, 6.5, .85, .12)], frames=[box("drop", -4.4, -1, 1.4, 6.8, 7.8)], sfx=slam(.12, .8) + [["sparkle", "w7", .7]])
beat("Then he squinted at the list.", CL, {"teacher": [0, -.4, 0]}, TEA + [F("teacher", "sus"), PO("teacher", {"torso.pitch": 12, "head.nod": 14, "rarm.swing": 96}, "w2", "sus"), D("teacher", "look", "w4", turn=8, nod=22)], [S(0, "teacher", "medium", 4, "shoulder", amount=.5, punch="w3")], sfx=[["ui_question", "w2", .7]])
beat("\"Can You Microwave A Fork?\"", CL, {"teacher": [0, -1.0, 0]}, TEA + [F("teacher", "talk"), F("teacher", "shock", "w4"), PO("teacher", {"head.nod": -6, "torso.pitch": -4}, "w4", "shock")], [S(0, "teacher", "close", 0, amount=.4), S("w2-0.1", "prop:drop", "medium", 0, "chest", kick="w2")], props=[bar("fork", 0, -.4, 6.1, .9, "w2")], frames=[box("drop", 0, 0, .9, 6.9, 8.0)], sfx=slam("w2"))
beat("Nobody moved.", CL, pupils(*ALL), sit(*ALL) + [BN] + faces(("luna", "blaze", "hazel", "toby"), "sus") + [F("me", "worried"), D("me", "look", .05, turn=24), D("me", "look", "w1", turn=-24), D("me", "look", "w1+0.45", nod=18)], [S(0, "prop:row", "medium", 0, "shoulder", amount=.5)], props=desks(*ALL), frames=[box("row", 0, 0, 1.0, 12.0, 6.8)], sfx=[["wood_knock", .1, .4], ["wood_knock", .6, .4], ["wood_knock", 1.1, .4]])
beat("\"Here.\"", CL, pupils("me"), sit("me") + [BN, F("me", "worried"), PO("me", dict(UPR, **{"rarm.swing": 150, "head.nod": 12}), .02, "sad")], [S(0, "prop:drop", "medium", 0, "chest", kick=.42)], props=desks("me") + [bar("fork", 0, -1.5, 6.5, .9, .42)], frames=[box("drop", 0, -1, 1.5, 7.0, 7.8)], sfx=slam(.42))
beat("Everybody turned around. I had no eyebrows.", CL, dict(pupils(*ALL), mb=[0, -1.9, 0]), sit(*ALL) + [BN, F("me", "worried"), D("me", "hide", "w5"), D("mb", "sit", on=dict(x=0, y=-1.9, yaw=0, h=1.6), pre=True), D("mb", "hide", 0), D("mb", "show", "w5"), F("mb", "nb_shock"), F("mb", "nb_blank", "w6"), PO("mb", {"arms.swing": (48, 48)}, "w5", "nb_shock")] + faces(("luna", "blaze", "hazel", "toby"), "shock", .1) + [D("luna", "look", .1, turn=-48), D("blaze", "look", .15, turn=48), D("hazel", "look", .2, turn=-25), D("toby", "look", .2, turn=25)],
     [S(0, "prop:row", "medium", 0, "shoulder", punch="w1"), S("w3-0.05", "me", "medium", 0, "shoulder", punch="w4"), S("w5", "mb", "medium", 0, "shoulder", kick="w5+0.02"), S("w6-0.05", "mb", "close", 0, "shoulder", amount=.5, punch="w6+0.1")], props=desks(*ALL) + [pr("beanie_loose", 0, -1.9, 4.9, "hat", show="w5", hide="w5+0.6", path=[["w5", 0, -1.9, 0, 4.9, 0], ["w5+0.2", .6, -1.6, 90, 7.2, 60], ["w5+0.6", 2.2, -1.2, 200, 9.5, 200]])], frames=[box("row", 0, 0, 1.0, 12.0, 6.8)], sfx=[["ui_pop", "w5", 1.0], ["boing", "w5+0.05", .9], ["ui_scratch", "w6", .7]])
beat("\"So,\" said Luna. \"Can you?\"", CL, {"luna": [-2.3, -1.2, -35], "me": [2.1, -1.9, 8]}, [D("me", "sit", on=dict(x=2.1, y=-1.9, yaw=8, h=1.6), pre=True), F("me", "nb_blank"), F("luna", "sus"), PO("luna", {"torso.pitch": 14, "head.tilt": 8}, "w1", "sus"), PO("luna", "think", "w3", "grin"), D("me", "look", "w4", turn=14)], [S(0, "luna", "medium", -14, "shoulder"), S("w3-0.1", ["luna", "me"], "medium", 0, "shoulder", amount=.4)], props=[pr("pupil_desk", 2.1, 0, 0, "desk")])
beat("\"No.\"", CL, pupils("me"), sit("me") + [F("me", "nb_blank"), D("me", "look", .1, nod=5)], [S(0, "me", "close", 0, "shoulder", amount=.3)], props=desks("me"))
# ---- one minute
beat("One minute left. I grabbed my phone. One percent.", CL, {"me": [0, 0, 0]}, [D("me", "hide", 0), D("me", "show", "w3-0.05"), F("me", "nb_terror"), D("me", "hold", "w4", item="phone"), PO("me", {"rarm.swing": 86, "rarm.twist": 20, "larm.swing": 76, "larm.twist": 20, "head.nod": 12}, "w4", "nb_grin"), F("me", "nb_shock", "w7-0.1")], [S(0, "prop:clock", "medium", 0, "shoulder", punch="w1", amount=.4), S("w3-0.05", "me", "medium", 6, "shoulder", punch="w4"), S("w7-0.1", "prop:screen of phone", "medium", 0, "shoulder", kick="w8")],
     props=[pr("timer_1", 0, -4.0, 2.4, "clock", hide="w3-0.05"), pr("phone_one", 0, 2.4, .6, "screen of phone", show="w7-0.1")], not_shown={"percent": "the phone screen shows 1%"}, signs=[], sfx=[["wood_knock", 0, .8], ["wood_knock", .4, .8], ["cloth", "w4", .8], ["ui_error", "w7", 1.0]])
beat("I typed F. I typed I. It died.", CL, {"me": [0, -3.6, 0]}, [F("me", "nb_grin"), F("me", "nb_scream", "w7"), D("me", "hide", 0), D("me", "show", "w7+0.15"), PO("me", "hands_on_head", "w7+0.15", "nb_scream")], [S(0, "prop:big phone", "medium", 0, "shoulder", punch="w2"), S("w3-0.05", "prop:big phone", "medium", 8, "shoulder", punch="w5", amount=.4), S("w7+0.15", "me", "close", 0, "shoulder", kick="w7+0.2")],
     props=[pr("phone_one", 0, 0, .6, "big phone", hide="w2"), pr("phone_f", 0, 0, .6, "p2", show="w2", hide="w5"), pr("phone_fi", 0, 0, .6, "p3", show="w5", hide="w7-0.1"), pr("phone_dead", 0, 0, .6, "p4", show="w7-0.1", hide="w7+0.15")], sfx=[["ui_pop", "w2", 1.0], ["ui_pop", "w5", 1.0], ["ui_drop", "w7-0.1", 1.0]])
COMP = [pr("study_desk", 3.6, -1.4, 0, "table"), pr("computer", 3.6, -1.4, 3.05, "computer")]
beat("So I ran to the teacher's computer.", CL, {"me": [-5.0, .4, -90]}, [F("me", "nb_terror"), D("me", "run", 0, to=[-.6, .2], stop=True), D("me", "turn", "w4+0.25", yaw=-30), F("me", "nb_grin", "w6")], [S(0, "prop:dash", "medium", 0, "chest", amount=.3), S("w6-0.12", ["me", "prop:computer"], "medium", 0, "chest", punch="w6")], props=COMP, frames=[box("dash", -.4, 0, .2, 10.6, 6.4)], sfx=[["whoosh", .05, .9]])
SCR = lambda n, **k: pr("page_" + n, 0, -4.4, 1.0, k.pop("name", "big screen"), **k)
beat("The whole class saw his last search.", CL, {"luna": [-4.2, .6, -22], "blaze": [4.2, .6, 22], "toby": [0, .6, 0]}, faces(("luna", "blaze", "toby"), "blank") + [F("luna", "shock", "w3"), F("blaze", "shock", "w3+0.08"), F("toby", "shock", "w3+0.04"), D("toby", "shock", "w3"), PO("luna", "hands_on_face", "w5", "shock"), PO("blaze", "point", "w5", "joy"), F("luna", "joy", "w6")], [S(0, ["luna", "toby", "blaze"], "medium", 0, "chest", punch="w3", amount=.4)], sfx=[["rise", "w3", .8]])
beat("\"How To Be A Teacher.\"", CL, {"teacher": [0, 1.6, 0]}, [D("teacher", "hide", 0), D("teacher", "show", "w4+0.2"), F("teacher", "terror"), PO("teacher", {"arms.swing": (100, 100), "arms.raise": (30, 30)}, .05, "terror")], [S(0, "prop:big screen", "medium", 0, "chest", kick=.06, amount=.4), S("w4+0.2", "teacher", "close", 0, "shoulder", amount=.5)], props=[SCR("teacher")], sfx=[["ding", .05, 1.0], ["ui_error", "w4", .8]])
beat("He's been here for nineteen years.", CL, {"teacher": [0, 0, 0]}, [D("teacher", "hold", 0, item="mug"), F("teacher", "blank"), D("teacher", "look", "w1", turn=-18), D("teacher", "look", "w3", turn=18), F("teacher", "worried", "w4")], [S(0, "teacher", "medium", 0, "shoulder", amount=.6, punch="w5")], signs=[sign("19 YEARS", "w4", over="teacher", z=7.0, size=.65, color=GOLD)])
RT = {"teacher": [9.2, .6, 90], "me": [3.4, .9, 90]}
beat("He chased me around the desk. I couldn't type. So I hit the microphone.", CL, RT, [F("me", "nb_scream"), F("teacher", "furious"), D("me", "run", 0, to=[-5.2, .9], stop=True), D("teacher", "run", 0, to=[1.5, .6], stop=True), D("teacher", "hide", "w6-0.05"), D("me", "hide", "w6-0.05"), D("me2", "hide", 0), D("me2", "show", "w6-0.05"), F("me2", "nb_terror"), D("me2", "loop", "w6", kind="tantrum", until="w9-0.1"), D("me2", "turn", "w9-0.1", yaw=-62), PO("me2", {"rarm.swing": 96, "torso.pitch": 10}, "w11", "nb_scream")],
     [S(0, "prop:dash", "medium", 0, "chest", amount=.2, punch="w3"), S("w6-0.05", "me2", "medium", 10, "shoulder", punch="w8"), S("w9-0.1", "prop:press", "medium", 0, "chest", kick="w13")], props=[pr("study_desk", 0, -2.6, 0, "desk", hide="w6-0.05"), pr("computer", 0, -2.6, 3.05, "computer", hide="w6-0.05"), pr("mic_button", 2.6, -.8, 0, "microphone", show="w9-0.1", yaw=10)], frames=[box("dash", -.2, 0, .2, 12.6, 6.6), box("press", .5, 0, .2, 9.6, 6.4)], sfx=[["whoosh", .05, .9], ["punch", "w13", 1.0], ["ding", "w13+0.1", 1.0]])
B[-1]["place"]["me2"] = [-1.6, .2, 0]
beat("\"Search!\" I yelled. \"Finn!\"", CL, {"me": [0, -1.6, 0]}, [F("me", "nb_scream"), PO("me", {"arms.swing": (30, 30), "arms.raise": (45, 45), "torso.pitch": -8, "head.nod": -8}, .02, "nb_scream"), D("me", "hop", "w3")], [S(0, "me", "close", 0, "shoulder", kick=.08), S("w1+0.1", "prop:both", "medium", 0, "chest", punch="w3")], props=[pr("page_mic", 0, -4.4, 3.7, "listening", scale=.72)], frames=[box("both", 0, -2, .2, 9.6, 11.0)], sfx=[["punch", .05, .6]])
# ---- Mom
DOOR = [pr("door_wall", 0, WY, 0, "frame"), leaf("class", WY, [(0, 0), ("w3", 0), ("w3+0.16", -106), ("w3+0.3", -94)])]
beat("But the door flew open. It was Mom, with a cake.", CL, {"mom": [0, WY - 1.9, 0], "mom2": [0, .2, 0]}, [D("mom", "hide", "w7-0.1"), D("mom2", "hide", 0), D("mom2", "show", "w7-0.1"), D("mom2", "hold", 0, item="small_cake"), F("mom2", "joy"), D("mom", "hold", 0, item="small_cake"), F("mom", "joy")], [S(0, "prop:way out", "medium", 0, "chest", kick="w3+0.14"), S("w7-0.1", "mom2", "medium", 6, "shoulder", punch="w10")], props=DOOR, not_shown={"flew": "the door bursts open"}, frames=[box("way out", 0, WY, 0, 7.4, 8.8)], sfx=[["metal_heavy", "w3+0.1", .9], ["wood_knock", "w3+0.14", 1.0]])
beat("\"HAPPY BIRTHDAY, MY LITTLE STINKY BABY!\"", CL, {"mom": [-2.9, .2, -14], "me": [3.0, 0, 20]}, [D("mom", "hold", 0, item="small_cake"), F("mom", "joy"), F("me", "nb_shock"), PO("me", {"arms.swing": (88, 88), "arms.raise": (16, 16), "torso.pitch": -8}, "w2", "nb_terror"), F("me", "nb_scream", "w4")], [S(0, "mom", "medium", 0, "shoulder", kick=.06), S("w2-0.05", ["mom", "me"], "medium", 0, "chest", punch="w4", amount=.4)], signs=[sign("NOOO", "w4", over="me", z=6.7, size=.7, color=RED, sfx="ui_error")], sfx=[["sparkle", .05, .7]])
RING = [[i * .05, .12 * (-1) ** i, -4.6, 5 * (-1) ** i, 2.6, 0] for i in range(40)]
beat("Ding.", CL, {}, [], [S(0, "prop:big screen", "medium", 0, "chest", kick=.06, amount=.4)], props=[SCR("baby")], sfx=[["ding", .03, 1.2]])
beat("The bell rang.", CL, {}, [], [S(0, "prop:bell", "medium", 0, "shoulder", kick=.05, amount=.3)], props=[pr("school_bell", 0, -4.6, 2.6, "bell", path=RING)], sfx=[["fire_alarm", 0, .6]])
beat("I looked at the big screen. \"Oh no.\"", CL, {"me": [0, -1.6, 0]}, [F("me", "nb_shock"), D("me", "look", "w1", turn=30, nod=-10), D("me", "look", "w4", turn=0, nod=0), F("me", "nb_blank", "w5"), F("me", "nb_worried", "w6")], [S(0, "prop:both", "medium", 0, "chest", kick="w5", amount=.25), S("w6-0.1", "me", "close", 0, "shoulder", amount=.6, punch="w7")], props=[pr("page_baby", 0, -4.4, 3.7, "big screen", scale=.72), lock(3.1, -3.6, 5.0, "w5", .9)], frames=[box("both", 0, -2, .2, 9.6, 11.0)], sfx=[["metal_heavy", "w5", 1.0], ["punch", "w5", .8]])
# ---- ten years later
TUX, VEIL = wear("me", "tux"), wear("luna", "veil")
WED = {"me": [2.3, -1.0, 26], "luna": [-2.3, -1.0, -26]}
ARCH = pr("wedding_arch", 0, -3.6, 0, "arch", scale=1.15)
beat("That was ten years ago. Yesterday, I got married.", PK, WED, [TUX, VEIL, F("me", "nb_blank"), F("luna", "love"), D("luna", "hide", 0), D("luna", "show", "w5-0.1"), F("me", "nb_love", "w5"), PO("me", {"arms.swing": (62, 62)}, "w6", "nb_love"), PO("luna", {"arms.swing": (62, 62)}, "w6", "love"), D("luna", "hold", "w5", item="bouquet")], [S(0, "me", "medium", 14, "shoulder", punch="w2"), S("w5-0.1", "prop:arch box", "medium", 0, "chest", punch="w8")], props=[ARCH], frames=[box("arch box", 0, -1, 0, 9.0, 9.0)], signs=[sign("10 YEARS LATER", "w2", pos=[2.3, -1.6, 6.9], size=.5, color=GOLD, hide="w5-0.1")], sfx=[["sparkle", "w5", .8], ["bell_toll" if os.path.exists(os.path.join(R, "assets/sfx/bell_toll.wav")) else "ding", "w5", .5]])
beat("Mom was crying. She'd just found the microwave.", PK, {"mom": [0, -.6, 0]}, [F("mom", "cry"), PO("mom", "hands_on_face", .02, "cry"), F("mom", "furious", "w4"), PO("mom", {"arms.swing": (78, 78), "arms.raise": (4, 4)}, "w3-0.1", "sob"), D("mom", "look", "w5", nod=8), F("mom", "scream", "w7+0.2")], [S(0, "mom", "medium", 4, "shoulder", amount=.4), S("w3-0.1", "prop:found", "medium", 0, "chest", kick="w7")], props=[pr("microwave_burnt", 0, 1.9, 1.35, "microwave", show="w3-0.1", scale=.85)], frames=[box("found", 0, 0, .3, 6.2, 6.6)], sfx=[["ui_error", "w7", 1.0], ["punch", "w7", .7]])
NB = [bar("baby", 3.3, -.8, 6.6, .8, name="bar_b", show="w2-0.05", hide="w7-0.1"), bar("pretty", -3.3, -.8, 6.6, .8, name="bar_p", show="w7-0.1")]
beat("\"Do you, My Little Stinky Baby, take Am I The Pretty Friend?\"", PK, {"mayor": [0, -3.2, 0], "me": [3.3, -.6, 24], "luna": [-3.3, -.6, -24]}, [TUX, VEIL, D("mayor", "hold", 0, item="rule_book"), F("mayor", "talk"), F("me", "nb_blank"), F("luna", "love"), D("mayor", "hide", "w2-0.05"), D("me", "hide", 0), D("me", "show", "w2-0.05"), D("luna", "hide", 0), D("luna", "show", "w2-0.05"), F("luna", "wink", "w10"), F("me", "nb_worried", "w4"), D("luna", "hold", 0, item="bouquet")], [S(0, "mayor", "medium", 0, "shoulder", punch="w1"), S("w2-0.05", "prop:groom", "medium", 0, "chest", kick="w2"), S("w7-0.1", "prop:bride", "medium", 0, "chest", punch="w10")], props=[pr("wedding_arch", 0, -5.6, 0, "arch", scale=1.15)] + NB, frames=[box("groom", 3.3, -.6, .9, 6.3, 7.8), box("bride", -3.3, -.6, .9, 6.3, 7.8)], sfx=slam("w2", .5) + slam("w7", .5))
beat("\"Here.\"", PK, {"me": [0, -.6, 0]}, [TUX, F("me", "nb_blank"), PO("me", dict(UPR, **{"rarm.swing": 150}), .03, "nb_blank")], [S(0, "prop:drop", "medium", 0, "chest", amount=.4, punch=.1)], props=[bar("baby", 0, -.4, 6.0, .85), ARCH], frames=[box("drop", 0, 0, .9, 6.4, 8.0)])

def swap(o, m):                                            # after the reveal Finn is "mb", at the wedding the groom
    if isinstance(o, dict): return {m.get(k, k): (v if k in ("text", "signs", "props", "frames") else swap(v, m)) for k, v in o.items()}
    return [swap(v, m) for v in o] if isinstance(o, list) else (m.get(o, o) if isinstance(o, str) else o)
cut = next(i for i, b in enumerate(B) if b["text"].startswith('"So,"')); wed = next(i for i, b in enumerate(B) if b["text"].startswith("That was ten"))
B[cut:wed] = [swap(b, {"me": "mb"}) for b in B[cut:wed]]; B[wed:] = [swap(b, {"me": "groom", "luna": "bride"}) for b in B[wed:]]
for b in B[cut:]:
    for s_ in b.get("signs", []):
        if s_.get("over") == "me": s_["over"] = "mb"

cast = dict(me="finn", me2="finn_fork", mb="finn_fork", groom="finn_groom", bride="luna_bride", toby="toby", luna="luna", blaze="blaze", hazel="hazel", os="oscar", maya="sunny", kid="cody", cz="vince", ghost="grey", nana="nana_bea", mom="elena", mom2="elena", teacher="mr_pickett", mayor="mayor_plum")
p = os.path.join(R, "bounce", "clips", "google_name")
want = open(os.path.join(p, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
for q in (os.path.join(p, "plan.json"), os.path.join(R, "scripts", "google_name_plan.json")):
    json.dump(dict(title="Can You Microwave A Fork?", caption_y=.74, cast=cast, beats=B), open(q, "w"), indent=1)
print(len(B), "beats")
