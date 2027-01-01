"""Gas leak! Light jalaoge?  Idea 3 of IDEAS.md: one kitchen, two ways. A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow"))
from ways import *
import cv2
from room import IN, WALL, DOOR, WIN, SLAB, LEAK, CYL
GAS = [(0, "#58c8b0"), (.25, "#a8dc6a"), (.5, "#ffe04a"), (.75, "#ff9a2e"), (1, "#ff5a2a")]; LEAKS, OPEN = (Sim(n, GAS, .8, clear=(0, 0, 0, 0)) for n in ("leak", "open")); FULL = LEAKS.lv[-1]; N0 = LEAKS.n - 1; l, t_, r, b = IN; BOARD = (738, 640)
def rect(c, x, y, w, h, col, a=1.): c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(AntiAlias=True, Color4f=C(col, a)))
def poly(c, pts, col, a=1.): p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def disc(c, x, y, q, col, a=1.): c.drawCircle(x, y, q, P(AntiAlias=True, Color4f=C(col, a)))
def arc(c, x, y, q, a0, a1, w, col, a=1.): c.drawArc(skia.Rect.MakeXYWH(x - q, y - q, 2 * q, 2 * q), a0, a1, False, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=w, StrokeCap=P.kRound_Cap, Color4f=C(col, a)))
def grad(c, x, y, w, h, *cols): c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(Shader=skia.GradientShader.MakeLinear([(0, y), (0, y + h)], [C(q).toColor() for q in cols])))
def cylinder(c, x, y, k=1., knob=0.):
    """the red cooking-gas cylinder with its regulator; y is the floor"""
    c.save(); c.translate(x, y); c.scale(k, k); c.drawRoundRect(skia.Rect.MakeXYWH(-58, -130, 116, 126), 34, 34, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(-58, 0), (58, 0)], [C("#8e1218").toColor(), C("#e8383a").toColor(), C("#c0202a").toColor(), C("#7c1016").toColor()]))); rect(c, -44, -8, 88, 8, "#7c1016"); rect(c, -58, -74, 116, 5, "#7c1016", .6); [c.drawLine(s * 34, -124, s * 30, -160, P(AntiAlias=True, Color4f=C("#c0202a"), StrokeWidth=7)) for s in (-1, 1)]; c.drawLine(-38, -160, 38, -160, P(AntiAlias=True, Color4f=C("#c0202a"), StrokeWidth=9, StrokeCap=P.kRound_Cap)); rect(c, -9, -142, 18, 16, "#c8a24a"); rrect(c, -19, -160, 38, 22, 7, "#2a62b8", 1, 0); c.save(); c.translate(0, -164); c.rotate(90 * knob); rrect(c, -16, -6, 32, 10, 4, "#14161d", 1, 0); c.restore(); c.restore()
def kitchen(c, t, sim=None, f=0., door=0., win=0., knob=0., light=0., dark=0.):
    grad(c, 0, 0, 1080, 1000, "#070c22", "#1a2450", "#3a3a66"); R = random.Random(8); [disc(c, R.uniform(0, 1080), R.uniform(0, 420), R.uniform(1.2, 3), "#ffffff", .35 + .3 * math.sin(t * 2 + i)) for i in range(40)]; disc(c, 980, 120, 40, "#fff0c4"); disc(c, 964, 110, 36, "#0b1230"); rect(c, 0, 900, 1080, 100, "#2c2438")
    grad(c, l, t_, r - l, b - t_, "#274a5e", "#1d3546"); rect(c, l, 478, r - l, 162, "#3a6a78", .75); [rect(c, l, 478 + i * 54, r - l, 3, "#1d3546") for i in range(4)]; [rect(c, l + i * 54, 478, 3, 162, "#1d3546") for i in range(14)]
    w0, w1 = WIN; rect(c, 190, 350, 190, 12, "#6a3a1c"); [rrect(c, 200 + i * 46, 350 - h, 36, h, 8, "#b9c2d0", 1, 0, "#8a93a2") for i, h in enumerate((50, 38, 56, 44))]; c.drawLine(470, t_, 470, 360, P(Color4f=C("#14202c"), StrokeWidth=5)); disc(c, 470, 378, 20, "#fff2c0" if light > .5 else "#8a98a4"); disc(c, 470, 378, 170, "#fff2c0", .16 * light) if light > .02 else None
    [c.drawLine(560 + i * 34, 420, 560 + i * 34, 452, P(Color4f=C("#9aa6b4"), StrokeWidth=5)) for i in range(4)]; rect(c, 545, 414, 130, 8, "#9aa6b4"); [disc(c, 560 + i * 34, 468, 13 + 3 * (i % 2), "#7c8896") for i in range(4)]
    x0, x1, y0, y1 = SLAB; rect(c, x0, y0, x1 - x0, y1 - y0, "#1a1c24"); rect(c, x0, y0, x1 - x0, 6, "#5a6070"); rect(c, x1 - 16, y1, 16, 900 - y1, "#2a3a48"); rrect(c, 250, 606, 190, 30, 8, "#c6ced8", 1, 0); [rrect(c, 268 + i * 86, 594, 70, 12, 5, "#22252e", 1, 0) for i in (0, 1)]; [disc(c, 304 + i * 82, 621, 8, "#22252e") for i in (0, 1)]; p = skia.Path(); p.moveTo(212, 744); p.cubicTo(212, 690, 330, 740, 330, 664); c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=9, Color4f=C("#e8782a"))); cylinder(c, CYL[0], 900, 1., knob); x, y = BOARD; rrect(c, x - 26, y - 36, 52, 72, 8, "#f2efe6", 1, 0); [rrect(c, x - 18 + i * 20, y - 26, 16, 26, 4, "#d6d0c0", 1, 0) for i in (0, 1)]; disc(c, x - 8, y + 16, 4, "#5a5448"); disc(c, x + 8, y + 16, 4, "#5a5448")
    if sim: sim.draw(c, f)
    E_, B_ = "#efd9b4", "#b5522f"; rect(c, l - WALL, t_ - WALL, r - l + 2 * WALL, WALL, E_); rect(c, l - WALL, t_, WALL, w0 - t_, E_); rect(c, l - WALL, w1, WALL, b - w1, E_); rect(c, r, t_, WALL, DOOR[0] - t_, E_); rect(c, l - WALL, t_ - WALL, 8, b - t_ + WALL, B_); rect(c, r + WALL - 8, t_ - WALL, 8, DOOR[0] - t_ + WALL, B_); X0, X1 = l - WALL - 26, r + WALL + 26; rect(c, X0, t_ - WALL - 18, X1 - X0, 22, B_); rect(c, X0 + 10, t_ - WALL - 66, X1 - X0 - 20, 50, "#d9774a"); [rrect(c, X0 + 34 + i * 62, t_ - WALL - 56, 30, 30, 15, "#8e3c20", 1, 0) for i in range(12)]; rect(c, X0, t_ - WALL - 76, X1 - X0, 14, E_); x, y = 560, t_ - WALL - 76; rrect(c, x, y - 112, 128, 112, 16, "#16181e", 1, 0, "#0a0b0f"); [rect(c, x, y - 92 + i * 24, 128, 5, "#2a2e38") for i in range(4)]; rrect(c, x + 38, y - 128, 52, 20, 8, "#22252d", 1, 0); rect(c, l - WALL, b, r - l + 2 * WALL, 24, "#8a5a3a"); rect(c, l - WALL, b, r - l + 2 * WALL, 6, "#c48a5a")
    [rect(c, l - WALL, q - 5, WALL, 10, "#6a3a1c") for q in (w0, w1)]; (rect(c, l - 25, w0, 14, w1 - w0, "#a9d4ea", .92) if win < .05 else poly(c, [(l - WALL, w0), (l - WALL - 64 * win, w0 + 14), (l - WALL - 64 * win, w1 + 10), (l - WALL, w1)], "#a9d4ea", .8)); d0, d1 = DOOR
    if door < .02: rect(c, r + 8, d0, 20, d1 - d0, "#7a4320"); disc(c, r + 6, 726, 7, "#ffd06a")
    else: q = 112 * door; poly(c, [(r + WALL, d0), (r + WALL + q, d0 + 22 * door), (r + WALL + q, d1 + 14 * door), (r + WALL, d1)], "#7a4320"); poly(c, [(r + WALL + q * .2, d0 + 34), (r + WALL + q * .8, d0 + 44), (r + WALL + q * .8, 700), (r + WALL + q * .2, 704)], "#92562c")
    if dark: rect(c, 0, 0, 1080, 1000, "#04060c", dark)
_r = np.random.default_rng(3); NZ = sum(cv2.resize(np.tile(_r.normal(0, 1, (m, n)).astype(np.float32), (3, 3)), (1536, 1536), interpolation=cv2.INTER_CUBIC)[512:1024, 512:1024] * k for m, n, k in ((4, 7, .55), (8, 14, .3), (16, 30, .15)))      # long upright tongues, no seam
_fy, _fx = np.mgrid[0:450, 0:540].astype(np.float32)
def nz(dx, dy, k=1.): return cv2.remap(NZ, (_fx * k + dx) % 512, (_fy * k * .8 + dy) % 512, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
def fire(c, t, t0, f):
    """the flame runs along the gas from the switch, and stands higher than the gas did"""
    u = t - t0
    if u < 0: return
    g = cv2.resize(LEAKS.d[int(f)], (540, 450), interpolation=cv2.INTER_AREA).astype(np.float32) / 204; col = np.clip(g, 0, 1).sum(0); col = cv2.GaussianBlur(col[None], (0, 0), 14)[0]; n1, n2 = nz(7 * math.sin(t * 3), t * 420), nz(200, t * 700, 1.7); d = np.hypot(_fx * 2 - BOARD[0], (_fy * 2 - BOARD[1]) * 1.1) + 60 * n1; lit = np.clip((u * 1250 - d) / 120, 0, 1); age = np.clip((u * 1250 - d) / 1250, 0, 1)
    top = 450 - col * (1.05 + 1.15 * np.minimum(1, age * 2.2)) * (1 + .30 * n1); k = np.clip((_fy - top) / 46 + .35 * n2, 0, 1) * lit; hot = np.clip(k * (1.1 - .62 * age) + .20 * n2 * k + .25 * np.clip((_fy - 300) / 150, 0, 1) * k * (1 - age), 0, 1); stops = [(0, (70, 8, 4)), (.25, (200, 36, 12)), (.5, (255, 120, 20)), (.75, (255, 206, 72)), (1, (255, 250, 216))]; im = np.zeros((450, 540, 4), np.uint8)
    for j in range(3): im[..., j] = np.interp(hot, [q for q, _ in stops], [v[j] for _, v in stops])
    im[..., 3] = np.clip(hot * 2.6, 0, 1) * 255; im[:IN[1] // 2] = 0; im[:, :IN[0] // 2] = 0; im[:, IN[2] // 2:] = 0; c.drawImageRect(skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType), skia.Rect.MakeXYWH(0, 0, 1080, 900), SAMP); rect(c, 0, 0, 1080, 1000, "#ffb04a", .5 * math.exp(-((u - .34) / .16) ** 2)); rect(c, 0, 0, 1080, 1000, "#0a0506", .45 * clamp((u - 1.) * 1.2))
def finger(c, x, y):
    """a pointing hand from the right; its tip is at x, y"""
    s, d = "#d79a6c", "#b87c50"; rrect(c, x + 190, y - 70, 330, 250, 90, s, 1, 0); [rrect(c, x + 150, y + 26 + i * 52, 210, 56, 28, d if i % 2 else s, 1, 0) for i in range(3)]; rrect(c, x, y - 34, 330, 66, 33, s, 1, 0); rrect(c, x + 6, y - 26, 48, 32, 15, "#f2cdb0", 1, 0); rrect(c, x + 430, y - 90, 400, 290, 40, "#2f6fb8", 1, 0)
def plate_(c, t, on=0., near=1.):
    """a big switchboard; on = the first switch is pressed; near = how close the finger is"""
    grad(c, 0, 0, 1080, 1000, "#274a5e", "#1d3546"); rrect(c, 190, 190, 620, 620, 44, "#000000", .25, 0); rrect(c, 180, 174, 620, 620, 44, "#f4f1e8", 1, 0); rrect(c, 204, 198, 572, 572, 32, "#e6e1d3", 1, 0)
    for i in range(3): x, y = 232 + i * 176, 236; u = on if i == 2 else 0.; rrect(c, x, y, 160, 270, 22, "#cfc8b6", 1, 0); rrect(c, x + 10, y + 10, 140, 250, 18, "#fbf9f2", 1, 0); rect(c, x + 10, y + 10 + 125 * (1 - u), 140, 125, "#d9d3c2", .9); disc(c, x + 80, y + 40 + 180 * u, 9, "#e23a2a" if u > .5 else "#b5ae9c")
    [disc(c, 300 + dx, 600 + dy, q, "#4a4438") for dx, dy, q in ((90, 0, 22), (30, 80, 17), (150, 80, 17))]; rrect(c, 560, 560, 190, 160, 20, "#fbf9f2", 1, 0); disc(c, 655, 640, 46, "#d9d3c2"); rrect(c, 648, 600, 14, 44, 6, "#4a4438", 1, 0); finger(c, mix(1080, 664, near), 372 + 10 * math.sin(t * 5) * (1 - on)) if near > .01 else None
def wisps(c, t, a=1., n=46):
    """gas drifting past, seen from close"""
    for i in range(n): R = random.Random(i + 40); k = R.random(); x = (R.uniform(0, 1400) + t * mix(40, 130, k)) % 1400 - 160; y = R.uniform(120, 1000) + 26 * math.sin(t * R.uniform(.6, 1.3) + i); q = mix(26, 110, k); c.drawCircle(x, y, q, P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), q, [C(("#ffd02a", "#8ed04a", "#ff8a1e")[i % 3], .42 * a).toColor(), C(("#ffd02a", "#8ed04a", "#ff8a1e")[i % 3], 0.).toColor()])))
def spark(c, t, u):
    """inside the switch: two pieces of copper nearly touch, and the spark jumps"""
    grad(c, 0, 0, 1080, 1000, "#14202e", "#0b131c"); rrect(c, 120, 170, 840, 660, 60, "#e6e1d3", 1, 0); rrect(c, 160, 210, 760, 580, 44, "#1a2230", 1, 0); R = random.Random(2); [disc(c, 180 + (R.uniform(0, 720) + t * R.uniform(10, 40)) % 720, R.uniform(230, 770), R.uniform(5, 11), ("#a8dc6a", "#ffe04a")[i % 2], .55) for i in range(90)]; g = mix(150, 26, u); cu, c2 = "#d98a4a", "#f2b87a"
    rect(c, 160, 560, 330, 50, cu); rect(c, 160, 560, 330, 10, c2); rrect(c, 440, 520, 90, 50, 14, "#f4d8a0", 1, 0); c.save(); c.translate(920, 520 - g); c.rotate(5 * (1 - u)); rect(c, -430, -50, 430, 50, cu); rect(c, -430, -50, 430, 10, c2); rrect(c, -480, -12, 90, 42, 14, "#f4d8a0", 1, 0); c.restore(); k = clamp((u - .72) / .2)
    if k > 0:
        x, y = 486, 512; c.drawCircle(x, y, 330 * k, P(BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeRadial((x, y), 330 * k, [C("#9adcff", .9).toColor(), C("#3a7aff", .3).toColor(), 0]))); R = random.Random(int(t * 30))
        for i in range(13): a = R.uniform(0, 6.283); q = R.uniform(60, 210) * k; m = (x + math.cos(a) * q * .5 + R.uniform(-16, 16), y + math.sin(a) * q * .5 + R.uniform(-16, 16)); p = skia.Path(); p.moveTo(x, y); p.lineTo(*m); p.lineTo(x + math.cos(a) * q, y + math.sin(a) * q); c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=6, Color4f=C("#eafaff")))
        disc(c, x, y, 26 * k, "#ffffff")
def regulator(c, t, u):
    """the top of the cylinder, close up; the knob turns to OFF"""
    grad(c, 0, 0, 1080, 1000, "#274a5e", "#1d3546"); c.drawOval(skia.Rect.MakeXYWH(40, 700, 1000, 700), P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(40, 0), (1040, 0)], [C("#8e1218").toColor(), C("#e8383a").toColor(), C("#c0202a").toColor(), C("#7c1016").toColor()]))); [c.drawLine(540 + s * 380, 860, 540 + s * 330, 260, P(AntiAlias=True, Color4f=C("#a81a22"), StrokeWidth=44)) for s in (-1, 1)]; arc(c, 540, 350, 340, 190, 160, 50, "#c0202a"); rect(c, 480, 590, 120, 140, "#b08a3a"); [rect(c, 480, 610 + i * 24, 120, 6, "#8a6a28") for i in range(5)]; rrect(c, 390, 420, 300, 190, 50, "#2a62b8", 1, 0); rrect(c, 410, 436, 260, 50, 22, "#4a86dc", .8, 0); c.drawLine(690, 520, 1080, 560, P(AntiAlias=True, Color4f=C("#e8782a"), StrokeWidth=64)); c.drawLine(690, 520, 800, 531, P(AntiAlias=True, Color4f=C("#c8d0da"), StrokeWidth=78))
    for i in range(24): q = random.Random(i); k = (t * q.uniform(.7, 1.3) + q.random()) % 1; disc(c, 700 + 260 * k, 470 + q.uniform(-60, 50) + 190 * k * k, 12 + 26 * k, "#ffe04a", .5 * (1 - k) * (1 - u))
    c.save(); c.translate(540, 400); c.rotate(-90 + 90 * u); c.drawRoundRect(skia.Rect.MakeXYWH(-150, -46, 300, 92), 40, 40, P(AntiAlias=True, Color4f=C("#14161d"))); c.drawRoundRect(skia.Rect.MakeXYWH(-130, -34, 260, 24), 12, 12, P(AntiAlias=True, Color4f=C("#3a3f4c"))); c.restore(); txt(c, "OFF" if u > .5 else "ON", 540, 548, 76, "#ffffff")
def fan(c, t, x, y, k):
    c.save(); c.translate(x, y); c.scale(k, k); disc(c, 0, 0, 150, "#c6ced8"); disc(c, 0, 0, 134, "#1a2230"); c.rotate(t * 260 % 360); [(c.save(), c.rotate(a), c.drawOval(skia.Rect.MakeXYWH(12, -34, 112, 68), P(AntiAlias=True, Color4f=C("#7c8ca0"))), c.restore()) for a in (0, 90, 180, 270)]; disc(c, 0, 0, 30, "#e6ebf2"); c.restore()
def frame_(c): c.drawPaint(P(Color4f=C(NIGHT))); rect(c, 0, PY - 6, W, PH + 12, "#1c2644")
SMALL = "samjhane ke liye: asal mein gas DIKHTI nahi"
T2, T3, T4, T5, T6, T7 = (CUT(i) for i in (2, 3, 4, 5, 6, 7)); PRESS = A(3, "दबाया"); IGN = A(3, "बस") - .05; DR, WN = A(5, "दरवाज़ा"), A(5, "खिड़की")
def fleak(t): return N0 * clamp((t - T2 + .15) / (T3 - T2)) ** .9
def lvl(t, f, sim): return sim.level(f) / FULL
def hook(c, t):
    frame_(c); sw, st = A(1, "लाइट"), A(1, "रुको")
    if t < sw - .1: view(c, lambda c: kitchen(c, t, LEAKS, N0 - 130 + 30 * t), cams(t, [(0, 500, 650, 1.42), (A(1, "गैस") - .2, 430, 690, 1.75)]))
    else: n = inout(t, sw - .1, max(.5, st - sw - .25)) * .97 - .16 * out(t, st, .25); view(c, lambda c: plate_(c, t, 0., max(0, n)), (560, 440, 1.04 + .14 * inout(t, sw, 1.5))); s = spring(t, st - .03, 2.1, .45); (c.save(), c.translate(540, PY + 520), c.scale(s, s), disc(c, 0, 0, 230, "#d3202f"), txt(c, "RUKO!", 0, 0, 130, "#ffffff"), c.restore()) if s > .02 else None
    title(c, t, "GAS LEAK!", "LIGHT JALAOGE?"); caps(c, t); note(c, SMALL)
def spread(c, t):
    f = fleak(t); up, fl = A(2, "ऊपर"), A(2, "फ़र्श"); frame_(c); view(c, lambda c: kitchen(c, t, LEAKS, f), cams(t, [(0, 250, 760, 2.1), (up - .2, 420, 640, 1.35), (fl - .15, 450, 760, 1.5), (A(2, "दिखती") - .2, 500, 540, 1.04)])); u = spring(t, up - .05, 2., .5) * (1 - out(t, fl - .25, .2))
    if u > .02: c.save(); c.translate(540, PY + 300); c.scale(u, u); [c.drawLine(0, 110, 0, -60, P(AntiAlias=True, Color4f=C("#ffffff"), StrokeWidth=34, StrokeCap=P.kRound_Cap))]; poly(c, [(0, -130), (-70, -40), (70, -40)], "#ffffff"); cross(c, 0, 0, 120, 1.); c.restore()
    head(c, t, 0, "hawa se BHAARI", T2 + .05, col="#ffffff"); bar(c, t, "Kitchen mein GAS", lvl(t, f, LEAKS), T2 + .1); caps(c, t); note(c, SMALL)
def boom_(c, t):
    frame_(c); ins = A(3, "अंदर"); sh = 16 * math.exp(-max(0, t - IGN - .25) * 2.6) * (t > IGN + .15)
    if t < ins - .08: view(c, lambda c: (plate_(c, t, out(t, PRESS + .05, .1), inout(t, T3 - .5, .55)), wisps(c, t)), (600, 410, 1.10 + .26 * inout(t, T3, max(.8, ins - T3))))
    elif t < IGN: view(c, lambda c: spark(c, t, inout(t, ins, max(.5, A(3, "चिंगारी") + .15 - ins))), (510, 510, 1.05 + .2 * inout(t, ins, 1.6)))
    else: view(c, lambda c: (c.translate(sh * math.sin(t * 71), sh * math.cos(t * 63)), kitchen(c, t, LEAKS if t < IGN + .5 else None, N0, light=1. if t < IGN + .3 else 0.), fire(c, t, IGN, N0)), (540, 560, 1.12 - .08 * inout(t, IGN, .8)))
    head(c, t, 0, "Switch dabaya...", T3 + .03, col="#ff8a7a"); bar(c, t, "Kitchen mein GAS", 1., T3 - 1); caps(c, t); note(c, SMALL)
def never(c, t):
    frame_(c); a, on, of, fn = A(4, "कोई"), A(4, "ऑन"), A(4, "ऑफ़"), A(4, "पंखा")
    def pic(c):
        if t < fn - .1:
            plate_(c, t, 0., .0)
            for w, x, q in (("ON", 300, on), ("OFF", 700, of)):
                s = spring(t, q - .04, 2., .5)
                if s > .02: c.save(); c.translate(x, 880); c.scale(s, s); rrect(c, -150, -62, 300, 124, 30, "#0b1020", .94, 0); txt(c, w, 0, 0, 92, "#ffffff"); c.drawLine(-120, 0, 120, 0, P(AntiAlias=True, Color4f=C("#d3202f"), StrokeWidth=16, StrokeCap=P.kRound_Cap)); c.restore()
        else: grad(c, 0, 0, 1080, 1000, "#274a5e", "#1d3546"); fan(c, t, 540, 500, 1.3 + .7 * spring(t, fn - .05, 1.9, .55))
    view(c, pic, (500, 540, 1.0 + .03 * (t - T4))); cross(c, 500 if t < fn - .1 else 540, PY + 470, 250, spring(t, (A(4, "स्विच") if t < fn - .1 else fn + .28) - .04, 2.1, .45)); head(c, t, 0, "kuch bhi MAT chhuo", a - .1, col="#ffffff"); txt(c, "toh kya karein?", 540, 205, 80, "#ffffff", clamp((a - .1 - t) * 6)); caps(c, t); note(c, "maachis, fan, fridge, phone: andar kuch nahi")
def fopen(t): return clamp((t - DR - .1) * 30 * .95, 0, OPEN.n - 1)
def clear(c, t):
    frame_(c); rg = A(5, "बंद"); f = fopen(t)
    if t < A(5, "फिर") - .05: view(c, lambda c: regulator(c, t, inout(t, rg - .15, .4)), (540, 500, 1.0 + .10 * inout(t, T5, 2.))); tick(c, 830, PY + 240, 96, spring(t, rg + .25, 2., .5))
    else: sim, g = (LEAKS, N0 - 30 * max(0, DR + .1 - t)) if t < DR + .1 else (OPEN, f); view(c, lambda c: kitchen(c, t, sim, g, out(t, DR, .45), out(t, WN + .05, .4), 1.), cams(t, [(0, 560, 560, 1.06), (A(5, "क्योंकि") - .15, 720, 760, 1.55), (WN - .2, 500, 560, 1.)]))
    head(c, t, 1, "Regulator BAND", T5 + .02, A(5, "फिर") - .1, col="#22b07a"); head(c, t, 2, "DARWAZA poora khula", A(5, "फिर"), col="#22b07a"); bar(c, t, "Kitchen mein GAS", (OPEN.level(f) / FULL if t > DR + .1 else 1.), T5 - 1); caps(c, t); note(c, "gas paani ki tarah darwaze se bahar behti hai" if t > A(5, "क्योंकि") else SMALL)
def call(c, t):
    frame_(c); D = [A(6, w) for w in ("एक", "नौ", "शून्य", "छह")]
    def pic(c):
        kitchen(c, t, OPEN, min(OPEN.n - 1, fopen(t)), 1., 1., 1.); rect(c, 0, 0, 1080, 1000, "#060a18", .62); u = out(t, T6, .45); c.save(); c.translate(540, 520 + 700 * (1 - u)); c.rotate(-3 + 1.1 * math.sin(t * 2.1)); rrect(c, -250, -440, 500, 900, 64, "#0a0c12", 1, .6); rrect(c, -232, -422, 464, 864, 50, "#16203a", 1, 0); txt(c, "LPG emergency", 0, -330, 46, "#9fb4dc", f=5); [txt(c, d, -126 + i * 84, -220, 150 * max(.01, spring(t, q - .04, 1.9, .55)), "#ffd23a") for i, (d, q) in enumerate(zip("1906", D)) if t > q - .04]
        keys = "123456789*0#"
        for i, k in enumerate(keys): x, y = -130 + (i % 3) * 130, -70 + (i // 3) * 108; hit = max([math.exp(-max(0, t - q) * 6) * (t > q - .03) for d, q in zip("1906", D) if d == k] or [0]); disc(c, x, y, 46, "#2a3a62"); disc(c, x, y, 46, "#ffd23a", hit); txt(c, k, x, y, 50, "#ffffff")
        g = (t * 1.4) % 1; disc(c, 0, 378, 46 + 40 * g, "#22b07a", .6 * (1 - g)); disc(c, 0, 378, 46, "#22b07a"); c.restore()
    view(c, pic, (540, 520, 1.0 + .04 * inout(t, D[0], 2.))); head(c, t, 3, "BAHAR se phone", T6 + .02, col="#22b07a"); caps(c, t); note(c, "1906: LPG leak ki emergency helpline, 24 ghante")
def keep(c, t):
    frame_(c); view(c, lambda c: kitchen(c, t, OPEN, OPEN.n - 60 + 10 * (t - T7), 1., 1., 1.), (540, 500, 1. + .03 * (t - T7))); c.drawPaint(P(Color4f=C("#0b1020", .72 * out(t, T7, .3)))); k, d, v = A(7, "स्विच"), A(7, "दरवाज़ा"), A(7, "और")
    yaad(c, t, [("gas ki badbu aaye?", "SWITCH mat chhuo", A(7, "गैस"), "#c8281c"), ("regulator band, aur", "DARWAZA poora khola", d, "#1f8a4a"), ("bahar jaakar phone", "1906", d + .7, "#1f5fc0")], T7 + .02, y=860); s = spring(t, v, 2., .5); plate(c, 540, 1560, "ye video", "MUMMY ko BHEJO", s * (1 + .018 * math.sin((t - v) * 5)), "#ffd23a", "#2a1408", 88, -1.5)
SC = [(0, "cut", hook), (T2, "cut", spread), (T3, "cut", boom_), (T4, "cut", never), (T5, "cut", clear), (T6, "cut", call), (T7, "cut", keep)]
if __name__ == "__main__": run(SC)
