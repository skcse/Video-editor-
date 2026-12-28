"""Soundtrack for the temple-vault film: a low drone, hand drums, a plucked string, iron doors, gold.
python3 sound.py  -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
from soundkit import *
A = 55.; S = lambda n: A * 2 ** (n / 12); b = 60 / 96; start = CUT(2)
# ---- instruments made for this film ----
def drum(f=92, d=.42, bend=.5, slap=.35): t = tt(d); return np.tanh(1.6 * np.sin(pi2 * np.cumsum(f * (1 + bend * np.exp(-t / .03))) / SR) * np.exp(-t / .13)) + slap * filt(noise(d), [900, 4200], "band") * np.exp(-t / .012)
def rim(f=410): t = tt(.2); return (np.sin(pi2 * f * t) + .5 * np.sin(pi2 * f * 2.1 * t) + .3 * np.sin(pi2 * f * 3.2 * t)) * np.exp(-t / .045) + .3 * filt(noise(.2), [2000, 7000], "band") * np.exp(-t / .006)
def pluck(f, d=1.5, g=.4966): n = int(SR * d); q = int(SR / f - .5); x = np.zeros(n); x[:q] = filt(rng.uniform(-1, 1, q), 4200); a = np.zeros(q + 2); a[0] = 1; a[q] = a[q+1] = -g; return lfilter([1], a, x) * np.minimum(1, tt(d) / .002) * np.minimum(1, (d - tt(d)) / .2)
def tanpura(d):                                  # four strings, over and over
    o = np.zeros(int(SR * (d + 2.6))); t = 0; k = 0
    while t < d: q = pluck(S((7, 12, 12, 0)[k % 4] + 12), 2.5, .4992); i = int(t * SR); o[i:i+len(q)] += q; t += .62; k += 1
    return filt(o, 2600)
def temple(d=3.2): t = tt(d); return sum(a * np.sin(pi2 * f * t) * np.exp(-t / q) for f, a, q in ((523, .6, 1.3), (1052, .4, .9), (1398, .3, .7), (2110, .2, .4), (2790, .12, .3))) * np.minimum(1, t / .002)
def iron(d=1.4): t = tt(d); return sum(a * np.sin(pi2 * f * t + i) * np.exp(-t / q) for i, (f, a, q) in enumerate(((143, .8, .35), (227, .6, .28), (391, .5, .22), (618, .35, .15), (1043, .25, .1)))) + filt(noise(d), [150, 1800], "band") * np.exp(-t / .05)
def drag(d): t = tt(d); u = t / d; return filt(noise(d), [70, 520], "band") * (.6 + .4 * np.sin(pi2 * 17 * t)) * np.sin(np.pi * u ** .7) + creak(d) * .5
def coins(n=12, d=.6):
    o = np.zeros(int(SR * (d + 1.)))
    for i in range(n): q = ting(rng.uniform(2300, 4300), .5); k = int(SR * d * rng.random() ** 1.2); o[k:k+len(q)] += q * rng.uniform(.3, 1)
    return o
def wind(d): t = tt(d); return filt(noise(d), [220, 760], "band") * (.6 + .4 * np.sin(pi2 * .7 * t + 1)) * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .3)
def hiss(d=.8): t = tt(d); return filt(noise(d), 4200, "high") * np.sin(np.pi * t / d) ** .7
def steps(d): o = np.zeros(int(SR * (d + .5))); [o.__setitem__(slice(k := int(x * SR), k + len(q := thud())), o[k:k+len(q)] + q * .8) for x in np.arange(.05, d, .52)]; return o

# ---- the opening: a passage, gold, then nothing ----
a1, a2 = CUT(1, 6), CUT(1, 11)
for f, g in ((S(-12), .6), (S(0), .5), (S(1), .10)): put(mus, strings(f * 1., start + .8, 420), 0, g)
put(mus, tanpura(a2 - .1), 0, .16); put(mus, wind(start - a2 + .6), a2 - .05, .9)
add(steps(a1 - .1), .05, .26); add(temple(), .02, .20); add(whoosh(.5, 200, 2600), a1 - .28, .30); add(coins(26, 1.1), a1, .20); add(shimmer(.9), a1 + .1, .16); add(boom(), a1, .5); add(boom(1.8), a2, .55); add(whoosh(.6, 150, 1200), a2 - .30, .28); add(ting(1500), W(1, 13) + .1, .10)
# ---- the groove: D-less A phrygian, hand drums and a plucked line ----
riff = [12, None, 13, 12, None, 16, None, 13, 12, None, 10, None, 12, None, 7, None, 12, None, 13, 16, None, 17, None, 16, 13, None, 12, None, 10, None, 12, None]; roots = [0, 0, 1, 0]; k = 0; t = start
calm = [(CUT(2, 13), CUT(3)), (CUT(5), CUT(5, 7)), (CUT(6, 6), CUT(7)), (CUT(8), CUT(8, 3)), (CUT(9), D)]; low = lambda t: any(x <= t < y for x, y in calm)
while t < D - .2:
    s = k % 16; q = low(t); r = roots[(k // 16) % 4]
    if s == 0: put(mus, strings(S(r), b * 4 + .7, 520), t, .26); put(mus, strings(S(r + 7), b * 4 + .7, 700), t, .13, -.3); put(mus, strings(S(r + 12 + (4 if r == 0 else 0)), b * 4 + .7, 900), t, .08, .3)
    if s % 8 == 0: put(mus, tanpura(b * 2), t, .07)
    if not q:
        if s in (0, 6, 10): put(mus, drum(78), t, .60)
        if s in (3, 8, 13): put(mus, drum(128, .3, .25), t, .28, .2)
        if s in (2, 4, 7, 11, 12, 14, 15): put(mus, rim(430 if s % 2 else 380), t, .12 if s in (4, 12) else .07, -.3)
        if riff[k % 32] is not None: put(mus, pluck(S(riff[k % 32] + 12)), t, .20, .15)
        if s in (0, 8): put(mus, kick(), t, .34)
    else:
        if s in (0, 8): put(mus, kick(), t, .30)
        if s == 12: put(mus, drum(70), t, .22)
    k += 1; t = start + k * b / 4
holes(mus, ((W(2, 9) - .14, W(2, 9) + .35, .15), (W(3, 0), W(3, 1) - .05, .2), (W(5, 6) - .12, W(5, 6) + .4, .1), (W(5, 18) - .12, W(5, 18) + .45, .08), (W(6, 13) - .1, W(6, 13) + .5, .12), (W(7, 2) - .15, W(7, 2) + .4, .08), (W(8, 2) - .14, W(8, 2) + .4, .08), (W(9, 14) - .12, W(9, 14) + .3, .15)))

# ---- effects ----
for l, j in ((2, 4), (3, 4), (3, 5), (4, 4), (7, 4), (8, 3)): add(whoosh(.44), CUT(l, j) - .24, .28, rng.uniform(-.3, .3))
add(whoosh(.36), CUT(5, 11) - .42, .16)          # ends before "Taala", or its T sounds like an S
for l, j in ((2, 0), (3, 0), (4, 0), (5, 7), (6, 12), (7, 0), (8, 0)): add(swell(.42), CUT(l, j) - .26, .26); add(pop(300), CUT(l, j) + .10, .12)
for l, j in ((2, 13), (5, 0), (6, 6), (7, 13), (9, 0)): add(whoosh(.5, 200, 3000), CUT(l, j) - .30, .32)
add(chalk(.42), CUT(6), .20); add(shimmer(.5), CUT(6) + .42, .14)
add(temple(), CUT(2) + .05, .24); h = W(2, 9); add(thud(), h, .85); add(tock(420), h, .5); add(boom(.9), h, .45); add(thud(), h + .16, .22)
o = W(2, 14); add(drag(.7), o - .42, .24); add(iron(), o + .42, .22); add(shimmer(1.), o + .36, .20); add(boom(1.5), o - .04, .26)
h = W(3, 1); add(coins(40, 1.3), h - .1, .34); add(thud(), h, .3); add(shimmer(.9), CUT(3, 4) + .02, .26); add(bell(1568), W(3, 4), .14)
d = W(3, 11) + .2 - CUT(3, 5); [add(ting(1100 + 90 * (i % 5), .4), CUT(3, 5) + d * (i / 18) ** .9, .09, .3 * (-1) ** i) for i in range(18)]; add(iron(.9), W(3, 11) + .16, .30)
[add(tock(1100 + 90 * i), W(4, 1) - .03 + i * (W(4, 3) - W(4, 1) + .1) / 12, .13) for i in range(13)]; add(boom(1.4), W(4, 3) + .08, .6); add(temple(2.), W(4, 3) + .08, .14)
add(coins(34, .7), W(4, 7) - .1, .26); [add(paper(.35), W(4, 9) - .12 + i * .1, .26) for i in range(3)]; add(boom(1.), W(4, 9), .4)
[add(iron(.7), CUT(5) - .06 + i * .08, .14, (i % 3 - 1) * .4) for i in range(5)]; add(boom(1.8), W(5, 6), .7); add(iron(1.8), W(5, 6), .28)
for x, g in ((W(5, 8), .3), (W(5, 9) + .12, .35), (W(5, 10), .75)): add(iron(), x, g); add(thud(), x, g * .8)
add(drag(.5), W(5, 9), .24); [add(ting(700 + 120 * i, .3), W(5, 13) + .1 + i * .13, .10) for i in range(4)]; add(iron(.8), E(5, 11) + .12, .12); h = W(5, 18); add(thud(), h, .95); add(boom(1.1), h, .65)
add(hiss(.9), W(6, 2) - .05, .16); add(hiss(.7), W(6, 3) + .2, .10); [add(ting(3200 + 200 * i, .5), W(6, 2) + i * .06, .04) for i in range(5)]
add(temple(), W(6, 9) - .04, .32); [add(bell(262 * 2 ** (n / 12), 1.8), W(6, 9) + i * .29, .10) for i, n in enumerate((0, 1, 0, 7))]
add(whoosh(.7, 200, 1300), CUT(6, 12) + .1, .12); add(dissolve(1.1), W(6, 13), .30); add(thud(), W(6, 13), .4)
h = W(7, 2); add(boom(1.6), h, .8); add(thud(), h, .7); add(shimmer(.6), h + .05, .16)
add(paper(.6), CUT(7, 4) + .05, .26); [add(chalk(.25), x, .16) for x in (W(7, 9), W(7, 9) + .22, W(7, 11), W(7, 11) + .22)]; [add(thud(), x, .3) for x in (W(7, 9) + .25, W(7, 11) + .25)]
L = max(.2, (W(7, 16) - CUT(7, 13)) / 3); [(add(drag(L * .8), CUT(7, 13) + i * L, .22), add(iron(.6), CUT(7, 13) + (i + .98) * L - .05, .34)) for i in range(3)]; h = W(7, 16); add(drag(.6), h - .08, .4); add(iron(1.6), h + .3, .4); add(boom(1.5), h, .6)
add(bell(1318), CUT(8) + .1, .16); h = W(8, 2); add(thud(), h, .9); add(boom(1.), h, .55)
add(pop(420), W(8, 4) + .1, .26); add(pop(260), W(8, 6), .26); add(iron(.6), W(8, 6), .22)
x, y, z = CUT(9, 5), CUT(9, 8), CUT(9, 11); add(iron(1.8), W(9, 3), .30); add(coins(24, .8), x, .18); add(shimmer(.8), x + .05, .14); put(mus, wind(z - y + .4), y, .8); add(boom(1.6), y, .45); add(boom(1.8), z, .5); add(temple(), W(9, 14), .24); add(pop(520), E(9) + .14, .26); add(swell(.6), D - .62, .16)
finish(mus, fx)
