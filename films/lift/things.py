"""Objects for the lift film, built from code and photographed in Blender on a clear background.
Simplified machines, for explaining only. blender-python things.py OUT_DIR [--only a,b] [--quick]"""
import sys, math, pathlib, random, importlib.util
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
_s = importlib.util.spec_from_file_location("thingsP", ROOT / "pizza/things.py"); Q = importlib.util.module_from_spec(_s); _s.loader.exec_module(Q)
import numpy as np, bpy, bmesh, models as M
from models import *
from models import _new, _noise, _spin, words
from mathutils import Vector
HERE = pathlib.Path(__file__).resolve().parent
mesh, curved, rock, iron, rect, UP, basil = Q.mesh, Q.curved, Q.rock, Q.iron, Q.rect, Q.UP, Q.basil
BRASS, GOLD, STEEL = Q.BRASS, Q.GOLD, "#c3c8d0"

def glow(k, c, s):
    """something lit from inside"""
    if k not in T._m: m, nt, b = _new(k); b.inputs["Emission Color"].default_value = lin(c); b.inputs["Emission Strength"].default_value = s; b.inputs["Base Color"].default_value = lin(c)
    return T._m[k]
def rope(p, a, b, r=.045, strands=6, turns=7., m=None):
    """a twisted steel rope from a to b"""
    m = m or metal("#aab0ba", .32, .12); a, b = Vector(a), Vector(b); d = b - a; L = d.length; e = empty(p, tuple(a)); e.rotation_mode = "QUATERNION"; e.rotation_quaternion = d.to_track_quat("Z", "Y"); n = max(12, int(L * turns * 4))
    for k in range(strands): curve(e, [(r * .62 * math.cos(2 * pi * (k / strands + i / n * L * turns / 6)), r * .62 * math.sin(2 * pi * (k / strands + i / n * L * turns / 6)), L * i / n) for i in range(n + 1)], r * .42, m)
    lathe(e, [(0, 0), (r * .55, 0), (r * .55, L), (0, L)], metal("#5d626b", .5), seg=12); return e
def button(p, loc, s, lab=None, lit=False, col="#ffd98a", r=.052):
    e = empty(p, loc); lathe(e, [(0, 0), (r * 1.25, 0), (r * 1.25, .012), (r, .014), (r, .030), (r * .8, .036), (0, .036)], metal(STEEL, .25), rot=UP, seg=32)
    if lab: words(e, lab, (0, -.040, 0), r * 1.35, glow("lit" + col, col, 2.2) if lit else gloss("#2a2f38", .3), ex=.002, bev=0)
    return e
W_, D_, H_ = 2.1, 1.7, 2.6
def car(p=None, back=True):
    """a passenger lift, front open, warm light inside"""
    r = empty(p); st, st2, wd, fl, k = metal(STEEL, .28), metal("#8d939d", .34), wood("#8a4f26", "#5a2d12", .3, (9, 9, 1)), gloss("#3a2a24", .2), gloss("#1c1f25", .35, .4); t = .06
    box(r, (0, 0, .05), (W_, D_, .10), k, .01); box(r, (0, 0, .105), (W_ - .1, D_ - .1, .012), fl, .002); box(r, (0, 0, H_), (W_, D_, .12), st2, .015); [box(r, (x * (W_/2 - t/2), 0, H_/2), (t, D_, H_), wd, .006) for x in (-1, 1)]; box(r, (0, D_/2 - t/2, H_/2), (W_, t, H_), wd, .006); [box(r, (x * W_/6 * 2, D_/2 - t - .01, H_/2), (.03, .02, H_ - .2), metal(BRASS, .25), .004) for x in (-.5, .5)]
    box(r, (0, D_/2 - t - .012, 1.72), (W_ - .75, .012, 1.05), gloss("#b9a68a", .08), .004); [curve(r, [(-W_/2 + .22, D_/2 - .16, .98), (W_/2 - .22, D_/2 - .16, .98)], .030, metal(BRASS, .2)), *[can(r, (x, D_/2 - .11, .98), .016, .10, metal(BRASS, .2), .002).__setattr__("rotation_euler", UP) for x in (-.6, 0, .6)]]
    [box(r, (x * (W_/2 + .02), -D_/2, H_/2), (.10, .08, H_ + .04), st, .012) for x in (-1, 1)]; box(r, (0, -D_/2, H_ - .06), (W_ + .1, .08, .20), st, .012); box(r, (0, -D_/2, .06), (W_ + .1, .08, .12), st, .012); box(r, (0, -D_/2 - .045, H_ - .06), (.46, .02, .13), k, .006); words(r, "7", (0, -D_/2 - .06, H_ - .062), .13, glow("num", "#ff7a2a", 5.), ex=.002, bev=0)
    box(r, (0, 0, H_ - .075), (W_ - .7, D_ - .7, .02), glow("lamp", "#ffe2b0", 24.), .004); pn = empty(r, (W_/2 - .09, -.25, 1.35)); pn.rotation_euler = (0, 0, -pi/2); box(pn, (0, 0, 0), (.36, .03, 1.0), st, .008); [button(pn, (x * .08, -.018, .34 - i * .14), 1, lit=(i, x) == (2, 1), lab=str(9 - i * 2 + (x > 0))) for i in range(5) for x in (-1, 1)]; button(pn, (0, -.018, -.40), 1, "!", True, "#ff4030", .06)
    y0 = H_ + .06; [box(r, (x * .30, 0, y0 + .12), (.12, D_ * .9, .22), st2, .012) for x in (-1, 1)]; box(r, (0, 0, y0 + .30), (1.2, .42, .14), st, .015); [box(r, (x * (W_/2 + .10), 0, H_/2 + .1), (.10, .34, H_ + .5), st2, .012) for x in (-1, 1)]; box(r, (0, 0, H_ + .36), (W_ + .3, .30, .12), st2, .012); box(r, (0, 0, -.10), (W_ + .3, .34, .16), st2, .012)
    for x in (-1, 1): [lathe(r, [(0, -.05), (.10, -.05), (.10, .05), (0, .05)], cloth("#1a1614", .1, .8), (x * (W_/2 + .22), 0, z), 28, (0, 0, 0)).__setattr__("rotation_euler", UP) for z in (H_ + .34, -.10)]; box(r, (x * (W_/2 + .22), 0, .10), (.16, .30, .26), gloss("#c8281c", .25), .02)
    for x in (-.36, -.12, .12, .36): lathe(r, [(0, 0), (.055, 0), (.055, .10), (.035, .20), (0, .20)], st, (x, 0, y0 + .36), 24)
    return r
def ropes(p=None, n=8):
    """eight steel ropes between two heavy clamps"""
    r = empty(p); st, k = metal("#7e848e", .34), gloss("#c8281c", .28, .5); [rope(r, (-1.05 + i * .30, 0, -1.6), (-1.05 + i * .30, 0, 1.6), .088, 6, 5.) for i in range(n)]
    for z in (-1, 1): box(r, (0, 0, z * 1.62), (2.75, .46, .36), k, .04); [lathe(r, [(0, 0), (.075, 0), (.075, .05), (0, .055)], metal(STEEL, .2), (-1.2 + i * .30, -.23, z * 1.62), 6, UP) for i in range(9)]
    return r
def governor():
    """it spins with the lift; if that is too fast, two weights swing out and trip it"""
    top = empty(None); st, red, br, dk = metal(STEEL, .24), gloss("#c8281c", .22, .6), metal(BRASS, .22), gloss("#1d2733", .3, .5); box(top, (0, .30, -1.52), (2.5, .9, .18), dk, .03); [poly(top, [(-.62, -1.45), (.62, -1.45), (.22, .20), (-.22, .20)], .12, dk, .03, (0, y, 0), UP) for y in (.52,)]; can(top, (0, .2, 0), .10, .9, st, .01).rotation_euler = UP
    w = empty(top); w.rotation_euler = (0, 0, 0); wh = empty(w); lathe(wh, [(1.10, -.10), (1.32, -.12), (1.32, -.05), (1.22, 0), (1.32, .05), (1.32, .12), (1.10, .10), (1.10, -.10)], st, seg=110, rot=UP); [box(wh, (math.cos(a) * .62, 0, math.sin(a) * .62), (1.05, .09, .15), st, .02).__setattr__("rotation_euler", (0, -a, 0)) for a in np.linspace(0, 2 * pi, 4)[:-1] + .5]; lathe(wh, [(0, -.16), (.26, -.16), (.28, -.10), (.28, .10), (0, .10)], br, seg=48, rot=UP); arms = []
    for q in (0, pi):
        h = empty(wh); h.rotation_euler = (0, q, 0); pv = empty(h, (.44, -.20, .44)); poly(pv, [(-.10, -.12), (.10, -.12), (.30, .30), (.24, .72), (-.02, .82), (-.26, .66), (-.16, .30)], .16, red, .035, (0, 0, 0), UP); lathe(pv, [(0, 0), (.085, 0), (.085, .06), (0, .065)], br, (0, -.08, 0), 28, UP); arms.append(pv)
    rp = [rope(top, (x * 1.27, 0, -1.5), (x * 1.27, 0, .1), .055, 6, 5.) for x in (-1, 1)]
    def mv(u):
        v = clamp((u - .35) / .45); wh.rotation_euler = (0, (u + u * u) * 2 * pi * .62, 0)
        for a in arms: a.rotation_euler = (0, mix(-1.15, .12, v * v * (3 - 2 * v)), 0)
    mv(0); return top, mv
def rail(p, z0, z1, m): poly(p, [(-.16, -.05), (.16, -.05), (.16, .02), (.055, .06), (.055, .34), (-.055, .34), (-.055, .06), (-.16, .02)], z1 - z0, m, .008, (0, 0, (z0 + z1) / 2))
def brake():
    """two steel wedges that bite the rail; the harder the lift pulls, the tighter they get"""
    top = empty(None); st, red, br, dk = metal("#d5dae2", .16, .04), gloss("#c8281c", .22, .6), metal(BRASS, .24), gloss("#26323f", .3, .5); ra = empty(top, (0, .34, 0)); ra.rotation_euler = (0, 0, pi); rail(ra, -2.3, 2.3, st); W = []
    for x in (-1, 1): poly(top, [(x * .52, -1.15), (x * 1.35, -1.15), (x * 1.35, 1.15), (x * .86, 1.15)], .72, dk, .04, (0, -.05, 0), UP); [lathe(top, [(0, 0), (.085, 0), (.085, .06), (0, .065)], st, (x * 1.18, -.42, z), 6, UP) for z in (-.9, 0, .9)]
    for x in (-1, 1): e = empty(top); poly(e, [(x * .10, -.85), (x * .47, -.85), (x * .74, .85), (x * .10, .85)], .56, red, .025, (0, -.05, 0), UP); [box(e, (x * .10, -.05, -.72 + i * .16), (.04, .54, .07), br, .01) for i in range(10)]; W.append((e, x))
    box(top, (0, .30, -1.42), (3.1, .5, .38), dk, .04)
    def mv(u): k = u * u * (3 - 2 * u); [setattr(e, "location", (x * .33 * (1 - k), 0, mix(-.62, .20, k))) for e, x in W]
    mv(0); return top, mv
def hoist(p=None):
    """the wooden show tower of 1854, without its platform"""
    r = empty(p); w, w2, st = wood("#a86f3a", "#6d4018", .55, (1, 1, 9)), wood("#8a5528", "#53300f", .55, (9, 1, 1)), iron("#3a3a3e"); [box(r, (x * 1.5, y, 2.5), (.22, .22, 5.0), w, .02) for x in (-1, 1) for y in (-.55, .55)]; [box(r, (0, y, 5.0), (3.5, .24, .26), w2, .02) for y in (-.55, .55)]; [box(r, (x * 1.5, 0, z), (.16, 1.1, .16), w2, .02) for x in (-1, 1) for z in (.12, 2.4, 4.9)]; box(r, (0, 0, .04), (3.9, 1.9, .10), w2, .02)
    for x in (-1, 1): [poly(r, [(0, 0), (.12, .07), (.12, .15), (0, .22)], .16, st, .006, (x * 1.36, -.02, .4 + i * .28), (pi/2, 0, 0 if x < 0 else pi)) for i in range(16)]
    e = empty(r, (0, 0, 5.0)); e.rotation_euler = UP; lathe(e, [(0, -.12), (.34, -.12), (.36, -.09), (.30, -.05), (.30, .05), (.36, .09), (.34, .12), (0, .12)], st, seg=60); return r
def platform(p=None):
    """what he stood on: planks, barrels, a crate, and his top hat"""
    r = empty(p); w, w2 = wood("#c08a4c", "#855524", .55, (9, 1, 1)), wood("#8a5528", "#4c2a10", .5, (1, 1, 9)); st = iron("#3a3a3e"); [box(r, (0, -.52 + i * .21, 0), (2.62, .20, .10), w, .012) for i in range(6)]; [box(r, (x * 1.28, 0, 1.0), (.12, .20, 2.0), w2, .015) for x in (-1, 1)]; box(r, (0, 0, 2.04), (2.72, .24, .16), w2, .02); curve(r, [(-1.0, -.13, 2.04), (-.4, -.13, 2.20), (.4, -.13, 2.20), (1.0, -.13, 2.04)], .035, st); ring(r, (0, 0, 2.24), .11, .028, st, UP)
    for x, y, h in ((-.86, .12, .78), (.92, .14, .70)): lathe(r, curved([(.24, 0), (.32, h * .5), (.24, h)], 8) + [(0, h)], w2, (x, y, .05), 40); [ring(r, (x, y, .05 + h * z), .268 + .05 * (1 - abs(z - .5) * 2.4), .014, st, (0, 0, 0)) for z in (.14, .36, .64, .86)]
    box(r, (.02, .10, .33), (.72, .56, .56), w, .02); [box(r, (.02 + x * .30, -.19, .33), (.09, .02, .56), w2, .006) for x in (-1, 1)]; h = empty(r, (.02, .05, .62)); fe = cloth("#17131a", .7, .8); lathe(h, curved([(0, .02), (.30, .02), (.43, .05), (.46, .10), (.42, .075), (.27, .05), (.255, .10), (.27, .34), (.30, .56), (.28, .585), (0, .59)], 5), fe, sy=1.06); lathe(h, [(.262, .08), (.268, .09), (.274, .18), (.268, .185)], gloss("#7a1626", .4), sy=1.06); return r
def axe(p=None):
    r = empty(p); poly(r, curved([(-.10, -1.5), (.06, -1.55), (.10, -1.0), (.02, 0), (.09, 1.1), (-.09, 1.1), (-.12, 0), (-.05, -1.0)], 4), .13, wood("#b57a3c", "#6d4018", .4, (1, 9, 1)), .035, rot=UP); poly(r, [(-.16, .72), (.16, .72), (.22, .60), (.62, .40), (.78, .88), (.62, 1.36), (.22, 1.14), (.16, 1.04), (-.16, 1.04)], .16, metal("#8d939d", .30), .03, rot=UP); poly(r, curved([(.60, .40), (.80, .30), (.92, .88), (.80, 1.46), (.60, 1.36), (.72, .88)], 4), .05, metal("#eef1f5", .12), .012, rot=UP); return r
def skyscraper(p=None):
    """a stepped stone tower of the 1930s, not a copy of a real one"""
    r = empty(p); m, m2, w = stone("#cbb898", .7), stone("#a8946f", .7), gloss("#27323e", .2); L = ((3.3, 2.2, 1.0), (2.5, 1.8, 1.5), (1.75, 1.4, 4.6), (1.35, 1.1, .7), (.95, .85, .5)); z = 0
    for i, (a, b, h) in enumerate(L):
        box(r, (0, 0, z + h/2), (a, b, h), m, .02); box(r, (0, 0, z + h), (a + .06, b + .06, .06), m2, .01); n = max(3, int(a / .21))
        for q, (u, s) in enumerate(((a, b), (b, a))):
            k = max(3, int(u / .21))
            for j in range(k): x = (j - (k - 1) / 2) * u / k; [box(r, ((x, -s/2 - .002, z + h/2) if q == 0 else (sg * s/2, x, z + h/2)), ((u / k * .52, .02, h - .16) if q == 0 else (.02, u / k * .52, h - .16)), w, .003) for sg in ((1,) if q == 0 else (-1, 1))]
        nf = int(h / .16); [box(r, (0, 0, z + .10 + f * (h - .12) / max(1, nf)), (a + .012, b + .012, .035), m, .002) for f in range(1, nf)]; z += h
    lathe(r, [(0, 0), (.34, 0), (.32, .7), (.22, .8), (.20, 1.1), (.08, 1.25), (.035, 1.5), (.02, 2.1), (0, 2.12)], metal("#b9bec8", .3), (0, 0, z), 40); return r
def bomber(p=None):
    """a 1940s propeller plane"""
    r = empty(p); g, g2, k, st, gl = gloss("#74805c", .42, .3), gloss("#5a6547", .42, .3), cloth("#1a1614", .1, .8), metal(STEEL, .2), mat("#22333c", .04, 1.); lathe(r, curved([(0, -2.1), (.10, -2.05), (.22, -1.2), (.34, 0), (.36, .8), (.30, 1.5), (.14, 1.9), (0, 1.96)], 6), g, rot=(0, pi/2, 0), seg=48); lathe(r, curved([(0, 1.965), (.15, 1.90), (.305, 1.48), (.31, 1.44)], 4), gl, rot=(0, pi/2, 0), seg=40); box(r, (.95, 0, .30), (.75, .34, .22), gl, .08)
    poly(r, [(.75, 0), (.55, 3.1), (.30, 3.25), (.0, 3.1), (-.25, 0), (0, -3.1), (.30, -3.25), (.55, -3.1)], .09, g, .035, (.1, 0, .05)); poly(r, [(-1.65, 1.15), (-2.05, 1.15), (-2.10, -1.15), (-1.65, -1.15)], .06, g, .02, (0, 0, .12)); [poly(r, [(-1.60, -.12), (-2.15, -.12), (-2.10, .52), (-1.85, .55)], .05, g2, .02, (0, y * 1.15, .12), UP) for y in (-1, 1)]
    for y in (-1, 1): e = empty(r, (.55, y * 1.15, -.04)); lathe(e, curved([(0, -.75), (.12, -.7), (.24, 0), (.25, .55), (.20, .66), (0, .67)], 5), g2, rot=(0, pi/2, 0), seg=36); lathe(e, [(0, .66), (.07, .67), (.05, .80), (0, .83)], st, rot=(0, pi/2, 0), seg=24); [box(e, (.72, math.cos(a) * .30, math.sin(a) * .30), (.02, .58, .07), k, .01).__setattr__("rotation_euler", (a + .0, 0, 0)) for a in (.4, .4 + 2 * pi / 3, .4 + 4 * pi / 3)]
    return r
def doors():
    """a lift entrance; the doors slide apart"""
    r = empty(None); wl, st, st2, k, br = stone("#6a5a52", .7), metal(STEEL, .26, .02), metal("#a9afb9", .30, .02), gloss("#14161b", .3, .4), metal(BRASS, .24); box(r, (0, .55, 1.5), (2.2, .05, 3.0), glow("inside", "#ffcf8a", 1.3), .004); box(r, (0, .42, .05), (2.1, .5, .06), k, .01)
    [box(r, (x * 1.62, .05, 1.39), (1.0, .36, 3.04), wl, .02) for x in (-1, 1)]; box(r, (0, .05, 3.22), (4.24, .36, .62), wl, .02); [box(r, (x * 1.13, -.08, 1.48), (.13, .30, 2.96), br, .02) for x in (-1, 1)]; box(r, (0, -.08, 2.96), (2.39, .30, .13), br, .02); box(r, (0, -.02, -.03), (2.5, .5, .10), br, .015); box(r, (0, -.15, 3.24), (.86, .06, .34), k, .02); words(r, "7", (0, -.19, 3.235), .27, glow("num", "#ff7a2a", 5.), ex=.003, bev=0); box(r, (1.52, -.15, 1.35), (.26, .05, .54), st, .015); [button(r, (1.52, -.178, 1.35 + z), 1, r=.062) for z in (-.11, .11)]; D = []
    for x in (-1, 1): e = empty(r); box(e, (x * .535, .12, 1.46), (1.06, .06, 2.92), st, .006); [box(e, (x * (.535 + q * .33), .086, 1.46), (.012, .012, 2.8), st2, .002) for q in (-1, 0, 1)]; D.append((e, x))
    def mv(u): [setattr(e, "location", (x * .98 * u, 0, 0)) for e, x in D]
    mv(0); return r, mv
def alarm(p=None):
    """the button that matters"""
    r = empty(p); st, y = metal("#b4bac4", .30), gloss("#ffc21a", .16); poly(r, [(-1.35, -1.75), (1.35, -1.75), (1.35, 1.75), (-1.35, 1.75)], .16, st, .06, rot=UP); [lathe(r, [(0, 0), (.09, 0), (.09, .04), (0, .05)], metal(STEEL, .2), (x * 1.14, -.13, z * 1.54), 24, UP) for x in (-1, 1) for z in (-1, 1)]; lathe(r, [(0, 0), (.98, 0), (.98, .10), (.90, .13), (0, .13)], gloss("#1d2127", .25, .5), (0, -.10, .28), 80, UP); lathe(r, curved([(0, .0), (.78, 0), (.80, .16), (.70, .30), (0, .34)], 4)[1:] + [(0, .34)], y, (0, -.20, .28), 90, UP)
    k = gloss("#2a1c06", .3); e = empty(r, (0, -.555, .30)); poly(e, curved([(-.36, -.24), (.36, -.24), (.26, -.08), (.24, .14), (.10, .34), (-.10, .34), (-.24, .14), (-.26, -.08)], 3), .03, k, .01, rot=UP); lathe(e, [(0, 0), (.075, 0), (.075, .03), (0, .03)], k, (0, .012, -.33), 24, UP); lathe(e, [(0, 0), (.05, 0), (.05, .03), (0, .03)], k, (0, .012, .39), 20, UP); words(r, "ALARM", (0, -.105, -1.22), .56, gloss("#c8281c", .25), ex=.03); return r

if __name__ == "__main__":
    main(dict(
        car=J((-2.4, -9, 3.2), (0, 0, 1.45), 4.3, still(car), res=1200), ropes=J((-2.0, -9, .6), (0, 0, 0), 4.1, still(ropes), res=1100), governor=J((-2.6, -9, 1.0), (0, 0, -.12), 3.7, governor, 18, res=900), brake=J((-1.8, -9, 1.6), (0, 0, 0), 4.3, brake, 10, res=900),
        hoist=J((-2.0, -10, 2.2), (0, 0, 2.55), 6.0, still(hoist), res=1200), platform=J((-2.0, -10, 2.2), (0, 0, 1.0), 6.0, still(platform), res=1200), axe=J((-.8, -9, .3), (.25, 0, -.05), 3.5, still(axe), res=900), skyscraper=J((-4.0, -11, 1.5), (0, 0, 4.9), 11.0, still(skyscraper), res=1300), bomber=J((3.4, -8, 2.2), (0, 0, .1), 5.6, still(bomber), res=1000),
        doors=J((-.9, -10, 1.6), (0, 0, 1.72), 4.7, doors, 8, res=1100), alarm=J((-1.6, -9, 1.0), (0, 0, 0), 4.1, still(alarm), res=1000)), (), ())
