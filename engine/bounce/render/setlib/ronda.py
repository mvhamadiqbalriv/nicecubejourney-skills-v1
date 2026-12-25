"""ronda: a kampung lane at night. x 3.5: the open night-watch hut (bench top z 1.7, x 0.2..6.8, y -8.6..-4.2), sign POS RONDA RT 05;
x -9: the RT head's house right next to it (front y -6, candle window at x -5.8); x 24..70: the rest of the lane (washing, banana trees).
+x is on the left of the screen. The kentongan hook is at (-0.9, -3.6, 7.0).
"""
import math
import os
import sys

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, _noise_mat, plane

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kampung as V  # noqa  (its houses, pots and banana trees)


def _sign(s, loc, size, color):
    K.text(s, loc, size, color, emit=1.0)


def build(rng, lk):
    M = dict(base=mat("rn_base", "#5d5148", 0.9), roof=mat("rn_roof", "#b4532f", 0.85), roof2=mat("rn_roof2", "#8f3d22", 0.85),
             frame=mat("rn_frame", "#f4ead2", 0.7), door=mat("rn_door", "#6b4226", 0.7), window=emit_mat("rn_window", "#ffd98a", 1.6),
             dark=mat("rn_dark", "#24304a", 0.3), pot=mat("rn_pot", "#c4623a", 0.8), leaf=mat("rn_leaf", "#2f8f4a", 0.8),
             leaf2=mat("rn_leaf2", "#4fb35c", 0.8), stem=mat("rn_stem", "#9dbb6a", 0.8), pole=mat("rn_pole", "#3b3a40", 0.7),
             red=mat("rn_red", "#e02d2d", 0.7), white=mat("rn_white", "#f7f7f7", 0.7), bulb=emit_mat("rn_bulb", "#ffe2a0", 7.0),
             fence=mat("rn_fence", "#a9794a", 0.85), green=mat("rn_green", "#2f9e6b", 0.7), wood=mat("rn_wood", "#b9783f", 0.75), mat_=mat("rn_mat", "#d9b36a", 0.9))
    plane("rn_dirt", -900, -900, 900, 900, 0.0, _noise_mat("rn_ground", "#8a6f56", "#735a45", scale=16.0, rough=0.95, bump=0.3, detail=5))
    P = Batch("rn_path")
    paving, joint = _noise_mat("rn_paving", "#9a97a0", "#83808a", scale=12.0, rough=0.9, bump=0.25, detail=5), mat("rn_joint", "#6b6872", 0.95)
    P.box((20, 2.5, 0.015), (260.0, 12.0, 0.03), paving)
    for i in range(-26, 40):
        P.box((i * 4.0, 2.5, 0.035), (0.12, 12.0, 0.03), joint)
    for y in (-0.5, 2.5, 5.5):
        P.box((20, y, 0.035), (260.0, 0.12, 0.03), joint)
    P.build(shadows=False)

    B = Batch("ronda")
    walls = [_noise_mat("rn_wall%d" % i, c, c, scale=5.0, rough=0.9, bump=0.2, detail=4) for i, c in enumerate(V.WALLS)]
    x = -70.0
    for i in range(9):                                                                # houses behind
        w, h = 17.0 + (i * 5) % 4, 9.0 + (i * 3) % 3
        V._house(B, x + w / 2, -25.0 - (i % 3), w, 11.0, h, walls[(i + 1) % 6], M, 1, lit=i % 4 != 3, door=(0.0, -0.32, 0.32)[i % 3])
        x += w + 3.5
    x = -66.0
    for i in range(7):                                                                # houses across the lane
        w, h = 18.0 + (i * 3) % 5, 9.0 + (i * 2) % 3
        V._house(B, x + w / 2, 60.0 + (i % 2), w, 11.0, h, walls[(i * 2 + 1) % 6], M, -1, lit=i % 3 != 1, door=(0.32, 0.0, -0.32)[i % 3])
        x += w + 5.0
    for i in range(-46, 56):                                                          # bamboo fence, open behind the hut and the house
        fx = i * 1.5
        if not -16 < fx < 9:
            B.box((fx, -13.0, 1.6 + 0.15 * (i % 3)), (0.5, 0.3, 3.2 + 0.3 * (i % 3)), M["fence"])
    for x0, x1 in ((-69, -16), (9, 82)):
        for z in (1.0, 2.5):
            B.box(((x0 + x1) / 2, -12.75, z), (x1 - x0, 0.2, 0.3), M["fence"])
    for (px, py, s) in ((8.6, -7.4, 1.1), (-15.2, -5.6, 1.1), (-3.4, -7.6, 0.8), (22, -10.4, 1.2), (40, -10.5, 1.1), (58, -10.4, 1.2), (-26, -10.4, 1.1)):
        V._pot(B, px, py, s, M)
    for (px, py, s) in ((13.5, -11.0, 1.3), (33, -11.0, 1.3), (51, -11.2, 1.25), (69, -11.0, 1.4), (-20.0, -10.0, 1.3), (-34.0, -11.0, 1.2)):
        V._banana(B, px, py, s, M)
    # ---------------------------------------------------------------- the night-watch hut
    hx, hy = 3.5, -6.4
    B.box((hx, hy, 0.75), (6.4, 4.2, 1.5), M["green"])
    B.box((hx, hy, 1.58), (7.0, 4.8, 0.24), M["wood"])
    B.box((hx, hy, 1.71), (6.2, 4.0, 0.05), M["mat_"])
    B.box((hx, hy - 2.3, 4.6), (6.8, 0.25, 6.0), M["white"])
    B.box((hx, hy - 2.12, 2.7), (6.8, 0.12, 2.0), M["green"])
    for sx in (-1, 1):
        for sy in (-1, 1):
            B.box((hx + sx * 3.3, hy + sy * 2.2, 4.6), (0.42, 0.42, 7.4), M["white"])
    for i in range(6):
        u = i / 5.0
        B.box((hx, hy, 8.4 + i * 0.5), (9.6 - i * 0.5, 7.0 * (1 - u) + 0.8, 0.52), M["roof"] if i % 2 else M["roof2"])
    B.box((hx, hy + 3.75, 8.05), (7.6, 0.25, 1.5), M["green"])
    B.box((hx, hy + 3.9, 8.05), (7.2, 0.1, 1.2), M["white"])
    B.box((-0.9, -3.6, 7.15), (1.6, 0.2, 0.2), M["wood"])                             # the kentongan's arm
    B.box((hx, hy + 0.6, 7.6), (0.5, 0.5, 0.5), M["bulb"])
    S.point((hx, hy + 1.6, 7.0), "#ffd08a", 420.0, 0.5)
    # ---------------------------------------------------------------- the RT head's house
    V._house(B, -9.0, -10.0, 10.0, 8.0, 9.0, walls[4], M, 1, lit=True, door=0.0)
    B.box((-9.0, -5.5, 7.65), (5.0, 0.2, 1.2), M["green"])
    B.box((-9.0, -5.38, 7.65), (4.7, 0.1, 0.95), M["white"])
    B.box((-5.8, -5.35, 3.1), (3.8, 1.0, 0.2), M["wood"])                             # window sill for the candle
    B.box((-9.0, -5.0, 0.2), (4.4, 2.0, 0.4), M["base"])
    # ---------------------------------------------------------------- washing-line posts, lamps, flags
    for px in (25.5, 35.0, 42.0, 51.5):
        B.box((px, -6.0, 3.5), (0.3, 0.3, 7.0), M["fence"])
    for px in (-19.0, 11.5, 30.0, 47.0, 66.0):
        B.box((px, -11.9, 9.0), (0.6, 0.6, 18.0), M["pole"])
        B.box((px, -10.4, 16.8), (0.25, 3.2, 0.25), M["pole"])
        B.box((px, -9.0, 16.4), (0.9, 0.9, 0.5), M["bulb"])
        S.point((px, -8.0, 15.0), "#ffc27a", 2300.0, 0.8)
    for (x0, x1, z0) in ((-19, 11.5, 15.4), (11.5, 30, 14.5), (30, 47, 14.5), (47, 66, 14.5)):
        n = int((x1 - x0) / 1.7)
        for i in range(n + 1):
            u = i / n
            z, px = z0 - 2.0 * 4 * u * (1 - u) * (0.5 if x0 < 0 else 1.0), x0 + (x1 - x0) * u
            B.box((px, -11.6, z), (1.75, 0.07, 0.07), M["pole"])
            if i % 4 == 2:
                B.box((px, -11.6, z - 0.45), (0.42, 0.42, 0.55), M["bulb"])
            else:
                B.box((px, -11.6, z - 0.42), (0.95, 0.06, 0.42), M["red"])
                B.box((px, -11.6, z - 0.84), (0.95, 0.06, 0.42), M["white"])
    B.build()
    _sign("POS RONDA RT 05", (hx, hy + 4.0, 7.82), 0.72, "#1f6b4a")
    _sign("KETUA RT 05", (-9.0, -5.28, 7.45), 0.62, "#b3262f")
    for x in (-12.0, 6.0, 26.0, 44.0, 62.0):                                          # warm fill from the camera side
        S.point((x, 17.0, 12.5), "#ffdcb0", 4700.0, 3.0)
    import bpy
    moon = emit_mat("rn_moon", "#fff3cf", 2.0)
    moon["no_haze"] = True
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=24.0, location=(60.0, -330.0, 165.0))
    ob = bpy.context.object
    bpy.ops.object.shade_smooth()
    ob.data.materials.append(moon)
    ob.visible_shadow = False
