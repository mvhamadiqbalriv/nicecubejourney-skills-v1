"""The instruments of the Ucup series: wooden bars (gambang), kendang, kecrek, gong and a reed lead, all synthesized.
A scene's music(m, k) receives a Band m and the time marks k and calls m.add / m.tiptoe / m.chase / m.sad / m.party /
m.button. P is the major pentatonic scale (do re mi sol la), two octaves.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kd_sound as K

SR = K.SR
P = [261.63, 293.66, 329.63, 392.0, 440.0, 523.25, 587.33, 659.26, 783.99, 880.0]
TIPTOE = [0, None, 2, None, 3, 2, None, 1, 0, None, 4, None, 3, None, 1, None]
RUN = [5, 7, 8, 7, 9, 8, 7, 5, 4, 5, 7, 5, 4, 3, 2, 3]
SAD = [(4, .9), (3, .45), (2, .9), (1, .45), (2, 1.3), (0, .9), (1, .45), (2, .9), (3, .45), (1, 1.6)]
JOGET = [7, 8, 9, 8, 7, 5, 7, None, 5, 7, 8, 7, 5, 4, 5, None]


def bar(f, d=0.5):
    t = K.tt(d)
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + 0.35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 26)
            + 0.12 * K.noise(d)[:len(t)] * np.exp(-t * 160))


def kendang(low=True):
    d = 0.32 if low else 0.16
    t = K.tt(d)
    f = K.glide(d, [(0, 150), (0.25, 82), (1, 66)] if low else [(0, 420), (0.2, 330), (1, 300)])
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * (11 if low else 24)) + 0.2 * K.filt(K.noise(d), 600, 3000) * np.exp(-t * 60)


def kecrek():
    return 0.6 * K.filt(K.noise(0.09), lo=5200) * np.exp(-K.tt(0.09) * 48)


def gong(d=2.6):
    t = K.tt(d)
    return sum(a * np.sin(2 * np.pi * f * t + 0.6 * np.sin(2 * np.pi * 3.1 * t)) * np.exp(-t * r)
               for f, a, r in ((98, 1, 1.5), (147, .4, 2.2), (196, .3, 2.6), (263, .15, 4))) * K.env(len(t), 0.001, 0.2)


def reed(f, d):
    t = K.tt(d)
    ff = f * (1 + 0.012 * np.sin(2 * np.pi * 5.8 * t) * np.clip(t / 0.12, 0, 1)) * (1 - 0.05 * np.exp(-t * 38))
    ph = 2 * np.pi * np.cumsum(ff) / SR
    return (np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)) * K.env(len(t), 0.02, 0.06)


def horn(f, d):
    """One brass air horn of a holiday bus."""
    t = K.tt(d)
    ph = 2 * np.pi * np.cumsum(f * (1 - 0.06 * np.exp(-t * 45))) / SR
    x = sum(np.sin(n * ph * s) / n ** 0.8 for n in range(1, 9) for s in (1.0, 1.004))
    return K.filt(np.tanh(x * 0.6), 220, 5200) * K.env(len(t), 0.012, 0.04)


TELOLET = [(5, .5), (7, .5), (9, .5), (8, .25), (9, .25), (7, .5), (8, .5), (5, 1.0)]        # our own tune: 4 beats


def telolet(beat=60 / 122.0):
    out, t = np.zeros(int(4.2 * beat * SR)), 0.0
    for n, b in TELOLET:
        x = horn(P[n], b * beat * 0.9) + 0.5 * horn(P[n] / 2, b * beat * 0.9)
        s = int(t * SR)
        out[s:s + len(x)] += x[:len(out) - s]
        t += b * beat
    return out


def sputter():
    """An engine that would like some petrol: three tired coughs."""
    out = np.zeros(int(1.0 * SR))
    for j, (t0, d) in enumerate(((0.0, 0.26), (0.32, 0.22), (0.6, 0.34))):
        t = K.tt(d)
        f = K.glide(d, [(0, 74 - 9 * j), (1, 38 - 5 * j)])
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 5) + 0.5 * K.noise(d)[:len(t)] * np.exp(-t * 12)
        s = int(t0 * SR)
        out[s:s + len(x)] += K.filt(x, 40, 1500)
    return out


def goresan():
    """Our own record scratch: a needle dragged back and forth."""
    d = 0.7
    t = K.tt(d)
    f = K.glide(d, [(0, 500), (0.25, 2600), (0.45, 700), (0.75, 3000), (1, 300)])
    x = K.filt(K.noise(d), 500, 5000)[:len(t)] * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR)) + 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR)
    return x * np.clip(1.15 - np.abs(np.sin(np.pi * t / d * 2)) * 0.3, 0, 1) * K.env(len(t), 0.01, 0.12)


def sorak():
    """A crowd cheering."""
    d = 2.6
    t = K.tt(d)
    x = K.filt(K.noise(d), 500, 2600)[:len(t)] * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * t))
    r = np.random.default_rng(3)
    for _ in range(14):
        f0, s = r.uniform(420, 900), r.uniform(0, 1.2)
        x += 0.09 * np.sin(2 * np.pi * f0 * t * (1 + 0.04 * np.sin(2 * np.pi * r.uniform(3, 6) * t))) * np.clip((t - s) * 6, 0, 1) * np.clip((s + 1.1 - t) * 3, 0, 1)
    return x * K.env(len(t), 0.12, 1.1)


def terompet():
    """Ta-ta-ta-taaa."""
    out = np.zeros(int(1.5 * SR))
    for t0, n, d in ((0, 3, 0.13), (0.15, 3, 0.13), (0.3, 5, 0.13), (0.45, 7, 0.85)):
        x = horn(P[n], d) + 0.6 * horn(P[n] * 1.25, d)
        s = int(t0 * SR)
        out[s:s + len(x)] += x[:len(out) - s]
    return out


def jangkrik():
    """Our own awkward cricket: two chirps."""
    out = np.zeros(int(1.4 * SR))
    for t0 in (0.05, 0.75):
        for j in range(4):
            t = K.tt(0.055)
            s = int((t0 + j * 0.085) * SR)
            out[s:s + len(t)] += np.sin(2 * np.pi * 4300 * t) * np.sin(np.pi * t / 0.055) ** 2
    return out


def peluit():
    """A rocket going up."""
    d = 1.3
    f = K.glide(d, [(0, 700), (0.7, 2300), (1, 2900)])
    t = K.tt(d)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.7 + 0.3 * np.sin(2 * np.pi * 28 * t)) + 0.5 * K.filt(K.noise(d), 1500, 6000)) * K.env(len(t), 0.05, 0.25)


def letusan():
    """One firework: thump and crackle."""
    d = 1.5
    t = K.tt(d)
    x = np.sin(2 * np.pi * np.cumsum(K.glide(d, [(0, 120), (0.1, 60), (1, 40)])) / SR) * np.exp(-t * 6) + 0.6 * K.filt(K.noise(d), 200, 2500) * np.exp(-t * 9)
    r = np.random.default_rng(5)
    for q in r.uniform(0.25, 1.2, 40):
        s = int(q * SR)
        c = K.filt(K.noise(0.02), 2500) * np.exp(-K.tt(0.02) * 200) * 0.7 * (1.3 - q)
        x[s:s + len(c)] += c[:len(x) - s]
    return x


def buzzer():
    """Our own wrong-answer buzzer: ehh-ehhh."""
    out = np.zeros(int(1.0 * SR))
    for t0, d in ((0.0, 0.2), (0.27, 0.6)):
        t = K.tt(d)
        x = sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (116.0, 117.4, 174.5))
        s = int(t0 * SR)
        x = K.filt(x, 90, 2600)[:len(t)] * K.env(len(t), 0.005, 0.04) * 0.5
        out[s:s + len(x)] += x[:len(out) - s]
    return out


def dundun():
    """Our own dun, dun, DUNNN."""
    out = np.zeros(int(2.0 * SR))
    for t0, f, d in ((0.05, 146.8, 0.26), (0.48, 138.6, 0.26), (0.95, 110.0, 1.0)):
        x = horn(f, d) + horn(f * 1.189, d) + 0.7 * horn(f * 1.498, d)
        s = int(t0 * SR)
        out[s:s + len(x)] += x[:len(out) - s]
        g = gong(0.9) * 0.6
        out[s:s + len(g)] += g[:len(out) - s]
    return out


def teriak():
    """A giant's very small scream."""
    d = 1.7
    t = K.tt(d)
    f = 620 + 520 * np.clip(t / 0.18, 0, 1) - 260 * np.clip((t - 1.0) / 0.7, 0, 1) + 45 * np.sin(2 * np.pi * 11 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(ph * n) / n for n in range(1, 9)) + 0.25 * K.noise(d)[:len(t)]
    return K.filt(x, 500, 5200)[:len(t)] * np.clip(t / 0.03, 0, 1) * np.clip((d - t) / 0.5, 0, 1)


def tiup():
    """A candle blown out."""
    d = 0.45
    t = K.tt(d)
    return K.filt(K.noise(d), 500, 3200)[:len(t)] * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5


def drumroll():
    """A snare roll that ends in one hit and a cymbal, 2 s after the start."""
    out, t = np.zeros(int(2.9 * SR)), 0.0
    while t < 1.9:
        d = 0.07
        x = K.filt(K.noise(d), 900, 6500) * np.exp(-K.tt(d) * 55) * (0.25 + 0.6 * t / 1.9)
        s = int(t * SR)
        out[s:s + len(x)] += x[:len(out) - s]
        t += 0.045
    for x in (K.filt(K.noise(0.8), 3500, 12000) * np.exp(-K.tt(0.8) * 6), kendang()):
        s = int(2.0 * SR)
        out[s:s + len(x)] += x[:len(out) - s]
    return out


def peleset():
    """Our own cartoon slip: a quick slide-whistle up and down and a little boing."""
    d = 0.75
    t = K.tt(d)
    f = K.glide(d, [(0, 520), (0.22, 1500), (0.7, 420), (1, 260)])
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (1 + 0.25 * np.sin(2 * np.pi * 24 * t)) + 0.2 * K.filt(K.noise(d), 1200, 6000)[:len(t)]
    return x * K.env(len(t), 0.01, 0.2)


def ding():
    """The lift arrives."""
    out = np.zeros(int(1.3 * SR))
    for t0, f in ((0.0, 1318.5), (0.16, 1046.5)):
        t = K.tt(1.1)
        s = int(t0 * SR)
        out[s:s + len(t)] += (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 6)) * np.exp(-t * 5)
    return out


def roda(d=1.6):
    """Office chair wheels at speed."""
    t = K.tt(d)
    x = K.filt(K.noise(d), 180, 1600)[:len(t)] * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 23 * t))) + 0.1 * np.sin(2 * np.pi * (2300 + 200 * np.sin(2 * np.pi * 7 * t)) * t)
    return x * K.env(len(t), 0.08, 0.3)


def _taruh(out, t, x, g=1.0):
    s = int(t * SR)
    if s < len(out):
        out[s:s + len(x)] += x[:len(out) - s] * g


def tulang():
    """Our own bone crack: a handful of dry little snaps."""
    out = np.zeros(int(0.8 * SR))
    for i, t0 in enumerate((0.0, 0.05, 0.13, 0.17, 0.3, 0.36, 0.45)):
        t = K.tt(0.07)
        x = K.filt(K.noise(0.07), 900, 7000)[:len(t)] * np.exp(-t * 90) + 0.7 * np.sin(2 * np.pi * (620 + 170 * (i % 3)) * t) * np.exp(-t * 70)
        _taruh(out, t0, x, 1.0 - 0.09 * i)
    return out


def kemerosok():
    """A whole skeleton falls into a heap: wooden bars, lower and lower, and one last roll."""
    out = np.zeros(int(1.3 * SR))
    for i in range(17):
        t0 = 0.55 * (i / 16.0) ** 0.8
        _taruh(out, t0, bar(1250 - 48 * i + 170 * (i % 3), 0.2), 0.8 - 0.02 * i)
    for i in range(4):
        _taruh(out, 0.72 + 0.13 * i, bar(560 - 30 * i, 0.16), 0.5 - 0.1 * i)
    return out


def jerit():
    """Ghosts running away: four wobbling voices."""
    out = np.zeros(int(1.25 * SR))
    for t0, f0, hz in ((0.0, 880, 9), (0.05, 620, 7), (0.1, 1180, 12), (0.16, 740, 10)):
        t = K.tt(1.0)
        f = f0 * (1 + 0.3 * np.clip(t / 0.15, 0, 1) - 0.25 * np.clip((t - 0.5) / 0.5, 0, 1)) + 38 * np.sin(2 * np.pi * hz * t)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = sum(np.sin(ph * n) / n for n in range(1, 6)) * K.env(len(t), 0.03, 0.4)
        _taruh(out, t0, K.filt(x, 400, 4800)[:len(t)], 0.5)
    return out


def sembur():
    """Water sprayed out of a big mouth."""
    d = 0.6
    t = K.tt(d)
    return K.filt(K.noise(d), 1400, 9000)[:len(t)] * np.clip(t / 0.02, 0, 1) * np.exp(-t * 6) * (0.75 + 0.25 * np.sin(2 * np.pi * 31 * t))


def jiwa():
    """A soul leaves in a hurry: a wobbling whistle that climbs away."""
    d = 0.8
    t = K.tt(d)
    f = 500 + 1700 * (t / d) ** 1.6 + 60 * np.sin(2 * np.pi * 14 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * K.env(len(t), 0.02, 0.45)


def honk():
    return horn(392.0, 0.16) + horn(494.0, 0.16)


class Band:
    def __init__(self, n):
        self.buf = np.zeros(n)

    def add(self, t, x, g=1.0):
        s = int(t * SR)
        if 0 <= s < len(self.buf):
            x = x[:len(self.buf) - s]
            self.buf[s:s + len(x)] += x * g

    def tiptoe(self, t0, t1, step=0.2, notes=TIPTOE):
        """Sneaking: sparse low bars."""
        i = 0
        while t0 + i * step < t1:
            n = notes[i % len(notes)]
            if n is not None:
                self.add(t0 + i * step, bar(P[n] / 2, 0.35), 0.42)
                self.add(t0 + i * step, kendang(False), 0.10)
            i += 1

    def chase(self, t0, t1, bpm=172, notes=RUN):
        i, st = 0, 30.0 / bpm
        while t0 + i * st < t1:
            t = t0 + i * st
            self.add(t, bar(P[notes[i % len(notes)]], 0.3), 0.42)
            if i % 2 == 0:
                self.add(t, kendang(i % 4 == 0), 0.6)
            self.add(t, kecrek(), 0.5 if i % 2 else 0.25)
            if i % 8 == 0:
                self.add(t, gong(0.6), 0.35)
            i += 1

    def sad(self, t0, t1, notes=SAD):
        """Lonely slow reed line."""
        t, i = t0, 0
        while t < t1 - 0.4:
            n, d = notes[i % len(notes)]
            d = min(d, t1 - t)
            if d > 0.15:
                self.add(t, reed(P[n], d), 0.10)
            t += d
            i += 1

    def party(self, t0, t1, beat, vol=1.0, notes=JOGET):
        """The series groove: kendang, bars and reed on the scene's beat."""
        for b in range(int(round((t1 - t0) / beat))):
            t = t0 + b * beat
            self.add(t, kendang(True), 0.9 * vol)
            self.add(t + 0.5 * beat, kendang(False), 0.55 * vol)
            self.add(t + 0.75 * beat, kendang(True), 0.65 * vol)
            for q in range(4):
                self.add(t + q * beat / 4, kecrek(), (0.6 if q == 2 else 0.28) * vol)
            if b % 4 == 0:
                self.add(t, gong(), 0.5 * vol)
            for q in range(2):
                n = notes[(b * 2 + q) % len(notes)]
                if n is not None:
                    self.add(t + q * beat / 2, reed(P[n], beat * 0.46), 0.17 * vol)
                    self.add(t + q * beat / 2, bar(P[n]), 0.30 * vol)
                self.add(t + (q + 0.5) * beat / 2, bar(P[(b % 4) + (4 if q else 2)], 0.25), 0.2 * vol)
            bt = K.tt(beat * 0.8)
            self.add(t, np.sin(2 * np.pi * (P[0] / 2 if b % 4 < 2 else P[3] / 4) * bt) * K.env(len(bt), 0.01, 0.12), 0.24 * vol)

    def koplo(self, t0, t1, beat, vol=1.0):
        """Party with the busy kendang of a dangdut stage on top."""
        self.party(t0, t1, beat, vol)
        for b in range(int(round((t1 - t0) / beat))):
            for q, low, g in ((0.25, False, 0.4), (0.5, False, 0.7), (0.625, False, 0.35), (0.75, False, 0.6), (0.875, True, 0.5)):
                self.add(t0 + (b + q) * beat, kendang(low), g * vol)

    def button(self, stop):
        """Four rising bars and a gong on the last joke; ends with the video."""
        te = stop - 1.05
        for j, n in enumerate((5, 7, 8, 9)):
            self.add(te + j * 0.11, bar(P[n]), 0.5)
        self.add(te + 0.44, gong(), 0.55)
        self.add(te + 0.44, kendang(True), 0.8)
