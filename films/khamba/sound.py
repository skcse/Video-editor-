"""Soundtrack for the sea-pillar short: waves, hammer blows on the beat of the picture, drill, pouring. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl = F.A, F.Z; HAPPY, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "tease", HAPPY, 0), (F.T4, "bare", LOW, 0), (F.T5, "tease", HAPPY, 0), (F.T7, "home", HAPPY, 0)])
holes(mus, [(A(1, "कैसे") - .1, Zl(1) + .1, .4), (A(3, "आधा") - .1, Zl(3) + .1, .35), (A(4, "बह") - .1, Zl(4) + .1, .25), (A(6, "सूखता") - .1, A(6, "जमता") + .7, .35)])
def sea(d): t = tt(d); return filt(noise(d), [180, 1800], "band") * (.45 + .35 * np.sin(pi2 * .23 * t) + .2 * np.sin(pi2 * .11 * t + 1)) * np.minimum(1, t / .6) * np.minimum(1, (d - t) / .6)
def clang(): t = tt(.9); return (sum(np.sin(pi2 * f * t) * np.exp(-t / q) for f, q in ((212, .30), (431, .22), (733, .14), (1187, .08))) * .5 + filt(noise(.9), [60, 400], "band") * np.exp(-t / .05) * 2.2)
def drill_(d): t = tt(d); o = sum(np.sign(np.sin(pi2 * 47 * k * t)) / k for k in (1, 2, 3)); return (filt(o, [60, 900], "band") * .5 + filt(noise(d), [500, 3200], "band") * .5 * (.6 + .4 * np.sin(pi2 * 11 * t))) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .2)
def pour(d): t = tt(d); return filt(noise(d), [90, 700], "band") * (.6 + .4 * np.interp(t, np.arange(0, d + .1, .09), rng.uniform(.2, 1, len(np.arange(0, d + .1, .09))))) * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .3)
def splash(d): t = tt(d); return filt(noise(d), [900, 6500], "band") * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .4) * (.6 + .4 * np.sin(pi2 * 3.1 * t))
def frost(d): o = np.zeros(int(SR * d)); [o.__iadd__(np.pad(np.sin(pi2 * f * tt(.05)) * np.exp(-tt(.05) / .01), (int(SR * q), len(o)))[:len(o)]) for q, f in zip(rng.uniform(0, d - .06, int(d * 34)), rng.uniform(2400, 6200, int(d * 34)))]; return o
add(sea(Zl(7) + .6), .0, .050); add(boom(1.5), .02, .2); add(pop(360), A(1, "पानी"), .08); add(pop(300), A(1, "कीचड़"), .08); add(ting(1175, .9), A(1, "कैसे"), .07)
[add(clang(), b + .02, .15) for b in F.BL]; add(whoosh(.5), A(2, "लोहे") - .1, .06); add(drill_(max(.6, F.Z(3) + .1 - F.D1)), F.D1, .045); add(tock(1100), A(3, "घंटे"), .06); add(tock(900), A(3, "घंटे") + .3, .06); add(chime(), A(3, "आधा") + .05, .09)
add(splash(1.6), A(4, "ऊपर"), .06); add(pour(1.9), A(4, "ऊपर"), .12); add(tock(200), A(4, "बह"), .16); add(boom(1.4), A(4, "बह"), .16); add(creak(.5), A(5, "सरिये"), .03); add(thud(), A(5, "फिर") - .1, .12); add(whoosh(.5), A(5, "पतला") - .1, .05); d_ = max(.8, F.T6 - A(5, "कंक्रीट")); add(pour(d_), A(5, "कंक्रीट"), .15); add(splash(max(.6, F.T6 - A(5, "पानी"))), A(5, "पानी"), .05); add(chime(), F.T6 - .25, .10)
add(ting(988, .9), A(6, "सूखेगा"), .07); add(frost(max(.8, A(6, "इसीलिए") - A(6, "जमता"))), A(6, "जमता") - .05, .045); add(thud(), A(6, "पत्थर") + .1, .2); add(splash(max(.8, F.T7 - A(6, "इसीलिए"))), A(6, "इसीलिए"), .055)
[add(thud(), F.T7 + .1 + i * .32, .10) for i in range(3)]; add(thud(), A(7, "ऊपर") + .35, .2); add(whoosh(.9), A(7, "पुल") - .5, .07); add(chime(), A(7, "पुल") + .35, .10); add(pop(520), A(7, "उसे") + .05, .09); add(chime(), Zl(7) + .06, .12)
finish(mus, fx, .28)
