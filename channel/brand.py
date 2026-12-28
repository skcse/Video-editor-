"""Logo and banner for the "Aisa Kyun?" channel.   python3 brand.py   (needs films/gold/objects)"""
import sys, pathlib
OUT = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(OUT.parent / "films/gold"))
from motion import *
def bg(c, w, h, cx, cy, r): c.drawPaint(P(Dither=True, Shader=skia.GradientShader.MakeRadial((cx, cy), r, [C("#a3203f").toColor(), C("#5a0f24").toColor(), C("#25050e").toColor()], [0, .5, 1])))
def gold(y0, y1): return skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [C("#fff0bd").toColor(), C("#ffc94f").toColor(), C("#e08f1a").toColor()], [0, .45, 1])
def save(s, name): s.makeImageSnapshot().save(str(OUT / name), skia.kPNG)
def question(c, x, y, size, coin):
    """a big ? whose dot is a gold coin"""
    f = font(8, size); g = f.textToGlyphs("?"); p = f.getPath(g[0]); b = p.getBounds(); cut = -size * .185; c.save(); c.translate(x - b.centerX(), y); c.save(); c.clipRect(skia.Rect.MakeLTRB(b.left() - 60, b.top() - 60, b.right() + 60, cut)); c.drawPath(p, P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .45), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, size * .03))); c.drawPath(p, P(AntiAlias=True, Shader=gold(b.top(), cut))); c.restore(); obj(c, "coin/029", b.centerX() - size * .035, -size * .055, size * coin, sh=.5); c.restore()
s = skia.Surface(800, 800); c = s.getCanvas(); bg(c, 800, 800, 400, 340, 620); c.drawCircle(400, 400, 372, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=10, Color4f=C("#f3c878", .9))); question(c, 400, 660, 720, .30); save(s, "logo.png")
s = skia.Surface(2560, 1440); c = s.getCanvas(); bg(c, 2560, 1440, 1280, 720, 1500)
for n, x, y, w, r in (("globe/010", 170, 470, 520, -8), ("ingot/013", 260, 1090, 560, -6), ("telephone", 2330, 1010, 640, 6), ("jewels", 2310, 380, 560, 4), ("clock", 1280, 210, 300, 0), ("plane", 1290, 1230, 520, -5)): obj(c, n, x, y, w, rot=r)
b, w = blob("Aisa Kyun?", 8, 250); c.drawTextBlob(b, 1280 - w/2, 760, P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .45), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16))); c.drawTextBlob(b, 1280 - w/2, 752, P(AntiAlias=True, Shader=gold(575, 765)))
b, w = blob("Roz ki cheezon ke peeche ki asli kahani", 5, 66); c.drawTextBlob(b, 1280 - w/2, 868, P(AntiAlias=True, Color4f=C("#f6e8c8"))); save(s, "banner.png")
