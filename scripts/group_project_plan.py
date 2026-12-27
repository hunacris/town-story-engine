"""Writes the scene plan for "The Group Project" -> bounce/clips/group_project/plan.json"""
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
RED, GOLD, GRN, ORG = "#ef4444", "#facc15", "#22c55e", "#f97316"
def pc(n, who, show=0, **k):
    """The number over somebody's head."""
    return dict(dict(text="%d%%" % n, show=show, over=who, z=6.9, size=.8, color=RED if n < 10 else ORG if n < 50 else GRN, sfx="ui_pop", follow=True), **k)
def sign(text, show=0, over=None, pos=None, color=GOLD, sfx="ding", **k):
    d = dict(text=text, show=show, color=color, sfx=sfx, **k)
    if over: d["over"] = over
    if pos: d["pos"] = pos
    return d
def beat(text, set_, place, do, shots, life=(0, 0), **k): B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))
sit = lambda who, on, **k: D(who, "sit", on=on, pre=True, **k)
CL, HALL, NIGHT, PARK = "classroom", "school_hall", "school_hall_night", "park"
flat = lambda who, z=1.45: D(who, "flatten", pre=True, z=z, zdur=.01)
STUCK = {"arms.swing": (150, 150), "arms.raise": (-40, -40), "legs.raise": 8, "head.tilt": 8}
VOL = pr("volcano", 0, -3.4, 0, "volcano")
HOT = pr("volcano_hot", 0, -3.4, 0, "volcano")
MESS = [pr("lava_puddle", -4.6, .2, 0, "lava"), pr("lava_puddle", 5.0, -2.4, 0, "lava", yaw=70, scale=.8)]
LV = lambda who, specs=False: [D(who, "wear", 0, item="lava_hat"), D(who, "wear", 0, item="lava_vest")]

# ---- the rule
beat("In this town, if you skip the group work,", CL, {"kid": [0, 3.4, 0], "hz": [-5.4, 1.0, -30], "os": [5.4, 1.0, 30]},
     [D("kid", "backwards", 0, dist=7.75, dur=1.3), F("kid", "terror"), D("kid", "pose", 0, pose={"arms.swing": (88, 88), "arms.raise": (14, 14), "torso.pitch": 14, "head.nod": -8}, keep=True, pre=True),
      D("kid", "flatten", 1.27, z=1.45, zdur=.16), PO("kid", STUCK, 1.28, "scream"), F("hz", "shock"), F("os", "shock"), PO("hz", "hands_on_head", .1, "shock"), PO("os", "both_arms_up", .2, "shock")],
     [S(0, "kid", "medium", 0, "chest", follow=True), S(1.0, "prop:school poster", "medium", 0, kick=1.3, amount=.2)],
     signs=[pc(0, "kid", 0, z=6.7, hide=1.27)], props=[pr("poster_dino", 0, -4.8, 0, "school poster")], sfx=[["whoosh", 0, 1.0], ["thud", 1.28, 1.0], ["plate", 1.3, .4]])
ST = {"kid": [0, -4.35, 0]}
beat("you become the project.", CL, dict(ST, hz=[-5.8, .9, -35], os=[5.8, .9, 35]), [flat("kid"), PO("kid", STUCK, 0, "terror", pre=True), F("kid", "sob", "w3"), F("hz", "worried"), F("os", "sus"), D("os", "look", .1, turn=-20), D("hz", "look", .1, turn=20)],
     [S(0, "kid", "close", 14, amount=.5), S("w3-0.05", "prop:school poster", "medium", 0, punch="w3+0.1")], props=[pr("poster_dino", 0, -4.8, 0, "school poster")])
beat("Forever.", NIGHT, {"kid": [0, -4.35, 0]}, [flat("kid"), PO("kid", STUCK, 0, "sob", pre=True), F("kid", "blank", .5)], [S(0, "prop:school poster", "medium", 0, kick=.06)],
     props=[pr("poster_dino", 0, -4.8, 0, "school poster")], signs=[sign("50 YEARS LATER", .02, pos=[0, -3.9, 9.6], size=.55)], sfx=[["thud", .02, .8]])
# ---- the numbers
beat("Everyone can see how much you did.", HALL, {"os": [3.8, .4, 15], "lu": [0, 1.0, 0], "co": [-3.8, .4, -15]},
     [F("lu", "happy"), D("lu", "nod", .1), F("os", "smug"), PO("os", "hips", .05, "smug"), F("co", "worried"), PO("co", "hands_on_head", "w4", "blushing")],
     [S(0, ["os", "lu", "co"], "medium", 0), S("w4-0.05", "co", "medium", -8, punch="w6")], life=(3, 2), signs=[pc(80, "os", .02), pc(45, "lu", .15), pc(3, "co", .3)])
beat("It floats right over your head.", HALL, {"da": [0, .8, 0]}, [F("da", "worried"), D("da", "look", .1, nod=-14), D("da", "jump", "w3", height=2.2), D("da", "jump", "w5", height=2.2), PO("da", {"arms.swing": (172, 172), "arms.raise": (-12, -12)}, "w2", "pain")],
     [S(0, "da", "medium", 8), S("w4-0.05", "da", "medium", -14, "ground")], life=(3, 2), signs=[pc(6, "da", 0, z=7.9)])
# ---- cousin
beat("My cousin did zero percent of the solar system.", CL, {"cz": [-3.0, 1.8, -10], "hz": [3.4, 1.0, 20]},
     [sit("cz", "floor"), D("cz", "hold", 0, item="controller", face="joy"), D("hz", "loop", 0, kind="scrub"), F("hz", "angry"), D("cz", "nod", "w4")],
     [S(0, ["cz", "hz"], "medium", 0), S("w3-0.05", "cz", "medium", -12, punch="w4"), S("w6-0.05", ["prop:solar system", "hz"], "medium", 8, "high")], props=[pr("solar_system", 0, -4.0, 0, "solar system")], signs=[pc(0, "cz", .05, z=5.0), pc(100, "hz", .1)])
beat("Now he's Pluto.", "space", {"cz": [0, 0, 0]}, [D("cz", "wear", 0, item="pluto"), D("cz", "float", 0, amp=.7), F("cz", "shock"), F("cz", "sob", "w2+0.3")], [S(0, "cz", "medium", 0, kick="w2")],
     props=[pr("planet_ring", 8.6, -11, 2.5, "planet a"), pr("planet_red", -7.4, -9, 5.2, "planet b", scale=.8), pr("planet_blue", -8.4, -10, -4.6, "planet c")], sfx=[["ui_pop", 0, .8], ["sparkle", .05, .5]])
# ---- mayor
beat("The mayor did nothing on the new bridge.", PARK, {"mayor": [-2.6, 3.4, -5], "wk": [5.6, -5.2, 20, 0]},
     [D("mayor", "hold", 0, item="soda", face="smug"), F("mayor", "joy", "w3"), D("mayor", "nod", "w3"), D("wk", "flatten", pre=True, to=0, z=2.6, zdur=.01), D("wk", "loop", 0, kind="scrub"), F("wk", "pain")],
     [S(0, ["mayor", "wk"], "medium", 0, amount=.15), S("w3-0.05", "mayor", "medium", -10, punch="w3+0.1")], props=[pr("bridge", 0, -5.6, 0, "bridge")], signs=[pc(0, "mayor", .1, z=8.2), pc(100, "wk", .2, z=9.2)])
CAR = [[0, 17, -5.6, 180, 2.6, 0], ["w1", 8, -5.6, 180, 2.6, 0], ["w2", 3.2, -5.6, 180, 3.0, 0], ["w3", -1.2, -5.6, 180, 3.45, 0], ["w4", -7, -5.6, 180, 2.6, 0], ["w4+0.36", -14, -5.6, 180, 2.6, 0]]
beat("Now we drive over him.", PARK, {"mayor": [.6, -4.4, 0]}, [D("mayor", "lie", pre=True, x=.6, y=-4.6, z=2.35, yaw=90, face="shock"), F("mayor", "terror"), F("mayor", "pain", "w2"), F("mayor", "dizzy", "w4")],
     [S(0, "prop:gap", "medium", 0, "high", amount=.2, kick="w3")], frames=[dict(name="gap", pos=[0, -4.6, 1.4], size=[11, 4, 4.6])], props=[pr("bridge", 0, -5.6, 0, "bridge"), pr("car", 17, -5.6, 2.6, "car", path=CAR)], sfx=[["bus_pass", 0, .35], ["hit_soft", "w2+0.1", 1.0], ["hit_soft", "w3+0.1", 1.0]])
# ---- rule two
beat("But if you say somebody else did it,", HALL, {"ro": [2.8, .8, 15], "lu": [-2.8, .8, -10]},
     [F("ro", "talk"), D("ro", "point", "w3", xy=[-2.8, 1.6], face="talk"), F("lu", "sus"), F("lu", "shock", "w4"), D("lu", "look", "w3", turn=35)],
     [S(0, "ro", "medium", 6), S("w3-0.05", ["ro", "lu"], "medium", 0, punch="w5")], life=(2, 2), signs=[pc(90, "ro", 0), pc(0, "lu", 0), sign("RULE 2", .03, pos=[2.8, .2, 9.0], hide="w3-0.05", size=.6)])
beat("they get your number.", HALL, {"ro": [2.8, .8, 5], "lu": [-2.8, .8, -5]}, [F("ro", "happy"), F("ro", "scream", "w3"), PO("ro", "hands_on_head", "w3", "scream"), F("lu", "shock"), F("lu", "joy", "w3"), PO("lu", "both_arms_up", "w3+0.05", "joy"), D("lu", "hop", "w3+0.1")],
     [S(0, ["ro", "lu"], "medium", 0, punch="w3")], life=(2, 2), signs=[pc(90, "ro", 0, hide="w2"), pc(0, "lu", 0, hide="w2"), pc(0, "ro", "w2"), pc(90, "lu", "w2")], sfx=[["sparkle", "w2", 1.0], ["whoosh", "w1", .6]])
# ---- the group
beat("I'm Finn.", CL, {"me": [0, 1.6, 0]}, [D("me", "wave", .02, face="happy")], [S(0, "me", "medium", 8)])
beat("My group had a volcano,", CL, {"me": [4.6, -1.0, 25]}, [D("me", "point", .15, xy=[0, 1.5], face="joy")], [S(0, ["me", "prop:volcano"], "medium", 0), S("w3-0.02", "prop:volcano", "medium", -10, punch="w4")], props=[VOL])
beat("my best friend Maya,", CL, {"me": [2.3, 1.0, 8], "maya": [-2.3, 1.0, -8]}, [D("maya", "wave", .05, face="joy"), F("me", "happy"), D("maya", "hop", "w3")], [S(0, ["me", "maya"], "medium", 0)], props=[VOL])
beat("and Vince.", CL, {"vince": [0, .8, 0]}, [PO("vince", "hips", 0, "smug", pre=True), F("vince", "evil", "w1")], [S(0, "vince", "medium", -8, "ground", kick="w1")], props=[VOL], sfx=[["thud", "w1", .9]])
beat("Vince did ninety-eight percent.", CL, {"vince": [0, .8, 0]}, [PO("vince", "hips", 0, "smug", pre=True), PO("vince", "flex_r", "w2", "smug"), D("vince", "nod", "w3")], [S(0, "vince", "medium", 8, punch="w2")], props=[VOL], signs=[pc(98, "vince", "w2", size=1.0, sfx="ding")])
beat("He wouldn't let us touch anything.", CL, {"vince": [0, .2, 0], "me": [4.1, 1.8, 35], "maya": [-4.1, 1.8, -35]},
     [D("me", "pose", .1, pose={"rarm.swing": 85, "rarm.raise": 4}, keep=True, face="happy"), D("maya", "pose", .1, pose={"larm.swing": 85, "larm.raise": 4}, keep=True, face="happy"), PO("vince", {"arms.raise": (88, 88)}, "w1", "furious"), D("me", "shock", "w3"), D("maya", "shock", "w3+0.1"), F("me", "sad", "w5"), F("maya", "sad", "w5")],
     [S(0, ["me", "vince", "maya"], "medium", 0, punch="w1+0.05"), S("w4", "vince", "close", 10)], props=[VOL], signs=[pc(98, "vince", 0)], sfx=[["ui_error", "w1", .8]])
beat("Maya held the tape. One percent.", CL, {"maya": [0, 1.0, 0]}, [D("maya", "hold", 0, item="tape_roll", face="happy"), F("maya", "sad", "w4")], [S(0, "maya", "medium", -14), S("w4-0.05", "maya", "medium", 6, "high", punch="w4+0.1")], props=[VOL], signs=[pc(1, "maya", "w4")])
FS = pr("font_screen", 2.7, -3.0, 0, "font", yaw=-6)
beat("I picked the font. One percent.", CL, {"me": [-3.4, .2, -15]}, [D("me", "point", "w1", xy=[2.7, 1.2], face="joy"), F("me", "smug", "w3"), F("me", "blank", "w4"), PO("me", "shrug", "w4+0.1", "blank")], [S(0, ["me", "prop:font"], "medium", 0), S("w4-0.05", "me", "medium", 8, punch="w4+0.1")], props=[FS], signs=[pc(1, "me", "w4")])
PM = pr("poster_maybe", 0, -4.6, 0, "school poster")
beat("\"You need ten by the bell,\" said Mrs. Crump.", CL, {"crump": [2.4, .8, 10]}, [F("crump", "talk"), D("crump", "point", "w2", xy=[-2.8, 4], face="angry"), PO("crump", "hips", "w6", "angry"), D("crump", "nod", "w5")],
     [S(0, ["crump", "prop:bell"], "medium", 0), S("w6-0.05", "crump", "close", -8, amount=.5)], signs=[sign("NEED 10%", "w2", pos=[0, .2, 8.4], hide="w6-0.05", size=.6, color=RED)], sfx=[["ui_error", "w2", .6]], props=[pr("school_bell", -2.8, -.6, 2.4, "bell")])
beat("\"Or you're on the poster.\"", CL, {"crump": [6.2, 1.0, 25]}, [D("crump", "point", .1, xy=[0, 0], face="evil")], [S(0, ["crump", "prop:school poster"], "medium", 0, "chest", punch="w4")], props=[PM], sfx=[["ui_error", "w4", .8]])
# ---- the clock and the tries
beat("Five minutes left.", CL, {"me": [-3.6, -.4, -15], "maya": [-7.8, -1.4, -25]}, [F("me", "worried"), F("maya", "worried"), PO("me", "hands_on_head", "w1", "terror")], [S(0, "prop:clock", "medium", 0, amount=.15), S("w1+0.1", ["prop:clock", "me"], "medium", 0)],
     props=[pr("timer_5", 2.4, -1.0, 0, "clock")], sfx=[["wood_knock", 0, .7], ["wood_knock", .5, .7], ["wood_knock", 1.0, .7]])
RK = pr("rock", 0, -.6, 0, "rock")
beat("I tried to paint a rock.", CL, {"me": [2.9, -.4, 45]}, [D("me", "hold", 0, item="paint_brush", face="happy"), PO("me", {"rarm.swing": 58, "rarm.raise": -4, "torso.pitch": 8}, .02), PO("me", {"rarm.swing": 48, "rarm.raise": 8}, "w3"), PO("me", {"rarm.swing": 62, "rarm.raise": -4}, "w4"), PO("me", {"rarm.swing": 50, "rarm.raise": 6}, "w5")], [S(0, ["me", "prop:rock"], "medium", 0)], props=[RK], signs=[pc(1, "me", 0)])
BRUSH = [["w1", 1.1, .6, 0, 3.4, 90, 1], ["w1+0.2", .3, 1.4, 160, 6.2, 200, 1], ["w1+0.5", -.8, 2.6, 300, 4.6, 400, 1], ["w1+0.75", -1.6, 3.4, 380, .3, 450, 1]]
beat("Vince slapped my hand.", CL, {"me": [2.9, -.4, 45], "vince": [-2.9, -.4, -45]}, [D("me", "hold", 0, item="paint_brush", until="w1", face="happy"), D("me", "pose", 0, pose={"rarm.swing": 56}, keep=True, pre=True), PO("vince", {"rarm.swing": 150, "rarm.raise": -10}, .05, "furious"), PO("vince", {"rarm.swing": 62, "rarm.raise": 0, "torso.pitch": 10}, "w1-0.02", "furious"), F("me", "pain", "w1"), D("me", "shock", "w1+0.05"), F("me", "sad", "w3")],
     [S(0, ["me", "vince"], "medium", 0, kick="w1")], props=[RK, pr("paint_brush", 1.1, .6, 3.4, "flying brush", path=BRUSH, show="w1")], sfx=[["punch_light", "w1", 1.0]])
beat("Maya tried to add a tree.", CL, {"maya": [4.4, -1.0, 35]}, [D("maya", "hold", 0, item="mini_tree", face="happy"), D("maya", "pose", .02, pose={"rarm.swing": 52, "rarm.raise": 4}, keep=True), D("maya", "nod", "w3"), F("maya", "joy", "w5")], [S(0, ["maya", "prop:volcano"], "medium", 0, punch="w5")], props=[VOL], signs=[pc(1, "maya", 0)])
beat("Vince ate the tree.", CL, {"vince": [1.6, 1.2, -5], "maya": [-3.2, .4, -30]}, [D("vince", "eat", 0, item="mini_tree"), F("vince", "smug"), F("maya", "shock"), PO("maya", "hands_on_head", "w1", "scream")], [S(0, "vince", "medium", 8, punch="w1"), S("w2", ["vince", "maya"], "medium", 0)], props=[VOL], signs=[pc(98, "vince", 0)], sfx=[["wood_knock", "w1", .9], ["wood_knock", "w3", .9]])
beat("\"Enjoy the poster,\" he smiled.", CL, {"vince": [0, .8, 0]}, [F("vince", "evil"), F("vince", "grin", "w3"), D("vince", "look", "w3", turn=-10, nod=6)], [S(0, "vince", "medium", -10, "shoulder"), S("w3-0.05", "vince", "close", 6, amount=.6)], props=[PM])
beat("One minute left.", CL, {"me": [-3.6, -.4, -15], "maya": [-7.8, -1.4, -25]}, [F("me", "terror"), F("maya", "terror"), PO("maya", "hands_on_face", 0, "terror", pre=True)], [S(0, ["prop:clock", "me"], "medium", 0, kick=.05, amount=.12)],
     props=[pr("timer_1", 2.4, -1.0, 0, "clock")], sfx=[["wood_knock", 0, .9], ["wood_knock", .33, .9], ["wood_knock", .66, .9], ["wood_knock", 1.0, .9]])
FEET = [dict(name="feet", pos=[0, 1.0, -.4], size=[4.4, 2, 3.4])]
beat("My shoes turned to paper.", CL, {"me": [0, 1.0, -18]}, [F("me", "worried"), D("me", "wear", "w2", item="paper_shoe_l"), D("me", "wear", "w2+0.15", item="paper_shoe_r"), D("me", "look", 0, nod=26), D("me", "shock", "w4"), D("me", "look", "w4+0.3", nod=22), F("me", "scream", "w4")],
     [S(0, "prop:feet", "medium", 18, "chest", punch="w2"), S("w4-0.05", "me", "medium", 12, "chest")], frames=FEET, signs=[pc(1, "me", 0)], sfx=[["cloth", "w2", 1.0], ["ui_pop", "w2", .8], ["ui_pop", "w2+0.15", .8]])
beat("Then Maya's legs went flat.", CL, {"maya": [0, 1.0, 0]}, [F("maya", "worried"), D("maya", "wear", 0, item="paper_shoe_l", until="w3+0.05"), D("maya", "wear", 0, item="paper_shoe_r", until="w3+0.05"), D("maya", "flatten", "w3", part="legs"), D("maya", "turn", "w3+0.1", yaw=62), PO("maya", "both_arms_up", "w4", "scream"), F("maya", "scream", "w3")],
     [S(0, "maya", "medium", 6, punch="w4")], signs=[pc(1, "maya", 0)])
# ---- the eruption
beat("So Vince showed off.", CL, {"vince": [0, .6, 0]}, [PO("vince", "flex_r", .1, "smug"), PO("vince", "flex_l", "w2+0.1", "grin")], [S(0, "vince", "medium", -8, "ground", punch="w2")], props=[VOL], signs=[pc(98, "vince", 0)])
beat("He poured in the whole bottle.", CL, {"vince": [-1.5, -6.3, 0]}, [D("vince", "hold", 0, item="vinegar", face="evil"), D("vince", "pose", 0, pose={"rarm.swing": 122, "rarm.raise": 0}, keep=True, pre=True), F("vince", "joy", "w4")], [S(0, "prop:volcano", "medium", 16, "shoulder"), S("w4-0.05", "prop:volcano", "medium", 24, "shoulder", punch="w5")],
     props=[VOL, pr("pour_stream", 0, -3.5, 4.9, "pour", show=.15, scale=.5)], sfx=[["ui_drop", .2, .7], ["ui_drop", .6, .7], ["ui_drop", 1.0, .7]])
SHAKE = [["w1+%.2f" % (i * .08), .16 * (-1) ** i, -3.4, 2.5 * (-1) ** i, .05 * (i % 2), 1.6 * (-1) ** (i // 2)] for i in range(18)]
beat("The volcano shook.", CL, {"vince": [4.1, -.2, 20], "me": [-4.1, -.2, -20]}, [F("vince", "sus"), F("vince", "worried", "w2"), F("me", "shock"), PO("me", "cover", "w2", "terror")], [S(0, ["vince", "prop:volcano", "me"], "medium", 0), S("w2-0.05", "prop:volcano", "medium", 8, kick="w2")],
     props=[dict(HOT, path=[[0, 0, -3.4, 0, 0, 0]] + SHAKE)], sfx=[["metal_heavy", "w1", .8], ["wood_knock", "w1+0.2", .9], ["wood_knock", "w1+0.4", .9], ["metal_heavy", "w2", .9]])
beat("The lights went out.", CL, {"vince": [4.1, -.2, 15], "me": [-4.1, -.2, -15], "maya": [-8.4, -1.2, -25]}, [F("vince", "terror"), F("me", "terror"), F("maya", "terror"), D("me", "look", "w2", turn=25), D("vince", "look", "w2", turn=-25)], [S(0, ["vince", "prop:volcano", "me"], "medium", 0, "chest", amount=.3)],
     look="hall_night", props=[HOT], sfx=[["ui_toggle", 0, 1.0], ["metal_heavy", .05, .5]])
BL = lambda i, x, y, z, s=1.0: pr("lava_blob", 0, -3.4, 5, "blob%d" % i, scale=s, path=[[0, 0, -3.4, 0, 5, 0, .05], [.14, x * .4, -3.4 + y * .4, 80, 5 + z * .8, 60, s], [.36, x * .8, -3.4 + y * .8, 200, 5 + z, 160, s], [.86, x * 1.4, -3.4 + y * 1.35, 420, 1.0, 380, s]])
beat("Boom.", CL, {"vince": [4.8, -.6, 10], "me": [-4.8, -.6, -10]}, [F("vince", "scream"), F("me", "scream"), D("vince", "fall_back", .15), PO("me", "both_arms_up", .05, "scream")], [S(0, "prop:burst", "medium", 0, "chest", kick=.06, amount=.6)],
     frames=[dict(name="burst", pos=[0, -2.4, 0], size=[12, 4, 11])], props=[HOT, pr("lava_jet", 0, -3.4, 4.9, "lava", path=[[0, 0, -3.4, 0, 4.9, 0, .1], [.12, 0, -3.4, 10, 4.9, 0, 1.0], [.3, 0, -3.4, 25, 4.9, 0, 1.12], [.86, 0, -3.4, 50, 4.9, 0, .95]])] + [BL(i, *p) for i, p in enumerate([(5, 4, 3, 1), (-5, 4, 4, 1.2), (2, 5.4, 5, 1.3), (-2.4, 5.6, 2.6, .9), (7, 2, 4.4, .9), (-7, 1.6, 3.4, 1)])],
     sfx=[["punch", 0, 1.0], ["metal_heavy", .02, 1.0], ["whoosh", .05, 1.0], ["thud", .15, 1.0]], flash_at=0)
beat("Lava on the ceiling.", CL, {"me": [2.6, 2.0, 8], "maya": [-2.6, 2.0, -8]}, [F("me", "shock"), F("maya", "shock"), D("me", "look", 0, nod=-24), D("maya", "look", 0, nod=-24)], [S(0, ["prop:lava ceiling", "me", "maya"], "medium", 0, "ground", punch="w3")],
     props=[dict(HOT), pr("lava_ceiling", 0, -1.6, 9.2, "lava ceiling", path=[[0, 0, -1.6, 0, 9.2, -52], [3, 0, -1.6, 0, 9.2, -52]])] + [pr("lava_blob", x, 1.4, 8, "drip%d" % i, scale=.5, path=[[t, x, 1.0, 0, 8, 0], [t + .55, x, 1.0, 0, -1, 0]]) for i, (x, t) in enumerate([(0, .1), (4.6, .5), (-5, .8), (.6, 1.0)])], sfx=[["hit_soft", 0, 1.0], ["ui_drop", .6, .6]])
beat("Lava on the hamster.", CL, {}, [], [S(0, "prop:hamster", "medium", 0, "chest", punch="w3", amount=.4)], props=[pr("hamster_lava", 0, -1.5, 0, "hamster")], sfx=[["hit_soft", 0, 1.0], ["ui_question", "w3", .6]])
beat("Lava all over Mrs. Crump.", CL, {"crump": [0, .8, 0]}, LV("crump") + [D("crump", "wear", 0, item="lava_specs"), F("crump", "blank"), PO("crump", {"arms.raise": (38, 38)}, 0, "blank", pre=True)], [S(0, "crump", "medium", -10), S("w3-0.05", "crump", "close", 0, amount=.4)], props=[HOT] + [dict(m, name="puddle") for m in MESS], sfx=[["hit_soft", 0, 1.0], ["hit_soft", "w1", .8]])
beat("She wiped her glasses.", CL, {"crump": [0, .8, 0]}, LV("crump") + [D("crump", "wear", 0, item="lava_specs", until="w3"), F("crump", "furious"), PO("crump", {"rarm.swing": 146, "rarm.twist": 34, "head.nod": 6}, .02, "blank"), PO("crump", {"rarm.swing": 128, "rarm.twist": 10}, "w3", "furious"), PO("crump", "hips", "w3+0.4", "furious")], [S(0, "crump", "medium", 8, "shoulder", punch="w3+0.1")], props=[HOT] + MESS, sfx=[["cloth", "w1", 1.0], ["cloth", "w3", 1.0]])
# ---- who did this
beat("\"Who. Did. This?\"", CL, {"crump": [0, .8, 0]}, LV("crump") + [F("crump", "angry"), F("crump", "furious", "w1"), D("crump", "look", 0, turn=20), D("crump", "look", "w1", turn=-20), D("crump", "look", "w2", turn=0), PO("crump", "hips", 0, "angry", pre=True)],
     [S(0, "crump", "medium", 14, "ground"), S("w1-0.03", "crump", "medium", -10, "shoulder"), S("w2-0.03", "crump", "close", 0, kick="w2")], props=[HOT] + MESS, sfx=[["thud", 0, .8], ["thud", "w1", .9], ["thud", "w2", 1.0]])
TRIO = {"vince": [4.2, .6, 30], "me": [-.6, .4, -10], "maya": [-5.0, .4, -20]}
beat("Vince pointed right at us.", CL, TRIO, [D("vince", "point", "w1-0.05", xy=[-1.6, 3.2], face="furious"), F("me", "shock"), F("maya", "shock"), D("me", "shock", "w2"), F("maya", "terror", "w2")], [S(0, ["vince", "me"], "medium", 0, punch="w1"), S("w3", ["me", "maya"], "medium", 8)],
     props=[HOT] + MESS, signs=[pc(98, "vince", 0), pc(1, "me", 0), pc(1, "maya", 0)], sfx=[["whoosh", "w1-0.05", .8]])
beat("\"They did! They did all of it!\"", CL, {"vince": [0, .8, 0]}, [D("vince", "point", 0, xy=[-6, 8], face="scream"), F("vince", "furious", "w2"), PO("vince", "both_arms_up", "w4", "scream")], [S(0, "vince", "medium", 8, "shoulder"), S("w2-0.05", "vince", "medium", -14, "ground", punch="w4")], props=[HOT] + MESS, signs=[pc(98, "vince", 0)])
beat("Silence.", CL, {"vince": [4.2, .6, 10], "me": [-.6, .4, -5], "maya": [-5.0, .4, -10]}, [F("vince", "grin"), F("me", "blank"), F("maya", "blank"), D("me", "look", .35, turn=-20), D("maya", "look", .45, turn=20)], [S(0, ["vince", "me", "maya"], "medium", 0, amount=.4)], props=[HOT] + MESS, signs=[pc(98, "vince", 0), pc(1, "me", 0), pc(1, "maya", 0)])
seq = [(98, 0), (97, "w2"), (95, "w3"), (93, "w4"), (90, "w5"), (74, "w5+0.36"), (58, "w5+0.54"), (40, "w6"), (27, "w6+0.36"), (12, "w6+0.54"), (0, "w7")]
beat("Then his number started falling. Ninety. Forty. Zero.", CL, {"vince": [0, .8, 0]}, [F("vince", "grin"), F("vince", "sus", "w3"), D("vince", "look", "w4", nod=-18), F("vince", "worried", "w5"), F("vince", "terror", "w6"), PO("vince", "hands_on_head", "w6", "terror"), F("vince", "scream", "w7"), D("vince", "hop", "w7") if False else D("vince", "shock", "w7")],
     [S(0, "vince", "medium", 8, amount=.2), S("w5-0.04", "vince", "medium", -10, "ground"), S("w6-0.04", "vince", "medium", 14, "shoulder"), S("w7-0.04", "vince", "medium", 0, "chest", kick="w7")], props=[HOT] + MESS,
     signs=[pc(n, "vince", t, size=1.0, z=7.2, sfx="ui_drop" if n else "ui_error", pop=n in (90, 40, 0), **({"hide": seq[i + 1][1]} if i + 1 < len(seq) else {})) for i, (n, t) in enumerate(seq)], not_shown={"falling": "it is the number that falls, and it counts down on screen"})
for who, line, x in (("me", "I looked up. Fifty percent.", 8), ("maya", "Maya looked up. Fifty percent.", -8)):
    beat(line, CL, {who: [0, .8, 0]}, [F(who, "worried"), D(who, "look", "w1", nod=-22), F(who, "shock", "w3"), F(who, "joy", "w4"), PO(who, "both_arms_up", "w4", "joy"), D(who, "hop", "w4+0.1")], [S(0, who, "medium", x), S("w3-0.04", who, "medium", -x, "ground", punch="w3+0.1")], props=[HOT] + MESS,
         signs=[pc(1, who, 0, z=7.4, hide="w3"), pc(50, who, "w3", z=7.4, size=1.1, sfx="ding")], sfx=[["sparkle", "w3", 1.0]])
PV = pr("poster_vince", 0, -4.8, 0, "school poster")
beat("\"Wait,\" said Vince.", CL, {"vince": [0, 2.6, 0]}, [F("vince", "terror"), D("vince", "pose", .05, pose={"arms.swing": (88, 88), "arms.raise": (12, 12)}, keep=True, face="terror"), D("vince", "wear", .1, item="paper_shoe_l"), D("vince", "wear", .2, item="paper_shoe_r")], [S(0, "vince", "medium", 6, punch=.1)], props=[PV], signs=[pc(0, "vince", 0)], sfx=[["ui_scratch", 0, .9]])
beat("\"I did it! I did everything!\"", CL, {"vince": [0, 2.6, 0]}, [F("vince", "scream"), D("vince", "wear", 0, item="paper_shoe_l", until="w3"), D("vince", "wear", 0, item="paper_shoe_r", until="w3"), D("vince", "pose", 0, pose={"arms.swing": (90, 90), "arms.raise": (14, 14), "torso.pitch": 16, "head.nod": -8}, keep=True, pre=True), D("vince", "flatten", "w3", part="legs"), D("vince", "backwards", .2, dist=6.2, dur=1.9)],
     [S(0, "vince", "medium", 0, follow=True, amount=.1)], props=[PV], signs=[pc(0, "vince", 0)], sfx=[["whoosh", .2, .9], ["cloth", .8, .8], ["whoosh", 1.2, .9]])
beat("Ring.", CL, {"vince": [0, -3.75, 0]}, [D("vince", "flatten", .4, z=2.35, zdur=.1), D("vince", "zmove", 0, **{"from": 0, "to": 0, "dur": .01}), D("vince", "backwards", .34, dist=.6, dur=.08), F("vince", "scream"), PO("vince", STUCK, .4, "scream")],
     [S(0, "prop:bell", "medium", 0, amount=.4), S(.3, "prop:school poster", "medium", 0, kick=.42, amount=.2)], props=[PV, pr("school_bell", 6.9, -5.4, 3.4, "bell", path=[[i * .05, 6.9 + .08 * (-1) ** i, -5.4, 4 * (-1) ** i, 3.4, 0] for i in range(17)])], sfx=[["fire_alarm", 0, .45], ["thud", .42, 1.0]])
beat("Maya and I got an A plus.", CL, {"me": [3.6, 1.0, 10], "maya": [-3.6, 1.0, -10]}, [F("me", "joy"), F("maya", "joy"), PO("me", "both_arms_up", "w5", "joy"), PO("maya", "both_arms_up", "w5", "joy"), D("me", "hop", .1), D("maya", "hop", .2), D("me", "hop", "w5+0.1"), D("maya", "hop", "w5+0.15")],
     [S(0, ["me", "prop:grade", "maya"], "medium", 0, punch="w5")], props=[pr("a_plus", 0, -1.6, .6, "grade", path=[[0, 0, -1.6, 0, 12, 0], ["w4", 0, -1.6, 0, 12, 0], ["w5", 0, -1.6, 0, .3, 0], ["w5+0.1", 0, -1.6, 0, .9, 5], ["w5+0.2", 0, -1.6, 0, .6, 0]])], sfx=[["sparkle", "w5", 1.0], ["thud", "w5", .8]])
END = dict(vince=[0, -4.35, 0])
beat("And Vince looks great on the poster.", CL, dict(END, me=[5.9, 1.0, 25], maya=[-5.9, 1.0, -25]), [flat("vince", 2.35), PO("vince", STUCK, 0, "furious", pre=True), F("me", "happy"), F("maya", "happy"), D("me", "look", .3, turn=25), D("maya", "look", .3, turn=-25), PO("me", "hips", .1, "happy"), F("vince", "sob", "w3")],
     [S(0, ["me", "prop:school poster", "maya"], "medium", 0, amount=.15), S("w3", "vince", "medium", 8, punch="w3+0.1")], props=[PV])
beat("I even picked his font.", CL, dict(END, me=[5.7, .8, 25]), [flat("vince", 2.35), PO("vince", STUCK, 0, "sob", pre=True), F("me", "smug"), D("me", "point", .15, xy=[1.0, -1.5], face="smug"), F("me", "wink", "w4")],
     [S(0, "prop:label", "medium", 0, "chest", amount=.2), S("w2+0.1", ["me", "prop:school poster"], "medium", 0, punch="w4")], frames=[dict(name="label", pos=[0, -4.6, .9], size=[5.6, .4, 3.4])], props=[PV], sfx=[["ding", "w4", .8]])

cast = dict(me="finn", maya="sunny", vince="vince", crump="mrs_crump", kid="blaze", hz="hazel", os="oscar", lu="luna", co="cody", da="dash", cz="toby", mayor="mayor_plum", wk="hank_rain", ro="rocco")
p = os.path.join(R, "bounce", "clips", "group_project")
want = open(os.path.join(p, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
json.dump(dict(title="The Group Project", cast=cast, beats=B), open(os.path.join(p, "plan.json"), "w"), indent=1)
json.dump(dict(title="The Group Project", cast=cast, beats=B), open(os.path.join(R, "scripts", "group_project_plan.json"), "w"), indent=1)
print(len(B), "beats")
