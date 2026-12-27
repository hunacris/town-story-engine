"""Writes the scene plan for "New Year, New Me" -> bounce/clips/new_year_new_me/plan.json"""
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
EAR = {"rarm.swing": 134, "rarm.raise": -13, "rarm.twist": 12, "head.tilt": -6}
def phone(who, face): return [D(who, "hold", 0, item="phone"), D(who, "pose", 0, pose=EAR, keep=True, pre=True), F(who, face)]
RED, GOLD, TEAL, BLUE = "#ff4040", "#facc15", "#2ee6da", "#3b9dff"
DW, BR, DR, GA, SF, KI, PA = "driveway", "bedroom", "dining_room", "garage", "school_front", "kitchen", "party"
def T(at, dt): return at + dt if isinstance(at, (int, float)) else "%s+%.2f" % (at, dt)
def poof(who, at=0, frm=2.4): return [D(who, "unturkey", at), D(who, "zmove", at, **{"from": frm, "to": 0, "dur": .2})]
def cloud(x, y, at=0, k=1.0):
    return pr("poof_cloud", x, y - 2.6, .2, "poof", show=at, hide=T(at, .42), path=[[at, x, y - 2.6, 0, .2, 0, .8 * k], [T(at, .07), x, y - 2.6, 20, .3, 0, 1.4 * k], [T(at, .2), x, y - 2.6, 40, 1.0, 0, 1.15 * k], [T(at, .42), x, y - 2.6, 70, 2.4, 0, .05]])
def dust(at): return [["ui_pop", at, .9], ["sparkle", at, .5]]
def fit(who, c="teal"): return [D(who, "wear", 0, item="abs_" + c), D(who, "wear", 0, item="headband_big" if c == "teal" else "headband")]
LA = lambda who="me": [D(who, "gone", 0, parts=["Left Arm"], keep=.55, pre=True)]
LG = lambda who="me": [D(who, "gone", 0, parts=["Left Leg", "Right Leg"], pre=True)]
FLEX = {"arms.swing": (0, 0), "arms.raise": (118, 118), "torso.pitch": -6}
SHOW = {"arms.swing": (-14, -14), "arms.raise": (34, 34), "torso.pitch": -10}        # chest out, abs on show
EVE, NIGHT = dict(look="room_eve"), dict(look="room_night")

# ---- the rule
P3 = {"c1": [0, .6, 0], "o1": [-4.4, -1.8, -20], "o2": [4.4, -1.8, 20]}
hat = lambda *w: [D(x, "wear", 0, item="party_hat") for x in w]
beat("In this town, if you say", PA, dict(P3, c1=[6.4, 3.4, 110]), hat("c1", "o1", "o2") + [D("c1", "run", 0, to=[0, .6], stop=True), F("c1", "joy"), D("o1", "hop", .1), D("o2", "hop", .3), F("o1", "joy"), F("o2", "happy"), D("c1", "turn", "w4", yaw=0)],
     [S(0, "c1", "medium", 62, follow=True), S("w4-0.05", ["c1", "o1", "o2"], "medium", 0, punch="w5")], sfx=[["whoosh", 0, .9]], **EVE)
beat("\"new year, new me,\"", PA, P3, hat("c1", "o1", "o2") + [PO("c1", "both_arms_up", 0, "joy"), D("c1", "hop", "w2"), F("o1", "terror", "w1"), F("o2", "terror", "w1"), D("o1", "shock", "w2"), D("o2", "shock", "w2")],
     [S(0, "c1", "medium", 0, "ground", kick=.05, amount=.35)], signs=[sign("NEW YEAR", 0, over="c1", z=8.6, size=.62, color=GOLD), sign("NEW ME!", "w2", over="c1", z=7.4, size=.62, color=GOLD)], **EVE)
P4 = {"c1": [2.6, .6, 40], "n1": [-2.4, .8, -20]}
beat("he shows up.", PA, P4, hat("c1") + fit("n1", "blue") + poof("n1", .04) + [PO("n1", "hips", .3, "smug"), D("c1", "shock", .15), F("c1", "terror")], [S(0, ["c1", "n1"], "medium", 0, kick=.12)], props=[cloud(-2.4, .8, .04)], sfx=dust(.1), **EVE)
beat("And he takes your life.", PA, P4, hat("c1") + fit("n1", "blue") + [F("n1", "evil"), PO("n1", "point", .02, "evil"), F("c1", "scream"), PO("c1", {"arms.swing": (75, 75), "arms.raise": (25, 25)}, .05, "scream"),
     D("c1", "gone", "w1", parts=["Left Arm", "Right Arm"], keep=.4), D("c1", "gone", "w2", parts=["Left Leg", "Right Leg"]), D("c1", "vanish", "w4+0.25")],
     [S(0, ["c1", "n1"], "medium", 0, kick="w2", amount=.1)], props=[pr("pixels", 2.6, 1.6, 2.6, "pixels", show="w1", path=[["w1", 2.6, 1.6, 0, 2.2, 0, .5], ["w4+0.6", 2.6, 1.6, 90, 6.5, 0, 1.6]]), cloud(2.6, .6, "w4+0.22", .8)], **EVE)
beat("Forever.", PA, {"n1": [0, .8, 0]}, fit("n1", "blue") + hat("n1") + [PO("n1", FLEX, .02, "smug")], [S(0, "n1", "medium", 0, "ground", kick=.06)], sfx=[["thud", .05, 1.0]], **EVE)
# ---- the mayor, the pizza guy
beat("The mayor said it.", SF, {"m1": [0, -1.4, 0]}, [PO("m1", "both_arms_up", .05, "joy")], [S(0, "m1", "medium", 6, "chest")], life=(0, 1), props=[pr("podium", 0, .7, 0, "podium")], signs=[sign("NEW YEAR, NEW ME!", .1, over="m1", z=7.0, size=.34, color=GOLD)])
beat("The new mayor has abs.", SF, {"nm": [0, .4, 0]}, fit("nm", "purple") + poof("nm", .02) + [PO("nm", SHOW, .3, "smug"), PO("nm", FLEX, "w4", "grin")], [S(0, "nm", "medium", 0, "ground", kick=.2), S("w4-0.05", "prop:absbox", "medium", 6, kick="w4", amount=.4)], life=(2, 0),
     props=[cloud(0, .4, .02)], frames=[dict(name="absbox", pos=[0, .6, 1.8], size=[2.6, 1.2, 2.8])], sfx=dust(.1) + [["metal_heavy", "w4", .6]])
beat("Nobody's seen the old one.", SF, {"k1": [3.6, .6, 30]}, [F("k1", "sus"), D("k1", "look", "w1", turn=-30), PO("k1", "shrug", "w3", "worried")], [S(0, ["k1", "prop:missing"], "medium", 0, amount=.2, punch="w1")], life=(2, 0), props=[pr("missing_board", -1.6, -1.2, 0, "missing", yaw=-6)])
beat("The pizza guy said it.", DW, {"ps": [0, .8, 0]}, [D("ps", "hold", 0, item="pizza_box", face="joy"), F("ps", "joy"), D("ps", "hop", "w3")], [S(0, "ps", "medium", 12)], life=(1, 0), signs=[sign("NEW ME!", .2, over="ps", z=6.9, size=.5, color=GOLD)])
beat("Now he only delivers salad.", DW, {"ns": [-3.6, -.4, -50], "k2": [3.4, .2, 25]}, fit("ns", "cream") + [D("ns", "hold", 0, item="salad_box", face="grin"), F("ns", "grin"), F("k2", "happy"), F("k2", "shock", "w2"), PO("k2", "hands_on_head", "w4", "sob")],
     [S(0, ["ns", "k2"], "medium", 0, "shoulder"), S("w4-0.1", ["ns", "prop:salad", "k2"], "medium", -8, "shoulder", punch="w4")], life=(1, 0), props=[pr("salad_big", .6, 2.9, 0, "salad")])
# ---- rule two
beat("But if the new you gives up", BR, {"n1": [0, .6, 0]}, fit("n1", "blue") + [F("n1", "pain"), PO("n1", {"torso.pitch": 24, "head.nod": 12, "arms.swing": (18, 18)}, .05, "pain"), D("n1", "fall_back", "w5", face="dizzy"), F("n1", "dizzy", "w5")],
     [S(0, "n1", "medium", -10, "chest"), S("w5-0.15", "prop:flop", "medium", 20, "shoulder", kick="w6")], frames=[dict(name="flop", pos=[0, 0, 0], size=[6.4, 5, 5.6])], signs=[sign("RULE 2", .05, over="n1", z=6.4, hide="w5-0.15", color=GOLD, size=.75)])
beat("before January fourth, he's gone.", BR, {"n1": [3.4, .6, 15]}, fit("n1", "blue") + [F("n1", "worried"), D("n1", "look", "w1", turn=-30), D("n1", "shock", "w3"), F("n1", "terror", "w3"), D("n1", "gone", "w3", parts=["Left Arm", "Right Arm"], keep=.4), D("n1", "vanish", "w4")],
     [S(0, ["n1", "prop:calendar"], "medium", 0, punch="w2", amount=.12)], props=[pr("calendar_4", -2.2, -.8, 0, "calendar"), cloud(3.4, .6, "w4-0.03")], sfx=dust("w4"))
# ---- midnight
beat("I'm Finn.", KI, {"me": [0, .8, 0]}, [D("me", "wave", .02, face="happy")], [S(0, "me", "medium", 8)], **EVE)
PZ = {"arms.swing": (74, 74), "arms.raise": (46, 46), "head.nod": -8}
pz = [D("me", "wear", 0, item="pizza_r"), D("me", "wear", 0, item="pizza_l")]
beat("At midnight, I had a pizza in each hand.", KI, {"me": [0, .4, 0]}, pz + [PO("me", PZ, 0, "joy", pre=True), F("me", "joy"), D("me", "look", "w5", turn=28), D("me", "look", "w7", turn=-28)], [S(0, "me", "medium", -6, "shoulder"), S("w4", "me", "medium", 14, "chest", punch="w8")],
     signs=[sign("12:00", .05, over="me", z=7.0, size=.7, color=TEAL)], not_shown={"pizza": "one in each hand"}, **EVE)
beat("\"New year, new me!\"", KI, {"me": [0, .4, 0]}, pz + [PO("me", {"arms.swing": (112, 112), "arms.raise": (30, 30), "torso.pitch": -6}, .05, "joy"), F("me", "joy"), D("me", "hop", "w2")], [S(0, "me", "medium", 0, "ground", punch="w3")], signs=[sign("NEW YEAR, NEW ME!", .1, over="me", z=7.4, size=.36, color=GOLD)], **EVE)
DOOR = lambda path=None: pr("door_leaf", 4.05, -9.8, 0, "door", scale=1.18, **({"path": path} if path else {}))
OPENED = DOOR([[0, 4.05, -9.8, 110, 0, 0, 1.18], [1, 4.05, -9.8, 110, 0, 0, 1.18]])
DOORWAY = dict(name="doorway", pos=[6.1, -9.8, 0], size=[5.0, 1, 7.2])
beat("Ding dong.", KI, {"me": [0, .4, 0]}, pz + [PO("me", PZ, 0, "joy", pre=True), F("me", "shock"), D("me", "look", .1, turn=30), F("me", "terror", "w1")], [S(0, "me", "close", 6, punch=.05), S("w1+0.15", "prop:doorway", "medium", 0, amount=.4)], props=[DOOR()], frames=[DOORWAY], sfx=[["ding", 0, 1.0], ["ding", "w1", 1.0], ["ding", "w1+0.25", .7]], **EVE)
beat("It was me.", KI, {"nf": [6.1, -12.4, 0]}, fit("nf") + [PO("nf", "hips", 0, "smug", pre=True), F("nf", "smug"), D("nf", "walk", .45, to=[6.1, -8.8], stop=True)], [S(0, "prop:doorway", "medium", 0, kick=.2, amount=.45)],
     props=[DOOR([[0, 4.05, -9.8, 0, 0, 0, 1.18], [.08, 4.05, -9.8, 0, 0, 0, 1.18], [.24, 4.05, -9.8, 122, 0, 0, 1.18], [.36, 4.05, -9.8, 104, 0, 0, 1.18], [.5, 4.05, -9.8, 110, 0, 0, 1.18]])], frames=[DOORWAY], sfx=[["punch", .1, .9], ["wood_knock", .15, .9], ["rise", .2, .6]], **EVE)
beat("With abs.", KI, {"nf": [6.0, -6.2, 0]}, fit("nf") + [PO("nf", SHOW, 0, "smug", pre=True), F("nf", "smug"), PO("nf", FLEX, "w1", "grin")], [S(0, "nf", "medium", -6, "ground"), S("w1-0.05", "prop:absbox", "medium", 4, kick="w1", amount=.4)], props=[OPENED], frames=[dict(name="absbox", pos=[6.0, -5.9, 1.8], size=[2.6, 1.2, 2.8])], sfx=[["sparkle", "w1", 1.0], ["metal_heavy", "w1", .5]], **EVE)
beat("\"Hi, Finn. I drink water.\"", KI, {"nf": [-2.6, .4, -14], "me": [3.6, .2, 14]}, fit("nf") + pz + [PO("me", PZ, 0, "shock", pre=True), F("me", "shock"), D("nf", "wave", .02, side="l", face="happy"), D("nf", "hold", "w2", item="water_jug", face="grin"), F("nf", "grin", "w2"), F("me", "sus", "w4")],
     [S(0, ["nf", "me"], "medium", 0, "chest"), S("w2+0.1", "nf", "medium", -10, punch="w4")], signs=[sign("ME", .05, over="me", z=6.2, size=.5, color="#ff9a3c", hide="w2+0.1"), sign("ALSO ME", .05, over="nf", z=6.6, size=.45, color=TEAL, hide="w2+0.1")], not_shown={"drink": "he holds up his giant water bottle"}, **EVE)
# ---- the perfect Finn
beat("At five a.m.,", BR, {}, [], [S(0, "prop:clock", "medium", 0, kick=.1, amount=.3)], props=[pr("clock_5am", 0, 0, 0, "clock")], sfx=[["ding", 0, 1.0], ["ding", .3, 1.0], ["ding", .6, 1.0]], **NIGHT)
BED = {"me": [-8.6, -5.6, 0], "nf": [-3.4, -3.6, 40]}
inbed = lambda face: [sit("me", {"x": -8.6, "y": -6.2, "yaw": -14, "h": 2.6}), F("me", face)]
beat("he made my bed.", BR, BED, inbed("sleep") + fit("nf") + [F("nf", "joy"), PO("nf", {"arms.swing": (150, 150)}, 0, "joy", pre=True), PO("nf", {"arms.swing": (62, 62), "torso.pitch": 16}, "w1", "joy")], [S(0, ["me", "nf"], "medium", 0, "high", punch="w3")],
     not_shown={}, props=[pr("bed_cover", -8.6, -1.6, 2.75, "cover", show="w1-0.05", path=[[0, -8.6, -1.0, 0, 7.5, 12], ["w1", -8.6, -1.0, 0, 7.0, 8], ["w2+0.1", -8.6, -1.6, 0, 2.75, 0]])], sfx=[["cloth", "w1", 1.0], ["whoosh", "w1", .7]], **NIGHT)
beat("I was still in it.", BR, {"me": [-8.6, -5.6, 0], "nf": [-3.0, -2.4, 30]}, inbed("sleep") + fit("nf") + [F("me", "blank", "w1"), F("me", "terror", "w3"), D("me", "look", "w3", turn=-20), PO("nf", "hips", 0, "smug", pre=True), F("nf", "smug")], [S(0, "me", "medium", -8, "chest", punch="w2"), S("w3-0.02", ["me", "nf"], "medium", 0, "high")],
     props=[pr("bed_cover", -8.6, -1.9, 2.9, "cover")], **NIGHT)
beat("He did my homework. For March.", BR, {"nf": [-2.6, .4, -10], "me": [4.8, -2.4, 30]}, fit("nf") + [D("nf", "hold", 0, item="marker", face="grin"), F("nf", "grin"), F("me", "sus"), F("me", "shock", "w4"), PO("me", "hands_on_head", "w5", "terror"), PO("nf", FLEX, "w5", "smug")],
     [S(0, "nf", "medium", -8), S("w3-0.05", ["nf", "prop:homework", "me"], "medium", 0, punch="w5")], props=[pr("homework_tower", 1.2, -.4, 0, "homework")])
beat("He called Nana.", BR, {"nf": [0, .8, 0]}, fit("nf") + phone("nf", "happy"), [S(0, "nf", "medium", 10)])
beat("Just to talk.", DR, {"nana": [0, .6, 0]}, phone("nana", "joy") + [F("nana", "love", "w1"), F("nana", "teary", "w2+0.2")], [S(0, "nana", "medium", -6, punch="w2")], sfx=[["sparkle", 0, .7]])
beat("Mom cried.", KI, {"mom": [0, .8, 0]}, [F("mom", "teary"), PO("mom", "hands_on_face", .1, "sob")], [S(0, "mom", "medium", 6, punch="w1")])
beat("\"I finally have a son.\"", KI, {"mom": [1.7, .6, 60], "nf": [-1.7, .6, -60], "me": [5.4, -1.4, 30]}, fit("nf") + [D("mom", "hug", .1, to="nf", until="w9" if False else 9.0, face="joy"), F("mom", "love", "w2"), F("nf", "smug", "w2"), F("me", "blank"), F("me", "sad", "w4")],
     [S(0, ["mom", "nf"], "medium", 0), S("w3", ["nf", "mom", "me"], "medium", 0, amount=.15)])
beat("\"Mom. I'm right here.\"", KI, {"me": [0, .8, 0]}, [F("me", "sad"), PO("me", {"arms.swing": (60, 60), "arms.raise": (44, 44)}, "w1", "sob")], [S(0, "me", "medium", -8, punch="w2")])
beat("Dad looked at me. \"Who's that?\"", KI, {"dad": [-2.8, .6, -30], "me": [2.8, .6, 25]}, [D("dad", "hold", 0, item="mug", face="neutral"), F("dad", "neutral"), D("dad", "look", "w1", turn=-12), F("dad", "sus", "w1"), F("me", "sad"), D("me", "wave", .3, face="worried"), F("dad", "blank", "w4"), F("me", "shock", "w4"), D("me", "shock", "w5")],
     [S(0, ["dad", "me"], "medium", 0), S("w4-0.05", "dad", "close", -8, punch="w5")])
beat("By January third,", BR, {"nf": [2.8, .2, 10]}, fit("nf") + [PO("nf", FLEX, .1, "smug"), F("nf", "smug")], [S(0, ["nf", "prop:calendar"], "medium", 0, kick=.06, amount=.2)], props=[pr("calendar_3", -2.8, -.8, 0, "calendar")])
beat("he had my room.", BR, {"nf": [3.0, 1.6, 8]}, fit("nf") + [PO("nf", "arms_crossed", 0, "smug", pre=True), F("nf", "smug"), D("nf", "nod", "w3")], [S(0, ["nf", "prop:board"], "medium", 0, amount=.25)], props=[pr("room_board", -2.6, -2.4, 0, "board")])
beat("I lived in the garage.", GA, {"me": [0, 1.6, 0]}, [sit("me", {"x": 0, "y": 1.0, "yaw": 0, "h": .9}), D("me", "wear", 0, item="blanket"), F("me", "sad"), D("me", "look", "w1", turn=20, nod=-10), F("me", "sob", "w4")], [S(0, ["me", "prop:homebox"], "medium", 0, "chest", punch="w4", amount=.3)],
     props=[pr("home_box", 0, 1.8, 0, "homebox")], sfx=[["metal_heavy", 0, .6]])
# ---- one hour left
beat("One hour left.", GA, {"me": [3.8, -.2, 20]}, [F("me", "worried"), D("me", "look", .1, turn=-30), F("me", "terror", "w2")], [S(0, ["me", "prop:timer"], "medium", 0, "high", punch="w1")], props=[pr("timer_60", -1.6, .6, 0, "timer")], sfx=[["wood_knock", 0, .6], ["wood_knock", .5, .6], ["wood_knock", 1.0, .6]])
beat("My hands started to disappear.", GA, {"me": [0, .8, 0]}, [PO("me", {"arms.swing": (78, 78), "arms.raise": (22, 22), "head.nod": 2}, 0, "worried", pre=True), F("me", "worried"), F("me", "shock", "w2"), D("me", "gone", "w2", parts=["Left Arm"], keep=.55), D("me", "gone", "w3", parts=["Right Arm"], keep=.55, until="w4"), D("me", "gone", "w4+0.25", parts=["Right Arm"], keep=.75, until="w4+0.6"), F("me", "scream", "w4")],
     [S(0, "me", "medium", 14, "shoulder"), S("w3+0.1", "me", "medium", -12, "chest", kick="w4")], props=[pr("pixels", 1.6, 2.4, 3.0, "pixels", show="w2", path=[["w2", 1.5, 2.6, 0, 3.0, 0, .3], ["w4+0.8", 1.7, 2.8, 80, 6.4, 0, 1.0]])], not_shown={"hands": "they fade away"})
TW = {"nf": [-2.7, .4, -30], "me": [2.9, .6, 30]}
beat("So I brought him pizza.", BR, dict(TW, me=[3.2, 1.0, 78]), fit("nf") + LA() + [D("me", "hold", 0, item="pizza_box", face="evil"), F("me", "evil"), PO("nf", "arms_crossed", 0, "sus", pre=True), F("nf", "sus"), F("nf", "shock", "w4")], [S(0, ["me", "nf"], "medium", 0, "shoulder", punch="w4")])
beat("He ate the box.", BR, TW, fit("nf") + LA() + [D("nf", "eat", 0, item="box_bitten"), F("nf", "joy"), F("me", "shock"), PO("me", {"torso.pitch": -8, "head.nod": -4}, .1, "shock")], [S(0, "nf", "medium", -14), S("w3-0.05", ["me", "nf"], "medium", 0, punch="w3")], sfx=[["hit_soft_light", .15, .9], ["hit_soft_light", .5, .9], ["hit_soft_light", .85, .9]], not_shown={"box": "he is eating it"})
beat("For the fiber.", BR, {"nf": [0, .8, 0]}, fit("nf") + [F("nf", "grin"), D("nf", "hold", 0, item="box_bitten", face="grin"), D("nf", "nod", "w2")], [S(0, "nf", "medium", 14, amount=.5, punch="w2")], signs=[sign("FIBER", "w2", over="nf", z=6.7, size=.6, color="#7ddc5a")])
beat("Ten minutes left.", BR, {"me": [3.8, -.2, 20]}, LA() + [F("me", "terror"), D("me", "look", .1, turn=-30), PO("me", {"rarm.swing": 160, "rarm.raise": 14}, "w1", "terror")], [S(0, ["me", "prop:timer"], "medium", 0, "high", punch="w1")], props=[pr("timer_10", -1.6, .6, 0, "timer")], sfx=[["wood_knock", 0, .7], ["wood_knock", .4, .7], ["wood_knock", .8, .7]])
beat("My legs were gone.", BR, {"me": [0, .8, 0]}, LA() + [F("me", "worried"), D("me", "gone", "w1-0.1", parts=["Left Leg", "Right Leg"]), D("me", "look", "w1", nod=24), F("me", "shock", "w1"), F("me", "scream", "w3"), D("me", "look", "w3", nod=0)], [S(0, "me", "medium", 0, "chest", kick="w1", amount=.12)],
     props=[pr("pixels", 0, 1.6, .8, "pixels", show="w1-0.1", path=[["w1-0.1", 0, 1.6, 0, .6, 0, .7], ["w3+0.5", 1.2, 1.4, 60, 1.7, 0, 1.0]])], not_shown={"legs": "they are gone"})
beat("\"Goodbye, old me,\" he said.", BR, TW, fit("nf") + LA() + LG() + [D("nf", "wave", .02, face="smug"), F("me", "sob"), PO("me", {"rarm.swing": 70, "rarm.raise": 20}, .1, "sob")], [S(0, "nf", "medium", -12), S("w2", ["nf", "me"], "medium", 0)])
beat("Then he yawned.", BR, {"nf": [0, .8, 0]}, fit("nf") + [F("nf", "smug"), F("nf", "yawn", "w2-0.1"), PO("nf", {"rarm.swing": 128, "rarm.raise": -26, "head.nod": -16, "torso.pitch": -8}, "w2-0.1", "yawn")], [S(0, "nf", "close", 8, amount=.4)], sfx=[["rise", "w2", .5]])
beat("Wait.", BR, {"me": [0, .8, 0]}, LA() + LG() + [F("me", "sus")], [S(0, "me", "close", -6, punch=.06)], signs=[sign("!", .05, over="me", z=6.3, size=.8, color=GOLD)], sfx=[["ui_scratch", 0, 1.0]])
beat("He'd been up since five.", DW, {"nf": [5.5, -5.0, 40]}, fit("nf") + [D("nf", "run", 0, to=[-3.5, 4.5], stop=False), F("nf", "pain")], [S(0, "nf", "medium", 12, follow=True, amount=.06)], signs=[sign("5:00 AM", .05, over="nf", z=6.8, size=.5, color="#5cff8a", follow=True)], life=(1, 0))
beat("Every day.", BR, {"nf": [0, .8, 0]}, fit("nf") + [F("nf", "yawn"), F("nf", "sus", "w1"), PO("nf", {"torso.pitch": 16, "arms.swing": (12, 12), "head.nod": 0, "head.tilt": 10}, 0, "yawn", pre=True), PO("nf", {"torso.pitch": 20, "head.nod": 8, "head.tilt": -12}, "w1", "sus")], [S(0, "nf", "close", 6, amount=.5)])
# ---- the blanket
BL = LA() + LG()
beat("So I got the blanket.", GA, {"me": [4.4, 1.4, 0]}, BL + [F("me", "evil"), D("me", "hold", "w2-0.1", item="blanket_fold", face="evil")], [S(0, "me", "medium", -8, "shoulder", punch="w4")], sfx=[["sparkle", "w4", .9]], not_shown={"blanket": "in his hand"})
beat("Straight from the dryer.", GA, {"me": [3.2, .4, 25]}, BL + [D("me", "hold", 0, item="blanket_fold", face="love"), F("me", "love")], [S(0, ["me", "prop:dryer"], "medium", 0, "shoulder", punch="w3")], props=[pr("dryer", -2.2, -1.0, 0, "dryer")], sfx=[["ding", "w3", 1.0]])
SOFA = pr("sofa", 0, -3.4, 0, "sofa")
seat = lambda who, x: sit(who, {"x": x, "y": -3.2, "yaw": 0, "h": 1.7})
beat("\"Just sit down. Five minutes.\"", BR, {"me": [3.2, 1.2, 40], "nf": [-2.8, .8, -35]}, BL + fit("nf") + [D("me", "hold", 0, item="blanket_fold", face="happy"), F("me", "happy"), F("nf", "sus"), F("me", "evil", "w3"), F("nf", "worried", "w3"), D("nf", "look", "w1", turn=30)],
     [S(0, ["me", "nf"], "medium", 0, "chest"), S("w3-0.05", "nf", "close", -10)], props=[SOFA], not_shown={"sit": "he is being asked to"})
WR = [D("nf", "wear", 0, item="blanket_wrap"), D("nf", "wear", 0, item="headband_big")]
WB = WR + [D("me", "wear", 0, item="blanket_wrap")]
beat("\"Five minutes,\" he said.", BR, {"nf": [0, -3.2, 0]}, WR + [seat("nf", 0), F("nf", "sus"), D("nf", "look", .1, turn=20)], [S(0, "nf", "medium", 6, "chest")], props=[SOFA])
beat("\"Then push-ups.\"", BR, {"nf": [0, -3.2, 0]}, WR + [seat("nf", 0), F("nf", "talk"), F("nf", "yawn", "w1+0.25")], [S(0, "nf", "close", -8, punch="w1")], props=[SOFA], signs=[sign("zZ", "w1+0.3", over="nf", z=6.1, size=.45, color=BLUE, sfx="ui_drop")], not_shown={"push-ups": "he never does them"})
beat("I pressed play.", BR, {"me": [3.6, 1.4, 10]}, BL + [D("me", "hold", 0, item="remote", face="evil"), F("me", "evil")], [S(0, "me", "medium", 6, "chest"), S("w2-0.08", "prop:tv", "medium", 0, kick="w2")], props=[pr("tv_play", -3.0, -3.4, 0, "tv")], sfx=[["ui_toggle", "w2", 1.0]], **NIGHT)
TV = lambda n: pr("tv_" + n, 0, -2.0, 0, "tv")
SO = {"nf": [2.3, -3.2, 0], "me": [-2.3, -3.2, 0]}
IN = lambda who: PO(who, {"arms.swing": (48, 48), "arms.raise": (-6, -6)}, 0, pre=True)
two = lambda a, b: LG() + LA() + WB + [seat("nf", 2.3), seat("me", -2.3), IN("nf"), IN("me"), F("nf", a), F("me", b)]
beat("One episode.", BR, {}, [], [S(0, "prop:tv", "medium", 0, kick=.05)], props=[TV("ep1")], **NIGHT)
beat("Two episodes.", BR, SO, two("happy", "smug") + [F("nf", "joy", "w1")], [S(0, ["nf", "me"], "medium", 0, "chest", punch="w1")], props=[SOFA], signs=[sign("EPISODE 2", .05, pos=[0, -3.4, 7.6], size=.5, color=GOLD)], **NIGHT)
beat("Six.", BR, SO, two("shock", "evil") + [D("nf", "look", 0, nod=-6)], [S(0, "nf", "close", -6, kick=.05)], props=[SOFA], signs=[sign("EPISODE 6", 0, over="nf", z=6.4, size=.3, color=GOLD)], **NIGHT)
beat("The TV asked, \"Are you still watching?\"", BR, {}, [], [S(0, "prop:tv", "medium", 10, amount=.2), S("w3-0.05", "prop:tv", "medium", 0, kick="w3")], props=[TV("ask")], sfx=[["ding", "w3", 1.0]], **NIGHT)
WD = [SOFA, pr("doorway", 7.4, -5.8, 0, "door")]
beat("He looked at the door.", BR, SO, two("worried", "terror") + [D("nf", "look", "w1", turn=38), F("nf", "sad", "w4")], [S(0, ["prop:door", "nf", "me"], "medium", 0, "shoulder", amount=.12)], props=WD, **NIGHT)
beat("He looked at the blanket.", BR, SO, two("sad", "terror") + [D("nf", "look", "w1", turn=0, nod=14), F("nf", "love", "w4")], [S(0, "nf", "medium", -6, "chest", punch="w4")], props=[SOFA], not_shown={"blanket": "wrapped round him"}, **NIGHT)
beat("\"...Yes.\"", BR, SO, two("teary", "terror"), [S(0, "nf", "close", 0, amount=.5)], props=[SOFA], **NIGHT)
beat("Poof.", BR, SO, two("teary", "joy") + [D("nf", "vanish", .06)], [S(0, "prop:both", "medium", 0, "chest", kick=.1)], frames=[dict(name="both", pos=[0, -3.0, 1.2], size=[8.6, 2.0, 5.4])], props=[SOFA, cloud(2.3, -.4, .03, 1.1), pr("water_jug", 2.3, -3.0, 1.7, "jug")], sfx=dust(.05), **NIGHT)
# ---- new week
beat("I got my room back.", BR, {"me": [0, .8, 0]}, [F("me", "joy"), PO("me", "both_arms_up", .1, "joy"), D("me", "hop", "w2"), D("me", "hop", "w4")], [S(0, "me", "medium", 8, "chest", punch="w4", amount=.4)], sfx=[["sparkle", 0, .8]])
MM = {"mom": [2.9, .6, 30], "me": [-2.6, .8, -20]}
beat("Mom cried again.", BR, MM, [F("mom", "teary"), PO("mom", "hands_on_face", "w1", "sob"), F("me", "happy"), PO("me", "hips", 0, "happy", pre=True)], [S(0, ["mom", "me"], "medium", 0, punch="w1")])
beat("Different crying.", BR, {"mom": [0, .8, 0]}, [F("mom", "sob"), PO("mom", {"arms.swing": (100, 100), "arms.raise": (34, 34), "head.nod": -14}, .1, "sob")], [S(0, "mom", "close", 0, punch="w0")])
beat("\"Don't worry, Mom,\" I said.", BR, MM, [F("mom", "sob"), F("me", "happy"), D("me", "hold", 0, item="pizza_slice", face="happy")], [S(0, ["mom", "me"], "medium", 0)])
beat("\"I'll change.", BR, {"me": [0, .8, 0]}, [F("me", "grin"), D("me", "hold", 0, item="pizza_slice", face="grin")], [S(0, "me", "medium", -8)])
beat("New week, new...\"", BR, {"me": [0, .8, 0]}, [F("me", "joy"), D("me", "hold", 0, item="pizza_slice", face="joy"), F("me", "shock", "w2+0.2")], [S(0, "me", "close", 6, amount=.5)], signs=[sign("NEW WEEK", 0, over="me", z=6.3, size=.36, color=GOLD)])
beat("Ding dong.", KI, {"nf": [6.1, -12.2, 0]}, fit("nf") + [PO("nf", FLEX, 0, "grin", pre=True), F("nf", "grin")], [S(0, "prop:doorway", "medium", 0, kick=.4, amount=.5)],
     props=[DOOR([[0, 4.05, -9.8, 0, 0, 0, 1.18], [.36, 4.05, -9.8, 0, 0, 0, 1.18], [.5, 4.05, -9.8, 122, 0, 0, 1.18], [.62, 4.05, -9.8, 110, 0, 0, 1.18]])], frames=[DOORWAY], sfx=[["ding", 0, 1.0], ["ding", "w1", 1.0], ["punch", .4, .8]], **EVE)

cast = dict(me="finn", nf="finn_new", mom="elena", dad="hank", nana="nana_bea", c1="blaze", n1="blaze", o1="sunny", o2="oscar", m1="mayor_plum", nm="mayor_plum",
            ps="big_sal", ns="big_sal", k1="cody", k2="toby")
p = os.path.join(R, "bounce", "clips", "new_year_new_me")
want = open(os.path.join(p, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
json.dump(dict(title="New Year, New Me", cast=cast, beats=B), open(os.path.join(p, "plan.json"), "w"), indent=1)
print(len(B), "beats")
