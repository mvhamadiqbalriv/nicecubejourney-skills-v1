"""Fun-run props: arches, ribbon, medal, cane, scooter, podium, winner board, confetti, the creeping shadow."""
import random


def _txt(k, s, loc, size, color, emit=0.0):
    import sets_school
    t = sets_school.text(s, loc, size, color, emit=emit)
    t.parent = k.root


def _gapura(word, c1, c2):
    def f(k):
        for sx in (-1, 1):
            k.box((1.8, 1.8, 13.0), (sx * 9.6, 0, 6.5), c1, bevel=0.4)
            for i in range(4):
                k.box((1.9, 1.9, 0.8), (sx * 9.6, 0, 1.6 + i * 3.2), c2, bevel=0.2)
        k.box((21.0, 1.9, 3.6), (0, 0, 14.4), c1, bevel=0.5)
        k.box((14.0, 2.0, 2.7), (0, 0, 14.4), "#ffffff", bevel=0.2)
        _txt(k, word, (0, 1.1, 14.3), 2.7, c1)
    return f


gapura_start, gapura_finis = _gapura("START", "#1f8fff", "#ffd23f"), _gapura("FINIS", "#ff3b57", "#ffd23f")


def pita(k):
    """Finish ribbon, 16 wide."""
    k.box((16.5, 0.08, 0.55), (0, 0, 3.6), "#ff3b57", bevel=0.0)


def medali(k):
    """Medal on its ribbon; origin at the neck, hangs down in front (+y)."""
    for sx in (-1, 1):
        k.box((0.14, 0.07, 1.25), (sx * 0.32, 0, -0.5), "#ff3b3b", rot=(0, -sx * 28, 0), bevel=0.0)
    k.cyl(0.42, 0.16, (0, 0.06, -1.3), "#ffcf2e", rot=(90, 0, 0), bevel=0.02)
    k.cyl(0.28, 0.2, (0, 0.07, -1.3), "#ffe88a", rot=(90, 0, 0), bevel=0.02)


def tongkat(k):
    """Grandma's cane."""
    k.box((0.18, 0.18, 3.0), (0, 0, 0.2), "#8a5529", bevel=0.05)
    k.box((0.18, 0.8, 0.18), (0, 0.25, 1.7), "#8a5529", bevel=0.05)


def motor(k):
    """Small green scooter, front +y, seat top at 2.2."""
    G, D = "#22b35a", "#1f2430"
    for y in (-1.75, 1.75):
        k.cyl(0.8, 0.42, (0, y, 0.8), D, rot=(0, 90, 0), bevel=0.05)
        k.cyl(0.36, 0.46, (0, y, 0.8), "#c9d0dc", rot=(0, 90, 0), bevel=0.02)
    k.box((1.0, 2.0, 0.9), (0, -1.1, 1.5), G, bevel=0.25)
    k.box((0.9, 2.1, 0.32), (0, -1.0, 2.1), D, bevel=0.12)
    k.box((0.95, 1.7, 0.25), (0, 0.45, 0.95), G, bevel=0.08)
    k.box((1.15, 0.4, 2.0), (0, 1.35, 1.95), G, rot=(12, 0, 0), bevel=0.15)
    k.box((2.1, 0.18, 0.18), (0, 1.15, 3.1), D, bevel=0.05)
    k.box((0.7, 0.3, 0.5), (0, 1.5, 2.95), "#fff3c4", emit=2.0, bevel=0.1)


def podium(k):
    """Winner steps: 1 in the middle (top 2.4), 2 at -x (1.6), 3 at +x (1.1). Each 4.6 wide."""
    for x, h, c, n in ((0, 2.4, "#ffcf2e", "1"), (-4.6, 1.6, "#d3dbe8", "2"), (4.6, 1.1, "#e09a5c", "3")):
        k.box((4.5, 4.2, h), (x, 0, h / 2), "#ffffff", bevel=0.12)
        k.box((4.6, 4.3, 0.25), (x, 0, h - 0.1), c, bevel=0.06)
        _txt(k, n, (x, 2.16, h / 2 - 0.08), min(1.7, h * 0.8), "#ff3b57")


def papan_juara(k):
    k.box((11.5, 0.7, 4.4), (0, 0, 0), "#17203a", bevel=0.3)
    k.box((12.1, 0.5, 5.0), (0, -0.1, 0), "#ffcf2e", bevel=0.35, emit=0.6)
    _txt(k, "JUARA 1", (0, 0.45, 0), 2.35, "#ffe14d", emit=2.5)


def bayangan(k):
    """The shadow of somebody very big, lying flat; radius 5, reaches along +y."""
    k.cyl(5.0, 0.008, (0, 0, 0.0), "#23242e", bevel=0.0, sides=40, rough=1.0)
    k.cyl(2.9, 0.008, (0, 5.6, 0.002), "#23242e", bevel=0.0, sides=40, rough=1.0)
    for i in range(7):
        k.box((0.9, 1.6, 0.008), (-2.1 + i * 0.7, 8.4 - 0.25 * abs(i - 3), 0.004 + 0.002 * i), "#23242e", rot=(0, 0, (3 - i) * 9), bevel=0.0, rough=1.0)


def confetti(k):
    r = random.Random(7)
    for i in range(90):
        c = ("#ff4f6d", "#ffd23f", "#3ac5ff", "#5fe08a", "#c78bff", "#ffffff")[i % 6]
        k.box((0.32, 0.05, 0.22), (r.uniform(-7, 7), r.uniform(-4, 4), r.uniform(-5, 5)), c, rot=(r.uniform(0, 180), r.uniform(0, 180), r.uniform(0, 180)), emit=0.4, bevel=0.0)


def tali(k):
    """Untied shoelace lying beside a shoe."""
    for x, y, a, l in ((0.0, 0.0, 20, 0.7), (0.45, 0.35, 70, 0.6), (-0.3, 0.45, -40, 0.7), (0.75, 0.15, 130, 0.5), (-0.65, 0.2, 60, 0.5)):
        k.box((l, 0.11, 0.09), (x, y, 0.05), "#ffffff", rot=(0, 0, a), bevel=0.02)


def plang_5m(k):
    """Roadside marker: 5 METER."""
    k.box((0.25, 0.25, 4.4), (0, 0, 2.2), "#8b93a3", bevel=0.05)
    k.box((4.4, 0.3, 2.6), (0, 0.1, 5.0), "#1f8fff", bevel=0.15)
    _txt(k, "5", (0, 0.32, 5.4), 1.5, "#ffffff")
    _txt(k, "METER", (0, 0.32, 4.25), 0.85, "#ffe14d")


SIZES = dict(plang_5m=(4.4, 0.5, 6.3), gapura_start=(21, 2, 16), gapura_finis=(21, 2, 16), pita=(16.5, 0.1, 4), medali=(1, 0.3, 1.8), tongkat=(0.3, 0.9, 3.4), motor=(2.1, 5, 3.4), podium=(13.8, 4.3, 2.4),
             papan_juara=(12, 1, 5), bayangan=(10, 14, 0.1), confetti=(14, 8, 10), tali=(1.4, 1, 0.1))
BUILDERS = {n: globals()[n] for n in SIZES}
