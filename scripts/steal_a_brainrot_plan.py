"""Writes the scene plan for "Don't Name The Crocodile" -> bounce/clips/steal_a_brainrot/plan.json"""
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
ST, LIV, BED, KIT, BATH = "street", "living_room", "bedroom", "kitchen", "bathroom"
NIGHT, DAY, DUSK = dict(), dict(look="day"), dict(look="dusk")
RN = dict(look="room_night")
HX = dict(a=-13, b=0, c=13)
def houses(lit="", skip=""): return [pr("house_%s_%s" % (c, "lit" if c in lit else "dark"), HX[c], -15, 0, "home" + c) for c in "abc" if c not in skip]
HUG = {"arms.swing": (66, 66), "arms.raise": (6, 6), "arms.twist": (30, 30)}       # both arms round Kevin
def kev(who="me", item="kevin_arms", at=0, **k): return [wear(who, item, at, **k), P0(who, HUG)]
CARRY = {"arms.swing": (84, 84), "arms.raise": (0, 0)}
HANDS = {"arms.swing": (165, 165), "arms.raise": (-6, -6)}
SHH = {"rarm.swing": 103, "rarm.twist": 36, "head.nod": 2}
def carriers(spec, item, z, to, yaw=0, t=0, faces="grin", y=None, scale=1.0, name=None, gait="walk"):
    """spec = [(who, dx)] walk side by side with the item held up between them; -> (do, prop)"""
    do = []
    for who, x, yy in spec: do += [P0(who, CARRY), F(who, faces), D(who, gait, t, to=[x + to, yy], stop=False)]
    w0, x0, y0 = spec[0]
    ix = sum(s[1] for s in spec) / len(spec)
    return do, pr(item, ix, y if y is not None else y0, z, name, yaw, scale=scale, **{"with": [w0, ix - x0, (y if y is not None else y0) - y0, z]})
MOB = ["pick", "nana", "mail", "dent", "toby"]

# ---------------------------------------------------------------- the rule
beat("In this town, if you steal a brainrot,", ST, {"me": [-9, 0, -90]}, kev() + [D("me", "run", 0, to=[9, 0], stop=False), F("me", "scream")],
     [S(0, "me", "medium", -66, follow=True, amount=.05), S("w4", "me", "medium", -50, "shoulder", follow=True, amount=.05)], props=houses("abc"),
     followers=[dict(leader="me", n=10, cols=3, gap=4.0, back=4.6, row=7.0, gait="run")], sfx=[["whoosh", 0, 1.0], ["ui_error", .1, .6]], not_shown={"steal": "he runs off with it"})
d1, c1 = carriers([("os", -8.6, -1.4), ("vince", -1.4, -1.4)], "couch", 2.5, 14, y=-1.4)
beat("the whole street can rob you.", LIV, {"me": [0, 2.6, 0], "os": [-8.6, -1.4, -90], "vince": [-1.4, -1.4, -90], "blaze": [9.4, -6.6, 90], "nana": [-5.0, 1.0, -20]},
     d1 + [F("me", "scream"), PO("me", "hands_on_head", 0, "scream", pre=True), P0("blaze", CARRY), F("blaze", "joy"), D("blaze", "walk", 0, to=[1, -6.6], stop=False), F("nana", "smug"), D("nana", "hold", 0, item="toast_plate")],
     [S(0, "prop:robbed", "medium", 0, "chest", amount=.2)], props=[c1, pr("fridge", 5.9, -6.6, .6, yaw=0, **{"with": ["blaze", -3.4, 0, .7]}), pr("mail_leaf", -2.1, -10, 0, "door", yaw=100)],
     frames=[fr("robbed", [0, -2, 0], [13.4, 4, 9.6])], not_shown={"street": "the whole street is inside the house"}, sfx=[["wood_knock", 0, .8], ["metal", "w3", .8]])
beat("Until sunrise.", ST, {"os": [-3.5, -.6, -20], "vince": [3.5, -.6, 20]}, [F("os", "grin"), F("vince", "grin"), F("os", "shock", "w1"), F("vince", "shock", "w1"), look("os", -30, "w1", -8), look("vince", 30, "w1", -8)],
     [S(0, "prop:dawn", "medium", 0, amount=.3, punch="w1")], frames=[fr("dawn", [0, -3, 0], [11.5, 3, 9.0])], **DUSK, props=houses("", "b") + [pr("big_sun", 0, -14, -9, "sunrise", path=[[0, 0, -14, 0, -9, 0], ["w1", 0, -14, 0, -2, 0], ["w1+0.4", 0, -14, 0, .6, 0]])], sfx=[["rise", 0, .8], ["sparkle", "w1", .9]])
# ---------------------------------------------------------------- the uncle
beat("My uncle stole one in 2019.", LIV, {"uncle": [-1.6, -1.5, -8]}, [F("uncle", "grin"), D("uncle", "point", "w2", xy=[2.2, 0], face="joy")], [S(0, ["uncle", "prop:one"], "medium", 0, punch="w2")],
     props=[pr("banana_bro", 2.0, -1.5, 0, "one", yaw=8), pr("couch", 0, -6.8, 0)], signs=[sign("2019", "w5", pos=[0, -2.2, 7.0], size=.8)], look="room", not_shown={"uncle": "the man in the check shirt"})
def tub(who, x, y, h=1.15, yaw=0): return sitat(who, x, y, h, yaw)
LOT = [pr("empty_lot", 0, -13, 0, "lot")] + houses("", "b")
beat("He lives in a bathtub now.", ST, {"uncle": [0, -8.6, 0]}, [tub("uncle", 0, -8.9), F("uncle", "blank"), D("uncle", "look", "w4", turn=22), F("uncle", "sad", "w4")], [S(0, "prop:tubbox", "medium", 0, amount=.4, punch="w4")],
     props=LOT + [pr("bathtub", 0, -8.6, 0), pr("rubber_duck", -2.3, -7.1, 2.75, "duck", scale=.8)], frames=[fr("tubbox", [0, -8.6, 0], [7.4, 3, 6.4])], **DAY, not_shown={"bathtub": "he sits in the tub on the empty lot"})
beat("It's the only thing they left.", ST, {"uncle": [0, -8.6, 0]}, [tub("uncle", 0, -8.9), F("uncle", "sad"), PO("uncle", "shrug", "w3", "sad")], [S(0, "prop:lotbox", "medium", 0, "high", amount=.2)],
     props=LOT + [pr("bathtub", 0, -8.6, 0, "thing"), pr("rubber_duck", -2.3, -7.1, 2.75, "duck", scale=.8)], frames=[fr("lotbox", [0, -11, 0], [15.0, 8, 9.0])], **DAY)
# ---------------------------------------------------------------- rule two
beat("And one more rule.", ST, {"hazel": [0, 0, 0]}, [F("hazel", "talk"), PO("hazel", {"rarm.swing": 165, "rarm.raise": -4}, .05, "smug"), F("hazel", "smug", "w3")], [S(0, "hazel", "medium", 8, punch="w3")], props=houses(), signs=[sign("RULE 2", "w1", over="hazel", z=8.1, size=.6)], **DAY)
ROCK = pr("rock", 1.5, -.4, 0, "something")
beat("If a mom gives something a name,", ST, {"mom": [-2.0, -.4, -30]}, [F("mom", "happy"), D("mom", "point", "w3", xy=[1.9, 1.0], face="happy"), F("mom", "love", "w6")], [S(0, ["mom", "prop:something"], "medium", 0, amount=.15)], props=houses() + [ROCK],
     signs=[sign("DAVE", "w6", pos=[1.5, -.2, 5.0], size=.5, sfx="sparkle")], **DAY, not_shown={"gives": "she gives a rock a name", "give": "she gives a rock a name"})
beat("it's family. Forever.", ST, {"mom": [-1.5, -.4, -50]}, [F("mom", "love"), PO("mom", {"arms.swing": (80, 80), "arms.raise": (14, 14), "arms.twist": (24, 24), "head.tilt": 12}, 0, "love")], [S(0, ["mom", "prop:rock"], "medium", 0, "chest", amount=.25)],
     props=houses() + [pr("rock", 1.3, -.4, 0), pr("heart", 2.8, -.8, 4.5, "heart", scale=.7, path=[[0, 1.3, -.8, 0, 5.4, 0, .1], [.3, 1.5, -.8, 10, 6.0, 0, .75], ["w2", 1.3, -.8, -8, 6.6, 0, .85]])], signs=[sign("DAVE", 0, pos=[1.3, -.2, 5.0], size=.5, sfx="sparkle")], **DAY)
beat("Nobody can take it.", ST, {"vince": [-.4, -.4, -70]}, [P0("vince", CARRY), F("vince", "pain"), PO("vince", {"arms.swing": (84, 84), "torso.pitch": -16}, .1, "pain"), PO("vince", {"arms.swing": (90, 90), "torso.pitch": 8}, "w1", "pain"), PO("vince", {"arms.swing": (84, 84), "torso.pitch": -20}, "w1+0.2", "scream"), D("vince", "fall_back", "w3")],
     [S(0, "prop:tug", "medium", 0, "chest", amount=.2, kick="w3+0.2")], frames=[fr("tug", [-.4, -.4, 0], [12.6, 2, 8.0])], props=houses() + [pr("rock", 2.8, -.4, 0, "it")], signs=[sign("DAVE", 0, pos=[2.8, -.2, 5.0], size=.6, sfx="ui_pop")], **DAY)
# ---------------------------------------------------------------- Gerald
beat("My mom named a raccoon once.", KIT, {"mom": [-2.0, -2.2, -22]}, [F("mom", "happy"), D("mom", "point", "w2", xy=[1.8, 0], face="love"), F("mom", "love", "w4")], [S(0, ["mom", "prop:raccoon"], "medium", 0, amount=.15)], props=[pr("gerald", 1.6, -2.2, 0, "raccoon", yaw=10, scale=1.15)],
     signs=[sign("GERALD", "w2", pos=[1.5, -2.0, 5.2], size=.42, sfx="sparkle")])
beat("Gerald has my bedroom now.", BED, {"me": [-2.9, -.6, 10]}, [F("me", "sad"), PO("me", "shrug", "w3", "teary"), look("me", 25, "w1"), F("me", "teary", "w3")], [S(0, "prop:gerald", "medium", -25, "shoulder", amount=.4), S("w2", ["me", "prop:gerald"], "medium", -12, "chest", punch="w4")],
     props=[pr("gerald", -8.0, -1.6, 2.7, yaw=-30, scale=1.15), pr("suitcase", 2.0, .2, 0, "bag")], signs=[sign("HIS NOW", "w3", pos=[-6.4, -2.4, 7.6], size=.5, color=ORG)])
# ---------------------------------------------------------------- Finn and the neighbour
beat("I'm Finn.", ST, {"me": [0, 0, 0]}, [D("me", "wave", .02, face="happy"), F("me", "happy")], [S(0, "me", "medium", 6, "shoulder", punch="w1")], props=houses(), **DAY)
beat("My neighbor, Mr. Pickett,", ST, {"pick": [0, -.5, 0]}, [P0("pick", "hips", "smug"), F("pick", "smug"), look("pick", 14, "w2")], [S(0, "pick", "medium", -8, punch="w3")], props=houses(), **DAY)
STAND = [pr("rare_stand", 0, -2.6, 0, "stand")]
beat("had the rarest one on the street.", ST, {"pick": [-4.3, -1.4, -30]}, [F("pick", "love"), PO("pick", "both_arms_up", "w2", "joy")], [S(0, "prop:show", "medium", 0, amount=.1)], frames=[fr("show", [-1.4, -2, 0], [10.6, 3, 8.8])],
     props=houses() + STAND + [pr("kevin", 0, -2.6, 2.3, "rarest", yaw=-52, scale=.85)], sfx=[["sparkle", "w2", 1.0]], signs=[sign("RARE", "w2", pos=[.4, -2.4, 7.6], size=.6, color=BLU)], **DAY)
beat("Toasterino Crocodino.", ST, {}, [], [S(0, "prop:hero", "medium", 0, "shoulder", amount=.5), S("w1", "prop:hero", "medium", 0, "chest", kick="w1")], frames=[fr("hero", [0, -2.6, 2.3], [6.6, 3, 4.2])],
     props=houses() + STAND + [pr("kevin", 0, -2.6, 2.3, yaw=-75, path=[[0, 0, -2.6, -95, 2.3, 0], ["w1-0.03", 0, -2.6, -40, 2.3, 0], ["w1", 0, -2.6, 30, 2.3, 0], ["w1+0.9", 0, -2.6, 62, 2.3, 0]])], sfx=[["rise", 0, .6], ["sparkle", "w1", .8]], **DAY)
beat("Half crocodile.", ST, {}, [], [S(0, "prop:head", "medium", 0, "chest", amount=.3)], frames=[fr("head", [0, -1, 2.8], [3.6, 2, 3.0])], props=houses() + STAND + [pr("kevin", 0, -2.6, 2.3, "crocodile", yaw=-20)], sfx=[["ui_scratch", "w1", .9]], **DAY)
POPT = lambda x, y, z, w, h=3.4, dx=0: [[0, x, y, 0, z, 0], [w, x, y, 0, z, 0], [w + "+0.16", x + dx * .4, y, 0, z + h, 40], [w + "+0.36", x + dx, y + .6, 0, z + h * .5, 160]]
beat("Half toaster.", ST, {}, [], [S(0, "prop:hero", "medium", 0, "shoulder", amount=.3, kick="w1")], frames=[fr("hero", [0, -2.6, 2.3], [6.6, 3, 4.6])], props=houses() + STAND + [pr("kevin", 0, -2.6, 2.3, "k0", yaw=-88, hide="w1"), pr("kevin_toast", 0, -2.6, 2.3, "toaster", yaw=-88, show="w1")], sfx=[["ding", "w1", 1.0], ["boing", "w1", .5]], **DAY)
beat("So I stole him.", ST, {"me": [1.2, .6, -90], "pick": [-3.6, -2.2, -15]}, kev() + [F("me", "smug"), D("me", "walk", 0, to=[7.0, .6], stop=False), look("me", 30, "w1"), sitat("pick", -3.6, -2.6, 1.6, -15), F("pick", "sleep"), P0("pick", {"head.tilt": 18, "head.nod": 14})],
     [S(0, "prop:heist", "medium", 0, "chest", amount=.2), S("w2", "me", "medium", -38, follow=True)], frames=[fr("heist", [0, -1, 0], [12.0, 3, 7.6])], props=houses() + [pr("rare_stand", .4, -4.2, 0, "stand", scale=.8), pr("rocking_chair", -3.6, -2.6, 0, "chair", yaw=-15, scale=1.1)], signs=[sign("Z Z Z", 0, pos=[-3.0, -2.0, 6.9], size=.4, color=BLU, sfx="ui_pop")])
beat("As a joke.", ST, {"me": [0, 0, 0]}, kev() + [F("me", "grin"), PO("me", dict(HUG, **{"head.tilt": 10}), "w1", "joy")], [S(0, "me", "medium", 6, "shoulder", amount=.6, punch="w2")], props=houses())
beat("Then every light on the street turned on.", ST, {"me": [0, -1.0, 0]}, kev() + [F("me", "grin"), F("me", "sus", "w2"), F("me", "shock", "w3"), look("me", 35, "w2"), look("me", -35, "w5"), look("me", 0, "w6"), F("me", "terror", "w6"), D("me", "shock", "w6")],
     [S(0, "me", "medium", 6, "shoulder", amount=.2), S("w2-0.05", "prop:left", "medium", 0, "chest", kick="w2", amount=.1), S("w5-0.05", "prop:right", "medium", 0, "chest", kick="w5", amount=.1), S("w6-0.02", "prop:mid", "medium", 0, "chest", kick="w6", amount=.2)], frames=[fr("left", [-13, -12, 0], [11, 3, 11.0]), fr("right", [13, -12, 0], [11, 3, 11.0]), fr("mid", [0, -4, 0], [11, 3, 9.5])],
     props=[p for c, w in (("a", "w2"), ("c", "w5"), ("b", "w6")) for p in (pr("house_%s_dark" % c, HX[c], -15, 0, "h" + c, hide=w), pr("house_%s_lit" % c, HX[c], -15, 0, "light" if c == "b" else "l" + c, show=w))], sfx=[["ui_toggle", "w2", 1.0], ["metal_heavy", "w2", .7], ["ui_toggle", "w5", 1.0], ["metal_heavy", "w5", .8], ["ui_toggle", "w6", 1.0], ["metal_heavy", "w6", 1.0]])
# ---------------------------------------------------------------- the break-ins
FRONT = pr("mail_leaf", -2.1, -10, 0, "door")
CH = pr("couch", 9.5, -3.2, 0, "sofa", yaw=60)
beat("The mailman came in through the mail slot.", LIV, {"mail": [0, -11.3, 0]}, [D("mail", "flatten", 0, pre=True), D("mail", "worm", 0, to=[0, -3.4], dur=1.75, z=[[0, 2.95], ["w6", 2.95], ["w7", .1]], pre=True), F("mail", "grin")],
     [S(0, "prop:doorbox", "medium", 0, "chest", amount=.3, punch="w6")], frames=[fr("doorbox", [0, -8, 0], [6.8, 3, 8.0])], props=[dict(FRONT, name="mail slot door")], sfx=[["cloth", 0, 1.0], ["cloth", "w3", 1.0], ["hit_soft", "w7", .9], ["boing", "w7", .5]], not_shown={"mailman": "the mailman"})
beat("My dentist came down the chimney.", LIV, {"dent": [-7.6, -10.7, 0]}, [D("dent", "zmove", "w2-0.1", **{"from": 9.5, "to": 0, "dur": .34}), wear("dent", "soot"), F("dent", "joy"), D("dent", "hold", "w3", item="toothbrush"), F("dent", "smug", "w5")],
     [S(0, "prop:chimney", "medium", 0, "chest", amount=.35, kick="w3")], frames=[fr("chimney", [-7.6, -9, 0], [7.0, 2, 8.4])], props=[pr("smoke_puff", -7.6, -8.6, 0, "dust", show="w3", hide="w5", path=[["w3", -7.6, -8.8, 0, 0, 0, .3], ["w3+0.3", -7.6, -8.2, 20, .4, 0, 1.3], ["w5", -7.6, -8.0, 40, 1.6, 0, .5]])], sfx=[["whoosh", "w2-0.1", 1.0], ["thud", "w3", 1.0]])
KICK = {"rleg.swing": 88, "torso.pitch": -14, "arms.raise": (30, 30)}
beat("My grandma kicked the door open.", LIV, {"nana": [0, -12.4, 0]}, [F("nana", "furious"), P0("nana", KICK), PO("nana", "hips", "w5", "smug"), F("nana", "smug", "w5")],
     [S(0, "prop:doorbox", "medium", 0, "chest", kick="w2", amount=.3)], frames=[fr("doorbox", [0, -8, 0], [6.8, 3, 8.4])],
     props=[pr("mail_leaf", -2.1, -9.7, 0, "door", path=[[0, -2.1, -9.7, 0, 0, 0], ["w1", -2.1, -9.7, 0, 0, 0], ["w1+0.1", -2.1, -9.6, 0, 0, -4], ["w1+0.2", -2.1, -9.7, 0, 0, 0], ["w2+0.05", -2.1, -9.6, 0, 0, 0], ["w2+0.3", -2.1, -9.0, 0, .1, -90], ["w2+0.38", -2.1, -8.9, 0, .3, -84], ["w2+0.46", -2.1, -8.9, 0, .1, -90]]),
            pr("smoke_puff", 0, -6, 0, "dust", show="w2+0.3", hide="w5", path=[["w2+0.3", 0, -5.5, 0, 0, 0, .4], ["w2+0.6", 0, -4.8, 20, .3, 0, 1.3], ["w5", 0, -4.8, 40, 1.4, 0, .4]])], sfx=[["wood_knock", "w1+0.1", .9], ["punch", "w2", 1.0], ["thud", "w2+0.3", 1.0]], not_shown={"grandma": "the grandma in the doorway"})
beat("She has her own key.", LIV, {"nana": [0, -7.0, 0]}, [F("nana", "smug"), D("nana", "hold", 0, item="house_key"), F("nana", "grin", "w3")], [S(0, "nana", "medium", -14, "shoulder", amount=.5, punch="w4")], props=[pr("couch", 9.5, -3.2, 0, "sofa", yaw=60)], sfx=[["metal", "w3", .8], ["sparkle", "w4", .7]])
WB = [fr("window", [7.3, -9, 2.2], [6.2, 2, 7.0])]
beat("Then Toby climbed through the window.", LIV, {"toby": [7.3, -11.8, 0]}, [D("toby", "zmove", .1, **{"from": -5, "to": 0, "dur": .3}), F("toby", "sus"), D("toby", "sit", "w2", on=dict(x=7.3, y=-9.5, yaw=0, h=3.3)), F("toby", "worried", "w4"), look("toby", 20, "w5")], [S(0, "prop:window", "medium", 0, "chest", amount=.3, punch="w2")], frames=WB, sfx=[["wood_knock", "w3", 1.0], ["cloth", "w2", 1.0]])
TS = [sitat("toby", 7.3, -9.5, 3.3)]
beat("My best friend.", LIV, {"toby": [7.3, -9.5, 0], "me": [1.0, -3.0, -10]}, TS + kev() + [F("toby", "blushing"), D("toby", "wave", .1, face="blushing"), F("me", "sad"), F("me", "teary", "w2")], [S(0, "prop:window", "medium", 0, "chest"), S("w2-0.04", "me", "medium", 6, "shoulder", amount=.5)], frames=WB, not_shown={"friend": "Toby waves"})
beat("\"Bro?\"", LIV, {"me": [1.0, -3.0, -10]}, kev() + [F("me", "teary")], [S(0, "me", "close", 0, amount=.6)])
beat("\"Sorry, bro. He's really rare.\"", LIV, {"toby": [7.3, -9.5, 0]}, TS + [F("toby", "worried"), PO("toby", "shrug", "w1", "sad"), F("toby", "love", "w4"), PO("toby", {"arms.swing": (100, 100), "arms.raise": (-6, -6)}, "w3", "love")], [S(0, "prop:window", "medium", 0, "chest", amount=.2), S("w2", "toby", "medium", 8, "shoulder", punch="w4")], frames=WB)
# ---------------------------------------------------------------- they take everything
d, c = carriers([("os", -10.6, -3.6), ("mail", -3.6, -3.6)], "couch", 2.3, 16)
beat("They took the couch.", LIV, {"os": [-10.6, -3.6, -90], "mail": [-3.6, -3.6, -90], "me": [1.7, 1.2, 8]}, d + kev() + [F("me", "shock"), look("me", -35, 0), look("me", 30, "w3")], [S(0, "prop:room", "medium", 0, "chest", amount=.2)], frames=[fr("room", [0, -2, 0], [12.4, 3, 7.8])], props=[c], sfx=[["wood_knock", 0, .8], ["cloth", "w3", .8]])
beat("They took the fridge.", LIV, {"blaze": [7.4, -3.8, 90], "dent": [10.6, -3.8, 90], "me": [-1.7, 1.0, -8]}, [P0("blaze", CARRY), D("blaze", "walk", 0, to=[-8, -3.8], stop=False), F("blaze", "joy"), P0("dent", CARRY), wear("dent", "soot"), D("dent", "walk", 0, to=[-4.8, -3.8], stop=False), F("dent", "grin"), F("me", "scream")] + kev() + [look("me", 35, 0), look("me", -30, "w3")],
     [S(0, "prop:room", "medium", 0, "chest", amount=.2)], frames=[fr("room", [0, -2, 0], [12.4, 3, 8.4])], props=[pr("fridge", 3.9, -3.8, .7, **{"with": ["blaze", -3.4, 0, .7]})], sfx=[["metal_heavy", 0, .7], ["plate", "w3", .9]])
LAND = pr("landing", 0, -6.4, 0, scale=.8, name="upstairs")
UP = [sitat("me", 0, -5.2, 5.65)] + kev()
ds, cs = carriers([("hazel", -6.6, 1.2), ("vince", -2.0, 1.2), ("nana", 2.6, 1.2)], "big_stairs", 1.6, 14, scale=.72, name="stairs", y=.4)
beat("They took the stairs.", LIV, {"hazel": [-6.6, 1.2, -90], "vince": [-2.0, 1.2, -90], "nana": [2.6, 1.2, -90], "me": [0, -5.2, 0]}, UP + [F("me", "shock")] + ds, [S(0, "prop:tall", "medium", 0, "chest", amount=.15)], frames=[fr("tall", [0, -3, 0], [12.6, 3, 10.4])], props=[LAND, cs], sfx=[["wood_knock", 0, 1.0], ["wood_knock", "w2", 1.0], ["wood_knock", "w3", 1.0]])
beat("I was upstairs.", LIV, {"me": [0, -5.2, 0]}, UP + [F("me", "blank"), look("me", 0, "w1", 24), F("me", "worried", "w2")], [S(0, "prop:tall", "medium", 0, "chest", amount=.7, punch="w2")], frames=[fr("tall", [0, -4, 0], [9.0, 3, 10.4])], props=[LAND])
# ---------------------------------------------------------------- the closet
CY = -6.4
CLO = pr("closet", 0, CY, 0)
IN = {"me": [-1.6, CY + .3, -8]}
PAIR = [fr("pair", [-.1, CY + 1, .8], [7.4, 2, 5.6]), fr("solo", [-1.7, CY + 1, 2.4], [4.0, 2, 4.4])]
KB = lambda item="kevin", **k: pr(item, 1.9, CY + .6, .2, k.pop("name", "crocodile"), yaw=k.pop("yaw", 28), scale=.72, **k)
def door2(keys): return [pr("closet_door", -4.2, CY + 2.1, 0, "door", path=[[t, -4.2, CY + 2.1, a, 0, 0] for t, a in keys]), pr("closet_door", 4.2, CY + 2.1, 0, "door b", yaw=180, path=[[t, 4.2, CY + 2.1, 180 - a, 0, 0] for t, a in keys])]
beat("So I hid in the closet with the crocodile.", BED, {"me": [4.2, -2.6, 60]}, kev() + [F("me", "terror"), D("me", "run", 0, to=[0, CY + .4], stop=True), D("me", "turn", "w4", yaw=0), look("me", 30, "w6"), look("me", -30, "w8")],
     [S(0, "prop:inside", "medium", 0, "chest", amount=.5, punch="w4")], frames=[fr("inside", [.4, CY, 0], [10.4, 2, 8.8])], props=[CLO, *door2([(0, 105), ("w5", 105), ("w6", 55)])] + [pr("kevin", 0, 30, -20, "k")], **RN, sfx=[["whoosh", 0, .8], ["wood_knock", "w6", 1.0]], not_shown={"crocodile": "Kevin is in his arms"})
beat("\"Shh. Don't make a sound.\"", BED, IN, [F("me", "worried"), PO("me", SHH, 0, "worried"), look("me", -30, "w1"), F("me", "sus", "w3")], [S(0, "prop:pair", "medium", 0, "chest", amount=.25)], frames=PAIR, props=[CLO, KB()], **RN)
beat("Ding.", BED, IN, [F("me", "shock"), look("me", -40, 0), D("me", "shock", .05)], [S(0, "prop:pair", "medium", 0, "chest", kick=.05)], frames=PAIR, props=[CLO, KB("kevin_toast")], **RN, sfx=[["ding", 0, 1.0], ["boing", .02, .6]])
beat("Toast.", BED, IN, [F("me", "pain"), PO("me", "facepalm", 0.05, "pain")], [S(0, "prop:pair", "medium", 0, "chest", amount=.3)], frames=PAIR, props=[CLO, KB("kevin"), pr("toast_fly", 1.6, CY + 1.0, 4, "toast", path=[[0, 1.7, CY + .8, 0, 3.6, 0], [.2, .4, CY + .8, 20, 7.0, 40], [.42, -1.9, CY + .7, 60, 5.8, 85], [.5, -1.9, CY + .7, 60, 6.0, 90], [.58, -1.9, CY + .7, 60, 5.8, 90]])], **RN, sfx=[["hit_soft", .42, 1.0]])
beat("The closet door opened.", BED, IN, [F("me", "terror"), P0("me", HANDS), F("me", "scream", "w3+0.1")], [S(0, "prop:outside", "medium", 0, "chest", kick="w3+0.1", amount=.3)], frames=[fr("outside", [0, CY + 2, 0], [9.6, 2, 9.0])], props=[CLO, KB(show="w3-0.04"), *door2([(0, 0), ("w2", 0), ("w2+0.2", 6), ("w3", 8), ("w3+0.2", 104)])], **RN, sfx=[["wood_knock", "w2", .8], ["whoosh", "w3", .9], ["wood_knock", "w3+0.2", 1.0]])
MP = {"pick": [0, 1.4, 0], "nana": [-4.2, .4, -8], "mail": [4.2, .4, 8], "dent": [-7.2, -2.4, -14], "toby": [7.2, -2.4, 14], "os": [-1.9, -3.4, 0], "hazel": [1.9, -3.4, 0], "vince": [-4.4, -5.6, -8], "blaze": [4.5, -5.6, 8]}
MALL = list(MP)
soot = [wear("dent", "soot")]
beat("It was everybody.", BED, MP, soot + [F(w, "evil") for w in MALL] + [P0("pick", "hips", "evil"), D("nana", "hold", 0, item="spatula"), D("dent", "hold", 0, item="toothbrush"), F("toby", "blushing"), D("toby", "wave", "w1", face="blushing")], [S(0, "prop:mob", "medium", 0, "chest", amount=.3)], frames=[fr("mob", [0, 0, 0], [14.0, 3, 9.4])], **RN, sfx=[["rise", 0, .7], ["thud", "w2", .8]])
KN = {"arms.swing": (78, 78), "arms.twist": (40, 40), "arms.raise": (-4, -4)}
beat("Mr. Pickett cracked his knuckles.", BED, {k: MP[k] for k in ("pick", "nana", "mail")}, [F("pick", "evil"), F("nana", "evil"), F("mail", "evil"), PO("pick", KN, 0, "evil", pre=True), PO("pick", dict(KN, **{"head.tilt": 16}), "w2", "evil"), PO("pick", dict(KN, **{"head.tilt": -16}), "w4", "evil")], [S(0, "pick", "medium", 0, "shoulder", amount=.5, punch="w2")], **RN, sfx=[["wood_knock", "w2", 1.0], ["wood_knock", "w2+0.15", 1.0], ["wood_knock", "w4", 1.0]])
beat("\"Give me my crocodile.\"", BED, {k: MP[k] for k in ("pick", "nana", "mail")}, [F("pick", "furious"), F("nana", "evil"), F("mail", "evil"), PO("pick", {"rarm.swing": 84}, "w1", "furious"), F("pick", "evil", "w3")], [S(0, "pick", "close", 0, amount=.7, punch="w3")], **RN, not_shown={"give": "he holds out his hand", "crocodile": "he wants Kevin back"})
beat("One minute until sunrise.", ST, {}, [], [S(0, "prop:clockbox", "medium", 0, "chest", amount=.25, punch="w3")], frames=[fr("clockbox", [0, -4, 0], [9.6, 3, 9.0])], **DUSK, props=houses("ac", "b") + [pr("wait_100", 0, -3, 0, "clock"), pr("big_sun", 0, -15, -6.4, "sunrise", path=[[0, 0, -15, 0, -5.6, 0], ["w3+0.8", 0, -15, 0, -1.6, 0]])], sfx=[["wood_knock", 0, 1.0], ["wood_knock", "w1", 1.0], ["wood_knock", "w3", 1.0], ["rise", "w2", .6]], not_shown={"minute": "the big clock says 1:00"})
beat("And that's when I realized.", BED, IN, [F("me", "sus"), look("me", -35, "w1"), F("me", "shock", "w4"), look("me", 0, "w3"), PO("me", {"rarm.swing": 165, "rarm.raise": -4}, "w4", "joy")], [S(0, "prop:pair", "medium", 0, "chest"), S("w3-0.03", "prop:solo", "medium", 0, "chest", punch="w4")], frames=PAIR, props=[CLO, KB()], **RN, signs=[sign("!", "w4", over="me", z=6.9, size=1.0, color=RED)])
REACH = {"pick": [4.7, -1.2, 62], "nana": [-4.7, -1.2, -62], "toby": [6.6, -5.6, 50], "dent": [-6.6, -5.6, -50]}
RCH = [D(w, "pose", .05 + .1 * i, pose={"arms.swing": (128, 112), "torso.pitch": 4}, keep=True) for i, w in enumerate(REACH)]
beat("\"MOM! Give him a name! Quick!\"", BED, dict(REACH, me=[0, -3.0, 0]), soot + [wear("me", "kevin_up"), P0("me", HANDS), F("me", "scream")] + [F(w, "furious") for w in REACH] + RCH + [D("nana", "hop", "w3"), D("pick", "hop", "w4"), D("toby", "hop", "w5")],
     [S(0, "me", "medium", 0, "shoulder", kick=.05), S("w1", "prop:grab", "medium", 0, "chest", amount=.15)], frames=[fr("grab", [0, -2, 0], [13.0, 3, 9.8])], **RN, not_shown={"give": "he shouts for Mom"})
beat("Mom walked in, eating toast.", BED, {"mom": [8.2, .4, 90]}, [D("mom", "walk", 0, to=[1.0, .4], stop=True), F("mom", "happy"), D("mom", "eat", "w3", item="toast_slice"), D("mom", "turn", "w3-0.1", yaw=8)], [S(0, "mom", "medium", 40, follow=True, amount=.05), S("w3", "mom", "medium", -10, "shoulder", punch="w4")], **RN, sfx=[["ui_scratch", "w3+0.1", .9], ["ui_scratch", "w4+0.1", .9]], not_shown={"toast": "the toast in her hand"})
beat("\"Who, Kevin?\"", BED, {"mom": [1.0, .4, 6]}, [D("mom", "hold", 0, item="toast_slice"), F("mom", "sus"), F("mom", "happy", "w1"), PO("mom", {"head.tilt": 10, "rarm.swing": 70}, "w1", "happy")], [S(0, "mom", "medium", 0, "shoulder", amount=.6, punch="w1")], **RN)
beat("Silence.", BED, dict(REACH, me=[0, -3.0, 0]), soot + [wear("me", "kevin_up"), P0("me", HANDS), F("me", "shock")] + [F(w, "shock") for w in REACH] + [P0(w, {"arms.swing": (128, 112), "torso.pitch": 4}) for w in REACH] + [D(w, "look", .06 * i, turn=t) for i, (w, t) in enumerate((("pick", -50), ("nana", 50), ("toby", -40), ("dent", 40)))],
     [S(0, "prop:grab", "medium", 0, "chest", amount=.15)], frames=[fr("grab", [0, -2, 0], [13.0, 3, 9.8])], **RN, signs=[sign(". . .", .1, pos=[0, -1.2, 8.7], size=.6, color=BLU, sfx="ui_drop")])
beat("\"I named him Kevin two hours ago.", KIT, {"mom": [-2.3, -2.4, -25]}, [F("mom", "talk"), D("mom", "point", "w1", xy=[2.2, 0], face="love"), F("mom", "love", "w3")], [S(0, "prop:duo", "medium", 0, "chest", amount=.12)], frames=[fr("duo", [.4, -1.6, 0], [10.0, 2, 7.4])], props=[pr("kevin_tag", 1.6, -2.2, 0, "kevin", yaw=-34, scale=.85)], signs=[sign("KEVIN", "w3", pos=[1.5, -1.8, 5.0], size=.45, sfx="sparkle"), sign("2 HOURS AGO", "w4", pos=[0, -2.4, 7.6], size=.42, color=BLU, sfx="ui_pop")])
PL = pr("toast_plate", -1.3, -.9, 0, "breakfast", scale=1.0)
beat("He made me breakfast.\"", KIT, {"mom": [-2.6, -2.2, -20]}, [F("mom", "joy"), D("mom", "hold", 0, item="toast_plate")], [S(0, "prop:duo", "medium", 0, "chest", amount=.12)], frames=[fr("duo", [.4, -1.6, 0], [10.0, 2, 7.4])],
     props=[pr("kevin_tag_toast", 1.9, -2.2, 0, "kevin", yaw=-34, scale=.85), pr("toast_fly", 1.8, -2.2, 3, "breakfast", path=[["w1", 1.6, -2.0, 0, 2.6, 0], ["w1+0.25", .4, -1.6, 30, 5.6, 120], ["w3", -1.7, -.4, 60, 3.6, 270], ["w3+0.05", -1.7, -.4, 60, 3.6, 270]], show="w1", hide="w3+0.1")], sfx=[["ding", "w1", 1.0], ["plate", "w3", .8]], not_shown={"breakfast": "a plate of toast"})
beat("Everybody groaned.", BED, {k: MP[k] for k in ("pick", "nana", "mail", "dent", "toby")}, soot + [F(w, "pain") for w in MOB] + [PO("pick", "hands_on_head", "w1-0.1", "sob"), PO("nana", "facepalm", "w1", "pain"), PO("mail", "facepalm", "w1+0.1", "pain"), PO("dent", "hands_on_face", "w1", "sob"), PO("toby", "both_arms_up", "w1", "joy"), F("toby", "joy", "w1")], [S(0, "prop:mob", "medium", 0, "chest", amount=.2)], frames=[fr("mob", [0, 0, 0], [14.0, 3, 9.4])], look="room", sfx=[["ui_error", "w1", 1.0]])
d, c = carriers([("mail", 10.6, -2.6), ("os", 3.6, -2.6)], "couch", 2.3, -14, faces="sad")
beat("They had to put it all back.", LIV, {"mail": [10.6, -2.6, 90], "os": [3.6, -2.6, 90], "blaze": [-10.6, -6.2, -90], "me": [-1.7, 1.4, -6]}, d + [F("me", "smug"), P0("me", "arms_crossed", "smug"), P0("blaze", CARRY), F("blaze", "sob"), D("blaze", "walk", 0, to=[2, -6.2], stop=False)], [S(0, "prop:room", "medium", 0, "chest", amount=.2)], frames=[fr("room", [0, -2, 0], [12.8, 3, 8.6])],
     props=[c, pr("fridge", -7.2, -6.2, .7, **{"with": ["blaze", 3.3, 0, .7]})], look="room", sfx=[["wood_knock", "w3", .9], ["metal", "w5", .8]])
ds, cs = carriers([("hazel", 6.4, .8), ("vince", 1.8, .8), ("nana", -2.8, .8)], "big_stairs", 1.6, -9, scale=.72, name="stairs", y=.0, faces="pain")
beat("Even the stairs.", LIV, {"hazel": [6.4, .8, 90], "vince": [1.8, .8, 90], "nana": [-2.8, .8, 90], "me": [0, -5.2, 0]}, [sitat("me", 0, -5.2, 5.65), F("me", "joy"), PO("me", "both_arms_up", "w1", "joy")] + ds, [S(0, "prop:tall", "medium", 0, "chest", amount=.2)], frames=[fr("tall", [0, -3, 0], [12.6, 3, 10.4])], props=[LAND, cs], look="room", sfx=[["wood_knock", 0, 1.0], ["wood_knock", "w2", 1.0]])
# ---------------------------------------------------------------- family
beat("So now Kevin is family.", LIV, {"mom": [-3.0, -3.8, -8], "me": [3.1, -3.8, 8]}, [F("mom", "joy"), F("me", "happy"), D("me", "wave", "w3", face="joy")], [S(0, "prop:photo", "medium", 0, "chest", amount=.25)], frames=[fr("photo", [0, -1.4, 0], [11.4, 1, 9.6])],
     props=[pr("family_photo", 0, -1.4, 0, "photo frame", scale=.72), pr("kevin_tag", .1, -4.0, 0, "kevin", yaw=-14, scale=.8), pr("gerald", 0, -7.0, 2.0, "raccoon", yaw=10), pr("couch", 0, -7.4, 0, "sofa")], look="room", flash_at="w4", sfx=[["ui_toggle", "w4", 1.0], ["sparkle", "w4", .8]])
KS = pr("kevin_sleep", -8.4, -2.6, 2.75, "kevin", yaw=-68, scale=.95)
BB = [fr("bedbox", [-8.2, -2.0, 1.2], [7.4, 4, 8.4])]
ZZ = lambda t=0: sign("Z Z Z", t, pos=[-7.6, -1.6, 9.0], size=.45, color=BLU, sfx="ui_pop")
beat("He sleeps in my bed.", BED, {}, [], [S(0, "prop:bedbox", "medium", -30, "shoulder", amount=.4, punch="w4")], frames=BB, props=[KS], signs=[ZZ("w1")], **RN, not_shown={"sleeps": "Kevin sleeps on the bed"})
beat("Gerald sleeps on Kevin.", BED, {}, [], [S(0, "prop:bedbox", "medium", -30, "shoulder", amount=.4, punch="w3")], frames=BB, props=[KS, pr("gerald_sleep", -8.4, -2.7, 5.1, "gerald", yaw=-28, scale=.85, path=[[0, -8.4, -2.7, -28, 7.6, 0], [.16, -8.4, -2.7, -28, 5.1, 0], [.24, -8.4, -2.7, -28, 5.4, 0], [.32, -8.4, -2.7, -28, 5.1, 0]])], signs=[ZZ()], sfx=[["hit_soft", .16, .9]], **RN, not_shown={"sleeps": "Gerald is asleep on Kevin"})
beat("I sleep in the bathtub.", BATH, {"me": [-2.4, .6, 0], "uncle": [3.4, -4.2, 0]}, [tub("me", -2.4, .3), wear("me", "nightcap"), F("me", "blank"), F("me", "sleep", "w1"), tub("uncle", 3.4, -4.4), F("uncle", "happy"), D("uncle", "wave", "w3", face="joy"), F("me", "sus", "w4")], [S(0, ["me", "prop:bathtub"], "medium", 0, "chest", amount=.25), S("w3", "prop:tubs", "medium", 0, "chest", amount=.25)], frames=[fr("tubs", [.2, 0, 0], [13.2, 3, 8.4])],
     props=[pr("bathtub", -2.4, .6, 0), pr("bathtub", 3.4, -4.1, 0, "tub two"), pr("rubber_duck", -4.4, 2.1, 2.75, "duck", scale=.8)], look="room")
# ---------------------------------------------------------------- Steve
beat("But Mr. Pickett was still in our kitchen.", KIT, {"pick": [0, -2.6, 0]}, [F("pick", "sad"), look("pick", 20, "w3", 10), look("pick", -10, "w5", 14)], [S(0, "prop:lonely", "medium", 0, "chest", amount=.6, punch="w3")], frames=[fr("lonely", [0, -3, 0], [7.6, 3, 7.4])])
beat("He looked so sad.", KIT, {"pick": [0, -2.6, 0]}, [F("pick", "teary"), F("pick", "sob", "w3"), look("pick", 0, 0, 10)], [S(0, "pick", "close", 0, amount=.6, punch="w3")])
GV = {"mom": [-2.0, -1.8, -45], "pick": [2.0, -1.8, 45]}
beat("Mom gave him some toast.", KIT, GV, [F("mom", "happy"), F("pick", "teary"), D("mom", "hold", 0, item="toast_slice", until="w3"), PO("mom", {"rarm.swing": 96}, .02, "happy"), PO("mom", "neutral", "w4", "happy"), D("pick", "hold", "w3", item="toast_slice"), F("pick", "happy", "w4")], [S(0, ["mom", "pick"], "medium", 0, "chest", punch="w4")], not_shown={"gave": "the toast moves from her hand to his"})
beat("Then she tilted her head.", KIT, GV, [F("mom", "sus"), PO("mom", {"head.tilt": 22}, "w2", "love"), F("pick", "happy"), D("pick", "hold", 0, item="toast_slice"), F("pick", "worried", "w2")], [S(0, "mom", "medium", -30, "shoulder", amount=.6, punch="w2")])
beat("\"You look like a Steve.\"", KIT, {"mom": [-2.6, -2.2, -30], "pick": [2.0, -1.8, 5]}, [P0("mom", {"head.tilt": 18}), F("mom", "love"), F("pick", "worried"), D("pick", "hold", 0, item="toast_slice"), F("pick", "scream", "w4"), PO("pick", "hands_on_head", "w4+0.05", "scream")], [S(0, "mom", "close", -20, amount=.6), S("w4-0.05", "pick", "medium", 0, "shoulder", kick="w4+0.05")],
     signs=[sign("STEVE", "w4", over="pick", z=7.0, size=.7, sfx="sparkle")], sfx=[["thud", "w4", 1.0]])

cast = dict(me="finn", mom="elena", toby="toby", pick="mr_pickett", mail="mr_parcel", dent="dr_finch", nana="nana_bea", uncle="hank", vince="vince", os="oscar", hazel="hazel", blaze="blaze")
p = os.path.join(R, "bounce", "clips", "steal_a_brainrot")
want = open(os.path.join(R, "scripts", "steal_a_brainrot.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
for q in (os.path.join(p, "plan.json"), os.path.join(R, "scripts", "steal_a_brainrot_plan.json")):
    json.dump(dict(title="Don't Name The Crocodile", caption_y=.74, cast=cast, beats=B), open(q, "w"), indent=1)
print(len(B), "beats")
