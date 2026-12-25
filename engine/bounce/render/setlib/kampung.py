"""kampung: a Jakarta kampung alley at night. The alley runs along x; a big mango tree stands at (0, -6), houses with
tiled roofs behind it, more houses and a fence on the camera side (+y, far), strings of small red-white flags and
bulbs overhead, a lit warung at x = 24. The hanging mangoes are scene props (so they can fall), not part of the set.
"""
import math

import sets as S
from sets import Batch, mat, emit_mat, _noise_mat, plane

WALLS = ("#7fc8b2", "#f2b880", "#e88f8f", "#9db7e8", "#f0d67a", "#b9a0dc")


def _house(B, x, y, w, d, h, wall, M, f=1, lit=True, door=0.0):
    """f = +1: front toward +y; -1: front toward -y."""
    B.box((x, y, h / 2), (w, d, h), wall)
    B.box((x, y + f * (d / 2 + 0.05), 0.6), (w + 0.1, 0.2, 1.2), M["base"])
    for i in range(7):                                             # stepped tiled roof, ridge along x
        u = i / 6.0
        B.box((x, y, h + 0.3 + i * 0.62), (w + 2.6 - i * 0.35, (d + 4.0) * (1 - u) + 0.8, 0.64), M["roof"] if i % 2 else M["roof2"])
    fy = y + f * (d / 2 + 0.12)
    dx = x + door * w
    B.box((dx, fy, 3.3), (3.3, 0.25, 6.6), M["frame"])
    B.box((dx, fy + f * 0.1, 3.2), (2.7, 0.2, 6.2), M["door"])
    for wx in (-0.32, 0.32):
        if abs(wx - door) < 0.2:
            continue
        cx = x + wx * w
        B.box((cx, fy, 4.8), (3.6, 0.25, 3.2), M["frame"])
        B.box((cx, fy + f * 0.1, 4.8), (3.0, 0.2, 2.6), M["window"] if lit else M["dark"])
        B.box((cx, fy + f * 0.2, 4.8), (0.16, 0.1, 2.6), M["frame"])
        B.box((cx, fy + f * 0.2, 4.8), (3.0, 0.1, 0.16), M["frame"])


def _pot(B, x, y, s, M):
    B.box((x, y, 0.6 * s), (1.3 * s, 1.3 * s, 1.2 * s), M["pot"])
    for i in range(5):
        a = i * 1.26
        B.box((x + 0.5 * s * math.cos(a), y + 0.5 * s * math.sin(a), 1.9 * s), (0.7 * s, 0.7 * s, 1.5 * s), M["leaf2"], yaw=i * 25)


def _banana(B, x, y, s, M):
    B.box((x, y, 3.0 * s), (0.9 * s, 0.9 * s, 6.0 * s), M["stem"])
    for i in range(7):
        a = i * 0.9
        for q in range(3):
            r = (0.9 + q * 1.2) * s
            B.box((x + r * math.cos(a), y + r * math.sin(a), (6.3 + (0.7, 0.9, 0.3)[q]) * s), (1.4 * s, 0.95 * s, 0.16 * s),
                  M["leaf2"] if i % 2 else M["leaf"], yaw=math.degrees(a))


def build(rng, lk):
    M = dict(base=mat("kp_base", "#5d5148", 0.9), roof=mat("kp_roof", "#b4532f", 0.85), roof2=mat("kp_roof2", "#8f3d22", 0.85),
             frame=mat("kp_frame", "#f4ead2", 0.7), door=mat("kp_door", "#6b4226", 0.7), window=emit_mat("kp_window", "#ffd98a", 2.0),
             dark=mat("kp_dark", "#24304a", 0.3), pot=mat("kp_pot", "#c4623a", 0.8), leaf=mat("kp_leaf", "#2f8f4a", 0.8),
             leaf2=mat("kp_leaf2", "#4fb35c", 0.8), stem=mat("kp_stem", "#9dbb6a", 0.8), pole=mat("kp_pole", "#3b3a40", 0.7),
             red=mat("kp_red", "#e02d2d", 0.7), white=mat("kp_white", "#f7f7f7", 0.7), bulb=emit_mat("kp_bulb", "#ffe2a0", 7.0),
             bark=_noise_mat("kp_bark", "#6d4a30", "#4f3421", scale=6.0, rough=0.9, bump=0.4, detail=5),
             fence=mat("kp_fence", "#a9794a", 0.85), tarp=mat("kp_tarp", "#2f6fdb", 0.6), tarp2=mat("kp_tarp2", "#f7f7f7", 0.6),
             goods=mat("kp_goods", "#ef4444", 0.5), goods2=mat("kp_goods2", "#facc15", 0.5), goods3=mat("kp_goods3", "#22c55e", 0.5))
    ground = _noise_mat("kp_ground", "#8a6f56", "#735a45", scale=16.0, rough=0.95, bump=0.3, detail=5)
    paving = _noise_mat("kp_paving", "#9a97a0", "#83808a", scale=12.0, rough=0.9, bump=0.25, detail=5)
    joint = mat("kp_joint", "#6b6872", 0.95)
    plane("kp_dirt", -900, -900, 900, 900, 0.0, ground)
    P = Batch("kp_path")
    P.box((0, 2.0, 0.015), (240.0, 12.0, 0.03), paving)
    for i in range(-30, 31):
        P.box((i * 4.0, 2.0, 0.035), (0.12, 12.0, 0.03), joint)
    for y in (-1.0, 2.0, 5.0):
        P.box((0, y, 0.035), (240.0, 0.12, 0.03), joint)
    P.build(shadows=False)

    B = Batch("kampung")
    walls = [_noise_mat("kp_wall%d" % i, c, c, scale=5.0, rough=0.9, bump=0.2, detail=4) for i, c in enumerate(WALLS)]
    x = -96.0
    for i in range(9):                                             # the row behind the stage
        w, h = 17.0 + (i * 5) % 4, 9.0 + (i * 3) % 3
        _house(B, x + w / 2, -21.0 - (i % 3), w, 11.0, h, walls[i % 6], M, 1, lit=i % 4 != 3, door=(0.0, -0.32, 0.32)[i % 3])
        x += w + 4.0
    x = -92.0
    for i in range(8):                                             # the row across the alley, behind the usual camera
        w, h = 18.0 + (i * 3) % 5, 9.0 + (i * 2) % 3
        _house(B, x + w / 2, 60.0 + (i % 2), w, 11.0, h, walls[(i * 2 + 1) % 6], M, -1, lit=i % 3 != 1, door=(0.32, 0.0, -0.32)[i % 3])
        x += w + 5.0
    for sx in (-1, 1):                                             # both ends of the alley
        _house(B, sx * 88.0, 3.0, 22.0, 24.0, 11.0, walls[2 if sx > 0 else 4], M, 1)
        _banana(B, sx * 70.0, -4.0, 1.4, M)
    for i in range(-40, 41):                                       # bamboo fence behind the tree
        if abs(i) > 4:
            B.box((i * 1.5, -12.6, 1.6 + 0.15 * (i % 3)), (0.5, 0.3, 3.2 + 0.3 * (i % 3)), M["fence"])
    for sx in (-1, 1):
        for z in (1.0, 2.5):
            B.box((sx * 33.5, -12.35, z), (53.0, 0.2, 0.3), M["fence"])
    for (px, py, s) in ((-11, -10.4, 1.1), (-14, -10.6, 0.9), (12, -10.4, 1.2), (-31, -10.5, 1.2), (37, -10.5, 1.0), (-48, -10.4, 1.1)):
        _pot(B, px, py, s, M)
    for (px, py, s) in ((-23, -11.0, 1.25), (-39, -16.0, 1.4), (47, -11.0, 1.2)):
        _banana(B, px, py, s, M)
    # ---------------------------------------------------------------- the mango tree
    B.cone((0, -6.0, 0), 1.9, 1.15, 10.5, M["bark"], sides=8)
    for a in range(5):
        r = a * 1.256 + 0.3
        B.box((1.5 * math.cos(r), -6.0 + 1.5 * math.sin(r), 0.35), (1.8, 0.8, 0.7), M["bark"], yaw=math.degrees(r))
    for (bx, by, bz, s, yw) in ((-4.5, -4.0, 11.4, 6.5, 18), (4.6, -5.0, 11.8, 6.8, -14), (0, -8.5, 12.4, 7.5, 40), (0, -5.5, 15.2, 8.5, 12),
                                (-5.0, -8.0, 14.0, 6.2, 60), (5.2, -8.4, 14.4, 6.0, 30), (0.4, -6.2, 18.6, 5.6, 45), (-1.0, -2.6, 13.4, 4.6, 5)):
        B.box((bx, by, bz + 0.6), (s, s * 0.8, s * 0.52), M["leaf"], yaw=yw)
        B.box((bx + 0.5, by + 0.4, bz + s * 0.3), (s * 0.7, s * 0.6, s * 0.42), M["leaf2"], yaw=yw + 25)
    # ---------------------------------------------------------------- warung
    wx, wy = 25.0, -8.5
    B.box((wx, wy - 2.2, 4.0), (11.0, 0.4, 8.0), M["door"])
    B.box((wx, wy + 1.4, 1.7), (11.0, 1.8, 3.4), M["fence"])
    B.box((wx, wy + 1.4, 3.5), (11.4, 2.2, 0.3), M["frame"])
    for i in range(8):
        B.box((wx - 4.9 + i * 1.4, wy + 1.0, 8.6 - 0.05), (1.4, 7.6, 0.25), M["tarp"] if i % 2 else M["tarp2"])
    for sx in (-1, 1):
        B.box((wx + sx * 5.3, wy + 4.4, 4.2), (0.3, 0.3, 8.4), M["pole"])
    for r in range(2):
        B.box((wx, wy - 1.7, 4.4 + r * 1.7), (10.4, 1.0, 0.15), M["frame"])
        for i in range(12):
            B.box((wx - 4.7 + i * 0.85, wy - 1.6, 4.95 + r * 1.7), (0.55, 0.5, 0.9 - 0.2 * (i % 2)), M[("goods", "goods2", "goods3")[(i + r) % 3]])
    B.box((wx, wy + 1.2, 7.7), (0.5, 0.5, 0.5), M["bulb"])
    S.point((wx, wy + 1.8, 7.0), "#ffd08a", 900.0, 0.6)
    # ---------------------------------------------------------------- poles, bulbs and flag strings
    for px in (-52.0, -26.0, 14.5, 40.0):
        B.box((px, -10.9, 9.0), (0.6, 0.6, 18.0), M["pole"])
        B.box((px, -9.4, 16.8), (0.25, 3.2, 0.25), M["pole"])
        B.box((px, -8.0, 16.4), (0.9, 0.9, 0.5), M["bulb"])
        S.point((px, -7.4, 15.4), "#ffc27a", 2600.0, 0.8)
    for (x0, x1, y0, y1, z0) in ((-60, -26, -10, -10, 14.5), (-26, 14.5, -11.4, -11.4, 14.0), (14.5, 48, -10, -10, 14.5)):
        n = int((x1 - x0) / 1.7)
        for i in range(n + 1):
            u = i / n
            z = z0 - 2.4 * 4 * u * (1 - u)
            px, py = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
            B.box((px, py, z), (1.75, 0.07, 0.07), M["pole"])
            if i % 4 == 2:
                B.box((px, py, z - 0.45), (0.42, 0.42, 0.55), M["bulb"])
            else:
                B.box((px, py, z - 0.42), (0.95, 0.06, 0.42), M["red"])
                B.box((px, py, z - 0.84), (0.95, 0.06, 0.42), M["white"])
    B.build()
    # warm fill from the camera side, so the acting reads
    S.point((-10.0, 17.0, 12.0), "#ffdcb0", 5200.0, 3.0)
    S.point((12.0, 17.0, 14.0), "#ffdcb0", 5200.0, 3.0)
    for x in (-34.0, 36.0):
        S.point((x, 15.0, 12.0), "#ffdcb0", 4200.0, 3.0)
    import bpy
    moon = emit_mat("kp_moon", "#fff3cf", 2.0)
    moon["no_haze"] = True
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=26.0, location=(-120.0, -330.0, 150.0))
    ob = bpy.context.object
    bpy.ops.object.shade_smooth()
    ob.data.materials.append(moon)
    ob.visible_shadow = False
