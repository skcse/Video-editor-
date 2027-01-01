"""Instruments, effects and the final mix, made from scratch (no samples). Each film's sound.py plays them."""
import json, os, pathlib, subprocess, numpy as np
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
import script
HERE = pathlib.Path(script.__file__).resolve().parent; os.chdir(HERE)
SR = 48000; tm = json.load(open("audio/words.json")); D = tm["duration"]; N = int(D * SR); W = lambda l, j=0: tm["words"][str(l)][j][0]; E = lambda l, j=-1: tm["words"][str(l)][j][1]; CUT = lambda l, j=0: W(l, j) - .06
rng = np.random.default_rng(21); tt = lambda d: np.arange(int(SR * d)) / SR; pi2 = 2 * np.pi
def filt(x, f, k="low", o=2): return sosfilt(butter(o, f, k, fs=SR, output="sos"), x)
def noise(d): return rng.standard_normal(int(SR * d))
def put(b, s, at, g=1., pan=0.):
    i = int(max(at, 0) * SR); s = s[:max(0, N - i)]; b[0, i:i+len(s)] += s * g * np.sqrt(1 - pan); b[1, i:i+len(s)] += s * g * np.sqrt(1 + pan)
def read(p): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).astype(float)

# ---- instruments ----
def strings(f, d, bright=900):
    t = tt(d); x = sum(((t * f * k + rng.random()) % 1 - .5) for k in (1, 1.004, .996, 2.003)) / 4; return filt(x, bright, o=3) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .6)
def kick(): t = tt(.55); return np.tanh(2.2 * np.sin(pi2 * np.cumsum(46 * (1 + 2.6 * np.exp(-t / .022))) / SR) * np.exp(-t / .16))
def clap(): t = tt(.25); return filt(noise(.25), [900, 5200], "band") * (np.exp(-t / .05) + .7 * np.exp(-((t - .012) / .004) ** 2))
def hat(d=.018): t = tt(.09); return filt(noise(.09), 7500, "high") * np.exp(-t / d)
def tock(f=1900): t = tt(.08); return (np.sin(pi2 * f * t) + .6 * np.sin(pi2 * f * 1.52 * t)) * np.exp(-t / .011)
def bass(f, d=.42): t = tt(d); return np.tanh(2.0 * (np.sin(pi2 * f * t) + .25 * np.sin(2 * pi2 * f * t))) * np.exp(-t / .2) * np.minimum(1, t / .005)
def mute(f, d=.32):                              # palm-muted string
    n = int(SR * d); P = int(SR / f - .5); x = np.zeros(n); x[:P] = filt(rng.uniform(-1, 1, P), 2600); a = np.zeros(P + 2); a[0] = 1; a[P] = a[P+1] = -.493; return lfilter([1], a, x) * np.exp(-tt(d) / .09)
def bell(f, d=2.2): t = tt(d); return sum(a * np.sin(pi2 * f * r * t) * np.exp(-t / q) for r, a, q in ((1, .6, .7), (2.0, .3, .45), (2.76, .22, .3), (5.4, .1, .12))) * np.minimum(1, t / .002)
# ---- effects ----
def boom(d=1.6): t = tt(d); return np.tanh(1.8 * np.sin(pi2 * np.cumsum(38 * (1 + 1.6 * np.exp(-t / .05))) / SR) * np.exp(-t / .42)) + filt(noise(d), [60, 700], "band") * np.exp(-t / .07) * .8
def thud(): t = tt(.5); return np.sin(pi2 * np.cumsum(62 * (1 + 1.8 * np.exp(-t / .02))) / SR) * np.exp(-t / .12) + filt(noise(.5), [200, 2400], "band") * np.exp(-t / .022) * .9
def whoosh(d=.42, lo=400, hi=5200): t = tt(d); u = t / d; x = noise(d); return (filt(x, [lo, lo * 3], "band") * (1 - u) + filt(x, [hi * .3, hi], "band") * u) * np.sin(np.pi * u ** 1.5) ** 2
def swell(d=.5): t = tt(d); u = t / d; return (np.sin(pi2 * np.cumsum(70 + 160 * u) / SR) * .7 + filt(noise(d), [250, 1400], "band") * .8) * u ** 2 * np.minimum(1, (1 - u) / .06)
def ting(f=2350, d=1.3): t = tt(d); return sum(a * np.sin(pi2 * f * r * t) * np.exp(-t / q) for r, a, q in ((1, .6, .32), (1.48, .5, .22), (2.31, .35, .14), (3.02, .25, .09))) * np.minimum(1, t / .001)
def shimmer(d=.8):
    o = np.zeros(int(SR * (d + 1.4)))
    for i in range(14): q = ting(1800 + 220 * i, .9); a = int(SR * i * d / 14); o[a:a+len(q)] += q * .3
    return o
def chalk(d=.5): t = tt(d); return filt(noise(d), [2200, 7500], "band") * (.35 + .65 * (np.sin(pi2 * 13 * t) > -.2)) * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .05)
def pop(f=520): t = tt(.16); return np.sin(pi2 * f * .42 * t) * np.exp(-t / .022) + .5 * np.sin(pi2 * f * 1.13 * t) * np.exp(-t / .010) + filt(noise(.16), [500, 3200], "band") * np.exp(-t / .008)      # a wooden tap
def flap(): t = tt(.2); return filt(noise(.2), [250, 2200], "band") * np.exp(-((t - .05) / .03) ** 2)
def ring(d): t = tt(d); return (np.sin(pi2 * 1180 * t) + .7 * np.sin(pi2 * 1490 * t) + .3 * np.sin(pi2 * 2950 * t)) * (.5 + .5 * np.sign(np.sin(pi2 * 21 * t))) * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .12)
def creak(d): t = tt(d); u = t / d; f = 95 + 60 * np.sin(pi2 * 1.3 * u) + 40 * u; ph = np.cumsum(f) / SR; return filt((ph % 1 < .06) * 1. * rng.uniform(.6, 1, len(t)), [500, 2600], "band") * np.sin(np.pi * u) * 3
def dissolve(d=1.6): t = tt(d); return filt(noise(d) * (rng.random(len(t)) > .985), [900, 9000], "band") * np.exp(-t / .5) * 6 + filt(noise(d), [1500, 7000], "band") * np.exp(-t / .45) * .35
def paper(d=.6): t = tt(d); return filt(noise(d), [1500, 8000], "band") * (.4 + .6 * np.abs(np.sin(pi2 * 9 * t))) * np.sin(np.pi * t / d)

mus, fx = np.zeros((2, N)), np.zeros((2, N))
add = lambda s, at, g=.3, pan=0.: put(fx, s / (np.abs(s).max() + 1e-9), at, g, pan)
def holes(mus, H):
    """short silences in the music, so the big words land"""
    gate = np.ones(N)
    for a, z, g in H: gate[int(a*SR):int(z*SR)] = g
    k = int(.035*SR); h = np.hanning(2*k+1); mus *= np.convolve(np.pad(gate, (k, k), "edge"), h / h.sum(), "valid")[:N]
def finish(mus, fx, level=.40):
    ir = rng.standard_normal((2, int(1.6*SR))) * np.exp(-np.arange(int(1.6*SR)) / SR / .34); ir /= np.sqrt((ir**2).sum(1, keepdims=True))
    wet = lambda b, a: b + a * np.stack([fftconvolve(b[c], ir[c])[:N] for c in (0, 1)]); mus, fx = wet(mus, .20), wet(fx, .20)
    v = np.zeros(N); x = read("audio/voice.flac"); v[:min(N, len(x))] = x[:N]; v /= np.abs(v).max(); env = np.sqrt(np.maximum(0, filt(v**2, 6, o=1))); duck = np.maximum(1 / (1 + 7 * np.clip(env * 4, 0, 1)), .30)
    v = filt(v, 75, "high"); rms = lambda q: np.sqrt((q**2).mean()); vr = np.sqrt((v[np.abs(v) > .02]**2).mean()); mus *= level * vr / rms(mus); fx *= .62 / max(.62, np.abs(fx).max())
    early = np.stack([fftconvolve(v, ir[c][:int(.3*SR)] * np.exp(-np.arange(int(.3*SR)) / SR / .06))[:N] for c in (0, 1)]); mix = v * .85 + early * .03 + mus * duck + fx * (.45 + .55 * duck) * .8
    f = np.ones(N); k = int(.12*SR); f[-k:] = np.linspace(1, 0, k); mix *= f; mix /= np.abs(mix).max() / .9
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "acompressor=threshold=-16dB:ratio=2.2:attack=8:release=160,loudnorm=I=-14.5:TP=-1.8:LRA=11", "-ar", "48000", "audio/mix.wav"], input=mix.T.tobytes(), check=True); print("mix", round(D, 1), "s")
