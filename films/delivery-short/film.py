"""Aapne doodh mangaya... aur company ko 79 rupaye ka nuksaan!  A(line, word) is when that spoken word starts.
python3 film.py OUT.mp4 [--audio audio/mix.wav] [--jobs 4]      python3 film.py OUT.jpg --still 1.2,3.4"""
import script, sys, pathlib
sys.path.insert(1, str(pathlib.Path(__file__).resolve().parent.parent / "upi-long"))
from tall import *
PLATE = (lambda f: skia.Image.open(str(f)) if f.exists() else None)(HERE / "cinema/00000.png")
BAG = (515, 1560)                                # where the coins come out, on the picture
def leak(c, t):
    """coins that roll out of the bag, towards us, and fall flat"""
    R = random.Random(5); L_ = []
    for i in range(44): a, v, t0, sp = R.uniform(-1, 1), R.uniform(.35, 1.), i * .125 - 1.0, R.choice((-1, 1)); L_.append((a, v, t - t0, sp, i))
    for a, v, k, sp, i in sorted(L_, key=lambda q: q[1]):
        if k <= 0: continue
        e = 1 - math.exp(-k * 1.35); y = BAG[1] + 40 + 420 * v * e; x = BAG[0] + a * (150 + 560 * v) * e; z = 92 + 120 * v * e; hop = abs(math.sin(k * 7)) * 46 * math.exp(-k * 2.2); flat = clamp((k - 1.25) / .35); r = math.degrees(a * 620 * v * e / max(30, z * .45)) * 1.0; c.drawOval(skia.Rect.MakeXYWH(x - z * .5, y + z * .30, z, z * .26), P(AntiAlias=True, Color4f=skia.Color4f(.10, .03, .02, .42), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 9)))
        c.save(); c.translate(x, y - hop + z * .28 * flat); c.scale(1, 1 - .62 * flat); obj(c, loop("rupee", 24, k * .9 * (1 - flat) + i * .13 if flat < 1 else 0.), 0, 0, z, rot=r * (1 - flat), sh=0); c.restore()
def topdark(c, h=980, a=.88): c.drawRect(skia.Rect.MakeXYWH(-60, -60, W + 120, h + 60), P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [skia.Color4f(.05, .02, .05, a).toColor(), skia.Color4f(.05, .02, .05, a * .8).toColor(), 0], [0, .58, 1])))
def hook(c, t):
    """everything can be read in the very first picture"""
    w = "party"; c.save(); [shake(c, t, q, 9) for q in (.0, .55, 1.15, 1.8, 2.5)]; k_ = 1.02 + .012 * t; c.translate(540, 1300); c.scale(k_, k_); c.translate(-540, -1300); (c.drawImageRect(PLATE, skia.Rect.MakeWH(W, H), SAMP) if PLATE else back(c, w, t)); leak(c, t); c.restore(); topdark(c); h = A(1, "सेवेंटी"); k = 1 + .09 * math.exp(-max(0, t - h) * 6) * (t > h); big(c, w, t, [("Aapne DOODH mangaya...", -2)], 540, 145, 100, maxw=960); c.save(); c.translate(540, 420); c.scale(k, k); c.translate(-540, -420); big(c, w, t, [("company ko", -2)], 540, 270, 108); big(c, w, t, [("₹79", -2)], 540, 475, 262, lit=True, col=("#ffe04a", "#ffc02a")); big(c, w, t, [("ka NUKSAAN!", -2)], 540, 690, 160, lit=True); c.restore()
def split(c, t):
    """drawn to scale: 390 = 318 + 72"""
    w = "blue"; back(c, w, t); t0, a, k, h = CUT(2), A(2, "तीन"), A(2, "सामान"), A(2, "बहत्तर"); T_, B = 640, 1640; q = (B - T_) / 390.; g = out(t, a - .15, .5); u = inout(t, k, .6); y1 = B - 72 * q; item(c, "order", 300, 1140, 900, t, t0 - .05, rot=-3); rrect(c, 640, y1 - 318 * q * g - 14 * u, 330, 318 * q * g, 30, "#8a94c0" if u > .5 else "#ffd98a", 1, .33, "#5a628a" if u > .5 else "#e8a83a"); rrect(c, 640, y1 + 14 * u, 330, 72 * q * g, 26, "#7dffb0" if t > h - .05 else "#ffd98a", 1, .33, "#1f9a5a" if t > h - .05 else "#e8a83a")
    if u > .3: txt(c, "saamaan", 805, 980, 72, BUTTER, u, f=5); txt(c, "₹318", 805, 1080, 116, BUTTER, u)
    if t > h - .05: txt(c, "₹72", 805, y1 + 14 + 36 * q, 128, "#06301c", 1, spring(t, h - .05, 2, .5))
    z = k - .06; big(c, w, t, [("Aapne diye", A(2))], 540, 175, 116, t1=z); big(c, w, t, [("₹390", a)], 540, 400, 240, t1=z, lit=True); big(c, w, t, [("Company ke paas", A(2, "कंपनी"))], 540, 175, 112); big(c, w, t, [("bache", A(2, "बचे"))], (330 if t > h - .1 else 540), 390, 150); big(c, w, t, [("₹72", h)], 770, 390, 190, lit=True, maxw=380)
def cost(c, t):
    w = "slate"; back(c, w, t); t0, h = CUT(3), A(3, "एक", 2); K = [("Dark store", "darkstore", "#3a4a6a", "#0e1626"), ("Packing", "grocerybag", "#e8a03a", "#8a4a08"), ("Rider", "helmet", "#2a9a76", "#0a4030"), ("Vigyapan", "billboard", "#e0483a", "#6a120a"), ("Office", "laptop", "#7a4ac0", "#2a1258")]; q0 = t0 + .10; gap = max(.16, (h - .35 - q0) / 5); H_ = 1360 / 5
    for i, (s_, o, a, b) in enumerate(K):
        q = q0 + i * gap; u = out(t, q, .28)
        if u <= 0: continue
        y = 330 + i * H_; c.save(); c.translate((1 - u) * W * (1 if i % 2 else -1), 0); rrect(c, -40, y, W + 80, H_ + 3, 0, a, 1, 0, b); obj(c, o, 190 if i % 2 else 890, y + H_ / 2, 250, rot=2 * math.sin(t * 2 + i), sh=.35); left(c, s_, 360 if i % 2 else 80, y + H_ / 2 + 38, 112, BUTTER, f=8); c.restore()
    big(c, w, t, [("Ek order ka", A(3, "एक")), ("KHARCHA?", A(3, "ख़र्चा"))], 540, 170, 120, t1=h - .06, lit=True, maxw=980); v = inout(t, h - .15, .3); c.drawRect(skia.Rect.MakeWH(W, H), P(Color4f=skia.Color4f(.04, .02, .07, .80 * v))); c.save(); shake(c, t, h + .22, 20); big(c, "party", t, [("₹151!", h)], 540, 860, 400, lit=True, maxw=980); c.restore(); chip(c, 540, 1130, "Zepto, 2025-26 ka ausat (IPO papers)", spring(t, h + .30, 2, .6), "#2a1c50", "#e6defc", 48)
def why(c, t): w = "lemon"; back(c, w, t); burst(c, t, "#fff2c0", 540, 1150, a=.2); t0, h = CUT(4), A(4, "क्यों"); item(c, "scooter", 540, 1230, 900, t, t0 - .05); z = h - .06; big(c, w, t, [("Phir bhi", A(4))], 540, 260, 180, t1=z); big(c, w, t, [("KHUSH hai!", A(4, "ख़ुश"))], 540, 470, 210, t1=z, lit=True); big(c, w, t, [("KYUN?", h)], 540, 400, 360, lit=True)
def habit(c, t):
    w = "party"; back(c, w, t); t0, h, k = CUT(5), A(5, "वो", 2), A(5, "आदत"); z = h - .06; g = inout(t, h - .12, .42)
    if g < 1: c.save(); c.translate(-W * g, 0); item(c, "milk", 540, 1180, 900, t, t0 - .05, rot=3); cross(c, 540, 1180, 260, spring(t, A(5, "नहीं") - .03, 2.1, .45)); c.restore()
    if g > 0: c.save(); c.translate(W * (1 - g), 0); u = inout(t, k - .1, .9); obj(c, "shop", 540 + 6 * math.sin(t * 43) * (u > .9), mix(1640, 1370, u), 620, rot=6 * math.sin(t * 3) * (1 - u), sh=.4); item(c, "magnet", 540, 960, 660, t, h - .05, sway=2, g=False); c.restore()
    big(c, w, t, [("Wo DOODH", A(5, "वो"))], 540, 240, 190, t1=z); big(c, w, t, [("nahi bech rahi", A(5, "नहीं"))], 540, 440, 140, t1=z); big(c, w, t, [("Wo aapki", h)], 540, 145, 112); big(c, w, t, [("AADAT", k)], 540, 345, 240, lit=True); big(c, w, t, [("khareed rahi hai!", A(5, "ख़रीद"))], 540, 560, 120)
def ads(c, t):
    t0, h, k = CUT(6), A(6, "ऐप"), A(6, "जिसने"); z = h - .06
    if t < z: w = "mint"; back(c, w, t); item(c, "dhaniya", 540, 1180, 1050, t, t0 - .05, sway=3, g=False); big(c, w, t, [("Ab DHANIYA bhi", A(6))], 540, 240, 140, lit=True); big(c, w, t, [("ONLINE!", A(6, "ऑनलाइन"))], 540, 440, 230); return
    w = "alarm"; back(c, w, t); item(c, "shop", 540, 1180, 1240, t, h - .1, rot=0, sway=.4); q = clamp((t - A(6, "सबसे")) * 4); K_ = 1240 / 1020.; (c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(540 - 196 * K_, 1180 - 314 * K_, 392 * K_, 246 * K_), 36, 36), P(AntiAlias=True, Style=P.kStroke_Style, StrokeWidth=17 + 5 * math.sin(t * 9), Color4f=C("#ffe04a", q))) if q > 0 else None); big(c, w, t, [("App KHOLO,", h)], 540, 165, 120, t1=k - .06); big(c, w, t, [("sabse UPAR", A(6, "सबसे")), ("kaun?", A(6, "कौन"))], 540, 360, 170, t1=k - .06, lit=True); big(c, w, t, [("Jisne", k)], 540, 190, 130); big(c, w, t, [("PAISE diye!", A(6, "पैसे"))], 540, 380, 190, lit=True); flow(c, t, A(6, "पैसे") - .05, (120, 1800), (540, 940), 8, 260, .10, 150, .6)
def cash(c, t):
    w = "night"; back(c, w, t); glow_spot(c, 540, 1200, 760, "#ffb14a", .20); t0, h, e = CUT(7), A(7, "सोलह"), A(7, "करोड़"); item(c, "billboard", 540, 1200, 960, t, t0 - .05, sway=.4); big(c, w, t, [("Sirf ADS se,", A(7))], 540, 190, 140); sml(c, w, t, [("ek saal mein", A(7, "एक"))], 540, 320, 96)
    if t > h - .05: v = 1636 * out(t, h - .05, max(.6, e - h)); txt(c, f"₹{int(round(v)):,}", 540, 480, 246, "#ffe08a", 1, 1 + .06 * math.exp(-max(0, t - e) * 7) * (t > e))
    big(c, w, t, [("CRORE!", e)], 540, 715, 170, lit=True)
def ask(c, t):
    w = "lemon"; t0, h, k = CUT(8), A(8, "पचास"), A(8, "तब"); back(c, w, t); burst(c, t, "#fff2c0", 540, 1150, a=.2); z = A(8, "हर") - .06; item(c, "scooter", 540, 1130, 860, t, t0 - .02); plate(c, 640, 1370, "har delivery par", "₹50", spring(t, h - .04, 2, .45), RED, BUTTER, 130, 5); big(c, w, t, [("Ab BATAO:", A(8))], 540, 300, 190, t1=z); big(c, w, t, [("Har delivery par", A(8, "हर"))], 540, 200, 120, t1=k - .06); big(c, w, t, [("₹50 lage...", h)], 540, 400, 200, t1=k - .06, lit=True); big(c, w, t, [("tab bhi", k)], 540, 210, 160); big(c, w, t, [("MANGAOGE?", A(8, "मँगाओगे"))], 540, 420, 210, lit=True); chip(c, 540, 1620, "Comment mein batao", spring(t, Z(8) + .10, 2, .5), PLUM, BUTTER, 64)
SC = [(0, "cut", hook), (CUT(2), "zoom", split), (CUT(3), "up", cost), (CUT(4), "zoom", why), (CUT(5), "left", habit), (CUT(6), "zoom", ads), (CUT(7), "up", cash), (CUT(8), "grow", ask)]
SC = pushed(SC, (hook,))
if __name__ == "__main__": run(SC)
