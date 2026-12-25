"""kantor: an office at night, warm lamps against a blue city. +x is on the left of the screen.
Lift centre x -14 (opening x -17..-11, z 0..9, wall front y -6; the doors are props "pintu_lift" at y -6.35, 1.55 either side of the
centre when shut). Corridor along x, y -4..8. Calendar at x -8. Ucup's desk x 14 (y -1.6, top 3.3). Brick wall with the neon LEMBUR
x 21..33 (y -8). Attendance machine x 38 (y -4.6, screen z 5.6). Open office and windows behind, back to y -34.
x 200, 240, 280: the same lift in 1997, 2007, 2017.
"""
import math

import sets as S
import sets_school as K
import tekstur as T
from sets import Batch, mat, emit_mat


def _lift(B, x, wall, frame, inner, floor, glow, x0, x1, top=17.0):
    """A wall x0..x1 with a lift in it. Front of the wall at y -6."""
    for a, b in ((x0, x - 3.0), (x + 3.0, x1)):
        B.box(((a + b) / 2, -7.0, top / 2), (b - a, 2.0, top), wall)
    B.box((x, -7.0, (top + 9.0) / 2), (6.0, 2.0, top - 9.0), wall)
    for s in (-1, 1):                                                                   # frame
        B.box((x + s * 3.3, -5.95, 4.6), (0.7, 0.5, 9.2), frame)
        B.box((x + s * 3.2, -10.5, 4.6), (0.3, 5.4, 9.6), inner)
        B.box((x + s * 2.95, -10.0, 3.4), (0.14, 4.0, 0.28), frame)
    B.box((x, -5.95, 9.35), (7.3, 0.5, 0.75), frame)
    B.box((x, -13.0, 4.8), (6.6, 0.3, 9.6), inner)
    for i in range(3):
        B.box((x - 2.0 + 2.0 * i, -12.8, 5.0), (1.6, 0.12, 6.6), frame if i == 1 else inner)
    B.box((x, -9.6, 0.02), (6.4, 7.0, 0.06), floor)
    B.box((x, -10.0, 9.4), (6.6, 6.0, 0.3), inner)
    B.box((x, -9.8, 9.2), (3.6, 2.4, 0.12), glow)
    B.box((x, -5.75, 10.85), (3.6, 0.4, 1.5), mat("kt_disp", "#17181f", 0.4))
    B.box((x - 4.7, -5.9, 4.6), (0.9, 0.25, 1.9), mat("kt_panel", "#d8dde8", 0.35))
    for z, c in ((5.0, "#ffd93b"), (4.2, "#ff5d5d")):
        B.box((x - 4.7, -5.73, z), (0.5, 0.12, 0.5), emit_mat("kt_btn" + c, c, 2.2))


def _plant(B, x, y, s, pot, l1, l2):
    B.cone((x, y, 0), 0.75 * s, 1.0 * s, 1.5 * s, pot, sides=8)
    for i in range(9):
        a, r = i * 0.7 + x, 0.35 + 0.35 * (i % 3)
        B.box((x + r * s * math.cos(a), y + r * s * math.sin(a), (2.1 + 0.55 * (i % 4)) * s), (0.55 * s, 0.3 * s, (1.7 + 0.3 * (i % 3)) * s), l1 if i % 2 else l2, yaw=math.degrees(a))


def _desk(B, x, y, M, i, back=True):
    """A cubicle: cloth screens, desk, glowing monitor, clutter."""
    c = M["cloth"][i % 4]
    B.box((x, y - 2.3, 2.7), (8.2, 0.35, 5.4), c)
    B.box((x, y - 2.3, 5.5), (8.4, 0.5, 0.25), M["trim"])
    for s in (-1, 1):
        B.box((x + s * 4.1, y, 2.2), (0.35, 4.6, 4.4), c)
        B.box((x + s * 4.1, y, 4.5), (0.5, 4.8, 0.22), M["trim"])
    B.box((x, y - 0.3, 3.0), (7.6, 3.4, 0.25), M["wood"])
    B.box((x - 0.4, y - 1.2, 4.55), (2.9, 0.25, 1.9), M["black"])
    B.box((x - 0.4, y - 1.06, 4.55), (2.6, 0.06, 1.6), M["screens"][i % 3])
    for q in range(3):
        B.box((x - 1.0 + 0.2 * q, y - 1.02, 5.0 - 0.32 * q), (0.9 + 0.3 * (q % 2), 0.04, 0.12), M["white"])
    B.box((x - 0.4, y - 1.2, 3.4), (0.5, 0.4, 0.7), M["black"])
    for q in range(4 + i % 3):
        B.box((x + 2.4 + 0.05 * (q % 2), y - 0.6, 3.2 + 0.17 * q), (1.3, 1.7, 0.15), M["paper"] if q % 3 else M["cols"][(q + i) % 4], yaw=5 * (q % 3))
    B.cone((x - 2.8, y + 0.2, 3.1), 0.26, 0.32, 0.65, M["cols"][i % 4], sides=8)
    for q in range(7):                                                                  # sticky notes
        B.box((x - 3.0 + 0.95 * q, y - 2.08, 4.1 + 0.42 * ((q * 2 + i) % 3)), (0.55, 0.05, 0.55), M["cols"][(q + i) % 4], yaw=0)
    B.box((x + 0.5, y + 1.6, 1.9), (1.9, 1.7, 0.4), M["cols"][(i + 1) % 4])                # chair
    B.box((x + 0.5, y + 2.4, 3.3), (1.9, 0.35, 2.4), M["cols"][(i + 1) % 4])
    B.box((x + 0.5, y + 1.6, 0.9), (0.3, 0.3, 1.8), M["black"])


def build(rng, lk):
    M = dict(wood=T.kayu("kt_wood", "#c9803f"), wood2=T.kayu("kt_wood2", "#8a4f2a", "z"), black=mat("kt_black", "#20222e", 0.5), white=mat("kt_white", "#fff6e6", 0.7),
             paper=mat("kt_paper", "#fffaf0", 0.9), trim=T.kayu("kt_trim", "#e0a458"), metal=T.logam("kt_metal", "#b9c6dc"),
             kt_panel=[T.kayu("kt_pn%d" % i, c, along="z", depth=0.82) for i, c in enumerate(("#2fa6ae", "#f0b43c", "#d8433f"))],
             cloth=[T.kain("kt_cl%d" % i, c) for i, c in enumerate(("#e8574f", "#2f9fae", "#f0b43c", "#6f6be0"))],
             cols=[mat("kt_c%d" % i, c, 0.6) for i, c in enumerate(("#ffcf33", "#ff5f7a", "#43c06b", "#3f8cff"))],
             screens=[emit_mat("kt_s%d" % i, c, 1.5) for i, c in enumerate(("#4fd2ff", "#7dffb8", "#ff9ad5"))],
             leaf=T.plester("kt_leaf", "#2f9d55"), leaf2=T.plester("kt_leaf2", "#57c46b"), pot=T.plester("kt_pot", "#e06a3a"), bulb=emit_mat("kt_bulb", "#ffdf9a", 7.0))
    # ------------------------------------------------ floors
    F = Batch("kt_floor")
    F.box((14, -13, -0.05), (92, 46, 0.1), T.karpet("kt_carpet", "#5b6bb0", "#4c5a9c"))
    F.box((12, 2.0, 0.01), (90, 11.0, 0.06), T.keramik("kt_lane", "#f7dba6", "#e39a5c", joint="#a8653c", size=1.7, flat=True))
    for y in (-3.6, 7.6):
        F.box((12, y, 0.03), (90, 0.35, 0.07), M["cloth"][0])
    F.box((14, 24, -0.06), (92, 34, 0.1), T.karpet("kt_carpet2", "#5b6bb0", "#4c5a9c"))
    F.build(shadows=False)
    B = Batch("kt_room")
    # ------------------------------------------------ the lift wall
    _lift(B, -14.0, T.plester("kt_wallred", "#e07a5c", depth=0.8), T.logam("kt_gold", "#ffc94a"), T.kayu("kt_inner", "#d98f4a", "z"), T.keramik("kt_lf", "#fff0d0", "#e05a4a", size=1.1, flat=True),
          emit_mat("kt_lglow", "#ffe2a6", 3.0), -34.0, -4.5)
    wains = T.keramik("kt_wains", "#1f8f8a", "#2aa79f", joint="#c9efe6", size=0.95)
    for a, b in ((-34.0, -18.0), (-10.0, -4.5)):
        B.box(((a + b) / 2, -5.9, 1.7), (b - a, 0.3, 3.4), wains)
        B.box(((a + b) / 2, -5.85, 3.5), (b - a, 0.45, 0.25), M["trim"])
    B.box((-4.4, -14, 8.5), (0.3, 16, 17), T.plester("kt_side", "#f0a83c"))
    # the calendar: a Monday stuck between holidays
    B.box((-7.55, -5.85, 7.4), (4.5, 0.2, 5.0), M["wood2"])
    B.box((-7.55, -5.72, 7.2), (4.1, 0.14, 4.4), M["paper"])
    B.box((-7.55, -5.66, 9.05), (4.1, 0.16, 0.9), M["cols"][1])
    # posters, framed employee of the month, extinguisher right of the lift
    for i, (z, c) in enumerate(((8.2, 2), (11.6, 0))):
        B.box((-21.5, -5.9, z), (3.4, 0.2, 2.8), M["wood2"])
        B.box((-21.5, -5.78, z), (3.0, 0.1, 2.4), M["cols"][c])
        B.box((-21.5, -5.7, z - 0.3), (1.0, 0.08, 1.3), M["white"])
    B.cone((-19.6, -5.2, 0.6), 0.45, 0.45, 1.9, M["cols"][1], sides=10)
    B.box((-19.6, -5.2, 2.7), (0.3, 0.6, 0.4), M["black"])
    _plant(B, -23.0, -3.9, 1.25, M["pot"], M["leaf"], M["leaf2"])
    _plant(B, -5.9, -4.6, 1.05, M["cols"][3], M["leaf"], M["leaf2"])
    # ------------------------------------------------ open office
    for r, y in enumerate((-13.5, -22.5)):
        for i in range(6):
            _desk(B, 1.5 + 9.6 * i + 3 * r, y, M, i + 2 * r)
    for x in (-1.0, 18.5, 36.0, 54.0):                                                   # brick columns
        B.box((x, -9.2, 8.5), (2.2, 2.2, 17.0), T.bata("kt_brick%d" % x, "#c8603f"))
        B.box((x, -9.2, 0.7), (2.6, 2.6, 1.4), M["wood2"])
    for x, s in ((-0.8, 1.2), (20.3, 1.1), (34.2, 1.25), (44.5, 1.35)):
        _plant(B, x, -6.9, s, M["pot"] if s > 1.15 else M["cols"][3], M["leaf"], M["leaf2"])
    # windows with the city
    for i in range(12):
        B.box((-30 + 8.0 * i, -33.5, 14), (0.7, 0.7, 28), M["wood2"])
    for z in (4.0, 12.0, 20.0):
        B.box((14, -33.5, z), (100, 0.6, 0.6), M["wood2"])
    B.box((14, -33.4, 1.6), (100, 0.9, 3.2), M["cloth"][1])
    lit = [emit_mat("kt_w%d" % i, c, 1.8) for i, c in enumerate(("#ffd884", "#ffb45e", "#8fd8ff"))]
    tw = [T.plester("kt_t%d" % i, c) for i, c in enumerate(("#3a3f86", "#4b3a8c", "#2c5a94"))]
    for i in range(26):
        h, x, y, w = rng.uniform(12, 44), -60 + 6.4 * i, -70 - 14 * (i % 3), rng.uniform(5.0, 8.0)
        B.box((x, y, h / 2 - 6), (w, 6, h), tw[i % 3])
        for a in range(int(w / 1.5)):
            for z in range(int(h / 2.2) - 2):
                if rng.random() < 0.5:
                    B.box((x - w / 2 + 1.0 + 1.45 * a, y + 3.05, 2.2 * z - 3.0), (0.75, 0.1, 1.15), lit[(i + a * z) % 3])
    # ------------------------------------------------ Ucup's desk
    B.box((14, -1.6, 3.15), (7.4, 2.8, 0.3), M["wood"])
    for j in range(5):
        B.box((11.2 + 1.4 * j, -0.4, 1.6), (1.3, 0.3, 2.7), M["kt_panel"][j % 2])
    B.box((14, -0.36, 0.2), (7.2, 0.34, 0.36), M["kt_panel"][2])
    for s in (-1, 1):
        B.box((14 + s * 3.4, -1.6, 1.5), (0.4, 2.6, 3.0), M["wood2"])
    for q in range(17):
        B.box((11.5 + 0.09 * math.sin(q * 2.1), -1.4, 3.4 + 0.19 * q), (1.7, 1.9, 0.17), M["cols"][q % 4] if q % 5 == 2 else M["paper"], yaw=7 * math.sin(q * 1.7))
    for q in range(8):
        B.box((16.7 + 0.08 * math.sin(q * 2.9), -1.5, 3.4 + 0.19 * q), (1.5, 1.8, 0.17), M["cols"][(q + 1) % 4] if q % 4 == 1 else M["paper"], yaw=-8 * math.sin(q * 1.3))
    B.cone((15.2, -0.9, 3.3), 0.28, 0.35, 0.7, M["cols"][1], sides=9)
    B.box((13.0, -0.7, 3.5), (0.5, 0.5, 0.35), M["cols"][0], yaw=20)
    # ------------------------------------------------ brick wall with the neon sign
    B.box((27, -8.6, 8.5), (13.0, 1.0, 17.0), T.bata("kt_bricks", "#b5493c"))
    B.box((27, -8.0, 0.9), (13.0, 0.3, 1.8), M["wood2"])
    B.box((27, -7.5, 1.6), (5.0, 1.4, 3.0), M["wood"])                                    # pantry shelf
    for q in range(6):
        B.cone((25.0 + 0.8 * q, -7.3, 3.1), 0.24, 0.3, 0.7, M["cols"][q % 4], sides=8)
    B.box((31.2, -7.95, 6.4), (2.6, 0.2, 3.4), M["trim"])
    for q in range(6):
        B.box((30.5 + 0.75 * (q % 2), -7.82, 5.3 + 1.05 * (q // 2)), (0.62, 0.06, 0.8), M["paper"] if q % 2 else M["cols"][q // 2])
    # ------------------------------------------------ attendance machine
    B.box((38, -5.4, 4.2), (4.0, 0.8, 8.4), T.kayu("kt_abs", "#e8a33d", "z"))
    B.box((38, -4.9, 5.7), (3.2, 0.5, 2.9), M["black"])
    B.box((38, -4.7, 3.4), (1.5, 0.5, 1.0), M["metal"])
    B.box((38, -4.42, 3.4), (0.8, 0.1, 0.6), emit_mat("kt_finger", "#46ff9c", 2.0))
    B.box((38, -4.6, 0.3), (4.6, 2.4, 0.6), M["wood2"])
    B.build()
    # ------------------------------------------------ ceiling: ducts, beams, lamps and paper garlands
    C = Batch("kt_ceiling")
    C.box((14, -13, 17.6), (96, 42, 0.6), T.plester("kt_ceil", "#2b2f66"))
    for i in range(8):
        C.box((-26 + 12 * i, -13, 16.8), (0.8, 42, 1.0), M["wood2"])
    for y, c in ((-11.0, 0), (-18.0, 1)):
        C.box((14, y, 15.3), (96, 1.5, 1.3), M["cloth"][c])
    lamp = [mat("kt_l%d" % i, c, 0.45) for i, c in enumerate(("#ffcf33", "#ff5f4a", "#2fb5a8"))]
    n = 0
    for y in (1.5, -13.0, -21.0):
        for x in (-8.0, 4.0, 16.0, 28.0, 40.0):
            n += 1
            z = 12.6 if y > 0 else 11.4
            C.box((x, y, (17.0 + z) / 2 + 0.4), (0.1, 0.1, 17.0 - z), M["black"])
            C.cone((x, y, z), 1.35, 0.35, 1.2, lamp[n % 3], sides=12)
            C.cone((x, y, z - 0.25), 0.62, 0.62, 0.4, M["bulb"], sides=10)
    for y, z0 in ((-5.4, 14.4), (-10.0, 13.6)):
        for i in range(58):
            x = -32 + 1.45 * i
            z = z0 - 1.3 * abs(math.sin(math.pi * i / 9.0))
            C.box((x, y, z), (1.5, 0.06, 0.06), M["black"])
            if i % 3 == 1:
                C.box((x, y, z - 0.35), (0.36, 0.36, 0.46), M["bulb"])
            else:
                C.box((x, y, z - 0.45), (0.8, 0.05, 0.8), M["cols"][i % 4], yaw=0)
    C.build(shadows=False)
    # ------------------------------------------------ thirty years of the same lift
    era = ((200.0, "1997", T.keramik("kt_e0", "#e0a63e", "#c97f2f", joint="#8a4f22", size=1.5), T.kayu("kt_e0f", "#7a3f22", "z"), "#ffb25a", 0),
           (240.0, "2007", T.keramik("kt_e1", "#3fae78", "#e9e27a", joint="#1f6b52", size=1.3), T.logam("kt_e1f", "#ff8a3c"), "#9affc8", 2),
           (280.0, "2017", T.bata("kt_e2", "#5a6fe0", "#b9c6ff"), T.logam("kt_e2f", "#ff5fa0"), "#9ac8ff", 3))
    B = Batch("kt_eras")
    for x, yr, wall, fr, gl, c in era:
        _lift(B, x, wall, fr, T.kayu("kt_in" + yr, "#d98f4a", "z"), M["paper"], emit_mat("kt_g" + yr, "#ffe2a6", 3.0), x - 15, x + 15)
        B.box((x, 1.0, -0.05), (32, 16, 0.1), T.keramik("kt_ef" + yr, "#f6e3bd", ("#b5532f", "#e07a4a", "#7a6be0")[(240 - int(x)) // 40 + 1 if x != 240 else 1], joint="#7a5636", size=1.8, flat=True))
        B.box((x, -5.9, 1.4), (30, 0.12, 0.3), fr)
        _plant(B, x + 5.6, -4.4, 1.2, M["cols"][c], M["leaf"], M["leaf2"])
        B.box((x - 6.8, -4.9, 1.9), (2.4, 1.6, 3.8), M["wood2"])
        if yr == "1997":
            B.box((x - 6.8, -4.8, 4.9), (2.3, 1.8, 2.0), mat("kt_crt", "#e8d9b4", 0.7))
            B.box((x - 6.8, -3.85, 5.0), (1.7, 0.1, 1.4), M["screens"][1])
        elif yr == "2007":
            for q in range(5):
                B.box((x - 6.8, -4.9, 4.0 + 0.4 * q), (2.0 - 0.1 * q, 1.4, 0.36), M["cols"][q % 4], yaw=6 * q)
        else:
            B.box((x - 6.8, -4.8, 5.0), (3.0, 0.2, 2.0), M["black"])
            B.box((x - 6.8, -4.65, 5.0), (2.7, 0.06, 1.7), M["screens"][0])
        S.point((x - 3, 6.0, 11.0), "#ffd9a0", 2600.0, 1.6)
        S.point((x + 7, 5.0, 13.0), gl, 1300.0, 1.4)
        S.point((x, -9.0, 8.2), "#ffd9a0", 380.0, 0.8)
        K.text(yr, (x, -5.45, 13.4), 2.6, "#fff3c4", emit=2.2)
        K.text("LANTAI 13", (x, -5.5, 10.8), 0.62, "#ff5a3c", emit=2.4)
    B.build()
    # ------------------------------------------------ words
    K.text("SENIN", (-7.55, -5.55, 9.05), 0.8, "#ffffff", emit=0.9)
    K.text("4", (-7.55, -5.6, 7.3), 2.6, "#2a2b38", emit=0.05)
    K.text("JANUARI", (-7.55, -5.6, 5.65), 0.72, "#e0364a", emit=0.5)
    K.text("LANTAI 13", (-14.0, -5.5, 10.85), 0.62, "#ff5a3c", emit=2.6)
    K.text("LEMBUR", (26.6, -7.9, 11.4), 2.3, "#ff6ab8", emit=3.2)
    K.text("TERUS", (26.6, -7.9, 9.2), 1.7, "#55e0ff", emit=2.8)
    K.text("ABSENSI", (38.0, -4.9, 7.75), 0.62, "#fff3c4", emit=1.4)
    # ------------------------------------------------ light: warm lamps in front, cool city behind
    for x in (-8.0, 16.0, 40.0):
        S.point((x, 2.2, 11.6), "#ffc27a", 1500.0, 0.8)
    for x in (4.0, 28.0):
        S.point((x, -13.0, 10.4), "#ffb868", 1500.0, 0.8)
    S.point((-14.0, -8.6, 8.0), "#ffe6c0", 300.0, 0.7)
    S.point((26.6, -5.6, 10.6), "#ff6ab8", 700.0, 1.2)
    S.point((38.0, -2.6, 6.4), "#6fe0ff", 240.0, 0.6)
    S.point((14, -24.0, 9.0), "#5f8cff", 2600.0, 2.5)
    for x in (-16.0, 14.0, 38.0):
        S.point((x, 18.0, 12.0), "#ffdcb0", 4300.0, 3.0)
