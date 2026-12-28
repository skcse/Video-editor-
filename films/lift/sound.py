"""Soundtrack for the lift film: a ticking thriller (pulse, low strings), a saloon piano for 1854, a heartbeat, and the machinery.
python3 sound.py  -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
from soundkit import *
A = 73.42; S = lambda n: A * 2 ** (n / 12); b = 60 / 112; start = CUT(2)
# ---- instruments made for this film ----
def pulse(f, d=.24): t = tt(d); x = sum(((t * f * k + p) % 1 - .5) for k, p in ((1, 0), (1.007, .3), (.5, .6))); e = np.exp(-t / .07); return filt(np.tanh(1.2 * x), 1100) * e * np.minimum(1, t / .003)
def tick(f=2600): t = tt(.05); return np.sin(pi2 * f * t) * np.exp(-t / .005) + .5 * filt(noise(.05), 5000, "high") * np.exp(-t / .004)
def piano(f, d=.7): t = tt(d); x = sum(a * np.sin(pi2 * f * k * (1 + .0006 * k * k) * t + p) * np.exp(-t / (.55 / k ** .7)) for k, a, p in ((1, 1, 0), (2, .55, .4), (3, .32, 1), (4, .18, .2), (5, .12, .7), (7, .05, .3))); y = x + .55 * np.interp(t * 1.0045, t, x); return y * np.minimum(1, t / .002) * np.minimum(1, (d - t) / .08) + .10 * filt(noise(d), [900, 3600], "band") * np.exp(-t / .006)
def low(d): t = tt(d); return filt(sum(((t * A * k / 2 + r) % 1 - .5) for k, r in ((1, 0), (1.004, .4), (1.498, .7), (2.003, .2))), 420) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .5)
def twang(f=210, d=.9): t = tt(d); return (np.sin(pi2 * np.cumsum(f * (1 + .5 * np.exp(-t / .03) + .05 * np.sin(pi2 * 17 * t))) / SR) * np.exp(-t / .18) + .6 * np.sin(pi2 * f * 2.76 * t) * np.exp(-t / .07) + .8 * filt(noise(d), [900, 7000], "band") * np.exp(-t / .012))
def rush(d, lo=200, hi=2600): t = tt(d); u = t / d; x = noise(d); return (filt(x, [lo, lo * 4], "band") * (1 - u) + filt(x, [hi * .35, hi], "band") * u) * np.minimum(1, t / .12) * np.minimum(1, (d - t) / .12)
def screech(d=.7): t = tt(d); f = 1900 - 900 * t / d; return (filt(np.sign(np.sin(pi2 * np.cumsum(f + 60 * np.sin(pi2 * 43 * t)) / SR)), [900, 5200], "band") * .5 + filt(noise(d), [1500, 6000], "band")) * np.minimum(1, t / .02) * np.exp(-t / .28)
def slam(): t = tt(1.0); return np.tanh(2 * np.sin(pi2 * np.cumsum(54 * (1 + 2 * np.exp(-t / .02))) / SR) * np.exp(-t / .16)) + sum(a * np.sin(pi2 * f * t) * np.exp(-t / q) for f, a, q in ((233, .4, .22), (391, .3, .15), (612, .22, .1), (1040, .12, .06))) + .8 * filt(noise(1.), [250, 3600], "band") * np.exp(-t / .02)
def hum(d): t = tt(d); return (np.sin(pi2 * 98 * t) + .5 * np.sin(pi2 * 196 * t) + .2 * np.sin(pi2 * 294 * t)) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .2)
def heart(): t = tt(.42); f = lambda a: np.where(t > a, np.sin(pi2 * np.cumsum(52 * (1 + 1.1 * np.exp(-np.maximum(0, t - a) / .02))) / SR) * np.exp(-np.maximum(0, t - a) / .055), 0); return f(0) + .7 * f(.17)
def prop(d): t = tt(d); return filt(sum(np.sign(np.sin(pi2 * f * t)) for f in (62, 63.4, 124.6)), 520) * (.7 + .3 * np.sin(pi2 * 1.4 * t)) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .25)
def bellr(d): t = tt(d); return sum(a * np.sin(pi2 * f * t) for f, a in ((1046, 1), (1318, .7), (2637, .3), (3140, .2))) * (.35 + .65 * np.abs(np.sin(pi2 * 11 * t))) * np.minimum(1, t / .004) * np.exp(-t / .5)
def groan(d): t = tt(d); return filt(((np.cumsum(70 + 26 * np.sin(pi2 * .9 * t)) / SR) % 1 < .08) * rng.uniform(.5, 1, len(t)), [180, 1300], "band") * np.sin(np.pi * t / d) * 3

# ---- the opening: a hum, a groan, then nothing holds it ----
h = W(1, 3) + .06; add(hum(h + .05), 0, .10); add(groan(max(.5, h - .15)), .10, .10); [add(tick(), .05 + i * b / 2, .08) for i in range(int((h - .1) / (b / 2)))]
add(twang(230), h, .34); add(twang(180), h + .05, .20, -.4); add(boom(1.4), h + .02, .46); add(rush(1.1), W(1, 4) + .25, .13); [add(twang(300 - 30 * i, .4), h + .10 + .07 * i, .07, (-1) ** i * .5) for i in range(3)]
mus[:, :] += 0; put(mus, low(max(1., start - h)), h, .7)
# ---- the tune: a ticking pulse in D minor; 1854 gets a piano ----
bass_ = [0, 0, 0, 0, -4, -4, -4, -4, 3, 3, 3, 3, -2, -2, -2, -2]; arp = [0, 7, 12, 7, 15, 12, 7, 12]; n = 0; old0, old1 = CUT(5), CUT(7); dark0, dark1 = CUT(7, 8), CUT(8, 7); calm0, calm1 = CUT(8, 7), CUT(9)
while (t := start + n * b / 4) < D - .3:
    k = n % 16; bar = (n // 16) % 4; r = (0, -4, 3, -2)[bar]
    if old0 <= t < old1:                         # stride piano, a major key
        r = (3, 3, 8, 10)[bar]
        if k in (0, 8): put(mus, piano(S(r - (0 if k == 0 else 5)), .5), t, .62, -.2)
        if k in (4, 12): [put(mus, piano(S(r + 12 + j), .3), t, .24, .1) for j in (0, 4, 7)]
        if (m := {0: 28, 3: 26, 4: 28, 6: 31, 8: 33, 11: 31, 12: 28, 14: 24}.get(k)) is not None: put(mus, piano(S(m + r - 1 if bar else m + 2), .4), t, .30, .25)
        if k in (4, 12): put(mus, hat(), t, .07)
    elif calm0 <= t < calm1:
        if k in (0, 6, 12): put(mus, bell(S(r + 24 + (0, 0, 7)[(0, 6, 12).index(k)]), 1.6), t, .13)
        if k == 0: [put(mus, strings(S(r + j), b * 4.4, 700), t, .16, p) for j, p in ((0, 0), (7, -.3), (15, .3))]
    else:
        dk = dark0 <= t < dark1
        if n % 2 == 0: put(mus, pulse(S(r + (arp[(n // 2) % 8] if not dk else (0, 0, 1, 0)[(n // 2) % 4]))), t, .30 if not dk else .24, .2 * (-1) ** (n // 2))
        if k % 4 == 0: put(mus, tick(2600 if k % 8 == 0 else 2050), t, .13, .3)
        if k in (0, 8) and not dk: put(mus, kick(), t, .42)
        if k in (4, 12) and not dk: put(mus, clap(), t, .10)
        if k % 2 == 1 and not dk: put(mus, hat(.012), t, .05)
        if k == 0: put(mus, strings(S(r - 12), b * 4.2, 520), t, .34)
    n += 1
holes(mus, ((W(2, 3) - .06, W(2, 4) + .25, .4), (W(3, 4) - .06, W(3, 5) + .25, .08), (W(4, 11) - .30, W(4, 11) + .50, .03), (W(5, 18), W(6, 2) - .02, .10), (W(6, 2) - .03, W(6, 7) + .28, .42), (W(7, 6) - .16, W(7, 7) + .40, .05), (W(7, 17) - .1, W(7, 18) + .3, .2), (W(8, 6) + .30, W(8, 8) - .04, .15), (W(9, 11) + .25, D, .25)))

# ---- effects (soft noise never sits on the first letter of a word) ----
for l, j in ((2, 0), (3, 9), (5, 0), (7, 0), (8, 7), (9, 10)): add(swell(.34), CUT(l, j) - .33, .15); add(pop(300), CUT(l, j) + .07, .10)
for l, j in ((2, 10), (4, 0), (9, 0)): add(whoosh(.34), CUT(l, j) - .38, .16, rng.uniform(-.3, .3))
[add(tock(520 + 40 * i), W(2, 5) + .05 + i * .06, .10, -.5 + i * .14) for i in range(8)]; add(hum(1.2), W(2, 14), .06); add(groan(.6), W(2, 12) + .2, .06)
h = W(3, 4); [add(twang(150 + 28 * i, .6), h + .02 + i * .025, .13, -.6 + i * .17) for i in range(8)]; add(boom(1.3), h + .02, .40)
add(rush(max(.5, CUT(3, 9) - W(3, 8) - .16)), W(3, 8) + .16, .12)
h = W(3, 14); z = max(.4, h - CUT(3, 9)); q = 0.
while q < 1: add(tick(1500 + 700 * q), CUT(3, 9) + z * q, .09); q += .14 - .09 * q
add(clap(), h + .10, .22); add(slam(), h + .10, .22)
add(pop(520), W(4, 5) + .20, .18); h = W(4, 8); add(screech(.30), h + .05, .05); add(screech(.34), W(4, 10) + .12, .08); add(thud(), h + .20, .28)
h = W(4, 11) + .03; add(slam(), h, .52); add(boom(1.1), h, .30); add(ting(1320, 1.2), h + .45, .06)
add(creak(.7), W(5, 11) + .15, .09); h = W(5, 18) + .20; add(whoosh(.22), h - .24, .13); add(tock(260), h, .5); add(twang(170, .6), h + .02, .20); add(tock(190), h + .19, .42); add(thud(), h + .19, .30)
add(tock(210), W(6, 2) + .14, .13); add(ting(1568, 1.2), W(6, 7) + .30, .08); [add(clap(), W(6, 7) + .32 + i * .07 + rng.uniform(0, .03), .035, rng.uniform(-.7, .7)) for i in range(int(max(0, (CUT(7) - W(6, 7) - .34) / .07)))]
add(slam(), W(7, 6) + .02, .30); add(prop(max(1., W(7, 16) - W(7, 12) + .3)), W(7, 12) - .2, .10); add(boom(1.8), W(7, 16) + .20, .34)
h = W(7, 18); [add(twang(170 + 45 * i, .6), h + .02 + i * .03, .15, -.4 + .27 * i) for i in range(4)]
h = W(8, 4); e = W(8, 6) + .45; add(rush(max(.8, e - h - .2)), h + .20, .11); q = 0.
while h + .12 + (e - h - .12) * q < e - .03: add(tick(1700), h + .12 + (e - h - .12) * q, .07); q += .09 - .05 * q
[add(heart(), CUT(8, 7) + .10 + i * .46, .40) for i in range(int(max(1, (CUT(9) - CUT(8, 7)) / .46)))]
add(slam(), W(9, 2) + .02, .20); h = W(9, 8); add(thud(), h + .02, .16)
h = W(9, 11); add(tock(300), h - .02, .24); add(bellr(1.1), h + .24, .11); add(hum(max(.6, D - h - .7)), h + .65, .08); add(twang(260, .5), D - .42, .06)
finish(mus, fx)
