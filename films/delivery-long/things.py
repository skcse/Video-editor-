"""Objects for the quick-delivery film, built from code. No real app, shop or brand is shown.
python3 screens.py, then blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
U = load("thingsU", "upi-long/things.py"); U.HERE = HERE          # the UPI film's objects, with this film's pictures
import models as M
from models import *
from models import _new, words
from mathutils import Vector
E = U.E; pic, plane, rr, mesh, rock, glow, UP, BRASS, STEEL, phone = U.pic, U.plane, E.rr, E.mesh, E.rock, E.glow, E.UP, E.BRASS, E.STEEL, U.phone; HERE = pathlib.Path(__file__).resolve().parent
def pouch(p, name, w, h, d, edge, e=.10):
    """a soft sealed packet with a picture on the front"""
    r = empty(p); nx, ny = 28, 36
    for s in (-1, 1):
        vs, fs = [], []
        for j in range(ny + 1):
            for i in range(nx + 1):
                u, v = i / nx * 2 - 1, j / ny * 2 - 1; b = max(0, 1 - abs(u) ** 2.6) ** .55 * max(0, 1 - abs(v) ** 3.2) ** .6; wr = .018 * math.sin(u * 17 + v * 5) * (1 - b) * 2.2 + .012 * math.sin(u * 6 - v * 9); vs.append((u * w/2 * (1 - .045 * b * (1 - v * v)), s * (d * b + .004) + wr * .6, v * h/2 + .012 * math.sin(u * 22) * (abs(v) > .93)))
        for j in range(ny): fs += [((j * (nx+1) + i), (j * (nx+1) + i + 1), ((j+1) * (nx+1) + i + 1), ((j+1) * (nx+1) + i)) for i in range(nx)]
        o = mesh(r, vs, fs, pic(name, e, .22) if s < 0 else gloss(edge, .25, .6), True)
        if s < 0:
            uv = o.data.uv_layers.new()
            for l in o.data.loops: v = o.data.vertices[l.vertex_index].co; uv.data[l.index].uv = (v.x / w + .5, v.z / h + .5)
    [box(r, (0, 0, k * (h/2 + .035)), (w * .99, .025, .10), gloss(edge, .22, .7), .006) for k in (-1, 1)]; return r
def milk(p=None): return pouch(p, "milk", 1.55, 2.0, .34, "#f4f8ff", .16)
def chips(p=None): return pouch(p, "chips", 1.60, 2.06, .40, "#c81e28", .10)
def bread(p=None):
    r = empty(p); pr = [(-.62, 0), (.62, 0), (.64, .10), (.62, .62)] + [(.78 * math.cos(a), .84 + .46 * math.sin(a)) for a in np.linspace(rad(-12), rad(192), 22)] + [(-.62, .62), (-.64, .10)]; o = poly(r, pr, 2.3, rock("#cf8c46", "#b06a30", 1.4), .07, rot=(pi/2, 0, pi/2)); poly(r, [(x * 1.03, y * 1.02 - .01) for x, y in pr], 1.45, gloss("#ffb040", .12, .9), .02, (-.10, 0, 0), (pi/2, 0, pi/2)); plane(r, 1.36, .66, pic("bread", .14, .15), (-.10, -.885, .52), (0, 0, 0)); box(r, (-.10, -.86, .52), (1.44, .04, .74), gloss("#f08a1a", .2, .8), .02); lathe(r, [(.10, 0), (.16, .10), (.30, .34), (.34, .40)], gloss("#ffb040", .12, .9), (1.18, 0, .62), 24, (0, pi/2, 0)); return r
def eggs(p=None):
    r = empty(p); t = cloth("#7a8aa8", .1, .95); box(r, (0, 0, .16), (2.7, 1.85, .30), t, .07); [lathe(r, [(.40, .0), (.44, .10), (.40, .20), (.34, .12)], t, (x * .86, y * .44, .26), 32) for x in (-1, 0, 1) for y in (-1, 1)]; R = random.Random(2)
    for x in (-1, 0, 1):
        for y in (-1, 1): e = empty(r, (x * .86, y * .44, .62)); e.rotation_euler = (rad(R.uniform(-6, 6)), rad(R.uniform(-6, 6)), 0); lathe(e, [(0, -.44)] + [(.345 * math.sin(a) * (1 - .10 * math.cos(a)), -.44 * math.cos(a) + .04 * (1 - math.cos(a))) for a in np.linspace(.12, pi - .10, 22)] + [(0, .52)], gloss(R.choice(("#f6e2c8", "#efd2ae", "#fbeedd")), .42, .25), seg=48)
    return r
def dhaniya(p=None):
    """a small bunch of fresh coriander"""
    r = empty(p); r.rotation_euler = (0, rad(16), 0); R = random.Random(6); st, lf = gloss("#7ab04a", .4, .3), [gloss(c, .45, .25) for c in ("#2f8a2a", "#3fa035", "#267a24")]
    for i in range(46):
        a, q = R.uniform(0, 2 * pi), R.random() ** .6; x, y = math.cos(a) * q, math.sin(a) * q; top = (x * 1.05, y * .75, R.uniform(.55, 1.25) + .35 * (1 - q)); curve(r, [(x * .22, y * .20, -1.35), (x * .13, y * .12, -.55), (x * .5, y * .4, .15), top], .020, st)
        for k in range(5):
            c = (top[0] + R.uniform(-.20, .20), top[1] + R.uniform(-.18, .18), top[2] + R.uniform(-.24, .18)); e = empty(r, c); e.rotation_euler = (R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(0, 6)); s_ = R.uniform(.12, .19); [ball(e, (math.cos(b) * s_ * .7, math.sin(b) * s_ * .7, 0), (s_ * .62, s_ * .52, .018), lf[(i + k) % 3]) for b in (0, 2.1, 4.2)]
    ring(r, (0, 0, -.58), .17, .035, gloss("#d3202f", .4, .2), (0, 0, 0)); return r
def grocerybag(p=None):
    """a brown paper bag with the order in it"""
    r = empty(p); k, k2 = cloth("#c8965a", .1, .95), cloth("#a87840", .1, .95); W_, D_, H_ = 2.0, 1.15, 1.9; box(r, (0, D_/2, H_/2), (W_, .03, H_), k2, .006); [box(r, (x * W_/2, 0, H_/2), (.03, D_, H_), k, .006) for x in (-1, 1)]; box(r, (0, -D_/2, H_/2), (W_, .03, H_), k, .006); box(r, (0, 0, .02), (W_, D_, .03), k2, .004)
    m = milk(r); m.scale = (.72,) * 3; m.location = (-.52, .10, 1.72); m.rotation_euler = (rad(-6), rad(-9), rad(6)); c = chips(r); c.scale = (.74,) * 3; c.location = (.50, .06, 1.74); c.rotation_euler = (rad(-5), rad(10), rad(-8)); b = bread(r); b.scale = (.62,) * 3; b.location = (.05, .34, 2.0); b.rotation_euler = (rad(8), rad(-74), 0); d = dhaniya(r); d.scale = (.55,) * 3; d.location = (-.02, .0, 2.08); poly(r, rr(1.20, .46, .08), .012, gloss("#fff6e2", .5, .1), .004, (0, -D_/2 - .024, .95), UP); words(r, "₹390", (0, -D_/2 - .036, .95), .34, gloss("#d3202f", .4), ex=.003); return r
def slats(p, w, h, z0, y, m, n):
    [box(p, (0, y - .018 * (i % 2), z0 + (i + .5) * h / n), (w, .06, h / n * .94), m, .018) for i in range(n)]
def darkstore(p=None):
    """a shop without a name, a counter or a customer"""
    r = empty(p); wl, dk, sh = stone("#6a7280", .8), stone("#434a56", .8), metal("#8a94a4", .38, .05); box(r, (0, .5, 1.75), (4.4, 1.8, 3.5), wl, .03); box(r, (0, .5, 3.55), (4.6, 2.0, .16), dk, .03); slats(r, 2.7, 2.35, .12, -.44, sh, 17); [box(r, (x * 1.42, -.46, 1.30), (.12, .14, 2.6), dk, .02) for x in (-1, 1)]; box(r, (0, -.50, 2.66), (2.96, .30, .30), dk, .03); box(r, (0, -.50, .16), (.60, .10, .08), metal("#c8a050", .3), .02)
    box(r, (1.86, -.42, .98), (.56, .06, 1.90), gloss("#2c3340", .4, .3), .02); ball(r, (1.66, -.48, .95), .04, metal(BRASS, .25)); box(r, (1.86, -.52, 2.14), (.30, .22, .10), gloss("#1c2028", .3), .03); ball(r, (1.86, -.56, 2.06), .08, glow("dim", "#ffcf80", 9.)); [box(r, (x, -.42, 3.06), (.70, .04, .26), gloss("#2c3340", .2, .6), .01) for x in (-1.5, -.6)]; box(r, (0, -.1, .02), (4.9, 2.4, .08), stone("#7a7468"), .02); return r
def shelf(p=None):
    """what is inside: racks, and nothing else"""
    r = empty(p); m, w = metal("#9aa4b4", .30, .04), gloss("#e8ecf2", .35, .3); [box(r, (x * 2.05, y * .52, 1.75), (.10, .10, 3.5), m, .02) for x in (-1, 1) for y in (-1, 1)]; R = random.Random(8); Z = (.18, 1.28, 2.38); [box(r, (0, 0, z), (4.2, 1.15, .08), w, .02) for z in (*Z, 3.46)]
    for x in (-1.45, -.55): q = milk(r); q.scale = (.42,) * 3; q.location = (x, -.28, Z[1] + .50); q.rotation_euler = (rad(-5), 0, rad(R.uniform(-8, 8)))
    for x in (.60, 1.45): q = bread(r); q.scale = (.36,) * 3; q.location = (x, -.10, Z[1] + .05); q.rotation_euler = (0, 0, rad(R.uniform(-6, 6)))
    for x in (-1.55, -.85, -.15): q = chips(r); q.scale = (.40,) * 3; q.location = (x, -.22, Z[2] + .50); q.rotation_euler = (rad(-6), 0, rad(R.uniform(-8, 8)))
    q = eggs(r); q.scale = (.42,) * 3; q.location = (.95, -.05, Z[2] + .04); cs = ("#3a7ac0", "#1f8a5a", "#ffb52a", "#8a3a9a", "#e8e0d0", "#d3402a")
    x = -1.80
    while x < 1.8: h, d = R.uniform(.45, .85), R.uniform(.34, .52); (lathe(r, [(0, 0), (d/2, 0), (d/2, h * .72), (d * .22, h * .86), (d * .22, h), (0, h)], gloss(R.choice(cs), .12, .9), (x + d/2, -.12, Z[0] + .04), 32) if R.random() < .5 else box(r, (x + d/2, -.10, Z[0] + .04 + h/2), (d, .5, h), gloss(R.choice(cs), .3, .5), .03)); x += d + .07
    return r
def cycle(p=None):
    r = empty(p); f, k, s = gloss("#1f7a4a", .15, .9), cloth("#1a1a1e", .1, .8), metal(STEEL, .2)
    for x in (-1.05, 1.05): ring(r, (x, 0, .72), .66, .050, k, UP); ring(r, (x, 0, .72), .60, .018, s, UP); [curve(r, [(x, 0, .72), (x + .60 * math.cos(a), 0, .72 + .60 * math.sin(a))], .006, s) for a in np.linspace(0, 2 * pi, 21)[:-1]]; can(r, (x, 0, .72), .05, .20, s, .01, (pi/2, 0, 0))
    P_ = dict(bb=(-.15, 0, .66), st=(-.42, 0, 1.62), hd=(.72, 0, 1.58), rw=(-1.05, 0, .72), fw=(1.05, 0, .72)); L = lambda a, b, w=.042, m=f: curve(r, [a, tuple((i + j) / 2 for i, j in zip(a, b)), b], w, m); L(P_["bb"], P_["st"]); L(P_["st"], (.70, 0, 1.52)); L(P_["bb"], (.76, 0, 1.40)); L(P_["st"], P_["rw"], .026); L(P_["bb"], P_["rw"], .030); L((.70, 0, 1.70), P_["fw"], .036); L(P_["st"], (-.47, 0, 1.80), .030, s); box(r, (-.50, 0, 1.86), (.56, .24, .10), k, .045); L((.70, 0, 1.68), (.68, 0, 1.92), .030, s); curve(r, [(.52, -.38, 1.94), (.70, -.26, 1.98), (.72, 0, 1.94), (.70, .26, 1.98), (.52, .38, 1.94)], .030, s); [curve(r, [(.58, y * .37, 1.96), (.40, y * .39, 1.93)], .045, k) for y in (-1, 1)]
    ring(r, (-.15, -.10, .66), .20, .020, s, UP); [curve(r, [(-.15, y * .12, .66), (-.15 + y * .14, y * .14, .66 - y * .30)], .024, s) for y in (-1, 1)]; [box(r, (-.15 + y * .14, y * .24, .66 - y * .32), (.24, .12, .05), k, .015) for y in (-1, 1)]; curve(r, [(.98, -.22, 1.62), (1.22, -.22, 1.62), (1.22, .22, 1.62), (.98, .22, 1.62)], .012, s); return r
def smooth(D, k=8):
    """a soft line through the points of a side-profile"""
    D = [D[0], *D, D[-1]]; q = [D[0]]
    for i in range(1, len(D) - 2):
        for u in range(1, k + 1): x = u / k; q.append(tuple(max(0, v) if j == 0 else v for j, v in enumerate(.5 * (2 * b + (c0 - a) * x + (2 * a - 5 * b + 4 * c0 - d) * x * x + (3 * b - a - 3 * c0 + d) * x ** 3) for a, b, c0, d in zip(*D[i - 1:i + 3]))))
    return q
def sack(p=None):
    """a bag of money"""
    r = empty(p); c = cloth("#c8a468", .3, .9); lathe(r, smooth([(0, 0), (.80, .0), (1.10, .16), (1.28, .55), (1.24, 1.05), (.98, 1.50), (.58, 1.80), (.35, 1.93), (.36, 2.02), (.52, 2.22), (.60, 2.38), (.46, 2.34), (.20, 2.20), (0, 2.16)]), c, seg=90); ring(r, (0, 0, 1.94), .37, .055, gloss("#8a2a1a", .4, .3), (0, 0, 0)); words(r, "₹", (0, -1.27, .82), 1.15, gloss("#6a3a10", .5), (pi/2 - .02, 0, 0), .02); g = E.copies(16, lambda i: ((math.cos(i * 1.1) * (1.35 + .22 * (i % 3)), -.55 - .28 * (i % 4) + .3 * math.sin(i), .06 + .05 * (i % 2)), (pi/2 + .06 * (i % 3 - 1), .08 * (i % 2), i)), .27); [setattr(q, "parent", r) for q in g]; return r
def billboard(p=None):
    r = empty(p); s, k = metal("#6a7484", .35), gloss("#22262e", .35, .4); [can(r, (x, .12, .90), .09, 1.9, s, .01) for x in (-1.2, 1.2)]; box(r, (0, .06, 2.75), (4.5, .18, 2.36), k, .04); plane(r, 4.26, 2.13, pic("board", .42, .3), (0, -.045, 2.75)); [(curve(r, [(x, 0, 3.92), (x, -.42, 4.10), (x, -.62, 4.02)], .022, s), lathe(r, [(0, 0), (.13, 0), (.07, .16), (0, .17)], k, (x, -.64, 3.90), 24)) for x in (-1.4, 0, 1.4)]; box(r, (0, -.20, 1.52), (4.4, .50, .05), s, .01); return r
def helmet(p=None):
    r = empty(p); o, k, w = gloss("#f06a24", .10, 1.), gloss("#0e1016", .06, 1.), gloss("#fff2dc", .15, .9); pr = [(1.02 * math.sin(a) * (1.0 if a < 1.7 else 1.0 - .10 * (a - 1.7)), 1.05 * math.cos(a)) for a in np.linspace(.02, 2.05, 40)]; lathe(r, [(0, 1.05)] + pr, o, seg=110, sy=1.14); lathe(r, [(.90, -.48), (.93, -.54), (.86, -.58), (.80, -.50)], k, seg=90, sy=1.14)
    vs, fs = [], []; n, m = 36, 14                # the visor, a dark window at the front
    for j in range(m + 1):
        for i in range(n + 1): a = rad(-90 + (i / n - .5) * 128); t = rad(62 + j / m * 42); vs.append((1.045 * math.sin(t) * math.cos(a), 1.19 * math.sin(t) * math.sin(a), 1.09 * math.cos(t)))
    for j in range(m): fs += [((j * (n+1) + i), (j * (n+1) + i + 1), ((j+1) * (n+1) + i + 1), ((j+1) * (n+1) + i)) for i in range(n)]
    v = mesh(r, vs, fs, k, True); q = v.modifiers.new("s", "SOLIDIFY"); q.thickness = .03; [ball(r, (x * 1.02, -.18, .10), (.05, .12, .12), w) for x in (-1, 1)]; return r
def magnet(p=None):
    r = empty(p); d, s = gloss("#d3202f", .14, .9), gloss("#e8ecf2", .16, .9); curve(r, [(-.72, 0, -.95), (-.72, 0, -.35)] + [(.72 * -math.cos(a), 0, -.10 + .78 * math.sin(a)) for a in np.linspace(0, pi, 15)] + [(.72, 0, -.35), (.72, 0, -.95)], .30, d); [can(r, (x * .72, 0, -1.14), .305, .44, s, .03) for x in (-1, 1)]; words(r, "AADAT", (0, -.34, .62), .36, gloss("#fff6e2", .3), ex=.012); return r
def door(p=None):
    r = empty(p); wl, d, f, g = stone("#e8d8b8", .85), wood("#8a4320", "#4c200c", .3, (1, 1, 9)), wood("#5a2a12", "#2c1206", .35, (1, 1, 9)), metal(BRASS, .22); box(r, (0, .2, 2.0), (4.4, .3, 4.0), wl, .02); box(r, (-.25, .02, 1.72), (2.0, .16, 3.44), f, .03); box(r, (-.25, -.06, 1.68), (1.76, .12, 3.26), d, .03); [box(r, (-.25 + x * .42, -.13, z), (.62, .05, h), f, .03) for x in (-1, 1) for z, h in ((.85, 1.05), (2.35, 1.35))]; ball(r, (.44, -.20, 1.62), .085, g); box(r, (.44, -.14, 1.62), (.14, .04, .34), g, .02); box(r, (1.36, .02, 1.95), (.34, .08, .52), gloss("#f4ecdc", .3, .5), .04); can(r, (1.36, -.05, 1.95), .10, .06, glow("bell", "#ff9a3a", 2.), .02, (pi/2, 0, 0)); box(r, (-.25, -.55, .03), (1.9, .90, .06), cloth("#8a2a2a", .5, .9), .02); box(r, (0, -.4, -.03), (4.8, 1.9, .06), stone("#8a7c68"), .01); box(r, (-.25, -.04, 3.72), (.40, .26, .16), gloss("#22262e", .3), .03); ball(r, (-.25, -.12, 3.62), .12, glow("porch", "#ffd890", 8.)); return r
def jar(p, col, lid="#d3202f"): r = empty(p); lathe(r, smooth([(0, -.95), (.62, -.95), (.72, -.80), (.72, .50), (.52, .72), (0, .72)]), gloss(col, .12, 1.), seg=48); lathe(r, [(0, .70), (.56, .70), (.58, .76), (.58, .96), (0, .98)], gloss(lid, .3, .6), seg=48); poly(r, rr(.90, .62, .10), .02, gloss("#fff6e2", .5, .2), .01, (0, -.73, -.12), UP); return r
def kirana(p=None):
    """the shop round the corner, with groceries in its window"""
    n = [0]; kinds = (milk, lambda e: jar(e, "#e8a03a"), chips, lambda e: jar(e, "#7a3a1a", "#1f8a4a"))
    def goods(e, *a): kinds[n[0] % 4](e); n[0] += 1
    keep, E.phone = E.phone, goods
    try: return E.shop(p)
    finally: E.phone = keep
def kiranashut(p=None): r = E.shop(p); box(r, (0, -.50, 1.35), (3.8, .08, 2.6), gloss("#7a8290", .5), .01); slats(r, 3.75, 2.55, .08, -.60, metal("#a8b0bc", .36, .05), 18); box(r, (0, -.68, .20), (.56, .08, .10), metal("#c8a050", .3), .02); return r
def scooter(p=None): Z = load("thingsZ", "pizza/things.py"); w0 = Z.words; Z.words = lambda q, s, loc, size, m, *a, **k: w0(q, "ORDER" if s == "PIZZA" else s, loc, size, m, *a, **k); return Z.scooter(p)
if __name__ == "__main__":
    ph = lambda s: J((-1.4, -9, .5), (0, 0, 0), 2.5, still(lambda: phone(s)), res=1300)
    main(dict(
        milk=J((-1.6, -9, 1.0), (0, 0, 0), 2.55, still(milk), res=1200), chips=J((1.4, -9, 1.0), (0, 0, 0), 2.6, still(chips), res=1100), bread=J((-2.4, -9, 2.8), (.10, 0, .60), 3.2, still(bread), res=1100), eggs=J((-2.6, -8, 4.6), (0, 0, .45), 3.6, still(eggs), res=1100), dhaniya=J((-.6, -9, 1.2), (.10, 0, .14), 3.75, still(dhaniya), res=1100), grocerybag=J((-2.0, -9, 2.4), (0, 0, 1.45), 3.9, still(grocerybag), res=1300),
        shop=ph("shop"), order=ph("order"), darkstore=J((-2.6, -10, 2.6), (0, 0, 1.75), 5.7, still(darkstore), res=1300), shelf=J((-1.8, -10, 2.8), (0, 0, 1.75), 5.0, still(shelf), res=1400), cycle=J((-1.6, -9, 1.6), (0, 0, 1.02), 3.7, still(cycle), res=1200), sack=J((-1.0, -9, 2.4), (0, 0, 1.12), 3.8, still(sack), res=1100), billboard=J((-2.6, -10, .8), (0, 0, 2.15), 5.6, still(billboard), res=1300), helmet=J((-3.6, -9, 1.6), (0, 0, .22), 2.75, still(helmet), res=1100), magnet=J((-1.4, -9, .8), (0, 0, -.16), 2.9, still(magnet), res=1000),
        door=J((-1.8, -10, 2.2), (0, 0, 1.95), 5.2, still(door), res=1300), kirana=J((-2.4, -10, 2.2), (0, 0, 1.72), 5.4, still(kirana), res=1200), kiranashut=J((-2.4, -10, 2.2), (0, 0, 1.72), 5.4, still(kiranashut), res=1200), scooter=J((3.6, -8, 1.8), (-.18, 0, 1.18), 4.2, still(scooter), res=1300)))
