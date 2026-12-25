"""Kuntilanak Kena Macet: Ucup is stuck in the holiday jam, and a kuntilanak wants a lift, because the sky is jammed too.

Trends of the week (25 Dec 2026): the Christmas-New Year exodus, bus horns, the "motorik Sidoarjo" dance joke. The vine boom
is a borrowed clip (stories/macet/viral). First episode with the quicker pace: lines.json "pace" 1.06 and "bpm" 122.
"""
import math
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import act as A, walk as W, jump as J  # noqa
from komedi import Show, Puppet, DOWN, FPS, frame  # noqa

REST = dict(x=-2.0, y=-14.5, z=-9.0, yaw=0.0, lean=0.0, roll=0.0, nod=0.0, tilt=0.0, turn=0.0, jaw=0.0, brow=0.0, px=0.0, pz=0.0,
            pup=1.0, lid=0.0, aL=0.0, aR=0.0, oL=7.0, oR=7.0, hem=0.0, tas=0.0)
IN = 0.02
BOOM = "viral:vine-boom"


def rig(b, n):
    T, R = [i / FPS for i in range(n)], range(n)
    piv = {"ku_body": [(T[i], -b["lean"][i], b["roll"][i], 0) for i in R],
           "ku_head": [(T[i], b["nod"][i] + 0.5 * b["lean"][i], b["tilt"][i], b["turn"][i]) for i in R],
           "ku_mouth": [(T[i], 0, 0, 0, 1.0 - 0.2 * min(1.0, b["jaw"][i]), 1, 0.16 + 1.1 * max(0.0, b["jaw"][i])) for i in R],
           "ku_armL": [(T[i], b["aL"][i], b["oL"][i], 0) for i in R], "ku_armR": [(T[i], b["aR"][i], -b["oR"][i], 0) for i in R],
           "ku_hem": [(T[i], 5 * math.sin(T[i] * 3.1) + b["hem"][i] + 0.4 * b["lean"][i], -0.6 * b["roll"][i] + 4 * math.sin(T[i] * 2.3), 0) for i in R],
           "ku_hair": [(T[i], -3 + 2.5 * math.sin(T[i] * 2.7) + 0.5 * b["lean"][i], -0.5 * b["roll"][i], 0) for i in R],
           "ku_browL": [(T[i], 0, b["brow"][i], 0) for i in R], "ku_browR": [(T[i], 0, -b["brow"][i], 0) for i in R],
           "ku_tas": [(T[i], 0, 0, 0, 1.0 if b["tas"][i] > 0.5 else 0.001) for i in R]}
    for s in "LR":
        piv["ku_pup" + s] = [(T[i], b["pz"][i], 0, b["px"][i], b["pup"][i], 1.0, b["pup"][i]) for i in R]
        piv["ku_lid" + s] = [(T[i], 0, 0, 0, 1, 1, max(0.001, min(1.0, b["lid"][i]))) for i in R]
    return piv


def stiff(x):
    """A sine with flat tops: the machine-like steps of the motorik dance."""
    return math.tanh(2.6 * math.sin(x)) / 0.989


def build():
    H = Show("macet", "tol")
    S, cam, cue, say, mark, BEAT = H.S, H.cam, H.cue, H.say, H.mark, H.beat
    U = S.actor("ucup", avatar="kai", x=0.0, y=-7.6, yaw=0)
    U.worn = "ucup"
    K = Puppet("kunti", REST, rig, raw=("tas",))
    K.layer("z", 0.0, 80.0, lambda q: 0.22 * math.sin(q * 3.3))

    def lib(prop, pos, yaw=180.0, path=None, vis=None):
        S.props.append(dict(kind="lib", prop=prop, pos=pos, yaw=yaw, scale=1.0, **({"path": path} if path else {}), **({"vis": vis} if vis else {})))

    def sweat(a, t, z=5.5):
        cue(t, "ui_drop_1", 0.3)

    # ---------------------------------------------------------------- 1. on the roof of his car: six hours, one metre
    mark["in"] = 0.0
    cue(0.0, "amb_street", 0.5)
    U.face(0.0, "shock")
    A.pose(U, 0.0, {"rarm.swing": 160, "larm.swing": 160, "rarm.raise": 26, "larm.raise": 26, "torso.pitch": -8, "head.nod": -6})
    U.layers.append(lambda a, q: {"root.z": 2.6 * abs(math.sin(math.pi * (q + 0.12) / 0.5))} if q < 0.38 else {})
    cue(0.02, "whoosh_1", 0.9)
    cue(0.38, "metal_heavy_1", 0.7)
    for i, q in enumerate((0.1, 0.42, 0.9, 1.05)):
        cue(q, "band:honk", 0.32 - 0.04 * i)
    a = 0.4
    c = cam(0.0, 0.0, 7.0, 25.0, 6.0, el=-1.0, ty=-7.0, push=0.16, dur=1.4, crash=0.35)
    H.shake(c, 0.38, 0.6, 0.012)
    x1 = frame(a + H.sub("u1", 1) - 0.08)
    cam(x1, 0.0, 3.0, 46.0, 0.0, el=20.0, ty=-22.0, push=-0.32, dur=1.5, orbit=8)       # the camera flies back over the jam
    t = say(U, "u1", a, "shock", "scream") + 0.05
    A.pose(U, t - 0.25, dict(DOWN))
    # ---------------------------------------------------------------- 2. somebody giggles behind him
    t = frame(t)
    mark["spook"] = t
    H.put(U, t, x=1.7, y=2.6, yaw=8.0)
    U.layers.append(lambda a, q, t=t: {"root.z": 4.6} if q < t - 0.001 else {})          # height by layer: root.z itself is sprung and lags
    A.pose(U, t - 0.02, dict(DOWN, **{"torso.pitch": 10, "head.nod": 6}), face="worried")
    cam(t, 0.5, 5.2, 21.0, 0.0, el=3.0, ty=0.0, push=0.14, dur=2.2, orbit=5)
    K.to(t + 0.1, 1.5, z=3.4)                                                    # she rises behind the car
    K.to(t, 0.1, aL=0, aR=0, jaw=0.1, lid=0.0, nod=4)
    k1 = say(K, "k1", t + 0.1, power=0.9)
    U.face(t + 0.75, "blank")
    A.pose(U, t + 0.75, {"torso.pitch": 0, "head.nod": 0})
    U.face(t + 1.35, "shock")
    H.tremble(U, t + 1.35, k1, 2.2)
    A.pose(U, t + 1.75, {"head.turn": -34})
    # ---------------------------------------------------------------- 3. boom. thumb out.
    t = frame(k1 - 0.1)
    K.to(t - 0.01, 0.01, x=-3.0, y=-1.0, z=0.45, yaw=-14)
    K.to(t - 0.02, 0.02, aR=92, oR=16, lid=0.42, nod=0, tas=1)
    c = cam(t, -3.0, 4.3, 7.4, -14.0, el=0.0, ty=-1.0, push=0.05, dur=0.8, crash=0.9)
    cue(t, BOOM, 1.2)
    H.shake(c, t, t + 0.25, 0.012)
    t = frame(t + 0.72)
    H.put(U, t, x=3.5, y=1.6, yaw=48.0)
    A.pose(U, t, {"larm.swing": 74, "larm.raise": 38, "rarm.swing": 74, "rarm.raise": 38, "torso.pitch": -9, "head.nod": -4, "head.turn": 0}, face="shock")
    J.hop(U, t + 0.02, height=1.2, scene=S, arms=0.0)
    H.tremble(U, t, t + H.dur("u2"), 3.0)
    c = cam(t, 3.4, 4.5, 9.2, 32.0, el=-2.0, ty=1.6, push=0.14, dur=1.5, crash=0.35)
    H.shake(c, t, t + 0.5, 0.008)
    t = say(U, "u2", t + 0.03, "shock", "scream") - 0.05
    # ---------------------------------------------------------------- 4. "nebeng, dong"
    mark["talk"] = t
    K.to(t - 0.02, 0.02, x=-3.3, y=1.6, yaw=-50)
    cam(t, 0.1, 4.6, 25.0, -4.0, el=3.0, ty=0.0, push=0.1, dur=1.0, orbit=6)
    a = t + 0.08
    K.to(a + 0.1, 0.04, lid=1.0)
    K.to(a + 0.18, 0.05, lid=0.42)
    x = frame(a + H.sub("k2", 1) - 0.12)
    cam(x, -3.1, 4.0, 9.6, -30.0, el=0.0, ty=1.6, push=0.1, dur=1.2, orbit=3)
    K.to(x + 0.05, 0.1, tilt=9, brow=-8)
    A.pose(U, a + 0.3, dict(DOWN))
    t = say(K, "k2", a, power=0.75) + 0.04
    # ---------------------------------------------------------------- 5. "lu kan bisa terbang?"
    U.face(t - 0.05, "sus")
    A.pose(U, t, dict(DOWN, **{"torso.pitch": 6, "larm.raise": 16}))
    cam(t, 3.5, 4.5, 10.2, 34.0, el=0.0, ty=1.6, push=0.12, dur=1.5)
    A.pose(U, t + 0.75, {"rarm.swing": 165, "rarm.raise": 12, "head.nod": -8, "torso.pitch": 0})
    t = say(U, "u3", t + 0.04, "sus", "talk") + 0.08
    # ---------------------------------------------------------------- 6. "di atas juga macet"
    K.to(t - 0.05, 0.12, aR=168, oR=8, tilt=0, brow=0)
    cam(t, -3.1, 4.3, 9.0, -30.0, el=-3.0, ty=1.6, push=0.1, dur=1.1, orbit=3)
    a = t + 0.04
    sky0 = frame(a + H.sub("k3", 1) - 0.1)
    e = say(K, "k3", a, power=0.65)
    sky1 = frame(max(e, sky0 + 1.75))
    SX, SY, SZ = 0.0, -60.0, 74.0
    cam(sky0, SX - 5.0, SZ + 2.0, 27.0, 56.0, el=-5.0, ty=SY, push=0.14, dur=1.8, orbit=8)
    cue(sky0, "whoosh_2", 0.6)
    for i, dq in enumerate((0.75, 0.95, 1.4)):
        cue(sky0 + dq, "band:honk", 0.4 - 0.06 * i)
    # ---------------------------------------------------------------- 7. "setan juga liburan?" "cuti bersama."
    t = sky1
    U.face(t - 0.05, "blank")
    A.pose(U, t - 0.1, dict(DOWN, **{"head.nod": -16, "torso.pitch": -6}))
    cam(t, 3.5, 4.7, 9.4, 32.0, el=3.0, ty=1.6, push=0.12, dur=2.0)
    A.pose(U, t + 1.0, {"head.nod": 0, "torso.pitch": 4, "larm.raise": 26, "rarm.raise": 26, "rarm.swing": 24, "larm.swing": 24})
    t = say(U, "u4", t + 0.02, "blank", "shock") + 0.02
    K.to(t - 0.05, 0.12, aR=0, oR=8, aL=62, oL=-26, lid=0.45, nod=-2)
    cam(t, -3.1, 4.0, 8.6, -34.0, el=0.0, ty=1.6, push=0.08, dur=1.7, orbit=2)
    t = say(K, "k4", t + 0.12, power=0.6)
    cue(t + 0.02, BOOM, 1.1)
    K.to(t + 0.2, 0.05, lid=1.0)
    K.to(t + 0.3, 0.06, lid=0.45)
    # ---------------------------------------------------------------- 8. the bus behind them has horns
    t = frame(t + 0.6)
    h0 = t
    mark["horn"] = h0
    cue(h0, "band:telolet", 0.85)
    bus_on = [(0.0, False), (h0, True), (h0 + 2 * BEAT, False)]
    bus = [(i / FPS, -11.0, 34.0, 180.0, 0.35 * abs(math.sin(math.pi * (i / FPS - h0) / BEAT)) if h0 <= i / FPS < h0 + 3 * BEAT else 0.0)
           for i in range(int((h0 + 3 * BEAT) * FPS))]
    lib("bus_basuri", (-11.0, 34.0, 0.0), path=bus, vis=bus_on)
    lib("macet_belakang", (0.0, 40.0, 0.0), vis=bus_on)
    c = cam(h0, -10.6, 7.0, 30.0, 170.0, el=-2.0, ty=20.0, push=0.14, dur=1.0, orbit=6, crash=0.3)
    H.shake(c, h0, h0 + 0.9, 0.006)
    t = frame(h0 + 2 * BEAT)                                                    # her shoulders have heard it
    ph = lambda q: math.pi * (q - h0) / BEAT  # noqa
    K.to(t - 0.02, 0.05, aL=0, aR=0, oL=8, oR=8, lid=0.0, pup=0.7, brow=-20, nod=0, tas=0)
    K.layer("roll", t, t + 2 * BEAT, lambda q: 9 * stiff(2 * ph(q)))
    K.layer("aL", t, t + 2 * BEAT, lambda q: 26 + 26 * stiff(2 * ph(q)))
    K.layer("px", t, t + 2 * BEAT, lambda q: 16 * stiff(ph(q)))
    cam(t, -3.2, 3.9, 9.4, -28.0, el=0.0, ty=1.6, push=0.1, dur=2.8, orbit=4)
    p0 = frame(h0 + 4 * BEAT)
    e = say(K, "k5", t + 0.35, power=1.15)

    # the dance itself, from here to the end of the party
    def moves(q, m=1.0):
        s, d = stiff(ph(q)), stiff(2 * ph(q))
        return s, d, m
    dance0 = p0 - 0.05
    # ---------------------------------------------------------------- 9. "motorik Sidoarjo!"
    t = frame(e + 0.05)
    U.face(t - 0.05, "joy")
    A.pose(U, t - 0.02, dict(DOWN, **{"rarm.swing": 88, "rarm.raise": -4, "larm.swing": 20, "larm.raise": 30}))
    cam(t, 3.5, 4.5, 10.0, 32.0, el=-1.0, ty=1.6, push=0.12, dur=2.6)
    J.hop(U, t + 0.1, height=0.8, scene=S, arms=0.0)
    A.pose(U, t + 0.5, {"rarm.swing": 88, "rarm.raise": -4, "larm.swing": 20, "larm.raise": 30})
    x = t + H.sub("u5", 1)
    A.pose(U, x + 0.55, {"rarm.swing": 70, "rarm.raise": 14, "larm.swing": 70, "larm.raise": 14})
    e = say(U, "u5", t, "happy", "joy")
    # ---------------------------------------------------------------- 10. joget
    d0 = frame(e - 0.05)
    nb = 14
    d1 = frame(d0 + nb * BEAT)
    mark["party"], mark["party_end"] = d0, d1
    ph2 = lambda q: math.pi * (q - d0) / BEAT  # noqa
    H.put(U, d0, x=2.9, y=2.4, yaw=10.0)
    A.pose(U, d0 + 0.02, dict(DOWN), face="joy")
    for i in range(1, nb):                                                       # the grin comes back after every blink
        U.face(d0 + i * BEAT, "joy" if i % 4 else "happy")
    K.to(d0 - 0.01, 0.01, x=-2.9, y=2.4, yaw=-10, z=0.45)
    K.to(d0, 0.2, brow=-6, pup=1.1, jaw=0.25, px=0)
    go = lambda q: ph2(q) if q >= d0 else ph(q)  # noqa
    freeze = d1 + 1.0                                                            # they keep going a moment too long
    for ch, f in (("roll", lambda q: 7 * stiff(go(q))), ("x", lambda q: 0.45 * stiff(go(q))), ("turn", lambda q: 12 * stiff(go(q))),
                  ("aL", lambda q: 74 + 36 * stiff(2 * go(q))), ("aR", lambda q: 74 - 36 * stiff(2 * go(q))), ("z", lambda q: 0.3 * abs(math.sin(go(q)))),
                  ("nod", lambda q: 7 * math.cos(2 * go(q))), ("yaw", lambda q: 9 * stiff(go(q)))):
        K.layer(ch, t, freeze, f, fade=0.1)

    def motorik(_a, q):
        if not d0 <= q < freeze:
            return {}
        s, d = stiff(ph2(q)), stiff(2 * ph2(q))
        return {"root.x": 0.45 * s, "root.z": 0.22 * abs(math.sin(ph2(q))), "root.yaw": 9 * s, "torso.roll": 7 * s, "torso.twist": 9 * s, "head.nod": 7 * math.cos(2 * ph2(q)),
                "larm.swing": 74 + 36 * d, "rarm.swing": 74 - 36 * d, "larm.raise": 8, "rarm.raise": 8, "lleg.raise": 6 + 6 * s, "rleg.raise": 6 - 6 * s}
    U.layers.append(motorik)
    cam(d0, 0.0, 4.6, 27.0, 0.0, el=2.0, ty=1.5, push=0.14, dur=4 * BEAT, orbit=10)
    cam(d0 + 4 * BEAT, -2.9, 4.0, 10.5, -8.0, el=-3.0, ty=2.4, push=0.1, dur=2 * BEAT, orbit=12)
    cam(d0 + 6 * BEAT, 2.9, 4.2, 12.0, 8.0, el=-3.0, ty=2.4, push=0.1, dur=2 * BEAT, orbit=-12)
    s0, s1 = d0 + 8 * BEAT, d0 + 10 * BEAT                                       # the sky dances along
    cam(s0, SX - 6.5, SZ + 2.2, 27.0, 54.0, el=-5.0, ty=SY, push=0.1, dur=2 * BEAT, orbit=-12)
    cam(s1, 0.0, 5.0, 32.0, 6.0, el=7.0, ty=0.0, push=0.16, dur=4 * BEAT, orbit=-26)
    cue(d0 + 8 * BEAT, "band:telolet", 0.45)
    for i in range(nb):
        cue(d0 + i * BEAT, "step_concrete_%d" % (i % 5), 0.4)
    for i in range(6):
        t0, x0 = d0 + (0.5 + 2.0 * i) * BEAT, (4.6, -5.0, 0.2)[i % 3]
        lib("note", (x0, 1.0, 6.4), 0, [(t0 + k / 12, x0 + 0.5 * math.sin(k * 0.5 + i), 1.0, 14 * math.sin(k * 0.6), 6.4 + k * 0.28, 0.0, 0.7) for k in range(17)],
            [(0.0, False), (t0, True), (t0 + 1.3, False)])
    # the queue in the sky
    lib("lautan_awan", (SX, SY, SZ - 7.0), 0.0, vis=[(0.0, False), (sky0, True), (sky1, False), (s0, True), (s1, False)])
    last = int(s1 * FPS) + 2
    for i, st in enumerate(("tuyul", "pocong", "kunti", "tuyul", "pocong", "kunti", "pocong")):
        x0 = -10.0 + i * 7.4
        path, body = [], []
        for f in range(last):
            q = f / FPS
            dn = s0 - 0.1 <= q
            path.append((q, SX + x0 - 0.3 * max(0.0, min(1.0, (q - sky0 - 0.7) / 0.15)), SY, 72.0, SZ + 0.25 * math.sin(q * 2.2 + i) + (0.8 * abs(math.sin(ph2(q))) if dn else 0.0), 0.0, 1.0))
            body.append((q, 0, 12 * stiff(ph2(q)) if dn else 3 * math.sin(q * 3 + i), 0))
        piv = {{"pocong": "po_body", "tuyul": "ty_body", "kunti": "ku_body"}[st]: body}
        if st != "pocong":
            p = st[:2]
            for s, sg in (("L", 1), ("R", -1)):
                arm = [(f / FPS, 74 + 36 * sg * stiff(2 * ph2(f / FPS)) if f / FPS >= s0 - 0.1 else 10.0, 0, 0) for f in range(last)]
                piv["%s_arm%s" % ({"tu": "ty", "ku": "ku"}[p], s)] = arm
        S.props.append(dict(kind="turkey", style=st, pos=(SX + x0, SY, SZ), yaw=72.0, scale=1.0, no_hide=True, path=path, piv=piv))
        lib("awan", (SX + x0, SY, SZ), 90.0, [(p[0], p[1], SY, 90.0, p[4] * 0.3 + SZ * 0.7, 0.0, 1.0) for p in path])
    # ---------------------------------------------------------------- 11. the jam is gone
    t = d1
    mark["empty"] = t
    cue(t, "ui_scratch_2", 0.9)
    jam = [(0.0, True), (t, False)]
    lib("macet_depan", (0.0, -22.0, 0.0), vis=jam)
    for name, x, y, k in (("mobil_merah", 11.0, -5.0, 0), ("mobil_biru", -11.0, -8.0, 1)):
        lib(name, (x, y, 0.0), path=[(f / FPS, x, y, 180.0, 0.55 * abs(math.sin(ph2(f / FPS) + 0.5 * k * math.pi)) if d0 <= f / FPS < d1 else 0.0) for f in range(int(d1 * FPS) + 1)], vis=jam)
    cam(t, 0.0, 4.6, 34.0, 0.0, el=9.0, ty=-3.0, push=0.12, dur=1.3, orbit=4)
    U.face(t + 0.7, "blank")
    K.to(t + 0.9, 0.06, pup=0.75, jaw=0.0, brow=-14, px=0)
    A.pose(U, freeze - 0.05, dict(DOWN))
    a = freeze + 0.1
    K.to(freeze, 0.1, aL=0, aR=0, oL=10, oR=10, yaw=-40)
    t = frame(freeze + 0.02)
    cam(t, -2.9, 4.1, 9.0, -28.0, el=0.0, ty=2.4, push=0.1, dur=1.2, crash=0.3)
    H.put(U, t, x=3.4, y=1.8, yaw=48.0)
    K.to(a + 0.1, 0.12, aR=70, oR=62)
    x = frame(a + H.sub("k6", 1) - 0.08)
    cam(x, 0.0, 6.0, 30.0, 0.0, el=13.0, ty=-10.0, push=-0.2, dur=1.4, orbit=-6)
    t = say(K, "k6", a, power=1.1)
    # ---------------------------------------------------------------- 12. "bensin gue... abis"
    t = frame(t)
    mark["car"] = t
    H.put(U, t, x=4.6, y=-0.4, yaw=30.0)
    K.to(t - 0.01, 0.01, x=-4.8, y=0.4, yaw=-24, aR=0, oR=8)
    A.pose(U, t - 0.02, {"rarm.swing": 160, "larm.swing": 160, "rarm.raise": 20, "larm.raise": 20}, face="joy")
    cue(t + 0.12, "band:sputter", 1.1)
    cam(t, 0.0, 4.2, 32.0, 8.0, el=3.0, ty=-2.0, push=0.12, dur=1.3, orbit=4)
    die0, die1 = t + 0.12, t + 1.05
    U.face(t + 0.75, "blank")
    A.pose(U, t + 0.75, dict(DOWN))
    for i in range(3):
        S.effect(t + 0.15 + 0.31 * i, "dust", pos=(-1.8, -0.6, 0.8), n=5, size=0.6, spread=1.8, dur=0.5)
    t = frame(t + 1.2)
    cam(t, 4.6, 4.5, 8.8, 24.0, el=0.0, ty=-0.4, push=0.08, dur=2.4, orbit=2)
    U.face(t, "blank")
    e = say(U, "u6", t + 0.05, "blank", "talk")
    A.pose(U, t + H.sub("u6", 1), {"head.nod": 8, "torso.pitch": 8})
    cue(e, BOOM, 1.2)
    # ---------------------------------------------------------------- 13. "tau gitu, macet di atas aja"
    t = frame(e + 0.5)
    g0 = t
    mark["push"] = g0
    v = 0.75                                                                     # studs per second: she is not in a hurry
    a = t + 0.55
    end = a + H.dur("k7") + 1.25
    car = [(0.0, 0.0, -7.0, 180.0, 0.0, 0.0)]
    q = d0
    while q < end + 0.2:
        z = pitch = y = 0.0
        if q < d1:
            z = 0.55 * abs(math.sin(ph2(q)))
        if die0 <= q < die1:
            z, pitch = 0.16 * abs(math.sin(q * 34)), 1.4 * math.sin(q * 41)
        if q >= g0:
            y = -v * (q - g0) - 0.12 * math.sin((q - g0) * 4.2)
            pitch = 0.5 * math.sin((q - g0) * 4.2)
        car.append((q, 0.0, -7.0 + y, 180.0, z, pitch))
        q += 1 / FPS
    lib("mobil_ucup", (0.0, -7.0, 0.0), path=car)
    lib("papan_spbu", (0.0, -34.0, 4.0), 0.0, vis=[(0.0, False), (g0, True)])
    H.put(U, g0, x=0.3, y=-7.4, yaw=-6.0)
    A.pose(U, g0 - 0.02, dict(DOWN, **{"rarm.swing": 150, "rarm.raise": 22, "larm.raise": 30}), face="happy")
    U.layers.append(lambda _a, q, g0=g0: {"root.y": -v * (q - g0) - 0.12 * math.sin((q - g0) * 4.2), "rarm.raise": 20 * math.sin((q - g0) * 9), "root.z": 4.6 + 0.12 * abs(math.sin((q - g0) * 9))} if q >= g0 else {})
    K.to(g0 - 0.01, 0.01, x=0.2, y=-0.05, yaw=0, z=0.25, roll=0)
    K.to(g0 - 0.02, 0.03, lean=-17, aL=-24, aR=-24, oL=24, oR=24, lid=0.45, brow=10, nod=4, hem=16, tas=0, pup=1.0)
    K.to(g0, end - g0, y=-0.05 - v * (end - g0))
    K.layer("lean", g0, end + 0.3, lambda q: 4 * math.sin((q - g0) * 4.2))
    c = cam(g0, 0.2, 7.2, 30.0, 8.0, el=2.0, ty=-3.0, push=0.05, dur=2.0, orbit=-6)
    for i in range(int((end - g0) / 0.75)):
        cue(g0 + 0.2 + i * 0.75, "wood_knock_%d" % (i % 5), 0.22)
    x = frame(a + H.sub("k7", 1) - 0.1)
    cam(x, 0.2, 4.6, 10.6, -8.0, el=1.0, ty=-1.4, push=0.1, dur=2.4, orbit=6)
    t = say(K, "k7", a, power=0.8)
    cam(frame(t + 0.12), 0.0, 8.5, 34.0, 6.0, el=2.0, ty=-5.0, push=-0.1, dur=1.2, orbit=-4)
    K.to(t + 0.3, 0.06, lid=1.0)
    K.to(t + 0.45, 0.06, lid=0.45)
    return H.finish(t + 1.2, K)


def music(m, k):
    m.tiptoe(k["spook"] + 0.2, k["talk"] - 2.9, 0.19)
    m.tiptoe(k["talk"] + 0.1, k["horn"] - 0.7, 0.19)
    m.party(k["party"], k["party_end"], 60 / 122.0)
    m.sad(k["push"] + 0.2, k["stop"] - 1.3)
    m.button(k["stop"])
