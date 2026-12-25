"""The phone with a smile, seen from its screen side (+y). Creature style "hape", base z = 0, 1.5 wide, 2.7 tall.
hp_body (rx, ry) > hp_mouth (z scale = open), hp_smile (scale 0 or 1, closed smile), hp_eyeL/R (z scale)."""
import kunti


def build(k):
    piv, put = kunti._tools(k)
    b = piv("hp_body", k.root, (0, 0, 0))
    put(k.box((1.5, 0.2, 2.7), (0, -0.04, 1.35), "#ff6fae", bevel=0.09), b)
    put(k.box((1.36, 0.08, 2.54), (0, 0.06, 1.35), "#15161a", bevel=0.04), b)
    put(k.box((1.26, 0.04, 2.4), (0, 0.1, 1.35), "#5fe3d0", emit=1.1, bevel=0.0), b)
    put(k.box((0.42, 0.05, 0.1), (0, 0.11, 2.42), "#15161a", bevel=0.0), b)
    for i, w in enumerate((0.9, 0.62)):                                              # chat lines at the bottom
        put(k.box((w, 0.05, 0.13), (-0.5 + w / 2, 0.11, 0.5 - 0.2 * i), "#ffffff", emit=1.0, bevel=0.0), b)
    for sx, nm in ((-1, "L"), (1, "R")):
        e = piv("hp_eye" + nm, b, (sx * 0.28, 0.13, 1.72))
        put(k.box((0.17, 0.05, 0.34), (0, 0, 0), "#14323a", bevel=0.05), e)
        put(k.sphere(0.11, (sx * 0.46, 0.11, 1.4), "#ff8fb8", scale=(1.2, 0.25, 0.7), emit=0.6), b)
    m = piv("hp_mouth", b, (0, 0.13, 1.42))
    put(k.box((0.44, 0.05, 0.34), (0, 0, -0.16), "#14323a", bevel=0.05), m)
    put(k.box((0.26, 0.05, 0.12), (0, 0.02, -0.25), "#ff7f9c", bevel=0.02), m)
    s = piv("hp_smile", b, (0, 0.13, 1.3))
    for x, z, r in ((-0.2, 0.05, 32), (0.0, 0.0, 0), (0.2, 0.05, -32)):
        put(k.box((0.24, 0.05, 0.08), (x, 0, z), "#14323a", rot=(0, r, 0), bevel=0.0), s)
