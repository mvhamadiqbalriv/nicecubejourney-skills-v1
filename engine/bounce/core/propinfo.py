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
    "mango":        dict(size=(0.9, 0.9, 1.3), hand=True),
    "bowl_broth":   dict(size=(2.5, 2.5, 0.9)),
    "mobil_ucup": dict(size=(6.4, 11.0, 4.7)),
    "mobil_merah": dict(size=(6.4, 11.0, 4.7)),
    "mobil_biru": dict(size=(6.4, 11.0, 6.8)),
    "mobil_putih": dict(size=(6.4, 11.0, 4.7)),
    "mobil_hijau": dict(size=(6.4, 11.0, 6.8)),
    "macet_depan": dict(size=(28.0, 190.0, 4.7)),
    "macet_belakang": dict(size=(28.0, 100.0, 4.7)),
    "bus_basuri": dict(size=(8.0, 27.0, 11.4)),
    "awan": dict(size=(3.6, 6.4, 2.0)),
    "lautan_awan": dict(size=(300.0, 300.0, 8.0)),
    "papan_spbu": dict(size=(12.6, 0.6, 14.0)),
    "kembang_tangan": dict(size=(0.4, 0.4, 2.1), hand=True),
    "jagung": dict(size=(0.5, 0.5, 1.9), hand=True),
    "jagung_bakar": dict(size=(0.5, 1.9, 0.5)),
    "panggangan": dict(size=(3.6, 1.9, 2.4)),
    "bangku": dict(size=(7.6, 1.7, 1.6)),
    "api_merah": dict(size=(20, 20, 20)),
    "api_emas": dict(size=(20, 20, 20)),
    "api_hijau": dict(size=(20, 20, 20)),
    "api_biru": dict(size=(20, 20, 20)),
    "api_pocong": dict(size=(11, 1, 22)),
    "angka_3": dict(size=(11, 1, 13)),
    "angka_2": dict(size=(11, 1, 13)),
    "angka_1": dict(size=(11, 1, 13)),
    "gapura_start": dict(size=(21, 2, 16)),
    "gapura_finis": dict(size=(21, 2, 16)),
    "pita": dict(size=(16.5, 0.1, 4)),
    "medali": dict(size=(1, 0.3, 1.8)),
    "tongkat": dict(size=(0.3, 0.9, 3.4), hand=True),
    "motor": dict(size=(2.1, 5, 3.4)),
    "podium": dict(size=(13.8, 4.3, 2.4)),
    "papan_juara": dict(size=(12, 1, 5)),
    "bayangan": dict(size=(10, 14, 0.1)),
    "confetti": dict(size=(14, 8, 10)),
    "tali": dict(size=(1.4, 1, 0.1)),
    "plang_5m": dict(size=(4.4, 0.5, 6.3)),
    "teko": dict(size=(3.6, 2.4, 2.4)),
    "tutup_teko": dict(size=(1.6, 1.6, 0.5)),
    "lap": dict(size=(1, 0.9, 0.25), hand=True),
    "hp": dict(size=(0.8, 0.15, 1.4), hand=True),
    "nasgor": dict(size=(2.8, 2.8, 1)),
    "sendok": dict(size=(0.5, 0.3, 1.7), hand=True),
    "istana": dict(size=(9, 3, 7.5)),
    "panci_a": dict(size=(2, 0.4, 3.3)),
    "panci_b": dict(size=(1.5, 0.4, 3)),
    "panci_c": dict(size=(1.7, 0.4, 3.1)),
    "telur": dict(size=(0.7, 0.7, 0.8)),
    "asap": dict(size=(4, 3, 4)),
    "kursi_kecil": dict(size=(1.7, 1.6, 3.3)),
    "cahaya_hp": dict(size=(0.1, 0.1, 0.1)),
    "kentongan": dict(size=(0.9, 0.9, 3.2)),
    "senter": dict(size=(0.6, 0.6, 1.4), hand=True),
    "sorot": dict(size=(0.1, 0.1, 0.1)),
    "rekap_1": dict(size=(5, 0.4, 9.4)),
    "rekap_2": dict(size=(5, 0.4, 9.4)),
    "rekap_3": dict(size=(5, 0.4, 9.4)),
    "lilin": dict(size=(1, 1, 1.2)),
    "pintu_lift": dict(size=(3.1, 0.4, 9)), "pintu_1997": dict(size=(3.1, 0.4, 9)), "pintu_2007": dict(size=(3.1, 0.4, 9)), "pintu_2017": dict(size=(3.1, 0.4, 9)),
    "lampu_merah": dict(size=(1, 1, 0.7)), "kursi_kantor": dict(size=(3, 3, 5.5)), "dispenser": dict(size=(1.7, 1.9, 3.4)), "galon": dict(size=(1.8, 1.8, 2.5)),
    "papan_licin": dict(size=(1.7, 1.8, 2.8)), "kertas": dict(size=(1.6, 2, 2.1)), "lembar": dict(size=(1, 1.35, 0.1)), "robot_pel": dict(size=(2, 2, 1.7)),
    "layar_siap": dict(size=(2.9, 0.1, 2.5)), "layar_telat": dict(size=(2.9, 0.1, 2.5)),
    "samsak": dict(size=(2.6, 2.6, 8)), "timbangan": dict(size=(4.2, 3.4, 9.5)), "jarum_timbang": dict(size=(0.2, 0.4, 1.8)), "angka_4kg": dict(size=(2.4, 0.1, 0.9)),
    "garis_lari": dict(size=(6.4, 2, 0.1)), "speaker": dict(size=(2.2, 1.6, 3.6)), "hp_vc": dict(size=(1.7, 0.9, 3.3)), "bingkai_hp": dict(size=(14, 0.3, 16)), "uang": dict(size=(1.7, 0.9, 0.1)),
    "roti_asin": dict(size=(2, 1.1, 0.8)), "roti_polos": dict(size=(2, 1.1, 0.8)), "garam_butir": dict(size=(0.7, 0.7, 0.7)),
    "sikat_gigi": dict(size=(0.2, 0.3, 1.5), hand=True), "papan_nama": dict(size=(3.3, 0.2, 1.3)), "tiang_lurus": dict(size=(1.7, 1.7, 17)),
    "tiang_bengkok": dict(size=(12, 1.7, 14)), "lubang_buto": dict(size=(14, 4, 14.5)), "buku_dongeng": dict(size=(38, 1, 46)),
    "ombak_1": dict(size=(42, 1, 9)), "ombak_2": dict(size=(42, 1, 9)), "garam_lempar": dict(size=(6, 2, 5)),
    "api_lilin": dict(size=(0.3, 0.3, 0.6)),
    "asap_abu": dict(size=(4, 3, 4.5)),
    "sendal": dict(size=(1, 1.8, 0.5)),
    "ayam": dict(size=(1.3, 2, 2.5)),
    "jemuran": dict(size=(10, 0.2, 2.2)),
    "sarung_jalan": dict(size=(2.8, 5, 2.8)),
    "sarung_bale": dict(size=(3.2, 2.2, 0.3)),
    "disko_a": dict(size=(0.1, 0.1, 0.1)),
    "disko_b": dict(size=(0.1, 0.1, 0.1)),
    "disko_c": dict(size=(0.1, 0.1, 0.1)),
    "disko_d": dict(size=(0.1, 0.1, 0.1)),
    "bowl_full":    dict(size=(2.5, 2.5, 1.3)),
    "fried_egg":    dict(size=(1.5, 1.3, 0.3)),
    "celengan":     dict(size=(1.9, 2.6, 2.9)),
    "moth":         dict(size=(2.0, 0.9, 0.5)),
    "cash":         dict(size=(1.4, 0.2, 0.8), hand=True),
    "note":         dict(size=(1.4, 0.3, 2.0)),
    "cookie_big":   dict(size=(1.6, 1.6, 0.26), hand=True),
    "racket":       dict(size=(1.6, 4.5, 0.15), hand=True, grip=(0.0, 0.3, -1.75), hold_rot=(0.0, 0.0, 0.0)),
    "shuttlecock":  dict(size=(1.1, 1.1, 1.3)),
    "badminton_court": dict(size=(22.0, 14.8, 4.9)),
    "pk_block_0": dict(size=(5, 5, 1.2)), "pk_block_1": dict(size=(5, 5, 1.2)), "pk_block_2": dict(size=(5, 5, 1.2)),
    "pk_block_3": dict(size=(5, 5, 1.2)), "pk_block_4": dict(size=(5, 5, 1.2)), "pk_block_5": dict(size=(5, 5, 1.2)),
    "pk_platform": dict(size=(12, 12, 2.4)), "pk_flag": dict(size=(4, 1, 8.4)),
    "sail_boat": dict(size=(26, 8.3, 17)), "water_spout": dict(size=(2, 2, 3.4)), "captain_hat": dict(size=(2.5, 2.5, 0.9)),
    "shark_fin": dict(size=(4, 0.9, 3.3)),
    "starfighter": dict(size=(20, 13.5, 5.3)), "power_crystal": dict(size=(1.4, 1.4, 2.0)), "crystal_pedestal": dict(size=(4.4, 4.4, 2.95)),
    "laser_blue": dict(size=(0.5, 5.6, 0.5), hand=True, grip=(0.0, 0.3, -1.75), hold_rot=(0.0, 0.0, 0.0)),
    "laser_red": dict(size=(0.5, 5.6, 0.5), hand=True, grip=(0.0, 0.3, -1.75), hold_rot=(0.0, 0.0, 0.0)),
    "laser_hilt": dict(size=(0.5, 1.3, 0.5), hand=True, grip=(0.0, 0.3, -1.75), hold_rot=(0.0, 0.0, 0.0)),
    "sword":        dict(size=(1.5, 5.0, 0.34), hand=True, grip=(0.0, 0.45, -1.75), hold_rot=(0.0, 0.0, 0.0)),
}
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
