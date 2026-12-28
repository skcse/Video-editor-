"""Soundtrack for the ₹99 film: a sly pizzicato groove, coins, tags, a cash register.
python3 sound.py  -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
from soundkit import *
A = 49.; S = lambda n: A * 2 ** (n / 12); b = 60 / 112; start = CUT(2)
def mallet(f, d=.5): t = tt(d); return (np.sin(pi2 * f * t) * np.exp(-t / .13) + .35 * np.sin(pi2 * f * 3.93 * t) * np.exp(-t / .035) + .12 * np.sin(pi2 * f * 9.2 * t) * np.exp(-t / .012)) * np.minimum(1, t / .002)
def kaching():
    t = tt(1.4); x = np.zeros(len(t)); q = thud(); x[:len(q)] += q * .8
    for f, a in ((2093, .09), (2637, .09), (3136, .13)): k = int(a * SR); z = bell(f, 1.2); m = min(len(z), len(x) - k); x[k:k+m] += z[:m] * .5
    return x
def coins(n=9, d=.5):
    o = np.zeros(int(SR * (d + 1.)))
    for i in range(n): q = ting(rng.uniform(2300, 4200), .5); k = int(SR * d * rng.random() ** 1.3); o[k:k+len(q)] += q * rng.uniform(.3, 1)
    return o
def drumroll(d): t = tt(d); return filt(noise(d) * (.5 + .5 * np.sin(pi2 * 23 * t)), [180, 3200], "band") * np.linspace(.25, 1, len(t)) ** 1.5
def spin(d):                                     # a coin rolling round on glass, faster and lower as it falls
    t = tt(d); u = t / d; r = 7 + 34 * u ** 3; ph = np.cumsum(r) / SR; return filt(noise(d), [1800, 6000], "band") * (ph % 1 < .22) * (1 - .3 * u) * np.minimum(1, (1 - u) / .04) + .3 * np.sin(pi2 * 2600 * t) * (ph % 1 < .12) * (1 - u)

# opening: a drone, a heartbeat, a slow glint
for f, g in ((S(0), .5), (S(7), .3), (S(12), .22), (S(18), .10)): put(mus, strings(f, start + .8, 700), 0, g)
for q in np.arange(.05, start - .3, .62): put(mus, kick(), q, .30); put(mus, kick(), q + .2, .18)
# the groove: Gm - Eb - Cm - D
chords = [(0, 3, 7), (-4, 0, 3), (5, 8, 12), (-5, -1, 2)]; riff = [12, None, None, 15, None, 19, None, 18, None, 15, 12, None, 14, None, 11, None]; echo = [None, 24, None, None, 27, None, 24, None, None, 22, None, 24, None, None, 23, None]; k = 0; t = start
calm = [(CUT(3, 5), CUT(3, 8)), (CUT(6, 5), CUT(7)), (CUT(8), CUT(8, 8)), (CUT(10), CUT(11)), (CUT(12), D)]; low = lambda t: any(x <= t < y for x, y in calm)
while t < D - .3:
    ch = chords[(k // 16) % 4]; s = k % 16; q = low(t); sw = .018 * (s % 2)                   # a little swing
    if s == 0:
        for i, n in enumerate(ch): put(mus, strings(S(n + 12), b * 4 + .7, 900 if q else 1300), t, .10, (-.4, 0, .4)[i])
        put(mus, strings(S(ch[0]), b * 4 + .6, 450), t, .18)
    if s % 4 == 2: put(mus, tock(2300), t, .05, .3 * (-1) ** (s // 4))
    if not q:
        if s in (0, 7, 10): put(mus, kick(), t + sw, .50)
        if s in (4, 12): put(mus, clap(), t, .12)
        put(mus, hat(.012 if s % 4 else .028), t + sw, .045 if s % 2 == 0 else .025, .25)
        if s in (0, 3, 7, 10, 14): put(mus, bass(S(ch[0] + (12 if s == 14 else 0))), t + sw, .34)
        if riff[s] is not None: put(mus, mute(S(riff[s] + 12)), t + sw, .24, -.3 if s % 3 else .3)
        if echo[s] is not None: put(mus, mallet(S(echo[s] + 12)), t + sw, .10, .4 if s % 2 else -.4)
    elif s in (0, 8): put(mus, kick(), t, .26)
    k += 1; t = start + k * b / 4
holes(mus, ((W(3, 7) - .16, W(3, 7) + .45, .05), (W(3, 8) - .25, W(3, 8), .2), (W(4) - .12, W(4) + .35, .08), (W(5, 8) - .15, W(5, 8) + .3, .08), (W(5, 13) - .15, W(5, 13) + .3, .08), (W(7, 5) - .1, W(7, 5) + .35, .12), (W(7, 18) - .12, W(7, 18) + .4, .1), (W(9, 18) - .08, W(9, 18) + .35, .1), (W(10, 5) - .1, W(10, 5) + .35, .1)))

a1, a2 = CUT(1, 5), CUT(1, 12)
add(boom(), .0, .45); add(shimmer(.6), .1, .12); add(boom(), W(1, 2) - .05, .5); add(whoosh(.5), a1 - .28, .26); sp = (a2 - a1) * .92; add(spin(sp), a1, .22); add(ting(2350), a1 + sp - .02, .25); add(thud(), a1 + sp, .35)
for i, d in enumerate((.02, .16, .34)): add(thud(), a2 + d, .45); add(tock(700 + 200 * i), a2 + d, .25)
add(boom(1.4), W(1, 13) - .04, .6)
for l, j in ((2, 0), (9, 0)): add(chalk(.42), CUT(l, j), .20); add(shimmer(.5), CUT(l, j) + .42, .16); add(whoosh(.5), CUT(l, j) + .38, .16)
for l, j in ((2, 5), (5, 0), (5, 9), (7, 7), (7, 19), (9, 15), (12, 0)): add(whoosh(.44), CUT(l, j) - .24, .30, rng.uniform(-.3, .3))
for l, j in ((4, 0), (6, 0), (7, 0), (7, 16), (10, 0), (11, 0)): add(swell(.42), CUT(l, j) - .26, .26); add(pop(300), CUT(l, j) + .10, .12)
for l, j in ((3, 0), (8, 0)): add(whoosh(.5, 200, 3000), CUT(l, j) - .30, .34)
for i in range(3): add(flap(), CUT(2, 5) + .05 + i * .14, .22, (0, -.4, .4)[i])
for i, j in enumerate((10, 11, 13)): add(pop(460 + 90 * i), W(2, j) - .06, .30, (-.5, 0, .5)[i]); add(flap(), W(2, j), .25, (-.5, 0, .5)[i])
add(drumroll(max(.4, W(3, 5) - W(3, 0) - .1)), W(3, 0), .10); add(boom(1.0), W(3, 7), .75); add(thud(), W(3, 7), .5); add(swell(.4), W(3, 8) - .42, .25); add(kaching(), W(3, 8), .38); add(boom(), W(3, 8), .5); add(shimmer(.7), W(3, 8) + .15, .20)
for i in range(10): add(tock(1400 + 110 * i), W(3, 8) + i * .045, .08)
add(boom(1.), W(4), .5); add(pop(420), W(4, 2) - .05, .22); add(chalk(.8), W(4, 5) - .10, .14); [add(tock(1300 + 150 * i), W(4, 5) - .05 + i * .19, .13) for i in range(4)]
for h in (W(5, 8), W(5, 13)): add(whoosh(.5, 200, 1600), h - .50, .2); add(thud(), h, .9); add(boom(1.), h, .55)
add(ting(2350), W(6, 2), .28); add(swell(.9), W(6, 8) - .85, .28); add(boom(1.8), W(6, 9), .75)
add(ting(2900), W(7, 2) - .05, .2); add(pop(260), W(7, 2) + .36, .32); add(whoosh(.4, 300, 2400), W(7, 2) + .40, .14); add(boom(1.), W(7, 5), .6); add(thud(), W(7, 5), .5)
for d in (0, .12): add(flap(), W(7, 11) + d, .30); add(tock(1200), W(7, 11) + d + .24, .28)
for i in range(12): add(tock(1900), CUT(7, 16) + .1 + i * .055, .06)
t = tt(.6); add(np.sin(pi2 * np.cumsum(520 * np.exp(-t / .32)) / SR) * np.minimum(1, (.6 - t) / .1), W(7, 18) - .15, .13); add(thud(), W(7, 18) + .12, .5); add(pop(520), W(7, 20) - .05, .3); add(ting(1900), W(7, 22), .2)
add(shimmer(.7), CUT(8) + .15, .14); add(thud(), W(8, 8) - .05, .45); add(ting(1700), W(8, 8), .2); add(pop(520), W(8, 12) - .1, .3); add(boom(1.), W(8, 15), .5); add(whoosh(.45), W(8, 15) + .22, .22)
for i in range(6): add(tock(1500 + 60 * i), W(9, 6) - .05 + i * .07, .13)
add(ting(2600), W(9, 9) - .08, .22); add(kaching(), W(9, 12) - .06, .50); add(coins(), W(9, 12) + .10, .20); add(paper(.5), W(9, 16) - .1, .24); add(whoosh(.35, 300, 2600), W(9, 17), .16); add(thud(), W(9, 18), .8); add(boom(.9), W(9, 18), .5); add(bell(2093), W(9, 18) + .22, .22)
add(paper(.5), CUT(10) + .05, .22); add(whoosh(.8, 200, 1200), W(10, 3) - .1, .12); add(thud(), W(10, 5), .85); add(boom(.9), W(10, 5), .4)
add(flap(), CUT(11) + .1, .25); add(ting(2600), W(11, 3) - .1, .24); add(whoosh(.5), W(11, 5) - .1, .22); add(kaching(), W(11, 5) + .28, .28)
add(thud(), CUT(12) + .10, .45); add(ting(2900), W(12, 1) - .05, .2); add(ting(2100), W(12, 3), .26); add(pop(230), W(12, 3), .35)
for i in range(9): add(flap(), W(12, 5) - .1 + i * .11, .24, (-1) ** i * .4)
add(boom(1.4), W(12, 6), .6); add(pop(560), E(12) + .18, .34); add(ting(2350), E(12) + .25, .26); add(ting(2960), E(12) + .34, .12)
finish(mus, fx)
