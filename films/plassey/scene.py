"""The film: one moving camera over a wall of real paintings and the 1757 battle map. All hits land on words."""
import json, pathlib
from parts import *
from engine import Film, BigText, Stamp, PenMark
import script

HERE = pathlib.Path(__file__).parent


def timing():
    p = HERE / "audio/words.json"
    if p.exists(): return json.loads(p.read_text())
    t, w = .15, {}                                              # rough guess until the voice is recorded
    for i in script.RAW:
        w[str(i)] = []
        for _ in script.words(i): w[str(i)].append([round(t, 3), round(t + .32, 3)]); t += .34
        t += .3
    return {"words": w, "duration": t + 1}


def chunks(tm):
    out = []
    for i in script.RAW:
        ws = script.words(i); ts = tm["words"][str(i)]
        for c in range(ws[-1][3] + 1):
            k = [j for j in range(len(ws)) if ws[j][3] == c]; vis = [(ws[j][1], ts[j][0], ws[j][2]) for j in k if ws[j][1] != "~"]
            if vis: out.append({"words": vis, "t0": ts[k[0]][0], "t1": ts[k[-1]][1] + .5})
            else: out[-1]["t1"] = ts[k[-1]][1] + .5
    for a, b in zip(out, out[1:]): a["t1"] = min(a["t1"], b["t0"] - .06)
    out[-1]["t1"] = tm["duration"]
    return out


def build():
    tm = timing(); W = lambda l, j: tm["words"][str(l)][j][0]; E = lambda l: tm["words"][str(l)][-1][1]; D = tm["duration"]
    f = Film(D, 30, "wall"); f.fade_in = f.fade_out = 0; f.look.update(vignette=.34, grain=.016, glow=.16, curve=.18, grade=(1.12, 1.07, 1.0), board="cork_dark.png"); f.board.texture = "cork_dark.png"
    add = f.add

    def hold(t0, t1, x, y, z, dx=0, dy=0, k=1.05, rot=0):       # arrive, then keep drifting so nothing is ever a still
        f.cam(t0, x, y, z, rot); f.cam(t1, x + dx, y + dy, z * k, rot * .4)

    # ---- 1-4  the two armies, to scale
    jeet = W(3, 3); kaise = W(4, 0); saud = W(4, 6)
    grey = lambda t: ease_in_out(ramp(t, jeet, .7))
    INKR = (150, 26, 18); add(Sheet(-300, 300, 7400, 17500, "calcutta", .5))
    add(Army("nawab", 0, -1500, 25, 500, 150, -1.2, .75, 1.45, rgb=(196, 96, 20), stand=grey)); add(Cut("elephant", 0, -2700, 2300, -.35, grey=grey))
    add(BigText("50,000", 0, -5250, 1250, W(1, 2) - .1, hit=1.0, rgb=INKR, shadow=False, t_out=W(3, 0)))
    add(Army("company", 0, 3080, 10, 30, 150, W(2, 1) - .3, W(2, 1) + .25, 1.45, rgb=(206, 36, 28), seed=5)); add(Cut("trio", 0, 2720, 1500, W(2, 0) + .1))
    add(BigText("3,000", 0, 1020, 1000, W(2, 3) - .08, hit=1.0, rgb=INKR, shadow=False, t_out=jeet - .1))
    add(Stamp("JEET GAYE!", 0, 1050, 760, -7, jeet, rgb=(196, 20, 16), t_out=saud - .5)); f.cue("boom", jeet, 1)
    hold(0, E(1) - .05, 0, -3000, .98, 0, 160, 1.07); hold(W(2, 0) + .35, E(2) + .05, 0, 2300, 1.18, 0, 60, 1.05)
    hold(W(3, 1) + .1, W(3, 7), 0, 1250, .56, 0, 60, 1.04); f.cam(W(4, 0) + .1, 0, 1900, .92, 1.2); f.cam(saud - .55, 0, 2050, 1.04, 0)
    add(Bar("SIRF 1 DIN", 0, 4150, 420, W(3, 8), t_out=saud - .5))
    add(Sheet(5900, 500, 4300, 8000, "calcutta", .45, -2)); hold(saud + .05, E(4), 5900, 700, 1.08, 0, 0, 1.12); add(Bar("SAUDA", 5900, -1750, 960, saud, sub="ASLI JUNG"))

    # ---- 5-6  Bengal and its Nawab
    X = 10600; add(Picture("siraj", X, 0, 3900))
    add(BigText("1757", X, -1250, 1250, W(5, 1), hit=1.0, rgb=CREAM, t_out=W(6, 2) - .3)); add(Bar("BENGAL", X, -1000, 620, W(5, 4), t_out=W(6, 2) - .3))
    hold(W(5, 0) + .15, W(6, 1), X, 150, 1.0, 0, -80, 1.10); nb = W(6, 3)
    add(Cut("siraj", X + 143, 1750, 2350, nb - .05, frm=(X + 143, 1180, 1429), t_out=W(7, 1))); add(Bar("SIRAJ-UD-DAULAH", X + 60, -1330, 430, nb + .15, sub="NAWAB OF BENGAL", t_out=W(7, 1)))
    hold(nb + .15, W(6, 6), X + 60, 800, 1.32, 40, 0, 1.08)
    co = W(6, 8); F = 17000; add(Sheet(F, 300, 7600, 8400, "calcutta", .45, 1)); add(Picture("fleet", F, -200, 5200)); add(Bar("EAST INDIA COMPANY", F, -1650, 430, W(6, 11), sub="LONDON, 1600"))
    hold(co - .1, E(6), F - 120, 200, 1.0, 240, 0, 1.08)

    # ---- 7-8  the deal
    G = 17000; add(Sheet(G, 6500, 7000, 8600, "calcutta", .6)); cl = W(7, 3); kh = W(7, 14); mj = W(8, 2)
    add(Cut("clive", G - 1080, 8050, 3450, cl - .1)); add(Bar("ROBERT CLIVE", G - 1000, 3960, 470, cl + .15, sub="COMPANY KA AFSAR", t_out=W(7, 11)))
    add(Cut("jafar", G + 1060, 8050, 3300, W(7, 11) - .05, grey=lambda t: 1 - ramp(t, kh, .4))); add(Bar("MIR JAFAR", G + 760, 3960, 620, mj, sub="NAWAB KA SENAPATI"))
    hold(cl - .15, W(7, 8), G - 900, 6450, 1.22, 60, 60, 1.05); hold(W(7, 11), W(8, 0), G, 6550, .98, 0, 0, 1.05); hold(mj - .05, E(8) - 2.0 if False else W(8, 4), G + 760, 6350, 1.2, 0, 0, 1.08)
    add(Sheet(G, 11900, 5200, 6400, "plan", .35, -1)); add(Picture("treaty", G, 11500, 3500)); hold(W(8, 5) + .1, E(8) + .05, G, 11900, 1.08, 0, -40, 1.12)
    add(Bar("KHUFIYA SAMJHAUTA", G, 9250, 440, W(8, 5) + .1, sub="1757")); add(Stamp("GADDI", G + 500, 12700, 620, -9, W(8, 8)))

    # ---- 9-11  the battlefield, on the real map
    M = (8600, 12200); mw, mh = 4400, 4400 * 2698 / 1709; add(Picture("plan", *M, mw)); at = lambda px, py: (M[0] + ((px/1500 - .02)/.89 - .5)*mw, M[1] + ((py/2464 - .08)/.855 - .5)*mh)
    dx, dy = at(380, 398); add(PenMark("highlight", dx, dy, 1350, 0, W(9, 0), .5, 190)); r0 = W(9, 6); flash = [r0 - .05, W(9, 9)]
    hold(W(9, 0) + .05, W(9, 3), dx + 250, dy + 900, 1.42, 0, 60, 1.05); px, py = at(800, 1250); hold(W(9, 5), E(9), px, py - 200, 1.2, 160, 60, 1.10)
    add(Rain(r0 - .3, W(11, 5), flash)); [f.cue("boom", t + .08, .8) for t in flash]
    gx, gy = at(1080, 900); add(Bar("BAROOD GEELA", gx - 620, gy - 100, 400, W(9, 12), sub="NAWAB KI TOPEIN CHUP", t_out=W(10, 2) - .2))
    pg = W(10, 4); fl = W(11, 5) + .1; add(Cut("siraj", px - 900, py + 700, 1900, W(10, 2), flip=True, t_out=fl - .4)); add(Cut("jafar", px + 900, py + 720, 2700, W(10, 5), t_out=fl - .4))
    add(Cut("turban", px + 200, py + 860, 520, pg + .1, frm=(px - 700, py - 700, 330), dur=.9, t_out=fl - .4, z=33)); hold(W(10, 1), W(11, 3), px, py - 250, 1.15, 0, 0, 1.12)
    jx, jy = at(955, 1590); kr = W(11, 10); hold(fl + .35, E(11) + .1, jx - 60, jy + 250, 1.95, 40, 0, 1.10); add(PenMark("ellipse", jx - 40, jy - 60, 1080, 620, fl + .3, .7, 30)); add(Stamp("KHADA RAHA", jx - 60, jy - 760, 300, -5, kr))

    # ---- 12  the end of the Nawab
    B = 1300; add(Sheet(B, 11300, 7000, 6600, "plan", .3, -1)); add(Picture("hardy", B, 11200, 5600)); kt = W(12, 3); hold(W(12, 0) + .1, W(12, 4), B - 700, 11500, 1.1, 900, 0, 1.05); f.cue("impact", kt, 1)
    mr = W(12, 8); add(Sheet(B, 16600, 4600, 4600, "calcutta", .4, 2)); add(Cut("siraj", B - 60, 17700, 3000, -1, grey=lambda t: ramp(t, mr, .35), lean=lambda t: -13 * ease_in_out(ramp(t, mr, .5))))
    hold(W(12, 7) - .1, W(12, 10), B, 16900, 1.12, 0, 0, 1.1); add(PenMark("strike", B, 16300, 3300, 900, mr, .28, 90, rgb=(196, 20, 16))); f.cue("boom", W(12, 8), .9)
    H = (1300, 23500); add(Picture("hayman", *H, 8400)); gd = W(12, 11); nn = W(12, 13); f.cam(gd + .05, H[0] - 700, H[1] + 100, 1.12); f.cam(nn, H[0] + 900, H[1] + 150, 1.16); f.cam(E(12) + .05, H[0] + 1250, H[1] + 200, 1.36); add(Bar("NAYA NAWAB", H[0] + 1200, H[1] - 1500, 480, nn))

    # ---- 13  the treasure
    K = 9300; add(Sheet(K, 23300, 5200, 8400, "calcutta", .4, 1)); add(Picture("penny", K, 22700, 3900)); kz = W(13, 5); add(CoinRain(K, 26000, 4600, kz - .15, E(13) + .5)); add(Bar("BENGAL KA KHAZANA", K, 20500, 440, kz)); hold(W(13, 0) + .3, E(13) + .1, K, 23300, 1.02, 0, 160, 1.09); f.cue("riser", kz - .9, .5, dur=.9)

    # ---- 14  used, then thrown away
    Q = 15800; ut = W(14, 11); add(Sheet(Q, 23200, 5600, 8200, "calcutta", .3, 1)); p = add(Picture("mirjafar", Q, 23000, 3700)); p.fall = (ut, .95); add(Bar("1760", Q, 21700, 1120, ut + .1, sub="GADDI SE BAHAR")).z = 4
    hold(W(14, 2), ut, Q, 23300, .98, 0, -60, 1.14); f.cam(ut + .35, Q, 23000, 1.06); f.cam(E(14) + .1, Q, 23000, 1.10); f.cue("impact", ut + .02, 1); f.shake(ut, 22, .5)

    # ---- 15  the name that became a word
    Z = 31500; gr = W(15, 5); nm = W(15, 10); add(Sheet(Q, Z, 5400, 8200, "calcutta", .5)); add(Cut("jafar", Q, Z + 1900, 4080, W(15, 1))); add(Stamp("GADDAR", Q, Z - 120, 1000, -9, gr, rgb=(206, 18, 14))); f.cue("boom", gr, 1); f.cue("boom", nm, 1)
    add(BigText("MIR JAFAR", Q, Z - 2330, 900, nm, hit=1.0, rgb=INKR, shadow=False)); hold(W(15, 1), gr + .2, Q, Z, .96, 0, 0, 1.03); f.cam(D, Q, Z - 60, 1.10)

    # ---- the coin that ties it together: rolls ahead of the camera, passes from hand to hand
    ha, hb = (G - 195, 6220), (G + 520, 6560)
    add(Coin([(saud - .9, 900, 3300, 150), (saud - .5, 2400, 1900, 260), (saud, 5900, 1050, 760), (E(4), 5900, 1100, 800), (W(5, 0) + .1, X - 900, 2500, 170), (W(5, 4), X - 1250, 2450, 170), (W(6, 1), X - 1250, 2450, 170), (nb + .3, X - 900, 2050, 170), (W(6, 6), X - 900, 2050, 170), (co, F - 900, 1500, 200), (E(6), F + 500, 1500, 200),
              (cl + .1, *ha, 190), (kh - .25, *ha, 190), (kh + .02, (ha[0]+hb[0])/2, 5750, 230), (kh + .28, *hb, 190), (W(8, 4), *hb, 190), (W(8, 5) + .1, G - 1000, 13200, 220), (E(8), G - 900, 13250, 220)], t_out=E(8) + .05))
    add(Coin([(E(13) + .1, K + 900, 25000, 170), (W(14, 2), Q - 1100, 25900, 190), (ut, Q - 1100, 25900, 190), (ut + .8, Q + 1200, 25500, 190), (W(15, 1), Q + 900, Z + 2000, 220), (D, Q + 1000, Z + 2000, 220)]))
    add(Dust())
    return f, chunks(tm)
