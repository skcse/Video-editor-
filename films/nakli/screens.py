"""The made-up payment screens. fake(c, bad) draws straight on a canvas (900 x 1900), so the film can zoom in as far as it likes. python3 screens.py -> img/"""
import pathlib, skia, importlib.util
HERE = pathlib.Path(__file__).resolve().parent
q = importlib.util.spec_from_file_location("scrU", HERE.parent / "upi-long/screens.py"); src = open(q.origin).read().split('def pay(c')[0].replace('HERE = pathlib.Path(__file__).resolve().parent', f'HERE = pathlib.Path("{HERE}")'); exec(src)
def lt(c, s, x, y, z, col, f=F5): c.drawString(s, x, y, skia.Font(f, z), P(Color4f=C(col)))
def rt(c, s, x, y, z, col, f=F8): ft = skia.Font(f, z); c.drawString(s, x - ft.measureText(s), y, ft, P(Color4f=C(col)))
def tickmark(c, x, y, r, col="#1f9a4e"): c.drawCircle(x, y, r, P(Color4f=C("#ffffff"))); p = skia.Path(); p.moveTo(x - r * .45, y + r * .04); p.lineTo(x - r * .12, y + r * .36); p.lineTo(x + r * .48, y - r * .32); c.drawPath(p, P(Style=skia.Paint.kStroke_Style, StrokeWidth=r * .20, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, Color4f=C(col)))
def bar(c, W, col="#ffffff"): put(c, "8:42", 130, 92, 50, col); rr(c, W - 170, 56, 90, 40, 12, col); rr(c, W/2 - 110, 48, 220, 56, 28, "#0a0612"); rr(c, W/2 - 150, 1836, 300, 14, 7, "#c8c0d0")
def fake(c, bad=True):
    """bad: 31 June, and the amount in words does not match"""
    W, H = 900, 1900; c.drawRect(skia.Rect.MakeWH(W, H), P(Color4f=C("#f4f2f8"))); c.drawRect(skia.Rect.MakeWH(W, 760), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 760)], [C("#12803e").toColor(), C("#2fb866").toColor()]))); bar(c, W); tickmark(c, W/2, 350, 150); put(c, "Payment Successful", W/2, 630, 76, "#ffffff")
    rr(c, 50, 700, W - 100, 960, 56, "#ffffff"); put(c, "₹2,000", W/2, 895, 180, "#1c1030"); put(c, "Rupees Two Hundred Only" if bad else "Rupees Two Thousand Only", W/2, 992, 60, "#6a5a7a", F5); rr(c, 110, 1060, W - 220, 4, 2, "#e0d8ea")
    for i, (a, b) in enumerate((("To", "RAJU KIRANA"), ("Date", "31 June 2026" if bad else "28 June 2026"), ("Time", "8:42 PM"), ("Ref.", "4281 7736 0915"))): y = 1165 + i * 125; lt(c, a, 110, y, 62, "#8a7a98"); rt(c, b, W - 110, y, 66, "#1c1030")
    rr(c, 50, 1700, W - 100, 116, 58, "#1f9a4e"); put(c, "DONE", W/2, 1782, 70, "#ffffff")
def mine(c, got):
    """your own bank app"""
    W, H = 900, 1900; c.drawRect(skia.Rect.MakeWH(W, H), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [C(k).toColor() for k in ("#1a2a7a", "#2a4ac8")]))); bar(c, W); put(c, "MERA BANK", W/2, 300, 120, "#ffffff"); put(c, "aaj aaya paisa", W/2, 400, 66, "#cfe0ff", F5); rr(c, 50, 480, W - 100, 640, 60, "#ffffff")
    if got: tickmark(c, W/2, 660, 0); c.drawCircle(W/2, 660, 110, P(Color4f=C("#1f9a4e"))); p = skia.Path(); p.moveTo(W/2 - 50, 665); p.lineTo(W/2 - 13, 700); p.lineTo(W/2 + 53, 625); c.drawPath(p, P(Style=skia.Paint.kStroke_Style, StrokeWidth=24, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, Color4f=C("#ffffff"))); put(c, "+ ₹2,000", W/2, 930, 150, "#1f8a4a"); put(c, "abhi aaya", W/2, 1040, 72, "#6a5a7a", F5)
    else: put(c, "₹0", W/2, 830, 300, "#d3202f"); put(c, "kuch nahi aaya", W/2, 980, 84, "#6a5a7a", F5)
    [(rr(c, 50, 1180 + i * 170, W - 100, 140, 40, "#3a5ad8"), rr(c, 110, 1225 + i * 170, 300, 26, 13, "#8aa4f0"), rr(c, W - 290, 1225 + i * 170, 180, 26, 13, "#8aa4f0")) for i in range(3)]
if __name__ == "__main__":
    for n, f in (("fake", lambda c: fake(c, True)), ("perfect", lambda c: fake(c, False)), ("bank0", lambda c: mine(c, False)), ("bank1", lambda c: mine(c, True))): s = skia.Surface(1350, 2850); c = s.getCanvas(); c.scale(1.5, 1.5); f(c); save(s, n)
