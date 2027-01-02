"""The geyser in 3D: a bathroom wall, a 15 litre storage geyser shut and cut open, its heater with the thermostat and the cut-out, the safety valve, a cup. Built from code, no real brand.
blender-python things.py OUT_DIR [--only a,b] [--quick] [--samples n]
One unit is 200 picture units: picture (x, y) of 1080 x 1000 is the point ((x - 540) / 200, 0, (1000 - y) / 200)."""
import sys, math, pathlib, random, importlib.util
import numpy as np, bpy, bmesh
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parent; sys.path.insert(1, str(ROOT / "gold"))
def load(n, f): s = importlib.util.spec_from_file_location(n, ROOT / f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
E = load("thingsE", "emi/things.py")
from models import *
from models import _new, words
HERE = pathlib.Path(__file__).resolve().parent; E.HERE = HERE; rr, mesh, glow, STEEL = E.rr, E.mesh, E.glow, E.STEEL
UP = (pi / 2, 0, 0); WHITE, BRASS, CU, CHROME = "#f1f3f6", "#c9973f", "#c86f3c", "#d4dae2"
OUT_, TANK, BOX_ = (1.84, 2.50, .30, 3.10), (1.32, 1.64, .31, 3.30), (1.62, .50, .08, 2.13)      # width, height, corner, middle height
def sec(q, k=0.): w, h, r, z = q; return [(x, y + z) for x, y in rr(w - 2 * k, h - 2 * k, max(.02, r - k), 14)]
def half(p, prof, m, a0=0., a1=pi, seg=64):
    """a side-profile (radius, height) turned only half way round: the far half"""
    n = len(prof); vs = [(math.cos(a) * r, math.sin(a) * r, z) for a in np.linspace(a0, a1, seg + 1) for r, z in prof]; fs = [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(seg) for i in range(n - 1)]; return mesh(p, vs, fs, m, True)
def side(q, k=0.):
    """the right edge of a cut, bottom to top, as a profile to turn"""
    s = sorted([(x, y) for x, y in sec(q, k) if x >= 0], key=lambda v: math.atan2(v[1] - q[3], v[0])); return [(0, s[0][1]), *s, (0, s[-1][1])]
def glowing(c, e, r=.3, metal_=0.):
    """a stuff that can begin to glow: returns (material, set)"""
    m = bpy.data.materials.new("gl"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = lin(c); b.inputs["Roughness"].default_value = r; b.inputs["Metallic"].default_value = metal_; b.inputs["Emission Color"].default_value = lin(e)
    def on(v): b.inputs["Emission Strength"].default_value = v
    on(0); return m, on
def tap(r, x, z):
    c = metal(CHROME, .12, .02); can(r, (x, .55, z), .085, 1.1, c, .02, UP); can(r, (x, .98, z), .19, .05, c, .02, UP); can(r, (x, .1, z + .14), .06, .26, c, .02); box(r, (x, .06, z + .28), (.34, .08, .05), c, .02); curve(r, [(x, .1, z), (x, -.22, z + .02), (x, -.36, z - .06), (x, -.38, z - .22)], .075, c)
def bucket(r, x, y, c="#2f6fd0"):
    b = gloss(c, .32, .3); lathe(r, [(0, .0), (.40, 0), (.43, .03), (.56, .78), (.60, .79), (.61, .83), (.57, .85), (.535, .82), (.41, .06), (0, .06)], b, (x, y, -.12)); [ring(r, (x, y, z), q, .012, gloss("#2558ac", .3, .3), (0, 0, 0)) for z, q in ((.30, .505), (.52, .545))]; can(r, (x, y, .50), .505, .01, gloss("#8fc4dc", .05), .002)
    curve(r, [(x - .59, y, .70), (x - .5, y - .35, .48), (x, y - .62, .36), (x + .5, y - .35, .48), (x + .59, y, .70)], .018, metal(STEEL, .25)); g = gloss("#e0402c", .3, .3); lathe(r, [(0, 0), (.17, 0), (.20, .36), (.215, .37), (.19, .37), (.165, .03), (0, .03)], g, (x + .44, y - .30, .48), rot=(rad(14), rad(-24), 0)); curve(r, [(x + .62, y - .42, .74), (x + .84, y - .46, .74), (x + .80, y - .44, .52), (x + .66, y - .38, .56)], .024, g)
def valve(r, x, y, z, k=1.):
    """a brass safety valve on an upright pipe; returns (lever, nozzle height, where the drop leaves)"""
    e = empty(r, (x, y, z)); e.scale = (k,) * 3; br, b2, ch = metal(BRASS, .24, .08), metal("#a87a2c", .34, .1), metal(CHROME, .14, .02)
    can(e, (0, 0, 0), .115, .50, br, .02); [lathe(e, [(.10, -.06), (.165, -.06), (.175, -.045), (.175, .045), (.165, .06), (.10, .06)], br, (0, 0, s * .22), seg=6) for s in (-1, 1)]; [ring(e, (0, 0, s * .10), .118, .012, b2, (0, 0, 0)) for s in (-1, 1)]
    can(e, (-.17, 0, .02), .088, .30, br, .02, (0, pi / 2, 0)); lathe(e, [(.06, -.05), (.12, -.05), (.128, -.035), (.128, .035), (.12, .05), (.06, .05)], br, (-.34, 0, .02), 6, (0, pi / 2, 0)); can(e, (-.43, 0, .02), .075, .12, b2, .015, (0, pi / 2, 0)); can(e, (-.30, 0, -.13), .052, .22, br, .015); ring(e, (-.30, 0, -.235), .050, .012, b2, (0, 0, 0)); can(e, (-.30, 0, -.242), .036, .01, mat("#0a0806", .9), .001)
    h = empty(e, (-.47, 0, .06)); rd = gloss("#d8281c", .3, .5); box(h, (-.04, 0, .03), (.10, .13, .10), rd, .025); box(h, (.14, 0, .105), (.40, .11, .035), rd, .016, (0, rad(-9), 0)); ball(h, (.335, 0, .135), (.045, .065, .028), rd); return e, h
def wall(r, w=6.6, h=6.4, y=1.02, z0=-.5, c=("#1d6a72", "#1a636b", "#217179", "#1c676f"), t=.62):
    R = random.Random(4); box(r, (0, y + .10, z0 + h / 2), (w, .1, h), mat("#c9c4b6", .9), .01); ms = [gloss(q, .14, .8) for q in c]; nx, nz = int(w / t) + 1, int(h / t) + 1
    [box(r, ((i - nx / 2 + .5) * t, y + .02, z0 + (k + .5) * t), (t - .022, .07, t - .022), ms[R.randrange(4)], .012) for i in range(nx) for k in range(nz)]
def pipes(r):
    ch = metal(CHROME, .13, .02)
    for x, c in ((-.42, "#2f7fe0"), (.42, "#e03a2c")):
        can(r, (x, 0, 1.20 if x < 0 else 1.42), .062, 1.30 if x < 0 else .90, ch, .01); can(r, (x, 0, 1.80), .105, .10, ch, .02); ring(r, (x, 0, 1.745), .085, .024, gloss(c, .3, .4), (0, 0, 0)); z = .55 if x < 0 else .97; ball(r, (x, 0, z), .085, ch); can(r, (x, .5, z), .062, 1.0, ch, .01, UP); can(r, (x, .96, z), .15, .04, ch, .015, UP)
    return valve(r, -.42, 0, 1.36)
def switch(r, x=1.98, z=2.25, on=True):
    box(r, (x, .93, z), (.56, .07, .56), gloss("#f4f1e8", .25, .4), .05); box(r, (x - .09, .88, z), (.24, .05, .36), gloss("#fdfbf4", .2, .5), .03, (rad(6 if on else -6), 0, 0)); m, s = glowing("#7a1610", "#ff2a18"); can(r, (x + .15, .89, z + .08), .035, .04, m, .008, UP); s(6. if on else 0)
def room():
    r = empty(None); wall(r); pipes(r); tap(r, 1.55, 1.05); bucket(r, -.72, -.35); switch(r); return r
def brackets(r): [box(r, (x, .98, 4.18), (.14, .06, .24), metal(STEEL, .3), .02) for x in (-.5, .5)]
def shut(r):
    """the geyser as one sees it"""
    w = gloss(WHITE, .2, .7); lathe(r, side(OUT_), w, seg=128); g = gloss("#aeb6c2", .3, .5); lathe(r, [(.90, 1.86), (.925, 1.88), (.926, 2.02), (.90, 2.04)], g, seg=128); ring(r, (0, 0, 4.02), .921, .008, g, (0, 0, 0)); ring(r, (0, 0, 2.30), .921, .008, g, (0, 0, 0))
    e = empty(r, (0, -.915, 2.72)); can(e, (0, 0, 0), .22, .05, metal(CHROME, .15, .02), .02, UP); can(e, (0, -.02, 0), .185, .03, gloss("#fbfbf8", .3, .2), .005, UP)
    for i in range(9): a = rad(225 - i * 33.75); q = ("#2a78d8", "#2a78d8", "#3a9ad0", "#4ab880", "#8cc050", "#e8b030", "#f08020", "#e84020", "#d02018")[i]; box(e, (.145 * math.cos(a), -.038, .145 * math.sin(a)), (.045, .006, .014), glow(f"k{i}", q, .6), .001, (0, -a, 0))
    words(r, "15 L", (0, -.925, 3.28), .22, gloss("#8792a2", .3, .3), UP, .004, .002); brackets(r)
def coil(r, hot, k=1.):
    """the copper heater: two loops standing on the steel plate"""
    m, on = glowing(CU, "#ff4a12", .25, .9); on(hot)
    for x, y, h in ((-.10, .16, .62), (.10, .30, .50)): curve(r, [(x - .13, y, 2.46), (x - .13, y, 2.46 + h * .8), (x - .12, y, 2.46 + h), (x, y, 2.46 + h + .10), (x + .12, y, 2.46 + h), (x + .13, y, 2.46 + h * .8), (x + .13, y, 2.46)], .034, m)
    return on
def parts(r):
    """under the plate: the thermostat with its dial and the cut-out with its red button"""
    st = metal(STEEL, .25, .05); can(r, (0, .12, 2.43), .40, .05, st, .01); [can(r, (.33 * math.cos(a), .12 + .33 * math.sin(a), 2.395), .035, .05, metal("#9aa4b0", .3), .01) for a in np.linspace(0, 2 * pi, 9)[:-1]]
    blk, bk2 = gloss("#17191f", .35, .4), gloss("#262a33", .35, .4); box(r, (-.33, .02, 2.17), (.44, .30, .30), blk, .04); can(r, (-.33, -.15, 2.17), .105, .05, gloss("#ece8dc", .3, .4), .012, UP); box(r, (-.33, -.18, 2.19), (.022, .02, .11), gloss("#d8281c", .3), .006, (0, rad(35), 0)); [box(r, (-.33 + .135 * math.cos(a), -.135, 2.17 + .135 * math.sin(a)), (.022, .01, .008), glow("tk", "#e8ecf4", .7), .001, (0, -a, 0)) for a in np.linspace(rad(-40), rad(220), 9)]
    box(r, (.33, .02, 2.17), (.38, .30, .30), bk2, .04); can(r, (.33, -.14, 2.17), .10, .03, metal(STEEL, .25), .01, UP); return st
def popper(r, out_=0.): can(r, (.33, -.16 - .06 * out_, 2.17), .058, .07, gloss("#e02a1c", .22, .7), .014, UP)
def wires(r):
    rd, bl = gloss("#c8281c", .4, .3), gloss("#22262e", .4, .3)
    curve(r, WIRE[0], .022, rd); curve(r, WIRE[1], .022, rd); curve(r, WIRE[2], .022, rd); curve(r, WIRE[3], .022, bl)
WIRE = (((-.86, .0, 1.97), (-.74, -.02, 1.96), (-.66, -.02, 2.02), (-.60, -.02, 2.12), (-.54, 0, 2.14)), ((-.12, 0, 2.14), (-.04, -.02, 2.10), (.04, -.02, 2.10), (.14, 0, 2.14)), ((.51, 0, 2.20), (.58, -.02, 2.26), (.50, 0, 2.36), (.36, .04, 2.385), (.23, .10, 2.40)), ((-.23, .10, 2.40), (-.10, .02, 2.34), (.0, .0, 2.0), (.30, -.02, 1.95), (.86, 0, 1.97)))
def cutopen(r, hot=0., pop_=0.):
    foam = stone("#e9cf94", .95); wh = gloss(WHITE, .22, .6); stl = metal("#b9c2ce", .28, .04); poly(r, sec(OUT_), .03, wh, .004, (0, 0, 0), UP, holes=[sec(OUT_, .035)]); poly(r, sec(OUT_, .035), .02, foam, .002, (0, .006, 0), UP, holes=[sec(TANK, -.045), sec(BOX_)]); poly(r, sec(TANK, -.045), .05, stl, .004, (0, 0, 0), UP, holes=[sec(TANK)])
    half(r, side(TANK), gloss("#27506c", .22, .6)); half(r, side(BOX_), gloss("#3a404c", .5, .2)); half(r, side(OUT_, .0), wh); brackets(r); ch = metal(CHROME, .15, .03)
    can(r, (.42, .10, 3.05), .045, 2.30, ch, .01); can(r, (-.42, .10, 2.30), .045, .76, ch, .01); [ring(r, (x, .10, 2.47), .06, .02, metal(BRASS, .3), (0, 0, 0)) for x in (-.42, .42)]; can(r, (.24, .36, 3.35), .050, 1.35, metal("#9aa0a6", .55, .3), .02); can(r, (-.20, .05, 2.82), .018, .80, ch, .006); parts(r); popper(r, pop_); wires(r); return coil(r, hot)
def full(what, hot=0.):
    def b():
        r = room() if what != "gey" else empty(None)
        if what in ("closed", "gey"): shut(r)
        if what == "cut": cutopen(r, hot)
        return r, None
    return b
def base(hot=0., pop_=0.):
    def b(): r = empty(None); wall(r); cutopen(r, hot, pop_); pipes(r); return r, None
    return b
def drip(what):
    """the valve from close, in pieces that the film moves: bare = wall and valve, arm = its lever, cap = the cap that people screw on (turning by one rib), seated = the cap in its place"""
    def b():
        r = empty(None); alone = what in ("arm", "cap"); k = 2.2; e, h = valve(r, .30, 0, .25, k); cap = empty(e, (-.30, 0, -.215)); rb = gloss("#2b2f38", .45, .3); lathe(cap, [(0, -.07), (.066, -.07), (.076, -.06), (.076, .03), (.055, .03), (.055, -.02), (0, -.02)], rb, seg=48); [box(cap, (.076 * math.cos(a), .076 * math.sin(a), -.02), (.010, .014, .08), rb, .003, (0, 0, a)) for a in np.linspace(0, 2 * pi, 19)[:-1]]
        if not alone: wall(r, 5, 5, 1.6, -2.5, t=.9); can(r, (.30, 0, 0), .15, 6, metal("#dfe4ea", .30, .02), .01)
        mine = {"arm": h, "cap": cap}.get(what)
        for o in e.children_recursive:
            if o.data: o.hide_render = (o.parent not in (mine,)) if alone else (o.parent == h or o.parent == cap and what == "bare")
        return r, (lambda u: setattr(cap, "rotation_euler", (0, 0, rad(20 * u)))) if what == "cap" else None
    return b
def cup():
    r = empty(None); w = gloss("#f7f3ea", .16, .8); lathe(r, [(0, .0), (.34, 0), (.36, .03), (.34, .06), (.50, .22), (.62, .50), (.66, .82), (.68, .84), (.66, .86), (.63, .83), (.58, .50), (.46, .24), (.30, .12), (0, .10)], w, seg=128); ring(r, (0, 0, .78), .652, .012, gloss("#d8582c", .2, .6), (0, 0, 0)); curve(r, [(.60, 0, .68), (.82, 0, .72), (.98, 0, .56), (.92, 0, .34), (.72, 0, .26), (.52, 0, .30)], .055, w); can(r, (0, 0, .70), .625, .02, gloss("#8fd0e8", .03), .004); return r, None
F_ = ((0, -9, 2.5), (0, 0, 2.5), 5.4); B_ = ((0, -9, 2.45), (0, 0, 2.45), 2.2); V_ = ((-.5, -9, .55), (-.25, 0, .02), 2.6)
JOBS = dict(room=J(*F_, full("room"), res=1404), closed=J(*F_, full("closed"), res=1404), gey=J(*F_, full("gey"), res=1404), cut=J(*F_, full("cut"), res=1404), hot=J(*F_, full("cut", 5.), res=1404), base=J(*B_, base(), res=1200), basehot=J(*B_, base(5.), res=1200), basepop=J(*B_, base(0., 1.), res=1200), bare=J(*V_, drip('bare'), res=1200), seated=J(*V_, drip('seated'), res=1200), arm=J(*V_, drip('arm'), res=1200), cap=J(*V_, drip('cap'), 6, res=1200), cup=J((0, -8, 4.2), (.1, 0, .42), 2.1, cup, res=700))
if __name__ == "__main__": main(JOBS, loops=("cap",))
