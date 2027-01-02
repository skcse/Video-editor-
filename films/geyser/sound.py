"""Soundtrack for the geyser short: a rattling tank, drops that ring in time with the picture, the burst, the steam. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl = F.A, F.Z; HAPPY, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "bare", LOW, 0), (F.T2, "tease", HAPPY, 0), (F.T5, "bare", LOW, 0), (F.T7, "home", HAPPY, 0)])
holes(mus, [(F.BOMB - .15, F.GUARD - .1, .12), (F.FAIL - .1, Zl(1) + .1, .3), (F.STUCK - .1, F.STUCK + .5, .3), (F.DRIP - .25, Zl(4) + .1, .35), (F.PLUG - .3, F.T6, .25), (F.BURST - .35, F.T7 - .05, .10)])
def rumble(d, k=1.5): t = tt(d); u = t / d; return (filt(noise(d), [40, 260], "band") * 1.3 + filt(noise(d), [900, 3800], "band") * .35 * (np.sin(pi2 * 21 * t) > .3)) * u ** k * np.minimum(1, (d - t) / .03)
def blast(d): t = tt(d); return (filt(noise(d), [30, 420], "band") * 1.7 * np.exp(-t / .5) + filt(noise(d), [300, 2500], "band") * .55 * np.exp(-t / .2)) * np.minimum(1, t / .008)
def jet(d): t = tt(d); return filt(noise(d), [1400, 8500], "band") * np.minimum(1, t / .03) * np.exp(-t / (d * .55)) * np.minimum(1, (d - t) / .1)
def hum(d): t = tt(d); return (np.sin(pi2 * 100 * t) + .5 * np.sin(pi2 * 200 * t) + .25 * np.sin(pi2 * 300 * t)) * np.minimum(1, t / .08) * np.minimum(1, (d - t) / .05)
def simmer(d): o = np.zeros(int(SR * d) + SR); n = int(d * 20); [o.__iadd__(np.pad(np.sin(pi2 * np.cumsum(np.linspace(f, f * 1.7, int(SR * .06))) / SR) * np.exp(-tt(.06)[:int(SR * .06)] / .018), (int(SR * q), len(o)))[:len(o)]) for q, f in zip(rng.uniform(0, d - .08, n), rng.uniform(260, 760, n))]; return o[:int(SR * d)]
def plink(f): t = tt(.30); return np.sin(pi2 * np.cumsum(f * (1 + .55 * np.exp(-t / .016))) / SR) * np.exp(-t / .07) + .25 * np.sin(pi2 * f * 2.4 * t) * np.exp(-t / .03)
def click(f=2200): return filt(noise(.05), [700, 7000], "band") * np.exp(-tt(.05) / .007) + .3 * np.sin(pi2 * f * tt(.05)) * np.exp(-tt(.05) / .006)
def back(d): return (filt(noise(d), [300, 5200], "band") * (tt(d) / d) ** 2)
def rise(d, a, b): t = tt(d); f = a * (b / a) ** (t / d); return (np.sin(pi2 * np.cumsum(f) / SR) + .4 * np.sin(pi2 * 2 * np.cumsum(f) / SR)) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .05)
def buzz(d=.26): t = tt(d); return np.sign(np.sin(pi2 * 116 * t)) * .5 * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .03)
def pour(d): t = tt(d); return filt(noise(d), [350, 4200], "band") * (.7 + .3 * np.sin(pi2 * 7.3 * t)) * np.minimum(1, t / .12) * np.minimum(1, (d - t) / .12)
add(boom(1.3), .01, .16); add(rumble(F.BOMB), .0, .22); add(blast(1.9), F.BOMB, .62); add(jet(F.BACK - F.BOMB + .1), F.BOMB + .03, .16); add(back(.42), F.BACK, .13); add(whoosh(.45), F.GUARD - .3, .07); [add(pop(420 + 90 * i), F.GUARD + .12 + .18 * i, .09) for i in range(3)]; [add(buzz(.13), F.FAIL + .14 * i, .05) for i in range(3)]; add(thud(), F.FAIL + .28, .2)
add(hum(F.OFF1 - F.T2), F.T2, .030); add(click(), F.OFF1 - .02, .34); add(chime(), F.OFF1 + .08, .07); add(pop(520), F.SEC, .07); add(hum(F.CUTS - F.STUCK + .08), F.STUCK - .08, .042); add(buzz(), F.STUCK, .06); add(click(1500), F.CUTS - .02, .42); add(thud(), F.CUTS, .16); add(chime(), F.CUTS + .12, .07)
add(buzz(.14), F.T3 + .08, .05); add(buzz(.14), F.T3 + .26, .05); add(hum(F.T4 - F.T3), F.T3, .018); add(simmer(F.THIRD - F.T3), F.T3, .07); add(creak(.6), F.SWELL, .04); add(pop(360), F.CUPS, .12); add(ting(1318, .9), F.CUPS + .08, .08); add(rise(max(.5, F.THIRD - F.T4 - .1), 150, 420), F.T4, .030); add(creak(.7), F.T4 + .5, .05); add(whoosh(.45), F.THIRD - .4, .06)
on = [d for d in F.DROPS if F.DRIP - .1 <= d < F.PLUG - .2]; [add(plink((880, 988, 784)[i % 3]), d + .40, .12) for i, d in enumerate(on)]; add(chime(), F.DRIP + .58, .08); add(creak(.55), F.PLUG - .25, .10); add(thud(), F.PLUG + .30, .30); add(buzz(.35), F.PLUG + .32, .07); add(rise(max(.5, F.BURST - F.PLUG - .5), 110, 620), F.PLUG + .45, .034)
add(rumble(F.BURST - F.T6, 2.), F.T6, .26); add(simmer(F.BURST - F.T6), F.T6, .09); add(creak(.8), F.BURST - 1., .09); add(blast(3.), F.BURST, .70); add(boom(2.4), F.BURST, .34); add(jet(max(1., F.T7 - F.BURST)), F.BURST + .03, .17); add(ting(988, 1.), F.STEAM, .07)
e = .46; b0 = (F.DRIP - .05) % e; [add(plink((880, 988, 784)[i % 3]), b0 + i * e + .40, .10) for i in range(int(F.T7 / e), int(F.LEVER / e)) if F.T7 <= b0 + i * e + .40 < F.LEVER]; add(chime(), A(7, "टपकने"), .09); add(creak(.4), F.LEVER - .12, .07); add(click(900), F.LEVER + .22, .2); add(pour(max(.5, F.LAST - F.LEVER - .2)), F.LEVER + .12, .11)
add(paper(.35), F.LAST, .07); [add(pop(470 + 70 * i), q + .05, .07) for i, q in enumerate((F.LAST + .12, F.LAST + .34, A(7, "स्विच")))]; add(click(1200), F.SWOFF, .36); add(pop(620), Zl(7) + .25, .09); add(chime(), Zl(7) + .30, .12)
finish(mus, fx, .26)
