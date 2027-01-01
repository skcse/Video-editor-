"""The hill road seen through the windscreen, and the car's speed worked out from slope, gears and handbrake."""
from ways import *
HOR, FL, EY = 400, 820., 1.25; HAZE = (214, 224, 222); STEP = 3.; G = 9.81; SLOPE = .06                     # a 6 % slope: one metre down for every 17 metres
def rect(c, x, y, w, h, col, a=1.): c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P(AntiAlias=True, Color4f=C(col, a)))
def poly(c, pts, col, a=1.): p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col, a)))
def hexes(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def fill(c, pts, rgb, z):
    k = min(.92, z / 190); col = [mix(a, b, k) / 255 for a, b in zip(rgb, HAZE)]; p = skia.Path(); p.addPoly([skia.Point(*q) for q in pts], True); c.drawPath(p, P(AntiAlias=True, Color4f=skia.Color4f(*col, 1)))
def bend(s, opens):
    """how sharply the road turns at distance s (1 / radius, + is right)"""
    return 0. if s > opens - 30 else .0062 * math.sin(s / 31.) + .0048 * math.sin(s / 17. + 1.3)
class Drive:
    """speed and distance at every moment. marks: brake, third, second, hand, stop (seconds); the handbrake is as strong as it must be to stop at 'stop'"""
    def __init__(s, t0, end, brake, third, second, hand, stop, v0=60 / 3.6):
        s.t0, dt = t0, 1 / 120; s.dt = dt; v, d = v0, 0.; s.v, s.d = [], []; vh = None
        for i in range(int((end - t0) / dt) + 2):
            t = t0 + i * dt
            if t >= hand: vh = vh or v; s.pull = vh / (stop - hand); v = min(v, vh * clamp((stop - t) / (stop - hand)) ** .85)      # steady pull, a little gentler at the end
            elif t >= brake: v += (G * SLOPE - .10 - .00045 * v * v - (.12 if t < third else .75 if t < second else 1.55)) * dt
            d += v * dt; s.v.append(v); s.d.append(d)
    def at(s, t): i = int(clamp((t - s.t0) / s.dt, 0, len(s.v) - 1)); return s.v[i] * 3.6, s.d[i]
_hill = {}
def hills(c, turn):
    """sky, sun and far ranges; they slide when the road turns"""
    c.drawRect(skia.Rect.MakeWH(1080, 1000), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 470)], [C("#5fa8dc").toColor(), C("#bfe0ec").toColor(), C("#ffe9c4").toColor()], [0., .55, 1.]))); c.drawCircle(800 - turn * 260, 150, 62, P(AntiAlias=True, Color4f=C("#fff6d8"))); c.drawCircle(800 - turn * 260, 150, 110, P(AntiAlias=True, Color4f=C("#fff6d8", .25)))
    for k, (col, base, amp, sp) in enumerate((("#a9c3cc", 330, 74, 180), ("#83a9a8", 372, 62, 300), ("#5f8f7c", 410, 46, 460))):
        if k not in _hill: R = random.Random(20 + k); _hill[k] = [(R.uniform(.004, .011), R.uniform(0, 6.3), R.uniform(.3, 1)) for _ in range(5)]
        p = skia.Path(); p.moveTo(0, 620); [p.lineTo(x, base - amp * sum(a * math.sin((x + turn * sp + 4000) * f + q) for f, q, a in _hill[k]) / 2.2) for x in range(0, 1100, 20)]; p.lineTo(1080, 620); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C(col)))
    rect(c, 0, 470, 1080, 530, "#6b8f66")
def road(c, dist, opens, side=-1.75, turn=0.):
    """opens: where the rock on the left ends and flat empty ground begins; side: how far the eye is from the middle of the road"""
    hills(c, turn); n = 56; s0 = math.floor(dist / STEP) * STEP; zs = [s0 - dist + i * STEP for i in range(n + 1)]; h = x = 0.; X = []
    for z in zs: X.append(x); h += bend(dist + z, opens) * STEP; x += h * STEP if z > 0 else 0
    pr = lambda px, py, z, i: (540 + (px + X[i] - side) * FL / max(z, .9), HOR + (EY - py) * FL / max(z, .9))
    for i in range(n - 1, -1, -1):
        z0, z1 = max(zs[i], .9), zs[i + 1]
        if z1 <= .95: continue
        s = s0 + i * STEP; k = int(round(s / STEP)); R = random.Random(k); q = lambda px, py, j: pr(px, py, zs[i + j], i + j); strip = lambda a, b, rgb, y=0.: fill(c, [q(a, y, 0), q(b, y, 0), q(b, y, 1), q(a, y, 1)], rgb, z0); sh = 1 - .10 * (k % 2); op = s > opens
        strip(4.1, 9, (118, 140, 88)); strip(-420 if op else -8, -4.0, (176, 142, 98) if op else (128, 112, 84)); strip(-4.1, 4.1, tuple(int(v * (1 - .03 * (k % 2))) for v in (82, 85, 96)))
        [strip(a - .07, a + .07, (236, 236, 230)) for a in (-3.7, 3.7)]; (strip(-.07, .07, (250, 226, 120)) if k % 4 < 2 else None)
        if not op:                                                          # the rock face, cut by blasting, in lit and shaded blocks
            y0, y1 = [7.5 + 3.2 * math.sin(v * .21) + 1.8 * math.sin(v * .53 + 1) + random.Random(v * 7).uniform(-.8, .8) for v in (k, k + 1)]; lv = lambda v, f: random.Random(v * 11 + f).uniform(-.5, .5); cuts = (0, .22, .5, .78, 1.)
            for f in range(4): a, b = cuts[f], cuts[f + 1]; tone = (.66 + .13 * f + random.Random(k * 5 + f).uniform(-.10, .10)); fill(c, [q(-4.9 - a * 1.5 + lv(k, f), y0 * a, 0), q(-4.9 - a * 1.5 + lv(k + 1, f), y1 * a, 1), q(-4.9 - b * 1.5 + lv(k + 1, f + 1), y1 * b, 1), q(-4.9 - b * 1.5 + lv(k, f + 1), y0 * b, 0)], tuple(int(min(255, v * tone)) for v in (186, 126, 84)), z0)
            if k % 3 == 0: bx, by = q(-6.6, y0, 0); r_ = 1.5 * FL / z0; [fill(c, [(bx + r_ * m_ * math.cos(g), by - r_ * .5 + r_ * m_ * .8 * math.sin(g)) for g in [u * 6.283 / 9 for u in range(9)]], rgb, z0) for m_, rgb in ((1., (58, 104, 62)), (.62, (86, 136, 74)))] if r_ < 900 else None
        elif k % 5 == 0: bx, by = q(-16 - R.uniform(0, 16), 0, 0); r_ = .5 * FL / z0; fill(c, [(bx + r_ * math.cos(g), by + r_ * .6 * math.sin(g)) for g in [u * 6.283 / 8 for u in range(8)]], (122, 138, 74), z0)
        if z0 > 1.6:                                                        # the parapet: painted stones along the drop
            w = (34, 34, 38) if k % 2 else (246, 244, 236); a, b = 4.5, 4.95; e = lambda px, py, f: (540 + (px + mix(X[i], X[i + 1], f) - side) * FL / mix(z0, z1, f), HOR + (EY - py) * FL / mix(z0, z1, f)); fill(c, [e(a, 0, .0), e(a, .85, .0), e(a, .85, .62), e(a, 0, .62)], tuple(int(v * .78) for v in w), z0); fill(c, [e(a, .85, 0), e(b, .85, 0), e(b, .85, .62), e(a, .85, .62)], w, z0); fill(c, [e(a, 0, 0), e(b, 0, 0), e(b, .85, 0), e(a, .85, 0)], tuple(int(v * .9) for v in w), z0)
def cabin(c, t, kmh, turn, hazard=False, horn=0.):
    poly(c, [(0, 0), (64, 0), (0, 470)], "#14161d"); poly(c, [(1080, 0), (1016, 0), (1080, 470)], "#14161d"); rect(c, 0, 0, 1080, 26, "#14161d"); rrect(c, 400, -20, 280, 96, 30, "#1b1e27", 1, 0); p = skia.Path(); p.moveTo(0, 806); p.cubicTo(280, 752, 800, 752, 1080, 806); p.lineTo(1080, 1000); p.lineTo(0, 1000); p.close(); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 760), (0, 1000)], [C("#3a3f4c").toColor(), C("#12141b").toColor()])))
    x, y = 760, 1225; rrect(c, x - 200, 800, 400, 116, 54, "#0a0c12", 1, 0); txt(c, f"{int(kmh)}", x, 856, 84, "#ffffff" if kmh < 62 else "#ff8a7a"); txt(c, "km/h", x + 98, 872, 28, "#9aa6bc", f=5); on = hazard and (t * 1.5) % 1 < .5; [poly(c, [(x + s * 172, 856), (x + s * 138, 834), (x + s * 138, 878)], "#3ae08a" if on else "#26302e") for s in (-1, 1)]
    c.save(); c.translate(x, y); c.rotate(clamp(turn * 46, -60, 60)); [c.drawArc(skia.Rect.MakeXYWH(-250, -250, 500, 500), 0, 360, False, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=w_, Color4f=C(q_))) for w_, q_ in ((50, "#101218"), (30, "#262a35"))]; c.restore()
    if horn > 0: [c.drawArc(skia.Rect.MakeXYWH(x - r_, y - 150 - r_, 2 * r_, 2 * r_), 200, 140, False, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=16, Color4f=C("#ffd23a", horn * (1 - u)))) for u in [((t * 1.6 + j / 3) % 1) for j in range(3)] for r_ in (120 + 420 * u,)]
