"""Kitchen props for the jinn episode: speckled enamel teapot + lid, cloth, phone, fried rice, spoon, golden smoke palace, hanging pans,
smoke, coloured lights."""
import math
import random

import bpy


def teko(k):
    """Big green enamel teapot without its lid: 2.4 tall, body radius 1.15, spout toward -x."""
    G = "#2fa36b"
    k.cyl(1.05, 0.25, (0, 0, 0.12), "#1f7a4e", sides=28)
    k.cyl(1.18, 1.0, (0, 0, 0.72), G, r2=1.12, sides=28, rough=0.25)
    k.cyl(1.12, 0.85, (0, 0, 1.64), G, r2=0.72, sides=28, rough=0.25)
    k.torus(0.72, 0.08, (0, 0, 2.08), "#f5f5ec", rough=0.3)
    k.cyl(0.66, 0.05, (0, 0, 2.08), "#10241b", sides=24, bevel=0.0)
    r = random.Random(4)
    for i in range(70):
        a, z = r.uniform(0, 6.283), r.uniform(0.3, 1.95)
        R = 1.17 if z < 1.22 else 1.14 - (z - 1.22) * 0.49
        k.sphere(r.uniform(0.035, 0.075), (R * math.cos(a), R * math.sin(a), z), "#f5f5ec")
    k.cyl(0.2, 1.3, (-1.45, 0, 1.35), G, r2=0.13, rot=(0, -40, 0), sides=14, rough=0.25)
    k.torus(0.14, 0.05, (-1.88, 0, 1.86), "#f5f5ec", rot=(0, -40, 0), seg=14, ring=6)
    for x, z, a in ((1.3, 1.75, 60), (1.72, 1.25, 0), (1.35, 0.72, -55)):
        k.box((0.2, 0.26, 0.85), (x, 0, z), "#f5f5ec", rot=(0, a, 0), bevel=0.07)


def tutup_teko(k):
    k.cyl(0.78, 0.16, (0, 0, 0.06), "#2fa36b", r2=0.55, sides=24, rough=0.25)
    k.sphere(0.2, (0, 0, 0.3), "#f5f5ec")


def lap(k):
    k.box((1.0, 0.9, 0.22), (0, 0, 0.1), "#ff7a5c", bevel=0.08)
    k.box((1.02, 0.16, 0.24), (0, 0.15, 0.1), "#ffffff", bevel=0.05)


def hp(k):
    """The phone in Ucup's hand; screen toward him (-y)."""
    k.box((0.8, 0.13, 1.4), (0, 0, 0.7), "#ff6fae", bevel=0.05)
    k.box((0.7, 0.04, 1.28), (0, -0.07, 0.7), "#5fe3d0", emit=2.0, bevel=0.0)
    k.box((0.26, 0.05, 0.26), (0.18, 0.07, 1.17), "#15161a", bevel=0.02)


def nasgor(k):
    """Plate of fried rice with an egg on top."""
    k.cyl(1.25, 0.14, (0, 0, 0.1), "#ffffff", r2=1.4, sides=30, rough=0.25)
    k.sphere(0.95, (0, 0, 0.2), "#d98a35", scale=(1, 1, 0.55), rough=0.8)
    r = random.Random(2)
    for i in range(60):
        a, q = r.uniform(0, 6.283), r.uniform(0.1, 0.92)
        k.box((0.16, 0.08, 0.07), (q * math.cos(a), q * math.sin(a), 0.22 + 0.52 * math.sqrt(1 - q * q)), ("#f0b050", "#e39a3c", "#7cc05a", "#ff6a4a")[0 if i % 4 else 1 + i % 3],
              rot=(r.uniform(-30, 30), r.uniform(-30, 30), r.uniform(0, 180)), bevel=0.0)
    k.cyl(0.62, 0.07, (0, 0.12, 0.78), "#fffdf5", rot=(-10, 0, 0), sides=18, rough=0.3)
    k.sphere(0.25, (0, 0.15, 0.82), "#ffb71f", scale=(1, 1, 0.6), rough=0.2)
    for i in range(3):
        k.cyl(0.2, 0.06, (0.95, -0.35 + 0.3 * i, 0.32), "#8fd06a", rot=(0, 55, 0), sides=12, bevel=0.0)
    k.box((0.85, 0.5, 0.06), (-0.85, -0.3, 0.55), "#fff0c4", rot=(0, 50, 20), bevel=0.02)


def sendok(k):
    k.box((0.13, 0.07, 1.2), (0, 0, 0.6), "#dfe5ee", rough=0.25, bevel=0.02)
    k.sphere(0.24, (0, 0, 1.32), "#dfe5ee", scale=(1, 0.4, 1.35), rough=0.2)
    k.sphere(0.17, (0, 0.08, 1.36), "#e39a3c", scale=(1, 0.7, 1.1))


def istana(k):
    """Golden palace on a purple cloud, 8 wide, 7.5 tall, front +y."""
    g, g2, w = "#ffc93c", "#ffe08a", "#fff6d8"
    for i in range(9):
        k.sphere(1.0 + 0.3 * (i % 3), (-3.6 + 0.9 * i, 0.3 * (i % 2), 0.2), ("#c9a2ff", "#a266f2", "#dcc2ff")[i % 3], scale=(1, 0.9, 0.6))
    k.box((5.2, 2.0, 2.4), (0, 0, 2.0), g, emit=0.35, bevel=0.1)
    k.box((1.2, 2.1, 1.7), (0, 0.05, 1.65), "#7a3bd0", bevel=0.1)
    k.cyl(1.2, 0.8, (0, 0, 3.6), g2, emit=0.35)
    k.sphere(1.35, (0, 0, 4.4), g, scale=(1, 1, 1.05), emit=0.35, rough=0.25)
    k.cyl(0.14, 1.2, (0, 0, 6.2), g2, r2=0.02, emit=0.6, bevel=0.0)
    for sx in (-1, 1):
        for x, h, r in ((3.0, 4.2, 0.55), (1.75, 3.2, 0.36)):
            k.cyl(r, h, (sx * x, 0.5, 0.7 + h / 2), g2, emit=0.35, sides=16)
            k.sphere(r * 1.45, (sx * x, 0.5, 0.95 + h), g, scale=(1, 1, 1.15), emit=0.35, rough=0.25)
            k.cyl(0.07, 0.7, (sx * x, 0.5, 1.1 + h + r * 1.7), w, r2=0.01, emit=0.8, bevel=0.0)
        k.box((0.55, 2.1, 0.95), (sx * 1.65, 0.05, 2.1), "#7a3bd0", bevel=0.08)


def _panci(r, c, lid=False):
    def f(k):
        """Pan on a hook: hangs from the origin."""
        k.box((0.16, 0.1, 1.5), (0, 0, -0.75), "#33363f", bevel=0.03)
        k.cyl(r, 0.35, (0, 0, -1.4 - r), c, rot=(90, 0, 0), sides=26, rough=0.3)
        k.cyl(r * 0.84, 0.36, (0, 0.03, -1.4 - r), "#2b2e36", rot=(90, 0, 0), sides=26, rough=0.45)
    return f


panci_a, panci_b, panci_c = _panci(0.95, "#ff5a4a"), _panci(0.72, "#ffb52e"), _panci(0.85, "#3ab0e8")


def telur(k):
    k.sphere(0.32, (0, 0, 0.38), "#ffe3c2", scale=(1, 1, 1.25), rough=0.4)


def asap(k):
    r = random.Random(9)
    for i in range(14):
        k.sphere(r.uniform(0.5, 1.0), (r.uniform(-1.5, 1.5), r.uniform(-1.0, 1.0), r.uniform(-1.2, 1.4)), ("#c9a2ff", "#a266f2", "#dcc2ff")[i % 3])


def kursi_kecil(k):
    k.box((1.7, 1.6, 0.25), (0, 0, 1.3), "#b9783f", bevel=0.05)
    k.box((1.7, 0.22, 1.9), (0, -0.7, 2.3), "#a86a35", bevel=0.05)
    for x in (-0.68, 0.68):
        for y in (-0.62, 0.62):
            k.box((0.2, 0.2, 1.25), (x, y, 0.62), "#8a5529", bevel=0.02)


def _cahaya(color, energy, radius=0.4):
    def f(k):
        L = bpy.data.lights.new("cahaya", "POINT")
        L.energy, L.shadow_soft_size = energy, radius
        L.color = tuple(int(color[i:i + 2], 16) / 255 for i in (1, 3, 5))
        ob = bpy.data.objects.new("cahaya", L)
        bpy.context.scene.collection.objects.link(ob)
        ob.parent = k.root
    return f


cahaya_hp = _cahaya("#7ff0e0", 160.0)
disko_a, disko_b, disko_c, disko_d = _cahaya("#ff4fa0", 1500.0, 1.0), _cahaya("#3ad8ff", 1500.0, 1.0), _cahaya("#ffd23f", 1500.0, 1.0), _cahaya("#7dff6a", 1300.0, 1.0)

SIZES = dict(teko=(3.6, 2.4, 2.4), tutup_teko=(1.6, 1.6, 0.5), lap=(1, 0.9, 0.25), hp=(0.8, 0.15, 1.4), nasgor=(2.8, 2.8, 1), sendok=(0.5, 0.3, 1.7), istana=(9, 3, 7.5),
             panci_a=(2, 0.4, 3.3), panci_b=(1.5, 0.4, 3), panci_c=(1.7, 0.4, 3.1), telur=(0.7, 0.7, 0.8), asap=(4, 3, 4), kursi_kecil=(1.7, 1.6, 3.3), cahaya_hp=(0.1, 0.1, 0.1),
             disko_a=(0.1, 0.1, 0.1), disko_b=(0.1, 0.1, 0.1), disko_c=(0.1, 0.1, 0.1), disko_d=(0.1, 0.1, 0.1))
HAND = ("lap", "hp", "sendok")
BUILDERS = {n: globals()[n] for n in SIZES}
