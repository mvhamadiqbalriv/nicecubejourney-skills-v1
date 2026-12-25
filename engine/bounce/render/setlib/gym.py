"""gym: a cheerful neighbourhood gym, back wall front at y -7.5. Sign HARGA PER KEPALA at x -5 z 10.6; front desk x -9.5..-5.5 (y 0.6, top 3.4);
punching bag hook at (0.5, -3, 13); bench x 12 (top 1.7); treadmill x 18 (belt top 0.85); pull-up bar x 25 (z 7.6); mat x 32.
x 200: two floors to show both at once: living room (z 0, sofa seat z 1.75, y -2.6) and above it a piece of the gym (floor z 10.9).
x 300..345: the street in front of the house (door at x 334). +x is on the left of the screen.
"""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, _noise_mat, plane


def _rack(B, x, y, z, metal, dark, cols):
    for i in range(2):
        B.box((x, y, z + 1.0 + 1.5 * i), (5.4, 1.1, 0.2), metal)
        for q in range(4):
            c = cols[(i * 4 + q) % len(cols)]
            B.box((x - 2.0 + 1.33 * q, y, z + 1.42 + 1.5 * i), (0.9, 0.22, 0.22), metal)
            for s in (-1, 1):
                B.box((x - 2.0 + 1.33 * q + s * 0.38, y, z + 1.45 + 1.5 * i), (0.28, 0.7, 0.7), c)
    for s in (-1, 1):
        B.box((x + s * 2.7, y, z + 1.6), (0.2, 1.1, 3.2), dark)


def build(rng, lk):
    plane("gy_ground", -900, -900, 900, 900, -0.06, _noise_mat("gy_grass", "#7cc86a", "#6dba5e", scale=14.0, rough=0.95, bump=0.2, detail=4))
    wall, wall2, stripe, white = mat("gy_wall", "#6fd0cf", 0.85), mat("gy_wall2", "#48a7ad", 0.85), mat("gy_stripe", "#ffd93b", 0.8), mat("gy_white", "#f7f7fb", 0.7)
    dark, metal, wood, mirror = mat("gy_dark", "#2a2b38", 0.6), mat("gy_metal", "#c9d3e0", 0.3), mat("gy_wood", "#c98a4e", 0.7), mat("gy_mirror", "#bfe6f2", 0.15)
    red, pink, lime = mat("gy_red", "#e8394a", 0.6), mat("gy_pink", "#ff6fae", 0.6), mat("gy_lime", "#9be04a", 0.6)
    F = Batch("gy_floor")
    F.box((12, 3.0, 0.0), (66, 22, 0.1), _noise_mat("gy_rubber", "#9aa3bd", "#8d96b2", scale=30.0, rough=0.9, bump=0.1, detail=4))
    for i in range(-5, 12):
        F.box((i * 4.0, 3.0, 0.055), (0.07, 22, 0.02), mat("gy_joint", "#7d86a3", 0.95))
    for y in (-4, 0, 4, 8, 12):
        F.box((12, y, 0.055), (66, 0.07, 0.02), mat("gy_joint2", "#7d86a3", 0.95))
    F.build(shadows=False)
    B = Batch("gy_room")
    B.box((12, -8.0, 13), (68, 1.0, 26), wall)
    B.box((12, -7.45, 1.4), (68, 0.15, 2.8), wall2)
    B.box((12, -7.42, 2.95), (68, 0.15, 0.35), stripe)
    B.box((-21.5, 2, 13), (1.0, 20, 26), wall2)
    B.box((45.5, 2, 13), (1.0, 20, 26), wall2)
    # sign
    B.box((-5.0, -7.3, 10.6), (9.2, 0.3, 4.9), dark)
    B.box((-5.0, -7.12, 10.6), (8.7, 0.2, 4.4), white)
    B.box((-5.0, -7.0, 12.55), (8.7, 0.1, 0.5), pink)
    # front desk
    B.box((-7.5, 0.6, 1.6), (4.4, 1.9, 3.2), wood)
    B.box((-7.5, 0.7, 3.3), (4.8, 2.3, 0.2), white)
    B.box((-7.5, 1.58, 1.7), (3.6, 0.1, 1.2), pink)
    # punching bag hook
    B.box((0.5, -5.4, 13.2), (0.5, 5.0, 0.5), dark)
    B.box((0.5, -7.3, 12.2), (0.9, 0.3, 2.8), dark)
    # mirrors and racks
    for x in (9.0, 14.6, 20.2):
        B.box((x, -7.36, 7.3), (5.2, 0.16, 7.4), white)
        B.box((x, -7.28, 7.3), (4.8, 0.16, 7.0), mirror)
        for q in range(2):
            B.box((x - 0.9 + 1.1 * q, -7.18, 7.6), (0.3, 0.04, 5.0), white, yaw=0)
    cols = (red, stripe, lime, pink)
    _rack(B, 6.5, -5.8, 0.0, metal, dark, cols)
    _rack(B, 30.5, -5.8, 0.0, metal, dark, cols)
    # bench
    B.box((12, -1.0, 1.4), (6.4, 1.8, 0.5), red)
    for s in (-1, 1):
        B.box((12 + s * 2.4, -1.0, 0.6), (0.4, 1.5, 1.2), dark)
    # treadmill (runs along x)
    B.box((18.5, -1.0, 0.4), (7.6, 3.0, 0.7), dark)
    B.box((18.5, -1.0, 0.78), (7.2, 2.3, 0.12), mat("gy_belt", "#3b3f52", 0.8))
    for s in (-1, 1):
        B.box((15.2, -1.0 + s * 1.35, 2.6), (0.35, 0.3, 4.6), metal)
    B.box((15.1, -1.0, 4.9), (0.7, 3.2, 1.2), dark)
    # pull-up frame
    for s in (-1, 1):
        B.box((25.5 + s * 2.6, -2.0, 3.9), (0.5, 0.5, 7.8), stripe)
        B.box((25.5 + s * 2.6, -2.0, 0.2), (0.8, 3.4, 0.3), dark)
    B.box((25.5, -2.0, 7.6), (5.4, 0.3, 0.3), metal)
    # mat
    B.box((33, -0.6, 0.16), (7.5, 3.6, 0.22), pink)
    # poster
    B.box((26.0, -7.3, 11.4), (8.4, 0.2, 4.0), stripe)
    B.box((26.0, -7.18, 11.4), (7.9, 0.1, 3.5), red)
    # ------------------------------------------------ the two floors
    X = 200.0
    cream, floorw = mat("gy_cream", "#ffd3a6", 0.9), _noise_mat("gy_wood2", "#c08a5a", "#b07c4e", scale=8.0, rough=0.7, bump=0.1, detail=3)
    B.box((X, 0.5, -0.05), (17, 12, 0.24), floorw)
    B.box((X, -5.5, 5.0), (17, 1.0, 10.0), cream)
    B.box((X, -4.95, 0.5), (17, 0.15, 0.9), white)
    B.box((X, -0.8, 10.35), (19, 9.6, 0.9), white)
    B.box((X, -5.5, 16.6), (17, 1.0, 12.0), wall)
    B.box((X, -0.8, 10.84), (17, 9.6, 0.1), dark)
    B.box((X, -4.95, 12.2), (17, 0.15, 0.3), stripe)
    B.box((X - 2.6, -4.9, 16.6), (6.4, 0.16, 5.6), white)
    B.box((X - 2.6, -4.8, 16.6), (6.0, 0.16, 5.2), mirror)
    _rack(B, X + 4.6, -4.0, 10.9, metal, dark, cols)
    for s in (-1, 1):
        B.box((X + s * 8.9, -0.8, 10.4), (0.9, 9.6, 21.5), white)
    teal, teal2 = mat("gy_sofa", "#3fae9a", 0.9), mat("gy_sofa2", "#348f7f", 0.9)
    B.box((X, -2.6, 0.95), (8.6, 3.2, 1.6), teal)
    B.box((X, -4.0, 2.4), (8.6, 0.9, 3.4), teal2)
    for s in (-1, 1):
        B.box((X + s * 4.6, -2.6, 1.5), (1.0, 3.3, 2.7), teal2)
    B.box((X + 3.3, -2.5, 2.1), (1.5, 2.2, 0.8), stripe)
    B.box((X, 0.6, 0.1), (9.0, 4.2, 0.08), mat("gy_rug", "#ff9fb8", 0.95))
    B.box((X - 1.6, -4.92, 7.0), (2.8, 0.15, 2.1), wood)
    B.box((X - 1.6, -4.82, 7.0), (2.4, 0.1, 1.7), mirror)
    B.box((X + 2.2, -4.92, 7.3), (1.7, 0.15, 2.2), wood)
    B.box((X + 2.2, -4.82, 7.3), (1.3, 0.1, 1.8), pink)
    B.box((X - 6.6, -3.4, 2.4), (0.25, 0.25, 4.8), dark)
    B.box((X - 6.6, -3.4, 5.4), (1.7, 1.7, 1.5), emit_mat("gy_lamp", "#ffe6b0", 1.6))
    B.box((X + 6.9, -3.2, 0.8), (1.3, 1.3, 1.4), red)
    B.box((X + 6.9, -3.2, 3.0), (2.0, 2.0, 3.2), mat("gy_leaf", "#3fae5a", 0.9), yaw=25)
    # ------------------------------------------------ the street
    P = Batch("gy_path")
    P.box((320, 1.0, 0.0), (140, 14.0, 0.1), _noise_mat("gy_pave", "#f0dfc6", "#e5d2b6", scale=7.0, rough=0.9, bump=0.12, detail=3))
    for i in range(72, 110):
        P.box((i * 3.5, 1.0, 0.055), (0.1, 14.0, 0.02), mat("gy_pj", "#d3bd9d", 0.95))
    P.box((320, 8.3, 0.1), (140, 0.6, 0.4), white)
    P.box((320, 18.0, -0.01), (140, 19.0, 0.06), _noise_mat("gy_road", "#737a8c", "#69707f", scale=12.0, rough=0.9, bump=0.12, detail=4))
    P.build(shadows=False)
    hs = ("#ffb3a7", "#ffe08a", "#a8e6c1", "#9fd8ff", "#c5b3ff")
    for i in range(7):
        x = 262 + 18.0 * i
        B.box((x, -12.0, 5.5), (15.0, 11.0, 11.0), mat("gy_h%d" % (i % 5), hs[i % 5], 0.85))
        for q in range(4):
            B.box((x, -12.0, 11.4 + 0.9 * q), (17.0 - 3.6 * q, 12.6 - 2.6 * q, 0.95), mat("gy_roof%d" % (i % 2), ("#d0603a", "#b4532f")[i % 2], 0.85))
        B.box((x, -6.4, 3.3), (3.2, 0.25, 6.4), wood)
        B.box((x - 0.9, -6.2, 3.2), (0.25, 0.25, 0.25), stripe)
        for s in (-1, 1):
            B.box((x + s * 5.0, -6.4, 5.2), (3.0, 0.2, 3.2), white)
            B.box((x + s * 5.0, -6.3, 5.2), (2.5, 0.2, 2.7), mirror)
            B.box((x + s * 5.0, -5.6, 0.7), (3.4, 1.0, 1.3), mat("gy_bush", "#4fb35c", 0.95))
    for i in range(14):
        h = rng.uniform(24, 48)
        B.box((230 + i * 14, -80, h / 2), (12, 10, h), mat("gy_far%d" % (i % 3), ("#a9c6ea", "#b7d2f0", "#9bbbe3")[i % 3], 0.9))
    B.build()
    K.text("HARGA", (-5.0, -6.95, 10.95), 1.5, "#ff3b4e", emit=0.9)
    K.text("PER KEPALA", (-5.0, -6.95, 9.2), 1.3, "#2a2b38", emit=0.1)
    K.text("RESOLUSI 2027", (26.0, -7.05, 11.9), 1.0, "#ffffff", emit=1.4)
    K.text("SEHAT!", (26.0, -7.05, 10.35), 1.25, "#ffd93b", emit=1.4)
    for x in (-5.0, 7.0, 19.0, 31.0):
        S.point((x, 7.0, 14.0), "#fff4e0", 900.0, 2.0)
    S.point((X, 2.0, 8.6), "#ffe6c4", 700.0, 1.5)
    S.point((X, 3.0, 19.0), "#ffffff", 600.0, 1.5)
