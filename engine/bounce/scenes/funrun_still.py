"""Look test for episode 5: gende, street, race props."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, act as A  # noqa


def build():
    S = anim.Scene("funrun_still", duration=0.42, set_name="jalan_lari")
    S.no_holes = True
    T = [0, 1]
    u = S.actor("ucup", avatar="kai", x=3, y=8, yaw=0)
    u.worn = "ucup_lari"
    A.pose(u, 0.0, {"rarm.swing": 20}, face="worried")
    g = S.actor("nenek", avatar="grandma", x=-4, y=11, yaw=0)
    g.held = [["tongkat", -1, 9]]
    o = S.actor("ojek", avatar="pizza_guy", x=-5, y=24, yaw=0)
    o.layers.append(lambda a, q: {"root.z": 0.75, "lleg.swing": 70, "rleg.swing": 70, "larm.swing": 60, "rarm.swing": 60})
    def cr(x, y, yaw, **piv):
        S.props.append(dict(kind="turkey", style="gende", pos=(x, y, 0), yaw=yaw, scale=1.0, no_hide=True,
                            path=[(t, x, y, yaw, 0.0, 0.0, 1.0) for t in T], piv={k: [(t,) + v for t in T] for k, v in piv.items()}))
    lib = lambda n, x, y, z=0, yaw=0, s=1.0: S.props.append(dict(kind="lib", prop=n, pos=(x, y, z), yaw=yaw, scale=s))
    cr(-1.5, -4, 0, gd_armL=(-60, 10, 0), gd_armR=(60, -10, 0), gd_legL=(40, 0, 0), gd_legR=(-40, 0, 0))
    cr(4, 60, -15, gd_medal=(0, 0, 0, 1), gd_mouth=(0, 0, 0, 1, 1, .3), gd_browL=(0, -14, 0), gd_browR=(0, 14, 0))
    lib("gapura_start", 0, 0); lib("gapura_finis", 0, 190); lib("pita", 0, 190); lib("motor", -5, 24)
    lib("podium", -4, 100); lib("papan_juara", -4, 97, 11); lib("confetti", -4, 100, 9); lib("medali", 3, 8.75, 5.0); lib("bayangan", 3, 1, 0.06, s=0.8)
    C = lambda i, **k: S.cut(i * 0.042, fov=45, **k)
    C(0, tx=0, ty=6, tz=5, dist=30, az=8, el=4)
    C(1, tx=3, ty=8, tz=3.6, dist=9, az=0, el=2)
    C(2, tx=3.5, ty=8.6, tz=0.6, dist=5, az=20, el=22)
    C(3, tx=0, ty=0, tz=6, dist=24, az=0, el=-4)
    C(4, tx=4, ty=60, tz=8, dist=11, az=-8, el=0)
    C(5, tx=4, ty=60, tz=5.5, dist=26, az=20, el=2)
    C(6, tx=-5, ty=24, tz=3, dist=12, az=50, el=4)
    C(7, tx=-4, ty=100, tz=6, dist=30, az=0, el=2)
    C(8, tx=0, ty=190, tz=7, dist=46, az=-14, el=4)
    return S
