"""Draws the phone's screen and the RBI page. python3 screen.py -> screen.png   (no real app is shown)"""
import pathlib, skia
HERE = pathlib.Path(__file__).resolve().parent; F = HERE.parent / "gold/fonts"; F8, F5 = (skia.Typeface.MakeFromFile(str(F / f"tight{n}.ttf")) for n in (800, 500))
P = lambda **k: skia.Paint(AntiAlias=True, **k); C = lambda h, a=1.: skia.Color4f(*(int(h[i:i+2], 16) / 255 for i in (1, 3, 5)), a); W, H = 900, 1900
def put(c, s, y, z, col, f=F8, x=W/2, a=1.): ft = skia.Font(f, z); w = ft.measureText(s); c.drawString(s, x - w/2, y, ft, P(Color4f=C(col, a)))
s = skia.Surface(W, H); c = s.getCanvas(); c.drawPaint(P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [C(q).toColor() for q in ("#3a1a7a", "#6a2aa8", "#e0487a", "#ff9a4a")], [0, .35, .78, 1])))
put(c, "9:41", 92, 50, "#ffffff", x=130); c.drawRoundRect(skia.Rect.MakeXYWH(W - 170, 56, 90, 40), 12, 12, P(Style=skia.Paint.kStroke_Style, StrokeWidth=5, Color4f=C("#ffffff"))); c.drawRoundRect(skia.Rect.MakeXYWH(W - 162, 64, 58, 24), 6, 6, P(Color4f=C("#ffffff")))
c.drawRoundRect(skia.Rect.MakeXYWH(W/2 - 110, 48, 220, 56), 28, 28, P(Color4f=C("#0a0612")))
put(c, "MEGA OFFER", 300, 88, "#ffe08a"); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(60, 380, W - 120, 1020), 64, 64); c.drawRRect(r, P(Color4f=C("#fffaf0")))
put(c, "NO-COST", 570, 150, "#c81e4a"); put(c, "EMI", 790, 236, "#c81e4a"); c.drawLine(130, 860, W - 130, 860, P(Color4f=C("#d8c8b0"), StrokeWidth=5))
put(c, "₹2,000 × 6", 1020, 136, "#2a1240"); put(c, "Byaaj ₹0", 1190, 116, "#1f8a4a"); put(c, "phone ₹12,000", 1320, 66, "#7a6a88", F5)
b = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(60, 1490, W - 120, 220), 110, 110); c.drawRRect(b, P(Shader=skia.GradientShader.MakeLinear([(0, 1490), (0, 1710)], [C("#ffd84a").toColor(), C("#ffae1a").toColor()]))); put(c, "KHAREEDO", 1642, 118, "#3a1408")
c.drawRoundRect(skia.Rect.MakeXYWH(W/2 - 150, 1822, 300, 14), 7, 7, P(Color4f=C("#ffffff", .9))); s.makeImageSnapshot().save(str(HERE / "screen.png"), skia.kPNG)
