"""Bakery props (episode 8): breads, one grain of salt, toothbrush, name tag, lamp post, hole in the wall, storybook sea."""
import math

import butoijo
import kunti
from props_lari import _txt


def _put(k):
    return kunti._tools(k)[1]


def roti_asin(k):
    butoijo._roti(k, _put(k), k.root, 1.0, 1.0)


def roti_polos(k):
    butoijo._roti(k, _put(k), k.root, 0, 1.0)


def garam_butir(k):
    k.box((0.7, 0.7, 0.7), (0, 0, 0), "#ffffff", emit=0.9, rough=0.1, bevel=0.06)
    k.box((0.5, 0.5, 0.5), (0.22, 0.12, 0.25), "#dff1ff", rot=(20, 30, 10), emit=0.9, rough=0.1, bevel=0.05)


def sikat_gigi(k):
    k.box((0.14, 0.1, 1.5), (0, 0, 0.5), "#3aa0ff", bevel=0.04)
    k.box((0.16, 0.22, 0.42), (0, 0.14, 1.1), "#ffffff", bevel=0.03)


def papan_nama(k):
    """The words on the cashier's name tag, close-up size: 3.2 x 1.2, facing +y."""
    k.box((3.3, 0.16, 1.25), (0, 0, 0), "#ffffff", bevel=0.08)
    k.box((3.3, 0.1, 0.3), (0, 0.06, 0.52), "#3f9e4d", bevel=0.03)
    _txt(k, "TIMUN MAS", (0, 0.13, -0.32), 0.52, "#2c7a3a")


def _tiang(bent):
    def f(k):
        k.cyl(0.55, 0.6, (0, 0, 0.3), "#2f3a4a")
        n, x, z = 16, 0.0, 0.5
        for i in range(n):
            a = math.radians((62.0 * (i / n) ** 1.6) if bent else 0.0)
            dx, dz = math.sin(a), math.cos(a)
            k.cyl(0.24, 1.15, (x + dx * 0.5, 0, z + dz * 0.5), "#2f3a4a", rot=(0, math.degrees(a), 0), bevel=0.0)
            x, z = x + dx, z + dz
        k.sphere(0.85, (x + (0.5 if bent else 0), 0, z + 0.5), "#fff2c8", emit=0.8, rough=0.3)
    return f


def lubang(k):
    """Buto-shaped hole in the bakery's wall: 9 wide, 14.5 high, flat on a wall facing +y."""
    D, E = "#241c22", "#c8674a"
    parts = [((3.0, 5.0), (0, 7.0)), ((5.4, 4.4), (0, 6.6)), ((4.4, 4.0), (0, 11.0)), ((2.2, 4.6), (-1.7, 2.3)), ((2.2, 4.6), (1.7, 2.3)), ((3.2, 1.9), (-4.0, 9.4)), ((3.2, 1.9), (4.0, 9.4)), ((1.8, 3.2), (-5.2, 11.4)), ((1.8, 3.2), (5.2, 11.4))]
    for (w, h), (x, z) in parts:
        k.box((w + 0.7, 0.1, h + 0.7), (x, 0, z), E, bevel=0.0, rough=0.95)
    for (w, h), (x, z) in parts:
        k.box((w, 0.1, h), (x, 0.06, z), D, bevel=0.0, rough=1.0)
    for i in range(16):
        k.box((1.1, 0.6, 0.55), (((i * 37) % 17 - 8) * 0.75, 1.2 + (i * 29) % 5 * 0.6, 0.28 + (0.5 if i % 5 == 0 else 0)), E if i % 3 else "#a94f36", rot=(0, 0, i * 47), bevel=0.05, rough=0.95)


def buku(k):
    """Storybook page behind the flashback: 34 x 40, facing +y; front at y 0."""
    k.box((38, 0.6, 46), (0, -0.5, 14), "#8a4b2a", bevel=0.3)
    k.box((20.6, 0.4, 36), (0, -0.2, 14), "#ffeec4", bevel=0.2, rough=0.95)
    for s in (-1, 1):
        k.box((0.3, 0.1, 33), (s * 9.4, 0.05, 14), "#d9a441", bevel=0.0)
        k.box((19.0, 0.1, 0.3), (0, 0.05, 14 + s * 16.4), "#d9a441", bevel=0.0)
    k.cyl(2.6, 0.12, (5.0, 0.1, 25), "#ffb347", rot=(90, 0, 0), bevel=0.0)
    for i in range(12):
        a = i * math.pi / 6
        k.box((0.35, 0.1, 1.5), (5.0 + 3.8 * math.sin(a), 0.1, 25 + 3.8 * math.cos(a)), "#ffb347", rot=(0, math.degrees(a), 0), bevel=0.0)
    for x, z in ((-6, 27), (-2.2, 23)):
        for q in (-1.4, 0, 1.4):
            k.cyl(1.3 if q else 1.8, 0.1, (x + q, 0.1, z), "#ffffff", rot=(90, 0, 0), bevel=0.0)


def _ombak(c, c2):
    def f(k):
        for i in range(-9, 10):
            k.cyl(1.35, 0.35, (i * 2.2, 0, 0), c, rot=(90, 0, 0), bevel=0.0)
            k.cyl(1.0, 0.1, (i * 2.2, 0.2, 0.25), c2, rot=(90, 0, 0), bevel=0.0)
            k.cyl(1.0, 0.12, (i * 2.2, 0.22, 0.0), c, rot=(90, 0, 0), bevel=0.0)
        k.box((42, 0.35, 14), (0, 0, -7), c, bevel=0.0)
    return f


def toples_terbang(k):
    """A little hand-thrown salt pouch, burst open."""
    k.sphere(0.8, (0, 0, 0), "#c98a4a", scale=(1, 0.8, 1), rough=0.95)
    k.box((0.5, 0.5, 0.5), (0, 0, 0.85), "#b57747", bevel=0.1)
    for i in range(14):
        k.box((0.3,) * 3, (((i * 37) % 13 - 6) * 0.45, 0.5, -1.2 - ((i * 17) % 9) * 0.4), "#ffffff", rot=(i * 30, i * 50, 0), emit=0.7, bevel=0.0)


BUILDERS = {"roti_asin": roti_asin, "roti_polos": roti_polos, "garam_butir": garam_butir, "sikat_gigi": sikat_gigi, "papan_nama": papan_nama,
            "tiang_lurus": _tiang(False), "tiang_bengkok": _tiang(True), "lubang_buto": lubang, "buku_dongeng": buku,
            "ombak_1": _ombak("#2f8fe0", "#bfe6ff"), "ombak_2": _ombak("#4fb0f5", "#dff4ff"), "garam_lempar": toples_terbang}
