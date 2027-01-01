"""Shared picture tools of the "one thing, two ways" films (see IDEAS.md). from ways import *     (after script.py's folder is the working folder)
The screen: words on top (0 to 330), the picture (330 to 1330, 1000 high), the bar (1390), the spoken words (1500), a small note (1590)."""
import sys, pathlib, re, json
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
from tall import *
import numpy as np
NIGHT, PY, PH = "#0b1020", 330, 1000
def chunks(line, most=24):
    """a line cut into pieces that fit on the screen: [[(word, start, important)], first, last]"""
    w = script.CAP[line].split(" "); o, cur = [], []
    for i, q in enumerate(w):
        cur.append((re.sub(r"[.,?!:]+$", "", q).replace("_", " "), at(line, i), bool(re.search(r"[A-Z]{3}|\d", q)))); long = sum(len(a) + 1 for a, *_ in cur)
        if re.search(r"[.?!]$", q) or re.search(r"[,:]$", q) and long > 7 or i == len(w) - 1 or long + len(w[i + 1]) > most and not (re.search(r"[.?!]$", w[i + 1]) and long + len(w[i + 1]) < most + 9): o.append(cur); cur = []
    return ([*o, cur] if cur else o)
ALL = []
def _all():
    if not ALL:
        for l in script.CAP:
            for q in chunks(l): ALL.append([q, q[0][1], end(l)])
        for i in range(len(ALL) - 1): ALL[i][2] = ALL[i + 1][1]
        ALL[-1][2] = 1e9
    return ALL
def caps(c, t, y=1500, z=72, until=1e9):
    """the spoken words, one by one; the word being said is white, words in CAPITALS are yellow"""
    for q, a, b in _all():
        if not a - .05 <= t < min(b - .05, until): continue
        ws_ = [blob(w, 8, z)[1] for w, *_ in q]; g = z * .25; tot = sum(ws_) + g * (len(q) - 1); k = min(1, 980 / tot); c.save(); c.translate(540, y); c.scale(k, k); x = -tot / 2
        for (w, s, key), wd in zip(q, ws_):
            on = clamp((t - s + .04) / .10); pop = 1 + .10 * math.exp(-max(0, t - s) * 11) * (t > s); c.save(); c.translate(x + wd / 2, 0); c.scale(pop, pop); col = C("#ffd23a") if key else C("#ffffff"); b_, _ = blob(w, 8, z); c.drawTextBlob(b_, -wd / 2, z * .36, P(AntiAlias=True, Color4f=skia.Color4f(mix(.42, col.fR, on), mix(.46, col.fG, on), mix(.58, col.fB, on), 1))); c.restore(); x += wd + g
        c.restore()
def title(c, t, a, b, t1=1e9, za=92, zb=112):
    """the question, there from the very first picture"""
    o = clamp((t1 - t) / .16)
    if o > 0: za = min(za, int(za * 980 / blob(a, 8, za)[1])); zb = min(zb, int(zb * 980 / blob(b, 8, zb)[1])); txt(c, a, 540, 132, za, "#ffffff", o); txt(c, b, 540, 246, zb, "#ffd23a", o)
def head(c, t, n, s, t0, t1=1e9, col="#ff5a3c", z=76):
    """1 or 2 in a circle, and what is tested"""
    u = out(t, t0, .35) * clamp((t1 - t) / .16)
    if u <= 0: return
    z = min(z, int(z * 830 / blob(s, 8, z)[1])); w = blob(s, 8, z)[1]; X = 540 - (w + 118) / 2; c.save(); c.translate(0, 24 * (1 - u)); (c.drawCircle(X + 44, 205, 44, P(AntiAlias=True, Color4f=C(col, u))), txt(c, str(n), X + 44, 205, 60, "#ffffff", u)) if n else None; txt(c, s, X + (118 if n else 59) + w / 2, 205, z, "#ffffff", u); c.restore()
def bar(c, t, label, v, t0, t1=1e9, y=1392, cols=("#4ac8a0", "#ffb02a", "#ff3a2a"), good=False):
    """the bar people wait for; v from 0 to 1"""
    u = out(t, t0, .35) * clamp((t1 - t) / .16); v = clamp(v)
    if u <= 0: return
    w = blob(label, 5, 46)[1]; right(c, label, 500, y + 16, 46, "#c8d2e8", u, f=5) if w < 440 else None; rrect(c, 530, y - 22, 470, 44, 22, "#232c48", u, 0); k = v * 2; i = min(1, int(k)); f = k - i; a, b = ([int(q[j:j+2], 16) for j in (1, 3, 5)] for q in cols[i:i+2]); col = "#%02x%02x%02x" % tuple(int(mix(p, q, f)) for p, q in zip(a, b)); wob = 1 + .012 * math.sin(t * 9) * (v > .7); rrect(c, 530, y - 22, max(44, 470 * min(1, v * wob)), 44, 22, col, u, 0)
def note(c, s, a=1., y=1592): txt(c, s, 540, y, 34, "#7482a4", a, f=5)
def view(c, fn, cam=(540, 500, 1.), y=PY, h=PH, k=1.):
    """draws fn(c), a picture 1080 wide and 1000 high, through a camera (centre x, centre y, zoom) into the band at y"""
    x0, y0, z = cam; c.save(); c.clipRect(skia.Rect.MakeXYWH(0, y, W, h)); c.translate(540, y + h / 2); c.scale(z * k, z * k); x0 = clamp(x0, 540 / (z * k), 1080 - 540 / (z * k)) if z * k > 1 else 540; y0 = clamp(y0, h / 2 / (z * k), 1000 - h / 2 / (z * k)) if z * k * 1000 > h else 500; c.translate(-x0, -y0); fn(c); c.restore()
def cams(t, keys):
    """a camera that glides: [(time, x, y, zoom), ...]"""
    a = keys[0]
    for b in keys:
        if t < b[0]: break
        a = b
    i = keys.index(a)
    if i == 0: return a[1:]
    u = inout(t, a[0], .95); p = keys[i - 1]; return tuple(mix(p[j], a[j], u) for j in (1, 2, 3))
class Sim:
    """the worked-out pictures of a simulation, 30 a second, coloured"""
    def __init__(s, name, stops, gamma=.8, x=0, y=0, size=(1080, 900), clear=None):
        s.d = np.load(HERE / f"sim/{name}.npy", mmap_mode="r"); s.lv = json.load(open(HERE / f"sim/{name}.json")); s.n = len(s.d); k = np.linspace(0, 1, 256) ** gamma; s.lut = np.stack([np.interp(k, [a for a, _ in stops], [int(h[1 + 2*j:3 + 2*j], 16) for _, h in stops]) for j in range(3)], 1).astype(np.uint8); s.r = skia.Rect.MakeXYWH(x, y, *size); s.clear = clear
    def level(s, f): return float(np.interp(f, range(s.n), s.lv))
    @functools.lru_cache(4)
    def pic(s, i):
        g = s.d[i]; im = np.empty((*g.shape, 4), np.uint8); im[..., :3] = s.lut[g]; im[..., 3] = 255
        if s.clear is not None: y0, y1, x0, x1 = s.clear; al = np.clip(g.astype(np.float32) * 2.6, 0, 235).astype(np.uint8); al[y0:y1, x0:x1] = 255; im[..., 3] = al
        return skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType)
    def draw(s, c, f):
        f = clamp(f, 0, s.n - 1); i = int(f); u = f - i; c.drawImageRect(s.pic(i), s.r, SAMP)
        if u > .04 and i + 1 < s.n: c.drawImageRect(s.pic(i + 1), s.r, SAMP, P(Alphaf=u))
