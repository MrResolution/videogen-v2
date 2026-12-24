"""The shared soundtrack kit: voice treatment, code-made score, foley and the final mix. Taken from episode 2's mix.

    import sys; sys.path.insert(0, "engine/audio")
    from soundtrack import Soundtrack
    s = Soundtrack("episodes/ep03-slug")
    s.bed(17.3, 28.3, s.MAJ); s.theme(33.75); s.tick(13.55); s.foley_from("story.tsx"); s.write()

Every time you pass in is a story second, straight off words.json. "speed" in episode.json is applied here, so cues never move.
Music and effects are synthesised, so there is nothing to license.
"""
import json, os, re, subprocess as sp
import numpy as np, scipy.signal as sig
from scipy.io.wavfile import read, write

R = 48000
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


class Soundtrack:
    # chords as (bass, four arpeggio notes), D major and B minor: the channel's keys
    D, A, Bm, G, Em, Fs = (38, (62, 66, 69, 74)), (37, (61, 64, 69, 73)), (35, (62, 66, 71, 74)), (43, (62, 67, 71, 74)), (40, (64, 67, 71, 76)), (42, (61, 66, 70, 73))
    MAJ, MIN, EXP = [D, A, Bm, G], [Bm, G, Em, Fs], [D, Bm, G, A]   # warm, worried, explaining
    MEL = [(0, 78, 1), (1, 81, 1), (2, 86, 1.5), (3.5, 85, .5), (4, 85, 1), (5, 81, 2), (7, 76, 1), (8, 78, 1), (9, 83, 1), (10, 86, 1), (11, 85, .5), (11.5, 83, .5), (12, 83, 1.5), (13.5, 81, .5), (14, 79, 2)]

    def __init__(self, episode, seed=7):
        self.dir = episode
        e = json.load(open(os.path.join(episode, "episode.json")))
        self.id, self.S, self.END = e["id"], e["speed"], float(e["end"])
        self.L = self.END / self.S; self.N = int(self.L * R); self.TS = np.arange(self.N) / R * self.S
        self.rng = np.random.default_rng(seed); self.b = .84 / self.S; self._c = {}
        self.pno, self.mb, self.st, self.fx = (np.zeros(self.N) for _ in range(4))   # piano, music box, strings, effects
        self.audio = f"public/{self.id}/audio"
        self.voice = self._voice(os.path.join(self.audio, "vo.mp3"))

    def _voice(self, path):
        if not os.path.exists(path):
            print("no", path, "yet: mixing without a voice"); return np.zeros(self.N)
        raw = sp.run(["ffmpeg", "-loglevel", "error", "-i", path, "-af", f"atempo={self.S}", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], stdout=sp.PIPE, check=True).stdout
        v = np.frombuffer(raw, "<f4").astype(float); v = np.pad(v, (0, max(0, self.N - len(v))))[:self.N]
        # lift the quietest lines a little, so soft story parts stay audible on a phone
        e = np.sqrt(sig.fftconvolve(v ** 2, np.ones(int(.4 * R)) / int(.4 * R), mode="same").clip(0) + 1e-9)
        if not (e > .01).any(): return v
        g = np.clip((np.percentile(e[e > .01], 70) / np.maximum(e, .012)) ** .35, .8, 1.7)
        v = v * sig.sosfiltfilt(sig.butter(1, 1.5, fs=R, output="sos"), g)
        return np.tanh(v / np.abs(v).max() * 1.35) / np.tanh(1.35) * .71

    # ---------------- plumbing
    def add(self, track, t, s, g=1.):
        """Lay sound s on a track at story second t."""
        self._put(track, t / self.S, s, g)
    def _put(self, a, sec, s, g=1.):
        i = round(sec * R)
        if 0 <= i < len(a): s = s[:len(a) - i]; a[i:i + len(s)] += g * s
    def noise(self, d, lo, hi):
        z = sig.sosfilt(sig.butter(2, [lo, hi], fs=R, btype="band", output="sos"), self.rng.normal(size=int(d * R))); return z / (z.std() + 1e-9)
    def _memo(self, key, make):
        if key not in self._c: self._c[key] = make()
        return self._c[key]

    # ---------------- instruments (midi note, length in real seconds)
    def felt(self, m, d):
        def make():
            f = hz(m); t = np.arange(int((d + 1.6) * R)) / R; w = 0
            for i, a in enumerate([1, .3, .11, .05, .022], 1):
                q = 2 * np.pi * f * i * (1 + .00007 * (i * i - 1)) * t; w = w + a * (np.sin(q) + .4 * np.sin(q * 1.0013 + .05)) * np.exp(-t * (.55 + .75 * (i - 1)) * (f / 400) ** .4)
            return (w + .05 * self.noise(len(t) / R + .001, 200, 1400)[:len(t)] * np.exp(-t * 45)) * (1 - np.exp(-t * 95)) * np.exp(-np.maximum(0, t - d) * 4)
        return self._memo(("felt", m, round(d, 4)), make)
    def box(self, m, d=2.8):
        f = hz(m); t = np.arange(int(d * R)) / R
        return self._memo(("box", m, d), lambda: (np.sin(2 * np.pi * f * t) * np.exp(-t * 2.1) + .35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + .16 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 13)) * (1 - np.exp(-t * 900)))
    def strings(self, m, d, att=.8, rel=1.1, bright=1500):
        def make():
            f = hz(m); n = int((d + rel) * R); t = np.arange(n) / R; w = np.zeros(n)
            for k in range(4):
                vib = 1 + .0032 * np.sin(2 * np.pi * (4.9 + .25 * k) * t + k * 1.7) * np.clip(t, 0, 1); ph = 2 * np.pi * np.cumsum(f * (1 + (k - 1.5) * .002) * vib) / R + k * 2.1
                for h in range(1, 8): w += np.sin(ph * h) / h * (.92 ** h)
            return sig.sosfilt(sig.butter(2, bright, fs=R, output="sos"), w) / 4 * np.minimum(1, t / att) ** 1.3 * np.where(t > d, np.exp(-(t - d) * 3.2 / rel), 1)
        return self._memo(("strings", m, d, att, rel, bright), make)
    def pluck(self, m, d=.5):
        f = hz(m); t = np.arange(int(d * R)) / R
        return self._memo(("pluck", m, d), lambda: (np.sin(2 * np.pi * f * t) + .4 * np.sin(4 * np.pi * f * t) + .12 * np.sin(6 * np.pi * f * t)) * np.exp(-t * 8.5) * (1 - np.exp(-t * 500)))

    # ---------------- score
    def bed(self, a, z, chords=None, lv=1., pulse=0., pad=.6, dens=8, beats=4):
        """Chords over [a, z]. dens = arpeggio notes per bar, pulse = light plucked eighths (use about .75 under explaining)."""
        chords = chords or self.MAJ; t, z, k, b = a / self.S, z / self.S, 0, self.b
        while t < z - .5:
            root, c = chords[k % len(chords)]; d = min(beats * b, z - t)
            self._put(self.pno, t, self.felt(root, d), .36 * lv); self._put(self.pno, t, self.felt(root + 12, d), .16 * lv)
            for i in range(dens):
                tt = t + i * beats * b / dens
                if tt < z - .2: self._put(self.pno, tt + self.rng.uniform(0, .012), self.felt(c[(0, 1, 2, 3, 2, 1, 2, 1)[i % 8]], 1.1), .15 * lv * self.rng.uniform(.85, 1.05))
            if pulse:
                for i in range(beats * 2):
                    if t + i * b / 2 < z - .15: self._put(self.pno, t + i * b / 2, self.pluck(c[(0, 2, 1, 3)[i % 4]] + 12), .085 * pulse * (1 if i % 2 == 0 else .6))
            if pad:
                for m, q in ((root + 12, .07), (c[0], .045), (c[2], .045)): self._put(self.st, max(0, t - .12), self.strings(m, round(d, 2), .7), q * pad * lv)
            t += beats * b; k += 1
    def theme(self, a, lv=1., upto=16, line=1., shift=0):
        """The channel's melody on a music box, for memories and homecomings. upto = beats to play."""
        for p, m, d in self.MEL:
            if p < upto: self._put(self.mb, a / self.S + p * self.b, self.box(m + shift), .155 * lv); self._put(self.st, a / self.S + p * self.b - .06, self.strings(m - 12 + shift, round(d * self.b, 2), .22, .5, 2300), .05 * lv * line)
    def chord(self, t, notes=(38, 50, 57, 62, 66, 74), g=.3, d=2.4):
        """One held piano chord: a landing for a reveal."""
        for i, m in enumerate(notes): self.add(self.pno, t, self.felt(m, d), g if i == 0 else g * .55)

    # ---------------- foley
    def slap(self, t, g=1.): x = np.arange(int(.16 * R)) / R; self.add(self.fx, t, (self.noise(.16, 250, 2600) * np.exp(-x * 46) * .032 + np.sin(2 * np.pi * 95 * x) * np.exp(-x * 34) * .052) * g)
    def whoosh(self, t, d=.6, g=.024, lo=400, hi=4200): z = self.noise(d, lo, hi); v = np.arange(len(z)) / len(z); self.add(self.fx, t, z * g * np.sin(v ** .7 * np.pi) ** 2)
    def tick(self, t, g=.07, f=1650): x = np.arange(int(.35 * R)) / R; self.add(self.fx, t, (np.sin(2 * np.pi * f * x) * np.exp(-x * 30) + .5 * np.sin(2 * np.pi * f * 2.01 * x) * np.exp(-x * 45)) * g)
    def coin(self, t, g=.028): x = np.arange(int(.3 * R)) / R; self.add(self.fx, t, sum(np.sin(2 * np.pi * f * x) * np.exp(-x * d) for f, d in ((3150, 24), (4720, 30), (6890, 40))) * g * .5)
    def boom(self, t, g=.12): x = np.arange(int(1.6 * R)) / R; self.add(self.fx, t, np.sin(2 * np.pi * (38 + 26 * np.exp(-x * 9)) * x) * np.exp(-x * 3.2) * g)
    def scratch(self, t, d, g=.024): d /= self.S; x = np.arange(int(d * R)) / R; self.add(self.fx, t, self.noise(d, 2400, 8500)[:len(x)] * (.55 + .45 * np.abs(np.sin(x * 41))) * np.sin(np.clip(x / d, 0, 1) * np.pi) ** .5 * g)
    def paper(self, t, d=.5, g=.03): x = np.linspace(0, 1, int(d * R)); self.add(self.fx, t, self.noise(d, 900, 7500)[:len(x)] * (.6 + .4 * np.abs(np.sin(x * 38))) * np.sin(np.pi * x ** .7) ** 1.5 * g)
    def click(self, t): x = np.arange(int(.06 * R)) / R; self.add(self.fx, t, (self.noise(.06, 1500, 7000)[:len(x)] * np.exp(-x * 190) * .5 + np.sin(2 * np.pi * 210 * x) * np.exp(-x * 90) * .5) * .17)
    def ding(self, t, f=1174.66, g=.05, d=2.2): x = np.arange(int(d * R)) / R; self.add(self.fx, t, sum(k * np.sin(2 * np.pi * f * m * x) * np.exp(-x * q) for k, m, q in ((1, 1, 2.4), (.42, 2.0, 3.6), (.3, 2.99, 6), (.16, 5.2, 13))) * (1 - np.exp(-x * 1500)) * g)
    def reveal(self, t): self.tick(t + .03); self.boom(t, .1)
    def subscribe(self, at, click, bell, off=None):
        """Matches <SubscribePopup at click bell off>."""
        self.paper(at + .02, .5, .03); self.paper(at + .28, .65, .036); self.click(click); self.click(bell); self.ding(bell + .03, 1174.66, .12); self.ding(bell + .19, 1567.98, .095)
        if off: self.paper(off, .55, .032)
    def gate(self, spans, ed=.35):
        o = np.zeros(self.N)
        for a, z in spans: o = np.maximum(o, np.clip(np.minimum((self.TS - a) / ed, (z - self.TS) / ed), 0, 1))
        return o
    def room(self, spans):
        """Quiet indoor night air with a ticking clock."""
        T = self.TS / self.S; k = self.gate(spans); self.fx += self.noise(self.L + .01, 90, 500)[:self.N] * .010 * (.7 + .3 * np.sin(T * .7)) * k + np.sin(2 * np.pi * 60 * T) * .0035 * k
        x = np.arange(int(.05 * R)) / R
        for a, z in spans:
            for i, t in enumerate(np.arange(a / self.S + .5, z / self.S - .2, 1.)): self._put(self.fx, t, (self.noise(.05, 1800, 6000) * np.exp(-x * 170) + np.sin(2 * np.pi * 1150 * x) * np.exp(-x * 120)) * (.03 if i % 2 else .022))
    def outside(self, spans):
        """Winter wind."""
        T = self.TS / self.S; n = self.L + .01; self.fx += (self.noise(n, 90, 900)[:self.N] * .013 + self.noise(n, 1500, 4200)[:self.N] * .002) * (.65 + .35 * np.sin(T * .69) * np.sin(T * .23 + 1)) * self.gate(spans)
    def foley_from(self, *files):
        """Give every <Item at={..}>, <Pup at={..}> and wipe with a literal time its paper sound. Computed times need their own call."""
        src = "".join(open(os.path.join(self.dir, f)).read() for f in files); n = 0
        for m in re.finditer(r"<Item[^<]*?at=\{([\d.]+)\}([^<>]*)", src):
            t = float(m[1])
            if t > 0: self.slap(t) if "slap" in m[2] else self.slap(t + .15, .6); n += 1
        for m in re.finditer(r"<Pup[^<]*? at=\{([\d.]+)\}", src): self.slap(float(m[1]) + .15, .55); n += 1
        for m in re.finditer(r'\[([\d.]+), "wipe"', src): self.whoosh(max(0, float(m[1]) - .05)); n += 1
        print(n, "sounds placed from", ", ".join(files))

    # ---------------- the mix
    def _hall(self, s, decay=2.3, d=3.0, lo=180, hi=5200):
        o = []
        for _ in range(2): ir = self.noise(d, lo, hi) * np.exp(-np.arange(int(d * R)) / R * decay); o.append(sig.fftconvolve(s, ir / np.linalg.norm(ir))[:self.N])
        return np.stack(o, 1)
    def write(self, lead=()):
        """Duck the music under the voice, master to -16 LUFS. lead = spans where the music steps forward."""
        duck = np.clip(sig.fftconvolve(np.abs(self.voice), np.ones(R // 2) / (R // 2), mode="same") * 17, 0, 1)
        pno, mb, st = self.pno, self.mb, self.st
        mus = np.stack([pno + mb * .75 + st * .95, pno * .9 + mb + st * 1.05], 1) + self._hall(pno * .5 + mb * .8 + st * .7) * .42
        bed = mus * .185 * (1 - .50 * duck)[:, None] * (1 + .25 * self.gate(lead, .5))[:, None]
        fxs = 1.35 * (self.fx[:, None] + self._hall(self.fx, 5, 1.0) * .18) * (1 - .25 * duck)[:, None]
        mx = self.voice[:, None] + bed + fxs; mx *= np.interp(self.TS, [0, .3, self.END - 2.6, self.END - .1], [0, 1, 1, 0])[:, None]
        os.makedirs(self.audio, exist_ok=True); out = os.path.join(self.audio, "mix.wav"); raw = os.path.join(self.audio, "mix-raw.wav")
        write(raw, R, (mx / max(np.abs(mx).max(), 1e-6) * .9).astype("f"))
        sp.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.8:LRA=11", "-ar", "48000", out], check=True); os.remove(raw)
        on = duck > .55
        if on.any(): print(f"while speaking: voice {db(self.voice[on]):.1f}, music {db(bed[on]):.1f}, effects {db(fxs[on]):.1f} dB")
        print(f"WROTE {out}  {self.L:.2f} s")
