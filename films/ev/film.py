"""Punch EV 3 lakh mehengi... phir bhi sasti!  A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib, json
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
from tall import *
TEAL, ORANGE = "#19c2ae", "#f0762e"
PLATE = (lambda f: skia.Image.open(str(f)) if f.exists() else None)(HERE / "cinema/00000.png"); CABLE = (lambda f: json.load(open(f)) if f.exists() else [])(HERE / "cinema/cable.json")
# lakh, five years: price on the road, fuel or charging, servicing
CITY = dict(Delhi=((11.0, 5.0, .4), (13.8, .9, .3)), Bengaluru=((11.8, 5.5, .4), (15.0, .9, .3)))
def topdark(c, h=1000, a=.90): c.drawRect(skia.Rect.MakeXYWH(-60, -60, W + 120, h + 60), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [skia.Color4f(.02, .03, .06, a).toColor(), skia.Color4f(.02, .03, .06, a * .82).toColor(), 0], [0, .60, 1])))
def pulse(c, t):
    """light that runs along the cable into the car"""
    if len(CABLE) < 3: return
    p = skia.Path(); q = [CABLE[0], *CABLE, CABLE[-1]]; p.moveTo(*CABLE[0])
    for i in range(1, len(q) - 2): a, b, d, e = q[i - 1:i + 3]; p.cubicTo(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, *d)
    m = skia.PathMeasure(p, False); L_ = m.getLength() * .64
    for i in range(7):
        u = ((t * .55 + i / 7) % 1); s = skia.Path(); m.getSegment(max(0, u * L_ - 60), u * L_, s, True); f = min(1, u * 8, (1 - u) * 8)
        for w_, a, col in ((26, .28, "#3affa0"), (9, .95, "#d6ffe9")): c.drawPath(s, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=w_, StrokeCap=P.kRound_Cap, Color4f=C(col, a * f), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8) if w_ > 20 else None))
def hook(c, t):
    """everything can be read in the very first picture"""
    w = "party"; k_ = 1.02 + .010 * t; c.save(); c.translate(540, 1250); c.scale(k_, k_); c.translate(-540, -1250); (c.drawImageRect(PLATE, skia.Rect.MakeWH(W, H), SAMP) if PLATE else back(c, "slate", t)); pulse(c, t); c.restore(); topdark(c); h, e = A(1, "तीन"), A(1, "सस्ती"); k1 = 1 + .08 * math.exp(-max(0, t - h) * 6) * (t > h); k2 = 1 + .10 * math.exp(-max(0, t - e) * 6) * (t > e)
    big(c, w, t, [("PUNCH EV", -2)], 540, 150, 148, col=("#8affd6", "#2ae0b0")); c.save(); c.translate(540, 300); c.scale(k1, k1); c.translate(-540, -300); big(c, w, t, [("₹3 LAKH mehengi...", -2)], 540, 300, 122, maxw=980); c.restore(); c.save(); c.translate(540, 540); c.scale(k2, k2); c.translate(-540, -540); big(c, w, t, [("phir bhi", -2)], 540, 432, 100); big(c, w, t, [("SASTI?!", -2)], 540, 640, 250, lit=True, col=("#ffe04a", "#ffc02a")); c.restore()
def price(c, t):
    """two cities, one above the other"""
    t0, d, b = CUT(2), A(2, "दिल्ली"), A(2, "बेंगलुरु"); g = out(t, b - .16, .42); back(c, "blue", t, 540, 700)
    if g > 0: c.save(); c.clipRect(skia.Rect.MakeXYWH(0, H - 860 * g, W, 860)); back(c, "teal", t, 540, 1500); c.restore(); c.drawLine(0, H - 860 * g, W, H - 860 * g, P(Color4f=C(BUTTER, .8), StrokeWidth=8))
    big(c, "party", t, [("TOP MODEL", A(2))], 540, 130, 116, lit=True); sml(c, "party", t, [("on-road daam", A(2, "ऑन"))], 540, 232, 68)
    for y0, name, q, w1, w2, ink in ((300, "DELHI", d, A(2, "ग्यारह"), A(2, "तेरह"), "#dce9f8"), (1080, "BENGALURU", b, A(2, "ग्यारह", 2), A(2, "पंद्रह"), "#dcf6f0")):
        if name == "DELHI": y0 += 300 * (1 - g)
        elif t < b - .1: continue
        big(c, "party", t, [(name, q)], 540, y0 + 78, 104); p_, e_ = CITY["Delhi" if name == "DELHI" else "Bengaluru"]
        for x, o, ww, v, lab, col in ((275, "petrol", w1, p_[0], "petrol", ORANGE), (805, "ev", w2, e_[0], "EV", TEAL)):
            cs = (t0 - .02 + (.10 if o == "ev" else 0)) if name == "DELHI" else b + (.05 if o == "petrol" else .15); item(c, o, x, y0 + 300, 500, t, cs, sway=1.2); s = spring(t, ww - .04, 2, .5); plate(c, x, y0 + 545, lab, f"₹{v:.1f} lakh".replace(".0 ", " "), s, "#fffaf0", "#a83a08" if o == "petrol" else "#066a58", 82, -2 if o == "petrol" else 2)
def road(c, t, v=1.):
    c.drawRect(skia.Rect.MakeWH(W, H), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 1420)], [C("#1a3a78").toColor(), C("#4a78c0").toColor(), C("#ffc98a").toColor()], [0, .55, 1]))); R = random.Random(8); c.drawCircle(760, 1120, 150, P(AntiAlias=True, Color4f=C("#ffe9b0")))
    for k, col, sp, h0, h1, wd in ((0, "#6a86b8", 60, 150, 380, 120), (1, "#3f5a90", 150, 90, 260, 150)):
        n = 26; T_ = n * wd; off = (t * sp * v) % T_
        for i in range(n): x = (i * wd + off) % T_ - 300; h = R.uniform(h0, h1); rrect(c, x, 1390 - h, wd - 8, h + 20, 8, col, 1, 0); [c.drawRect(skia.Rect.MakeXYWH(x + 18 + a * 34, 1390 - h + 22 + b * 44, 16, 22), P(Color4f=C("#ffe6a0", .55 if (i * 7 + a * 3 + b) % 3 else .12))) for a in range(int((wd - 30) / 34)) for b in range(int(h / 46))]
    c.drawRect(skia.Rect.MakeXYWH(0, 1390, W, H - 1390), P(Color4f=C("#2c313c"))); c.drawRect(skia.Rect.MakeXYWH(0, 1390, W, 16), P(Color4f=C("#d8d2c4"))); [rrect(c, (i * 330 + t * 1500 * v) % 1650 - 280, 1712, 190, 20, 8, "#fff2c0", .9, 0) for i in range(5)]
def drive(c, t):
    t0, a, b = CUT(3), A(3, "पाँच"), A(3, "पचहत्तर"); w = "party"; road(c, t); v = 75000 * inout(t, b - .25, max(.9, Z(3) - b + .1)); y = 1430 + 3 * math.sin(t * 23); n = int(t * 34) % 8; px = 690 + 40 * math.sin(t * .9); ground(c, px, 1432, 620, .45); obj(c, f"petrolside/{(n + 3) % 8:03d}", px, 1320 + 2 * math.sin(t * 27), 680, sh=.0); ex = 470 + 30 * math.sin(t * 1.3 + 1); ground(c, ex, 1655, 860, .5); obj(c, f"evside/{n:03d}", ex, y + 70, 940, sh=.0); big(c, w, t, [("Ab CHALAO,", A(3))], 540, 190, 130); big(c, w, t, [("5 SAAL", a)], 540, 370, 210, lit=True); u = spring(t, b - .28, 1.9, .55)
    if u > .02:
        c.save(); c.translate(540, 660); c.scale(u, u); rrect(c, -440, -130, 880, 260, 50, "#10141c", 1, .4, "#05070b"); s = f"{int(v):05d}"
        for i, q in enumerate(s): rrect(c, -400 + i * 124, -95, 112, 190, 18, "#262c38", 1, 0); txt(c, q, -344 + i * 124, 0, 150, "#ffffff")
        txt(c, "km", 320, 24, 110, "#ffd98a"); c.restore()
def fuel(c, t):
    t0, h, k, e = CUT(4), A(4, "पाँच"), A(4, "और"), A(4, "नब्बे"); g = inout(t, k - .14, .42); w = "alarm"; back(c, w, t)
    if g < 1:
        c.save(); c.translate(-W * g, 0); item(c, "pump", 540, 1210, 1080, t, t0 - .05, sway=.3); big(c, w, t, [("PETROL ka", A(4))], 540, 190, 130); big(c, w, t, [("₹5 LAKH+", h)], 540, 380, 230, lit=True, maxw=980)
        for i, (n, v) in enumerate((("Delhi", "₹5.0 lakh"), ("Bengaluru", "₹5.5 lakh"))): plate(c, 280 + i * 520, 1590, n, v, spring(t, h + .35 + i * .16, 2, .5), "#fffaf0", "#a8101e", 78, -2 + 4 * i)
        c.restore()
    if g > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(W * (1 - g), 0, W, H)); back(c, "mint", t); c.restore(); c.save(); c.translate(W * (1 - g), 0); item(c, "charger", 540, 1210, 1080, t, k - .10, sway=.2); c.restore(); big(c, "mint", t, [("GHAR par charge", A(4, "घर"))], 540, 190, 120); (txt(c, f"₹{int(round(90000 * out(t, e - .05, .6) / 1000)):d},000", 540, 370, 220, "#0a6a4a") if t > e - .05 else None); big(c, "mint", t, [("BAS!", A(4, "हज़ार"))], 540, 590, 130, lit=True)
def total(c, t):
    """bars start at zero and are drawn to scale"""
    t0, d, b = CUT(5), A(5, "दिल्ली"), A(5, "बेंगलुरु"); w = "night"; city = "Bengaluru" if t >= b - .12 else "Delhi"; q0 = t0 if city == "Delhi" else b - .12; back(c, w, t); B, q = 1660, 52.; p_, e_ = CITY[city]; mk = (d if city == "Delhi" else b); wd = A(5, "एक") if city == "Delhi" else A(5, "डेढ़"); sw = clamp((t - (b - .30)) / .18) if city == "Delhi" else 1 - clamp((t - (b - .12)) / .22); fade = 1 - (sw if city == "Delhi" else sw)
    cols = (("#ffd98a", "#e8a83a", "#5a3204"), ("#ff9a7a", "#d8402c", "#4a0a06"), ("#b8c4e8", "#7a88b8", "#1c2448"))
    for x, v, nm, col in ((232, p_, "PETROL", ORANGE), (600, e_, "EV", TEAL)):
        y = B
        for i, z in enumerate(v): u = out(t, (q0 + .05 + i * .22) if city == "Delhi" else q0 + i * .08, .35); h = z * q * u; y -= h; rrect(c, x - 165, y, 330, max(0, h - 5), 16, cols[i][0], fade, .18, cols[i][1])
        a_ = fade * clamp((t - (q0 + .55 if city == "Delhi" else q0 + .25)) * 4); y0 = B - v[0] * q; txt(c, "gaadi", x, B - v[0] * q / 2 - 30, 54, cols[0][2], a_, f=5); txt(c, f"₹{v[0]:.1f} lakh", x, B - v[0] * q / 2 + 40, 64, cols[0][2], a_)
        if nm == "PETROL": txt(c, f"petrol {v[1]:.1f}", x, y0 - v[1] * q / 2 - 26, 56, cols[1][2], a_); txt(c, f"+ service {v[2]:.1f}", x, y0 - v[1] * q / 2 + 36, 46, cols[1][2], a_, f=5)
        else: c.drawLine(x + 168, y0 - v[1] * q / 2, x + 196, y0 - v[1] * q / 2, P(AntiAlias=True, Color4f=C("#ff9a7a", a_), StrokeWidth=5)); left(c, f"charging {v[1]:.1f}", x + 204, y0 - v[1] * q / 2 + 6, 37, "#ffb09a", a_, f=8); left(c, f"+ service {v[2]:.1f}", x + 204, y0 - v[1] * q / 2 + 50, 34, "#e6defc", a_)
        txt(c, nm, x, B + 62, 76, col, fade); s = spring(t, q0 + .75 if city == "Delhi" else q0 + .30, 2, .5); txt(c, f"₹{sum(v):.1f} lakh", x, B - sum(p_) * q - 58, 70, "#ffffff", fade, max(.02, s))
    P5, E5 = sum(p_), sum(e_); s = spring(t, wd - .08, 1.9, .5)
    if s > .02: yy = B - P5 * q; c.drawRoundRect(skia.Rect.MakeXYWH(600 - 165, yy, 330, (P5 - E5) * q - 6), 14, 14, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=7, Color4f=C("#7dffb0", min(1, s) * fade), PathEffect=skia.DashPathEffect.Make([22, 14], t * 50))); txt(c, f"₹{P5 - E5:.1f} lakh kam", 600, yy + (P5 - E5) * q / 2 - 2, 46, "#7dffb0", min(1, s) * fade)
    big(c, w, t, [("Servicing bhi JODO", A(5))], 540, 180, 116, t1=d - .06, maxw=980); big(c, w, t, [("5 saal ka TOTAL", A(5, "जोड़ो") + .1)], 540, 340, 100, t1=d - .06)
    for nm, a_, wd_, s_, t1 in (("DELHI", d, A(5, "एक"), "₹1.4 LAKH", b - .10), ("BENGALURU", b, A(5, "डेढ़"), "₹1.5 LAKH", 1e9)): big(c, w, t, [(nm, a_)], 540, 135, 104, t1=t1); big(c, w, t, [(s_, wd_)], 540, 300, 200, t1=t1, lit=True, col=("#a8ffd0", "#3ae08a")); big(c, w, t, [("EV ne BACHAYE", wd_ + .25)], 540, 445, 86, t1=t1)
    chip(c, 540, 556, "resale, aage ka insurance, loan: alag", spring(t, d + .4, 2, .6), "#2a1c50", "#e6defc", 42)
def stop(c, t): w = "alarm"; t0, h = CUT(6), A(6, "सबके"); back(c, w, t); burst(c, t, "#ffb08a", 540, 1150, a=.16); c.save(); shake(c, t, A(6, "रुको") + .06, 22); item(c, "ev", 540, 1200, 980, t, t0 - .05, sway=.4); cross(c, 540, 1190, 230, spring(t, A(6, "नहीं") - .03, 2.1, .45)); big(c, w, t, [("PAR RUKO!", A(6))], 540, 300, 230, t1=A(6, "ई") - .05, lit=True, maxw=980); big(c, w, t, [("EV SABKE liye", A(6, "ई"))], 540, 230, 150); big(c, w, t, [("NAHI hai", A(6, "नहीं"))], 540, 430, 230, lit=True); c.restore()
def rule(c, t):
    """a road of 2,000 km a month, drawn to scale; the middle is open"""
    t0, h, k, z = CUT(7), A(7, "बारह"), A(7, "सात"), A(7, "ई"); w = "lemon"; back(c, w, t); Y0, Y1 = 1650, 620; y = lambda km: Y0 - (Y0 - Y1) * km / 2000; X = 250; u = out(t, t0 + .1, .6); a1, a2 = out(t, h - .15, .5), out(t, k - .15, .5)
    rrect(c, X - 62, y(2000) + (Y0 - Y1) * (1 - u), 124, (Y0 - Y1) * u, 62, "#e2c25a", 1, .3, "#c8a030"); rrect(c, X - 62, y(2000), 124, (y(1200) - y(2000)) * a1, 62, TEAL, 1, 0, "#0a8a78"); rrect(c, X - 62, y(700) + (y(0) - y(700)) * (1 - a2), 124, (y(0) - y(700)) * a2, 62, ORANGE, 1, 0, "#c84a10")
    for km, q in ((1200, h), (700, k)):
        s = out(t, q - .05, .3)
        if s > 0: c.drawLine(X - 62, y(km), X + 62 + 110 * s, y(km), P(AntiAlias=True, Color4f=C(PLUM), StrokeWidth=9, StrokeCap=P.kRound_Cap)); left(c, f"{km:,} km", X + 200, y(km) + 24, 84, PLUM, s, f=8)
    txt(c, "mahine mein", X, Y0 + 70, 54, PLUM, u, f=5); (txt(c, "beech mein: hisaab lagao", X + 440, (y(700) + y(1200)) / 2, 48, "#6a4a20", clamp((t - k - .6) * 3), f=5))
    if t > z - .3: item(c, "ev", 730, y(1700), 560, t, z - .28, sway=.5)
    if t > A(7, "पेट्रोल") - .3: item(c, "petrol", 730, y(300), 560, t, A(7, "पेट्रोल") - .28, sway=.5)
    if t < h - .1: item(c, "charger", 700, 1120, 760, t, t0 - .02, sway=.2); tick(c, 940, 1390, 90, spring(t, A(7, "है") + .02, 2.1, .45))
    big(c, w, t, [("GHAR par charging", A(7))], 540, 190, 118, t1=h - .06, maxw=980); big(c, w, t, [("1,200+ km", h)], 540, 190, 170, t1=z - .06); big(c, w, t, [("EV LO!", z)], 540, 270, 260, t1=k - .06, lit=True, col=("#0aa08c", "#066a58")); big(c, w, t, [("700 se KAM?", k)], 540, 190, 160, t1=A(7, "पेट्रोल") - .06); big(c, w, t, [("PETROL", A(7, "पेट्रोल"))], 540, 200, 210, lit=True, col=("#f0661e", "#b8380a")); big(c, w, t, [("hi BEST!", A(7, "बेस्ट"))], 540, 400, 170)
def ask(c, t):
    w = "blue"; t0, h = CUT(8), A(8, "कमेंट"); back(c, w, t); burst(c, t, "#9ad0ff", 540, 1200, a=.13); item(c, "petrol", 330, 1010, 640, t, t0 - .05, sway=.6); item(c, "ev", 740, 1330, 700, t, t0 + .06, sway=.6); s = spring(t, A(8, "शहर") - .05, 1.8, .5)
    if s > .02: c.save(); c.translate(840, 770 + 10 * math.sin(t * 4)); c.scale(s, s); p = skia.Path(); p.moveTo(0, 130); p.cubicTo(-30, 60, -95, 20, -95, -45); p.arcTo(skia.Rect.MakeXYWH(-95, -140, 190, 190), 180, 180, False); p.cubicTo(95, 20, 30, 60, 0, 130); p.close(); c.drawPath(p, P(AntiAlias=True, Color4f=C("#ff4a3a"))); c.drawCircle(0, -45, 38, P(AntiAlias=True, Color4f=C(BUTTER))); c.restore()
    big(c, w, t, [("Aapka SHEHAR", A(8))], 540, 220, 160, t1=h - .06, lit=True); big(c, w, t, [("kaun sa hai?", A(8, "कौन"))], 540, 410, 150, t1=h - .06); big(c, w, t, [("COMMENT", h)], 540, 230, 210, lit=True); big(c, w, t, [("mein batao!", A(8, "बताओ"))], 540, 430, 150)
SC = [(0, "cut", hook), (CUT(2), "zoom", price), (CUT(3), "left", drive), (CUT(4), "zoom", fuel), (CUT(5), "up", total), (CUT(6), "cut", stop), (CUT(7), "grow", rule), (CUT(8), "left", ask)]
SC = pushed(SC, (hook, price))
if __name__ == "__main__": run(SC)
