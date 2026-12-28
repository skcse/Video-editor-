"""Motion-graphics engine: photographed objects, giant words, growing circles, chalk wipes. 60 pictures a second."""
import argparse, json, math, os, pathlib, random, functools, subprocess, sys
import numpy as np, skia, cv2
import script
HERE = pathlib.Path(script.__file__).resolve().parent; SHARED = pathlib.Path(__file__).resolve().parent; W, H, FPS = 1080, 1920, 60
cv2.setNumThreads(1)

# ---- timing ----
def load():
    f = HERE / "audio/words.json"
    if f.exists(): d = json.load(open(f)); return {int(k): v for k, v in d["words"].items()}, d["duration"]
    w, t = {}, .15
    for l in script.RAW:
        w[l] = []
        for sp, *_ in script.words(l): d = .14 + .045 * len(sp); w[l].append([t, t + d]); t += d
        t += .25
    return w, t + .6
T, DUR = load(); at = lambda l, j=0: T[l][j][0]; end = lambda l, j=-1: T[l][j][1]
def ws(l, a=0, b=None):
    """[(caption, time)] for words a..b of a line"""
    return [(c, s) for (sp, c, k, ch), (s, e) in list(zip(script.words(l), T[l]))[a:b] if c != "~"]

# ---- easing ----
clamp = lambda x, a=0., b=1.: max(a, min(b, x))
mix = lambda a, b, u: a + (b - a) * u
def out(t, t0, d=.5): return 1 - (1 - clamp((t - t0) / d)) ** 4
def inout(t, t0, d=.5): u = clamp((t - t0) / d); return u * u * u * (u * (6 * u - 15) + 10)
def into(t, t0, d=.3): return clamp((t - t0) / d) ** 3
def spring(t, t0, f=2.2, z=.42):
    """0 -> 1 with a natural overshoot"""
    if t <= t0: return 0.
    x = t - t0; w = 2 * math.pi * f; q = math.sqrt(1 - z * z); return 1 - math.exp(-z * w * x) * (math.cos(w * q * x) + z / q * math.sin(w * q * x))
def bounce(t, t0, d=.6):
    u = clamp((t - t0) / d); n = 7.5625
    for a, b, c in ((0, .3636, 0), (.5455, .7273, .75), (.8182, .9091, .9375), (.9545, 9, .984375)):
        if u < b: return n * (u - a) ** 2 + c

# ---- colour worlds ----
C = lambda h, a=1.: skia.Color4f(int(h[1:3], 16) / 255, int(h[3:5], 16) / 255, int(h[5:7], 16) / 255, a)
WORLD = dict(
    wine=dict(bg=("#8a1a36", "#4a0b1c", "#25050e"), disc="#f6e8c8", small="#f3d9c0", big=("#fff6e2", "#f7dca4"), glow="#ffb14a", ring="#f3c878"),
    cream=dict(bg=("#fdf6e4", "#f3e3bf", "#dcc08a"), disc="#8a1a36", small="#5b2a2a", big=("#a31f40", "#5c0f22"), glow="#ffb054", ring="#a31f40"),
    night=dict(bg=("#2a1a1c", "#140c0f", "#070405"), disc="#5a1426", small="#cdb9a8", big=("#ffe3a0", "#e59b22"), glow="#ff9c2a", ring="#d99a3a"),
    saffron=dict(bg=("#ffab3d", "#ee7d18", "#b14a05"), disc="#fff0cf", small="#5a2106", big=("#fffaf0", "#fff0d0"), glow="#fff2c0", ring="#fff0cf"),
    gold=dict(bg=("#ffd87a", "#f2b233", "#b87411"), disc="#7a1630", small="#4a1a10", big=("#7a1630", "#3d0a18"), glow="#fff6d0", ring="#7a1630"))
def background(c, w, t, cx=540, cy=1080):
    a, b, d = WORLD[w]["bg"]; c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((cx, cy), 1350, [C(a).toColor(), C(b).toColor(), C(d).toColor()], [0, .52, 1]), Dither=True))
    if w != "night": return
    R = random.Random(7); col = "#ffcf7a"        # dust, only where there is a beam of light
    for i in range(26): x, y, s, v = R.random() * W, R.random() * H, 2 + 9 * R.random() ** 3, 8 + 26 * R.random(); y = (y - t * v) % (H + 40) - 20; x += 14 * math.sin(t * .6 + i); tw = .5 + .5 * math.sin(t * 1.7 + i * 2); c.drawCircle(x, y, s, skia.Paint(AntiAlias=True, Color4f=C(col, (.10 + .22 * tw) * (.8 if s < 5 else .45)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s * .45)))

# ---- pictures ----
SPR = pathlib.Path(os.environ.get("OBJECTS", HERE / "objects"))
@functools.lru_cache(400)
def image(name): return skia.Image.open(str(SPR / f"{name}.png"))
@functools.lru_cache(60)
def shade(name):
    im = cv2.imread(str(SPR / f"{name}.png"), cv2.IMREAD_UNCHANGED)[..., 3]; a = cv2.resize(im, (200, 200), interpolation=cv2.INTER_AREA); a = cv2.copyMakeBorder(a, 50, 50, 50, 50, cv2.BORDER_CONSTANT); a = cv2.GaussianBlur(a, (0, 0), 9); o = np.zeros((300, 300, 4), np.uint8); o[..., 3] = a; return skia.Image.fromarray(o, colorType=skia.kRGBA_8888_ColorType)
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def obj(c, name, x, y, w, rot=0., a=1., sx=1., sy=1., blur=0., sh=.42, dy=.05, tint=None):
    """an object photo centred at x, y, with a soft shadow"""
    if a <= 0 or w <= 1: return
    name, nxt, f = name if isinstance(name, tuple) else (name, None, 0)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sx, sy)
    if sh: q = w * 1.5; c.drawImageRect(shade(name), skia.Rect.MakeXYWH(-q/2, -q/2 + w * dy, q, q), SAMP, skia.Paint(Color4f=skia.Color4f(0, 0, 0, sh * a)))
    p = skia.Paint(AntiAlias=True, Alphaf=a)
    if blur > .3: p.setImageFilter(skia.ImageFilters.Blur(blur, blur))
    if tint and tint[1] > .004: p.setColorFilter(skia.ColorFilters.Blend(C(tint[0], tint[1]).toColor(), skia.BlendMode.kSrcATop))
    r = skia.Rect.MakeXYWH(-w/2, -w/2, w, w); c.drawImageRect(image(name), r, SAMP, p)
    if nxt and f > .03: p.setAlphaf(a * f); c.drawImageRect(image(nxt), r, SAMP, p)      # melt into the next photo, so slow turns stay smooth
    c.restore()
def ground(c, x, y, w, a=.35): c.drawOval(skia.Rect.MakeXYWH(x - w/2, y - w * .07, w, w * .14), skia.Paint(AntiAlias=True, Color4f=skia.Color4f(.08, 0, .02, a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, w * .035)))
def disc(c, w, t, t0, x=540, y=1130, r=360, col=None):
    s = spring(t, t0, 1.9, .55)
    if s <= 0: return
    q = C(col or WORLD[w]["disc"]); R = r * s; c.drawCircle(x, y, R, skia.Paint(AntiAlias=True, Color4f=q))

# ---- words ----
F8, F5 = (skia.Typeface.MakeFromFile(str(SHARED / f"fonts/tight{n}.ttf")) for n in (800, 500))
@functools.lru_cache(200)
def font(face, size): f = skia.Font(F8 if face == 8 else F5, size); f.setEdging(skia.Font.Edging.kAntiAlias); f.setSubpixel(True); return f
TR = -.035                                      # tight letters
@functools.lru_cache(2000)
def blob(s, face, size):
    f = font(face, size); x = 0; g = f.textToGlyphs(s); w = f.getWidths(g); pos = []
    for q, ch in zip(w, s): pos.append(x); x += q + size * (TR * (1 if face == 8 else .4) + (.07 if ch == " " and face == 8 else 0))
    b = skia.TextBlob.MakeFromPosTextH(s, pos, 0, f); return b, x
def word(c, s, x, y, face, size, col, t, a, glow, k=1., lit=False):
    """one word arriving: soft, then sharp. lit=True adds a glow; keep it for the two or three words that matter most"""
    if t < a: return
    u = out(t, a, .34); b, w = blob(s, face, size); c.save(); c.translate(0, (1 - u) * size * .28); g = clamp(1 - (t - a) / .75) * lit
    if g > 0 and face == 8: c.drawTextBlob(b, x, y, skia.Paint(AntiAlias=True, Color4f=C(glow, .85 * g * k), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * .16)))
    p = skia.Paint(AntiAlias=True, Alphaf=u * k); hi = C(glow).toColor(); c0, c1 = (C(q).toColor() for q in (col if isinstance(col, tuple) else (col, col)))
    m = lambda q: skia.Color4f(*[mix(i, j, min(1, g * 1.1)) for i, j in zip(skia.Color4f.FromColor(q), skia.Color4f.FromColor(hi))]).toColor(); p.setShader(skia.GradientShader.MakeLinear([(0, y - size * .74), (0, y + size * .06)], [m(c0), m(c1)])); p.setAlphaf(u * k)
    if u < .97: p.setImageFilter(skia.ImageFilters.Blur((1 - u) * size * .16, (1 - u) * size * .10))
    c.drawTextBlob(b, x, y, p); c.restore()
def line(c, w, t, words, y, face=8, size=150, col=None, t1=1e9, maxw=960, gap=.24, x=540, lit=False):
    """words = [(text, time)...], centred, shrunk to fit; leaves upward at t1"""
    if not words or t < words[0][1] or t >= t1: return
    tot = lambda z: sum(blob(s, face, z)[1] for s, _ in words) + z * gap * (len(words) - 1); size = min(size, int(size * maxw / max(1, tot(size)))); o = clamp((t - t1 + .16) / .16) ** 2; seen = [q for q in words if t >= q[1]]
    full = tot(size); X = x - full / 2; c.save(); c.translate(0, -60 * o)      # the line is laid out whole, so nothing jumps
    for s, a in words: word(c, s, X, y, face, size, col or (WORLD[w]["big"] if face == 8 else WORLD[w]["small"]), t, a, WORLD[w]["glow"], 1 - o, lit); X += blob(s, face, size)[1] + size * gap
    c.restore()
def small(c, w, t, words, y, size=62, **k): line(c, w, t, words, y, 5, size, **k)
def rupee(n): s = str(int(n)); h, q = s[:-3], s[-3:]; g = []; 
def inr(n):
    s = str(int(round(n))); h, q = s[:-3], s[-3:]; g = []
    while h: g.insert(0, h[-2:]); h = h[:-2]
    return "₹" + ",".join(g + [q])
def number(c, w, t, t0, d, a, b, y, size=230, col=None, pre="₹", post="", x=540, t1=1e9):
    """a counting number"""
    if t < t0 or t >= t1: return
    v = mix(a, b, out(t, t0, d)); s = pre + f"{int(round(v)):,}" + post; k = 1 + .07 * math.exp(-max(0, t - t0 - d * .8) * 9) * (t > t0 + d * .8); q = blob(s, 8, size)[1]; o = clamp((t - t1 + .16) / .16) ** 2; c.save(); c.translate(x, y - 60 * o); c.scale(k, k); word(c, s, -q/2, 0, 8, size, col or WORLD[w]["big"], t, t0, WORLD[w]["glow"], 1 - o, True); c.restore()
def tag(c, x, y, s, t, t0, col="#fff7e6", ink="#7a1630", size=70, rot=8, hang=(0, -110)):
    """a paper price tag swinging on a string"""
    u = spring(t, t0, 1.6, .28)
    if u <= 0: return
    b, w = blob(s, 8, size); w2, h = w / 2 + 34, size * .86; c.save(); c.translate(x + hang[0], y + hang[1]); c.rotate(rot + (1 - u) * 46 + 2.4 * math.sin(t * 2.3)); c.scale(min(1, u * 1.4), min(1, u * 1.4)); c.drawLine(0, 0, 0, -hang[1] - h * .8, skia.Paint(AntiAlias=True, Color4f=C("#e9c98a"), StrokeWidth=4)); c.translate(0, -hang[1])
    p = skia.Path(); p.moveTo(-w2, -h * .5); p.lineTo(-26, -h); p.lineTo(26, -h); p.lineTo(w2, -h * .5); p.lineTo(w2, h); p.lineTo(-w2, h); p.close(); rd = skia.CornerPathEffect.Make(18); c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .35), PathEffect=rd, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16))); c.drawPath(p, skia.Paint(AntiAlias=True, Color4f=C(col), PathEffect=rd)); c.drawCircle(0, -h * .74, 8, skia.Paint(AntiAlias=True, Color4f=C(ink, .8))); c.drawTextBlob(b, -w/2, h * .55, skia.Paint(AntiAlias=True, Color4f=C(ink))); c.restore()

GRAIN = [skia.Image.fromarray(np.dstack([np.random.default_rng(i).normal(128, 26, (480, 270)).clip(0, 255).astype(np.uint8)] * 3 + [np.full((480, 270), 255, np.uint8)]).copy(order="C"), colorType=skia.kRGBA_8888_ColorType) for i in range(4)]
def grain(c, t, a=.10): c.drawPaint(skia.Paint(Shader=GRAIN[int(t * 24) % 4].makeShader(skia.TileMode.kMirror, skia.TileMode.kMirror, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Matrix.Scale(1.7, 1.7)), Alphaf=a, BlendMode=skia.BlendMode.kSoftLight))

# ---- a whole scene to a picture, and the ways between scenes ----
def surf(): return skia.Surface.MakeRaster(skia.ImageInfo.Make(W, H, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType))
def shot(fn, t): s = surf(); fn(s.getCanvas(), t); return s.makeImageSnapshot()
def chalk(img, t):
    """the scene as a white chalk drawing on black"""
    a = img.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]; g = cv2.GaussianBlur(cv2.cvtColor(a, cv2.COLOR_RGB2LAB), (0, 0), 1.6).astype(np.float32); e = np.zeros(g.shape[:2], np.float32)
    for i in range(3): e = np.maximum(e, np.hypot(cv2.Sobel(g[..., i], cv2.CV_32F, 1, 0), cv2.Sobel(g[..., i], cv2.CV_32F, 0, 1)) * (1 if i == 0 else 1.2))
    e = np.clip((e - 26) / 70, 0, 1); k = int(t * 12); y, x = np.mgrid[0:H//8, 0:W//8].astype(np.float32); r = np.random.default_rng(k); nx, ny = (cv2.resize(cv2.GaussianBlur(r.standard_normal((H//8, W//8)).astype(np.float32), (0, 0), 5), (W, H)) * 9 for _ in (0, 1)); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); e = cv2.remap(e, xx + nx, yy + ny, cv2.INTER_LINEAR); gl = cv2.GaussianBlur(e, (0, 0), 9)
    o = np.zeros((H, W, 4), np.uint8); o[..., 3] = 255; base = np.array([20, 14, 17], np.float32); o[..., :3] = np.clip(base + (e[..., None] * .92 + gl[..., None] * .35) * np.array([245, 232, 208], np.float32), 0, 255); return skia.Image.fromarray(o, colorType=skia.kRGBA_8888_ColorType)
def blend(c, A, B, t, t0, kind):
    """t0 is the cut. A and B are functions giving each scene's picture."""
    if kind == "grow":                          # the next world opens out of the circle
        u = clamp((t - t0 + .22) / .44); r = mix(0, 1500, u * u * (3 - 2 * u)) ; c.drawImage(A(), 0, 0); p = skia.Path(); p.addCircle(540, 1130, r); c.save(); c.clipPath(p, True); c.drawImage(B(), 0, 0); c.restore(); c.drawCircle(540, 1130, r, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=26 * (1 - u) + 4, Color4f=C("#ffd58a", .8 * (1 - u)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
    elif kind in ("up", "down", "left"):        # a whip of the camera, smeared like a real one
        e = lambda q: (lambda u: 16 * u ** 5 if u < .5 else 1 - (-2 * u + 2) ** 5 / 2)(clamp((q - t0 + .20) / .40)); a, b = A(), B(); n = 22; dx, dy = dict(up=(0, -1), down=(0, 1), left=(-1, 0))[kind]; L = H if dy else W
        for i in range(n): q = e(t + (i / n - .5) * .024); p = skia.Paint(Alphaf=1 / (i + 1)); c.drawImage(a, dx * q * L, dy * q * L, SAMP, p); c.drawImage(b, dx * (q - 1) * L, dy * (q - 1) * L, SAMP, p)
    elif kind == "zoom":                        # dive through the object
        u = clamp((t - t0 + .22) / .44); a = A(); b = B(); q = into(u, 0, 1); n = 10
        for i in range(n): k = mix(1, 3.4, q) * (1 + i * .012 * (1 + 6 * q)); c.save(); c.translate(540, 1100); c.scale(k, k); c.translate(-540, -1100); c.drawImage(a, 0, 0, SAMP, skia.Paint(Alphaf=1 / (i + 1))); c.restore()
        v = clamp((u - .45) / .4); k = mix(.72, 1, 1 - (1 - clamp((u - .45) / .55)) ** 3); c.save(); c.translate(540, 1100); c.scale(k, k); c.translate(-540, -1100); c.drawPaint(skia.Paint(Shader=b.makeShader(skia.TileMode.kClamp, skia.TileMode.kClamp, SAMP), Alphaf=v)); c.restore()
SPAN = dict(cut=(0, 0), grow=(.22, .22), up=(.20, .20), down=(.20, .20), left=(.20, .20), zoom=(.22, .22), chalk=(.0, .95))
def compose(SC, t):
    """SC = [(start, how it arrives, draw function)]"""
    i = max(k for k, s in enumerate(SC) if s[0] <= t or k == 0); s = surf(); c = s.getCanvas()
    for j in (i, i + 1):
        if j == 0 or j >= len(SC): continue
        t0, kind, fn = SC[j]; a, b = SPAN[kind]
        if t0 - a <= t < t0 + b:
            if kind == "chalk":
                x = mix(-60, W + 60, inout(t, t0 + .40, .5)); B = shot(fn, max(t, t0 + .3)); K = chalk(B, t); z = 1 + .10 * (1 - out(t, t0, .5)); c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-540, -960); c.drawImage(K, 0, 0, SAMP); c.restore(); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, x, H)); c.drawImage(B, 0, 0); c.restore(); g = skia.GradientShader.MakeLinear([(x - 46, 0), (x + 46, 0)], [0, C("#ffcf80").toColor(), 0xFFFFFFFF, C("#ffcf80").toColor(), 0], [0, .4, .5, .6, 1]); c.drawRect(skia.Rect.MakeLTRB(x - 46, 0, x + 46, H), skia.Paint(Shader=g))
                if t < t0 + .1: c.drawColor(skia.Color4f(1, .95, .85, .7 * (1 - (t - t0) / .1)).toColor())
            else: blend(c, lambda: shot(SC[j-1][2], t), lambda: shot(fn, t), t, t0, kind)
            return s.makeImageSnapshot()
    SC[i][2](c, t); return s.makeImageSnapshot()

# ---- props drawn by hand ----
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

# ---- finishing ----
VIG = P(Shader=skia.GradientShader.MakeRadial((540, 940), 1250, [0, 0, skia.Color4f(0, 0, 0, .30).toColor()], [0, .62, 1]))
def frame(SC, t):
    s = surf(); c = s.getCanvas(); c.drawImage(compose(SC, t), 0, 0); c.drawRect(skia.Rect.MakeWH(W, H), VIG); grain(c, t); return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
ENC = ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
def part(SC, a, b, path):
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", *ENC, path], stdin=subprocess.PIPE)
    for n in range(a, b): p.stdin.write(np.ascontiguousarray(frame(SC, n / FPS)).tobytes())
    p.stdin.close(); return p.wait()

def run(SC):
    """OUT.mp4 [--audio mix.wav] [--from s] [--to s] [--jobs 4], or OUT.jpg --still 1.2,3.4"""
    q = argparse.ArgumentParser(); q.add_argument("out"); q.add_argument("--audio"); q.add_argument("--from", dest="a", type=float, default=0); q.add_argument("--to", dest="b", type=float, default=DUR); q.add_argument("--jobs", type=int, default=4); q.add_argument("--still"); q.add_argument("--part", nargs=2, type=int); q.add_argument("--w", type=int, default=270); o = q.parse_args()
    if o.still:
        from PIL import Image
        ts = [float(x) for x in o.still.split(",")]; col = min(10, len(ts)); h = o.w * 16 // 9; sh = Image.new("RGB", (o.w * col, h * -(-len(ts) // col))); [sh.paste(Image.fromarray(frame(SC, t)).resize((o.w, h), Image.LANCZOS), (i % col * o.w, i // col * h)) for i, t in enumerate(ts)]; sh.save(o.out); sys.exit()
    if o.part: sys.exit(part(SC, *o.part, o.out))
    a, b = int(o.a * FPS), int(o.b * FPS); k = o.jobs * 2; ed = [a + (b - a) * i // k for i in range(k + 1)]; tmp = [f"{o.out}.{i}.mkv" for i in range(k)]; run = []; todo = list(range(k))
    while todo or run:
        while todo and len(run) < o.jobs: i = todo.pop(0); run.append(subprocess.Popen([sys.executable, sys.argv[0], tmp[i], "--part", str(ed[i]), str(ed[i + 1])]))
        r = run.pop(0); assert r.wait() == 0
    lst = f"{o.out}.txt"; open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in tmp)); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, *(["-ss", str(o.a), "-i", o.audio, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-shortest"] if o.audio else []), "-c:v", "copy", "-movflags", "+faststart", o.out], check=True); [os.remove(x) for x in (*tmp, lst)]
