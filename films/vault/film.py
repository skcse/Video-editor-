"""The temple-vault film, scene by scene. Every move hangs on a spoken word: at(line, word) is when that word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--from s] [--to s] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import math, random, pathlib, sys
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
from motion import *
WORLD.update(
    peacock=dict(bg=("#17798a", "#0a4452", "#031f28"), disc="#f6e3b8", small="#d5edf0", big=("#fff4d8", "#ffd98a"), glow="#ffb14a", ring="#f3c878"),
    sand=dict(bg=("#fbeed2", "#efd5a2", "#cfa566"), disc="#7a1f22", small="#3d2418", big=("#a3201f", "#5e0d14"), glow="#ffb054", ring="#7a1f22"),
    marigold=dict(bg=("#ffc65a", "#f39a1d", "#b35c06"), disc="#7a1524", small="#4a1a10", big=("#7a1524", "#40060f"), glow="#fff2c0", ring="#7a1524"),
    rust=dict(bg=("#d9582c", "#a5310f", "#5c1404"), disc="#ffe3b0", small="#ffe9cf", big=("#fff8ea", "#ffdf9f"), glow="#fff2c0", ring="#ffe3b0"),
    leaf=dict(bg=("#1f6b4a", "#0c3d2a", "#041c13"), disc="#f1dba4", small="#d8ecd9", big=("#fff4d8", "#ffd98a"), glow="#ffb14a", ring="#f3c878"))
INK, RED, BUTTER = "#2a1216", "#d3202f", "#fff6e2"
def says(c, w, t, small_, big, y=335, size=230, t1=1e9, lit=False, after=None):
    """small words above, big words below, and maybe small words under those"""
    d = max(190, size * .74 + 48); small(c, w, t, small_, y, 84, t1=t1); line(c, w, t, big, y + d, size=size, t1=t1, lit=lit); small(c, w, t, after, y + d + 112, 84, t1=t1) if after else None
def cross(c, t, t0, x=540, y=1130, r=210):
    if t > t0: k = out(t, t0, .25); [c.drawLine(x - q * r * k, y - r * k, x + q * r * k, y + r * k, P(AntiAlias=True, Color4f=C(RED), StrokeWidth=r * .3, StrokeCap=P.kRound_Cap)) for q in (-1, 1)]
def pool(c, x, y, w, a=.6, col="#b5742a"): c.save(); c.translate(x, y); c.scale(1, .24); c.drawCircle(0, 0, w, P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((0, 0), w, [C(col, a).toColor(), C(col, 0).toColor()]))); c.restore()
def note(c, x, y, w, val, cols, rot=0., a=1.):
    """a made-up banknote with its value on it"""
    if a <= 0: return
    h = w * .46; c.save(); c.translate(x, y); c.rotate(rot); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2, -h/2, w, h), 14, 14); c.drawRRect(r.makeOffset(0, 16), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .34 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))); c.drawRRect(r, P(AntiAlias=True, Alphaf=a, Shader=skia.GradientShader.MakeLinear([(-w/2, -h/2), (w/2, h/2)], [C(q).toColor() for q in (cols[0], cols[1], cols[0])]))); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2 + 16, -h/2 + 16, w - 32, h - 32), 8, 8), P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=5, Color4f=C(cols[2], a * .8))); c.drawCircle(w * .27, 0, h * .30, P(AntiAlias=True, Color4f=C(BUTTER, a * .85)))
    for i in range(16): q = i * math.pi / 8; c.drawLine(w * .27 + h * .14 * math.cos(q), h * .14 * math.sin(q), w * .27 + h * .25 * math.cos(q), h * .25 * math.sin(q), P(AntiAlias=True, Color4f=C(cols[2], a * .7), StrokeWidth=5))
    b, bw = blob(val, 8, h * .52); c.drawTextBlob(b, -w * .15 - bw/2, h * .19, P(AntiAlias=True, Color4f=C(cols[2], a))); c.restore()

# ---- the film-like shots ----
CINE = HERE / "cinema"; E1, E2, E3 = (round(CUT(1, 6) * 30), round(CUT(1, 11) * 30), int(CUT(2) * 30) + 7)
@functools.lru_cache(12)
def still_(n): f = CINE / f"{n:05d}.png"; return skia.Image.open(str(f)) if f.exists() else None
def film(c, f, a, b):
    """shows picture number f (may be between two) of the shot a..b"""
    f = clamp(f, a, b); i = int(f); A, B = still_(i), still_(min(b, i + 1)); r = skia.Rect.MakeWH(W, H)
    if A is None: background(c, "night", 0); return
    c.drawImageRect(A, r, SAMP)
    if B is not None and f - i > .03: c.drawImageRect(B, r, SAMP, P(Alphaf=f - i))
def ray(c, t, a=1.):
    """dusty light falling on the empty chest"""
    p = skia.Path(); p.moveTo(60, -40); p.lineTo(300, -40); p.lineTo(960, 1450); p.lineTo(330, 1500); p.close(); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(150, 0), (640, 1480)], [C("#bcd4f4", .30 * a).toColor(), C("#bcd4f4", .05 * a).toColor()]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 46), BlendMode=skia.BlendMode.kScreen)); R = random.Random(5)
    for i in range(46): u = R.random(); x = mix(160, 640, u) + (R.random() - .5) * mix(200, 560, u) + 18 * math.sin(t * .7 + i); y = (u * 1450 + t * (8 + 14 * R.random())) % 1480; c.drawCircle(x, y, 2 + 4 * R.random(), P(AntiAlias=True, Color4f=C("#dbe8fb", .35 * a * (.5 + .5 * math.sin(t * 2 + i))), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2)))
def topshade(c, a=.62): c.drawRect(skia.Rect.MakeWH(W, 860), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 860)], [skia.Color4f(0, 0, 0, a).toColor(), skia.Color4f(0, 0, 0, a * .75).toColor(), 0], [0, .55, 1])))
def cinema(c, t):
    a, b = CUT(1, 6), CUT(1, 11); n = t * 30
    if t < a: film(c, n, 0, E1 - 1)
    elif t < b: film(c, n, E1, E2 - 1)
    else: film(c, n, E2, E3); ray(c, t)
    topshade(c, .62 if t < a else .72)
    small(c, "night", t, ws(1, 0, 1), 300, 92, t1=a - .03); line(c, "night", t, ws(1, 1, 2), 480, size=215, lit=True, t1=a - .03); line(c, "night", t, ws(1, 2, 6), 625, size=120, t1=a - .03)
    small(c, "night", t, ws(1, 6, 7), 270, 92, t1=b - .03); line(c, "night", t, ws(1, 7, 9), 430, size=190, t1=b - .03); line(c, "night", t, ws(1, 9, 11), 640, size=240, lit=True, t1=b - .03)
    small(c, "night", t, ws(1, 11, 13), 330, 92); line(c, "night", t, ws(1, 13), 540, size=220, col=("#f2f6fb", "#9fb4cc"))
def ending(c, t):
    b, e, f = CUT(9, 5), CUT(9, 8), CUT(9, 11)
    if t < b: film(c, (t - CUT(9)) * 30 / max(1, (b - CUT(9)) * 30 / E1), 0, E1 - 1)
    elif t < e: film(c, E1 + (t - b) * 30, E1, E2 - 1)
    elif t < f: film(c, E2 + (t - e) * 30, E2, E3); ray(c, t)
    else: film(c, (E1 - 1) * (1 - inout(t, f, DUR - f - .05)), 0, E1 - 1)
    topshade(c, .62 if t < b or t > f else .72)
    small(c, "night", t, ws(9, 0, 3), 320, 92, t1=b - .03); line(c, "night", t, ws(9, 3, 5), 530, size=240, t1=b - .03); small(c, "night", t, ws(9, 5, 6), 300, 92, t1=e - .03); line(c, "night", t, ws(9, 6, 8), 500, size=210, lit=True, t1=e - .03)
    small(c, "night", t, ws(9, 8, 9), 300, 92, t1=f - .03); line(c, "night", t, ws(9, 9, 11), 500, size=190, col=("#f2f6fb", "#9fb4cc"), t1=f - .03); z = DUR - .22; small(c, "night", t, ws(9, 11, 14), 300, 96, t1=z); line(c, "night", t, ws(9, 14), 520, size=270, lit=True, t1=z)
    if t < z + .2: bubble(c, 540, 1620, "Haan ya na?", spring(t, end(9) + .12, 2, .5) * (1 - clamp((t - z) / .18)), "#c21f3a", BUTTER, 92, -3)

# ---- scenes ----
def temple(c, t):
    t0 = CUT(2); background(c, "marigold", t); pushin(c, t, t0, .022); disc(c, "marigold", t, t0 - .2, y=1180, r=440, col="#7a1524"); s = out(t, t0 - .1, .7); ground(c, 540, 1620, 760, .3); obj(c, "tower", 540, 1205 + 260 * (1 - s), 1130, sh=.3)
    small(c, "marigold", t, ws(2, 0, 2), 290, 92); line(c, "marigold", t, ws(2, 2, 3), 440, size=170); small(c, "marigold", t, ws(2, 3, 4), 545, 88)
def court(c, t):
    t0, h = CUT(2, 4), at(2, 9); background(c, "wine", t); c.save(); shake(c, t, h, 20); disc(c, "wine", t, t0 - .15, y=1160, r=400); pool(c, 540, 1530, 520, .5, "#000000"); obj(c, "block", 440, 1400, 640 * spring(t, t0 - .05, 2, .6), sh=.35); lift = 1 - into(t, h - .20, .20) if t < h else .22 * math.exp(-(t - h) * 9) * abs(math.sin((t - h) * 22)); s = out(t, t0, .4); c.save(); c.translate(960, 1290); c.rotate(mix(4, 52, lift * s)); obj(c, "gavel", -300, -10, 860, sh=.3); c.restore()
    k = out(t, h, .4)
    if 0 < k < 1: [c.drawLine(420 + 300 * math.cos(q), 1290 + 110 * math.sin(q), 420 + (300 + 190 * k) * math.cos(q), 1290 + (110 + 130 * k) * math.sin(q), P(AntiAlias=True, Color4f=C("#ffd98a", 1 - k), StrokeWidth=12, StrokeCap=P.kRound_Cap)) for q in [math.pi + i * math.pi / 8 for i in range(9)]]
    c.restore(); z = CUT(2, 8); line(c, "wine", t, ws(2, 4, 7), 480, size=330, lit=True, t1=z); small(c, "wine", t, ws(2, 7, 8), 600, 92, t1=z); line(c, "wine", t, ws(2, 8, 10), 420, size=190); small(c, "wine", t, ws(2, 10, 13), 540, 92)
def opens(c, t):
    t0, o = CUT(2, 13), at(2, 14) - .06; background(c, "night", t); u = inout(t, o, .55); glow_spot(c, 540, 1230, 820, "#ffb54a", .10 + .40 * u); pushin(c, t, t0, .05); pool(c, 540, 1640, 700, .3 + .5 * u, "#e08a24"); obj(c, seq("door", 20, u), 540, 1235, 1090, sh=.3)
    if u > .3: R = random.Random(8); [c.drawCircle(540 + (R.random() - .5) * 760 * (t - o) ** .5, 1330 - 700 * R.random() * (t - o), 3 + 5 * R.random(), P(AntiAlias=True, Color4f=C("#ffd98a", .8 * clamp(1.4 - (t - o)) * R.random()), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2))) for _ in range(50)]
    line(c, "night", t, ws(2, 13, 14), 390, size=200); line(c, "night", t, ws(2, 14), 600, size=210, lit=True)
def rain(c, t, t0, n=26, seed=2, y1=1700):
    """gold coins falling through the picture"""
    R = random.Random(seed)
    for i in range(n):
        d, x, z, v = R.random() * .9, R.random() * 1000 + 40, R.random(), .8 + .7 * R.random(); u = (t - t0 - d) * v
        if 0 < u < 1.3: obj(c, seq("oldcoin", 24, (u * 1.4 + i * .13) % 1), x, mix(-150, y1, u * u * .75 + u * .3), mix(70, 170, z), rot=40 * math.sin(i + u * 3), sh=0, a=clamp((1.3 - u) * 5), blur=7 if z > .86 else 0)
def coins(c, t):
    t0, h = CUT(3), at(3, 1); background(c, "peacock", t); disc(c, "peacock", t, t0 - .15, y=1150, r=430); s = spring(t, h - .10, 1.8, .55); ground(c, 540, 1520, 900 * clamp(s), .4)
    if t < h: w = math.sin(t * 5); b, bw = blob("?", 8, 620); c.save(); c.translate(540, 1150); c.rotate(5 * w); c.drawTextBlob(b, -bw/2, 220, P(AntiAlias=True, Color4f=C("#0a4452", clamp((h - t) * 9)))); c.restore()
    rain(c, t, h - .35); obj(c, "coinpot", 540, 1180, 1150 * s, sh=.3); line(c, "peacock", t, ws(3, 0, 1), 470, size=290, t1=CUT(3, 1)); says(c, "peacock", t, ws(3, 1, 3), ws(3, 3, 4), 300, 300)
def jewels(c, t):
    t0 = CUT(3, 4); background(c, "wine", t); glow_spot(c, 540, 1130, 780, "#ff9c6a", .26); s = spring(t, t0 - .04, 1.5, .4); c.save(); c.translate(540, 560); c.rotate(7 * (1 - s) + 1.8 * math.sin(t * 2.2)); obj(c, "necklace", 0, 600, 1230 * (1 + .03 * (t - t0)), sh=.4); c.restore(); R = random.Random(3)
    for i in range(12):                          # small glints, one after another
        q = (t - t0) * 1.6 - i * .16; x, y = 540 + (R.random() - .5) * 640, 900 + R.random() * 640
        if 0 < q < .5: k = math.sin(q * 2 * math.pi) * 46; [c.drawLine(x - dx * k, y - dy * k, x + dx * k, y + dy * k, P(AntiAlias=True, Color4f=C("#fff6dc", .95), StrokeWidth=5, StrokeCap=P.kRound_Cap)) for dx, dy in ((1, 0), (0, 1))]
    line(c, "wine", t, ws(3, 4, 5), 440, size=230, lit=True)
LINK = 410.                                      # height of the piece of chain that repeats, on screen
def longchain(c, t):
    t0, h, z = CUT(3, 5), at(3, 6), at(3, 11); background(c, "leaf", t); u = inout(t, t0 - .1, max(1.2, z - t0 + .25)); ft = 18 * u; run_ = 205.; y0 = 1180 - ft * run_; c.saveLayer(skia.Rect.MakeWH(W, H)); c.clipRect(skia.Rect.MakeLTRB(0, 700, W, H)); im = image("chain/000"); w = im.width(); q = LINK; src = skia.Rect.MakeXYWH(w * .25, w / 3, w * .5, w / 3)
    for i in range(int((680 - y0) // q) - 1, int((H - y0) // q) + 2):
        y = y0 + i * q
        if i < 0 or i * q > 18 * run_ - 1: continue
        r = skia.Rect.MakeXYWH(330 - q * .75, y, q * 1.5, q + 1); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, y0 + 18 * run_)); c.drawImageRect(im, src, r, SAMP, P(AntiAlias=True)); c.restore()
    obj(c, "oldcoin/000", 330, y0 + 18 * run_ + 40, 250, rot=5 * math.sin(t * 5), sh=0) if y0 + 18 * run_ < H + 200 else None
    x = 640; c.drawLine(x, max(700, y0), x, min(H, y0 + 18 * run_), P(AntiAlias=True, Color4f=C("#ffd98a"), StrokeWidth=7))
    for i in range(0, 37):
        y = y0 + i * run_ / 2; big = i % 2 == 0
        if 690 < y < H + 40:
            c.drawLine(x, y, x + (86 if big else 44), y, P(AntiAlias=True, Color4f=C("#ffd98a"), StrokeWidth=7))
            if big: b, bw = blob(f"{i // 2}", 8, 96 if i < 36 else 150); c.drawTextBlob(b, x + 112, y + 34, P(AntiAlias=True, Color4f=C(BUTTER if i < 36 else "#ffc648")))
    c.drawRect(skia.Rect.MakeLTRB(0, 700, W, H), P(BlendMode=skia.BlendMode.kDstIn, Shader=skia.GradientShader.MakeLinear([(0, 700), (0, 900)], [0, 0xFFFFFFFF]))); c.restore()
    small(c, "leaf", t, ws(3, 5, 6), 225, 84, t1=CUT(3, 9)); line(c, "leaf", t, ws(3, 6, 8), 465, size=240, t1=CUT(3, 9)); small(c, "leaf", t, ws(3, 8, 9), 575, 84, t1=CUT(3, 9)); says(c, "leaf", t, ws(3, 9, 11), ws(3, 11), 280, 280, lit=True)
def lakh(c, t):
    t0, a, z = CUT(4), at(4, 1), at(4, 3); background(c, "marigold", t); s = spring(t, t0 - .02, 1.8, .55); disc(c, "marigold", t, t0 - .15, y=1130, r=390, col="#ffe6ae"); obj(c, seq("oldcoin", 24, .5 - .5 * math.cos((t - t0) * 2.4)), 540, 1130, 680 * s, sh=.35); n = int(clamp((t - a + .05) / max(.35, z - a + .1)) * 12); d = "1" + "0" * n; g = [d[-3:]]; r = d[:-3]
    while r: g.insert(0, r[-2:]); r = r[:-2]
    if t > a - .05: b, w = blob("₹" + ",".join(g), 8, 116); k = 1 + .10 * math.exp(-max(0, t - z - .1) * 7) * (t > z + .1); c.save(); c.translate(540, 1610); c.scale(k * min(1, 980 / w), k * min(1, 980 / w)); c.drawTextBlob(b, -w/2, 40, P(AntiAlias=True, Color4f=C("#7a1524"))); c.restore()
    line(c, "marigold", t, ws(4, 0, 1), 455, size=250, t1=CUT(4, 1)); line(c, "marigold", t, ws(4, 1, 4), 455, size=230); bubble(c, 540, 625, "Sirf andaza, sarkari ginti nahi", spring(t, t0 + .45, 2, .6), "#7a1524", BUTTER, 56)
def share(c, t):
    t0, a, h = CUT(4, 4), at(4, 7), at(4, 9); background(c, "sand", t); R = random.Random(1); g = into(t, h - .25, .3)
    if g < 1:                                    # one coin becomes a field of little ones, a share for everybody
        u = out(t, a - .1, .6); S0 = [(x, y) for y in range(9) for x in range(7)]
        for i, (x, y) in enumerate(S0): X, Y = 120 + x * 140, 765 + y * 124; e = clamp(u * 1.5 - .5 * R.random()); obj(c, "oldcoin/000", mix(540, X, e), mix(1130, Y, e) + 900 * g * (.4 + R.random()), mix(560 if i == 31 else 90, 112, e), sh=.25 if e > .5 or i == 31 else 0, a=1 if i == 31 else clamp(e * 5))
    for i, (v, cols, x, y, r) in enumerate((("₹100", ("#b9a3d8", "#8f74bd", "#38215e"), 330, 1390, -12), ("₹100", ("#b9a3d8", "#8f74bd", "#38215e"), 750, 1420, 9), ("₹500", ("#c9c2b2", "#a49b86", "#3b3426"), 540, 1040, -4))): s = spring(t, h - .12 + i * .10, 1.8, .5); note(c, mix(540, x, s), mix(2100, y, s), 720 if i == 2 else 600, v, cols, r + 20 * (1 - s) + 1.2 * math.sin(t * 2 + i))
    z = CUT(4, 8); says(c, "sand", t, ws(4, 4, 5), ws(4, 5, 6), 290, 260, t1=z, after=ws(4, 6, 8)); small(c, "sand", t, ws(4, 8, 9), 225, 88); line(c, "sand", t, ws(4, 9, 11), 540, size=330, lit=True); small(c, "sand", t, ws(4, 11), 665, 92)
def sixdoors(c, t):
    t0, b = CUT(5), at(5, 5) - .06; background(c, "night", t); u = inout(t, b, .5); X, Y = (205, 540, 875), (960, 1430); fx, fy = X[1], Y[0]; z = mix(1, 2.75, u); c.save(); c.translate(540, 1150); c.scale(z, z); c.translate(-mix(540, fx, u), -mix(1150, fy, u))
    for i in range(6):
        x, y = X[i % 3], Y[i // 3]; o = 0 if i == 1 else inout(t, t0 - .08 + .07 * i, .4); a = 1 if i == 1 else 1 - .8 * u; glow_spot(c, x, y + 20, 210, "#ffb54a", .42 * o * a) if o else None; obj(c, seq("door", 20, o), x, y, 400, a=a, sh=.2, tint=("#000000", .02 + .25 * (i == 1) * (1 - u)))
        q, w = blob("ABCDEF"[i], 8, 62); c.drawCircle(x, y + 226, 44, P(AntiAlias=True, Color4f=C("#ffc648" if i != 1 else RED, a))); c.drawTextBlob(q, x - w/2, y + 248, P(AntiAlias=True, Color4f=C(INK if i != 1 else BUTTER, a)))
    c.restore(); k = CUT(5, 5); says(c, "night", t, ws(5, 0, 1), ws(5, 1, 3), 270, 190, t1=k, after=ws(5, 3, 5)); line(c, "night", t, ws(5, 5, 7), 460, size=250, lit=True)
def jammed(c, t):
    t0, h = CUT(5, 7), at(5, 10); background(c, "rust", t); disc(c, "rust", t, t0 - .15, y=1160, r=450); q = sum(math.exp(-(t - x) * 11) * math.sin((t - x) * 70) for x in (at(5, 8), at(5, 9) + .12, h) if t > x); pushin(c, t, t0, .03); ground(c, 540, 1690, 900, .4); obj(c, "door/000", 540 + 13 * q, 1190, 1120 * spring(t, t0 - .04, 2.2, .7), rot=.5 * q, sh=.35); R = random.Random(6)
    for i in range(26): u = t - h - R.random() * .12; x = 540 + (R.random() - .5) * 560; c.drawCircle(x + (R.random() - .5) * 200 * u, 800 + 260 * R.random() + 900 * u * u, 4 + 8 * R.random(), P(AntiAlias=True, Color4f=C("#e8cfa6", .8 * clamp(1 - u * 1.3)))) if u > 0 else None
    says(c, "rust", t, ws(5, 7, 10), ws(5, 10, 11), 260, 270, lit=True)
def stopped(c, t):
    t0, k1, h = CUT(5, 11), at(5, 12), at(5, 18); background(c, "peacock", t); c.save(); shake(c, t, h, 24); disc(c, "peacock", t, t0 - .15, y=1170, r=400); q = math.exp(-max(0, t - k1) * 3) * math.sin((t - k1) * 34) * (k1 < t < h); ground(c, 540, 1580, 640, .4); obj(c, "padlock", 540, 1190, 860 * spring(t, t0 - .04, 2, .55), rot=9 * q, sh=.35)
    if t > h: k = out(t, h, .22); c.save(); c.translate(540, 1190); c.scale(mix(1.7, 1, k), mix(1.7, 1, k)); c.rotate(-9); p = [(330 * math.cos(math.pi / 8 + i * math.pi / 4), 330 * math.sin(math.pi / 8 + i * math.pi / 4)) for i in range(8)]; s = skia.Path(); s.addPoly([skia.Point(*x) for x in p], True); c.drawPath(s, P(AntiAlias=True, Alphaf=k, Color4f=C("#c4101f", k))); c.drawPath(s, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=20, Color4f=C(BUTTER, k))); b, w = blob("STOP", 8, 210); c.drawTextBlob(b, -w/2, 76, P(AntiAlias=True, Color4f=C(BUTTER, k))); c.restore()
    c.restore(); z = CUT(5, 16); line(c, "peacock", t, ws(5, 11, 12), 420, size=230, t1=z); small(c, "peacock", t, ws(5, 12, 16), 545, 88, t1=z); says(c, "peacock", t, ws(5, 16, 18), ws(5, 18), 290, 230, lit=True)
def snake(c, t):
    t0 = CUT(6); background(c, "leaf", t); glow_spot(c, 540, 1000, 760, "#d9a441", .22); pushin(c, t, t0, .03); pool(c, 540, 1620, 560, .6, "#000000"); s = out(t, t0 - .1, .6); obj(c, "cobra", 540 + 12 * math.sin(t * 1.9), 1160 + 160 * (1 - s), 1080, rot=1.6 * math.sin(t * 1.9), sh=.4); bubble(c, 200, 850, "Kahani", spring(t, t0 + .15, 2, .55), BUTTER, "#0c3d2a", 62, -8)
    small(c, "leaf", t, ws(6, 0, 2), 280, 88); line(c, "leaf", t, ws(6, 2, 4), 465, size=200); small(c, "leaf", t, ws(6, 4, 6), 580, 88)
def mantra(c, t):
    t0, m = CUT(6, 6), at(6, 9); background(c, "night", t); f = 1 + .08 * math.sin(t * 17) + .05 * math.sin(t * 29); glow_spot(c, 540, 1010, 700 * f, "#ff9c2a", .50); pool(c, 540, 1640, 560, .7)
    for i in range(6):                           # the sound of a chant, spreading out
        u = (t - m) * .75 - i * .22
        if 0 < u < 1: c.drawCircle(540, 1000, 160 + 620 * u, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=9 * (1 - u) + 2, Color4f=C("#ffd98a", .75 * (1 - u))))
    pushin(c, t, t0, .03); obj(c, "oillamp", 540, 1170, 1030, sh=.3); [glow_spot(c, 540 + dx, 985, 110 * f, "#ffcf70", .55) for dx in (-176, -118, 0, 118, 176)]; small(c, "night", t, ws(6, 6, 9), 280, 88); line(c, "night", t, ws(6, 9, 10), 480, size=250, lit=True); small(c, "night", t, ws(6, 10, 12), 600, 88)
def noproof(c, t):
    t0, n = CUT(6, 12), at(6, 13); background(c, "sand", t); u = inout(t, n - .05, .45); c.drawCircle(540, 1150, 440, P(AntiAlias=True, Color4f=C("#ffffff", .5))); obj(c, "cobra", 540, 1160, 820, a=1 - .86 * u, sh=.3 * (1 - u), tint=("#7a5a3a", .02 + .7 * u)); k = clamp((t - t0) / max(.4, n - t0 + .3)); x, y = 540 + 210 * math.sin(k * 6.6), mix(900, 1340, k); c.drawCircle(x, y, 150, P(AntiAlias=True, Color4f=C("#ffffff", .30))); obj(c, "lens", x + .15 * 720, y + .17 * 720, 720, sh=.35); line(c, "sand", t, ws(6, 12, 13), 460, size=250, t1=CUT(6, 13)); line(c, "sand", t, ws(6, 13), 460, size=230)
def burst(c, t, col, x=540, y=1130, n=18, a=.16):
    for i in range(n): q = i / n * 2 * math.pi + t * .25; p = skia.Path(); p.moveTo(x, y); p.lineTo(x + 1700 * math.cos(q), y + 1700 * math.sin(q)); p.lineTo(x + 1700 * math.cos(q + math.pi / n), y + 1700 * math.sin(q + math.pi / n)); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def twist(c, t):
    t0, j = CUT(7), at(7, 2); background(c, "rust", t); burst(c, t, "#ffd98a"); c.save(); shake(c, t, j, 22); s = spring(t, j - .05, 1.8, .4); disc(c, "rust", t, t0 - .1, y=1180, r=400); ground(c, 540, 1590, 700, .4); obj(c, "door/000", 540, 1190, 900 * (1 + .10 * s * math.exp(-max(0, t - j) * 2)), sh=.35); c.restore(); says(c, "rust", t, ws(7, 0, 2), ws(7, 2, 3), 280, 290, lit=True); small(c, "rust", t, ws(7, 3, 4), 640, 96)
def record(c, t):
    t0, a, b = CUT(7, 4), at(7, 9), at(7, 11); background(c, "peacock", t); s = out(t, t0 - .05, .55); pushin(c, t, t0, .02); c.save(); c.translate(540, 1200 + 420 * (1 - s)); c.rotate(-3); obj(c, "ledger", 0, 0, 1090, sh=.4); ink = lambda q: P(AntiAlias=True, Color4f=C("#3a1a12", q))
    def put(s_, x, y, z, u, col="#3a1a12"):
        if u > 0: q, w = blob(s_, 8, z); c.save(); c.clipRect(skia.Rect.MakeLTRB(x - w/2 - 8, y - z, x - w/2 - 8 + (w + 16) * u, y + z * .3)); c.drawTextBlob(q, x - w/2, y, P(AntiAlias=True, Color4f=C(col))); c.restore()
    put("VAULT B", -228, -130, 78, out(t, t0 + .3, .5)); put("Temple record", -228, -50, 46, out(t, t0 + .55, .5), "#7a5040"); [c.drawLine(-390, y, -66, y, P(AntiAlias=True, Color4f=C("#3a1a12", .2), StrokeWidth=3)) for y in (10, 70, 130, 190)]; [c.drawLine(66, y, 390, y, P(AntiAlias=True, Color4f=C("#3a1a12", .2), StrokeWidth=3)) for y in (-90, 60, 190)]
    put("1990", 155, -110, 86, out(t, a, .3)); put("khula", 335, -110, 54, out(t, a + .22, .3), "#b01020"); put("2002", 155, 40, 86, out(t, b, .3)); put("khula", 335, 40, 54, out(t, b + .22, .3), "#b01020"); c.restore(); z = CUT(7, 9)
    says(c, "peacock", t, ws(7, 4, 6), ws(7, 6, 7), 270, 230, t1=z, after=ws(7, 7, 9)); says(c, "peacock", t, [], ws(7, 9, 11), 260, 190, t1=1e9, after=ws(7, 11, 13)); bubble(c, 540, 1690, "Vinod Rai, purane CAG", spring(t, at(7, 6) - .05, 2, .55), BUTTER, "#0a4452", 58)
def many(c, t):
    t0, k, z = CUT(7, 13), at(7, 14), at(7, 16); background(c, "night", t); L = max(.2, (z - t0) / 3); q = (t - t0 + .05) / L; u = inout(t, z - .08, .4) if t > z - .08 else math.sin(math.pi * (q % 1)) ** 2 * .75; glow_spot(c, 540, 1190, 860, "#ffb54a", .22); pool(c, 540, 1640, 700, .4, "#e08a24"); c.save(); shake(c, t, z, 16); obj(c, seq("doordark", 20, u), 540, 1190, 1120, sh=.3); c.restore(); q = spring(t, z + .1, 2, .5); b, bw = blob("?", 8, 300); c.save(); c.translate(540, 1240); c.scale(q, q); c.drawTextBlob(b, -bw/2, 108, P(AntiAlias=True, Color4f=C("#ffc648"))); c.restore()
    small(c, "night", t, ws(7, 13, 14), 235, 88, t1=CUT(7, 16)); line(c, "night", t, ws(7, 14, 16), 485, size=260, t1=CUT(7, 16)); line(c, "night", t, ws(7, 16, 18), 450, size=230, lit=True); small(c, "night", t, ws(7, 18), 565, 92)
def royal(c, t):
    t0, n = CUT(8), at(8, 2); background(c, "wine", t); disc(c, "wine", t, t0 - .15, y=1150, r=400); c.save(); shake(c, t, n, 24); q = math.exp(-max(0, t - n) * 3.5) * math.sin((t - n) * 22) * (t > n); ground(c, 540, 1530, 720, .4); obj(c, "crown", 540, 1150, 900 * spring(t, t0 - .04, 1.9, .5), rot=9 * q, sh=.35); c.restore(); z = CUT(8, 2); line(c, "wine", t, ws(8, 0, 1), 430, size=200, t1=z); small(c, "wine", t, ws(8, 1, 2), 550, 92, t1=z); line(c, "wine", t, ws(8, 2, 3), 490, size=340, lit=True)
def tworooms(c, t):
    t0, o = CUT(8, 3), at(8, 4); background(c, "marigold", t); s = out(t, t0 - .08, .55); w = 1120; y = 1160; ground(c, 540, 1500, 1000, .4); obj(c, "rooms", 540, y + 200 * (1 - s), w, sh=.35); u = out(t, o, .4); f = 1 + .06 * math.sin(t * 15); glow_spot(c, ROOM_L[0], ROOM_L[1], 260 * f, "#ffcf70", .55 * u); k = spring(t, at(8, 6), 2, .5)
    bubble(c, ROOM_L[0], y - 380, "Khula", spring(t, o + .1, 2, .5), "#1f7a4d", BUTTER, 74, -4); bubble(c, ROOM_R[0], y - 380, "Band", k, "#b01020", BUTTER, 74, 4)
    if k > .05: b, bw = blob("?", 8, 250); c.save(); c.translate(*ROOM_R); c.scale(k, k); c.drawTextBlob(b, -bw/2, 90, P(AntiAlias=True, Color4f=C("#ffc648"))); c.restore()
    small(c, "marigold", t, ws(8, 3, 4), 240, 88); line(c, "marigold", t, ws(8, 4, 5), 465, size=230); small(c, "marigold", t, ws(8, 5, 9), 585, 88)
ROOM_L, ROOM_R = (330, 1190), (770, 1190)

SC = [(0, "cut", cinema), (CUT(2), "grow", temple), (CUT(2, 4), "left", court), (CUT(2, 13), "zoom", opens), (CUT(3), "grow", coins), (CUT(3, 4), "up", jewels), (CUT(3, 5), "up", longchain), (CUT(4), "grow", lakh), (CUT(4, 4), "left", share), (CUT(5), "zoom", sixdoors), (CUT(5, 7), "grow", jammed), (CUT(5, 11), "left", stopped), (CUT(6), "chalk", snake), (CUT(6, 6), "zoom", mantra), (CUT(6, 12), "grow", noproof), (CUT(7), "grow", twist), (CUT(7, 4), "up", record), (CUT(7, 13), "zoom", many), (CUT(8), "grow", royal), (CUT(8, 3), "left", tworooms), (CUT(9), "zoom", ending)]
if __name__ == "__main__": run(SC)
