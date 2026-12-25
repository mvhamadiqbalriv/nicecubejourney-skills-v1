"""Buto Ijo, the green giant ("buto", 7.2 studs: use size 2 for 14), and the bakery cashier Timun Mas ("kasir", 5.6 studs).
Same pivots and rig as render/ngepet.py (ng_*). Face +y at yaw 0, feet at z = 0. What the pivots with scale 0 or 1 show here:
    buto : ng_hp queue number in the right hand, ng_sendal salt bread in the right hand, ng_buku the duck ring at the waist
    kasir: ng_hp tray with the last salt bread, ng_sendal cucumber drink, ng_buku salt jar (all right hand)
"""
import kunti

G, G2, G3 = "#6cc04a", "#58a83a", "#3f8530"
HAIR = "#1d1a22"


def _eyes(k, piv, put, hd, x0, y, z, r, brow, lid, iris, lashes=False):
    for sx, nm in ((-1, "L"), (1, "R")):
        x = sx * x0
        put(k.sphere(r, (x, y, z), "#ffffff", scale=(1, 0.5, 1.1), rough=0.25), hd)
        p = piv("ng_pup" + nm, hd, (x, y - 0.4, z))
        put(k.sphere(r * 0.55, (0, 0.4 + r * 0.32, 0), iris, scale=(1, 0.45, 1.1), rough=0.2), p)
        put(k.sphere(r * 0.38, (0, 0.4 + r * 0.42, 0), "#14100f", scale=(1, 0.45, 1.1), rough=0.2), p)
        put(k.sphere(r * 0.14, (0.05, 0.4 + r * 0.6, 0.1), "#ffffff", rough=0.2, emit=0.5), p)
        b = piv("ng_brow" + nm, hd, (x, y + r * 0.5, z + r * 1.6))
        put(k.box((r * 1.9, 0.24, 0.13 if lashes else 0.28), (0, 0, 0), brow, bevel=0.05), b)
        if lashes:
            put(k.box((r * 0.7, 0.12, 0.09), (x + sx * r * 0.95, y + r * 0.3, z + r * 0.75), HAIR, rot=(0, sx * 24, 0), bevel=0.02), hd)
        ld = piv("ng_lid" + nm, hd, (x, y + 0.03, z + r * 1.12), 0.001)
        put(k.box((r * 2.1, r * 1.12, r * 2.25), (0, 0, -r * 1.12), lid, bevel=0.08), ld)
        tr = piv("ng_tear" + nm, hd, (x * 1.12, y + r * 0.6, z - r * 0.8), 0.001)
        put(k.box((0.2, 0.1, 0.72), (0, 0, -0.35), "#6fc4ff", emit=0.6, rough=0.2, bevel=0.04), tr)
        put(k.sphere(0.17, (0, 0.02, -0.74), "#b4e0ff", scale=(1, 0.7, 1.2), emit=0.6, rough=0.2), tr)


def buto(k):
    piv, put = kunti._tools(k)
    for sx, nm in ((-1, "L"), (1, "R")):
        g = piv("ng_leg" + nm, k.root, (sx * 0.85, 0, 1.7))
        put(k.box((1.15, 1.2, 1.6), (0, 0, -0.75), G, bevel=0.25), g)
        put(k.box((1.3, 1.75, 0.5), (0, 0.25, -1.45), G2, bevel=0.18), g)
        for i in range(4):
            put(k.box((0.27, 0.36, 0.32), ((i - 1.5) * 0.31, 1.15, -1.54), G, bevel=0.1), g)
            put(k.box((0.2, 0.08, 0.16), ((i - 1.5) * 0.31, 1.33, -1.48), "#e8e2b8", bevel=0.02), g)
        put(k.torus(0.72, 0.13, (0, 0, -1.0), "#e0b03a", rough=0.3), g)
    body = piv("ng_body", k.root, (0, 0, 1.6))
    put(k.box((3.3, 2.3, 2.6), (0, 0, 1.35), G, bevel=0.6), body)
    put(k.sphere(1.3, (0, 0.55, 1.05), "#8ad668", scale=(1.05, 0.75, 0.95)), body)
    put(k.sphere(0.12, (0, 1.53, 0.95), G3), body)
    for i in range(8):                                                                   # black and white checked cloth
        for j in range(2):
            c = "#f6f4ee" if (i + j) % 2 else "#23212b"
            x = (i - 3.5) * 0.45
            for s in (-1, 1):
                put(k.box((0.45, 0.12, 0.45), (x, s * 1.24, 0.12 - j * 0.45), c, bevel=0.0, rough=0.85), body)
    for sx in (-1, 1):
        put(k.box((0.12, 2.45, 0.9), (sx * 1.8, 0, -0.1), "#23212b", bevel=0.0, rough=0.85), body)
    put(k.box((3.75, 2.62, 0.32), (0, 0, 0.45), "#d8333f", bevel=0.08), body)
    put(k.box((0.75, 0.16, 1.2), (0, 1.38, -0.2), "#d8333f", bevel=0.05), body)
    r = piv("ng_buku", body, (0, 0, 0.75), 0.001)                                        # duck ring
    put(k.torus(2.15, 0.55, (0, 0, 0), "#ffd93b", rough=0.35), r)
    put(k.sphere(0.72, (0, 2.6, 0.95), "#ffd93b", rough=0.35), r)
    put(k.box((0.55, 0.5, 0.22), (0, 3.3, 0.85), "#ff8a2b", bevel=0.08), r)
    for s in (-1, 1):
        put(k.sphere(0.12, (s * 0.32, 3.18, 1.2), "#14100f"), r)
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("ng_arm" + nm, body, (sx * 1.95, 0, 2.2))
        put(k.box((1.05, 1.1, 1.5), (0, 0, -0.5), G, bevel=0.28), a)
        e = piv("ng_el" + nm, a, (0, 0, -1.15))
        put(k.box((0.98, 1.02, 1.3), (0, 0, -0.45), G, bevel=0.24), e)
        put(k.torus(0.62, 0.13, (0, 0, -0.75), "#e0b03a", rough=0.3), e)
        put(k.box((1.05, 1.05, 0.7), (0, 0, -1.2), G2, bevel=0.22), e)
        if nm == "R":
            h = piv("ng_hp", e, (0, 0.35, -1.75), 0.001)
            put(k.box((0.62, 0.8, 0.05), (0, 0.3, 0), "#ffffff", bevel=0.02), h)
            put(k.box((0.46, 0.1, 0.03), (0, 0.55, -0.04), "#ff5d73", bevel=0.0), h)
            for q in (-0.12, 0.12):
                put(k.box((0.12, 0.34, 0.03), (q, 0.22, -0.04), "#23212b", bevel=0.0), h)
            s = piv("ng_sendal", e, (0, 0.2, -1.7), 0.001)
            _roti(k, put, s, 0.3)
    hd = piv("ng_head", body, (0, 0.25, 2.5))
    put(k.box((2.5, 2.1, 2.1), (0, 0, 1.0), G, bevel=0.5), hd)
    put(k.box((2.2, 0.75, 0.75), (0, 0.8, 0.3), G, bevel=0.28), hd)                       # jaw
    for i, (x, y, z, w) in enumerate(((-1.0, -0.1, 2.0, 1.0), (0.0, 0.0, 2.35, 1.2), (1.0, -0.1, 2.0, 1.0), (-1.3, -0.5, 1.3, 0.8), (1.3, -0.5, 1.3, 0.8), (0, -0.9, 1.5, 2.4), (0, -1.05, 0.6, 2.2), (-0.5, 0.75, 2.12, 0.6), (0.5, 0.72, 2.12, 0.6))):
        put(k.box((w, 0.9, 0.9), (x, y, z), HAIR, rot=(0, (i % 3 - 1) * 18, 0), bevel=0.25, rough=0.95), hd)
    for sx in (-1, 1):
        put(k.box((0.75, 0.3, 0.7), (sx * 1.5, 0.1, 1.05), G2, rot=(0, sx * -28, 0), bevel=0.14), hd)
        put(k.torus(0.22, 0.07, (sx * 1.6, 0.2, 0.55), "#e0b03a", rot=(90, 0, 0), rough=0.3), hd)
        put(k.box((0.26, 0.26, 0.62), (sx * 0.78, 1.18, 0.62), "#fff6d8", rot=(0, sx * 8, 0), bevel=0.1), hd)   # tusks up
        put(k.sphere(0.17, (sx * 0.92, 1.0, 0.86), "#ff9d8a", scale=(1.3, 0.4, 0.8)), hd)
    put(k.box((0.95, 0.7, 0.62), (0, 1.15, 0.95), G2, bevel=0.26), hd)
    for s in (-1, 1):
        put(k.sphere(0.11, (s * 0.24, 1.5, 0.84), G3, scale=(1.1, 0.4, 0.8)), hd)
    _eyes(k, piv, put, hd, 0.6, 1.02, 1.55, 0.44, HAIR, G2, "#b5651d")
    m = piv("ng_mouth", hd, (0, 1.16, 0.5))
    put(k.box((1.15, 0.14, 0.55), (0, 0, -0.26), "#4a1220", bevel=0.06), m)
    put(k.box((0.7, 0.08, 0.2), (0, 0.06, -0.42), "#f47c93", bevel=0.03), m)


def _roti(k, put, p, salt=1.0, s=1.0, z=0.0):
    """Salt bread: a rolled golden bun with crystals on top (+z)."""
    for i, (x, w) in enumerate(((0, 0.62), (-0.36, 0.52), (0.36, 0.52), (-0.68, 0.38), (0.68, 0.38))):
        put(k.sphere(w * s, (x * s, 0, z + 0.32 * s), ("#e79a3c", "#d98a2e", "#d98a2e", "#c87723", "#c87723")[i], scale=(0.9, 0.85, 0.68), rough=0.35), p)
    if salt:
        for i in range(9):
            x, y = ((i * 37) % 11 - 5) * 0.12, ((i * 53) % 7 - 3) * 0.09
            put(k.box((0.09 * s,) * 3, (x * s, y * s, z + (0.72 - 0.25 * abs(x)) * s), "#ffffff", rot=(20 * i, 31 * i, 0), emit=0.7, bevel=0.0), p)


def kasir(k):
    piv, put = kunti._tools(k)
    SK, SK2, GR, GO = "#f0c190", "#dda873", "#3f9e4d", "#ffcf3f"
    for sx, nm in ((-1, "L"), (1, "R")):
        g = piv("ng_leg" + nm, k.root, (sx * 0.42, 0, 1.6))
        put(k.box((0.72, 0.8, 1.6), (0, 0, -0.8), "#6b4a2c", bevel=0.1), g)
    body = piv("ng_body", k.root, (0, 0, 1.6))
    put(k.box((1.75, 1.0, 1.95), (0, 0, 0.95), GO, bevel=0.2), body)
    put(k.box((1.45, 0.14, 1.75), (0, 0.52, 0.72), GR, bevel=0.06), body)                  # apron
    put(k.box((1.95, 1.2, 0.5), (0, 0, -0.05), GR, bevel=0.1), body)
    for s in (-1, 1):
        put(k.box((0.18, 0.12, 0.7), (s * 0.5, 0.52, 1.7), GR, bevel=0.03), body)
    put(k.box((1.02, 0.08, 0.42), (0.02, 0.63, 1.18), "#ffffff", bevel=0.03), body)        # name tag; the words are the prop "papan_nama"
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("ng_arm" + nm, body, (sx * 1.15, 0, 1.7))
        put(k.box((0.58, 0.66, 0.95), (0, 0, -0.32), GO, bevel=0.14), a)
        e = piv("ng_el" + nm, a, (0, 0, -0.8))
        put(k.box((0.5, 0.56, 0.9), (0, 0, -0.35), SK, bevel=0.13), e)
        if nm == "R":
            t = piv("ng_hp", e, (0, 0.1, -0.95), 0.001)                                    # tray, level when the forearm points ahead
            put(k.box((2.0, 0.12, 1.4), (0, 0.1, -0.4), "#c9d3e0", rough=0.3, bevel=0.04), t)
            c = piv("ng_isi", t, (0, 0.16, -0.4))
            c.rotation_euler = (-1.5708, 0, 0)
            _roti(k, put, c, 1.0, 1.1)
            d = piv("ng_sendal", e, (0, 0.25, -1.0), 0.001)
            put(k.cyl(0.42, 1.25, (0, 0.35, -0.1), "#8fe07a", rot=(90, 0, 0), rough=0.15, emit=0.25), d)
            put(k.cyl(0.05, 1.7, (0.12, 0.75, -0.1), "#ff5d73", rot=(90, 0, 0)), d)
            put(k.cyl(0.36, 0.1, (-0.34, 0.95, -0.1), "#4caf50", rot=(0, 90, 0)), d)
            put(k.cyl(0.28, 0.12, (-0.34, 0.95, -0.1), "#d8f5c0", rot=(0, 90, 0)), d)
            j = piv("ng_buku", e, (0, 0.25, -1.0), 0.001)
            put(k.cyl(0.55, 1.2, (0, 0.35, -0.1), "#ffffff", rot=(90, 0, 0), rough=0.6, emit=0.35), j)
            put(k.cyl(0.6, 0.25, (0, 1.05, -0.1), "#d8333f", rot=(90, 0, 0)), j)
            put(k.box((0.8, 0.55, 0.06), (0, 0.35, -0.67), "#3aa0ff", bevel=0.02), j)
    hd = piv("ng_head", body, (0, 0, 2.05))
    put(k.box((1.75, 1.55, 1.65), (0, 0, 0.85), SK, bevel=0.42), hd)
    put(k.box((1.95, 1.2, 1.5), (0, -0.4, 1.1), HAIR, bevel=0.4, rough=0.7), hd)
    put(k.box((1.85, 0.6, 0.5), (0, 0.55, 1.65), HAIR, bevel=0.2, rough=0.7), hd)
    put(k.sphere(0.6, (0, -0.55, 2.15), HAIR, rough=0.7), hd)
    for i in range(3):
        put(k.box((0.14, 0.14, 0.75), ((i - 1) * 0.32, -0.2, 2.5), GO, rot=(-10, (i - 1) * 22, 0), bevel=0.03, rough=0.25), hd)
    for s in (-1, 1):
        put(k.box((0.24, 0.5, 1.0), (s * 0.93, 0.35, 0.95), HAIR, bevel=0.1, rough=0.7), hd)
        put(k.sphere(0.12, (s * 0.95, 0.62, 0.42), GO, rough=0.25), hd)
        put(k.sphere(0.17, (s * 0.58, 0.72, 0.48), "#ff9d8a", scale=(1.2, 0.4, 0.8)), hd)
    _eyes(k, piv, put, hd, 0.4, 0.74, 0.9, 0.27, HAIR, SK2, "#5a351c", lashes=True)
    m = piv("ng_mouth", hd, (0, 0.78, 0.4))
    put(k.box((0.62, 0.1, 0.36), (0, 0, -0.17), "#8a1f35", bevel=0.05), m)
    put(k.box((0.5, 0.06, 0.1), (0, 0.04, -0.06), "#ffffff", bevel=0.02), m)
