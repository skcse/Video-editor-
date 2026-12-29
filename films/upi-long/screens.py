"""Flat pictures put on the 3D objects: phone screens, a QR-like pattern (it cannot be scanned), a plain made-up note. python3 screens.py -> img/"""
import pathlib, random, skia
HERE = pathlib.Path(__file__).resolve().parent; F = HERE.parent / "gold/fonts"; F8, F5 = (skia.Typeface.MakeFromFile(str(F / f"tight{n}.ttf")) for n in (800, 500)); (HERE / "img").mkdir(exist_ok=True)
P = lambda **k: skia.Paint(AntiAlias=True, **k); C = lambda h, a=1.: skia.Color4f(*(int(h[i:i+2], 16) / 255 for i in (1, 3, 5)), a)
def put(c, s, x, y, z, col, f=F8, a=1.): ft = skia.Font(f, z); c.drawString(s, x - ft.measureText(s) / 2, y, ft, P(Color4f=C(col, a)))
def rr(c, x, y, w, h, r, col): c.drawRoundRect(skia.Rect.MakeXYWH(x, y, w, h), r, r, P(Color4f=C(col)))
def save(s, n): s.makeImageSnapshot().save(str(HERE / f"img/{n}.png"), skia.kPNG)
def qr(c, x, y, n, u, col="#1c1030", seed=4):
    """looks like a QR code, but the squares are random"""
    R = random.Random(seed); eye = lambda i, j: any(a - 1 <= i <= a + 7 and b - 1 <= j <= b + 7 for a, b in ((0, 0), (n - 7, 0), (0, n - 7))); mid = abs
    for i in range(n):
        for j in range(n):
            if not eye(i, j) and not (n // 2 - 4 <= i <= n // 2 + 4 and n // 2 - 4 <= j <= n // 2 + 4) and R.random() < .5: c.drawRect(skia.Rect.MakeXYWH(x + i * u, y + j * u, u + .6, u + .6), P(Color4f=C(col)))
    for a, b in ((0, 0), (n - 7, 0), (0, n - 7)): X, Y = x + a * u, y + b * u; rr(c, X, Y, 7 * u, 7 * u, u * 1.4, col); rr(c, X + u, Y + u, 5 * u, 5 * u, u, "#ffffff"); rr(c, X + 2 * u, Y + 2 * u, 3 * u, 3 * u, u * .7, col)
    m = (n / 2) * u; rr(c, x + m - 3.6 * u, y + m - 3.6 * u, 7.2 * u, 7.2 * u, 2 * u, "#e8602a"); put(c, "₹", x + m, y + m + 2.1 * u, 6 * u, "#fff6e2")
def phone(name, top, draw):
    W, H = 900, 1900; s = skia.Surface(W, H); c = s.getCanvas(); c.drawPaint(P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [C(q).toColor() for q in top]))); put(c, "9:41", 130, 92, 50, "#ffffff"); rr(c, W - 170, 56, 90, 40, 12, "#ffffff"); rr(c, W/2 - 110, 48, 220, 56, 28, "#0a0612"); draw(c, W, H); rr(c, W/2 - 150, 1822, 300, 14, 7, "#ffffff"); save(s, name)
def pay(c, W, H):
    put(c, "KISKO DENA HAI", W/2, 300, 60, "#cfe0ff", F5); put(c, "DUKAAN", W/2, 430, 120, "#ffffff"); rr(c, 70, 540, W - 140, 480, 60, "#ffffff"); put(c, "₹800", W/2, 845, 250, "#1c1030"); put(c, "UPI PIN", W/2, 1180, 64, "#cfe0ff", F5); [c.drawCircle(W/2 + (i - 1.5) * 130, 1290, 34, P(Color4f=C("#ffffff"))) for i in range(4)]; rr(c, 70, 1500, W - 140, 210, 105, "#ffc83a"); put(c, "BHEJO", W/2, 1645, 120, "#1c1030")
def done(c, W, H):
    c.drawCircle(W/2, 640, 210, P(Color4f=C("#ffffff"))); p = skia.Path(); p.moveTo(W/2 - 95, 650); p.lineTo(W/2 - 25, 720); p.lineTo(W/2 + 105, 570); c.drawPath(p, P(Style=skia.Paint.kStroke_Style, StrokeWidth=44, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join, Color4f=C("#1f8a4a"))); put(c, "₹800", W/2, 1150, 290, "#ffffff"); put(c, "BHEJ DIYE", W/2, 1330, 120, "#d6ffe4"); put(c, "dukaan ko", W/2, 1450, 70, "#d6ffe4", F5); rr(c, 250, 1560, 400, 120, 60, "#0f5a30"); put(c, "FEE ₹0", W/2, 1645, 74, "#ffe08a")
def app(c, W, H):
    put(c, "UPI APP", W/2, 320, 130, "#ffffff"); T = (("BHEJO", "#ffc83a"), ("RECHARGE", "#ff7a5a"), ("BILL", "#5ad0a0"), ("LOAN", "#ff9ac0"), ("BIMA", "#8ab8ff"), ("OFFERS", "#e0b0ff"))
    for i, (a, col) in enumerate(T): x, y = 70 + (i % 2) * 395, 440 + (i // 2) * 420; rr(c, x, y, 365, 380, 60, col); put(c, a, x + 182, y + 218, 58 if len(a) > 6 else 66, "#1c1030")
phone("pay", ("#1a2a7a", "#2a4ac8", "#4a8af0"), pay); phone("done", ("#0f7a3a", "#1f9a4e", "#3ac070"), done); phone("app", ("#2a1a6a", "#4a2aa0", "#7a4ad0"), app)
s = skia.Surface(900, 1260); c = s.getCanvas(); c.drawPaint(P(Color4f=C("#fffdf6"))); rr(c, 0, 0, 900, 190, 0, "#1c1030"); put(c, "SCAN KARO", 450, 132, 112, "#ffc83a"); qr(c, 104, 262, 29, 23.9); put(c, "DUKAAN", 450, 1100, 110, "#1c1030"); put(c, "UPI se paise do", 450, 1190, 62, "#6a5a7a", F5); save(s, "qr")
s = skia.Surface(1200, 520); c = s.getCanvas(); c.drawPaint(P(Shader=skia.GradientShader.MakeLinear([(0, 0), (1200, 520)], [C(q).toColor() for q in ("#d8e6c8", "#a8cc9a", "#d8e6c8")]))); [c.drawCircle(860, 260, 40 + i * 22, P(Style=skia.Paint.kStroke_Style, StrokeWidth=4, Color4f=C("#2a6a3a", .22))) for i in range(14)]; c.drawRoundRect(skia.Rect.MakeXYWH(26, 26, 1148, 468), 14, 14, P(Style=skia.Paint.kStroke_Style, StrokeWidth=8, Color4f=C("#1f5a2e"))); put(c, "₹500", 330, 330, 230, "#174a26"); put(c, "SIRF ANIMATION KE LIYE", 330, 430, 40, "#174a26", F5); save(s, "note")
