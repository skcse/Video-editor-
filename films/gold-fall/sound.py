"""Soundtrack for the gold short. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl, CT = F.A, F.Z, F.CUT; LOW = [(-3, MN), (-3, MN), (-7, MJ), (-5, SV)]
chapters([(CT(2), "tick", LOW, 0), (CT(3), "tense", LOW, 0), (CT(5), "slap", LOW, 0), (CT(6), "tick", LOW, 0), (CT(7), "funk", [(0, SV), (0, SV), (5, SV), (-5, SV)], 0)])
B_ = lambda l, w, n=1, a=.08, z=.35, g=.25: (A(l, w, n) - a, A(l, w, n) + z, g)
holes(mus, [B_(2, "उल्टा", 1, .1, .5), B_(2, "सोना", 1, .1, .5), B_(3, "ब्याज", 1, .35, .7, .08), B_(4, "डरता", 1, .1, .4), (A(4, "ब्याज", 2) - .4, Zl(4), .08), (A(5, "एक") - .1, A(5, "से"), .3), (A(5, "एक", 2) - .1, Zl(5), .12), B_(6, "राज़", 1, .15, .6, .15), B_(6, "सरकारी", 1, .1, .7), B_(6, "ख़रीद", 1, .1, .5), B_(7, "अभी", 1, .1, .5), B_(7, "रुकोगे", 1, .1, .5)])
for i, (t, kind, fn) in enumerate(F.SC[1:]): add(whoosh(.32), t - .38, .11, rng.uniform(-.3, .3)) if kind in ("left", "up") else add(swell(.32), t - .37, .10) if kind in ("zoom", "grow") else add(thud(), t - .05, .12)
P_ = lambda l, w, n=1, f=520, g=.12, d=.28: add(pop(f), A(l, w, n) + d, g)
def rumble(d): t = tt(d); return filt(noise(d), 120, "low", 3) * (.6 + .4 * np.sin(pi2 * 5.3 * t)) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .4)
def crack(): t = tt(.5); return filt(noise(.5), [1200, 7000], "band") * (np.exp(-t / .02) + .5 * np.exp(-((t - .06) / .008) ** 2) + .35 * np.exp(-((t - .13) / .01) ** 2)) + .6 * ting(620, .5) * np.exp(-t / .1)
HIT = A(1, "गिर") + .16; add(rumble(HIT + .3), 0., .30); [add(boom(1.2), q, g, p) for q, g, p in ((.02, .24, -.4), (.62, .10, .3), (1.05, .18, .5), (1.40, .16, -.5))]; add(strings(S(-3), max(1., CT(2) - .1), 500), 0., .05); add(whoosh(.45, 300, 2400), HIT - .46, .10); add(boom(1.8), HIT, .44); add(crack(), HIT, .20); add(ting(1320, 1.4), HIT + .02, .12); add(ting(1100, .9), HIT + .27, .07); add(thud(), HIT + .27, .12)
P_(2, "चाहिए", 1, 420, .10); add(creak(.4), A(2, "डर") + .24, .03); [add(coin(1800 + 110 * i), A(2, "सोना") + .34 + i * .13, .05, (-1) ** i * .4) for i in range(6)]
[add(tock(1100 + 60 * i), A(3, "देखो") + .08 + i * .085, .12, -.6 + i * .2) for i in range(7)]; [add(thud(), A(3, w) - .03, g) for w, g in (("जंग", .30), ("तेल", .30), ("सब", .30), ("ब्याज", .38))]; [add(ting(1175 + 200 * i, .6), A(3, w, n) + .34, .06) for i, (w, n) in enumerate((("महँगा", 1), ("महँगा", 3)))]; add(boom(1.4), Zl(3) - .02, .30)
add(creak(.5), A(4, "डरता") + .26, .035); add(swell(.6), A(4, "ब्याज", 2) - .62, .09); add(thud(), Zl(4) - .06, .36); add(chime(), A(5, "नतीजा") + .5, .08); add(ting(1568, .9), A(5, "अस्सी") + .5, .07); d = max(.5, A(5, "एक", 2) - A(5, "गिरकर") + .5); [add(marim(S(36 - 2 * i)), A(5, "गिरकर") + .10 + i * d / 10, .05) for i in range(10)]; add(boom(1.6), Zl(5) + .02, .34)
add(boom(1.0), A(6, "राज़") + .30, .22); [add(coin(1700 + 90 * (i % 6)), A(6, "चुपचाप") + .5 + i * .16, .035, (-1) ** i * .5) for i in range(8)]; add(kaching(), Zl(6) + .02, .10); P_(7, "अभी", 1, 520, .12, .30); P_(7, "रुकोगे", 1, 420, .12, .34); add(pop(560), Zl(7) + .14, .14)
finish(mus, fx)
