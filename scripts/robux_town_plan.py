"""Writes the scene plan for "No Refunds" -> bounce/clips/robux_town/plan.json"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = []
def D(who, do, at=0, **k): return dict(who=who, do=do, at=at, **k)
def F(who, face, at=0): return D(who, "face", at, face=face)
def PO(who, pose, at=0.05, face=None, **k): return D(who, "pose", at, pose=pose, keep=True, **({"face": face} if face else {}), **k)
def P0(who, pose, face=None): return PO(who, pose, 0, face, pre=True)
def S(at, on, size="medium", az=0, height="chest", **k): return dict(dict(at=at, on=on, size=size, height=height, az=az, world_az=True), **k)
def pr(prop, x=0, y=0, z=0, name=None, yaw=0, **k): return dict(prop=prop, name=name or prop, pos=[x, y, z], yaw=yaw, **k)
def fr(name, pos, size): return dict(name=name, pos=pos, size=size)
RED, GOLD, GRN, BLU, ORG = "#ef4444", "#facc15", "#22c55e", "#38bdf8", "#f97316"
def sign(text, show=0, over=None, pos=None, color=GOLD, sfx="ding", **k):
    d = dict(text=text, show=show, color=color, sfx=sfx, **k)
    if over: d["over"] = over
    if pos: d["pos"] = pos
    return d
sys.path[:0] = [os.path.join(R, "bounce", d) for d in ("core", "moves")]
import act, anim
def seat_fix(do):
    """People who sit keep their legs: named poses only move their arms and head."""
    sitting = {d["who"] for d in do if d["do"] == "sit"}
    out = []
    for d in do:
        if d["do"] == "pose" and d["who"] in sitting and isinstance(d["pose"], str):
            q = dict({"arms.swing": (0, 0), "arms.raise": (0, 0), "arms.twist": (0, 0), "head.nod": 0, "head.tilt": 0, "head.turn": 0}, **act.POSES[d["pose"]])
            d = dict(d, pose={a: v for a, v in anim._expand(q).items() if not a.startswith(("torso", "lleg", "rleg"))})
        out.append(d)
    return out
def beat(text, set_, place, do, shots, life=(0, 0), **k):
    do = seat_fix(do)
    B.append(dict(text=text, set=set_, place=place, do=do, shots=shots, life=list(life), **k))
def wear(who, item, at=0, **k): return D(who, "wear", at, item=item, **k)
def sitat(who, x, y, h, yaw=0): return D(who, "sit", on=dict(x=x, y=y, yaw=yaw, h=h), pre=True)
def look(who, turn=0, at=.05, nod=0): return D(who, "look", at, turn=turn, nod=nod)
ST, LIV, DAY, NIGHT = "street", "living_room", dict(look="day"), dict(look="night")
HX = dict(a=-13, b=0, c=13)
def houses(skip="", lit=""): return [pr("house_%s_%s" % (c, "lit" if c in lit else "dark"), HX[c], -15, 0, "home" + c) for c in "abc" if c not in skip]
LOT = [pr("empty_lot", 0, -13, 0, "lot")] + houses("b")
CARRY, HANDS = {"arms.swing": (84, 84), "arms.raise": (0, 0)}, {"arms.swing": (165, 165), "arms.raise": (-6, -6)}
PALM = {"rarm.swing": 84, "rarm.raise": -4}
LIFT = {"arms.swing": (176, 176), "arms.raise": (2, 2)}
def coin(i, path=None, x=0, y=0, z=0, **k): return pr("robux_coin", x, y, z, "coin%d" % i, **({"path": path} if path else {}), **k)
def up(who, z): return D(who, "zmove", pre=True, **{"from": z, "to": z, "dur": .01})
HY = -2.0                                                     # the hat house stands here
HAT = pr("hat_house", 0, HY, 0, "hat")
HATBOX = fr("hatbox", [0, HY, 0], [12.4, 3, 15.4])
UNDER = fr("under", [0, HY, 0], [11.0, 3, 8.4])
NB = "#F5CD30"
yel = lambda who="mom", at=0: [wear(who, "noob_hand_r", at), wear(who, "noob_hand_l", at)]

# ---------------------------------------------------------------- the rule
beat("In this town, you can only pay in Robux.", ST, {"blaze": [-9, .4, -90]}, [D("blaze", "run", 0, to=[12, .4], stop=False), F("blaze", "scream")],
     [S(0, "blaze", "medium", -55, follow=True, amount=0), S("w5", "blaze", "medium", -30, "shoulder", follow=True, amount=.05)], props=houses() +
     [pr("robux_coin", 0, 0, 0, "coin%d" % i, scale=.8, **{"with": ["blaze", -1.6 - .85 * i, .5 * (i % 3 - 1), 1.2 + .9 * ((i * 2) % 5)]}) for i in range(8)],
     signs=[sign("9", 0, over="blaze", z=7.6, size=.8, color=GRN, follow=True, hide="w2"), sign("6", "w2", over="blaze", z=7.6, size=.8, color=GRN, follow=True, hide="w4"), sign("3", "w4", over="blaze", z=7.6, size=.8, color=ORG, follow=True, hide="w7"), sign("2", "w7", over="blaze", z=7.6, size=.8, color=ORG, follow=True)],
     sfx=[["whoosh", 0, 1.0], ["metal", .05, .9], ["metal", "w5", .8]], **DAY)
beat("Hit zero, and you turn into a noob.", ST, {"blaze": [0, 0, 0], "noob": [0, 0, 0]}, [F("blaze", "terror"), P0("blaze", "hands_on_head"), D("blaze", "become", "w7", to="noob"), F("noob", "blank"), D("blaze", "shock", "w1")],
     [S(0, "blaze", "medium", 6, "chest", amount=.3), S("w3", "prop:spot", "medium", 0, "chest", kick="w7", amount=.3)], frames=[fr("spot", [0, 0, 0], [4.4, 2, 8.2])], props=houses(),
     signs=[sign("1", 0, pos=[0, 0, 7.2], size=.9, color=ORG, hide="w1", sfx="ui_pop"), sign("0", "w1", pos=[0, 0, 7.2], size=1.1, color=RED, sfx="ui_error")], sfx=[["thud", "w7", .9]], **DAY)
beat("Forever.", ST, {"noob": [0, 0, 0]}, [F("noob", "blank"), F("noob", "teary", .15)], [S(0, "noob", "close", 0, amount=.8)], props=houses(), **DAY)
beat("Yellow head.", ST, {"noob": [0, 0, 0]}, [F("noob", "teary"), look("noob", 28, 0), look("noob", -28, "w1")], [S(0, "noob", "close", 0, amount=.3, punch="w1")], props=houses(), sfx=[["ui_pop", 0, .8]], **DAY)
beat("Blue shirt.", ST, {"noob": [0, 0, 0]}, [F("noob", "sad"), PO("noob", "shrug", 0, "sad")], [S(0, "noob", "medium", 14, "chest", amount=.3)], props=houses(), sfx=[["ui_pop", 0, .8]], **DAY)
beat("No knees.", ST, {"noob": [0, -1, 0]}, [F("noob", "worried"), D("noob", "fall", "w1+0.15", face="pain")], [S(0, "prop:spot", "medium", -25, "chest", kick="w1+0.15")], frames=[fr("spot", [0, 1, 0], [7.4, 5, 6.4])], props=houses(), **DAY)
# ---------------------------------------------------------------- prices
SW = {"toby": [3.1, 1.0, 24], "sal": [-2.5, -3.6, -6]}
FS = [pr("food_stand", 0, -2.4, 0, "stand"), pr("sandwich", .5, -2.2, 3.25, "sandwich", scale=1.6)]
beat("A sandwich is forty Robux.", ST, SW, [F("sal", "grin"), F("toby", "love"), P0("toby", "neutral"), F("toby", "shock", "w3"), look("toby", 20)], [S(0, "prop:shop", "medium", 0, "chest", amount=.2, punch="w3")], frames=[fr("shop", [0, -1.6, 0], [8.6, 3, 9.4])], props=houses() + FS,
     signs=[sign("40", "w3", pos=[.5, -1.6, 6.0], size=.6, color=GRN)], **DAY)
beat("Smelling the sandwich is five.", ST, {"toby": [2.4, .3, 34], "sal": [-2.5, -3.6, -14]}, [F("toby", "love"), PO("toby", {"torso.pitch": 20, "head.nod": 4}, 0, "love"), F("sal", "evil", "w3"), F("toby", "shock", "w4"), PO("toby", {"torso.pitch": -8}, "w4", "shock")],
     [S(0, "prop:nose", "medium", -16, "chest", amount=.3, punch="w4")], frames=[fr("nose", [.3, -1, 1.4], [6.6, 3, 6.4])], props=houses() + FS, signs=[sign("-5", "w4", over="toby", dx=-1.7, z=7.0, size=.8, color=RED, sfx="ui_error")], sfx=[["ui_scratch", 0, .5]], **DAY)
DOOR = pr("plain_leaf", -2.1, -10, 0, "door", yaw=100)
beat("And if you step inside somebody's house, you pay them.", LIV, {"luna": [0, -12.4, 0], "nana": [-3.4, -4.4, -30]}, [D("luna", "walk", 0, to=[.9, -5.0], stop=True), F("luna", "happy"), F("nana", "sus"), PO("nana", PALM, "w6", "smug"), F("luna", "shock", "w7")],
     [S(0, "prop:doorbox", "medium", 0, "chest", amount=.2), S("w6-0.05", "prop:pay", "medium", 0, "chest", punch="w7")], frames=[fr("doorbox", [0, -8, 0], [7.2, 3, 8.2]), fr("pay", [-1.2, -4.6, 0], [8.0, 2, 7.6])], props=[DOOR],
     signs=[sign("PAY", "w7", pos=[-1.3, -4.4, 6.6], size=.7, color=GRN)], look="room", not_shown={"house": "the living room"})
beat("Any price they want.", LIV, {"nana": [0, -3, 0]}, [F("nana", "smug"), P0("nana", "arms_crossed"), F("nana", "evil", "w2"), F("nana", "grin", "w3")], [S(0, "nana", "medium", 0, "chest", amount=.5)],
     signs=[sign("50", 0, over="nana", z=7.0, size=.6, color=GRN, hide="w1", sfx="ui_pop"), sign("5,000", "w1", over="nana", z=7.0, size=.6, color=GRN, hide="w3", sfx="ui_pop"), sign("999,999", "w3", over="nana", z=7.0, size=.6, color=GRN)], look="room")
HG = {"me": [1.5, -2, 55], "nana": [-1.5, -2, -55]}
beat("I hugged my grandma once.", LIV, HG, [D("me", "hug", "w1", to="nana", until=9), F("me", "happy"), F("nana", "happy"), F("nana", "sus", "w4")], [S(0, ["me", "nana"], "medium", 0, "chest", amount=.4)], look="room", not_shown={"grandma": "Grandma"})
beat("I still owe her six hundred.", LIV, {"me": [2.4, -2, 20], "nana": [-2.4, -2, -20]}, [F("me", "sad"), PO("nana", PALM, 0, "smug"), F("me", "teary", "w4"), PO("me", "shrug", "w4", "teary")], [S(0, ["me", "nana"], "medium", 0, "chest", amount=.2, punch="w4")],
     signs=[sign("-600", "w4", over="me", z=6.9, size=.65, color=RED, sfx="ui_error")], look="room")
# ---------------------------------------------------------------- Monday
beat("I'm Finn.", ST, {"me": [0, 0, 0]}, [D("me", "wave", .02, face="happy"), F("me", "happy")], [S(0, "me", "medium", 6, "shoulder", punch="w1")], props=houses(), **DAY)
GV = {"mom": [-2.0, -1, -45], "me": [2.0, -1, 45]}
beat("And on Monday, Mom gave me the house money.", ST, GV, [F("mom", "happy"), D("mom", "hold", 0, item="money_bag", until="w4"), D("me", "hold", "w4", item="money_bag"), F("me", "happy"), PO("mom", "neutral", "w5", "happy"), F("me", "joy", "w4")], [S(0, "prop:both", "medium", 0, "chest", amount=.3, punch="w4")], frames=[fr("both", [0, -1, 0], [8.0, 3, 7.6])], props=houses(),
     sfx=[["metal", "w4", .9]], **DAY, not_shown={"gave": "the money bag moves from her hand to his", "house": "the house behind them"})
beat("Eighty thousand Robux.", ST, {"me": [0, -3.4, 0]}, [F("me", "love"), P0("me", "both_arms_up", "joy"), F("me", "joy")], [S(0, "prop:pile", "medium", 0, "chest", amount=.4, kick=.05)], frames=[fr("pile", [0, -1, 0], [7.6, 3, 9.0])],
     props=houses() + [pr("money_pile", 0, -.9, 0, "robux")], signs=[sign("80,000", 0, pos=[0, -1.6, 7.6], size=.7, color=GRN)], sfx=[["metal", 0, 1.0], ["sparkle", "w1", .7]], **DAY)
beat("\"Go straight to the bank,\" she said.", ST, {"mom": [0, -1, 0]}, [F("mom", "sus"), PO("mom", {"rarm.swing": 92, "rarm.raise": -6}, 0, "sus"), PO("mom", "hips", "w5", "sus")], [S(0, "mom", "medium", 8, "shoulder", amount=.6, punch="w4")], props=houses(), **DAY)
BX = -1.5
BANK = [pr("bank_front", BX, -14, 0, "bank")] + [pr("house_a_dark", -15.5, -16, 0, "left home"), pr("house_c_dark", 14.5, -16, 0, "right home")]
beat("I went straight to the bank.", ST, {"me": [8, -3.4, 90]}, [D("me", "walk", 0, to=[-4, -3.4], stop=False), F("me", "smug"), D("me", "hold", 0, item="money_bag")], [S(0, "prop:bankbox", "medium", 0, "chest", amount=.1)], frames=[fr("bankbox", [BX, -9, 0], [12.0, 3, 13.2])], props=BANK, **DAY)
HP = [pr("big_hat", 5.4, -6.4, 0, "hat", scale=.8)]
beat("But next to the bank, there was a hat.", ST, {"me": [-3.2, -2.6, -20]}, [D("me", "hold", 0, item="money_bag"), F("me", "smug"), look("me", -40, "w3"), F("me", "sus", "w3"), F("me", "love", "w7")],
     [S(0, "me", "medium", 0, "shoulder", amount=.2), S("w5", "prop:pairbox", "medium", 0, "chest", amount=.25, kick="w8")], frames=[fr("pairbox", [1.6, -6, 0], [14.6, 3, 13.4])], props=BANK + HP, sfx=[["rise", "w5", .6], ["sparkle", "w8", 1.0]], **DAY)
BIG = [pr("big_hat", 0, -6.2, 0, "hat")]
beat("It was a really big hat.", ST, {"me": [0, .6, 180]}, [F("me", "love"), P0("me", "both_arms_up"), D("me", "turn", "w3", yaw=0), F("me", "joy", "w3")], [S(0, "prop:huge", "medium", 0, "ground", amount=.3, punch="w4")], frames=[fr("huge", [0, -4, 0], [11.6, 3, 9.6])], props=houses("b") + BIG, **DAY)
beat("The only one in the world.", ST, {"me": [2.6, -1.2, 24]}, [F("me", "love"), D("me", "point", 0, xy=[-1.6, 0], face="love")], [S(0, "prop:tagbox", "medium", 0, "chest", amount=.1)], frames=[fr("tagbox", [.1, -1, 0], [9.8, 3, 6.8])], props=houses("b") + BIG + [pr("hat_tag", -1.3, .2, 0, "one", scale=.92)], sfx=[["sparkle", "w1", .8]], **DAY)
beat("Mom would understand.", ST, {"me": [0, -.6, 0]}, [F("me", "smug"), P0("me", "think"), F("me", "grin", "w2"), D("me", "nod", "w1")], [S(0, "me", "close", 0, amount=.6)], props=houses("b") + BIG, **DAY)
beat("Mom did not understand.", ST, {"mom": [-2.2, .2, -40], "me": [2.4, .2, 30]}, [F("mom", "angry"), P0("mom", "hips"), F("me", "grin"), F("me", "worried", "w2"), P0("me", "shrug")], [S(0, "prop:fight", "medium", 0, "chest", amount=.3, kick="w2")], frames=[fr("fight", [0, -2, 0], [10.6, 3, 9.4])], props=houses("b") + BIG, sfx=[["thud", 0, 1.0]], **DAY)
beat("\"Get a refund!\"", ST, {"mom": [0, 0, 0]}, [F("mom", "scream"), PO("mom", "both_arms_up", 0, "scream")], [S(0, "mom", "close", 0, "chest", amount=.7, kick=.05)], props=houses("b") + BIG, **DAY)
beat("There are no refunds.", ST, {"me": [2.6, .6, 18], "mom": [-2.6, .6, -18]}, [F("me", "sad"), PO("me", "shrug", "w2", "sad"), F("mom", "shock"), PO("mom", "facepalm", "w3", "pain")], [S(0, "prop:board", "medium", 0, "chest", amount=.3, punch="w2")], frames=[fr("board", [0, -.5, 0], [9.6, 3, 11.0])], props=houses() + [pr("norefund_board", 0, -2.4, 3.0, "sign")], sfx=[["ui_error", "w2", .9]], **DAY)
# ---------------------------------------------------------------- the banker
beat("At noon, the banker came.", ST, {"bank": [0, -6.5, 0]}, [D("bank", "walk", 0, to=[0, .5], stop=True), F("bank", "evil")], [S(0, "prop:arrive", "medium", 0, "ground", amount=.3, punch="w3")], frames=[fr("arrive", [0, -1, 0], [6.4, 3, 9.2])], props=houses(), signs=[sign("12:00", 0, pos=[0, -3, 9.4], size=.6, sfx="ding")], sfx=[["thud", "w3", .6]], **DAY)
HS = lambda who, **k: pr("house_b_dark", 0, 0, 0, "house", scale=.8, **{"with": [who, 0, -.4, 7.3]})
beat("He took our house.", ST, {"bank": [-2.6, -2.4, -90], "me": [3.4, 2.4, 150], "mom": [-4.6, 2.4, -150]}, [P0("bank", LIFT), F("bank", "grin"), D("bank", "walk", 0, to=[9, -2.4], stop=False), D("me", "turn", 0, yaw=30), D("mom", "turn", 0, yaw=-30), F("me", "scream"), F("mom", "scream"), P0("me", "hands_on_head"), P0("mom", "hands_on_head")],
     [S(0, "prop:lift", "medium", 0, "chest", amount=.1, kick=.05)], frames=[fr("lift", [0, -2, 0], [12.0, 3, 16.0])], props=LOT + [HS("bank")], sfx=[["wood_knock", 0, 1.0], ["thud", .1, 1.0], ["thud", "w2", .8]], **DAY)
beat("The whole house.", ST, {"me": [1.7, -4.6, 0], "mom": [-1.7, -4.6, 0]}, [F("me", "blank"), F("mom", "blank"), look("me", 30, "w1"), look("mom", -30, "w1")], [S(0, "prop:lotbox", "medium", 0, "high", amount=.15)], frames=[fr("lotbox", [0, -8, 0], [12.0, 6, 7.0])], props=LOT, sfx=[["ui_drop", 0, .6]], **DAY)
beat("He even took the door I was holding.", ST, {"me": [3.3, -1.6, 0], "bank": [-9, -.9, -90]}, [F("me", "sad"), P0("me", {"rarm.swing": 70, "larm.swing": 0}), F("bank", "smug"), D("bank", "walk", 0, to=[-4.6, -.9], stop=True), P0("bank", CARRY), D("bank", "turn", "w4-0.1", yaw=90), D("bank", "walk", "w5", to=[-14, -.9], stop=False), F("me", "shock", "w4"), PO("me", CARRY, "w4", "shock"), F("me", "blank", "w6"), PO("me", "shrug", "w7", "sad")],
     [S(0, "prop:doorbox", "medium", 0, "chest", amount=.15, kick="w4")], frames=[fr("doorbox", [.6, -1, 0], [11.4, 3, 8.6])],
     props=LOT + [pr("plain_leaf", -2.6, -1.2, 0, "door", path=[[0, -2.6, -1.2, 0, 0, 0], ["w4", -2.6, -1.2, 0, 0, 0], ["w4+0.15", -3.2, -1.2, 0, .8, 0], ["w5", -3.6, -1.2, 0, .8, 0], ["w7+0.8", -13.5, -1.2, 0, .8, 0]])], sfx=[["wood_knock", "w4", 1.0], ["whoosh", "w5", .8]], **DAY)
# ---------------------------------------------------------------- life under the hat
SIT = lambda who, x, y, h=0.0, yaw=0: sitat(who, x, y, h, yaw)
beat("So now we live under the hat.", ST, {"me": [2.6, HY + .6, 8], "mom": [-2.6, HY + .6, -8]}, [F("me", "happy"), D("me", "wave", "w4", face="joy"), F("mom", "blank"), P0("mom", "arms_crossed", "blank")], [S(0, "prop:hatbox", "medium", 0, "chest", amount=.35)], frames=[HATBOX], props=LOT + [HAT], sfx=[["boing", 0, .6]], **DAY)
CHAIR = pr("deck_chair", -2.95, HY + .2, .1, "chair")
NANA = [sitat("nana", -2.95, HY + .6, 1.4, 0), wear("nana", "shades")]
LAMP = [pr("lamp", -4.0, HY - 1.2, .1, "lamp")]
beat("Grandma got the good side.", ST, {"nana": [-2.7, HY, 0], "me": [1.3, HY + .8, 10], "mom": [4.0, HY - 1.2, 10]}, NANA + [F("nana", "smug"), D("nana", "hold", 0, item="soda"), SIT("me", 1.75, HY + 1.9), SIT("mom", 4.1, HY - .9), F("me", "sad"), F("mom", "sad"), look("me", -35, "w3"), look("mom", -35, "w3")],
     [S(0, "prop:under", "medium", 0, "chest", amount=.05)], frames=[UNDER], props=LOT + [HAT, CHAIR] + LAMP, signs=[sign("GOOD SIDE", "w3", pos=[-1.3, HY + 6.0, 7.0], size=.36, color=GRN)], **DAY)
beat("When it's windy,", ST, {"me": [-7.5, -1.4, -90], "mom": [-10.4, -2.4, -90]}, [D("me", "run", 0, to=[10, -1.4], stop=False), D("mom", "run", 0, to=[7.1, -2.4], stop=False), F("me", "scream"), F("mom", "scream"), P0("me", LIFT), P0("mom", LIFT)],
     [S(0, "me", "wide", -38, follow=True, amount=.05)], props=houses(lit="ac") + [pr("hat_house", 0, 0, 0, "hat", **{"with": ["me", -1.4, -.6, .5]})], sfx=[["whoosh", 0, 1.0], ["whoosh", "w1", 1.0], ["whoosh", "w2", .9]], **NIGHT, not_shown={"windy": "the hat blows away with them"})
NEWST = [pr("house_c_dark", -9, -15, 0, "n1"), pr("house_a_dark", 4.2, -15, 0, "n2"), pr("house_c_dark", 17, -15, 0, "n3"), pr("street_sign_new", 4.3, 2.6, 0, "street sign", scale=.9)]
beat("we wake up on a different street.", ST, {"me": [1.6, HY + 1, 8], "mom": [-2.0, HY + 1, -8]}, [SIT("me", 2.3, HY + 1.2), SIT("mom", -2.5, HY + 1.2), F("me", "sleep"), F("mom", "sleep"), F("me", "sus", "w1"), F("mom", "shock", "w1+0.1"), look("me", 40, "w2"), look("mom", -40, "w2"), F("me", "shock", "w5"), look("me", 20, "w5"), D("mom", "shock", "w5")],
     [S(0, "prop:under", "medium", 0, "chest", amount=.1), S("w3", "prop:signbox", "medium", 0, "chest", amount=.05)], frames=[UNDER, fr("signbox", [1.5, -1, 0], [13.0, 3, 11.0])], props=NEWST + [HAT], sfx=[["thud", 0, 1.0]], **DAY)
# ---------------------------------------------------------------- hat tax
OUT = {"bank": [3.4, 2.6, 60], "mom": [-2.6, HY + 1.6, -35]}
beat("But on Friday, the banker came back.", ST, {"bank": [9, 1.0, 90]}, [D("bank", "walk", 0, to=[.4, 1.0], stop=True), F("bank", "evil"), D("bank", "turn", "w5", yaw=0)], [S(0, "bank", "medium", 30, follow=True, amount=.05), S("w4", "prop:arrive", "medium", 0, "ground", punch="w5")], frames=[fr("arrive", [0, 0, 0], [7.0, 3, 9.2])], props=LOT + [pr("hat_house", 0, -7, 0, "hat")], sfx=[["thud", "w5", .8]], **DAY)
beat("\"Nice hat,\" he said.", ST, {"bank": [0, 2.4, 0]}, [F("bank", "smug"), look("bank", 0, 0, -14), PO("bank", "hips", 0, "smug"), F("bank", "evil", "w2")], [S(0, "bank", "medium", -6, "shoulder", amount=.5)], props=LOT + [pr("hat_house", 0, -5, 0, "hat")], **DAY)
beat("\"Hat tax.", ST, {"bank": [0, 2.4, 0]}, [F("bank", "evil"), PO("bank", PALM, "w1", "evil")], [S(0, "bank", "close", 0, amount=.5, punch="w1")], props=LOT + [pr("hat_house", 0, -5, 0, "hat")], sfx=[["thud", "w1", .9]], **DAY)
TX = {"bank": [-3.3, -.6, -40], "mom": [2.0, -.4, 25], "me": [5.0, -3.0, 20]}
TB = [fr("taxbox", [.7, -1, 0], [13.2, 3, 9.6])]
TH = LOT + [pr("hat_house", 0, -7, 0, "hat")]
beat("One hundred Robux.\"", ST, TX, [F("bank", "evil"), P0("bank", PALM), F("mom", "shock"), F("me", "shock"), PO("mom", "hands_on_head", "w1", "shock")], [S(0, "prop:taxbox", "medium", 0, "chest", amount=.05)], frames=TB, props=TH, signs=[sign("100", "w1", over="bank", dx=1.0, z=8.0, size=.7, color=GRN)], **DAY)
def purse(n, at=0): return [coin(i, x=1.0 + 1.6 * i, y=-.2, z=6.0, scale=.8) for i in range(n)]
def paid(i, t): return coin(9, path=[[0, 1.0 + 1.6 * i, -.2, 0, 6.0, 0], [t, 1.0 + 1.6 * i, -.2, 0, 6.0, 0], [t + .22, -2.0, .4, 200, 4.0, 60]], hide=t + .24, scale=.8)
poor = lambda f, g: [F("bank", "grin"), P0("bank", PALM), F("mom", f), F("me", g)]
beat("We had three.", ST, TX, poor("worried", "worried") + [look("mom", 0, 0, -14)], [S(0, "prop:taxbox", "medium", 0, "chest", amount=.05)], frames=TB, props=TH + purse(3), sfx=[["metal", 0, .6]], **DAY)
beat("Two.", ST, TX, poor("sad", "shock"), [S(0, "prop:taxbox", "medium", 0, "chest", amount=.05, kick=.02)], frames=TB, props=TH + purse(2) + [paid(2, .02)], sfx=[["metal", .02, .9], ["ui_drop", .05, .8]], **DAY)
beat("One.", ST, TX, poor("teary", "scream"), [S(0, "prop:taxbox", "medium", 0, "chest", amount=.05, kick=.02)], frames=TB, props=TH + purse(1) + [paid(1, .02)], sfx=[["metal", .02, .9], ["ui_drop", .05, .9]], **DAY)
beat("Mom's hands turned yellow.", ST, {"mom": [0, -.6, 0]}, [F("mom", "worried"), PO("mom", {"arms.swing": (96, 96), "arms.raise": (16, 16), "head.nod": 8}, 0, "worried")] + yel(at="w2") + [F("mom", "terror", "w2"), PO("mom", {"arms.swing": (150, 150), "arms.raise": (26, 26)}, "w2", "terror")], [S(0, "mom", "medium", 0, "chest", amount=.4, kick="w2")], props=TH, sfx=[["ui_pop", "w2", 1.0], ["ui_glitch", "w2", .7]], **DAY, not_shown={"hands": "her own hands turn yellow"})
beat("\"Finn. I can't feel my knees.\"", ST, {"mom": [-2.5, -.6, -14], "me": [2.6, -.6, 30]}, yel() + [F("mom", "teary"), P0("mom", {"torso.roll": 0}), PO("mom", {"torso.roll": 9, "arms.raise": (40, 40)}, "w2", "worried"), PO("mom", {"torso.roll": -9, "arms.raise": (40, 40)}, "w5", "terror"), F("me", "scream", "w3"), F("me", "shock"), D("me", "shock", "w5")],
     [S(0, "mom", "medium", 0, "shoulder", amount=.3), S("w3", "prop:duo", "medium", 0, "chest", amount=.2, punch="w5")], frames=[fr("duo", [0, -.6, 0], [9.4, 2, 7.0])], props=TH, **DAY)
# ---------------------------------------------------------------- he walks right in
beat("The banker laughed.", ST, {"bank": [0, 1.4, 0]}, [F("bank", "joy"), PO("bank", {"torso.pitch": -12, "head.nod": -14, "arms.raise": (20, 20)}, 0, "joy"), PO("bank", {"torso.pitch": 4, "head.nod": 4}, "w1", "joy"), PO("bank", {"torso.pitch": -12, "head.nod": -14}, "w2", "joy")], [S(0, "bank", "medium", 0, "ground", amount=.5)], props=TH, **DAY)
beat("He walked right in to take our hat.", ST, {"bank": [-7.5, HY + 1.2, -90], "nana": [2.0, HY, 0]}, [D("bank", "walk", 0, to=[-2.4, HY + 1.2], stop=True), F("bank", "grin"), D("bank", "turn", "w5", yaw=-10), PO("bank", LIFT, "w6", "grin"), sitat("nana", 2.7, HY + .6, 1.4), wear("nana", "shades"), F("nana", "sleep")],
     [S(0, "prop:hatbox", "medium", 0, "chest", amount=.1), S("w4", "prop:under", "medium", 0, "chest", amount=.3)], frames=[HATBOX, UNDER], props=LOT + [HAT, pr("deck_chair", 2.7, HY + .2, .1, "chair")], **DAY)
beat("That's when I realized.", ST, {"me": [0, 1.6, 0]}, [F("me", "sus"), look("me", -30, 0), F("me", "shock", "w3"), look("me", 0, "w3"), PO("me", {"rarm.swing": 165, "rarm.raise": -4}, "w3", "joy")], [S(0, "me", "close", 0, amount=.6, punch="w3")], props=LOT + [pr("hat_house", 0, -7, 0, "hat")], signs=[sign("!", "w3", over="me", z=6.3, size=.7, color=RED)], **DAY)
IN = {"bank": [-2.5, HY + 1.2, -10], "nana": [2.7, HY, 0]}
NIN = [sitat("nana", 2.7, HY + .6, 1.4)]
SET = LOT + [HAT, pr("deck_chair", 2.7, HY + .2, .1, "chair")]
beat("He walked right in.", ST, {"bank": [-4.0, HY + 1.2, -60], "nana": [2.2, HY, 0]}, NIN + [wear("nana", "shades"), F("nana", "sleep"), F("bank", "grin"), D("bank", "walk", 0, to=[-2.5, HY + 1.2], stop=True), D("bank", "turn", "w3", yaw=0)], [S(0, "prop:under", "medium", 0, "chest", amount=.1)], frames=[UNDER], props=SET,
     signs=[sign("INSIDE", "w3", pos=[-1.2, HY + 6.0, 7.7], size=.5, color=RED, sfx="ui_error")], **DAY)
beat("Grandma opened one eye.", ST, IN, NIN + [F("nana", "sleep"), F("nana", "wink", "w1+0.15")], [S(0, "nana", "close", 0, amount=.5, punch="w1+0.15")], props=SET, sfx=[["ding", "w1+0.15", .8]], **DAY)
beat("\"Welcome to our home.\"", ST, IN, NIN + [F("nana", "smug"), PO("nana", {"arms.swing": (70, 70), "arms.raise": (34, 34)}, 0, "smug"), F("nana", "evil", "w3"), F("bank", "grin")], [S(0, "prop:under", "medium", 0, "chest", amount=.4)], frames=[UNDER], props=SET, sfx=[["rise", "w1", .7]], **DAY)
beat("He stopped laughing.", ST, IN, NIN + [F("bank", "joy"), F("bank", "blank", "w1"), F("bank", "terror", "w2"), look("bank", -25, "w2"), F("nana", "evil")], [S(0, "bank", "close", 0, amount=.5)], props=SET, sfx=[["ui_scratch", "w1", 1.0]], **DAY)
beat("\"How much?\"", ST, IN, NIN + [F("bank", "worried"), PO("bank", "shrug", 0, "worried"), F("nana", "evil")], [S(0, "bank", "medium", 0, "shoulder", amount=.3)], props=SET, **DAY)
beat("Grandma smiled.", ST, IN, NIN + [F("nana", "smug"), F("nana", "grin", "w1"), F("bank", "worried")], [S(0, "nana", "close", 0, amount=.6)], props=SET, **DAY)
beat("\"Everything.\"", ST, IN, NIN + [F("nana", "evil"), PO("nana", PALM, .05, "evil"), F("bank", "scream")], [S(0, "nana", "medium", -6, "shoulder", amount=.4, kick=.1)], props=SET, sfx=[["thud", .1, 1.0]], **DAY)
FLY = [coin(i, scale=.7, path=[[.03 * i, -2.5, HY + 2.0, 0, 3.0, 0, .2], [.03 * i + .25, .2 + .25 * (i % 3), HY + 2.4, 120, 5.0 + .5 * (i % 4), 40, .8], [.03 * i + .5, 2.7, HY + 2.0, 240, 2.6, 80, .5]]) for i in range(10)]
beat("Ding. Zero.", ST, IN, NIN + [F("bank", "scream"), P0("bank", "hands_on_head"), F("nana", "joy")], [S(0, "prop:under", "medium", 0, "chest", amount=.2, kick="w1")], frames=[fr("under", [0, HY, 0], [11.0, 3, 9.0])], props=SET + FLY,
     signs=[sign("9,000,000", 0, pos=[-1.2, HY + 6.0, 7.7], size=.42, color=GRN, hide=.18, sfx="ding"), sign("4,012", .18, pos=[-2.0, HY + 6.0, 7.7], size=.5, color=ORG, hide="w1", sfx="ui_pop"), sign("0", "w1", pos=[-2.0, HY + 6.0, 7.7], size=.9, color=RED, sfx="ui_error")], sfx=[["metal", 0, 1.0]], **DAY)
NBK = {"bank": [0, 3.0, 0], "nb": [0, 3.0, 0]}
beat("Poof.", ST, {"bank": [-2.5, HY + 1.2, 0], "nb": [-2.5, HY + 1.2, 0], "nana": [2.2, HY, 0]}, NIN + [F("bank", "scream"), P0("bank", "hands_on_head"), D("bank", "become", .1, to="nb"), F("nb", "blank"), F("nana", "joy")], [S(0, "prop:under", "medium", 0, "chest", amount=.5, kick=.1)], frames=[UNDER], props=SET + [pr("poof_cloud", -2.5, HY + 2.6, 0, "poof", path=[[0, -2.5, HY + 2.6, 0, .6, 0, .05], [.08, -2.5, HY + 2.6, 0, .6, 0, 1.2], [.16, -2.5, HY + 2.6, 10, .8, 0, 1.3], [.3, -2.5, HY + 2.6, 20, 1.6, 0, .05]], hide=.3)], sfx=[["thud", .1, 1.0]], **DAY)
beat("Bye, knees.", ST, {"nb": [0, -1, 0]}, [F("nb", "worried"), D("nb", "fall", "w1+0.05", face="pain")], [S(0, "prop:spot", "medium", -25, "chest", kick="w1+0.05")], frames=[fr("spot", [0, 1, 0], [7.4, 5, 7.0])], props=TH, **DAY)
# ---------------------------------------------------------------- rich
beat("We were rich!", ST, {"me": [2.7, -3.6, 0], "mom": [-2.7, -3.6, 0]}, yel() + [F("me", "joy"), F("mom", "joy"), P0("me", "both_arms_up"), P0("mom", "both_arms_up"), D("me", "hop", 0), D("mom", "hop", "w1"), D("me", "hop", "w2")], [S(0, "prop:pile", "medium", 0, "chest", amount=.3, kick=.03)], frames=[fr("pile", [0, -1, 0], [9.6, 3, 9.0])],
     props=TH[:3] + [pr("hat_house", 0, -11, 0, "hat"), pr("money_pile", 0, -.9, 0, "robux", scale=1.1)], sfx=[["metal", 0, 1.0], ["sparkle", "w2", 1.0]], **DAY)
beat("Mom's hands turned back.", ST, {"mom": [0, -.6, 0]}, [wear("mom", "noob_hand_r", 0, until="w2"), wear("mom", "noob_hand_l", 0, until="w2"), F("mom", "worried"), P0("mom", {"arms.swing": (150, 150), "arms.raise": (26, 26)}), F("mom", "joy", "w2"), PO("mom", "both_arms_up", "w3", "joy")], [S(0, "mom", "medium", 0, "chest", amount=.3, punch="w2")], props=TH, sfx=[["sparkle", "w2", 1.0]], **DAY, not_shown={"hands": "her own hands turn back"})
beat("She gave me all the money.", ST, GV, [F("mom", "happy"), D("mom", "hold", 0, item="money_bag", until="w2"), D("me", "hold", "w2", item="money_bag"), F("me", "happy"), F("me", "joy", "w2"), PO("mom", "neutral", "w3", "happy")], [S(0, "prop:both", "medium", 0, "chest", amount=.3, punch="w2")], frames=[fr("both", [0, -1, 0], [8.0, 3, 7.6])], props=TH, sfx=[["metal", "w2", .9]], **DAY, not_shown={"gave": "the money bag moves from her hand to his"})
beat("\"Finn. Buy back our house.", ST, {"mom": [0, -.6, 0]}, [F("mom", "sus"), PO("mom", "hips", 0, "sus")], [S(0, "mom", "medium", 6, "shoulder", amount=.4)], props=TH, **DAY, not_shown={"house": "the empty lot behind her"})
beat("Go straight to the bank.\"", ST, {"mom": [0, -.6, 0]}, [F("mom", "angry"), PO("mom", {"rarm.swing": 92, "rarm.raise": -6}, 0, "angry")], [S(0, "mom", "close", 0, amount=.6, punch="w4")], props=TH, **DAY)
beat("I went straight to the bank.", ST, {"me": [8, -3.4, 90], "nb": [-4.4, -6.6, -10]}, [D("me", "walk", 0, to=[-4, -3.4], stop=False), F("me", "smug"), D("me", "hold", 0, item="money_bag"), F("nb", "teary"), PO("nb", "shrug", "w2", "teary")], [S(0, "prop:bankbox", "medium", 0, "chest", amount=.1)], frames=[fr("bankbox", [BX, -9, 0], [12.0, 3, 13.2])], props=BANK, signs=[sign("0", 0, over="nb", z=8.2, size=.6, color=RED, sfx="ui_pop")], **DAY)
beat("But next to the bank, there were shoes.", ST, {"me": [-3.2, -2.6, -20]}, [D("me", "hold", 0, item="money_bag"), F("me", "smug"), look("me", -40, "w3"), F("me", "sus", "w3"), F("me", "love", "w6")],
     [S(0, "me", "medium", 0, "shoulder", amount=.2), S("w5", "prop:pairbox", "medium", 0, "chest", amount=.1, kick="w7")], frames=[fr("pairbox", [2.5, -6, 0], [16.2, 3, 13.4])], props=BANK + [pr("shoe_left", 7.4, -6.4, 0, "shoes", yaw=-8, scale=.72), pr("shoe_right", 2.8, -6.4, 0, "shoe b", yaw=8, scale=.72)], sfx=[["rise", "w5", .6], ["sparkle", "w7", 1.0]], **DAY)
SL, SR = (3.5, -4.0), (-3.5, -4.0)
SHOES = LOT + [pr("shoe_left", SL[0], SL[1], 0, "shoe"), pr("shoe_right", SR[0], SR[1], 0, "other one")]
SHB = [fr("shl", [SL[0] + .5, SL[1], 0], [9.6, 5, 11.6]), fr("shr", [SR[0], SR[1], 0], [7.6, 5, 11.6]), fr("sh2", [.5, -4, 0], [15.6, 5, 12.0])]
INL = {"me": [SL[0], SL[1] - 2.2, 0], "mom": [SL[0] + 2.4, SL[1] + 6.2, 6]}
beat("So now we live in the left shoe.", ST, INL, [up("me", 4.0), F("me", "happy"), F("mom", "blank"), P0("mom", "arms_crossed", "blank"), D("me", "wave", "w4", face="joy"), look("mom", 20, "w5"), F("mom", "sus", "w5")], [S(0, "prop:shl", "medium", 0, "chest", amount=.15, punch="w6")], frames=SHB, props=SHOES, sfx=[["boing", 0, .6]], **DAY)
beat("Grandma got the right one.", ST, dict(INL, mom=[0, 2.6, 0], nana=[SR[0], SR[1] - 2.1, 0]), [up("me", 4.0), up("nana", 4.0), wear("nana", "shades"), F("nana", "smug"), D("nana", "hold", 0, item="soda"), F("me", "sad"), F("mom", "sus"), P0("mom", "arms_crossed", "sus"), look("me", -40, "w3"), look("mom", -40, "w3")],
     [S(0, "prop:shr", "medium", 0, "chest", amount=.2), S("w3", "prop:sh2", "medium", 0, "chest", amount=.05)], frames=SHB, props=SHOES, sfx=[["sparkle", "w3", .8]], **DAY)

cast = dict(me="finn", mom="elena", nana="nana_bea", bank="banker", nb="noob_banker", noob="noob", blaze="blaze", toby="rocco", sal="big_sal", luna="luna")
p = os.path.join(R, "bounce", "clips", "robux_town")
want = open(os.path.join(R, "scripts", "robux_town.txt"), encoding="utf8").read().split(); got = " ".join(b["text"] for b in B).split()
assert want == got, next(((i, a, b) for i, (a, b) in enumerate(zip(want, got)) if a != b), (len(want), len(got)))
for q in (os.path.join(p, "plan.json"), os.path.join(R, "scripts", "robux_town_plan.json")):
    json.dump(dict(title="No Refunds", caption_y=.74, cast=cast, beats=B), open(q, "w"), indent=1)
print(len(B), "beats")
