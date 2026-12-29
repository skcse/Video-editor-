"""Flat pictures for the 3D objects: a made-up dollar note, a wedding card. python3 screens.py -> img/"""
import pathlib, skia, importlib.util
HERE = pathlib.Path(__file__).resolve().parent
q = importlib.util.spec_from_file_location("scrU", HERE.parent / "upi-long/screens.py"); src = open(q.origin).read().split('phone("pay"')[0].replace('HERE = pathlib.Path(__file__).resolve().parent', f'HERE = pathlib.Path("{HERE}")'); exec(src)
def picture(n, w, h, bg, f): s = skia.Surface(w, h); c = s.getCanvas(); c.drawPaint(P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [C(q).toColor() for q in bg]))); f(c, w, h); save(s, n)
def frame(c, w, h, m, col, z): c.drawRoundRect(skia.Rect.MakeXYWH(m, m, w - 2 * m, h - 2 * m), 26, 26, P(Style=skia.Paint.kStroke_Style, StrokeWidth=z, Color4f=C(col)))
def note(c, w, h):
    frame(c, w, h, 36, "#2a6a4a", 10); frame(c, w, h, 58, "#2a6a4a", 4); [c.drawCircle(w/2, h/2, 60 + i * 17, P(Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color4f=C("#5a9a78"))) for i in range(12)]; c.drawCircle(w/2, h/2, 150, P(Color4f=C("#2a6a4a"))); put(c, "$", w/2, h/2 + 88, 250, "#eaf6e4"); [put(c, "$", x, y, 120, "#2a6a4a") for x in (140, w - 140) for y in (170, h - 90)]; put(c, "DOLLAR", w * .22, h/2 + 26, 92, "#2a6a4a"); put(c, "(khilauna)", w * .78, h/2 + 20, 62, "#2a6a4a", F5)
def card(c, w, h):
    frame(c, w, h, 40, "#ffd98a", 12); frame(c, w, h, 66, "#ffd98a", 4)
    for i in range(16): a = i / 16 * 2 * 3.14159; import math; c.save(); c.translate(w/2 + 190 * math.cos(a), 400 + 190 * math.sin(a)); c.rotate(math.degrees(a)); c.drawOval(skia.Rect.MakeXYWH(-64, -26, 128, 52), P(Color4f=C("#ffd98a" if i % 2 else "#f0a83a"))); c.restore()
    c.drawCircle(w/2, 400, 120, P(Color4f=C("#ffe9b8"))); put(c, "&", w/2, 460, 190, "#a8101e"); put(c, "SHAADI", w/2, 800, 190, "#ffe9b8"); put(c, "ka nyota", w/2, 920, 96, "#ffd98a", F5)
picture("dollar", 1400, 620, ("#dcefd4", "#bfe0bc"), note); picture("card", 900, 1100, ("#c8202c", "#8a0e1a"), card)
