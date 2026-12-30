"""The made-up complaint screen on the phone (our own drawing, not the real AirSewa app): python3 screen.py -> screen.png"""
import skia, pathlib
W, H = 900, 1900; s = skia.Surface(W, H); c = s.getCanvas(); F = lambda n, z: skia.Font(skia.Typeface.MakeFromFile(str(pathlib.Path(__file__).resolve().parent.parent / f"gold/fonts/tight{n}.ttf")), z); C = lambda h: skia.Color(*[int(h[i:i+2], 16) for i in (1, 3, 5)])
P = lambda h: skia.Paint(AntiAlias=True, Color=C(h)); c.drawPaint(P("#eef4fb")); c.drawRect(skia.Rect.MakeWH(W, 520), P("#0f4f8f"))
def t(x, y, q, z, col, n=800, mid=True): f = F(n, z); c.drawString(q, x - (f.measureText(q) / 2 if mid else 0), y, f, P(col))
c.drawRoundRect(skia.Rect.MakeXYWH(330, 40, 240, 62), 31, 31, P("#07060a")); t(450, 280, "AirSewa", 150, "#ffffff"); t(450, 390, "Shikayat darj karo", 78, "#bfe0ff", 500)
for i, (a, b) in enumerate((("PNR", "• • • • • •"), ("Flight", "Delhi - Mumbai"), ("Kya hua?", "24 ghante se kam pehle cancel"))): y = 620 + i * 290; t(80, y, a, 60, "#5a6a80", 500, False); c.drawRoundRect(skia.Rect.MakeXYWH(70, y + 26, 760, 150), 30, 30, P("#ffffff")); t(110, y + 122, b, 58 if i < 2 else 50, "#12203a", 800, False)
c.drawRoundRect(skia.Rect.MakeXYWH(70, 1540, 760, 200), 60, 60, P("#ff7a1a")); t(450, 1670, "BHEJO", 110, "#ffffff"); c.drawRoundRect(skia.Rect.MakeXYWH(300, 1850, 300, 14), 7, 7, P("#8090a8")); s.makeImageSnapshot().save("screen.png", skia.kPNG)
