"""Soundtrack for the home loan short. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl, CT = F.A, F.Z, F.CUT; HAPPY, BLUES, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(0, SV), (0, SV), (5, SV), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "tick", LOW, 0), (CT(2), "walk", HAPPY, 0), (CT(3), "tense", LOW, 0), (CT(4), "tick", LOW, 0), (CT(5), "funk", BLUES, 0), (CT(6), "slap", HAPPY, 0), (CT(7), "walk", HAPPY, 0), (CT(8), "funk", BLUES, 0)])
B_ = lambda l, w, n=1, a=.08, z=.35, g=.25: (A(l, w, n) - a, A(l, w, n) + z, g)
holes(mus, [(F.TB - .25, F.TB + .30, .10), (A(1, "सोलह") - .1, Zl(1), .25), B_(2, "अस्सी", 1, .1, .7, .3), B_(2, "सत्तर", 1, .1, .7, .2), (A(3, "एक") - .1, A(3, "यानी") - .05, .15), B_(3, "ब्याज", 1, .1, .5, .15), B_(4, "सत्तर", 1, .1, .8, .3), B_(4, "सत्तावन", 1, .1, .9, .15), (A(4, "तेरह") - .1, Zl(4), .15), B_(5, "पूरी", 1, .1, .7, .3), B_(5, "पाँच", 1, .1, .8, .15), B_(6, "तेरह", 1, .1, .8, .2), B_(6, "सवा", 1, .1, 1.1, .2), (A(6, "साढ़े") - .15, Zl(6), .10), B_(7, "साल", 1, .1, .8, .2), B_(8, "फ़ोन", 1, .1, .5)])
def clank(f=900, d=.35): t = tt(d); return (sum(a * np.sin(pi2 * f * k * t) * np.exp(-t / q) for k, a, q in ((1, 1, .07), (1.47, .8, .05), (2.09, .7, .045), (2.83, .5, .03), (3.71, .4, .02))) + .6 * filt(noise(d), [1500, 7000], "band") * np.exp(-t / .012)) * np.minimum(1, t / .001)
for i, (t, kind, fn) in enumerate(F.SC[1:]): add(whoosh(.32), t - .38, .11, rng.uniform(-.3, .3)) if kind in ("left", "up") else add(swell(.32), t - .37, .10) if kind in ("zoom", "grow") else add(thud(), t - .05, .12)
P_ = lambda l, w, n=1, f=520, g=.12, d=.28: add(pop(f), A(l, w, n) + d, g)
# the lock breaks and the chains fall
TB = F.TB; add(whoosh(.45), TB - .50, .07); add(clank(520, .7), TB, .30); add(boom(1.5), TB, .34); add(kaching(), TB + .03, .10); [add(clank(rng.uniform(700, 1700), .2), TB + .10 + i * .055 + rng.uniform(0, .03), .060 * (1 - i / 16), rng.uniform(-.6, .6)) for i in range(14)]; add(chime(), Zl(1) + .02, .12)
P_(2, "लोन", 1, 560, .09); P_(2, "बीस", 1, 620, .09, .36); add(kaching(), Zl(2) + .02, .12)
add(whirr(max(.6, A(3, "एक") - CT(3) - .2)), CT(3) + .12, .020); add(boom(1.4), A(3, "यानी") - .20, .26); add(thud(), Zl(3) + .01, .24)
add(paper(.3), CT(4) + .03, .06); add(paper(.35), A(4, "सत्तावन") - .20, .10); add(thud(), A(4, "सत्तावन") + 1.02, .10); add(pop(420), A(4, "तेरह") + .44, .11)
add(sting(0) * .5, CT(5) + .05, .08); add(chime(), A(5, "एक", 2) - .30, .13); [add(tock(420 + 70 * i), A(5, "पाँच") + .34 + i * .07, .06) for i in range(5)]; add(ting(1760, .9), Zl(5) + .02, .11)
add(tock(300), A(6, "नहीं") + .28, .10); add(ting(1568, .8), A(6, "ख़त्म") + .36, .10); add(kaching(), Zl(6) + .02, .20); [add(coin(2100 + 120 * i), Zl(6) + .10 + i * .07, .05) for i in range(5)]
add(paper(.3), CT(7) + .05, .06); add(tock(260), A(7, "नहीं") + .26, .10); add(chime(), Zl(7) + .02, .15); add(paper(.5), Zl(7) + .10, .03)
P_(8, "बोनस", 1, 600, .10, .36); add(pop(500), Zl(8) + .02, .08); add(sting(0), Zl(8) + .14, .12)
finish(mus, fx)
