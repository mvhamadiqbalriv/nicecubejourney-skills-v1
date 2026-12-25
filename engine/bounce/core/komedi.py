"""Shared kit for the "Ucup" comedy shorts (spoken dialogue, one human, one Indonesian creature).

    show = Show("tuyul", set_name="kamar_kos")      reads ../../stories/tuyul/voice.json (tools/komedi.py voice)
    show.cam(...)  show.say(who, "u1", t, ...)  show.tremble(...)  show.steps(...)  show.put(...)  show.cue(...)
    P = Puppet("tuyul", REST, rig)                  a creature whose named pivots are driven by springs
A scene's build() returns show.finish(end_time, puppet, ...). tools/komedi.py reads the cues from scene.show.
"""
import json
import math
import os

import anim
import shots as C
import act as A  # noqa

FPS = 24
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STORIES = os.path.join(os.path.dirname(ROOT), "stories")
BEAT = 60 / 116.0
DOWN = {"rarm.swing": 0, "rarm.raise": 6, "rarm.twist": 0, "larm.swing": 0, "larm.raise": 6, "larm.twist": 0, "torso.pitch": 0,
        "torso.roll": 0, "torso.twist": 0, "head.nod": 0, "head.turn": 0, "head.tilt": 0}


def frame(t):
    """t moved to the next whole frame: use it for every cut where somebody changes place."""
    return math.ceil(t * FPS - 1e-6) / FPS


class Puppet:
    """Targets per channel, chased by springs, baked per frame. rest: {channel: start value}; rig(b, n) returns the
    scene's "piv" table (optional channels "size" and "pitch" scale and tip the whole creature) {pivot name: [(t, rx, ry, rz[, sx, sy, sz])]} from the baked channels b."""
    RAW = {"x", "y", "z", "yaw", "tear", "jaw", "fL", "fR", "size", "pitch"}
    QUICK = {"lid", "px", "pz", "pup", "brow"}

    def __init__(self, style, rest, rig, jaw=1.0, raw=()):
        self.style, self.rest, self.rig, self.jaw = style, rest, rig, jaw
        self.raw = self.RAW | set(raw)
        self.keys = {k: [] for k in rest}
        self.layers, self.snaps = [], {}

    def snap(self, t, **kw):
        """Already in this pose on the first frame after a cut at t (to() lets the springs swing into it)."""
        self.to(t - 0.01, 0.01, **kw)
        for k, v in kw.items():
            self.snaps.setdefault(k, []).append((t, float(v)))

    def to(self, t, dur=0.15, **kw):
        for k, v in kw.items():
            self.keys[k].append((t, t + dur, float(v)))

    def layer(self, k, t0, t1, fn, fade=0.12):
        self.layers.append((k, t0, t1, fn, fade))

    def target(self, k, t):
        v = self.rest[k]
        for (t0, t1, val) in sorted(self.keys[k]):
            if t >= t1:
                v = val
            elif t > t0:
                u = (t - t0) / (t1 - t0)
                return v + (val - v) * u * u * (3 - 2 * u)
            else:
                break
        return v

    def bake(self, dur):
        n, out = int(round(dur * FPS)) + 2, {}
        for k in self.rest:
            add = [0.0] * n
            for (kk, t0, t1, fn, fd) in self.layers:
                if kk == k:
                    for i in range(max(0, int(t0 * FPS)), min(n, int(t1 * FPS) + 2)):
                        t = i / FPS
                        if t0 <= t <= t1:
                            add[i] += fn(t) * max(0.0, min(1.0, (t - t0) / fd, (t1 - t) / fd))
            sub = 8
            tg = [self.target(k, i / (FPS * sub)) for i in range(n * sub)]
            if k in self.raw:
                vals = tg[::sub]
            else:
                per, z = (0.13, 0.8) if k in self.QUICK else (0.32, 0.45)
                w, x, v, vals, dt = 2 * math.pi / per, self.rest[k], 0.0, [], 1.0 / (FPS * sub)
                jumps = {int(math.ceil(t * FPS - 1e-6)): v1 for t, v1 in self.snaps.get(k, [])}
                for i in range(n):
                    if i in jumps:
                        x, v = jumps[i], 0.0
                    vals.append(x)
                    for j in range(sub):
                        v += (w * w * (tg[i * sub + j] - x) - 2 * z * w * v) * dt
                        x += v * dt
            out[k] = [a + b for a, b in zip(vals, add)]
        return out

    def prop(self, dur):
        b = self.bake(dur)
        n = len(b["x"])
        path = [(i / FPS, b["x"][i], b["y"][i], b["yaw"][i], b["z"][i], b["pitch"][i] if "pitch" in b else 0.0, max(0.01, b["size"][i]) if "size" in b else 1.0) for i in range(n)]
        return dict(kind="turkey", style=self.style, pos=(self.rest["x"], self.rest["y"], 0.0), yaw=0.0, scale=1.0,
                    no_hide=True, path=path, piv=self.rig(b, n))


class Show:
    def __init__(self, name, set_name, limit=90.0):
        self.name = name
        self.voice = json.load(open(os.path.join(STORIES, name, "voice.json")))
        cfg = json.load(open(os.path.join(STORIES, name, "lines.json"), encoding="utf8"))
        self.beat = 60.0 / cfg.get("bpm", 116)
        self.sfx, self.lines, self.mark, self.cuts, self.ncam = [], [], {}, [], 0
        self.S = anim.Scene(name, duration=limit, set_name=set_name)
        self.S.no_holes, self.S.show = True, self

    def cue(self, t, name, gain=1.0):
        self.sfx.append((round(t, 3), name, gain))

    def cam(self, t, tx, tz, dist, az, el=2.0, ty=0.0, fov=45.0, push=0.1, dur=2.0, orbit=None, rise=0.0, follow=None, crash=0.0):
        """One shot from t: pushes in by `push`, circles by `orbit` degrees, never sits still. crash > 0 slams in."""
        self.ncam += 1
        n = self.ncam
        self.cuts.append(t)
        orbit = (6.0 if n % 2 else -6.0) if orbit is None else orbit
        c = self.S.cut(t, tx=tx, ty=ty, tz=tz, dist=dist * (1 + crash), az=az - orbit / 2, el=el, fov=fov)
        lead = 0.2 if crash else 0.0
        if crash:
            c.move(t, lead, dist=dist)
        c.move(t + lead, dur, dist=dist * (1 - push), az=az + orbit / 2, tz=tz + rise)
        c.layer(anim.drift(t + lead + dur, dist=-0.015 * dist, az=0.2 * orbit))
        c.layer(lambda q: {"tx": 0.05 * math.sin((q - t) * 2.1 + n), "tz": 0.05 * math.sin((q - t) * 2.9 + 2 * n)})
        if follow is not None:
            c.follow(follow, lag=0.06)
        return c

    def shake(self, c, t0, t1, amp=0.01):
        C.shake(c, t0, t1, amp=amp)

    def sub(self, lid, i):
        """Start of phrase i inside line lid."""
        return json.load(open(os.path.join(STORIES, self.name, "subs.json")))[lid][i][0]

    def dur(self, lid):
        return self.voice[lid]["dur"]

    def say(self, who, lid, t, shut=None, wide=None, power=1.0, late=None):
        """Speak line lid at t: sound + mouth. Actors swap faces shut/wide, puppets move their jaw. Returns the end.
        late=(i, shut, wide): other faces from phrase i on (a line that changes its mood)."""
        v = self.voice[lid]
        env, d = v["env"], v["dur"]
        self.lines.append((round(t, 3), lid))
        at = lambda q, lag=0: env[min(len(env) - 1, max(0, int((q - t) * FPS) - lag))]  # noqa
        if isinstance(who, Puppet):
            who.layer("jaw", t, t + d + 0.05, lambda q: who.jaw * power * at(q), fade=0.03)
            who.layer("nod", t, t + d, lambda q: 2.5 * power * at(q, 1))
            return t + d
        last, hold = None, 0
        turn = t + self.sub(lid, late[0]) if late else 1e9
        for i, e in enumerate(env):
            if t + i / FPS >= turn:
                shut, wide = late[1:]
            want = wide if e > 0.38 else shut
            hold += 1
            if want != last and hold >= 2:
                who.face(t + i / FPS, want)
                last, hold = want, 0
        who.face(t + d, shut)
        who.layers.append(lambda a, q: {"head.nod": -5.0 * at(q)} if t <= q < t + d else {})
        return t + d

    def tremble(self, a, t0, t1, amp=2.5, hz=13.0):
        if isinstance(a, Puppet):
            a.layer("roll", t0, t1, lambda q: amp * math.sin(2 * math.pi * hz * q))
            return

        def lay(_a, q):
            if not t0 <= q <= t1:
                return {}
            s = amp * math.sin(2 * math.pi * hz * q)
            return {"torso.roll": s, "head.tilt": -0.8 * s, "larm.raise": s, "rarm.raise": -s}
        a.layers.append(lay)

    def steps(self, t0, t1, every=0.13, gain=0.6, kind="concrete"):
        i, t = 0, t0
        while t < t1:
            self.cue(t, "step_%s_%d" % (kind, i % 5), gain)
            t += every
            i += 1

    def put(self, a, t, **ch):
        """Actor somewhere else from frame t on (hide it behind a cut; t = frame(...)). put(U, t, x=, y=, yaw=)"""
        for k, v in ch.items():
            c = "root." + k
            a.ch[c].key(t - 0.02, a.value(c, t - 0.02), "linear")
            a.ch[c].key(t - 0.001, v, "linear")

    def finish(self, t, *puppets):
        self.S.duration = self.mark["stop"] = round(t * FPS) / FPS
        for p in puppets:
            self.S.props.append(p.prop(self.S.duration))
        return self.S
