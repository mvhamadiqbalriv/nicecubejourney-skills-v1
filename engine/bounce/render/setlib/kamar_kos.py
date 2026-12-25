"""kamar_kos: a small Jakarta boarding-house room at night. Bed along the back wall on screen-left (+x), window in the
middle, desk on screen-right, a low folding table in front of the bed (top z 1.5 at (7.5, 0.8)). Walls are cutaways.
"""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, _noise_mat, plane, cutaway

BED = (7.6, -7.2)


def build(rng, lk):
    X0, X1, Y0, Y1, H = -13.5, 13.5, -10.0, 11.0, 15.0
    tile = _noise_mat("ks_tile", "#cfd6d2", "#bcc5c1", scale=5.0, rough=0.35, bump=0.05, detail=2)
    plane("ks_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0, tile)
    G = Batch("ks_grout")
    for i in range(-14, 15):
        G.box((i * 3.0, 0, 0.012), (0.09, 60.0, 0.02), mat("ks_grout", "#94a09b", 0.9))
        G.box((0, i * 3.0, 0.012), (60.0, 0.09, 0.02), mat("ks_grout", "#94a09b", 0.9))
    G.build(shadows=False)
    wall, low = _noise_mat("ks_wall", "#8fcfc0", "#86c5b6", scale=4.0, rough=0.9, bump=0.12, detail=4), mat("ks_low", "#3f8f88", 0.8)
    trim, wood, dark = mat("ks_trim", "#f4ead2", 0.7), mat("ks_wood", "#a9713f", 0.6), mat("ks_dark", "#5b3a22", 0.7)
    white, red = mat("ks_white", "#fbfbf5", 0.8), mat("ks_red", "#e23b2e", 0.7)

    def group(name, c, size, p, n, extra=None):
        B = Batch(name)
        B.box((c[0], c[1], 1.6), (size[0], size[1], 3.2), low)
        B.box((c[0], c[1], 3.2 + (H - 3.2) / 2), (size[0], size[1], H - 3.2), wall)
        if extra:
            extra(B)
        cutaway(B.build(), p, n)

    def back(B):
        B.box((-0.6, Y0 + 0.3, 6.3), (5.6, 0.25, 5.2), trim)                                     # window
        B.box((-0.6, Y0 + 0.42, 6.3), (4.9, 0.1, 4.5), emit_mat("ks_sky", "#1c2f6b", 1.0))
        B.cone((0.7, Y0 + 0.52, 7.0), 0.0, 0.0, 0.01, trim)
        for (sx, sz) in ((-2.2, 7.8), (-1.2, 5.4), (0.4, 5.0), (1.2, 8.0), (-1.9, 6.4)):
            B.box((sx, Y0 + 0.5, sz), (0.1, 0.05, 0.1), emit_mat("ks_star", "#ffffff", 3.0))
        B.box((0.5, Y0 + 0.5, 7.2), (1.25, 0.05, 1.25), emit_mat("ks_moon", "#fff3cf", 2.4), yaw=0)
        for sx in (-1, 1):
            B.box((-0.6 + sx * 3.3, Y0 + 0.65, 6.2), (1.5, 0.3, 5.8), mat("ks_curtain", "#f2a541", 0.9))
        B.box((-0.6, Y0 + 0.65, 9.2), (8.6, 0.2, 0.2), dark)
        B.box((-0.6, Y0 + 0.75, 3.6), (6.0, 1.0, 0.25), trim)
        B.box((4.7, Y0 + 0.35, 7.6), (2.3, 0.15, 3.0), white)                                    # calendar
        B.box((4.7, Y0 + 0.42, 8.75), (2.3, 0.15, 0.7), red)
        B.box((-6.4, Y0 + 0.35, 8.2), (3.0, 0.12, 1.6), mat("ks_note", "#ffe066", 0.9))              # reminder
        for i, c in enumerate(("#4f6fd8", "#e88f8f", "#f7f7f7")):                                  # clothes on hooks
            B.box((9.0 + i * 1.6, Y0 + 0.55, 7.2 - 0.2 * i), (1.35, 0.5, 2.8), mat("ks_cloth%d" % i, c, 0.95))
        B.box((10.6, Y0 + 0.4, 8.8), (5.4, 0.25, 0.3), dark)
    group("ks_back", (0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), back)
    group("ks_front", (0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))
    group("ks_left", (X0 - 0.25, 0.5), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0),
          lambda B: (B.box((X0 + 0.1, 2.5, 3.9), (0.3, 4.6, 7.8), trim), B.box((X0 + 0.2, 2.5, 3.8), (0.3, 4.0, 7.4), dark)))
    group("ks_right", (X1 + 0.25, 0.5), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0))
    K.text("31", (4.7, Y0 + 0.5, 7.0), 1.7, "#e23b2e")
    K.text("BAYAR KOS!", (-6.4, Y0 + 0.5, 8.0), 0.5, "#c0261c")

    B = Batch("ks_bed")
    bx, by = BED
    B.box((bx, by, 0.75), (9.4, 5.0, 1.1), dark)
    B.box((bx + 4.7, by, 2.2), (0.4, 5.0, 4.4), dark)
    B.box((bx, by, 1.85), (9.0, 4.7, 1.2), mat("ks_mattress", "#f0e7d8", 0.9))
    B.box((bx - 1.6, by, 2.42), (5.6, 4.9, 0.16), mat("ks_sheet", "#5a7de0", 0.95))
    for i in range(3):
        B.box((bx - 3.6 + i * 1.9, by, 2.44), (0.5, 4.94, 0.16), mat("ks_sheet2", "#f6d743", 0.95))
    B.box((bx + 3.5, by, 2.65), (1.7, 3.2, 0.5), white)
    B.build()
    B = Batch("ks_desk")
    B.box((-8.6, -7.9, 3.0), (6.4, 3.4, 0.3), wood)
    for sx in (-1, 1):
        for y in (-9.2, -6.5):
            B.box((-8.6 + sx * 2.9, y, 1.45), (0.35, 0.35, 2.9), dark)
    B.box((-11.0, -8.8, 4.0), (0.3, 0.3, 1.8), dark)                                         # desk lamp
    B.cone((-11.0, -8.8, 4.7), 0.95, 0.45, 0.9, red, sides=16)
    B.box((-11.0, -8.8, 4.65), (0.5, 0.5, 0.2), emit_mat("ks_bulb", "#ffe2a0", 9.0))
    for i, c in enumerate(("#2456c9", "#e23b2e", "#22a55e")):
        B.box((-9.4, -8.8, 3.32 + i * 0.34), (1.7 - 0.15 * i, 1.2, 0.32), mat("ks_book%d" % i, c, 0.8), yaw=8 * i)
    B.build()
    B = Batch("ks_table")                                                                    # folding table
    B.box((7.5, 0.8, 1.4), (4.0, 3.0, 0.2), mat("ks_table", "#ff8f5a", 0.4))
    for sx in (-1, 1):
        for sy in (-1, 1):
            B.box((7.5 + sx * 1.7, 0.8 + sy * 1.2, 0.65), (0.2, 0.2, 1.3), white)
    B.build()
    B = Batch("ks_stuff")
    for i, (x, y, yw) in enumerate(((-12.0, -4.6, 6), (-12.1, -4.5, -5), (-12.0, -4.6, 3))):    # noodle cartons
        B.box((x, y, 0.75 + i * 1.5), (2.4, 2.8, 1.46), mat("ks_carton", "#d9a566", 0.95), yaw=yw)
        B.box((x, y + 0.02, 0.75 + i * 1.5), (2.44, 2.84, 0.4), mat("ks_label", "#f2c230", 0.8), yaw=yw)
    B.box((1.0, 0.6, 0.04), (9.5, 7.0, 0.06), mat("ks_rug", "#d7503f", 0.98))
    B.box((1.0, 0.6, 0.05), (8.5, 6.0, 0.07), mat("ks_rug2", "#f0b04a", 0.98))
    B.box((1.0, 0.6, 0.06), (7.7, 5.2, 0.08), mat("ks_rug", "#d7503f", 0.98))
    B.build()
    C = Batch("ks_ceiling")
    C.box((0, 0, H + 0.2), (X1 - X0 + 60, Y1 - Y0 + 60, 0.4), mat("ks_ceiling", "#4f8f8a", 0.95))
    cutaway(C.build(shadows=False), (0, 0, H), (0, 0, -1))
    K.area_light((0, 2.5, 12.5), (9.0, 7.0), 1250.0, "#ffe3bd", shadow=True, square=True)
    K.area_light((-0.6, Y0 + 1.0, 6.5), (5.0, 5.0), 420.0, "#7f9cff", shadow=False, rot=(math.radians(90), 0, 0))
    S.point((-10.6, -7.6, 5.2), "#ffc27a", 420.0, 0.5)
    S.point((0.0, 14.0, 9.0), "#ffe6c8", 1500.0, 3.0)
