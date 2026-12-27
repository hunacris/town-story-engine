"""Scene plan for "I AGREE" (Finn and the goat wedding) -> bounce/clips/terms_goat/plan.json"""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = []
def D(who, do, at=0, **k): return dict(who=who, do=do, at=at, **k)
def F(who, face, at=0): return D(who, "face", at, face=face)
def PO(who, pose, at=0.05, face=None, keep=True): return D(who, "pose", at, pose=pose, keep=keep, **({"face": face} if face else {}))
def S(at, on, size="medium", az=0, height="chest", **k): return dict(at=at, on=on, size=size, height=height, az=az, world_az=True, **k)
def pr(prop, x=0, y=0, z=0, name=None, yaw=0, **k): return dict(prop=prop, name=name or prop, pos=[x, y, z], yaw=yaw, **k)
def ph(which, x=0, y=0, z=.2, name="page", yaw=0, **k): return pr("terms_" + which, x, y, z, name, yaw, **k)
def sign(text, show=0, over=None, pos=None, color="#facc15", sfx="ding", **k):
    d = dict(text=text, show=show, color=color, sfx=sfx, **k)
    if over: d["over"] = over
    if pos: d["pos"] = pos
    return d
def goat(id, x, y, yaw=0, opts="bow", **k): return dict(id=id, at=[x, y, yaw], style="goat" + (":" + opts if opts else ""), **k)
def fr(name, x, y, z, w, h, d=1.5): return dict(name=name, pos=[x, y, z], size=[w, d, h])
def beat(text, set_, place, do, shots, life=(0, 0), **k):
    do = [y for d in do for y in ([d] + ([dict(who=d["who"], do="face", at=d["at"], face=d["face"])] if d["do"] == "hold" and d.get("face") else []))]
    B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))
RED, GR = "#ef4444", "#22c55e"
PH = {"rarm.swing": 95, "rarm.raise": -10, "head.nod": 12}
hold = lambda w, at=0, **k: D(w, "hold", at, item="phone", **k)
W = "wedding"
BRIDE = lambda x=1.7, y=-5, yaw=20, **k: goat("bride", x, y, yaw, "bride", **k)
GER = lambda x=-1.7, y=-5, yaw=-20, **k: goat("ger", x, y, yaw, "bow", **k)

# ---- the rule: tap I AGREE, and it happens to you
beat("In this town, whatever's in the Terms and Conditions happens to you.", "park", {"toby": [-4.6, 1.8, 0], "poppy": [0, 1.4, 0], "cody": [4.2, 1.4, 0]},
     [hold("toby"), D("toby", "launch", .05), hold("poppy"), F("poppy", "shock"), D("poppy", "look", .3, turn=30, nod=-18), D("poppy", "turkey", "w6", id="tk"),
      hold("cody"), F("cody", "shock"), D("cody", "look", .3, turn=35, nod=-18), D("cody", "shock", "w6"), D("cody", "turkey", "w9", id="pg")],
     [S(0, "toby", "medium", -10, "ground", kick=.06, amount=.35), S(.55, "poppy", "medium", 8, "ground"), S("w3", ["poppy", "cody", "prop:terms"], "medium", 0, punch="w6"), S("w9-0.25", "cody", "medium", 10, punch="w9")],
     turkeys=[dict(id="tk", pecks=["w8"]), dict(id="pg", style="pigeon", scale=.9)], props=[ph("agree", 0, -4.5, 0, "terms", scale=1.35)],
     sfx=[["ui_toggle", 0, 1], ["ui_toggle", "w6-0.05", 1], ["ui_toggle", "w9-0.05", 1]])
beat("For real.", "park", {}, [], [S(0, "prop:tk", "medium", 0, punch="w1")],
     turkeys=[dict(id="tk", at=[0, 1, 10], pecks=["w1"])], frames=[fr("tk", 0, 1, 0, 3.6, 4.4)])
beat("And nobody reads them.", "school_front", {"luna": [-3.4, .6, 10], "dash": [0, 1.2, 0], "hazel": [3.4, .6, -10]},
     [x for w, t in (("luna", "w0+0.1"), ("dash", "w1"), ("hazel", "w2")) for x in (hold(w), F(w, "blank"), D(w, "pose", t, pose=PH, keep=True), D(w, "nod", t))],
     [S(0, ["luna", "dash", "hazel"], "medium", 0), S("w2", "dash", "close", 10, punch="w2")],
     signs=[sign("I AGREE", "w0+0.1", over="luna", size=.5, color=GR, sfx="ui_toggle", z=6.6), sign("I AGREE", "w1", over="dash", size=.5, color=GR, sfx="ui_toggle", z=7.8), sign("I AGREE", "w2", over="hazel", size=.5, color=GR, sfx="ui_toggle", z=6.6)], life=(2, 0))
beat("The mayor got a free flashlight app.", "park", {"mayor": [2.7, 0, 10]}, [hold("mayor"), F("mayor", "joy"), D("mayor", "hop", "w3"), PO("mayor", "ta-da", "w4", "grin")],
     [S(0, "mayor", "medium", 8), S("w2+0.1", ["mayor", "prop:app"], "medium", 0, punch="w4")], props=[ph("light", -2.6, -1, .2, "app")], life=(2, 1))
beat("Now he's the flashlight.", "playground", {"mayor": [-1.0, 0, -32], "nana": [3.6, -1.2, 20]},
     [D("mayor", "wear", 0, item="flash_head"), D("mayor", "wear", 0, item="flash_body"), PO("mayor", "both_arms_up", .05, "scream"), D("mayor", "look", "w2", turn=-8), D("mayor", "look", "w3", turn=-18), F("nana", "happy"), PO("nana", "ta-da", .3, "joy")],
     [S(0, "mayor", "medium", 0, punch=.1), S("w2", ["mayor", "nana"], "medium", 0)], sfx=[["ui_toggle", .05, 1.0]])
beat("My teacher downloaded a font.", "classroom", {"teach": [2.7, -1, 10]}, [hold("teach"), F("teach", "happy"), D("teach", "nod", "w2"), PO("teach", "ta-da", "w4", "joy")],
     [S(0, "teach", "medium", 8), S("w2", ["teach", "prop:font"], "medium", 0, punch="w4")], props=[ph("font", -2.6, -2, .2, "font")])
beat("Now she has to hop.", "classroom", {"teach": [-1.8, 3.2, 0], "hazel": [-6, -1.5, -40], "oscar": [6, -1.5, 40]},
     [F("teach", "shock"), D("teach", "jump", .1, dx=2.2, height=2.4), D("teach", "jump", "w4-0.1", dx=2.2, height=3.2), D("hazel", "sit", 0, on="chair1", pre=True), D("oscar", "sit", 0, on="chair2", pre=True), F("hazel", "shock"), F("oscar", "sus")],
     [S(0, {"x": .4, "y": 3.2}, "wide", 0)], sfx=[["boing", .15, .9], ["boing", "w4", 1.0]])
beat("Everywhere.", "cafeteria", {"teach": [-2.6, .8, 0]}, [F("teach", "worried"), D("teach", "jump", .02, dx=2.4, height=2.6), D("teach", "jump", .5, dx=2.4, height=2.6)], [S(0, {"x": 0, "y": .8}, "medium", 0)], life=(2, 1), sfx=[["boing", .05, .9], ["boing", .52, .9]])
beat("Until 2050.", "school_front", {"teach": [0, 1, 0]}, [F("teach", "dizzy"), D("teach", "jump", .02, height=2.2), D("teach", "jump", .5, height=2.2)], [S(0, "teach", "medium", 0, "chest", amount=-.2)], life=(3, 1),
     signs=[sign("2050", "w1", pos=[0, -2, 9.6], color=RED, size=1.0)], sfx=[["boing", .05, .9], ["boing", .52, .9]])
# ---- Finn
beat("I'm Finn.", "bedroom", {"finn": [0, .5, 0]}, [D("finn", "wave", .02, face="happy")], [S(0, "finn", "medium", 8)], signs=[sign("FINN", "w1", over="finn", z=6.6, color="#f97316")])
beat('I clicked "I agree" in zero point two seconds.', "bedroom", {"finn": [2.6, .5, 10]}, [hold("finn"), F("finn", "smug"), PO("finn", PH, "w2-0.1", "smug"), PO("finn", "flex_r", "w7", "grin")],
     [S(0, "finn", "medium", 6), S("w2-0.05", ["finn", "prop:terms"], "medium", 0, punch="w3"), S("w6", "finn", "close", -6)],
     props=[ph("agree", -2.6, -1, .2, "terms", hide="w3"), ph("agreed", -2.6, -1, .2, "terms done", show="w3")], signs=[sign("0.2 SEC", "w5", over="finn", z=6.5, color=GR, size=.6)], sfx=[["ui_toggle", "w3", 1.0]], not_shown={"point": "it is the number 0.2, shown on a sign"})
beat("It was a calculator.", "bedroom", {"finn": [2.6, .5, 10]}, [PO("finn", "shrug", "w1", "neutral")], [S(0, ["finn", "prop:calculator"], "medium", 0, amount=.3)], props=[ph("calc", -2.6, -1, .2, "calculator")])
beat("Then my phone buzzed.", "bedroom", {"finn": [0, .5, 0]}, [hold("finn"), F("finn", "happy"), PO("finn", PH, "w2", "sus"), D("finn", "hop", "w3")], [S(0, "finn", "medium", -12), S("w2+0.1", "finn", "close", 8, punch="w3")], sfx=[["ui_glitch", "w3", .8], ["ui_glitch", "w3+0.2", .8]])
beat('"Page forty-seven. Congratulations.', "bedroom", {"finn": [2.6, .5, 10]}, [hold("finn"), F("finn", "sus"), D("finn", "look", "w1", turn=25), PO("finn", "ta-da", "w2", "joy")],
     [S(0, "prop:page", "medium", 0, amount=.3), S("w2-0.05", "finn", "medium", 5, punch="w2")], props=[ph("p47", -2.6, -1)], sfx=[["ding", "w2", .9], ["sparkle", "w2", .8]])
beat('You now own half a goat."', "bedroom", {"finn": [2.6, .5, 10]}, [hold("finn"), F("finn", "joy"), D("finn", "look", .1, turn=25), D("finn", "shock", "w5")], [S(0, "prop:goat page", "medium", 0, amount=.4), S("w4+0.1", "finn", "close", 5, punch="w5")], props=[ph("p47", -2.6, -1, name="goat page")])
beat("He was already on my bed.", "bedroom", {"finn": [-2.2, 1.2, 40]}, [F("finn", "worried"), D("finn", "look", .1, turn=15), D("finn", "shock", "w3")],
     [S(0, "finn", "medium", -20), S("w3-0.1", ["finn", "prop:g"], "medium", 0, "high", punch="w5")], turkeys=[goat("ger", -8.2, -3.4, -15, z=2.6)], frames=[fr("g", -8.2, -3.4, 2.6, 3.4, 5)])
beat("His name was Gerald.", "bedroom", {}, [], [S(0, "prop:g", "medium", 0, "chest", amount=.25)], turkeys=[goat("ger", -8.2, -3.4, 0, z=2.6, pecks=["w3"])], frames=[fr("g", -8.2, -3.4, 2.6, 4.4, 7)], signs=[sign("GERALD", "w3", pos=[-8.2, -3.6, 9.3], size=.6)])
beat("He was wearing a bow tie.", "bedroom", {}, [], [S(0, "prop:tie", "medium", 0, move="push", amount=.5)], turkeys=[goat("ger", -8.2, -3.4, 0, z=2.6)], frames=[fr("tie", -8.2, -1.6, 4.0, 2.6, 4.0)], sfx=[["sparkle", "w4", .9]])
beat('"Page forty-eight. Gerald gets married today at six.', W, {}, [], [S(0, "prop:page", "medium", 0, amount=.3), S("w3-0.05", "prop:pair", "medium", 0, punch="w4")],
     turkeys=[GER(), BRIDE()], props=[ph("p48", 0, 4, 0, hide="w3-0.05")], frames=[fr("pair", 0, -5, 0, 6.6, 7)], life=(0, 4), sfx=[["ding", "w4", .8]])
beat("If he's late, you become a goat.", "bedroom", {"finn": [2.6, .5, 10]}, [hold("finn"), F("finn", "worried"), D("finn", "look", .1, turn=25), PO("finn", "hands_on_head", "w5", "terror")],
     [S(0, ["finn", "prop:goat page"], "medium", 0), S("w3", "prop:goat page", "medium", 0), S("w5", "finn", "close", 5, punch="w6")], props=[ph("late", -2.6, -1, name="goat page")])
beat('Forever."', "driveway", {}, [], [S(0, "prop:g", "medium", 0, amount=.35)], turkeys=[goat("fg", 0, 1, 12, "finn:terror")], frames=[fr("g", 0, 1, 0, 3.8, 5.2)], sfx=[["thud", .05, .8]])
beat("It was five", "bedroom", {}, [], [S(0, "prop:clock", "medium", 0, amount=.35)], props=[pr("clock_550", 0, .5, 0, "clock")], sfx=[["ui_error", 0, .8], ["ui_error", .3, .8]])
beat("fifty.", "bedroom", {"finn": [0, 1, 0]}, [F("finn", "terror"), PO("finn", "hands_on_head", .03, "scream")], [S(0, "finn", "close", 0, punch=.05)], sfx=[["ui_error", .1, .8]])
beat("Oh, and there's a second rule.", "bedroom", {"finn": [0, .5, 0]}, [F("finn", "sus"), D("finn", "look", 0, turn=20), D("finn", "look", "w3-0.1", turn=0), D("finn", "wave", "w4", face="sus")], [S(0, "finn", "close", 12), S("w3", "finn", "medium", -6, punch="w5")], signs=[sign("RULE #2", "w4", over="finn", z=6.6, color=RED)])
beat("You can add your own page.", "bedroom", {"finn": [2.6, .5, 10]}, [hold("finn"), F("finn", "smug"), D("finn", "nod", "w2")], [S(0, ["finn", "prop:page"], "medium", 0), S("w2+0.1", "prop:page", "medium", 0, punch="w5")], props=[ph("add", -2.6, -1)], sfx=[["ui_pop", "w2", .9]])
beat("Nobody checks.", "map_room", {"boss": [0, -6.4, 0]}, [D("boss", "sit", 0, on="chair", pre=True), F("boss", "sleep"), D("boss", "look", .2, turn=6, nod=6)], [S(0, "boss", "medium", 0, "chest")], props=[dict(prop="map_stack", on="desk", x=-2.8, name="paper")])
beat("Because nobody reads.", "cafeteria", {"jade": [-3.4, .6, 10], "blaze": [0, 1.2, 0], "oscar": [3.4, .6, -10]},
     [x for w, t in (("jade", .1), ("blaze", "w1"), ("oscar", "w2")) for x in (hold(w), F(w, "blank"), D(w, "pose", t, pose=PH, keep=True), D(w, "nod", t))], [S(0, ["jade", "blaze", "oscar"], "medium", 0, amount=.3)],
     signs=[sign("I AGREE", .1, over="jade", size=.5, color=GR, sfx="ui_toggle", z=6.6), sign("I AGREE", "w1", over="blaze", size=.5, color=GR, sfx="ui_toggle", z=7.8), sign("I AGREE", "w2", over="oscar", size=.5, color=GR, sfx="ui_toggle", z=6.6)], life=(2, 1))
# ---- the run
beat("So I grabbed Gerald and ran.", "driveway", {"finn": [-13, 1, -90]}, [D("finn", "run", 0, to=[30, 1], stop=False), D("finn", "overhead", 0), F("finn", "scream")], [S(0, "finn", "wide", -48, follow=True, punch="w2"), S("w4", "finn", "wide", -62, "ground", follow=True)],
     turkeys=[dict(id="ger", at="finn", trail="finn", z=5.3, style="goat:bow:terror", scale=.85)], life=(1, 0), sfx=[["whoosh", "w2", .8]], not_shown={"grabbed": "he carries Gerald over his head"})
beat("But guess who owned the other half?", "driveway", {"finn": [2.7, .5, 10]}, [F("finn", "sus"), D("finn", "look", .1, turn=25), PO("finn", "think", "w2", "sus"), PO("finn", "shrug", "w6", "worried")], [S(0, "finn", "medium", 5), S("w2", ["finn", "prop:page"], "medium", 0), S("w4+0.1", "prop:page", "medium", 0, punch="w6")], props=[ph("own", -2.6, -1)])
beat("Vince.", W, {"vince": [0, 2, 0]}, [F("vince", "evil"), PO("vince", "arms_crossed", .03, "evil")], [S(0, "vince", "medium", 0, "chest", amount=.4, punch=.08, punch_amount=.25)], turkeys=[BRIDE(4.5, -5)], sfx=[["thud", .03, 1.0], ["metal_heavy", .05, .4]])
beat("He was standing right in front of the wedding.", W, {"vince": [0, 1.5, 0]}, [PO("vince", "hips", 0, "smug"), D("vince", "look", "w5", turn=20)], [S(0, "vince", "medium", -8), S("w3-0.1", ["vince", "prop:arch"], "medium", 0)],
     turkeys=[BRIDE(3.0, -4.6, 20)], frames=[fr("arch", 0, -7.5, 0, 9, 11)], life=(0, 6), not_shown={"wedding": "the whole set is the wedding: arch, aisle, bride and guests"})
beat('"Nobody\'s getting married.', W, {"vince": [-1.4, 1.5, -5]}, [PO("vince", "arms_crossed", .05, "angry"), D("vince", "look", "w1", turn=-15)], [S(0, ["vince", "prop:b"], "medium", 0, punch="w2")], turkeys=[goat("bride", 2.4, -1.6, 15, "bride:terror")], frames=[fr("b", 2.4, -1.6, 0, 3, 5)], life=(0, 3))
beat('I want the whole goat."', W, {"vince": [-3.4, 0, -30], "finn": [5.0, -.6, 25]}, [F("vince", "evil"), D("vince", "point", .1, xy=[1.4, .4], face="evil"), F("finn", "angry"), D("finn", "shock", "w3")], [S(0, ["vince", "prop:g", "finn"], "medium", 0, punch="w4")], turkeys=[goat("ger", 1.4, .2, 8, "bow:terror")], frames=[fr("g", 1.4, .2, 0, 3, 5)], life=(0, 3))
beat("Five fifty-eight.", W, {}, [], [S(0, "prop:clock", "medium", 0, amount=.4)], props=[pr("clock_558", 0, 1, 0, "clock")], sfx=[["ui_error", .02, .9], ["ui_error", "w1", .9]])
beat("My ears went floppy.", W, {"finn": [0, 1.5, 0]}, [F("finn", "worried"), D("finn", "wear", "w1", item="goat_ears"), D("finn", "hop", "w1+0.05"), F("finn", "shock", "w1+0.12"), PO("finn", "shrug", "w3+0.1", "scream")], [S(0, "finn", "close", 6, punch="w1"), S("w3", "finn", "medium", -8)], sfx=[["ui_pop", "w1", 1.0], ["boing", "w3", .8]], life=(0, 3))
beat("Five fifty-nine.", W, {}, [], [S(0, "prop:clock", "medium", 0, amount=.4)], props=[pr("clock_559", 0, 1, 0, "clock")], sfx=[["ui_error", .02, 1.0], ["ui_error", "w1", 1.0]])
beat("I grew a tail.", W, {"finn": [0, 1.5, 58]}, [D("finn", "wear", 0, item="goat_ears"), F("finn", "worried"), D("finn", "wear", "w1", item="goat_tail"), D("finn", "hop", "w1"), D("finn", "look", 0, turn=-30), F("finn", "scream", "w3")], [S(0, "finn", "medium", 0, punch="w1+0.1")], sfx=[["ui_pop", "w1", 1.0], ["boing", "w1", .8]], life=(0, 3))
# ---- the plan
beat("That's when I realized.", W, {"finn": [0, 1.5, 0]}, [D("finn", "wear", 0, item="goat_ears"), F("finn", "sus"), D("finn", "look", 0, turn=22), D("finn", "look", "w3", turn=0, nod=-8), F("finn", "shock", "w3")], [S(0, "finn", "medium", 10), S("w3-0.05", "finn", "close", 0, punch="w3")], signs=[sign("!", "w3", over="finn", z=6.9)])
beat("Vince clicks everything.", "bedroom", {"vince": [0, .5, 0]}, [hold("vince"), F("vince", "grin"), D("vince", "pose", 0, pose=PH, pre=True, keep=True)] + [D("vince", "nod", t) for t in ("w0+0.1", "w1", "w2")], [S(0, "vince", "medium", 0, amount=.35)],
     signs=[sign("I AGREE", "w0+0.1", pos=[-1.9, -.5, 6.5], size=.3, color=GR, sfx="ui_toggle"), sign("YES", "w1", pos=[2.0, -.5, 5.9], size=.4, color=GR, sfx="ui_toggle"), sign("ACCEPT", "w1+0.3", pos=[-2.1, -.5, 5.2], size=.3, color=GR, sfx="ui_toggle"), sign("OK", "w2", pos=[2.2, -.5, 4.5], size=.45, color=GR, sfx="ui_toggle"), sign("SURE", "w2+0.3", over="vince", size=.6, color=GR, sfx="ui_toggle", z=7.4)])
beat("So I typed one more page,", W, {"finn": [2.6, .5, 10]}, [D("finn", "wear", 0, item="goat_ears"), hold("finn"), F("finn", "smug"), D("finn", "pose", 0, pose=PH, pre=True, keep=True), D("finn", "nod", "w2"), D("finn", "nod", "w3")], [S(0, "finn", "close", 5), S("w3-0.1", ["finn", "prop:page"], "medium", 0)], props=[ph("add", -2.6, -1)], sfx=[["ui_toggle", "w2", .9], ["ui_toggle", "w2+0.15", .9], ["ui_toggle", "w2+0.3", .9], ["ui_toggle", "w3", .9]])
beat("and held up my phone.", W, {"finn": [-2.4, 1, -35], "vince": [2.6, 1, 35]}, [D("finn", "wear", 0, item="goat_ears"), hold("finn"), PO("finn", {"rarm.swing": 105, "rarm.raise": -8}, "w1", "smug"), F("vince", "sus")], [S(0, ["finn", "vince"], "medium", 0, punch="w2")], life=(0, 3))
beat('"Fine. Just click agree."', W, {"finn": [0, 1.5, -12]}, [D("finn", "wear", 0, item="goat_ears"), hold("finn"), PO("finn", {"rarm.swing": 100, "rarm.raise": 14}, 0, "neutral"), F("finn", "wink", "w3")], [S(0, "finn", "medium", 0, amount=.35, punch="w3")], life=(0, 3), sfx=[["ding", "w3", .5]])
beat("He didn't even look.", W, {"vince": [2.4, 1, 15], "finn": [-2.6, 1, -30]}, [D("finn", "wear", 0, item="goat_ears"), hold("finn"), D("finn", "pose", 0, pose={"rarm.swing": 95, "rarm.raise": -8}, pre=True, keep=True, face="smug"), F("vince", "smug"), D("vince", "look", .05, turn=-40), PO("vince", {"rarm.swing": 92, "rarm.raise": -20}, "w2", "smug")], [S(0, ["finn", "vince"], "medium", 0), S("w2", "vince", "close", 0, punch="w3")], life=(0, 3))
beat("Click.", W, {}, [], [S(0, "prop:terms", "medium", 0, punch=.12, punch_amount=.25)], props=[ph("agree", 0, 1, .2, "terms", hide=.12), ph("agreed", 0, 1, .2, "terms done", show=.12)], sfx=[["ui_toggle", .12, 1.0], ["thud", .12, .6]])
beat('"Page forty-nine. Vince is the goat now."', W, {"vince": [2.6, .5, 10]}, [F("vince", "smug"), D("vince", "look", "w2", turn=25), D("vince", "shock", "w5"), PO("vince", "hands_on_head", "w6", "terror")], [S(0, "prop:goat page", "medium", 0, amount=.35), S("w3", ["vince", "prop:goat page"], "medium", 0), S("w5-0.05", "vince", "close", 5, punch="w5")], props=[ph("p49", -2.6, -1, name="goat page")])
beat("Poof.", W, {"vince": [0, 1.5, 0]}, [F("vince", "scream"), D("vince", "turkey", .12, id="vg")], [S(0, "vince", "medium", 0, kick=.12)], turkeys=[dict(id="vg", style="goat:vince:terror")], sfx=[["ui_pop", .12, 1.0]])
beat('"Baa."', W, {}, [], [S(0, "prop:g", "medium", 0, "ground", amount=.45)], turkeys=[goat("vg", 0, 1.5, 0, "vince", pecks=[.05])], frames=[fr("g", 0, 1.5, 1.6, 3.0, 3.8)], life=(0, 3))
beat("Gerald made it with one second left.", W, {}, [], [S(0, "prop:run", "wide", 0, punch=.1), S("w4-0.05", "prop:clock", "medium", 0), S("w5+0.25", "prop:pair", "medium", 0)],
     turkeys=[goat("ger", -7.5, 1.0, -120, walk=[[0, -1.7, -4.6]], speed=8.5), BRIDE()], frames=[fr("run", -2.5, -3, 0, 9, 6), fr("pair", 0, -5, 0, 6.4, 7)], props=[pr("clock_last", 0, 6.5, 0, "clock", show="w4-0.05", hide="w5+0.25")], life=(0, 4), sfx=[["ui_error", "w4", .9], ["sparkle", "w5+0.3", 1.0], ["ding", "w5+0.3", .9]])
beat("My mom cried.", W, {"mom": [0, 1.5, 0]}, [F("mom", "teary"), PO("mom", "hands_on_face", "w1", "cry")], [S(0, "mom", "medium", 8, amount=.3)], life=(0, 4))
beat("Vince was the flower girl.", W, {}, [], [S(0, "prop:g", "medium", 14, amount=.3), S("w3", "prop:g2", "medium", -8)], turkeys=[goat("vg", 0, -1.8, 0, "vince:flowers:sad", walk=[[0, 0, 2.6]], speed=2.8)], frames=[fr("g", 0, 0, 0, 3.6, 5.4), fr("g2", 0, 1.9, .8, 3.0, 4.4)], props=[pr("petals", 0, -2, .1, "flower petals")], life=(0, 6), sfx=[["sparkle", "w3", .7]])
# ---- the update
beat("Then my phone buzzed.", W, {"finn": [0, 1.5, 0]}, [hold("finn", "w2-0.2"), PO("finn", "ta-da", 0, "joy"), PO("finn", PH, "w2-0.2", "sus"), D("finn", "hop", "w3"), F("finn", "worried", "w3")], [S(0, "finn", "medium", -10), S("w2", "finn", "close", 6, punch="w3")], turkeys=[GER(-3.4), BRIDE(3.4)], life=(0, 4), sfx=[["ui_glitch", "w3", .8], ["ui_glitch", "w3+0.2", .8]])
beat('"We\'ve updated our terms."', W, {"finn": [2.6, .5, 10]}, [hold("finn"), F("finn", "worried"), PO("finn", "hands_on_head", "w3", "terror")], [S(0, "prop:terms", "medium", 0, amount=.3), S("w2+0.1", ["finn", "prop:terms"], "medium", 0, punch="w3")], props=[ph("new", -2.6, -1, name="terms")], life=(0, 2))
beat("This time, I read every single word.", "bedroom", {"finn": [2.4, .5, 25]}, [F("finn", "sus"), D("finn", "look", .1, turn=15, nod=-12), D("finn", "look", "w3", turn=18, nod=0), D("finn", "look", "w5-0.05", turn=0, nod=2), F("finn", "dizzy", "w5")], [S(0, "finn", "medium", 0), S("w2", ["finn", "prop:page"], "medium", 0), S("w5", "finn", "close", 5, punch="w5")], props=[ph("wall", -2.6, -1)])
beat("It took me nine days.", "bedroom", {"finn": [2.4, .5, 15]}, [D("finn", "wear", 0, item="long_beard"), F("finn", "dizzy"), D("finn", "look", "w2", turn=15, nod=10), PO("finn", "both_arms_up", "w3", "joy")], [S(0, ["finn", "prop:page"], "medium", 0, amount=.3)],
     props=[ph("wall", -2.6, -1), pr("pizza_box", 4.9, 1.4), pr("pizza_box", 5.0, 1.3, .5, "pizza box 2", yaw=20), pr("pizza_box", 4.8, 1.5, 1.0, "pizza box 3", yaw=-15)], signs=[sign("DAY 9", "w3", over="finn", z=6.6, color=RED)])
beat('The last page said, "You had eight."', "bedroom", {"finn": [2.4, .5, 10]}, [D("finn", "wear", 0, item="long_beard"), F("finn", "happy"), D("finn", "look", .1, turn=20), F("finn", "terror", "w5"), D("finn", "shock", "w6")], [S(0, "finn", "medium", 5), S("w2", "prop:page", "medium", 0, punch="w6-0.3"), S("w6", "finn", "close", 5, punch="w6")], props=[ph("last", -2.6, -1)])
beat("Baa.", "bedroom", {"finn": [0, .8, 0]}, [D("finn", "wear", 0, item="long_beard"), F("finn", "terror"), D("finn", "turkey", .06, id="fg")], [S(0, "prop:g", "medium", 0, amount=.3, punch=.08)], turkeys=[dict(id="fg", style="goat:finn:terror")], frames=[fr("g", 0, .8, 0, 3.6, 5)], sfx=[["ui_pop", .06, 1.0]])

cast = dict(finn="finn", mom="elena", vince="vince", mayor="mayor_plum", nana="nana_bea", teach="joy", boss="principal_stone", **{n: n for n in "toby poppy cody luna dash hazel jade blaze oscar".split()})
p = os.path.join(R, "bounce", "clips", "terms_goat")
want = open(os.path.join(R, "scripts", "terms_goat.txt")).read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
json.dump(dict(title="I AGREE", cast=cast, beats=B), open(os.path.join(p, "plan.json"), "w"), indent=1)
t = os.path.join(p, "timings.json"); j = json.load(open(t)); j["duration"] = 90.9; json.dump(j, open(t, "w"))   # hold the last goat a moment
print(len(B), "beats")
