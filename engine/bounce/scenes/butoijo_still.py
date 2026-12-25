"""Look test for episode 8: Buto Ijo, Timun Mas, the bakery, props."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, act as A  # noqa


def build():
    S = anim.Scene("butoijo_still", duration=0.42, set_name="toko_roti")
    S.no_holes = True
    T = [0, 1]
    u = S.actor("ucup", avatar="kai", x=2.0, y=-1.5, yaw=20)
    u.worn = "ucup"
    A.pose(u, 0.0, {"head.nod": -10}, face="blank")

    def cr(style, x, y, z, yaw, s, **piv):
        S.props.append(dict(kind="turkey", style=style, pos=(x, y, z), yaw=yaw, scale=1.0, no_hide=True,
                            path=[(t, x, y, yaw, z, 0.0, s) for t in T], piv={k: [(t,) + v for t in T] for k, v in piv.items()}))
    lib = lambda n, x, y, z=0, yaw=0, s=1.0: S.props.append(dict(kind="lib", prop=n, pos=(x, y, z), yaw=yaw, scale=s))  # noqa
    cr("buto", 9.5, -1.0, 0, 10, 2.0, ng_armR=(50, 0, 0), ng_elR=(60, 0, 0), ng_hp=(0, 0, 0, 1), ng_mouth=(0, 0, 0, 1, 1, .4))
    cr("kasir", -4.0, -7.4, 0.6, 0, 1.0, ng_armR=(30, 0, 0), ng_elR=(60, 0, 0), ng_hp=(0, 0, 0, 1), ng_mouth=(0, 0, 0, 1, 1, .5))
    cr("kasir", 40.0, 2, 0, 0, 1.0, ng_armR=(30, 0, 0), ng_elR=(60, 0, 0), ng_sendal=(0, 0, 0, 1), ng_mouth=(0, 0, 0, 1, 1, .2))
    cr("kasir", 44.0, 2, 0, 0, 1.0, ng_armR=(30, 0, 0), ng_elR=(60, 0, 0), ng_buku=(0, 0, 0, 1), ng_mouth=(0, 0, 0, 1, 1, .2))
    lib("buku_dongeng", 140, -6); cr("buto", 140, 0, 2.0, 0, 2.0, ng_buku=(0, 0, 0, 1), ng_armL=(0, 70, 0), ng_armR=(0, -70, 0), ng_mouth=(0, 0, 0, 1, 1, .8))
    lib("ombak_2", 140, -2.6, 5.0); lib("ombak_1", 141, 7.0, 3.0); lib("garam_lempar", 147, 1, 20)
    lib("lubang_buto", 74, 0); lib("tiang_bengkok", 84, 0); lib("tiang_lurus", 96, 0)
    lib("roti_asin", 55, 4, 2); lib("roti_polos", 57.5, 4, 2); lib("garam_butir", 55, 4, 4); lib("papan_nama", 57, 4, 5); lib("sikat_gigi", 59, 4, 3.5)
    C = lambda i, **k: S.cut(i * 0.042, fov=45, **k)  # noqa
    C(0, tx=3.0, ty=-3, tz=7.6, dist=40, az=0, el=2)
    C(1, tx=3.0, ty=-3, tz=7.6, dist=40, az=0, el=2)
    C(2, tx=9.5, ty=0, tz=10.5, dist=19, az=6, el=2)
    C(3, tx=-4, ty=-7, tz=4.6, dist=12, az=4, el=2)
    C(4, tx=42, ty=2, tz=3.4, dist=16, az=0, el=2)
    C(5, tx=140, ty=0, tz=12.0, dist=48, az=0, el=2)
    C(6, tx=74, ty=0, tz=7.0, dist=34, az=0, el=4)
    C(7, tx=88, ty=0, tz=8.0, dist=50, az=0, el=2)
    C(8, tx=57, ty=4, tz=3.6, dist=14, az=0, el=14)
    return S
