"""The no-cost EMI film, scene by scene. Every move hangs on a spoken word: at(line, word) is when that word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--from s] [--to s] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import math, random, pathlib, sys
import script; ROOT = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(1, str(ROOT / "gold"))
from motion import *
WORLD.update(
    party=dict(bg=("#5a2a7a", "#301248", "#120420"), disc="#ffd9a0", small="#f6e6ff", big=("#ffffff", "#ffd98a"), glow="#ff5a9a", ring="#f3c878"),
    pink=dict(bg=("#f0588a", "#c0285e", "#640c30"), disc="#ffe6bd", small="#ffe9f0", big=("#fff8ea", "#ffe2a0"), glow="#fff2c0", ring="#ffe3b0"),
    mint=dict(bg=("#d9f2e2", "#a8dcc0", "#5fa888"), disc="#1f5a4a", small="#143a30", big=("#12483a", "#082a20"), glow="#e8602a", ring="#1f5a4a"),
    alarm=dict(bg=("#e8402c", "#b01e12", "#560a06"), disc="#ffe6bd", small="#ffe9dc", big=("#fff8ea", "#ffe2a0"), glow="#fff2c0", ring="#ffe3b0"),
    blue=dict(bg=("#3a7ac0", "#1a4680", "#081c3a"), disc="#f8e6bf", small="#dce9f8", big=("#fff8e4", "#ffdc92"), glow="#ffb14a", ring="#f3c878"),
    lemon=dict(bg=("#ffe06a", "#f8bc26", "#b47a06"), disc="#5a2a7a", small="#3a1a50", big=("#4a1a6a", "#26083a"), glow="#e02a6a", ring="#5a2a7a"),
    cream=dict(bg=("#fdf2dc", "#f4dfb8", "#d2b078"), disc="#c0285e", small="#42201a", big=("#a81e50", "#6a0c30"), glow="#ffd0a0", ring="#c0285e"),
    slate=dict(bg=("#3a4a5a", "#1c2834", "#0a1018"), disc="#f8e6bf", small="#dce6ee", big=("#ffffff", "#ffdc92"), glow="#ffb14a", ring="#f3c878"))
RED, BUTTER, GREEN, PLUM = "#d3202f", "#fff6e2", "#1f8a4a", "#3a1450"
def says(c, w, t, small_, big, y=335, size=230, t1=1e9, lit=False, after=None): d = max(190, size * .74 + 48); small(c, w, t, small_, y, 84, t1=t1); line(c, w, t, big, y + d, size=size, t1=t1, lit=lit); small(c, w, t, after, y + d + 112, 84, t1=t1) if after else None
def loop(name, n, u): q = (u % 1) * n; i = int(q); return f"{name}/{i % n:03d}", f"{name}/{(i + 1) % n:03d}", q - i
def burst(c, t, col, x=540, y=1130, n=18, a=.16):
    for i in range(n): q = i / n * 2 * math.pi + t * .25; p = skia.Path(); p.moveTo(x, y); p.lineTo(x + 1700 * math.cos(q), y + 1700 * math.sin(q)); p.lineTo(x + 1700 * math.cos(q + math.pi / n), y + 1700 * math.sin(q + math.pi / n)); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def txt(c, s, x, y, z, col, a=1., k=1., f=8):
    if a > 0 and k > .02: b, w = blob(s, f, z); c.save(); c.translate(x, y); c.scale(k, k); c.drawTextBlob(b, -w/2, z * .36, P(AntiAlias=True, Color4f=C(col, a))); c.restore()
def card(c, x, y, w, s, rot=0., k=0):
    """a plain made-up note with any number on it"""
    h = w * .46; A, B, I = (("#cfe6c8", "#8fc09a", "#174a32"), ("#f6d9a8", "#e0a85c", "#6a3208"), ("#cfdcf0", "#8fa9d4", "#1a2f66"), ("#f2c4c0", "#d8857e", "#6a1016"), ("#e2cdf0", "#b28fd0", "#3e1a66"))[k % 5]; c.save(); c.translate(x, y); c.rotate(rot); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2, -h/2, w, h), 18, 18); c.drawRRect(r.makeOffset(0, 20), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .34), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))); c.drawRRect(r, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(-w/2, -h/2), (w/2, h/2)], [C(A).toColor(), C(B).toColor(), C(A).toColor()]))); c.save(); c.clipRRect(r, True); [c.drawCircle(w * .30, 0, 26 + i * 17, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=3, Color4f=C(I, .10))) for i in range(24)]; c.restore(); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2 + 18, -h/2 + 18, w - 36, h - 36), 10, 10), P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=5, Color4f=C(I, .8))); z = min(170, 170 * (w * .86) / blob(s, 8, 170)[1]); txt(c, s, 0, -h * .07, z, I); txt(c, "DOLLARS", 0, h * .32, 42, I, .8); c.restore()
def sparks(c, t, t0, x, y, n=26, seed=1, v=900, up=.3):
    u = t - t0
    if not 0 < u < .7: return
    R = random.Random(seed)
    for i in range(n):
        a, s = R.uniform(0, 6.283), v * R.uniform(.3, 1); px, py = x + math.cos(a) * s * u, y + math.sin(a) * s * u - up * s * u + 1500 * u * u; vx, vy = math.cos(a) * s, math.sin(a) * s - up * s + 3000 * u; k = .028; c.drawLine(px, py, px - vx * k, py - vy * k, P(AntiAlias=True, Color4f=C(("#fff2c0", "#ffb040", "#ff7a20")[i % 3], 1 - u / .7), StrokeWidth=6, StrokeCap=P.kRound_Cap))
def coin(c, x, y, w, t=0., k=0., rot=0., **q): obj(c, loop("rupee", 24, t * .55 + k), x, y, w, rot=rot, **q)
def rrect(c, x, y, w, h, r, col, a=1., sh=.3, col2=None):
    R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    if sh: c.drawRRect(R.makeOffset(0, 16), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, sh * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 20)))
    c.drawRRect(R, P(AntiAlias=True, Alphaf=a, Shader=skia.GradientShader.MakeLinear([(0, y), (0, y + h)], [C(col).toColor(), C(col2 or col).toColor()])))
def tick(c, x, y, r, u, col=GREEN):
    if u <= .02: return
    c.save(); c.translate(x, y); c.scale(u, u); c.drawCircle(0, 0, r, P(AntiAlias=True, Color4f=C(col))); p = skia.Path(); p.moveTo(-r * .42, r * .04); p.lineTo(-r * .10, r * .36); p.lineTo(r * .46, -r * .32); c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=r * .20, StrokeCap=P.kRound_Cap, StrokeJoin=P.kRound_Join, Color4f=C(BUTTER))); c.restore()
def left(c, s, x, y, z, col, a=1., f=5): b, w = blob(s, f, z); c.drawTextBlob(b, x, y, P(AntiAlias=True, Color4f=C(col, a))); return w
def right(c, s, x, y, z, col, a=1., f=8): b, w = blob(s, f, z); c.drawTextBlob(b, x - w, y, P(AntiAlias=True, Color4f=C(col, a)))
def slip(c, x, y, w, h, a=1.):
    """a paper receipt with a torn edge"""
    p = skia.Path(); p.moveTo(x, y); n = int(w / 28); [(p.lineTo(x + w * (i + .5) / n, y - 16), p.lineTo(x + w * (i + 1) / n, y)) for i in range(n)]; p.lineTo(x + w, y + h); [(p.lineTo(x + w - w * (i + .5) / n, y + h + 16), p.lineTo(x + w - w * (i + 1) / n, y + h)) for i in range(n)]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .34 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 24))); c.drawPath(p, P(AntiAlias=True, Alphaf=a, Shader=skia.GradientShader.MakeLinear([(x, 0), (x + w, 0)], [C(q).toColor() for q in ("#fffdf6", "#f4ecdc", "#fffaf0")])))
ROWS = (("Bank ka byaaj", "₹541", GREEN), ("dukaan ki chhoot", "- ₹541", GREEN), ("byaaj par GST (18%)", "₹97", RED), ("Processing fee", "₹199", RED), ("fee par GST (18%)", "₹36", RED))

# ---- the film-like shot ----
CINE = HERE / "cinema"; DIP = at(1, 5) - .22; LAST = int((at(2, 0) - .06) * 30) + 7
@functools.lru_cache(12)
def still_(n): f = CINE / f"{n:05d}.png"; return skia.Image.open(str(f)) if f.exists() else None
def film(c, f):
    f = clamp(f, 0, LAST); f = round(f) if f > DIP * 30 else f; i = int(f); A, B = still_(i), still_(min(LAST, i + 1)); r = skia.Rect.MakeWH(W, H)      # whole pictures while the note falls, so nothing ghosts
    if A is None: background(c, "party", 0); return
    c.drawImageRect(A, r, SAMP)
    if B is not None and f - i > .03: c.drawImageRect(B, r, SAMP, P(Alphaf=f - i))
def topshade(c, a=.45): c.drawRect(skia.Rect.MakeWH(W, 880), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 880)], [skia.Color4f(.05, .01, .08, a).toColor(), skia.Color4f(.05, .01, .08, a * .8).toColor(), 0], [0, .6, 1])))
def cinema(c, t): z, m = CUT(1, 3), CUT(1, 5); g = 1 + .07 * inout(t, at(1, 8), 1.1); c.save(); c.translate(540, 1420); c.scale(g, g); c.translate(-540, -1420); film(c, t * 30); c.restore(); topshade(c, .45 + .25 * inout(t, m, .6)); q_ = .62 * inout(t, at(1, 7), .5); c.drawRect(skia.Rect.MakeXYWH(0, 480, W, 620), P(Shader=skia.GradientShader.MakeLinear([(0, 480), (0, 1100)], [skia.Color4f(.05, .01, .08, q_ * v_).toColor() for v_ in (0, 1, 1, 0)], [0, .3, .55, 1]))); line(c, "party", t, ws(1, 0, 2), 400, size=230, t1=z); line(c, "party", t, ws(1, 2, 3), 640, size=290, lit=True, t1=z); line(c, "party", t, ws(1, 3, 4), 400, size=230, t1=m); line(c, "party", t, ws(1, 4, 5), 650, size=300, lit=True, t1=m); small(c, "party", t, ws(1, 5, 6), 230, 100); line(c, "party", t, ws(1, 6, 7), 410, size=240); line(c, "party", t, ws(1, 7, 8), 590, size=190); line(c, "party", t, ws(1, 8), 770, size=180, lit=True)

# ---- scenes ----
def offer(c, t):
    t0, h = CUT(2), at(2, 3); w = "pink"; background(c, w, t); burst(c, t, "#ffd98a", 540, 1240, a=.12); disc(c, w, t, t0 - .15, y=1250, r=430); s = spring(t, t0 - .05, 1.8, .5); obj(c, "phone", 540, 1250, 1040 * s, rot=-5 + 2 * math.sin(t * 2), sh=.4); tag(c, 800, 1500, "₹12,000", t, h - .04, size=118, rot=9); z = CUT(2, 3); small(c, w, t, ws(2, 0, 2), 250, 110); line(c, w, t, ws(2, 2, 3), 480, size=260, t1=z); line(c, w, t, ws(2, 3, 5), 480, size=250, lit=True); small(c, w, t, ws(2, 5, 6), 600, 96)
def months(c, t):
    """six payments; they do add up"""
    t0, a, b = CUT(2, 6), at(2, 8), CUT(2, 10); w = "mint"; background(c, w, t); g = inout(t, b, .45); k = out(t, a - .1, .3)
    for i in range(6):
        u = spring(t, t0 + .02 + i * .075, 2.2, .55); x, y = 200 + (i % 3) * 340, 1050 + (i // 3) * 370
        if u <= .02: continue
        c.save(); c.translate(mix(x, 540, g), mix(y, 1240, g)); c.scale(u * (1 - .35 * g), u * (1 - .35 * g)); a_ = 1 - clamp((g - .55) / .45); rrect(c, -150, -160, 300, 320, 34, "#fffaf0", a_, .28, "#f2e6cc"); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-150, -160, 300, 320), 34, 34); c.save(); c.clipRRect(r, True); c.drawRect(skia.Rect.MakeXYWH(-150, -160, 300, 88), P(Color4f=C("#1f5a4a", a_))); c.restore(); txt(c, f"MAHINA {i + 1}", 0, -116, 44, BUTTER, a_); txt(c, "₹2,000", 0, 44, 84 * (1 + .06 * math.exp(-max(0, t - a - i * .05) * 9) * (t > a + i * .05)), "#a81e50" if t > a else "#a8b8b0", a_ * (.25 + .75 * k)); c.restore()
    v = spring(t, b + .22, 1.9, .5)
    if v > .02: c.save(); c.translate(540, 1240); c.scale(v, v); rrect(c, -430, -190, 860, 380, 60, "#12483a", 1, .4, "#0a3026"); txt(c, "6 × ₹2,000", 0, -88, 92, "#a8dcc0"); txt(c, "₹12,000", 0, 62, 190, "#ffe08a"); c.restore()
    tick(c, 860, 1440, 120, spring(t, at(2, 13) - .02, 2.2, .45)); line(c, w, t, ws(2, 6, 8), 430, size=240, t1=CUT(2, 8)); line(c, w, t, ws(2, 8, 10), 440, size=270, lit=True, t1=b); small(c, w, t, ws(2, 10, 11), 260, 104, t1=CUT(2, 13)); line(c, w, t, ws(2, 11, 13), 480, size=250, t1=CUT(2, 13)); line(c, w, t, ws(2, 13), 470, size=240, lit=True)
def nope(c, t):
    t0, h, z = CUT(3), at(3, 0) + .03, CUT(3, 1); w = "alarm"; background(c, w, t); burst(c, t, "#ffd98a", 540, 1240, a=.10); disc(c, w, t, t0 - .15, y=1240, r=440); c.save(); shake(c, t, h, 28); s = spring(t, t0 - .05, 2, .5); ground(c, 540, 1660, 980, .4); obj(c, "bank", 540, 1270, 1010 * s, sh=.4); c.restore(); line(c, w, t, ws(3, 0, 1), 520, size=360, lit=True, t1=z); line(c, w, t, ws(3, 1, 2), 420, size=260); line(c, w, t, ws(3, 2, 5), 640, size=170, lit=True)
def slice_(c, t):
    """the 12,000 pulled apart"""
    t0, h = CUT(3, 5), at(3, 9); w = "blue"; background(c, w, t); s = out(t, t0 - .06, .45); u = inout(t, h - .30, .45); X, Y, B, HH = 290, 1720, 500, 860; top = 120; c.save(); c.translate(0, 300 * (1 - s)); rrect(c, X, Y - HH + top, B, HH - top, 30, "#ffd98a", 1, .35, "#e8a83a"); txt(c, "dukaan ko", 540, Y - 400, 84, "#4a2a08", f=5); txt(c, "₹11,459", 540, Y - 290, 122, "#4a2a08"); k = -70 * u; rot = -4 * u; c.translate(540 + 40 * u, Y - HH + top / 2 + k); c.rotate(rot); rrect(c, -B/2, -top/2, B, top - 8, 26, "#ff5a6a", 1, .35, "#d3202f"); txt(c, "bank ko ₹541", 0, 0, 74, BUTTER); c.restore(); bubble(c, 540, 1800, "misaal: 16% saalana byaaj", spring(t, at(3, 6) + .1, 2, .6), BUTTER, "#0e2c54", 58); small(c, w, t, ws(3, 5, 9), 235, 104); line(c, w, t, ws(3, 9, 12), 530, size=320, lit=True); small(c, w, t, ws(3, 12), 650, 100)
def hidden(c, t):
    """looking for it on the bill"""
    t0, h = CUT(4), at(4, 2); w = "cream"; background(c, w, t); disc(c, w, t, t0 - .15, y=1260, r=450); s = out(t, t0 - .05, .45); c.save(); c.translate(0, 700 * (1 - s)); c.translate(540, 1270); c.rotate(-3); slip(c, -330, -400, 660, 800); left(c, "BILL", -270, -290, 96, PLUM, f=8); [left(c, a, -270, y, 58, "#5a4a5a") for a, y in (("Phone", -170), ("EMI", -60), ("Byaaj", 50))]; [right(c, a, 270, y, 62, PLUM) for a, y in (("₹12,000", -170), ("6 × ₹2,000", -60))]; right(c, "₹0", 270, 50, 62, GREEN); c.drawLine(-270, 110, 270, 110, P(Color4f=C("#b8a890"), StrokeWidth=5)); left(c, "Total", -270, 210, 76, PLUM, f=8); right(c, "₹12,000", 270, 210, 84, PLUM); c.restore(); k = clamp((t - t0) / max(.8, CUT(4, 5) - t0)); x, y = mix(820, 700, k) + 40 * math.sin(k * 7), mix(1080, 1330, k); c.drawCircle(x, y, 122, P(AntiAlias=True, Color4f=C("#ffffff", .20))); obj(c, "lens", x + .15 * 590, y + .17 * 590, 590, sh=.35); small(c, w, t, ws(4, 0, 2), 260, 110); line(c, w, t, ws(4, 2, 3), 460, size=250); line(c, w, t, ws(4, 3, 5), 670, size=230, lit=True)
def behind(c, t):
    """the shop pays the bank"""
    t0, h, k = CUT(4, 5), at(4, 7), at(4, 8); w = "lemon"; background(c, w, t); burst(c, t, "#fff2c0", 540, 1280, a=.18); s, b = spring(t, t0 - .05, 1.8, .55), spring(t, t0 + .10, 1.8, .55); ground(c, 540, 1660, 1040, .3); obj(c, "bank", 800, 1180, 600 * b, sh=.35); obj(c, "shop", 330, 1430, 700 * s, sh=.4); n = 12
    for i in range(n):
        u = (t - k + .15 - i * .13) / .75
        if 0 < u < 1: x = mix(400, 800, u); y = mix(1400, 1240, u) - 330 * math.sin(u * math.pi); coin(c, x, y, 150 * (1 - .45 * max(0, u - .6) / .4), t * 2, i * .13, sh=.3)
    bubble(c, 420, 1020, "- ₹541", spring(t, h - .03, 2, .5), RED, BUTTER, 96, -5); z = CUT(4, 8); small(c, w, t, ws(4, 5, 7), 240, 110, t1=z); line(c, w, t, ws(4, 7, 8), 505, size=290, lit=True, t1=z); line(c, w, t, ws(4, 8, 9), 380, size=210); small(c, w, t, ws(4, 9, 10), 470, 84); line(c, w, t, ws(4, 10, 11), 640, size=190); small(c, w, t, ws(4, 11, 14), 740, 88)
def other(c, t):
    t0, h = CUT(4, 14), at(4, 18); w = "blue"; background(c, w, t); disc(c, w, t, t0 - .15, x=500, y=1290, r=440); s = spring(t, t0 - .05, 1.8, .55); ground(c, 540, 1690, 900, .4); obj(c, "safe", 540, 1320, 1120 * s, sh=.4)
    for i in range(9):
        u = (t - h + .1 - i * .11) / .55
        if 0 < u < 1: R = random.Random(i); coin(c, 420 + R.uniform(-90, 90), mix(700, 1430, u * u), 130, t * 2, R.random(), rot=R.uniform(-60, 60), sh=.25, a=min(1, (1 - u) * 6, (u) * 6))
    z = CUT(4, 17); line(c, w, t, ws(4, 14, 15), 430, size=250, t1=z); line(c, w, t, ws(4, 15, 17), 640, size=220, lit=True, t1=z); small(c, w, t, ws(4, 17, 18), 215, 100); line(c, w, t, ws(4, 18, 20), 430, size=240, lit=True); small(c, w, t, ws(4, 20, 21), 530, 88); line(c, w, t, ws(4, 21), 700, size=190)
def printer(c, t):
    """but wait: the machine keeps printing"""
    t0, h, f = CUT(5), at(5, 5), at(5, 10); w = "alarm"; background(c, w, t); s = spring(t, t0 - .05, 1.8, .55); p = clamp((t - at(5, 2) + .1) / .5) * .44 + clamp((t - f + .1) / .5) * .56; HH = 560; y0 = 1420 - HH * p; c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1420))
    if p > 0: slip(c, 215, y0, 650, HH + 60); [(left(c, a, 250, y0 + yy, 46, "#5a4a5a"), right(c, b, 830, y0 + yy, 66, col)) for (a, b, col), yy in zip((("byaaj par GST (18%)", "₹97", RED), ("Processing fee", "₹199", RED), ("fee par GST (18%)", "₹36", RED)), (150, 330, 450))]; c.drawLine(250, y0 + 215, 830, y0 + 215, P(Color4f=C("#d8c8b0"), StrokeWidth=4))
    c.restore(); obj(c, "pos", 575, 2150 + 3 * math.sin(t * 90) * (0 < p < 1 and abs(p - .44) > .001), 2000 * s, sh=.4); z, y = CUT(5, 2), CUT(5, 9); line(c, w, t, ws(5, 0, 1), 330, 5, 130, t1=z); line(c, w, t, ws(5, 1, 2), 620, size=330, lit=True, t1=z); small(c, w, t, ws(5, 2, 5), 225, 104, t1=y); line(c, w, t, ws(5, 5, 6), 480, size=290, lit=True, t1=y); line(c, w, t, ws(5, 6, 9), 640, size=150, t1=y); small(c, w, t, ws(5, 9, 10), 250, 104); line(c, w, t, ws(5, 10, 11), 430, size=190); line(c, w, t, ws(5, 11), 640, size=230, lit=True)
def total(c, t):
    t0, h = CUT(6), at(6, 3); w = "lemon"; background(c, w, t); burst(c, t, "#fff2c0", 540, 1280, a=.2 * out(t, h, .3)); s = out(t, t0 - .06, .45); c.save(); shake(c, t, h + .1, 20); c.translate(0, 900 * (1 - s)); c.translate(540, 1290); c.rotate(2 + 1.3 * math.sin((t - t0) * 1.9)); g = 1 + .05 * inout(t, at(6, 1), 1.6); c.scale(g, g); slip(c, -390, -430, 780, 830)
    for i, (a, b, col) in enumerate(ROWS): y = -330 + i * 104; e = clamp((t - t0 - .05 - i * .07) / .2); left(c, a, -335, y, 47, "#5a4a5a", e); right(c, b, 335, y, 60, col, e)
    c.drawLine(-335, 130, 335, 130, P(Color4f=C("#b8a890"), StrokeWidth=6)); left(c, "Aapne zyada diye", -335, 196, 50, PLUM, f=8); k0 = at(6, 1) + .30; n = round(332 * clamp((t - k0) / (h - k0)) ** 1.4); right(c, f"₹{n}", 335, 356, 148, RED if t >= h else "#8a5a68", clamp((t - k0) * 8)); c.restore(); z = CUT(6, 2); line(c, w, t, ws(6, 0, 2), 470, size=200, t1=z); small(c, w, t, ws(6, 2, 3), 225, 104); line(c, w, t, ws(6, 3, 6), 500, size=300, lit=True); small(c, w, t, ws(6, 6, 8), 610, 110)
def nameonly(c, t):
    """the NO falls off"""
    t0, h = CUT(6, 8), at(6, 12) - .05; w = "party"; background(c, w, t); glow_spot(c, 540, 1230, 800, "#ff5a9a", .24); s = spring(t, t0 - .05, 1.7, .5); u = max(0, t - h); c.save(); shake(c, t, h + .42, 20); [c.drawLine(x, 780, x2, y2, P(AntiAlias=True, Color4f=C("#d8b070"), StrokeWidth=9)) for x, x2, y2 in ((400, 330, 1300), (680, 750, 1300))]; obj(c, "signcost", 540, 1440 - 700 * (1 - clamp(s)), 940, rot=1.5 * math.sin(t * 2.1), sh=.45)
    a = min(92, 420 * u * u) if u < .47 else 92; y = 1040 - 700 * (1 - clamp(s)); fall = max(0, u - .30); c.save(); c.translate(540 - 250, y - 120); c.rotate(-1.2 * math.sin(t * 2.1) + a * .35 + 40 * fall); obj(c, "signno", 250 + 60 * fall, 120 + 2600 * fall * fall, 640, sh=.45); c.restore(); c.restore(); [sparks(c, t, h, 300, 940, 20, 4, 700), sparks(c, t, h + .28, 780, 960, 16, 6, 600)]; z = CUT(6, 11); small(c, w, t, ws(6, 8, 9), 260, 104, t1=z); line(c, w, t, ws(6, 9, 11), 480, size=230, t1=z); small(c, w, t, ws(6, 11, 12), 260, 110); line(c, w, t, ws(6, 12), 510, size=310, lit=True)
def secret(c, t):
    t0, h = CUT(7), at(7, 2); w = "slate"; background(c, w, t); beam(c, t, .30); k = spring(t, h - .05, 1.9, .45); c.save(); c.translate(540, 1260); c.rotate(4 * math.sin(t * 2.6)); r = 330 * k; rrect(c, -r, -r * .62, 2 * r, 1.24 * r, 60 * k, "#ffd98a", 1, .5, "#e8a02a") if k > .02 else None; txt(c, "?", 0, 0, 380, PLUM, 1, k); c.restore(); small(c, w, t, ws(7, 0, 2), 240, 110); line(c, w, t, ws(7, 2, 3), 480, size=270, lit=True); line(c, w, t, ws(7, 3, 4), 690, size=230)
def cash(c, t):
    """pay it all at once, and there might have been a discount"""
    t0, h = CUT(7, 4), at(7, 11); w = "mint"; background(c, w, t); disc(c, w, t, t0 - .15, y=1290, r=440); s = spring(t, t0 - .05, 1.8, .55); obj(c, "wallet", 540, 1330, 960 * s, rot=-3 + 1.5 * math.sin(t * 2), sh=.4); g = spring(t, h - .05, 1.7, .4); f = into(t, h + .62, .6)
    if g > .02: c.save(); c.translate(700 + 500 * f, 1010 - 560 * f); c.rotate(10 + 6 * math.sin(t * 5) + 40 * f); c.scale(g, g); rrect(c, -250, -85, 500, 170, 40, "#e8385a", 1, .4, "#b01c40"); c.drawCircle(-205, 0, 18, P(AntiAlias=True, Color4f=C("#5fa888"))); txt(c, "DISCOUNT", 28, 2, 80, BUTTER); c.restore()
    z = CUT(7, 9); small(c, w, t, ws(7, 4, 6), 260, 110, t1=z); line(c, w, t, ws(7, 6, 8), 470, size=260, t1=z); small(c, w, t, ws(7, 8, 9), 590, 100, t1=z); small(c, w, t, ws(7, 9, 11), 250, 110); line(c, w, t, ws(7, 11, 12), 450, size=230, lit=True); line(c, w, t, ws(7, 12), 640, size=180)
def rbi(c, t):
    """its own words, on a plain page"""
    t0, q, e = CUT(8), at(8, 9), at(8, 14); w = "blue"; background(c, w, t); s = out(t, t0 - .06, .5); c.save(); c.translate(540, 1310 + 700 * (1 - s)); c.rotate(-2 + 1.1 * math.sin((t - t0) * 1.5)); rrect(c, -430, -440, 860, 900, 14, "#fffdf6", 1, .45, "#f4ecdc"); left(c, "RBI ka circular", -370, -340, 74, PLUM, f=8); left(c, "17 September 2013", -370, -270, 46, "#7a6a7a"); c.drawLine(-370, -225, 370, -225, P(Color4f=C("#d8c8b0"), StrokeWidth=5)); [rrect(c, -370, -190 + i * 34, 740 - (i % 3) * 110, 12, 6, "#e6dccb", 1, 0) for i in range(4)]; T3 = ("“...the very concept", "of zero percent interest", "is non-existent...”"); u = clamp((t - q + .1) / max(.6, e - q + .3)) * 3
    for i, l in enumerate(T3):
        b, bw = blob(l, 8, 62); y = 40 + i * 88; k = clamp(u - i)
        if k > 0: c.drawRect(skia.Rect.MakeXYWH(-378, y - 60, (bw + 16) * k, 80), P(AntiAlias=True, Color4f=C("#ffe04a")))
        c.drawTextBlob(b, -370, y, P(AntiAlias=True, Color4f=C("#2a1a34")))
    [rrect(c, -370, 280 + i * 34, 740 - (i % 2) * 180, 12, 6, "#e6dccb", 1, 0) for i in range(4)]; c.restore(); z = CUT(8, 9); line(c, w, t, ws(8, 0, 1), 380, size=230, t1=z); small(c, w, t, ws(8, 1, 2), 470, 84, t1=z); line(c, w, t, ws(8, 2, 5), 680, size=250, lit=True, t1=z); small(c, w, t, ws(8, 5, 9), 780, 88, t1=z); line(c, w, t, ws(8, 9, 11), 380, size=190); line(c, w, t, ws(8, 11, 12), 560, size=190); line(c, w, t, ws(8, 12), 750, size=190, lit=True)
def fine(c, t):
    t0, h = CUT(9), at(9, 2); w = "pink"; background(c, w, t); disc(c, w, t, t0 - .15, y=1260, r=440); s = spring(t, t0 - .05, 1.8, .5); obj(c, "phone", 540, 1260, 1040 * s, rot=3 * math.sin(t * 2), sh=.4); tick(c, 790, 1560, 130, spring(t, h + .30, 2.1, .45)); small(c, w, t, ws(9, 0, 1), 260, 110); line(c, w, t, ws(9, 1, 2), 470, size=270); line(c, w, t, ws(9, 2, 4), 680, size=210, lit=True)
def look(c, t):
    """check the total before the button; then back to the shop"""
    t0, h = CUT(9, 4), at(9, 9); w = "lemon"; g = inout(t, h + .75, .5); z = DUR - .2
    if g < 1:
        background(c, w, t); burst(c, t, "#fff2c0", 540, 1280, a=.18); s = spring(t, t0 - .05, 1.8, .55); c.save(); c.translate(540, 1500); c.scale(1.5, 1.5); c.translate(-540, -1500); obj(c, "phone", 540, 1445, 1000 * s, sh=.4); c.restore(); u = inout(t, h - .30, .4); k = spring(t, h - .05, 2, .5); x, y = mix(860, 560, u), mix(1760, 1400, u); obj(c, "lens", x + .15 * 760, y + .17 * 760, 760, sh=.4)
        if k > .02: c.save(); c.translate(x, y); c.scale(k, k); c.drawCircle(0, 0, 158, P(AntiAlias=True, Color4f=C("#fffaf0"))); txt(c, "TOTAL", 0, -56, 54, PLUM); txt(c, "₹12,332", 0, 24, 68, RED); c.restore()
    if g > 0: c.save(); p = skia.Path(); p.addCircle(560, 1400, 1800 * g); c.clipPath(p, True); film(c, 14 * (1 - clamp((t - h - .75) / max(.3, DUR - h - .8)))); topshade(c); c.restore()
    v = w if t < h + 1.02 else "party"; y_ = CUT(9, 9); small(c, v, t, ws(9, 4, 6), 230, 110, t1=y_); small(c, v, t, ws(9, 6, 8), 335, 110, t1=y_); line(c, v, t, ws(9, 8, 9), 530, size=230, t1=y_); line(c, v, t, ws(9, 9, 10), 370, size=260, t1=z); line(c, v, t, ws(9, 10), 590, size=250, lit=True, t1=z)

SC = [(0, "cut", cinema), (CUT(2), "zoom", offer), (CUT(2, 6), "left", months), (CUT(3), "cut", nope), (CUT(3, 5), "up", slice_), (CUT(4), "grow", hidden), (CUT(4, 5), "zoom", behind), (CUT(4, 14), "grow", other), (CUT(5), "up", printer), (CUT(6), "zoom", total), (CUT(6, 8), "grow", nameonly), (CUT(7), "zoom", secret), (CUT(7, 4), "up", cash), (CUT(8), "left", rbi), (CUT(9), "grow", fine), (CUT(9, 4), "zoom", look)]
if __name__ == "__main__": run(SC)
