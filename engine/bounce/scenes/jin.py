"""Jin Kalah Sama AI: Ucup wakes a grand jinn, but asks his phone what to wish for. The jinn ends up pouring his heart out to it.

Trend: asking an AI for everything, and confiding in it. Borrowed clip: wrong-answer
buzzer. The set "dapur" holds three places: kitchen by day (x 0), kitchen at 3 a.m. (x 100), inside the teapot (x 200).
"""
import math
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import act as A  # noqa
from komedi import Show, Puppet, DOWN, FPS, frame  # noqa

TX, TY = -1.0, 0.2                 # the teapot on the table (opening at z 5.05)
FAR = 300.0
REST = dict(x=TX, y=TY, z=4.4, yaw=0.0, size=0.02, pitch=0.0, lean=0.0, roll=0.0, nod=0.0, tilt=0.0, turn=0.0, jaw=0.0, brow=0.0, brow1=0.0, px=0.0, pz=0.0,
            pup=1.0, lid=0.0, aL=0.0, aR=0.0, oL=10.0, oR=10.0, eL=15.0, eR=15.0, tear=0.0, fount=0.0, fing=0.0, fingL=0.0, hp=0.0)
HREST = dict(x=FAR, y=-FAR, z=0.0, yaw=0.0, size=1.0, pitch=0.0, nod=0.0, roll=0.0, jaw=0.0, blink=0.0)


def rig(b, n):
    T, R = [i / FPS for i in range(n)], range(n)
    on = lambda c, i: 1.0 if b[c][i] > 0.5 else 0.001  # noqa
    piv = {"jn_body": [(T[i], -b["lean"][i], b["roll"][i], 0) for i in R],
           "jn_head": [(T[i], b["nod"][i] + 0.5 * b["lean"][i], b["tilt"][i], b["turn"][i]) for i in R],
           "jn_mouth": [(T[i], 0, 0, 0, 1.0 - 0.15 * min(1.0, b["jaw"][i]), 1, 0.16 + 1.05 * max(0.0, b["jaw"][i])) for i in R],
           "jn_beard": [(T[i], 14 * max(0.0, b["jaw"][i]), 0, 0) for i in R],
           "jn_armL": [(T[i], b["aL"][i], b["oL"][i], 0) for i in R], "jn_armR": [(T[i], b["aR"][i], -b["oR"][i], 0) for i in R],
           "jn_elL": [(T[i], b["eL"][i], 0, 0) for i in R], "jn_elR": [(T[i], b["eR"][i], 0, 0) for i in R],
           "jn_finger": [(T[i], 0, 0, 0, on("fing", i)) for i in R], "jn_hp": [(T[i], 0, 0, 0, on("hp", i)) for i in R],
           "jn_fingerL": [(T[i], 0, 0, 0, on("fingL", i)) for i in R],
           "jn_browL": [(T[i], 0, b["brow"][i], 0) for i in R], "jn_browR": [(T[i], 0, -b["brow"][i] - b["brow1"][i], 0) for i in R]}
    for j in range(4):
        piv["jn_t%d" % j] = [(T[i], 4 * math.sin(T[i] * 3 + j), 5 * math.sin(T[i] * 3.7 + 1.3 * j), (70 + 25 * j) * T[i] % 360) for i in R]
    for f in range(2):
        piv["jn_f%d" % f] = [(T[i], 0, 0, 0, 1.0 if b["fount"][i] > 0.5 and (i // 2) % 2 == f else 0.001) for i in R]
    for s in "LR":
        piv["jn_pup" + s] = [(T[i], b["pz"][i], 0, b["px"][i], b["pup"][i], 1.0, b["pup"][i]) for i in R]
        piv["jn_lid" + s] = [(T[i], 0, 0, 0, 1, 1, max(0.001, min(1.0, b["lid"][i]))) for i in R]
        piv["jn_tear" + s] = [(T[i], 0, 0, 0, 1, 1, max(0.001, b["tear"][i])) for i in R]
    return piv


def hrig(b, n):
    T, R = [i / FPS for i in range(n)], range(n)
    talk = lambda i: b["jaw"][i] > 0.12  # noqa
    piv = {"hp_body": [(T[i], 0, b["roll"][i], 0) for i in R],
           "hp_mouth": [(T[i], 0, 0, 0, 1, 1, 0.2 + b["jaw"][i]) if talk(i) else (T[i], 0, 0, 0, 0.001) for i in R],
           "hp_smile": [(T[i], 0, 0, 0, 0.001 if talk(i) else 1.0) for i in R]}
    for s in "LR":
        piv["hp_eye" + s] = [(T[i], 0, 0, 0, 1, 1, max(0.08, 1 - b["blink"][i])) for i in R]
    return piv


def build():
    H = Show("jin", "dapur")
    S, cam, cue, say, mark, BEAT = H.S, H.cam, H.cue, H.say, H.mark, H.beat
    U = S.actor("ucup", avatar="kai", x=1.75, y=-0.15, yaw=80)
    U.worn = "ucup"
    J, HP = Puppet("jin", REST, rig, raw=("fount", "fing", "fingL", "hp")), Puppet("hape", HREST, hrig)

    def lib(prop, pos, yaw=0.0, path=None, vis=None, scale=1.0):
        S.props.append(dict(kind="lib", prop=prop, pos=pos, yaw=yaw, scale=scale, **({"path": path} if path else {}), **({"vis": vis} if vis else {})))

    def jump(t, **kw):
        """The jinn is somewhere else (or posed differently) from the cut at t."""
        J.to(t - 0.01, 0.01, **kw)

    def grow(t, a, b, dur=0.3, over=0.1):
        """Size a -> b with a soft bounce."""
        J.to(t, dur, size=b)
        J.layer("size", t, t + dur + 0.55, lambda q: over * (b - a) * math.sin((q - t) / dur * math.pi * 1.5) * math.exp(-3.0 * (q - t)) if q > t + 0.6 * dur else 0.0, fade=0.05)

    def pof(t, x, y, z, s=1.0, dur=0.55):
        """A puff of purple smoke."""
        K = [(0.0, x, y, 0.0, z, 0.0, 0.02), (t, x, y, 0.0, z, 0.0, 0.3 * s), (t + 0.14, x, y, 30.0, z + 0.2, 0.0, 1.0 * s), (t + dur, x, y, 80.0, z + 1.4, 0.0, 0.03)]
        lib("asap", (x, y, z), path=K, vis=[(0.0, False), (t, True), (t + dur, False)])

    def no_phone(t):
        HP.to(t - 0.005, 0.004, x=FAR, y=-FAR)

    def phone_shot(t, dur, jx, jy, jz, az, back=11.0, near=6.8, look=2.5, side=-0.35):
        """Over the phone: its screen up front, the listener's face (jx, jy, jz) behind it, above."""
        sa, ca = math.sin(math.radians(az)), math.cos(math.radians(az))
        cx, cy, cz = jx - back * sa, jy + back * ca, jz - look
        x, y = cx + near * sa + side * ca, cy - near * ca + side * sa
        HP.to(t - 0.01, 0.01, x=x, y=y, z=cz - 1.45, yaw=az, size=0.86)
        HP.layer("z", t, t + 0.35, lambda q: -1.6 * (1 - (q - t) / 0.35) ** 2, fade=0.001)
        cam(t, jx, cz, back, az, el=0.0, ty=jy, push=0.05, dur=dur, orbit=2)

    cue(0.0, "amb_house", 0.3)
    # hanging pans, teapot, lid, plate: they come alive in the party, so their paths are collected
    pans = [("a", -7.6), ("b", -5.7), ("c", -3.9), ("a", -2.1)]
    # ---------------------------------------------------------------- 1. a wipe too many
    pop = 1.3
    U.held = [["lap", -1.0, 0.0]]
    A.pose(U, -1.0, dict(DOWN, **{"rarm.swing": 100, "rarm.raise": 2, "head.nod": 8, "head.turn": -42, "torso.pitch": 5}), face="happy")
    U.layers.append(lambda a, q: {"rarm.swing": 13 * math.sin(q * 25), "rarm.raise": 9 * math.cos(q * 25), "torso.roll": 2 * math.sin(q * 25)} if q < pop - 0.25 else {})
    for i in range(5):
        cue(0.06 + 0.24 * i, "cloth_%d" % (i % 6), 0.8)
    U.face(0.85, "blank")
    U.face(pop, "shock")
    A.pose(U, pop, {"torso.pitch": -14, "head.nod": -6, "rarm.swing": 60, "rarm.raise": 40, "larm.raise": 50})
    c = cam(0.0, 0.3, 4.7, 14.0, 4.0, el=3.0, ty=0.2, push=0.12, dur=1.3, orbit=7)
    H.shake(c, 0.8, pop + 0.25, 0.006)
    tk = [(0.0, TX, TY, 0.0, 3.0, 0.0, 1.0), (0.78, TX, TY, 0.0, 3.0, 0.0, 1.0)]
    ld = [(0.0, TX, TY, 0.0, 5.1, 0.0, 1.0), (0.78, TX, TY, 0.0, 5.1, 0.0, 1.0)]
    q, i = 0.78, 0
    while q < pop:
        s = -1 if i % 2 else 1
        tk.append((q + 0.04, TX + 0.05 * s, TY, 3.0 * s, 3.0, 0.0, 1.0))
        ld.append((q + 0.04, TX + 0.09 * s, TY, 9.0 * s, 5.1 + 0.16 * (i % 2), 5.0 * s, 1.0))
        cue(q, "plate_%d" % (i % 5), 0.35)
        q += 0.08
        i += 1
    tk += [(pop, TX, TY, 0.0, 3.0, 0.0, 1.0)]
    ld += [(pop, TX, TY, 0.0, 5.1, 0.0, 1.0), (pop + 0.22, TX - 0.6, TY, 200.0, 10.0, 200.0, 1.0), (pop + 0.9, -3.2, -0.5, 420.0, 3.05, 360.0, 1.0)]
    cue(pop, "ui_pop_1", 1.0)
    cue(pop, "whoosh_2", 0.9)
    cue(pop + 0.95, "metal_1", 0.4)
    pof(pop, TX, TY, 6.2, 1.15, 0.7)
    # ---------------------------------------------------------------- 2. "gue kabulin tiga permintaan!" and the ceiling
    t = frame(pop + 0.28)
    mark["big"] = t
    a = t + 0.42
    H.put(U, t, x=3.5, y=1.0, yaw=24.0)
    U.held[0][2] = t
    A.pose(U, t - 0.02, dict(DOWN, **{"head.nod": -20, "head.turn": 24, "torso.pitch": -8, "larm.raise": 22, "rarm.raise": 22}), face="shock")
    c = cam(t, 0.4, 6.9, 23.0, 2.0, el=-6.0, push=0.1, dur=2.4, orbit=5)
    pof(t, TX, TY, 7.0, 1.7, 0.8)
    grow(t + 0.02, 0.02, 0.9, 0.34, 0.12)
    cue(t + 0.02, "whoosh_0", 1.0)
    cue(t + 0.1, "band:gong", 0.5)
    J.to(t + 0.05, 0.3, oL=60, oR=60, eL=95, eR=95, brow=6, pz=-6, lean=-6)
    J.to(a + H.sub("j1", 1) - 0.12, 0.2, oL=138, oR=138, eL=12, eR=12, lean=-4, nod=6, px=-6)
    b = a + H.sub("j1", 1) + 0.55
    J.to(b - 0.16, 0.16, size=1.06)
    J.to(b, 0.08, size=0.86, nod=-22, lid=0.75, oL=95, oR=95, tilt=10)
    J.to(b + 0.5, 0.2, lid=0.0, nod=-4, tilt=0)
    cue(b, "metal_heavy_1", 0.7)
    cue(b, "band:gong", 0.35)
    H.shake(c, b, b + 0.35, 0.02)
    S.effect(b, "dust", pos=(TX, TY, 14.0), n=8, size=0.9, spread=3.0, dur=0.7)
    say(J, "j1", a, power=1.0)
    # ---------------------------------------------------------------- 3. "bentar, bang. gue nanya AI dulu."
    t = frame(a + H.dur("j1") + 0.12)
    mark["quiet"] = t
    H.put(U, t, x=2.5, y=3.2, yaw=22.0)
    U.held.append(["hp", t, 1e3])
    hold = {"rarm.swing": 82, "rarm.raise": -12, "larm.swing": 72, "larm.raise": -22, "head.nod": 20, "head.turn": -8}
    A.pose(U, t - 0.02, dict(DOWN, **hold), face="blank")
    U.layers.append(lambda a, q, t=t: {"larm.swing": 6 * abs(math.sin(q * 17))} if t + 0.4 < q < t + 2.4 else {})
    for i in range(7):
        cue(t + 0.45 + 0.17 * i, "ui_toggle_%d" % (i % 4), 0.35)
    jump(t, size=0.8, x=TX - 0.7, tilt=0, nod=0, lean=0)
    for i in range(3):                                                          # posing for nobody
        z = t + 0.1 + 0.6 * i
        J.to(z, 0.14, **(dict(oL=130, eL=100, aL=0, oR=35, eR=110, roll=-9, turn=-14) if i % 2 == 0 else dict(oR=130, eR=100, oL=35, eL=110, roll=9, turn=14)))
        cue(z, "whoosh_%d" % (i % 3), 0.3)
    cam(t, 0.6, 5.7, 19.0, -6.0, el=0.0, ty=1.6, push=0.12, dur=2.4, orbit=-4)
    e = say(U, "u1", t + 0.12, "blank", "talk")
    J.to(e - 0.55, 0.25, oL=20, oR=20, eL=25, eR=25, roll=0, turn=-20, brow=0, px=-14, pz=-10)
    # ---------------------------------------------------------------- 4. "AI? jin dari mana tuh?"
    t = frame(e)
    jump(t, size=0.8, turn=0, px=0, pz=0, lean=8)
    J.to(t - 0.01, 0.1, brow=16, brow1=0, lid=0.2)
    J.to(t + 0.42, 0.12, brow=10, brow1=-34, lid=0.0, tilt=-10, pup=0.8)
    cue(t + 0.42, "ui_question_1", 0.4)
    fz = 4.4 + 0.8 * 7.4
    cam(t, TX - 0.7, fz - 0.25, 9.0, 8.0, el=0.0, ty=TY, push=0.14, dur=2.0, orbit=4)
    J.to(t + H.sub("j2", 1) + 0.6, 0.2, eL=100, aL=35, oL=0)
    t = say(J, "j2", t + 0.05, power=0.85)
    # ---------------------------------------------------------------- 5. the phone says hello
    t = frame(t + 0.02)
    mark["phone"] = t
    H.put(U, t, x=FAR, y=-FAR)
    jump(t, size=0.7, x=TX, z=3.4, yaw=-40)
    J.snap(t, brow1=0, brow=-6, pup=1.0, tilt=0, lean=16, nod=-14, pz=-16, px=0, aL=20, oL=20, eL=50, aR=20, oR=20, eR=50, lid=0.0)
    phone_shot(t, 2.4, TX + 1.2, TY + 1.0, 3.4 + 0.7 * 7.1, -40)
    J.to(t + 0.9, 0.2, tilt=14)
    J.to(t + 1.6, 0.2, tilt=-12, px=8)
    cue(t + 0.02, "ui_confirm_1", 0.55)
    HP.layer("roll", t, t + 2.4, lambda q: 5 * math.sin(q * 7))
    HP.to(t + 1.2, 0.05, blink=1)
    HP.to(t + 1.27, 0.06, blink=0)
    t = say(HP, "h1", t + 0.15)
    # ---------------------------------------------------------------- 6. "enaknya minta apa, ya?"
    t = frame(t)
    no_phone(t)
    H.put(U, t, x=1.6, y=4.6, yaw=8.0)
    A.pose(U, t - 0.02, dict(DOWN, **dict(hold, **{"head.nod": 12, "head.turn": 0})), face="neutral")
    jump(t, x=-1.35, y=1.9, z=0.9, size=0.62, yaw=-18, turn=0)
    J.to(t - 0.01, 0.1, lean=26, nod=-18, pz=-14, px=10, tilt=8, aL=0, aR=0, eL=20, eR=20, brow=4)
    J.to(t + 1.0, 0.25, x=-0.9, tilt=16)
    cam(t, 0.85, 4.6, 14.0, 4.0, el=1.0, ty=3.6, push=0.12, dur=2.0, orbit=3)
    A.pose(U, t + 0.75, {"head.tilt": 12, "head.nod": -8})
    t = say(U, "u2", t + 0.04, "neutral", "talk")
    # ---------------------------------------------------------------- 7. "minta nasi goreng, kak!"
    t = frame(t)
    H.put(U, t, x=FAR, y=-FAR)
    jump(t, size=0.7, x=TX, y=TY, z=3.4, yaw=-40)
    J.to(t - 0.01, 0.1, lean=16, nod=-14, pz=-16, px=0, tilt=0, brow=0)
    phone_shot(t, 1.9, TX + 1.2, TY + 1.0, 3.4 + 0.7 * 7.1, -40)
    HP.layer("roll", t, t + 1.5, lambda q: 7 * math.sin(q * 9))
    e = say(HP, "h2", t + 0.1)
    J.to(e - 0.5, 0.1, jaw=1.1, pup=0.6, lid=0.0, brow=-14, nod=-4)
    cue(e - 0.5, "ui_drop_2", 0.45)
    # ---------------------------------------------------------------- 8. "gue bisa ngasih istana!"
    t = frame(e + 0.12)
    mark["palace"] = t
    no_phone(t)
    H.put(U, t, x=3.6, y=2.0, yaw=16.0)
    A.pose(U, t - 0.02, dict(DOWN, **{"rarm.swing": 60, "head.nod": -20, "head.turn": 20}), face="blank")
    jump(t, size=0.7, x=TX - 1.2, y=TY, z=4.4, yaw=0, jaw=0)
    J.to(t, 0.1, brow=18, pup=0.9, lean=6, nod=0, pz=0, oL=50, oR=50, eL=90, eR=90, aL=0, aR=0)
    grow(t + 0.1, 0.7, 0.93, 0.4, 0.2)
    cue(t + 0.1, "whoosh_0", 0.8)
    a = t + 0.08
    p = a + H.sub("j3", 2) - 0.1
    c = cam(t, 0.35, 7.0, 24.0, -3.0, el=-6.0, push=0.08, dur=2.8, orbit=5)
    J.to(p - 0.15, 0.15, aR=15, oR=112, eR=15, turn=-22, px=-8, oL=100, eL=30, lean=-4)
    ix, iy, iz = 3.3, -3.4, 7.0
    e = say(J, "j3", a, power=1.05)
    S.effect(p, "dust", pos=(ix, iy, iz + 2), n=8, size=1.1, spread=4.0, dur=0.6)
    cue(p, "twinkle", 1.0)
    cue(p, "band:terompet", 0.35)
    H.shake(c, p, p + 0.3, 0.01)
    # ---------------------------------------------------------------- 9. "listriknya mahal, bang."
    t = frame(e + 0.08)
    H.put(U, t, x=2.6, y=4.0, yaw=0.0)
    A.pose(U, t - 0.02, dict(DOWN, **{"rarm.swing": 55}), face="blank")
    cam(t, 2.4, 5.9, 16.5, 2.0, el=-5.0, ty=2.0, push=0.05, dur=2.4, orbit=2)
    A.pose(U, t + 0.05, {"head.nod": -14, "head.turn": 14})
    A.pose(U, t + 0.32, {"head.nod": 0, "head.turn": 0})
    e = say(U, "u3", t + 0.36, "blank", "talk")
    van = frame(e + 0.12)
    mark["buzzer"] = van
    cue(van, "viral:buzzer", 0.9)
    K = [(0.0, ix, iy, 0.0, iz, 0.0, 0.02), (p, ix, iy, 0.0, iz, 0.0, 0.05), (p + 0.2, ix, iy, 0.0, iz, 0.0, 1.12), (p + 0.32, ix, iy, 0.0, iz, 0.0, 0.94), (p + 0.42, ix, iy, 0.0, iz, 0.0, 1.0),
         (van, ix, iy, 0.0, iz, 0.0, 1.0), (van + 0.12, ix, iy, 0.0, iz + 0.4, 0.0, 1.08), (van + 0.3, ix, iy, 0.0, iz + 1.0, 0.0, 0.03)]
    lib("istana", (ix, iy, iz), path=K, vis=[(0.0, False), (p, True), (van + 0.3, False)])
    pof(van + 0.16, ix, iy, iz + 2.6, 2.2, 0.75)
    # ---------------------------------------------------------------- 10. "nih... pakai telor."
    t = frame(van + 0.85)
    mark["egg"] = t
    H.put(U, t, x=2.7, y=1.4, yaw=40.0)
    A.pose(U, t - 0.02, dict(DOWN, **{"head.nod": 6}), face="neutral")
    U.held[1][2] = t
    jump(t, size=0.93, x=TX - 0.7, z=4.2, turn=0)
    grow(t + 0.02, 0.93, 0.56, 0.45, 0.1)
    cue(t + 0.02, "ui_drop_1", 0.6)
    J.to(t, 0.15, brow=-16, lid=0.4, oL=10, oR=14, eL=15, eR=20, lean=14, nod=-12, pz=-18, px=6, turn=-10, aR=0)
    a = t + 0.3
    sn = a + H.sub("j4", 0) + 0.38
    J.to(sn - 0.2, 0.1, aR=70, eR=45, fing=1)
    J.to(sn, 0.06, aR=55, eR=70)
    J.to(sn + 0.5, 0.2, aR=0, eR=15, fing=0)
    cue(sn, "wood_knock_2", 1.0)
    cue(sn + 0.05, "twinkle", 0.5)
    px, py = 0.55, 0.75
    pof(sn + 0.02, px, py, 3.7, 0.6, 0.45)
    cam(t, 0.2, 5.4, 18.5, 4.0, el=3.0, ty=0.6, push=0.14, dur=2.4, orbit=5)
    U.face(sn + 0.15, "joy")
    A.pose(U, sn + 0.15, {"larm.raise": 40, "rarm.raise": 40, "head.nod": 14})
    e = say(J, "j4", a, power=0.6)
    # ---------------------------------------------------------------- 11. "seribu taun di teko."
    t = frame(e + 0.08)
    mark["sad"] = t
    H.put(U, t, x=2.35, y=3.6, yaw=34.0)
    U.held.append(["sendok", t, 1e3])
    A.pose(U, t - 0.02, dict(DOWN, **{"rarm.swing": 70, "rarm.raise": -14, "head.turn": 14}), face="blank")
    jump(t, x=-1.55, y=3.4, z=0.1, size=0.56, yaw=-8)
    J.snap(t, lean=12, nod=-14, pz=-24, px=0, turn=0, brow=-22, lid=0.35, aL=25, aR=25, eL=50, eR=50, oL=4, oR=4, tilt=0)
    cam(t, 0.2, 3.6, 15.5, 0.0, el=2.0, ty=3.4, push=0.1, dur=1.8, orbit=4)
    a = t + 0.06
    end = say(J, "j5", a, power=0.6)
    x = frame(a + H.sub("j5", 1) - 0.12)
    jump(x, x=199.4, y=-1.4, z=0.55, size=0.62, yaw=0)
    J.snap(x, lean=8, nod=-8, px=0, pz=-14, turn=0)
    lib("kursi_kecil", (199.4, -1.6, 0.0))
    J.to(x + 0.55, 0.2, turn=-34, px=-14)
    J.to(x + 1.1, 0.2, turn=34, px=14)
    J.to(x + 1.55, 0.2, turn=0, px=0, pz=8, nod=8)
    cam(x, 199.8, 4.5, 14.2, 3.0, el=3.0, ty=0.0, push=0.1, dur=2.2, orbit=5)
    # ---------------------------------------------------------------- 12. "yaudah, curhat aja. nih."
    t = frame(end + 0.12)
    jump(t, x=-1.75, y=3.4, z=0.1, size=0.56, yaw=-34)
    J.to(t - 0.01, 0.05, lean=6, nod=0, pz=0, px=-6, turn=0)
    H.put(U, t, x=2.2, y=3.2, yaw=62.0)
    U.face(t, "blank")
    chew = lambda t0, t1: U.layers.append(lambda a, q: {"head.nod": 5 * math.sin(q * 26), "head.tilt": 3 * math.sin(q * 13)} if t0 <= q < t1 else {})  # noqa
    chew(t, t + 0.5)
    a = t + 0.45
    g = a + H.sub("u4", 1) + 0.6
    U.held[-1][2] = g - 0.12
    U.held.append(["hp", g - 0.1, 1e3])
    A.pose(U, t - 0.02, dict(DOWN, **{"rarm.swing": 70, "rarm.raise": -12}))
    A.pose(U, g - 0.35, {"rarm.swing": 20})
    A.pose(U, g, {"rarm.swing": 92, "rarm.raise": 0, "torso.pitch": 8})
    cue(g, "whoosh_1", 0.35)
    J.to(g + 0.1, 0.15, pz=-8, px=-12, brow=-14, lid=0.0)
    cam(t, 0.35, 3.9, 14.0, 0.0, el=2.0, ty=3.3, push=0.12, dur=2.8, orbit=5)
    e = say(U, "u4", a, "happy", "talk")
    # ---------------------------------------------------------------- 13. "aku dengerin, kak jin."
    t = frame(e)
    mark["listen"] = t
    U.held[-1][2] = t
    U.held.append(["sendok", t, 1e3])
    jump(t, x=-FAR, y=-FAR)
    H.put(U, t, x=1.6, y=1.8, yaw=35.0)
    A.pose(U, t - 0.02, dict(DOWN, **{"rarm.swing": 88, "rarm.raise": -16, "head.nod": 4}), face="happy")
    chew(t, t + 2.2)
    phone_shot(t, 1.9, 1.6, 1.8, 4.9, 35, back=11.5, look=2.2, side=-0.3)
    HP.layer("roll", t, t + 2.0, lambda q: 4 * math.sin(q * 3.4))
    HP.to(t + 0.95, 0.12, blink=0.85)
    HP.to(t + 1.5, 0.12, blink=0)
    cue(t + 0.02, "ui_confirm_0", 0.4)
    t = say(HP, "h3", t + 0.2)
    # ---------------------------------------------------------------- 14. "dia... manggil gue kakak!"
    t = frame(t + 0.05)
    no_phone(t)
    H.put(U, t, x=FAR, y=-FAR)
    jump(t, x=-1.0, y=3.6, z=0.6, size=0.8, yaw=0, hp=1)
    J.snap(t, lean=6, nod=-10, pz=-14, px=-4, turn=0, tilt=0, brow=-26, lid=0.0, pup=1.25, aR=38, eR=62, oR=-2, aL=20, eL=30, oL=8)
    lib("cahaya_hp", (-0.3, 6.0, 5.4), vis=[(0.0, False), (t, True), (t + 3.8, False)])
    a = t + 0.15
    k1 = a + H.sub("j6", 1)
    J.to(t + 0.2, 0.7, tear=0.9)
    H.tremble(J, t + 0.2, k1, 1.6, 9)
    J.to(k1 + 0.1, 0.1, fount=1, tear=1.0, nod=12, pz=4, lid=0.0, oL=70, eL=70, aL=10)
    H.tremble(J, k1 + 0.1, a + H.dur("j6"), 3, 7)
    for i in range(4):
        cue(k1 + 0.1 + 0.45 * i, "whoosh_%d" % (i % 3), 0.25)
    cam(t, -1.0, 6.1, 10.5, 5.0, el=0.0, ty=3.6, push=0.04, dur=1.2, orbit=3)
    x = frame(k1 + 0.02)
    cam(x, -1.0, 6.3, 14.2, -4.0, el=0.0, ty=3.6, push=0.12, dur=1.9, orbit=3)
    e = say(J, "j6", a, power=1.0)
    # ---------------------------------------------------------------- 15. joget; the kitchen joins in
    d0 = frame(e + 0.05)
    nb = 13
    d1 = frame(d0 + nb * BEAT)
    mark["party"], mark["party_end"] = d0, d1
    ph = lambda q: math.pi * (q - d0) / BEAT  # noqa
    sn = lambda q: math.sin(ph(q))  # noqa
    up = lambda q: abs(math.sin(ph(q)))  # noqa
    H.put(U, d0, x=2.4, y=4.6, yaw=0.0)
    U.held[-1][2] = d0
    A.pose(U, d0 - 0.02, dict(DOWN), face="joy")
    U.face(d0 + 5 * BEAT, "happy")
    U.face(d0 + 7 * BEAT, "joy")
    jump(d0, x=-1.7, y=4.0, z=0.3, size=0.78, yaw=0, hp=0, fount=0, tear=0)
    J.snap(d0, brow=-8, pup=1.15, nod=0, pz=0, px=0, lean=0, eL=10, eR=10, oL=62, oR=62, jaw=0.0, lid=0.0)
    J.layer("z", d0, d1, lambda q: 1.0 * up(q), fade=0.001)
    J.layer("roll", d0, d1, lambda q: 13 * sn(q))
    J.layer("tilt", d0, d1, lambda q: -11 * sn(q))
    J.layer("jaw", d0, d1, lambda q: 0.4 + 0.3 * math.cos(2 * ph(q)))
    J.layer("yaw", d0, d1, lambda q: 18 * sn(q))
    for ch, g in (("aL", 1), ("aR", -1)):
        J.layer(ch, d0, d1, lambda q, g=g: 34 + 42 * g * sn(q))

    def joget(_a, q):
        if not d0 - 0.001 <= q < d1 - 0.001:
            return {}
        s = -sn(q)
        return {"root.z": 1.1 * up(q), "torso.roll": 12 * s, "head.tilt": -11 * s, "root.yaw": 16 * s, "larm.swing": 75 + 55 * s, "larm.raise": 18,
                "rarm.swing": 75 - 55 * s, "rarm.raise": 18, "lleg.raise": 9 + 9 * s, "rleg.raise": 9 - 9 * s}
    U.layers.append(joget)
    HP.to(d0 - 0.01, 0.01, x=0.85, y=0.9, z=3.0, yaw=0.0, size=0.85)
    HP.to(d1 - 0.01, 0.01, x=FAR, y=-FAR)
    HP.layer("z", d0, d1, lambda q: 0.8 * up(q), fade=0.001)
    HP.layer("roll", d0, d1, lambda q: 12 * sn(q))
    HP.layer("jaw", d0, d1, lambda q: 0.35 + 0.35 * math.cos(2 * ph(q)))
    tk += [(d0, TX - 0.6, TY, 0.0, 3.0, 0.0, 1.0)]
    tk.insert(-1, (d0 - 1 / FPS, TX, TY, 0.0, 3.0, 0.0, 1.0))
    ld += [(d0 - 1 / FPS, -3.2, -0.5, 420.0, 3.05, 360.0, 1.0), (d0, TX - 0.6, TY, 360.0, 5.1, 360.0, 1.0)]
    pk = {i: [(0.0, x, -7.35, 0.0, 10.6, 0.0, 1.0), (d0, x, -7.35, 0.0, 10.6, 0.0, 1.0)] for i, (_, x) in enumerate(pans)}
    eg = {i: [(0.0, 0.0, 0.0, 0.0, 3.0, 0.0, 1.0)] for i in range(3)}
    q = d0 + 1 / FPS
    while q < d1:
        h = up(q)
        tk.append((q, TX - 0.6, TY, 14 * sn(q), 3.0 + 0.7 * h, 0.0, 1.0))
        ld.append((q, TX - 0.6, TY, 360.0 + 20 * sn(q), 5.1 + 0.7 * h + 1.1 * h * h, 360.0, 1.0))
        for i in pk:
            s = math.sin(ph(q) + (i % 2) * math.pi)
            pk[i].append((q, pans[i][1] + 0.35 * s, -7.35, 16 * s, 10.6 + 0.4 * abs(s), 0.0, 1.0))
        for i in eg:
            v = abs(math.sin(ph(q) + i * 0.8))
            eg[i].append((q, 0.0, 0.0, 200 * (q - d0), 3.0 + 1.5 * v, 0.0, 1.0))
        q += 1 / FPS
    lib("teko", (TX, TY, 3.0), path=tk)
    lib("tutup_teko", (TX, TY, 5.1), path=ld)
    for i, (n, x) in enumerate(pans):
        lib("panci_" + n, (x, -7.35, 10.6), path=pk[i])
    for i in eg:
        ex = -4.2 + 0.72 * i
        lib("telur", (ex, 1.2, 3.0), path=[(k[0], ex, 1.2, k[3], k[4], 0.0, 1.0) for k in eg[i]])
    lib("nasgor", (px, py, 3.0), scale=0.72, vis=[(0.0, False), (mark["egg"] + 0.3 + H.sub("j4", 0) + 0.4, True), (mark["sad"], False)])
    for j, (nm, x) in enumerate((("a", -6.0), ("b", 5.5), ("c", -5.0), ("d", 6.0))):    # the phone is the disco lamp
        v = [(0.0, False)]
        for i in range(nb):
            if i % 4 == j:
                v += [(d0 + i * BEAT, True), (d0 + (i + 1) * BEAT, False)]
        lib("disko_" + nm, (x, 7.0, 9.0), vis=v)
    cam(d0, 0.3, 6.0, 25.0, 0.0, el=2.0, ty=3.0, push=0.14, dur=4 * BEAT, orbit=12)
    cam(d0 + 4 * BEAT, -1.7, 5.9, 13.0, 8.0, el=-2.0, ty=4.0, push=0.08, dur=3 * BEAT, orbit=10)
    for z, away in ((frame(d0 + 7 * BEAT), True), (frame(d0 + 9 * BEAT), False)):      # two beats for the table alone
        H.put(U, z, x=FAR if away else 2.4, y=-FAR if away else 4.6)
        J.to(z - 0.005, 0.004, x=FAR if away else -1.7, y=-FAR if away else 4.0)
    cam(frame(d0 + 7 * BEAT), -1.2, 4.9, 12.8, -4.0, el=3.0, ty=0.7, push=0.08, dur=2 * BEAT, orbit=-8)
    cam(frame(d0 + 9 * BEAT), 0.3, 6.4, 26.0, 6.0, el=3.0, ty=3.0, push=0.16, dur=4 * BEAT, orbit=-22)
    for i in range(nb):
        cue(d0 + i * BEAT, "bodyfall_%d" % (i % 5), 0.35)
        cue(d0 + (i + 0.5) * BEAT, "plate_%d" % (i % 5), 0.3)
        cue(d0 + i * BEAT, "metal_%d" % (i % 5), 0.12)
    # ---------------------------------------------------------------- 16. three in the morning
    t = d1
    mark["night"] = t
    cue(t, "amb_night", 0.5)
    lx, ly = 97.6, 3.6
    kx, ky = 102.6, 1.6
    jump(t, x=lx + 0.9, y=ly - 2.6, z=0.75, size=0.62, yaw=8, pitch=-76, hp=1)
    J.snap(t, lean=-38, nod=34, turn=0, px=0, pz=-6, brow=-10, pup=1.0, lid=0.35, aR=108, eR=30, oR=2, tilt=0, aL=100, eL=40, oL=0, roll=0)
    lib("cahaya_hp", (lx + 0.6, ly + 3.4, 3.0), vis=[(0.0, False), (t, True)])
    H.put(U, t, x=kx - 0.2, y=ky + 1.8, yaw=26.0)
    A.pose(U, t - 0.02, dict(DOWN, **{"larm.swing": 40, "rarm.swing": 40, "larm.raise": -14, "rarm.raise": -14, "torso.pitch": 9, "head.nod": 4, "head.turn": 12}), face="worried")
    cam(t, 99.9, 5.4, 23.0, 0.0, el=3.0, ty=1.0, push=0.12, dur=3.2, orbit=4)
    for i in range(3):
        cue(t + 0.1 + 0.5 * i, "wood_knock_%d" % (3 + i % 2), 0.25)                # the clock
    e = say(U, "u5", t + 0.75, "worried", "talk")
    # ---------------------------------------------------------------- 17. "bentar. gue lagi curhat."
    t = frame(e + 0.05)
    cam(t, lx + 0.5, 3.3, 12.6, 6.0, el=3.0, ty=ly, push=0.1, dur=1.8, orbit=3)
    J.to(t + 0.08, 0.1, aL=165, eL=8, oL=-6, fingL=1)
    a = t + 0.18
    end = say(J, "j7", a, power=0.55)
    J.to(end + 0.3, 0.2, aL=100, eL=40, oL=0, fingL=0)
    # ---------------------------------------------------------------- 18. Ucup moves into the teapot
    t = frame(end + 0.12)
    mark["climb"] = t
    H.put(U, t, x=kx, y=ky, yaw=8.0)
    A.pose(U, t - 0.6, dict(DOWN, **{"larm.raise": 172, "rarm.raise": 172}), face="blank")
    dn = 1.35

    def sink(_a, q):
        if q < t - 0.001:
            return {}
        w = min(1.0, max(0.0, (q - t - 0.3) / dn))
        return {"root.z": 1.2 - 6.6 * w + 0.12 * math.sin(q * 9) * (1 - w)}
    U.layers.append(sink)
    s = 1.7
    lib("teko", (kx, ky, 0.0), scale=s, vis=[(0.0, False), (mark["night"], True)])
    z = t + 0.3 + dn + 0.05
    lz = 2.1 * s
    lib("tutup_teko", (kx, ky, 0.0), path=[(0.0, kx + 2.3, ky + 0.6, 0.0, 0.0, 0.0, s), (z, kx + 2.3, ky + 0.6, 0.0, 0.0, 0.0, s), (z + 0.2, kx + 1.0, ky, 60.0, lz + 1.6, 0.0, s),
                                           (z + 0.36, kx, ky, 90.0, lz, 0.0, s), (z + 0.43, kx, ky, 95.0, lz + 0.25, 0.0, s), (z + 0.5, kx, ky, 98.0, lz, 0.0, s)],
        vis=[(0.0, False), (mark["night"], True)])
    cue(t + 0.3, "creak", 0.4)
    cue(z + 0.36, "metal_2", 0.7)
    cam(t, 99.9, 4.2, 22.5, -2.0, el=4.0, ty=1.6, push=0.08, dur=2.6, orbit=3)
    return H.finish(z + 1.5, J, HP)


def music(m, k):
    import komedi_band
    m.tiptoe(0.0, 0.8, 0.16)
    m.add(k["big"] + 0.4, komedi_band.bar(130.8, 0.9), 0.5)
    m.tiptoe(k["phone"], k["palace"], 0.2)
    m.chase(k["palace"], k["palace"] + 1.3)
    m.sad(k["sad"], k["listen"])
    m.sad(k["listen"] + 0.1, k["party"] - 0.2)
    m.party(k["party"], k["party_end"], 60 / 122.0)
    m.tiptoe(k["climb"], k["stop"] - 1.4, 0.2)
    m.button(k["stop"])
