"""Soundtrack for the EV short. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl, CT = F.A, F.Z, F.CUT; HAPPY, BLUES, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(0, SV), (0, SV), (5, SV), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "tick", LOW, 0), (CT(3), "funk", BLUES, 0), (CT(5), "slap", HAPPY, 0), (CT(6), "tense", LOW, 0), (CT(7), "slap", HAPPY, 0), (CT(8), "funk", BLUES, 0)])
B_ = lambda l, w, n=1, a=.08, z=.35, g=.25: (A(l, w, n) - a, A(l, w, n) + z, g)
holes(mus, [B_(1, "तीन", 1, .1, .8, .3), (A(1, "सस्ती") - .2, Zl(1), .12), (A(2, "ग्यारह") - .1, Zl(2), .35), B_(3, "पचहत्तर", 1, .1, .8, .3), B_(4, "पाँच", 1, .1, .9, .2), B_(4, "नब्बे", 1, .15, .9, .12), (A(5, "एक") - .15, A(5, "बेंगलुरु") - .1, .15), (A(5, "डेढ़") - .15, Zl(5), .12), (CT(6), Zl(6), .15), B_(7, "बारह", 1, .1, 1.2, .3), B_(7, "ई", 1, .1, .6, .2), B_(7, "सात", 1, .1, .9, .3), B_(7, "बेस्ट", 1, .1, .5), B_(8, "शहर", 1, .1, .5)])
for i, (t, kind, fn) in enumerate(F.SC[1:]): add(whoosh(.32), t - .38, .11, rng.uniform(-.3, .3)) if kind in ("left", "up") else add(swell(.32), t - .37, .10) if kind in ("zoom", "grow") else add(thud(), t - .05, .12)
P_ = lambda l, w, n=1, f=520, g=.12, d=.28: add(pop(f), A(l, w, n) + d, g)
def hum(d): t = tt(d); return (np.sin(pi2 * 110 * t) + .35 * np.sin(pi2 * 220.6 * t) + .15 * np.sin(pi2 * 331 * t)) * (.7 + .3 * np.sin(pi2 * 1.1 * t)) * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .4)
def evdrive(d): t = tt(d); f = 160 + 340 * np.minimum(1, t / d * 1.3); return np.sin(pi2 * np.cumsum(f) / SR) * .5 + .35 * np.sin(pi2 * np.cumsum(f * 1.5) / SR) * np.minimum(1, t / .2) + .25 * filt(noise(d), [200, 1400], "band")
def pour(d): t = tt(d); return filt(noise(d), [500, 2600], "band") * (.6 + .4 * np.sin(pi2 * 11 * t)) * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .2)
add(hum(CT(2) - .1), .02, .030); add(chime(), .02, .07); add(boom(1.4), Zl(1) - .02, .28); [add(pop(480 + 60 * i), A(2, w, n) - .10, .10) for i, (w, n) in enumerate((("ग्यारह", 1), ("तेरह", 1), ("ग्यारह", 2), ("पंद्रह", 1)))]
d = CT(4) - CT(3) - .1; e = evdrive(d); e *= np.minimum(1, tt(d) / .15) * np.minimum(1, (d - tt(d)) / .4); add(e, CT(3) + .02, .030); [add(tock(1800), A(3, "पचहत्तर") + .2 + i * .07, .05) for i in range(int(max(4, (Zl(3) - A(3, "पचहत्तर") - .2) / .07)))]
add(pour(max(.8, A(4, "और") - CT(4) - .5)), CT(4) + .2, .022); add(kaching(), A(4, "ऊपर") + .34, .12); add(hum(max(.8, Zl(4) - A(4, "और"))), A(4, "और") + .1, .025); add(chime(), Zl(4) + .02, .15)
[add(tock(300 + 60 * i), CT(5) + .10 + i * .22, .12) for i in range(3)]; add(paper(.3), A(5, "जोड़ो") + .30, .05); add(chime(), A(5, "बेंगलुरु") - .34, .14); add(chime(), Zl(5) + .02, .16); add(boom(1.3), A(6, "रुको") + .22, .34); add(thud(), Zl(6) - .04, .28)
add(ting(1976, .8), A(7, "है") + .16, .08); P_(7, "ई", 1, 660, .12, .30); P_(7, "सात", 1, 420, .11, .34); add(ting(1568, .9), Zl(7) + .02, .10); P_(8, "शहर", 1, 600, .12, .32); add(pop(560), Zl(8) + .10, .14)
finish(mus, fx)
