"""Soundtrack for the angeethi short: quiet and a little uneasy, warm again at the end. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl = F.A, F.Z; HAPPY, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "bare", LOW, 0), (F.DK, "bare", [(-3, MN), (-3, MN), (-7, MJ), (-5, MJ)], 0), (F.T5, "tease", HAPPY, 0), (F.T6, "home", HAPPY, 0)])
holes(mus, [(A(3, "पता") - .1, A(3, "पता") + .9, .3), (A(3, "सुबह") - .2, Zl(3) + .3, .12), (A(4, "काफ़ी") - .1, Zl(4) + .1, .25), (A(5, "बाहर") - .1, A(5, "बाहर") + .7, .35), (A(6, "कभी") - .1, A(6, "सोना") + .5, .25)])
def crackle(d, n): o = np.zeros(int(SR * d)); [o.__iadd__(np.pad(filt(noise(.05), [1800, 8000], "band") * np.exp(-tt(.05) / .006) * rng.uniform(.3, 1), (int(SR * q), len(o)))[:len(o)]) for q in rng.uniform(0, d - .06, n)]; return o
def air(d, f=420): t = tt(d); return filt(noise(d), [90, f], "band") * (.7 + .3 * np.sin(pi2 * .31 * t)) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .5)
add(boom(1.6), .02, .26); add(crackle(F.T4 - .1, int((F.T4) * 7)), .05, .050, -.4); add(air(F.T5 - .2), .05, .060); [add(tock(1100), F.T2 + .4 + i * 1.0, .020, .3) for i in range(int(F.T4 - F.T2))]
add(swell(.5), F.T2 - .45, .08); add(whoosh(.5), A(2, "पहले") - .1, .05); add(boom(1.5), A(3, "पता") + .05, .20); add(boom(2.0), F.DK - .05, .24); add(bell(196, 2.2), Zl(3) + .05, .10)
add(creak(.5), A(4, "खिड़की") + .02, .03); add(tock(230), A(4, "नहीं") + .02, .14); add(thud(), A(4, "नहीं") + .02, .18)
add(filt(noise(.9), [2500, 9000], "band") * np.exp(-tt(.9) / .25), A(5, "बुझाओ") + .05, .06); add(creak(.45), A(5, "बाहर") - .42, .035); add(whoosh(.8), A(5, "बाहर") - .2, .07); add(air(2.2, 1400), A(5, "बाहर") - .2, .07); add(thud(), F.HV + .30, .12); add(chime(), F.HV + .02, .11); add(swell(.35), F.CMP - .32, .07); add(ting(1568, 1.), F.CMP + .30, .08)
add(paper(.35), F.T6 + .02, .07); [add(pop(470 + 70 * i), q + .28, .07) for i, q in enumerate((A(6, "अंगीठी"), A(6, "कभी"), A(6, "मत") + .45))]; add(pop(620), A(6, "और") + .25, .09); add(chime(), Zl(6) + .06, .12)
finish(mus, fx, .26)
