"""Look test: the ondel-ondel and Ucup under the tree, front and side, one frame per camera."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, act as A  # noqa


def build():
    S = anim.Scene("ondel_still", duration=0.25, set_name="kampung")
    S.no_holes = True
    u = S.actor("ucup", avatar="kai", x=-3.0, y=0.0, yaw=-25)
    u.worn = "ucup"
    u.held = [["mango", 0, 9]]
    A.pose(u, 0.0, {"rarm.swing": 90}, face="grin")
    T = [0, 1]
    S.props.append(dict(kind="turkey", style="ondel", pos=(8.0, 0, 0), yaw=0, scale=1.0, no_hide=True,
                        path=[(t, 8.0, 0.0, 15.0, 0.0, 0.0, 1.0) for t in T], piv={"oo_jaw": [(t, -22, 0, 0) for t in T],
                        "oo_armR": [(t, 60, -10, 0) for t in T]}))
    for i in range(8):
        S.props.append(dict(kind="lib", prop="mango", pos=(-6 + i * 1.6, -2.4 - (i % 3), 9.0 + (i % 2)), yaw=i * 40, scale=1.25))
    S.cut(0.0, tx=2.0, ty=0, tz=7.0, dist=36, az=0, el=2, fov=45)
    S.cut(0.042, tx=8.0, ty=0, tz=9.8, dist=14, az=-12, el=-2, fov=45)
    S.cut(0.084, tx=-3.0, ty=0, tz=4.0, dist=10, az=-10, el=0, fov=45)
    S.cut(0.126, tx=0.0, ty=0, tz=6.0, dist=34, az=-65, el=3, fov=45)
    S.cut(0.168, tx=0.0, ty=0, tz=6.0, dist=34, az=65, el=3, fov=45)
    S.cut(0.21, tx=8.0, ty=0, tz=6.0, dist=30, az=155, el=5, fov=45)
    return S
