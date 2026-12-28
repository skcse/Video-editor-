"""Soundtrack for the 100 trillion note film: an mbira (Zimbabwe's thumb piano) tune of our own, shakers, hand drums, and the machine.
python3 sound.py  -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
from soundkit import *
G = 98.0; S = lambda n: G * 2 ** (n / 12); beat = 60 / 112; p3 = beat / 3; start = CUT(1, 11)
# ---- instruments made for this film ----
def tine(f, d=1.1, buzz=.10):
    t = tt(d); x = np.sin(pi2 * f * t) * np.exp(-t / .42) + .30 * np.sin(pi2 * f * 2.01 * t) * np.exp(-t / .16) + .22 * np.sin(pi2 * f * 5.4 * t) * np.exp(-t / .035) + .10 * np.sin(pi2 * f * 6.3 * t) * np.exp(-t / .02)
    return (x + buzz * filt(np.tanh(6 * np.sin(pi2 * f * t)), [1500, 5200], "band") * np.exp(-t / .20)) * np.minimum(1, t / .002) * np.minimum(1, (d - t) / .08)
def hosho(d=.075): t = tt(d); return filt(noise(d), [3800, 9500], "band") * np.sin(np.pi * (t / d) ** .7) ** 2
def ngoma(f=92, d=.42): t = tt(d); return np.sin(pi2 * np.cumsum(f * (1 + .7 * np.exp(-t / .022))) / SR) * np.exp(-t / .13) + .16 * filt(noise(d), [300, 1800], "band") * np.exp(-t / .012)
def slap(f=260): t = tt(.2); return np.sin(pi2 * np.cumsum(f * (1 + .3 * np.exp(-t / .01))) / SR) * np.exp(-t / .045) + .35 * filt(noise(.2), [900, 4200], "band") * np.exp(-t / .012)
def wind(d): t = tt(d); return filt(noise(d), [160, 900], "band") * (.6 + .4 * np.sin(pi2 * .45 * t)) * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .4)
def flutter(d=.7): t = tt(d); return filt(noise(d), [700, 3600], "band") * (.5 + .5 * np.sin(pi2 * np.cumsum(17 - 8 * t / d) / SR)) ** 3 * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .15)
def clank(): t = tt(.22); return sum(a * np.sin(pi2 * f * t) * np.exp(-t / q) for f, a, q in ((310, .6, .05), (740, .5, .035), (1480, .3, .025), (118, .9, .07))) + .5 * filt(noise(.22), [500, 3000], "band") * np.exp(-t / .015)
def horn2(d=.34): t = tt(d); return filt(np.tanh(2 * (np.sin(pi2 * 392 * t) + .8 * np.sin(pi2 * 494 * t))), 2400) * np.minimum(1, t / .015) * np.minimum(1, (d - t) / .05)
def engine(d): t = tt(d); return filt(np.sign(np.sin(pi2 * np.cumsum(46 + 6 * np.sin(pi2 * 3 * t)) / SR)), 340) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .3)
def lock(): t = tt(.35); return sum(a * np.sin(pi2 * f * t) * np.exp(-t / q) for f, a, q in ((880, .5, .05), (1720, .45, .035), (2900, .2, .02), (150, .9, .07))) + .6 * filt(noise(.35), [900, 5000], "band") * (np.exp(-t / .007) + .7 * np.exp(-((t - .07) / .006) ** 2))
def coin(f=2300): t = tt(.7); return sum(a * np.sin(pi2 * f * k * t) * np.exp(-t / q) for k, a, q in ((1, 1, .16), (1.53, .6, .11), (2.31, .4, .07))) * np.minimum(1, t / .001)
def water(d=1.4): t = tt(d); return filt(noise(d), [220, 1500], "band") * (.5 + .5 * np.sin(pi2 * 1.1 * t)) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .4)

def sub(f, d=.9): t = tt(d); return np.sin(pi2 * f * t) * np.exp(-t / .3) * np.minimum(1, t / .008)
def chord(fs, d, sp=.0): o = np.zeros(int(SR * (d + .4))); [o.__iadd__(np.pad(tine(f, d) * .5, (int(SR * i * .045 * (sp > 0)), len(o)))[:len(o)]) for i, f in enumerate(fs)]; return o

# ---- the opening: evening wind, a few notes ----
add(wind(start + .5), 0, .10)
for x, n in ((.04, 24), (.04 + 2 * p3, 28), (.04 + 3 * p3, 31), (.04 + 5 * p3, 28)):
    if x < W(1, 5): put(mus, tine(S(n)), x, .26, .2)
h = W(1, 5) - .10; add(flutter(.7), h + .22, .10); add(flap(), W(1, 11) - .42, .16)
# ---- the tune: four chords, 12 pulses each, two hands ----
low = [(0, 7, 12), (-1, 7, 14), (0, 9, 16), (2, 9, 17)]; high = [(24, 28, 31, 28), (23, 26, 31, 26), (24, 28, 33, 28), (26, 29, 33, 29)]; n = 0
calm = [(CUT(3, 3), CUT(3, 5)), (CUT(6, 8), CUT(7)), (CUT(8), CUT(8, 2)), (CUT(9, 8), D)]; soft = lambda t: any(a <= t < z for a, z in calm); hot = lambda t: CUT(2, 12) <= t < CUT(3) or CUT(4, 8) <= t < CUT(6)
while (t := start + n * p3) < D - .35:
    c4 = (n // 12) % 4; k = n % 12; q = soft(t); g = .55 if q else 1.
    if k % 3 != 1: put(mus, tine(S(high[c4][(k // 3 + (k % 3 == 2)) % 4] + (12 if hot(t) and k % 6 == 5 else 0))), t, .26 * g, .28)
    if k in (0, 4, 7, 9): put(mus, tine(S(low[c4][(0, 1, 2, 1)[(0, 4, 7, 9).index(k)]]), 1.3, .14), t, .40 * g, -.28)
    if not q:
        put(mus, hosho(), t, (.13, .05, .09)[k % 3], .15)
        if k in (0, 5, 6): put(mus, ngoma(88 if k == 0 else 104), t, .42 if k == 0 else .28)
        if k in (3, 9): put(mus, slap(), t, .20, -.2)
        if hot(t) and k in (2, 8, 11): put(mus, slap(330), t, .15, .3)
        if n % 48 == 0: put(mus, sub(S(-12 + low[c4][0] % 12)), t, .22)
    n += 1
holes(mus, ((W(2, 1) - .10, W(2, 1) + .35, .2), (W(3, 4) - .10, W(3, 4) + .35, .10), (W(4, 7) - .08, W(4, 7) + .35, .15), (W(5, 11) - .16, W(5, 11) + .30, .08), (W(6, 11) - .10, W(6, 11) + .40, .08), (W(7, 8), W(7, 10) - .04, .15), (W(9, 7), W(9, 8) - .02, .3), (W(9, 14) - .08, W(9, 14) + .35, .25)))

# ---- effects (soft noise never sits on the first letter of a word) ----
for l, j in ((1, 11), (3, 5), (7, 0)): add(whoosh(.34), CUT(l, j) - .38, .18, rng.uniform(-.3, .3))
for l, j in ((2, 0), (2, 2), (3, 0), (4, 0), (4, 8), (6, 0), (7, 8), (9, 0), (9, 8)): add(swell(.34), CUT(l, j) - .33, .17); add(pop(300), CUT(l, j) + .07, .10)
add(engine(1.4), CUT(1, 11) + .05, .09); add(horn2(.22), W(1, 13) - .06, .04); h = W(1, 14) + .22; add(thud(), h, .40)
add(tine(S(36)), W(2, 1) + .28, .14); [add(coin(2000 + 170 * i), CUT(2, 2) + .42 + i * .17, .045, (-1) ** i * .4) for i in range(5)]
hh = [W(2, 11), W(2, 13), W(2, 15)]; e = CUT(2, 8) + .06                       # the printing machine: each "chhaape" runs faster
while e < CUT(3) - .12:
    k = sum(e >= q for q in hh); near = any(-.03 < e - q < .16 for q in hh); add(clank(), e, .11 if near else .19, -.1); add(flap(), e + .05, .05 if near else .10, .3); e += (.27, .21, .14, .085)[k]
z = max(.5, W(3, 3) - CUT(3) - .22); [add(flap(), CUT(3) + z * (i + .5) / 9, .13, (-1) ** i * .4) for i in range(9)]; add(pop(420), W(3, 4) + .30, .22)
h = W(3, 7); [add(tock(420 + 26 * i), h + .30 + i * .075, .10) for i in range(9) if h + .30 + i * .075 < CUT(4) - .1]
add(ngoma(70, .6), W(4, 7), .5); add(bell(660), W(4, 7) + .28, .10)
for j, f in ((9, 392), (11, 494), (14, 659)): add(thud(), W(4, j) - .02, .34); add(tine(f * 2), W(4, j) + .30, .12)
for x in (CUT(5), W(5, 2), W(5, 4), W(5, 6)): add(flap(), x - .11, .22); add(tock(500), x - .02, .14)
h = W(5, 11); add(swell(.6), h - .66, .22); add(boom(1.4), h, .62); add(chord((S(12), S(16), S(19), S(24)), 1.6, .4), h + .02, .16); add(shimmer(.9), h + .55, .07)
add(flutter(.8), W(6, 6) - .55, .06); add(boom(1.0), W(6, 6) + .02, .24)
h = W(6, 11); add(lock(), h - .09, .30); add(boom(1.1), h + .02, .45); [add(coin(900 + 60 * i), CUT(6, 8) + .10 + i * .05, .03, -.5 + i * .12) for i in range(8)]
[add(flutter(.22), CUT(7) + .22 + i * .15, .05, (-1) ** i * .4) for i in range(8)]
[add(coin(2100 + 120 * i), W(7, 10) + .02 + i * .10, .13, -.5 + i * .33) for i in range(4)]
add(shimmer(1.0), CUT(8) + .1, .05); add(bell(784), W(8, 5) + .32, .10); add(tock(700), W(8, 9) + .22, .10)
z = max(.6, W(9, 4) - CUT(9)); [add(flap(), CUT(9) + z * (i + .5) / 7, .10, (-1) ** i * .4) for i in range(7)]; add(pop(360), W(9, 7) + .24, .20)
add(water(CUT(9, 12) - CUT(9, 8)), CUT(9, 8), .10); h = W(9, 14); add(chord((S(0), S(12), S(16), S(19)), 1.8, .5), h, .12); add(flutter(.7), h + .45, .07); add(tine(S(36)), h + .5, .12); add(swell(.45), D - .5, .12)
finish(mus, fx)
