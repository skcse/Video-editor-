"""Geyser bomb kaise ban jaata hai?  Three guards keep a geyser safe; the third one is the drip that people stop. A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib, os
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow"))
from ways import *
import cv2
from scipy.interpolate import BSpline
T2, T3, T4, T5, T6, T7 = (CUT(i) for i in (2, 3, 4, 5, 6, 7)); OBJ = pathlib.Path(os.environ.get("OBJECTS", HERE / "objects")); RED_, GRN, BLU = "#ff4a34", "#3ae08a", "#3a8bff"
BOMB = A(1, "बम") + .12; BACK = A(1, "बस") - .12; GUARD = A(1, "तीन"); FAIL = A(1, "फ़ेल")
OFF1, SEC, STUCK, CUTS = A(2, "बंद"), A(2, "दूसरा"), A(2, "अटक"), A(2, "काट"); SWELL, CUPS = A(3, "फैलता"), A(3, "पूरा"); THIRD, DRIP = A(4, "तीसरा"), A(4, "बूँद"); PLUG = A(5, "बंद") - .28; BURST = A(6, "फटा") + .10; STEAM = A(6, "हज़ारों"); LEVER, LAST, SWOFF = A(7, "लीवर"), A(7, "और"), A(7, "बंद")
def rect(c, x, y, w, h, col, a=1.): c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(AntiAlias=True, Color4f=C(col, a)))
def disc(c, x, y, q, col, a=1.): c.drawCircle(x, y, q, P(AntiAlias=True, Color4f=C(col, a)))
def poly(c, pts, col, a=1.): p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def glowat(c, x, y, r, col, a): c.drawCircle(x, y, r, P(BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeRadial((x, y), r, [C(col, a).toColor(), C(col, a * .35).toColor(), 0], [0, .35, 1])))
@functools.lru_cache(40)
def pic(name): f = OBJ / f"{name}.png"; return skia.Image.open(str(f)) if f.exists() else None
ALLV = skia.Rect.MakeXYWH(0, -40, 1080, 1080)
def img(c, name, a=1., r=ALLV):
    im = pic(name)
    if im and a > .01: c.drawImageRect(im, r, SAMP, P(Alphaf=min(1, a)))
def F(x, z): return 540 + 200 * x, 1000 - 200 * z
KB = 1080 / 2.2
def B(x, z): return 540 + KB * x, 500 - KB * (z - 2.45)
def shot(cam, at, span):
    """where a point of the 3D close-up lands in the picture"""
    cam, at = np.array(cam, float), np.array(at, float); d = cam - at; d /= np.linalg.norm(d); pos = at + d * span * 2.5; rt = np.cross((0, 0, 1), d); rt /= np.linalg.norm(rt); up = np.cross(d, rt)
    def f(*p): v = np.array(p, float) - pos; z = -v @ d; k = 2.5 * 1080 / z; return 540 + k * (v @ rt), 500 - k * (v @ up)
    return f
VP = shot((-.5, -9, .55), (-.25, 0, .02), 2.6); NOZ = VP(-.36, 0, -.30); PIV = VP(-.734, 0, .382)
HEAT = Sim("heat", [(0, "#2f93e0"), (.30, "#57c6dc"), (.52, "#ffe06a"), (.74, "#ff962e"), (1, "#ff2f18")], 1.); SD = np.load(HERE / "sim/steam.npy", mmap_mode="r")
def heatf(t): return float(np.interp(t, [0, T2, OFF1, STUCK, CUTS, T3, T4, T6, BURST, 99], [40, 40, 150, 175, 290, 300, 480, 640, HEAT.n - 2, HEAT.n - 1]))
def temp(t): return float(np.interp(t, [0, T2, OFF1, STUCK, CUTS, T3 - .01, T3, Z(3), T4, T6, BURST - .1], [20, 20, 60, 60, 90, 89, 60, 92, 92, 99, 150]))
def hot(t):
    if t < T2: return .9
    if t < SEC - .05: return clamp(1 - (t - OFF1) * 4)
    if t < T3: return clamp((t - STUCK + .1) * 5) * clamp(1 - (t - CUTS - .05) * 4)
    return 1.
DROPS = [DRIP - .05 + i * .46 for i in range(40)]
def pres(t):
    if t < T4: return .30 * inout(t, SWELL - .1, max(.5, T4 - SWELL))
    if t < DRIP: return .30 + .48 * inout(t, T4, max(.4, THIRD - T4 - .1))
    low = .78 - .46 * sum(out(t, d + .1, .3) for d in DROPS[:3]) / 3
    if t < PLUG + .35: return low + .035 * math.sin(t * 7)
    if t < T6: return mix(.32, .74, inout(t, PLUG + .35, max(.5, T6 - PLUG - .35)))
    return .74 + .26 * clamp((t - T6) / (BURST - T6))
def frame_(c): c.drawPaint(P(Color4f=C(NIGHT))); rect(c, 0, PY - 6, W, PH + 12, "#1c2644")
def sheen(c, t):
    for k in range(2): x = (t * 210 + k * 1100) % 2200 - 600; c.drawRect(skia.Rect.MakeXYWH(0, 0, 1080, 1000), P(BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeLinear([(x, 0), (x + 380, 150)], [0, C("#dff6ff", .05).toColor(), 0])))
def tank(near): x, y = (B if near else F)(0, 3.30); k = KB if near else 200; return skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - .66 * k, y - .82 * k, 1.32 * k, 1.64 * k), .31 * k, .31 * k)
def water(c, t, near=False, a=.60, glow=0.):
    """the warm water, as worked out, seen through the cut; bubbles rise from the copper"""
    q = tank(near); r = q.rect(); k = KB if near else 200; c.save(); c.clipRRect(q, skia.ClipOp.kIntersect, True); c.saveLayerAlpha(r, int(255 * a)); HEAT.r = r; HEAT.draw(c, heatf(t)); c.restore(); gx, gy = (B if near else F)(-.02, 2.76); glowat(c, gx, gy, .62 * k, "#ff5a1e", .50 * glow) if glow > .01 else None
    for i in range(30):
        R = random.Random(i + 3); v = (t * R.uniform(.30, .62) + R.random()) % 1; x = r.centerX() + (R.uniform(-.24, .24) + .05 * v * math.sin(t * 3 + i)) * k; y = r.bottom() - (.18 + v * 1.42) * k; disc(c, x, y, R.uniform(.007, .018) * k * (1 + v), "#ffffff", .50 * min(1, glow + .25) * math.sin(math.pi * v) ** .5)
    c.drawRect(r, P(Shader=skia.GradientShader.MakeLinear([(r.left(), 0), (r.right(), 0)], [C("#ffffff", .26).toColor(), 0, 0, C("#04121e", .30).toColor()], [0, .13, .72, 1]))); c.restore()
def push(c, t, p, near=False):
    """the water presses on the wall from inside"""
    q = tank(near).rect(); cx, cy = q.centerX(), q.centerY(); k = q.width() / 264; col = "#ffffff" if p < .6 else "#ffd23a" if p < .85 else "#ff3a2a"; n = 10
    for i in range(n): a = 2 * math.pi * (i + .5) / n; ux, uy = math.cos(a), math.sin(a); s = 1 / max(abs(ux) / (132 * k), abs(uy) / (164 * k)); s = min(s, 158 * k); w = 5 * math.sin(t * 9 + i) * k; e = s - 12 * k + w; b = e - (22 + 34 * p) * k; x0, y0, x1, y1 = cx + ux * b, cy + uy * b, cx + ux * (e - 14 * k), cy + uy * (e - 14 * k); al = clamp(p * 2.2); c.drawLine(x0, y0, x1, y1, P(AntiAlias=True, Color4f=C(col, al), StrokeWidth=(7 + 5 * p) * k, StrokeCap=P.kRound_Cap)); h = (13 + 7 * p) * k; poly(c, [(cx + ux * e, cy + uy * e), (x1 - uy * h, y1 + ux * h), (x1 + uy * h, y1 - ux * h)], col, al)
def drop(c, x, y, s, a=1.): p = skia.Path(); p.moveTo(x, y - 1.7 * s); p.cubicTo(x + .3 * s, y - .8 * s, x + s, y - .4 * s, x + s, y + .15 * s); p.cubicTo(x + s, y + 1.25 * s, x - s, y + 1.25 * s, x - s, y + .15 * s); p.cubicTo(x - s, y - .4 * s, x - .3 * s, y - .8 * s, x, y - 1.7 * s); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x - s, y - s), (x + s, y + s)], [C("#dff4ff", a).toColor(), C("#6cc0f0", a).toColor(), C("#2a86d0", a).toColor()]))); disc(c, x - .35 * s, y + .05 * s, .22 * s, "#ffffff", .9 * a)
def dripping(c, t, x, y0, y1, s, t0=-1e9, t1=1e9, every=.46, g=2600):
    """drops grow on the nozzle, let go, and fall"""
    for i in range(int((t - 3) / every) - 1, int(t / every) + 2):
        b = (DRIP - .05) % every + i * every; u = t - b
        if not (t0 - .01 <= b <= t1) or u < -.26 or u > 1.2: continue
        if u < 0: drop(c, x, y0 + s * .6, s * clamp((u + .26) / .26)); continue
        y = y0 + s * .6 + g * u * u / 2
        if y < y1: drop(c, x, y, s)
        elif y1 < 1000: v = u - math.sqrt(2 * (y1 - y0) / g); [c.drawOval(skia.Rect.MakeXYWH(x - q, y1 - q * .22, 2 * q, q * .44), P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=3, Color4f=C("#ffffff", .8 * (1 - v / .4)))) for q in (70 * v / .4, 40 * v / .4)] if 0 <= v < .4 else None
def house(c, t, kind="closed", shake=0., drops=True, led=1.):
    """the bathroom with the geyser, shut or cut open"""
    dx, dy = shake * math.sin(t * 61), shake * .7 * math.sin(t * 53 + 1)
    if kind == "closed":
        img(c, "closed" if shake < .3 else "room")
        if shake >= .3: c.save(); c.translate(540, 380); c.rotate(.25 * shake * math.sin(t * 47) * .35); c.translate(-540 + dx, -380 + dy); img(c, "gey"); c.restore()
    else: h = hot(t); c.save(); c.translate(dx, dy); img(c, "cut"); img(c, "hot", h); water(c, t, False, .60, h); c.restore()
    x, y = F(2.13, 2.33); glowat(c, x, y, 46, "#ff3018", .8 * led * (.85 + .15 * math.sin(t * 6))); (rrect(c, x - 11, y - 11, 22, 22, 11, "#5a120c", 1 - led, 0) if led < .5 else None); dripping(c, t, 396, 776, 916, 9) if drops else None; sheen(c, t)
@functools.lru_cache(6)
def steampic(i):
    g = SD[min(i, len(SD) - 1)].astype(np.float32) / 204; b = cv2.GaussianBlur(g, (0, 0), 7); up = np.roll(b, 11, 0) * .6 + np.roll(b, 9, 1) * .4; l = np.clip(.80 + .55 * (b - up) + .22 * np.clip(1 - b, 0, 1), .58, 1); im = np.empty((*g.shape, 4), np.uint8); im[..., 0] = l * 247; im[..., 1] = l * 250; im[..., 2] = np.clip(l * 1.02, 0, 1) * 254; im[..., 3] = np.clip(g * 1.9 - .03, 0, 1) ** .8 * 250; return skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
def boom(c, u, slow=1.):
    """the bottom gives way: steam below, and the tank flies off like a rocket. u = seconds since"""
    k = 20 * math.exp(-u * 3.2); c.save(); c.translate(k * math.sin(u * 91), k * math.sin(u * 77 + 1)); img(c, "room"); y = -(1250 * u + 1500 * u * u)
    if y > -1100: c.save(); c.translate(540 + 90 * u, 380 + y); c.rotate(16 * u); c.translate(-540, -380); img(c, "gey"); c.restore()
    f = clamp(40 * (1 - math.exp(-u / .5)) + 5 * u, 0, len(SD) - 2); i = int(f); r = skia.Rect.MakeXYWH(0, 0, 1080, 1000); c.drawImageRect(steampic(i), r, SAMP); c.drawImageRect(steampic(i + 1), r, SAMP, P(Alphaf=f - i))
    for j in range(90):
        R = random.Random(j + 9); a = R.uniform(-3.5, .4); v = R.uniform(420, 1500); x = 540 + math.cos(a) * v * u; yy = 620 + math.sin(a) * v * u + 1100 * u * u; s = R.uniform(7, 30)
        if yy > 1060 or not -60 < x < 1140: continue
        if j % 3: drop(c, x, yy, s * .45, .9)
        else: c.save(); c.translate(x, yy); c.rotate(R.uniform(0, 360) + u * R.uniform(-900, 900)); rect(c, -s, -s * .6, 2 * s, 1.2 * s, ("#1f737b", "#f1f3f6", "#b9c2ce", "#e9cf94")[j % 4]); c.restore()
    c.restore(); rect(c, 0, 0, 1080, 1000, "#fffbe8", math.exp(-u / .07))
def pin(c, t, n, x, y, px, py, t0, bad=1e9, t1=1e9):
    """a numbered guard, tied to its place; it turns red when it fails"""
    s = spring(t, t0 - .04, 2.1, .5) * clamp((t1 - t) / .12)
    if s < .02: return
    b = t > bad; col = RED_ if b else GRN; c.drawLine(x, y, mix(px, x, s), mix(py, y, s), P(AntiAlias=True, Color4f=C("#ffffff", min(1, s)), StrokeWidth=6)); disc(c, px, py, 12 * min(1, s), "#ffffff"); w = 7 * math.sin(t * 50) * math.exp(-max(0, t - bad) * 6) * b; c.save(); c.translate(x + w, y); k = s * (1 + .2 * math.exp(-max(0, t - bad) * 7) * b); c.scale(k, k); disc(c, 0, 0, 58, "#0b1020"); disc(c, 0, 0, 50, col); txt(c, str(n), 0, 0, 70, "#ffffff"); q = spring(t, bad, 2.1, .5) if b else 0; (disc(c, 46, -46, 36 * q, "#ffffff"), [c.drawLine(46 - 17 * q, -46 - 17 * q * m, 46 + 17 * q, -46 + 17 * q * m, P(AntiAlias=True, Color4f=C("#d8281c"), StrokeWidth=11, StrokeCap=P.kRound_Cap)) for m in (-1, 1)]) if q > .02 else None; c.restore()
def degree(c, t, v, y=PY + 92, x=900):
    col = "#57c6dc" if v < 45 else "#ffd23a" if v < 80 else "#ff962e" if v < 99.5 else "#ff3a2a"; k = 1 + .03 * math.sin(t * 20) * (v > 99); c.save(); c.translate(x, y); c.scale(k, k); rrect(c, -148, -62, 296, 124, 40, "#0b1020", .92, 0); rrect(c, -124, -44, 26, 74, 13, "#2a3350", 1, 0); rrect(c, -124, mix(30, -44, clamp(v / 150)) - 8, 26, mix(0, 74, clamp(v / 150)) + 8, 13, col, 1, 0); disc(c, -111, 32, 20, col); txt(c, f"{int(round(v))}°C", 26, 2, 72, col); c.restore()
def red(c, a): c.drawRect(skia.Rect.MakeXYWH(0, PY, W, PH), P(Color4f=C("#c8102a", clamp(a))))
def pbar(c, t, t0=0., t1=1e9): bar(c, t, "PRESSURE", pres(t), t0, t1)
def hook(c, t):
    frame_(c); z = cams(t, [(0, 540, 430, 1.22), (GUARD - .15, 540, 500, 1.12)])
    if t < BOMB: k = (t / BOMB) ** 1.5; view(c, lambda c: house(c, t, "closed", 1.2 + 9 * k), z); red(c, .26 * k)
    elif t < BACK: view(c, lambda c: boom(c, t - BOMB), (540, 500, 1.06))
    elif t < BACK + .42: u = (1 - (t - BACK) / .42) * min(1.1, BACK - BOMB); view(c, lambda c: boom(c, max(.001, u)), (540, 500, 1.06)); [rect(c, 0, PY + (i * 137 + t * 2600) % PH, W, 7 + i % 3 * 5, "#ffffff", .30) for i in range(7)]; [poly(c, [(540 + s + 52, PY + 440), (540 + s + 52, PY + 560), (540 + s - 52, PY + 500)], "#ffffff", .95) for s in (-60, 50)]
    else:
        w = inout(t, GUARD - .28, .5)
        def both(c):
            if w < 1: house(c, t, "closed", 0.)
            if w > 0: c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, 1080, 1000 * w)); house(c, t, "cut"); c.restore(); rect(c, 0, 1000 * w - 4, 1080, 8, "#ffffff", 1 - w ** 8)
        def more(c): both(c); pin(c, t, 1, 230, 560, *F(-.33, 2.17), GUARD + .12, FAIL); pin(c, t, 2, 790, 620, *F(.33, 2.17), GUARD + .30, FAIL + .14); pin(c, t, 3, 230, 745, *F(-.60, 1.37), GUARD + .48, FAIL + .28)
        view(c, more, z); red(c, .22 * math.exp(-max(0, t - FAIL - .28) * 2.5) * (t > FAIL))
    title(c, t, "GEYSER BOMB", "KAISE BANTA HAI?"); caps(c, t); note(c, "samjhane ke liye: andar ka hissa kaat kar dikhaya hai")
WIRE = (((-.86, 1.97), (-.74, 1.96), (-.66, 2.02), (-.60, 2.12), (-.54, 2.14)), ((-.12, 2.14), (-.04, 2.10), (.04, 2.10), (.14, 2.14)), ((.51, 2.20), (.58, 2.26), (.50, 2.36), (.36, 2.385), (.23, 2.40)))
def run_(pts, n=40): m = len(pts); k = np.r_[[0] * 4, np.arange(1, m - 3), [m - 3] * 4].astype(float); return BSpline(k, np.array(pts, float), 3)(np.linspace(0, m - 3, n))
PATH = [run_(p) for p in WIRE]
def current(c, t, a, upto=3):
    """light running along the wires: electricity"""
    if a < .02: return
    for j, p in enumerate(PATH[:upto]):
        n = max(3, int(np.hypot(*np.diff(p, axis=0).T).sum() / .075))
        for i in range(n): v = (i / n + t * 1.5 / max(1, n / 5)) % 1; q = v * (len(p) - 1); k = int(q); x, z = p[k] + (p[min(k + 1, len(p) - 1)] - p[k]) * (q - k); X, Y = B(x, z); glowat(c, X, Y, 30, "#ffd23a", .8 * a); disc(c, X, Y, 7.5, "#fff6c8", a)
def ringat(c, t, x, y, w, h, t0, t1, col): u = out(t, t0, .3) * clamp((t1 - t) / .14); c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 - 20 * (1 - u), y - h / 2 - 20 * (1 - u), w + 40 * (1 - u), h + 40 * (1 - u)), 34, 34, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=9 + 2 * math.sin(t * 6), Color4f=C(col, u))) if u > .01 else None
def sign(c, x, y, s, u, col, z=58):
    if u > .02: w = blob(s, 8, z)[1]; c.save(); c.translate(x, y); c.scale(u, u); rrect(c, -w / 2 - 30, -46, w + 60, 92, 30, col, 1, .3); txt(c, s, 0, 2, z, "#ffffff"); c.restore()
def inside(c, t):
    """the plate under the tank: current goes through the thermostat, then the cut-out, then the heater"""
    frame_(c); h = hot(t); pop_ = out(t, CUTS - .03, .12); x1, y1 = B(-.33, 2.17); x2, y2 = B(.33, 2.17); flow_ = clamp(h * 1.3); stuck = t > STUCK - .1
    def d(c):
        img(c, "base"); img(c, "basehot", h * (1 - pop_)); img(c, "basepop", pop_); water(c, t, True, .55, h); current(c, t, flow_); col1 = (RED_ if stuck else GRN); ringat(c, t, x1, y1, 246, 180, T2 + .05, SEC - .1, GRN); ringat(c, t, x1, y1, 246, 180, STUCK - .05, 1e9, RED_); ringat(c, t, x2, y2, 220, 180, SEC - .05, 1e9, GRN); cross(c, x1, y1, 84, spring(t, STUCK, 2.1, .5), RED_)
        sign(c, x1 + 20, y1 + 150, "BIJLI BAND", spring(t, OFF1 - .08, 2., .5) * clamp((SEC - t) / .12), "#1f8a4a"); sign(c, x1 + 10, y1 + 150, "ATAK GAYA", spring(t, STUCK, 2., .5) * clamp((CUTS - .05 - t) / .12), "#c8281c"); sign(c, x2 - 6, y2 + 150, "KAAT DIYA", spring(t, CUTS, 2., .5), "#1f8a4a"); sheen(c, t)
    view(c, d, cams(t, [(0, 540, 560, 1.0), (T2 + .15, 440, 640, 1.20), (SEC - .2, 640, 640, 1.20), (STUCK - .2, 540, 620, 1.06)])); head(c, t, 1, "THERMOSTAT", T2 + .03, SEC - .1, col=BLU); head(c, t, 2, "CUT-OUT", SEC - .05, col=BLU); degree(c, t, temp(t)); caps(c, t); note(c, "thermostat: paani garam hote hi bijli band" if t < SEC else "cut-out: laal button, hadd se zyada garmi par bijli kaat de")
def swell(c, t):
    """both have failed; the warm water needs room for one more cup"""
    frame_(c); p = pres(t)
    def d(c): house(c, t, "cut", 1.5 * p, drops=False); push(c, t, p * 1.4) if p > .02 else None; pin(c, t, 1, 270, 640, *F(-.33, 2.17), T3 - .5, T3 - .4, SWELL - .1); pin(c, t, 2, 790, 640, *F(.33, 2.17), T3 - .5, T3 - .25, SWELL - .1)
    view(c, d, cams(t, [(0, 540, 430, 1.35), (SWELL - .2, 540, 360, 1.95), (CUPS - .35, 700, 400, 1.55)])); s = spring(t, CUPS - .05, 1.9, .5)
    if s > .02: c.save(); c.translate(820, PY + 560 + 6 * math.sin(t * 2.4)); c.scale(s, s); c.drawCircle(0, 0, 232, P(AntiAlias=True, Color4f=C("#0b1020", .88))); img(c, "cup", 1., skia.Rect.MakeXYWH(-175, -200, 350, 350)); [c.drawPath(wisp(t, i), P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=9, StrokeCap=P.kRound_Cap, Color4f=C("#ffffff", .5))) for i in range(3)]; txt(c, "+1 CUP", 0, 168, 78, "#ffd23a"); c.restore()
    head(c, t, 0, "DONO FAIL", T3 + .03, SWELL - .15, col=RED_); head(c, t, 0, "garam paani PHAILTA hai", SWELL - .1, CUPS - .1); head(c, t, 0, "15 LITRE + 1 CUP", CUPS - .05); degree(c, t, temp(t), x=180); pbar(c, t, SWELL - .05); caps(c, t); note(c, "60 degree tak hi itna (karib 240 ml), aage aur zyada" if t > SWELL else "ab bijli koi nahi rok raha")
def wisp(t, i):
    p = skia.Path(); x = -46 + i * 40
    for k in range(13): v = k / 12; q = (x + 11 * math.sin(v * 7 - t * 4 + i * 2) * (.3 + v), -128 - 74 * v); p.moveTo(*q) if k == 0 else p.lineTo(*q)
    return p
def brass(c, t, lift=0., cap=0.):
    """the valve from close; lift turns the lever up, cap screws the cap on"""
    img(c, "bare"); v = clamp((cap - .985) / .015)
    if 0 < cap < 1: c.save(); c.translate(0, 560 * (1 - cap) ** 1.0); q = cap * 30; i = int(q); img(c, f"cap/{i % 6:03d}"); c.restore()
    if v > 0: img(c, "seated", v)
    c.save(); c.translate(*PIV); c.rotate(-54 * lift); c.translate(-PIV[0], -PIV[1]); img(c, "arm"); c.restore()
def guard3(c, t):
    frame_(c); p = pres(t); go = THIRD - .22
    if t < go: view(c, lambda c: (house(c, t, "cut", 4 * p, drops=False), push(c, t, p * 1.3)), (540, 360, 1.72 + .10 * (t - T4))); head(c, t, 0, "JAGAH NAHI, toh PRESSURE", T4 + .03, go - .05); red(c, .12 * p)
    else: view(c, lambda c: (brass(c, t), dripping(c, t, *NOZ, 1100, 27, DRIP - .06), sheen(c, t)), cams(t, [(0, 560, 480, 1.0), (DRIP - .2, 450, 600, 1.22)])); head(c, t, 3, "SAFETY VALVE", go + .05, col=BLU); tick(c, 220, PY + 720, 100 * spring(t, DRIP + .55, 2., .5), 1.) if t > DRIP + .55 else None
    pbar(c, t); caps(c, t); note(c, "yahi boond pressure ko bahar nikaalti hai" if t > DRIP else "safety valve: geyser ke neeche, thande paani ke pipe par")
def plugged(c, t):
    frame_(c); u = clamp((t - PLUG + .30) / .62); u = 1 - (1 - u) ** 1.6; done = t > PLUG + .30
    view(c, lambda c: (brass(c, t, 0., u), dripping(c, t, *NOZ, 1100 if u < .02 else NOZ[1] + 420 * (1 - u), 27, -1e9, PLUG - .2), sheen(c, t)), cams(t, [(0, 450, 600, 1.22), (PLUG - .3, 470, 590, 1.36)])); red(c, .34 * math.exp(-max(0, t - PLUG - .3) * 1.8) * done + .10 * done); cross(c, 800, PY + 720, 140, spring(t, PLUG + .30, 2.1, .45), RED_); head(c, t, 0, "HUM kya karte hain?", T5 + .03, PLUG, col=RED_); head(c, t, 3, "ye bhi BAND!", PLUG + .05, col=RED_); pbar(c, t); caps(c, t); note(c, "tapakta nozzle band karna sabse badi galti")
def burst_(c, t):
    frame_(c); p = pres(t); u = t - BURST
    if u < 0: k = clamp((t - T6) / (BURST - T6)); view(c, lambda c: (house(c, t, "cut", 2 + 11 * k ** 2, drops=False), push(c, t, .5 + .6 * k)), cams(t, [(0, 540, 380, 1.5), (A(6, "दबाव") - .2, 540, 350, 1.85), (A(6, "जैसे") - .1, 540, 420, 1.35)])); red(c, .10 + .22 * k ** 2 * (.7 + .3 * math.sin(t * 14))); degree(c, t, temp(t)); head(c, t, 0, "PAANI 100°C ke PAAR", T6 + .03, A(6, "पर") - .1, col=RED_); head(c, t, 0, "phir bhi UBLA NAHI", A(6, "पर") - .05, BURST, col=RED_); pbar(c, t, 0, BURST)
    else:
        view(c, lambda c: boom(c, u), (540, 500, 1.06)); s = spring(t, STEAM - .05, 1.9, .5)
        if s > .02: n = int(round(2200 * inout(t, STEAM - .05, .7) / 50) * 50); c.save(); c.translate(540, PY + 470); c.scale(s, s); rrect(c, -440, -190, 880, 380, 60, "#0b1020", .90, .3); txt(c, f"{n:,} LITRE", 0, -62, 150, "#ffd23a"); txt(c, "BHAAP, ek jhatke mein", 0, 92, 74, "#ffffff"); c.restore()
        head(c, t, 0, "DHAMAAKA", BURST + .02, col=RED_, z=100)
    caps(c, t); note(c, "andaaza: 15 L geyser, 150 degree par phate toh" if u > 0 else "pressure cooker jaisa: dabaav mein paani 100 par nahi ubalta")
def care(c, t):
    frame_(c); m = A(7, "महीने")
    if t < LAST - .12:
        v = inout(t, LEVER - .12, .45); gush = clamp((v - .35) / .4)
        def d(c):
            brass(c, t, v); dripping(c, t, *NOZ, 1100, 27, -1e9, LEVER - .15)
            if gush > 0: x, y = NOZ; p = skia.Path(); w = [30 + 5 * math.sin(t * 31 + i * 1.3) for i in range(12)]; pts = [(x - w[i] * gush * (1 + .03 * i) + 3 * math.sin(t * 23 - i), y + i * 64) for i in range(12)]; qts = [(x + w[i] * gush * (1 + .03 * i) + 3 * math.sin(t * 27 - i), y + i * 64) for i in range(12)]; p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:] + qts[::-1]]; p.close(); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x - 34, 0), (x + 34, 0)], [C("#5ab0e8", .9).toColor(), C("#e6f7ff", .95).toColor(), C("#3a92d4", .9).toColor()]))); [drop(c, x + random.Random(i).uniform(-90, 90) * ((t * 2 + i * .13) % 1), y + 900 * ((t * 2 + i * .13) % 1), 9, .8) for i in range(12)]
            sheen(c, t)
        view(c, d, cams(t, [(0, 450, 590, 1.22), (m - .15, 540, 480, 1.0)])); head(c, t, 0, "TAPAKNE DO", T7 + .03, m - .15, col=GRN, z=100); head(c, t, 0, "LEVER: mahine mein 1 baar", m - .1, col=GRN); tick(c, 220, PY + 720, 100 * (spring(t, A(7, "टपकने"), 2., .5) * clamp((m - .2 - t) / .12) + spring(t, LEVER + .45, 2., .5)), 1.) if t > A(7, "टपकने") else None; note(c, "garam karte waqt thoda tapakna theek hai" if t < m else "paani nikla, matlab valve zinda hai"); caps(c, t)
    else:
        q = clamp(1 - (t - SWOFF) * 6); view(c, lambda c: house(c, t, "closed", 0., led=q), cams(t, [(0, 760, 520, 1.5), (LAST + .1, 800, 540, 1.62)])); c.drawPaint(P(Color4f=C("#0b1020", .62 * out(t, LAST, .3)))); yaad(c, t, [("garam hote waqt TAPKE", "TAPAKNE do", LAST + .12, "#1f5fc0"), ("mahine mein 1 baar", "LEVER uthakar dekho", LAST + .34, "#1f8a4a"), ("nahaane se pehle", "SWITCH band", A(7, "स्विच"), "#c8281c")], LAST - .02, y=850); s = spring(t, Zl7 + .25, 2., .5); plate(c, 540, 1550, "ye video", "ghar ke GROUP mein bhejo", s * (1 + .018 * math.sin(t * 5)), "#ffd23a", "#2a1408", 80, -1.5); txt(c, "hamesha tapke, ya kabhi na tapke? mechanic ko dikhao", 540, 1700, 36, "#c8d2e8", out(t, Zl7 + .1, .3), f=5)
Zl7 = Z(7)
SC = [(0, "cut", hook), (T2, "cut", inside), (T3, "cut", swell), (T4, "cut", guard3), (T5, "cut", plugged), (T6, "cut", burst_), (T7, "cut", care)]
if __name__ == "__main__": run(SC)
