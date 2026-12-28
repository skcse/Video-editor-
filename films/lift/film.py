"""The lift film, scene by scene. Every move hangs on a spoken word: at(line, word) is when that word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--from s] [--to s] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import math, random, pathlib, sys
import script; ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(1, str(ROOT / "gold"))
from motion import *
WORLD.update(
    shaft=dict(bg=("#24303e", "#101820", "#05080c"), disc="#ffd9a0", small="#e6eef6", big=("#ffffff", "#ffd98a"), glow="#ff8a2a", ring="#f3c878"),
    steel=dict(bg=("#4d7fa8", "#234a6c", "#0a1c2e"), disc="#f6e6c0", small="#e2eef8", big=("#fff8e4", "#ffdc92"), glow="#ffb14a", ring="#f3c878"),
    signal=dict(bg=("#ffcf3f", "#f4a916", "#ad6c04"), disc="#22303f", small="#33240a", big=("#1d2937", "#0a121c"), glow="#fff2c0", ring="#22303f"),
    red=dict(bg=("#dc3a28", "#a31a10", "#4e0805"), disc="#ffe6bd", small="#ffe9dc", big=("#fff8ea", "#ffe2a0"), glow="#fff2c0", ring="#ffe3b0"),
    poster=dict(bg=("#f4dfb4", "#dfba7c", "#a97a3a"), disc="#7c2f1c", small="#42220f", big=("#7c2416", "#48100a"), glow="#fff0c8", ring="#7c2f1c"),
    fog=dict(bg=("#a9b6c0", "#73838f", "#38444e"), disc="#dfe6ea", small="#18222a", big=("#152029", "#08101a"), glow="#ffffff", ring="#dfe6ea"),
    hope=dict(bg=("#2f8d7c", "#12574c", "#04241f"), disc="#fbe8b8", small="#dcf2ec", big=("#fff8e0", "#ffe08a"), glow="#ffc04a", ring="#f3c878"))
RED, BUTTER, INK = "#d3202f", "#fff6e2", "#0f1822"
def says(c, w, t, small_, big, y=335, size=230, t1=1e9, lit=False, after=None): d = max(190, size * .74 + 48); small(c, w, t, small_, y, 84, t1=t1); line(c, w, t, big, y + d, size=size, t1=t1, lit=lit); small(c, w, t, after, y + d + 112, 84, t1=t1) if after else None
def loop(name, n, u): q = (u % 1) * n; i = int(q); return f"{name}/{i % n:03d}", f"{name}/{(i + 1) % n:03d}", q - i
def burst(c, t, col, x=540, y=1130, n=18, a=.16):
    for i in range(n): q = i / n * 2 * math.pi + t * .25; p = skia.Path(); p.moveTo(x, y); p.lineTo(x + 1700 * math.cos(q), y + 1700 * math.sin(q)); p.lineTo(x + 1700 * math.cos(q + math.pi / n), y + 1700 * math.sin(q + math.pi / n)); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def txt(c, s, x, y, z, col, a=1., k=1., f=8):
    if a > 0 and k > .02: b, w = blob(s, f, z); c.save(); c.translate(x, y); c.scale(k, k); c.drawTextBlob(b, -w/2, z * .36, P(AntiAlias=True, Color4f=C(col, a))); c.restore()
def cable(c, x, y0, y1, w=22):
    """a steel rope drawn straight"""
    if y1 <= y0: return
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x - w/2, y0, x + w/2, y1)); c.drawRect(skia.Rect.MakeLTRB(x - w/2, y0, x + w/2, y1), P(Shader=skia.GradientShader.MakeLinear([(x - w/2, 0), (x + w/2, 0)], [C(q).toColor() for q in ("#4a5059", "#dfe4ea", "#8b929c", "#3a3f47")]))); y = y0 - (y0 % 26) - 26
    while y < y1 + 30: c.drawLine(x - w/2 - 3, y + 17, x + w/2 + 3, y - 9, P(AntiAlias=True, Color4f=C("#23272d", .75), StrokeWidth=5)); y += 26
    c.restore()
def sparks(c, t, t0, x, y, n=26, seed=1, v=900, up=.3):
    u = t - t0
    if not 0 < u < .7: return
    R = random.Random(seed)
    for i in range(n):
        a, s = R.uniform(0, 6.283), v * R.uniform(.3, 1); px, py = x + math.cos(a) * s * u, y + math.sin(a) * s * u - up * s * u + 1500 * u * u; vx, vy = math.cos(a) * s, math.sin(a) * s - up * s + 3000 * u; k = .028; c.drawLine(px, py, px - vx * k, py - vy * k, P(AntiAlias=True, Color4f=C(("#fff2c0", "#ffb040", "#ff7a20")[i % 3], 1 - u / .7), StrokeWidth=6, StrokeCap=P.kRound_Cap))
def rush(c, t, k=1., col="#ffffff", a=.35, up=True):
    """streaks going past"""
    for i in range(22): R = random.Random(i); L = R.uniform(160, 460); y = ((t * 3400 * R.uniform(.7, 1.25) + R.random() * 2600) % 2600) - 340; y = H - y if up else y; x = R.uniform(20, 300) if i % 2 else R.uniform(780, 1060); c.drawLine(x, y, x, y + L, P(AntiAlias=True, Color4f=C(col, a * k), StrokeWidth=R.uniform(4, 11), StrokeCap=P.kRound_Cap))

# ---- the film-like shot ----
CINE = HERE / "cinema"; HIT = at(1, 3) + .06; LAST = int((at(2, 0) - .06) * 30) + 7
@functools.lru_cache(12)
def still_(n): f = CINE / f"{n:05d}.png"; return skia.Image.open(str(f)) if f.exists() else None
def film(c, f):
    f = clamp(f, 0, LAST); f = round(f) if f > HIT * 30 else f; i = int(f); A, B = still_(i), still_(min(LAST, i + 1)); r = skia.Rect.MakeWH(W, H)      # whole pictures while the note falls, so nothing ghosts
    if A is None: background(c, "shaft", 0); return
    c.drawImageRect(A, r, SAMP)
    if B is not None and f - i > .03: c.drawImageRect(B, r, SAMP, P(Alphaf=f - i))
def topshade(c, a=.55): c.drawRect(skia.Rect.MakeWH(W, 880), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 880)], [skia.Color4f(.01, .02, .04, a).toColor(), skia.Color4f(.01, .02, .04, a * .8).toColor(), 0], [0, .6, 1])))
def cinema(c, t): z = CUT(1, 5); film(c, t * 30); topshade(c); small(c, "shaft", t, ws(1, 0, 2), 250, 110, t1=z); line(c, "shaft", t, ws(1, 2, 3), 450, size=270, t1=z); line(c, "shaft", t, ws(1, 3, 5), 670, size=250, lit=True, t1=z); small(c, "shaft", t, ws(1, 5, 7), 280, 110); line(c, "shaft", t, ws(1, 7, 8), 480, size=260); line(c, "shaft", t, ws(1, 8), 690, size=230, lit=True)

# ---- scenes ----
def eight(c, t):
    """4 to 8 ropes, not one"""
    t0, h = CUT(2), at(2, 7); w = "steel"; background(c, w, t); disc(c, w, t, t0 - .15, y=1240, r=440); s = spring(t, t0 - .05, 1.8, .55); c.save(); shake(c, t, h, 10); pushin(c, t, t0, .02); obj(c, "ropes", 540, 1250, 1060 * s, sh=.4); c.restore(); a, b = CUT(2, 2), CUT(2, 5); small(c, w, t, ws(2, 0, 2), 460, 130, t1=a); small(c, w, t, ws(2, 2, 3), 270, 110, t1=b); line(c, w, t, ws(2, 3, 5), 480, size=270, t1=b); line(c, w, t, ws(2, 5, 8), 470, size=290, lit=True); small(c, w, t, ws(2, 8, 10), 590, 96)
def one(c, t):
    """one rope is enough"""
    t0, h = CUT(2, 10), at(2, 14); w = "signal"; background(c, w, t); burst(c, t, "#fff2c0", 540, 1250, a=.16); u = inout(t, h - .15, .9); y = 1330 - 70 * u; s = out(t, t0 - .06, .45); a = 1 - inout(t, at(2, 12) - .10, .35)
    for x in (-150, -52, 52, 150): cable(c, 540 + x, -20, y - 395, 24) if abs(x) == 52 and x < 0 else (c.save(), c.translate(0, -900 * (1 - a)), cable(c, 540 + x, -20, y - 395, 24), c.restore())
    ground(c, 540, 1800, 760 * (1 - .15 * u), .35); obj(c, "car", 540, y + 700 * (1 - s), 960, rot=.8 * math.sin(t * 2.2) * u, sh=.4); P_ = P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 860)], [C("#f4a916", .96).toColor(), C("#f8b92a", .90).toColor(), C("#f8b92a", 0).toColor()], [0, .62, 1])); c.drawRect(skia.Rect.MakeWH(W, 860), P_); z = CUT(2, 14); small(c, w, t, ws(2, 10, 12), 250, 104, t1=z); line(c, w, t, ws(2, 12, 14), 480, size=300, lit=True, t1=z); line(c, w, t, ws(2, 14, 16), 440, size=220, lit=True); small(c, w, t, ws(2, 16), 570, 104)
def allgone(c, t):
    t0, h = CUT(3), at(3, 4); w = "red"; background(c, w, t); disc(c, w, t, t0 - .15, y=1220, r=440); s = spring(t, t0 - .05, 1.8, .55); c.save(); shake(c, t, h, 26); u = max(0, t - h)
    for k in (0, 1):                             # the top halves stay on their beam, the bottom halves go
        c.save(); dy = 0 if u <= 0 else (-46 * (1 - math.exp(-u * 14)) if k == 0 else 60 + 1700 * u * u); c.clipRect(skia.Rect.MakeLTRB(-400, 0, W + 400, 1240 + dy) if k == 0 else skia.Rect.MakeLTRB(-400, 1240 + dy, W + 400, H + 2500)); c.translate(0, dy); obj(c, "ropes", 540, 1240, 1040 * s, sh=.35, rot=3 * clamp(u * 4) if k else 1.6 * math.sin(u * 26) * math.exp(-u * 5) * (u > 0)); c.restore()
    [sparks(c, t, h, 230 + i * 88, 1240, 12, i, 1000) for i in range(8)]; c.restore(); small(c, w, t, ws(3, 0, 3), 260, 110); line(c, w, t, ws(3, 3, 4), 460, size=230); line(c, w, t, ws(3, 4, 6), 680, size=230, lit=True)
def fast(c, t):
    t0, h = CUT(3, 6), at(3, 7); w = "shaft"; background(c, w, t); k = out(t, h - .15, .4); rush(c, t, k, "#ffd9a0", .55); glow_spot(c, 540, 1200, 700, "#ffb45a", .22); j = 9 * math.sin(t * 47) * k; obj(c, "car", 540 + j, 1230 + 40 * k + 6 * math.sin(t * 61) * k, 940, rot=1.4 * math.sin(t * 38) * k, sh=.4); small(c, w, t, ws(3, 6, 7), 260, 110); line(c, w, t, ws(3, 7, 8), 490, size=320, lit=True); small(c, w, t, ws(3, 8, 9), 620, 104)
def guard(c, t):
    t0, h = CUT(3, 9), at(3, 14); w = "steel"; background(c, w, t); disc(c, w, t, t0 - .15, y=1220, r=450); s = spring(t, t0 - .05, 1.8, .55); e = max(.6, h - t0 + .10); q = (t - t0) / e; c.save(); shake(c, t, h + .10, 18); n = 18
    if q < 1: v = q * (1 + q) * 1.2; i = int(v * n * .5) % (n // 2) if q < .55 else int(mix(n * .35, n - 1, (q - .55) / .45))
    else: i = n - 1
    obj(c, f"governor/{i:03d}", 540, 1230, 1040 * s, sh=.4); c.restore(); sparks(c, t, h + .10, 250, 1130, 24, 5, 800); bubble(c, 540, 1770, "speed par nazar", spring(t, at(3, 13) + .1, 2, .6), BUTTER, "#173450", 66); z = CUT(3, 13); small(c, w, t, ws(3, 9, 12), 300, 110, t1=z); line(c, w, t, ws(3, 12, 13), 520, size=150, t1=z); line(c, w, t, ws(3, 13, 14), 430, size=210); line(c, w, t, ws(3, 14, 16), 650, size=220, lit=True); small(c, w, t, ws(3, 16), 760, 90)
def below(c, t):
    t0, h = CUT(4), at(4, 5); w = "signal"; background(c, w, t); disc(c, w, t, t0 - .15, y=1220, r=440, col="#fff0c4"); s = spring(t, t0 - .05, 1.8, .55); u = inout(t, at(4, 3) - .1, .6); c.save(); c.translate(540, 1240); c.scale(1 + .9 * u, 1 + .9 * u); c.translate(-540 + 190 * u, -1240 - 250 * u); obj(c, "car", 540, 1240, 960 * s, sh=.4); c.restore(); c.drawRect(skia.Rect.MakeWH(W, 900), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 900)], [C("#f0a51a", .97 * u).toColor(), C("#f8b92a", .95 * u).toColor(), C("#f8b92a", 0).toColor()], [0, .74, 1]))); g = spring(t, h - .05, 2, .45)
    if g > .02: x, y = 517, 1321; r = 200 * g + 8 * math.sin(t * 9); c.drawCircle(x - 150, y + 60, r, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=17, Color4f=C(RED)))
    small(c, w, t, ws(4, 0, 4), 270, 110); line(c, w, t, ws(4, 4, 5), 380, 5, 96); line(c, w, t, ws(4, 5, 6), 590, size=260, lit=True)
def bite(c, t):
    t0, h = CUT(4, 6), at(4, 8); w = "red"; background(c, w, t); disc(c, w, t, t0 - .15, y=1240, r=450); s = spring(t, t0 - .05, 1.8, .55); u = inout(t, h - .15, .45); c.save(); shake(c, t, h + .22, 18); obj(c, f"brake/{round(u * 9):03d}", 540, 1310, 1060 * s, sh=.4); c.restore(); [sparks(c, t, h + .18 + .16 * i, 540 + (60 if i % 2 else -60), 1130 + 60 * i, 26, i, 900, .6) for i in range(5)]; line(c, w, t, ws(4, 6, 7), 330, size=190); small(c, w, t, ws(4, 7, 8), 420, 88); line(c, w, t, ws(4, 8, 9), 610, size=240, lit=True); small(c, w, t, ws(4, 9, 11), 706, 84)
def stopped(c, t):
    t0, h = CUT(4, 11), at(4, 11) + .03; w = "hope"; background(c, w, t); e = 1 - out(t, h - .05, .16); rush(c, t, e, "#ffd9a0", .4); disc(c, w, t, h, y=1250, r=450); c.save(); shake(c, t, h, 34); obj(c, "car", 540, 1290 + 30 * math.exp(-max(0, t - h) * 6) * math.cos((t - h) * 26), 1000, sh=.4); c.restore(); [sparks(c, t, h, x, 1500, 30, x, 1000, .5) for x in (180, 900)]; z = CUT(4, 12); line(c, w, t, ws(4, 11, 12), 520, size=400, lit=True, t1=z); small(c, w, t, ws(4, 12, 13), 270, 110); line(c, w, t, ws(4, 13), 490, size=250, lit=True)
HX, HY, HW = 540, 1210, 1080                     # the show tower, drawn this big
def tower(c, t, drop, cut_, a=1.):
    """the tower with its platform, hung on one rope"""
    y = HY + drop; top = HY - HW * .405; hook = y - HW * .148
    obj(c, "hoist", HX, HY, HW, sh=.35, a=a); cable(c, HX, top, hook, 13) if cut_ is None else (cable(c, HX, top, top + 60 * max(0, 1 - 3 * (t - cut_)), 13), cable(c, HX + 14 * math.sin((t - cut_) * 20), hook - 70, hook, 13)); obj(c, "platform", HX, y, HW, sh=.25, a=a)
def show(c, t):
    t0, k = CUT(5), CUT(5, 7); w = "poster"; background(c, w, t); burst(c, t, "#fff0c8", 540, 1230, a=.18); disc(c, w, t, t0 - .15, y=1230, r=450, col="#f8e8c2"); s = out(t, t0 - .05, .5); u = inout(t, at(5, 11) - .1, 1.1); c.save(); c.translate(0, 500 * (1 - s)); tower(c, t, 215 - 330 * u, None); c.restore(); small(c, w, t, ws(5, 0, 1), 230, 92, t1=k); line(c, w, t, ws(5, 1, 2), 350, 5, 104, t1=k); line(c, w, t, ws(5, 2, 5), 590, size=300, lit=True, t1=k); small(c, w, t, ws(5, 5, 7), 690, 88, t1=k); z = CUT(5, 11); line(c, w, t, ws(5, 7, 8), 450, size=270, lit=True, t1=z); small(c, w, t, ws(5, 8, 11), 570, 98, t1=z); line(c, w, t, ws(5, 11, 14), 400, size=170); line(c, w, t, ws(5, 14, 15), 590, size=210, lit=True)
def cutit(c, t):
    t0, h = CUT(5, 15), at(5, 18); w = "poster"; background(c, w, t); burst(c, t, "#fff0c8", 540, 1230, a=.20); disc(c, w, t, t0 - .3, y=1230, r=450, col="#f8e8c2"); hit = h + .20; c.save(); shake(c, t, hit, 22); tower(c, t, -115 + 38 * bounce(t, hit, .5) if t > hit else -115, hit if t > hit else None); u = into(t, hit - .28, .28) if t < hit else 1 - .55 * out(t, hit + .05, .5); g = out(t, at(5, 16) - .1, .35); obj(c, "axe", 830 - 175 * u + 700 * (1 - g), 850 + 20 * u, 470, rot=mix(62, -52, u) if t < hit + 9 else 0, sh=.35); c.restore(); sparks(c, t, hit, 545, 830, 22, 3, 700); z = CUT(5, 17); small(c, w, t, ws(5, 15, 17), 420, 130, t1=z); line(c, w, t, ws(5, 17, 18), 380, size=220); line(c, w, t, ws(5, 18), 600, size=250, lit=True)
def inches(c, t):
    t0, h = CUT(6), at(6, 2); w = "hope"; background(c, w, t); disc(c, w, t, t0 - .15, y=1230, r=450); s = out(t, t0 - .05, .4); c.save(); c.translate(540, 1230); c.scale(1.12, 1.12); c.translate(-540, -1230); v = clamp(bounce(t, h + .05, .45), 0, 1) if t > h + .05 else 0; tower(c, t, -115 + 42 * v, t0 - 2); y0 = HY - 115 + 192
    [c.drawLine(x, y0, x + 26, y0, P(AntiAlias=True, Color4f=C(RED), StrokeWidth=9, StrokeCap=P.kRound_Cap)) for x in range(372, 700, 46)]      # where it hung before the cut
    c.restore(); bubble(c, 540, 1770, "New York, 1854", spring(t, t0 + .25, 2, .6), BUTTER, "#0c4038", 66); z = CUT(6, 5); small(c, w, t, ws(6, 0, 2), 250, 104, t1=z); line(c, w, t, ws(6, 2, 4), 480, size=240, lit=True, t1=z); small(c, w, t, ws(6, 4, 5), 600, 96, t1=z); small(c, w, t, ws(6, 5, 6), 270, 104); line(c, w, t, ws(6, 6), 500, size=260, lit=True)
def ever(c, t):
    t0, h = CUT(7), at(7, 6); w = "signal" if t < h - .03 else "red"; background(c, w, t); disc(c, w, t, t0 - .15, y=1240, r=440, col="#fff0c4"); c.save(); shake(c, t, h, 24); s = spring(t, t0 - .05, 1.8, .55); obj(c, "car", 540, 1250 + (60 * out(t, h, .2)), 940 * s, rot=-7 * out(t, h, .2), sh=.4); c.restore(); z = CUT(7, 6); small(c, w, t, ws(7, 0, 2), 250, 104, t1=z); line(c, w, t, ws(7, 2, 4), 470, size=230, t1=z); small(c, w, t, ws(7, 4, 5), 570, 90, t1=z); line(c, w, t, ws(7, 5, 6), 740, size=210, t1=z); line(c, w, t, ws(7, 6, 8), 530, size=330, lit=True)
def mist(c, t, a, seed=1, v=26):
    R = random.Random(seed)
    for i in range(13): x = (R.random() * 1700 + t * v * R.uniform(.5, 1.4)) % 1700 - 310; y = R.uniform(760, 1900); r = R.uniform(170, 330); c.drawOval(skia.Rect.MakeXYWH(x - r, y - r * .38, 2 * r, .76 * r), P(AntiAlias=True, Color4f=C("#e8eef2", a * R.uniform(.5, 1)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)))
def fog(c, t):
    """1945: thick fog, a lost plane. The crash itself is not shown"""
    t0, h = CUT(7, 8), at(7, 16); w = "fog"; background(c, w, t); mist(c, t, .35, 4); obj(c, "skyscraper", 700, 1330 + 200 * (1 - out(t, t0 - .05, .6)), 1250, sh=.15, tint=("#93a2ad", .30)); mist(c, t, .55, 1); u = (t - at(7, 12) + .15) / max(.8, h - at(7, 12) + .5); obj(c, "bomber", mix(-260, 330, clamp(u)), mix(860, 1010, clamp(u)), 520, rot=4 + 1.5 * math.sin(t * 2), sh=.1, a=clamp((t - at(7, 12) + .15) * 5), tint=("#93a2ad", .22)); mist(c, t, .30, 9, 60); k = clamp((t - h - .38) / .25); c.drawRect(skia.Rect.MakeWH(W, H), P(Color4f=C("#f4f7f9", .75 * k))) if k > 0 else None; z = CUT(7, 12); line(c, w, t, ws(7, 8, 11), 480, size=340, lit=True, t1=z); small(c, w, t, ws(7, 11, 12), 600, 100, t1=z); small(c, w, t, ws(7, 12, 13), 230, 92); line(c, w, t, ws(7, 13, 14), 420, size=220); small(c, w, t, ws(7, 14, 16), 520, 92); line(c, w, t, ws(7, 16), 690, size=190, lit=True)
def severed(c, t):
    t0, h = CUT(7, 17), at(7, 18); w = "shaft"; background(c, w, t); glow_spot(c, 540, 1500, 700, "#ffb45a", .20); u = max(0, t - h - .02); c.save(); shake(c, t, h, 24)
    for i, x in enumerate((-110, -37, 37, 110)): cable(c, 540 + x, 600, 1140 - 30 * i % 70, 24) if u <= 0 else cable(c, 540 + x + 26 * math.sin(u * 24 + i) * u, -300, 1050 - 1500 * u - 40 * i, 24); (cable(c, 540 + x + 10 * math.sin(u * 30 + i * 2), 1080 + 1700 * u * u + 36 * (i % 3), 1250 + 1700 * u * u, 24) if u > 0 else cable(c, 540 + x, 1100, 1250, 24))
    obj(c, "car", 540, 1640 + 1700 * u * u, 960, sh=.4); c.restore(); [sparks(c, t, h, 430 + 73 * i, 1080, 16, i + 3, 900) for i in range(4)]; P_ = P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 900)], [C("#1a242e", 1).toColor(), C("#1a242e", 0).toColor()], [.72, 1])); c.drawRect(skia.Rect.MakeWH(W, 900), P_); line(c, w, t, ws(7, 17, 18), 420, size=210); line(c, w, t, ws(7, 18), 640, size=230, lit=True)
def floors(c, x, y, s, a=1.):
    """an old floor counter"""
    c.save(); c.translate(x, y); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-330, -165, 660, 330), 40, 40); c.drawRRect(r.makeOffset(0, 18), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .4 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))); c.drawRRect(r, P(AntiAlias=True, Color4f=C("#0a0d12", a))); c.drawRRect(r, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=12, Color4f=C("#c9a050", a))); txt(c, s, 70, 0, 250, "#ff8a2a", a); p = skia.Path(); p.moveTo(-270, -34); p.lineTo(-150, -34); p.lineTo(-210, 62); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C("#ff8a2a", a))); c.restore()
def betty(c, t):
    t0, a, e = CUT(8), at(8, 4), at(8, 6) + .45; w = "shaft"; background(c, w, t); k = out(t, a - .1, .4) * (1 - out(t, e, .2)); rush(c, t, k, "#ffd9a0", .55); glow_spot(c, 540, 1400, 700, "#ffb45a", .20); obj(c, "car", 540 + 9 * math.sin(t * 47) * k, 1430 + 6 * math.sin(t * 61) * k, 800, rot=1.6 * math.sin(t * 38) * k, sh=.4); u = clamp((t - a) / (e - a)); n = int(round(75 * (1 - u ** 1.4))) if t > a else 75; floors(c, 540, 890, f"{n:02d}", clamp((t - a + .25) * 6)); z = CUT(8, 4); line(c, w, t, ws(8, 0, 1), 480, size=300, lit=True, t1=z); small(c, w, t, ws(8, 1, 4), 600, 104, t1=z); line(c, w, t, ws(8, 4, 6), 420, size=230, lit=True); small(c, w, t, ws(8, 6, 7), 560, 104)
def alive(c, t):
    """a heartbeat"""
    t0, h = CUT(8, 7), at(8, 8); w = "hope"; background(c, w, t); glow_spot(c, 540, 1200, 800, "#8affd8", .16); p = skia.Path(); n = 420; hd = clamp((t - t0 + .1) / 1.35)
    def beat(x): q = (x * 3.0) % 1; return -330 * math.exp(-((q - .46) / .022) ** 2) + 150 * math.exp(-((q - .52) / .02) ** 2) - 46 * math.exp(-((q - .30) / .05) ** 2) - 62 * math.exp(-((q - .74) / .06) ** 2)
    m = int(n * hd); [(p.moveTo if i == 0 else p.lineTo)(W * i / n, 1210 + beat(i / n)) for i in range(m + 1)]; c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=44, Color4f=C("#8affd8", .22), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))); c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=15, StrokeJoin=P.kRound_Join, StrokeCap=P.kRound_Cap, Color4f=C("#fff8e0"))); c.drawCircle(W * m / n, 1210 + beat(m / n), 24, P(AntiAlias=True, Color4f=C("#ffe08a"))); bubble(c, 540, 1640, "Betty Lou Oliver, umar 20", spring(t, h + .15, 2, .6), BUTTER, "#0c4038", 64); small(c, w, t, ws(8, 7, 8), 270, 110); line(c, w, t, ws(8, 8), 520, size=290, lit=True)
def stuck(c, t):
    t0, h, k = CUT(9), at(9, 2), CUT(9, 4); w = "steel"; background(c, w, t); s = spring(t, t0 - .05, 1.8, .6); c.save(); shake(c, t, h, 14); i = 2 if t > h else round(mix(5, 2, clamp((t - t0) / max(.2, h - t0)))); obj(c, f"doors/{i:03d}", 540, 1270, 1180 * s, sh=.4); c.restore(); small(c, w, t, ws(9, 0, 2), 260, 110, t1=k); line(c, w, t, ws(9, 2, 4), 480, size=240, lit=True, t1=k); small(c, w, t, ws(9, 4, 5), 260, 110); line(c, w, t, ws(9, 5, 7), 490, size=270, lit=True)
def dont(c, t):
    t0, h = CUT(9, 7), at(9, 8); w = "red"; background(c, w, t); s = spring(t, t0 - .05, 1.8, .6); j = .5 + .5 * math.sin(t * 9); obj(c, f"doors/{2 + round(j * 1.4):03d}", 540, 1280, 1160 * s, sh=.4); c.save(); shake(c, t, h, 18); g = out(t, h - .04, .22)
    if g > 0: [c.drawLine(540 - q * 250 * g, 1300 - 250 * g, 540 + q * 250 * g, 1300 + 250 * g, P(AntiAlias=True, Color4f=C(cc), StrokeWidth=ww, StrokeCap=P.kRound_Cap)) for cc, ww in (("#fff6e2", 104), (RED, 70)) for q in (-1, 1)]
    c.restore(); line(c, w, t, ws(9, 7, 8), 420, size=230); line(c, w, t, ws(9, 8, 10), 640, size=190, lit=True)
def press(c, t):
    """the last picture, then the shaft again: the lift comes back up, and the ropes are whole"""
    t0, h, w = CUT(9, 10), at(9, 11), "signal"; g = inout(t, h + .62, .40)
    if g < 1: background(c, w, t); k = math.exp(-max(0, t - h) * 7) * (t > h); burst(c, t, "#fff2c0", 540, 1240, a=.18 + .2 * k); s = spring(t, t0 - .05, 1.8, .5); [c.drawCircle(540, 1180, 300 + 900 * u, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=22 * (1 - u), Color4f=C(RED, .8 * (1 - u)))) for u in [clamp((t - h - .18 * i) / .7) for i in range(3)] if 0 < u < 1]; obj(c, "alarm", 540, 1270, 960 * s * (1 - .05 * k), rot=1.4 * math.sin(t * 60) * k, sh=.4)
    if g > 0: c.save(); p = skia.Path(); p.addCircle(540, 1180, 1500 * g); c.clipPath(p, True); film(c, (LAST - 4) * (1 - inout(t, h + .60, max(.7, DUR - h - .68)))); topshade(c); c.restore()
    line(c, w if t < h + .84 else "shaft", t, ws(9, 10, 11), 430, size=270, t1=DUR - .2); line(c, w if t < h + .84 else "shaft", t, ws(9, 11), 660, size=250, lit=True, t1=DUR - .2)

SC = [(0, "cut", cinema), (CUT(2), "grow", eight), (CUT(2, 10), "up", one), (CUT(3), "zoom", allgone), (CUT(3, 6), "cut", fast), (CUT(3, 9), "grow", guard), (CUT(4), "up", below), (CUT(4, 6), "zoom", bite), (CUT(4, 11), "cut", stopped), (CUT(5), "grow", show), (CUT(5, 15), "cut", cutit), (CUT(6), "zoom", inches), (CUT(7), "grow", ever), (CUT(7, 8), "zoom", fog), (CUT(7, 17), "cut", severed), (CUT(8), "up", betty), (CUT(8, 7), "grow", alive), (CUT(9), "left", stuck), (CUT(9, 7), "zoom", dont), (CUT(9, 10), "grow", press)]
if __name__ == "__main__": run(SC)
