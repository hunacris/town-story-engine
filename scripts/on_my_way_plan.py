"""Writes bounce/clips/on_my_way/plan.json (the scene list for "On My Way")."""
import json, math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLUE, GOLD, RED = "#3b9dff", "#facc15", "#f87171"
beats = []


def d(who, do, at=0.0, **k):
    return dict(who=who, do=do, at=at, **k)


def sh(at, on, size="medium", height="chest", az=0, **k):
    return dict(dict(at=at, on=on, size=size, height=height, az=az, world_az=True), **k)


def msg(who, show, text="on my way", color=BLUE, **k):
    return dict(dict(text=text, over=who, show=show, color=color, size=0.5, z=7.0, sfx="ding"), **k)


def beat(text, set, place, do, shots, **k):
    k.setdefault("life", [0, 0])
    beats.append(dict(dict(text=text, set=set, place=place, do=do, shots=shots), **k))


CAKE = {"prop": "birthday_cake", "name": "cake", "pos": [0, -6.8, 0]}
TOILET = {"prop": "toilet", "pos": [5.6, -6.2, 0]}
GUESTS = [0, 6]
phone = lambda who, at=0.0, **k: d(who, "hold", at, item="phone", **k)
PH = {"rarm.swing": 95, "rarm.raise": -10, "head.nod": 12}
ph = lambda who, **k: d(who, "pose", 0, pose=PH, pre=True, keep=True, **k)

# ---- the rule
beat('In this town, texting "on my way"', "school_front",
     {"toby": [-2.6, 0.6, 12], "poppy": [2.6, 0.9, -12], "cody": [0.2, -1.9, 0]},
     [d("toby", "teleport_in", 0.04), d("toby", "zmove", 0.04, **{"from": 7, "to": 0, "dur": 0.32}),
      d("toby", "pose", 0.4, pose="both_arms_up", face="shock"),
      phone("toby"), d("poppy", "teleport_in", "w3-0.1"), phone("poppy"), d("poppy", "pose", "w3+0.1", pose="tada", face="joy"),
      d("cody", "teleport_in", "w5-0.05"), phone("cody"), d("cody", "hop", "w5+0.2"), d("cody", "face", 0, face="shock")],
     [sh(0, "toby", az=-12, kick=0.36, amount=0.3, pose_at=0.6), sh("w3-0.15", ["toby", "poppy", "cody"], "wide", "chest", 8, punch="w5")],
     signs=[msg("poppy", "w4", pos=None)], life=[4, 1], sfx=[["thud", 0.36, 0.9]])
beat('teleports you', "bedroom", {"blaze": [0, 0, 0]},
     [phone("blaze"), ph("blaze", face="smug"), d("blaze", "teleport_out", "w1-0.02")],
     [sh(0, "blaze", az=15, amount=0.4)], signs=[msg("blaze", 0.0)])
beat('there. Instantly.', "park", {"blaze": [0, 0.8, 0]},
     [d("blaze", "teleport_in", 0.05), phone("blaze"), d("blaze", "pose", 0.2, pose="tada", face="shock"),
      d("blaze", "hop", "w1"), d("blaze", "look", "w1+0.3", turn=35)],
     [sh(0, "blaze", az=-18, kick=0.1), sh("w1", "blaze", "close", az=12, punch="w1")], life=[4, 2])
beat("So you'd better be ready.", "cafeteria", {"luna": [0, 0.5, 0], "dash": [-4.0, -1.8, -30], "jade": [4.0, -1.8, 30]},
     [d("luna", "teleport_in", 0.12), d("luna", "hold", 0, item="toothbrush"), d("luna", "wear", 0, item="foam"),
      d("luna", "shock", "w2"), d("dash", "shock", 0.3), d("jade", "pose", 0.35, pose="hands_on_head", face="shock"),
      d("luna", "look", "w4+0.2", turn=-30)],
     [sh(0, ["dash", "luna", "jade"], "wide", az=0), sh("w3-0.1", "luna", "close", az=14, punch="w4")], life=[3, 1])
# ---- the teacher
beat("My teacher sent it from bed.", "bedroom", {"teacher": [-8.6, -3.6, 0]},
     [d("teacher", "lie", 0, x=-8.6, y=-3.6, z=2.6, yaw=0, pre=True, face="smug"), d("teacher", "wear", 0, item="nightcap"),
      phone("teacher"), d("teacher", "pose", 0, pre=True, keep=True, pose={"rarm.swing": 80, "rarm.raise": -10}),
      d("teacher", "teleport_out", "w5+0.32", z=2.0)],
     [sh(0, "prop:bed", "wide", "high", -38), sh("w3", {"x": -8.6, "y": -4.6}, "medium", "high", -55)],
     props=[{"prop": "bed_cover", "name": "bed", "pos": [-8.6, -1.3, 2.95]}],
     signs=[dict(text="on my way", pos=[-8.0, -4.6, 7.6], show="w2", color=BLUE, size=0.5, sfx="ding")])
beat("He taught math in a blanket.", "classroom",
     {"teacher": [0, -4.6, 0], "hazel": [-6, -1.5, -40], "oscar": [6, -1.5, 40]},
     [d("teacher", "teleport_in", 0.04), d("teacher", "wear", 0, item="nightcap"), d("teacher", "wear", 0, item="blanket"),
      d("teacher", "pose", 0.25, pose="flex_r", face="happy"),
      d("teacher", "pose", "w4-0.1", pose="hold_forward", face="worried"),
      d("hazel", "sit", 0, on="chair1", pre=True), d("oscar", "sit", 0, on="chair2", pre=True),
      d("hazel", "face", 0, face="sus"), d("oscar", "face", 0, face="shock")],
     [sh(0, ["hazel", "teacher", "oscar"], "wide", az=0), sh("w3-0.1", "teacher", "medium", az=-16, punch="w5")], life=[0, 2])
# ---- dad
beat("Dad sent it from the toilet.", "bathroom", {"dad": [5.6, -5.4, 0]},
     [d("dad", "sit", 0, on={"x": 5.6, "y": -6.0, "yaw": 0, "h": 1.5}, pre=True), phone("dad"),
      d("dad", "pose", 0, pose=PH, pre=True, keep=True, face="smug"), d("dad", "teleport_out", "w5+0.42")],
     [sh(0, "dad", "medium", az=-22), sh("w3", "dad", "wide", "chest", 18)],
     props=[dict(TOILET, hide="w5+0.48")], signs=[msg("dad", "w1+0.1", z=7.4)])
beat("The toilet came too.", "school_front", {"dad": [0, 0.8, 0], "miss": [-4.4, -1.6, -35], "mayor": [4.4, -1.6, 35]},
     [d("dad", "sit", 0, on={"x": 0, "y": 0.2, "yaw": 0, "h": 1.5}, pre=True), d("dad", "teleport_in", 0.05),
      d("dad", "hold", 0, item="toilet_paper"), d("dad", "face", 0, face="shock"), d("dad", "look", "w2", turn=35),
      d("dad", "look", "w3+0.1", turn=-35), d("miss", "shock", 0.3), d("mayor", "pose", 0.4, pose="facepalm", face="shock")],
     [sh(0, ["miss", "dad", "mayor"], "wide", az=0, punch=0.12), sh("w2-0.1", "dad", "medium", az=16, punch="w3")],
     props=[{"prop": "toilet", "pos": [0, 0, 0], "show": 0.09}], bus="w3", life=[3, 1])
# ---- rule two
beat("Because there's a second rule.", "bathroom", {"finn": [1.2, -1.8, -40]},
     [d("finn", "hold", 0, item="toothbrush"), d("finn", "look", "w2", turn=-15, nod=16), d("finn", "face", 0, face="shock"),
      d("finn", "turn", "w3", yaw=0), d("finn", "pose", "w3+0.1", pose="shrug", face="worried")],
     [sh(0, {"x": 4.0, "y": -4.5}, "wide", "high", -8), sh("w2+0.1", "finn", "medium", az=-6)],
     signs=[dict(text="RULE 2", over="finn", show="w3", color=GOLD, size=0.6, z=7.2, sfx="ding")])
beat("Whatever you're touching", "driveway", {"sal": [2.0, 0, 28], "dash": [-2.6, -1.5, -45]},
     [d("sal", "hold", 0, item="pizza_slice"), phone("dash"), d("dash", "walk", 0.05, to=[-0.7, 0.5]),
      d("dash", "pose", "w2-0.05", pose={"larm.swing": 88, "larm.raise": -20}, keep=True, face="smug"),
      d("sal", "face", 0, face="happy"), d("sal", "face", "w2", face="shock"),
      d("dash", "teleport_out", "w2+0.4"), d("sal", "teleport_out", "w2+0.4")],
     [sh(0, ["dash", "sal"], "medium", az=0), sh("w2-0.12", ["dash", "sal"], "wide", az=-14, punch="w2")],
     signs=[msg("dash", "w1", z=7.2)], contacts=[["dash", "sal", 0, "end"]], life=[3, 0])
beat("comes with you.", "playground", {"sal": [2.2, 0, 14], "dash": [-1.4, 0.4, -14]},
     [d("sal", "hold", 0, item="pizza_slice"), d("sal", "teleport_in", 0.05), d("dash", "teleport_in", 0.05),
      d("dash", "pose", 0.2, pose="tada", face="joy"), d("sal", "face", 0, face="shock"), d("sal", "look", "w1", turn=40)],
     [sh(0, ["dash", "sal"], "medium", az=8, kick=0.1)], look="day", contacts=[["dash", "sal", 0, "end"]])
# ---- me
beat("I'm Finn. I say \"on my way\" before I've even found my socks.", "bedroom", {"finn": [0, 0.5, 0]},
     [d("finn", "wave", 0.05), d("finn", "wear", "w2", item="sock_hat"), phone("finn", "w3-0.1", until="w7-0.05"),
      d("finn", "pose", "w3-0.1", pose=PH, face="smug", hold=1.1), d("finn", "look", "w8", turn=34, nod=8),
      d("finn", "look", "w9+0.1", turn=-34, nod=8), d("finn", "look", "w11-0.1", turn=0),
      d("finn", "pose", "w11", pose="shrug", face="worried")],
     [sh(0, "finn", "medium", az=-14, amount=0.4), sh("w2", "finn", "close", az=16), sh("w7-0.05", "finn", "medium", "high", -10),
      sh("w10", "finn", "close", az=6, punch="w11")],
     signs=[msg("finn", "w3", hide="w7-0.05")])
# ---- the party
beat("Saturday was my best friend Sunny's birthday.", "party", {"sunny": [0, 0.6, 0], "toby": [-4.0, -1.8, -25], "poppy": [4.0, -1.8, 25]},
     [d("sunny", "wear", 0, item="party_hat"), d("toby", "wear", 0, item="party_hat"), d("sunny", "hop", 0.1),
      d("sunny", "pose", 0.35, pose="tada", face="joy"), d("toby", "clap", 0.1), d("poppy", "clap", 0.2),
      d("sunny", "wave", "w5"), d("sunny", "hop", "w6+0.1")],
     [sh(0, ["toby", "sunny", "poppy"], "wide", az=0), sh("w5-0.1", "sunny", "medium", az=14, punch="w6")], props=[CAKE], life=GUESTS)
beat("I was in the shower.", "bathroom", {"finnr": [-7.8, -6.2, 0]},
     [d("finnr", "zmove", 0, **{"from": 0.95, "to": 0.95}), d("finnr", "wear", 0, item="foam"), d("finnr", "loop", 0, kind="headscrub"), d("finnr", "face", 0, face="happy"),
      d("finnr", "sfx", 0, name="cloth", gain=0.4)],
     [sh(0, "finnr", "medium", "shoulder", 14, amount=0.35)],
     props=[{"prop": "shower_water", "pos": [-7.8, -6.3, 0.3], "path": [[k / 12, -7.8 + 0.08 * (k % 3), -6.3, (k * 73) % 360, 0.3 - 0.35 * (k % 2)] for k in range(18)]}])
beat('She texted, "Where are you?"', "party", {"sunny": [0, 0.6, 0]},
     [d("sunny", "wear", 0, item="party_hat"), phone("sunny"), ph("sunny", face="worried"), d("sunny", "look", "w4", turn=20)],
     [sh(0, "sunny", "medium", az=-14, punch="w2")], signs=[msg("sunny", "w2-0.05", text="where are you?", color="#ff6fb5", size=0.42)],
     props=[CAKE], life=GUESTS)
beat('And my thumb just did it. "On my way."', "bathroom", {"finnr": [-2.4, -1.2, 0]},
     [d("finnr", "wear", 0, item="foam"), phone("finnr"), ph("finnr", face="neutral"), d("finnr", "face", "w3", face="worried"),
      d("finnr", "shock", "w6-0.1"), d("finnr", "teleport_out", "w8+0.25")],
     [sh(0, "finnr", "close", az=18, amount=0.4), sh("w5+0.1", "finnr", "medium", az=-10, punch="w6")], signs=[msg("finnr", "w6-0.05", z=8.2)], not_shown={"thumb": "his thumb is on the phone in his hand"})
beat("Poof. Bathrobe. Shampoo hair. One rubber duck.", "party",
     {"finnr": [0, 1.0, 0], "sunny": [-3.9, -1.6, -30], "toby": [3.9, -1.6, 30]},
     [d("finnr", "wear", 0, item="foam"), d("finnr", "teleport_in", 0.04), d("finnr", "face", 0, face="shock"),
      d("finnr", "pose", "w1-0.1", pose="tada", face="worried"), d("finnr", "look", "w2+0.2", turn=25),
      d("finnr", "hold", "w4-0.1", item="rubber_duck", face="worried"), d("sunny", "wear", 0, item="party_hat"),
      d("toby", "wear", 0, item="party_hat"), d("sunny", "shock", 0.3), d("toby", "shock", 0.4)],
     [sh(0, ["sunny", "finnr", "toby"], "wide", az=0, punch=0.1), sh("w1-0.08", "finnr", "medium", az=-14, punch="w1"),
      sh("w2-0.05", "finnr", "close", az=14, punch="w3"), sh("w4", "finnr", "medium", az=3, amount=0.05, punch="w6")], props=[CAKE], life=GUESTS)
beat("In front of the entire party. Grandma clapped.", "party",
     {"finnr": [0, 1.0, 0], "sunny": [-3.9, -1.6, -30], "toby": [3.9, -1.6, 30], "nana": [8.4, 1.4, 45]},
     [d("finnr", "wear", 0, item="foam"), d("finnr", "hold", 0, item="rubber_duck", pre=False), d("finnr", "look", 0.4, turn=45), d("finnr", "look", 1.1, turn=-45),
      d("finnr", "face", 0, face="worried"), d("sunny", "wear", 0, item="party_hat"), d("toby", "wear", 0, item="party_hat"),
      d("nana", "clap", "w6-0.1", face="joy"), d("nana", "face", 0, face="happy")],
     [sh(0, ["sunny", "finnr", "toby"], "wide", "high", 0), sh("w6-0.1", "nana", "medium", az=22)], props=[CAKE], life=GUESTS)
# ---- Vince
beat("Then Vince showed up. Nobody invited Vince.", "party",
     {"vince": [0, 1.2, 0], "sunny": [-4.3, -1.4, -35], "toby": [4.3, -1.4, 35], "finnr": [-7.4, 0.2, -50]},
     [d("vince", "teleport_in", "w1-0.05"), d("vince", "pose", "w1+0.2", pose="hips", face="smug", keep=True),
      d("vince", "look", "w5", turn=-25), d("sunny", "wear", 0, item="party_hat"), d("toby", "wear", 0, item="party_hat"),
      d("finnr", "wear", 0, item="foam"), d("sunny", "pose", "w1+0.25", pose="hips", face="angry"), d("toby", "shock", "w1+0.2"),
      d("finnr", "face", 0, face="sus")],
     [sh(0, ["sunny", "vince", "toby"], "wide", az=0, punch="w1"), sh("w2+0.1", "vince", "medium", "ground", -12),
      sh("w4-0.1", ["finnr", "sunny"], "medium", az=-10), sh("w6-0.1", "vince", "close", az=14, punch="w6")], props=[CAKE], life=GUESTS,
     sfx=[["punch", "w1", 0.6]])
beat("He grabbed Sunny's phone, and texted", "party", {"vince": [3.0, -1.3, 35], "sunny": [-1.6, 0.6, -40]},
     [d("sunny", "wear", 0, item="party_hat"), phone("sunny", until="w1+0.12"), d("sunny", "pose", 0, pose=PH, pre=True, keep=True, face="happy"),
      d("vince", "walk", 0.0, to=[1.5, 0.8]), d("vince", "pose", "w1-0.1", pose={"rarm.swing": 95, "rarm.raise": -25}, face="smug", hold=0.5),
      phone("vince", "w1+0.12"), d("sunny", "shock", "w1+0.2"), d("vince", "turn", "w3", yaw=-15), d("vince", "pose", "w3+0.15", pose=PH, keep=True, face="smug")],
     [sh(0, ["sunny", "vince"], "medium", az=0, punch="w1+0.1"), sh("w4", "vince", "close", az=18)], props=[CAKE], life=GUESTS,
     contacts=[["vince", "sunny", 0, "end"]], sfx=[["whoosh", "w1", 0.5]])
beat("the only astronaut in town.", "moon", {"finch": [0, 0.5, 0]},
     [phone("finch"), d("finch", "wave", 0.15, side="l"), d("finch", "hop", "w2"), d("finch", "look", "w4", turn=20)],
     [sh(0, "finch", "wide", "ground", -20, amount=0.3), sh("w2+0.15", "finch", "medium", az=14)], signs=[dict(text="ding!", over="finch", show="w1", hide="w4+0.1", color=BLUE, size=0.5, z=8.0, sfx="ding")])
beat('"On my way."', "party", {"vince": [2.4, 0.8, 30], "sunny": [-1.8, 0.6, -25]},
     [d("sunny", "wear", 0, item="party_hat"), phone("vince"), ph("vince", face="smug"), d("sunny", "pose", 0.05, pose="hands_on_head", face="shock"),
      d("sunny", "teleport_out", "w2+0.3")],
     [sh(0, ["sunny", "vince"], "medium", az=0, punch=0.1)], signs=[msg("vince", 0.05)], props=[CAKE], life=GUESTS)
beat("Poof. Sunny was on the moon.", "moon", {"sunny": [0, 0.5, 0], "finch": [6.0, -0.5, 50]},
     [d("sunny", "wear", 0, item="party_hat"), d("sunny", "teleport_in", 0.05), d("sunny", "shock", 0.35), d("sunny", "look", "w3", turn=40),
      d("sunny", "jump", "w5-0.1", height=2.5), d("finch", "wave", "w1")],
     [sh(0, "sunny", "medium", az=-14, kick=0.1), sh("w2", ["sunny", "finch"], "wide", "chest", 10)])
beat("She didn't even get cake.", "party", {"finnr": [-3.9, -2.2, -35], "nana": [4.6, -2.4, 35]},
     [d("finnr", "wear", 0, item="foam"), d("finnr", "face", 0, face="cry"), d("finnr", "pose", "w3", pose="hands_on_head", face="cry"),
      d("nana", "pose", 0.2, pose="facepalm", face="sad")],
     [sh(0, ["finnr", "prop:cake", "nana"], "wide", az=0, amount=0.35)], props=[CAKE], life=[0, 5])
# ---- one move
beat("I had one move. I texted", "party", {"finnr": [0, 1.0, 0], "vince": [7.6, -0.4, 60]},
     [d("finnr", "wear", 0, item="foam"), d("finnr", "face", 0, face="angry"), d("finnr", "nod", "w2"), phone("finnr", "w4-0.2"),
      d("finnr", "pose", "w4-0.2", pose=PH, keep=True, face="smug"), d("vince", "face", 0, face="smug")],
     [sh(0, "finnr", "close", az=-14, amount=0.4), sh("w4-0.05", "finnr", "medium", az=12, punch="w5")],
     signs=[msg("finnr", "w5", z=8.2)], props=[CAKE], life=GUESTS)
beat("the astronaut too.", "moon", {"finch": [0, 0.5, 0], "sunny": [-3.8, -0.4, -35]},
     [phone("finch"), ph("finch"), d("sunny", "wear", 0, item="party_hat"), d("finch", "nod", "w1"), d("sunny", "hop", "w1"), d("sunny", "face", 0, face="joy")],
     [sh(0, ["sunny", "finch"], "medium", az=-10, amount=0.3)], signs=[msg("finch", 0.1, z=8.0)])
beat("But Vince grabbed my robe to stop me.", "party", {"finnr": [-1.6, 0.8, 20], "vince": [7.0, -3.4, 60]},
     [d("finnr", "wear", 0, item="foam"), phone("finnr"), d("finnr", "pose", 0, pose=PH, pre=True, keep=True, face="smug"),
      d("vince", "run", 0.02, to=[1.5, 0.6], stop=True), d("vince", "pose", "w2-0.05", pose={"arms.swing": (88, 88), "arms.raise": (-12, -12), "torso.pitch": 12}, keep=True, face="angry"),
      d("finnr", "pose", "w2+0.1", pose={"rarm.swing": 95, "torso.roll": 10, "larm.raise": 40}, keep=True, face="shock"),
      d("finnr", "look", "w4", turn=-35)],
     [sh(0, ["finnr", "vince"], "wide", az=0), sh("w2-0.1", ["finnr", "vince"], "medium", az=-12, kick="w2")],
     contacts=[["vince", "finnr", 0, "end"]], props=[CAKE], life=GUESTS)
beat("Bro. Whatever you're touching comes with you.", "party", {"finnr": [-1.6, 0.8, 0], "vince": [1.4, 0.6, 38]},
     [d("finnr", "wear", 0, item="foam"), phone("finnr"), d("finnr", "face", 0, face="smug"),
      d("vince", "pose", 0, pose={"arms.swing": (88, 88), "arms.raise": (-12, -12), "torso.pitch": 10}, pre=True, keep=True, face="angry"),
      d("finnr", "look", "w1", turn=-30, nod=8), d("vince", "look", "w3-0.1", turn=10, nod=16), d("vince", "face", "w3", face="worried"),
      d("vince", "face", "w4", face="shock"), d("finnr", "look", "w4", turn=0),
      d("finnr", "teleport_out", "w6+0.25"), d("vince", "teleport_out", "w6+0.25")],
     [sh(0, "finnr", "close", az=-10, punch=0.05), sh("w1-0.05", ["finnr", "vince"], "medium", az=8), sh("w4-0.1", "vince", "close", az=30, punch="w4"),
      sh("w6-0.12", ["finnr", "vince"], "wide", az=0)],
     contacts=[["vince", "finnr", 0, "end"]], props=[CAKE], life=GUESTS)
beat("Poof. Now we're all on the moon.", "moon", {"finnr": [-2.0, 0.8, -10], "vince": [2.0, 0.6, 15], "sunny": [-5.4, -1.8, -35], "finch": [6.0, -2.4, 35]},
     [d("finnr", "wear", 0, item="foam"), phone("finnr"), d("finnr", "teleport_in", 0.05), d("vince", "teleport_in", 0.05), d("sunny", "wear", 0, item="party_hat"),
      d("finnr", "pose", 0.3, pose="tada", face="happy"), d("vince", "pose", 0.3, pose="hands_on_head", face="shock"),
      d("vince", "loop", "w4", kind="tantrum"), d("vince", "face", "w4", face="shock"), d("sunny", "wave", 0.4), d("finch", "wave", 0.7), d("finch", "face", 0, face="neutral")],
     [sh(0, ["finnr", "vince"], "medium", az=0, kick=0.1), sh("w2+0.05", ["sunny", "finnr", "vince", "finch"], "wide", "chest", 0), sh("w5", "vince", "medium", az=-16, punch="w6")],
     contacts=[["vince", "finnr", 0, "end"]])
beat("I hugged Sunny, and texted", "moon", {"finnr": [1.35, 0.8, 60], "sunny": [-1.35, 0.8, -60]},
     [d("finnr", "wear", 0, item="foam"), d("sunny", "wear", 0, item="party_hat"), d("finnr", "hug", 0.1, to="sunny", until="w3-0.05"),
      phone("finnr", "w3"), d("finnr", "turn", "w3-0.05", yaw=12), d("finnr", "pose", "w3", pose=PH, keep=True, face="smug")],
     [sh(0, ["finnr", "sunny"], "medium", az=0, punch=0.2)])
beat("my mom, who was standing next to the cake.", "party", {"mom": [4.8, -3.4, 8]},
     [phone("mom"), ph("mom", face="happy"), d("mom", "point", "w8-0.35", xy=[0, -3.0], face="joy")],
     [sh(0, "mom", "medium", az=12), sh("w5-0.1", ["mom", "prop:cake"], "wide", az=0)], props=[CAKE], life=GUESTS)
beat('"On my way." Vince jumped for my arm.', "moon", {"finnr": [-1.8, 0.8, -12], "sunny": [-4.6, 0.7, -20], "vince": [6.6, -2.4, 60]},
     [d("finnr", "wear", 0, item="foam"), d("sunny", "wear", 0, item="party_hat"), phone("finnr"), d("finnr", "pose", 0, pose=PH, pre=True, keep=True, face="smug"),
      d("vince", "face", 0, face="angry"), d("vince", "run", "w2+0.2", to=[4.2, -0.6], stop=False), d("vince", "jump", "w4", dx=-3.2, dy=1.2, height=3.0),
      d("vince", "pose", "w4+0.1", pose={"arms.swing": (120, 120)}, keep=True, face="angry"), d("finnr", "shock", "w5"), d("sunny", "shock", "w5+0.1")],
     [sh(0, ["sunny", "finnr"], "medium", az=0), sh("w3", ["sunny", "finnr", "vince"], "wide", "chest", 0, punch="w5")],
     signs=[msg("finnr", 0.05, hide="w3", z=8.2)], contacts=[["vince", "finnr", 0, "end"], ["finnr", "sunny", 0, "end"]])
beat("But I was still covered in shampoo.", "moon", {"finnr": [-1.6, 0.8, 0], "vince": [1.3, 0.8, 45]},
     [d("finnr", "wear", 0, item="foam"), d("finnr", "face", 0, face="smug"), d("vince", "pose", 0, pose={"arms.swing": (88, 88), "arms.raise": (-10, -10), "torso.pitch": 14}, pre=True, keep=True, face="angry"),
      d("finnr", "pose", "w4", pose={"larm.swing": 150, "larm.raise": -8}, face="smug"), d("vince", "face", "w5", face="worried"), d("vince", "look", "w5", nod=10)],
     [sh(0, ["finnr", "vince"], "medium", az=0), sh("w4-0.05", "finnr", "close", az=-12, punch="w6")],
     props=[{"prop": "foam_blob", "pos": [-0.35, 1.1, 2.7], "scale": .8}, {"prop": "foam_blob", "pos": [-0.2, 0.9, 3.5], "scale": .6}, {"prop": "foam_blob", "pos": [0.4, 2.2, 0.0]},
            {"prop": "foam_blob", "pos": [-2.8, 2.0, 0.0], "scale": 1.2}], contacts=[["vince", "finnr", 0, "end"]])
beat("He slid right off.", "moon", {"finnr": [-3.0, 0.4, -20], "sunny": [-6.2, 0.2, -30], "vince": [-0.6, 1.6, -80]},
     [d("finnr", "wear", 0, item="foam"), d("sunny", "wear", 0, item="party_hat"), d("vince", "fall", "w1", face="shock"), d("vince", "slide", "w1", dist=7.0, dur=0.7),
      d("finnr", "wave", "w2+0.1", face="happy"), d("finnr", "teleport_out", "w3+0.4"), d("sunny", "teleport_out", "w3+0.4"), d("sunny", "face", 0, face="joy")],
     [sh(0, "vince", "wide", "high", 0, follow=True), sh("w2+0.15", ["sunny", "finnr"], "medium", az=0)],
     props=[{"prop": "foam_blob", "pos": [x, 1.6 + .3 * (k % 2), 0], "scale": .7, "show": "w1+%.2f" % (.08 * k)} for k, x in enumerate((1.2, 2.6, 4.2, 5.8))],
     contacts=[["vince", "finnr", 0, "end"], ["finnr", "sunny", 0, "end"]], sfx=[["whoosh", "w1", 0.8], ["ui_scratch", "w1", 0.6]])
# ---- the cake
R = random.Random(3)
chunks = []
for k in range(14):
    a, v, up = R.uniform(0, 6.28), R.uniform(5, 11), R.uniform(9, 16)
    path = []
    for q in range(9):
        t = q * 0.14
        path.append(["w2+%.3f" % (0.0 + t), round(v * t * math.cos(a), 2), round(-6.8 + v * t * abs(math.sin(a)), 2), k * 40 + q * 60, round(max(0.1, 2.5 + up * t - 16 * t * t), 2), q * 50])
    chunks.append({"prop": "cake_chunk", "pos": [0, -6.8, 2.5], "scale": R.uniform(.6, 1.1), "show": "w2", "path": path})
beat("Poof. We landed in the cake. Best party ever.", "party",
     {"finnr": [-1.25, -6.6, 0], "sunny": [1.25, -6.6, 0], "nana": [-5.8, -3.0, -40], "mom": [5.8, -3.0, 40], "toby": [-8.6, 1.2, -55]},
     [d("finnr", "wear", 0, item="foam", until="w2"), d("sunny", "wear", 0, item="party_hat", until="w2"), d("finnr", "wear", "w2", item="cake_hat"), d("sunny", "wear", "w2", item="cake_hat"),
      d("finnr", "teleport_in", "w0+0.05", z=6.6), d("sunny", "teleport_in", "w0+0.05", z=6.6, silent=True),
      d("finnr", "zmove", "w2-0.3", **{"from": 6.6, "to": 0.3, "dur": 0.3}), d("sunny", "zmove", "w2-0.3", **{"from": 6.6, "to": 0.3, "dur": 0.3}),
      d("finnr", "pose", 0.1, pose="both_arms_up", face="shock", keep=True), d("sunny", "pose", 0.1, pose="both_arms_up", face="shock", keep=True),
      d("nana", "shock", "w2"), d("mom", "shock", "w2"), d("toby", "shock", "w2"),
      d("finnr", "pose", "w6-0.1", pose="tada", face="joy", keep=True), d("sunny", "pose", "w6", pose="tada", face="joy", keep=True),
      d("nana", "clap", "w6", face="joy"), d("mom", "clap", "w6+0.1", face="joy"), d("toby", "pose", "w6", pose="tada", face="joy"), d("toby", "hop", "w7"),
      d("mom", "hop", "w7+0.3"), d("nana", "hop", "w8")],
     [sh(0, ["nana", "prop:cake", "mom"], "wide", "chest", 0), sh("w2-0.25", "prop:cake", "wide", "chest", 10, punch="w2"), sh("w4", ["finnr", "sunny"], "medium", az=-10),
      sh("w6-0.08", ["finnr", "sunny"], "medium", "shoulder", 12, punch="w6"), sh("w7+0.15", ["nana", "finnr", "sunny", "mom"], "wide", "high", 0)],
     props=[dict(CAKE, hide="w2"), {"prop": "cake_smashed", "name": "smashed cake", "pos": [0, -6.8, 0], "show": "w2"}] + chunks,
     contacts=[["finnr", "sunny", 0, "end"]], life=[0, 5], sfx=[["thud", "w2", 1.0], ["bodyfall", "w2", 0.9], ["punch", "w2+0.03", 0.8], ["ding", "w6", 0.5]])
# ---- and Vince
beat("And Vince? He's still up there. He could text somebody.", "moon", {"vince": [0, 0.5, 0]},
     [d("vince", "sit", 0, on="floor", pre=True), d("vince", "face", 0, face="sad"), d("vince", "look", "w3", turn=35, nod=-10), phone("vince", "w6-0.1"), d("vince", "look", "w6-0.15", turn=0, nod=8),
      d("vince", "pose", "w6-0.1", pose=PH, keep=True, face="happy")],
     [sh(0, "vince", "medium", az=14), sh("w2", "vince", "wide", "high", -10, amount=-0.25), sh("w6", "vince", "medium", az=10, punch="w8")])
beat("But nobody ever gave him their number.", "moon", {"vince": [0, 0.5, 0], "finch": [5.6, -0.6, 40]},
     [d("vince", "sit", 0, on="floor", pre=True), phone("vince"), ph("vince", face="worried"), d("vince", "face", "w3", face="cry"),
      d("finch", "look", "w1", turn=20), d("finch", "pose", "w3+0.1", pose="shrug"), d("vince", "look", "w5", nod=18)],
     [sh(0, "vince", "close", az=12), sh("w2+0.1", ["vince", "finch"], "wide", az=0, punch="w6")],
     signs=[dict(text="0 CONTACTS", over="vince", show="w3", color=RED, size=0.55, z=6.2, sfx="ui_error")], not_shown={"gave": "a negative: nobody gave it; the sign shows 0 contacts"})
# ---- home
beat("So I went home, and finally rinsed my hair.", "bathroom", {"finnr": [-7.8, -6.2, 0]},
     [d("finnr", "zmove", 0, **{"from": 0.95, "to": 0.95}), d("finnr", "wear", 0, item="foam", until="w6+0.3"), d("finnr", "loop", 0, kind="headscrub", until="w6+0.4"), d("finnr", "face", 0, face="happy"),
      d("finnr", "pose", "w8", pose="tada", face="joy")],
     [sh(0, "finnr", "medium", "shoulder", 20), sh("w5-0.05", "finnr", "close", "shoulder", -10, punch="w6+0.3")],
     props=[{"prop": "shower_water", "pos": [-7.8, -6.3, 0.3], "path": [[k / 12, -7.8 + 0.08 * (k % 3), -6.3, (k * 73) % 360, 0.3 - 0.35 * (k % 2)] for k in range(40)]}])
beat('Then my phone buzzed. It was Dad. "On my way."', "bathroom", {"finnr": [1.2, -1.4, 0]},
     [phone("finnr", "w2-0.1"), d("finnr", "face", 0, face="happy"), d("finnr", "look", "w1", turn=25), d("finnr", "look", "w2", turn=0, nod=8), d("finnr", "pose", "w2-0.1", pose=PH, keep=True, face="neutral"),
      d("finnr", "face", "w6", face="worried"), d("finnr", "shock", "w8+0.25"), d("finnr", "look", "w9", turn=-30)],
     [sh(0, "finnr", "medium", az=-16), sh("w4-0.05", "finnr", "medium", az=10), sh("w7", "finnr", "close", az=-6, punch="w8")],
     signs=[msg("finnr", "w4+0.1", text="DAD", hide="w7-0.02"), dict(text="on my way", over="finnr", show="w7", color=BLUE, size=0.34, z=6.35, sfx="ding")], sfx=[["ui_glitch", "w3", 0.5]])
beat("He brought the toilet.", "bathroom", {"dad": [5.6, -5.4, 0], "finnr": [1.2, -2.0, -40]},
     [d("dad", "sit", 0, on={"x": 5.6, "y": -6.0, "yaw": 0, "h": 1.5}, pre=True), d("dad", "teleport_in", 0.05), d("dad", "hold", 0, item="toilet_paper"),
      d("dad", "face", 0, face="happy"), d("dad", "look", "w2", turn=25), d("finnr", "shock", 0.25), d("finnr", "pose", "w3-0.1", pose="facepalm", face="worried", keep=True)],
     [sh(0, ["finnr", "dad"], "wide", az=-4, punch=0.12), sh("w3-0.2", "dad", "medium", az=-12, punch="w3")], props=[dict(TOILET, show=0.09)])

for b in beats:
    for s in b.get("signs", []):
        if s.get("pos") is None:
            s.pop("pos", None)
cast = dict(finn="finn", finnr="finn_robe", sunny="sunny", vince="vince", mom="elena", dad="hank", nana="nana_bea", finch="dr_finch_suit", teacher="mr_pickett_pj",
            toby="toby", poppy="poppy", cody="cody", blaze="blaze", luna="luna", dash="dash", jade="jade", hazel="hazel", oscar="oscar", sal="big_sal",
            miss="miss_dolly", mayor="mayor_plum")
script = open(os.path.join(ROOT, "scripts", "on_my_way.txt"), encoding="utf8").read().split()
said = " ".join(b["text"] for b in beats).split()
assert said == script, next((i, a, b) for i, (a, b) in enumerate(zip(said, script)) if a != b)
json.dump({"title": "On My Way", "cast": cast, "beats": beats}, open(os.path.join(ROOT, "bounce/clips/on_my_way/plan.json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
print(len(beats), "beats")
