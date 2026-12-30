"""Soundtrack for the step-up SIP short. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl, CT = F.A, F.Z, F.CUT; HAPPY, BLUES, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(0, SV), (0, SV), (5, SV), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "slap", HAPPY, 0), (CT(2), "walk", HAPPY, 0), (CT(3), "funk", BLUES, 0), (CT(4), "slap", HAPPY, 0), (CT(5), "tense", LOW, 0), (CT(6), "walk", HAPPY, 0), (CT(7), "funk", BLUES, 0)])
B_ = lambda l, w, n=1, a=.08, z=.35, g=.25: (A(l, w, n) - a, A(l, w, n) + z, g)
holes(mus, [B_(1, "एक", 2, .1, .8, .2), (A(1, "दो") - .15, Zl(1), .12), B_(2, "वही", 1, .1, .9, .2), B_(3, "दस", 1, .1, 1.0, .2), B_(4, "बारह", 1, .1, .9, .3), (A(4, "एक") - .1, A(4, "और") - .1, .2), (A(4, "दो") - .2, Zl(4), .10), (CT(5), A(5, "ये"), .12), B_(5, "नहीं", 1, .1, .5, .2), (A(5, "चौबीस") - .1, Zl(5), .18), B_(6, "इकसठ", 1, .15, 1.2, .12), B_(6, "उतनी", 1, .1, .7, .25), B_(7, "पहला", 1, .1, .5, .2), B_(7, "दूसरा", 1, .1, .5, .2)])
for i, (t, kind, fn) in enumerate(F.SC[1:]): add(whoosh(.32), t - .38, .11, rng.uniform(-.3, .3)) if kind in ("left", "up") else add(swell(.32), t - .37, .10) if kind in ("zoom", "grow") else add(thud(), t - .05, .12)
P_ = lambda l, w, n=1, f=520, g=.12, d=.28: add(pop(f), A(l, w, n) + d, g)
def rise(d, f0=300, f1=900): t = tt(d); u = t / d; return np.sin(pi2 * np.cumsum(f0 + (f1 - f0) * u ** 1.5) / SR) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .1) * .5 + .25 * filt(noise(d), [2000, 7000], "band") * u
add(whoosh(.45), .14, .10); a, a2, b, b2 = A(1, "एक"), A(1, "एक", 2), A(1, "दूसरे"), A(1, "दो")
add(rise(.7), a - .05, .030); [add(ting(1500 + 110 * i, .5), a2 + .40 + i * .05, .03) for i in range(6)]; add(rise(.8, 320, 1200), b - .05, .030); add(kaching(), Zl(1) + .02, .20); add(boom(1.3), Zl(1) + .02, .24)
[add(tock(420), A(2, "बीस") + (Zl(2) - A(2, "बीस")) * i / 20, .022) for i in range(20)]; P_(2, "दोस्त", 1, 480, .09, .36)
h, e = A(3, "हर"), Zl(3) + .05; [add(marim(S(24 + (0, 2, 4, 5, 7, 9, 11)[i % 7] + 12 * (i // 7) - 5)), h + (e - h) * .92 * i / 20 + .02, .045) for i in range(20)]; add(chime(), Zl(3) + .06, .13)
add(swell(.6), A(4, "मानो") + .30, .04); add(pop(560), A(4, "पर") + .20, .12); add(kaching(), Zl(4) + .02, .22); add(boom(1.3), Zl(4) + .02, .26)
add(boom(1.4), A(5, "रुको") + .24, .34); add(thud(), A(5, "है") + .16, .24); add(paper(.3), A(5, "दूसरे") - .12, .05); add(tock(260), A(5, "नहीं", 2) + .26, .09); add(thud(), Zl(5) + .02, .24)
[add(marim(S(19 + (0, 2, 4, 5, 7, 9, 11)[i % 7] + 12 * (i // 7))), CT(6) + .30 + (A(6, "इकसठ") - .20 - CT(6)) * i / 19, .030) for i in range(19)]; add(chime(), A(6, "महीना") + .34, .12); add(whoosh(.7), A(6, "पर") - .28, .06); add(ting(1568, .9), Zl(6) + .02, .10)
P_(7, "पहला", 1, 480, .10, .34); P_(7, "दूसरा", 1, 640, .10, .34); add(sting(0), Zl(7) + .10, .12)
finish(mus, fx)
