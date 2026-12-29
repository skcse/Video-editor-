"""Flat pictures for the 3D objects: a made-up grocery app, packets, a billboard. python3 screens.py -> img/"""
import pathlib, sys, skia, importlib.util
HERE = pathlib.Path(__file__).resolve().parent
q = importlib.util.spec_from_file_location("scrU", HERE.parent / "upi-long/screens.py"); src = open(q.origin).read().split('phone("pay"')[0].replace('HERE = pathlib.Path(__file__).resolve().parent', f'HERE = pathlib.Path("{HERE}")').replace('"9:41"', '"11:00"'); exec(src)
def tile(c, x, y, w, h, name, price, col, ad=False, z=54):
    rr(c, x, y, w, h, 44, "#ffffff"); rr(c, x + 24, y + 24, w - 48, h * .50, 34, col); put(c, name, x + w/2, y + 24 + h * .30, z * 1.15, "#1c1030"); put(c, price, x + w/2, y + h * .74, z, "#1c1030"); rr(c, x + w/2 - 90, y + h * .81, 180, 66, 33, "#1f8a4a"); put(c, "ADD", x + w/2, y + h * .81 + 49, 44, "#ffffff")
    if ad: rr(c, x + w - 150, y + 14, 130, 64, 20, "#ffc83a"); put(c, "AD", x + w - 85, y + 62, 48, "#1c1030")
def shop(c, W, H):
    rr(c, 60, 150, W - 120, 120, 60, "#ffffff"); put(c, "chips dhoondho...", W/2 - 60, 232, 56, "#8a7a98", F5); tile(c, 60, 320, W - 120, 560, "CRUNCHY CHIPS", "₹50", "#ff9a4a", True, 76); [tile(c, 60 + (i % 2) * 400, 920 + (i // 2) * 440, 380, 410, a, b, col) for i, (a, b, col) in enumerate((("MASALA", "₹20", "#ffd98a"), ("ALOO", "₹20", "#a8dcc0"), ("BANANA", "₹40", "#ffe08a"), ("NACHOS", "₹60", "#ff9ac0")))]
def order(c, W, H):
    put(c, "ORDER HO GAYA!", W/2, 290, 92, "#ffffff"); rr(c, 60, 360, W - 120, 1020, 60, "#ffffff"); [(put(c, a, 260, 490 + i * 150, 68, "#1c1030", F5), put(c, b, 690, 490 + i * 150, 68, "#1c1030")) for i, (a, b) in enumerate((("Doodh", "₹70"), ("Bread", "₹60"), ("Ande", "₹110"), ("Chips", "₹150")))]; rr(c, 120, 1010, W - 240, 6, 3, "#d8c8e0"); put(c, "TOTAL", 260, 1130, 76, "#1c1030"); put(c, "₹390", 640, 1140, 130, "#d3202f"); put(c, "Delivery: FREE", W/2, 1290, 66, "#1f8a4a"); rr(c, 60, 1480, W - 120, 210, 105, "#ffc83a"); put(c, "AA RAHA HAI...", W/2, 1622, 92, "#1c1030")
phone("shop", ("#5a1a8a", "#8a2ab0", "#c04ad0"), shop); phone("order", ("#0f7a3a", "#1f9a4e", "#3ac070"), order)
def packet(n, w, h, bg, f): s = skia.Surface(w, h); c = s.getCanvas(); c.drawPaint(P(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, h)], [C(q).toColor() for q in bg]))); f(c, w, h); save(s, n)
packet("milk", 700, 900, ("#ffffff", "#e8f4ff"), lambda c, w, h: (rr(c, 0, 520, w, 380, 0, "#2a6ad0"), c.drawCircle(w/2, 520, 190, P(Color4f=C("#2a6ad0"))), put(c, "DOODH", w/2, 300, 146, "#2a6ad0"), put(c, "1 litre", w/2, 700, 96, "#ffffff", F5)))
packet("bread", 1000, 600, ("#ffb84a", "#f08a1a"), lambda c, w, h: (rr(c, 80, 130, w - 160, 340, 60, "#fff6e2"), put(c, "BREAD", w/2, 380, 230, "#a84a0a")))
packet("chips", 700, 900, ("#ff5a3a", "#d3202f"), lambda c, w, h: (c.drawCircle(w/2, 540, 230, P(Color4f=C("#ffd24a"))), c.drawCircle(w/2, 540, 180, P(Color4f=C("#f0b020"))), put(c, "CHIPS", w/2, 240, 200, "#fff6e2"), put(c, "crunchy", w/2, 850, 100, "#fff6e2", F5)))
packet("board", 1600, 800, ("#ff7a3a", "#d3202f"), lambda c, w, h: (put(c, "CHIPS KHAO!", w/2, 400, 230, "#fff6e2"), put(c, "abhi khareedo", w/2, 580, 120, "#ffe08a", F5), rr(c, w - 230, 40, 180, 100, 30, "#ffc83a"), put(c, "AD", w - 140, 115, 80, "#1c1030")))
