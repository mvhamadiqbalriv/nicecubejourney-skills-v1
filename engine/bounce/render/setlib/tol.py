"""tol: a toll road at night, three lanes along y, travel direction -y (away from the usual camera). Lanes at x = -11, 0, 11.
Empty: the cars are props (render/props_jalan.py), so the jam can disappear. Hills, a city glow and lamp posts both ways.
"""
import math

import sets as S
from sets import Batch, mat, emit_mat, _noise_mat, plane


def build(rng, lk):
    grass = _noise_mat("tl_grass", "#2f7a4c", "#27683f", scale=14.0, rough=0.95, bump=0.3, detail=4)
    road = _noise_mat("tl_road", "#5a5d6e", "#50535f", scale=14.0, rough=0.85, bump=0.15, detail=4)
    white, steel = mat("tl_white", "#f4f4f4", 0.7), mat("tl_steel", "#aab2c2", 0.4)
    plane("tl_ground", -900, -900, 900, 900, -0.02, grass)
    R = Batch("tl_road")
    R.box((0, 0, 0.0), (38.0, 900.0, 0.04), road)
    for sx in (-1, 1):
        R.box((sx * 17.0, 0, 0.03), (0.35, 900.0, 0.03), mat("tl_yellow", "#ffd23f", 0.7))
        for i in range(-32, 33):
            R.box((sx * 5.5, i * 9.0, 0.03), (0.35, 4.5, 0.03), white)
    R.build(shadows=False)
    B = Batch("tl_side")
    for sx in (-1, 1):
        B.box((sx * 19.3, 0, 1.9), (0.3, 700.0, 0.9), steel)
        for i in range(-45, 46):
            B.box((sx * 19.4, i * 7.0, 0.9), (0.4, 0.4, 1.9), steel)
        for i in range(-10, 7):
            y = i * 34.0 - 12.0
            B.box((sx * 22.0, y, 10.0), (0.5, 0.5, 20.0), steel)
            B.box((sx * 19.8, y, 20.0), (5.0, 0.4, 0.4), steel)
            B.box((sx * 17.8, y, 19.75), (2.2, 0.9, 0.35), emit_mat("tl_lamp", "#ffe2a0", 7.0))
    for i in range(46):                                                     # roadside trees
        sx = 1 if i % 2 else -1
        x, y, s = sx * rng.uniform(30, 58), -230 + i * 10.0, rng.uniform(3.4, 6.0)
        B.box((x, y, s * 0.7), (1.0, 1.0, s * 1.4), mat("tl_trunk", "#5a4030", 0.9))
        B.box((x, y, s * 1.7), (s, s, s * 1.1), mat("tl_leaf", "#2c7d50", 0.9), yaw=i * 23)
        B.box((x, y, s * 2.4), (s * 0.7, s * 0.7, s * 0.8), mat("tl_leaf2", "#3d9b62", 0.9), yaw=i * 31)
    for i in range(26):                                                     # the city they are trying to leave or reach
        for sy in (-1, 1):
            x, h = -165 + i * 13.0 + rng.uniform(-3, 3), rng.uniform(14, 52)
            y = sy * (330 + rng.uniform(0, 30))
            if abs(x) < 14:
                continue
            B.box((x, y, h / 2), (10.0, 10.0, h), mat("tl_city%d" % (i % 3), ("#24305e", "#2b3a70", "#1f2a52")[i % 3], 0.9))
            for q in range(int(h / 7)):
                B.box((x + rng.uniform(-3, 3), y - sy * 5.1, 4 + q * 7), (1.6, 0.2, 1.8), emit_mat("tl_win", "#ffd98a", 2.0))
    B.build()
    for sy in (-24, 10):
        for sx in (-1, 1):
            S.point((sx * 15.0, sy, 17.0), "#ffd9a0", 5200.0, 1.5)
