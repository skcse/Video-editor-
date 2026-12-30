"""Soundtrack for the flight rights short. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl, CT = F.A, F.Z, F.CUT; HAPPY, BLUES, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(0, SV), (0, SV), (5, SV), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
D_ = A(1, "दस"); FG = A(6, "कोहरा"); RF = A(6, "रिफ़ंड")
chapters([(0, "tick", LOW, 0), (CT(2), "walk", HAPPY, 0), (CT(3), "slap", HAPPY, 0), (CT(4), "walk", HAPPY, 0), (CT(5), "funk", BLUES, 0), (CT(6), "tense", LOW, 0), (RF, "slap", HAPPY, 0), (CT(8), "funk", BLUES, 0)])
B_ = lambda l, w, n=1, a=.08, z=.35, g=.25: (A(l, w, n) - a, A(l, w, n) + z, g)
holes(mus, [(A(1, "रुको") - .15, A(1, "आपका") - .05, .15), (D_ - .35, Zl(1), .20), B_(2, "दो", 1, .1, .7, .3), B_(2, "खाना", 1, .1, .7, .2), B_(3, "छह", 1, .1, .7, .3), B_(3, "पूरा", 1, .1, .8, .25), B_(3, "चुनोगे", 1, .1, .8, .25), B_(4, "छह", 1, .1, .7, .3), B_(4, "होटल", 1, .1, .8, .2), B_(5, "चौबीस", 1, .1, .9, .25), (A(5, "पाँच") - .15, Zl(5), .15), (FG - .3, A(6, "तो"), .15), B_(6, "नहीं", 1, .1, .6, .25), (A(6, "खाना") - .1, RF - .1, .28), (RF - .1, Zl(6), .22), B_(7, "एयर", 2, .1, .9, .3), B_(8, "कितनी", 1, .1, .8, .25)])
for i, (t, kind, fn) in enumerate(F.SC[1:]): add(whoosh(.32), t - .38, .11, rng.uniform(-.3, .3)) if kind in ("left", "up") else add(swell(.32), t - .37, .10) if kind in ("zoom", "grow") else add(thud(), t - .05, .12)
def dingdong(): o = np.zeros(int(SR * 2.2)); [o.__iadd__(np.pad(bell(f, 1.7) * g, (int(SR * q), len(o)))[:len(o)]) for q, f, g in ((0, 659, 1), (.34, 523, .9))]; return o
def flaps(t0, n=26, g=.030): [add(tock(rng.uniform(900, 1700)) + .5 * flap()[:len(tock(1000))], t0 + i * .024 + rng.uniform(0, .01), g * (1 - .5 * i / n), rng.uniform(-.5, .5)) for i in range(n)]
def jetby(d): t = tt(d); u = t / d; return filt(noise(d), [180, 1500], "band") * np.sin(pi2 * .5 * u) ** 1.5 + .12 * np.sin(pi2 * np.cumsum(620 - 220 * u) / SR) * np.sin(pi2 * .5 * u) ** 2
def ticks(t0, t1, n): [add(tock(1500 if i % 2 else 1900), t0 + (t1 - t0) * i / n, .040) for i in range(n)]
add(dingdong(), .02, .040); flaps(.34); add(whoosh(.35), D_ - .30, .10); add(boom(1.5), D_ + .02, .34); add(thud(), D_ + .02, .26); add(paper(.35), D_ + .04, .08); add(kaching(), Zl(1) + .02, .18)
ticks(A(2, "दो") - .22, A(2, "दो") + .50, 9); add(chime(), Zl(2) + .02, .16); ticks(CT(3) + .02, A(3, "ज़्यादा") + .2, 12); add(paper(.3), A(3, "पूरा") - .12, .05); add(jetby(1.0), A(3, "दूसरी") - .10, .035); add(pop(560), Zl(3) + .02, .14)
add(jetby(1.8), CT(4) + .05, .035); add(chime(), Zl(4) + .02, .17); flaps(A(5, "कैंसिल") - .28, 20, .022); add(thud(), A(5, "बताया") + .36, .14); [add(pop(420 + 90 * i), A(5, "पाँच") - .16 + i * max(.12, (A(5, "दस") - A(5, "पाँच")) / 2), .07) for i in range(3)]; add(kaching(), Zl(5) + .02, .22); add(boom(1.2), Zl(5) + .02, .20)
add(filt(noise(2.4), 500) * np.sin(np.pi * tt(2.4) / 2.4), FG - .4, .07); add(boom(1.4), FG + .36, .22); add(tock(260), A(6, "नहीं") + .26, .10); add(tock(240), A(6, "ज़रूरी") + .42, .10); add(ting(1976, 1.), Zl(6) + .02, .12); add(chime(), Zl(6) + .04, .14)
add(pop(500), A(7, "शिकायत") + .42, .10); add(ting(1568, .8), Zl(7) + .02, .09); add(chime(), A(8, "और") - .24, .12); [add(tock(1400), A(8, "सबसे") + i * .06, .020) for i in range(int((A(8, "कितनी") + .35 - A(8, "सबसे")) / .06))]; add(sting(0), Zl(8) + .12, .12)
finish(mus, fx)
