"""Soundtrack made from scratch (no samples): low strings, a clock-like pulse, deep drums, gold and paper sounds; mixed under the voice.
python3 sound.py  -> audio/mix.wav"""
from soundkit import *

A = 55.; S = lambda n: A * 2 ** (n / 12); b = 60 / 104; start = CUT(2)
# opening: only a drone, a heartbeat and a clock
for f, g in ((S(0), .5), (S(7), .3), (S(12), .22), (S(15), .13)): put(mus, strings(f, start + .8, 700), 0, g)
for q in np.arange(.05, start - .3, .62): put(mus, kick(), q, .30); put(mus, kick(), q + .2, .18)
# then the groove. Am - F - C - G, two bars each
chords = [(0, 3, 7), (-4, 0, 3), (3, 7, 10), (-2, 2, 5)]; k = 0; t = start
calm = [(CUT(3, 2), CUT(3, 4) + .1), (CUT(5), CUT(5, 5)), (CUT(9), W(9, 8)), (CUT(12), CUT(12, 7)), (CUT(14), D)]; low = lambda t: any(x <= t < y for x, y in calm); riff = [12, None, 12, 15, None, 12, 19, None, 17, None, 15, 12, None, 15, 14, None]
while t < D - .3:
    bar = k // 16; ch = chords[(bar // 1) % 4]; s = k % 16; q = low(t)
    if s == 0:
        for i, n in enumerate(ch): put(mus, strings(S(n + 12), b * 4 + .7, 1000 if q else 1500), t, .13, (-.4, 0, .4)[i])
        put(mus, strings(S(ch[0]), b * 4 + .6, 500), t, .22)
    if s % 4 == 0: put(mus, tock(1700 if s % 8 else 2100), t, .055, .3 * (-1) ** (s // 4))
    if not q:
        if s in (0, 6, 10): put(mus, kick(), t, .50)
        if s in (4, 12): put(mus, clap(), t, .11)
        if s % 2 == 0: put(mus, hat(.014 if s % 4 else .03), t, .055, .25)
        if s in (0, 3, 6, 10, 13): put(mus, bass(S(ch[0])), t, .34)
        m = riff[s]
        if m is not None: put(mus, mute(S(m + 12 + (ch[0] if ch[0] in (0,) else 0))), t, .24, -.3 if s % 3 else .3)
    elif s == 0: put(mus, kick(), t, .3)
    k += 1; t = start + k * b / 4
gate = np.ones(N)                                 # holes in the music, so the big words land in silence
for a, z, g in ((W(3, 3) - .14, W(3, 3) + .5, .06), (W(5, 3) - .1, W(5, 3) + .3, .15), (W(6, 8) - .05, W(6, 9), .35), (W(9, 8) - .22, W(9, 8) + .1, .08), (W(12, 6) - .12, W(12, 6) + .35, .08), (W(12, 12) - .15, W(12, 12) + .05, .2)): gate[int(a*SR):int(z*SR)] = g
k = int(.035*SR); h = np.hanning(2*k+1); mus *= np.convolve(np.pad(gate, (k, k), "edge"), h / h.sum(), "valid")[:N]

door = CUT(1, 8) + .78 * (start - CUT(1, 8))
add(boom(), .0, .5); add(swell(1.0), W(1, 3) - 1.0, .22); add(boom(), W(1, 3) - .05, .5); add(creak(door - CUT(1, 8) - .05), CUT(1, 8), .20); add(thud(), door, .75); add(boom(1.3), door, .6); add(tock(900), door + .10, .3)
for l, j in ((2, 0), (10, 0)): add(chalk(.42), CUT(l, j), .20); add(shimmer(.5), CUT(l, j) + .42, .16); add(whoosh(.5), CUT(l, j) + .38, .16)
for l, j in ((2, 5), (3, 0), (5, 0), (5, 11), (6, 6), (9, 0), (13, 0), (14, 0)): add(whoosh(.44), CUT(l, j) - .24, .30, rng.uniform(-.3, .3))
for l, j in ((2, 12), (4, 0), (5, 5), (6, 0), (7, 0), (7, 5), (8, 0), (10, 6), (11, 0), (12, 0)): add(swell(.42), CUT(l, j) - .26, .26); add(pop(300), CUT(l, j) + .10, .12)
for l, j in ((2, 7), (3, 7), (12, 7)): add(whoosh(.5, 200, 3000), CUT(l, j) - .30, .34)
for i in range(16): add(tock(1400 + 40 * i), W(2, 1) - .1 + (i / 16) ** 1.5 * .75, .08)
add(ring(.55), CUT(2, 7) + .08, .20); add(ring(.5), W(2, 11) - .02, .16); add(pop(480), W(2, 14), .3); add(flap(), W(2, 14) + .12, .3)
for n in range(5): add(flap(), W(3, 1) - .10 + n * .13, .26, -.5 + n * .25); add(thud(), W(3, 6) - .02 + n * .075, .22, -.5 + n * .25)
add(boom(1.0), W(3, 3), .75); add(thud(), W(3, 8) + .05, .85); add(ting(1500), W(3, 8) + .06, .16)
add(boom(1.2), W(4, 3), .3); add(dissolve(), W(5, 3), .42)
for i in range(18): add(tock(2600 + 300 * (i % 3)), CUT(5, 5) + .15 + i * .14, .045, rng.uniform(-.5, .5))
for j in (13, 14): add(pop(620), W(5, j) - .1, .24); [add(tock(1500), W(5, j) + i * .25, .12) for i in range(3)]
add(ting(2100), W(6, 4), .26); t = tt(2.6); add(filt(noise(2.6), [90, 600], "band") * (1 + .3 * np.sin(pi2 * 21 * t)) * np.sin(np.pi * np.minimum(1, t / 2.6)) ** .7, CUT(6, 6), .20)
a, z = W(7, 2) - .1, W(7, 4) + .12
for i in range(7): add(ting(2300 + 60 * i, .3), a + (z - a) * i / 7, .10)
add(ting(2350), z, .30); add(ting(2960), z + .08, .14); add(thud(), W(7, 6) + .02, .30); add(whoosh(.7, 300, 2200), W(7, 8) - .05, .2)
for l, j in ((8, 3), (8, 8)): add(whoosh(.24, 300, 2600), W(l, j) - .22, .2); add(thud(), W(l, j) + .04, .9); add(boom(.9), W(l, j) + .04, .4)
add(whoosh(.6, 200, 1600), W(9, 1) - .1, .18); add(thud(), W(9, 8) + .18, .5); add(boom(), W(9, 8) + .1, .5)
for i in range(14): add(tock(1500 + 70 * i), W(9, 8) + i * .04, .09)
for i in range(6): add(pop(420 + 60 * i), W(10, 7) - .05 + i * .11, .18, (-.5, .5)[i % 2])
add(ring(.6), CUT(10, 6) + .1, .10); add(ting(1900), W(10, 12) + .42, .24)
for i in range(24): add(tock(3000), W(10, 12) + .4 + i * .06, .035)
add(shimmer(.6), CUT(11) + .1, .15); add(pop(540), W(11, 8) - .1, .3); add(ting(2600), W(11, 8), .12)
add(boom(1.0), W(12, 6), .7); [add(ting(1700 * 1.12 ** i, .9), W(12, j) - .02, .17, (-.4, .4)[i % 2]) or add(pop(380 * 1.12 ** i), W(12, j) - .06, .22) for i, j in enumerate((7, 8, 9, 11))]; add(boom(), W(12, 12), .6); add(shimmer(.5), W(12, 12), .14)
add(paper(.8), CUT(13), .3); add(chalk(.3), W(13, 5) - .05, .14); add(chalk(.3), W(13, 8) - .05, .14)
for n in range(5): add(thud(), CUT(14) + .2 + n * .07, .24, -.4 + n * .2)
add(pop(560), E(14) + .18, .34); add(ting(2350), E(14) + .25, .26); add(ting(2960), E(14) + .34, .12)
finish(mus, fx)
