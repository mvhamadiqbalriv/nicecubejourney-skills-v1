"""The ondel-ondel: a giant blocky Betawi festival puppet with a face that can act. Creature style "ondel".

Faces +y at yaw 0, feet at z = 0. About 12.5 studs to the top of the crown at scale 1, 16 with the flower sticks
(a character is a little over 5). Moving parts hang on named empties, keyed from the scene's "piv" table:

    oo_body (rx lean, ry sway)  >  oo_head (rx nod: + = up, ry tilt, rz turn)  >  oo_jaw (rx negative = open)
    oo_armL / oo_armR           rx = swing forward, ry = out sideways
    oo_browL / oo_browR         ry: inner end down = angry, up = sad
    oo_pupL / oo_pupR           rz = look sideways, rx = look up / down; x and z scale = size
    oo_lidL / oo_lidR           z scale 0 = open, 1 = closed
    oo_tearL / oo_tearR         z scale = length of the tear stream
    oo_crown                    ry / rx: the flower sticks swish behind the head's movement
    oo_footL / oo_footR         rx: shuffling feet under the skirt
L is the -x side.
"""
import math

import bpy

RED, DRED, BLACK, GOLD = "#e23b2e", "#a81f1c", "#17171c", "#ffc928"
SHIRT, SASH, GREEN, WHITE = "#2456c9", "#ff9f1c", "#1f9d62", "#ffffff"
STICKS = ("#ff4d6d", "#ffd23f", "#3ddc84", "#4cc9f0", "#ff8fab", "#ffffff")


def build(k):
    def piv(name, parent, loc, scale=None):
        e = bpy.data.objects.new(name, None)
        bpy.context.scene.collection.objects.link(e)
        e.parent = parent
        e.location = loc
        if scale:
            e.scale = (scale,) * 3
        return e

    def put(ob, parent):
        loc = ob.location.copy()
        ob.parent = parent
        ob.location = loc
        return ob

    # ------------------------------------------------------------ feet
    for sx, nm in ((-1, "L"), (1, "R")):
        f = piv("oo_foot" + nm, k.root, (sx * 0.95, 0.1, 1.1))
        put(k.box((0.95, 0.95, 1.0), (0, 0, -0.4), "#8a5a3a", bevel=0.08), f)
        put(k.box((1.15, 1.7, 0.35), (0, 0.3, -0.92), BLACK, bevel=0.08), f)
    # ------------------------------------------------------------ body: batik skirt, blue shirt, sash
    body = piv("oo_body", k.root, (0, 0, 0.9))
    put(k.box((4.7, 3.5, 3.5), (0, 0, 1.75), GREEN, bevel=0.18), body)
    for z, c in ((0.35, GOLD), (0.75, DRED), (3.2, GOLD)):
        put(k.box((4.82, 3.62, 0.24), (0, 0, z), c, bevel=0.04), body)
    for i in range(4):                                                              # batik diamonds
        for j in range(2):
            x, z = -1.65 + i * 1.1, 1.45 + j * 0.95
            for sy in (-1, 1):
                put(k.box((0.5, 0.08, 0.5), (x, sy * 1.76, z), GOLD, rot=(0, 45, 0), bevel=0.02), body)
                put(k.box((0.24, 0.1, 0.24), (x, sy * 1.78, z), DRED, rot=(0, 45, 0), bevel=0.02), body)
    for j in range(2):
        for y in (-0.9, 0.0, 0.9):
            for sx in (-1, 1):
                put(k.box((0.08, 0.5, 0.5), (sx * 2.36, y, 1.45 + j * 0.95), GOLD, rot=(45, 0, 0), bevel=0.02), body)
    put(k.box((4.3, 3.1, 3.5), (0, 0, 5.1), SHIRT, bevel=0.2), body)
    put(k.box((4.45, 3.25, 0.45), (0, 0, 3.55), BLACK, bevel=0.06), body)              # belt
    put(k.box((0.9, 0.2, 0.75), (0, 1.66, 3.55), GOLD, bevel=0.06), body)
    for sy in (-1, 1):
        put(k.box((0.85, 0.12, 4.7), (0, sy * 1.6, 5.15), SASH, rot=(0, sy * 45, 0), bevel=0.03), body)
        put(k.box((0.2, 0.14, 4.7), (0, sy * 1.62, 5.15), DRED, rot=(0, sy * 45, 0), bevel=0.02), body)
    put(k.box((2.6, 2.4, 0.5), (0, 0, 7.0), GOLD, bevel=0.1), body)                     # collar
    # ------------------------------------------------------------ arms
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("oo_arm" + nm, body, (sx * 2.75, 0, 6.4))
        put(k.box((1.15, 1.3, 2.7), (0, 0, -1.1), SHIRT, bevel=0.14), a)
        put(k.box((1.25, 1.4, 0.3), (0, 0, -2.4), GOLD, bevel=0.05), a)
        put(k.box((1.0, 1.15, 1.1), (0, 0, -3.05), RED, bevel=0.14), a)
    # ------------------------------------------------------------ head
    hd = piv("oo_head", body, (0, 0, 7.2))
    put(k.box((3.7, 3.0, 3.5), (0, 0, 1.85), RED, bevel=0.25), hd)
    put(k.box((3.9, 2.4, 3.6), (0, -0.55, 2.0), BLACK, bevel=0.2), hd)                   # hair
    for sx in (-1, 1):
        put(k.box((0.35, 0.8, 1.0), (sx * 2.0, 0.55, 1.7), RED, bevel=0.1), hd)             # ears
        put(k.sphere(0.24, (sx * 2.05, 0.7, 0.98), GOLD, rough=0.3), hd)
        put(k.box((0.6, 0.12, 0.34), (sx * 1.3, 1.5, 1.2), "#ff7a66", bevel=0.05), hd)      # cheeks
    put(k.box((0.7, 0.55, 0.75), (0, 1.65, 1.62), DRED, bevel=0.15), hd)                   # nose
    for sx, nm in ((-1, "L"), (1, "R")):
        put(k.sphere(0.62, (sx * 0.85, 1.42, 2.35), WHITE, scale=(1, 0.5, 1.05), rough=0.25), hd)
        p = piv("oo_pup" + nm, hd, (sx * 0.85, 0.9, 2.32))
        put(k.sphere(0.28, (0, 0.82, 0), "#111111", scale=(1, 0.45, 1.1), rough=0.2), p)
        put(k.sphere(0.09, (0.09, 0.91, 0.12), WHITE, rough=0.2, emit=0.5), p)
        b = piv("oo_brow" + nm, hd, (sx * 0.88, 1.68, 3.12))
        put(k.box((1.35, 0.3, 0.32), (0, 0, 0), BLACK, bevel=0.08), b)
        ld = piv("oo_lid" + nm, hd, (sx * 0.85, 1.5, 3.02), 0.001)
        put(k.box((1.4, 0.8, 1.36), (0, 0.02, -0.68), DRED, bevel=0.1), ld)
        tr = piv("oo_tear" + nm, hd, (sx * 0.98, 1.72, 1.85), 0.001)
        put(k.box((0.3, 0.16, 1.7), (0, 0, -0.85), "#6fb4ff", emit=0.5, rough=0.2, bevel=0.08), tr)
        put(k.sphere(0.26, (0, 0.02, -1.75), "#a8d4ff", scale=(1, 0.7, 1.2), emit=0.5, rough=0.2), tr)
        put(k.box((1.05, 0.3, 0.36), (sx * 0.52, 1.72, 1.06), BLACK, rot=(0, sx * 14, 0), bevel=0.1), hd)      # moustache
        put(k.box((0.34, 0.26, 0.5), (sx * 1.08, 1.7, 1.12), BLACK, rot=(0, sx * -20, 0), bevel=0.08), hd)
    # mouth: dark cavity, upper teeth fixed on the head; the jaw drops out of the chin
    put(k.box((1.7, 0.12, 0.72), (0, 1.5, 0.5), "#3b0d12", bevel=0.02), hd)
    for i in range(5):
        put(k.box((0.28, 0.16, 0.24), (-0.62 + i * 0.31, 1.58, 0.76), WHITE, bevel=0.03), hd)
    jaw = piv("oo_jaw", hd, (0, 0.5, 0.55))
    put(k.box((2.0, 1.25, 0.55), (0, 0.62, -0.32), DRED, bevel=0.12), jaw)
    put(k.box((1.3, 0.8, 0.12), (0, 0.72, -0.02), "#f472b6", bevel=0.04), jaw)
    for i in range(4):
        put(k.box((0.27, 0.16, 0.2), (-0.47 + i * 0.31, 1.14, 0.02), WHITE, bevel=0.03), jaw)
    # ------------------------------------------------------------ crown and the "kembang kelapa" sticks
    put(k.box((3.95, 2.9, 0.55), (0, -0.05, 3.72), GOLD, bevel=0.08), hd)
    for i in range(5):
        put(k.box((0.55, 0.16, 0.55), (-1.5 + i * 0.75, 1.42, 4.1), GOLD if i % 2 else "#ff4d6d", rot=(0, 45, 0), bevel=0.04), hd)
    cr = piv("oo_crown", hd, (0, -0.4, 3.9))
    n = 13
    for row, (y, ln, tilt) in enumerate(((0.35, 3.0, -12), (-0.45, 3.5, 6))):
        for i in range(n):
            a = math.radians(-68 + 136 * i / (n - 1))
            c = STICKS[(i + row * 2) % len(STICKS)]
            L = ln * (1.0 if i % 2 else 0.86)
            x, z = math.sin(a), math.cos(a)
            put(k.box((0.09, 0.09, L), (x * L / 2, y, z * L / 2), "#f7f1dc", rot=(0, math.degrees(a), 0), bevel=0.0), cr)
            for q in (0.55, 0.78, 1.0):
                put(k.box((0.34, 0.3, 0.2), (x * L * q, y, z * L * q), c, rot=(0, math.degrees(a), 0), emit=0.25, bevel=0.05), cr)
