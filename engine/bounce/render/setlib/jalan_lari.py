"""jalan_lari: a city boulevard closed for a morning fun run. The road runs along y (start y = 0, finish y = 190), 18 wide.
Spectators stand on the +x side only, so side cameras work from the -x side. Arches and podium are scene props.
"""
import math

import sets as S
from sets import Batch, mat, emit_mat, _noise_mat, plane


def build(rng, lk):
    plane("jl_ground", -900, -900, 900, 900, -0.05, _noise_mat("jl_grass", "#7cc86a", "#6dba5e", scale=14.0, rough=0.95, bump=0.2, detail=4))
    R = Batch("jl_road")
    R.box((0, 70, 0.0), (18.0, 620.0, 0.04), _noise_mat("jl_asphalt", "#737a8c", "#69707f", scale=12.0, rough=0.9, bump=0.12, detail=4))
    white, kerb, red = mat("jl_white", "#fafafa", 0.7), mat("jl_kerb", "#d9dde6", 0.8), mat("jl_red", "#ff4f5e", 0.6)
    for i in range(-24, 38):
        R.box((0, i * 10.0, 0.03), (0.4, 5.0, 0.03), white)
    for sx in (-1, 1):
        R.box((sx * 12.0, 70, 0.12), (6.0, 620.0, 0.3), _noise_mat("jl_pave", "#efe3cf", "#e6d8c0", scale=6.0, rough=0.9, bump=0.1, detail=3))
        for i in range(-60, 95):
            R.box((sx * 9.2, i * 4.0, 0.16), (0.5, 3.98, 0.4), red if i % 2 else kerb)
    R.build(shadows=False)
    B = Batch("jl_side")
    cols = ("#ffb3a7", "#ffd98a", "#9fd8ff", "#c5b3ff", "#a8e6c1", "#ffc9e0")
    glass = mat("jl_glass", "#6fb4e8", 0.2)
    for sx in (-1, 1):
        for i in range(24):                                                  # shops and offices
            y, w, h = -190 + i * 21.0, 18.0, rng.uniform(12, 24) + (24 if (i + (sx > 0)) % 4 == 0 else 0)
            x = sx * (40.0 + rng.uniform(0, 4))
            B.box((x, y, h / 2), (18.0, w, h), mat("jl_wall%d" % (i % 6), cols[(i + (sx > 0) * 2) % 6], 0.85))
            B.box((x, y, h + 0.4), (18.8, w + 0.8, 0.8), kerb)
            for q in range(int(h / 5.5)):
                for j in (-1, 0, 1):
                    B.box((x - sx * 9.05, y + j * 5.4, 4.0 + q * 5.5), (0.2, 3.4, 3.0), glass)
        for i in range(20):                                                  # trees
            y = -150 + i * 21.0 + 6
            tx = 22.0 if sx > 0 else -28.0                                   # room for side cameras
            B.box((tx, y, 2.6), (0.9, 0.9, 5.2), mat("jl_trunk", "#8a5a3a", 0.9))
            B.box((tx, y, 6.8), (5.0, 5.0, 4.0), mat("jl_leaf", "#3fae5a", 0.9), yaw=i * 23)
            B.box((tx, y, 9.4), (3.4, 3.4, 2.4), mat("jl_leaf2", "#5cc873", 0.9), yaw=i * 31)
    for i in range(22):                                                      # a far skyline at both ends
        for y in (-330, 480):
            x, h = -150 + i * 14 + rng.uniform(-3, 3), rng.uniform(30, 85)
            if abs(x) > 14:
                B.box((x, y, h / 2), (12, 12, h), mat("jl_far%d" % (i % 3), ("#a9c6ea", "#b7d2f0", "#9bbbe3")[i % 3], 0.9))
    B.build()
    C = Batch("jl_crowd")
    skin, hair = ("#ffd2a6", "#c98a5a", "#8a5a3c"), ("#2a1d18", "#4a2d1c", "#111111")
    for i in range(-14, 60):                                                 # spectators, +x side
        y, x = i * 4.0 + rng.uniform(-0.8, 0.8), 12.0 + rng.uniform(0, 1.6)
        sh, sk = mat("jl_sh%d" % (i % 6), ("#ff5d73", "#ffd23f", "#3aa0ff", "#5bd08a", "#ff9f45", "#b17bff")[i % 6], 0.8), mat("jl_sk%d" % (i % 3), skin[i % 3], 0.8)
        up = i % 3 == 0
        C.box((x, y, 1.2), (1.0, 1.9, 2.0), mat("jl_pants", "#33415f", 0.9))
        C.box((x, y, 3.2), (1.0, 2.0, 2.0), sh)
        C.box((x, y, 4.85), (1.2, 1.2, 1.2), sk)
        C.box((x + 0.1, y, 5.5), (1.3, 1.3, 0.5), mat("jl_hair%d" % (i % 3), hair[i % 3], 0.9))
        for s in (-1, 1):
            C.box((x, y + s * 1.5, 4.9 if up else 3.2), (0.9, 0.9, 2.0), sk)
            C.box((x - 0.62, y + s * 0.25, 4.95), (0.05, 0.14, 0.26), mat("jl_eye", "#111111", 0.4))
    for i in range(-28, 60):                                                 # barrier with bunting
        C.box((10.2, i * 4.0, 1.5), (0.18, 3.7, 1.5), mat("jl_bar%d" % (i % 2), ("#3aa0ff", "#ffffff")[i % 2], 0.6))
    C.build()
    F = Batch("jl_flags")
    for j in range(8):
        y = 30 + j * 21.0
        for sx in (-1, 1):
            F.box((15.6 if sx > 0 else -25.6, y, 7.5), (0.3, 0.3, 15.0), mat("jl_pole", "#e8ecf4", 0.5))
        for i in range(35):
            u = i / 34
            F.box((-25.6 + 41.2 * u, y, 14.6 - 2.2 * math.sin(math.pi * u)), (0.8, 0.08, 0.95), mat("jl_f%d" % (i % 4), ("#ff4f6d", "#ffffff", "#ffd23f", "#3aa0ff")[i % 4], 0.8))
    F.build(shadows=False)
