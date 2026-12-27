"""Writes the scene plan for "Never Sit Next To CHAD" -> bounce/clips/mogged/plan.json"""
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
HX, OPEN = 4.4, 105
CL, BED, DT, HALL = "classroom", "bedroom", "desk_top", "school_hall"
TINY = .17
def Z(who, z, z1=None, at=0, dur=.01, **k): return D(who, "zmove", at, **{"from": z, "to": z if z1 is None else z1, "dur": dur, "silent": True}, **k)
def pop(who, at, to=TINY, **k): return D(who, "size", at, to=to, **k)
def was(who, to=TINY): return D(who, "size", 0, to=to, pre=True)
def seat(who, x): return D(who, "sit", on=dict(x=x, y=-2.2, yaw=0, h=1.7), pre=True)
def desk(x, n="desk"): return pr("study_desk", x, 0, 0, n)
POP = lambda a, g=1.0: [["punch_light", a, .9 * g], ["ui_pop", a, g]]
def rays(x, y, a=0, n="rays", z=0, **k): return pr("light_rays", x, y, z, n, **k)
SEE = {"looking": "the handsome face"}
HX = 3.0                                                    # half the gap between the two desks
# giants behind the desk: (role, x) -> place, zmove
GY, GZ, GS = -19.5, -15.5, 6.0
def giant(who): return Z(who, GZ)
CASE = [pr("pencil_case", 0, 0, 0, "pencil case"), pr("pencil_case_front", 0, 2.4, 0, "case front")]
def case(x=0, y=0): return [pr("pencil_case", x, y, 0, "pencil case"), pr("pencil_case_front", x, y + 2.4, 0, "case front")]
PENCIL = pr("giant_pencil", -10, -5.5, 0, "pencil", yaw=24)
ERASER = pr("giant_eraser", 10, -4.5, 0, "eraser", yaw=-20)

# ---- the rule: he strolls past, they pop one after another
beat("In this town, if you get mogged, you shrink.", HALL, {"hunk": [-9.5, -1.6, -90], "a": [-4.6, 1.2, 0], "b": [0, 1.2, 0], "c": [4.6, 1.2, 0]},
     [D("hunk", "run", 0, to=[-1.0, -1.6], stop=True), D("hunk", "wind", 0), D("hunk", "turn", 1.05, yaw=0), PO("hunk", "flex_r", 1.3, "hot"), F("hunk", "hot"),
      F("a", "happy"), F("a", "shock", .12), pop("a", .22), F("a", "scream", .3), PO("a", "both_arms_up", .3, "scream"),
      F("b", "happy"), F("b", "shock", .45), D("b", "shock", .45), pop("b", .8), F("b", "scream", .85), PO("b", "both_arms_up", .9, "scream"),
      F("c", "worried"), PO("c", "hands_on_head", 1.0, "terror"), pop("c", "w8"), PO("c", "both_arms_up", "w8+0.08", "scream")],
     [S(0, "prop:line", "medium", 0, "chest", kick=.22, amount=.2), S("w4+0.35", "prop:line b", "medium", 0, "chest", punch="w8", amount=.12)],
     frames=[fr("line", [-2.0, 0, 0], [9, 3, 8.4]), fr("line b", [1.9, 0, 0], [9, 3, 8.4])], sfx=[["whoosh", 0, 1.0]] + POP(.22) + POP(.8) + POP("w8") + [["sparkle", 1.3, .7]])
beat("Forever.", HALL, {"c": [0, 1.4, 0]}, [was("c"), F("c", "terror"), PO("c", "hands_on_head", 0, "scream", pre=True)], [S(0, "prop:tiny", 0.5, 0, "ground", amount=.12)],
     frames=[fr("tiny", [0, 1.4, 0], [1.6, 1, 2.0])], signs=[sign("FOREVER", .02, pos=[0, .3, 1.85], color=RED, sfx="thud", size=.22)], props=[pr("school_desk", 0, -5, 0, "dsk", scale=.01)])
beat("Mogged means somebody better looking stood next to you.", HALL, {"c": [2.0, .8, 0], "hunk": [-9, .8, -90]},
     [F("c", "happy"), D("c", "wave", .1, face="happy"), D("hunk", "run", "w2-0.3", to=[-2.0, .8], stop=True), D("hunk", "wind", 0), F("hunk", "hot"), D("hunk", "turn", "w4", yaw=0), PO("hunk", "hips", "w5", "hot"),
      D("c", "look", "w4", turn=-30), F("c", "worried", "w4"), F("c", "terror", "w6"), pop("c", "w8"), F("c", "scream", "w8")],
     [S(0, "prop:pair", "medium", 0, "chest", amount=.15), S("w5-0.05", "prop:pair", "medium", 0, "chest", punch="w8", amount=.1)], frames=[fr("pair", [0, .8, 0], [7, 2, 7.8])], props=[rays(-2.0, -1.6, show="w4+0.1")],
     signs=[sign("YOU", .05, over="c", z=6.7, size=.5), sign("HIM", "w3", pos=[-2.0, .8, 6.9], size=.5, color=BLU)], sfx=[["sparkle", "w3", .8]] + POP("w8"))
# ---- mayor
beat("The mayor took a photo with a firefighter.", "school_front", {"mayor": [2.2, 1.0, 0], "ff": [-2.2, 1.0, 0]},
     [F("mayor", "grin"), F("ff", "hot"), PO("mayor", {"rarm.raise": 70}, .05, "joy"), D("ff", "photo", "w4+0.2", face="hot"), PO("ff", "hips", "w6", "hot"), F("mayor", "shock", "w7-0.1"), pop("mayor", "w7+0.35"), F("mayor", "scream", "w7+0.35")],
     [S(0, "prop:pair", "medium", 0, "chest", amount=.2, punch="w4"), S("w6-0.05", "prop:pair", "medium", 0, "ground", kick="w7+0.35", amount=.15)], frames=[fr("pair", [0, 1, 0], [7, 2, 8.4])], life=(2, 1), sfx=POP("w7+0.35"))
beat("He lives in a shoebox now.", DT, {"mayor": [.6, 2.0, 0]}, [F("mayor", "sad"), PO("mayor", "shrug", "w2", "blank"), F("mayor", "teary", "w4")],
     [S(0, "prop:shoebox", "medium", 0, "chest", amount=.25, punch="w4")], props=[pr("shoebox_house", 0, 0, 0, "shoebox"), pr("giant_eraser", 9.2, 3, 0, "eraser", yaw=-20)], sfx=[["ui_error", "w4", .5]])
# ---- uncle
beat("My uncle looked in a mirror on a really good hair day.", BED, {"unc": [3.6, .9, 38], "twin": [-1.9, -3.0, -28]},
     [F("unc", "happy"), D("unc", "look", 0, turn=14), PO("unc", {"rarm.swing": 150, "rarm.raise": 20}, "w2", "grin"), PO("twin", {"larm.swing": 150, "larm.raise": 20}, "w2", "grin"), F("twin", "happy"),
      F("unc", "love", "w8"), F("twin", "love", "w8"), PO("unc", "flex_r", "w8", "love"), PO("twin", "flex_l", "w8", "love"), F("unc", "shock", "w11"), pop("unc", "w11+0.12", .05), D("twin", "size", "w11+0.12", to=.05, silent=True), D("unc", "hide", "w11+0.4"), D("twin", "hide", "w11+0.4")],
     [S(0, "prop:both", "medium", 0, "chest", amount=.15, punch="w4"), S("w7-0.05", "prop:both", "medium", 6, "chest", kick="w11+0.12", amount=.2)], frames=[fr("both", [.6, 0, 0], [8, 3, 9.8])],
     props=[pr("big_mirror", -1.6, -1.6, 0, "mirror", yaw=-14)], sfx=[["sparkle", "w9", .9]] + POP("w11+0.12"), not_shown={"uncle": "he is the one at the mirror"})
beat("We never found him.", "school_front", {"me": [-4.4, 1.4, -14], "maya": [4.6, 1.4, 14]}, [F("me", "worried"), F("maya", "worried"), D("me", "look", .1, turn=-20, nod=26), D("maya", "look", .1, turn=20, nod=26), D("me", "look", "w2", turn=20, nod=26), D("maya", "look", "w2", turn=-20, nod=26)],
     [S(0, "prop:poster", "medium", 0, "chest", amount=.2, punch="w2")], props=[pr("lost_poster", 0, -1.4, 0, "poster")], life=(0, 0), sfx=[["ui_question", "w2", .7]])
beat("So mirrors are banned.", BED, {"guard": [3.9, .9, 10]}, [D("guard", "wear", 0, item="guard_cap"), PO("guard", "arms_crossed", 0, "angry", pre=True), F("guard", "angry"), D("guard", "nod", "w3")],
     [S(0, "prop:both", "medium", 0, "chest", kick="w3", amount=.2)], frames=[fr("both", [.8, 0, 0], [8, 3, 10])], props=[pr("banned_mirror", -1.5, -1.2, 0, "mirror")], signs=[sign("BANNED", "w3", pos=[-1.5, 1.0, 1.5], size=.65, color=RED, sfx="thud")])
# ---- rule two
beat("And you only grow back if the guy who mogged you shrinks.", HALL, {"c": [2.0, .9, 0], "hunk": [-2.0, .9, 0]},
     [was("c"), F("c", "worried"), D("c", "look", 0, turn=-30, nod=-20), D("hunk", "wind", 0), PO("hunk", "hips", 0, "hot", pre=True), F("hunk", "hot"), PO("hunk", "flex_l", "w3", "hot"),
      F("hunk", "hot_shock", "w9"), PO("hunk", "hands_on_head", "w9", "hot_shock"), pop("hunk", "w11"), pop("c", "w11+0.14", 1.0), PO("c", "both_arms_up", "w11+0.2", "joy")],
     [S(0, "prop:pair", "medium", 0, "chest", amount=.12), S("w3-0.05", "prop:wee", .5, 0, .8, amount=.1), S("w6-0.05", "prop:pair", "medium", 0, "chest", punch="w11", amount=.15)],
     frames=[fr("pair", [0, .9, 0], [7, 2, 8.0]), fr("wee", [2.0, .9, -.7], [2, 1, 1.9])], signs=[sign("RULE 2", .03, pos=[0, .2, 7.2], hide="w3-0.05", size=.55)], sfx=POP("w11") + [["sparkle", "w11+0.2", .8]])
# ---- Finn
beat("I'm Finn.", BED, {"me": [0, 1.0, 0]}, [D("me", "wave", .02, face="happy")], [S(0, "me", "medium", 8)])
beat("I look great in the dark.", BED, {"me": [0, 1.0, 0]}, [F("me", "smug"), PO("me", "flex_r", .1, "smug"), PO("me", "flex_l", "w3", "smug"), F("me", "grin", "w5")], [S(0, "me", "medium", -6, amount=.35, punch="w5")], look="hall_night", sfx=[["ui_toggle", .02, 1.0]])
# ---- Chad
DOOR = [pr("doorway", 0, -8.9, 0, "door")]
beat("On Monday, we got a new kid.", CL, {"teacher": [4.3, .4, 18], "chad": [-1.4, -7.4, 0]}, [F("teacher", "happy"), D("teacher", "point", .15, xy=[-2, 2], face="happy"), D("chad", "wind", 0), D("chad", "walk", 0, to=[-1.2, -.6], stop=True), F("chad", "hot")],
     [S(0, ["teacher", "chad"], "medium", 0, amount=.15)], props=[pr("doorway", -1.4, -9.0, 0, "door")], signs=[sign("MONDAY", .05, pos=[1.2, -2, 7.9], size=.5)])
beat("Chad.", CL, {"chad": [0, .8, 0]}, [D("chad", "wind", 0), F("chad", "hot"), PO("chad", "hips", 0, "hot", pre=True)], [S(0, "chad", "close", 0, punch=.12, amount=.5)], props=[rays(0, -3.0)], sfx=[["sparkle", .05, 1.0], ["ding", .1, .7]])
WINDY = lambda **k: [pr("wind_lines", 0, -1.9, 0, "wind", path=[[0, 9, -1.9, 0, 0, 0], [1.0, -3, -1.9, 0, 0, 0], [1.9, -14, -1.9, 0, 0, 0]], **k), pr("wind_lines", 0, -2.2, 0, "wind b", path=[[0, 0, -2.2, 0, .4, 0], [1.9, -20, -2.2, 0, .4, 0]], **k), pr("paper_fly", 0, -3.6, 0, "paper", path=[[0, 8, -3.6, 0, 0, 0], [1.9, -9, -3.6, 0, .6, 0]], **k)]
beat("The wind was blowing his hair.", CL, {"chad": [0, .8, 0]}, [D("chad", "wind", 0), F("chad", "hot"), D("chad", "look", .05, turn=-18, nod=-8), D("chad", "look", "w3", turn=14, nod=-10), PO("chad", {"rarm.swing": 158, "rarm.raise": 26}, "w4", "hot")],
     [S(0, "chad", "medium", 6, amount=.3), S("w3", "chad", "close", -6, amount=.35)], props=WINDY(), sfx=[["whoosh", 0, 1.0], ["whoosh", .7, .9], ["whoosh", 1.3, .8]])
beat("We were indoors.", CL, {"me": [HX, 0, 0], "maya": [-HX, 0, 0]}, [seat("me", HX), seat("maya", -HX), F("me", "sus"), F("maya", "sus"), D("me", "look", .1, turn=26, nod=-10), D("maya", "look", .1, turn=26, nod=-10), D("me", "look", "w2", turn=0, nod=0), D("maya", "look", "w2", turn=0, nod=0), F("me", "blank", "w2"), F("maya", "blank", "w2")],
     [S(0, ["me", "maya"], "medium", 0, "chest", punch="w2")], props=[desk(HX), desk(-HX, "desk b"), pr("paper_fly", 0, -4.5, 0, "paper", path=[[0, -7, -4.5, 0, 0, 0], [1.1, 7, -4.5, 0, -1, 0]])], sfx=[["whoosh", 0, .6]])
beat("The teacher pointed at the empty seat.", CL, {"teacher": [4.4, .6, 10]}, [F("teacher", "happy"), D("teacher", "point", "w2", xy=[-2, 2.2], face="happy")],
     [S(0, "teacher", "medium", 0), S("w4-0.05", "prop:seat", "medium", 0, "chest", punch="w5")], frames=[fr("seat", [-HX, -1, 0], [5.6, 3, 4.6])], props=[desk(-HX)], signs=[sign("EMPTY", "w4", pos=[-HX, -2.6, 5.4], size=.55)], not_shown={"seat": "the empty chair behind the desk"})
TWO = [desk(HX), desk(-HX, "desk b")]
beat("Next to me.", CL, {"me": [HX, 0, 0]}, [seat("me", HX), F("me", "worried"), D("me", "look", .1, turn=-34), F("me", "terror", "w2"), D("me", "look", "w2", turn=0)], [S(0, "prop:two", "medium", 0, "chest", punch="w2", amount=.05)], frames=[fr("two", [0, -1, 0], [11, 3, 9.4])], props=TWO)
beat("\"Please, no.\"", CL, {"me": [HX, 0, 0]}, [seat("me", HX), F("me", "teary"), PO("me", {"arms.swing": (100, 100), "arms.raise": (-28, -28)}, .02, "teary"), F("me", "terror", "w1")], [S(0, "me", "medium", 0, "shoulder", punch="w1", amount=.4)], props=TWO)
beat("Chad sat down.", CL, {"me": [HX, 0, 0], "chad": [-HX, -2.2, 0]}, [seat("me", HX), F("me", "terror"), D("me", "look", .1, turn=-30), D("chad", "wind", 0), F("chad", "hot"), D("chad", "sit", .1, on=dict(x=-HX, y=-2.2, yaw=0, h=1.7)), F("chad", "hot", .5)],
     [S(0, "prop:two", "medium", 0, "chest", amount=.08)], frames=[fr("two", [0, -1, 0], [11, 3, 9.4])], props=TWO, sfx=[["thud", "w2", .7]])
def mini(who, x, at=None, z=3.05, y=.5): return ([D(who, "show", at)] if at is not None else []) + [Z(who, z)]
beat("Pop.", CL, {"me": [HX, 0, 0], "mini": [HX, .5, 0]}, [seat("me", HX), F("me", "shock"), pop("me", .06, .1), D("me", "hide", .16)] + mini("mini", HX, .14) + [F("mini", "scream"), PO("mini", "both_arms_up", .15, "scream")],
     [S(0, "prop:one", "medium", 0, "shoulder", kick=.06, amount=.3)], frames=[fr("one", [HX, .3, 1.8], [4, 2, 4.2])], props=TWO, scales={"mini": .2}, sfx=POP(.06))
beat("I was four inches tall.", DT, {"me": [1.7, 1.0, 0]}, [F("me", "shock"), D("me", "look", .1, turn=-24, nod=-10), F("me", "terror", "w2"), PO("me", "hands_on_head", "w2", "terror")],
     [S(0, "prop:rul", "medium", 0, "chest", punch="w2", amount=.2)], frames=[fr("rul", [0, 0, 0], [7, 2, 8.6])], props=[pr("giant_ruler", -1.9, .2, 0, "ruler"), PENCIL, ERASER], sfx=[["ui_error", "w2", .7]])
beat("\"Sup, little man,\" said Chad.", DT, {"me": [0, 3.0, 0], "chad": [0, GY, 0]}, [giant("chad"), D("chad", "wind", 0), F("chad", "hot_talk"), D("chad", "look", 0, nod=16), F("chad", "hot", "w3"), D("chad", "nod", "w4"), F("me", "terror"), D("me", "shock", .1), PO("me", "hands_on_head", "w1", "terror")],
     [S(0, "prop:big", "medium", 0, "ground", amount=.15, punch="w1")], frames=[fr("big", [0, -4, 0], [12, 3, 17])], scales={"chad": GS}, props=[PENCIL, ERASER], sfx=[["thud", 0, .8]])
# ---- Maya
beat("My best friend Maya put me in her pencil case.", DT, {"me": [2.4, 1.0, 0], "maya": [0, GY, 0]},
     [giant("maya"), F("maya", "happy"), D("maya", "look", 0, nod=14), F("maya", "joy", "w3"), Z("me", 6.6), Z("me", 0, -6.2, at="w5+0.15", dur=.5), D("me", "look", 0, turn=-20, nod=-12), F("me", "worried"), PO("me", {"arms.raise": (60, 60)}, "w3", "shock"), F("me", "scream", "w5"), PO("me", {"arms.raise": (30, 30)}, "w7", "sad")],
     [S(0, "prop:big", "medium", 0, "chest", amount=.15), S("w5-0.05", "prop:drop", "medium", 0, "chest", punch="w7", amount=.15)], frames=[fr("drop", [1.4, 0, 0], [9, 3, 9.6]), fr("big", [0, -4, 0], [12, 3, 17])], scales={"maya": GS}, props=case(0, 0) + [ERASER], sfx=[["whoosh", "w3", .8], ["thud", "w7", .7]])
beat("\"It's okay, Finn. It can't get worse.\"", DT, {"me": [0, 1.0, 0], "maya": [0, GY, 0]},
     [giant("maya"), F("maya", "talk"), D("maya", "look", 0, nod=14), F("maya", "happy", "w2"), F("maya", "talk", "w3"), Z("me", .4), F("me", "teary"), F("me", "sus", "w3"), D("me", "look", "w4", nod=-10)],
     [S(0, "prop:big", "medium", 0, "chest", amount=.15), S("w3-0.05", "me", "medium", 0, "shoulder", punch="w6", amount=.2)], frames=[fr("big", [0, -4, 0], [12, 3, 17])], scales={"maya": GS}, props=case() + [ERASER])
# ---- the brother
beat("Then the door opened.", CL, {}, [], [S(0, "prop:door", "medium", 0, "chest", punch="w3", amount=.3)],
     props=[pr("doorway", 0, -8.9, 0, "door"), pr("door_leaf", 0, -8.4, 0, "leaf", path=[[0, -1.85, -8.4, 0, 0, 0], ["w2", -1.85, -8.4, 0, 0, 0], ["w3+0.2", -1.85, -8.4, 105, 0, 0]])], sfx=[["door_open", "w2", 1.0], ["whoosh", "w3", .7]])
beat("It was Chad's older brother.", CL, {"bro": [0, -7.6, 0]}, [D("bro", "wind", 0), D("bro", "walk", 0, to=[0, .4], stop=True), F("bro", "hot"), PO("bro", "hips", "w3", "hot")],
     [S(0, "bro", "medium", 0, "ground", follow=True), S("w3-0.05", "bro", "close", 0, punch="w4", amount=.4)], props=[pr("doorway", 0, -8.9, 0, "door"), rays(0, -4.2, show="w3-0.05", scale=1.1)] + WINDY(show="w3-0.05"), scales={"bro": 1.22}, sfx=[["whoosh", 0, .8], ["sparkle", "w3", 1.0], ["ding", "w4", .8]])
beat("Pop. Chad shrank.", CL, {"chad": [-2.4, .8, 0], "bro": [2.7, .2, 0]}, [D("bro", "wind", 0), PO("bro", "hips", 0, "hot", pre=True), F("bro", "hot"), F("chad", "hot_shock"), PO("chad", "hands_on_head", 0, "hot_shock", pre=True), pop("chad", .1), F("chad", "hot_sad", "w1"), D("chad", "look", "w1", nod=-14)],
     [S(0, "prop:pair", "medium", 0, "chest", kick=.1, amount=.15), S("w1-0.02", "prop:wee", .5, 0, .8, amount=.12)], frames=[fr("pair", [0, .6, 0], [7, 2, 8.6]), fr("wee", [-2.4, .8, -.7], [2, 1, 1.9])], scales={"bro": 1.22}, sfx=POP(.1))
beat("So I grew back! For one second.", CL, {"me": [0, 1.0, 0], "bro": [-6.8, -1.2, -90]}, [was("me"), F("me", "sad"), pop("me", "w2", 1.0), PO("me", "both_arms_up", "w2+0.1", "joy"), D("me", "hop", "w3+0.1"), F("me", "joy", "w3"), F("bro", "hot"), D("bro", "wind", 0), D("bro", "walk", "w4-0.4", to=[-3.5, -1.0], stop=True), D("bro", "turn", "w5+0.2", yaw=-15), F("me", "worried", "w5"), D("me", "look", "w5", turn=-34), F("me", "terror", "w6")],
     [S(0, "prop:solo", "medium", 0, "chest", punch="w2", amount=.2), S("w4-0.02", "prop:pair", "medium", 0, "chest", amount=.2, punch="w6")], frames=[fr("solo", [0, 1, 0], [5, 2, 6.4]), fr("pair", [-1.7, .4, 0], [7, 2, 8.6])], scales={"bro": 1.22}, sfx=[["sparkle", "w3", .8]])
beat("Pop.", CL, {"me": [0, 1.0, 0], "bro": [-3.5, -1.0, -15]}, [F("bro", "hot"), D("bro", "wind", 0), F("me", "scream"), pop("me", .06, .06)], [S(0, "prop:pair", "medium", 0, "chest", kick=.06, amount=.2)], frames=[fr("pair", [-1.7, .4, 0], [7, 2, 8.6])], scales={"bro": 1.22}, sfx=POP(.06))
# ---- the ant
ANT = lambda **k: pr("ant_hunk", 2.6, -.2, 0, "ant", yaw=-6, scale=.85, **k)
beat("Now I was smaller than an ant.", DT, {"me": [-3.7, 1.4, 0]}, [F("me", "terror"), D("me", "look", .1, turn=22), D("me", "shock", "w4"), F("me", "shock", "w4")],
     [S(0, "me", "medium", 0), S("w3-0.02", "prop:ants", "medium", 0, "chest", punch="w6", amount=.06)], frames=[fr("ants", [.4, 0, 0], [12, 3, 12.2])], props=[pr("ant_hunk", 2.6, -.2, 0, "ant", scale=.85, path=[[0, 9, -.6, 0, 0, 0], ["w3", 9, -.6, 0, 0, 0], ["w6", 2.6, -.2, -6, 0, 0]])], sfx=[["step_wood", "w4", .6], ["step_wood", "w5", .6]])
beat("And the ant was kind of handsome.", DT, {"me": [-3.7, 1.4, 0]}, [F("me", "sus"), D("me", "look", 0, turn=22), F("me", "worried", "w5"), F("me", "terror", "w6")],
     [S(0, "prop:face", "medium", 0, "chest", amount=.5, punch="w3"), S("w5-0.02", "prop:ants", "medium", 0, "chest", punch="w6", amount=.06)], frames=[fr("ants", [.4, 0, 0], [12, 3, 12.2]), fr("face", [3.7, 0, .8], [5, 2, 5.4])], props=[ANT()], sfx=[["sparkle", "w5", .9]])
beat("Pop.", DT, {"me": [-3.7, 1.4, 0]}, [F("me", "scream"), pop("me", .06, .12)], [S(0, "prop:ants", "medium", 0, "chest", kick=.06, amount=.15)], frames=[fr("ants", [.4, 0, 0], [12, 3, 12.2])], props=[ANT()], sfx=POP(.06))
# ---- dad
beat("Then Dad came to pick me up.", CL, {"dad": [1.8, -7.8, 0], "bro": [-3.4, .4, -12]}, [D("dad", "walk", 0, to=[2.2, .6], stop=True), F("dad", "happy"), D("bro", "wind", 0), PO("bro", "hips", 0, "hot", pre=True), F("bro", "hot"), D("bro", "look", "w4", turn=24)],
     [S(0, "prop:pair", "medium", 0, "chest", amount=.2)], frames=[fr("pair", [-.6, .4, 0], [8, 2, 9.0])], props=[pr("doorway", 1.8, -8.9, 0, "door")], scales={"bro": 1.22})
beat("\"Hey, buddy, ready to...\"", CL, {"dad": [2.2, .6, 0], "bro": [-3.4, .4, -12]}, [D("dad", "wave", .02, face="talk"), F("dad", "talk"), D("bro", "wind", 0), PO("bro", "hips", 0, "hot", pre=True), F("bro", "hot"), D("dad", "look", "w3", turn=-34), F("dad", "shock", "w3")],
     [S(0, "dad", "medium", 0), S("w3-0.15", "prop:pair", "medium", 0, "chest", amount=.2)], frames=[fr("pair", [-.6, .4, 0], [8, 2, 9.0])], scales={"bro": 1.22})
beat("Pop.", CL, {"dad": [2.2, .6, 0], "bro": [-3.4, .4, -12]}, [F("dad", "scream"), pop("dad", .06), D("bro", "wind", 0), PO("bro", "hips", 0, "hot", pre=True), F("bro", "hot")], [S(0, "prop:pair", "medium", 0, "chest", kick=.06, amount=.2)], frames=[fr("pair", [-.6, .4, 0], [8, 2, 9.0])], scales={"bro": 1.22}, sfx=POP(.06))
beat("\"Hey, buddy.\"", DT, {"dad": [-1.9, 1.0, 0], "me": [1.9, 1.0, 0]}, [Z("dad", .4), Z("me", .4), F("dad", "blank"), F("me", "blank"), PO("dad", {"rarm.raise": 125}, .08, "blank"), D("dad", "look", .05, turn=16), D("me", "look", .1, turn=-14)], [S(0, ["dad", "me"], "medium", 0, "shoulder", amount=.15)], props=case(), sfx=[["ui_question", .5, .4]])
# ---- nobody left
KIDS = {"k1": -5.4, "k2": -3.1, "k3": 3.1, "k4": 5.4}
beat("The whole class was gone.", CL, dict({k: [x, 1.6 if abs(x) < 4 else -1.2, 0] for k, x in KIDS.items()}, bro=[0, -1.6, 0]),
     [d for i, k in enumerate(KIDS) for d in (F(k, "worried"), pop(k, .12 + i * .2), PO(k, "both_arms_up", .14 + i * .2, "scream"))] + [D("bro", "wind", 0), F("bro", "hot"), F("bro", "hot_sad", "w3")],
     [S(0, "prop:all", "medium", 0, "chest", amount=.12, punch="w4")], frames=[fr("all", [0, 0, 0], [13, 3, 11.4])], scales={"bro": 1.22}, sfx=sum([POP(.12 + i * .2) for i in range(4)], []))
beat("The brother looked around.", CL, {"bro": [0, .6, 0]}, [D("bro", "wind", 0), F("bro", "hot_sad"), D("bro", "look", .1, turn=-38), D("bro", "look", "w2+0.2", turn=38)], [S(0, "bro", "medium", 0)], scales={"bro": 1.22})
beat("\"Why does everybody keep leaving?\"", CL, {"bro": [0, .6, 0]}, [D("bro", "wind", 0), F("bro", "hot_talk"), PO("bro", "shrug", "w1", "hot_talk"), F("bro", "hot_sad", "w4")], [S(0, "bro", "medium", 6), S("w3", "bro", "close", -6, amount=.4)], scales={"bro": 1.22}, sfx=[["ui_question", "w4+0.3", .6]])
# ---- the idea
beat("That's when I realized.", DT, {"me": [0, 1.0, 0]}, [Z("me", .4), F("me", "sus"), F("me", "shock", "w3"), PO("me", {"rarm.raise": 160}, "w3", "joy")], [S(0, "me", "medium", 0, "shoulder", punch="w3", amount=.4)], props=case(), sfx=[["ding", "w3", 1.0]])
beat("No mirrors.", BED, {}, [], [S(0, "prop:mirror", "medium", 0, "chest", kick="w1", amount=.3)], props=[pr("banned_mirror", 0, -1.2, 0, "mirror")], sfx=[["thud", "w1", .8]])
beat("He had never seen his own face.", CL, {"bro": [0, .6, 0]}, [D("bro", "wind", 0), F("bro", "hot_sad"), PO("bro", {"rarm.swing": 128, "rarm.raise": -34}, "w3", "hot_sad"), PO("bro", {"arms.swing": (128, 128), "arms.raise": (-34, -34)}, "w5", "hot_shock"), D("bro", "look", "w4", turn=12)],
     [S(0, "bro", "medium", 0), S("w4-0.05", "bro", "close", 0, amount=.4, punch="w6")], signs=[sign("?", "w2", pos=[2.0, .2, 7.6], size=.7, hide="w4-0.06")], scales={"bro": 1.22})
# ---- the climb
PH = lambda prop="phone_flat", **k: pr(prop, 0, 0, 0, "phone", **k)
beat("So I ran across the desk.", DT, {"me": [-8, -9, -35]}, [D("me", "run", 0, to=[6, 11]), F("me", "scream")], [S(0, "me", .45, 0, follow=True, amount=.05)], props=[pr("giant_pencil", 4.5, -7, 0, "pencil", yaw=14), pr("giant_eraser", -7.5, -2, 0, "eraser", yaw=-18), pr("giant_pencil", 10, 2, 0, "pencil b", yaw=50)], sfx=[["whoosh", 0, .8]])
beat("I climbed Maya's phone.", DT, {"me": [0, -6.9, 0]}, [Z("me", -3.4), Z("me", 0, 4.2, at="w1-0.05", dur=.55), PO("me", {"arms.swing": (150, 150)}, 0, "pain", pre=True), F("me", "pain"), D("me", "walk", "w1+0.35", to=[0, -2.4], stop=True), PO("me", "both_arms_up", "w3", "grin"), F("me", "grin", "w3")],
     [S(0, "prop:view", "medium", 18, "high", amount=.15, punch="w3")], frames=[fr("view", [0, -4, 0], [8, 4, 6])], props=[PH()])
beat("I jumped on the camera button.", DT, {"me": [0, -2.4, 0]}, [Z("me", .8), F("me", "furious"), D("me", "jump", "w1", dx=0, dy=6.2, height=4.6), F("me", "scream", "w1")],
     [S(0, "prop:view", "medium", 20, "high", amount=.2)], frames=[fr("view", [0, .5, 0], [8, 8, 7])], props=[PH()], sfx=[["whoosh", "w1", .9]], not_shown={"camera": "the red camera button on the phone"})
beat("With both feet.", DT, {"me": [0, 4.0, 0]}, [Z("me", 6.0, .9, at=0, dur=.5), F("me", "scream"), PO("me", {"arms.raise": (110, 110)}, 0, "scream", pre=True), PO("me", "both_arms_up", "w2", "grin")],
     [S(0, "prop:view", "medium", 0, "chest", kick=.3, amount=.2)], frames=[fr("view", [0, 4, 0], [6, 2, 7])], props=[PH()], sfx=[["thud", .28, 1.0], ["ui_toggle", .3, 1.0]], not_shown={"feet": "he lands on the button"})
beat("The screen flipped.", DT, {"me": [5.0, .6, 24]}, [F("me", "shock"), D("me", "look", .1, nod=20), D("me", "hop", "w2"), F("me", "joy", "w2")], [S(0, "prop:view", "medium", 0, "high", punch="w2", amount=.25)], frames=[fr("view", [1.6, .5, 0], [11, 12, 6])],
     props=[PH(hide="w2"), pr("phone_selfie", 0, 0, 0, "screen", show="w2")], sfx=[["ui_maximize", "w2", 1.0], ["whoosh", "w2-0.1", .7]])
beat("He leaned in.", DT, {"me": [4.6, 3.0, 20], "bro": [0, -20, 0]}, [Z("bro", GZ), D("bro", "wind", 0), F("bro", "hot"), PO("bro", {"torso.pitch": 24, "head.nod": 10}, .1, "hot"), F("me", "terror"), D("me", "look", .1, turn=30, nod=-20)],
     [S(0, "prop:big", "medium", 0, "chest", amount=.3)], frames=[fr("big", [0, -4, 0], [12, 3, 17])], scales={"bro": GS}, props=[pr("phone_selfie", 0, 0, 0, "phone")], sfx=[["whoosh", .1, .7]])
beat("\"Whoa. Who is that?\"", CL, {"bro": [0, .6, 0]}, [D("bro", "wind", 0), F("bro", "hot_shock"), F("bro", "hot_love", "w1"), PO("bro", {"arms.swing": (128, 128), "arms.raise": (-34, -34)}, "w1", "hot_love")],
     [S(0, "bro", "close", 0, punch=.1, amount=.3), S("w1-0.02", "prop:face", "medium", 0, "chest", punch="w3", amount=.3)], frames=[fr("face", [-1.6, 0, 0], [8, 2, 9.0])], props=[pr("phone_up", -3.7, .4, .8, "phone", scale=.5, yaw=-10, show="w1-0.02")], scales={"bro": 1.22}, sfx=[["sparkle", "w1", 1.0]])
beat("Pop.", CL, {"bro": [0, .6, 0]}, [D("bro", "wind", 0), F("bro", "hot_love"), pop("bro", .08)], [S(0, "prop:face", "medium", 0, "chest", kick=.08, amount=.2)], frames=[fr("face", [-1.6, 0, 0], [8, 2, 9.0])], props=[pr("phone_up", -3.7, .4, .8, "phone", scale=.5, yaw=-10)], scales={"bro": 1.22}, sfx=POP(.08))
beat("Everybody grew back!", CL, dict({k: [x, 1.0 if k in ("k2", "k3") else -1.8, 0] for k, x in zip(KIDS, (-4.8, -2.1, 2.1, 4.8))}),
     [d for i, k in enumerate(KIDS) for d in (was(k), F(k, "shock"), pop(k, ["w1-0.1", "w1+0.02", "w1+0.14", "w1+0.26"][i], 1.0), PO(k, "both_arms_up", "w2", "joy"), D(k, "hop", "w2+%.2f" % (.05 * i)))],
     [S(0, "prop:all", "medium", 0, "chest", amount=.15, punch="w2")], frames=[fr("all", [0, 0, 0], [12, 3, 10.6])], sfx=[["rise", "w1-0.2", .7], ["sparkle", "w2", 1.0]])
beat("Dad was still in the pencil case.", CL, {"dad": [0, .5, 0], "me": [4.6, .8, 12], "maya": [-4.6, .8, -12]}, [Z("dad", .3), F("dad", "blank"), PO("dad", {"arms.raise": (40, 40)}, 0, "blank", pre=True), PO("dad", "shrug", "w5", "blank"), F("me", "sus"), F("maya", "sus"), D("me", "look", .1, turn=30), D("maya", "look", .1, turn=-30)],
     [S(0, "prop:trio", "medium", 0, "chest", amount=.2, punch="w5")], frames=[fr("trio", [0, .6, 0], [9.6, 2, 9.8])], props=[pr("pencil_case", 0, 0, 0, "pencil case", scale=.44), pr("pencil_case_front", 0, 1.75, 0, "case front", scale=.44)], contacts=[], sfx=[["ui_error", "w5", .6]])
# ---- hero, haircut, spoon
beat("I was a hero.", CL, {"me": [0, 1.2, 0], "maya": [-4.0, -.6, -20], "k3": [4.0, -.6, 20]}, [F("me", "smug"), PO("me", "hips", .05, "smug"), PO("maya", "both_arms_up", .05, "joy"), PO("k3", "both_arms_up", .1, "joy"), D("maya", "hop", .3), D("k3", "hop", .4)], [S(0, "prop:trio", "medium", 0, "ground", punch="w3", amount=.2)], frames=[fr("trio", [0, .6, 0], [9, 2, 8.4])], props=[rays(0, -3.4)], sfx=[["sparkle", "w3", .8]])
beat("That night, Mom gave me a haircut.", BED, {"me": [.8, 1.0, 0], "mom": [-3.4, .4, -30]}, [D("me", "sit", on=dict(x=.8, y=1.0, yaw=0, h=1.6), pre=True), D("me", "wear", 0, item="salon_cape"), F("me", "worried"), D("mom", "hold", 0, item="scissors", face="happy"), F("mom", "happy"), PO("mom", {"rarm.swing": 118, "rarm.raise": -20}, "w2", "joy"), PO("mom", {"rarm.swing": 100, "rarm.raise": -10}, "w4", "joy"), PO("mom", {"rarm.swing": 120, "rarm.raise": -22}, "w5", "joy")],
     [S(0, "prop:pair", "medium", 0, "chest", amount=.2, punch="w6")], contacts=[["me", "mom", 0, "end"]], frames=[fr("pair", [-1.2, .8, 0], [7, 2, 8.2])], props=[pr("hair_pile", .8, 1.0, 0, "hair")], look="room_night", sfx=[["ui_scratch", "w2", .8], ["ui_scratch", "w4", .8], ["ui_scratch", "w5", .8]], not_shown={"gave": "she is cutting his hair"})
beat("The first good one of my life.", BED, {"cut": [0, 1.0, 0]}, [F("cut", "smug"), D("cut", "wind", 0), D("cut", "look", .05, turn=-18), D("cut", "look", "w3", turn=14), PO("cut", "flex_r", "w2", "grin")], [S(0, "cut", "medium", 0, punch="w2", amount=.3), S("w4", "cut", "close", 8, amount=.3)], props=[rays(0, -2.8)], look="room_night", sfx=[["sparkle", .05, 1.0], ["ding", "w2", .7]])
beat("\"Look how handsome you are!\"", BED, {"mom": [-2.3, .8, -14], "cut": [2.3, .9, 14]}, [F("mom", "joy"), D("mom", "clap", .05, until="w3", face="joy"), F("cut", "blushing"), PO("cut", "hips", .05, "blushing")], [S(0, ["mom", "cut"], "medium", 0, punch="w2")], look="room_night")
beat("And she held up a spoon.", BED, {"mom": [-2.3, .8, -14], "cut": [2.3, .9, 14]}, [F("mom", "happy"), D("mom", "hold", "w1", item="spoon", face="joy"), F("cut", "happy"), F("cut", "terror", "w5-0.15"), PO("cut", "hands_on_head", "w5", "scream"), pop("cut", "w5+0.3")],
     [S(0, ["mom", "cut"], "medium", 0, amount=.1), S("w3", "prop:spoony", "medium", 0, "chest", amount=.2, kick="w5+0.3")], frames=[fr("spoony", [0, 1, 0], [6.6, 2, 6.0])], props=[], look="room_night", sfx=[["ding", "w3", .8]] + POP("w5+0.3"))

cast = dict(me="finn", mini="finn", cut="finn_cut", maya="sunny", mom="elena", dad="hank", teacher="mr_pickett", mayor="mayor_plum", ff="firefighter", unc="dash", twin="dash", guard="principal_stone",
            hunk="chad", chad="chad", bro="chad_bro", a="oscar", b="toby", c="cody", k1="oscar", k2="poppy", k3="toby", k4="daisy")
p = os.path.join(R, "bounce", "clips", "mogged")
want = open(os.path.join(p, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
for q in (os.path.join(p, "plan.json"), os.path.join(R, "scripts", "mogged_plan.json")):
    json.dump(dict(title="Never Sit Next To CHAD", cast=cast, beats=B), open(q, "w"), indent=1)
print(len(B), "beats")
