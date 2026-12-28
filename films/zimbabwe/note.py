"""Draws our own version of the 100 trillion note (not a copy of the real design). python3 note.py  -> note.png"""
import math, random, pathlib, sys, skia
HERE = pathlib.Path(__file__).resolve().parent; F = HERE.parent / "gold/fonts"; W, H = 2400, 1160
P = lambda **k: skia.Paint(AntiAlias=True, **k); C = lambda h, a=1.: skia.Color4f(*(int(h[i:i+2], 16) / 255 for i in (1, 3, 5)), a)
F8, F5 = (skia.Typeface.MakeFromFile(str(F / n)) for n in ("tight800.ttf", "tight500.ttf")) if (F / "tight500.ttf").exists() else (skia.Typeface.MakeFromFile(str(F / "tight800.ttf")),) * 2
INK, TEAL, RUST = "#0f3a44", "#1d6f73", "#c2541f"
def put(c, s, x, y, z, col=INK, a=1., f=F8, mid=False, wmax=None):
    ft = skia.Font(f, z); w = ft.measureText(s)
    if wmax and w > wmax: ft = skia.Font(f, z * wmax / w); w = wmax
    c.drawString(s, x - (w / 2 if mid else 0), y, ft, P(Color4f=C(col, a))); return w
def grad(a, b, *cols): return skia.GradientShader.MakeLinear([a, b], [C(q).toColor() for q in cols])
def rosette(c, x, y, r, col, a, n=26, k=7):
    for i in range(n):
        p = skia.Path(); ph = i / n * 2 * math.pi / k
        for j in range(181): q = j / 180 * 2 * math.pi; R = r * (.62 + .38 * math.cos(k * q + ph * k)) * (.55 + .45 * i / n); (p.moveTo if j == 0 else p.lineTo)(x + R * math.cos(q), y + R * math.sin(q))
        c.drawPath(p, P(Style=skia.Paint.kStroke_Style, StrokeWidth=1.6, Color4f=C(col, a)))
def boulder(c, x, y, w, h, rot, seed, dark="#6f5a48", light="#e0c19a"):
    R = random.Random(seed); c.save(); c.translate(x, y); c.rotate(rot); p = skia.Path(); n = 11; pts = [((w/2) * (1 + R.uniform(-.09, .09)) * math.copysign(abs(math.cos(a)) ** .75, math.cos(a)), (h/2) * (1 + R.uniform(-.09, .09)) * math.copysign(abs(math.sin(a)) ** .75, math.sin(a))) for a in [i / n * 2 * math.pi for i in range(n)]]; m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); p.moveTo(*m(pts[-1], pts[0])); [p.quadTo(*pts[i], *m(pts[i], pts[(i + 1) % n])) for i in range(n)]; p.close()
    c.drawPath(p, P(Shader=grad((-w * .3, -h/2), (w * .3, h/2), light, "#a98660", dark))); c.save(); c.clipPath(p, True); [c.drawLine(-w, y0, w, y0 + R.uniform(-30, 30), P(Color4f=C("#3a2a20", .22), StrokeWidth=3)) for y0 in range(int(-h/2), int(h/2), 13)]; c.restore(); c.drawPath(p, P(Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color4f=C("#3a2a20", .8))); c.restore()
def draw():
    s = skia.Surface(W, H); c = s.getCanvas(); c.drawPaint(P(Shader=grad((0, 0), (W, H), "#d6ece4", "#f7e9c8", "#f3cfa2", "#cfe6e2")))
    for i in range(70): p = skia.Path(); p.moveTo(-20, i * 18 - 40); [p.cubicTo(x + 130, i * 18 - 40 + 46 * math.sin(i * .21 + x * .004), x + 260, i * 18 - 40 - 46 * math.sin(i * .17), x + 400, i * 18 - 40 + 24 * math.sin(i * .3 + x)) for x in range(-20, W, 400)]; c.drawPath(p, P(Style=skia.Paint.kStroke_Style, StrokeWidth=2, Color4f=C(TEAL if i % 2 else RUST, .17)))
    rosette(c, 1480, 520, 520, TEAL, .20, 34, 9); rosette(c, 2130, 250, 210, RUST, .42, 22, 6)
    c.drawRoundRect(skia.Rect.MakeXYWH(34, 34, W - 68, H - 68), 26, 26, P(Style=skia.Paint.kStroke_Style, StrokeWidth=12, Color4f=C(INK, .9))); c.drawRoundRect(skia.Rect.MakeXYWH(58, 58, W - 116, H - 116), 16, 16, P(Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color4f=C(RUST, .9)))
    c.save(); c.translate(24, -80); c.scale(.86, .86); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(100, 220, 560, 560), 280, 280); c.save(); c.clipRRect(r, True); c.drawPaint(P(Shader=grad((0, 220), (0, 780), "#f08a3a", "#f9c777", "#fbe6b4"))); c.drawCircle(500, 430, 70, P(Color4f=C("#fff3cf"))); c.drawRect(skia.Rect.MakeXYWH(90, 690, 600, 120), P(Color4f=C("#7a3a1c"))); boulder(c, 360, 650, 300, 170, 2, 3); boulder(c, 345, 510, 230, 130, -7, 5); boulder(c, 375, 365, 290, 175, 9, 8); c.restore(); c.drawRRect(r, P(Style=skia.Paint.kStroke_Style, StrokeWidth=12, Color4f=C(INK))); c.restore()
    put(c, "ZIMBABWE", 660, 255, 170, INK); put(c, "100", 2130, 292, 150, INK, mid=True)
    put(c, "ONE HUNDRED TRILLION DOLLARS", 664, 460, 104, RUST, wmax=1560)
    put(c, "100,000,000,000,000", 104, 850, 420, INK, wmax=2190)
    put(c, "KAHANI KE LIYE BANAYA NOTE", 110, 1010, 54, TEAL, .95); put(c, "AA 0000014", 1900, 1010, 66, RUST)
    for x in range(84, W - 100, 46): c.drawCircle(x, 1076, 9, P(Color4f=C(TEAL, .55))); c.drawCircle(x, 84, 9, P(Color4f=C(TEAL, .0)))
    s.makeImageSnapshot().save(str(HERE / "note.png"), skia.kPNG)
draw()
