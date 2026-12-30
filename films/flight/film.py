"""Flight cancel? Sandwich nahi, 10,000 maango!  A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
from tall import *
PLATE = (lambda f: skia.Image.open(str(f)) if f.exists() else None)(HERE / "cinema/plate.png")
YEL, AMB = "#ffd23a", "#ffb02a"
def topdark(c, h=1000, a=.84): c.drawRect(skia.Rect.MakeXYWH(-60, -60, W + 120, h + 60), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [skia.Color4f(.02, .03, .08, a).toColor(), skia.Color4f(.02, .03, .08, a * .78).toColor(), 0], [0, .62, 1])))
def pushk(t, a, v=.10): return 1 + v * math.exp(-max(0, t - a) * 6) * (t > a)
# ---- an airport board whose letters flip ----
ABC = " ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:-?+"
def flap(c, x, y, w, h, a, b, u, col):
    """one letter: a turns into b as u goes from 0 to 1"""
    rrect(c, x, y, w, h, w * .14, "#1b1f27", 1, 0, "#12151b"); r = skia.Rect.MakeXYWH(x, y, w, h); mid = y + h / 2
    def half(ch, top, k=1.):
        if ch == " " and k == 1: return
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y if top else mid, w, h / 2)); c.translate(0, mid); c.scale(1, k); c.translate(0, -mid); rrect(c, x, y, w, h, w * .14, "#262b35" if top else "#1b1f27", 1, 0); txt(c, ch, x + w / 2, mid - h * .01, h * .80, col); c.restore()
    if u <= 0: half(a, True); half(a, False)
    elif u >= 1: half(b, True); half(b, False)
    else: half(b, True); half(a, False); (half(a, True, 1 - 2 * u) if u < .5 else half(b, False, 2 * u - 1))
    c.drawRect(skia.Rect.MakeXYWH(x, mid - 2, w, 4), P(Color4f=C("#07090c")))
def board(c, x, y, w, n, a, b, t, t0, col, gap=6, d=.055, sh=.4):
    """a row of n letters centred at x; from t0 each letter runs through a few others before it lands on b"""
    q = (w - gap * (n - 1)) / n; h = q * 1.55; a, b = a.center(n), b.center(n); rrect(c, x - w / 2 - 18, y - h / 2 - 18, w + 36, h + 36, 22, "#0b0d11", 1, sh)
    for i in range(n):
        m = 0 if a[i] == b[i] else 3 + (i * 5) % 4; f = (t - t0 - i * .022) / d; s = [a[i]] + [ABC[(ABC.index(b[i]) + 7 * (m - k)) % len(ABC)] for k in range(1, m)] + [b[i]] if m else [b[i]]; k = int(max(0, f)); X = x - w / 2 + i * (q + gap)
        if f <= 0 or not m: flap(c, X, y - h / 2, q, h, s[0], s[0], 0, col)
        elif k >= m: flap(c, X, y - h / 2, q, h, s[-1], s[-1], 1, col)
        else: flap(c, X, y - h / 2, q, h, s[k], s[k + 1], f - k, col)
def fogband(c, t, a, y0=700, y1=1700, n=9, seed=3):
    """soft banks of fog that drift"""
    R = random.Random(seed)
    for i in range(n):
        r = R.uniform(260, 460); y = R.uniform(y0, y1); v = R.uniform(18, 60) * R.choice((-1, 1)); x = (R.uniform(0, 1500) + t * v) % 1700 - 300; c.save(); c.translate(x, y); c.scale(1.9, .62); c.drawCircle(0, 0, r, P(Shader=skia.GradientShader.MakeRadial((0, 0), r, [C("#eef3f8", .62 * a).toColor(), C("#e6edf4", .30 * a).toColor(), C("#e6edf4", 0).toColor()], [0, .5, 1]))); c.restore()
def dialclock(c, x, y, z, hours, u, col="#d3202f"):
    """the gold clock with hands that show how many hours have passed; the passed part is painted"""
    if u <= .02: return
    ground(c, x, y + z * .50, z * .7 * min(1, u), .28); c.save(); c.translate(x, y); c.scale(u, u); obj(c, "clock", 0, 0, z, sh=.4); r = z * .36; c.drawArc(skia.Rect.MakeXYWH(-r, -r, 2 * r, 2 * r), -90, 30 * hours, True, P(AntiAlias=True, Color4f=C(col, .26))); I = "#1c1420"
    for a, l, w in ((hours / 12 * 360, .23, .040), (hours * 360 % 360, .33, .026)): c.save(); c.rotate(a); c.drawLine(0, z * .05, 0, -z * l, P(AntiAlias=True, Color4f=C(I), StrokeWidth=z * w, StrokeCap=P.kRound_Cap)); c.restore()
    c.drawCircle(0, 0, z * .034, P(AntiAlias=True, Color4f=C(col))); c.restore()
def hook(c, t):
    """everything can be read in the very first picture; then the money lands on the sandwich"""
    w = "party"; s, r, d = A(1, "सैंडविच"), A(1, "रुको"), A(1, "दस"); sh = 26 * math.exp(-max(0, t - d) * 8) * (t > d); k_ = 1.03 + .010 * t; c.save(); c.translate(540 + sh * math.sin(t * 85), 1500 + sh * math.cos(t * 71)); c.scale(k_, k_); c.translate(-540, -1500); (c.drawImageRect(PLATE, skia.Rect.MakeWH(W, H), SAMP) if PLATE else back(c, "slate", t)); fogband(c, t, .34, 760, 1080, 6); c.restore(); topdark(c)
    board(c, 540, 800, 860, 9, "DELAYED", "CANCELLED", t, .34, "#ffcf3a" if t < .55 else "#ff5a44"); q = into(t, d - .22, .22); sq = clamp((t - d) / .07); X, Y = 540, 1318; z = 720
    c.save(); c.translate(X, Y + z * .22); c.scale(1 + .22 * sq, 1 - .62 * sq); c.translate(-X, -Y - z * .22); ground(c, X, Y + z * .23, z * .8, .45); obj(c, "sandwich", X, Y, z * pushk(t, s, .06), rot=.4 * math.sin(t * 2.1), sh=.3); c.restore()
    tag(c, 800, 1165, "₹200", t, -2, rot=9, size=78) if t < d - .10 else None
    if t > d - .22: y = mix(300, Y - 10, q); k = 1 + .05 * math.exp(-max(0, t - d) * 9) * math.sin((t - d) * 40) * (t > d); [obj(c, "bundle", X + dx, y + dy, 700 * k, rot=rt, sh=.45) for dx, dy, rt in ((-24, 58, -5), (22, -8, 4), (-6, -76, -2))]
    if 0 < t - d < .8: R = random.Random(2); [c.drawCircle(X + math.cos(a) * (260 + 700 * (1 - math.exp(-(t - d) * 4)) * v), 1500 + math.sin(a) * 34, 40 + 90 * (t - d), P(AntiAlias=True, Color4f=C("#f2e6d2", .34 * (1 - (t - d) / .8)), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26))) for a, v in ((R.uniform(0, 6.28), R.uniform(.5, 1)) for _ in range(16))]
    big(c, w, t, [("Flight CANCEL?", -2)], 540, 170, 128); strike(c, 545, 285, 780, t, r - .05, 16); big(c, w, t, [("₹200 ka SANDWICH?", -2)], 540, 310, 104); k1 = pushk(t, d, .14); c.save(); c.translate(540, 520); c.scale(k1, k1); c.translate(-540, -520); big(c, w, t, [("₹10,000 MAANGO!", -2)], 540, 530, 176, lit=True, col=("#ffe04a", "#ffc02a"), maxw=1000); c.restore()
    strike(c, 540, 290, 900, t, r - .02, 15)
def two(c, t):
    t0, d, k, f = CUT(2), A(2, "दो"), A(2, "खाना"), A(2, "फ़्री"); w = "lemon"; back(c, w, t); g = inout(t, k - .16, .40); h = 2 * inout(t, d - .25, .8)
    if g < 1: c.save(); c.translate(-W * g, 0); dialclock(c, 540, 1080, 860, h, spring(t, t0 - .04, 1.9, .55)); c.restore()
    if g > 0:
        c.save(); c.translate(W * (1 - g), 0); item(c, "thali", 540, 960, 900, t, k - .20, sway=1.0); u = lambda i: spring(t, f + .10 + i * .12, 2., .6)
        for i, (a, b) in enumerate((("2.5 ghante tak ki flight", "2 ghante late"), ("2.5 se 5 ghante ki", "3 ghante late"), ("5 ghante se lambi", "4 ghante late"))):
            if u(i) > .02: y = 1440 + i * 118; c.save(); c.translate(540, y); c.scale(u(i), u(i)); rrect(c, -470, -51, 940, 102, 28, "#fffaf0", 1, .22); left(c, a, -440, 17, 50, PLUM); right(c, b, 440, 18, 54, "#c22a5a"); c.restore()
        c.restore()
    big(c, w, t, [("pehle, DERI", A(2))], 540, 190, 130, t1=d - .06); big(c, w, t, [("2 GHANTE", d)], 540, 230, 210, t1=k - .06, lit=True); big(c, w, t, [("late?", A(2, "लेट"))], 540, 420, 140, t1=k - .06); big(c, w, t, [("KHAANA", k)], 540, 230, 200); big(c, w, t, [("FREE!", f)], 540, 450, 250, lit=True, col=("#0c8a4a", "#066034"))
def six(c, t):
    t0, z, r, d, k = CUT(3), A(3, "ज़्यादा"), A(3, "पूरा"), A(3, "दूसरी"), A(3, "चुनोगे"); w = "blue"; back(c, w, t, 540, 900); g = inout(t, r - .18, .40); h = 2 + 4.6 * inout(t, t0 - .05, max(.6, z - t0 + .25)); g2 = out(t, d - .20, .38)
    if g < 1: c.save(); c.translate(0, -H * g); dialclock(c, 540, 1080, 860, h, 1.); c.restore()
    if g > 0:
        c.save(); c.translate(0, H * (1 - g)); c.save(); c.clipRect(skia.Rect.MakeXYWH(0, H - 760 * g2, W, 800)); back(c, "teal", t, 540, 1500); c.restore(); item(c, "bundle", mix(540, 275, g2), mix(1020, 850, g2), mix(860, 520, g2), t, r - .12, sway=1.2); c.restore()
        big(c, w, t, [("POORA", r)], mix(540, 790, g2), mix(1420, 800, g2), mix(150, 100, g2), maxw=500); big(c, w, t, [("REFUND", A(3, "रिफ़ंड"))], mix(540, 790, g2), mix(1620, 940, g2), mix(200, 124, g2), maxw=500 if g2 > .5 else 900, lit=True)
    if g2 > 0: c.drawLine(0, H - 760 * g2, W, H - 760 * g2, P(Color4f=C(BUTTER, .8), StrokeWidth=8)); fly = out(t, d - .15, .9); obj(c, "jet", mix(-300, 700, fly), mix(1640, 1400, fly) + 8 * math.sin(t * 2.4), 660, rot=mix(-10, 0, fly), sh=.35); big(c, "teal", t, [("DOOSRI", d)], 280, 1660, 112, maxw=500); big(c, "teal", t, [("FLIGHT", A(3, "फ़्लाइट"))], 290, 1800, 130, maxw=500, lit=True); q = spring(t, d - .02, 2.2, .5); c.drawCircle(540, H - 760, 74 * q, P(AntiAlias=True, Color4f=C(BUTTER))); txt(c, "YA", 540, H - 760, 78, PLUM, 1, q)
    big(c, w, t, [("6 GHANTE se", A(3))], 540, 200, 170, t1=r - .06); big(c, w, t, [("ZYADA late?", z)], 540, 400, 160, t1=r - .06, lit=True); big(c, w, t, [("Late 6 GHANTE+", r + .02)], 540, 170, 104, t1=k - .06); big(c, w, t, [("CHUNOGE", k)], 540, 190, 170, lit=True); big(c, w, t, [("AAP!", A(3, "आप"))], 540, 400, 200, lit=True); chip(c, 540, 565, "desh ke andar ki flight", spring(t, d + .5, 2, .6), "#10305a", "#e6f0ff", 42)
def night(c, t):
    t0, z, h, f = CUT(4), A(4, "छह"), A(4, "होटल"), A(4, "फ़्री"); w = "night"; back(c, w, t, 540, 1200); R = random.Random(3); [c.drawCircle(R.uniform(0, W), R.uniform(0, 1200), R.uniform(1.5, 4), P(AntiAlias=True, Color4f=C("#ffffff", (.35 + .35 * math.sin(t * 2 + i)) * (.9)))) for i in range(60)]; c.drawCircle(880, 640, 92, P(AntiAlias=True, Color4f=C("#ffe9b0"))); c.drawCircle(842, 618, 84, P(AntiAlias=True, Color4f=C("#22164e")))
    e = clamp((t - t0) / max(.1, h - t0)); x = mix(-300, 1500, e); obj(c, "jet", x, 880 - 90 * e, 520, rot=-5, sx=1, sh=0) if t < h + .2 else None; item(c, "hotel", 540, 1120, 1080, t, h - .16, sway=.4)
    big(c, w, t, [("RAAT ki flight", A(4, "रात"))], 540, 190, 150, t1=h - .06, lit=True); big(c, w, t, [("6 GHANTE+ late?", z)], 540, 380, 130, t1=h - .06, maxw=980); big(c, w, t, [("HOTEL bhi", h)], 540, 210, 180); big(c, w, t, [("FREE!", f)], 540, 430, 250, lit=True, col=("#ffe04a", "#ffc02a")); chip(c, 540, 1690, "raat = 8 PM se 3 AM ki flight", spring(t, A(4, "फ़्लाइट"), 2, .55), "#2a1c50", "#ffe9a8", 50); chip(c, 540, 1800, "ya koi bhi flight, 24 ghante+ late", spring(t, h + .30, 2, .55), "#2a1c50", "#e6defc", 46)
def cancel(c, t):
    """the money by the length of the flight; the columns are drawn to one scale"""
    t0, h, b, r, p, d = CUT(5), A(5, "चौबीस"), A(5, "बताया"), A(5, "रिफ़ंड"), A(5, "पाँच"), A(5, "दस"); w = "alarm"; back(c, w, t); g = inout(t, r - .18, .40)
    if g < 1: c.save(); c.translate(-W * g, 0); board(c, 540, 760, 900, 9, "ON TIME", "CANCELLED", t, A(5, "कैंसिल") - .28, "#ffcf3a" if t < A(5, "कैंसिल") else "#ff5a44"); u = spring(t, h - .05, 1.9, .5); (page(c, 540, 1280, 560, "KAL KI FLIGHT", "24h", "se kam pehle bataya", u, "#d3202f", -3)); c.restore()
    if g > 0:
        c.save(); c.translate(W * (1 - g), 0); B, q = 1480, .074
        for i, (v, a, x) in enumerate(((5000, "1 ghante tak", 200), (7500, "1 se 2 ghante", 530), (10000, "2 ghante se zyada", 860))):
            z = out(t, p - .25 + i * max(.12, (d - p) / 2), .45); hh = v * q * z; rrect(c, x - 140, B - hh, 280, hh, 22, ("#ffe2a0", "#ffd067", "#ffbe2e")[i], 1, .28, ("#f0b850", "#eaa52c", "#e89410")[i]); s = spring(t, p - .10 + i * max(.12, (d - p) / 2), 2, .5); txt(c, f"₹{v:,}", x, B - hh - 62, 92 if i < 2 else 100, "#ffffff", 1, max(.01, s)); [txt(c, l_, x, B + 50 + j * 50, 46, "#ffe9dc", clamp(z * 2), f=5) for j, l_ in enumerate((" ".join(a.split(" ")[:3]), " ".join(a.split(" ")[3:])))]
        c.drawLine(40, B, 1040, B, P(Color4f=C(BUTTER, .8), StrokeWidth=6)); txt(c, "flight kitni lambi", 540, B + 172, 50, "#ffd0b8", clamp((t - p) * 3), f=5); chip(c, 540, B + 258, "ya aapka kiraaya*, jo kam ho", spring(t, d + .35, 2, .6), "#6a0f08", "#ffe9a8", 46); txt(c, "*base fare + fuel charge", 540, B + 340, 36, "#ffb8a0", clamp((t - d - .5) * 3), f=5); c.restore()
    big(c, w, t, [("ab, CANCEL", A(5))], 540, 190, 150, t1=h - .06, lit=True); big(c, w, t, [("24 GHANTE se", h)], 540, 190, 150, t1=r - .06); big(c, w, t, [("KAM pehle bataya?", A(5, "कम"))], 540, 380, 116, t1=r - .06, lit=True, maxw=980); big(c, w, t, [("REFUND ke saath", r)], 540, 180, 120, maxw=980); big(c, w, t, [("₹5,000 se", p)], 540, 340, 150, t1=d - .04); big(c, w, t, [("₹10,000 bhi!", d)], 540, 380, 180, lit=True, maxw=980, col=("#ffe04a", "#ffc02a"))
def fog(c, t):
    """fog: what goes and what stays"""
    t0, k, p, kh, h, z, r, v = CUT(6), A(6, "कोहरा"), A(6, "पैसा"), A(6, "खाना"), A(6, "होटल"), A(6, "ज़रूरी"), A(6, "रिफ़ंड"), A(6, "वो"); w = "slate"; back(c, w, t, 540, 900); f = out(t, k - .30, .9); g = inout(t, p - .45, .45); y = mix(1130, 760, g); s = mix(980, 520, g)
    item(c, "jet", 540, y, s, t, t0 - .05, sway=.6); fogband(c, t, f * mix(1., .75, g), mix(820, 600, g), mix(1500, 960, g), 13); c.drawRect(skia.Rect.MakeWH(W, H), P(Color4f=C("#c8d4e0", .16 * f)))
    if g > 0:
        for i, (a, n, on) in enumerate((("₹5,000 se ₹10,000", p, 0), ("Khaana", z, 0), ("Hotel", z + .10, 0), ("REFUND ya doosri flight", v, 1))):
            q0 = p - .20 + i * .10; u = spring(t, q0, 1.9, .6); yy = 1060 + i * 178; hi = clamp((t - n) * 5)
            if u <= .02: continue
            c.save(); c.translate(540, yy); k_ = u * (pushk(t, v, .10) if on else 1); c.scale(k_, k_); rrect(c, -470, -76, 940, 152, 40, "#fffaf0" if not (on and hi > .5) else "#d8ffe6", 1, .32); txt(c, a, 50, 0, 72 if i < 3 else 62, PLUM, 1 if on or hi < .5 else .50); (tick(c, -385, 0, 48, spring(t, n - .02, 2.2, .45)) if on else cross(c, -385, 0, 30, spring(t, n - .02, 2.2, .45))); (c.drawCircle(-385, 0, 44, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=7, Color4f=C(PLUM, .35 * (1 - hi)))) if hi < 1 else None); c.restore()
    big(c, w, t, [("Par ek PENCH hai", A(6))], 540, 190, 126, t1=k - .20, maxw=980); big(c, w, t, [("KOHRA?", k)], 540, 250, 250, t1=p - .10, lit=True); big(c, w, t, [("ye paisa NAHI", p)], 540, 180, 130, t1=kh - .06); big(c, w, t, [("khaana, hotel bhi", kh)], 540, 170, 116, t1=r - .06); big(c, w, t, [("ZAROORI nahi", z)], 540, 340, 140, t1=r - .06); big(c, w, t, [("par REFUND?", r)], 540, 190, 150); big(c, w, t, [("AAPKA hai!", A(6, "आपका"))], 540, 400, 190, lit=True, col=("#a8ffd0", "#3ae08a")); chip(c, 540, 1790, "deri 6 ghante+ ho, ya flight cancel ho", spring(t, A(6, "आपका") + .1, 2, .6), "#0c4a34", "#e6fff2", 42)
def seva(c, t):
    t0, s, k = CUT(7), A(7, "एयर", 2) if sum(q[0].startswith("एयर") for q in script.words(7)) > 1 else A(7, "एयर"), A(7, "शिकायत"); w = "teal"; back(c, w, t); burst(c, t, "#bff0e6", 540, 1180, a=.10); item(c, "phone", 540, 1190, 1150, t, t0 - .04, sway=.8); big(c, w, t, [("Airline NA maane?", A(7))], 540, 190, 126, t1=s - .06, maxw=980); big(c, w, t, [("AIRSEWA par", s)], 540, 190, 150, lit=True, maxw=980); big(c, w, t, [("SHIKAYAT karo", k)], 540, 380, 134, maxw=980); chip(c, 540, 1800, "sarkaari app aur website", spring(t, s + .3, 2, .6), "#0c4a48", "#e6fff6", 44)
def keep(c, t):
    t0, k, b, z, l_ = CUT(8), A(8, "काम"), A(8, "और"), A(8, "सबसे"), A(8, "कितनी"); w = "party"; back(c, w, t); g = inout(t, b - .16, .40)
    if g < 1:
        c.save(); c.translate(-W * g, 0); u = spring(t, t0 - .02, 2, .45); c.save(); c.translate(540, 1080 + 14 * math.sin(t * 2.4)); c.scale(u * pushk(t, k, .10), u * pushk(t, k, .10)); p = skia.Path(); [(p.moveTo if i == 0 else p.lineTo)(*q) for i, q in enumerate(((-210, -310), (210, -310), (210, 310), (0, 130), (-210, 310)))]; p.close(); rd = skia.CornerPathEffect.Make(34); c.drawPath(p, P(AntiAlias=True, Color4f=skia.Color4f(0, 0, 0, .4), PathEffect=rd, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 30))); c.drawPath(p, P(AntiAlias=True, PathEffect=rd, Shader=skia.GradientShader.MakeLinear([(0, -310), (0, 310)], [C("#ffe04a").toColor(), C("#ff9a1a").toColor()]))); tick(c, 0, -90, 110, spring(t, k - .05, 2.1, .45)); c.restore(); c.restore()
    if g > 0: c.save(); c.translate(W * (1 - g), 0); item(c, "jet", 540, 850, 820, t, b - .16, sway=.8); n = min(99, int(max(0, t - z) * 26)); board(c, 540, 1260, 900, 9, "LATE  0 H", f"LATE {n:2d} H" if t < l_ + .35 else "LATE ?? H", t, 0 if t < l_ + .35 else l_ + .35, "#ffcf3a"); c.restore()
    big(c, w, t, [("SAVE kar lo!", A(8))], 540, 210, 180, t1=b - .06, lit=True); big(c, w, t, [("airport par KAAM aayega", A(8, "एयरपोर्ट"))], 540, 400, 92, t1=b - .06, maxw=980); e = Z(8) + .10; big(c, w, t, [("Aapki flight", A(8, "आपकी"))], 540, 180, 120, t1=e); big(c, w, t, [("SABSE ZYADA", z)], 540, 340, 150, t1=e, maxw=980); big(c, w, t, [("kitni LATE hui?", l_)], 540, 500, 130, t1=e, lit=True, maxw=980); big(c, w, t, [("COMMENT karo!", e + .04)], 540, 300, 150, lit=True, maxw=980)
SC = [(0, "cut", hook), (CUT(2), "zoom", two), (CUT(3), "cut", six), (CUT(4), "zoom", night), (CUT(5), "cut", cancel), (CUT(6), "grow", fog), (CUT(7), "left", seva), (CUT(8), "up", keep)]
SC = pushed(SC, (hook,))
if __name__ == "__main__": run(SC)
