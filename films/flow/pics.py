"""Shared drawing for films that lay moving light over still 3D pictures (see geyser, mcb). from pics import *   (after script.py's folder is the working folder)"""
from ways import *
import os
OBJ = pathlib.Path(os.environ.get("OBJECTS", HERE / "objects")); RED_, GRN, BLU = "#ff4a34", "#3ae08a", "#3a8bff"; ALLV = skia.Rect.MakeXYWH(0, -40, 1080, 1080)
def rect(c, x, y, w, h, col, a=1.): c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(AntiAlias=True, Color4f=C(col, a)))
def disc(c, x, y, q, col, a=1.): c.drawCircle(x, y, q, P(AntiAlias=True, Color4f=C(col, a)))
def poly(c, pts, col, a=1.): p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def glowat(c, x, y, r, col, a): c.drawCircle(x, y, r, P(BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeRadial((x, y), r, [C(col, a).toColor(), C(col, a * .35).toColor(), 0], [0, .35, 1])))
@functools.lru_cache(40)
def pic(name): f = OBJ / f"{name}.png"; return skia.Image.open(str(f)) if f.exists() else None
def img(c, name, a=1., r=ALLV, **q):
    im = pic(name)
    if im and a > .01: c.drawImageRect(im, r, SAMP, P(Alphaf=min(1, a), **q))
def shot(cam, at, span):
    """where a point of a 3D close-up lands in the picture (J(cam, at, span) of things.py)"""
    cam, at = np.array(cam, float), np.array(at, float); d = cam - at; d /= np.linalg.norm(d); pos = at + d * span * 2.5; rt = np.cross((0, 0, 1), d); rt /= np.linalg.norm(rt); up = np.cross(d, rt)
    def f(*p): v = np.array(p, float) - pos; z = -v @ d; k = 2.5 * 1080 / z; return 540 + k * (v @ rt), 500 - k * (v @ up)
    return f
def smoothline(pts, n=14):
    """a soft line through the points"""
    p = [np.array(q, float) for q in (pts[0], *pts, pts[-1])]; o = []
    for a, b, c_, d in zip(p, p[1:], p[2:], p[3:]): o += [.5 * (2 * b + (c_ - a) * u + (2 * a - 5 * b + 4 * c_ - d) * u * u + (3 * b - a - 3 * c_ + d) * u ** 3) for u in np.linspace(0, 1, n, endpoint=False)]
    return np.array(o + [p[-1]])
def stream(c, line, t, speed=420, gap=46, r=7, col="#ffe27a", core="#fffbe0", a=1., part=1.):
    """beads of light running along a line: electricity"""
    if a < .02: return
    seg = np.hypot(*np.diff(line, axis=0).T); s = np.r_[0, np.cumsum(seg)]; L = s[-1]
    for i in range(int(L / gap) + 1):
        d = (i * gap + t * speed) % (int(L / gap + 1) * gap)
        if d > L * part: continue
        x, y = np.interp(d, s, line[:, 0]), np.interp(d, s, line[:, 1]); glowat(c, x, y, r * 4, col, .8 * a); disc(c, x, y, r, core, a)
def bolt(c, line, t, k=1., w=10, col="#7ad8ff"):
    """a crackling line"""
    for j, (ww, cc, aa) in enumerate(((w * 3.4, col, .25), (w * 1.5, col, .6), (w * .55, "#ffffff", 1.))):
        R = random.Random(int(t * 24)); p = skia.Path(); n = len(line)
        for i in range(0, n, 2): e = math.sin(math.pi * i / max(1, n - 1)) ** .4; x, y = line[i][0] + R.uniform(-11, 11) * k * e, line[i][1] + R.uniform(-11, 11) * k * e; p.moveTo(x, y) if i == 0 else p.lineTo(x, y)
        c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=ww, StrokeCap=P.kRound_Cap, StrokeJoin=P.kRound_Join, Color4f=C(cc, min(1, aa * k)), BlendMode=skia.BlendMode.kPlus if j < 2 else skia.BlendMode.kSrcOver))
def frame_(c): c.drawPaint(P(Color4f=C(NIGHT))); rect(c, 0, PY - 6, W, PH + 12, "#1c2644")
def sheen(c, t, a=.05):
    for k in range(2): x = (t * 210 + k * 1100) % 2200 - 600; c.drawRect(skia.Rect.MakeXYWH(0, 0, 1080, 1000), P(BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeLinear([(x, 0), (x + 380, 150)], [0, C("#dff6ff", a).toColor(), 0])))
def ringat(c, t, x, y, w, h, t0, t1, col): u = out(t, t0, .3) * clamp((t1 - t) / .14); c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 - 20 * (1 - u), y - h / 2 - 20 * (1 - u), w + 40 * (1 - u), h + 40 * (1 - u)), 34, 34, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=9 + 2 * math.sin(t * 6), Color4f=C(col, u))) if u > .01 else None
def sign(c, x, y, s, u, col, z=58, ink="#ffffff"):
    if u > .02: w = blob(s, 8, z)[1]; c.save(); c.translate(x, y); c.scale(u, u); rrect(c, -w / 2 - z * .52, -z * .8, w + z * 1.04, z * 1.6, z * .52, col, 1, .3); txt(c, s, 0, z * .03, z, ink); c.restore()
def red(c, a, col="#c8102a"): c.drawRect(skia.Rect.MakeXYWH(0, PY, W, PH), P(Color4f=C(col, clamp(a))))
def flash(c, t, t0, k=.06, col="#eafaff"): rect(c, 0, 0, 1080, 1000, col, math.exp(-(t - t0) / k)) if t >= t0 else None
