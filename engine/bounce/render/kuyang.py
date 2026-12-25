"""Kuyang the cheerful flying head ("kuyang", 2.2 studs, origin at the neck, float her with z) and her lazy body in pyjamas
("badan", 3.55 studs up to the neck). Pivots ng_* as in render/ngepet.py, and:
    kuyang: ng_ekor1..3 her long knitted scarf (a cheerful one, nothing scary), ng_pony ponytail, ng_hp dumbbell at the tip of the ponytail
    badan : ng_toeL/R toes, ng_hp bag of crisps (left hand), ng_buku one banknote (right hand), ng_sendal thumbs up (right hand)
"""
import kunti
from butoijo import _eyes

SK, SK2, HAIR = "#f3c49a", "#e0a878", "#2b1d2e"
STRIPES = ("#ff6fae", "#ffd93b", "#4fc3f7", "#7ed957", "#ff9a3c", "#b388ff")
PJ, PJ2 = "#b9a3ff", "#8f78e0"


def kuyang(k):
    piv, put = kunti._tools(k)
    body = piv("ng_body", k.root, (0, 0, 0))
    hd = piv("ng_head", body, (0, 0, 0))
    put(k.box((2.1, 1.85, 2.0), (0, 0, 1.15), SK, bevel=0.45), hd)
    put(k.box((2.3, 1.5, 1.7), (0, -0.4, 1.45), HAIR, bevel=0.42, rough=0.7), hd)
    put(k.box((2.2, 0.6, 0.42), (0, 0.55, 2.12), HAIR, bevel=0.18, rough=0.7), hd)
    put(k.box((1.95, 1.6, 0.6), (0, -0.05, 2.25), HAIR, bevel=0.25, rough=0.7), hd)
    put(k.box((2.36, 2.0, 0.28), (0, 0.0, 1.93), "#c6ff3d", bevel=0.09, rough=0.8), hd)          # sweatband
    for s in (-1, 1):
        put(k.box((0.24, 0.42, 1.15), (s * 1.08, 0.5, 1.05), HAIR, bevel=0.1, rough=0.7), hd)
        put(k.torus(0.17, 0.05, (s * 1.12, 0.72, 0.42), "#ffd93b", rot=(0, 90, 0), rough=0.3), hd)
        put(k.sphere(0.2, (s * 0.76, 0.86, 0.62), "#ff8fa8", scale=(1.2, 0.4, 0.8)), hd)
    put(k.sphere(0.13, (0, 0.98, 0.82), SK2), hd)
    _eyes(k, piv, put, hd, 0.5, 0.9, 1.15, 0.33, HAIR, SK2, "#7a3fa0", lashes=True)
    m = piv("ng_mouth", hd, (0, 0.93, 0.52))
    put(k.box((0.8, 0.12, 0.42), (0, 0, -0.19), "#8a1f35", bevel=0.05), m)
    put(k.box((0.66, 0.08, 0.12), (0, 0.04, -0.07), "#ffffff", bevel=0.02), m)
    for s in (-1, 1):
        put(k.box((0.1, 0.08, 0.2), (s * 0.24, 0.05, -0.14), "#ffffff", bevel=0.03), m)
    p = piv("ng_pony", hd, (0, -0.45, 2.15))
    put(k.torus(0.26, 0.11, (0, 0, 0.12), "#ff6fae"), p)
    for i, (w, z) in enumerate(((0.62, 0.5), (0.78, 1.05), (0.62, 1.6), (0.36, 2.02))):
        put(k.box((w, w, 0.72), (0, 0, z), HAIR, rot=(0, 0, 18 * i), bevel=0.18, rough=0.7), p)
    h = piv("ng_hp", p, (0, 0, 2.15), 0.001)
    put(k.cyl(0.11, 1.7, (0, 0, 0), "#c9d3e0", rot=(90, 0, 0), rough=0.25), h)
    for s in (-1, 1):
        put(k.cyl(0.52, 0.42, (0, s * 0.85, 0), "#33343f", rot=(90, 0, 0), rough=0.4), h)
        put(k.cyl(0.36, 0.3, (0, s * 1.15, 0), "#ff5d73", rot=(90, 0, 0), rough=0.4), h)
    put(k.torus(0.78, 0.27, (0, 0, -0.02), STRIPES[0], rough=0.95), body)                         # the scarf
    put(k.cyl(0.74, 0.3, (0, 0, 0.0), STRIPES[1], rough=0.95), body)
    par = body
    for j in range(3):
        e = piv("ng_ekor%d" % (j + 1), par, (0, -0.72, -0.05) if j == 0 else (0, 0, -1.0))
        for q in range(2):
            put(k.box((0.95 - 0.06 * j, 0.24, 0.54), (0, 0, -0.27 - 0.5 * q), STRIPES[(2 * j + q) % 6], bevel=0.07, rough=0.95), e)
        if j == 2:
            for q in range(4):
                put(k.box((0.12, 0.12, 0.35), (-0.3 + 0.2 * q, 0, -1.12), "#ffffff", bevel=0.03, rough=0.95), e)
        par = e


def badan(k):
    piv, put = kunti._tools(k)
    for sx, nm in ((-1, "L"), (1, "R")):
        g = piv("ng_leg" + nm, k.root, (sx * 0.45, 0, 1.65))
        put(k.box((0.8, 0.86, 1.35), (0, 0, -0.6), PJ, bevel=0.14), g)
        put(k.box((0.9, 0.96, 0.18), (0, 0, -1.2), PJ2, bevel=0.05), g)
        for i in range(3):
            put(k.sphere(0.09, (-0.2 + 0.2 * i, 0.44, -0.35 - 0.32 * (i % 2)), "#ffffff", scale=(1, 0.3, 1)), g)
        put(k.box((0.62, 0.95, 0.34), (0, 0.12, -1.47), SK, bevel=0.1), g)
        t = piv("ng_toe" + nm, g, (0, 0.5, -1.5))
        for i in range(4):
            put(k.box((0.15, 0.34, 0.24), ((i - 1.5) * 0.17, 0.17, 0), SK, bevel=0.06), t)
            put(k.box((0.1, 0.06, 0.12), ((i - 1.5) * 0.17, 0.33, 0.05), "#ff6fae", bevel=0.02), t)
    body = piv("ng_body", k.root, (0, 0, 1.6))
    put(k.box((1.9, 1.1, 1.95), (0, 0, 0.95), PJ, bevel=0.22), body)
    put(k.box((1.98, 1.18, 0.18), (0, 0, 0.12), PJ2, bevel=0.05), body)
    for i in range(3):
        put(k.sphere(0.1, (0, 0.56, 0.45 + 0.45 * i), "#ffd93b", scale=(1, 0.5, 1)), body)
    for i, (x, z) in enumerate(((-0.6, 0.5), (-0.45, 1.1), (-0.65, 1.6), (0.6, 0.45), (0.45, 1.0), (0.65, 1.55))):
        put(k.sphere(0.11, (x, 0.55, z), "#ffffff", scale=(1, 0.3, 1)), body)
        put(k.sphere(0.11, (x, -0.55, z), "#ffffff", scale=(1, 0.3, 1)), body)
    put(k.torus(0.62, 0.27, (0, 0, 1.98), "#ffffff", rough=0.95), body)                          # a towel where the head was
    put(k.cyl(0.62, 0.32, (0, 0, 2.02), "#f1f4fa", rough=0.95), body)
    put(k.box((0.5, 0.16, 0.95), (0.5, 0.6, 1.55), "#ffffff", rot=(0, 6, 0), bevel=0.06, rough=0.95), body)
    put(k.box((0.52, 0.17, 0.12), (0.46, 0.61, 1.22), "#4fc3f7", rot=(0, 6, 0), bevel=0.02), body)
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("ng_arm" + nm, body, (sx * 1.22, 0, 1.7))
        put(k.box((0.64, 0.72, 0.98), (0, 0, -0.33), PJ, bevel=0.15), a)
        e = piv("ng_el" + nm, a, (0, 0, -0.8))
        put(k.box((0.6, 0.66, 0.55), (0, 0, -0.16), PJ, bevel=0.13), e)
        put(k.box((0.66, 0.72, 0.14), (0, 0, -0.42), PJ2, bevel=0.04), e)
        put(k.box((0.5, 0.56, 0.5), (0, 0, -0.68), SK, bevel=0.14), e)
        if nm == "L":
            c = piv("ng_hp", e, (0, 0.3, -1.0), 0.001)
            put(k.box((1.05, 1.35, 0.5), (0, 0.3, 0), "#ff8a2b", bevel=0.14), c)
            put(k.box((0.8, 0.5, 0.52), (0, 0.3, 0), "#ffd93b", bevel=0.05), c)
            put(k.box((1.1, 0.14, 0.4), (0, 0.98, 0), "#ffffff", bevel=0.03), c)
        else:
            u = piv("ng_buku", e, (0, 0.2, -0.95), 0.001)
            put(k.box((0.75, 1.5, 0.07), (0, 0.45, 0), "#ff6b6b", bevel=0.02), u)
            put(k.box((0.55, 1.25, 0.09), (0, 0.45, 0), "#ffb0a8", bevel=0.02), u)
            put(k.cyl(0.2, 0.11, (0, 0.45, 0), "#ff6b6b"), u)
            j = piv("ng_sendal", e, (0, 0.0, -0.75), 0.001)
            # a short fat thumb over four curled fingers: one long thin finger reads as a rude gesture
            put(k.box((0.74, 0.8, 0.5), (0, 0, 0.02), SK, bevel=0.14), j)
            for i in range(4):
                put(k.box((0.8, 0.17, 0.26), (0, -0.3 + 0.2 * i, -0.26), SK, bevel=0.07), j)
            put(k.box((0.4, 0.55, 0.42), (0.14, 0.58, 0.0), SK, rot=(0, 0, -14), bevel=0.15), j)
