"""toko_roti: a bakery on a sunny morning street. Shop front at y -6: serving window x -8..0 with a counter (top z 3.3, front y -4.4),
the cashier stands at (-4, -7.6, 0.6); plain wall x 3..19 for the queue; the shop roof is at z 17. +x is on the left of the screen.
The storybook stage for the flashback is empty ground at x 140 (backdrop is a prop). Pavement y -6..6, road y 8..20.
"""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, _noise_mat, plane


def build(rng, lk):
    plane("tr_ground", -900, -900, 900, 900, -0.05, _noise_mat("tr_grass", "#7cc86a", "#6dba5e", scale=14.0, rough=0.95, bump=0.2, detail=4))
    P = Batch("tr_path")
    P.box((40, 1.0, 0.0), (420.0, 14.0, 0.1), _noise_mat("tr_pave", "#f0dfc6", "#e5d2b6", scale=7.0, rough=0.9, bump=0.12, detail=3))
    j = mat("tr_joint", "#d3bd9d", 0.95)
    for i in range(-34, 60):
        P.box((i * 3.5, 1.0, 0.055), (0.1, 14.0, 0.02), j)
    for y in (-2.5, 1.0, 4.5):
        P.box((40, y, 0.055), (420.0, 0.1, 0.02), j)
    P.box((40, 8.3, 0.1), (420, 0.6, 0.4), mat("tr_kerb", "#f6f2ea", 0.8))
    P.box((40, 18.0, -0.01), (420, 19.0, 0.06), _noise_mat("tr_road", "#737a8c", "#69707f", scale=12.0, rough=0.9, bump=0.12, detail=4))
    P.build(shadows=False)
    B = Batch("tr_shop")
    wall, cream, wood, dark = mat("tr_wall", "#ffd9a0", 0.85), mat("tr_cream", "#fff6e2", 0.8), mat("tr_wood", "#b9743a", 0.7), mat("tr_dark", "#7a4a26", 0.8)
    red, white, glass, warm = mat("tr_red", "#ff6b5e", 0.7), mat("tr_white", "#ffffff", 0.7), mat("tr_glass", "#8fd0f5", 0.2), emit_mat("tr_warm", "#fff0cf", 1.1)
    B.box((11.0, -12.0, 8.5), (22.0, 12.0, 17.0), wall)                                    # solid part (queue side)
    B.box((-11.0, -12.0, 8.5), (6.0, 12.0, 17.0), wall)
    B.box((-4.0, -12.0, 13.0), (8.0, 12.0, 8.0), wall)                                     # above the serving window
    B.box((-4.0, -13.5, 4.5), (8.0, 0.3, 9.0), cream)                                      # inside
    B.box((-4.0, -9.8, 0.3), (8.0, 7.6, 0.6), dark)
    B.box((-4.0, -5.2, 1.6), (8.4, 1.4, 3.2), wood)                                        # counter
    B.box((-4.0, -5.1, 3.25), (9.0, 1.9, 0.2), mat("tr_top", "#e0a062", 0.6))
    for i in range(3):
        B.box((-4.0, -13.0, 3.4 + i * 1.9), (7.4, 0.9, 0.18), wood)
        for q in range(6):
            if (i + q) % 4:
                B.box((-6.8 + q * 1.1, -12.9, 3.85 + i * 1.9), (0.85, 0.6, 0.5), mat("tr_bread%d" % (q % 3), ("#e2993f", "#c97b2b", "#f0b45c")[q % 3], 0.5))
    B.box((-4.0, -6.0, 9.15), (9.0, 0.5, 0.5), wood)
    for i in range(10):                                                                    # striped awning
        B.box((-8.6 + i * 1.02, -4.6, 9.4), (1.02, 3.4, 0.25), red if i % 2 else white)
        B.box((-8.6 + i * 1.02, -2.95, 9.0), (1.02, 0.15, 0.9), red if i % 2 else white)
    B.box((3.0, -11.8, 17.4), (40.0, 13.4, 0.9), red)
    B.box((3.0, -12.0, 18.2), (37.0, 11.0, 0.9), white)
    B.box((-4.0, -5.7, 12.2), (9.6, 0.4, 2.6), dark)
    B.box((-4.0, -5.48, 12.2), (9.0, 0.1, 2.1), cream)
    B.box((11.0, -5.9, 1.0), (22.0, 0.3, 2.0), wood)
    for x in (24.2,):
        B.box((x, -5.8, 4.4), (0.1, 0.1, 0.1), wood)
    cols = ("#ffb3a7", "#a8e6c1", "#9fd8ff", "#ffe08a", "#c5b3ff", "#ffc9e0")
    for i, x in enumerate((-92, -70, -48, -26, 34, 56, 78, 100, 182, 204)):           # neighbours
        h = 13 + (i * 5) % 9
        B.box((x, -13.0, h / 2), (20.0, 12.0, h), mat("tr_n%d" % (i % 6), cols[i % 6], 0.85))
        B.box((x, -12.8, h + 0.4), (21.0, 13.0, 0.8), white)
        B.box((x - 4.5, -6.9, 3.4), (4.2, 0.2, 6.8), dark)
        for q in (-0.5, 3.8, 7.8):
            B.box((x + q, -6.9, 8.8), (2.8, 0.2, 3.0), glass)
        B.box((x + 4.0, -6.9, 3.8), (7.0, 0.2, 4.2), glass)
        B.box((x, -5.9, 6.4), (19.0, 2.2, 0.3), mat("tr_a%d" % (i % 3), ("#ff8f5e", "#4fb0f5", "#5cc873")[i % 3], 0.8))
    for x in (-19, 32, 67, 111):
        B.box((x, -3.6, 0.7), (2.6, 2.6, 1.4), mat("tr_pot", "#c4623a", 0.8))
        B.box((x, -3.6, 3.4), (0.6, 0.6, 4.6), dark)
        B.box((x, -3.6, 6.6), (4.2, 4.2, 3.6), mat("tr_leaf", "#3fae5a", 0.9), yaw=20)
        B.box((x, -3.6, 9.0), (2.8, 2.8, 2.2), mat("tr_leaf2", "#5cc873", 0.9), yaw=50)
    for i in range(30):                                                                    # skyline
        x, h = -190 + i * 15 + rng.uniform(-3, 3), rng.uniform(26, 62)
        B.box((x, -95, h / 2), (13, 12, h), mat("tr_far%d" % (i % 3), ("#a9c6ea", "#b7d2f0", "#9bbbe3")[i % 3], 0.9))
    B.build()
    K.text("ROTI HANGAT", (-4.0, -5.4, 11.75), 1.15, "#c8452f", emit=0.2)
    S.point((-4.0, -8.5, 8.2), "#ffe0ad", 420.0, 1.0)
    S.point((-4.0, -1.5, 6.5), "#fff0d8", 650.0, 1.5)
