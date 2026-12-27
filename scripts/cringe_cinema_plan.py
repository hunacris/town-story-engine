"""Writes the scene plan for "Finn: The Dance" -> bounce/clips/cringe_cinema/plan.json"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, "bounce", "core"))
import propinfo
B = []
def D(who, do, at=0, **k): return dict(who=who, do=do, at=at, **k)
def F(who, face, at=0): return D(who, "face", at, face=face)
def PO(who, pose, at=0.05, face=None, **k): return D(who, "pose", at, pose=pose, keep=True, **({"face": face} if face else {}), **k)
def S(at, on, size="medium", az=0, height="chest", **k):
    if isinstance(on, (list, dict)) or (isinstance(on, str) and on.startswith("prop:")): k.setdefault("world_az", True)
    return dict(at=at, on=on, size=size, height=height, az=az, **k)
def pr(prop, x=0, y=0, z=0, name=None, yaw=0, **k): return dict(prop=prop, name=name or prop, pos=[x, y, z], yaw=yaw, **k)
def sign(text, show=0, over=None, pos=None, color="#facc15", sfx="ding", **k):
    d = dict(text=text, show=show, color=color, sfx=sfx, **k)
    if over: d["over"] = over
    if pos: d["pos"] = pos
    return d
def beat(text, set_, place, do, shots, life=(0, 0), **k):
    do = [y for d in do for y in ([d] + ([dict(who=d["who"], do="face", at=d["at"], face=d["face"])] if d["do"] == "hold" and d.get("face") else []))]
    if set_ == BR: k.setdefault("look", {"tidy": True})
    B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))
RED, GR = "#ef4444", "#22c55e"
CI, CS, LB, BR, CL = "cinema", "cinema_stage", "cinema_lobby", "bedroom", "classroom"
def at_(seat):
    x, y, yaw, h = propinfo.SEATS["cinema"][seat]; return [x, y, yaw]
sit = lambda who, seat: D(who, "sit", on=seat, pre=True)
screen = lambda n, **k: pr("movie_" + n, 0, -8.6, 4.2, "screen", **k)
cape = lambda who="me", at=0: D(who, "wear", at, item="cape")
def au(n, *faces, **k): return dict(n=n, faces=list(faces), skip=k.pop("skip", ["r0s4"]), **k)
poster = pr("poster_dance", 0, -7.6, 1.2, "poster")
ME, MOM, JA = "r1s4", "r1s5", "r0s3"

# ---- hook
beat("In this town, your most embarrassing memory", BR, {"me": [-3.4, 1, -75]},
     [D("me", "worm", 0, to=[2.6, 2.6], dur=2.3, pre=True), F("me", "joy"), cape()],
     [S(0, "me", "wide", 58, follow=True, punch=.08), S("w4-0.05", "me", "medium", 28, follow=True)], sfx=[["whoosh", 0, .9], ["boing", .3, .6], ["sparkle", .05, .6]])
beat("becomes a movie.", CS, {"me": [0, -1.5, 0]}, [F("me", "terror"), PO("me", "hands_on_head", .02, "terror"), D("me", "hop", .1)], [S(0, ["me", "prop:screen"], "medium", 0, "ground", kick="w2")],
     props=[screen("worm")], sfx=[["thud", 0, .9]])
beat("And you have to watch it.", CI, {"me": at_(ME)}, [sit("me", ME), F("me", "terror"), D("me", "look", "w1", turn=22), PO("me", "hands_on_face", "w4", "pain")],
     [S(0, "me", "wide", 0, "shoulder", amount=.4), S("w3", "me", "medium", 8, "shoulder", punch="w4")], audience=au(16, "shock", "worried", "grin"))
# ---- the mayor, the teacher
beat("The mayor's was two hours", CS, {"mayor": [0, -1, 0]}, [F("mayor", "worried"), PO("mayor", "facepalm", "w2", "pain")], [S(0, ["mayor", "prop:screen"], "medium", 0)], props=[screen("mayor")],
     signs=[sign("2 HOURS", "w3", pos=[0, .4, 1.6], color=RED, size=.85)])
door = pr("pull_door", -1.9, -1.0, 0, "door", yaw=-40)
beat("of him pushing a door", "park", {"mayor": [1.4, -.5, 62]}, [PO("mayor", "hold_forward", 0, "angry", pre=True)] + [D("mayor", "pose", .15 + .36 * i, pose={"arms.swing": (88, 88), "torso.pitch": 20 if i % 2 == 0 else 2}, keep=True) for i in range(5)],
     [S(0, ["mayor", "prop:door"], "medium", 0)], props=[door], life=(1, 0), sfx=[["wood_knock", .3, .8], ["wood_knock", 1.0, .8]])
beat("that said \"pull.\"", "park", {"mayor": [2.4, -.2, 25]}, [F("mayor", "sus"), D("mayor", "look", .1, turn=-15), F("mayor", "sob", "w2")], [S(0, ["mayor", "prop:door"], "medium", 0, punch="w2")],
     props=[pr("pull_door", -2.1, -1.2, 0, "door", yaw=-8)], life=(1, 0), sfx=[["ding", "w2", .8]])
K3 = {"cody": [-4.0, 1.2, -15], "daisy": [4.0, 1.2, 15], "teacher": [0, -2.6, 0]}
beat("My teacher told the whole class,", CL, K3, [F("teacher", "talk"), PO("teacher", "ta-da", "w3", "happy"), F("cody", "neutral"), F("daisy", "happy")], [S(0, "teacher", "medium", 10), S("w3", list(K3), "medium", 0)])
beat("\"Okay, love you, bye.\"", CL, K3, [D("teacher", "wave", .05, face="love"), F("teacher", "shock", "w3"), PO("teacher", "hands_on_head", "w3+0.1", "terror"), F("cody", "sus"), F("daisy", "sus"), F("cody", "shock", "w3"), F("daisy", "shock", "w3")],
     [S(0, "teacher", "close", -6), S("w3", list(K3), "medium", 0, punch="w3+0.1")], sfx=[["ui_scratch", "w3+0.1", .8]])
beat("In 3D.", CI, {"me": at_(ME)}, [sit("me", ME), D("me", "wear", item="glasses3d"), F("me", "shock"), PO("me", "hands_on_head", .1, "shock")], [S(0, "me", "wide", 0, "shoulder", kick=.1, amount=.5)],
     audience=au(20, "shock", "scream", wear="glasses3d", pose="hands_on_head", share=.4), sfx=[["whoosh", 0, .9]])
# ---- the rule
beat("And don't laugh.", CI, {"me": at_(ME)}, [sit("me", ME), F("me", "sus"), D("me", "look", .1, turn=20), D("me", "look", "w2", turn=-20)], [S(0, "me", "medium", 6, "shoulder")], audience=au(18, "blank", "neutral", "sus"),
     not_shown={"laugh": "the rule is NO laughing: straight faces and a NO LAUGHING sign"},
     signs=[sign("NO LAUGHING", "w1", over="me", z=9.0, color=RED, size=.62, sfx="ui_error")])
beat("Whoever laughs the loudest is up next.", CI, {"dash": at_("r0s4"), "usher": [-4.8, 2.0, -50]}, [sit("dash", "r0s4"), F("dash", "joy"), F("dash", "grin", .5), F("dash", "joy", .8), PO("dash", "both_arms_up", .1, "joy"), F("usher", "angry"), D("usher", "point", "w4", xy=[1, 1], face="angry"), PO("dash", "hands_on_head", "w5", "terror")],
     [S(0, "dash", "medium", -8), S("w4-0.05", ["dash", "usher"], "medium", 0, punch="w5")], audience=au(16, "blank", "neutral", to_face=["w5", "shock"], skip=["r0s3", "r0s5"]), signs=[sign("NEXT!", "w5", over="dash", z=9.2, color=RED, size=.9)])
# ---- Finn
beat("I'm Finn.", LB, {"me": [0, 1, 0]}, [D("me", "wave", 0.02, face="happy")], [S(0, "me", "medium", 6)], life=(0, 2), signs=[sign("FINN", "w1", over="me", z=6.6, color="#f97316")])
beat("And on Friday, I saw the poster.", LB, {"me": [6, .6, 80]}, [D("me", "walk", 0, to=[2.6, -1.2], stop=True), F("me", "happy"), D("me", "turn", "w4-0.15", yaw=35), D("me", "shock", "w6"), F("me", "shock", "w6")],
     [S(0, "me", "medium", 35, follow=True), S("w4", ["me", "prop:poster"], "medium", 0)], props=[poster], life=(0, 1), sfx=[["rise", "w5", .5]])
beat("\"Finn. The Dance. 2019.\"", LB, {"me": [2.6, -1.2, 25]}, [F("me", "terror"), PO("me", "hands_on_head", .05, "terror")], [S(0, "prop:poster", "medium", 0, amount=.35), S("w3", ["me", "prop:poster"], "medium", 0, punch="w3+0.1")], props=[poster], sfx=[["thud", 0, .6], ["thud", "w1", .7], ["thud", "w3", .9]])
beat("I was nine.", BR, {"me": [0, 1, 0]}, [PO("me", "hips", .02, "grin"), cape(), D("me", "hop", "w2")], [S(0, "me", "medium", 8, "ground")], signs=[sign("AGE 9", "w2", over="me", z=6.6, color="#f97316")])
beat("I had a cape.", BR, {"me": [0, 1, 0]}, [cape(), D("me", "turn", .1, yaw=-58), PO("me", "flex_r", "w2", "smug")], [S(0, "me", "medium", 0, world_az=True, punch="w3")], sfx=[["cloth", .1, .9], ["sparkle", "w3", .7]])
# ---- opening night
P4 = {"cody": [5.4, -1.4, 10], "sunny": [1.9, .6, 0], "daisy": [-1.9, -1.4, 0], "grandma": [-5.4, .6, -10]}
beat("It sold out in four minutes.", LB, P4, [D(p, "hold", 0, item="ticket", face="joy") for p in P4] + [D(p, "hop", w) for p, w in (("sunny", .1), ("cody", "w1"), ("daisy", "w2"), ("grandma", "w4"))],
     [S(0, list(P4), "medium", 0), S("w4-0.05", ["sunny", "daisy"], "medium", 0)], props=[poster], signs=[sign("SOLD OUT", "w1", pos=[0, -6.4, 7.6], color=RED, size=1.2)])
R2 = {"mom": "r1s4", "grandma": "r1s3", "dad": "r1s5"}
beat("My mom bought the whole second row.", CI, {p: at_(s) for p, s in R2.items()}, [sit(p, s) for p, s in R2.items()] + [D(p, "hold", 0, item="popcorn", face="joy") for p in R2] + [D("mom", "look", "w3", turn=18), D("mom", "look", "w5", turn=-18)],
     [S(0, "mom", "medium", 6, "shoulder"), S("w3", list(R2), "medium", 0, "shoulder")], audience=au(12, "happy", "grin", skip=["r0s2", "r0s3", "r0s4", "r0s5", "r0s6"]))
beat("And right in front?", CI, {"me": at_(ME), "mom": at_(MOM)}, [sit("me", ME), sit("mom", MOM), F("me", "worried"), D("me", "look", "w1", nod=18), F("me", "shock", "w3"), D("mom", "hold", 0, item="popcorn", face="happy")],
     [S(0, "me", "medium", 0, "shoulder")], audience=au(12, "happy", "neutral", skip=["r0s3", "r0s4", "r0s5"]))
beat("Jade.", CI, {"jade": at_("r0s4")}, [sit("jade", "r0s4"), D("jade", "hold", 0, item="popcorn", face="happy"), D("jade", "look", .1, turn=-14)], [S(0, "jade", "medium", 0)], audience=au(14, "happy", "neutral", skip=["r1s4"]), sfx=[["sparkle", 0, .9]])
beat("My crush.", CI, {"me": at_(ME)}, [sit("me", ME), F("me", "love"), F("me", "blushing", "w1")], [S(0, "me", "medium", 0, "shoulder", punch=.1, amount=.5)], audience=au(12, "happy", "neutral"), signs=[sign("<3", 0, over="me", z=9.0, color="#f472b6")])
beat("I tried to run.", CI, {"me": [-7, 3.6, -80]}, [D("me", "run", 0, to=[9, 6.0], stop=False), F("me", "scream")], [S(0, "me", "medium", 30, follow=True)], audience=au(18, "sus", "neutral", skip=[]), sfx=[["whoosh", 0, .8]])
beat("The usher carried me back.", CI, {"usher": [0, 4, 0], "me": [4.2, 4.0, 35]}, [F("usher", "blank"), D("usher", "scoop", .12, target="me", face="terror", h=1.7), F("me", "terror")], [S(0, ["usher", "me"], "medium", 0, punch=.2), S("w3", "usher", "medium", 14)],
     audience=au(16, "grin", "neutral", skip=[]), sfx=[["ui_pop", .15, .7]], contacts=[["usher", "me", 0, "end"]], not_shown={"carried": "the usher holds Finn in his arms"})
beat("\"Sir, you're the star.\"", CI, {"usher": [-2.4, 3.6, -25], "me": [2.4, 3.6, 25]}, [F("usher", "talk"), D("usher", "point", "w2", xy=[2, 5], face="talk"), F("me", "teary"), D("me", "look", .1, turn=20)],
     [S(0, "usher", "close", 10), S("w2-0.05", ["usher", "me"], "medium", 0)], audience=au(16, "grin", "happy", skip=[]), signs=[sign("STAR", "w3", over="me", z=6.7)])
# ---- the movie
beat("The lights went down.", CI, {"me": at_(ME), "mom": at_(MOM)}, [sit("me", ME), sit("mom", MOM), F("me", "terror"), D("mom", "hold", 0, item="popcorn", face="joy"), D("me", "look", .2, nod=-8)], [S(0, ["me", "mom"], "medium", 0, "shoulder")],
     audience=au(16, "happy", "neutral", skip=["r0s4", "r0s5"]), look="hall_night", sfx=[["metal_heavy", 0, .8]])
beat("And there I was.", CS, {}, [], [S(0, "prop:screen", "medium", 0, amount=.5)], props=[screen("worm")], sfx=[["rise", 0, .5]])
beat("Doing the worm.", BR, {"me": [-1.5, 1, -62]}, [D("me", "worm", pre=True, to=[1.4, 2.4], dur=1.3), F("me", "joy"), cape()], [S(0, "me", "wide", 50, follow=True, punch="w2")], sfx=[["boing", "w2", .7]])
beat("On carpet.", BR, {"me": [0, 1, -20]}, [D("me", "worm", pre=True), F("me", "grin"), cape()], [S(0, "me", "medium", 0, "ground")], sfx=[["cloth", .1, .9], ["cloth", .5, .9]])
beat("For nine minutes.", CI, {"me": at_(ME)}, [sit("me", ME), F("me", "sob"), PO("me", "facepalm", .1, "sob")], [S(0, "me", "medium", -6, "shoulder")], audience=au(18, "shock", "pain", "worried"), signs=[sign("9:00", "w1", over="me", z=9.0, color=RED)])
beat("Nobody laughed.", CI, {"jade": at_("r0s3"), "cody": at_("r0s4"), "daisy": at_("r0s5")}, [sit("jade", "r0s3"), sit("cody", "r0s4"), sit("daisy", "r0s5"), F("jade", "blank"), F("cody", "pain"), F("daisy", "blank")] + [PO("cody", "hands_on_face", .1, "pain")],
     [S(0, ["jade", "cody", "daisy"], "medium", 0)], audience=au(16, "blank", skip=[]), not_shown={"laughed": "nobody laughs: straight faces"}, sfx=[["ui_question", .3, .4]])
beat("Everybody knew the rule.", CI, {"me": at_(ME)}, [sit("me", ME), F("me", "worried"), D("me", "look", .1, turn=25), D("me", "look", "w2", turn=-25)], [S(0, "me", "wide", 0, "shoulder")], audience=au(24, "blank", "pain", pose="hands_on_face", share=.35))
# ---- Vince
beat("Then Vince grabbed the remote.", CI, {"vince": [6, 4.6, 80]}, [D("vince", "run", 0, to=[0, 5.0], stop=True), F("vince", "evil"), D("vince", "turn", "w2", yaw=0), D("vince", "hold", "w2+0.05", item="remote", face="evil")], [S(0, "vince", "medium", -30, follow=True), S("w2", "vince", "medium", 6, world_az=True, punch="w2+0.1")],
     audience=au(18, "neutral", "shock", skip=[]), sfx=[["whoosh", "w2-0.1", .7]])
beat("\"Play it again.\"", CI, {"vince": [0, 3.5, 0]}, [D("vince", "hold", 0, item="remote", face="evil"), D("vince", "look", "w2", nod=8)], [S(0, "vince", "medium", -10, "ground", amount=.4)], audience=au(16, "shock", skip=[]), sfx=[["ui_toggle", "w3", 1.0]])
beat("Nine more minutes.", CI, {"me": at_(ME), "mom": at_(MOM)}, [sit("me", ME), sit("mom", MOM), F("me", "sob"), PO("me", "hands_on_head", .1, "sob"), D("mom", "hold", 0, item="popcorn", face="joy")], [S(0, ["me", "mom"], "medium", 0, "shoulder")],
     audience=au(16, "pain", "shock", skip=["r0s4", "r0s5"]), signs=[sign("+9:00", "w0", over="me", z=9.0, color=RED)])
beat("My soul left my body.", CI, {"me": at_(ME), "soul": at_(ME)}, [sit("me", ME), sit("soul", ME), F("me", "dizzy"), F("soul", "sad"), D("soul", "fly", "w1", h=5.2, dur=.9), PO("soul", "shrug", "w3", "sob")],
     [S(0, "me", "wide", 0, "shoulder", move="hold")], audience=au(16, "pain", "blank"), sfx=[["rise", "w1", .8], ["sparkle", "w1", .7]], contacts=[["me", "soul", 0, "end"]])
beat("It wanted a refund.", LB, {"soul": [2.4, .8, 25], "usher": [-2.4, 0.4, -20]}, [F("soul", "angry"), PO("soul", {"rarm.swing": 88}, .1, "angry"), D("soul", "hop", "w3"), F("usher", "blank"), PO("usher", "shrug", "w3", "blank")], [S(0, ["soul", "usher", "prop:desk"], "medium", 0)],
     props=[pr("refund_desk", 0, -1.6, 0, "desk")], flying={"soul": .8}, sfx=[["ding", .1, .8], ["ui_error", "w3+0.15", .7]])
beat("\"Again!\" said Vince.", CI, {"vince": [0, 3.5, 0]}, [D("vince", "hold", 0, item="remote", face="evil"), D("vince", "hop", .1)], [S(0, "vince", "medium", 8, "ground", kick=.1)], audience=au(18, "pain", "shock", skip=[]))
shake = [D("vince", "pose", .05 + .11 * i, pose={"head.tilt": 9 if i % 2 else -9, "torso.roll": 3 if i % 2 else -3, "arms.swing": (140, 140), "arms.twist": (20, 20)}, keep=True, dur=.05) for i in range(12)]
beat("But his cheeks were shaking.", CI, {"vince": [0, 3.5, 0]}, [D("vince", "face", .22 * i, face="pain" if i % 2 else "grin") for i in range(8)] + [D("vince", "pose", .05 + .12 * i, pose={"head.tilt": 10 if i % 2 else -10, "torso.roll": 3 if i % 2 else -3}, keep=True) for i in range(13)],
     [S(0, "vince", "close", 0, amount=.5)], audience=au(14, "blank", skip=[]))
beat("That's when I realized.", CI, {"me": at_(ME)}, [sit("me", ME), F("me", "sus"), D("me", "look", 0, turn=22), D("me", "look", "w3", turn=0, nod=-6), F("me", "shock", "w3")], [S(0, "me", "medium", 8, "shoulder"), S("w3-0.1", "me", "close", 0, "shoulder", punch="w3")],
     audience=au(14, "blank", "pain"), signs=[sign("!", "w3", over="me", z=8.0, size=.8)])
beat("He was one worm away.", CI, {"vince": [0, 3.5, 0]}, [F("vince", "pain"), PO("vince", "hands_on_face", .05, "pain"), F("vince", "grin", "w2")] + [D("vince", "pose", .3 + .12 * i, pose={"head.tilt": 9 if i % 2 else -9, "arms.swing": (118, 118), "arms.twist": (40, 40)}, keep=True) for i in range(9)],
     [S(0, "vince", "medium", 0, amount=.4)], audience=au(14, "blank", "sus", skip=[]), signs=[sign("LAUGH 99%", "w2", over="vince", z=6.8, color=RED, size=.75, sfx="ui_error")], not_shown={"worm": "the laugh meter: he is one worm away from laughing"})
# ---- live
beat("So I grabbed the cape,", CI, {"me": [0, 3.5, 0]}, [F("me", "angry"), cape("me", "w2"), PO("me", "hips", "w2+0.05", "smug")], [S(0, "me", "medium", 22, "ground", punch="w2+0.1")], audience=au(16, "sus", "neutral", skip=[]), sfx=[["cloth", "w2", 1.0], ["whoosh", "w2", .8], ["sparkle", "w4", .6]])
beat("ran up on stage,", CS, {"me": [-9, -.5, -90]}, [cape(), D("me", "run", 0, to=[9, -.5], stop=False), F("me", "angry")], [S(0, "me", "wide", 50, follow=True, amount=.5)], props=[screen("worm")])
beat("and did it live.", CS, {"me": [-.6, 0, -50]}, [cape(), D("me", "worm", pre=True), F("me", "joy")], [S(0, ["me", "prop:screen"], "medium", 0, "chest", kick="w3")], props=[screen("worm")], sfx=[["thud", 0, .9]])
beat("I wormed across the stage.", CS, {"me": [-5.5, .5, -80]}, [cape(), D("me", "worm", pre=True, to=[5.5, 1.5], dur=2.0), F("me", "joy")], [S(0, "me", "wide", 58, follow=True)], props=[screen("worm")])
beat("I wormed down the stairs.", CS, {"me": [0, 2.4, 0]}, [cape(), D("me", "worm", pre=True, to=[0, 9.8], dur=1.7, z=[[0, 0], [.5, 0], [1.5, -2.4]]), F("me", "scream")], [S(0, "me", "wide", 20, follow=True)], props=[screen("worm")], sfx=[["wood_knock", .6, .9], ["wood_knock", .85, .9], ["wood_knock", 1.1, .9]])
beat("I wormed right up to his seat.", CI, {"me": [-8.0, 4.2, -75], "vince": at_("r0s5")}, [cape(), D("me", "worm", pre=True, to=[.3, 5.4], dur=1.7), F("me", "grin"), sit("vince", "r0s5"), F("vince", "pain"), F("vince", "terror", "w4")], [S(0, "me", "wide", 50, follow=True), S("w4-0.05", ["me", "vince"], "medium", -28)],
     audience=au(16, "blank", "shock", skip=["r0s4"]))
beat("\"HA!\"", CI, {"vince": at_("r0s5")}, [sit("vince", "r0s5"), F("vince", "joy"), PO("vince", "both_arms_up", 0, "joy", pre=True)], [S(0, "vince", "close", 0, kick=.05, amount=.5)], audience=au(18, "shock", skip=["r0s4", "r0s6"]), sfx=[["thud", 0, 1.0], ["metal_heavy", .03, .6]])
beat("The screen went black.", CS, {"me": [2.2, -1, 20]}, [cape(), F("me", "smug"), D("me", "look", .1, turn=20, nod=-8), F("me", "shock", "w3")], [S(0, ["me", "prop:screen"], "medium", 0)], props=[screen("worm", hide="w2"), screen("black", show="w2")], sfx=[["ui_glitch", "w2", .9], ["metal_heavy", "w3", .8]])
beat("\"Up next: Vince.\"", CS, {"vince": [0, -1, 0]}, [F("vince", "terror"), PO("vince", "hands_on_head", "w2", "terror")], [S(0, "prop:screen", "medium", 0), S("w2-0.05", ["vince", "prop:screen"], "medium", 0, punch="w2+0.1")], props=[screen("next")], sfx=[["thud", 0, .9], ["thud", "w2", 1.0]])
# ---- Vince's movie
V3 = {"vince": [1.9, 0, 30], "teacher": [-1.9, -.6, -30], "cody": [5.4, -3.2, 25], "daisy": [-5.4, -3.2, -25]}
beat("It was him, calling the teacher \"Mom.\"", CL, V3, [D("vince", "wave", .1, face="talk"), F("vince", "love", "w3"), F("teacher", "happy"), F("teacher", "shock", "w6"), F("cody", "sus"), F("daisy", "sus"), F("cody", "shock", "w6"), F("daisy", "grin", "w6"), D("teacher", "shock", "w6")],
     [S(0, "vince", "medium", -20), S("w3", ["vince", "teacher"], "medium", 0, punch="w6")], signs=[sign("MOM", "w6", pos=[1.4, 0, 6.9], color="#f472b6")])
beat("Then hugging her.", CL, {"vince": [1.1, 0, 60], "teacher": [-1.1, 0, -60]}, [D("vince", "hug", .1, to="teacher", face="love"), F("teacher", "terror", .15)], [S(0, ["vince", "teacher"], "medium", 0)])
beat("Then asking what's for dinner.", CL, V3, [D("vince", "hold", 0, item="tray", face="talk"), F("vince", "happy", "w3"), F("teacher", "shock"), PO("teacher", "facepalm", "w3", "pain"), F("cody", "shock"), F("daisy", "joy")],
     [S(0, "vince", "medium", -16), S("w3-0.05", ["vince", "teacher"], "medium", 0)], signs=[sign("DINNER?", "w4", pos=[1.0, 0, 6.9], size=.8)])
beat("He's still in there.", CI, {"vince": at_("r0s4")}, [sit("vince", "r0s4"), F("vince", "sob"), PO("vince", "hands_on_head", "w1", "sob")], [S(0, "vince", "wide", 0)], look="hall_night")
beat("It's a trilogy.", CI, {"vince": at_("r0s4"), "usher": [4.4, 2.2, 25]}, [sit("vince", "r0s4"), F("vince", "terror"), F("usher", "smug"), D("usher", "hold", 0, item="popcorn", face="smug")], [S(0, ["vince", "usher"], "medium", 0, punch="w2")], look="hall_night", signs=[sign("PART 1 OF 3", "w1", pos=[1.6, 0, 7.4], color=RED, size=.6)])
# ---- Jade
beat("Then Jade walked right up to me.", CI, {"me": [2.0, 3.5, 35], "jade": [-9, 3.5, -90]}, [cape(), F("me", "shock"), D("me", "look", .1, turn=20), D("jade", "walk", 0, to=[-1.9, 3.5], stop=True), F("jade", "happy"), D("jade", "turn", "w4-0.1", yaw=-35), F("me", "blushing", "w5")],
     [S(0, "jade", "medium", 45, follow=True), S("w4+0.1", ["me", "jade"], "medium", 0)], audience=au(16, "happy", "shock", skip=[]))
beat("\"I know that whole dance.\"", CI, {"me": [2.4, 3.5, 30], "jade": [-2.4, 3.5, -20]}, [cape(), F("me", "love", "w3"), F("me", "shock"), F("jade", "talk"), PO("jade", "hips", "w3", "smug"), D("me", "hop", "w3")], [S(0, "jade", "close", 6), S("w3-0.05", ["me", "jade"], "medium", 0)], audience=au(16, "happy", "joy", skip=[]))
beat("Best day of my life.", CS, {"me": [2.3, .8, 0], "jade": [-2.3, .8, 0]}, [cape(), D("me", "worm", pre=True), D("jade", "worm", pre=True), F("me", "love"), F("jade", "joy")], [S(0, ["me", "jade", "prop:screen"], "medium", 0, "chest", amount=.3)], props=[screen("worm")], sfx=[["sparkle", 0, .9], ["sparkle", "w3", .7]])
# ---- after the credits
beat("But my mom yelled, \"Sit down!", CI, {"mom": at_(ME)}, [sit("mom", ME), F("mom", "angry"), PO("mom", "both_arms_up", "w3", "scream")], [S(0, "mom", "medium", 6, "shoulder"), S("w4-0.05", "mom", "close", -4, "shoulder", punch="w4+0.05")], audience=au(16, "happy", "neutral", skip=["r0s4", "r1s3", "r1s5"]), not_shown={"sit": "a shout: Mom is the one sitting"})
beat("There's a scene after the credits!\"", CS, {"me": [2.0, -1, 20], "jade": [-2.0, -1, -20]}, [cape(), F("me", "sus"), D("me", "look", .1, turn=20, nod=-8), F("jade", "happy"), F("me", "terror", "w4"), D("jade", "look", "w2", turn=-15, nod=-8)], [S(0, ["me", "jade", "prop:screen"], "medium", 0), S("w4", "me", "medium", 5, punch="w5")], props=[screen("credits")], sfx=[["ding", .1, .8]])
beat("It was me.", CS, {"me": [0, -1, 0]}, [cape(), F("me", "terror"), PO("me", "hands_on_head", .1, "terror")], [S(0, ["me", "prop:screen"], "medium", 0, kick="w2")], props=[screen("mop")], sfx=[["thud", 0, .9]])
MOP = lambda **k: pr("mop", -1.9, 0, 0, "mop", yaw=-15, **k)
beat("Last Tuesday.", BR, {"me": [1.9, 0, 0]}, [D("me", "hold", 0, item="bouquet", arm="down", face="happy"), D("me", "hop", .1)], [S(0, "me", "medium", 0)], signs=[sign("TUESDAY", .05, over="me", z=6.7, size=.85)])
beat("Asking out a mop.", BR, {"me": [1.9, 0, 40]}, [D("me", "hold", 0, item="bouquet", arm="down", face="love"), F("me", "blushing", "w2")], [S(0, ["me", "prop:mop"], "medium", 0, punch="w3")], props=[MOP()], sfx=[["sparkle", .1, .7]])
beat("For practice.", BR, {"me": [1.9, 0, 10]}, [D("me", "hold", 0, item="bouquet", arm="down", face="grin"), F("me", "wink", "w1")], [S(0, "me", "close", 0)], sfx=[["ding", "w1", .8]])
beat("The mop said no.", BR, {"me": [1.9, 0, 30]}, [D("me", "hold", 0, item="bouquet", arm="down", face="happy"), F("me", "shock", "w2"), F("me", "sob", "w3+0.1")], [S(0, "prop:end", "medium", 0, amount=.25)], frames=[dict(name="end", pos=[.2, 0, 0], size=[8.4, 1, 7.6])],
     props=[MOP(path=[[0, -1.9, 0, -15, 0, 0], ["w2", -1.9, 0, -15, 0, 0], ["w2+0.12", -1.9, 0, -15, 0, 14], ["w3", -1.9, 0, -15, 0, 88], ["w3+0.08", -1.9, 0, -15, 0, 82], ["w3+0.16", -1.9, 0, -15, 0, 88]])], sfx=[["wood_knock", "w3", 1.0], ["thud", "w3", .8]])

cast = dict(me="finn", soul="finn_soul", mom="elena", dad="hank", grandma="nana_bea", jade="jade", vince="vince", mayor="mayor_plum", teacher="joy", usher="principal_stone", dash="dash", cody="cody", daisy="daisy", sunny="sunny")
p = os.path.join(R, "bounce", "clips", "cringe_cinema")
want = open(os.path.join(p, "script.txt")).read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
json.dump(dict(cast=cast, beats=B), open(os.path.join(p, "plan.json"), "w"), indent=1)
print(len(B), "beats")
