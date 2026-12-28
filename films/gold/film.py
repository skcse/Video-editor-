"""The gold film, scene by scene. Every move hangs on a spoken word: at(line, word) is when that word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--from s] [--to s] [--jobs 4] [--still 1.2,3.4]"""
import argparse, math, os, pathlib, random, subprocess, sys
import cv2, numpy as np, skia
from motion import *
CUT = lambda l, j=0: at(l, j) - .06
P = skia.Paint
def seq(name, n, u): q = clamp(u) * (n - 1); i = int(q); return f"{name}/{i:03d}", f"{name}/{min(n - 1, i + 1):03d}", q - i
def glow_spot(c, x, y, r, col="#ffb54a", a=.35): c.drawCircle(x, y, r, P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), r, [C(col, a).toColor(), C(col, 0).toColor()])))
def beam(c, t, a=.5, x=540):
    p = skia.Path(); p.moveTo(x - 70, -60); p.lineTo(x + 70, -60); p.lineTo(x + 470, 1560); p.lineTo(x - 470, 1560); p.close(); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 1560)], [C("#ffd89a", a).toColor(), C("#ffd89a", 0).toColor()]), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40)))
def pushin(c, t, t0, k=.012, x=540, y=1130): z = 1 + k * (t - t0); c.translate(x, y); c.scale(z, z); c.translate(-x, -y)
def shake(c, t, t0, a=16): e = math.exp(-max(0, t - t0) * 9) * (t >= t0); c.translate(a * e * math.sin(t * 90), a * e * math.cos(t * 77))
def bubble(c, x, y, s, u, bg="#fff6e2", ink="#7a1630", size=74, rot=0.):
    if u <= 0: return
    b, w = blob(s, 8, size); c.save(); c.translate(x, y); c.rotate(rot); c.scale(u, u); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2 - 40, -size * .72, w + 80, size * 1.5), size * .5, size * .5); c.drawRRect(r.makeOffset(0, 12), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .35), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))); c.drawRRect(r, P(AntiAlias=True, Color4f=C(bg))); c.drawTextBlob(b, -w/2, size * .38, P(AntiAlias=True, Color4f=C(ink))); c.restore()
def mark(c, x, y, s, t, t0, rot=-11, size=150, col="#d3202f"):
    """the wet print a stamp leaves"""
    if t < t0: return
    k = 1 + .35 * math.exp(-(t - t0) * 16); b, w = blob(s, 8, size); c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2 - 42, -size * .66, w + 84, size * 1.36), 26, 26); c.drawRRect(r, P(AntiAlias=True, Color4f=C("#fff6e2", .92))); c.drawRRect(r, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=13, Color4f=C(col))); c.drawTextBlob(b, -w/2, size * .37, P(AntiAlias=True, Color4f=C(col))); c.restore()
def stamp(c, x, y, t, hit, w=560):
    """swings in, thumps at `hit`, leaves"""
    if t < hit - .42 or t > hit + .55: return
    d = into(t, hit - .20, .20) if t < hit else 1 - inout(t, hit + .10, .38); lift = mix(-620, 0, d) if t >= hit - .20 else mix(-1500, -620, out(t, hit - .42, .22)); obj(c, "stamp", x + (1 - d) * 130, y - w * .33 + lift, w, rot=(1 - d) * 14 - 6, sh=.3)

# ---- scenes ----
CINE = HERE / "cinema"; NC = int(CUT(2) * 30) + 8
def cinema(c, t):
    n = min(NC - 1, max(0, int(t * 30))); f = CINE / f"{n:05d}.png"
    if f.exists():
        two = CUT(1, 3) <= n / 30 < CUT(1, 8); g = .66 if two else .82; im = cv2.imread(str(f))[..., :3]; im = cv2.LUT(im, (np.clip((np.arange(256) / 255) ** g * 1.04, 0, 1) * 255).astype(np.uint8)); im = cv2.resize(cv2.cvtColor(im, cv2.COLOR_BGR2RGBA), (W, H), interpolation=cv2.INTER_CUBIC); c.drawImage(skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType), 0, 0)      # brighter, for phone screens
        if two: c.drawRect(skia.Rect.MakeWH(W, H), P(Shader=skia.GradientShader.MakeLinear([(0, 1560), (0, 1800)], [0, skia.Color4f(.02, .01, .01, .97).toColor()])))
    else: background(c, "night", t)
    c.drawRect(skia.Rect.MakeWH(W, H), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 760)], [skia.Color4f(0, 0, 0, .62).toColor(), 0])))
    small(c, "night", t, [(w, -1) for w, _ in ws(1, 0, 2)], 330, 88, t1=CUT(1, 3) - .1); line(c, "night", t, [(w, a - .22) for w, a in ws(1, 2, 3)], 545, size=300, lit=True, t1=CUT(1, 3) - .1); line(c, "night", t, ws(1, 3, 5), 450, size=190, t1=CUT(1, 8) - .04); small(c, "night", t, ws(1, 5, 8), 565, 88, t1=CUT(1, 8) - .04)
    small(c, "night", t, ws(1, 8, 9), 320, 78); line(c, "night", t, ws(1, 9, 11), 480, size=180); small(c, "night", t, ws(1, 11), 580, 78)
def london(c, t):
    t0 = CUT(2); background(c, "cream", t); pushin(c, t, t0, .02, y=1200); disc(c, "cream", t, t0 - .2, y=1230, r=400); s = "1919"; w = blob(s, 8, 470)[1]
    ground(c, 540, 1660, 900, .30); obj(c, "london", 540, 1265, 1130, sh=.25); y0 = at(2, 1); small(c, "cream", t, ws(2, 0, 1), 250, 74); v = int(mix(2026, 1919, out(t, y0 - .15, max(.5, end(2, 3) - y0)))); q = blob(str(v), 8, 290)[1]
    if t > y0 - .15: word(c, str(v), 540 - q/2, 510, 8, 290, WORLD["cream"]["big"], t, y0 - .15, "#ffb054")
    line(c, "cream", t, ws(2, 4, 5), 650, size=140)
def desks(c, t):
    t0 = CUT(2, 5); background(c, "wine", t); glow_spot(c, 540, 1150, 720, a=.28); small(c, "wine", t, ws(2, 5, 6), 335, 84); line(c, "wine", t, ws(2, 6, 7), 510, size=180); pushin(c, t, t0, .06); ground(c, 540, 1420, 1150, .5); obj(c, "desks", 540, 1140, 1230 * (1 + .12 * (1 - out(t, t0, .7))), rot=-2 * (1 - out(t, t0, .8)), sh=0)
def phone(c, t):
    t0 = CUT(2, 7); background(c, "cream", t); disc(c, "cream", t, t0 - .1, r=385); small(c, "cream", t, ws(2, 7, 11), 315, 84); line(c, "cream", t, ws(2, 11, 12), 545, size=250); r = max(0, math.sin((t - t0) * 9)) ** .5 * (t > t0 + .1); ground(c, 560, 1520, 560)
    for k in (-1, 1):
        for i in range(3): u = ((t - t0) * 2.2 + i / 3) % 1; p = skia.Path(); R = 330 + 190 * u; p.addArc(skia.Rect.MakeLTRB(540 - R, 930 - R, 540 + R, 930 + R), (180 if k < 0 else 0) - 24, 48); c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=11, StrokeCap=P.kRound_Cap, Color4f=C("#ffb23a", (1 - u) * r)))
    s = spring(t, t0 - .05); obj(c, "telephone", 540 + 7 * r * math.sin(t * 95), 1120 - 10 * r * abs(math.sin(t * 60)), 960 * mix(.7, 1, s), rot=2.6 * r * math.sin(t * 88) + (1 - s) * 12)
def jhanda(c, t):
    t0 = CUT(2, 12); background(c, "wine", t); disc(c, "wine", t, t0, r=385); small(c, "wine", t, ws(2, 12, 16), 315, 84); line(c, "wine", t, ws(2, 16), 545, size=250); s = spring(t, at(2, 14) - .1, 1.8, .42); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, H)); ground(c, 330, 1600, 380 * s); obj(c, f"flag/{int(t * 26) % 30:03d}", 555, mix(2100, 1190, s), 990, rot=(1 - s) * 18); c.restore()
def rail(c, t):
    c.drawRect(skia.Rect.MakeLTRB(-50, 1430, W + 50, H), P(Shader=skia.GradientShader.MakeLinear([(0, 1430), (0, 1900)], [C("#4a2210").toColor(), C("#140804").toColor()]))); c.drawRect(skia.Rect.MakeLTRB(-50, 1418, W + 50, 1452), P(Shader=skia.GradientShader.MakeLinear([(0, 1418), (0, 1452)], [C("#fbe1a0").toColor(), C("#c98a2c").toColor(), C("#6b3f10").toColor()])))
    for i in range(5): r = skia.Rect.MakeXYWH(26 + i * 210, 1500, 186, 300); c.drawRect(r, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=5, Color4f=C("#c98a2c", .35)))
def flags(c, t):
    t0, up, ru, dn = CUT(3), at(3, 1), at(3, 3), at(3, 6); stop = clamp((t - ru + .05) / .12) * (1 - inout(t, at(3, 4) - .1, .3)); background(c, "night", t); glow_spot(c, 540, 1000, 800, a=.22)
    c.drawRect(skia.Rect.MakeWH(W, H), P(Color4f=C("#b3101f", .42 * stop))); c.save(); shake(c, t, ru)
    for n, i in enumerate((2, 0, 4, 1, 3)):
        a = up - .12 + n * .13; b = dn - .12 + i * .075; h = spring(t, a, 2.0, .45) * (1 - bounce(t, b, .42)); x = 118 + i * 206; obj(c, f"flag/{int(t * 27 + i * 7) % 30:03d}", x + 34, mix(1800, 1250 - 50 * (i == 2), h), 600 if i == 2 else 520, rot=3 * math.sin(t * 5 + i) * h, sh=.3)
    rail(c, t); c.restore(); small(c, "night", t, ws(3, 0, 1), 310, 84, t1=CUT(3, 2)); line(c, "night", t, ws(3, 1, 2), 525, size=240, t1=CUT(3, 2)); small(c, "night", t, ws(3, 2, 3), 290, 84, t1=CUT(3, 4))
    k = 1 + .16 * math.exp(-max(0, t - ru) * 8) * (t > ru); c.save(); c.translate(540, 480); c.scale(k, k); c.translate(-540, -480); line(c, "night", t, ws(3, 3, 4), 550, size=300, col=("#ff6a5a", "#e01f2f"), lit=True, t1=CUT(3, 4)); c.restore(); small(c, "night", t, ws(3, 4, 6), 310, 84); line(c, "night", t, ws(3, 6, 7), 525, size=230)
def pakka(c, t):
    t0, hit = CUT(3, 7), at(3, 8) + .05; background(c, "gold", t); c.save(); shake(c, t, hit, 22); disc(c, "gold", t, t0 - .2, r=390); q = 1 - .07 * math.exp(-max(0, t - hit) * 12) * (t > hit); ground(c, 540, 1360, 900); obj(c, "ingot/013", 540, 1130, 1010 * (1 + .02 * (t - t0)), rot=-1.5 + 1.2 * (t - t0), sy=q, sx=2 - q); stamp(c, 560, 1090, t, hit, 720); mark(c, 540, 1120, "PAKKA", t, hit) if t > hit + .06 else None; c.restore(); small(c, "gold", t, ws(3, 7, 8), 315, 90); line(c, "gold", t, ws(3, 8), 550, size=260)
def duniya(c, t):
    t0 = CUT(4); background(c, "wine", t); glow_spot(c, 540, 1140, 760, a=.42)
    for i in range(4): u = ((t - t0) * .8 + i / 4) % 1; c.drawCircle(540, 1140, 400 + 420 * u, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=5 * (1 - u) + 1, Color4f=C("#ffce7a", .55 * (1 - u))))
    s = spring(t, t0 - .05, 1.7, .6); obj(c, seq("globe", 44, (t - t0) / (CUT(5) - t0 + .3)), 540, 1140, 1010 * mix(.6, 1, s), rot=-6); small(c, "wine", t, ws(4, 0, 3), 330, 84); line(c, "wine", t, ws(4, 3, 5), 490, size=185); small(c, "wine", t, ws(4, 5), 600, 84)
def gone(c, t):
    t0, br = CUT(5), at(5, 3); background(c, "night", t); beam(c, t, .22); small(c, "night", t, ws(5, 0, 3), 340, 88); line(c, "night", t, ws(5, 3, 5), 520, size=210); im = image("desks"); u = max(0, t - br); w = 1150; n = 15; q = im.width() / n; k = w / n; R = random.Random(5)
    if u == 0: ground(c, 540, 1400, 1050, .5)
    for j in range(n):
        for i in range(n):
            x, y = 540 - w/2 + i * k, 1130 - w/2 + j * k; dx, dy, sp, dl = (i - n/2 + R.uniform(-2, 2)), (j - n/2 + R.uniform(-3, 1)), R.uniform(-1, 1), R.random() * .28; v = max(0, u - dl); a = clamp(1 - v * 1.35)
            if a <= 0: continue
            e = 1 - math.exp(-v * 3.2); c.save(); c.translate(x + k/2 + dx * 46 * e, y + k/2 + dy * 40 * e + 700 * v * v); c.rotate(sp * 260 * v); z = 1 - .45 * e; c.scale(z, z); o = 0 if v > 0 else .8; c.drawImageRect(im, skia.Rect.MakeXYWH(i * q, j * q, q, q), skia.Rect.MakeXYWH(-k/2 - o/2, -k/2 - o/2, k + o, k + o), SAMP, P(AntiAlias=v > 0, Alphaf=a)); c.restore()
def computer(c, t):
    t0 = CUT(5, 5); background(c, "wine", t); disc(c, "wine", t, t0, r=400); s = spring(t, t0, 1.8, .55); w = 1060 * mix(.75, 1, s); ground(c, 540, 1480, 640); obj(c, "monitor", 540, 1130, w, sh=.35); f = w / 3.7; cx, cy = 540, 1130 - .27 * f; sw, sh = 3.12 * f, 1.87 * f; r = skia.Rect.MakeXYWH(cx - sw/2, cy - sh/2, sw, sh); c.save(); c.clipRect(r); c.drawRect(r, P(Shader=skia.GradientShader.MakeLinear([(0, r.top()), (0, r.bottom())], [C("#1c1030").toColor(), C("#0b0714").toColor()])))
    X = lambda v: r.left() + v * sw; Y = lambda v: r.top() + v * sh; [c.drawLine(X(0), Y(.2 + i * .16), X(1), Y(.2 + i * .16), P(Color4f=C("#ffffff", .08), StrokeWidth=2)) for i in range(5)]; R = random.Random(9); v = .62; pts = []; prog = (t - t0) * 14
    for i in range(30):
        o = v; v = clamp(v + R.uniform(-.075, .055), .16, .80); a = clamp(prog - i)
        if a <= 0: break
        x = .04 + i * .0225; g = "#38d58a" if v < o else "#ff5a5a"; hi, lo = min(o, v) - .03 - R.random() * .03, max(o, v) + .03 + R.random() * .03; c.drawLine(X(x), Y(hi), X(x), Y(lo), P(Color4f=C(g, a), StrokeWidth=3)); c.drawRect(skia.Rect.MakeLTRB(X(x - .007), Y(min(o, v)), X(x + .007), Y(max(o, v) + .008)), P(Color4f=C(g, a)))
    for i in range(6): y = .20 + i * .125; on = int(t * 7) % 6 == i; rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(X(.745), Y(y - .045), X(.965), Y(y + .05)), 9, 9); c.drawRRect(rr, P(AntiAlias=True, Color4f=C("#ffc048" if on else "#ffffff", .95 if on else .10))); b, tw = blob(["BUY", "SELL"][i % 2], 8, 34); c.drawTextBlob(b, X(.77), Y(y + .022), P(AntiAlias=True, Color4f=C("#2a1206" if on else "#e8dcff"))); [c.drawCircle(X(.885 + q * .026), Y(y + .003), 6, P(AntiAlias=True, Color4f=C("#2a1206" if on else "#e8dcff", .8))) for q in range(3)]
    b, tw = blob("GOLD", 8, 46); c.drawTextBlob(b, X(.04), Y(.115), P(AntiAlias=True, Color4f=C("#ffc048"))); c.drawRect(r, P(Shader=skia.GradientShader.MakeLinear([(r.left(), r.top()), (r.right(), r.bottom())], [C("#ffffff", .16).toColor(), 0, 0], [0, .42, 1]))); c.restore(); small(c, "wine", t, ws(5, 5, 7), 330, 84); line(c, "wine", t, ws(5, 7, 9), 490, size=170); small(c, "wine", t, ws(5, 9, 11), 600, 84)
def clocks(c, t):
    t0 = CUT(5, 11); background(c, "cream", t); small(c, "cream", t, ws(5, 11, 13), 315, 88); line(c, "cream", t, ws(5, 13, 15), 520, size=220)
    for x, y, h, m, lab, a in ((335, 1040, 10, 30, "10:30", at(5, 13)), (745, 1330, 15, 0, "3:00", at(5, 14))):
        s = spring(t, a - .22, 1.9, .5)
        if s <= 0: continue
        w = 610 * s; obj(c, "clock", x, y, w, sh=.35); u = out(t, a - .2, 1.0); mins = (h * 60 + m) - (1 - u) * 400; c.save(); c.translate(x, y); c.scale(s, s)
        for ang, L, wd in ((mins / 720 * 360, 118, 17), (mins / 60 * 360, 172, 11)): c.save(); c.rotate(ang); c.drawLine(5, 28, 5, -L + 8, P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .22), StrokeWidth=wd, StrokeCap=P.kRound_Cap)); c.drawLine(0, 26, 0, -L, P(AntiAlias=True, Color4f=C("#2a1216"), StrokeWidth=wd, StrokeCap=P.kRound_Cap)); c.restore()
        c.drawCircle(0, 0, 15, P(AntiAlias=True, Color4f=C("#c98a2c"))); c.restore()
    for x, y, lab, a in ((255, 1275, "10:30", at(5, 13)), (820, 1560, "3:00", at(5, 14))): bubble(c, x, y, lab, spring(t, a + .1, 2.2, .5), "#a31f40", "#fff6e2", 72, -5 if x < 540 else 5)
    line(c, "cream", t, ws(5, 15), 690, size=110)
def dollar(c, t):
    t0 = CUT(6); background(c, "wine", t); disc(c, "wine", t, t0, r=400); s = spring(t, t0, 1.6, .5); a = 5 * math.sin((t - t0) * 2.4); ground(c, 540, 1580, 520); obj(c, "coin/000", 540, 1130 + 12 * math.sin(t * 2), 850 * s, rot=(1 - s) * -70 + a * .6, sx=math.cos(math.radians(a * 3))); small(c, "wine", t, ws(6, 0, 4), 340, 84); line(c, "wine", t, ws(6, 4, 6), 510, size=190)
def cloud(c, x, y, s, a=.5): [c.drawCircle(x + dx * s, y + dy * s, r * s, P(AntiAlias=True, Color4f=C("#fff3dc", a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9))) for dx, dy, r in ((0, 0, 70), (75, 12, 54), (-78, 14, 50), (30, -36, 52), (130, 24, 34))]
def flight(c, t):
    t0, b = CUT(6, 6), at(6, 9); background(c, "saffron", t); c.drawCircle(540, 1130, 420, P(AntiAlias=True, Color4f=C("#fff0cf", .95))); [cloud(c, (1300 - ((t - t0) * v + i * 430) % 1700), y, s, .8) for i, (y, s, v) in enumerate(((820, .8, 260), (1420, 1.2, 420), (1050, .6, 190), (1620, 1.6, 560)))]
    u = out(t, t0 - .1, 1.1); x = mix(-600, 560, u) + 26 * (t - t0); y = 1000 + 22 * math.sin(t * 2.6); r = -5 + 2.4 * math.sin(t * 2.1); sw = 7 * math.sin(t * 2.6 - 1) + (1 - u) * 24; c.save(); c.translate(x - 10, y + 60); c.rotate(sw); [c.drawLine(q * 30, 0, q * 150, 240, P(AntiAlias=True, Color4f=C("#5a2106"), StrokeWidth=6)) for q in (-1, 1)]; obj(c, "ingot/017", 0, 300, 480, sh=.3); flip = clamp((t - b) / .3); k = abs(math.cos(flip * math.pi)); c.save(); c.translate(170, 330); c.scale(max(.05, k), 1); tag(c, 0, 0, "$" if flip < .5 else "₹?", t, t0 - 1, size=92); c.restore(); c.restore(); obj(c, "plane", x, y, 980, rot=r, sh=.25)
    small(c, "saffron", t, ws(6, 6, 8), 330, 88, col="#4a1a04"); line(c, "saffron", t, ws(6, 8, 10), 500, size=190); small(c, "saffron", t, ws(6, 10), 610, 88, col="#4a1a04")
def flipcoin(c, t):
    t0, f = CUT(7), at(7, 2) - .1; e = at(7, 4) + .12; background(c, "cream", t); disc(c, "cream", t, t0 - .2, r=400); u = inout(t, f, e - f); y = 1130 - 240 * math.sin(clamp((t - f) / (e - f)) * math.pi); ground(c, 540, 1590, 560 - .6 * (1130 - y), .3); obj(c, seq("coin", 30, u), 540, y, 850, rot=3 * math.sin(t * 2)); small(c, "cream", t, ws(7, 0, 1), 320, 84); line(c, "cream", t, ws(7, 1, 2), 540, size=240, t1=f); small(c, "cream", t, ws(7, 2, 4), 660, 84); line(c, "cream", t, ws(7, 4, 5), 540, size=240)
def tarazu(c, t):
    t0, k, m = CUT(7, 5), at(7, 6), at(7, 8); background(c, "wine", t); disc(c, "wine", t, t0 - .1, r=400); u = .5 + .5 * spring(t, k - .1, .9, .32); ground(c, 540, 1560, 620); obj(c, seq("balance", 21, u), 540, 1190, 1060, sh=.3); g = out(t, m, .9)
    c.save(); c.translate(905, 1000 + 40 * (u - .5)); [c.drawPath(ar(26 + 90 * g * (1 - i * .3)), P(AntiAlias=True, Color4f=C("#ffce62", clamp((t - m) * 4) * (1 - i * .4)))) for i in range(1)] if t > m else None; c.restore(); small(c, "wine", t, ws(7, 5, 6), 320, 84, t1=CUT(7, 7)); line(c, "wine", t, ws(7, 6, 7), 530, size=230, t1=CUT(7, 7)); small(c, "wine", t, ws(7, 7, 9), 325, 84); line(c, "wine", t, ws(7, 9), 530, size=220)
def ar(h): p = skia.Path(); p.moveTo(0, -h - 70); p.lineTo(62, -h); p.lineTo(26, -h); p.lineTo(26, 40); p.lineTo(-26, 40); p.lineTo(-26, -h); p.lineTo(-62, -h); p.close(); return p
def tax(c, t):
    t0, h1, h2 = CUT(8), at(8, 3) + .04, at(8, 8) + .04; background(c, "cream", t); c.save(); disc(c, "cream", t, t0 - .2, r=390); ground(c, 540, 1300, 900); q = 1 - .07 * (math.exp(-max(0, t - h1) * 12) * (t > h1) + math.exp(-max(0, t - h2) * 12) * (t > h2)); obj(c, "ingot/022", 540, 1080, 960 * (1 + .012 * (t - t0)), sy=q); mark(c, 415, 1010, "TAX 15%", t, h1, -10, 92) if t > h1 + .05 else None; mark(c, 690, 1180, "GST 3%", t, h2, 8, 92, "#1f6b4a") if t > h2 + .05 else None; stamp(c, 420, 1000, t, h1, 640); stamp(c, 690, 1170, t, h2, 560); c.restore()
    v = 100 + 15 * out(t, h1, .5) + 3.45 * out(t, h2, .4); bubble(c, 540, 1470, f"₹{int(v)}", spring(t, t0 + .15, 2.2, .5) * (1 + .12 * math.exp(-max(0, t - h1) * 7) * (t > h1) + .12 * math.exp(-max(0, t - h2) * 7) * (t > h2)), "#fff6e2", "#7a1630", 150); small(c, "cream", t, ws(8, 0, 3), 290, 84, t1=CUT(8, 5)); line(c, "cream", t, ws(8, 3, 4), 560, size=300, t1=CUT(8, 5)); small(c, "cream", t, ws(8, 5, 8), 290, 84); line(c, "cream", t, ws(8, 8), 560, size=300)
def total(c, t):
    t0, a, b = CUT(9), at(9, 1), at(9, 8); background(c, "night", t); beam(c, t, .30); base, x, w = 1640, 540, 330; g = out(t, a - .1, .8) * 560; r = out(t, b - .1, .35) * 150; o = out(t, b + .12, .35) * 52; ground(c, 540, 1650, 620, .8); y = base
    for h, (c0, c1), lab, ink in ((g, ("#ffe08a", "#c9821a"), "sona", "#4a2006"), (r, ("#f2495a", "#8f1022"), "tax", "#fff0e0"), (o, ("#49b486", "#175a3e"), "GST", "#fff0e0")):
        if h < 2: continue
        q = skia.Rect.MakeLTRB(x - w/2, y - h, x + w/2, y - 3); c.drawRRect(skia.RRect.MakeRectXY(q, 10, 10), P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(x - w/2, 0), (x + w/2, 0)], [C(c1).toColor(), C(c0).toColor(), C(c1).toColor()], [0, .36, 1]))); y -= h
        if h > 44: z = min(64, h * .62); bb, bw = blob(lab, 8, z); c.drawTextBlob(bb, x - bw/2, y + h/2 + z * .34, P(AntiAlias=True, Color4f=C(ink)))
    obj(c, "ingot/020", x, y - 74, 400, sh=.35); small(c, "night", t, ws(9, 0, 1), 300, 80, t1=CUT(9, 8)); line(c, "night", t, ws(9, 1, 5), 460, size=140, t1=CUT(9, 8)); small(c, "night", t, ws(9, 5, 8), 590, 84, t1=CUT(9, 8)); number(c, "night", t, b - .05, .7, 100, 118, 520, 330); small(c, "night", t, ws(9, 11), 630, 88)
def mumbai(c, t):
    t0 = CUT(10); background(c, "saffron", t); pushin(c, t, t0, .02); disc(c, "saffron", t, t0 - .2, y=1160, r=410, col="#7a1630"); ground(c, 540, 1540, 1050); obj(c, "gateway", 540, 1170, 1150, sh=.25); small(c, "saffron", t, ws(10, 0, 2), 310, 88, col="#4a1a04"); line(c, "saffron", t, ws(10, 2, 3), 530, size=240); small(c, "saffron", t, ws(10, 3, 6), 640, 88, col="#4a1a04")
def dealers(c, t):
    t0, g = CUT(10, 6), at(10, 12); background(c, "wine", t); disc(c, "wine", t, t0, r=360); j = into(t, g, .35); r = max(0, math.sin((t - t0) * 10)) ** .5 * (t < g); s = spring(t, t0, 1.9, .5) * (1 - into(t, g + .1, .25)); ground(c, 540, 1470, 480 * s); obj(c, "telephone", 540 + 6 * r * math.sin(t * 95), 1130, 820 * s, rot=2.4 * r * math.sin(t * 88))
    for i, (x, y) in enumerate(((215, 850), (865, 830), (180, 1190), (900, 1180), (285, 1520), (800, 1520))): bubble(c, mix(x, 540, j), mix(y + 10 * math.sin(t * 2 + i), 1130, j), "₹ ?", spring(t, at(10, 7) - .05 + i * .11, 2.2, .45) * (1 - .7 * j) * (j < 1), size=82, rot=(-6, 5, 4, -5, -4, 6)[i])
    q = spring(t, g + .3, 1.9, .5)
    if q > 0:
        c.save(); c.translate(540, 1130); c.scale(q, q); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-450, -230, 900, 460), 44, 44); c.drawRRect(r.makeOffset(0, 24), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .45), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26))); c.drawRRect(r, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, -230), (0, 230)], [C("#ffe19a").toColor(), C("#b87411").toColor()]))); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-424, -204, 848, 408), 30, 30), P(AntiAlias=True, Color4f=C("#14090b"))); b, w = blob("AAJ KA RATE", 8, 66); c.drawTextBlob(b, -w/2, -100, P(AntiAlias=True, Color4f=C("#ffc048")))
        X = -372
        for i, ch in enumerate("₹#,##,###"):
            d = ch; adv = 60 if ch == "," else 92
            if ch == "#": d = "1" if i == 1 else str((int(t * 17 + i * 3) * 7 + i) % 10); rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(X, -30, 82, 170), 12, 12); c.drawRRect(rr, P(AntiAlias=True, Color4f=C("#2c1518"))); f = .5 if i == 1 else (t * 17 + i * .3) % 1; c.save(); c.clipRRect(rr, True); bb, bw = blob(d, 8, 140); c.drawTextBlob(bb, X + 41 - bw/2, 108 + (f - .5) * 26, P(AntiAlias=True, Color4f=C("#ffd98a"))); c.restore()
            else: bb, bw = blob(d, 8, 140 if ch == "₹" else 110); c.drawTextBlob(bb, X + 6, 108, P(AntiAlias=True, Color4f=C("#ffc048")))
            X += adv
        c.restore()
    small(c, "wine", t, ws(10, 6, 9), 340, 84, t1=g - .1); line(c, "wine", t, ws(10, 9, 12), 500, size=150, t1=g - .1); small(c, "wine", t, ws(10, 12, 15), 340, 84); line(c, "wine", t, ws(10, 15), 510, size=180)
def sunaar(c, t):
    t0 = CUT(11); background(c, "cream", t); pushin(c, t, t0, .015); disc(c, "cream", t, t0 - .2, r=400); s = spring(t, t0 - .05, 1.8, .6); ground(c, 540, 1500, 900); obj(c, "jewels", 540, 1150, 1120 * mix(.8, 1, s))
    for i, (x, y) in enumerate(((330, 960), (700, 1330), (420, 1120), (820, 1240))): u = ((t * .9 + i * .31) % 1); z = math.sin(u * math.pi) ** 4 * 46; p = skia.Path(); [p.lineTo(x + math.cos(q * math.pi / 4) * (z if q % 2 == 0 else z * .16), y + math.sin(q * math.pi / 4) * (z if q % 2 == 0 else z * .16)) if q else p.moveTo(x + z, y) for q in range(8)]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C("#fffbe8")))
    small(c, "cream", t, ws(11, 0, 2), 325, 84, t1=CUT(11, 3)); line(c, "cream", t, ws(11, 2, 3), 530, size=220, t1=CUT(11, 3)); small(c, "cream", t, ws(11, 3, 8), 340, 84); line(c, "cream", t, ws(11, 8), 510, size=170); tag(c, 850, 960, "+ ₹", t, at(11, 8) - .1, size=110, rot=-6)
def jawab(c, t):
    t0, n = CUT(12), at(12, 6); background(c, "wine", t); disc(c, "wine", t, t0, r=385); s = spring(t, t0, 1.8, .45); u = max(0, t - n); y = 1130 + (-900 * u + 2300 * u * u if u else 8 * math.sin(t * 3)); ground(c, 540, 1420, 700 * s * (1 - clamp(u * 3))); obj(c, "bowler", 540 + 420 * u, y, 900 * s, rot=-5 + 330 * u)
    if u: k = out(t, n, .25); [c.drawLine(540 - q * 210 * k, 1130 - 210 * k, 540 + q * 210 * k, 1130 + 210 * k, P(AntiAlias=True, Color4f=C("#d3202f"), StrokeWidth=64, StrokeCap=P.kRound_Cap)) for q in (-1, 1)]
    small(c, "wine", t, ws(12, 0, 2), 320, 84, t1=CUT(12, 3)); line(c, "wine", t, ws(12, 2, 3), 530, size=230, t1=CUT(12, 3)); small(c, "wine", t, ws(12, 3, 6), 310, 84); line(c, "wine", t, ws(12, 6, 7), 545, size=260)
def four(c, t):
    t0, z = CUT(12, 7), at(12, 12); background(c, "night", t); glow_spot(c, 540, 1130, 700, a=.40); pos = ((225, 860), (855, 860), (235, 1430), (845, 1430)); w = [at(12, i) for i in (7, 8, 9, 11)]
    for (x, y), a in zip(pos, w):
        u = out(t, a, .4)
        if u > 0: c.drawLine(x, y, mix(x, 540, u), mix(y, 1140, u), P(AntiAlias=True, Style=P.kStroke_Style, Color4f=C("#ffce62", .9), StrokeWidth=9, StrokeCap=P.kRound_Cap, PathEffect=skia.DashPathEffect.Make([2, 22], -t * 90)))
    p = 1 + .05 * math.sin(t * 6) + .22 * math.exp(-max(0, t - z) * 6) * (t > z); obj(c, seq("ingot", 36, .5 + .3 * math.sin(t * 1.2)), 540, 1140, 500 * p, sh=.5)
    for (x, y), a, n, s in zip(pos, w, ("london", "coin/000", "stamp", "jewels"), (430, 330, 370, 440)): k = spring(t, a - .08, 2.1, .45); c.drawCircle(x, y, 190 * k, P(AntiAlias=True, Color4f=C("#7a1630"))) if k > 0 else None; c.drawCircle(x, y, 204 * k, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=4, Color4f=C("#ffce62", .8))) if k > 0 else None; obj(c, n, x, y - 6, s * k)
    for i, a in enumerate(w): line(c, "night", t, [ws(12, [7, 8, 9, 11][i], [8, 9, 10, 12][i])[0]], 520, size=230, t1=(w + [z])[i + 1] - .12)
    small(c, "night", t, ws(12, 12, 13), 305, 88); line(c, "night", t, ws(12, 13), 540, size=260)
def bill(c, t):
    t0, s1, s2 = CUT(13), at(13, 5), at(13, 8); background(c, "cream", t); disc(c, "cream", t, t0 - .2, r=410); u = out(t, t0 - .05, .9); h = 960 * u; c.save(); c.translate(540, 700); c.rotate(-3 + 1.2 * math.sin(t * 1.6)); p = skia.Path(); p.moveTo(-320, 0); p.lineTo(320, 0); p.lineTo(320, h)
    for i in range(16): p.lineTo(320 - (i + .5) * 40, h + 20); p.lineTo(320 - (i + 1) * 40, h)
    p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=skia.Color4f(.1, 0, 0, .35), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30))); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(-320, 0), (320, 0)], [C("#fffdf6").toColor(), C("#f3ead6").toColor()]))); c.save(); c.clipPath(p, True)
    b, w = blob("SUNAAR KA BILL", 8, 56); c.drawTextBlob(b, -w/2, 100, P(AntiAlias=True, Color4f=C("#2a1216"))); [c.drawLine(-270, y, 270, y, P(AntiAlias=True, Color4f=C("#2a1216", .45), StrokeWidth=3, PathEffect=skia.DashPathEffect.Make([12, 9], 0))) for y in (140, 660)]
    for y, n, bar, a, col in ((250, "Sona", 250, s1, "#ffc648"), (400, "Making charge", 170, s2, "#ff8f7a"), (550, "GST", 110, s2 + .15, "#ff8f7a")):
        k = out(t, a - .05, .35)
        if k > 0: c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-290, y - 68, -290 + 580 * k, y + 36), 18, 18), P(AntiAlias=True, Color4f=C(col, .9)))
        b, w = blob(n, 8, 54); c.drawTextBlob(b, -262, y, P(AntiAlias=True, Color4f=C("#2a1216"))); b, w = blob("₹ ?", 8, 62); c.drawTextBlob(b, 258 - w, y + 2, P(AntiAlias=True, Color4f=C("#a31f40")))
    b, w = blob("Kul", 8, 74); c.drawTextBlob(b, -262, 780, P(AntiAlias=True, Color4f=C("#2a1216"))); b, w = blob("₹ ???", 8, 74); c.drawTextBlob(b, 258 - w, 780, P(AntiAlias=True, Color4f=C("#2a1216"))); c.restore(); c.restore()
    small(c, "cream", t, ws(13, 0, 2), 300, 84, t1=CUT(13, 5)); line(c, "cream", t, ws(13, 2, 5), 440, size=140, t1=CUT(13, 5)); small(c, "cream", t, ws(13, 5, 7), 285, 84, t1=CUT(13, 8)); line(c, "cream", t, [(w + "?", a) for w, a in ws(13, 7, 8)], 480, size=210, t1=CUT(13, 8)); small(c, "cream", t, ws(13, 8, 11), 285, 84); line(c, "cream", t, [(w + "?", a) for w, a in ws(13, 11)], 480, size=210)
def finale(c, t):
    t0, e = CUT(14), end(14) + .10; background(c, "night", t); beam(c, t, .55); c.drawOval(skia.Rect.MakeXYWH(40, 1330, 1000, 260), P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((540, 1460), 520, [C("#b5742a", .75).toColor(), C("#b5742a", 0).toColor()])))
    for n, (i, x, y, w) in enumerate(((0, 175, 1290, 330), (4, 905, 1290, 330), (1, 335, 1240, 380), (3, 745, 1240, 380), (2, 540, 1200, 440))): u = bounce(t, t0 + .02 + n * .07, .5); ground(c, x, y + w * .30, w, .6 * u); obj(c, "bowler", x, mix(-300, y, u), w, rot=2.5 * math.sin(t * 2 + i), sh=.3)
    obj(c, seq("ingot", 36, .5 + .4 * math.sin(t * 1.1)), 540, 1450, 430, sh=.5); small(c, "night", t, ws(14, 0, 3), 340, 88, t1=e); line(c, "night", t, ws(14, 3, 5), 510, size=190, t1=e); small(c, "night", t, ws(14, 5), 620, 88, t1=e)
    s = spring(t, e + .08, 1.9, .5); bubble(c, 540, 330, "AGLA VIDEO", s, "#1a0f12", "#ffc648", 62, -2); bubble(c, 540, 470, "₹99 kyun, ₹100 nahi?", s, "#c21f3a", "#fff6e2", 92, -2)

SC = [(0, "cut", cinema), (CUT(2), "chalk", london), (CUT(2, 5), "up", desks), (CUT(2, 7), "zoom", phone), (CUT(2, 12), "grow", jhanda), (CUT(3), "left", flags), (CUT(3, 7), "zoom", pakka), (CUT(4), "grow", duniya), (CUT(5), "down", gone), (CUT(5, 5), "grow", computer), (CUT(5, 11), "up", clocks), (CUT(6), "grow", dollar), (CUT(6, 6), "left", flight), (CUT(7), "grow", flipcoin), (CUT(7, 5), "grow", tarazu), (CUT(8), "grow", tax), (CUT(9), "up", total), (CUT(10), "chalk", mumbai), (CUT(10, 6), "grow", dealers), (CUT(11), "grow", sunaar), (CUT(12), "grow", jawab), (CUT(12, 7), "zoom", four), (CUT(13), "up", bill), (CUT(14), "down", finale)]
VIG = P(Shader=skia.GradientShader.MakeRadial((540, 940), 1250, [0, 0, skia.Color4f(0, 0, 0, .30).toColor()], [0, .62, 1]))
def frame(t):
    s = surf(); c = s.getCanvas(); c.drawImage(compose(SC, t), 0, 0); c.drawRect(skia.Rect.MakeWH(W, H), VIG); grain(c, t); return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
ENC = ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
def part(a, b, path):
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *ENC, path], stdin=subprocess.PIPE)
    for n in range(a, b): p.stdin.write(np.ascontiguousarray(frame(n / FPS)).tobytes())
    p.stdin.close(); return p.wait()

if __name__ == "__main__":
    q = argparse.ArgumentParser(); q.add_argument("out"); q.add_argument("--audio"); q.add_argument("--from", dest="a", type=float, default=0); q.add_argument("--to", dest="b", type=float, default=DUR); q.add_argument("--jobs", type=int, default=4); q.add_argument("--still"); q.add_argument("--part", nargs=2, type=int); q.add_argument("--w", type=int, default=270); o = q.parse_args()
    if o.still:
        from PIL import Image
        ts = [float(x) for x in o.still.split(",")]; col = min(10, len(ts)); h = o.w * 16 // 9; sh = Image.new("RGB", (o.w * col, h * -(-len(ts) // col))); [sh.paste(Image.fromarray(frame(t)).resize((o.w, h), Image.LANCZOS), (i % col * o.w, i // col * h)) for i, t in enumerate(ts)]; sh.save(o.out); sys.exit()
    if o.part: sys.exit(part(*o.part, o.out))
    a, b = int(o.a * FPS), int(o.b * FPS); k = o.jobs * 2; ed = [a + (b - a) * i // k for i in range(k + 1)]; tmp = [f"{o.out}.{i}.mkv" for i in range(k)]; run = []; todo = list(range(k))
    while todo or run:
        while todo and len(run) < o.jobs: i = todo.pop(0); run.append(subprocess.Popen([sys.executable, __file__, tmp[i], "--part", str(ed[i]), str(ed[i + 1])]))
        r = run.pop(0); assert r.wait() == 0
    lst = f"{o.out}.txt"; open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in tmp)); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, *(["-ss", str(o.a), "-i", o.audio, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-shortest"] if o.audio else []), "-c:v", "copy", "-movflags", "+faststart", o.out], check=True); [os.remove(x) for x in (*tmp, lst)]
