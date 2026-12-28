"""Soundtrack for the Bitcoin pizza film: a bouncy trattoria tune of our own (mandolin, accordion, upright bass) and the coins.
python3 sound.py  -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
from soundkit import *
A = 110.0; S = lambda n: A * 2 ** (n / 12); b = 60 / 126; start = CUT(1, 6)
# ---- instruments made for this film ----
def pluck(f, d=.5, br=5200):
    n = int(SR * d); P_ = max(2, int(SR / f - .5)); x = np.zeros(n); x[:P_] = filt(rng.uniform(-1, 1, P_), br); a = np.zeros(P_ + 2); a[0] = 1; a[P_] = a[P_+1] = -.4965; return lfilter([1], a, x) * np.exp(-tt(d) / .26) * np.minimum(1, (d - tt(d)) / .05)
def mandolin(f, d=.42): x = pluck(f, d) + .7 * pluck(f * 1.004, d); k = int(.012 * SR); x[k:] += .5 * x[:-k]; return filt(x, 180, "high")
def tremolo(f, d): o = np.zeros(int(SR * (d + .3))); [o.__iadd__(np.pad(mandolin(f, .24) * (.7 + .3 * (i % 2)), (int(SR * i * .068), len(o)))[:len(o)]) for i in range(int(d / .068))]; return o
def accordion(f, d): t = tt(d); x = sum(((t * f * k + p) % 1 - .5) * a for k, a, p in ((1, .5, 0), (1.006, .5, .3), (2.0, .28, .6), (2.008, .25, .1))); return filt(filt(x, 2400), 160, "high") * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .06)
def upright(f, d=.42): t = tt(d); x = sum(a * np.sin(pi2 * f * k * t) * np.exp(-t / q) for k, a, q in ((1, 1, .26), (2, .5, .16), (3, .22, .09), (4, .1, .06))); return np.tanh(1.4 * x) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .05)
def tamb(d=.10): t = tt(d); return filt(noise(d), [5200, 12000], "band") * np.exp(-t / .03) + .3 * np.sin(pi2 * 6900 * t) * np.exp(-t / .03)
def coin(f=2300): t = tt(.6); return sum(a * np.sin(pi2 * f * k * t) * np.exp(-t / q) for k, a, q in ((1, 1, .14), (1.53, .6, .10), (2.31, .4, .06))) * np.minimum(1, t / .001)
def sizzle(d): t = tt(d); return (filt(noise(d), [3000, 9000], "band") * .5 + filt(noise(d) * (rng.random(len(t)) > .992), [1200, 8000], "band") * 5) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .4)
def key(): t = tt(.06); return filt(noise(.06), [900, 5000], "band") * np.exp(-t / .006) + .5 * np.sin(pi2 * 240 * t) * np.exp(-t / .012)
def cricket(): t = tt(.42); return np.sin(pi2 * 4300 * t) * (np.sin(pi2 * 24 * t) > .1) * np.sin(np.pi * t / .42) ** .5 * filt(np.ones(len(t)), 200)
def putt(d): t = tt(d); r = 21 + 9 * np.minimum(1, t / .4); ph = np.cumsum(r) / SR % 1; return filt(np.exp(-ph * 9) * rng.uniform(.6, 1, len(t)), [70, 900], "band") * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .3)
def toot(): t = tt(.13); return filt(np.sign(np.sin(pi2 * 523 * t)) + np.sign(np.sin(pi2 * 659 * t)), 2600) * np.minimum(1, t / .008) * np.minimum(1, (.13 - t) / .02)
def clack(f): t = tt(.16); return np.sin(pi2 * f * t) * np.exp(-t / .02) + .6 * np.sin(pi2 * f * 2.7 * t) * np.exp(-t / .009) + .4 * filt(noise(.16), [600, 4000], "band") * np.exp(-t / .006)

# ---- the opening: a sizzle, one lazy phrase, then the coins ----
add(sizzle(start + .3), 0, .07); [put(mus, mandolin(S(n), .7), x, .5, p) for x, n, p in ((.05, 24, -.2), (.05 + b / 2, 28, .2), (.05 + b, 31, 0)) if x < W(1, 2) - .1]
r0, r1 = W(1, 2) + .42, start - .25; [add(coin(rng.uniform(1700, 3100)), r0 + (r1 - r0) * (i / 26) ** .8, .055, rng.uniform(-.6, .6)) for i in range(26)]; add(thud(), W(1, 5) + .30, .24)
# ---- the tune: a quick two-step in A major ----
prog = [(0, 0, 4, 7), (0, 0, 4, 7), (-5, 2, 7, 11), (-5, 2, 7, 11), (-5, 2, 7, 11), (-5, 2, 5, 11), (0, 0, 4, 7), (0, 0, 4, 7), (5, 0, 5, 9), (5, 0, 5, 9), (0, 0, 4, 7), (0, 0, 4, 7), (-5, 2, 7, 11), (-5, 2, 5, 11), (0, 0, 4, 7), (-5, 2, 7, 11)]
mel = {0: 28, 1: 31, 2: 36, 3: 31, 4: 33, 5: 31, 6: 28, 8: 26, 9: 28, 10: 29, 11: 26, 12: 23, 14: 26, 16: 29, 17: 28, 18: 26, 19: 23, 20: 24, 21: 26, 22: 28, 24: 24, 26: 28, 27: 31, 28: 36, 30: 33, 32: 33, 33: 36, 34: 33, 35: 29, 36: 33, 38: 29, 40: 28, 41: 31, 42: 28, 43: 24, 44: 28, 46: 24, 48: 26, 49: 28, 50: 29, 51: 31, 52: 29, 53: 26, 54: 23, 56: 24, 58: 31, 60: 24}; n = 0
calm = [(CUT(3), CUT(3, 6)), (CUT(4), CUT(4, 6)), (CUT(6), CUT(6, 4)), (CUT(8), CUT(8, 3))]; low = lambda t: any(x <= t < y for x, y in calm)
while (t := start + n * b / 2) < D - .35:
    c4 = prog[(n // 4) % 16]; q = low(t); e = n % 64
    if n % 4 == 0: put(mus, upright(S(-12 + c4[0])), t, .60 if not q else .40)
    if n % 4 == 2 and not q: put(mus, upright(S(-12 + c4[0] + (7 if c4[0] < 5 else -5))), t, .48)
    if n % 2 == 1: [put(mus, accordion(S(12 + k), b * .32), t, .20 if not q else .09, p) for k, p in zip(c4[1:], (-.3, 0, .3))]
    if e in mel and not q: d = next((j for j in range(1, 5) if (e + j) % 64 in mel), 2) * b / 2; put(mus, tremolo(S(mel[e]), d * .9) if d > b * .9 else mandolin(S(mel[e]), .5), t, .46 if d <= b * .9 else .38, .15)
    if not q: put(mus, tamb(), t, .10 if n % 2 else .05, -.2)
    if n % 4 == 0 and not q: put(mus, kick(), t, .22)
    n += 1
holes(mus, ((W(1, 11) - .06, W(1, 11) + .30, .25), (W(2, 12) - .08, W(2, 12) + .30, .15), (W(5, 5), W(5, 6) - .03, .15), (W(6, 2) - .08, W(6, 3) + .40, .06), (W(7, 8) - .08, W(7, 9) + .30, .25), (W(6, 4) - .05, W(6, 5), .4), (W(7, 3) - .05, W(7, 5), .5), (W(8, 0) - .30, W(8, 0) + .50, .08), (W(9, 8) - .08, W(9, 8) + .45, .15)))

# ---- effects (soft noise never sits on the first letter of a word) ----
for l, j in ((2, 8), (4, 0), (4, 6)): add(whoosh(.34), CUT(l, j) - .38, .18, rng.uniform(-.3, .3))
for l, j in ((1, 6), (2, 0), (3, 0), (5, 0), (6, 4), (7, 0), (8, 1), (9, 0)): add(swell(.34), CUT(l, j) - .33, .12 if l in (6, 8) else .17); add(pop(300), CUT(l, j) + .07, .10)
[add(coin(1500 + 60 * i), W(1, 8) + .02 + i * .085, .05, (-1) ** i * .3) for i in range(int(max(3, (W(1, 11) - W(1, 8)) / .085)))]; add(boom(1.1), W(1, 11) + .06, .32)
add(pop(520), W(2, 6) + .26, .20); h = W(2, 12); add(coin(1500), h + .02, .12); add(thud(), h + .10, .24)
for a, z, m in ((W(3, 6), W(3, 9) + .2, 14), (W(3, 10), W(3, 13) + .2, 20)): [add(key(), a + (z - a) * i / m + rng.uniform(-.012, .012), .07 * rng.uniform(.6, 1), .15) for i in range(m)]
add(ting(1760), W(3, 13) + .45, .07)
for q in (.30, .60, .90): add(paper(.28), CUT(4) + (W(4, 5) - CUT(4)) * q + .02, .09)
[add(cricket(), CUT(4) + .25 + .62 * i, .035, .4 - .5 * i) for i in range(4) if CUT(4) + .25 + .62 * i < CUT(4, 6) - .4]
h = W(4, 12); add(putt(CUT(5) - CUT(4, 6) - .05), CUT(4, 6), .13); [add(toot(), h - .34 + i * .16, .05) for i in range(2)]
h = W(5, 6); [add(flap(), h - .06 + i * .11, .18, (-1) ** i * .2) for i in range(3)]
h = W(6, 2); add(swell(.5), h - .55, .18); add(boom(1.5), h + .04, .60); add(ting(1200, 1.6), h + .10, .10)
z = max(.8, W(6, 12) + .3 - CUT(6, 4)); [add(tock(300 + 8 * i), CUT(6, 4) + z * ((i + 1) / 24) ** (1 / 1.15), .13, ((i % 3) - 1) * .4) for i in range(23) if CUT(6, 4) + z * ((i + 1) / 24) ** (1 / 1.15) > W(6, 5) - .05]
h = W(7, 6); add(boom(1.0), W(7, 3) + .10, .13); [add(coin(rng.uniform(1900, 3300)), h + .04 + i * .045, .05, rng.uniform(-.7, .7)) for i in range(26)]; add(swell(.7), h + .5, .10)
add(ting(880, .9), W(8, 0) + .55, .08); add(ting(1108, 1.1), W(8, 0) + .68, .08)
h = W(8, 6); [add(clack(1250 * .80 ** i), h - .10 + 1.15 * i / 9.2 * 1.05, .10 + .035 * i, -.6 + .16 * i) for i in range(8)]; add(boom(1.4), h + 1.04, .45)
h = W(9, 8); [add(coin(3200 - 60 * i), h + .10 + i * .035, .045, rng.uniform(-.6, .6)) for i in range(18)]; add(bell(880), h + .55, .10); add(swell(.45), D - .5, .12); add(sizzle(D - CUT(9)), CUT(9), .05)
finish(mus, fx)
