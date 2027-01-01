"""The motion engine of ../gold/motion.py, set up for a wide screen (1920 x 1080), with a few more tools for long videos."""
import functools, math, pathlib, random, re, sys
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "gold"))
import motion as M
from motion import *
W = M.W = 1920; H = M.H = 1080; CX, CY = 960, 540
M.VIG = P(Shader=skia.GradientShader.MakeRadial((960, 500), 1320, [0, 0, skia.Color4f(0, 0, 0, .34).toColor()], [0, .58, 1]))
@functools.lru_cache(200)
def _font(face, size): f = skia.Font(M.F8 if face == 8 else M.F5, size); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); f.setHinting(skia.FontHinting.kNone); f.setLinearMetrics(True); f.setBaselineSnap(False); return f
M.font = _font                                   # no hinting, so slowly moving words do not tremble
_n = lambda s: re.sub(r"[^\u0900-\u097F]", "", s).replace("़", "")
def A(l, w=None, n=1):
    """when a spoken word starts: A(3, "ख़र्चा") is that word in line 3; n=2 is its second time"""
    if w is None: return at(l, 0)
    h = [j for j, q in enumerate(script.words(l)) if _n(q[0]).startswith(_n(w))]; assert len(h) >= n, (l, w, n); return at(l, h[n - 1])
Z = lambda l: end(l)
def ground_(w): return M.WORLD[w]["bg"]
def back(c, w, t, x=960, y=600):
    a, b, d = M.WORLD[w]["bg"]; c.drawPaint(P(Shader=skia.GradientShader.MakeRadial((x, y), 1300, [C(a).toColor(), C(b).toColor(), C(d).toColor()], [0, .55, 1]), Dither=True))
def big(c, w, t, parts, x, y, size=150, t1=1e9, lit=False, maxw=900, col=None): line(c, w, t, parts, y, size=size, t1=t1, x=x, maxw=maxw, lit=lit, col=col)
def sml(c, w, t, parts, x, y, size=70, t1=1e9, maxw=900, col=None): line(c, w, t, parts, y, 5, size, t1=t1, x=x, maxw=maxw, col=col)
def blend(c, Af, Bf, t, t0, kind):
    if kind == "grow":
        u = clamp((t - t0 + .22) / .44); r = mix(0, 1250, u * u * (3 - 2 * u)); c.drawImage(Af(), 0, 0); p = skia.Path(); p.addCircle(CX, CY + 40, r); c.save(); c.clipPath(p, True); c.drawImage(Bf(), 0, 0); c.restore(); c.drawCircle(CX, CY + 40, r, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=26 * (1 - u) + 4, Color4f=C("#ffd58a", .8 * (1 - u)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
    elif kind in ("up", "down", "left"):
        e = lambda q: (lambda u: 16 * u ** 5 if u < .5 else 1 - (-2 * u + 2) ** 5 / 2)(clamp((q - t0 + .20) / .40)); a, b = Af(), Bf(); n = 20; dx, dy = dict(up=(0, -1), down=(0, 1), left=(-1, 0))[kind]; L = H if dy else W
        for i in range(n): q = e(t + (i / n - .5) * .022); p = P(Alphaf=1 / (i + 1)); c.drawImage(a, dx * q * L, dy * q * L, SAMP, p); c.drawImage(b, dx * (q - 1) * L, dy * (q - 1) * L, SAMP, p)
    elif kind == "zoom":
        u = clamp((t - t0 + .22) / .44); a, b = Af(), Bf(); q = into(u, 0, 1); n = 9
        for i in range(n): k = mix(1, 3.0, q) * (1 + i * .011 * (1 + 6 * q)); c.save(); c.translate(CX, CY); c.scale(k, k); c.translate(-CX, -CY); c.drawImage(a, 0, 0, SAMP, P(Alphaf=1 / (i + 1))); c.restore()
        v = clamp((u - .45) / .4); k = mix(.78, 1, 1 - (1 - clamp((u - .45) / .55)) ** 3); c.save(); c.translate(CX, CY); c.scale(k, k); c.translate(-CX, -CY); c.drawPaint(P(Shader=b.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, SAMP), Alphaf=v)); c.restore()
M.blend = blend
# ---- small drawing tools ----
RED, BUTTER, GREEN, PLUM = "#d3202f", "#fff6e2", "#1f8a4a", "#3a1450"
def loop(name, n, u): q = (u % 1) * n; i = int(q); return f"{name}/{i % n:03d}", f"{name}/{(i + 1) % n:03d}", q - i
def burst(c, t, col, x=960, y=600, n=20, a=.14):
    for i in range(n): q = i / n * 2 * math.pi + t * .18; p = skia.Path(); p.moveTo(x, y); p.lineTo(x + 2200 * math.cos(q), y + 2200 * math.sin(q)); p.lineTo(x + 2200 * math.cos(q + math.pi / n), y + 2200 * math.sin(q + math.pi / n)); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def txt(c, s, x, y, z, col, a=1., k=1., f=8):
    if a > 0 and k > .02: b, w = blob(s, f, z); c.save(); c.translate(x, y); c.scale(k, k); c.drawTextBlob(b, -w/2, z * .36, P(AntiAlias=True, Color4f=C(col, a))); c.restore()
def left(c, s, x, y, z, col, a=1., f=5): b, w = blob(s, f, z); c.drawTextBlob(b, x, y, P(AntiAlias=True, Color4f=C(col, a))); return w
def right(c, s, x, y, z, col, a=1., f=8): b, w = blob(s, f, z); c.drawTextBlob(b, x - w, y, P(AntiAlias=True, Color4f=C(col, a)))
def rrect(c, x, y, w, h, r, col, a=1., sh=.3, col2=None):
    if w <= 0 or h <= 0: return
    R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), min(r, w/2), min(r, h/2))
    if sh: c.drawRRect(R.makeOffset(0, 14), P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, sh * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18)))
    c.drawRRect(R, P(AntiAlias=True, Alphaf=a, Shader=skia.GradientShader.MakeLinear([(0, y), (0, y + h)], [C(col).toColor(), C(col2 or col).toColor()])))
def tick(c, x, y, r, u, col=GREEN):
    if u <= .02: return
    c.save(); c.translate(x, y); c.scale(u, u); c.drawCircle(0, 0, r, P(AntiAlias=True, Color4f=C(col))); p = skia.Path(); p.moveTo(-r * .42, r * .04); p.lineTo(-r * .10, r * .36); p.lineTo(r * .46, -r * .32); c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=r * .20, StrokeCap=P.kRound_Cap, StrokeJoin=P.kRound_Join, Color4f=C(BUTTER))); c.restore()
def slip(c, x, y, w, h, a=1.):
    p = skia.Path(); p.moveTo(x, y); n = max(3, int(w / 28)); [(p.lineTo(x + w * (i + .5) / n, y - 15), p.lineTo(x + w * (i + 1) / n, y)) for i in range(n)]; p.lineTo(x + w, y + h); [(p.lineTo(x + w - w * (i + .5) / n, y + h + 15), p.lineTo(x + w - w * (i + 1) / n, y + h)) for i in range(n)]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .34 * a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))); c.drawPath(p, P(AntiAlias=True, Alphaf=a, Shader=skia.GradientShader.MakeLinear([(x, 0), (x + w, 0)], [C(q).toColor() for q in ("#fffdf6", "#f4ecdc", "#fffaf0")])))
def coin(c, x, y, w, t=0., k=0., rot=0., **q): obj(c, loop("rupee", 24, t * .55 + k), x, y, w, rot=rot, **q)
def flow(c, t, t0, p, q, n=12, lift=300, gap=.13, w=120, d=.75):
    for i in range(n):
        u = (t - t0 - i * gap) / d
        if 0 < u < 1: coin(c, mix(p[0], q[0], u), mix(p[1], q[1], u) - lift * math.sin(u * math.pi), w * min(1, u * 5) * (1 - .4 * max(0, u - .6) / .4), t * 2, i * .13, sh=.3)
def plate(c, x, y, a, b, u, col="#fffaf0", ink=PLUM, z=84, rot=0.):
    """a label: small words above, big ones below"""
    if u <= .02: return
    w = max(blob(a, 5, z * .52)[1], blob(b, 8, z)[1]) + z * .9; c.save(); c.translate(x, y); c.rotate(rot); c.scale(u, u); rrect(c, -w/2, -z * 1.0, w, z * 2.02, z * .36, col, 1, .35); txt(c, a, 0, -z * .50, z * .52, ink, f=5); txt(c, b, 0, z * .34, z, ink); c.restore()
def chip(c, x, y, s, u, col="#fffaf0", ink=PLUM, z=44):
    if u <= .02: return
    b, w = blob(s, 5, z); c.save(); c.translate(x, y); c.scale(u, u); rrect(c, -w/2 - z * .6, -z * .85, w + z * 1.2, z * 1.7, z * .85, col, 1, .25); txt(c, s, 0, 0, z, ink, f=5); c.restore()
def strike(c, x, y, w, t, t0, z=14):
    u = out(t, t0, .28)
    if u > .01: c.drawLine(x - w/2, y + 12, x - w/2 + w * u, y + 12 - 26 * u, P(AntiAlias=True, Color4f=C(RED), StrokeWidth=z, StrokeCap=P.kRound_Cap))
def rings(c, x, y, t, t0, d=1.6, r0=200, r1=620, col="#ffe08a", n=4, side=None):
    """sound leaving a speaker"""
    if not t0 < t < t0 + d + .6: return
    for i in range(n):
        u = ((t - t0) / .8 - i * .28)
        if 0 < u < 1:
            r = mix(r0, r1, u); p = P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=mix(16, 4, u), StrokeCap=P.kRound_Cap, Color4f=C(col, (1 - u) * .8))
            for a0 in ((-38, 142) if side is None else (side,)): c.drawArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), a0, 76, False, p)
def mail(c, x, y, w, rot=0., a=1.):
    """a small envelope"""
    if w < 2: return
    h = w * .64; c.save(); c.translate(x, y); c.rotate(rot); rrect(c, -w/2, -h/2, w, h, w * .06, "#fffaf0", a, .35, "#f0e2c8"); p = skia.Path(); p.moveTo(-w/2 + 4, -h/2 + 6); p.lineTo(0, h * .12); p.lineTo(w/2 - 4, -h/2 + 6); c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=w * .035, StrokeJoin=P.kRound_Join, Color4f=C("#c89a5a", a))); c.drawCircle(0, h * .10, w * .085, P(AntiAlias=True, Color4f=C(RED, a))); c.restore()
def arcfly(c, t, t0, p, q, d=.55, lift=260, w=170):
    u = clamp((t - t0) / d)
    if 0 < u < 1: e = u * u * (3 - 2 * u); mail(c, mix(p[0], q[0], e), mix(p[1], q[1], e) - lift * math.sin(e * math.pi), w * min(1, u * 6, (1 - u) * 6), rot=mix(-14, 14, e))
def panels(c, t, items, y0=0, yy=560, z=560, lab=92):
    """tall colour strips that arrive one by one, each with an object and a label: (time, top colour, bottom colour, object, label, small label, ink)"""
    n = len(items); w = W / n
    for i, (t0, c1, c2, o, a, b, ink) in enumerate(items):
        u = out(t, t0 - .10, .38)
        if u <= 0: continue
        x = i * w; dy = (1 - u) * H * (1 if i % 2 else -1); c.save(); c.clipRect(skia.Rect.MakeXYWH(x, 0, w + 1, H)); c.translate(0, dy); c.drawRect(skia.Rect.MakeXYWH(x, 0, w + 1, H), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [C(c1).toColor(), C(c2).toColor()]))); s = spring(t, t0, 1.9, .5); cx = x + w/2
        if o: ground(c, cx, yy + z * .42, z * .8, .28); (o(c, cx, yy, z * s, t) if callable(o) else obj(c, o, cx, yy, z * s, rot=1.6 * math.sin(t * 1.8 + i), sh=.38))
        if a: line(c, "party", t, [(a, t0 + .04)], 210, size=lab, x=cx, maxw=w - 96, col=(ink, ink))
        if b: line(c, "party", t, [(b, t0 + .22)], 300, 5, lab * .56, x=cx, maxw=w - 110, col=ink)
        c.restore()
    for i in range(1, n):
        if t > items[i][0]: c.drawLine(i * w, 0, i * w, H, P(Color4f=C("#ffffff", .22), StrokeWidth=4))
def sparks(c, t, t0, x, y, n=26, seed=1, v=900, up=.3):
    u = t - t0
    if not 0 < u < .7: return
    R = random.Random(seed)
    for i in range(n):
        a, s = R.uniform(0, 6.283), v * R.uniform(.3, 1); px, py = x + math.cos(a) * s * u, y + math.sin(a) * s * u - up * s * u + 1500 * u * u; vx, vy = math.cos(a) * s, math.sin(a) * s - up * s + 3000 * u; k = .028; c.drawLine(px, py, px - vx * k, py - vy * k, P(AntiAlias=True, Color4f=C(("#fff2c0", "#ffb040", "#ff7a20")[i % 3], 1 - u / .7), StrokeWidth=6, StrokeCap=P.kRound_Cap))
def page(c, x, y, w, head, main, sub, u, col=RED, rot=0., a=1.):
    """a calendar page"""
    if u <= .02: return
    h = w * 1.04; c.save(); c.translate(x, y); c.rotate(rot); c.scale(u, u); rrect(c, -w/2, -h/2, w, h, w * .08, "#fffaf0", a, .38, "#f2e6d0"); c.save(); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w/2, -h/2, w, h), w * .08, w * .08); c.clipRRect(r, True); c.drawRect(skia.Rect.MakeXYWH(-w/2, -h/2, w, h * .26), P(Color4f=C(col, a))); c.restore(); txt(c, head, 0, -h * .37, w * .15, BUTTER, a); txt(c, main, 0, h * .04, w * (.44 if len(main) < 3 else .30), PLUM, a); txt(c, sub, 0, h * .37, w * .105, "#7a6a7a", a, f=5); [c.drawCircle(k * w * .26, -h/2 - 2, w * .035, P(AntiAlias=True, Color4f=C("#c8ccd4", a))) for k in (-1, 1)]; c.restore()
WORLD.update(
    night=dict(bg=("#3a2a6a", "#1c1242", "#0a0618"), disc="#ffd9a0", small="#e6defc", big=("#ffffff", "#ffd98a"), glow="#ff7ab0", ring="#f3c878"),
    party=dict(bg=("#5a2a7a", "#301248", "#120420"), disc="#ffd9a0", small="#f6e6ff", big=("#ffffff", "#ffd98a"), glow="#ff5a9a", ring="#f3c878"),
    pink=dict(bg=("#f0588a", "#c0285e", "#640c30"), disc="#ffe6bd", small="#ffe9f0", big=("#fff8ea", "#ffe2a0"), glow="#fff2c0", ring="#ffe3b0"),
    mint=dict(bg=("#d9f2e2", "#a8dcc0", "#5fa888"), disc="#1f5a4a", small="#143a30", big=("#12483a", "#082a20"), glow="#e8602a", ring="#1f5a4a"),
    alarm=dict(bg=("#e8402c", "#b01e12", "#560a06"), disc="#ffe6bd", small="#ffe9dc", big=("#fff8ea", "#ffe2a0"), glow="#fff2c0", ring="#ffe3b0"),
    blue=dict(bg=("#3a7ac0", "#1a4680", "#081c3a"), disc="#f8e6bf", small="#dce9f8", big=("#fff8e4", "#ffdc92"), glow="#ffb14a", ring="#f3c878"),
    teal=dict(bg=("#2a9a96", "#12605e", "#042c2c"), disc="#fbe6bd", small="#dcf6f0", big=("#fffaf0", "#ffe08a"), glow="#ffc84a", ring="#f3c878"),
    lemon=dict(bg=("#ffe06a", "#f8bc26", "#b47a06"), disc="#5a2a7a", small="#3a1a50", big=("#4a1a6a", "#26083a"), glow="#e02a6a", ring="#5a2a7a"),
    cream=dict(bg=("#fdf2dc", "#f4dfb8", "#d2b078"), disc="#c0285e", small="#42201a", big=("#a81e50", "#6a0c30"), glow="#ff9a4a", ring="#c0285e"),
    slate=dict(bg=("#3a4a5a", "#1c2834", "#0a1018"), disc="#f8e6bf", small="#dce6ee", big=("#ffffff", "#ffdc92"), glow="#ffb14a", ring="#f3c878"))
# ---- building blocks shared by the long films (upi-long has its own copies) ----
cr = lambda n: f"₹{int(round(n)):,} crore"
def scene(c, w, t, x=960, y=600, rays=None):
    back(c, w, t, x, y)
    if rays: burst(c, t, rays, x, y, a=.13)
def item(c, name, x, y, z, t, t0, rot=0., sway=1.5, sh=.4, f=1.8, zt=.52, g=True, sx=1., tint=None):
    """an object that arrives with a small bounce and never stands quite still"""
    s = spring(t, t0, f, zt)
    if s <= .01: return
    if g: ground(c, x, y + z * .44, z * .85 * min(1, s), .30)
    obj(c, name, x, y, z * s, rot=rot + sway * math.sin(t * 1.9 + x * .01), sh=sh, sx=sx, tint=tint)
class Shot:
    """the film-like pictures in a folder: 30 a second, melted together"""
    def __init__(self, d): self.d = d; self.last = len([f for f in d.glob("0*.png")]) - 1
    @functools.lru_cache(10)
    def still(self, n): f = self.d / (n if isinstance(n, str) else f"{n:05d}.png"); return skia.Image.open(str(f)) if f.exists() else None
    def draw(self, c, f, k=1., x=960, y=560, a_=1.):
        r = skia.Rect.MakeWH(W, H); c.save(); c.translate(x, y); c.scale(k, k); c.translate(-x, -y)
        if isinstance(f, str): a, b, u = self.still(f), None, 0
        else: f = clamp(f, 0, max(0, self.last)); i = int(f); a, b, u = self.still(i), self.still(min(self.last, i + 1)), f - i
        if a is None: back(c, "night", 0)
        else:
            c.drawImageRect(a, r, SAMP, P(Alphaf=a_))
            if b is not None and u > .03: c.drawImageRect(b, r, SAMP, P(Alphaf=u * a_))
        c.restore()
def shade_(c, a=.7, h=520): c.drawRect(skia.Rect.MakeWH(W, h), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [skia.Color4f(.04, .01, .05, a).toColor(), skia.Color4f(.04, .01, .05, a * .75).toColor(), 0], [0, .5, 1])))
def chapter(n, name, w, t0, o, z=760):
    """a title card between two parts; it fills the breath in the voice"""
    def f(c, t):
        scene(c, w, t, 1350, 560, "#ffffff"); u = out(t, t0, .45); b, wd = blob(str(n), 8, 900); c.drawTextBlob(b, 1920 - wd - 30 + 200 * (1 - u), 920, P(AntiAlias=True, Color4f=C("#ffffff", .10 * u))); item(c, o, 1400, 570, z, t, t0 - .02, f=2.1); chip(c, 190, 300, f"BHAAG {n}", spring(t, t0 + .02, 2.2, .55), "#fffaf0", PLUM, 48)
        for i, s in enumerate(name): q = out(t, t0 + .08 + i * .09, .35); bb, _ = blob(s, 8, 150 if max(map(len, name)) < 13 else 124); c.drawTextBlob(bb, 100 - 60 * (1 - q), 500 + i * 160, P(AntiAlias=True, Color4f=C("#fffaf0" if w not in ("lemon", "mint", "cream") else PLUM, q)))
    return f
def pushed(SC, skip=()):
    """a very slow camera move in every scene, so no picture ever stands still"""
    def one(fn, t0, t1):
        v = min(.0060, .022 / max(1., t1 - t0))
        @functools.wraps(fn)
        def g(c, t): k = 1 + v * clamp(t - t0, 0, t1 - t0 + .3); c.save(); c.translate(CX, CY); c.scale(k, k); c.translate(-CX, -CY); fn(c, t); c.restore()
        return g
    return [(a, k, f if f in skip else one(f, a, SC[i + 1][0] if i + 1 < len(SC) else DUR)) for i, (a, k, f) in enumerate(SC)]
def hbar(c, x, y, w, h, u, c1, c2, r=24): rrect(c, x, y, w * u, h, r, c1, 1, .33, c2)
def cross(c, x, y, r, u, col=RED):
    if u <= .02: return
    c.save(); c.translate(x, y); c.scale(u, u); [c.drawLine(-r, k * -r, r, k * r, P(AntiAlias=True, Color4f=C(col), StrokeWidth=r * .42, StrokeCap=P.kRound_Cap)) for k in (-1, 1)]; c.restore()
def says(c, x, y, w_, h_, u, col="#fffaf0", tail=-1):
    """a speech bubble; the words go on top of it"""
    if u <= .02: return
    c.save(); c.translate(x, y); c.scale(u, u); p = skia.Path(); p.moveTo(tail * 40, h_ / 2 - 20); p.lineTo(tail * 150, h_ / 2 + 110); p.lineTo(tail * 170, h_ / 2 - 30); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col))); rrect(c, -w_/2, -h_/2, w_, h_, 70, col, 1, .32); c.restore()
def arrow(c, x, y, h, u, col, up=True, w=120):
    """a fat arrow that grows"""
    if u <= .02: return
    k = -1 if up else 1; L_ = h * u; b = y - k * h / 2; e = b + k * L_; p = skia.Path(); hd = min(w * .95, L_ * .6); p.moveTo(x - w * .28, b); p.lineTo(x - w * .28, e - k * hd); p.lineTo(x - w * .72, e - k * hd); p.lineTo(x, e); p.lineTo(x + w * .72, e - k * hd); p.lineTo(x + w * .28, e - k * hd); p.lineTo(x + w * .28, b); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col)))
def dial(c, x, y, r, v, u, t=0., word="BYAAJ"):
    """a round gauge for the interest rate; v from 0 to 1"""
    if u <= .02: return
    c.save(); c.translate(x, y); c.scale(u, u); c.drawCircle(0, 16, r, P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .35), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 24))); c.drawCircle(0, 0, r, P(AntiAlias=True, Color4f=C("#f3c878"))); c.drawCircle(0, 0, r * .93, P(AntiAlias=True, Color4f=C("#fffaf0")))
    for i in range(30): a = 150 + i * 8; k = i / 29; col = "#1f9a5a" if k < .4 else "#ffb52a" if k < .7 else "#d3202f"; c.drawArc(skia.Rect.MakeXYWH(-r * .76, -r * .76, r * 1.52, r * 1.52), a, 7.2, False, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=r * .16, Color4f=C(col)))
    a = math.radians(150 + 240 * clamp(v) + 1.2 * math.sin(t * 13)); c.drawLine(-r * .12 * math.cos(a), -r * .12 * math.sin(a), r * .62 * math.cos(a), r * .62 * math.sin(a), P(AntiAlias=True, Color4f=C(PLUM), StrokeWidth=r * .055, StrokeCap=P.kRound_Cap)); c.drawCircle(0, 0, r * .10, P(AntiAlias=True, Color4f=C(PLUM))); txt(c, "%", 0, r * .42, r * .42, RED); txt(c, word, 0, r * .74, r * .17, PLUM); c.restore()
def yaad(c, t, rows, t0, x=540, y=1010, w=940, head="YAAD RAKHO"):
    """the last card of a useful film, good for a screenshot: rows = [(small words, big words, time, colour)]"""
    n = len(rows); h = 250 + n * 262; u = spring(t, t0 - .04, 1.9, .55)
    if u <= .02: return
    c.save(); c.translate(x, y); c.rotate(-1.2 + .75 * math.sin(t * 2.0)); c.scale(u, u); rrect(c, -w/2, -h/2, w, h, 44, "#fff6dc", 1, .42, "#ffe9b4"); rrect(c, -w/2, -h/2, w, 176, 44, "#d3202f", 1, 0); c.drawRect(skia.Rect.MakeXYWH(-w/2, -h/2 + 110, w, 66), P(Color4f=C("#d3202f"))); txt(c, head, 0, -h/2 + 90, 112, BUTTER); [c.drawCircle(k * w * .41, -h/2 + 88, 17, P(AntiAlias=True, Color4f=C("#7a0f18"))) for k in (-1, 1)]
    for i, (a, b, q, col) in enumerate(rows):
        v = out(t, q - .05, .35); yy = -h/2 + 176 + 131 + i * 262
        if i: c.drawLine(-w/2 + 60, yy - 131, w/2 - 60, yy - 131, P(Color4f=C("#c9a860", .6), StrokeWidth=4))
        if v <= 0: continue
        size = min(118, int(118 * (w - 110) / max(1, blob(b, 8, 118)[1]))); c.save(); c.translate(0, 26 * (1 - v)); txt(c, a, 0, yy - 62, 56, "#6a4a2a", v, f=5); txt(c, b, 0, yy + 36, size, col, v, 1 + .08 * math.exp(-max(0, t - q) * 6) * (t > q)); c.restore()
    c.restore()
def run(SC):
    """OUT.mp4 [--audio mix.wav] [--from s] [--to s] [--jobs 4], or OUT.jpg --still 1.2,3.4 [--w 480]"""
    if "--still" in sys.argv:
        from PIL import Image
        v = sys.argv; ts = [float(x) for x in v[v.index("--still") + 1].split(",")]; w = int(v[v.index("--w") + 1]) if "--w" in v else 480; h = w * 9 // 16; col = min(5, len(ts)); sh = Image.new("RGB", (w * col, h * -(-len(ts) // col)))
        [sh.paste(Image.fromarray(frame(SC, t)).resize((w, h), Image.LANCZOS), (i % col * w, i // col * h)) for i, t in enumerate(ts)]; sh.save(v[1], quality=88); return
    M.run(SC)
