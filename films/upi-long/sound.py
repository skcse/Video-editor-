"""Soundtrack for the long UPI film: one tune that changes its clothes in every chapter, chapter stings, and effects.
python3 sound.py  -> audio/mix.wav"""
import sys, pathlib
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
import film as F
from soundkit import *
A, Zl, CT = F.A, F.Z, F.CUT; Rt = 87.31; S = lambda n: Rt * 2 ** (n / 12); b = 60 / 104
# ---- instruments made for this film ----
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

# ---- the tune ----
# each chapter: start, what plays, chords (steps from F, chord notes)
MJ, MN, SV, SU = (0, 4, 7), (0, 3, 7), (0, 4, 10), (0, 5, 7)
CH = [(0, "tease", [(0, MJ), (-3, MN), (5, MJ), (-5, SV)]), (F.G(6), "walk", [(0, MJ), (5, MJ), (-3, MN), (-5, SV)]), (F.G(13), "tick", [(-3, MN), (-7, MJ), (0, MJ), (-5, MJ)]), (CT(20), "slap", [(0, MJ), (-3, MN), (5, MJ), (-5, SV)]), (F.G(27), "funk", [(0, SV), (0, SV), (5, SV), (-5, SV)]), (F.G(36), "tense", [(-3, MN), (-3, MN), (-7, MJ), (-5, SV)]), (CT(44), "bare", [(-3, MN), (-7, MJ), (0, MJ), (-5, SU)]), (CT(48), "home", [(0, MJ), (-3, MN), (5, MJ), (-5, SV)])]
hook = {0: 24, 3: 28, 6: 31, 8: 33, 11: 31, 14: 28, 16: 24, 19: 28, 22: 33, 24: 36, 28: 31}
for q, (s0, mode, prog) in enumerate(CH):
    s1 = CH[q + 1][0] if q + 1 < len(CH) else D - .2; card_ = mode in ("walk", "tick", "funk", "tense"); t0 = s0 + (1.15 if card_ else 0); n = 0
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
[put(mus, bright(S(n)), Zl(51) + .30 + i * b / 2, .30, .2) for i, n in enumerate((24, 28, 31, 36))]; put(mus, pad([S(0), S(4), S(7), S(12)], 2.4), Zl(51) + .30 + 1.5 * b, .10)
B_ = lambda l, w, n=1, a=.08, z=.35, g=.25: (A(l, w, n) - a, A(l, w, n) + z, g)       # a breath in the music under a word that matters
holes(mus, [B_(3, "दो", 1, .3, .5, .08), B_(4, "किसने"), (A(5, "दो", 2) - .1, Zl(5) - .6, .5), B_(6, "फ़्री", 1, .1, .4), B_(7, "आठ", 1, .45, 1.6, .06), B_(9, "नहीं"), B_(12, "हो", 1, .15, .5), B_(17, "बारह"), B_(19, "ख़र्चा", 1, .2, 1.1, .1), (A(22, "बीस") - .3, Zl(22) + .1, .25), B_(23, "एक", 1, .1, .5), B_(23, "टैक्स", 1, .2, .5, .1), B_(24, "फ़्री", 1, .1, .5), (A(26, "चार") - .1, Zl(26), .5), B_(28, "समोसा", 1, .1, .5), B_(29, "आठ", 1, .35, 1.3, .06), B_(30, "एक", 3, .1, 1.0, .35), (A(32, "चार") - .15, Zl(32), .4), (A(35, "सात") - .1, A(35, "करोड़") + .4, .4), B_(35, "घाटा", 1, .5, .7, .03), B_(37, "यूपी", 1, .2, 1.2, .12), B_(38, "आप", 1, .15, .7, .15), B_(39, "ज़ीरो", 1, .15, 1., .15), B_(41, "छियानवे", 1, .1, .6), B_(42, "बंद", 1, .15, .5, .1), B_(43, "रोक", 1, .15, .6, .1), B_(43, "नई", 1, .1, .9, .2), B_(44, "सही", 1, .4, .9, .03), B_(47, "अटका", 1, .1, .7, .2), B_(48, "सिर्फ़", 1, .15, 1.6, .15), B_(50, "आठ", 1, .45, 1.5, .06), B_(50, "किराया", 1, .1, .6, .15), B_(51, "एक", 1, .1, .5, .3), *(B_(l, w, n, .07, .30, .35) for l, w, n in ((4, "तो", 1), (16, "आठ", 1), (17, "आठ", 1), (23, "आपका", 1), (33, "आप", 1), (40, "दो", 1), (18, "थी", 1), (45, "एक", 1), (46, "दूसरी", 1), (50, "है", 1))), *(B_(l, w, 1, .14, .45, .08) for l, w in ((21, "पहला"), (24, "दूसरा"), (27, "तीसरा"), (29, "एक"), (31, "दो"), (33, "तीन")))])

# ---- effects: soft noise ends before a word begins; small taps come after its first letter ----
for i, (t, kind, fn) in enumerate(F.SC[1:]):
    if fn.__name__ in ("f", "govt", "loan1"): continue               # chapter cards have their own sting
    add(whoosh(.32), t - .38, .11, rng.uniform(-.3, .3)) if kind in ("left", "up") else add(swell(.32), t - .37, .10) if kind in ("zoom", "grow") else add(thud(), t - .05, .12)
P_ = lambda l, w, n=1, f=520, g=.12, d=.28: add(pop(f), A(l, w, n) + d, g)
add(chime(), A(1, "किया") + .24, .16); add(swell(.6), .02, .05); P_(2, "ज़ीरो"); P_(2, "ज़ीरो", 2, 600)
[add(coin(1900 + 260 * i), A(3, "दो") + .26 + i * .12, .12) for i in range(2)]; add(paper(.3), CT(3) + .02, .07); add(boom(1.0), A(4, "किसने") + .24, .18)
h, e = A(5, "दो", 2), A(5, "करोड़"); [add(coin(1700 + 110 * (i % 6)), A(5, "नवंबर") + .5 + i * .11, .030, rng.uniform(-.6, .6)) for i in range(int((e - A(5, "नवंबर")) / .11))]; add(kaching(), e + .34, .12); add(chime(), A(6, "फ़्री") + .3, .10); add(coin(1500), A(6, "पीछे") + .34, .10)
add(beep(1760, .07), A(7, "क्यूआर") + .52, .06); [add(beep(1050, .05), A(7, "पिन") + .28 + i * .09, .045) for i in range(4)]; add(chime(), A(7, "आठ") - .46, .22); [add(tock(1700), A(8, "पाँच") + .28 + i * .2, .10) for i in range(5)]
add(flap(), A(9, "रिमोट") - .16, .10); add(beep(1400, .06), A(9, "रिमोट") + .46, .05); P_(9, "नहीं", 1, 300, .16); add(coin(1800), A(9, "बैंक") + .34, .10); add(whoosh(.45), A(10, "मैसेज") + .22, .08); add(flap(), A(10, "एनपी") + .30, .14)
for w1, n1 in (("आठ", 1), ("आठ", 2)): add(whoosh(.3), A(11, w1, n1) - .42, .06); P_(11, w1, n1, 420 if n1 == 1 else 640, .15)
[add(coin(1900 + 90 * i), A(11, "आठ", 2) + .5 + i * .11, .045, -.5 + i * .2) for i in range(6)]; add(ting(1976, .8), A(12, "हो") + .30, .10); add(ting(2350, .8), A(12, "हो") + .42, .08); add(chime(), A(12, "बोल") + .34, .13); [add(pop(420 + 60 * i), q + .26, .10) for i, q in enumerate((A(13, "ऐप"), A(13, "एनपी"), A(13, "आपका"), A(13, "दुकानदार")))]
add(whirr(2.2), A(15) + .5, .030); [P_(15, w1, 1, f1, .13, .30) for w1, f1 in (("एसएम", 640), ("फ़्रॉड", 300), ("कस्टमर", 520), ("वो", 440))]; add(paper(.4), CT(16) + .02, .07); add(chalk(.35), A(16, "दो", 2) + .42, .05); add(kaching(), A(17, "सोलह") + .38, .11)
h = A(18, "ज़ीरो") + .06; add(thud(), h + .10, .30); P_(18, "जनवरी", 1, 300, .12); add(whoosh(.5, 300, 2600), A(19, "गई") + .22, .08); add(boom(1.0), A(19, "नहीं") + .26, .22); add(whirr(1.2), A(19, "नहीं") + .1, .035)
add(paper(.5), CT(20) + .04, .09); add(printer(.4), A(20, "भरता") + .3, .030); add(kaching(), A(21, "करोड़") + .30, .11); add(swell(.9), A(22, "बीस") - .98, .08); add(boom(1.4), Zl(22) - .02, .30); add(coin(2100), A(23, "एक") + .24, .14); [add(coin(1800 + 80 * (i % 5)), A(23, "आपका") + .5 + i * .10, .04, -.4 + i * .07) for i in range(12)]; add(thud(), A(24, "फ़्री") + .26, .22)
add(motor(1.0), CT(25) + .35, .06); add(beep(900, .06), A(25, "एटीएम") + .5, .05); [add(flap(), A(25, "गिनो") + .28 + i * .09, .10) for i in range(4)]; add(thud(), A(25, "संभालो") + .34, .20); [add(tock(320), CT(26) + .5 + i * .28, .07) for i in range(int((Zl(26) - CT(26) - .6) / .28))]; add(kaching(), A(26, "करोड़") + .34, .11)
add(ting(2350, 1.), A(28, "समोसा") + .44, .08); add(thud(), A(28, "फ़्री") + .16, .16); add(chime(), A(29, "आठ") - .42, .18); P_(29, "किराया", 1, 300, .16); [add(pop(420 + 12 * i), CT(30) + .30 + i * .035, .030, (i % 6 - 2.5) * .2) for i in range(30)]; add(kaching(), A(30, "करोड़", 2) + .32, .12); [add(coin(2000 + 70 * (i % 6)), A(30, "सौ") + .32 + i * .05, .030, (i % 6 - 2.5) * .2) for i in range(12)]
[add(marim(S(24 + 2 * i)), A(31, "रोज़") + .16 + i * .07, .05) for i in range(7)]; [add(coin(1900 + 90 * i), A(31, "कमीशन") + .5 + i * .11, .045) for i in range(5)]; add(tock(1200), A(32, "ग्यारह") + .34, .12); add(swell(.9), A(32, "चार") - .98, .08); add(boom(1.4), Zl(32), .28); add(kaching(), Zl(32) + .10, .10)
[add(coin(1700 + 250 * i), A(33, w1, n1) + .24, .10) for i, (w1, n1) in enumerate((("एक", 1), ("दो", 1), ("तीन", 2)))]; [add(pop(400 + 9 * i), A(33, "पर", 2) - .30 + i * .02, .025, rng.uniform(-.7, .7)) for i in range(12)]; [P_(34, w1, 1, f1, .13) for w1, f1 in (("ऐड्स", 460), ("बड़ी", 560))]; add(kaching(), A(35, "करोड़") + .32, .13); h = A(35, "घाटा"); add(boom(1.6), h + .22, .36); add(whoosh(.8, 200, 1600), h + .20, .08); add(ting(1568, 1.2), A(36, "शुरू") + .4, .07)
add(whoosh(.35), A(37, "ख़बर") - .45, .12); add(thud(), A(37, "ख़बर") + .18, .22); add(boom(1.2), A(37, "फ़ीस") + .24, .28); [add(ting(1760 + 120 * i, .7), A(38, "ज़ीरो", i + 1) + .30, .09) for i in range(3)]; add(boom(1.1), A(39, "ज़ीरो") + .30, .20); P_(40, "बारह", 1, 520, .13); P_(40, "दो", 1, 440, .13); add(thud(), A(40, "तीन", 2) + .24, .16)
[add(marim(S(24 + i)), A(41, "छियानवे") + .30 + i * .035, .035) for i in range(13)]; add(ring(.35), A(42, "नाराज़") + .42, .030); h = A(42, "बंद") + .06; add(thud(), h + .10, .38); h = A(43, "रोक") + .06; add(thud(), h + .10, .36); P_(43, "पंद्रह", 1, 400, .10); P_(43, "नई", 1, 560, .12)
add(boom(1.4), A(44, "सही") + .24, .30); [P_(45, w1, 1, 500, .10) for w1 in ("फ़्रॉड", "कंप्यूटर")]; [P_(46, w1, 1, 420, .10) for w1 in ("दाम", "कैश")]; add(creak(.5), CT(47) + .5, .035); add(thud(), A(47, "फ़ैसला") + .20, .26); add(ting(1976, 1.), A(48, "आपके") + .36, .08)
[P_(49, w1, 1, f1, .13) for w1, f1 in (("बैंक", 420), ("ऐप्स", 560))]; [add(pop(620 + 60 * i), A(49, "आप", 2) + .30 + i * .14, .09) for i in range(3)]; add(chime(), A(50, "आठ") - .46, .22); add(flap(), A(50, "किराया") + .18, .07); add(ting(880, 1.2), Zl(50) + .06, .07); add(coin(2100), A(51, "एक") + .28, .13); add(flap(), A(51, "कैश") + .30, .14); add(pop(560), Zl(51) + .28, .12)
finish(mus, fx)
