"""Tuyul Salah Kamar: a little money-stealing ghost breaks into the room of a broke boarding-house kid.

Hook: he flies in through the window. Wallet: a moth. Money box: a shirt button. Ucup wakes up, both scream, Ucup
explains the end of the month, and the thief ends up paying for the eggs. Voices: tools/komedi.py voice tuyul.
"""
import math
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import act as A, walk as W, jump as J, use as US  # noqa
from komedi import Show, Puppet, DOWN, BEAT, FPS, frame  # noqa

REST = dict(x=-0.6, y=-9.0, z=4.6, yaw=0.0, lean=0.0, roll=0.0, nod=0.0, tilt=0.0, turn=0.0, jaw=0.0, brow=0.0, px=0.0, pz=0.0,
            pup=1.0, lid=0.0, tear=0.0, aL=0.0, aR=0.0, oL=8.0, oR=8.0, fL=0.0, fR=0.0, wallet=0.0, button=0.0, cash=0.0, pouch=0.0)


def rig(b, n):
    T = [i / FPS for i in range(n)]
    R = range(n)
    shown = lambda v: 1.0 if v > 0.5 else 0.001  # noqa
    piv = {"ty_body": [(T[i], -b["lean"][i], b["roll"][i], 0) for i in R],
           "ty_head": [(T[i], b["nod"][i] + 0.5 * b["lean"][i], b["tilt"][i], b["turn"][i]) for i in R],
           "ty_mouth": [(T[i], 0, 0, 0, 1.0 - 0.25 * min(1.0, b["jaw"][i]), 1, 0.14 + 0.96 * max(0.0, b["jaw"][i])) for i in R],
           "ty_armL": [(T[i], b["aL"][i], b["oL"][i], 0) for i in R], "ty_armR": [(T[i], b["aR"][i], -b["oR"][i], 0) for i in R],
           "ty_legL": [(T[i], b["fL"][i], 0, 0) for i in R], "ty_legR": [(T[i], b["fR"][i], 0, 0) for i in R],
           "ty_browL": [(T[i], 0, b["brow"][i], 0) for i in R], "ty_browR": [(T[i], 0, -b["brow"][i], 0) for i in R]}
    for s in "LR":
        piv["ty_pup" + s] = [(T[i], b["pz"][i], 0, b["px"][i], b["pup"][i], 1.0, b["pup"][i]) for i in R]
        piv["ty_lid" + s] = [(T[i], 0, 0, 0, 1, 1, max(0.001, min(1.0, b["lid"][i]))) for i in R]
        piv["ty_tear" + s] = [(T[i], 0, 0, 0, 1, 1, max(0.001, b["tear"][i])) for i in R]
    for h in ("wallet", "button", "cash", "pouch"):
        piv["ty_" + h] = [(T[i], 0, 0, 0, shown(b[h][i])) for i in R]
    return piv


def build():
    H = Show("tuyul", "kamar_kos")
    S, cam, cue, say, mark = H.S, H.cam, H.cue, H.say, H.mark
    U = S.actor("ucup", avatar="kai", x=7.6, y=-7.2, yaw=90)
    U.worn = "ucup"
    T = Puppet("tuyul", REST, rig, jaw=1.0, raw=("wallet", "button", "cash", "pouch"))
    IN = 0.02                                                                 # things appear in the hand at once

    def lib(prop, path=None, vis=None, pos=(0, 0, 0), yaw=0, scale=1.0):
        S.props.append(dict(kind="lib", prop=prop, pos=pos, yaw=yaw, scale=scale, **({"path": path} if path else {}),
                            **({"vis": vis} if vis else {})))

    def scamper(t0, t1, x, y, per=0.22, gain=0.3):
        """The tuyul runs on tiptoe to (x, y)."""
        x0, y0 = T.target("x", t0), T.target("y", t0)
        yaw = math.degrees(math.atan2(-(x - x0), y - y0))
        T.to(t0, 0.1, yaw=yaw)
        T.to(t0 + 0.03, t1 - t0 - 0.03, x=x, y=y)
        T.layer("z", t0, t1, lambda q: 0.35 * abs(math.sin(math.pi * (q - t0) / per)), fade=0.05)
        for k, s in (("fL", 45), ("fR", -45)):
            T.layer(k, t0, t1, lambda q, s=s: s * math.sin(math.pi * (q - t0) / per), fade=0.05)
        T.layer("roll", t0, t1, lambda q: 7 * math.sin(math.pi * (q - t0) / per))
        H.steps(t0 + 0.05, t1, per, gain, "tile")

    def moth(t0, x, y, z, dur, land=None):
        """Flutters up out of (x, y, z); land = (x, y, z, until) settles there."""
        path = []
        n = int(dur * 12)
        for i in range(n + 1):
            u, q = i / n, t0 + i / 12
            path.append((q, x + 0.9 * math.sin(i * 0.55) * u, y + 0.3 + 0.7 * u, 40 * math.sin(i * 0.4), z + 2.9 * u + 0.25 * math.sin(i * 1.3), 0.0, 0.5 + 0.5 * min(1, u * 5)))
        end = t0 + dur
        if land:
            lx, ly, lz, end = land
            q0, p = path[-1][0], path[-1]
            for i in range(1, 9):
                u = i / 8
                path.append((q0 + i / 12, p[1] + (lx - p[1]) * u, p[2] + (ly - p[2]) * u, 30 * (1 - u), p[4] + (lz - p[4]) * u * u, 0.0, 1.0))
            path.append((end, lx, ly, 0.0, lz, 0.0, 1.0))
        lib("moth", path, [(0.0, False), (t0, True), (end, False)], (x, y, z))

    # ---------------------------------------------------------------- 1. in through the window, over the sleeping Ucup
    cue(0.0, "amb_night", 0.35)
    US.lie(U, -1.0, 7.6, -7.2, z=2.5, yaw=90, dur=0.1, face="sleep")
    US.sleep_layer(U, 0.0, 14.0)
    land = 0.62
    T.to(0.0, land, x=-0.6, y=0.6, z=0.0)
    T.layer("z", 0.0, land, lambda q: 5.2 * math.sin(math.pi * q / land), fade=0.01)
    T.to(0.0, 0.05, aL=165, aR=165, oL=25, oR=25, jaw=0.9, fL=30, fR=-30)
    T.to(land, 0.06, lean=28, aL=50, aR=50, oL=55, oR=55, fL=0, fR=0, jaw=0.05)
    T.to(land + 0.3, 0.12, lean=0, aL=0, aR=0, oL=8, oR=8)
    cue(0.05, "whoosh_1", 0.9)
    cue(land, "bodyfall_1", 0.7)
    S.effect(land, "dust", pos=(-0.6, 0.6, 0.0), n=6, size=0.5, spread=2.4, dur=0.4)
    cam(0.0, 1.6, 5.4, 31.0, -4.0, el=5.0, ty=-2.0, push=0.12, dur=1.3, orbit=8)
    cue(0.75, "snore", 0.9)
    T.to(land + 0.4, 0.05, px=-26, pz=6)                                          # eyes to the bed
    mark["in"] = 0.0
    t = 1.35
    cam(t, 9.0, 3.6, 13.0, 8.0, el=44.0, ty=-7.0, push=0.08, dur=0.9, orbit=4)       # fast asleep
    cue(t + 0.35, "snore", 1.0)
    t += 0.95
    # ---------------------------------------------------------------- 2. "kaya gue malam ini"
    T.to(t - 0.05, 0.03, px=0, pz=0, yaw=-8, y=1.0)
    T.to(t, 0.15, aL=70, aR=70, oL=-24, oR=-24, lean=8, brow=18, lid=0.28)
    T.layer("aL", t, t + H.dur("t1") + 0.2, lambda q: 9 * math.sin(q * 26))         # rubbing his hands
    T.layer("aR", t, t + H.dur("t1") + 0.2, lambda q: -9 * math.sin(q * 26))
    cam(t, -0.6, 3.1, 8.8, -12.0, el=0.0, ty=1.0, push=0.16, dur=3.2)
    t = say(T, "t1", t + 0.15, power=0.85) + 0.1
    # ---------------------------------------------------------------- 3. the wallet
    T.to(t, 0.1, aL=60, aR=60, oL=20, oR=20, lid=0.0, brow=0, lean=14)
    te = t + 0.85
    scamper(t, te, -6.6, -4.4)
    cam(t, -3.4, 4.2, 23.0, 8.0, el=4.0, ty=-3.0, push=0.08, dur=0.9, orbit=-8)
    t = te
    T.to(t, 0.14, yaw=-6, lean=0, aL=66, aR=82, oL=-22, oR=-8, nod=-10, pz=-14)
    T.to(t + 0.1, IN, wallet=1)
    cue(t + 0.1, "ui_pop_2", 0.8)
    mark["wallet"] = t
    cam(t + 0.05, -6.6, 3.0, 9.6, -12.0, el=3.0, ty=-3.4, push=0.12, dur=2.0)
    T.to(t + 0.35, 0.1, brow=-10, pup=1.25, jaw=0.35)
    cue(t + 0.45, "twinkle", 0.5)
    m0 = t + 0.75
    moth(m0, -5.6, -2.2, 2.3, 2.6)
    cue(m0, "cloth_1", 0.6)
    T.to(m0, 0.08, jaw=0.0, brow=-4, pup=0.85)
    T.layer("pz", m0, m0 + 1.5, lambda q, m=m0: 26 * min(1.0, (q - m) / 0.8))      # watches it leave
    T.layer("nod", m0, m0 + 1.2, lambda q, m=m0: 16 * min(1.0, (q - m) / 0.8))
    t = m0 + 1.05
    T.to(t, 0.1, tilt=10, pz=0, nod=0)
    t = say(T, "t2", t, power=0.8) + 0.1
    # ---------------------------------------------------------------- 4. the rooster money box: rattle rattle... a button
    mark["box"] = t
    T.to(t - 0.05, IN, wallet=0)
    T.to(t, 0.12, tilt=0, aL=62, aR=62, oL=-6, oR=-6, brow=16, nod=4, yaw=0)
    sh0, sh1 = t + 0.15, t + 1.25
    wob = lambda q: math.sin(2 * math.pi * 7 * q)  # noqa
    P, q = [(0.0, -7.6, -8.0, 20.0, 3.15, 0.0, 1.0), (t - 2 / FPS, -7.6, -8.0, 20.0, 3.15, 0.0, 1.0)], t
    while q < sh1:
        a = wob(q) if q > sh0 else 0.0
        P.append((q, -6.6, -2.3, 25 * a, 0.45 + 0.35 * abs(a), 14 * a, 1.0))
        q += 1 / FPS
    P += [(sh1, -6.6, -2.3, 0.0, 0.45, 0.0, 1.0), (sh1 + 1 / FPS, -7.6, -8.0, 20.0, 3.15, 0.0, 1.0)]
    P = [p[:6] + (0.78,) for p in P]
    lib("celengan", P, pos=(-7.6, -8.0, 3.15))
    for ch in ("aL", "aR"):
        T.layer(ch, sh0, sh1, lambda q: 14 * wob(q))
    T.layer("lean", sh0, sh1, lambda q: 7 * wob(q + 0.03))
    for i in range(7):
        cue(sh0 + i * 0.15, "metal_%d" % (i % 5), 0.3)
    cam(t, -6.6, 3.3, 11.5, 14.0, el=2.0, ty=-3.0, push=0.12, dur=1.2)
    t = sh1
    cue(t, "ting", 0.9)
    T.to(t, 0.1, aL=0, oL=12, aR=112, oR=-14, px=0, brow=0, pup=0.75, nod=2)
    T.to(t, IN, button=1)
    cam(t + 0.04, -6.7, 3.1, 8.0, -8.0, el=0.0, ty=-3.8, push=0.1, dur=1.5, crash=0.3)
    T.to(t + 0.45, 0.08, brow=26, lean=6)
    t = say(T, "t3", t + 0.5, power=1.2)
    # ---------------------------------------------------------------- 5. Ucup wakes up; two screams
    mark["wake"] = t
    T.to(t, 0.05, button=0, brow=-14, pup=0.7, px=0)
    cam(t, 9.8, 3.4, 9.5, 10.0, el=46.0, ty=-7.0, push=0.1, dur=0.7, orbit=3)
    U.face(t + 0.22, "blank")
    cue(t + 0.22, "ui_question_1", 0.6)
    U.face(t + 0.5, "shock")
    t = frame(t + 0.72)
    # out of bed in one jump
    U.move(t, 0.42, {"root.x": 3.9, "root.y": -0.4, "root.z": 0.0, "root.yaw": 62.0, "torso.pitch": 0.0, "head.nod": 0.0})
    U.layers.append(lambda a, q, t=t: {"root.z": 3.2 * math.sin(math.pi * (q - t) / 0.42)} if t <= q <= t + 0.42 else {})
    A.pose(U, t + 0.02, {"larm.swing": 150, "rarm.swing": 150, "larm.raise": 25, "rarm.raise": 25})
    cue(t, "whoosh_2", 0.8)
    cue(t + 0.42, "bodyfall_0", 0.7)
    T.to(t, 0.12, yaw=-90, aR=20, oR=30, aL=20, oL=30)
    T.to(t, 0.4, x=-3.4, y=-0.4)
    c = cam(t, 0.6, 5.0, 29.0, 0.0, el=3.0, ty=-1.5, push=0.12, dur=0.7, orbit=4)
    H.shake(c, t + 0.42, t + 0.62)
    t += 0.72
    T.to(t - 0.2, 0.1, yaw=-62)
    c = cam(t, 3.9, 4.4, 8.6, 40.0, el=-3.0, ty=-0.4, push=0.14, dur=1.6, crash=0.4)
    A.pose(U, t, {"larm.swing": 70, "larm.raise": 38, "rarm.swing": 70, "rarm.raise": 38, "torso.pitch": -9, "head.nod": -4})
    H.tremble(U, t, t + H.dur("u1") + H.dur("t4") + 0.4, 3.0)
    H.shake(c, t, t + 0.5, 0.008)
    t = say(U, "u1", t + 0.02, "shock", "scream") + 0.02
    T.to(t - 0.02, 0.08, aL=120, aR=120, oL=45, oR=45, lean=-10, brow=-24, pup=0.6, jaw=0.2, px=0, pz=0)
    c = cam(t, -3.4, 3.1, 8.4, -40.0, el=-2.0, ty=-0.4, push=0.14, dur=1.6, crash=0.4)
    H.shake(c, t, t + 0.5, 0.008)
    H.tremble(T, t, t + H.dur("t4") + 0.1, 3.0)
    t = say(T, "t4", t + 0.02, power=1.25) + 0.12
    # ---------------------------------------------------------------- 6. "mau nyolong duit gue?" "duit yang mana?"
    mark["talk"] = t
    U.face(t - 0.05, "sus")
    A.pose(U, t, dict(DOWN, **{"rarm.swing": 86, "rarm.raise": -6, "torso.pitch": 8, "larm.raise": 24, "larm.swing": -10}))
    cam(t, 3.9, 4.3, 10.5, 34.0, el=1.0, ty=-0.4, push=0.12, dur=1.9)
    t = say(U, "u2", t + 0.12, "sus", "talk") + 0.1
    T.to(t - 0.05, 0.12, aL=0, oL=10, lean=0, brow=0, pup=1.0, jaw=0.0, lid=0.42, aR=100, oR=-6, tilt=-6)
    T.to(t - 0.05, IN, button=1)
    cam(t, -2.7, 3.0, 9.4, -34.0, el=0.0, ty=-0.4, push=0.1, dur=1.8, orbit=3)
    T.to(t + 0.3, 0.05, lid=1.0)
    T.to(t + 0.38, 0.05, lid=0.42)
    U.face(t, "blank")
    t = say(T, "t5", t + 0.55, power=0.6) + 0.35
    # ---------------------------------------------------------------- 7. "tanggal tua, Dek"
    mark["sad"] = t
    T.to(t, 0.1, button=0, aR=0, oR=10, tilt=0, lid=0.0, brow=-6)
    U.face(t, "worried")
    A.pose(U, t, dict(DOWN, **{"torso.pitch": 12, "head.nod": 6, "larm.raise": 3, "rarm.raise": 3}))
    d = H.dur("u3")
    a = t + 0.2
    sub = lambda i: a + SUBS[i]  # noqa
    cam(t, 3.9, 4.0, 9.6, 36.0, el=2.0, ty=-0.4, push=0.1, dur=1.9, orbit=4)
    say(U, "u3", a, "worried", "talk")
    x1 = frame(sub(1) - 0.12)                                                          # "three days": the calendar over his shoulder
    H.put(U, x1, yaw=18.0)
    cam(x1, 4.3, 5.3, 16.5, 4.0, el=1.0, ty=-3.0, push=0.16, dur=1.8, orbit=-4)
    A.pose(U, x1 + 0.1, {"larm.swing": 150, "larm.raise": 24, "head.nod": -2})
    x2 = sub(2) - 0.1                                                           # "noodles": broth, nothing but broth
    cam(x2, 7.5, 2.1, 9.0, -14.0, el=34.0, ty=0.8, push=0.2, dur=1.6, orbit=6)
    cue(x2 + 0.1, "drip" if False else "ui_drop_1", 0.4)
    x3 = sub(3) - 0.1
    H.put(U, frame(x2 + 0.5), yaw=62.0)
    A.pose(U, x2 + 0.5, dict(DOWN))
    U.face(x3, "teary")
    A.pose(U, x3, dict(DOWN, **{"torso.pitch": 14, "head.nod": 0, "head.tilt": 8}))
    cam(x3, 3.9, 4.2, 7.8, 38.0, el=0.0, ty=-0.4, push=0.1, dur=1.4, orbit=3)
    t = a + d
    cue(t - 0.05, "sniff", 0.7)
    # ---------------------------------------------------------------- 8. the thief melts
    t += 0.25
    T.to(t - 0.05, 0.05, brow=-26, pup=1.4, lid=0.0, nod=2, tilt=8)
    cam(t, -3.4, 3.1, 7.6, -40.0, el=0.0, ty=-0.4, push=0.16, dur=1.5, orbit=3)
    T.to(t + 0.25, 0.5, tear=0.9)
    T.layer("jaw", t + 0.2, t + 1.1, lambda q: 0.2 + 0.1 * math.sin(q * 30))
    cue(t + 0.4, "whimper", 0.6)
    t += 1.2
    T.to(t - 0.1, 0.18, aR=-50, oR=20)                                          # into the sack on his back
    cue(t, "cloth_3", 0.8)
    te = t + 0.45
    T.to(te - 0.05, IN, cash=1)
    T.to(te, 0.14, aR=98, oR=-4, lean=8)
    cue(te + 0.05, "ui_confirm_2", 0.7)
    T.to(te, 0.3, x=-0.9, yaw=-72)
    U.face(te, "blank")
    U.face(te + 0.4, "shock")
    A.pose(U, te - 0.3, dict(DOWN))
    cam(t, 0.7, 4.2, 22.5, -8.0, el=3.0, ty=-0.4, push=0.14, dur=2.6, orbit=8)
    mark["gift"] = te
    t = say(T, "t6", te + 0.25, power=0.85)
    # ---------------------------------------------------------------- 9. "serius, nih?!"
    t += 0.05
    T.to(t, IN, cash=0)
    T.to(t + 0.05, 0.15, aR=10, oR=10, tear=0.0, brow=-8, tilt=0)
    U.held = [["cash", t, 0.0]]
    A.pose(U, t, {"rarm.swing": 150, "rarm.raise": 14, "larm.swing": 60, "larm.raise": 40, "torso.pitch": -6, "head.nod": -8}, face="joy")
    J.hop(U, t + 0.05, height=1.2, scene=S, arms=0.0)
    A.pose(U, t + 0.42, {"rarm.swing": 150, "rarm.raise": 14, "larm.swing": 60, "larm.raise": 40})
    S.effect(t + 0.2, "sparkle", pos=(2.6, 0.8, 6.6), size=0.9)
    cue(t + 0.1, "twinkle", 0.8)
    cam(t, 3.7, 5.0, 13.0, 34.0, el=-4.0, ty=-0.4, push=0.1, dur=1.5)
    t = say(U, "u4", t + 0.1, "happy", "joy") + 0.1
    # ---------------------------------------------------------------- 10. noodles with two eggs, and joget
    d0 = frame(t)
    nb = 14
    d1 = d0 + nb * BEAT
    mark["party"], mark["party_end"] = d0, d1
    U.held[0][2] = d0
    ph = lambda q: (q - d0) / BEAT  # noqa
    tx, ty_, tz = 7.5, 0.8, 1.5
    e1, e2 = d0 + 1 * BEAT, d0 + 2 * BEAT
    lib("bowl_broth", vis=[(0.0, True), (d0, False)], pos=(tx, ty_, tz))
    bounce = [(0.0, tx, ty_, 0.0, tz, 0.0, 1.0)]
    q = d0
    while q < d1:
        h = max([0.28 * math.exp(-(q - e) * 9) * abs(math.sin((q - e) * 22)) for e in (e1, e2, d0) if q >= e] or [0])
        if q > d0 + 4 * BEAT:
            h = 0.3 * abs(math.sin(math.pi * ph(q)))                              # the bowl dances too
        bounce.append((q, tx, ty_, 0.0, tz + h, 0.0, 1.0))
        q += 1 / FPS
    lib("bowl_full", bounce, [(0.0, False), (d0, True)], (tx, ty_, tz))
    for e, ex, ey, yw in ((e1, 0.42, 0.25, 20.0), (e2, -0.45, -0.1, 200.0)):
        K = [(0.0, tx + ex, ty_ + ey, yw, 9.0, 0.0, 1.0), (e - 0.3, tx + ex, ty_ + ey, yw, 8.0, 0.0, 1.0)]
        K += [(e - 0.3 + 0.05 * i, tx + ex, ty_ + ey, yw + 60 * i, 8.0 - (8.0 - tz - 1.25) * (i / 6) ** 2, 0.0, 1.0) for i in range(1, 7)]
        K += [(p[0], p[1] + ex, p[2] + ey, yw + 360, p[4] + 1.25, 0.0, 1.0) for p in bounce if p[0] > e + 0.01]
        lib("fried_egg", K, [(0.0, False), (e - 0.3, True)], (tx + ex, ty_ + ey, 9.0))
        cue(e, "plate_%d" % (1 if ex > 0 else 3), 0.7)
        cue(e, "hit_soft_1", 0.6)
    cue(d0, "sizzle", 0.5)
    c = cam(d0, tx, 2.5, 9.0, -8.0, el=27.0, ty=0.8, push=0.18, dur=4 * BEAT, orbit=14)
    H.shake(c, e1, e1 + 0.18, 0.008)
    H.shake(c, e2, e2 + 0.18, 0.008)
    H.put(U, d0, x=2.6, y=1.0, yaw=12.0)
    A.pose(U, d0 + 0.02, dict(DOWN), face="joy")
    T.to(d0 - 0.01, 0.01, x=-2.9, y=1.0, yaw=-12)
    T.to(d0, 0.2, brow=-8, pup=1.2, lid=0, lean=0, aL=0, aR=0, oL=0, oR=0, nod=4)
    sn = lambda q: math.sin(math.pi * ph(q))  # noqa
    T.layer("z", d0, d1, lambda q: 0.7 * abs(sn(q)), fade=0.05)
    T.layer("roll", d0, d1, lambda q: 13 * sn(q))
    T.layer("tilt", d0, d1, lambda q: -12 * sn(q))
    T.layer("aL", d0, d1, lambda q: 90 + 60 * sn(q))
    T.layer("aR", d0, d1, lambda q: 90 - 60 * sn(q))
    T.layer("oL", d0, d1, lambda q: 30)
    T.layer("oR", d0, d1, lambda q: 30)
    T.layer("jaw", d0, d1, lambda q: 0.35 + 0.3 * math.cos(2 * math.pi * ph(q)))
    T.layer("fL", d0, d1, lambda q: 28 * sn(q))
    T.layer("fR", d0, d1, lambda q: -28 * sn(q))
    T.to(d0 + 10 * BEAT, 2 * BEAT, yaw=348)

    def joget(_a, q):
        if not d0 <= q < d1:
            return {}
        s = sn(q)
        return {"root.z": 0.55 * abs(s), "torso.roll": 13 * s, "head.tilt": -12 * s, "root.yaw": 20 * s, "larm.swing": 75 + 55 * s, "larm.raise": 18,
                "rarm.swing": 75 - 55 * s, "rarm.raise": 18, "lleg.raise": 9 + 9 * s, "rleg.raise": 9 - 9 * s, "torso.pitch": 6 * abs(s)}
    U.layers.append(joget)
    cam(d0 + 4 * BEAT, 2.6, 4.2, 12.5, 4.0, el=-4.0, ty=1.0, push=0.1, dur=2 * BEAT, orbit=-14)
    cam(d0 + 6 * BEAT, -2.9, 3.0, 10.5, -8.0, el=-3.0, ty=1.0, push=0.1, dur=2 * BEAT, orbit=14)
    cam(d0 + 8 * BEAT, 0.1, 4.8, 28.0, 4.0, el=4.0, ty=0.0, push=0.12, dur=6 * BEAT, orbit=-22)
    for i in range(4, nb):
        cue(d0 + i * BEAT, "step_tile_%d" % (i % 5), 0.35)
    for i in range(6):
        t0, x0 = d0 + (4.5 + 1.5 * i) * BEAT, (3.6, -4.4, 0.2)[i % 3]
        path = [(t0 + k / 12, x0 + 0.5 * math.sin(k * 0.5 + i), 0.2, 14 * math.sin(k * 0.6), 6.2 + k * 0.28, 0.0, 0.7) for k in range(17)]
        lib("note", path, [(0.0, False), (t0, True), (t0 + 1.3, False)], (x0, 0.2, 6.2))
    # ---------------------------------------------------------------- 11. "besok dateng lagi, ya!"
    t = frame(d1)
    mark["bye"] = t
    H.put(U, t, x=2.6, y=0.0, yaw=40.0)
    A.pose(U, t, dict(DOWN, **{"rarm.swing": 170, "rarm.raise": 12, "larm.raise": 30}), face="happy")
    U.layers.append(lambda a, q, t=t: {"rarm.raise": 22 * math.sin((q - t) * 17)} if t + 0.1 <= q <= t + 2.0 else {})
    T.to(t - 0.01, 0.01, x=-3.4, y=0.6)
    T.to(t, 0.1, yaw=450, brow=0, pup=1.0, nod=0)
    cam(t, 2.4, 4.6, 10.5, 24.0, el=0.0, ty=0.0, push=0.1, dur=1.6)
    t2 = say(U, "u5", t + 0.12, "happy", "joy") + 0.15
    # ---------------------------------------------------------------- 12. "rugi bandar gue"
    t = frame(t2)
    mark["rugi"] = t
    T.to(t - 0.01, 0.01, x=-8.2, y=1.4)
    T.to(t, 0.02, yaw=354)
    T.to(t, 0.14, aR=96, oR=-10, aL=60, oL=-14, nod=-6, pz=-14, brow=-6)
    T.to(t, IN, pouch=1)
    cam(t, -8.2, 3.6, 9.4, -6.0, el=1.0, ty=1.6, push=0.12, dur=3.4, orbit=8)
    m0 = t + 0.4
    cue(m0, "cloth_1", 0.6)
    end = m0 + 0.9 + 0.67 + H.dur("t7") + 1.35
    moth(m0, -7.3, 3.4, 2.6, 0.9, land=(-8.2, 1.4, 4.33, end + 0.5))
    T.to(m0 + 0.1, 0.1, pup=0.8, brow=-14)
    T.layer("pz", m0, m0 + 1.5, lambda q, m=m0: 26 * min(1.0, (q - m) / 0.7))
    hit = m0 + 0.9 + 0.67                                                       # the moth sits down on his bald head
    cue(hit, "ui_pop_1", 0.6)
    T.to(hit, 0.1, pz=0, px=0, lid=0.45, nod=0, lean=6, aL=0, oL=8, aR=40)
    t = say(T, "t7", hit + 0.2, power=0.75)
    T.to(t + 0.15, 0.08, lid=1.0)
    T.to(t + 0.35, 0.08, lid=0.45)
    return H.finish(t + 1.1, T)


import json  # noqa
SUBS = [p[0] for p in json.load(open(os.path.join(os.path.dirname(os.path.dirname(B)), "stories", "tuyul", "subs.json")))["u3"]]


def music(m, k):
    m.tiptoe(0.75, k["wallet"])
    m.tiptoe(k["box"] + 0.1, k["wake"] - 1.6)
    m.add(k["wake"] + 0.1, gong(), 0.4)
    m.chase(k["wake"] + 0.72, k["talk"] - 0.1)
    m.sad(k["sad"] + 0.3, k["party"] - 1.7)
    m.party(k["party"], k["party_end"], BEAT)
    m.tiptoe(k["bye"] + 0.1, k["rugi"] + 1.6, 0.24)
    m.button(k["stop"])


def gong():
    import komedi_band
    return komedi_band.gong()
