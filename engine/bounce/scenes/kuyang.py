"""Kuyang Daftar Gym: a flying head wants to get fit for the new year, but left her body at home on the sofa.

Trend: New Year's resolutions and gym sign-ups. Borrowed clip: a drum roll, once, at the scale.
Set "gym": sign HARGA PER KEPALA at x -5, desk x -7.5, bag (0.5, -3), bench x 12, treadmill x 18.5, pull-up bar x 25.5, mat x 33;
two floors at x 200 (living room below, gym above); the street at x 300..345.
"""
import math
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "scenes")]
import act as A  # noqa
from komedi import Show, Puppet, DOWN, FPS, frame  # noqa
from ngepet import REST, RAW, rig as rig0  # noqa

FAR = 300.0
HOME = 200.0
NECK = 3.6
R9 = dict(REST, ekor=0.0, pony=110.0, ponys=0.0, toe=0.0, y=-900.0)


def rig(b, n):
    piv = rig0(b, n)
    T = [i / FPS for i in range(n)]
    v = [0.0] + [(b["x"][i] - b["x"][i - 1]) * FPS for i in range(1, n)]
    v = [0.0 if abs(q) > 90 else q for q in v]                                         # a cut is not speed
    for j in range(3):
        piv["ng_ekor%d" % (j + 1)] = [(T[i], -b["ekor"][i] * (1.0 if j == 0 else 0.25) + 7 * math.sin(T[i] * 4.2 - 0.9 * j),
                                       max(-28, min(28, 1.3 * v[max(0, i - 2 * j)])) + 5 * math.sin(T[i] * 3.1 - 0.8 * j), 0) for i in range(n)]
    piv["ng_pony"] = [(T[i], b["pony"][i] + 4 * math.sin(T[i] * 5), b["ponys"][i], 0) for i in range(n)]
    for s in "LR":
        piv["ng_toe" + s] = [(T[i], b["toe"][i], 0, 0) for i in range(n)]
    return piv


def build():
    H = Show("kuyang", "gym")
    S, cam, cue, say, mark, BEAT = H.S, H.cam, H.cue, H.say, H.mark, H.beat
    U = S.actor("ucup", avatar="kai", x=FAR, y=-FAR)
    U.worn = "ucup"
    U.held = []
    M = S.actor("mia", avatar="mia", x=FAR, y=-FAR)
    K, Q = Puppet("kuyang", R9, rig, raw=RAW), Puppet("badan", R9, rig, raw=RAW)

    def lib(prop, pos, yaw=0.0, path=None, vis=None, scale=1.0):
        S.props.append(dict(kind="lib", prop=prop, pos=pos, yaw=yaw, scale=scale, **({"path": path} if path else {}), **({"vis": vis} if vis else {})))

    def at(p, t, **kw):
        pos = {k: v for k, v in kw.items() if k in p.raw}
        if pos:
            p.to(t - 0.005, 0.004, **pos)
        rest = {k: v for k, v in kw.items() if k not in p.raw}
        if rest:
            p.snap(t, **rest)

    STAND = dict(lean=0, roll=0, nod=0, tilt=0, turn=0, brow=0, px=0, pz=0, pup=1, lid=0, aL=0, aR=0, oL=8, oR=8, eL=10, eR=10, lL=0, lR=0, ekor=0, pony=110, ponys=0,
                 toe=0, pitch=0, hp=0, buku=0, sendal=0, tear=0)

    def away(a, t):
        H.put(a, t, x=FAR, y=-FAR) if a is U or a is M else a.to(t - 0.005, 0.004, x=FAR, y=-900.0)

    def hover(t0, t1, amp=0.22, f=3.4):
        K.layer("z", t0, t1, lambda q: amp * math.sin((q - t0) * f), fade=0.05)

    def sofa(t, **kw):
        """The body lies on its back along the sofa, feet on the right of the screen."""
        at(Q, t, **dict(dict(STAND, x=HOME - 2.0, y=-2.3, z=2.35, yaw=90, pitch=76, aL=62, eL=70, oL=4, aR=8, eR=20, hp=1), **kw))

    cue(0.0, "amb_house", 0.35)
    # ---------------------------------------------------------------- 1. a head trains on the punching bag; the bag answers
    hit, back = 0.42, 1.02
    for ch, v in (("x", 4.9), ("y", -2.4), ("z", 4.6), ("yaw", 78.0), ("ekor", 30.0), ("brow", 14.0)):
        K.keys[ch].append((-2.0, -1.9, v))
    at(K, 0.0, **dict(STAND, x=4.9, y=-2.4, z=4.6, yaw=78, ekor=30, brow=14))
    K.to(0.1, hit - 0.1, x=2.9)
    K.to(hit, 0.3, x=4.0, yaw=60, ekor=0)
    K.to(back, 0.45, x=8.6, z=5.4, yaw=60 - 720)
    K.to(back, 0.1, pup=0.5, brow=-20)
    K.layer("roll", back, back + 0.6, lambda q: 22 * math.sin((q - back) * 16))
    J, q = [(0.0, 0.5, -3.0, 90.0, 13.0, 0.0, 1.0)], 0.0
    while q < 9.0:
        q += 1 / FPS
        if q < hit:
            a = 0.0
        elif q < back:
            a = 34 * math.sin((q - hit) / (back - hit) * math.pi * 1.22)
        else:
            a = -22 * math.cos((q - back) * 5.2) * math.exp(-1.1 * (q - back))
        J.append((q, 0.5, -3.0, 90.0, 13.0, a, 1.0))
    lib("samsak", (0.5, -3.0, 13.0), yaw=90.0, path=J)
    c = cam(0.0, -0.8, 6.8, 28.0, 0.0, el=2.0, ty=-2.0, push=0.08, dur=1.5, orbit=4)
    H.shake(c, hit, hit + 0.25, 0.018)
    H.shake(c, back, back + 0.3, 0.024)
    cue(0.1, "whoosh_0", 0.7)
    cue(hit, "punch_0", 1.0)
    cue(hit + 0.02, "metal_1", 0.4)
    cue(back, "punch_3", 1.0)
    cue(back, "bodyfall_0", 0.7)
    cue(back + 0.05, "whoosh_2", 0.7)
    S.effect(hit, "dust", pos=(1.8, -2.0, 5.6), n=6, size=0.6, spread=2.0, dur=0.4)
    # ---------------------------------------------------------------- 2. "mbak... badannya mana?!"
    t = frame(1.62)
    mark["ask"] = t
    away(K, t)
    H.put(U, t, x=-1.4, y=0.6, yaw=-34.0)
    A.pose(U, t - 0.04, dict(DOWN, **{"head.nod": 4}), face="blank")
    cam(t, -1.6, 4.4, 11.0, 5.0, el=1.0, ty=0.6, push=0.12, dur=1.7, orbit=5)
    a = t + 0.08
    A.pose(U, a + H.sub("u1", 1) - 0.1, {"larm.swing": 70, "larm.raise": 34, "rarm.swing": 70, "rarm.raise": 34, "head.nod": -8})
    e = say(U, "u1", a, "blank", "shock")
    # ---------------------------------------------------------------- 3. "di rumah. lagi rebahan."
    t = frame(e)
    mark["head"] = t
    away(U, t)
    at(K, t, **dict(STAND, x=4.0, y=0.0, z=3.9, yaw=8, brow=-6, pup=1.1, ekor=6))
    a = t + 0.05
    x = frame(a + H.sub("q1", 1) - 0.05)
    hover(t, x)
    K.to(t + 0.1, 0.3, tilt=10)
    cam(t, 4.0, 4.6, 11.0, -4.0, el=1.0, ty=0.0, push=0.08, dur=1.0, orbit=-5)
    e = say(K, "q1", a, power=0.9)
    away(K, x)
    sofa(x, aR=92, eR=4, oR=4, aL=30, eL=80)
    Q.layer("oR", x, e + 0.4, lambda q: 30 * math.sin((q - x) * 13))                     # hello
    Q.layer("lL", x, e + 0.4, lambda q: 5 * math.sin((q - x) * 6))
    cam(x, HOME, 3.7, 14.5, 4.0, el=3.0, ty=-2.2, push=0.08, dur=1.3, orbit=5)
    cue(x, "ui_pop_1", 0.7)
    for i in range(3):
        cue(x + 0.15 + 0.3 * i, "ui_scratch_%d" % i, 0.35)
    # ---------------------------------------------------------------- 4. "terus ke sini ngapain?"
    t = frame(e + 0.12)
    away(Q, t)
    H.put(U, t, x=-1.4, y=0.6, yaw=-30.0)
    A.pose(U, t - 0.04, dict(DOWN, **{"head.nod": 0, "head.tilt": 8}), face="blank")
    A.pose(U, t + 0.15, {"rarm.swing": 40, "rarm.raise": 42})
    cam(t, -1.4, 4.4, 10.5, 2.0, el=1.0, ty=0.6, push=0.12, dur=1.8, orbit=-5)
    e = say(U, "u2", t + 0.05, "blank", "talk")
    # ---------------------------------------------------------------- 5. "resolusi 2027. mau sehat!", the ponytail lifts
    t = frame(e)
    mark["lift"] = t
    away(U, t)
    a = t + 0.05
    x = a + H.sub("q2", 2)
    at(K, t, **dict(STAND, x=26.0, y=0.0, z=4.0, yaw=0, hp=1, pony=8, ponys=74, brow=10))
    end = a + H.dur("q2")
    K.layer("ponys", t + 0.1, x, lambda q: -34 + 34 * math.cos((q - t) * 9.5))
    K.layer("tilt", t + 0.1, x, lambda q: -5 + 5 * math.cos((q - t) * 9.5))
    K.layer("z", t, end + 0.1, lambda q: 0.18 * math.sin((q - t) * 9.5), fade=0.05)
    K.to(x - 0.12, 0.14, ponys=0, brow=-8, pup=1.35, z=4.4)
    cue(x, "metal_2", 0.6)
    cue(x, "twinkle", 0.8)
    for i in range(4):
        cue(t + 0.35 + 0.66 * i, "metal_%d" % i, 0.25)
    cam(t, 26.0, 6.2, 17.0, 0.0, el=0.0, ty=0.0, push=0.1, dur=3.2, orbit=6)
    e = say(K, "q2", a, power=0.95)
    # ---------------------------------------------------------------- 6. the scale: drum roll... 4 KG!
    t = frame(e + 0.05)
    mark["quiet"] = t
    sx, sy = 7.0, 2.4
    lib("timbangan", (sx, sy, 0.05), vis=[(0.0, False), (t, True), (t + 9.0, False)])
    stop = t + 2.0
    at(K, t, **dict(STAND, x=sx, y=sy + 1.0, z=3.2, yaw=0, ekor=70, brow=-8, pz=-6))
    K.to(t + 0.05, 0.3, z=0.72)
    K.to(t + 0.05, 0.3, ekor=84, pz=16, nod=-9)
    cue(t + 0.34, "bodyfall_light" if False else "hit_soft_1", 0.8)
    W, q = [(0.0, sx, sy - 0.88, 90.0, 7.45, 0.0, 1.0), (t, sx, sy - 0.88, 90.0, 7.45, 0.0, 1.0)], t
    while q < t + 9.0:
        q += 1 / FPS
        u = q - t
        a = 0.0 if u < 0.34 else (900 * (u - 0.34) + 60 * math.sin(u * 31) if q < stop else 0.0)
        if q >= stop:
            a = 720 + 1080 + 14 + 26 * math.cos((q - stop) * 30) * math.exp(-7 * (q - stop))
        W.append((q, sx, sy - 0.88, 90.0, 7.45, a, 1.0))
    lib("jarum_timbang", (sx, sy - 0.88, 7.45), yaw=90.0, path=W, vis=[(0.0, False), (t, True), (t + 9.0, False)])
    lib("angka_4kg", (sx, sy - 1.0, 4.95), vis=[(0.0, False), (stop, True), (t + 9.0, False)])
    K.layer("px", t + 0.4, stop, lambda q: 12 * math.sin(q * 22))
    c = cam(t, sx, 5.0, 17.0, 0.0, el=1.0, ty=sy, push=0.14, dur=2.0, orbit=4)
    H.shake(c, t + 0.4, stop, 0.006)
    H.shake(c, stop, stop + 0.25, 0.02)
    cue(t, "viral:drumroll", 0.9)
    cue(stop, "boom", 0.5)
    t2 = frame(stop + 0.55)
    at(K, t2, **dict(STAND, x=sx, y=sy + 1.0, z=0.72, yaw=0, ekor=84, brow=-10, pup=1.4, nod=-4))
    a = t2 + 0.04
    x = a + H.sub("q3", 1)
    K.to(a, 0.14, z=1.35, ekor=60)
    K.layer("z", a, a + H.dur("q3"), lambda q: 0.35 * abs(math.sin((q - a) * 8)), fade=0.05)
    K.layer("ponys", a, a + H.dur("q3"), lambda q: 40 * math.sin((q - a) * 16))
    K.to(a, 0.2, pony=60)
    K.to(x, 0.2, tilt=-8, px=-10)
    cam(t2, sx, 2.9, 12.8, 6.0, el=1.0, ty=sy, push=0.1, dur=2.4, orbit=-6)
    cue(a, "ui_confirm_1", 0.6)
    e = say(K, "q3", a, power=1.0)
    # ---------------------------------------------------------------- 7. "itu ketinggalan, mbak."
    t = frame(e)
    mark["flat"] = t
    H.put(U, t, x=2.6, y=2.8, yaw=-34.0)
    A.pose(U, t - 0.04, dict(DOWN), face="blank")
    at(K, t, **dict(STAND, x=sx, y=sy + 1.0, z=1.6, yaw=24, ekor=60, brow=-8, pup=1.3))
    K.to(t + 0.7, 0.4, z=0.9, brow=-22, pup=0.8, tilt=8)
    A.pose(U, t + 0.12, {"rarm.swing": 0, "larm.swing": 60, "larm.raise": 6, "head.nod": 6})
    cam(t, 4.9, 4.6, 20.0, 0.0, el=2.0, ty=2.6, push=0.1, dur=1.6, orbit=4)
    e = say(U, "u3", t + 0.05, "blank", "talk")
    cue(e, "wood_knock_1", 0.8)
    # ---------------------------------------------------------------- 8. three quick exercises
    t = frame(e + 0.12)
    mark["train"] = t
    away(U, t)
    g = [t, frame(t + 1.15), frame(t + 2.3), frame(t + 3.5)]
    # pull-ups, hanging by her teeth
    at(K, t, **dict(STAND, x=25.5, y=-1.1 - 0.7, z=5.3, yaw=0, nod=0, brow=18, pup=0.8))
    K.layer("z", g[0], g[1], lambda q: 1.35 * (0.5 - 0.5 * math.cos((q - g[0]) * 10.9)), fade=0.001)
    K.layer("jaw", g[0], g[1], lambda q: 0.55, fade=0.001)
    H.tremble(K, g[0], g[1], 1.6, 14)
    cam(g[0], 25.5, 6.9, 13.0, 0.0, el=0.0, ty=-1.8, push=0.08, dur=1.1, orbit=4)
    for i in range(2):
        cue(g[0] + 0.1 + 0.57 * i, "metal_%d" % (i + 1), 0.45)
    # the treadmill runs, she floats
    at(K, g[1], **dict(STAND, x=18.6, y=-1.0, z=4.1, yaw=62, ekor=55, lid=0.0, brow=-4, pup=1.0, px=14))
    K.layer("z", g[1], g[2], lambda q: 0.1 * math.sin(q * 5), fade=0.01)
    K.to(g[1] + 0.25, 0.3, lid=0.4)
    G, q = [(0.0, 18.5, -1.0, 0.0, 0.87, 0.0, 1.0)], g[1] - 0.05
    while q < g[2] + 0.05:
        G.append((q, 18.5 + ((q - g[1]) * 11.0) % 1.5 - 0.75, -1.0, 0.0, 0.87, 0.0, 1.0))
        q += 1 / FPS
    lib("garis_lari", (18.5, -1.0, 0.87), path=G, vis=[(0.0, False), (g[1], True), (g[2], False)])
    cam(g[1], 18.3, 3.6, 17.0, 0.0, el=3.0, ty=-1.0, push=0.08, dur=1.1, orbit=-4)
    for i in range(7):
        cue(g[1] + 0.05 + 0.15 * i, "step_carpet_%d" % (i % 5), 0.3)
    # sit-ups: she can only nod
    at(K, g[2], **dict(STAND, x=33.0, y=-0.6, z=1.3, yaw=62, pitch=74, ekor=8, brow=16, pup=0.8, pony=60))
    K.layer("pitch", g[2], g[3], lambda q: -23 + 23 * math.cos((q - g[2]) * 10.7), fade=0.001)
    cam(g[2], 33.0, 2.6, 11.5, 0.0, el=8.0, ty=-0.6, push=0.08, dur=1.2, orbit=4)
    for i in range(2):
        cue(g[2] + 0.12 + 0.58 * i, "cloth_%d" % i, 0.6)
        cue(g[2] + 0.55 + 0.58 * i, "hit_soft_light_%d" % i, 0.6)
    # ---------------------------------------------------------------- 9. "gue rajin. badan gue yang males."
    t = g[3]
    mark["sad"] = t
    lib("hp_vc", (14.2, -0.9, 1.65), yaw=-14.0, vis=[(0.0, False), (t, True), (t + 14.0, False)])
    at(K, t, **dict(STAND, x=11.4, y=-0.9, z=1.72, yaw=4, ekor=74, brow=-20, pup=0.9, nod=10, lid=0.12, ponys=30))
    a = t + 0.1
    x = frame(a + H.sub("q4", 1) - 0.06)
    cam(t, 12.4, 3.4, 12.0, 0.0, el=2.0, ty=-0.8, push=0.08, dur=1.8, orbit=4)
    e = say(K, "q4", a, power=0.65)
    away(K, x)
    # the video call: crisps go in where a head should be
    sofa(x)
    lib("bingkai_hp", (HOME, 7.0, 3.3), vis=[(0.0, False), (x, True), (frame(e + 0.1), False)])
    Q.layer("aL", x, e + 0.5, lambda q: 34 + 34 * math.sin((q - x) * 7.5 - 1.5), fade=0.01)
    Q.layer("eL", x, e + 0.5, lambda q: 14 * math.sin((q - x) * 7.5), fade=0.01)
    Q.layer("lR", x, e + 0.5, lambda q: 6 + 6 * math.sin((q - x) * 5), fade=0.01)
    cam(x, HOME, 3.3, 14.0, 0.0, el=0.0, ty=-2.0, push=0.0, dur=0.1, orbit=0)
    for i in range(4):
        cue(x + 0.2 + 0.4 * i, "ui_scratch_%d" % (i % 5), 0.4)
    # ---------------------------------------------------------------- 10. "tiap taun gini terus."
    t = frame(e + 0.1)
    away(Q, t)
    at(K, t, **dict(STAND, x=11.4, y=-0.9, z=1.72, yaw=0, ekor=74, brow=-24, pup=1.15, nod=4, pz=4, ponys=30))
    K.to(t + 0.7, 1.2, tear=0.8)
    cam(t, 11.4, 2.7, 8.8, 0.0, el=2.0, ty=-0.9, push=0.12, dur=2.9, orbit=-5)
    e = say(K, "q5", t + 0.05, power=0.75)
    # ---------------------------------------------------------------- 11. "ajak joget aja. olahraga juga, kan."
    t = frame(e)
    mark["idea"] = t
    lib("speaker", (9.7, 1.4, 0.05), yaw=8.0, vis=[(0.0, False), (t, True), (t + 5.0, False)])
    H.put(U, t, x=7.4, y=1.0, yaw=-16.0)
    A.pose(U, t - 0.04, dict(DOWN), face="happy")
    A.pose(U, t + 0.2, {"larm.swing": 74, "larm.raise": 22, "head.nod": 2, "head.turn": -10})
    at(K, t, **dict(STAND, x=12.6, y=-0.6, z=1.72, yaw=26, ekor=60, brow=-14, pup=1.0, nod=0))
    K.to(t + 1.5, 0.3, brow=-4, z=2.5, pup=1.3)
    cam(t, 10.2, 4.8, 22.5, 0.0, el=2.0, ty=0.6, push=0.1, dur=2.7, orbit=5)
    e = say(U, "u4", t + 0.05, "happy", "talk")
    A.pose(U, e - 0.12, {"larm.swing": 40, "larm.raise": 30})
    cue(e - 0.02, "ui_toggle_1", 0.9)
    # a toe hears it
    t = frame(e + 0.05)
    mark["toe"] = t
    away(U, t); away(K, t)
    sofa(t, aL=20, aR=4, eR=8, hp=0)
    for i in range(3):
        cue(t + 0.12 + BEAT * i, "wood_knock_%d" % i, 0.9)
        cue(t + 0.12 + BEAT * i, "hit_soft_light_%d" % i, 0.5)
    Q.layer("toe", t, t + 0.9, lambda q: -38 * abs(math.sin((q - t - 0.12) * math.pi / BEAT)), fade=0.02)
    Q.layer("lR", t + 0.6, t + 3 * BEAT + 0.12, lambda q: 30 * abs(math.sin((q - t - 0.12) * math.pi / BEAT)), fade=0.02)
    cam(t, HOME - 2.4, 2.7, 7.0, -34.0, el=6.0, ty=-2.2, push=0.12, dur=1.4, orbit=-4)
    # ---------------------------------------------------------------- 12. joget, in two places at once
    d0 = frame(t + 0.12 + 3 * BEAT)
    nb = 14
    d1 = frame(d0 + nb * BEAT)
    mark["party"], mark["party_end"] = d0, d1
    ph = lambda q: math.pi * (q - d0) / BEAT  # noqa
    sn = lambda q: math.sin(ph(q))  # noqa
    hop = lambda q: abs(math.sin(ph(q)))  # noqa
    cuts = [frame(d0 + b * BEAT) for b in (0, 4, 7, 10)] + [d1]
    F2 = 10.95
    at(K, d0, **dict(STAND, x=HOME + 2.6, y=-0.4, z=F2 + 3.1, yaw=8, brow=-8, pup=1.15))
    at(K, cuts[1], x=8.0, y=-60.0)
    at(K, cuts[2], x=-0.6, y=2.4, z=3.9, yaw=6)
    at(K, cuts[3], x=0.8, y=2.4, z=5.2, yaw=0)
    K.layer("z", d0, d1, lambda q: 0.9 * hop(q), fade=0.001)
    for ch, f in (("roll", lambda q: 14 * sn(q)), ("yaw", lambda q: 26 * sn(q)), ("jaw", lambda q: 0.5 + 0.3 * math.cos(2 * ph(q))), ("ponys", lambda q: -55 * sn(q)), ("ekor", lambda q: 18 * sn(q))):
        K.layer(ch, d0, d1 - 0.02, f, fade=0.05)
    at(Q, d0, **dict(STAND, x=HOME, y=0.8, z=0.1, yaw=0, oL=20, oR=20))
    Q.layer("z", d0, d1, lambda q: 0.9 * hop(q), fade=0.001)
    for ch, f in (("roll", lambda q: 11 * sn(q)), ("aL", lambda q: 80 + 55 * sn(q)), ("aR", lambda q: 80 - 55 * sn(q)), ("lL", lambda q: 32 * sn(q)), ("lR", lambda q: -32 * sn(q))):
        Q.layer(ch, d0, d1 - 0.02, f, fade=0.05)
    at(Q, cuts[1], x=334.0, y=-4.6, yaw=0)                                                # out of the front door
    Q.to(cuts[1] + 0.02, 0.35, y=1.6)
    Q.to(cuts[1] + 0.35, 0.2, yaw=62.0)
    Q.to(cuts[1] + 0.4, cuts[2] - cuts[1] - 0.4, x=322.6)
    H.put(M, cuts[1], x=324.6, y=-3.4, yaw=-60.0)
    A.pose(M, cuts[1] - 0.04, dict(DOWN), face="neutral")
    seen = cuts[1] + 0.75
    M.face(seen, "shock")
    A.pose(M, seen, {"larm.swing": 160, "rarm.swing": 160, "larm.raise": 24, "rarm.raise": 24})
    M.layers.append(lambda _a, q: {"root.z": max(0.0, 6.0 * (q - seen) - 15 * (q - seen) ** 2)} if q > seen else {})
    away(M, cuts[2])
    at(Q, cuts[2], x=FAR, y=-900.0)
    at(Q, cuts[3], x=15.0, y=2.4, z=0.1, yaw=60)                                          # into the gym, under her head
    Q.to(cuts[3], 3 * BEAT, x=0.8)
    Q.to(cuts[3] + 2.6 * BEAT, 0.3, yaw=0.0)
    K.to(cuts[3] + 3.4 * BEAT, 0.6 * BEAT - 0.02, z=NECK + 0.1)
    K.to(cuts[3] + 3.2 * BEAT, 0.7 * BEAT, yaw=180.0)

    def joget(_a, q):
        if not (d0 - 0.001 <= q < cuts[1] or cuts[2] - 0.001 <= q < d1):
            return {}
        s = -sn(q)
        return {"root.z": 0.9 * hop(q) + (F2 if q < cuts[1] else 0.0), "torso.roll": 12 * s, "head.tilt": -11 * s, "larm.swing": 75 + 55 * s, "larm.raise": 18,
                "rarm.swing": 75 - 55 * s, "rarm.raise": 18, "lleg.swing": 24 * s, "rleg.swing": -24 * s}
    U.layers.append(joget)
    H.put(U, d0, x=HOME - 2.6, y=-0.4, yaw=0.0)
    A.pose(U, d0 - 0.04, dict(DOWN), face="joy")
    H.put(U, cuts[1], x=FAR, y=-FAR)
    H.put(U, cuts[2], x=-4.8, y=2.4, yaw=0.0)
    H.put(U, cuts[3], x=-3.6, y=1.4, yaw=0.0)
    cam(cuts[0], HOME, 10.4, 31.0, 0.0, el=0.0, ty=-0.6, push=0.06, dur=cuts[1] - cuts[0], orbit=3)
    c = cam(cuts[1], 328.6, 5.0, 32.0, 0.0, el=2.0, ty=0.0, push=0.05, dur=0.3, orbit=2)
    cam(cuts[2], -2.8, 4.8, 17.5, 0.0, el=1.0, ty=2.4, push=0.1, dur=cuts[3] - cuts[2], orbit=8)
    cam(cuts[3], -0.2, 5.0, 26.0, 0.0, el=2.0, ty=2.0, push=0.2, dur=cuts[4] - cuts[3], orbit=-6)
    cue(cuts[1], "door_open_0", 0.8)
    cue(seen, "ui_error_1", 0.6)
    cue(cuts[3], "door_open_1", 0.7)
    for i in range(nb):
        cue(d0 + i * BEAT, "step_wood_%d" % (i % 5), 0.4)
    # ---------------------------------------------------------------- 13. click. "mbak... kebalik."
    t = d1
    mark["join"] = t
    jx, jy = 0.8, 2.4
    at(Q, t, **dict(STAND, x=jx, y=jy, z=0.05, yaw=0, oL=62, oR=62, aL=20, aR=20))
    at(K, t, **dict(STAND, x=jx, y=jy, z=NECK + 0.05, yaw=180, ekor=0))
    cue(t, "ui_pop_4", 1.0)
    cue(t, "metal_heavy_1", 0.5)
    S.effect(t, "dust", pos=(jx, jy + 0.6, 3.6), n=9, size=0.8, spread=2.6, dur=0.5)
    H.put(U, t, x=-3.6, y=2.2, yaw=-30.0)
    A.pose(U, t - 0.04, dict(DOWN), face="joy")
    U.face(t + 0.4, "blank")
    A.pose(U, t + 0.4, {"head.nod": 8})
    c = cam(t, -1.2, 4.2, 20.0, 0.0, el=2.0, ty=2.2, push=0.12, dur=2.6, orbit=4)
    H.shake(c, t, t + 0.25, 0.02)
    a = t + 0.55
    A.pose(U, a + H.sub("u5", 0) + 0.7, {"larm.swing": 76, "larm.raise": 20})
    Q.to(a + 0.7, 0.3, aR=70, aL=70, oL=10, oR=10)                                       # pats where the face should be
    Q.layer("aR", a + 0.9, a + 1.9, lambda q: 8 * math.sin(q * 24))
    Q.layer("aL", a + 0.9, a + 1.9, lambda q: -8 * math.sin(q * 24))
    e = say(U, "u5", a, "blank", "talk")
    tw = e + 0.05
    K.to(tw, 0.3, yaw=360.0 + 180.0 + 180.0)
    Q.to(tw - 0.05, 0.2, aL=0, aR=0)
    K.to(tw + 0.3, 0.1, brow=-8, pup=1.2)
    cue(tw, "whoosh_1", 0.8)
    cue(tw + 0.3, "ui_pop_2", 1.0)
    # ---------------------------------------------------------------- 14. "daftar, mas. berdua."
    t = frame(tw + 0.75)
    mark["pay"] = t
    kx, ky = -3.9, 0.9

    def together(t, **kw):
        at(Q, t, **dict(dict(STAND, x=kx, y=ky, z=0.05, yaw=58), **kw))
        at(K, t, **dict(STAND, x=kx, y=ky, z=NECK + 0.05, yaw=48, brow=-6, pup=1.1))
    together(t, buku=1, aR=30, eR=50)
    a = t + 0.08
    slam = a + H.sub("q6", 1) - 0.06
    Q.to(slam - 0.26, 0.12, aR=128, eR=10, oR=-14)
    Q.to(slam - 0.1, 0.1, aR=62, eR=6, oR=-22)
    Q.to(slam + 0.02, 0.01, buku=0)
    Q.to(slam + 0.25, 0.25, aR=0, eR=10, oR=8)
    lib("uang", (-6.0, 0.9, 3.46), yaw=14.0, vis=[(0.0, False), (slam + 0.02, True)])
    H.put(U, t, x=-10.5, y=0.2, yaw=-58.0)
    A.pose(U, t - 0.04, dict(DOWN), face="happy")
    U.face(slam + 0.02, "shock")
    U.face(slam + 0.35, "blank")
    A.pose(U, slam + 0.3, {"head.nod": 18})
    c = cam(t, -6.9, 4.6, 24.5, 0.0, el=3.0, ty=0.6, push=0.08, dur=2.0, orbit=4)
    H.shake(c, slam, slam + 0.2, 0.02)
    cue(slam, "hit_soft_3", 1.0)
    cue(slam, "wood_knock_3", 0.8)
    e = say(K, "q6", a, power=0.95)
    # ---------------------------------------------------------------- 15. the body points at the sign
    t = frame(max(e, slam + 0.7) + 0.1)
    mark["sign"] = t
    together(t, yaw=12)
    K.to(t, 0.01, yaw=20)
    K.to(t + 0.2, 0.2, brow=6, lid=0.25)
    A.pose(U, t, {"head.nod": 0})
    Q.to(t + 0.15, 0.7, oL=138, eL=0)
    A.pose(U, t + 0.75, {"head.nod": -22, "head.turn": 30})
    c = cam(t, -6.7, 5.0, 24.5, 0.0, el=1.0, ty=0.4, push=0.0, dur=0.1, orbit=0)
    c.move(t + 0.65, 0.5, tx=-5.2, tz=8.4, ty=-1.0, dist=21.0)
    for i in range(6):
        cue(t + 0.15 + 0.1 * i, "wood_knock_%d" % (i % 5), 0.25 + 0.06 * i)
    cue(t + 1.12, "ui_confirm_2", 0.8)
    cue(t + 1.12, "band:gong", 0.35)
    # ---------------------------------------------------------------- 16. thumbs up; "lah... badannya gratis?!"
    t = frame(t + 2.0)
    mark["free"] = t
    together(t, sendal=1, aR=66, eR=20, oR=26, yaw=30)
    K.to(t, 0.01, yaw=24)
    K.to(t + 0.05, 0.2, brow=-8, tilt=8)
    A.pose(U, t - 0.04, dict(DOWN, **{"head.nod": -6}), face="blank")
    H.put(U, t, x=-10.4, y=0.4, yaw=-30.0)
    cue(t, "twinkle", 0.8)
    cam(t, -6.9, 4.7, 24.5, 0.0, el=3.0, ty=0.6, push=0.12, dur=3.0, orbit=-4)
    a = t + 0.4
    A.pose(U, a + H.sub("u6", 1) - 0.1, {"larm.swing": 66, "larm.raise": 40, "rarm.swing": 66, "rarm.raise": 40, "head.nod": -12})
    e = say(U, "u6", a, "blank", "shock")
    K.to(e + 0.1, 0.12, lid=0.0)
    Q.layer("roll", e, e + 1.2, lambda q: 4 * math.sin((q - e) * 9))
    return H.finish(e + 1.0, K, Q)


def music(m, k):
    m.tiptoe(k["ask"] + 0.1, k["quiet"], 0.17)
    m.tiptoe(k["train"], k["sad"], 0.2)
    m.sad(k["sad"], k["idea"])
    m.party(k["party"], k["party_end"] - 0.05, 60 / 122.0)
    m.tiptoe(k["pay"], k["sign"] + 0.6, 0.17)
    m.button(k["stop"])
