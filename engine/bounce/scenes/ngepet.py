"""Babi Ngepet Nyasar: a were-pig in a sarong only wants to find his way home. Ucup walks him there, and he turns out to be Pak RT.

Trend: year-in-review recaps. Borrowed clip: dun dun dunnn, once, at the reveal.
The set "ronda" has the watch hut (x 3.5) with Pak RT's house right beside it (x -9), and the rest of the lane (x 24..70).
"""
import math
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import act as A, use as US  # noqa
from komedi import Show, Puppet, DOWN, FPS, frame  # noqa

FAR = 300.0
REST = dict(x=FAR, y=-FAR, z=0.0, yaw=0.0, size=1.0, pitch=0.0, lean=0.0, roll=0.0, nod=0.0, tilt=0.0, turn=0.0, jaw=0.0, brow=0.0, px=0.0, pz=0.0, pup=1.0, lid=0.0,
            aL=0.0, aR=0.0, oL=8.0, oR=8.0, eL=10.0, eR=10.0, lL=0.0, lR=0.0, ear=0.0, tear=0.0, spin=0.0, hp=0.0, kompas=0.0, sendal=0.0, buku=0.0)
RAW = ("hp", "kompas", "sendal", "buku", "spin")


def rig(b, n):
    T, R = [i / FPS for i in range(n)], range(n)
    piv = {"ng_body": [(T[i], -b["lean"][i], b["roll"][i], 0) for i in R],
           "ng_head": [(T[i], b["nod"][i] + 0.4 * b["lean"][i], b["tilt"][i], b["turn"][i]) for i in R],
           "ng_mouth": [(T[i], 0, 0, 0, 1.0 - 0.12 * min(1.0, b["jaw"][i]), 1, 0.16 + 1.1 * max(0.0, b["jaw"][i])) for i in R],
           "ng_armL": [(T[i], b["aL"][i], b["oL"][i], 0) for i in R], "ng_armR": [(T[i], b["aR"][i], -b["oR"][i], 0) for i in R],
           "ng_elL": [(T[i], b["eL"][i], 0, 0) for i in R], "ng_elR": [(T[i], b["eR"][i], 0, 0) for i in R],
           "ng_legL": [(T[i], b["lL"][i], 0, 0) for i in R], "ng_legR": [(T[i], b["lR"][i], 0, 0) for i in R],
           "ng_earL": [(T[i], 0, -b["ear"][i] + 3 * math.sin(T[i] * 5), 0) for i in R], "ng_earR": [(T[i], 0, b["ear"][i] - 3 * math.sin(T[i] * 5), 0) for i in R],
           "ng_tail": [(T[i], 0, 0, 16 * math.sin(T[i] * 11)) for i in R], "ng_jarum": [(T[i], 0, 0, b["spin"][i]) for i in R],
           "ng_browL": [(T[i], 0, b["brow"][i], 0) for i in R], "ng_browR": [(T[i], 0, -b["brow"][i], 0) for i in R]}
    for c in ("hp", "kompas", "sendal", "buku"):
        piv["ng_" + c] = [(T[i], 0, 0, 0, 1.0 if b[c][i] > 0.5 else 0.001) for i in R]
    for s in "LR":
        piv["ng_pup" + s] = [(T[i], b["pz"][i], 0, b["px"][i], b["pup"][i], 1.0, b["pup"][i]) for i in R]
        piv["ng_lid" + s] = [(T[i], 0, 0, 0, 1, 1, max(0.001, min(1.0, b["lid"][i]))) for i in R]
        piv["ng_tear" + s] = [(T[i], 0, 0, 0, *((1, 1, b["tear"][i]) if b["tear"][i] > 0.02 else (0.001,) * 3)) for i in R]
    return piv


def build():
    H = Show("ngepet", "ronda")
    S, cam, cue, say, mark, BEAT = H.S, H.cam, H.cue, H.say, H.mark, H.beat
    U = S.actor("ucup", avatar="kai", x=3.4, y=-6.4)
    U.worn = "ucup_ronda"
    U.held = []
    P, R = Puppet("babi", REST, rig, raw=RAW), Puppet("pakrt", REST, rig, raw=RAW)

    def lib(prop, pos, yaw=0.0, path=None, vis=None, scale=1.0):
        S.props.append(dict(kind="lib", prop=prop, pos=pos, yaw=yaw, scale=scale, **({"path": path} if path else {}), **({"vis": vis} if vis else {})))

    def at(p, t, **kw):
        """Puppet p is here, in this pose, on the first frame from the cut at t."""
        pos = {k: v for k, v in kw.items() if k in p.raw}
        if pos:
            p.to(t - 0.005, 0.004, **pos)
        rest = {k: v for k, v in kw.items() if k not in p.raw}
        if rest:
            p.snap(t, **rest)

    STAND = dict(lean=0, roll=0, nod=0, tilt=0, turn=0, brow=0, px=0, pz=0, pup=1, lid=0, aL=0, aR=0, oL=8, oR=8, eL=10, eR=10, lL=0, lR=0, ear=0)

    def gone(p, t):
        p.to(t - 0.005, 0.004, x=FAR, y=-FAR)

    cue(0.0, "amb_night", 0.45)
    # ---------------------------------------------------------------- 1. something in a sarong hits the kentongan
    hit = 0.36
    US.lie(U, -1.0, 3.6, -6.0, z=1.75, yaw=90, dur=0.1, face="sleep")
    U.layers.append(lambda a, q: {"root.z": 7.0 * (q - hit - 0.04) - 9.5 * (q - hit - 0.04) ** 2, "torso.roll": 25 * math.sin((q - hit) * 9), "larm.raise": 70 + 40 * math.sin(q * 40), "rarm.raise": 70 - 40 * math.sin(q * 40),
                                  "lleg.swing": 35 * math.sin(q * 34), "rleg.swing": -35 * math.sin(q * 34)} if hit + 0.04 <= q < hit + 0.74 else {})
    U.face(hit + 0.04, "shock")
    at(P, 0.0, **dict(STAND, lean=70, nod=34, jaw=0.0))
    P.keys["x"].append((-2.0, -1.9, -7.4)); P.keys["y"].append((-2.0, -1.9, -2.6)); P.keys["yaw"].append((-2.0, -1.9, -90.0))
    P.keys["lean"].append((-2.0, -1.9, 70.0)); P.keys["nod"].append((-2.0, -1.9, 34.0))
    P.to(-0.1, hit + 0.1, x=-2.3)
    for ch, s in (("aL", 1), ("aR", -1), ("lL", -1), ("lR", 1)):
        P.layer(ch, 0.0, hit, lambda q, s=s, ch=ch: (70 if ch[0] == "a" else 0) + 55 * s * math.sin(q * 34), fade=0.001)
    P.layer("z", 0.0, hit, lambda q: 0.35 * abs(math.sin(q * 34)), fade=0.001)
    P.to(hit, 0.5, x=-4.0, yaw=-450.0)                                                # bounces off, spinning
    P.layer("z", hit, hit + 0.5, lambda q: 7.0 * (q - hit) - 14.0 * (q - hit) ** 2, fade=0.001)
    P.to(hit, 0.1, lean=-10, aL=120, aR=120, oL=60, oR=60, nod=-10, pup=0.6)
    K = [(0.0, -0.9, -3.6, 90.0, 7.0, 0.0, 1.0), (hit, -0.9, -3.6, 90.0, 7.0, 0.0, 1.0)]
    q = hit
    while q < 4.0:
        q += 1 / FPS
        u = q - hit
        K.append((q, -0.9, -3.6, 90.0, 7.0, 720 * (1 - math.exp(-3.4 * u)) + 26 * math.sin(7 * u) * math.exp(-0.7 * u), 1.0))
    lib("kentongan", (-0.9, -3.6, 7.0), path=K)
    lib("sarung_bale", (5.2, -5.7, 1.72))
    H.steps(0.0, hit, 0.09, 0.5)
    for i, z in enumerate((0.0, 0.2, 0.36, 0.52, 0.72, 0.98)):
        cue(hit + z, "wood_knock_%d" % (i % 5), 1.0 - 0.13 * i)
    cue(hit, "bodyfall_1", 0.9)
    cue(hit + 0.05, "whoosh_1", 0.7)
    S.effect(hit, "dust", pos=(-1.6, -2.6, 2.6), n=8, size=0.7, spread=2.5, dur=0.6)
    c = cam(0.0, 1.5, 4.6, 24.0, 0.0, el=3.0, ty=-3.6, push=0.1, dur=1.3, orbit=5)
    H.shake(c, hit, hit + 0.35, 0.02)
    # ---------------------------------------------------------------- 2. "woi! maling, ya?!"
    t = frame(1.34)
    mark["torch"] = t
    U.held.append(["senter", t, 1e3])
    H.put(U, t, x=2.6, y=-0.8, z=0.0, yaw=30.0)
    A.pose(U, t - 0.05, dict(DOWN, **{"rarm.swing": 60, "rarm.raise": 30, "torso.pitch": 8, "head.nod": -4, "larm.raise": 30}), face="shock")
    A.pose(U, t + 0.12, {"rarm.swing": 72, "rarm.raise": 10})
    U.ch["root.pitch"].key(t - 0.02, 0.0) if "root.pitch" in U.ch else None
    gone(P, t)
    cam(t, 2.4, 4.2, 12.5, -12.0, el=1.0, ty=-0.8, push=0.12, dur=1.8, orbit=-8, crash=0.35)
    cue(t + 0.05, "ui_toggle_1", 0.6)
    cue(t, "whoosh_0", 0.5)
    e = say(U, "u1", t + 0.06, "worried", "shock")
    # ---------------------------------------------------------------- 3. "ngok. eh... permisi, bang."
    t = frame(e)
    mark["quiet"] = t
    H.put(U, t, x=FAR, y=-FAR)
    at(P, t, **dict(STAND, x=-1.0, y=0.6, z=0, yaw=6, aL=150, aR=150, oL=-42, oR=-42, eL=25, eR=25, pup=0.62, ear=0, brow=-10, lean=-6))
    lib("sorot", (-1.0, 0.6, 2.9), vis=[(0.0, False), (t, True), (t + 20.0, False)])
    cam(t, -1.0, 3.7, 12.5, 4.0, el=1.0, ty=0.6, push=0.1, dur=2.6, orbit=5)
    a = t + 0.06
    x = a + H.sub("b1", 1) - 0.1
    P.to(a + 0.7, 0.08, px=-22)                                                        # "did he hear that?"
    P.to(a + 0.95, 0.08, px=22)
    P.to(x, 0.25, aL=20, aR=28, oL=10, oR=10, eL=95, eR=95, px=0, pup=1.0, brow=-6, lean=16, nod=-6)
    H.tremble(P, a, a + 0.6, 1.6, 11)
    e = say(P, "b1", a, power=0.9)
    # ---------------------------------------------------------------- 4. "babi... pakai sarung?!"
    t = frame(e)
    H.put(U, t, x=2.6, y=-0.4, yaw=40.0)
    A.pose(U, t - 0.4, dict(DOWN, **{"rarm.swing": 72, "head.nod": 0, "head.turn": 4}), face="blank")
    gone(P, t)
    cam(t, 2.4, 4.4, 9.8, 4.0, el=1.0, ty=-0.4, push=0.1, dur=1.4, orbit=4)
    a = t + 0.08
    A.pose(U, a + 0.8, {"head.nod": 14, "head.tilt": 9})
    x = frame(a + H.sub("u2", 1) - 0.08)
    say(U, "u2", a, "blank", "talk")
    H.put(U, x, x=FAR, y=-FAR)
    at(P, x, **dict(STAND, x=-1.0, y=0.6, yaw=0, aL=10, aR=10, oL=30, oR=30, eL=60, eR=60, pz=-12, nod=-10))
    P.to(x + 0.35, 0.15, nod=2, pz=0, brow=-8)
    P.layer("yaw", x + 0.3, x + 1.3, lambda q, x=x: 22 * math.sin((q - x - 0.3) * 9))      # shows it off a little
    c = cam(x, -1.0, 1.9, 10.5, -4.0, el=2.0, ty=0.6, push=0.02, dur=0.4, orbit=2)
    c.move(x + 0.3, 0.4, tz=3.7, dist=12.0)
    cue(x + 0.02, "wood_knock_2", 0.7)
    e = a + H.dur("u2")
    # ---------------------------------------------------------------- 5. "ini RT berapa, ya?"
    t = frame(e + 0.05)
    mark["ask"] = t
    H.put(U, t, x=3.5, y=0.4, yaw=52.0)
    A.pose(U, t - 0.4, dict(DOWN, **{"rarm.swing": 45, "head.nod": 0}), face="neutral")
    at(P, t, **dict(STAND, x=-0.9, y=0.8, yaw=-48, aL=20, aR=20, eL=95, eR=95, lean=8, brow=-8))
    P.to(t + 1.2, 0.2, aL=55, oL=45, eL=40, tilt=10)
    P.to(t + 1.2, 0.2, turn=16, px=10)
    P.to(t + 2.1, 0.2, turn=0, px=0)
    cam(t, 1.0, 4.4, 17.6, 2.0, el=2.0, ty=0.5, push=0.12, dur=2.6, orbit=6)
    e = say(P, "b2", t + 0.06, power=0.9)
    t = frame(e)
    H.put(U, t, x=3.4, y=0.6, yaw=30.0)
    gone(P, t)
    A.pose(U, t - 0.02, {"head.nod": -14, "head.turn": 0})
    A.pose(U, t + 0.02, {"larm.swing": 0, "larm.raise": 152})
    cam(t, 3.4, 5.4, 14.5, 0.0, el=-5.0, ty=0.0, push=0.06, dur=1.0, orbit=2)
    e = say(U, "u3", t + 0.12, "neutral", "talk")
    t = frame(e + 0.05)
    at(P, t, **dict(STAND, x=-0.9, y=0.8, yaw=-14, pz=10, nod=8))
    gone(U, t) if isinstance(U, Puppet) else H.put(U, t, x=FAR, y=-FAR)
    P.to(t + 0.15, 0.35, ear=82, nod=-16, lean=14, brow=-22, pz=-10, lid=0.3)
    cue(t + 0.18, "ui_drop_1", 0.6)
    cam(t, -0.9, 3.9, 11.0, 0.0, el=1.0, ty=0.8, push=0.12, dur=2.2, orbit=5)
    e = say(P, "b3", t + 0.1, power=0.8)
    # ---------------------------------------------------------------- 6. the recap
    t = frame(e)
    mark["recap"] = t
    at(P, t, **dict(STAND, x=-0.9, y=0.8, yaw=0, aR=62, eR=62, oR=-6, hp=1, ear=40, brow=-4, lean=4))
    P.to(t + 0.15, 0.2, aR=84, eR=20, ear=0, brow=6)
    cam(t, -0.2, 3.9, 12.6, 6.0, el=0.0, ty=0.8, push=0.16, dur=1.9, orbit=-5)
    e = say(P, "b4", t + 0.08, power=0.9)
    t = frame(e)
    gone(P, t)
    cx, cy = 110.0, 4.0
    a = t + 0.12

    def card(n, t0, t1):
        lib("rekap_%d" % n, (cx, cy, 0.0), path=[(0.0, cx - 7, cy, -30.0, 0.0, 0.0, 1.0), (t0, cx - 4.5, cy, -24.0, 0.0, 0.0, 1.0), (t0 + 0.14, cx + 0.25, cy, 4.0, 0.0, 0.0, 1.0),
                                                 (t0 + 0.24, cx, cy, 0.0, 0.0, 0.0, 1.0), (t1, cx, cy, 0.0, 0.0, 0.0, 1.0)], vis=[(0.0, False), (t0, True), (t1, False)])
        cue(t0, "whoosh_%d" % (n % 3), 0.4)
        cue(t0 + 0.14, "ui_confirm_%d" % n, 0.7)
        S.props.append(dict(kind="lib", prop="confetti", pos=(cx, cy + 1.5, 9.0), yaw=0.0, scale=0.55,
                            path=[(0.0, cx, cy + 1.5, 0.0, 12.0, 0.0, 0.5), (t0, cx, cy + 1.5, 0.0, 9.5, 0.0, 0.5), (t1 + 0.5, cx, cy + 1.5, 60.0, 0.5, 0.0, 0.5)], vis=[(0.0, False), (t0, True), (t1, False)]))
    x = frame(a + H.sub("b5", 1) - 0.12)
    e = say(P, "b5", a, power=0.5)
    t2 = frame(e)
    card(1, t, x)
    card(2, x, t2)
    cam(t, cx, 4.7, 12.8, 0.0, el=0.0, ty=cy, push=0.05, dur=x - t, orbit=3)
    cam(x, cx, 4.7, 12.8, 0.0, el=0.0, ty=cy, push=0.05, dur=t2 - x, orbit=-3)
    t = t2
    a = t + 0.05
    x = frame(a + H.sub("b6", 1) - 0.1)
    e = say(P, "b6", a, power=0.7)
    at(P, t, **dict(STAND, x=-0.9, y=0.8, yaw=-10, hp=0, aR=20, eR=100, oR=-14, aL=20, eL=100, oL=-14, lean=8, nod=-12, brow=-22, ear=60, px=20, pz=-10, lid=0.15))
    cam(t, -0.9, 4.0, 9.6, 4.0, el=1.0, ty=0.8, push=0.08, dur=1.2, orbit=3)
    t2 = frame(e + 0.3)
    card(3, x, t2)
    cam(x, cx, 4.7, 12.8, 0.0, el=0.0, ty=cy, push=0.05, dur=t2 - x, orbit=3)
    cue(x + 0.2, "twinkle", 0.7)
    # ---------------------------------------------------------------- 7. "lah, itu sendal gue!"
    t = t2
    mark["feet"] = t
    gone(P, t)
    H.put(U, t, x=3.3, y=0.6, yaw=0.0)
    U.held[0][2] = t
    A.pose(U, t - 0.4, dict(DOWN, **{"head.nod": 30, "torso.pitch": 6}), face="blank")
    U.layers.append(lambda a, q, t=t: {"lleg.swing": 14 * abs(math.sin((q - t) * 11))} if t + 0.1 < q < t + 0.75 else {})
    cam(t, 3.3, 1.35, 6.4, 0.0, el=14.0, ty=0.9, push=0.08, dur=0.9, orbit=3)
    cue(t + 0.12, "wood_knock_3", 0.7)
    cue(t + 0.4, "wood_knock_4", 0.7)
    t = frame(t + 0.8)
    H.put(U, t, x=3.3, y=0.6, yaw=26.0)
    A.pose(U, t - 0.02, {"head.nod": 0, "torso.pitch": 0})
    A.pose(U, t + 0.04, {"rarm.swing": 86, "rarm.raise": -4, "torso.pitch": 9})
    cam(t, 3.1, 4.3, 10.5, 4.0, el=1.0, ty=0.6, push=0.1, dur=1.5, orbit=5, crash=0.3)
    cue(t, "whoosh_2", 0.6)
    e = say(U, "u4", t + 0.08, "shock", "talk")
    # ---------------------------------------------------------------- 8. "maaf, bang. gue buta arah."
    t = frame(e)
    mark["sad"] = t
    H.put(U, t, x=FAR, y=-FAR)
    at(P, t, **dict(STAND, x=-0.6, y=1.2, z=-0.72, yaw=6, lL=82, lR=82, kompas=1, aR=46, eR=62, oR=8, aL=30, eL=50, oL=6, lean=10, nod=-10, brow=-26, ear=84, pz=-14, px=-10, lid=0.25))
    P.to(t - 0.005, 1.4, spin=900.0)
    P.to(t + 1.4, 1.4, spin=-300.0)
    P.to(t + 0.95, 0.2, pz=2, nod=0, px=0)
    P.to(t + 0.7, 0.9, tear=0.8)
    for i in range(6):
        cue(t + 0.1 + 0.36 * i, "ui_toggle_%d" % (i % 4), 0.2)
    cam(t, -0.5, 3.0, 11.0, 0.0, el=3.0, ty=1.2, push=0.12, dur=2.6, orbit=6)
    e = say(P, "b7", t + 0.06, power=0.8)
    # ---------------------------------------------------------------- 9. "yaudah, gue anterin pulang."
    t = frame(e)
    H.put(U, t, x=2.9, y=1.0, yaw=55.0)
    A.pose(U, t - 0.4, dict(DOWN, **{"head.nod": 14, "head.turn": 0}), face="blank")
    at(P, t, **dict(STAND, x=-1.6, y=1.1, z=0, yaw=-48, kompas=0, sendal=1, aR=70, eR=20, lean=8, nod=-8, brow=-22, ear=70, pz=0, tear=0.8))
    a = t + 0.06
    g = a + H.sub("u5", 1) - 0.25
    P.to(g, 0.01, sendal=0)
    U.held.append(["@sendal", g, 1e3])
    cue(g, "ui_pop_2", 0.6)
    A.pose(U, a + 0.1, {"head.nod": 4, "torso.pitch": -4})
    A.pose(U, g - 0.1, {"rarm.swing": 74, "torso.pitch": 6})
    A.pose(U, g + 0.45, {"rarm.swing": 100, "rarm.raise": -6})
    U.layers.append(lambda a, q, g=g: {"rarm.swing": 10 * math.sin((q - g) * 16)} if g + 0.7 < q < g + 1.7 else {})
    for i in range(3):
        cue(g + 0.8 + 0.39 * i, "cloth_%d" % i, 0.6)
    P.to(g + 0.2, 0.2, aR=10, eR=15)
    P.to(g + 0.6, 0.3, ear=0, brow=6, tear=0.0, nod=4, pup=1.25, lean=0)
    cam(t, 0.8, 4.2, 17.0, 0.0, el=2.0, ty=1.0, push=0.14, dur=3.4, orbit=6)
    e = say(U, "u5", a, "happy", "talk")
    # ---------------------------------------------------------------- 10. joget through the kampung, past the same hut three times
    d0 = frame(e + 0.03)
    nb = 14
    d1 = frame(d0 + nb * BEAT)
    mark["party"], mark["party_end"] = d0, d1
    ph = lambda q: math.pi * (q - d0) / BEAT  # noqa
    sn = lambda q: math.sin(ph(q))  # noqa
    up = lambda q: abs(math.sin(ph(q)))  # noqa
    U.held.append(["senter", d0, d1])
    A.pose(U, d0 - 0.3, dict(DOWN), face="joy")
    at(P, d0, **dict(STAND, tear=0, eL=15, eR=15, oL=42, oR=42, brow=8, pup=1.1))
    dz = d1 - 1.55 * BEAT                                                             # the third time they notice
    P.layer("z", d0, d1, lambda q: 0.95 * up(q) if q < dz else 0.0, fade=0.001)
    for ch, f in (("roll", lambda q: 12 * sn(q)), ("tilt", lambda q: -11 * sn(q)), ("jaw", lambda q: 0.35 + 0.3 * math.cos(2 * ph(q))), ("ear", lambda q: 22 * up(q)),
                  ("lL", lambda q: 22 * sn(q)), ("lR", lambda q: -22 * sn(q)), ("aL", lambda q: 48 + 46 * sn(q)), ("aR", lambda q: 48 - 46 * sn(q))):
        P.layer(ch, d0, dz, f, fade=0.05)

    def joget(_a, q):
        if not d0 - 0.001 <= q < dz:
            return {}
        s = -sn(q)
        return {"root.z": 1.05 * up(q), "torso.roll": 12 * s, "head.tilt": -11 * s, "larm.swing": 75 + 55 * s, "larm.raise": 18,
                "rarm.swing": 75 - 55 * s, "rarm.raise": 18, "lleg.swing": 16 * s, "rleg.swing": -16 * s}
    U.layers.append(joget)

    def leg_(i0, i1, xa, xb, yaw, gap=4.4, y=2.6, lead=1):
        """Beats i0..i1: the pair travels from xa to xb, Ucup in front if lead > 0 (seen along the walk)."""
        t0, t1 = frame(d0 + i0 * BEAT), frame(d0 + i1 * BEAT)
        d = 1 if xb > xa else -1
        H.put(U, t0, x=xa + d * gap / 2 * lead, y=y, yaw=yaw)
        U.ch["root.x"].key(t0, xa + d * gap / 2 * lead, "linear")
        U.ch["root.x"].key(t1 - 0.03, xb + d * gap / 2 * lead, "linear")
        P.to(t0 - 0.005, 0.004, x=xa - d * gap / 2 * lead, y=y + 0.2, yaw=yaw)
        P.to(t0, t1 - t0 - 0.03, x=xb - d * gap / 2 * lead)
        return t0, t1
    t0, t1 = leg_(0, 4, 47.9, 45.0, 0.0)
    cam(t0, 46.4, 5.0, 24.0, 0.0, el=3.0, ty=1.0, push=0.12, dur=t1 - t0, orbit=8)
    t0, t1 = leg_(4, 6, 6.0, 1.4, 52.0)
    cam(t0, 3.6, 5.0, 24.0, 0.0, el=2.0, ty=0.0, push=0.04, dur=t1 - t0, orbit=2)
    t0, t1 = leg_(6, 8, 31.2, 29.6, 0.0, gap=4.0)
    cam(t0, 30.4, 4.8, 20.0, 8.0, el=-2.0, ty=2.6, push=0.1, dur=t1 - t0, orbit=-14)
    t0, t1 = leg_(8, 10, 1.4, 6.0, -52.0)
    cam(t0, 3.6, 5.0, 24.0, 0.0, el=2.0, ty=0.0, push=0.04, dur=t1 - t0, orbit=-2)
    t0, t1 = leg_(10, 11.5, 60.6, 59.5, 0.0, gap=3.9)
    cam(t0, 60.0, 4.8, 19.5, -6.0, el=0.0, ty=2.6, push=0.1, dur=t1 - t0, orbit=12)
    t0, t1 = leg_(11.5, 14, 5.2, 3.4, 14.0, gap=4.6)
    U.ch["root.x"].key(dz, 1.2 + 0.0, "linear")
    c = cam(t0, 3.4, 5.0, 24.0, 0.0, el=2.0, ty=0.0, push=0.16, dur=t1 - t0, orbit=2)
    U.face(dz, "blank")                                                                # "...ini lagi?"
    A.pose(U, dz + 0.02, dict(DOWN, **{"head.nod": -20, "head.turn": 30, "rarm.raise": 10, "larm.swing": 150}))
    P.to(dz, 0.15, nod=22, turn=-20, brow=-14, aL=20, aR=20, eL=90, eR=90, jaw=0.1)
    cue(dz, "ui_question_2", 0.5)
    for i in range(nb - 2):
        cue(d0 + i * BEAT, "bodyfall_%d" % (i % 5), 0.3)
        cue(d0 + (i + 0.5) * BEAT, "wood_knock_%d" % (i % 5), 0.35)
    # what dances along: washing and chickens
    for j, (jx, jy) in enumerate(((30.2, -6.0), (46.7, -6.0))):
        J = [(0.0, jx, jy, 0.0, 6.8, 0.0, 1.0), (d0, jx, jy, 0.0, 6.8, 0.0, 1.0)]
        q = d0
        while q < d1:
            q += 1 / FPS
            J.append((q, jx + 0.2 * sn(q), jy, 5 * sn(q), 6.8 + 0.25 * up(q), 28 * sn(q), 1.0))
        lib("jemuran", (jx, jy, 6.8), path=J)
    for j, (ax, ay, aw) in enumerate(((51.4, -1.8, -20), (46.4, -2.6, 0), (41.6, -1.8, 20), (27.4, -1.0, 15), (33.6, -1.4, -15), (57.0, -1.0, 15), (63.2, -1.4, -15))):
        J = [(0.0, ax, ay, aw, 0.0, 0.0, 1.15), (d0, ax, ay, aw, 0.0, 0.0, 1.15)]
        q = d0
        while q < d1:
            q += 1 / FPS
            v = math.sin(ph(q) + (j % 2) * math.pi / 2)
            J.append((q, ax, ay, aw + 38 * v, 0.8 * abs(v), 12 * v, 1.15))
        lib("ayam", (ax, ay, 0.0), path=J)
        if j < 3:
            cue(d0 + (1 + j) * BEAT, "bird_%d" % j, 0.4)
    # ---------------------------------------------------------------- 11. home: the house right beside the hut
    t = d1
    mark["home"] = t
    H.put(U, t, x=-6.6, y=0.2, yaw=18.0)
    A.pose(U, t - 1 / FPS, dict(DOWN, **{"larm.raise": 40, "rarm.raise": 40, "head.nod": 0, "head.turn": 0}), face="joy")
    at(P, t, **dict(STAND, x=-11.0, y=0.2, yaw=-14, aL=20, aR=20, oL=60, oR=60, eL=40, eR=40, brow=8, jaw=0.0))
    c = cam(t, -8.9, 4.8, 17.0, 0.0, el=2.0, ty=-1.0, push=0.0, dur=0.2, orbit=0)
    c.move(t + 0.5, 0.75, dist=42.0, tx=-3.8, tz=5.8)
    cue(t + 0.5, "whoosh_0", 0.8)
    cue(t + 1.25, "wood_knock_1", 0.8)
    U.face(t + 1.3, "blank")
    A.pose(U, t + 1.25, dict(DOWN, **{"head.turn": -50}))
    P.to(t + 1.25, 0.15, turn=50, oL=10, oR=10, aL=0, aR=0)
    P.to(t + 1.7, 0.1, turn=0)
    t = frame(t + 1.95)
    mark["candle"] = t                                                                 # the last twirl blows the candle out
    H.put(U, t, x=FAR, y=-FAR)
    sx, sy = -5.8, -5.1
    at(P, t, **dict(STAND, x=-8.6, y=-2.6, yaw=0, oL=78, oR=78, brow=8))
    P.to(t, 0.62, yaw=720.0)
    P.to(t + 0.7, 0.2, oL=10, oR=10, turn=-50, nod=-6, pup=0.6, brow=-16)
    P.layer("jaw", t, t + 0.6, lambda q: 0.7)
    out = t + 0.52
    lib("lilin", (sx, sy, 3.2), scale=1.25)
    lib("api_lilin", (sx, sy, 3.2), vis=[(0.0, True), (out, False)], path=[(0.0, sx, sy, 0.0, 3.2, 0.0, 1.25), (t + 0.2, sx, sy, 0.0, 3.2, 0.0, 1.25), (t + 0.3, sx, sy, 90.0, 3.2, 14.0, 1.2),
                                                                                    (t + 0.4, sx, sy, 90.0, 3.2, -12.0, 1.1), (out, sx, sy, 90.0, 3.2, 20.0, 0.9)])
    cue(t + 0.05, "whoosh_1", 0.8)
    cue(out, "band:tiup", 0.7)
    cam(t, -7.5, 4.4, 14.0, -6.0, el=2.0, ty=-3.6, push=0.1, dur=1.3, orbit=4)
    # ---------------------------------------------------------------- 12. poof: dun, dun, dunnn
    t = frame(t + 1.2)
    mark["reveal"] = t
    lx, ly = -9.0, 0.4
    at(P, t, **dict(STAND, x=lx, y=ly, yaw=0, pup=0.6, brow=-16, ear=0))
    v = frame(t + 0.2)
    gone(P, v)
    at(R, v, **dict(STAND, x=lx, y=ly, yaw=0, lid=1.0))
    H.tremble(P, t, v, 4, 12)
    lib("asap_abu", (lx, ly, 3.0), path=[(0.0, lx, ly + 0.5, 0.0, 3.0, 0.0, 0.02), (t + 0.06, lx, ly + 0.5, 0.0, 3.0, 0.0, 0.1), (v, lx, ly + 0.5, 20.0, 3.0, 0.0, 1.45), (v + 0.25, lx, ly + 0.5, 35.0, 3.4, 0.0, 1.6),
                                         (v + 0.75, lx, ly - 0.6, 70.0, 5.6, 0.0, 0.03)], vis=[(0.0, False), (t + 0.06, True), (v + 0.75, False)])
    cue(v - 0.08, "ui_pop_1", 1.0)
    cue(v - 0.05, "whoosh_2", 0.8)
    cue(v + 0.12, "viral:dundun", 0.95)
    R.to(v + 0.62, 0.05, lid=0.0)
    R.to(v + 1.05, 0.2, lean=5, brow=10)
    c = cam(t, lx, 3.7, 14.5, 0.0, el=0.0, ty=ly, push=0.02, dur=0.4, orbit=1)
    for i, (z, d) in enumerate(((0.17, 12.8), (0.57, 11.0), (0.97, 8.8))):             # one jump closer on each "dun"
        c.move(v + z, 0.05, dist=d, tz=3.8 + 0.25 * i)
    H.shake(c, v + 1.0, v + 1.25, 0.012)
    t = frame(v + 1.62)
    gone(R, t)
    H.put(U, t, x=-4.4, y=0.6, yaw=50.0)
    A.pose(U, t - 0.4, dict(DOWN, **{"torso.pitch": -10, "larm.raise": 50, "rarm.raise": 50, "head.nod": -4}), face="shock")
    c = cam(t, -4.5, 4.3, 9.6, 14.0, el=0.0, ty=0.6, push=0.1, dur=1.2, orbit=3, crash=0.4)
    H.tremble(U, t, t + 0.9, 1.5)
    e = say(U, "u6", t + 0.1, "shock", "shock")
    # ---------------------------------------------------------------- 13. "ucup... iuran ronda udah bayar?"
    t = frame(e + 0.05)
    mark["bill"] = t
    H.put(U, t, x=FAR, y=-FAR)
    at(R, t, **dict(STAND, x=lx, y=ly, yaw=-16, buku=1, aR=36, eR=72, oR=2, aL=70, eL=110, oL=-18, brow=12, nod=2))
    R.to(t + 0.5, 0.2, aL=0, eL=12, oL=8)
    R.to(t + 0.5 + H.sub("r1", 1), 0.15, pz=-12, nod=-8)
    R.to(t + 0.5 + H.sub("r1", 2) - 0.05, 0.15, pz=6, nod=4, lean=12, lid=0.3)
    cue(t + 0.12, "ui_toggle_0", 0.4)
    cue(t + 0.05, "band:jangkrik", 0.25)
    cam(t, lx + 0.3, 4.1, 11.0, -4.0, el=0.0, ty=ly, push=0.16, dur=2.4, orbit=4)
    e = say(R, "r1", t + 0.45, power=0.85)
    # ---------------------------------------------------------------- 14. "ngok."
    t = frame(e + 0.08)
    mark["ngok"] = t
    ux, uy = -4.6, 1.2
    at(R, t, **dict(STAND, x=-9.4, y=0.2, yaw=-62, buku=1, aR=36, eR=72, oR=2, brow=8, lid=0.2))
    H.put(U, t, x=ux, y=uy, yaw=24.0)
    A.pose(U, t - 0.4, dict(DOWN), face="blank")
    A.pose(U, t + 0.5, {"head.turn": -18})
    cv = frame(t + 1.05)
    A.pose(U, cv - 0.35, {"torso.pitch": 40, "head.nod": 20, "head.turn": 0, "larm.swing": 70, "rarm.swing": 70})
    H.put(U, cv, x=FAR, y=-FAR)
    go, end = cv + 0.85, cv + 2.75
    W = [(0.0, ux, uy, -62.0, 5.0, 0.0, 1.0), (cv - 0.2, ux, uy, -40.0, 6.4, 0.0, 0.85), (cv, ux, uy, -62.0, 0.5, 0.0, 1.05), (cv + 0.08, ux, uy, -62.0, 0.0, 0.0, 0.94), (cv + 0.16, ux, uy, -62.0, 0.0, 0.0, 1.0), (go, ux, uy, -62.0, 0.0, 0.0, 1.0)]
    q = go
    while q < end:
        q += 1 / FPS
        u = q - go
        W.append((q, ux + 3.6 * u, uy + 0.7 * u, -78.0 + 9 * math.sin(u * 13), 0.22 * abs(math.sin(u * 13)), 4 * math.sin(u * 26), 1.0))
        if int(u * 13 / math.pi) != int((u - 1 / FPS) * 13 / math.pi):
            cue(q, "cloth_%d" % (int(u * 4) % 6), 0.5)
    lib("sarung_jalan", (ux, uy, 0.0), path=W, vis=[(0.0, False), (cv - 0.2, True)])
    cue(cv - 0.15, "cloth_2", 1.0)
    cue(cv, "bodyfall_3", 0.4)
    say(U, "u7", cv + 0.35, "blank", "blank")
    R.to(cv + 0.1, 0.12, lid=0.0, pup=0.75, nod=-8, pz=-8)
    R.to(go + 0.2, 1.0, yaw=-78, px=-6)
    R.to(go + 1.0, 0.15, lid=0.45, brow=-4, tilt=8, pup=1.0)
    cam(t, -6.5, 4.0, 22.0, 0.0, el=3.0, ty=0.6, push=0.1, dur=end - t, orbit=4)
    return H.finish(end, P, R)


def music(m, k):
    import komedi_band
    m.chase(0.0, 0.4)
    m.tiptoe(k["torch"], k["quiet"], 0.16)
    m.tiptoe(k["ask"], k["recap"], 0.22)
    for i, t in enumerate((0.0, 0.3, 0.6, 0.9)):
        m.add(k["recap"] + 0.1 + t, komedi_band.bar((523.3, 659.3, 784.0, 1046.5)[i], 0.4), 0.25)
    m.sad(k["sad"], k["party"] - 0.3)
    m.party(k["party"], k["party_end"] - 0.75, 60 / 122.0)
    m.tiptoe(k["home"], k["candle"], 0.16)
    m.tiptoe(k["ngok"] + 1.9, k["stop"] - 1.2, 0.18)
    m.button(k["stop"])
