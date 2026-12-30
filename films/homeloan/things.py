"""Objects for the home loan short: a two-storey house with a water tank on the roof, a lock, chain links, a key, a form and a phone, built from code. No real bank, builder or phone.
python3 screen.py, then blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
E = load("thingsE", "emi/things.py")
from models import *
from models import _new, words
from mathutils import Vector
HERE = pathlib.Path(__file__).resolve().parent; E.HERE = HERE; rr, mesh, glow, UP, BRASS, STEEL = E.rr, E.mesh, E.glow, E.UP, E.BRASS, E.STEEL
def house(p=None, lit=1.05):
    """an Indian town house: flat roof, balcony, black water tank"""
    r = empty(p); wl, wh, ac, dk = stone("#fbe6c0", .7), stone("#fffaf0", .6), stone("#c9502e", .65), gloss("#2a2420", .4, .3); wn = glow("win", "#ffb648", lit); wd = wood("#8a4a22", "#54260e", .35, (1, 1, 9)); gr = cloth("#4c8a36", .3, .9)
    box(r, (0, 0, .07), (4.7, 3.7, .14), stone("#c2b292"), .04); box(r, (0, 0, .15), (4.5, 3.5, .05), gr, .02); box(r, (.78, -1.35, .175), (.78, .88, .04), stone("#d8cab0"), .01)
    box(r, (0, .25, .95), (3.4, 2.2, 1.56), wl, .02); box(r, (0, .14, 1.78), (3.8, 2.70, .13), wh, .02); box(r, (.38, .35, 2.52), (2.64, 2.0, 1.40), wl, .02); box(r, (1.34, .33, 2.52), (.80, 2.08, 1.41), ac, .015); box(r, (.38, .30, 3.27), (2.95, 2.42, .12), wh, .02)
    for a, b in (((.38, -.86, 3.44), (2.80, .10, .26)), ((.38, 1.46, 3.44), (2.80, .10, .26)), ((-.97, .30, 3.44), (.10, 2.30, .26)), ((1.73, .30, 3.44), (.10, 2.30, .26))): box(r, a, b, wh, .015)
    box(r, (1.18, .75, 3.72), (.95, .95, .84), wl, .015); box(r, (1.18, .72, 4.18), (1.15, 1.15, .09), wh, .015); bk = gloss("#17181c", .35, .5); pr = [(0, 0), (.40, 0), (.42, .03)] + [q for i in range(4) for q in ((.42, .05 + i * .14), (.42, .14 + i * .14), (.395, .155 + i * .14), (.395, .18 + i * .14))] + [(.40, .62), (.30, .72), (.14, .77), (.14, .83), (0, .84)]; [box(r, (-.30 + x * .26, .45 + y * .26, 3.46), (.10, .10, .30), wh, .01) for x in (-1, 1) for y in (-1, 1)]; box(r, (-.30, .45, 3.63), (.92, .92, .06), wh, .01); lathe(r, pr, bk, (-.30, .45, 3.66), 60)
    def win(x, z, w, h, y=-.86, n=2): box(r, (x, y, z), (w + .14, .08, h + .14), wh, .012); box(r, (x, y - .035, z), (w, .04, h), wn, .004); [box(r, (x + (i / n - .5) * w, y - .06, z), (.045, .03, h), wh, .004) for i in range(1, n)]; box(r, (x, y - .06, z + h * .18), (w, .03, .035), wh, .004); box(r, (x, y - .16, z + h / 2 + .13), (w + .34, .36, .06), wh, .01); box(r, (x, y - .06, z - h / 2 - .09), (w + .24, .16, .05), wh, .01)
    win(-.85, 1.05, .98, .74, n=3); win(-.18, 2.50, .92, .80, n=2, y=-.66); win(1.34, 2.50, .46, .86, n=1, y=-.72)
    box(r, (.78, -.86, .82), (.86, .08, 1.28), wh, .012); box(r, (.78, -.90, .80), (.68, .06, 1.20), wd, .01); [box(r, (.78 + s * .16, -.935, .80 + k * .28), (.24, .02, .44), wood("#a05a2a", "#6a3214", .35, (1, 1, 9)), .012) for s in (-1, 1) for k in (-1, 1)]; ball(r, (.52, -.96, .78), .035, metal(BRASS, .2)); box(r, (.78, -1.02, .24), (1.05, .36, .12), wh, .02); box(r, (.78, -1.06, 1.56), (1.20, .52, .07), wh, .012); ball(r, (.24, -.93, 1.28), .055, glow("lamp", "#ffe2a0", 9.))
    for i in range(12): box(r, (-1.80 + i * .155, -1.14, 2.06), (.028, .028, .42), dk, .004)
    box(r, (-.94, -1.14, 2.29), (1.82, .06, .05), wh, .01); box(r, (-1.82, -.55, 2.29), (.06, 1.2, .05), wh, .01); [box(r, (-1.82, -1.05 + i * .18, 2.06), (.028, .028, .42), dk, .004) for i in range(7)]
    R = random.Random(5)
    for x, y, q in ((-1.75, -1.25, .30), (-1.35, -1.36, .24), (-.95, -1.30, .28), (-.50, -1.38, .22), (1.75, -1.28, .34), (1.98, -.7, .26), (-2.0, -.6, .28)): [ball(r, (x + R.uniform(-.13, .13), y + R.uniform(-.10, .10), .18 + q * R.uniform(.35, .75)), q * R.uniform(.45, .62), cloth(R.choice(("#3c7a2c", "#4f9438", "#2f6a28")), .5, .9)) for _ in range(7)]
    [ball(r, (x + R.uniform(-.16, .16), y - .10 + R.uniform(-.06, .06), .30 + R.uniform(0, .16)), .038, gloss(k, .4, .3)) for x, y in ((-1.75, -1.32), (-.95, -1.40), (1.75, -1.40)) for k in ("#ff5a7a", "#ffd24a", "#ff5a7a")]; return r
def lock(p=None):
    """a heavy lock with LOAN on it"""
    r = empty(p); b, b2, s = gloss("#b8242c", .22, .9), gloss("#8e151d", .3, .6), metal(STEEL, .18); poly(r, rr(1.62, 1.36, .26), .50, b, .08, rot=UP); poly(r, rr(1.36, 1.10, .18), .56, b2, .05, rot=UP); curve(r, [(-.46, 0, .55), (-.46, 0, .95), (-.46, 0, 1.30), (-.24, 0, 1.58), (.24, 0, 1.58), (.46, 0, 1.30), (.46, 0, .95), (.46, 0, .55)], .125, s); words(r, "LOAN", (0, -.345, .16), .44, gloss("#fff6e2", .25), ex=.02); [ball(r, (x, -.32, z), .05, s) for x in (-.64, .64) for z in (-.48, .48)]; lathe(r, [(0, .05), (.15, .05), (.18, .03), (.20, 0)], s, (0, -.31, -.28), 40, UP); poly(r, rr(.05, .17, .02), .02, mat("#0a0605", .9), .002, (0, -.375, -.28), UP); return r
def link_(k):
    """one chain link: seen from the front, or from its edge"""
    def b():
        r = empty(None); s = metal("#aab2be", .20, .06); a, h = .40, .52; q = curve(r, [(math.cos(t) * a, 0, math.sin(t) * a + (h if math.sin(t) > 0 else -h)) for t in np.linspace(0, 2 * pi, 29)[:-1]], .155, s, True); q.rotation_euler = (0, 0, rad(12 if k == 0 else 80)); return r, None
    return b
def key(p=None):
    """a house key with a little house on its ring"""
    r = empty(p); r.rotation_euler = (rad(-14), rad(24), rad(-10)); g, g2 = metal("#ffcc5a", .42, .03), metal("#ffe08a", .30, .02); hole = [(.24 * math.cos(-t), .24 * math.sin(-t)) for t in np.linspace(0, 2 * pi, 40)[:-1]]; poly(r, [(.62 * math.cos(t), .62 * math.sin(t)) for t in np.linspace(0, 2 * pi, 60)[:-1]], .16, g, .05, (0, 0, 1.15), UP, [hole]); ring(r, (0, -.10, 1.15), .43, .025, g2, UP); poly(r, [(-.13, -1.65), (.13, -1.65), (.13, .60), (-.13, .60)], .15, g, .04, rot=UP); poly(r, [(.10, -1.60), (.52, -1.60), (.52, -1.36), (.36, -1.36), (.36, -1.20), (.52, -1.20), (.52, -.92), (.10, -.92)], .13, g, .03, rot=UP)
    t = empty(r, (0, 0, 1.15)); t.rotation_euler = (0, rad(-24), 0); ring(t, (-.16, 0, -.28), .30, .04, metal(STEEL, .2), (rad(90), 0, rad(35))); e = empty(t, (-.62, -.12, -1.05)); e.rotation_euler = (0, rad(-9), 0); poly(e, [(-.46, -.42), (.46, -.42), (.46, .14), (0, .60), (-.46, .14)], .12, gloss("#1fa89a", .16, .9), .04, rot=UP); poly(e, rr(.24, .38, .03), .02, gloss("#fff6e2", .3), .006, (0, -.10, -.18), UP); curve(e, [(0, 0, .48), (.06, 0, .66), (.20, 0, .80)], .025, metal(STEEL, .2)); return r
def form(p=None):
    """a form on a clip board, seen from the front; the words are written on it later"""
    r = empty(p); poly(r, rr(2.30, 3.10, .14), .12, wood("#9a5a2a", "#6a3614", .3, (1, 1, 9)), .03, rot=UP); poly(r, rr(2.02, 2.74, .03), .02, cloth("#fffaf0", .05, .8, .05), .004, (0, -.09, -.08), UP); poly(r, rr(.92, .30, .08), .14, metal(STEEL, .2), .03, (0, -.12, 1.38), UP); poly(r, rr(.40, .24, .10), .12, metal(STEEL, .2), .03, (0, -.12, 1.55), UP); return r
def pen(p=None):
    r = empty(p); r.rotation_euler = (0, rad(38), 0); lathe(r, [(0, -1.32), (.02, -1.30), (.05, -1.14), (.11, -.92), (.115, -.88)], metal("#e6ae4c", .2)); lathe(r, [(.12, -.88), (.13, -.80), (.13, .55), (.12, .60)], gloss("#1a3a9a", .12, 1.)); lathe(r, [(.135, .60), (.14, .64), (.14, 1.22), (.10, 1.30), (0, 1.31)], gloss("#0f2466", .12, 1.)); ring(r, (0, 0, .60), .135, .018, metal(BRASS, .16), (0, 0, 0)); box(r, (.16, 0, .92), (.035, .06, .62), metal(BRASS, .16), .012); return r
def phone(p=None): r = empty(p); q = E.phone(r, .55); q.rotation_euler = (0, 0, rad(-16)); return r
if __name__ == "__main__":
    main(dict(house=J((-3.4, -11, 4.6), (0, 0, 2.05), 5.9, still(house), res=1400), lock=J((-.7, -9, 1.2), (0, 0, .42), 2.95, still(lock), res=900), linka=J((0, -9, .5), (0, 0, 0), 2.5, link_(0), res=420), linkb=J((0, -9, .5), (0, 0, 0), 2.5, link_(1), res=420),
        key=J((-1.0, -9, 1.0), (-.05, 0, -.12), 4.0, still(key), res=900), form=J((0, -12, 0), (0, 0, .08), 3.6, still(form), res=1200), pen=J((-1.0, -9, 1.0), (0, 0, 0), 2.5, still(pen), res=600), phone=J((-1.2, -9, .6), (0, 0, 0), 2.4, still(phone), res=1000)))
