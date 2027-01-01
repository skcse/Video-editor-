"""The made-up phone's camera screen with a photo of the slip: python3 screen.py -> screen.png"""
import skia, pathlib
W, H = 900, 1900; s = skia.Surface(W, H); c = s.getCanvas(); F = lambda n, z: skia.Font(skia.Typeface.MakeFromFile(str(pathlib.Path(__file__).resolve().parent.parent / f"gold/fonts/tight{n}.ttf")), z); C = lambda h: skia.Color(*[int(h[i:i+2], 16) for i in (1, 3, 5)]); P = lambda h, **k: skia.Paint(AntiAlias=True, Color=C(h), **k)
def t(x, y, q, z, col, n=800, mid=True): f = F(n, z); c.drawString(q, x - (f.measureText(q) / 2 if mid else 0), y, f, P(col))
c.drawPaint(P("#0b0d12")); c.drawRect(skia.Rect.MakeXYWH(0, 150, W, 1290), P("#33485e")); c.save(); c.translate(450, 800); c.rotate(-4); c.drawRect(skia.Rect.MakeXYWH(-290, -500, 580, 1000), P("#fdfbf2"))
t(0, -400, "ATM SLIP", 78, "#1c2430"); [t(-250, -290 + i * 105, a, 50, "#5a6470", 500, False) or t(-250 + 190, -290 + i * 105, b, 56, "#1c2430", 800, False) for i, (a, b) in enumerate((("Tareekh", " 01-01-27"), ("Samay", " 20:15"), ("ATM ID", " AB1234")))]
t(0, 120, "- ₹10,000", 120, "#c8281c"); t(0, 240, "NOTE NAHI NIKLE", 62, "#1c2430"); t(0, 420, "sirf animation ke liye", 38, "#8a94a0", 500); c.restore()
for x, y, a, b in ((90, 260, 1, 1), (810, 260, -1, 1), (90, 1330, 1, -1), (810, 1330, -1, -1)): c.drawLine(x, y, x + 110 * a, y, P("#ffd23a", StrokeWidth=12)); c.drawLine(x, y, x, y + 110 * b, P("#ffd23a", StrokeWidth=12))
c.drawRoundRect(skia.Rect.MakeXYWH(330, 40, 240, 62), 31, 31, P("#000000")); c.drawCircle(450, 1650, 120, P("#ffffff", Style=skia.Paint.kStroke_Style, StrokeWidth=14)); c.drawCircle(450, 1650, 96, P("#ffffff")); s.makeImageSnapshot().save("screen.png", skia.kPNG)
