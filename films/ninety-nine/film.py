"""The ₹99 film, scene by scene. Every move hangs on a spoken word: at(line, word) is when that word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--from s] [--to s] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import math, random, pathlib, sys
import script; sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
from motion import *
WORLD.update(
    green=dict(bg=("#1b7463", "#0c4339", "#04211c"), disc="#f6e8c8", small="#d3ebe0", big=("#fff6e2", "#f7dca4"), glow="#ffb14a", ring="#f3c878"),
    cream=dict(bg=("#fdf6e4", "#f3e3bf", "#dcc08a"), disc="#0f5a4b", small="#3a2a22", big=("#cf2440", "#8a1128"), glow="#ffb054", ring="#0f5a4b"),
    coral=dict(bg=("#ff8262", "#e54a33", "#a02217"), disc="#fff0d8", small="#fff0e0", big=("#fffaf0", "#ffe6bf"), glow="#fff2c0", ring="#fff0d8"),
    yolk=dict(bg=("#ffdc80", "#f5b936", "#bd7a12"), disc="#0f5a4b", small="#3a2a10", big=("#0f5a4b", "#05302a"), glow="#fff6d0", ring="#0f5a4b"))
INK, RED, GREEN, BUTTER = "#2a1216", "#d3202f", "#0f5a4b", "#fff6e2"
def says(c, w, t, small_, big, y=335, size=230, t1=1e9, lit=False, after=None):
    """small words above, big words below, and maybe small words under those"""
    d = max(190, size * .74 + 48); small(c, w, t, small_, y, 84, t1=t1); line(c, w, t, big, y + d, size=size, t1=t1, lit=lit); small(c, w, t, after, y + d + 112, 84, t1=t1) if after else None
def cross(c, t, t0, x=540, y=1130, r=210):
    if t > t0: k = out(t, t0, .25); [c.drawLine(x - q * r * k, y - r * k, x + q * r * k, y + r * k, P(AntiAlias=True, Color4f=C(RED), StrokeWidth=r * .3, StrokeCap=P.kRound_Cap)) for q in (-1, 1)]
def note(c, x, y, w, rot=0., a=1., bend=0.):
    """a made-up banknote"""
    if a <= 0: return
    h = w * .46; c.save(); c.translate(x, y); c.rotate(rot); c.skew(bend, bend * .4); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2, -h/2, w, h), 12, 12); c.drawRRect(r.makeOffset(0, 14), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .3 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))); c.drawRRect(r, P(AntiAlias=True, Alphaf=a, Shader=skia.GradientShader.MakeLinear([(-w/2, -h/2), (w/2, h/2)], [C("#8fd3a5").toColor(), C("#4fa777").toColor(), C("#7cc797").toColor()]))); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2 + 14, -h/2 + 14, w - 28, h - 28), 6, 6), P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=4, Color4f=C("#1d5b3d", a * .8))); c.drawCircle(0, 0, h * .33, P(AntiAlias=True, Color4f=C("#e6f5dc", a))); b, bw = blob("₹", 8, h * .46); c.drawTextBlob(b, -bw/2, h * .16, P(AntiAlias=True, Color4f=C("#1d5b3d", a))); [c.drawCircle(k * w * .36, 0, h * .09, P(AntiAlias=True, Color4f=C("#1d5b3d", a * .7))) for k in (-1, 1)]; c.restore()
def flaps(c, t, items, y=1130, size=330, dim=None, sc=1.):
    """station-board cards: items = [(text, new text or None, when it turns)]"""
    n = len(items); w, h, g = 222, 380, 22; x0 = 540 - (n * w + (n - 1) * g) / 2
    c.save(); c.translate(540, y); c.scale(sc, sc); c.translate(-540, -y)
    for i, (a, b, tt) in enumerate(items):
        u = clamp((t - tt) / .30) if b else 0; s = b if u >= .5 else a; k = abs(math.cos(u * math.pi)); x = x0 + i * (w + g) + w / 2; al = 1 if dim is None or dim[i] <= 0 else 1 - .72 * dim[i]; c.save(); c.translate(x, y); c.scale(1, max(.04, k)); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2, -h/2, w, h), 30, 30)
        c.drawRRect(r.makeOffset(0, 20), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .32 * al), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20))); c.drawRRect(r, P(AntiAlias=True, Alphaf=al, Shader=skia.GradientShader.MakeLinear([(0, -h/2), (0, h/2)], [C("#2f2a2c").toColor(), C("#211c1f").toColor(), C("#171315").toColor(), C("#241f21").toColor()], [0, .49, .51, 1]))); bb, bw = blob(s, 8, size); c.drawTextBlob(bb, -bw/2, size * .36, P(AntiAlias=True, Color4f=C("#ffe3a0", al))); c.drawLine(-w/2, 0, w/2, 0, P(Color4f=skia.Color4f(0, 0, 0, .65 * al), StrokeWidth=5)); c.restore()
    c.restore(); return [x0 + i * (w + g) + w / 2 for i in range(n)], w, h

# ---- scenes ----
CINE = HERE / "cinema"; NC = int(CUT(2) * 30) + 8
def cinema(c, t):
    n = min(NC - 1, max(0, int(t * 30))); f = CINE / f"{n:05d}.png"
    if f.exists(): c.drawImageRect(skia.Image.open(str(f)), skia.Rect.MakeWH(W, H), SAMP)
    else: background(c, "night", t)
    a, b = CUT(1, 5), CUT(1, 12); c.drawRect(skia.Rect.MakeWH(W, H), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 760)], [skia.Color4f(0, 0, 0, .55).toColor(), 0])))
    k = out(t, at(1, 2) - .1, .25) * (1 - clamp((t - a + .2) / .16))
    if 0 < k: c.drawOval(skia.Rect.MakeLTRB(120, 150, 960, 640), P(AntiAlias=True, Color4f=C("#071512", .93 * k), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60)))      # calms the string behind the words
    line(c, "night", t, ws(1, 2, 3), 440, size=290, lit=True, t1=a - .04); small(c, "night", t, ws(1, 3, 5), 555, 100, t1=a - .04)
    small(c, "night", t, ws(1, 5, 9), 320, 88, t1=b - .04); line(c, "night", t, ws(1, 9, 12), 500, size=180, t1=b - .04)
    small(c, "night", t, ws(1, 12, 13), 320, 88); line(c, "night", t, ws(1, 13), 510, size=220, lit=True)
def america(c, t):
    t0 = CUT(2); background(c, "cream", t); pushin(c, t, t0, .02); disc(c, "cream", t, t0 - .2, y=1190, r=410); ground(c, 540, 1630, 620, .3); obj(c, "dress", 540, 1190, 1060, rot=1.4 * math.sin(t * 2), sh=.3); says(c, "cream", t, ws(2, 0, 3), ws(2, 3, 5), 320, 220)
XS = (195, 540, 885); TAGS = (("$34", 10), ("$39", 12), ("$44", 15))
def three(c, t):
    t0 = CUT(2, 5); background(c, "green", t); glow_spot(c, 540, 1100, 760, "#7fe0c0", .20)
    for i in (0, 2, 1):
        s = spring(t, t0 + (.0 if i == 1 else .28 + .1 * i), 1.8, .55); x = mix(540, XS[i], s); ground(c, x, 1530, 330, .45); obj(c, "dress", x, 1200, 760 * (1 if i == 1 else mix(.8, 1, s)), sh=.3)
    for x, (s, j) in zip(XS, TAGS): tag(c, x, 1250, s, t, at(2, j) - .08, BUTTER, "#8a1128", 96, rot=4 if x < 540 else -4, hang=(0, -170))
    small(c, "green", t, ws(2, 5, 7), 320, 88, t1=CUT(2, 8)); line(c, "green", t, ws(2, 7, 8), 520, size=240, t1=CUT(2, 8)); line(c, "green", t, ws(2, 8, 10), 470, size=200)
def winner(c, t):
    t0, q, no, win = CUT(3), at(3, 5), at(3, 7), at(3, 8); background(c, "night", t); foc = mix(540 + 345 * math.sin((t - t0) * 4.2), XS[0], inout(t, q - .25, .3)) if t < no else mix(XS[0], XS[1], inout(t, no + .05, max(.2, win - no - .1))); beam(c, t, .6, foc); c.save(); shake(c, t, no, 20); W3 = (1, 4 / 3, 1); gone_ = clamp((t - no) * 5)
    for i, x in enumerate(XS):
        near = math.exp(-((x - foc) / 150) ** 2); g = out(t, win - .05, .6); h = 250 * W3[i] * g; pop_ = 1 + .10 * spring(t, win, 2, .4) * (i == 1); r = skia.Rect.MakeLTRB(x - 120, 1640 - h, x + 120, 1640)
        if h > 4: c.drawRRect(skia.RRect.MakeRectXY(r, 14, 14), P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 1640 - h), (0, 1640)], [C("#ffd98a" if i == 1 else "#7b6a66").toColor(), C("#d98a1f" if i == 1 else "#453a39").toColor()])))
        ground(c, x, 1650 - h, 280, .5); obj(c, "dress", x, 1325 - h, 740 * pop_, tint=("#0a0607", .02 + .6 * (1 - near)), sh=.2); s, j = TAGS[i]; tag(c, x, 1375 - h, s, t, t0 - 2, BUTTER if near > .5 else "#a8988a", "#8a1128", 88, rot=2, hang=(0, -160))
        if i == 0: cross(c, t if t < win + .4 else 0, no, x, 1250, 120)
    c.restore()
    if t > win + .25: bubble(c, 540, 1665 - 250 * 4/3 + 210, "+33%", spring(t, win + .3, 2.2, .5), "#c21f3a", BUTTER, 84, -4)
    says(c, "night", t, ws(3, 0, 4), ws(3, 4, 5), 300, 250, CUT(3, 5)); says(c, "night", t, ws(3, 5, 6), ws(3, 6, 7), 300, 250, CUT(3, 7)); line(c, "night", t, ws(3, 7, 8), 480, size=320, col=("#ff6a5a", "#e01f2f"), lit=True, t1=CUT(3, 8)); line(c, "night", t, ws(3, 8), 440, size=230, lit=True)
def why(c, t):
    t0, L = CUT(4), at(4, 5); background(c, "coral", t); disc(c, "coral", t, t0 - .2, y=1040, r=370); s = spring(t, t0 - .05, 1.8, .5); p = 1 + .02 * math.sin(t * 9); ground(c, 540, 1400, 560, .3); obj(c, seq("brain", 24, .5 + .5 * math.sin((t - t0) * 1.3)), 540, 1050, 850 * s * p, sh=.3); k = spring(t, at(4, 2) - .05, 2, .55)
    if k > 0:
        c.save(); c.translate(540, 1560); c.scale(k, k); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-390, -130, 780, 260), 44, 44); c.drawRRect(r.makeOffset(0, 18), P(AntiAlias=True, Color4f=skia.Color4f(.2, 0, 0, .4), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20))); c.drawRRect(r, P(AntiAlias=True, Color4f=C(BUTTER))); b, w = blob("₹299", 8, 230); u = inout(t, L - .12, .85); x = -w/2 - 30 + (w + 60) * u; c.save(); c.clipRRect(r, True)
        if 0 < u < 1 or t > L: c.drawRect(skia.Rect.MakeLTRB(-390, -130, x, 130), P(Color4f=C("#ffc648", .75)))
        c.drawTextBlob(b, -w/2, 82, P(AntiAlias=True, Color4f=C("#8a1128"))); c.drawRect(skia.Rect.MakeLTRB(x - 7, -130, x + 7, 130), P(Color4f=C(RED))) if 0 < u < 1 else None; c.restore(); c.restore()
    line(c, "coral", t, ws(4, 0, 1), 490, size=300, lit=True, t1=CUT(4, 1)); small(c, "coral", t, ws(4, 1, 5), 330, 84); line(c, "coral", t, ws(4, 5, 7), 520, size=220); small(c, "coral", t, ws(4, 7), 625, 84)
def digits(c, w, t, first, rest, t0, hit):
    """the price on a big card; only its first digit survives"""
    background(c, w, t); s = spring(t, t0 - .02, 2.0, .55); g = into(t, hit - .45, .5); Z = 400; b1, w1 = blob(first, 8, Z); br, wr = blob(rest, 8, Z); b0, w0 = blob("₹", 8, Z); tot = w0 + w1 + wr; x = 540 - tot / 2; k = spring(t, hit - .02, 2.1, .42); col = WORLD[w]["big"][0]; p = lambda a=1.: P(AntiAlias=True, Color4f=C(col, clamp(a)))
    c.save(); shake(c, t, hit, 18); c.save(); c.translate(540, 1130); c.scale(s, s); c.translate(-540, -1130); c.drawTextBlob(b0, x, 1290, p(1 - 1.3 * k))
    for i, ch in enumerate(rest):
        q, qw = blob(ch, 8, Z); c.save(); c.translate(x + w0 + w1 + i * wr / len(rest) + qw/2, 1130 + 900 * g ** 1.5); c.rotate((18 + 30 * i) * g); f = P(AntiAlias=True, Color4f=C(col, 1 - g)); f.setImageFilter(skia.ImageFilters.Blur(14 * clamp((t - hit + .9) / .5), 14 * clamp((t - hit + .9) / .5))) if t > hit - .9 and g < 1 else None; c.drawTextBlob(q, -qw/2, 160, f); c.restore()
    c.restore(); cx = mix(x + w0 + w1/2, 540, k); z = mix(1, 2.15, k)
    if k > 0: c.drawCircle(540, 1130, 430 * k, P(AntiAlias=True, Color4f=C(WORLD[w]["disc"])))
    c.save(); c.translate(cx, 1130); c.scale(z * s, z * s); c.drawTextBlob(b1, -w1/2, 160 + 6 * k, P(AntiAlias=True, Color4f=C(col if k <= 0 else (BUTTER if w == "cream" else "#c21f3a")))); c.restore(); c.restore()
def two99(c, t):
    h = at(5, 8); digits(c, "cream", t, "2", "99", CUT(5), h); small(c, "cream", t, ws(5, 3, 4), 420, 100, t1=CUT(5, 4)); small(c, "cream", t, ws(5, 4, 7), 330, 88); line(c, "cream", t, ws(5, 7, 8), 520, size=210)
def three00(c, t):
    h = at(5, 13); digits(c, "coral", t, "3", "00", CUT(5, 9), h); small(c, "coral", t, ws(5, 11, 12), 420, 100, t1=CUT(5, 12)); small(c, "coral", t, ws(5, 12, 13), 420, 110)
def shadow(c, t):
    """one small coin, one enormous shadow"""
    t0, b = CUT(6), at(6, 8); background(c, "yolk", t, cy=900); g = .12 + .88 * inout(t, at(6, 6) - .1, max(.5, at(6, 9) - at(6, 6) + .25)); R = mix(130, 560, g); f = P(AntiAlias=True, Color4f=C("#2a1602", mix(.45, .72, g)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)); z = 1 + .06 * math.sin(t * 5) * g; c.drawCircle(540, mix(1330, 1150, g), R * z, f)
    s = spring(t, t0 - .02, 2, .45); ground(c, 540, 1590, 240, .5); obj(c, seq("rupee", 24, .5 + .5 * math.sin((t - t0) * 1.4 - 1.571) * .16 - .5 + .08), 540, 1480 - 14 * abs(math.sin(t * 4)), 250 * s, sh=.4)
    says(c, "yolk", t, ws(6, 0, 2), ws(6, 2, 5), 320, 260, CUT(6, 5)); small(c, "yolk" if g < .5 else "yolk", t, ws(6, 5, 8), 290, 88); line(c, "yolk", t, ws(6, 8), 470, size=230)
def trick(c, t):
    t0, no = CUT(7), at(7, 5); background(c, "green", t); disc(c, "green", t, t0 - .1, y=1160, r=400); c.save(); shake(c, t, no, 14); s = spring(t, t0 - .02, 1.9, .5); d = at(7, 2) - .05; u = into(t, d, .42); ground(c, 540, 1500, 800)
    if t < d + .42: obj(c, seq("rupee", 24, (t * 1.6) % 1), 520, mix(620, 1010, u), 220 * clamp((t - t0) * 6) * (1 - .3 * u), sh=0, a=clamp((d + .42 - t) * 9))
    sq = .10 * math.exp(-max(0, t - d - .40) * 7) * math.cos((t - d - .4) * 22) * (t > d + .4); obj(c, "tophat", 540, 1190, 900 * s, rot=3 * math.sin(t * 2.2), sy=1 - sq, sx=1 + sq)
    for i in range(10): v = (t - d - .45) * 1.5 - i * .03; a = i / 10 * 2 * math.pi; c.drawCircle(530 + 330 * v * math.cos(a), 930 + 200 * v * math.sin(a) - 80 * v, 46 * (1 + v), P(AntiAlias=True, Color4f=C("#ffffff", .5 * (1 - v)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))) if 0 < v < 1 else None
    cross(c, t, no, 540, 1170, 240); c.restore(); says(c, "green", t, ws(7, 0, 2), ws(7, 2, 3), 320, 250, CUT(7, 3)); small(c, "green", t, ws(7, 3, 5), 320, 88); line(c, "green", t, ws(7, 5, 7), 510, size=190)
def board(c, t):
    t0, f = CUT(7, 7), at(7, 11); background(c, "cream", t); c.drawCircle(540, 1130, 520, P(AntiAlias=True, Color4f=C(GREEN, .14))); flaps(c, t, [("₹", None, 0), ("3", None, 0), ("6", "5", f), ("0", "9", f + .12)], sc=.94 * spring(t, t0 - .05, 2, .6)); small(c, "cream", t, ws(7, 9, 11), 420, 110, t1=CUT(7, 11)); small(c, "cream", t, ws(7, 14, 16), 420, 110)
def meter(c, t):
    t0, z = CUT(7, 16), at(7, 18); background(c, "green", t); glow_spot(c, 540, 1150, 720, "#7fe0c0", .22); s = spring(t, t0, 1.8, .55); ground(c, 540, 1600, 600); obj(c, "gauge", 540, 1150, 960 * s); a = mix(30, -121, spring(t, z - .28, 1.3, .38)) + 5 * math.sin(t * 24) * (t < z - .25) + .8 * math.sin(t * 40) * math.exp(-max(0, t - z) * 2); c.save(); c.translate(540, 1150); c.scale(s, s); c.rotate(a)
    p = skia.Path(); p.moveTo(-15, 40); p.lineTo(0, -250); p.lineTo(15, 40); p.close(); c.save(); c.translate(7, 12); c.drawPath(p, P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .3), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6))); c.restore(); c.drawPath(p, P(AntiAlias=True, Color4f=C(RED))); c.drawCircle(0, 0, 32, P(AntiAlias=True, Color4f=C(INK))); c.drawCircle(0, 0, 13, P(AntiAlias=True, Color4f=C("#e6ae4c"))); c.restore(); says(c, "green", t, ws(7, 16, 18), ws(7, 18, 19), 320, 260)
def samedigit(c, t):
    t0, k = CUT(7, 19), at(7, 20); background(c, "cream", t); u = out(t, k - .05, .4); v = at(7, 22); n = "359" if int((t - t0) * 2.2) % 2 == 0 else "360"; xs, w, h = flaps(c, t, [("₹", None, 0), ("3", None, 0), (n[1], None, 0), (n[2], None, 0)], dim=(u, 0, u, u), sc=.94); x = 540 + (xs[1] - 540) * .94; q = 1 + .05 * math.sin(t * 8) + .15 * math.exp(-max(0, t - v) * 7) * (t > v)
    if u > 0: c.save(); c.translate(x, 1130); c.scale(q, q); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w * .47 - 18, -h * .47 - 18, w * .94 + 36, h * .94 + 36), 42, 42); c.drawRRect(r, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=16, Color4f=C(RED, u))); c.restore()
    says(c, "cream", t, ws(7, 19, 20), ws(7, 20, 22), 330, 150, CUT(7, 22)); line(c, "cream", t, ws(7, 22), 500, size=210)
def brand(c, t):
    t0, p, x, no = CUT(8), at(8, 8), at(8, 12), at(8, 15); background(c, "night", t); beam(c, t, .5); c.drawOval(skia.Rect.MakeXYWH(40, 1370, 1000, 240), P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((540, 1490), 520, [C("#b5742a", .6).toColor(), C("#b5742a", 0).toColor()]))); s = out(t, t0 - .1, .8); obj(c, "handbag", 540, 1150, 960 * mix(.88, 1 + .015 * (t - t0), s), sh=.3)
    k = spring(t, p - .08, 2, .55) * (1 - out(t, x - .15, .25))
    if k > .01: c.save(); c.translate(540, 1600); c.scale(k, k); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-300, -90, 600, 180), 14, 14); c.drawRRect(r, P(AntiAlias=True, Color4f=C("#0b0809"))); c.drawRRect(r, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=5, Color4f=C("#e6ae4c"))); b, w = blob("₹50,000", 8, 130); c.drawTextBlob(b, -w/2, 46, P(AntiAlias=True, Color4f=C("#ffe3a0"))); c.restore()
    if t > x - .1: u = max(0, t - no - .22); c.save(); c.translate(800 * u, 1500 * u * u); c.rotate(24 * u); tag(c, 540, 1520, "₹49,999", t, x - .1, BUTTER, "#8a1128", 120, rot=-3, hang=(0, -200)); cross(c, t, no, 540, 1520, 130); c.restore()
    says(c, "night", t, ws(8, 0, 3), ws(8, 3, 4), 310, 230, CUT(8, 4)); small(c, "night", t, ws(8, 4, 8), 285, 88, t1=CUT(8, 10)); line(c, "night", t, ws(8, 8, 9), 490, size=210, lit=True, t1=CUT(8, 10)); small(c, "night", t, ws(8, 10, 12), 300, 88); line(c, "night", t, ws(8, 12, 14), 460, size=165); line(c, "night", t, ws(8, 14), 610, size=140)
def story(c, t):
    t0, d, o = CUT(9), CUT(9, 5), at(9, 12); background(c, "cream", t); pushin(c, t, t0, .01); disc(c, "cream", t, t0 - .2, y=1180, r=420); c.save(); shake(c, t, o + .05, 14); ground(c, 540, 1560, 900, .4); obj(c, seq("register", 16, spring(t, o - .02, 1.7, .55) if t > o - .02 else 0), 540, 1170, 1130, sh=.3); c.restore()
    if t > at(9, 9) - .1: s = spring(t, at(9, 9) - .1, 2, .45) * (1 - out(t, o + .15, .2)); u = into(t, o - .05, .3); obj(c, "rupee/000", 840, mix(900, 1400, u), 230 * s, rot=8 * math.sin(t * 4))
    says(c, "cream", t, ws(9, 0, 2), ws(9, 2, 3), 300, 230, d, after=ws(9, 3, 5)); small(c, "cream", t, ws(9, 5, 6), 300, 88, t1=CUT(9, 8)); line(c, "cream", t, ws(9, 6, 8), 490, size=220, t1=CUT(9, 8)); small(c, "cream", t, ws(9, 8, 9), 300, 88, t1=CUT(9, 12)); line(c, "cream", t, ws(9, 9, 10), 480, size=210, t1=CUT(9, 12)); small(c, "cream", t, ws(9, 10, 12), 590, 84, t1=CUT(9, 12)); line(c, "cream", t, ws(9, 12, 13), 450, size=230); small(c, "cream", t, ws(9, 13, 15), 610, 88)
def thief(c, t):
    t0, a, no = CUT(9, 15), at(9, 16), at(9, 18); background(c, "coral", t); disc(c, "coral", t, t0 - .1, y=1180, r=420); c.save(); shake(c, t, no, 18); ground(c, 480, 1560, 860, .4); cl = inout(t, no + .02, .3); obj(c, seq("register", 16, 1 - cl), 480, 1170, 1130, sh=.3); u = inout(t, a - .1, max(.3, no - a)) * (1 - inout(t, no, .28)); note(c, mix(500, 900, u), mix(1480, 1080, u) - 90 * math.sin(u * math.pi), 400 * mix(.7, 1, u), rot=-14 + 26 * u, a=clamp((t - a + .12) * 8) * (1 - clamp((t - no - .2) * 8)), bend=.12 * math.sin(t * 9)); c.restore()
    small(c, "coral", t, ws(9, 15, 17), 300, 88); line(c, "coral", t, ws(9, 17, 19), 480, size=190); small(c, "coral", t, ws(9, 19), 590, 88)
def proof(c, t):
    t0, no = CUT(10), at(10, 5); background(c, "green", t); s = out(t, t0, .5); c.save(); c.translate(540, 1170 + 300 * (1 - s)); c.rotate(-4); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-350, -440, 700, 900), 14, 14); c.drawRRect(r.makeOffset(0, 24), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .4), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30))); c.drawRRect(r, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(-350, -400), (350, 400)], [C("#fffdf4").toColor(), C("#eaddc0").toColor()]))); b, w = blob("SABOOT", 8, 96); c.drawTextBlob(b, -w/2, -300, P(AntiAlias=True, Color4f=C(INK))); [c.drawLine(-280, y, 280, y, P(AntiAlias=True, Color4f=C(INK, .22), StrokeWidth=4, PathEffect=skia.DashPathEffect.Make([16, 12], 0))) for y in range(-220, 420, 84)]; c.restore()
    k = clamp((t - t0) / max(.3, no - t0)); x, y = 540 + 230 * math.sin(k * 6.4), mix(950, 1430, k); a = 1 - clamp((t - no) * 5); lx, ly, L = x + .15 * 760, y + .17 * 760, 760
    c.drawCircle(x, y, 160, P(AntiAlias=True, Color4f=C("#ffffff", .35 * a))); obj(c, "lens", lx, ly, L, a=a, sh=.35); mark(c, 540, 1200, "NAHI MILTA", t, no, -9, 120) if t > no else None
    says(c, "green", t, ws(10, 0, 2), ws(10, 2, 3), 300, 260, CUT(10, 3)); small(c, "green", t, ws(10, 3, 4), 300, 88); line(c, "green", t, ws(10, 4, 5), 490, size=220)
def add1(c, t):
    t0, a, f = CUT(11), at(11, 3) - .1, at(11, 5); background(c, "yolk", t); disc(c, "yolk", t, t0 - .2, y=1190, r=410); u = inout(t, f - .06, .55); sw = 5 * math.sin((t - t0) * 3) * math.exp(-(t - t0) * .5); c.save(); c.translate(540, 560); c.rotate(sw); c.translate(-540, -560); obj(c, seq("tag", 24, u), 540, 1150, 1120 * (1 + .06 * spring(t, f + .3, 2.2, .4) * (t > f)), sh=.35); c.restore(); v = into(t, f - .34, .34); s = spring(t, a, 2, .45)
    if t < f + .02: obj(c, seq("rupee", 24, (t * .8) % 1), mix(880, 560, v), mix(860, 1190, v), 260 * s * (1 - .55 * v)); b, w = blob("+", 8, 170); c.drawTextBlob(b, 700 - w/2, 900, P(AntiAlias=True, Color4f=C(RED, clamp(s) * (1 - v))))
    says(c, "yolk", t, ws(11, 0, 1), ws(11, 1, 3), 300, 170, CUT(11, 3)); line(c, "yolk", t, ws(11, 3, 4), 440, size=230); small(c, "yolk", t, ws(11, 5), 555, 100)
def finale(c, t):
    t0, d, fly, e = CUT(12), at(12, 3), at(12, 5), end(12) + .10; background(c, "night", t); beam(c, t, .55); c.drawOval(skia.Rect.MakeXYWH(40, 1420, 1000, 260), P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((540, 1550), 520, [C("#b5742a", .75).toColor(), C("#b5742a", 0).toColor()])))
    R = random.Random(3); N = 9
    for i in range(N):
        a = fly - .1 + i * .11; u = max(0, t - a); x0, y0 = 540 + (i - 4) * 62, 1330 - 12 * abs(i - 4); sgn = 1 if i % 2 else -1; x = x0 + sgn * (420 * u + 520 * u * u); y = y0 - 760 * u + 620 * u * u; ap = clamp((t - t0 - .1 - i * .03) * 6); note(c, x, y - 0 * ap, 330, rot=(i - 4) * 9 + sgn * 90 * u, a=ap * clamp(1.6 - u), bend=.22 * math.sin(t * 7 + i) * clamp(u * 4))
    sq = .05 * math.exp(-max(0, t - d) * 8) * (t > d); s = bounce(t, t0 - .1, .5); obj(c, "gullak", 540, mix(300, 1330, s), 800, sy=1 - sq, sx=1 + sq, sh=.4); v = into(t, d - .45, .45)
    if t < d and t > at(12, 1) - .1: obj(c, "rupee/000", 540, mix(800, 1105, v), 190 * spring(t, at(12, 1) - .1, 2.2, .5), sy=1, sh=0, a=1 - clamp((v - .8) * 5))
    small(c, "night", t, ws(12, 0, 1), 270, 88, t1=CUT(12, 5)); line(c, "night", t, ws(12, 1, 2), 500, size=250, t1=CUT(12, 5)); small(c, "night", t, ws(12, 3, 5), 610, 88, t1=CUT(12, 5)); small(c, "night", t, ws(12, 5, 6), 265, 88, t1=e); line(c, "night", t, ws(12, 6, 7), 520, size=300, lit=True, t1=e); small(c, "night", t, ws(12, 7), 650, 92, t1=e)
    s = spring(t, e + .08, 1.9, .5); bubble(c, 540, 330, "AGLA VIDEO", s, "#1a0f12", "#ffc648", 62, -2); bubble(c, 540, 470, "Chips mein itni hawa kyun?", s, "#c21f3a", BUTTER, 72, -2)

SC = [(0, "cut", cinema), (CUT(2), "chalk", america), (CUT(2, 5), "up", three), (CUT(3), "zoom", winner), (CUT(4), "grow", why), (CUT(5), "up", two99), (CUT(5, 9), "left", three00), (CUT(6), "grow", shadow), (CUT(7), "grow", trick), (CUT(7, 7), "up", board), (CUT(7, 16), "grow", meter), (CUT(7, 19), "left", samedigit), (CUT(8), "zoom", brand), (CUT(9), "chalk", story), (CUT(9, 15), "left", thief), (CUT(10), "grow", proof), (CUT(11), "grow", add1), (CUT(12), "down", finale)]
if __name__ == "__main__": run(SC)
