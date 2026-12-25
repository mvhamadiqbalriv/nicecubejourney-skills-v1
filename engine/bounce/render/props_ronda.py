"""Night-watch props: kentongan, torch and its beams, year-in-review phone cards, candle, sandal, chicken, washing line, crawling sarong."""
import math
import random

import bpy

import kunti
import ngepet
from props_lari import _txt


def kentongan(k):
    """Hollow bamboo slit drum on a rope; origin at the hook, so it swings (path pitch)."""
    k.cyl(0.04, 0.9, (0, 0, -0.45), "#e8dcc0", bevel=0.0, sides=8)
    k.cyl(0.42, 2.3, (0, 0, -2.0), "#c98f45", sides=18, rough=0.6)
    for z in (-0.95, -2.0, -3.05):
        k.torus(0.42, 0.07, (0, 0, z), "#8f5d28", seg=18, ring=6)
    for a in (0, 180):
        s = -1 if a else 1
        k.box((0.18, 0.1, 1.5), (0, s * 0.4, -2.0), "#3a2412", bevel=0.0)


def senter(k):
    """Torch in the hand, shining along the arm."""
    k.cyl(0.17, 1.0, (0, 0, 0.5), "#e23b2e", rough=0.3)
    k.cyl(0.18, 0.4, (0, 0, 1.15), "#30343f", r2=0.31, rough=0.3)
    k.cyl(0.28, 0.06, (0, 0, 1.36), "#fff3c4", emit=8.0, bevel=0.0)


def sorot(k):
    """The torch's pool of light: a spot shining along -y, 9 studs in front of its target."""
    L = bpy.data.lights.new("sorot", "SPOT")
    L.energy, L.spot_size, L.spot_blend, L.shadow_soft_size, L.color = 1300.0, math.radians(34), 0.18, 0.15, (1.0, 0.93, 0.72)
    ob = bpy.data.objects.new("sorot", L)
    bpy.context.scene.collection.objects.link(ob)
    ob.parent, ob.location = k.root, (0, 9.0, 0.6)
    ob.rotation_euler = (math.radians(-90), 0, 0)


def _rekap(big, small, c1, c2, icon):
    def f(k):
        k.box((5.0, 0.3, 9.4), (0, -0.1, 4.7), "#1f2a44", bevel=0.25)
        k.box((4.6, 0.1, 9.0), (0, 0.1, 4.7), c1, emit=0.9, bevel=0.0)
        for i, (x, z, r) in enumerate(((-1.7, 8.0, 0.8), (1.9, 1.4, 1.1), (2.0, 5.9, 0.3), (-2.0, 3.0, 0.5))):
            r = min(r, 2.3 - abs(x) + 0.0) if 2.3 - abs(x) > 0.2 else 0.25
            k.cyl(r, 0.04, (x, 0.17, z), c2, rot=(90, 0, 0), emit=0.9, bevel=0.0, sides=28)
        k.box((1.2, 0.08, 0.24), (0, 0.16, 8.75), "#1f2a44", bevel=0.0)
        _txt(k, "REKAP 2026", (0, 0.2, 8.0), 0.55, "#ffffff", emit=1.6)
        _txt(k, big, (0, 0.2, 4.35), 2.1 if len(big) < 3 else 1.9, "#ffffff", emit=2.2)
        for i, s in enumerate(small.split("|")):
            _txt(k, s, (0, 0.2, 3.45 - 0.72 * i), 0.56, "#fff6c8", emit=1.8)
        icon(k)
    return f


def _bulan(k):
    k.cyl(0.6, 0.05, (0, 0.2, 6.35), "#ffe27a", rot=(90, 0, 0), emit=1.6, bevel=0.0)
    k.cyl(0.5, 0.06, (0.27, 0.22, 6.5), "#7b4dff", rot=(90, 0, 0), emit=0.9, bevel=0.0)


def _putar(k):
    for i in range(16):                                               # a route that only goes round
        a, r = i * 0.62, 0.25 + i * 0.055
        k.box((0.2, 0.06, 0.2), (r * math.cos(a), 0.2, 6.35 + r * math.sin(a)), "#ffffff", rot=(0, 45, 0), emit=1.6, bevel=0.0)


def _sandal(k):
    k.box((0.8, 0.06, 1.6), (0, 0.18, 6.35), "#ffffff", rot=(0, 18, 0), emit=1.0, bevel=0.0)
    for sx in (-1, 1):
        k.box((0.12, 0.08, 0.85), (0.1 + sx * 0.2, 0.22, 6.6), "#2a6df0", rot=(0, 18 + sx * 24, 0), emit=0.8, bevel=0.0)


rekap_1 = _rekap("365", "malam keliling", "#7b4dff", "#a98bff", _bulan)
rekap_2 = _rekap("365", "kali nyasar", "#ff4f7d", "#ff8fae", _putar)
rekap_3 = _rekap("1", "sendal (kiri)", "#19a87c", "#5fd9b0", _sandal)


def lilin(k):
    k.cyl(0.5, 0.1, (0, 0, 0.05), "#d9a53a", rough=0.3)
    k.cyl(0.2, 1.0, (0, 0, 0.6), "#fff6e0", rough=0.6)
    k.box((0.04, 0.04, 0.16), (0, 0, 1.16), "#26262e", bevel=0.0)


def api_lilin(k):
    k.sphere(0.15, (0, 0, 1.42), "#ffb52e", scale=(1, 1, 1.9), emit=12.0)
    k.sphere(0.08, (0, 0.05, 1.34), "#fff6c8", scale=(1, 1, 1.7), emit=16.0)
    L = bpy.data.lights.new("lilin", "POINT")
    L.energy, L.shadow_soft_size, L.color = 220.0, 0.2, (1.0, 0.66, 0.3)
    ob = bpy.data.objects.new("lilin", L)
    bpy.context.scene.collection.objects.link(ob)
    ob.parent, ob.location = k.root, (0, 0.6, 1.5)


def asap_abu(k):
    r = random.Random(3)
    for i in range(16):
        k.sphere(r.uniform(0.55, 1.05), (r.uniform(-1.5, 1.5), r.uniform(-1.0, 1.0), r.uniform(-1.8, 1.8)), ("#f3f0ff", "#d9d4ee", "#ffffff")[i % 3])


def sendal(k):
    piv, put = kunti._tools(k)
    ngepet.sendal(k, put, k.root)


def ayam(k):
    k.box((1.0, 1.4, 0.95), (0, 0, 1.0), "#f8f3e6", bevel=0.3)
    k.box((0.7, 0.3, 0.95), (0, -0.8, 1.45), "#c98f45", rot=(-24, 0, 0), bevel=0.1)
    k.box((0.62, 0.6, 0.95), (0, 0.65, 1.7), "#f8f3e6", bevel=0.2)
    k.box((0.16, 0.5, 0.35), (0, 0.65, 2.28), "#e23b2e", bevel=0.07)
    k.box((0.26, 0.36, 0.2), (0, 1.05, 1.75), "#ffb52e", bevel=0.05)
    k.box((0.16, 0.14, 0.26), (0, 1.0, 1.5), "#e23b2e", bevel=0.05)
    for sx in (-1, 1):
        k.sphere(0.12, (sx * 0.31, 0.75, 1.88), "#1b0f14", scale=(0.4, 1, 1))
        k.box((0.18, 0.85, 0.55), (sx * 0.55, -0.05, 1.05), "#e9dcc0", bevel=0.08)
        k.box((0.1, 0.1, 0.55), (sx * 0.25, 0, 0.3), "#ffb52e", bevel=0.0)
        k.box((0.3, 0.45, 0.08), (sx * 0.25, 0.12, 0.04), "#ffb52e", bevel=0.0)


def jemuran(k):
    """Things on a line 9 wide, origin at the line, so they swing (path pitch)."""
    k.cyl(0.03, 10.0, (0, 0, 0), "#f4ead2", rot=(0, 90, 0), bevel=0.0, sides=8)
    for x, c, c2 in ((-3.3, "#ff6a5c", "#ffffff"), (0.1, "#3a8fff", "#ffe27a")):                      # shirts
        k.box((1.7, 0.12, 2.0), (x, 0, -1.1), c, bevel=0.05)
        k.box((2.8, 0.12, 0.7), (x, 0, -0.5), c, bevel=0.05)
        k.box((1.72, 0.14, 0.25), (x, 0, -1.4), c2, bevel=0.02)
    k.box((1.5, 0.12, 0.7), (3.1, 0, -0.35), "#ffffff", bevel=0.05)                                    # polka-dot shorts
    for sx in (-1, 1):
        k.box((0.72, 0.12, 0.8), (3.1 + sx * 0.4, 0, -0.95), "#ffffff", bevel=0.05)
        for z in (-0.4, -1.0):
            k.cyl(0.13, 0.16, (3.1 + sx * 0.4, 0, z), "#ff5fa2", rot=(90, 0, 0), bevel=0.0, sides=14)


def sarung_jalan(k):
    """Ucup under his sarong on all fours: a lump of cloth with a crooked tail end and two feet. Front is +y."""
    A, B2, C = "#7a2e8e", "#d9b8ff", "#4a1a5c"
    k.box((2.4, 3.6, 2.0), (0, 0, 1.35), A, bevel=0.7, rough=0.85)
    k.box((1.7, 1.3, 1.6), (0, 1.75, 1.95), A, bevel=0.55, rough=0.85)
    k.box((2.8, 4.1, 0.6), (0, 0, 0.55), A, bevel=0.22, rough=0.85)
    for i, y in enumerate((-1.25, -0.4, 0.45)):
        k.box((2.46, 0.16, 2.02), (0, y, 1.36), B2 if i % 2 else C, bevel=0.0, rough=0.85)
    k.box((2.84, 4.14, 0.12), (0, 0, 0.5), B2, bevel=0.0, rough=0.85)
    for sx in (-1, 1):
        k.box((0.7, 0.9, 0.5), (sx * 0.6, -2.2, 0.28), "#8a5a3c", bevel=0.12)
        k.box((0.6, 0.55, 0.45), (sx * 0.7, 2.3, 0.25), "#8a5a3c", bevel=0.12)


def sarung_bale(k):
    """The same sarong as a blanket on the bench."""
    k.box((3.2, 2.2, 0.3), (0, 0, 0.15), "#7a2e8e", bevel=0.12, rough=0.85)
    for x in (-1.0, 0.0, 1.0):
        k.box((0.16, 2.24, 0.32), (x, 0, 0.15), "#d9b8ff", bevel=0.0, rough=0.85)


SIZES = dict(kentongan=(0.9, 0.9, 3.2), senter=(0.6, 0.6, 1.4), sorot=(0.1, 0.1, 0.1), rekap_1=(5, 0.4, 9.4), rekap_2=(5, 0.4, 9.4), rekap_3=(5, 0.4, 9.4), lilin=(1, 1, 1.2),
             api_lilin=(0.3, 0.3, 0.6), asap_abu=(4, 3, 4.5), sendal=(1, 1.8, 0.5), ayam=(1.3, 2, 2.5), jemuran=(10, 0.2, 2.2), sarung_jalan=(2.8, 5, 2.8), sarung_bale=(3.2, 2.2, 0.3))
HAND = ("senter",)
BUILDERS = {n: globals()[n] for n in SIZES}
