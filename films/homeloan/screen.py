"""The made-up phone's screen: python3 screen.py -> screen.png"""
import skia, pathlib, math
W, H = 900, 1900; s = skia.Surface(W, H); c = s.getCanvas(); F = lambda n, z: skia.Font(skia.Typeface.MakeFromFile(str(pathlib.Path(__file__).resolve().parent.parent / f"gold/fonts/tight{n}.ttf")), z); C = lambda h: skia.Color(*[int(h[i:i+2], 16) for i in (1, 3, 5)])
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (W, H)], [C("#1a1446"), C("#5a2aa8"), C("#ff5a8a"), C("#ffb45a")], [0, .4, .75, 1])))
for i, (x, y, r, a) in enumerate(((200, 1500, 520, .20), (760, 1250, 420, .18), (420, 1820, 560, .22))): c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(1, 1, 1, a)))
def t(x, y, q, z, n=800, a=1.): f = F(n, z); c.drawString(q, x - f.measureText(q) / 2, y, f, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(1, 1, 1, a)))
c.drawRoundRect(skia.Rect.MakeXYWH(330, 40, 240, 62), 31, 31, skia.Paint(AntiAlias=True, Color=C("#07060a"))); t(450, 420, "9:41", 250); t(450, 520, "Guruvaar", 66, 500, .9); t(450, 1010, "NAYA", 200); t(450, 1190, "PHONE", 200)
c.drawRoundRect(skia.Rect.MakeXYWH(300, 1850, 300, 14), 7, 7, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(1, 1, 1, .8))); s.makeImageSnapshot().save("screen.png", skia.kPNG)
