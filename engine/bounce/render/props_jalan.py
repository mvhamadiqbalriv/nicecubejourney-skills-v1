"""Road traffic for the toll-road episode. Every car faces +y at yaw 0."""
import random


def _car(k, col, x=0.0, y=0.0, far=False, roof=None):
    """A small boxy city car, 6.4 wide, 11 long, roof at 4.6. Front = +y."""
    T, G = "#1d1f27", "#26384f"
    k.box((6.2, 11.0, 1.7), (x, y, 1.75), col, bevel=0.35, rough=0.25)
    k.box((5.5, 6.4, 1.75), (x, y - 0.6, 3.35), G, bevel=0.35, rough=0.1)
    k.box((5.6, 5.4, 0.35), (x, y - 0.6, 4.42), roof or col, bevel=0.15, rough=0.25)
    for sx in (-1, 1):
        k.box((1.1, 0.2, 0.75), (x + sx * 2.3, y - 5.5, 2.05), "#ff2a22", emit=4.5, bevel=0.06)
        k.box((1.1, 0.2, 0.7), (x + sx * 2.2, y + 5.5, 1.9), "#fff1c4", emit=4.0, bevel=0.06)
        if not far:
            k.box((0.22, 5.6, 1.5), (x + sx * 2.72, y - 0.6, 3.4), col, bevel=0.06)
            for wy in (-3.4, 3.4):
                k.cyl(1.05, 0.7, (x + sx * 2.85, y + wy, 1.05), T, rot=(0, 90, 0), rough=0.9)
                k.cyl(0.55, 0.76, (x + sx * 2.85, y + wy, 1.05), "#c9ced8", rot=(0, 90, 0))
    k.box((6.0, 0.3, 0.5), (x, y - 5.5, 1.1), T, bevel=0.08)
    k.box((6.0, 0.3, 0.5), (x, y + 5.5, 1.1), T, bevel=0.08)
    if not far:
        k.box((1.7, 0.1, 0.5), (x, y - 5.6, 1.75), "#f4f4f4", bevel=0.03)
        k.box((4.9, 0.12, 1.2), (x, y - 3.85, 3.5), "#3b5878", bevel=0.05, rough=0.1)


def _named(col, roof=None, luggage=False):
    def f(k):
        _car(k, col, roof=roof)
        if luggage:
            for i, (c, w, lx) in enumerate((("#e2566a", 2.3, -1.2), ("#4f8fe0", 2.0, 1.2), ("#f2c230", 2.6, -0.3))):
                k.box((w, 2.6, 1.0), (lx, -0.6, 5.1 + (1.0 if i == 2 else 0)), c, bevel=0.15)
    return f


mobil_ucup = _named("#ffc531", "#fff4d6")
mobil_merah = _named("#d8433b")
mobil_biru = _named("#3f7fd6", luggage=True)
mobil_putih = _named("#e9edf2")
mobil_hijau = _named("#3aa776", luggage=True)


def _pack(k, lanes, y0, step, rows, skip=()):
    R = random.Random(4)
    cols = ("#d8433b", "#e9edf2", "#3f7fd6", "#8d94a3", "#3aa776", "#30343f", "#f09a3e", "#c9b6e4")
    for r in range(rows):
        for i, x in enumerate(lanes):
            if (r, i) not in skip:
                _car(k, cols[R.randrange(8)], x + R.uniform(-0.5, 0.5), y0 + r * step + R.uniform(-1.4, 1.4), far=True)


def macet_depan(k):
    """The queue ahead: three lanes of tail lights, first car 0 studs in front of the prop."""
    _pack(k, (-11.0, 0.0, 11.0), 0.0, 14.5, 13)


def macet_belakang(k):
    """The queue behind (the bus stands in lane -11, rows 0 and 1)."""
    _pack(k, (11.0, 0.0, -11.0), 0.0, -14.5, 7, skip=((0, 0), (1, 0)))


def bus_basuri(k):
    """A holiday coach full of coloured lights, with air horns on the roof. 8 x 27, 11 high."""
    C = "#7a3ff2"
    k.box((8.0, 27.0, 9.2), (0, 0, 5.6), C, bevel=0.6, rough=0.25)
    k.box((7.2, 0.4, 4.4), (0, 13.45, 7.2), "#22324a", bevel=0.25, rough=0.08)
    for sx in (-1, 1):
        k.box((0.2, 23.0, 2.6), (sx * 4.0, -0.8, 7.6), "#22324a", bevel=0.08, rough=0.1)
        k.box((0.24, 26.0, 0.7), (sx * 4.0, 0, 4.7), "#ffd23f", bevel=0.05)
        k.box((0.24, 26.0, 0.5), (sx * 4.0, 0, 3.8), "#ff4f8b", bevel=0.05)
        k.box((1.5, 0.35, 0.95), (sx * 2.8, 13.5, 2.9), "#fff6d2", emit=6.0, bevel=0.1)
        for wy in (-8.5, 8.5):
            k.cyl(1.5, 0.9, (sx * 3.8, wy, 1.5), "#1d1f27", rot=(0, 90, 0))
        k.box((0.5, 0.7, 1.7), (sx * 4.7, 13.6, 8.0), "#1d1f27", bevel=0.12)
    for i in range(9):
        k.sphere(0.24, (-3.6 + i * 0.9, 13.6, 9.75), ("#ff4f5e", "#ffe066", "#4cf08a", "#5cc8ff")[i % 4], emit=7.0)
        k.sphere(0.2, (-3.6 + i * 0.9, 13.6, 4.45), ("#5cc8ff", "#ff4f5e", "#ffe066", "#4cf08a")[i % 4], emit=7.0)
    k.box((7.6, 0.4, 0.9), (0, 13.45, 1.6), "#1d1f27", bevel=0.15)
    for i in range(5):                                                      # the horns
        L = 2.6 + 0.4 * i
        x = -2.4 + i * 1.2
        k.cyl(0.14, L, (x, 11.4 + L / 2, 10.8), "#e9c46a", rot=(-90, 0, 0), rough=0.15)
        k.cyl(0.16, 0.8, (x, 11.4 + L, 10.8), "#ffd97a", r2=0.55, rot=(-90, 0, 0), rough=0.15)
    import sets_school
    t = sets_school.text("MAJU MUNDUR", (0, 13.75, 8.35), 0.82, "#ffe066", emit=3.0)
    t.parent = k.root


def awan(k):
    """A cloud that ghosts drive: tail light at -y, head light at +y."""
    for x, y, z, r in ((0, 0, 0, 1.7), (0, 1.9, -0.1, 1.3), (0, -1.9, -0.1, 1.35), (0.9, 0.8, -0.2, 1.2), (-0.9, -0.8, -0.2, 1.2), (0.8, -1.2, -0.3, 1.1), (-0.8, 1.1, -0.3, 1.1)):
        k.sphere(r, (x, y, z - 0.9), "#dfe6ff", scale=(1, 1, 0.62), rough=0.95, emit=0.15)
    for sx in (-1, 1):
        k.box((0.55, 0.2, 0.4), (sx * 0.8, -3.1, -1.0), "#ff2a22", emit=6.0, bevel=0.08)
        k.box((0.5, 0.2, 0.4), (sx * 0.8, 3.1, -1.0), "#fff1c4", emit=5.0, bevel=0.08)


def lautan_awan(k):
    """A sea of night clouds under the queue in the sky (hides the ground)."""
    R = random.Random(9)
    k.box((900.0, 900.0, 1.0), (0, 0, -5.0), "#4a5070", bevel=0.0, rough=1.0)
    for i in range(130):
        d = 12 + 150 * (i / 130.0) ** 1.3
        a = R.uniform(0, 6.283)
        import math
        r = R.uniform(4.0, 8.0) * (1 + d / 120)
        k.sphere(r, (d * math.cos(a), d * math.sin(a), -5.0), ("#8b93b8", "#7d86ac", "#9aa2c4")[i % 3], scale=(1.3, 1.3, 0.55), rough=1.0)


def papan_spbu(k):
    """Blue road sign with very bad news."""
    import sets_school
    for x in (-4.0, 4.0):
        k.box((0.5, 0.5, 13.0), (x, 0, 6.5), "#8b93a3", bevel=0.05)
    k.box((12.6, 0.4, 5.4), (0, 0.3, 11.2), "#ffffff", bevel=0.25)
    k.box((12.1, 0.45, 4.9), (0, 0.33, 11.2), "#1557b8", bevel=0.22, emit=0.35)
    for s, z, h in (("SPBU", 11.75, 1.9), ("47 KM LAGI", 9.75, 1.5)):
        t = sets_school.text(s, (0, 0.65, z), h, "#ffffff", emit=1.2)
        t.parent = k.root


BUILDERS = {n: globals()[n] for n in ("mobil_ucup", "mobil_merah", "mobil_biru", "mobil_putih", "mobil_hijau", "macet_depan",
                                      "macet_belakang", "bus_basuri", "awan", "lautan_awan", "papan_spbu")}
