"""Props for the kamar kos stories (registered in proplib.BUILDERS; sizes in core/propinfo.py)."""


def _bowl(k):
    k.cyl(0.55, 0.12, (0, 0, 0.06), "#f8fafc")
    k.cyl(0.6, 0.75, (0, 0, 0.45), "#f8fafc", r2=1.25, sides=32)
    k.cyl(1.17, 0.12, (0, 0, 0.7), "#e63946", r2=1.24, sides=32, bevel=0.0)
    k.torus(1.22, 0.07, (0, 0, 0.84), "#f8fafc")
    k.cyl(1.14, 0.04, (0, 0, 0.82), "#e9a23b", sides=32, rough=0.12, bevel=0.0)


def bowl_broth(k):
    """Instant noodles without the noodles."""
    _bowl(k)
    for x, y in ((0.3, 0.2), (-0.4, 0.35), (0.1, -0.4), (-0.2, -0.1)):
        k.cyl(0.08, 0.03, (x, y, 0.85), "#4fb35c", bevel=0.0, sides=8)


def bowl_full(k):
    _bowl(k)
    for i in range(16):
        k.torus(0.32 + 0.09 * (i % 4), 0.07, (0.32 * ((i % 3) - 1), 0.3 * ((i // 3 % 3) - 1), 0.88 + 0.025 * i), "#ffd45e",
                rot=(10 * ((i % 5) - 2), 12 * ((i % 4) - 1.5), 0))
    for x, y in ((0.7, 0.3), (-0.6, 0.5), (0.2, -0.7), (-0.7, -0.3), (0.5, 0.75)):
        k.cyl(0.09, 0.05, (x, y, 1.12), "#4fb35c", rot=(15, 10, 0), sides=8, bevel=0.0)


def fried_egg(k):
    k.sphere(0.72, (0, 0, 0.08), "#ffffff", scale=(1.0, 0.85, 0.14), rough=0.3)
    k.sphere(0.4, (0.42, 0.25, 0.07), "#ffffff", scale=(1, 1, 0.2), rough=0.3)
    k.sphere(0.3, (0, 0, 0.18), "#ffb400", scale=(1, 1, 0.6), rough=0.15)


def celengan(k):
    """Clay rooster money box."""
    C, D = "#e0562f", "#b63d1e"
    k.sphere(0.95, (0, 0, 0.95), C, scale=(0.9, 1.1, 0.95), rough=0.35)
    k.cyl(0.6, 0.2, (0, 0, 0.1), D)
    k.cyl(0.5, 0.9, (0, 0.62, 1.7), C, r2=0.36, rot=(-18, 0, 0), rough=0.35)
    k.sphere(0.46, (0, 0.8, 2.2), C, rough=0.35)
    for i in range(3):
        k.sphere(0.17, (0, 0.55 + i * 0.22, 2.7 - 0.05 * abs(i - 1)), "#ff2e3f")
    k.cyl(0.16, 0.36, (0, 1.32, 2.15), "#ffc928", r2=0.02, rot=(-90, 0, 0))
    for sx in (-1, 1):
        k.sphere(0.1, (sx * 0.34, 1.05, 2.3), "#111111", rough=0.2)
        k.sphere(0.55, (sx * 0.72, -0.05, 1.0), D, scale=(0.35, 1, 0.75), rough=0.35)
    for i, c in enumerate(("#1f9d62", "#ffc928", "#2456c9")):
        k.box((0.22, 0.3, 1.25), ((i - 1) * 0.25, -1.05, 1.6), c, rot=(28, 0, 0), bevel=0.08)
    k.box((0.5, 0.1, 0.04), (0, -0.2, 1.86), "#3a1208", bevel=0.0)


def moth(k):
    """What lives in an empty wallet. Its wings beat while it has a path."""
    import creatures
    k.sphere(0.16, (0, 0, 0.2), "#8d7f73", scale=(0.8, 1.6, 0.8))
    k.sphere(0.13, (0, 0.28, 0.22), "#b3a597")
    creatures._wings(k, 0.08, 0.05, 0.26, 0.95, 0.7, color="#cbbfae", emit=0.25, tilt=10)


def cash(k):
    for i, rz in enumerate((-12, 0, 12)):
        k.box((1.35, 0.05, 0.62), (0, 0.06 * i, 0.4), "#e2566a", rot=(0, rz, 0), bevel=0.01)
        k.cyl(0.18, 0.03, (0, 0.06 * i + 0.03, 0.4), "#ffd9de", rot=(90, 0, 0), bevel=0.0)


BUILDERS = {f.__name__: f for f in (bowl_broth, bowl_full, fried_egg, celengan, moth, cash)}
