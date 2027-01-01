"""Soundtrack for the brake-fail short: an engine that follows the real speed, clicks for every step. python3 sound.py -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl = F.A, F.Z; HAPPY, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "bare", LOW, 0), (F.T3, "tease", LOW, 0), (F.T5, "bare", LOW, 0), (F.T6, "tease", HAPPY, 0), (F.T7, "home", HAPPY, 0)])
holes(mus, [(F.BR - .1, F.SEE + .9, .15), (A(1, "तुम", 2) - .1, Zl(1) + .1, .1), (A(2, "मत") - .1, A(2, "मत") + .6, .3), (A(5, "नहीं") - .1, A(5, "नहीं") + .6, .3), (F.STOP - .2, F.STOP + .8, .2)])
def motor(t0, t1):
    """engine and wind: the pitch follows the speed and jumps up with every lower gear"""
    d = t1 - t0; t = tt(d); q = np.arange(t0, t1, .02); v = np.array([F.D.at(x)[0] for x in q]); g = np.where(q < F.G3, 1., np.where(q < F.G2, 1.38, 1.95)); f = np.interp(t, q - t0, 24 + v * .62 * g); k = np.ones(9) / 9; f = np.convolve(np.pad(f, 4, "edge"), k, "valid")[:len(t)]; ph = np.cumsum(f) / SR * pi2
    o = sum(np.sin(ph * n + n * .7) / n ** 1.1 for n in (1, 2, 3, 4, 6, 8)); vol = np.interp(t, q - t0, np.clip(v / 65, 0, 1.15)); wind = filt(noise(d), [300, 2200], "band"); return (filt(o, [50, 1100], "band") * .42 * (.35 + .65 * vol) * (vol > .01) + wind * .55 * vol ** 1.6) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .2)
def skid(d): t = tt(d); return filt(noise(d), [900, 2600], "band") * (.6 + .4 * np.sin(pi2 * 23 * t)) * np.minimum(1, t / .03) * np.clip((d - t) / (d * .5), 0, 1)
def hooter(d): t = tt(d); return sum(np.sign(np.sin(pi2 * f * t)) * .5 + np.sin(pi2 * f * t) for f in (415, 523)) * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .03)
def clack(): return filt(noise(.05), [700, 5000], "band") * np.exp(-tt(.05) / .010)
def ratchet(n, d): o = np.zeros(int(SR * (d + .1))); [o.__iadd__(np.pad(clack() * .8, (int(SR * d * i / n), len(o)))[:len(o)]) for i in range(n)]; return o
add(boom(1.5), .02, .20); add(motor(0, F.STOP + .05), .0, .085); add(tock(150), F.BR, .16); add(thud(), F.DROP + .14, .30); add(boom(2.2), F.SEE - .02, .30); add(swell(.5), A(1, "तुम", 2) - .48, .09); add(boom(1.6), A(1, "तुम", 2), .24)
add(clack(), A(2, "मत"), .2); add(tock(220), A(2, "मत"), .14); add(clack(), A(2, "लॉक"), .26); add(thud(), A(2, "लॉक"), .16)
[add(tock(170 if i % 2 == 0 else 250), q, .13) for i, q in enumerate(F.PUMP)]; add(chime(), A(3, "प्रेशर") + .05, .10)
for q in (F.G3, F.G2): add(clack(), q - .22, .22); add(tock(190), q + .06, .17)
add(ratchet(5, .12), A(5, "झटके") - .04, .12); add(tock(220), A(5, "नहीं"), .15); add(ratchet(4, max(.6, F.WHAT - F.SLOW)), F.SLOW + .05, .13); add(skid(1.15), F.WHAT + .30, .10); add(whoosh(.5), A(5, "घूम") - .2, .06)
add(hooter(.34), A(6, "हॉर्न") + .02, .035); add(hooter(.42), A(6, "हॉर्न") + .44, .035); h = A(6, "हैज़र्ड"); [add(tock(1300 if i % 2 == 0 else 1050), h + .12 + i * .25, .05) for i in range(int((F.STOP + .8 - h) / .25))]; add(chime(), F.STOP + .03, .14)
p, hb = A(7, "पंप"), A(7, "हैंडब्रेक"); add(paper(.35), F.T7 + .02, .07); [add(pop(470 + 70 * i), q + .28, .07) for i, q in enumerate((min(p, F.T7 + .8), hb, hb + .75))]; add(pop(620), A(7, "और") + .25, .09); add(tock(200), A(7, "न्यूट्रल"), .10); add(chime(), Zl(7) + .06, .12)
finish(mus, fx, .26)
