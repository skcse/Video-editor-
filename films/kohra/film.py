"""Kohre mein high beam?  Idea 2 of IDEAS.md: one night, two beams. A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow"))
from ways import *
import cv2, json
import light as Lt
RNG = json.load(open(HERE / "sim/range.json")); MAP = {m: np.load(HERE / f"sim/{m}.npz") for m in ("high", "low", "lamp")}; ZS = MAP["high"]["z"]; SIDE = {m: np.load(HERE / f"sim/side_{m}.npy") for m in ("high", "low")}
B0, DET = 1.1e-4, 2.3; HOR, FL, EY = Lt.HOR, Lt.F, Lt.EYE
def rect(c, x, y, w, h, col, a=1.): c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(AntiAlias=True, Color4f=C(col, a)))
def poly(c, pts, col, a=1.): p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
# ---- the driver's view ----
_y, _x = np.mgrid[0:500, 0:540].astype(np.float32); _dy = (_y * 2 + 1 - HOR) / FL; _s = np.where(_dy > .004, EY[1] / np.maximum(_dy, .004), 1e9); _X = EY[0] + ((_x * 2 + 1 - 540) / FL) * _s; _R = np.random.default_rng(5); NOISE = sum(cv2.resize(np.tile(_R.normal(0, 1, (n, n)).astype(np.float32), (3, 3)), (1536, 1536), interpolation=cv2.INTER_CUBIC)[512:1024, 512:1024] * a for n, a in ((4, .5), (8, .35), (16, .2), (32, .1)))      # repeats without a seam
_rx, _ry = _x * 2 - 540, _y * 2 - HOR; _rad = np.log(np.hypot(_rx, _ry) + 30); _ang = np.arctan2(_ry, _rx)
def albedo(dist):
    """the road's own colour; the white dashes run towards you as dist grows"""
    z = _s + dist; a = np.full(_s.shape, .030, np.float32); edge = np.abs(_X) > 3.6; a[edge] = .075; w = .07 + .0016 * _s; fade = np.clip(1.6 - _s / 60, 0, 1); px = 2.4 * np.minimum(_s, 200) / FL; soft = lambda d: np.clip((w - np.abs(d)) / px + .5, 0, 1); dz = np.maximum(px * _s / EY[1], .02); m = z % 9.; dash = np.clip(m / dz + .5, 0, 1) * np.clip((4. - m) / dz + .5, 0, 1) + np.clip((m - 9.) / dz + .5, 0, 1); a += .80 * fade * soft(_X - 1.85) * np.clip(dash, 0, 1); a += .62 * fade * soft(np.abs(_X) - 3.45); grit = cv2.remap(NOISE, ((_X * 40) % 512).astype(np.float32), ((z * 14) % 512).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); return a * (1 + .18 * np.clip(grit, -2, 2) * (_s < 40)) * (_dy > .004)
def trolley(z):
    """the back of a tractor trolley heaped with sugar cane: colour and mask as seen from z metres"""
    k = FL / z / 2; cx, gy = 270 - EY[0] * k, HOR / 2 + EY[1] * k; im = np.zeros((500, 540, 3), np.float32); m = np.zeros((500, 540), np.float32); b = lambda x0, y0, x1, y1, col: (cv2.rectangle(im, (int(cx + x0 * k), int(gy - y1 * k)), (int(cx + x1 * k), int(gy - y0 * k)), col, -1), cv2.rectangle(m, (int(cx + x0 * k), int(gy - y1 * k)), (int(cx + x1 * k), int(gy - y0 * k)), 1., -1))
    b(-1.25, .62, 1.25, 1.50, (.30, .10, .05)); R = np.random.default_rng(2)
    for i in range(46): x, y, r = R.uniform(-1.3, 1.3), 1.5 + abs(R.normal(0, .42)), R.uniform(.05, .11); g = R.uniform(.16, .34); y = min(y, 2.5 - .35 * abs(x)); cv2.circle(im, (int(cx + x * k), int(gy - y * k)), max(1, int(r * k * 1.5)), (g, g * .95, g * .35), -1, cv2.LINE_AA); cv2.circle(m, (int(cx + x * k), int(gy - y * k)), max(1, int(r * k * 1.5)), 1., -1, cv2.LINE_AA)
    [b(x - .03, .66, x + .03, 1.46, (.16, .05, .03)) for x in (-1.2, -.6, 0, .6, 1.2)]; [b(x - .14, 0., x + .14, .72, (.02, .02, .02)) for x in (-.85, .85)]; b(-1.25, 1.02, 1.25, 1.07, (.16, .05, .03)); return im, cv2.GaussianBlur(m, (0, 0), .6)
def up(a): return cv2.resize(a.astype(np.float32), (540, 500), interpolation=cv2.INTER_CUBIC)
def sight(mode, z, t, dist, puff=.05):
    """the whole windscreen picture as an image; z None means nobody ahead"""
    M_ = MAP[mode]; i = float(np.interp(z if z else ZS[-1], ZS, range(len(ZS)))); a = int(i); b = min(a + 1, len(ZS) - 1); f = i - a; lerp = lambda q: up(q[a] * (1 - f) + q[b] * f); flow = cv2.remap(NOISE, ((_ang * 512 / math.pi + 40 * math.sin(t * .2)) % 512).astype(np.float32), ((_rad * 90 - t * 46) % 512).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); full = up(M_["full"]); im = albedo(dist)[..., None] * up(M_["road"])[..., None] * np.array([1., .93, .82], np.float32); tint = np.array([1., .965, .90], np.float32); L_ = im + full[..., None] * tint * (1 + puff * flow[..., None])
    if z: col, m = trolley(z); th = col * lerp(M_["thing"])[..., None] + lerp(M_["near"])[..., None] * tint * (1 + puff * flow[..., None]); L_ = L_ * (1 - m[..., None]) + th * m[..., None]
    L_ = np.maximum(L_, 1e-8).astype(np.float32); g_ = cv2.resize(L_.mean(2), (135, 125), interpolation=cv2.INTER_AREA); b_ = cv2.resize(cv2.GaussianBlur(g_, (0, 0), 7), (540, 500), interpolation=cv2.INTER_LINEAR); v = (b_ / (b_ + B0))[..., None] * np.clip(L_ / b_[..., None], .02, 4) ** DET; v = 1 - np.exp(-1.9 * v); v = np.maximum(np.clip(v, 0, 1) ** (1 / 2.2), np.array([.035, .045, .075], np.float32)); v = cv2.resize(v, (1080, 1000), interpolation=cv2.INTER_LINEAR); return skia.Image.fromarray(np.dstack([(v * 255).astype(np.uint8), np.full((1000, 1080), 255, np.uint8)]).copy(order="C"), colorType=skia.kRGBA_8888_ColorType)
def cabin(c, t, mode, kmh, glow=0.):
    """windscreen frame, dashboard, wheel, and the little lamp signs"""
    c.drawRect(skia.Rect.MakeXYWH(0, 0, 1080, 30), P(Color4f=C("#07080c"))); poly(c, [(0, 0), (70, 0), (0, 520)], "#07080c"); poly(c, [(1080, 0), (1010, 0), (1080, 520)], "#07080c"); rrect(c, 410, -20, 260, 92, 30, "#0c0e14", 1, 0); p = skia.Path(); p.moveTo(0, 800); p.cubicTo(280, 742, 800, 742, 1080, 800); p.lineTo(1080, 1000); p.lineTo(0, 1000); p.close(); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 750), (0, 1000)], [C("#1a1d27" if glow < .3 else "#3a3d46").toColor(), C("#05060a").toColor()]))); x, y = 760, 1120; rrect(c, x - 190, 796, 380, 116, 50, "#0a0c12", 1, 0)
    hi = mode == "high"; col = "#3a8bff" if hi else "#3ae08a"; lx = x - 110; c.drawArc(skia.Rect.MakeXYWH(lx - 26, 838, 44, 44), -90, 180, True, P(AntiAlias=True, Color4f=C(col))); [c.drawLine(lx - 12, 846 + i * 9, lx - 46, 846 + i * 9 + (0 if hi else 9), P(AntiAlias=True, Color4f=C(col), StrokeWidth=5, StrokeCap=P.kRound_Cap)) for i in range(4)]; txt(c, f"{int(kmh)}", x + 40, 852, 66, "#ffffff"); txt(c, "km/h", x + 130, 862, 28, "#9aa6bc", f=5)
    for w_, q in ((44, "#15171f"), (26, "#262a36")): c.drawArc(skia.Rect.MakeXYWH(x - 240, y - 200, 480, 480), 180, 180, False, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=w_, Color4f=C(q)))
def drive(c, t, mode, z, dist, kmh, shake=0.): im = sight(mode, z, t, dist); dx, dy = shake * math.sin(t * 60), shake * math.cos(t * 51) + 2.2 * math.sin(t * 7.3); c.drawImageRect(im, skia.Rect.MakeXYWH(dx - 8, dy - 8, 1096, 1016), SAMP); cabin(c, t, mode, kmh, 1. if mode == "high" else .1)
# ---- from the side ----
PXM, ROAD = 54., 800
def side(c, t, mode, on, back=0.):
    c.drawRect(skia.Rect.MakeWH(1080, 1000), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 800)], [C("#0a0f1e").toColor(), C("#1e2638").toColor()]))); rect(c, 0, ROAD, 1080, 200, "#15171d"); [rect(c, (i * 190 - 40) % 1180 - 60, ROAD + 92, 110, 12, "#c8ccd4", .55) for i in range(7)]
    if on > 0:
        a = SIDE[mode]; gy, gx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32); u_ = (gx * .9 + t * 9) % 1020; n = cv2.remap(NOISE, np.where(u_ > 510, 1020 - u_, u_), gy, cv2.INTER_LINEAR); v = np.clip(a * (1 + .22 * n) * on, 0, 1); im = np.zeros((*a.shape, 4), np.uint8); im[..., 0], im[..., 1], im[..., 2], im[..., 3] = 255, 238, 196, (v * 255).astype(np.uint8); c.drawImageRect(skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType), skia.Rect.MakeXYWH(0, 0, 1080, 1000), SAMP)
    R = random.Random(7); a = SIDE[mode]
    for i in range(520): x = (R.uniform(0, 1160) - t * R.uniform(4, 16)) % 1160 - 40; y = R.uniform(40, ROAD - 6) + 6 * math.sin(t * .8 + i); k = float(a[int(clamp(y / 1000 * a.shape[0], 0, a.shape[0] - 1)), int(clamp(x / 1080 * a.shape[1], 0, a.shape[1] - 1))]) * on; c.drawCircle(x, y, R.uniform(1.6, 4.2) * (1 + .5 * min(1, k)), P(AntiAlias=True, Color4f=C("#ffffff" if k > .25 else "#a8bcd8", .22 + .75 * min(1, k * 1.6))))
    if back > 0:
        for i in range(34): q = random.Random(i); x0, y0 = q.uniform(430, 900), q.uniform(470, 690); u = (t * q.uniform(.7, 1.1) + q.random()) % 1; ex, ey = 216, 640; u1 = clamp(u * 1.15); x, y = mix(x0, ex, u1), mix(y0, ey, u1); d = math.hypot(ex - x0, ey - y0); ux, uy = (ex - x0) / d, (ey - y0) / d; c.drawLine(x, y, x - ux * 46, y - uy * 46, P(AntiAlias=True, Color4f=C("#ff5a3c", back * (1 - u * .3)), StrokeWidth=7, StrokeCap=P.kRound_Cap)); (poly(c, [(x + ux * 16, y + uy * 16), (x - uy * 11, y + ux * 11), (x + uy * 11, y - ux * 11)], "#ff5a3c", back))
    if mode == "low" and on > 0:                                              # the pool of light on the road
        c.drawRect(skia.Rect.MakeXYWH(340, ROAD, 740, 200), P(Shader=skia.GradientShader.MakeLinear([(340, 0), (1080, 0)], [C("#ffeec4", 0.).toColor(), C("#ffeec4", .62 * on).toColor(), C("#ffeec4", .42 * on).toColor(), C("#ffeec4", .10).toColor()], [0., .25, .65, 1.]))); [rect(c, (i * 190 - 40) % 1180 - 60, ROAD + 92, 110, 12, "#ffffff", .9 * on) for i in range(7) if (i * 190 - 40) % 1180 - 60 > 360]
    car(c, 24, ROAD)
def drops(c, t, u):
    """very close: fog is nothing but tiny drops of water hanging in the air; u = the headlight reaches them"""
    c.drawRect(skia.Rect.MakeWH(1080, 1000), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (1080, 1000)], [C("#0c1424").toColor(), C("#27344e").toColor(), C("#121a2c").toColor()])))
    if u > 0: c.drawRect(skia.Rect.MakeWH(1080, 1000), P(BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeRadial((-60, 560), 1300, [C("#ffe9b8", .55 * u).toColor(), C("#ffe9b8", .12 * u).toColor(), 0])))
    for i in range(150):
        R = random.Random(i); k = R.random() ** 2.6; q = mix(7, 74, k); x = (R.uniform(0, 1300) - t * mix(10, 62, k)) % 1300 - 110; y = R.uniform(-20, 1020) + mix(3, 16, k) * math.sin(t * R.uniform(.5, 1.1) + i); b_ = .30 + .6 * k; lit = u * clamp(1.2 - x / 1300)
        c.drawCircle(x, y, q, P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x + q * .25, y + q * .35), q * 1.25, [C("#dcecff", b_ * .62).toColor(), C("#6d8fbe", b_ * .34).toColor(), C("#e8f4ff", b_ * .75).toColor()], [0., .72, 1.]))); c.drawCircle(x - q * .34, y - q * .36, q * .20, P(AntiAlias=True, Color4f=C("#ffffff", b_)))
        if lit > .02: c.drawCircle(x - q * .30, y, q * .62, P(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeRadial((x - q * .45, y), q * .8, [C("#fff2cc", .9 * lit).toColor(), 0])))
def car(c, x, y):
    """a small hatchback from the side, looking right, with its driver"""
    p = skia.Path(); p.moveTo(x, y - 46); p.lineTo(x + 4, y - 106); p.cubicTo(x + 16, y - 130, x + 40, y - 186, x + 66, y - 196); p.lineTo(x + 176, y - 196); p.cubicTo(x + 206, y - 192, x + 236, y - 142, x + 256, y - 128); p.cubicTo(x + 300, y - 118, x + 328, y - 104, x + 332, y - 70); p.lineTo(x + 332, y - 40); p.lineTo(x, y - 40); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C("#c8402c"))); poly(c, [(x + 52, y - 128), (x + 74, y - 180), (x + 122, y - 180), (x + 122, y - 128)], "#223048"); poly(c, [(x + 132, y - 128), (x + 132, y - 180), (x + 174, y - 180), (x + 232, y - 128)], "#2c3e5c"); c.drawCircle(x + 180, y - 152, 17, P(AntiAlias=True, Color4f=C("#e0a878"))); c.drawCircle(x + 174, y - 160, 16, P(AntiAlias=True, Color4f=C("#241a18"))); rrect(c, x + 150, y - 138, 44, 16, 8, "#3a6ab0", 1, 0); rrect(c, x + 308, y - 100, 26, 20, 8, "#fff6d8", 1, 0); rect(c, x, y - 62, 332, 6, "#8e2818")
    for q in (x + 70, x + 262): c.drawCircle(q, y - 32, 34, P(AntiAlias=True, Color4f=C("#0c0d12"))); c.drawCircle(q, y - 32, 18, P(AntiAlias=True, Color4f=C("#8a93a2")))
def frame_(c): c.drawPaint(P(Color4f=C(NIGHT))); rect(c, 0, PY - 6, W, PH + 12, "#1c2644")
SMALL = "roshni ka asli hisaab: computer simulation"
T2, T3, T4, T5, T6 = (CUT(i) for i in (2, 3, 4, 5, 6)); LN = A(3, "लाइन"); NEE = A(4, "वही"); L2 = A(4, "लाइन"); TR = A(5, "आगे"); LATE = A(5, "देर"); SPD = A(5, "रफ़्तार"); CMP = T6 - .01
def seen(c, t, mode, t0, t1=1e9, u=1.): bar(c, t, f"Line dikhti hai: {int(round(RNG[mode] * u))} m tak", RNG[mode] * u / 20, t0, t1, cols=("#ff3a2a", "#ffb02a", "#3ae08a"))
def hook(c, t): frame_(c); view(c, lambda c: drive(c, t, "high", None, t * 12, 52), (540, 440, 1.12 - .05 * min(1, t / 3))); title(c, t, "KOHRE MEIN", "HIGH BEAM?"); caps(c, t); note(c, SMALL)
def why(c, t):
    b, hb, bk, ey = A(2, "करोड़ों"), A(2, "हाई"), A(2, "लौटकर"), A(2, "आँखों"); on = out(t, hb - .05, .4); frame_(c); hit = A(2, "इन्हीं") - .12; near = A(2, "हवा") - .1 < t < hb - .1 or hit < t < A(2, "और") - .08; view(c, lambda c: drops(c, t, out(t, hit + .05, .35) if t > hit else 0.) if near else side(c, t, "high", on, clamp((t - bk + .1) * 3)), (540, 500, 1. + .06 * (t - T2)) if near else cams(t, [(0, 560, 560, 1.), (hb - .25, 540, 560, 1.05), (bk - .1, 470, 600, 1.35), (ey - .1, 250, 640, 2.4)])); head(c, t, 1, "High beam", hb - .05); txt(c, "kohra = paani ki boondein", 540, 205, 66, "#ffffff", clamp((t - T2 - .3) * 4) * clamp((hb - .1 - t) * 6)); caps(c, t); note(c, SMALL)
def mark(c, x, y, s, no=True):
    """a cross or a tick on the picture, at a place in the 1080x1000 view"""
    if s > .02: (cross(c, x, y, 62 * s, 1.) if no else tick(c, x, y, 62 * s, 1.))
def wall(c, t): frame_(c); view(c, lambda c: drive(c, t, "high", None, T3 * 12 + 11 * (t - T3), 48), (540, 440, 1.06 + .10 * inout(t, LN - .3, 1.2))); head(c, t, 1, "High beam", 0); seen(c, t, "high", T3 + .1); caps(c, t); note(c, SMALL)
def low(c, t):
    frame_(c); lo = A(4, "लो"); on = out(t, lo + .02, .35)
    if t < NEE - .12: view(c, lambda c: side(c, t, "low" if t > lo else "high", on if t > lo else 1.), cams(t, [(0, 470, 600, 1.35), (A(4, "नीचे") - .2, 560, 640, 1.25)]))
    else: view(c, lambda c: drive(c, t, "low", None, 40 + 10 * (t - NEE), 38), cams(t, [(0, 540, 440, 1.06), (L2 - .2, 660, 560, 1.28)])); seen(c, t, "low", NEE + .1)
    head(c, t, 1, "High beam", 0, lo); head(c, t, 2, "Low beam", lo, col="#22b07a"); caps(c, t); note(c, SMALL)
HIT = LATE + .25
def late(c, t):
    """the truth: a trolley without lights turns up late in any beam, so the speed has to be right"""
    frame_(c)
    if t < SPD - .1:
        u = min(t, HIT); z = max(7.2, 7.2 + 16.7 * (HIT - u)); z = z if z < 52 else None; sh = 9 * math.exp(-max(0, t - HIT) * 3) * (t > HIT); view(c, lambda c: drive(c, t, "low", z, 200 + 16.7 * (u - T5), 60, sh), (540, 440, 1.06 + .22 * inout(t, HIT - .1, .5))); head(c, t, 0, "60 km/h", T5 + .02, HIT, col="#ffffff"); k = out(t, HIT, .25)
        if k > 0: c.drawRect(skia.Rect.MakeXYWH(0, PY, W, PH), P(Color4f=C("#c8102a", .34 * k))); head(c, t, 0, "60 par rukne ko 53 m chahiye!", HIT, col="#ff6a5a", z=68)
    else:
        v0, tb = 7.0, 1.1; w = t - SPD + .1; go = v0 * w if w < tb else v0 * tb + v0 * (w - tb) - 2.45 * (w - tb) ** 2 if w < tb + v0 / 4.9 else v0 * tb + v0 * v0 / 9.8; end = v0 * tb + v0 * v0 / 9.8; v = v0 if w < tb else max(0., v0 - 4.9 * (w - tb)); view(c, lambda c: drive(c, t, "low", 8.6 + end - go, 400 + go, v * 3.6), (540, 440, 1.06)); head(c, t, 2, "25 km/h", SPD - .1, A(5, "जितना") - .1, col="#22b07a"); head(c, t, 0, "Jitna DIKHE, utne mein RUKO", A(5, "जितना") - .1, col="#ffffff", z=72); mark(c, 540, PY + 250, spring(t, A(5, "रुक"), 1.9, .5) * 1.3, False)
    caps(c, t); note(c, "60 km/h par: 1.5 second sochne ke + brake, geeli sadak" if HIT < t < SPD - .1 else SMALL)
def compare(c, t):
    frame_(c); u = out(t, CMP, .35); h = 492
    for i, (m, z, lab, col) in enumerate((("high", None, "high beam", "#ff5a3c"), ("low", None, "low beam", "#22b07a"))):
        y = PY + i * (h + 16); c.save(); c.translate((1 - u) * (-1080 if i == 0 else 1080), 0); view(c, lambda c: c.drawImageRect(sight(m, z, t, 9 * t), skia.Rect.MakeXYWH(0, 0, 1080, 1000), SAMP), (540, 440, 1.25), y, h); b_, w = blob(lab, 8, 50); rrect(c, 30, y + 22, w + 116, 80, 40, "#0b1020", .88, 0); c.drawCircle(70, y + 62, 27, P(AntiAlias=True, Color4f=C(col))); txt(c, str(i + 1), 70, y + 62, 40, "#ffffff"); c.drawTextBlob(b_, 112, y + 79, P(AntiAlias=True, Color4f=C("#ffffff"))); c.restore()
    txt(c, "WAHI KOHRA,", 540, 132, 84, "#ffffff", u); txt(c, "WAHI SADAK", 540, 240, 104, "#ffd23a", u); caps(c, t, until=T6 - 1.); note(c, SMALL)
def keep(c, t): frame_(c); view(c, lambda c: c.drawImageRect(sight("lamp", None, t, 9 * t), skia.Rect.MakeXYWH(0, 0, 1080, 1000), SAMP), (540, 440, 1.05)); c.drawPaint(P(Color4f=C("#0b1020", .70 * out(t, T6, .3)))); k, v = A(6, "कोहरे"), A(6, "और"); yaad(c, t, [("kohra ho toh", "LOW BEAM + fog lamp", k, "#1f8a4a"), ("raftaar", "jitna dikhe, utne mein RUKO", k + .8, "#a8481a"), ("hazard light?", "sirf KHADI gaadi mein", k + 1.5, "#c8281c")], T6 + .02, y=860); s = spring(t, v, 2., .5); plate(c, 540, 1560, "ye video", "us DOST ko BHEJO", s * (1 + .018 * math.sin((t - v) * 5)), "#ffd23a", "#2a1408", 88, -1.5)
SC = [(0, "cut", hook), (T2, "cut", why), (T3, "cut", wall), (T4, "cut", low), (T5, "cut", late), (T6, "cut", keep)]
if __name__ == "__main__": run(SC)
