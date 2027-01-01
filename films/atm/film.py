"""ATM ne 10,000 kaate, note nahi aaye!  A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
from tall import *
PLATE = (lambda f: skia.Image.open(str(f)) if f.exists() else None)(HERE / "cinema/00000.png")
def topdark(c, h=900, a=.84): c.drawRect(skia.Rect.MakeXYWH(-60, -60, W + 120, h + 60), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [skia.Color4f(.02, .03, .08, a).toColor(), skia.Color4f(.02, .03, .08, a * .80).toColor(), 0], [0, .66, 1])))
def pushk(t, a, v=.10): return 1 + v * math.exp(-max(0, t - a) * 6) * (t > a)
def scr(c, t, x, y, w, h, t0, t1, k=1.):
    """what the machine shows: busy, then "take your notes", while nothing comes"""
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x - w/2, y - h/2, w, h)); c.drawRect(skia.Rect.MakeXYWH(x - w/2, y - h/2, w, h), P(Shader=skia.GradientShader.MakeLinear([(0, y - h/2), (0, y + h/2)], [C("#0f5cc0").toColor(), C("#0a2f78").toColor()])))
    if t < t0: txt(c, "₹10,000", x, y - h * .12, h * .36, "#ffffff"); txt(c, "nikaal rahe hain" + "." * (1 + int(t * 4) % 3), x, y + h * .24, h * .15, "#bfe0ff", f=5)
    else: b = 1 if t > t1 else .55 + .45 * math.sin(t * 9); txt(c, "KRIPYA", x, y - h * .25, h * .18, "#bfe0ff", f=5); txt(c, "NOTE LEIN", x, y + h * .02, h * .34, "#7dffb0", b); txt(c, "apne note neeche se uthayein", x, y + h * .33, h * .11, "#e6f2ff", f=5)
    c.drawRect(skia.Rect.MakeXYWH(x - w/2, y - h/2, w, h * .5), P(Color4f=C("#ffffff", .05))); c.restore()
def receipt(c, x, y, w, u, a="A/C SE KATE", b="- ₹10,000"):
    """the slip comes out of its slot; y is the slot"""
    if u <= 0: return
    h = w * 1.05; c.save(); c.clipRect(skia.Rect.MakeXYWH(x - w, y, 2 * w, 3000)); yy = y - h + h * u; rrect(c, x - w/2, yy, w, h, 6, "#fffdf4", 1, .35, "#f2ead6"); txt(c, a, x, yy + h * .30, w * .105, "#4a4038", f=5); txt(c, b, x, yy + h * .56, w * .19, RED); txt(c, "NOTE: 0", x, yy + h * .82, w * .12, "#4a4038"); c.restore()
def sms(c, x, y, u, t, a="BANK", b="₹10,000 kat gaye"):
    if u <= .02: return
    c.save(); c.translate(x, y); c.scale(u, u); rrect(c, -400, -86, 800, 172, 44, "#f6f8fc", 1, .4); rrect(c, -366, -50, 100, 100, 26, "#1aa05a", 1, 0); mail(c, -316, 0, 62); left(c, a, -236, -14, 44, "#6a7484", f=5); left(c, b, -236, 46, 62, "#141a26", f=8); c.restore()
SLOT = (540, 1552)
def hook(c, t):
    """everything can be read in the very first picture"""
    w = "party"; k, n, d = A(1, "काट"), A(1, "निकले"), A(1, "दिल"); k_ = 1.0 + .008 * t; c.save(); c.translate(540, 1300); c.scale(k_, k_); c.translate(-540, -1300); (c.drawImageRect(PLATE, skia.Rect.MakeWH(W, H), SAMP) if PLATE else (back(c, "slate", t), obj(c, "atmf", 540, 1300, 1500))); scr(c, t, 540, 1116, 640, 264, k - .1, n)
    X, Y = SLOT; u = out(t, k, .5); c.drawRect(skia.Rect.MakeXYWH(X - 258, Y - 28, 516, 56 * .92), P(Color4f=C("#000000", .9))); g = .5 + .5 * math.sin(t * 7); c.drawRect(skia.Rect.MakeXYWH(X - 258, Y - 28, 516, 52), P(Shader=skia.GradientShader.MakeRadial((X, Y), 300, [C("#ffb02a", .20 * g * u).toColor(), 0])))
    q = spring(t, n - .05, 2.2, .45); cross(c, X, Y, 62, q); receipt(c, 844, 1356, 250, out(t, k + .25, .7)); c.restore(); topdark(c)
    sms(c, 540, 1760, spring(t, k + .10, 2., .5), t)
    big(c, w, t, [("ATM ne ₹10,000 KAATE", -2)], 540, 170, 106, maxw=980); z = pushk(t, n, .12); c.save(); c.translate(540, 360); c.scale(z, z); c.translate(-540, -360); big(c, w, t, [("NOTE NAHI aaye!", -2)], 540, 370, 190, lit=True, col=("#ff9a80", "#ff4a36"), maxw=1000); c.restore(); big(c, w, t, [("Ab BANK bharega", -2)], 540, 570, 140, col=("#ffe04a", "#ffc02a"), maxw=980)
def rule(c, t):
    """the bank has five days"""
    t0, r, p, b, f = CUT(2), A(2, "आर"), A(2, "पाँच"), A(2, "बैंक"), A(2, "पूरा"); w = "blue"; back(c, w, t); g = inout(t, p - .16, .40)
    if g < 1: c.save(); c.translate(-W * g, 0); hit = A(2, "नियम"); a_ = -38 * (1 - into(t, hit - .12, .16)) * (t < hit + .04) ; item(c, "block", 540, 1390, 620, t, t0, sway=0); s = spring(t, t0, 1.9, .6); c.save(); c.translate(820, 1240); c.rotate(-a_ * .9); c.translate(-820, -1240); obj(c, "gavel", 540, 1130, 820 * s, sh=.35); c.restore(); c.restore()
    if g > 0:
        c.save(); c.translate(W * (1 - g), 0)
        for i in range(5):
            x = 540 + (i - 2) * 200; q = p + .10 + i * .16; page(c, x, 800, 176, "DIN", str(i + 1), "", spring(t, q, 2.2, .5), "#1f8a4a", 2 * (-1) ** i)
        item(c, "bank", 290, 1330, 560, t, b - .15, sway=.5); item(c, "wallet", 820, 1360, 480, t, b, sway=.8); v = clamp((t - f) / .75); e = v * v * (3 - 2 * v)
        if 0 < v < 1: obj(c, "bundle", mix(290, 820, e), mix(1240, 1290, e) - 260 * math.sin(e * math.pi), 420, rot=mix(-10, 12, e), sh=.4)
        plate(c, 820, 1660, "wapas", "₹10,000", spring(t, f + .72, 2, .5), "#1f8a4a", BUTTER, 88, 2); c.restore()
    big(c, w, t, [("PAR RUKO!", A(2))], 540, 190, 180, t1=r - .06, lit=True); big(c, w, t, [("RBI ka", r)], 540, 190, 150, t1=p - .06); big(c, w, t, [("NIYAM", A(2, "नियम"))], 540, 390, 230, t1=p - .06, lit=True); big(c, w, t, [("5 DIN mein", p)], 540, 190, 190, lit=True); big(c, w, t, [("POORA PAISA wapas", f)], 540, 380, 116, maxw=980); chip(c, 540, 1800, "naya RBI aadesh: 24 December 2026", spring(t, p + .6, 2, .6), "#10305a", "#e6f0ff", 44)
def late(c, t):
    """day 6 to day 15: a coin of 100 for every late day"""
    t0, h, s, p, z, m = CUT(3), A(3, "हर"), A(3, "सौ"), A(3, "पंद्रहवें"), A(3, "हज़ार"), A(3, "माँगना"); w = "alarm"; back(c, w, t); n = 0
    for i in range(15):
        x, y = 150 + (i % 5) * 195, 800 + (i // 5) * 262; ok = i < 5; q = t0 + .02 + i * .035 if ok else t0 + .2 + i * .03; lt = (s + (i - 5) * max(.10, (z - s) / 10)) if not ok else 1e9; L_ = clamp((t - lt) * 6); k = spring(t, q, 2.2, .6)
        if k <= .02: continue
        c.save(); c.translate(x, y); c.scale(k, k); rrect(c, -86, -112, 172, 224, 26, "#dff5e6" if ok else "#fff6e2", 1, .28); txt(c, "DIN", 0, -76, 36, "#6a5a50", f=5); txt(c, str(i + 1), 0, -14 if not ok else 6, 92, "#1f8a4a" if ok else "#a8201a"); (tick(c, 0, 76, 26, 1) if ok else None); c.restore()
        if not ok and L_ > 0: n += 1; u = bounce(t, lt, .45); coin(c, x, y + 62 - 260 * (1 - u), 104, t * .7, i * .11, sh=.35)
    if n: v = pushk(t, s + (n - 1) * max(.10, (z - s) / 10), .06); txt(c, f"₹100 × {n} din = ₹{n * 100:,}", 540, 1640, 84, "#ffe08a", 1, v)
    big(c, w, t, [("aur DER ki?", A(3))], 540, 190, 160, t1=h - .06, lit=True); big(c, w, t, [("har din ke", h)], 540, 170, 110, t1=p - .06); big(c, w, t, [("₹100 EXTRA", s)], 540, 360, 190, t1=p - .06, lit=True, maxw=980); big(c, w, t, [("15ve din mila?", p)], 540, 170, 120, t1=m - .06); big(c, w, t, [("₹1,000 EXTRA!", z)], 540, 370, 180, t1=m - .06, lit=True, maxw=980, col=("#ffe04a", "#ffc02a")); big(c, w, t, [("MAANGNA bhi", m)], 540, 180, 140); big(c, w, t, [("nahi padega!", A(3, "नहीं"))], 540, 370, 140, lit=True); chip(c, 540, 1790, "bank ko khud dena hai, bina shikayat ke bhi", spring(t, m + .1, 2, .6), "#6a0f08", "#ffe9a8", 42)
def danger(c, t):
    t0, a, n, th, d, k = CUT(4), A(4, "ए"), A(4, "नंबर"), A(4, "ठग"), A(4, "दिल्ली"), A(4, "पचास"); w = "slate"; back(c, w, t, 540, 1100); g = inout(t, d - .18, .42)
    if g < 1:
        c.save(); c.translate(-W * g, 0); z = 1 + .55 * inout(t, n - .30, .55); c.translate(540, 1290); c.scale(z, z); c.translate(-540, -mix(1290, 1470, clamp((z - 1) / .55))); item(c, "atmf", 540, 1180, 1360, t, t0 - .05, sway=0, g=False); u = spring(t, n - .18, 2.4, .5); sh = 6 * math.sin(t * 50) * math.exp(-max(0, t - th) * 5) * (t > th)
        if u > .02: c.save(); c.translate(540 + sh, 1578); c.rotate(-5); k_ = 1 + 1.2 * (1 - min(1, u)); c.scale(k_ * min(1, u * 2), k_ * min(1, u * 2)); rrect(c, -210, -98, 420, 196, 8, "#ffe45a", 1, .35, "#ffd21f"); txt(c, "HELPLINE", 0, -52, 54, "#a8101e"); txt(c, "98XXX XXX10", 0, 14, 62, "#1a1420"); txt(c, "24 ghante seva", 0, 66, 32, "#4a3a20", f=5); [c.drawRect(skia.Rect.MakeXYWH(x_ - 42, -112, 84, 30), P(Color4f=C("#f4f0e0", .75))) for x_ in (-160, 160)]; c.restore()
        s = spring(t, th - .04, 2.1, .42)
        if s > .02: c.save(); c.translate(540, 1578); c.rotate(-13); c.scale(s / z * 1.15, s / z * 1.15); R_ = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-300, -84, 600, 168), 18, 18); c.drawRRect(R_, P(AntiAlias=True, Color4f=C("#2a0508", .86))); c.drawRRect(R_, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=15, Color4f=C("#ff3a30"))); txt(c, "THAG KA!", 0, 0, 116, "#ff4a3c"); c.restore()
        c.restore(); c.save(); c.translate(-W * g, 0); topdark(c, 760, .90 * clamp((t - t0) * 4)); c.restore()
    if g > 0: c.save(); c.translate(W * (1 - g), 0); item(c, "policecap", 540, 1110, 900, t, d - .2, sway=1.); c.restore()
    big(c, w, t, [("ASLI KHATRA", A(4, "असली"))], 540, 190, 160, t1=a - .06, lit=True, col=("#ff9a80", "#ff4a36")); big(c, w, t, [("ATM par chipka", a)], 540, 180, 120, t1=th - .06); big(c, w, t, [("HELPLINE number?", A(4, "हेल्पलाइन"))], 540, 350, 124, t1=th - .06, lit=True, maxw=980); big(c, w, t, [("THAG ka bhi", th)], 540, 190, 160, t1=d - .06, lit=True, col=("#ff9a80", "#ff4a36")); big(c, w, t, [("ho sakta hai!", A(4, "हो"))], 540, 380, 130, t1=d - .06); big(c, w, t, [("DILLI mein ek gang", d)], 540, 180, 110, maxw=980); big(c, w, t, [("50+ CASE", k)], 540, 390, 220, lit=True, col=("#ffe04a", "#ffc02a"))
def todo(c, t):
    t0, p, k, b = CUT(5), A(5, "पर्ची"), A(5, "कार्ड"), A(5, "बैंक"); w = "lemon"; back(c, w, t); g = inout(t, k - .18, .42)
    if g < 1: c.save(); c.translate(-W * g, 0); item(c, "phone", 540, 1150, 1180, t, t0 + .05, sway=.8); f = clamp(1 - (t - A(5, "फ़ोटो") - .15) / .28) * (t > A(5, "फ़ोटो") + .15); (c.drawRect(skia.Rect.MakeWH(W, H), P(Color4f=C("#ffffff", .85 * f))) if f > 0 else None); c.restore()
    if g > 0:
        c.save(); c.translate(W * (1 - g), 0); item(c, "cardback", 540, 1060, 1120, t, k - .16, sway=.7); q = out(t, A(5, "नंबर") - .05, .5)
        if q > 0: o = skia.Path(); o.addOval(skia.Rect.MakeXYWH(540 - 400, 1122, 800, 200)); m = skia.PathMeasure(o, False); d_ = skia.Path(); m.getSegment(0, m.getLength() * q, d_, True); c.save(); c.rotate(7, 540, 1222); c.drawPath(d_, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=15, StrokeCap=P.kRound_Cap, Color4f=C(RED))); c.restore()
        plate(c, 540, 1560, "isi number par", "BANK ko PHONE", spring(t, b, 2, .5), "#1f8a4a", BUTTER, 100, -1.5); c.restore()
    big(c, w, t, [("toh KARNA kya hai?", A(5))], 540, 190, 118, t1=p - .06, maxw=980); big(c, w, t, [("1. PARCHI ki", p)], 540, 190, 150, t1=k - .06); big(c, w, t, [("PHOTO lo", A(5, "फ़ोटो"))], 540, 380, 180, t1=k - .06, lit=True, col=("#d8203a", "#8e0f22")); big(c, w, t, [("2. CARD ke PEECHE", k)], 540, 190, 120, maxw=980); big(c, w, t, [("wala NUMBER", A(5, "वाले"))], 540, 370, 150, lit=True, col=("#d8203a", "#8e0f22")); chip(c, 540, 1740, "30 din mein jawab nahi? RBI Ombudsman: cms.rbi.org.in", spring(t, b + .35, 2, .6), "#4a1a6a", "#fff2c0", 34)
def keep(c, t):
    w = "night"; back(c, w, t, 540, 1000); yaad(c, t, [("ATM se paisa kata, note nahi aaye?", "5 DIN mein wapas", A(6, "पाँच"), "#1f8a4a"), ("usse zyada der?", "₹100 ROZ extra", A(6, "फिर"), "#c8281c"), ("phone kahan karna hai?", "CARD ke peeche ka number", A(6, "फिर") + .55, "#2a1a6a")], CUT(6) + .02)
def ask(c, t):
    t0, h, k = CUT(7), A(7, "कभी"), A(7, "कमेंट"); w = "party"; back(c, w, t); item(c, "atmf", 540, 1230, 1180, t, t0 - .04, sway=.3); s = spring(t, h - .05, 1.9, .5); says(c, 540, 690, 760, 210, s, "#fffaf0"); txt(c, "mere saath hua!", 540, 690, 88, PLUM, clamp(s), max(.02, s)); big(c, w, t, [("Aapke saath", A(7))], 540, 180, 140, t1=k - .06); big(c, w, t, [("KABHI hua?", h)], 540, 380, 190, t1=k - .06, lit=True); big(c, w, t, [("COMMENT", k)], 540, 190, 180, lit=True); big(c, w, t, [("mein batao!", A(7, "बताओ"))], 540, 390, 150)
SC = [(0, "cut", hook), (CUT(2), "zoom", rule), (CUT(3), "up", late), (CUT(4), "cut", danger), (CUT(5), "left", todo), (CUT(6), "zoom", keep), (CUT(7), "up", ask)]
SC = pushed(SC, (hook,))
if __name__ == "__main__": run(SC)
