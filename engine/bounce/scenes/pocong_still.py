"""Look test for episode 4: poci, rooftop, props, fireworks."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, act as A, sit as SI  # noqa


def build():
    S = anim.Scene("pocong_still", duration=0.42, set_name="rooftop")
    S.no_holes = True
    T = [0, 1]
    u = S.actor("ucup", avatar="kai", x=1.0, y=2, yaw=70)
    u.worn = "ucup"
    u.held = [["kembang_tangan", 0, 9]]
    A.pose(u, 0.0, {"rarm.swing": 125}, face="joy")
    def cr(x, y, z, yaw, **piv):
        S.props.append(dict(kind="turkey", style="poci", pos=(x, y, z), yaw=yaw, scale=1.0, no_hide=True,
                            path=[(t, x, y, yaw, z, 0.0, 1.0) for t in T], piv={k: [(t,) + v for t in T] for k, v in piv.items()}))
    lib = lambda n, x, y, z=0, yaw=0, s=1.0: S.props.append(dict(kind="lib", prop=n, pos=(x, y, z), yaw=yaw, scale=s))
    on, off = (0, 0, 0, 1), (0, 0, 0, 0.001)
    cr(-2.3, 2, 0, 150, pc_spark4=on)
    cr(-7, 3, 0, -10, pc_spark1=on, pc_sb2=off, pc_sb3=off, pc_sb4=off, pc_mouth=(0, 0, 0, 1, 1, .3))
    cr(-12, 3, 0, 10, pc_armL=(120, -20, 0, 1), pc_armR=(120, 20, 0, 1), pc_tali=off, pc_gosong=on, pc_roket=on, **{"pc_sb%d" % i: off for i in range(5)})
    cr(0, -40, 30, 0, pc_armL=(170, -20, 0, 1), pc_armR=(170, 20, 0, 1), pc_payung=on, pc_roket=on)
    lib("panggangan", 6, -3); lib("jagung_bakar", 5.4, -3, 2.3); lib("jagung_bakar", 6.4, -3, 2.3); lib("bangku", 0, -5)
    lib("api_pocong", 0, -70, 34, s=1.3); lib("api_merah", -20, -80, 40); lib("api_biru", 20, -80, 46); lib("angka_3", 0, -60, -14)
    C = lambda i, **k: S.cut(i * 0.042, fov=45, **k)
    C(0, tx=0, ty=0, tz=5, dist=30, az=0, el=4)
    C(1, tx=-1.6, ty=2, tz=5, dist=11, az=5, el=2)
    C(2, tx=-7, ty=3, tz=3.4, dist=9, az=-10, el=0)
    C(3, tx=-12, ty=3, tz=3.4, dist=10, az=10, el=0)
    C(4, tx=6, ty=-3, tz=3, dist=14, az=-10, el=18)
    C(5, tx=0, ty=-40, tz=34, dist=24, az=10, el=-4)
    C(6, tx=0, ty=-70, tz=36, dist=80, az=0, el=-12)
    C(7, tx=0, ty=-60, tz=-14, dist=40, az=0, el=6)
    C(8, tx=0, ty=0, tz=4, dist=30, az=-30, el=10)
    return S
