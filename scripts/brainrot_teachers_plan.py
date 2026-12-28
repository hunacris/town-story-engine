"""Writes the scene plan for "Dinga Dinga Dinga" -> bounce/clips/brainrot_teachers/plan.json"""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CLIP = os.path.join(R, "bounce", "clips", "brainrot_teachers")
TM = json.load(open(os.path.join(CLIP, "timings.json"))); B = []; K = [0]
RED, GOLD, GRN, BLU, ORG = "#ef4444", "#facc15", "#22c55e", "#38bdf8", "#f97316"
def D(who, do, at=0, **k):
    if do == "hold" and at == 0: k.setdefault("pre", True)
    return dict(who=who, do=do, at=at, **k)
def F(who, face, at=0): return D(who, "face", at, face=face)
def PO(who, pose, at=0.05, face=None, **k): return D(who, "pose", at, pose=pose, keep=True, **({"face": face} if face else {}), **k)
def S(at, on, az=0, size="medium", height="chest", **k): return dict(dict(at=at, on=on, size=size, height=height, az=az, world_az=True), **k)
def pr(prop, x=0, y=0, z=0, name=None, yaw=0, **k): return dict(prop=prop, name=name or prop, pos=[x, y, z], yaw=yaw, **k)
def fr(name, x, y, w, h, z=0): return dict(name=name, pos=[x, y, z], size=[w, 2, h])
def sign(text, show=0, over=None, pos=None, color=GOLD, sfx="ding", **k):
    d = dict(text=text, show=show, color=color, sfx=sfx, **k)
    if over: d["over"] = over
    if pos: d["pos"] = pos
    return d
wear = lambda who, item, at=0, **k: D(who, "wear", at, item=item, **k)
CL, HALL, HOME, OUT, BED, BATH, LIV = "classroom", "school_hall", "driveway", "school_front", "bedroom", "bathroom", "living_room"
def beat(text, set_, place, do, shots, props=(), life=(0, 0), **k):
    """props may be a function of w(n) = seconds from the beat start to word n (w(None) = its length)."""
    n = len(text.split()); t = [x[0] for x in TM["times"][K[0]:K[0] + n + 1]]
    if len(t) == n: t.append(TM["duration"])
    t0 = t[0] if K[0] else 0.0; w = lambda i: t[n if i is None else i] - t0
    if callable(props): props = props(w)
    K[0] += n; B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, props=list(props), life=list(life), **k))
def stomp(x0, y0, x1, y1, t0, t1, yaw, step=.34, up=.55, z=0, rock=5):
    """Path keys: a heavy waddle from a to b, landing every `step` seconds."""
    n = max(1, round((t1 - t0) / step)); out = [[0, x0, y0, yaw, z, 0]] if t0 > 0 else []
    for i in range(n * 4 + 1):
        u = i / (n * 4); ph = (i % 4) / 4; h = up * 4 * ph * (1 - ph); s = 1 if (i // 4) % 2 else -1
        out.append([round(t0 + (t1 - t0) * u, 3), round(x0 + (x1 - x0) * u, 3), round(y0 + (y1 - y0) * u, 3), yaw + s * rock * (1 if ph else 0), round(z + h, 3), 0])
    return out
def hops(x, y, yaw, ts, h=1.1, d=.26, z=0):
    out = [[0, x, y, yaw, z, 0]]
    for t in ts:
        for u in (0, .25, .5, .75, 1): out.append([round(max(0.01, t - d + d * u), 3), x, y, yaw, round(z + h * 4 * u * (1 - u), 3), 0])
    return out
def din(kind, x=0, y=0, yaw=0, z=0, **k): return pr("dinga_" + kind, x, y, z, k.pop("name", "dinga"), yaw, **k)
BOX = lambda x=0, y=0, w=6.4, h=7.8: fr("bell", x, y, w, h)
TOLL = lambda *ts: [["bell_toll", t, 1.0] for t in ts]
THUD = lambda *ts: [["punch", t, .6] for t in ts]
def leaf(x, y, keys): return pr("home_leaf", x, y, 0, "door", yaw=keys[0][1], path=[[t, x, y, a, 0, 0] for t, a in keys])

# ---- the rule
beat("In this town, if you miss attendance,", OUT, {"kid": [-21, 1.4, -90]}, [D("kid", "run", 0, to=[12, 1.4], stop=False), F("kid", "scream")],
     [S(0, "kid", -38, size="wide", follow=True, amount=.05, kick=.3)], lambda w: [din("up", -26, -.2, -60, path=stomp(-26.0, -.4, 3.0, -.4, 0, w(None), -62, .3, .8))], sfx=[["whoosh", 0, 1.0]] + THUD(.3, .6, .9, 1.2, 1.5) + TOLL(.02))
beat("your teacher walks to your house.", HOME, {}, [], [S(0, "prop:arrive", 0, punch="w3")],
     lambda w: [din("idle", -4, -1.4, -40, path=stomp(-3.6, -1.4, -.2, -1.0, 0, w(None), -36, .32, .6)), pr("door_wall_home", 4.4, -4.2, 0, "frame"), pr("home_leaf", 2.3, -4.2, 0, "door")],
     frames=[fr("arrive", .6, -2, 9.6, 9.0)], sfx=THUD(.32, .64, .96, 1.28, 1.6), not_shown={"walks": "Dinga prop walks along a path"})
beat("And our teacher is Dinga Dinga Dinga Campanone.", CL, {"os": [4.0, 1.4, 35], "maya": [-4.0, 1.4, -35]}, [F("os", "worried"), F("maya", "worried"), D("os", "shock", "w4"), D("maya", "shock", "w5")],
     [S(0, ["os", "prop:bell", "maya"], 0, punch="w4"), S("w6-0.03", "prop:bell", 0, height="shoulder", punch="w7")],
     lambda w: [din("list", 0, -2, 0, path=hops(0, -2, 0, [w(4), w(5), w(6)]))], frames=[BOX(0, -2)], sfx=TOLL("w4", "w5", "w6") + THUD("w4", "w5", "w6"))
beat("He's a giant school bell. With a wooden spoon.", CL, {"os": [-3.9, -.6, -20]}, [F("os", "shock"), D("os", "look", "w1", turn=30, nod=-18), F("os", "terror", "w5"), PO("os", "hands_on_head", "w7", "terror")],
     [S(0, "prop:duo", 0, amount=.3), S("w5-0.03", "prop:raise", 0, kick="w7")],
     lambda w: [din("idle", .6, -2, 0, hide=w(5) - .03), din("up", .6, -2, 0, name="spoon", show=w(5) - .03, path=[[0, .6, -2, 25, 0, 0], [w(7) - .15, .6, -2, 25, 0, 0], [w(7), .6, -2, 0, 0, 0]])],
     frames=[fr("duo", -.7, -2, 8.2, 8.4), fr("raise", .3, -2, 7.0, 11.0)], sfx=[["whoosh", "w7-0.1", .9]] + TOLL("w4"), not_shown={"bell": "Dinga is the bell"})
beat("Professoressa Lasagnella teaches maths. She's a lasagna.", CL, {}, [], [S(0, "prop:lesson", 0, amount=.2), S("w4-0.03", "prop:prof", 0, height="shoulder", amount=.7, punch="w6")],
     lambda w: [pr("lasagnella", 1.0, .3, 0, "lasagna", path=hops(1.0, .3, -8, [w(1), w(3), w(6)], .5)), pr("maths_board", -.6, -3.4, 0, "maths board")],
     frames=[fr("lesson", 0, -1, 9.4, 9.2), fr("prof", 1.0, .3, 5.0, 7.0)], sfx=[["cloth", "w1", .8], ["boing", "w6", .5]])
beat("Nobody has ever passed.", CL, {"toby": [4.0, .4, 15], "luna": [-4.0, .4, -15]}, [F("toby", "sob"), F("luna", "sob"), PO("toby", "hands_on_head", .1, "sob"), PO("luna", "hands_on_face", "w2", "sob")],
     [S(0, ["toby", "prop:paper", "luna"], 0, amount=.2, punch="w3")], lambda w: [pr("f_paper", 0, -1.0, .6, "paper")], sfx=[["ui_error", "w3", 1.0]])
beat("The gym teacher is a flamingo on a moped.", OUT, {}, [], [S(0, "prop:skid", 0, amount=.1, kick="w4"), S("w5-0.03", "prop:rider", 0, amount=.5, punch="w8")],
     lambda w: [pr("flamingo_moped", -14, 0, 0, "flamingo", path=[[0, -4.6, -.6, -84, 0, 0], [w(3), -1.4, -.2, -80, 0, 0], [w(4), 0, 0, -48, 0, 0], [w(5), .2, 0, -30, .25, -6], [w(5) + .15, .2, 0, -30, 0, 0], [w(None), .2, 0, -26, 0, 0]])],
     frames=[fr("skid", 0, 0, 7.4, 8.6), fr("rider", .2, 0, 4.4, 8.2)], life=(0, 0), sfx=[["whoosh", 0, 1.0], ["ui_scratch", "w4", .8]], not_shown={"moped": "he rides it"})
beat("We're all very fast now.", OUT, {"me": [-8.2, 1.8, -90], "toby": [-6.0, .8, -90], "luna": [-10.6, 2.4, -90]}, [D(w, "scurry", 0, to=[x, y], stop=False) for w, x, y in (("me", 14, 1.8), ("toby", 16.2, .8), ("luna", 10.5, 2.2))] + [F(w, "terror") for w in ("me", "toby", "luna")],
     [S(0, "me", -40, size="wide", follow=True, amount=.05)], lambda w: [pr("flamingo_moped", -19, 1.2, 0, "flamingo", path=[[0, -15.4, 1.0, -84, 0, 0], [.18, -14.6, 1.0, -84, 0, 0], [w(None), -14.6 + 14.3 * (w(None) - .18), 1.0, -84, 0, 0]])], life=(0, 0), sfx=[["whoosh", 0, 1.0]])
# ---- how it works
beat("But nobody messes with Dinga Dinga.", HALL, {"toby": [4.2, -.2, 40], "luna": [-4.2, -.2, -40]}, [F("toby", "terror"), F("luna", "terror"), D("toby", "backwards", 0, dist=.8, dur=.6), D("luna", "backwards", 0, dist=.8, dur=.6), PO("toby", "hands_on_head", "w4", "terror"), PO("luna", "hands_on_face", "w5", "terror")],
     [S(0, "prop:hallbox", 0, height="ground", punch="w4")], lambda w: [din("idle", 0, -4, 0, path=stomp(0, -4.8, 0, -.7, 0, w(5) + .1, 0, .32, .6))], frames=[fr("hallbox", 0, -.6, 9.8, 8.8)], sfx=THUD(.32, .64, .96, 1.28) + TOLL("w4"))
beat("He calls your name three times.", CL, {}, [], [S(0, "prop:bell", 0, height="shoulder", amount=.4), S("w4-0.03", "prop:bell", 0, height="shoulder", size="medium", punch="w5")],
     lambda w: [din("yell", 0, -1, 0, path=hops(0, -1, 0, [w(1), w(3), w(5)], .5))], frames=[BOX(0, -1, 6.8, 9.6)], signs=[sign("1", "w1", pos=[2.4, -.8, 8.5], hide="w3"), sign("2", "w3", pos=[0, -.8, 8.8], hide="w5"), sign("3", "w5", pos=[-2.4, -.8, 8.5], color=RED)])
beat("If you don't say \"here,\" he picks up the spoon.", CL, {"kid": [-3.6, 1.3, -30]}, [F("kid", "worried"), PO("kid", {"arms.swing": (140, 140), "arms.twist": (34, 34)}, "w2", "worried"), F("kid", "terror", "w6"), D("kid", "shock", "w6")],
     [S(0, "kid", -20, amount=.4), S("w5-0.03", "prop:raise", 0, height="ground", kick="w9")],
     lambda w: [din("list", .4, -1.6, 0, hide=w(7)), din("up", .4, -1.6, 0, name="spoon", show=w(7))], frames=[fr("raise", -.6, -1, 8.4, 11.0)], sfx=[["rise", "w5", .7], ["whoosh", "w7", 1.0]] + TOLL("w9"))
WC = dict(x=5.6, y=-5.9, yaw=0, h=1.7)
beat("Last week, Toby was in the bathroom.", BATH, {"toby": [5.6, -5.9, 0]}, [D("toby", "sit", on=WC, pre=True), F("toby", "happy"), D("toby", "look", .1, turn=14), F("toby", "shock", "w5"), D("toby", "look", "w5", turn=-24)], [S(0, "toby", 0, amount=.3, punch="w5")], [pr("toilet", 5.6, -6.0, 0, "bathroom")], sfx=TOLL("w5"))
beat("Now Toby only says \"ding.\"", CL, {"toby": [1.2, 0, 0], "luna": [-3.4, .5, -40]}, [F("toby", "dizzy"), F("luna", "worried"), PO("toby", {"arms.swing": (60, 60), "head.tilt": 16}, .05, "dizzy"), PO("toby", {"arms.swing": (60, 60), "head.tilt": -16}, "w2", "dizzy"), PO("toby", {"arms.swing": (168, 168), "head.tilt": 0}, "w4", "joy"), F("luna", "shock", "w4")],
     [S(0, ["toby", "luna"], 0, amount=.2), S("w3-0.03", "toby", 0, punch="w4")], signs=[sign("DING!", "w4", over="toby", z=7.2, size=.8, sfx="ui_pop")], sfx=TOLL("w4"))
beat("And one more rule. Attendance counts for everybody.", CL, {"maya": [0, .6, 0], "os": [3.6, -1.6, 0], "kid": [-3.6, -1.6, 0]}, [F("maya", "talk"), PO("maya", {"rarm.swing": 165, "rarm.raise": -4}, .05, "smug"), F("os", "happy"), F("kid", "happy")] + [PO(w, "both_arms_up", "w%d%+.2f" % (5, .1 * i), "joy") for i, w in enumerate(("maya", "os", "kid"))],
     [S(0, "maya", 6, punch="w3"), S("w4-0.03", ["maya", "os", "kid"], 0, punch="w6")], signs=[sign("RULE 2", "w1", over="maya", z=6.7, size=.6, hide="w4-0.05"), sign("HERE!", "w5", pos=[0, -1.6, 7.6], color=GRN)])
beat("Even teachers.", HALL, {}, [], [S(0, "prop:staff", 0, amount=.15, punch="w1")], lambda w: [pr("lasagnella", 2.7, 0, 0, "lasagna", yaw=10, path=hops(2.7, 0, 10, [w(1)], .7)), pr("flamingo_moped", -2.5, 0, 0, "flamingo", yaw=-28)],
     frames=[fr("staff", .3, 0, 9.6, 9.0)], signs=[sign("HERE!", "w1", pos=[2.7, .4, 9.0], size=.6, color=GRN), sign("HERE!", "w1+0.2", pos=[-2.5, .4, 9.0], size=.6, color=GRN)], life=(1, 1))
# ---- Monday
BS = {"me": [-5.9, -3.0, -90]}
beat("So, Monday. I'm Finn.", BED, BS, [D("me", "sleep", 0, on="bed", pre=True)], [S(0, "me", -24, height="high", amount=.3)], signs=[sign("8:59", "w1", pos=[-8.3, -4.6, 6.2], size=.58, color=RED, sfx="ui_pop")])
beat("I wake up late.", BED, BS, [D("me", "sit", on="bed", pre=True), F("me", "dizzy"), F("me", "shock", "w3"), D("me", "shock", "w3"), PO("me", "hands_on_head", "w3+0.15", "terror")], [S(0, "me", -80, punch="w3")], sfx=[["fire_alarm", 0, .35]])
beat("Luna texts me.", BED, {"me": [1.5, 0, 10]}, [D("me", "hold", 0, item="phone"), PO("me", {"rarm.swing": 100, "rarm.twist": 24, "head.nod": 10}, 0, "worried", pre=True), F("me", "worried"), D("me", "look", .1, nod=14)], [S(0, "me", 6, amount=.4)], sfx=[["ui_confirm", .1, 1.0]])
beat("\"Bro, he's on the F's.\"", BED, {}, [], [S(0, "prop:phone", 0, amount=.4, punch="w4")], [pr("luna_text", 0, -1, .3, "phone")], sfx=[["ui_pop", 0, 1.0], ["ui_pop", "w1", 1.0]])
beat("Then, from very far away, I hear it.", BED, {"me": [0, 0, 0]}, [F("me", "sus"), PO("me", {"rarm.swing": 150, "rarm.raise": -20, "head.tilt": 12}, "w3", "sus"), F("me", "terror", "w6"), D("me", "look", "w1", turn=25)], [S(0, "me", 10, amount=.3), S("w5-0.03", "me", -8, size="close", amount=.6)], sfx=[["rise", "w4", .5]])
CALL = lambda n, x, s: beat("\"Finn.\"", CL, {}, [], [S(0, "prop:bell", 0, height="shoulder", kick=.05, amount=.6)], lambda w: [din("yell", 0, -1, 0, path=hops(0, -1, 0, [.18], .5, .16))], frames=[BOX(0, -1, 5.6 - s, 9.4 - 2 * s, )], signs=[sign("%d/3" % n, 0, pos=[0, -.8, 8.5 - s * .4], size=.8, color=x)], sfx=TOLL(0))
CALL(1, GOLD, 0)
beat("I scream \"HERE!\"", BED, {"me": [0, 0, 0]}, [F("me", "worried"), PO("me", {"arms.swing": (140, 140), "arms.twist": (20, 20), "head.nod": -14}, "w1", "scream"), F("me", "scream", "w1")], [S(0, "me", 0, amount=.6, punch="w2")], signs=[sign("HERE!", "w2", over="me", z=6.9, size=.9, color=GRN)])
beat("Wrong building.", HOME, {"me": [0, 2, 0]}, [F("me", "sad"), PO("me", "facepalm", "w1", "pain")], [S(0, "me", 0, size="wide", amount=.1, punch="w1")], signs=[sign("SCHOOL: 2 MILES", "w0", over="me", z=7.2, size=.42, color=ORG, sfx="ui_error")])
CALL(2, ORG, .4)
beat("I'm hopping downstairs in one sock.", LIV, {"me": [2.4, .6, 40]}, [wear("me", "striped_sock"), F("me", "terror"), PO("me", {"arms.swing": (120, 120), "arms.raise": (30, 30)}, 0, "terror", pre=True)] + [D("me", "jump", t, dx=-1.0, dy=0, height=1.2) for t in (.05, "w2+0.1", "w4")] + [D("me", "turn", "w5", yaw=0)], [S(0, "prop:hopbox", 0, amount=.1, punch="w5")],
     frames=[fr("hopbox", .8, .6, 8.4, 7.6)], sfx=[["boing", .05, .4], ["boing", "w2+0.1", .4], ["boing", "w4", .4]], not_shown={"stairs": "he hops across the living room, straight off the stairs"})
CALL(3, RED, .8)
IN = {"me": [-1.5, .5, 0]}
beat("Silence. Then...", LIV, IN, [wear("me", "striped_sock"), F("me", "blank"), D("me", "look", .3, turn=22), F("me", "worried", "w1"), D("me", "look", "w1", turn=-20)], [S(0, "me", 0, amount=.5), S("w1-0.03", "me", 12, size="close", amount=.5)])
STREET = lambda w: [pr("street_on", x, y, 0, "glow") for x, y in ((6.2, -4), (-6.2, -4))]
beat("ding. Ding. Ding.", HOME, {}, [], [S(0, "prop:march", 0, height="ground", amount=.2, punch="w2")], lambda w: STREET(w) + [din("idle", 0, -9, 0, path=stomp(0, -9, 0, 1.4, 0, w(None), 0, w(1) / 2, .7))], frames=[fr("march", 0, -1, 8.8, 9.0)], look="dusk", sfx=TOLL(0, "w1", "w2") + THUD(0, "w1", "w2"))
# ---- the barricade
DX, DY = 2.9, -6.9
SHUT = leaf(DX, DY, [(0, 0)]); LOCK = pr("padlock", 5.9, DY + .7, 2.6, "lock", scale=.6)
FC = fr("doorbox", 4.6, -5, 9.4, 9.0)
beat("I lock the door.", LIV, {"me": [1.9, -3.6, -160]}, [wear("me", "striped_sock"), F("me", "terror"), D("me", "turn", "w3", yaw=-20), PO("me", {"arms.swing": (90, 90)}, 0, "terror", pre=True), PO("me", "both_arms_up", "w3+0.1", "joy")], [S(0, "prop:doorbox", 0, kick="w1")],
     lambda w: [SHUT, pr("padlock", 5.9, DY + .7, 2.6, "lock", scale=.6, show=w(1) - .15, path=[[w(1) - .15, 5.9, DY + 1.3, 0, 7, 0, .8], [w(1), 5.9, DY + .7, 0, 2.6, 0, .6], [w(1) + .08, 5.9, DY + .7, 0, 2.9, 6, .6], [w(1) + .16, 5.9, DY + .7, 0, 2.6, 0, .6]])], frames=[FC], sfx=[["metal_heavy", "w1", 1.0]])
COU = pr("big_couch", 5.0, -4.7, 0, "couch"); FRI = pr("big_fridge", 6.6, -2.5, 0, "fridge", yaw=-6)
beat("I push the couch against it.", LIV, {"me": [-3.6, -2.6, -90]}, [wear("me", "striped_sock"), F("me", "pain"), PO("me", {"arms.swing": (88, 88), "torso.pitch": 14}, 0, "pain", pre=True), D("me", "walk", 0, to=[-.9, -2.6], stop=True)], [S(0, "prop:doorbox", 0, amount=.15, kick="w4")],
     lambda w: [SHUT, LOCK, pr("big_couch", 1.6, -4.7, 0, "couch", path=[[0, 1.8, -4.3, 0, 0, 0], [w(4), 5.0, -4.7, 0, 0, 0], [w(4) + .1, 4.9, -4.7, 3, .15, 0], [w(4) + .2, 5.0, -4.7, 0, 0, 0]])], frames=[fr("doorbox", 1.5, -4, 13.2, 9.2)], sfx=[["ui_scratch", .1, .8], ["ui_scratch", .6, .8], ["punch", "w4", 1.0]])
beat("Then the fridge.", LIV, {"me": [-.2, -.8, -40]}, [wear("me", "striped_sock"), F("me", "grin"), PO("me", "hips", "w2", "grin")], [S(0, "prop:doorbox", 0, kick="w2")],
     lambda w: [SHUT, COU, pr("big_fridge", 6.4, -2.2, 0, "fridge", path=[[0, 5.2, -2.2, 14, 6.5, 0], [w(2), 5.2, -2.2, -4, 0, 0], [w(2) + .08, 5.2, -2.2, -8, .4, 0], [w(2) + .18, 5.2, -2.2, -4, 0, 0]])], frames=[fr("doorbox", 3.2, -2, 9.8, 9.0)], sfx=[["punch", "w2", 1.0], ["metal_heavy", "w2", 1.0]])
FR2 = pr("big_fridge", 6.6, -2.4, 0, "fridge", yaw=-4)
beat("Then my grandma.", LIV, {"nana": [-3.0, -.6, -90], "me": [-5.2, -.6, -90]}, [wear("me", "striped_sock"), D("nana", "slide", .05, dist=5.2, dur=.9), F("nana", "blank"), F("me", "pain"), PO("me", {"arms.swing": (88, 88), "torso.pitch": 14}, 0, "pain", pre=True), D("me", "walk", .05, to=[-.2, -.6], stop=True)],
     [S(0, "prop:doorbox", 0, amount=.1, punch="w2")], [SHUT, COU, FR2], frames=[fr("doorbox", 1.2, -2, 12.6, 9.0)], sfx=[["ui_scratch", .1, .8], ["ui_scratch", .5, .8]] + THUD("w2"))
beat("She's fine with it.", LIV, {"nana": [2.4, -.6, 0]}, [F("nana", "happy"), D("nana", "wave", "w1", face="joy")], [S(0, "nana", 0, amount=.4, punch="w1")], [SHUT, COU, FR2])
# ---- he comes
beat("Ding. The street lights go out.", HOME, {}, [], [S(0, "prop:march", 0, amount=.2, kick="w4")],
     lambda w: [pr("street_on", x, y, 0, "glow", hide=w(4) + d) for x, y, d in ((5.2, -3, 0), (-5.2, -3, .25))] + [pr("street_off", x, y, 0, "off", show=w(4) + d) for x, y, d in ((5.2, -3, 0), (-5.2, -3, .25))] + [din("idle", 0, -8, 0, path=stomp(0, -8, 0, .5, 0, w(4), 0, .4, .6))],
     frames=[fr("march", 0, -2, 11.2, 10.4)], look="dusk", sfx=TOLL(0) + [["ui_drop", "w4", 1.0], ["ui_drop", "w4+0.25", 1.0]])
beat("Ding. My dog packs a suitcase.", LIV, {}, [], [S(0, "prop:dogbox", 0, amount=.15, punch="w5")], lambda w: [pr("suitcase", -5.6, .3, 0, "suitcase", path=hops(-5.6, .3, 10, [w(3), w(5)], .8))],
     turkeys=[dict(id="dog", style="dog", scale=1.0, at=[-2.6, .2, 35], pecks=["w3", "w4", "w5"])], frames=[fr("dogbox", -4.1, .3, 7.6, 5.4)], sfx=TOLL(0) + [["cloth", "w3", 1.0], ["cloth", "w5", 1.0]], not_shown={"dog": "the dog creature"})
beat("Ding. He's on the porch.", HOME, {}, [], [S(0, "prop:porch", 0, height="ground", amount=.7, punch="w4")], lambda w: [pr("door_wall_home", 0, -3.4, 0, "porch wall"), pr("home_leaf", -2.1, -3.4, 0, "door"), din("idle", 0, .3, 0, path=hops(0, .3, 0, [.1], .8, .1))],
     frames=[fr("porch", 0, -.6, 7.6, 8.8)], look="dusk", sfx=TOLL(0) + THUD(.1))
beat("And my mom lets him in.", LIV, {"mom": [.9, -3.6, -35]}, [F("mom", "happy"), D("mom", "wave", "w3", face="joy")], [S(0, "prop:doorbox", 0, punch="w3+0.2")],
     lambda w: [leaf(DX, DY, [(0, 0), (w(2), 0), (w(3) + .15, -100)]), din("idle", 5, -10.5, 0, path=stomp(5, -10.6, 5, -4.4, w(3), w(None), 0, .3, .4))], frames=[fr("doorbox", 3.6, -4.5, 9.4, 8.8)], sfx=[["door_open", "w2", 1.0]] + TOLL("w5"))
beat("\"Oh! You must be Finn's teacher!\"", LIV, {"mom": [-1.6, -.6, -25]}, [F("mom", "joy"), PO("mom", {"arms.swing": (92, 92), "arms.twist": (34, 34)}, 0, "joy", pre=True), PO("mom", "both_arms_up", "w3", "joy")], [S(0, "mom", -8, amount=.3), S("w3-0.03", ["mom", "prop:dinga"], 0, punch="w5")],
     [din("idle", 3.0, -1.2, 25), leaf(DX, DY, [(0, -100)])])
beat("MOM.", LIV, {"me": [-3, 1, 0]}, [wear("me", "striped_sock"), F("me", "scream"), PO("me", "hands_on_head", 0, "scream", pre=True)], [S(0, "me", 0, size="close", kick=.05, amount=.7)], sfx=[["ui_error", 0, 1.0]])
C2 = pr("big_couch", -3.6, -3.4, 0, "couch")
beat("Now he's on our couch, crying at my baby photos.", LIV, {"mom": [-7.1, -2.9, 0], "me": [2.9, .4, 45]}, [D("mom", "sit", on=dict(x=-7.1, y=-2.9, yaw=0, h=1.9), pre=True), F("mom", "joy"), D("mom", "look", .1, turn=-20), wear("me", "striped_sock"), F("me", "blank"), PO("me", "arms_crossed", "w5", "sus")],
     [S(0, "prop:sofa", 0, amount=.2), S("w5-0.03", "prop:weep", 0, height="shoulder", amount=.4, punch="w9")], [C2, din("cry", -2.4, -2.9, 0, z=.45), pr("baby_photo", -2.4, -.05, 2.0, "baby photos", yaw=0, scale=.62)],
     frames=[fr("sofa", -3.4, -2, 11.0, 8.4), fr("weep", -2.4, -1, 5.4, 7.6)], sfx=[["ui_drop", "w4", .6], ["ui_drop", "w5", .6]], not_shown={"crying": "Dinga has tears", "photos": "he holds the baby photo prop"})
beat("Then he stands up. The spoon goes up.", LIV, {"me": [.9, 1.2, 25]}, [wear("me", "striped_sock"), F("me", "worried"), F("me", "terror", "w4"), D("me", "backwards", "w4", dist=.9, dur=.5), PO("me", "hands_on_head", "w7", "scream")], [S(0, "prop:rise", 0, height="ground", amount=.2), S("w4-0.03", "prop:rise", 0, height="ground", kick="w7")],
     lambda w: [C2, din("list", -3.2, -.6, -12, path=[[0, -3.2, -2.2, -12, .4, 0], [w(3), -3.2, -.6, -12, 0, 0]], hide=w(6)), din("up", -3.2, -.6, -12, name="spoon", show=w(6))], frames=[fr("rise", -1.6, -.4, 8.8, 11.0)], sfx=THUD("w3") + [["whoosh", "w6", 1.0]] + TOLL("w7"))
beat("And that's when I see his clipboard.", LIV, {"me": [0, 0, 0]}, [wear("me", "striped_sock"), F("me", "terror"), PO("me", "hands_on_head", 0, "terror", pre=True), F("me", "sus", "w3"), PO("me", "neutral", "w3", "sus"), D("me", "look", "w4", turn=18, nod=-8), F("me", "shock", "w6")], [S(0, "me", 0, amount=.4), S("w5-0.03", "prop:clip", 0, height="shoulder", amount=.5)],
     [din("list", -5.6, -2.4, 0)], frames=[fr("clip", -6.6, -1.4, 4.6, 6.2, .9)], not_shown={"clipboard": "it is in Dinga's hand"})
beat("The last name on the list... is his.", LIV, {}, [], [S(0, "prop:list", 0, amount=.2), S("w6-0.03", "prop:zoom", 0, amount=.1)], [pr("name_list", 0, -1, .2, "list")], frames=[fr("zoom", 0, -1, 7.4, 7.0, .2)], sfx=[["ui_question", "w2", .6], ["sparkle", "w6", 1.0]])
beat("So I grab it.", LIV, {"me": [0, 0, 0]}, [wear("me", "striped_sock"), D("me", "hold", "w2", item="clipboard"), F("me", "smug"), F("me", "evil", "w2")], [S(0, "me", 0, punch="w2")], sfx=[["cloth", "w2", 1.0], ["whoosh", "w2-0.1", .7]])
MEQ = {"me": [3.0, .8, 28]}; HM = [wear("me", "striped_sock"), D("me", "hold", 0, item="clipboard")]
DUO = fr("standoff", .2, -.4, 9.4, 8.6)
beat("\"Dinga?\" He freezes.", LIV, MEQ, HM + [F("me", "evil")], [S(0, "me", 14, amount=.3), S("w1-0.03", "prop:standoff", 0, kick="w2")], lambda w: [din("up", -2.4, -.8, -14, hide=w(2)), din("shock", -2.4, -.8, -14, name="dinga2", show=w(2))], frames=[DUO], signs=[sign("1/3", 0, over="me", z=6.6, size=.55, hide="w1-0.04")], sfx=TOLL("w2"))
beat("\"Dinga?\" His eye twitches.", LIV, MEQ, HM + [F("me", "evil")], [S(0, "me", 14, amount=.3), S("w1-0.03", "prop:face", -6, height="shoulder", amount=.5, punch="w3")], lambda w: [din("shock", -2.4, -.8, -8, hide=w(3)), din("twitch", -2.4, -.8, -8, name="dinga2", show=w(3), path=[[w(3) + i * .06, -2.4 + (.07 if i % 2 else -.07), -.8, -8, 0, 0] for i in range(12)])],
     frames=[fr("face", -2.4, -.8, 3.9, 3.8, 2.9)], signs=[sign("2/3", 0, over="me", z=6.6, size=.55, color=ORG, hide="w1-0.04")], sfx=[["metal", "w3", .7], ["metal", "w3+0.2", .7]])
beat("\"Dinga?\"", LIV, MEQ, HM + [F("me", "evil"), PO("me", {"torso.pitch": 8}, .05, "evil")], [S(0, "me", 20, size="close", amount=.8)], signs=[sign("3/3", 0, over="me", z=6.4, size=.45, color=RED)], sfx=[["rise", 0, .9]])
beat("He never said \"here.\"", LIV, {}, [], [S(0, "prop:gone", 0, amount=.3, kick="w3")], [din("shock", 0, -.6, 0)], frames=[fr("gone", 0, -.6, 7.2, 9.4)], signs=[sign("ABSENT", "w3", pos=[0, 0, 8.4], size=.95, color=RED, sfx="thud")], sfx=TOLL("w3"))
beat("So now he has to walk to his own house.", HOME, {}, [], [S(0, "prop:lonely", 0, amount=.1)], lambda w: [din("sad", -4, 0, -40, path=stomp(-2.2, 0, 1.6, 0, 0, w(None), -42, .42, .35))], frames=[fr("lonely", 0, 0, 9.4, 8.6)], sfx=THUD(.4, .85, 1.25, 1.7), not_shown={"walk": "Dinga prop walks along a path"})
HK = lambda: [pr("dinga_house", 0, -3.6, 0, "house"), din("sad", -1.4, -.6, 32)]
beat("He's been knocking for nine days.", HOME, {}, [], [S(0, "prop:front", 0, amount=.3, punch="w4")], lambda w: HK()[:1] + [din("sad", -1.4, -.6, 32, path=[[t, -1.4, -.6, 32 + a, 0, 0] for i in range(6) for t, a in ((i * .33, 0), (i * .33 + .14, 9))])], frames=[fr("front", -.3, -2, 8.4, 9.8)], look="dusk", signs=[sign("DAY 9", "w4", pos=[1.9, .4, 6.3], size=.4, color=ORG)], sfx=[["wood_knock", i * .33 + .14, 1.0] for i in range(6)])
beat("Nobody's home.", HOME, {}, [], [S(0, "prop:front", 0, amount=.6)], HK() + [pr("cobweb", -2.2, -3.0, 7.2, "web")], frames=[fr("front", -1.0, -1.4, 6.0, 8.0)], look="dusk", sfx=[["ui_drop", "w1", .8]])
beat("Today we got a substitute.", CL, {"toby": [3.9, .8, 35], "luna": [-3.9, .8, -35]}, [F("toby", "shock"), F("luna", "shock"), D("toby", "shock", "w4"), D("luna", "shock", "w4+0.1")], [S(0, ["toby", "prop:substitute", "luna"], 0, punch="w4")], lambda w: [pr("sub_teacher", 0, -2, 0, "substitute", path=hops(0, -2, 0, [w(2), w(4)], .9))], sfx=THUD("w2", "w4"))
beat("He's starting attendance right now.", CL, {}, [], [S(0, "prop:substitute", 0, height="shoulder", amount=.5, punch="w3")], lambda w: [pr("sub_teacher", 0, -1, 0, "substitute", path=hops(0, -1, 0, [w(2)], .5))], signs=[sign("FINN?", "w2", pos=[0, -.6, 7.8], size=.8, color=RED)])
beat("And I'm in the bathroom.", BATH, {"me": [5.6, -5.9, 0]}, [D("me", "sit", on=WC, pre=True), F("me", "blank"), F("me", "terror", "w4"), D("me", "look", .1, turn=16), D("me", "look", "w4", turn=0), PO("me", {"arms.swing": (172, 172), "arms.raise": (8, 8)}, "w4", "terror")], [S(0, "me", 0, amount=.8, punch="w4")], [pr("toilet", 5.6, -6.0, 0, "bathroom")], sfx=TOLL("w4"))

cast = dict(me="finn", toby="toby", luna="luna", kid="cody", os="oscar", maya="sunny", mom="elena", nana="nana_bea")
want = open(os.path.join(CLIP, "script.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
for q in (os.path.join(CLIP, "plan.json"), os.path.join(R, "scripts", "brainrot_teachers_plan.json")): json.dump(dict(title="Dinga Dinga Dinga", caption_y=.76, cast=cast, beats=B), open(q, "w"), indent=1)
print(len(B), "beats")
