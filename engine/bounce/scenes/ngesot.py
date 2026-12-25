"""Suster Ngesot Kejepit: the lift bites a ghost nurse on 4 January, the Monday stuck between two holidays. Ucup lends her his office chair.

Trend: hari kejepit. Borrowed clip: Cartoon Slip and Fall, once, when she shoots out of the lift.
The last picture is the first one again, so the video loops. Set "kantor": lift x -14, desk x 14, neon wall x 27, attendance machine x 38,
the same lift in 1997 / 2007 / 2017 at x 200 / 240 / 280.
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
LX = -14.0
REST10 = dict(REST, sit=0.0, rmb=0.0, rok=0.0, y=-900.0)


def rig(b, n):
    piv = rig0(b, n)
    T = [i / FPS for i in range(n)]
    v = [0.0] + [math.hypot(b["x"][i] - b["x"][i - 1], b["y"][i] - b["y"][i - 1]) * FPS for i in range(1, n)]
    v = [0.0 if q > 90 else q for q in v]
    piv["ng_rok"] = [(T[i], b["rok"][i], 0, 180.0 if b["sit"][i] > 0.5 else 0.0) for i in range(n)]
    piv["ng_rmb"] = [(T[i], -min(62.0, 1.6 * v[i]) - b["rmb"][i] + 3 * math.sin(T[i] * 4), 4 * math.sin(T[i] * 3.1), 0) for i in range(n)]
    return piv


def build():
    H = Show("ngesot", "kantor")
    S, cam, cue, say, mark, BEAT = H.S, H.cam, H.cue, H.say, H.mark, H.beat
    U = S.actor("ucup", avatar="kai", x=FAR, y=-FAR)
    U.worn, U.held = "ucup", []
    N = Puppet("suster", REST10, rig, raw=RAW + ("sit",))
    STAND = dict(lean=0, roll=0, nod=0, tilt=0, turn=0, brow=0, px=0, pz=0, pup=1, lid=0, aL=20, aR=20, oL=12, oR=12, eL=0, eR=0, lL=0, lR=0, tear=0, pitch=0, z=0, sit=0, rok=0, rmb=0, hp=0)

    def lib(prop, pos, yaw=0.0, path=None, vis=None, scale=1.0):
        S.props.append(dict(kind="lib", prop=prop, pos=pos, yaw=yaw, scale=scale, **({"path": path} if path else {}), **({"vis": vis} if vis else {})))

    def at(t, **kw):
        kw = dict(STAND, **kw)
        N.to(t - 0.005, 0.004, **{k: v for k, v in kw.items() if k in N.raw})
        N.snap(t, **{k: v for k, v in kw.items() if k not in N.raw})

    def begin(**kw):
        for k, v in dict(STAND, **kw).items():
            N.keys[k].append((-2.0, -1.9, float(v)))

    def away(who, t):
        H.put(U, t, x=FAR, y=-FAR) if who is U else N.to(t - 0.005, 0.004, x=FAR, y=-900.0)

    def feet(t0, t1, hz=3.4, deg=38):
        U.layers.append(lambda a, q: {"lleg.swing": deg * math.sin(2 * math.pi * hz * (q - t0)), "rleg.swing": -deg * math.sin(2 * math.pi * hz * (q - t0)),
                                      "root.z": 0.25 * abs(math.sin(2 * math.pi * hz * (q - t0)))} if t0 <= q < t1 else {})

    def flap(t0, t1, hz=5.0, deg=30):
        for k, s in (("aL", 1), ("aR", -1)):
            N.layer(k, t0, t1, lambda q, s=s: s * deg * math.sin(2 * math.pi * hz * (q - t0)), fade=0.03)

    # ---------------------------------------------------------------- the doors: a list of (time, half opening), 1.55 shut, 2.5 = a nurse in between
    doors = [(-1.0, 3.35), (0.0, 3.35)]

    def bite(t, back=None, loud=1.0):
        """Shut on her at t; open again a little at `back`."""
        doors.extend([(t - 0.12, 3.5), (t, 2.42), (t + 0.05, 2.62), (t + 0.1, 2.5)])
        if back:
            doors.extend([(back, 2.5), (back + 0.16, 3.5)])
        cue(t, "metal_heavy_%d" % (len(doors) % 5), loud)
        cue(t, "hit_soft_1", 0.6 * loud)
        N.to(t, 0.04, pup=0.55, brow=-20)
        N.to(t + 0.2, 0.2, pup=1.1)
        N.layer("z", t, t + 0.3, lambda q: 0.5 * math.sin(math.pi * (q - t) / 0.3), fade=0.01)
        N.layer("roll", t, t + 0.45, lambda q: 9 * math.sin((q - t) * 34) * math.exp(-5 * (q - t)), fade=0.01)

    STUCK = dict(x=LX, y=-4.9, yaw=0, lean=38, nod=14, aL=108, aR=108, oL=24, oR=24, brow=-16, pup=1.1)
    HOOK = dict(tx=LX, tz=4.4, dist=15.5, az=0.0, el=3.0, ty=-4.0)
    # ---------------------------------------------------------------- 1. "bang! gue kejepit!"
    cue(0.0, "amb_house", 0.3)
    begin(**STUCK)
    at(0.0, **STUCK)
    bite(0.10, back=0.55, loud=0.7)
    bite(0.86, back=1.22, loud=0.6)
    flap(0.0, 1.6, 4.5, 34)
    lib("lampu_merah", (LX, -5.6, 11.9))
    c = cam(0.0, push=0.1, dur=1.5, orbit=4, **HOOK)
    for q in (0.10, 0.86):
        H.shake(c, q, q + 0.22, 0.02)
    cue(0.0, "band:ding", 0.5)
    e = say(N, "s1", 0.02, power=1.25)
    # ---------------------------------------------------------------- 2. "sama, sus!" ... "hari kejepit!"
    t = frame(e)
    mark["ucup"] = t
    away(N, t)
    H.put(U, t, x=14.0, y=-3.9, yaw=0.0)
    A.pose(U, t - 0.04, dict(DOWN, **{"head.tilt": -8}), face="joy")
    A.pose(U, t + 0.08, {"larm.swing": 158, "larm.raise": -8, "head.tilt": 8})
    U.layers.append(lambda a, q, t=t: {"larm.raise": 9 * math.sin((q - t) * 17)} if t <= q < t + 1.4 else {})
    cam(t, 14.0, 5.7, 13.6, 4.0, el=2.0, ty=-3.0, push=0.14, dur=1.3, orbit=5)
    cue(t + 0.05, "ui_scratch_1", 0.4)
    a = t
    x = frame(a + H.sub("u1", 1) - 0.06)
    e = say(U, "u1", a, "joy", "talk")
    at(x, **dict(STUCK, brow=16, lid=0.42, nod=8, aL=100, aR=100))                         # she is not amused; the calendar explains it
    doors.append((x - 0.02, 3.4))
    bite(x + 0.42, loud=0.8)
    c = cam(x, -11.4, 5.9, 21.0, 6.0, el=2.0, ty=-4.0, push=0.12, dur=1.3, orbit=-5)
    H.shake(c, x + 0.42, x + 0.62, 0.014)
    N.to(x + 0.62, 0.1, lid=0.42, brow=18)
    # ---------------------------------------------------------------- 3. "kejepit LIFT, bang!"
    t = frame(e)
    at(t, **dict(STUCK, brow=22, lid=0.1))
    doors.append((t - 0.02, 3.3))
    a = t + 0.02
    bite(a + 0.55)
    N.to(a + 0.5, 0.08, brow=26, lid=0.0, lean=30, nod=4)
    c = cam(t, LX, 3.7, 9.6, -5.0, el=2.0, ty=-3.6, push=0.12, dur=1.3, orbit=6, crash=0.3)
    H.shake(c, a + 0.55, a + 0.75, 0.02)
    e = say(N, "s2", a, power=1.2)
    # ---------------------------------------------------------------- 4. heave... ho... pop
    t = frame(e + 0.02)
    mark["pull"] = t
    H.put(U, t, x=LX + 0.2, y=0.3, yaw=180.0)
    A.pose(U, t - 0.04, dict(DOWN, **{"larm.swing": 62, "rarm.swing": 62, "torso.pitch": -14}), face="worried")
    at(t, **dict(STUCK, aL=128, aR=128, oL=4, oR=4, brow=-18))
    h1, pop = t + 0.42, t + 0.95
    U.layers.append(lambda a, q, t=t: {"torso.pitch": -16 * abs(math.sin((q - t) * math.pi / 0.48)), "root.y": 0.45 * abs(math.sin((q - t) * math.pi / 0.48)),
                                       "root.z": 0.0} if t <= q < pop else {})
    N.layer("lean", t, pop, lambda q, t=t: 12 * abs(math.sin((q - t) * math.pi / 0.48)), fade=0.01)
    N.layer("jaw", t, pop, lambda q: 0.7, fade=0.01)
    H.tremble(N, t, pop, 2.2, 15)
    H.tremble(U, t, pop, 2.0, 14)
    for i, q in enumerate((t + 0.1, h1 + 0.08)):
        cue(q, "creak", 0.55)
        cue(q, "cloth_%d" % (i + 1), 0.8)
    cam(t, LX + 0.2, 4.2, 21.5, 56.0, el=5.0, ty=-1.2, push=0.14, dur=1.0, orbit=8)
    # she shoots down the corridor on her tummy, through everything
    t = frame(pop)
    mark["slip"] = t
    doors.extend([(t - 0.06, 2.5), (t + 0.02, 4.4), (t + 9.0, 4.4)])
    away(U, t)
    T1 = 1.5
    X0, X1 = -10.0, 33.0
    pos = lambda q, t=t: X0 + (X1 - X0) * (1 - (1 - min(1.0, max(0.0, q - t) / T1)) ** 1.35)  # noqa
    when = lambda x: t + T1 * (1 - (1 - (x - X0) / (X1 - X0)) ** (1 / 1.35))  # noqa
    at(t, x=X0, y=2.0, yaw=-90, lean=76, nod=34, aL=172, aR=172, oL=22, oR=22, brow=-24, pup=0.6)
    N.layer("x", t, t + T1 - 0.01, lambda q, t=t: pos(q) - X0, fade=0.0001)
    N.layer("yaw", t, t + T1, lambda q, t=t: 34 * math.sin((q - t) * 9), fade=0.02)
    N.layer("jaw", t, t + T1, lambda q: 0.9, fade=0.02)
    N.layer("roll", t, t + T1, lambda q: 8 * math.sin(q * 23), fade=0.02)
    flap(t, t + T1, 7, 20)
    cue(t, "viral:slip", 1.35)
    cue(t, "ui_pop_4", 0.8)
    cue(t + 0.05, "whoosh_2", 0.7)

    def fly(prop, x, y, z, t0, vx, vy, vz, spin, floor=0.0, extra=0.0, yaw0=0.0, end=None, pit=1.0):
        """Stands at (x, y, z) from the cut on, is knocked away at t0."""
        P, q = [(0.0, x, y, yaw0, z, 0.0, 1.0), (t0, x, y, yaw0, z, 0.0, 1.0)], t0
        while q < (end or t0 + 2.2):
            q += 1 / FPS
            u = q - t0
            zz = z + vz * u - 17 * u * u
            land = zz <= floor + 0.2 and u > 0.12
            P.append((q, x + vx * u, y + vy * u, yaw0 + spin * u, max(floor + 0.2, zz), (pit * spin * 0.8 * u) if not land else (90.0 if pit else 0.0), 1.0))
            if land:
                break
        P.append((q + 30.0, *P[-1][1:]))
        lib(prop, (x, y, z), path=P, vis=[(0.0, False), (t, True), (t + T1 + 0.05, False)])
    fly("papan_licin", -1.5, 2.4, 0.0, when(-3.2), 15, 3.0, 13, 560, yaw0=-10)
    lib("dispenser", (9.0, 0.3, 0.0), yaw=0.0, vis=[(0.0, False), (t, True), (t + T1 + 0.05, False)])
    fly("galon", 9.0, 0.3, 3.3, when(7.6), 9, 3.5, 11, 420)
    lib("kertas", (19.5, 2.2, 0.0), vis=[(0.0, False), (t, True), (when(18.4), False)])
    for i in range(16):
        r = (i * 0.618) % 1.0
        fly("lembar", 19.5 + r - 0.5, 1.8 + (i % 4) * 0.4, 0.2 + 0.13 * i, when(18.4), 5 + 13 * r, -5 + 10 * ((i * 0.37) % 1.0), 9 + 9 * ((i * 0.77) % 1.0), 400 - 90 * (i % 7), pit=0.7)
    for x, snd in ((-3.2, "plate_1"), (7.6, "hit_soft_3"), (18.4, "cloth_3")):
        cue(when(x), snd, 1.0)
        cue(when(x), "wood_knock_%d" % (abs(int(x)) % 5), 0.7)
        S.effect(when(x), "dust", pos=(x + 1.6, 2.2, 1.6), n=7, size=0.7, spread=2.4, dur=0.45)
    c = cam(t, X0 + 1.0, 4.2, 21.0, -44.0, el=7.0, ty=1.6, push=0.0, dur=0.05, orbit=0)
    c.layer(lambda q, t=t: {"tx": pos(max(t, q - 0.05)) - X0, "az": 14 * math.sin((q - t) * 1.6)})
    for x in (-3.2, 7.6, 18.4):
        H.shake(c, when(x), when(x) + 0.16, 0.014)
    # ---------------------------------------------------------------- 5. she bounces off something and slides back to his feet
    t = frame(t + T1)
    mark["back"] = t
    cue(t - 0.08, "bodyfall_1", 0.9)
    cue(t - 0.08, "hit", 0.4)
    ux, uy = -7.6, 1.2
    H.put(U, t, x=ux, y=uy, yaw=-58.0)
    A.pose(U, t - 0.04, dict(DOWN), face="blank")
    A.pose(U, t + 0.1, {"head.turn": -14})
    stop = t + 0.62
    at(t, x=ux + 17.0, y=2.4, yaw=90, lean=66, nod=30, aL=165, aR=165, oL=20, oR=20, pup=1.2)
    N.layer("x", t, t + 40, lambda q, t=t: -13.4 * (1 - (1 - min(1.0, (q - t) / 0.62)) ** 1.7), fade=0.0001)
    N.layers[-1] = ("x", t, stop, N.layers[-1][3], 0.0001)
    N.to(stop - 0.001, 0.001, x=ux + 3.6)
    N.layer("yaw", t, stop, lambda q, t=t: -540 * (1 - (q - t) / 0.62), fade=0.0001)
    N.to(stop + 0.02, 0.22, lean=6, nod=-14, aL=16, aR=16, pup=1.0, brow=-4)
    cue(t, "slide_down", 0.35)
    cue(stop, "ui_pop_1", 0.8)
    for i in range(7):                                                                    # the last sheets come down
        zf = lambda q, i=i, t=t: max(0.15, 11 + 0.9 * i - 5.2 * (q - t))  # noqa
        lib("lembar", (0, 0, 0), path=[(0.0, -9.5 + 1.7 * i, 2.6 - 0.5 * (i % 3), 0, 12.0, 0.0, 1.0)] + [(t + j / 12, -9.5 + 1.7 * i + 0.8 * math.sin(j * 0.6 + i), 2.8 - 0.8 * (i % 3), 40 * i + 14 * j,
             zf(t + j / 12), 22 * math.sin(j * 0.7 + i) if zf(t + j / 12) > 0.2 else 0.0, 1.0) for j in range(70)], vis=[(0.0, False), (t, True), (t + 5.0, False)])
    cam(t, ux + 2.4, 4.0, 19.5, 0.0, el=3.0, ty=1.6, push=0.12, dur=1.0, orbit=5)
    # "suster... ngesot?!"
    t = frame(stop + 0.42)
    mark["who"] = t
    A.pose(U, t, {"head.nod": 16, "head.turn": 0})
    H.put(U, t, x=ux, y=uy, yaw=-26.0)
    away(N, t)
    a = t - 0.12
    cam(t, ux, 4.4, 9.4, -4.0, el=0.0, ty=uy, push=0.16, dur=1.4, orbit=5)
    x = frame(a + H.sub("u2", 1) - 0.06)
    e = say(U, "u2", a, "blank", "talk", late=(1, "shock", "shock"))
    H.put(U, x, x=ux, y=uy, yaw=-58.0)
    at(x, x=ux + 3.8, y=2.2, yaw=52, brow=-4, tilt=8, nod=-10)
    U.layers.append(lambda a, q, x=x: {"root.z": max(0.0, 11 * (q - x) - 19 * (q - x) ** 2), "larm.raise": 70 + 20 * math.sin(q * 38), "rarm.raise": 70 - 20 * math.sin(q * 38),
                                       "lleg.swing": 28 * math.sin(q * 30), "rleg.swing": -28 * math.sin(q * 30)} if x <= q < x + 0.58 else {})
    N.to(x + 0.05, 0.14, aR=150, oR=30)                                                    # hi!
    N.layer("oR", x + 0.1, e + 0.3, lambda q: 22 * math.sin(q * 19))
    N.to(x, 0.1, jaw=0.35)
    N.to(e + 0.1, 0.05, jaw=0.0)
    cam(x, ux + 2.0, 4.6, 18.0, 3.0, el=2.0, ty=1.8, push=0.14, dur=1.0, orbit=-5, crash=0.25)
    cue(x, "gasp", 0.4)
    cue(x + 0.56, "step_tile_1", 0.8)
    # ---------------------------------------------------------------- 6. "tiga puluh taun, bang. lift-nya nggak pernah nungguin."
    t = frame(e + 0.05)
    mark["sad"] = t
    away(U, t)
    at(t, x=ux + 3.8, y=2.2, yaw=14, brow=-18, nod=6, lid=0.16, pup=0.95, tilt=-5)
    N.to(t + 1.0, 0.3, pz=-8, nod=10)
    cam(t, ux + 3.8, 3.0, 9.4, 8.0, el=2.0, ty=2.2, push=0.12, dur=1.6, orbit=-6)
    a = t + 0.02
    e = say(N, "s3", a, power=0.9)
    cuts, b0 = [], frame(a + H.sub("s3", 1) - 0.12)
    gap = 0.8
    for j, (x, nm) in enumerate(((200.0, "pintu_1997"), (240.0, "pintu_2007"), (280.0, "pintu_2017"))):
        c0 = frame(b0 + j * gap)
        shut = c0 + 0.5
        cuts.append(c0)
        at(c0, x=x, y=5.6 - 0.3 * j, yaw=180, lean=34, nod=6, aL=110, aR=70)
        N.to(c0, 0.46, y=-2.2)
        N.layer("aL", c0, shut, lambda q, c0=c0: 48 * math.sin((q - c0) * 24), fade=0.01)
        N.layer("aR", c0, shut, lambda q, c0=c0: -48 * math.sin((q - c0) * 24), fade=0.01)
        N.layer("yaw", c0, shut, lambda q, c0=c0: 11 * math.sin((q - c0) * 24), fade=0.01)
        N.to(shut, 0.08, lean=-6, nod=-12, aL=60, aR=60, oL=50, oR=50)
        for s in (-1, 1):
            K = [(0.0, x + s * 4.2, -6.35, 0.0, 0.0, 0.0, 1.0), (c0 + 0.12, x + s * 4.2, -6.35, 0.0, 0.0, 0.0, 1.0), (shut, x + s * 1.55, -6.35, 0.0, 0.0, 0.0, 1.0),
                 (shut + 0.05, x + s * 1.7, -6.35, 0.0, 0.0, 0.0, 1.0), (shut + 0.1, x + s * 1.55, -6.35, 0.0, 0.0, 0.0, 1.0), (90.0, x + s * 1.55, -6.35, 0.0, 0.0, 0.0, 1.0)]
            lib(nm, (x, -6.35, 0.0), path=K)
        cc = cam(c0, x, 6.0, 21.0, 0.0, el=4.0, ty=-3.0, push=0.12, dur=gap, orbit=3)
        H.shake(cc, shut, shut + 0.16, 0.014)
        cue(shut, "metal_heavy_%d" % (j + 1), 0.7)
        cue(c0 + 0.02, "ui_pop_%d" % j, 0.5)
        cue(c0 + 0.14, "band:ding", 0.25)
    # "semua libur. gue belum pernah pulang."
    t = frame(max(e + 0.02, cuts[-1] + gap - 0.04))
    mark["home"] = t
    wx = 5.6
    at(t, x=wx, y=2.2, yaw=22, brow=-22, nod=10, lid=0.2, pup=0.95, pz=-6)
    a = t + 0.02
    N.to(a + H.sub("s4", 1), 0.3, brow=-26, nod=2, pz=8, tilt=8, pup=1.25, lid=0.05)
    N.to(a + H.sub("s4", 1) + 0.2, 1.1, tear=0.85)
    x = frame(a + H.sub("s4", 1) - 0.05)
    cam(t, wx + 1.2, 5.4, 20.0, -12.0, el=4.0, ty=1.4, push=0.12, dur=1.5, orbit=5)
    e = say(N, "s4", a, power=0.85)
    cam(x, wx, 3.0, 8.6, 10.0, el=3.0, ty=2.2, push=0.14, dur=1.7, orbit=-6)
    # ---------------------------------------------------------------- 7. "nih. kursi gue ada rodanya."
    t = frame(e + 0.05)
    mark["chair"] = t
    away(N, t)
    H.put(U, t, x=13.0, y=2.0, yaw=-38.0)
    A.pose(U, t - 0.04, dict(DOWN, **{"larm.swing": 66, "rarm.swing": 66, "larm.raise": 2, "rarm.raise": 2, "torso.pitch": 6}), face="happy")
    a = t - 0.06
    x = frame(a + H.sub("u3", 1) - 0.05)
    z = frame(a + H.sub("u3", 2) - 0.03)
    Kr = [(0.0, FAR, -FAR, 0.0, 0.0, 0.0, 1.0)]

    def chair(q, x, y, yaw, z=0.0, pitch=0.0):
        Kr.append((q, x, y, yaw, z, pitch, 1.0))
    chair(t - 1 / FPS, FAR, -FAR, 0.0)
    chair(t, 16.6, 3.4, 20.0)
    chair(x - 1 / FPS, 16.6, 3.4, 20.0)
    cam(t, 14.7, 4.4, 17.0, 0.0, el=2.0, ty=2.2, push=0.12, dur=1.0, orbit=4)
    cue(t, "band:roda", 0.25)
    away(U, x)
    q = x
    while q < z - 1.5 / FPS:                                                                          # the hero shot: it turns like a prize
        chair(q, 27.0, 2.0, 40.0 + 700.0 * (1 - math.exp(-3.2 * (q - x))))
        q += 1 / FPS
    chair(z - 1 / FPS, 27.0, 2.0, 40.0 + 700.0 * (1 - math.exp(-3.2 * (z - x))))
    cam(x, 27.0, 3.7, 14.5, 0.0, el=4.0, ty=1.6, push=0.18, dur=1.0, orbit=6)
    cue(x, "twinkle", 0.9)
    cue(x, "whoosh_1", 0.5)
    S.effect(x + 0.12, "sparkle", pos=(27.0, 3.0, 4.6), n=5, size=0.9, area=2.6, hold=3)
    e = say(U, "u3", a, "happy", "talk")
    H.put(U, z, x=11.2, y=1.6, yaw=-34.0)
    A.pose(U, z - 0.04, dict(DOWN, **{"larm.swing": 78, "larm.raise": 12}), face="happy")
    chair(z, 13.6, 2.6, 30.0)
    at(z, x=17.0, y=2.4, yaw=40, brow=-4, pup=1.4, nod=-4)
    N.to(z + 0.35, 0.15, jaw=0.5, brow=-10, z=0.35)
    cam(z, 14.2, 4.3, 19.5, -4.0, el=2.0, ty=2.0, push=0.12, dur=1.2, orbit=5)
    # ---------------------------------------------------------------- 8. the race
    d0 = frame(e)
    nb = 16
    grid = [frame(d0 + b * BEAT) for b in (0, 3, 6, 8, 12)] + [frame(d0 + nb * BEAT)]
    d1 = grid[-1]
    mark["party"], mark["party_end"] = d0, d1
    sn = lambda q: math.sin(math.pi * (q - d0) / BEAT)  # noqa
    SEAT = dict(z=2.05, sit=1, lean=-8, nod=4, aL=160, aR=160, oL=24, oR=24, lL=20, lR=30, brow=-6, pup=1.2)

    def ride(t0, t1, fn, step=1 / FPS):
        """Chair and nurse together: fn(q) -> x, y, yaw."""
        q = t0
        X, Y, W = zip(*[fn(t0 + i * step) for i in range(int((t1 - t0) / step) + 2)])
        chair(t0 - 1 / FPS, *Kr[-1][1:4])
        n = len(X)
        while q < t1 - 0.5 * step:
            i = min(n - 1, int(round((q - t0) / step)))
            chair(q, X[i], Y[i], W[i])
            N.to(q - 0.004, 0.003, x=X[i], y=Y[i], yaw=W[i])
            q += step
    # a) off they go, seen from the side
    at(grid[0], **SEAT)
    fa = lambda q: (-6 + 25.0 * (q - grid[0]), 2.0 + 0.5 * math.sin(q * 7), -90 + 9 * math.sin(q * 8))  # noqa
    ride(grid[0], grid[1], fa)
    H.put(U, grid[0], x=-9.4, y=2.0, yaw=-90.0)
    A.pose(U, grid[0] - 0.04, dict(DOWN, **{"larm.swing": 82, "rarm.swing": 82, "torso.pitch": 16}), face="joy")
    U.layers.append(lambda a, q: {"root.x": 25.0 * (q - grid[0])} if grid[0] <= q < grid[1] - 0.001 else {})
    feet(grid[0], grid[1], 3.6, 46)
    c = cam(grid[0], -5.4, 5.0, 25.0, 0.0, el=4.0, ty=1.0, push=0.0, dur=0.05, orbit=0)
    c.layer(lambda q: {"tx": 25.0 * (max(grid[0], min(q, grid[1])) - grid[0]), "az": -10 * math.sin((q - grid[0]) * 1.2)})
    for i in range(18):
        cue(grid[0] + 0.1 * i, "step_tile_%d" % (i % 5), 0.3)
    cue(grid[0], "band:roda", 0.4)
    cue(grid[0], "whoosh_0", 0.8)
    H.lines.append((round(grid[0] + 0.02, 3), "s5"))
    N.layer("jaw", grid[0], grid[2], lambda q: 0.85, fade=0.02)
    # b) from the front, the mop robot is after them
    fb = lambda q: (4 + 17.0 * (q - grid[1]), 2.0 + 0.9 * math.sin((q - grid[1]) * 6), -90 + 22 * math.sin((q - grid[1]) * 6))  # noqa
    at(grid[1], **SEAT)
    ride(grid[1], grid[2], fb)
    H.put(U, grid[1], x=0.4, y=2.0, yaw=-90.0)
    U.layers.append(lambda a, q: {"root.x": 17.0 * (q - grid[1]), "root.y": 0.9 * math.sin((q - grid[1]) * 6)} if grid[1] <= q < grid[2] - 0.001 else {})
    feet(grid[1], grid[2], 3.6, 46)
    Rb = [(0.0, FAR, -FAR, 0.0, 0.0, 0.0, 1.0), (grid[1] - 1 / FPS, FAR, -FAR, 0.0, 0.0, 0.0, 1.0)]
    q = grid[1]
    while q < grid[2] - 1.5 / FPS:
        Rb.append((q, -7.5 + 18.5 * (q - grid[1]), 4.6 + 1.2 * math.sin(q * 8), -90 + 20 * math.cos(q * 8), 0.14 * abs(math.sin(q * 20)), 0.0, 1.0))
        q += 1 / FPS
    Rb.append((grid[2] - 1 / FPS, *Rb[-1][1:]))
    c = cam(grid[1], 3.6, 4.2, 18.0, -62.0, el=8.0, ty=2.0, push=0.0, dur=0.05, orbit=0)
    c.layer(lambda q: {"tx": 17.0 * (max(grid[1], min(q, grid[2])) - grid[1]), "az": 8 * math.sin((q - grid[1]) * 2)})
    cue(grid[1], "whoosh_2", 0.7)
    for i in range(4):
        cue(grid[1] + 0.33 * i, "blip", 0.35)
    # c) spinning under the neon
    at(grid[2], **SEAT)
    ride(grid[2], grid[3], lambda q: (26.6, 1.6, 1500.0 * (q - grid[2]) - 260 * (q - grid[2]) ** 2))
    away(U, grid[2])
    Rb += [(grid[2], FAR, -FAR, 0.0, 0.0, 0.0, 1.0)]
    cam(grid[2], 26.6, 6.0, 17.0, 0.0, el=6.0, ty=0.6, push=0.14, dur=grid[3] - grid[2], orbit=10)
    cue(grid[2], "whoosh_1", 0.8)
    cue(grid[2] + 0.4, "whoosh_0", 0.6)
    for i in range(12):
        an = i * 0.52
        lib("lembar", (0, 0, 0), path=[(0.0, FAR, -FAR, 0, 0, 0, 1.0), (grid[2] - 1 / FPS, FAR, -FAR, 0, 0, 0, 1.0)] + [(grid[2] + j / 12, 26.6 + (3.4 + 0.06 * j) * math.cos(an + j * 0.34), 1.4 + (2.6 + 0.05 * j) * math.sin(an + j * 0.34),
             60 * j + 30 * i, 1.6 + 0.55 * i + 1.2 * math.sin(j * 0.25 + i), 40 * math.sin(j * 0.6 + i), 1.0) for j in range(int((grid[3] - grid[2]) * 12) + 3)], vis=[(0.0, False), (grid[2], True), (grid[3], False)])
    # d), e) chair joget, wide and then close
    for g0, g1, X, wide in ((grid[3], grid[4], 26.6, True), (grid[4], grid[5], 26.6, False)):
        at(g0, **SEAT)
        ride(g0, g1, lambda q: (X - 2.0 + 0.6 * sn(q), 1.6, 26 * sn(q) + (0 if wide else -8)))
        N.layer("aL", g0, g1, lambda q: -50 - 60 * sn(q), fade=0.03)
        N.layer("aR", g0, g1, lambda q: -50 + 60 * sn(q), fade=0.03)
        N.layer("roll", g0, g1, lambda q: 11 * sn(q), fade=0.03)
        N.layer("lL", g0, g1, lambda q: 26 * sn(q), fade=0.03)
        N.layer("lR", g0, g1, lambda q: -26 * sn(q), fade=0.03)
        N.layer("jaw", g0, g1, lambda q: 0.45 + 0.35 * abs(sn(q)), fade=0.03)
        N.layer("z", g0, g1, lambda q: 0.25 * abs(sn(q)), fade=0.03)
        H.put(U, g0, x=X + (3.2 if wide else 2.4), y=1.4, yaw=0.0)
    A.pose(U, grid[3] - 0.04, dict(DOWN), face="joy")

    def joget(_a, q):
        if not grid[3] - 0.001 <= q < d1:
            return {}
        s = sn(q)
        return {"root.z": 0.9 * abs(s), "root.yaw": 20 * s, "torso.roll": 13 * s, "head.tilt": -12 * s, "larm.swing": 80 + 62 * s, "rarm.swing": 80 - 62 * s, "larm.raise": -20 * max(0.0, s), "rarm.raise": -20 * max(0.0, -s),
                "lleg.swing": 26 * s, "rleg.swing": -26 * s}
    U.layers.append(joget)
    Rb.append((grid[3] - 1 / FPS, FAR, -FAR, 0.0, 0.0, 0.0, 1.0))
    q = grid[3]
    while q < d1 - 0.5 / FPS:
        Rb.append((q, 26.6 + 0.8 * sn(q), 6.0, 720 * (q - grid[3]) / BEAT / 4, 0.3 * abs(sn(q)), 0.0, 1.0))
        q += 1 / FPS
    Rb += [(d1, FAR, -FAR, 0.0, 0.0, 0.0, 1.0)]
    cam(grid[3], 26.4, 6.6, 26.5, -6.0, el=4.0, ty=0.8, push=0.12, dur=grid[4] - grid[3], orbit=10)
    cam(grid[4], 26.2, 5.2, 20.5, 5.0, el=2.0, ty=1.4, push=0.1, dur=d1 - grid[4], orbit=-10)
    for i in range(8, nb):
        cue(d0 + i * BEAT, "step_tile_%d" % (i % 5), 0.45)
    lib("robot_pel", (0, 0, 0), path=Rb)
    # ---------------------------------------------------------------- 9. the attendance machine
    t = d1
    mark["absen"] = t
    away(U, t)
    at(t, **dict(SEAT, aL=60, aR=60, brow=-10, pup=0.8))
    ride(t, t + 0.5, lambda q: (28.0 + 6.0 * (1 - (1 - min(1, (q - t) / 0.42)) ** 2), 0.6, -62 - 28 * (1 - min(1, (q - t) / 0.42))))
    N.to(t + 0.3, 0.12, lean=16)
    N.to(t + 0.5, 0.2, lean=0, aR=96, oR=2, aL=30, hp=1, pup=1.1)
    N.to(t + 0.5, 0.1, yaw=-62.0)
    chair(t + 0.62, 34.0, 0.6, -62.0)
    lib("layar_siap", (38.0, -4.6, 5.7), vis=[(0.0, True), (t + 0.9, False)])
    c = cam(t, 35.2, 5.2, 21.5, 8.0, el=2.0, ty=-1.4, push=0.14, dur=1.6, orbit=-6)
    cue(t, "creak", 0.8)
    cue(t + 0.9, "ui_error_2", 0.9)
    lib("layar_telat", (38.0, -4.6, 5.7), vis=[(0.0, False), (t + 0.9, True)])
    H.shake(c, t + 0.9, t + 1.05, 0.01)
    a = t + 0.96
    H.lines.append((round(a, 3), "m1"))
    N.to(t + 1.0, 0.1, pup=0.7, brow=-20, aR=30, hp=0)
    x = frame(a + H.sub("m1", 1) - 0.08)
    e = a + H.dur("m1")
    cam(x, 38.0, 5.7, 9.4, 0.0, el=0.0, ty=-4.6, push=0.16, dur=1.3, orbit=4)
    cue(x, "band:gong", 0.35)
    t = frame(e)
    mark["pay"] = t
    away(U, t)
    at(t, **dict(SEAT, x=34.0, y=0.6, yaw=-12, lean=6, nod=4, aL=48, aR=48, oL=-10, oR=-10, eL=50, eR=50, brow=-24, pup=1.35, px=8, lL=0, lR=4))
    chair(t, 34.0, 0.6, -12.0)
    N.layer("lL", t, t + 1.8, lambda q: 7 * math.sin(q * 9))
    N.layer("lR", t, t + 1.8, lambda q: -7 * math.sin(q * 9))
    cam(t, 34.0, 5.0, 10.4, 6.0, el=0.0, ty=0.8, push=0.12, dur=1.8, orbit=-5)
    e = say(N, "s6", t + 0.03, power=0.9)
    # ---------------------------------------------------------------- 10. home at last: she makes it, almost
    t = frame(e + 0.02)
    mark["last"] = t
    at(t, **dict(SEAT, x=2.0, y=1.0, yaw=90, pup=1.2))
    slam = t + 1.2
    run = lambda q: max(0.0, min(1.0, (q - t) / 0.95))  # noqa
    ride(t, slam, lambda q: (2.0 - 16.0 * math.sin(run(q) * math.pi / 2), 1.0 - 3.4 * run(q) ** 2.4, 90 + 90 * run(q) ** 1.6))
    N.layer("jaw", t, slam, lambda q: 0.7, fade=0.03)
    flap(t, slam, 3.4, 20)
    H.put(U, t, x=5.6, y=-0.6, yaw=62.0)
    A.pose(U, t - 0.04, dict(DOWN), face="joy")
    A.pose(U, t + 0.1, {"larm.swing": 150, "larm.raise": -30})
    U.layers.append(lambda a, q, t=t: {"larm.raise": 16 * math.sin((q - t) * 17)} if t <= q < slam else {})
    doors.extend([(t - 0.02, 4.4), (t + 0.8, 4.4), (slam - 0.02, 3.35)])
    c = cam(t, 0.0, 5.4, 25.0, -6.0, el=4.0, ty=-2.0, push=0.0, dur=0.05, orbit=0)
    c.layer(lambda q, t=t: {"tx": -13.6 * (lambda u: u * u * (3 - 2 * u))(max(0.0, min(1.0, (q - t) / 1.0))), "dist": -4.0 * max(0.0, min(1.0, (q - t) / 1.2))})
    cue(t, "band:roda", 0.7)
    cue(t + 0.35, "band:ding", 0.6)
    t = frame(slam)
    mark["loop"] = t
    away(U, t)
    chair(t - 1 / FPS, *Kr[-1][1:4])
    chair(t, FAR, -FAR, 0.0)
    at(t, **STUCK)
    bite(t + 0.10, back=t + 0.72)
    flap(t + 0.3, t + 1.0, 4.5, 30)
    N.to(t + 0.62, 0.3, jaw=0.35)
    c = cam(t, push=0.0, dur=0.05, orbit=0, **dict(HOOK, dist=14.6))
    c.move(t + 0.35, 0.6, dist=15.5)
    H.shake(c, t + 0.10, t + 0.32, 0.024)
    lib("kursi_kantor", (0, 0, 0), path=Kr + [(90.0, *Kr[-1][1:])])
    doors.sort(key=lambda p: p[0])
    for s in (-1, 1):
        lib("pintu_lift", (LX + s * 2.5, -6.35, 0.0), path=[(q, LX + s * w, -6.35, 0.0, 0.0, 0.0, 1.0) for q, w in doors] + [(90.0, LX + s * doors[-1][1], -6.35, 0.0, 0.0, 0.0, 1.0)])
    return H.finish(t + 0.95, N)


def music(m, k):
    b = 60 / 132.0
    m.chase(0.0, k["ucup"], 176)
    m.tiptoe(k["ucup"] + 0.05, k["pull"], 0.16)
    m.chase(k["slip"], k["back"], 188)
    m.tiptoe(k["who"], k["sad"], 0.18)
    m.sad(k["sad"], k["chair"])
    m.tiptoe(k["chair"], k["party"] - 0.1, 0.15, [0, 2, 3, 4, 5, 7, 8, 9])
    m.party(k["party"], k["party_end"] - 0.05, b)
    m.tiptoe(k["pay"], k["last"], 0.18)
    m.chase(k["last"], k["loop"], 188)
