"""Kuntilanak on holiday, and her neighbours in the sky. Creature styles "kunti" and "pocong". Face +y at yaw 0, hem at z = 0.

kunti (about 5.6 studs; float her with z):
    ku_body (rx lean, ry sway) > ku_head (rx nod, ry tilt, rz turn) > ku_mouth (z scale = open)
    ku_armL/R (rx = forward, ry = out), ku_hem (rx, ry), ku_hair (rx), ku_browL/R (ry), ku_pupL/R (rz, rx),
    ku_lidL/R (z scale), ku_tas (her suitcase, stands on the ground beside her; scale 0 or 1).
pocong: po_body (rx, ry) and po_mouth (z scale). L is the -x side.
"""
import bpy

DRESS, FOLD, PALE, HAIR, SHADOW = "#f8f6ff", "#d9d4ee", "#f1e6ea", "#17141f", "#b9a6c6"


def _tools(k):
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
    return piv, put


def kunti(k):
    piv, put = _tools(k)
    body = piv("ku_body", k.root, (0, 0, 1.5))
    hem = piv("ku_hem", body, (0, 0, 0.3))
    put(k.box((1.75, 1.25, 1.0), (0, 0, -0.35), DRESS, bevel=0.18), hem)
    for i in range(5):                                                      # torn hem
        x = -0.76 + i * 0.38
        put(k.box((0.34, 1.1 - 0.1 * (i % 2), 0.8 + 0.3 * (i % 2)), (x, 0, -1.05), DRESS if i % 2 else FOLD, bevel=0.08), hem)
    put(k.box((1.45, 1.05, 1.7), (0, 0, 0.95), DRESS, bevel=0.2), body)
    put(k.box((1.56, 1.14, 0.14), (0, 0, 0.42), FOLD, bevel=0.04), body)
    for sx in (-1, 1):                                                      # office lanyard and badge
        put(k.box((0.08, 0.05, 1.0), (sx * 0.2, 0.55, 1.3), "#e23b2e", rot=(0, sx * 22, 0), bevel=0.01), body)
    put(k.box((0.46, 0.07, 0.6), (0, 0.6, 0.72), "#2f7de0", bevel=0.03), body)
    put(k.box((0.22, 0.05, 0.24), (0, 0.65, 0.78), "#ffffff", bevel=0.02), body)
    for sx, nm in ((-1, "L"), (1, "R")):
        a = piv("ku_arm" + nm, body, (sx * 0.92, 0, 1.6))
        put(k.box((0.46, 0.5, 1.3), (0, 0, -0.55), DRESS, bevel=0.12), a)
        put(k.box((0.66, 0.7, 0.4), (0, 0, -1.15), FOLD, bevel=0.1), a)
        put(k.box((0.36, 0.38, 0.45), (0, 0, -1.5), PALE, bevel=0.1), a)
        put(k.box((0.13, 0.15, 0.34), (-sx * 0.05, 0.2, -1.42), PALE, rot=(60, 0, 0), bevel=0.04), a)   # thumb
    hd = piv("ku_head", body, (0, 0, 1.85))
    put(k.box((1.95, 1.65, 1.75), (0, 0, 0.9), PALE, bevel=0.4), hd)
    put(k.box((2.2, 1.75, 0.55), (0, -0.08, 1.72), HAIR, bevel=0.2), hd)
    hr = piv("ku_hair", hd, (0, -0.7, 1.6))
    put(k.box((2.15, 0.5, 3.4), (0, -0.15, -1.45), HAIR, bevel=0.16), hr)
    for i in range(4):
        put(k.box((0.48, 0.42, 0.9 + 0.35 * (i % 2)), (-0.78 + i * 0.52, -0.15, -3.3), HAIR, bevel=0.1), hr)
    for sx, nm in ((-1, "L"), (1, "R")):
        put(k.box((0.36, 1.25, 2.7), (sx * 1.05, 0.0, 0.55), HAIR, rot=(0, sx * -3, 0), bevel=0.12), hd)   # curtains of hair
        put(k.box((0.6, 0.2, 0.5), (sx * 0.62, 0.8, 1.52), HAIR, rot=(0, sx * 28, 0), bevel=0.07), hd)      # parted fringe
        put(k.sphere(0.42, (sx * 0.46, 0.76, 0.98), SHADOW, scale=(1.08, 0.4, 1.12), rough=0.8), hd)         # tired rings
        put(k.sphere(0.35, (sx * 0.46, 0.84, 1.02), "#ffffff", scale=(1, 0.5, 1.08), rough=0.25), hd)
        p = piv("ku_pup" + nm, hd, (sx * 0.46, 0.55, 1.02))
        put(k.sphere(0.16, (0, 0.47, 0), "#111111", scale=(1, 0.45, 1.1), rough=0.2), p)
        put(k.sphere(0.05, (0.05, 0.53, 0.07), "#ffffff", rough=0.2, emit=0.5), p)
        b = piv("ku_brow" + nm, hd, (sx * 0.46, 1.0, 1.5))
        put(k.box((0.52, 0.12, 0.11), (0, 0, 0), HAIR, bevel=0.03), b)
        ld = piv("ku_lid" + nm, hd, (sx * 0.46, 0.9, 1.42), 0.001)
        put(k.box((0.76, 0.42, 0.8), (0, 0.0, -0.4), SHADOW, bevel=0.08), ld)
        put(k.sphere(0.14, (sx * 0.72, 0.76, 0.56), "#ff9db0", scale=(1.2, 0.4, 0.8)), hd)
    m = piv("ku_mouth", hd, (0, 0.8, 0.52))
    put(k.box((0.62, 0.12, 0.5), (0, 0, -0.22), "#a3203c", bevel=0.05), m)
    put(k.box((0.4, 0.08, 0.12), (0, 0.05, -0.05), "#ffffff", bevel=0.02), m)
    t = piv("ku_tas", k.root, (-1.75, 0.1, 0.0), 0.001)
    put(k.box((1.15, 0.8, 1.7), (0, 0, 1.05), "#ff7aa8", bevel=0.14), t)
    for x in (-0.3, 0.0, 0.3):
        put(k.box((0.08, 0.86, 1.5), (x, 0, 1.05), "#e35588", bevel=0.02), t)
    for x in (-0.35, 0.35):
        put(k.box((0.07, 0.07, 1.0), (x, -0.2, 2.3), "#3b3a40", bevel=0.01), t)
        put(k.sphere(0.14, (x, 0, 0.13), "#222222"), t)
    put(k.box((0.8, 0.1, 0.1), (0, -0.2, 2.8), "#3b3a40", bevel=0.03), t)


def pocong(k):
    piv, put = _tools(k)
    b = piv("po_body", k.root, (0, 0, 0.2))
    put(k.box((1.9, 1.4, 3.4), (0, 0, 1.6), DRESS, bevel=0.45), b)
    put(k.box((1.75, 1.45, 1.7), (0, 0, 3.7), DRESS, bevel=0.45), b)
    for z in (0.7, 2.8):
        put(k.box((2.0, 1.5, 0.2), (0, 0, z), "#cbb994", bevel=0.05), b)
    put(k.cyl(0.42, 0.7, (0, 0, 4.85), DRESS, r2=0.65), b)
    put(k.torus(0.42, 0.09, (0, 0, 4.65), "#cbb994"), b)
    put(k.box((1.2, 0.2, 1.15), (0, 0.7, 3.7), "#8a7f8f", bevel=0.15), b)
    for sx in (-1, 1):
        put(k.sphere(0.27, (sx * 0.3, 0.8, 3.9), "#ffffff", scale=(1, 0.5, 1.1)), b)
        put(k.sphere(0.12, (sx * 0.3, 0.93, 3.86), "#111111", scale=(1, 0.5, 1)), b)
    m = piv("po_mouth", b, (0, 0.82, 3.45))
    put(k.box((0.4, 0.06, 0.25), (0, 0, -0.1), "#4a1220", bevel=0.03), m)
