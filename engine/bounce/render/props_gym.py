"""Gym props (episode 9): punching bag, talking scale, treadmill belt, phone and speaker."""
from props_lari import _txt


def samsak(k):
    """Origin at the hook, bag hangs 9 studs down."""
    for s in (-1, 1):
        k.box((0.09, 0.09, 2.9), (s * 0.35, 0, -1.4), "#c9d3e0", rot=(0, s * 14, 0), rough=0.3, bevel=0.0)
    k.cyl(1.25, 5.2, (0, 0, -5.4), "#e8394a", rough=0.45, bevel=0.2)
    for z in (-3.6, -7.2):
        k.cyl(1.29, 0.45, (0, 0, z), "#2a2b38", rough=0.5, bevel=0.05)
    k.cyl(1.28, 1.0, (0, 0, -5.4), "#ffffff", rough=0.5, bevel=0.04)


def timbangan(k):
    """Gym scale: platform (top 0.6), column, big dial facing +y (centre z 7.4)."""
    k.box((4.0, 3.2, 0.6), (0, 0.4, 0.3), "#3a3d4f", bevel=0.14)
    k.box((3.5, 2.7, 0.1), (0, 0.4, 0.62), "#6d7490", bevel=0.03)
    k.box((0.8, 0.5, 6.4), (0, -1.55, 3.2), "#e8ecf5", bevel=0.1)
    k.cyl(2.1, 0.5, (0, -1.3, 7.4), "#ff5d73", rot=(90, 0, 0), sides=40)
    k.cyl(1.85, 0.12, (0, -1.02, 7.4), "#ffffff", rot=(90, 0, 0), sides=40)
    import math
    for i in range(12):
        a = i * math.pi / 6
        k.box((0.14, 0.08, 0.42), (1.5 * math.sin(a), -0.94, 7.4 + 1.5 * math.cos(a)), "#2a2b38", rot=(0, math.degrees(a), 0), bevel=0.0)
    k.box((2.8, 0.4, 1.1), (0, -1.25, 4.9), "#1d2230", bevel=0.08)


def jarum(k):
    """Dial needle in the local y-z plane: put it at yaw 90 and spin it with pitch."""
    k.box((0.08, 0.2, 1.75), (0, 0, 0.6), "#e8394a", bevel=0.02)
    k.sphere(0.2, (0, 0, 0), "#2a2b38")


def angka(k):
    _txt(k, "4 KG", (0, 0, -0.12), 0.85, "#c6ff3d", emit=1.2)


def garis(k):
    """Treadmill belt marks, 1.5 apart along x."""
    for i in range(-2, 3):
        k.box((0.22, 2.0, 0.05), (i * 1.5, 0, 0), "#7d849c", bevel=0.0)


def speaker(k):
    k.box((2.2, 1.6, 3.6), (0, 0, 1.8), "#23252f", bevel=0.16)
    for z, r in ((1.15, 0.8), (2.75, 0.5)):
        k.cyl(r, 0.16, (0, 0.8, z), "#ff6fae", rot=(90, 0, 0))
        k.cyl(r * 0.8, 0.2, (0, 0.82, z), "#3a3d4f", rot=(90, 0, 0))
        k.sphere(r * 0.35, (0, 0.88, z), "#c9d3e0", scale=(1, 0.5, 1))


def hp_vc(k):
    """Phone on a little stand, a video call with the sofa at home on it. Faces +y."""
    k.box((1.7, 0.2, 3.1), (0, 0, 1.75), "#23252f", rot=(-8, 0, 0), bevel=0.12)
    k.box((1.46, 0.1, 2.75), (0, 0.09, 1.76), "#ffd3a6", rot=(-8, 0, 0), emit=0.5, bevel=0.03)
    k.box((1.2, 0.1, 0.55), (0, 0.17, 1.3), "#3fae9a", rot=(-8, 0, 0), emit=0.5, bevel=0.05)
    k.box((0.8, 0.1, 0.35), (0.05, 0.2, 1.65), "#b9a3ff", rot=(-8, 0, 0), emit=0.5, bevel=0.05)
    k.box((1.2, 0.9, 0.2), (0, 0, 0.1), "#c9d3e0", bevel=0.05)


def bingkai(k):
    """A phone's frame to look through (opening 2.05 x 3.75), with the gym out of focus around it. Faces +y, centre at the origin."""
    for s in (-1, 1):
        k.box((0.22, 0.2, 4.2), (s * 1.13, 0, 0), "#17181f", bevel=0.04)
        k.box((2.48, 0.2, 0.24), (0, 0, s * 1.98), "#17181f", bevel=0.04)
        k.box((6.0, 0.1, 9.0), (s * 4.2, -0.1, 0), "#2f7f86", bevel=0.0)
        k.box((2.5, 0.1, 6.0), (0, -0.1, s * 5.05), "#2f7f86", bevel=0.0)
    k.box((0.7, 0.24, 0.14), (0, 0.02, 1.72), "#17181f", bevel=0.05)
    k.sphere(0.07, (-0.85, 0.08, 1.68), "#ff4d5e", emit=1.5)


def uang(k):
    k.box((1.7, 0.85, 0.07), (0, 0, 0), "#ff6b6b", bevel=0.02)
    k.box((1.4, 0.62, 0.09), (0, 0, 0), "#ffb0a8", bevel=0.02)
    k.cyl(0.22, 0.12, (0, 0, 0), "#ff6b6b")


BUILDERS = {"samsak": samsak, "timbangan": timbangan, "jarum_timbang": jarum, "angka_4kg": angka, "garis_lari": garis, "speaker": speaker,
            "hp_vc": hp_vc, "bingkai_hp": bingkai, "uang": uang}
