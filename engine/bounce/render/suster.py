"""Suster Ngesot ("suster"): a very tired, very sweet night nurse who gets around on her tummy. Origin = her hips on the floor, faces +y.
Pivots ng_* as in render/ngepet.py. Her body stands up from the hips (lean forward to crawl); ng_rok is the skirt with the legs: they trail
behind her (-y) at 0, and rz 180 brings them forward for sitting in a chair. ng_hp = ID card in her right hand. ng_rmb hair (rx).
"""
import kunti
from butoijo import _eyes

SK, SK2, HAIR = "#ffe0cc", "#e9b9a4", "#2a1b3d"
W, W2, TEAL, TEAL2, RED, PINK, GOLD = "#fffaf2", "#e6dff2", "#19b5a5", "#0f8d86", "#f0364a", "#ff7fb0", "#ffcf33"


def _cross(k, put, par, x, y, z, s, c=RED):
    put(k.box((0.9 * s, 0.1, 0.3 * s), (x, y, z), c, bevel=0.03), par)
    put(k.box((0.3 * s, 0.1, 0.9 * s), (x, y, z), c, bevel=0.03), par)


def suster(k):
    piv, put = kunti._tools(k)
    sk = piv("ng_rok", k.root, (0, 0, 0.62))
    for i, (w, h, y) in enumerate(((1.75, 1.15, -0.25), (1.95, 1.1, -1.05), (2.15, 1.02, -1.8))):
        put(k.box((w, 0.95, h), (0, y, 0), W if i % 2 == 0 else W2, bevel=0.17), sk)
    for x in (-0.8, -0.4, 0.0, 0.4, 0.8):
        put(k.box((0.1, 2.2, 0.1), (x, -1.1, 0.53), W2, bevel=0.03), sk)
    put(k.box((2.26, 0.26, 1.12), (0, -2.22, 0), TEAL, bevel=0.07), sk)
    for i in range(6):                                                                  # little crosses along the hem
        put(k.box((0.2, 0.2, 0.07), (-0.85 + 0.34 * i, -2.22, 0.56), GOLD if i % 2 else "#ffffff", bevel=0.02), sk)
    put(k.box((0.75, 0.6, 0.12), (0.62, -1.15, 0.54), PINK, rot=(0, 0, 12), bevel=0.04), sk)       # a mended patch
    for q in range(3):
        put(k.box((0.06, 0.2, 0.05), (0.42 + 0.2 * q, -0.84, 0.61), "#ffffff", bevel=0.0), sk)
    for sx, nm in ((-1, "L"), (1, "R")):
        g = piv("ng_leg" + nm, sk, (sx * 0.52, -2.2, -0.12))
        for i in range(5):                                                              # striped socks
            put(k.box((0.62, 0.36, 0.6), (0, -0.2 - 0.33 * i, 0), PINK if i % 2 == 0 else "#ffffff", bevel=0.09), g)
        if nm == "R":                                                                   # one bunny slipper, the other is long gone
            put(k.box((0.86, 0.72, 0.98), (0, -2.0, -0.08), "#ffffff", bevel=0.24), g)
            for s in (-1, 1):
                put(k.box((0.2, 0.22, 0.7), (s * 0.2, -2.05, 0.66), "#ffffff", rot=(0, s * 14, 0), bevel=0.07), g)
                put(k.box((0.1, 0.24, 0.45), (s * 0.2, -2.07, 0.66), PINK, rot=(0, s * 14, 0), bevel=0.03), g)
                put(k.sphere(0.07, (s * 0.2, -2.37, 0.12), "#17141f"), g)
            put(k.sphere(0.09, (0, -2.39, -0.06), PINK), g)
        else:
            put(k.box((0.6, 0.62, 0.62), (0, -1.95, 0), PINK, bevel=0.16), g)
            put(k.box((0.3, 0.08, 0.3), (0.05, -2.24, 0.05), SK, bevel=0.03), g)                   # a hole in the toe
    body = piv("ng_body", k.root, (0, 0, 0.6))
    put(k.box((1.8, 1.25, 1.0), (0, 0, 0.3), W, bevel=0.2), body)
    put(k.box((1.66, 1.15, 1.5), (0, 0, 1.25), W, bevel=0.22), body)
    put(k.box((1.86, 1.32, 0.3), (0, 0, 0.72), TEAL, bevel=0.07), body)
    put(k.box((0.5, 0.12, 0.42), (0, 0.66, 0.72), GOLD, bevel=0.05), body)
    for i in range(4):
        put(k.sphere(0.075, (0, 0.6, 0.98 + 0.27 * i), TEAL2, scale=(1, 0.6, 1)), body)
    for s in (-1, 1):
        put(k.box((0.62, 0.16, 0.34), (s * 0.34, 0.58, 1.86), TEAL, rot=(0, s * 24, 0), bevel=0.05), body)     # collar
        put(k.box((0.58, 0.1, 0.5), (s * 0.45, 0.6, 1.02), W2, bevel=0.04), body)                              # pockets
        put(k.box((0.6, 0.12, 0.1), (s * 0.45, 0.61, 1.26), TEAL, bevel=0.02), body)
    _cross(k, put, body, -0.48, 0.64, 1.58, 0.42)
    put(k.box((0.52, 0.09, 0.26), (0.48, 0.62, 1.58), GOLD, bevel=0.03), body)
    put(k.box((0.36, 0.06, 0.06), (0.48, 0.67, 1.6), "#2a2b38", bevel=0.0), body)
    for x, c in ((0.32, "#3f8cff"), (0.46, RED), (0.6, "#ffffff")):                              # pens and a thermometer
        put(k.cyl(0.045, 0.5, (x, 0.67, 1.3), c), body)
    put(k.torus(0.5, 0.06, (0, 0.1, 1.98), "#3a3d5c", rot=(14, 0, 0), rough=0.4), body)            # stethoscope
    put(k.cyl(0.05, 0.75, (-0.2, 0.66, 1.62), "#3a3d5c", rot=(0, 10, 0)), body)
    put(k.cyl(0.17, 0.1, (-0.13, 0.72, 1.22), "#d8e0ee", rot=(90, 0, 0), rough=0.25), body)
    hd = piv("ng_head", body, (0, 0.05, 1.98))
    put(k.box((2.1, 1.8, 1.95), (0, 0, 1.0), SK, bevel=0.45), hd)
    put(k.box((2.36, 1.55, 1.9), (0, -0.36, 1.3), HAIR, bevel=0.42, rough=0.55), hd)
    put(k.box((2.2, 1.7, 0.5), (0, -0.08, 2.05), HAIR, bevel=0.22, rough=0.55), hd)
    for x, z, r, w in ((-0.78, 1.72, 20, 0.62), (-0.3, 1.82, 8, 0.56), (0.24, 1.84, -10, 0.6), (0.8, 1.7, -26, 0.66)):     # fringe
        put(k.box((w, 0.32, 0.62), (x, 0.84, z), HAIR, rot=(0, r, 0), bevel=0.12, rough=0.55), hd)
    hr = piv("ng_rmb", hd, (0, -0.75, 1.9))
    for i, (x, l) in enumerate(((-0.95, 2.6), (-0.5, 3.1), (0.0, 3.3), (0.5, 3.0), (0.95, 2.5))):
        put(k.box((0.56, 0.42, l), (x, -0.22, -l / 2), HAIR if i % 2 == 0 else "#3d2858", bevel=0.13, rough=0.5), hr)
        put(k.box((0.34, 0.34, 0.5), (x, -0.22, -l - 0.12), "#4d3470", rot=(0, 45, 0), bevel=0.08, rough=0.5), hr)
    for s in (-1, 1):
        put(k.box((0.36, 0.55, 1.95 + 0.2 * s), (s * 1.1, 0.42, 0.85), HAIR, rot=(0, -s * 4, 0), bevel=0.12, rough=0.55), hd)
        put(k.sphere(0.4, (s * 0.5, 0.79, 0.96), "#b79ad6", scale=(1.12, 0.36, 1.14), rough=0.8), hd)              # tired rings
        put(k.sphere(0.2, (s * 0.8, 0.86, 0.56), "#ff8fa8", scale=(1.25, 0.4, 0.75)), hd)
        put(k.sphere(0.1, (s * 1.16, 0.62, 0.24), GOLD, rough=0.25), hd)
    cap = piv("ng_topi", hd, (0, 0.18, 2.3))                                                              # the cap
    put(k.box((1.55, 0.9, 0.62), (0, 0, 0.18), W, rot=(-8, 0, 0), bevel=0.14), cap)
    put(k.box((1.95, 0.3, 0.72), (0, 0.42, 0.2), W, rot=(-8, 0, 0), bevel=0.1), cap)
    put(k.box((1.98, 0.32, 0.13), (0, 0.46, -0.05), TEAL, rot=(-8, 0, 0), bevel=0.03), cap)
    _cross(k, put, cap, 0, 0.6, 0.28, 0.48)
    put(k.box((0.46, 0.2, 0.2), (0.86, 0.94 - 0.18, -0.42), PINK, rot=(0, -26, 0), bevel=0.05), cap)
    _eyes(k, piv, put, hd, 0.5, 0.86, 1.0, 0.37, HAIR, "#cdb0e2", "#19967f", lashes=True)
    put(k.sphere(0.11, (0, 0.95, 0.66), SK2), hd)
    m = piv("ng_mouth", hd, (0, 0.89, 0.44))
    put(k.box((0.78, 0.14, 0.46), (0, 0, -0.2), "#8a1f35", bevel=0.05), m)
    put(k.box((0.6, 0.1, 0.13), (0, 0.04, -0.06), "#ffffff", bevel=0.02), m)
    put(k.box((0.4, 0.1, 0.12), (0, 0.04, -0.34), "#ff6f86", bevel=0.04), m)
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("ng_arm" + nm, body, (sx * 1.1, 0, 1.62))
        put(k.box((0.68, 0.74, 0.85), (0, 0, -0.2), W, bevel=0.18), a)
        put(k.box((0.74, 0.8, 0.18), (0, 0, -0.6), TEAL, bevel=0.05), a)
        put(k.box((0.46, 0.5, 0.42), (0, 0, -0.74), SK, bevel=0.12), a)
        e = piv("ng_el" + nm, a, (0, 0, -0.92))
        put(k.box((0.45, 0.49, 0.85), (0, 0, -0.3), SK, bevel=0.12), e)
        put(k.box((0.54, 0.58, 0.42), (0, 0, -0.82), SK, bevel=0.14), e)
        for q in range(4):
            put(k.box((0.12, 0.2, 0.3), (-0.2 + 0.135 * q, 0.1, -1.1), SK, bevel=0.05), e)
            put(k.box((0.09, 0.08, 0.1), (-0.2 + 0.135 * q, 0.2, -1.21), RED, bevel=0.02), e)
        if nm == "L":                                                                    # watch and a plaster on the elbow
            put(k.box((0.52, 0.56, 0.14), (0, 0, -0.55), "#3f8cff", bevel=0.04), e)
            put(k.cyl(0.16, 0.08, (0, 0.3, -0.55), GOLD, rot=(90, 0, 0)), e)
        else:
            put(k.box((0.5, 0.54, 0.2), (0, 0, -0.18), "#f2b27a", bevel=0.04), e)
            c = piv("ng_hp", e, (0, 0.3, -1.05), 0.001)
            put(k.box((1.0, 0.09, 1.35), (0, 0, 0), "#ffffff", bevel=0.05), c)
            put(k.box((1.0, 0.1, 0.3), (0, 0.01, 0.52), TEAL, bevel=0.03), c)
            put(k.box((0.5, 0.1, 0.5), (0, 0.02, 0.05), PINK, bevel=0.04), c)
