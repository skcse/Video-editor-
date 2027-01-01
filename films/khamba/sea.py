"""A cut through sea, mud and rock, in picture units 1080 x 1000. 16 units are about a metre downwards; widths are drawn larger so that one can see inside."""
from ways import *
SEA, BED, ROCK, TIP, TOP = 250, 418, 660, 812, 176; X0, HW = 540, 82                      # water level, sea floor, rock, bottom of the hole, top of the pipe; middle and half width of the pipe
def rect(c, x, y, w, h, col, a=1.): c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(AntiAlias=True, Color4f=C(col, a)))
def poly(c, pts, col, a=1.): p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def disc(c, x, y, q, col, a=1.): c.drawCircle(x, y, q, P(AntiAlias=True, Color4f=C(col, a)))
def grad(c, x, y, w, h, cols, down=True): c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x, y), (x, y + h) if down else (x + w, y)], [C(q).toColor() for q in cols])))
def wave(x, t, k=1.): return k * (7 * math.sin(x / 62 + t * 1.7) + 4 * math.sin(x / 27 - t * 2.3) + 2.5 * math.sin(x / 13 + t * 3.1))
def swell_(c, t, y, col, a, k=1., o=0.): p = skia.Path(); p.moveTo(0, SEA + 400); [p.lineTo(x, y + wave(x + o, t, k)) for x in range(0, 1092, 12)]; p.lineTo(1080, SEA + 400); p.close(); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, 1080, BED + 30)); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a))); c.restore()
def sky(c, t):
    grad(c, 0, 0, 1080, SEA + 30, ("#ffb06a", "#ffd9a0", "#fff0cc")); disc(c, 860, 150, 46, "#fff6dc"); disc(c, 860, 150, 90, "#fff6dc", .28); R = random.Random(4); x = -20
    while x < 1100: w, h = R.uniform(18, 46), R.uniform(20, 96); rect(c, x, SEA - h, w, h + 20, "#d99a72", .55); x += w + R.uniform(0, 14)
    for i in range(4): bx, by = (t * 26 + i * 310) % 1240 - 80, 60 + i * 21 + 8 * math.sin(t + i); f = 9 * math.sin(t * 7 + i); [c.drawLine(bx, by, bx + s * 17, by - 6 - f, P(AntiAlias=True, Color4f=C("#6a4a3a"), StrokeWidth=4, StrokeCap=P.kRound_Cap)) for s in (-1, 1)]
def water(c, t):
    swell_(c, t, SEA - 7, "#3f9fb0", 1., .8, 200); c.save(); p = skia.Path(); p.moveTo(0, BED + 30); [p.lineTo(x, SEA + wave(x, t)) for x in range(0, 1092, 12)]; p.lineTo(1080, BED + 30); p.close(); c.clipPath(p, True); grad(c, 0, SEA - 20, 1080, BED - SEA + 50, ("#2590a8", "#14627e", "#0c3f5a"))
    for i in range(7): x = (i * 176 + 30 * math.sin(t * .3 + i)) % 1240 - 60; a = .10 + .05 * math.sin(t * .8 + i * 2); poly(c, [(x, SEA - 20), (x + 44, SEA - 20), (x - 60, BED + 30), (x - 150, BED + 30)], "#d8fbff", a)
    for i in range(7): s = 1 if i % 2 else -1; R = random.Random(i + 30); fx = (s * t * R.uniform(18, 40) + R.uniform(0, 1300)) % 1300 - 110; fy = R.uniform(SEA + 46, BED - 34) + 5 * math.sin(t * 2 + i); k = R.uniform(.7, 1.15); col = ("#ffb04a", "#ff7a5a", "#ffe08a")[i % 3]; c.save(); c.translate(fx, fy); c.scale(s * k, k); poly(c, [(-14, 0), (-32, -11 + 4 * math.sin(t * 9 + i)), (-32, 11 + 4 * math.sin(t * 9 + i))], col); c.drawOval(skia.Rect.MakeXYWH(-20, -10, 40, 20), P(AntiAlias=True, Color4f=C(col))); disc(c, 11, -2, 2.6, "#14202c"); c.restore()
    c.restore(); p = skia.Path(); p.moveTo(0, SEA + wave(0, t)); [p.lineTo(x, SEA + wave(x, t)) for x in range(0, 1092, 12)]; c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=4, Color4f=C("#e6fbff", .75)))
_g = random.Random(9); STONES = [(_g.uniform(0, 1080), _g.uniform(BED + 26, ROCK - 10), _g.uniform(3, 11), _g.choice(("#8a6844", "#5c4028", "#a88458"))) for _ in range(150)]; CRACKS = [(_g.uniform(0, 1080), _g.uniform(ROCK + 30, 990), _g.uniform(-60, 60), _g.uniform(14, 50)) for _ in range(46)]
def ground(c):
    p = skia.Path(); p.moveTo(0, 1000); [p.lineTo(x, BED + 7 * math.sin(x / 90) + 4 * math.sin(x / 31)) for x in range(0, 1092, 12)]; p.lineTo(1080, 1000); p.close(); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, BED), (0, ROCK)], [C("#8a6440").toColor(), C("#5e4128").toColor()]))); [disc(c, x, y, r_, col, .8) for x, y, r_, col in STONES]
    p = skia.Path(); p.moveTo(0, 1000); [p.lineTo(x, ROCK + 16 * math.sin(x / 120 + 1) + 9 * math.sin(x / 41)) for x in range(0, 1092, 12)]; p.lineTo(1080, 1000); p.close(); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, ROCK), (0, 1000)], [C("#6c7484").toColor(), C("#3c4250").toColor()]))); [c.drawLine(x, y, x + dx, y + dy, P(AntiAlias=True, Color4f=C("#2c313d", .7), StrokeWidth=3)) for x, y, dx, dy in CRACKS]
def ruler(c, a=1.):
    if a <= .01: return
    rect(c, 372, SEA, 6, TIP - SEA, "#ffffff", .9 * a); [(rect(c, 360, SEA + m * 16, 30, 5, "#ffffff", a), txt(c, f"{m} m", 306, SEA + m * 16, 32, "#ffffff", a)) for m in (0, 10, 20, 30, 35)]
def barge(c, t, x=40, boom=True):
    y = SEA - 4 + 4 * math.sin(t * 1.3); c.save(); c.translate(0, y - SEA); c.rotate(.7 * math.sin(t * 1.1), x + 150, SEA); poly(c, [(x, SEA - 34), (x + 330, SEA - 34), (x + 306, SEA + 26), (x + 24, SEA + 26)], "#b8402c"); rect(c, x, SEA - 40, 330, 9, "#e8e2d4"); rrect(c, x + 26, SEA - 100, 92, 62, 8, "#ffd04a", 1, 0); rect(c, x + 40, SEA - 90, 32, 26, "#20303e"); rect(c, x + 82, SEA - 90, 24, 26, "#20303e")
    if boom: a, b = (x + 180, SEA - 44), (X0, 26); [c.drawLine(a[0] + s, a[1], b[0] + s * .3, b[1], P(AntiAlias=True, Color4f=C("#e8a02a"), StrokeWidth=8)) for s in (-16, 16)]; [c.drawLine(mix(a[0], b[0], u) - 14 * (1 - u), mix(a[1], b[1], u), mix(a[0], b[0], u + .08) + 14 * (1 - u), mix(a[1], b[1], u + .08), P(AntiAlias=True, Color4f=C("#e8a02a"), StrokeWidth=4)) for u in [i * .1 for i in range(10)]]; rrect(c, x + 146, SEA - 74, 72, 40, 8, "#e8a02a", 1, 0)
    c.restore()
def pipe(c, bot, top=TOP):
    """the steel pipe, cut open: two walls"""
    for s in (-1, 1): x = X0 + s * HW - 9; c.drawRect(skia.Rect.MakeLTRB(x, top, x + 18, bot), P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x, 0), (x + 18, 0)], [C("#5a6474").toColor(), C("#d4dbe6").toColor(), C("#6c7686").toColor()]))); poly(c, [(x, bot), (x + 18, bot), (x + (0 if s < 0 else 18), bot + 14)], "#8a94a4")
    [rect(c, X0 - HW - 15, top + 4, 2 * HW + 30, 10, "#8a94a4")] if top > TOP - 1 else None
def inside(c, t, dug, murky=.55):
    """what is in the pipe: dug out down to 'dug', full of brown water"""
    c.save(); c.clipRect(skia.Rect.MakeLTRB(X0 - HW + 8, SEA - 30, X0 + HW - 8, dug), skia.ClipOp.kIntersect, True); grad(c, X0 - HW, SEA - 30, 2 * HW, max(40, dug - SEA + 30), ("#3a93a4", "#4a6e6c", "#5c5c48")); [disc(c, X0 - HW + 14 + (random.Random(i).uniform(0, 2 * HW - 28)), SEA + (random.Random(i + 99).uniform(0, 560) - t * random.Random(i + 7).uniform(14, 50)) % 560, random.Random(i).uniform(2, 6), "#e8f8f4", .35) for i in range(40)]; c.restore(); c.drawLine(X0 - HW + 8, SEA - 30, X0 + HW - 8, SEA - 30, P(Color4f=C("#e6fbff", .7), StrokeWidth=4))
def hammer(c, y): rect(c, X0 - 5, 20, 10, max(0, y - 110), "#3a3f4c"); rrect(c, X0 - 62, y - 92, 124, 78, 12, "#2c313d", 1, .3); rect(c, X0 - 62, y - 62, 124, 12, "#ffc23a"); rrect(c, X0 - HW - 8, y - 18, 2 * HW + 16, 20, 6, "#4a5262", 1, 0)
def drill(c, t, y):
    rect(c, X0 - 10, 20, 20, y - 90, "#8a94a4"); [rect(c, X0 - 10, 20 + (i * 46 + t * 130) % max(46, y - 100), 20, 6, "#4a5262") for i in range(int(max(0, y - 100) // 46))]; w = HW - 14; rrect(c, X0 - w, y - 84, 2 * w, 66, 8, "#e8a02a", 1, .2); c.save(); c.clipRect(skia.Rect.MakeLTRB(X0 - w, y - 84, X0 + w, y - 18)); [poly(c, [(X0 - w + (i * 44 + t * 150) % (2 * w + 88) - 44, y - 84), (X0 - w + (i * 44 + t * 150) % (2 * w + 88) - 26, y - 84), (X0 - w + (i * 44 + t * 150) % (2 * w + 88) - 54, y - 18), (X0 - w + (i * 44 + t * 150) % (2 * w + 88) - 72, y - 18)], "#a86a14") for i in range(6)]; c.restore()
    for i in range(6): x = X0 - w + 6 + ((i * 24 + t * 210) % (2 * w - 12)); poly(c, [(x - 11, y - 20), (x + 11, y - 20), (x, y + 2)], "#d8dee8")
    for i in range(22): R = random.Random(i); u = (t * R.uniform(.8, 1.5) + R.random()) % 1; disc(c, X0 + R.uniform(-w, w), y - 8 - 90 * u, R.uniform(3, 8) * (1 - u * .5), ("#6a4a2c", "#8a8f9a")[y > ROCK + 20], .8 * (1 - u))
def cage(c, y0, y1):
    """the basket of steel bars"""
    w = HW - 24; [c.drawLine(X0 + k * w / 2, y0, X0 + k * w / 2, y1, P(AntiAlias=True, Color4f=C("#c86a3a"), StrokeWidth=7)) for k in (-2, -1, 0, 1, 2)]; [c.drawOval(skia.Rect.MakeXYWH(X0 - w, y - 7, 2 * w, 14), P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=5, Color4f=C("#e8905a"))) for y in np.arange(y1, max(y0, 0), -30)]
_sp = [(random.Random(i).uniform(-1, 1), random.Random(i + 500).uniform(0, 1), random.Random(i + 900).uniform(2, 6)) for i in range(170)]
def concrete(c, t, lev, bot=TIP, hard=0.):
    """fills the hole from the bottom up to 'lev'"""
    if lev >= bot: return
    c.save(); p = skia.Path(); w = HW - 8; p.moveTo(X0 - w, bot); [p.lineTo(X0 + x, lev + (1 - hard) * 4 * math.sin(x / 11 + t * 6) + 10 * (1 - hard) * (abs(x) / w) ** 2) for x in np.linspace(-w, w, 24)]; p.lineTo(X0 + w, bot); p.close(); c.clipPath(p, True); grad(c, X0 - w, TOP, 2 * w, bot - TOP, ("#b4b8be", "#9a9fa8")); [disc(c, X0 + a * w, TOP + b * (TIP - TOP), r_, ("#6c7078", "#d8dce2")[i % 2], .8) for i, (a, b, r_) in enumerate(_sp)]; c.restore()
def tremie(c, t, bot, pour=0.):
    """the thin pipe with its funnel; concrete runs down inside"""
    c.save(); poly(c, [(X0 - 52, 96), (X0 + 52, 96), (X0 + 17, 146), (X0 - 17, 146)], "#ffc23a"); rect(c, X0 - 17, 146, 34, bot - 146, "#ffc23a"); rect(c, X0 - 10, 146, 20, bot - 146, "#3a3f4c" if pour < .05 else "#a6abb4")
    if pour > .05: [disc(c, X0 + random.Random(i).uniform(-7, 7), 146 + (i * 37 + t * 420) % max(1, bot - 150), 4, "#5c6068") for i in range(int((bot - 146) // 37))]; c.drawOval(skia.Rect.MakeXYWH(X0 - 46, 84, 92, 24), P(AntiAlias=True, Color4f=C("#a6abb4")))
    c.restore()
