"""Buto Ijo Takut Garam: a giant queues for the viral salt bread, but salt once turned into a sea under him. The cashier is Timun Mas.

Trend: salt bread. Borrowed clip: the chicken scream, once.
Set "toko_roti": serving window x -8..0, queue on the +x side, storybook page for the flashback at x 140.
"""
import math
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "scenes")]
import act as A  # noqa
from komedi import Show, Puppet, DOWN, FPS, frame  # noqa
from ngepet import REST, RAW, rig  # noqa  (same pivots)

FAR = 300.0
BIG = 2.0


def build():
    H = Show("butoijo", "toko_roti")
    S, cam, cue, say, mark, BEAT = H.S, H.cam, H.cue, H.say, H.mark, H.beat
    U = S.actor("ucup", avatar="kai", x=2.2, y=-1.2)
    U.worn = "ucup"
    U.held = []
    X = [S.actor(n, avatar=n, x=x, y=-1.4, yaw=60) for n, x in (("milo", 5.4), ("mia", 8.4), ("theo", 11.4))]
    P, Q = Puppet("buto", dict(REST, size=BIG), rig, raw=RAW), Puppet("kasir", REST, rig, raw=RAW)

    def lib(prop, pos, yaw=0.0, path=None, vis=None, scale=1.0):
        S.props.append(dict(kind="lib", prop=prop, pos=pos, yaw=yaw, scale=scale, **({"path": path} if path else {}), **({"vis": vis} if vis else {})))

    def at(p, t, **kw):
        pos = {k: v for k, v in kw.items() if k in p.raw}
        if pos:
            p.to(t - 0.005, 0.004, **pos)
        rest = {k: v for k, v in kw.items() if k not in p.raw}
        if rest:
            p.snap(t, **rest)

    STAND = dict(lean=0, roll=0, nod=0, tilt=0, turn=0, brow=0, px=0, pz=0, pup=1, lid=0, aL=0, aR=0, oL=8, oR=8, eL=10, eR=10, lL=0, lR=0)
    QX, QY, QZ = -4.0, -7.3, 1.1                                                       # the cashier stands on a box

    def away(a, t):
        H.put(a, t, x=FAR, y=-FAR) if a is not P and a is not Q else a.to(t - 0.005, 0.004, x=FAR, y=-FAR)

    at(Q, 0.0, **dict(STAND, x=QX, y=QY, z=QZ, yaw=0))
    for ch, v in (("x", QX), ("y", QY), ("z", QZ)):
        Q.keys[ch].append((-2.0, -1.9, v))
    cue(0.0, "amb_street", 0.3)
    bend = [None, None]
    # ---------------------------------------------------------------- 1. the ground shakes
    stomps = (0.2, 0.75, 1.3)
    P.keys["x"].append((-2.0, -1.9, 25.0)); P.keys["y"].append((-2.0, -1.9, -1.0)); P.keys["yaw"].append((-2.0, -1.9, 62.0))
    for i, s in enumerate(stomps):
        P.to(s - 0.32, 0.32, x=25.0 - 5.0 * (i + 1) - 0.2)
        P.to(s - 0.35, 0.18, **{"lR" if i % 2 else "lL": 48.0})
        P.to(s - 0.14, 0.14, **{"lR" if i % 2 else "lL": 0.0})
        P.layer("z", s - 0.34, s, lambda q, s=s: 1.6 * math.sin(math.pi * (q - s + 0.34) / 0.34), fade=0.001)
        cue(s, "bodyfall_%d" % i, 1.0)
        cue(s, "boom", 0.55)
        S.effect(s, "dust", pos=(25.0 - 5.0 * (i + 1), 0.6, 0.4), n=8, size=1.2, spread=3.5, dur=0.6)
    for a, h in [(U, 1.0)] + [(x, 1.5) for x in X]:
        a.layers.append(lambda _a, q, h=h: {"root.z": max([0.0] + [h * (5.4 * (q - s) - 13.5 * (q - s) ** 2) for s in stomps if 0 <= q - s <= 0.4])})
    A.pose(U, -0.5, dict(DOWN, **{"rarm.swing": 50, "head.nod": 16}), face="neutral")
    H.put(U, 0.0, yaw=62.0)
    U.face(0.2, "blank")
    A.pose(U, 0.8, {"head.turn": -25, "head.nod": 0})
    for i, a in enumerate(X):                                                          # the queue behind Ucup runs for it
        A.pose(a, -0.5, dict(DOWN), face="neutral")
        a.face(0.2, "shock")
        go = 0.82 + 0.05 * (2 - i)
        A.pose(a, go - 0.1, {"larm.swing": 150, "rarm.swing": 150, "larm.raise": 20, "rarm.raise": 20})
        a.ch["root.y"].key(go, -1.4, "linear")
        a.ch["root.y"].key(go + 0.25, 3.6, "linear")
        a.ch["root.x"].key(go, 5.4 + 3 * i, "linear")
        a.ch["root.x"].key(go + 1.0, -17.0 + 3 * i, "linear")
        a.layers.append(lambda _a, q, go=go: {"lleg.swing": 55 * math.sin(q * 38), "rleg.swing": -55 * math.sin(q * 38)} if go < q < go + 1.0 else {})
        away(a, 1.9)
    c = cam(0.0, 5.0, 3.5, 20.0, 0.0, el=2.0, ty=-1.0, push=0.05, dur=1.7, orbit=3)
    for s in stomps:
        H.shake(c, s, s + 0.3, 0.022)
    H.steps(0.85, 1.7, 0.1, 0.4)
    # ---------------------------------------------------------------- 2. from the toes up; "buset... antri, bang!"
    t = frame(1.72)
    mark["up"] = t
    at(P, t, **dict(STAND, x=9.0, y=-1.0, z=0, yaw=14, nod=12, pz=-16, brow=6))
    away(U, t)
    c = cam(t, 9.0, 1.4, 12.0, 0.0, el=3.0, ty=0.6, push=0.0, dur=0.2, orbit=0)
    c.move(t + 0.3, 0.75, tz=11.2, dist=22.0)
    cue(t + 0.3, "whoosh_0", 0.8)
    t = frame(t + 1.3)
    H.put(U, t, x=2.6, y=-0.6, yaw=-30.0)
    A.pose(U, t - 0.04, dict(DOWN, **{"head.nod": -26, "torso.pitch": -8}), face="shock")
    cam(t, 2.8, 4.3, 11.0, -6.0, el=16.0, ty=-0.6, push=0.1, dur=1.8, orbit=4)
    a = t + 0.06
    e = say(U, "u1", a, "shock", "shock")
    A.pose(U, a + H.sub("u1", 1) - 0.12, {"larm.swing": 82, "larm.raise": 34, "head.nod": -20, "torso.pitch": 0})
    # ---------------------------------------------------------------- 3. "iya. ini juga antri."
    t = frame(e)
    mark["shy"] = t
    away(U, t)
    at(P, t, **dict(STAND, x=9.0, y=-1.0, yaw=8, nod=8, pz=-8, px=16, brow=-14, aR=52, eR=95, oR=-16, aL=18, eL=30, hp=0))
    a = t + 0.05
    P.to(a + H.sub("b1", 1) - 0.25, 0.01, hp=1)
    P.to(a + H.sub("b1", 1) - 0.25, 0.25, aR=76, eR=62, oR=-20, px=-6, tilt=9, nod=2)
    cue(a + H.sub("b1", 1) - 0.2, "ui_pop_1", 0.5)
    cam(t, 10.0, 10.2, 25.0, 3.0, el=0.0, ty=-1.0, push=0.12, dur=2.2, orbit=-5)
    e = say(P, "b1", a, power=0.75)
    # ---------------------------------------------------------------- 4. "salt bread, tinggal satu!"
    t = frame(e)
    mark["last"] = t
    away(P, t)
    at(Q, t, **dict(STAND, x=QX, y=QY, z=QZ, yaw=0, hp=1, aR=20, eR=70, oR=-14, brow=-6, pup=1.15))
    Q.to(t + 0.05, 0.3, aR=34, eR=62, tilt=-8)
    cam(t, QX + 0.5, 5.0, 13.8, 4.0, el=1.0, ty=QY, push=0.12, dur=1.9, orbit=-6)
    cue(t + 0.1, "twinkle", 0.9)
    e = say(Q, "k1", t + 0.05, power=0.9)
    # ---------------------------------------------------------------- 5. one grain of salt; "itu... garam?"
    t = frame(e)
    mark["quiet"] = t
    at(Q, t, x=FAR, y=-FAR, hp=0)
    gx, gy = -3.0, -4.7
    G = [(0.0, gx, gy, 0.0, 6.0, 0.0, 0.42), (t, gx, gy, 0.0, 5.7, 0.0, 0.42), (t + 0.72, gx, gy, 200.0, 3.5, 0.0, 0.42), (t + 0.84, gx, gy, 230.0, 3.8, 0.0, 0.42), (t + 0.96, gx, gy, 260.0, 3.5, 0.0, 0.42)]
    lib("garam_butir", (gx, gy, 6.0), path=G, vis=[(0.0, False), (t, True), (t + 2.2, False)])
    c = cam(t, gx, 4.3, 4.6, 0.0, el=5.0, ty=gy, push=0.08, dur=1.0, orbit=6)
    H.shake(c, t + 0.72, t + 1.0, 0.03)
    cue(t + 0.72, "boom", 1.0)
    cue(t + 0.72, "band:gong", 0.5)
    t = frame(t + 1.05)
    at(P, t, **dict(STAND, x=9.0, y=-1.0, yaw=26, pup=0.45, brow=-24, aL=95, aR=95, oL=-20, oR=-20, eL=110, eR=110, hp=0))
    H.tremble(P, t, t + 1.8, 2.2, 13)
    cam(t, 9.0, 10.3, 20.5, 0.0, el=0.0, ty=-1.0, push=0.16, dur=1.8, orbit=4)
    e = say(P, "b2", t + 0.04, power=0.7)
    # ---------------------------------------------------------------- 6. the scream
    t = frame(e)
    mark["scream"] = t
    tx, ty = 17.6, -3.0
    at(P, t, **dict(STAND, x=9.0, y=-1.0, z=0, yaw=20, pup=0.4, brow=-26, aL=165, aR=165, oL=-34, oR=-34))
    land = t + 0.5
    P.to(t + 0.12, 0.38, x=tx + 3.7, yaw=72.0)
    P.to(t + 0.12, 0.38, z=4.4)
    P.layer("z", t + 0.12, land, lambda q, t=t: 5.0 * math.sin(math.pi * (q - t - 0.12) / 0.38), fade=0.001)
    P.to(land - 0.1, 0.1, aL=60, aR=60, oL=-26, oR=-26, eL=40, eR=40, lL=75, lR=75, turn=-42)
    P.to(land, 0.3, roll=0, lean=-8)
    P.layer("jaw", t, t + 1.8, lambda q: 1.5 + 0.2 * math.sin(q * 60))
    P.layer("roll", land, t + 1.9, lambda q, land=land: 5 * math.sin((q - land) * 14) * math.exp(-2 * (q - land)))
    H.tremble(P, land, t + 1.9, 2.0, 14)
    bend[0] = land
    H.put(U, t, x=2.2, y=-0.6, yaw=-60.0)
    A.pose(U, t - 0.04, dict(DOWN, **{"head.nod": -14}), face="shock")
    c = cam(t, 11.0, 8.6, 38.0, 0.0, el=2.0, ty=-1.0, push=0.0, dur=0.1, orbit=0)
    c.move(t + 0.1, 0.4, tx=17.0, dist=40.0)
    c.move(t + 0.9, 0.7, tx=20.2, tz=11.0, dist=29.0)
    H.shake(c, land, land + 0.4, 0.03)
    cue(t, "viral:ayam", 1.0)
    cue(t + 0.12, "whoosh_1", 0.6)
    cue(land, "bodyfall_2", 1.0)
    cue(land + 0.05, "ui_drop_1", 0.8)
    # ---------------------------------------------------------------- 7. "segede gini takut garam?!"
    t = frame(t + 1.85)
    H.put(U, t, x=13.5, y=0.6, yaw=-46.0)
    A.pose(U, t - 0.04, dict(DOWN, **{"head.nod": -20}), face="blank")
    A.pose(U, t + 0.1, {"larm.swing": 92, "larm.raise": 26})
    cam(t, 14.2, 4.6, 12.0, -4.0, el=8.0, ty=0.4, push=0.1, dur=1.7, orbit=5)
    e = say(U, "u2", t + 0.05, "blank", "shock")
    # ---------------------------------------------------------------- 8. the storybook
    t = frame(e)
    mark["story"] = t
    away(U, t)
    bx = 140.0
    a = t + 0.08
    s2, s3 = a + H.sub("b3", 1), a + H.sub("b3", 2) - 0.1
    e = a + H.dur("b3")
    t4 = frame(e)
    e4 = t4 + 0.05 + H.dur("b4")
    lib("buku_dongeng", (bx, -6.0, 0.0))
    at(P, t, **dict(STAND, x=bx, y=0.0, z=2.0, yaw=0, hp=0, brow=4))
    P.layer("lL", t, s2, lambda q: 26 * math.sin(q * 11))
    P.layer("lR", t, s2, lambda q: -26 * math.sin(q * 11))
    P.layer("roll", t, s2, lambda q: 5 * math.sin(q * 11))
    P.to(s2 + 0.25, 0.15, aL=120, aR=120, oL=-20, oR=-20, pup=0.6, brow=-22, pz=18)
    K, q = [(0.0, bx - 12, 1.0, 0.0, 12.0, 0.0, 1.0), (s2 - 0.1, bx - 12, 1.0, 0.0, 12.0, 0.0, 1.0)], s2 - 0.1
    while q < s3:
        q += 1 / FPS
        u = min(1.0, (q - s2 + 0.1) / (s3 - s2 + 0.1))
        K.append((q, bx - 12 + 12 * u, 2.6, 300 * u, 12 + 26 * u - 20 * u * u, 0.0, 1.0))
    lib("garam_lempar", (bx - 12, 1.0, 12.0), path=K, vis=[(0.0, False), (s2 - 0.1, True), (s3 + 0.02, False)])
    cue(s2 - 0.05, "whoosh_2", 0.7)
    P.to(s3 - 0.02, 0.01, buku=1)
    P.to(s3, 0.2, aL=0, aR=0, oL=72, oR=72)
    P.layer("z", s3, e4, lambda q, s3=s3: 1.0 + 0.8 * math.sin((q - s3) * 5.2), fade=0.25)
    P.layer("roll", s3, e4, lambda q, s3=s3: 8 * math.sin((q - s3) * 3.6), fade=0.2)
    for j, (oy, oz, ph) in enumerate(((-2.8, 5.2, 0.0), (6.4, 5.2, 1.6))):
        W, q = [(0.0, bx, oy, 0.0, -9.0, 0.0, 1.0), (s3 - 0.1, bx, oy, 0.0, -9.0, 0.0, 1.0)], s3 - 0.1
        while q < e4 + 0.1:
            q += 1 / FPS
            u = min(1.0, (q - s3 + 0.1) / 0.3)
            W.append((q, bx + 1.4 * math.sin(q * 3 + ph), oy, 0.0, -9 + (oz + 9) * (1 - (1 - u) ** 2) + 0.5 * math.sin(q * 5 + ph), 0.0, 1.0))
        lib("ombak_%d" % (2 - j), (bx, oy, -9.0), path=W)
    cue(s3, "whoosh_0", 1.0)
    cue(s3 + 0.1, "splash", 0.8)
    cam(t, bx, 13.0, 46.0, 0.0, el=1.0, ty=0.0, push=0.08, dur=3.2, orbit=3)
    say(P, "b3", a, power=0.7)
    t = t4
    at(P, t, z=0.4, brow=-26, pup=1.0, pz=0, tear=0.0)
    P.to(t + 0.4, 1.0, tear=0.9)
    cam(t, bx, 10.0, 27.0, 0.0, el=1.0, ty=0.0, push=0.12, dur=2.2, orbit=-4)
    e = say(P, "b4", t + 0.05, power=0.8)
    # ---------------------------------------------------------------- 9. "terus ngapain antri?" "lagi viral."
    t = frame(e)
    mark["why"] = t
    at(P, t, **dict(STAND, x=tx + 4.0, y=-1.8, z=0, yaw=74, buku=0, tear=0, aL=98, aR=98, eL=8, eR=8, oL=-10, oR=-10, lean=-6))
    fix = t + 0.35
    bend[1] = fix
    P.to(fix - 0.12, 0.12, lean=16, x=tx + 3.2)
    P.to(fix + 0.35, 0.3, aL=10, aR=10, lean=8, nod=16, brow=-16, turn=14)
    cue(fix, "ui_pop_2", 0.9)
    cue(fix, "wood_knock_1", 0.8)
    H.put(U, t, x=13.0, y=1.4, yaw=-40.0)
    A.pose(U, t - 0.04, dict(DOWN, **{"head.nod": -20}), face="blank")
    A.pose(U, t + 0.5, {"larm.raise": 48, "rarm.raise": 48, "larm.swing": 20, "rarm.swing": 20})
    cam(t, 16.6, 8.0, 36.0, -4.0, el=2.0, ty=-0.5, push=0.1, dur=1.7, orbit=4)
    e = say(U, "u3", t + 0.06, "blank", "talk")
    t = frame(e)
    away(U, t)
    at(P, t, **dict(STAND, x=9.0, y=-1.0, yaw=6, nod=10, pz=-14, brow=-14, aL=44, aR=44, oL=-38, oR=-38, eL=84, eR=84))
    a = t + 0.05
    x = a + H.sub("b5", 1)
    P.to(a + 0.5, 0.12, px=18, pz=0)
    P.to(x - 0.05, 0.15, px=-18)
    P.to(x + 0.6, 0.2, px=0, pz=2, nod=0, brow=-22, pup=1.2)
    for ch, s in (("aL", 1), ("aR", -1)):                                              # pokes his fingertips together
        P.layer(ch, a, a + 3.0, lambda q, s=s: 5 * s * math.sin(q * 9))
    cam(t, 9.0, 9.9, 22.5, 0.0, el=0.0, ty=-1.0, push=0.1, dur=3.2, orbit=5)
    e = say(P, "b5", a, power=0.8)
    # ---------------------------------------------------------------- 10. "nih, garemnya udah gue buang." / "enak!"
    t = frame(e)
    mark["brush"] = t
    away(P, t)
    ux, uy = 2.4, 0.2
    H.put(U, t, x=ux, y=uy, yaw=0.0)
    A.pose(U, t - 0.04, dict(DOWN, **{"larm.swing": 84, "larm.raise": -10, "rarm.swing": 84, "rarm.raise": -36, "head.nod": 16, "head.turn": 10}), face="happy")
    end_b = t + H.dur("u4") - 0.35
    U.layers.append(lambda a, q, t=t, end_b=end_b: {"rarm.raise": 8 * math.sin((q - t) * 34), "rarm.swing": 4 * math.cos((q - t) * 34)} if t < q < end_b else {})
    U.held.append(["sikat_gigi", t, 1e3])
    U.held[-1][2] = t + H.dur("u4") + 0.1
    bp = (ux - 1.35, uy + 2.2, 3.25)
    x = end_b
    lib("roti_asin", bp, scale=0.6, vis=[(0.0, False), (t, True), (x, False)])
    lib("roti_polos", bp, scale=0.6, vis=[(0.0, False), (x, True), (t + H.dur("u4") + 0.05, False)])
    cue(x, "twinkle", 0.7)
    for i in range(9):
        cue(t + 0.05 + 0.17 * i, "cloth_%d" % (i % 6), 0.55)
    for i in range(8):
        t0 = t + 0.1 + 0.17 * i
        d = (1 if i % 2 else -1) * (0.8 + 0.25 * (i % 3))
        lib("garam_butir", bp, vis=[(0.0, False), (t0, True), (t0 + 0.6, False)], scale=0.22,
            path=[(0.0, bp[0], bp[1], 0, bp[2] + 0.6, 0, 0.22)] + [(t0 + 0.05 * j, bp[0] + d * j * 0.25, bp[1] + 0.1, 60 * j, bp[2] + 0.6 + 0.6 * j * 0.5 - 0.06 * j * j, 0, 0.22) for j in range(13)])
    cam(t, ux - 0.1, 4.2, 10.5, 0.0, el=4.0, ty=uy, push=0.1, dur=1.9, orbit=4)
    e = say(U, "u4", t + 0.04, "happy", "talk")
    A.pose(U, e - 0.3, {"larm.swing": 110, "rarm.swing": 20, "rarm.raise": 10, "head.nod": -14, "head.turn": -14})
    t = frame(e + 0.03)
    mark["taste"] = t
    away(U, t)
    at(P, t, **dict(STAND, x=9.0, y=-1.0, yaw=0, brow=-6, nod=4, pz=-10, pup=1.1))
    bite = t + 0.36
    P.layer("jaw", t, bite, lambda q: 1.5, fade=0.03)
    P.to(bite, 0.1, pz=0)
    lib("roti_polos", (9.0, 4.0, 4.0), vis=[(0.0, False), (t, True), (bite, False)],
        path=[(0.0, 8.0, 4.5, 0, 5.0, 0, 0.9)] + [(t + 0.045 * j, 8.0 + 0.125 * j, 4.5 - 0.06 * j, 25 * j, 5.0 + 1.35 * j - 0.085 * j * j, 0, 0.9) for j in range(9)])
    cue(t, "whoosh_2", 0.5)
    cue(bite, "ui_pop_3", 0.8)
    P.layer("jaw", bite + 0.05, bite + 0.75, lambda q: 0.35 + 0.35 * math.sin(q * 26))
    P.layer("tilt", bite + 0.05, bite + 0.75, lambda q: 5 * math.sin(q * 13))
    for i in range(3):
        cue(bite + 0.12 + 0.24 * i, "cloth_%d" % i, 0.4)
    a = bite + 0.72
    P.to(a - 0.05, 0.12, pup=1.5, brow=-10, nod=-8, aL=70, aR=70, eL=100, eR=100, oL=-12, oR=-12)
    cue(a - 0.05, "twinkle", 0.8)
    x = a + H.sub("b6", 1)
    P.to(x - 0.15, 0.3, pup=1.0, brow=0, nod=2, aL=0, aR=0, eL=10, eR=10, oL=8, oR=8)
    P.to(a + H.sub("b6", 2) - 0.1, 0.2, lid=0.45, tilt=6)
    cam(t, 9.0, 10.7, 20.5, 0.0, el=0.0, ty=-1.0, push=0.14, dur=4.6, orbit=4)
    e = say(P, "b6", a, power=0.85)
    cue(e - 0.02, "wood_knock_2", 0.9)
    # ---------------------------------------------------------------- 11. joget; every landing throws the street in the air
    d0 = frame(e + 0.3)
    nb = 14
    d1 = frame(d0 + nb * BEAT)
    mark["party"], mark["party_end"] = d0, d1
    ph = lambda q: math.pi * (q - d0) / BEAT  # noqa
    sn = lambda q: math.sin(ph(q))  # noqa
    big = lambda q: abs(math.sin(ph(q) / 2))  # noqa   the giant jumps every second beat
    small = lambda q: abs(math.cos(ph(q) / 2))  # noqa  the rest is up when he is down
    at(P, d0, **dict(STAND, x=9.4, y=-1.4, z=0, yaw=6, oL=58, oR=58, brow=-10, pup=1.15))
    P.layer("z", d0, d1, lambda q: 2.3 * big(q), fade=0.001)
    for ch, f in (("roll", lambda q: 9 * sn(q)), ("tilt", lambda q: -9 * sn(q)), ("jaw", lambda q: 0.5 + 0.35 * math.cos(ph(q))), ("lL", lambda q: 24 * sn(q)), ("lR", lambda q: -24 * sn(q)),
                  ("aL", lambda q: 42 + 42 * sn(q)), ("aR", lambda q: 42 - 42 * sn(q))):
        P.layer(ch, d0, d1, f, fade=0.05)
    at(Q, d0, **dict(STAND, x=QX, y=QY, z=QZ, yaw=0, brow=-6, oL=30, oR=30, eL=60, eR=60))
    Q.layer("z", d0, d1, lambda q: 0.7 * small(q), fade=0.001)
    for ch, f in (("roll", lambda q: -8 * sn(q)), ("tilt", lambda q: 8 * sn(q)), ("aL", lambda q: 70 + 40 * sn(q)), ("aR", lambda q: 70 - 40 * sn(q)), ("jaw", lambda q: 0.5)):
        Q.layer(ch, d0, d1, f, fade=0.05)
    team = [(U, 2.8, 1.4)] + [(X[0], -0.6, 1.8), (X[1], -7.6, 1.2), (X[2], 15.2, 2.0)]

    def joget(_a, q):
        if not d0 - 0.001 <= q < d1:
            return {}
        s = -sn(q)
        return {"root.z": 1.7 * small(q), "torso.roll": 12 * s, "head.tilt": -11 * s, "larm.swing": 75 + 55 * s, "larm.raise": 18,
                "rarm.swing": 75 - 55 * s, "rarm.raise": 18, "lleg.swing": 16 * s, "rleg.swing": -16 * s}
    for a, px, py in team:
        H.put(a, d0, x=px, y=py, yaw=0.0)
        A.pose(a, d0 - 0.04, dict(DOWN), face="joy")
        a.layers.append(joget)
    for i in range(7):                                                                 # breads on the counter
        bx0 = QX - 3.3 + 1.1 * i
        J, q = [(0.0, bx0, -4.8, 0.0, 3.35, 0.0, 0.55), (d0, bx0, -4.8, 0.0, 3.35, 0.0, 0.55)], d0
        while q < d1 - 1 / FPS:
            q += 1 / FPS
            J.append((q, bx0, -4.8, 40 * sn(q) * (1 if i % 2 else -1), 3.35 + (1.6 + 0.5 * (i % 3)) * max(0.0, small(q) - 0.15), 0.0, 0.55))
        lib("roti_asin", (bx0, -4.8, 3.35), path=J, vis=[(0.0, False), (d0, True), (d1, False)])
    cuts = [frame(d0 + b * BEAT) for b in (0, 4, 7, 10)] + [d1]
    shots = [cam(cuts[0], 4.4, 7.4, 42.0, 0.0, el=2.0, ty=-1.0, push=0.08, dur=cuts[1] - cuts[0], orbit=5),
             cam(cuts[1], -3.0, 5.4, 26.0, 4.0, el=2.0, ty=0.0, push=0.08, dur=cuts[2] - cuts[1], orbit=-8),
             cam(cuts[2], 8.4, 10.4, 25.0, -6.0, el=-2.0, ty=-1.0, push=0.08, dur=cuts[3] - cuts[2], orbit=10),
             cam(cuts[3], 4.4, 7.4, 38.0, 0.0, el=2.0, ty=-1.0, push=-0.12, dur=cuts[4] - cuts[3], orbit=-5)]
    for i in range(0, nb, 2):
        s = d0 + i * BEAT
        cue(s, "bodyfall_%d" % (i // 2 % 5), 0.7)
        S.effect(s, "dust", pos=(9.4, 0.8, 0.4), n=7, size=1.0, spread=4.0, dur=0.5)
        H.shake(shots[max(j for j in range(4) if cuts[j] <= s + 0.02)], s, s + 0.2, 0.01)
    # ---------------------------------------------------------------- 12. "minumnya es timun, kak?"
    t = d1
    mark["tag"] = t
    for a, _x, _y in team:
        away(a, t)
    away(P, t)
    at(Q, t, **dict(STAND, x=QX, y=QY, z=QZ, yaw=0, sendal=1, aR=26, eR=62, oR=20, brow=-6, pup=1.1, tilt=0))
    cam(t, QX, 5.4, 11.5, 0.0, el=1.0, ty=QY, push=0.08, dur=1.8, orbit=3)
    e = say(Q, "k2", t + 0.12, power=0.8)
    zoom = frame(e + 0.02)
    Q.to(zoom, 0.1, sendal=0, aR=0, eR=10)
    lib("papan_nama", (QX + 0.02, QY + 0.76, QZ + 2.78), scale=0.312, vis=[(0.0, False), (d1, True)])
    c = cam(zoom, QX, 4.1, 7.0, 0.0, el=1.0, ty=QY + 0.7, push=0.0, dur=0.1, orbit=0)
    c.move(zoom + 0.1, 0.16, dist=3.5, tz=QZ + 2.82)
    cue(zoom + 0.1, "whoosh_1", 0.8)
    cue(zoom + 0.26, "wood_knock_0", 1.0)
    cue(zoom + 0.26, "boom", 0.5)
    # ---------------------------------------------------------------- 13. "bang... itu orangnya."
    t = frame(zoom + 1.1)
    mark["hide"] = t
    away(Q, t)
    H.put(U, t, x=3.6, y=3.0, yaw=26.0)
    A.pose(U, t - 0.04, dict(DOWN, **{"head.nod": 0}), face="blank")
    at(P, t, **dict(STAND, x=4.4, y=-3.2, z=-1.0, yaw=14, lean=20, nod=2, pup=0.5, brow=-26, aL=52, aR=52, oL=-22, oR=-22, eL=44, eR=44))
    H.tremble(P, t, t + 2.0, 2.4, 14)
    A.pose(U, t + 0.9, {"head.turn": 26, "head.nod": -16})
    cue(t, "band:jangkrik", 0.25)
    cam(t, 4.0, 6.4, 26.0, 0.0, el=2.0, ty=0.0, push=0.12, dur=1.8, orbit=4)
    e = say(P, "b7", t + 0.08, power=0.7)
    # ---------------------------------------------------------------- 14. "mau tambah garam?"
    t = frame(e + 0.03)
    mark["jar"] = t
    away(U, t); away(P, t)
    at(Q, t, **dict(STAND, x=QX, y=QY, z=QZ - 0.1, yaw=0, buku=1, aR=-20, eR=20, oR=16, brow=-6, nod=6))
    Q.to(t + 0.05, 0.9, aR=36, eR=74)
    Q.to(t + 0.6, 0.4, lid=0.35, brow=10, nod=8, pz=8)
    for i in range(9):                                                                 # kendang speeds up
        cue(t + 0.9 * (1 - (1 - i / 9.0) ** 1.6), "wood_knock_%d" % (i % 5), 0.3 + 0.05 * i)
    c = cam(t, QX - 0.1, 5.2, 13.0, 0.0, el=0.0, ty=QY, push=0.3, dur=2.2, orbit=-4)
    e = say(Q, "k3", t + 0.85, power=0.6)
    # ---------------------------------------------------------------- 15. "dibungkus aja, mbak."
    t = frame(e + 0.12)
    mark["gone"] = t
    at(Q, t, **dict(STAND, x=QX, y=QY, z=QZ, yaw=0, buku=1, aR=36, eR=74, oR=16, brow=8))
    H.put(U, t, x=3.4, y=1.4, yaw=16.0)
    A.pose(U, t - 0.04, dict(DOWN), face="blank")
    lib("lubang_buto", (10.4, -5.55, 0.0), vis=[(0.0, False), (t, True)])
    cue(t - 0.02, "bodyfall_4", 1.0)
    cue(t, "boom", 1.0)
    cue(t + 0.1, "bodyfall_1", 0.7)
    S.effect(t, "dust", pos=(10.4, -3.5, 5.0), n=16, size=2.0, spread=7.0, dur=1.0)
    c = cam(t, 4.2, 7.4, 41.0, 0.0, el=2.0, ty=-1.0, push=0.05, dur=1.2, orbit=2)
    H.shake(c, t, t + 0.5, 0.03)
    A.pose(U, t + 0.55, {"head.turn": -60})
    A.pose(U, t + 1.05, {"head.turn": 40})
    t = frame(t + 1.35)
    H.put(U, t, x=3.4, y=1.4, yaw=30.0)
    cam(t, 4.6, 5.2, 19.0, 4.0, el=1.0, ty=0.6, push=0.1, dur=3.0, orbit=4)
    A.pose(U, t, {"head.turn": 10})
    e = say(U, "u5", t + 0.05, "blank", "talk")
    A.pose(U, e - 0.1, {"head.turn": -26, "head.nod": 0})
    # the lamp post, straight until he hugs it
    lib("tiang_lurus", (tx, ty, 0.0), vis=[(0.0, True), (bend[0], False), (bend[1], True)])
    lib("tiang_bengkok", (tx, ty, 0.0), vis=[(0.0, False), (bend[0], True), (bend[1], False)])
    return H.finish(e + 0.95, P, Q)


def music(m, k):
    m.tiptoe(k["up"] + 0.2, k["shy"], 0.2)
    m.tiptoe(k["last"], k["quiet"], 0.16)
    m.sad(k["story"], k["why"])
    m.tiptoe(k["why"] + 1.7, k["taste"], 0.18)
    m.party(k["party"], k["party_end"] - 0.05, 60 / 122.0)
    m.button(k["stop"])
