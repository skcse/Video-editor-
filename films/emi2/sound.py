"""Soundtrack for the no-cost EMI film (second script): shiny mall-music disco (funk guitar, slap bass, bright bells) that keeps getting interrupted by the bill.
python3 sound.py  -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
from soundkit import *
A = 87.31; S = lambda n: A * 2 ** (n / 12); b = 60 / 118; start = CUT(2)
# ---- instruments made for this film ----
def slapb(f, d=.30): t = tt(d); return np.tanh(2.4 * (np.sin(pi2 * f * t) + .5 * np.sin(pi2 * 2 * f * t) * np.exp(-t / .08) + .3 * np.sin(pi2 * 3 * f * t) * np.exp(-t / .04))) * np.exp(-t / .15) * np.minimum(1, t / .003) + .16 * filt(noise(d), [1200, 5000], "band") * np.exp(-t / .006)
def chick(fs, d=.10): t = tt(d); return filt(sum(((t * f * k) % 1 - .5) for f in fs for k in (1, 2.003)), [700, 4200], "band") * np.exp(-t / .028) * np.minimum(1, t / .002)
def bright(f, d=.7): t = tt(d); return (np.sin(pi2 * f * t + 1.6 * np.sin(pi2 * f * 3.5 * t) * np.exp(-t / .06)) * np.exp(-t / .22) + .3 * np.sin(pi2 * f * 2 * t) * np.exp(-t / .12)) * np.minimum(1, t / .002)
def pad(fs, d): t = tt(d); return filt(sum(((t * f * k + r) % 1 - .5) for f in fs for k, r in ((1, 0), (1.005, .4))), 1500) * np.minimum(1, t / .25) * np.minimum(1, (d - t) / .3)
def coin(f=2300): t = tt(.6); return sum(a * np.sin(pi2 * f * k * t) * np.exp(-t / q) for k, a, q in ((1, 1, .14), (1.53, .6, .10), (2.31, .4, .06))) * np.minimum(1, t / .001)
def printer(d): t = tt(d); return filt(noise(d) * (np.sin(pi2 * 46 * t) > .2) + .8 * np.sign(np.sin(pi2 * 880 * t)) * (np.sin(pi2 * 23 * t) > .4) * .3, [700, 5200], "band") * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .03)
def kaching(): o = np.zeros(int(SR * 1.3)); [o.__iadd__(np.pad(q, (int(SR * at_), len(o)))[:len(o)]) for at_, q in ((0, filt(noise(.05), [600, 5000], "band") * np.exp(-tt(.05) / .01)), (.07, ting(2100, 1.1)), (.085, ting(2660, 1.1) * .8))]; return o
def beep(f=1320, d=.09): t = tt(d); return np.sin(pi2 * f * t) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .01)
def buzz(d=.42): t = tt(d); return filt(np.sign(np.sin(pi2 * 116 * t)) + np.sign(np.sin(pi2 * 123 * t)), 1100) * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .04)
def rollc(d): o = np.zeros(int(SR * (d + .5))); n = int(d / .045); [o.__iadd__(np.pad(coin(rng.uniform(1500, 2700)) * rng.uniform(.3, 1), (int(SR * (i * .045 + rng.uniform(0, .02))), len(o)))[:len(o)]) for i in range(n)]; return o

# ---- the opening: a jingle, then what is under the counter ----
dip = W(1, 3) - .22; J = ((.03, 24), (.03 + b / 2, 28), (.03 + b, 31), (.03 + 1.5 * b, 36), (.03 + 2 * b, 33), (.03 + 2.5 * b, 36), (.03 + 3 * b, 40))
for x, n in J:
    if x < dip - .1: put(mus, bright(S(n)), x, .5, .2); put(mus, bright(S(n - 12)), x, .22, -.2)
[put(mus, chick([S(12), S(16), S(19)]), .03 + b * (i + .5), .22, -.3) for i in range(int(dip / b))]; add(shimmer(.8), .05, .05); add(swell(.5), dip - .1, .14); add(rollc(max(.8, start - dip - .4)), dip + .38, .10); put(mus, pad([S(-12), S(-5), S(0)], start - dip + .3), dip, .30); add(boom(1.0), dip + .45, .20); add(kaching(), W(1, 8) + .34, .12)
# ---- the tune: F major, four on the floor ----
prog = [(0, (0, 4, 7)), (-3, (0, 3, 7)), (5, (0, 4, 7)), (-5, (0, 4, 10))]; hook = {0: 24, 3: 28, 6: 31, 8: 33, 11: 31, 14: 28, 16: 24, 19: 28, 22: 33, 24: 36, 28: 31}; n = 0
odd = [(CUT(2, 16), CUT(3)), (CUT(3, 7), CUT(4)), (CUT(5), CUT(5, 4)), (CUT(6), CUT(6, 7)), (CUT(8, 4), CUT(8, 5))]; off = lambda t: any(x <= t < y for x, y in odd); warm = lambda t: CUT(7) <= t < CUT(8)
while (t := start + n * b / 4) < D - .3:
    k = n % 16; r, ch = prog[(n // 16) % 4]; q = off(t); wm = warm(t); v = [S(12 + r + j) for j in ch]
    if not q:
        if k % 4 == 0 and not wm: put(mus, kick(), t, .50)
        if k in (4, 12): put(mus, clap(), t, .12 if not wm else .06)
        if k % 4 == 2: put(mus, hat(.03), t, .08, .2)
        if k in (0, 3, 6, 7, 10, 14): put(mus, slapb(S(r + (12 if k in (3, 7, 14) else 0))), t, .44 if not wm else .30)
        if k in (2, 5, 8, 11, 13) and not wm: put(mus, chick(v), t, .17, -.35)
        if k == 0: put(mus, pad(v, b * 4.1), t, .055 if not wm else .10)
        if (e := n % 32) in hook and not wm: put(mus, bright(S(hook[e] + (0 if (n // 32) % 2 == 0 else -5 if e > 16 else 0))), t, .20, .3)
        if wm and k in (0, 6, 10): put(mus, bright(S(24 + r + ch[(0, 6, 10).index(k)])), t, .10, .2)
    elif k in (0, 8): put(mus, slapb(S(-12 + (0 if k == 0 else 1)), .4), t, .40)
    elif k % 2 == 0: put(mus, tock(900), t, .05)
    n += 1
holes(mus, ((W(3, 12) - .16, W(3, 13) + .25, .04), (W(4, 4) - .08, W(4, 4) + .30, .25), (W(4, 7) - .06, W(4, 9) + .2, .35), (W(4, 14) - .06, W(4, 15) + .2, .4), (W(5, 2) - .06, W(5, 3) + .2, .35), (W(5, 8) - .06, W(5, 8) + .35, .35), (W(6, 10) - .05, W(6, 11) + .2, .4), (W(8, 5) - .10, W(8, 8) + .2, .10), (W(9, 3) - .06, W(9, 7) + .2, .4)))

# ---- effects (soft noise never sits on the first letter of a word) ----
for l, j in ((2, 0), (3, 0), (4, 0), (5, 0), (6, 7), (8, 0), (9, 0)): add(swell(.32), CUT(l, j) - .36, .11); add(pop(300), W(l, j) + .24, .07)
for l, j in ((2, 6), (2, 16), (3, 7), (4, 10), (6, 0), (7, 0), (9, 8)): add(whoosh(.32), CUT(l, j) - .38, .14, rng.uniform(-.3, .3))
add(kaching(), W(2, 3) + .32, .10); [add(pop(360 + 30 * i), CUT(2, 6) + .04 + i * .075, .11, ((i % 3) - 1) * .4) for i in range(6)]; [add(beep(1180 + 60 * i, .05), W(2, 10) + .16 + i * .05, .035) for i in range(6)]
z = max(.25, W(2, 14) - W(2, 12) - .34); [add(tock(620 + 50 * i), W(2, 12) + .28 + z * i / 6, .09) for i in range(6)]; add(ting(1976, .8), W(2, 14) + .56, .07); add(paper(.35), CUT(2, 16) + .02, .08)
d = W(3, 3); add(thud(), d + .14, .26); add(flap(), d + .20, .10); add(pop(620), W(3, 6) + .26, .09); add(whoosh(.45, 300, 3000), W(3, 6) + .20, .09); add(pop(480), W(3, 9) + .30, .14)
h = CUT(3, 12) + .16; add(thud(), h, .40); add(boom(1.2), h, .42)
add(chalk(.20), W(4, 4) + .34, .04); [add(coin(1900 + 90 * (i % 5)), W(4, 5) + .62 + i * .13, .045, .4 - i * .08) for i in range(4)]; add(thud(), W(4, 7) + .14, .22); [add(coin(2100 + 110 * (i % 4)), W(4, 11) + .70 + i * .13, .04, -.4 + i * .1) for i in range(5)]; add(thud(), W(4, 14) + .14, .24)
add(pop(520), W(5, 2) + .32, .16); add(whoosh(.3), W(5, 4) + .10, .07); add(ting(1760, .9), W(5, 8) + .40, .08)
add(pop(420), W(6, 1) + .34, .14); h = W(6, 10) + .06; add(thud(), h + .02, .42); add(tock(230), h, .30); add(kaching(), W(6, 11) + .30, .10)
add(printer(.40), W(7, 2) + .16, .05); add(beep(990), W(7, 9) + .34, .05); add(printer(.36), W(7, 9) + .40, .05); add(beep(990), W(7, 13) - .10, .05); add(printer(.36), W(7, 15) + .50, .05)
h = W(8, 4) - .05; add(creak(.35), h - .30, .05); add(boom(1.0), h + .42, .36); add(thud(), h + .42, .30); add(ring(.18), h + .30, .03); h = W(8, 5); add(thud(), h + .06, .30); add(kaching(), h + .46, .11)
add(pop(560), W(9, 3) + .30, .14); add(chalk(.20), W(9, 10) - .20, .04); add(ting(2350, 1.), W(9, 10) + .36, .07); h = W(9, 11); [put(mus, bright(S(n)), h + .62 + i * b / 2, .26, .2) for i, n in enumerate((24, 28, 31, 36))]
finish(mus, fx)
