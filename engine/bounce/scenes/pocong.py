"""Pocong Dikira Petasan: on New Year's Eve Ucup lights a "giant firecracker" that turns out to be a pocong's topknot.

The audience sees the fuse burn down (channel "fuse", 5 segments) while the two
talk about resolutions. Trend: New Year, resolutions, "fireworks yes, firecrackers no". Borrowed clip: awkward cricket.
"""
import math
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import act as A, walk as W, jump as J  # noqa
from komedi import Show, Puppet, DOWN, FPS, frame  # noqa

REST = dict(x=-1.7, y=0.0, z=0.0, yaw=180.0, lean=0.0, roll=0.0, nod=0.0, tilt=0.0, turn=0.0, jaw=0.0, brow=0.0, px=0.0, pz=0.0, pup=1.0,
            lid=1.0, hx=0.0, aL=0.0, aR=0.0, oL=12.0, oR=12.0, fuse=5.0, lit=0.0, free=0.0, soot=0.0, chute=0.0, flame=0.0)


def rig(b, n):
    T, R = [i / FPS for i in range(n)], range(n)
    on = lambda v: 1.0 if v else 0.001  # noqa
    sw = lambda c, i: on(b[c][i] > 0.5)  # noqa
    piv = {"pc_body": [(T[i], -b["lean"][i], b["roll"][i], 0) for i in R],
           "pc_head": [(T[i], b["nod"][i] + 0.4 * b["lean"][i], b["tilt"][i], b["turn"][i]) for i in R],
           "pc_mouth": [(T[i], 0, 0, 0, 1.0 - 0.2 * min(1.0, b["jaw"][i]), 1, 0.15 + 1.15 * max(0.0, b["jaw"][i])) for i in R],
           "pc_hidung": [(T[i], 0, b["hx"][i], 0.6 * b["hx"][i]) for i in R],
           "pc_armL": [(T[i], b["aL"][i], b["oL"][i], 0, sw("free", i)) for i in R], "pc_armR": [(T[i], b["aR"][i], -b["oR"][i], 0, sw("free", i)) for i in R],
           "pc_tali": [(T[i], 0, 0, 0, on(b["free"][i] <= 0.5)) for i in R], "pc_gosong": [(T[i], 0, 0, 0, sw("soot", i)) for i in R],
           "pc_payung": [(T[i], 4 * math.sin(T[i] * 5), 4 * math.sin(T[i] * 4), 0, sw("chute", i)) for i in R],
           "pc_roket": [(T[i], 0, 0, 40 * i, (0.85 + 0.3 * (i % 2)) * b["flame"][i] or 0.001) for i in R],
           "pc_browL": [(T[i], 0, b["brow"][i], 0) for i in R], "pc_browR": [(T[i], 0, -b["brow"][i], 0) for i in R]}
    for s in "LR":
        piv["pc_pup" + s] = [(T[i], b["pz"][i], 0, b["px"][i], b["pup"][i], 1.0, b["pup"][i]) for i in R]
        piv["pc_lid" + s] = [(T[i], 0, 0, 0, 1, 1, max(0.001, min(1.0, b["lid"][i]))) for i in R]
    for j in range(5):
        piv["pc_sb%d" % j] = [(T[i], 0, 0, 0, on(b["fuse"][i] > j + 0.02)) for i in R]
        piv["pc_spark%d" % j] = [(T[i], 0, 70 * i, 50 * i, (0.75 + 0.45 * ((i * 7) % 5) / 4) if b["lit"][i] > 0.5 and math.ceil(b["fuse"][i] - 0.02) - 1 == j else 0.001) for i in R]
    return piv


def build():
    H = Show("pocong", "rooftop")
    S, cam, cue, say, mark, BEAT = H.S, H.cam, H.cue, H.say, H.mark, H.beat
    U = S.actor("ucup", avatar="kai", x=1.6, y=0.0, yaw=82)
    U.worn = "ucup"
    P = Puppet("poci", REST, rig, raw=("fuse", "lit", "free", "soot", "chute", "flame"))

    def lib(prop, pos, yaw=0.0, path=None, vis=None, scale=1.0):
        S.props.append(dict(kind="lib", prop=prop, pos=pos, yaw=yaw, scale=scale, **({"path": path} if path else {}), **({"vis": vis} if vis else {})))

    def fw(t, x, y, z, color, size=1.0, gain=0.5, hold=0.85):
        """One firework: opens fast, sinks a little, flickers out."""
        K = [(0.0, x, y, 0.0, z, 0.0, 0.02), (t, x, y, 0.0, z, 0.0, 0.03 * size)]
        for i in range(1, 9):
            K.append((t + i * 0.045, x, y, 4.0 * i, z, 0.0, size * (1 - (1 - i / 8) ** 3)))
        K.append((t + hold + 0.3, x, y, 40.0, z - 1.6, 0.0, size * 1.05))
        e = t + hold
        lib("api_" + color, (x, y, z), 0.0, K, [(0.0, False), (t, True), (e, False), (e + 2 / FPS, True), (e + 3 / FPS, False), (e + 5 / FPS, True), (e + 6 / FPS, False)])
        if gain:
            cue(t, "band:letusan", gain)

    def hopto(t0, x, y, n, per=0.3, h=1.0):
        """A pocong only moves by hopping."""
        x0, y0 = P.target("x", t0), P.target("y", t0)
        for i in range(n):
            a, u = t0 + i * per, (i + 1) / n
            P.to(a + 0.04, per - 0.08, x=x0 + (x - x0) * u, y=y0 + (y - y0) * u)
            P.layer("z", a, a + per, lambda q, a=a: h * math.sin(math.pi * (q - a) / per), fade=0.01)
            P.to(a, 0.05, lean=10)
            P.to(a + per - 0.06, 0.06, lean=-4)
            cue(a + per, "bodyfall_%d" % (i % 3), 0.5)
        P.to(t0 + n * per, 0.1, lean=0)
        return t0 + n * per

    cue(0.0, "amb_night", 0.25)
    lib("panggangan", (6.6, -3.0, 0.0))
    lib("bangku", (2.6, -6.4, 0.0), scale=0.75)
    # ---------------------------------------------------------------- 1. the sparkler touches the fuse
    U.held = [["kembang_tangan", -1.0, 0.0]]
    A.pose(U, 0.0, dict(DOWN, **{"rarm.swing": 112, "rarm.raise": 2, "larm.raise": 24, "torso.pitch": 4}), face="joy")
    A.pose(U, 0.03, {"rarm.swing": 90})
    U.layers.append(lambda a, q: {"root.x": -1.5, "root.y": -0.2, "root.z": 1.35} if q < frame(0.72) - 0.001 else {})
    P.to(0.2, 0.01, lit=1)
    P.to(0.2, 3.0, fuse=4.6)
    cam(0.0, -1.5, 6.1, 5.4, 4.0, el=2.0, push=-0.42, dur=0.6, orbit=6)
    cue(0.02, "whoosh_0", 0.6)
    cue(0.2, "fire", 0.5)
    for i in range(3):
        fw(0.5 + 0.75 * i, (-26, 24, 2)[i], -120.0, (34, 42, 50)[i], ("biru", "merah", "emas")[i], 0.9, 0.22)
    t = frame(0.72)
    cam(t, 0.1, 4.6, 21.0, 4.0, el=1.0, push=0.16, dur=2.0, orbit=8)
    A.pose(U, t - 0.02, {"rarm.swing": 125})
    A.pose(U, t + 0.45, {"rarm.swing": 60, "rarm.raise": 30, "larm.swing": 40, "larm.raise": 40})
    J.hop(U, t + 0.75, height=0.9, scene=S, arms=0.0)
    t = say(U, "u1", 0.62, "happy", "joy")
    # ---------------------------------------------------------------- 2. it turns round. it has a face.
    t = frame(t)
    mark["turn"] = t
    U.held[0][2] = t
    cam(t, -1.7, 4.2, 9.6, -24.0, el=1.0, push=0.14, dur=2.2, orbit=5)
    P.to(t + 0.02, 0.62, yaw=326)
    cue(t + 0.05, "creak", 0.5)
    P.to(t + 0.62, 0.1, lid=0.36)
    cue(t + 0.62, "ui_pop_1", 0.5)
    cue(t + 0.2, "sizzle", 0.4)
    A.pose(U, t, dict(DOWN), face="blank")
    t = say(P, "p1", t + 0.72, power=0.8)
    t = frame(t - 0.05)                                                          # nobody says anything
    mark["cricket"] = t
    cam(t, 0.0, 4.4, 19.0, 0.0, el=1.0, push=0.05, dur=1.2, orbit=1)
    cue(t + 0.02, "viral:jangkrik_pendek", 1.0)
    P.to(t + 0.5, 0.05, lid=1.0)
    P.to(t + 0.58, 0.06, lid=0.36)
    U.face(t, "blank")
    # ---------------------------------------------------------------- 3. "petasan bisa ngomong?!"
    t = frame(t + 1.15)
    A.pose(U, t - 0.05, dict(DOWN, **{"head.tilt": 14, "larm.raise": 18, "rarm.raise": 18}))
    cam(t, 1.6, 4.4, 9.4, 40.0, el=0.0, push=0.12, dur=1.6)
    t = say(U, "u2", t + 0.03, "blank", "talk")
    # ---------------------------------------------------------------- 4. "gue pocong"
    t = frame(t)
    cam(t, -1.7, 4.1, 8.2, -30.0, el=0.0, push=0.1, dur=2.2, orbit=3)
    P.to(t, 0.1, lid=0.42)
    P.to(t + 0.1, 5.0, fuse=3.6)
    t = say(P, "p2", t + 0.02, power=0.7)
    P.to(t - 0.3, 0.1, nod=-5)
    # ---------------------------------------------------------------- 5. "oh, kirain... POCONG?!"
    t = frame(t)
    mark["scare"] = t
    A.pose(U, t - 0.05, dict(DOWN, **{"rarm.swing": 30, "rarm.raise": 16}))
    U.layers.append(lambda a, q, t=t: {"head.nod": -7 * math.sin((q - t) * 12)} if t < q < t + 1.0 else {})
    cam(t, 1.6, 4.5, 10.5, 40.0, el=0.0, push=0.05, dur=1.4, orbit=2)
    x = frame(t + 0.03 + H.sub("u3", 1) - 0.05)
    e = say(U, "u3", t + 0.03, "happy", "talk", late=(1, "shock", "scream"))
    c = cam(x, 1.6, 4.6, 7.4, 40.0, el=-2.0, push=0.06, dur=0.8, crash=0.6)
    H.shake(c, x, x + 0.5, 0.012)
    mark["pocong"] = x
    A.pose(U, x, {"larm.swing": 78, "larm.raise": 40, "rarm.swing": 20, "rarm.raise": 62, "torso.pitch": -10, "head.tilt": 0})
    H.tremble(U, x, e, 3.2)
    # ---------------------------------------------------------------- 6. behind the grill. hop, hop, hop.
    t = frame(e)
    mark["hide"] = t
    H.put(U, t, x=6.6, y=-5.0, yaw=35.0)
    A.pose(U, t - 0.02, dict(DOWN, **{"torso.pitch": 16, "head.nod": 8, "larm.swing": 40, "rarm.swing": 40}), face="shock")
    H.tremble(U, t, t + 2.9, 1.8)
    for i, x0 in enumerate((5.7, 6.6, 7.5)):
        path = [(0.0, x0, -3.0, 0.0, 2.3, 0.0, 1.0)]
        path = path if i else path
        mark.setdefault("corn", []).append((x0, path))
    P.to(t - 0.01, 0.01, x=-3.2, y=-1.0, yaw=310, lean=0, nod=0)
    cam(t, 1.9, 4.6, 26.0, 0.0, el=5.0, ty=-2.0, push=0.12, dur=1.2, orbit=6)
    hopto(t + 0.03, 2.2, -0.6, 3)
    a = t + 0.12
    x = frame(a + H.sub("p3", 1) - 0.08)
    cam(x, 2.2, 4.0, 9.4, -26.0, el=0.0, ty=-0.6, push=0.12, dur=2.0, orbit=4)
    P.to(x + 0.6, 0.1, tilt=9, brow=-8)
    t = say(P, "p3", a, power=0.75)
    # ---------------------------------------------------------------- 7. on the edge of the roof
    t = frame(t)
    mark["bench"] = t
    H.put(U, t, x=2.2, y=-6.0, yaw=18.0)
    s1 = [0.0]
    U.layers.append(lambda a, q, t=t: {"root.z": 1.25, "lleg.swing": 88, "rleg.swing": 88} if t - 0.001 <= q < s1[0] - 0.001 else {})
    A.pose(U, t - 0.02, dict(DOWN, **{"larm.raise": 14, "rarm.raise": 14, "head.nod": -8}), face="happy")
    P.to(t - 0.01, 0.01, x=-1.6, y=-5.4, yaw=350, tilt=0, brow=0)
    P.to(t, 0.1, nod=8, lid=0.2)
    fw(t + 0.15, 16.0, -120.0, 40.0, "hijau", 1.0, 0.25)
    fw(t + 0.9, -20.0, -120.0, 48.0, "emas", 1.0, 0.25)
    cam(t, 0.3, 5.0, 20.0, 0.0, el=-1.0, ty=-5.8, push=0.12, dur=1.8, orbit=8)
    A.pose(U, t + 0.5, {"head.turn": 40, "head.nod": 0})
    t = say(U, "u4", t + 0.45, "happy", "talk") + 0.05
    # ---------------------------------------------------------------- 8. two hundred years of itching
    t = frame(t)
    mark["sad"] = t
    s1[0] = t
    P.to(t - 0.02, 0.05, nod=0, lid=0.25, brow=-12, yaw=338)
    cam(t, -1.6, 4.0, 8.4, -14.0, el=0.0, ty=-5.4, push=0.1, dur=1.4, orbit=3)
    a = t + 0.05
    e = a + H.dur("p4")
    P.layer("hx", a + 0.2, e + 0.3, lambda q: 22 * math.sin(q * 24) * (math.sin(q * 3.1) > -0.2))
    P.to(a + 0.3, 0.1, px=10, pz=-20)
    x = frame(a + H.sub("p4", 1) - 0.1)
    P.layer("roll", x, e, lambda q: 7 * math.sin(q * 13))                          # wriggling does not help
    P.layer("tilt", x, e, lambda q: -9 * math.sin(q * 13 + 0.6))
    cam(x, -1.6, 4.0, 11.5, -6.0, el=2.0, ty=-5.4, push=0.24, dur=1.9, orbit=4)
    P.to(x, 0.2, lid=0.1, brow=-22, px=0, pz=0)
    P.to(x, 4.0, fuse=2.3)
    say(P, "p4", a, power=0.8)
    # ---------------------------------------------------------------- 9. the corn cob
    t = frame(e)
    H.put(U, t, x=1.55, y=-4.9, yaw=80.0)
    U.held.append(["jagung", t, 0.0])
    U.face(t - 0.05, "worried")
    A.pose(U, t - 0.02, dict(DOWN, **{"rarm.swing": 50, "rarm.raise": 12, "head.tilt": 8}))
    cam(t, 1.55, 4.5, 9.6, 38.0, el=0.0, ty=-4.9, push=0.08, dur=1.0)
    a = t + 0.03
    x = frame(a + H.sub("u5", 1) - 0.05)
    P.to(x - 0.02, 0.02, x=-1.75, y=-3.9, yaw=316, tilt=0, roll=0)
    H.put(U, x, x=0.8, y=-4.4, yaw=80.0)
    cam(x, -0.3, 4.3, 13.5, 6.0, el=1.0, ty=-4.1, push=0.2, dur=2.4, orbit=-6)
    A.pose(U, x - 0.1, {"rarm.swing": 92, "rarm.raise": -4, "head.tilt": 0, "torso.pitch": 6})
    e = say(U, "u5", a, "happy", "talk")
    U.layers.append(lambda _a, q, x=x, e=e: {"rarm.swing": 9 * math.sin(q * 30)} if x + 0.15 < q < e + 0.05 else {})
    P.to(x + 0.3, 0.15, lid=1.0, brow=-6, jaw=0.3, nod=6)
    P.layer("tilt", x + 0.3, e, lambda q: 5 * math.sin(q * 15))
    P.layer("hx", x + 0.2, e, lambda q: 18 * math.sin(q * 30))
    for i in range(6):
        cue(x + 0.25 + i * 0.3, "ui_scratch_%d" % (i % 5), 0.3)
    cue(x + 0.4, "twinkle", 0.4)
    # ---------------------------------------------------------------- 10. the fuse
    t = frame(e)
    mark["fuse"] = t
    P.to(t - 0.02, 0.02, fuse=1.7)
    P.to(t, 0.08, lid=0.0, jaw=0.0, nod=0, brow=-20, pup=0.75, yaw=330)
    P.to(t + 0.6, 0.3, pz=26)
    A.pose(U, t - 0.02, dict(DOWN))
    a = t + 0.05
    cam(t, -1.75, 3.9, 7.4, -22.0, el=0.0, ty=-3.9, push=0.12, dur=1.6, orbit=3, rise=1.7)
    for i in range(6):
        cue(t + 0.2 + i * 0.6, "sizzle", 0.4 + 0.09 * i)
    x = frame(a + H.sub("p5", 2) - 0.12)
    P.to(t, x - t + 1.3, fuse=0.9)
    P.to(x, 0.1, pz=0, px=-14, pup=0.6)
    U.face(x, "shock")
    A.pose(U, x, dict(DOWN, **{"head.nod": -6}))
    cam(x, -0.3, 4.7, 14.5, 0.0, el=0.0, ty=-4.1, push=0.1, dur=1.5, orbit=2)
    t = say(P, "p5", a, power=0.85) - 0.35
    # ---------------------------------------------------------------- 11. three, two, one
    t = frame(t)
    mark["count"] = t
    U.held[-1][2] = t
    st = 0.48
    for i, n in enumerate("321"):
        q = frame(t + i * st)
        lib("angka_" + n, (0.0, -60.0, -12.0), vis=[(0.0, False), (q, True), (frame(t + (i + 1) * st), False)])
        cam(q, 0.0, -12.0, 38.0 - 5 * i, (-6, 6, 0)[i], el=4.0, ty=-60.0, push=0.12, dur=0.5, orbit=2)
        cue(q, "wood_knock_%d" % i, 1.0)
    # ---------------------------------------------------------------- 12. lift-off
    t = frame(t + 3 * st)
    mark["go"] = t
    H.put(U, t, x=2.6, y=1.0, yaw=50.0)
    A.pose(U, t - 0.02, {"larm.swing": 78, "larm.raise": 40, "rarm.swing": 78, "rarm.raise": 40, "torso.pitch": -12, "head.nod": -8}, face="shock")
    P.to(t - 0.02, 0.02, x=-1.8, y=1.0, yaw=348, fuse=0.0, lit=0, pup=0.6, px=0, brow=-26, lid=0.0)
    P.to(t, 0.02, flame=1.0)
    c = cam(t, 0.2, 5.4, 20.0, 0.0, el=-3.0, push=-0.08, dur=0.9, orbit=4)
    H.shake(c, t, t + 0.9, 0.012)
    H.tremble(P, t, t + 0.3, 5.0)
    P.layer("z", t + 0.25, t + 0.92, lambda q, t=t: 46 * (q - t - 0.25) ** 2, fade=0.001)
    cue(t, "fire", 0.55)
    cue(t + 0.2, "band:peluit", 0.4)
    for i in range(3):
        S.effect(t + 0.06 + 0.2 * i, "dust", pos=(-1.8, 1.0, 0.0), n=8, size=1.0, spread=3.4, dur=0.55)
    say(P, "p6", t + 0.1, power=1.3)
    t2 = frame(t + 0.9)
    P.to(t2 - 0.01, 0.01, x=0.0, y=-40.0, z=26.0)
    P.to(t2, 1.35, z=31.0)
    P.layer("roll", t2, t2 + 1.4, lambda q: 13 * math.sin(q * 11))
    c = cam(t2, 0.0, 31.5, 17.0, -10.0, el=-10.0, ty=-40.0, push=0.12, dur=1.4, orbit=16)
    H.shake(c, t2, t2 + 1.3, 0.006)
    # ---------------------------------------------------------------- 13. midnight
    t = frame(t2 + 1.35)
    mark["boom"] = t
    P.to(t - 0.01, 0.01, x=-2.0, y=0.5, z=-30.0)
    P.to(t, 0.01, flame=0.0, soot=1, free=1, chute=1)
    fw(t + 0.02, 0.0, -70.0, 36.0, "pocong", 1.5, 0.75, 2.6)
    c = cam(t, 0.0, 36.0, 92.0, 0.0, el=-9.0, ty=-70.0, push=0.1, dur=1.0, orbit=4)
    H.shake(c, t, t + 0.4, 0.01)
    col = ("merah", "biru", "emas", "hijau")
    for i in range(4):
        fw(t + 0.4 + i * 0.42, (-24, 25, -20, 22)[i], -86.0, (26, 48, 54, 24)[i], col[i], 1.0, 0.4)
    t = frame(t + 1.0)
    H.put(U, t, x=0.6, y=2.0, yaw=0.0)
    A.pose(U, t - 0.02, dict(DOWN, **{"larm.swing": 0, "larm.raise": 150, "rarm.swing": 0, "rarm.raise": 150, "head.nod": -10}), face="joy")
    J.hop(U, t + 0.1, height=1.4, scene=S, arms=0.0)
    A.pose(U, t + 0.5, {"larm.swing": 0, "larm.raise": 150, "rarm.swing": 0, "rarm.raise": 150})
    J.hop(U, t + 0.95, height=1.4, scene=S, arms=0.0)
    A.pose(U, t + 1.35, {"larm.swing": 0, "larm.raise": 150, "rarm.swing": 0, "rarm.raise": 150})
    cam(t, 0.6, 7.2, 17.0, 0.0, el=-13.0, ty=2.0, push=0.08, dur=1.8, orbit=6)
    t = say(U, "u6", t + 0.0, "happy", "joy")
    # ---------------------------------------------------------------- 14. down by parachute, with hands
    t = frame(t)
    mark["free"] = t
    H.put(U, t, x=2.6, y=0.5, yaw=48.0)
    A.pose(U, t - 0.02, dict(DOWN, **{"head.nod": -14}), face="happy")
    P.to(t - 0.01, 0.01, x=-2.0, y=0.5, z=9.0, yaw=336)
    P.to(t, 0.02, aL=165, aR=165, oL=26, oR=26, jaw=0.35, lid=0.0, pup=1.2, brow=-8, roll=0)
    P.to(t, 0.95, z=0.0)
    P.layer("roll", t, t + 0.95, lambda q: 9 * math.sin(q * 6))
    cam(t, 0.0, 6.4, 25.0, -4.0, el=0.0, push=0.12, dur=1.0, orbit=6)
    cue(t, "cloth_2", 0.8)
    cue(t + 0.95, "bodyfall_1", 0.6)
    a = t + 0.3
    x = frame(a + H.sub("p7", 1) - 0.06)
    P.to(x - 0.01, 0.01, chute=0, z=0.0)
    P.to(x, 0.1, aL=100, aR=100, oL=20, oR=20, px=-8, pz=-18)
    P.layer("oL", x + 0.1, x + 1.5, lambda q: 16 * math.sin(q * 16))
    P.layer("oR", x + 0.1, x + 1.5, lambda q: -16 * math.sin(q * 16))
    cam(x, -2.0, 4.0, 8.6, -24.0, el=0.0, ty=0.5, push=0.12, dur=1.4, orbit=4)
    cue(x + 0.1, "twinkle", 0.8)
    t = say(P, "p7", a, power=1.1)
    # ---------------------------------------------------------------- 15. joget; he claps
    d0 = frame(t)
    nb = 13
    d1 = frame(d0 + nb * BEAT)
    mark["party"], mark["party_end"] = d0, d1
    ph = lambda q: math.pi * (q - d0) / BEAT  # noqa
    H.put(U, d0, x=2.6, y=1.0, yaw=12.0)
    A.pose(U, d0 + 0.02, dict(DOWN), face="joy")
    for i in range(1, nb):
        U.face(d0 + i * BEAT, "joy" if i % 4 else "happy")
    P.to(d0 - 0.01, 0.01, x=-2.4, y=1.0, yaw=350)
    P.to(d0, 0.1, aL=0, aR=0, oL=0, oR=0, px=0, pz=0, pup=1.1, brow=-6)
    sn = lambda q: math.sin(ph(q))  # noqa
    clap = lambda q: abs(math.sin(ph(q)))  # noqa                                  # hands meet on every beat
    P.layer("z", d0, d1, lambda q: 0.9 * clap(q), fade=0.05)
    P.layer("roll", d0, d1, lambda q: 11 * sn(q))
    P.layer("tilt", d0, d1, lambda q: -9 * sn(q))
    P.layer("jaw", d0, d1, lambda q: 0.35 + 0.25 * math.cos(2 * ph(q)))
    for ch in ("aL", "aR"):
        P.layer(ch, d0, d1, lambda q: 100 + 22 * clap(q))
    for ch in ("oL", "oR"):
        P.layer(ch, d0, d1, lambda q: -34 + 62 * clap(q))

    def joget(_a, q):
        if not d0 <= q < d1:
            return {}
        s = sn(q)
        return {"root.z": 0.5 * abs(s), "torso.roll": 12 * s, "head.tilt": -11 * s, "root.yaw": 16 * s, "larm.swing": 75 + 55 * s, "larm.raise": 18,
                "rarm.swing": 75 - 55 * s, "rarm.raise": 18, "lleg.raise": 9 + 9 * s, "rleg.raise": 9 - 9 * s}
    U.layers.append(joget)
    cam(d0, 0.1, 5.6, 25.0, 0.0, el=-2.0, push=0.12, dur=4 * BEAT, orbit=12)
    cam(d0 + 4 * BEAT, -2.4, 4.0, 10.5, -8.0, el=-3.0, ty=1.0, push=0.1, dur=2 * BEAT, orbit=10)
    cam(d0 + 6 * BEAT, 6.6, 3.2, 9.5, -6.0, el=16.0, ty=-3.0, push=0.1, dur=2 * BEAT, orbit=-10)       # the corn dances too
    cam(d0 + 8 * BEAT, 0.1, 5.8, 29.0, 4.0, el=-3.0, push=0.16, dur=5 * BEAT, orbit=-24)
    for i in range(nb):
        cue(d0 + i * BEAT, "step_concrete_%d" % (i % 5), 0.35)
        cue(d0 + i * BEAT, "punch_light_%d" % (i % 5), 0.35)
    for i in range(7):
        fw(d0 + (0.1 + 1.8 * i) * BEAT, (-22, 20, 0, 26, -28, 8, -12)[i], -84.0, (30, 38, 46, 26, 42, 30, 50)[i], col[i % 4], 1.05, 0.3)
    for i, (x0, path) in enumerate(mark.pop("corn")):
        q = d0
        path.append((d0 - 2 / FPS, x0, -3.0, 0.0, 2.3, 0.0, 1.0))
        while q < d1:
            path.append((q, x0, -3.0, 16 * sn(q), 2.3 + 0.8 * abs(math.sin(ph(q) + i * 0.5)), 0.0, 1.0))
            q += 1 / FPS
        path.append((d1, x0, -3.0, 0.0, 2.3, 0.0, 1.0))
        lib("jagung_bakar", (x0, -3.0, 2.3), path=path)
    # ---------------------------------------------------------------- 16. the next itch
    t = d1
    mark["itch"] = t
    cue(t, "ui_scratch_2", 0.8)
    H.put(U, t, x=2.5, y=0.6, yaw=62.0)
    A.pose(U, t - 0.02, dict(DOWN), face="happy")
    U.face(t + 0.6, "blank")
    P.to(t - 0.01, 0.01, x=-1.6, y=0.6, yaw=346)
    P.to(t, 0.1, aL=0, aR=0, oL=12, oR=12, jaw=0.0, lid=0.3, brow=0, pup=1.0, nod=0)
    a = t + 0.3
    cam(t, -1.6, 4.0, 9.4, -12.0, el=0.0, ty=0.6, push=0.12, dur=1.5, orbit=3)
    P.to(a + 0.5, 0.2, px=14, lid=0.42)
    x = frame(a + H.sub("p8", 1) - 0.1)
    cam(x, 0.4, 4.5, 17.0, -2.0, el=1.0, ty=0.6, push=0.08, dur=2.4, orbit=3)
    P.to(x, 0.25, aL=-55, aR=-62, oL=-10, oR=-14, lean=-5, px=-12)
    end = say(P, "p8", a, power=0.7)
    P.layer("roll", x + 0.25, end + 0.1, lambda q: 5 * math.sin(q * 17))
    U.held.append(["jagung", frame(end + 0.12), 99.0])                           # without a word
    A.pose(U, end + 0.05, {"rarm.swing": 95, "rarm.raise": 4})
    cue(end + 0.15, "ui_pop_2", 0.6)
    P.to(end + 0.35, 0.05, lid=1.0)
    P.to(end + 0.45, 0.06, lid=0.42)
    cam(frame(end + 0.12), 0.45, 4.5, 16.5, 0.0, el=0.0, ty=0.6, push=0.08, dur=1.3, orbit=2)
    return H.finish(end + 1.35, P)


def music(m, k):
    import komedi_band
    m.tiptoe(k["cricket"] + 2.9, k["scare"] + 1.2, 0.19)
    m.add(k["pocong"], komedi_band.gong(), 0.5)
    m.chase(k["pocong"] + 0.1, k["hide"] + 0.9)
    m.tiptoe(k["bench"], k["sad"], 0.24)
    m.sad(k["sad"] + 0.2, k["fuse"])
    for i in range(3):
        m.add(k["count"] + 0.48 * i, komedi_band.kendang(True), 1.1)
    m.party(k["party"], k["party_end"], 60 / 122.0)
    m.button(k["stop"])
