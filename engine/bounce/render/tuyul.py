"""Tuyul: a cheeky little bald ghost kid, creature style "tuyul". Faces +y at yaw 0, feet at z = 0, about 4.4 studs.

    ty_body (rx lean, ry sway) > ty_head (rx nod + = up, ry tilt, rz turn) > ty_mouth (z scale = open)
    ty_armL/R (rx = forward, ry = out), ty_legL/R (rx), ty_browL/R (ry), ty_pupL/R (rz sideways, rx up/down),
    ty_lidL/R and ty_tearL/R (z scale), in the right hand: ty_wallet, ty_button, ty_cash, ty_pouch (scale 0 or 1).
L is the -x side. In-hand things face forward when the arm points straight ahead (rx = 90).
"""
import bpy

SKIN, SHADE, DARK, CLOTH = "#a9dcc0", "#7fbfa0", "#23302c", "#f7f3e8"


def build(k):
    def piv(name, parent, loc, s=None):
        e = bpy.data.objects.new(name, None)
        bpy.context.scene.collection.objects.link(e)
        e.parent, e.location = parent, loc
        if s:
            e.scale = (s,) * 3
        return e

    def put(ob, parent):
        loc = ob.location.copy()
        ob.parent = parent
        ob.location = loc
        return ob

    for sx, nm in ((-1, "L"), (1, "R")):
        g = piv("ty_leg" + nm, k.root, (sx * 0.38, 0, 0.95))
        put(k.box((0.52, 0.55, 0.85), (0, 0, -0.4), SKIN, bevel=0.14), g)
        put(k.box((0.58, 0.85, 0.3), (0, 0.14, -0.8), SKIN, bevel=0.12), g)
    body = piv("ty_body", k.root, (0, 0, 0.9))
    put(k.box((1.5, 1.15, 1.35), (0, 0, 0.72), SKIN, bevel=0.3), body)
    put(k.sphere(0.5, (0, 0.38, 0.62), SKIN, scale=(1.1, 0.7, 0.95)), body)                   # belly
    put(k.sphere(0.06, (0, 0.74, 0.6), SHADE), body)
    put(k.box((1.62, 1.27, 0.5), (0, 0, 0.16), CLOTH, bevel=0.14), body)                     # white cloth
    put(k.box((0.7, 0.2, 0.55), (0, 0.62, 0.02), CLOTH, bevel=0.08), body)
    put(k.sphere(0.62, (0.1, -0.85, 0.75), "#b98a56", scale=(1, 0.8, 1.05), rough=0.9), body)     # loot sack on the back
    put(k.cyl(0.16, 0.3, (0.1, -0.85, 1.45), "#b98a56", r2=0.28, rough=0.9), body)
    put(k.torus(0.18, 0.05, (0.1, -0.85, 1.34), "#7a5432"), body)
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("ty_arm" + nm, body, (sx * 0.93, 0, 1.2))
        put(k.box((0.42, 0.45, 1.15), (0, 0, -0.48), SKIN, bevel=0.13), a)
        put(k.box((0.5, 0.52, 0.42), (0, 0, -1.12), SKIN, bevel=0.14), a)
        if nm == "R":
            w = piv("ty_wallet", a, (-0.1, 0.12, -1.5), 0.001)
            put(k.box((1.15, 0.85, 0.16), (0, 0.1, 0), "#6b3f22", bevel=0.05), w)
            put(k.box((1.0, 0.7, 0.04), (0, 0.1, -0.09), "#3a2214", bevel=0.01), w)
            put(k.box((1.02, 0.05, 0.05), (0, 0.1, -0.12), "#d9b38c", bevel=0.01), w)
            b = piv("ty_button", a, (0, 0.15, -1.5), 0.001)
            put(k.cyl(0.42, 0.12, (0, 0.2, 0), "#4cc9f0", bevel=0.04), b)
            put(k.torus(0.36, 0.05, (0, 0.2, -0.07), "#8be3ff"), b)
            for bx in (-0.11, 0.11):
                for by in (-0.11, 0.11):
                    put(k.cyl(0.05, 0.04, (bx, 0.2 + by, -0.07), DARK, bevel=0.0), b)
            c = piv("ty_cash", a, (0, 0.15, -1.5), 0.001)
            for i, rz in enumerate((-14, 0, 14)):
                put(k.box((1.35, 0.62, 0.05), (0, 0.3, -0.06 * i), "#e2566a", rot=(0, 0, rz), bevel=0.01), c)
                put(k.cyl(0.18, 0.03, (0, 0.3, -0.06 * i - 0.03), "#ffd9de", rot=(0, 0, rz), bevel=0.0), c)
            p = piv("ty_pouch", a, (0, 0.0, -1.55), 0.001)
            put(k.sphere(0.45, (0, 0.35, 0), "#b98a56", scale=(1, 1.1, 0.7), rough=0.9), p)
            put(k.cyl(0.3, 0.3, (0, -0.25, 0), "#a3773f", r2=0.2, rot=(90, 0, 0), rough=0.9), p)
    hd = piv("ty_head", body, (0, 0, 1.35))
    put(k.box((2.45, 2.05, 2.05), (0, 0, 1.0), SKIN, bevel=0.55), hd)
    put(k.sphere(0.1, (0.62, 0.5, 1.98), "#d9fbe8", scale=(2.2, 1.2, 0.5), rough=0.1, emit=0.6), hd)   # shine on the bald head
    put(k.box((0.07, 0.07, 0.5), (0.0, 0, 2.2), DARK, rot=(0, 18, 0), bevel=0.0), hd)         # one single hair
    put(k.box((0.07, 0.07, 0.3), (0.2, 0, 2.5), DARK, rot=(0, 60, 0), bevel=0.0), hd)
    for sx, nm in ((-1, "L"), (1, "R")):
        put(k.box((0.75, 0.3, 0.85), (sx * 1.42, 0.0, 1.12), SKIN, rot=(0, sx * 32, 0), bevel=0.13), hd)       # big ears
        put(k.box((0.42, 0.1, 0.5), (sx * 1.42, 0.13, 1.12), SHADE, rot=(0, sx * 32, 0), bevel=0.05), hd)
        put(k.sphere(0.44, (sx * 0.52, 0.98, 1.18), "#ffffff", scale=(1, 0.5, 1.12), rough=0.25), hd)
        p = piv("ty_pup" + nm, hd, (sx * 0.52, 0.62, 1.16))
        put(k.sphere(0.2, (0, 0.56, 0), "#111111", scale=(1, 0.45, 1.1), rough=0.2), p)
        put(k.sphere(0.065, (0.06, 0.63, 0.08), "#ffffff", rough=0.2, emit=0.5), p)
        b = piv("ty_brow" + nm, hd, (sx * 0.52, 1.12, 1.82))
        put(k.box((0.72, 0.16, 0.15), (0, 0, 0), DARK, bevel=0.05), b)
        ld = piv("ty_lid" + nm, hd, (sx * 0.52, 1.03, 1.68), 0.001)
        put(k.box((0.98, 0.5, 1.0), (0, 0.02, -0.5), SHADE, bevel=0.1), ld)
        tr = piv("ty_tear" + nm, hd, (sx * 0.6, 1.08, 0.85), 0.001)
        put(k.box((0.17, 0.1, 0.75), (0, 0, -0.36), "#6fb4ff", emit=0.5, rough=0.2, bevel=0.04), tr)
        put(k.sphere(0.14, (0, 0.01, -0.78), "#a8d4ff", scale=(1, 0.7, 1.2), emit=0.5, rough=0.2), tr)
        put(k.sphere(0.17, (sx * 0.92, 0.88, 0.68), "#ff9db0", scale=(1.2, 0.4, 0.8)), hd)
    m = piv("ty_mouth", hd, (0, 1.0, 0.62))
    put(k.box((0.95, 0.12, 0.62), (0, 0.0, -0.31), "#4a1220", bevel=0.05), m)
    put(k.box((0.55, 0.06, 0.2), (0, 0.06, -0.5), "#f47c93", bevel=0.03), m)
    for x in (-0.13, 0.13):
        put(k.box((0.22, 0.12, 0.22), (x, 1.09, 0.56), "#ffffff", bevel=0.03), hd)
