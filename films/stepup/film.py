"""Same 10,000 ki SIP: ek ko 1 crore, doosre ko 2 crore?!  A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
from tall import *
ORANGE, TEAL, LO, LT = "#e0552e", "#18a08c", "#ffc2a8", "#a4ecdc"      # the first friend, the second friend, and their profit
PLATE = (lambda f: skia.Image.open(str(f)) if f.exists() else None)(HERE / "cinema/plate.png")
# ---- the sums: 10,000 a month for 20 years at 12% a year (1% a month, paid at the start of the month) ----
def sip(step):
    v, own, q, pay = 0., 0., [0.], []
    for m in range(240): p = 10000 * (1 + step) ** (m // 12); own += p; v = (v + p) * 1.01; q.append(v); (pay.append(p) if m % 12 == 0 else None)
    return q, own, pay
V1, OWN1, PAY1 = sip(0); V2, OWN2, PAY2 = sip(.10); L = 1e5
assert (round(V1[-1] / L, 1), round(V2[-1] / L, 1), round(OWN1 / L, 1), round(OWN2 / L, 1), round(PAY2[-1])) == (99.9, 198.9, 24.0, 68.7, 61159)
SALARY = 50000; assert round(PAY2[-1] / (SALARY * 1.1 ** 19), 3) == .2
def topdark(c, h=1000, a=.80): c.drawRect(skia.Rect.MakeXYWH(-60, -60, W + 120, h + 60), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [skia.Color4f(.04, .03, .10, a).toColor(), skia.Color4f(.04, .03, .10, a * .78).toColor(), 0], [0, .62, 1])))
def tree(c, k, x, base, z, u, t, sway=.5, sh=.40):
    """a tree at growth u (0 a sprout, 1 full), standing on the line `base`"""
    n = 24 if k == "a" else 30; q = clamp(u) * (n - 1); i = min(int(q), n - 2); c.save(); c.translate(x, base); c.rotate(sway * math.sin(t * 1.7 + x * .01)); ground(c, 0, 4, z * .34, .40); obj(c, (f"tree{k}/{i:03d}", f"tree{k}/{i + 1:03d}", q - i), 0, -.434 * z, z, sh=sh, dy=.02); c.restore()
def pushk(t, a, v=.10): return 1 + v * math.exp(-max(0, t - a) * 6) * (t > a)
def hook(c, t):
    """everything can be read in the very first picture; the trees shrink back to sprouts and grow again"""
    w = "party"; a, a2, b, b2 = A(1, "एक"), A(1, "एक", 2), A(1, "दूसरे"), A(1, "दो"); k_ = 1.02 + .010 * t; c.save(); c.translate(540, 1500); c.scale(k_, k_); c.translate(-540, -1500); (c.drawImageRect(PLATE, skia.Rect.MakeWH(W, H), SAMP) if PLATE else back(c, "slate", t)); c.restore(); topdark(c); r = 1 - inout(t, .16, .55); g1, g2 = max(r, inout(t, a - .15, max(.8, a2 - a + .55))), max(r, inout(t, b - .15, max(.9, b2 - b + .65)))
    tree(c, "a", 280, BASE, 900, g1, t); tree(c, "b", 740, BASE, 900, g2, t)
    big(c, w, t, [("Same ₹10,000 ki SIP", -2)], 540, 180, 112, maxw=980)
    for s, y, z, q, col in (("₹1 CRORE", 350, 170, a2, ("#fff8ea", "#ffd2b0")), ("ya ₹2 CRORE?!", 560, 190, b2, ("#ffe04a", "#ffc02a"))): k = pushk(t, q); c.save(); c.translate(540, y); c.scale(k, k); c.translate(-540, -y); big(c, w, t, [(s, -2)], 540, y, z, lit=y > 400, col=col, maxw=1000); c.restore()
    plate(c, 280, 1650, "pehla dost", "₹1 crore", spring(t, a2 - .04, 2, .5), ORANGE, BUTTER, 82, -2); plate(c, 740, 1650, "doosra dost", "₹2 crore", spring(t, b2 - .04, 2, .5), TEAL, BUTTER, 82, 2)
BASE = 1452
X0, DX, YB, QP = 92, 45.3, 1610, 780 / 61159
def years(c, t, w, pay, col, col2, when, ghost=False):
    for i, p in enumerate(pay):
        u = out(t, when(i), .30); h = p * QP * u
        if ghost: c.drawRect(skia.Rect.MakeXYWH(X0 + i * DX, YB - 10000 * QP, DX - 5, 10000 * QP), P(Color4f=C(ORANGE, .9)))
        rrect(c, X0 + i * DX, YB - h, DX - 5, h, 8, col, 1, 0, col2) if u > 0 else None
    c.drawLine(60, YB, 1020, YB, P(Color4f=C(BUTTER, .8), StrokeWidth=6)); [txt(c, s, X0 + (i + .5) * DX, YB + 44, 44, WORLD[w]["small"], f=5) for i, s in ((.6, "saal 1"), (9, "10"), (18.4, "saal 20"))]
def same(c, t):
    t0, y_, h, d = CUT(2), A(2, "बीस"), A(2, "हर"), A(2, "दस"); w = "blue"; back(c, w, t); e = Z(2) - .1; when = lambda i: y_ - .1 + (e - y_) * i / 20; years(c, t, w, PAY1, "#ff8a5a", ORANGE, when); u = clamp((t - y_ + .1) / max(.1, e - y_)); tree(c, "a", 540, 1300, 1040, .62 * u, t, sway=.8)
    if t > y_ - .1: x = X0 + (u * 19.4 + .4) * DX; coin(c, x, YB - 10000 * QP - 52, 104, t * 1.4, 0, sh=.3)
    big(c, w, t, [("PEHLA DOST", A(2))], 540, 190, 160, lit=True); big(c, w, t, [("20 saal tak", y_)], 540, 350, 110, t1=d - .06); big(c, w, t, [("WAHI ₹10,000", A(2, "वही"))], 540, 380, 170, lit=True, col=("#ffd2b0", "#ff9a68")) if t >= d - .06 else None
def steps(c, t):
    """the same picture, but the columns climb"""
    t0, b, h, s, d, z = CUT(3), A(3, "बस"), A(3, "हर"), A(3, "एस"), A(3, "दस"), A(3, "बढ़ा"); w = "teal"; back(c, w, t); e = Z(3) + .05; when = lambda i: h + (e - h) * .92 * i / 20; years(c, t, w, PAY2, "#8ff0dc", "#18b09a", when, ghost=True); u = clamp((t - h) / max(.1, (e - h) * .92)); i = min(19, int(u * 20)); f = u * 20 - i; j = max(0, i - 1)
    y0, y1 = (YB - PAY2[j] * QP if i else YB - 10000 * QP), YB - PAY2[i] * QP; g = clamp(f * 1.6); coin(c, X0 + (i + .45) * DX - DX * (1 - g) * (i > 0), mix(y0, y1, g) - 54 - 46 * math.sin(min(1, f * 1.6) * math.pi) * (0 < t - h) * (u < 1), 112, t * 1.4, 0, sh=.3); tree(c, "b", 300, 1190, 900, .04 + .52 * u, t, sway=.8)
    big(c, w, t, [("DOOSRA DOST", A(3))], 540, 190, 150, lit=True); big(c, w, t, [("bas EK CHEEZ badli", b)], 540, 350, 104, t1=h - .06); big(c, w, t, [("SALARY badhi...", A(3, "सैलरी"))], 540, 360, 120, t1=s - .06); big(c, w, t, [("SIP bhi +10%", s)], 540, 380, 160, lit=True, col=("#ffe04a", "#ffc02a")); (txt(c, "har saal", 540, 500, 84, "#dcf6f0", clamp((t - d) * 5), f=5))
def grow(c, t):
    """both lines from the same sum, month by month"""
    t0, k, a, b = CUT(4), A(4, "रिटर्न"), A(4, "एक"), A(4, "दो"); w = "night"; back(c, w, t, 540, 1100); x0, x1, y0, y1 = 130, 960, 1560, 760; px = lambda m: x0 + (x1 - x0) * m / 240; py = lambda v: y0 - (y0 - y1) * v / 2e7
    for v, s in ((50, "50 L"), (100, "1 Cr"), (150, "1.5 Cr"), (200, "2 Cr")): c.drawLine(x0, py(v * L), x1 + 40, py(v * L), P(Color4f=C("#ffffff", .10), StrokeWidth=3)); right(c, s, x0 - 14, py(v * L) + 12, 34, "#b8accc", .9, f=5)
    c.drawLine(x0, y0, x1 + 40, y0, P(Color4f=C("#ffffff", .55), StrokeWidth=5)); [txt(c, f"{y_}", px(y_ * 12), y0 + 44, 46, "#d8cef0", f=5) for y_ in (0, 5, 10, 15, 20)]; txt(c, "saal", (px(60) + px(120)) / 2, y0 + 44, 40, "#b8accc", f=5); u1, u2 = inout(t, k - .1, max(.8, a - k + .35)), inout(t, a + .5, max(.8, b - a - .1))
    for q, col, z, u in ((V1, ORANGE, 14, u1), (V2, TEAL, 16, u2)):
        if u <= 0: continue
        n = 240 * u; p = skia.Path(); p.moveTo(px(0), py(0)); [p.lineTo(px(i), py(q[i])) for i in range(1, int(n) + 1)]; i = int(n); y_ = q[i] + (q[min(240, i + 1)] - q[i]) * (n - i); p.lineTo(px(n), py(y_)); c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=z, StrokeCap=P.kRound_Cap, StrokeJoin=P.kRound_Join, Color4f=C(col))); c.drawCircle(px(n), py(y_), 20, P(AntiAlias=True, Color4f=C("#ffffff"))); c.drawCircle(px(n), py(y_), 14, P(AntiAlias=True, Color4f=C(col)))
    plate(c, 838, 1482, "pehla dost", "₹99.9 lakh", spring(t, a - .04, 2, .5), "#8e2c10", BUTTER, 60); plate(c, 640, py(V2[-1]) + 30, "doosra dost", "₹1.99 crore", spring(t, b - .04, 2, .5), "#0c6a5a", BUTTER, 76)
    big(c, w, t, [("12% return", A(4))], 540, 190, 170, t1=a - .06, lit=True); big(c, w, t, [("MAANO, toh...", A(4, "मानो"))], 540, 380, 120, t1=a - .06); big(c, w, t, [("pehla:", a)], 540, 160, 100, t1=A(4, "और") - .06, col=("#ffd2b0", "#ffb08a")); big(c, w, t, [("~₹1 CRORE", a)], 540, 350, 200, t1=A(4, "और") - .06, lit=True, maxw=980); big(c, w, t, [("aur doosra?", A(4, "और"))], 540, 160, 100, col=("#c8fff2", "#8ff0dc")); big(c, w, t, [("~₹2 CRORE!", b)], 540, 350, 200, lit=True, maxw=980, col=("#ffe04a", "#ffc02a"))
    chip(c, 540, 1710, "12% sirf MAANA hai, guarantee nahi", spring(t, A(4) + .3, 2, .6), "#2a1c50", "#ffe9a8", 48)
def truth(c, t):
    """it is no magic: what each friend put in, and what was added; from zero, one scale"""
    t0, j, d, a, n, b = CUT(5), A(5, "जादू"), A(5, "दूसरे"), A(5, "चौबीस"), A(5, "क़रीब"), A(5, "सत्तर"); g = inout(t, d - .20, .42)
    if g < 1: c.save(); c.translate(0, -H * g); back(c, "alarm", t); burst(c, t, "#ffb08a", 540, 1150, a=.14); item(c, "tophat", 540, 1190, 900, t, t0 - .05, sway=1.2); cross(c, 540, 1190, 220, spring(t, A(5, "नहीं") - .03, 2.1, .45)); big(c, "alarm", t, [("PAR RUKO!", A(5))], 540, 290, 220, t1=j - .05, lit=True, maxw=980); big(c, "alarm", t, [("JAADU", j)], 540, 260, 240, lit=True); big(c, "alarm", t, [("nahi hai!", A(5, "नहीं"))], 540, 450, 160); c.restore()
    if g > 0:
        w = "cream"; c.save(); c.translate(0, H * (1 - g)); back(c, w, t); B, q = 1640, 4.35 / L; INK = "#42201a"
        for x, own, v, c1, c2, nm, ta in ((290, OWN1, V1[-1], ORANGE, LO, "PEHLA", a), (790, OWN2, V2[-1], TEAL, LT, "DOOSRA", b)):
            u = out(t, d + .05, .6); h1, h2 = own * q * u, (v - own) * q * u; rrect(c, x - 185, B - h1 - h2, 370, h2 - 6, 22, c2, 1, .22); rrect(c, x - 185, B - h1, 370, h1, 16, c1, 1, .22); k = pushk(t, ta, .16); txt(c, "munafa", x, B - h1 - h2 / 2 - 34, 56, INK, u, f=5); txt(c, f"₹{(v - own) / L:.0f} lakh", x, B - h1 - h2 / 2 + 34, 68, INK, u)
            if t > ta - .05: txt(c, f"₹{own / L:.0f} lakh", x, B - h1 / 2 + (0 if own < 3e6 else 26), 76, "#ffffff", 1, k); (txt(c, "apna paisa", x, B - h1 / 2 - 44, 56, "#ffffff", 1, f=5) if own > 3e6 else None)
            elif own > 3e6: txt(c, "apna paisa", x, B - h1 / 2 - 44, 56, "#ffffff", u, f=5); txt(c, "?", x, B - h1 / 2 + 34, 100, "#ffffff", u)
            else: txt(c, "apna: ?", x, B - h1 / 2, 62, "#ffffff", u)
            txt(c, nm, x, B + 60, 84, c1 if x > 500 else "#b83c18", u)
        c.restore()
    if t > d - .1: w = "cream"; big(c, w, t, [("APNA PAISA bhi", d)], 540, 180, 130); big(c, w, t, [("ZYADA daala", A(5, "ज़्यादा"))], 540, 340, 150, t1=a - .06, lit=True); big(c, w, t, [("₹24 lakh", a)], 270, 370, 118, maxw=460, col=("#d84a20", "#a83410")); strike(c, 270, 338, 440, t, A(5, "नहीं", 2) - .02, 14); big(c, w, t, [("₹69 lakh!", b)], 775, 370, 124, maxw=470, lit=True, col=("#129a84", "#0a6a5a"))
def last(c, t):
    """the monthly SIP at one scale, then the camera pulls back and shows the salary behind it"""
    t0, k, p, s, z = CUT(6), A(6, "इकसठ"), A(6, "पर"), A(6, "सैलरी"), A(6, "उतनी"); w = "mint"; back(c, w, t); v = inout(t, p + .02, .75); B, S2 = 1640, SALARY * 1.1 ** 19; q = math.exp(mix(math.log(800 / PAY2[-1]), math.log(860 / S2), v)); u = out(t, t0 + .05, .5); INK = "#0a3428"; yr = 19 * clamp((t - t0 - .30) / max(.5, k + .10 - t0 - .30)); now = 10000 * 1.1 ** yr      # the second column climbs year by year
    for x, sp, sal, nm in ((290, PAY2[0], SALARY, "saal 1"), (790, now, S2, f"saal {1 + int(yr + .02)}")):
        h, hs = sp * q * u, sal * q * clamp(v * 1.6 - .3); (rrect(c, x - 180, B - hs, 360, hs, 20, "#f4fff8", 1, .2) if hs > h else None); rrect(c, x - 180, B - h, 360, h, 16 if v < .5 else 8, "#1fb09a", 1, .18, "#148a78"); txt(c, nm, x, B + 54, 76, INK, u); a_ = 1 - clamp(v * 3); txt(c, "SIP", x, B - h - 138, 56, INK, a_ * u, f=5); txt(c, inr_(sp), x, B - h - 58, 82, INK, a_ * u, pushk(t, k + .1, .22) if x > 500 else 1)
        if v > .7: f = clamp((v - .7) * 4); txt(c, "salary", x, B - hs - 136, 56, INK, f, f=5); txt(c, inr_(sal), x, B - hs - 58, 78, INK, f); (txt(c, f"SIP {inr_(sp)}", x, B - h / 2, 58, "#ffffff", f) if x > 500 else None)
    c.drawLine(60, B, 1020, B, P(Color4f=C(INK, .6), StrokeWidth=6)); big(c, w, t, [("Aakhri saal ki SIP", A(6))], 540, 180, 112, t1=p - .06, maxw=980); big(c, w, t, [("₹61,000", k)], 540, 370, 230, t1=p - .06, lit=True); big(c, w, t, [("mahina!", A(6, "महीना"))], 540, 540, 120, t1=p - .06); big(c, w, t, [("par SALARY bhi", s)], 540, 190, 140); big(c, w, t, [("utni hi BADHI", z)], 540, 370, 160, lit=True, maxw=980); chip(c, 540, 1800, "maana: pehli salary ₹50,000, har saal +10%", spring(t, p + .5, 2, .6), "#0c4a34", "#e6fff2", 42); plate(c, 290, 1180, "SIP, dono baar", "salary ka 20%", spring(t, z, 2, .5), "#0c5a4a", "#e6fff6", 64)
def inr_(n): s = f"{int(round(n / 1000) * 1000)}"; h, q = s[:-3], s[-3:]; return "₹" + (h[:-2] + "," + h[-2:] if len(h) > 2 else h) + "," + q
def ask(c, t):
    t0, k, p, d = CUT(7), A(7, "आप"), A(7, "पहला"), A(7, "दूसरा"); w = "party"; g = out(t, d - .20, .40); back(c, w, t, 540, 900)
    if g > 0: c.save(); c.clipRect(skia.Rect.MakeXYWH(0, H - 830 * g, W, 830)); back(c, "teal", t, 540, 1500); c.restore(); c.drawLine(0, H - 830 * g, W, H - 830 * g, P(Color4f=C(BUTTER, .8), StrokeWidth=8))
    s1 = spring(t, t0 - .02, 1.9, .55); tree(c, "a", mix(300, 270, g), mix(1560, 1040, g), mix(900, 640, g) * max(.02, s1), 1, t, .8)
    if g < 1: c.save(); c.translate(500 * g, 0); tree(c, "b", 745, 1560, 870 * max(.02, spring(t, t0 + .08, 1.9, .55)), 1, t, .8); c.restore()
    if g > 0: tree(c, "b", 780, 1860 + 300 * (1 - g), 810, 1, t, .8); big(c, "teal", t, [("DOOSRA", d)], 300, 1420, 130, maxw=520, lit=True); big(c, "teal", t, [("har saal +10%", d + .15)], 300, 1550, 74, maxw=520)
    if t > p - .05: big(c, w, t, [("PEHLA", p)], mix(300, 740, g), mix(1740, 800, g), 130, maxw=520, lit=True); big(c, w, t, [("wahi ₹10,000", p + .15)], mix(300, 740, g), mix(1850, 920, g), 74, maxw=520)
    e = Z(7) + .12; big(c, w, t, [("SACH batao!", A(7, "सच"))], 540, 260, 190, t1=k - .06, lit=True); big(c, w, t, [("Aap KAUN se", k)], 540, 190, 140, t1=e); big(c, w, t, [("DOST ho?", A(7, "दोस्त"))], 540, 370, 170, t1=e, lit=True); big(c, w, t, [("COMMENT karo!", e + .04)], 540, 280, 150, lit=True, maxw=980)
    if g > .5: q = spring(t, d - .02, 2.2, .5); c.drawCircle(540, H - 830, 74 * q, P(AntiAlias=True, Color4f=C(BUTTER))); txt(c, "YA", 540, H - 830, 78, PLUM, 1, q)
SC = [(0, "cut", hook), (CUT(2), "zoom", same), (CUT(3), "left", steps), (CUT(4), "zoom", grow), (CUT(5), "cut", truth), (CUT(6), "grow", last), (CUT(7), "up", ask)]
SC = pushed(SC, (hook,))
if __name__ == "__main__": run(SC)
