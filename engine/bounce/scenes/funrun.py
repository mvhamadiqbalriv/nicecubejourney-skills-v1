"""Genderuwo Ikut Fun Run: a huge genderuwo chases Ucup through a 5K, Ucup wins, and it was only about his shoelace.

The race runs along +y towards the camera: start y = 0, finish y = 190.
Trend: running and healthy New Year resolutions. Borrowed clip: record scratch.
"""
import math
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import act as A, fall as FA, jump as J  # noqa
from komedi import Show, Puppet, DOWN, FPS, frame  # noqa

REST = dict(x=300.0, y=-300.0, z=0.0, yaw=0.0, lean=0.0, roll=0.0, nod=0.0, tilt=0.0, turn=0.0, jaw=0.0, brow=-8.0, px=0.0, pz=0.0, pup=1.0, lid=0.0,
            aL=0.0, aR=0.0, oL=8.0, oR=8.0, lL=0.0, lR=0.0, medal=0.0)
FAR = 300.0


def rig(b, n):
    T, R = [i / FPS for i in range(n)], range(n)
    piv = {"gd_body": [(T[i], -b["lean"][i], b["roll"][i], 0) for i in R],
           "gd_head": [(T[i], b["nod"][i] + 0.5 * b["lean"][i], b["tilt"][i], b["turn"][i]) for i in R],
           "gd_mouth": [(T[i], 0, 0, 0, 1.0 - 0.15 * min(1.0, b["jaw"][i]), 1, 0.15 + 1.05 * max(0.0, b["jaw"][i])) for i in R],
           "gd_armL": [(T[i], b["aL"][i], b["oL"][i], 0) for i in R], "gd_armR": [(T[i], b["aR"][i], -b["oR"][i], 0) for i in R],
           "gd_legL": [(T[i], b["lL"][i], 0, 0) for i in R], "gd_legR": [(T[i], b["lR"][i], 0, 0) for i in R],
           "gd_medal": [(T[i], 0, 0, 0, 1.0 if b["medal"][i] > 0.5 else 0.001) for i in R],
           "gd_browL": [(T[i], 0, b["brow"][i], 0) for i in R], "gd_browR": [(T[i], 0, -b["brow"][i], 0) for i in R]}
    for s in "LR":
        piv["gd_pup" + s] = [(T[i], b["pz"][i], 0, b["px"][i], b["pup"][i], 1.0, b["pup"][i]) for i in R]
        piv["gd_lid" + s] = [(T[i], 0, 0, 0, 1, 1, max(0.001, min(1.0, b["lid"][i]))) for i in R]
    return piv


def build():
    H = Show("funrun", "jalan_lari")
    S, cam, cue, say, mark, BEAT = H.S, H.cam, H.cue, H.say, H.mark, H.beat
    U = S.actor("ucup", avatar="kai", x=1.2, y=7.0, yaw=0)
    U.worn = "ucup_lari"
    N = S.actor("nenek", avatar="grandma", x=-2.6, y=1.0, yaw=0)
    N.held = [["tongkat", -1.0, 99.0]]
    X = {n: S.actor(n, avatar=n, x=FAR + 4 * i, y=-300.0, yaw=0) for i, n in enumerate(("milo", "mia", "nora", "theo"))}
    O = S.actor("ojek", avatar="pizza_guy", x=FAR + 20, y=-300.0, yaw=0)
    P = Puppet("gende", REST, rig, raw=("medal",))

    def lib(prop, pos, yaw=0.0, path=None, vis=None, scale=1.0):
        S.props.append(dict(kind="lib", prop=prop, pos=pos, yaw=yaw, scale=scale, **({"path": path} if path else {}), **({"vis": vis} if vis else {})))

    def lari(a, t0, t1, x, y0, v, hz=3.0, amp=45.0, lean=10.0, arms="run"):
        """Run along +y at v studs/s; hz leg cycles a second. arms: run, limp, up or none."""
        H.put(a, t0, x=x, y=y0, yaw=0.0)
        a.ch["root.y"].key(t1 - 0.003, y0 + v * (t1 - t0), "linear")       # just before a put() on the same cut

        def lay(_a, q):
            if not t0 - 0.001 <= q < t1 - 0.001:
                return {}
            s = math.sin(2 * math.pi * hz * (q - t0) + 0.6)
            d = {"lleg.swing": amp * s, "rleg.swing": -amp * s, "torso.pitch": lean, "head.nod": -0.7 * lean, "torso.roll": 3 * s,
                 "root.z": 0.35 * (1 - abs(s)) * min(1.0, v / 10.0) - 2.0 * (1 - math.cos(math.radians(amp * s)))}
            if arms == "run":
                d.update({"larm.swing": 30 - 60 * s, "rarm.swing": 30 + 60 * s})
            elif arms == "limp":
                d.update({"larm.swing": 18 - 16 * s, "rarm.swing": 18 + 16 * s, "head.tilt": 7 * s})
            elif arms == "up":
                d.update({"larm.raise": 128 + 18 * s, "rarm.raise": 128 - 18 * s})
            elif arms == "wave":
                d.update({"larm.swing": 20 - 25 * s, "rarm.raise": 135 + 18 * math.sin(q * 16)})
            return d
        a.layers.append(lay)

    def glari(t0, t1, x, y0, v, hz=2.0, amp=42.0, shake=None, gain=0.8, reach=False):
        """The genderuwo runs: every footfall is a thud."""
        P.to(t0 - 0.01, 0.01, x=x, y=y0, yaw=0.0)
        P.layer("y", t0, t1, lambda q: v * (q - t0), fade=0.001)
        P.to(t1 - 0.01, 0.01, y=y0 + v * (t1 - t0))
        P.keys["y"][-1] = (t1 + 0.0005, t1 + 0.001, y0 + v * (t1 - t0))
        P.to(t0, 0.05, lean=14)
        w = lambda q: math.sin(2 * math.pi * hz * (q - t0))  # noqa
        for ch, g in (("lL", 1), ("lR", -1)):
            P.layer(ch, t0, t1, lambda q, g=g: g * amp * w(q), fade=0.04)
        for ch, g in (("aL", -1), ("aR", 1)):
            P.layer(ch, t0, t1, (lambda q, g=g: 95 + 14 * g * w(q)) if reach else (lambda q, g=g: 12 + 50 * g * w(q)), fade=0.04)
        P.layer("roll", t0, t1, lambda q: 5 * w(q), fade=0.04)
        P.layer("z", t0, t1, lambda q: 0.8 * (1 - abs(w(q))) - 3.2 * (1 - math.cos(math.radians(amp * w(q)))), fade=0.04)
        i, q = 0, t0 + 0.25 / hz
        while q < t1:
            cue(q, "bodyfall_%d" % (i % 5), gain)
            if shake:
                H.shake(shake, q, q + 0.16, 0.009)
            q += 0.5 / hz
            i += 1

    def confetti(t, x, y, n=2, dur=4.0):
        for j in range(n):
            K = [(0.0, x, y, 0.0, 9.0, 0.0, 0.02), (t, x, y, 0.0, 7.0, 0.0, 0.05), (t + 0.18, x, y, 25.0 + 60 * j, 11.0 + 2 * j, 0.0, 1.0),
                 (t + dur, x + 1.5 - 3 * j, y, 170.0 + 60 * j, 0.5 + 3 * j, 0.0, 1.0)]
            lib("confetti", (x, y, 9.0), path=K, vis=[(0.0, False), (t, True), (t + dur, False)])

    cue(0.0, "amb_street", 0.22)
    lib("gapura_start", (0, 0, 0))
    lib("gapura_finis", (0, 190, 0))
    lib("plang_5m", (6.2, 13.0, 0.0), yaw=8.0)
    # ---------------------------------------------------------------- 1. overtaken by grandma
    A.pose(U, 0.0, dict(DOWN), face="worried")
    A.pose(N, 0.0, dict(DOWN), face="happy")
    x = frame(0.12 + H.sub("u1", 1) - 0.1)
    e = 0.12 + H.dur("u1")
    lari(U, 0.0, frame(e), 1.2, 7.0, 2.4, 1.7, 24, 16, "limp")
    lari(N, 0.0, 3.0, -2.6, 0.5, 13.0, 4.0, 42, 12, "run")
    H.put(N, 3.05, x=FAR, y=-300.0)
    cam(0.0, -0.4, 4.7, 17.5, 6.0, el=2.0, push=0.12, dur=2.4, orbit=5, follow=U)
    H.steps(0.05, 1.7, 0.125, 0.5)
    cue(0.75, "whoosh_1", 0.5)
    U.face(0.0, "worried")
    say(U, "u1", 0.12, "worried", "talk")
    cam(x, 1.6, 7.2, 33.0, -6.0, el=2.0, ty=0.0, push=0.12, dur=1.6, orbit=4, follow=U)
    # ---------------------------------------------------------------- 2. the lace, and a shadow
    t = frame(e)
    mark["shadow"] = t
    H.put(U, t, x=1.2, y=16.0, yaw=0.0)
    A.pose(U, t - 0.02, dict(DOWN, **{"torso.pitch": 8}), face="worried")
    c = cam(t, 1.5, 0.55, 5.8, 18.0, el=24.0, ty=16.6, push=0.1, dur=1.5, orbit=3)
    K = [(0.0, 0.8, 3.0, 0.0, 0.05, 0.0, 0.85), (t, 0.8, 3.0, 0.0, 0.05, 0.0, 0.85)]
    for i in range(3):
        q = t + 0.12 + 0.46 * i
        K += [(q, 0.8, 3.0 + 3.6 * i, 0.0, 0.05, 0.0, 0.85), (q + 0.13, 0.8, 6.6 + 3.6 * i, 0.0, 0.05, 0.0, 0.85)]
        cue(q + 0.1, "bodyfall_%d" % i, 0.8 + 0.2 * i)
        cue(q + 0.1, "band:kendang", 0.7)
        H.shake(c, q + 0.1, q + 0.28, 0.012)
    t2 = frame(t + 1.5)
    lib("bayangan", (0.8, 3.0, 0.02), path=K, vis=[(0.0, False), (t, True), (t2, False)])
    # ---------------------------------------------------------------- 3. here he comes
    t = t2
    mark["see"] = t
    H.put(U, t, x=3.4, y=11.5, yaw=0.0)
    A.pose(U, t - 0.02, dict(DOWN), face="blank")
    A.pose(U, t + 0.7, {"head.turn": 34, "torso.twist": 0})
    e = t + 0.12 + H.dur("g1")
    c = cam(t, 1.0, 6.4, 27.0, 2.0, el=-1.0, ty=5.0, push=0.08, dur=2.0, orbit=4)
    glari(t, frame(e), -1.4, -30.0, 16.0, shake=c)
    P.to(t, 0.05, brow=-10)
    say(P, "g1", t + 0.12, power=1.1)
    # ---------------------------------------------------------------- 4. "waaa! genderuwo!"
    t = frame(e)
    mark["scare"] = t
    H.put(U, t, x=3.2, y=13.0, yaw=0.0)
    P.to(t, 0.02, x=0.4, y=5.0, lean=6)
    P.to(t, 0.1, aL=0, aR=0)
    A.pose(U, t - 0.02, dict(DOWN, **{"larm.swing": 20, "larm.raise": 62, "rarm.swing": 20, "rarm.raise": 62, "torso.pitch": -8}), face="shock")
    c = cam(t, 2.9, 4.6, 8.8, 0.0, el=-1.0, ty=13.0, push=0.08, dur=1.4, orbit=3, crash=0.7)
    H.shake(c, t + 0.15, t + 0.7, 0.012)
    e = say(U, "u2", t + 0.05, "shock", "scream")
    H.tremble(U, t, e, 3.0)
    # ---------------------------------------------------------------- 5. the chase
    t = frame(e)
    mark["chase"] = t
    e = frame(t + 0.1 + H.dur("g2") + 0.05)
    A.pose(U, t - 0.02, dict(DOWN), face="scream")
    lari(U, t, e, 0.0, 34.0, 27.0, 5.0, 66, 14, "run")
    c = cam(t, 0.0, 5.4, 29.0, 45.0, el=3.0, ty=-3.9, push=0.08, dur=1.5, orbit=10, follow=U)
    glari(t, e, 0.0, 25.5, 27.0, hz=2.8, amp=50, shake=c, reach=True, gain=0.4)
    say(P, "g2", t + 0.1, power=1.2)
    U.face(t, "shock")
    H.steps(t, e, 0.1, 0.22)
    cue(t, "whoosh_0", 0.45)
    t = e                                                                        # past everybody
    e = frame(t + 0.03 + H.dur("u3") + 0.05)
    lari(U, t, e, 0.0, 78.0, 27.0, 5.0, 66, 16, "up")
    lari(N, t, e, -4.4, 86.0, 11.0, 4.0, 42, 12, "run")
    lari(X["milo"], t, e, 4.4, 88.0, 10.0, 3.0, 40, 10, "run")
    lari(X["mia"], t, e, -4.0, 98.0, 10.0, 3.0, 40, 10, "run")
    for a in (N, X["milo"], X["mia"]):
        a.face(t + 0.3, "shock")
    c = cam(t, 0.0, 5.0, 19.0, -5.0, el=1.0, push=0.1, dur=1.5, orbit=8, follow=U)
    glari(t, e, 0.0, 67.0, 27.0, hz=2.8, amp=50, shake=c, reach=True, gain=0.35)
    say(U, "u3", t + 0.03, "shock", "scream")
    H.steps(t, e, 0.1, 0.22)
    cue(t + 0.45, "whoosh_1", 0.35)
    cue(t + 0.95, "whoosh_2", 0.35)
    t = e                                                                        # even past the scooter
    mark["ojek"] = t
    e = frame(t + 1.25)
    lari(U, t, e, 0.0, 122.0, 30.0, 6.0, 70, 18, "run")
    H.put(O, t, x=5.0, y=128.0, yaw=0.0)
    O.ch["root.y"].key(e, 128.0 + 17.0 * (e - t), "linear")
    O.layers.append(lambda a, q: {"root.z": 0.75, "lleg.swing": 70, "rleg.swing": 70, "larm.swing": 60, "rarm.swing": 60})
    O.face(t, "blank")
    O.face(t + 0.5, "shock")
    A.pose(O, t + 0.45, {"head.turn": -38})
    lib("motor", (5.0, 128.0, 0.0), path=[(0.0, 5.0, 128.0, 0.0, 0.0, 0.0, 1.0), (t, 5.0, 128.0, 0.0, 0.0, 0.0, 1.0), (e, 5.0, 128.0 + 17.0 * (e - t), 0.0, 0.0, 0.0, 1.0)],
        vis=[(0.0, False), (t, True), (e, False)])
    c = cam(t, 1.5, 4.4, 25.0, 52.0, el=3.0, ty=1.0, push=0.08, dur=1.2, orbit=8, follow=U)
    glari(t, e, 0.0, 109.0, 30.0, hz=2.8, amp=50, reach=True, gain=0.4)
    H.steps(t, e, 0.085, 0.45)
    cue(t + 0.05, "band:sputter", 0.35)
    cue(t + 0.35, "whoosh_0", 0.8)
    H.put(O, e, x=FAR + 20, y=-300.0)
    H.put(X["milo"], t, x=FAR, y=-300.0)
    H.put(X["mia"], t, x=FAR + 4, y=-300.0)
    H.put(N, t, x=FAR + 8, y=-300.0)
    # ---------------------------------------------------------------- 6. winner by accident
    t = e
    mark["finish"] = t
    tb = t + 17.0 / 28.0
    e = frame(tb + 0.4)
    lari(U, t, e, 0.0, 173.0, 28.0, 5.5, 68, 14, "up")
    P.to(t, 0.01, x=FAR, y=-300.0, lean=0)
    lib("pita", (0, 190.4, 0), vis=[(0.0, False), (t, True), (tb, False)])
    c = cam(t, 0.0, 7.4, 37.0, -8.0, el=2.0, ty=191.0, push=0.2, dur=1.0, orbit=6)
    confetti(tb, 0.0, 192.0, 2, 4.2)
    cue(tb, "band:terompet", 0.55)
    cue(tb, "band:sorak", 0.5)
    cue(tb, "ui_pop_1", 0.8)
    t = e
    H.put(U, t, x=0.0, y=199.0, yaw=0.0)
    A.pose(U, t - 0.02, dict(DOWN, **{"torso.pitch": 14}), face="blank")
    zb = [(0.0, 0.0, 191.0, 0.0, 44.0, 0.0, 1.0), (t + 0.05, 0.0, 191.0, 0.0, 44.0, 0.0, 1.0), (t + 0.32, 0.0, 191.0, 0.0, 18.4, 0.0, 1.0),
          (t + 0.44, 0.0, 191.0, 0.0, 20.2, 0.0, 1.0), (t + 0.56, 0.0, 191.0, 0.0, 19.0, 0.0, 1.0)]
    lib("papan_juara", (0.0, 191.0, 44.0), path=zb)
    c = cam(t, 0.0, 11.4, 50.0, 0.0, el=-1.0, ty=196.0, push=0.12, dur=1.1, orbit=4)
    H.shake(c, t + 0.32, t + 0.6, 0.012)
    cue(t + 0.32, "metal_heavy_1", 0.8)
    # ---------------------------------------------------------------- 7. "hah? gue... juara?"
    t = frame(t + 1.05)
    mark["win"] = t
    A.pose(U, t - 0.02, dict(DOWN))
    md = [(0.0, 0.0, 199.8, 0.0, 9.0, 0.0, 0.85), (t + 0.08, 0.0, 199.8, 0.0, 9.0, 0.0, 0.85), (t + 0.3, 0.0, 199.8, 0.0, 3.75, 0.0, 0.85),
          (t + 0.38, 0.0, 199.8, 0.0, 4.15, 0.0, 0.85), (t + 0.46, 0.0, 199.8, 0.0, 3.95, 0.0, 0.85)]
    cam(t, 0.0, 4.2, 9.8, 6.0, el=0.0, ty=199.0, push=0.14, dur=2.2, orbit=4)
    cue(t + 0.3, "metal_1", 0.5)
    A.pose(U, t + 0.32, {"head.nod": 12})
    A.pose(U, t + 0.75, {"head.nod": 0, "head.tilt": 9})
    t = say(U, "u4", t + 0.5, "blank", "talk")
    # ---------------------------------------------------------------- 8. "tali sepatu lu lepas."
    t = frame(t)
    mark["arrive"] = t
    H.put(U, t, x=2.9, y=199.0, yaw=0.0)
    md += [(t - 1 / FPS, 0.0, 199.8, 0.0, 3.95, 0.0, 0.85), (t, 2.9, 199.8, 0.0, 3.95, 0.0, 0.85)]
    A.pose(U, t - 0.02, dict(DOWN), face="blank")
    A.pose(U, t + 0.35, {"head.turn": 36, "head.nod": -10})
    c = cam(t, -0.6, 5.9, 28.0, 3.0, el=1.0, ty=198.0, push=0.1, dur=2.0, orbit=4)
    glari(t, t + 0.8, -3.0, 184.4, 17.0, shake=c)
    P.to(t + 0.8, 0.15, lean=26, aL=30, aR=30, nod=-4, lid=0.3)
    a = t + 0.75
    P.layer("lean", a, a + 6.5, lambda q: 4 * math.sin(q * 11))                       # out of breath
    P.to(a + H.sub("g3", 1) - 0.1, 0.15, aR=48, oR=30, yaw=338, px=-14, pz=-22, lid=0.1)
    x = frame(a + H.sub("g3", 1) + 0.55)
    cam(x, 3.3, 0.8, 6.8, 16.0, el=20.0, ty=199.6, push=0.18, dur=1.4, orbit=3)
    say(P, "g3", a, power=0.9)
    z = a + H.sub("g3", 2) + 0.36
    cue(z, "viral:record-scratch", 0.9)
    mark["scratch"] = z
    # ---------------------------------------------------------------- 9. nobody says anything for a moment
    t = frame(z + 0.55)
    P.to(t - 0.42, 0.2, aR=0, aL=0, oR=8)
    P.to(t - 0.01, 0.01, x=-3.8, y=197.4)
    A.pose(U, t - 0.05, dict(DOWN, **{"head.nod": 16}))
    cam(t, 2.7, 4.3, 9.6, -6.0, el=0.0, ty=199.0, push=0.12, dur=3.0, orbit=4)
    A.pose(U, t + 0.4, {"head.nod": -8, "head.turn": 32})
    cue(t + 0.4, "wood_knock_1", 0.8)
    t = say(U, "u5", t + 0.6, "blank", "talk")
    t = frame(t)
    P.to(t - 0.01, 0.1, lean=6, aR=0, aL=0, oR=8, px=-10, pz=-12, lid=0.0, brow=-12, yaw=338, nod=0)
    P.to(t + 0.2, 0.2, tilt=8)
    cam(t, -3.6, 8.3, 13.0, -8.0, el=0.0, ty=197.4, push=0.12, dur=2.2, orbit=4)
    t = say(P, "g4", t + 0.05, power=0.75)
    # ---------------------------------------------------------------- 10. every year
    t = frame(t)
    mark["sad"] = t
    crowd = [(N, -5.2, -3.0), (X["milo"], 5.4, -3.4), (X["mia"], -2.4, 0.6), (X["nora"], 2.6, 0.2), (X["theo"], 5.8, 1.6)]
    for a, px, py in crowd:
        H.put(a, t, x=px, y=py, yaw=0.0)
        A.pose(a, t - 0.02, dict(DOWN), face="happy")
    P.to(t - 0.01, 0.01, x=0.0, y=-6.4, yaw=0.0, tilt=0, lean=0, px=0, pz=0, brow=-4, nod=0)
    a = t + 0.08
    v = frame(a + H.sub("g5", 2) + 0.42)
    P.to(t, 0.1, aR=165, oR=-24)
    P.layer("oR", t, v, lambda q: 16 * math.sin(q * 13))                            # "hi everybody"
    cam(t, 0.0, 6.4, 33.0, 5.0, el=2.0, ty=-3.0, push=0.12, dur=2.6, orbit=4)
    for i, (w, px, py) in enumerate(crowd):
        q = a + H.sub("g5", 1) + 0.1 * i
        A.pose(w, q, {"head.turn": 60 if px < 0 else -60})
        w.face(q + 0.12, "shock")
        H.put(w, v, x=FAR + 4 * i, y=-300.0)
        S.effect(v, "dust", pos=(px, py, 0.4), n=6, size=0.9, spread=2.2, dur=0.6)
    cue(v, "whoosh_0", 1.0)
    cue(v, "ui_pop_3", 0.7)
    x = frame(a + H.sub("g5", 3) + 0.12)
    P.to(x - 0.05, 0.25, aR=0, oR=8, brow=-24, lid=0.28, jaw=0.0)
    cam(x, 0.0, 7.9, 15.0, -4.0, el=0.0, ty=-6.4, push=-0.12, dur=1.6, orbit=3)
    P.to(x + 0.25, 0.2, turn=20, px=8)
    P.to(x + 0.75, 0.2, turn=-20, px=-8)
    e = say(P, "g5", a, power=0.75)
    # ---------------------------------------------------------------- 11. the medal
    t = frame(e + 0.5)
    mark["give"] = t
    H.put(U, t, x=2.3, y=199.6, yaw=72.0)
    P.to(t - 0.01, 0.01, x=-3.0, y=198.6, yaw=318.0, turn=0, px=-6, pz=-14, lid=0.1)
    P.to(t, 0.1, lean=20, nod=-4, brow=-14)
    A.pose(U, t - 0.02, dict(DOWN, **{"larm.swing": 105, "rarm.swing": 105, "larm.raise": 4, "rarm.raise": 4, "head.nod": -16}), face="happy")
    a = t + 0.08
    g = a + H.sub("u6", 1) + 0.55
    A.pose(U, g - 0.3, {"larm.swing": 150, "rarm.swing": 150})
    U.layers.append(lambda _a, q, g=g: {"root.z": 0.9 * max(0.0, math.sin(math.pi * (q - g + 0.3) / 0.75))} if g - 0.3 < q < g + 0.45 else {})
    md += [(t - 1 / FPS, 2.9, 199.8, 0.0, 3.95, 0.0, 0.85), (t, 0.9, 200.2, 30.0, 4.6, 0.0, 0.85), (g - 0.3, 0.9, 200.2, 30.0, 4.6, 0.0, 0.85), (g, -0.7, 201.4, 40.0, 7.4, 0.0, 0.85)]
    lib("medali", (0.0, 199.8, 9.0), path=md, vis=[(0.0, False), (mark["win"], True), (g, False)])
    P.to(g, 0.01, medal=1)
    cue(g, "twinkle", 0.9)
    cam(t, -0.6, 5.9, 24.0, -4.0, el=1.0, ty=199.0, push=0.12, dur=2.0, orbit=5)
    e = say(U, "u6", a, "happy", "talk")
    t = frame(e)
    P.to(t - 0.01, 0.01, yaw=350.0)
    P.to(t, 0.1, lean=0, pz=-28, px=0, lid=0.0, nod=-6, brow=-18)
    P.to(t + 0.45, 0.1, pz=0, nod=4, pup=1.2, jaw=0.2)
    cam(t, -3.0, 7.6, 13.6, 4.0, el=0.0, ty=198.6, push=0.14, dur=1.5, orbit=4)
    t = say(P, "g6", t + 0.4, power=1.1)
    # ---------------------------------------------------------------- 12. joget; the podium jumps when he lands
    d0 = frame(t)
    nb = 13
    d1 = frame(d0 + nb * BEAT)
    mark["party"], mark["party_end"] = d0, d1
    ph = lambda q: math.pi * (q - d0) / BEAT  # noqa
    sn = lambda q: math.sin(ph(q))  # noqa
    up = lambda q: abs(math.sin(ph(q)))  # noqa
    cx, cy = 1.4, 208.0
    H.put(U, d0, x=cx, y=cy, yaw=0.0)
    H.put(N, d0, x=cx + 4.6, y=cy, yaw=0.0)
    for w in (U, N):
        A.pose(w, d0 - 0.02, dict(DOWN), face="joy")
    U.face(d0 + 5 * BEAT, "happy")
    U.face(d0 + 7 * BEAT, "joy")
    P.to(d0 - 0.01, 0.01, x=cx - 4.9, y=cy, yaw=0.0)
    P.to(d0, 0.1, oL=-16, oR=-16, pup=1.15, brow=-6, jaw=0.3, nod=0, px=0, pz=0)
    K, q = [(0.0, cx, cy, 0.0, 0.0, 0.0, 1.0), (d0, cx, cy, 0.0, 0.0, 0.0, 1.0)], d0 + 1 / FPS
    while q < d1:
        K.append((q, cx, cy, 0.0, 0.34 * (1 - up(q)) ** 2, 0.0, 1.0))
        q += 1 / FPS
    lib("podium", (cx, cy, 0.0), path=K, vis=[(0.0, False), (d0, True), (d1, False)])
    P.layer("z", d0, d1, lambda q: 1.6 + 1.5 * up(q), fade=0.001)
    P.layer("roll", d0, d1, lambda q: 9 * sn(q))
    P.layer("tilt", d0, d1, lambda q: -8 * sn(q))
    P.layer("jaw", d0, d1, lambda q: 0.35 + 0.25 * math.cos(2 * ph(q)))
    for ch, g in (("aL", 1), ("aR", -1)):
        P.layer(ch, d0, d1, lambda q, g=g: 95 + 60 * g * sn(q))
    for ch, g in (("lL", 1), ("lR", -1)):
        P.layer(ch, d0, d1, lambda q, g=g: 16 * g * sn(q))

    def joget(top, gg):
        def lay(_a, q):
            if not d0 - 0.001 <= q < d1 - 0.001:
                return {}
            s = gg * sn(q)
            return {"root.z": top + 1.0 * (1 - up(q)) ** 0.7 * min(1.0, (q - d0) * 6), "torso.roll": 12 * s, "head.tilt": -11 * s, "root.yaw": 16 * s, "larm.swing": 75 + 55 * s, "larm.raise": 18,
                    "rarm.swing": 75 - 55 * s, "rarm.raise": 18, "lleg.raise": 9 + 9 * s, "rleg.raise": 9 - 9 * s}
        return lay
    U.layers.append(joget(2.45, 1))
    N.layers.append(joget(1.15, -1))
    cam(d0, 0.0, 7.2, 38.0, 0.0, el=1.0, ty=cy, push=0.14, dur=4 * BEAT, orbit=12)
    cam(d0 + 4 * BEAT, cx - 4.9, 8.6, 17.0, 8.0, el=-2.0, ty=cy, push=0.1, dur=3 * BEAT, orbit=10)
    cam(d0 + 7 * BEAT, cx + 2.4, 5.4, 17.5, -8.0, el=0.0, ty=cy, push=0.1, dur=2 * BEAT, orbit=-10)
    cam(d0 + 9 * BEAT, 0.0, 7.4, 42.0, 6.0, el=2.0, ty=cy, push=0.16, dur=4 * BEAT, orbit=-26)
    confetti(d0 + 0.1, 0.0, cy + 1, 2, 3.4)
    confetti(d0 + 6 * BEAT, 0.0, cy + 1, 2, d1 - d0 - 6 * BEAT)
    for i in range(nb):
        cue(d0 + i * BEAT, "bodyfall_%d" % (i % 5), 0.45)
        cue(d0 + i * BEAT, "punch_light_%d" % (i % 5), 0.3)
    # ---------------------------------------------------------------- 13. he never tied it
    t = d1
    mark["bye"] = t
    H.put(N, t, x=FAR, y=-300.0)
    P.to(t - 0.01, 0.01, x=-3.0, y=200.0, yaw=0.0)
    P.to(t, 0.1, aL=0, aR=0, oR=8, jaw=0.0, brow=-6, pup=1.0)
    P.to(t + 0.1, 0.15, aL=150, oL=-22)
    P.layer("oL", t + 0.1, t + 1.5, lambda q: 14 * math.sin(q * 13))
    a = t + 0.08
    fall = frame(a + H.sub("u7", 1) + 0.72)
    A.pose(U, t - 0.02, dict(DOWN), face="joy")
    lari(U, t, fall, 1.9, 203.4, 3.6, 1.9, 28, 0, "wave")
    cam(t, -0.5, 5.2, 20.0, -3.0, el=0.0, ty=206.0, push=0.12, dur=1.6, orbit=3)
    say(U, "u7", a, "happy", "joy")
    U.face(fall, "shock")
    FA.trip_fall(U, fall, 1, S)
    cue(fall, "ui_drop_1", 0.6)
    cue(fall + 0.19, "bodyfall_0", 1.2)
    cue(fall + 0.19, "hit_soft_1", 0.9)
    mark["down"] = fall
    P.to(fall + 0.3, 0.12, aL=0, oL=8, lid=0.0, brow=0)
    # ---------------------------------------------------------------- 14. "kan. udah gue bilang."
    t = frame(fall + 0.62)
    mark["flat"] = t
    P.to(t - 0.01, 0.01, x=-1.6, y=203.6, yaw=346.0)
    P.to(t, 0.1, nod=-20, pz=-20, px=-8, lid=0.25)
    cam(t, -0.4, 4.4, 26.0, 4.0, el=11.0, ty=206.5, push=0.1, dur=2.6, orbit=3)
    a = t + 0.4
    P.to(a + H.sub("g7", 1) - 0.25, 0.14, nod=0, pz=0, px=0, yaw=358, lid=0.42)
    x = frame(a + H.sub("g7", 1) - 0.08)
    cam(x, -1.6, 8.0, 13.6, 2.0, el=0.0, ty=203.6, push=0.14, dur=2.2, orbit=2)
    end = say(P, "g7", a, power=0.7)
    P.to(end + 0.35, 0.05, lid=1.0)
    P.to(end + 0.46, 0.06, lid=0.42)
    return H.finish(end + 1.35, P)


def music(m, k):
    import komedi_band
    m.tiptoe(0.0, k["shadow"], 0.2)
    m.add(k["scare"], komedi_band.gong(), 0.55)
    m.chase(k["scare"] + 0.15, k["finish"] + 0.6)
    m.tiptoe(k["arrive"], k["arrive"] + 1.9, 0.2)
    m.sad(k["sad"], k["give"])
    m.tiptoe(k["give"], k["party"] - 0.1, 0.24)
    m.party(k["party"], k["party_end"], 60 / 122.0)
    m.tiptoe(k["bye"], k["down"], 0.2)
    m.button(k["stop"])
