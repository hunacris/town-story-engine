"""Dress the whole bundled cast in the house wardrobe (original clothes, drawn by rbx/wardrobe.py).

    python tools/house_style.py              everyone
    python tools/house_style.py rocco sunny    just these

Change a colour or a pattern in OUTFITS below, run it again, then python tools/cast_picture.py to see it.
Works without Roblox installed. Hair and hat SHAPES are still catalog items; only their colours are changed here.
"""
import io
import json
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from rbx import wardrobe  # noqa: E402

SPECS = os.path.join(ROOT, "avatars_classic")
BUILT = os.path.join(ROOT, "assets", "avatars_classic")


def pat(type, color, **k):
    return dict(type=type, color=color, **k)


def logo(kind, color, **k):
    return dict(kind=kind, color=color, **k)


# hair: {accessory id: (character it comes from, recolor or None)}; leave out to keep what they have
OUTFITS = {
    # kids
    "rocco": dict(
        top=dict(color="#C8322F", trim="#7E1B22", pattern=pat("band", "#F6E7CB", at=.08, width=.25, edge="#7E1B22"),
                 emblem=logo("star", "#C8322F", at=(0, .08), size=.21)),
        bottom=dict(color="#2F4468", cuff="#8FA6C8", shoes="#C8322F"),
        hair={10376960504: ("rocco", dict(tint="#7A4526"))}),
    "finn": dict(
        top=dict(color="#E8772E", neck="hood", sleeve_color="#F3DFC0", trim="#8A3B12", pocket="#D0611D",
                 emblem=logo("mountain", "#FFF3DC", at=(0, 0), size=.3)),
        bottom=dict(color="#3B3F4A", patch="#E8772E", shoes="#F3DFC0", sole="#E8772E"),
        hair={139952763739095: ("finn", dict(tint="#3A2A22"))}),
    "luna": dict(
        top=dict(color="#B79AE8", neck="hood", trim="#5B3E96", sleeve_color="#7A58BD", pocket="#A585DD",
                 emblem=logo("moon", "#FFF0B8", at=(0, .02), size=.22)),
        bottom=dict(color="#34466E", stripe="#B79AE8", shoes="#FFFFFF", sole="#B79AE8"),
        hair={10154313766: ("luna", dict(tint="#7B4A32"))}),
    "blaze": dict(
        top=dict(color="#1F63D6", trim="#F6C433", zip="#F6C433", neck="collar", collar="#163F91", sleeve_color="#F2F4F8",
                 shoulder="#1F63D6", emblem=logo("bolt", "#F6C433", at=(.5, .3), size=.2)),
        bottom=dict(color="#23262E", stripe="#1F63D6", shoes="#F6C433", sole="#FFFFFF"),
        hair={14603381296: ("blaze", dict(tint="#D9A441"))}),
    "oscar": dict(
        top=dict(color="#3FA45B", trim="#1E5C34", pattern=[pat("yoke", "#2C7D45", at=.42, on="body"),
                 pat("zigzag", "#E9F5D8", at=.22), pat("zigzag", "#1E5C34", at=-.02, width=.035)]),
        bottom=dict(color="#4C6C93", cuff="#A9C0DA", shoes="#2B2B2F"),
        hair={106533599599015: ("oscar", dict(tint="#2C2430")), 106851539565182: ("oscar", None)}),
    "hazel": dict(
        top=dict(color="#6E7F45", trim="#48552B", inner="#F3EAD3", inner_pattern=pat("stripes", "#2F3440", size=.09),
                 pocket="#5F6F3A"),
        bottom=dict(color="#2A3358", length="skirt", pattern=pat("check", "#7080B8", size=.3), socks="#2F3440",
                    sock_top=-.1, shoes="#7A3E2B", sole="#3E2017"),
        hair={74692916709346: ("hazel", dict(tint="#A8482A")), 114139072462798: ("hazel", None)}),
    "coral": dict(
        top=dict(color="#FFF6F2", sleeves="short", trim="#FF7E87", neck="v",
                 pattern=[pat("diagonal", "#FF9FA0", at=-.1, width=.16, on="body"),
                          pat("diagonal", "#FFD0A8", at=-.42, width=.1, on="body")]),
        bottom=dict(color="#FF8E95", length="skirt", socks="#FFFFFF", sock_band="#FF8E95", shoes="#FFFFFF", sole="#FF8E95"),
        hair={5645317235: ("coral", dict(tint="#E9BE72")), 13395037201: ("coral", None)}),
    "toby": dict(
        top=dict(color="#F28C28", sleeves="short", trim="#FFF1D6", sleeve_color="#FFF1D6",
                 pattern=pat("diagonal", "#FFF1D6", at=0, width=.15, on="body")),
        bottom=dict(color="#7D8794", length="shorts", stripe="#F28C28", socks="#FFFFFF", sock_band="#F28C28",
                    shoes="#3A4454"),
        hair={119537025570923: ("toby", dict(tint="#5A3420"))}),
    "vince": dict(
        top=dict(color="#F2F0EC", trim="#2A2A33", vest=dict(color="#A62B3A", pattern=pat("pinstripe", "#E5737D", size=.2))),
        bottom=dict(color="#24242C", stripe="#A62B3A", shoes="#A62B3A"),
        hair={71242032892085: ("vince", dict(tint="#4A5BD0"))}),
    "jade": dict(
        top=dict(color="#17807A", neck="v", trim="#0C4C49", pattern=pat("argyle", "#59C3B5", size=.26, on="body")),
        bottom=dict(color="#32394E", cuff="#59C3B5", shoes="#F4F4F0", sole="#17807A"),
        hair={14770789212: ("joy", dict(tint="#2E2A3A"))}),
    "cody": dict(
        top=dict(color="#E3B02B", trim="#5B3F1D", neck="collar", collar="#5B3F1D", buttons="#5B3F1D",
                 pattern=pat("yoke", "#8C6223", at=.5), pocket="#D09F20"),
        bottom=dict(color="#2C4163", patch="#E3B02B", patch_leg="Right Leg", shoes="#8C6223"),
        hair={78195816190825: ("cody", dict(tint="#3A2620"))}),
    "daisy": dict(
        top=dict(color="#8CC4F0", sleeves="short", neck="collar", collar="#FFFFFF", trim="#FFFFFF",
                 buttons="#FFFFFF", emblem=logo("flower", "#FFE27A", at=(.52, .2), size=.18)),
        bottom=dict(color="#F5A9C4", length="skirt", pattern=pat("dots", "#FFFFFF", size=.22), socks="#FFFFFF",
                    sock_top=-.2, sock_band="#8CC4F0", shoes="#5B8FC4"),
        hair={76933646020995: ("daisy", dict(tint="#F0C27C"))}),
    "sunny": dict(
        top=dict(color="#FBD13C", sleeves="short", trim="#F28C28", pattern=pat("stripes", "#FFF4CC", size=.12, on="sleeves"),
                 emblem=logo("sun", "#F0702A", at=(0, .05), size=.4)),
        bottom=dict(color="#5C93C9", length="shorts", cuff="#CFE3F5", shoes="#F28C28"),
        hair={6794704014: ("sunny", dict(tint="#4A2C20"))}),
    "dash": dict(
        top=dict(color="#7A3FC4", sleeves="none", trim="#F6C433", neck="v",
                 pattern=pat("band", "#F6C433", at=-.05, width=.13, edge="#FFFFFF"),
                 emblem=logo("star", "#7A3FC4", at=(0, -.05), size=.11)),
        bottom=dict(color="#7A3FC4", length="shorts", stripe="#F6C433", socks="#FFFFFF", sock_top=-.3,
                    sock_band="#7A3FC4", shoes="#F6C433"),
        hair={15069727041: ("dash", dict(tint="#33211C", strands=False))}),
    "poppy": dict(
        top=dict(color="#FFFFFF", trim="#F2709C", pattern=pat("stripes", "#FFC2D6", size=.13), straps="#F2709C",
                 emblem=logo("heart", "#FFFFFF", at=(0, -.2), size=.15)),
        bottom=dict(color="#F2709C", length="skirt", socks="#FFFFFF", sock_top=-.1, sock_band="#F2709C", shoes="#9B6BD0"),
        hair={82563746282309: ("poppy", dict(hue=-28))}),
    # family
    "joy": dict(
        top=dict(color="#1F8C8A", trim="#125654", inner="#FBEFD9", pocket="#1A7A78",
                 pattern=pat("dots", "#7FD0C6", size=.3)),
        bottom=dict(color="#3A3540", shoes="#8A4B32", sole="#4B271A"),
        hair={14770789212: ("joy", dict(tint="#8A4B2C"))}),
    "hank": dict(
        top=dict(color="#7F93A8", sleeves="short", neck="collar", collar="#33475C", trim="#33475C", buttons="#33475C",
                 pattern=pat("check", "#DCE5EC", size=.4)),
        bottom=dict(color="#3D4C66", shoes="#7A5233", sole="#E8DCC8"),
        hair={14603381296: ("blaze", dict(tint="#6B4128"))}),
    "hank_rain": dict(
        top=dict(color="#F7C51E", neck="collar", collar="#23406B", trim="#23406B", buttons="#23406B", double=True,
                 pocket="#E8B50F"),
        bottom=dict(color="#3D4C66", boots=True, shoes="#23406B", boot_trim="#F7C51E", sole="#14233B"),
        hair={10934249985: ("hank_rain", dict(hue=-5))}),
    "elena": dict(
        top=dict(color="#A9C6E8", trim="#4A6C9B", neck="v", pattern=[pat("band", "#FFFFFF", at=-.35, width=.12),
                 pat("zigzag", "#D9607A", at=-.35, width=.04)]),
        bottom=dict(color="#2B2B38", shoes="#D9607A"),
        hair={112754742554681: ("elena", dict(tint="#3B2723"))}),
    "nana_bea": dict(
        top=dict(color="#6E8FCB", trim="#F4EBDD", neck="collar", collar="#F4EBDD", buttons="#F4EBDD",
                 pattern=pat("flowers", "#FBE3EC", size=.36)),
        bottom=dict(color="#7D5A8C", length="longskirt", pattern=pat("dots", "#C9A9D6", size=.24), socks="#EBD9C6",
                    shoes="#5A3A4A", sole="#33202A"),
        hair={101712749746998: ("nana_bea", dict(tint="#C9C4D2")), 82104552249669: ("mr_pickett", None)}),
    "mrs_crump": dict(                                         # "The Group Project"
        top=dict(color="#6D3B8E", neck="collar", collar="#FFF2D8", trim="#4A2566", buttons="#F2C94C",
                 pattern=pat("dots", "#A574C9", size=.24)),
        bottom=dict(color="#2F5D62", length="longskirt", pattern=pat("pinstripe", "#5C8D92", size=.2), socks="#EBD9C6",
                    shoes="#2B2B2F", sole="#15151A")),
    # school
    "mr_pickett": dict(
        top=dict(color="#E9F0F7", neck="collar", collar="#FFFFFF", trim="#B9C8D8", tie="#23406B",
                 vest=dict(color="#8E3B46", pattern=pat("argyle", "#C98A6B", size=.24))),
        bottom=dict(color="#5A5148", shoes="#3B2A20", sole="#1F1611")),
    "principal_stone": dict(
        top=dict(color="#39404F", lapel="#2A303C", tie="#A3283A", trim="#2A303C",
                 pattern=pat("pinstripe", "#66708A", size=.2), emblem=logo("star", "#F2C94C", at=(.62, .3), size=.09)),
        bottom=dict(color="#39404F", pattern=pat("pinstripe", "#66708A", size=.2), shoes="#1C1C22", sole="#0E0E12")),
    "miss_dolly": dict(
        top=dict(color="#FFFFFF", sleeves="short", neck="collar", collar="#3FA796", trim="#3FA796", apron="#8FD6C6",
                 emblem=logo("heart", "#E8505B", at=(0, .12), size=.16)),
        bottom=dict(color="#5E6B73", shoes="#FFFFFF", sole="#3FA796"),
        hair={96968594526885: ("miss_dolly", None)}),
    # town
    "mayor_plum": dict(
        top=dict(color="#5B2A86", lapel="#3C1A5C", trim="#F2C94C", tie="#2B1540", sash="#F2C94C", shirt="#FFFFFF"),
        bottom=dict(color="#3C1A5C", stripe="#F2C94C", shoes="#1C1C22", sole="#0E0E12"),
        hair={90827338006970: ("mayor_plum", dict(sethue=45))}),
    "dr_finch": dict(
        top=dict(color="#FAFBFC", trim="#D5DEE6", inner="#2FA4A0", pocket="#EDF2F5",
                 emblem=logo("heart", "#E8505B", at=(.6, .32), size=.14)),
        bottom=dict(color="#2FA4A0", shoes="#FFFFFF", sole="#2FA4A0"),
        hair={11111488248: ("dr_finch", dict(tint="#2D2422"))}),
    "dr_finch_suit": dict(
        top=dict(color="#F1F3F6", trim="#F2832B", neck="crew", gloves="#4C5567", shoulder="#F2832B",
                 pattern=pat("band", "#4C5567", at=-.5, width=.09), zip="#F2832B",
                 emblem=logo("orbit", "#F2832B", at=(.52, .28), size=.24)),
        bottom=dict(color="#F1F3F6", stripe="#F2832B", pattern=pat("band", "#C9CFD8", at=0, width=.12),
                    boots=True, shoes="#4C5567", boot_trim="#F2832B", sole="#2B303B"),
        hair={1081366: ("dr_finch_suit", dict(sethue=25))}),
    "mr_parcel": dict(
        top=dict(color="#3E6FB5", sleeves="short", neck="collar", collar="#24457A", trim="#24457A", strap="#8A5A34",
                 emblem=logo("envelope", "#FFFFFF", at=(.5, .28), size=.2)),
        bottom=dict(color="#24304A", stripe="#E8505B", shoes="#2B2B2F"),
        hair={129917196677493: ("mr_parcel", dict(tint="#8D8780", strands=False))}),
    "big_sal": dict(
        top=dict(color="#D93A2B", sleeves="short", neck="collar", collar="#2E7D4A", trim="#2E7D4A", apron="#FFF4DD",
                 emblem=logo("slice", "#E8902B", at=(0, .08), size=.24)),
        bottom=dict(color="#2B2B2F", shoes="#2E7D4A"),
        hair={95848089772705: ("big_sal", dict(sethue=140)), 18612807700: ("big_sal", None)}),
    "old_walt": dict(
        top=dict(color="#7A8450", trim="#4F5632", elbow="#A8703F", neck="collar", collar="#5F683D", buttons="#D8C9A0",
                 pattern=[pat("stripes", "#6A7344", size=.16)], pocket="#A8703F"),
        bottom=dict(color="#6B4D34", patch="#B8894F", shoes="#3E2C20", sole="#241910"),
        hair={74671705389941: ("old_walt", dict(tint="#8C8378")), 17844708555: ("old_walt", dict(tint="#8C8378"))}),
    "finn_robe": dict(                                         # straight out of the shower ("On My Way")
        top=dict(color="#7CC6F2", lapel="#FFFFFF", shirt="#F3DFC0", trim="#FFFFFF", belt="#3F8FCB", buckle="#FFFFFF",
                 pattern=pat("dots", "#A9DCF8", size=.3)),
        bottom=dict(color="#7CC6F2", length="longskirt", cuff="#FFFFFF", pattern=pat("dots", "#A9DCF8", size=.3),
                    shoes="#FF8FAB", sole="#FFFFFF")),
    "mr_pickett_pj": dict(
        top=dict(color="#A9C4F5", neck="collar", collar="#FFFFFF", trim="#FFFFFF", buttons="#FFFFFF",
                 pattern=pat("pinstripe", "#FFFFFF", size=.22)),
        bottom=dict(color="#A9C4F5", pattern=pat("pinstripe", "#FFFFFF", size=.22), shoes="#8D6BF0", sole="#FFFFFF")),
    # every age at once ("Full Name"): base character first copied by tools/make_ages.py
    "finn_baby": dict(
        top=dict(color="#FFD98A", neck="crew", trim="#F28C28", buttons="#F28C28", pattern=pat("dots", "#FFF4D6", size=.34),
                 emblem=logo("star", "#F28C28", at=(0, -.15), size=.26)),
        bottom=dict(color="#FFFFFF", length="shorts", trim="#F28C28", shoes="#FFD98A", sole="#F28C28"),
        hair={139952763739095: ("finn", dict(tint="#3A2A22"))}),
    "finn_emo": dict(
        top=dict(color="#15151B", neck="crew", trim="#C4122F", pattern=pat("stripes", "#C4122F", size=.15, on="sleeves"),
                 emblem=logo("heart", "#C4122F", at=(0, .02), size=.3)),
        bottom=dict(color="#15151B", stripe="#C4122F", shoes="#15151B", sole="#FFFFFF"),
        hair={71242032892085: ("vince", dict(tint="#1A1A22"))}),
    "finn_old": dict(
        top=dict(color="#C9752F", trim="#7A4320", inner="#F3E7D0", pocket="#A85F24", elbow="#7A4320",
                 pattern=pat("argyle", "#E2A05F", size=.26)),
        bottom=dict(color="#8A7A66", shoes="#6B4A34", sole="#3E2C20"),
        hair={139952763739095: ("finn", dict(tint="#E9E6E0")), 82104552249669: ("mr_pickett", None)}),
    "elena_baby": dict(
        top=dict(color="#BFE0FF", neck="crew", trim="#D9607A", pattern=pat("dots", "#FFFFFF", size=.34),
                 emblem=logo("heart", "#D9607A", at=(0, -.1), size=.26)),
        bottom=dict(color="#FFFFFF", length="shorts", shoes="#D9607A", sole="#FFFFFF")),
    "elena_teen": dict(
        top=dict(color="#FF5FA8", neck="v", trim="#38E0E6", pattern=pat("zigzag", "#FFE14D", at=.05, width=.1),
                 sleeve_color="#38E0E6"),
        bottom=dict(color="#7A5BE0", length="skirt", socks="#FFFFFF", sock_top=-.1, sock_band="#FF5FA8", shoes="#38E0E6",
                    sole="#FFFFFF"),
        hair={10154313766: ("luna", dict(tint="#3B2723"))}),
    "elena_old": dict(
        top=dict(color="#A9C6E8", trim="#4A6C9B", inner="#FFFFFF", pocket="#8FB0D8", pattern=pat("flowers", "#FFFFFF", size=.34)),
        bottom=dict(color="#4A6C9B", length="longskirt", socks="#F3DFC0", shoes="#D9607A"),
        hair={112754742554681: ("elena", dict(tint="#E9E6EC")), 82104552249669: ("mr_pickett", None)}),
    # "Never Sit Next To CHAD": first copied by tools/make_mogged_cast.py
    "chad": dict(
        top=dict(color="#16A3B8", trim="#0B5C69", inner="#FFFFFF", sleeve_color="#FFFFFF", zip="#0B5C69"),
        bottom=dict(color="#F1E9DA", shoes="#FFFFFF", sole="#16A3B8"),
        hair={14603381296: ("blaze", dict(tint="#E6B04A"))}),
    "chad_bro": dict(
        top=dict(color="#1B1D28", lapel="#0D0E15", trim="#F2C94C", shirt="#FFFFFF", emblem=logo("star", "#F2C94C", at=(.62, .3), size=.1)),
        bottom=dict(color="#1B1D28", shoes="#F2C94C", sole="#FFFFFF"),
        hair={14603381296: ("blaze", dict(tint="#F2C65A"))}),
    "firefighter": dict(
        top=dict(color="#D8342B", neck="collar", collar="#2B2B2F", trim="#2B2B2F",
                 pattern=pat("band", "#F6E94C", at=-.25, width=.16, edge="#E9EDF2")),
        bottom=dict(color="#2B2B2F", boots=True, shoes="#15151A", boot_trim="#F6E94C", sole="#0E0E12"),
        hair={10934249985: ("hank_rain", dict(sethue=0))}),
    "finn_cut": dict(
        top=dict(color="#E8772E", neck="hood", sleeve_color="#F3DFC0", trim="#8A3B12", pocket="#D0611D",
                 emblem=logo("mountain", "#FFF3DC", at=(0, 0), size=.3)),
        bottom=dict(color="#3B3F4A", patch="#E8772E", shoes="#F3DFC0", sole="#E8772E"),
        hair={10376960504: ("rocco", dict(tint="#3A2A22"))}),
    # Christmas
    "st_nick": dict(
        top=dict(color="#B9202B", fur="#FFFDF7", neck="fur", belt="#23472F", buttons="#23472F", gloves="#23472F"),
        bottom=dict(color="#B9202B", boots=True, shoes="#23472F", boot_trim="#FFFDF7", sole="#14291B")),
    "mrs_nick": dict(
        top=dict(color="#B9202B", trim="#FFFDF7", neck="collar", collar="#FFFDF7", apron="#FFFDF7",
                 pattern=pat("dots", "#F7D9D5", size=.28), emblem=logo("heart", "#23472F", at=(0, .1), size=.15)),
        bottom=dict(color="#B9202B", length="longskirt", cuff="#FFFDF7", socks="#FFFFFF", shoes="#23472F", sole="#14291B")),
    "jingle": dict(
        top=dict(color="#2F9A4E", neck="zigzag", trim="#D9342F", belt="#5A3A22",
                 pattern=pat("stripes", "#F7F4EC", size=.14, on="sleeves")),
        bottom=dict(color="#D9342F", boots=True, shoes="#1F6A35", boot_trim="#F2C94C", sole="#5A3A22")),
    "tinsel": dict(
        top=dict(color="#C92F38", neck="zigzag", trim="#1F7A45", belt="#1F7A45", buttons="#F2C94C",
                 pattern=pat("dots", "#FFFFFF", size=.26, on="sleeves")),
        bottom=dict(color="#1F7A45", length="skirt", cuff="#FFFFFF", pattern=pat("dots", "#8AD0A0", size=.24),
                    socks="#FFFFFF", sock_top=.1, sock_band="#C92F38", shoes="#C92F38", sole="#7E1B22"),
        hair={5919566275: ("tinsel", None), 16768366082: ("tinsel", dict(hue=16))}),
}


def dress(name):
    o = OUTFITS[name]
    spath, d = os.path.join(SPECS, name + ".json"), os.path.join(BUILT, name)
    spec = json.load(open(spath, encoding="utf8"))
    av = json.load(open(os.path.join(d, "avatar.json"), encoding="utf8"))
    spec["shirt"] = spec["pants"] = None
    spec["wardrobe"] = dict(top=o["top"], bottom=o["bottom"])
    skin = spec["body_colors"]["head"]
    # start from plain skin: nothing of the old clothes can show through
    atlas = Image.new("RGBA", (2048, 1024), skin)
    wardrobe.paint(atlas, av["parts"], o["top"], o["bottom"], skin).save(os.path.join(d, "body.png"))
    if "hair" in o:
        accs, pics = [], {}
        for aid, (src, how) in o["hair"].items():
            sd = SOURCE[src]
            a = next(a for a in sd["accessories"] if a["id"] == aid)
            accs.append(a)
            if a.get("texture"):
                im = sd["pics"][a["texture"]]
                pics[a["texture"]] = wardrobe.recolor(im, how) if how else im
        for a in av["accessories"]:
            if a.get("texture") and os.path.exists(os.path.join(d, a["texture"])):
                os.remove(os.path.join(d, a["texture"]))
        for t, im in pics.items():
            im.save(os.path.join(d, t))
        av["accessories"] = accs
        spec["accessories"] = list(o["hair"])
        spec["recolor"] = {str(k): how for k, (_, how) in o["hair"].items() if how}
        json.dump(av, open(os.path.join(d, "avatar.json"), "w", encoding="utf8"))
    json.dump(spec, open(spath, "w", encoding="utf8"), indent=2)
    print("dressed", name)


def original_picture(aid):
    """The untouched hair/hat picture from assets/cache, so running this twice never recolours a recolour."""
    from rbx import fetch, rbxm
    handle = rbxm.load(fetch.fetch(aid))[0].find(name="Handle")
    sm = handle.find("SpecialMesh")
    ref = sm.props.get("TextureId") if sm is not None else handle.props.get("TextureID")
    return Image.open(io.BytesIO(fetch.fetch(ref))).convert("RGBA")


if __name__ == "__main__":
    names = sys.argv[1:] or list(OUTFITS)
    SOURCE = {}
    for n in {s for x in names for s, _ in OUTFITS[x].get("hair", {}).values()}:
        s = json.load(open(os.path.join(BUILT, n, "avatar.json"), encoding="utf8"))
        SOURCE[n] = dict(accessories=s["accessories"],
                         pics={a["texture"]: original_picture(a["id"]) for a in s["accessories"] if a.get("texture")})
    for n in names:
        dress(n)
