"""Soundtrack for the gas short: a hiss, a click, a boom, and quiet when the door opens. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl = F.A, F.Z; HAPPY, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "bare", LOW, 0), (F.T4, "tease", HAPPY, 0), (F.T7, "home", HAPPY, 0)])
holes(mus, [(A(1, "रुको") - .15, A(1, "रुको") + .7, .1), (F.PRESS - .3, F.T4 - .05, .12), (A(4, "कोई") - .1, Zl(4) + .1, .4), (A(6, "एक") - .1, Zl(6) + .1, .35), (A(7, "दरवाज़ा") - .1, A(7, "दरवाज़ा") + .6, .3)])
def hiss(d): t = tt(d); return filt(noise(d), [2600, 9000], "band") * (.8 + .2 * np.sin(pi2 * 2.3 * t)) * np.minimum(1, t / .15) * np.minimum(1, (d - t) / .15)
def click(f=2600): return filt(noise(.05), [700, 7000], "band") * np.exp(-tt(.05) / .007) + .3 * np.sin(pi2 * f * tt(.05)) * np.exp(-tt(.05) / .006)
def zap(d): t = tt(d); return filt(noise(d), [1500, 9000], "band") * (rng.uniform(0, 1, len(t)) > .985).astype(float).cumsum() % 2 * np.exp(-t / (d * .6))
def blast(d): t = tt(d); return (filt(noise(d), [30, 420], "band") * 1.6 * np.exp(-t / .55) + filt(noise(d), [300, 2500], "band") * .5 * np.exp(-t / .22)) * np.minimum(1, t / .012)
def flames(d): t = tt(d); return filt(noise(d), [80, 900], "band") * (.7 + .3 * np.interp(t, np.arange(0, d + .1, .07), rng.uniform(.3, 1, len(np.arange(0, d + .1, .07))))) * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .2)
def rush(d): t = tt(d); return filt(noise(d), [150, 1300], "band") * np.minimum(1, t / .4) * np.clip((d - t) / (d * .6), 0, 1)
reg = A(5, "बंद"); add(boom(1.5), .02, .22); add(hiss(A(1, "लाइट")), .02, .035); add(swell(.6), A(1, "रुको") - .6, .09); add(thud(), A(1, "रुको"), .26); add(boom(1.4), A(1, "रुको"), .2); add(hiss(F.T3 - F.T2 + .3), F.T2, .032); add(tock(210), A(2, "नहीं"), .13); add(rush(1.8), A(2, "फ़र्श") - .1, .05)
add(click(), F.PRESS + .05, .34); add(zap(.7), A(3, "चिंगारी") - .1, .10); add(ting(2093, .7), A(3, "चिंगारी"), .05); add(blast(2.6), F.IGN + .02, .62); add(flames(max(.5, F.T4 - F.IGN - .1)), F.IGN + .1, .20)
[add(tock(f), A(4, w), .14) for w, f in (("स्विच", 230), ("ऑन", 250), ("ऑफ़", 210), ("पंखा", 190))]; add(hiss(max(.4, reg - F.T5)), F.T5 + .02, .035); add(click(1400), reg + .05, .30); add(chime(), reg + .27, .09)
add(creak(.5), F.DR, .05); add(rush(3.2), F.DR + .2, .085); add(creak(.35), F.WN + .05, .03); add(whoosh(.5), F.T6, .05); [add(sum(np.sin(pi2 * f * tt(.16)) for f in p) * np.minimum(1, tt(.16) / .005) * np.minimum(1, (.16 - tt(.16)) / .02), A(6, w) + .02, .045) for w, p in (("एक", (697, 1209)), ("नौ", (852, 1477)), ("शून्य", (941, 1336)), ("छह", (770, 1477)))]
k, d = A(7, "स्विच"), A(7, "दरवाज़ा"); add(paper(.35), F.T7 + .02, .07); [add(pop(470 + 70 * i), q + .28, .07) for i, q in enumerate((A(7, "गैस"), d, d + .7))]; add(pop(620), A(7, "और") + .25, .09); add(chime(), Zl(7) + .06, .12)
finish(mus, fx, .26)
