"""Look test for episode 6: jinn, phone, kitchen by day and night, inside the teapot, props."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, act as A  # noqa


def build():
    S = anim.Scene("jin_still", duration=0.38, set_name="dapur")
    S.no_holes = True
    T = [0, 1]
    u = S.actor("ucup", avatar="kai", x=2.8, y=0.8, yaw=0)
    u.worn = "ucup"
    u.held = [["hp", -1, 9]]
    A.pose(u, 0.0, {"rarm.swing": 80, "head.turn": 20}, face="blank")

    def cr(style, x, y, z, yaw, s, **piv):
        S.props.append(dict(kind="turkey", style=style, pos=(x, y, z), yaw=yaw, scale=1.0, no_hide=True,
                            path=[(t, x, y, yaw, z, 0.0, s) for t in T], piv={k: [(t,) + v for t in T] for k, v in piv.items()}))
    lib = lambda n, x, y, z=0, yaw=0, s=1.0: S.props.append(dict(kind="lib", prop=n, pos=(x, y, z), yaw=yaw, scale=s))  # noqa
    cr("jin", -1.8, 0.4, 5.2, 0, 0.95, jn_armL=(20, 40, 0), jn_armR=(20, -40, 0), jn_elL=(60, 0, 0), jn_elR=(60, 0, 0), jn_mouth=(0, 0, 0, 1, 1, 1))
    cr("jin", 97.5, 0, 0, 0, 0.55, jn_f0=(0, 0, 0, 1), jn_tearL=(0, 0, 0, 1), jn_tearR=(0, 0, 0, 1), jn_armR=(50, 0, 0), jn_elR=(60, 0, 0), jn_hp=(0, 0, 0, 1))
    cr("jin", 200, -1.0, 0.6, 0, 0.55)
    cr("hape", 102.5, 0, 0, 0, 1.0, hp_mouth=(0, 0, 0, 1, 1, .001))
    lib("cahaya_hp", 97.0, 2.2, 4)
    lib("teko", -1.8, 0.4, 3.0); lib("tutup_teko", -4.0, 1.0, 3.0); lib("nasgor", 0.2, 1.0, 3.0, s=0.6); lib("istana", 3.0, -3.5, 7.5, s=0.9)
    for i, n in enumerate("abca"):
        lib("panci_" + n, -7.6 + 2.0 * i, -7.4, 10.6)
    lib("teko", 104.5, 1, 0, s=1.5); lib("kursi_kecil", 202.4, -1.2)
    C = lambda i, **k: S.cut(i * 0.042, fov=45, **k)  # noqa
    C(0, tx=0.2, ty=0, tz=7.6, dist=23, az=0, el=-6)
    C(1, tx=-1.8, ty=0.4, tz=12, dist=12, az=8, el=0)
    C(2, tx=-1.8, ty=0.4, tz=4.2, dist=7, az=10, el=6)
    C(3, tx=0.5, ty=0, tz=6.5, dist=32, az=0, el=2)
    C(4, tx=100, ty=0, tz=4, dist=19, az=0, el=2)
    C(5, tx=97.5, ty=0, tz=4, dist=9, az=0, el=0)
    C(6, tx=200.4, ty=0, tz=3.4, dist=13, az=0, el=2)
    C(7, tx=2.8, ty=0.8, tz=4, dist=10, az=30, el=2)
    C(8, tx=0.2, ty=1.0, tz=3.4, dist=5, az=0, el=18)
    return S
