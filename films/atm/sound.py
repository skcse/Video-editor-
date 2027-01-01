"""Soundtrack for the ATM short; the music is softer than in the older films, so the talk stays in front. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl, CT = F.A, F.Z, F.CUT; HAPPY, BLUES, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(0, SV), (0, SV), (5, SV), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "tick", LOW, 0), (CT(2), "walk", HAPPY, 0), (CT(3), "funk", BLUES, 0), (CT(4), "tense", LOW, 0), (CT(5), "walk", HAPPY, 0), (CT(6), "tease", HAPPY, 0), (CT(7), "walk", HAPPY, 0)])
B_ = lambda l, w, n=1, a=.08, z=.35, g=.25: (A(l, w, n) - a, A(l, w, n) + z, g)
holes(mus, [(A(1, "काट") - .1, A(1, "और") - .1, .25), (A(1, "निकले") - .1, Zl(1) + .1, .15), B_(2, "पाँच", 1, .1, .8, .3), B_(2, "पूरा", 1, .1, .8, .3), B_(3, "सौ", 1, .1, .8, .3), B_(3, "हज़ार", 1, .1, 1.0, .25), B_(4, "ठग", 1, .25, .9, .15), B_(4, "पचास", 1, .1, .9, .25), B_(5, "कार्ड", 1, .1, 1.1, .3), (A(6, "पाँच") - .1, Zl(6), .35)])
for i, (t, kind, fn) in enumerate(F.SC[1:]): add(whoosh(.32), t - .38, .09, rng.uniform(-.3, .3)) if kind in ("left", "up") else add(swell(.32), t - .37, .08) if kind in ("zoom", "grow") else add(thud(), t - .05, .10)
def atmrun(d): t = tt(d); return filt(noise(d), [300, 2400], "band") * (.5 + .5 * (np.sin(pi2 * 17 * t) > 0)) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .08)
add(beep(980, .09), .10, .05); add(beep(1240, .09), .26, .05); add(atmrun(1.0), .50, .030); add(beep(1480, .16), A(1, "काट") + .36, .05); add(paper(.45), A(1, "काट") + .40, .05); add(ting(1980, .7), A(1, "काट") + .60, .05); add(beep(1760, .07), A(1, "काट") + .62, .04); add(boom(1.3), Zl(1) + .04, .20); add(tock(240), Zl(1) + .04, .10)
add(thud(), A(2, "नियम") - .02, .26); add(tock(300), A(2, "नियम") - .02, .16); [add(pop(480 + 50 * i), A(2, "पाँच") + .14 + i * .16, .05) for i in range(5)]; add(whoosh(.5), A(2, "पैसा"), .05); add(kaching(), Zl(2) + .04, .14)
s0, z0 = A(3, "सौ"), A(3, "हज़ार"); [add(coin(2000 + 90 * i), s0 + i * max(.10, (z0 - s0) / 10) + .18, .035) for i in range(10)]; add(chime(), Zl(3) + .02, .12)
add(paper(.3), A(4, "नंबर") - .16, .06); add(boom(1.3), A(4, "ठग") - .06, .22); add(thud(), A(4, "ठग") + .02, .16); add(pop(420), A(4, "पचास") + .40, .08)
add(clickk := filt(noise(.06), [1500, 7000], "band") * np.exp(-tt(.06) / .010), A(5, "फ़ोटो") + .14, .16); add(clickk, A(5, "फ़ोटो") + .22, .10); add(chalk(.5), A(5, "नंबर") - .02, .03); add(pop(560), A(5, "बैंक") + .30, .08)
add(paper(.35), CT(6) + .02, .07); [add(pop(480 + 70 * i), q + .02, .07) for i, q in enumerate((A(6, "पाँच") + .30, A(6, "फिर") + .30, A(6, "फिर") + .60))]; add(chime(), Zl(6) + .30, .10)
add(pop(520), A(7, "कभी") + .30, .07); add(sting(0), Zl(7) + .08, .10)
finish(mus, fx, .30)
