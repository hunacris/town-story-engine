"""Writes the scene plan for "Two and a Half" -> bounce/clips/count_to_three/plan.json"""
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
def love(who, show=0, **k): return sign("LOVE YOU", show, over=who, **dict(dict(size=.62, z=7.0), **k))
def heart(x, y, z, at="w0", n=0, up=2.6, sc=.55):
    """A heart that pops and floats up from `at`."""
    p = lambda dt: "%s+%.2f" % (at, dt + n * .13)
    return pr("heart", x, y, z, "heart", show=p(0), path=[[p(0), x, y, 0, z, 0, .1], [p(.14), x, y, 14, z + .5, 0, sc * 1.25], [p(.3), x + .15, y, -8, z + .9, 0, sc], [p(1.3), x - .2, y, 10, z + up, 0, sc]])
def beat(text, set_, place, do, shots, life=(0, 0), **k): B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))
sit = lambda who, on, **k: D(who, "sit", on=on, pre=True, **k)
PH = {"rarm.swing": 95, "rarm.raise": -10, "head.nod": 10}
EAR = {"rarm.swing": 134, "rarm.raise": -13, "rarm.twist": 12, "head.tilt": -6}
OPEN = {"arms.swing": (70, 70), "arms.raise": (52, 52), "torso.pitch": 6}
def phone(who, pose=EAR, face=None, at=0): return [D(who, "hold", at, item="phone"), D(who, "pose", at, pose=pose, keep=True, **({"pre": True} if at == 0 else {}))] + ([F(who, face, at)] if face else [])
RED, GOLD = "#ef4444", "#facc15"
CAF, HALL, DW, BR, CL, DR, GA, VR, BUS, SF = "cafeteria", "school_hall", "driveway", "bedroom", "classroom", "dining_room", "garage", "vince_room", "bus_inside", "school_front"

KI = "kitchen"
RED2, BLUE = "#ff4040", "#3b9dff"
def shout(text, show=0, over="mom", **k): return sign(text, show, over=over, **dict(dict(size=.48, z=6.4, color=RED2, sfx="thud"), **k))
def poof(who, at=0, frm=2.4): return [D(who, "unturkey", at), D(who, "zmove", at, **{"from": frm, "to": 0, "dur": .2})]
def T(at, dt): return at + dt if isinstance(at, (int, float)) else "%s+%.2f" % (at, dt)
def cloud(x, y, at=0, k=1.0):
    """A white puff: full size as they appear, gone 0.4 s later."""
    return pr("poof_cloud", x, y - 2.6, .2, "poof", show=at, hide=T(at, .42), path=[[at, x, y - 2.6, 0, .2, 0, .8 * k], [T(at, .07), x, y - 2.6, 20, .3, 0, 1.4 * k], [T(at, .2), x, y - 2.6, 40, 1.0, 0, 1.15 * k], [T(at, .42), x, y - 2.6, 70, 2.4, 0, .05]])
def dust(at): return [["ui_pop", at, .9], ["sparkle", at, .5]]
def pac(who="baby"): return [D(who, "wear", 0, item="pacifier")]
BROKEN = pr("vase_broken", 0, 0, 0, "vase")
def broken(x, y): return dict(BROKEN, pos=[x, y, 0])


OF, BE, BG, TG = "office", "beach", "beach_gone", "baseplate"
PH0 = {"rarm.swing": 95, "rarm.raise": -10, "head.nod": 10}
FING = {"rarm.swing": 165, "rarm.raise": -8, "larm.raise": 18}
UP = "both_arms_up"
def pile(x, y): return [pr("sink_island", x, y, 0, "sink_island"), pr("dish_mountain", x + 1.6, y, 3.2, "plates")]
def clean(x, y): return [pr("sink_island", x, y, 0, "sink_island"), pr("dishes_clean", x + 2.0, y, 3.2, "plates")]
def helmets(*w): return [D(k, "wear", 0, item="army_helmet") for k in w]
def count(text, face, az, size="medium", h="ground", n=.95, **k):
    """Mom counts: finger up, the number slams in."""
    return ([PO("mom", FING, 0, face, pre=True), F("mom", face)], [S(0, "mom", size, az, h, kick=.05)], [shout(text, 0, z=7.4 if size == "medium" else 6.3, size=n, **k)])
def rings(x, y, at=0, n=4, gap=.33):
    out = []
    for i in range(n):
        a = T(at, i * gap)
        out.append(pr("siren_ring", x, y, 8.4, "ring", show=a, hide=T(at, i * gap + .8), path=[[a, x, y, 0, 8.4, 0, .6], [T(at, i * gap + .8), x, y, 0, 8.4, 0, 5.0]]))
    return out

# ---- the rule
beat("In this town,", DW, {"hm": [0, 3.2, 0], "t1": [-3.6, -1.4, 10], "t2": [3.8, -1.8, -10], "t3": [-1.6, -5.6, 0]},
     [F("hm", "scream"), PO("hm", UP, 0, "scream", pre=True), D("t1", "launch", 0, v=9), D("t2", "launch", .1, v=8), D("t3", "launch", .3, v=8)],
     [S(0, "hm", "medium", 0, "ground", kick=.05)], signs=[shout("THREE!", 0, "hm", z=6.6, size=.62)],
     props=[pr("car", 6.0, -7.0, 0, "car", path=[[0, 6.0, -7, 10, 1.0, 0], [.5, 4.6, -7, 40, 7.5, 40], [1.1, 1.0, -8, 110, 19, 150]])], sfx=[["punch", 0, 1.0], ["whoosh", 0, 1.0]])
beat("if your mom counts to three,", DW, {"hm": [2.0, .4, 28], "hk": [-2.4, 1.0, -25]}, [F("hm", "furious"), PO("hm", FING, 0, "furious", pre=True), F("hm", "scream", "w5"), F("hk", "terror"), PO("hk", "hands_on_head", "w1", "terror")],
     [S(0, ["hm", "hk"], "medium", 0, "chest"), S("w4", "hm", "close", 0, punch="w5")], life=(2, 0), signs=[shout("1", 0, "hm", hide="w3", z=7.3, size=.9), shout("2", "w3", "hm", hide="w4", z=7.3, size=.9), shout("3", "w5", "hm", z=6.3, size=.8)])
LA = {"t1": [-5.2, .6, 10], "t2": [5.2, .4, -10], "t3": [0, 2.0, 0], "t4": [-2.7, -6.4, 0], "t5": [2.7, -6.8, 0]}
beat("the whole town", DW, LA, [D("t3", "launch", .05, v=6, acc=22), D("t1", "launch", .15, v=6, acc=22), D("t2", "launch", .3, v=6, acc=22), D("t4", "launch", .42, v=6, acc=22), D("t5", "launch", .5, v=6, acc=22)],
     [S(0, ["t1", "t2", "t3"], "medium", 0, "ground", amount=.05, shake=[0, 1.0, .015])], sfx=[["rise", 0, .9], ["whoosh", .1, 1.0]], flash_at="w2+0.35")
HOLE = [pr("crater", 0, -10.5, 0, "crater"), pr("town_sign", 4.6, .2, 0, "sign", yaw=-8)]
beat("is gone.", TG, {"hm": [-.6, 1.4, -8], "hk": [-4.4, 2.0, -14]}, [F("hm", "worried"), F("hk", "shock"), D("hk", "look", "w1", turn=-20), PO("hm", "shrug", "w1", "worried")],
     [S(0, ["hk", "hm", "prop:sign"], "medium", 0, "high", amount=.08)], props=HOLE)
beat("Forever.", TG, {"hk": [1.0, 1.6, 0]}, [F("hk", "blank")], [S(0, ["hk", "prop:sign"], "medium", 0, "chest", kick=.05)], props=HOLE, sfx=[["thud", 0, 1.0]])
# ---- 1987
beat("In 1987, one mom", BE, {"bm": [0, 1.0, 0]}, [D("bm", "wear", 0, item="shades"), PO("bm", FING, "w2", "angry"), F("bm", "angry")],
     [S(0, "bm", "medium", 0, amount=.15), S("w2", "bm", "medium", -8, "ground")], props=[pr("beach_kit", -2.6, -6.5, 0, "umbrella")], signs=[sign("1987", 0, over="bm", z=6.8, hide="w2", size=.7, color=GOLD), shout("2", "w3", "bm", z=7.3, size=.9)])
beat("got to three.", BE, {"bm": [0, 1.0, 0], "b1": [-4.4, -2.4, 10], "b2": [4.4, -2.8, -10]}, [D("bm", "wear", 0, item="shades"), PO("bm", FING, 0, "scream", pre=True), F("bm", "scream"), F("b1", "terror"), F("b2", "terror"), D("b1", "launch", "w2", v=7), D("b2", "launch", "w2+0.08", v=7)],
     [S(0, "bm", "medium", 6, "ground", punch="w2", shake=["w2", "w2+0.8", .02])], signs=[shout("3", "w2", "bm", z=7.3, size=1.0)], flash_at="w2+0.55", sfx=[["punch", "w2", 1.0]])
beat("We used to have a beach.", BG, {"b1": [-1.8, 1.4, -6]}, [D("b1", "hold", 0, item="cookie" if False else "soda"), F("b1", "sad"), D("b1", "look", "w3", turn=-24), F("b1", "teary", "w5")],
     [S(0, ["b1", "prop:beach"], "medium", 0, "high", amount=.08, punch="w5")], props=[pr("crater", 0, -10.5, 0, "crater"), pr("beach_sign", 3.0, -.4, 0, "beach", yaw=-6), pr("rubber_duck", -4.6, 1.0, 0, "duck")])
# ---- the loophole
beat("But there's a loophole.", KI, {"mom": [0, .8, 0]}, [F("mom", "smug"), PO("mom", "arms_crossed", .05, "smug"), F("mom", "evil", "w3")], [S(0, "mom", "medium", -8, "ground", punch="w3")], signs=[sign("LOOPHOLE", 0, over="mom", z=6.6, size=.5, color=GOLD)])
beat("Moms are allowed to use fractions.", KI, {"mom": [0, .8, 0]}, [D("mom", "hold", 0, item="fraction_book", face="smug"), F("mom", "evil", "w5")], [S(0, "mom", "medium", 8), S("w5-0.1", "mom", "close", 0, punch="w5")],
     signs=[sign("2 1/2", "w3", over="mom", z=6.7, hide="w5-0.1", color=RED2, size=.7, sfx="ding")])
# ---- Finn
beat("I'm Finn.", BR, {"me": [0, .8, 0]}, [D("me", "wear", 0, item="headset"), D("me", "wave", .02, face="happy")], [S(0, "me", "medium", 8)])
beat("On Sunday, I was one level away from winning.", BR, {"me": [0, .8, 0]}, [D("me", "wear", 0, item="headset"), D("me", "hold", 0, item="controller", face="joy"), D("me", "look", "w2", turn=18), F("me", "smug", "w5"), D("me", "look", "w4", turn=0), F("me", "joy", "w7")],
     [S(0, ["me", "prop:tv"], "medium", 0, amount=.15), S("w4", "me", "medium", -10, "ground", punch="w7")], props=[pr("console", 3.4, -2.6, 0, "tv")], signs=[sign("SUNDAY", 0, over="me", z=6.5, hide="w4", size=.42, dx=.9, color="#f97316"), sign("LEVEL 99", "w4", over="me", z=6.7, size=.52, color=GOLD, sfx="ui_maximize")])
beat("\"Finn. Dishes.\"", KI, {"mom": [-2.0, 1.2, -5]}, [PO("mom", "hips", 0, "angry", pre=True), F("mom", "angry"), D("mom", "point", "w1", xy=[2.6, 3.6], face="furious")], [S(0, "mom", "medium", 0), S("w1-0.05", ["mom", "prop:plates"], "medium", 0, "chest", kick="w1", amount=.08)], props=pile(.6, -2.4), sfx=[["plate", "w1", .8]])
beat("\"One sec.\"", BR, {"me": [0, .8, 0]}, [D("me", "wear", 0, item="headset"), D("me", "hold", 0, item="controller", face="happy"), F("me", "smug", "w1")], [S(0, "me", "close", 8)])
Q = {"n1": [-4.4, .8, -10], "n2": [0, 2.0, 0], "n3": [4.4, .4, 10]}
beat("The whole street went quiet.", DW, Q, [F("n1", "happy"), F("n2", "happy"), F("n3", "happy"), D("n1", "wave", 0, face="happy")] + [D(k, "shock", "w3+%.2f" % (i * .08)) for i, k in enumerate(Q)] + [F(k, "shock", "w3+%.2f" % (i * .08)) for i, k in enumerate(Q)] + [D(k, "look", "w4", turn=20) for k in Q] + [F(k, "terror", "w4") for k in Q],
     [S(0, list(Q), "medium", 0, "chest", amount=.1), S("w3", "n2", "medium", 8, punch="w4")], sfx=[["ui_scratch", "w3", 1.0]])
beat("\"I'm counting to three.\"", KI, {"mom": [0, .8, 0]}, [PO("mom", "hips", 0, "angry", pre=True), F("mom", "angry"), PO("mom", FING, "w3", "furious"), F("mom", "furious", "w3")], [S(0, "mom", "medium", -10, "ground", punch="w3")], props=pile(4.2, -4.4))
d, s, g = count("1", "angry", 8)
beat("\"One.\"", KI, {"mom": [0, .8, 0]}, d, s, signs=g, props=pile(4.2, -4.4), sfx=[["thud", 0, 1.0]])
beat("Every siren in town went off.", DW, {"n1": [-3.9, .6, -12], "n3": [3.9, .4, 12]}, [F("n1", "scream"), F("n3", "terror"), PO("n1", "hands_on_head", .1, "scream"), PO("n3", "hands_on_head", .3, "terror"), D("n1", "look", "w1", nod=-12), D("n3", "look", "w1", nod=-12)],
     [S(0, "prop:siren", "medium", 0, "ground", kick=.05, amount=.1), S("w3", ["n1", "n3", "prop:siren"], "medium", 0, "chest", kick="w4", amount=.06)], look="dusk",
     props=[pr("siren", 0, -4.0, 0, "siren", path=[[0, 0, -4, 0, 0, 0], [3, 0, -4, 720, 0, 0]]), pr("siren", -8.5, -14, 0, "siren2", path=[[0, -8.5, -14, 0, 0, 0], [3, -8.5, -14, -720, 0, 0]]), pr("siren", 8.5, -14, 0, "siren3", path=[[0, 8.5, -14, 0, 0, 0], [3, 8.5, -14, 720, 0, 0]])] + rings(0, -4.0, 0, 5), sfx=[["fire_alarm", 0, .75]])
beat("The neighbors grabbed their kids and ran.", DW, {"n1": [9.4, -1.8, 90], "k1": [7.8, 2.4, 90], "n3": [16.4, -2.2, 90], "k2": [14.6, 1.6, 90]},
     [D("n1", "run", 0, to=[-8.8, -1.8], stop=False), D("k1", "run", 0, to=[-10.4, 2.4], stop=False), D("n3", "run", 0, to=[-1.8, -2.2], stop=False), D("k2", "run", 0, to=[-3.6, 1.6], stop=False), F("n1", "scream"), F("k1", "sob"), F("n3", "terror"), F("k2", "joy")],
     [S(0, "k1", "medium", 48, "chest", follow=True, amount=.05, pose_at=.15), S("w4", "k2", "medium", 48, "chest", follow=True, amount=.05, pose_at="w4+0.1")], look="dusk", sfx=[["whoosh", 0, .8], ["whoosh", "w4", .8]], life=(4, 0))
beat("Dad ran past me with a suitcase.", DW, {"me": [-3.0, -1.6, -20], "dad": [8.0, 1.6, 90]}, [D("dad", "hold", 0, item="suitcase_hand", arm="down"), D("dad", "run", 0, to=[-14, 1.6], stop=False), F("dad", "scream"), F("me", "sus"), F("me", "shock", "w3"), D("me", "look", "w3", turn=25)],
     [S(0, "dad", "medium", 48, "chest", follow=True, amount=.05, pose_at=.15), S("w4", "me", "medium", 0, "chest", punch="w6")], look="dusk", sfx=[["whoosh", 0, 1.0]], signs=[sign("DAD?!", "w5", over="me", z=6.5, size=.6, color=GOLD)])
beat("\"Good luck, buddy.\"", DW, {"dad": [0, .8, -14]}, [D("dad", "hold", 0, item="suitcase_hand", arm="down"), F("dad", "worried"), D("dad", "wave", .05, side="l", face="worried"), F("dad", "teary", "w2")], [S(0, "dad", "medium", 6, amount=.35)], look="dusk", life=(3, 0))
d, s, g = count("2", "furious", -8)
beat("\"Two.\"", KI, {"mom": [0, .8, 0]}, d, s, signs=g, props=pile(4.2, -4.4), sfx=[["thud", 0, 1.0]])
# ---- the army
ARMY = {"s1": [-4.7, 1.0, -6], "s2": [4.7, 1.0, 6], "s3": [0, -5.3, 0]}
RIDE = [D("s3", "zmove", 0, pre=True, **{"from": 4.35, "to": 4.35, "dur": .1})]
TK = lambda path: pr("tank", 0, -6, 0, "tank", path=path)
beat("The army showed up.", DW, {"s1": [-5.2, -4.0, 0], "s2": [5.2, -4.0, 0], "s3": [0, -11.3, 0]}, helmets(*ARMY) + RIDE + [D("s3", "slide", 0, dist=6.0, dur=1.0), PO("s3", "point", "w2", "angry")] + [D(k, "run", 0, to=ARMY[k][:2], stop=True) for k in ("s1", "s2")] + [F(k, "angry") for k in ARMY],
     [S(0, ["s1", "s2", "prop:rider"], "medium", 0, "chest", kick="w2", amount=.1, pose_at=.8)], look="dusk", props=[TK([[i * .1, 0, -10.5 + 6 * (1 - (1 - i * .1) ** 3), 0, 0, 0] for i in range(11)])], frames=[dict(name="rider", pos=[0, -4.5, 4.35], size=[2, 2, 5.4])], sfx=[["metal_heavy", 0, .8], ["metal_heavy", .5, .7], ["thud", .9, .8]])
beat("Then they saw", DW, ARMY, helmets(*ARMY) + RIDE + [F(k, "angry") for k in ARMY] + [D(k, "shock", "w2+%.2f" % (i * .07)) for i, k in enumerate(ARMY)] + [F(k, "terror", "w2+%.2f" % (i * .07)) for i, k in enumerate(ARMY)],
     [S(0, ["s1", "s2", "prop:rider"], "medium", 0, "chest", punch="w2", amount=.08)], look="dusk", props=[TK([[0, 0, -4.5, 0, 0, 0], [1.6, 0, -4.5, 0, 0, 0]])], frames=[dict(name="rider", pos=[0, -4.5, 4.35], size=[2, 2, 5.4])])
beat("my mom.", KI, {"mom": [0, .8, 0]}, [PO("mom", "arms_crossed", 0, "evil", pre=True), F("mom", "evil")], [S(0, "mom", "medium", 0, "chest", kick=.05, amount=.5)], props=pile(4.2, -4.4), sfx=[["thud", 0, 1.0]])
beat("The army went home.", DW, {"s1": [2.0, 1.6, 90], "s2": [6.4, -2.6, 90], "s3": [8.6, 1.8, 90]}, helmets(*ARMY) + [D("s1", "run", 0, to=[-13, 1.4], stop=False), D("s2", "run", 0, to=[-8.6, -2.6], stop=False), D("s3", "run", 0, to=[-6.4, 1.8], stop=False)] + [F(k, "scream") for k in ARMY],
     [S(0, "s1", "medium", 48, "chest", follow=True, amount=.05, pose_at=.15)], look="dusk", props=[TK([[0, 0, -7.2, 0, 0, 0], [1.4, 0, -20, 0, 0, 0]])], sfx=[["whoosh", 0, .9], ["metal_heavy", .2, .6]])
# ---- the president
beat("My phone rang.", BR, {"me": [0, .8, 0]}, [D("me", "hold", 0, item="phone"), PO("me", PH0, 0, "sus", pre=True), F("me", "sus"), F("me", "shock", "w2")], [S(0, "me", "medium", 8, amount=.4, punch="w2", shake=["w2", "w2+0.4", .006])], signs=[sign("RING RING", "w1", over="me", z=6.5, size=.46, color=BLUE, sfx="ui_question")])
beat("It was the president.", OF, {"pres": [0, .8, 0]}, phone("pres", EAR, "worried") + [F("pres", "terror", "w3")], [S(0, "pres", "medium", 0, "chest", punch="w3", amount=.3)], signs=[sign("PRESIDENT", "w3", over="pres", z=6.7, size=.46, color=GOLD)])
beat("\"Finn. Please.", OF, {"pres": [0, .8, 0]}, phone("pres", EAR, "worried") + [F("pres", "worried"), F("pres", "terror", "w1"), D("pres", "look", "w1", nod=8)], [S(0, "pres", "close", 6), S("w1-0.05", "pres", "medium", -10, "chest", kick="w1")])
beat("Do the dishes.", OF, {"pres": [0, .8, 0]}, phone("pres", EAR, "scream") + [F("pres", "scream"), PO("pres", dict(EAR, **{"larm.swing": 90, "larm.raise": 20, "torso.pitch": 10}), .1, "scream")], [S(0, "pres", "close", -4, punch="w2")])
beat("I have a family.\"", OF, {"pres": [0, .8, 0]}, [D("pres", "hold", 0, item="family_photo", face="teary"), F("pres", "teary"), F("pres", "sob", "w3")], [S(0, "pres", "medium", 6, amount=.35)])
beat("\"I can't pause it. It's online.\"", BR, {"me": [-1.2, .8, 0]}, phone("me", EAR, "worried") + [D("me", "wear", 0, item="headset"), PO("me", dict(EAR, **{"larm.raise": 48, "larm.swing": 40}), "w1", "worried"), F("me", "sad", "w4")], [S(0, "me", "medium", -8, punch="w2"), S("w4", ["me", "prop:tv"], "medium", 0, amount=.12)], props=[pr("console", 2.4, -1.8, 0, "tv")], signs=[sign("ONLINE", "w5", over="me", z=6.5, size=.5, color="#22c55e")])
beat("The president started crying.", OF, {"pres": [0, .8, 0]}, phone("pres", EAR, "teary") + [F("pres", "teary"), PO("pres", dict(EAR, **{"torso.pitch": 14, "head.nod": 16, "larm.swing": 130, "larm.twist": 30}), "w2", "sob"), F("pres", "sob", "w2")], [S(0, "pres", "medium", 0), S("w3-0.05", "pres", "close", 8, punch="w3")], signs=[sign("WAAAH", "w3", over="pres", z=6.2, size=.36, color=BLUE, sfx="ui_error")])
d, s, g = count("2 1/2", "scream", 0, n=.7)
beat("\"Two and a half.\"", KI, {"mom": [0, .8, 0]}, d + [F("mom", "furious")], s, signs=g, props=pile(4.2, -4.4), look="room_night", sfx=[["thud", 0, 1.0]])
beat("The house started shaking.", BR, {"me": [-1.0, .8, 0]}, [D("me", "wear", 0, item="headset"), F("me", "shock"), PO("me", {"arms.raise": (60, 60), "torso.roll": 8}, .1, "terror"), PO("me", {"arms.raise": (60, 60), "torso.roll": -9}, "w2", "terror"), PO("me", {"arms.raise": (70, 70), "torso.roll": 10}, "w3", "scream")],
     [S(0, ["me", "prop:lamp"], "medium", 0, "chest", shake=[0, 2.0, .03], amount=.1)], props=[pr("console", -5.0, -2.6, 0, "tv2"), pr("lamp", 2.6, -.8, 0, "lamp", path=[[0, 2.6, -.8, 0, 0, 0], ["w1", 2.8, -.8, 20, .3, 8], ["w2", 2.4, -.8, -20, .1, -10], ["w3", 2.8, -.6, 10, .4, -30], ["w3+0.3", 2.8, .3, 10, .3, -88]]), pr("soccer_ball", 4.2, 1.4, 0, "ball", path=[[0, 4.2, 1.4, 0, 0, 0], [.3, 3.6, 1.5, 60, 2.2, 0], [.6, 2.9, 1.8, 120, 0, 0], [.95, 2.0, 2.1, 180, 1.6, 0], [1.3, 1.4, 2.4, 240, 0, 0]])],
     sfx=[["rise", 0, .9], ["metal_heavy", .1, .7], ["plate", .5, .8], ["wood_knock", .3, .8], ["wood_knock", .8, .8]])
d, s, g = count("2 3/4", "scream", 0, size="close", h="chest", n=.55)
beat("\"Two and three quarters.\"", KI, {"mom": [0, .8, 0]}, d, [dict(s[0], shake=[0, 1.6, .012])], signs=g, props=pile(4.2, -4.4), look="room_night", sfx=[["thud", 0, 1.0], ["rise", .3, .6]])
# ---- the reveal
beat("That's when I realized.", BR, {"me": [0, .8, 0]}, [D("me", "wear", 0, item="headset"), D("me", "hold", 0, item="controller", face="sus"), F("me", "sus"), F("me", "shock", "w3")], [S(0, "me", "medium", 8, amount=.5, punch="w3")], sfx=[["ding", "w3", .8]])
beat("She was running out of fractions.", KI, {"mom": [0, .8, 0]}, [D("mom", "hold", 0, item="fraction_book", face="worried"), F("mom", "worried"), D("mom", "look", "w2", turn=14, nod=8), F("mom", "sus", "w3"), F("mom", "terror", "w5")], [S(0, "mom", "medium", 6), S("w3", "mom", "close", 0, punch="w5")],
     signs=[shout("2 7/8 ?", "w1", z=6.8, hide="w3", size=.55, sfx="ui_question")], not_shown={"running": "running out = the last page"})
beat("So I dropped the controller.", BR, {"me": [0, .8, 0]}, [D("me", "wear", 0, item="headset"), D("me", "hold", 0, item="controller", until="w2", face="shock"), F("me", "terror"), PO("me", UP, "w2+0.22", "scream")], [S(0, "me", "medium", 0, "chest", kick="w4")],
     props=[pr("controller", 1.3, 2.7, 0, "controller", scale=1.7, show="w2", path=[["w2", 1.3, 2.7, 0, 3.4, 0, 1.7], ["w2+0.18", 1.2, 3.0, 60, 2.6, 60, 1.7], ["w2+0.36", 1.1, 3.2, 120, .1, 0, 1.7], ["w2+0.5", 1.1, 3.3, 150, .8, -30, 1.7], ["w2+0.66", 1.0, 3.4, 170, .1, 0, 1.7]])], sfx=[["wood_knock", "w2+0.36", 1.0], ["wood_knock", "w2+0.66", .6]])
beat("I slid into the kitchen.", KI, {"me": [4.6, -1.2, 40]}, [F("me", "scream"), PO("me", {"torso.pitch": -14, "arms.raise": (55, 55), "legs.swing": 14}, 0, "scream", pre=True), D("me", "slide", 0, dist=6.0, dur=1.0)],
     [S(0, "me", "medium", 22, "chest", follow=True, amount=.05, kick="w4")], sfx=[["whoosh", 0, 1.0], ["ui_scratch", .1, .8]], props=[pr("sink_island", -4.6, -3.0, 0, "sink_island"), pr("dish_mountain", -4.0, -3.0, 3.2, "plates")])
beat("Forty plates.", KI, {"me": [-1.8, -1.6, -8]}, [D("me", "zmove", 0, pre=True, **{"from": 1.35, "to": 1.35, "dur": .1}), F("me", "terror"), D("me", "look", 0, turn=-20, nod=-14)], [S(0, ["me", "prop:plates"], "medium", 0, "chest", amount=.2, kick=.05)], props=[pr("sink_island", 1.0, .8, 0, "sink_island"), pr("dish_mountain", 2.0, .8, 3.2, "plates")], signs=[sign("x40", "w1", pos=[2.0, .8, 8.6], color=RED2, size=.8, sfx="thud")])
STOOL = [D("me", "zmove", 0, pre=True, **{"from": 1.35, "to": 1.35, "dur": .1})]     # Finn stands on a step
WASH = [pr("sink_island", 0, 1.0, 0, "sink_island"), pr("dish_mountain", 3.0, .6, 3.2, "plates", scale=.62)]
beat("Nine seconds.", KI, {"me": [-.4, -1.4, 0]}, STOOL + [F("me", "scream"), D("me", "loop", 0, kind="scrub")], [S(0, "me", "medium", 0, "chest", amount=.3)], props=WASH, signs=[shout("0:09", 0, "me", z=8.1, hide="w1", size=.75), shout("0:08", "w1", "me", z=8.1, size=.75)], sfx=[["ui_toggle", 0, 1.0], ["ui_toggle", "w1", 1.0]])
beat("I have never washed a plate before.", KI, {"me": [-.4, -1.4, 0]}, STOOL + [D("me", "hold", 0, item="plate_dirty", face="worried"), F("me", "worried"), F("me", "dizzy", "w2"), PO("me", {"rarm.swing": 95, "larm.swing": 95, "larm.raise": -22}, 0, "worried", pre=True), D("me", "look", "w3", turn=-10, nod=14), D("me", "wear", "w4", item="foam"), F("me", "terror", "w5")],
     [S(0, "me", "medium", -6, "chest"), S("w4", "me", "close", 6, punch="w4")], props=WASH + [pr("foam_blob", -2.4, 1.0, 3.2, "foam")], sfx=[["ui_pop", "w4", .8]], signs=[shout("0:04", "w1", "me", z=8.1, hide="w4", size=.75)])
# ---- three?
beat("\"Thr...\"", KI, {"mom": [0, .8, 0]}, [PO("mom", FING, 0, "scream", pre=True), F("mom", "scream")], [S(0, "mom", "close", 0, amount=.6, shake=[0, .7, .02])], look="room_night", signs=[shout("2.99", 0, z=6.3, size=.6)])
beat("\"Done!\"", KI, {"me": [-.6, -1.4, 0]}, STOOL + [F("me", "joy"), PO("me", UP, 0, "joy", pre=True), D("me", "wear", 0, item="foam")], [S(0, "me", "medium", 0, "chest", kick=.05, amount=.2)], props=[pr("sink_island", 0, 1.0, 0, "sink_island"), pr("dishes_clean", 2.4, .8, 3.2, "plates")], sfx=[["sparkle", 0, 1.0], ["ding", .05, .9]])
MM = {"mom": [-2.4, 1.0, -30]}
beat("Mom looked at the sink.", KI, {"mom": [-2.2, .9, -14]}, [F("mom", "angry"), D("mom", "look", "w1", turn=-22, nod=8), F("mom", "sus", "w4")], [S(0, ["mom", "prop:plates"], "medium", 0, "chest", amount=.12)], props=clean(.4, -2.0), sfx=[["sparkle", "w3", .7]])
beat("Mom looked at me.", KI, {"mom": [-2.4, .8, -30], "me": [2.4, .8, 30]}, [F("mom", "sus"), D("mom", "look", "w1", turn=-8), F("me", "worried"), F("me", "terror", "w3"), D("me", "wear", 0, item="foam")], [S(0, ["mom", "me"], "medium", 0, "chest", amount=.12, punch="w3")])
beat("\"Thank you, sweetie.\"", KI, {"mom": [0, .8, 0]}, [F("mom", "happy"), PO("mom", {"arms.swing": (60, 60), "arms.raise": (20, 20), "head.tilt": 10}, .05, "love"), F("mom", "love", "w2")], [S(0, "mom", "close", 0, amount=.4)], signs=[], sfx=[["sparkle", 0, .9]], props=[pr("heart", 1.6, .6, 5.2, "heart", scale=.4, path=[[0, 1.2, .6, 0, 5.2, 0, .1], [.15, 1.2, .6, 10, 5.6, 0, .4], [1.0, 1.3, .6, -10, 6.6, 0, .4]])])
CH = {"n1": [-5.6, -1.4, -8], "n2": [-2.8, .4, -4], "n3": [5.6, -1.4, 8], "k1": [2.8, .8, 4], "s1": [0, 2.0, 0]}
CHD = helmets("s1") + [PO(k, UP, 0, "joy", pre=True) for k in CH] + [F(k, "joy") for k in CH]
beat("The whole town cheered.", DW, CH, CHD + [D(k, "hop", .1 + .13 * i) for i, k in enumerate(CH)] + [D(k, "hop", .75 + .11 * i) for i, k in enumerate(CH)], [S(0, list(CH), "medium", 0, "chest", amount=.12, kick="w3")], life=(3, 0), props=[pr("balloons", -6.6, -3, 0, "balloons"), pr("balloons", 6.6, -3, 0, "balloons2")], sfx=[["sparkle", 0, .9], ["rise", .1, .6], ["sparkle", "w3", .9]])
beat("The president gave me a medal.", DW, {"pres": [-2.3, .8, -28], "me": [2.3, .8, 24]}, [F("pres", "joy"), D("pres", "hold", 0, item="medal_hand", until="w4"), F("me", "happy"), D("me", "wear", "w4", item="medal"), F("me", "joy", "w5"), PO("me", "hips", "w5", "smug"), D("pres", "clap", "w5")],
     [S(0, ["pres", "me"], "medium", 0, amount=.1), S("w4-0.05", "me", "medium", 4, "chest", punch="w5")], life=(3, 0), sfx=[["ding", "w4", .9], ["sparkle", "w4", .8]])
beat("Dad came back.", DW, {"dad": [3.4, .8, 90]}, [D("dad", "hold", 0, item="suitcase_hand", arm="down"), D("dad", "walk", 0, to=[-3, 1.0], stop=True), F("dad", "happy"), D("dad", "look", "w1", turn=-30)], [S(0, "dad", "medium", 42, "chest", follow=True, amount=.06)], life=(3, 0))
beat("Then Mom picked up one dirty pan.", KI, {"mom": [0, .8, 0]}, [F("mom", "happy"), PO("mom", {"torso.pitch": 24, "rarm.swing": 50}, 0, "happy", pre=True), D("mom", "hold", "w2", item="dirty_pan", face="sus"), F("mom", "sus", "w4"), F("mom", "angry", "w6")],
     [S(0, "mom", "medium", 16), S("w4", ["mom", "prop:pan"], "medium", 18, amount=.3, kick="w5")], frames=[dict(name="pan", pos=[1.7, 2.6, 3.0], size=[3.2, 1, 4.4])], sfx=[["metal", "w2", 1.0], ["ui_scratch", "w5", .9]])
beat("\"Finn. What's this?\"", KI, {"mom": [0, .8, 0]}, [D("mom", "hold", 0, item="dirty_pan", face="furious"), F("mom", "angry"), F("mom", "furious", "w1")], [S(0, ["mom", "prop:pan"], "medium", 18, "chest", punch="w1", amount=.15)], frames=[dict(name="pan", pos=[1.7, 2.6, 3.0], size=[3.2, 1, 4.4])])
beat("\"It's... soaking.\"", KI, {"me": [0, .8, 0]}, [D("me", "wear", 0, item="medal"), F("me", "worried"), D("me", "look", 0, turn=20), PO("me", "shrug", "w1", "happy"), D("me", "look", "w1", turn=0)], [S(0, "me", "medium", 6, amount=.35), S("w1-0.05", "me", "close", 0, punch="w1")])
beat("The cheering stopped.", DW, CH, CHD + [F(k, "shock", "w1+0.%d" % (i % 4)) for i, k in enumerate(CH)] + [PO(k, "neutral", "w2+0.%d" % (i % 3), "terror") for i, k in enumerate(CH)], [S(0, list(CH), "medium", 0, "chest", amount=.1, punch="w2")], life=(0, 0), sfx=[["ui_scratch", "w2", 1.0]], look="dusk")
beat("Dad picked up his suitcase.", DW, {"dad": [0, .8, 0]}, [F("dad", "happy"), F("dad", "blank", "w1"), PO("dad", {"torso.pitch": 20, "rarm.swing": 18, "head.nod": 8}, "w1", "blank"), D("dad", "hold", "w2", item="suitcase_hand", arm="down"), PO("dad", {"torso.pitch": 0, "rarm.swing": 0, "head.nod": 0}, "w3", "blank"), D("dad", "look", "w4", turn=28)],
     [S(0, "dad", "medium", 0, "chest", amount=.2)], props=[pr("suitcase_hand", 1.5, 1.2, 0, "suitcase", hide="w2")], look="dusk", sfx=[["wood_knock", "w2", .6]], life=(0, 0))
beat("\"One.\"", KI, {"mom": [0, .8, 0]}, [PO("mom", FING, 0, "furious", pre=True), F("mom", "furious")], [S(0, "mom", "close", 0, kick=.05, amount=.5)], signs=[shout("1", 0, z=6.3, size=.8)], look="room_night", sfx=[["thud", 0, 1.0], ["fire_alarm", .15, .5]])
B = [b for b in B if b]

cast = dict(me="finn", mom="elena", dad="hank", pres="president", hm="joy", hk="poppy", bm="coral", b1="toby", b2="daisy", t1="dash", t2="miss_dolly", t3="mr_parcel", t4="luna", t5="big_sal",
            n1="miss_dolly", n2="mr_parcel", n3="big_sal", k1="sunny", k2="oscar", s1="soldier_a", s2="soldier_b", s3="soldier_a")
scales = dict(hk=[.8, 1.1], k1=[.8, 1.1], k2=[.8, 1.1])
p = os.path.join(R, "bounce", "clips", "count_to_three")
want = open(os.path.join(p, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
json.dump(dict(title="Two and a Half", cast=cast, scales=scales, beats=B), open(os.path.join(p, "plan.json"), "w"), indent=1)
print(len(B), "beats")
