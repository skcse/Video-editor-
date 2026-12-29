"""The no-cost EMI film with the channel owner's own script: one phone, followed from the shop to the last rupee. Every move hangs on a spoken word: at(line, word) is when that word starts.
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
def loop(name, n, u): q = (u % 1) * n; i = int(q); return f"{name}/{i % n:03d}", f"{name}/{(i + 1) % n:03d}", q - i
def burst(c, t, col, x=540, y=1130, n=18, a=.16):
    for i in range(n): q = i / n * 2 * math.pi + t * .25; p = skia.Path(); p.moveTo(x, y); p.lineTo(x + 1700 * math.cos(q), y + 1700 * math.sin(q)); p.lineTo(x + 1700 * math.cos(q + math.pi / n), y + 1700 * math.sin(q + math.pi / n)); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def txt(c, s, x, y, z, col, a=1., k=1., f=8):
    if a > 0 and k > .02: b, w = blob(s, f, z); c.save(); c.translate(x, y); c.scale(k, k); c.drawTextBlob(b, -w/2, z * .36, P(AntiAlias=True, Color4f=C(col, a))); c.restore()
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

def strike(c, x, y, w, t, t0, z=16):
    """a red line drawn through a price"""
    u = out(t, t0, .28)
    if u > .01: c.drawLine(x - w/2, y + 10, x - w/2 + w * u, y + 10 - 26 * u, P(AntiAlias=True, Color4f=C(RED), StrokeWidth=z, StrokeCap=P.kRound_Cap))
def flow(c, t, t0, p, q, n=12, lift=330, gap=.13, w=150, d=.75):
    """coins thrown from p to q"""
    for i in range(n):
        u = (t - t0 - i * gap) / d
        if 0 < u < 1: coin(c, mix(p[0], q[0], u), mix(p[1], q[1], u) - lift * math.sin(u * math.pi), w * min(1, u * 5) * (1 - .45 * max(0, u - .6) / .4), t * 2, i * .13, sh=.3)
def plate(c, x, y, a, b, u, col="#fffaf0", ink=PLUM, z=92, rot=0.):
    """a label: small words above, a price below"""
    if u <= .02: return
    w = max(blob(a, 5, z * .56)[1], blob(b, 8, z)[1]) + 84; c.save(); c.translate(x, y); c.rotate(rot); c.scale(u, u); rrect(c, -w/2, -z * 1.02, w, z * 2.06, 34, col, 1, .35); txt(c, a, 0, -z * .50, z * .56, ink, f=5); txt(c, b, 0, z * .34, z, ink); c.restore()

# ---- the film-like shot (made for films/emi; only the wait before the camera drops is shorter here) ----
CINE = HERE / "cinema"; OLD = 2.87; DIP = at(1, 3) - .22; LAST = 158; F0 = max(0, (OLD - DIP) * 30)
@functools.lru_cache(12)
def still_(n): f = CINE / f"{n:05d}.png"; return skia.Image.open(str(f)) if f.exists() else None
def film(c, f):
    f = clamp(f, 0, LAST); f = round(f) if f > OLD * 30 else f; i = int(f); A, B = still_(i), still_(min(LAST, i + 1)); r = skia.Rect.MakeWH(W, H)
    if A is None: background(c, "party", 0); return
    c.drawImageRect(A, r, SAMP)
    if B is not None and f - i > .03: c.drawImageRect(B, r, SAMP, P(Alphaf=f - i))
def topshade(c, a=.45): c.drawRect(skia.Rect.MakeWH(W, 880), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 880)], [skia.Color4f(.05, .01, .08, a).toColor(), skia.Color4f(.05, .01, .08, a * .8).toColor(), 0], [0, .6, 1])))
def cinema(c, t):
    m = CUT(1, 3); g = 1 + .07 * inout(t, at(1, 6), 1.1); c.save(); c.translate(540, 1420); c.scale(g, g); c.translate(-540, -1420); film(c, max(0, F0 + t * 30)); c.restore(); topshade(c, .45 + .25 * inout(t, m, .6)); q_ = .62 * inout(t, at(1, 5), .5); c.drawRect(skia.Rect.MakeXYWH(0, 480, W, 620), P(Shader=skia.GradientShader.MakeLinear([(0, 480), (0, 1100)], [skia.Color4f(.05, .01, .08, q_ * v_).toColor() for v_ in (0, 1, 1, 0)], [0, .3, .55, 1])))
    line(c, "party", t, ws(1, 0, 2), 400, size=230, t1=m); line(c, "party", t, ws(1, 2, 3), 640, size=290, lit=True, t1=m); small(c, "party", t, ws(1, 3, 4), 230, 100); line(c, "party", t, ws(1, 4, 5), 410, size=240); line(c, "party", t, ws(1, 5, 6), 590, size=190); line(c, "party", t, ws(1, 6), 770, size=180, lit=True)

# ---- scenes ----
def offer(c, t):
    t0, h = CUT(2), at(2, 3); w = "pink"; background(c, w, t); burst(c, t, "#ffd98a", 540, 1240, a=.12); disc(c, w, t, t0 - .15, y=1250, r=430); s = spring(t, t0 - .05, 1.8, .5); obj(c, "phone", 540, 1250, 1040 * s, rot=-5 + 2 * math.sin(t * 2), sh=.4); tag(c, 800, 1500, "₹12,000", t, h - .04, size=118, rot=9); z = CUT(2, 3); small(c, w, t, ws(2, 0, 2), 250, 110, t1=z); line(c, w, t, ws(2, 2, 3), 480, size=260, t1=z); line(c, w, t, ws(2, 3, 5), 480, size=250, lit=True); small(c, w, t, ws(2, 5, 6), 600, 96)
def months(c, t):
    """six payments; they do add up"""
    t0, a, b, h = CUT(2, 6), at(2, 10), CUT(2, 12), at(2, 14); w = "mint"; background(c, w, t); g = inout(t, b, .45); k = out(t, a - .1, .3)
    for i in range(6):
        u = spring(t, t0 + .02 + i * .075, 2.2, .55); x, y = 200 + (i % 3) * 340, 1050 + (i // 3) * 370
        if u <= .02 or g > .99: continue
        lt = t > a + i * .05; c.save(); c.translate(mix(x, 540, g), mix(y, 1240, g)); c.scale(u * (1 - .35 * g), u * (1 - .35 * g)); a_ = 1 - clamp((g - .55) / .45); rrect(c, -150, -160, 300, 320, 34, "#fffaf0", a_, .28, "#f2e6cc"); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-150, -160, 300, 320), 34, 34); c.save(); c.clipRRect(r, True); c.drawRect(skia.Rect.MakeXYWH(-150, -160, 300, 88), P(Color4f=C("#1f5a4a", a_))); c.restore(); txt(c, f"MAHINA {i + 1}", 0, -116, 44, BUTTER, a_); txt(c, "₹2,000", 0, 44, 84 * (1 + .10 * math.exp(-max(0, t - a - i * .05) * 9) * lt), "#a81e50" if lt else "#a8b8b0", a_ * (.25 + .75 * k)); c.restore()
    v = spring(t, b + .22, 1.9, .5)
    if v > .02: n = 2000 * round(6 * clamp((t - b - .25) / max(.2, h - b - .25))); c.save(); c.translate(540, 1240); c.scale(v, v); rrect(c, -430, -190, 860, 380, 60, "#12483a", 1, .4, "#0a3026"); txt(c, "6 × ₹2,000", 0, -88, 92, "#a8dcc0"); txt(c, inr(n) if n else "₹0", 0, 62, 190 * (1 + .08 * math.exp(-max(0, t - h) * 9) * (t > h)), "#ffe08a"); c.restore()
    tick(c, 860, 1440, 120, spring(t, h + .25, 2.2, .45)); y = CUT(2, 8); z = CUT(2, 13); line(c, w, t, ws(2, 6, 8), 450, size=250, t1=y); small(c, w, t, ws(2, 8, 10), 260, 110, t1=b); line(c, w, t, ws(2, 10, 12), 500, size=290, lit=True, t1=b); line(c, w, t, ws(2, 12, 13), 480, size=300, t1=z); small(c, w, t, ws(2, 13, 14), 260, 110); line(c, w, t, ws(2, 14, 16), 500, size=260, lit=True)
def where(c, t):
    """looking for the interest on the bill"""
    t0 = CUT(2, 16); w = "cream"; background(c, w, t); disc(c, w, t, t0 - .15, y=1290, r=450); s = out(t, t0 - .05, .45); c.save(); c.translate(0, 700 * (1 - s)); c.translate(540, 1300); c.rotate(-3 + 1.2 * math.sin(t * 1.8)); slip(c, -330, -400, 660, 800); left(c, "BILL", -270, -290, 96, PLUM, f=8); [left(c, a, -270, y, 58, "#5a4a5a") for a, y in (("Phone", -170), ("EMI", -60), ("Interest", 50))]; [right(c, a, 270, y, 62, PLUM) for a, y in (("₹12,000", -170), ("6 × ₹2,000", -60))]; right(c, "₹0", 270, 50, 62, GREEN); c.drawLine(-270, 110, 270, 110, P(Color4f=C("#b8a890"), StrokeWidth=5)); left(c, "Total", -270, 210, 76, PLUM, f=8); right(c, "₹12,000", 270, 210, 84, PLUM); c.restore()
    k = inout(t, t0 + .1, max(.8, at(2, 19) - t0)); x, y = mix(860, 745, k) + 26 * math.sin(k * 9), mix(1060, 1330, k); c.drawCircle(x, y, 122, P(AntiAlias=True, Color4f=C("#ffffff", .20))); obj(c, "lens", x + .15 * 590, y + .17 * 590, 590, sh=.35); small(c, w, t, ws(2, 16, 17), 240, 110); line(c, w, t, ws(2, 17, 18), 440, size=250); line(c, w, t, ws(2, 18, 20), 660, size=220, lit=True)
def took(c, t):
    """into the bag today, nothing paid"""
    t0, d, g = CUT(3), at(3, 3), at(3, 5); w = "saffron"; background(c, w, t); burst(c, t, "#fff0cf", 540, 1240, a=.16); s = spring(t, t0 - .05, 1.8, .55); e = into(t, g + .22, .5); X = 540 + 1100 * e; Y = 1380 - 40 * abs(math.sin((t - g) * 9)) * (t > g); r = 5 * e; ground(c, X, 1735, 760 * s, .3); u = into(t, d - .22, .34); py = mix(930, 1290, u) + 26 * math.exp(-max(0, t - d - .12) * 10) * math.sin(max(0, t - d - .12) * 40)
    c.save(); c.translate(X - 540, Y - 1380); obj(c, "bagback", 540, 1380, 1150 * s, rot=r, sh=.4); obj(c, "phone", 540, mix(-300, py, out(t, t0, .4)), 830, rot=mix(-7, 2, u) + r, sh=.25); obj(c, "bagfront", 540, 1380, 1150 * s, rot=r, sh=0); c.restore(); bubble(c, 770, 905, "aaj diya: ₹0", spring(t, d + .25, 2, .6) * (1 - e), BUTTER, "#5a2106", 80, 5 + 2 * math.sin(t * 3))
    z = CUT(3, 3); line(c, w, t, ws(3, 0, 1), 360, size=230, t1=z); small(c, w, t, ws(3, 1, 3), 480, 110, t1=z); line(c, w, t, ws(3, 3, 5), 400, size=270, lit=True); line(c, w, t, ws(3, 5, 7), 600, size=200)
def whopaid(c, t):
    t0, h = CUT(3, 7), at(3, 9); w = "slate"; background(c, w, t); glow_spot(c, 540, 1300, 900, "#ffb14a", .22); s = spring(t, t0 - .05, 1.8, .55); ground(c, 540, 1710, 980, .45); obj(c, "shop", 540, 1340, 1040 * s, sh=.45); u = spring(t, h - .05, 1.9, .5)
    if u > .02: c.save(); c.translate(710, 930); c.rotate(4 + 2 * math.sin(t * 3)); c.scale(u, u); p = skia.Path(); p.moveTo(-90, 60); p.lineTo(-150, 190); p.lineTo(20, 70); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(BUTTER))); rrect(c, -300, -90, 600, 180, 70, BUTTER, 1, .3); txt(c, "Mere paise?", 0, 0, 96, RED); c.restore()
    small(c, w, t, ws(3, 7, 9), 240, 110); line(c, w, t, ws(3, 9, 10), 430, size=230); line(c, w, t, ws(3, 10, 12), 640, size=210, lit=True)
def bankne(c, t):
    t0 = CUT(3, 12); h = t0 + .16; w = "alarm"; background(c, w, t); burst(c, t, "#ffd98a", 540, 1240, a=.12); disc(c, w, t, t0 - .15, y=1240, r=440); c.save(); shake(c, t, h, 26); y = mix(200, 1270, into(t, t0 - .04, .20)); ground(c, 540, 1660, 980, .4 * clamp((t - t0) * 6)); obj(c, "bank", 540, y, 1010, sh=.4); c.restore(); line(c, w, t, ws(3, 12), 530, size=330, lit=True)
def lessp(c, t):
    """the bank pays the shop, but not all of it"""
    t0, n_, k = CUT(4), at(4, 4), at(4, 7); w = "lemon"; background(c, w, t); burst(c, t, "#fff2c0", 540, 1280, a=.18); s, b = spring(t, t0 - .05, 1.8, .55), spring(t, t0 + .06, 1.8, .55); ground(c, 540, 1700, 1040, .3); obj(c, "bank", 790, 1200, 600 * b, sh=.35); obj(c, "shop", 330, 1470, 700 * s, sh=.4); flow(c, t, at(4, 5) - .1, (800, 1200), (380, 1420), 14, 300)
    g = into(t, CUT(4, 5) + .05, .3); u = spring(t, at(4, 1) - .05, 2, .5)
    if u > .02 and g < 1: c.save(); c.translate(0, 700 * g); c.rotate(18 * g); plate(c, 540, 960, "dukaan ko", "₹12,000", u, rot=-3, z=110); strike(c, 540, 1000, 480, t, n_); c.restore()
    plate(c, 540, 960, "dukaan ko", "₹11,500", spring(t, k - .05, 2, .45), "#4a1a6a", "#ffe08a", 118, 2); z = CUT(4, 5); small(c, w, t, ws(4, 0, 2), 230, 104, t1=z); line(c, w, t, ws(4, 2, 4), 440, size=230, t1=z); line(c, w, t, ws(4, 4, 5), 650, size=250, lit=True, t1=z); small(c, w, t, ws(4, 5, 7), 250, 110); line(c, w, t, ws(4, 7, 10), 500, size=270, lit=True)
def takes(c, t):
    """and takes all of it back from you"""
    t0, h = CUT(4, 10), at(4, 14); w = "pink"; background(c, w, t); s, b = spring(t, t0 - .05, 1.8, .55), spring(t, t0 + .06, 1.8, .55); ground(c, 540, 1710, 1040, .3); obj(c, "safe", 760, 1220, 720 * b, sh=.4); obj(c, "wallet", 310, 1510, 640 * s, rot=-6 + 1.5 * math.sin(t * 2), sh=.4); flow(c, t, at(4, 11), (330, 1420), (720, 1270), 14, 330); plate(c, 420, 1000, "aapse", "₹12,000", spring(t, h - .05, 2, .45), "#fffaf0", RED, 118, -3); small(c, w, t, ws(4, 10, 11), 220, 104); line(c, w, t, ws(4, 11, 13), 420, size=220); small(c, w, t, ws(4, 13, 14), 520, 100); line(c, w, t, ws(4, 14), 740, size=250, lit=True)
def gap(c, t):
    """12,000 in, 11,500 out: what is left in between"""
    t0, h, k, e = CUT(5), at(5, 2), at(5, 4), at(5, 8); w = "blue"; background(c, w, t); s = out(t, t0 - .05, .45); g = inout(t, k - .1, .5); B, base, tall, cut = 380, 1720, 880, 220; c.save(); c.translate(0, 900 * (1 - s))
    for x, hh, a, b, c1, c2, ink in ((100, tall - cut * g * 0, "aapse liya", "₹12,000", "#ffb8c8", "#f0708e", "#5a0c24"), (600, tall - cut, "dukaan ko diya", "₹11,500", "#ffe08a", "#e8a83a", "#4a2a08")):
        p = skia.Path(); top = base - hh; rrect(c, x, top, B, hh, 26, c1, 1, .35, c2); zz = [(x + B * i / 12, base - 118 + (18 if i % 2 else -18)) for i in range(13)]; p.moveTo(*zz[0]); [p.lineTo(*q) for q in zz[1:]]; [p.lineTo(q[0], q[1] + 26) for q in zz[::-1]]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C("#1a4680"))); txt(c, a, x + B/2, base - 440, 50, ink, f=5); txt(c, b, x + B/2, base - 350, 92, ink)
    c.restore(); u = spring(t, h - .05, 2, .5); pu = 1 + .03 * math.sin(t * 8)
    if u > .02:
        top = base - tall; X, Y = mix(790, 540, g), mix(top + cut/2 - 6, 930, g); [c.drawLine(100 + B + 20 + i * 30, top + 5, 100 + B + 38 + i * 30, top + 5, P(AntiAlias=True, Color4f=C("#ffdc92", (1 - g) * u), StrokeWidth=6)) for i in range(3)]; c.save(); c.translate(X, Y); q = u * pu * mix(1, 1.32, g); c.scale(q, q); c.rotate(-3 * g); rrect(c, -B/2, -cut/2 + 8, B, cut - 20, 30, "#ff5a6a", 1, .4, "#d3202f"); txt(c, "₹500", 0, -4 - 34 * clamp((t - e + .1) * 6), 128 - 18 * clamp((t - e + .1) * 6), BUTTER); txt(c, "bank ka interest", 0, 56, 46, "#ffe0c8", clamp((t - e + .1) * 6)); c.restore()
    z = CUT(5, 4); small(c, w, t, ws(5, 0, 2), 240, 110, t1=z); line(c, w, t, ws(5, 2, 4), 520, size=320, lit=True, t1=z); small(c, w, t, ws(5, 4, 6), 230, 110); line(c, w, t, ws(5, 6, 8), 410, size=210); line(c, w, t, ws(5, 8), 610, size=230, lit=True)
def whyless(c, t):
    t0, h = CUT(6), at(6, 1); w = "cream"; background(c, w, t); disc(c, w, t, t0 - .15, y=1330, r=450); s = spring(t, t0 - .05, 1.8, .55); ground(c, 540, 1700, 980, .3); obj(c, "shop", 540, 1370, 1000 * s, sh=.4); plate(c, 770, 1540, "dukaan ko", "- ₹500", spring(t, h - .05, 2, .45), RED, BUTTER, 112, 6 + 1.5 * math.sin(t * 3)); line(c, w, t, ws(6, 0, 1), 330, size=190); line(c, w, t, ws(6, 1, 4), 520, size=210); line(c, w, t, ws(6, 4, 5), 735, size=220, lit=True); small(c, w, t, ws(6, 5, 7), 872, 96)
def sold(c, t):
    t0, h = CUT(6, 7), at(6, 10); w = "pink"; background(c, w, t); burst(c, t, "#ffd98a", 540, 1240, a=.12); disc(c, w, t, t0 - .15, y=1290, r=440); s = spring(t, t0 - .05, 1.8, .5); c.save(); shake(c, t, h + .06, 22); obj(c, "phone", 540, 1290, 1040 * s, rot=3 + 1.4 * math.sin(t * 2), sh=.4); mark(c, 540, 1330, "SOLD", t, h + .06, -13, 210); stamp(c, 540, 1330, t, h + .06, 620); c.restore(); flow(c, t, h + .30, (540, 1500), (980, 1900), 7, 420, .09, 130, .7); small(c, w, t, ws(6, 7, 9), 240, 110); line(c, w, t, ws(6, 9, 10), 440, size=230); line(c, w, t, ws(6, 10), 670, size=260, lit=True)
def printer(c, t):
    """the part that is yours"""
    t0, a, b = CUT(7), at(7, 8), at(7, 15); w = "alarm"; background(c, w, t); s = spring(t, t0 - .05, 1.8, .55); p = clamp((t - at(7, 2) + .05) / .5) * .22 + clamp((t - a + .15) / .45) * .42 + clamp((t - b + .15) / .45) * .36; HH = 560; y0 = 1420 - HH * p; mv = any(0 < t - q + .15 < .5 for q in (at(7, 2) - .1, a, b)); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1420))
    if p > 0: slip(c, 215, y0, 650, HH + 60); txt(c, "AAPKA BILL", 540, y0 + 78, 62, PLUM); [(left(c, m, 250, y0 + yy, 54, "#5a4a5a"), left(c, q, 250, y0 + yy + 48, 38, "#9a8a90"), right(c, n, 830, y0 + yy + 18, 92, RED)) for m, q, n, yy in (("interest par GST", "₹500 ka 18%", "₹90", 210), ("processing fee", "misaal, GST milakar", "₹235", 385))]; [c.drawLine(250, y0 + yy, 830, y0 + yy, P(Color4f=C("#d8c8b0"), StrokeWidth=4)) for yy in (125, 305)]
    c.restore(); obj(c, "pos", 575, 2150 + 3 * math.sin(t * 90) * mv, 2000 * s, sh=.4); z, y = CUT(7, 6), CUT(7, 11); small(c, w, t, ws(7, 0, 2), 230, 104, t1=z); line(c, w, t, ws(7, 2, 3), 475, size=280, lit=True, t1=z); line(c, w, t, ws(7, 3, 6), 670, size=180, t1=z); small(c, w, t, ws(7, 6, 8), 225, 104, t1=y); line(c, w, t, ws(7, 8, 9), 430, size=240, t1=y); line(c, w, t, ws(7, 9, 11), 670, size=280, lit=True, t1=y); line(c, w, t, ws(7, 11, 13), 330, size=170); small(c, w, t, ws(7, 13, 15), 440, 96); line(c, w, t, ws(7, 15), 700, size=290, lit=True)
def cost(c, t):
    """the NO falls off, and the price comes down"""
    t0, h, k = CUT(8), at(8, 4) - .05, at(8, 5); w = "party"; background(c, w, t); glow_spot(c, 540, 1230, 800, "#ff5a9a", .24); s = spring(t, t0 - .05, 1.7, .5); u = max(0, t - h); v = spring(t, k - .04, 1.7, .42); c.save(); shake(c, t, h + .42, 20); shake(c, t, k + .06, 24); [c.drawLine(x, 780, x2, y2, P(AntiAlias=True, Color4f=C("#d8b070"), StrokeWidth=9)) for x, x2, y2 in ((400, 330, 1300), (680, 750, 1300))]; up = 150 * inout(t, k - .3, .4); obj(c, "signcost", 540, 1440 - up - 700 * (1 - clamp(s)), 940, rot=1.5 * math.sin(t * 2.1), sh=.45)
    a = min(92, 420 * u * u) if u < .47 else 92; y = 1040 - up * 0 - 700 * (1 - clamp(s)); fall = max(0, u - .30); c.save(); c.translate(540 - 250, y - 120); c.rotate(-1.2 * math.sin(t * 2.1) + a * .35 + 40 * fall); obj(c, "signno", 250 + 60 * fall, 120 + 2600 * fall * fall, 640, sh=.45); c.restore()
    if v > .02: c.save(); c.translate(540, 1640); c.rotate(-3 + 1.6 * math.sin(t * 2.6)); c.scale(v, v); rrect(c, -330, -150, 660, 300, 50, "#ffe08a", 1, .45, "#f0a830"); txt(c, "₹90 + ₹235", 0, -72, 78, "#7a3a08", f=5); txt(c, "₹325", 0, 42, 176, RED); c.restore()
    c.restore(); [sparks(c, t, h, 300, 940, 20, 4, 700), sparks(c, t, h + .28, 780, 960, 16, 6, 600), sparks(c, t, k + .04, 540, 1500, 26, 9, 900)]; z = CUT(8, 5); small(c, w, t, ws(8, 0, 1), 230, 104, t1=z); line(c, w, t, ws(8, 1, 3), 430, size=230, t1=z); line(c, w, t, ws(8, 3, 5), 640, size=220, t1=z); line(c, w, t, ws(8, 5, 9), 500, size=370, lit=True); small(c, w, t, ws(8, 9), 630, 130)
def ask(c, t):
    t0, h = CUT(9), at(9, 3); w = "blue"; background(c, w, t); disc(c, w, t, t0 - .15, y=1330, r=450); s, q = spring(t, t0 - .05, 1.8, .55), spring(t, h - .05, 1.8, .5); obj(c, "phone", 350, 1290, 860 * s, rot=-7 + 1.5 * math.sin(t * 2), sh=.4); obj(c, "wallet", mix(1500, 730, clamp(q) if q < 1 else q), 1540, 640, rot=5 + 1.5 * math.sin(t * 2.3), sh=.4); tag(c, 300, 1590, "₹12,000", t, t0 + .1, size=92, rot=-6); z = CUT(9, 3); small(c, w, t, ws(9, 0, 2), 260, 110, t1=z); line(c, w, t, ws(9, 2, 3), 490, size=280, t1=z); line(c, w, t, ws(9, 3, 5), 340, size=210, lit=True); line(c, w, t, ws(9, 5, 8), 560, size=230)
def cheaper(c, t):
    """perhaps a lower price; then back to the shop"""
    t0, h, e = CUT(9, 8), at(9, 10), at(9, 11); w = "mint"; g = inout(t, e + .62, .5); z = DUR - .2
    if g < 1:
        background(c, w, t); burst(c, t, "#ffffff", 540, 1280, a=.20); disc(c, w, t, t0 - .15, y=1290, r=440); s = spring(t, t0 - .05, 1.8, .55); obj(c, "phone", 540, 1290, 1040 * s, rot=-4 + 1.5 * math.sin(t * 2), sh=.4); f = into(t, h + .22, .45); c.save(); c.translate(0, 900 * f); c.rotate(-10 * f); plate(c, 760, 1540, "EMI par", "₹12,000", spring(t, t0 + .08, 2, .5), z=100, rot=5); strike(c, 760, 1580, 400, t, h - .08); c.restore(); plate(c, 400, 1560, "cash mein", "aur kam?", spring(t, h - .02, 1.9, .45), "#e8602a", BUTTER, 120, -6 + 2 * math.sin(t * 3))
    if g > 0: c.save(); p = skia.Path(); p.addCircle(540, 1300, 1800 * g); c.clipPath(p, True); film(c, F0 + 14 * (1 - clamp((t - e - .62) / max(.3, DUR - e - .67)))); topshade(c); c.restore()
    v = w if t < e + .86 else "party"; small(c, v, t, ws(9, 8, 10), 240, 110, t1=z); line(c, v, t, ws(9, 10, 11), 480, size=300, lit=True, t1=z); line(c, v, t, ws(9, 11), 700, size=230, t1=z)

SC = [(0, "cut", cinema), (CUT(2), "zoom", offer), (CUT(2, 6), "left", months), (CUT(2, 16), "up", where), (CUT(3), "grow", took), (CUT(3, 7), "left", whopaid), (CUT(3, 12), "cut", bankne), (CUT(4), "zoom", lessp), (CUT(4, 10), "left", takes), (CUT(5), "grow", gap), (CUT(6), "up", whyless), (CUT(6, 7), "zoom", sold), (CUT(7), "up", printer), (CUT(8), "zoom", cost), (CUT(9), "grow", ask), (CUT(9, 8), "left", cheaper)]
if __name__ == "__main__": run(SC)
