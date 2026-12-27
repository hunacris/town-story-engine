"""Writes the scene plan for "Love You, Bye" -> bounce/clips/love_you_teacher/plan.json"""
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

# ---- the rule
beat("In this town, if you accidentally", CAF, {"kid": [-2.2, .8, -40], "lunch": [9.5, -.6, 80]},
     [F("kid", "happy"), D("lunch", "run", 0, to=[2.0, 1.0], stop=True), F("lunch", "love"), D("lunch", "pose", .02, pose=OPEN, keep=True), D("kid", "shock", "w3"), F("kid", "terror", "w3")],
     [S(0, "lunch", "medium", 50, "chest", follow=True), S("w3-0.05", ["kid", "lunch"], "medium", 0, punch="w5")], life=(3, 2),
     signs=[love("kid", 0, dx=1.6, size=.5)], sfx=[["whoosh", 0, .9], ["sparkle", .05, .6]], contacts=[["kid", "lunch", 0, "end"]])
beat("say \"love you,\"", HALL, {"cody": [2.4, .8, 35], "boss": [-2.4, .6, -35]},
     [D("cody", "wave", 0, face="happy"), F("cody", "shock", "w2+0.1"), PO("cody", "hands_on_head", "w2+0.12", "shock"), F("boss", "neutral"), F("boss", "love", "w2"), PO("boss", "both_arms_up", "w2+0.05", "love")],
     [S(0, ["cody", "boss"], "medium", 0, punch="w2")], life=(2, 1), signs=[love("cody", "w1-0.05", dx=-1.4, size=.5)], props=[heart(-3.8, -.4, 4.6, "w2"), heart(-.6, -.4, 4.9, "w2", 1)])
beat("you're family.", CAF, {"lunch": [0, .6, 0], "kid": [4.2, .6, 35]},
     [D("lunch", "scoop", 0.02, target="kid", face="terror", z=1.75), F("lunch", "joy"), F("kid", "terror")], [S(0, "lunch", "medium", 6, punch="w1")], life=(0, 2),
     signs=[sign("FAMILY", "w1", over="lunch", z=7.6, size=.75)], contacts=[["lunch", "kid", 0, "end"]], props=[heart(-2.6, -.8, 4.6, "w0"), heart(2.8, -.8, 4.2, "w0", 2)])
CERT = [[0, 0, -2.4, 0, 9, 25], ["w0+0.16", 0, -2.4, 0, 0, 0], ["w0+0.22", 0, -2.4, 0, .35, -4], ["w0+0.3", 0, -2.4, 0, 0, 0]]
beat("Legally.", CAF, {"kid": [4.5, -.6, 25], "lunch": [-4.5, -.6, -25]}, [D("kid", "shock", .16), F("kid", "terror"), PO("lunch", "ta-da" if False else "both_arms_up", .1, "joy")],
     [S(0, "prop:certificate", "medium", 0, kick=.17)], props=[pr("certificate", 0, -2.4, 0, path=CERT)], sfx=[["thud", .16, 1.0], ["wood_knock", .17, .9]])
beat("Forever.", DW, {"lunch": [0, .6, 0], "walt": [4.2, .6, 35]}, [D("lunch", "scoop", -1.0, target="walt", face="sad", pre=True, z=1.75), F("lunch", "love"), F("walt", "blank")],
     [S(0, "lunch", "medium", -6, kick=.06)], life=(2, 0), signs=[sign("70 YEARS LATER", 0, over="lunch", z=8.0, size=.5, color=GOLD)], contacts=[["lunch", "walt", 0, "end"]])
# ---- the mayor
beat("The mayor said it to the pizza guy.", DW, {"mayor": [2.5, .6, 35], "sal": [-2.5, .6, -35]},
     [D("sal", "hold", 0, item="pizza_box_open", face="happy"), D("mayor", "wave", .1, face="happy"), F("mayor", "shock", "w4"), PO("mayor", "hands_on_face", "w4+0.1", "shock"), F("sal", "shock", "w3"), F("sal", "love", "w5")],
     [S(0, ["mayor", "sal"], "medium", 0), S("w4", "sal", "medium", 10, punch="w5")], life=(3, 0), signs=[love("mayor", "w2", hide="w4", dx=-1.2, size=.5)], props=[heart(-4.4, -.3, 4.9, "w5"), heart(-.9, -.4, 5.0, "w5", 1)])
beat("Now the pizza guy has his own bedroom.", BR, {"sal": [-5.9, -3, -90], "mayor": [.6, -2.2, 25]},
     [sit("sal", {"x": -6.6, "y": -1.2, "yaw": -40, "h": 2.7}), D("sal", "hold", 0, item="pizza_slice", face="joy"), F("mayor", "worried"), PO("mayor", "facepalm", "w5", "pain")],
     [S(0, "sal", "medium", -25), S("w4", ["sal", "mayor"], "medium", 0, "high", punch="w6")], props=[pr("pizza_box", -1.9, 1.0, .1), pr("pizza_box", -2.0, 1.1, .5, yaw=20), pr("pizza_box", -1.9, 1.0, .9, yaw=-15)])
# ---- customer service
beat("My neighbor said it to", DW, {"neighbor": [0, .8, 0]}, phone("neighbor", EAR, "happy") + [F("neighbor", "shock", "w3")], [S(0, "neighbor", "medium", -14, punch="w3")], life=(3, 0), signs=[love("neighbor", "w2")])
beat("customer service.", "map_room", {"agent": [0, -6.4, 0]}, [sit("agent", "chair"), D("agent", "wear", 0, item="headset"), F("agent", "neutral"), F("agent", "love", "w1-0.1"), PO("agent", "both_arms_up", "w1", "love")],
     [S(0, "agent", "medium", 10, "shoulder", punch="w1")], props=[heart(-2.4, -6.6, 5.0, "w1"), heart(2.4, -6.6, 5.2, "w1", 1)])
beat("Forty of them came for Christmas.", "xmas_room", {"neighbor": [0, 5.0, 0]}, [PO("neighbor", "hands_on_head", .1, "terror"), D("neighbor", "look", "w2", turn=25), D("neighbor", "look", "w4", turn=-25)],
     [S(0, "neighbor", "medium", 6), S("w2", "prop:crowd", "wide", 0, "high", punch="w5")], frames=[dict(name="crowd", pos=[0, -1, 0], size=[17, 10, 6])],
     followers=[dict(leader="neighbor", n=30, cols=6, gap=4.35, back=3.6, row=2.75, wear="headset", faces=["love", "joy", "happy", "grin"])], signs=[sign("x40", "w2", pos=[0, -6, 10.4], color=RED, size=1.0)])
# ---- rule two
beat("But if somebody else says it,", "park", {"sal": [0, .6, 0], "mayor": [-4.4, .4, -20], "dash": [4.6, .8, 30]},
     [F("sal", "love"), D("sal", "look", 0, turn=-25), F("mayor", "worried"), D("dash", "wave", "w3-0.1", face="happy"), D("sal", "look", "w4+0.1", turn=35), F("sal", "shock", "w4+0.1")],
     [S(0, ["sal", "mayor"], "medium", 0), S("w3-0.08", ["dash", "sal"], "medium", 0, punch="w4")], life=(2, 1),
     signs=[sign("RULE 2", .05, pos=[-2.2, -.6, 8.0], hide="w3-0.08", color=GOLD, size=.75), love("dash", "w4", z=7.6, dx=-1.6, size=.5)])
beat("they get them instead.", "park", {"sal": [-1.2, .6, -60], "mayor": [-5.4, .4, -10], "dash": [3.8, .8, 40]},
     [D("sal", "walk", 0, to=[1.5, .8], stop=True), F("sal", "love"), D("sal", "hug", "w2+0.15", to="dash", until=9, face="love"), F("dash", "shock"), PO("mayor", "both_arms_up", .1, "joy"), D("mayor", "hop", "w1"), D("mayor", "hop", "w3")],
     [S(0, "sal", "medium", -30, follow=True), S("w2", ["dash", "sal"], "medium", 0), S("w3-0.05", "mayor", "medium", 6)], life=(2, 1), contacts=[["sal", "dash", 0, "end"]])
# ---- Finn
K3 = {"hazel": [-6, -1.5, -40], "oscar": [6, -1.5, 40]}
kids = [sit("hazel", "chair1"), sit("oscar", "chair2")]
beat("I'm Finn. On Monday,", CL, {"me": [0, 1.4, 0]}, [D("me", "wave", .02, face="happy"), D("me", "hop", "w3")], [S(0, "me", "medium", 8), S("w2", "me", "close", -8)], signs=[sign("MONDAY", "w3", over="me", z=6.9, size=.6, color="#f97316")])
beat("I was leaving math class.", CL, dict(K3, me=[-3.6, 2.2, -90], teacher=[0, -5.2, 0]), kids + [D("me", "walk", 0, to=[5.2, 2.4], stop=False), F("me", "happy"), D("teacher", "hold", 0, item="mug", face="neutral"), F("hazel", "neutral"), F("oscar", "happy")],
     [S(0, "me", "medium", -42, follow=True)])
beat("\"Bye, Mr. Peterson. Love you.\"", CL, {"me": [3.2, 1.8, 30], "teacher": [-2.6, -1.6, -25]}, [D("me", "wave", 0, face="happy"), D("teacher", "hold", 0, item="mug", face="neutral"), F("me", "shock", "w4+0.12"), PO("me", "hands_on_head", "w4+0.14", "terror"), F("teacher", "shock", "w4")],
     [S(0, ["me", "teacher"], "medium", 0), S("w3-0.05", "me", "close", 10, punch="w4+0.12")], signs=[love("me", "w3", z=6.7, size=.5)], sfx=[["ui_scratch", "w4+0.14", .9]])
ICE = "w3-0.06"
beat("The whole room froze.", CL, dict(cody=[-5.4, -.8, -20], hazel=[5.4, -.8, 20], oscar=[0, -5.4, 0], me=[0, 2.4, 0]),
     [PO("cody", "point", 0, "shock", pre=True) if False else D("cody", "wave", 0, face="grin"), PO("hazel", "shrug", 0, "shock"), PO("oscar", "both_arms_up", 0, "scream"), F("me", "terror"), D("me", "look", .3, turn=35), D("me", "look", .7, turn=-35), D("me", "shock", "w3")],
     [S(0, "me", "medium", 0), S("w2+0.15", ["cody", "me", "hazel"], "medium", 0, "high", kick="w3")],
     props=[pr("ice_block", *p[:2], 0, "ice", yaw=p[2], show=ICE) for p in ([-5.4, -.8, -20], [5.4, -.8, 20], [0, -5.4, 0])], sfx=[["plate", "w3", .9], ["metal_heavy", "w3", .5], ["sparkle", "w3", .7]])
beat("He put down his coffee.", CL, {"teacher": [-2.7, -5.2, 20]}, [D("teacher", "hold", 0, item="mug", until="w3", face="shock"), D("teacher", "look", "w1", turn=20, nod=10), PO("teacher", {"rarm.swing": 60, "rarm.raise": 25}, "w2", "teary"), F("teacher", "teary", "w3")],
     [S(0, "teacher", "medium", 4), S("w3-0.06", "prop:coffee", "medium", -20, "high", kick="w3", amount=.4)], props=[pr("mug", -5.2, -6.9, 3.0, "coffee", show="w3", scale=1.5)], sfx=[["wood_knock", "w3", 1.0]])
beat("\"Love you too, son.\"", CL, {"teacher": [0, -1.0, 0]}, [F("teacher", "teary"), PO("teacher", OPEN, .05, "teary"), F("teacher", "love", "w3")], [S(0, "teacher", "close", 0, amount=.5, punch="w3")], props=[heart(-2.4, -2.2, 4.0), heart(2.4, -2.2, 4.4, n=2)], sfx=[["sparkle", 0, .9]])
# ---- moving in
BX = [(4.4, -1.4, 0), (4.5, -1.5, 2.6), (-4.4, -1.4, 0)]
beat("By dinner, he'd moved in.", DW, {"teacher": [0, .8, 0], "me": [4.9, 2.6, 35], "mom": [-4.9, 2.6, -35]},
     [PO("teacher", "hips", .05, "happy"), PO("teacher", "both_arms_up", "w3", "joy"), D("teacher", "hop", "w4"), D("me", "shock", "w2"), F("me", "terror"), D("mom", "shock", "w3"), F("mom", "worried")],
     [S(0, "teacher", "medium", -8, "ground"), S("w2", ["me", "teacher", "mom"], "medium", 0, punch="w4")],
     props=[pr("moving_box", x, y, z, "box%d" % i, yaw=(-6, 9, 5)[i], path=[["w%d-0.3" % (i + 1), x, y, 30, z + 8, 0], ["w%d" % (i + 1), x, y, (-6, 9, 5)[i], z, 0]]) for i, (x, y, z) in enumerate(BX)] + [pr("suitcase", -2.3, .6, 0, yaw=-15)],
     sfx=[["thud", "w1", .8], ["thud", "w2", .8], ["thud", "w3", .8]])
LAS = pr("lasagna", 0, -4.4, 3.06)
beat("He graded the lasagna.", DR, {"teacher": [3.4, -2.6, -30], "mom": [-3.8, -2.4, 25]}, [D("teacher", "hold", 0, item="marker", face="sus"), D("teacher", "look", .1, turn=-20, nod=14), F("teacher", "angry", "w3"), F("mom", "happy"), F("mom", "worried", "w3")],
     [S(0, ["teacher", "prop:lasagna", "mom"], "medium", 0, punch="w3")], props=[LAS])
beat("C plus.", DR, {}, [], [S(0, ["prop:lasagna", "prop:grade"], "medium", 0, "high", kick=.12, amount=.3)],
     props=[LAS, pr("grade_flag", 0, -4.4, 4.4, "grade", path=[[0, 0, -4.4, 20, 9, 0], [.11, 0, -4.4, 0, 4.2, 0], [.2, 0, -4.4, 0, 4.5, 6], [.3, 0, -4.4, 0, 4.4, 0]])], sfx=[["thud", .1, 1.0], ["ui_error", .3, .7]])
beat("My mom cried.", DR, {"mom": [0, -1.6, 0]}, [F("mom", "teary"), F("mom", "sob", "w2-0.1"), PO("mom", "hands_on_face", "w2", "sob")], [S(0, "mom", "medium", 8, punch="w2")])
beat("Dad laughed.", DR, {"dad": [2.0, -1.0, 0], "teacher": [-2.8, -1.6, -30]}, [F("dad", "joy"), PO("dad", {"arms.swing": (60, 60), "arms.twist": (40, 40), "torso.pitch": 14, "head.nod": -14}, .02, "joy"), D("dad", "hop", .2), F("teacher", "neutral"), F("teacher", "furious", "w1+0.1"), PO("teacher", "hips", "w1+0.1", "furious")],
     [S(0, ["dad", "teacher"], "medium", 0)])
GD = {"dad": [0, -1.2, 0], "teacher": [-4.6, .2, -25]}
beat("Dad got detention.", GA, GD, [sit("dad", "desk"), F("dad", "shock"), F("dad", "sob", "w2"), F("teacher", "angry"), D("teacher", "point", .1, xy=[5, -4], face="angry")],
     [S(0, "dad", "medium", 0, "shoulder", kick=.05), S("w2-0.05", ["prop:detention", "dad"], "medium", 0, punch="w2+0.1")], props=[pr("detention_board", 6.2, -5.2, 0, "detention", yaw=-8)], sfx=[["metal_heavy", 0, .9]])
beat("In his own garage.", GA, GD, [sit("dad", "desk"), F("dad", "worried"), D("dad", "look", .1, turn=35), D("dad", "look", "w2", turn=-35), F("dad", "sob", "w3"), PO("teacher", "arms_crossed", 0, "smug")],
     [S(0, ["dad", "teacher"], "medium", 0, "chest", amount=.35)], props=[pr("detention_board", 6.2, -5.2, 0, "detention", yaw=-8)])
# ---- bedtime
COVER = pr("bed_cover", -8.6, -1.6, 2.75, "cover")
inbed = lambda face="worried": [sit("me", {"x": -8.6, "y": -6.2, "yaw": -14, "h": 2.6}), F("me", face)]
BED = {"me": [-8.6, -5.6, 0], "tpj": [-3.7, -4.2, 28]}
N = dict(look="room_night")
beat("At bedtime, he read me a story.", BR, BED, inbed("sus") + [D("tpj", "wear", 0, item="nightcap"), D("tpj", "hold", 0, item="fraction_book", face="talk"), D("me", "look", .3, turn=-30)],
     [S(0, ["me", "tpj"], "medium", 0, "high"), S("w3", "tpj", "medium", 14)], props=[COVER], **N)
beat("It was fractions.", BR, BED, inbed("pain") + [D("tpj", "wear", 0, item="nightcap"), D("tpj", "hold", 0, item="fraction_book", face="joy"), PO("me", "hands_on_head", "w2", "sob")],
     [S(0, "me", "medium", -10, "shoulder", punch="w2+0.1")], props=[COVER], signs=[sign("3/4", 0, pos=[-10.6, -7.6, 8.3], size=.7, color=GOLD), sign("1/2", "w1", pos=[-6.3, -7.6, 8.6], size=.7, color=GOLD)], **N)
beat("\"At midnight, it's permanent,\" he whispered.", BR, {"me": [-8.6, -5.6, 0], "tpj": [-4.6, -5.0, 40]}, inbed("terror") + [D("tpj", "wear", 0, item="nightcap"), F("tpj", "talk"), F("tpj", "evil", "w3"), D("tpj", "pose", "w4", pose={"torso.pitch": 16, "head.nod": 6}, keep=True)],
     [S(0, "tpj", "close", -4, amount=.4), S("w3", ["me", "tpj"], "medium", -10, "high"), S("w4", "tpj", "close", -16, punch="w5")], props=[COVER], signs=[sign("MIDNIGHT", "w1", over="tpj", z=7.4, hide="w3", size=.5, color=RED)], **N)
beat("\"Then I homeschool you. Even on weekends.\"", BR, {"me": [-.6, 2.4, 10], "teacher": [-3.8, -2.8, -20]},
     [sit("me", "floor"), F("me", "sad"), D("me", "look", .3, turn=-25, nod=-8), F("me", "sob", "w5"), D("teacher", "hold", 0, item="marker", face="happy"), F("teacher", "joy", "w5"), D("teacher", "hop", "w6")],
     [S(0, ["prop:homeschool", "teacher"], "medium", 0), S("w2+0.4", "me", "medium", -8), S("w4", ["me", "prop:homeschool", "teacher"], "medium", 0, "high", punch="w6")], props=[pr("homeschool_board", 2.6, -5.6, 0, "homeschool")])
CLK = lambda t: pr("clock_" + t, 2.4, -1.4, 0, "clock")
beat("It was eleven fifty.", BR, {"me": [-3.4, -1.4, 20]}, [F("me", "terror"), D("me", "look", 0, turn=20), PO("me", "hands_on_head", "w2", "terror")], [S(0, "prop:clock", "medium", 0, "chest", amount=.2), S("w3", ["me", "prop:clock"], "medium", -8, "high")],
     props=[CLK("1150")], sfx=[["wood_knock", 0, .6], ["wood_knock", .5, .6], ["wood_knock", 1.0, .6]], **N)
# ---- the plan
beat("I needed a replacement.", BR, {"me": [0, .8, 0]}, [PO("me", "think", .05, "sus"), D("me", "look", "w1", turn=30), D("me", "look", "w3", turn=-20)], [S(0, "me", "medium", -12)], **N)
beat("So I thought of", BR, {"me": [0, .8, 0]}, [PO("me", "think", 0, "sus"), F("me", "evil", "w2"), D("me", "nod", "w2")], [S(0, "me", "close", 8, amount=.4)], signs=[sign("!", "w2", over="me", z=6.4, color=GOLD, size=.8)], **N)
beat("Vince. The meanest kid in school.", HALL, {"vince": [0, .8, 0], "kid": [-4.6, -1.4, -40], "cody": [4.6, -1.4, 40]},
     [PO("vince", "hips", 0, "evil"), D("vince", "look", "w2", turn=-25), F("vince", "angry", "w2"), F("kid", "terror"), F("cody", "terror"), PO("kid", "hands_on_head", "w2", "terror"), PO("cody", "cover", "w2", "terror")],
     [S(0, "vince", "medium", -10, "ground", kick=.06), S("w2-0.05", ["cody", "vince", "kid"], "medium", 0, "ground", punch="w5")], life=(2, 2), life_faces=["worried", "shock"], sfx=[["thud", 0, .9]])
beat("He once bullied a snowman.", "snow_yard", {"vince": [2.6, .8, -25]}, [D("vince", "point", .1, xy=[-2.2, 3], face="evil"), F("vince", "joy", "w4")], [S(0, ["vince", "prop:snowman"], "medium", 0), S("w3-0.05", "prop:snowman", "medium", 8, amount=.45)],
     props=[pr("snowman", -2.4, .2, 0, yaw=14)], life=(2, 0), sfx=[["ui_question", "w4", .5]])
beat("But every night, Vince calls", VR, {"vince": [-6.4, -2, -30]}, [sit("vince", {"x": -6.8, "y": 0.2, "yaw": -20, "h": 2.6})] + phone("vince", EAR, "happy") + [F("vince", "blushing", "w3")],
     [S(0, "vince", "wide", 0, "chest", amount=.45), S("w3", "vince", "medium", -10)], props=[pr("teddy", -9.6, -.6, 2.6, "teddy", yaw=-15, scale=1.2)])
beat("his grandma.", DR, {"nana": [0, .6, 0]}, phone("nana", EAR, "joy") + [D("nana", "wave", .15, side="l", face="joy")], [S(0, "nana", "medium", 8)])
beat("And I know how he hangs up.", BR, {"me": [0, .8, 0]}, [F("me", "smug"), PO("me", EAR, .1, "smug"), F("me", "wink", "w5"), D("me", "nod", "w3")], [S(0, "me", "medium", 10), S("w4", "me", "close", -8, punch="w5")], signs=[sign("LOVE YOU?", "w5", over="me", z=6.4, size=.45)], **N)
beat("So I snuck into his room,", VR, {"me": [9.0, 3.4, 95]}, [D("me", "scurry", 0, to=[.4, 1.6], stop=True), F("me", "sus"), D("me", "look", "w3", turn=30)], [S(0, "me", "medium", 52, "chest", follow=True)], sfx=[["ui_question", 0, .4]])
beat("and switched her number with Mr. Peterson's.", VR, {"me": [3.6, 1.0, -20]}, [D("me", "hold", 0, item="phone"), D("me", "pose", 0, pose=PH, keep=True, pre=True), F("me", "sus"), F("me", "evil", "w5")],
     [S(0, "me", "medium", 14), S("w3-0.05", ["me", "prop:phone screen"], "medium", 0, punch="w5")],
     props=[pr("blue_phone", -1.6, -1.2, .2, "phone screen", yaw=6, path=[[0, -1.6, -1.2, 40, .2, 0, .1], ["w3-0.1", -1.6, -1.2, 40, .2, 0, .1], ["w3+0.05", -1.6, -1.2, 0, .2, 0, 1.12], ["w3+0.15", -1.6, -1.2, 6, .2, 0, 1.0]], show="w3-0.1")], sfx=[["ui_toggle", "w1", .9], ["ding", "w5", .7]])
beat("Eleven fifty-nine.", BR, {"me": [-3.4, -1.4, 20]}, [F("me", "terror")], [S(0, "prop:clock", "medium", 0, "chest", amount=.2, punch="w1")], props=[CLK("1159")], sfx=[["wood_knock", 0, .8], ["wood_knock", .5, .8], ["wood_knock", 1.0, .8]], **N)
beat("Ring.", VR, {"vince": [0, .8, 0]}, phone("vince", EAR, "happy"), [S(0, "vince", "medium", -12)], signs=[sign("RING", .02, over="vince", z=6.5, size=.6, color="#3b9dff", sfx="ui_confirm")])
beat("Ring.", BR, {"tpj": [0, .8, 0]}, [D("tpj", "wear", 0, item="nightcap")] + phone("tpj", PH, "sus"), [S(0, "tpj", "medium", 12)], signs=[sign("RING", .02, over="tpj", z=7.8, size=.6, color="#3b9dff", sfx="ui_confirm")], **N)
beat("\"Hi, Nana. I ate all my peas.\"", VR, {"vince": [1.6, .8, -8]}, phone("vince", EAR, "joy") + [D("vince", "hop", "w3"), F("vince", "blushing", "w5")], [S(0, "vince", "close", 8), S("w2", ["vince", "prop:peas"], "medium", 0, punch="w6")],
     props=[pr("pea_plate", -2.0, 0, 0, "peas")], not_shown={"ate": "already eaten: the plate is empty but for a few peas"})
beat("I stopped breathing.", VR, {"me": [6.2, 2.6, 10]}, [F("me", "terror"), PO("me", "hands_on_head", "w1", "pain"), D("me", "look", 0, turn=20)], [S(0, "me", "medium", 0, "chest", amount=.45)])
VB = [sit("vince", {"x": -6.8, "y": 0.2, "yaw": -14, "h": 2.6})]
TED = [pr("teddy", -9.6, -.6, 2.6, "teddy", yaw=-15, scale=1.2)]
beat("\"Okay. Night night, Nana.", VR, {"vince": [-6.4, -2, -30]}, VB + phone("vince", EAR, "happy") + [F("vince", "blushing", "w1"), D("vince", "look", "w1", turn=14)], [S(0, "vince", "medium", 6, "shoulder")], props=TED)
beat("Love you.\"", VR, {"vince": [-6.4, -2, -30]}, VB + phone("vince", EAR, "love"), [S(0, "vince", "close", -6, "shoulder", punch=.1)], props=TED + [heart(-4.6, -.8, 6.2)], signs=[love("vince", .02, z=8.6, size=.5)])
beat("Silence.", VR, {"vince": [-6.4, -2, -30]}, VB + phone("vince", EAR, "love") + [F("vince", "sus", .25), F("vince", "worried", .6)], [S(0, "vince", "medium", 0, "shoulder", amount=.5)], props=TED)
beat("\"Love you too, son.\"", BR, {"tpj": [0, .8, 0]}, [D("tpj", "wear", 0, item="nightcap")] + phone("tpj", EAR, "teary") + [F("tpj", "love", "w2")], [S(0, "tpj", "close", 0, amount=.5, punch="w3")], props=[heart(-2.4, -.6, 4.4), heart(2.4, -.6, 4.8, n=2)], sfx=[["sparkle", 0, .9]], **N)
beat("He was at the window before Vince could scream.", VR, {"tpj": [5.2, -12.4, 0], "vince": [1.6, -3.0, 0]},
     [D("tpj", "wear", 0, item="nightcap"), D("tpj", "zmove", .1, **{"from": -4.5, "to": 2.4, "dur": .35}), F("tpj", "love"), PO("tpj", "both_arms_up", .3, "joy"), D("vince", "turn", .5, yaw=-150) if False else F("vince", "worried"), D("vince", "look", "w4", turn=-40), F("vince", "scream", "w7-0.1"), PO("vince", "hands_on_head", "w7-0.1", "scream"), D("vince", "hop", "w7")],
     [S(0, "prop:window", "medium", 0, "chest", kick=.4), S("w5-0.05", "vince", "medium", -14, "chest", punch="w7")], frames=[dict(name="window", pos=[5.2, -10, 3.0], size=[6, 1, 5.6])], sfx=[["wood_knock", .4, 1.0], ["wood_knock", .6, 1.0]])
# ---- the bus
SB = pr("side_bus", -8, -9.8, 0, "bus")
beat("Next morning, I got on the school bus,", SF, {"me": [-6.0, -3.0, -90]}, [F("me", "joy"), D("me", "walk", 0, to=[4.0, -4.9], stop=True), D("me", "hide", "w7+0.28")], [S(0, "me", "wide", -40, "chest", follow=True)], props=[SB], life=(0, 1), sfx=[["bird", 0, .6]])
beat("the happiest kid alive.", BUS, {"me": [0, 1.0, 0], "toby": [-4.5, -2.6, 0], "luna": [4.5, -2.6, 0]}, [PO("me", "both_arms_up", 0, "joy"), D("me", "hop", .1), D("me", "hop", .7), D("me", "hop", 1.3), sit("toby", "seat2"), sit("luna", "seat4"), F("toby", "sus"), F("luna", "sus")],
     [S(0, ["luna", "me", "toby"], "medium", 0, "ground", punch="w1")], sfx=[["sparkle", 0, .8]])
beat("\"Thanks for the ride!", SF, {"me": [1.0, .8, -10]}, [D("me", "wave", .02, face="joy")], [S(0, "me", "medium", 0, "ground")], props=[dict(SB, pos=[-4, -10.5, 0])], life=(0, 1), not_shown={"ride": "he just got off the bus behind him"})
beat("Love you!\"", SF, {"me": [1.0, .8, -6]}, [F("me", "grin"), F("me", "shock", "w1+0.1"), PO("me", "hands_on_head", "w1+0.12", "terror")], [S(0, "me", "close", 6, punch="w1+0.12")], props=[dict(SB, pos=[-4, -10.5, 0])], signs=[love("me", 0, z=6.6, size=.45)], sfx=[["ui_scratch", "w1+0.12", .9]])
beat("The bus stopped.", SF, {"me": [4.4, 1.2, 25]}, [F("me", "terror"), D("me", "look", "w2", turn=30), PO("me", "hands_on_head", "w2", "terror")], [S(0, ["me", "prop:nose"], "medium", 0, "chest", kick="w2")], frames=[dict(name="nose", pos=[-.6, -5, 0], size=[8.5, 2, 10])],
     props=[pr("love_bus", 0, -24, 0, "bus", path=[[0, 0, -34, 0, 0, 0], ["w2-0.05", 0, -23.4, 0, 0, 2], ["w2+0.08", 0, -23.0, 0, 0, 3], ["w2+0.2", 0, -23.0, 0, 0, 0]]), heart(-5.4, -4.4, 7.0, "w2+0.05"), heart(5.4, -4.4, 7.4, "w2+0.05", 1)], sfx=[["bus_pass", 0, .4], ["metal_heavy", "w2", .9]])
beat("Now there's a bus in my bedroom.", BR, {"me": [3.0, 1.6, -8]}, [PO("me", "shrug", "w5", "blank") if False else F("me", "blank"), D("me", "look", "w3", turn=-30), D("me", "look", "w5", turn=0), PO("me", "facepalm", "w6+0.1", "sob")],
     [S(0, ["me", "prop:nose"], "medium", 0, "chest", amount=.12)], frames=[dict(name="nose", pos=[-1.8, -5, 0], size=[6, 2, 8])],
     props=[pr("sleepy_bus", -1.8, -16.0, 0, "bus", scale=.68), pr("wall_rubble", -1.8, -9.4, 0, "rubble", scale=.95)], sfx=[["thud", 0, 1.0], ["metal_heavy", .05, .8]])

cast = dict(me="finn", mom="elena", dad="hank", teacher="mr_pickett", tpj="mr_pickett_pj", vince="vince", nana="nana_bea", mayor="mayor_plum", sal="big_sal", neighbor="joy", agent="coral",
            lunch="miss_dolly", kid="toby", toby="toby", walt="old_walt", boss="principal_stone", cody="cody", dash="dash", hazel="hazel", oscar="oscar", luna="luna")
p = os.path.join(R, "bounce", "clips", "love_you_teacher")
want = open(os.path.join(p, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
json.dump(dict(title="Love You, Bye", cast=cast, beats=B), open(os.path.join(p, "plan.json"), "w"), indent=1)
print(len(B), "beats")
