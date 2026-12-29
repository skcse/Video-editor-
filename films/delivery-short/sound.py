"""Soundtrack for the ₹79 short. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl, CT = F.A, F.Z, F.CUT; HAPPY, BLUES, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(0, SV), (0, SV), (5, SV), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "tick", LOW, 0), (CT(4), "slap", HAPPY, 0), (CT(6), "funk", BLUES, 0), (CT(8), "slap", HAPPY, 0)])
B_ = lambda l, w, n=1, a=.08, z=.35, g=.25: (A(l, w, n) - a, A(l, w, n) + z, g)
holes(mus, [(A(1, "सेवेंटी") - .15, Zl(1), .12), (A(2, "तीन") - .1, A(2, "तीन") + .8, .35), (A(2, "बहत्तर") - .2, Zl(2), .12), (A(3, "एक", 2) - .35, Zl(3), .08), B_(4, "क्यों", 1, .2, .6, .1), B_(5, "नहीं", 1, .1, .4), (A(5, "आदत") - .15, Zl(5), .2), B_(6, "धनिया", 1, .1, .5), B_(6, "पैसे", 1, .1, .6), (A(7, "सोलह") - .1, Zl(7), .25), B_(8, "पचास", 1, .1, .5), B_(8, "मँगाओगे", 1, .1, .6)])
for i, (t, kind, fn) in enumerate(F.SC[1:]): add(whoosh(.32), t - .38, .11, rng.uniform(-.3, .3)) if kind in ("left", "up") else add(swell(.32), t - .37, .10)
P_ = lambda l, w, n=1, f=520, g=.12, d=.28: add(pop(f), A(l, w, n) + d, g)
def dingdong(): o = np.zeros(int(SR * 2.0)); [o.__iadd__(np.pad(bell(f, 1.5), (int(SR * q), len(o)))[:len(o)]) for q, f in ((0, 659), (.34, 523))]; return o
add(dingdong(), .02, .10); [add(coin(1700 + 130 * (i % 5)), .5 + i * .17, .028, (-1) ** i * .5) for i in range(int(max(1, (A(1, "सेवेंटी") - .6) / .17)))]; add(boom(1.6), Zl(1) - .04, .34)
add(coin(2100), A(2, "नब्बे") + .42, .09); add(creak(.4), A(2, "ख़रीदकर") + .34, .025); add(chime(), Zl(2) + .02, .12); q0, gap = F.CUT(3) + .10, max(.16, (A(3, "एक", 2) - .35 - F.CUT(3) - .10) / 5); [add(pop(420 + 50 * i), q0 + i * gap + .06, .09) for i in range(5)]; add(boom(1.7), Zl(3) - .02, .38)
add(ting(1976, .8), Zl(4) + .02, .08); add(boom(1.0), A(4, "क्यों") + .30, .18); add(thud(), A(5, "नहीं") + .24, .20); add(ting(880, 1.2), A(5, "आदत") + .42, .08); add(thud(), Zl(5) + .02, .24); P_(6, "धनिया", 1, 680, .11, .34); P_(6, "ऊपर", 1, 700, .11, .30); add(kaching(), Zl(6) + .02, .12)
[add(coin(1700 + 110 * (i % 6)), A(7, "ऐड्स") + .4 + i * .13, .022, rng.uniform(-.6, .6)) for i in range(5)]; add(kaching(), Zl(7) + .02, .15); add(coin(2100), A(8, "रुपये") + .30, .09); add(pop(560), Zl(8) + .14, .14)
finish(mus, fx)
