"""Babi ngepet and who he is by day. Creature styles "babi" (5.6 studs) and "pakrt" (5.7). Face +y at yaw 0, feet at z = 0.
Both share the pivot names, so one rig drives both:

    ng_legL/R (rx) ; ng_body (rx lean, ry sway, at the hips) > ng_head (rx nod, ry tilt, rz turn) > ng_mouth (z scale),
    ng_browL/R (ry), ng_pupL/R (rz, rx), ng_lidL/R (z scale), ng_tearL/R (z scale), ng_earL/R (ry, pig only), ng_mata (glasses, z shift by rx) ;
    ng_armL/R (rx forward, ry out) > ng_elL/R (rx) ; right hand, scale 0 or 1: ng_hp, ng_sendal, ng_kompas > ng_jarum (rz), ng_buku ;
    ng_tail (rz, pig only). L is the -x side. Things in the hand face forward when the forearm points straight ahead.
The same sarong and glasses on both are the clue of episode 7.
"""
import kunti

PINK, PINK2, DEEP, DARK = "#ff9fb2", "#ff86a0", "#e8607f", "#2a1720"
S1, S2, S3 = "#1f7f6b", "#ffd45a", "#0f4f45"
TAN, TAN2 = "#c98a5a", "#b57747"


def sarung(k, put, body, w, d, z1, h, flare=1.12):
    """Checked sarong: top edge at z1, h long."""
    put(k.box((w, d, h * 0.55), (0, 0, z1 - h * 0.27), S1, bevel=0.07, rough=0.8), body)
    put(k.box((w * flare, d * flare, h * 0.55), (0, 0, z1 - h * 0.74), S1, bevel=0.07, rough=0.8), body)
    for i, u in enumerate((0.2, 0.48, 0.78, 0.94)):
        f = 1.0 if u < 0.5 else flare
        put(k.box((w * f + 0.05, d * f + 0.05, 0.1), (0, 0, z1 - h * u), S2 if i % 2 else S3, bevel=0.0, rough=0.8), body)
    for i in range(5):
        x = (i - 2) * w * 0.235
        for s in (-1, 1):
            put(k.box((0.1, 0.06, h * 0.52), (x, s * (d / 2 + 0.01), z1 - h * 0.27), S3 if i % 2 else S2, bevel=0.0, rough=0.8), body)
            put(k.box((0.1, 0.06, h * 0.52), (x * flare, s * (d * flare / 2 + 0.01), z1 - h * 0.74), S3 if i % 2 else S2, bevel=0.0, rough=0.8), body)
    put(k.box((w * 0.42, 0.3, 0.42), (0.1, d / 2 + 0.05, z1 - 0.12), S1, rot=(0, 12, 0), bevel=0.12, rough=0.8), body)      # rolled knot
    put(k.box((0.5, 0.16, h * 0.7), (0.15, d / 2 + 0.1, z1 - h * 0.4), S3, bevel=0.05, rough=0.8), body)


def eyes(k, piv, put, hd, sx0, y, z, r, brow):
    """Eyes, round glasses, brows, lids, tears."""
    g = piv("ng_mata", hd, (0, 0, 0))
    for sx, nm in ((-1, "L"), (1, "R")):
        x = sx * sx0
        put(k.sphere(r, (x, y, z), "#ffffff", scale=(1, 0.5, 1.1), rough=0.25), hd)
        p = piv("ng_pup" + nm, hd, (x, y - 0.4, z))
        put(k.sphere(r * 0.47, (0, 0.4 + r * 0.36, 0), "#1b0f14", scale=(1, 0.45, 1.1), rough=0.2), p)
        put(k.sphere(r * 0.15, (0.05, 0.4 + r * 0.56, 0.09), "#ffffff", rough=0.2, emit=0.5), p)
        put(k.torus(r * 1.18, 0.065, (x, y + r * 0.72, z), "#26262e", rot=(90, 0, 0), rough=0.3), g)
        b = piv("ng_brow" + nm, hd, (x, y + r * 0.62, z + r * 1.62))
        put(k.box((r * 1.8, 0.2, 0.17), (0, 0, 0), brow, bevel=0.06), b)
        ld = piv("ng_lid" + nm, hd, (x, y + 0.03, z + r * 1.12), 0.001)
        put(k.box((r * 2.1, r * 1.12, r * 2.25), (0, 0, -r * 1.12), TAN2 if brow != DEEP else PINK2, bevel=0.08), ld)
        tr = piv("ng_tear" + nm, hd, (x * 1.12, y + r * 0.8, z - r * 0.8), 0.001)
        put(k.box((0.18, 0.1, 0.72), (0, 0, -0.35), "#6fc4ff", emit=0.6, rough=0.2, bevel=0.04), tr)
        put(k.sphere(0.15, (0, 0.02, -0.74), "#b4e0ff", scale=(1, 0.7, 1.2), emit=0.6, rough=0.2), tr)
    put(k.box((sx0 * 2 - r * 2.2 + 0.1, 0.1, 0.1), (0, y + r * 0.74, z + 0.05), "#26262e", bevel=0.0), g)


def hands(k, piv, put, e, z):
    """What the right hand can hold."""
    h = piv("ng_hp", e, (0, 0.3, z), 0.001)
    put(k.box((0.95, 1.7, 0.14), (0, 0.45, 0), "#1f2a44", bevel=0.05), h)
    put(k.box((0.83, 1.5, 0.05), (0, 0.45, -0.08), "#ff5fa2", emit=1.6, bevel=0.0), h)
    s = piv("ng_sendal", e, (0, 0.2, z), 0.001)
    sendal(k, put, s, flat=True)
    c = piv("ng_kompas", e, (0, 0.35, z - 0.1), 0.001)
    put(k.cyl(0.78, 0.24, (0, 0.3, 0), "#d9a53a", rough=0.3), c)
    put(k.cyl(0.66, 0.05, (0, 0.3, -0.13), "#fffbe8"), c)
    for a, b in ((0, 0.5), (0, -0.5), (0.5, 0), (-0.5, 0)):
        put(k.box((0.09, 0.09, 0.03), (a, 0.3 + b, -0.16), "#26262e", bevel=0.0), c)
    j = piv("ng_jarum", c, (0, 0.3, -0.19))
    put(k.box((0.15, 0.52, 0.04), (0, 0.26, 0), "#ff2f45", bevel=0.0), j)
    put(k.box((0.15, 0.52, 0.04), (0, -0.26, 0), "#3a4660", bevel=0.0), j)
    b = piv("ng_buku", e, (0, 0.3, z), 0.001)
    for sx in (-1, 1):
        put(k.box((1.0, 1.35, 0.1), (sx * 0.5, 0.35, 0.06 * 1), "#b3262f", rot=(0, sx * -10, 0), bevel=0.02), b)
        put(k.box((0.9, 1.22, 0.06), (sx * 0.5, 0.35, -0.02), "#fffdf2", rot=(0, sx * -10, 0), bevel=0.0), b)


def sendal(k, put, p, flat=False):
    """Blue rubber flip-flop, 1.0 x 1.75; flat: sole normal along -z (in a hand), else lying on the ground."""
    f = (lambda x, y, z: (x, y, -z)) if flat else (lambda x, y, z: (x, y, z))
    put(k.box((0.95, 1.75, 0.16), f(0, 0.35, 0.08), "#ffffff", bevel=0.07), p)
    put(k.box((0.99, 1.79, 0.09), f(0, 0.35, 0.03), "#2a6df0", bevel=0.04), p)
    for sx in (-1, 1):
        put(k.box((0.12, 0.95, 0.12), f(sx * 0.24, 0.55, 0.3), "#2a6df0", rot=((1 if flat else -1) * -14, 0, sx * 24), bevel=0.03), p)


def babi(k):
    piv, put = kunti._tools(k)
    for sx, nm in ((-1, "L"), (1, "R")):
        g = piv("ng_leg" + nm, k.root, (sx * 0.62, 0, 1.05))
        put(k.box((0.8, 0.85, 0.95), (0, 0, -0.42), PINK, bevel=0.2), g)
        put(k.box((0.84, 0.98, 0.32), (0, 0.05, -0.88), DEEP, bevel=0.1), g)
    body = piv("ng_body", k.root, (0, 0, 0.95))
    put(k.box((2.8, 2.3, 2.3), (0, 0, 1.2), PINK, bevel=0.65), body)
    sarung(k, put, body, 2.95, 2.45, 1.35, 1.65)
    t = piv("ng_tail", body, (0, -1.15, 1.7))
    for i, (x, y, z) in enumerate(((0, -0.1, 0), (0.18, -0.25, 0.12), (0.1, -0.38, 0.32), (-0.14, -0.45, 0.26), (-0.1, -0.55, 0.05))):
        put(k.sphere(0.13, (x, y, z), DEEP), t)
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("ng_arm" + nm, body, (sx * 1.45, 0, 1.95))
        put(k.box((0.72, 0.78, 1.1), (0, 0, -0.4), PINK, bevel=0.2), a)
        e = piv("ng_el" + nm, a, (0, 0, -0.85))
        put(k.box((0.66, 0.72, 0.85), (0, 0, -0.3), PINK2, bevel=0.18), e)
        for q in (-1, 1):
            put(k.box((0.33, 0.78, 0.36), (q * 0.19, 0.02, -0.8), DEEP, bevel=0.09), e)
        if nm == "R":
            hands(k, piv, put, e, -1.12)
    hd = piv("ng_head", body, (0, 0.1, 2.15))
    put(k.box((2.75, 2.15, 2.2), (0, 0, 1.1), PINK, bevel=0.55), hd)
    for sx, nm in ((-1, "L"), (1, "R")):
        er = piv("ng_ear" + nm, hd, (sx * 0.95, 0.1, 2.05))
        put(k.box((0.85, 0.3, 0.95), (sx * 0.12, 0, 0.35), PINK2, rot=(0, sx * 24, 0), bevel=0.13), er)
        put(k.box((0.5, 0.1, 0.58), (sx * 0.12, 0.13, 0.34), DEEP, rot=(0, sx * 24, 0), bevel=0.05), er)
        put(k.sphere(0.2, (sx * 1.02, 0.98, 0.72), DEEP, scale=(1.2, 0.4, 0.8)), hd)
    eyes(k, piv, put, hd, 0.6, 1.02, 1.5, 0.4, DEEP)
    put(k.box((1.2, 0.75, 0.82), (0, 1.25, 0.85), PINK2, bevel=0.26), hd)
    for sx in (-1, 1):
        put(k.sphere(0.13, (sx * 0.26, 1.62, 0.87), "#a83a58", scale=(0.8, 0.4, 1.3)), hd)
    m = piv("ng_mouth", hd, (0, 1.06, 0.47))
    put(k.box((0.95, 0.16, 0.52), (0, 0, -0.25), "#4a1220", bevel=0.06), m)
    put(k.box((0.55, 0.08, 0.18), (0, 0.07, -0.4), "#f47c93", bevel=0.03), m)


def pakrt(k):
    piv, put = kunti._tools(k)
    for sx, nm in ((-1, "L"), (1, "R")):
        g = piv("ng_leg" + nm, k.root, (sx * 0.5, 0, 1.2))
        put(k.box((0.7, 0.7, 1.1), (0, 0, -0.5), TAN, bevel=0.12), g)
        put(k.box((0.8, 1.15, 0.22), (0, 0.18, -1.08), "#6b4426", bevel=0.06), g)
    body = piv("ng_body", k.root, (0, 0, 1.2))
    put(k.box((2.15, 1.35, 2.1), (0, 0, 1.45), "#f7f5ee", bevel=0.25, rough=0.8), body)              # white singlet
    put(k.sphere(0.85, (0, 0.35, 1.05), "#f7f5ee", scale=(1.1, 0.8, 0.9), rough=0.8), body)           # belly
    put(k.box((0.95, 0.12, 0.5), (0, 0.66, 2.4), TAN, bevel=0.05), body)
    sarung(k, put, body, 2.3, 1.75, 0.85, 1.6)
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("ng_arm" + nm, body, (sx * 1.42, 0, 2.25))
        put(k.box((0.68, 0.72, 1.15), (0, 0, -0.42), TAN, bevel=0.16), a)
        e = piv("ng_el" + nm, a, (0, 0, -0.95))
        put(k.box((0.62, 0.66, 1.05), (0, 0, -0.42), TAN, bevel=0.15), e)
        put(k.box((0.66, 0.68, 0.42), (0, 0, -0.98), TAN2, bevel=0.14), e)
        if nm == "R":
            hands(k, piv, put, e, -1.2)
    hd = piv("ng_head", body, (0, 0.05, 2.55))
    put(k.box((1.95, 1.75, 1.9), (0, 0, 0.98), TAN, bevel=0.45), hd)
    for sx in (-1, 1):                                                                                # hair only at the sides
        put(k.box((0.3, 1.3, 0.75), (sx * 0.95, -0.15, 1.15), "#55525c", bevel=0.12, rough=0.9), hd)
        put(k.box((0.25, 0.4, 0.5), (sx * 1.08, 0.25, 0.9), TAN, bevel=0.1), hd)
        put(k.box((0.52, 0.2, 0.22), (sx * 0.26, 0.98, 0.52), "#55525c", rot=(0, sx * 12, 0), bevel=0.08), hd)
    put(k.box((1.7, 0.4, 0.95), (0, -0.8, 1.15), "#55525c", bevel=0.15, rough=0.9), hd)
    put(k.sphere(0.12, (0.4, 0.45, 1.9), "#ffe9d0", scale=(2.2, 1.2, 0.5), rough=0.1, emit=0.6), hd)
    eyes(k, piv, put, hd, 0.46, 0.86, 1.2, 0.31, "#55525c")
    put(k.box((0.36, 0.4, 0.4), (0, 1.02, 0.82), TAN2, bevel=0.13), hd)
    m = piv("ng_mouth", hd, (0, 0.86, 0.38))
    put(k.box((0.7, 0.14, 0.42), (0, 0, -0.2), "#4a1220", bevel=0.05), m)
    put(k.box((0.4, 0.07, 0.14), (0, 0.06, -0.32), "#f47c93", bevel=0.03), m)
