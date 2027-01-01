"""Soundtrack for the fog short: engine, tyres, a tense low tune, warm at the end. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl = F.A, F.Z; HAPPY, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "bare", LOW, 0), (F.T4, "tease", HAPPY, 0), (F.T5, "bare", LOW, 0), (F.SPD, "tease", HAPPY, 0), (F.T6, "home", HAPPY, 0)])
holes(mus, [(A(1, "यही") - .1, Zl(1) + .1, .4), (A(3, "दीवार") - .1, A(3, "दीवार") + .7, .3), (A(5, "सच") - .1, A(5, "सच") + .7, .3), (F.HIT - .25, F.HIT + .9, .1), (A(6, "लो") - .1, A(6, "लो") + .6, .3)])
def engine(d, f0, f1):
    """a small car's hum, from pitch f0 to f1"""
    t = tt(d); f = np.linspace(f0, f1, len(t)); ph = np.cumsum(f) / SR * pi2; o = sum(np.sin(ph * k + k) / k ** 1.2 for k in (1, 2, 3, 4, 6)); return (filt(o, [50, 700], "band") * .5 + filt(noise(d), [120, 900], "band") * .35) * np.minimum(1, t / .25) * np.minimum(1, (d - t) / .25)
def skid(d): t = tt(d); return filt(noise(d), [900, 2600], "band") * (.6 + .4 * np.sin(pi2 * 23 * t)) * np.minimum(1, t / .03) * np.clip((d - t) / (d * .5), 0, 1)
def click(): return filt(noise(.03), [1500, 7000], "band") * np.exp(-tt(.03) / .006)
add(boom(1.5), .02, .24); add(engine(F.T2, 62, 66), .0, .075); add(engine(F.T4 - F.T3, 60, 58), F.T3, .075); add(engine(F.T5 - F.NEE, 50, 52), F.NEE, .065); add(engine(F.HIT - F.T5, 70, 82), F.T5, .085); add(engine(F.T6 - F.SPD, 46, 30), F.SPD - .1, .065)
add(click(), A(2, "हाई"), .20); add(swell(.5), A(2, "हाई") - .45, .07); add(whoosh(.5), A(2, "लौटकर") - .1, .08); add(ting(1320, 1.2), A(2, "आँखों"), .07); add(boom(1.5), A(3, "दीवार"), .20); add(tock(220), A(3, "लाइन"), .13); add(tock(200), A(3, "किनारा"), .13)
add(click(), A(4, "लो"), .22); add(whoosh(.45), A(4, "नीचे") - .1, .06); add(chime(), A(4, "लाइन") + .02, .11); add(tock(240), A(5, "सच"), .12)
add(skid(.55), F.HIT - .30, .09); add(boom(2.), F.HIT, .32); add(thud(), F.HIT, .22); add(bell(196, 2.), F.HIT + .05, .09); add(chime(), A(5, "रुक") + .04, .13); add(swell(.35), F.T6 - .33, .06)
k = A(6, "कोहरे"); add(paper(.35), F.T6 + .02, .07); [add(pop(470 + 70 * i), k + .28 + d, .07) for i, d in enumerate((0, .8, 1.5))]; add(pop(620), A(6, "और") + .25, .09); add(chime(), Zl(6) + .06, .12)
finish(mus, fx, .26)
