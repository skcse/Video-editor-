"""Jang chhid gayi... aur sona gir gaya!  A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
from tall import *
SH = Shot(HERE / "cinema")
def lakh(n): s = str(int(round(n / 1000.) * 1000)); return f"₹{s[:-5]},{s[-5:-3]},{s[-3:]}" if len(s) > 5 else f"₹{s[:-3]},{s[-3:]}"
def fl(c, x, y, z, t, k=0., rot=0., **q): obj(c, loop("bspin", 28, t * .32 + k), x, y, z, rot=rot, **q)
def stream(c, t, t0, p, q, n=8, gap=.2, w=190, lift=240, d=.8):
    for i in range(n):
        u = (t - t0 - i * gap) / d
        if 0 < u < 1: fl(c, mix(p[0], q[0], u), mix(p[1], q[1], u) - lift * math.sin(u * math.pi), w * min(1, u * 5, (1 - u) * 5), t * 2, i * .13, sh=.3)
def topdark(c, h=900, a=.85): c.drawRect(skia.Rect.MakeXYWH(-60, -60, W + 120, h + 60), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [skia.Color4f(.04, .01, .04, a).toColor(), skia.Color4f(.04, .01, .04, a * .8).toColor(), 0], [0, .55, 1])))
def title(c, t, a, b): w = "party"; big(c, w, t, [("Jang chhid gayi...", a)], 540, 165, 122); big(c, w, t, [("SONA", b)], 540, 360, 226, lit=True); big(c, w, t, [("GIR GAYA!", b)], 540, 580, 220, lit=True, maxw=980)

BLASTS = (.02, .62, 1.05, 1.40)
def embers(c, t):
    """dust and glowing bits that fall after every blast"""
    R = random.Random(11)
    for i in range(70):
        x0, y0, v, z, q = R.uniform(-40, 1120), R.uniform(-900, 500), R.uniform(240, 620), R.uniform(3, 9), R.uniform(0, 6); y = 420 + (y0 + v * t * 1.25) % 1700; x = x0 + 26 * math.sin(t * 2.3 + q); hot = i % 3 == 0; a = (.75 if hot else .30) * clamp((y - 420) / 160) * clamp((1980 - y) / 200); c.drawCircle(x, y, z * (1.0 if hot else 1.5), P(AntiAlias=True, Color4f=C(("#ffb040" if i % 2 else "#ff7a30") if hot else "#c8a890", a)))
def hook(c, t):
    """everything can be read in the very first picture"""
    h = A(1, "गिर") + .16; c.save()
    for q, a in (*((q, 20) for q in BLASTS), (h, 34)): shake(c, t, q, a)
    SH.draw(c, t * 30, 1.05 + .02 * t, 540, 1200); f = max([math.exp(-(t - q) * 7) for q in BLASTS if t >= q] or [0]); c.drawRect(skia.Rect.MakeXYWH(-60, -60, W + 120, H + 120), P(Shader=skia.GradientShader.MakeRadial((430, 1010), 900, [C("#ff8a3a", .34 * f).toColor(), 0]), BlendMode=skia.BlendMode.kPlus)); embers(c, t); topdark(c); k = 1 + .09 * math.exp(-max(0, t - h + .16) * 6) * (t > h - .16); c.save(); c.translate(540, 420); c.scale(k, k); c.translate(-540, -420); title(c, t, -2, -2); c.restore(); c.restore()
def odd(c, t):
    w = "party"; back(c, w, t); burst(c, t, "#ffd98a", 540, 1150, a=.10); t0, h, k = CUT(2), A(2, "डर"), A(2, "लोग"); z = h - .06; g = inout(t, k - .2, .45); sh = 8 * math.sin(t * 43) * (t > h) * (1 - .6 * g); item(c, loop("globe", 32, t * .10), 540 + sh, mix(1180, 900, g), mix(860, 520, g), t, t0 - .05); stream(c, t, k, (540, 1700), (540, 950), 9, .15, 200, 0)
    if t > k - .1: item(c, "biscuits", 540, 1430, 760, t, k - .08)
    big(c, w, t, [("ULTA hona", A(2))], 540, 250, 180, t1=z, lit=True); big(c, w, t, [("chahiye tha na?", A(2, "चाहिए"))], 540, 430, 130, t1=z); big(c, w, t, [("Dar lage...", h)], 540, 250, 180, t1=k - .06); big(c, w, t, [("log SONA", k)], 540, 240, 180); big(c, w, t, [("khareedte hain!", A(2, "ख़रीदते"))], 540, 420, 130, lit=True)
def dominoes(c, t, t0):
    """seven plain dominoes; the first one is pushed"""
    for i in range(6, -1, -1):
        k = clamp((t - t0 - .10 - i * .085) / .26) ** 2; x = 150 + i * 118; c.save(); c.translate(x + 46, 1420); c.rotate((66 if i < 6 else 90) * k); rrect(c, -46, -330, 46, 330, 12, "#fff6e2" if i < 6 else "#ffc23a", 1, .3, "#e2cfa8" if i < 6 else "#d08a14"); [c.drawCircle(-23, y, 9, P(AntiAlias=True, Color4f=C("#d3202f"))) for y in (-270, -210, -110, -50)]; c.drawLine(-42, -160, -4, -160, P(AntiAlias=True, Color4f=C("#8a7a5a"), StrokeWidth=5)); c.restore()
    c.drawLine(60, 1426, 1020, 1426, P(AntiAlias=True, Color4f=C("#ffffff", .25), StrokeWidth=8, StrokeCap=P.kRound_Cap))
def chain(c, t):
    """one thing knocks the next: four strips that land one after another"""
    t0 = CUT(3); back(c, "slate", t); K = [(A(3, "जंग"), "#d8402c", "#6a120a", "JANG", "hui", "#ffe9dc"), (A(3, "तेल"), "#2a3a4c", "#0c141e", "TEL", "mehenga", "#ffd24a"), (A(3, "सब"), "#f0941f", "#8a4408", "SAB", "mehenga", "#3a1408"), (A(3, "ब्याज"), "#2a6ac8", "#0a2456", "BYAAJ", "badha!", "#ffffff")]; big(c, "slate", t, [("DOMINO", A(3)), ("dekho!", A(3, "देखो"))], 540, 620, 190, t1=K[0][0] - .05, lit=True, maxw=960); dominoes(c, t, A(3, "देखो") - .05); h = H / 4
    for i, (q, a, b, s1, s2, ink) in enumerate(K):
        u = into(t, q - .20, .20) if t < q else 1.
        if t < q - .20: continue
        d = t - q; tilt = -9 * (1 - u) + 2.2 * math.exp(-max(0, d) * 9) * math.cos(max(0, d) * 34) * (d > 0); y = i * h; c.save(); c.translate(0, y - (1 - u) * 520); c.rotate(tilt); rrect(c, -80, 0, W + 160, h + 6, 0, a, 1, .5, b); x = 800 if i % 2 == 0 else 280; tx = 90 if i % 2 == 0 else 520
        s = spring(t, q - .02, 2, .5)
        if i == 0: obj(c, loop("globe", 32, t * .10), x + 5 * math.sin(t * 41), h / 2, 360 * s, sh=.4)
        elif i == 1: obj(c, "barrel", x, h / 2 + 6, 400 * s, rot=2 * math.sin(t * 3), sh=.4)
        elif i == 2: obj(c, "samaan", x, h / 2, 400 * s, rot=2 * math.sin(t * 2.6), sh=.4)
        else: dial(c, x, h / 2, 185, .25 + .65 * out(t, A(3, "बढ़ा") - .25, .6), s, t)
        left(c, s1, tx, h / 2 + (4 if s2 else 50), 170 if len(s1) < 5 else 140, ink, f=8); left(c, s2, tx + 4, h / 2 + 112, 96, ink, f=5); (arrow(c, (tx + 470 if i % 2 == 0 else 1000), h / 2 - 40, 190, out(t, q + .15, .35), ink, True, 84) if i else None); c.restore()
def scared(c, t):
    w = "pink"; back(c, w, t); t0, h, k, e = CUT(4), A(4, "डरता"), A(4, "क्योंकि"), A(4, "ब्याज", 2); z = k - .06; g = inout(t, k - .12, .45); tr = 9 * math.sin(t * 47) * (t > h) * (t < k); dial(c, mix(780, 540, g), mix(860, 1650, g) + 400 * g, 250, .88, spring(t, A(4, "ब्याज") - .1, 1.8, .55), t) if g < .98 else None; item(c, "biscuit", mix(400, 540, g) + tr, mix(1300, 1220, g), mix(800, 980, g), t, t0 - .05); cross(c, 540, 1220, 250, spring(t, A(4, "नहीं") - .03, 2.1, .45)); big(c, w, t, [("Sona BYAAJ se", A(4, "सोना"))], 540, 240, 150, t1=z); big(c, w, t, [("DARTA hai!", h)], 540, 420, 200, t1=z, lit=True); big(c, w, t, [("Kyunki sona...", k)], 540, 330, 150, t1=e - .06); big(c, w, t, [("BYAAJ deta", e)], 540, 240, 170); big(c, w, t, [("hi NAHI!", A(4, "नहीं") - .15)], 540, 440, 230, lit=True)
def price(c, t):
    """bars start at zero and are drawn to scale"""
    w = "blue"; back(c, w, t); t0, a, k, b, e = CUT(5), A(5, "एक"), A(5, "गिरकर"), A(5, "एक", 2), A(5, "पच्चीस"); B, q = 1640, 900 / 180.; u, v = out(t, A(5, "दस") + .1, .5), out(t, k, max(.5, b - k + .5)); rrect(c, 130, B - 180 * q * u, 350, 180 * q * u, 30, "#ffd98a", 1, .33, "#e8a83a"); rrect(c, 600, B - 180 * q * u + (55 * q) * v, 350, 180 * q * u - 55 * q * v, 30, "#ff8a7a", 1 if t > k - .1 else 0, .33, "#c82a2a"); (txt(c, "₹1.8 lakh", 305, B - 180 * q + 80, 78, "#5a3204", u)) if u > .5 else None; txt(c, "January", 305, B - 60, 64, "#5a3204", u, f=5)
    if t > k - .1: P_ = P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=9, Color4f=C("#ffb0a4", v), PathEffect=skia.DashPathEffect.Make([30, 20], t * 50)); c.drawRoundRect(skia.Rect.MakeXYWH(604, B - 180 * q, 342, 55 * q - 14), 24, 24, P_); txt(c, "aaj", 775, B - 60, 64, "#4a0a0a", v, f=5); fl(c, 775, B - 180 * q + 55 * q * v - 130, 260, t * (1 + v)); (txt(c, "₹1.25 lakh", 775, B - 125 * q + 80, 68, "#4a0a0a", clamp((t - b) * 5)))
    z = k - .06; (fl(c, 540, 1130, 760 * spring(t, t0 - .05, 1.8, .55), t) if t < A(5, "दस") + .1 else None); big(c, w, t, [("Nateeja?", A(5))], 540, 330, 220, t1=A(5, "दस") - .06, lit=True); sml(c, w, t, [("10 gram SONA", A(5, "दस"))], 540, 210, 96); n = 180000 - 55000 * v; (txt(c, lakh(n), 540, 385, 186, "#ffe08a" if v < .02 else "#ffb0a4", 1, 1 + .05 * math.exp(-max(0, t - e) * 6) * (t > e)) if t > a - .05 else None); chip(c, 540, 560, "January ka record, aur aaj (kareeb)", spring(t, a + .3, 2, .6), "#0c2a54", "#dce9f8", 42)
def secret(c, t): w = "night"; back(c, w, t); glow_spot(c, 540, 1150, 800, "#ffb14a", .22); t0, h = CUT(6), A(6, "दुनिया"); z = h - .06; item(c, "bankz", 540, 1230, 1000, t, h - .1, sway=.12); stream(c, t, A(6, "चुपचाप") - .1, (120, 1850), (540, 1250), 12, .20, 190, 200); stream(c, t, A(6, "चुपचाप"), (960, 1850), (540, 1250), 12, .20, 190, 200); big(c, w, t, [("Par ek", A(6))], 540, 700, 200, t1=z); big(c, w, t, [("RAAZ hai!", A(6, "राज़"))], 540, 940, 250, t1=z, lit=True); big(c, w, t, [("SARKARI BANK", A(6, "सरकारी"))], 540, 220, 160, lit=True, maxw=980); sml(c, w, t, [("chupchaap", A(6, "चुपचाप"))], 540, 360, 100); big(c, w, t, [("sona KHAREED", A(6, "सोना"))], 540, 500, 150); big(c, w, t, [("rahe hain!", A(6, "रहे"))], 540, 660, 140)
def ask(c, t):
    w = "lemon"; t0, h, k, e = CUT(7), A(7, "सोना"), A(7, "या"), DUR; back(c, w, t); burst(c, t, "#fff2c0", 540, 1150, a=.2); z = h - .06; item(c, "card", 330, 1180, 620, t, t0 - .05, rot=-6); item(c, "biscuit", 760, 1230, 700, t, h - .08, rot=5); big(c, w, t, [("Aap batao:", A(7, "आप"))], 540, 330, 180, t1=z); big(c, w, t, [("Sona ABHI", h)], 540, 250, 170, t1=k - .06, lit=True); big(c, w, t, [("loge?", A(7, "लोगे"))], 540, 450, 190, t1=k - .06); big(c, w, t, [("Ya", k)], 540, 230, 170); big(c, w, t, [("RUKOGE?", A(7, "रुकोगे"))], 540, 430, 230, lit=True); chip(c, 540, 1590, "Comment mein batao", spring(t, Z(7) + .10, 2, .5), PLUM, BUTTER, 66)
SC = [(0, "cut", hook), (CUT(2), "zoom", odd), (CUT(3), "cut", chain), (CUT(4), "zoom", scared), (CUT(5), "left", price), (CUT(6), "up", secret), (CUT(7), "grow", ask)]
SC = pushed(SC, (hook, chain))
if __name__ == "__main__": run(SC)
