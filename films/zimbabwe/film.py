"""The 100 trillion note film, scene by scene. Every move hangs on a spoken word: at(line, word) is when that word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--from s] [--to s] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import math, random, pathlib, sys
import script; ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(1, str(ROOT / "gold"))
from motion import *
WORLD.update(
    dusk=dict(bg=("#4a6a78", "#2a4450", "#101c24"), disc="#ffd9a0", small="#fbead2", big=("#fff8e6", "#ffd98a"), glow="#ff9a3a", ring="#f3c878"),
    clay=dict(bg=("#c65a32", "#8e3216", "#481206"), disc="#ffdfa8", small="#ffe9cf", big=("#fff8ea", "#ffdf9f"), glow="#fff2c0", ring="#ffe3b0"),
    leaf=dict(bg=("#2f8a5a", "#125236", "#04261a"), disc="#f8e6bf", small="#d8f0e0", big=("#fff4d8", "#ffd98a"), glow="#ffb14a", ring="#f3c878"),
    sun=dict(bg=("#ffc95a", "#f0a01e", "#a85c06"), disc="#1d5a52", small="#4a2410", big=("#1a4f48", "#0a2c2a"), glow="#fff2c0", ring="#1d5a52"),
    sand=dict(bg=("#fbeed2", "#f0d8a8", "#cda569"), disc="#c65a32", small="#3d2418", big=("#a83a14", "#661804"), glow="#ffb054", ring="#c65a32"),
    sea=dict(bg=("#2a7f96", "#0f4a60", "#052330"), disc="#f8e6bf", small="#d6ecf2", big=("#fff4d8", "#ffd98a"), glow="#ffb14a", ring="#f3c878"),
    plum=dict(bg=("#7a2a5c", "#451236", "#200518"), disc="#ffe3b0", small="#f8dcea", big=("#fff4d8", "#ffd08a"), glow="#ffb14a", ring="#f3c878"))
RED, BUTTER, RUST = "#d3202f", "#fff6e2", "#8e3216"
def says(c, w, t, small_, big, y=335, size=230, t1=1e9, lit=False, after=None): d = max(190, size * .74 + 48); small(c, w, t, small_, y, 84, t1=t1); line(c, w, t, big, y + d, size=size, t1=t1, lit=lit); small(c, w, t, after, y + d + 112, 84, t1=t1) if after else None
def loop(name, n, u): q = (u % 1) * n; i = int(q); return f"{name}/{i % n:03d}", f"{name}/{(i + 1) % n:03d}", q - i
def bill(c, x, y, w, t=0., rot=0., k=0, **q): obj(c, loop("note", 16, t * .9 + k * .37), x, y, w, rot=rot, **q)
def burst(c, t, col, x=540, y=1130, n=18, a=.16):
    for i in range(n): q = i / n * 2 * math.pi + t * .25; p = skia.Path(); p.moveTo(x, y); p.lineTo(x + 1700 * math.cos(q), y + 1700 * math.sin(q)); p.lineTo(x + 1700 * math.cos(q + math.pi / n), y + 1700 * math.sin(q + math.pi / n)); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def txt(c, s, x, y, z, col, a=1., k=1., f=8):
    if a > 0 and k > .02: b, w = blob(s, f, z); c.save(); c.translate(x, y); c.scale(k, k); c.drawTextBlob(b, -w/2, z * .36, P(AntiAlias=True, Color4f=C(col, a))); c.restore()
def heap(c, x, y, w, n, u, seed=1, step=.205):
    """bundles of cash dropping onto a pile; u runs from 0 to 1"""
    R = random.Random(seed)
    for i in range(n):
        dx, r = R.uniform(-.05, .05) * w, R.uniform(-4, 4); q = clamp(u * (n + 1.5) - i)
        if q > 0: obj(c, "bundle", x + dx, y - i * w * step - 340 * (1 - q) ** 2, w, rot=r, a=min(1, q * 3), sh=.22)

# ---- the film-like shot ----
CINE = HERE / "cinema"; DROP = at(1, 5) - .10; LAST = int((at(1, 11) - .06) * 30) + 7
@functools.lru_cache(12)
def still_(n): f = CINE / f"{n:05d}.png"; return skia.Image.open(str(f)) if f.exists() else None
def film(c, f):
    f = clamp(f, 0, LAST); f = round(f) if f > DROP * 30 else f; i = int(f); A, B = still_(i), still_(min(LAST, i + 1)); r = skia.Rect.MakeWH(W, H)      # whole pictures while the note falls, so nothing ghosts
    if A is None: background(c, "dusk", 0); return
    c.drawImageRect(A, r, SAMP)
    if B is not None and f - i > .03: c.drawImageRect(B, r, SAMP, P(Alphaf=f - i))
def topshade(c, a=.45): c.drawRect(skia.Rect.MakeWH(W, 820), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 820)], [skia.Color4f(.02, .05, .08, a).toColor(), skia.Color4f(.02, .05, .08, a * .6).toColor(), 0], [0, .6, 1])))
def cinema(c, t): film(c, t * 30); topshade(c); z = CUT(1, 6); small(c, "dusk", t, ws(1, 0, 3), 235, 96, t1=z); line(c, "dusk", t, ws(1, 3, 5), 515, size=300, t1=z, lit=True); small(c, "dusk", t, ws(1, 5, 6), 650, 96, t1=z); small(c, "dusk", t, ws(1, 6, 8), 250, 104); line(c, "dusk", t, ws(1, 8, 11), 450, size=210)
def ending(c, t):
    t0, m = CUT(9, 12), LAST - 4; b = at(9, 14) + .10; z = DUR - .2; film(c, m * (1 - inout(t, b, max(.5, DUR - b - .05)))); topshade(c, .5); small(c, "dusk", t, ws(9, 12, 14), 285, 96, t1=z); line(c, "dusk", t, ws(9, 14, 15), 520, size=270, t1=z, lit=True); small(c, "dusk", t, ws(9, 15), 640, 96, t1=z)

# ---- scenes ----
def fare(c, t):
    t0, h = CUT(1, 11), at(1, 14); background(c, "clay", t); disc(c, "clay", t, t0 - .15, y=1220, r=430); s = out(t, t0 - .05, .55); j = 5 * math.sin(t * 34) * (t < h + .2); g = into(t, h + .55, .8); ground(c, 540, 1560, 1000, .4); c.save(); shake(c, t, h, 14); obj(c, "bus", 540 - 1100 * (1 - s) + 0 * g, 1240 + j, 1080, sh=.35); u = out(t, t0 + .25, .5); v = clamp((t - h) / .6); bill(c, 190 + 40 * u - 60 * v, 1560 + 500 * (1 - u) - 260 * math.sin(v * math.pi * .5) * (v > 0) + 330 * v * v, 470, t, rot=-10 - 46 * v); c.restore(); mark(c, 640, 1240, "KAM HAI!", t, h + .02, -11, 150)
    line(c, "clay", t, ws(1, 11, 13), 380, size=220, t1=1e9); small(c, "clay", t, ws(1, 13, 14), 490, 92); line(c, "clay", t, ws(1, 14, 16), 670, size=200, lit=True)
def desh(c, t):
    t0, k = CUT(2), at(2, 1); background(c, "leaf", t); disc(c, "leaf", t, t0 - .15, y=1180, r=440); s = spring(t, t0 - .02, 1.8, .5); pushin(c, t, t0, .03); obj(c, "zim", 540, 1185, 1010 * s, rot=-5 * (1 - clamp(s)), sh=.4, tint=("#0a2a1c", .92 * (1 - out(t, k - .06, .3)))); z = CUT(2, 1); line(c, "leaf", t, ws(2, 0, 1), 470, size=260, t1=z); line(c, "leaf", t, ws(2, 1, 2), 470, size=230, lit=True)
def broke(c, t):
    t0, k = CUT(2, 2), at(2, 5); background(c, "sun", t); disc(c, "sun", t, t0 - .15, y=1190, r=440); s = spring(t, t0 - .05, 1.7, .55); ground(c, 540, 1570, 980, .35); obj(c, "bank", 540, 1210 + 300 * (1 - clamp(s)), 1080, sh=.35)
    for i in range(5):                           # the last coins roll out of the door
        u = t - (t0 + .15 + i * .17)
        if u > 0: x = 560 + (90 + 60 * i) * u * (1 if i % 2 else -1) * 2.0; y = 1400 + min(1, bounce(u, 0, .5)) * 200; obj(c, "cent", x, y, 150, rot=300 * u * (1 if i % 2 else -1), sh=.35)
    says(c, "sun", t, ws(2, 2, 5), ws(2, 5, 7), 290, 230, lit=True); small(c, "sun", t, ws(2, 7, 8), 640, 92); bubble(c, 540, 1735, "KHAZANA KAM", spring(t, at(2, 6), 2, .55), "#1a4f48", BUTTER, 74, -2)
def printing(c, t):
    t0, h = CUT(2, 8), [at(2, 11), at(2, 13), at(2, 15)]; w = "clay"; background(c, w, t); burst(c, t, "#ffd98a", 540, 1200, a=.10); n = sum(t >= q for q in h); c.save(); [shake(c, t, q, 9 + 5 * i) for i, q in enumerate(h)]; ground(c, 520, 1560, 960, .4)
    ph = 1.1 * (t - t0) + sum(max(0, t - q) * (1.1, 1.8, 3.2)[i] for i, q in enumerate(h)); s = spring(t, t0 - .05, 1.8, .55); obj(c, loop("press", 8, ph), 470, 1220, 1050 * s, sh=.35)
    e = t0 + .1; k = 0                           # notes leave the rollers, faster every time
    while e < t:
        u = t - e; R = random.Random(k); v = .9 + .22 * sum(e >= q for q in h); x = 720 + 620 * v * u; y = 1140 + 380 * u * u - (230 + 160 * R.random()) * u; bill(c, x, y, 330, t, rot=12 + (90 + 80 * R.random()) * u * (1 if k % 2 else -.4), k=k, sh=.25) if u < 1.0 else None; e += (.26, .15, .09, .045)[sum(e >= q for q in h)]; k += 1
    e = h[2]; k = 0
    while e < t: u = t - e; R = random.Random(900 + k); bill(c, R.uniform(-40, 130) if k % 2 else R.uniform(950, 1120), -260 + 2300 * u, R.uniform(300, 520), t, rot=R.uniform(-50, 50) + 60 * u, k=k, sh=.1, blur=5, tint=("#5e1a08", .62)); e += .06; k += 1
    c.restore(); small(c, w, t, ws(2, 8, 10), 290, 92, t1=CUT(2, 12)); line(c, w, t, ws(2, 10, 12), 490, size=200, t1=CUT(2, 12)); line(c, w, t, ws(2, 12, 14), 480, size=220, t1=CUT(2, 14)); line(c, w, t, ws(2, 14), 480, size=240, lit=True)
def shop(c, t):
    t0, k = CUT(3), at(3, 3); background(c, "sand", t); disc(c, "sand", t, t0 - .15, y=1200, r=430); u = clamp((t - t0 + .1) / max(.5, k - t0)); ground(c, 540, 1640, 1040, .35); s = spring(t, t0 - .05, 1.9, .5); f = out(t, k - .05, .35); obj(c, "bread", 540, 1410, 620 * s * (1 + .10 * f), sh=.35); heap(c, 160, 1590, 400, 9, u, 2); heap(c, 920, 1590, 400, 9, u, 7); z = CUT(3, 3); line(c, "sand", t, ws(3, 0, 1), 280, 5, 92, t1=z); line(c, "sand", t, ws(3, 1, 3), 480, size=230, t1=z); line(c, "sand", t, ws(3, 3, 4), 400, size=210); line(c, "sand", t, ws(3, 4, 5), 640, size=280, lit=True); bubble(c, 540, 1130, "BAS EK!", spring(t, at(3, 4), 2, .5), RUST, BUTTER, 84, -4)
def chase(c, t):
    t0, h = CUT(3, 5), at(3, 7); w = "sun"; background(c, w, t); v = clamp((t - h + .1) / .3)
    for i in range(14): R = random.Random(i); x = 1300 - ((t * 2300 * R.uniform(.7, 1.3) + R.random() * 1700) % 1700); y = 760 + i * 68; c.drawLine(x, y, x + R.uniform(180, 420), y, P(AntiAlias=True, Color4f=C("#fff2c0", .55 * v), StrokeWidth=R.uniform(5, 12), StrokeCap=P.kRound_Cap))
    s = spring(t, t0 - .05, 1.9, .5); j = abs(math.sin(t * 13)) * v; ground(c, 560, 1520, 760 * (1 - .15 * j), .35); obj(c, "bread", 520 + 60 * v, 1310 - 90 * j, 860 * s, rot=6 * v + 4 * math.sin(t * 13) * v, sh=.35); q = int(100 * 2 ** (max(0, t - h) * 5.2)); tag(c, 400, 1060 - 90 * j, f"${q // 10 * 10:,}", t, t0 + .06, size=112, rot=-9 - 12 * v); says(c, w, t, ws(3, 5, 6), ws(3, 6, 7), 270, 250, t1=h - .02); line(c, w, t, ws(3, 7, 8), 480, size=240, lit=True); small(c, w, t, ws(3, 8), 600, 92)
def double(c, t):
    t0, h = CUT(4), at(4, 7); z = CUT(4, 4); w = "plum"; background(c, w, t); disc(c, w, t, t0 - .15, y=1200, r=430); c.save(); shake(c, t, h, 14); s = spring(t, t0, 1.9, .5); v = clamp((t - h) / .25); bill(c, 540, 1200, 940 * s * (1 - .06 * v), t, rot=-4); bubble(c, 540, 1770, "Nov 2008 ka andaza", spring(t, at(4, 5), 2, .6), BUTTER, "#451236", 62); u = spring(t, h - .04, 2, .42)
    if u > .02: c.drawCircle(790, 1450, 215 * u, P(AntiAlias=True, Color4f=C(RED))); txt(c, "×2", 790, 1450, 250, BUTTER, 1, u)
    c.restore(); line(c, w, t, ws(4, 0, 3), 470, size=320, t1=z, lit=True); small(c, w, t, ws(4, 3, 4), 590, 92, t1=z); small(c, w, t, ws(4, 4, 5), 270, 110); line(c, w, t, ws(4, 5, 7), 440, size=200); line(c, w, t, ws(4, 7, 8), 660, size=250, lit=True)
def days(c, t):
    """the same loaf, three days running"""
    t0 = CUT(4, 8); w = "sand"; background(c, w, t); D = ((0, 8, "AAJ", "$100", 205, 190), (1, 10, "KAL", "$200", 540, 380), (2, 13, "PARSON", "$400", 875, 760)); base = 1700
    for i, j, d, v, x, hh in D:
        a = CUT(4, j) - .02 if i else t0; u = clamp(out(t, a, .45)); b = spring(t, a + .06, 1.9, .5)
        if u <= 0: continue
        r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 145, base - hh * u, 290, hh * u), 22, 22); c.drawRRect(r.makeOffset(0, 14), P(AntiAlias=True, Color4f=skia.Color4f(.2, .08, 0, .30), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))); c.drawRRect(r, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, base - hh), (0, base)], [C(q).toColor() for q in (("#2f8a7a", "#17544c"), ("#f0a01e", "#b86a08"), ("#d8431f", "#8e1c0a"))[i]]))); txt(c, d, x, base + 62, 66 if i < 2 else 60, "#3d2418", b if b < 1 else 1); obj(c, "bread", x, base - hh * u - 88, 330 * b, sh=.3); txt(c, v, x, base - 95, 98, BUTTER, clamp(b))
    for i, (j, e) in enumerate(((8, 10), (10, 13), (13, 99))):
        z = CUT(4, e) if e < 99 else 1e9; small(c, w, t, ws(4, j, j + 1), 235, 104, t1=z); line(c, w, t, ws(4, j + 1, e if e < 99 else None), (500, 525, 560)[i], size=(260, 300, 350)[i], t1=z, lit=i == 2)
def card(c, x, y, w, s, rot=0., k=0):
    """a plain made-up note with any number on it"""
    h = w * .46; A, B, I = (("#cfe6c8", "#8fc09a", "#174a32"), ("#f6d9a8", "#e0a85c", "#6a3208"), ("#cfdcf0", "#8fa9d4", "#1a2f66"), ("#f2c4c0", "#d8857e", "#6a1016"), ("#e2cdf0", "#b28fd0", "#3e1a66"))[k % 5]; c.save(); c.translate(x, y); c.rotate(rot); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2, -h/2, w, h), 18, 18); c.drawRRect(r.makeOffset(0, 20), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .34), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))); c.drawRRect(r, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(-w/2, -h/2), (w/2, h/2)], [C(A).toColor(), C(B).toColor(), C(A).toColor()]))); c.save(); c.clipRRect(r, True); [c.drawCircle(w * .30, 0, 26 + i * 17, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=3, Color4f=C(I, .10))) for i in range(24)]; c.restore(); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2 + 18, -h/2 + 18, w - 36, h - 36), 10, 10), P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=5, Color4f=C(I, .8))); z = min(230, 230 * (w * .86) / blob(s, 8, 230)[1]); txt(c, s, 0, -h * .02, z, I); txt(c, "DOLLARS", 0, h * .33, 48, I, .8); c.restore()
def zeros(c, t):
    t0 = CUT(5); w = "leaf"; background(c, w, t); burst(c, t, "#d8f0a0", 540, 1200, a=.07); L = [("100", t0), ("100,000", at(5, 2)), ("100,000,000", at(5, 4)), ("100,000,000,000", at(5, 6))]; R = random.Random(5); rots = [R.uniform(-7, 7) for _ in L]; pushin(c, t, t0, .02)
    for i, (s, a) in enumerate(L):
        if t < a - .10: continue
        u = clamp((t - a + .10) / .26); e = 1 - (1 - u) ** 3; card(c, 540 + (900 if i % 2 else -900) * (1 - e) * (i > 0), 1190 - 26 * i + 60 * (1 - e), 900, s, rots[i] * e + 30 * (1 - e), i)
    z = CUT(5, 4); small(c, w, t, ws(5, 0, 2), 270, 100, t1=z); line(c, w, t, ws(5, 2, 4), 470, size=220, t1=z); small(c, w, t, ws(5, 4, 5), 270, 100); line(c, w, t, ws(5, 5, 7), 470, size=210, lit=True)
def hero(c, t):
    t0, h = CUT(5, 7), at(5, 11); w = "sun"; background(c, w, t); burst(c, t, "#fff2c0", 540, 1200, a=.26 * out(t, h, .3) + .04); c.save(); shake(c, t, h, 20); s = spring(t, t0 - .03, 1.6, .5); k = spring(t, h - .05, 2, .4); glow_spot(c, 540, 1200, 800, "#fff2c0", .4); bill(c, 540, 1200, (760 + 330 * k) * s, t, rot=-6 + 3 * math.sin(t * 1.7), sh=.45); c.restore(); bubble(c, 540, 1610, "14 ZERO", spring(t, at(5, 12) + .1, 2, .5), "#1a4f48", BUTTER, 100, -3); z = CUT(5, 11); small(c, w, t, ws(5, 7, 11), 470, 116, t1=z); line(c, w, t, ws(5, 11, 12), 420, size=330, lit=True); line(c, w, t, ws(5, 12), 665, size=270, lit=True)
def surrender(c, t):
    t0, h = CUT(6), at(6, 6); z = CUT(6, 4); w = "sea"; background(c, w, t); disc(c, w, t, t0 - .15, y=1190, r=440); u = out(t, h - .20, .7); s = spring(t, t0 - .05, 1.8, .6); obj(c, loop("whiteflag", 16, t * .8), 610, 1000 + 520 * (1 - u), 720, a=clamp(u * 4), sh=.2); ground(c, 540, 1690, 980, .4); obj(c, "bank", 540, 1370 + 260 * (1 - clamp(s)), 1000, sh=.35); line(c, w, t, ws(6, 0, 3), 440, size=320, t1=z, lit=True); small(c, w, t, ws(6, 3, 4), 560, 92, t1=z); says(c, w, t, ws(6, 4, 6), ws(6, 6, 8), 250, 220, lit=True)
def band(c, t):
    t0, h = CUT(6, 8), at(6, 11) + .02; w = "wine"; background(c, w, t); glow_spot(c, 540, 1180, 760, "#ff9c6a", .22); c.save(); shake(c, t, h, 20); s = spring(t, t0 - .05, 1.8, .55); bill(c, 540, 1160, 1060 * s, t * .25, rot=-3, tint=("#1a0410", .30 * out(t, h, .2))); u = out(t, t0 + .10, .45)
    for q in (-1, 1): c.save(); c.translate(540, 1160); c.rotate(27 * q); c.drawLine(-760 * u, 0, 760 * u, 0, P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .35), StrokeWidth=46, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))); [c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 40, -(24 if i % 2 else 11), 80, 48 if i % 2 else 22), 22, 22), P(AntiAlias=True, Style=P.kStroke_Style if i % 2 else P.kFill_Style, StrokeWidth=14, Shader=skia.GradientShader.MakeLinear([(0, -26), (0, 26)], [C("#eef1f5").toColor(), C("#8f97a3").toColor(), C("#4a515c").toColor()]))) for i, x in enumerate(range(int(-740 * u), int(740 * u), 58))]; c.restore()
    k = spring(t, h - .10, 2, .45); obj(c, "padlock", 540, 1200 - 420 * (1 - clamp(k)), 470 * clamp(k, 0, 1.2), sh=.5); c.restore(); line(c, w, t, ws(6, 8, 10), 400, size=200, t1=1e9); small(c, w, t, ws(6, 10, 11), 510, 92); line(c, w, t, ws(6, 11), 720, size=300, lit=True)
def goback(c, t):
    t0, h = CUT(7), at(7, 6); w = "sand"; background(c, w, t); disc(c, w, t, t0 - .15, y=1200, r=440); s = spring(t, t0 - .05, 1.8, .6); ground(c, 540, 1590, 980, .35); obj(c, "bank", 540, 1230, 1080 * s, sh=.35)
    for i in range(11):                          # the notes go home through the door
        u = clamp((t - t0 - .15 - i * .15) / .75)
        if 0 < u < 1: k = u * u * (3 - 2 * u); sx = 1 if i % 2 else -1; bill(c, mix(540 + sx * 640, 556, k), mix(1000 + 130 * (i % 4), 1400, k) - 220 * math.sin(k * math.pi), mix(470, 70, k), t, rot=sx * 60 * (1 - k), k=i, sh=.25, a=min(1, (1 - u) * 5))
    small(c, w, t, ws(7, 0, 2), 270, 92, t1=CUT(7, 4)); line(c, w, t, ws(7, 2, 4), 450, size=230, t1=CUT(7, 4)); small(c, w, t, ws(7, 4, 6), 270, 92); line(c, w, t, ws(7, 6, 8), 470, size=230, lit=True)
def cents(c, t):
    t0, h = CUT(7, 8), at(7, 10); w = "plum"; background(c, w, t); disc(c, w, t, t0 - .15, y=1240, r=430); z = CUT(7, 9); bill(c, 540, 1240 - 60 * (1 - out(t, t0, .4)), 860 * (1 - .22 * inout(t, h - .3, .3)), t, rot=-4, a=1 - .72 * out(t, h - .1, .25))
    for i, x in enumerate((180, 420, 660, 900)):
        a = h - .10 + i * .10; u = clamp(bounce(t, a, .55), 0, 1)
        if t > a: obj(c, "cent", x, mix(300, 1240 + 40 * (i % 2), u), 270, rot=(1 - u) * 80, sh=.45)
    bubble(c, 540, 1690, "250 trillion = 1 US dollar", spring(t, at(7, 11) + .25, 2, .6), BUTTER, "#451236", 60); line(c, w, t, ws(7, 8, 9), 480, size=260, t1=z); small(c, w, t, ws(7, 9, 10), 250, 100); line(c, w, t, ws(7, 10), 480, size=290, lit=True)
def dealer(c, t):
    t0, z = CUT(8), CUT(8, 2); w = "night"; background(c, w, t); beam(c, t, .42); k = spring(t, t0 - .04, 1.7, .55); pushin(c, t, t0, .025); ground(c, 540, 1610, 900, .6); obj(c, "frame", 540, 1200, 1060 * k, sh=.4); tag(c, 850, 1540, "₹ ₹ ₹", t, at(8, 5) - .05, size=100, rot=8); bubble(c, 420, 1735, "dealer ka maanga daam", spring(t, at(8, 8), 2, .6), BUTTER, "#7a1630", 54); small(c, w, t, ws(8, 0, 1), 240, 100, t1=z); line(c, w, t, ws(8, 1, 2), 500, size=290, t1=z, lit=True); small(c, w, t, ws(8, 2, 5), 250, 92); line(c, w, t, ws(8, 5, 6), 440, size=220, lit=True); line(c, w, t, ws(8, 6, 7), 640, size=200, lit=True); small(c, w, t, ws(8, 7), 745, 84)
def why(c, t):
    t0, k = CUT(9), at(9, 4); w = "clay"; background(c, w, t); disc(c, w, t, t0 - .15, y=1190, r=440); ground(c, 540, 1590, 980, .4); s = spring(t, t0 - .05, 1.8, .55); obj(c, loop("press", 8, 1.6 * (t - t0)), 530, 1230, 960 * s, sh=.35); u = clamp((t - t0) / max(.6, k - t0)); heap(c, 150, 1640, 360, 7, u, 4); heap(c, 930, 1640, 360, 7, u, 6); g = spring(t, at(9, 5) - .03, 2, .45)
    if g > .02: c.drawCircle(540, 1230, 250 * g, P(AntiAlias=True, Color4f=C("#481206", .9))); txt(c, "?", 540, 1230, 380, "#ffdf9f", 1, g)
    z = CUT(9, 4); small(c, w, t, ws(9, 0, 1), 250, 92, t1=z); line(c, w, t, ws(9, 1, 2), 420, size=200, t1=z); small(c, w, t, ws(9, 2, 4), 540, 104, t1=z); line(c, w, t, ws(9, 4, 6), 420, size=210, lit=True); line(c, w, t, ws(9, 6, 8), 640, size=200)
def paper(c, t):
    """a boat made of money"""
    t0, h = CUT(9, 8), at(9, 10); w = "sea"; background(c, w, t); disc(c, w, t, t0 - .15, y=1090, r=400, col="#ef9a56"); s = spring(t, t0 - .04, 1.7, .55); k = inout(t, h + .15, 1.3)
    def sea(y, a, col, ph, al=1.): p = skia.Path(); p.moveTo(-20, H + 20); p.lineTo(-20, y); [p.lineTo(x, y + a * math.sin(x * .0085 + t * 2.2 + ph) + a * .4 * math.sin(x * .019 - t * 3 + ph)) for x in range(-20, W + 40, 20)]; p.lineTo(W + 20, H + 20); p.close(); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, y - 30), (0, H)], [C(col, al).toColor(), C("#04202c", al).toColor()])))
    sea(1290, 26, "#3a9ab4", 1.); obj(c, "boat", 540 + 22 * math.sin(t * 1.4), 1190 + 14 * math.sin(t * 2.4) + 250 * k, 860 * s, rot=5 * math.sin(t * 1.8) + 17 * k, sh=.25); sea(1420, 30, "#1f7088", 2.6, .96); sea(1580, 32, "#125068", 4.4)
    says(c, w, t, ws(9, 8, 9), ws(9, 9, 10), 270, 240, t1=1e9); line(c, w, t, ws(9, 10, 11), 670, size=230, lit=True); small(c, w, t, ws(9, 11, 12), 770, 92)

SC = [(0, "cut", cinema), (CUT(1, 11), "left", fare), (CUT(2), "grow", desh), (CUT(2, 2), "up", broke), (CUT(2, 8), "zoom", printing), (CUT(3), "grow", shop), (CUT(3, 5), "left", chase), (CUT(4), "grow", double), (CUT(4, 8), "up", days), (CUT(5), "zoom", zeros), (CUT(5, 7), "grow", hero), (CUT(6), "up", surrender), (CUT(6, 8), "zoom", band), (CUT(7), "left", goback), (CUT(7, 8), "grow", cents), (CUT(8), "zoom", dealer), (CUT(9), "up", why), (CUT(9, 8), "grow", paper), (CUT(9, 12), "zoom", ending)]
if __name__ == "__main__": run(SC)
