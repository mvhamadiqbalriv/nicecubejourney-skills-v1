"""rooftop: flat roof of a Jakarta boarding house on New Year's Eve, 32 x 22, floor z = 0, city far below behind it (-y).
Clothes line at the back on screen-left (+x), water tank on screen-right, string lights over the stage.
"""
import math

import sets as S
from sets import Batch, mat, emit_mat, _noise_mat, plane, cutaway


def build(rng, lk):
    floor = _noise_mat("rf_floor", "#8d8794", "#7f7988", scale=9.0, rough=0.9, bump=0.2, detail=4)
    wall, cap = _noise_mat("rf_wall", "#e6a35c", "#d89450", scale=5.0, rough=0.9, bump=0.15, detail=4), mat("rf_cap", "#f4ead2", 0.8)
    pole, wood = mat("rf_pole", "#4b5060", 0.6), mat("rf_wood", "#a9713f", 0.7)
    plane("rf_city_ground", -900, -900, 900, 900, -60.0, mat("rf_ground", "#141b3d", 0.95))
    B = Batch("rf_roof")
    B.box((0, 0, -0.5), (32.0, 22.0, 1.0), floor)
    B.box((0, 0, -30.5), (31.0, 21.0, 59.0), wall)
    for i in range(-3, 4):
        B.box((i * 4.6, 0, 0.012), (0.1, 22.0, 0.02), pole)
    for i in range(-2, 3):
        B.box((0, i * 4.6, 0.012), (32.0, 0.1, 0.02), pole)
    B.box((0, -10.6, 1.1), (32.0, 0.8, 2.2), wall)
    B.box((0, -10.6, 2.3), (32.6, 1.1, 0.25), cap)
    B.build()
    for sx in (-1, 1):
        W = Batch("rf_side%d" % sx)
        W.box((sx * 15.6, 0, 1.1), (0.8, 21.0, 2.2), wall)
        W.box((sx * 15.6, 0, 2.3), (1.1, 21.4, 0.25), cap)
        cutaway(W.build(), (sx * 15.6, 0, 0), (-sx, 0, 0))
    B = Batch("rf_stuff")
    for x in (6.0, 14.0):                                                    # clothes line
        B.box((x, -8.4, 3.4), (0.22, 0.22, 6.8), pole)
    B.box((10.0, -8.4, 6.6), (8.0, 0.08, 0.08), cap)
    for i, (c, w, h) in enumerate((("#4f8fe0", 1.6, 2.2), ("#e2566a", 1.4, 1.8), ("#f7f7f7", 1.9, 2.6), ("#3aa776", 1.3, 1.7))):
        B.box((7.2 + i * 1.95, -8.4, 6.5 - h / 2), (w, 0.16, h), mat("rf_cloth%d" % i, c, 0.95))
    for sx in (-1, 1):                                                       # water tank on its stand
        for sy in (-1, 1):
            B.box((-11.0 + sx * 1.6, -7.0 + sy * 1.4, 1.6), (0.35, 0.35, 3.2), pole)
    B.box((-11.0, -7.0, 3.3), (4.4, 3.9, 0.3), wood)
    B.cone((-11.0, -7.0, 3.45), 2.0, 2.0, 4.0, mat("rf_tank", "#ff8a2b", 0.45), sides=20)
    B.cone((-11.0, -7.0, 7.45), 2.0, 0.7, 0.9, mat("rf_tank", "#ff8a2b", 0.45), sides=20)
    for i, x in enumerate((-6.4, -5.0)):
        B.box((x, -9.2, 0.6), (1.1, 1.1, 1.2), mat("rf_pot", "#c4623a", 0.8))
        B.box((x, -9.2, 1.9), (1.4, 1.4, 1.5), mat("rf_leaf", "#3aa35a", 0.8), yaw=20 + 30 * i)
    cols = ("#ffe2a0", "#ff8fa3", "#8fd8ff", "#b6f09c")
    for x in (-15.0, 15.0):
        B.box((x, -10.0, 5.2), (0.25, 0.25, 10.4), pole)
    for i in range(21):                                                      # string lights along the back
        u = i / 20
        B.box((-15 + 30 * u, -10.0, 10.2 - 2.4 * math.sin(math.pi * u)), (0.36, 0.36, 0.42), emit_mat("rf_b%d" % (i % 4), cols[i % 4], 6.0))
    B.build()
    C = Batch("rf_city")
    for i in range(120):
        a = rng.uniform(-1.15, 1.15)
        d = rng.uniform(85, 330)
        x, y = d * math.sin(a), -d * math.cos(a)
        w, top = rng.uniform(9, 18), rng.uniform(-38, -12) + (rng.uniform(5, 34) if d > 170 and i % 3 == 0 else 0)
        C.box((x, y, (top - 60) / 2), (w, w, top + 60), mat("rf_b%d" % (10 + i % 4), ("#26305f", "#303b74", "#212a55", "#3a3f78")[i % 4], 0.9))
        for q in range(int((top + 60) / 8)):
            for s in (-1, 1):
                if rng.random() < 0.6:
                    C.box((x + s * w * 0.24, y + w / 2 + 0.1, top - 3.5 - q * 7), (w * 0.2, 0.2, 2.4), emit_mat("rf_win%d" % (q % 2), ("#ffd98a", "#ffc36b")[q % 2], 1.8))
    C.cone((-34.0, -190.0, -60.0), 5.0, 2.6, 78.0, mat("rf_monas", "#e9e4d8", 0.7), sides=4)          # a slim monument with a golden flame
    C.box((-34.0, -190.0, 19.0), (9.0, 9.0, 1.6), mat("rf_monas", "#e9e4d8", 0.7))
    C.cone((-34.0, -190.0, 20.0), 2.8, 0.2, 7.0, emit_mat("rf_flame", "#ffc531", 3.0), sides=10)
    C.build(shadows=False)
    S.point((0.0, 6.0, 10.0), "#ffd9a8", 1500.0, 1.5)
    S.point((8.0, -5.0, 8.0), "#ffc890", 700.0, 1.0)
    S.point((-8.0, -5.0, 8.0), "#a8c8ff", 600.0, 1.0)
