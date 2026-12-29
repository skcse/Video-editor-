"""Objects for the film about gold's fall, built from code. python3 screens.py, then blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
U = load("thingsU", "upi-long/things.py"); U.HERE = HERE; G_ = load("thingsD", "delivery-long/things.py"); U.HERE = HERE
import models as M
from models import *
from models import _new, words
from mathutils import Vector
E = U.E; pic, plane, rr, mesh, rock, glow, UP, BRASS, STEEL, smooth = U.pic, U.plane, E.rr, E.mesh, E.rock, E.glow, E.UP, E.BRASS, E.STEEL, G_.smooth; HERE = pathlib.Path(__file__).resolve().parent
def biscuit(p=None, m=None):
    """the 10 gram gold biscuit we follow; stands on its short side, 1.5 wide, 2.4 high, .20 thick"""
    r = empty(p); g, dk, sh = m or metal("#ffb834", .24, .02), metal("#8a4a08", .34), metal("#ffc24a", .40, .02); poly(r, rr(1.5, 2.4, .16), .20, g, .045, rot=UP)
    for back_ in (0, 1):                      # the same writing on both sides
        q = empty(r); q.rotation_euler = (0, 0, pi * back_); poly(q, rr(1.26, 2.16, .10), .012, sh, .006, (0, -.148, 0), UP); [box(q, (x, -.160, z), (w_, .016, h_), dk, .004) for x, z, w_, h_ in ((0, 1.03, 1.20, .026), (0, -1.03, 1.20, .026), (-.60, 0, .026, 2.08), (.60, 0, .026, 2.08))]
        words(q, "SONA", (0, -.166, .68), .42, dk, ex=.012, bev=.004); lathe(q, [(.235, 0), (.27, 0), (.27, .02), (.235, .02)], dk, (0, -.156, .14), 60, UP); words(q, "10", (0, -.166, .14), .30, dk, ex=.012, bev=.004); words(q, "GRAM", (0, -.166, -.36), .27, dk, ex=.010, bev=.003); words(q, "999.9", (0, -.166, -.74), .32, dk, ex=.012, bev=.004)
    return r
def shine(e=480):
    """a big soft light in front, so that the flat face of the gold is not black"""
    l = bpy.data.lights.new("shine", "AREA"); l.energy = e; l.color = (1, .90, .70); l.shape = "RECTANGLE"; l.size = 7; l.size_y = 4; o = link(bpy.data.objects.new("shine", l)); o.location = (-2.5, -11, 3.4); o.rotation_euler = (Vector((0, 0, 0)) - o.location).to_track_quat("-Z", "Y").to_euler(); o.visible_camera = False; return o
def lit(f): return lambda: (shine(), f())[1]
def biscuits(p=None):
    r = empty(p); R = random.Random(3)
    for i, (x, y, z, a, b) in enumerate(((0, 0, 1.24, 0, 0), (-1.35, .35, 1.22, 14, -4), (1.35, .35, 1.22, -14, 4))): e = biscuit(r); e.location = (x, y, z); e.rotation_euler = (rad(-6), rad(b), rad(a))
    [setattr(q, "parent", r) for q in []]; return r
def barrel(p=None):
    r = empty(p); b, k, y = gloss("#1a2a3a", .22, .8), metal("#8a94a0", .35), gloss("#f0b020", .3, .5); pr = [(0, 0), (.98, 0), (1.04, .03), (1.04, .10), (.98, .14)]
    for z in (.92, 1.86): pr += [(.98, z - .10), (1.05, z - .04), (1.05, z + .04), (.98, z + .10)]
    lathe(r, pr + [(.98, 2.66), (1.04, 2.70), (1.04, 2.77), (.98, 2.80), (.95, 2.74), (0, 2.74)], b, seg=90); lathe(r, [(.982, 1.08), (.99, 1.08), (.99, 1.70), (.982, 1.70)], y, seg=90); E.can(r, (.42, -.30, 2.76), .14, .08, k, .01); q = empty(r, (0, 0, 1.39)); words(q, "TEL", (0, -.998, 0), .46, gloss("#1a1a1e", .4), ex=.006); return r
def locker(p=None):
    """a wall of bank lockers; one is open, with one biscuit asleep in it"""
    r = empty(p); s, d, g, k = metal("#8a94a2", .34, .04), metal("#aab4c2", .30, .04), metal(BRASS, .2), gloss("#14181e", .5); box(r, (0, .55, 1.9), (4.0, 1.1, 3.8), s, .03); n = 0
    for i in range(4):
        for j in range(5):
            x, z = -1.47 + i * .98, .42 + j * .74; n += 1
            if (i, j) == (2, 2):
                box(r, (x, -.02, z), (.88, .06, .64), k, .01); t = empty(r, (x, -.55, z)); box(t, (0, 0, -.27), (.84, 1.10, .05), d, .01); [box(t, (q * .40, 0, -.10), (.04, 1.10, .36), d, .01) for q in (-1, 1)]; box(t, (0, -.54, -.10), (.84, .05, .36), d, .01); b = biscuit(t); b.scale = (.42,) * 3; b.location = (0, .02, -.05); b.rotation_euler = (rad(-62), 0, rad(6)); h = empty(r, (x - .44, -.06, z)); h.rotation_euler = (0, 0, rad(-112)); box(h, (.44, 0, 0), (.88, .06, .64), d, .015)
            else: box(r, (x, -.04, z), (.90, .08, .66), d, .02); E.can(r, (x - .18, -.09, z - .06), .055, .04, g, .008, UP); E.can(r, (x + .18, -.09, z - .06), .055, .04, g, .008, UP); words(r, f"{n:02d}", (x, -.082, z + .16), .15, k, ex=.003)
    return r
def dollars(p=None, n=3):
    r = empty(p); R = random.Random(4); pp, bd = cloth("#dcead2", .05, .9), gloss("#2a6a4a", .4, .2)
    for i in range(n): e = empty(r, (R.uniform(-.12, .12), R.uniform(-.06, .06), i * .47)); e.rotation_euler = (0, 0, rad(R.uniform(-7, 7))); [box(e, (R.uniform(-.012, .012), R.uniform(-.012, .012), .025 + k * .044), (2.4, 1.04, .036), pp, .003) for k in range(10)]; plane(e, 2.4, 1.04, pic("dollar", .08, .6), (0, 0, .452), (-pi/2, 0, 0)); box(e, (.72, 0, .228), (.26, 1.07, .476), bd, .008)
    return r
def bankof(sign):
    def b(p=None): Z = load("thingsZb", "zimbabwe/things.py"); w0 = Z.words; Z.words = lambda q, s, loc, size, m, *a, **k: w0(q, sign if s == "BANK" else s, loc, size * (1.25 if len(sign) < 4 else .8), m, *a, **k); return Z.bank(p)
    return b
def card(p=None): r = empty(p); c = gloss("#a8141f", .35, .4); box(r, (0, .03, 0), (1.84, .05, 2.24), c, .01); plane(r, 1.80, 2.20, pic("card", .10, .35), (0, -.002, 0)); q = empty(r, (.10, .22, .06)); q.rotation_euler = (0, rad(9), 0); box(q, (0, 0, 0), (1.80, .04, 2.18), gloss("#f4d9a0", .4, .4), .01); ring(r, (0, -.05, -1.02), .10, .02, metal(BRASS, .2), UP); [curve(r, [(x, -.05, -1.10), (x * 1.6, -.05, -1.36), (x * 1.9, -.05, -1.52)], .028, cloth("#ffb52a", .6)) for x in (-.05, 0, .05)]; return r
def barrier(p=None):
    """a gate where the tax is taken"""
    r = empty(p); w, d, k, y = gloss("#f8f2e6", .25, .6), gloss("#d3202f", .2, .8), gloss("#22262e", .35, .4), gloss("#f0b020", .3, .5); box(r, (-1.9, 0, .75), (.72, .62, 1.5), y, .05); box(r, (-1.9, 0, 1.54), (.80, .70, .12), k, .03); box(r, (-1.9, -.32, .95), (.42, .04, .42), k, .01); a = empty(r, (-1.9, -.46, 1.18)); L = 4.3; [box(a, (.25 + (i + .5) * L / 8, 0, 0), (L / 8, .12, .26), d if i % 2 == 0 else w, .015) for i in range(8)]; E.can(a, (0, 0, 0), .22, .16, k, .02, UP); box(r, (2.38, -.46, .52), (.14, .20, 1.04), k, .02); poly(r, rr(1.7, .86, .10), .06, w, .012, (.42, -.60, 1.18), UP); words(r, "TAX", (.42, -.64, 1.18), .62, d, ex=.012); box(r, (.2, -.1, -.02), (5.2, 1.7, .05), stone("#7a7468"), .01); return r
def crate(p=None):
    """gold bars on their way home"""
    r = empty(p); w, w2 = wood("#b8854a", "#8a5c2c", .55, (9, 1, 1)), wood("#8a5a2e", "#5a3416", .55); W_, D_, H_ = 3.2, 1.9, 1.25; box(r, (0, 0, .05), (W_, D_, .10), w2, .01); [[box(r, (0, s * D_/2, .20 + i * .31), (W_ + .1, .07, .27), w, .015) for i in range(4)] for s in (-1, 1)]; [[box(r, (s * W_/2, 0, .20 + i * .31), (.07, D_, .27), w, .015) for i in range(4)] for s in (-1, 1)]; [box(r, (x, -D_/2 - .06, H_/2 + .03), (.22, .06, H_ + .06), w2, .015) for x in (-1.45, 0, 1.45)]
    for i, (x, y, z, a) in enumerate(((-.85, -.35, .62, 0), (.85, -.35, .62, 0), (-.85, .45, .62, 0), (.85, .45, .62, 0), (-.80, .02, 1.05, 3), (.82, .05, 1.05, -4), (0, .02, 1.46, 8))): g = ingot(r, .60, False); g.location = (x, y, z); g.rotation_euler = (0, 0, rad(a))
    return r
def dominoes():
    """one push, five falls; the words are on the side that ends up on top"""
    r = empty(None); D = []; S = (("JANG", "#c8281c", "#fff2dc"), ("TEL", "#1a2a3a", "#ffd24a"), ("MEHENGAI", "#f0831a", "#3a1408"), ("BYAAJ", "#1f5ab0", "#ffffff"), ("SONA", None, "#7a4408")); h, t, w, gap = 2.3, .30, 1.62, 1.36; box(r, (.2, 0, -.06), (9.4, 2.6, .12), gloss("#2a1440", .25, .6), .03)
    for i, (s, c, ink) in enumerate(S): e = empty(r, (-2.9 + i * gap + t/2, 0, 0)); b = empty(e, (-t/2, 0, h/2)); box(b, (0, 0, 0), (t, w, h), gloss(c, .16, .9) if c else metal("#ffb834", .18, .02), .05); q = empty(b, (-t/2 - .006, 0, 0)); q.rotation_euler = (0, 0, -pi/2); words(q, s, (0, 0, .35), {4: .52, 3: .66, 5: .44, 8: .285}[len(s)], gloss(ink, .3, .5), ex=.012); D.append(e)
    def mv(u):
        T_ = u * 5
        for i, e in enumerate(D): k = clamp((T_ - i) / .92); full = rad(66) if i < 4 else rad(90); e.rotation_euler = (0, full * k * k, 0)
    mv(0); return r, mv
def rocket(p=None):
    """the biscuit everybody expected to fly"""
    r = empty(p); r.rotation_euler = (0, rad(18), 0); b = biscuit(r); b.location = (0, 0, .2); w, d = gloss("#f8f2e6", .2, .8), gloss("#d3202f", .16, .9)
    for x in (-1, 1): q = empty(r, (x * 1.02, .02, -.25)); lathe(q, [(0, -.62), (.16, -.62), (.21, -.52), (.21, .40), (.17, .66), (.08, .84), (0, .90)], w, seg=40); lathe(q, [(.212, .30), (.214, .42), (.18, .64), (.09, .86), (0, .93)], d, seg=40); lathe(q, [(.13, -.62), (.19, -.82), (.17, -.82), (.11, -.62)], metal(STEEL, .3), seg=36); lathe(q, [(0, -1.70), (.05, -1.45), (.13, -1.12), (.14, -.86), (.10, -.78), (0, -.78)], glow("flame", "#ff8a1a", 5.), seg=32); lathe(q, [(0, -1.35), (.05, -1.10), (.075, -.90), (0, -.80)], glow("flame2", "#fff0a0", 9.), (0, -.09, 0), 24); poly(q, [(0, -.10), (x * .44, -.62), (x * .44, -.80), (0, -.56)], .05, d, .01, (x * .16, 0, 0), UP)
    return r
def spin(): shine(); top = empty(None); top.rotation_euler = (rad(-8), 0, 0); r = biscuit(top); return top, lambda u: setattr(r, "rotation_euler", (0, 0, 2 * pi * u))
if __name__ == "__main__":
    main(dict(
        biscuit=J((-1.7, -9, 1.0), (0, 0, 0), 2.95, still(lit(biscuit)), res=1200), bspin=J((0, -9, .6), (0, 0, 0), 2.95, spin, 28, res=760), biscuits=J((-1.6, -9, 1.8), (0, 0, 1.18), 4.5, still(lit(biscuits)), res=1200), barrel=J((-1.6, -9, 2.6), (0, 0, 1.36), 3.5, still(barrel), res=1100), locker=J((-2.6, -10, 2.6), (0, 0, 1.86), 4.9, still(locker), res=1300), dollars=J((-2.0, -8, 4.4), (0, 0, .62), 3.0, still(dollars), res=1100),
        fed=J((-2.2, -10, 2.4), (0, 0, 2.05), 5.7, still(bankof("FED")), res=1200), rbi=J((-2.2, -10, 2.4), (0, 0, 2.05), 5.7, still(bankof("RBI")), res=1200), bankz=J((-2.2, -10, 2.4), (0, 0, 2.05), 5.7, still(bankof("SARKARI BANK")), res=1200), card=J((-1.8, -9, .6), (0, 0, -.16), 3.0, still(card), res=1100), barrier=J((-2.0, -10, 2.4), (.18, 0, .82), 5.3, still(barrier), res=1200), crate=J((-2.4, -8, 4.2), (0, 0, .80), 4.4, still(crate), res=1200), dominoes=J((-7.2, -7.4, 4.6), (.15, 0, .92), 8.4, dominoes, 40, res=1300), rocket=J((-1.2, -9, .8), (.05, 0, -.25), 3.7, still(rocket), res=1200)), (), ("bspin",))
