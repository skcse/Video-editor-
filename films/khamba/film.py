"""Samundar mein khamba kaise?  First film of the second format in IDEAS.md: every fix brings a new problem. A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow"))
from ways import *
from sea import *
T2, T3, T4, T5, T6, T7 = (CUT(i) for i in (2, 3, 4, 5, 6, 7)); RED_, GRN = "#ff5a3c", "#22b07a"; SMALL = "chaudai samajhne ke liye badi dikhayi hai"
def frame_(c): c.drawPaint(P(Color4f=C(NIGHT))); rect(c, 0, PY - 6, W, PH + 12, "#1c2644")
def world(c, t, over=lambda c: None, inner=lambda c: None, brg=True, tools=lambda c: None):
    sky(c, t); water(c, t); ground(c); inner(c); over(c); tools(c); barge(c, t, 40, brg) if brg is not None else None
    swell_(c, t, SEA + 3, "#2c93a8", .30, .9, 500)
def qmark(c, t, x, y, t0, size=300, t1=1e9):
    s = spring(t, t0, 2., .5) * clamp((t1 - t) / .15)
    if s > .02: c.save(); c.translate(x, y); c.scale(s, s); c.rotate(7 * math.sin(t * 3)); txt(c, "?", 8, 10, size, "#000000", .45); txt(c, "?", 0, 0, size, "#ffd23a"); c.restore()
def car(c, x, y, col): rrect(c, x - 26, y - 20, 52, 14, 6, col, 1, 0); rrect(c, x - 15, y - 31, 30, 14, 6, col, 1, 0); [disc(c, x + s * 15, y - 5, 6, "#14161d") for s in (-1, 1)]
def bridge(c, t, u=1., cap=1., deck=1.):
    """three piles, the cap, the pillar and the road; each part 0 to 1"""
    for i, dx in enumerate((0, -160, 160)):
        v = clamp(u * 3 - i) if u < 1 else 1.; y = mix(TIP, SEA - 20, v)
        if v > 0: c.drawRect(skia.Rect.MakeLTRB(X0 + dx - 42, y, X0 + dx + 42, TIP), P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(X0 + dx - 42, 0), (X0 + dx + 42, 0)], [C("#7c828c").toColor(), C("#c6cad2").toColor(), C("#868c96").toColor()]))); rect(c, X0 + dx - 42, y, 84, 5, "#e8ebf0")
    if cap > 0: k = (1 - out(cap, 0, 1)) * -260; grad(c, X0 - 236, SEA - 64 + k, 472, 62, ("#d4d8de", "#9298a2")); rect(c, X0 - 236, SEA - 64 + k, 472, 6, "#eef0f4")
    if deck > 0:
        h = 128 * clamp(deck * 2); c.drawRect(skia.Rect.MakeLTRB(X0 - 50, SEA - 64 - h, X0 + 50, SEA - 64), P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(X0 - 50, 0), (X0 + 50, 0)], [C("#8a909a").toColor(), C("#d8dce2").toColor(), C("#9298a2").toColor()]))); v = out(deck, .45, .55)
        if v > 0: x1 = -40 + 1160 * v; rect(c, -40, 62, x1 + 40, 34, "#b4bac4"); rect(c, -40, 54, x1 + 40, 10, "#5a606c"); poly(c, [(X0 - 90, 62), (X0 + 90, 62), (X0 + 50, 122), (X0 - 50, 122)], "#a2a8b2") if v > .5 else None; [car(c, (i * 260 + 22 * math.sin(t * .5 + i * 2) + t * 170) % 1300 - 110, 54, col) for i, col in enumerate(("#d8402c", "#2a62b8", "#ffc23a", "#f4f4f0", "#1f8a86"))] if v > .98 else None; [rect(c, x, 30, 4, 26, "#8a909a") for x in range(0, int(x1), 90)]
def depth(c, t, y, t0): m = clamp((y - SEA) / 16, 0, 35); bar(c, t, f"Gehraai: {int(round(m))} metre", m / 35, t0, cols=("#7ad0ff", "#3a8bff", "#1f5fe0"))
def hook(c, t):
    frame_(c); lo, k = A(1, "नीचे"), A(1, "कीचड़"); view(c, lambda c: world(c, t, lambda c: bridge(c, t), brg=None), cams(t, [(0, 540, 300, 1.45), (lo - .2, 540, 430, 1.35), (k - .2, 540, 620, 1.45), (A(1, "फिर") - .15, 540, 500, 1.)])); title(c, t, "SAMUNDAR MEIN KHAMBA", "KHADA KAISE HUA?"); qmark(c, t, 860, PY + 660, A(1, "कैसे") - .05); caps(c, t)
    for w, y, q, e in (("PAANI", 560, A(1, "पानी"), k - .2), ("KEECHAD", 620, k, A(1, "फिर") - .15)):
        s = spring(t, q - .04, 2., .5) * clamp((e - t) / .12)
        if s > .02: c.save(); c.translate(250, PY + y - 40); c.scale(s, s); rrect(c, -190, -58, 380, 116, 30, "#0b1020", .88, 0); txt(c, w, 0, 0, 80, "#ffffff"); c.restore()
def BLOW(): a, b = A(2, "नीचे") - .15, Z(2) - .5; n = max(5, int((b - a) / .42)); return [a + (b - a) * i / (n - 1) for i in range(n)]
BL = BLOW()
def pbot(t): y0, y1 = SEA + 60, ROCK + 26; s = BED + 4; fall = mix(0, s, inout(t, A(2, "लोहे") - .1, .7)) if t < BL[0] else s; return fall if t < BL[0] else mix(s, y1, sum(out(t, b, .13) for b in BL) / len(BL))
def steel(c, t):
    frame_(c); y = pbot(t); hit = max([math.exp(-max(0, t - b) * 9) * (t >= b) for b in BL] or [0]); ty = y - (ROCK + 26 - TOP); lift = min([abs(t - b) for b in BL]) * 130; mud = A(2, "कीचड़")
    def over(c): inside(c, t, BED + 6); grad(c, X0 - HW + 8, BED + 4, 2 * HW - 16, max(0, y - BED - 4), ("#7c5a3a", "#5a3e26")) if y > BED + 4 else None; pipe(c, y, max(ty, 20))
    def tools(c):
        hammer(c, max(ty, 60) - min(60, lift)) if t > BL[0] - .35 else c.drawLine(X0, 20, X0, max(20, ty), P(Color4f=C("#3a3f4c"), StrokeWidth=8)); u = clamp((t - mud + .1) * 4)
        if u > 0: [(c.drawLine(X0 + s * (HW + 130 - 34 * ((t * 1.6 + i * .3) % 1)), BED + 70 + i * 66, X0 + s * (HW + 66 - 34 * ((t * 1.6 + i * .3) % 1)), BED + 70 + i * 66, P(AntiAlias=True, Color4f=C("#ffcf9a", u), StrokeWidth=13, StrokeCap=P.kRound_Cap)), poly(c, [(X0 + s * (HW + 42 - 34 * ((t * 1.6 + i * .3) % 1)), BED + 70 + i * 66), (X0 + s * (HW + 72 - 34 * ((t * 1.6 + i * .3) % 1)), BED + 50 + i * 66), (X0 + s * (HW + 72 - 34 * ((t * 1.6 + i * .3) % 1)), BED + 90 + i * 66)], "#ffcf9a", u)) for s in (-1, 1) for i in range(3)]
    sh = 7 * hit; view(c, lambda c: (c.translate(0, sh), world(c, t, over, tools=tools), ruler(c, out(t, T2 + .5, .4))), cams(t, [(0, 540, 480, 1.06), (BL[0] - .2, 540, 400, 1.3), (mud - .25, 540, 560, 1.5)])); head(c, t, 1, "LOHE ka mota pipe", T2 + .03, col=GRN); depth(c, t, y, T2 + .2); caps(c, t); note(c, SMALL)
D1, D2, D3 = A(3, "खोदती") - .1, A(3, "चट्टान") + .2, Z(3) + .3
def dug(t): return BED + 4 if t < D1 else mix(BED + 4, ROCK + 10, inout(t, D1, D2 - D1)) if t < D2 else mix(ROCK + 10, TIP, ((t - D2) / max(.5, D3 - D2)) ** .9 if t < D3 else 1.)
def hole(c, t, y): rect(c, X0 - HW + 8, ROCK + 20, 2 * HW - 16, max(0, y - ROCK - 20), "#3a3c40") if y > ROCK + 20 else None; grad(c, X0 - HW + 8, y, 2 * HW - 16, max(0, ROCK + 26 - y), ("#7c5a3a", "#5a3e26")) if y < ROCK + 26 else None; inside(c, t, y); pipe(c, ROCK + 26)
def dig(c, t):
    frame_(c); y = dug(t); hr = A(3, "घंटे"); sh = 3 * math.sin(t * 60) * (t > D2); view(c, lambda c: (c.translate(sh, 0), world(c, t, lambda c: hole(c, t, y), tools=lambda c: drill(c, t, max(150, y)) if t > D1 - .5 else None), ruler(c)), cams(t, [(0, 540, 560, 1.5), (D1 - .1, 540, 480, 1.15), (D2 - .35, 540, 700, 1.55)])); head(c, t, 2, "KEECHAD khodo, chattan tak", T3 + .03, A(3, "अटल") - .1, col=GRN); head(c, t, 0, "ATAL SETU par", A(3, "अटल") - .05, col="#ffffff"); s = spring(t, hr - .05, 1.9, .55)
    if s > .02:
        c.save(); c.translate(880, PY + 300); c.scale(s, s); rrect(c, -165, -190, 330, 400, 40, "#0b1020", .92, 0); disc(c, 0, -70, 92, "#fff8e6"); [disc(c, 78 * math.sin(i * math.pi / 6), -70 - 78 * math.cos(i * math.pi / 6), 5, "#2a1c18") for i in range(12)]; a = 2 * math.pi * inout(t, hr, max(.6, A(3, "आधा") - hr)); c.drawLine(0, -70, 66 * math.sin(a), -70 - 66 * math.cos(a), P(AntiAlias=True, Color4f=C("#d3202f"), StrokeWidth=9, StrokeCap=P.kRound_Cap)); c.drawLine(0, -70, 40 * math.sin(a / 12 + 1), -70 - 40 * math.cos(a / 12 + 1), P(AntiAlias=True, Color4f=C("#2a1c18"), StrokeWidth=11, StrokeCap=P.kRound_Cap)); k = clamp((t - A(3, "आधा") + .05) * 6); txt(c, "1 ghanta =", 0, 78, 50, "#c8d2e8", f=5); txt(c, "½ METRE", 0, 148, 72, "#ffd23a", k); c.restore()
    depth(c, t, y, T3 - 1); caps(c, t); note(c, "Atal Setu ke ek hisse ki khudai: karib 400-500 mm har ghanta" if t > hr else SMALL)
def wash(c, t):
    """the wrong way: concrete thrown in from above turns to a grey cloud"""
    frame_(c); pr = A(4, "ऊपर"); be = A(4, "बह"); w = HW - 12
    def tools(c):
        if t < pr - .1: return
        c.save(); c.clipRect(skia.Rect.MakeLTRB(X0 - HW + 8, 0, X0 + HW - 8, TIP)); u = t - pr
        for i in range(300): R = random.Random(i); b = R.uniform(0, 1.7); v = u - b; (lambda d: disc(c, X0 + R.uniform(-.35, .35) * w + (R.uniform(-.7, .7) * w + 9 * math.sin(t * 2 + i)) * clamp(d / 260), 60 + d, R.uniform(3, 8) * (1 + 1.3 * clamp(d / 380)), ("#b4b8be", "#8c9098", "#d0d4da")[i % 3], .95 - .62 * clamp((d - 170) / 330)))(min(740, 620 * v if v < .3 else 186 + 250 * (v - .3))) if v > 0 else None
        grad(c, X0 - HW, SEA, 2 * HW, TIP - SEA, ("#9aa0a4", "#7c8488")) if 0 else rect(c, X0 - HW, SEA - 30, 2 * HW, TIP - SEA + 30, "#9aa0a4", .42 * clamp((u - .8) * .8)); c.restore(); poly(c, [(X0 - 150, 10), (X0 - 30, 10), (X0 + 20, 60), (X0 - 40, 74)], "#5a6272")
    view(c, lambda c: (world(c, t, lambda c: hole(c, t, TIP), tools=tools, brg=False), ruler(c)), cams(t, [(0, 540, 620, 1.35), (pr - .15, 540, 420, 1.25), (be - .2, 540, 560, 1.15)])); head(c, t, 0, "NAYI MUSIBAT", T4 + .03, pr - .1, col=RED_); head(c, t, 0, "upar se daala?", pr, col=RED_); cross(c, 540, PY + 470, 190, spring(t, be - .04, 2.1, .45)); caps(c, t); note(c, SMALL)
def level(t): a, b = A(5, "कंक्रीट"), Z(5) + .1; return mix(TIP, SEA - 26, inout(t, a, b - a) * .25 + .75 * clamp((t - a) / (b - a)))
def spill(c, t, k):
    """the water that is pushed out over the top"""
    if k > 0: [disc(c, X0 + s * (HW + 6 + 74 * u * R.uniform(.5, 1.)), SEA - 64 - 46 * math.sin(3.14 * min(1, u * 1.1)) * R.uniform(.3, 1) + 78 * u * u, R.uniform(3, 9), ("#bfeaf4", "#8ccfe0")[i % 2], k * (1 - u * .5)) for i in range(46) for R in (random.Random(i),) for s in ((-1, 1)[i % 2],) for u in (((t * R.uniform(.9, 1.4) + R.random()) % 1),)]
def fill_(c, t):
    frame_(c); cg, tp, cc, up = A(5, "सरिये"), A(5, "पतला"), A(5, "कंक्रीट"), A(5, "पानी"); yc = mix(60, TIP - 12, inout(t, cg - .1, max(.8, A(5, "फिर") - cg + .1))); lv = level(t) if t > cc else TIP; tb = mix(170, TIP - 18, inout(t, tp - .15, max(.7, A(5, "नीचे") - tp + .1))); tb = min(tb, lv + 46) if t > cc else tb
    def tools(c): cage(c, max(40, yc - (TIP - TOP)), yc); concrete(c, t, lv); tremie(c, t, tb, clamp((t - cc + .15) * 5)) if t > tp - .2 else None; concrete(c, t, lv + 20) if 0 else None; spill(c, t, clamp((t - cc - .3) * 3)); g = clamp((t - up + .1) * 4); [(c.drawLine(x, lv - 30 - 60 * v, x, lv - 62 - 60 * v, P(AntiAlias=True, Color4f=C("#7ae0ff", g * (1 - v)), StrokeWidth=12, StrokeCap=P.kRound_Cap)), poly(c, [(x, lv - 92 - 60 * v), (x - 17, lv - 62 - 60 * v), (x + 17, lv - 62 - 60 * v)], "#7ae0ff", g * (1 - v))) for x in (X0 - 46, X0 + 46) for v in ((t * 1.3) % 1, (t * 1.3 + .5) % 1)] if g > 0 and lv > SEA + 60 else None
    view(c, lambda c: (world(c, t, lambda c: hole(c, t, TIP), tools=tools, brg=False), ruler(c)), cams(t, [(0, 540, 480, 1.1), (tp - .1, 540, 520, 1.2), (A(5, "एकदम") - .1, 540, 700, 1.6), (cc + .5, 540, 620, 1.35), (up - .1, 540, 470, 1.12)])); head(c, t, 3, "pehle SARIYE ka pinjra", T5 + .03, A(5, "फिर") - .1, col=GRN); head(c, t, 4, "concrete NEECHE se bharo", A(5, "फिर"), col=GRN); q = (TIP - lv) / (TIP - SEA + 26); bar(c, t, f"Concrete bhara: {int(q * 100)}%", q, cc, cols=("#8a93a2", "#c6cad2", "#3ae08a")); caps(c, t); note(c, "is tareeke ka naam: TREMIE" if t > tp else SMALL)
def grow(c, t, u):
    """very close: needles of stone grow between the grains of cement"""
    grad(c, 0, 0, 1080, 1000, ("#2a7f98", "#1a5a74")); G = [(_x, _y, _r) for R in (random.Random(6),) for _x, _y, _r in [(R.uniform(40, 1040), R.uniform(40, 960), R.uniform(52, 108)) for _ in range(19)]]; rect(c, 0, 0, 1080, 1000, "#a8adb6", .92 * clamp(u * 1.5 - .5))
    for i, (x, y, q) in enumerate(G):
        for j in range(46): R = random.Random(i * 99 + j); a = R.uniform(0, 6.283); L = q + R.uniform(60, 290) * clamp(u * 1.25 - R.uniform(0, .25)); c.drawLine(x + q * .7 * math.cos(a), y + q * .7 * math.sin(a), x + L * math.cos(a), y + L * math.sin(a), P(AntiAlias=True, Color4f=C(("#eef2f6", "#cdd4dd", "#b4bcc8")[j % 3], .92), StrokeWidth=R.uniform(3, 8), StrokeCap=P.kRound_Cap))
    for i, (x, y, q) in enumerate(G): c.drawCircle(x, y, q, P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x - q * .3, y - q * .35), q * 1.5, [C("#c0c4cc").toColor(), C("#6c717c").toColor()]))); [disc(c, x + R.uniform(-.6, .6) * q, y + R.uniform(-.6, .6) * q, R.uniform(4, 10), "#5a5f6a", .5) for R in [random.Random(i * 7 + m) for m in range(5)]]
    [disc(c, (random.Random(i).uniform(0, 1080) + 14 * math.sin(t + i)) % 1080, (random.Random(i + 50).uniform(0, 1000) - t * 26) % 1000, random.Random(i).uniform(3, 9), "#d8fbff", .55 * (1 - .8 * clamp(u))) for i in range(60)]
def roof(c, t):
    """a new flat roof, watered for a week"""
    grad(c, 0, 0, 1080, 1000, ("#8fd0ee", "#dff2f4")); disc(c, 880, 170, 74, "#fff2b8"); rect(c, 130, 560, 820, 440, "#efd9b4"); [(rect(c, 240 + i * 260, 690, 130, 190, "#4a7f9a"), rect(c, 240 + i * 260, 690, 130, 12, "#6a3a1c")) for i in range(3)]; grad(c, 90, 500, 900, 78, ("#c4c9d0", "#9298a2")); rect(c, 90, 430, 26, 70, "#b4b9c2"); rect(c, 964, 430, 26, 70, "#b4b9c2"); grad(c, 116, 478, 848, 24, ("#7ad0ea", "#3a9fc4")); [c.drawLine(150 + i * 62, 480 + 3 * math.sin(t * 4 + i), 190 + i * 62, 480 + 3 * math.sin(t * 4 + i + 1), P(Color4f=C("#ffffff", .8), StrokeWidth=4)) for i in range(13)]
    p = skia.Path(); p.moveTo(1080, 360); p.cubicTo(1000, 330, 900, 250, 800, 300); c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=30, StrokeCap=P.kRound_Cap, Color4f=C("#1f8a4a"))); rrect(c, 760, 286, 56, 34, 10, "#ffc23a", 1, 0)
    for i in range(70): R = random.Random(i); u = (t * R.uniform(1., 1.5) + R.random()) % 1; disc(c, 770 - 430 * u * R.uniform(.55, 1.), 304 + 176 * u * u * 1.0 - 60 * u * (1 - u), R.uniform(5, 11), "#5ac0e6", .9)
def setting(c, t):
    frame_(c); no, j, pt, rf = A(6, "कंक्रीट"), A(6, "जमता"), A(6, "पत्थर"), A(6, "इसीलिए")
    if t < no - .08: view(c, lambda c: world(c, t, lambda c: (hole(c, t, TIP), concrete(c, t, SEA - 26)), brg=False), (540, 420, 1.2 + .08 * (t - T6))); qmark(c, t, 540, PY + 420, A(6, "सूखेगा") - .05, 360)
    elif t < rf - .08: view(c, lambda c: grow(c, t, clamp((t - j + .15) / max(.8, pt + .4 - j))), (540, 500, 1.0 + .05 * (t - no)))
    else: view(c, lambda c: roof(c, t), (540, 520, 1.02 + .03 * (t - rf)))
    head(c, t, 0, "paani mein SOOKHEGA?", T6 + .03, no - .1, col=RED_); head(c, t, 0, "sookhta nahi, JAMTA hai", no, rf - .1, col="#ffffff"); head(c, t, 0, "nayi CHHAT par paani", rf, col="#ffffff"); tick(c, 540, PY + 480, 130, spring(t, pt + .1, 2., .5) * (t < rf - .1)); caps(c, t); note(c, "cement aur paani ki reaction se patthar banta hai" if t < rf else "kam se kam 7 din geela rakho, tabhi poori taakat")
def built(c, t):
    frame_(c); cp, pl, se = A(7, "ऊपर"), A(7, "पुल"), A(7, "ये"); view(c, lambda c: world(c, t, lambda c: bridge(c, t, .34 + .67 * inout(t, T7, max(.5, cp - T7 - .1)), clamp((t - cp + .1) / .5), clamp((t - pl + .5) / 1.1)), brg=None), cams(t, [(0, 540, 560, 1.15), (cp - .2, 540, 420, 1.2), (pl - .3, 540, 500, 1.)])); head(c, t, 0, "aise KAI khambe...", T7 + .03, pl - .1, col="#ffffff"); head(c, t, 0, "AUR BAN GAYA PUL", pl, se - .1, col="#ffffff"); head(c, t, 0, "ab TUMHE pata hai", se, col="#ffffff"); s = spring(t, A(7, "उसे") - .05, 2., .5); plate(c, 540, 1180, "har pul par poochhta hai:", "YE BANA KAISE?", s * (1 + .018 * math.sin((t - se) * 5)), "#ffd23a", "#2a1408", 92, -1.5); caps(c, t); note(c, "us dost ko bhejo")
SC = [(0, "cut", hook), (T2, "cut", steel), (T3, "cut", dig), (T4, "cut", wash), (T5, "cut", fill_), (T6, "cut", setting), (T7, "cut", built)]
if __name__ == "__main__": run(SC)
