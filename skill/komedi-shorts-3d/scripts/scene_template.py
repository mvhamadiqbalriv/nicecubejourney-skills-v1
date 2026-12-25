"""<Title>: one sentence of story. The characters here are examples: put in your own. Voices: tools/komedi.py voice <story>."""
import math
import os
import sys

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "scenes")]
import act as A, walk as W, jump as J  # noqa
from komedi import Show, Puppet, DOWN, FPS, frame  # noqa
from tuyul import REST, rig  # noqa  (a new creature brings its own REST and rig)

STORY = "tuyul"                     # the folder in stories/


def build():
    H = Show(STORY, "kamar_kos")
    S, cam, cue, say, mark = H.S, H.cam, H.cue, H.say, H.mark
    BEAT = H.beat                       # from "bpm" in lines.json
    U = S.actor("ucup", avatar="kai", x=3.9, y=-0.4, yaw=62)
    U.worn = "ucup"
    T = Puppet("tuyul", dict(REST, x=-3.4, y=-0.4, z=0.0, yaw=-62), rig, raw=("wallet", "button", "cash", "pouch"))
    cue(0.0, "amb_night", 0.35)

    # 1. both of them, then a line each
    A.pose(U, 0.0, dict(DOWN), face="shock")
    J.hop(U, 0.1, height=1.0, scene=S)
    cam(0.0, 0.6, 5.0, 29.0, 0.0, el=3.0, ty=-1.5, push=0.12, dur=0.9)
    t = 0.9
    cam(t, 3.9, 4.4, 8.6, 38.0, el=-2.0, ty=-0.4, crash=0.4)
    H.tremble(U, t, t + H.dur("u1"))
    t = say(U, "u1", t + 0.05, "shock", "scream") + 0.05
    cam(t, -3.4, 3.1, 8.4, -38.0, el=-2.0, ty=-0.4, crash=0.4)
    T.to(t, 0.1, aL=120, aR=120, oL=45, oR=45, brow=-24)
    t = say(T, "t4", t + 0.05, power=1.2) + 0.2

    # 2. joget, exactly on the beat
    d0 = frame(t)
    d1 = d0 + 8 * BEAT
    mark["party"], mark["party_end"] = d0, d1
    H.put(U, d0, x=2.6, y=1.0, yaw=12.0)
    T.to(d0 - 0.01, 0.01, x=-2.9, y=1.0, yaw=-12)
    U.face(d0, "joy")
    sn = lambda q, d0=d0: math.sin(math.pi * (q - d0) / BEAT)  # noqa
    T.layer("z", d0, d1, lambda q: 0.7 * abs(sn(q)), fade=0.05)
    T.layer("roll", d0, d1, lambda q: 13 * sn(q))
    U.layers.append(lambda a, q: {"root.z": 0.55 * abs(sn(q)), "torso.roll": 13 * sn(q), "larm.swing": 75 + 55 * sn(q),
                                  "rarm.swing": 75 - 55 * sn(q)} if d0 <= q < d1 else {})
    cam(d0, 0.1, 4.8, 28.0, 4.0, el=4.0, push=0.12, dur=8 * BEAT, orbit=-22)
    return H.finish(d1 + 0.8, T)


def music(m, k):
    m.chase(0.2, k["party"] - 0.1)
    m.party(k["party"], k["party_end"], 60 / 122.0)      # the same bpm as in lines.json
    m.button(k["stop"])
