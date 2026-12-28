"""The 10,000 Bitcoin pizza film, scene by scene. Every move hangs on a spoken word: at(line, word) is when that word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--from s] [--to s] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import math, random, pathlib, sys
import script; ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(1, str(ROOT / "gold"))
from motion import *
WORLD.update(
    oven=dict(bg=("#5a2030", "#2e0e1a", "#12050a"), disc="#ffd9a0", small="#fbe6d2", big=("#fff4dc", "#ffcf7a"), glow="#ff8a2a", ring="#f3c878"),
    tomato=dict(bg=("#e04a2c", "#ac2412", "#560d06"), disc="#ffe3b0", small="#ffe9d6", big=("#fff8ea", "#ffe2a0"), glow="#fff2c0", ring="#ffe3b0"),
    cheese=dict(bg=("#ffd566", "#f5ac26", "#b06a08"), disc="#a8261a", small="#4a2010", big=("#8e1c10", "#560c06"), glow="#fff2c0", ring="#a8261a"),
    basil=dict(bg=("#3f8a3a", "#1c5424", "#082610"), disc="#fbe8b8", small="#e2f2d8", big=("#fff8e0", "#ffe08a"), glow="#ffc04a", ring="#f3c878"),
    dough=dict(bg=("#fdf0d8", "#f4dcb0", "#d4ac70"), disc="#d8432a", small="#43230f", big=("#b32a16", "#74140a"), glow="#ffb054", ring="#d8432a"),
    screen=dict(bg=("#2c5a8e", "#143256", "#061426"), disc="#f8e6bf", small="#d6e6f6", big=("#fff4d8", "#ffd98a"), glow="#ffb14a", ring="#f3c878"),
    grape=dict(bg=("#6a3a94", "#3a1a5a", "#180828"), disc="#ffe3b0", small="#ecdcfa", big=("#fff4d8", "#ffd08a"), glow="#ffb14a", ring="#f3c878"))
RED, BUTTER, INK = "#d3202f", "#fff6e2", "#560c06"
def says(c, w, t, small_, big, y=335, size=230, t1=1e9, lit=False, after=None): d = max(190, size * .74 + 48); small(c, w, t, small_, y, 84, t1=t1); line(c, w, t, big, y + d, size=size, t1=t1, lit=lit); small(c, w, t, after, y + d + 112, 84, t1=t1) if after else None
def loop(name, n, u): q = (u % 1) * n; i = int(q); return f"{name}/{i % n:03d}", f"{name}/{(i + 1) % n:03d}", q - i
def burst(c, t, col, x=540, y=1130, n=18, a=.16):
    for i in range(n): q = i / n * 2 * math.pi + t * .25; p = skia.Path(); p.moveTo(x, y); p.lineTo(x + 1700 * math.cos(q), y + 1700 * math.sin(q)); p.lineTo(x + 1700 * math.cos(q + math.pi / n), y + 1700 * math.sin(q + math.pi / n)); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def txt(c, s, x, y, z, col, a=1., k=1., f=8):
    if a > 0 and k > .02: b, w = blob(s, f, z); c.save(); c.translate(x, y); c.scale(k, k); c.drawTextBlob(b, -w/2, z * .36, P(AntiAlias=True, Color4f=C(col, a))); c.restore()
def coin(c, x, y, w, t=0., k=0., rot=0., **q): obj(c, loop("btc", 24, t * .55 + k), x, y, w, rot=rot, **q)

# ---- the film-like shot ----
CINE = HERE / "cinema"; RAIN = at(1, 2) + .12; LAST = int((at(1, 6) - .04) * 30) + 7
@functools.lru_cache(12)
def still_(n): f = CINE / f"{n:05d}.png"; return skia.Image.open(str(f)) if f.exists() else None
def film(c, f):
    f = clamp(f, 0, LAST); f = round(f) if RAIN * 30 < f else f; i = int(f); A, B = still_(i), still_(min(LAST, i + 1)); r = skia.Rect.MakeWH(W, H)      # whole pictures while the note falls, so nothing ghosts
    if A is None: background(c, "oven", 0); return
    c.drawImageRect(A, r, SAMP)
    if B is not None and f - i > .03: c.drawImageRect(B, r, SAMP, P(Alphaf=f - i))
def topshade(c, a=.42): c.drawRect(skia.Rect.MakeWH(W, 860), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 860)], [skia.Color4f(.05, .01, .03, a).toColor(), skia.Color4f(.05, .01, .03, a * .7).toColor(), 0], [0, .6, 1])))
def steam(c, t, a=1.):
    """soft wisps off the pizza"""
    for i in range(7):
        u = (t * .34 + i / 7) % 1; x = 540 + (i - 3) * 95 + 46 * math.sin(t * 1.1 + i * 2 + u * 4); y = 1330 - 520 * u; q = math.sin(math.pi * u) ** 1.4 * .085 * a; p = skia.Path(); p.moveTo(x, y + 150); p.cubicTo(x + 60, y + 60, x - 60, y - 40, x + 24, y - 170); c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=52 + 40 * u, StrokeCap=P.kRound_Cap, Color4f=C("#ffe9d0", q), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30)))
def cinema(c, t):
    film(c, t * 30); steam(c, t); topshade(c); a, b = CUT(1, 2), CUT(1, 3); line(c, "oven", t, ws(1, 0, 2), 430, size=280, t1=a, lit=True); line(c, "oven", t, ws(1, 2, 3), 430, size=290, t1=b); line(c, "oven", t, ws(1, 3, 5), 390, size=280); line(c, "oven", t, ws(1, 5, 6), 640, size=260, lit=True)
def ending(c, t):
    t0, b, z = CUT(9), CUT(9, 6), DUR - .2; m = LAST - 4; film(c, m * (1 - inout(t, b - .1, max(.6, DUR - b - .05)))); steam(c, t, .8); topshade(c, .5); small(c, "oven", t, ws(9, 0, 3), 260, 96, t1=b - .02); line(c, "oven", t, ws(9, 3, 4), 460, size=230, lit=True, t1=b - .02); small(c, "oven", t, ws(9, 4, 6), 580, 104, t1=b - .02); small(c, "oven", t, ws(9, 6, 8), 280, 104, t1=z); line(c, "oven", t, ws(9, 8), 510, size=260, lit=True, t1=z)

# ---- scenes ----
def fortune(c, t):
    t0, h = CUT(1, 6), at(1, 8); w = "cheese"; background(c, w, t); burst(c, t, "#fff2c0", 540, 1300, a=.22); disc(c, w, t, t0 - .15, y=1240, r=430); s = spring(t, t0 - .04, 1.6, .55); ground(c, 540, 1620, 980, .35); obj(c, "coinheap", 540, 1290, 1160 * s, sh=.35); z = CUT(1, 8); small(c, w, t, ws(1, 6, 8), 460, 120, t1=z)
    if t >= z: k = 1 + .10 * math.exp(-max(0, t - at(1, 11)) * 9) * (t > at(1, 11)); v = 4500 * out(t, h - .08, max(.5, at(1, 11) - h)); c.save(); c.translate(540, 400); c.scale(k, k); s_ = f"₹{int(round(v)):,}"; q = blob(s_, 8, 270)[1]; word(c, s_, -q/2, 0, 8, 270, WORLD[w]["big"], t, h - .1, WORLD[w]["glow"], 1, True); c.restore()
    line(c, w, t, ws(1, 11, 12), 620, size=230, lit=True); small(c, w, t, ws(1, 12), 720, 88); bubble(c, 540, 1770, "28 Dec 2026 ke daam par", spring(t, h + .25, 2, .6), INK, BUTTER, 60)
def newborn(c, t):
    t0, k = CUT(2), CUT(2, 4); w = "basil"; background(c, w, t); disc(c, w, t, t0 - .15, y=1200, r=440); u = out(t, t0, .7); s = spring(t, t0 - .04, 1.7, .5); ground(c, 540, 1590, 640, .35); c.save(); c.translate(540, 1590); c.scale(1, .55 + .45 * s); obj(c, "sprout", 0, -400, 1010, sh=.35, rot=2.2 * math.sin(t * 2.2)); c.restore(); g = spring(t, at(2, 6) - .04, 2, .45)
    if g > .02: c.save(); c.translate(850, 960); c.rotate(12); c.scale(g, g); p = skia.Path(); [(p.moveTo if i == 0 else p.lineTo)((150 if i % 2 == 0 else 122) * math.cos(i * math.pi / 16), (150 if i % 2 == 0 else 122) * math.sin(i * math.pi / 16)) for i in range(32)]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(RED))); txt(c, "NAYA", 0, 0, 84, BUTTER); c.restore()
    small(c, w, t, ws(2, 0, 1), 250, 100, t1=k); line(c, w, t, ws(2, 1, 4), 510, size=330, lit=True, t1=k); line(c, w, t, ws(2, 4, 5), 420, size=230); line(c, w, t, ws(2, 5, 7), 620, size=190, lit=True); small(c, w, t, ws(2, 7, 8), 720, 88)
def refused(c, t):
    t0, h = CUT(2, 8), at(2, 12); w = "tomato"; background(c, w, t); disc(c, w, t, t0 - .15, y=1230, r=440); s = spring(t, t0 - .05, 1.8, .55); c.save(); shake(c, t, h, 14); ground(c, 540, 1610, 980, .4); obj(c, "till", 540, 1250, 1040 * s, sh=.35); u = clamp((t - t0 - .1) / max(.3, h - t0 - .1)); v = clamp((t - h) / .6); x = mix(-160, 420, u * u * (3 - 2 * u)) - 330 * v; y = 960 - 150 * math.sin(u * math.pi) - 220 * math.sin(v * math.pi) + 420 * v * v; coin(c, x, y, 300, t, rot=-160 * v, sh=.35); c.restore(); mark(c, 600, 1280, "NAHI CHALEGA", t, h + .04, -9, 118); small(c, w, t, ws(2, 8, 9), 250, 100); line(c, w, t, ws(2, 9, 11), 430, size=190); small(c, w, t, ws(2, 11, 12), 530, 88); line(c, w, t, ws(2, 12, 14), 710, size=220, lit=True)
SCR = (162, 903, 918, 1349)                      # the laptop's glass, in pixels, when it is drawn 1080 wide at (540, 1180)
def post(c, t):
    """his message, typed letter by letter"""
    t0, a, b = CUT(3), at(3, 6), at(3, 10); w = "screen"; background(c, w, t); s = out(t, t0 - .08, .5); y0 = 1180 + 500 * (1 - s); glow_spot(c, 540, y0 - 200, 760, "#8fd0ff", .28); ground(c, 540, y0 + 330, 1040, .45); obj(c, "laptop", 540, y0, 1080, sh=.35); L, T_, R_, B = SCR; dy = y0 - 1180; r = skia.Rect.MakeLTRB(L, T_ + dy, R_, B + dy); c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, 8, 8), True); c.drawPaint(P(Shader=skia.GradientShader.MakeLinear([(0, T_ + dy), (0, B + dy)], [C("#f7f9fc").toColor(), C("#dfe8f2").toColor()]))); c.drawRect(skia.Rect.MakeXYWH(L, T_ + dy, R_ - L, 62), P(Color4f=C("#2a4f7e"))); txt(c, "BITCOIN FORUM", 330, T_ + dy + 31, 34, "#ffffff"); txt(c, "18 May 2010", 798, T_ + dy + 31, 28, "#cfe0f4", f=5); c.drawCircle(L + 70, T_ + dy + 130, 36, P(AntiAlias=True, Color4f=C("#f0a01e"))); txt(c, "L", L + 70, T_ + dy + 130, 44, "#ffffff"); txt(c, "Laszlo", L + 180, T_ + dy + 130, 42, "#1a2f4a")
    for s_, x0, yy, ta, tb in (("2 pizza la do.", 0, 235, a, at(3, 9) + .2), ("10,000 Bitcoin doonga!", 0, 330, b, at(3, 13) + .2)):
        n = int(clamp((t - ta + .05) / max(.3, tb - ta)) * len(s_)); q = s_[:n]
        if n: bb, bw = blob(q, 8, 62); c.drawTextBlob(bb, L + 46, T_ + dy + yy, P(AntiAlias=True, Color4f=C("#122238"))); (c.drawRect(skia.Rect.MakeXYWH(L + 52 + bw, T_ + dy + yy - 48, 6, 58), P(Color4f=C("#d3202f"))) if t % .5 < .28 else None)
    c.drawRect(r, P(Shader=skia.GradientShader.MakeLinear([(L, T_ + dy), (R_, B + dy)], [skia.Color4f(1, 1, 1, .22).toColor(), 0, 0], [0, .35, 1]))); c.restore(); z = CUT(3, 6); line(c, w, t, ws(3, 0, 1), 420, size=250, t1=z, lit=True); small(c, w, t, ws(3, 1, 5), 530, 96, t1=z); line(c, w, t, ws(3, 5, 6), 680, size=150, t1=z); y2 = CUT(3, 10); line(c, w, t, ws(3, 6, 8), 420, size=250, t1=y2); small(c, w, t, ws(3, 8, 10), 540, 110, t1=y2); line(c, w, t, ws(3, 10, 13), 400, size=170, lit=True); line(c, w, t, ws(3, 13), 590, size=180)
def page(c, x, y, w, n, rot=0., a=1., lift=0.):
    """one sheet of a day calendar"""
    h = w * 1.08; c.save(); c.translate(x, y); c.rotate(rot); c.scale(1, 1 - .25 * lift); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2, -h/2, w, h), 34, 34); c.drawRRect(r.makeOffset(0, 22), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .30 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 24))); c.drawRRect(r, P(AntiAlias=True, Alphaf=a, Shader=skia.GradientShader.MakeLinear([(0, -h/2), (0, h/2)], [C("#fffaf0").toColor(), C("#f0e2c8").toColor()]))); c.save(); c.clipRRect(r, True); c.drawRect(skia.Rect.MakeXYWH(-w/2, -h/2, w, h * .24), P(AntiAlias=True, Color4f=C("#b32a16", a))); c.restore(); txt(c, "MAY 2010", 0, -h * .38, w * .13, BUTTER, a); txt(c, str(n), 0, h * .08, w * .58, "#43230f", a); txt(c, "koi jawab nahi", 0, h * .40, w * .095, "#a8261a", a, f=5); [c.drawCircle(k * w * .26, -h/2 + 4, 17, P(AntiAlias=True, Color4f=C("#5a5f68", a))) for k in (-1, 1)]; c.restore()
def waiting(c, t):
    t0, e = CUT(4), at(4, 5); w = "dough"; background(c, w, t); disc(c, w, t, t0 - .15, y=1230, r=440); T_ = [t0 + (e - t0) * q for q in (0, .30, .60, .90)]; s = spring(t, t0 - .05, 1.8, .55); i = max(j for j in range(4) if t >= T_[j] - .001 or j == 0); page(c, 556, 1250, 640 * s, 19 + min(3, i + (1 if i < 3 else 0)), 3); page(c, 540, 1240, 640 * s, 18 + i + (0 if t < T_[i] else 0), 0)
    if i: u = clamp((t - T_[i]) / .5); page(c, 540 - 760 * u * u, 1240 - 260 * u + 700 * u * u, 640, 17 + i, -50 * u, 1 - max(0, u - .7) / .3) if u < 1 else None
    z = CUT(4, 2); line(c, w, t, ws(4, 0, 2), 460, size=290, t1=z, lit=True); small(c, w, t, ws(4, 2, 4), 280, 100); line(c, w, t, ws(4, 4, 6), 480, size=220, lit=True)
def deliver(c, t):
    t0, h = CUT(4, 6), at(4, 12); w = "cheese"; background(c, w, t); v = 1 - out(t, h - .3, .8)
    for i in range(12): R = random.Random(i); x = 1300 - ((t * 2100 * R.uniform(.7, 1.3) + R.random() * 1700) % 1700); y = 800 + i * 66; c.drawLine(x, y, x + R.uniform(160, 380), y, P(AntiAlias=True, Color4f=C("#fff2c0", .6 * v), StrokeWidth=R.uniform(5, 12), StrokeCap=P.kRound_Cap))
    disc(c, w, t, t0 - .15, y=1220, r=430); s = out(t, t0 - .05, .7); j = 7 * math.sin(t * 36) * (.3 + .7 * v); c.drawLine(0, 1610, W, 1610, P(Color4f=C(INK, .35), StrokeWidth=8)); ground(c, 540, 1600, 900, .35); obj(c, "scooter", 540 - 1100 * (1 - s), 1225 + j, 1060, rot=-3 * v, sh=.3); z = CUT(4, 12); small(c, w, t, ws(4, 6, 7), 230, 96, t1=z); line(c, w, t, ws(4, 7, 9), 430, size=250, t1=z, lit=True); small(c, w, t, ws(4, 9, 10), 530, 88, t1=z); line(c, w, t, ws(4, 10, 11), 690, size=190, t1=z); small(c, w, t, ws(4, 11, 12), 780, 84, t1=z); line(c, w, t, ws(4, 12, 13), 440, size=260); line(c, w, t, ws(4, 13), 650, size=200, lit=True); bubble(c, 540, 1750, "22 May 2010", spring(t, h + .15, 2, .6), INK, BUTTER, 70, -2)
def card(c, x, y, w, s, rot=0., k=0):
    """a plain made-up note with any number on it"""
    h = w * .46; A, B, I = (("#cfe6c8", "#8fc09a", "#174a32"), ("#f6d9a8", "#e0a85c", "#6a3208"), ("#cfdcf0", "#8fa9d4", "#1a2f66"), ("#f2c4c0", "#d8857e", "#6a1016"), ("#e2cdf0", "#b28fd0", "#3e1a66"))[k % 5]; c.save(); c.translate(x, y); c.rotate(rot); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2, -h/2, w, h), 18, 18); c.drawRRect(r.makeOffset(0, 20), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .34), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))); c.drawRRect(r, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(-w/2, -h/2), (w/2, h/2)], [C(A).toColor(), C(B).toColor(), C(A).toColor()]))); c.save(); c.clipRRect(r, True); [c.drawCircle(w * .30, 0, 26 + i * 17, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=3, Color4f=C(I, .10))) for i in range(24)]; c.restore(); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2 + 18, -h/2 + 18, w - 36, h - 36), 10, 10), P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=5, Color4f=C(I, .8))); z = min(170, 170 * (w * .86) / blob(s, 8, 170)[1]); txt(c, s, 0, -h * .07, z, I); txt(c, "DOLLARS", 0, h * .32, 42, I, .8); c.restore()
def cheap(c, t):
    t0, h = CUT(5), at(5, 6); w = "basil"; background(c, w, t); disc(c, w, t, t0 - .15, y=1220, r=440); z = CUT(5, 5); s = spring(t, t0 - .04, 1.8, .5); k = inout(t, h - .25, .3); coin(c, 540, 1220 - 60 * k, 700 * s * (1 - .3 * k), t, a=1 - .9 * k)
    for i, (s_, x, y, r, q) in enumerate((("20", 400, 1080, -9, 0), ("20", 680, 1240, 7, 0), ("1", 470, 1450, -4, 1))):
        u = clamp((t - (h - .12 + i * .11)) / .26); e = 1 - (1 - u) ** 3
        if u > 0: card(c, x, y - 700 * (1 - e), 620, "$" + s_, r + 40 * (1 - e), q)
    small(c, w, t, ws(5, 0, 2), 250, 96, t1=z); line(c, w, t, ws(5, 2, 3), 430, size=230, t1=z); small(c, w, t, ws(5, 3, 4), 530, 88, t1=z); line(c, w, t, ws(5, 4, 5), 700, size=210, t1=z); small(c, w, t, ws(5, 5, 6), 250, 100); line(c, w, t, ws(5, 6), 510, size=280, lit=True)
def shock(c, t):
    t0, h = CUT(6), at(6, 2); w = "oven"; background(c, w, t); burst(c, t * 2, "#ff8a2a", 540, 1200, a=.22 * out(t, h, .2) + .04); glow_spot(c, 540, 1200, 700, "#ff9a3a", .4); c.save(); shake(c, t, h, 26); k = spring(t, h - .05, 1.8, .4); coin(c, 540, 1210, 420 + 420 * k, t * 2.2, sh=.5); c.restore(); small(c, w, t, ws(6, 0, 1), 250, 100); line(c, w, t, ws(6, 1, 3), 480, size=230, lit=True); small(c, w, t, ws(6, 3, 4), 600, 104)
def more(c, t):
    """box after box after box"""
    t0, k = CUT(6, 4), CUT(6, 7); w = "tomato"; background(c, w, t); disc(c, w, t, t0 - .15, y=1240, r=440); ground(c, 540, 1690, 1000, .4); n = 24; span = max(.8, at(6, 12) + .3 - t0); q = clamp((t - t0 + .08) / span) ** 1.15 * n
    for i in range(n):
        col = (1, 0, 2)[i % 3]; row = i // 3; u = clamp(q - i)
        if u > 0: R = random.Random(i); obj(c, "box", (190, 540, 890)[col] + R.uniform(-14, 14), 1590 - row * 88 - 420 * (1 - u) ** 2, 480, rot=R.uniform(-2.5, 2.5), a=min(1, 3 * u), sh=.2)
    line(c, w, t, ws(6, 4, 5), 420, size=230, t1=k); line(c, w, t, ws(6, 5, 7), 640, size=220, lit=True, t1=k); small(c, w, t, ws(6, 7, 9), 240, 96); small(c, w, t, ws(6, 9, 10), 330, 88); line(c, w, t, ws(6, 10, 11), 510, size=230, lit=True); line(c, w, t, ws(6, 11), 690, size=160)
def lakh(c, t):
    t0, h, f = CUT(7), at(7, 3), at(7, 6); w = "grape"; background(c, w, t); burst(c, t, "#ffd98a", 540, 1300, a=.10); s = spring(t, t0 - .04, 1.7, .55); ground(c, 540, 1640, 960, .4); g = clamp((t - f + .1) / 1.1); obj(c, "coinheap", 540, 1320 + 190 * g, 1100 * s * (1 - .30 * g), sh=.35, a=1 - .85 * smooth_(clamp((g - .3) / .7)))
    for i in range(46):                          # and off they go
        R = random.Random(i); u = t - (f - .12 + i * .022)
        if u > 0: x = 540 + R.uniform(-330, 330) + R.uniform(-260, 260) * u; y = 1330 + R.uniform(-190, 190) - (900 + 500 * R.random()) * u - 700 * u * u; k_ = clamp((y - 690) / 200); coin(c, x, y, R.uniform(120, 230), t * 2, R.random(), rot=R.uniform(-50, 50) * u, sh=.2 * k_, a=.16 + .84 * k_, blur=7 * (1 - k_)) if y > -200 else None
    z = CUT(7, 6); small(c, w, t, ws(7, 0, 3), 240, 100, t1=z); line(c, w, t, ws(7, 3, 5), 470, size=290, lit=True, t1=z); line(c, w, t, ws(7, 5, 6), 680, size=190, t1=z); small(c, w, t, ws(7, 6, 8), 300, 104); line(c, w, t, ws(7, 8), 520, size=260, lit=True); bubble(c, 540, 1770, "andaza: 79,000 se 1 lakh", spring(t, h + .15, 2, .6), BUTTER, "#3a1a5a", 60)
smooth_ = lambda u: u * u * (3 - 2 * u)
def regret(c, t):
    t0 = CUT(8); w = "dough"; background(c, w, t); disc(c, w, t, t0 - .15, y=1220, r=470, col="#f2b23c"); s = spring(t, t0 - .03, 1.7, .42); obj(c, "smile", 540, 1220, 950 * s, rot=-160 * (1 - out(t, t0 - .05, .8)) + 5 * math.sin(t * 3), sh=.4); line(c, w, t, ws(8, 0, 1), 500, size=220, lit=True)
def first(c, t):
    """one small push"""
    t0, h = CUT(8, 1), at(8, 3) + .06; w = "screen"; background(c, w, t); disc(c, w, t, t0 - .15, y=1250, r=450); s = spring(t, t0 - .05, 1.8, .6); ground(c, 540, 1492, 1050, .4); u = clamp((t - h) / 1.05); c.save(); shake(c, t, h + 1.03, 18); obj(c, f"dominoes/{round(u * 21):03d}", 560, 1290, 1080 * s, sh=.3); c.restore(); z = CUT(8, 3); small(c, w, t, ws(8, 1, 3), 460, 120, t1=z); line(c, w, t, ws(8, 3, 5), 380, size=210); small(c, w, t, ws(8, 5, 6), 480, 92); line(c, w, t, ws(8, 6, 8), 660, size=210, lit=True); small(c, w, t, ws(8, 8), 760, 88)

SC = [(0, "cut", cinema), (CUT(1, 6), "zoom", fortune), (CUT(2), "grow", newborn), (CUT(2, 8), "left", refused), (CUT(3), "up", post), (CUT(4), "left", waiting), (CUT(4, 6), "left", deliver), (CUT(5), "grow", cheap), (CUT(6), "zoom", shock), (CUT(6, 4), "up", more), (CUT(7), "grow", lakh), (CUT(8), "zoom", regret), (CUT(8, 1), "left", first), (CUT(9), "grow", ending)]
if __name__ == "__main__": run(SC)
