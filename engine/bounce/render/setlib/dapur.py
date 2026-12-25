"""dapur: a small Indonesian kitchen (x -11..11, y -8..11, ceiling 14.6), three places in one set:
    x = 0     late afternoon. Table (top z 3.0, 5.6 x 3.2) at (-1.8, 0.4); counter and stove along the back wall.
    x = 100   the same kitchen at 3 a.m., dark, without the table.
    x = 200   inside the teapot: a round enamel cell, radius 4.6, tally marks on the back wall.
"""
import math

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, cutaway

H = 14.6


def _kitchen(ox, night):
    tag = "dpn_" if night else "dp_"

    def col(c):
        if not night:
            return c
        v = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
        return "#%02x%02x%02x" % tuple(int(min(255, a * m + b)) for a, m, b in zip(v, (0.24, 0.27, 0.42), (6, 8, 24)))
    M = lambda n, c, r=0.7: mat(tag + n, col(c), r)  # noqa
    X0, X1, Y0, Y1 = ox - 11.0, ox + 11.0, -8.0, 11.0
    wall, tile, tile2, trim, wood, dark = M("wall", "#ffd98f", .9), M("tile", "#f7f7f0", .3), M("tile2", "#58b7a8", .3), M("trim", "#fff6e0"), M("wood", "#b9783f"), M("dark", "#6b4426")
    steel, white, red = M("steel", "#c3cad6", .3), M("white", "#fbfbf5", .4), M("red", "#e2473c", .5)
    F = Batch(tag + "floor")
    for i in range(-8, 9):
        for j in range(-7, 9):
            F.box((ox + i * 2.6, j * 2.6, -0.1), (2.56, 2.56, 0.2), M("fa", "#e8825a", .45) if (i + j) % 2 else M("fb", "#f3dcb8", .45))
    F.box((ox, 1.5, -0.25), (46.0, 44.0, 0.2), M("grout", "#a8785c", .9))
    F.build(shadows=False)

    def group(name, c, size, p, n, extra=None):
        B = Batch(tag + name)
        B.box((c[0], c[1], H / 2), (size[0], size[1], H), wall)
        if extra:
            extra(B)
        cutaway(B.build(), p, n)

    def back(B):
        for i in range(17):                                                             # splash tiles
            for j in range(3):
                B.box((X0 + 0.7 + i * 1.29, Y0 + 0.08, 3.9 + j * 1.29), (1.22, 0.12, 1.22), tile2 if (i + j) % 3 == 0 else tile)
        wx = ox + 5.6                                                                    # window on screen-left
        B.box((wx, Y0 + 0.2, 9.2), (5.2, 0.3, 4.0), trim)
        B.box((wx, Y0 + 0.33, 9.2), (4.5, 0.1, 3.3), emit_mat(tag + "sky", "#101c4a" if night else "#ffb36b", 0.8 if night else 1.5))
        if night:
            B.box((wx + 0.9, Y0 + 0.42, 9.8), (0.8, 0.05, 0.8), emit_mat("dpn_moon", "#fff3cf", 2.4))
        B.box((wx, Y0 + 0.42, 9.2), (0.2, 0.12, 3.3), trim)
        B.box((wx, Y0 + 0.42, 9.2), (4.5, 0.12, 0.2), trim)
        for i in range(6):                                                              # short curtain
            B.box((wx - 2.3 + i * 0.92, Y0 + 0.6, 10.9), (0.86, 0.2, 1.3 + 0.2 * (i % 2)), M("cur%d" % (i % 2), ("#ff7a5c", "#ffffff")[i % 2], .9))
        B.box((ox - 4.6, Y0 + 0.3, 10.7), (8.4, 0.3, 0.3), dark)                          # rail for the pans
        cx, cz = ox + 0.9, 11.6                                                          # wall clock
        B.cone((cx, Y0 + 0.1, cz), 0.0, 0.0, 0.01, white)
        B.box((cx, Y0 + 0.2, cz), (2.4, 0.25, 2.4), red)
        B.box((cx, Y0 + 0.33, cz), (2.0, 0.1, 2.0), emit_mat("dpn_clock", "#fff6d8", 0.75) if night else white)
        for a in range(4):
            q = a * math.pi / 2
            B.box((cx + 0.82 * math.sin(q), Y0 + 0.42, cz + 0.82 * math.cos(q)), (0.14, 0.06, 0.14), dark)
        B.box((cx, Y0 + 0.44, cz + 0.36), (0.1, 0.05, 0.78), mat(tag + "hand", "#2b2e36", .6))
        s = -1 if night else 1                                                           # 3 o'clock is on the viewer's right = -x
        if night:
            B.box((cx + s * 0.27, Y0 + 0.44, cz), (0.56, 0.05, 0.14), mat(tag + "hand", "#2b2e36", .6))
        else:
            B.box((cx - 0.17, Y0 + 0.44, cz - 0.17), (0.14, 0.05, 0.5), mat(tag + "hand", "#2b2e36", .6))
    group("back", (ox, Y0 - 0.25), (X1 - X0, 0.5), (ox, Y0, 0), (0, 1, 0), back)
    group("front", (ox, Y1 + 0.25), (X1 - X0, 0.5), (ox, Y1, 0), (0, -1, 0))
    group("left", (X0 - 0.25, 1.5), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0), lambda B: (B.box((X0 + 0.1, 2.5, 4.2), (0.3, 4.8, 8.4), trim), B.box((X0 + 0.2, 2.5, 4.1), (0.3, 4.1, 8.0), dark)))
    group("right", (X1 + 0.25, 1.5), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0))
    B = Batch(tag + "counter")
    B.box((ox - 1.0, -6.7, 1.45), (17.0, 2.5, 2.9), M("cab", "#4f9fd8", .5))
    B.box((ox - 1.0, -6.6, 3.0), (17.4, 2.8, 0.3), white)
    for i in range(6):
        B.box((ox - 8.0 + i * 2.8, -5.42, 1.5), (2.4, 0.1, 2.3), M("door", "#6cb6ea", .5))
        B.box((ox - 7.2 + i * 2.8, -5.33, 2.2), (0.5, 0.12, 0.14), steel)
    B.box((ox - 4.6, -6.6, 3.4), (4.4, 2.2, 0.5), steel)                                   # stove
    for sx in (-1, 1):
        B.cone((ox - 4.6 + sx * 1.1, -6.6, 3.65), 0.75, 0.75, 0.12, M("burner", "#33363f"), sides=18)
        B.cone((ox - 4.6 + sx * 1.1, -5.45, 3.4), 0.2, 0.2, 0.1, red, sides=10)
    B.cone((ox - 5.7, -6.6, 3.8), 1.0, 1.05, 1.2, red, sides=22)                            # pot
    B.box((ox + 1.7, -6.7, 4.05), (2.2, 2.0, 1.8), white)                                   # rice cooker
    B.box((ox + 1.7, -6.7, 5.05), (1.8, 1.6, 0.3), M("rc", "#ff8fb3", .4))
    B.box((ox + 1.7, -5.66, 3.75), (0.7, 0.1, 0.5), emit_mat(tag + "led", "#ff8a3a", 1.6))
    for i, c in enumerate(("#e2473c", "#5a2f1c", "#f2c230")):                               # sauce bottles
        B.cone((ox + 3.7 + i * 0.85, -7.0, 3.15), 0.3, 0.26, 1.3, M("bt%d" % i, c, .3), sides=12)
        B.cone((ox + 3.7 + i * 0.85, -7.0, 4.45), 0.14, 0.1, 0.4, white, sides=10)
    B.build()
    B = Batch(tag + "gas")                                                                # little green gas bottle
    g = M("gas", "#7ed35a", .4)
    B.cone((ox - 9.6, -3.9, 0.1), 0.85, 1.1, 0.5, g, sides=20)
    B.cone((ox - 9.6, -3.9, 0.6), 1.1, 1.1, 1.0, g, sides=20)
    B.cone((ox - 9.6, -3.9, 1.6), 1.1, 0.5, 0.6, g, sides=20)
    B.cone((ox - 9.6, -3.9, 2.3), 0.6, 0.6, 0.35, g, sides=14)
    B.box((ox + 9.2, -6.2, 5.0), (3.2, 3.0, 10.0), M("fridge", "#ff9d8a", .35))              # fridge
    B.box((ox + 9.2, -4.65, 6.3), (3.24, 0.1, 0.14), M("seam", "#c96a58"))
    B.box((ox + 8.0, -4.5, 7.6), (0.2, 0.25, 1.6), steel)
    for i, c in enumerate(("#ffe14d", "#7ed35a", "#5ab8ff")):
        B.box((ox + 9.0 + 0.5 * i, -4.62, 8.6 - 0.5 * (i % 2)), (0.4, 0.1, 0.4), M("mag%d" % i, c))
    B.build()
    if not night:
        B = Batch("dp_table")
        B.box((-1.8, 0.4, 2.87), (5.6, 3.2, 0.26), wood)
        for sx in (-1, 1):
            for sy in (-1, 1):
                B.box((-1.8 + sx * 2.5, 0.4 + sy * 1.3, 1.37), (0.32, 0.32, 2.74), dark)
        B.build()
    C = Batch(tag + "ceiling")
    C.box((ox, 1.5, H + 0.2), (X1 - X0 + 1.0, Y1 - Y0 + 1.0, 0.4), M("ceil", "#f6ead0", .95))
    cutaway(C.build(shadows=False), (ox, 0, H), (0, 0, -1))


def build(rng, lk):
    _kitchen(0.0, False)
    _kitchen(100.0, True)
    K.area_light((0, 3.0, 13.6), (9.0, 7.0), 1250.0, "#ffe7c6", shadow=True, square=True)
    S.point((5.6, -5.5, 9.0), "#ffb070", 500.0, 1.2)
    S.point((0.0, 14.0, 8.0), "#ffeeda", 1300.0, 3.0)
    S.point((105.6, -5.0, 9.5), "#7f9cff", 520.0, 1.2)
    S.point((100.0, 13.0, 9.0), "#8f9dff", 420.0, 3.0)
    g, g2, speck = mat("tk_wall", "#1f6b49", 0.35), mat("tk_wall2", "#27805a", 0.35), mat("tk_speck", "#e9efe2", 0.6)
    B = Batch("tk_room")
    n, R, ox = 24, 4.6, 200.0
    for i in range(n):
        a = 2 * math.pi * i / n
        if math.sin(a) > 0.45:                                                            # open toward the camera (+y)
            continue
        B.box((ox + R * math.cos(a), R * math.sin(a), 4.6), (0.4, 2 * R * math.tan(math.pi / n) + 0.06, 9.2), g if i % 2 else g2, yaw=math.degrees(a))
    B.cone((ox, 0, 9.0), R + 0.3, 1.6, 3.0, g2, sides=24)
    B.box((ox, 1.0, 12.2), (30.0, 24.0, 0.4), mat('tk_dark', '#0c1f17', 0.95))
    for sx in (-1, 1):
        B.box((ox + sx * 9.0, 2.0, 5.0), (8.4, 0.6, 16.0), mat('tk_dark2', '#0f2a1f', 0.95))
    B.cone((ox, 0, -0.2), R + 0.2, R + 0.2, 0.2, g2, sides=32)
    for i in range(60):
        a, z = rng.uniform(math.pi * 1.02, math.pi * 1.98), rng.uniform(0.5, 7.0)
        B.box((ox + (R - 0.23) * math.cos(a), (R - 0.23) * math.sin(a), z), (0.06, 0.13, 0.13), speck, yaw=math.degrees(a))
    for r in range(3):                                                                    # tally marks: a thousand years
        for q in range(5):
            x, z = ox - 2.9 + q * 1.25, 6.4 - r * 0.95
            y = -math.sqrt(max(0.1, (R - 0.42) ** 2 - (x + 0.3 - ox) ** 2))
            for i in range(4):
                B.box((x + i * 0.2, y, z), (0.07, 0.1, 0.62), speck)
    B.build()
    S.point((198.0, 1.5, 7.6), "#ffe9b8", 260.0, 0.4)
    S.point((201.5, 6.5, 4.0), "#9fe8c4", 130.0, 1.5)
