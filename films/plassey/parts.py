"""Extra pieces for the cinematic-film engine: paper-cut figures, two armies, a rolling coin, rain, captions."""
import math, os, sys, pathlib
import numpy as np, skia
from PIL import Image
sys.path.insert(0, os.environ.get("CINEMATIC_FILM", "cinematic-skill/skills/cinematic-film/scripts"))
import engine as en
from engine import (Item, clamp, ramp, ease_out_cubic, ease_in_out, ease_out_back, paint, color, draw_text, text_width, SAMPLING)

GOLD, INK, CREAM, RED, YEL = (226, 172, 62), (20, 16, 13), (250, 244, 230), (190, 28, 24), (255, 208, 40)


def _image(self, key, max_side=None):          # vertical video shows prints full height, so keep them sharp
    if key not in self.imgs:
        p = self.prep / key if "." in key else self.prep / "photos" / f"{key}.jpg"
        im = Image.open(p).convert("RGBA")
        if max_side: im.thumbnail((max_side, max_side), Image.LANCZOS)
        a = np.array(im, np.uint8, order="C")
        al = a[..., 3:].astype(np.uint16); a[..., :3] = (a[..., :3] * al // 255).astype(np.uint8)
        info = skia.ImageInfo.Make(im.width, im.height, skia.ColorType.kRGBA_8888_ColorType, skia.AlphaType.kPremul_AlphaType)
        self.imgs[key] = skia.Image.fromarray(np.ascontiguousarray(np.asarray(im)), colorType=skia.ColorType.kRGBA_8888_ColorType).withDefaultMipmaps()
    return self.imgs[key]


en.Res.image = _image


class Picture(Item):
    """A painting as a full wall panel: thin paper border and shadow, always there (the camera finds it)."""
    z = 5

    def __init__(self, key, x, y, w, rot=0, border=60, tint=None, t_in=-1, **k):
        super().__init__(t_in, None, None, False); self.key, self.x, self.y, self.w, self.rot, self.b, self.tint = key, x, y, w, rot, border, tint
        self.fall = None                       # (t, dur): the pin gives way and the picture swings off

    def h(self, res): m = res.meta[self.key]; return self.w * m["h"] / m["w"]

    def bounds(self, res):
        r = max(self.w, self.h(res)) + 800; return skia.Rect.MakeLTRB(self.x-r, self.y-r, self.x+r, self.y+r+4000)

    def draw(self, c, res, t):
        h = self.h(res); W, H = self.w + 2*self.b, h + 2*self.b; u = ramp(t, self.t_in, .35); s = 1 + .14 * (1 - ease_out_cubic(u)) if self.t_in > 0 else 1
        c.save(); c.translate(self.x, self.y)
        if self.fall:
            v = ramp(t, *self.fall); c.translate(-W/2, -H/2); c.rotate(26 * ease_out_back(clamp(v * 1.8), 2.2)); c.translate(W/2, H/2 + 26000 * max(0, v - .4) ** 2)
        c.rotate(self.rot); c.scale(s, s); a = u if self.t_in > 0 else 1
        c.drawRect(skia.Rect.MakeXYWH(-W/2+20, -H/2+50, W, H), paint((0, 0, 0), .65*a, blur=60))
        c.drawRect(skia.Rect.MakeXYWH(-W/2, -H/2, W, H), paint((236, 226, 204), a))
        p = skia.Paint(AntiAlias=True); p.setAlphaf(a); r = skia.Rect.MakeXYWH(-self.w/2, -h/2, self.w, h)
        c.drawImageRect(res.image(self.key), r, SAMPLING, p)
        if self.tint: d = self.tint(t); c.drawRect(r, paint((8, 8, 16), d)) if d > 0 else None
        c.restore()


class Cut(Item):
    """A figure cut out of a painting: pops up off the board, then breathes a little so it never freezes."""
    z = 30

    def __init__(self, key, x, y, h, t_in, rot=0, flip=False, frm=None, dur=.55, z=None, t_out=None, lean=None, grey=None):
        super().__init__(t_in, t_out, z); self.key, self.x, self.y, self.hh, self.rot, self.flip, self.frm, self.dur, self.lean, self.grey = key, x, y, h, rot, flip, frm, dur, lean, grey

    def bounds(self, res): r = self.hh * 1.6; return skia.Rect.MakeLTRB(self.x-r, self.y-r*1.2, self.x+r, self.y+r)
    def cues(self): return [("pop", self.t_in, .7, {}), ("whoosh", max(0, self.t_in - .12), .25, {})]

    def draw(self, c, res, t):                 # (x, y) is where the feet stand
        im = res.image(f"cut_{self.key}.png"); u = ramp(t, self.t_in, self.dur)
        if u <= 0: return
        e = ease_out_back(u, 1.6); a = min(1, u * 5) * self.fade(t); w = self.hh * im.width() / im.height()
        x, y, h = self.x, self.y, 1.0
        if self.frm: x = self.frm[0] + (x - self.frm[0]) * e; y = self.frm[1] + (y - self.frm[1]) * e; sc = self.frm[2] / self.hh + (1 - self.frm[2] / self.hh) * e; dy = 0
        else: sc = .55 + .45 * e; dy = (1 - ease_out_cubic(u)) * self.hh * .35
        sway = 1.1 * math.sin(t * 1.5 + self.x * .001); ln = self.lean(t) if self.lean else 0
        c.save(); c.translate(x, y + dy); c.rotate(self.rot + sway * .5 + ln); c.scale(-sc if self.flip else sc, sc * (1 + .006 * math.sin(t * 2.3)))
        r = skia.Rect.MakeXYWH(-w/2, -self.hh, w, self.hh)
        sh = skia.Paint(AntiAlias=True); sh.setColorFilter(skia.ColorFilters.Blend(skia.Color(0, 0, 0, 255), skia.BlendMode.kSrcIn)); sh.setAlphaf(.5 * a); sh.setImageFilter(skia.ImageFilters.Blur(34, 34))
        c.save(); c.translate(46, 60); c.drawImageRect(im, r, SAMPLING, sh); c.restore()
        p = skia.Paint(AntiAlias=True); p.setAlphaf(a); g = self.grey(t) if self.grey else 0
        if g > 0:
            k = 1 - g; L = (.30, .55, .15); m = []
            for i in range(3): m += [L[j] * g * .62 + (k if i == j else 0) for j in range(3)] + [0, 0]
            p.setColorFilter(skia.ColorFilters.Matrix(m + [0, 0, 0, 1, 0]))
        c.drawImageRect(im, r, SAMPLING, p); c.restore()


def _soldier(kind):
    """One tiny soldier as two paths: (coat, dark parts). Feet at 0,0; about 120 tall."""
    b, d = skia.Path(), skia.Path()
    b.moveTo(-19, -38); b.lineTo(-15, -84); b.quadTo(0, -92, 15, -84); b.lineTo(19, -38); b.close()
    d.addRect(-13, -40, -3, 0); d.addRect(3, -40, 13, 0); d.addCircle(0, -100, 11)
    if kind == "nawab": b.addOval(skia.Rect.MakeXYWH(-16, -122, 32, 19)); b.addCircle(2, -124, 6); d.addRect(23, -150, 27, 0); d.moveTo(18, -148); d.lineTo(25, -170); d.lineTo(32, -148); d.close()
    else: d.moveTo(-22, -108); d.quadTo(0, -128, 22, -108); d.lineTo(0, -114); d.close(); d.addRect(21, -132, 25, -20)
    return b, d


class Sheet(Item):
    """A big sheet of old paper with a faint map printed on it, so figures read dark on light."""
    z = 4

    def __init__(self, x, y, w, h, key=None, a=.35, rot=0): super().__init__(-1, None, None, False); self.a = (x, y, w, h, key, a, rot)
    def bounds(self, res): x, y, w, h = self.a[:4]; return skia.Rect.MakeXYWH(x-w/2-400, y-h/2-400, w+800, h+800)

    def draw(self, c, res, t):
        x, y, w, h, key, a, rot = self.a; r = skia.Rect.MakeXYWH(-w/2, -h/2, w, h); c.save(); c.translate(x, y); c.rotate(rot)
        c.drawRect(r.makeOffset(30, 60), paint((0, 0, 0), .6, blur=80)); c.drawRect(r, paint((226, 204, 160)))
        if key:
            im = res.image(key); q = max(w / im.width(), h / im.height()); p = skia.Paint(AntiAlias=True); p.setAlphaf(a); p.setBlendMode(skia.BlendMode.kMultiply); c.save(); c.clipRect(r); c.drawImageRect(im, skia.Rect.MakeXYWH(-im.width()*q/2, -im.height()*q/2, im.width()*q, im.height()*q), SAMPLING, p); c.restore()
        en.paper_fill(c, res, r, .55, 1.6, skia.BlendMode.kMultiply)
        g = skia.GradientShader.MakeRadial(skia.Point(0, 0), max(w, h) * .62, [skia.Color(0, 0, 0, 0), skia.Color(70, 36, 10, 0), skia.Color(70, 36, 10, 150)], [0, .55, 1]); c.drawRect(r, skia.Paint(Shader=g)); c.restore()


class Army(Item):
    """One little soldier = 100 men, so 50,000 against 3,000 is drawn to scale."""
    z = 12

    def __init__(self, kind, x, y, cols, n, gap, t0, t1, scale=1.0, rgb=(214, 150, 48), stand=None, seed=2):
        super().__init__(t0, None, None, False); r = np.random.default_rng(seed); self.n, self.s, self.rgb, self.stand = n, scale, rgb, stand
        rows = math.ceil(n / cols); self.b, self.d = _soldier(kind); self.p = []
        for i in range(n):
            q, k = divmod(i, cols); self.p.append((x + (k - (cols-1)/2) * gap + r.uniform(-9, 9) + (q % 2) * gap * .4, y + (q - (rows-1)/2) * gap * 1.12 + r.uniform(-7, 7), t0 + (t1 - t0) * (k * .4 + q) / (rows + cols * .4), r.uniform(0, 6.3)))
        xs, ys = [a[0] for a in self.p], [a[1] for a in self.p]; self.box = skia.Rect.MakeLTRB(min(xs)-300, min(ys)-400, max(xs)+300, max(ys)+300)

    def bounds(self, res): return self.box

    def draw(self, c, res, t):
        g = self.stand(t) if self.stand else 0
        col = tuple(self.rgb[i] * (1 - g) + (132, 118, 96)[i] * g for i in range(3)); B, D, S = paint(col), paint((30, 20, 14)), paint((0, 0, 0), .4)
        for x, y, ti, ph in self.p:
            u = ramp(t, ti, .22)
            if u <= 0: continue
            c.save(); c.translate(x, y - abs(math.sin(t * 5 + ph)) * 9 * (1 - g)); s = self.s * ease_out_back(u); c.scale(s, s)
            c.drawOval(skia.Rect.MakeXYWH(-22, -6, 60, 14), S); c.drawPath(self.d, D); c.drawPath(self.b, B); c.restore()


class Coin(Item):
    """The thread of the film: a gold coin that rolls from scene to scene. keys = (t, x, y, radius)."""
    z = 80

    def __init__(self, keys, t_out=None):
        super().__init__(keys[0][0], t_out, None, False); self.keys = keys; self.sp = [en.Spline([(k[0], k[i]) for k in keys]) for i in (1, 2, 3)]

    def draw(self, c, res, t):
        if t > self.keys[-1][0] + 1: return
        x, y, r = (s(t) for s in self.sp); x2, y2, _ = (s(t - .06) for s in self.sp); v = math.hypot(x - x2, y - y2); a = self.fade(t) * ramp(t, self.t_in, .1)
        if v > 60:
            for k in range(1, 7): xx, yy, _ = (s(t - .022 * k) for s in self.sp); c.drawCircle(xx, yy, r * (1 - k * .1), paint((255, 200, 90), .13 * a))
        coin(c, res, x, y, r, t * (5 + min(9, v * .012)), a)


def coin(c, res, x, y, r, spin, a=1.0):
    sx = math.cos(spin); q = max(.1, abs(sx)); c.save(); c.translate(x, y)
    c.drawOval(skia.Rect.MakeXYWH(-r*q + r*.12, -r + r*.2, 2*r*q, 2*r), paint((0, 0, 0), .45*a, blur=r*.18))
    c.scale(q, 1); c.drawCircle(-r*.05/q*.6, 0, r, paint((140, 92, 22), a))
    g = skia.GradientShader.MakeLinear([skia.Point(-r, -r), skia.Point(r, r)], [skia.Color(255, 232, 150), skia.Color(224, 168, 52), skia.Color(168, 112, 28)]); p = skia.Paint(AntiAlias=True, Shader=g); p.setAlphaf(a)
    c.drawCircle(0, 0, r*.97, p); c.drawCircle(0, 0, r*.80, paint((122, 78, 18), .8*a, stroke=r*.045))
    for i in range(24): th = i * math.pi / 12; c.drawCircle(math.cos(th)*r*.885, math.sin(th)*r*.885, r*.035, paint((122, 78, 18), .8*a))
    draw_text(c, res, "1757", 0, r*.22, r*.62, "cond", (110, 68, 14), a, .02, "center"); c.restore()


class CoinRain(Item):
    """Treasure: coins fall and pile up on a floor line."""
    z = 60

    def __init__(self, x, floor, width, t0, t1, n=190, r=120, seed=4):
        super().__init__(t0, None, None, False); g = np.random.default_rng(seed); self.c = []; self.fl = floor
        for i in range(n):
            f = i / n; px = x + g.normal(0, .27) * width; pile = floor - 1500 * f * math.exp(-((px - x) / (width * .33)) ** 2) + g.uniform(-60, 60)
            self.c.append((px, pile, t0 + (t1 - t0) * f, r * g.uniform(.75, 1.15), g.uniform(0, 6), g.uniform(-.45, .45)))
        self.box = skia.Rect.MakeLTRB(x - width, floor - 9000, x + width, floor + 600)

    def bounds(self, res): return self.box

    def draw(self, c, res, t):
        for x, y, ti, r, ph, tilt in self.c:
            u = (t - ti) / .55
            if u <= 0: continue
            if u < 1: coin(c, res, x, y - 6500 * (1 - u * u), r, ph + t * 14)
            else: c.save(); c.translate(x, y); c.rotate(math.degrees(tilt)); c.scale(1, .42); coin(c, res, 0, 0, r, 0); c.restore()


class Bar(Item):
    """Name on a paint-red strip that wipes in; optional small second line."""
    z = 70

    def __init__(self, text, x, y, size, t_in, sub=None, rgb=RED, fg=CREAM, rot=-2, t_out=None, align="center"):
        super().__init__(t_in, t_out); self.a = (text, x, y, size, sub, rgb, fg, rot)
    def cues(self): return [("slide", self.t_in, .5, {})]

    def draw(self, c, res, t):
        text, x, y, S, sub, rgb, fg, rot = self.a; u = ease_out_cubic(ramp(t, self.t_in, .28)); f = self.fade(t)
        if u <= 0 or f <= 0: return
        w = text_width(res, text, S, "cond", .03) + S * .7; h = S * 1.12; c.save(); c.translate(x, y); c.rotate(rot)
        c.drawRect(skia.Rect.MakeXYWH(-w/2 + 14, 24, w*u, h), paint((0, 0, 0), .5*f, blur=20)); c.save(); c.clipRect(skia.Rect.MakeXYWH(-w/2, 0, w*u, h)); c.drawRect(skia.Rect.MakeXYWH(-w/2, 0, w, h), paint(rgb, f)); draw_text(c, res, text, 0, h*.83, S, "cond", fg, f, .03, "center"); c.restore()
        if sub:
            v = ease_out_cubic(ramp(t, self.t_in + .2, .3)); s2 = S * .46; w2 = text_width(res, sub, s2, "cond", .06) + s2 * .8
            c.save(); c.clipRect(skia.Rect.MakeXYWH(-w2/2, h, w2*v, s2*1.2)); c.drawRect(skia.Rect.MakeXYWH(-w2/2, h, w2, s2*1.2), paint(INK, f)); draw_text(c, res, sub, 0, h + s2*.95, s2, "cond", YEL, f, .06, "center"); c.restore()
        c.restore()


class Rain(Item):
    """Rain and a lightning flash across whatever the camera sees."""
    z = 85

    def __init__(self, t0, t1, flashes): super().__init__(t0, t1, None, False); self.fl = flashes; g = np.random.default_rng(8); self.r = g.random((230, 4))

    def draw(self, c, res, t):
        v = res.view; a = ramp(t, self.t_in, .35) * self.fade(t); W, H = v.width(), v.height()
        c.drawRect(v, paint((14, 24, 44), .24 * a))
        for rx, ry, sp, ln in self.r:
            y = (ry + t * (1.9 + sp)) % 1.15 - .1; x = (rx - y * .12) % 1; L = H * (.035 + .05 * ln)
            c.drawLine(v.left()+x*W, v.top()+y*H, v.left()+x*W - L*.13, v.top()+y*H + L, paint((206, 222, 240), (.2 + .4*sp) * a, stroke=W * (.0012 + .0016*ln)))
        for f in self.fl:
            b = ramp(t, f, .04) * (1 - ramp(t, f + .05, .32)); c.drawRect(v, paint((226, 236, 255), .75 * b)) if b > 0 else None


class Dust(Item):
    z = 90
    def __init__(self): super().__init__(-1, None, None, False); self.r = np.random.default_rng(3).random((46, 5))
    def draw(self, c, res, t):
        v = res.view
        for a, b, s, k, ph in self.r:
            x = (a + t * .012 * (s - .4) - v.left() / v.width() * (.2 + .5*s)) % 1; y = (b - t * .016 * (.4 + s) - v.top() / v.height() * (.2 + .5*s)) % 1
            c.drawCircle(v.left() + x*v.width(), v.top() + y*v.height(), v.width() * (.0012 + .0035*k*k), paint((255, 226, 176), (.10 + .2*s) * (.6 + .4*math.sin(t*1.3 + ph*6.3)), blur=v.width() * .0015))


class Captions:
    """Two or three words at a time, word by word, key word boxed in yellow."""
    def __init__(self, chunks, res, W, H): self.c, self.res, self.W, self.H = chunks, res, W, H

    def draw(self, cv, t):
        cur = next((k for k in self.c if k["t0"] - .06 <= t < k["t1"]), None)
        if not cur: return
        S = self.W * .088; f = "cond"; ws = cur["words"]; gap = S * .25; wd = [text_width(self.res, w[0].upper(), S, f, .015) for w in ws]; tot = sum(wd) + gap * (len(ws)-1)
        if tot > self.W * .84: q = self.W * .84 / tot; S *= q; gap *= q; wd = [w*q for w in wd]; tot *= q
        x = self.W/2 - tot/2; y = self.H * .735; pop = ease_out_back(ramp(t, cur["t0"] - .06, .16), 1.5); cv.save(); cv.translate(self.W/2, y); cv.scale(.86 + .14*pop, .86 + .14*pop); cv.translate(-self.W/2, -y)
        for (w, wt, key), W in zip(ws, wd):
            on = t >= wt - .04; txt = w.upper()
            if key and on:
                u = ease_out_cubic(ramp(t, wt - .04, .13)); cv.drawRect(skia.Rect.MakeXYWH(x - S*.10 + 5, y - S*.83 + 7, (W + S*.2)*u, S*.98), paint((0, 0, 0), .55, blur=6)); cv.drawRect(skia.Rect.MakeXYWH(x - S*.10, y - S*.83, (W + S*.2)*u, S*.98), paint(YEL)); draw_text(cv, self.res, txt, x, y, S, f, (18, 14, 10), 1, .015)
            else:
                fo = self.res.font(f, S); fw = fo.getWidths(fo.textToGlyphs(txt)); cx = x
                for ch, q in zip(txt, fw): cv.drawString(ch, cx, y, fo, paint((0, 0, 0), .8, stroke=S*.12)); cx += q + .015*S
                draw_text(cv, self.res, txt, x, y, S, f, (255, 252, 244), 1 if on else .5, .015)
            x += W + gap
        cv.restore()
