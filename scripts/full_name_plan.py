"""Writes the scene plan for "Full Name" -> bounce/clips/full_name/plan.json"""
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

# ---- the rule
beat("In this town, if your mom says", DW, {"cmom": [6.6, -1.6, 60], "c1": [-2.4, 1.0, -40]},
     [D("cmom", "run", 0, to=[2.4, .6], stop=True), F("cmom", "furious"), D("c1", "shock", .1), F("c1", "terror"), PO("c1", "hands_on_head", "w4", "terror")],
     [S(0, "cmom", "medium", 40, follow=True), S("w4-0.05", ["cmom", "c1"], "medium", 0, punch="w5")], life=(2, 0), sfx=[["whoosh", 0, .9]])
beat("your full name,", DW, {"cmom": [0, .8, 0]}, [F("cmom", "scream"), PO("cmom", "point", .02, "scream")],
     [S(0, "cmom", "close", 6, kick=.05, punch="w1")], life=(2, 0), signs=[shout("CODY JAMES", 0, "cmom", size=.38, z=6.2)])
beat("every version of you shows up.", DW, {"c1": [0, 1.2, 0], "cb": [-3.2, 2.6, -8], "c3": [-6.4, .4, -10], "c4": [2.4, -3.6, 6], "c5": [4.4, .8, 12]},
     poof("cb", "w0") + poof("c3", "w1") + poof("c4", "w2") + poof("c5", "w4") + pac("cb") + [F("cb", "sob"), F("c3", "shock"), F("c4", "sus"), F("c5", "worried"), F("c1", "terror"), D("c4", "wear", 0, item="nightcap"), D("c3", "wear", 0, item="party_hat"), D("c1", "look", "w1", turn=-35), D("c1", "look", "w4", turn=35)],
     [S(0, ["c3", "cb", "c1", "c4", "c5"], "medium", 0, "high", amount=.03)], props=[cloud(-3.2, 2.6, "w0", .7), cloud(-6.4, .4, "w1"), cloud(2.4, -3.6, "w2"), cloud(4.4, .8, "w4")], sfx=dust("w0+0.15") + dust("w1+0.15") + dust("w2+0.15") + dust("w4+0.15"))
beat("And one of you gets grounded.", BR, {"c1": [-.4, 1.4, 20], "cmom": [-4.8, -.6, -30]}, [F("c1", "sob"), PO("c1", "hands_on_face", "w5", "sob"), D("cmom", "point", .1, xy=[8, 3], face="furious"), sit("c1", "floor") if False else F("c1", "sad")],
     [S(0, ["cmom", "c1"], "medium", 0), S("w4", ["c1", "prop:grounded"], "medium", 0, "high", kick="w5")], props=[pr("grounded_board", 5.0, -4.8, 0, "grounded")])
beat("Forever.", BR, {"cold": [-.6, 1.4, 0]}, [sit("cold", "floor"), F("cold", "blank"), D("cold", "wear", 0, item="ankle_monitor")], [S(0, ["cold", "prop:grounded"], "medium", 0, "high", kick=.06)],
     props=[pr("grounded_board", 4.2, -4.8, 0, "grounded")], signs=[sign("70 YEARS LATER", 0, over="cold", z=5.2, dx=.3, size=.3, color=GOLD)])
# ---- the mayor
beat("The mayor's mom said his.", DW, {"m1": [2.6, .6, 35], "mmom": [-2.6, .6, -35]}, [D("mmom", "point", .05, xy=[4, 3], face="scream"), F("m1", "proud" if False else "smug"), D("m1", "shock", "w3"), F("m1", "terror", "w3")],
     [S(0, ["m1", "mmom"], "medium", 0, punch="w3")], life=(3, 0), signs=[shout("BARTHOLOMEW!", "w3", "mmom", size=.36, z=6.6, dx=1.4)])
MY = {"m1": [0, 1.8, 0], "m2": [-3.0, 3.4, -8], "m3": [3.8, 2.4, 10], "m4": [-5.0, .2, -10], "m5": [-2.0, -2.2, 0], "m6": [3.4, -2.0, 8]}
beat("Now there are six mayors.", SF, dict({k: [v[0], v[1] - 1.5, v[2]] for k, v in MY.items()}),
     poof("m2", "w0") + poof("m3", "w1") + poof("m4", "w2") + poof("m5", "w3") + poof("m6", "w4") + pac("m2") + [F("m1", "terror"), F("m2", "sob"), F("m3", "joy"), F("m4", "smug"), F("m5", "happy"), F("m6", "angry"), PO("m3", "both_arms_up", "w3", "joy"), D("m1", "look", "w1", turn=30), D("m1", "look", "w3", turn=-30)],
     [S(0, list(MY), "medium", 0, "high", amount=.03)], life=(2, 0), signs=[sign("x6", "w3", pos=[0, -5, 9.6], color=GOLD, size=1.0)], props=[cloud(MY[k][0], MY[k][1] - 1.5, "w%d" % n, .7 if n == 0 else 1.0) for n, k in enumerate(("m2", "m3", "m4", "m5", "m6"))], sfx=dust("w0+0.15") + dust("w1+0.15") + dust("w2+0.15") + dust("w3+0.15") + dust("w4+0.15"))
beat("Nobody voted for any.", SF, {"m1": [-4.2, .2, -20], "m2": [3.4, .8, 20]}, pac("m2") + [PO("m1", "shrug", .1, "worried"), F("m2", "sob"), PO("m2", "both_arms_up", "w2", "sob")], [S(0, ["m1", "prop:votes", "m2"], "medium", 0, amount=.08)], props=[pr("vote_box", 0, -1.6, 0, "votes")], life=(2, 0))
# ---- rule two
beat("And only one thing can beat a mom.", KI, {"mom": [0, .8, 0]}, [PO("mom", "hips", .05, "smug"), D("mom", "look", "w3", turn=-20), F("mom", "evil", "w4")],
     [S(0, "mom", "medium", -10, "ground"), S("w4", "mom", "close", 8, punch="w6")], signs=[sign("RULE 2", .05, over="mom", z=6.4, hide="w4", color=GOLD, size=.75)])
beat("Her mom.", DW, {"nana": [0, .8, 0]}, [PO("nana", "arms_crossed", 0, "evil")], [S(0, "nana", "medium", 0, "ground", kick="w1", amount=.5)], sfx=[["thud", "w1", 1.0]])
# ---- the crash
beat("I'm Finn.", BR, {"me": [0, .8, 0]}, [D("me", "wave", .02, face="happy")], [S(0, "me", "medium", 8)])
beat("On Sunday, I heard a crash.", BR, {"me": [0, .8, 0]}, [D("me", "hold", 0, item="controller", until="w4", face="happy"), D("me", "shock", "w5"), F("me", "shock", "w5"), D("me", "look", "w5+0.35", turn=35)],
     [S(0, "me", "medium", -10), S("w5-0.05", "me", "close", 8, kick="w5")], signs=[sign("SUNDAY", 0, over="me", z=6.4, hide="w4", size=.6, color="#f97316"), shout("CRASH!", "w5", "me", z=6.3, sfx="plate")], sfx=[["plate", "w5", 1.0], ["metal_heavy", "w5", .5]])
ST = pr("vase_stand", 0, 0, 0, "stand")
beat("Mom's favorite vase.", KI, {}, [], [S(0, ["prop:vase", "prop:stand"], "medium", -8, amount=.35)], sfx=[["sparkle", .1, .8]],
     props=[ST, pr("vase", 0, 0, 2.9, "vase", path=[[0, 0, 0, 0, 2.9, 0], ["w2-0.1", 0, 0, 0, 2.9, 0], ["w2+0.1", 0, .1, 5, 2.95, 9], ["w2+0.3", 0, -.1, -5, 2.95, -9], ["w2+0.55", 0, .5, 0, 2.9, -28], ["w2+0.78", 0, 2.0, 0, .6, -100]])], not_shown={"vase": "shown"} if False else {})
beat("In a thousand pieces.", KI, {"me": [-4.0, -1.6, -25]}, [F("me", "terror"), PO("me", "hands_on_head", .05, "terror")], [S(0, "prop:vase", "medium", 0, "high", kick=.05), S("w2+0.1", ["me", "prop:vase"], "medium", 0, "high", punch="w3")],
     props=[broken(.6, .8), dict(ST, pos=[1.4, -2.2, 0])], sfx=[["plate", 0, 1.0]])
beat("\"Finn. Alexander. Parker.\"", KI, {"mom": [0, .6, 0]}, [F("mom", "angry"), F("mom", "furious", "w1"), F("mom", "scream", "w2"), PO("mom", "hips", 0, "angry", pre=True), PO("mom", "point", "w2", "scream")],
     [S(0, "mom", "medium", -12, "ground", kick=.05), S("w1-0.05", "mom", "medium", 12, "chest", kick="w1"), S("w2-0.05", "mom", "close", 0, kick="w2")],
     signs=[shout("FINN", 0, hide="w1-0.05"), shout("ALEXANDER", "w1", hide="w2-0.05"), shout("PARKER", "w2")])
beat("The lights", KI, {"me": [0, .8, 0]}, [F("me", "terror"), D("me", "look", 0, nod=-16)], [S(0, "me", "medium", 0)])
beat("flickered.", KI, {"me": [0, .8, 0]}, [F("me", "terror"), D("me", "look", 0, nod=-16), D("me", "look", .35, turn=30)], [S(0, "me", "medium", 0, amount=.4, kick=.03)], look="room_night", flash_at=.42, sfx=[["ui_toggle", 0, 1.0], ["ui_toggle", .4, 1.0], ["rise", .1, .6]])
# ---- the Finns
beat("Poof. Baby me.", KI, {"baby": [0, 1.2, 0], "me": [4.6, -1.6, 30]}, poof("baby", .02) + pac() + [F("baby", "teary"), D("me", "shock", .2), F("me", "shock")], [S(0, "baby", "medium", 0, "chest", pose_at=.5, kick=.24), S("w1", ["baby", "me"], "medium", 0)], props=[cloud(0, 1.2, .02, 0.7)], sfx=dust(.15))
beat("Already crying.", KI, {"baby": [0, 1.2, 0]}, pac() + [F("baby", "sob"), PO("baby", "both_arms_up", .05, "sob")], [S(0, "baby", "close", 6, "chest", punch="w1")], signs=[sign("WAAAH", .05, over="baby", z=3.8, size=.27, color=BLUE, sfx="ui_error")])
beat("Poof. Emo me,", KI, {"emo": [0, .8, 0]}, poof("emo", .02) + [F("emo", "blank"), PO("emo", "arms_crossed", "w1", "sad")], [S(0, "emo", "medium", -8, "ground", pose_at=.5, kick=.24)], props=[cloud(0, 0.8, .02, 1.0)], sfx=dust(.15))
beat("from eighth grade.", KI, {"emo": [0, .8, 0]}, [PO("emo", "arms_crossed", 0, "sad", pre=True), D("emo", "look", .1, turn=-30, nod=10)], [S(0, "emo", "close")], signs=[sign("AGE 13", 0, over="emo", z=6.3, size=.55, color="#c084fc")])
beat("\"Nobody in this kitchen understands me.\"", KI, {"emo": [-1.6, 1.0, 10], "me": [3.2, -1.2, 30]}, [PO("emo", "facepalm", 0, "sad"), F("emo", "teary", "w4"), PO("emo", {"arms.swing": (60, 60), "arms.raise": (40, 40), "head.nod": -18}, "w4", "sob"), F("me", "sus"), D("me", "look", "w4", turn=-10, nod=6)],
     [S(0, "emo", "medium", 6), S("w4-0.05", ["emo", "me"], "medium", 0, punch="w4")])
beat("Poof. Me at eighty.", KI, {"old": [0, .8, 0]}, poof("old", .02) + [F("old", "sus"), D("old", "wear", 0, item="ankle_monitor"), D("old", "wear", 0, item="white_beard"), PO("old", {"torso.pitch": 12, "larm.swing": 30, "head.nod": -8}, "w1", "sus")], [S(0, "old", "medium", 6, "chest", pose_at=.5, kick=.24)], signs=[sign("AGE 80", "w3", over="old", z=6.5, size=.55, color=GOLD)], props=[cloud(0, 0.8, .02, 1.0)], sfx=dust(.15))
beat("He looked at the vase.", KI, {"old": [-2.8, -.8, -30]}, [D("old", "wear", 0, item="ankle_monitor"), D("old", "wear", 0, item="white_beard"), F("old", "sus"), D("old", "look", "w1", turn=10, nod=20), F("old", "shock", "w4")], [S(0, ["old", "prop:vase"], "medium", 0, "high", punch="w4")], props=[broken(2.4, .8)])
beat("\"Oh no. Not this day.\"", KI, {"old": [0, .8, 0]}, [D("old", "wear", 0, item="ankle_monitor"), D("old", "wear", 0, item="white_beard"), F("old", "terror"), PO("old", "hands_on_head", "w2", "pain")], [S(0, "old", "close", -6, punch="w1"), S("w2", "old", "medium", 8, kick="w2")])
# ---- the line-up
LU = {"baby": [-5.7, 1.0, -8], "emo": [-2.4, 0, -4], "old": [2.0, 0, 4], "me": [6.4, 0, 8]}
OLDW = [D("old", "wear", 0, item="ankle_monitor"), D("old", "wear", 0, item="white_beard")]
beat("Mom lined us up.", KI, dict(LU, mom=[-8, 4.2, -90]), pac() + OLDW + [F("baby", "teary"), F("emo", "blank"), F("old", "worried"), F("me", "terror"), D("mom", "walk", 0, to=[-3.5, 4.4], stop=False) if False else F("mom", "angry"), D("mom", "hide", 0)],
     [S(0, ["baby", "emo", "old", "me"], "medium", 0, "chest", amount=.08)], sfx=[["thud", 0, .8], ["thud", "w1", .8], ["thud", "w2", .8]])
beat("\"Who did it?\"", KI, {"mom": [0, .6, 0]}, [PO("mom", "hips", 0, "furious", pre=True), F("mom", "furious"), D("mom", "look", .1, turn=-20), D("mom", "look", "w2", turn=20)], [S(0, "mom", "close", 0, "ground" if False else "chest", punch="w2")])
beat("Baby me pointed at emo me.", KI, {"baby": [-2.4, 1.2, -30], "emo": [2.2, .2, 12]}, pac() + [F("baby", "angry"), D("baby", "point", "w2-0.1", xy=[2.6, 2.4], face="evil"), F("emo", "blank"), D("emo", "shock", "w4"), F("emo", "shock", "w4")], [S(0, ["baby", "emo"], "medium", 0, amount=.12)], sfx=[["boing", "w2", .6]])
beat("Emo me pointed at old me.", KI, {"emo": [-2.8, .4, -25], "old": [2.8, .2, 14]}, OLDW + [D("emo", "point", "w2-0.1", xy=[3, 3], face="blank"), F("emo", "blank"), F("old", "worried"), F("old", "shock", "w4"), D("old", "look", "w4", turn=-20)], [S(0, ["emo", "old"], "medium", 0, amount=.12)], sfx=[["boing", "w2", .6]])
beat("Old me pretended to be asleep.", KI, {"old": [0, .8, 0]}, OLDW + [F("old", "worried"), F("old", "sleep", "w2"), PO("old", {"head.nod": 26, "head.tilt": 14, "torso.pitch": 10}, "w2", "sleep"), F("old", "sus", "w5+0.35")], [S(0, "old", "medium", -8), S("w4", "old", "close", 6)], signs=[sign("Zzz", "w3", over="old", z=6.5, dx=-1.3, size=.6, color=BLUE, sfx="ui_drop")])
beat("\"I'm counting to three.", KI, {"mom": [0, .6, 0]}, [PO("mom", {"rarm.swing": 160, "rarm.raise": -8, "larm.raise": 20}, "w1", "furious"), F("mom", "angry")], [S(0, "mom", "medium", -8, "ground", punch="w3")], signs=[shout("3...", "w3", z=7.6)])
beat("Then you're all grounded.\"", KI, LU, pac() + OLDW + [D("baby", "shock", "w3"), D("emo", "shock", "w3+0.05"), D("old", "shock", "w3+0.1"), D("me", "shock", "w3+0.15"), F("baby", "sob", "w3"), F("emo", "sad", "w3"), F("old", "pain", "w3"), F("me", "terror", "w3")], [S(0, ["baby", "emo", "old", "me"], "medium", 0, "chest", kick="w3", amount=.06)])
WH = {"me": [2.4, .8, 40], "old": [-2.6, .6, -12]}
beat("\"For how long?\" I whispered.", KI, WH, OLDW + [F("me", "worried"), PO("me", {"rarm.swing": 125, "rarm.twist": 20, "torso.pitch": 10}, .05, "worried"), F("old", "sad")], [S(0, "me", "medium", 14), S("w3", ["me", "old"], "medium", 0)])
beat("Old me sighed.", KI, {"old": [0, .8, 0]}, OLDW + [F("old", "sad"), PO("old", {"torso.pitch": 14, "head.nod": 24, "arms.swing": (10, 10)}, "w2", "sad")], [S(0, "old", "medium", 8)])
beat("\"I'm eighty. I'm still grounded.\"", KI, {"old": [0, .8, 0]}, OLDW + [F("old", "blank"), D("old", "look", "w2", nod=22), F("old", "sob", "w4")], [S(0, "old", "close", -6, punch="w1"), S("w2", "prop:ankle", "medium", 14, "chest", amount=.3, kick="w4")],
     frames=[dict(name="ankle", pos=[-.5, .8, 0], size=[4.4, 1.6, 3.6])], signs=[], sfx=[["ding", "w2+0.2", .7], ["ding", "w3+0.3", .7], ["ding", "w4+0.3", .7]])
beat("\"One.\"", KI, {"mom": [0, .6, 0]}, [PO("mom", {"rarm.swing": 165, "rarm.raise": -8, "larm.raise": 18}, 0, "angry", pre=True), F("mom", "angry")], [S(0, "mom", "medium", -8, "ground", kick=.05)], signs=[shout("1", 0, z=7.4, size=1.1)])
beat("Emo me wrote a poem.", KI, {"emo": [0, .8, 0]}, [D("emo", "hold", 0, item="poem_paper", face="sad"), F("emo", "teary", "w4"), D("emo", "look", "w3", nod=-14)], [S(0, "prop:poem", "medium", 6, amount=.12)], frames=[dict(name="poem", pos=[.9, 1.4, 0], size=[6.6, 1, 5.4])])
beat("\"Two.\"", KI, {"mom": [0, .6, 0]}, [PO("mom", {"rarm.swing": 165, "rarm.raise": -8, "larm.raise": 18}, 0, "furious", pre=True), F("mom", "furious")], [S(0, "mom", "medium", 8, "ground", kick=.05)], signs=[shout("2", 0, z=7.4, size=1.1)])
beat("Baby me confessed. But only in baby.", KI, {"baby": [-1.6, 1.4, -12], "me": [3.0, -.8, 25]}, pac() + [F("baby", "talk"), PO("baby", {"arms.swing": (75, 75), "arms.raise": (35, 35)}, "w2", "worried"), D("baby", "wave", "w4", face="teary"), F("me", "worried"), PO("me", "facepalm", "w6", "pain")],
     [S(0, "baby", "medium", 0, amount=.35), S("w3-0.05", ["baby", "me"], "medium", 0, amount=.12)], signs=[sign("GOO GA GA", "w2", over="baby", z=4.0, hide="w3-0.05", size=.36, color=GOLD, sfx="ui_question"), sign("BLA BLA BLA", "w4", over="baby", z=4.4, dx=1.5, size=.3, color=GOLD, sfx="ui_question")])
beat("\"Two and a half.\"", KI, {"mom": [0, .6, 0]}, [PO("mom", {"rarm.swing": 165, "rarm.raise": -8, "larm.raise": 18}, 0, "scream", pre=True), F("mom", "furious")], [S(0, "mom", "close", 0, kick="w3")], signs=[shout("2 1/2", 0, z=6.3, size=.55)])
# ---- the clue
beat("That's when I saw it.", KI, {"me": [0, .8, 0]}, [F("me", "sus"), D("me", "look", "w1", turn=-15, nod=10), F("me", "shock", "w3")], [S(0, "me", "medium", 8, amount=.45), S("w3-0.05", "me", "close", -4, punch="w3")])
GL = [D("mom", "wear", 0, item="glue_hand_r"), D("mom", "wear", 0, item="glue_hand_l")]
beat("Glue. All over Mom's hands.", KI, {"mom": [0, .6, 0]}, GL + [F("mom", "shock"), PO("mom", {"arms.swing": (62, 62), "arms.raise": (14, 14)}, 0, "worried", pre=True), F("mom", "worried", "w1"), D("mom", "look", "w3", turn=-30), D("mom", "look", "w4", turn=20)],
     [S(0, "prop:gluey", "medium", 10, "high", kick=.05), S("w1+0.2", "mom", "medium", -8, punch="w4")], frames=[dict(name="gluey", pos=[0, 1.6, 1.6], size=[5.2, 2.0, 2.6])], signs=[sign("GLUE", 0, over="mom", z=6.6, hide="w1+0.2", size=.45, color="#ffffff")], sfx=[["sparkle", 0, .8]], not_shown={"hands": "glue on them"})
beat("So I picked up the phone.", KI, {"me": [0, .8, 0]}, [F("me", "evil"), D("me", "hold", "w2", item="phone"), PO("me", PH, "w2", "smug"), PO("me", EAR, "w5", "smug")], [S(0, "me", "medium", -10), S("w4", "me", "medium", 6, amount=.5)])
beat("\"Hi, Nana.", KI, {"me": [0, .8, 0]}, phone("me", EAR, "happy"), [S(0, "me", "medium", 10)])
beat("It's about the vase.\"", DR, {"nana": [0, .6, 0]}, phone("nana", EAR, "happy") + [F("nana", "shock", "w2"), F("nana", "furious", "w3")], [S(0, "nana", "medium", -6, punch="w3")], not_shown={"vase": "Nana hears about it"})
beat("Mom stopped counting.", KI, {"mom": [0, .6, 0]}, GL + [F("mom", "shock"), F("mom", "terror", "w1"), PO("mom", {"arms.swing": (40, 40), "arms.raise": (30, 30)}, "w1", "terror")], [S(0, "mom", "close", 6, amount=.5)], sfx=[["ui_scratch", 0, 1.0]])
beat("\"Finn. Put the phone down.\"", KI, {"mom": [-2.7, .4, -25], "me": [2.7, .8, 20]}, GL + phone("me", EAR, "smug") + [PO("mom", {"arms.swing": (85, 85), "arms.raise": (8, 8)}, .05, "terror"), F("mom", "worried"), F("me", "evil", "w3")], [S(0, ["mom", "me"], "medium", 0), S("w3", "me", "close", 6)])
DOOR = lambda path=None: pr("door_leaf", 4.05, -9.8, 0, "door", scale=1.18, **({"path": path} if path else {}))
OPENED = DOOR([[0, 4.05, -9.8, 110, 0, 0, 1.18], [1, 4.05, -9.8, 110, 0, 0, 1.18]])
beat("The door flew open.", KI, {"nana": [6.1, -12.6, 0], "mom": [.4, -3.6, -140]}, GL + [D("nana", "walk", "w3", to=[6.1, -9.2], stop=True), F("nana", "furious"), D("mom", "hide", 0), F("mom", "terror")],
     [S(0, "prop:doorway", "medium", 0, "chest", kick="w2", amount=.3)], frames=[dict(name="doorway", pos=[6.1, -9.8, 0], size=[5.0, 1, 7.2])],
     props=[DOOR([[0, 4.05, -9.8, 0, 0, 0, 1.18], ["w2-0.05", 4.05, -9.8, 0, 0, 0, 1.18], ["w2+0.1", 4.05, -9.8, 122, 0, 0, 1.18], ["w2+0.22", 4.05, -9.8, 104, 0, 0, 1.18], ["w2+0.36", 4.05, -9.8, 110, 0, 0, 1.18]])], sfx=[["punch", "w2", 1.0], ["wood_knock", "w2+0.05", 1.0]], not_shown={"flew": "the door swings open"})
beat("\"Joy. Elizabeth. Parker.\"", KI, {"nana": [5.9, -5.0, 0]}, [PO("nana", "hips", 0, "angry", pre=True), F("nana", "angry"), F("nana", "furious", "w1"), PO("nana", "point", "w2", "scream"), F("nana", "scream", "w2")],
     [S(0, "nana", "medium", -10, "ground", kick=.05), S("w1-0.05", "nana", "medium", 10, "chest", kick="w1"), S("w2-0.05", "nana", "close", 0, kick="w2")], props=[OPENED],
     signs=[shout("JOY", 0, "nana", hide="w1-0.05"), shout("ELIZABETH", "w1", "nana", hide="w2-0.05"), shout("PARKER", "w2", "nana")])
# ---- the Moms
beat("Poof. Baby Mom.", KI, {"bm": [0, 1.2, 0]}, poof("bm", .02) + pac("bm") + [F("bm", "angry"), PO("bm", "hips", "w1", "furious")], [S(0, "bm", "medium", 0, "chest", pose_at=.5, kick=.24)], props=[cloud(0, 1.2, .02, 0.7)], sfx=dust(.15))
beat("Teenage Mom.", KI, {"tm": [0, .8, 0]}, poof("tm", .02) + [F("tm", "smug"), PO("tm", "hips", .35, "smug")], [S(0, "tm", "medium", -8, "chest", pose_at=.5, kick=.24)], props=[cloud(0, 0.8, .02, 1.0)], sfx=dust(.15))
beat("Mom at eighty.", KI, {"om": [0, .8, 0]}, poof("om", .02) + [F("om", "sus"), PO("om", {"torso.pitch": 10, "larm.swing": 30}, .35, "sus")], [S(0, "om", "medium", 8, "chest", pose_at=.5, kick=.24)], props=[cloud(0, 0.8, .02, 1.0)], sfx=dust(.15))
MO = {"mom": [0, 2.2, 0], "bm": [-4.0, 1.4, -70], "tm": [4.6, .4, 60], "om": [-3.8, -2.6, -40]}
beat("All three of them pointed at Mom.", KI, MO, GL + pac("bm") + [D("bm", "point", "w4-0.1", xy=[0, 3.4], face="evil"), D("tm", "point", "w4", xy=[0, 3.4], face="smug"), D("om", "point", "w4+0.1", xy=[0, 1.6], face="angry"), F("mom", "worried"), D("mom", "look", "w1", turn=-35), D("mom", "look", "w3", turn=35), D("mom", "shock", "w4+0.1"), F("mom", "terror", "w4+0.1")],
     [S(0, ["mom", "bm", "tm", "om"], "medium", 0, "high", amount=.03)], sfx=[["boing", "w4", .7]])
beat("\"It was an accident!\"", KI, {"mom": [0, .8, 0]}, GL + [F("mom", "sob"), PO("mom", {"arms.swing": (110, 110), "arms.raise": (40, 40), "torso.pitch": 6}, .05, "sob"), F("mom", "scream", "w3")], [S(0, "mom", "close", -4, punch="w3")])
beat("Nana didn't even count.", KI, {"nana": [0, .8, 0]}, [PO("nana", "arms_crossed", 0, "furious", pre=True), D("nana", "look", "w1", turn=-22), D("nana", "look", "w2", turn=22), F("nana", "evil", "w3")], [S(0, "nana", "medium", 0, "ground", kick="w3", amount=.45)])
G4 = {"mom": [2.2, 2.6, 4], "bm": [-2.2, 2.8, -8], "tm": [-3.6, -2.4, -8], "om": [3.8, -2.4, 8]}
beat("Now Mom's grounded.", BR, {"mom": [-1.6, 1.6, -5]}, [F("mom", "sad"), D("mom", "wear", 0, item="ankle_monitor"), PO("mom", "arms_crossed", .1, "sad")], [S(0, ["mom", "prop:grounded"], "medium", 0, "high", kick="w2")], props=[pr("grounded_mom_board", 3.6, -4.4, 0, "grounded")])
beat("All four of her.", BR, G4, pac("bm") + [sit(k, "floor") for k in ("mom", "tm", "om")] + [F("mom", "sob"), F("tm", "angry"), F("om", "sad"), F("bm", "sob"), PO("bm", "both_arms_up", .1, "sob")], [S(0, ["bm", "tm", "mom", "om"], "medium", 0, "high", amount=.1)], props=[pr("grounded_mom_board", 0, -5.2, 0, "grounded")])
beat("Emo me almost smiled.", KI, {"emo": [0, .8, 0]}, [PO("emo", "arms_crossed", 0, "sad", pre=True), F("emo", "blank"), F("emo", "smug", "w3"), F("emo", "blank", "w3+0.5")], [S(0, "emo", "close", 6, amount=.5)], sfx=[["ding", "w3", .6]])
# ---- dinner
def smoke(x, y, z, at, n=0): return pr("smoke_puff", x, y, z, "smoke", path=[[at, x, y, 0, z, 0, .2], ["w0+%.2f" % (1.0 + n * .2), x + .8, y, 40, z + 2.2, 0, .85], ["w0+%.2f" % (2.6 + n * .2), x + 1.6, y, 90, z + 5.0, 0, 1.15]])
beat("Then we smelled smoke.", KI, {"me": [2.6, 1.0, 10], "emo": [-2.2, .6, -5]}, [F("me", "happy"), F("emo", "blank"), F("me", "sus", "w1"), D("me", "look", "w2", turn=-30, nod=-10), D("emo", "look", "w2", turn=-25, nod=-10), F("me", "shock", "w3"), F("emo", "sus", "w3")],
     [S(0, ["emo", "me"], "medium", 0, amount=.12)], props=[smoke(-6.2, -3.4, 1.0, 0, 0), smoke(-2.0, -4.2, 1.6, 0, 1), smoke(1.6, -4.0, 2.0, .3, 2)])
FIRE = pr("pan_fire", -3.0, -8.0, 3.36, "fire")
beat("Baby me was making dinner.", KI, {"baby": [-5.6, -7.6, -12]}, pac() + [D("baby", "zmove", 0, pre=True, **{"from": 3.27, "to": 3.27, "dur": .1}), D("baby", "wear", 0, item="chef_hat"), D("baby", "hold", 0, item="spatula", face="joy"), F("baby", "joy"), D("baby", "hop", "w3"), D("baby", "hop", "w4+0.2")],
     [S(0, ["baby", "prop:fire"], "medium", 0, "chest", punch="w4")], props=[FIRE, smoke(-2.6, -7.2, 7.0, 0, 0), smoke(-3.6, -7.0, 6.4, .5, 2)], sfx=[["whoosh", 0, .9], ["whoosh", 1.0, .7]])
beat("\"Finn. Alexander...\"", KI, {"nana": [0, .8, 0]}, [F("nana", "angry"), PO("nana", "hips", 0, "furious", pre=True), F("nana", "furious", "w1"), PO("nana", "point", "w1", "scream")], [S(0, "nana", "medium", -8, "ground", kick=.05), S("w1-0.05", "nana", "close", 0, kick="w1")],
     signs=[shout("FINN", 0, "nana", hide="w1-0.05"), shout("ALEXANDER", "w1", "nana")])
beat("Old me was already running.", DW, {"old": [7.0, 1.2, 90]}, OLDW + [D("old", "run", 0, to=[-12.0, 1.6], stop=False), F("old", "scream")], [S(0, "old", "medium", 40, "chest", follow=True, amount=.06, pose_at=.15)], life=(2, 0), sfx=[["whoosh", 0, .8], ["ding", .5, .5], ["ding", 1.0, .5]])

cast = dict(me="finn", baby="finn_baby", emo="finn_emo", old="finn_old", mom="elena", bm="elena_baby", tm="elena_teen", om="elena_old", nana="nana_bea",
            cmom="coral", c1="cody", cb="cody", c3="cody", c4="cody", c5="cody", cold="old_walt", mmom="joy", **{"m%d" % i: "mayor_plum" for i in range(1, 7)})
scales = dict(baby=[.56, 1.3], bm=[.56, 1.3], emo=[.95, 1], tm=[.97, 1], cb=[.56, 1.3], c3=[.75, 1.1], c4=[1.08, 1], c5=[.88, 1], m2=[.56, 1.3], m3=[.75, 1.1], m5=[1.12, 1], m6=[.9, 1])
p = os.path.join(R, "bounce", "clips", "full_name")
want = open(os.path.join(p, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
json.dump(dict(title="Full Name", cast=cast, scales=scales, beats=B), open(os.path.join(p, "plan.json"), "w"), indent=1)
print(len(B), "beats")
