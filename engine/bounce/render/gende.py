"""Gende: a huge, gentle genderuwo in a fun run. Creature style "gende". Faces +y at yaw 0, feet at z = 0, 10.6 studs tall.

    gd_body (rx lean, ry sway, at the hips) > gd_head (rx nod, ry tilt, rz turn) > gd_mouth (z scale),
    gd_browL/R (ry), gd_pupL/R (rz, rx), gd_lidL/R (z scale); gd_armL/R (rx forward, ry out), gd_legL/R (rx),
    gd_medal (the tiny medal, scale 0 or 1).
"""
import kunti

FUR, FUR2, FUR3, SKIN, DARK = "#7a4a2b", "#8f5a35", "#643a20", "#e0aa7c", "#24150d"


def build(k):
    import sets_school
    piv, put = kunti._tools(k)
    for sx, nm in ((-1, "L"), (1, "R")):
        lg = piv("gd_leg" + nm, k.root, (sx * 1.25, 0, 3.3))
        put(k.box((2.0, 2.1, 2.9), (0, 0, -1.4), FUR3, bevel=0.35), lg)
        for i in range(3):
            put(k.box((0.55, 0.3, 0.9), (-0.65 + i * 0.65, 1.02, -1.9 - 0.12 * (i % 2)), FUR2, rot=(-8, 0, 0), bevel=0.1), lg)
        put(k.box((2.1, 2.9, 0.7), (0, 0.45, -2.95), SKIN, bevel=0.2), lg)
        for i in range(3):
            put(k.box((0.55, 0.5, 0.5), (-0.65 + i * 0.65, 1.9, -3.0), SKIN, bevel=0.15), lg)
    body = piv("gd_body", k.root, (0, 0, 3.1))
    put(k.box((5.0, 3.6, 2.6), (0, 0, 0.9), FUR, bevel=0.6), body)
    put(k.box((5.4, 3.7, 2.9), (0, 0, 2.7), FUR, bevel=0.7), body)
    put(k.box((3.5, 0.5, 2.4), (0, 1.68, 1.1), "#a8764a", bevel=0.24), body)
    for row, (z, w, c) in enumerate(((3.9, 5.0, FUR2), (0.0, 4.4, FUR3))):        # shaggy rows, front and back
        for i in range(8):
            x = -w / 2 + w * (i + 0.5) / 8
            for s in (-1, 1):
                put(k.box((w / 8 * 0.95, 0.3, 0.95 + 0.25 * (i % 2)), (x, s * 1.78, z - 0.3), c, rot=(-s * 9, 0, (i % 3 - 1) * 5), bevel=0.1), body)
    put(k.box((2.9, 0.12, 1.75), (0, 1.98, 2.35), "#ffffff", bevel=0.05), body)   # race number
    put(k.box((2.9, 0.14, 0.4), (0, 1.99, 3.05), "#ff4f6d", bevel=0.03), body)
    t = sets_school.text("013", (0, 2.07, 2.1), 1.25, "#1d2333")
    put(t, body)
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("gd_arm" + nm, body, (sx * 2.95, 0, 3.7))
        put(k.box((1.5, 1.8, 2.7), (0, 0, -1.0), FUR, bevel=0.4), a)
        put(k.box((1.7, 2.0, 1.9), (0, 0, -2.9), FUR3, bevel=0.4), a)
        for i in range(3):
            put(k.box((0.45, 0.3, 0.9), (-0.45 + i * 0.45, 0.95, -2.4), FUR2, rot=(-10, 0, 0), bevel=0.1), a)
        put(k.box((1.35, 1.4, 1.0), (0, 0, -4.2), SKIN, bevel=0.3), a)
        put(k.box((0.4, 0.42, 0.85), (0, 0.45, -4.85), SKIN, bevel=0.14), a)       # pointing finger
    m = piv("gd_medal", body, (0, 2.1, 4.1), 0.001)
    for sx in (-1, 1):
        put(k.box((0.12, 0.06, 0.95), (sx * 0.27, 0, -0.35), "#ff3b3b", rot=(0, -sx * 32, 0), bevel=0.0), m)
    put(k.cyl(0.36, 0.14, (0, 0.06, -0.95), "#ffcf2e", rot=(90, 0, 0), bevel=0.02), m)
    hd = piv("gd_head", body, (0, 0.2, 4.1))
    put(k.box((4.0, 3.2, 3.3), (0, 0, 1.5), FUR, bevel=0.7), hd)
    for i in range(9):                                                           # mop of hair
        a = -1.7 + i * 0.425
        put(k.box((0.6, 1.2, 1.1 + 0.35 * (i % 3)), (a, -0.1 + 0.25 * (i % 2), 3.2), (FUR3, FUR2)[i % 2], rot=(10 * (i % 3 - 1), a * 16, 0), bevel=0.15), hd)
    for sx in (-1, 1):
        put(k.box((0.5, 0.9, 1.0), (sx * 2.1, 0.1, 1.5), SKIN, bevel=0.2), hd)     # ears
        for i in range(3):
            put(k.box((0.5, 0.5, 1.2), (sx * (1.85 - 0.1 * i), 1.0 - 0.7 * i, 0.15), FUR2, rot=(0, sx * 8, 0), bevel=0.14), hd)
    put(k.box((3.0, 0.4, 2.2), (0, 1.55, 1.35), SKIN, bevel=0.25), hd)
    put(k.box((4.12, 3.34, 0.55), (0, 0, 2.72), "#ff3b3b", bevel=0.08), hd)       # headband
    put(k.box((4.16, 3.38, 0.16), (0, 0, 2.72), "#ffffff", bevel=0.02), hd)
    for sx, nm in ((-1, "L"), (1, "R")):
        put(k.sphere(0.56, (sx * 0.72, 1.72, 1.75), "#ffffff", scale=(1, 0.5, 1.1), rough=0.25), hd)
        p = piv("gd_pup" + nm, hd, (sx * 0.72, 1.2, 1.75))
        put(k.sphere(0.29, (0, 0.78, 0), "#2a160c", scale=(1, 0.45, 1.1), rough=0.2), p)
        put(k.sphere(0.09, (0.09, 0.9, 0.12), "#ffffff", rough=0.2, emit=0.5), p)
        b = piv("gd_brow" + nm, hd, (sx * 0.72, 2.0, 2.5))
        put(k.box((1.05, 0.25, 0.28), (0, 0, 0), DARK, bevel=0.08), b)
        ld = piv("gd_lid" + nm, hd, (sx * 0.72, 1.8, 2.42), 0.001)
        put(k.box((1.25, 0.62, 1.32), (0, 0, -0.66), "#c98f62", bevel=0.1), ld)
        put(k.sphere(0.24, (sx * 1.18, 1.75, 0.95), "#ff9d8a", scale=(1.2, 0.35, 0.8)), hd)
    put(k.box((0.85, 0.6, 0.6), (0, 1.95, 1.15), "#c47d55", bevel=0.2), hd)
    m = piv("gd_mouth", hd, (0, 1.78, 0.75))
    put(k.box((1.5, 0.2, 0.8), (0, 0, -0.38), "#4a1220", bevel=0.08), m)
    put(k.box((0.8, 0.08, 0.25), (0, 0.1, -0.6), "#f47c93", bevel=0.03), m)
    for sx in (-1, 1):
        put(k.box((0.24, 0.2, 0.42), (sx * 0.52, 1.92, 0.62), "#fffbe8", bevel=0.05), hd)  # two harmless little fangs
