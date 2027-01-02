"""Soundtrack for the MCB short: crackle, a heart, switches that fall with a clack. python3 sound.py -> audio/mix.wav"""
import sys, math, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
import film as F
from tune import *
A, Zl = F.A, F.Z; HAPPY, LOW = [(0, MJ), (-3, MN), (5, MJ), (-5, SV)], [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]
chapters([(0, "bare", LOW, 0), (F.T2, "tease", HAPPY, 0), (F.T3, "bare", LOW, 0), (F.T4, "tease", HAPPY, 0), (F.T7, "home", HAPPY, 0)])
holes(mus, [(F.ZAP - .1, F.WHY - .1, .2), (F.WHY - .1, Zl(1) + .1, .12), (F.DOWN - .2, F.DOWN + .5, .2), (F.LIFE, F.TENTH, .3), (F.TRIP - .25, F.TRIP + .5, .12), (F.NOT - .2, F.NOT + .8, .3)])
def crackle(d): t = tt(d); g = np.interp(t, np.arange(0, d + .05, .018), (rng.uniform(0, 1, len(np.arange(0, d + .05, .018))) > .45) * rng.uniform(.3, 1, len(np.arange(0, d + .05, .018)))); return (filt(noise(d), [1200, 9000], "band") * g + .5 * np.sign(np.sin(pi2 * 100 * t)) * .35 * (.6 + .4 * g)) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .05)
def snap(): t = tt(.25); return filt(noise(.25), [300, 8000], "band") * np.exp(-t / .03) * 1.4 + np.sin(pi2 * 90 * t) * np.exp(-t / .05)
def clack(k=1.): t = tt(.16); return filt(noise(.16), [500, 6000], "band") * np.exp(-t / .010) + .9 * np.sin(pi2 * 170 * k * t) * np.exp(-t / .035) + .4 * np.pad(filt(noise(.12), [900, 7000], "band") * np.exp(-tt(.12) / .008), (int(SR * .05), 0))[:len(t)]
def hum(d, f=100): t = tt(d); return (np.sin(pi2 * f * t) + .5 * np.sin(pi2 * 2 * f * t) + .25 * np.sin(pi2 * 3 * f * t)) * np.minimum(1, t / .08) * np.minimum(1, (d - t) / .05)
def rise(d, a, b): t = tt(d); f = a * (b / a) ** (t / d); return (np.sin(pi2 * np.cumsum(f) / SR) + .4 * np.sin(pi2 * 2 * np.cumsum(f) / SR)) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .05)
def lub(k=1.): t = tt(.16); return np.sin(pi2 * np.cumsum(62 * k * (1 + .5 * np.exp(-t / .02))) / SR) * np.exp(-t / .05)
def blip(f=1046): t = tt(.10); return np.sin(pi2 * f * t) * np.minimum(1, t / .005) * np.minimum(1, (.10 - t) / .03)
add(snap(), F.ZAP0 - .02, .42); add(crackle(F.SEEM - F.ZAP0), F.ZAP0, .15); add(clack(), F.SEEM, .12); add(pop(520), F.SEEM + .22, .08); add(snap(), F.ZAP - .02, .55); add(boom(1.4), F.ZAP, .22); add(crackle(F.WHY - F.ZAP + .3), F.ZAP, .15); add(thud(), F.WHY - .03, .24)
add(whoosh(.45), F.T2 - .1, .06); add(tock(220), F.NOTYOU, .15); add(hum(F.DOWN - F.T2), F.T2, .022); add(ting(988, .8), F.WIRE, .06); add(rise(max(.5, F.DOWN - F.SIX), 120, 480), F.SIX, .034); add(clack(), F.DOWN - .01, .55); add(thud(), F.DOWN, .22); add(chime(), F.DOWN + .14, .08)
t = F.T3; b = (F.T3 * 1.5) % 1
while t < F.T4:      # the heart beats with the picture, then only trembles
    n = math.ceil(t * 1.5 - .12 + 1e-6); q = (n + .12) / 1.5
    if q > F.LIFE + .3 or q > F.T4: break
    add(lub(), q, .30); add(lub(1.25), q + .13, .18); add(blip(), q, .030); t = q + .05
q = F.LIFE + .35
while q < F.BLIND: add(lub(rng.uniform(1.1, 1.7)), q, .14); add(blip(rng.uniform(900, 1300)), q, .018); q += rng.uniform(.09, .15)
add(crackle(F.BLIND - F.T3 + .6), F.T3, .035); add(thud(), F.TENTH, .24); add(pop(460), F.BLIND + .06, .08); add(tock(300), F.BLIND + .5, .10)
add(ting(1175, .9), F.WHO, .09); add(pop(600), F.WHO + .05, .09); add(whoosh(.45), F.LOOK - .35, .06); add(hum(F.TRIP - F.LOOK), F.LOOK, .018); add(pop(440), F.GONE - .08, .09); add(pop(560), F.CAME - .08, .09); add(chime(), F.CAME + .45, .08)
add(tock(260), F.LESS, .16); [add(blip(740), F.LESS + .1 + i * .26, .035) for i in range(int(max(1, (F.TRIP - F.LESS - .1) / .26)))]; add(crackle(max(.4, F.TRIP - F.BODYT)), F.BODYT, .05); add(clack(.9), F.TRIP - .01, .60); add(thud(), F.TRIP, .26); add(chime(), F.TRIP + .2, .10)
add(pop(520), F.BTN, .07); add(whoosh(.4), F.BTN - .4, .05); add(ting(1318, .8), F.NAME, .08); add(clack(1.5), F.PRESS - .06, .22); add(clack(.9), F.PRESS + .05, .55); add(chime(), F.FELL, .11); add(clack(1.5), F.NOT, .22); add(np.sign(np.sin(pi2 * 116 * tt(.3))) * .5 * np.minimum(1, (.3 - tt(.3)) / .03), F.NOT + .18, .07); add(pop(480), F.CALL, .08)
add(tock(230), F.T7 + .15, .12); add(clack(), A(7, "जल्दी"), .25); add(chime(), A(7, "जल्दी") + .08, .09); k = A(7, "जाओ"); add(paper(.35), k - .12, .07); [add(pop(470 + 70 * i), k + .05 + .24 * i, .07) for i in range(3)]; add(pop(620), A(7, "बोर्ड") + .1, .09); add(chime(), Zl(7) + .1, .12)
finish(mus, fx, .26)
