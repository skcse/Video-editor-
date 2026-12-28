"""Soundtrack for the Natwarlal film: a sneaky little heist tune (walking bass, finger snaps, brushes) and the tricks.
python3 sound.py  -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
from soundkit import *
A = 73.42; S = lambda n: A * 2 ** (n / 12); b = 60 / 116; start = CUT(1, 9)
# ---- instruments made for this film ----
def upright(f, d=.62): t = tt(d); x = sum(a * np.sin(pi2 * f * k * t * (1 + .0004 * k * k)) * np.exp(-t / q) for k, a, q in ((1, 1, .34), (2, .55, .22), (3, .28, .13), (4, .14, .08), (5, .08, .05))); return np.tanh(1.5 * x) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .06) + .10 * filt(noise(d), [600, 2600], "band") * np.exp(-t / .008)
def snap(): t = tt(.2); return filt(noise(.2), [1700, 4200], "band") * (np.exp(-t / .012) + .5 * np.exp(-((t - .011) / .003) ** 2)) + .5 * np.sin(pi2 * 1950 * t) * np.exp(-t / .010)
def brush(d=.16): t = tt(d); return filt(noise(d), [2600, 9000], "band") * np.sin(np.pi * (t / d) ** .6) ** 2
def bongo(f=310): t = tt(.24); return np.sin(pi2 * np.cumsum(f * (1 + .25 * np.exp(-t / .012))) / SR) * np.exp(-t / .055) + .2 * filt(noise(.24), [1500, 6000], "band") * np.exp(-t / .006)
def pizz(f, d=.5): t = tt(d); return sum(a * np.sin(pi2 * f * k * t) * np.exp(-t / q) for k, a, q in ((1, 1, .12), (2, .6, .07), (3, .35, .05), (4, .2, .03))) * np.minimum(1, t / .003)
def vibes(f, d=1.6): t = tt(d); return (np.sin(pi2 * f * t) * np.exp(-t / .7) + .3 * np.sin(pi2 * f * 4 * t) * np.exp(-t / .16)) * (1 + .22 * np.sin(pi2 * 5.4 * t)) * np.minimum(1, t / .003)
def splash(d=1.3): t = tt(d); return filt(noise(d), [350, 5200], "band") * (np.exp(-t / .10) + .5 * np.exp(-((t - .22) / .13) ** 2)) + .5 * np.sin(pi2 * np.cumsum(150 * np.exp(-t / .1) + 60) / SR) * np.exp(-t / .16)
def drops(n=12, d=.8):
    o = np.zeros(int(SR * (d + .3)))
    for i in range(n): t = tt(.1); q = np.sin(pi2 * np.cumsum(rng.uniform(700, 1700) * (1 + 6 * t)) / SR) * np.exp(-t / .02); k = int(SR * d * rng.random()); o[k:k+len(q)] += q * rng.uniform(.2, 1)
    return o
def slide(d=.22): t = tt(d); return filt(noise(d), [500, 2800], "band") * np.sin(np.pi * t / d) * (.7 + .3 * np.sin(pi2 * 60 * t))
def clunk(): t = tt(.4); return sum(a * np.sin(pi2 * f * t) * np.exp(-t / q) for f, a, q in ((520, .5, .09), (830, .5, .07), (1290, .35, .05), (190, .9, .08))) + filt(noise(.4), [300, 3500], "band") * np.exp(-t / .012)
def iron(d=1.2): t = tt(d); return sum(a * np.sin(pi2 * f * t + i) * np.exp(-t / q) for i, (f, a, q) in enumerate(((172, .8, .28), (263, .6, .24), (431, .5, .2), (702, .35, .14), (1130, .25, .1)))) + filt(noise(d), [150, 1800], "band") * np.exp(-t / .05)
def poof(d=.9): t = tt(d); return filt(noise(d), [180, 3000], "band") * np.minimum(1, t / .02) * np.exp(-t / .20) + .8 * np.sin(pi2 * np.cumsum(420 * np.exp(-t / .12) + 60) / SR) * np.exp(-t / .12)
def siren(d): t = tt(d); return filt(np.tanh(1.5 * np.sin(pi2 * np.cumsum(np.where((t * 2.6) % 1 < .5, 640, 860)) / SR)), 2600) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .15)
def horn(d=1.5): t = tt(d); return filt(sum(((t * f + i * .3) % 1 - .5) for i, f in enumerate((277, 349, 440))), 1800) * np.minimum(1, t / .08) * np.minimum(1, (d - t) / .35)
def scratch(): return chalk(.07)

# ---- the opening: a quiet evening, then the board ----
h = W(1, 7) + .06
for f, g in ((S(-12), .5), (S(0), .5), (S(7), .35), (S(12), .22), (S(15), .16)): put(mus, strings(f, start + .7, 640), 0, g * .8)
[put(mus, vibes(S(n)), x, .16, p) for x, n, p in ((.05, 24, -.3), (.05 + b, 27, .2), (.05 + 2 * b, 31, -.1), (.05 + 3 * b, 34, .3)) if x < h - .1]; add(whoosh(.40, 300, 2600), W(1, 7) - .50, .17); add(boom(1.1), h, .42); add(clunk(), h + .12, .22); add(splash(), W(1, 7) + .15, .34)      # the splash waits for the gap after "bech"; add(drops(), h + .15, .16)
# ---- the tune: swing, D minor ----
walk = [0, 3, 5, 6, 7, 5, 3, -2, 0, 7, 6, 5, 3, 2, 1, -1]; lick = {0: 24, 3: 27, 4: 26, 6: 24, 9: 21, 10: 22, 12: 18, 16: 24, 19: 29, 20: 30, 22: 29, 25: 27, 26: 24}; sw = lambda k: (k // 2) * b + (k % 2) * b * .64; n = 0
calm = [(CUT(5), CUT(5, 3)), (CUT(6), CUT(6, 10)), (CUT(7), CUT(7, 3)), (CUT(8, 7), D)]; low = lambda t: any(x <= t < y for x, y in calm)
while (t := start + sw(n)) < D - .3:
    q, e = low(t), n % 32
    if n % 2 == 0: put(mus, upright(S(walk[(n // 2) % 16])), t, .62 if not q else .46)
    if n % 4 == 2: put(mus, snap(), t, .34 if not q else .24, .25)
    if not q:
        put(mus, brush(.16 if n % 2 == 0 else .10), t, .13 if n % 2 == 0 else .08, -.3)
        if n % 8 in (3, 7): put(mus, bongo(300 if n % 8 == 3 else 390), t, .16, .4)
        if n % 8 == 0: put(mus, kick(), t, .30)
        if e in lick: put(mus, pizz(S(lick[e])), t, .26, -.2); put(mus, pizz(S(lick[e] - 12)), t, .12, .2)
    if n % 16 == 0: [put(mus, vibes(S(x), 2.4), t, .075, p) for x, p in (((15, -.3), (19, .1), (22, .3)) if (n // 16) % 2 == 0 else ((14, -.3), (17, .1), (21, .3)))]
    n += 1
holes(mus, ((W(4, 8) - .06, W(4, 8) + .22, .35), (W(4, 13) - .06, W(4, 13) + .26, .35), (W(2, 1) - .12, W(2, 1) + .35, .15), (W(3, 8) - .30, W(3, 8) + .55, .05), (W(4, 9), W(4, 10) - .04, .15), (W(6, 13), W(6, 16) + .55, .06), (W(7, 4) - .05, W(7, 4) + .35, .15), (W(9, 4), W(9, 5), .3), (W(9, 8) - .10, W(9, 8) + .45, .10)))

# ---- effects (soft noise never sits on the first letter of a word) ----
for l, j in ((2, 2), (3, 4), (4, 5), (6, 8)): add(whoosh(.34), CUT(l, j) - .38, .20, rng.uniform(-.3, .3))
for l, j in ((2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0)): add(swell(.36), CUT(l, j) - .34, .20); add(pop(300), CUT(l, j) + .08, .10)
for x, g in ((W(1, 9) + .02, .5), (W(1, 12) + .02, .55), (W(1, 13) + .10, .8)): add(thud(), x, g); add(flap(), x, g * .3)
add(pop(420), W(2, 1), .26); add(vibes(S(27)), W(2, 1) + .25, .12)
k = W(2, 3); add(clunk(), k - .16, .30); T_ = max(.9, CUT(2, 6) - k); [add(slide(), k - .1 + T_ * (i + .15) / 4, .17, (-1) ** i * .4) for i in range(4)]
a = CUT(2, 9); [add(pop(360 + 60 * (i % 3)), x + .16, .26) for i, x in enumerate((CUT(2, 6), a, a + .42, a + .84, a + 1.26, a + 1.68)) if x < CUT(3) - .2]
add(thud(), CUT(3) + .06, .34); add(whoosh(.45, 200, 2400), CUT(3, 4) - .50, .22); add(paper(.4), CUT(3, 4) - .06, .16); h = W(3, 5) + .12; add(thud(), h, .7); add(flap(), h, .25)
h = W(3, 8); add(poof(), h - .05, .34); add(vibes(S(36)), h + .45, .12)
add(siren(max(.8, CUT(4, 5) - CUT(4) - .1)), CUT(4), .055); [add(pop(260 + 18 * i), CUT(4) - .05 + .07 * i, .16, (i % 4 - 1.5) * .3) for i in range(8)]
v = max(.5, W(4, 8) - CUT(4, 5) + .25); [add(flap(), CUT(4, 5) - .02 + v * (i + 1) / 11, .13, (-1) ** i * .15) for i in range(11) if CUT(4, 5) + v * (i + 1) / 11 < W(4, 8) - .10]; add(thud(), W(4, 8) + .24, .3)
a, z = W(4, 10) - .10, max(.6, W(4, 13) - W(4, 10) + .30); [add(scratch(), a + z * (1 - (1 - i / 23) ** (1 / 1.4)), .08, rng.uniform(-.4, .4)) for i in range(23) if a + z * (1 - (1 - i / 23) ** (1 / 1.4)) < W(4, 13) - .12]; add(boom(1.2), W(4, 13) + .30, .4)
o = W(5, 3) - .05; add(iron(), CUT(5) + .05, .22); add(creak(.6), o - .02, .15); add(iron(1.4), o + .55, .24); st = CUT(5, 6) - .15; [add(tock(520 if i % 2 else 470), st + i / 15, .24 * (1 - i / 40), -.6 + 1.2 * ((i % 8) / 8)) for i in range(19) if st + i / 15 < CUT(6)]
add(boom(1.1), W(6, 0), .28); add(horn(1.5), CUT(6, 8) - .10, .07); [add(tock(240), CUT(6, 8) + .3 + i * .17, .10) for i in range(6)]; h = W(6, 16); add(poof(), h - .05, .34); add(vibes(S(36)), h + .40, .12)
add(bell(392), CUT(7) + .12, .14); h = W(7, 3); add(bell(392), h, .16); add(bell(330), W(7, 4), .16); add(thud(), W(7, 4), .35); add(tock(700), W(7, 7), .22); add(tock(860), W(7, 13), .22)
add(clunk(), CUT(8) + .35, .16); add(paper(.45), CUT(8, 7) - .05, .16); [add(pop(300 + 50 * i), W(8, 10) + i * .11, .22) for i in range(3)]
add(drops(8, .6), CUT(9) + .1, .08); h = W(9, 8); add(whoosh(.5, 300, 3400), h + .35, .22); add(vibes(S(24)), h, .14); add(vibes(S(30)), h + .25, .13); add(swell(.5), D - .54, .14)
finish(mus, fx)
