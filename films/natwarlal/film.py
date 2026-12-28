"""The Natwarlal film, scene by scene. Every move hangs on a spoken word: at(line, word) is when that word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--from s] [--to s] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import math, random, pathlib, sys, importlib.util
import script; ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(1, str(ROOT / "gold"))
from motion import *
WORLD.update(
    dusk=dict(bg=("#7a4a78", "#46284f", "#1c1030"), disc="#ffd9a0", small="#f6dfe6", big=("#fff4d8", "#ffd08a"), glow="#ffb14a", ring="#f3c878"),
    teal=dict(bg=("#1f8a86", "#0d5054", "#04262b"), disc="#f8e6bf", small="#d6f0ec", big=("#fff4d8", "#ffd98a"), glow="#ffb14a", ring="#f3c878"),
    paper=dict(bg=("#fbeed2", "#f0d8a8", "#cda569"), disc="#1f6f70", small="#3d2418", big=("#b3231f", "#6a0d14"), glow="#ffb054", ring="#1f6f70"),
    saffron=dict(bg=("#ffbd55", "#f08c1c", "#a94e06"), disc="#6e1430", small="#4a1a10", big=("#6e1430", "#3a0616"), glow="#fff2c0", ring="#6e1430"),
    brick=dict(bg=("#d4502e", "#9c2a12", "#520f06"), disc="#ffe3b0", small="#ffe9cf", big=("#fff8ea", "#ffdf9f"), glow="#fff2c0", ring="#ffe3b0"),
    steel=dict(bg=("#4a5a70", "#263344", "#0d141e"), disc="#f1dba4", small="#d8e2ee", big=("#fff4d8", "#ffd98a"), glow="#ffb14a", ring="#f3c878"),
    khaki=dict(bg=("#3a6b9a", "#1a3c64", "#081a30"), disc="#f8e6bf", small="#d8e6f4", big=("#fff4d8", "#ffd98a"), glow="#ffb14a", ring="#f3c878"))
INK, RED, BUTTER = "#2a1216", "#d3202f", "#fff6e2"
smooth = lambda u: u * u * (3 - 2 * u)
def says(c, w, t, small_, big, y=335, size=230, t1=1e9, lit=False, after=None): d = max(190, size * .74 + 48); small(c, w, t, small_, y, 84, t1=t1); line(c, w, t, big, y + d, size=size, t1=t1, lit=lit); small(c, w, t, after, y + d + 112, 84, t1=t1) if after else None
def pool(c, x, y, w, a=.6, col="#b5742a"): c.save(); c.translate(x, y); c.scale(1, .24); c.drawCircle(0, 0, w, P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((0, 0), w, [C(col, a).toColor(), C(col, 0).toColor()]))); c.restore()
def burst(c, t, col, x=540, y=1130, n=18, a=.16):
    for i in range(n): q = i / n * 2 * math.pi + t * .25; p = skia.Path(); p.moveTo(x, y); p.lineTo(x + 1700 * math.cos(q), y + 1700 * math.sin(q)); p.lineTo(x + 1700 * math.cos(q + math.pi / n), y + 1700 * math.sin(q + math.pi / n)); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def person(c, x, y, w, hat="hat", a=1., rot=0., sq=1., lift=0., sh=.35):
    """him: a hat, dark glasses and a moustache, and nobody inside"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, sq); obj(c, "specs", 0, w * .30, w * .92, sh=sh, a=a); obj(c, hat, 0, -w * .30 - lift, w * (1.06 if hat == "hat" else 1.0 if hat == "officercap" else .92), sh=sh, a=a); c.restore()
def puff(c, t, t0, x, y, r=420, col="#fff2dc", n=26, seed=3):
    """a cloud of smoke, there and gone"""
    u = (t - t0) / .95
    if not 0 < u < 1: return
    R = random.Random(seed)
    for i in range(n): a, d, s = R.random() * 6.283, R.random() ** .6, R.uniform(.5, 1.1); k = 1 - (1 - u) ** 3; q = r * s * (.22 + .34 * k); c.drawCircle(x + math.cos(a) * d * r * (.25 + .95 * k), y + math.sin(a) * d * r * (.25 + .85 * k) - 120 * u, q, P(AntiAlias=True, Color4f=C(col, .55 * (1 - u) ** 1.3), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, q * .30)))
def ask(c, x, y, u, size=300, col="#ffc648"):
    if u > .02: b, w = blob("?", 8, size); c.save(); c.translate(x, y); c.scale(u, u); c.drawTextBlob(b, -w/2, size * .36, P(AntiAlias=True, Color4f=C(col))); c.restore()

# ---- the film-like shot ----
CINE = HERE / "cinema"; LAST = int((CUT(1, 9)) * 30) + 7
@functools.lru_cache(12)
def still_(n): f = CINE / f"{n:05d}.png"; return skia.Image.open(str(f)) if f.exists() else None
FALL = ((at(1, 7) - .32) * 30, (at(1, 7) + .50) * 30)       # while the board moves fast, show whole pictures: blending two would ghost
def film(c, f):
    f = clamp(f, 0, LAST); f = round(f) if FALL[0] < f < FALL[1] else f; i = int(f); A, B = still_(i), still_(min(LAST, i + 1)); r = skia.Rect.MakeWH(W, H)
    if A is None: background(c, "dusk", 0); return
    c.drawImageRect(A, r, SAMP)
    if B is not None and f - i > .03: c.drawImageRect(B, r, SAMP, P(Alphaf=f - i))
def topshade(c, a=.5): c.drawRect(skia.Rect.MakeWH(W, 860), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 860)], [skia.Color4f(.05, .0, .08, a).toColor(), skia.Color4f(.05, 0, .08, a * .6).toColor(), 0], [0, .6, 1])))
def cinema(c, t):
    film(c, t * 30); topshade(c); small(c, "night", t, ws(1, 0, 2), 215, 88); small(c, "night", t, ws(1, 2, 5), 315, 88); line(c, "night", t, ws(1, 5, 7), 540, size=230); line(c, "night", t, ws(1, 7, 9), 715, size=190, lit=True)
def ending(c, t):
    b = CUT(9, 5); m = LAST - 4; film(c, m - 6 + 6 * clamp((t - CUT(9)) / (b - CUT(9))) if t < b else m * (1 - inout(t, at(9, 8) - .10, DUR - at(9, 8) - .1))); topshade(c, .56); z = DUR - .2
    small(c, "night", t, ws(9, 0, 2), 260, 92, t1=b - .02); line(c, "night", t, ws(9, 2, 4), 460, size=230, t1=b - .02); line(c, "night", t, ws(9, 4, 5), 660, size=230, lit=True, t1=b - .02)
    small(c, "night", t, ws(9, 5, 6), 260, 92, t1=z); line(c, "night", t, ws(9, 6, 7), 430, size=220, t1=z); small(c, "night", t, ws(9, 7, 8), 550, 92, t1=z); line(c, "night", t, ws(9, 8, 9), 782, size=270, lit=True, t1=z)

# ---- scenes ----
def three(c, t):
    """one sale, two, three"""
    t0 = CUT(1, 9); hits = (at(1, 9) + .02, at(1, 12) + .02, at(1, 13) + .10); background(c, "dusk", t); disc(c, "dusk", t, t0 - .2, y=1140, r=430); c.save(); [shake(c, t, h, 15) for h in hits]; ground(c, 540, 1440, 960, .35); obj(c, "taj", 540, 1130, 1130, sh=.3)
    for (x, y, r, z), h in zip(((330, 1010, -13, 118), (760, 1130, 9, 118), (520, 1300, -5, 150)), hits): mark(c, x, y, "SOLD", t, h, r, z)
    c.restore(); z = CUT(1, 12); small(c, "dusk", t, ws(1, 9, 12), 420, 110, t1=z); line(c, "dusk", t, ws(1, 12, 14), 470, size=290, lit=True)
def name(c, t):
    t0, h = CUT(2), at(2, 1); background(c, "wine", t); disc(c, "wine", t, t0 - .15, y=1190, r=430); s = spring(t, t0 - .02, 1.7, .5); u = spring(t, h - .05, 2, .4); person(c, 540, 1210 + 500 * (1 - clamp(s)), 760, rot=3 * math.sin(t * 2.2), lift=120 * math.exp(-max(0, t - h) * 5) * abs(math.cos((t - h) * 9)) * (t > h)); z = CUT(2, 1); line(c, "wine", t, ws(2, 0, 1), 470, size=250, t1=z); line(c, "wine", t, ws(2, 1, 2), 470, size=230, lit=True); bubble(c, 540, 625, "asli naam Mithilesh Srivastava", spring(t, h + .22, 2, .6), BUTTER, "#7a1630", 52)
def cups(c, t):
    """find the coin: the oldest trick there is"""
    t0, k = CUT(2, 2), at(2, 3); background(c, "teal", t); glow_spot(c, 540, 1200, 760, "#ffd98a", .20); pool(c, 540, 1500, 760, .5, "#02191c"); X = [230, 540, 850]; order = [0, 1, 2]; T_ = max(.9, CUT(2, 6) - k); n = 4; q = clamp((t - k + .1) / T_) * n; swaps = [(0, 1), (1, 2), (0, 2), (0, 1)]; pos = [0., 1., 2.]; arc = [0., 0., 0.]
    for i, (a, b) in enumerate(swaps):
        u = smooth(clamp(q - i)); A, B = order.index(a), order.index(b)
        if u <= 0: break
        pos[A], pos[B] = mix(a, b, u), mix(b, a, u); arc[A], arc[B] = math.sin(u * math.pi), -math.sin(u * math.pi)
        if u >= 1: order[A], order[B] = b, a; arc[A] = arc[B] = 0
    lift = 330 * (1 - into(t, k - .42, .26)) * out(t, t0 - .05, .3) if t < k else 0
    for i in sorted(range(3), key=lambda i: arc[i]):
        x = mix(230, 850, pos[i] / 2); y = 1290 + 95 * arc[i]; z = 1 + .13 * arc[i]; s = spring(t, t0 - .1 + .06 * i, 2, .6)
        if i == 1: obj(c, "oldcoin/000", x, 1395 + 60 * arc[i], 210 * clamp(s), sh=.3) if lift > 20 else None
        obj(c, "cup", x, y - (lift if i == 1 else 0), 370 * z * s, sh=.32, rot=-9 * lift / 330 if i == 1 else 0)
    z = CUT(2, 3); line(c, "teal", t, ws(2, 2, 3), 470, size=250, t1=z); says(c, "teal", t, ws(2, 3, 5), ws(2, 5, 6), 300, 270, lit=True)
def roles(c, t):
    t0, a = CUT(2, 6), CUT(2, 9); background(c, "saffron", t); disc(c, "saffron", t, t0 - .15, y=1190, r=430); L = [("officercap", t0), ("hat", a), ("tophat", a + .42), ("officercap", a + .84), ("hat", a + 1.26), ("tophat", a + 1.68)]; i = max(j for j, x in enumerate(L) if x[1] <= t or j == 0); hat, h = L[i]; u = out(t, h, .20); person(c, 540, 1230, 760, hat, lift=230 * (1 - u) if i or t > t0 else 0, rot=2.5 * math.sin(t * 2.4)); z = a; says(c, "saffron", t, ws(2, 6, 7), ws(2, 7, 9), 280, 190, t1=z, after=None); says(c, "saffron", t, ws(2, 9, 10), ws(2, 10, 12), 280, 270, lit=True); bubble(c, 540, 1735, "Nakli pehchaan", spring(t, at(2, 8) - .1, 2, .55) * (t < z - .02), "#6e1430", BUTTER, 74, -3)
def shop(c, t):
    t0, g = CUT(3), at(3, 2); background(c, "paper", t); disc(c, "paper", t, t0 - .15, y=1150, r=440); s = spring(t, t0 - .04, 1.8, .55); u = into(t, CUT(3, 4) - .40, .5); ground(c, 540, 1480, 860 * (1 - u), .35); obj(c, "goods", 540 + 1200 * u, 1150 - 40 * math.sin(u * math.pi), 1010 * s, rot=8 * u, sh=.35, blur=10 * u); says(c, "paper", t, ws(3, 0, 2), ws(3, 2, 4), 290, 250)
def draft(c, x, y, w, rot=0.):
    """a made-up bank draft"""
    h = w * .50; c.save(); c.translate(x, y); c.rotate(rot); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2, -h/2, w, h), 14, 14); c.drawRRect(r.makeOffset(0, 18), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .36), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20))); c.drawRRect(r, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(-w/2, -h/2), (w/2, h/2)], [C(q).toColor() for q in ("#dcefe4", "#b9dccb", "#d8ecdf")]))); k = "#174a3c"; c.save(); c.clipRRect(r, True); [c.drawArc(skia.Rect.MakeXYWH(-w * .9 + i * 46, -h * .2, w * .8, h * 1.6), 200, 140, False, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=2.5, Color4f=C(k, .13))) for i in range(24)]; c.restore(); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2 + 16, -h/2 + 16, w - 32, h - 32), 8, 8), P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=4, Color4f=C(k, .75)))
    def put(s, X, Y, z, f=8, a=1.): b, q = blob(s, f, z); c.drawTextBlob(b, X, Y, P(AntiAlias=True, Color4f=C(k, a)))
    put("BANK DRAFT", -w * .45, -h * .27, w * .062); put("Pay", -w * .45, -h * .06, w * .042, 5); put("Rupees", -w * .45, h * .13, w * .042, 5); [c.drawLine(X, Y, X2, Y, P(AntiAlias=True, Color4f=C(k, .55), StrokeWidth=3)) for X, Y, X2 in ((-w * .36, -h * .05, w * .20), (-w * .29, h * .14, w * .20), (w * .14, h * .35, w * .44))]; q = skia.Rect.MakeXYWH(w * .23, -h * .12, w * .21, h * .20); c.drawRect(q, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=4, Color4f=C(k))); put("₹", w * .245, h * .035, w * .07); p = skia.Path(); p.moveTo(w * .16, h * .32); [p.quadTo(w * (.16 + .045 * i - .02), h * (.32 - .16 * (i % 2)), w * (.16 + .045 * i), h * (.32 - .02 * i)) for i in range(1, 6)]; c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=5, Color4f=C("#182a6e"))); c.restore()
def fake(c, t):
    t0, h = CUT(3, 4), at(3, 5) + .12; background(c, "brick", t); c.save(); shake(c, t, h, 18); s = out(t, t0 - .08, .45); draft(c, 540, 1140 + 700 * (1 - s), 940, -5 + 2 * math.sin(t * 2)); mark(c, 560, 1190, "NAKLI", t, h, -14, 200); c.restore(); line(c, "brick", t, ws(3, 4, 6), 460, size=220, lit=True); small(c, "brick", t, ws(3, 6, 7), 580, 92)
def gone(c, t):
    t0, h = CUT(3, 7), at(3, 8); background(c, "wine", t); disc(c, "wine", t, t0 - .15, y=1190, r=430); k = clamp((t - h) / .16); person(c, 540, 1210, 760 * (1 - .35 * k), a=1 - k, rot=2 * math.sin(t * 6)); puff(c, t, h - .06, 540, 1190, 470); z = CUT(3, 8); small(c, "wine", t, ws(3, 7, 8), 440, 130, t1=z); line(c, "wine", t, ws(3, 8, 9), 480, size=290, lit=True); ask(c, 540, 1190, spring(t, h + .42, 2, .5), 420, "#7a1630")
def police(c, t):
    t0 = CUT(4); background(c, "khaki", t); f = .5 + .5 * math.sin(t * 13); glow_spot(c, 60, 900, 900, "#ff2a2a", .34 * f); glow_spot(c, 1020, 900, 900, "#3a7bff", .50 * (1 - f)); X = [(200, 880), (540, 850), (880, 880), (350, 1180), (730, 1180), (200, 1480), (540, 1510), (880, 1480)]
    for i in range(8): s = spring(t, t0 - .10 + .07 * i, 2.2, .5); x, y = X[i]; obj(c, "policecap", x, y + 10 * math.sin(t * 5 + i), 400 * s, rot=3 * math.sin(t * 4 + i * 1.3), sh=.4)
    line(c, "khaki", t, ws(4, 0, 2), 460, size=230); small(c, "khaki", t, ws(4, 2, 5), 590, 96)
def cases(c, t):
    t0, z = CUT(4, 5), at(4, 8); background(c, "paper", t); disc(c, "paper", t, t0 - .15, y=1190, r=440); ground(c, 540, 1690, 820, .4); n = 11; R = random.Random(9); v = clamp((t - t0 + .08) / max(.5, z - t0 + .25))
    for i in range(n):                           # the pile grows
        u = clamp(v * n - i)
        if u > 0: obj(c, "casefile", 540 + R.uniform(-34, 34), 1600 - i * 82 - 420 * (1 - u) ** 2, 640, rot=R.uniform(-3.5, 3.5), a=min(1, u * 3), sh=.22, tint=("#7a3a1a", .02 + .06 * (i % 3)))
        else: R.uniform(0, 1); R.uniform(0, 1)
    line(c, "paper", t, ws(4, 5, 8), 440, size=300); small(c, "paper", t, ws(4, 8, 9), 555, 110)
def tally(c, t):
    """113 marks scratched on a cell wall"""
    t0, a, z = CUT(4, 9), at(4, 10), at(4, 13); background(c, "steel", t); u = clamp((t - a + .10) / max(.6, z - a + .30)); n = int(113 * (1 - (1 - u) ** 1.4) + .5); R = random.Random(12)
    for i in range(n):
        g, k = divmod(i, 5); col, row = g % 5, g // 5; x, y = 110 + col * 186, 780 + row * 188; j = lambda s=6: R.uniform(-s, s); q = [(x + k * 32 + j(), y + j(), x + k * 32 + j(), y + 128 + j())] if k < 4 else [(x - 20 + j(), y + 108 + j(), x + 118 + j(), y + 18 + j())]; [c.drawLine(*w, P(AntiAlias=True, Color4f=C("#f4ead6", .92), StrokeWidth=11, StrokeCap=P.kRound_Cap)) for w in q]
    y = CUT(4, 10); line(c, "steel", t, ws(4, 9, 10), 470, size=270, t1=y); says(c, "steel", t, [], ws(4, 10, 14), 220, 270, lit=True)
def jailopen(c, t):
    t0, o = CUT(5), at(5, 3) - .05; background(c, "steel", t); u = inout(t, o, .6); glow_spot(c, 540, 1200, 800, "#ffd98a", .10 + .26 * u); pushin(c, t, t0, .03); pool(c, 540, 1620, 700, .5, "#05080c"); obj(c, seq("jail", 16, u), 540, 1200, 1060, sh=.35); says(c, "steel", t, ws(5, 0, 1), ws(5, 1, 2), 260, 260, t1=CUT(5, 3)); small(c, "steel", t, ws(5, 2, 3), 600, 90, t1=CUT(5, 3)); line(c, "steel", t, ws(5, 3, 5), 440, size=220, lit=True); small(c, "steel", t, ws(5, 5, 6), 560, 92)
def shoe(c, x, y, r, side, a):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(side, 1); p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(-38, -92, 78, 118)); q = skia.Path(); q.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-27, 38, 56, 58), 24, 24)); [c.drawPath(w, P(AntiAlias=True, Color4f=C("#6a0d14", a))) for w in (p, q)]; c.restore()
def ran(c, t):
    """the same tracks, over and over, always leaving"""
    t0, b, h = CUT(5, 6), at(5, 7), at(5, 8); background(c, "paper", t); v = (t - t0 + .15) * 15
    for k in range(3):                           # three trails, one for every time the word is felt
        y0, sl = 1700 - k * 330, (-.30, .24, -.28)[k]; d = 1 if k % 2 == 0 else -1; ang = math.degrees(math.atan2(sl * 1, 1)) + 90
        for i in range(8):
            u = clamp(v - k * 5.5 - i)
            if u > 0: x = 540 + d * (-560 + i * 160); s = 1 if i % 2 else -1; shoe(c, x, y0 + sl * (i - 3.5) * 150 + s * 46, (ang if d > 0 else -ang), s, .92 * u)
    small(c, "paper", t, ws(5, 6, 7), 245, 92); line(c, "paper", t, ws(5, 7, 8), 460, size=230); line(c, "paper", t, ws(5, 8, 9), 655, size=210, lit=True)
def year(c, t):
    t0, m, h = CUT(6), CUT(6, 3), at(6, 6); background(c, "teal", t); disc(c, "teal", t, t0 - .15, y=1180, r=440); s = out(t, t0 - .05, .6); u = inout(t, h - .1, .35); ground(c, 540, 1600, 760, .4); obj(c, "wheelchair", 540 + 700 * (1 - s), 1200, 1010, sh=.35, tint=("#0a3a3e", .02 + .93 * (1 - u)), rot=.8 * math.sin(t * 2)); z = CUT(6, 6); line(c, "teal", t, ws(6, 0, 3), 470, size=330, t1=m, lit=True); says(c, "teal", t, ws(6, 3, 4), ws(6, 4, 6), 270, 290, t1=z); line(c, "teal", t, ws(6, 6, 7), 450, size=200); small(c, "teal", t, ws(6, 7, 8), 565, 92)
def platform(c, t):
    t0, p, h = CUT(6, 8), at(6, 10), at(6, 16); background(c, "khaki", t); f = .5 + .5 * math.sin(t * 11); glow_spot(c, 540, 900, 800, "#ffd98a", .16); s = out(t, t0 - .08, .5); obj(c, "station", 540, 1005 + 160 * (1 - s), 1180, sh=.3); ground(c, 540, 1730, 900, .45); k = clamp((t - h) / .16); q = max(0, t - h); obj(c, "wheelchair", 540 + 46 * out(t, h, .9), 1470, 640, sh=.35, rot=2.2 * math.exp(-q * 3) * math.sin(q * 16)); person(c, 522, 1185, 310, a=1 - k, rot=2 * math.sin(t * 3))
    for x, d in ((170, 0), (910, .12)): u = spring(t, p - .08 + d, 2, .55); j = abs(math.sin(q * 9)) * 60 * math.exp(-q * 2.2); obj(c, "policecap", x, 1330 - j, 330 * u, rot=(8 if x < 540 else -8) * math.exp(-q * 1.5) * math.sin(q * 14), sh=.4)
    puff(c, t, h - .06, 530, 1200, 330, seed=8); ask(c, 540, 1190, spring(t, h + .35, 2, .5), 250); z, y = CUT(6, 10), CUT(6, 13); line(c, "khaki", t, ws(6, 8, 10), 440, size=200, t1=z); line(c, "khaki", t, ws(6, 10, 11), 400, size=230, t1=y); small(c, "khaki", t, ws(6, 11, 13), 520, 96, t1=y); says(c, "khaki", t, ws(6, 13, 16), ws(6, 16), 280, 270, lit=True)
def twice(c, t):
    t0, d = CUT(7), at(7, 3); background(c, "wine", t); glow_spot(c, 540, 1150, 800, "#ff9c6a", .2); s, u = spring(t, t0 - .04, 1.7, .5), spring(t, d - .05, 1.9, .5); v = clamp(u, 0, 1.2)
    for i, x in ((0, mix(540, 285, v)), (1, 795)):
        k = s if i == 0 else u; w = mix(860, 610, v) if i == 0 else 610
        if k > .02: c.save(); c.translate(x, 860); c.rotate((3 * (1 - s) if i == 0 else 9 * (1 - u)) + 1.2 * math.sin(t * 2 + i)); obj(c, "garland", 0, 340, w * k, sh=.4); c.save(); c.translate(0, 340 + w * k * .015); person(c, 0, w * .01, w * .27 * k, sh=0, a=.0); c.restore(); c.restore()
    z = CUT(7, 3); says(c, "wine", t, ws(7, 0, 1), ws(7, 1, 2), 280, 270, t1=z); small(c, "wine", t, ws(7, 2, 3), 640, 92, t1=z); line(c, "wine", t, ws(7, 3, 5), 480, size=290, lit=True)
def deaths(c, t):
    t0, m = CUT(7, 5), CUT(7, 11); background(c, "wine", t); glow_spot(c, mix(285, 795, inout(t, m - .1, .4)), 1200, 620, "#ffb06a", .42)
    for i, (x, yr, who, a) in enumerate(((285, "1996", "BHAI", at(7, 7)), (795, "2009", "VAKEEL", at(7, 13)))):
        on = (t < m) if i == 0 else (t >= m); c.save(); c.translate(x, 860); c.rotate(1.2 * math.sin(t * 2 + i)); k = 1.05 if on else .97; obj(c, "garland", 0, 340, 610 * k, sh=.4, tint=("#1a0410", .02 if on else .38 if t > a or i else .02)); u = spring(t, a - .05, 2, .5)
        if u > .02: b, w = blob(yr, 8, 112); c.save(); c.translate(0, 484); c.scale(u, u); c.drawTextBlob(b, -w/2, 40, P(AntiAlias=True, Color4f=C("#7a1630"))); c.restore()
        c.restore(); bubble(c, x, 1600, who, spring(t, (t0 if i == 0 else m) + .02, 2, .55), BUTTER, "#7a1630", 70)
    says(c, "wine", t, ws(7, 5, 7), ws(7, 7, 10), 280, 290, t1=CUT(7, 11)); small(c, "wine", t, ws(7, 10, 11), 640, 92, t1=CUT(7, 11)); says(c, "wine", t, ws(7, 11, 13), ws(7, 13, 16), 280, 290, lit=True); small(c, "wine", t, ws(7, 16), 640, 92)
def who(c, t):
    t0, k = CUT(8), CUT(8, 3); background(c, "dusk", t); disc(c, "dusk", t, t0 - .2, y=1160, r=430); pushin(c, t, t0, .02); ground(c, 540, 1460, 960, .35); obj(c, "taj", 540, 1150, 1130, sh=.3); s = spring(t, t0 + .15, 1.5, .3); c.save(); c.translate(760, 1220); c.rotate(-6 + 40 * (1 - clamp(s, 0, 1.3)) + 1.5 * math.sin(t * 2.4)); obj(c, "soldboard", 0, 170, 470 * clamp(s * 1.4), sh=.4); c.restore(); line(c, "dusk", t, ws(8, 0, 1), 260, 5, 92, t1=k); line(c, "dusk", t, ws(8, 1, 3), 460, size=230, t1=k); z = CUT(8, 5); line(c, "dusk", t, ws(8, 3, 4), 380, size=230, t1=z, lit=True); line(c, "dusk", t, ws(8, 4, 5), 550, size=170, t1=z); line(c, "dusk", t, ws(8, 5, 6), 380, size=230, lit=True); line(c, "dusk", t, ws(8, 6, 7), 550, size=170)
def noproof(c, t):
    t0, n = CUT(8, 7), at(8, 10); background(c, "teal", t); s = out(t, t0 - .05, .5); c.save(); c.translate(540, 1200 + 420 * (1 - s)); c.rotate(-3); obj(c, "ledger", 0, 0, 1090, sh=.4); ink = lambda q: P(AntiAlias=True, Color4f=C("#3a1a12", q))
    def put(s_, x, y, z, a=1.): q, w = blob(s_, 8, z); c.drawTextBlob(q, x - w/2, y, ink(a))
    put("TAJ MAHAL", -228, -130, 66); [(put(q, -228, y, 50, .85), c.drawLine(66, y + 6, 390, y + 6, P(AntiAlias=True, Color4f=C("#3a1a12", .30), StrokeWidth=3))) for q, y in (("Kisne khareeda", -30), ("Kab", 60), ("Kitne mein", 150))]; u = spring(t, n - .05, 2, .5)
    [(lambda b, w: (c.save(), c.translate(228, y), c.scale(u, u), c.drawTextBlob(b, -w/2, 0, P(AntiAlias=True, Color4f=C("#b01020"))), c.restore()))(*blob("?", 8, 92)) for y in (-4, 86, 176)] if u > .02 else None
    c.restore(); k = clamp((t - t0) / max(.5, n - t0 + .4)); x, y = 760 + 60 * math.sin(k * 6), mix(1080, 1360, k); c.drawCircle(x, y, 118, P(AntiAlias=True, Color4f=C("#ffffff", .22))); obj(c, "lens", x + .15 * 570, y + .17 * 570, 570, sh=.35); z = CUT(8, 9); says(c, "teal", t, ws(8, 7, 8), ws(8, 8, 9), 280, 260, t1=z); says(c, "teal", t, ws(8, 9, 10), ws(8, 10, 12), 280, 230)

SC = [(0, "cut", cinema), (CUT(1, 9), "grow", three), (CUT(2), "grow", name), (CUT(2, 2), "left", cups), (CUT(2, 6), "grow", roles), (CUT(3), "up", shop), (CUT(3, 4), "left", fake), (CUT(3, 7), "grow", gone), (CUT(4), "zoom", police), (CUT(4, 5), "up", cases), (CUT(4, 9), "chalk", tally), (CUT(5), "grow", jailopen), (CUT(5, 6), "zoom", ran), (CUT(6), "grow", year), (CUT(6, 8), "left", platform), (CUT(7), "grow", twice), (CUT(7, 5), "cut", deaths), (CUT(8), "grow", who), (CUT(8, 7), "up", noproof), (CUT(9), "zoom", ending)]
if __name__ == "__main__": run(SC)
