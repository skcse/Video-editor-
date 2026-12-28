"""Playful soundtrack made from scratch (no samples): plucks, bass, tabla-like taps, cartoon effects, mixed under the voice."""
import json, os, pathlib, subprocess, numpy as np
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
HERE = pathlib.Path(__file__).resolve().parent; os.chdir(HERE)
SR = 48000; tm = json.load(open("audio/words.json")); D = tm["duration"]; N = int(D * SR); W = lambda l, j: tm["words"][str(l)][j][0]; E = lambda l: tm["words"][str(l)][-1][1]
rng = np.random.default_rng(11); tt = lambda d: np.arange(int(SR * d)) / SR
def filt(x, f, k="low", o=2): return sosfilt(butter(o, f, k, fs=SR, output="sos"), x)
def put(b, s, at, g=1., pan=0.):
    i = int(max(at, 0) * SR); s = s[:max(0, N - i)]; b[0, i:i+len(s)] += s * g * np.sqrt(1 - pan); b[1, i:i+len(s)] += s * g * np.sqrt(1 + pan)
def read(p): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
def pluck(f, d=.7, b=.5):
    n = int(SR * d); P = int(SR / f - .5); x = np.zeros(n); x[:P] = filt(rng.uniform(-1, 1, P), 1200 + 5000 * b); a = np.zeros(P + 2); a[0] = 1; a[P] = a[P+1] = -.4965; return lfilter([1], a, x) * np.exp(-tt(d) / (d * .45))
def marimba(f, d=.5): t = tt(d); return (np.sin(2*np.pi*f*t) * np.exp(-t/.16) + .35 * np.sin(2*np.pi*f*3.93*t) * np.exp(-t/.04)) * np.minimum(1, t/.002)
def bass(f, d=.36): t = tt(d); return np.tanh(1.6 * (np.sin(2*np.pi*f*t) + .3 * np.sin(4*np.pi*f*t))) * np.exp(-t/.17) * np.minimum(1, t/.004)
def tap(f=190, d=.22): t = tt(d); return np.sin(2*np.pi*np.cumsum(f * (1 + .55 * np.exp(-t/.018))) / SR) * np.exp(-t/.075) + filt(rng.standard_normal(len(t)), 2500, "high") * np.exp(-t/.006) * .4
def shaker(): t = tt(.07); return filt(rng.standard_normal(len(t)), 6500, "high") * np.exp(-t/.02)
# effects
def slide(f0, f1, d, wob=0): t = tt(d); u = t / d; f = f0 * (f1 / f0) ** u * (1 + wob * np.sin(2*np.pi*9*t)); return np.sin(2*np.pi*np.cumsum(f) / SR) * np.sin(np.pi * np.minimum(1, u * 1.02)) ** .5
def boing(): t = tt(.7); f = 170 * (1 + .55 * np.exp(-t/.25) * np.sin(2*np.pi*11*t)); return np.tanh(2 * np.sin(2*np.pi*np.cumsum(f) / SR)) * np.exp(-t/.2)
def popp(f=520): t = tt(.12); return np.sin(2*np.pi*np.cumsum(f * (1 + 1.4 * t/.12)) / SR) * np.exp(-t/.035)
def thud(): t = tt(.5); return np.sin(2*np.pi*np.cumsum(58 * (1 + 1.4 * np.exp(-t/.03))) / SR) * np.exp(-t/.14) + filt(rng.standard_normal(len(t)), [150, 1400], "band") * np.exp(-t/.03) * .7
def whoosh(d=.45): t = tt(d); u = t/d; x = rng.standard_normal(len(t)); return (filt(x, [350, 1500], "band") * (1-u) + filt(x, [1200, 5200], "band") * u) * np.sin(np.pi*u) ** 2
def paper(): t = tt(.16); return filt(rng.standard_normal(len(t)), [1800, 8000], "band") * np.exp(-t/.035) * (1 + .7*np.sin(2*np.pi*60*t))
def ting(f=2300): t = tt(1.1); return sum(a*np.sin(2*np.pi*f*r*t) * np.exp(-t/d) for r, a, d in ((1, .6, .3), (1.48, .5, .2), (2.31, .3, .13), (3.02, .2, .08)))
def ding(): return ting(1568) + .6 * ting(2093)
def crunch(): t = tt(.25); return filt(rng.standard_normal(len(t)) * (rng.random(len(t)) > .93), [700, 5000], "band") * np.exp(-t/.09) * 5
def rise(d): t = tt(d); u = t/d; return np.sin(2*np.pi*np.cumsum(220 * 3 ** u) / SR) * u ** 1.6 * .5 + filt(rng.standard_normal(len(t)), 2500, "high") * u ** 2.5 * .35

mus, fx = np.zeros((2, N)), np.zeros((2, N)); bpm = 112; b = 60 / bpm; C4 = 261.63; S = lambda n: C4 * 2 ** (n / 12)
chords = [(0, 4, 7), (9, 12, 16), (5, 9, 12), (7, 11, 14)]; tune = [12, None, 16, 14, 12, None, 9, None, 7, None, 9, 12, None, 14, 12, None]
thin = [(W(6, 0), W(6, 5)), (W(7, 0), W(8, 0)), (W(12, 0), W(12, 12)), (W(14, 0), W(14, 5))]                   # quieter, simpler patches: something is about to happen
quiet = lambda t: any(x <= t < y for x, y in thin); beats = int(D / b) + 1
for k in range(beats * 2):
    t = k * b / 2; ch = chords[(k // 8) % 4]; q = quiet(t); bar = k % 8
    if bar in (0, 3, 6) and not q: put(mus, bass(S(ch[0]) / 4), t, .55)
    if q and bar in (0, 4): put(mus, bass(S(ch[0]) / 4, .5), t, .4)
    if bar % 2: [put(mus, pluck(S(n), .32, .6), t + i * .008, .16, (-.35, 0, .35)[i]) for i, n in enumerate(ch)]
    if not q:
        if bar in (0, 5): put(mus, tap(120), t, .5)
        if bar in (2, 4, 7): put(mus, tap(260, .16), t, .28, .2)
        put(mus, shaker(), t, .10 if bar % 2 else .05, -.3); m = tune[k % 16]
        if m is not None and (k // 16) % 2 == 0: put(mus, marimba(S(m)), t, .30, .15)
gate = np.ones(N)
for a, z, g in ((W(2, 4) - .12, W(2, 4) + .45, .1), (W(8, 8) - .25, W(8, 8) + .3, .1), (W(9, 14), W(9, 15) + .5, .12), (W(11, 11), W(11, 13) + .3, .15), (W(14, 5) + .3, W(14, 6) + .25, .05)): gate[int(a*SR):int(z*SR)] = g
k = int(.04*SR); h = np.hanning(2*k+1); mus *= np.convolve(np.pad(gate, (k, k), "edge"), h / h.sum(), "valid")[:N]

add = lambda s, at, g=.3, pan=0.: put(fx, s / (np.abs(s).max() + 1e-9), at, g, pan)
cut = [W(3, 0), W(4, 0), W(4, 6), W(6, 0), W(7, 0), W(8, 0), W(9, 0), W(10, 0), W(11, 0), W(12, 0), W(13, 0), W(14, 0)]
for i, c in enumerate(cut):
    if i % 2 == 0: add(whoosh(), c - .28, .16, (-1) ** i * .3)
add(popp(), W(1, 6), .3); add(thud(), W(1, 8) + .12, .55); add(ting(), W(1, 8) + .13, .35); add(ting(2500), W(1, 8) + .42, .14)
add(thud(), W(2, 4) + .02, .7); add(slide(900, 180, .6), W(2, 4) + .1, .3); add(boing(), W(2, 4) + .5, .3)
add(popp(600), W(3, 1), .26); add(popp(), W(3, 8), .3); add(slide(300, 900, .22), W(3, 8) + .12, .22)
for i in range(9): add(tap(95, .12), W(4, 0) + i * .2, .13, -.4 + i * .1)
for i in range(24): add(paper(), W(4, 6) + .1 + i * (W(5, 0) - W(4, 6)) / 24, .06 + .1 * rng.random(), rng.uniform(-.6, .6))
add(slide(500, 1100, .3, .06), W(5, 1), .2); add(boing(), W(5, 3), .3); add(ding(), W(5, 5) + .1, .24)
for i, j in enumerate((5, 7, 9)): add(thud(), W(6, j) - .02, .42); add(slide(260 * 1.25 ** i, 420 * 1.25 ** i, .2), W(6, j), .2)
add(tap(80, .3), W(6, 15), .5); add(popp(480), W(7, 3), .2); add(popp(640), W(7, 3) + .12, .2)
add(slide(420, 300, .25), W(8, 5), .2); add(slide(1000, 260, .34, .05), W(8, 8), .36); add(popp(900), W(8, 8) + .33, .32)
for j, g in ((5, .2), (7, .2), (15, .42)): add(slide(1100, 420, .26), W(9, j), g); add(crunch(), W(9, j) + .08, g * .9)
for i in range(4): add(popp(700 + 130 * i), W(9, 15) + .5 + i * .09, .14, -.5 + .33 * i)
add(popp(600), W(9, 10), .2); add(ding(), W(10, 4), .16); add(popp(), W(10, 10), .32); add(ting(2000), W(10, 10) + .1, .2)
for i in range(4): add(ting(1900 + 60 * i), W(11, 8) - .05 + i * .1, .16, -.5)
for i in range(9): add(ting(1900 + 90 * i), W(11, 13) - .1 + i * .085, .13 + .012 * i, .5)
add(ding(), W(11, 13) + .85, .26); add(popp(600), W(11, 4) - .1, .2); add(ding(), W(12, 8), .16); add(slide(500, 1000, .2), W(13, 4), .22); add(popp(800), W(13, 4) + .4, .28)
add(rise(1.0), W(14, 6) - 1.05, .2); add(thud(), W(14, 6) + .08, .4); add(ting(), W(14, 6) + .1, .42); add(ting(2900), W(14, 6) + .3, .16); add(popp(520), W(14, 6) + .4, .28)

v = np.zeros(N); x = read("audio/voice.flac"); v[:min(N, len(x))] = x[:N]; v = filt(v / np.abs(v).max(), 80, "high"); e = np.sqrt(np.maximum(0, filt(v**2, 6, o=1))); duck = np.maximum(.42, 1 / (1 + 5 * np.clip(e * 4, 0, 1)))
ir = rng.standard_normal((2, int(.5*SR))) * np.exp(-tt(.5) / .09); ir /= np.sqrt((ir**2).sum(1, keepdims=True)); wet = lambda z, a: z + a * np.stack([fftconvolve(z[c], ir[c])[:N] for c in (0, 1)])
mus, fx = wet(mus, .15), wet(fx, .14); vr = np.sqrt((v[np.abs(v) > .02]**2).mean()); mus *= .30 * vr / np.sqrt((mus**2).mean()); mix = v * .85 + mus * duck + fx * .62 * (.4 + .6 * duck)
k = int(.25*SR); mix[:, -k:] *= np.linspace(1, 0, k); mix /= np.abs(mix).max() / .9
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "acompressor=threshold=-16dB:ratio=2.2:attack=8:release=160,loudnorm=I=-14.5:TP=-1.5:LRA=11", "-ar", "48000", "audio/mix.wav"], input=mix.T.tobytes(), check=True); print("mix", round(D, 1), "s")
