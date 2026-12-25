"""Jin: a grand purple teapot jinn who mostly needs someone to talk to. Creature style "jin". Faces +y at yaw 0, smoke tail tip
at z = 0, 9.4 studs tall (use the path scale to make him giant or Ucup-sized).

    jn_t0..jn_t3 (tail puffs, spin rz) ; jn_body (rx lean, ry sway, at the hips z 3.2) > jn_head (rx nod, ry tilt, rz turn) >
    jn_mouth (z scale), jn_beard (rx), jn_browL/R (ry; sx 1), jn_pupL/R (rz, rx), jn_lidL/R (z scale), jn_tearL/R (z scale),
    jn_f0, jn_f1 (tear fountain, two alternating frames, scale 0 or 1); jn_armL/R (rx forward, ry out) > jn_elL/R (rx elbow) ;
    right hand: jn_finger, jn_hp, left hand: jn_fingerL (scale 0 or 1). L is the -x side.
"""
import math

import kunti

SKIN, SKIN2, DEEP, GOLD, HAIR, SMOKE = "#a266f2", "#8d50df", "#6a34bd", "#ffc93c", "#2b1547", "#c9a2ff"


def build(k):
    piv, put = kunti._tools(k)
    for i, (z, r, h) in enumerate(((0.35, 0.34, 0.8), (1.05, 0.72, 0.9), (1.85, 1.12, 1.0), (2.75, 1.5, 1.1))):
        p = piv("jn_t%d" % i, k.root, (0, 0, z))
        put(k.cyl(r * 0.72, h, (0, 0, 0), SMOKE if i < 2 else SKIN, r2=r, sides=16, bevel=0.05), p)
        for j in range(5):
            a = j * 2 * math.pi / 5 + i
            put(k.sphere(r * 0.46, (r * 0.72 * math.cos(a), r * 0.72 * math.sin(a), 0.12 * (j % 2)), (SMOKE, SKIN, "#dcc2ff")[(i + j) % 3]), p)
    body = piv("jn_body", k.root, (0, 0, 3.2))
    put(k.box((2.7, 1.8, 1.2), (0, 0, 0.35), SKIN2, bevel=0.35), body)
    put(k.box((2.95, 2.0, 0.55), (0, 0, 0.0), GOLD, rough=0.3, bevel=0.12), body)               # belt
    put(k.box((0.8, 0.3, 0.8), (0, 1.0, 0.0), "#ff4f7d", rough=0.2, bevel=0.15), body)
    put(k.box((3.9, 2.1, 2.1), (0, 0, 1.85), SKIN, bevel=0.5), body)
    for sx in (-1, 1):                                                                            # open vest
        put(k.box((1.15, 2.24, 2.35), (sx * 1.45, 0, 1.62), "#1f9e94", bevel=0.3), body)
        put(k.box((0.16, 2.3, 2.3), (sx * 0.86, 0, 1.62), GOLD, rough=0.3, bevel=0.04), body)
    put(k.torus(0.95, 0.13, (0, 0.15, 2.85), GOLD, rot=(12, 0, 0), rough=0.3), body)
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("jn_arm" + nm, body, (sx * 2.3, 0, 2.5))
        put(k.box((1.25, 1.35, 2.0), (0, 0, -0.65), SKIN, bevel=0.35), a)
        put(k.box((1.36, 1.46, 0.3), (0, 0, -0.75), GOLD, rough=0.3, bevel=0.06), a)
        e = piv("jn_el" + nm, a, (0, 0, -1.6))
        put(k.box((1.15, 1.2, 1.7), (0, 0, -0.55), SKIN2, bevel=0.32), e)
        put(k.box((1.34, 1.4, 0.6), (0, 0, -1.05), GOLD, rough=0.3, bevel=0.1), e)
        put(k.box((1.15, 1.15, 0.85), (0, 0, -1.75), SKIN, bevel=0.28), e)
        if nm == "L":
            f = piv("jn_fingerL", e, (0, 0, -2.1), 0.001)
            put(k.box((0.42, 0.44, 1.15), (0, 0, -0.5), SKIN, bevel=0.14), f)
        else:
            f = piv("jn_finger", e, (0, 0, -2.1), 0.001)
            put(k.box((0.36, 0.38, 0.95), (0, 0, -0.42), SKIN, bevel=0.13), f)
            h = piv("jn_hp", e, (0, 0.62, -1.95), 0.001)                                          # his (borrowed) phone, screen toward him
            put(k.box((1.05, 1.8, 0.16), (0, 0.45, 0), "#ff6fae", bevel=0.06), h)
            put(k.box((0.92, 1.62, 0.06), (0, 0.45, 0.1), "#7ff0e0", emit=2.6, bevel=0.0), h)
    hd = piv("jn_head", body, (0, 0.1, 3.0))
    put(k.box((2.75, 2.2, 2.35), (0, 0, 1.15), SKIN, bevel=0.5), hd)
    put(k.cyl(0.62, 0.4, (0, -0.1, 2.45), GOLD, rough=0.3, sides=18), hd)                         # topknot
    for i, (y, z, r) in enumerate(((-0.1, 2.85, 0.55), (-0.45, 3.2, 0.48), (-0.95, 3.15, 0.36), (-1.3, 2.85, 0.24))):
        put(k.sphere(r, (0, y, z), HAIR), hd)
    for sx in (-1, 1):
        put(k.box((0.3, 0.7, 1.0), (sx * 1.5, 0, 1.25), SKIN, rot=(0, sx * 22, 0), bevel=0.12), hd)
        put(k.torus(0.24, 0.07, (sx * 1.55, 0.05, 0.5), GOLD, rot=(90, 0, 0), rough=0.3), hd)
    for sx, nm in ((-1, "L"), (1, "R")):
        put(k.sphere(0.46, (sx * 0.62, 1.08, 1.4), "#ffffff", scale=(1, 0.5, 1.1), rough=0.25), hd)
        p = piv("jn_pup" + nm, hd, (sx * 0.62, 0.65, 1.4))
        put(k.sphere(0.23, (0, 0.65, 0), "#1c0d30", scale=(1, 0.45, 1.1), rough=0.2), p)
        put(k.sphere(0.075, (0.07, 0.75, 0.1), "#ffffff", rough=0.2, emit=0.5), p)
        b = piv("jn_brow" + nm, hd, (sx * 0.64, 1.3, 2.02))
        put(k.box((0.98, 0.24, 0.27), (0, 0, 0), HAIR, bevel=0.08), b)
        ld = piv("jn_lid" + nm, hd, (sx * 0.62, 1.14, 1.95), 0.001)
        put(k.box((1.04, 0.52, 1.08), (0, 0, -0.54), SKIN2, bevel=0.1), ld)
        tr = piv("jn_tear" + nm, hd, (sx * 0.66, 1.3, 1.05), 0.001)
        put(k.box((0.24, 0.12, 0.95), (0, 0, -0.46), "#6fc4ff", emit=0.6, rough=0.2, bevel=0.04), tr)
        put(k.sphere(0.2, (0, 0.02, -0.98), "#b4e0ff", scale=(1, 0.7, 1.2), emit=0.6, rough=0.2), tr)
        put(k.box((0.75, 0.26, 0.24), (sx * 0.42, 1.24, 0.72), HAIR, rot=(0, sx * 14, 0), bevel=0.09), hd)     # moustache with curled ends
        put(k.sphere(0.17, (sx * 0.86, 1.24, 0.74), HAIR), hd)
        put(k.sphere(0.13, (sx * 0.98, 1.22, 0.92), HAIR), hd)
    put(k.box((0.55, 0.5, 0.5), (0, 1.26, 1.05), SKIN2, bevel=0.17), hd)
    m = piv("jn_mouth", hd, (0, 1.1, 0.58))
    put(k.box((1.05, 0.16, 0.66), (0, 0, -0.31), "#3a0d2a", bevel=0.06), m)
    put(k.box((0.9, 0.1, 0.14), (0, 0.06, -0.06), "#ffffff", bevel=0.02), m)
    put(k.box((0.55, 0.08, 0.2), (0, 0.07, -0.52), "#f47c93", bevel=0.03), m)
    bd = piv("jn_beard", hd, (0, 1.0, 0.02))
    put(k.box((0.6, 0.4, 0.5), (0, 0.05, -0.18), HAIR, bevel=0.12), bd)
    put(k.box((0.34, 0.3, 0.45), (0, 0.08, -0.52), HAIR, bevel=0.1), bd)
    for f in range(2):                                                                            # two tear fountains
        p = piv("jn_f%d" % f, hd, (0, 1.15, 1.4), 0.001)
        for sx in (-1, 1):
            for i in range(8):
                u = (i + 0.5 * f + 0.4) / 7.5
                put(k.sphere(0.21 - 0.012 * i, (sx * (0.6 + 2.7 * u), 0.15 + 0.5 * u, 4.6 * u - 6.0 * u * u), ("#6fc4ff", "#b4e0ff")[i % 2], emit=0.6, rough=0.2), p)
