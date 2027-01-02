"""MCB hai, phir bhi current?  The MCB guards the wires; the RCCB, with its small TEST button, guards you. A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow"))
from pics import *
T2, T3, T4, T5, T6, T7 = (CUT(i) for i in (2, 3, 4, 5, 6, 7)); Zl7 = Z(7)
ZAP0 = .14; SEEM = A(1, "एमसीबी") - .06; ZAP = A(1, "करंट") - .10; WHY = A(1, "क्यों")
NOTYOU, WIRE, SIX, DOWN = A(2, "नहीं"), A(2, "तार"), A(2, "सोलह"), A(2, "गिरता") + .02
LIFE, TENTH, BLIND = A(3, "जान"), A(3, "एम्पियर"), A(3, "इतने"); WHO, LOOK, GONE, CAME = A(4, "आर_सी_सी_बी"), A(4, "ये"), A(4, "गया"), A(4, "वापस")
LESS, BODYT, TRIP, OFF = A(5, "कम"), A(5, "किसी"), A(5, "पलक") + .30, A(5, "बिजली"); BTN, NAME, PRESS, FELL, NOT, CALL = A(6, "बटन"), A(6, "टेस्ट"), A(6, "दबाओ") + .05, A(6, "गिर"), A(6, "नहीं"), A(6, "इलेक्ट्रीशियन")
HP = shot((-.15, -30, 4.9), (-.15, 0, 4.25), 9.9); DP = shot((1.2, -14, 1.4), (-.05, 0, .0), 8.6); MP = shot((-.5, -14, .8), (.25, 0, 0), 5.9); RP = shot((-.5, -14, .9), (0, 0, 0), 5.9); CP = shot((-1.5, -14, 1.3), (-2.02, 0, .02), 3.5)
PATH = smoothline([HP(*q) for q in ((1.98, 0, 5.9), (1.80, 0, 5.0), (1.55, -.1, 4.35), (1.22, -.8, 4.36), (1.14, -.88, 4.46), (.72, -1.05, 4.66), (-.22, -1.35, 5.28), (-1.05, -1.2, 6.10), (-1.66, -1.2, 5.80), (-1.80, -1.1, 4.9), (-1.58, -1.1, 4.0), (-1.36, -1.25, 2.2), (-1.38, -1.1, .36), (-1.36, -1.2, -.02))]); HX, HY = HP(-1.66, -1.3, 5.78)
LOOP = smoothline([MP(*q) for q in ((-1.15, .1, -2.2), (-1.15, .1, -1.3), (-1.11, .1, -.3), (-1.08, .1, .42), (-.72, .05, .0), (-.32, .0, -.7), (.05, -.2, -.98), (.15, -.2, -.5), (.18, -.2, .0), (-.1, .0, .7), (-.35, -.05, 1.32), (.02, -.05, 1.08), (.38, -.05, .80), (.66, .0, .88), (.64, .0, 1.5), (.62, .0, 2.1))])
RED2, BLUE2 = (np.array([RP(x, -.1, z) for z in np.linspace(a, b, 40)]) for x, a, b in ((-.80, 2.15, -2.15), (-.10, -2.15, 2.15)))
def amps(t):
    """what the bar shows, in ampere"""
    if t < T3: return 5 + .25 * math.sin(t * 5) if t < SIX - .1 else mix(5, 17.5, inout(t, SIX - .1, max(.5, DOWN - SIX - .1))) if t < DOWN else 17.5 * (1 - out(t, DOWN, .15))
    return .1 * out(t, TENTH, .2)
def abar(c, t, t0, t1=1e9, small=False):
    """ampere in the wire, with the line where the MCB falls"""
    u = out(t, t0, .35) * clamp((t1 - t) / .16); v = amps(t); x0, w, y = 300, 700, 1392
    if u <= 0: return
    right(c, "CURRENT", 270, y + 16, 42, "#c8d2e8", u, f=5); rrect(c, x0, y - 22, w, 44, 22, "#232c48", u, 0); k = clamp(v / 20); col = "#3ae08a" if v < 9 else "#ffb02a" if v < 15 else "#ff3a2a"; col = "#ff3a2a" if small else col; rrect(c, x0, y - 22, max(9 if small else 44, w * k), 44, 4 if small else 22, col, u, 0); lx = x0 + w * .8; rect(c, lx - 3, y - 30, 6, 60, "#ffffff", u); txt(c, "MCB: 16 A", lx, y - 45, 27, "#ffffff", u, f=8)
    s = "0.1 A" if small else f"{v:.0f} A"; z = 46; (txt(c, s, x0 + 84, y, z, "#ff8a7a", u) if small and v > .05 else txt(c, s, x0 + max(60, w * k - 60), y, 36, "#0b1020", u) if not small and v > 2 else None)
def heart(c, t, x, y, s, wild=0., a=1.):
    """a beating heart; wild = it only trembles"""
    b = (t * 1.5) % 1; k = 1 + .16 * (math.exp(-((b - .12) / .06) ** 2) + .6 * math.exp(-((b - .32) / .06) ** 2)) * (1 - wild) + .05 * wild * (math.sin(t * 61) + math.sin(t * 83 + 1)); c.save(); c.translate(x + wild * 3 * math.sin(t * 71), y); c.scale(k * s, k * s); glowat(c, 0, 0, 120, "#ff2a3a", .75 * a); p = skia.Path(); p.moveTo(0, 46); p.cubicTo(-62, 2, -44, -46, -18, -40); p.cubicTo(-6, -38, 0, -28, 0, -20); p.cubicTo(0, -28, 6, -38, 18, -40); p.cubicTo(44, -46, 62, 2, 0, 46); p.close(); c.drawPath(p, P(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(-40, -40), (40, 50)], [C("#ff7a86", a).toColor(), C("#e01a30", a).toColor(), C("#8e0a1c", a).toColor()]))); c.restore()
def ecg(c, t, x, y, w, h, t_wild, a=1.):
    """the heart's line on a screen: steady, then wild"""
    rrect(c, x, y, w, h, 30, "#07131c", .92 * a, .3); [rect(c, x + 20 + i * (w - 40) / 8, y + 14, 2, h - 28, "#123040", a) for i in range(9)]; p = skia.Path()
    for i in range(141):
        q = i / 140; tt_ = t - (1 - q) * 2.0; b = (tt_ * 1.5) % 1; v = .12 * math.exp(-((b - .02) / .03) ** 2) - .14 * math.exp(-((b - .10) / .012) ** 2) + 1. * math.exp(-((b - .12) / .014) ** 2) - .28 * math.exp(-((b - .15) / .014) ** 2) + .22 * math.exp(-((b - .36) / .05) ** 2)
        if tt_ > t_wild: v = .34 * math.sin(tt_ * 41) * math.sin(tt_ * 7.3 + 1) + .22 * math.sin(tt_ * 63 + 2)
        X, Y = x + 22 + q * (w - 44), y + h * .60 - v * h * .40; p.moveTo(X, Y) if i == 0 else p.lineTo(X, Y)
    col = "#ff4a4a" if t > t_wild else "#3ae08a"; c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=7, StrokeJoin=P.kRound_Join, Color4f=C(col, a)))
def shower(c, t, z=None, cur=1., wild=0., hrt=1.):
    """the bathroom; cur = how strong the current through the person is"""
    img(c, "bath"); j = 5 * cur * math.sin(t * 90); c.save(); c.translate(j, 0); img(c, "body")
    if cur > .05: img(c, "body", .55 * cur * (.6 + .4 * math.sin(t * 50)), BlendMode=skia.BlendMode.kPlus)
    c.restore(); heart(c, t, HX + j, HY, 1.0, wild, hrt) if hrt > .02 else None
    if cur > .05: bolt(c, PATH, t, cur, 7); stream(c, PATH, t, 900, 70, 6, a=cur); x, y = HP(1.16, -.9, 4.44); glowat(c, x, y, 90 + 20 * math.sin(t * 60), "#9ae4ff", .9 * cur); R = random.Random(int(t * 30)); [c.drawLine(x, y, x + R.uniform(-90, 90), y + R.uniform(-90, 90), P(AntiAlias=True, Color4f=C("#ffffff", .9 * cur), StrokeWidth=3)) for _ in range(6)]
    sheen(c, t)
def panel(c, t, off=0., name="board"):
    img(c, name); img(c, "boardoff", off); sheen(c, t, .07)
SMALL = "samjhane ke liye: sharir mein current asal mein dikhta nahi"
def hook(c, t):
    frame_(c)
    if t < SEEM or t >= ZAP - .12:
        t0 = ZAP0 if t < SEEM else ZAP; on = clamp((t - t0) * 20) * (1. if t < SEEM else .75 + .25 * math.sin(t * 40)); view(c, lambda c: (shower(c, t, cur=on, wild=float(t > ZAP + .5), hrt=clamp((t - ZAP + .1) * 5)), flash(c, t, t0, .07)), cams(t, [(0, 600, 440, 1.20), (WHY - .2, 470, 420, 1.45)]) if t > SEEM else (600, 440, 1.20)); red(c, .16 * (t > ZAP) * (.6 + .4 * math.sin(t * 20)))
    else: x, y = DP(-.45, -.4, .1); view(c, lambda c: (panel(c, t, 0., "boardno"), ringat(c, t, *DP(.90, -.5, .0), 560, 220, SEEM + .12, 1e9, GRN)), (620, 480, 1.15 + .10 * (t - SEEM))); sign(c, 620, PY + 700, "MCB: ON", spring(t, SEEM + .2, 2., .5), "#1f8a4a", 70)
    title(c, t, "MCB HAI, PHIR BHI", "CURRENT KYUN?"); q = spring(t, WHY - .05, 2., .45); (c.save(), c.translate(840, PY + 330), c.rotate(6), c.scale(q, q), txt(c, "?", 8, 10, 420, "#000000", .5), txt(c, "?", 0, 0, 420, "#ffd23a"), c.restore()) if q > .02 else None; caps(c, t); note(c, SMALL)
def wires(c, t):
    """inside the MCB: too much current warms the strip, it bends, and the contact opens"""
    frame_(c); v = amps(t); h = clamp((v - 7) / 10) * (t < DOWN); off = clamp((t - DOWN) * 18)
    def d(c): img(c, "mcb"); img(c, "mcbhot", h); img(c, "mcboff", off); stream(c, LOOP, t * (1 + .0 * v), 300, max(26, 74 - 3 * v), 6 + .2 * v, "#ffb040" if h > .5 else "#ffe27a", a=(1 - off)); glowat(c, *MP(.45, -.1, .82), 220 * math.exp(-max(0, t - DOWN) * 7), "#9ae4ff", 1.) if t >= DOWN else None; sheen(c, t)
    view(c, d, cams(t, [(0, 540, 500, 1.0), (WIRE - .2, 470, 560, 1.16), (DOWN - .35, 600, 430, 1.25)])); k = spring(t, T2 + .10, 2.2, .45) * clamp((WIRE + .45 - t) / .12)
    if k > .02: c.save(); c.translate(850, PY + 720); c.scale(k, k); disc(c, 0, 0, 170, "#0b1020", .92); r = skia.Rect.MakeXYWH(-205, -185, 410, 410); c.save(); p = skia.Path(); p.addCircle(0, 0, 158); c.clipPath(p, skia.ClipOp.kIntersect, True); q_ = pic("body").width() / 1080; c.drawImageRect(pic("body"), skia.Rect.MakeXYWH(70 * q_, 120 * q_, 620 * q_, 620 * q_), r, SAMP); c.restore(); cross(c, 0, 0, 130, spring(t, NOTYOU - .04, 2.1, .5), RED_); c.restore()
    sign(c, 330, PY + 130, "GIR GAYA", spring(t, DOWN, 2., .5), "#1f8a4a", 76); head(c, t, 0, "MCB ke andar", T2 + .03, WIRE - .1); head(c, t, 0, "MCB = TAAR ka guard", WIRE - .05); abar(c, t, T2 + .1); caps(c, t); note(c, "misaal: 16 ampere wala MCB")
def tiny(c, t):
    frame_(c); w = clamp((t - LIFE - .15) * 4); view(c, lambda c: shower(c, t, cur=.35 + .25 * math.sin(t * 30) * .5 + .3 * w, wild=w), cams(t, [(0, 470, 400, 1.45), (LIFE - .1, 420, 380, 1.95), (BLIND - .15, 560, 470, 1.15)])); red(c, .14 * w * (.6 + .4 * math.sin(t * 9))); ecg(c, t, 560, PY + 40, 480, 190, LIFE + .2, out(t, T3 + .1, .3) * clamp((BLIND - t) / .2)); s = spring(t, TENTH, 1.9, .5) * clamp((BLIND - .05 - t) / .14)
    if s > .02: c.save(); c.translate(760, PY + 640); c.scale(s, s); rrect(c, -230, -150, 460, 300, 50, "#0b1020", .92, .3); txt(c, "0.1 A", 0, -36, 170, "#ff5a4a"); txt(c, "= ampere ka 1/10", 0, 88, 50, "#ffffff", f=5); c.restore()
    k = spring(t, BLIND + .05, 1.9, .55)
    if k > .02: c.save(); c.translate(770, PY + 690); c.scale(k, k); rrect(c, -262, -232, 524, 464, 44, "#0b1020", .95, .3); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-246, -216, 492, 330), 32, 32), skia.ClipOp.kIntersect, True); c.drawImageRect(pic("boardno"), skia.Rect.MakeXYWH(-300, -350, 620, 620), SAMP); c.restore(); txt(c, "MCB: abhi bhi ON", 0, 172, 56, "#3ae08a"); c.restore()
    head(c, t, 0, "JAAN ke liye kitna?", T3 + .03, TENTH - .1, col=RED_); head(c, t, 0, "sirf 0.1 AMPERE", TENTH - .05, BLIND - .1); head(c, t, 0, "MCB ko PATA hi nahi", BLIND - .05); abar(c, t, T3 - 1, small=True); caps(c, t); note(c, "0.1 ampere ya zyada: dil ki dhadkan bigad sakti hai (NIOSH)")
def count(c, t, x, y, a, v, col, t0):
    s = spring(t, t0, 2., .5)
    if s > .02: c.save(); c.translate(x, y); c.scale(s, s); rrect(c, -150, -78, 300, 156, 34, "#0b1020", .93, .3); txt(c, a, 0, -36, 44, "#c8d2e8", f=5); txt(c, f"{v:.2f} A", 0, 28, 74, col); c.restore()
def ring2(c, t, leak=0., off=0., press=0.):
    """inside the RCCB: what goes must come back"""
    img(c, "rccb"); img(c, "rccboff", off); a = 1 - off; stream(c, RED2, t, 330, 62, 9, "#ffd040", a=a)
    if leak < .5: stream(c, BLUE2, t, 330, 62, 9, "#8ad0ff", "#eaf8ff", a=a)
    else: [(lambda i, d: (glowat(c, *np.array([np.interp(d, [0, 1], [BLUE2[0][0], BLUE2[-1][0]]), np.interp(d, [0, 1], [BLUE2[0][1], BLUE2[-1][1]])]), 36, "#8ad0ff", .8 * a), disc(c, np.interp(d, [0, 1], [BLUE2[0][0], BLUE2[-1][0]]), np.interp(d, [0, 1], [BLUE2[0][1], BLUE2[-1][1]]), 9, "#eaf8ff", a)) if (i + int(t * 330 / 62 / 14)) % 3 else None)(i, ((i * 62 + t * 330) % (14 * 62)) / (14 * 62)) for i in range(14)]
    if leak > 0 and a > .05: g = leak * a * (.75 + .25 * math.sin(t * 26)); [glowat(c, *RP(-.45 + 1.0 * math.cos(q), -.3, -.35 - .95 * math.sin(q)), 80, "#ff8a2a", .55 * g) for q in np.linspace(-1., 1., 7)]; x, y = RP(1.42, -.3, .12); glowat(c, x, y, 130, "#ff5a2a", .6 * g)
    sheen(c, t)
def guard(c, t):
    frame_(c)
    if t < LOOK - .15: ad = clamp((t - WHO + .15) * 5); view(c, lambda c: (panel(c, t, 0., "boardno"), img(c, "board", ad), ringat(c, t, *DP(-2.28, -.5, .0), 236, 232, WHO - .1, 1e9, GRN)), cams(t, [(0, 560, 480, 1.05), (WHO - .25, 330, 480, 1.70)])); sign(c, 690, PY + 760, "RCCB", spring(t, WHO, 2., .5), "#1f5fc0", 120); head(c, t, 0, "AAPKO kaun bachata hai?", T4 + .03, WHO - .1); head(c, t, 0, "RCCB = AAPKA guard", WHO - .05, LOOK - .2)
    else: view(c, lambda c: ring2(c, t), cams(t, [(0, 540, 500, 1.0), (LOOK + .3, 500, 510, 1.06)])); head(c, t, 0, "jitna GAYA, utna WAPAS?", LOOK - .1); count(c, t, 170, PY + 130, "GAYA", 5., "#ff7a6a", GONE - .1); count(c, t, 560, PY + 130, "WAPAS", 5., "#8ad0ff", CAME - .1); tick(c, 850, PY + 130, 70 * spring(t, CAME + .45, 2., .5), 1.) if t > CAME + .45 else None
    caps(c, t); note(c, "RCCB ke andar: dono taar ek hi chhalle se guzarte hain" if t > LOOK else "board mein: thoda chauda switch, saath mein TEST button")
def leak(c, t):
    frame_(c); l = clamp((t - LESS + .15) * 5); off = clamp((t - TRIP) * 20); view(c, lambda c: (ring2(c, t, l, off), flash(c, t, TRIP, .05)), cams(t, [(0, 500, 510, 1.06), (TRIP - .25, 620, 400, 1.22)])); b = 5 - .03 * l; gone = 1 - off; count(c, t, 170, PY + 130, "GAYA", 5. * gone, "#ff7a6a", T5 - 1); count(c, t, 560, PY + 130, "WAPAS", b * gone, "#8ad0ff", T5 - 1); s = spring(t, LESS - .05, 2., .5) * clamp((TRIP - t) / .1)
    sign(c, 850, PY + 130, "-0.03", s * (1 + .03 * math.sin(t * 14)), "#c8281c", 78); k = spring(t, BODYT - .1, 1.9, .55) * clamp((TRIP + .05 - t) / .12)
    if k > .02:
        c.save(); c.translate(810, PY + 690); c.scale(k, k); disc(c, 0, 0, 252, "#0b1020", .95); p = skia.Path(); p.addCircle(0, 0, 236); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); c.translate(-400 * .62 - 20, -520 * .62 + 30); c.scale(.62, .62); shower(c, t, cur=.9, wild=1.); c.restore(); c.restore()
    sign(c, 330, PY + 800, "BIJLI BAND", spring(t, TRIP + .03, 2., .5), "#1f8a4a", 96); tick(c, 850, PY + 130, 74 * spring(t, TRIP + .2, 2., .5), 1.) if t > TRIP + .2 else None; head(c, t, 0, "0.03 AMPERE kam?", T5 + .03, BODYT - .1, col=RED_); head(c, t, 0, "SHARIR se ja raha hai!", BODYT - .05, TRIP - .02, col=RED_); head(c, t, 0, "0.04 se 0.3 SECOND mein", TRIP + .02); caps(c, t); note(c, "30 mA wala RCCB: 0.03 ampere ke fark par girta hai")
def test(c, t):
    frame_(c); p = inout(t, PRESS - .12, .14) * (1 - inout(t, PRESS + .25, .2)); off = clamp((t - PRESS - .04) * 20) * (t < NOT - .25); bad = t > NOT - .25; p2 = inout(t, NOT - .05, .14) * (1 - inout(t, NOT + .3, .2)); X, Y = CP(-2.73, -.6, .12); cut = BTN - .22
    def d(c):
        img(c, "near"); img(c, "nearoff", off); img(c, "nearpress", max(p * (1 - off), p2)); sheen(c, t, .07); ringat(c, t, X, Y, 190, 190, cut + .1, PRESS - .1, "#ffd23a"); u = max(0, t - (PRESS if not bad else NOT)); [c.drawCircle(X, Y, 90 + 260 * v, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=6, Color4f=C("#ffd23a", 1 - v))) for v in (u * 1.6, u * 1.6 - .25) if 0 < v < 1]
    view(c, lambda c: panel(c, t), cams(t, [(0, 560, 480, 1.0), (T6 + .25, 400, 480, 1.45)])) if t < cut else view(c, d, cams(t, [(0, 440, 490, 1.22), (PRESS - .35, 540, 500, 1.0)])); sign(c, 730, PY + 190, "TEST", spring(t, NAME - .06, 2., .5) * clamp((PRESS - .1 - t) / .12), "#ffc81e", 130, "#2a1c04"); tick(c, 800, PY + 230, 120 * spring(t, FELL, 2., .5) * clamp((NOT - .2 - t) / .1), 1.) if FELL < t < NOT - .1 else None; sign(c, 560, PY + 860, "GIRA = THEEK", spring(t, FELL + .05, 2., .5) * clamp((NOT - .2 - t) / .1), "#1f8a4a", 78); cross(c, 800, PY + 230, 120, spring(t, NOT + .15, 2.1, .5), RED_); sign(c, 560, PY + 860, "ELECTRICIAN ko bulao", spring(t, CALL - .05, 2., .5), "#c8281c", 72)
    head(c, t, 0, "ye chhota BUTTON", T6 + .03, NAME - .1); head(c, t, 0, "MAHINE mein 1 baar DABAO", A(6, "महीने") - .05, FELL - .1); head(c, t, 0, "GIRA? sab theek", FELL - .05, NOT - .25, col=GRN); head(c, t, 0, "NAHI gira?", NOT - .2, col=RED_); caps(c, t); note(c, "dabaane par ghar ki bijli jaayegi: lever upar karo, wapas aa jaayegi")
def own(c, t):
    frame_(c); g = A(7, "जल्दी"); k = A(7, "जाओ"); gg = clamp((t - g + .05) * 5); qq = spring(t, T7 + .12, 2.1, .5) * (1 - gg); view(c, lambda c: (panel(c, t, 0., "boardno"), img(c, "board", gg), ringat(c, t, *DP(-2.28, -.5, .0), 236, 232, T7 + .05, g - .05, RED_), txt(c, "?", *DP(-2.28, -.5, .0), 190 * qq, "#ff4a34", 1.) if qq > .05 else None, ringat(c, t, *DP(-2.28, -.5, .0), 236, 232, g, 1e9, GRN)), cams(t, [(0, 400, 480, 1.35), (k - .2, 440, 480, 1.2)]))
    if t < k - .15: head(c, t, 0, "RCCB HAI hi nahi?", T7 + .03, g - .1, col=RED_); head(c, t, 0, "jaldi LAGWAO", g - .05, k - .15, col=GRN); caps(c, t); note(c, "kaam hamesha electrician se karao, khud board mat kholo")
    else: c.drawPaint(P(Color4f=C("#0b1020", .62 * out(t, k - .15, .3)))); yaad(c, t, [("MCB", "TAAR ka guard", k, "#1f5fc0"), ("RCCB (30 mA)", "AAPKA guard", k + .24, "#1f8a4a"), ("mahine mein 1 baar", "TEST button dabao", k + .48, "#c8281c")], k - .12, y=850); s = spring(t, A(7, "बोर्ड") + .1, 2., .5); plate(c, 540, 1550, "abhi jaake", "apna BOARD dekho", s * (1 + .018 * math.sin(t * 5)), "#ffd23a", "#2a1408", 88, -1.5); txt(c, "earthing bhi zaroori hai. board ka kaam sirf electrician se", 540, 1700, 36, "#c8d2e8", out(t, Zl7 + .1, .3), f=5)
SC = [(0, "cut", hook), (T2, "cut", wires), (T3, "cut", tiny), (T4, "cut", guard), (T5, "cut", leak), (T6, "cut", test), (T7, "cut", own)]
if __name__ == "__main__": run(SC)
