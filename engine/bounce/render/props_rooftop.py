"""New-year props: sparkler, grilled corn, grill, fireworks, countdown board."""
import math


def kembang_tangan(k):
    """Hand-held sparkler."""
    k.cyl(0.05, 1.9, (0, 0, 0.95), "#8b93a3", bevel=0.0, sides=8)
    k.sphere(0.17, (0, 0, 1.95), "#fff3b0", emit=14.0)
    for i in range(10):
        k.box((0.05, 0.05, 0.75 + 0.2 * (i % 3)), (0, 0, 1.95), ("#ffd23f", "#fff0a0")[i % 2], rot=(i * 37, i * 53, 0), emit=9.0, bevel=0.0)


def _corn(k, x=0.0, y=0.0, z=0.0, lay=False):
    rot = (90, 0, 0) if lay else (0, 0, 0)
    P = lambda h: (x, y - h if lay else y, z if lay else z + h)  # noqa
    k.cyl(0.24, 1.35, P(1.15), "#ffc92e", r2=0.15, rot=rot, sides=14, rough=0.4)
    for i in range(4):
        k.torus(0.235 - 0.018 * i, 0.05, P(0.75 + i * 0.28), "#e89a1c" if i % 2 else "#a8621a", rot=rot, seg=14, ring=6)
    k.cyl(0.07, 0.6, P(0.25), "#d8b98a", rot=rot, sides=8, bevel=0.0)
    for s in (-1, 1):
        k.box((0.1, 0.34, 0.6) if not lay else (0.34, 0.6, 0.1), (x + s * 0.2, y - (0.6 if lay else 0), z + (0 if lay else 0.6)), "#7cc05a", bevel=0.03)


def jagung(k):
    _corn(k)


def jagung_bakar(k):
    """One cob lying on the grill."""
    _corn(k, 0, 1.0, 0.25, lay=True)


def panggangan(k):
    """Charcoal grill, top at z 2.3."""
    k.box((3.6, 1.9, 0.7), (0, 0, 1.9), "#30343f", bevel=0.1)
    k.box((3.3, 1.6, 0.1), (0, 0, 2.2), "#ff6a1f", emit=4.0, bevel=0.0)
    for i in range(9):
        k.box((0.07, 1.8, 0.07), (-1.5 + i * 0.375, 0, 2.3), "#8b93a3", bevel=0.0)
    for x in (-1.5, 1.5):
        for y in (-0.7, 0.7):
            k.box((0.16, 0.16, 1.7), (x, y, 0.8), "#4b5060", bevel=0.0)


def bangku(k):
    """Wooden bench, seat at 1.6."""
    k.box((7.6, 1.7, 0.3), (0, 0, 1.45), "#b9783f", bevel=0.06)
    for x in (-3.2, 3.2):
        k.box((0.4, 1.4, 1.35), (x, 0, 0.67), "#8a5529", bevel=0.05)


def _burst(c1, c2):
    def f(k):
        n = 46
        for i in range(n):
            u = 1 - 2 * (i + 0.5) / n
            th, ph = math.acos(u), i * 2.39996
            d = (math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), u)
            R = 10.0 if i % 3 else 6.5
            c = c1 if i % 3 else c2
            k.box((0.16, 0.16, 3.0), tuple(v * (R - 1.6) for v in d), c, rot=(0, math.degrees(th), math.degrees(ph)), emit=5.0, bevel=0.0)
            k.sphere(0.32, tuple(v * R for v in d), "#ffffff" if i % 2 else c, emit=9.0)
        k.sphere(0.9, (0, 0, 0), "#ffffff", emit=7.0)
    return f


api_merah, api_emas, api_hijau, api_biru = _burst("#ff4f6d", "#ffd23f"), _burst("#ffc531", "#fff0a0"), _burst("#4cf08a", "#d8ff6a"), _burst("#5cc8ff", "#c78bff")


def api_pocong(k):
    """A firework that draws a pocong: 15 wide, 24 high, seen from +y."""
    def dot(x, z, c="#fff3c4", r=0.42):
        k.sphere(r, (x, 0, z), c, emit=8.0)
    L = [(0, 11.0), (1.7, 11.4), (1.3, 9.6), (1.0, 8.4), (2.9, 8.0), (4.4, 7.0), (5.1, 5.5), (5.3, 3.9), (5.3, 2.3), (5.2, 0.7), (5.1, -0.9), (4.9, -2.5), (4.6, -4.1),
         (4.2, -5.7), (3.7, -7.2), (3.0, -8.6), (1.8, -9.5), (0.0, -9.8)]
    for x, z in L:
        dot(x, z)
        if x:
            dot(-x, z)
    for x in (-3.6, -1.8, 0, 1.8, 3.6):
        dot(x, -1.6, "#ffb04a", 0.36)
        dot(x * 0.85, -5.9, "#ffb04a", 0.36)
    for s in (-1, 1):
        for a in range(6):
            dot(s * 2.0 + 0.95 * math.cos(a * 1.047), 4.6 + 1.1 * math.sin(a * 1.047), "#5cc8ff", 0.33)
        dot(s * 2.0, 4.6, "#ffffff", 0.45)
    dot(0, 3.0, "#ff6f91", 0.55)
    for x, z in ((-1.7, 1.9), (-0.9, 1.4), (0, 1.2), (0.9, 1.4), (1.7, 1.9)):
        dot(x, z, "#ff6f91", 0.36)


def _papan(s):
    def f(k):
        import sets_school
        k.box((11.0, 1.0, 13.0), (0, 0, 0), "#10131f", bevel=0.4)
        k.box((11.6, 0.8, 13.6), (0, -0.1, 0), "#ffd23f", bevel=0.4, emit=1.2)
        t = sets_school.text(s, (0, 0.6, 0), 11.0, "#ff3b3b", emit=5.0)
        t.parent = k.root
    return f


angka_3, angka_2, angka_1 = _papan("3"), _papan("2"), _papan("1")
SIZES = dict(kembang_tangan=(0.4, 0.4, 2.1), jagung=(0.5, 0.5, 1.9), jagung_bakar=(0.5, 1.9, 0.5), panggangan=(3.6, 1.9, 2.4), bangku=(7.6, 1.7, 1.6),
             api_merah=(20, 20, 20), api_emas=(20, 20, 20), api_hijau=(20, 20, 20), api_biru=(20, 20, 20), api_pocong=(11, 1, 22),
             angka_3=(11, 1, 13), angka_2=(11, 1, 13), angka_1=(11, 1, 13))
BUILDERS = {n: globals()[n] for n in SIZES}
