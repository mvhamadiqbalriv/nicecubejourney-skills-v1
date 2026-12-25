"""Poci: the pocong Ucup mistakes for a firecracker. Creature style "poci". Faces +y at yaw 0, feet at z = 0, 5.3 studs + fuse.

    pc_body (rx lean, ry sway) > pc_head (rx nod, ry tilt, rz turn) > pc_mouth (z scale), pc_hidung (ry, rx: the itchy nose),
    pc_browL/R (ry), pc_pupL/R (rz, rx), pc_lidL/R (z scale).
    Fuse on the topknot: pc_sb0..4 (segments, 4 = top) and pc_spark0..4 (sparks at each height), scale 0 or 1.
    pc_tali (the ropes), pc_armL/R (hidden until he is free), pc_gosong (soot), pc_payung (parachute), pc_roket (flame below).
"""
import kunti

CLOTH, FOLD, ROPE, FACE, DARK, SHADE = "#fbf8ee", "#ddd6c4", "#c9a56a", "#cfc3cf", "#221c26", "#a596a8"
SEG = 0.27


def build(k):
    piv, put = kunti._tools(k)
    body = piv("pc_body", k.root, (0, 0, 0.0))
    put(k.box((1.35, 1.1, 0.7), (0, 0, 0.35), FOLD, bevel=0.2), body)
    put(k.box((1.75, 1.35, 1.1), (0, 0, 1.0), CLOTH, bevel=0.3), body)
    put(k.box((2.05, 1.5, 1.6), (0, 0, 2.05), CLOTH, bevel=0.35), body)
    for z, w in ((0.85, 1.75), (1.75, 2.05)):                              # folds of cloth
        put(k.box((w * 0.92, 1.42, 0.1), (0, 0.03, z), FOLD, rot=(0, 7, 0), bevel=0.03), body)
    ropes = piv("pc_tali", body, (0, 0, 0))
    for z, w, d in ((0.62, 1.55, 1.25), (1.4, 2.02, 1.55), (2.6, 2.14, 1.6)):
        put(k.box((w, d, 0.2), (0, 0, z), ROPE, bevel=0.06), ropes)
    put(k.box((0.3, 0.2, 0.42), (0.35, 0.82, 1.32), ROPE, rot=(0, 25, 0), bevel=0.05), ropes)
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("pc_arm" + nm, body, (sx * 1.02, 0, 2.5), 0.001)
        put(k.box((0.44, 0.46, 1.1), (0, 0, -0.42), CLOTH, bevel=0.12), a)
        put(k.box((0.46, 0.48, 0.5), (0, 0, -1.1), FACE, bevel=0.13), a)
        put(k.box((0.15, 0.17, 0.32), (-sx * 0.05, 0.26, -1.02), FACE, rot=(50, 0, 0), bevel=0.04), a)
    hd = piv("pc_head", body, (0, 0, 2.75))
    put(k.box((2.15, 1.65, 2.0), (0, 0, 0.95), CLOTH, bevel=0.45), hd)
    put(k.box((1.6, 0.25, 1.5), (0, 0.76, 0.92), FOLD, bevel=0.22), hd)
    put(k.box((1.42, 0.25, 1.32), (0, 0.82, 0.92), FACE, bevel=0.2), hd)
    put(k.cyl(0.72, 0.4, (0, 0, 2.0), CLOTH, r2=0.4), hd)                    # topknot
    put(k.torus(0.42, 0.1, (0, 0, 2.18), ROPE), hd)
    put(k.cyl(0.36, 0.4, (0, 0, 2.42), CLOTH, r2=0.6), hd)
    for i in range(5):                                                      # the "fuse"
        z = 2.6 + i * SEG
        s = piv("pc_sb%d" % i, hd, (0, 0, z))
        put(k.cyl(0.1, SEG + 0.04, (0.03 * (i % 2), 0, SEG / 2), ROPE, rot=(0, 8 * (-1) ** i, 0), bevel=0.0, sides=10), s)
        p = piv("pc_spark%d" % i, hd, (0, 0, z + SEG), 0.001)
        put(k.sphere(0.15, (0, 0, 0), "#fff3b0", emit=14.0), p)
        for j, (rx, ry) in enumerate(((0, 0), (0, 60), (0, 120), (60, 0), (120, 0), (45, 45), (-45, 45))):
            put(k.box((0.05, 0.05, 0.85 - 0.12 * (j % 3)), (0, 0, 0), ("#ffd23f", "#ff8a2b")[j % 2], rot=(rx, ry, 0), emit=9.0, bevel=0.0), p)
    for sx, nm in ((-1, "L"), (1, "R")):
        put(k.sphere(0.36, (sx * 0.38, 0.86, 1.12), SHADE, scale=(1.05, 0.35, 1.08), rough=0.8), hd)
        put(k.sphere(0.3, (sx * 0.38, 0.93, 1.14), "#ffffff", scale=(1, 0.5, 1.1), rough=0.25), hd)
        p = piv("pc_pup" + nm, hd, (sx * 0.38, 0.66, 1.14))
        put(k.sphere(0.145, (0, 0.44, 0), "#111111", scale=(1, 0.45, 1.1), rough=0.2), p)
        put(k.sphere(0.045, (0.045, 0.5, 0.06), "#ffffff", rough=0.2, emit=0.5), p)
        b = piv("pc_brow" + nm, hd, (sx * 0.38, 1.05, 1.6))
        put(k.box((0.5, 0.12, 0.12), (0, 0, 0), DARK, bevel=0.03), b)
        ld = piv("pc_lid" + nm, hd, (sx * 0.38, 0.97, 1.5), 0.001)
        put(k.box((0.68, 0.38, 0.72), (0, 0, -0.36), SHADE, bevel=0.07), ld)
        put(k.sphere(0.12, (sx * 0.58, 0.95, 0.68), "#ff9db0", scale=(1.2, 0.35, 0.8)), hd)
    n = piv("pc_hidung", hd, (0, 0.95, 0.92))
    put(k.box((0.3, 0.34, 0.26), (0, 0.12, -0.06), "#e8919f", bevel=0.09), n)
    m = piv("pc_mouth", hd, (0, 0.93, 0.62))
    put(k.box((0.62, 0.12, 0.42), (0, 0, -0.19), "#4a1220", bevel=0.05), m)
    put(k.box((0.34, 0.06, 0.12), (0, 0.05, -0.3), "#f47c93", bevel=0.02), m)
    g = piv("pc_gosong", hd, (0, 0, 0), 0.001)                              # what a rocket flight leaves behind
    for i in range(9):
        a = i * 40
        put(k.box((0.1, 0.1, 0.7), (0.0, 0, 2.75), DARK, rot=(24 * (1 if i % 2 else -1), 26 * ((i % 5) - 2), a), bevel=0.0), g)
    for x, z, r in ((-0.55, 0.45, 0.17), (0.74, 1.84, 0.15), (0.15, 0.3, 0.1)):
        put(k.sphere(r, (x, 0.94, z), "#4a434c", scale=(1.3, 0.25, 0.8), rough=1.0), g)
    p = piv("pc_payung", hd, (0, 0, 2.2), 0.001)
    put(k.sphere(3.0, (0, 0, 3.0), CLOTH, scale=(1, 1, 0.5)), p)
    put(k.torus(2.95, 0.12, (0, 0, 3.0), ROPE), p)
    for a in (-1, 1):
        for b in (-1, 1):
            put(k.box((0.07, 0.07, 3.6), (a * 1.0, b * 1.0, 1.5), ROPE, rot=(-b * 32, a * 32, 0), bevel=0.0), p)
    f = piv("pc_roket", body, (0, 0, 0.1), 0.001)
    put(k.cyl(0.05, 2.6, (0, 0, -1.3), "#ff7a1f", r2=0.7, emit=8.0, bevel=0.0), f)
    put(k.cyl(0.05, 1.7, (0, 0, -0.85), "#fff0a0", r2=0.42, emit=14.0, bevel=0.0), f)
