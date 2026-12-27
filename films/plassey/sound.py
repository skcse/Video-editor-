"""Build the soundtrack from scratch (no samples): tanpura, slow drums, rain, coin, effects; then mix under the voice."""
import json, os, pathlib, subprocess, sys, numpy as np
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
HERE = pathlib.Path(__file__).resolve().parent; os.chdir(HERE); sys.path.insert(0, str(HERE))
import parts, script, build_sfx as bs          # parts puts the engine's folder on the path
SR = 48000; tm = json.load(open("audio/words.json")); D = tm["duration"]; N = int(D * SR); W = lambda l, j: tm["words"][str(l)][j][0]; E = lambda l: tm["words"][str(l)][-1][1]
rng = np.random.default_rng(5)
def read(p): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
def put(b, s, at, g=1., pan=0.):
    i = int(max(at, 0) * SR); s = s[:max(0, N - i)]; b[0, i:i+len(s)] += s * g * np.sqrt((1 - pan) / 2) * 1.41; b[1, i:i+len(s)] += s * g * np.sqrt((1 + pan) / 2) * 1.41
def lp(x, f, k="low", o=2): return sosfilt(butter(o, f, k, fs=SR, output="sos"), x)
def pluck(f, dur, bright=.5, dec=.9985):         # Karplus-Strong string
    n = int(SR * dur); p = SR / f - .5; P = int(p); x = np.zeros(n); x[:P] = lp(rng.uniform(-1, 1, P), 1500 + 5000 * bright); a = np.zeros(P + 2); a[0] = 1; a[P] = -dec * .5; a[P + 1] = -dec * .5
    y = lfilter([1], a, x); y = y - lfilter([.005], [1, -.995], y); buzz = np.tanh(y * 6) * .16; return (y + lp(buzz, 1800, "high") * .6) * np.minimum(1, np.arange(n) / 260)
def drum(f=62, dec=.42, hard=.5):                # big frame drum
    n = int(SR * 1.6); t = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + .9 * np.exp(-t / .028))) / SR; return (np.sin(ph) + .35 * np.sin(1.59 * ph)) * np.exp(-t / dec) + lp(rng.standard_normal(n), [180, 1800], "band") * np.exp(-t / .03) * hard
def ting(f=2350): t = np.arange(int(SR * 1.1)) / SR; return sum(a * np.sin(2*np.pi*f*r*t) * np.exp(-t / d) for r, a, d in ((1, .6, .32), (1.48, .5, .22), (2.31, .35, .14), (3.02, .25, .09))) * np.minimum(1, t / .001)

music, sfx = np.zeros((2, N)), np.zeros((2, N))
SA = 110.0; pat = [(1.5, .0), (2.0, .62), (2.0, 1.12), (1.0, 1.70)]      # Pa Sa Sa Sa(low)
t = 0
while t < D:
    for r, o in pat: put(music, pluck(SA * r * rng.uniform(.9985, 1.0015), 4.2, .45), t + o, .20, rng.uniform(-.35, .35))
    t += 2.9
n = np.arange(N) / SR; pad = sum(np.sin(2*np.pi*SA/2*r*n + i) * a for i, (r, a) in enumerate(((1, .5), (1.003, .4), (1.5, .16), (2.004, .15)))) * (.7 + .3*np.sin(2*np.pi*n/7.3)); music += pad * .10
def beat(a, b, step, g0, g1, off=.5):
    q = a; k = 0
    while q < b: u = (q - a) / (b - a); put(music, drum(58 if k % 4 == 0 else 78, .45 if k % 4 == 0 else .22), q, (g0 + (g1 - g0) * u) * (1 if k % 4 == 0 else off), 0); q += step; k += 1
beat(0.05, W(4, 0), .66, .32, .42); beat(W(5, 4), W(7, 11), .66, .16, .26, .35); beat(W(9, 0), W(10, 0), .5, .26, .46); beat(W(11, 5), W(12, 4), .5, .24, .5); beat(W(12, 10), W(13, 9), .66, .3, .44); beat(W(14, 2), W(14, 11), .5, .24, .5)
gate = np.ones(N)                                 # the bed steps back so the big words land in a hole
for a, b, g in ((W(4, 0), W(4, 6), .35), (W(7, 12), W(7, 14), .12), (W(10, 0), W(11, 4), .5), (W(12, 6), W(12, 8), .15), (W(14, 11), W(14, 12), .08), (W(15, 0), W(15, 5), .4), (W(15, 9), W(15, 10), .1)):
    gate[int((a - .08) * SR):int(b * SR)] = g
k = int(.05 * SR); gate = np.convolve(np.pad(gate, (k, k), "edge"), np.hanning(2*k+1) / np.hanning(2*k+1).sum(), "valid")[:N]; music *= gate

LV = dict(whoosh=.30, pop=.34, slide=.13, marker=.32, pencil=.24, stamp=.75, impact=.70, boom=.72, riser=.34, ticks=.2, tick=.2, shimmer=.2, drop=.3, snip=.3, click=.3)
import inspect
for i, c in enumerate(json.load(open("sfx_cues.json"))["cues"]):
    fn = bs.SOUNDS[c["type"]]; kw = {"dur": c["dur"]} if "dur" in c and "dur" in inspect.signature(fn).parameters else {}; s = fn(seed=100 + i, **kw); put(sfx, s / (np.abs(s).max() + 1e-9), c["t"], LV[c["type"]] * c.get("gain", 1), rng.uniform(-.25, .25))
for at, g in ((W(4, 6), .5), (W(7, 14) + .02, .32), (W(7, 14) + .28, .5), (W(14, 12) + .8, .3), (D - .9, .22)): put(sfx, ting(), at, g * .5); put(sfx, ting(2960), at + .09, g * .22)
for q in np.linspace(W(13, 5) - .1, E(13) + .7, 46): put(sfx, ting(rng.uniform(1900, 3900)), q + rng.uniform(-.03, .03), rng.uniform(.04, .12), rng.uniform(-.6, .6))
r0, r1 = W(9, 6) - .3, W(11, 5) + .4; i0, i1 = int(r0*SR), int(r1*SR); m = i1 - i0; g = np.clip(np.minimum(np.arange(m) / (.5*SR), (m - np.arange(m)) / (.8*SR)), 0, 1)
for ch in (0, 1): sfx[ch, i0:i1] += (lp(rng.standard_normal(m), [500, 7000], "band") * .055 + lp((rng.random(m) > .9996) * rng.uniform(0, 1, m), [1200, 6000], "band") * .8) * g
for at in (W(9, 6) - .05, W(9, 9)): z = np.arange(int(3*SR)) / SR; put(sfx, lp(rng.standard_normal(len(z)), 260, o=3) * np.exp(-z / .8) * np.minimum(1, z / .01) * (1 + .6*np.sin(2*np.pi*5.1*z)), at + .05, 1.5)
ir = rng.standard_normal((2, int(1.8*SR))) * np.exp(-np.arange(int(1.8*SR)) / SR / .42); ir /= np.sqrt((ir**2).sum(1, keepdims=True))
wet = lambda b, a: b + a * np.stack([fftconvolve(b[c], ir[c])[:N] for c in (0, 1)])
music, sfx = wet(music, .28), wet(sfx, .16)

v = np.zeros(N); x = read("audio/voice.flac"); v[:min(N, len(x))] = x[:N]; v /= np.abs(v).max(); env = np.sqrt(np.maximum(0, lp(v**2, 6, o=1))); duck = 1 / (1 + 7 * np.clip(env * 4, 0, 1)) ; duck = np.maximum(duck, .26)
v = lp(v, 75, "high"); room = np.stack([fftconvolve(v, ir[c][:int(.35*SR)] * np.exp(-np.arange(int(.35*SR)) / SR / .07))[:N] for c in (0, 1)])     # a touch of small-room air, so it is not studio-dead
rms = lambda b: np.sqrt((b**2).mean()); vr = np.sqrt((v[np.abs(v) > .02]**2).mean()); music *= .42 * vr / rms(music); sfx *= .5 / max(.5, np.abs(sfx).max())
mix = v * .85 + room * .045 + music * duck * 1.0 + sfx * (.45 + .55 * duck) * 1.15; f = np.ones(N); k = int(.35*SR); f[-k:] = np.linspace(1, 0, k) ** .7; mix *= f; mix /= np.abs(mix).max() / .9
p = subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "acompressor=threshold=-16dB:ratio=2.2:attack=8:release=160,loudnorm=I=-14.5:TP=-1.5:LRA=11", "-ar", "48000", "audio/mix.wav"], input=mix.T.tobytes()); print("mix", round(D, 1), "s")
