"""Soundtrack for the cooker short: gas, bubbling dal, the whistle, silence, the burst. python3 sound.py -> audio/mix.wav"""
import sys, math, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl = F.A, F.Z; HAPPY, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "bare", LOW, 0), (F.BACK + .5, "tease", HAPPY, 0), (F.T4, "bare", LOW, 0), (F.T5, "tease", LOW, 0), (F.T7, "home", HAPPY, 0)])
holes(mus, [(F.BOMB - .15, F.BACK + .5, .12), (F.DAL - .1, Zl(1) + .1, .3), (F.WHIS - .1, F.T3 - .1, .35), (F.JAM - .1, F.T4 + .2, .25), (F.T4 + .2, F.PRES, .15), (F.MELT - .1, F.FREE + .5, .35), (F.FLY - .4, F.T7 - .05, .10)])
def rumble(d, k=1.5): t = tt(d); u = t / d; return (filt(noise(d), [40, 260], "band") * 1.3 + filt(noise(d), [900, 3800], "band") * .35 * (np.sin(pi2 * 23 * t) > .3)) * u ** k * np.minimum(1, (d - t) / .03)
def blast(d): t = tt(d); return (filt(noise(d), [30, 420], "band") * 1.7 * np.exp(-t / .5) + filt(noise(d), [300, 2500], "band") * .55 * np.exp(-t / .2)) * np.minimum(1, t / .008)
def clang(): t = tt(1.1); return sum(np.sin(pi2 * f * t) * np.exp(-t / q) for f, q in ((523, .40), (871, .28), (1397, .20), (2210, .12))) * .4 + filt(noise(1.1), [900, 7000], "band") * np.exp(-t / .03)
def jet(d, a=.5): t = tt(d); return filt(noise(d), [1400, 8500], "band") * np.minimum(1, t / .04) * (a + (1 - a) * np.exp(-t / (d * .5))) * np.minimum(1, (d - t) / .12)
def gas(d): t = tt(d); return filt(noise(d), [120, 900], "band") * (.8 + .2 * np.sin(pi2 * 7 * t)) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .2)
def whistle(d): t = tt(d); f = 2350 * (1 - .22 * np.exp(-t / .10)) * (1 + .012 * np.sin(pi2 * 27 * t)) * np.interp(t, [0, d * .8, d], [1, 1.02, .82]); ph = pi2 * np.cumsum(f) / SR; return (np.sin(ph) * .5 + .22 * np.sin(2 * ph) + .8 * filt(noise(d), [1500, 8000], "band") * (.7 + .3 * np.sin(pi2 * 31 * t))) * np.minimum(1, t / .07) * np.minimum(1, (d - t) / .25)
def simmer(d, k=20): o = np.zeros(int(SR * d) + SR); n = int(d * k); [o.__iadd__(np.pad(np.sin(pi2 * np.cumsum(np.linspace(f, f * 1.7, int(SR * .06))) / SR) * np.exp(-tt(.06)[:int(SR * .06)] / .018), (int(SR * q), len(o)))[:len(o)]) for q, f in zip(rng.uniform(0, d - .08, n), rng.uniform(220, 700, n))]; return o[:int(SR * d)]
def back(d): return (filt(noise(d), [300, 5200], "band") * (tt(d) / d) ** 2)
def rise(d, a, b): t = tt(d); f = a * (b / a) ** (t / d); return (np.sin(pi2 * np.cumsum(f) / SR) + .4 * np.sin(pi2 * 2 * np.cumsum(f) / SR)) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .05)
def splat(): t = tt(.14); return filt(noise(.14), [200, 1800], "band") * np.exp(-t / .03) + .5 * np.sin(pi2 * np.cumsum(240 * np.exp(-t / .06)) / SR) * np.exp(-t / .04)
def buzz(d=.3): t = tt(d); return np.sign(np.sin(pi2 * 116 * t)) * .5 * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .03)
def burst(t0, d, k=1.): add(blast(d) * np.interp(tt(d), [0, .16, .24, d], [1, 1, k, k]), t0, .62); add(boom(2.) * np.interp(tt(2.), [0, .2, .3, 2.], [1, 1, k, k]), t0, .28); add(clang(), t0 + .01, .15 * k); add(jet(max(.5, d * .6)), t0 + .03, .15 * k * k); [add(splat(), t0 + q, .12 * k) for q in (.16, .24, .30, .37, .46, .55)]
add(boom(1.3), .01, .14); add(gas(F.BOMB), 0, .05); add(whistle(F.BOMB - .05), .03, .055); add(rumble(F.BOMB), 0, .20); burst(F.BOMB, 1.9, .42); add(back(.42), F.BACK, .13); add(whoosh(.45), F.BACK + .40, .07); add(simmer(F.T2 - F.BACK - .8), F.BACK + .8, .07); add(thud(), F.DAL - .02, .22); add(pop(420), F.DAL, .09)
add(gas(F.TUBE - F.T2), F.T2, .030); add(simmer(F.TUBE - F.T2), F.T2, .075); add(ting(1175, .9), F.HOT, .07); add(whoosh(.45), F.TUBE - .25, .06); add(whistle(max(.7, F.T3 - F.WHIS - .1)), F.WHIS, .085)
add(simmer(F.IN - F.T3, 34), F.T3, .10); add(rise(max(.5, F.IN - F.FOAM), 160, 420), F.FOAM, .028); add(tock(230), F.FULL + .1, .14); add(jet(max(.3, F.JAM - F.IN)), F.IN, .045); add(simmer(F.JAM - F.IN, 50), F.IN, .09); add(thud(), F.JAM, .30); add(buzz(), F.JAM + .08, .06)
add(tock(190), F.NOSEE + .25, .14); add(rumble(F.T5 - F.PRES, 1.2), F.PRES, .10); add(rise(max(.6, F.T5 - F.PRES), 110, 360), F.PRES, .036); add(creak(.6), F.PRES + .5, .05)
add(whoosh(.45), F.VALVE - .3, .06); add(ting(1318, .9), F.VALVE, .09); add(rise(max(.5, F.MELT - F.VALVE - .4), 240, 520), F.VALVE + .4, .024); add(pop(300), F.MELT, .12); add(jet(max(.9, F.T6 - F.MELT - .15), .8), F.MELT + .12, .12); add(chime(), F.FREE + .15, .10)
add(buzz(.16), F.FAKE, .05); add(tock(210), F.OLD - .3, .14); q = A(6, "तो") - .05; add(rumble(F.FLY - q), q, .22); add(creak(.4), F.FLY - .45, .06); burst(F.FLY, 2.2)
add(simmer(F.LOOK - F.T7), F.T7, .07); add(pop(480), F.HALF, .09); add(chime(), F.NOT, .09); add(whoosh(.4), F.LOOK - .3, .05); add(ting(1568, 1.1), F.THRU, .09); add(chime(), F.THRU + .12, .07)
add(paper(.35), F.LAST, .07); [add(pop(470 + 70 * i), q + .05, .07) for i, q in enumerate((F.LAST + .12, F.LAST + .34, F.YEAR))]; add(whistle(.55), F.LAST + .5, .020); add(pop(620), F.REAL + .25, .09); add(chime(), Zl(7) + .15, .12)
finish(mus, fx, .26)
