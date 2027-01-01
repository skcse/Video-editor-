"""Band kamre mein angeethi?  Idea 1 of IDEAS.md: one room, two ways. A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow"))
from ways import *
from room import IN, WALL, DOOR, WIN, GAP, STOVE, OUT, CELL, K as KK
GAS = [(0, "#0f2c5c"), (.10, "#15508a"), (.22, "#4fa6b8"), (.34, "#f4e48e"), (.52, "#ffa02e"), (.74, "#e33a1e"), (1, "#8a0c1c")]
l, t_, r, b = IN; CL = (t_ * KK // CELL, b * KK // CELL, l * KK // CELL, r * KK // CELL); CLOSED, GAPS, OPEN = (Sim(n, GAS, .62, clear=CL) for n in ("closed", "gap", "open")); FULL = CLOSED.lv[-1]
def poly(c, pts, col, a=1.): p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def rect(c, x, y, w, h, col, a=1.): c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(AntiAlias=True, Color4f=C(col, a)))
def sky(c, t):
    c.drawRect(skia.Rect.MakeWH(1080, 1000), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 900)], [C("#070c22").toColor(), C("#1a2450").toColor(), C("#3a3a66").toColor()]))); R = random.Random(4); [c.drawCircle(R.uniform(0, 1080), R.uniform(0, 520), R.uniform(1.2, 3.2), P(AntiAlias=True, Color4f=C("#ffffff", .35 + .35 * math.sin(t * 2 + i)))) for i in range(46)]; c.drawCircle(960, 118, 44, P(AntiAlias=True, Color4f=C("#fff0c4"))); c.drawCircle(942, 106, 40, P(AntiAlias=True, Color4f=C("#0c1430")))
    [c.drawCircle(1040 + x, 560 + y, q, P(AntiAlias=True, Color4f=C("#122238"))) for x, y, q in ((0, 0, 92), (-62, 40, 62), (40, -70, 70), (30, 60, 80))]; rect(c, 1030, 600, 22, 300, "#0e1a2c"); rect(c, 0, 900, 1080, 100, "#2c2438"); rect(c, 0, 900, 1080, 8, "#40355094"[:7])
def shell(c, t, door=0., gap=0.):
    """walls, roof, tank, door and window, drawn over the air"""
    E_, B_ = "#efd9b4", "#b5522f"; rect(c, l - WALL, t_ - WALL, r - l + 2 * WALL, WALL, E_); rect(c, l - WALL, t_, WALL, WIN[0] - t_, E_); rect(c, l - WALL, WIN[1], WALL, b - WIN[1], E_); rect(c, r, t_, WALL, DOOR[0] - t_, E_); [rect(c, x, t_ - WALL, 8, b - t_ + WALL, B_) for x in (l - WALL,)]; rect(c, r + WALL - 8, t_ - WALL, 8, DOOR[0] - t_ + WALL, B_)
    X0, X1 = l - WALL - 26, r + WALL + 26; rect(c, X0, t_ - WALL - 18, X1 - X0, 22, B_); rect(c, X0 + 10, t_ - WALL - 66, X1 - X0 - 20, 50, "#d9774a"); [rrect(c, X0 + 34 + i * 62, t_ - WALL - 56, 30, 30, 15, "#8e3c20", 1, 0) for i in range(12)]; rect(c, X0, t_ - WALL - 76, X1 - X0, 14, E_)
    x, y = 170, t_ - WALL - 76; rrect(c, x, y - 112, 128, 112, 16, "#16181e", 1, 0, "#0a0b0f"); [rect(c, x, y - 92 + i * 24, 128, 5, "#2a2e38") for i in range(4)]; rrect(c, x + 38, y - 128, 52, 20, 8, "#22252d", 1, 0); c.drawLine(640, y, 640, y - 84, P(Color4f=C("#8a94a8"), StrokeWidth=5)); [c.drawLine(640 - q, y - 84 + i * 15, 640 + q, y - 84 + i * 15, P(Color4f=C("#8a94a8"), StrokeWidth=4)) for i, q in enumerate((34, 26, 18))]
    rect(c, l - WALL, b, r - l + 2 * WALL, 24, "#8a5a3a"); rect(c, l - WALL, b, r - l + 2 * WALL, 6, "#c48a5a"); w0, w1 = WIN; rect(c, l - 25, w0, 14, w1 - w0 - GAP * gap, "#a9d4ea", .92); [rect(c, l - WALL, q - 5, WALL, 10, "#6a3a1c") for q in (w0, w1)]; rect(c, l - 27, (w0 + w1) / 2 - 4, 18, 8, "#6a3a1c"); d0, d1 = DOOR
    if door < .02: rect(c, r + 8, d0, 20, d1 - d0, "#7a4320"); c.drawCircle(r + 6, 742, 7, P(AntiAlias=True, Color4f=C("#ffd06a")))
    else: q = 110 * door; poly(c, [(r + WALL, d0), (r + WALL + q, d0 + 22 * door), (r + WALL + q, d1 + 14 * door), (r + WALL, d1)], "#7a4320"); poly(c, [(r + WALL + q * .2, d0 + 34), (r + WALL + q * .8, d0 + 44), (r + WALL + q * .8, 712), (r + WALL + q * .2, 716)], "#92562c"); poly(c, [(r + WALL + q * .2, 748), (r + WALL + q * .8, 744), (r + WALL + q * .8, d1 - 20), (r + WALL + q * .2, d1 - 26)], "#92562c")
def clock(c, h, a=1.):
    x, y, q = 470, 392, 52; c.drawCircle(x, y + 5, q + 8, P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .3))); c.drawCircle(x, y, q + 8, P(AntiAlias=True, Color4f=C("#7a3c1c"))); c.drawCircle(x, y, q, P(AntiAlias=True, Color4f=C("#fff8e6"))); [c.drawCircle(x + math.sin(i * math.pi / 6) * (q - 9), y - math.cos(i * math.pi / 6) * (q - 9), 3, P(AntiAlias=True, Color4f=C("#3a2418"))) for i in range(12)]
    for an, ln, z in ((h / 12, .50, 8), (h % 1, .74, 5)): c.drawLine(x, y, x + math.sin(an * 2 * math.pi) * q * ln, y - math.cos(an * 2 * math.pi) * q * ln, P(AntiAlias=True, Color4f=C("#22140e"), StrokeWidth=z, StrokeCap=P.kRound_Cap))
    c.drawCircle(x, y, 6, P(AntiAlias=True, Color4f=C("#d3202f")))
def things(c, t, day=("DEC", "22")):
    rrect(c, 612, 352, 92, 118, 6, "#fffaf0", 1, .2); rect(c, 612, 352, 92, 30, "#d3202f"); txt(c, day[0], 658, 367, 24, "#ffffff"); txt(c, day[1], 658, 428, 60, "#2a1c18"); rect(c, 196, 452, 170, 12, "#6a3a1c"); [rrect(c, 206 + i * 52, 452 - h, 38, h, 8, "#c8ced8", 1, 0, "#8a93a2") for i, h in enumerate((52, 40, 58))]
def bed(c, t, breath=1.):
    """a mother, a father and their daughter under one big quilt"""
    rect(c, 404, 806, 374, 20, "#7a4320"); [rect(c, x, 762 if x > 700 else 786, 20, 138 if x > 700 else 114, "#5e3216") for x in (404, 762)]; rrect(c, 420, 776, 344, 34, 12, "#f2ead8", 1, 0); [rrect(c, 700, 752 - i * 3, 62, 30, 13, "#fffaf0", 1, 0, "#e2d6bc") for i in range(2)]; br = 3.2 * math.sin(t * 1.7) * breath; H_ = (("#33221a", "#d79a6c", 0), ("#1a1214", "#e0a878", 1), ("#22161a", "#e8b488", 2))
    for i, (hr, sk, k) in enumerate(H_): x, y, q = 712 - i * 34, 748 - i * 5 - (4 if i == 1 else 0), (23, 22, 19)[i]; c.drawCircle(x + 7, y - 7, q + 3, P(AntiAlias=True, Color4f=C(hr))); c.drawCircle(x, y, q, P(AntiAlias=True, Color4f=C(sk))); c.drawArc(skia.Rect.MakeXYWH(x - 13, y - 5, 10, 8), 0, 180, False, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=2.6, Color4f=C("#4a2c20")))
    p = skia.Path(); p.moveTo(424, 810); p.cubicTo(420, 752, 452, 726 - br, 520, 730 - br); p.cubicTo(580, 716 - br, 630, 734 - br, 676, 752); p.cubicTo(700, 764, 704, 790, 700, 810); p.close(); c.save(); c.clipPath(p, True); c.drawPaint(P(Color4f=C("#b02a52"))); cols = ("#e8a02e", "#1f8a86", "#d8482e", "#f0d9a8", "#6a3a8a")
    for i in range(8):
        for j in range(4): x, y = 420 + i * 38, 708 + j * 30 - br * (1 - j / 4); rrect(c, x + 4, y + 4, 30, 22, 5, cols[(i * 2 + j * 3) % 5], .95, 0); c.drawCircle(x + 19, y + 15, 4, P(AntiAlias=True, Color4f=C("#fff6e0", .8)))
    c.drawPaint(P(Shader=skia.GradientShader.MakeLinear([(0, 716), (0, 812)], [skia.Color4f(1, 1, 1, .12).toColor(), skia.Color4f(0, 0, 0, .30).toColor()]))); c.restore()
def stove(c, t, x, y=815, lit=1.):
    """an iron angeethi with coals"""
    poly(c, [(x - 62, y - 10), (x + 62, y - 10), (x + 44, y + 58), (x - 44, y + 58)], "#3b3338"); rect(c, x - 68, y - 20, 136, 14, "#54494f"); rrect(c, x - 20, y + 20, 40, 24, 8, "#150f12" if lit < .3 else "#ff8a2a", 1, 0); [c.drawLine(x + s * 36, y + 58, x + s * 48, y + 85, P(AntiAlias=True, Color4f=C("#3b3338"), StrokeWidth=10)) for s in (-1, 1)]; c.drawArc(skia.Rect.MakeXYWH(x - 74, y - 70, 148, 130), 180, 180, False, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=5, Color4f=C("#54494f", .0))); R = random.Random(5)
    for i in range(18): q = .6 + .4 * math.sin(t * (3 + i % 4) + i * 2); col = (("#ff5a14", "#ffb52e", "#e0321a")[i % 3]); cx, cy, z = x + R.uniform(-50, 50), y - 20 - R.uniform(0, 17), R.uniform(10, 16); c.drawCircle(cx, cy, z, P(AntiAlias=True, Color4f=C("#2a2226"))); c.drawCircle(cx, cy, z * .86, P(AntiAlias=True, Color4f=C(col, lit * (.55 + .45 * q))))
    if lit > .05: c.drawCircle(x, y - 30, 150, P(BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeRadial((x, y - 30), 150, [C("#ff7a1a", .42 * lit * (.9 + .1 * math.sin(t * 7))).toColor(), 0])))
def room(c, t, sim, f, h, door=0., gap=0., sx=STOVE[0], lit=1., breath=1., day=None): sky(c, t); sim.draw(c, f); shell(c, t, door, gap); things(c, t, day or (("JAN", "1") if sim is OPEN else ("DEC", "22"))); clock(c, h); stove(c, t, sx, lit=lit) if sx < 860 else None; bed(c, t, breath); (stove(c, t, sx, lit=lit) if sx >= 860 else None)
def frame_(c): c.drawPaint(P(Color4f=C(NIGHT))); rect(c, 0, PY - 6, W, PH + 12, "#1c2644")
SMALL = "samjhane ke liye: asal mein ye gas DIKHTI nahi"
T2, T3, T4, T5, T6 = (CUT(i) for i in (2, 3, 4, 5, 6)); DK = A(3, "पिछले"); HV = A(5, "हवा"); N0 = CLOSED.n - 1
def fclosed(t): return 30 * (t - T2) * N0 / 30 / max(1, T4 - T2)
def hours(t): return 23 + 6.6 * clamp((t - T2) / (T4 - T2))
def hook(c, t): frame_(c); z = 1.55 - .55 * inout(t, .15, 2.6); view(c, lambda c: room(c, t, CLOSED, 300 + 30 * t, 3.2), (430, 620, z)); title(c, t, "BAND KAMRE MEIN", "ANGEETHI?"); caps(c, t); note(c, SMALL)
def test1(c, t):
    up, fl, so = A(2, "पहले"), A(2, "फिर"), A(3, "और"); k = [(0, 430, 620, 1.), (A(2, "कोयला") - .1, 250, 700, 2.0), (up - .2, 380, 520, 1.35), (fl - .1, 540, 500, 1.), (so - .1, 600, 700, 1.9), (DK - .1, 560, 640, 1.25), (A(3, "सुबह") - .1, 610, 720, 1.9)]; frame_(c); view(c, lambda c: room(c, t, CLOSED, fclosed(t), hours(t), breath=clamp((A(3, "सुबह") - t) / 1.2)), cams(t, k)); dark = .42 * inout(t, A(3, "सुबह") - .1, 1.2); c.drawRect(skia.Rect.MakeXYWH(0, PY, W, PH), P(Color4f=C("#05070f", dark)))
    head(c, t, 1, "Raat bhar jalti rahi", T2 + .05, DK - .1); head(c, t, 0, "Dilli, 22 December 2026", DK, col="#ffffff", z=66); bar(c, t, "Hawa mein ZEHER", CLOSED.level(fclosed(t)) / FULL, T2 + .2); caps(c, t); note(c, SMALL)
def test1b(c, t):
    o = A(4, "खिड़की"); f = clamp((t - o) * 30, 0, GAPS.n - 1); g = out(t, o, .35); frame_(c); view(c, lambda c: room(c, t, GAPS, f, 5.2, gap=g), cams(t, [(0, 560, 560, 1.), (o - .05, 260, 560, 1.75), (A(4, "काफ़ी") - .15, 540, 500, 1.)])); x = A(4, "नहीं"); head(c, t, 1, "Khidki thodi si khuli", T4 + .05); bar(c, t, "Hawa mein ZEHER", .97 * GAPS.level(f) / FULL, T4 - 1); cross(c, 540, 830, 130, spring(t, x - .04, 2.1, .45)); caps(c, t); note(c, SMALL)
def after(t):
    """what the second test looks like at time t: simulation picture, door, where the stove is, how hot"""
    bj, bh = A(5, "बुझाओ"), A(5, "बाहर"); lit = 1 - out(t, bj + .05, .6); mv = inout(t, bh - .25, .95); op = out(t, bh - .45, .4); shut = (270 / 30 if 0 else HV + .15); f = clamp((t - bh + .35) * 30 * 2.1, 0, 269); cl = inout(t, HV - .15, .5); return f, op * (1 - cl), mix(STOVE[0], OUT[0] + 46, mv), max(.0, lit)
def test2(c, t):
    f, d, sx, lit = after(t); pre = A(5, "बाहर") - .35 - t; sim, f = (CLOSED, max(0, 210 - 30 * pre)) if pre > 0 else (OPEN, f); k = [(0, 540, 500, 1.), (A(5, "अंगीठी") - .15, 300, 690, 1.6), (A(5, "बाहर") - .35, 700, 660, 1.35), (HV - .25, 540, 500, 1.)]; frame_(c); view(c, lambda c: room(c, t, sim, f, 22.6 + .1 * (t - T5), door=d, sx=sx, lit=lit, day=("JAN", "1")), cams(t, k)); bj = A(5, "बुझाओ")
    head(c, t, 2, "Sone se pehle BAHAR", A(5, "सोने") - .05, col="#22b07a"); bar(c, t, "Hawa mein ZEHER", sim.level(f) / FULL, T5 + .1); caps(c, t); note(c, SMALL); z = t - A(5, "नींद")
    if z > 0: [txt(c, "z", 760 + i * 34 + 8 * math.sin(t * 2 + i), PY + 660 - i * 46 - 20 * z, 40 + i * 10, "#dce8ff", clamp(z * 3 - i * .5)) for i in range(3)]
CMP = T6 - 1.75
def compare(c, t):
    """the same room, both ways, one above the other"""
    frame_(c); u = out(t, CMP, .35); f2, d, sx, lit = after(T6); h = 492
    for i, (sm, f, hr, sx_, li, lab, col) in enumerate(((CLOSED, N0 - 60 + 30 * (t - CMP), 5.5, STOVE[0], 1., "andar jalti rahi", "#ff5a3c"), (OPEN, 300 + 15 * (t - CMP), 5.5, OUT[0] + 46, 0., "sone se pehle bahar", "#22b07a"))):
        y = PY + i * (h + 16); c.save(); c.translate((1 - u) * (-1080 if i == 0 else 1080), 0); view(c, lambda c: room(c, t, sm, f, hr, sx=sx_, lit=li, breath=i), (500, 640, 1.06), y, h); b_, w = blob(lab, 8, 46); rrect(c, 30, y + 22, w + 110, 76, 38, "#0b1020", .88, 0); c.drawCircle(68, y + 60, 26, P(AntiAlias=True, Color4f=C(col))); txt(c, str(i + 1), 68, y + 60, 38, "#ffffff"); c.drawTextBlob(b_, 108, y + 76, P(AntiAlias=True, Color4f=C("#ffffff"))); c.restore()
    txt(c, "EK HI KAMRA,", 540, 132, 84, "#ffffff", u); txt(c, "DO RAATEIN", 540, 240, 104, "#ffd23a", u); caps(c, t, until=T6 - .9); note(c, SMALL)
def keep(c, t):
    frame_(c); view(c, lambda c: room(c, t, OPEN, 300 + 10 * (t - T6), 23.5, sx=OUT[0] + 46, lit=0.), (540, 500, 1.)); c.drawPaint(P(Color4f=C("#0b1020", .72 * out(t, T6, .3)))); k, v = A(6, "अंगीठी"), A(6, "और")
    yaad(c, t, [("sone se pehle", "ANGEETHI BAHAR", k, "#c8281c"), ("khidki khuli ho, tab bhi", "KHATRA hai", A(6, "कभी"), "#a8481a"), ("sar dard ya chakkar aaye?", "TURANT BAHAR jao", A(6, "मत") + .45, "#1f8a4a")], T6 + .02, y=860); s = spring(t, v, 2., .5); plate(c, 540, 1560, "ye video", "GHARWALON ko BHEJO", s * (1 + .018 * math.sin((t - v) * 5)), "#ffd23a", "#2a1408", 84, -1.5)
SC = [(0, "cut", hook), (T2, "cut", test1), (T4, "cut", test1b), (T5, "cut", test2), (CMP, "cut", compare), (T6, "cut", keep)]
if __name__ == "__main__": run(SC)
