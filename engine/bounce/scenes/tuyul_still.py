"""Look test: tuyul, Ucup (standing and in bed), room and props, one frame per camera."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, act as A, use as US  # noqa


def build():
    S = anim.Scene("tuyul_still", duration=0.34, set_name="kamar_kos")
    S.no_holes = True
    u = S.actor("ucup", avatar="kai", x=4.2, y=-0.5, yaw=60)
    u.worn = "ucup"
    u.held = [["cash", 0, 9]]
    A.pose(u, 0.0, {"rarm.swing": 90}, face="shock")
    v = S.actor("tidur", avatar="kai", x=7, y=-7.2, yaw=90)
    v.worn = "ucup"
    US.lie(v, -1.0, 7.6, -7.2, z=2.5, yaw=90, dur=0.1, face="sleep")
    T = [0, 1]
    def ty(x, y, yaw, **piv):
        S.props.append(dict(kind="turkey", style="tuyul", pos=(x, y, 0), yaw=yaw, scale=1.0, no_hide=True,
                            path=[(t, x, y, yaw, 0.0, 0.0, 1.0) for t in T], piv=piv))
    ty(-3, -0.5, -20, ty_armR=[(t, 90, 0, 0) for t in T], ty_wallet=[(t, 0, 0, 0, 1) for t in T], ty_mouth=[(t, 0, 0, 0, 1, 1, .25) for t in T])
    for n, p, z in (("bowl_full", (7.5, 0.8), 1.5), ("fried_egg", (7.5, .8), 2.75), ("celengan", (-7.0, -7.4), 3.15), ("moth", (-3, 2), 5)):
        S.props.append(dict(kind="lib", prop=n, pos=p + (z,), yaw=0))
    S.cut(0.0, tx=0.5, ty=0, tz=4.8, dist=34, az=0, el=4, fov=45)
    S.cut(0.042, tx=-3, ty=-.5, tz=2.6, dist=9, az=-15, el=0, fov=45)
    S.cut(0.084, tx=4.2, ty=-.5, tz=4.0, dist=10, az=35, el=0, fov=45)
    S.cut(0.126, tx=8, ty=-7.2, tz=3.5, dist=15, az=10, el=22, fov=45)
    S.cut(0.168, tx=7.5, ty=.8, tz=2.2, dist=8, az=-10, el=30, fov=45)
    S.cut(0.21, tx=-7, ty=-7.4, tz=4.4, dist=11, az=0, el=8, fov=45)
    S.cut(0.252, tx=-3, ty=-.5, tz=2.6, dist=11, az=60, el=0, fov=45)
    S.cut(0.294, tx=0, ty=-4, tz=5, dist=26, az=0, el=2, fov=45)
    return S
