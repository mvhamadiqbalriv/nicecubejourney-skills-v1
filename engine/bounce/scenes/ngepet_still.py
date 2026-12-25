"""Look test for episode 7: pig, Pak RT, the lane, props."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, act as A  # noqa


def build():
    S = anim.Scene("ngepet_still", duration=0.42, set_name="ronda")
    S.no_holes = True
    T = [0, 1]
    u = S.actor("ucup", avatar="kai", x=4.5, y=1.0, yaw=0)
    u.worn = "ucup_ronda"
    u.held = [["senter", -1, 9]]
    A.pose(u, 0.0, {"rarm.swing": 80, "head.turn": 20}, face="blank")

    def cr(style, x, y, z, yaw, s, **piv):
        S.props.append(dict(kind="turkey", style=style, pos=(x, y, z), yaw=yaw, scale=1.0, no_hide=True,
                            path=[(t, x, y, yaw, z, 0.0, s) for t in T], piv={k: [(t,) + v for t in T] for k, v in piv.items()}))
    lib = lambda n, x, y, z=0, yaw=0, s=1.0: S.props.append(dict(kind="lib", prop=n, pos=(x, y, z), yaw=yaw, scale=s))  # noqa
    cr("babi", 0.0, 1.5, 0, 0, 1.0, ng_armR=(50, 0, 0), ng_elR=(50, 0, 0), ng_kompas=(0, 0, 0, 1), ng_mouth=(0, 0, 0, 1, 1, .3))
    cr("pakrt", -7.0, 1.0, 0, 0, 1.0, ng_armR=(45, 0, 0), ng_elR=(50, 0, 0), ng_buku=(0, 0, 0, 1), ng_mouth=(0, 0, 0, 1, 1, .2))
    cr("babi", 14.0, 1.5, 0, 90, 1.0, ng_body=(-72, 0, 0), ng_head=(60, 0, 0), ng_armL=(80, 0, 0), ng_armR=(60, 0, 0))
    lib("kentongan", -0.9, -3.6, 7.0); lib("sarung_bale", 2.4, -6.2, 1.7)
    lib("lilin", -5.8, -5.2, 3.2); lib("api_lilin", -5.8, -5.2, 3.2)
    for i in range(3):
        lib("rekap_%d" % (i + 1), 24.0 + 6 * i, 4.0)
    lib("jemuran", 30.2, -6.0, 6.8); lib("jemuran", 46.7, -6.0, 6.8)
    lib("ayam", 47.0, 0.0, yaw=30); lib("ayam", 43.5, 1.0, yaw=-30); lib("sarung_jalan", 52, 2.0, yaw=60); lib("sendal", 40.5, 3.0)
    lib("sorot", 0.0, 1.5, 2.5)
    C = lambda i, **k: S.cut(i * 0.042, fov=45, **k)  # noqa
    C(0, tx=3.0, ty=-3, tz=4.6, dist=22, az=0, el=2)
    C(1, tx=-2.6, ty=-4, tz=5.4, dist=42, az=0, el=3)
    C(2, tx=0, ty=1.5, tz=3.6, dist=9.5, az=6, el=2)
    C(3, tx=-7, ty=1, tz=3.8, dist=9.5, az=6, el=2)
    C(4, tx=14, ty=1.5, tz=2.4, dist=13, az=10, el=6)
    C(5, tx=24, ty=4, tz=4.7, dist=12, az=0, el=0)
    C(6, tx=33, ty=4, tz=4.7, dist=26, az=0, el=0)
    C(7, tx=47, ty=0, tz=4, dist=24, az=0, el=4)
    C(8, tx=4.5, ty=1.0, tz=2.6, dist=11, az=-20, el=2)
    return S
