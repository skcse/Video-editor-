"""Ye payment nakli hai. Pakad sakte ho?  A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib, importlib.util
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
from tall import *
_q = importlib.util.spec_from_file_location("scr", HERE / "screens.py"); scr = importlib.util.module_from_spec(_q); _q.loader.exec_module(scr)
BACK = (lambda f: skia.Image.open(str(f)) if f.exists() else None)(HERE / "cinema/back.png")
def shop(c, t, k=1.06):
    """the blurred shop behind everything"""
    if BACK is None: back(c, "night", t); return
    c.save(); c.translate(540, 960); k += .010 * math.sin(t * .8); c.scale(k, k); c.translate(-540, -960); c.drawImageRect(BACK, skia.Rect.MakeWH(W, H), SAMP); c.restore(); c.drawRect(skia.Rect.MakeWH(W, 900), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 900)], [skia.Color4f(.05, .01, .06, .82).toColor(), skia.Color4f(.05, .01, .06, .66).toColor(), 0], [0, .55, 1])))
def flat(c, bad, k, cx, cy, fx, fy, marks=()):
    """the screen itself, sharp at any size: the point (fx, fy) of the screen sits at (cx, cy); marks = (x, y, w, h, colour, how much)"""
    c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-fx, -fy); rrect(c, -34, -34, 968, 1968, 130, "#17131c", 1, .5, "#0a0810"); R = skia.RRect.MakeRectXY(skia.Rect.MakeWH(900, 1900), 100, 100); c.save(); c.clipRRect(R, True); scr.fake(c, bad); c.restore()
    for x, y, w, h, col, u in marks:
        if u > .01: p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(x, y, w, h), 40, 40); c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=13, StrokeCap=P.kRound_Cap, Color4f=C(col), PathEffect=skia.TrimPathEffect.Make(0, min(1, u))))
    c.restore()
def thag(c, x, y, z, t, t0):
    s = spring(t, t0, 1.8, .52)
    if s > .01: b = 8 * math.sin(t * 2.2); obj(c, "specs", x, y + z * .13 + b, z * .82 * s, sh=.4); obj(c, "hat", x, y - z * .33 + b * 1.3, z * .98 * s, rot=-5 + 2 * math.sin(t * 1.7), sh=.4)
def scan(c, t, y0, y1, x=262, col="#ff4a3a"):
    y = mix(y0, y1, .5 - .5 * math.cos(t * 2.6)); c.drawRect(skia.Rect.MakeXYWH(x, y - 60, 1080 - 2 * x, 60), P(Shader=skia.GradientShader.MakeLinear([(0, y - 60), (0, y)], [C(col, 0).toColor(), C(col, .34).toColor()]))); c.drawRect(skia.Rect.MakeXYWH(x, y - 4, 1080 - 2 * x, 7), P(Color4f=C(col, .9)))
def bigphone(c, name, t, z=1330, y=1080, rot=0., x=540): ground(c, x, y + z * .44, z * .52, .4); obj(c, name, x, y + 7 * math.sin(t * 1.7), z, rot=rot + 1.1 * math.sin(t * 1.3), sh=.5)

def hook(c, t):
    """everything is readable from the very first picture"""
    w = "party"; shop(c, t); g = inout(t, CUT(2) - .5, .6); bigphone(c, "fake", t, 1290 + 26 * t, 1030, -2); k = 1 + .10 * math.exp(-max(0, t - A(1, "नक़ली")) * 7) * (t > A(1, "नक़ली")); c.save(); c.translate(540, 330); c.scale(k, k); c.translate(-540, -330); big(c, w, t, [("Ye payment", -2)], 540, 205, 128); big(c, w, t, [("NAKLI HAI!", -2)], 540, 400, 226, lit=True, maxw=980); c.restore(); q = 1 + .10 * math.exp(-max(0, t - A(1, "पकड़")) * 7) * (t > A(1, "पकड़")); chip(c, 540, 1500, "Pakad sakte ho?", q, "#ffe04a", "#2a0a30", 76)
TICKS = [Z(2) + .14 + i * .80 for i in range(3)]
def count(c, t):
    K = TICKS
    w = "party"; shop(c, t); u = inout(t, CUT(2), .5); bigphone(c, "fake", t, mix(1360, 1500, u), 1060, 0); scan(c, t, 500, 1560, 232); big(c, w, t, [("Dhyan se", A(2)), ("DEKHO!", A(2, "देखो"))], 440, 270, 130, lit=True, maxw=720)
    for i, q in enumerate(K):
        e = K[i + 1] if i < 2 else CUT(3)
        if q - .05 <= t < e - .05: s = spring(t, q - .05, 2.2, .5); v = clamp((t - q) / (e - q)); c.drawCircle(930, 270, 112 * s, P(AntiAlias=True, Color4f=C("#ffe04a"))); c.drawArc(skia.Rect.MakeXYWH(930 - 126, 270 - 126, 252, 252), -90, 360 * (1 - v), False, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=16, StrokeCap=P.kRound_Cap, Color4f=C("#ff4a3a"))); txt(c, str(3 - i), 930, 270, 170, "#2a0a30", 1, s)
def june(c, t):
    w = "alarm"; back(c, w, t); a, b, h = A(3, "इकतीस"), A(3, "जून", 2), A(3, "नहीं"); u = inout(t, CUT(3) - .05, .55); g = inout(t, b - .15, .45); flat(c, True, mix(.72, 1.34, u) * (1 + .014 * (t - CUT(3))), 540, mix(1050, 930, u) - 130 * g, mix(450, 520, u), mix(950, 1270, u), [(340, 1212, 480, 116, "#ff2a1a", out(t, a - .05, .45))]); c.drawRect(skia.Rect.MakeWH(W, 520), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 520)], [skia.Color4f(.25, .02, .01, .97).toColor(), skia.Color4f(.25, .02, .01, .95).toColor(), 0], [0, .80, 1]))); z = b - .06
    big(c, w, t, [("Tareekh dekho:", A(3))], 540, 160, 100, t1=z); big(c, w, t, [("31 JUNE?", a)], 540, 335, 200, t1=z, lit=True); big(c, w, t, [("June mein 31", b)], 540, 185, 126); big(c, w, t, [("hota hi NAHI!", A(3, "होता"))], 540, 350, 160, lit=True); s = spring(t, b - .02, 1.8, .5); page(c, 540, 1330 + 700 * (1 - min(1, s)), 520, "JUNE", "30", "bas itne din", s, RED, -5)
def real(c, t):
    w = "slate"; back(c, w, t); t0, k = CUT(4), A(4, "उसके"); glow_spot(c, 540, 1050, 760, "#ff5a3a", .20); g = inout(t, k - .12, .5); thag(c, mix(540, 330, g), mix(1060, 900, g), mix(900, 560, g), t, t0 - .06); z = k - .06; big(c, w, t, [("Par asli THAG", A(4))], 540, 260, 150, t1=z, lit=True); big(c, w, t, [("ye galti nahi karta!", A(4, "ये"))], 540, 420, 110, t1=z)
    if g > 0: bigphone(c, "perfect", t, 1080, mix(2600, 1120, g), 5, 740)
    big(c, w, t, [("Uske paas", k)], 540, 205, 126); big(c, w, t, [("NAKLI APP", A(4, "नक़ली"))], 540, 390, 200, lit=True)
def perfect(c, t):
    w = "teal"; back(c, w, t); K = [A(5), A(5, "सही"), A(5, "हरा")]; h = A(5, "सब"); flat(c, False, .74, 540, 1080, 450, 950, [(350, 1088, 470, 112, "#1fc060", out(t, K[0] - .02, .35)), (140, 738, 620, 190, "#1fc060", out(t, K[1] - .02, .35)), (285, 185, 330, 330, "#1fc060", out(t, K[2] - .02, .35))]); L_ = (("Dukaan ka naam", K[0], 1165), ("Sahi rakam", K[1], 890), ("Hara tick", K[2], 620)); z = h - .06
    for (x, y), q in zip(((896, 1224), (852, 993), (748, 636)), K): tick(c, x, y, 58, spring(t, q + .12, 2.1, .45), "#3a1450")
    for i, (s, q, y) in enumerate(L_): big(c, w, t, [(s, q)], 540, 250, 140, t1=(L_[i + 1][1] if i < 2 else h) - .06, lit=True)
    c.save(); shake(c, t, A(5, "परफ़ेक्ट") + .08, 16); big(c, w, t, [("Sab PERFECT!", h)], 540, 260, 170, lit=True, maxw=960); mark(c, 540, 1130, "PERFECT", t, A(5, "परफ़ेक्ट") + .08, -10, 210, "#1f8a4a"); c.restore()
def delhi(c, t):
    w = "night"; back(c, w, t); t0, h, e = CUT(6), A(6, "दो"), A(6, "ठगे"); n = 24
    for i in range(n):
        x, y = 175 + (i % 4) * 243, 850 + (i // 4) * 165; s = spring(t, t0 + .03 * i, 2.3, .6); obj(c, "kirana", x, y, 215 * min(1.05, s), sh=.3, rot=.8 * math.sin(t * 2 + i)); cross(c, x, y + 6, 40, spring(t, h - .15 + i * .035, 2.4, .5), "#ff3a2a")
    big(c, w, t, [("Delhi mein", A(6)), ("ek aadmi ne", A(6, "एक"))], 540, 200, 100); v = 200 * out(t, h - .05, .8); (txt(c, f"{int(round(v))}+", 540, 370, 270, "#ffe08a", 1, 1 + .06 * math.exp(-max(0, t - h - .8) * 7) * (t > h + .8)) if t > h - .05 else None); big(c, w, t, [("dukaandaar", A(6, "दुकानदार")), ("THAGE!", e)], 540, 580, 130, lit=True, maxw=960); chip(c, 540, 710, "police ke mutabik", spring(t, t0 + .5, 2, .6), "#2a1c50", "#e6defc", 42)
def rule(c, t):
    a, b = A(7, "उसकी"), A(7, "अपना"); z = a - .06; w = "lemon"
    if t < z: back(c, w, t); burst(c, t, "#fff2c0", 540, 1080, a=.2); thag(c, 540, 1130, 820, t, CUT(7) - .06); big(c, w, t, [("Toh pakdoge", A(7))], 540, 215, 150); big(c, w, t, [("KAISE?", A(7, "कैसे"))], 540, 455, 270, lit=True); return
    g = inout(t, b - .14, .42); back(c, "alarm", t)
    if g < 1: c.save(); c.translate(-W * g, 0); bigphone(c, "perfect", t, 1240, 1130, 0); cross(c, 540, 1100, 230, spring(t, A(7, "मत") - .04, 2.1, .45)); c.restore()
    if g > 0: c.save(); c.clipRect(skia.Rect.MakeXYWH(W * (1 - g), 0, W, H)); back(c, "blue", t); burst(c, t, "#9ad0ff", 540, 1100, a=.12); c.restore(); c.save(); c.translate(W * (1 - g), 0); bigphone(c, "bank0", t, 1240, 1130, 0); c.restore()
    big(c, "alarm", t, [("Uski screen", a)], 540, 230, 140, t1=b - .06); big(c, "alarm", t, [("MAT dekho!", A(7, "मत"))], 540, 400, 200, t1=b - .06, lit=True); big(c, "blue", t, [("APNA phone", b)], 540, 215, 156, lit=True); big(c, "blue", t, [("dekho!", A(7, "देखो", 2))], 540, 410, 200)
def give(c, t):
    w = "mint"; back(c, w, t); t0, h, k = CUT(8), A(8, "दिखे"), A(8, "तभी"); g = inout(t, k - .15, .45); bigphone(c, "bank1", t, mix(1240, 960, g), mix(1130, 1010, g), -3 * g, mix(540, 330, g)); [coin(c, mix(1180, 640, u), mix(500, 900, u) - 220 * math.sin(u * math.pi), 130 * min(1, (1 - u) * 5), t * 2, i * .2) for i in range(6) for u in [clamp((t - h + .1 - i * .10) / .6)] if 0 < u < 1]; z = k - .06; item(c, "samaan", 770, 1130, 640, t, A(8, "सामान") - .10); tick(c, 930, 1420, 95, spring(t, A(8, "दो") + .02, 2.1, .45)); big(c, w, t, [("Paisa aapke", A(8))], 540, 195, 126, t1=z); big(c, w, t, [("BANK APP", A(8, "बैंक"))], 540, 380, 210, t1=z, lit=True); big(c, w, t, [("mein dikhe", h)], 540, 520, 104, t1=z); big(c, w, t, [("Tabhi", k)], 540, 230, 170); big(c, w, t, [("SAAMAAN do!", A(8, "सामान"))], 540, 410, 180, lit=True)
def again(c, t):
    """ends on the picture the film began with, so it runs round"""
    w = "party"; shop(c, t); u = inout(t, CUT(9), 1.2); e = DUR; k = inout(t, e - .55, .45); bigphone(c, "fake", t, mix(mix(1230, 1310, u), 1290, k), mix(1090, 1030, k), -2 * k); z = A(9, "कमेंट") - .06; big(c, w, t, [("Is screen mein", A(9, "इस"))], 540, 200, 120, t1=z); big(c, w, t, [("EK AUR", A(9, "एक")), ("galti hai!", A(9, "ग़लती"))], 540, 390, 170, t1=z, lit=True, maxw=960); big(c, w, t, [("COMMENT", A(9, "कमेंट"))], 540, 250, 205, t1=e - .64, lit=True); big(c, w, t, [("mein batao!", A(9, "बताओ"))], 540, 425, 140, t1=e - .64); big(c, w, t, [("Ye payment", e - .60)], 540, 205, 128); big(c, w, t, [("NAKLI HAI!", e - .55)], 540, 400, 226, lit=True, maxw=980); scan(c, t, 560, 1560) if t < e - .55 else None; chip(c, 540, mix(1540, 1500, k), "Dobara dekho" if t < e - .5 else "Pakad sakte ho?", spring(t, A(9, "ग़लती") + .1, 2, .5), "#ffe04a", "#2a0a30", 73)
SC = [(0, "cut", hook), (CUT(2), "zoom", count), (CUT(3), "zoom", june), (CUT(4), "up", real), (CUT(5), "left", perfect), (CUT(6), "up", delhi), (CUT(7), "grow", rule), (CUT(8), "left", give), (CUT(9), "zoom", again)]
if __name__ == "__main__": run(SC)
