"""The tune of the long films: one melody that changes its clothes in every chapter. Used by each long film's sound.py (upi-long has its own copy).
chapters([(start, mode, chords, has a title card), ...]); modes: tease, walk, tick, slap, funk, tense, bare, home"""
import sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
from soundkit import *
Rt = 87.31; S = lambda n: Rt * 2 ** (n / 12); b = 60 / 104
# ---- instruments ----
def slapb(f, d=.30): t = tt(d); return np.tanh(2.2 * (np.sin(pi2 * f * t) + .5 * np.sin(pi2 * 2 * f * t) * np.exp(-t / .08) + .3 * np.sin(pi2 * 3 * f * t) * np.exp(-t / .04))) * np.exp(-t / .15) * np.minimum(1, t / .003) + .12 * filt(noise(d), [1200, 5000], "band") * np.exp(-t / .006)
def chick(fs, d=.10): t = tt(d); return filt(sum(((t * f * k) % 1 - .5) for f in fs for k in (1, 2.003)), [700, 4200], "band") * np.exp(-t / .028) * np.minimum(1, t / .002)
def bright(f, d=.7): t = tt(d); return (np.sin(pi2 * f * t + 1.6 * np.sin(pi2 * f * 3.5 * t) * np.exp(-t / .06)) * np.exp(-t / .22) + .3 * np.sin(pi2 * f * 2 * t) * np.exp(-t / .12)) * np.minimum(1, t / .002)
def marim(f, d=.5): t = tt(d); return (np.sin(pi2 * f * t) * np.exp(-t / .14) + .35 * np.sin(pi2 * f * 3.93 * t) * np.exp(-t / .035)) * np.minimum(1, t / .002)
def pad(fs, d, br=1400): t = tt(d); return filt(sum(((t * f * k + r) % 1 - .5) for f in fs for k, r in ((1, 0), (1.005, .4))), br) * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .4)
def coin(f=2300): t = tt(.6); return sum(a * np.sin(pi2 * f * k * t) * np.exp(-t / q) for k, a, q in ((1, 1, .14), (1.53, .6, .10), (2.31, .4, .06))) * np.minimum(1, t / .001)
def printer(d): t = tt(d); return filt(noise(d) * (np.sin(pi2 * 46 * t) > .2) + .8 * np.sign(np.sin(pi2 * 880 * t)) * (np.sin(pi2 * 23 * t) > .4) * .3, [700, 5200], "band") * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .03)
def kaching(): o = np.zeros(int(SR * 1.3)); [o.__iadd__(np.pad(q, (int(SR * at_), len(o)))[:len(o)]) for at_, q in ((0, filt(noise(.05), [600, 5000], "band") * np.exp(-tt(.05) / .01)), (.07, ting(2100, 1.1)), (.085, ting(2660, 1.1) * .8))]; return o
def beep(f=1320, d=.09): t = tt(d); return np.sin(pi2 * f * t) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .01)
def chime(): o = np.zeros(int(SR * .9)); [o.__iadd__(np.pad(ting(f, .6), (int(SR * q), len(o)))[:len(o)]) for q, f in ((0, 1318), (.13, 1760))]; return o
def whirr(d): t = tt(d); return filt(noise(d), [300, 1800], "band") * (.6 + .4 * np.sin(pi2 * 9 * t)) * np.minimum(1, t / .15) * np.minimum(1, (d - t) / .2)
def motor(d): t = tt(d); return filt(((t * 58) % 1 - .5) + .5 * ((t * 87) % 1 - .5), 500) * (.8 + .2 * np.sin(pi2 * 7 * t)) * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .2)
def sting(k=0): o = np.zeros(int(SR * 1.5)); [o.__iadd__(np.pad(bright(S(n + k), 1.2) * g, (int(SR * q), len(o)))[:len(o)]) for q, n, g in ((0, 12, 1), (.10, 19, .9), (.20, 24, .9), (.32, 28, 1.), (.32, 31, .8))]; return o

# ---- the tune: steps from F, then the notes of the chord ----
MJ, MN, SV, SU = (0, 4, 7), (0, 3, 7), (0, 4, 10), (0, 5, 7)
hook = {0: 24, 3: 28, 6: 31, 8: 33, 11: 31, 14: 28, 16: 24, 19: 28, 22: 33, 24: 36, 28: 31}
def chapters(CH):
    for q, (s0, mode, prog, card_) in enumerate(CH):
        s1 = CH[q + 1][0] if q + 1 < len(CH) else D - .2; t0 = s0 + (1.15 if card_ else 0); n = 0
        while (t := t0 + n * b / 4) < s1 - .12:
            k = n % 16; bar = n // 16; r, ch = prog[bar % 4]; v = [S(12 + r + j) for j in ch]; e = n % 32; up = bar % 8 >= 4
            if mode in ("tease", "home"):
                if k == 0: put(mus, pad(v, b * 4.1), t, .09); put(mus, bass(S(r - 12), .9), t, .40)
                if k % 2 == 0: put(mus, marim(S(24 + r + (ch + (12,))[(k // 2) % 4])), t, .16, .25 * (-1) ** (k // 2))
                if up and k % 4 == 0: put(mus, kick(), t, .34)
                if up and k in (4, 12): put(mus, clap(), t, .07)
            elif mode == "walk":
                if k % 8 == 0: put(mus, kick(), t, .40)
                if k in (4, 12): put(mus, clap(), t, .08)
                if k in (0, 6, 8, 14): put(mus, slapb(S(r - (0 if k % 8 else 0))), t, .32)
                if k in (2, 3, 6, 10, 11, 14): put(mus, marim(S(24 + r + (ch + (12,))[(k * 3) % 4])), t, .18, .3)
                if k == 0: put(mus, pad(v, b * 4.1), t, .05)
                if up and e in hook: put(mus, bright(S(hook[e])), t, .11, -.3)
            elif mode == "tick":
                if k % 2 == 0: put(mus, tock(1500 if k % 4 else 2100), t, .10, .3)
                if k in (0, 10): put(mus, bass(S(r - 12), .7), t, .46)
                if k == 0: put(mus, pad(v, b * 4.1, 900), t, .10)
                if up and k in (4, 12): put(mus, clap(), t, .06)
                if up and k in (0, 8): put(mus, kick(), t, .34)
                if k in (3, 7, 14): put(mus, marim(S(24 + r + ch[(k // 3) % 3])), t, .13, -.3)
            elif mode in ("slap", "funk"):
                if k % 4 == 0: put(mus, kick(), t, .44)
                if k in (4, 12): put(mus, clap(), t, .10)
                if k % 4 == 2: put(mus, hat(.03), t, .07, .2)
                if k in (0, 3, 6, 7, 10, 14): put(mus, slapb(S(r + (12 if k in (3, 7, 14) else 0))), t, .40)
                if k in (2, 5, 8, 11, 13): put(mus, chick(v), t, .16 if mode == "funk" else .10, -.35)
                if k == 0: put(mus, pad(v, b * 4.1), t, .045)
                if e in hook and (mode == "funk" or up): put(mus, bright(S(hook[e] + (0 if (n // 32) % 2 == 0 else -5 if e > 16 else 0))), t, .15, .3)
            elif mode == "tense":
                if k % 2 == 0: put(mus, bass(S(r - 12), .2), t, .34 if k % 4 else .46)
                if k in (0, 8): put(mus, kick(), t, .44)
                if k in (4, 12): put(mus, clap(), t, .08)
                if k == 0: put(mus, strings(S(r), b * 4.1, 700), t, .16)
                if k % 4 == 2: put(mus, hat(.02), t, .06, .2)
                if up and k in (0, 3, 6, 10): put(mus, marim(S(24 + r + ch[(k // 3) % 3])), t, .13, .3)
            elif mode == "bare":
                if k == 0: put(mus, pad(v, b * 4.1, 1000), t, .12); put(mus, bass(S(r - 12), .9), t, .34)
                if k in (0, 8): put(mus, tock(900), t, .07)
                if k in (4, 12): put(mus, marim(S(24 + r + ch[(bar + k // 8) % 3])), t, .12, .2)
            n += 1
        if card_: put(mus, sting(0 if q % 2 else -3), s0 + .05, .34); add(boom(1.2), s0 + .05, .26); add(swell(.5), s0 - .45, .12)
def goodbye(t):
    """the last four notes, after the last word"""
    [put(mus, bright(S(n)), t + i * b / 2, .30, .2) for i, n in enumerate((24, 28, 31, 36))]; put(mus, pad([S(0), S(4), S(7), S(12)], 2.4), t + 1.5 * b, .10)
