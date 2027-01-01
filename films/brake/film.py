"""Brake fail. Ab TUM?  First film of the third format in IDEAS.md. A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib, os
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "flow"))
from ways import *
from ghat import *
T2, T3, T4, T5, T6, T7 = (CUT(i) for i in (2, 3, 4, 5, 6, 7)); BR = A(1, "दबाया"); SEE = A(1, "ब्रेक", 2); DROP = A(1, "सीधा") - .05; G3, G2 = A(4, "तीसरा"), A(4, "दूसरा"); SLOW = A(5, "धीरे"); WHAT = A(5, "एकदम"); EMPTY = A(6, "ख़ाली"); STOP = A(6, "रुक") + .1
D = Drive(0, Z(7) + 2, BR, G3 + .25, G2 + .25, SLOW, STOP); OPEN = D.at(EMPTY - .2)[1]
def turn(t):
    d = D.at(t)[1]; return sum(bend(d + k, OPEN) for k in (0, 6, 12)) / 3 * 60
OBJ = pathlib.Path(os.environ.get("OBJECTS", HERE / "objects"))
@functools.lru_cache(40)
def pic(name): f = OBJ / name; return skia.Image.open(str(f)) if f.exists() else None
def clip3d(c, name, n, u, t=0., dy=0):
    """a close-up made in 3D, full picture; u from 0 to 1. It trembles with the engine, and the light of the road slides over it"""
    q = clamp(u) * (n - 1); i = int(q); f = q - i; rect(c, 0, 0, 1080, 1000, "#15171d"); R = skia.Rect.MakeXYWH(-12 + 2.2 * math.sin(t * 43) + 5 * math.sin(t * 2.3), -52 + dy + 2.4 * math.sin(t * 37 + 1) + 4 * math.sin(t * 1.7), 1104, 1104)
    for k, a in ((i, 1.), (min(i + 1, n - 1), f)):
        im = pic(f"{name}/{k:03d}.png")
        if im and a > .02: c.drawImageRect(im, R, SAMP, P(Alphaf=a))
    for k in range(3): x = (t * 620 + k * 760) % 2280 - 700; c.drawRect(skia.Rect.MakeXYWH(0, 0, 1080, 1000), P(BlendMode=skia.BlendMode.kPlus, Shader=skia.GradientShader.MakeLinear([(x, 0), (x + 420, 160)], [0, C("#ffe9c0", .085).toColor(), 0])))
def alive(c, t):
    """birds over the valley, and the dust that settles once the car has stopped"""
    for i in range(5): x, y, f = (t * (58 + 9 * i) + i * 250) % 1300 - 100, 120 + 34 * i + 14 * math.sin(t * 1.1 + i * 2), 11 * math.sin(t * 9 + i * 1.7); [c.drawLine(x, y, x + k * 19, y - 7 - f, P(AntiAlias=True, Color4f=C("#2c3a44", .85), StrokeWidth=5, StrokeCap=P.kRound_Cap)) for k in (-1, 1)]
    u = t - STOP + .5
    if 0 < u < 7:
        for i in range(26): R = random.Random(i + 5); a = clamp(u * 2) * math.exp(-max(0, u - .8) * R.uniform(.35, .8)); x = R.uniform(-60, 1140) + (u * R.uniform(-50, 50)); y = 790 - u * R.uniform(20, 70) - R.uniform(0, 60); q = R.uniform(60, 130) * (1 + .35 * u); c.drawCircle(x, y, q, P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((x, y), q, [C("#e0bf8c", .42 * a).toColor(), C("#e0bf8c", 0.).toColor()])))
def ahead(c, t, hazard=False, horn=0., shake=1.):
    v, d = D.at(t); u = inout(t, EMPTY + .1, max(.8, STOP - EMPTY - .2)); sd = -1.75 - 6.2 * u; k = v / 60 * shake; c.save(); c.translate(3 * k * math.sin(t * 47), 3.5 * k * math.sin(t * 39 + 1) + 4 * k * math.sin(t * 11)); tr = turn(t); road(c, d, OPEN, sd, tr * .5 + d * .0016); alive(c, t); c.restore(); cabin(c, t, v, tr - 1.1 * math.sin(math.pi * u) * (t < STOP), hazard, horn)
def frame_(c): c.drawPaint(P(Color4f=C(NIGHT))); rect(c, 0, PY - 6, W, PH + 12, "#1c2644")
def speed(c, t, t0=0.): v = D.at(t)[0]; bar(c, t, f"Raftaar: {int(round(v))} km/h", (v - 8) / 74 if v > 8 else 0., t0, cols=("#3ae08a", "#ffb02a", "#ff3a2a"))
SMALL = "sirf samjhane ke liye: asli training zaroor lo"
def red(c, a): c.drawRect(skia.Rect.MakeXYWH(0, PY, W, PH), P(Color4f=C("#c8102a", a)))
def press(t):
    if t < T2: u = (3 * out(t, BR - .12, .22) + 6 * out(t, DROP, .24)) / 9; return u
    d1, c1, d2, c2 = PUMP; return max(out(t, d1 - .06, .16) * (1 - out(t, c1 - .02, .18)), out(t, d2 - .06, .16) * (1 - out(t, c2 - .02, .18)), 5 / 9 * out(t, A(3, "थोड़ा") - .05, .25))
PUMP = tuple(A(3, w, k) for k in (1, 2) for w in ("दबाओ", "छोड़ो"))
def hook(c, t):
    frame_(c)
    if t < BR - .35 or t > SEE - .1: z = 1.16 - .10 * min(1, t / 2); view(c, lambda c: ahead(c, t), (540, 470, z)); red(c, .30 * math.exp(-max(0, t - SEE) * 2.2) * (t > SEE - .1)); speed(c, t, SEE)
    else: view(c, lambda c: clip3d(c, "pedals", 10, press(t), t), (540, 500 + 40 * press(t), 1.05 + .12 * inout(t, BR, .9))); red(c, .30 * out(t, DROP + .1, .1) * math.exp(-max(0, t - DROP - .2) * 2))
    w = A(1, "तुम", 2); title(c, t, "BRAKE FAIL.", "Ab TUM?", T2); s = spring(t, w - .03, 2., .5)
    if s > .02 and t > SEE: c.save(); c.translate(540, PY + 360); c.scale(s, s); txt(c, "TUM", 6, 8, 260, "#000000", .5); txt(c, "TUM", 0, 0, 260, "#ffd23a"); c.restore()
    caps(c, t); note(c, SMALL)
def engine(c, t):
    """the start-stop button, and a wheel with a lock on it"""
    frame_(c); st = A(2, "स्टीयरिंग")
    def button(c):
        rect(c, 0, 0, 1080, 1000, "#171a22"); [rect(c, 0, i * 40, 1080, 2, "#1f232d") for i in range(25)]; [c.drawCircle(540, 500, q, P(AntiAlias=True, Color4f=C(k))) for q, k in ((300, "#0a0b10"), (284, "#b9c0cc"), (262, "#6d7686"), (250, "#0f1117"))]; c.drawCircle(540, 500, 250, P(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((470, 400), 380, [C("#3a404e").toColor(), C("#0d0f15").toColor()]))); txt(c, "ENGINE", 540, 420, 62, "#e9eef8"); txt(c, "START", 540, 500, 84, "#ffffff"); txt(c, "STOP", 540, 590, 84, "#ff6a5a"); c.drawCircle(540, 668, 12, P(AntiAlias=True, Color4f=C("#3ae08a")))
    def wheel(c):
        ahead(c, t); rect(c, 0, 0, 1080, 1000, "#0b0d14", .45); x, y, R = 540, 520, 330; jam = 3.5 * math.sin(t * 34) * clamp((t - A(2, "लॉक")) * 5) * (t < A(2, "लॉक") + .9); c.save(); c.translate(x, y); c.rotate(20 * math.sin((t - st) * 5) * (1 - out(t, A(2, "लॉक") - .1, .2)) + jam)
        [c.drawCircle(0, 0, R, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=w_, Color4f=C(q))) for w_, q in ((74, "#0d0f15"), (48, "#2b303c"), (14, "#3c4352"))]; [(c.save(), c.rotate(g), c.drawRoundRect(skia.Rect.MakeXYWH(60, -36, R - 80, 72), 20, 20, P(AntiAlias=True, Color4f=C("#232732"))), c.restore()) for g in (0, 180, 90)]; c.drawRoundRect(skia.Rect.MakeXYWH(-120, -100, 240, 200), 60, 60, P(AntiAlias=True, Color4f=C("#2b303c"))); c.restore(); s = spring(t, A(2, "लॉक") - .04, 2.1, .5)
        if s > .02: c.save(); c.translate(x, y); c.scale(s * 1.25, s * 1.25); c.drawArc(skia.Rect.MakeXYWH(-52, -130, 104, 130), 180, 180, False, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=26, Color4f=C("#d8dee8"))); [c.drawLine(q, -68, q, -20, P(Color4f=C("#d8dee8"), StrokeWidth=26)) for q in (-52, 52)]; rrect(c, -92, -40, 184, 146, 24, "#ffc23a", 1, .5); c.drawCircle(0, 24, 20, P(AntiAlias=True, Color4f=C("#4a3208"))); rrect(c, -8, 28, 16, 46, 6, "#4a3208", 1, 0); c.restore()
    if t < st - .12: view(c, button, (540, 500, 1.0 + .07 * (t - T2))); cross(c, 540, PY + 500, 250, spring(t, A(2, "मत") - .04, 2.1, .45))
    else: view(c, wheel)
    head(c, t, 0, "ENGINE chalu rehne do", T2 + .05, col="#ffffff"); speed(c, t); caps(c, t); note(c, SMALL)
def pump(c, t):
    frame_(c); u = press(t); pr = A(3, "प्रेशर"); view(c, lambda c: clip3d(c, "pedals", 10, u, t), cams(t, [(0, 540, 520, 1.12), (A(3, "कई") - .1, 540, 520, 1.04)])); head(c, t, 1, "Brake PUMP karo", T3 + .03, col="#3a8bff"); g = out(t, pr - .1, .3)
    if g > 0: [c.drawLine(880, PY + 620 - 60 * i - 40 * ((t * 1.5) % 1), 880, PY + 560 - 60 * i - 40 * ((t * 1.5) % 1), P(AntiAlias=True, Color4f=C("#3ae08a", g * (1 - i * .25)), StrokeWidth=22, StrokeCap=P.kRound_Cap)) for i in range(3)]; poly(c, [(880, PY + 380 - 30 * g), (830, PY + 450 - 30 * g), (930, PY + 450 - 30 * g)], "#3ae08a", g); txt(c, "PRESSURE", 850, PY + 700, 52, "#3ae08a", g)
    speed(c, t); caps(c, t); note(c, SMALL)
def gears(c, t):
    frame_(c); eng = A(4, "अब"); u = (10 * inout(t, G3 - .28, .42) + 11 * inout(t, G2 - .34, .55)) / 21
    if t < eng - .1:
        view(c, lambda c: clip3d(c, "gear", 22, u, t, 42), cams(t, [(0, 540, 500, 1.10), (A(4, "चौथे") - .2, 540, 500, 1.0), (G2 + .2, 500, 560, 1.12)])); n = "4" if t < G3 else "3" if t < G2 else "2"; k = spring(t, {"4": A(4, "चौथे"), "3": G3, "2": G2}[n] - .03, 2., .5); c.save(); c.translate(900, PY + 170); c.scale(max(.01, k), max(.01, k)); rrect(c, -95, -105, 190, 210, 36, "#0b1020", .9, 0); txt(c, n, 0, 0, 170, "#ffd23a"); c.restore()
    else: view(c, lambda c: ahead(c, t), (540, 470, 1.08))
    head(c, t, 2, "GEAR neeche, ek-ek karke", T4 + .03, col="#3a8bff"); speed(c, t); caps(c, t); note(c, "clutch dabao, ek gear neeche, clutch aaram se chhodo" if t < eng else "chhota gear: engine khud gaadi ko rokta hai")
def spin(c, t):
    """from above: the back wheels lock and the car turns round"""
    u = clamp((t - WHAT) / max(.9, Z(5) - WHAT)); rect(c, 0, 0, 1080, 1000, "#565a66"); rect(c, 0, 0, 170, 1000, "#a8724a"); rect(c, 910, 0, 170, 1000, "#7f9a5c"); [rect(c, x, 0, 10, 1000, "#ecece6") for x in (196, 874)]; off = (t * 620 * (1 - u * .7)) % 220; [rect(c, 533, -220 + i * 220 + off, 14, 120, "#ffe278") for i in range(6)]; [rrect(c, 890, -80 + i * 80 + off % 80, 44, 64, 8, "#f6f4ec" if (i + int((t * 620 * (1 - u * .7)) // 80)) % 2 else "#22232a", 1, 0) for i in range(14)]
    ang = -250 * inout(u, .22, .78); x, y = 380 + 190 * inout(u, .2, .8), 620 - 120 * u; R = lambda px, py, a: (px * math.cos(a) - py * math.sin(a), px * math.sin(a) + py * math.cos(a))
    for s in (-1, 1): p = skia.Path(); pts = []; [pts.append((380 + 190 * inout(v, .2, .8) + R(s * 62, 120, math.radians(-250 * inout(v, .22, .78)))[0], 620 - 120 * v + R(s * 62, 120, math.radians(-250 * inout(v, .22, .78)))[1] + 420 * (u - v))) for v in [u * i / 30 for i in range(31)]]; p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; c.drawPath(p, P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=26, Color4f=C("#1b1c22", .75), StrokeJoin=P.kRound_Join))
    c.save(); c.translate(x, y); c.rotate(ang); rrect(c, -92, -170, 184, 350, 50, "#000000", .28, 0); [rrect(c, sx * 84 - 16, sy, 32, 74, 10, "#0d0e13", 1, 0) for sx in (-1, 1) for sy in (-130, 76)]; rrect(c, -88, -182, 176, 350, 50, "#d8402c", 1, 0); rrect(c, -70, -96, 140, 60, 18, "#223048", 1, 0); rrect(c, -66, -30, 132, 110, 16, "#b8321f", 1, 0); rrect(c, -64, 88, 128, 40, 14, "#223048", 1, 0); [rrect(c, sx * 62 - 18, -184, 36, 16, 7, "#fff6d8", 1, 0) for sx in (-1, 1)]; [rrect(c, sx * 62 - 18, 154, 36, 14, 6, "#ff3a2a", 1, 0) for sx in (-1, 1)]; c.restore()
def hand(c, t):
    frame_(c); no = A(5, "झटके"); nn = A(5, "नहीं")
    if t >= WHAT - .12: view(c, lambda c: spin(c, t)); red(c, .16 * out(t, A(5, "घूम") - .1, .2)); head(c, t, 0, "jhatka = pehiye JAAM", WHAT - .1, col="#ff8a7a")
    else:
        if t < SLOW - .15: u = 10 / 11 * out(t, no - .05, .13) * (1 - inout(t, nn + .25, .35))
        else: w = clamp((t - SLOW) / max(.6, WHAT - SLOW)); u = (1 + 2 * (math.floor(w * 4) + inout(w * 4 % 1, 0, .7))) / 11 if w < 1 else 9 / 11
        view(c, lambda c: clip3d(c, "hand", 12, u, t), cams(t, [(0, 540, 520, 1.03), (no - .1, 540, 470, 1.14), (SLOW - .1, 540, 500, 1.06)])); cross(c, 540, PY + 480, 190, spring(t, nn - .04, 2.1, .45) * (1 - out(t, SLOW - .25, .12))); tick(c, 860, PY + 200, 92 * spring(t, SLOW + .1, 2., .5), 1.) if t > SLOW + .1 else None; head(c, t, 3, "HANDBRAKE, dheere-dheere", T5 + .03, WHAT - .15, col="#3a8bff")
    speed(c, t); caps(c, t); note(c, "gaadi phisle toh handbrake thoda chhodo" if t > SLOW else SMALL)
def away(c, t):
    frame_(c); hz, kh = A(6, "हैज़र्ड"), A(6, "और"); hn = A(6, "हॉर्न")
    if hz - .1 <= t < kh - .05: view(c, lambda c: clip3d(c, "hazard", 2, float((t - hz) % .5 < .28 and t > hz + .12), t), (540, 500, 1.04 + .05 * (t - hz)))
    else: view(c, lambda c: ahead(c, t, t > hz, 1. if t < hz else 0.), (540, 470, 1.04))
    tick(c, 540, PY + 300, 130 * spring(t, STOP, 2., .5), 1.) if t > STOP else None; head(c, t, 4, "HORN + HAZARD", T6 + .03, EMPTY - .15, col="#3a8bff"); head(c, t, 5, "KHAALI jagah ki taraf", EMPTY - .1, STOP, col="#3a8bff"); head(c, t, 0, "RUK GAYI!", STOP, col="#3ae08a"); speed(c, t); caps(c, t); note(c, "rukne ke baad gaadi mat chalao, mechanic ko bulao" if t > STOP else SMALL)
def keep(c, t):
    frame_(c); view(c, lambda c: ahead(c, t, True), (540, 470, 1.04 + .02 * (t - T7))); c.drawPaint(P(Color4f=C("#0b1020", .66 * out(t, T7, .3)))); k, h, v = A(7, "पंप"), A(7, "हैंडब्रेक"), A(7, "और")
    yaad(c, t, [("pehle", "PUMP, phir GEAR neeche", min(k, T7 + .8), "#1f5fc0"), ("handbrake", "DHEERE-DHEERE", h, "#1f8a4a"), ("dhalaan par gaadi", "kabhi NEUTRAL nahi", h + .75, "#c8281c")], T7 + .02, y=860); s = spring(t, v, 2., .5); plate(c, 540, 1560, "ye video", "us DOST ko BHEJO", s * (1 + .018 * math.sin((t - v) * 5)), "#ffd23a", "#2a1408", 88, -1.5)
SC = [(0, "cut", hook), (T2, "cut", engine), (T3, "cut", pump), (T4, "cut", gears), (T5, "cut", hand), (T6, "cut", away), (T7, "cut", keep)]
if __name__ == "__main__": run(SC)
