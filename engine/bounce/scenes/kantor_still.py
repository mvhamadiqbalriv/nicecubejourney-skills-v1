"""Look test for episode 10: the office at night, Suster Ngesot, the lift, props."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, act as A  # noqa


def build():
    S = anim.Scene("kantor_still", duration=0.46, set_name="kantor")
    S.no_holes = True
    T = [0, 1]
    u = S.actor("ucup", avatar="kai", x=14, y=-3.9, yaw=0); u.worn = "ucup"
    A.pose(u, 0.0, {"head.nod": 0}, face="blank")
    v = S.actor("ucup2", avatar="kai", x=5, y=1.5, yaw=60); v.worn = "ucup"
    A.pose(v, 0.0, {"rarm.swing": 60}, face="shock")

    def cr(x, y, z, yaw, s=1.0, pitch=0.0, **piv):
        S.props.append(dict(kind="turkey", style="suster", pos=(x, y, z), yaw=yaw, scale=1.0, no_hide=True,
                            path=[(t, x, y, yaw, z, pitch, s) for t in T], piv={k: [(t,) + q for t in T] for k, q in piv.items()}))
    lib = lambda n, x, y, z=0, yaw=0, path=None: S.props.append(dict(kind="lib", prop=n, pos=(x, y, z), yaw=yaw, scale=1.0, **({"path": path} if path else {})))  # noqa
    Mo = (0, 0, 0, 1, 1, .9)
    cr(-14, -4.9, 0, 0, ng_mouth=Mo, ng_body=(-38, 0, 0), ng_head=(30, 0, 0), ng_armL=(110, 25, 0), ng_armR=(110, -25, 0))
    cr(-1.5, 1.5, 0, -60, ng_mouth=(0, 0, 0, 1, 1, .3), ng_body=(-12, 0, 0), ng_armL=(20, 12, 0), ng_armR=(20, -12, 0))
    cr(24, 2, 2.0, -35, ng_mouth=Mo, ng_rok=(0, 0, 180), ng_legL=(18, 0, 0), ng_legR=(28, 0, 0), ng_armL=(165, 20, 0), ng_armR=(165, -20, 0))
    lib("kursi_kantor", 24, 2, 0, -35)
    cr(240, 1, 0, 180, ng_body=(-30, 0, 0), ng_armR=(120, 0, 0))
    for x, n in ((-14, "pintu_lift"), (200, "pintu_1997"), (240, "pintu_2007"), (280, "pintu_2017")):
        for s in (-1, 1):
            lib(n, x + s * (2.55 if x == -14 else 1.56), -6.35)
    lib("dispenser", 3, -5); lib("galon", 3, -5, 3.3); lib("papan_licin", 8.5, 3); lib("kertas", 20, -2); lib("robot_pel", 29, 4, 0, -30); lib("layar_telat", 38, -4.6, 5.7)
    lib("lampu_merah", -14, -5.6, 11.9)
    C = lambda i, **k: S.cut(i * 0.042, fov=45, **k)  # noqa
    C(0, tx=-14, ty=-4, tz=4.2, dist=15, az=0, el=3)
    C(1, tx=-14, ty=-4, tz=4.2, dist=15, az=0, el=3)
    C(2, tx=-12, ty=-2, tz=6.0, dist=28, az=8, el=3)
    C(3, tx=14, ty=-3, tz=5.4, dist=16, az=0, el=2)
    C(4, tx=1.6, ty=1, tz=4.4, dist=24, az=0, el=2)
    C(5, tx=-1.5, ty=1.5, tz=2.8, dist=10, az=-35, el=2)
    C(6, tx=24, ty=1, tz=5.0, dist=22, az=0, el=2)
    C(7, tx=38, ty=-4, tz=5.0, dist=20, az=0, el=2)
    C(8, tx=200, ty=-4, tz=6.4, dist=24, az=0, el=2)
    C(9, tx=240, ty=-4, tz=6.4, dist=24, az=0, el=2)
    C(10, tx=280, ty=-4, tz=6.4, dist=24, az=0, el=2)
    return S
