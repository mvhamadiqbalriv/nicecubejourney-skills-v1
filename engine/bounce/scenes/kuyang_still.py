"""Look test for episode 9: Kuyang, her body, the gym, the two floors, the street, props."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, act as A  # noqa


def build():
    S = anim.Scene("kuyang_still", duration=0.46, set_name="gym")
    S.no_holes = True
    T = [0, 1]
    u = S.actor("ucup", avatar="kai", x=-8.0, y=-1.4, yaw=20)
    u.worn = "ucup"
    A.pose(u, 0.0, {"head.nod": -10}, face="blank")

    def cr(style, x, y, z, yaw, s, pitch=0.0, **piv):
        S.props.append(dict(kind="turkey", style=style, pos=(x, y, z), yaw=yaw, scale=1.0, no_hide=True,
                            path=[(t, x, y, yaw, z, pitch, s) for t in T], piv={k: [(t,) + v for t in T] for k, v in piv.items()}))
    lib = lambda n, x, y, z=0, yaw=0, s=1.0, path=None: S.props.append(dict(kind="lib", prop=n, pos=(x, y, z), yaw=yaw, scale=s, **({"path": path} if path else {})))  # noqa
    M = (0, 0, 0, 1, 1, .6)
    cr("kuyang", 3.6, -1.0, 3.6, 0, 1.1, ng_mouth=M, ng_pony=(110, 0, 0), ng_ekor1=(-20, 0, 0))
    cr("kuyang", 12, 2.0, 3.6, 25, 1.1, ng_mouth=M, ng_pony=(0, 60, 0), ng_hp=(0, 0, 0, 1))
    cr("badan", -1.5, 1.0, 0, 0, 1.0, ng_armR=(90, 0, 0), ng_buku=(0, 0, 0, 1)); cr("kuyang", -1.5, 1.0, 3.6, 180, 1.0, ng_pony=(110, 0, 0))
    cr("badan", 202.4, -2.3, 2.3, 90, 1.0, 74.0, ng_armL=(60, 20, 0), ng_armR=(150, 0, 0), ng_hp=(0, 0, 0, 1))
    cr("badan", 330, 1, 0, -90, 1.0, ng_armR=(60, 0, 0), ng_sendal=(0, 0, 0, 1))
    lib("samsak", .5, -3, 13, 90, path=[(t, .5, -3, 90, 13, 20.0, 1.0) for t in T])
    lib("timbangan", 7, 4); lib("angka_4kg", 7, 2.98, 4.9); lib("jarum_timbang", 7, 3.1, 7.4, path=[(t, 7, 3.1, 90, 7.4, 60.0, 1.0) for t in T])
    lib("speaker", 34, 3); lib("hp_vc", 37, 3); lib("uang", 39, 4, 2); lib("garis_lari", 18.5, -1, .86)
    lib("bingkai_hp", 200, 7.0, 3.2)
    C = lambda i, **k: S.cut(i * 0.042, fov=45, **k)  # noqa
    C(0, tx=-2.0, ty=-1, tz=7.4, dist=28, az=0, el=2)
    C(1, tx=-2.0, ty=-1, tz=7.4, dist=28, az=0, el=2)
    C(2, tx=3.6, ty=-1, tz=4.6, dist=11, az=6, el=2)
    C(3, tx=12, ty=2, tz=5.0, dist=14, az=0, el=2)
    C(4, tx=-1.5, ty=1, tz=3.4, dist=15, az=0, el=2)
    C(5, tx=200, ty=-2, tz=10.4, dist=29, az=0, el=2)
    C(6, tx=200, ty=-2, tz=3.4, dist=14, az=0, el=2)
    C(7, tx=200, ty=-2, tz=3.2, dist=14, az=0, el=0)
    C(8, tx=330, ty=1, tz=5.4, dist=24, az=0, el=2)
    C(9, tx=7, ty=3, tz=5.4, dist=16, az=0, el=2)
    C(10, tx=26, ty=-1, tz=6.4, dist=34, az=0, el=2)
    return S
