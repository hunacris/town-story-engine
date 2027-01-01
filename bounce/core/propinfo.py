"""Prop library metadata (no Blender). The geometry lives in render/proplib.py; this file says how big each prop is,
whether it can be held, how a hand holds it, and where the furniture surfaces are in each set.

Use in plan.json:
    "props": [{"prop": "cookie_jar", "on": "dining_table", "x": -3},            # sits on the table top
              {"prop": "lamp_broken", "pos": [1.6, -1.0, 0], "yaw": 30}]        # on the floor
    {"who": "leo", "do": "hold", "item": "controller", "at": "w2", "until": "w9"}   # in the right hand
"""

# name: size (x, y, z studs, base at z=0, front = +y), hand: can be held. Held items use the classic Roblox tool
# hold: the right arm points forward and the item sits upright in the fist, its front (+y) pointing away from the
# body (grip computed by grip()). Optional per-item "grip" (x, y, z in arm space) / "hold_rot" overrides.
PROPS = {
    # hand props
    "controller":   dict(size=(1.4, 0.8, 0.45), hand=True),
    "mug":          dict(size=(0.9, 0.7, 0.9), hand=True),
    "knife":        dict(size=(0.25, 2.0, 0.12), hand=True),
    "soda":         dict(size=(0.55, 0.55, 1.0), hand=True),
    "toothbrush":   dict(size=(0.18, 1.5, 0.2), hand=True),
    "ticket":       dict(size=(1.0, 0.04, 0.55), hand=True),
    "remote":       dict(size=(0.4, 1.3, 0.18), hand=True),
    "cookie":       dict(size=(0.6, 0.6, 0.15), hand=True),
    "pizza_slice":  dict(size=(1.0, 1.4, 0.15), hand=True),
    "homework":     dict(size=(1.3, 1.7, 0.12), hand=True),
    "phone":        dict(size=(0.55, 0.12, 0.95), hand=True),          # built in blender_render._hand_item
    "camera":       dict(size=(1.0, 0.6, 0.65), hand=True),
    "clipboard":    dict(size=(1.4, 0.16, 1.9), hand=True),
    "bouquet":      dict(size=(1.1, 1.1, 1.8), hand=True),
    # table / floor props
    "lamp":         dict(size=(1.4, 1.4, 3.2)),
    "lamp_broken":  dict(size=(3.0, 2.4, 0.6)),
    "mud":          dict(size=(4.5, 3.5, 0.06)),
    "cookie_jar":   dict(size=(1.3, 1.3, 1.7)),
    "plates_broken": dict(size=(3.2, 2.6, 0.2)),
    "plate_stack":  dict(size=(1.6, 1.6, 0.7)),
    "pizza_box":    dict(size=(2.4, 2.4, 0.5), hand=True),          # held flat, like a tray
    "nest":         dict(size=(1.8, 1.8, 0.7)),
    "night_light":  dict(size=(0.5, 0.25, 0.7)),
    "homework_desk": dict(size=(2.2, 1.6, 0.2)),
    "console":      dict(size=(3.0, 1.6, 2.6)),
    "skateboard":   dict(size=(0.9, 2.8, 0.45)),
    "bike":         dict(size=(0.7, 4.6, 3.0)),
    "swing_set":    dict(size=(10.0, 4.0, 7.0)),
    "bleachers":    dict(size=(12.0, 6.0, 4.5)),
    "stairs":       dict(size=(5.0, 6.0, 3.0)),
    "remote_floor": dict(size=(0.4, 1.3, 0.18)),
    "tray":         dict(size=(1.8, 1.3, 0.55), hand=True),
    # cooties (2026-11-19)
    "marker":       dict(size=(0.5, 0.5, 2.7), hand=True),
    "pool_noodle":  dict(size=(0.64, 5.0, 0.64), hand=True, grip=(0.0, 0.0, -1.7)),
    "oven_mitt":    dict(size=(0.9, 0.7, 1.0), hand=True),
    "mailbag":      dict(size=(1.5, 0.6, 1.4), hand=True),
    "microphone":   dict(size=(1.2, 1.2, 4.9)),
    "soccer_ball":  dict(size=(1.3, 1.3, 1.3)),
    "cereal_bowl":  dict(size=(1.6, 1.6, 0.7)),
    "wedding_arch": dict(size=(8.0, 1.0, 7.8)),
    "rocking_chair": dict(size=(2.2, 2.8, 4.0)),
    "shelf_photo":  dict(size=(3.0, 0.9, 1.4)),
    "sandbox":      dict(size=(9.0, 8.4, 0.9)),
    "slide":        dict(size=(3.0, 11.0, 6.4)),
    "jungle_gym":   dict(size=(6.4, 3.4, 5.0)),
    "exam_bed":     dict(size=(2.7, 6.1, 3.2)),
    "medical_cabinet": dict(size=(4.1, 1.7, 5.2)),
    # the maze (2026-11-20)
    "maze_door":    dict(size=(7.4, 2.0, 36.0)),
    "maze_slab":    dict(size=(16.0, 3.0, 36.0)),
    "door_leaf":    dict(size=(3.6, 0.4, 5.6)),
    "statue_broken": dict(size=(4.4, 4.4, 8.4)),
    "puddle":       dict(size=(4.4, 4.4, 0.1)),
    "fallen_slab":  dict(size=(9.0, 7.0, 7.5)),
    "map_paper":    dict(size=(1.5, 0.05, 1.15), hand=True),
    "map_stack":    dict(size=(2.6, 2.0, 9.8)),
    "map_pile":     dict(size=(3.0, 2.0, 0.4)),
    "pizza_box_open": dict(size=(2.4, 2.4, 2.6), hand=True),
    "finish_ribbon": dict(size=(8.4, 0.6, 4.8)),
    # the streak funeral (2026-12-26)
    "coffin":       dict(size=(4.4, 2.2, 3.6)),
    "coffin_awake": dict(size=(4.4, 2.2, 3.6)),
    "coffin_lid":   dict(size=(4.6, 2.4, 1.0)),                # hinge at its origin: path pitch 0 shut, 105 open
    "ceiling_photo": dict(size=(2.6, 0.1, 2.15), hand=True),
    "ceiling_wall": dict(size=(12.4, 0.4, 8.8)),
    "last_photo":   dict(size=(4.3, 0.4, 7.1)),
    "funeral_flowers": dict(size=(2.5, 0.6, 4.4)),
    # profile pictures (2026-12-26): a big social-media card; pfp_<x> shows assets/textures/pfp_<x>.png
    **{"pfp_" + n: dict(size=(4.4, 0.4, 5.4), hand=False) for n in
       "pigeon group none sunny vince teacher mayor principal blaze final turkey".split()},
    # the camera roll museum (2026-12-26)
    **{"wall_" + n: dict(size=(10.0, 0.5, 13.1)) for n in "finn mayor sandwich turkey screens".split()},
    **{"del_" + n: dict(size=(4.1, 0.5, 7.1)) for n in "turkey sunny mom finn sandwich".split()},
    "wink_poster":  dict(size=(1.75, 0.06, 2.4), hand=True),
    "wink_poster_flat": dict(size=(2.6, 3.55, 0.08)),
    "museum_front": dict(size=(17.0, 4.0, 16.0)),
    "gym_front":    dict(size=(13.6, 2.0, 10.6)),
    "big_button":   dict(size=(7.4, 1.6, 9.6)),
    "floor_hole":   dict(size=(4.4, 4.4, 0.3)),
    "popcorn":      dict(size=(1.2, 1.2, 1.5), hand=True),
    "sandwich":     dict(size=(1.5, 1.2, 1.1), hand=True),
    "red_cover":    dict(size=(10.8, 0.9, 13.0)),
    "deleted_sign": dict(size=(9.0, 0.5, 7.2)),
    "dark_eyes":    dict(size=(12.0, 0.5, 9.0)),
    "curtain":      dict(size=(11.4, 1.4, 13.1)),
    "balloons":     dict(size=(3.0, 3.0, 8.0)),
    "party_banner": dict(size=(15.0, 0.6, 9.5)),
    # the cringe cinema (2026-12-27): movie_<x> = assets/textures/movie_<x>.png, or the frames in textures/movie_<x>/
    **{"movie_" + n: dict(size=(11.6, 0.4, 8.9)) for n in "mayor teacher worm vince mop next credits title black".split()},
    "poster_dance": dict(size=(6.4, 0.4, 9.0)),
    "pull_door":    dict(size=(5.2, 1.0, 8.2)),
    "mop":          dict(size=(1.6, 1.6, 6.0)),
    "refund_desk":  dict(size=(6.0, 1.6, 8.6)),
    # worn items (see WEAR): origin = the centre of the body part
    "cape":         dict(size=(2.6, 1.4, 4.0)),
    "glasses3d":    dict(size=(1.5, 1.4, 0.6)),
    # "On My Way" (2026-12-26)
    "beam":         dict(size=(3.0, 3.0, 11.0)),
    "toilet":       dict(size=(2.5, 3.0, 3.7)),
    "toilet_paper": dict(size=(1.0, 1.0, 1.0), hand=True),
    "rubber_duck":  dict(size=(1.2, 1.7, 1.7), hand=True, grip=(0.0, 0.4, -1.5)),
    "birthday_cake": dict(size=(6.6, 6.6, 6.5)),
    "cake_smashed": dict(size=(7.0, 7.0, 2.0)),
    "cake_chunk":   dict(size=(0.9, 0.9, 1.2)),
    "foam_blob":    dict(size=(1.0, 0.9, 0.9)),
    "shower_water": dict(size=(0.3, 0.3, 0.3)),
    "bed_cover":    dict(size=(5.9, 6.4, 1.3)),
    # worn items (see WEAR): origin = the centre of the body part
    "foam": dict(size=(1.8, 1.8, 2.0)), "cake_hat": dict(size=(1.8, 1.8, 2.0)), "nightcap": dict(size=(1.8, 1.6, 1.6)),
    "party_hat": dict(size=(1.1, 1.1, 1.4)), "sock_hat": dict(size=(1.2, 0.5, 1.2)),
    "blanket": dict(size=(3.3, 2.0, 4.3)),
    # "Love You, Bye" (2026-12-27)
    "heart":        dict(size=(2.6, 0.6, 2.4)),
    "certificate":  dict(size=(6.6, 0.4, 8.0)),
    "lasagna":      dict(size=(3.4, 2.4, 1.7)),
    "grade_flag":   dict(size=(2.3, 0.3, 4.0)),
    "ice_block":    dict(size=(4.9, 3.0, 6.5)),
    "suitcase":     dict(size=(2.6, 1.2, 2.7)),
    "moving_box":   dict(size=(3.4, 2.6, 2.6)),
    "detention_board": dict(size=(9.1, 0.8, 8.2)),
    "homeschool_board": dict(size=(9.1, 0.8, 8.2)),
    "fraction_book": dict(size=(2.1, 0.4, 2.7), hand=True, grip=(-0.1, -2.1, -1.8), hold_rot=(-90.0, 0.0, 0.0)),
    "clock_1150":   dict(size=(6.4, 1.6, 3.8)),
    "clock_1159":   dict(size=(6.4, 1.6, 3.8)),
    "snowman":      dict(size=(4.6, 3.4, 6.5)),
    "headset":      dict(size=(2.0, 1.4, 1.6)),
    "teddy":        dict(size=(1.4, 1.2, 2.1), hand=True),
    "pea_plate":    dict(size=(2.7, 2.7, 3.0)),
    "love_bus":     dict(size=(8.6, 36.0, 10.8)),
    "side_bus":     dict(size=(38.0, 8.6, 10.5)),
    "sleepy_bus":   dict(size=(8.6, 36.0, 14.5)),
    "wall_rubble":  dict(size=(12.0, 5.0, 9.0)),
    "blue_phone":   dict(size=(5.0, 0.6, 8.4)),
    # "Full Name" (2026-12-27)
    "vase":         dict(size=(2.6, 2.6, 5.4)),
    "vase_stand":   dict(size=(2.2, 2.2, 2.9)),
    "vase_broken":  dict(size=(5.0, 5.0, 1.1)),
    "vase_glued":   dict(size=(2.7, 2.7, 2.8)),
    "poem_paper":   dict(size=(2.2, 0.1, 2.7), hand=True, grip=(-0.1, -2.1, -1.8), hold_rot=(-90.0, 0.0, 0.0)),
    "spatula":      dict(size=(0.75, 0.2, 2.7), hand=True, grip=(0.0, -0.4, -1.0)),
    "cane":         dict(size=(0.3, 1.0, 3.5)),
    "pan_fire":     dict(size=(3.4, 3.0, 4.0)),
    "poof_cloud":   dict(size=(4.4, 2.0, 4.4)),
    "smoke_puff":   dict(size=(3.4, 2.4, 2.8)),
    "grounded_board": dict(size=(9.1, 0.8, 8.2)), "grounded_mom_board": dict(size=(9.1, 0.8, 8.2)),
    "vote_box":     dict(size=(3.8, 2.6, 3.6)),
    "white_beard": dict(size=(1.3, 0.8, 1.2)), "pacifier": dict(size=(0.6, 0.3, 0.6)), "chef_hat": dict(size=(1.7, 1.7, 2.0)), "ankle_monitor": dict(size=(1.2, 1.4, 0.6)),
    "glue_hand_r": dict(size=(1.2, 1.2, 1.6)), "glue_hand_l": dict(size=(1.2, 1.2, 1.6)),
    # "Don't Say 6-7" (2026-12-27); dot_*, shades and mouth_sandwich are worn
    "dodgeball":    dict(size=(1.6, 1.6, 1.6), hand=True),
    "dot_forehead": dict(size=(0.6, 0.1, 0.6)), "dot_nose": dict(size=(0.6, 0.1, 0.6)), "dot_tie": dict(size=(0.6, 0.1, 0.6)),
    "red_dot":      dict(size=(0.6, 0.1, 0.6)),
    "floor_dot":    dict(size=(1.5, 1.5, 0.1)),
    "shades":       dict(size=(1.4, 1.2, 0.5)),
    "mouth_sandwich": dict(size=(1.0, 1.0, 0.7)),
    "rule_book":    dict(size=(2.3, 0.4, 2.9), hand=True, grip=(-0.1, -2.2, -1.8), hold_rot=(-90.0, 0.0, 0.0)),
    "rule_page":    dict(size=(7.0, 0.5, 7.6)),
    "report_card":  dict(size=(5.4, 0.5, 6.8)),
    "school_desk":  dict(size=(3.7, 2.9, 3.9)),
    "pizza_hat":    dict(size=(2.0, 2.6, 1.3)),
    "podium":       dict(size=(3.4, 2.2, 3.7)),
    "doorway":      dict(size=(4.6, 0.6, 7.3)),
    "warm_mug":     dict(size=(2.0, 1.4, 3.6)),
    "small_cake":   dict(size=(2.5, 2.5, 1.6), hand=True, grip=(0.0, 0.1, -2.6)),
    # "The Group Project" (2026-12-27)
    "volcano":      dict(size=(5.4, 3.8, 5.1)), "volcano_hot": dict(size=(5.4, 3.8, 5.1)),
    "lava_jet":     dict(size=(6.0, 4.0, 7.4)), "lava_blob": dict(size=(1.2, 1.2, 1.2)), "lava_puddle": dict(size=(5.0, 3.6, 0.2)),
    "lava_ceiling": dict(size=(18.0, 2.0, 12.0)),
    "hamster":      dict(size=(4.4, 2.8, 5.6)), "hamster_lava": dict(size=(4.4, 2.8, 5.9)),
    "lava_hat":     dict(size=(1.8, 1.8, 1.2)), "lava_specs": dict(size=(1.2, 0.4, 0.6)), "lava_vest": dict(size=(2.2, 1.2, 2.0)),
    "paper_shoe_l": dict(size=(1.1, 1.8, 1.0)), "paper_shoe_r": dict(size=(1.1, 1.8, 1.0)),
    **{"poster_" + n: dict(size=(9.3, 0.5, 9.0)) for n in "dino maybe vince".split()},
    "font_screen":  dict(size=(7.0, 1.0, 7.6)),
    "tape_roll":    dict(size=(1.7, 0.5, 1.7), hand=True),
    "rock":         dict(size=(2.4, 2.0, 3.8)),
    "paint_brush":  dict(size=(0.5, 0.5, 2.4), hand=True),
    "mini_tree":    dict(size=(1.2, 1.2, 2.0), hand=True),
    "vinegar":      dict(size=(1.3, 1.3, 3.0), hand=True, grip=(0.0, 0.7, -2.5)),
    "pour_stream":  dict(size=(1.0, 1.0, 3.0)),
    "timer_5":      dict(size=(6.0, 1.5, 4.2)), "timer_1": dict(size=(6.0, 1.5, 4.2)),
    "school_bell":  dict(size=(3.4, 1.6, 4.0)),
    "a_plus":       dict(size=(5.0, 0.4, 6.3)),
    "pluto":        dict(size=(3.7, 3.5, 3.3)),
    **{"planet_" + n: dict(size=(5.0, 4.0, 4.0)) for n in "red blue ring".split()},
    "solar_system": dict(size=(13.0, 2.4, 6.0)),
    "bridge":       dict(size=(32.0, 6.0, 10.2)),
    "car":          dict(size=(6.0, 3.0, 3.2)),
    # "Don't Say Lock In" (2026-12-28)
    "vault_frame":  dict(size=(13.0, 1.0, 10.5)), "vault_door": dict(size=(8.4, 1.4, 7.8)), "vault_door_green": dict(size=(8.4, 1.4, 7.8)),
    "steel_wall":   dict(size=(10.0, .8, 10.4)), "cell_wall": dict(size=(4.8, .1, .28)),
    "study_desk":   dict(size=(5.5, 2.4, 3.05)), "desk_mess": dict(size=(4.6, 1.8, 1.0)), "pencil_army": dict(size=(5.0, 1.6, 1.9)),
    "shavings":     dict(size=(4.4, 3.2, 1.0)), "history_book": dict(size=(3.0, .5, 3.8)),
    "book_hand":    dict(size=(2.7, .3, 1.4), hand=True, grip=(-1.4, -.3, -1.9)),
    **{"book_page_%d" % n: dict(size=(9.4, .7, 6.6)) for n in (1, 6, 12)},
    "study_plan":   dict(size=(8.9, .5, 10.2)), "exam_calendar": dict(size=(7.6, .5, 7.8)), "tax_pile": dict(size=(4.8, 2.4, 5.2)),
    "gym_kit":      dict(size=(11.0, 3.4, .25)), "home_sign": dict(size=(7.4, .4, 3.0)), "ceiling_shine": dict(size=(6.8, 6.8, .2)),
    "sponge":       dict(size=(1.5, .8, 1.3), hand=True), "giant_beard": dict(size=(1.8, 1.0, 4.2)), "guard_cap": dict(size=(1.8, 2.2, 1.0)),
    "timer_4":      dict(size=(6.0, 1.5, 4.2)), "timer_10": dict(size=(6.0, 1.5, 4.2)),
    # "I'll Wait" (2026-12-28)
    "door_wall": dict(size=(13.0, .7, 10.0)), "door_wall_hall": dict(size=(13.0, .7, 10.0)), "door_wall_home": dict(size=(13.0, .7, 10.0)),
    "class_leaf": dict(size=(4.2, .5, 7.2)), "room12_leaf": dict(size=(4.2, .5, 7.2)), "home_leaf": dict(size=(4.2, .5, 7.2)),
    "padlock": dict(size=(2.3, .8, 2.9)), "pupil_desk": dict(size=(3.0, 1.8, 2.9)),
    "finn_beard": dict(size=(1.5, .8, 2.2)), "red_nose": dict(size=(.4, .4, .4)), "veil": dict(size=(1.8, 1.8, 3.0)), "head_web": dict(size=(3.4, 1.4, 2.0)),
    "chips_bag": dict(size=(1.05, .5, 1.55), hand=True), "cobweb": dict(size=(3.2, .1, 3.2)), "no_pencil": dict(size=(5.0, .6, 5.1)), "tree": dict(size=(4.0, 3.0, 9.5)),
    **{n: dict(size=(6.0, 1.5, 4.2)) for n in "wait_100 wait_056 wait_010 wait_005 wait_003 wait_002 wait_001 clock_259".split()},
    # "Steal a Brainrot" (2026-12-28); kevin_arms*, kevin_up and soot are worn
    **{n: dict(size=(2.6, 8.6, 3.7)) for n in "kevin kevin_toast kevin_tag kevin_tag_toast kevin_sleep".split()},
    **{n: dict(size=(5.0, 1.6, 2.2)) for n in "kevin_arms kevin_arms_toast kevin_up".split()},
    "banana_bro": dict(size=(2.8, 1.6, 4.8)), "gerald": dict(size=(2.6, 2.4, 3.3)), "gerald_sleep": dict(size=(2.6, 2.4, 3.3)),
    "couch": dict(size=(8.2, 3.0, 3.7)), "fridge": dict(size=(3.4, 3.0, 7.4)), "big_stairs": dict(size=(9.2, 3.0, 9.4)), "landing": dict(size=(9.0, 3.4, 13.6)),
    "mail_leaf": dict(size=(4.2, .5, 7.2)), "closet": dict(size=(8.6, 3.8, 9.2)), "closet_door": dict(size=(4.1, .5, 8.9)), "closet_gap": dict(size=(8.4, .5, 8.9)),
    "bathtub": dict(size=(7.0, 3.6, 4.0)), "bathtub_foam": dict(size=(7.0, 3.6, 4.0)),
    "toast_slice": dict(size=(1.0, .3, 1.0), hand=True), "toast_fly": dict(size=(1.6, .4, 1.6)), "toast_plate": dict(size=(2.6, 2.6, 1.7), hand=True, grip=(0.0, .1, -2.6)),
    "house_key": dict(size=(.6, .2, 1.75), hand=True), "rare_stand": dict(size=(5.4, 4.6, 2.3)),
    **{"house_%s_%s" % (c, l): dict(size=(11.0, 6.4, 11.0)) for c in "abc" for l in ("dark", "lit")},
    "empty_lot": dict(size=(13.0, 9.0, .5)), "big_sun": dict(size=(13.0, .6, 10.0)), "family_photo": dict(size=(14.6, .5, 10.2)), "soot": dict(size=(1.8, 1.6, .8)),
    # "Never Skip DEREK" (2027-01-01)
    "kitchen_table": dict(size=(7.0, 2.8, 3.05)), "door_wall_derek": dict(size=(13.0, .7, 10.0)), "phone_stand": dict(size=(1.5, .7, 2.4)), "spoon": dict(size=(.5, .3, 2.0), hand=True), "fridge_open": dict(size=(6.0, 3.6, 8.8)), "phone_fish": dict(size=(5.4, 1.0, 8.8)),
    "red_arrow": dict(size=(5.7, .7, 4.5)), "red_arrow_right": dict(size=(5.7, .7, 4.5)), "red_arrow_down": dict(size=(4.5, .7, 5.7)),
    "red_arrow_you": dict(size=(4.5, 6.3, 4.5)), "arrow_bed": dict(size=(5.7, .7, 4.5)),
    "ring_light": dict(size=(3.6, 1.6, 8.4)), "video_camera": dict(size=(1.3, 2.6, 1.6), hand=True), "video_camera_face": dict(size=(1.3, 2.6, 1.6)),
    "fishing_rod": dict(size=(.5, .5, 6.4), hand=True), "fish_line": dict(size=(1.3, .8, 6.9)), "slipper": dict(size=(1.1, 2.1, 1.1), hand=True),
    "soup_can": dict(size=(2.1, 2.1, 2.6)), "soup_hand": dict(size=(1.3, 1.3, 1.6), hand=True), "soup_banner": dict(size=(7.6, .3, 1.7)),
    "video_screen": dict(size=(10.2, .8, 10.4)), "like_button": dict(size=(3.6, .6, 1.5)), "sub_button": dict(size=(6.4, .6, 1.7)), "sub_done": dict(size=(7.0, .6, 1.7)),
    "sub_bell": dict(size=(1.3, 1.3, 1.6)), "phone_toast": dict(size=(5.4, 1.0, 8.8)), "phone_next": dict(size=(5.4, 1.0, 8.8)), "confetti": dict(size=(10.0, 3.0, 9.0)),
    "part_two": dict(size=(8.0, .5, 4.4)),
}
# items worn on a body part instead of held: {"who", "do": "wear", "item": "cape", "at", "until"}
WEAR = {"video_camera_face": "Head", "kevin_arms": "Torso", "kevin_arms_toast": "Torso", "kevin_up": "Torso", "soot": "Head", "finn_beard": "Head", "red_nose": "Head", "veil": "Head", "head_web": "Torso", "giant_beard": "Head", "guard_cap": "Head", "cape": "Torso", "glasses3d": "Head",
        "foam": "Head", "cake_hat": "Head", "nightcap": "Head", "party_hat": "Head", "sock_hat": "Head",
        "blanket": "Torso", "headset": "Head", "pacifier": "Head", "white_beard": "Head", "chef_hat": "Head", "ankle_monitor": "Right Leg",
        "glue_hand_r": "Right Arm", "glue_hand_l": "Left Arm",
        "blanket": "Torso", "headset": "Head",
        "dot_forehead": "Head", "dot_nose": "Head", "dot_tie": "Torso", "shades": "Head", "mouth_sandwich": "Head",
        "blanket": "Torso", "headset": "Head",
        "lava_hat": "Head", "lava_specs": "Head", "lava_vest": "Torso", "pluto": "Torso",
        "paper_shoe_l": "Left Leg", "paper_shoe_r": "Right Leg"}
HAND = {k for k, v in PROPS.items() if v.get("hand")}

# Furniture tops per set: name -> (x0, y0, x1, y1, z). A prop "on" one gets z = top and x/y clamped inside.
SURFACES = {
    "dining_room": {"dining_table": (-10.0, -8.4, 10.0, -3.6, 3.05)},
    "bedroom": {"desk": (8.7, -0.5, 11.6, 5.3, 3.15), "bed": (-11.4, -8.0, -5.4, 2.0, 2.5)},
    "cafeteria": {"caf_table_l": (-26.0, 3.8, -17.0, 6.2, 3.1), "caf_table_r": (17.0, 3.8, 26.0, 6.2, 3.1)},
    "map_room": {"desk": (-4.0, -4.4, 4.0, -1.6, 3.1)},
}


# Seats per set: name -> (x, y, yaw, h). yaw = the way the sitter faces (0 = toward the camera side +y).
SEATS = {
    "dining_room": {"chair%d" % (i + 1): (x, -10.0, 0.0, 1.55) for i, x in enumerate((-8, -4, 0, 4, 8))},
    "park": {"bench%d" % (i + 1): (x, -4.6, 0.0, 1.45) for i, x in enumerate((-22.0, -6.0, 10.0, 34.0))},
    "school_front": {"bench": (30.0, 3.9, 0.0, 1.6)},
    "bedroom": {"bed": (-5.9, -3.0, -90.0, 2.5)},
    "map_room": {"chair": (0.0, -6.4, 0.0, 1.6)},
}
SEATS["garage"] = {"desk": (0.0, -1.2, 0.0, 1.5)}
SEATS["bus_inside"] = {"seat%d" % (i + 1): (x, -2.6, 0.0, 1.6) for i, x in enumerate((-9.0, -4.5, 0.0, 4.5))}
SEATS["bus_inside"]["driver"] = (9.6, -1.4, -50.0, 1.6)
SEATS["vince_room"] = {"bed": (-6.4, -2.0, -30.0, 2.5)}
SEATS["classroom"] = {"chair1": (-6.0, -1.5, -40.0, 1.5), "chair2": (6.0, -1.5, 40.0, 1.5)}
CINEMA_X = tuple(-15.6 + 3.9 * i for i in range(9))      # 9 seats a row, r0 = front row, s4 = the middle
SEATS["cinema"] = {"r%ds%d" % (r, i): (x, -4.2 * r, 0.0, 1.5 + 1.3 * r) for r in range(4) for i, x in enumerate(CINEMA_X)}
SWING_SEATS = ((-2.2, 0.0), (2.2, 0.0))       # seat offsets inside a swing_set prop; seat top 1.66


def seat(set_name, name, props=()):
    """-> dict(x, y, yaw, h) for a named seat in the set, or "swing1"/"swing2" on a swing_set prop in the beat."""
    import math
    if name.startswith("swing"):
        k = int(name[5:] or 1) - 1
        for p in props:
            if p.get("prop") == "swing_set":
                ox, oy = SWING_SEATS[k]
                c, s = math.cos(math.radians(p.get("yaw", 0))), math.sin(math.radians(p.get("yaw", 0)))
                x, y = p["pos"][0] + ox * c - oy * s, p["pos"][1] + ox * s + oy * c
                return dict(x=x, y=y, yaw=p.get("yaw", 0), h=1.66)
        raise ValueError("sit on %r: the beat has no swing_set prop" % name)
    x, y, yaw, h = SEATS[set_name][name]
    return dict(x=x, y=y, yaw=yaw, h=h)


def grip(name):
    """-> (loc, rot_deg) of a held item in the right arm's space (arm local -z runs shoulder -> fist, arm local +y
    = world up when the arm points forward)."""
    info = PROPS.get(name, {})
    sx, sy, sz = info.get("size", (0.5, 0.5, 0.5))
    loc = info.get("grip", (0.0, -sz * 0.5 + 0.25, -1.6 - max(0.0, sy / 2 - 0.35)))
    return loc, info.get("hold_rot", (-90.0, 0.0, 0.0))


def size(name):
    return PROPS[name]["size"]


def place_on(set_name, on, x=None, y=None):
    """-> (x, y, z) on top of furniture `on` in `set_name` (x/y default to its middle, clamped inside)."""
    x0, y0, x1, y1, z = SURFACES[set_name][on]
    x = (x0 + x1) / 2 if x is None else min(max(x, x0 + 0.5), x1 - 0.5)
    y = (y0 + y1) / 2 if y is None else min(max(y, y0 + 0.5), y1 - 0.5)
    return x, y, z
