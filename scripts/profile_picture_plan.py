"""Writes the scene plan for "No Profile Picture" -> bounce/clips/profile_picture/plan.json"""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = []
def D(who, do, at=0, **k): return dict(who=who, do=do, at=at, **k)
def S(at, on, size="medium", az=0, height="chest", **k):
    if isinstance(on, (list, dict)) or (isinstance(on, str) and on.startswith("prop:")): k.setdefault("world_az", True)
    return dict(at=at, on=on, size=size, height=height, az=az, **k)
def card(n, x, y=-1.6, show=None, hide=None, z=0.25, name=None, yaw=0, scale=1.0, drop=True):
    """A profile-picture card; drops in from above when it shows."""
    p = dict(prop="pfp_" + n, name=name or "picture", pos=[x, y, z], yaw=yaw, scale=scale)
    if show is not None:
        p["show"] = show
        if drop:
            off = lambda d: "%s+%.2f" % (show, d) if isinstance(show, str) and "+" not in show and "-" not in show else show
            if isinstance(show, str) and off(0) != show:
                p["path"] = [[0, x, y, yaw, z + 7], [off(0), x, y, yaw, z + 7], [off(.16), x, y, yaw, z], [off(.22), x, y, yaw, z + .5], [off(.3), x, y, yaw, z]]
    if hide is not None: p["hide"] = hide
    return p
def fly(n, keys, show=0, hide=None, name=None, scale=1.0):
    p = dict(prop="pfp_" + n, name=name or n + " picture", pos=[keys[0][1], keys[0][2], keys[0][4]], path=keys, show=show, scale=scale)
    if hide is not None: p["hide"] = hide
    return p
def sign(text, show=0, over=None, pos=None, color="#facc15", sfx="ding", **k):
    d = dict(text=text, show=show, color=color, sfx=sfx, **k)
    if over: d["over"] = over
    if pos: d["pos"] = pos
    return d
def beat(text, set_, place, do, shots, life=(0, 0), **k):
    B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))
VS = "#ef4444"

# 0-4 the rule and the world
beat("In this town, you turn into your profile picture. Forever.", "school_front",
     {"blaze": [-6.5, 0.6, -90], "daisy": [5.8, 0.4, 40]},
     [D("blaze", "run", 0, to=[-0.6, 0.6], stop=True), D("blaze", "face", 0, face="joy"), D("blaze", "turn", "w2", yaw=-10),
      D("blaze", "shock", "w3"), D("blaze", "turkey", "w5", id="t"), D("daisy", "shock", "w5+0.1"),
      D("daisy", "pose", "w9", pose="hands_on_head", face="scream")],
     [S(0, "blaze", "medium", 25, follow=True), S("w3", ["blaze", "prop:picture"], "medium", 0),
      S("w5+0.35", {"x": -0.6, "y": 0.6}, "medium", 12), S("w7", ["blaze", "prop:picture"], "medium", -8), S("w9", "daisy", "close", -5)],
     life=(2, 0), turkeys=[dict(id="t", style="turkey", scale=1.0, at=[-0.6, 0.6, -10], show="w5", pecks=["w7", "w9"])],
     props=[card("turkey", 3.4, -1.8, "w2")], sfx=[["whoosh", 0, .7], ["thud", "w2+0.16", .8]])
beat("Grandma tried to take a selfie, but a pigeon got in the way.", "park", {"grandma": [0, 0, 0]},
     [D("grandma", "face", 0, face="happy"), D("grandma", "hold", 0, item="phone"), D("grandma", "pose", "w1", pose="flex_r", face="joy"),
      D("grandma", "selfie", "w5-0.1", sink=0, face="joy", flash=.2), D("grandma", "selfie", "w10", sink=0, face="shock", flash=.6)],
     [S(0, "grandma", "medium", 15), S("w4", "grandma", "medium", -12), S("w7", "grandma", "medium", 5), S("w10+0.3", "grandma", "close", 8)],
     life=(2, 1), turkeys=[dict(id="p", style="pigeon", scale=.7, at=[9, 1.7, 90], show="w6", walk=[["w7", 1.0, 1.9], ["w10+0.5", -12, 1.9]], speed=11,
                                z_keys=[["w6", 4.5], ["w9", 2.2], ["w10+0.5", 2.2], ["w12", 7]], hover=.2)], sfx=[["whoosh", "w8", .6]])
beat("Now she's the pigeon.", "park", {"grandma": [0, 0, 0]},
     [D("grandma", "shock", 0), D("grandma", "turkey", "w1", id="g")],
     [S(0, ["grandma", "prop:picture"], "medium", 0), S("w3-0.05", {"x": 0, "y": 0}, "medium", 8)],
     life=(2, 1), turkeys=[dict(id="g", style="pigeon:nana", scale=1.0, at=[0, 0, 0], show="w1", pecks=["w3+0.2"])], props=[card("pigeon", 4.2, -1.4)])
beat("My principal used a group photo.", "school_hall", {"p1": [0, 0, 0]},
     [D("p1", "face", 0, face="smug"), D("p1", "hold", 0, item="phone"), D("p1", "pose", "w3", pose="hips", face="grin")],
     [S(0, "p1", "medium", 12), S("w4-0.05", ["p1", "prop:photo"], "medium", 0)], life=(2, 0), props=[card("group", 4.2, -1.8, "w3", name="photo")],
     sfx=[["thud", "w3+0.16", .8]])
beat("Now there's four of him. They all give detention.", "school_hall",
     {"p1": [4.4, 0.8, 0], "p2": [1.5, -1.9, 0], "p3": [-1.5, 0.8, 0], "p4": [-4.4, -1.9, 0]},
     [D("p1", "face", 0, face="shock"), D("p2", "unturkey", "w1"), D("p3", "unturkey", "w2"), D("p4", "unturkey", "w3")]
     + [D(p, "face", "w5", face="angry") for p in ("p1", "p2", "p3", "p4")] + [D(p, "point", "w7", xy=[0, 9], face="angry") for p in ("p1", "p2", "p3", "p4")],
     [S(0, ["p1", "p2", "p3", "p4"], "medium", 0), S("w4+0.2", ["p2", "p3"], "medium", 0), S("w6+0.2", ["p1", "p2", "p3", "p4"], "medium", 0, punch="w7")],
     signs=[sign("DETENTION", "w8", pos=[0, -1.5, 6.8], color=VS, sfx="ui_error")], not_shown={"give": "detention isn't an object; all four point and the sign says it"})

# 5-10 Jingle
beat("And me? I'm Jingle.", "school_front", {"me": [0, 0, 0]}, [D("me", "wave", "w2")],
     [S(0, "me", "wide", 10), S("w2-0.05", "me", "medium", -8, punch="w3")], life=(0, 1), signs=[sign("JINGLE", "w3", over="me", z=6.6, color="#22c55e")])
beat("I never picked one. So I've been the grey guy for six years.", "bedroom", {"me": [0, 0, 0]},
     [D("me", "hold", 0, item="phone", until="w4"), D("me", "pose", "w3", pose="shrug"), D("me", "look", "w5", turn=-25), D("me", "pose", "w8", pose="ta-da"),
      D("me", "pose", "w11", pose="arms_crossed", keep=True)],
     [S(0, "me", "medium", 14), S("w2", ["me", "prop:picture"], "medium", 0), S("w5", "me", "close", -12), S("w8", "me", "medium", 10), S("w10", "me", "medium", -14)],
     props=[card("none", 4.2, -1.6, "w1", hide="w5")], signs=[sign("6 YEARS", "w11", over="me", z=6.4, color="#94a3b8", size=.8)], sfx=[["thud", "w1+0.16", .7]])
beat("No face. No hair. Just the hat.", "bedroom", {"me": [0, 0, 0]},
     [D("me", "look", "w1", turn=20), D("me", "pose", "w2", pose="hands_on_head"), D("me", "pose", "w4", pose="hips"), D("me", "nod", "w6")],
     [S(0, "me", "close", 0), S("w2", "me", "close", -28), S("w4", "me", "medium", 12), S("w6-0.05", "me", "close", 5, punch="w6")], sfx=[["ding", "w6", .5]])
beat("My own mom thinks I'm the mailman.", "driveway", {"mom": [2.2, 0, 35], "me": [-2.2, 0, -35]},
     [D("mom", "wave", 0, face="happy"), D("mom", "hold", 0, item="mailbag", until="w4"), D("me", "hold", "w4", item="mailbag"), D("mom", "face", "w5", face="joy"), D("me", "look", "w6", turn=35)],
     [S(0, ["mom", "me"], "medium", 0), S("w5", "me", "medium", 0, world_az=True)], life=(2, 0),
     signs=[sign("MOM", 0, over="mom", z=6.6, color="#ec4899", size=.7)])
beat("Only my best friend Sunny knows it's me.", "playground", {"sunny": [2.0, 0, 30], "me": [-2.0, 0, -30]},
     [D("sunny", "face", 0, face="joy"), D("sunny", "wave", "w2", face="joy"), D("sunny", "high_five", "w6", to="me", face="joy")],
     [S(0, ["sunny", "me"], "medium", 0), S("w3", "sunny", "medium", -18), S("w5", ["sunny", "me"], "medium", -5)], look="day",
     signs=[sign("SUNNY", "w4", over="sunny", z=6.6, color="#f59e0b", size=.7, hide="w6")])
beat("It's the hat.", "playground", {"sunny": [2.0, 0, -20], "me": [-2.0, 0, 15]},
     [D("sunny", "point", 0.05, xy=[-2, 2], face="grin"), D("me", "nod", "w2")], [S(0, ["sunny", "me"], "medium", 0), S("w2", "me", "close", 0, punch="w2")], look="day")

# 11-14 the second rule, Vince
beat("Oh, and there's a second rule.", "school_hall", {"me": [0, 0, 0]}, [D("me", "look", 0, turn=20), D("me", "wave", "w4")],
     [S(0, "me", "close", 12), S("w3", "me", "medium", -6, punch="w5")], life=(3, 1), signs=[sign("RULE #2", "w4", over="me", z=6.4, color=VS)])
beat("If somebody steals your picture, they get your body, and you go grey.", "baseplate",
     {"hank": [3.4, 0, 20], "hank_new": [3.4, 0, 0], "blaze": [-3.4, 0, -15], "blaze_grey": [-3.4, 0, 0]},
     [D("hank", "hold", 0, item="phone", until="w4"), D("hank", "face", 0, face="sus"), D("hank", "pose", "w4", pose="ta-da", face="evil"), D("blaze", "face", 0, face="happy"), D("blaze", "shock", "w3"),
      D("hank", "become", "w7", to="hank_new"), D("hank_new", "pose", "w8", pose="flex_r", face="smug"),
      D("blaze", "become", "w11", to="blaze_grey"), D("blaze_grey", "pose", "w12", pose="hands_on_head")],
     [S(0, ["hank", "blaze"], "medium", 0), S("w5+0.1", "hank", "medium", 10), S("w8", ["hank_new", "blaze"], "medium", 0), S("w10", "blaze", "medium", -10)],
     props=[fly("blaze", [[0, -3.2, -1.6, 0, 3.4], ["w2", -3.2, -1.6, 0, 3.4], ["w4", 3.2, -1.6, 0, 3.4]], hide="w7", name="picture", scale=.9)], sfx=[["whoosh", "w2", .7]])
beat("Nobody was evil enough to try it.", "cafeteria", {"hazel": [5.6, 0, 20], "dash": [2.2, -1.2, -10], "cody": [-2.0, 0.4, 10], "luna": [-6.0, -0.6, -20]},
     [D("hazel", "hold", 0, item="phone", until="w4"), D("dash", "face", 0, face="worried"), D("dash", "look", "w1", turn=30), D("dash", "look", "w2+0.2", turn=-30), D("cody", "pose", "w4", pose="shrug", face="worried"),
      D("luna", "face", 0, face="worried"), D("hazel", "face", 0, face="worried"), D("luna", "look", "w1", turn=30), D("luna", "look", "w3", turn=-20)],
     [S(0, ["hazel", "dash", "cody", "luna"], "medium", 0), S("w3", ["dash", "cody"], "medium", 0)], life=(1, 1))
beat("Then came Vince.", "school_hall", {"vince": [-7, 0.3, -90], "cody": [5.6, -1.6, 60]},
     [D("vince", "walk", 0, to=[-0.6, 0.6], stop=True), D("vince", "face", 0, face="evil"), D("vince", "turn", "w1+0.25", yaw=-5), D("cody", "face", 0, face="terror")],
     [S(0, "vince", "medium", 35, "ground", follow=True), S("w2", "vince", "close", 8, "ground", punch="w2+0.1")], look="hall_night",
     signs=[sign("VINCE", "w2", over="vince", z=6.6, color=VS, sfx="ui_error")])

# 15-19 the thefts
beat("At lunch, he stole Sunny's picture.", "cafeteria", {"sunny": [3.6, 0, 15], "vince": [-3.6, 0, -15]},
     [D("sunny", "hold", 0, item="tray"), D("sunny", "face", 0, face="happy"), D("vince", "face", 0, face="evil"), D("vince", "hold", "w1", item="phone"), D("sunny", "face", "w3", face="shock")],
     [S(0, ["sunny", "vince"], "medium", 0), S("w3-0.05", ["sunny", "vince"], "medium", -10), S("w5", "vince", "medium", 14)], life=(1, 1),
     props=[fly("sunny", [[0, 3.4, -1.6, 0, 3.4], ["w3", 3.4, -1.6, 0, 3.4], ["w3+0.35", -3.4, -1.6, 0, 3.4]], name="picture", scale=.9)], sfx=[["whoosh", "w3", .8]])
beat("Poof. Now he had her face, and she had mine.", "cafeteria",
     {"sunny": [3.6, 0, 15], "sunny_grey": [3.6, 0, 10], "vince": [-3.6, 0, -15], "v_sunny": [-3.6, 0, -5]},
     [D("vince", "become", "w0+0.05", to="v_sunny"), D("sunny", "face", 0, face="shock"), D("sunny", "become", "w0+0.35", to="sunny_grey"),
      D("v_sunny", "pose", "w2", pose="hips", face="evil"), D("sunny_grey", "look", "w1", nod=15), D("sunny_grey", "pose", "w7", pose="hands_on_head", keep=True)],
     [S(0, ["sunny", "vince"], "medium", 0), S("w2", "v_sunny", "medium", 14), S("w4", "v_sunny", "close", -6), S("w6", "sunny_grey", "medium", -10), S("w8", "sunny_grey", "close", 6)],
     life=(1, 1), signs=[sign("VINCE", "w1", over="v_sunny", z=6.6, color=VS, size=.7, sfx="ui_pop")])
def theft(text, set_, vict, vic_word, frm, to, n, wv, **k):
    beat(text, set_, {vict: [3.4, 0, 15], "grey1": [3.4, 0, 10], frm: [-3.4, 0, -20], to: [-3.4, 0, -10]},
         [D(frm, "face", 0, face="evil"), D(vict, "face", 0, face="shock"), D(frm, "become", wv, to=to), D(to, "face", wv, face="evil"), D(vict, "become", "w3+0.05", to="grey1"),
          D("grey1", "pose", "w3+0.25", pose="hands_on_head", keep=True)],
         [S(0, [vict, frm], "medium", k.pop("az", 0))], signs=[sign("VINCE", 0, over=frm, z=k.pop("sz", 6.8), color=VS, size=.7, sfx="ui_pop")],
         props=[fly(n, [[0, 3.4, -1.6, 0, 3.4], ["w1", 3.4, -1.6, 0, 3.4], [wv, -3.4, -1.6, 0, 3.4]], hide=wv, scale=.9)], sfx=[["whoosh", "w1", .7]], **k)
theft("He stole my teacher.", "school_hall", "teacher", 3, "v_sunny", "v_teacher", "teacher", "w3-0.1", life=(2, 0))
theft("He stole the mayor.", "driveway", "mayor", 3, "v_teacher", "v_mayor", "mayor", "w3-0.1", life=(2, 0), sz=7.4)
ps = {"p1": 7.4, "p2": 4.6, "p3": 1.8, "p4": -1.0}
py_ = {"p1": 0.9, "p2": -1.9, "p3": 0.9, "p4": -1.9}
beat("He stole all four principals.", "school_hall", {**{p: [x, py_[p], 10] for p, x in ps.items()}, **{p + "g": [x, py_[p], 5] for p, x in ps.items()}, "v_mayor": [-6.2, 0.4, -25]},
     [D("v_mayor", "face", 0, face="evil"), D("v_mayor", "hold", 0, item="phone")] + [D(p, "face", 0, face="terror") for p in ps]
     + [D(p, "become", "w2+%.2f" % (.05 + .24 * i), to=p + "g") for i, p in enumerate(reversed(list(ps)))]
     + [D("v_mayor", "pose", "w4", pose="ta-da", face="evil")],
     [S(0, list(ps) + ["v_mayor"], "medium", 0), S("w4+0.1", "v_mayor", "medium", 16)], signs=[sign("VINCE", 0, over="v_mayor", z=7.6, color=VS, size=.7, sfx="ui_pop")])

# 20-24 grey town
beat("By three o'clock, the whole town was grey.", "school_front", {"g1": [0, 1.5, 0]}, [D("g1", "pose", "w3", pose="shrug")],
     [S(0, "g1", "wide", 15, "high"), S("w4-0.05", "g1", "wide", -25, "high", move="pull")], life=(2, 0), life_avatars=["grey"],
     followers=[dict(leader="g1", n=20, cols=5, gap=3.9, row=3.6, back=3.4, avatars=["grey"])], signs=[sign("3:00", "w1", over="g1", z=6.8, color="#facc15", hide="w4")])
beat("Some guy hugged the wrong mom for ten minutes.", "school_front", {"g1": [1.0, 0, -60], "g2": [-1.0, 0, 60], "g3": [-6.2, -0.4, -30]},
     [D("g1", "hug", "w2", to="g2", until="w8+0.6"), D("g3", "pose", "w3", pose="arms_crossed", keep=True), D("g3", "look", "w6", turn=-15)],
     [S(0, ["g1", "g2"], "medium", 0), S("w4-0.05", ["g1", "g2", "g3"], "medium", 0), S("w7-0.05", ["g1", "g2", "g3"], "medium", 6)], life=(2, 1), life_avatars=["grey"],
     signs=[sign("NOT MOM", "w4", pos=[0.6, -0.6, 6.7], color=VS, size=.7, sfx="ui_error"), sign("MOM", "w5", pos=[-6.2, -1, 6.7], color="#ec4899", size=.7)])
beat("Vince laughed. \"I have everybody's picture!\"", "park", {"v_mayor": [0, 1, 0], "vince": [0, 1, 0]},
     [D("v_mayor", "pose", 0, pose="both_arms_up", face="joy"), D("v_mayor", "become", "w1", to="vince"), D("vince", "face", "w1", face="joy"), D("vince", "pose", "w2", pose="hips", face="evil"),
      D("vince", "pose", "w4", pose="both_arms_up", face="joy", keep=True)],
     [S(0, "vince", "medium", 8, "ground"), S("w2", "vince", "close", -10), S("w4-0.05", ["vince", "prop:sunny picture", "prop:principal picture"], "medium", 0)],
     props=[card("sunny", 7.6, -2.6, name="sunny picture"), card("teacher", 3.4, -3.4), card("mayor", -3.4, -3.4), card("principal", -7.6, -2.6, name="principal picture")])
beat("That's when I realized.", "school_front", {"me": [0, 1, 0]}, [D("me", "pose", 0, pose="think"), D("me", "look", "w3", turn=0, nod=-8)],
     [S(0, "me", "medium", 12), S("w3-0.1", "me", "close", 0, punch="w3")], life=(1, 1), life_avatars=["grey"], signs=[sign("!", "w3", over="me", z=6.4, color="#facc15")])
beat("No, he doesn't.", "school_front", {"me": [0, 1, 0]}, [D("me", "look", 0.05, turn=22), D("me", "look", 0.35, turn=-22), D("me", "pose", "w1", pose="hips", keep=True)],
     [S(0, "me", "close", 0), S("w1-0.05", ["me", "prop:picture"], "medium", 0)], life=(2, 1), life_avatars=["grey"], props=[card("none", 4.2, -1.0, "w1")], sfx=[["thud", "w1+0.16", .8]])

# 25-29 the showdown
V, M = [-3.2, 0, -30], [3.2, 0, 35]
beat("I walked right up to him.", "park", {"me": [9.5, 0, 90], "vince": V}, [D("me", "walk", 0, to=[3.2, 0], stop=True), D("vince", "pose", 0, pose="arms_crossed", face="smug", keep=True)],
     [S(0, "me", "medium", -35, follow=True)], life=(0, 1), life_avatars=["grey"])
beat("\"Hey, Vince. You missed one.\"", "park", {"me": M, "vince": V},
     [D("vince", "pose", 0, pose="arms_crossed", face="smug", keep=True), D("me", "wave", 0.05), D("vince", "face", "w3", face="sus"), D("me", "pose", "w3", pose="ta-da")],
     [S(0, ["me", "vince"], "medium", 0), S("w2", "vince", "close", 12), S("w4-0.1", ["me", "prop:picture"], "medium", 0)], life=(0, 1), life_avatars=["grey"],
     props=[card("none", 7.2, -1.6, "w3")], sfx=[["thud", "w3+0.16", .8]])
beat("He got greedy. He hit steal.", "park", {"me": M, "vince": V}, [D("vince", "face", 0, face="shock"), D("vince", "face", "w2", face="evil"), D("vince", "pose", "w1", pose="hips"), D("vince", "hold", "w3", item="phone"),
     D("vince", "pose", "w4", pose="point", face="evil")],
     [S(0, "vince", "close", 6, punch="w2"), S("w3-0.05", ["me", "vince"], "medium", 0)], life=(0, 1), life_avatars=["grey"],
     signs=[sign("STEAL", "w5", over="vince", z=6.7, color=VS, sfx="ui_toggle")], props=[fly("none", [[0, 6.4, -1.8, 0, .8], ["w5", 6.4, -1.8, 0, .8], ["w5+0.5", -3.2, -1.8, 0, .8]], name="picture", scale=.9)], sfx=[["whoosh", "w5", .8]])
beat("Poof. No face. No hair. Not even the hat.", "park", {"me": M, "vince": V, "v_grey": [-3.2, 0, 0]},
     [D("vince", "face", 0, face="joy"), D("vince", "become", "w0+0.1", to="v_grey"), D("v_grey", "look", "w1", turn=25), D("v_grey", "pose", "w3", pose="hands_on_head"), D("v_grey", "look", "w5", turn=-20),
      D("me", "pose", "w5", pose="hips"), D("me", "nod", "w8")],
     [S(0, ["me", "vince"], "medium", 0), S("w1", "v_grey", "close", 5), S("w3", "v_grey", "medium", -15), S("w5", ["me", "v_grey"], "medium", 0), S("w8-0.05", "me", "close", 0, punch="w8")], life=(0, 1), life_avatars=["grey"])
beat("Bro stole NOTHING.", "park", {"v_grey": [0, 0, 0]}, [D("v_grey", "pose", "w1", pose="shrug"), D("v_grey", "fall_back", "w2+0.3")],
     [S(0, "v_grey", "medium", 8, punch="w2", punch_amount=.2)], props=[card("none", 4.2, -1.8, 0, drop=False)], life=(0, 1), life_avatars=["grey"], signs=[sign("0 PICS", "w2", over="v_grey", z=6.5, color="#94a3b8", sfx="ui_error")])

# 30-33 everyone gets their body back
def out(n, x, z, w): return fly(n, [[0, 0, -1.2, 0, 1], [w, 0, -1.2, 0, 1], [w + "+0.9", x, -6, 0, z]], show=w, scale=.8)
beat("And every picture he took went flying back home.", "park", {"v_grey": [0, 0.6, 0]}, [D("v_grey", "shock", "w1"), D("v_grey", "pose", "w4", pose="hands_on_head", keep=True)],
     [S(0, "v_grey", "medium", 6), S("w2", "v_grey", "wide", 0), S("w6", "v_grey", "wide", -14, move="pull")], life=(0, 1), life_avatars=["grey"],
     props=[out("sunny", 17, 9, "w2"), out("teacher", -17, 10, "w3"), out("mayor", 13, 13, "w4"), out("principal", -13, 14, "w5"), out("blaze", 4, 16, "w6"), out("principal", -4, 17, "w7")],
     sfx=[["whoosh", "w2", .6], ["whoosh", "w4", .6], ["whoosh", "w6", .6]], not_shown={"home": "the pictures fly off in every direction"})
beat("Sunny got her face back.", "cafeteria", {"sunny_grey": [0, 0, 0], "sunny": [0, 0, 0]}, [D("sunny_grey", "become", "w3", to="sunny"), D("sunny", "face", "w3", face="joy"), D("sunny", "pose", "w3+0.2", pose="both_arms_up", face="joy", keep=True)],
     [S(0, "sunny", "medium", 8), S("w3+0.2", "sunny", "close", -5)], life=(1, 1), props=[fly("sunny", [[0, 8, -1.5, 0, 5], ["w3", 0, -1.5, 0, 1]], hide="w3", name="picture", scale=.8)])
beat("The mayor got his hat back.", "driveway", {"mayor_grey": [0, 0, 0], "mayor": [0, 0, 0]}, [D("mayor_grey", "become", "w3", to="mayor"), D("mayor", "pose", "w3+0.2", pose="ta-da", face="joy", keep=True)],
     [S(0, "mayor", "medium", -8), S("w4", "mayor", "medium", 10)], life=(2, 0), props=[fly("mayor", [[0, -8, -1.5, 0, 5], ["w3", 0, -1.5, 0, 1]], hide="w3", name="picture", scale=.8)])
beat("And Vince got detention. Four times.", "school_hall", {"p1": [6.6, 1.2, 40], "p2": [3.6, -1.8, 25], "vince": [0, 0.8, 0], "p3": [-3.6, -1.8, -25], "p4": [-6.6, 1.2, -40]},
     [D("vince", "face", 0, face="sad"), D("vince", "pose", "w3", pose="hands_on_head", face="cry", keep=True)] + [D(p, "point", "w3+%.2f" % (.1 + .1 * i), xy=[0, 2.6], face="angry") for i, p in enumerate(("p1", "p2", "p3", "p4"))],
     [S(0, "vince", "medium", 8), S("w3-0.05", ["p1", "p2", "vince", "p3", "p4"], "medium", 0), S("w5", "vince", "close", 0)], signs=[sign("DETENTION", "w3", pos=[0, -1.6, 7.2], color=VS, sfx="ui_error", hide="w4"), sign("x4", "w4", pos=[0, -1.6, 7.2], color=VS, sfx="ui_error")])

# 34-39 party and the photo
PP = [dict(prop="party_banner", pos=[0, -4.0, 0]), dict(prop="balloons", pos=[7.6, -2.6, 0]), dict(prop="balloons", pos=[-7.6, -2.6, 0])]
beat("So the whole town threw me a party,", "playground", {"me": [0, 0.8, 0], "sunny": [3.4, -1.0, 10], "mayor": [-3.4, -1.0, -10], "teacher": [6.9, 0.6, 15], "mom": [-6.9, 0.6, -15]},
     [D("me", "pose", 0.05, pose="both_arms_up", keep=True)] + [D(p, "face", 0, face="joy") for p in ("sunny", "mayor", "teacher", "mom")] + [D(p, "hop", w) for p, w in (("sunny", "w1"), ("mayor", "w2"), ("teacher", "w3"), ("mom", "w2"), ("sunny", "w5"), ("mayor", "w6"), ("mom", "w5"), ("teacher", "w6"))],
     [S(0, ["me", "sunny", "mayor", "teacher", "mom"], "medium", 0), S("w5", ["me", "sunny", "mayor"], "medium", 0)], look="day", props=PP, sfx=[["sparkle", 0, .6]])
beat("and I finally took my first profile picture.", "playground", {"me": [-3.0, -0.4, -50], "sunny": [3.4, 0.2, 70]},
     [D("sunny", "hold", 0, item="camera"), D("sunny", "face", 0, face="happy"), D("me", "wave", "w1"), D("me", "pose", "w5", pose="hips")],
     [S(0, ["me", "sunny"], "medium", 0), S("w4", "me", "medium", 25)], look="day", props=PP)
beat("I stood up straight. I smiled. Probably.", "playground", {"me": [0, 0, 0]}, [D("me", "nod", 0.1), D("me", "pose", "w1", pose="hips", keep=True), D("me", "look", "w5", nod=-6)],
     [S(0, "me", "medium", 6), S("w4", "me", "close", 0), S("w6-0.05", "me", "xclose", 0)], look="day", props=PP, signs=[sign(":)", "w5", over="me", z=6.4, color="#22c55e", hide="w6"), sign("?", "w6", over="me", z=6.4, color="#94a3b8", sfx="ui_question")])
beat("Three. Two. One.", "playground", {"me": [-3.0, -0.4, -10], "sunny": [3.4, 0.2, 60]}, [D("sunny", "hold", 0, item="camera"), D("sunny", "face", 0, face="grin"), D("me", "pose", 0, pose="hips", keep=True)],
     [S(0, ["me", "sunny"], "medium", 0), S("w1", "sunny", "medium", -20), S("w2", "me", "medium", 5)], look="day", props=PP,
     signs=[sign("3", 0, pos=[0, -1.5, 7], hide="w1"), sign("2", "w1", pos=[3.4, -1.0, 6.8], hide="w2"), sign("1", "w2", pos=[-3, -1.5, 6.8], color=VS)])
beat("And Grandma flew right in front of the camera.", "playground", {"me": [0, 0, 0]}, [D("me", "pose", 0, pose="hips", keep=True), D("me", "shock", "w5")],
     [S(0, "me", "wide", 0), S("w3", "me", "medium", 0), S("w7", ["me", "prop:picture"], "medium", 0)], look="day", flash_at="w6",
     turkeys=[dict(id="g", style="pigeon:nana", scale=.85, at=[12, 1.9, 90], speed=11, walk=[["w1", .2, 1.9], ["w6", .1, 1.9]], hide="w7-0.02", z_keys=[["w0", 5], ["w3", 2.0], ["w6", 1.5]], hover=.15)],
     props=PP + [card("final", 3.6, 1.0, "w7", drop=False)], sfx=[["whoosh", "w2", .8], ["ui_toggle", "w6", .8]],
     not_shown={"camera": "we look through the camera: the flash goes off on screen"})
beat("Anyway, there's two pigeons now.", "park", {}, [], [S(0, {"x": 0, "y": 0}, "wide", 0), S("w2-0.05", {"x": 0, "y": 0}, "medium", 0)], life=(1, 1),
     turkeys=[dict(id="a", style="pigeon:nana", at=[-1.7, 0, -15], pecks=["w3"]), dict(id="b", style="pigeon:jingle", at=[1.7, 0, 15], pecks=["w1", "w4"])], sfx=[["ding", "w2", .5]])

cast = dict(me="grey_jingle", grandma="nana_bea", mom="elena", mayor="mayor_plum", v_mayor="mayor_plum", teacher="mr_pickett", v_teacher="mr_pickett", v_sunny="sunny", sunny="sunny", vince="vince",
            blaze="blaze", hank_new="blaze", hank="hank", daisy="daisy", hazel="hazel", dash="dash", cody="cody", luna="luna")
cast.update({p: "principal_stone" for p in ("p1", "p2", "p3", "p4")})
cast.update({g: "grey" for g in ("p1g", "p2g", "p3g", "p4g", "g1", "g2", "g3", "grey1", "sunny_grey", "mayor_grey", "blaze_grey", "v_grey")})
out_ = os.path.join(R, "bounce", "clips", "profile_picture", "plan.json")
json.dump(dict(cast=cast, belly=False, beats=B), open(out_, "w"), indent=1)
a = " ".join(b["text"] for b in B).split(); b = open(os.path.join(R, "scripts", "profile_picture.txt")).read().split()
print(len(B), "beats; words match script:", a == b)
