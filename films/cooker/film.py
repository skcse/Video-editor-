"""Pressure cooker bomb kaise ban jaata hai?  Foam from the dal blocks the thin tube; then only the small safety valve is left. A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow"))
from pics import *
import cv2
T2, T3, T4, T5, T6, T7 = (CUT(i) for i in (2, 3, 4, 5, 6, 7)); Zl7 = Z(7)
BOMB = A(1, "बम") + .10; BACK = A(1, "और") - .12; DAL = A(1, "दाल"); HOT, TUBE, WHIS = A(2, "एक_सौ_बीस"), A(2, "नली") - .30, A(2, "सीटी"); FOAM, FULL, IN, JAM = A(3, "झाग"), A(3, "ऊपर"), A(3, "तो") + .05, A(3, "जाम"); NOSEE, PRES = A(4, "सीटी"), A(4, "प्रेशर"); VALVE, MELT, FREE = A(5, "सेफ़्टी"), A(5, "पिघल"), A(5, "भाप"); FAKE, OLD, FLY = A(6, "नक़ली"), A(6, "पुराना"), A(6, "उड़") + .05; HALF, NOT, LOOK, THRU, LAST, YEAR, REAL = A(7, "आधे"), A(7, "नहीं"), A(7, "बंद"), A(7, "आर-पार"), A(7, "और"), A(7, "हर"), A(7, "असली")
def F(x, z): return 540 + 200 * x, 1000 - 200 * z
TP = shot((-.9, -6, 6.6), (-.28, 0, 2.95), 2.9); NP = shot((0, -9, 3.12), (0, 0, 3.12), 1.35); UP_ = shot((0, -9, 0), (.15, 0, 0), 4.2); SAFE = TP(-.76, -.04, 3.10); TIPY = NP(0, 0, 3.30)[1]; HOLE = UP_(0, .119, .063)
BURST, JET = (np.load(HERE / f"sim/{n}.npy", mmap_mode="r") for n in ("burst", "jet"))
@functools.lru_cache(12)
def white(kind, i):
    d = BURST if kind == "burst" else JET; g = d[max(0, min(i, len(d) - 1))].astype(np.float32) / 204; b = cv2.GaussianBlur(g, (0, 0), 6 if kind == "burst" else 3); up = np.roll(b, 10, 0) * .6 + np.roll(b, 8, 1) * .4; l = np.clip(.84 + .5 * (b - up) + .18 * np.clip(1 - b, 0, 1), .62, 1); im = np.empty((*g.shape, 4), np.uint8); im[..., 0] = l * 250; im[..., 1] = l * 250; im[..., 2] = l * 250; im[..., 3] = np.clip(g * (1.9 if kind == "burst" else 2.6) - .02, 0, 1) ** .8 * 248; return skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
def cloud(c, kind, f, r, a=1.): n = len(BURST if kind == "burst" else JET); f = clamp(f, 0, n - 2); i = int(f); c.drawImageRect(white(kind, i), r, SAMP, P(Alphaf=a)); c.drawImageRect(white(kind, i + 1), r, SAMP, P(Alphaf=a * (f - i)))
def jet(c, t, x, y, k=.5, a=1., t0=0., rot=0.):
    """steam shooting from a hole at x, y"""
    if a < .02 or t < t0: return
    u = (t - t0) * 30; n = len(JET) - 70; f = u if u < 60 else 60 + (u - 60) % n; c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); r = skia.Rect.MakeXYWH(-540, -945, 1080, 1000); cloud(c, "jet", f, r, a * (1 if u < 60 else min(1, ((u - 60) % n) / 12))); (cloud(c, "jet", 60 + n + min(9, (u - 60) % n), r, a * max(0, 1 - ((u - 60) % n) / 12)) if u > 60 + n else None); c.restore()
def flames(c, t, k=1., front=True):
    """blue gas flames around the burner"""
    for i in range(22):
        a = 2 * math.pi * i / 22 + .1; z = math.sin(a)
        if (z > 0) != front: continue
        x, y = 540 + 98 * math.cos(a), 884 + 17 * z; h = (64 + 10 * math.sin(t * 17 + i * 2.3) + 7 * math.sin(t * 29 + i)) * k; w = 13; lean = 16 * math.cos(a) + 3 * math.sin(t * 13 + i)
        for s, c1, c2, al in ((1., "#1a4fe0", "#4aa0ff", .55), (.62, "#3f8cff", "#a8e0ff", .8)): p = skia.Path(); hh = h * s; p.moveTo(x - w * s, y); p.cubicTo(x - w * s * 1.2, y - hh * .45, x + lean * .5 - 2, y - hh * .7, x + lean * s, y - hh); p.cubicTo(x + lean * .5 + 4, y - hh * .6, x + w * s * 1.2, y - hh * .4, x + w * s, y); p.close(); c.drawPath(p, P(AntiAlias=True, BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeLinear([(0, y), (0, y - hh)], [C(c1, al).toColor(), C(c2, al * .75).toColor(), C(c2, 0.).toColor()], [0, .6, 1])))
    glowat(c, 540, 850, 150, "#2a6aff", .22 * k) if front else None
def _arc(cx, cz, r, a0, a1, n=8): return [(cx + r * math.cos(math.radians(a)), cz + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
BI = [*_arc(1.08, 1.29, .19, -90, 0), (1.27, 2.44), (1.33, 2.52), (1.33, 2.66), (.98, 2.79), (.54, 2.88), (.06, 2.91)]
def inner():
    p = skia.Path(); q = [F(x, z) for x, z in BI] + [F(-x, z) for x, z in BI[::-1]]; p.moveTo(*q[0]); [p.lineTo(*v) for v in q[1:]]; p.close(); return p
INN = inner()
BUB = [(lambda R: (R.uniform(-1.3, 1.3), R.random(), R.uniform(.035, .085), R.uniform(.5, 1.5), R.uniform(0, 6.28)))(random.Random(i)) for i in range(420)]
def froth(c, t, x0, x1, y0, y1, n=420, k=1., seed=0, a=1.):
    """foam between y1 (top) and y0 (bottom)"""
    if y0 - y1 < 2: return
    rect(c, x0, y1 + 8, x1 - x0, y0 - y1, "#f0cf6a", .96 * a)
    for i in range(n): x, v, q, sp, ph = BUB[(i + seed) % 420]; u = (v + t * .05 * sp) % 1; X, Y = mix(x0, x1, (x + 1.3) / 2.6) + 4 * math.sin(t * 2 * sp + ph), y0 - u * (y0 - y1); r = q * 200 * k * (.75 + .25 * math.sin(t * 3 * sp + ph)); c.drawCircle(X, Y, r, P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((X - r * .35, Y - r * .4), r * 1.5, [C("#fffbe6", a).toColor(), C("#f8e08e", a).toColor(), C("#d9a93a", a).toColor()]))); c.drawCircle(X, Y, r, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=1.6, Color4f=C("#c8922a", .55 * a)))
def stew(c, t, level, foam=0., steam=.5, boil=1.):
    """the inside: dal up to level (height in units), foam on top, steam above"""
    c.save(); c.clipPath(INN, skia.ClipOp.kIntersect, True); y = F(0, level)[1]; top = F(0, min(2.95, level + foam))[1]
    for i in range(16): R = random.Random(i + 77); u = (t * R.uniform(.10, .22) + R.random()) % 1; x = 540 + R.uniform(-240, 240) + 30 * math.sin(t + i); yy = mix(y, 420, u); q = R.uniform(50, 105); c.drawCircle(x, yy, q, P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, yy), q, [C("#ffffff", .30 * steam * math.sin(math.pi * u)).toColor(), C("#ffffff", 0.).toColor()])))
    p = skia.Path(); p.moveTo(250, 820); [p.lineTo(250 + i * 20, y + boil * (5 * math.sin(i * .9 + t * 6) + 4 * math.sin(i * 1.7 - t * 9))) for i in range(30)]; p.lineTo(830, 820); p.close(); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, y), (0, 790)], [C("#f4c63e").toColor(), C("#e0a024").toColor(), C("#b87414").toColor()])))
    for i in range(130): R = random.Random(i + 300); w = R.uniform(.5, 1.3) * boil; x = 540 + R.uniform(-245, 245) + 24 * math.sin(t * w + i); yy = mix(y + 14, 782, (R.random() + .07 * math.sin(t * 1.9 * w + i * 2)) % 1); c.drawOval(skia.Rect.MakeXYWH(x - 8, yy - 5, 16, 10), P(AntiAlias=True, Color4f=C(("#ffe08a", "#d08a1a", "#f8cf5a")[i % 3], .75)))
    for i in range(34): R = random.Random(i + 900); u = (t * R.uniform(.7, 1.3) + R.random()) % 1; x = 540 + R.uniform(-230, 230); yy = mix(780, y, u); disc(c, x + 5 * math.sin(t * 7 + i), yy, R.uniform(3, 8) * (.6 + u), "#fff3c8", .6 * boil)
    froth(c, t, 285, 795, y + 10, top) if foam > .01 else None; c.restore()
def stove(c, t, kind="closed", shake=0., level=1.75, foam=.06, steam=.6, jets=0., jt=0., boil=1., melt=False):
    """the cooker on the gas, shut or cut open"""
    dx, dy = shake * math.sin(t * 67), shake * .6 * math.sin(t * 59 + 1); flames(c, t, 1., False) if 0 else None
    if kind == "closed":
        if shake > .3: img(c, "room"); flames(c, t, 1., False); c.save(); c.translate(dx * .5, dy * .4); img(c, "pot"); c.restore(); c.save(); c.translate(dx, dy - abs(dy)); c.rotate(.14 * dx, 540, 480); img(c, "lid"); c.restore()
        else: img(c, "closed")
    else: c.save(); c.translate(dx, dy); img(c, "cutmelt" if melt else "cut"); stew(c, t, level, foam, steam, boil); c.restore()
    flames(c, t); jet(c, t, 540 + dx, 358 + dy, .46, jets, jt) if jets > .02 else None; sheen(c, t)
DROPS_ = [(lambda R: (R.uniform(-2.75, -.39), R.uniform(500, 1750), R.uniform(8, 30), R.uniform(0, 6)))(random.Random(i + 31)) for i in range(150)]
def boom(c, u):
    """the lid flies off, and the dal with it. u = seconds since"""
    k = 20 * math.exp(-u * 3.2); c.save(); c.translate(k * math.sin(u * 91), k * math.sin(u * 77 + 1)); img(c, "room"); flames(c, u * 3, 1. - .5 * clamp(u)); f = clamp(38 * (1 - math.exp(-u / .5)) + 6 * u, 0, len(BURST) - 2); cloud(c, "burst", f, skia.Rect.MakeXYWH(0, 0, 1080, 1000)); img(c, "pot"); y = -(1500 * u + 1300 * u * u)
    if y > -1000: c.save(); c.translate(540 - 120 * u, 480 + y); c.rotate(-55 * u); c.translate(-540, -480); img(c, "lid"); c.restore()
    for a, v, s, ph in DROPS_:
        x, yy = 540 + math.cos(a) * v * u + 120 * math.cos(a), 500 + math.sin(a) * v * u + 1150 * u * u
        if yy > 1060 or not -60 < x < 1140: continue
        c.drawOval(skia.Rect.MakeXYWH(x - s * .6, yy - s * (.6 + .3 * math.sin(ph + u * 9)), s * 1.2, s * 1.4), P(AntiAlias=True, Color4f=C(("#f4c63e", "#e0a024", "#ffe08a")[int(ph) % 3])))
    for i in range(26): R = random.Random(i + 5); t0 = R.uniform(.12, .5); x, yy, s = R.uniform(40, 1040), R.uniform(20, 420), R.uniform(14, 44) * clamp((u - t0) * 9); (c.drawOval(skia.Rect.MakeXYWH(x - s, yy - s * .8, 2 * s, 1.7 * s), P(AntiAlias=True, Color4f=C("#e8b030", .95))), c.drawRoundRect(skia.Rect.MakeXYWH(x - s * .16, yy, s * .32, s * (1 + 2.2 * clamp(u - t0))), 6, 6, P(AntiAlias=True, Color4f=C("#e8b030", .95)))) if s > 1 else None
    c.restore(); rect(c, 0, 0, 1080, 1000, "#fffbe8", math.exp(-u / .07))
def close(c, t, lift=0., foam=0., on=1., jam=0.):
    """the thin tube cut open, with the whistle on it; foam = how far the foam has climbed (0 to 1)"""
    img(c, "nozzle"); x0, x1 = NP(-.055, 0, 3)[0], NP(.055, 0, 3)[0]; yb, yt = NP(0, 0, 2.79)[1], TIPY; ylid = NP(0, 0, 2.905)[1]
    if on > .02: [glowat(c, 540 + 10 * math.sin(i * 5 + t * 8), mix(1000, yt - 20, ((i / 16 + t * 1.5) % 1)), 46, "#ffffff", .42 * on) for i in range(16)]
    if foam > 0:
        top = mix(1080, yt + 6, clamp(foam)); z = lambda x, h: NP(x, 0, h); p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-10, yb, 1090, 1100))
        for s_ in (-1, 1): q = [z(s_ * x, h) for x, h in ((.15, 2.78), (.15, 2.895), (.54, 2.875), (.98, 2.785), (.98, 2.78))]; g = skia.Path(); g.moveTo(*q[0]); [g.lineTo(*v) for v in q[1:]]; g.close(); p = skia.Op(p, g, skia.PathOp.kUnion_PathOp)
        c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); k = max(ylid - 30, min(top, 1070)); froth(c, t, -20, 1100, 1090, k, 420, 1.55, 20); froth(c, t, -20, 1100, 1090, k, 420, 1.0, 190, 0.) if 0 else None; c.restore()
        if top < yb: c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 + 2, yt - 2, x1 - 2, yb + 2)); froth(c, t, x0, x1, yb + 40, top, 170, .82, 7); c.restore(); rect(c, x0, yt, x1 - x0, yb - yt, "#8a5a14", .30 * jam)
    c.save(); c.translate(3 * lift * math.sin(t * 60), -46 * lift + 5 * lift * math.sin(t * 47)); img(c, "whistle"); c.restore()
    if lift > .05: [jet(c, t + .3 * s, 540 + s * 64, NP(0, 0, 3.24)[1] - 40 * lift, .62, lift, 0., s * 68) for s in (-1, 1)]
    sheen(c, t)
def temp(c, t, v, y=PY + 92, x=900): col = "#ffd23a" if v < 101 else "#ff7a2e"; c.save(); c.translate(x, y); rrect(c, -148, -62, 296, 124, 40, "#0b1020", .92, 0); rrect(c, -124, -44, 26, 74, 13, "#2a3350", 1, 0); rrect(c, -124, mix(30, -44, clamp(v / 140)) - 8, 26, mix(0, 74, clamp(v / 140)) + 8, 13, col, 1, 0); disc(c, -111, 32, 20, col); txt(c, f"{int(round(v))}°C", 26, 2, 72, col); c.restore()
def pres(t):
    if t < T4: return .46 + .05 * math.sin(t * 2.2) - .12 * (WHIS < t < T3) * (1 - math.exp(-(t - WHIS) * 3))
    if t < T5: return mix(.46, .74, inout(t, T4, max(.6, T5 - T4)))
    if t < MELT: return mix(.74, .84, (t - T5) / max(.1, MELT - T5))
    if t < T6: return .84 - .66 * inout(t, MELT + .1, max(.7, T6 - MELT - .3))
    return mix(.60, 1., clamp((t - T6) / max(.1, FLY - T6)))
def pbar(c, t, t0=0., t1=1e9): bar(c, t, "PRESSURE", pres(t), t0, t1)
SMALL = "samjhane ke liye: andar ka hissa kaat kar dikhaya hai"
def hook(c, t):
    frame_(c); rw = .42
    if t < BOMB: k = (t / BOMB) ** 1.5; view(c, lambda c: stove(c, t, "closed", 1.2 + 8 * k, jets=.9, jt=-2), (540, 470, 1.14)); red(c, .24 * k)
    elif t < BACK: view(c, lambda c: boom(c, t - BOMB), (540, 500, 1.04))
    elif t < BACK + rw: u = (1 - (t - BACK) / rw) * min(1.0, BACK - BOMB); view(c, lambda c: boom(c, max(.001, u)), (540, 500, 1.04)); [rect(c, 0, PY + (i * 137 + t * 2600) % PH, W, 7 + i % 3 * 5, "#ffffff", .30) for i in range(7)]; [poly(c, [(540 + s + 52, PY + 440), (540 + s + 52, PY + 560), (540 + s - 52, PY + 500)], "#ffffff", .95) for s in (-60, 50)]
    else:
        w = inout(t, BACK + rw, .45)
        def both(c):
            if w < 1: stove(c, t, "closed")
            if w > 0: c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, 1080, 1000 * w)); stove(c, t, "cut", level=1.95, foam=.10 + .05 * math.sin(t * 3)); c.restore(); rect(c, 0, 1000 * w - 4, 1080, 8, "#ffffff", 1 - w ** 8)
        view(c, both, cams(t, [(0, 540, 500, 1.1), (DAL - .3, 540, 600, 1.5)])); sign(c, 540, PY + 640, "DAAL?!", spring(t, DAL - .05, 2., .5), "#1a1408", 130, "#ffd23a")
    title(c, t, "COOKER BOMB", "KAISE BANTA HAI?"); caps(c, t); note(c, SMALL)
def normal(c, t):
    frame_(c)
    if t < TUBE: view(c, lambda c: stove(c, t, "cut", 1., level=1.72, foam=.05, steam=1.), cams(t, [(0, 540, 560, 1.3), (HOT - .2, 540, 560, 1.55)])); temp(c, t, mix(100, 120, inout(t, HOT - .3, .8))); head(c, t, 0, "BHAAP andar BAND", T2 + .03, HOT - .1); head(c, t, 0, "isliye 120°C, 100 nahi", HOT - .05, TUBE - .05); note(c, "khula bartan: 100 degree. band cooker: karib 120 degree")
    else: l = clamp((t - WHIS + .1) * 6) * (.82 + .18 * math.sin(t * 31)); view(c, lambda c: close(c, t, l), cams(t, [(0, 540, 560, 1.0), (WHIS - .1, 540, 480, 1.12)])); s = spring(t, WHIS, 2., .5); (c.save(), c.translate(540, PY + 130), c.rotate(-4 + 3 * math.sin(t * 22)), c.scale(s, s), txt(c, "SEEEE!", 6, 8, 170, "#000000", .5), txt(c, "SEEEE!", 0, 0, 170, "#ffd23a"), c.restore()) if s > .02 else None; head(c, t, 0, "patli NALI = SEETI", TUBE + .03); note(c, "seeti ke neeche ki nali (vent tube), beech se kaati hui")
    pbar(c, t, T2 + .1); caps(c, t)
def foamup(c, t):
    frame_(c); rise = inout(t, FOAM - .2, max(.8, IN - FOAM)); lv = mix(1.72, 2.20, inout(t, FULL - .25, .6))
    if t < IN - .05: view(c, lambda c: (stove(c, t, "cut", 1.2, level=lv, foam=.05 + .72 * rise, steam=.8), [rect(c, 300 + i * 40, F(0, 2.20)[1] - 3, 24, 6, "#ffffff", clamp((t - FULL) * 5)) for i in range(12)]), cams(t, [(0, 540, 560, 1.35), (FULL - .2, 540, 560, 1.6)])); sign(c, 540, PY + 830, "UPAR tak bhara", spring(t, FULL + .1, 2., .5), "#c8281c", 78); head(c, t, 0, "DAAL = JHAAG", T3 + .03, FULL - .1); head(c, t, 0, "jhaag ko JAGAH nahi", FULL - .05, IN - .1, col=RED_)
    else: g = inout(t, IN - .05, max(.5, JAM - IN)); view(c, lambda c: close(c, t, .5 * (1 - g) * (t < JAM), .25 + .78 * g, 1 - g, clamp((t - JAM) * 4)), cams(t, [(0, 540, 560, 1.0), (JAM - .2, 540, 500, 1.15)])); cross(c, 220, PY + 440, 120, spring(t, JAM + .1, 2.1, .45), RED_); sign(c, 540, PY + 130, "NALI JAAM", spring(t, JAM, 2., .5), "#c8281c", 120); head(c, t, 0, "jhaag nali mein GHUSA", IN)
    pbar(c, t); caps(c, t); note(c, "daal, chana aur chaawal sabse zyada jhaag banate hain")
def silent(c, t):
    frame_(c); p = pres(t); k = clamp((t - T4) / max(.1, T5 - T4)); view(c, lambda c: stove(c, t, "closed", .6 + 4 * k), cams(t, [(0, 540, 420, 1.5), (PRES - .2, 540, 500, 1.14)])); red(c, .16 * k * (.7 + .3 * math.sin(t * 9))); s = spring(t, NOSEE + .05, 2., .5) * clamp((PRES - .1 - t) / .12)
    if s > .02: c.save(); c.translate(540, PY + 150); c.scale(s, s); txt(c, "SEEEE", 0, 0, 150, "#ffffff", .75); c.drawLine(-250, 20, 250, -20, P(AntiAlias=True, Color4f=C("#ff3a2a"), StrokeWidth=18, StrokeCap=P.kRound_Cap)) if t > NOSEE + .25 else None; c.restore()
    for i in range(3): a = clamp((t - PRES) * 4) * (.5 + .5 * math.sin(t * 7 - i)); [(c.drawLine(540 + q * 180, PY + 560 - i * 70, 540 + q * 180, PY + 600 - i * 70, P(AntiAlias=True, Color4f=C("#ff4a34", a), StrokeWidth=20, StrokeCap=P.kRound_Cap)), poly(c, [(540 + q * 180, PY + 520 - i * 70), (540 + q * 180 - 34, PY + 560 - i * 70), (540 + q * 180 + 34, PY + 560 - i * 70)], "#ff4a34", a)) for q in (-1, 1)] if 0 else None
    head(c, t, 0, "SEETI aana band", T4 + .03, PRES - .1, col=RED_); head(c, t, 0, "PRESSURE badhta hi ja raha", PRES - .05, col=RED_); pbar(c, t); caps(c, t); note(c, "kaafi der se seeti nahi? gas band karo, cooker ko haath mat lagao")
def saver(c, t):
    frame_(c); m = inout(t, MELT - .05, .35); x, y = SAFE
    def d(c):
        img(c, "top"); img(c, "topmelt", m); glowat(c, x, y, 70, "#ff7a2e", .7 * clamp((t - VALVE - .3) * .8) * (1 - .5 * m)); ringat(c, t, x, y + 18, 210, 210, VALVE - .1, MELT - .1, GRN); jet(c, t, x, y, .78, clamp((t - MELT - .1) * 5), MELT + .1, -8); sheen(c, t)
    view(c, d, cams(t, [(0, 540, 500, 1.0), (VALVE - .25, x + 110, y + 90, 1.55), (MELT + .05, x + 190, y + 20, 1.12)])); head(c, t, 0, "ab kaun bachayega?", T5 + .03, VALVE - .1); head(c, t, 0, "SAFETY VALVE", VALVE - .05, MELT - .1, col=GRN, z=100); head(c, t, 0, "PIGHAL gaya, bhaap BAHAR", MELT - .05); tick(c, 850, PY + 200, 110 * spring(t, FREE + .15, 2., .5), 1.) if t > FREE + .15 else None; pbar(c, t); caps(c, t); note(c, "andar ki naram dhaatu pighal jaati hai. phir NAYA valve lagao" if t > MELT else "dhakkan par, seeti ke bagal mein")
def flyoff(c, t):
    frame_(c); u = t - FLY; x, y = SAFE
    if t < A(6, "तो") - .05: view(c, lambda c: (img(c, "top"), glowat(c, x, y, 70, "#ff7a2e", .6), sheen(c, t)), cams(t, [(0, x + 110, y + 90, 1.5), (OLD - .2, x + 90, y + 70, 1.7)])); sign(c, 700, PY + 190, "NAKLI?", spring(t, FAKE, 2., .5), "#c8281c", 110); sign(c, 700, PY + 820, "saalon PURANA?", spring(t, OLD - .3, 2., .5), "#c8281c", 84); red(c, .14)
    elif u < 0: k = clamp((t - A(6, "तो") + .05) / max(.1, FLY - A(6, "तो"))); view(c, lambda c: stove(c, t, "closed", 5 + 9 * k), (540, 480, 1.16)); red(c, .16 + .2 * k)
    else: view(c, lambda c: boom(c, u), (540, 500, 1.04))
    head(c, t, 0, "aur agar valve KHARAAB?", T6 + .03, FLY, col=RED_); head(c, t, 0, "DHAMAAKA", FLY + .02, col=RED_, z=100); pbar(c, t, 0, FLY); caps(c, t); note(c, "nakli ya puraana valve waqt par nahi pighalta")
def care(c, t):
    frame_(c)
    if t < LOOK - .15: lv = mix(2.15, 1.80, inout(t, HALF - .2, .6)); view(c, lambda c: (stove(c, t, "cut", level=lv, foam=.12, steam=.8), [rect(c, 300 + i * 40, F(0, 1.80)[1] - 3, 24, 6, "#ffffff", clamp((t - HALF) * 5)) for i in range(12)]), (540, 560, 1.5)); sign(c, 540, PY + 830, "AADHA hi bharo", spring(t, HALF, 2., .5), "#1f8a4a", 88); tick(c, 850, PY + 180, 100 * spring(t, NOT, 2., .5), 1.) if t > NOT else None; head(c, t, 0, "DAAL: sirf AADHA cooker", T7 + .03, col=GRN); note(c, "baaki khaana: do-tihaai tak"); caps(c, t)
    elif t < LAST - .12: b = .6 + .4 * inout(t, THRU - .3, .4); x, y = HOLE; view(c, lambda c: (img(c, "under"), glowat(c, x, y, 150 * b, "#fff2c0", .95 * b), glowat(c, x, y, 46, "#ffffff", 1.), [c.drawLine(x + 60 * math.cos(a + t * .3), y + 60 * math.sin(a + t * .3), x + (110 + 20 * math.sin(t * 5 + a * 3)) * math.cos(a + t * .3), y + (110 + 20 * math.sin(t * 5 + a * 3)) * math.sin(a + t * .3), P(AntiAlias=True, Color4f=C("#ffe9a0", b), StrokeWidth=7, StrokeCap=P.kRound_Cap)) for a in np.arange(0, 6.28, .785)], sheen(c, t)), cams(t, [(0, 540, 500, 1.0), (THRU - .25, x, y, 1.6)])); sign(c, 540, PY + 850, "roshni dikhi = nali SAAF", spring(t, THRU + .1, 2., .5), "#1f8a4a", 70); head(c, t, 0, "band karne se PEHLE", LOOK - .1, THRU - .1); head(c, t, 0, "NALI ke AAR-PAAR dekho", THRU - .05, col=GRN); note(c, "dhakkan ko roshni ki taraf karke, seeti hatakar"); caps(c, t)
    else: view(c, lambda c: stove(c, t, "closed", jets=.8, jt=LAST - 3), (540, 480, 1.1)); c.drawPaint(P(Color4f=C("#0b1020", .62 * out(t, LAST, .3)))); yaad(c, t, [("daal, chana, chaawal", "AADHA cooker hi", LAST + .12, "#1f5fc0"), ("band karne se pehle", "NALI aar-paar dekho", LAST + .34, "#1f8a4a"), ("safety valve", "HAR SAAL naya, ASLI", YEAR, "#c8281c")], LAST - .02, y=850); s = spring(t, REAL + .25, 2., .5); plate(c, 540, 1550, "ye video", "MUMMY ko bhejo", s * (1 + .018 * math.sin(t * 5)), "#ffd23a", "#2a1408", 96, -1.5); txt(c, "gasket bhi har saal badlo, apne hi cooker ki company ka", 540, 1700, 36, "#c8d2e8", out(t, Zl7 + .1, .3), f=5)
SC = [(0, "cut", hook), (T2, "cut", normal), (T3, "cut", foamup), (T4, "cut", silent), (T5, "cut", saver), (T6, "cut", flyoff), (T7, "cut", care)]
if __name__ == "__main__": run(SC)
