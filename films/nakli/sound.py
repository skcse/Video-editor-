"""Soundtrack for the fake payment short. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl, CT = F.A, F.Z, F.CUT
chapters([(0, "tick", [(-3, MN), (-3, MN), (-7, MJ), (-5, SV)], 0), (CT(4), "tense", [(-3, MN), (-3, MN), (-7, MJ), (-5, SV)], 0), (CT(7), "funk", [(0, SV), (0, SV), (5, SV), (-5, SV)], 0)])
B_ = lambda l, w, n=1, a=.08, z=.35, g=.25: (A(l, w, n) - a, A(l, w, n) + z, g)
holes(mus, [B_(1, "नक़ली", 1, .1, .5, .3), (A(2, "तीन") - .1, CT(3) - .1, .35), B_(3, "इकतीस", 1, .3, .6, .06), B_(3, "नहीं", 1, .1, .4), B_(4, "नक़ली", 1, .1, .6), B_(5, "परफ़ेक्ट", 1, .15, .6, .1), B_(6, "दो", 1, .3, .9, .1), B_(7, "मत", 1, .1, .4), B_(7, "अपना", 1, .15, .8, .15), B_(8, "बैंक", 1, .1, .6), B_(9, "एक", 1, .15, .6, .15)])
for i, (t, kind, fn) in enumerate(F.SC[1:]): add(whoosh(.32), t - .38, .11, rng.uniform(-.3, .3)) if kind in ("left", "up") else add(swell(.32), t - .37, .10)
P_ = lambda l, w, n=1, f=520, g=.12, d=.28: add(pop(f), A(l, w, n) + d, g)
add(chime(), .02, .07); add(thud(), A(1, "नक़ली") + .26, .26); P_(1, "पकड़", 1, 620, .14); q = [A(2, "तीन"), A(2, "दो"), A(2, "एक"), CT(3)]; [add(tock(1500 if k % 2 else 2100), a + (z - a) * k / 4 + .02, .08) for a, z in zip(q, q[1:]) for k in range(4)]; [add(beep(880 if i < 2 else 1320, .10), a + .26, .07) for i, a in enumerate(q[:3])]
add(chalk(.35), A(3, "इकतीस") + .42, .07); add(boom(1.1), A(3, "जून") + .22, .24); add(paper(.3), A(3, "जून", 2) + .06, .06); add(thud(), A(3, "नहीं") + .22, .26); add(boom(1.3), A(4, "ठग") + .24, .28); add(swell(.5), A(4, "उसके") - .5, .08); P_(4, "नक़ली", 1, 380, .15); [add(ting(1568 + 220 * i, .7), A(5, w) + .30, .08) for i, w in enumerate(("दुकान", "सही", "हरा"))]; add(thud(), A(5, "परफ़ेक्ट") + .20, .34)
h = A(6, "दो"); [add(pop(300 + 12 * i), h + .10 + i * .035, .035, (i % 4 - 1.5) * .3) for i in range(24)]; add(boom(1.5), A(6, "ठगे") + .24, .32); add(thud(), A(7, "मत") + .20, .24); add(whoosh(.35), A(7, "अपना") - .42, .10); P_(7, "फ़ोन", 1, 640, .12); add(chime(), A(8, "बैंक") + .34, .15); add(kaching(), A(8, "दिखे") + .26, .12); add(paper(.4), A(8, "सामान") + .22, .06); add(ting(2350, .8), A(8, "दो") + .22, .08); add(boom(1.0), A(9, "एक") + .26, .22); add(pop(560), A(9, "बताओ") + .30, .14)
finish(mus, fx)
