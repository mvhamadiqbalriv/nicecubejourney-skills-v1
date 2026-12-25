"""Look test for episode 3: kuntilanak, pocong, cars, bus, sky queue, sign."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, act as A  # noqa


def build():
    S = anim.Scene("macet_still", duration=0.42, set_name="tol")
    S.no_holes = True
    u = S.actor("ucup", avatar="kai", x=3.4, y=3, yaw=40)
    u.worn = "ucup"
    A.pose(u, 0.0, {"rarm.swing": 90}, face="shock")
    T = [0, 1]
    def cr(style, x, y, z, yaw, **piv):
        S.props.append(dict(kind="turkey", style=style, pos=(x, y, z), yaw=yaw, scale=1.0, no_hide=True,
                            path=[(t, x, y, yaw, z, 0.0, 1.0) for t in T], piv=piv))
    lib = lambda n, x, y, z=0, yaw=180: S.props.append(dict(kind="lib", prop=n, pos=(x, y, z), yaw=yaw))
    cr("kunti", -3, 3, 0.5, -20, ku_tas=[(t, 0, 0, 0, 1) for t in T], ku_mouth=[(t, 0, 0, 0, 1, 1, .2) for t in T], ku_armR=[(t, 90, 0, 0) for t in T])
    lib("mobil_ucup", 0, -7); lib("mobil_merah", 11, -5); lib("mobil_biru", -11, -9)
    lib("macet_depan", 0, -22); lib("macet_belakang", 0, 40); lib("bus_basuri", -11, 34)
    lib("papan_spbu", 24, -14, yaw=-10)
    for i, s in enumerate(("pocong", "tuyul", "kunti", "pocong")):
        cr(s, 9 - i * 7, -60, 60.0, 90)
        lib("awan", 9 - i * 7, -60, 60.0, yaw=90)
    C = lambda i, **k: S.cut(i * 0.042, fov=45, **k)
    C(0, tx=0, ty=0, tz=6, dist=34, az=0, el=6)
    C(1, tx=-3, ty=3, tz=3.4, dist=9.5, az=-15, el=0)
    C(2, tx=-3, ty=3, tz=3.4, dist=11, az=50, el=0)
    C(3, tx=3.4, ty=3, tz=4.2, dist=10, az=30, el=0)
    C(4, tx=-9, ty=20, tz=6.5, dist=22, az=165, el=2)
    C(5, tx=0, ty=-60, tz=62, dist=36, az=0, el=-6)
    C(6, tx=0, ty=-30, tz=2, dist=70, az=0, el=22)
    C(7, tx=24, ty=-14, tz=9, dist=30, az=0, el=0)
    C(8, tx=0, ty=-4, tz=3.4, dist=24, az=50, el=4)
    return S
