"""One command for the Ucup comedy shorts. Run from the town-engine folder with the Python that has the packages:

    python bounce/tools/komedi.py voice   <story>     clean the voice files, write voice.json + subs.json
    python bounce/tools/komedi.py preview <story>     quick render + overview pages (stories/<story>/preview)
    python bounce/tools/komedi.py part    <story> 120-180    only these frames, for checking a fix
    python bounce/tools/komedi.py sound   <story>     sound.wav + how far the voices stand above the rest
    python bounce/tools/komedi.py final   <story>     1080x1920: with subtitles, light copy, and clean copy
    python bounce/tools/komedi.py patch   <story> 101-136    re-render only these frames of a finished final

A story is ../stories/<story>/lines.json (+ eleven/<line>.mp3) and bounce/scenes/<story>.py. In lines.json "|" splits
the subtitles; "times": {"u1": [[start, end], ...]} overrides the guessed phrase times.
"mix": 2 (episode 10 on) = clean voices, a little room, subtitles from real word times: "words": {"u1": [[start, end], ...]} holds
ElevenLabs' times per word in the raw file; without them the words are found with whisper-cli. "take": {"u1": "a"} picks eleven/takes/u1_a.mp3.
"""
import glob
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import soundfile as sf
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.dirname(HERE)
ENGINE = os.path.dirname(B)
STORIES = os.path.join(os.path.dirname(ENGINE), "stories")
FONT = os.path.join(ENGINE, "assets", "fonts", "Montserrat-900.ttf")
SR, FPS, JOBS = 48000, 24, 4
syl = lambda s: sum(max(1, len(re.findall(r"[aeiou]+", w.lower()))) for w in s.split())  # noqa


def story(name):
    d = os.path.join(STORIES, name)
    return d, json.load(open(d + "/lines.json", encoding="utf8"))


# ---------------------------------------------------------------- voices, episode 10 on
MODEL = os.environ.get("WHISPER_MODEL") or os.path.join(ENGINE, "models", "ggml-medium.bin")     # optional: word times for the subtitles
plain = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())  # noqa


def heard(srcs):
    """{file: [(word, end)]}: what whisper-cli hears in each recording, all on this computer."""
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        wavs = []
        for i, p in enumerate(srcs):
            wavs.append(tmp + "/%03d.wav" % i)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-af", "adelay=400:all=1,apad=pad_dur=0.6", "-ar", "16000", "-ac", "1", wavs[-1]], check=True)
        subprocess.run(["whisper-cli", "-m", MODEL, "-l", "id", "-dtw", "medium", "-nfa", "-ojf", "-np"] + [a for w in wavs for a in ("-f", w)],
                       check=True, capture_output=True)
        out = {}
        for p, wv in zip(srcs, wavs):
            ws = []
            for g in json.loads(open(wv + ".json", encoding="utf8", errors="replace").read())["transcription"]:
                for t in g["tokens"]:
                    if t["text"].startswith("[_"):
                        continue
                    if t["text"].startswith(" ") or not ws:
                        ws.append([t["text"].strip(), 0.0])
                    else:
                        ws[-1][0] += t["text"]
                    ws[-1][1] = t.get("t_dtw", 0) / 100 - 0.4
            out[p] = ws
    return out


def voice2(name):
    d, L = story(name)
    os.makedirs(d + "/ready", exist_ok=True)
    srcs = {}
    for lid in L["lines"]:
        got = glob.glob(d + "/eleven/takes/%s_%s.*" % (lid, L.get("take", {}).get(lid, "a"))) or glob.glob(d + "/eleven/%s.*" % lid)
        if not got:
            sys.exit("no recording for " + lid)
        srcs[lid] = got[0]
    ears = heard(list(srcs.values()))
    data, subs, words = {}, {}, {}
    for lid, text in L["lines"].items():
        cfg, speed = L["voices"][lid[0]], L.get("speed", {}).get(lid, 1.0) * L.get("pace", 1.0)
        af = ["aresample=%d" % SR]
        if cfg.get("pitch", 1.0) != 1.0:
            af += ["asetrate=%d" % (SR * cfg["pitch"]), "aresample=%d" % SR, "atempo=%.4f" % (1 / cfg["pitch"])]
        if speed != 1.0:
            af.append("atempo=%.3f" % speed)
        af += ["highpass=f=80", "equalizer=f=260:t=q:w=1:g=-1.5", "equalizer=f=3600:t=q:w=0.9:g=2", "deesser=i=0.25"]
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", srcs[lid], "-af", ",".join(af), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).astype(float)
        win = int(0.02 * SR)
        level = lambda x: np.sqrt(np.convolve(x ** 2, np.ones(win) / win, "same"))  # noqa
        rms = level(x)
        script = [plain(w) for w in text.replace("|", " ").split()]
        ear = [plain(w) for w, _ in ears[srcs[lid]] if plain(w)]
        W = [[a / speed, b / speed] for a, b in L.get("words", {}).get(lid, [])]
        if not W and len(ear) == len(script):                               # a word starts about where the one before it ends
            ends = [e / speed for (w, e) in ears[srcs[lid]] if plain(w)]
            W = [[a, b] for a, b in zip([0.0] + ends[:-1], ends)]
        if len(W) != len(script):
            print("  !! %s: heard other words (%s), so its subtitle times are guessed. Check them, or fill in \"words\"" % (lid, " ".join(ear)))
            on = np.where(rms > rms.max() * 0.04)[0] / SR
            c = np.concatenate([[0], np.cumsum([syl(w) for w in text.replace("|", " ").split()])])
            c = on[0] + (on[-1] - on[0]) * c / c[-1]
            W = [[p, q] for p, q in zip(c[:-1], c[1:])]
        if len(ear) > len(script) + 1 or any(ear.count(w) > max(1, script.count(w)) for w in script):
            print("  !! %s may contain extra words, heard: %s" % (lid, " ".join(ear)))
        loud = np.where(rms > rms.max() * 0.04)[0]
        a, b = max(0, loud[0] - int(0.03 * SR)), min(len(x), loud[-1] + int(0.1 * SR))
        a = max(a, int((W[0][0] - 0.1) * SR))                                 # no breath before the first word
        cap, quiet, keep, i = L.get("max_pause", 0.2), rms < rms.max() * 0.04, np.zeros(len(x), bool), a
        keep[a:b] = True
        parts, start = [], a
        while i < b:                                                        # long silences get shorter, with a soft join
            j = i
            while j < b and quiet[j]:
                j += 1
            if j - i > cap * SR:
                p, q = i + int(cap * SR / 2), j - int(cap * SR / 2)
                keep[p:q] = False
                parts.append((start, p))
                start = q
            i = max(j, i + 1)
        parts.append((start, b))
        f = int(0.008 * SR)
        y = []
        for p, q in parts:
            z = x[p:q].copy()
            z[:f] *= np.linspace(0, 1, f)
            z[-f:] *= np.linspace(1, 0, f)
            y.append(z)
        y = np.concatenate(y)
        new = lambda t: float(np.count_nonzero(keep[:int(max(0, t) * SR)])) / SR  # noqa
        # level: an even, open voice. Slow gain riding (2:1 above the average) instead of squashing the waves
        r = level(y)
        e = np.maximum(r, r.max() * 0.05)
        env = signal.filtfilt(*signal.butter(1, 6.0, fs=SR), 20 * np.log10(e))
        mid = 20 * np.log10(np.sqrt(np.mean(y[r > r.max() * 0.1] ** 2)))
        y = y * 10 ** (-0.5 * np.clip(env - mid, -4, 12) / 20)
        r = level(y)
        y = y / np.sqrt(np.mean(y[r > r.max() * 0.1] ** 2)) * 0.12 * L.get("gain", {}).get(lid, 1.0)
        y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",      # only the pops of p and b
                                          "alimiter=limit=0.6:attack=3:release=40:level=0:latency=1", "-f", "f32le", "-"],
                                         input=y.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).astype(float)
        r = level(y)
        sf.write(d + "/ready/%s.wav" % lid, y, SR, subtype="FLOAT")
        hop = SR // FPS
        en = [float(r[i:i + hop].mean()) for i in range(0, len(r), hop)]
        m = np.percentile(en, 92) or 1
        dur = len(y) / SR
        data[lid] = dict(dur=dur, src="eleven", env=[round(min(1.0, v / m), 3) for v in en])
        W = [[new(p), min(dur, new(q))] for p, q in W]
        subs[lid], words[lid], n = [], [], 0
        for p in text.split("|"):
            c = len(p.split())
            words[lid].append([round(w[0], 3) for w in W[n:n + c]])
            subs[lid].append([round(W[n][0], 2), round(W[n + c - 1][1], 2)])
            n += c
        print("%-3s %.2f s  heard: %-44s %s" % (lid, dur, " ".join(ear), "  ".join("%s [%.2f-%.2f]" % (p.strip(), *t) for p, t in zip(text.split("|"), subs[lid]))))
    for n, v in (("voice", data), ("subs", subs), ("words", words)):
        json.dump(v, open(d + "/%s.json" % n, "w"))


def room(x, wet):
    """A small furnished room around a dry voice: early echoes and a short soft tail, a little different left and right."""
    r, n = np.random.default_rng(10), int(0.32 * SR)
    t, out = np.arange(n) / SR, []
    for ch in range(2):
        h = r.normal(0, 1, n) * np.exp(-t * 21) * np.clip(t / 0.012, 0, 1)
        for dl in (0.009, 0.014, 0.021, 0.029):
            h[int((dl + 0.0013 * ch) * SR)] += 9 * np.exp(-dl * 30)
        h = signal.sosfilt(signal.butter(2, [220, 5200], "bandpass", fs=SR, output="sos"), h)
        out.append(x + wet * signal.fftconvolve(x, h / np.sqrt((h ** 2).sum()))[:len(x)])
    return np.stack(out, axis=1)


def master(y, path, lufs=-13.0, peak=-1.0):
    """To an even loudness with a real limiter (no clipping): two passes of ffmpeg."""
    tmp = path + ".raw.wav"
    sf.write(tmp, y / (np.abs(y).max() or 1) * 0.5, SR, subtype="FLOAT")

    def measure(p):
        t = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
        j = json.JSONDecoder().raw_decode(t[t.rindex("{"):])[0]
        return float(j["input_i"]), float(j["input_tp"])
    gain = lufs - measure(tmp)[0]
    for _ in range(2):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af", "volume=%.2fdB,aresample=192000,alimiter=limit=%.4f:attack=4:release=60:level=0,aresample=%d"
                        % (gain, 10 ** (peak / 20), SR), "-c:a", "pcm_s24le", path], check=True)
        got = measure(path)
        gain += lufs - got[0]
    os.remove(tmp)
    print("  loudness %.1f LUFS, true peak %.1f dB" % got)


# ---------------------------------------------------------------- voices
def voice(name):
    d, L = story(name)
    real = lambda lid: glob.glob(d + "/eleven/takes/%s_%s.*" % (lid, L.get("take", {}).get(lid, "a"))) or sorted(glob.glob(d + "/eleven/%s.*" % lid))  # noqa
    if L.get("mix") == 2:
        ears = shutil.which("whisper-cli") and os.path.exists(MODEL)
        if ears and all(real(i) for i in L["lines"]):
            return voice2(name)
        print("simple voice mode: %s" % ("some lines have no recording yet" if ears else "whisper-cli or its model is missing, subtitle times are guessed from the pauses"))
    if os.path.exists(d + "/words.json"):
        os.remove(d + "/words.json")
    os.makedirs(d + "/ready", exist_ok=True)
    data, subs = {}, {}
    for lid, text in L["lines"].items():
        cfg = L["voices"][lid[0]]
        got = real(lid)
        if got:
            src, pitch = got[0], cfg.get("pitch", 1.0)
        else:                                             # placeholder until the real line exists (macOS voice)
            src, pitch = d + "/ready/%s.aiff" % lid, cfg.get("pitch", 1.0)
            if shutil.which("say"):
                subprocess.run(["say", "-v", "Damayanti", "-r", "210", "-o", src, text.replace("|", "")], check=True)
            else:                                         # Windows, Linux: Microsoft's free online voice
                src = src[:-5] + ".mp3"
                subprocess.run([sys.executable, "-m", "edge_tts", "--voice", "id-ID-ArdiNeural", "--text", text.replace("|", ""), "--write-media", src], check=True)
        af = "aresample=%d" % SR
        if pitch != 1.0:
            af += ",asetrate=%d,aresample=%d,atempo=%.4f" % (SR * pitch, SR, 1 / pitch)
        speed = L.get("speed", {}).get(lid, 1.0) * L.get("pace", 1.0)     # "pace" quickens the whole episode
        if speed != 1.0:
            af += ",atempo=%.3f" % speed
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-af", af, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, np.float32).astype(float)
        win = int(0.02 * SR)
        level = lambda x: np.sqrt(np.convolve(x ** 2, np.ones(win) / win, "same"))  # noqa
        rms = level(x)
        loud = np.where(rms > rms.max() * 0.03)[0]
        a, b = max(0, loud[0] - int(0.03 * SR)), min(len(x), loud[-1] + int(0.08 * SR))
        x, rms = x[a:b], rms[a:b]
        cap = L.get("max_pause", 0.45)                    # shorten long silences inside a line
        quiet, keep, i = rms < rms.max() * 0.03, np.ones(len(x), bool), 0
        while i < len(x):
            j = i
            while j < len(x) and quiet[j]:
                j += 1
            if j - i > cap * SR:
                keep[i + int(cap * SR / 2):j - int(cap * SR / 2)] = False
            i = max(j, i + 1)
        x, rms = x[keep], rms[keep]
        if cfg.get("big"):                                # a big hollow body: low shelf and a short room
            x = x + 0.7 * signal.sosfilt(signal.butter(2, 240, "lowpass", fs=SR, output="sos"), x)
            for dl, g in ((0.021, 0.22), (0.037, 0.14)):
                n = int(dl * SR)
                y = np.zeros_like(x)
                y[n:] = x[:-n]
                x = x + g * y
        x = np.tanh(x / (np.sqrt(np.mean(x[rms > rms.max() * 0.1] ** 2)) + 1e-9) * 0.17 * 1.1)
        f = int(0.012 * SR)
        x[:f] *= np.linspace(0, 1, f)
        x[-f:] *= np.linspace(1, 0, f)
        sf.write(d + "/ready/%s.wav" % lid, x, SR)
        hop = SR // FPS
        env = [float(rms[i:i + hop].mean()) for i in range(0, len(rms), hop)]
        m = np.percentile(env, 92) or 1
        data[lid] = dict(dur=len(x) / SR, src="eleven" if got else "PLACEHOLDER", env=[round(min(1.0, e / m), 3) for e in env])
        phr = [p.strip() for p in text.split("|")]
        subs[lid] = L.get("times", {}).get(lid) or phrase_times(phr, rms)
        print("%-3s %-11s %.2f s  %s" % (lid, data[lid]["src"], data[lid]["dur"], "  ".join("%s [%.2f-%.2f]" % (p, *t) for p, t in zip(phr, subs[lid]))))
    json.dump(data, open(d + "/voice.json", "w"))
    json.dump(subs, open(d + "/subs.json", "w"))


def phrase_times(phr, rms):
    """Split a line's loudness curve into its phrases: cuts want to sit in real pauses, lengths follow the syllables."""
    h = SR // 50
    e = np.array([rms[i:i + h].mean() for i in range(0, len(rms), h)])
    e = e / e.max()
    on = e > 0.1                                          # breaths count as pauses
    n, run, i = len(e), np.zeros(len(e)), 0
    while i < n:                                          # length of the pause each quiet moment belongs to
        j = i
        while j < n and not on[j]:
            j += 1
        run[i:j] = j - i
        i = max(j, i + 1)
    cum = np.concatenate([[0], np.cumsum(on)])
    tot, share = cum[-1], [syl(p) for p in phr]
    share = [s / sum(share) for s in share]
    cost = lambda a, b, k: 60 * ((cum[b] - cum[a]) / tot - share[k]) ** 2  # noqa
    cut = lambda f, k: e[f] * 1.5 - min(run[f], 14) / 14 * (1.6 if phr[k][-1] in ".,!?" else 0.9)  # noqa
    best = {0: (0.0, [0])}
    for k in range(len(phr)):
        new = {}
        for a, (c, path) in best.items():
            for b in ([n] if k == len(phr) - 1 else range(a + 4, n - 3)):
                v = c + cost(a, b, k) + (0 if b == n else cut(b, k))
                if b not in new or v < new[b][0]:
                    new[b] = (v, path + [b])
        best = new
    path, out = best[n][1], []
    for a, b in zip(path, path[1:]):
        live = [q for q in range(a, b) if on[q]] or [a, b - 1]
        out.append([round(live[0] / 50, 2), round((live[-1] + 1) / 50, 2)])
    return out


# ---------------------------------------------------------------- picture
def frames(name, out, res, quality, span=None, jobs=JOBS):
    py, scene = sys.executable, "bounce/scenes/%s.py" % name
    os.makedirs(out + "/frames", exist_ok=True)
    for f in glob.glob(out + "/frames/*.png"):
        os.remove(f)
    if span:
        a, b = map(int, span.split("-"))
    else:
        r = subprocess.run([py, "bounce/run.py", scene, "--fps", str(FPS), "--curves", "--out", out], cwd=ENGINE, capture_output=True, text=True)
        if r.returncode:
            sys.exit(r.stdout[-1500:] + r.stderr[-1500:])
        a, b = 1, len(json.load(open(out + "/bake.json"))["frames"])
    n = b - a + 1
    jobs = min(jobs, max(1, n // 8))

    def one(i):
        p, q = a + i * n // jobs, a + (i + 1) * n // jobs - 1
        o = out + "/part%d" % i
        r = subprocess.run([py, "bounce/run.py", scene, "--fps", str(FPS), "--sheet-only", "--no-captions", "--res", res, "--quality",
                            quality, "--frames", "%d-%d" % (p, q), "--out", o], cwd=ENGINE, capture_output=True, text=True)
        got = glob.glob(o + "/frames/*.png")
        if r.returncode or len(got) != q - p + 1:
            return "frames %d-%d: %d made\n%s" % (p, q, len(got), (r.stdout + r.stderr)[-1200:])
        for f in got:
            os.replace(f, out + "/frames/" + os.path.basename(f))
    with ThreadPoolExecutor(jobs) as ex:
        bad = [x for x in ex.map(one, range(jobs)) if x]
    if bad:
        sys.exit("\n".join(bad))
    print("rendered frames %d-%d" % (a, b))
    return sorted(glob.glob(out + "/frames/*.png"))


def overview(files, out, step):
    from PIL import Image, ImageDraw, ImageFont
    F = ImageFont.truetype(FONT, 13)
    for f in glob.glob(out + "/overview_*.jpg"):
        os.remove(f)
    pick = files[::step]
    for pg in range(0, len(pick), 24):
        S = Image.new("RGB", (8 * 240, 3 * 443))
        for i, f in enumerate(pick[pg:pg + 24]):
            im = Image.open(f).convert("RGB").resize((240, 427))
            x, y = i % 8 * 240, i // 8 * 443
            S.paste(im, (x, y + 16))
            n = int(os.path.basename(f)[:-4])
            ImageDraw.Draw(S).text((x + 4, y), "%.2f s  #%d" % ((n - 1) / FPS, n), font=F, fill="#ffe066")
        S.save(out + "/overview_%02d.jpg" % (pg // 24 + 1), quality=88)
    print("overview pages:", len(range(0, len(pick), 24)), "in", out)


# ---------------------------------------------------------------- sound
def load(name):
    sys.path[:0] = [HERE, B + "/scenes", B + "/core", B + "/moves", B + "/camera"]
    M = importlib.import_module(name)
    return M, M.build()


def viral(d, cue):
    """A clip somebody else made: stories/<story>/viral/<name>.mp3, used in a scene as cue(t, "viral:<name>")."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", d + "/viral/%s.mp3" % cue[6:], "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(float)
    return x / (np.max(np.abs(x)) or 1) * 0.9


def sound(name, clips=True):
    """clips=False: every "viral:" clip is replaced by our own boom, into sound_aman.wav."""
    M, S = load(name)
    import kd_sound as K
    import komedi_band
    d, L = story(name)
    show, k = S.show, S.show.mark
    N = int(S.duration * SR) + 2 * SR
    fx, vox, band = np.zeros(N), np.zeros(N), komedi_band.Band(N)

    def add(buf, t, x, g=1.0):
        s = int(t * SR)
        if 0 <= s < N:
            x = x[:N - s]
            buf[s:s + len(x)] += x * g
    M.music(band, k)
    missing = set()
    for t, cue, g in show.sfx:
        if cue.startswith("viral:") and clips and os.path.exists(d + "/viral/%s.mp3" % cue[6:]):
            add(fx, t, viral(d, cue), g)
            continue
        cue = L.get("viral_ganti", {}).get(cue[6:], "boom") if cue.startswith("viral:") else cue       # our own stand-in
        p = os.path.join(ENGINE, "assets", "sfx", cue + ".wav")
        if os.path.exists(p):
            x, sr = sf.read(p)
            x = x.mean(axis=1) if x.ndim > 1 else x
            x = signal.resample(x, int(len(x) * SR / sr)) if sr != SR else x
            if cue.startswith("amb"):
                x = np.tile(x, int(np.ceil(N / len(x))))[:int(S.duration * SR)] * 0.6
        else:
            x = getattr(komedi_band, cue[5:])() if cue.startswith("band:") else K.make(cue)
            if x is None:
                missing.add(cue)
                continue
            x = x / (np.max(np.abs(x)) or 1) * 0.8
        add(fx, t, x, g)
    for t, lid in show.lines:
        add(vox, t, sf.read(d + "/ready/%s.wav" % lid)[0], L.get("gain", {}).get(lid, 1.0))
    e, step = np.abs(vox), SR // 200                      # everything else dips under the voices
    c = signal.lfilter([0.06], [1, -0.94], np.array([e[i:i + step].max() for i in range(0, N, step)]))
    c = np.clip(np.interp(np.arange(N), np.arange(len(c)) * step, c) / 0.1, 0, 1)
    if L.get("mix") == 2:
        bed = fx * 0.42 * (1 - 0.5 * c) + band.buf * 0.27 * (1 - 0.62 * c)
        end = int(round(S.duration * SR))
        y = room(vox * 1.55, L.get("room", 0.15)) + bed[:, None]
        y = y[:end]
        y[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
        master(y, d + ("/sound.wav" if clips else "/sound_aman.wav"))
    else:
        bed = fx * 0.55 * (1 - 0.55 * c) + band.buf * 0.36 * (1 - 0.6 * c)
        out = np.tanh((vox * 1.55 + bed)[:int(round(S.duration * SR))] * 1.15)
        out = out / np.max(np.abs(out)) * 0.93
        f = int(0.3 * SR)
        out[-f:] *= np.linspace(1, 0, f)
        sf.write(d + ("/sound.wav" if clips else "/sound_aman.wav"), np.stack([out, out], axis=1), SR)
    db = lambda x, a, z: 20 * np.log10(np.sqrt((x[int(a * SR):int(z * SR)] ** 2).mean()) + 1e-9)  # noqa
    if not clips:
        return S
    print("sound %.2f s, missing sounds: %s" % (S.duration, ", ".join(missing) or "none"))
    for t, lid in show.lines:
        z = t + show.dur(lid)
        gap = db(vox * 1.55, t, z) - db(bed, t, z)
        print("  %s %.2f-%.2f voice is %.0f dB above the rest%s" % (lid, t, z, gap, "" if gap > 12 else "  <-- TOO CLOSE"))
    ls = sorted((t, t + show.dur(i), i) for t, i in show.lines)
    for p, q in zip(ls, ls[1:]):
        if q[0] < p[1]:
            print("  OVERLAP: %s and %s" % (p[2], q[2]))
    lost = set(L["lines"]) - {i for _, i in show.lines}
    if lost:
        print("  NEVER SPOKEN:", lost)
    print("  marks:", {a: round(b, 2) for a, b in k.items()})
    return S


# ---------------------------------------------------------------- subtitles
def groups(name, S):
    d, L = story(name)
    T, G = json.load(open(d + "/subs.json")), []
    real = json.load(open(d + "/words.json")) if os.path.exists(d + "/words.json") else None
    for t, lid in sorted(S.show.lines):
        for i, (txt, (a, b)) in enumerate(zip([p.strip() for p in L["lines"][lid].split("|")], T[lid])):
            ws, n = [], 0
            if real:
                G.append([t + a, t + b, L["voices"][lid[0]]["color"], [(w, t + q) for w, q in zip(txt.split(), real[lid][i])]])
                continue
            for w in txt.split():
                ws.append((w, t + a + (b - a) * n / syl(txt)))
                n += syl(w)
            G.append([t + a, t + b, L["voices"][lid[0]]["color"], ws])
    for g, h in zip(G, G[1:] + [[1e9]]):
        nxt = min([c for c in S.show.cuts if c >= g[1] - 0.05] or [1e9])      # never hangs over onto the next shot
        g[1] = min(h[0], g[1] + 0.4, max(nxt, g[1]))
        if h[0] - g[1] < 0.15 and not g[1] <= nxt < h[0]:
            g[1] = h[0]
        assert g[1] > g[0], g
    return G


def burn(files, G, dst, height=0.735):
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(dst, exist_ok=True)

    def one(f):
        i = int(os.path.basename(f)[:-4])
        t = (i - 1) / FPS + 1e-4
        im = Image.open(f).convert("RGB")
        g = next((g for g in G if g[0] <= t < g[1]), None)
        if g:
            W, H = im.size
            d = ImageDraw.Draw(im)
            size = int(W * 0.088 * min(1.0, 0.82 + (t - g[0]) * 2.6))   # quick pop-in
            F = ImageFont.truetype(FONT, size)
            sp = d.textlength(" ", font=F) * 1.05
            full = ImageFont.truetype(FONT, int(W * 0.088))                # line breaks are decided at full size: they must not jump during the pop-in
            gap, wide = d.textlength(" ", font=full) * 1.05, 0
            rows, row, x = [], [], 0
            for w, w0 in g[3]:
                n = d.textlength(w, font=F)
                m = d.textlength(w, font=full)
                if row and wide + gap + m > W * 0.84:
                    rows.append((row, x))
                    row, x, wide = [], 0, 0
                wide += m + (gap if row else 0)
                x += n + (sp if row else 0)
                row.append((w, w0, n))
            rows.append((row, x))
            now = max([w0 for _, w0 in g[3] if w0 <= t] or [g[0]])
            y = H * height - (len(rows) - 1) * size * 0.6
            for row, wide in rows:
                x = (W - wide) / 2
                for w, w0, n in row:
                    d.text((x, y + size * 0.07), w, font=F, anchor="lm", fill="#000000", stroke_width=int(size * 0.13), stroke_fill="#000000")
                    d.text((x, y), w, font=F, anchor="lm", fill=g[2] if w0 == now else "#ffffff", stroke_width=int(size * 0.11), stroke_fill="#101014")
                    x += n + sp
                y += size * 1.2
        out = dst + "/%04d.jpg" % i
        im.save(out, quality=97, subsampling=0)
        return out
    with ThreadPoolExecutor(8) as ex:
        return list(ex.map(one, files))


def encode(pattern, wav, out, *q):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", pattern, "-i", wav, "-c:v", "libx264", "-preset", "medium",
                    "-pix_fmt", "yuv420p", *q, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", out, "-f", "null", "-"], check=True)
    n = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets",
                        "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip().strip(",")
    return "%s: %s frames, %.1f MB, plays through" % (os.path.basename(out), n, os.path.getsize(out) / 1e6)


def movie(name, out, res, quality, final, span=None):
    d, _ = story(name)
    S = sound(name)
    if span:                                              # re-render only these frames into the finished movie
        for f in frames(name, out + "/tambal", res, quality, span):
            os.replace(f, out + "/frames/" + os.path.basename(f))
        files = sorted(glob.glob(out + "/frames/*.png"))
    else:
        files = frames(name, out, res, quality)
    want = int(round(S.duration * FPS))
    if len(files) < want:
        sys.exit("only %d of %d frames" % (len(files), want))
    cut = "%.4f" % S.duration
    jpg = burn(files, groups(name, S), out + "/subs")
    for f in glob.glob(out + "/subs/*.jpg"):
        if f not in jpg:
            os.remove(f)
    wav, sub = d + "/sound.wav", out + "/subs/%04d.jpg"
    if final:
        full, clean, small = d + "/%s.mp4" % name, d + "/%s_tanpa_subtitle.mp4" % name, d + "/%s_ringan.mp4" % name
        rate = str(int(min(4200 if story(name)[1].get("mix") == 2 else 2900, 18.5e6 * 8 / S.duration / 1000 - 200))) + "k"   # stays under the 20 MB attachment limit
        with ThreadPoolExecutor(3) as ex:
            js = [ex.submit(encode, sub, wav, full, "-crf", "17", "-t", cut), ex.submit(encode, out + "/frames/%04d.png", wav, clean, "-crf", "17", "-t", cut),
                  ex.submit(encode, sub, wav, small, "-crf", "19" if story(name)[1].get("mix") == 2 else "21", "-maxrate", rate, "-bufsize", rate, "-t", cut)]
            for j in js:
                print(j.result())
        if any(c.startswith("viral:") for _, c, _ in S.show.sfx):          # same picture, without borrowed clips
            sound(name, clips=False)
            print(encode(sub, d + "/sound_aman.wav", d + "/%s_tanpa_audio_viral.mp4" % name, "-crf", "17", "-t", cut))
    else:
        print(encode(sub, wav, d + "/%s_pratinjau.mp4" % name, "-crf", "22", "-t", cut))
    overview(jpg, out, 16 if final else 8)


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("voice", "preview", "part", "sound", "final", "patch"):
        sys.exit(__doc__)
    cmd, nm = sys.argv[1:3]
    D = os.path.join(STORIES, nm)
    if cmd == "voice":
        voice(nm)
    elif cmd == "sound":
        sound(nm)
    elif cmd == "part":
        o = D + "/part_" + sys.argv[3]
        overview(frames(nm, o, "360x640", "preview", sys.argv[3]), o, int(sys.argv[4]) if len(sys.argv) > 4 else 6)
    elif cmd == "patch":
        movie(nm, D + "/final", "1080x1920", "final", True, sys.argv[3])
    else:
        movie(nm, D + "/" + cmd, "1080x1920" if cmd == "final" else "360x640", "final" if cmd == "final" else "preview", cmd == "final")
