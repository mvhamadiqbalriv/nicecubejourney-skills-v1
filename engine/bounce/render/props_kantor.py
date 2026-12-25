"""Office props (episode 10): lift doors, office chair, water gallon, wet floor sign, papers, mop robot, attendance screens."""
from props_lari import _txt


def _pintu(k, c, c2, trim):
    """One lift door, 3.1 wide, 9 high, origin at the middle of its foot."""
    k.box((3.1, 0.3, 9.0), (0, 0, 4.5), c, rough=0.35, bevel=0.04)
    k.box((2.5, 0.36, 3.6), (0, 0, 6.6), c2, rough=0.35, bevel=0.06)
    k.box((2.5, 0.36, 3.6), (0, 0, 2.4), c2, rough=0.35, bevel=0.06)
    for i in range(5):
        k.box((0.09, 0.4, 3.2), (-0.95 + 0.475 * i, 0, 6.6), c, bevel=0.0)
        k.box((0.09, 0.4, 3.2), (-0.95 + 0.475 * i, 0, 2.4), c, bevel=0.0)
    for s in (-1, 1):
        k.box((0.14, 0.42, 9.0), (s * 1.5, 0, 4.5), trim, rough=0.7, bevel=0.03)
    for i in range(6):
        k.box((0.5, 0.4, 0.2), (-1.25 + 0.5 * i, 0, 0.25), trim if i % 2 else "#2a2b38", rot=(0, 0, 0), bevel=0.0)


def pintu_lift(k):
    _pintu(k, "#8fa6d8", "#a9bdea", "#ffc94a")


def pintu_1997(k):
    _pintu(k, "#a86a3a", "#c98a4e", "#ffd98a")


def pintu_2007(k):
    _pintu(k, "#e9e2c8", "#fff3d0", "#ff8a3c")


def pintu_2017(k):
    _pintu(k, "#7f86c9", "#a8b0f0", "#ff5fa0")


def lampu_merah(k):
    k.cyl(0.5, 0.3, (0, 0, 0), "#2a2b38")
    k.sphere(0.48, (0, 0, 0.25), "#ff3a3a", emit=5.0)


def kursi(k):
    """Office chair on five wheels: seat top 2.35, back at -y."""
    import math
    for i in range(5):
        a = i * 2 * math.pi / 5 + 0.3
        k.box((1.5, 0.28, 0.24), (0.72 * math.cos(a), 0.72 * math.sin(a), 0.55), "#33364a", rot=(0, 0, math.degrees(a)), rough=0.4, bevel=0.06)
        k.cyl(0.25, 0.22, (1.4 * math.cos(a), 1.4 * math.sin(a), 0.26), "#ffcf33", rot=(90, 0, math.degrees(a)))
        k.cyl(0.12, 0.26, (1.4 * math.cos(a), 1.4 * math.sin(a), 0.26), "#33364a", rot=(90, 0, math.degrees(a)))
    k.cyl(0.2, 1.4, (0, 0, 1.25), "#c9d3e0", rough=0.3)
    k.box((2.5, 2.4, 0.5), (0, 0, 2.1), "#f0364a", bevel=0.2, rough=0.9)
    k.box((2.62, 2.52, 0.16), (0, 0, 1.92), "#a81f36", bevel=0.05)
    k.box((2.3, 0.45, 2.7), (0, -1.2, 3.75), "#f0364a", rot=(-6, 0, 0), bevel=0.2, rough=0.9)
    for x in (-0.6, 0, 0.6):
        k.box((0.08, 0.5, 2.3), (x, -1.19, 3.75), "#a81f36", rot=(-6, 0, 0), bevel=0.02)
    k.box((1.5, 0.5, 0.5), (0, -1.2, 5.3), "#ffcf33", bevel=0.16, rough=0.9)
    for s in (-1, 1):
        k.box((0.18, 0.2, 0.95), (s * 1.3, 0.1, 2.55), "#33364a", bevel=0.04)
        k.box((0.36, 1.4, 0.2), (s * 1.3, 0.1, 3.05), "#33364a", bevel=0.07)


def dispenser(k):
    k.box((1.7, 1.6, 3.4), (0, 0, 1.7), "#f7f2e6", bevel=0.14)
    k.box((1.3, 0.12, 0.8), (0, 0.82, 2.5), "#2a2b38", bevel=0.05)
    for s, c in ((-1, "#3f8cff"), (1, "#f0364a")):
        k.box((0.22, 0.4, 0.2), (s * 0.35, 0.95, 2.55), c, bevel=0.04)
    k.box((1.72, 1.62, 0.2), (0, 0, 0.5), "#19b5a5", bevel=0.04)


def galon(k):
    k.cyl(0.85, 1.9, (0, 0, 1.45), "#5fc4ff", rough=0.12, bevel=0.2)
    for z in (0.9, 1.5, 2.1):
        k.cyl(0.9, 0.14, (0, 0, z), "#a5e2ff", rough=0.15, bevel=0.04)
    k.cyl(0.32, 0.5, (0, 0, 0.3), "#1f7fe0")
    k.cyl(0.6, 0.12, (0, 0, 2.42), "#d6f3ff", rough=0.1)


def papan_licin(k):
    for s in (-1, 1):
        k.box((1.7, 0.14, 2.9), (0, s * 0.42, 1.42), "#ffcf1f", rot=(s * 16, 0, 0), bevel=0.05)
        k.box((1.3, 0.16, 0.9), (0, s * 0.46, 1.0), "#2a2b38", rot=(s * 16, 0, 0), bevel=0.03)
    _txt(k, "AWAS", (0, 0.45, 1.95), 0.46, "#e0263a", emit=0.5)
    _txt(k, "LICIN", (0, 0.72, 0.8), 0.38, "#ffcf1f", emit=0.8)


def kertas(k):
    import math
    for i in range(12):
        k.box((1.5, 1.9, 0.16), (0.06 * math.sin(i * 2), 0, 0.1 + 0.17 * i), ("#fffaf0", "#fff0c8", "#ffb3c1", "#bfe3ff")[i % 4 if i % 3 == 0 else 0], rot=(0, 0, 9 * math.sin(i * 1.9)), bevel=0.0)


def lembar(k):
    k.box((1.0, 1.35, 0.04), (0, 0, 0), "#fffaf0", bevel=0.0)
    for i in range(4):
        k.box((0.7 - 0.12 * (i % 2), 0.08, 0.06), (0, 0.42 - 0.24 * i, 0), "#7d86c9", bevel=0.0)


def robot_pel(k):
    k.cyl(1.0, 0.5, (0, 0, 0.42), "#19b5a5", bevel=0.12)
    k.cyl(0.82, 0.12, (0, 0, 0.72), "#fffaf2", bevel=0.04)
    for s in (-1, 1):
        k.sphere(0.2, (s * 0.32, 0.72, 0.8), "#ffffff", scale=(1, 0.6, 1))
        k.sphere(0.1, (s * 0.32, 0.85, 0.8), "#17141f", scale=(1, 0.6, 1))
        k.cyl(0.42, 0.16, (s * 0.5, 0.2, 0.1), "#ff7fb0")
    k.cyl(0.05, 0.8, (0, -0.4, 1.1), "#33364a")
    k.sphere(0.14, (0, -0.4, 1.55), "#ff3a3a", emit=4.0)


def _layar(k, rows, bg, glow):
    k.box((2.9, 0.1, 2.5), (0, 0, 0), bg, emit=glow, bevel=0.02)
    for s, z, size, c in rows:
        _txt(k, s, (0, 0.08, z), size, c, emit=1.6)


def layar_siap(k):
    _layar(k, (("TEMPEL", 0.45, 0.5, "#ffffff"), ("JARI", -0.35, 0.62, "#ffcf33")), "#1c4fb5", 0.6)


def layar_telat(k):
    _layar(k, (("TELAT", 0.62, 0.62, "#ffffff"), ("30", -0.1, 0.85, "#ffe14a"), ("TAHUN", -0.82, 0.5, "#ffffff")), "#d3182e", 0.7)


BUILDERS = {n: globals()[n] for n in ("pintu_lift pintu_1997 pintu_2007 pintu_2017 lampu_merah kursi dispenser galon papan_licin kertas lembar robot_pel "
                                      "layar_siap layar_telat").split()}
BUILDERS = {("kursi_kantor" if n == "kursi" else n): f for n, f in BUILDERS.items()}
