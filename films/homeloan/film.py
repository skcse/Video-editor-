"""Saal mein 1 EMI extra... 16 lakh bach gaye!  A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
import numpy as np
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
from tall import *
ORANGE, TEAL, GOLDC = "#e0552e", "#18a08c", "#f2b53a"
PLATE = (lambda f: skia.Image.open(str(f)) if f.exists() else None)(HERE / "cinema/00000.png")
# ---- the loan, month by month: 80 lakh, 8.5%, 20 years ----
P0, RATE, N = 80e5, .085 / 12, 240; EMI = P0 * RATE * (1 + RATE) ** N / ((1 + RATE) ** N - 1)
def loan(extra):
    b, m, paid, q = P0, 0, 0., [P0]
    while b > .5:
        m += 1; i = b * RATE; paid += i; b = max(0, b + i - EMI)
        if extra and m % 12 == 0: b = max(0, b - EMI)
        q.append(b)
    return q, paid
B12, I12 = loan(False); B13, I13 = loan(True); FIRST = P0 * RATE; CUT_ = FIRST / EMI
assert round(EMI) == 69426 and len(B12) == 241 and len(B13) == 202 and round((I12 - I13) / 1e5, 1) == 16.5
# ---- chains that really fall: points joined by sticks, worked out once ----
TB = end(1, [j for j, q in enumerate(script.words(1)) if q[0].startswith("ई")][0]) + .10
ENDS, HUB, NL, HZ = [(-150, 800), (1230, 800), (-150, 1760), (1230, 1760)], (540, 1130), 8, 240
def fall():
    out_ = []
    for k, e in enumerate(ENDS):
        p = np.linspace(np.array(e, float), np.array(HUB, float), NL + 1); L = np.linalg.norm(p[1] - p[0]); d = np.array([-1 if k % 2 == 0 else 1, -.55 if k < 2 else .10]); o = p.copy(); w = np.linspace(0, 1, NL + 1)[:, None]; o -= d * w ** 1.6 * 1050 / HZ; fr = [p.copy()]
        for s in range(int(2.6 * HZ)):
            v = (p - o) * .9985; o = p.copy(); p = p + v + np.array([0, 3400.]) / HZ ** 2; free = s > .34 * HZ
            for _ in range(22):
                if not free: p[0] = e
                for i in range(NL):
                    q = p[i + 1] - p[i]; n = np.linalg.norm(q) + 1e-6; c_ = q * (n - L) / n; a = 0 if (i == 0 and not free) else .5; p[i] += c_ * a; p[i + 1] -= c_ * (1 - a)
            fr.append(p.copy())
        out_.append(np.array(fr))
    return out_
FALL = fall()
def chains(c, t):
    for k in range(4):
        if t < TB: j = 5 * math.exp(-max(0, TB - t) * 9) * math.sin(t * 90); p = FALL[k][0] + np.linspace(0, 1, NL + 1)[:, None] * np.array([2.5 * math.sin(t * 2.1 + k) + j, 3 * math.sin(t * 1.7 + k) + j]); v = 0
        else: f = (t - TB) * HZ; i = min(int(f), len(FALL[k]) - 2); p = FALL[k][i] * (1 - min(1, f - i)) + FALL[k][i + 1] * min(1, f - i)
        for odd in (1, 0):
            for i in range(NL):
                if i % 2 != odd: continue
                a, b = p[i], p[i + 1]; m = (a + b) / 2; z = np.linalg.norm(b - a) / .60
                if m[1] < 2300: obj(c, "linkb" if odd else "linka", m[0], m[1], z, rot=math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) - 90, sh=.55, dy=.10)
def topdark(c, h=1000, a=.88): c.drawRect(skia.Rect.MakeXYWH(-60, -60, W + 120, h + 60), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [skia.Color4f(.03, .02, .07, a).toColor(), skia.Color4f(.03, .02, .07, a * .80).toColor(), 0], [0, .62, 1])))
def emi(c, x, y, w, f0=0., f1=1., col="#ffe9b8", ink="#6a3a08", a="EMI", b="₹69,426", rot=0., k=1., al=1., sh=.35):
    """one EMI as a paper note of our own design, or the part of it from f0 to f1; x, y is the middle of the whole note"""
    if k <= .02 or al <= 0: return
    h = w * .40; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); r = skia.Rect.MakeXYWH(-w/2 + w * f0, -h/2, w * (f1 - f0), h)
    if sh: c.drawRRect(skia.RRect.MakeRectXY(r.makeOffset(0, 16), 24, 24), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, sh * al), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20)))
    c.clipRRect(skia.RRect.MakeRectXY(r, 22, 22), True); c.drawRect(r, P(Alphaf=al, Shader=skia.GradientShader.MakeLinear([(0, -h/2), (0, h/2)], [C(col).toColor(), C(col).toColor()]))); q = lambda z: P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=z, Color4f=C(ink, .30 * al))
    for i in range(26): p = skia.Path(); [(p.moveTo if j == 0 else p.lineTo)(-w/2 + j * w / 40, -h/2 + (i + .5) * h / 26 + 9 * math.sin(j * .5 + i * .35)) for j in range(41)]; c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=2, Color4f=C(ink, .10 * al)))
    c.drawRoundRect(skia.Rect.MakeXYWH(-w/2 + 20, -h/2 + 20, w - 40, h - 40), 14, 14, q(5)); [c.drawCircle(s * (w/2 - 78), 0, 38, q(6)) for s in (-1, 1)]; c.restore()
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); m = (-w/2 + w * (f0 + f1) / 2)
    if a: txt(c, a, m, -h * .22, w * .078, ink, al, f=5)
    if b: txt(c, b, m, h * .10, w * .165, ink, al)
    c.restore()
def hook(c, t):
    """everything can be read in the very first picture"""
    w = "party"; k_ = 1.02 + .010 * t; sh = 20 * math.exp(-max(0, t - TB) * 7) * (t > TB); c.save(); c.translate(540 + sh * math.sin(t * 80), 1250 + sh * math.cos(t * 67)); c.scale(k_, k_); c.translate(-540, -1250); (c.drawImageRect(PLATE, skia.Rect.MakeWH(W, H), SAMP) if PLATE else (back(c, "slate", t), obj(c, "house", 540, 1240, 1000)))
    g = clamp((t - TB) * 3) * (.75 + .25 * math.sin(t * 5)); (c.drawCircle(500, 1290, 700, P(BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeRadial((500, 1290), 700, [C("#ff9a3a", .26 * g).toColor(), 0]))) if g else None); c.restore(); topdark(c)
    chains(c, t); u = t - TB; lx, ly, lr = 540, 1330, 1.5 * math.sin(t * 2.2)
    if u > 0: lx += 70 * u; ly += -520 * u + 2300 * u * u; lr += 190 * u
    if ly < 2300: obj(c, "lock", lx, ly, 620 * (1 + .06 * math.exp(-abs(t - TB) * 16)), rot=lr, sh=.5)
    e = TB - .50; v = clamp((t - e) / .50)                      # the extra EMI, a coin, flies into the lock
    x, y = mix(190, 540, v ** 1.6), mix(860, 1290, v ** 1.6) - 120 * math.sin(v * math.pi)
    if v < 1: s = 1 + .04 * math.sin(t * 6); coin(c, x, y, 250 * s * (1 - .15 * v), t * .8, .08, sh=.5); chip(c, x + 20, y + 158, "+1 EMI", 1 - v, "#8affc0", "#06402a", 52)
    sparks(c, t, TB, 540, 1290, n=46, v=1500); q = random.Random(5)
    if 0 < u < 1.5: [coin(c, 540 + q.uniform(-620, 620) * u, 1290 - q.uniform(700, 1500) * u + 1700 * u * u, q.uniform(80, 130), t * 1.6, i * .13, sh=.3) for i in range(16)]
    a, b = A(1, "सोलह"), A(1, "बच"); k1 = 1 + .10 * math.exp(-max(0, t - a) * 6) * (t > a); k2 = 1 + .10 * math.exp(-max(0, t - b) * 6) * (t > b)
    big(c, w, t, [("Saal mein 1 EMI extra...", -2)], 540, 175, 106, maxw=980); c.save(); c.translate(540, 370); c.scale(k1, k1); c.translate(-540, -370); big(c, w, t, [("₹16 LAKH", -2)], 540, 370, 240, lit=True, col=("#ffe04a", "#ffc02a"), maxw=1000); c.restore(); c.save(); c.translate(540, 590); c.scale(k2, k2); c.translate(-540, -590); big(c, w, t, [("BACH GAYE?!", -2)], 540, 590, 168, maxw=980); c.restore()
def terms(c, t):
    w = "teal"; t0, y_, e, r = CUT(2), A(2, "बीस"), A(2, "ई"), A(2, "सत्तर"); back(c, w, t); burst(c, t, "#bff0e6", 540, 1200, a=.10); item(c, "house", 540, 1170, 1080, t, t0 - .05, sway=.5)
    big(c, w, t, [("₹80 LAKH", A(2))], 540, 210, 220, t1=e - .06, lit=True); big(c, w, t, [("ka HOME LOAN", A(2, "का"))], 540, 400, 110, t1=e - .06); big(c, w, t, [("har mahine EMI", e)], 540, 170, 110)
    if t > r - .3: u = out(t, r - .25, .55); s = f"₹{round(EMI * u):,}"; txt(c, s, 540, 350, 230, "#ffe08a", 1, spring(t, r - .28, 2.1, .6))
    plate(c, 270, 1690, "byaaj", "8.5%", spring(t, A(2, "लोन") + .1, 2, .5), rot=-2, z=92); plate(c, 800, 1690, "kitne", "20 SAAL", spring(t, y_ - .04, 2, .5), rot=2, z=92)
def owed(c, t):
    """two columns from zero, drawn to one scale"""
    t0, k, y_, b = CUT(3), A(3, "एक"), A(3, "लोन"), A(3, "ब्याज"); w = "alarm"; back(c, w, t); B, q = 1690, 7.4; u1, u2 = out(t, t0 + .10, .5), inout(t, t0 + .35, max(.7, k - t0 + .3)); h1, h2 = 80 * q * u1, I12 / 1e5 * q * u2
    rrect(c, 110, B - h1, 380, h1, 26, "#ffd67a", 1, .3, "#e8a030"); rrect(c, 590, B - h2, 380, h2, 26, "#fff4e6", 1, .3, "#ffcbb0"); item(c, "house", 300, B - h1 - 135, 400, t, t0, sway=.6, g=False); item(c, "bank", 780, B - h2 - 128, 400, t, t0 + .15, sway=.6, g=False); c.drawLine(60, B, 1020, B, P(Color4f=C(BUTTER, .8), StrokeWidth=7))
    p_ = 1 + .10 * math.exp(-max(0, t - b) * 5) * (t > b); txt(c, "LOAN", 300, B - 200, 84, "#5a3204", u1, f=8); txt(c, "₹80 lakh", 300, B - 100, 68, "#5a3204", u1); txt(c, "BYAAJ", 780, B - 200, 84, "#8e1410", clamp(u2 * 3 - 1), p_); txt(c, f"₹{I12 / 1e5 * u2:.1f} lakh", 780, B - 100, 68, "#8e1410", clamp(u2 * 3 - 1), p_)
    big(c, w, t, [("Bank ko LAUTAOGE", A(3, "बैंक"))], 540, 170, 110, maxw=980); big(c, w, t, [("₹1.67 CRORE!", k)], 540, 350, 200, lit=True, maxw=980); big(c, w, t, [("byaaj, LOAN se bhi ZYADA", y_)], 540, 520, 82, maxw=980)
def first(c, t):
    """the first EMI, cut exactly where the interest ends"""
    t0, s7, b, g, n = CUT(4), A(4, "सत्तर"), A(4, "सत्तावन"), A(4, "लोन"), A(4, "तेरह"); w = "cream"; back(c, w, t); ct = b - .16; u, v = inout(t, b + .55, .5), inout(t, n - .10, .5); X, Y, Wd = 540, 830, 960; item(c, "bank", 290, 1370, 560, t, t0 + .05, sway=.4); item(c, "house", 790, 1370, 560, t, t0 + .15, sway=.4)
    if t < ct: emi(c, X, Y, Wd, a="PEHLI EMI", k=spring(t, t0 + .02, 1.9, .6), rot=.6 * math.sin(t * 2))
    else:
        d = 16 * out(t, ct, .2); m = X - Wd/2 + Wd * CUT_ / 2
        if v < 1: c.save(); c.translate(d, 0); x1 = X - Wd/2 + Wd * (CUT_ + 1) / 2; c.translate(mix(x1, 790, v), mix(Y, 1330, v) - 60 * math.sin(v * math.pi)); z = 1 - .75 * v; c.scale(z, z); c.translate(-x1, -Y); emi(c, X, Y, Wd, CUT_, 1, "#8fe0b0", "#0a4a2c", a="", b="", al=1 - max(0, v - .7) / .3); c.restore()
        if u < 1: c.save(); c.translate(mix(m, 290, u) - d, mix(Y, 1330, u) - 60 * math.sin(u * math.pi)); z = 1 - .75 * u; c.scale(z, z); c.translate(-m, -Y); emi(c, X, Y, Wd, 0, CUT_, "#ff9a84", "#7a120a", a="BYAAJ", b="₹56,667", al=1 - max(0, u - .7) / .3); c.restore()
        if t < ct + .25: x = X - Wd/2 + Wd * CUT_; c.drawLine(x, Y - 300, x, Y - 300 + 600 * out(t, ct - .02, .14), P(AntiAlias=True, Color4f=C("#ffffff", 1 - (t - ct) / .25), StrokeWidth=12, StrokeCap=P.kRound_Cap))
    plate(c, 290, 1690, "bank ka byaaj", "₹57,000", spring(t, b + .95, 2, .5), "#c8281c", BUTTER, 88, -2); plate(c, 790, 1690, "loan ghata", "₹13,000", spring(t, n + .28, 2, .5), "#1f8a4a", BUTTER, 88, 2)
    big(c, w, t, [("PEHLI EMI", A(4, "पहली"))], 540, 180, 170, t1=b - .06, lit=True); big(c, w, t, [("₹70,000 mein se...", s7)], 540, 360, 110, t1=b - .06); big(c, w, t, [("₹57,000", b)], 540, 250, 220, t1=g - .06, lit=True); big(c, w, t, [("sirf BYAAJ!", A(4, "सिर्फ़"))], 540, 440, 140, t1=g - .06); big(c, w, t, [("LOAN ghata?", g)], 540, 190, 140); big(c, w, t, [("bas ₹13,000", A(4, "बस"))], 540, 380, 180, lit=True, col=("#1f8a4a", "#0c5a2c"), maxw=980)
def extra(c, t):
    """the extra EMI goes to the loan whole; five slices of ordinary EMIs make one of it"""
    t0, p, l_, e, n = CUT(5), A(5, "वो"), A(5, "लोन"), A(5, "एक", 2), A(5, "पाँच"); w = "mint"; back(c, w, t); X, Wd = 540, 960; g = inout(t, e - .22, .42); G1, G2 = "#5fd394", "#06402a"
    if g < 1:
        c.save(); c.translate(-W * g, 0); u = inout(t, l_ - .12, .55); item(c, "bank", 290, 1370, 520, t, t0 + .02, sway=.4, tint=("#a8dcc0", .55)); item(c, "house", 790, 1370, 560 * (1 + .08 * math.exp(-max(0, t - l_ - .4) * 6) * (t > l_ + .4)), t, t0 + .06, sway=.4); plate(c, 290, 1690, "bank ka byaaj", "₹0", spring(t, p + .25, 2, .5), "#f4fff8", "#3a5a4c", 88, -2)
        if u < 1: c.save(); c.translate(mix(X, 790, u), mix(830, 1330, u) - 70 * math.sin(u * math.pi)); z = 1 - .78 * u; c.scale(z, z); c.translate(-X, -830); emi(c, X, 830, Wd, col=G1, ink=G2, a="EXTRA EMI", k=spring(t, t0 + .10, 1.9, .55), rot=.6 * math.sin(t * 2), al=1 - max(0, u - .75) / .25); c.restore()
        plate(c, 790, 1690, "loan ghata", "₹69,426", spring(t, l_ + .38, 2, .5), "#1f8a4a", BUTTER, 88, 2); c.restore()
    if g > 0:
        c.save(); c.translate(W * (1 - g), 0); emi(c, X, 830, Wd, col=G1, ink=G2, a="EXTRA EMI, poori loan par"); txt(c, "=", X, 1095, 150, "#0c4a34", clamp((t - n + .3) * 5)); f = .2
        for i in range(5):
            s = spring(t, n - .10 + i * .11, 2.4, .6); xx = X - Wd/2 + Wd * (i + .5) * f
            if s > .02: c.save(); c.translate(xx, 1360); c.scale(s, s); rrect(c, -Wd * f / 2 + 5, -192, Wd * f - 10, 384, 20, "#8fe0b0", 1, .3); txt(c, "EMI", 0, -70, 54, G2, f=5); txt(c, str(i + 1), 0, 45, 150, G2); c.restore()
        txt(c, "har EMI ka LOAN wala hissa", X, 1615, 58, G2, clamp((t - n - .35) * 4), f=5); c.restore()
    big(c, w, t, [("EXTRA EMI?", A(5, "एक्स्ट्रा"))], 540, 190, 170, t1=p - .05, lit=True); big(c, w, t, [("POORI ki poori", p)], 540, 180, 140, t1=e - .06); big(c, w, t, [("LOAN GHATATI hai", l_)], 540, 370, 118, t1=e - .06, lit=True, maxw=980); big(c, w, t, [("ek hi baar mein", e)], 540, 170, 110); big(c, w, t, [("5 EMI", n)], 540, 385, 236, lit=True); big(c, w, t, [("ka kaam!", A(5, "का"))], 540, 560, 120); chip(c, 540, 1720, "loan ke pehle saal ka hisaab", spring(t, n + .7, 2, .6), "#0c4a34", "#e6fff2", 44)
def race(c, t):
    """what is still owed, month by month, worked out exactly"""
    t0, m13, k, s, b, l_ = CUT(6), A(6, "तेरह"), A(6, "ख़त्म"), A(6, "सवा"), A(6, "बचत"), A(6, "साढ़े"); w = "night"; back(c, w, t, 540, 1100); X0, X1, Y0, Y1 = 120, 985, 1610, 780; px = lambda m: X0 + (X1 - X0) * m / 240; py = lambda v: Y0 - (Y0 - Y1) * v / P0
    for v in (20, 40, 60, 80): c.drawLine(X0, py(v * 1e5), X1, py(v * 1e5), P(Color4f=C("#ffffff", .10), StrokeWidth=3)); right(c, f"{v}", X0 - 18, py(v * 1e5) + 12, 36, "#b8accc", .9, f=5)
    c.drawLine(X0, Y0, X1, Y0, P(Color4f=C("#ffffff", .55), StrokeWidth=5)); [txt(c, f"{y_}", px(y_ * 12), Y0 + 44, 46, "#d8cef0", f=5) for y_ in (0, 5, 10, 15, 20)]; txt(c, "saal", (px(60) + px(120)) / 2, Y0 + 44, 40, "#b8accc", f=5); left(c, "baaki loan (₹ lakh)", X0 + 8, Y1 - 28, 40, "#b8accc")
    u = inout(t, m13 - .1, max(1., k - m13 + .35)); v0 = A(6, "बारह"); u12 = inout(t, v0 - .15, max(.9, m13 - v0 + .30))
    for q, col, z, hd in ((B12, ORANGE, 12, 240 * u12), (B13, TEAL, 16, 240 * u)):
        p = skia.Path(); p.moveTo(px(0), py(q[0])); n = min(hd, len(q) - 1); [p.lineTo(px(i), py(q[i])) for i in range(1, int(n) + 1)]
        c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=z, StrokeCap=P.kRound_Cap, StrokeJoin=P.kRound_Join, Color4f=C(col))); i = int(n)
        if hd > 0: c.drawCircle(px(i), py(q[i]), 18, P(AntiAlias=True, Color4f=C("#ffffff"))); c.drawCircle(px(i), py(q[i]), 12, P(AntiAlias=True, Color4f=C(col)))
    a_, a0 = clamp((u - .45) * 5), clamp((u12 - .45) * 5); c.save(); c.drawCircle(px(118), Y1 + 58, 13, P(AntiAlias=True, Color4f=C(ORANGE, a0))); left(c, "12 EMI: 20 saal", px(118) + 26, Y1 + 74, 46, "#ffffff", a0, f=8); c.drawCircle(px(12), Y0 - 146, 13, P(AntiAlias=True, Color4f=C(TEAL, a_))); left(c, "13 EMI:", px(12) + 26, Y0 - 130, 46, "#ffffff", a_, f=8); left(c, "16 saal 9 mahine", px(12) + 26, Y0 - 76, 46, "#ffffff", a_, f=8); c.restore()
    g = out(t, s - .06, .4)
    if g > 0: xa, xb = px(201), px(240); c.drawRect(skia.Rect.MakeXYWH(xa, Y1 + 260, (xb - xa) * g, Y0 - Y1 - 260), P(Color4f=C("#5affc0", .20))); [c.drawLine(x, Y1 + 260, x, Y0, P(Color4f=C("#8affd6", .8 * g), StrokeWidth=4, PathEffect=skia.DashPathEffect.Make([16, 12], 0))) for x in (xa, xb)]; plate(c, 795, Y1 + 190, "pehle khatam", "3 saal 3 mahine", spring(t, s, 2, .5), "#0c5a4a", "#e6fff6", 58)
    if t > k - .1 and t < b: item(c, "key", 890, 1420, 420, t, k - .05, sway=3)
    big(c, w, t, [("Saal mein", A(6))], 540, 170, 120, t1=k - .3); big(c, w, t, [("12 EMI", A(6, "बारह"))], 540, 390, 240, t1=m13 - .05); strike(c, 540, 310, 660, t, A(6, "नहीं") - .05, 24) if t < m13 - .10 else None; big(c, w, t, [("13 EMI", m13)], 540, 390, 240, t1=k - .3, lit=True, col=("#8affe0", "#3ae0c0")); big(c, w, t, [("LOAN KHATAM", k - .25)], 540, 180, 160, t1=b - .06, lit=True, maxw=980); big(c, w, t, [("3 saal+ PEHLE!", s)], 540, 370, 150, t1=b - .06)
    big(c, w, t, [("byaaj ki BACHAT", b)], 540, 160, 110); big(c, w, t, [("₹16.5 LAKH", l_)], 540, 350, 220, lit=True, col=("#a8ffd0", "#3ae08a"), maxw=1000)
    if t > l_: [coin(c, x0, y0 + 14 * math.sin(t * 2 + i), 120 * spring(t, l_ + .08 * i, 2, .5), t, i * .2, sh=.4) for i, (x0, y0) in enumerate(((130, 560), (330, 610), (540, 575), (750, 610), (950, 560)))]
def letter(c, t):
    t0, e, n, s, d = CUT(7), A(7, "ई"), A(7, "नहीं"), A(7, "साल"), A(7, "कम"); w = "blue"; back(c, w, t); u = spring(t, t0 - .05, 1.8, .55); z = 1180; x, y = 540, 1110; ground(c, x, y + 540, 800 * min(1, u), .3); c.save(); c.translate(x, y); c.scale(u, u); c.rotate(.5 * math.sin(t * 1.6)); obj(c, "form", 0, 0, z, sh=.45); I = "#2a2050"
    txt(c, "BANK ko", 0, -300, 86, I); c.drawLine(-270, -235, 270, -235, P(Color4f=C(I, .5), StrokeWidth=4)); txt(c, "extra paise aaye toh...", 0, -185, 46, I, .8, f=5)
    for yy, l_, on, q in ((-50, "EMI kam karo", False, n), (150, "SAAL kam karo", True, d)):
        hi = clamp((t - (e if not on else s)) * 6); rrect(c, -300, yy - 80, 600, 160, 26, "#eef2ff" if not on else "#e2fbee", hi, 0); c.drawRoundRect(skia.Rect.MakeXYWH(-272, yy - 42, 84, 84), 14, 14, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=8, Color4f=C(I))); txt(c, l_, 72, yy, 62, I, 1 if on or t < n else .45)
        (cross(c, -230, yy, 32, spring(t, q - .02, 2.2, .45)) if not on else tick(c, -230, yy, 58, spring(t, q - .02, 2.2, .45)))
    left(c, "sign:", -270, 330, 46, I, .7); r = out(t, d + .15, .6)
    if r > 0: p = skia.Path(); p.moveTo(-130, 330); p.cubicTo(-60, 230, -40, 380, 20, 300); p.cubicTo(60, 250, 90, 380, 140, 300); p.cubicTo(180, 260, 200, 330, 260, 290); m = skia.PathMeasure(p, False); o = skia.Path(); m.getSegment(0, m.getLength() * r, o, True); c.drawPath(o, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=9, StrokeCap=P.kRound_Cap, Color4f=C("#1a3a9a"))); pos = m.getPosTan(m.getLength() * r)[0]; obj(c, "pen", pos.x() + 118, pos.y() - 150, 390, sh=.3)
    c.restore(); big(c, w, t, [("Bank ko LIKHKAR do", A(7, "बैंक"))], 540, 170, 108, t1=e - .06, maxw=980); big(c, w, t, [("EMI nahi,", e)], 540, 160, 130); big(c, w, t, [("SAAL kam karo!", s)], 540, 340, 150, lit=True, maxw=980); chip(c, 540, 1770, "floating rate par jaldi bharne ki penalty nahi: RBI", spring(t, A(7, "लिखकर"), 2, .6), "#10305a", "#e6f0ff", 38)
def ask(c, t):
    """two choices, one above the other"""
    t0, b, f, e = CUT(8), A(8, "अगला"), A(8, "नया"), A(8, "एक"); w = "party"; g = out(t, e - .20, .40); back(c, w, t, 540, 900)
    if g > 0: c.save(); c.clipRect(skia.Rect.MakeXYWH(0, H - 800 * g, W, 800)); back(c, "teal", t, 540, 1500); c.restore(); c.drawLine(0, H - 800 * g, W, H - 800 * g, P(Color4f=C(BUTTER, .8), StrokeWidth=8))
    if t < f - .1: [coin(c, x, y + 16 * math.sin(t * 2.4 + i), z * spring(t, t0 - .05 + .07 * i, 2, .5) * (1 + .08 * math.exp(-max(0, t - b) * 6) * (t > b)), t, i * .17, sh=.4) for i, (x, y, z) in enumerate(((540, 1080, 420), (230, 860, 200), (860, 900, 220), (240, 1390, 230), (850, 1380, 210)))]
    if t > f - .3: item(c, "phone", 300 if g > 0 else 540, mix(1080, 760, g), mix(900, 640, g), t, f - .28, sway=1.2); big(c, w, t, [("NAYA PHONE?", f)], mix(540, 752, g), mix(1690, 700, g), mix(140, 84, g), maxw=940 if g < .5 else 560)
    if g > 0: item(c, "house", 760, 1450, 600, t, e - .10, sway=.8); s = spring(t, e + .04, 2, .5); (coin(c, 300, 1360, 260 * s, t, .1), big(c, "teal", t, [("EXTRA", e)], 300, 1590, 130, lit=True), big(c, "teal", t, [("EMI?", A(8, "ई"))], 300, 1720, 130))
    big(c, w, t, [("Ab BATAO...", A(8) - .08)], 540, 190, 160, t1=b - .06); big(c, w, t, [("Agla BONUS", b)], 540, 190, 160, lit=True, t1=Z(8) + .12); big(c, w, t, [("aaye toh?", A(8, "आए"))], 540, 370, 130, t1=Z(8) + .12); big(c, w, t, [("COMMENT karo!", Z(8) + .16)], 540, 260, 150, lit=True, maxw=980)
    if g > .5: k = spring(t, e - .02, 2.2, .5); c.drawCircle(540, H - 800, 74 * k, P(AntiAlias=True, Color4f=C(BUTTER))); txt(c, "YA", 540, H - 800, 78, PLUM, 1, k)
SC = [(0, "cut", hook), (CUT(2), "zoom", terms), (CUT(3), "up", owed), (CUT(4), "cut", first), (CUT(5), "grow", extra), (CUT(6), "left", race), (CUT(7), "zoom", letter), (CUT(8), "up", ask)]
SC = pushed(SC, (hook,))
if __name__ == "__main__": run(SC)
